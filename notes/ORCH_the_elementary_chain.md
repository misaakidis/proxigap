# THE ELEMENTARY CHAIN: the prize's upper half compresses, in five machine-verified links, to
# **counting squarefree divisors of `z^u − 1` in affine subspaces of coefficient space** — and the
# budget `2^{128}` is exactly `√(2^{256})`: **the challenge is calibrated at square-root cancellation
# on the subset cube of `μ_{256}`.** The naive one-hyperplane form of the bound was FALSIFIED the same
# hour it was written, by machine (a weight-1 error puts `C(255,126) ≈ 2^{250}` subsets on one
# hyperplane); the repaired object is the **stratified count** — exact-agreement level `t` lives on
# degree-`(b+1−t)` divisors in a **codimension-`t`** subspace — and the weight-1 degeneracy lands
# harmlessly at the deepest stratum with count `1`. The crystal in this language: **even divisors
# times one linear factor, caught by the parity hyperplanes**, with an **exact fold recursion**
# `N_u(c) = Σ_{B₁} N_{u/2}(c(B₁))` that localizes the whole difficulty in one inductive dichotomy:
# *every functional is either poor or near-parity.* Plus one owned anomaly from the toy cell: **gap
# syndromes `(a,0,…,0,d)` beat the crystal `7` to `4` at `(u,p) = (8,17)`** — exhaustive, real, and
# unresolved in its `q`-trend because my second counter has a bug I am not silently ignoring.
#
# **§5 RESOLVED (same day, `ORCH_the_product_pin.md`): the anomaly was a THEOREM.** The gap family's
# count is `C(u, ρu+1)/u` exactly (pinned complement product, free by the group law), `q`-invariant,
# level-exact, lifting to every fold rung — `7 = C(8,3)/8`, `715 = C(16,7)/16`. The stratified
# conjecture's crystal-extremal clause is DEAD; the momentum-shell family replaces it as the
# conjectured extremizer, exact at `u=8`. The banked `δ*` falls one rung. The budget-equals-√
# numerology of §3 dies with the old extremizer.

*Second brainstorm round toward an elegant elementary proof. All identities below machine-verified at
`u = 8, p = 17` (200/200 random trials) unless marked **[verify]** (hand) or **[M?]** (measured but
unresolved). No agents dispatched; queue in §8.*

---

## 1. THE COMPRESSION CHAIN — five links, each elementary

Base problem (L4 of `ORCH_the_proof_architecture.md`): `𝒞 = RS[𝔽_p, μ_u, k']`, `u = 256`, `k' = 128`,
count codewords agreeing with `f` on `≥ k'+1` points. Set `a := k'+1`, `b := u−k'−1 = 127`.

1. **Degree-drop.** `w` agrees with `f` on `A` (`|A| = a`) ⟺ the interpolant of `f|_A` has degree
   `< k'` ⟺ the top Lagrange coefficient vanishes: `e_A(f) = Σ_{x∈A} f(x)/∏_{y∈A∖x}(x−y) = 0`.
2. **The full-domain identity.** On `μ_u`, `∏_{y∈μ_u∖x}(x−y) = u/x`, and `V̂_B` vanishes on
   `B := μ_u∖A`, so the sum over `A` completes to the whole domain:
   > **`e_A(f) = (1/u)·Σ_{x∈μ_u} f(x)·x·V̂_B(x)`.**  *(Machine-verified, 200/200.)*
3. **Syndromes appear, exactly and only.** Expanding `V̂_B` in elementary symmetric functions:
   `e_A(f) = 0 ⟺ Σ_{j=0}^{b} (−1)^j σ_j(B)·M_{b+1−j} = 0`, where `M_t := Σ_{x∈μ_u} f(x)x^t`. The
   window `t = 1..b+1` is precisely the `u−k'` dual coefficients — the **syndromes** — and nothing
   else of `f` enters. *(Consistent with `Λ` being a syndrome-class invariant.)*
4. **The key equation.** Equivalently `[z^{b+1}]\,C(z)·Λ_B(z) = 0` with `C(z) := Σ_{t=1}^{b+1} M_t z^t`
   and `Λ_B(z) := ∏_{β∈B}(1−βz)` — the classical error-locator form, at one syndrome beyond the
   parametrized regime. *(Machine-verified, 200/200.)*
5. **Divisors in a hyperplane.** `Λ_B` ranges over the monic squarefree degree-`b` divisors of
   `z^u−1` (which splits completely over `𝔽_p`), and the condition is **one linear equation on its
   coefficients**. So the count of agreement sets is
   > **`N(c) = #{squarefree degree-`b` divisors of `z^u−1` lying on the affine hyperplane `H_c`}`.**

No codes, no MCA, no probability — divisors of `z^u−1` and a hyperplane.

## 2. THE SAME-DAY FALSIFICATION, AND THE STRATIFIED REPAIR

