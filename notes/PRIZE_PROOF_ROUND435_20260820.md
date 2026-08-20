# PRIZE ROUND 435 — the minimal chain, the class equation, and a budget correction: the reflection strata break the family-level census

**2026-08-20. Symbolic only.** The brainstorm toward a maximally elementary chain produced: one
new exact theorem (§1), one **finding that corrects the chain** (§2 — C7's family-level budget
cannot close; part2's reflection families, dropped in the carry-grading transition, must be
restored and priced at image level), the two-horn image budget that resolves it (§3), and the
twelve-item minimal chain (§4). Statuses tagged; machine checks owed in §6.

---

## 1. The class equation `[P]` — and the free-orbit congruence

`μ_n` acts on every family by rotation (`e_j(ζT) = ζ^j e_j(T)`). Every nontrivial subgroup
`μ_d ⊆ μ_n` (`d > 1`, `d | 2^k`) contains `−1`, so:

> a solution with any nontrivial rotation symmetry is antipodal; every non-antipodal solution has
> a free orbit of size exactly `n`. Hence, for odd `j` (B15):
> ### `|ℱ_j| ≡ C(h, m/2) (mod n)` — the family equals the crystal modulo `n`, exactly.

One line, any rate with `m` even. The census's leading term is *forced* by the 2-group class
equation, and the excess `Σ_{t≥1}Ξ_t` is a multiple of `n` (asymmetric solutions come in
rotation packets). The strata are the isotropy filtration refined by displacement `|T Δ (−T)|`
(the carry grade), and the certificate map is equivariant (B7): **the whole census architecture
is one group action and two class equations — configurations upstairs, certificates downstairs —
compared through an equivariant map.** This is the elementary skeleton the minimal chain (§4)
is built on. In the modular-representation register: the kernel law is a Nakayama-graded
independence statement over `𝔽₂[C_{2^{k−1}}]` — the simplest modular setting there is.

## 2. FINDING — the reflection strata break the family-level budget `[P for the count]`

