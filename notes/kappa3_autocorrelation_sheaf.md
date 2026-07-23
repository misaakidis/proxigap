# The κ=3 Gauss-pair autocorrelation sheaf: conductor, irreducibility, and the KMS payoff arithmetic

*2026-07-23, Opus depth agent (SHEAF-THEORY leg). Charge: execute the computation named by
`lemma_x_strategy_audit.md §C.3/§C.6` — define the fixed-κ=3 KMS autocorrelation (τ-)sheaf for the
non-paired third-moment sum `S_NP`, compute its conductor by the Swan/break-count technique (§C.1's
method), adjudicate geometric irreducibility from the banked A0 inputs, and run the payoff
arithmetic to decide `d^4` vs `d^5` vs a named obstruction. KMS = Kowalski–Michel–Sawin, *Bilinear
forms with Kloosterman sums and applications*, Annals of Math. 186 (2017), verified AT SOURCE this
session (arXiv:1511.01636v4, §§1–2 read in full). All numerics this session:
`experiments/kappa3_verify_tau_sheaf.py` (p = 61, 97, 193; exact complex arithmetic). Tags per
`RESEARCH_METHODOLOGY.md §3`; PUN-GUARD applied; negatives as neutral structural lemmas. NO COMMIT.*

**Tag legend.** `[THM]` · `[THM-mod-closures]` (A0 closures) · `[VERIFIED src]` · `[MEASURED]` ·
`[DERIV]` · `[GROUNDED]` · `[OBSTRUCTION]` · `[OPEN]` · `[NOT FOUND]`.

---

## 0. VERDICT — read first

> **(b) OBSTRUCTION, with a genuine (c) REDUCTION inside it — and two positive surprises.**
>
> 1. **The conductor crux PASSES.** The κ=3 autocorrelation sheaf has conductor **≤ 31, absolute,
>    uniform in `d` and `p`** (rank 8, singular only at `{0,∞}`, `Swan₀ ≤ 7`, tame at ∞). The
>    fixed-κ dodge of the `C^κ` Betti wall is REAL: neither the singularity count nor the Swan
>    conductor grows with `d`, because the shift acts by **multiplicative dilation**, which
>    preserves `{0,∞}`. Conductor growth is **not** the obstruction. `[DERIV + MEASURED]`
> 2. **Irreducibility PASSES (mod the two standing A0 closures).** Off a completely classified
>    degenerate locus — forced by the wild-coefficient (Swan/break) rigidity at `t=0` to be exactly
>    the conjugation-involution family `{τ_j=−τ_i, r_j=r_i^{−1}}`, which the sector rule pushes into
>    the `τ`-zero-slot stratum — the triple tensor has no trivial subquotient (GKR). The degenerate
>    strata contribute `O(d^4 p^{7/2})`: **at the target order, not above it**. Reducibility is
>    **not** the obstruction either. `[DERIV, THM-mod-closures, MEASURED]`
> 3. **The payoff arithmetic is the obstruction, and it lands EXACTLY at threshold.** Bounded
>    conductor + irreducibility deliver the Weil saving on the **`t`-variable only** — which Layer 1
>    already spent: chaining gives `S_NP ≤ C d^5 p^{7/2}`, the triangle, exactly. The missing factor
>    is `√(#τ-range) = √(d²) = d = p^{1/2}`: full square-root cancellation on the **shift sum**. The
>    KMS second saving cannot supply it because both available shift variables are **complete
>    group sums at the critical threshold**: the τ-face re-collapses by an EXACT Fourier identity
>    (verified 1e−14) to `d^5 Σ_m Σ_t |W_m(t)|^6` — the μ_s Vinogradov sixth moment, i.e. the very
>    statement being proved (circular); the r-face reduces to twisted sums over `μ_s` (size
>    `s = √p`) of a conductor-≤31 trace function, where completion over the `d ≈ √p` dual
>    characters returns the trivial bound (the classical `√p` subgroup barrier). **Named
>    obstruction: shift-completion threshold at critical density** — the `#sheaves ≈ conductor`
>    wall, transported intact onto the shift variable. `[DERIV, OBSTRUCTION]`
> 4. **The (c) reduction (new, sharp):** Layer 2 at `w=2` is now equivalent to a SINGLE-variable
>    statement: a Stepanov/HBK-type bound `|Σ_{r∈μ_s} (twist)·I(λ(r);·)| ≤ C s^{2/3} p²` for the
>    bounded-conductor 1-parameter trace function `I` (§5.4). Per-variable exponent `2/3` — exactly
>    the corpus's Stepanov/CZ ceiling exponent — suffices for `α = 4`. It is `[NOT FOUND]` for
>    non-abelian trace functions; known subgroup technology (HBK, for rank-1 phases only) saves
>    `s^{1/8}` per variable of the needed `s^{1/3}`. `[DERIV + VERIFIED src]`
> 5. **Bonus structural finding:** the `τ`-zero-slot stratum SATURATES `d^4 p^{7/2}` via exact
>    identities alone (§5.3) — so `α = 4` is the TRUE order of `S_NP`, not merely an upper-bound
>    target, explaining the measured `KEY = O(1)`-with-no-margin from the sheaf side. `[DERIV]`
>
> **Net: no `d^4` proof; C1/Layer-2 status UNCHANGED `[OPEN]`. But the open kernel is now localized
> to one clean atom (item 4), with conductor and irreducibility — the two things the KMS machine
> needs — settled in its favor.**

