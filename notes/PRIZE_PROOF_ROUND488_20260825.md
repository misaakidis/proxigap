# PRIZE ROUND 488 — the rate is the readout depth: composed renormalization, the layered sign engine, and the capacity dichotomy across the menu

**2026-08-25. Analytical/symbolic, parametric in the rate.** The user's standing principle — *the
rate is how many cells the fold merges* — taken as the definition and pushed through the whole
machine. Intuitions first, mechanisms proved behind them. One genuinely new structural prediction
falls out (§4), with three-rate numeric confirmation and one honest mismatch flagged.

---

## 1. Rate = readout depth `[P]`

**Intuition.** A rate-`2^{−τ}` code doesn't need a new tree. The `2^τ`-point cell (a `μ_{2^τ}`-coset)
is a **depth-`τ` subtree** of the same binary tree, and the `2^τ`-ary fold is `τ` binary folds run
in succession. The only thing the rate changes is **where the coefficient window sits**: `τ` levels
above the leaves.

**Mechanism.** `∏_{ω∈μ_{2^τ}}(X − ωx) = X^{2^τ} − x^{2^τ}`: a full cell is invisible to the
`τ`-fold, exactly as a full pair is invisible to one fold. A cell's occupancy pattern is a
mini carry tree of depth `τ`; the deck group `μ_{2^τ}`'s subgroup chain is the binary filtration
restricted to the subtree. *Everything rate-dependent is positional.*

## 2. The composed renormalization, and the rate-cell principle derived `[P]`

**Intuition.** "Carry spent is rung gained" should compose: `τ` binary folds at once.

**Mechanism.** Composing `(a, u_b) ↦ (a+u_b)/2` over `τ` levels:

> ### `a′ = \dfrac{a + w}{2^τ}`, `w = Σ_{b<τ} 2^b u_b` — the **weighted carry mass**, with the residue law `w ≡ −a (mod 2^τ)`

(mass bookkeeping: `m = n(1−ρ) − a`, `n(1−ρ) = 2^{ν−τ}(2^τ−1) ≡ 0` for `ν ≥ 2τ`). Consequences:

- **minimal stratum:** `a ↦ ⌈a/2^τ⌉`; the copy chain runs in base `2^τ`, brackets are powers of
  `2^τ`, and each bracket edge is a `2^τ`-th root of the census;
- **the rate-cell principle is now a theorem:** every rung `a ≤ 2^τ = 1/ρ` has `⌈a/2^τ⌉ = 1` — it
  **contains the free problem one fold down**. The structural base of the rung ladder is `1/ρ`,
  which is why the answer point's deficit is measured in cells (`δ^* = 1 − ρ − a^*/n` with `a^*`
  counted from the base `1/ρ`).

## 3. The layered sign engine `[P — the same three lines, once per layer]`

**Intuition.** At rate `1/2` each lone cell hides one deep bit (the sign). At rate `2^{−τ}` each
partial cell should hide a **stack of `τ` freedoms**, one per deck level, each writing at its own
depth.

**Mechanism.** A within-cell swap `x ↦ ωx` with `ω` of order `2^s` perturbs the locator factor by
`(1−ω)x`, and `v(1−ω) = 2^{ν−s}`: the deck filtration **grades the freedom by depth** — the
finest deck moves (`s = τ`) are the shallowest (`depth n/2^τ` = the cell count `h_τ`), the sign
(`s = 1`) is the deepest (`h`). Products of two layer-`s` perturbations sit at `≥ 2·2^{ν−s}`,
deeper layers sit below the band entirely, coarser layers are already conditioned. Hence, revealing
layers shallow-to-deep:

> ### each layer is **affine-linear in its own digit band** `[2^{ν−s}, 2^{ν−s+1})` given the coarser layers — the τ-layer linearization theorem, by R487's three-line argument applied `τ` times.

Per layer, the rank engine runs verbatim (Hasse/Frobenius, one Lucas-type unit bit per layer, grain
in the kernel). **Capacity bookkeeping:** each partial cell writes `≈ τ` digits (one band per
layer), matching its `≈ τ`-bit pattern entropy — *the certificate code is capacity-tight at every
rate*, which is the mechanism behind the rate-dependent constant deficit `a^*/n = 1/N_c(ρ)`.