part2 `thm:middle` (proved in `paper-decoding-capacity/part2`, and **dropped** when the
window/vote taxonomy was dissolved into the carry grading — supersession ledger #6/#9 overshot):
a `σ_c`-symmetric `T` (`T = c/T`) containing both poles has `e_{m/2}(T) = 0`. Consequences at the
**crystal pencil** `j* = m/2`:

- Each of the `h = n/2` pole-reflections contributes `C(h−1, m/2−1)` solutions
  (part2 `prop:reflcount`). Overlaps: symmetry under two reflections ⟹ rotation-invariance ⟹
  antipodal (§1) — so distinct reflections' families are essentially disjoint off stratum 0.
- These sets pair `x` with `c/x`, not `−x`: generically **antipodally poor**, carry grade
  `t ≈ m/2` — the deep strata.
- Size at the instance (`n = 256`): `≈ (n/2)·C(127, 62) ≈ (n/4)·Ξ₀ = 2^6·Ξ₀ ≈ 2^{130.2}` —
  **above the allowance `2^{127}`.**

Therefore: **(i)** C7's family-level budget (`|Bad| ≤ Σ_t Ξ_t`, needing `1 + Θ ≤ 2^{2.85}`) is a
true inequality that *cannot close the prize* — `Θ ≥ 2^6` at the crystal pencil.
**(ii)** K2 as transcribed in this chain — a family-level stratum decay `W(2t)/W(0) ≈ 2^{−2t}` —
is **false at deep `t`** at the crystal pencil (either the transcription mis-scoped the original
measurement or the measurement missed the middle pencil's deep strata; machine re-check owed,
§6). **(iii)** The prize is *not* thereby attacked: the measured F1 images tracked the crystal
(`+0.475` bits at `n = 32` against a `≈ 2^3` family excess there), so the reflection **images
collapse** — the two-horn dichotomy (B32) is not an optimization but a necessity.

## 3. The two-horn image budget `[P-form; the resolution]`

The operative safety budget is at **image** level, priced by symmetry:

> `|Bad| ≤ Σ over strata: (asymmetric strata) 2^{−bits}·(family) + (symmetric strata) census of
> the QUOTIENT instance.`

- **Asymmetric horn:** each unit of asymmetry pays digit-bits — the kernel law (K1, B38/B42).
- **Symmetric horn:** a `σ_c`-symmetric configuration is a point of the **Joukowski quotient**
  (variables `x + c/x`): a half-size instance; its certificate is a symmetric-function value on
  `≈ h` quotient points, so its image is a *smaller instance's census* `≈ 2^{(h/2)H(·)}` — at the
  instance `≈ 2^{63}`, and the union over all `h` reflections `≈ 2^{70} ≪ 2^{127}`. `[route;
  M-supported at n ≤ 32]`
- Both horns are **renormalization-closed**: asymmetric ⟹ bits (self-similar by B38), symmetric
  ⟹ smaller instance (self-similar by the quotient). The census satisfies a divide-and-conquer
  recurrence dominated by the crystal, with the cliff automatic.

This *retro-explains* the corpus: F1's margins were measured at image level because only image
level is true; part2's §families2 ("the reflection families … enter the instantiation as
explicitly separate terms") was right and is hereby restored.

## 4. The minimal chain (the dream form) — twelve items

```
D1  certificate     one witness, one challenge; Bad = im(cert)              [subtraction]  [P]
D2  locator         certification = a coefficient window of Q·V_T;
                    configurations = degree-m divisors of x^n − 1           [division]     [P]
D3  answer point    codim 1 always fires, codim 2 generically not:
                    δ* = 1 − ρ − 2/n                                        [linear alg]   [P]
D4  attack          the certificate at the horizon is ∏T; equidistribution
                    + quotient line ⟹ both capacities ≤ δ*, all rates       [equivariance] [P]
D5  three faces     n = 2^k: 𝔮 one point, ∞ cubic lattice, 𝔭 split          [smoothness]   [P]
D6  digits = moves  e_j(T^δ) = Σ_W (−2)^{|W|}(∏α)·e_{j−|W|}(T̂∖W)           [distribute]   [P]
D7  class equation  strata = isotropy × displacement; |ℱ_j| ≡ C(h,m/2)
                    mod n; two class equations linked by cert               [Burnside]     [P]
D8  kernel law      gradient of the condition = condition of the
                    subconfiguration; one-bit grading ⟹ vanishing needs
                    pairings ⟹ pairings are symmetries                      [descent]      [O: base
                    + skeleton proved; composition open]
D9  quotient horn   symmetric strata = smaller instances (Joukowski);
                    their images are lower-level censuses                   [symmetry]     [route]
D10 image budget    census = crystal × (1 + geometric series from D8)
                    + quotient censuses from D9; ≤ 2^A iff n in the band;
                    octave; cliff                                           [arithmetic]   [P-form]
D11 prime           all p-dependence = one congruence Σε_iω^i ≡ 0 (p)
                    with no short ternary solution; absent above the
                    floor, decidable below, non-theorem-izable              [product formula] [P/O]
D12 two-sided       max|Bad| at the symmetric line, where the class
                    equations are exact: both halves from one formula       [assembly]     [O]
```

Everything else in CHAIN is scaffolding for D8 and D9. The engine is a single well-founded
descent: **every stratum either pays bits or maps to a smaller instance.** Necessity and
sufficiency come from D7/D12 being equalities (class equations), not bounds; non-vacuity from
D4's attack and stratum 0's exact realisation.

## 4b. The rate-cell principle `[P + observation]` (user directive, mid-round)

**"The rate is how many cells the fold is merging."** Made exact: at rate `ρ = 2^{−τ}` the
horizon fold is `x ↦ x^{2^τ}`, merging `μ_{2^τ}`-cosets (**rate-cells** of `2^τ` points) and
carrying the domain onto exactly the code dimension: `n/2^τ = κ` — the interpolation horizon,
where every window is syndrome-free. Consequences:

- **The general-rate crystal** `[P]`: a full rate-cell contributes
  `∏_{ζ∈μ_{2^τ}}(1 + uζz) = 1 − (uz)^{2^τ}` (one line), so full-cell supports have
  `E_T ∈ 𝔽[z^{2^τ}]`, killing every `e_j` with `2^τ ∤ j` — B15 is the `τ = 1` case, and the
  carry grading, class equation (§1) and two-horn budget all generalize with cell group
  `μ_{2^τ}` in place of `{±1}` (isotropy = coset-closure; displacement = coset incompleteness).
- **The structural answer point** `[observation]`: rung `a = 2^τ = 1/ρ` — *one full rate-cell
  spared* — folds by the rate's own fold to rung 1 downstairs. It matches the dyadic-top menu at
  three of four rates (`{2, 4, 8}` at `{1/2, 1/4, 1/8}`); at `1/16` the observed top `8` is
  **allowance-limited** below the structural `16` (the census already fits at rung 8). Conjecture
  refinement: `a* = min(structural 1/ρ‑regime, allowance-limited dyadic top)` — the two regimes
  of C10's band, now with a mechanism.
- **Why rate `1/2` is canonical**: it is the unique menu rate whose rate-cell is the antipodal
  pair, i.e. whose cell group is the central `{±1}` — which is exactly why the `t`-grading, B15,
  and B43's class equation are cleanest there. Lower rates are the same theory over the bigger
  cyclic cell group.

## 5. Smaller items from the brainstorm

- **Nakayama register** (§1): rank-over-`A` vs rank-over-gr is Nakayama; B42 is its graded form.
- The free-orbit congruence generalizes down the tower (each level's family ≡ its crystal mod the
  level's group order) — a hierarchy of exact congruences for machine cross-checks.
- The image-side class equation `|Bad ∖ {0}| ≡ 0 (mod n/g)` (B7) pairs with §1's: any candidate
  census formula must satisfy both congruence families — a free correctness test.

## 6. Owed to the machine (when experiments resume)

1. **Family stratum profile at the crystal pencil**, `n = 16, 32`: confirm the reflection excess
   (`Ξ_{deep} ≈ (n/4)·Ξ₀`) and that images collapse (settles §2(ii)'s transcription question).
2. The free-orbit congruence `|ℱ_j| ≡ C(h,m/2) mod n` at `n = 16, 32`, all odd `j`.
3. The Joukowski image size of one reflection family at `n = 32` vs the level-down census.

## Fences

§1 is proved. §2's *count* is proved (membership by part2 `thm:middle`; disjointness by §1); its
consequence is a **correction to C7/K2's stated form**, not an attack on the prize — the image
collapse is `[M]`-supported at `n ≤ 32` and `[route]` beyond. §3–§4 are the corrected
architecture; D8, D9, D12 remain the open mathematics. **The prize is not proved.**
