# THE PRIZE — ROUND 670 (2026-08-29): **THE COMPLEX** — the Boolean ring is an exact complex, the kill is a cokernel class pushed down it, and the certificate lives at the bottom of the tower: 576 of 656 kills are a 2-bit computation in `R₂`

**Script:** `experiments/r670_complex.py`. Executes the frame directive — *simpler, more
elementary, inside Boolean ring + ANF + 2-adic* — and settles the executioner question at h = 32.

## 1. THE FRAME `[P]`

`ε = w^{h/2} = 1+x^{h/2}` (the mod-2 shadow of `1+i`) has `ε² = 0` and `ker(ε·) = im(ε·)`:

> ### the Boolean ring **is an exact complex**, and the fold sits in `0 → R_{h/2} →^ε R_h →^π R_{h/2} → 0`.

The kill `F ∉ Ψ(V_S)` is a **cokernel class**; pushing it along `π` is sound in one line
(`F = Ψ(d) ⟹ πF = Σ π`-columns). The induced instance on the imaginary line is *linear* (`ε²`
kills the quadratic term — R660's Artin–Schreier operator as the subobject map), and the ANF is
the associated graded: digit 0 = the E₀-page, the kill = the first differential that refuses.

## 2. THE MEASUREMENT `[M — h=32, full census; validated]`

- **The single half-size test `π(F) ∉ Ψ'(πV_S)` kills all 656 members.** The three-view ladder
  and the 22-member upstairs rank-test residue collapse into one test one fold down.
- **Iterating: 576/656 kills persist four folds — to `R₂`.** The certificate for 88 % of the
  census is two bits (the parity pair at the bottom of the tower). 64 members stop at `R₈`,
  16 at `R₁₆`; every member ≥ 1 fold. The kill has a **depth spectrum {1: 16, 2: 64, 4: 576}**.
- **Validated** against brute-force enumeration of all sign words mod 4 on every mass-10 member
  (80/80 exact) — after re-catching R638's wrap bug (`F` must be computed with `x^h = −1`; owned).

## 3. WHAT THIS SETTLES AND OPENS

- **The frame decision (data point):** the 2-adic complex closes the entire h=32 kill with
  bottom-ring certificates — no second prime needed here. The mod-3 executioner demotes to a
  cross-check (its own ledger: R668's four-line branch-A theorem, R669's exhaustive h=16
  emptiness, the cap-26 sweep completed in-session: 640/656 measured killed at p=3 too).
- **The parametric target:** the classified families should have **fixed bottom conductors**
  (fold-depth profiles stable in h, by the model principle) — then the kill layer is a finite
  bottom-ring computation per family, uniform in h: the fully elementary 2-adic safety(3), modulo
  completeness. Next: compute the depth profiles of branch A/C and the anchor families at h = 64.
- Completeness unchanged — still the one open clause of Clause 3.

**Safety(3) is not proved; the prize is not proved.** New: the kill layer reorganized from a
priority ladder plus rank tests into **one pushdown along one exact sequence**, with the
certificate at the smallest dimension — the chain's Clause 3b in its simplest known form.
