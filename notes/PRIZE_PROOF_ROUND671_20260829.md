# THE PRIZE — ROUND 671 (2026-08-29): **THE UNIVERSAL BOTTOM** — every family's kill folds to one linear instance, `σ₃+1`, and the certificate is an odd ⟨3⟩-orbit-sum of the folded carry at the smallest object

**Script:** `experiments/r671_universal_bottom.py` (14/14 family-conductor cases asserted;
bottom-ring stability across conductors asserted; the certificate's validity proved in one line).
Single-place throughout: 2-adic + ultrametric + Boolean + ANF.

## 1. THE PHENOMENON `[M — 14/14; components P as marked]`

Fold any classified family's kill instance down the tower. Beyond a fixed, family-specific depth
(the bottom ring `R_g`, **stable across conductors**):

> ### `π^k(e₁) = 0` — the crowd folds out; `π^k(e₂) = 1` (a unit monomial for translates) — the folded carry is `ε(e₂) = 1`, the anchor law's mass unit; hence the folded instance is the **universal linear operator** `Ψ_∞ = σ₃ + 1 = c`, the ⟨3⟩-coboundary — family-independent.

> ### **The kill, at the bottom: some ⟨3⟩-orbit-sum of the folded `F` is odd.** Validity in one line `[P]`: orbit-sum functionals are σ₃-invariant, so they annihilate `im(σ₃+1)`.

The certificate is the origin/orbit view at the smallest object — counting the folded carry's
coefficients over one orbit of a tiny ring (`R₂` to `R₁₆` on everything measured).

## 2. THE MECHANISM (all in-frame)

**The fold forgets the crowd and remembers the defect.** A family's base components (odds, cosets,
shells) hit every deep ball-class an even number of times — Lucas — so `e₁` folds out; what
survives of the carry is exactly its augmentation, the unit that the mass law (`|S| ≡ 1,2 mod 4`)
guarantees. So every kill instance flows to the same attractor, and the depth spectrum
(R670's `{1: 16, 2: 64, 4: 576}`) measures only how long a family's defect structure resists.

**Owned finding:** the naive level-by-level transport (`π`(instance at 2h) = instance at h) is
**false** for every family tested — the bottom is an *attractor, not a conjugacy*. Off-center
families are translates (`odds + 2 = odds`) and recenter by covariance.

## 3. THE INDUCTION (to full `[P]` — the derivation owed)

Per family, three counting lemmas, all Lucas/Kummer, plus one finite base check:
1. `e₁`-vanishing beyond depth `k₀` (ball-class counts even);
2. `e₂`-unit (the folded carry is the augmentation);
3. **the orbit-parities of the folded `F`** — parities of triple-counts in ball-classes — the
   only genuinely new computation, and it is pure ANF counting;
then the base check at the smallest stable conductor, and depth-grows-by-one-per-doubling
(verified) carries it to every `h`.

## 4. CHAIN IMPACT

Clause 3b in its simplest known form, single-place: **classify (anchor ∪ cherries), fold the
obstruction to the bottom, count one orbit's parity.** The three-view ladder, the rank tests,
and the second prime are all gone from the spine (mod-3 remains a banked cross-check).
Open: the three counting lemmas per family (mechanical), and completeness (unchanged).

**Safety(3) is not proved; the prize is not proved.**
