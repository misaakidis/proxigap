//! The Haar–SIS tree: a lattice-pinned crystalline path, and the two verifiers that share it.
//!
//! The fold `(a, b) -> (a + b)/2` is linear, and a linear map cannot authenticate its own
//! inputs: the compensating tamper `(a + delta, b - delta)` leaves every parent unchanged
//! (`CRYSTALLINE.md` §2 `[FENCE]`). The sibling has to be pinned from outside the arithmetic.
//! [`crate::merkle`] pins it with SHA-256. This module pins it with a **compressing linear
//! hash on short inputs** (Ajtai / SWIFFT shape) whose short inputs are the bit planes of
//! the butterfly's **odd part**:
//!
//! ```text
//!   children a = f(x), b = f(-x)        pe = (a + b)/2   handed UP the tower
//!                                       d  = (a - b)/2   KEPT at the node,   a = pe + d, b = pe - d
//!   tau_w = sum_j L_j * plane_j(tau_left) + sum_j R_j * plane_j(tau_right) + A * bits(d_w)
//!   commitment = (tau_root, pe_root)
//! ```
//!
//! over `R_q = Z_q[X]/(X^N + 1)`, `q = 1153`, `N = 64`, where `key * plane` is a sum of
//! negacyclic **rotations** of the key. An opening is the odd parts along a path plus the
//! sibling digests; the verifier recomputes `tau` upward and the leaf **downward, by
//! additions only**. Derivation and measurements: `notes/HYBRID_PROTOCOLS_20260918.md`,
//! `experiments/ns1007a..c`.
//!
//! One commitment, two verifiers (the split is forced: a deterministic zero-error verifier
//! reads the message, `notes/CRYSTALLINE_IT_LIMIT_20260912.md`):
//!
//! * the **light** role checks single openings ([`verify_opening`]) at positions chosen by
//!   whatever sampler the surrounding protocol uses;
//! * the **full-data** role holds any `kappa` authenticated leaves, reconstructs the unique
//!   codeword deterministically, recommits and compares ([`reconstruct`]) — no sampling; and,
//!   holding the whole word, decodes it at the unique-decoding radius and names the
//!   committer's deviation ([`audit`]).
//!
//! **Parameters.** `(q, N) = (1153, 64)`: estimated `2^134` against generalized birthday and
//! `2^169` quantum core-SVP (`experiments/ns1007e_sis_parameters.py`; ring structure ignored, as
//! is standard). An estimate, not a proof; a label is 704 bits.
//! The keys are public and derived from a fixed string; nothing here is hidden.

use diamantane::compress::berlekamp_massey;
use diamantane::field::Field;
use diamantane::ntt;

use crate::sha256::sha256;

/// Hash ring degree: one 64-bit word is one ring element.
pub const N: usize = 64;
/// Hash modulus: the smallest prime with `2N | q - 1` at which the generalized-birthday and
/// lattice estimates of `experiments/ns1007e_sis_parameters.py` both clear 128 bits
/// (`q = 257`, SWIFFT's prime, stops at about `2^106`).
pub const Q: u32 = 1153;
/// Bit planes of a digest coefficient, `ceil(log2 q)`.
pub const LABEL_PLANES: usize = 11;

/// A node digest: an element of `Z_q[X]/(X^N + 1)`, coefficients in `[0, q)`.
pub type Tau = [u16; N];

/// The public hash keys. Derived from SHA-256 of a fixed string by rejection sampling.
pub struct Keys {
    left: [Tau; LABEL_PLANES],
    right: [Tau; LABEL_PLANES],
    payload: Tau,
}

impl Keys {
    /// The canonical public keys.
    pub fn public() -> Keys {
        let mut ctr: u64 = 0;
        let mut next = || -> Tau {
            let mut out = [0u16; N];
            let mut i = 0;
            while i < N {
                let mut seed = b"crystalline/haar-sis/v1/".to_vec();
                seed.extend_from_slice(&ctr.to_le_bytes());
                ctr += 1;
                for pair in sha256(&seed).chunks_exact(2) {
                    let v = u16::from_le_bytes([pair[0], pair[1]]) & 0x7ff;
                    if (v as u32) < Q && i < N {
                        out[i] = v;
                        i += 1;
                    }
                }
            }
            out
        };
        let mut left = [[0u16; N]; LABEL_PLANES];
        let mut right = [[0u16; N]; LABEL_PLANES];
        for k in left.iter_mut() {
            *k = next();
        }
        for k in right.iter_mut() {
            *k = next();
        }
        let payload = next();
        Keys { left, right, payload }
    }
}