---

## 1. The τ-sheaf, defined from the corpus (task item 1)

### 1.1 The object and the shift reorganization

`S_NP = Σ_{(J;J') non-paired, Σj≡Σj' (d)} ⟨G_J,G_{J'}⟩`, `⟨G_J,G_{J'}⟩ = Σ_{t≠0} Π_{i≤3}
T_{j_i}(t) \overline{T_{j'_i}(t)}` (unnormalized AGG convention of `monodromy_layer2 §8`;
triangle `d^5 p^{7/2}`, target `d^4 p^{7/2}`). Fix the **shift** `τ = J − J' ∈ ker(Σ) ≅ (ℤ/d)²`
(the Q4 sector rule makes the shift group 2-dimensional). Summing `J` freely over `(ℤ/d)³`
(all sectors) the aggregate factorizes:

```
  AGG = Σ_{τ∈ker Σ} C_τ,     C_τ := Σ_{t≠0} Π_{i=1}^{3} A_{τ_i}(t),
  A_c(t) := Σ_{j∈ℤ/d} T_j(t) \overline{T_{j−c}(t)}      (the shift-averaged pair autocorrelation).
```

### 1.2 The Gauss-collapse (exact; the sum-product structure appears)

Opening `A_c` and executing the `j`-sum (`Σ_j ρ^j(a/b) = d·1[a/b ∈ μ_s]`), then substituting
`a = rb`, `b → b/(r−1)`:

```
  A_c(t) = d Σ_{r∈μ_s∖{1}} ρ^{−c}(r−1) · T_c( λ(r)·t )  +  d(p−1)·δ_{c≡0},
  λ(r) = (r+1)/(r−1)   (the Cayley transform of the subgroup μ_s).
```

**`[MEASURED — exact]`**: verified pointwise in `(c,t)` to rel. err. `≤ 6e−12` at
`(p,d) = (61,6), (97,8), (193,12)`. The conjugated pair `T_j \overline{T_{j−c}}` collapses to a
**single unconjugated `T_c` at a dilated argument** — the Gauss-sum analog of `|g|² = p`. This is
the exact analog of KMS's "shift by ab" reduction: the shift data is `(τ, r⃗)`, and the fixed-shift
complete sum is

```
  I(τ, λ⃗) := Σ_{t≠0} T_{τ_1}(λ_1 t)·T_{τ_2}(λ_2 t)·T_{τ_3}(λ_3 t),    λ_i = λ(r_i),
  C_τ = d³ Σ_{r⃗∈(μ_s∖1)³} Π_i ρ^{−τ_i}(r_i−1) · I(τ, λ⃗(r⃗))   (+ δ-branch terms when some τ_i ≡ 0).
```

> **THE τ-SHEAF.** `𝓣(τ, λ⃗) := [×λ_1]^*𝓕_{τ_1} ⊗ [×λ_2]^*𝓕_{τ_2} ⊗ [×λ_3]^*𝓕_{τ_3}` on `𝔾_m`,
> whose trace function is `t ↦ Π_i T_{τ_i}(λ_i t)` — a multiplicative-shift correlation of
> Gauss-sum products; `I(τ,λ⃗) = Σ_t tr Frob_t` is controlled by `H^•_c(𝔾_m, 𝓣)`. On the Mellin
> side `𝓣` is the triple `!*`-convolution of the `M_j(χ) = g(ρ^jχ²)g(χ̄)` monomials — a
> hypergeometric-type object, matching KMS's remark that hyper-Kloosterman = inverse Mellin of
> Gauss-sum monomials. `[DERIV, GROUNDED in layer2_what_we_know §2(c)]`

## 2. Local structure of 𝓕_j — with one honest correction to C.1's placement

From `a0_monodromy_family.md`: `𝓕_j = FT_ψ(N_j)`, `N_j = [2]_*(L_{ρ^j} ⊗ L_ψ)` with `N_j` tame at
0 and ∞-breaks `(½,½)`. Laumon local FT theory (`FT(∞,0)`: slope `s<1` at ∞ → slope `s/(1−s)` at 0,
rank `rk − Swan`; tame-at-0 → tame-at-∞) gives:

> `𝓕_j` on `𝔾_m`: rank 2, lisse; **wild at `t=0`** with breaks `(1, 0)` — JH pieces
> `L_{ψ(−1/(4t))}⊗(tame)` (rank 1, slope 1) and a tame character — `Swan₀ = 1`; **TAME at
> `t=∞`**. `[DERIV]`

This matches the A0(4) MEASURED determinant model exactly (`det 𝓕_j ⊃ L_{ψ(−1/(4t))}`, wild at 0,
spectral fit 1.000000) and the stationary-phase critical value `−1/(4t)`. **Correction (first-class,
methodology §6):** `lemma_x_strategy_audit §C.1` placed the family's wildness at ∞ with breaks ½
("Kloosterman-type Ind at `P_∞`"). The invariant content of C.1 — a central-binomial tame count and
`Swan = Θ(4^k)` for tensor powers, base 4 sharp — is UNCHANGED (the count `Σ_{i=j} C(k,i)² =
C(2k,k)` is identical for breaks-(1,0)-at-0), but the wild point is `0`, not `∞`, and the breaks are
`(1,0)`, not `(½,½)`. No downstream conclusion of C.1 is affected. `[DERIV, corrects C.1 locally]`

## 3. The conductor computation (task item 2 — the crux)

