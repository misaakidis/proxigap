# PRIZE ROUND 511 — the corner column proved: maximal gap ⟹ coset, the horizon corner telescopes exactly for all `n` and all rungs, and the gap/depth duality

**2026-08-25. Analytical; the corner verified exhaustively at three sizes.** Executing the
rewriting where it can be executed *completely*: the **corner** of the parameter space (`m = a` —
the horizon pencil, where the gap is maximal). There the fold lemma is proved end to end,
parametrically, for every length and every 2-power rung — the first full column of the ladder
with **no conditions, no residues, no boundary**. And the mechanism it exposes is the
coefficient-side twin of the depth–weight law.

---

## 1. The corner theorem `[P — three lines; verified at `(n,a) = (16,4), (32,4), (16,8)`]`

At the corner `m = a` the conditions are `e_1(T) = ⋯ = e_{a−1}(T) = 0`, so the locator collapses:

> ### `V_T = X^a + (−1)^a e_a(T)` — and `T` is the set of `a`-th roots of a constant: **`T = t·μ_a`, a coset.** The family is exactly the `n/a` cosets; the certificate is `±e_a = ±t^a·(unit)`, and the value set is one `μ_{n/a}`-torsor.

*(Maximal gap ⟹ coset — the multiplicative/coefficient-side twin of the depth–weight law's
"maximal depth ⟹ coset". Verified exhaustively at three parameter sets: family = cosets on the
nose.)*

## 2. The corner column telescopes exactly `[P — for all `n`, all 2-power `a`]`

The corner maps to the corner under the fold (`(a, u=0) ↦ a/2` at `n/2` lands on `m₁ = a/2` —
again a corner). Comparing value sets:

> `\{t^a : t ∈ μ_n/μ_a\}` versus `\{s^{a/2} : s ∈ μ_{n/2}/μ_{a/2}\}` — **both are `μ_{n/a}`-torsors**, equal up to a unit.

> ### **The horizon corner of the ladder telescopes exactly, unconditionally, at every length and every 2-power rung** — the fold lemma's first complete parametric slice: `\mathrm{Bad}_{\text{corner}}(n, a) = (\text{unit})·\mathrm{Bad}_{\text{corner}}(n/2, a/2)`, all the way to the root.

In receipt terms this is the distribution relation in its purest form: the corner's receipt is a
single torsor coordinate, and one fold shifts it one level — nothing to rewrite, nothing emitted
but units. The corner is the calculus's fixed point.

## 3. The gap/depth duality `[P — the two theorems side by side]`

| side | rigidity statement | extremal |
|---|---|---|
| indicator (additive, mod 2) | depth–weight law: `d(S) ≤ h − h/2^{v_2(|S|)}` | cosets |
| coefficient (multiplicative, char 0) | gap rigidity: a gap of length `m−1` forces `V_T = X^m + c` | cosets |

> ### One domain, two charts, one extremal family: **the fold's own fibres are simultaneously the deepest indicators and the gappiest locators.** "A smooth domain can only collide with itself" now holds in both charts, and the corner theorem is the multiplicative chart's base case — with the general gap-alignment question (partial gaps) as its open interior, exactly as the depth recursion's interior refined the depth law.

## 4. The honest state of the `(4,4)` rewriting

- **Executed completely at the corner** (§1–§2): the first full column, all parameters.
- **Off the corner** (partial gaps, `m > a`): the witness map is provably nonlocal (R508), so the
  rewriting cannot be exhibited by a formula in the stratum's own data; it must be *discovered*
  before it is proved. The instrument: a witness-structure extraction at the measured instance
  (for each stratum value at `(4, n=32)`, list its base witnesses and their relation to
  `(π𝒫, U)`) — one run, queued, to reveal the map that the analysis then verifies. This is the
  same falsify-then-see method that produced every mechanism in this program.

## 5. Owed

1. The witness-structure extraction (the discovery run for the off-corner rewriting).
2. Push the corner column inward: `m = a + 2` (one free pair beyond the corner) — the first
   partial-gap case, small enough to eliminate symbolically in full.
3. The boundary layer as scoped.

## Fences

§§1–3 are proved (the corner theorem is three lines; the telescoping is a torsor comparison; the
duality is the two proved theorems placed side by side); the exhaustive checks confirm the
premise at three sizes. §4 is the honest position: off the corner, execution requires discovery
first. **The prize is not proved.**
