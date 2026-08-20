# PRIZE ROUND 436 (experiment) — everything checks, F1 reproduced exactly, family-level K2 is dead, and the images live in the deep strata: the FIBRE LAW is the missing half

**2026-08-20. Machine round** (experiments unlocked). Code:
`experiments/prize_round436_n16_families.py`, `_identities.py`, `_n32_families.c`,
`_n32_analyze.py`. Exhaustive at `n = 16` (8008 configs) and `n = 32` (C(31,13) = 206,253,075
with-0 leaves, 90 s in C, exact `ℤ[ζ_32]` arithmetic; full counts via the free-orbit factor
32/14). All corpus F1 numbers reproduced exactly — the pipeline is validated end to end.

---

## 1. Identities: all machine-confirmed

`B34` (generator formula), `B38` (kernel functional law), `B39` (pair row with `q`-expansion):
**200/200, 200/200, and all t=2 trials at `n = 16, 32, 64`** (an initial B39 failure was a
harness bug — Python `q[−1]` wraparound at `J = 0` — not the mathematics).

## 2. Family counts (exact, char 0)

| | `n=16` (`m=6`, crystal 56) | `n=32` (`m=14`, crystal 11440) |
|---|---|---|
| even pencils (B10) | empty ✓ | empty ✓ |
| pinned `j ≡ 1 (4)` | `= 56`, all `t=0` ✓ | `= 11440`, all `t=0` ✓ |
| reciprocity (B8) | — | `\|ℱ_3\| = \|ℱ_{11}\| = 28048` ✓ |
| free-orbit congruence (B43) | all odd `j ≡ 8 (mod 16)` ✓ | all odd `j ≡ 16 (mod 32)` ✓ |
| crystal pencil family | `392 = 7×`crystal | `723280 = 63.2×`crystal |
| descent stratum `Ξ₁` (B17/B20) | `240` = predicted `4·15·4` **exact** | `70560` = predicted `392·45·4` **exact** |

B20's formula is exact at both sizes — and its input is the level-down family *including its own
deep strata*: the recursion composes.

**Stratum profile at `j* = 7`, `n = 32`** (families): `t = 0..6`:
`11440, 70560, 299648, 280960, 41728, 11776, 7168`. **No decay through `t = 3`; peak at
`t = 2`.** Family-level K2 is dead beyond appeal — settling R435's transcription question: the
original measured law can only have been image-level.

## 3. Images (exact): the corpus reproduced, and a narrative corrected

| `j` | family | image | notes |
|---|---|---|---|
| 1 | 11440 | **3280** | = the ladder `(3^8−1)/2` ✓ corpus |
| 3 | 28048 | 5208 | grain 8 ✓ |
| 5 | 11440 | 8016 | pinned; grain 16 ✓ |
| 7 | 723280 | **15900** | ✓ corpus F1; `+0.475` bits over crystal ✓ |
| 9 | 11440 | 8496 | |
| 11 | 28048 | **1832** | ≠ `j=3`: same family, horizon-anchored cert quantizes more |
| 13 | 11440 | **16** | one grain coset |

**Image composition at `j* = 7` by stratum:** `t=0: 2004, t=1: 36, t=2: 3476, t=3: 4564,
t=4: 4808, t=5: 1440, t=6: 896`. Two corrections:

- **Stratum 0 contributes only ~13% of the image.** "The census target is the crystal" is a
  coincidence of *scale* (`15900 ≈ 1.39·11440`), not stratum-0 dominance — B23's gloss corrected.
- **Per-stratum image collapse is large and structured**: `~86×` at `t=2`, `~62×` at `t=3`, and
  **exactly ≈8** at `t ≥ 4` (`7168/896 = 8.0`) — the deep fibres are structured objects.

## 4. Reflections and the third species

- Pole-reflection solutions at `j*`: **exactly `16·C(15,6) = 80080`, pairwise disjoint** —
  thm:middle sharp, no overlap loss. Per-family image `2064/5005` (~2.4× collapse at this size).
- Other reflection-symmetric solutions: 2816. Total symmetric: `≈ 83k` of the `641k` deep
  solutions — **88% of the deep strata carry no reflection symmetry at `n = 32`** (at `n = 16`:
  0% — the t=2 stratum there is 96/96 reflection-symmetric; the third species appears between 16
  and 32). The deep strata are the **recursive banded tower** (the `t`-stratum is a width-`t`
  banded family one level down, B14/B31), not visible symmetries of the original domain.

## 5. What this does to the open items

- **R435's two-horn budget is refined, not refuted**: the symmetric horn (D9, quotient collapse)
  covers a shrinking minority; the dominant deep strata are asymmetric with large families and
  collapsed images. The kernel law (K1) bounds *families* per cell-datum; what the budget now
  visibly needs is
  > **K6, the FIBRE LAW**: per-stratum **image** bounds for the asymmetric deep strata — the
  > measured `~2^6` collapse per stratum, exactly 8 at the deepest. Mechanism: cert-fibres are
  > ties of the length-2 mid-index window — anchor transport again (B28 classifies anchored
  > ties; the mid-index pair is the open case). Without K6 the budget cannot close even with K1:
  > the family excess grows `≈ +3.2` bits per doubling (`7× → 63×`) while the image excess stays
  > flat (corpus: no trend; here `−0.6 → +0.5` bits) and the allowance excess at `n = 256` is
  > `2.85` bits.
- The `t ≥ 4` fibre-8 structure and the `j=3` vs `j=11` image asymmetry (horizon-anchored certs
  quantize more — B41's anchors visible in data) are the first targets for K6.

## Fences

All counts are exact characteristic-zero computations (integer arithmetic in `ℤ[x]/(x^{h}+1)`),
exhaustive at both sizes; leaf counts match binomials exactly; every corpus F1 number is
reproduced. The n=16 "complete classification" impression from earlier today was size-specific
(correct at 16, false at 32). **The prize is not proved** — and the open set is now K1 (families)
+ K6 (fibres/images) + K3 (prime), with D9 a component of K6's symmetric part.
