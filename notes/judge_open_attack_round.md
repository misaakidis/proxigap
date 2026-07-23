# JUDGE — open-attack round: descent-negative / DAS-repricing / ethSTARK-calibration

*2026-07-23, adversarial judge (not the author of any target). Charge: adjudicate three sibling
deliverables from the open-attack round, ruthless in both directions (overclaim AND
overcorrection). Re-ran all three scripts; independently rechecked headline arithmetic; read the
degree-stratified sector definitions and the Lean carve-outs at source. No target file modified;
no commit. Attack plan as issued (attacks 1–5). The single load-bearing question — attack 2, does
the near-codeword route reopen the fold sector — is answered first.*

---

## 0. VERDICTS (front-loaded)

| deliverable | verdict |
|---|---|
| **A.** `descent_e2_dial_attempt.md` + `descent_e2_validation.py` (the NEGATIVE) | **SOUND-WITH-CORRECTIONS** — conclusion correct and machine-checked; the negative is *incomplete* (one [THM] escape sector not explicitly dispatched) and its headline "duality" is mis-worded. The corrections **strengthen** the negative; they do **not** reopen the fold sector. |
| **B.** `fri_das_repricing.md` + `fri_das_repricing.py` | **SOUND-WITH-CORRECTIONS** — every number reproduces and the strip is applied inside its proved hypotheses, but the "**deployed-track**" framing overstates status (the k=256 short codeword is *future* full-2D-danksharding, not deploying PeerDAS, and is the danksharding **column**, mislabeled "row"). |
| **C.** `ethstark_absolute_bits.md` + `ethstark_calibration.py` | **SOUND** — the eq.(10) reproduction is honest (formula + ethSTARK's own constants → 80.43/99.87/127.87, not fitted; conjectured-mode 31/41/55 exact), every Stage-2 number reproduces, and the OPEN fold-transfer conditionality rides every headline. One LOW wording nit ("clears") + the shared terminology refinement. |

**ATTACK-2 ADJUDICATION (the headline): the near-codeword route does NOT reopen the fold sector.**
The fold generator `r_o = c_o + e_o` **is** a near-codeword of the child code `C_{i+1}`
(`v = c_o ∈ C_{i+1}`, error set `E = supp(e_o)`), so the degree-stratified theorem's near-codeword
carve-out (`LineDecoding.mcaBadFracProx_eq_zero_of_near_codeword`) **formally applies** — but it is a
**two-radius** statement that gives `ε_mca = 0` only at **proximity loss `w/n = wt(e_o)/n`**
(Lean line 1039: `hloss : (1−δ_int)·n ≤ (1−δ_fld)·n − |E|`). For any soundness-relevant (folding-
vulnerable) fold line the odd error is a **constant fraction**, `wt(e_o)/n_{i+1} ≈ 2δ*` (measured
`0.44–0.50` at `δ*=0.30`, C3), so the carve-out concludes soundness only for words that are
`(δ* + wt(e_o)/n)`-far — i.e. **`≈ 3δ*`-far**, which **exceeds the RS covering radius `1−ρ`**
(computed: `1.01 > 0.5` at DAS `δ*=0.338`; `1.68 > 0.75` at ethSTARK `δ*=0.561`; still vacuous at
the measured `0.5` loss). **No such word exists**: the near-codeword [THM] holds for the fold line
but its hypothesis is unsatisfiable — it is *vacuous*, not useful. The near-codeword (low-weight)
sector fails on exactly the worst-case instances, for the **weight**-analogue of the reason the
low-degree sector fails. The worst-case fold line remains OPEN; **all three notes' conditionality
statements stand unchanged.**

---

## 1. RE-RUN LOG (attack 1 — independent arithmetic recheck)

All three scripts run clean on stdlib `python3`; every headline number reproduces. Independent
re-derivations (separate one-liners, not the scripts) agree.

| quantity | note claims | script | independent recheck | ok |
|---|---|---|---|---|
| `deg r_o` at `n=16/32/64` | `n₂−1 = 7/15/31` | `7/15/31` | `= N2−1` structurally (full-degree interpolant of a nonzero non-antipodal word) | ✓ |
| peel identity `Fold(c+e)=Fold(c)+(e_e+γe_o)` | HOLDS; `Fold(c)∈C_{i+1}`; `wt(fold)≤wt(e)` | HOLDS at every cell | linearity of decimation | ✓ |
| DAS ceiling `n_max=2^⌊2log₂p·(√ρ−ρ)−1⌋` | `2¹¹/2¹⁴/2¹³/2¹⁰` (ρ=½,¼,⅛,1/16) | `11.80→2¹¹, 14.45→2¹⁴, 13.13→2¹³, 10.59→2¹⁰` | rearrange `γ*<γ_J`; boundaries non-integer ⇒ `⌊·⌋` exact | ✓ |
| DAS `+15.5%` radius at `n=2⁹,ρ=½` | `δ*=0.338, δ_J=0.293, +15.5%` | `0.3382 / 0.2929 / 15.5%` | `(0.3382−0.2929)/0.2929=0.1547` | ✓ |
| ethSTARK per-query | `0.778 → 1.189 b/q` | `0.7776 / 1.1893` | `−log₂0.5833=0.7776`, `−log₂0.4385=1.1893` | ✓ |
| ethSTARK Stage-1 gate | `λ=80.43/99.87/127.87` | same | `min(122, 20+79·0.7776)−1=80.43` etc. | ✓ |
| ethSTARK queries saved | `79→57 / 104→74 / 140→97` | `57/74/97` | min-`s` clearing target under substituted `b/q` | ✓ |
| ethSTARK bits @ fixed `s` | `+26/+37/+52` pure; `+21.1` capped @100b | `+26.4/+36.7/+51.5`; `+21.1` | `79·0.4117−6.13=26.4`; ceiling `122` | ✓ |
| conjectured-mode cross-check | `s=31/41/55` exact | — | `⌈(tgt−20)/2⌉ ⇒ 31/41/55` **exact** | ✓ |

**Note (LOW, C):** Stage-1 §0 says "each published `s` **clears** its target." Only `s=79`
strictly clears (`80.43>80`); `s=104→99.87` and `s=140→127.87` fall **~0.13 bit short** — the strict
minimal clearing count is `105`/`141` (the script's own `min s` column shows this). The note's §2
table and §5.3 fence *do* state this correctly ("`±1 query, not bit-exact`"), so it is a §0 wording
slip, not a dishonest reproduction. Fix §0: "reproduces to within 0.15 bit (`s=104/140` sit ~0.13
below, needing `s+1` to strictly clear)."

---

## 2. ATTACK 2 (A-specific) — full adjudication: the near-codeword / low-WEIGHT route

### 2.1 What I checked at source
Read the degree-stratified sector definitions (`cluster_count_covered_cells_degree_stratified.md`
§0, §2.3, §4, §6) and the Lean carve-outs (`Proxigap/LineDecoding.lean`):
`mcaBadFrac_le_of_scalar` (L455), `mca_pairAgree_of_near_codeword` (L994),
`mcaBadFracProx` (L1019), `mcaBadFracProx_eq_zero_of_near_codeword` (L1036). The three [THM] escape
sectors are **scalar**, **near-codeword generator**, and **low-degree (`d₂<t`)**
(`fri_deployment_benchmark.md` R1/F1 lists the same three).

### 2.2 The fold generator IS a near-codeword — the author's dichotomy is on the wrong coordinate
The peel identity gives `r_o = c_o + e_o` with `c_o ∈ C_{i+1}` a genuine child codeword and
`e_o` the odd error. So `r_o` **agrees with the codeword `c_o` off `E = supp(e_o)`** — this is
exactly the hypothesis of `mcaBadFracProx_eq_zero_of_near_codeword` (`hv : v∈C`, `he : f₂=v off E`).
The near-codeword carve-out therefore **applies to the fold line**, independent of `deg r_o`.

The descent note's dichotomy (C5) splits on **`deg e_o`**: "`deg e_o` high ⇒ obstruction;
`deg e_o ~0` ⇒ scalar." But the carve-out splits on **`wt(e_o)`**, a *different* coordinate. A
single differing fibre gives `wt(e_o)=1` (near-codeword, proximity loss `1/n`) yet
`deg e_o = n_{i+1}−1` (high). So there exist **high-degree, low-weight** fold errors that the
low-degree sector misses but the near-codeword sector catches. The note's blanket "high `deg e_o`
⇒ obstruction" **over-claims**: it silently swallows the near-codeword sub-sector.

### 2.3 …but the carve-out is VACUOUS on the worst case — so the sector does not reopen
The carve-out is two-radius (proximity loss `w/n`). Reading it as a soundness statement: it proves
`ε_mca=0` for words that are `(δ* + wt(e_o)/n)`-far from `C_i`. For it to be **non-vacuous** the
required far-radius must not exceed the RS covering radius `1−ρ` (no word is farther), i.e.
`wt(e_o)/n ≤ (1−ρ)−δ* = γ` — the proximity **gap** (`≈0.16–0.21`). But the soundness-relevant
worst case (a genuinely folding-vulnerable `δ*`-far word) has `wt(e_o)/n ≈ 2δ* ≈ 0.5–0.7 ≫ γ`
(bounded by `wt(e)/n_{i+1}=2δ*`; measured `0.44–0.50` in C3). Computed:

```
 DAS   δ*=0.338, 1−ρ=0.500:  need f (0.84–1.01)-far  >  0.500  → VACUOUS (no such f)
 ethS  δ*=0.561, 1−ρ=0.750:  need f (1.06–1.68)-far  >  0.750  → VACUOUS (no such f)
```

So the near-codeword [THM] sector covers **only** fold lines with `wt(e_o)=o(n)` (or small
constant) — and those are precisely the instances where the γ-independent even part `e_e`
dominates the folded error, so the fold provably *cannot* bring a far word close (they were never
the obstruction). The worst case (`wt(e_o)=Θ(n)`) is **high in both dual coordinates** — high
degree AND high weight — so it evades **both** the low-degree and the near-codeword [THM] sectors.
That is the correct, complete statement of the obstruction, and it is what the corpus's F1
correction already asserts ("FRI fold lines are the still-OPEN high-degree half").

### 2.4 Verdict on attack 2
**Does NOT reopen the fold sector.** The author refuted the low-degree route and reached the right
conclusion, but (i) never explicitly dispatched the **non-recursive near-codeword carve-out** —
§2.4's "close branch" routes `r_o`-near-`C_{i+1}` to *recursion* (`fold_descent_contraction.md`),
missing the direct `mcaBadFracProx` [THM] and the reason it is vacuous; and (ii) framed the
obstruction as a **low-DEGREE / low-WEIGHT duality in which the adversary "lives in low weight"** —
which is imprecise: the FRI error is `δ*`-far, i.e. weight `≥ δ*n` (a *constant fraction*, up to
`0.56n > n/2` for ethSTARK — **not** low/sparse), and "full-degree interpolant" holds for *any*
nonzero non-antipodal error, not because of low weight. See §2.5 for the exact fixes.

### 2.5 FINDINGS (A)

- **A-1 (MEDIUM, completeness).** Add the explicit near-codeword-carve-out dispatch: `r_o = c_o+e_o`
  is a near-codeword generator (`E=supp(e_o)`); `mcaBadFracProx_eq_zero_of_near_codeword` gives cost
  0 only at proximity loss `wt(e_o)/n`; for the worst-case fold line `wt(e_o)/n ≈ 2δ* ≫ γ`, so the
  required far-radius `δ*+wt(e_o)/n > 1−ρ` (RS covering radius) and **no word satisfies the
  hypothesis — the [THM] is vacuous.** This closes the one enumeration gap and makes the negative
  airtight. *Fix location:* new bullet in §0's escape-branch list and a line in §2.4.
- **A-2 (MEDIUM, framing).** Restate the "duality." The two **[THM] escape sectors** are low-degree
  and low-weight (near-codeword); the worst-case fold error `e_o` is high in **both** — that is why
  neither catches it. Drop "the FRI adversary lives in low weight / sparse errors soundness must
  catch" (the error is a constant fraction `δ*n`, not sparse). The corrected sentence *strengthens*
  the result: the obstruction is a genuine two-coordinate escape, not a degree accident.
- **A-3 (LOW, C5 dichotomy).** C5's "`deg e_o` high ⇒ obstruction" should read "`wt(e_o)` a constant
  fraction ⇒ obstruction (and this forces `deg e_o` high, but the converse fails — high-degree
  low-weight fold errors are covered by the near-codeword sector)." The antipodal `e_o≡0` scalar
  branch is unaffected and correct.

*Backbone that is SOUND (do not touch):* the fold-peel identity [THM, exact in C2], `deg r_o=n₂−1`
[MEASURED, both primes], `Fold_γ(c)∈C_{i+1}`, `wt(folded)≤wt(e)`, and the C4 vacuity of the
degree-stratified bound for the fold line. These are correct and machine-checked.

---

## 3. ATTACK 3 (B-specific) — is the k=256 "2D-danksharding row" workload real / deployed?

### 3.1 At-source finding (ethereum.org / a16z / PeerDAS spec)
- **Deploying now = PeerDAS (EIP-7594, Fusaka) = 1D.** "Blobs are extended using a **one-dimensional**
  erasure coding extension"; a blob is `4096 → 8192` field elements (`n=2¹³`, `k=4096`); a PeerDAS
  "**column** is a cross-section across all blobs," a *sampling grouping*, **not a separate RS
  codeword**. So the only RS codeword length in the **deployed** system is `n=2¹³` — exactly the
  note's own "1D-over-blob → 31-bit strip **EMPTY** at ρ=½" row. **The note is right that the
  deployed case is empty.**
- **The k=256 short codeword is FUTURE full-2D-danksharding.** Original matrix `256 × 4096`
  (256 blobs × 4096 elements), extended `2×` each way to `512 × 8192`. Row codeword = `k=4096, n=2¹³`;
  **column codeword = `k=256, n=512 = 2⁹`.** So a `k=256, n=2⁹` RS codeword **does exist** in the 2D
  design — the note's arithmetic anchor is real — **but it is the danksharding COLUMN**, and full 2D
  danksharding is a **roadmap** item (KZG-based), not deployed.

### 3.2 Consequence
The revival's *arithmetic* is correct (§1) and applied **inside** the strip theorem's proved
hypotheses (verified: BabyBear has 2-adicity 27 so `p≡1 mod 2⁹`; `n=2⁹` gives `γ*=0.162<γ_J=0.207`;
the in-phase field condition `log₂p > (1/2γ)(1+log₂K)` needs `>30.72` at the strip edge and BabyBear
supplies `30.91` — **satisfiable throughout the strip**, so the LIST-SIZE [THM] is on-hypothesis).
What is overstated is **status**: the note calls this "the one **deployed-track** application"
(§0, §8). It is a **future-2D / hypothetical-FRI-DAS** anchor stacked on three conditionals the note
mostly flags (past-Johnson construction unbuilt; list→gap transfer OPEN; KZG≠FRI) plus one it does
**not** flag — the **workload itself is not deployed** (deploying PeerDAS is 1D, `n=2¹³`, empty).

### 3.3 FINDINGS (B)

- **B-1 (MEDIUM-HIGH, status framing).** Replace "**deployed-track**" (§0 verdict, §8) with
  "**roadmap / future full-2D-danksharding**." State plainly: deploying PeerDAS is 1D (`n=2¹³`,
  31-bit strip **empty**); the nonempty 31-bit strip needs the future 2D scheme's short **column**
  codewords AND a (non-existent) past-Johnson **FRI**-DAS replacing KZG. The revival's *existence*
  is unconditional arithmetic; its *deployment relevance* is future-conditional.
- **B-2 (LOW-MEDIUM, labeling).** The `k=256, n=2⁹` codeword is the danksharding **column**
  (`256 blobs → 512`), not the "row" (rows are `k=4096, n=2¹³`) — standard convention is
  blob = row = length 4096 (a16z, PeerDAS spec). Relabel "2D danksharding **row**" → "column" (or
  "short cross-codeword"). Dimensional substance survives; only the word "row" is wrong.
- **B-OK (no change):** the strip formula is **not** applied outside its hypotheses at `n=2⁹`
  (field/domain/in-phase all satisfied); `n_max` ceiling, `+15.5%`, all sample counts, ρ=¼ optimality
  (`γ_J` peaks at ρ=¼), and the four-radius model (matching deployed KZG-DAS `q→2^{−q}` at capacity)
  are correct and reproduced.

---

## 4. ATTACK 4 (C-specific) — is the eq.(10) reproduction honest?

**Yes, honest (not a fitted reconstruction).** `lambda_proven(s,e)=min(−log₂ε₀, ζ − s·log₂α_J)−1`
uses ethSTARK's **published** constants — `α_J=√ρ(1+1/2m)=0.5833` (ρ=¼, m=3), `ζ=20`, `−log₂ε₀=122@e=3`
(eq.21) — with **no free parameter tuned to hit 79/104/140**. Feeding the published `s` yields
`80.43/99.87/127.87` as a genuine prediction; `s−1` falls below; the strict min-`s` sits within ±1.
Two independent corroborations that the *parameters* are ethSTARK's real ones (so the reproduction
is not circular): (i) the **conjectured**-mode formula `λ=ζ+Rs−1` reproduces `s=31/41/55` at
80/100/128 **exactly** (verified: `⌈(tgt−20)/2⌉`); (ii) commit terms `−log₂≈133/138 ≫` target,
non-binding as the paper states. **`δ*=0.5615` uses `n=2²²=|D|`** (`γ*=(1+22)/122=0.18852`), the
saturation reading is correct (`100b/e=3`: query term `137.5 > ε₀`-ceiling `122` ⇒ realized `+21.1`
vs pure `+36.7`), and every Stage-2 line is tagged `OPEN` (fold transfer). This is the cleanest of
the three deliverables.

