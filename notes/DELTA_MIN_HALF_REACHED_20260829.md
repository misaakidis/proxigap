# `δ_min/2` reached: curve correlated agreement at the full unique-decoding radius

**2026-08-29, third round of the day.** `CURVE_UNIQUE_DECODING_20260829.md` closed the curve
band at `δ < δ_min/(ℓ+2)` with the sharp constant `ℓ(⌊δn⌋+1)`.
`TOWARD_DELTA_MIN_HALF_20260829.md` attacked the radius, proved two of the three prerequisites,
and reported the third as a genuine obstruction. **The obstruction is now removed and the radius
is `δ < δ_min/2`, proved.**

Status vocabulary as in `SAFETY.md`: **[T]** theorem, machine-checked · **[D]** derived, symbolic
only · **[C]** open.

> **HEADLINE `[T]`.** For the degree-`ℓ` curve family `u(γ) = Σ_j γ^j u_j` over `RS[𝔽, L, k]`
> with `n = |L|`: if `k + 2⌊δn⌋ ≤ n` — that is, `δ < δ_min/2`, the unique-decoding radius with
> nothing subtracted — then correlated agreement holds with **no proximity loss** and soundness
> error `((k+2)·ℓ(e+1) + ℓ)/|𝔽|`, `e = ⌊δn⌋`. **The folding factor no longer shrinks the
> admissible test radius, only the constant** — and the constant is within a factor `≈ k` of the
> measured truth `ℓ(e+1)`.

---

## 1. WHAT WAS BLOCKING IT, AND THE TWO FIXES

`TOWARD_DELTA_MIN_HALF_20260829.md` §3 recorded the obstruction correctly: `bw_eq_bwLocator_mul`
says the Berlekamp–Welch kernel for a word with `t` errors and budget `e` has dimension
`e − t + 1`, so `adjugate_ne_zero_of_ker_le_one` fires only when `t = e`, and `t` varies with the
challenge. Its three attempted repairs (minimal Hankel level; strengthening the numerator bound;
padding) all fail for the reasons stated there, and its proposed route (a) — the general
rank–minor/Cramer step — is not needed.

**Fix 1 — run the argument at the *maximum* error count.** The corank of the Berlekamp–Welch
system at budget `t` and true error count `t_γ` is `t − t_γ + 1`, so `CorankOne` needs `t_γ = t`.
But it needs that **at one challenge only** — the one where the adjugate is shown nonzero.
Everywhere else the argument needs only `t_γ ≤ t`, because there it uses the *locator pair* as a
Berlekamp–Welch pair, and `isBW_of_locator` asks for `|D| ≤ t`, not `= t`. So take

> `t := max_{γ ∈ G} t_γ`,

which is attained by definition. Every hypothesis is met, and **there is no pigeonhole and no
factor `e+1`.** The whole argument then runs at the fixed level `t`, with the numerator budget
that belongs to level `t` — which is precisely what repair 1 of the old note could not arrange,
because it descended to the minimal level of a *single* Hankel tower instead of choosing the level
from the challenge set.

(The first version of this proof did split the good set into `e+1` classes by exact error count
and paid `e+1` in the constant. The maximum is strictly better and strictly simpler.)

**Fix 2 — one row short of square.** The first version of this proof made the system square by
inflating the numerator budget to `dN = n − t − 2`, which cost one evaluation point: the locator
pair `(Q·Λ, Λ)` has degree `k−1+t` and must fit under `dN`, giving `k + 2t + 1 ≤ n`, i.e.
`δ < δ_min/2 − 1/(2n)`. Take instead the level-`t` budget `dN = n − t − 1`. The system is then
`n+1` unknowns against `n` equations — one row short of square. **Duplicate a row**: index the
rows by a map onto `L` that repeats a single point. Then

* `det = 0` is free (`Matrix.det_zero_of_row_eq`) — the entire "every good challenge makes the
  determinant vanish, and `|T| > deg_Z det`" step **disappears**;
* the kernel of the squared-up matrix is the kernel of the original, so the corank-one step and
  the readout are untouched;
* the locator pair now fits: `k−1+t ≤ n−t−1` ⟺ `k + 2t ≤ n`.

The proof is simultaneously stronger and shorter than the `k+2t+1 ≤ n` version.