/// `acc += key * plane`, the plane a 0/1 polynomial packed in a `u64`: one negacyclic
/// rotation of the key per set bit.
fn add_rotations(acc: &mut [i32; N], key: &Tau, mut plane: u64) {
    while plane != 0 {
        let s = plane.trailing_zeros() as usize;
        plane &= plane - 1;
        for j in 0..N - s {
            acc[j + s] += key[j] as i32;
        }
        for j in N - s..N {
            acc[j + s - N] -= key[j] as i32;
        }
    }
}

fn label_plane(t: &Tau, j: usize) -> u64 {
    let mut p = 0u64;
    for (i, &c) in t.iter().enumerate() {
        p |= (((c >> j) & 1) as u64) << i;
    }
    p
}

/// The node hash. `children` is `None` on the bottom level, where a node has leaves below it.
fn node(keys: &Keys, d: u64, children: Option<(&Tau, &Tau)>) -> Tau {
    let mut acc = [0i32; N];
    add_rotations(&mut acc, &keys.payload, d);
    if let Some((l, r)) = children {
        for j in 0..LABEL_PLANES {
            add_rotations(&mut acc, &keys.left[j], label_plane(l, j));
            add_rotations(&mut acc, &keys.right[j], label_plane(r, j));
        }
    }
    let mut out = [0u16; N];
    for (o, a) in out.iter_mut().zip(acc.iter()) {
        *o = a.rem_euclid(Q as i32) as u16;
    }
    out
}

fn half<F: Field>() -> F {
    F::from_u64(2).inv()
}

/// The commitment: the root digest and the root of the fold tower (the mean of the word).
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Commitment<F: Field> {
    pub tau_root: Tau,
    pub pe_root: F,
}

/// One level of an opening, bottom-up.
#[derive(Clone, Debug)]
pub struct Step<F: Field> {
    /// The node's odd part `(a - b)/2`.
    pub odd: F,
    /// The digest of the sibling subtree; `None` on the bottom level.
    pub sibling: Option<Tau>,
}

/// A committed tree. Stores every level so openings are cheap.
pub struct HaarSisTree<F: Field> {
    odd: Vec<Vec<F>>,
    tau: Vec<Vec<Tau>>,
    pe_root: F,
}

impl<F: Field> HaarSisTree<F> {
    /// Commit to `values` on `mu_n` in NTT order, so that positions `c` and `c + m/2` are
    /// antipodal at every level. `n` must be a power of two, at least 2.
    pub fn commit(keys: &Keys, values: &[F]) -> HaarSisTree<F> {
        assert!(values.len().is_power_of_two() && values.len() >= 2);
        let h = half::<F>();
        let mut cur = values.to_vec();
        let (mut odd, mut tau): (Vec<Vec<F>>, Vec<Vec<Tau>>) = (Vec::new(), Vec::new());
        while cur.len() > 1 {
            let m = cur.len() / 2;
            let pe: Vec<F> = (0..m).map(|c| cur[c].add(cur[c + m]).mul(h)).collect();
            let dd: Vec<F> = (0..m).map(|c| cur[c].sub(cur[c + m]).mul(h)).collect();
            let row: Vec<Tau> = (0..m)
                .map(|c| {
                    let kids = tau.last().map(|below: &Vec<Tau>| (&below[c], &below[c + m]));
                    node(keys, dd[c].to_u64(), kids)
                })
                .collect();
            odd.push(dd);
            tau.push(row);
            cur = pe;
        }
        HaarSisTree { odd, tau, pe_root: cur[0] }
    }

    pub fn commitment(&self) -> Commitment<F> {
        Commitment { tau_root: self.tau.last().unwrap()[0], pe_root: self.pe_root }
    }

    /// The opening of leaf `index`: the odd parts along its path and the sibling digests.
    pub fn open(&self, index: usize) -> Vec<Step<F>> {
        let mut out = Vec::with_capacity(self.odd.len());
        let mut c = index;
        for l in 0..self.odd.len() {
            let m = self.odd[l].len();
            let right = c >= m;
            c %= m;
            let sibling = if l == 0 {
                None
            } else {
                Some(self.tau[l - 1][if right { c } else { c + m }])
            };
            out.push(Step { odd: self.odd[l][c], sibling });
        }
        out
    }
}

/// What a verified opening returns: the leaf, and the authenticated antipodal pair
/// `(f_l(x_l), f_l(-x_l))` of the deterministic tower at every level, bottom-up.
pub struct Opened<F: Field> {
    pub leaf: F,
    pub pairs: Vec<(F, F)>,
}

