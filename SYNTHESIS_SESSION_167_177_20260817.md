# SYNTHESIS — rounds 167–177 (2026-08-17): the elementary turn

**The arc in one sentence.** The campaign moved from analytic/lattice framings to an elementary
algebraic one — *the rung-`a` criterion is a linear condition on the coefficients of a divisor of
`X^n − 1`* — and in doing so proved five new theorems, priced and closed three routes with exact
constants, corrected four standing beliefs, and reduced the sharp half of the prize to a single
classification statement about linear systems of binary forms.

---

## 1. Theorems proved this arc

| | statement | round |
|---|---|---|
| **169-A** | a same-weight collision needs `#{\|d_i\|=1}` even and first occurs at `μ(d) = ‖d‖₁/2`; hence `max_λ N_m = 1` for `m < ½·min‖d‖₁`. **The threshold functional is ℓ¹, not ℓ²** | R169 |
| **171-A** | if `3t ≤ n−k`, a line is fully `t`-close or has **at most `t+1`** `t`-close points (sharper: `τ/(τ−t)`); constant optimal; from MDS alone | R171 |
| **173-A** | `max_λ N_m = 1` for all **`m ≤ 40`** outside density `2^{−9.3}` of admissible primes (`m ≤ 30` at `2^{−43.6}`) — union bound over ℓ¹-patterns × `p \| Res(D,Φ_256)`, with the negacyclic shift acting *freely* (a free factor 256) | R173 |
| **177-A** | the apolarity dictionary: `list` = # minimal monic elements of `F^⊥` of degree `≤ d` splitting in `μ_n`; **purity ⟺ every minimal support has size exactly `d`** | R177 |
| **177-B** | the degree-2 pullback structures are **exactly the `1+n` Möbius involutions** of `μ_n` (dihedral stabiliser, verified `n=8,16,32`) — R174's crystal list is complete | R177 |
| **177-C** | a family is **impure iff `g₁` splits with distinct roots in `μ_n`** — 151-A with an exact criterion | R177 |

Plus the **elementary construction of the crystal** (R172): imposing `(n−k)/2` linear conditions
`W_{2i+2} = y₀W_{2i+1}` makes every antipodal `T` valid, giving `C(127,63) ≈ 2^{125}` and hence
`δ*_list ≤ 126/256` — in half a page, with no Johnson bound and no bivariate polynomials — and the
**rung-2 collapse by parity** (`|T|` even ⟹ fully pairable ⟹ the conditions force `deg W ≤ k+1`
⟹ the attack falls into the code).

## 2. Routes priced and closed, with exact constants

- **The ℓ² (AM–GM) certificate** — `Res/p = 1` measured at four primes (the shortest relation
  *generates* `𝔭`, zero index slack), so *all* looseness is the flatness defect, whose value is
  the random-polynomial Mahler gap **`e^γ = 1.781` (0.83 bits/coordinate)** — and it is a
  *typical* value, hence unattainable as a worst-case bound. **Do not try to sharpen it.** (R170)
