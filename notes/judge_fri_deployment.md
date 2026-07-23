# JUDGE verdict — `fri_deployment_benchmark.md` + `experiments/fri_pricing_table.py`

*2026-07-23, adversarial judge (not the author). Charge: attack in both directions — overclaim
hunt (arithmetic, conditionality display, at-source citations, deployer-misread) and overcorrection
hunt (is the "empty at 31-bit" negative too strong; is the degree-stratified [THM] underweighted).
Re-ran the generator; independently rechecked the central arithmetic; recomputed the strip boundary
from the corpus's own statements; spot-checked citations at source. Ruthless by design.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

The quantitative spine is **correct and reproduces**: the Johnson-vs-capacity factor-2 per query is
exactly 2.00 at every rate; the +25 proved query-bits at ethSTARK proven params (s=104, ρ=1/4,
δ\*=0.578) is +25.4 on independent recompute; the strip is genuinely EMPTY at every 31-bit deployed
field for n≥2^16 at *every* rate. The two central at-source citations I spot-checked
(ethSTARK s=41-conj / s=104-proven @100b, ρ=1/4, ζ=20; the Plonky3 `config.rs` ethSTARK-conjecture
comment) both confirm verbatim. Tagging is thorough and the `[UNVERIFIED]` items (Stone/Stwo s,ζ)
are correctly quarantined out of the load-bearing conclusions.

The corrections are about **how much of the transfer is discharged for the deployment-relevant case**,
and about **conditionality display in the most-read sentences**. The note *repeatedly* books the FRI
fold-line half of the list→proximity-gap transfer into the unconditional `[THM]` sector, when a
general adversarial fold generator is high-degree (the obstruction / self-averaging sector) and the
note's OWN cited source (`cluster_count...degree_stratified.md` §8) says the fold sector is an *open*
target pending an unproven degree-capping descent. That single mischaracterization propagates to five
locations and inflates the note's headline deliverable ("actionable now" for ethSTARK/Goldilocks).
Nothing here is FATAL — the numbers and their *top-level* conditional tag survive — but the fold-line
framing must be reconciled to §8 before this is publication- or deployer-facing.