/// The light verifier. `tau` upward by rotations and additions mod `q`; the leaf downward
/// by additions mod `p`. Returns `None` unless the opening matches the commitment.
pub fn verify_opening<F: Field>(
    keys: &Keys,
    com: &Commitment<F>,
    n: usize,
    index: usize,
    opening: &[Step<F>],
) -> Option<Opened<F>> {
    if !n.is_power_of_two() || index >= n || opening.len() != n.trailing_zeros() as usize {
        return None;
    }
    // which child we are at each level is fixed by the index, never by the prover
    let mut rights = Vec::with_capacity(opening.len());
    let (mut c, mut m) = (index, n / 2);
    for _ in opening {
        rights.push(c >= m);
        c %= m;
        m /= 2;
    }
    let mut t: Option<Tau> = None;
    for (l, step) in opening.iter().enumerate() {
        let kids = match (l, &t, &step.sibling) {
            (0, None, None) => None,
            (_, Some(mine), Some(sib)) if l > 0 => {
                if sib.iter().any(|&x| x as u32 >= Q) {
                    return None;
                }
                Some(if rights[l] { (sib, mine) } else { (mine, sib) })
            }
            _ => return None,
        };
        // `odd` is canonical by the Field contract: the range check of the opening's type
        t = Some(node(keys, step.odd.to_u64(), kids));
    }
    if t? != com.tau_root {
        return None;
    }
    let mut v = com.pe_root;
    let mut pairs = Vec::with_capacity(opening.len());
    for (step, &right) in opening.iter().zip(rights.iter()).rev() {
        let (a, b) = (v.add(step.odd), v.sub(step.odd));
        pairs.push((a, b));
        v = if right { b } else { a };
    }
    pairs.reverse();
    Some(Opened { leaf: v, pairs })
}

/// Lagrange interpolation, `O(k^2)`: the coefficients (low degree first, length `k`) of the
/// unique polynomial of degree `< k` through `k` points with distinct abscissae.
fn interpolate<F: Field>(pts: &[(F, F)]) -> Vec<F> {
    let k = pts.len();
    let mut master = vec![F::zero(); k + 1];
    master[0] = F::one();
    for (m, &(x, _)) in pts.iter().enumerate() {
        for i in (0..=m).rev() {
            let t = master[i];
            master[i + 1] = master[i + 1].add(t);
            master[i] = t.mul(x).neg();
        }
    }
    let mut coeffs = vec![F::zero(); k];
    for &(x, y) in pts {
        // synthetic division of the master polynomial by (X - x), then scale
        let mut quo = vec![F::zero(); k];
        let mut carry = F::zero();
        for i in (0..k).rev() {
            carry = master[i + 1].add(carry.mul(x));
            quo[i] = carry;
        }
        let s = y.mul(ntt::horner(&quo, x).inv());
        for i in 0..k {
            coeffs[i] = coeffs[i].add(quo[i].mul(s));
        }
    }
    coeffs
}

/// Unique decoding on the smooth domain. The coefficients of `word` at degrees
/// `kappa..n` are the syndrome of the error alone — power sums of the error locators
/// `omega^{-i}` — so Berlekamp–Massey yields the locator, its roots on `mu_n` the error
/// support, and the remaining positions the codeword. Succeeds exactly when `word` is
/// within `floor((n - kappa)/2)` of a codeword; returns that codeword and the support.
pub fn decode_unique<F: Field>(word: &[F], kappa: usize) -> Option<(Vec<F>, Vec<usize>)> {
    let n = word.len();
    if !n.is_power_of_two() || kappa == 0 || kappa > n {
        return None;
    }
    let mut spec = word.to_vec();
    ntt::intt(&mut spec);
    let locator = berlekamp_massey(&spec[kappa..]);
    let e = locator.len() - 1;
    if 2 * e > n - kappa {
        return None;
    }
    let w = F::two_adic_root(n.trailing_zeros());
    let mut x = F::one();
    let mut errors = Vec::new();
    let mut clean = Vec::with_capacity(kappa);
    for (i, &y) in word.iter().enumerate() {
        if ntt::horner(&locator, x).is_zero() {
            errors.push(i);
        } else if clean.len() < kappa {
            clean.push((x, y));
        }
        x = x.mul(w);
    }
    if errors.len() != e || clean.len() < kappa {
        return None;
    }
    let mut code = interpolate(&clean);
    code.resize(n, F::zero());
    ntt::ntt(&mut code);
    let differ: Vec<usize> = (0..n).filter(|&i| code[i] != word[i]).collect();
    (differ == errors).then_some((code, errors))
}

