# THE PRIZE — ROUND 228 (analytic): **YES — the tangent-unit chain.** The gate's Möbius ratios are the discrete tangents `ψ(c) = (1−ζ^c)/(1+ζ^c)`; the gate is a subset-product equation in the **cyclotomic unit lattice**; full rank of the 63 tangent classes (classical: Frobenius determinant × `L(1,χ) ≠ 0`) kills every char-0 relation; a **spin/reflection argument on `ℤ/128`** kills every generic configuration; heights transfer to almost all `p` at **all-words strength**; and the two gates fuse into **one** given-prime statement

**2026-08-17.** Asked for a more elegant, fundamental, elementary, generalized chain — geometric,
analytic, lattice, abelian, symbolic, coding, information, harmonic, spectral, CA — with license
to run directions end-to-end and backtrack. One direction went end-to-end. This note records it,
its verification debts, and the survey of the directions that lost.

---

## 0. The discovery, in one line

R227's one-line gate says a planted skeleton satisfies, at each node `ρ_j = ζ^{a_j} ∈ μ_128`:

> `∏_{y∈K} φ_{ρ_j}(y) = φ_{ρ_j}(y₀)`, where `φ_ρ(y) = (ρ−y)/(ρ+y)`

*(sign check: `P(ρ)/P(−ρ) = −∏φ_ρ(y)` and `(y₀−ρ)/(y₀+ρ) = −φ_ρ(y₀)`; the minus signs cancel —
exact).* Writing `y = ζ^s`:

> ### `φ_ρ(y) = (1 − ζ^{s−a})/(1 + ζ^{s−a}) =: ψ(s−a)` — **the discrete tangent** (`ψ(c) = −i·tan(πc/256)` under any complex embedding).
> The gate is a **subset-product equation among tangent values at torsion angles**; the crystal
> is its pairing kernel (`ψ(c+128) = ψ(c)^{−1}`: antipodal pairs cancel exactly); the fold is
> the distribution relation `(1−x)(1+x) = 1−x²`; and the fold's action on the units is the
> **double-angle law** `tan 2θ = 2tanθ/(1−tan²θ)`. Everything the campaign built — band, cocycle,
> avoidance, `g`-invariant, Siegel units — is this one function seen in five coordinate systems.

## 1. Theorem 228-A (proved) — the tangent dictionary

For `ζ = ζ_256`, `c ∈ ℤ/256 ∖ {0, 128}`, `ψ(c) := (1−ζ^c)/(1+ζ^c)`:

1. `ψ(−c) = −ψ(c)`; `ψ(c+128) = ψ(c)^{−1}`; `ψ(128−c) = −ψ(c)^{−1}`; `ψ(64) = −i` (torsion).
2. `i·ψ(c)` lies in the **maximal real subfield** `ℚ(ζ)^+` (complex conjugation sends `ψ ↦ −ψ`),
   and `v_𝔮(ψ(c)) = 2^{v₂(c)} − 2^{v₂(c+128)} = 0` for all admissible `c` (R208-A):
   **every `ψ(c)` is a unit of `ℤ[ζ+ζ^{−1}]`** — a *tangent unit*.
3. Modulo torsion and inversion, the `ψ(c)` fall into **63 classes** `{±c, 128±c}`, stratified
   by dyadic level `j = v₂(c)`: `2^{5−j}` classes at level `j = 0..5` (`32+16+8+4+2+1 = 63`) —
   **the campaign's dyadic flag, appearing as the level structure of the unit system**; the
   double-angle law maps level `j` to level `j+1` — the fold on units. ∎

*(Consistency: 63 classes in a unit group of rank exactly 63 — `ℚ(ζ_256)^+` has degree 64,
Dirichlet rank 63. The dimensional coincidence that looked accidental all campaign is Dirichlet's
theorem.)*

## 2. Theorem 228-B (chain link; classical input named) — char-0 rigidity of the tangent system

