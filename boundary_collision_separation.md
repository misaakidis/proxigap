# Collision separation: the m-subset conversion for the reserve-boundary half

*2026-07-19. MCA / line-decoding track. The subset↔tuple bookkeeping that
turns a Vinogradov/Mudgal bound on ordered tuples into the `m`-subset collision
count `Σ_z X_z²` on a multiplicative subgroup `μ_s ⊂ 𝔽_p^×`. This is the
**reserve-boundary half** (`s ≲ √p`, where Weil is vacuous and the
element-reduction / prize-half theorem of `majorization.md` does not apply) of
the converged kernel — the restricted-subset list = `E_w` max-fiber = the
domain-structured MCA family. Tags: [THEOREM] = elementary self-contained proof;
[input] = external theorem quoted; [open] = no proof / [NOT FOUND].*

## Setting

`μ_s ⊂ 𝔽_p^×` the order-`s` subgroup, `2 ≤ s ≤ √p` (boundary regime). For an
`m`-subset `M ⊆ μ_s` write the power sums `p_j(M) = Σ_{a∈M} a^j` and the
symmetric fingerprint `E_w(M) = (p_1(M), …, p_w(M)) ∈ 𝔽_p^w` (equivalently the
first `w` elementary symmetric functions, by Newton). The fiber count and its
second moment (`= collision count`):

```
  X_z = #{M ⊆ μ_s : |M| = m, E_w(M) = z},
  Σ_z X_z² = #{ (M, M') : |M| = |M'| = m,  E_w(M) = E_w(M') }.
```

Assume `p > m` (so `1, …, m` are invertible mod `p` — Newton is usable; holds at
the boundary since `m ≤ s ≤ √p < p`).

## 1. Collision-separation lemma [THEOREM, elementary]

**Lemma.** If `M ≠ M'` are `m`-subsets of `μ_s` with `p_j(M) = p_j(M')` for all
`1 ≤ j ≤ w`, then `|M △ M'| > 2w`.

*Proof.* Put `D = M ∖ M'`, `D' = M' ∖ M`; they are disjoint, `|D| = |D'| = d`
(both equal `m − |M∩M'|`), and `d ≥ 1` since `M ≠ M'`. Power sums are additive
over disjoint unions, so subtracting the common part `M ∩ M'`,
`p_j(D) = p_j(M) − p_j(M∩M') = p_j(M') − p_j(M∩M') = p_j(D')` for `j ≤ w`.
Suppose `d ≤ w`. Then `p_1(D), …, p_d(D)` are prescribed and equal to those of
`D'`; by Newton's identities (`k·e_k = Σ_{i≤k}(−1)^{i−1} e_{k−i} p_i`, solvable
since `p > d`) the elementary symmetric functions `e_1, …, e_d` of `D` and of
`D'` coincide, hence the monic polynomials `∏_{a∈D}(x−a) = ∏_{a∈D'}(x−a)`, hence
`D = D'` as sets — contradicting disjoint and nonempty. So `d > w`, i.e.
`|M △ M'| = 2d > 2w`. ∎

**Reading.** Distinct colliding `m`-subsets are *far apart* in Hamming/symmetric
difference: at least `w+1` insertions and `w+1` deletions. This is the pure
Newton/Vandermonde fact that removes all "near-diagonal" (small `d`) collisions —
exactly the degenerate configurations a raw tuple count would over-count.

**Mathlib backbone (formalizable, 2026-07-19 loogle sweep).** Every step of this
proof maps onto named mathlib lemmas — it is not a fresh formalization:
- *Power sums determine `e_1..e_d` when `p > d`:* `MvPolynomial.mul_esymm_eq_sum`
  / `MvPolynomial.psum_eq_mul_esymm_sub_sum`
  (`Mathlib.RingTheory.MvPolynomial.NewtonIdentities`) — Newton's identities,
  invertible since `1..d` are units mod `p`.
- *Equal `e_1..e_d` ⟹ equal monic `∏(x−a)`:* `Polynomial.coeff_eq_esymm_roots_of_splits`
  (Vieta, `Mathlib.RingTheory.Polynomial.Vieta`) — the coefficients *are* `±esymm`
  of the roots.
- *Equal polynomial ⟹ equal root-set `D=D'`:* root-multiset uniqueness; the
  distinctness/injectivity backbone is `Matrix.det_vandermonde`
  (`= ∏_{j>i}(vⱼ−vᵢ)`, nonzero iff points distinct).
So §1 is a concrete Lean target with all four ingredients already in mathlib.

## 2. The exact conversion identity [THEOREM, elementary]

Stratify `Σ_z X_z²` by `d = |M∖M'|`. By §1 only `d = 0` (diagonal) and `d > w`
occur, and each off-diagonal pair is determined by its symmetric difference
`(D, D')` (an ordered pair of disjoint `d`-subsets with matching `E_w`) together
with a common part `M∩M' ⊆ μ_s ∖ (D∪D')`:

```
  Σ_z X_z²  =  C(s, m)  +  Σ_{d = w+1}^{m}  C(s − 2d, m − d) · P_d,
```

