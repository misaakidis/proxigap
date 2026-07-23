# Adversarial review — the two public HTML explainers (`stark_primer.html`, `third_radius.html`)

*2026-07-23, adversarial technical reviewer. Charge: find TECHNICAL ERRORS in two user-facing
pedagogical explainers, distinguishing (a) deliberate LABELED simplification (fine) from (b) a
claim that is WRONG or misleading to a reader (a finding). Ground truth: `fri_deployment_benchmark.md`,
`methods_comparison_table.md`, `ethstark_absolute_bits.md`, `benchmark_section_draft.md`,
`RESEARCH_METHODOLOGY.md` (§2–§6: tagging, pun guard), `rust/README.md`. Every live formula was
recomputed. No HTML edited; no commit.*

---

## VERDICTS (front-loaded)

- **`stark_primer.html` — SOUND-WITH-CORRECTIONS.** The pipeline, the reduction chain, the fold
  formula, Merkle/Fiat–Shamir, the bits equation, and the live calculator are all correct and
  corpus-consistent (default 1/8 · 32q → 96 bits reproduces `rust/README.md`). Two genuine but
  low-severity errors: one PUN-GUARD slip on *where security comes from* (P1), and one "proved"
  overreach on the δ\* soundness gain (P2). Leading-order query story and the DEEP omission are
  acceptable, explicitly-labeled simplifications.

- **`third_radius.html` — SOUND-WITH-CORRECTIONS.** Every live number reproduces the committed
  corpus's **clean-baseline** tables exactly (recomputed below); all preset outcomes are correct
  (RISC Zero EMPTY, DAS column NONEMPTY, ethSTARK/Goldilocks NONEMPTY); the empty logic
  `γ*≥γ_J ⟺ δ*≤δ_J` is correct; the conditionality (list-size [THM] vs soundness gated on
  self-averaging) is handled carefully and honestly. Two low-severity issues: a provenance
  over-claim in the footer (R1) and a "factor of two" illustration that is really 2.54× (R2, and
  corpus-faithful).

**Neither artifact is UNSOUND for public consumption. No FATAL or MAJOR findings.** No reader is
told a deployed system is broken; no bits-math is wrong; the fence ("disproved at the boundary",
"not deployable today") is respected in both.

---

## Numeric verification (recomputed from corpus formulas)

`γ*=(1+log₂n)/(2log₂p)`, `γ_J=√ρ−ρ`, empty iff `γ*≥γ_J`, `δ*=1−ρ−γ*`, bits/q `=−log₂(1−δ)`.

| preset | ρ | log₂p | log₂n | γ* | γ_J | outcome | δ* | bits/q δ* | recovery |
|---|---|---|---|---|---|---|---|---|---|
| Goldilocks default | 1/2 | 64 | 20 | 0.164 | 0.207 | NONEMPTY | 0.336 | 0.591 | 18% |
| RISC Zero | 1/4 | 31 | 20 | 0.339 | 0.250 | **EMPTY** | — | — | — |
| SP1 Turbo | 1/2 | 31 | 20 | 0.339 | 0.207 | **EMPTY** | — | — | — |
| ethSTARK proven | 1/4 | 61 | 22 | 0.1885 | 0.250 | NONEMPTY | 0.5615 | 1.189 | 19% |
| Stwo circle (62b) | 1/2 | 62 | 20 | 0.169 | 0.207 | NONEMPTY | 0.331 | 0.579 | 16% |
| DAS 2D column | 1/2 | 31 | 9 | 0.161 | 0.207 | NONEMPTY | 0.339 | 0.597 | 19% |

All match the corpus: RISC Zero EMPTY (`fri_deployment_benchmark` §3), DAS δ\*=0.338 vs δ_J=0.293
(`methods` T7), ethSTARK δ\*=0.5615, 1.189 b/q (`ethstark_absolute_bits` §3), Goldilocks 0.591
b/q (`methods` T5), Stwo strip (0.169,0.207) (`methods` T5). **The pricer's live engine is correct.**

Primer calculator: default b=3 (ρ=1/8), s=32, ζ=0 → capacity `32·3=96`, Johnson `32·1.5=48`.
Capacity 96 = `rust/README.md` target `s·log₂(1/rate)=32·3=96`. Correct.

---

## FINDINGS — `stark_primer.html`