/// What the full-data role learns about a committed word.
#[derive(Debug, PartialEq, Eq)]
pub enum Audit<F: Field> {
    /// The committed word is this codeword.
    Codeword,
    /// The committed word is not a codeword; it decodes uniquely to `codeword`, and the
    /// committer's deviation is exactly `support` — a canonical, checkable accusation.
    Corrected { codeword: Vec<F>, support: Vec<usize> },
    /// The committed word is beyond the unique-decoding radius of every codeword.
    BeyondUniqueRadius,
}

/// The full-data verifier, in error mode: `word` must BE the committed word (recommit and
/// compare), and is then decoded deterministically at the unique-decoding radius.
pub fn audit<F: Field>(keys: &Keys, com: &Commitment<F>, word: &[F], kappa: usize) -> Option<Audit<F>> {
    if HaarSisTree::commit(keys, word).commitment() != *com {
        return None;
    }
    Some(match decode_unique(word, kappa) {
        Some((_, support)) if support.is_empty() => Audit::Codeword,
        Some((codeword, support)) => Audit::Corrected { codeword, support },
        None => Audit::BeyondUniqueRadius,
    })
}

/// Why a reconstruction was refused.
#[derive(Debug, PartialEq, Eq)]
pub enum ReconstructError {
    /// An opening did not verify against the commitment.
    BadOpening(usize),
    /// Fewer than `kappa` distinct authenticated positions.
    TooFew,
    /// The interpolated codeword does not recommit to the commitment.
    NotTheCommittedWord,
}