Overcorrection hunt: the "empty at 31-bit" negative is **NOT too strong**. I confirmed R2's own
in-phase requirement is itself a large-field condition that *also* fails at 31-bit (even a
descent-capped child-rate fold line d₂≈0.25n needs log₂p > 31.6 at n=2^20, above BabyBear's 30.9), so
the degree-stratified [THM] does not create any back-door contribution at 31-bit worst/realistic
sectors. If anything the note slightly *over*-weights R2 (F1), the opposite of swallowing it.

---

## FINDINGS

### F1 — MAJOR — the FRI fold-line transfer is booked as `[THM]`/discharged, contradicting the note's own source
The (c) bits rest on the list→proximity-gap transfer. The note states five times that the
degree-stratified cluster [THM] (R2) discharges that transfer for **fold-native** generator lines:
§0 takeaway 3 (line 56, "discharges it for low-degree/fold-native generator lines"), R2 table row
(line 66, "incl. FRI folding lines"), §5.5 (line 229-230, "whose low-degree/fold-native line half is
[THM]"), §6 fence pt 3 (line 246, "fold-native line sector (R2)"), ledger (line 268, "…/fold lines").
But R2's own source, `cluster_count_covered_cells_degree_stratified.md` §8 (line 284), says the
opposite: the fold sector lands in the [THM] sector **only IF** an unproven descent caps `deg r_o` at
child rate — "a strictly easier, FRI-native target worth pursuing." For a *general adversarial*
δ-far word, the fold generator `f_o` has degree ≈ n/2 ≫ t, i.e. it sits in the **high-degree
obstruction = self-averaging** sector, not the [THM] sector. So the note assigns the
deployment-relevant fold case to the *proved* half of the transfer when it is exactly the *open* half.
This is what makes the ethSTARK/Goldilocks deliverable read as "nearly unconditional for what FRI
needs" when the FRI-needed piece is the still-conjectural one.
**Fix:** everywhere above, restrict R2's unconditional [THM] to *low-degree / scalar / near-codeword
generator* lines, and state that FRI fold lines are covered **only under the open child-rate
degree-capping descent (the e₂-dial)** — i.e. move "fold" from the [THM] half to the conjectural half,
matching §8 and §6-fence. R2's one-liner "incl. FRI folding lines" must become "fold lines only via
the still-open descent."

### F2 — MINOR — the front-loaded verdict omits the conditional-on-transfer caveat it carries everywhere else
The §0 bold verdict (lines 21-29) says our theorem is "a *proved* radius past Johnson, recovering
part of the missing factor-2" with no transfer caveat. "Recovering the factor-2" is a *soundness-bits*
statement (not the list-radius statement), and it is conditional on the list→gap transfer — a caveat
the note otherwise states at essentially every appearance of the (c) number (§0.3, §3, §4, §5.5,
§6.3, ledger 281). The single most-read sentence is the one place the caveat is dropped.
**Fix:** append "(the soundness-bits recovery being conditional on the list→proximity-gap transfer)"
to the headline verdict.

### F3 — MINOR — §5.3 / §0.3 can be misread as a deploy-today recommendation
§5.3 (lines 209-215): "Place the proximity parameter at δ\* … prove the same target with 26 fewer
queries … no conjecture consumed — *once the transfer is discharged*"; §0.3 (line 53): "for one live
system … **actionable now** — conditionally." The hedges are present, but "actionable now" +
"no conjecture consumed" in the same breath as a concrete query-saving recommendation invites a
deployer to move past Johnson today. Given F1 (the worst-case fold transfer is open), moving to δ\* on
the strength of R1's list bound alone is **not** proved-sound today.
**Fix:** state plainly that this is **not yet deployable** — the radius-δ\* recommendation rests on an
OPEN lemma for the worst-case (high-degree) fold line, so "no conjecture consumed" holds only *after*
the transfer is discharged; until then a deployer at δ\* is relying on an unproved proximity-gap
statement, not on a theorem.

### F4 — MINOR — strip-boundary phrasing is looser than the arithmetic
(i) "log₂p ≳ 60" (lines 45-46, 184) is specifically the **n=2^24, ρ=1/2** threshold (recomputed:
60.36). At n=2^20 ρ=1/2 it is 50.7; at ρ=1/4 it is 42.0. The binary conclusion (61/64 clear it, 31
fails) is unaffected, but the "≳60" is the conservative large-domain/ρ=1/2 end, not a universal
constant — and ethSTARK-p (61) clears the n=2^24 ρ=1/2 bar by only 0.6 bits (strip (0.205,0.207),
razor-thin, as the generator's own output shows). (ii) "31-bit adds nothing … at every n≥2^16" is
correct as scoped, but the blanket "adds nothing to RISC Zero" (which runs **ρ=1/4**) elides that at
ρ=1/4 the 31-bit strip is nonempty (though negligibly thin) for n ≲ 2^14 — recompute: at n=2^14 ρ=1/4,
γ\*=0.243<γ_J=0.25, strip width 0.007.
**Fix:** state the threshold is (ρ,n)-dependent and give the n=2^20/n=2^24 values; qualify the RISC
Zero row with "at the representative n=2^20 (empty for all n≥2^16; a vanishingly thin strip exists only
at ρ=1/4, n≲2^14)."

### F5 — NIT — "recovers ~25–30% of the factor-2" overstates the top of the range
Recompute of the recovery fraction (ours−proven)/(cap−proven) over ρ: max is **27.2%** (Goldilocks,
ρ≈1/3–1/4) and **24.4%** (ethSTARK-p); at the most common ρ=1/2 it is only **18.1%** (Goldi) /
**14.6%** (eth); it *falls* to ~5–7% at ρ=1/16. The "30%" upper end is never achieved.
**Fix:** change "~25–30%" to "~15–27% depending on rate (≈18% at ρ=1/2, peaking ≈27% near ρ=1/4)."
§4's Goldilocks row already correctly cites the ρ=1/2 figure via the b/q numbers; only the §0.3 range
is loose.

### F6 — NIT (in the note's favor) — the note under-explains WHY R2 doesn't rescue 31-bit
R2 carries unconditional carve-outs (scalar → 1/|𝔽|, near-codeword → 0) that hold at any field size,
and its low-degree sector needs the augmented code in-phase. I verified this in-phase condition is
itself field-gated and empty at 31-bit for every non-degenerate generator-degree band (even the
descent-capped fold d₂≈0.25n needs log₂p>31.6 > 30.9). The note leaves this implicit; stating it would
*strengthen* the negative (R2, not just R1, is empty at 31-bit worst/realistic sectors) and pre-empt
the "but you have an unconditional degree-stratified theorem" objection.
**Fix (optional):** one sentence in §4/§6 noting R2's low-degree sector is also large-field-gated and
contributes only the degenerate scalar/near-codeword sectors at 31-bit.

---

## RE-CHECK LOG (arithmetic I reran independently)

| check | note's claim | my recompute | verdict |
|---|---|---|---|
| generator runs | table in §3 | `python3 experiments/fri_pricing_table.py` reproduces §3 verbatim | PASS |
| factor-2 per query | (b)/(a)=2.00 at every rate | -log₂ρ / -log₂√ρ = 2.0000 at ρ∈{1/2,1/4,1/8,1/16} | PASS |
| ethSTARK proven +bits | +25 at s=104, δ\*=0.578 | γ\*=0.17213, δ\*=0.57787, b/q_ours=1.24424; (c)=149.40, (a)=124.00, Δ=**+25.40** | PASS |
| δ\* past Johnson | 0.578 > 0.5 | δ_J=1−√0.25=0.500 < 0.578 < δ_cap=0.75 | PASS |
| 31-bit emptiness | empty ∀ 31-bit field, n≥2^16 | at best rate ρ=1/4 (γ_J=0.25 max), n=2^16 gives γ\*=0.275>0.25 → EMPTY ∀ρ,∀field | PASS |
| 31-bit small-n | (implicit "adds nothing") | NONEMPTY at ρ=1/4, n≤2^14 (γ\*=0.243<0.25); thin. Note scoped to n≥2^16, so OK, but see F4 | PASS w/ F4 |
| "≳60 bits" threshold | log₂p ≳ 60 at deployed n | n=2^24 ρ=1/2: 60.36; n=2^20 ρ=1/2: 50.70; n=2^20 ρ=1/4: 42.00 → "≳60" is the conservative end | PASS w/ F4 |
| Goldilocks strip | (0.164,0.207) @ n=2^20 ρ=1/2 | γ\*=21/128=0.16406, γ_J=0.20711 | PASS |
| recovery fraction | ~25–30% | max 27.2% (Goldi)/24.4% (eth); 18.1%/14.6% at ρ=1/2; never 30% | FAIL → F5 |
| R4 saturation boundary | γ_sat=1/31=0.032258 @ q=2^31,μ=1/2 | H(1/2)/log₂(2^31)=1/31=0.0322581 | PASS |
| R2 in-phase @ 31-bit | (implied empty via strip) | child-rate fold d₂=0.25n needs log₂p>31.6 @ n=2^20 > 30.9 → R2 also empty at 31-bit | PASS (reinforces negative) |

## CITATIONS SPOT-CHECKED AT SOURCE

- **Plonky3 `fri/src/config.rs`** — CONFIRMED verbatim: `conjectured_soundness_bits()` returns
  "soundness bits … based on the ethSTARK conjecture" = `log_blowup * num_queries +
  query_proof_of_work_bits`. (Struct also has `log_final_poly_len`, `max_log_arity`, `mmcs` — the
  note's "…" covers these.) `[VERIFIED src]` upheld.
- **ethSTARK 2021/582** — CONFIRMED: conjectured **s=41** vs proven **s=104** @ 100-bit, ρ=1/4,
  grinding ζ=20, ratio ≈2.5× (commit-phase + Johnson (1+1/2m) correction on top of the asymptotic 2×).
  Corroborated at source both by the ethSTARK table and by the independent SoK survey eprint 2026/1367.
  The note's "factor-2 (plus commit-phase)" (line 87) honestly accounts for 104≠2×41. `[VERIFIED src]`
  upheld. (Conjectured s=31@80b / s=55@128b are consistent with the note's own eq.19
  λ=ζ+R·s−1: 81/101/129 → 80/100/128.)
- `[UNVERIFIED]` quarantine — CONFIRMED honest: Stone/Stwo s,ζ are tagged `[UNVERIFIED]` and feed no
  (c)-column conclusion; Stwo is N/A(circle). The load-bearing (c) numbers are ethSTARK-p and
  Goldilocks only.
