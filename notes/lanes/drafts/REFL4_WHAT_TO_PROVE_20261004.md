# (Refl) at level 4 — what we are proving, the picture, the fundamental case, the induction, and the one open step

*Written 2026-10-04 for a reader who is lost. Plain language first, the exact statement after. Everything here is in the main draft `DRAFT_refl4_20261002.md` (§§4, 7, 12, 27, 38–39, 50, 59, 66, 68, 71) and in the Lucas note `DRAFT_refl4_lucas_20261004.md`; this page only puts it in order. Census numbers from `notes/o026_scripts/refl4_20261002/census32.py` (horizon `32`, every configuration). **The prize is not proved.***

---

> **Correction (2026-10-04, later)** `[X]`. The boxed statement of §2 below — (Steep), "all `w_0` zeros strictly inside the horizon circle" — **is false in general**: the Galois lane's exhaustive census at horizon `64` found `1024` configurations with horizon valuation `≠ w_0` (attached roots on the horizon circle, or a block of `96` roots at `ν = 1/96` beyond it), two of them re-checked in the Lucas note L9.1. **None of them is a certificate.** The statement to prove is the weaker (Core₂): *the certificate has no exact zero at the primitive `2n`-th roots of unity*, `e_n = 0`; zeros elsewhere on or beyond the horizon circle are allowed and only shift the valuation. Everything below that is a *lemma* (the picture, the zero accounting, the proved half of §3, the `n_1 = 5` case, the fold law, the shallow-regime step) stands; what is retracted is the target, and with it the collision law at a separated rung and "circle `n` carries no zero" in §5–§6. See the Lucas note L9 for the target in three equivalent forms (`e_n = 0`; the trace of `Q_2/Q_1` down one fold never equals `−2(n_1 − 1)`; no sporadic torsion coset of the universal certificate meets the admissible locus).

## 1. The object: one integer polynomial per configuration

A **configuration** is a set of `n_1` corners of a `2n`-gon (`n` a power of two, `n_1` odd, `n_1 ≥ 5`): positions `k_1, …, k_{n_1}` with every `k_i ≡ 1 \pmod 4` and no two in the same Klein orbit (`k_i ≢ ±k_l \pmod n`). These are the *unpaired reflection pairs* of a candidate error set; the full orbits have already been eliminated (§3–§5).

From the configuration one builds a single Laurent polynomial with integer coefficients, the **certificate** `G(t)` (§7, §52; it is `i` times an integer polynomial, `124` nonzero terms for `n_1 = 7` at `n = 32`). Its exponents are signed sums of the `k_i`; its coefficients are small integers. The configuration is a non-even close codeword, i.e. a counterexample to (Refl), exactly when

> **`G(ζ_{2n}) = 0`, `ζ_{2n} = e^{iπ/n}`.**

So the whole theorem is: *for every configuration, `G(ζ_{2n}) ≠ 0`.* Nothing else is left in the reflection class at `θ = 0`.

Since `ζ_{2n}` is a `2n`-th root of unity and the coefficients are integers, `G(ζ_{2n}) = 0` has an elementary meaning: **the signed count of exponents landing on each corner of the `2n`-gon equals the count on the antipodal corner.** (A vanishing sum of `2`-power roots of unity with integer coefficients is a sum of antipodal pairs.) That is what a certificate *is*: an exponent-count that is antipodally balanced.

## 2. The picture: zeros of `G` in a `2`-adic disc, on concentric circles

Treat `t` as a variable and look at the zeros of `G` near `t = 1` with `2`-adic eyes. All `2`-power roots of unity sit in one small disc around `1`, on concentric circles:

| circle ("rung") `m` | points on it | distance from `1` (`ν`, with `ν(2) = 1`) |
|---|---|---|
| `1` | `t = −1` | `1` |
| `2` | `t = ±i` | `1/2` |
| `4` | the four primitive `8`-th roots (the **deep holes**) | `1/4` |
| `⋯` | `⋯` | `⋯` |
| `n` (the **horizon**) | the primitive `2n`-th roots, `ζ_{2n}` among them | `1/n` |