/// The full-data verifier, in erasure mode. From any `kappa` authenticated leaves,
/// interpolate the unique polynomial of degree `< kappa`, re-encode on `mu_n`, recommit and
/// compare. Deterministic and exact: acceptance means the committed word IS this codeword.
pub fn reconstruct<F: Field>(
    keys: &Keys,
    com: &Commitment<F>,
    n: usize,
    kappa: usize,
    shares: &[(usize, Vec<Step<F>>)],
) -> Result<Vec<F>, ReconstructError> {
    let mut pts: Vec<(F, F)> = Vec::new();
    let mut seen = vec![false; n];
    let w = F::two_adic_root(n.trailing_zeros());
    for (index, opening) in shares {
        let opened = verify_opening(keys, com, n, *index, opening)
            .ok_or(ReconstructError::BadOpening(*index))?;
        if !seen[*index] && pts.len() < kappa {
            seen[*index] = true;
            pts.push((w.pow(*index as u64), opened.leaf));
        }
    }
    if pts.len() < kappa {
        return Err(ReconstructError::TooFew);
    }
    let mut coeffs = interpolate(&pts);
    coeffs.resize(n, F::zero());
    ntt::ntt(&mut coeffs);
    if HaarSisTree::commit(keys, &coeffs).commitment() == *com {
        Ok(coeffs)
    } else {
        Err(ReconstructError::NotTheCommittedWord)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use diamantane::field::Goldilocks as G;

    fn codeword(n: usize, kappa: usize) -> Vec<G> {
        let mut c = vec![G::zero(); n];
        for (i, x) in c.iter_mut().take(kappa).enumerate() {
            *x = G::from_u64(0x9e3779b97f4a7c15u64.wrapping_mul(i as u64 + 1));
        }
        ntt::ntt(&mut c);
        c
    }

    #[test]
    fn every_leaf_opens_and_returns_its_path_pairs() {
        let keys = Keys::public();
        let n = 64;
        let word = codeword(n, n / 2);
        let tree = HaarSisTree::commit(&keys, &word);
        let com = tree.commitment();
        for i in 0..n {
            let o = verify_opening(&keys, &com, n, i, &tree.open(i)).expect("opens");
            assert_eq!(o.leaf, word[i]);
            // level 0 of the path is the antipodal pair of the word itself
            let (a, b) = o.pairs[0];
            assert_eq!((a, b), (word[i % (n / 2)], word[i % (n / 2) + n / 2]));
        }
    }

    #[test]
    fn the_compensating_tamper_is_caught() {
        // leaf + delta, sibling - delta: the parent is unchanged, the odd part moves by delta
        let keys = Keys::public();
        let n = 32;
        let word = codeword(n, n / 2);
        let tree = HaarSisTree::commit(&keys, &word);
        let com = tree.commitment();
        for i in 0..n {
            let mut op = tree.open(i);
            op[0].odd = op[0].odd.add(G::one());
            assert!(verify_opening(&keys, &com, n, i, &op).is_none());
        }
    }

    #[test]
    fn tampered_odd_parts_siblings_and_indices_fail() {
        let keys = Keys::public();
        let n = 32;
        let word = codeword(n, n / 2);
        let tree = HaarSisTree::commit(&keys, &word);
        let com = tree.commitment();
        for i in 0..n {
            for l in 0..5 {
                let mut op = tree.open(i);
                op[l].odd = op[l].odd.add(G::from_u64(1 << (7 * l)));
                assert!(verify_opening(&keys, &com, n, i, &op).is_none());
                if l > 0 {
                    let mut op = tree.open(i);
                    let s = op[l].sibling.as_mut().unwrap();
                    s[(3 * i + l) % N] ^= 1;
                    assert!(verify_opening(&keys, &com, n, i, &op).is_none());
                }
            }
            // an honest opening presented for the antipodal index opens to the OTHER leaf
            let j = (i + n / 2) % n;
            let o = verify_opening(&keys, &com, n, j, &tree.open(i));
            assert!(o.map_or(true, |o| o.leaf == word[j]));
        }
    }

    #[test]
    fn full_data_role_reconstructs_from_any_kappa_shares() {
        let keys = Keys::public();
        let (n, kappa) = (64, 32);
        let word = codeword(n, kappa);
        let tree = HaarSisTree::commit(&keys, &word);
        let com = tree.commitment();
        // an arbitrary half of the positions, erasures everywhere else
        let shares: Vec<_> = (0..n).filter(|i| (i * 7 + 3) % 5 < 3).take(kappa).map(|i| (i, tree.open(i))).collect();
        assert_eq!(shares.len(), kappa);
        assert_eq!(reconstruct(&keys, &com, n, kappa, &shares), Ok(word.clone()));
        assert_eq!(
            reconstruct(&keys, &com, n, kappa, &shares[..kappa - 1]),
            Err(ReconstructError::TooFew)
        );
    }

    #[test]
    fn full_data_role_refuses_a_committed_non_codeword() {
        // the tree commits to ANY word; only the full-data role learns it is not a codeword
        let keys = Keys::public();
        let (n, kappa) = (64, 32);
        let mut word = codeword(n, kappa);
        word[5] = word[5].add(G::one());
        let tree = HaarSisTree::commit(&keys, &word);
        let com = tree.commitment();
        let shares: Vec<_> = (8..8 + kappa).map(|i| (i, tree.open(i))).collect();
        assert_eq!(
            reconstruct(&keys, &com, n, kappa, &shares),
            Err(ReconstructError::NotTheCommittedWord)
        );
        // while every single opening, position 5 included, passes the light verifier
        assert!(verify_opening(&keys, &com, n, 5, &tree.open(5)).is_some());
    }

    #[test]
    fn audit_corrects_up_to_the_unique_radius_and_names_the_support() {
        let keys = Keys::public();
        let (n, kappa) = (64, 32);
        let clean = codeword(n, kappa);
        assert_eq!(audit(&keys, &HaarSisTree::commit(&keys, &clean).commitment(), &clean, kappa), Some(Audit::Codeword));
        let radius = (n - kappa) / 2;
        for e in [1, 2, 7, radius] {
            let support: Vec<usize> = (0..e).map(|j| (5 + 11 * j) % n).collect();
            let mut word = clean.clone();
            for (j, &i) in support.iter().enumerate() {
                word[i] = word[i].add(G::from_u64(1 + 977 * j as u64));
            }
            let com = HaarSisTree::commit(&keys, &word).commitment();
            let mut sorted = support.clone();
            sorted.sort_unstable();
            assert_eq!(
                audit(&keys, &com, &word, kappa),
                Some(Audit::Corrected { codeword: clean.clone(), support: sorted })
            );
            // a word that is not the committed one is not audited at all
            assert_eq!(audit(&keys, &com, &clean, kappa), None);
        }
        // one past the radius: refused, never mis-corrected
        let mut word = clean.clone();
        for j in 0..radius + 1 {
            let i = (3 + 5 * j) % n;
            word[i] = word[i].add(G::from_u64(2 + j as u64));
        }
        let com = HaarSisTree::commit(&keys, &word).commitment();
        assert_eq!(audit(&keys, &com, &word, kappa), Some(Audit::BeyondUniqueRadius));
    }
}
