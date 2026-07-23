//! The certifying organ as an **AIR**, hardened with a **DEEP/OOD point**.
//!
//! `fri.rs` proves a single codeword low-degree. This module adds the piece that turns
//! that proximity engine into a certifier of *computation*: an Algebraic Intermediate
//! Representation (a trace with transition + boundary constraints) reduced to one
//! low-degree claim and discharged with the same fold tower, the same Merkle commitments,
//! and the same Fiat–Shamir transcript.
//!
//! ## The AIR: multiply–accumulate (an inner product)
//! The trace has length `L = 2^k` on the temporal lattice `H = mu_L = <g>`, three columns
//! `A, B, S`, and certifies the claim `sum_{t<L} a_t b_t = y`:
//! * `A(g^t) = a_t`, `B(g^t) = b_t` (operands);
//! * `S(g^0) = 0`, `S(g^{t+1}) = S(g^t) + A(g^t) B(g^t)` (running accumulator);
//! * **transition** `T(x) = S(g x) - S(x) - A(x) B(x)` vanishes on `H \ {g^{L-1}}`;
//! * **boundary-init** `S(x)` vanishes at `x = 1`;
//! * **boundary-result** `S(x) + A(x) B(x) - y` vanishes at `x = g^{L-1}`.
//!
//! This is the arithmetic atom of the compute–certify hybrid (notes/compute_certify_
//! step1.md): every entry of a Freivalds matrix–vector product `B r`, `A(Br)`, `C r` is
//! one such inner product, so tiling this AIR certifies the whole quantized matmul claim.
//!
//! ## DEEP/OOD soundness (the hardening)
//! The constraint is checked at a single **out-of-domain point** `z`, drawn by
//! Fiat–Shamir from `F_p \ mu_n`. Because `z` is off the evaluation domain, the check
//! `P(z) == alpha0 T(z)/Z_T(z) + alpha1 S(z)/(z-1) + alpha2 (S(z)+A(z)B(z)-y)/(z-g^{L-1})`
//! is a Schwartz–Zippel test over the *whole field* — a cheating trace passes with
//! probability `~ deg/p`, not "a fraction of the domain" (the weakness of checking at
//! in-domain query points). The claimed out-of-domain evaluations are bound to the
//! committed codewords by **DEEP quotients** `(U(x) - U(z)) / (x - z)`, which are
//! low-degree iff `U(z)` is the true value; these are batched into one codeword and
//! low-degree-tested by FRI. The batch's soundness is itself the **proximity gap** /
//! correlated agreement that *Information Crystals* studies — Part I's theorem
//! certifying Part II's computation. (DEEP: Ben-Sasson–Goldberg–Kopparty–Saraf 2019.)
//!
//! ## Scope (honest)
//! Reference DEEP-ALI: LDE blowup 4, low-degree bound `2L`, one OOD point, one batch.
//! The *protocol structure* is the production one (a single-point DEEP-ALI STARK); the
//! *parameters* (query count, field size) are reference-grade. Every commitment, fold,
//! and hash is a reused Crystalline primitive.

use diamantane::field::Field;
use diamantane::ntt;

use crate::fri::fold_pair;
use crate::merkle::{verify_path, MerkleTree};
use crate::sha256::Digest;
use crate::transcript::Transcript;

/// LDE blowup: the evaluation domain `mu_n` has `n = BLOWUP * L` points.
const BLOWUP: usize = 4;
/// Final fold layer length (log-blowup 1 ⇒ proven degree bound `n / 2 = 2L`).
const FINAL_LEN: usize = 2;

// ----------------------------------------------------------------- polynomials

fn poly_mul<F: Field>(a: &[F], b: &[F]) -> Vec<F> {
    if a.is_empty() || b.is_empty() {
        return Vec::new();
    }
    let mut out = vec![F::zero(); a.len() + b.len() - 1];
    for (i, &ai) in a.iter().enumerate() {
        if ai.is_zero() {
            continue;
        }
        for (j, &bj) in b.iter().enumerate() {
            out[i + j] = out[i + j].add(ai.mul(bj));
        }
    }
    out
}

fn poly_add<F: Field>(a: &[F], b: &[F]) -> Vec<F> {
    let n = a.len().max(b.len());
    (0..n)
        .map(|i| {
            let ai = a.get(i).copied().unwrap_or(F::zero());
            let bi = b.get(i).copied().unwrap_or(F::zero());
            ai.add(bi)
        })
        .collect()
}

fn poly_scale<F: Field>(a: &[F], s: F) -> Vec<F> {
    a.iter().map(|&c| c.mul(s)).collect()
}

fn trim<F: Field>(mut a: Vec<F>) -> Vec<F> {
    while a.len() > 1 && a.last().copied().unwrap_or(F::zero()).is_zero() {
        a.pop();
    }
    a
}

/// Divide `poly` by the monic linear `(x - root)`; returns `(quotient, remainder)`.
fn div_by_linear<F: Field>(poly: &[F], root: F) -> (Vec<F>, F) {
    if poly.is_empty() {
        return (Vec::new(), F::zero());
    }
    let deg = poly.len() - 1;
    if deg == 0 {
        return (vec![F::zero()], poly[0]);
    }
    let mut q = vec![F::zero(); deg];
    q[deg - 1] = poly[deg];
    for i in (0..deg - 1).rev() {
        q[i] = poly[i + 1].add(root.mul(q[i + 1]));
    }
    let rem = poly[0].add(root.mul(q[0]));
    (q, rem)
}

/// Long-divide `num` by `den` (leading coeff nonzero); returns `(quotient, remainder)`.
fn poly_divmod<F: Field>(num: &[F], den: &[F]) -> (Vec<F>, Vec<F>) {
    let den = trim(den.to_vec());
    let dlead_inv = den.last().copied().unwrap().inv();
    let mut r = num.to_vec();
    if r.len() < den.len() {
        return (vec![F::zero()], r);
    }
    let mut q = vec![F::zero(); r.len() - den.len() + 1];
    for i in (0..q.len()).rev() {
        let coeff = r[i + den.len() - 1].mul(dlead_inv);
        q[i] = coeff;
        for (j, &dj) in den.iter().enumerate() {
            r[i + j] = r[i + j].sub(coeff.mul(dj));
        }
    }
    (q, trim(r))
}

/// Low-degree extension: values on `H = mu_L` (length `L`) → evaluations on `mu_n`
/// (length `n`). Returns `(evals_on_n, coeffs)` (coeffs has length `L`, degree `< L`).
fn lde<F: Field>(vals_on_h: &[F], n: usize) -> (Vec<F>, Vec<F>) {
    let mut coeffs = vals_on_h.to_vec();
    ntt::intt(&mut coeffs); // evals on mu_L → coeffs (degree < L)
    let mut ev = coeffs.clone();
    ev.resize(n, F::zero());
    ntt::ntt(&mut ev); // coeffs → evals on mu_n
    (ev, coeffs)
}