Step by step for `𝓣(τ,λ⃗)`, generic stratum (`τ_i ≢ 0`, λ's distinct, no resonances):

1. **Rank** = `2·2·2 = 8` — fixed κ=3 ⇒ fixed rank; no `d`. `[THM]`
2. **Singularities.** Each `[×λ_i]^*𝓕_{τ_i}` is lisse on `𝔾_m`, singular only at `{0,∞}`, because
   dilation `t ↦ λ_i t` maps `{0,∞}` to itself. So `Sing(𝓣) = {0,∞}`: **the singularity count is 2,
   independent of `d`, `p`, and the shift**. (Contrast: additive shifts of Kloosterman-type sheaves
   spawn new finite singular points; the multiplicative structure of our shift is what keeps the
   conductor clean.) `[DERIV]`
3. **Swan at ∞.** Each factor tame at ∞ ⇒ tensor tame ⇒ `Swan_∞ = 0`. `[DERIV]`
4. **Swan at 0 (break count, C.1's technique).** The 8 JH characters of `𝓣|_{I_0}` are indexed by
   `e⃗ ∈ {0,1}³` (wild or tame branch in each factor), with wild coefficient
   `−¼(e_1/λ_1 + e_2/λ_2 + e_3/λ_3)` and break 1 iff the coefficient is ≠ 0, break 0 otherwise.
   Generic λ⃗: 7 wild characters ⇒ `Swan₀ = 7`; λ-resonances (`λ_i = −λ_j`, or `Σ 1/λ_i = 0`) only
   LOWER it. So `Swan₀ ≤ 7` always. `[DERIV]`
5. **Conductor** (KMS's own definition, verified at source: `c = rank + |Sing| + Σ Swan + dim H⁰_c`):
   `c(𝓣) ≤ 8 + 2 + 7 + 0 (+ drops ≤ 14) ≤ 31` — **an absolute constant. `d`-UNIFORM.**
   `dim H¹_c = −χ_c + h⁰ + h² = Swan₀ + O(1) ≤ 9`. `[DERIV]`

> **Neutral structural lemma (the crux, positive).** At fixed κ, the Gauss-pair autocorrelation
> sheaf has conductor bounded by an absolute constant, uniformly in `d` up to and beyond critical
> density `d ≈ √p`. Neither singularity count nor Swan grows with `d`. The `C^κ` Betti wall is
> genuinely ABSENT from the fixed-κ=3 KMS object — C.3's "dodge" is confirmed, not refuted.

**Measured check:** `|I|/p² ≤ 2.31` over 300 random generic shifts, flat–decreasing in `p`
(2.309 → 2.265 → 2.179 at p = 61/97/193) — consistent with `dim H¹_c ≤ 9` and weight ≤ 4
(`|I| ≤ 9p²`), and excluding any `p^{5/2}` (weight-5/trivial-quotient) component, which would grow
×1.78 over this range. `[MEASURED]`

## 4. Geometric irreducibility / degenerate-τ adjudication (task item 3)

**Wild-coefficient rigidity (the break-count doing GKR's local work).** A rank-1-twist isomorphism
`[×λ_i]^*𝓕_{c_i} ≅ ([×λ_j]^*𝓕_{c_j})^∨ ⊗ L` forces the 0-wild-coefficient multisets to match:
`{−1/(4λ_i), 0} = {1/(4λ_j) + γ, γ}` (`γ` = the 0-wild coefficient of `L`, which may be an
Artin–Schreier-in-`1/t` twist). Two solutions only:

- `γ = 0`, `λ_j = −λ_i`: combined with A0(5) this is exactly the **conjugation involution**
  `T_{d−c}(t) = ρ^c(−1)\overline{T_c(−t)}` — i.e. `c_j ≡ −c_i` and `r_j = r_i^{−1}` (since
  `λ(r^{−1}) = −λ(r)`). This is KMS's "special involution ξ" (Def. 1.9, verified at source) for our
  family: **the A0 package + this rigidity = the bountiful axioms restricted to the dilation
  torus.** `[DERIV + VERIFIED src]`
- `γ = −1/(4λ_j)`, `λ_i = λ_j`, `L` wild: excluded by A0(5) **extended to `L_{ψ(γ/t)}`-twists** — an
  honest slight enlargement of standing closure #1 (same finite classical check, now including the
  wild rank-1 twists; the Kummer part is pinned by the A0(4) determinant bookkeeping). `[mod-closure]`

**Consequences.**
- **Generic stratum** (no slot with `τ_i ≡ 0`, `r⃗` off the involution locus): the three dilated
  factors are pairwise non-isomorphic-up-to-any-rank-1-twist; each has SL₂-type geometric monodromy
  (A0(1)+A0(3), mod the Larsen finite-branch closure #2); Goursat–Kolchin–Ribet gives full product
  monodromy and `(V₁⊗V₂⊗V₃)^{G} = 0`: **no trivial subquotient, `H²_c = 0`**, so `|I| ≤ 9p²`.
  λ-resonances (`Σ e_i/λ_i = 0`) merely lower `Swan₀` — they change `dim H¹` by O(1), never create
  invariants. `[THM-mod-closures]`
- **Degenerate locus, completely classified:** `{τ_j = −τ_i, r_j = r_i^{−1}}`. The sector rule
  `Στ_i ≡ 0` then FORCES the third slot `τ_k ≡ 0` — the degeneracy is confined to the
  `τ`-zero-slot (partially-paired-index) stratum, of size `~3d` out of `d²` shifts. On it the pair
  contributes a weight-2 tame invariant (`|T_c|²`-type), and the third factor is `𝓕_0` (reducible:
  wild-quadratic rank-1 ⊕ geometrically-trivial-of-weight-0, trace `−1`). Maximal weight of a
  trivial component of `𝓣` is 2 (never 3: a weight-3 invariant would need all three factors to
  contribute weight-1 invariant lines, impossible by A0(1) irreducibility). Hence even on the
  degenerate locus `|I| ≤ Cp²` — **the same order as generic**. Measured: `max|I|/p² ≤ 1.28` on the
  locus, flat in `p`. `[DERIV + MEASURED]`
- **No resonant-τ small-subgroup degeneracy exists**: the count of degenerate `(τ, r⃗)` is
  `O(d·s²)` against `O(d²s³)` generic — codimension ≥ 1 in both coordinates, and its total
  contribution is bounded in §5.3. `[DERIV]`

## 5. The payoff arithmetic (task item 4) — where the answer lives

### 5.1 Termwise chaining reproduces the triangle exactly

`|S_NP| ≤ Σ_{τ} |C_τ| ≤ d³ · (#τ = d²) · (#r⃗ = s³) · max|I| = C·d⁵s³p² = C·d⁵p^{7/2}` at `s=√p`.
**The bounded conductor per se buys nothing beyond Layer 1**: its Weil saving lives on the
`t`-variable, already spent in the per-class bound. `[DERIV]` (Sanity: the τ-organization exactly
reproduces the corpus triangle — no bookkeeping slippage.)

### 5.2 What is missing, exactly

Target/available ratio = `d·(s/√p)³ = d = p^{1/2}` at criticality: the target needs **full
square-root cancellation across the shift sum** — `√(#τ-range) = √(d²) = d` (task's item 4: the
gain is `√(d²) = d`, not `√d`; and it converts `d⁵ → d⁴` EXACTLY, with zero margin — the derived
counterpart of the measured `KEY = O(1)`, `δ = 0` boundary). Alternatively `√`-cancellation in the
`r⃗`-sum (`s³ → s^{3/2}`) would beat the target by `p^{1/4}`. Both routes fail as follows:

- **τ-face is CIRCULAR (exact).** `Σ_{τ∈ker} Π_i A_{τ_i}(t) = d⁵ Σ_m |W_m(t)|⁶` — an exact Fourier
  identity, machine-verified to 1e−14. The τ-shift sum's √-cancellation IS the μ_s-coset Vinogradov
  sixth moment = Target E = the statement under proof. The corpus theorem "NP = seed Vinogradov
  error" is hereby re-derived from the KMS side, independently and exactly. `[MEASURED, DERIV]`
- **r⃗-face sits at the subgroup-Weil threshold.** Fixing all but one shift, the innermost object is
  `Σ_{r∈μ_s} ρ^{−c}(r−1)·I(λ(r); λ₂,λ₃)` — a twisted sum over a multiplicative subgroup of size
  `s = √p` of a trace function of conductor ≤ C (the 1-parameter restriction of
  `𝓘 = R¹pr_!(𝓕⊠𝓕⊠𝓕)` along the Cayley line — bounded conductor by the same §3 argument).
  Completion costs the `d` dual characters: `(1/d)·d·C√p = C√p = C·s` — **the trivial bound,
  identically, at `s = √p`**. This is the classical `√p` barrier for subgroup exponential sums
  (BGK/HBK regime), hit by a rank-9 non-abelian trace function instead of a linear phase. `[DERIV]`
- **KMS's own theorems are inapplicable as black boxes and quantitatively short even at their
  critical point.** At source: Thm 1.1 needs interval-supported coefficients inside `[1,q−1]` (the
  ab-shift uses integer interval structure + divisor bounds); our index variables are complete
  groups — the complete-range bilinear form IS Plancherel = AGG. And KMS's saving at their critical
  point `M=N=q^{1/2}` is `q^{−1/64}` (Thm 1.1) / `q^{−1/24}` (Thm 1.3) — Hölder-diluted; the target
  here needs the undiluted `p^{−1/2}`. `[VERIFIED src]`

### 5.3 The τ-zero-slot stratum saturates the target order (the floor)

For `τ = (c,−c,0)`-type shifts, the `δ`-branch of `A_0` (`= d(p−1)`) times the involution diagonal
`r_2 = r_1^{−1}` of `Σ_t A_c A_{−c}` gives, using ONLY the exact identities + A0(1)
(`Σ_t|T_c|² = p(p−1) − ρ^c(−1)p`) and 2-fold generic Weil:
`Σ_{these τ} |C_τ| ≍ d·[d³p(s²p^{3/2} + s·p²)] = C·d⁴p^{7/2}` at `s=√p` — **exactly the target
order, from rigid terms with no available cancellation left** (they are moduli of exact squares).
So `α = 4` is the TRUE order of the τ-organized sum: the measured `S_NP ~ d⁴p^{7/2}` with `O(1)`
ratio and sign flips is explained as [rigid `d⁴`-floor stratum] + [generic stratum fluctuating at
`≤ d⁴` iff its `d²`-term shift sum √-cancels]. Layer 2 = "the generic stratum does not exceed the
floor". `[DERIV, consistent with MEASURED KEY=O(1)]`

### 5.4 The reduced atom (the (c) component)

> **REDUCED SUB-COMPUTATION (exact statement).** For `(λ₂,λ₃)` off the classified locus, prove
> ```
>   | Σ_{r∈μ_s} ρ^{−c}(r−1) · I( λ(r), λ₂, λ₃ ) |  ≤  C · s^{2/3} · p²        (s = √p),
> ```
> i.e. a per-variable saving `s^{1/3}` on the subgroup sum of the bounded-conductor trace function
> `I`. Applied in the three nested `r`-variables this gives `Σ|C_τ| ≤ C d²·d³·(s^{2/3})³·p² =
> C d⁵ s² p² = C·d⁴p^{7/2}` — **exactly `α = 4`.** The needed exponent `2/3` is precisely the
> Stepanov/Corvaja–Zannier ceiling exponent the corpus proved sharp for the collision-count face
> (`targetE_stepanov_ceiling.md`) — the count-face ceiling and the sum-face requirement meet at the
> same `2/3` (PUN-GUARD: same exponent, adjacent but distinct objects — sum vs count; the corpus's
> `NP = Vinogradov count` theorem is why the coincidence is structural, not verbal). Status: for
> NON-abelian bounded-conductor trace functions over `μ_{√p}`, `[NOT FOUND]`; the best known
> subgroup technology (HBK `|Σ_{x∈H}e_p(ax)| ≪ |H|^{5/8}p^{1/8}`, i.e. saving `s^{1/8}` at
> `s=√p`, rank-1 phases only) delivers 3/8 of the needed 3×`s^{1/3}` in exponent. `[OPEN]`

## 6. Verdict against the task's three options (task item 5)

- **(a) `d⁴` FORCED: NO.** No complete chain exists; the shift-sum √-cancellation is not delivered
  by any tool in or out of the corpus (§5.2).
- **(b) OBSTRUCTION — PRIMARY.** Named mechanism: **shift-completion threshold at critical
  density**. NOT conductor growth (conductor ≤ 31, `d`-uniform — §3 crux passes); NOT a degenerate
  τ-locus (classified, confined, `O(d⁴p^{7/2})` — §4/§5.3); but the third named possibility: the
  saving applies to the wrong variable. The bounded-conductor Weil bound lands on `t` (spent by
  Layer 1); the required `√(#shifts) = p^{1/2}` must come from shift sums that are complete group
  sums over `ℤ/d`-torus (circular: exactly the sixth moment) or over `μ_{√p}` (completion-trivial:
  the classical subgroup barrier). The KMS mechanism is thus CONSUMED, not violated — its two
  genuine inputs (bounded conductor, pointwise irreducibility of the shift-sheaf) are both
  established here for our family, and the machine still terminates on the same atom as every
  other face: `#characters × √p = trivial` at `d ≈ √p`. `[OBSTRUCTION — neutral structural lemma]`
- **(c) REDUCED — SECONDARY, real.** The single cleaner sub-computation of §5.4: an `s^{2/3}`
  subgroup-sum bound for ONE bounded-conductor trace function in ONE variable over `μ_{√p}`. This
  is the sharpest localization of Layer 2 the corpus now has: conductor and irreducibility are
  settled (the two KMS prerequisites), and everything open is compressed into a single classical-
  shaped inequality — a Stepanov-for-trace-functions statement, adjacent to (but beyond) HBK.

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Gauss-collapse `A_c(t) = dΣ_{r∈μ_s∖1}ρ^{−c}(r−1)T_c(λ(r)t) + d(p−1)δ_{c0}`, `λ(r)=(r+1)/(r−1)` | `[DERIV + MEASURED ≤6e−12, three (p,d)]` |
| 2 | τ-sheaf `𝓣(τ,λ⃗) = ⊗_i[×λ_i]^*𝓕_{τ_i}`: rank 8, `Sing={0,∞}`, `Swan_∞=0`, `Swan₀≤7`, `c(𝓣) ≤ 31` absolute, `d`-UNIFORM | `[DERIV]` |
| 3 | fixed-κ dodge of the `C^κ` wall CONFIRMED: no `d`-growth in conductor (dilations preserve `{0,∞}`) | `[DERIV]` |
| 4 | `𝓕_j` local structure: wild at 0, breaks `(1,0)`, `Swan₀=1`, TAME at ∞ (Laumon FT + A0(4) det model); corrects C.1's ∞-placement; C.1's Θ(4^k)/base-4 conclusions unaffected | `[DERIV, correction]` |
| 5 | wild-coefficient rigidity: only rank-1-twist isos among dilated members = conjugation involution `{τ_j=−τ_i, r_j=r_i^{−1}}` (+ one A0(5)-extension closure); = KMS "special involution/bountiful" axioms for our family | `[DERIV, THM-mod-closures, VERIFIED src]` |
| 6 | generic stratum `H²_c=0` (GKR), `dim H¹_c ≤ 9`, `|I| ≤ 9p²`; measured `max|I|/p² ≤ 2.31`, flat–decreasing in p (excludes `p^{5/2}`) | `[THM-mod-closures + MEASURED]` |
| 7 | degenerate strata: max trivial-component weight 2 (never 3) ⇒ `|I| ≤ Cp²` there too; measured ≤ 1.28·p² | `[DERIV + MEASURED]` |
| 8 | termwise chaining = `d⁵p^{7/2}` exactly (triangle); needed extra = `√(#τ) = d = p^{1/2}`, threshold with zero margin | `[DERIV]` |
| 9 | τ-face circular: `Σ_{τ∈ker}ΠA_{τ_i} = d⁵Σ_m\|W_m\|⁶` EXACT (1e−14); independent re-derivation of "NP = seed Vinogradov error" | `[MEASURED + DERIV]` |
| 10 | r-face at subgroup-Weil threshold: completion over `d` characters trivial at `s=√p`; KMS thms inapplicable (complete ranges) and Hölder-diluted (`q^{−1/64}` at their own critical point) | `[DERIV + VERIFIED src]` |
| 11 | τ-zero-slot stratum saturates `d⁴p^{7/2}` from exact identities ⇒ `α=4` is the true order; explains measured `KEY=O(1)`, no margin | `[DERIV]` |
| 12 | REDUCED ATOM: `s^{2/3}` subgroup-sum bound for the bounded-conductor trace function `I(λ(r);·)` over `μ_{√p}` ⇒ `α=4`; per-variable exponent = the Stepanov/CZ ceiling exponent; for non-abelian trace functions `[NOT FOUND]` | `[DERIV + OPEN]` |
| 13 | net: (b) obstruction "shift-completion threshold at critical density" + (c) reduction; conductor & irreducibility PASS; C1/Layer-2 `[OPEN]` unchanged; no commit | `[VERDICT]` |

## Sources & numerics

- Kowalski–Michel–Sawin, *Bilinear forms with Kloosterman sums and applications*, Annals of Math.
  186 (2017); arXiv:1511.01636v4 §§1–2 read at source this session. Pinned: Thm 1.1 ranges
  `1≤M≤Nq^{1/4}`, `q^{1/4}<MN<q^{5/4}`, bound `‖α‖‖β‖(MN)^{1/2}(M^{−1/2}+(MN)^{−3/16}q^{11/64})`,
  saving `q^{−1/64+ε}` at `M=N=q^{1/2}`; Thm 1.3 (type I) saving `q^{−1/24+ε}`; mechanism = shift
  by `ab` → sum-product sheaves `K, R` with required bounds `Σ_r K ≪ q^{1/2}`, `Σ_r R ≪ q`,
  `Σ_r R_λ\bar R_{λ'} = δ(λ,λ')q² + O(q^{3/2})`; prerequisites = bounded conductor (Betti numbers
  uniform in q) + geometric irreducibility + pointwise-in-λ non-isomorphism (Deligne
  semicontinuity/vanishing cycles); "bountiful" Def. 1.9 with the special involution ξ.
  `[VERIFIED src]`
- Corpus: `lemma_x_strategy_audit.md §C.1/C.3`, `monodromy_layer2_attack.md §2/§5/§8`,
  `a0_monodromy_family.md` A0(1)–(5), `partial_c1_dispersion_route.md §2`,
  `layer2_what_we_know.md`, `targetE_stepanov_ceiling.md`.
- Numerics (this session): `experiments/kappa3_verify_tau_sheaf.py` — collapse identity ≤ 6e−12;
  `max|I|/p²` = 2.309/2.265/2.179 generic, 1.279/1.216/1.133 on the involution locus
  (p = 61/97/193); τ-Fourier re-collapse ≤ 6.5e−14. `[MEASURED, reproducible]`

**No owned file modified. No commit. C1 `[OPEN]` unchanged.**

---

## Adversarial adjudication (final)

*2026-07-23, adversarial adjudicator (final pass on the κ=3 frontier). Read IN FULL: this note
(sheaf leg), `kappa3_autocorr_numerics.md` + `experiments/kappa3_autocorr_out.txt` (numerics leg,
42 domains, p ≤ 4177), `lemma_x_strategy_audit.md §C`, `monodromy_layer2_attack.md §5/§8`,
`amplification_sup_norm_route.md` (incl. its adversarial verification V.1–V.4). Charge: cross-check
the legs, attack any d⁴ claim, verify the obstruction, rule for the campaign. NO COMMIT.*

### A.1 Cross-check of the two legs (leg-vs-leg)

| quantity | sheaf leg (prediction) | numerics leg (measurement) | verdict |
|---|---|---|---|
| degenerate τ-locus | conjugation involution `{τ_j=−τ_i, r_j=r_i^{−1}}`; sector rule forces the third slot `τ_k≡0`; size `~3d` of `d²`; complete | exactly the 3 wall subgroups `{τ_i=0}∩Tau0`; `3(d−1)`, p-independent; **zero off-wall outliers in 42/42 domains** (eqpair/half never enhanced) | **MATCH, exactly.** On `Tau0`, `τ_k=0 ⟺ τ_j=−τ_i` — the two descriptions are the SAME set; counts agree; the sheaf classification's completeness is corroborated (no unpredicted degeneracy found anywhere). |
| generic-τ level vs conductor | `\|I\| ≤ 9p²` (rank 8, `dim H¹_c ≤ 9`, wt ≤ 4); measured here ≤ 2.31·p², flat | `med\|C^{NP}_τ\| = (1.2–3.0)·d^{1.5}p^{3.5}`, fit `d^{1.41}p^{3.43}`, R²=0.999; `med\|A_u\|/(d√(sp)) = 0.65–0.81` flat over 2 decades | **MATCH.** `d³·s^{3/2}·p²\|_{s=(p−1)/d} = d^{1.5}p^{3.5}` — i.e. bounded-conductor `\|I\|≍p²` PLUS full `√`-cancellation per r-variable. The measured per-variable saving (`s^{1/2}`, median level) exceeds the `s^{1/3}` the §5.4 atom needs — in-range corroboration WITH margin. |
| exact identity structure | τ-Fourier re-collapse to the sixth moment, 6.5e−14 | identity I2 (same stripe identity, Fourier form), ≤ 1e−15, 44/44 PASS + brute-force d⁶ I5 | **MATCH** — two independent implementations of the same identity. |
| aggregate scaling | triangle `d⁵p^{7/2}`; needed saving `= d`; **§5.3 floor: `S_NP ≍ d⁴p^{7/2}`, "explains KEY=O(1)"** | `\|S_NP\| = c·d^{3.97}p^{3.00}` (R²=0.995); `KEY ~ p^{−0.528}` on the critical line; sign stably NEGATIVE (41/42) | **d-exponent MATCH (α=4, d⁵ excluded by ~p). p-level MISMATCH: defect in the SHEAF leg — see D1.** |

### A.2 Defects found (with leg assignment)

- **D1 — SHEAF leg, §5.3 + verdict item 5 + ledger 11: floor misattribution (the one substantive
  defect).** §5.3 computes its rigid `d⁴p^{7/2}` stratum from `Σ_τ |C_τ|` — but the corpus object
  `S_NP` is the PAIRED-SUBTRACTED sum (`S_NP = Σ(C_τ − P_τ)`, numerics I3/I5, brute-force verified).
  The rigid "moduli of exact squares" — δ-branch of `A_0 ⊇ Σ_j|T_j|²` times the involution
  r-diagonal — are, to leading order, precisely the transposition-PAIRED mass on the wall, which
  `S_NP` excludes. Measured truth: the NP wall stratum sits at `S_wall ~ d^{3.94}p^{3.01}`, a full
  `√p` BELOW the claimed floor. Consequences: (i) "α=4 is the TRUE order" survives in the
  d-exponent but NOT at the `p^{7/2}` normalization — the true in-range law is `−c·d⁴p³`;
  (ii) "explains the measured `KEY=O(1)`" is SUPERSEDED — `KEY=O(1)` was the small-p head
  (p ≤ 577) of a measured `p^{−0.53}` decay, and the corpus's "no margin / sign flips"
  (`monodromy_layer2 §5/§8.2`) is likewise superseded in-range (sign is stably negative; margin
  grows). §5.3 must be re-derived against the paired-subtracted object before write-up.
- **D2 — SHEAF leg, §5.4 payoff line: exponent-bookkeeping gap in the reduction.** The atom as
  stated is SINGLE-variable. Applied as literally available (bound the innermost `r₁`-sum, trivial
  on `r₂,r₃`) it gives `Σ\|C_τ\| ≤ d⁵s^{8/3}p²` — short of `α=4` by `p^{1/3}` at criticality. The
  claimed `(s^{2/3})³` requires the atom to hold at each nesting level, i.e. bounded-conductor
  structure for the SUBGROUP-summed hybrids (`Σ_{r₁∈μ_s}…` is not a geometric pushforward, so the
  §3 conductor argument does not automatically transfer), or a genuinely trilinear atom. The (c)
  reduction stands in spirit — conductor and irreducibility settled, open kernel localized — but
  the payoff line as written overclaims one structural step. Repair: state the reduced atom in
  nested/trilinear form, with the hybrid-conductor closure flagged `[OPEN]`.
- **D3 — NUMERICS leg: no substantive defect found.** Identity discipline (I1–I5, 44/44, two
  brute-force d⁶ anchors), scope discipline ("licenses nothing asymptotic", dense-line convention
  stated, grid cross-check honest), and tagging (F4 main-term reading correctly `[HEURISTIC]`) all
  hold up. One reading guard: "DECIDED IN-RANGE" is exactly that — in-range (p ≤ 4177, 2 decades);
  it is corroboration, not proof, and the note itself says so (§4).

### A.3 Attack on the d⁴ claim (adjudicated)

**Neither leg claims d⁴ FORCED as proved, and the adjudicator confirms no such claim is available.**
The combined verdict is: OBSTRUCTION (proof level) + strong in-range measurement that d⁴ — indeed
`d⁴p³` — is TRUE. Attacks run: (i) exponent bookkeeping — the triangle/needed-saving arithmetic
(§5.1–5.2) is exact and reproduces the corpus threshold with no slippage; the one bookkeeping error
found is D2 (in the REDUCTION, not in the obstruction). (ii) Conductor d-uniformity — the
mechanism (multiplicative dilation preserves `{0,∞}`; rank fixed at 8; `Swan₀ ≤ 7` by break count)
is sound and is corroborated twice numerically (flat `|I|/p²`, excluding `p^{5/2}`; flat A-level
ratios over two decades). (iii) Irreducibility inputs — A0(1)/(3)/(5) used as banked, plus one
honestly-flagged enlargement of closure #1 (wild `L_{ψ(γ/t)}` twists); GKR application standard;
correctly tagged `[THM-mod-closures]`. (iv) Numerics licenses — the `d^{3.97}p^{3.00}` law is a
42-domain in-range fit; any promotion of it to an asymptotic theorem would be numerics-extrapolation
dressed as proof, and neither leg commits that sin. **Ruling: no d⁴ proof exists; the claim
structure of both legs is honest.**

### A.4 Obstruction ruling

**The named obstruction — shift-completion threshold at critical density — is REAL, COMPLETE, and
cross-leg robust; it is not an artifact of either leg's setup, and it does not rest on the
defective §5.3.** The τ-face circularity is an exact identity verified independently by both legs
(6.5e−14 sheaf; ≤1e−15 × 44 domains numerics); the r-face subgroup-Weil threshold
(`d` characters × `√p` = trivial at `s=√p`) is the classical barrier; KMS inapplicability
(complete ranges; `q^{−1/64}` at their own critical point) is `[VERIFIED src]`. Implication for
Missing Lemma X and C1: **the κ=3 frontier does NOT close vacuously — it reduces.** Lemma X
(general κ) stays `[OPEN]`, but its unique tractable sub-case now has BOTH KMS prerequisites
settled in its favor and the open kernel compressed into two named decidable targets:
1. **The subgroup atom (§5.4), in its D2-repaired nested/trilinear form** — per-variable `s^{1/3}`
   saving beyond completion for a bounded-conductor non-abelian trace function over `μ_{√p}`;
   measured to hold at the median with `s^{1/2}` (margin `s^{1/6}` per variable). `[OPEN]`
2. **NEW, from numerics F4 — main-term identification:** the aggregate is BIAS-dominated with a
   stable negative main term `−c·d⁴p³` (c ≈ 5–10 in-range); candidate mechanism = the k=3 analog of
   the exact k=2 sum-resonance overcount (`R₂ = 2s²−s`). If identified as a rank/multiplicity term
   in the Weil-II bookkeeping of the aggregate sheaf, Layer-2 at w=2 becomes
   "main term (identified, `√p` below target) + fluctuation (must merely stay sub-main)" — a
   strictly easier shape than "prove cancellation at exact threshold". This is the sharpest
   decidable next computation the frontier now has. `[OPEN, decidable]`

### A.5 FINAL RULING for the campaign (amplification probe folded in)

`amplification_sup_norm_route.md` exists and its verdict (b) — the last "import a worst-case
technique" door CLOSES (flat-dual degeneration; diagonal-energy circularity; amplifier-invariant
triangle; `δ_certified = 0`; even counterfactual IS-grade δ is 2–16× below every deployment
threshold) — SURVIVED its own adversarial verification (V.4). With this adjudication the route map
is complete and consistent:

| route | status |
|---|---|
| moments / tensor-power k-uniform sieve | dead `[THM]` (`C = rank² = 4`, GOS + break count, `lemma_x_strategy_audit §C.1`) |
| large sieve / dispersion (BV→EH) | wall = Lemma X `[OPEN]` |
| log-correlated / FHK branching | ruled out by measurement |
| amplification / direct sup-norm | CLOSED (adversarially verified) |
| **κ=3 KMS autocorrelation (this frontier)** | **OBSTRUCTION (named, robust) + REDUCTION: conductor ≤ 31 d-uniform `[DERIV+MEASURED]`, irreducibility `[THM-mod-closures]`, truth measured `−c·d⁴p³` in-range, open kernel = targets A.4(1)/(2)** |

**Honest complete state of C1:** `[OPEN]`, unchanged — one named lemma (Lemma X), no proved
sub-case. What IS bankable from this frontier: the exact factorization/locus identities
`[THM-elementary, machine-verified]`; the τ-sheaf conductor and the fixed-κ dodge of the `C^κ`
wall `[DERIV+MEASURED]`; irreducibility `[THM-mod-closures]`; the obstruction as a neutral
structural lemma; the measured laws `[MEASURED, in-range only]`. **Actionable before write-up:**
(1) correct §5.3 per D1 and annotate `monodromy_layer2 §5/§8.2` — "KEY=O(1), no margin, sign flips"
is superseded by the measured `p^{−0.53}` decay and stable negative sign; (2) restate the reduced
atom per D2; (3) the one research-worthy probe left on this frontier is A.4(2), main-term
identification — decidable Weil-II bookkeeping, and it would upgrade the write-up's Layer-2
section from "at threshold" to "main term identified, fluctuation open". Nothing else on this
frontier is actionable at proof level. **C1 `[OPEN]`. No commit.** `[VERDICT]`

| # | adjudication claim | tag |
|---|---|---|
| A1 | degenerate loci of the two legs are the SAME set (`τ_k=0 ⟺ τ_j=−τ_i` on `Tau0`); counts and completeness agree | `[DERIV + MEASURED]` |
| A2 | generic-τ level matches bounded conductor + measured `√`-cancellation per r-variable (`d^{1.5}p^{3.5}` law derived from `\|I\|≍p²`) | `[DERIV + MEASURED]` |
| A3 | D1: §5.3 floor = paired transposition mass, misattributed to `S_NP`; true NP law `−c·d⁴p³`, `√p` below; KEY=O(1)/sign-flips superseded | `[DEFECT — sheaf leg]` |
| A4 | D2: §5.4 payoff needs nested/trilinear atom (subgroup hybrids not bounded-conductor for free); single atom gives only `d⁵s^{8/3}p²` | `[DEFECT — sheaf leg, repairable]` |
| A5 | numerics leg clean; in-range scope discipline maintained | `[VERIFIED]` |
| A6 | no d⁴ proof exists or is claimed; obstruction real, cross-leg robust, independent of D1 | `[VERDICT]` |
| A7 | frontier reduces to two decidable targets: repaired subgroup atom; main-term identification (`−c·d⁴p³`, k=2-overcount analog) | `[OPEN, sharpened]` |
| A8 | amplification door closed (verified); route map complete; C1 `[OPEN]` unchanged; no commit | `[VERDICT]` |
