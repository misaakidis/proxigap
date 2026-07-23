# FRI-DAS repricing table — the DAS analogue of the STARK pricing table

*2026-07-23, Track-C depth agent (this is the follow-up I flagged in `transformations_survey.md`
§1.2). Charge: for FRI-based data-availability-sampling (FRIDA 2024/248 line; 2026/1055
beyond-unique-decoding), price the DAS guarantee at four proximity radii — (a) unique decoding,
(b) Johnson, (c) our covered strip, (d) capacity — on the deployed EIP-4844/PeerDAS workload,
across a 31-bit and a Goldilocks-class field so the table itself displays the field-gating; and
answer exactly the sharpest DAS-specific question: **does DAS's small-domain regime revive the
31-bit strip?** Reads first: `fri_deployment_benchmark.md` (post-correction: `γ* =
(1+log₂n)/(2log₂p)`, nonempty iff `γ* < γ_J = √ρ−ρ`; the fold-line list→gap transfer is OPEN),
`judge_fri_deployment.md` (the `(ρ,n)`-threshold + thin-`ρ=1/4` hint), `transformations_survey.md`
§1 (the corrected DAS positive: 2026/1055 stops at Johnson; past-Johnson is the unbuilt frontier).
Numerics: `experiments/fri_das_repricing.py` (pure stdlib, regenerates every number; run this
session). Tags per `RESEARCH_METHODOLOGY.md` §3. No commit (orchestrator commits).*

*Provenance: EIP-4844/PeerDAS workload (4096-element blobs, 2× RS extension, cells) from
ethereum.org/EIP-7594 [VERIFIED source, `transformations_survey.md` §1]. FRIDA (2024/248,
unique-decoding) and 2026/1055 (beyond-unique-decoding up to Johnson, MCA) from abstracts
[VERIFIED source: abstract — the eprint PDFs are 403 behind Cloudflare this session, so the
papers' own commitment-size cost formulas are unreachable; where I need them I price the **generic
query-phase / sampling term** and tag the paper-specific constants [UNVERIFIED]]. The strip
arithmetic (`γ*, γ_J`, `Λ_max`) is [THM]/[GROUNDED corpus], independent of any sampling-model
constant.*

---

