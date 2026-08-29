# Unique decoding for curves over smooth domains

**2026-08-29.** The degree-`ℓ` curve family — batching `ℓ+1` committed words with the
**powers of a single challenge**, `u(γ) = Σ_{j≤ℓ} γ^j u_j` — is now fully priced below the
unique-decoding radius: proved in Lean, matched from below by an explicit attack, and
instantiated on smooth domains and on a production field.

Status vocabulary as in `SAFETY.md`: **[T]** theorem, proved symbolically *and* machine-checked ·
**[M]** measured, no proof · **[C]** open.

---

## 0. Why this object

The curve family is not an abstraction. It is what deployed provers run.

* **FRI at folding factor `2^t`.** One round writes `f(x) = Σ_{j<2^t} x^j f_j(x^{2^t})` and folds
  to `Σ_j γ^j f_j` — a degree-`(2^t − 1)` curve driven by **one** challenge, not `2^t`
  independent ones.
* **AIR.** The composition polynomial batches the constraint quotients as `Σ_j α^j q_j` — a curve
  of degree `#constraints − 1`.

Before this round the repo had the *pointwise algebra* of curves (`Proxigap/CurveDichotomy.lean`:
`curve_dichotomy`, `card_agree_challenges_le`) and their *definitions*
(`Proxigap/CurveDecoding.lean`), and **nothing consumed either** — grep confirmed the two files
were a disconnected island. The quantitative half was flagged three times in the corpus:
`objects.md` fork 5 ("the line-level B1–B10 have not yet been lifted to curves"),
`lean_definitions_audit.md` §3 ("the full curve reduction is less complete than the line one"),
and `README.md` ("generalize to `m`-way `C^{≡m}` … matching the paper's general Construction 6.9").
`notes/PRIZE_PROOF_ROUND531_20260825.md` (banked **B134**, `CHAIN.md:2385`) priced the loss
informally at `log₂ ℓ` bits. This round replaces all of that with theorems.

---

## 1. THE STATEMENT

Let `C ⊆ 𝔽^n` be linear with minimum relative distance `δ_min`, `q = |𝔽|`.

> ### For `(ℓ+2)·δ < δ_min`: `ε_ca^{(ℓ)}(C, δ, δ) ≤ ℓ·n/q`, with **no proximity loss**.
> ### Hence `ε_pg^{(ℓ)}(C, δ) ≤ ℓ·n/q`, and curve-batched Construction 6.9 has soundness error `ℓ·n/q`.
> ### And `≥ ℓ/q`: the factor `ℓ` is real.

Lean: `Proxigap/CurveAgreement.lean`, `Proxigap/CurveProtocol.lean`,
`Proxigap/Domain/CurveCard.lean`. Axioms: `propext, Classical.choice, Quot.sound` for every
field-generic theorem (the concrete cards additionally inherit the pre-existing `native_decide`
of `Instances.F97.L_card` / `Instances.KoalaBear.L_card`).

**The parameter lesson.** Batching `ℓ+1` words with powers of one challenge costs *both*
a factor `ℓ` in the error *and* a factor `(ℓ+2)/3` in the admissible radius, relative to the
two-word card. `linter/stark_lint.py --batch-arity` now says so.

---

## 2. THE PROOF, IN FOUR STEPS

**(1) Interpolation** `[T]` — `exists_tupleAgreesOn_of_curve_challenges`.
Take `ℓ+1` distinct challenges `γ_t` with `u(γ_t)` `δ`-close to a codeword `c_t` on `S_t`.
Put `S = ⋂ S_t`, so `|S| ≥ (1 − (ℓ+1)δ)n` (`exists_common_agreeSet`, the `n`-ary replacement for
the `S₁ ∩ S₂` step of `pairCloseTo_two_mul_of_two_folds`). With
`λ_{t,j} := (Lagrange.basis s id t).coeff j`, set `g_j := Σ_t λ_{t,j}·c_t ∈ C` — a *linear
combination of codewords*, which is why `C` being a submodule is exactly the hypothesis needed.
For `i ∈ S` the coefficient polynomial `P_i = Σ_j C(u_j i)X^j` has degree `< ℓ+1` and
`P_i(γ_t) = c_t i`, so `Lagrange.eq_interpolate_of_eval_eq` gives `P_i = interpolate s id (c_· i)`;
reading off the `j`-th coefficient gives `u_j i = g_j i`.