### 4.1 FINDINGS (C)
- **C-1 (LOW):** the §0 "clears" wording (see §1 note) — 2 of 3 fall ~0.13 bit short; reword to
  "reproduces to `<0.15 bit / ±1 query`," matching the note's own §2/§5.3.
- **C-2 (LOW, inherited):** apply the A-2 terminology refinement — §0/§3/§4 say the OPEN case is the
  "high-**degree** fold line"; the precise open case is the "high-**weight-odd-part** / folding-
  vulnerable fold line" (high degree is necessary but not sufficient; low-weight high-degree fold
  lines are covered by the near-codeword sector, §2.2). Status unchanged; wording only.
- **C-dependency:** I did **not** re-fetch the ethSTARK PDF (the mirror is cited in-note; the eprint
  was 403 for the sibling DAS agent). The conjectured-mode exact match + the internal consistency
  make the published-triple citation credible, but the `s=79/104/140` values themselves rest on the
  note's at-source claim, not on my independent re-fetch. Flagged, not charged.

---

## 5. ATTACK 5 — cross-deliverable consistency

**All three carry the SAME conditionality, and it is correct:** *list size `Λ_max=Λ₀` at `δ*` is
[THM]; the list→proximity-gap (soundness) transfer is OPEN for the worst-case FRI fold line.*
- A: "`(c)` stays conditional on self-averaging … the fold sector is the same self-averaging object."
- B: rail 1 — "list→proximity-gap transfer … OPEN for the worst-case FRI fold line. DAS's FRI folding
  inherits this identically."