### P1 — [MINOR · TRUE ERROR] "the hardness of a coding problem" mis-states where STARK security lives
§1 (Post-quantum bullet): *"the security rests on hashing and the hardness of a coding problem, not
on elliptic curves."* This is wrong and is a textbook PUN-GUARD violation (`METHODOLOGY` §5):
**Reed–Solomon "coding" is not code-based-crypto "hardness".** STARK/FRI security rests on (i)
collision-resistance of the hash (Merkle + Fiat–Shamir) and (ii) the **information-theoretic**
soundness of the low-degree test (unconditional in the proven regime; a *combinatorial
list-decoding conjecture* in the capacity regime). There is **no computational coding-hardness
assumption** (that is McEliece/syndrome-decoding crypto, a different object). Post-quantum security
rests on the **hash alone** — Grover gives only a quadratic loss. **Fix:** "the security rests only
on a hash function (plus the information-theoretic soundness of the low-degree test), not on any
number-theoretic assumption like elliptic curves." *True error, not a simplification — it names a
nonexistent assumption.*

### P2 — [MINOR · TRUE ERROR, wording] "a proved third radius δ\* worth roughly 30% fewer queries" attaches *proved* to the conditional part
§8: *"licensing a proved third radius δ\* worth roughly 30% fewer queries than Johnson — conditional
on one sharply-scoped arithmetic conjecture."* The corpus is explicit and repeated: the **list
size** `Λ_max=Λ₀` at δ\* is [THM]; the **soundness-bit / query-count** reduction is the part that is
**OPEN for the deployment-relevant fold line** (`fri_deployment_benchmark` §0/F1, §5.3;
`ethstark_absolute_bits` §4; `descent_e2_dial_attempt` = NEGATIVE, no FRI-native shortcut). The
"30% fewer queries" is precisely the conditional soundness claim, so calling it a *proved* radius
worth 30% fewer queries risks a reader hearing "proved soundness gain." The trailing "conditional
on one … conjecture" clause partially rescues it, so this is wording, not a false statement.
**Fix:** "a *proved list-size bound* at a third radius δ\* that — *if* one sharply-scoped arithmetic
conjecture (self-averaging) holds — is worth roughly 30% fewer queries than Johnson." *Note: the
companion pricer already states this correctly ("List size Λ₀ is [THM]; soundness conversion gated
on arithmetic self-averaging"), so the primer is the weaker of the two here.*

### Primer — acceptable simplifications (NOT findings)
- **§7 per-query story** — *"a single random query catches the lie with probability at least δ, so
  it slips past with probability at most 1−δ … s of them multiply."* Leading-order, and it matches
  the corpus's OWN leading-term formula R8 `λ=t·log₂(1/(1−δ))−log₂Λ` (`FRI_TRANSFER.md`). The real
  per-query story (correlated agreement / proximity gaps / the Λ term) is exactly what the footer
  says is omitted, and Λ is present in the displayed equation. Honest, explicitly footnoted.
- **Equation `λ = s·log₂(1/(1−δ)) + ζ − log₂Λ`** — correct; matches R8 with grinding ζ added as a
  flat query-row term (per ethSTARK eq. 18/19). Signs and annotations right.
- **§4 reduction `computation correct ⟺ quotient low degree`; DEEP/out-of-domain omitted** — standard
  primer framing; DEEP is a soundness-linking step, fine to omit at this altitude. Acceptable.
- **§6 fold `f=f_e(x²)+x·f_o(x²) → g=f_e+γf_o`, "one fold halves both degree and domain"** — matches
  `rust/README.md` fold-consistency line exactly. Correct.
- **§4 `ρ=k/n`, blowup `1/ρ`; §5 Merkle/Fiat–Shamir** — all correct.
- **"disproved right at its boundary" / §8 "known false at its edge"** — corpus-faithful fence
  (`fri_deployment_benchmark` §0, §6.1); the word "boundary/edge" carries the no-deployed-system-broken
  fence. A lay reader is NOT told production STARKs are broken. Acceptable.

---

## FINDINGS — `third_radius.html`

### R1 — [MINOR · TRUE ERROR, provenance] footer's "reproduces the committed corpus" is over-broad given it cites the slackened-Johnson note
The pricer draws the **clean** Johnson `δ_J=1−√ρ` (⇒ 0.50 b/q at ρ=1/2, **1.00 b/q at ρ=1/4**,
δ_J=0.50). The footer says *"Every number is live and reproduces the committed corpus"* and lists
`ethstark_absolute_bits.md` among the sources. But that note's headline Johnson is the **slackened**
ethSTARK form `√ρ(1+1/2m)=0.778 b/q, δ_J=0.417`, and its headline result is **28–31% queries
saved** — none of which the pricer's clean axis reproduces (the pricer shows ~16–19% recovery). The
pricer *does* reproduce `fri_deployment_benchmark.md` §3 and `methods_comparison_table.md` T5 (which
also use clean Johnson) exactly. **The clean-form choice itself is defensible** — it is what makes
the "exactly half / factor-of-two" narrative literally true and it matches the corpus's own factor-2
tables (`benchmark_section_draft` B.0). The finding is narrowly the **blanket provenance claim**.
**Fix:** either drop `ethstark_absolute_bits.md` from the "reproduces every number" list, or add a
half-line: "Johnson shown in clean form δ_J=1−√ρ; ethSTARK's own proven mode uses the slackened
√ρ(1+1/2m), giving 0.778 b/q and the ~30% (not ~18%) queries-saved figure."

### R2 — [NIT · corpus-faithful] "The factor of two" reading cell illustrates with a 2.54× example
Reading cell 1: *"the proved Johnson floor charges exactly half … 41 queries conjectured vs 104
proven for the same 100-bit target."* 104/41 = **2.54**, not 2.0, because ethSTARK's proven mode
uses slackened Johnson (0.778 b/q) *plus* commit-phase terms — so the query-count ratio is not the
clean factor of two the header promises. This is genuinely a bit confusing next to "exactly half."
**However** the corpus makes the identical juxtaposition (`fri_deployment_benchmark` §0 takeaway 1:
"exactly 2× fewer bits … ethSTARK's own paper quotes s=41 vs s=104"), so the artifact is faithfully
mirroring the corpus; the 41/104 pair is [VERIFIED src]. Downgraded to NIT. **Optional fix:** "41
vs 104 (>2×, the extra beyond 2× being ethSTARK's Johnson slack + commit terms)."

### Pricer — acceptable / correct (NOT findings)
- **All live formulas and every preset outcome** — recomputed above, exact against the corpus.
- **Empty logic** `empty = γ*≥γ_J` labelled `δ*≤δ_J` — algebraically correct.
- **Band ordering** unique < Johnson < δ\* < capacity — correct for every nonempty preset.
- **Conditionality** — ours-tile "List size Λ₀ is [THM]; soundness conversion gated on arithmetic
  self-averaging — no FRI-native shortcut"; reading cell 3 "one sharply-perimetered open problem,
  not a broken one"; capacity "disproved at its boundary (Crites–Stewart, KKH)"; circle values
  tagged "transport-conditional". All faithful to `descent_e2_dial_attempt.md` /
  `benchmark_section_draft` B.2 and the §6 fence. **Does NOT imply δ\* is deployable today.**

---

## Cross-artifact note (attack 6)
Neither artifact overstates beyond the judged corpus in a way that survives its own hedges:
- Neither calls any deployed system insecure (fence held).
- The pricer correctly gates soundness on self-averaging and states the descent has no FRI-native
  shortcut. The primer's §8 is the one place the list-size-[THM] vs soundness-OPEN distinction is
  blurred (P2), but the "conditional on one … conjecture" clause keeps it from being false.
- The ~30% figure (primer §8) is the ethSTARK-own-units number (28–31%, `ethstark_absolute_bits`
  T-table); the pricer's clean-baseline recovery is ~16–19%. Both live in the corpus; the artifacts
  should not be read as claiming the same percentage on the same axis (see R1).

---

## Severity ledger
| id | artifact | severity | true error vs acceptable | one-line |
|---|---|---|---|---|
| P1 | primer | MINOR | **true error** | "hardness of a coding problem" — no such assumption; PQ security is the hash + IT soundness |
| P2 | primer | MINOR | **true error (wording)** | "proved third radius worth 30% fewer queries" attaches *proved* to the conditional soundness gain |
| R1 | pricer | MINOR | **true error (provenance)** | footer "reproduces the committed corpus" over-broad — clean Johnson ≠ ethSTARK slackened note it cites |
| R2 | pricer | NIT | corpus-faithful | "factor of two" cell illustrated by a 2.54× (41 vs 104) example |