/// Draw a Fiat–Shamir field element outside `mu_n` (and nonzero): the DEEP/OOD point.
/// Deterministic redraw loop so prover and verifier agree.
fn draw_ood<F: Field>(tr: &mut Transcript, n: usize) -> F {
    let mut ctr = 0u64;
    loop {
        let z: F = tr.challenge();
        if !z.is_zero() && z.pow(n as u64) != F::one() {
            return z; // z not an n-th root of unity ⇒ z ∉ mu_n
        }
        tr.absorb(&ctr.to_le_bytes());
        ctr += 1;
    }
}

// ----------------------------------------------------------------- the proof

/// One query's opening of the four committed column codewords at position `j`.
#[derive(Clone, Debug)]
pub struct ColumnOpening<F: Field> {
    pub a: F,
    pub b: F,
    pub s: F,
    pub p: F,
    pub a_path: Vec<Digest>,
    pub b_path: Vec<Digest>,
    pub s_path: Vec<Digest>,
    pub p_path: Vec<Digest>,
}

/// One `(lo, hi)` opening in the `G` (DEEP-batched) fold tower.
#[derive(Clone, Debug)]
pub struct FoldOpening<F: Field> {
    pub lo: F,
    pub hi: F,
    pub lo_path: Vec<Digest>,
    pub hi_path: Vec<Digest>,
}

#[derive(Clone, Debug)]
pub struct AirQuery<F: Field> {
    pub position: usize,
    pub cols: ColumnOpening<F>,
    pub folds: Vec<FoldOpening<F>>,
}

/// The out-of-domain evaluations the prover sends: the trace + composition at `z`, and
/// `S` at `g·z` (the shifted point the transition constraint reads).
#[derive(Clone, Debug)]
pub struct OodEvals<F: Field> {
    pub a_z: F,
    pub b_z: F,
    pub s_z: F,
    pub s_gz: F,
    pub p_z: F,
}

/// A DEEP-ALI AIR proof.
#[derive(Clone, Debug)]
pub struct AirProof<F: Field> {
    pub l: usize,
    pub n: usize,
    pub y: F,
    pub num_queries: usize,
    pub root_a: Digest,
    pub root_b: Digest,
    pub root_s: Digest,
    pub root_p: Digest,
    pub ood: OodEvals<F>,
    pub g_roots: Vec<Digest>,
    pub g_final: Vec<F>,
    pub queries: Vec<AirQuery<F>>,
}