## 4. The capacity dichotomy `[P-shape + M-fits; one flag]`

**Intuition.** The census is `min(what the family has, what the digits can hold)`. Family entropy
`≈ \log_2\binom nm = nH(m/n)`; digit capacity `≈ m` (one digit per error position — the R473
calibration). These cross where `H(x) = x`:

> ### `x^* ≈ 0.7729`. For `m/n < x^*` the census is **capacity-governed** (image ≈ `2^m`, the family's excess entropy is forced into fibres); for `m/n > x^*` it is **family-governed** (the map is near-injective, census ≈ family).

**The menu splits exactly 2 + 2.** `m/n = 0.492, 0.744` (rates `1/2, 1/4`) sit below `x^*`;
`m/n = 0.871, 0.935` (rates `1/8, 1/16`) sit above.

**Numeric confirmations (deployed-table exponents `c(ρ) = A/N_c`):**

| rate | `m/n` | regime | predicted `c` | table `c = 127/N_c` |
|---|---|---|---|---|
| 1/4 | 0.744 | capacity | `≈ m/n = 0.744` | `127/172 = 0.738` ✓ |
| 1/8 | 0.871 | family | `≈ H = 0.544` | `127/242 = 0.525` ✓ |
| 1/16 | 0.935 | family | `≈ H = 0.337` | `127/382 = 0.332` ✓ |
| 1/2 | 0.492 | capacity | `≈ 0.49` | `127/160 = 0.794` ✗ — **flag** |

The `ρ = 1/2` row of the old table used the **ternary** (antipodal-MCA, `E = Q/2`) normalization,
not the binary census; it needs re-derivation before comparison — flagged, not forced. Further
confirmation at `ρ = 1/2` from the *fibre* side: predicted fibre exponent = entropy excess
`H(m/n) − m/n − \text{cut} ≈ 1.00 − 0.49 − 0.29 = 0.21`; measured `54/256 = 0.21` ✓ (R453-era
fibre `2^{54}` at `n = 256`).

**Consequences.**

1. **The low-rate half of the menu is the easy half.** At `ρ ∈ \{1/8, 1/16\}` the census ≈ the
   family: near-injective, no fibre/abundance subtlety at all — **the prize at those rates reduces
   to `Q` (anticoncentration) alone**, which is the half of the machinery that is furthest along
   (R487). Prediction: fibres `≈ 1` (poly at most) at those rates — testable.
2. At `ρ ∈ \{1/2, 1/4\}` the capacity cap itself is the open object (it *is* the census), and the
   abundance/collision structure lives only there — the program's hard experiences were all at
   `ρ = 1/2`, the deepest capacity-governed point. **The difficulty was rate-specific, not
   universal.**
3. A clean falsifiable prediction: fibre exponent at `ρ = 1/4` is `≤ H(0.744) − 0.744 ≈ 0.078`
   per `n` (before cuts) — an order of magnitude below `ρ = 1/2`'s `0.21`.

## 5. Owed

1. Verify the layered engine's per-layer Lucas bits at `τ = 2` (one exact run at `n = 32`,
   `ρ = 1/4`), and the fibre predictions of §4 (rates `1/4, 1/8`).
2. Re-derive the `ρ = 1/2` table entry in the binary normalization (resolve the ternary flag).
3. The `β = 0` door and the coincidence count (unchanged from R487).
4. Fold §1–§3 into the parametric statements of `THE_DIGITAL_PROOF.md` (they generalize §§1–7
   there from `τ = 1` to all `τ` with no new mechanisms).

## Fences

§1–§3 are proved (`§3` by the same three-line argument as R487 §1, applied per layer; no new
verification run yet — the `τ = 1` case is the verified one). §4 is a **structure-with-fits**: the
capacity side of the dichotomy is the R473 calibration (`[M]`), not a theorem; three of four menu
rates fit within 0.02, the fourth is flagged as a normalization mismatch, not confirmed. **The
prize is not proved.**