---

## 2. THE ARGUMENT `[T]` (`Proxigap/CurveUniqueDecoding.lean`)

Let `W_y(Z) = Σ_j u_j(y)·Z^j ∈ 𝔽[Z]` — one polynomial of degree `≤ ℓ` per evaluation point: the
curve with the challenge kept as an indeterminate.

1. **The matrix.** `M(Z) = bwMatrix dN t` with `dN = n − t − 1`: `dN+1` numerator columns carrying
   only powers of the evaluation point (constants in `Z`) and `t+1` locator columns carrying
   `−W_y(Z)·y^b`. Rows indexed by `L` **with one repetition**, making it square of size `n+1`.
2. **`det M = 0`** — two equal rows.
3. **`adjugate M ≠ 0`.** At a challenge `γ₀` *attaining* the maximum error count `t`, the kernel
   of `M(γ₀)` is exactly the line
   spanned by the locator pair (`bw_eq_bwLocator_mul` with `|D| = t = deg E` forces the cofactor
   `h` to be a constant), so `adjugate_ne_zero_of_ker_le_one` gives `adjugate M(γ₀) ≠ 0`, and
   `RingHom.map_adjugate` lifts that to `adjugate M(Z) ≠ 0`.
4. **A degree-bounded formal solution.** `M·adjugate M = det M·1 = 0`, so a nonzero column of the
   adjugate is a kernel vector; adjugate entries are `n×n` determinants with the same column
   structure, so every coefficient has `deg_Z ≤ ℓ(t+1)` (`natDegree_det_le_of_cols`). This is the
   formal BW pair `(N, E)` over `𝔽[Z]`.
5. **Readout.** `E ≠ 0` (else `N` vanishes on all of `L` with `deg_X N ≤ n−t−1 < n`), so `E` has
   at most `t` roots in `L`; let `S = L ∖ {roots}`, `|S| ≥ n − t`. Pick `k` nodes `S₀ ⊆ S`. For
   every challenge `γ ∈ T_t` at which the auxiliary product
   `Π = v_{i₀}·∏_{y∈S₀} E(Z,y)` does not vanish — all but `(k+1)·ℓ(t+1)` of them, and one more
   `ℓ(t+1)` for the node `y` itself — the
   specialization `(N_γ, E_γ)` is a nonzero BW pair, so `N_γ = Q_γ·E_γ` by cross-multiplication
   with the locator pair, and hence `u(γ)` agrees with `Q_γ` wherever `E_γ` does not vanish. Then
   `Q_γ` is the Lagrange interpolant of `u(γ)|_{S₀}`, and for each `y ∈ S` the polynomial
   `A_y(Z) = W_y(Z) − Σ_{y'∈S₀} λ_{y'}(y)·W_{y'}(Z)` has degree `≤ ℓ` and vanishes at more than
   `ℓ` challenges, hence identically. Comparing `Z`-coefficients: `u_j(y) = c_j(y)` for the
   codewords `c_j = interpolate S₀ id (u_j|_{S₀})`, for **every** `y ∈ S` and every `j`.

**No formal division, no pseudo-division, no Polishchuk–Spielman.** Step 5 replaces the "`E | N`
formally" step of the textbook argument by a Lagrange interpolation in the *evaluation* variable
plus a root count in the *challenge* variable — both elementary, both already in mathlib.

---

## 3. THE LEDGER