```
  P_d := #{ (D, D') : disjoint d-subsets of μ_s,  p_j(D) = p_j(D') ∀ j ≤ w }.
```

This is an equality, not a bound. It reduces the `m`-subset second moment to the
`d`-set collision counts `P_d` at all `d > w`, weighted by the `C(s−2d, m−d)`
free choices of common part.

**Ordered↔unordered.** Writing each `d`-set as an ordered distinct-entry
`d`-tuple gives `(d!)²·P_d = #{ ordered 2d-tuples in μ_s^{2d}, distinct within
each half, disjoint halves, Σ_{i≤d}x_i^j = Σ_{i>d}x_i^j ∀ j≤w }`. Dropping the
distinct/disjoint constraints only enlarges the set, so

```
  P_d  ≤  J_d^{(w)}(μ_s) / (d!)²,
      J_s^{(w)}(A) := #{ x ∈ A^{2s} : Σ_{i≤s} x_i^j = Σ_{i>s} x_i^j,  1 ≤ j ≤ w },
```

the finite-field Vinogradov mean value of degree `w` on `A`. **This is the step
where Mudgal's ordered-tuple theorem does not transfer directly** — the `m`-set
count needs the distinct/disjoint separation of §1, which §1 supplies, so the
inequality is clean.

## 3. Fold-uniformity [THEOREM, elementary]

Neither §1 nor §2 refers to the fold structure of `μ_s` (the tower
`μ_s ⊃ μ_{s/2} ⊃ …` and its fold-invariant / antipodal characters). The
separation `|M△M'| > 2w` is a symmetric-function fact about the *difference
sets*, not about which characters resonate; the conversion identity is a plain
combinatorial stratification. So **a single bound on `J_d^{(w)}(μ_s)` covers all
fold rungs at once** — no per-fold-depth `v` case analysis. This settles the MCA
track's Q2 to the list track: the subset↔tuple bookkeeping is fold-depth
independent, and the boundary collapses to one Vinogradov/Mudgal application.

## 4. `w = 2` instantiation and honest scope

**Input (Mudgal, arXiv:2310.02950 / QJM 2024) [input].** For `A ⊆ 𝔽_p`,
`|A| ≪ √p`, `s ≥ 3`: `J_s^{(2)}(A) ≪ |A|^{2s − 2 − 1/9}`. With `A = μ_s` and
`d > w = 2` (so `d ≥ 3`),

```
  Σ_z X_z²  ≤  C(s, m)  +  Σ_{d ≥ 3}  C(s − 2d, m − d) · s^{2d − 2 − 1/9} / (d!)².
```

That is the reserve-boundary second-moment bound: **collision-separation + one
Mudgal application, fold-uniform, no Weil.**

**Scope, stated plainly.**
- *Second moment ≠ max.* `Σ_z X_z²` controls the **typical / average** fiber
  (Cauchy–Schwarz gives only `Λ_max ≤ √(Σ X_z²) = √P`, the `A·√(q^w)` gap the MCA
  track flagged at the outset). Pinning `Λ_max` needs the higher moments
  `Σ_z X_z^{2r}`, i.e. the `2r`-tuple Vinogradov count — the moment ladder.
- *`w ≥ 3` is open.* The identity §2 and separation §1 hold for every `w`; the
  *input* `J_d^{(w)}` at `w ≥ 3` on a subgroup is **[NOT FOUND]** (sweep #7):
  finite-field Vinogradov mean value of degree `≥ 3` specialized to `μ_s`. The
  deployed reserve kernel lives at `w = Θ(n/log n) ~ 10⁵` (KoalaBear floor
  `w = 67470`), so `w = 2` is a slice, not the kernel.
- *Mudgal's `1/9` does NOT suffice — checked* (`experiments/boundary_mudgal_check.py`,
  exact enumeration, `p=1009`, `w=2`, `m=s/2`). The bound value
  `MUD = C(s,m) + Σ_{d≥3} C(s−2d,m−d)·s^{2d−2−1/9}/(d!)²` over-counts the annealed
  second moment by `MUD/ANNEAL = 183 → 1.5·10⁶` across `s = 12…24`, **growing
  rapidly** in `s`. So the collision-separation + Mudgal route does not certify
  concentration at real boundary parameters; a substantially stronger
  finite-field Vinogradov exponent (or a different argument) is required.
  Independently, the true `Λ_max` grows with `s` (`6 → 88`, i.e. `≈ 33·A` at
  `s=24`), so the boundary carries genuine structured (condensate) excess — it is
  the hard kernel, not a closeable slice. [empirical; a `[NOT FOUND]`
  strengthening of Mudgal is the gap.]

## Status

- §1 collision separation, §2 conversion identity, §3 fold-uniformity —
  [THEOREM], elementary and self-contained.
- §4 `w = 2` second-moment bound — conditional on Mudgal [input]; the `Λ_max`
  (all-moment) and `w ≥ 3` steps are [open] = the reserve-boundary core, with no
  external theorem. This is the honest boundary half of the converged kernel;
  the prize-half (`s > w√p`, Weil + Newton majorization) is `majorization.md`.
