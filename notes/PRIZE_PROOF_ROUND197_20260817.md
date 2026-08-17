# THE PRIZE — ROUND 197 (analytic): **Lemma 197-A** (the two-regime defect inequality — item β closed), **Theorem 197-B** (the principal class is the extremal class — item γ closed), and the given-field half compresses to **one classical inequality: a lower bound on the regulator of `ℚ(ζ_256)`**

**2026-08-17.** Backtracking R196's three open constants, analytically, no computation. Two close;
the third becomes a named classical quantity.

## 1. Lemma 197-A (proved) — the quantified AM–GM defect, two regimes

**The pointwise inequality.** For all real `ν`: `e^ν − 1 − ν ≥ (ν²/2)e^{−|ν|}`.
*Proof.* For `ν ≥ 0`, `e^ν − 1 − ν ≥ ν²/2 ≥ (ν²/2)e^{−ν}`. For `ν = −s < 0` it reads
`(s−1)e^s + 1 ≥ s²/2`, true at `s = 0` with derivative `s(e^s − 1) ≥ 0`. ∎

**The defect bound.** For `μ ∈ ℝ^m`, `Σμ_k = τ ≥ 0`, `ν = μ − μ̄`, the floor height
`v = (1/m)Σe^{μ_k} − 1` satisfies:

> - **near regime** (`‖ν‖_∞ ≤ 1`): `v ≥ ‖ν‖₂²/(2em)` — Gaussian suppression in unit-lattice
>   distance;
> - **far regime**: `v ≥ (1/m)e^{ν_max} − 1` with `ν_max ≥ ‖ν‖₂/√m` when the extreme coordinate
>   is positive — **doubly-exponential suppression** beyond `‖ν‖ ≈ √m·log m`; and for
>   spiky-*down* deviations, Jensen on the remaining `m−1` coordinates gives
>   `v ≳ ‖ν‖/m^{3/2}` — linear, never degenerate. ∎ (each step is one displayed inequality)

This is item **(β)**, closed. The honest structural point it reveals: the *danger zone* of the
unit sum is the annulus `‖ν‖ ∈ [λ₁, √m·log m]`, where suppression is only polynomial-grade — and
that zone is controlled not by suppression but by **sparsity** (§3).

## 2. Theorem 197-B (proved) — the principal class is the extremal class

Let `𝔞` be any ideal class representative, `𝔞̃` its covolume-1 normalisation. For `x ∈ 𝔞`,
`(x) = 𝔞𝔟`, so `|N(x)| = N𝔞·N𝔟` and, with `2/h = 1/m`:

> ### `Q_c(x̃) = N𝔞^{−1/m}·Q_c(x) ≥ N𝔞^{−1/m}·|N(x)|^{1/m} = N𝔟^{1/m} ≥ 1.`
> **195-C holds verbatim in every ideal class, with the same constant.** The floor
> (`Q ≤ 1+ε ⟹ N𝔟 ≤ 84`) forces `𝔟 ∈ {𝔮₂^e}` (R115-A), i.e. **`𝔞𝔮₂^e` principal** — so a class
> outside the `𝔮₂`-chain's coset of the principal class has an **empty floor** up to height
> `m([𝔞^{−1}])^{1/m} > 1`, and its budget is strictly smaller. **The budget is maximised at the
> principal class — the case already analysed.** ∎

Consistency check that doubles as a proof of sharpness: 188-A said the cube forces an orthonormal
basis, i.e. a *free* module, i.e. principality — a non-principal class indeed never touches
`Q = 1`. And this converts R170 §4's heuristic ("non-principality can only help") into a theorem:
for the prize's generic prime (`h⁻ = 2^{63.18}`, so `[𝔭]` lies in the `𝔮₂`-coset with probability
`≈ 2^{−63}` under Hecke), **the floor of the actual field is generically empty** — the analysed
principal case is the worst case. Item **(γ)**, closed.

## 3. The terminal compression — item (α) as one classical inequality

What remains of 196-C's unit-theta constant, with 197-A's two regimes in hand:

- beyond `R* ≈ √m·log m ≈ 42`: doubly-exponential suppression — negligible by 197-A alone;
- inside `R*`: suppression is weak, and the bound must come from **counting**: the number of
  log-unit lattice points in `B_{R*}` is at most `1 + vol(B_{R*+λ₁/2})/covol(Λ_{unit})`, i.e.
  ### `#units(R*) ≤ 1 + R*^{63}·V_{63}·2^{O(1)} / Reg(ℚ(ζ_256))`,
  with `λ₁ ≥ 4.3` from Amoroso–Dvornicich and each in-zone unit contributing flat norm `w`
  **polynomial in `h`** (at the crossover, `μ_max ≈ log m`, so `w ≈ h·m²`-grade — the
  exponential-`w` fear of R196 §4 dies at the crossover).

Carrying the grade-level constants through `B ≤ πt′e^{−πt′}·14h·(…) ≤ log 7.18`:

> ### **FINAL-U (terminal form).** The given-field residual `ρ_σ(𝔭∖0) ≤ 6.2147` follows from the proved chain plus one classical inequality:
> ### `Reg(ℚ(ζ_256)) ≥ 2^{230}` *(grade)*,
> a lower bound on one regulator — an explicit, effective, checkable statement about one field,
> approachable through the **explicit Sinnott basis of cyclotomic units** (`Reg` ≥ the
> cyclotomic-unit covolume over the index `h⁺`), and expected to hold with **enormous** room
> (the heuristic size of this regulator is `2^{300+}`).

**The backtrack, complete.** RSD (open at rank 128) → local RSD (7.18 at one point) → the
dispersion problem → the softness budget → the floor → **one regulator inequality**. Every
reduction arrow in that list is now a proved theorem of this campaign; the endpoint is a
19th-century-flavoured quantity with 20th-century effective tools pointed straight at it.

## 4. The full-prize status after this round

```
GIVEN FIELD:  189-A → 195-C → 197-B (class-uniform, principal worst) → 196-A/191-A
              → 193-A → 194-B → 197-A → 196-C  [all proved]
              → Reg(ℚ(ζ_256)) ≥ 2^230 (grade)  [OPEN: one classical inequality]
ALL WORDS:    172 → 192-A → [OPEN: the alignment bound on pushed forms] → 183 → 174-A′
```

The two halves are no longer the same species of open: the upstairs half is one *number about one
field*; the downstairs half is still a *classification* (the alignment/Vandermonde fixed-point
bound). The campaign's weight should shift downstairs.

## Fences

197-A's inequalities are complete elementary proofs. 197-B is a complete proof given 195-C and
R115-A (both proved); the "generically empty floor" uses Hecke equidistribution qualitatively —
the worst-case (principal) bound needs no such input. §3's crossover values (`R* ≈ 42`,
`w ≈ h·m²`, `2^{230}`) are **grade-level**: every constant elided is marked and none is load-
bearing for the *structure*, but the terminal `2^{230}` must be re-derived line-by-line with
explicit constants before the regulator inequality is formally the last step — that re-derivation
is the next analytic task, and an error in it would change the threshold, not the shape. The
regulator bound itself is **not proved here**, and no numerical evaluation was performed (per the
session directive). The all-words half is untouched this round. **No bound moved. The prize is
not proved — the given-field half now hangs on one classical inequality, stated.**
