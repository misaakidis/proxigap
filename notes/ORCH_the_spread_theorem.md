# **UPDATE (214e043, adjudicated in `ORCH_the_pair_lemma_splits.md`): the theorem is CONFIRMED at 0
# violations over the full 715-orbit transversal and its endpoint hypothesis is proven NECESSARY
# (`t={4,5}` realizes `m_O = u` exactly when both endpoints die). §5's raw-count PAIRS ≤ MISSES
# prediction is REFUTED (evaluation pin: 715 hit, 0 missed, 4290 paired) — the exact-form conjecture
# survives untested. The stem-census confinement prediction is also refuted: W₂ > 0 is generic
# (200/200 random), so the stem route is retired as a generic tool.**
#
# THE SPREAD THEOREM: the first real theorem of the upper half. **For every syndrome `c` with
# `(c_1, c_{b+1}) ≠ (0,0)`: `Λ(c) ≤ N(c) ≤ spread(c)·C(u,b)/u`** — where `spread(c)` is the distance
# between the first and last nonzero syndrome entries — **by a two-line argument: the torus acts
# freely on locators, and the good-rotate polynomial `P̃_B(γ) = Σ_j λ_j(B)c_{b+1−j}γ^j` has support
# of width `spread(c)`, hence at most `spread` roots per orbit.** Machine-verified sharp: 4000 random
# syndromes at `(8,3,17)`, zero violations, max ratio exactly `1.0` (evaluations saturate).
# Consequences: **(1) the momentum-shell bound is PROVED EXACTLY for all spread-≤1 syndromes**
# (measured max `5 < 7` at `u=8` — with room); **(2) 1-sparse syndromes collapse to vanishing
# strata**, `N = u·Z_j` — pure Lam–Leung (explains the agent's monomial ceiling `672 = 16·42`);
# **(3) at the new `δ*` rung `u = 128`: `Λ ≤ b·C(u,b)/u = 2^{123.13} < 2^{128}` — THE BASE CASE L4
# IS CLOSED, 4.87 bits under budget, for the entire main syndrome sector, at all levels at once.**
# The Pair Lemma survives only on the interpolation from `spread·C/u` to `C/u` at spread `≥ 2`, and
# the pair-transport duality says that residue is fold decoupling.

*Analytical round on the Pair Lemma, delivered instead: a stronger unconditional theorem plus the
duality that reshapes what remains. **[P]** proved, **[M]** machine-verified this round at
`(u,b,p) = (8,3,17)`, **[M-x]** agent's prior data reinterpreted.*

---

## 1. THE DUALITY AND THE PAIR TRANSPORT

For an `a`-subset `A ⊂ μ_u`, the syndromes of errors with root set `⊇ A` form a **hyperplane**
`S_A ≤ 𝔽^{b+1}` through the origin (the map `Q ↦ window(V̂_A·Q)` is linear and injective, image of
dimension `b`), with normal vector the reversed locator coefficients of `B = A^c`. **[P]** The
torus is equivariant: `S_{γA} = T_γS_A` where `T_γ : c_t ↦ γ^tc_t`. Hence:

> **A `(c,γ)`-pair (both `B` and `γB` good) ⟺ the SAME root set `A` supports both syndromes `c` and
> `T_{γ^{−1}}c` ⟺ `c ∈ S_A ∩ T_γS_A`** — always an honest codimension-2 intersection (`S_A = S_{γA}`
> forces `γ^b = 1`, impossible for `γ ≠ 1`, `b` odd). **[P]**

**Parity splitting at `γ = −1`:** `c ∈ S_A ∩ T_{−1}S_A ⟺ c_even ∈ S_A` AND `c_odd ∈ S_A`
separately. Pure-parity syndromes are fold-invariant and descend to the `u/2` problem
(exponentially small counts); mixed-parity pairs require one root set to serve two independent
half-syndromes — a fold-DECOUPLING statement. Pairs at `γ` of order `2^ℓ` are the depth-`ℓ`
analogue. **The Pair Lemma is fold decoupling, stratified by the 2-adic order of `γ`.** **[P — the
equivalences; the decoupling itself open]**

## 2. THE SPREAD THEOREM

For `c ≠ 0` let `s(c) ≤ e(c)` be the first and last indices with `c_t ≠ 0`, `spread := e − s`.

> **Theorem.** For any orbit `O` with representative `B`: the good rotates are the `μ_u`-roots of
> `P̃_B(γ) = Σ_{j=0}^{b} λ_j(B)\,c_{b+1−j}\,γ^j`, whose support lies in `[b+1−e, b+1−s]` — width
> `spread(c)`. If `c_1 ≠ 0` or `c_{b+1} ≠ 0`, the extreme coefficient involves `λ_0 = 1` or
> `λ_b = ±∏B ≠ 0`, so `P̃_B ≢ 0` on every orbit, and dividing by `γ^{b+1−e}`:
> **`m_O ≤ spread(c)`, hence `Λ(c) ≤ N(c) ≤ spread(c)·C(u,b)/u`.**
> For 1-sparse `c` (spread 0): `m_O ∈ {0, u}` and `N = u·Z_j`, `Z_j` the vanishing stratum
> `#{B : λ_j(B) = 0}` — a Lam–Leung object. For `c` supported strictly inside the window, add the
> joint-vanishing stratum term `u·#{B : λ_j(B) = 0 ∀j ∈ supp}` (empty when either endpoint is
> live). **[P]**