> **⚠ CORRECTION 2026-07-23 (post-judge, `judge_open_attack_round.md` deliverable B).**
> Two status/terminology fixes; **no number and no conclusion changes** (the judge reproduced every
> number and confirmed the strip is applied inside its proved hypotheses — BabyBear `p ≡ 1 mod 2⁹`,
> the in-phase field condition `log₂p > 30.72` at the `n=2⁹` strip edge is met by BabyBear's `30.91`).
> **(B-1, MAJOR):** the first draft called the 31-bit revival "the one **deployed-track** application."
> That overstates status. **Deploying PeerDAS (EIP-7594, live) is 1D with `n=2¹³` — this note's own
> EMPTY row.** The `k=256, n=2⁹` short codeword where the 31-bit strip revives belongs to **future
> full-2D-danksharding** (a KZG-roadmap item), not to anything running, and it would additionally need
> a (non-existent) past-Johnson **FRI**-DAS replacing KZG. The honest reading is a **design rule**: the
> 31-bit revival is an *unconditional-arithmetic fact about short-codeword FRI-DAS geometry* (the
> future-2D column, or any short-codeword design), **not** about deploying PeerDAS. **(B-2, MINOR):**
> the `k=256` codeword is the danksharding **COLUMN** (256 blobs → 512 extended), not the "row" (rows
> are `k=4096, n=2¹³`); relabeled throughout (and in the script). **(fold-line conditionality):** the
> `(c)`-column soundness conversion is not merely "open" — per the descent resolution
> (`judge_open_attack_round.md` §2) it is **resolved-NEGATIVE for FRI-native shortcuts**: the
> worst-case fold line escapes *both* [THM] escape sectors (low-degree AND near-codeword/low-weight —
> the latter [THM] is *vacuous* on the worst case), so the conversion is gated on the arithmetic
> self-averaging conjecture, not awaiting a routine lemma. Language below updated accordingly.

## 0. FRONT-LOADED VERDICT

**The sharp answer — does DAS's small-domain regime revive the 31-bit strip? YES as unconditional
arithmetic, but its relevance is ROADMAP/future-2D-danksharding, NOT deployed PeerDAS — and it is the
one geometry in the whole campaign where a 31-bit field gets a genuinely nonempty proved-past-Johnson
strip.** Precisely:

- The 31-bit strip has an **exact domain ceiling** `n_max = 2^⌊2 log₂p·(√ρ−ρ) − 1⌋`. It **peaks at
  `ρ=1/4`** — because `γ_J = √ρ−ρ` is maximized at `ρ=1/4` (`γ_J=0.25`), so the field-gating is
  loosest there — giving `n_max = 2¹⁴`. At deployed `ρ=1/2`, `n_max = 2¹¹`. `[THM-arithmetic]`
- **EIP-4844 1D-over-whole-blob** (`k=4096`, so `n = k/ρ`) — *this is what PeerDAS deploys today*:
  31-bit strip **EMPTY at deployed `ρ=1/2`** (`n=2¹³`); a **thin** revival only at `ρ=1/4` (`n=2¹⁴`,
  width `0.0073`, `δ*=0.507` vs `δ_J=0.500`, +1.5% radius) — sitting at the very edge of the
  `n_max=2¹⁴` ceiling. `[MEASURED]`
- **Future full-2D-danksharding COLUMN codes** (`k=256`, small per-codeword `n=2⁹–2¹¹`) — *roadmap,
  not deployed, and KZG in the current design*: 31-bit strip **NONEMPTY even at `ρ=1/2`** — at
  `n=2⁹`, width `0.045`, `δ*=0.338` vs `δ_J=0.293`, **+15.5% radius, PAST JOHNSON, on a 31-bit
  field.** `[MEASURED]`

> **So the codeword geometry is decisive — as a design rule, not a deployed fact.** STARK trace
> domains (`n≥2¹⁶`) put the 31-bit field *always* outside the strip (`fri_deployment_benchmark.md`).
> Deployed 1D PeerDAS (`n=2¹³`) keeps it outside at `ρ=1/2` — the deployed case is EMPTY. But **short
> per-codeword domains — the future-2D-danksharding `n=2⁹–2¹¹` COLUMN codes, or any short-codeword
> FRI-DAS design — are small enough that `γ* = (1+log₂n)/(2log₂p)` drops below `γ_J`, and the 31-bit
> field lands inside a genuinely nonempty (not razor-thin) proved-past-Johnson strip.** The
> design-guidance reading: *short codewords buy a 31-bit FRI-DAS a proved past-Johnson strip* — the
> one geometry where the industry's 31-bit turn and our worst-case strip can coexist. This is future/
> roadmap relevance (full 2D danksharding is unshipped and KZG-based), not a property of deploying
> PeerDAS.

**The regime map (who lives where):**

| scheme | binding | sampling regime | our strip touches it? |
|---|---|---|---|
| **KZG-DAS (PeerDAS deployed)** | algebraic (per-cell) | **capacity / erasure** (pure MDS interpolation from any `ρn`) — *off* the decoding-radius axis | **no** — no list/proximity object at all |
| **FRIDA (2024/248)** | Merkle + FRI proximity | **(a) unique decoding** | at unique decoding; our strip is 2 radii out |
| **2026/1055 (beyond-unique-decoding)** | Merkle + FRI proximity + MCA "assign" | **(b) Johnson** (MCA-*proven*) | at Johnson; our strip is the *next* radius |
| **a future FRI-DAS pushed past Johnson** | + past-Johnson list bound | **(c) our covered strip** | **YES — but doubly conditional (below)** |

**Two honesty rails carried from Track A** (do not drop):
1. **The (c) column is doubly conditional, and its FRI-native shortcut is resolved-NEGATIVE.** It
   requires (i) a FRI-DAS *built* to push past Johnson — none exists; 2026/1055 stops at Johnson — AND
   (ii) the list→proximity-gap (soundness) transfer at `δ*`. That transfer is **[THM]** only for
   scalar/near-codeword/low-degree lines, and for the worst-case FRI fold line it is **not merely open
   but resolved-NEGATIVE for FRI-native shortcuts**: per the descent adjudication
   (`judge_open_attack_round.md` §2) the worst-case fold generator escapes *both* [THM] escape sectors
   — the low-degree sector (its odd part has degree `≈n/2`) AND the near-codeword/low-weight sector
   (that [THM] is **vacuous** here: it certifies only words `(δ*+wt(e_o)/n)`-far, and for a
   folding-vulnerable line `wt(e_o)/n ≈ 2δ*` forces the required far-radius above the RS covering
   radius `1−ρ`, so no such word exists). What remains is gated on the **arithmetic self-averaging
   conjecture** — the campaign's one factor `log n` — not on a routine lemma. DAS's proximity test
   *is* FRI folding, so it inherits this identically. **(c) is "what a past-Johnson FRI-DAS would price
   if built and if self-averaging holds" — a research frontier, not a deployed guarantee.**
2. **The 31-bit revival answer is model-independent; the sample counts are the generic term.** Strip
   nonemptiness (`γ*<γ_J`) is pure `(n,p,ρ)` arithmetic — it does **not** depend on any sampling-model
   constant. The sample *counts* in §3 use the generic query-phase term `−log₂(1−δ)` bits/sample (the
   standard DAS accounting, exact for the capacity/erasure regime); the paper-specific FRIDA
   commitment-size constants are [UNVERIFIED] behind the PDF wall.

---

## 1. The four radii and the sampling-soundness model

A **transparent FRI-DAS** commits to an alleged word `w` by a Merkle root; FRI proximity proves `w`
is `δ`-close to the RS code, but a sampled symbol may be one of the `δn` **corrupted** positions
(errors, not erasures). To force a *unique reconstructable* codeword the scheme must guarantee
decoding to radius `δ`. The generic sampling term: a word that would render data unavailable must
disagree with any admissible codeword on `> δ` fraction, so per-sample **evasion** probability is
`(1−δ)` and

```
    bits_per_sample = −log₂(1 − δ),      samples for confidence λ:  q = ⌈λ / bits_per_sample⌉.
```

Larger guaranteed radius `δ` ⟹ more bits/sample ⟹ **fewer samples / smaller proofs**. The four
radii (agreement `1−δ = ρ + γ`, gap `γ`):

| radius | `δ` | agreement `1−δ` | who | status |
|---|---|---|---|---|
| **(a) unique decoding** | `(1−ρ)/2` | `(1+ρ)/2` | FRIDA 2024/248 | proven (below Johnson) |
| **(b) Johnson** | `1−√ρ` | `√ρ` (`γ_J=√ρ−ρ`) | 2026/1055 (MCA) | **proven** |
| **(c) our covered strip** | `1−ρ−γ*` | `ρ+γ*`, `γ*=(1+log₂n)/(2log₂p)` | *future* FRI-DAS | list size [THM]; soundness conditional (transfer OPEN for fold) |
| **(d) capacity** | `1−ρ` | `ρ` | conjectured; = KZG erasure limit | disproved at boundary (large fields) |

`(c)` is **past Johnson** and nonempty iff `γ* < γ_J`. Sanity check of the model at the deployed
anchor: KZG-DAS `ρ=1/2` gives `bits_per_sample = −log₂(ρ) = 1`, i.e. `q` samples → `2^(−q)` soundness —
exactly the standard danksharding "sample `q` cells" accounting `[VERIFIED: matches deployed DAS]`.

---

## 2. THE 31-BIT REVIVAL — exact (the core finding)

### 2.1 The exact domain ceiling, and why it peaks at `ρ=1/4`

31-bit strip nonempty ⟺ `γ*(n) < γ_J(ρ)` ⟺ `log₂n < 2 log₂p·(√ρ−ρ) − 1`. With BabyBear
`log₂p = 30.907` `[COMPUTED]`:

| `ρ` (extension) | `γ_J=√ρ−ρ` | `log₂ n_max` | **`n_max`** (31-bit strip nonempty iff `n ≤ n_max`) |
|---|---|---|---|
| **1/2 (2×, deployed)** | 0.2071 | 11.80 | **2¹¹** |
| **1/4 (4×)** | **0.2500** | 14.45 | **2¹⁴** ← ceiling peaks here (`γ_J` maximal at `ρ=1/4`) |
| 1/8 (8×) | 0.2286 | 13.13 | 2¹³ |
| 1/16 (16×) | 0.1875 | 10.59 | 2¹⁰ |

`γ_J = √ρ−ρ` is maximized at `ρ=1/4` (`d/dρ(√ρ−ρ)=0 ⟹ √ρ=½`), so **`ρ=1/4` is the optimal rate for
a 31-bit FRI-DAS to reach past Johnson** — both the widest strip and the largest tolerable domain.
`[THM-arithmetic]`

### 2.2 Per workload — domain is COUPLED to blob size (`n = k/ρ`); deployed 1D vs roadmap 2D

For a fixed message length `k`, redundancy and domain are linked: `n = k/ρ`, so more redundancy
(smaller `ρ`) means a *larger* domain, which fights the strip. Two anchors, 31-bit field — one
deployed, one roadmap:

**EIP-4844 1D-over-blob (`k=4096=2¹²`) — *deployed PeerDAS geometry*:**

| `ρ` | `n=k/ρ` | `γ*(31b)` | `γ_J` | 31-bit strip | `δ*` |
|---|---|---|---|---|---|
| **1/2 (deployed)** | 2¹³ | 0.2265 | 0.2071 | **empty** | — |
| 1/4 | 2¹⁴ | 0.2427 | 0.2500 | **NONEMPTY** w=0.0073 | 0.507 (+1.5%) |
| 1/8 | 2¹⁵ | 0.2588 | 0.2286 | empty | — |
| 1/16 | 2¹⁶ | 0.2750 | 0.1875 | empty | — |

**Future full-2D-danksharding COLUMN code (`k=256=2⁸`, short per-codeword domain — roadmap, not
deployed; the current 2D design is KZG):**

| `ρ` | `n=k/ρ` | `γ*(31b)` | `γ_J` | 31-bit strip | `δ*` |
|---|---|---|---|---|---|
| **1/2 (2×)** | 2⁹ | 0.1618 | 0.2071 | **NONEMPTY** w=0.0453 | 0.338 (+15.5%) |
| 1/4 | 2¹⁰ | 0.1780 | 0.2500 | **NONEMPTY** w=0.0720 | 0.572 (+14.4%) |
| 1/8 | 2¹¹ | 0.1941 | 0.2286 | **NONEMPTY** w=0.0344 | 0.681 (+5.3%) |
| 1/16 | 2¹² | 0.2103 | 0.1875 | empty | — |

*(A full-2D-danksharding matrix is `256 blobs × 4096 elements`, extended 2× each way to `512 × 8192`:
the **row** codeword is `k=4096, n=2¹³` (the 1D table above), the **column** codeword is `k=256,
n=2⁹`. The short codeword is the column.)*

**Readout.** With 1D-over-whole-blob — *the deployed PeerDAS geometry* — the 31-bit strip is **empty
at `ρ=1/2`** and only thinly revived at `ρ=1/4`. But **short per-codeword domains — the future-2D
danksharding COLUMN codes (`n=2⁹–2¹¹`), or any short-codeword FRI-DAS design — put the 31-bit field
inside a genuinely nonempty past-Johnson strip even at `ρ=1/2`** (`+15.5%` radius at `n=2⁹`). The
revival's size is set by the *per-codeword domain* (a design choice), not by the field turn the
industry is worried about. This is future/roadmap relevance, not a property of deploying PeerDAS.
`[MEASURED]`

### 2.3 Goldilocks for contrast — comfortably nonempty everywhere

Goldilocks (`log₂p=64`): `γ*(n)=(1+log₂n)/128 ∈ [0.109, 0.133]` for `n∈[2⁹,2¹⁶]` — **below every
`γ_J` at every rate**, so the strip is nonempty and wide at all DAS domains and rates (e.g. `ρ=1/2,
n=2¹³`: `δ*=0.391` vs `δ_J=0.293`). Field-gating in one line: **at DAS domains, Goldilocks-class
always has the strip; 31-bit has it only for short (`≤2¹¹` at `ρ=1/2`, `≤2¹⁴` at `ρ=1/4`)
codewords.** `[MEASURED]`

---

## 3. THE REPRICING TABLE — bits/sample and sample counts at the four radii

`bits/sample = −log₂(1−δ)`; `q = ⌈λ/bits_per_sample⌉`. `(a),(b),(d)` are field/`n`-independent;
`(c)` shown for both fields. `[MEASURED = computed, experiments/fri_das_repricing.py]`

**Deployed anchor `ρ=1/2`:**

```
 radius                      delta   1-delta  bits/samp | q@λ=20  q@λ=30  q@λ=50
 (a) unique decoding         0.2500   0.7500    0.4150  |    49      73     121
 (b) Johnson  [2026/1055]    0.2929   0.7071    0.5000  |    41      61     101
 (c) ours  BabyBear(31b)          -- strip empty at n>=2^12 (rho=1/2)  --  (empty)
 (c) ours  Goldilocks 2^13   0.3906   0.6094    0.7146  |    28      42      70
 (c) ours  Goldilocks 2^16   0.3672   0.6328    0.6601  |    31      46      76
 (d) capacity [conj = KZG]   0.5000   0.5000    1.0000  |    20      30      50
```

**`ρ=1/4` (where the 31-bit strip revives):**

```
 radius                      delta   1-delta  bits/samp | q@λ=20  q@λ=30  q@λ=50
 (a) unique decoding         0.3750   0.6250    0.6781  |    30      45      74
 (b) Johnson  [2026/1055]    0.5000   0.5000    1.0000  |    20      30      50
 (c) ours  BabyBear(31b) 2^13 0.5235  0.4765    1.0695  |    19      29      47   <- 31-bit, PAST JOHNSON
 (c) ours  Goldilocks   2^13 0.6406   0.3594    1.4764  |    14      21      34
 (d) capacity [conj = KZG]   0.7500   0.2500    2.0000  |    10      15      25
```

Reading the deployed `ρ=1/2` column: FRIDA (unique) needs **73 samples** for `λ=30`; 2026/1055
(Johnson) needs **61** (`−12`, 16% fewer — its "beyond unique decoding for free"); a Goldilocks
past-Johnson FRI-DAS would need **42** (a further 31% fewer, conditional). KZG-DAS sits at capacity:
**30**. The 31-bit `(c)` cell is empty at `ρ=1/2, n=2¹³` — the revival lives at `ρ=1/4` / short
codewords (§2.2).

---

## 4. FRIDA → 2026/1055 → ours: sample / proof-size reduction

Proof size `~` #Merkle paths `~` sample count (first order). Reduction `= 1 − bps_from/bps_to`.
`[MEASURED]`

| `ρ` | unique→Johnson (2026/1055, **proven**) | Johnson→ours (Goldi `n=2¹³`, **conditional**) | Johnson→ours (31-bit revival) |
|---|---|---|---|
| **1/2 (deployed)** | 17.0% fewer | 30.0% fewer | — (empty at `n≥2¹²`) |
| 1/4 | 32.2% fewer | 32.3% fewer | `n=2¹³`: 6.5% fewer |
| 1/8 | 44.7% fewer | 28.3% fewer | `n=2¹³`: 0.6% fewer |
| 1/16 | 54.4% fewer | 21.3% fewer | — |

- **unique→Johnson** is 2026/1055's **proven** gain (MCA, at Johnson) — the concrete "smaller
  commitments for free," 17–54% fewer samples/paths depending on rate. This is the honest realized
  DAS improvement our corpus does **not** need for; it is classical up-to-Johnson list decoding.
- **Johnson→ours** is the **conditional** past-Johnson frontier: a further 21–32% (Goldilocks) — or,
  on a 31-bit field, only 0.6–6.5% in the thin revival cells — **and only if** a past-Johnson FRI-DAS
  is built *and* the fold-line list→gap transfer is discharged (§0 rail 1). On short 2D-danksharding
  codewords the 31-bit figure is larger (up to ~10% at `n=2⁹`).

---

## 5. KZG-DAS reference point (off the FRI decoding-radius axis)

KZG per-cell binding ⟹ a present cell is a **true** evaluation ⟹ pure **erasure** decoding from any
`ρn` cells ⟹ it operates at the **capacity limit** (`bits/sample = log₂(1/ρ)`) with **no
decoding-radius tax**. The whole four-radius axis of §1 is the *transparent FRI-DAS* axis; **KZG-DAS
sits permanently at column (d)** and pays nothing for it — which is exactly why transparent DAS (FRIDA
line) has historically been more expensive, and why 2026/1055 (unique→Johnson) and a hypothetical
past-Johnson step (our strip) are the levers that close that gap without a trusted setup. `[DERIV +
VERIFIED source: EIP-7594 KZG cell proofs]`

| `ρ` | KZG-DAS bits/sample `=log₂(1/ρ)` | = our column |
|---|---|---|
| 1/2 | 1.0 | (d) |
| 1/4 | 2.0 | (d) |
| 1/8 | 3.0 | (d) |
| 1/16 | 4.0 | (d) |

---

## 6. THE FENCE — what is NOT claimed

1. **We do not claim any DAS scheme is insecure**, and we do not claim a past-Johnson FRI-DAS exists.
   2026/1055 reaches **Johnson**, MCA-proven; past-Johnson is an *unbuilt frontier* (`transformations_
   survey.md` §1 correction). Column (c) is a design target, not a deployed guarantee.
2. **Column (c) is doubly conditional, and its FRI-native shortcut is resolved-NEGATIVE** (§0 rail 1):
   needs a past-Johnson construction AND the list→proximity-gap transfer. The transfer is **not merely
   open** — for the worst-case FRI fold line it is resolved-NEGATIVE for FRI-native shortcuts: the
   worst-case fold generator escapes both [THM] escape sectors (low-degree, and the near-codeword/
   low-weight sector whose [THM] is *vacuous* here), leaving the conversion gated on the arithmetic
   **self-averaging** conjecture (`judge_open_attack_round.md` §2; `fri_deployment_benchmark.md` F1).
   DAS's FRI folding inherits this identically. What is *unconditionally* [THM] is the **list size**
   `Λ_max=Λ₀` in the strip, not the sampling-soundness conversion.
3. **The 31-bit revival (§2) is model-independent and robust; the sample counts (§3) are the generic
   term.** `γ*<γ_J` is pure `(n,p,ρ)` arithmetic. The `−log₂(1−δ)` sampling accounting is the
   standard DAS term (exact at capacity/erasure); the **paper-specific FRIDA/2026-1055 commitment-size
   constants are `[UNVERIFIED]`** (eprint PDFs 403 this session), so treat the §3 sample *counts* as
   the generic leading term, not a reproduction of either paper's exact cost model.
4. **`ρ` and `n` are coupled for a fixed codeword (`n=k/ρ`).** The decoupled scan (§2.1 ceilings) shows
   the envelope; the workload-faithful numbers (§2.2) honor `n=k/ρ` (deployed 1D `k=4096`; future-2D
   column `k=256`). Do not read a `(ρ,n)` cell that violates the architecture's `k`.
5. **Multiplicative-domain only.** This prices RS on `μ_n ⊂ 𝔽_p^×`. A FRI-DAS over Circle-M31 (the
   `f=2` twisted domain) or Binius-additive is outside this strip (`transformations_survey.md` §2;
   `circle_ecfft_domains.md`) — the circle covered-strip transfer is unwritten, the additive case is
   adversarially worse (BKR native).
6. **Reconstruction vs soundness.** The whole table prices the *soundness/sampling* layer of a
   transparent FRI-DAS. DAS **reconstruction** is below-unique-decoding MDS erasure interpolation
   (classical, no strip) — unchanged from `transformations_survey.md` §1.1.

---

## 7. TAG LEDGER

| claim | tag |
|---|---|
| four-radius sampling model; `bits/sample=−log₂(1−δ)`; matches deployed KZG-DAS at capacity (`q`→`2^(−q)` at `ρ=1/2`) | [DERIV + VERIFIED: deployed DAS accounting] |
| strip nonempty iff `γ*=(1+log₂n)/(2log₂p) < γ_J=√ρ−ρ` (post-correction formula) | [THM, `fri_deployment_benchmark.md`] |
| 31-bit domain ceiling `n_max=2^⌊2log₂p(√ρ−ρ)−1⌋`; peaks at `ρ=1/4` (`γ_J` maximal), `n_max=2¹⁴`; `ρ=1/2` gives `2¹¹` | [THM-arithmetic + MEASURED] |
| EIP-4844 1D blob (`k=4096`, `n=k/ρ`): 31-bit EMPTY at `ρ=1/2` (`n=2¹³`); thin revival at `ρ=1/4` (`n=2¹⁴`, w=0.0073, +1.5%) | [MEASURED] |
| future-2D-danksharding COLUMN code (`k=256`, `n=2⁹–2¹¹`, roadmap not deployed): 31-bit NONEMPTY even at `ρ=1/2` (`n=2⁹`, w=0.045, δ*=0.338 vs δ_J=0.293, +15.5%) | [MEASURED] |
| "deployed-track" corrected to "roadmap/future-2D": deploying PeerDAS is 1D `n=2¹³` (EMPTY); revival is a short-codeword design rule | [CORRECTED, judge B-1] |
| Goldilocks: strip nonempty & wide at all DAS domains/rates (`γ*∈[0.11,0.13]<γ_J`) | [MEASURED] |
| sample counts (a)/(b)/(c)/(d), both fields; unique→Johnson 17–54% fewer (2026/1055 proven); Johnson→ours 21–32% (Goldi, conditional) | [MEASURED] |
| FRIDA=unique (2024/248); 2026/1055=Johnson (MCA-proven); KZG-DAS=capacity/erasure (off-axis, per-cell binding) | [VERIFIED source: abstracts + EIP-7594] |
| column (c) doubly conditional: needs past-Johnson construction (unbuilt) AND fold-line list→gap transfer, which is resolved-NEGATIVE for FRI-native shortcuts (worst-case fold escapes both [THM] sectors; near-codeword [THM] vacuous) — gated on self-averaging | [GROUNDED corpus: `fri_deployment_benchmark.md` F1 + `judge_open_attack_round.md` §2] |
| paper-specific FRIDA/2026-1055 commitment-size cost formulas | [UNVERIFIED — eprint PDFs 403 this session] |

## 8. The one-line answer for the coordinator

**Yes — DAS's short-codeword regime revives the 31-bit strip (unconditional arithmetic), but its
relevance is ROADMAP/future-2D-danksharding, NOT deploying PeerDAS: at the future-2D COLUMN codes
(`k=256, n=2⁹–2¹¹`) the 31-bit field has a genuinely nonempty proved-past-Johnson strip even at
`ρ=1/2` (+15.5% radius at `n=2⁹`) — but deploying PeerDAS is 1D-over-blob (`n=2¹³`), which is EMPTY at
`ρ=1/2` and only thinly revived at `ρ=1/4` (`n=2¹⁴`). `ρ=1/4` is the optimal rate (`γ_J` peaks).
Goldilocks has the strip everywhere. Honest form = a design rule: short codewords buy a 31-bit FRI-DAS
a proved past-Johnson strip. All (c) numbers stay doubly conditional (past-Johnson construction
unbuilt; and the FRI-native soundness shortcut is resolved-NEGATIVE — gated on self-averaging); only
the revival's *existence* is unconditional.**