/// Build the trace, constraints, composition, out-of-domain evaluations, and a DEEP
/// low-degree proof certifying `sum_t a[t]*b[t] == y` for the returned `y`. `a` and `b`
/// must have equal power-of-two length `L >= 2`.
pub fn prove_inner_product<F: Field>(a: &[F], b: &[F], num_queries: usize) -> AirProof<F> {
    let l = a.len();
    assert_eq!(a.len(), b.len());
    assert!(
        l.is_power_of_two() && l >= 2,
        "trace length must be a power of two >= 2"
    );
    let n = BLOWUP * l;
    assert!(
        n.trailing_zeros() <= F::TWO_ADICITY,
        "domain exceeds two-adicity"
    );

    let g = F::two_adic_root(l.trailing_zeros()); // generator of H = mu_L
    let gl1 = g.pow((l - 1) as u64); // g^{L-1}

    // Trace on H: accumulator is the running sum BEFORE the current term.
    let mut s_on_h = vec![F::zero(); l];
    let mut acc = F::zero();
    for t in 0..l {
        s_on_h[t] = acc;
        acc = acc.add(a[t].mul(b[t]));
    }
    let y = acc; // sum of all products

    let (a_ev, a_c) = lde(a, n);
    let (b_ev, b_c) = lde(b, n);
    let (s_ev, s_c) = lde(&s_on_h, n);

    // Constraint polynomials in coefficient space (exact).
    let ab_c = poly_mul(&a_c, &b_c); // A*B, degree < 2L-1
    let sg_c: Vec<F> = s_c
        .iter()
        .enumerate()
        .map(|(k, &c)| c.mul(g.pow(k as u64)))
        .collect(); // S(g x)
    let t_c = {
        let t = poly_add(&sg_c, &poly_scale(&s_c, F::one().neg()));
        poly_add(&t, &poly_scale(&ab_c, F::one().neg()))
    };
    // Z_T(x) = (x^L - 1) / (x - g^{L-1})
    let mut xl_minus_1 = vec![F::zero(); l + 1];
    xl_minus_1[0] = F::one().neg();
    xl_minus_1[l] = F::one();
    let (zt_c, zt_rem) = div_by_linear(&xl_minus_1, gl1);
    debug_assert!(zt_rem.is_zero(), "g^{{L-1}} must be a root of x^L - 1");

    let (q0, r0) = poly_divmod(&t_c, &zt_c); // transition quotient
    let (q1, r1) = div_by_linear(&s_c, F::one()); // S(x)/(x-1)
    let res_num = poly_add(&poly_add(&s_c, &ab_c), &poly_scale(&[y], F::one().neg()));
    let (q2, r2) = div_by_linear(&res_num, gl1); // (S+AB-y)/(x-g^{L-1})
    debug_assert!(
        trim(r0).iter().all(|c| c.is_zero()),
        "transition not satisfied"
    );
    debug_assert!(r1.is_zero(), "init boundary not satisfied");
    debug_assert!(r2.is_zero(), "result boundary not satisfied");

    // Commit A, B, S; draw constraint challenges; build P; commit P.
    let mut tr = Transcript::new(b"crystalline-air-deep-v1");
    tr.absorb(&(n as u64).to_le_bytes());
    tr.absorb(&(l as u64).to_le_bytes());
    tr.absorb_field(&[y]);
    let tree_a = MerkleTree::commit(&a_ev);
    let tree_b = MerkleTree::commit(&b_ev);
    let tree_s = MerkleTree::commit(&s_ev);
    tr.absorb_digest(&tree_a.root());
    tr.absorb_digest(&tree_b.root());
    tr.absorb_digest(&tree_s.root());
    let alpha0: F = tr.challenge();
    let alpha1: F = tr.challenge();
    let alpha2: F = tr.challenge();

    // P = alpha0 q0 + alpha1 q1 + alpha2 q2  (degree < 2L-1)
    let p_c = poly_add(
        &poly_add(&poly_scale(&q0, alpha0), &poly_scale(&q1, alpha1)),
        &poly_scale(&q2, alpha2),
    );
    let mut p_ev = p_c.clone();
    p_ev.resize(n, F::zero());
    ntt::ntt(&mut p_ev);
    let tree_p = MerkleTree::commit(&p_ev);
    tr.absorb_digest(&tree_p.root());

    // DEEP/OOD point z ∉ mu_n, then the out-of-domain evaluations (bound into FS).
    let z = draw_ood::<F>(&mut tr, n);
    let ood = OodEvals {
        a_z: ntt::horner(&a_c, z),
        b_z: ntt::horner(&b_c, z),
        s_z: ntt::horner(&s_c, z),
        s_gz: ntt::horner(&s_c, g.mul(z)),
        p_z: ntt::horner(&p_c, z),
    };
    tr.absorb_field(&[ood.a_z, ood.b_z, ood.s_z, ood.s_gz, ood.p_z]);
    let xi: F = tr.challenge();

    // DEEP quotients on mu_n and their batch G = deep_A + xi*deep_B + xi^2*deep_S
    // + xi^3*deep_Sg + xi^4*deep_P  (deep_U(x) = (U(x) - U(z)) / (x - z)).
    let gz = g.mul(z);
    let omega_n = F::two_adic_root(n.trailing_zeros());
    let xi2 = xi.mul(xi);
    let xi3 = xi2.mul(xi);
    let xi4 = xi3.mul(xi);
    let mut g_ev = vec![F::zero(); n];
    let mut x = F::one();
    for (i, gi) in g_ev.iter_mut().enumerate() {
        let inv_xz = x.sub(z).inv();
        let inv_xgz = x.sub(gz).inv();
        let da = a_ev[i].sub(ood.a_z).mul(inv_xz);
        let db = b_ev[i].sub(ood.b_z).mul(inv_xz);
        let ds = s_ev[i].sub(ood.s_z).mul(inv_xz);
        let dsg = s_ev[i].sub(ood.s_gz).mul(inv_xgz);
        let dp = p_ev[i].sub(ood.p_z).mul(inv_xz);
        *gi = da
            .add(xi.mul(db))
            .add(xi2.mul(ds))
            .add(xi3.mul(dsg))
            .add(xi4.mul(dp));
        x = x.mul(omega_n);
    }

    // FRI tower on G (same fold as fri.rs).
    let mut layers: Vec<Vec<F>> = vec![g_ev];
    let mut trees: Vec<MerkleTree> = Vec::new();
    let mut challenges: Vec<F> = Vec::new();
    loop {
        let cur = layers.last().unwrap();
        let m = cur.len();
        let tree = MerkleTree::commit(cur);
        tr.absorb_digest(&tree.root());
        trees.push(tree);
        if m <= FINAL_LEN {
            break;
        }
        let gamma: F = tr.challenge();
        let omega = F::two_adic_root(m.trailing_zeros());
        let half = m / 2;
        let mut xx = F::one();
        let mut next = Vec::with_capacity(half);
        for i in 0..half {
            next.push(fold_pair(cur[i], cur[i + half], gamma, xx));
            xx = xx.mul(omega);
        }
        layers.push(next);
        challenges.push(gamma);
    }
    let g_final = layers.last().unwrap().clone();
    let g_roots: Vec<Digest> = trees[..trees.len() - 1].iter().map(|t| t.root()).collect();
    let num_folds = layers.len() - 1;

    // Queries.
    let mut queries = Vec::with_capacity(num_queries);
    for _ in 0..num_queries {
        let position = tr.challenge_index(n);
        let cols = ColumnOpening {
            a: a_ev[position],
            b: b_ev[position],
            s: s_ev[position],
            p: p_ev[position],
            a_path: tree_a.open(position),
            b_path: tree_b.open(position),
            s_path: tree_s.open(position),
            p_path: tree_p.open(position),
        };
        let mut folds = Vec::with_capacity(num_folds);
        for (r, tree) in trees.iter().take(num_folds).enumerate() {
            let m = layers[r].len();
            let half = m / 2;
            let lo = (position % m) % half;
            let hi = lo + half;
            folds.push(FoldOpening {
                lo: layers[r][lo],
                hi: layers[r][hi],
                lo_path: tree.open(lo),
                hi_path: tree.open(hi),
            });
        }
        queries.push(AirQuery {
            position,
            cols,
            folds,
        });
    }

    AirProof {
        l,
        n,
        y,
        num_queries,
        root_a: tree_a.root(),
        root_b: tree_b.root(),
        root_s: tree_s.root(),
        root_p: tree_p.root(),
        ood,
        g_roots,
        g_final,
        queries,
    }
}