Exhausting all syndromes at `(u,p) = (8,17)` found `max_c N(c) = 21` of `C(8,3) = 56` — far above
square root. Decoded: the extremal functional degenerates to `∏_{β∈B}(1−β) = 0 ⟺ 1 ∈ B`. That is a
**weight-1 error word**: `f` differs from a single codeword at one point, `Λ(f) = 1`, but every `B`
containing the error point is "good" — `N` counts one word `C(u−1, b)` times. At `u = 256` that is
`≈ 2^{250}`: **the naive bound `N ≤ 2^{128}` is false at every scale.** The multiplicity identity is
`N(c) = Σ_w C(a_w, a)` over list words `w` with agreement `a_w` — `N` is dominated by high-agreement
words that contribute `1` each to `Λ`.

**The repair is a stratification, and it is exact.** A word with agreement exactly `k'+t` has error
support of size `b+1−t`, whose locator has degree `b+1−t` and satisfies **`t` linear conditions**
(the top `t` coefficients of `C·Λ` vanish). So:

> **`Λ(f) = Σ_{t≥1} #{squarefree degree-`(b+1−t)` divisors of `z^u−1` in the codim-`t` affine
> subspace `A_t(c)`}`** — counting each word once, at its exact level. **[verify]**

The weight-1 example now sits at the deepest stratum `t = b`: degree-1 divisors in a codim-`b`
subspace — count `1`. ✓ The crystal sits at `t = 1` with all agreements exactly `a` (multiplicity 1,
confirmed at the toy cell: its 4 good `B`'s are 4 distinct words). Deeper strata have more equations
and fewer divisors; the conjecture is that **every stratum obeys the budget, with the `t = 1` crystal
stratum extremal**.

## 3. THE NUMEROLOGY: the budget IS square-root cancellation

`#subsets of μ_{256} = 2^{256}`; the challenge budget is `ε*|𝔽| ≤ 2^{128} = √(2^{256})`. Trivial
stratum-1 count `C(256,127) = 2^{251.67}`; needed exponent `128/251.67 = 0.5086`; crystal at
`2^{123.17}`. **The prize is calibrated exactly at square-root cancellation over the Boolean cube of
the domain, with `4.8` bits to spare, and the corpus's critical-line theme (exponent `1/2`) lands on
this statement and nowhere else.** [verify]

> **Target conjecture (the stratified hyperplane–divisor bound).** For `u` a `2`-power, `b = u/2−1`,
> any syndrome `c ≠ 0`, and every `t ≥ 1`: the number of squarefree degree-`(b+1−t)` divisors of
> `z^u−1` in `A_t(c)` is at most `C(u,b)^{1/2+o(1)}`, with extremizers the parity(-tower) subspaces,
> caught at `Θ(C(u/2−1, u/4))`.

At `u = 256`: `C(256,127)^{1/2} = 2^{125.8} ≤ 2^{128}` ✓ — the bound would win the list upper half
(modulo the descent L1–L3) with room, and identify the extremizer.

## 4. THE CRYSTAL IN DIVISOR LANGUAGE, AND THE EXACT FOLD RECURSION

- **The crystal divisors are the even ones.** C.7's `B` = 63 full antipodal pairs plus the broken
  antipode `−α₀`: `Λ_B(z) = (1+α₀z)·Ẽ(z²)` with `Ẽ` a squarefree divisor of `z^{128}−1`. The crystal
  stratum is the image of level `u/2` under `z ↦ z²` — **the fold's self-similarity on the divisor
  variety**, `𝒱_u ⊇ (1−αz)·𝒱_{u/2}(z²)`. The functionals that catch it are the **parity
  hyperplanes**; "symmetry is extremal" becomes: *parity hyperplanes catch the most divisors.*
- **The exact recursion.** Split `μ_u = μ_{u/2} ⊔ τμ_{u/2}`; then `Λ_B = Λ_{B₁}(z)·Λ_{B₂'}(τz)` and
  the level-`u` condition becomes a level-`u/2` condition on `B₂'` with an induced functional
  determined by `B₁`:
  > **`N_u(c) = Σ_{B₁ ⊆ μ_{u/2}} N_{u/2}(c(B₁))`** — exact, elementary, and it localizes the entire
  > difficulty in one question: **for how many `B₁` is the induced functional rich?** [verify]
- **The inductive dichotomy program.** Strong induction on the tower: (i) every functional at level
  `u/2` is either *poor* (count `≤ C(u/2, ·)^{1/2−ε}`) or *near-parity* (a structure/stability
  theorem); (ii) `c(B₁)` near-parity forces `B₁` near-antipodal — a stability step; (iii) summing
  near-antipodal `B₁` reproduces exactly the crystal count. Each step is elementary in form; (i) is
  L3/alignment wearing divisor clothing — but now it hangs on an exact recursion, and **the base of
  the induction is machine-checkable** with existing infrastructure (`u = 8, 16` exhaustive).
- **The level-2 dichotomy is already a theorem.** At `t`-level 2 the condition is a Möbius map
  `β ↦ β'`; a Möbius transformation maps `μ_u` into `μ_u` iff it is `z ↦ λz^{±1}`, `λ ∈ μ_u` (the
  torus normalizer in `PGL₂`), so the unique rich shape is the product-pinning `σ₂ = λ` with count
  `u/2`, all else `≤ 2`. **The dichotomy holds at the bottom of the ladder, by an elementary group
  argument.** [verify]
- **The named tool family: inverse Littlewood–Offord.** The conjecture is exactly an inverse-LO
  statement: *rich concentration of a symmetric-function statistic of a random subset forces
  multiplicative (tower) structure in the weights.* Tao–Vu-style inverse theorems are elementary
  (double counting + structure lemmas); the `μ_u`-multiplicative version would be a new theorem and
  is the right thing to attempt. The Cauchy–Schwarz/bilinear route through the same fold split gives
  only `2^{3u/4}` after one differencing — insufficient alone — but its **diagonal term is `2^{u/2}`:
  the budget names the diagonal of the fold's Cauchy–Schwarz.** [verify]

## 5. THE TOY ANOMALY — owned, not resolved

Exhaustive over all syndromes at `(u,p) = (8,17)`, counting **true words** (deduplicated):

- **`max Λ = 7`, achieved by GAP syndromes `(a, 0, 0, d)`** — words `f ≡ A·x^{u−1} + B·x^{k'}` mod
  `𝒞`, syndrome supported on the two window endpoints. **[M]**
- The crystal syndrome `(0,0,8,9)` gives `Λ = 4` (its predicted `C(3,2) = 3`, plus one — small-cell
  excess). **[M]**
- **My second counter (linear-system per support) returned `7` for the same crystal syndrome that
  the exhaustive bucket scores `4` — the two methods disagree, so the counter is buggy and its
  `q`-trend output (gap family flat at `7` through `p = 769`) is NOT banked.** The only banked fact
  is the `p = 17` exhaustive.

Reading, with the standing caveats: `p = 17 < 2^{u/2+1} = 32` is inside the banked pigeonhole regime
where small cells mislead, so the excess may be knife-edge; and a constant-factor excess (`7/4`) is
harmless against `4.8` bits of slack — **the danger would be an exponent change in `u`**. But the gap
shape `(a,0,…,0,d)` — syndrome mass on the two window endpoints, a lacunary/uncertainty-adjacent
configuration — is a NEW named candidate family the corpus has never priced, and it must be priced
before the stratified conjecture's "crystal is extremal" clause is trusted even as a conjecture.

## 6. WHAT CHAIN GIVES THE BEST BOUND — assessment

| chain | gives | verdict |
|---|---|---|
| naive hyperplane count | false (`2^{250}` degeneracy) | dead, same-day |
| one Cauchy–Schwarz on the fold split | `2^{3u/4} = 2^{192}` | insufficient; names the budget as its diagonal |
| **stratified bound via fold recursion + inductive dichotomy + stability** | `C(u,b)^{1/2+o(1)} = 2^{125.8+o(1)} ≤ 2^{128}` | **the target chain** — elementary at every link, base machine-checkable, mountain = the dichotomy (= L3 in divisor clothing) |
| inverse-LO structure theorem (the dichotomy's engine) | the `o(1)` and the extremizer | the theorem to attempt |

The elegant chain, end to end: *degree-drop → full-domain identity → key equation → divisors-in-a-
subspace, stratified → fold recursion → poor-or-near-parity dichotomy (inverse-LO) → near-parity ⟹
near-antipodal (stability) → crystal count.* Every arrow but two is proved or machine-verified today;
the two open arrows are the dichotomy and its stability step, and they now have an exact recursion to
hang on, a proven bottom rung (level 2, the Möbius argument), and a machine-checkable base.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. The upper half acquires its most elementary known form, one
false formulation is caught and repaired the same hour, one proven bottom-rung dichotomy (level-2
Möbius), and one unresolved anomaly is opened and queued rather than buried.

Owned this round: the **five-link compression chain** with links 2 and 4 machine-verified; the
**multiplicity falsification** of the naive form and the **exact stratified repair**; the
**budget-equals-square-root numerology** (`2^{128} = √2^{256}`, needed exponent `0.5086`); the
**even-divisor / parity-hyperplane reading** of the crystal and the **exact fold recursion**; the
**level-2 dichotomy theorem** via the `PGL₂` torus normalizer; the **inverse-Littlewood–Offord
naming** of the missing theorem; and the **gap-syndrome anomaly** with its counter discrepancy
disclosed.

**Not claimed:** the stratified conjecture (a target, with its extremal clause now under active doubt
from §5); the dichotomy or stability steps; any `q`- or `u`-trend of the gap family (counter buggy);
that the toy excess is knife-edge (plausible, unproven).

**Dispatch queue (no new agents; for the running opus experimentalist on report-back, prepended):**
(1) **resolve the 4-vs-7 counter discrepancy**, then the gap family's `q`-trend at `u = 8`
(exhaustive bucket at `p = 97` is ~50M enumerations — trivial in the existing exact framework) and
its `u`-scaling at `u = 16`: does `max Λ` over `(a,0,…,0,d)` syndromes grow with a larger exponent
than `C(u/2−1,u/4)`? This outranks the previously queued step measurement — it attacks the extremal
clause directly. (2) The step measurement and projective-disjointness follow as queued. The opus
reasoner, when idle, gets the level-3 dichotomy (the first open rung) as a self-contained problem.