- C: §0/§4 — "OPEN for the worst-case (high-degree) FRI fold line … today's honest proved radius is
  Johnson `δ_J`."
All three trace to `fri_deployment_benchmark.md` **F1** (the prior correction that fold lines are the
OPEN high-degree half). **No drift.** Both B and C explicitly name near-codeword as a *[THM]* sector
and still hold the fold line OPEN — consistent with §2's adjudication.

**Effect of attack 2 on the conditionality (as instructed, stated exactly):** attack 2 does **not**
reopen the fold sector, so **no conditionality statement weakens.** The only cross-cutting change is
**terminological**: everywhere the open case is called the "**high-degree** fold line," it should be
the "**high-weight-odd-part / folding-vulnerable** fold line" — because the near-codeword ([THM])
sector *does* cover high-degree fold lines whose `e_o` is low-weight; what it cannot cover, and what
stays OPEN, is `wt(e_o)=Θ(n)`. This sharpens (does not overturn) A/B/C. Had the carve-out been
non-vacuous (it is not — §2.3), every "OPEN" would have had to flip to "[THM] for the near-codeword
sub-sector," shrinking the open set to `wt(e_o)/n > γ` lines; since even that boundary sits above the
covering radius for deployed `(ρ,δ*)`, the practical open set is unchanged.