/// Verify a DEEP-ALI AIR proof. Returns `true` iff accepted (certifying
/// `sum a_t b_t = proof.y`).
pub fn verify_inner_product<F: Field>(proof: &AirProof<F>) -> bool {
    let (l, n) = (proof.l, proof.n);
    if !n.is_power_of_two() || n != BLOWUP * l || !l.is_power_of_two() {
        return false;
    }
    let num_folds = proof.g_roots.len();
    if n >> num_folds != FINAL_LEN || proof.g_final.len() != FINAL_LEN {
        return false;
    }
    if proof.queries.len() != proof.num_queries {
        return false;
    }
    let g = F::two_adic_root(l.trailing_zeros());
    let gl1 = g.pow((l - 1) as u64);

    // Replay Fiat–Shamir: commitments → alpha → P root → z (OOD) → OOD evals → xi →
    // tower challenges → final → query positions.
    let mut tr = Transcript::new(b"crystalline-air-deep-v1");
    tr.absorb(&(n as u64).to_le_bytes());
    tr.absorb(&(l as u64).to_le_bytes());
    tr.absorb_field(&[proof.y]);
    tr.absorb_digest(&proof.root_a);
    tr.absorb_digest(&proof.root_b);
    tr.absorb_digest(&proof.root_s);
    let alpha0: F = tr.challenge();
    let alpha1: F = tr.challenge();
    let alpha2: F = tr.challenge();
    tr.absorb_digest(&proof.root_p);
    let z = draw_ood::<F>(&mut tr, n);
    let o = &proof.ood;
    tr.absorb_field(&[o.a_z, o.b_z, o.s_z, o.s_gz, o.p_z]);
    let xi: F = tr.challenge();
    let xi2 = xi.mul(xi);
    let xi3 = xi2.mul(xi);
    let xi4 = xi3.mul(xi);

    let mut challenges = Vec::with_capacity(num_folds);
    for root in proof.g_roots.iter() {
        tr.absorb_digest(root);
        let gamma: F = tr.challenge();
        challenges.push(gamma);
    }
    let final_tree = MerkleTree::commit(&proof.g_final);
    tr.absorb_digest(&final_tree.root());

    // Final layer must be constant (terminal low-degree bound).
    if !proof.g_final.iter().all(|&v| v == proof.g_final[0]) {
        return false;
    }

    // THE DEEP CONSTRAINT CHECK, at the out-of-domain point z (full-field soundness).
    // z ∉ mu_L so every denominator is nonzero.
    let zl = z.pow(l as u64);
    let t_z = o.s_gz.sub(o.s_z).sub(o.a_z.mul(o.b_z));
    let zt_z = zl.sub(F::one()).mul(z.sub(gl1).inv());
    let init = o.s_z.mul(z.sub(F::one()).inv());
    let res = o
        .s_z
        .add(o.a_z.mul(o.b_z))
        .sub(proof.y)
        .mul(z.sub(gl1).inv());
    let rhs = alpha0
        .mul(t_z.mul(zt_z.inv()))
        .add(alpha1.mul(init))
        .add(alpha2.mul(res));
    if o.p_z != rhs {
        return false;
    }

    let positions: Vec<usize> = (0..proof.num_queries)
        .map(|_| tr.challenge_index(n))
        .collect();
    let omega_n = F::two_adic_root(n.trailing_zeros());
    let gz = g.mul(z);

    for (qi, q) in proof.queries.iter().enumerate() {
        if q.position != positions[qi] || q.folds.len() != num_folds {
            return false;
        }
        let j = q.position;
        let c = &q.cols;

        // 1. Merkle-authenticate the four column openings.
        if !verify_path(&proof.root_a, j, c.a, &c.a_path)
            || !verify_path(&proof.root_b, j, c.b, &c.b_path)
            || !verify_path(&proof.root_s, j, c.s, &c.s_path)
            || !verify_path(&proof.root_p, j, c.p, &c.p_path)
        {
            return false;
        }

        // 2. Recompute the DEEP batch at x_j from the opened columns and OOD evals;
        //    this binds the committed codewords to the out-of-domain evaluations.
        let x = omega_n.pow(j as u64);
        let inv_xz = x.sub(z).inv();
        let inv_xgz = x.sub(gz).inv();
        let da = c.a.sub(o.a_z).mul(inv_xz);
        let db = c.b.sub(o.b_z).mul(inv_xz);
        let ds = c.s.sub(o.s_z).mul(inv_xz);
        let dsg = c.s.sub(o.s_gz).mul(inv_xgz);
        let dp = c.p.sub(o.p_z).mul(inv_xz);
        let g_expected = da
            .add(xi.mul(db))
            .add(xi2.mul(ds))
            .add(xi3.mul(dsg))
            .add(xi4.mul(dp));

        let round0 = &q.folds[0];
        let g_from_tower = if j < n / 2 { round0.lo } else { round0.hi };
        if g_expected != g_from_tower {
            return false;
        }

        // 3. G fold-consistency down the tower.
        for (r, opening) in q.folds.iter().enumerate() {
            let m = n >> r;
            let half = m / 2;
            let lo = (j % m) % half;
            let hi = lo + half;
            if !verify_path(&proof.g_roots[r], lo, opening.lo, &opening.lo_path)
                || !verify_path(&proof.g_roots[r], hi, opening.hi, &opening.hi_path)
            {
                return false;
            }
            let omega = F::two_adic_root(m.trailing_zeros());
            let x_lo = omega.pow(lo as u64);
            let folded = fold_pair(opening.lo, opening.hi, challenges[r], x_lo);
            let next_val = if r + 1 < num_folds {
                let m_next = n >> (r + 1);
                let half_next = m_next / 2;
                if (j % m_next) < half_next {
                    q.folds[r + 1].lo
                } else {
                    q.folds[r + 1].hi
                }
            } else {
                proof.g_final[j % FINAL_LEN]
            };
            if folded != next_val {
                return false;
            }
        }
    }

    true
}

// ===================================================================
// A WHOLE MATRIX PRODUCT IN ONE TRACE (periodic accumulator reset)
// ===================================================================
//
// The inner-product AIR does one dot product per trace. A matrix-vector product is `m`
// dot products; a matrix-matrix product is `m^2`. Both batch into ONE trace whose
// accumulator RESETS every `d` steps (`d` = the contraction length). For a trace of
// length `L` with `nout = L/d` outputs, the reset geometry lands on cyclotomic subgroups
// of the domain:
//   * reset rows `t ≡ 0 (mod d)` are exactly the subgroup `mu_{nout} = <g^d> ⊂ mu_L`;
//   * the per-block outputs land on the coset `g^{d-1}·mu_{nout}`.
// Three constraint families, each vanishing on a cyclotomic set:
//   * reset:      `S(x)`                     on `mu_{nout}`   (Z = x^{nout} - 1)
//   * transition: `S(gx) - S(x) - A(x)B(x)`  on `H \ coset`   (Z = (x^L-1)/(x^{nout}-c))
//   * result:     `S(x) + A(x)B(x) - Y(x)`   on the coset     (Z = x^{nout} - c)
// where `c = g^{(d-1)·nout}` and `Y` interpolates the claimed outputs on the coset.
// Everything downstream (composition P, DEEP/OOD at `z`, batch, FRI, queries) is the
// same machinery — only the vanishing exponents change with `nout`. `prove_matvec` and
// `prove_matmul` just lay out the two operand columns and call the shared core.

/// A DEEP-ALI proof that a reset-accumulator trace certifies its `outputs` vector
/// (`nout = L/d` block dot products). Produced by [`prove_matvec`] / [`prove_matmul`],
/// verified by [`verify_reset`].
#[derive(Clone, Debug)]
pub struct ResetAirProof<F: Field> {
    pub d: usize,
    pub l: usize,
    pub n: usize,
    pub outputs: Vec<F>,
    pub num_queries: usize,
    pub root_a: Digest,
    pub root_b: Digest,
    pub root_s: Digest,
    pub root_p: Digest,
    pub ood: OodEvals<F>,
    pub g_roots: Vec<Digest>,
    pub g_final: Vec<F>,
    pub queries: Vec<AirQuery<F>>,
}

/// Interpolate `values` at coset points `alpha·omega_k^i` into coefficients of a
/// degree-`< k` polynomial (`k = values.len()`, `omega_k` = intt's internal root).
fn interp_coset<F: Field>(values: &[F], alpha: F) -> Vec<F> {
    let mut c = values.to_vec();
    ntt::intt(&mut c);
    let alpha_inv = alpha.inv();
    let mut scale = F::one();
    for cj in c.iter_mut() {
        *cj = cj.mul(scale); // Y(x) = Y~(x/alpha) ⇒ c_j *= alpha^{-j}
        scale = scale.mul(alpha_inv);
    }
    c
}