Bigger circle, smaller `ν`: the horizon is the *outermost* circle in this picture, the centre `t = 1` is the **collapse**, where all points of any configuration coincide.

Write `G(1 + x) = Σ_j c_j x^j` (the **collapse expansion**; integers `c_j`). Two facts, both proved:
- `c_0 = c_1 = c_2 = 0` and `c_3 ≠ 0`: `G` vanishes to order exactly `3` at the collapse (the three vanishing moments, §50–52).
- Let `w_0 := \min\{j : c_j \text{ odd}\}`. Then **`G` has exactly `w_0` zeros in the open unit disc around `1`** (Newton polygon; `w_0` is computable by Lucas' theorem as a count of sub-masks, §19, §26).

> **The statement to prove — (Steep).** *All `w_0` zeros of `G` lie strictly inside the horizon circle: none on the circle `ν = 1/n` and none beyond it.* `[X]` **False in general** (see the correction above); the true target is `e_n = 0`, no *exact* zero at the horizon points.

This implies `G(ζ_{2n}) ≠ 0` (a zero at `ζ_{2n}` would sit on the horizon circle) and is equivalent to "`G(ζ_{2n})` has the generic valuation `w_0`" (§27). It has been checked on every configuration of the `32`-gon (`n_1 = 5, 7`) and on `290` samples at `64` and `128` (`1698` of `1698`).

## 3. Zeros come from collisions — the proved half

**Folding.** The map `t ↦ t^2` sends circle `2m` onto circle `m`. On circle `m` the polynomial sees only the configuration **folded to the `2m`-gon**: the positions `k_i \bmod 2m` (`G \bmod (t^{2m} − 1)`, §66.1). Two points of the folded configuration may land on antipodal corners `x` and `x + m` of the `2m`-gon: a **collision** (they complete each other to a full Klein orbit and drop out; §68.4 defines the *reduced* folded multiset, multiplicities `|a − b|`).

**Degeneration ⟹ zero** `[P]`. Merging an antipodal pair multiplies `G` by `−c^2 G_{n_1−2}(\text{rest})`, `c = y^2 − 2` (§7.5; Lucas note L3.1). At a primitive `2m`-th root of unity with `m ≥ 8` the factor `c` is a unit, so **one collision alone is not a zero for `n_1 ≥ 7`**: the zero appears when the collisions reduce the configuration to at most three points, where `G_{≤3} ≡ 0` identically. (At rung `4`, `c = 0` on the deep-hole fibre, so there any antipodal pair is a zero.) Checked at horizon `64` (Lucas note L7.5): one pair antipodal on the `64`-gon with five separated points gives `e_{32} = 0`; two pairs give `e_{32} = 1`; three give `e_{32} = 2`. So the **exact zeros** at circle `m ≥ 8` are the *degenerations* — reductions to `≤ 3` points — not the single collisions; for `n_1 = 5` the two notions coincide (one pair leaves three points), which is why the pair factors appear there. The orders `e_m` are read off the reduced multiset and the velocities (`e_m > 0 ⟺` the reduced multiset has `≤ 3` points or is a single point, `[T]` 90/90 rung-rows at horizon `64`).

**Admissibility = no collision at the horizon.** `k_i ≢ ±k_l \pmod n` says precisely that the configuration folded to the `2n`-gon has no collision. So the horizon circle carries no exact zero. What (Steep) adds is that it carries no **near zero** either: no zero of `G` on the horizon circle that is not a root of unity.

> **So the theorem is the converse: every zero of `G` in the disc is a degeneration — exact, or a near zero hanging on an exact one on a lower circle.**

## 4. The fundamental case `n_1 = 5`, where everything is visible `[P]`/`[T]`

For five unpaired pairs the certificate **factors** (§4, §7.5):
> `G_5 = ∏_{i<l}(σ_i + σ_l)\;·\;𝒮(σ_1, …, σ_5)\;·\;(\text{monomial})`, `σ_i = t^{k_i}`.

Each factor `σ_i + σ_l = t^{k_l}(t^{k_i − k_l} + 1)` vanishes exactly where the pair `(k_i, k_l)` becomes antipodal: at the primitive `2m`-th roots of unity with **`m = 2^{v_2(k_i − k_l)}`** — `m` zeros, on circle `m`, at roots of unity. The symmetric cofactor `𝒮` (`452` terms) has constant valuation `20` on every configuration at every `n ≥ 32` (§4, proved by Taylor expansion at the coincident configuration): it carries exactly **`20` zeros in the disc**, and the coincident model shows which — `𝒮(x, …, x) = (x^4 − 1)^3(x^8 − 62x^4 + 1)`: `3` at `t = 1`, `3` at `−1`, `6` at `±i` (the forced "bottom" zeros), and `8` on circle `4` — **attached to the deep holes** in the coincident model (distance `ν = 1` from a primitive `8`-th root; Lucas note L4), exactly *at* the deep holes for every admissible configuration of the `32`-gon (census below). So for `n_1 = 5`:

> **`w_0 = Σ_{i<l} 2^{v_2(k_i − k_l)} + 20`, and every zero sits on a circle `m ≤ n/2`** (a pair never collides at the horizon). (Steep) follows.

`[T]` (census, all `1792` configurations of the `32`-gon): the law `w_0 = Σ 2^{v_2(k_i−k_l)} + 20` holds on `1792/1792` (`w_0 ∈ \{84, 92, 100\}`); circle `4` carries exactly `4·\#\{\text{pairs antipodal on the } 8\text{-gon}\} + 8` zeros on `1792/1792`; and **every zero is exact** — `w_0 = Σ_m φ(2m)e_m` with no near zero on any configuration. In particular the `8` zeros that are *attached* in the coincident model become *exact* for admissible configurations: with `a, b` points on the two deep-hole positions of the `8`-gon, `e_4 = ab + 2` (`[1] → 8`, `[3] → 6`, and `[5] → 2` at horizon `64`, §68.5). The orders at the other circles are the pair counts: `e_m = \#\{i<l : 2^{v_2(k_i−k_l)} = m\}` for `m ≥ 8`, `e_2 = e_1 = e_{t=1} = 3`. This is §4's theorem read in the zero picture: **zeros = pair collisions + a fixed bottom of `20`.** It is the model for everything that follows.

## 5. The induction for `n_1 ≥ 7`

For seven or more pairs `G` does **not** factor (§7.5; Lucas note L3: no exact step-down other than the antipodal one), so the zeros cannot be located factor by factor. They are located **circle by circle**, from the centre outward, one fold per step.

**Hypothesis `H(m)`.** *Every zero of `G` on or inside circle `m` is either a bottom zero (the fixed `3 + 3 + 6` at `t = 1, −1, ±i`) or sits on the circle `m' ≤ m` of a degeneration of the configuration folded to the `2m'`-gon: exact zeros at the roots of unity, in number `m'·e_{m'}`, plus near zeros only where `e_{m'} > 0`.*

**Base.** Circles `1` and `2`: the bottom zeros, from the three vanishing moments `[P]`. Circle `4`: every configuration folds to the deep-hole fibre (`k_i ≡ 1 \pmod 4` puts every point at `±ζ_8`), so circle `4` is always a collision circle; its zeros are those of the coincident model (Lucas note L4: all at `ν = 1/4`, attached at distances `3/4 … 3/2` from the deep holes) deformed, `[T]`.

**Step `H(m) ⟹ H(2m)`.** The fold law `[P]` (§66.1, Kummer: `(1+x)^{2m} − 1 ≡ x^{2m} + 2x^m \pmod 4`) says the first two `2`-adic digits of `c_j` for `j < m` are those of the configuration **folded to the `2m`-gon**. So the zeros already placed up to circle `m` are inherited unchanged, and whatever is new lives on circle `2m` and is a property of the configuration modulo `4m`. Two things must hold on circle `2m`:
- *(a)* if the configuration degenerates on the `4m`-gon, the exact zeros are there with their order `e_{2m}` (**proved**, §3 above), and the near zeros, if any, are accounted for by that degeneration;
- *(b)* **if the configuration does not collide on the `4m`-gon, circle `2m` carries no zero at all.** (Lucas note L7 proves (b) in the shallow regime `w_0(C^{(2m)}) < 4m` from the induction hypothesis and the fold law, and reduces the deep regime to a bound on the derivatives of the certificate along its points.)

At the horizon the configuration never collides (§3), so `H(n)` is (Steep). (A clarification from the Lucas note L8.2: logically, (Steep) is the statement about circle `n` alone — every zero strictly inside contributes one unit to the horizon valuation whatever its nature — so the collision law at the lower rungs is the *strategy* for controlling the top circle through the digits, not a prerequisite; and the core is exactly the second and higher digits of the canonical polygon certificate.)

> **The one open step is (b): a non-colliding fold produces no near zero.** In the draft's words, the collision law (§68.5): "near roots occur only at exact-zero rungs" — measured on `96/96` rung-rows at horizon `64`, proved nowhere. At horizon `32` the question does not even arise: on all `2816` configurations (`n_1 = 5, 7`) **there is no near zero at all** (`w_0 = Σ φ(2m) e_m` exactly, `0` violations); the near zeros first appear at horizon `64` (§64, §68: `b ∈ \{0, 8, 16, 32, 40\}`), so **`64` is the horizon of the open step**, and the exhaustive census there is the one to run (in progress in the parallel lane, `census64.py`).

## 6. The open step in its finite form, and why it should be true

**Finite form** (§66.2, §68.6). Everything about circle `2m` is decided by two digits of the folded certificate `G^{(2m)} := G \bmod (t^{4m} − 1)`, an element of `(ℤ/4)[\text{the } 4m\text{-gon}]`. Write its collapse expansion `Σ_j c_j x^j`. Then (b) is:
> **for a configuration with no collision on the `4m`-gon, `c_j ≡ 0 \pmod 4` for every `j ≤ w_0 − 2m`** — *the second digit lags the first by less than one fold.*

No tower, no roots: one element of a finite group ring, two digits.

**Mechanism** (§66.3). `c_j = Σ_e g_e\binom ej`. By Lucas the first digit of `c_j` counts the exponents `e` whose bits contain those of `j`; by Kummer the second digit is produced by **carries**, and a carry needs two exponents agreeing in a column — two points of the configuration that coincide at that fold depth, i.e. a collision. At a non-colliding fold no column has two equal exponents, so no carry is manufactured there, so the second digit cannot move. The lemma to prove is that sentence made exact: *the carries of a non-colliding fold do not reach the digit that decides the circle.* The binary geometric series `1 + 2 + ⋯ + n/2 < n` (§66.4) shows the carries of all lower circles together cannot reach the horizon column *if* each circle fires at most one block of its own size — the block law is what is missing.

## 7. Status, in one line each

- Proved: the object and its meaning (§1); `w_0` zeros in the disc and the three bottom zeros (§2); collision ⟹ exact zero with the merge rule (§3); the fold law for two digits (§5); the whole theorem for `n_1 = 5` with the zero law `w_0 = Σ 2^{v_2(k_i−k_l)} + 20` (§4).
- Measured, not proved: the collision law (b) — `15` configurations at `64`, samples at `128`. At `32` it is empty: all `1024` configurations with `n_1 = 7` have `w_0 = 108` and the same orders (`3` at `t = 1`, `3` at `−1`, `3` at `±i`, `10` at the deep holes, `3` at circle `8`, `2` at circle `16`, `0` at the horizon), all exact; `3 + 3 + 6 + 40 + 24 + 32 = 108`.
- Not found: a proof of (b); equivalently a law for the near zeros of a colliding rung and the absence of any near zero at a non-colliding one.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**