---

## 6. Summary of required edits (by severity)

| # | deliverable | severity | fix |
|---|---|---|---|
| A-1 | descent | MEDIUM | add explicit near-codeword-carve-out dispatch (vacuous at `wt(e_o)/n≈2δ*>γ`; far-radius `>1−ρ`) |
| A-2 | descent | MEDIUM | restate "duality": two [THM] sectors = low-degree + low-weight; worst-case `e_o` high in both; drop "adversary lives in low weight/sparse" |
| A-3 | descent | LOW | C5 dichotomy on `wt(e_o)` not `deg e_o` |
| B-1 | DAS | MED-HIGH | "deployed-track" → "roadmap / future 2D danksharding"; deploying PeerDAS is 1D `n=2¹³` (empty) |
| B-2 | DAS | LOW-MED | "2D danksharding **row** k=256" → **column** (rows are `k=4096, n=2¹³`) |
| C-1 | ethSTARK | LOW | §0 "clears" → "reproduces to `<0.15 bit / ±1 query`" |
| C-2 | ethSTARK | LOW | "high-degree fold line" → "high-weight-odd-part fold line" (shared with A-2) |

None of these changes any VERDICT status, any headline number, or any soundness conclusion. A and B
are SOUND-WITH-CORRECTIONS (conclusions intact, framing/enumeration fixes); C is SOUND. The negative
(A) is, after A-1/A-2, a *stronger* and complete result: the deployed FRI fold line escapes both
[THM] sectors of the degree-stratified theorem, and the residue is the campaign's one factor `log n`
(arithmetic self-averaging) — unchanged, now airtight.