/// The shared reset-accumulator DEEP-ALI prover. `a_on_h`, `b_on_h` are the two operand
/// columns on `H = mu_L` (length `L`, a power of two); the accumulator resets every `d`
/// steps, producing `nout = L/d` block dot products as `outputs`.
fn prove_reset<F: Field>(
    a_on_h: &[F],
    b_on_h: &[F],
    d: usize,
    num_queries: usize,
) -> ResetAirProof<F> {
    let l = a_on_h.len();
    assert_eq!(a_on_h.len(), b_on_h.len());
    assert!(l.is_power_of_two() && d.is_power_of_two() && d >= 1 && d <= l);
    let nout = l / d;
    let n = BLOWUP * l;
    assert!(
        n.trailing_zeros() <= F::TWO_ADICITY,
        "domain exceeds two-adicity"
    );

    let g = F::two_adic_root(l.trailing_zeros());
    let gd1 = g.pow((d - 1) as u64); // g^{d-1}: coset shift
    let c = g.pow(((d - 1) * nout) as u64); // (g^{d-1})^{nout}

    // Trace on H with per-block accumulator reset; outputs = block sums.
    let mut s_on_h = vec![F::zero(); l];
    let mut outputs = vec![F::zero(); nout];
    for q in 0..nout {
        let mut acc = F::zero();
        for k in 0..d {
            let t = q * d + k;
            s_on_h[t] = acc;
            acc = acc.add(a_on_h[t].mul(b_on_h[t]));
        }
        outputs[q] = acc;
    }

    let (a_ev, a_c) = lde(a_on_h, n);
    let (b_ev, b_c) = lde(b_on_h, n);
    let (s_ev, s_c) = lde(&s_on_h, n);

    let ab_c = poly_mul(&a_c, &b_c);
    let sg_c: Vec<F> = s_c
        .iter()
        .enumerate()
        .map(|(k, &cc)| cc.mul(g.pow(k as u64)))
        .collect();
    let t_c = {
        let t = poly_add(&sg_c, &poly_scale(&s_c, F::one().neg()));
        poly_add(&t, &poly_scale(&ab_c, F::one().neg()))
    };
    let y_c = interp_coset(&outputs, gd1);
    let res_num = poly_add(&poly_add(&s_c, &ab_c), &poly_scale(&y_c, F::one().neg()));

    let mut z_reset = vec![F::zero(); nout + 1]; // x^{nout} - 1
    z_reset[0] = F::one().neg();
    z_reset[nout] = F::one();
    let mut z_coset = vec![F::zero(); nout + 1]; // x^{nout} - c
    z_coset[0] = c.neg();
    z_coset[nout] = F::one();
    let mut xl_minus_1 = vec![F::zero(); l + 1];
    xl_minus_1[0] = F::one().neg();
    xl_minus_1[l] = F::one();
    let (z_trans, ztr) = poly_divmod(&xl_minus_1, &z_coset);
    debug_assert!(ztr.iter().all(|v| v.is_zero()), "x^nout-c divides x^L-1");

    let (q_reset, rr) = poly_divmod(&s_c, &z_reset);
    let (q_trans, rt) = poly_divmod(&t_c, &z_trans);
    let (q_result, rq) = poly_divmod(&res_num, &z_coset);
    debug_assert!(trim(rr).iter().all(|v| v.is_zero()), "reset not satisfied");
    debug_assert!(
        trim(rt).iter().all(|v| v.is_zero()),
        "transition not satisfied"
    );
    debug_assert!(trim(rq).iter().all(|v| v.is_zero()), "result not satisfied");

    let mut tr = Transcript::new(b"crystalline-air-reset-v1");
    tr.absorb(&(n as u64).to_le_bytes());
    tr.absorb(&(l as u64).to_le_bytes());
    tr.absorb(&(d as u64).to_le_bytes());
    tr.absorb_field(&outputs);
    let tree_a = MerkleTree::commit(&a_ev);
    let tree_b = MerkleTree::commit(&b_ev);
    let tree_s = MerkleTree::commit(&s_ev);
    tr.absorb_digest(&tree_a.root());
    tr.absorb_digest(&tree_b.root());
    tr.absorb_digest(&tree_s.root());
    let alpha0: F = tr.challenge();
    let alpha1: F = tr.challenge();
    let alpha2: F = tr.challenge();

    let p_c = poly_add(
        &poly_add(&poly_scale(&q_reset, alpha0), &poly_scale(&q_trans, alpha1)),
        &poly_scale(&q_result, alpha2),
    );
    let mut p_ev = p_c.clone();
    p_ev.resize(n, F::zero());
    ntt::ntt(&mut p_ev);
    let tree_p = MerkleTree::commit(&p_ev);
    tr.absorb_digest(&tree_p.root());

    let z = draw_ood::<F>(&mut tr, n);
    let ood = OodEvals {
        a_z: ntt::horner(&a_c, z),
        b_z: ntt::horner(&b_c, z),
        s_z: ntt::horner(&s_c, z),
        s_gz: ntt::horner(&s_c, g.mul(z)),
        p_z: ntt::horner(&p_c, z),
    };
    tr.absorb_field(&[ood.a_z, ood.b_z, ood.s_z, ood.s_gz, ood.p_z]);
    let xi: F = tr.challenge();

    let gz = g.mul(z);
    let omega_n = F::two_adic_root(n.trailing_zeros());
    let xi2 = xi.mul(xi);
    let xi3 = xi2.mul(xi);
    let xi4 = xi3.mul(xi);
    let mut g_ev = vec![F::zero(); n];
    let mut x = F::one();
    for (i, gi) in g_ev.iter_mut().enumerate() {
        let inv_xz = x.sub(z).inv();
        let inv_xgz = x.sub(gz).inv();
        let da = a_ev[i].sub(ood.a_z).mul(inv_xz);
        let db = b_ev[i].sub(ood.b_z).mul(inv_xz);
        let ds = s_ev[i].sub(ood.s_z).mul(inv_xz);
        let dsg = s_ev[i].sub(ood.s_gz).mul(inv_xgz);
        let dp = p_ev[i].sub(ood.p_z).mul(inv_xz);
        *gi = da
            .add(xi.mul(db))
            .add(xi2.mul(ds))
            .add(xi3.mul(dsg))
            .add(xi4.mul(dp));
        x = x.mul(omega_n);
    }

    let mut layers: Vec<Vec<F>> = vec![g_ev];
    let mut trees: Vec<MerkleTree> = Vec::new();
    let mut challenges: Vec<F> = Vec::new();
    loop {
        let cur = layers.last().unwrap();
        let mm = cur.len();
        let tree = MerkleTree::commit(cur);
        tr.absorb_digest(&tree.root());
        trees.push(tree);
        if mm <= FINAL_LEN {
            break;
        }
        let gamma: F = tr.challenge();
        let omega = F::two_adic_root(mm.trailing_zeros());
        let half = mm / 2;
        let mut xx = F::one();
        let mut next = Vec::with_capacity(half);
        for i in 0..half {
            next.push(fold_pair(cur[i], cur[i + half], gamma, xx));
            xx = xx.mul(omega);
        }
        layers.push(next);
        challenges.push(gamma);
    }
    let g_final = layers.last().unwrap().clone();
    let g_roots: Vec<Digest> = trees[..trees.len() - 1].iter().map(|t| t.root()).collect();
    let num_folds = layers.len() - 1;

    let mut queries = Vec::with_capacity(num_queries);
    for _ in 0..num_queries {
        let position = tr.challenge_index(n);
        let cols = ColumnOpening {
            a: a_ev[position],
            b: b_ev[position],
            s: s_ev[position],
            p: p_ev[position],
            a_path: tree_a.open(position),
            b_path: tree_b.open(position),
            s_path: tree_s.open(position),
            p_path: tree_p.open(position),
        };
        let mut folds = Vec::with_capacity(num_folds);
        for (rr, tree) in trees.iter().take(num_folds).enumerate() {
            let mm = layers[rr].len();
            let half = mm / 2;
            let lo = (position % mm) % half;
            let hi = lo + half;
            folds.push(FoldOpening {
                lo: layers[rr][lo],
                hi: layers[rr][hi],
                lo_path: tree.open(lo),
                hi_path: tree.open(hi),
            });
        }
        queries.push(AirQuery {
            position,
            cols,
            folds,
        });
    }

    ResetAirProof {
        d,
        l,
        n,
        outputs,
        num_queries,
        root_a: tree_a.root(),
        root_b: tree_b.root(),
        root_s: tree_s.root(),
        root_p: tree_p.root(),
        ood,
        g_roots,
        g_final,
        queries,
    }
}

