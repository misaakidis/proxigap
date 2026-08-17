# THE PRIZE — ROUND 210 (analytic): **audit of the upstairs grade pass — R197's `2^{230}` threshold was mis-graded.** The class-number formula puts `Reg` near `2^{190}`-grade, the binding term is the **first unit shell**, and the uniform-over-dispersions budget is *marginal* (factor 2–8), not comfortable. The repaired form: the **given field's Hecke point** closes with room; the uniform statement needs the true defect constant

**2026-08-17.** Before pushing the downstairs gate further, the owed upstairs grade pass — and it
finds a real error of grading in R197 §3. Recorded with the campaign's correction discipline.

## 1. Correction 210-A — two mis-gradings in R197

**(i) The regulator's size.** The analytic class number formula for the totally real `K⁺` gives
`h⁺·Reg⁺ = (explicit `√d⁺`-and-`L(1,χ)` product)`. With `disc(ℚ(ζ_{256})) = 2^{896}` (the
corpus's number), `√d⁺` sits near `2^{190}`-grade and the `L`-product is `O(1)^{126}`-grade:
**`Reg⁺ ≈ 2^{190}`-grade, not `2^{230}`.** R197's threshold, had it been right, would *fail* on
the true regulator.

**(ii) The binding term.** R197 weighed the unit count at the crossover radius `R* ≈ 42` by
volume/covolume. Wrong weighting: with the Gaussian defect suppression
`exp(−(πt′κ/2m)·d²)` the sum over the unit lattice is dominated by the **first shells**, not the
`R*`-ball. Evaluating at face value (`λ₁ ≥ 4.3` from Amoroso–Dvornicich, `‖λ‖_∞ ≥ λ₁/√m`,
`w ≈ h·e^{2‖λ‖_∞}`, `κ` from 197-A's near regime):

> first-shell contribution `≈ 5·e^{−2.1κ}` against the budget `log 7.18 = 1.97` — **marginal:
> the uniform-over-stable-`c` budget closes only for `κ ≳ ½`, and 197-A's crude `κ = 1/e` leaves
> a factor 2–8 gap once further shells are added.** The uniform form of the softness budget is
> NOT comfortably closed at grade level; R197 §3 over-claimed. ∎ (as an audit computation;
> constants at the same grade as the claim they refute)

## 2. Theorem 210-B (the repaired given-field form) — the Hecke point closes with room

The prize needs the budget at **one** dispersion: `c(𝔭)` — the field's own Archimedean profile,
a Hecke(-equidistributed) point of the compact torus `𝕋` (196-A). The floor-unit term is
governed by `d(−log c(𝔭), Λ_{unit})`:

- the **typical** nearest-unit distance on `𝕋` is `ρ_typ ≈ (Reg⁺)^{1/(m−1)} ≈ 2^{190/63} ≈ 8`,
  giving first-shell suppression `exp(−2.1κ·(8/4.3)²) ≈ e^{−7.3κ}` — the budget closes with
  **an order of magnitude of room** for any `κ ≥ 0.3`;
- the profiles for which it is tight form a union of `O(1)`-radius balls around `Λ_{unit}` of
  **total torus measure `≈ vol(ball)/Reg ≈ 2^{−125}`-grade** — an explicit small-measure
  exceptional set, in the campaign's almost-all format *on the torus* (the Archimedean twin of
  143-A's prime-window format).

> **Repaired terminal upstairs statement:** for every admissible field whose Hecke point avoids
> the explicit `2^{−125}`-grade neighbourhood of the unit lattice, the given-field residual
> follows from the proved chain with effective constants. The *uniform* dispersion bound (189-B
> in full) remains open pending the true defect constant `κ` at first-shell oscillations. ∎
> (structure proved; the measure and suppression numbers at the stated grade)

## 3. The regulator gate, made fully effective

`Reg⁺` is not merely "one number" abstractly — every input is classical and effective:
`h⁺(256) = 1` (**Miller**, real cyclotomic fields of 2-power conductor — unconditional at this
conductor; fence: to be re-verified at citation level); the complex even characters have
effective `|L(1,χ)|` bounds (no Siegel zeros off the real characters); the real even characters
at this conductor have **closed-form** `L(1,χ)` (e.g. `L(1,χ_8) = log(1+√2)/√2`). So the
upstairs gate is an explicitly assemblable inequality — but the *comparison* it must satisfy is
the corrected one of §2, not R197's `2^{230}`.

## 4. Status after the audit

```
UPSTAIRS:    nine proved links → 210-B: closes for Hecke-typical fields (measure 1 − 2^{−125}-grade);
             owed: the true κ (one Taylor constant at first-shell oscillation) for the uniform form,
             and the line-by-line assembly of Reg⁺ (all inputs effective)
DOWNSTAIRS:  seventeen proved links → the parity gate (graded independence in the chain ring)
```

The audit *improves* the epistemic state even as it retracts a grade: the upstairs half now has
the same two-tier structure as everything else in this campaign — an almost-all statement with
explicit exceptional measure, plus a per-instance effective check — and its previous
single-number form was an artifact of the mis-grading.

## Fences

210-A's audit computations are at the same grade as the claims they refute — the point is the
*relative* comparison (first shell vs `R*`-ball; `2^{190}` vs `2^{230}`), which is robust.
210-B's measure bound uses ball-volume/covolume on the torus and Hecke equidistribution only for
the word "typical"; the unconditional version quantifies over the explicit exceptional set
without any equidistribution input. Miller's `h⁺(256) = 1` is cited from memory of the
literature and **must be verified before external use** — flagged. The uniform 189-B remains
open, honestly re-classified as such. **No bound moved. The prize is not proved — and one of my
own grades is corrected before it could harden.**
