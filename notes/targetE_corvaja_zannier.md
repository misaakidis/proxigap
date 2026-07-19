# Target E: the first rigorous bound past the `d`-wall — `R_3 ≤ C s^{11/3}` via Corvaja–Zannier

*2026-07-20. Result of the literature search. The collision-conic reduction
(`targetE_conic_stepanov.md`) plus the **subgroup-points-on-a-curve** bound of
Corvaja–Zannier imports a rigorous `R_3 ≤ C s^{11/3}` at the prize point — the
**first** sub-`s^4` bound there, better than Theorem 3 (`s^4`) and than
Mansfield–Mudgal (`s^{4−1/9}`, valid only `s≪\sqrt p`). Verified:
`experiments/targetE_cz_bound.py`. Source: `refs/019-0112.pdf` (Makarychev–Vyugin
2019), which quotes Corvaja–Zannier (2013) and García–Voloch (1988).*

## The imported theorems

> **García–Voloch (1988, J. Number Theory 30, 345–356).** For a subgroup
> `G ⊂ 𝔽_p^×` with `|G| < (p−1)/((p−1)^{1/4}+1)` and `μ≠0`,
> `|G ∩ (G+μ)| ≤ 4|G|^{2/3}`.

> **Corvaja–Zannier (2013, JEMS 15, 1927–1942), Corollary 2.** For a smooth
> projective absolutely irreducible curve `X/\overline{𝔽_p}` and coordinate
> functions `u,v` **multiplicatively independent modulo constants**, with
> `χ = |S|+2g−2` (`S=` zeros/poles of `u,v`),
> `#\{(x,y)∈X : x,y∈G\} ≤ \max\big(3\sqrt[3]{2}\,χ^{1/3}|G|^{2/3},\ 12χ|G|^2/p\big).`

(Makarychev–Vyugin 2019, Thm 2, generalize to unions of cosets:
`#𝒩 ≤ 12mng\,h^{2/3}|G|^{2/3}` for irreducible bidegree-`(m,n)` `P`,
`10^3<|G|<\tfrac13 p^{3/4}h^{-1/4}`.)

## The theorem

> **Theorem.** Let `s = 2^v` and `s ≲ p^{3/4}` (in particular the prize point
> `s ≍ \sqrt p`). Then `R_3 = #\{(a,b)∈μ_s^6 : \sum a_i=\sum b_i,\ \sum
> a_i^2=\sum b_i^2\} ≤ C\,s^{11/3}` for an absolute constant `C`.

*Proof.*
1. **Reduction (`ℓ∞·ℓ¹`).** `R_3 = \sum_{u,v} N_{\mathrm{trip}}(u,v)^2` with
   `\sum_{u,v}N_{\mathrm{trip}} = s^3`, so `R_3 ≤ (\max_{u,v}N_{\mathrm{trip}})\,s^3`.
2. **Triples → conic.** `N_{\mathrm{trip}}(u,v) ≤ N(u,v) := #(μ_s^2 ∩ C_{u,v})`,
   `C_{u,v}: r^2+rr'+r'^2−u(r+r')+v=0`: each size-3 fibre with elementary
   symmetric data `(u,v)` yields `6` collision pairs on `C_{u,v}`, distinct fibres
   disjoint (`targetE_conic_stepanov.md`, Prop 1).
3. **Conic → `s^{2/3}`.** `C_{u,v}` is absolutely irreducible (non-degenerate
   `(u,v)`), genus `0`, `χ ≤ 6`, and `u=r,\ v=r'` are multiplicatively independent
   modulo constants — the leading form `r^2+rr'+r'^2` is never `rr'=c`, so the
   conic is not toric (`targetE_conic_stepanov.md`, Prop 2). Corvaja–Zannier
   Cor. 2 gives `N(u,v) ≤ \max(3\sqrt[3]2\,χ^{1/3}s^{2/3},\,12χ s^2/p) ≤ C s^{2/3}`
   for `s ≲ p^{3/4}` (the second term is `O(1)` at prize).