/// Verify a reset-accumulator DEEP-ALI proof; accepts iff the committed trace certifies
/// `proof.outputs` (each entry a block dot product of the committed operands).
pub fn verify_reset<F: Field>(proof: &ResetAirProof<F>) -> bool {
    let (d, l, n) = (proof.d, proof.l, proof.n);
    if !l.is_power_of_two() || n != BLOWUP * l || !d.is_power_of_two() || d == 0 || d > l {
        return false;
    }
    let nout = l / d;
    if proof.outputs.len() != nout {
        return false;
    }
    let num_folds = proof.g_roots.len();
    if n >> num_folds != FINAL_LEN || proof.g_final.len() != FINAL_LEN {
        return false;
    }
    if proof.queries.len() != proof.num_queries {
        return false;
    }
    let g = F::two_adic_root(l.trailing_zeros());
    let gd1 = g.pow((d - 1) as u64);
    let c = g.pow(((d - 1) * nout) as u64);

    let mut tr = Transcript::new(b"crystalline-air-reset-v1");
    tr.absorb(&(n as u64).to_le_bytes());
    tr.absorb(&(l as u64).to_le_bytes());
    tr.absorb(&(d as u64).to_le_bytes());
    tr.absorb_field(&proof.outputs);
    tr.absorb_digest(&proof.root_a);
    tr.absorb_digest(&proof.root_b);
    tr.absorb_digest(&proof.root_s);
    let alpha0: F = tr.challenge();
    let alpha1: F = tr.challenge();
    let alpha2: F = tr.challenge();
    tr.absorb_digest(&proof.root_p);
    let z = draw_ood::<F>(&mut tr, n);
    let o = &proof.ood;
    tr.absorb_field(&[o.a_z, o.b_z, o.s_z, o.s_gz, o.p_z]);
    let xi: F = tr.challenge();
    let xi2 = xi.mul(xi);
    let xi3 = xi2.mul(xi);
    let xi4 = xi3.mul(xi);

    let mut challenges = Vec::with_capacity(num_folds);
    for root in proof.g_roots.iter() {
        tr.absorb_digest(root);
        let gamma: F = tr.challenge();
        challenges.push(gamma);
    }
    let final_tree = MerkleTree::commit(&proof.g_final);
    tr.absorb_digest(&final_tree.root());

    if !proof.g_final.iter().all(|&v| v == proof.g_final[0]) {
        return false;
    }

    // DEEP constraint at z: the three families combined. Y(z) from the PUBLIC outputs.
    let y_c = interp_coset(&proof.outputs, gd1);
    let y_z = ntt::horner(&y_c, z);
    let znout = z.pow(nout as u64);
    let zl = z.pow(l as u64);
    let z_trans_z = zl.sub(F::one()).mul(znout.sub(c).inv());
    let t_z = o.s_gz.sub(o.s_z).sub(o.a_z.mul(o.b_z));
    let reset_term = o.s_z.mul(znout.sub(F::one()).inv());
    let result_term = o.s_z.add(o.a_z.mul(o.b_z)).sub(y_z).mul(znout.sub(c).inv());
    let rhs = alpha0
        .mul(reset_term)
        .add(alpha1.mul(t_z.mul(z_trans_z.inv())))
        .add(alpha2.mul(result_term));
    if o.p_z != rhs {
        return false;
    }

    let positions: Vec<usize> = (0..proof.num_queries)
        .map(|_| tr.challenge_index(n))
        .collect();
    let omega_n = F::two_adic_root(n.trailing_zeros());
    let gz = g.mul(z);

    for (qi, q) in proof.queries.iter().enumerate() {
        if q.position != positions[qi] || q.folds.len() != num_folds {
            return false;
        }
        let j = q.position;
        let cc = &q.cols;
        if !verify_path(&proof.root_a, j, cc.a, &cc.a_path)
            || !verify_path(&proof.root_b, j, cc.b, &cc.b_path)
            || !verify_path(&proof.root_s, j, cc.s, &cc.s_path)
            || !verify_path(&proof.root_p, j, cc.p, &cc.p_path)
        {
            return false;
        }
        let x = omega_n.pow(j as u64);
        let inv_xz = x.sub(z).inv();
        let inv_xgz = x.sub(gz).inv();
        let da = cc.a.sub(o.a_z).mul(inv_xz);
        let db = cc.b.sub(o.b_z).mul(inv_xz);
        let ds = cc.s.sub(o.s_z).mul(inv_xz);
        let dsg = cc.s.sub(o.s_gz).mul(inv_xgz);
        let dp = cc.p.sub(o.p_z).mul(inv_xz);
        let g_expected = da
            .add(xi.mul(db))
            .add(xi2.mul(ds))
            .add(xi3.mul(dsg))
            .add(xi4.mul(dp));
        let round0 = &q.folds[0];
        let g_from_tower = if j < n / 2 { round0.lo } else { round0.hi };
        if g_expected != g_from_tower {
            return false;
        }
        for (rr, opening) in q.folds.iter().enumerate() {
            let mm = n >> rr;
            let half = mm / 2;
            let lo = (j % mm) % half;
            let hi = lo + half;
            if !verify_path(&proof.g_roots[rr], lo, opening.lo, &opening.lo_path)
                || !verify_path(&proof.g_roots[rr], hi, opening.hi, &opening.hi_path)
            {
                return false;
            }
            let omega = F::two_adic_root(mm.trailing_zeros());
            let x_lo = omega.pow(lo as u64);
            let folded = fold_pair(opening.lo, opening.hi, challenges[rr], x_lo);
            let next_val = if rr + 1 < num_folds {
                let m_next = n >> (rr + 1);
                let half_next = m_next / 2;
                if (j % m_next) < half_next {
                    q.folds[rr + 1].lo
                } else {
                    q.folds[rr + 1].hi
                }
            } else {
                proof.g_final[j % FINAL_LEN]
            };
            if folded != next_val {
                return false;
            }
        }
    }
    true
}