| item | status |
|---|---|
| Berlekamp–Welch correctness over any field | `[T]` `Proxigap/BerlekampWelch.lean` |
| corank `≤ 1` ⟹ nonzero adjugate | `[T]` `Proxigap/CorankOne.lean` |
| `deg_Z det M(Z) ≤ ℓ(t+1)`, same for the adjugate | `[T]` `Proxigap/FormalBW.lean` |
| kernel ⟷ BW pair, specialization along a ring hom | `[T]` `Proxigap/FormalBWSolution.lean` |
| **correlated agreement at `k + 2t ≤ n`, `t` attained** | `[T]` `exists_curve_correlated_agreement` |
| **the same from mere `δ`-closeness (`t` = max error count)** | `[T]` `exists_curve_correlated_agreement_of_close` |
| the curve card for `RS[𝔽,L,k]` | `[T]` `card_le_of_forall_curveCloseTo_uniqueDecode` |
| correlated agreement / proximity gap, packaged | `[T]` `curveCAErrorLE_uniqueDecode`, `curvePGErrorLE_uniqueDecode` |
| curve-batched Construction 6.9 at `δ < δ_min/2` | `[T]` `curveBatchSoundnessLE_RS_fullRadius` |
| the same on every `Smooth` domain | `[T]` `Domain.Smooth.curveBatchSoundnessLE_fullRadius` |
| KoalaBear folding factor 16 at `δ = 1/4` | `[T]` `KoalaBear.curve_batch_soundness_fold16_fullRadius` |
| **the `ℓ = 1` line chain at `δ_min/2`** | `[T]` `caErrorLE_RS_fullRadius`, `pgErrorLE_RS_fullRadius`, `batchSoundnessLE_RS_fullRadius` |
| two-word cards above `δ_min/3` | `[T]` `KoalaBear.batch_soundness_fullRadius`, `F97.batch_soundness_above_third` |
| the *sharp* constant `ℓ(e+1)` at the full radius | `[C]` measured, not proved |

All field-generic theorems: `propext`, `Classical.choice`, `Quot.sound` only. The KoalaBear card
additionally carries the pre-existing `native_decide` axioms of `L_card` and `instFactPrimeQ`.

---

## 4. THE MEASUREMENT, AND WHAT IT SAYS ABOUT THE CONSTANT

`experiments/curve_full_radius_ud.py` brute-forces `RS[𝔽₉₇, μ₁₆, 3]` (`n = 16`,
`δ_min = 14/16`) at every `e` in the full band `k + 2e ≤ n` (so `e ≤ 6`) and every arity
`ℓ = 1, 2, 3`: for each coefficient tuple that is **not** `e`-close to the interleaved code, the
number of challenges carrying the curve point into the code.

| | `e` reachable by `CurveAgreement` | `e` reachable here | measured maximum |
|---|---|---|---|
| `ℓ = 1` | `≤ 4` | `≤ 6` | `ℓ(e+1)` exactly |
| `ℓ = 2` | `≤ 3` | `≤ 6` | `ℓ(e+1)` exactly |
| `ℓ = 3` | `≤ 2` | `≤ 6` | `ℓ(e+1)` exactly |

Two honest readings.

1. The theorem is not contradicted anywhere in the band, including the part only it can reach.
2. **The sharp elementary constant `ℓ(e+1)` appears to survive all the way to `δ_min/2`.** So the
   constant proved here is loose by a factor `≈ k` — the `k+2` interpolation nodes that a
   challenge must see simultaneously. What this route buys is the *radius*, not the constant.
   With the `e+1` of the first version removed, the proved bound is non-vacuous at almost every
   point of the table above even over `𝔽₉₇` (only `ℓ=3, e=6` exceeds `|𝔽|`).

Consequently **both** cards are kept and neither supersedes the other: `CurveAgreement`'s
`ℓ(⌊δn⌋+1)/|𝔽|` is better wherever it applies (`δ < δ_min/(ℓ+2)`), and this one is the only
statement above that band. `[C]` Proving `ℓ(e+1)` at the full radius is the natural next target;
the measurement says it is true, nothing here proves it.

---

## 5. WHAT THIS DOES **NOT** DO

- **It does not touch either grand challenge's `δ*`.** This is the unique-decoding regime,
  `δ < δ_min/2`. Nothing here bears on Johnson, on Johnson−η, on capacity, or on the smooth-domain
  bracket (`Proxigap.Bracket`, `Proxigap.Johnson`), which is unchanged.
- **It does not improve the constant** over the elementary route inside `δ < δ_min/(ℓ+2)`; it is
  worse there by `≈ k`.
- **It is weak over small fields.** The constant is `O(ℓ·k·e)`, so over `𝔽₉₇` with `n = 32` (the
  `Instances.F97` parameters, `k = 10`) the full-radius cards still exceed `|𝔽|`. Over `μ₁₆` with
  `k = 3` they do not: see the table in §4. The KoalaBear card is the deployment-shaped one.
- **It says nothing about multi-round composition.** As with all of `CurveProtocol`, this is one
  round of Construction 6.9.