4. **Degenerate `(u,v)`.** `r^2+rr'+r'^2` factors over `𝔽_p` iff `p≡1\,(3)`; then
   `C_{u,v}` can split into two lines of slope `ω,ω^2` (primitive cube roots).
   Since `3∤s`, `ω∉μ_s`, so these lines are **not adapted**, and
   García–Voloch / Makarychev–Vyugin bound their subgroup points by `≤ C s^{2/3}`
   as well. Hence `N(u,v)≤C s^{2/3}` for **all** `(u,v)`.

Combining, `R_3 ≤ C s^{2/3}·s^3 = C s^{11/3}`. ∎

**Verified:** `\max_{u,v}N(u,v)` is `O(1)` (`≤ 20` for `s ≤ 64`, both `p≡1,2\,(3)`)
— far under `C s^{2/3}` — and `R_3 ≤ N s^3 < 2s^4` at every tested prime.

## Why it matters

- **First bound past the wall at prize.** The corpus's best *at* `s≍\sqrt p` was
  Theorem 3, `R_3 ≤ 2s^4` (one factor `d=\sqrt p` above the truth `s^3`). This gives
  `R_3 ≤ C s^{11/3}` — the gap drops from `d = p^{1/2}` to `s^{2/3}=p^{1/3}`.
- **Beats Mansfield–Mudgal, in the right regime.** MM give `R_3 ≪ s^{4−1/9} =
  s^{3.889}`, and only for `s ≪ \sqrt p`. Corvaja–Zannier via the conic gives
  `s^{11/3}=s^{3.667}` — a **better exponent**, valid up to `s ≲ p^{3/4}`,
  **including** the prize edge `s≍\sqrt p` and the annulus `\sqrt p ≪ s ≪ p^{3/4}`
  that `live_routes_B2.md`'s regime map marked **"OPEN even for power saving."**
  That open cell is now closed (power saving), and MM's exponent improved.
- **The route the corpus missed.** The regime map cited Mansfield–Mudgal but not
  Corvaja–Zannier; the per-conic (`ℓ∞`) reduction is what makes the subgroup-curve
  bound applicable, and it lands a better exponent in a wider range.

## Honest scope

- **Rigorous**, modulo the two published theorems (García–Voloch; Corvaja–Zannier)
  and the elementary reduction (Props 1–2). No new geometry.
- **Not the endpoint.** `s^{11/3}` is still a factor `s^{2/3}` above the truth
  `R_3 ≍ s^3` (measured; `max N = O(1)`, not `s^{2/3}`). The sharp `O(1)`-per-conic
  bound — hence `R_3 ≤ C s^3`, the sufficient `≍`-form — remains open and is the
  Stepanov endpoint (`conic_subgroup_problem.md`); Corvaja–Zannier is the provable
  `s^{2/3}` intermediate, not the sharp `O(1)`.
- The `s=2^v` hypothesis is used only in step 4 (to keep the degenerate lines
  non-adapted); for `3∤s` generally it also holds. For `3∣s` the cube-triple lines
  are adapted — exactly the char-0 excess `4s^2−12s` (route1a), correctly outside
  the FFT domain.

## Status

| item | status |
|---|---|
| García–Voloch / Corvaja–Zannier subgroup-curve `s^{2/3}` | **[CITED]** (`refs/019-0112.pdf`) |
| reduction `R_3 ≤ (\max N_{\mathrm{trip}})s^3 ≤ N s^3` | **[THEOREM]** (Props 1–2) |
| conic not toric ⟹ CZ applies; `s=2^v` lines non-adapted | **[THEOREM]** |
| **`R_3 ≤ C s^{11/3}` for `s=2^v`, `s≲p^{3/4}`** | **[THEOREM]** — first past the wall at prize |
| beats MM `s^{4−1/9}` and closes the `\sqrt p≪s≪p^{3/4}` power-saving cell | **[THEOREM]** |
| sharp `R_3 ≤ C s^3` (`O(1)` per conic) | **[OPEN]** — the Stepanov endpoint |
