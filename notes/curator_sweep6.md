# Curator sweep 6 — the R262→R268 era

*2026-08-05. Bounded sweep: edge-linking for the rounds landed since sweep 5, isolation check,
lint gate, view rebuild, hygiene report. Ledger edits through the corpus MCP tools only; no
statement edited, no claim added, no other notes file touched. Lint gated on the printed
**count** before the commit.*

Window: R262 (`cf32121`), R263 (`60f4bef`), R264 (`958b989`/`89d2eb3`), R265 (`00191f9`),
R266 (`02e1bee`), R267 (`bd188e0`), R268 (`d5c788a`), plus the builder commits (pacing
diagnostic `bf8e234`, ledger register `eff7704`) and the orchestrator notes
(`74d20a0`, `f4c47b9`, `04808be`).

---

## 1. Era, measured

| | end of sweep 5 | on arrival (HEAD `e93d6b6`) | after this sweep |
|---|---|---|---|
| claims | 708 | 735 | **735** |
| edges | 584 | 644 | **681** |
| fully isolated claims | 267 | 266 | **262** |
| new-era (R262+) rows isolated | — | 1 | **0** |
| registry objects / off-registry | 16 / 4 | 16 / 4 | 16 / 4 |

Fifteen rows carry an R262+ round tag. **Fourteen of fifteen arrived with edges already
attached** — the reasoner's own linking discipline continues to hold, and the one exception
(R267d, a pre-registration) is exactly the kind of row that has nothing to rest on until its
legs move. What this sweep found was not missing rows but missing *depth*: rows whose
decisive leg quotes a banked row verbatim and then does not point at it.

---

## 2. Edges added — 37

Every edge grounded in text the **source statement actually cites**, verified by reading the
citing passage and then the target row before typing. Stamps, scopes and corrections travel
in the edge `under`.

### R262 — LQG without loops / not-a-map (2)

| from | to | kind |
|---|---|---|
| R262a LQG-without-loops | R155 layer=flux decomposition | `needs` |
| R262c not-a-map | R193 equation-of-state-not-tensor-form | `needs` |

- **R155**: the "one spent loop" spine cites R155/R256 for *"its one nontrivial class the
  flux-pi sector"*; the loop is spent only because R155 made the flux exact **as a
  character**, i.e. a holonomy rather than a label. R155's fence travels (R15.3 is a
  multiplicity, not a flux quantization).
- **R193**: leg (i) of "what exists is NOT a map" is R193's assembly verdict quoted verbatim.
  Scope stamp carried: R193 derived the skeleton **for the crystal**, which is why R262's
  genericity claim is REGISTERED at conjecture grade and its conditional half may not be
  quoted without its hypothesis.

### R263 — TTN-not-MERA / the small universe (4)

| from | to | kind |
|---|---|---|
| R263a TTN-not-MERA | R215 recurrence-splits (co-isometric arrow) | `needs` |
| R263c small-universe | R167c Coulomb-is-rendering | `needs` |
| R263c small-universe | R156 energy-sector-Ising | `needs` |
| R263c small-universe | R167e confines-by-conservation | `needs` |

- **R215** banks *"The arrow is CO-ISOMETRIC, NOT UNITARY"*. Without co-isometry-and-no-
  disentanglers the tensor-network type is not fixed, and TTN-not-MERA is the whole row.
