# THE COBOUNDARY THEOREM: the diffraction profile is holographic, and the flat primes are the Mersenne divisors
**2026-08-14.** Continuation of the positivity round, through the holography lens — which landed
not as metaphor but as a three-line theorem. The entire diffraction profile `S(t)` is the
derivative of a **bulk potential** along the doubling flow; the prime itself is the total bulk
action; and the flat primes are classified completely: they are the split divisors of the
Mersenne number `2^M − 1`. Every corollary verified to machine precision, including an exact
prediction about a never-before-computed cell (`experiments/coboundary_20260814.py`,
`notes/data_coboundary.txt`). HANDOFF untouched.

---

## 1. The theorem (three lines)

Define the **bulk potential** `G(s) := Π_{x∈μ_M}(1 − ζ_p^{sx})` — real and positive for `s ≠ 0`
(antipodal pairing conjugates the factors), constant on cosets of `μ_M` in `F_p^×`. The shift
identity `(1 + ζ^u) = (1 − ζ^{2u})/(1 − ζ^u)` telescopes the profile:

> **`S(t) = Π_{x∈μ_M}(1 + ζ_p^{2tx}) = G(4t)/G(2t)`** — the diffraction profile is a
> multiplicative **coboundary of the doubling map** on frequencies.

**Corollaries, all verified (errors ≤ 3·10⁻¹³):**
- **(C1)** the coboundary identity itself, at every frequency of every tested prime;
- **(C2) bulk action:** `Π_{cosets} G = Π_{u∈F_p^×}(1 − ζ_p^u) = Φ_p(1) = p` — **the prime
  factorizes as the product of the potential over the boundary cells** (verified to 12 digits);
- **(C3) orbit rule:** `Π S(2^i t) = 1` along every `⟨2⟩`-orbit — `log S` has *zero sum on
  every orbit of the doubling dynamics*, the exact cocycle-triviality statement;
- **(C4) flatness classified:** `S ≡ 1` ⟺ `2 ∈ μ_M (mod p)` ⟺ `ord_p(2) | M` ⟺
  **`p | 2^M − 1`**. Proof: `2 ∈ μ_M` makes `2t` and `4t` the same coset, so `S = G/G = 1`.
  The flat primes of level `M` are the split divisors of the Mersenne number.

## 2. The classification, checked exhaustively — and the critical prime

`2^{16} − 1 = 3·5·17·257`, so the flat primes at `M = 16` are exactly `{17, 257}` — the two
measured flat cases, now *proved to be the only ones* and confirmed by exhaustive scan of every
admissible prime below 5000. At 2-power levels the Mersenne number factors into Fermat numbers
(`2^{2^a} − 1 = F_0 F_1 ⋯ F_{a−1}`), which is *why* the flat primes looked Fermat: they are.

**The critical-prime pattern.** `2^{M/2} + 1` — when prime — is the unique flat prime sitting
**one above the positivity edge** `2^{M/2}`: forced-and-flat below the edge (17 at `M=16`; 257
at `M=32`), clean-and-flat just above it. Verified prediction at a never-computed cell:

> `W(32,1,65537) = (2^{32} + 65536)/65537 = 65,536 = comb` **exactly** (direct count matches),
> and `W(32,1,257) = 16,711,936` exactly on its flat-forced formula.

Remark with a history in it: at `M = 64` the critical prime `2^{32}+1 = 641 · 6700417` is
composite (Euler's famous factorization), so **level 64 has no clean-flat prime** — its flat
primes all sit below the edge, forced. Euler's 641 is the reason a level of the fold tower is
missing its critical point.

## 3. The holographic dictionary, now precise

| Holography | This problem — exact object |
|---|---|
| bulk | the coset lattice of `μ_M` in `F_p^×` (the tree cells) |
| bulk field/potential | `G(s)` — coset products of `(1 − ζ_p^{sx})` |
| radial/RG flow | the doubling map `t ↦ 2t` (the fold, on the frequency side) |
| boundary observable | `S(t) = G(4t)/G(2t)` — the derivative of the potential along the flow |
| total bulk action | `Π_{cells} G = p` — **the prime is the integrated bulk** |
| vacuum | the flat solution `G ≡ const` on flow orbits ⟺ `p \| 2^M − 1` |
| excitations | non-constancy of `G` along orbits; sporadic accidents = its large deviations |

None of these rows is analogy: each is an equation verified this round. The season's holographic
intuitions (tree bulk, boundary data, "the prime as the universe's size") now have one exact
instance each.

## 4. The classical anchor, and what changes for the sporadic six

`G(s)` is (the absolute value squared of half of) the value at 1 of the **Gauss period
polynomial** attached to the coset — the degree-`M` factors of `(X^p−1)/(X−1)` under the
subgroup `μ_M`, Gauss's own cyclotomy (naming from memory; flag for source check, as with all
classical attributions this week). Consequences:

- The whole `D=1` dual count is now a statement about **Gaussian-period products**:
  `W = (2^M + Σ_{t≠0} G(4t)/G(2t))/p`, with `Π G = p` as the constraint.
- **The sporadic accident question is an equidistribution question about `G`**: a sporadic
  accident is precisely a coherent deviation of the potential ratios summing to `pA(p)` — the
  arithmetic of how unevenly the prime `p` can distribute its mass among the boundary cells.
  The six sporadic primes at `M = 16` are six statements about Gauss-period unevenness.
- The orbit rule (C3) is a strong new constraint the accident sector must respect: whatever the
  resonant orbit does, its `log S` must cancel along the doubling flow — resonance peaks are
  necessarily paired with troughs on the same orbit. (Visible in retrospect in the profile data:
  large `S` values coexist with near-zero ones.)

## 5. Where this leaves the deep thread

Three rounds of this thread have now converted the `D=1` theory into closed form three times
over: the four pillars (mechanisms), the positivity floor (sector split), and the coboundary
(generating structure). The stack: **`W = comb + Perron-leakage(analytic, exact formula on flat
primes) + sporadic(= Gauss-period deviations, six primes at M=16, Liouville-bounded)`.** The
honest statement of what remains *in this thread*: prove something about the deviation of
Gauss-period products — a classical, self-contained question — and the `D=1` story is finished
end to end with no computation left in it. The prize-relevant open legs (Lemmas A/B/C of
`PROOF_CHAIN`) are unchanged by this round; what changed is that the averaging route's
arithmetic input (T2's mass sums, the audits) now has a generating-function form that classical
cyclotomy can, plausibly, evaluate outright.

## 6. Fences

The coboundary theorem and corollaries C1–C4 are proved above (elementary, self-contained) and
verified to machine precision; the `M = 32` predictions were made before computing and matched
exactly. The Gauss-period naming is from memory (flagged). The equidistribution reframing of the
sporadic sector is a reformulation, not progress on it. Nothing here proves the prize; the
`D=1` cell keeps sharpening while the `k ≥ 2` lemmas remain exactly where `PROOF_CHAIN` left
them. HANDOFF untouched per instruction.