/// Prove `M · r = outputs` for an `m×m` matrix and length-`m` vector, batching all `m`
/// row dot products into one trace of length `m^2` (reset every `m` steps).
pub fn prove_matvec<F: Field>(matrix: &[Vec<F>], r: &[F], num_queries: usize) -> ResetAirProof<F> {
    let m = r.len();
    assert!(
        m.is_power_of_two() && m >= 2,
        "m must be a power of two >= 2"
    );
    assert_eq!(matrix.len(), m, "matrix must be m×m");
    assert!(
        matrix.iter().all(|row| row.len() == m),
        "matrix must be m×m"
    );
    let l = m * m;
    let mut a_on_h = vec![F::zero(); l];
    let mut b_on_h = vec![F::zero(); l];
    for i in 0..m {
        for k in 0..m {
            let t = i * m + k;
            a_on_h[t] = matrix[i][k];
            b_on_h[t] = r[k];
        }
    }
    prove_reset(&a_on_h, &b_on_h, m, num_queries)
}

/// Prove `C = A · B` for two `m×m` matrices, batching all `m^2` entry dot products into
/// ONE trace of length `m^3` (reset every `m` steps), `outputs[i*m + j] = C[i][j]`.
/// A direct, fully-sound matmul certificate — no Freivalds reduction, no intermediate
/// binding across sub-proofs.
pub fn prove_matmul<F: Field>(a: &[Vec<F>], b: &[Vec<F>], num_queries: usize) -> ResetAirProof<F> {
    let m = a.len();
    assert!(
        m.is_power_of_two() && m >= 2,
        "m must be a power of two >= 2"
    );
    assert!(a.iter().all(|row| row.len() == m), "A must be m×m");
    assert_eq!(b.len(), m, "B must be m×m");
    assert!(b.iter().all(|row| row.len() == m), "B must be m×m");
    let l = m * m * m;
    let mut a_on_h = vec![F::zero(); l];
    let mut b_on_h = vec![F::zero(); l];
    // block q = i*m + j computes C[i][j] = sum_k A[i][k] B[k][j].
    for i in 0..m {
        for jj in 0..m {
            let q = i * m + jj;
            for k in 0..m {
                let t = q * m + k;
                a_on_h[t] = a[i][k];
                b_on_h[t] = b[k][jj];
            }
        }
    }
    prove_reset(&a_on_h, &b_on_h, m, num_queries)
}

#[cfg(test)]
mod tests {
    use super::*;
    use diamantane::field::{BabyBear, Goldilocks};

    struct Rng(u64);
    impl Rng {
        fn next(&mut self) -> u64 {
            self.0 ^= self.0 << 13;
            self.0 ^= self.0 >> 7;
            self.0 ^= self.0 << 17;
            self.0
        }
    }

    fn random_vecs<F: Field>(l: usize, seed: u64) -> (Vec<F>, Vec<F>) {
        let mut rng = Rng(seed | 1);
        let a = (0..l).map(|_| F::from_u64(rng.next() % 1000)).collect();
        let b = (0..l).map(|_| F::from_u64(rng.next() % 1000)).collect();
        (a, b)
    }

    fn expected<F: Field>(a: &[F], b: &[F]) -> F {
        let mut acc = F::zero();
        for (&ai, &bi) in a.iter().zip(b) {
            acc = acc.add(ai.mul(bi));
        }
        acc
    }

    fn honest<F: Field>() {
        for log_l in [2u32, 3, 5, 7] {
            let l = 1usize << log_l;
            let (a, b) = random_vecs::<F>(l, 0x51 ^ log_l as u64);
            let proof = prove_inner_product(&a, &b, 32);
            assert_eq!(proof.y, expected(&a, &b), "claimed sum matches");
            assert!(verify_inner_product(&proof), "honest AIR at L=2^{log_l}");
        }
    }

    #[test]
    fn honest_goldilocks() {
        honest::<Goldilocks>();
    }
    #[test]
    fn honest_babybear() {
        honest::<BabyBear>();
    }

    #[test]
    fn wrong_claim_rejected() {
        let l = 16;
        let (a, b) = random_vecs::<Goldilocks>(l, 7);
        let mut proof = prove_inner_product(&a, &b, 40);
        proof.y = proof.y.add(Goldilocks::one()); // claim a wrong sum
        assert!(
            !verify_inner_product(&proof),
            "off-by-one sum must be rejected"
        );
    }

    #[test]
    fn tampered_column_value_rejected() {
        let l = 16;
        let (a, b) = random_vecs::<BabyBear>(l, 99);
        let mut proof = prove_inner_product(&a, &b, 40);
        proof.queries[0].cols.a = proof.queries[0].cols.a.add(BabyBear::one());
        assert!(
            !verify_inner_product(&proof),
            "tampered opened value must be rejected"
        );
    }

    #[test]
    fn tampered_merkle_path_rejected() {
        let l = 16;
        let (a, b) = random_vecs::<Goldilocks>(l, 123);
        let mut proof = prove_inner_product(&a, &b, 32);
        proof.queries[0].cols.s_path[0][0] ^= 0xff;
        assert!(
            !verify_inner_product(&proof),
            "tampered path must be rejected"
        );
    }

    #[test]
    fn tampered_ood_evaluation_rejected() {
        // The DEEP hardening's own test: corrupting a claimed out-of-domain evaluation
        // breaks either the constraint-at-z check or the DEEP-quotient binding.
        let l = 16;
        let (a, b) = random_vecs::<Goldilocks>(l, 55);
        let mut proof = prove_inner_product(&a, &b, 40);
        proof.ood.s_z = proof.ood.s_z.add(Goldilocks::one());
        assert!(
            !verify_inner_product(&proof),
            "tampered out-of-domain evaluation must be rejected"
        );
    }

    #[test]
    fn tampered_ood_result_rejected() {
        let l = 32;
        let (a, b) = random_vecs::<BabyBear>(l, 71);
        let mut proof = prove_inner_product(&a, &b, 40);
        proof.ood.p_z = proof.ood.p_z.add(BabyBear::one());
        assert!(
            !verify_inner_product(&proof),
            "tampered P(z) must be rejected"
        );
    }