- **Counting/union bounds** — tight to **~12 %** against measurement, and dead at `M ≈ 43` where
  the pattern count overtakes the `2^{241.1}` available primes. Past there relations genuinely
  exist and the question becomes **alignment** (R168's clique). (R173, R173b)
- **Bounded-order arguments** — pairwise intersection and Bézout on `σ_t(RNC)` are the *pair*
  spark condition, 171-A is the *triple* one; each order buys a better constant over a shorter
  range, and all are capped at `δ ≤ (1−ρ)/2`. The prize is the `∞`-order version. (R171)

## 3. Beliefs corrected

1. **"Short vectors of `𝔭` are flat Littlewood polynomials pinned to the Clifford torus"** —
   refuted at `h=16`: they are *flatness-typical* (`max/min` 4.5–7.7 vs random median 4.8–5.9).
   Which is also *why* the `e^γ` gap survives. (R170)
2. **"The only internal symmetry of `μ_{2^v}` is `x ↦ −x`"** (`why_powers_of_two.md` §1) — true of
   the *group*, false as an inference about extremal families: the stabiliser in `PGL₂` is
   **dihedral of order `2n`**. (R174, R175, R177)
3. **R122's "35 = C(7,4) is small-`p` background"** — it is the **crystal**, exactly, and the
   construction predicts it on the nose. (R172)
4. **T-count ≠ list.** The T-count's global maximum is the single-spike syndrome at **5005**
   (143× the crystal) with list **1**. **Purity is the right functional**, and in it the crystal
   is isolated by a factor ~6. (R174, R176)

Also, a **rediscovery** honestly reassigned: the fold-pullback family is the corpus's
**condensate** (`converse_condensate_2power.md`), which had it first, with a converse theorem and
Lean files. (R175)

## 4. Structural discoveries

- **The fold is a power map *and* a Newton map.** `J(z²)` = the unit circle; the FRI domain is
  `f^{−k}(1)`, the equilibrium (Brolin–Lyubich) sample of the Julia set, equivalently the Fekete
  set. `N_{z²−1}(z) = (z+z^{−1})/2` is conjugate to the fold by the Cayley transform, which sends
  the roots `{1,−1}` to `{0,∞}` — so **the two Fatou basins *are* the campaign's boundary strata,
  and the two attack chiralities are Fatou-escape vs Julia-covering.** A power map has no chaotic
  set, which is *why* the fold recursion is exact and lossless. (R170)
- **FRI is Littlewood–Paley on `ℤ/2^k`**; RS on `μ_n` is the **cyclic** code of band-limited
  functions; the syndrome map is linear and sends a single error to a point of the **moment
  curve**, whose arc property *is* MDS *is* maximal spark. (R171)
- **The prize is a splitting-polynomial incidence problem:** *how many monic degree-`d` divisors
  of `X^n − 1` lie in a fixed codimension-`a` subspace?* (R172)
- **The crystal is not unique:** `1+n` of them, one per Möbius involution — the fold's pullback
  and `n` Joukowski/Chebyshev pullbacks — all of the same size, all pure. (R174, R177-B)

## 5. Is the hidden structure Sierpiński / Pascal?

A precise trichotomy, now that 177-B has classified the extremals:

- **The count is Pascal — universally.** All `1+n` crystals have size `C(n/2−1,(d−1)/2)`, the
  middle layer (measured: 35 = `C(7,3)` for every involution at `n=16`).
- **The subspace is a degree-2 Möbius pullback — universally, and that is the invariant** (177-B,
  proved). This, not Pascal, is what the extremals actually *are*.
- **The Sierpiński/dyadic geometry is the shadow of that invariant in one coordinate only.** For
  the *fold* crystal the span is `(X−y₀)·span{X^{2i}}` — even exponents, i.e. bottom bit zero;
  the fold acts on exponents by `e ↦ ⌊e/2⌋` (R149's bit-drop), the cells are initial segments of
  the bit-reversal order (R164), and Pascal mod 2 is the gasket. But the *inversion* crystals span
  `(X−y₀)·span{X^{m−i}(X²+c)^i}`, and `(X²+c)^i = Σ_j C(i,j)c^{i−j}X^{2j}` — **Pascal reappears,
  but as the change of basis, not as the subspace.**

> ### So: Pascal yes, twice over — as the count and as the transition matrix. Sierpiński only in **one of the `1+n` coordinates**. The hidden structure is the *degree-2 quotient*; the dyadic tree is what it looks like when that quotient happens to be the fold.

This sharpens R164 rather than refuting it: bit-reversal is the right order **for the fold**, and
there are `n` further orders — one per inversion — each with its own Joukowski traversal.

## 6. The frontier, in two statements

- **Rung 4** (`δ = 124/256`): bound `max_λ N_m` at the binding weights `m ≈ 60–92`. Known to be
  **alignment-limited, not count-limited** (R168: the naive tower is loose by 2910×), and
  counting is exhausted (R173b: the union bound is tight and dies at `M ≈ 43`).
- **Rung 3** (`δ = 125/256`, the answer): **174-A′** — *if a hyperplane `F^⊥_d` contains many
  pure monic degree-`d` divisors of `X^n−1`, their span has dimension `≤ (d+1)/2` and is a
  degree-2 Möbius pullback.* Measured to be **not a rank statement**: the crystals are
  **apolar-generic** (`s = (d+1)/2`, identical to a random syndrome, at `n = 16, 32, 64`), so the
  campaign's Prony-rank handle cannot see them. It is a *linear system with many totally split
  members* classification.

And R176 splits the sharp statement cleanly:
**stability = 151-A/177-C (impure ⟹ list ≤ 1) [PROVED] + 174-A′ (pure and large ⟹ pullback)
[OPEN]**, with a comfortable margin — the conjecture need only hold down to ~1/5 of the extremum,
not to `1+2^{−2.85}`.

## 7. Why any of it matters outside this repo (R176 §4)

FRI's soundness, hence deployed STARKs': capacity instead of Johnson lets the blowup drop from 8
to 2 — ~**4× less prover work and proof size** — and production systems set parameters on the
*conjectured* gap. Security bits are logarithms of these constants, so rung 4's polynomial slack
does not set parameters; rung 3 does. The instance is worst-case, structured and
**non-randomisable** (the fold forces `μ_{2^k}`), which is unusual in cryptography and is why the
standard machinery does not transfer. And `𝔭 ⊂ ℤ[ζ_256]` is the same object as Ring-LWE/NTRU:
R170's measured `Res/p = 1` (`𝔭` principal with a short generator) is exactly the
Cramer–Ducas–Peikert–Regev *weak* configuration, and the inverse-LO route's structural conclusion
lands on the **cyclotomic-unit lattice** that attack exploits.

---

## Ledger

**Moved:** the proved fiber-1 range, `m ≤ 3 → m ≤ 40` (almost all fields). **Not moved:** every
prize bound. `δ*_mca = 125/256` and `δ*_list = 126/256` remain answered only in the
"almost-all-fields" and upper-bound senses recorded in `THE_ANSWERS.md`. **The prize is not
proved.**

*Rounds R167–R177 in `notes/PRIZE_PROOF_ROUND*.md`; experiments in `experiments/prize_round16*`,
`prize_round17*`; geometric frame in `GEOMETRIC_PRIZE.md` §§10–11; prior arc in
`SYNTHESIS_SESSION_132_166_20260817.md`.*