- **R167c** *is* debt (ii) of the four-debt frame, quoted verbatim (*"the exponent 2 is the
  dimension minus one and the crystal has no dimension to supply it"*).
- **R156 / R167e** are the two halves of the cite *"(R156/R167's set equality)"*: R156b3's
  measured set equality {B : B = t mod 2, B ≤ min(t, n−t)} is the atom's ladder, R167e1
  supplies the confinement parity (*"AT EVEN t A SINGLE BROKEN BOND IS UNREALIZABLE"*).

### R264 — the Bloch refusal / criterion (i) (4)

| from | to | kind |
|---|---|---|
| R264a Bloch-refused | R151 angular-gauge/radial-arrow | `needs` |
| R264a Bloch-refused | R90 overlap-excess (item 9) | `needs` |
| R264b criterion-(i) | R214 equipartition-without-ergodicity | `needs` |
| R264b criterion-(i) | R91 finite-place-no-order-no-angle | `needs` |

- **R151** supplies both summands the refused candidate uses; R151's own correction travels
  (the gravity wording was weakened to ARROW).
- **R90**: R264a records that the brief left item 9 *uncited* — *"the LATERAL geometry is a
  Hamming cube: use the picture, never the sphere formulas"*. A Bloch S² is the forbidden
  sphere formula, so the edge is the row's own point.
- **R214** is where the restatement test lives and is executed; R264b transplants it from
  consolidations to proposed resolutions.
- **R91** is the place discipline the NAME-THE-FIELD rule generalises.

### R265 — the spec sheet / two stages / two experiments (10)

| from | to | kind |
|---|---|---|
| R265a spec-sheet | R163 constants-sort-four-ways / pure-de-Sitter | `needs` |
| R265a spec-sheet | R165a low-multipole-cutoff (membership rule) | `needs` |
| R265a spec-sheet | R205 depth-reader | `needs` |
| R265a spec-sheet | R241 invariance-matrix | `needs` |
| R265a spec-sheet | R264b criterion-(i) | `needs` |
| R265b two-stage | R193 equation-of-state-not-tensor-form | `needs` |
| R265b two-stage | R166 descriptions-dont-weigh | `needs` |
| R265b two-stage | R261d continuity-is-the-band | `needs` |
| R265d/e two-experiments | R163 pure-de-Sitter | `needs` |
| R265d/e two-experiments | R248 the-ledger-clock | `needs` |

The spec sheet **is** its ten constraints, so its constraints are its edges: (5)+(8) are
R163's (pure de Sitter; the four-case law — a coupling is refused, not deferred), (6) is
R165a3's membership rule verbatim, (3)+(10) are R205's I(meter;k) = 0 and its
cannot-be-wrong unit test, (2) is R241's measured invariance table (energy invariant
0/128128 and 0/64064; the band hit-set not), (7) is R264b in one line.