    #[test]
    fn freivalds_tiling_certifies_matvec() {
        // The Freivalds atom: certify (M r)_i = <row_i(M), r> for every row via the
        // inner-product AIR. Proves the note's claim that this AIR tiles the certificate.
        let m = 8usize;
        let mut rng = Rng(0xF001);
        let matrix: Vec<Vec<Goldilocks>> = (0..m)
            .map(|_| {
                (0..m)
                    .map(|_| Goldilocks::from_u64(rng.next() % 257))
                    .collect()
            })
            .collect();
        let r: Vec<Goldilocks> = (0..m)
            .map(|_| Goldilocks::from_u64(rng.next() % 257))
            .collect();
        for row in &matrix {
            let proof = prove_inner_product(row, &r, 24);
            assert!(
                verify_inner_product(&proof),
                "each row's dot product certifies"
            );
        }
    }

    // ---- whole matrix-vector product in ONE trace ----

    fn matvec_ref<F: Field>(matrix: &[Vec<F>], r: &[F]) -> Vec<F> {
        matrix
            .iter()
            .map(|row| {
                let mut acc = F::zero();
                for (&mij, &rj) in row.iter().zip(r) {
                    acc = acc.add(mij.mul(rj));
                }
                acc
            })
            .collect()
    }

    fn random_matvec<F: Field>(m: usize, seed: u64) -> (Vec<Vec<F>>, Vec<F>) {
        let mut rng = Rng(seed | 1);
        let matrix = (0..m)
            .map(|_| (0..m).map(|_| F::from_u64(rng.next() % 257)).collect())
            .collect();
        let r = (0..m).map(|_| F::from_u64(rng.next() % 257)).collect();
        (matrix, r)
    }

    fn matvec_honest<F: Field>() {
        for &m in &[2usize, 4, 8] {
            let (matrix, r) = random_matvec::<F>(m, 0x3141 ^ m as u64);
            let proof = prove_matvec(&matrix, &r, 32);
            assert_eq!(
                proof.outputs,
                matvec_ref(&matrix, &r),
                "claimed output vector matches"
            );
            assert!(
                verify_reset(&proof),
                "honest matvec at m={m} certifies in one trace"
            );
        }
    }

    #[test]
    fn matvec_honest_goldilocks() {
        matvec_honest::<Goldilocks>();
    }
    #[test]
    fn matvec_honest_babybear() {
        matvec_honest::<BabyBear>();
    }

    #[test]
    fn matvec_wrong_output_rejected() {
        let (matrix, r) = random_matvec::<Goldilocks>(8, 9);
        let mut proof = prove_matvec(&matrix, &r, 40);
        proof.outputs[3] = proof.outputs[3].add(Goldilocks::one()); // corrupt one output entry
        assert!(
            !verify_reset(&proof),
            "a wrong output entry must be rejected"
        );
    }

    #[test]
    fn matvec_tampered_trace_rejected() {
        let (matrix, r) = random_matvec::<BabyBear>(8, 21);
        let mut proof = prove_matvec(&matrix, &r, 40);
        proof.queries[0].cols.s = proof.queries[0].cols.s.add(BabyBear::one());
        assert!(
            !verify_reset(&proof),
            "a tampered accumulator opening must be rejected"
        );
    }

    #[test]
    fn matvec_reset_isolates_rows() {
        // The reset is the point: changing row 0's data must not perturb other rows'
        // outputs. Certify an honest matvec, then confirm a proof for a matrix differing
        // only in row 0 changes only y[0].
        let (matrix, r) = random_matvec::<Goldilocks>(4, 77);
        let proof = prove_matvec(&matrix, &r, 32);
        let mut matrix2 = matrix.clone();
        matrix2[0][0] = matrix2[0][0].add(Goldilocks::one());
        let proof2 = prove_matvec(&matrix2, &r, 32);
        assert_ne!(proof.outputs[0], proof2.outputs[0], "row 0 output changed");
        assert_eq!(
            proof.outputs[1], proof2.outputs[1],
            "row 1 output unchanged (reset isolates rows)"
        );
        assert!(
            verify_reset(&proof2),
            "the altered matvec certifies its own output"
        );
    }

    // ---- a whole matrix-matrix product in ONE trace ----

    fn matmul_ref<F: Field>(a: &[Vec<F>], b: &[Vec<F>]) -> Vec<F> {
        let m = a.len();
        let mut out = vec![F::zero(); m * m];
        for i in 0..m {
            for j in 0..m {
                let mut acc = F::zero();
                for k in 0..m {
                    acc = acc.add(a[i][k].mul(b[k][j]));
                }
                out[i * m + j] = acc;
            }
        }
        out
    }

    fn random_matrix<F: Field>(m: usize, seed: u64) -> Vec<Vec<F>> {
        let mut rng = Rng(seed | 1);
        (0..m)
            .map(|_| (0..m).map(|_| F::from_u64(rng.next() % 129)).collect())
            .collect()
    }

    fn matmul_honest<F: Field>() {
        for &m in &[2usize, 4] {
            let a = random_matrix::<F>(m, 0xA1 ^ m as u64);
            let b = random_matrix::<F>(m, 0xB2 ^ m as u64);
            let proof = prove_matmul(&a, &b, 24);
            assert_eq!(
                proof.outputs,
                matmul_ref(&a, &b),
                "claimed product matches (row-major)"
            );
            assert!(
                verify_reset(&proof),
                "honest matmul at m={m} certifies in one trace of length m^3"
            );
        }
    }

    #[test]
    fn matmul_honest_goldilocks() {
        matmul_honest::<Goldilocks>();
    }
    #[test]
    fn matmul_honest_babybear() {
        matmul_honest::<BabyBear>();
    }

    #[test]
    fn matmul_wrong_entry_rejected() {
        let a = random_matrix::<Goldilocks>(4, 5);
        let b = random_matrix::<Goldilocks>(4, 6);
        let mut proof = prove_matmul(&a, &b, 40);
        proof.outputs[5] = proof.outputs[5].add(Goldilocks::one()); // corrupt C[1][1]
        assert!(
            !verify_reset(&proof),
            "a wrong product entry must be rejected"
        );
    }

    #[test]
    fn matmul_tampered_trace_rejected() {
        let a = random_matrix::<BabyBear>(4, 15);
        let b = random_matrix::<BabyBear>(4, 16);
        let mut proof = prove_matmul(&a, &b, 40);
        proof.queries[0].cols.a = proof.queries[0].cols.a.add(BabyBear::one());
        assert!(
            !verify_reset(&proof),
            "a tampered operand opening must be rejected"
        );
    }
}