*This is the move.* The `ℓ = 1` proof in `ProximityGap.lean` inverts a `2 × 2` system by hand
(`g₂ = (γ₁−γ₂)⁻¹(c₁−c₂)`); the general case is Lagrange interpolation **in the challenge
variable**, and `Lagrange.interpolate` being an `𝔽`-linear map in the *values* is precisely what
puts `g_j` back inside `C`. `Mathlib.LinearAlgebra.Lagrange` had never been imported by this repo;
`Domain/FoldNetwork.lean:62` records that interpolation "is not developed in this repository".

**(2) The challenge cap** `[T]` — `card_fold_curve_close_le`.
If the coefficient tuple is strictly farther than `δ` from a codeword tuple, then
`#{γ : Δ(u(γ), c(γ)) ≤ δ} ≤ ℓ·n`. Every good `γ` must be *explained* by a coordinate `i` where the
tuples differ (otherwise the fold inherits the whole tuple-disagreement set), and at such an `i`
the value equation `Σ_j γ^j (u_j i − c_j i) = 0` is a **nonzero** polynomial of degree `≤ ℓ`,
so at most `ℓ` challenges are explained by each coordinate. The explanation map is `ℓ`-to-one;
`Finset.card_biUnion_le` finishes. This is the summed sporadic cap
`Σ_γ spor_γ ≤ ℓ·(n − |Z|)` that `card_agree_challenges_le`'s docstring promised and did not
contain. New in `CurveDichotomy.lean`: `card_curve_roots_le` (the coefficient-vector form —
`card_agree_challenges_le` needs a nonzero coefficient at an index `j₀ ≠ 0`, which is the wrong
hypothesis here) and `curvePoly_coeff` (extracted from `curve_dichotomy`'s inlined computation).

**(3) Unique decoding removes the loss** `[T]` — `card_le_of_forall_curveCloseTo`.
Step (1) gives `Δ(u(γ), g(γ)) ≤ (ℓ+1)δ` for **every** `γ`. For a good `γ` with witness `c_γ`,
`Δ(g(γ), c_γ) ≤ (ℓ+2)δ < δ_min`, so `g(γ) = c_γ` and therefore `Δ(u(γ), g(γ)) ≤ δ` for every good
`γ`. Now (2) applies to `g` and caps the good set at `ℓ·n` — unless the tuple was `δ`-close to `g`
all along. **The `(ℓ+1)` never reaches the conclusion.**

**(4) The dichotomy** `[T]` — `curvePGErrorLE_ud`.
Equal radii mean the single agreement set `S` (`|S| ≥ (1−δ)n`) explains *every* challenge at once,
because a codeword curve is pointwise a codeword (`curveEval_mem`). So either `≤ ℓn/q` of the
curve is `δ`-close or all of it is — the honest `CurvePGErrorLE`, with no loss on either branch.
Same shape as `pgErrorLE_of_caErrorLE` (Fact 4.5).

**(5) Protocol** `[T]` — `curveBatchSoundnessLE_of_ud`. Two cases, both `ℓ`-fold versions of
`batchSoundnessLE_of_rvw`'s: tuple far ⇒ (3) caps the winning set at `ℓn`; tuple `δ`-close to a
(then unique, since `2δ < δ_min`) encoded tuple ⇒ invalidity gives some `⟨v,m_j⟩ ≠ μ_j`, every
winning `γ` forces `m = Σγ^j m_j`, hence `Σ_j γ^j(⟨v,m_j⟩ − μ_j) = 0`, and `card_curve_roots_le`
caps them at `ℓ`.

**(6) The matching attack** `[T]` — `curveBatchSoundnessGE_of_roots`. Commit the all-zero tuple
and claim `μ ≠ 0` whose claim polynomial has `ℓ` distinct roots. The only `δ`-close message tuple
is `0`, which claims `μ = 0`, so the instance is invalid; yet the verifier accepts on every root.
**Soundness error `≥ ℓ/q`.** This proves B134's `log₂ ℓ` loss.

---

## 3. WHAT IT SHARPENS AT `ℓ = 1`

The line case is not a corollary that repeats what was known — it is stronger than
`Proxigap/ProximityGap.lean`:

| | before | now |
|---|---|---|
| correlated agreement | `caErrorLE_rvw : ε_ca(C, δ, **2δ**) ≤ 1/q` | `caErrorLE_ud_noloss : ε_ca(C, δ, **δ**) ≤ n/q` |
| proximity gap | *(none — `PGErrorLE` had no unconditional instance)* | `pgErrorLE_ud : ε_pg(C, δ) ≤ n/q` |
| protocol | `(n+1)/q` at `δ < δ_min/3` | `n/q` at `δ < δ_min/3` |

The trade is real and deliberate: RVW's `1/q` is smaller, but it only bounds the bad fraction
against a **loosened** interior radius `2δ`, which is exactly what blocks Fact 4.5 and hence any
honest dichotomy. `ParameterCard.lean`'s header said the missing piece was "a proximity-gap bound
on `lineCloseFrac`". That is now `pgErrorLE_ud`.

---

## 4. CARDS

| card | field | `n`, `k` | `ℓ` | `δ` | error |
|---|---|---|---|---|---|
| `F97.curve_batch_soundness_two` | 𝔽₉₇ | 32, 10 | 2 | `1/6 < δ_min/4` | `64/97` |
| `F97.curve_batch_soundness_three` | 𝔽₉₇ | 32, 10 | 3 | `1/8 < δ_min/5` | `96/97` |
| `F97.curve_batch_soundness_ge_two` | 𝔽₉₇ | 32, 10 | 2 | `1/6` | **`≥ 2/97`** |
| `KoalaBear.curve_batch_soundness_fold16` | `q = 2130706433` | 128, 64 | 15 | `1/34 < δ_min/17` | `1920/q ≈ 2⁻²⁰` |

Two things worth reading off. **The vacuity edge**: over 𝔽₉₇ with `n = 32`, `ℓ = 4` would give
`128/97 > 1` — powers-of-one-challenge batching runs out at four words on a small field. **The
folding-factor price**: KoalaBear at folding factor 16 is fine at `≈ 2⁻²⁰`, but only for
`δ < δ_min/17` instead of `δ < δ_min/3`. Unlike `Interface.KoalaBear.batch_soundness_one_of_ca`,
the KoalaBear card here is unconditional — no admissibility hypothesis.

`Domain/CurveCard.lean` also closes a gap that was prose-only: `Instances.F97.L = ⟨28⟩` and
`Domain.F97.pts = ⟨19⟩` are the **same** set (𝔽₉₇ˣ is cyclic of order `96 = 2⁵·3`, so it has a
unique subgroup of order 32), proved by `decide`. So `Proxigap.F97.L` finally carries an
`IsSmoothDomain` certificate, and every 𝔽₉₇ card is a smooth-domain card. `BatchSoundnessLE` had
**zero** occurrences anywhere under `Proxigap/Domain/` before this file.

---

## 5. MEASURED — where the bound is loose

`experiments/curve_batching_ud.py` (𝔽₉₇, `μ₁₆`, `k = 3`, `δ_min = 7/8`), exact brute force:

```
A. root cap             max roots seen 3, bound ell     -- OK
B. challenge cap ell=1: max   5  bound  16   (delta = 4/16)
B. challenge cap ell=2: max   8  bound  32   (delta = 3/16)
B. challenge cap ell=3: max   9  bound  48   (delta = 2/16)
C. main bound    ell=1: max   5  bound  16
C. main bound    ell=2: max   8  bound  32
C. main bound    ell=3: max   9  bound  48
D. attack        ell=1/2/3: winning challenges 1/2/3 = ell
```

Random tuples are useless here (they reach 0–1), so the script builds **designed extremal
instances**: corrupt a codeword tuple on exactly `e+1 = δn+1` coordinates, giving each corrupted
coordinate a difference vector whose degree-`ℓ` polynomial has its own `ℓ` distinct roots. Each
root then explains exactly one coordinate and leaves `e` disagreements, so the fold decodes. Those
instances hit `5 = 1·(4+1)`, `8 = 2·(3+1)`, `9 = 3·(2+1)`.

> **`[M]` The measured extremum is `ℓ·(δn + 1)`, not `ℓ·n`.** The proved cap is loose by roughly a
> factor `1/δ`. Sharpening it to `ℓ·(⌊δn⌋+1)` is `[C]` — the coordinate-side counting would have
> to know that at most `⌊δn⌋+1` coordinates can be simultaneously "explainable", which the current
> `card_biUnion_le` step throws away.

The attack side is exactly tight: `D` meets `ℓ/q` on the nose.

---

## 6. HONEST SCOPE — what this is *not*

* **It is the sub-band `δ < δ_min/(ℓ+2)`, not the unique-decoding radius `δ_min/2`.** We reach the
  *constant* of [BCIKS20] Thm 1.5 (`ℓ·ε`, `ε = n/q`) by an elementary argument, on a smaller band.
  The full `δ_min/2` needs the Berlekamp–Welch / Polishchuk–Spielman route dissected in
  `notes/BCIKS_TRANSFER_20260824.md`; `README.md`'s "next rung" item stands. `[C]`
* **No Johnson, no capacity, no `δ*`.** Nothing here bears on either grand challenge. The
  GGSW/GG25 near-capacity curve-decodability bounds are for subspace-design and random ensembles,
  and `CurveDecoding.lean`'s caveat is unchanged.
* **Single round.** `Proxigap.Protocol`'s Construction 6.9 is one round; composing rounds to an
  end-to-end FRI soundness error remains the larger open target. What this round adds is that the
  *arity* of a single round is now priced, which is the parameter a folding factor actually sets.
* **`CurveDecodable` (GGSW Def 2.7) is still only a definition.** Nothing here instantiates it;
  the curve-cluster count remains `[NOT FOUND]` per `notes/cluster_count_Nt.md` Q4.

---

## 7. LEAN INVENTORY

| name | file | content |
|---|---|---|
| `curvePoly_coeff`, `card_curve_roots_le` | `CurveDichotomy.lean` | coefficient extraction; nonzero-vector root cap |
| `curveTuple`, `relDist_coeff_le_curveTuple` | `CurveAgreement.lean` | tuple coordinates; row domination |
| `curveEval_mem` | `CurveAgreement.lean` | a codeword curve is pointwise a codeword |
| `exists_common_agreeSet` | `CurveAgreement.lean` | `n`-ary agreement-set intersection |
| `exists_tupleAgreesOn_of_curve_challenges` | `CurveAgreement.lean` | **step 1**, Lagrange |
| `card_fold_curve_close_le` | `CurveAgreement.lean` | **step 2**, `ℓ·n` |
| `card_le_of_forall_curveCloseTo` | `CurveAgreement.lean` | **step 3**, loss removed |
| `curveCAErrorLE_ud`, `curvePGErrorLE_ud` | `CurveAgreement.lean` | **step 4**, the dichotomy |
| `caErrorLE_ud_noloss`, `pgErrorLE_ud` | `CurveAgreement.lean` | `ℓ = 1` sharpenings |
| `relDist_curveTuple_two`, `tupleCloseTo_two_iff` | `CurveAgreement.lean` | `Fin 2` ↔ `Prod` bridge (was missing) |
| `CurveValid`, `curveWinningFrac`, `CurveBatchSoundnessLE/GE` | `CurveProtocol.lean` | arity-`(ℓ+1)` Construction 6.9 |
| `curveBatchSoundnessLE_of_ud` | `CurveProtocol.lean` | **step 5**, `ℓ·n/q` |
| `curveBatchSoundnessGE_of_roots` | `CurveProtocol.lean` | **step 6**, `≥ ℓ/q` |
| `curveBatchSoundnessLE_smoothDomain` | `CurveProtocol.lean` | the prize-shaped quantified form |
| `Smooth.curveBatchSoundnessLE_uniqueDecode` | `Domain/CurveCard.lean` | on `μ_{2^v}` |
| `F97_pts_eq`, `F97_L_isSmoothDomain` | `Domain/CurveCard.lean` | the two 𝔽₉₇ domains are one |

**The curve chain is not proved above unique decoding, and this round does not move `δ*`.**
