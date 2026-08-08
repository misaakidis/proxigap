# SCAN: does the machinery reach all the way to the last orbit?

Read-only inventory. Ledger queried directly from `corpus/ledger.json` (794 claims) with
python, not via the MCP server or `corpus/views/`. Every row quoted verbatim (operative
sentence only, trimmed). Grades reported exactly as banked — no upgrades.

Two concepts named "orbit" appear in this corpus and must not be conflated:

- **Galois orbit of a band row** (Register A) — the group `(Z/n)^x` acting on row indices
  `r`, orbits = `v2`-level sets. "The last orbit" = orbit `v2 = floor(log2 q) = 12` at the
  prize, the single row `r = q = 4096`.
- **G-orbit on a fibre of the syndrome map** (harith's own definition, `HARITH.IS.FIBRE.TRANSITIVITY`,
  THM): `harith <=> every fibre is a single orbit of the known symmetry group`.

These are different orbits on different spaces. Register A's rows prove things about the
first kind and are explicitly fenced, by their own authors, as saying nothing about the
second (harith itself).

---

## REGISTER A — ALGEBRAIC REACH

**Verdict: the STRUCTURAL COVERAGE (which orbits/shells/rows must be handled, and exactly
what is excluded) is proved exactly down to and including the last orbit. The QUANTITATIVE
CLOSURE needed at those orbits to actually establish `RigidPair` (harith's algebraic route)
is open and is explicitly documented as failing, worst at the deepest orbits — not
succeeding. "Reach" (coverage) = THM. "Succeeds at the reach" (closure) = open, tagged
BREAK 1b throughout the corpus, never marked discharged.**

### A1. The prize-cell number IS proved, from a general theorem, not a spot-check

`GALOIS.BAND.ORBIT.UNGATED` (THM, object `RigidPair`, track `rigidity`):

> "odd units preserve v_2, so orbit(r) = {m : v2(m) = v2(r)} and orbit({1..q}) = {m : v2(m) <= floor(log2 q)} = Z/n minus d0(q)Z; verified v=5 q=2,7, v=6 q=3, and at the prize v=20 q=4096 the orbit is 1048448 of 1048576, missing exactly the 128 multiples of 8192 = d0(4096)."

This confirms your number exactly (1,048,448 covered / 128 missing). It follows from the
general closed form `orbit({1..q}) = Z/n minus d0(q)Z` (itself a one-line consequence of
"odd units preserve v2," which is proved), and the prize instance is then a direct
computation of that formula, not an independent empirical spot-check of an unproved
pattern — but note the row's own verb is "verified," i.e., the general claim is proved,
the numeric instantiation is computed and matches. I would grade this THM-for-the-formula,
computed-instance-for-the-number, both solid.

Same row's own closing self-assessment is the load-bearing fact for the rest of Register A:

> "AT THE PRIZE: forced (q/2)log2p = 2048*256 = 524288 bits versus bound 2^19*(1+0.5*log2 262128) = 5242857 bits, DEFICIT FACTOR EXACTLY 1 + 0.5 log2 t = 10.000 ... IMPOSSIBLE FOR ANY t >= 1 BY EXACTLY THE ENTROPY OF THE DEFECT."

So the row that proves the orbit *reaches* everywhere except `d0(q)Z` also proves, in the
same breath, that its own quantitative criterion for turning that reach into `RigidPair`
**fails** at the prize, unconditionally in `t`. This is a genuine algebraic-reach theorem
paired with an explicit, proved non-closure.

### A2. `FOLDNETWORK.FILTRATION.THM` (THM) — same shape, same fence

> "a crystal mode (2^13 divides r) lives at depth 13, while the deepest band shell's mode chi_{2^12} does NOT — THE CRYSTAL SITS EXACTLY ONE TREE LEVEL BEYOND THE BAND'S REACH."

Fence, verbatim: "this says nothing about harith: it is a statement about which modes the
tower can see, not about whether the band condition forces the crystal."

### A3. `MACKEY.ORBITS.ARE.THE.SHELLS.AND.THE.TRIPLE.INVARIANT.IS.ORBIT.STABILIZER` (THM)

Proves the H-orbits on `N-hat` are exactly the `v2`-level sets (shells), with orbit-stabilizer
dimension formula verified by sum-of-squares at v=3,4,5,6 **and at the prize v=20**
(`sum(dim^2) = 549755813888 = |G|`). This is a clean, exact classification reaching the
last shell. Its own edge to `HARITH.IS.FIBRE.TRANSITIVITY` is typed `bounds`, under:

> "THE LIMIT OF THE CLASSIFICATION ... a complete irrep list of AGL(1, Z/n) has no bearing on which configurations share a syndrome. Correct, exhibited, and off harith's critical path."

### A4. `RIGIDITY15.DYADIC.TIGHTENING.THM` (THM) — sufficiency of 13 dyadic rows

> "R15's orbit-rigidity criterion needs hmult and hsize at only the log2(q)+1 DYADIC rows 2^l, not at all q band rows."

Its own fence: "ZERO BITS OF ESTIMATE... What it buys is that BREAK 1b becomes visibly a
statement about 13 numbers rather than 4096, not any movement against it."

### A5. `DYADIC.ROWS.FORCED.V2.IS.GALOIS.INVARIANT` (THM) — minimality, confirmed, scoped

This is the row that answers your minimality question directly: can `hsize` be re-based
onto only the 2048 coprime rows? Answer, quoted:

> "ANSWER: NO... v2 IS A GALOIS INVARIANT... THE GALOIS ORBITS OF THE NONZERO ROW INDICES ARE EXACTLY THE v2-LEVEL SETS... the 2048 coprime rows all lie in orbit 0 and no sequence of Galois twists reaches orbit 12 from them: the re-basing is not hard, it is IMPOSSIBLE."

So yes — this proves MINIMALITY, not just sufficiency: one representative is needed from
each of the 13 `v2`-orbits, and no orbit can stand in for another. But the row states its
own scope explicitly, and this matters:

> "SCOPE, stated honestly: this kills the re-basing WITHIN R15's mechanism, whose only transport is the Galois action; a mechanism relating |N_{n/2^k}(f)| to |N_n(f)| by something other than equivariance is not excluded here."

So: minimality is proved *conditional on the equivariance-transport mechanism*, not an
absolute lower bound against every conceivable proof strategy. Framing it as unconditional
minimality would overstate the row.

The same row also independently reproduces the deficit-at-orbit-12 number as a derivation
(not a citation): "THE DYADIC TAIL COSTS EXACTLY 6.0000 BITS... row 1 IS a coprime row...
THEREFORE THE EXACT rowEnergy = 2t BUYS ZERO BITS."

### A6. The reach does NOT close — "BREAK 1b" is open, not discharged, anywhere in the corpus

I grepped every row mentioning "BREAK 1b" (6 rows, all THM-graded as *documentation of the
gap*, none claiming the gap is closed):

- `NORMBOUND.COMPLETE.BREAK1B` (THM): "ROW 2 FAILS by 516,608 bits (archBound_row_two_fails_BJ)... a real break, not slack... the unconditional beyond-Johnson theorem now has breaks 1b AND 2 open."
- `DYADIC.ENERGY.AUDIT.THM` (THM) fence: "The audit is FINITE but NOT currently dischargeable." Note field (amended): "the single-K audit is not merely undischarged but FALSE — every row has rowEnergy >= 2t >= 2(q+1), overshooting the admissible K by 12.0004 bits in K-units."
- `DYADIC.BAND.COUNT.THM` (THM) fence: "STILL NOT DISCHARGEABLE, and the reason is unchanged: at the prize every row has rowEnergy >= 2t >= 2(q+1), overshooting the admissible K by 12.0004 bits in K-units."
- `MULTIPLICITY15.DYADICMULT.THM` (THM): per-row multiplicity refinement moves the binding orbit from 12 to 11 and improves the wall from 15.4943 to **14.9943 bits — still a deficit, still open.**

So across the whole `rigidity15` cluster, every row that measures the actual gap at the
deepest orbits reports a positive, unclosed deficit (14.9943 bits at orbit 11 being the
current best/binding figure), never zero, never closed.

### A7. `SHELL.DESCENT.EXACT.AND.DEFICIT.INVARIANT` (THM) — the self-similarity is proved worthless as an induction

> "THE SHELL DESCENT IS EXACT AND DEFICIT-INVARIANT, SO THE 13-SHELL SELF-SIMILARITY IS A CHANGE OF COORDINATES WORTH 0.0000 BITS... NO CONTRACTION: the deficit profile 9.4943 + l/2 INCREASES down the tower (max 14.9943 at l = 11, min 9.4943 at l = 0), so the innermost rungs are the HARDEST... DROPPING EVEN ONE OF THE 4096 BAND ROWS FLIPS THE ANNEALED COUNT POSITIVE — every row is load-bearing."

This directly answers "does the reach help by induction toward the last orbit": no — the
last orbits are proved to be the *hardest*, not reducible to earlier ones, and every row
including the last is load-bearing and non-droppable.

### Register A: where your framing was right / wrong

- Right: `RIGIDITY15.DYADIC.TIGHTENING.THM` sufficiency, `DYADIC.ROWS.FORCED...` minimality,
  the 128-missing/1,048,448-covered number at the prize, and `GALOIS.BAND.ORBIT.UNGATED`
  as its owning row — all confirmed essentially as stated.
- `MACKEY.ORBITS.ARE.THE.SHELLS...` exists (I found it; you had the right title fragment).
- What needs correcting: **"reaches all the way to the last orbit" is true only for the
  algebraic COVERAGE claim (which orbit needs to be checked, proved exactly), not for
  CLOSURE at that orbit (proving RigidPair/harith there).** No row in the corpus claims the
  latter. The corpus's own vocabulary for this gap is "BREAK 1b," and it is uniformly
  reported open, with the deficit worst at (not shrinking toward) the last orbits.
- `LOWER.JOHNSON.SATURATED` (you listed it under Register B, not A) turns out to belong to
  neither register as you framed them — see Register B notes below.

---

## REGISTER B — INFORMATION-THEORETIC REACH

**Verdict: NO row claims an information-theoretic saturation that translates into bits
against harith. Every saturation-type row found is explicitly, verbatim, priced at
`BIT-GAIN 0` (or "0 BITS," or "TOTAL OWNED: 0") against harith/the prize. The corpus's own
diagnosis of why is banked in the fence text quoted below: exact identities restate their
subject, they don't bound it.**

### B1. `THE.COMBS.SATURATE.DONOHO.STARK.EXACTLY...` (THM, object `crystal`)

> "the indicator of mu_d has Fourier support the ANNIHILATOR of size n/d, so the product is d * (n/d) = n IDENTICALLY -- verified at n = 16 for d = 1, 2, 4, 8, 16, FIVE OF FIVE EXACT... THE CRYSTAL'S NATIVE OBJECTS SIT ON THE FORBIDDING CURVE RATHER THAN NEAR IT."

This is real and is a THM, but its `object` field is `crystal`, not `harith`/`RigidPair`,
its edges point to duality/reciprocity rows, not to harith, and nowhere does the row state
a bit figure against harith. No fence needed because no harith claim is made. **This row
should not be cited as bearing on harith's reach at all** — it's a statement about the
crystal's internal Fourier structure.

### B2. `PHENOMENA.FROM.PADIC.HOLOGRAPHY.CAPACITY.SATURATION...` (THM, object not `harith`)

The exact identity `q*log2p = n` (`4096*256 = 1048576`) is real, called "capacity
saturation." Fence, verbatim:

> "Nothing here bears on harith's truth value; BIT-GAIN 0."

### B3. `LOWER.JOHNSON.SATURATED` (THM) — no row found connecting this to harith at all

Checked its `object` (`delta_star`), `cluster` (`the fence`), `track` (`foundation`), and
edges (`builds-on: DELTASTAR.BRACKET`). This row is about the Johnson-to-capacity
list-decoding bracket for the underlying challenge code (`OBJ.CODE`), a **different
research question** in the same repo, not harith/RigidPair. **No row found linking
`LOWER.JOHNSON.SATURATED` to harith** — I would drop it from this inventory's Register B
premise; it appears to have been included by title-pattern-match ("saturated") rather than
substance.

### B4. R288's ledger — number and "every mechanism at 0" both verified

`THE.SUPPRESSION.LEDGER.TOTALS.ZERO.AT.THE.PRIZE...` — **grade DERIV, not THM.**

> "TARGET A (annealed): E[N] = M p^{-q} = 2^60,906 > 1, confirmed by recomputation (1,109,482.1306 - 1,048,576 = 60,906.1306, the banked figure), so a dominating model needs 60,906 bits."

> "THE LEDGER, PRICED AGAINST TARGET A, IS ZERO IN EVERY ENTRY, each for the fact's own banked reason: [R282] — 0 BITS; [R247's cutoff] — 0 BITS; [R270d] — 0 BITS; [R279's 17-floor] — 0 BITS; [R281's budget] — 0 BITS; [R84's near-flips] — 0 BITS; [R284/R287's multiplicity] — 0 BITS. TOTAL OWNED: 0."

> "THE DEFICIT IS THE FULL TARGET: 60,906 REQUIRED, 0 OWNED, 60,906 DEFICIT."

Fence adds: "COUNTING LAW AT ABSOLUTE FULL STRENGTH. BIT-GAIN 0.0000. NO ROUTE MINTED." Both
your asserted number (60,906 bits) and "every banked mechanism at 0" are confirmed verbatim
from the owning row — but note this row is **DERIV**, not THM, so it is the reasoner's
audited-but-not-machine-proved bookkeeping, not a formal theorem.

### B5. Companion ledger row: same verdict, different mechanism, still zero

`THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION...CUTOFF.IS.VACUOUS.AT.THE.PRIZE` (MEASURED):

> "THE VERDICT: THE REFORMULATION IS EXACT, AND THE EXACTNESS IS PRECISELY WHY IT PASSES NO BITS -- IT IS AN IDENTITY, AND AN IDENTITY RESTATES ITS SUBJECT RATHER THAN BOUNDING IT. The one inequality it produces is true, proven, and vacuous at the prize by ten million bits ... BIT-GAIN 0.0000, DERIVED NOT INHERITED."

This is the general lesson the corpus has converged on for Register B: exact structural
identities at the prize (capacity saturation, comb/Donoho-Stark saturation, the norm-ledger
reformulation) keep turning out to be **identities**, and an identity, by the corpus's own
repeated finding, "restates its subject rather than bounding it" — hence zero bits against
harith every time, regardless of how exact or elegant the saturation is.

### Register B: critical distinction, answered directly

**Does any row claim information-theoretic saturation that translates into bits against
harith?** No. Every saturation/capacity/uncertainty row found is either (a) about a
different object (`crystal`, `delta_star`) with no bit claim against harith at all, or (b)
explicitly self-priced at `BIT-GAIN 0` / `0 BITS` / `TOTAL OWNED: 0` against harith by its
own fence. This is registered, in the corpus's own words, as **evidence that harith is
neither false nor true** — not as progress toward either. That framing appears twice
verbatim (R288's row and the norm-ledger row).

---

## REGISTER C — THE EXPULSIONS

All MEASURED unless noted; these are rows recording a reach-to-the-end (or reach-past-a-cutoff)
claim that was tried and found dead/vacuous/exhausted.

- `QUANTIFIER.ROUTE.EXHAUSTED` (MEASURED): "The route is now used up. The three remaining quantifier defects are bookkeeping rather than unlocks."
- `THE.32.4.Q4.LEDGER.IS.DEAD.EXHAUSTED.BY.FULL.PASS.AND.THE.DEATH.PROPAGATES.TO.EVERY.Q.ABOVE.FOUR` (MEASURED): full-pass witness sweep at (32,4,q=4), grade stays WEAK, not upgraded.
- `THE.RESULTANT.ROUTE.TO.BOUNDING.NSP.IS.DEAD.MONOPRIME.SATURATION.IS.GENERIC.AND.NSP.IS.JUST.THE.ANNEALED.COUNT` (MEASURED): "THE DECIDING CENSUS RAN AND THE ROUTE IS DEAD... the bound N_sp(p) <= #{classes with p | odd part of Res} is TRUE BUT VACUOUS, its right-hand side being in the thousands."
- `THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION...CUTOFF.IS.VACUOUS.AT.THE.PRIZE` (MEASURED): "the reformulation is an IDENTITY... its one inequality is vacuous at the prize by ~10.5 million bits."
- `THE.SUPPRESSION.LEDGER.TOTALS.ZERO.AT.THE.PRIZE...` (DERIV): "NO ROUTE MINTED."
- `THE.RELAXATION.BARRIER.A.CONTAINMENT.CERTIFICATE.IS.NONVACUOUS.ONLY.WHERE.IT.IS.UNNECESSARY.AND.VACUOUS.EXACTLY.IN.THE.HARITH.REGIME` (THM): "ANY CONTAINMENT-BASED EXCLUSION CERTIFICATE FOR THE SPORADIC SECTOR IS NON-VACUOUS EXACTLY WHEN THE FIRST MOMENT ALREADY SUFFICES, AND IS VACUOUS EXACTLY IN THE REGIME harith IS DEFINED BY. SO THE WHOLE CLASS ADDS NOTHING ANYWHERE, AND IT DIES BY CARDINALITY."

Additional expulsions found by the same sweep (`DEAD`/`VACUOUS`/`EXHAUSTED` in the title)
not on your list, listed for completeness since you asked for negative knowledge to be
made reachable — not all are harith-reach-specific, titles only:
`KKH.C6.VACUOUS.AT.PRIZE.RATES`, `COCYCLE.VACUOUS`, `GCXK25.BRIDGE.DEAD.TWICE`,
`CHARACTER.PSD.DEAD.EIGENVECTOR`, `GUERRA.DEAD.SIXTH.COSTUME`,
`SYZ.VACUOUS.TOWER.IS.A.FLAG.NOT.A.PRODUCT`,
`M4.IS.THE.GAUSSIAN.VALUE.OVER.A.THIRTYTWO.FOLD.RANGE.SO.THE.GENERIC.N.TO.THE.FIFTH.LAW.IS.DEAD.FOR.MU.N`,
`THE.CRYSTALLOGRAPHY.FAMILY.IS.CLOSED.DIRECT.METHODS.HAVE.NO.COUNTING.THEOREM.AND.SAYRE.IS.VACUOUS.FOR.A.SECOND.INDEPENDENT.REASON`,
`THE.TWO.CALIBRATIONS.CROSS.CHECK.IS.INCONSISTENT.BY.142X.SO.THE.NAIVE.FOLD.PER.HUBBLE.MAPPING.IS.DEAD`,
`MINKOWSKI.EXISTENCE.FORCING.IS.TRUE.AND.VACUOUS.HERE...`,
`NEG.BOULWARE.MOVE.IS.A.RENAMING.WITH.A.VACUOUS.ESCAPE...`.
I did not read all of these in full; they are named, not adjudicated, here.

---

## Summary of where the framing in the tasking prompt was wrong

1. **`MACKEY.ORBITS.ARE.THE.SHELLS...` exists** but is explicitly fenced "off harith's
   critical path" — it classifies the group, not the fibres, and its edge to
   `HARITH.IS.FIBRE.TRANSITIVITY` is typed `bounds` with that scope stated in the edge itself.
2. **The 128/1,048,448 number is confirmed**, and is a proved general theorem instantiated
   at the prize, not a bare spot-check — but "proved" should not be over-read as "harith is
   closed there": `GALOIS.BAND.ORBIT.UNGATED`, the same row, proves its own closure
   criterion fails at the prize, unconditionally in `t`.
3. **Minimality of the 13 dyadic rows is proved**, but scoped: "this kills the re-basing
   WITHIN R15's mechanism ... a mechanism relating |N_{n/2^k}| to |N_n| by something other
   than equivariance is not excluded here." Not an absolute minimality claim.
4. **`LOWER.JOHNSON.SATURATED` is not about harith.** It's a different track/object
   (`delta_star`, the list-decoding challenge code) entirely; no row connects it to harith.
5. **R288's numbers are confirmed** (60,906.13 bits, TOTAL OWNED: 0), but the row is
   **DERIV, not THM** — grade should not be upgraded when citing it.
6. The most important correction to the framing: **"reach" and "closure" are two different,
   both-tracked properties in this corpus, and the corpus is unusually disciplined about
   keeping them apart** (the `fence` field exists largely for this purpose). Every row that
   proves algebraic coverage down to the last orbit pairs it, in the same or a linked row,
   with an explicit statement that the quantitative bound needed to convert that coverage
   into `RigidPair`/harith fails, worst at the last orbit, and is called "BREAK 1b" — never
   marked discharged anywhere in the 794-claim ledger as of this scan.

## File written

`/home/user/proxigap/notes/SCAN_reach_to_last_orbit.md` (this file). Not banked, not
committed, no ledger edits made, per instructions.