---

## 6. WHAT IT DOES DO, IN DEPLOYMENT TERMS

Batching `ℓ+1 = 2^t` words with the powers of a single challenge is one FRI round at folding
factor `2^t`, and one AIR constraint-quotient batching. Before this round the repository's proved
statement was: *folding sixteen words at once is sound only for test radii below `δ_min/17`.*
That is a real and painful restriction — it is a factor `17/3` worse than the two-word card, and
it is an artifact of the proof technique, not of the protocol.

After this round: **the admissible radius is `δ_min/2` regardless of the folding factor.** The
folding factor is paid for in the soundness constant alone. `KoalaBear.curve_batch_soundness_fold16_fullRadius`
is the deployment-shaped instance: rate `1/2` on `n = 128` over `q = 2130706433`, folding factor
16, at `δ = 1/4` against `δ_min/2 = 65/256 ≈ 0.254` — more than **eight times** the elementary
card's `δ_min/17 = 65/2176`, for error `32685/q ≈ 2⁻¹⁶` instead of `60/q ≈ 2⁻²⁵` on the smaller
band. Nine bits of soundness for eight times the radius.
`linter/stark_lint.py --batch-arity` reports both.

---

## 6b. THE `ℓ = 1` DIVIDEND: THE LINE CHAIN MOVES TOO

A degree-`1` curve is a line, so everything above specializes to the classic
two-word fold — and there it is a strict extension of what the repository had.

| statement | old | new |
|---|---|---|
| correlated agreement, no proximity loss | `3δ < δ_min` (`caErrorLE_ud_noloss`) | `δ < δ_min/2` (`caErrorLE_RS_fullRadius`) |
| correlated agreement, any radius | `(δ, 2δ)` proximity loss (`caErrorLE_rvw`) | equal radii |
| proximity gap | `3δ < δ_min` (`pgErrorLE_ud`) | `δ < δ_min/2` (`pgErrorLE_RS_fullRadius`) |
| Construction 6.9 | `δ < δ_min/3`, `(n+1)/\|𝔽\|` | `δ < δ_min/2`, `((k+2)(⌊δn⌋+1)+1)/\|𝔽\|` |

The bridge is `batchSoundnessLE_of_curve_one` (`Proxigap/CurveProtocol.lean`):
a degree-`1` curve is `f₁ + γ·f₂` (`curveEval_one`) and the `Fin 2` tuple
metric is the pair metric (`relDist_curveTuple_two`), so `CurveBatchSoundnessLE
enc 1` *is* `BatchSoundnessLE enc`.

Two cards make the extension concrete.
`KoalaBear.batch_soundness_fullRadius`: rate `1/2`, `n = 128`, `δ = 1/4` —
48% beyond `δ_min/3 = 65/384` — error `2179/q ≈ 2⁻²⁰` (against `129/q ≈ 2⁻²⁴`
on the smaller band).  `F97.batch_soundness_above_third`: `k = 4` on `n = 32`,
`δ = 1/3` against `δ_min/3 = 29/96 ≈ 0.302`, error `67/97` — a theorem where
the old card is silent, and close to the vacuity edge, which is the honest
shape of this trade over a 97-element field.

---

## 7. RECONCILIATION WITH THE BANKED CLAIMS

- **B134** (`notes/PRIZE_PROOF_ROUND531_20260825.md`, `CHAIN.md:2385`) predicted "one challenge
  and its powers costs up to `log₂ ℓ` bits". Confirmed and sharpened twice: the cost is a factor
  `ℓ` in the constant (`curveBatchSoundnessGE_of_roots` matches it from below), and — now — **zero
  cost in the radius**.
- `TOWARD_DELTA_MIN_HALF_20260829.md` §3 is **superseded**, not retracted: every `[T]` in it
  stands, and the obstruction it identifies is real for the argument as stated there. What it
  missed is that the obstruction is dissolved by restricting the challenge set rather than by
  generalizing the linear algebra. Its recommended route (a), the general rank–minor/Cramer step,
  is no longer needed for this purpose (it remains an interesting mathlib gap).
- `objects.md` fork #5 ("the line-level B1–B10 have not yet been lifted to curves") is now closed
  for the unique-decoding band in both radius and constant.
