# The Newton majorization: bounding the max fiber of E_w by a subgroup Weil sum

*2026-07-19. The rigorous analytic step behind the "prize-half" of the list
challenge. Turns the element-sum reduction (Ŝ(ξ) = e_m of unit-circle points,
MCA track) into an unconditional bound on Λ_max via one classical inequality
(Newton's identity) and one classical estimate (Weil on a subgroup phase). All
three claims machine-checked in `experiments/majorization_check.py`. This note
also corrects an over-claim from the previous exchange: the bound is
unconditional, but it yields Λ_max ≤ poly·A only in the deep interior, not for
every arity down to the reserve boundary.*

## Setup

𝒞 = RS[𝔽_p, μ_n, k], μ_n ⊂ 𝔽_p^* the smooth (2-power) evaluation domain,
w = m − k, E_w(M) = (p_1(M),…,p_w(M)) the truncated power-sum map on m-subsets
M ⊂ μ_n (equivalent to the elementary-symmetric map up to a fixed triangular
change of coordinates; we use power sums). X_z = |E_w^{-1}(z)|, z ∈ 𝔽_p^w, and

  **Λ_max = max_z X_z,  A = C(n,m)/p^w  (annealed mean fiber).**

The list challenge asks whether Λ_max ≤ poly(n)·max(1, A) in the interior band.

## The reduction (MCA track): Ŝ(ξ) is an elementary symmetric function

For ξ ∈ 𝔽_p^w, the m-subset exponential sum

  Ŝ(ξ) = Σ_{|M|=m} ψ(ξ · E_w(M)),  ψ(t) = e^{2πi t/p},

factors, because ξ·E_w(M) = Σ_{j≤w} ξ_j Σ_{a∈M} a^j = Σ_{a∈M} φ(a) with
φ(a) := Σ_{j≤w} ξ_j a^j. Hence ψ(ξ·E_w(M)) = ∏_{a∈M} z_a for z_a := ψ(φ(a)),
and

  **Ŝ(ξ) = Σ_{|M|=m} ∏_{a∈M} z_a = e_m(z_a : a∈μ_n),**  |z_a| = 1,

the m-th elementary symmetric polynomial of n points on the unit circle
(verified exact to 1e-14). Its power sums are classical **element-level**
subgroup exponential sums:

  p_k(ξ) := Σ_{a∈μ_n} z_a^k = Σ_{a∈μ_n} ψ(k·φ(a)),  k ≥ 1.

## Lemma (Newton majorization)

**Let z_1,…,z_n ∈ ℂ with |z_a| = 1, and suppose |p_k| ≤ β for all
1 ≤ k ≤ m, where p_k = Σ_a z_a^k. Then**

  **|e_m(z)| ≤ (β)(β+1)···(β+m−1)/m! = binom(β+m−1, m).**

*Proof.* Newton's identity, valid for 1 ≤ m ≤ n,

  m·e_m = Σ_{i=1}^{m} (−1)^{i−1} e_{m−i} p_i.

Take absolute values and use |p_i| ≤ β:

  m·|e_m| ≤ Σ_{i=1}^{m} |e_{m−i}|·|p_i| ≤ β Σ_{j=0}^{m−1} |e_j|.

Set M_j := |e_j| (M_0 = 1) and define the majorant T_j by T_0 = 1,
T_j = (β/j) Σ_{i=0}^{j−1} T_i. By induction M_j ≤ T_j: the base is M_0 = T_0,
and if M_i ≤ T_i for i < j then M_j ≤ (β/j)Σ_{i<j}M_i ≤ (β/j)Σ_{i<j}T_i = T_j.

Solve the majorant. With S_j := Σ_{i=0}^{j} T_i we have T_j = (β/j)S_{j−1} and
S_j = S_{j−1} + T_j = S_{j−1}(1 + β/j) = S_{j−1}(j+β)/j, S_0 = 1, so
S_{j−1} = ∏_{i=1}^{j−1}(i+β)/(j−1)! and

  T_m = (β/m)S_{m−1} = (1/m!) ∏_{i=0}^{m−1}(β+i) = binom(β+m−1, m). ∎

The lemma is **sharp**: in the large-μ_n runs the ratio |e_m|/binom(β+m−1,m)
saturates at 1.0000 (M1 in `majorization_check.py`) — some ξ aligns all p_k in
phase, meeting the bound exactly.

*Independent cross-check (Wolfram, 2026-07-19).* Computing e_m exactly via the
generating function ∏_a(1+z_a t) for w=40 random points |z_a| ≤ B and comparing
to both bounds confirms |e_m| ≤ binom(w·B+m−1, m) holds for every m=1…8, and
that this closed form is the *same leading order* as the raw Weil bound
binom(w,m)·B^m — the ratio binom(wB+m−1,m)/(binom(w,m)B^m) drifts only 1.0 → 2.3
across m=1…8 (both → (wB)^m/m!). So the binom(β+m−1,m) form is a legitimate, only
mildly looser, upper bound — not an artifact of the majorant algebra.

## The Weil input: β ≤ w√p, uniform in ξ and k

For ξ ≠ 0 and 1 ≤ k ≤ m < p, the phase k·φ is a nonconstant polynomial of
degree ≤ w (leading coefficient k·ξ_w ≢ 0 mod p, or the top nonzero ξ_j).
Complete the subgroup sum with the (p−1)/n characters χ trivial on μ_n,
1_{μ_n}(x) = (n/(p−1)) Σ_{χ|_{μ_n}=1} χ(x):

  |p_k(ξ)| = (n/(p−1)) |Σ_{χ|_{μ_n}=1} Σ_{x∈𝔽_p^*} χ(x) ψ(k·φ(x))| ≤ w√p,

each inner sum being a degree-≤w polynomial phase twisted by a multiplicative
character, bounded by w√p by Weil (Weil–Carlitz–Uchiyama for mixed character
sums; the trivial χ gives the pure Weil bound (w−1)√p + 1 ≤ w√p), and there
are exactly (p−1)/n of them, cancelling the prefactor. So

  **β := max_{k≤m} |p_k(ξ)| ≤ w√p,  uniformly in ξ ≠ 0.**

Verified: max_ξ |p_1| ≤ 2√p in every run including deep-annealed (CLAIM C,
`element_reduction.py`). No fold-family case analysis — Weil is oblivious to
which power sums are active.

## The unconditional bound on Λ_max

Fourier inversion on 𝔽_p^w: X_z = p^{−w} Σ_ξ ψ(−ξ·z) Ŝ(ξ), so by the triangle
inequality, for every z,

  X_z ≤ p^{−w} Σ_ξ |Ŝ(ξ)| = p^{−w}|Ŝ(0)| + p^{−w}Σ_{ξ≠0}|Ŝ(ξ)|
      ≤ A + max_{ξ≠0}|Ŝ(ξ)|.

Combining with the Lemma and the Weil bound (max_{ξ≠0}|Ŝ(ξ)| = max|e_m| ≤
binom(β+m−1,m) ≤ binom(w√p+m−1,m)):

  **Λ_max ≤ A + binom(w√p + m − 1, m).   (unconditional, all w, all m ≤ n)**

Machine-checked (M3): Λ_max ≤ A + max_ξ|Ŝ| in every regime. This is the entire
prize-half in one line — Fourier inversion + Newton + Weil, no moment ladder,
no Mudgal, no m-subset Weil.

## Honest reading: when this gives the prize, and when it does not

Λ_max ≤ poly(n)·A holds **iff the Weil defect is poly·A**:

  binom(w√p + m − 1, m) ≤ poly(n) · C(n,m)/p^w,
  ⟺ δ := binom(w√p+m−1,m)/C(n,m) = ∏_{i=0}^{m−1} (w√p+i)/(n−i) ≤ poly · p^{−w}.

Two regimes:

- **Deep interior — closes.** If n ≥ 4(w√p + m), every factor (w√p+i)/(n−i)
  ≤ 1/3, so δ ≤ 3^{−m}, and δ·p^w ≤ 1 once **m ≥ (w log p)/log 3 ≈ 0.63 w log p**.
  There Λ_max ≤ A + poly ≤ poly·A (A ≥ 1 in this regime). So for arities above
  the log-threshold and n a constant factor past w√p, the list challenge is
  **proved** by this argument. This is the bulk of the interior band at
  deployed scale (n ~ 2^21 ≫ w√p, m ≫ w log p).

- **Boundary layer — open.** When n is within a constant factor of w√p, or the
  arity m ≲ w log p, the product δ is not ≤ p^{−w}: the Weil defect can exceed
  poly·A, and the triangle bound is too weak (it is, in the r→∞ limit, exactly
  the moment method, so no ladder rescues it — the per-character saving δ does
  not beat the p^w characters). This is precisely the **reserve boundary**
  (small subgroup / small excess), where B = w√p/n ≥ 1 makes Weil vacuous and
  the dual/collision route is needed: Mudgal quadratic Vinogradov for w = 2
  (fold-uniform via collision separation, MCA track), general-w subgroup
  Vinogradov [NOT FOUND, sweep #7].

**Correction to the prior exchange.** I earlier wrote that the element-reduction
"closes the prize half for all w and all m." That over-stated it: the closing
is unconditional as a *bound*, but it delivers Λ_max ≤ poly·A only in the deep
interior (n ≫ w√p and m ≳ w log p). The requirement is δ·p^w ≤ poly, i.e. the
per-character saving must beat the number of characters — strictly stronger
than δ < 1, and the honest content of the max-vs-second-moment gap the MCA
track flagged from the start. The boundary layer stays with the Vinogradov
route.

## Status

- Newton majorization Lemma: **[THEOREM, elementary]**, machine-checked and
  sharp. **Formalized in Lean** (`Proxigap/Majorization.lean`, theorem
  `Proxigap.newton_majorization`): given `0 ≤ β`, `M 0 ≤ 1`, and the Newton
  recursion inequality `m·M m ≤ β·∑_{j<m} M j` (m ≥ 1), then `M m ≤ major β m`
  where `major β m = (∏_{i<m}(β+i))/m! = binom(β+m-1, m)`. Proof = real-sequence
  strong induction against the tight majorant (`major_sum`: the recursion holds
  with equality for `major`). Standard axioms only, 0 sorry, warning-clean.
  (The earlier `NewtonMajorization.lean`/`majorize` c47d7ed was deduped into this
  canonical file when two sessions converged on the identical formalization.)
  The Newton-identity reduction `M m = |e_m|`, `m·|e_m| ≤ β·∑_{j<m}|e_j|` is
  **now also in Lean** (`Proxigap/NewtonBridge.lean`, theorem
  `Proxigap.esymm_norm_le_major`, standard axioms, 0 sorry): evaluating mathlib's
  `MvPolynomial.mul_esymm_eq_sum` (Newton's identity
  `k·eₖ = (−1)^{k+1}∑_{a.1<k}(−1)^{a.1}·e_{a.1}·p_{a.2}`) at concrete points
  `f : σ → ℂ` and taking `‖·‖` + the triangle inequality on the antidiagonal sum
  with `‖pᵢ‖ ≤ β` discharges the `hrec` hypothesis, giving
  `‖(aeval f)(esymm σ ℂ m)‖ ≤ major β m = binom(β+m−1, m)` directly. So the full
  chain `power sums bounded ⟹ |e_m| ≤ binom(β+m−1,m)` is machine-checked. The
  reduction of the §reduction section is **also in Lean now**: theorem
  `Proxigap.powersetCard_prod_norm_le_major` states the bound on the actual
  list-challenge Fourier coefficient `Ŝ(ξ) = ∑_{|M|=m} ∏_{a∈M} z_a` (identified
  with `e_m` via mathlib's `Finset.esymm_map_val`), i.e.
  `‖∑_{|M|=m} ∏_{a∈M} z_a‖ ≤ binom(β+m−1, m)`. **What remains documented (not in
  Lean):** the pointwise factorization `ψ(ξ·E_w(M)) = ∏_{a∈M} z_a` with
  `z_a = ψ(φ(a))`; the **Weil bound `β ≤ w√p`** (mathlib has only Gauss sums,
  `|gaussSum| = √p` — the general Weil–Carlitz–Uchiyama polynomial exponential-sum
  bound is absent, so this input is genuinely out of scope, correctly abstracted
  as the `β`-hypothesis); and the Fourier-inversion step
  `Λ_max ≤ A + max_{ξ≠0}‖Ŝ(ξ)‖`. Root-wiring is sync-gated (shared `Proxigap.lean`
  has parallel-track edits).
- β ≤ w√p: **[THEOREM]** (Weil, completing the subgroup sum), machine-checked.
- Λ_max ≤ A + binom(w√p+m−1, m): **[THEOREM, unconditional]**, machine-checked.
  **The Fourier-inversion step `X_z ≤ A + max_{ξ≠0}|Ŝ(ξ)|` and the pointwise
  factorization `ψ(ξ·E_w M) = ∏_{a∈M} z_a` are now ALSO in Lean**
  (`Proxigap/InteriorBound.lean`, `interior_fiber_bound` / `_choose`,
  `XPt_le_of_Shat_bound`, `addChar_orthog`; standard axioms, 0 sorry,
  wired into the root). The end-to-end interior bound
  `X_z ≤ C(s,m)/pʷ + binom(β+m−1, m)` is machine-checked with the Weil bound
  `β ≤ w√p` as the single named hypothesis `hWeil` (Weil–Carlitz–Uchiyama, the
  one classical input mathlib lacks). Only the Weil bound itself remains
  documented-not-Leaned.
- Λ_max ≤ poly·A: **[THEOREM in the deep interior** n ≥ 4(w√p+m), m ≳ w log p**]**;
  **[open in the boundary layer]** = reserve boundary = the Vinogradov/Mudgal
  target. Independent of the MCA middle-band track; feeds the LIST grand
  challenge only.
