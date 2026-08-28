# THE PRIZE — ROUND 645 (2026-08-28, symbolic): THE UNIVERSAL CERTIFICATE — every both-proper collision dies by `(ε(V), ε(W)) ≠ (0,0)`; the cube family's certificate up the ladder; the sign-twisted doubling and the sine-quotient reduction

**Script:** `experiments/r645_cubecert.py` (all identities asserted). Continues R644 to the
cube/cherry-web strata (R644 §7.1).

---

## 1. THE TWO-DIGIT LAW AND THE UNIVERSAL CERTIFICATE [P]

With `V, W` the intrinsic halves of the exact `ℤ/4` components
`C₀ = e₃(A) + z·e₁(A)e₂(B)`, `C₁ = e₂(A)e₁(B) + z·e₃(B)` (general sibling `B`):

> ### `digit₀(E/2) = ε(V) + ε(W)`, `digit₁(E/2) = ε(W)`; with `im Φ ⊆ (w²)`: **KILL ⟺ `(ε(V), ε(W)) ≠ (0,0)`.**

**Measured complete at h = 32:** the 384 both-proper members split `(1,0)×160`, `(0,1)×160`,
`(1,1)×64` — never `(0,0)`; rotation-mirror swaps the two components (as it must: `S ↦ S+1`
swaps (E)↔(O)). The web orbits are the `(1,1)` block — explaining R638's `v(E/2) = 1` cases
(`digit₁ = ε(W) = 1`). R644's tower theorem is the `(1,0)` law for the norm family; what
remains for full uniformity is the cube-side `ε(V) = 1` and the web-side `ε(W) = 1`.

## 2. THE CUBE LADDER [measured 16–128, structure proved]

For `A = cube(N−3)` at conductor `N`: the mod-2 eigen relation `e₃ ≡ z^c e₁` holds for the
whole twist lattice `c ≡ 3 (mod 4)` (the twist is defined modulo the deep annihilator of
`e₁`), and

> ### `ε(Δ_cube/2) = 1` at EVERY admissible twist, `N = 16, 32, 64, 128`.

`ε(W) = 0` for any pair sibling by R644 §2's line (`ε(1+z^δ) = 0`, any `δ`): so the
cube-pair members have certificate `(1,0)` — verified also on the constructed h = 64
members.

## 3. THE SIGN-TWISTED DOUBLING AND THE X-TRANSPORT [P, exact]

The cube's conductor step `cube(N−3) = cube(N/2−3) ⊔ (N/2 + cube(N/2−3))` has `z_e = z^{N/2}`
with `z_e² = −1`, collapsing the union laws to

> ### `e₁' = (1+z_e)e₁`, `e₂' = z_e·e₁²`, `e₃' = (1−z_e)(e₃ − e₁e₂)`

(exact over `ℤ`), and the auxiliary `X := e₃ − e₁e₂` transports cleanly through EVERY
bit-step: `X' = (1+z³)X − z(1+z)e₁³` (top bit: `X' = (1−z_e)(X + e₁³)`). The intermediate
half-cube does NOT satisfy (P1) at the ambient conductor — the induction cannot run through
intermediate eigen-relations; it runs through `X`.

## 4. THE SINE-QUOTIENT REDUCTION [P + verified]

Rewriting `Δ' = (1+z_e)(X + z^{c'}e₁) − 2z_e X`:

> ### `ε(Δ'/2) = ε(G) + ε(X mod 2)`, where `(1+z_e)·G ≡ X + z^{c'}e₁ (mod 2)`

(`G` well-defined at augmentation since `ker = im` for the square-zero `(1+z_e)` mod 2).
Measured: `ε(X) = 0`, `ε(G) = 1` at `N = 32, 64`. **The certificate is the augmentation of a
sine-quotient** — the same Fermat-quotient shape as R644's `Δ`-invariant and R625's kernel
window: every kill in this campaign is now visibly "divide the defect by a sine, read the
unit digit."

## 5. Open, in order

1. Close the cube induction: evaluate `ε(G)` through the `X`-transport chain (mechanical:
   `X` and `e₁` are explicit products; base `X₀` at `cube(5)`).
2. The web-side `ε(W) = 1` law (the `(1,1)` block; `B` a cherry-web, `e₃(B) ≠ 0` enters).
3. With 1–2: the universal certificate becomes a THEOREM on all known sporadic strata at
   every conductor, completing R644's program.