Verification: **[M]** 4000 random syndromes, zero violations, maximum ratio `N/(spread·C/u)`
exactly `1.0` — the evaluation syndromes saturate the ceiling (`21 = 3·7`), so the theorem is
sharp as stated. Spread-1 exhaustive: max `5 ≤ 7`. 1-sparse exhaustive: `N = 0` at `u=8` (empty
strata), and the agent's `u=16` monomial ceiling `672 = 16·42` **[M-x]** is the formula `u·Z_j`
with `|Z_j| = 42` — the 1-sparse family IS the vanishing-strata family, structurally explaining
why it nearly ties the shell at small `u` (`42` vs `⌈715/16⌉ = 45`) and cannot at scale
(`u·2^{u/2}` vs `2^{u−2\log u}`).

Two refinements that come free:

- **All levels at once.** Every list word of ANY agreement level contributes `≥ 1` incidence to
  `N`, so the theorem bounds the FULL list `Λ`, not just level 1 — no stratum summation, no
  compounding. **[P]**
- **The deep-word collapse.** A word with agreement `≥ a+1` contributes `C(a_w, a) ≥ k+2 > b`
  incidences, so `Λ_deep ≤ spread·C(u,b)/(u(k+2))` — strictly below the shell for every spread.
  The multiplicity that broke the naive hyperplane bound now works FOR the bound. **[P]**

## 3. WHAT THIS CLOSES AT THE PRIZE

At the new `δ*` rung `u = 128` (`ρ = 1/2`, `b = 63`):

> **`Λ(c) ≤ 63·C(128,63)/128 = 2^{123.13} < 2^{128}` for every syndrome with `c_1 ≠ 0` or
> `c_{64} ≠ 0` — the architecture's base case L4 at the `δ*` rung is CLOSED for the main syndrome
> sector, 4.87 bits under budget, unconditionally, at all agreement levels.** **[P]** [verify —
> binomial script-checked]

The interior-supported sector (`c_1 = c_{b+1} = 0`) reduces by the theorem to joint vanishing
strata of middle symmetric functions — Lam–Leung objects of scale `≈ 2^{u/2} ≪` budget in char 0,
with the mod-`p` adversarial count flagged (heuristically negligible above the `2^{147}` field
floor; not proved for adversarial `p`). What does NOT follow yet: the transfer to `n = 2^{20}`
still requires the alignment chain L1–L3; this is a base-scale theorem.

## 4. WHAT REMAINS OF THE PAIR LEMMA

The gap is now exactly: **at spread `≥ 2`, interpolate the ceiling `spread·C/u` down to `C/u`** —
equivalently, show orbits cannot sustain multiple EXACT words on average. The saturating case
(evaluations, `m_O ≡ b`) is harmless (one word, multiplicity `C(u−1, a)`); the enemy is a
hypothetical `c` with many multi-root orbits all carrying exact words. Structure available: a
multi-root orbit means `P̃_B` has `≥ 2` roots in `μ_u` — for spread-`w` support, a `w+1`-sparse
polynomial with two group roots forces a resolvent condition on `(λ_j(B)c_{b+1−j})` (the ratio of
two roots is a `μ_u`-element satisfying a sparse relation), and by §1 each realized pair direction
`γ` demands `c ∈ S_A ∩ T_γS_A` — the fold-decoupling residue. **Conjectured route: induction on
spread, base spread ≤ 1 (done), step via the parity splitting of §1.** Also now measurable
precisely: the pairs/misses tables in the running brief will give the `m_O` spectra per spread
class.

## 5. Standing

**BIT-GAIN 0.0000 banked** (base-scale theorem; prize transfer awaits L1–L3), but the milestone is
real: **the first unconditional upper bound below budget at a `δ*`-relevant radius**, covering all
syndromes with a live window endpoint, sharp, two-line proof, all levels at once.

Owned: the duality and pair-transport theorem; the spread theorem with its two refinements; the
closure of L4-main-sector at `u = 128`; the reinterpretation of the agent's monomial ceiling as
`u·Z_j`; the spread-≤1 exact shell bound; the named residue (spread interpolation = fold
decoupling). **Not claimed:** the Pair Lemma (residue open at spread ≥ 2); the interior-sector
mod-`p` count for adversarial `p`; any prize-scale bound (needs L1–L3); sharpness of `spread·C/u`
beyond the evaluation witnesses.

**Queue additions (no new agents):** the running experimentalist's pairs/misses tables should be
binned BY SPREAD CLASS (the theorem predicts the `m_O` ceiling per class — direct falsification
surface); the reasoner, when idle, gets the spread-2 case of the interpolation as the first open
rung, with §1's parity splitting as the suggested tool.
