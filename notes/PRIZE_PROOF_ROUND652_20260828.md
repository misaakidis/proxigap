# THE PRIZE — ROUND 652 (2026-08-28): THE BOTTOM CUBIC — the universal Newton surface, the μ₄-moment collapse, the flat corner classified as plateaued functions, and the Gaussian-island rigidity reduced to a finite check

**Script:** `experiments/r652_bottomcubic.py` (all identities and classifications asserted).
The "bottom dimension" round: every model's collision condition is ONE cubic surface, and on
`μ₄` the entire state space is four integers.

---

## 1. THE UNIVERSAL BOTTOM OBJECT [P]

Every model's rung-3 condition is the Newton cubic `6e₃ = p₁³ − 3p₁p₂ + 2p₃` (B180's
identity, now recognized as the bottom of the whole archipelago): a model is rigid iff its
**reachable power-sum locus avoids one cubic hypersurface**. The models differ only in
reachability; the surface never changes.

## 2. THE μ₄-MOMENT COLLAPSE AND THE BRANCH VARIETY [P + 3000/3000]

On `μ₄`, cubing is conjugation: `p₁ = p+qi`, `p₂ = r`, `p₃ = p−qi` with
`p = n₁−n₋₁`, `q = n_i−n₋ᵢ`, `r = (n₁+n₋₁)−(n_i+n₋ᵢ)`. The zero variety `V`:

> ### `(a) p = q = 0` (any `r`); `(b) p = 0, q² = −3r−2`; `(c) q = 0, p² = 3r−2`; `(d) p² = q² = 1, r = 0`.

**The bottom dimension is four integers** `(p, q, r, n)` — and since `p_k` cycles with
period 4 on `μ₄`, EVERY record `j` is a function of these same four: the dense regime
compresses the whole odd-records program into one 4-dimensional moment space.

## 3. THE FLAT CORNER CLASSIFIED [P + verified]

Flat = `μ₂`-coefficients: `q ≡ 0`, `p₂ = n`, and the variety degenerates to
`p(χ) ∈ {0, ±√(3n−2)}` for every character: **the flat exact zeros are exactly the
plateaued (three-valued Walsh) sign patterns with amplitude `√(3n−2)`** — classified
objects of Boolean-function theory. Verified on the R650 counterexample: spectrum
`{0×10, ±4×6}` at `n = 6`, Parseval-tight. Existence needs `3n−2` a square
(`n = 6, 9, 17, …`) — why the minimal flat zeros sit at `n = 6 = 2j`.

## 4. THE GAUSSIAN-ISLAND RIGIDITY, REDUCED [P + exhaustive at m = 2]

A Gaussian-corner configuration is a pair `P, Q : (ℤ/2)^m → {0,±1}` (real and imaginary
slots); failure of rigidity ⟺ every character's `(p,q,r)(χ)` (three Walsh spectra) lies on
`V`. Theorems:

1. **Parity kill [P]:** `p(χ) ≡ n_P`, `q(χ) ≡ n_Q (mod 2)` for all `χ`. If `n_P` is odd,
   branches (a),(b) are impossible everywhere; all-(d) forces `n = 2 < 3`; all-(c) forces
   `Q ≡ 0` and then `2^m n = Σp² = 3Σr − 2·2^m ≤ 2^m` — contradiction. So `n_P` odd is
   impossible; by `i`-symmetry so is `n_Q` odd: **both even**.
2. **(d) is empty in the even case [P]** (`p² = 1` vs `p` even).
3. **The universal bound [P]:** on branch (c), `Σ_C r² ≥ (2^m n_P + 2|C|)²/(9|C|)` while
   `Σ_χ r² ≤ 2^m n` (Cauchy–Schwarz + Parseval on `R ∈ {0,±1}`): hence `n_P ≤ 3√n`,
   symmetrically `n_Q ≤ 3√n`, so **`n ≤ 36` for any all-on-variety pattern, at every `m`.**

With the mini-model exhaustive (m = 2: 0/6,432) and R651's order-32 verification, the
Gaussian island's rigidity **for all m** is reduced to a finite enumeration: patterns with
`n_P, n_Q` even, `n ≤ 36`, characters split between branches (a)/(b)/(c) with the tied
`r`-values. The bottom dimension delivered: two of the three ignorance points of the
archipelago (why the flat corner fails; why the Gaussian island stands) now have
mechanisms, and the third (the failing middles) has a concrete coordinate system to be
decompiled in.

## 5. Open, in order

1. Finish the finite check (`n ≤ 36`) — the Gaussian island as a THEOREM for all `m`.
2. The middles in bottom coordinates: their `ζ₈, ζ₁₆`-components' power sums do NOT
   collapse to 4 integers (period 8, 16) — quantify how much extra reachable freedom the
   middle fields give, and which branch of the (bigger) variety their measured zeros use.
3. The sparse island in the same frame: the prize corner's reachable locus vs the cubic —
   the campaign's digit machinery as an avoidance proof, restated.
4. The order-64 Gaussian census (now expected rigid; the reduction predicts it).