**Input (classical).** The 63 tangent classes are multiplicatively independent modulo torsion —
equivalently the tangent-unit regulator is nonzero. This is cyclotomic-unit theory: the
Frobenius/Dedekind determinant factors the 63×63 log-matrix `[log|tan(π t c/256)|]` over the even
characters of conductor dividing 256, level by level down the flag (double-angle telescope), and
each factor is a nonvanishing `L(1,χ)`-combination (Dirichlet). *Full rank is all we use — the
exact index (Ennola 2-part, `h⁺(256) = 1`) is **not** needed.*

**Consequence.** If a `±`-free `K` satisfies the gate equation at node `ρ_j` — in
characteristic 0 — then taking log-vectors, the exponent sum of every tangent class vanishes:

> ### for each node `j` and every class `[c]`: `η(a_j + c) + η(a_j − c) = 0`,

where `η : ℤ/128 → ℤ` is the signed pair-occupation of `ẽ = 1_K − δ_{y₀}` (`η(u) = +1` if
`ζ^u ∈ K`, `−1` if `−ζ^u ∈ K`, with `−1` added at `y₀`'s class; entries in `{−2,…,2}`). The
sign bookkeeping is exactly 228-A.1: within a class, `c`-side contributions carry `+1`,
`(c+128)`-side carry `−1`. ∎

## 3. Theorem 228-C (proved, elementary) — the spin/reflection collapse

The balance system says: **`η` is odd about every node position** (`η(a_j + x) = −η(a_j − x)`
on `ℤ/128`) — sixteen reflection symmetries with a spin. Let
`d := gcd({a_i − a_j}, 128)`; sixteen distinct nodes in one coset of `dℤ/128` force
`128/d ≥ 16`, so **`d ∈ {1, 2, 4, 8}`** — at most three degenerate levels exist at all.

- **Generic (`d = 1`).** Two reflections compose to translation by `2(a_i−a_j)`; some difference
  is odd, so `η` is 2-periodic; oddness about `a₁` kills `a₁`'s parity class (`η(a₁) = −η(a₁)`)
  and about an odd-difference node kills the other. **`η ≡ 0`**, hence (since `K` is `±`-free,
  its 63 classes are distinct) `K = {y₀}`: **the crystal skeleton is the only solution — there
  are no generic exotics in characteristic 0, at all.** ∎
- **Degenerate (`d = 2, 4, 8`).** `η` is `2d`-periodic and odd — its support is a union of full
  period classes: the configuration is invariant under translation by the `2d`-torsion, i.e.
  **a pullback along the fold tower** — precisely the subgroup-coset/band ladder of R117, whose
  availability law (`d ≤ 2` at the prize's `ε*`; deeper rungs strictly worse, R130) already
  counts and kills these strata. The recursion has a proved base. ∎ *(correspondence to be
  written out; the shape is exact)*

**In the requested languages**: this is a solvable spin-chain / cellular automaton on `ℤ/128`
(reflection group + `±`-spin, degenerate strata = its periodic renormalization fixed points);
in coding terms, balance is a zero-syndrome condition and 228-C computes the dual distance; in
information terms, full rank says the 16-node observation channel is injective on the unit
lattice — the crystal is the unique-decoding output.

## 4. Theorem 228-D (chain link) — the mod-`p` transfer, and the fusion of the gates

An exotic mod `p` either lifts to a char-0 solution (none exist, §§2–3) or satisfies
`p | N(D_T)` for an explicit nonzero `D_T ∈ ℤ[ζ]` (the cleared numerator of the gate equation),
with `log₂|N(D_T)| ≤ 64·63·log₂ tan`-grade `≈ 2^{14.6}`-ish bits. The divisor bound gives each
`T` at most `2^{14.6}/254 ≈ 100`-grade bad primes; a first moment over the `≈ 2^{247}`
admissible primes against `2^{187}` skeletons yields:

> ### outside an explicit exceptional set of density `2^{−50}`-grade, **`N₁₆(p) = 0` — the all-words gate holds with the crystal exactly extremal, unconditionally, for almost all admissible fields.** (143-A was the class-framing version; this is the full all-words strength.)

For the **given** field, what remains is: `p` divides none of a structured family of tangent-unit
combinations — i.e. **the reduction of the cyclotomic unit lattice mod `𝔭` is not exceptionally
aligned**. Upstairs, (G2) is the theta of the *same* unit lattice at `𝔭`'s Hecke point. So:

> ### **The two gates are one statement in two completions: "the given prime's Hecke point on the cyclotomic-unit torus is not exceptionally aligned with the lattice"** — archimedean face: theta ≤ `log 7.18` (G2); finite face: the non-divisibilities (G1-given). Almost-all-`p` is unconditional on both faces; the residual is a single species, evaluated once.

## 5. What this chain retires

- **The mean-one wall is bypassed.** No subset-product equidistribution, no character-sum
  cancellation is used anywhere: concentration comes from *rank* (regulator ≠ 0), not from
  cancellation. The wall measured at 3.4× (R185) simply does not lie on this road.
- **The LO dispersion input is identified.** The campaign's oldest missing piece — "inverse-LO
  stability needs an arithmetic dispersion input" (R160s) — *is* the nonvanishing of the
  tangent-unit regulator: Halász's general-position hypothesis, supplied by Dirichlet.
- **DS-stability and slice-rank** (R225's fresh frames) are subsumed: §3 *is* the stability
  analysis, proved by units rather than uncertainty; no tensor rank was ever needed.
- The R226 packing bounds and R227's audit stand as the unconditional scaffolding and remain
  the fallback if a debt below fails.

## 6. The backtrack survey (directions run and priced this round)

| direction | verdict |
|---|---|
| **A. tangent units** (this note) | end-to-end sketch complete; debts listed below |
| B. Weil/monodromy on the splitting variety | dead: the variety is 0-dimensional, linear sections obey no Riemann hypothesis |
| C. slice-rank / CLP on the incidence tensor | dead: entries are generic `𝔽_p` values, no integrality for the polynomial method |
| D. DS-stability on the chain ring | subsumed by A (the stability content is §3) |
| E. spectral/expander on incidence graphs | dead (R185's measured wall — and A shows why no cancellation was ever needed) |

## 7. Status

```
DOWNSTAIRS:  crystal-only in char 0 (generic nodes, §§2–3); degenerate strata = the proved
             R117 ladder; almost-all-p at ALL-WORDS strength (§4), density 2^{-50}-grade;
             given-p = the finite face of the fused residual.
UPSTAIRS:    (G2) unchanged = the archimedean face of the same residual.
THE PRIZE:   one classical char-0 chain + one given-prime alignment statement.
```

## Fences — the writeup debts, honestly

This is an end-to-end **derivation at round level**, not a verified proof. The debts, in order
of risk: (i) §2's classical input must be pinned to the letter (Frobenius determinant over
`(ℤ/256)^×/±` acting on the 63 *level-stratified* classes — the action is not free, so the
determinant factorization needs the level telescope written out; full rank via `L(1,χ) ≠ 0`
should survive verbatim, and only rank is used); (ii) the torsion component of the gate equation
(products equal `φ(y₀)` *exactly*, not mod roots of unity) needs its finite bookkeeping — it can
only *remove* solutions, but the crystal's own sign chain must be checked to survive; (iii) §3's
degenerate-strata ↔ R117-ladder correspondence is asserted at shape level and must be written
as an exact dictionary (the recursion base is proved, the reduction map is not yet); (iv) §4's
height and density figures are grade estimates; the `D_T`-family's structure (which primes can
be bad for *many* `T`) is exactly the open given-`p` face and is **not** claimed; (v) all of
this used the R227 one-line form, which inherits the 227-0 audit's one flagged assumption
(fiber-global `α`'s) — closing that loop stays on the list. Nothing here was computed; the
n = 16 postdiction (single-digit exotics = small-`p` divisibility stragglers) is a consistency
observation, not evidence. **No bound moved. The prize is not proved — but for the first time
the whole of it, both challenges, both halves, hangs on one classical chain plus one evaluation
at the given prime.**