R265b's three: R193 item 4 **counted** the embedding choice (torsor under (Z/n)\*, no
distinguished member) — the row the "stage 1 is banked structure" claim overstates; R166c2 is
the banked caveat the measurement instantiates (*"r → u\*r can carry an in-band index OUT of
the band"*); R261d is the composition that turns a relabelling fact into an **observability**
fact.

R265d/e's two: R163e is the baseline the clean negative is measured against (exponent 0 =
the required curve's Λ-era asymptote), and R248 is BOOK 2 itself, measured flat.

### R266 — the γ-census / the pencil theorem (3)

| from | to | kind |
|---|---|---|
| R266a census-not-posable | R253 no-Garden-of-Eden / the γ-pencil | `needs` |
| R266a census-not-posable | R261b absence-taxonomy | `needs` |
| R266b pencil-theorem (THM) | R142 fold-as-decoherence-channel | `needs` |

R253 is where γ is defined (it parametrizes the **round map**), which is the whole reason the
census has no γ slot; R261b's discrimination rule (2) is the typing instrument, applied
verbatim. **Typing note, per R266's own lesson:** the pencil theorem is a THM and the linter
refuses `needs` from a THM onto a MEASURED row without an EMP flag — R142 is THM, so `needs`
is legal here and no flag is needed. The `under` records the scope: part (a)'s theorem is
unconditional and does not rest on R142; only part (c)'s keeper (erasure = pencil degeneracy)
does. The pre-existing R266b→R253 edge is correctly typed `definition` for the same reason.

### R267 — the 3D closure / the joint anchor (10)

| from | to | kind |
|---|---|---|
| R267a 3D-closes | R266b pencil-theorem | `needs` |
| R267a 3D-closes | R265b two-stage | `needs` |
| R267a 3D-closes | R44 axiom-set-under-axiomatised | `needs` |
| R267a 3D-closes | R60.5 symplectic-frame-is-finite | `needs` |
| R267a 3D-closes | R41.2 SYZ-vacuous / flag-not-a-product | `needs` |
| R267a 3D-closes | R264b criterion-(i) | `bounds` |
| R267a 3D-closes | R265d/e two-experiments | `bounds` |
| R267a 3D-closes | R263c small-universe | `bounds` |
| R267d joint-anchor | R240b two-calibrations | `needs` |
| R267d joint-anchor | R265d/e two-experiments | `needs` |

- **R266b** is the counterexample that kills the syllogism's premise (1): a kernel dimension
  over F_p is a dimension count with no continuous factor.
- **R44 / R60.5** are the round's one genuinely new claim, and they were *findable only by
  reading*: both rows carry the archimedean-datum sentence R267 quotes verbatim, and neither
  statement begins with an "R44"/"R60" tag, so the round-prefix scanner reports them as
  "cited, not banked" (see §5B). They are banked. The physics track's oldest debt and the
  prize track's proven deficiency now have an edge between them.
- **R41.2** carries two legs: residue (r1)'s cyclic-factor count and item (5)'s near-miss
  ruling (promoting R151's face count of 3 is exactly the reading R41.2 refuses).
- **The three corrections are typed `bounds`, not `needs` and not a supersession.** R267 does
  not replace R264b, R265d/e or R263c; it bounds what may be read off them — (c1) R264b's
  posability sentence mis-scoped its subject, (c2) the step test does not *wait* on the 3D
  debt, it is permanently re-routed, (c3) debt (ii) re-routes rather than queues. Each target
  row's own verdict stands, which is precisely why `supersede`/`refute` would have been the
  wrong instrument. This is the fourth sweep running in which the right fix for a
  correction-shaped citation was the edge **kind**, not a status change.
- **R267d was the era's only isolated row** and is now placed on its method precedent (R240b,
  with R240's fence that a consistency would not have moved the gate) and on the row that
  states both its legs' status.

### R268 — the meta-law / the Lean register (4)

| from | to | kind |
|---|---|---|
| R268a-e meta-law-refuted | R258a horizon-census | `needs` |
| R268a-e meta-law-refuted | R214 equipartition-without-ergodicity | `needs` |
| R268a-e meta-law-refuted | R148d horizon-one-boundary-two-faces | `needs` |
| R268a-e meta-law-refuted | R267a 3D-closes | `needs` |

R258a is the counterexample **among the law's own cited instances** — the edge records that
the refuting row is a row the law claimed as support, unchanged and unrefuted itself. R214 is
the adjudication protocol run at full strength (both tests fail, one each). R148d is instance
(v) and the seed of the FOUR-NAMES-ONE-REFERENT grade under which R268's one new registry
entry is admitted; R267a is that entry's content (one missing structure, two debts), with the
explicit non-absorption of R194's signature carried in the `under`.

R268f (the Ledger.lean register) already carried its single load-bearing edge to R247 and
needed nothing: its whole content is about that row.

**Not added, deliberately.** The R268 §(d) proposal that the sporadic sector's "only
multiplicity" and the pencil's "only forgetful member" are one singularity is adjudicated in
that row as a **resemblance**, inadmissible under R261a's admission rule. No edge was created
between R268 and R266b on that basis — the costume registry's rule applies to edges too, and
an edge would have banked in the graph exactly what the row refused in prose.

---

## 3. Isolation — new-era zero, and four rows placed

**New-era (R262+) isolation is 0.** Every one of the fifteen rows now carries at least one
outbound edge; twelve carry three or more.

Corpus-wide fully-isolated count fell 266 → 262. The four rows that left isolation:

| row | placed by |
|---|---|
| R267d joint-anchor (new era) | its own two outbound edges |
| R167c Coulomb-is-rendering | R263c |
| R167e confines-by-conservation | R263c |
| R166 descriptions-dont-weigh | R265b |

The remaining 262 are the historical backlog (35 of them REFUTED, isolated by design). No row
became newly isolated.

---

## 4. Lint

`lint_ledger` → **0 problems at 735 claims**, gated on the printed count, run three times:
before the first edge, after the 34th, and after the final three. `python3 corpus/build.py
--lint` agrees (`0 problem(s), 735 claim(s).`). No operation raised a problem at any point —
including the two edges most at risk, R266b (THM source) and the three `bounds` corrections.

---

## 5. Views, and two hygiene findings

### A. The stale-`__pycache__` server issue reproduced exactly

`build.py`'s source is **intact** at HEAD (md5 `a94938e7…` matches `git show HEAD:`; the
3899a3b eight-kind link fix is present). But **every MCP write regenerated `ATLAS.md` with
the pre-fix four-kind filter**, stripping the typed-link column across the whole file — a
350-line diff in which `? needs`, `≤ bounds`, `⟹ implies` and `· measures` entries became
`—`. `corpus/__pycache__/build.cpython-311.pyc` is dated **2026-07-28**, before the fix, and
`mcp_server.py` line 27 does a bare `import build`: the running server holds the stale module
from process start. This is sweep 5's finding, unchanged, and it now has a second
observation: it fires **on every ledger write**, not once per session, so any sweep that
commits without rebuilding from source silently reverts the link column.

**Action taken:** all views regenerated from source after the last write —
`build.py` (SPINE/ATLAS/CLUSTERS/NEGATIVE/FRONTIER), `inventory.py`, `timeline.py`. ATLAS's
typed-link rows went 214 → 216 with no stripping. **Reported, not fixed**: the server restart
remains a parked item and deleting another process's `__pycache__` is not this role's call.

`CLUSTERS.md` came out **byte-identical** and that is correct, not a failure: it renders no
link column, so 37 new edges cannot move it. `INVENTORY.md` likewise unchanged. `TIMELINE.md`
moves because git history moved.

### B. "Cited but not banked" is partly a scanner artifact — and it hid two rows

The standing audit maps `R\d+` citations to claims by statement prefix (`^R(\d+)`). Six
rounds cited by this era report as unbanked under that rule: R41, R44, R48, R60, R65, R194.
**Three of the six are banked** under ids whose statements do not open with a round tag:

- **R44 → `AXIOM.SET.CONSISTENT.NOT.MINIMAL.AND.PROVABLY.UNDER.AXIOMATISED`** (cited by 38
  rows corpus-wide, and it had **no outbound edge at all**),
- **R60.5 → `SYMPLECTIC.FRAME.IS.FINITE.HENCE.OFF.HARITH.CRITICAL.PATH`** (9 rows),
- **R41.2 → `SYZ.VACUOUS.TOWER.IS.A.FLAG.NOT.A.PRODUCT`** (15 rows),
- **R194 → merged into R193's row** (`R193+R194 (merged)`), so its 20 citations resolve
  correctly once you read the statement rather than match the prefix.

All four are now linked from R267a (R194 already had inbound edges from R262c and R265b). The
procedural lesson for the next curator: **the prefix map is a first pass, not the answer** —
a "cited round with no banked claim" must be checked by searching the *statement bodies* for
the round's banked sentence before it is reported as a gap. R43 and R63 (sweeps 4 and 5) may
deserve the same second look; **R48 and R65 I checked and did not find**, and no row was
invented for them.

### C. The serialization leak continues — 6 of 15 new-era rows

The parked MCP write-path bug (field values ending `</statement> <parameter name="form">…`)
affects **6 of the 15 rows this era**, in four different fields:

| row | leaking field |
|---|---|
| R266a γ-census | `scale` |
| R266b pencil theorem | `payoff` |
| R267a 3D closes | `payoff` |
| R267d joint anchor | `statement` |
| R268a-e meta-law | `statement` |
| R268f Ledger.lean register | `statement` |

Where the leak lands in `statement`, the row's `form`/`null`/`payoff`/`scale`/`fence`/`note`
are swallowed into the statement text — they render, but they are no longer separately
addressable fields, and any future scan of `fence` values will miss them. This is a **write-
path** defect, not a content defect: the text is all present and correct. Same parked bug as
sweep 5's ~60 rows; the rate is not improving.

### D. Registry drift has stopped

Every R262+ row uses a **registered** object: `crystal` (11), `programme` (2), `harith` (1),
`fold` (1). Zero sentence-long one-off object strings were minted
this era, against roughly one per round in the R246+ stretch sweep 5 flagged. The off-registry
tail is unchanged at `syndrome` (31), `band` (5) and the historical one-offs; **nothing was
added to it**. Worth saying plainly: this one got better.

---

## 6. What this sweep did not do

- **No claims added.** BIT-GAIN is not applicable — edges and this note only. No claim row is
  proposed: everything I found either had a home already or is a write-path defect (§5C).
  The one candidate I considered and rejected is the R268 registry entry (an absence as
  referent, R267's archimedean datum named by two debts): R268's own statement banks it as
  **one entry at an existing grade, not a new grade**, and it is now reachable by edge.
- **No statement edited, no status changed, no supersession or refutation issued.** The three
  R267 corrections are `bounds` edges precisely because the corrected rows' own verdicts
  stand.
- **No `__pycache__` deleted and no server restarted** (§5A) — reported.
- **No edge on resemblance.** R268's own refusal of the "two onlys" composition is honoured in
  the graph as well as in the prose.
