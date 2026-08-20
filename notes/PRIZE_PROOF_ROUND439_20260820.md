# PRIZE ROUND 439 — the G-calculus, the address-readout theorem, and the certificate kernel discharged

**2026-08-20. Analytical.** Continues R438's owed items on M4: (i) the `|B| = 2` classification
machinery — done as a closed-form calculus, with the first-digit readout theorem; (ii) the
certificate-generator kernel — discharged in one line; (iii) fold-until-deep — sketched, still
owed. Work in `A = 𝔽₂[ℤ/h]`, `h = 2^{k−1}`.

---

## 1. The G-calculus `[P]`

For step `d ≠ 0`, `v = v₂(d)`, `H_v = h/2^v` (= the order of `d` in `ℤ/h`), and the AP sum
`G_i(d) = Σ_{p=0}^{i} x^{pd}`: writing `i+1 = Q·H_v + R` (`0 ≤ R < H_v`),

> `G_i(d) ≡ (Q mod 2)·S_v + G_{R−1}(d)` — subgroup indicator plus prefix —

and since a proper prefix and the full subgroup can never cancel (term counts `R` vs `H_v − R`):

> ### `G_i(d) = 0 ⟺ 2H_v | i+1`.

With `h_i({b₁,b₂}) = x^{ib₂}·G_i(d)` (symmetric in `b₁ ↔ b₂` via `G_i(−d) = x^{−id}G_i(d)`),
this closes the `|B| = 2` membership question at **every** pencil:
`e_j(A) ≡ 0 (mod 2) ⟺ v₂(d) ≥ k − v₂(j+1)` — R438's crystal-pencil case was `v₂(j+1) = ℓ`.
**Membership at the deepest stratum is exactly a 2-adic depth condition on the complement's
step**, now in closed form.

## 2. The address-readout theorem (first digit) `[P]`

On membership, `j+2 ≡ 1 (mod 2H_v)` forces `G_{j+1}(d) ≡ G_0 = 1`, so at the fully pair-free
stratum:

> ### `cert ≡ h_{j+1}(B) ≡ x^{(j+1)b₂} (mod 2)` — a **single monomial**: the first certificate
> digit literally reads the complement's address, at resolution `b₂ mod h/2^{v₂(j+1)}`.

The Merkle path (B5) is now *literal*: the certificate's digit expansion is an address readout of
the configuration's complement. Consequences: (a) the mod-2 readout is **coarse** (at the crystal
pencil, `b₂ mod 2` only) — the injectivity burden of M4-deep falls on the **sign digits** (mod 4
and up), where the move expansion governs; (b) consistently, characteristic zero kills the
`t = m/2` stratum entirely at `n = 32` — the sign equation is obstructed beyond mod 2; the
deepest *populated* strata have `|B| ∈ {3,4}` with one doubled address, and the same calculus
applies with one extra explicit factor (`(1+x^{2c}z²)` joins the complement product).

## 3. The certificate kernel is the twisted family kernel `[P]` — R438(ii) discharged

The deletion identity `e_j(T̂) = e_j(T̂∖α) + α·e_{j−1}(T̂∖α)`, on the horizon
(`e_j(T̂) ≡ 0 mod 2`), gives `e_j(T̂∖α) ≡ α·e_{j−1}(T̂∖α)`; hence the certificate's Block-2
generators satisfy

> ### `Φ′_a = α_a·e_j(T̂∖α_a) ≡ α_a·Φ_a (mod 2)` — the family's generators, twisted by the
> diagonal `α`.

The functional law holds verbatim at index `j+1`:
`Σ_{a∈B}Φ′_a ≡ Σ_{i odd} e_i(B)·e_{j+1−i}(T̂∖B) + σ₁(B)·e_j(T̂)`, the correction absorbed by the
horizon. **The kernel law covers both indices with one machine** — no new machinery for the
certificate side; every kernel statement (B34–B42, the pair law, the universal element)
transfers by the twist.

## 4. Fold-until-deep `[sketch; owed]`

At stratum `t`, the certificate is `Σ_i d_{2i+1}(U⁰)·g`-window`(T¹)` — an affine function of the
level-1 data with coefficients from `U⁰`; a collision at level 0 splits as (same `U⁰` mod its
symmetries) × (level-1 collision of the derived width-`t` window) + the cross events priced by
B47's dichotomy. The composition of fibres down the tree (the whole-orbit-unit multiplicities of
R437) is bookkeeping over B45's bijection; not yet written. This — plus the sign-digit
(mod-4) discrimination at the deepest populated strata (`|B| ∈ {3,4}` casework with the §1
calculus) — is what remains of M4-deep.

## 5. M4 ledger after this round

```
done:   dichotomy (B47) [P+M sharp] · horizon reversal (B48) [P] ·
        complement inversion (B49) [P] · G-calculus + membership at every
        pencil (§1) [P] · first-digit address readout (§2) [P] ·
        certificate kernel = twisted family kernel (§3) [P]
owed:   sign-digit (mod ≥ 4) discrimination at |B| ∈ {2,3,4}  — explicit
        move-expansion computations with §1's closed forms;
        the fold-until-deep composition (§4);
        then M4-deep is a theorem, and the shallow strata ride the fold.
```

## Fences

§1–§3 are proved (short derivations; §1's dichotomy-of-cancellation is the antichain principle
in its simplest clothing). §4 is a sketch. The `t = m/2` emptiness at `n = 32` is measured, its
mod-2 consistency proved here; the char-0 obstruction mechanism (sign digits) is identified but
not yet written out. **The prize is not proved.**
