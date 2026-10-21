# Decision log

*One entry per batch. Counters live in `STATE.json`; this file records what was
**decided** and why, so a resuming context inherits the reasoning and not just
the totals.*

---

## Phase 0 — scaffold — 2026-08-20

Built `corpuslib.py` (schema + store + invariants), `build.py` (views, `--lint`,
`--anchors`, `--schema`), `mcp_server.py` (29 tools, invariants enforced at write
time by apply → lint → revert).

**The schema is defined in code, and `SCHEMA.md` is generated from it**
(`build.py --schema`), so the document cannot drift from the rules the linter
actually runs. v1 had a hand-written schema and a separate linter.

Store sharded: `graph/claims/<domain>.json`, `graph/formulas/<area>.json`,
registries as single small files. v1's 5 MB single `ledger.json` meant every
write rewrote everything.

## Phase 1 — the spine, from the HEAD tree — 2026-08-20

Seeded from `LANDING_DIGITAL.md` at `bfc20210`, read in full at
`read_depth: NOTE` with every anchor pinned and verified — justified here and
nowhere else, because this is the reference frame every later commit is judged
against (Gate 2).

**Banked:** 6 domains, 4 regimes, 15 objects, 14 concepts, 27 formulas, 7
derivation steps, 20 claims, 3 questions, 4 bridges. Lints clean with
`--anchors`.

### Decisions worth inheriting

**The linter caught 17 orphan claims in my own seeding.** That is v1's exact
failure mode — 304 of 938 isolated — caught at write time rather than a year
later. Fixing it was the real work of the phase, and it is the reason Gate 4
merges confrontation with edge-drawing: the edges do not get drawn as an
afterthought because the lint will not pass without them.

**`M.answer_point_rung` is deliberately `canonical: false`.** `δ* = (n−κ−2)/n`,
`s = κ+2` and `a = 2` are one statement in three costumes. `independence()`
returns *"single path"* for the restatement, which is the correct answer and the
thing v1 could not represent. The three genuine derivations (linear geometry,
tree, spectrum) are not yet entered as steps — they are described but not
written out in the source, so entering them would be inventing structure. That
is the honest gap; see deferred.

**`O.delta_star` carries a `NOT:` line** naming the confusion that cost v1 a
factor of 2^128.8. There is currently only one `δ*` object because
`LANDING_DIGITAL` uses only the capacity sense; the list-side/MCA split will be
registered as `kin` when the traversal reaches the material that distinguishes
them.

**`B.coding_lattice.ntru` is a fenced ANALOGY, banked precisely because it is
wrong.** `LANDING_DIGITAL` explicitly kills the NTRU reading (rank-1 ideal vs
rank-2 module, so overstretched-NTRU and CDPR do not transfer). A wrong bridge
that is deleted gets re-invented; one that is recorded and fenced stays dead.

**`O.programme` is registered `WORKING`**, not `FORMAL` — it carries the method
rules (R1–R3) and the state claim. Honest label for a node that is a container
rather than a mathematical object.

### Deferred

- The three derivations of the answer point are stated but not written out at
  the source; entering them as steps needs the notes behind §2.
- `M.pinned_count` is `MEASURED` with the converse open (R418-F) — already a
  `QUESTION`, `Q.pinned_converse`.
- Objects for the post-§10 material (`TIV` is in; the Keystone's `rho(C)`,
  `A(C)`, the horizon cell-set are referenced but not yet registered).
- `STATE.md`, `THE_REDUCTION.md`, `INSIGHTS.md`, `INTUITIONS.md` not yet mined;
  `LANDING_DIGITAL` alone was enough to fix the frame.

### Open question for the user

The spine is the reference frame for all ~146 later batches. **If it is wrong,
everything downstream inherits the error** — so it is worth your review before
the traversal starts. `corpus/views/MATH.md` and `ATLAS.md` are the readable
forms.

---

## Batch 1 — `5940b46` (R429) → `e7b8671` (R420) — 2026-08-20

18 commits: 8 were this corpus's own work (skipped — no program content), 10
carried mathematics. All at `read_depth: COMMIT`, anchors unpinned.

**Banked:** +16 formulas, +16 claims, +11 steps, +4 objects, +6 concepts, +1
literature record. Totals 47 / 36 / 18.

### SPINE-REVISION 1 — `G.prize` was wrong

`G.prize` carried `n = 2^20, kappa = 524288`. **Both wrong.** I imported them
from the `mu_{2^20}` KKH coset family in an older synthesis note, not from this
program's prize instance, and `LANDING_DIGITAL` never states them.

Two independent sources settle it at **n = 256**: R429's pinned dictionary
(ambient ring `Z[zeta_256]`, `m = n - s = 126`, `v(2) = 128`, so `kappa = 128`,
`s = 130`, rung `a = 2`), and R424's octave theorem (the undecided band is one
octave wide and contains exactly one power of two, 256 — with 128 provably clean
and 512 provably unsafe).

Corrected, with the old values recorded in the regime's `note`. Nothing had yet
been adjudicated against the wrong values, so no downstream re-check was needed —
this is the cheapest a spine revision will ever be, and it is the argument for
finding them early.

*This is the wrong-object failure mode appearing in my own work within one batch,
and being caught by the traversal. Exactly what Gate 2 is for.*

### Decisions worth inheriting

**`M.crystal_count` gained a hypothesis it did not have in the spine.** R424-D:
*"X is the rung-2 census ONLY"* — at rung `a` there are `a-1` conditions, and
above the ceiling capacity moves to a larger rung whose census was never
computed. That is why Johnson, a rung-Θ(n) theorem, is untouched. Recorded as
`K.coding.rung2_census_only` and as the step's `introduces_hypothesis`.
`LANDING_DIGITAL` does not say this; the traversal supplied it.

**A pending supersession, deferred.** R425-D corrects the dirt demand from
`N_0 <= 2^26.5` to `N_0 <= 6` — a 24-bit tightening, because the old figure was
computed against the *ladder* census and the right one is the *crystal*. The
commit names three victims still carrying the old figure: **R386, R400, R412**.
None is banked yet (all older). `M.dirt_bound` records the supersession in its
`holds_when`; when the traversal reaches those rounds, close them against it. See
`STATE.json` → `deferred`.

**`M.ladder_exponent` and `M.log_D` are `canonical: false`** — they are the log
forms of `M.ladder_count` and `M.D_ratio` already in the spine. Same content, and
`independence()` must not read them as separate confirmation.

**First literature record.** `L.prime_power_tiling` — Newman 1977,
Coven–Meyerowitz T1/T2, Sands classify vanishing sums at `n = p^k` by a sequence
of digit choices, *the same ladder shape as the fold*. R426 flags it as a pointer
**the campaign has not connected**. Banked by subject, verdict FOUND.

**Two claims that are load-bearing and worth reading properly later:**
`K.coding.no_purely_digital_eps_bound` (the blindness lemma — digital supplies
the numerator of an error bound and never the denominator) and
`K.coding.eps_ca_is_the_pigeonhole` (which makes the whole census campaign forced
rather than chosen). Both at `COMMIT` depth.

**Nine orphans again**, fixed in the same batch. The pattern is now clear: claims
mined from a commit message arrive without their edges, and drawing them is where
the reasoning actually happens.

---

## Batch 2 — `d56ea83` (R419) → `277f777` (R401) — 2026-08-20

25 commits. **+6 formulas, +8 claims, +4 steps, +1 object, +4 concepts, +4
attestations.** Totals 53 / 38 / 22, with 5 nodes now closed.

### GRANULARITY RULE — set mid-batch, and batches 1 + spine retro-consolidated

Batch 1 minted 16 claims from 10 commits. Extrapolated over 3600 commits that
reproduces the pile this corpus replaces. The rule now, in `PLAN.md` §2a:

- **Formulas stay fine-grained.** An identity is genuinely atomic — its own
  `holds_when`, its own symbols, its own derivation. Splitting them costs nothing
  and gives a graph you can walk.
- **Claims are coarse: one per FINDING, not one per sentence.** A claim earns a
  node only if it changes what you would *do*. Restating a finding from another
  angle is an **attestation**, not a new node. Target ≤1 per content commit, and
  usually zero.

Retro-consolidated 36 → 30 claims. The clearest case: *Johnson is a rung-Θ(n)
theorem*, *infinity is exhausted not weak*, *the square root is a price*, and
*ours is quantitative and Johnson's is not* were **one finding** — at capacity
the archimedean place is exhausted. The distinctions between them live in
`M.johnson_nonvacuous` and `M.expected_overlap` and the edges, which is where
they belong. Also merged the three method rules (R1–R3) into `K.method.discipline`
and folded the budget consequences into `K.coding.problem_collapses_to_one_point`.

Batch 2 then ran at the new rate: **8 claims from 19 content commits**, with four
commits (R405, R409, R410, R411) restating already-banked findings and recorded
as attestations.

### The negative ledger opens — five closed nodes

The AUDIT commit `9081877` is unusually valuable because it *names its victims*,
so closed routes could be banked before reaching the rounds that made them:

- `M.scheduled_margin_rung_squared` — **REFUTED** by `b22c356`. R410-D claimed
  the scheduled family carried a Johnson margin of the rung squared per cell;
  R411 found the scheduled mean overlap **is** the Johnson threshold identically,
  so the margin was a **dropped term**. Recorded also as a **refuted derivation
  step**: both endpoints are fine, the step is not. This is the case the schema's
  step-level standing exists for.
- `K.coding.margin_17_5_bits` — REFUTED (AUDIT F1). Priced against the antipodal
  **ladder** 2^100.44 when the census is the **crystal** 2^124.15. R400's
  2^109.47, R412's 2^111.1 and skeleton item 60 carry the same error, 15–24 bits
  optimistic.
- `K.coding.lossy_keystone_suffices` — SUPERSEDED by
  `K.coding.keystone_must_be_exact`. 409-D's "26.6 bits of slack" was the same
  ladder-vs-crystal error, and it inverted the *operational* conclusion: lossy
  suffices → must be essentially exact.
- `K.lattice.N0_at_most_524` — REFUTED (AUDIT F2). R399-C is retracted, yet
  R412-B's headline census silently re-imports it.
- `K.lattice.tiv_is_an_ntru_object` — SUPERSEDED by
  `K.lattice.ring_sis_not_ntru`. R413 named TIV an NTRU object; R417 corrected it
  to Ring-SIS. This is why `B.coding_lattice.ntru` was banked as a fenced ANALOGY
  in the spine — the wrong bridge is now attached to the claim that made it.

### Worth inheriting

**One AUDIT verdict is the most useful claim in the batch:**
`K.coding.residue_was_renamed_not_eliminated` — the architecture is honest on the
ideal side, but the combinatorial residue was not eliminated, it was **renamed
"the Keystone"**. That is what is actually left, against what the chain claims to
have removed.

**Several commits in this range have empty message bodies** (subject + co-author
only): R405, R408, R410, R411, R413. Their subjects are dense enough to mine, but
they are the first candidates for a `read_depth: NOTE` upgrade if anything
resting on them turns load-bearing.

---

## Batch 3 — `778113c` (write-up) → `c1f5f4a` (R376) — 2026-08-20

30 commits. **+6 formulas, +3 claims, +3 steps, +3 concepts.** Ran at the new
granularity: 3 claims from ~28 content commits.

### Saturation arrives, in the form the plan predicted

Most of this range is the **window / cylinder / gravity / sporadic** machinery of
R390–400, and `LANDING_DIGITAL`'s omission list retires all of it by name. So
almost nothing here is banked live: one claim,
`K.coding.cylinder_gravity_taxonomy_dissolved`, **REFUTED**, covers roughly ten
rounds of machinery in a single node. That is the right density for a dissolved
era — the value is "do not re-derive this", not the machinery itself.

This is the first batch where **Gate 2 did the work on its own**: the spine
already knew this era was dead, so the traversal only had to record the closure
rather than adjudicate anything.

### A deferred item closed

`M.dirt_demand_26_4` — R386-C's `N_0 <= 2^26.4` — is now **SUPERSEDED** by
`M.dirt_bound` (`N_0 <= 6`), with `killed_by: d98f100`. This is the first of the
three victims R425-D named. R386 also corrects R385-B's `2^126` in place, so that
slip never needs a node of its own. **Two of the three deferred victims remain:
R400 and R412.**

### The most valuable survivor

`K.coding.one_rung_suffices` (R389, machine-checked antitonicity): safety
propagates *upward* from a single rung, so the safety half needs exactly one grid
point. **The prize reduces to two integers** — `eps(129) > 2^-128` done,
`eps(130) <= 2^-128` remaining. It also states its own limit honestly:
monotonicity localises all difficulty and all dirt into the one rung but cannot
dissolve it, and rung 1 cannot be the base because its overflow *is* the attack.

### Two entries worth their fences

**`M.half_line_theorem`** (377-B) carries an explicit `fence: ARCHIMEDEAN` — it
is an input to char-0 *image* bounds and never a mod-p count. The round states
that fence itself, which is the corpus's ideal case: the author fenced it, so the
fence is recorded rather than inferred.

**`K.coding.T4_holds_for_almost_every_prime`** (R386) is **TERMINAL, not
refuted** — the distinction the schema exists for. The theorem is true and
verified (density `2^-58`), but `LANDING_DIGITAL` retires prime-counting Markov
arguments because *they say nothing about a named prime*, and the prize is posed
at a named field. Cite it freely as a density result; never build safety on it.

**`M.inverse_set_identity`** (377-A) turns out to be the parent of `M.reciprocity`
banked last batch — R419-A is 377-A applied to `T` itself. The step is now drawn,
so the derivation reaches back two batches.

---

## Batch 4 — `e916958` (R375) → `5db284b` (R356) — 2026-08-20

40 commits, roughly half of them LaTeX drafting (skipped — no new mathematics).
**+4 formulas, +4 claims, +3 steps, +3 concepts, +5 attestations.**

### The origin of the correction that reorganised everything

`K.coding.antipodal_pencil_is_not_extremal` (R362, synthesis at `71898c9`) is
**where the ladder→crystal correction was born**. Monomial pencils reading the
*middle* symmetric function of the complement beat the antipodal pencil, so the
census maximum is not the ladder. Everything downstream — the AUDIT's F1, the
17.5→2.4 bit margin collapse, R425's 24-bit dirt tightening — descends from this
one measurement.

The evidence record is worth reading: R368's n=32 run *confirmed* R365's closed
form for the antipodal image (3280 = (3^8−1)/2, exactly as predicted) **and**
found middle-e pencils above it. The prediction was right and the conclusion drawn
from it was wrong — a good illustration of why `null` is a required field.

### A mis-drawn edge, caught by the linter

I first linked that claim to `M.ladder_count` with **`contradicts`**, which made
two LIVE nodes contradict and failed lint. The linter was right and I was wrong:
**the ladder count is exact and stays live.** (3^{n/4}−1)/2 *is* the antipodal
pencil's count. What the claim narrows is its **role** — it is not the census
maximum. Re-drawn as `refines`, with the distinction written into the formula's
own `holds_when` so a reader meets it there.

This is the difference between refuting a formula and refuting a formula's scope,
and getting it wrong would have deleted a correct identity from the live graph.

### Also banked

- `M.peeling` (R369) — `e_j(T) = Σ_i (−1)^i e_i(X) e_{j−2i}(F)`, fibring every
  family over its pair-free cores. The structural parent of the pair-free
  discipline that runs through the whole later program.
- `M.exotic_dichotomy` (R356) — `K(mu_n)` has exotics iff `n` has ≥3 distinct
  primes. **At `n = 2^k` there are none**, which is a clean statement of why the
  2-power case is the tractable one.
- `K.coding.pigeonhole_collapse_machine_checked` (R370) — the one Lean-checked
  link in the chain. Its own review round corrected the docstring's "~127-bit
  pigeonhole room" to 2.3/3.4 bits, which is the same ladder-vs-crystal error
  appearing in a docstring.
- `M.grain` and `M.ladder_count` gained their originating attestations (R364,
  R365) — both were banked from `LANDING_DIGITAL` in the spine and now reach back
  to where they were derived.

---

## Batch 5 — `809b5ab` (R355) → `9a70cb5` (synthesis 303-325) — 2026-08-20

45 commits, a third of them Lean development. **+4 formulas, +4 claims, +4
bridges, +3 domains, +1 object, +4 concepts.**

### This is the range the unification lives in

Three new domains registered — `D.physics`, `D.dynamics`, `D.graph` — because
R342–350 is where the program deliberately reached outward, and the spine (built
from `LANDING_DIGITAL`, a deliberately narrow re-founding) had no vocabulary for
any of it. **The registries being open is what made this batch possible**; a
fixed six-domain list would have forced this material into the wrong bucket or
dropped it.

**Four bridges, and two of them are fences** — which is the point of typing them:

| bridge | type | why |
|---|---|---|
| `B.coding_dynamics.power_map` | ISOMORPHISM | the fold *is* a power map: full shift, lossless, no attractor |
| `B.coding_graph.sperner` | SHARED-MECHANISM | every cell's free orbit is its own Sperner layer |
| `B.coding_physics.crystal` | **ANALOGY, fenced** | vocabulary only — barred from theorem hypotheses, and there are zero occurrences of "crystal" in the Lean development |
| `B.coding_dynamics.lorenz` | **ANALOGY, fenced** | wrong bridge: ours is *anti*-Lorenz, so dissipative-chaos tools import nothing, and R348 proved the naive mixing form false |

The Lorenz entry is the pattern worth keeping: a cross-domain reading that looks
compelling, was tested, and failed. Deleted it gets re-invented; recorded with its
fence it stays dead, and the round even names the live replacement — the
*parameter* problem rather than the dynamics.

### On the unification itself

`K.coding.one_object_six_languages` records THE_UNIFICATION's claim — six
languages for one object — with the author's own framing that this is **a table of
contents, not a source of deductions**. The code-crystal coda is fenced as
explicit speculation in the commit itself. That self-fencing is the ideal case:
recorded, not inferred.

### Also banked

- `M.radical_law` (R352) — `K(mu_n) = K(mu_rad)^{n/rad}` by Galois degree count,
  verified on 13 orders. Reduces every order to its squarefree part, and feeds
  `M.exotic_dichotomy` from batch 4.
- `M.elias_edge` (R341) — rung 1 *is* the Elias edge, the design coincidence in
  its third independent appearance.
- `K.lattice.prize_is_certified_absence` (R349) — the field question in four
  registers (l∞-SVP, cube emptiness, ternary Ring-SIS, density-0.502 knapsack),
  every one of them **certifying absence rather than proving hardness**. That is
  what says which lattice tools apply and which (smoothing) must be refused.
- `K.coding.terminal_chain_machine_checked` — the `terminal-lean` development
  across five review rounds, with the Definition-2.8 bridge *proved* rather than
  assumed.

---

## Batch 6 — `401c68f` (synthesis 312-325) → `6d88bb7` (R288) — 2026-08-20

*(Cursor note: first `advance` call passed the batch's newest sha instead of its
oldest and moved the cursor one commit. Corrected to `6d88bb7`; no content was
affected, since the batch had already been read and written.)*

50 commits. **+4 formulas, +4 claims, +2 bridges, +1 domain, +4 concepts.**

### A helper bug, and why it mattered

`seedlib.c(killed=...)` stored a key called `killed`, which the linter never
reads — so a REFUTED claim silently lacked its `killed_by`. The linter caught the
missing field, not the typo, which is the right order. Fixed by giving `seedlib`
an explicit alias table (`killed → killed_by`, `why → why_closed`, `sup →
superseded_by`, …) so a batch script **cannot** store a key the schema ignores,
and normalised the six records already written.

Worth noting because it is the class of error that makes a corpus quietly wrong:
the write succeeds, the field looks present, and nothing points at it.

### The quantum divergence, closed as TERMINAL

Rounds 306–316 left the prize entirely for a qubit-factorisation reading.
`K.quantum.divergence_returned_almost_nothing` is **TERMINAL, not refuted**: the
session's own synthesis says it *"proved one thing and retracted three"*, R313
states plainly that this is **not an alternative to Shor and RSA is untouched**,
and R327's audit found it returned one channel, one framing and a mis-aimed
flagship.

The measurements are real (`M.bond_dimension_is_odd_part` — the period state's
bond dimension is the odd part of the period, RS states are `deg+1`), so the work
is cited freely and built on never. `B.coding_quantum.fri_is_qft` is banked as a
fenced ANALOGY pointing at that verdict.

### Two closures worth their nodes

- `K.coding.prony_rank_conjecture_refuted` (R323) — **refuted by the experiment
  designed to confirm it**: same section depth, opposite list size, and deep
  linear sections turn out degenerate (1001 agreement sets carrying one codeword).
  The cleanest kind of closure this campaign produces.
- `K.lattice.C0_and_northcott_closed` (R305) — `C_0 = 2^222.6` makes Northcott
  useless and refutes the heuristic resting on it. Kept because **the evaluation
  is what named the selection problem**, which is now `K.lattice.selection_problem_is_the_wall`
  (R300): the difficulty is not bounding the haystack but selecting from it.

### And one bridge that is not an analogy

`B.lattice_factoring.nfs` — the seam's lattice **is** the NFS polynomial-selection
lattice. R315 says the adjustment for factoring is exact, so this is an
ISOMORPHISM rather than a resemblance, and it is the second genuinely deductive
cross-domain bridge in the corpus.

---

## Batch 7 — `5ac03ff` (R287) → `a69c791` (R243) — 2026-08-20

50 commits, the **sphere-packing / kissing-number / Delsarte era**.
**+4 formulas, +3 claims, +2 literature records, +1 bridge, +3 concepts.**

`batch.py next` now prints the advance command with the batch's oldest sha, and
`advance` warns if it moved fewer than five commits — after batch 6's cursor was
set to the batch's *newest* sha and moved one commit instead of fifty.

### Forty rounds closed with a number

`K.coding.combinatorial_packing_route_is_dead` is **TERMINAL** and covers the
bulk of this range: Graham–Sloane pins the packing problem to a 3-bit window,
leaving the route **short by 108.6 bits**, and the machinery agrees from every
side — the full Delsarte LP on the signed-Johnson scheme (18 classes, exact orbit
decomposition), the exact clique computation, and level-1 SDP which **is**
Delsarte by Schrijver's identity.

TERMINAL rather than REFUTED, and the distinction is the whole point: every one of
those computations is correct and worth citing. What is dead is the *route*.
`LANDING_DIGITAL` retires design/Fisher/Johnson counting as proved vacuous, so
Gate 2 confirms the closure from the other end.

### A terminology fact worth a node

`M.rung_is_eta_n` — the rung is `eta * n`, the literature's gap-to-capacity in
integer units. The campaign's own note is exact about it: **"we introduced the
name, not the object"**; `eta` is ABF26's and the integer index is nobody's.
Recorded because a corpus that cannot tell a coined name from a coined object
will eventually claim credit for the wrong one.

### Two `[NOT FOUND]`s with reasons

- `L.green_character_sums` — the Green/character-sum literature gives **zero**
  leverage, *for a nameable reason*: companion matrices are a conjugation, so the
  machinery sees nothing the orbit structure already gives.
- `L.mason_abc` — Mason/abc is **vacuous** here because torsion support defeats
  it, so arrow B of the Ritt program dies while arrow A survives at rank ≥ log₃T.

A negative with a mechanism is worth far more than a bare one, and both of these
carry theirs.

### And a physics bridge that is not decoration

`K.physics.signs_vanish_at_a_lee_yang_point` (R284–285): the signs disappear
exactly at `x = 1/2`, which is a **Lee–Yang transition**, and the campaign's
weight `q = 0.5` sits on it. Banked as SHARED-MECHANISM rather than ANALOGY —
this explains *why the half is the extremal point* rather than merely resembling
a physical phenomenon.

---

## Batch 8 — `594cf11` (R242) → `3e1a0a4` (R190) — 2026-08-20

55 commits, the **gate / crystal-fibre / Siegel-unit / adelic** era.
**+6 formulas, +2 claims, +1 bridge, +4 concepts, and the first quarantine entry.**

### The orthogonal case, handled as the plan says

This is the first range the spine can neither confirm nor retire.
`LANDING_DIGITAL`'s omission list **names** the window/cylinder/gravity taxonomy,
the codeword-routing detour, prime-counting Markov, design counting and sporadics
— it says nothing about the gate chain. So Gate 2 returns "orthogonal", which the
plan calls the dangerous case.

Handled as written: **bank the self-contained mathematics, quarantine the
chain-as-a-whole.** Six identities went in live because each stands alone and
nothing later contradicts them:

- `M.valuation_is_tree_metric` (208-A) — `v(ζ^a − ζ^b) = 2^{v₂(a−b)}`. **The
  entry valuations *are* the dyadic tree metric**: the arithmetic and the tree are
  one distance, not two. This is the ancestor of the spine's `M.merkle_depth`, now
  stepped.
- `M.graeffe` (242) — the Pell norm **is** the root-squaring transform, so the
  descent is classical Graeffe rather than a new operation. Stepped into
  `M.half_adder`: root-squaring is what squaring-is-doubling does to the
  generating polynomial.
- `M.parseval_bound` (239), `M.dispersion_torus` (196-A, Dirichlet's unit theorem
  supplying the topology), `M.cube_local_max` (190-A, **local** maximality only —
  recorded as the step's hypothesis), `M.crystal_fiber_pure` (205-B).

The quarantine entry states the question that would settle it: **are R224's "two
gates" the same obligations as `LANDING_DIGITAL`'s Keystone and TIV, or different
ones?** — and names where to look (R417, the merge commit that adopted
`LANDING_DIGITAL`). That is a commit I have already passed, so this is resolvable
without waiting.

### A rate worth knowing before reading this range

`K.coding.gate_era_correction_density`: R210–231 corrects itself roughly every
third round — a mis-graded 2^230 threshold, a factor-2 conflation, a *void* 32-bit
softening, a scope error, and a sign-versus-field-condition confusion. Banked as a
claim because it is the honest reading instruction for the whole era: **assume the
next round revised it.**

### And one genuine unification

`K.cyclotomic.both_halves_live_in_one_group` (R219): every object in both halves
lives in the **cyclotomic Siegel units**, and R221 identifies both completions of
that group as the Chambert–Loir adelic equidistribution setting. The 187–211
synthesis counts twenty-six proved reductions ending there. Bridged
`D.cyclotomic ↔ D.dynamics` as SHARED-MECHANISM.

### Quarantine resolved, same session

R417's merge commit answers it in six words: **"Keystone re-founded digitally
(K1+K2)"**, plus *"TIV corrected to Ring-SIS/SWIFFT"*. So the gate chain was
**superseded, not refuted** — `K.coding.gate_chain_refounded_digitally`.

The distinction is the whole value of the batch: the analytic machinery of
R190–242 was correct enough that **its identities survive live**
(`M.valuation_is_tree_metric`, `M.graeffe`, `M.parseval_bound`,
`M.dispersion_torus`, `M.crystal_fiber_pure`), while **its architecture did
not** — the two gates became the digital K1 and K2, and the field question became
TIV as Ring-SIS. An era is worth its identities, not its framing.

Quarantine back to empty.

---

## Batch 9 — `cd7926e` (R189) → `9456a47` (R140) — 2026-08-20

60 commits, the **geometric / Littlewood-Offord / Sperner** campaign.
**+6 formulas, +3 claims, +2 bridges, +3 literature records, +1 object.**

### The distinction the earlier corpus got wrong, finally with a source

R142's `THE_ANSWERS.md`: **the two Grand Challenges have different answers,
exactly one rung apart.** That is the origin of the `δ*` confusion that cost v1 a
factor of 2^128.8 — banking a *list-decoding* threshold as an *MCA* threshold.

`O.delta_star.LD` is now registered as kin to `O.delta_star`, with the `NOT:` line
naming the confusion at the point of definition, and `M.two_challenges_one_rung`
records the separation. R366 (batch 5) already fixed the offset at exactly one
tree level, so the two ends agree.

**This is the payoff for typing objects.** The error is now unrepresentable: a
claim about `O.delta_star.LD` cannot be silently used as one about
`O.delta_star`, because the linter checks kin compatibility.

### The census's classical name

`K.combinatorics.crystal_is_the_littlewood_offord_extremal` (R160, R183, R186):
both terminal statements **are** Littlewood–Offord problems, the crystal is the
**Erdős/Sperner extremal layer** with the rate picking the layer, and the Boolean
lattice, the cellular automaton and the Sierpinski curve are *one object* — Lucas
being what draws the gasket. Bridged `D.coding ↔ D.combinatorics` as an
ISOMORPHISM, on the proof path.

This is the most useful kind of entry the corpus can hold: it names the classical
problem the census actually is, so the literature becomes searchable.

### Six routes closed with one claim

`K.coding.elementary_routes_priced_and_closed` is TERMINAL and covers: the
log-convexity mechanism (R188, refuted **by measurement**), the compression lemma
(R165, likewise), naive symmetrisation (R161, killed by a rung-1 counterexample),
plurality moments (R144-B, void at *every* order), the naive fibre tower (R168,
loose by 2910×), and the limit LP (R158, infeasible at n ≥ 48).

Note how many died by *measurement* rather than argument — R5 in the method claim
(*"claims here die from being written in full or run at n = 16, 32"*) is visibly
true of this range.

### Three literature verdicts, all with mechanisms

Kleitman/Kruskal–Katona **vacuous** (the shadow machinery bounds the wrong
direction for this layer, and the reason corrected R182's dictionary); Coulangeon
**partial** (the design machinery runs the cold direction, which is ours, but does
not reach the hot side); Li–Wan **found but redundant** (its key quantity *is* the
campaign's Theorem A).

---

## Batch 10 — `5ab2a82` (R139) → `f6e0e0b` (R88) — 2026-08-20

60 commits. **+7 formulas, +3 claims, +2 bridges, +2 literature, +1 object.**

Best find: `M.residual_is_one_number` — the whole arithmetic residual of the
safety half is a single number, `rho_sigma(p-nonzero) <= 6.2147`, from the 111–131
synthesis. **It survives 300 rounds unchanged and reappears at HEAD**: R429
computes the allowance as `2^2.851 = 7.2147 = 1 + 6.2147` exactly. A number that
old and that stable is the opposite of the volatile ones the corpus is built to
track.

Also: `L.dvornicich_zannier` — the ternary criterion **is** the classical problem
of *sums of roots of unity vanishing modulo a prime*. R96 reads them and finds the
gap **structural and doubly forced** by the prize's own hypotheses, so the
literature names the object without closing it. And
`K.complexity.sos_and_pc_cannot_capture_divisibility` — a genuine proof-complexity
**barrier**, not a hard route: SoS and Polynomial Calculus provably cannot capture
divisibility, which is the shape of every condition in the chain.

---

# CHECKPOINT (planned, after batch 10)

**433 / 3669 commits (12%).** Lint clean. Counts: 64 claims, 93 formulas, 43
steps, 22 objects, 53 concepts, 10 domains, 16 bridges, 8 literature records, 14
closed nodes, 0 quarantined (1 raised, 1 resolved same session).

### Does `ask` beat grepping the notes? — Yes, and demonstrably

Query *"what is the census and is the margin safe"* returns, in order: the
**REFUTED** `margin_17_5_bits` **marked refuted**, then the live
`census_target_is_crystal` — i.e. you see the wrong answer *labelled wrong*
rather than not seeing it. Alongside: four closed-nearby nodes each with its
`killed_by` commit, and the relevant literature. Grep gives you the 17.5 figure
with no indication it died.

`independence(M.crystal_count)` = **4 independent of 4 paths** —
*"genuinely independent confirmation"*. `derivation(M.dirt_bound)` = **1
independent of 5** — five paths that all funnel through the same
`M.budget + M.crystal_count` hop, correctly reported as *not* independent. This is
the query v1 could not express, and it is working.

### Quarantine rate — healthy

One entry raised (the gate chain), one resolved in the same session. The gates are
biting without blocking: the linter refused 17 orphan claims in the spine, 9 more
in batch 1, a mis-drawn `contradicts` edge in batch 4, and a mis-keyed `killed_by`
in batch 6.

### Budgets — one is on track to overshoot

| registry | now | budget | note |
|---|---|---|---|
| domains | 10 | 12 | fine |
| objects | 22 | 80 | fine |
| concepts | 53 | 100 | **watch** |
| formulas | 93 | 250 | **on track to overshoot** |

At 12% of history, 93 formulas extrapolates linearly to ~775. Saturation will cut
that hard — batches 3, 7 and 8 were already mostly closures — but linear is not
the right model and I should not assume saturation rescues it.

**Mitigation, from here:** prefer attestation over new formulas whenever a round
restates an identity already banked, and run a formula-consolidation sweep at
batch 20 rather than waiting for the cap. The rule that a formula is atomic stays;
what needs discipline is not minting the *same* identity twice under two rounds'
notations.

### Defect found and fixed at the checkpoint

`ask` was returning **all eight** literature records for any query — the filter
`q & tokens(about)` fired on any shared token in an id like `C.vanishing_sums`.
Replaced with a real relevance score. The same query now returns
`L.dvornicich_zannier` (0.167) and `L.prime_power_tiling` (0.10) and nothing else.

### Verdict: continue

The design is doing what it was built for, the failure modes it targets are being
caught in my own work, and the cost is ~10k tokens per 50-60 commits. Continuing
to genesis.

---

## Batch 11 — `1a31856` (R87) → `9cd0363` (R31) — 2026-08-20

70 commits, the **crystallography / physics-transfer** era — where "information
crystals" came from. **+5 formulas, +3 claims, +4 bridges, +4 concepts, +1
quarantine.**

### A contradiction, quarantined rather than reconciled

R62 calls the fold **nilpotent** — zero entropy, 2-adic contraction, cosets as
cylinder sets. R348 (banked in batch 5) calls it a **lossless power map** — full
shift, no attractor, anti-Lorenz. **Zero entropy and full shift cannot both
describe one map in one metric.**

The obvious reconciliation is the angular/radial split from R97: contraction in
the q-adic *radial* direction, full shift in the multiplicative *angular* one. It
is probably right — and it is **my inference, not either round's statement**, so
banking it would be exactly the plausible-bridge move this corpus exists to
refuse. Quarantined with the question (*in which metric is each statement made?*)
and the two single-file commits to read.

This is the first genuine cross-batch contradiction the traversal has produced,
286 rounds apart, and it was caught by the graph rather than by memory.

### Four bridges, spanning the full range of the type system

| bridge | type | |
|---|---|---|
| `B.coding_dynamics.rule60` | **ISOMORPHISM** | the crystal **is** a row of Pascal mod 2 — Rule 60's orbit, additive as ours must be (only 8 of 256 elementary rules are, so Rule 30 was the wrong picture) |
| `B.coding_physics.crystallography` | **SPECIALIZATION** | systematic absences, extinction groups and Wilson statistics translate exactly onto band vanishing |
| `B.coding_physics.grem` | **SHARED-MECHANISM** | REM is the random domain, GREM the smooth one with the fold tower as hierarchy; the residual sits in the **frozen** phase |
| `B.coding_physics.holography` | **ANALOGY, fenced** | wrong bridge: `q log2 p = n` exactly, so the relation is *capacity*, not an area law, and the Bruhat–Tits tree has the wrong boundary |

### The most useful closure in the batch

`K.physics.crystallography_reaches_johnson_and_stops` — **crystallography's own
upper bound IS the Johnson bound**. The discipline that already solves *"infer the
structure from which reflections vanish"* was exactly the right thing to ask, its
four techniques come back three saturated and one needing an input the domain does
not supply, and crystallography's own verdict (R56) is that **absences are not
enough**.

TERMINAL: a genuinely useful translation that terminates precisely where the
archimedean place is exhausted. That two independent disciplines stop at the same
radius is the strongest evidence in the corpus that the radius is real.

Also `K.physics.sporadics_are_stealthy_hyperuniform_not_quasicrystals` — R33 said
quasicrystals, R34 corrected it to stealthy hyperuniform glasses in the very next
round. The corrected identification is banked *with the wrong one named*.

---

## Batch 12 — `de7c4f6` (R31) → `a9100fa` — 2026-08-20

200 commits, and **the regime changes here.** Everything older than round 31 is a
different working style: hundreds of small `notes:` / `Domain:` / `WIP` /
`experiments:` commits rather than one dense round per commit. Density per commit
falls by an order of magnitude, so batches from here run at 200–300.

**+5 formulas, +3 claims, +1 literature, +3 concepts.**

### The founding results

`K.coding.mca_up_to_capacity_is_disproved` — **MCA up to capacity is DISPROVED,
and the smooth domain is the mechanism.** Round 1 proves the unsafe half
unconditionally and reduces the safe half to a single radius. That is the whole
programme's starting point, and the shape has held for 429 rounds: an attack side
that closes early and a safety side that is one radius.

`M.two_functors` (R17) — the tower carries exactly two functors, radial (the fold)
and angular (Galois), **and the granularity is a theorem rather than a modelling
choice**. This is the origin of `C.angular_radial` and of R97's later "angular =
Galois, radial = fold", now stepped into `M.butterfly`.

`M.square_root_line` (R23) — *the prize IS the square-root line, and the barrier
is the ratio of two square roots*. Stepped into `M.sqrt_barrier` (R101), which
sharpens it to **0.50 bits below sqrt|F|**. Eighty rounds apart, same object,
better constant — the kind of chain the formula graph exists to make visible.

### A supersession found by reading backwards

`M.coboundary_holography` — *"holography lands exactly; flat primes = Mersenne
divisors"*. Superseded by R69's `M.holography_is_capacity`, banked last batch:
`q log2 p = n` exactly, so the relation is **capacity, not an area law**, and the
Bruhat–Tits tree has the wrong boundary.

Worth noting what is *not* refuted: the Mersenne-divisor observation stands. Only
the holographic framing around it dies. Recorded that way, because deleting the
whole node would lose a correct arithmetic fact.

### Two barriers, both still live

`K.complexity.pte_is_the_barrier_on_both_sides` (R27) — PTE appears on *both*
halves, and the blocking instrument meant to get past it is itself blocked by an
NP-hardness result. Together with `K.complexity.sos_and_pc_cannot_capture_divisibility`
(batch 10), the corpus now holds two independent complexity-theoretic barriers,
and neither has been retired by anything later.

Also `K.coding.moment_method_closed_with_an_exact_criterion` — TERMINAL, closed in
*both* forms (P-M1 at R14 and the conditioned second moment at R88), so the method
never needs re-running: cite the criterion.

---

## Batch 13 — `2ebb184` → `1431201` — 2026-08-20

300 commits, the **harith / accident-count / crystal-spectroscopy** era — the
earlier programme, before the prize rounds. **+4 formulas, +3 claims, +2 bridges,
+3 literature, +1 domain, +1 object.**

### The scoping fact the whole programme answers

`K.coding.the_prize_intends_reading_A` — determined **from the source**: the prize
intends a **given field**, and "every code" over it. Not a family statement, not
an average over fields.

That is why `K.coding.T4_holds_for_almost_every_prime` is TERMINAL rather than
live, and the two are now linked. I first drew that edge as `contradicts`, which
is wrong — the theorem is *true*. What reading A bounds is its **sufficiency**.
Re-drawn — and the *second* attempt was wrong too: `refines` is a support edge, and
the linter refused a LIVE node leaning on a TERMINAL one. Correct on the third try:
the edge belongs on the **closed** node, pointing at the reason it is closed. T4
now carries `about → reading A`, and its `why_closed` names the claim.

Getting this wrong in the other direction is how a corpus ends up either deleting
a correct theorem or quietly treating it as a proof.

### A kin pair that must not be conflated

`O.harith` (the accident count, this era's "wall") is registered kin to `O.N_0`
(the later dirt count) with an explicit `NOT:` — **they are different objects**.
One counts arithmetic coincidences, the other ternary ideal vectors. Related in
spirit, and bounds do **not** transfer between them without re-derivation. The
step from `M.period_unit` to `M.dirt_observable` carries that as its
`introduces_hypothesis`.

This is the same shape as the `δ*` error, caught before it could happen rather
than after.

### Four routes closed, one of them against a whole class

`K.harith.accident_count_barriers` is TERMINAL and covers: the almost-periodic
(Bohr) route — *the trivial bound in disguise*; the fourth-moment route — closed,
and it **caught a tautology in the campaign's own measurements**; sign coherence —
a **no-go against a whole class of proofs**, the strongest of the four; and JL/RIP
— addressing **the wrong axis entirely**, which is now a fenced ANALOGY bridge to
`D.signal` rather than a lingering idea.

The live signal-processing bridge is worth keeping: mutual coherence zero, Nyquist
exact, so **an arithmetic accident is aliasing rather than noise**, and accidents
read as undetected errors.

### And a number that stood

`M.hard_cap`: `v_0 = pi^2/9` **exactly**, with the trace pinched two-sided — and
the wall survives its most credible published attack by **75 bits**, with the
resonance-method lead retired by measurement.

---

## Batch 14 — `cbb2370` → `5f205e5` — 2026-08-20

350 commits, the **harith / QFT-transfer** era. **+3 formulas, +3 claims, +2
bridges, +3 concepts, +1 quarantine.**

### The round-number collision, found in the data

This batch's rounds are numbered **R254–289**. So are the ones in batch 7 — the
kissing catalogue, the Musin cap, the Baker certification, the parity
supersession. **They are different tracks.** Batch 7's are the prize programme;
these are the earlier *harith* programme, committed months before. Same numbers,
unrelated content.

Nothing is mis-banked: every node is anchored to a commit, so the two sets never
touched. But this is the concrete vindication of dropping round numbers as
bookkeeping — a corpus keyed on "R254" would have silently merged two unrelated
research tracks, and the merge would have looked clean.

Recorded as a quarantine entry that is a **reading warning** rather than an open
question: when a source cites a bare round number, resolve it by commit date
before trusting the reference.

### A methodology this corpus is a coarser version of

`K.method.absence_is_graded_not_binary` (R261, harith): the earlier programme
graded absence into **ten kinds with attested exemplars and six discrimination
tests** — refuted, not-posable, *refused at typing*, not invoked, not supplied.

My `REFUTED / TERMINAL / SUPERSEDED / UNVERIFIED` split is a blunter version of
the same instinct, and the source is worth knowing about: this programme had
already worked out that *"we do not have it"* must never be one undifferentiated
verdict.

### Three physical pictures, one kept

`K.physics.tower_is_a_ttn_not_a_mera` — the tower is a **tree** tensor network,
and the missing disentanglers are what make the banked flatness flat. Meanwhile
R259 demotes the de Sitter triple identity to a **fenced rhyme** keeping only its
rate (the two deltas are different objects), R262 finds exactly **one spent loop**
in the LQG inventory, and R276 **refuses the holography name outright** while
banking the underlying three-legged fact without it.

That last move — *bank the fact, refuse the name* — is the same discipline as this
corpus's fenced bridges, arrived at independently.

### And a finding that is a mixture

`K.coding.gamma_is_gauge_on_words_and_a_dial_on_configurations`: gamma is
unobservable on words and controlling on configurations, and **the mixture IS the
finding** rather than a defect in the measurement. Recorded with its evidence,
whose null was full invariance.

---

## Batch 15 — `3f2d5e8` → `0ebdac1` — 2026-08-20

400 commits, the **harith accident-count** era. **+5 formulas, +3 claims, +1
bridge, +2 concepts.**

### The origin of TIV, three hundred rounds early

`K.lattice.a_sporadic_is_a_short_lattice_vector` — *a sporadic solution **is** a
nonzero short lattice vector*, in dimensions 16 and 32. That single
identification is where the entire lattice framing begins, and it is what
eventually becomes the ternary ideal vector of `Q.tiv`. Stepped into
`M.weight_floor`: the short-vector reading is what makes a lattice minimum apply
at all.

Reading backwards makes this legible in a way reading forwards would not — the
node at HEAD (`TIV ∈ NP`, Ring-SIS, decidable) now has a visible ancestor 300
rounds back that says only "this is a short vector".

### The one classical technique that fires

`K.coding.the_fibre_is_a_constant_weight_code` — the fibre **is** a
constant-weight code, so the packing bound **is** its Johnson bound, and the
Delsarte improvement on it is a THEOREM with **exact rational dual witnesses at
all 98 cells**. Schrijver's SDP level 1 provably adds nothing, confirmed here and
again independently at prize-track R272.

Two tracks, months apart, running the same computation and getting the same
answer, is the strongest form of attestation in the corpus.

### A retraction worth reading twice

`K.harith.four_closures_and_a_circular_retraction` is TERMINAL and covers four
dead ends, but one of them earns its own note: a local recursion **verified at 13
of 50 cells and was CIRCULAR at the other 37**. Partial verification concealed
it entirely.

That is a warning the corpus should carry explicitly, and it is exactly why
`verified_how` records *scale* rather than a bare "verified".

### Also

`M.gamma_is_w_over_n` — gamma = w/n, so **w = 2 is the strongest end**: a bound
there gives every gamma, Johnson included. Stepped to `M.rung_is_eta_n`, since the
rung and gamma are the same gap in two normalisations.

`B.coding_chemistry.huckel` — the syndrome **equals** the Hückel energy, and the
conclusion does *not* follow: the crystal is **not** aromatic and no one-body
translation-invariant reading survives. Fenced so the energy identity is not
re-imported with aromaticity attached.

---

## Batch 16 — `5280bca` → `60d0458` — 2026-08-20

450 commits, the **"Domain" physics-dictionary** era. **+5 formulas, +3 claims,
+1 bridge, +3 concepts.**

### An era that dismantled itself, honestly

This range builds a complete physical reading of the domain — particles, gravity,
Lorentz structure, instantons, branes, cosmological constants — and then **audits
it to nearly nothing**: the particle table has **no fermions**, there is **no 137
and none should exist**, mirror symmetry **dies twice**, Langlands is GL(1) and
already spent, and the validation table has **no load-bearing row** because
flatness is *a fit or a tautology*.

`K.physics.the_toe_dictionary_has_no_referents` is TERMINAL and records that
verdict. `B.coding_physics.toe` is the fenced bridge, with the fence naming what
survived.

**What survived is banked as mathematics, not physics** — and it is not nothing:

- `M.fold_is_symplectic_reduction` — the fold **is** linear symplectic reduction
  by Z/2, with **frequency parity as the moment map**. The fold as a group
  quotient rather than a map someone chose.
- `M.radial_filtration_is_v2` — the fold network's radial filtration **is** the
  `v₂` filtration. Stepped into `M.valuation_is_tree_metric` from batch 8: three
  eras, one filtration.
- `M.shell_is_ramification_depth` — the shell **is** the ramification depth at 2.
- `M.honest_completion_is_Z2` — the honest completion is `Z_2`; the continuum adds
  nothing.

### The barrier worth the whole batch

`K.cyclotomic.no_finite_place_only_proof_can_exist` (R44) — the adelic payoff is a
**prohibition**: no proof of the accident bound using only the finite places can
exist. A barrier on **proof shape**, not a difficulty.

That is the third independent barrier in the corpus (with PTE and SoS/PC), and it
is the one that explains a pattern visible across the whole traversal — why the
archimedean place keeps reappearing in a programme that would plainly rather work
digitally.

### And an absence with a proof

`K.physics.the_absence_of_boosts_is_a_theorem` — there are no boosts, and this is
a theorem, not a poverty of the model: the ultrametric's isometry group has none.
An absence with a proof is the only kind worth recording.

---

## Batch 17 — `089f218` → `8de6cf3` — 2026-08-20

500 commits, the **Conj:SA / self-averaging / excess** era — *this is the material
v1's ledger was scoped to* ("sections 00–13, through self-averaging").
**+6 formulas, +3 claims, +2 literature, +3 objects, +1 bridge.**

### Where v1's wrong rows came from

`K.census.h_max_equals_2_is_false` — **h_max = 2 at every n = 2^v is FALSE**:
h_max = 3 at n = 1024, p = 1492993, **with the witness exhibited and verified**.
v1's own schema notes that the `h_max` target moved *four times*; here is the
commit that settled it, and it settled it with a single counterexample rather than
more estimation.

Its evidence record states the scale honestly: *one witness, exhaustive search not
needed, because one counterexample settles a universal claim.* That is the right
shape for a refutation and the wrong shape for a confirmation, and the field
records which it is.

### A third counting object, kept apart from the other two

`O.Exc` is registered kin to **both** `O.harith` and `O.N_0`, with a `NOT:` saying
plainly that it is a **third, distinct** counting object. Three eras, three counts,
routinely conflated in prose. Bounds do not transfer.

### The structural result of the era

`K.census.conj_SA_is_beyond_every_pointwise_bound` — Conj:SA is a **large-values**
estimate, and the pointwise ceiling `n^3 log n` **is** the interval, so the
conjecture lies strictly beyond *every* pointwise bound. It also has an exact
incidence form: `Conj:SA ⟺ I(Q_G, L(Q_G)) = O(N)` on an explicit **self-dual**
point-line configuration, measured at n = 128 and 256.

Saying in advance that no pointwise method can close it retires a whole class of
attempts — the same service `K.coding.counting_is_vacuous` performs for the later
programme.

### A literature verdict that reads very differently now

`L.padic_newton_polygon_sweep` — the p-adic Newton-polygon method was ruled
**structurally inapplicable**, for a stated reason: *"the ramification is backwards
— 2 is totally ramified."*

**The later digital programme makes that exact fact its central theorem.** Same
observation, opposite conclusion, ~300 rounds apart. I have recorded both without
adjudicating: they are about different objects (`O.Exc` vs the pencil families),
so this is not formally a contradiction — but it is the single most interesting
thing the backwards traversal has surfaced, and it is now visible in one place.

### And the era's reading instruction

`K.census.the_self_averaging_programme_corrected_itself_repeatedly`: a sup/mean
computed against the wrong divisor, an off-diagonal half that was circular, a
proposed salvage refuted by its own run, and a clustering bound that closed with a
proof **going the other way**. This is why v1's rows from this era could not be
trusted without re-attestation.

---

## Batch 19 — `a1d1421` → `d083cd1` (GENESIS) — 2026-08-20

412 commits, the **condensate / gas / Lean-formalisation** era, ending at the
repository's first commit. **+6 formulas, +3 claims, +1 object, +2 concepts.**

### The programme's own meta-law

`K.method.identities_survive_mechanisms_die` — written at Findings §14 against a
**twelve-item retraction ledger**:

> **Identities survive, mechanisms die.**

Exact relations keep their value across reversals; the explanatory stories built
on them do not. That is the empirical case for this corpus's central design
decision — a **fine-grained mathematics ledger and a coarse claim ledger** — and
the programme reached it by itself, from its own retraction history, before any of
this was built.

Everything the traversal saw supports it. The eras that dissolved
(cylinder/gravity, the gate chain, the TOE dictionary, the sphere-packing route)
lost their *architecture* and kept their *identities* — `M.valuation_is_tree_metric`,
`M.graeffe`, `M.fold_is_symplectic_reduction`, `M.parseval_bound` are all still
live, banked out of eras that were otherwise closed.

### Genesis still reaches HEAD

`M.subset_sum_law` — the exact `3^{s/2}` subset-sum law, Lean-formalised in the
repository's **first week** (Corollary C.7). It is the ancestor of
`M.ladder_count = (3^{n/4} − 1)/2`, still live at HEAD 3669 commits later, and the
step is now drawn.

The very first mathematical content in the repository is still load-bearing. Two
further genesis-week results are Lean-checked and unconditional: `M.E_C_exact`
(`E_C = 15s³ − 45s² + 40s`) and `M.K_growth_logarithmic`.

### And a correction to the literature, immediately fenced

`K.cyclotomic.a_lam_leung_overstatement_corrected` — the converse holds on 2-power
domains, which **corrects a Lam–Leung overstatement**; it is FALSE in general with
a sharp classification of which `s` admit it; and it is characteristic 0, so it
does **not** prove the `F_p` formula. Correcting the published literature and
fencing your own correction by characteristic, within three commits.

### One more defect, caught at the last batch

Commit `fd2af4b` touches only `experiments/condensate_exact_formula.py`, and
`seedlib` filtered provenance files to `.md`/`.lean` — so `file` came back empty
and six records were written with unusable provenance. The linter refused all six.
`seedlib` now accepts `.py`/`.tex` **and raises** if a commit yields no citable
file, rather than silently writing an empty string.

---

# BACKFILL COMPLETE — `d083cd1` (genesis) reached

**3669 / 3669 commits, 19 batches, lint clean with `--anchors`.**

| | count |
|---|---|
| claims | 91 |
| formulas | 133 |
| derivation steps | 64 |
| objects | 27 |
| concepts | 78 |
| domains | 11 |
| regimes | 4 |
| bridges | 27 |
| literature records | 14 |
| closed (REFUTED / SUPERSEDED / TERMINAL) | 20 |
| quarantined | 2 |

**Budgets held.** Formulas landed at 133 against a budget of 250 — the batch-10
checkpoint worried they would overshoot on a linear extrapolation to ~775, and
saturation cut it as the plan predicted. Objects 27/80, concepts 78/100, domains
11/12.

**Mode switched to `incremental`.** The watermark is the starting HEAD. New
commits are now processed **forward**, oldest-first — correct precisely *because*
the history is banked, so a new retraction applies to a node that already exists.

### What the traversal caught in its own work

The gates fired on me, repeatedly, and that is the evidence they work: 17 orphan
claims in the spine and 9 more in batch 1; `G.prize` carrying `n = 2^20` when it
is 256 (SPINE-REVISION 1); a claim granularity 4× too fine until flagged; a
`contradicts` edge that should have been `refines`; a `killed` key the schema
never reads; an edge drawn in the wrong direction twice before the linter forced
the third, correct version; and provenance with an empty filename.

None of those would have been caught by a corpus that recorded what commits said.

### Still open

- **2 quarantine entries** — the fold's entropy (nilpotent at R62 vs full shift at
  R348, probably the angular/radial split but *not stated by either round*), and
  the round-number collision between the prize and harith tracks (a reading
  warning, not a defect).
- **242 unpinned anchors** — by design; pin lazily when reasoning about a claim.
- **153 PROVED/THM nodes at `read_depth: COMMIT`** — candidates for upgrade to
  `NOTE` if anything resting on them turns load-bearing.

---

# PHASE 3 — connectivity sweep

The backfill's own claim — *"the graph is a graph this time"* — needed measuring
rather than asserting. Measured, it was **not yet true of formulas.**

| type | nodes | isolated before | after |
|---|---|---|---|
| claim | 91 | 1 | **1** |
| formula | 133 | **32** | **1** |
| concept | 78 | 9 | 0 |
| object | 27 | 2 | 0 |
| **total** | 388 | 72 (19%) | **31 (8%)** |

*(v1: 304 of 938 claims, 32%.)*

**The lint invariant only covered claims**, so claims came out at 1/91 while
formulas — never checked — came out at 32/133. Every formula was correctly
*banked*; a quarter of them were never *connected*. The rule "drawing the edges is
the work" was enforced on one node type and not the other.

Fixed by drawing **28 real derivation steps** (not filler — each is a relation the
sources state), attaching the 9 unused concepts to formulas that use them, and the
2 unused objects to the formulas that define them.

One of those steps was refused: `M.coboundary_holography → M.holography_is_capacity`,
because a LIVE step may not derive from a SUPERSEDED node. The linter was right and
the step was both redundant and invalid — supersession is already recorded by the
`superseded_by` field, and re-stating it as a derivation would have made a dead
node look load-bearing.

**`connectivity()` is now part of `notices`**, reported by type on every lint run,
so this is measured continuously instead of by an ad-hoc script at the end. It
counts a node connected if anything points at it **by edge or by field** — object,
concepts, domains, holds_in, kin, states, superseded_by, a symbol binding, a step,
or a literature record's `about`.

`literature` and `bridge` rows are reported separately rather than as orphans:
they are leaves by design, retrieved through the `literature`, `bridges` and
`domain_map` tools rather than by being pointed at.

**Residue: 2 genuine isolates out of 388.**

---

# PHASE 3 — the query surface, tested and repaired

Two defects, both found by actually running the tools rather than by reading them.

**1. Registry rows outranked real content.** Asking *"can a counting or
second-moment argument prove safety at capacity"* returned `C.second_moment` and
`C.littlewood_offord` above the claim that answers it. A concept's gloss is one
short line, so raw Jaccard scores it higher than a full claim. Fixed with a
type weighting — claims and formulas at 1.0, registry rows at 0.4–0.5. The same
query now returns, in order:

1. `K.coding.counting_is_vacuous` (PROVED/LIVE)
2. `K.coding.second_moment_blind` (PROVED/LIVE)
3. `M.census_factorization` (PROVED/LIVE)
4. `K.coding.moment_method_closed_with_an_exact_criterion` (PROVED/**TERMINAL**)

The two negative theorems, then the identity, then the closed route with its
status visible. That is the answer, and it is the answer grep cannot give.

**2. Three tools were documented and never registered.** `bridges`, `domain_map`
and `concept` were in the plan's tool list and absent from `TOOLS`. Now
implemented — 32 tools.

`concept` is the one that matters for the unification: `C.fold` returns 4 claims
and 6 derivation steps across coding, p-adic analysis, physics and dynamics. **A
concept appearing across several domains is where the unification actually
lives**, and that is now a query.

### The bridge census

27 bridges: **7 ISOMORPHISM, 2 SPECIALIZATION, 9 SHARED-MECHANISM, 9 fenced
ANALOGY.**

The nine fences are the corpus's most distinctive asset — nine cross-domain
readings that looked compelling, were tested, and failed, each recorded with the
reason:

| bridge | why it is fenced |
|---|---|
| `ntru` | rank-1 ideal vs rank-2 module — the attacks do not transfer |
| `lorenz` | ours is *anti*-Lorenz: lossless, no attractor |
| `holography` | `q log2 p = n` is capacity, not an area law |
| `rip` | JL/RIP constrain the wrong axis |
| `huckel` | the energy identity holds, the aromaticity conclusion does not |
| `crystal` | vocabulary only — zero occurrences in the Lean development |
| `desitter` | only the rate survives; the two deltas are different objects |
| `toe` | dismantled by its own audit |
| `fri_is_qft` | exact enough to compute with, not a proof route |

Deleted, each of these gets re-invented. Recorded with its fence, each stays dead.

---

# IMPROVEMENT 1 — coverage honesty

The traversal **read** all 3669 commits and **banked from 201 of them (5.5%)**.
That is a defensible ratio — round-level commits were mined and the
`notes:`/`WIP`/`experiments:` mass was skimmed — and it was **silent**, which is
the failure mode this corpus exists to prevent.

Worse, it is skewed against where the commits are:

| week | commits | cited | |
|---|---|---|---|
| 2026-08-17 | 380 | 92 | **24.2%** |
| 2026-08-10 | 533 | 52 | 9.8% |
| 2026-08-03 | 510 | 16 | 3.1% |
| 2026-07-27 | 833 | 20 | 2.4% |
| 2026-07-20 | 1034 | 15 | **1.5%** |
| 2026-07-13 | 404 | 6 | **1.5%** |

**Four of six weeks are below 4%.** The harith, Domain/TOE, Conj:SA and condensate
eras are *sampled*, not swept — and I had been describing the traversal as a
sweep.

### What is now true instead

`coverage()` is in `corpuslib`, cached, computed from git and the graph. Three
consequences:

1. **`ask` returns a `coverage` block on every answer**, and each hit from a thin
   stretch carries an `era_warning`: *"the week of 2026-07-27 has 833 commits and
   only 2.4% are cited here. Treat absence of a result from this stretch as
   UNSEARCHED, not as absence."*
2. **A `coverage` tool** reports density by week or month, names the sampled
   stretches, and returns **claims per domain** alongside — because that is
   lopsided the same way: `D.coding` 66, then lattice 20, combinatorics 17,
   cyclotomic 16, and a tail down to `D.signal` 1. Eleven domains is not eleven
   *covered* domains.
3. **A lint notice** names any month under 4% with more than 100 commits.

Every hit now also flags **`sourcing`** when a PROVED/THM node was mined from a
commit message without the note being read.

The rule this encodes: **in a sampled stretch, absence is UNSEARCHED, not
absent.** A knowledge base that cannot tell those apart will be confidently wrong
in exactly the places it has looked least.

---

# IMPROVEMENT 2 — read_depth upgrade, and a contradiction resolved by it

144 of 179 LIVE PROVED/THM nodes were at `read_depth: COMMIT`. Ranked by
transitive `downstream` count, the top ones were read properly. The point was
verification, not relabelling — and reading changed the content in every case:

**`M.parseval_bound`** (17 downstream) — the commit message said
`N(g) ≤ √P₂(g)`. The note gives `P₂` explicitly (**ordered** pairs, diagonal
included), says the off-diagonal is a **theta function of the coincidence lattice
with Gaussian weights ≈ 2^−1.46s**, and carries a payoff I had missed entirely:
**`N₁₆ ≤ 2^93.7·√(1+Θ_off)` — twenty-two bits below the packing bound 2^116.2, for
every p and arbitrary nodes**, the largest unconditional gain since R226.

**`M.rule_60`** (13 downstream) — the commit said "the crystal is a row of Pascal
mod 2". The note gives the automaton as **multiplication by (1+x), nilpotent of
index exactly n**, verified n = 4…512; the crystal identity
`1_{μ_d} = (1+x)^{n−n/d}` verified **27/27**; and Rule 90 as Rule 60 **squared**
with nilpotency n/2.

**`M.census_exponent`** (16) — confirmed, and the note states its own provenance:
X exact by Stirling, Y is R365-A, proved.

### And the quarantined contradiction resolved — from the sources

Batch 11 quarantined R62's *nilpotent, entropy zero* against R348's *full shift,
entropy log 2*, refusing to bank my guess that it was the angular/radial split.

Reading both notes settles it, and **each round states its own domain explicitly**:

- **R62 §1:** *"On exponents the fold is r → 2r mod n"* — nilpotent at 2-power n,
  topological entropy **zero**, 2-adically a contraction.
- **R348 §1:** *"f(z) = z²"* — full 2-shift, entropy **log 2**, Haar, no attractor.

**Two different maps share the name "fold."** One acts on exponents, one on
points. It was a *terminology* collision, not a mathematical one — the angular and
radial faces of one construction, each with its own dynamics.

Banked as `K.dynamics.two_maps_share_the_name_fold` at `read_depth: NOTE`, with
`M.fold_on_exponents_is_nilpotent` added so both maps are now in the graph.
Quarantine down to one.

*The instinct was right and banking it would still have been wrong.* The
difference between "probably the angular/radial split" and "both rounds say so in
their first line" is the difference this corpus is built on.

---

# IMPROVEMENTS 4–6 — made detectable rather than bulk-filled

Two of the six gaps could have been closed by writing content into empty fields.
That would have been the wrong fix: `payoff` and `evidence` must come from what a
source *states*, and inventing 128 payoffs would put unsourced prose into the one
place the corpus is supposed to be trustworthy.

So both are now **lint notices**, closable incrementally as sources are read:

- **22 nodes describe a measurement in `verified_how`** — *"verified at n=32"*,
  *"400/400"*, *"exhaustive"*, *"267 primes"* — **but are not filed `MEASURED` and
  carry no evidence record**, so they have no `null` and no `scale`. Only 10 nodes
  are filed MEASURED, 7 with full records. Nearly every measurement failure in
  this programme traced to the **null**, not the data, so this is the discipline
  that most needs exercising and is least exercised.
- **128 LIVE formulas have no `payoff`** — nothing indexes them by what they buy.
  I restored that field arguing it was the only one that does, then used it on 62
  claims and 6 formulas.

`ask` ranking was fixed earlier in this pass (type weighting, so a one-line
concept gloss no longer outranks the claim that answers the question). Its
remaining weakness stands and is worth naming: **it is token Jaccard**, so
"anticoncentration" will not match "Littlewood–Offord" unless both strings appear.
The `about`-keyed literature index and the concept registry mitigate this — a
subject search finds the review even when the wording differs — but a synonym
layer is the obvious next improvement.

## Where the corpus stands after this pass

| | |
|---|---|
| claims / formulas / steps | 92 / 134 / 91 |
| questions | **8** (was 3) |
| quarantined | **1** (was 2) |
| isolated | 2 of 388 |
| lint | **0 problems, 7 notices** |

The seven notices are the honest to-do list, and every one of them names a real
gap rather than a stylistic preference. That is the state I would rather hand over
than a clean board.

---

# BATCH 20 — the audit, and the workflow that produced the gaps

*2026-09-05, against `origin/main` `c426586`. Minted nothing. Measured the first
build, fixed the four things the measurement blamed, and pointed the cursor at
the 714 unbanked commits. Full reasoning in `APPROACH.md`.*

## Where the corpus was

**On an unmerged branch.** `claude/admiring-edison-khsnq3`, tip `4e67f3a1`. PR #5
merged that branch at `bdd0790` — the plan — and the 43 commits that actually
built the corpus came after it and never landed, so `corpus/` on `main` held
`PLAN.md` alone and the MCP server registered in `.mcp.json` had no script to run.
Merged here unchanged; the branch touches `corpus/` only and `main` had not
touched `corpus/` since `bdd0790`, so it applied clean.

## What the measurement found

| | |
|---|---|
| claims / formulas mined from a **commit message** | 73 of 92 · 101 of 134 |
| PROVED/THM nodes at `read_depth: COMMIT` | **148** |
| provenance tuples with **no anchor** | **241 of 383** |
| sites where the presentation layer truncated text | **20** |
| objects / formulas against `PLAN.md`'s own budgets | 27 of ~80 · 134 of ~250 |
| concepts with ≤ 2 nodes attached | **49 of 78** |
| commits since the watermark, swept | **0 of 714** |

## The reading of it

Not indiscipline. **The plan stated rules that the tools made expensive**, and in
every case the cheap path won:

- Gate 0 says the commit is a pointer and the note is the source. `batch.py` had
  `next` (subjects) and `body` (the message) and **no command that showed a
  note**. Two thirds of the corpus was mined from messages.
- Provenance is unrottable because the anchor resolves in the blob. Getting an
  anchor verbatim out of a 30k-char note by hand is fiddly, and there was no
  helper, so 241 tuples have none and invariant 1 cannot run on them.
- The near-duplicate refusal is the *"single most important anti-drift
  mechanism"* (PLAN V.2) and it printed the candidate it wanted you to recognise
  cut at 120 characters.
- The corpus is subject-keyed in intent and had **no subject-keyed view**, so the
  cheapest way to answer "what do we know about X" was to derive X again. `O020`
  in this repo's own voice: *"Seventh duplication of the session, caught only
  when 'chirality' was first grepped."*

## What changed

1. **No surface truncates.** All 20 sites render the whole field, and
   `presentation_truncation()` makes a text-field slice in `build.py`,
   `mcp_server.py`, `corpuslib.py` or `batch.py` a lint **problem**. It caught
   three sites the manual pass missed.
2. **`batch.py read <sha>`** prints the note text a commit added or changed, in
   full, and says explicitly when a commit has no note — the case where the
   message used to get banked instead. **`anchor <sha> <file> <text>`** verifies
   an anchor in the blob and prints the verbatim line. `body` now warns first.
3. **`dossier`** assembles everything held on one subject — live, closed and why,
   steps, bridges, literature, questions — and ends with the **unread remainder**:
   `C.fold` 5 banked against 8385 mentions in 1470 uncited files; `O.crystal` 37
   against 5566 in 918. `views/DOSSIERS.md`, 105 entries. That count is the
   reading list and the progress bar.
4. **The 714-commit gap is a backfill, walked backwards.** `STATE.json` said
   forward, on the reasoning that the history is banked so a retraction lands on
   an existing node. True for a short increment; false here — the range retracts
   itself at least six times in the commit subjects alone (O020's seventh
   duplication, O021's withdrawn transfer, O024 reversing O023 on TIV, O025's
   rewrite to state only what stands, the superseded pre-§77 fence line, the two
   refutations at the prime 3). Forward would bank each and repair it after, which
   is what PLAN VI's "Why backwards" exists to prevent. Cursor `c426586`, target
   `bdd0790`. The threshold is now written down: **over ~50 commits is a
   backfill.**

## Not done, deliberately

Nothing was banked, relabelled or bulk-filled. The 148 message-mined nodes stay
flagged rather than being retitled `NOTE`, because clearing that notice without
reading is the one unrecoverable mistake available here — improvement 2 read three
of them and **the content changed in all three**, one of them surfacing an unnoticed
22-bit gain. They are repaired in P3, by reading.

Two schema questions are flagged in `APPROACH.md` Part IV and left open: whether a
*thread of work* is a node, and whether `CONCEPT` should carry a graded citation
the way `OBJECT` does.

**Batch bound:** neither — an audit batch, ended by its own scope.

---

# BATCH 21 — gap backfill 1/29: O026 §§76–80, and safety(3)

*Cursor `c426586` → `500003c`, 10 commits. First batch under the new workflow:
every node read from a note blob with `batch.py read`, every provenance tuple
anchored with `batch.py anchor`, and the neighbourhood pulled with `dossier`
before anything was written.*

**Sources read (all note blobs, none a commit message):**
`SYNTHESIS_SESSION_O026_77_79_20260905.md` @ `034a8e6`;
`notes/PRIZE_PROOF_O026_20260902.md` @ `c426586` (§80), `500003c` (§§77–78),
`44d971d` (§76, for the tombstone); `SAFETY.md` @ `501df72` (the closure banner).

## Gate 4 — the confrontation, before writing

`dossier(O.e_j)` and `dossier(O.T)` returned 18 and 16 live nodes. **All of them
are the census/pencil side** — `M.digital_theorem`, `M.reciprocity`,
`M.carry_formula`, the family `F_j`. The safety half was present only as
`O.rho_sigma` ("the whole arithmetic residual of the safety half", one number)
and had no statement of its own. So this arc is genuinely new content, not a
restatement — but it attaches: the duality it runs on is `C.reciprocity` and
`M.reciprocity`, already banked, and `derivation(M.safety3)` now walks back
through `M.inverse_set_identity` at `d56ea833`.

**Two duplications avoided by the confrontation.** The note's
`e_k(X) = y^{ΣX}e_{m−k}(X)^*` is `C.reciprocity`, already registered — no second
concept minted. And digit 0 of the digit law **is** `M.digital_theorem`; only
digit 1 is new, so `M.digit1_law` was minted `refines`-edged to it rather than as
a fresh law. The note says so itself: *"§22's law, re-derived in two lines."*

## Banked

**2 objects.** `O.safety` — safety(j), with `NOT:` naming the two confusable
neighbours (the family `F_j` is the *set* where `e_j` vanishes; safety(j) is the
predicate) — and `O.antipodal_deficiency` `D_a(T)`, whose `NOT:` line is the one
that matters here: **it is an integer count, not `δ*`, which is a radius.** Same
letter, different type, and §80(c) generalises it to a whole ladder with
`D_0 = 2n` (pair-freeness) and `D_1 = 2δ`.

**3 concepts**, all mechanisms the notes name explicitly:
`C.archimedean_growth` (read the exact-zero equation as growth over the ⟨3⟩-orbit
and sum it — *after multiplying by `F(c)`*, which is the whole trick),
`C.galois_fixed_field` (⟨9,−1⟩ has index 2, fixed field `ℚ(√2)`), and
`C.kronecker_endgame` — §80(f) states the shared shape of every endgame kill in
the programme *once, in its own voice*, which is exactly the kind of thing that
had no node before.

**17 formulas, 12 steps, 5 claims, 1 question.** The headline is `M.safety3`
(`e₃(T) ≠ 0` for pair-free `|T| ≥ 3`), with the chain under it:
`M.newton_e3_criterion` → `M.growth_inequality` + `M.parseval_hierarchy` →
`M.mass_bound` (`n ≤ 2 + 3√δ`, so `n ≤ 12`) → `M.mass_is_6_or_10` → the six kills
(`M.digit1_law` at the prime 2, `M.symmetric_half_identity` at (4,6)/(6,4),
`M.pell_obstruction` at (5,5)). Plus the general rung: `M.rung_split`,
`M.theorem_A_halves`, `M.theorem_B_splits`, `M.binomial_ladder`.

`independence(M.safety3)` returns **1 live path, "single path"** — correct and
worth having said out loud. This is one argument, not three.

## Closed

`M.mass_bound_76` — §76's `(|T|−2)² ≤ (9h/4)·δ` — **SUPERSEDED, not refuted**,
`killed_by` `500003c`, successor `M.mass_bound`. §77 sharpened it by exactly the
factor `h/4` that §76(e) had itself predicted was missing. The `h` was what made
§76 vacuous on the shallow stratum; the tombstone records that, because a
retracted constant that is deleted gets re-derived.

## The one MEASURED claim, with its null

`K.coding.five_five_kill_is_mass_specific` is filed `MEASURED` with a full
evidence record, because the interesting part is that the argument **does not
prove too much**: at `|A| = m` the Pell condition is `v² = (m²−1)/2`, which
*exists* at `m = 3` (`N = 3 + 2√2`). Null: the same search on 5-sets. Scale:
`h = 16, 32, 64`. Verdict: exactly six 3-sets at each `h`, zero 5-sets. Without
the null this reads as a null result; with it, it is the check that `(3,3)`
genuinely needs the prime 2 and gets it.

## Did the workflow change take?

The checkpoint question from `APPROACH.md`, answered on the first batch:

| | batch 21 | the first 19 batches |
|---|---|---|
| new nodes at `read_depth: NOTE` | **34 of 34** | 33 of 134 formulas, 19 of 92 claims |
| provenance tuples with an anchor | **41 of 41**, all verified by `--anchors` | 142 of 383 |

## Deferred

- `44d971d` (§76) was read only for the tombstone's anchor, not swept. Batch 22
  starts at `5112cdb` and reaches it properly.
- §80(g)'s `C(j)` mass-bound generalisation is `[audit]` in the note with the
  constant a sketch (`≈ 8, 24, 45, 80` at `j = 3,4,5,6`). Recorded inside
  `Q.safety_j`'s `what_would_settle_it`, **not** banked as a formula — the note
  fences it and the corpus keeps the fence.
- `M.pair_equations`, `M.newton_e3_criterion`, `M.growth_inequality`,
  `M.norm_transport`, `M.five_five_relation` and `M.mass_is_6_or_10` carry no
  `payoff`; the notes state consequences for the chain, not for the programme.
  Left empty rather than invented.

**Batch bound:** commits — 10 of a 25 ceiling, ended by the natural seam at §77
(the §§71–75 refutations are one arc and belong together in batch 22).

---

# BATCH 22 — gap backfill 2/29: O026 §§71–76, two refutations at the prime 3

*Cursor `500003c` → `d017407`, 7 commits. Source: `SYNTHESIS_SESSION_O026_71_75_20260905.md`
@ `5f9e9d6` and `notes/PRIZE_PROOF_O026_20260902.md` @ `44d971d` (§76).*

**Why backwards paid here, on the second batch.** This range refutes two laws
that §§61–70 — which I have *not* reached yet — were built on. Read forward I
would have banked `M.teichmuller_avoidance` and `M.three_adic_unit_law` as live
conjectures with exhaustive support, then repaired them ten commits later. Read
backwards they enter already `REFUTED`, with their counterexamples and their
killing commits, and everything §§61–70 says about them will be adjudicated
against that.

## Closed

- **`M.teichmuller_avoidance`** `[X]` — *a quarter-lift of n ≥ 2 points is never
  Teichmüller mod 𝔭₃²*. False at `h = 32`; first counterexample
  `{0,1,2,3,6,8,27,37,42,45,46,57,60} ⊆ ℤ/64`, `n = 13`. `killed_by d017407`.
- **`M.three_adic_unit_law`** `[X]` — *every phase word has e₃ ∉ 𝔭₃*. False at
  `h = 64`; a 62-point pair-free phase word, shadow `ℤ/64 ∖ {17,49}`.
  `killed_by baf02b7`. This closed **the prime-choice route at 3**, which had
  been the one route to safety(3) with no strata.
- **`K.coding.archimedean_triviality_retired`** — §60(c)'s belief that
  archimedean bounds are trivial on the ⟨3⟩-orbit, retired by §75 proving three
  things from exactly those bounds.

## The methodology claim, which is the batch's most reusable row

`K.combinatorics.census_evidence_is_capped_by_mass`: **an exhaustive census is
evidence for a conjecture only up to the mass it can hold.** Both refutations
were invisible to the census supporting them for precisely that reason — the
Teichmüller census reached `n ≤ 8` and the counterexample sits at `n = 13`; the
3-adic census reached mass 30 and the counterexample has mass 62. Two independent
instances in one arc, so it is banked `PROVED` rather than as an intuition, with
`C.census_mass_horizon` registered as the concept.

## Banked live

`M.mean_identity` (`(1/h)Σ_τ|e₁|_τ² = |T|`, exact) and its three consequences —
`M.safety2` (**safety at rung 2**, the base case Theorem A needs),
`M.flatness_bound`, `M.halves_ge_3`; `M.fulllike_safety` (§73: three lines,
unconditional in `h`, and the `δ = 0` boundary case of §76); `M.leaf_theorems`
(the salvaged true part of the refuted law — leaf-poor quarter-lifts are still
never Teichmüller); `M.two_orbits`. Three concepts for machinery the notes name:
`C.f9_leaf_collapse`, `C.meet_in_the_middle`, `C.three_adic_sieve`. One object,
`O.shadow`, with a `NOT:` line separating it from the fold and the core.

## Gate 4 — the chain closed backwards

`M.halves_ge_3` is §75(e); `M.theorem_A_halves` from §80 now carries a
`generalizes` edge onto it, sourced to the note's own *"at j = 3 this is §75(e)
in one line"*. And batch 21's `M.mass_bound_76` gained the derivation step that
produces it (`M.newton_e3_criterion` + `M.two_orbits` + `M.parseval_hierarchy`),
so the superseded bound now has a chain and is not a bare tombstone.

## Deferred

`Q.phase_word_p2_nonzero` records the one surviving 3-adic statement as a
**target, not a belief** — exhaustively true at `h ≤ 32`, untested off the
full-like stratum beyond that — together with the object that would settle it
(a phase-shadow census at `h = 64`, needing §74(d)'s two-level
meet-in-the-middle). Recorded rather than banked, because the note fences it.

**Batch bound:** commits — 7, ended at the seam before §70.

---

# BATCH 23 — gap backfill 3/29: O026 §§54–70, the odd/even split and the prime 3

*Cursor `d017407` → `065e2f48`, 17 commits. Source:
`SYNTHESIS_SESSION_O026_54_70_20260904.md` @ `cab6052`.*

## Gate 4 caught a genuine duplicate, and it was mine

§60 states *"an exact zero is a Newton eigenvector `σ₃(f) = f(f² − 3e₂)`"*. Batch
21 banked `M.newton_e3_criterion` as `e₃(T) = 0 ⟺ 2σ₃(f) = f(3p₂ − f²)` from §75.
With `p₂ = f² − 2e₂` these are **the same identity**: `3p₂ − f² = 2(f² − 3e₂)`.
So no second formula — a provenance tuple was added to the existing one, pushing
its first attestation back to §60. That is exactly the case PLAN Part V.2 says a
fresh context gets wrong by default, and the only reason it was caught is that
the confrontation was done before writing.

Similarly the prime-choice principle and the prime-3 sieve are one mechanism used
two ways, so `C.three_adic_sieve` carries both rather than a second concept
being minted.

## Banked

**14 formulas.** The spine of the arc: `M.split_identity` (§57 — the phase
condition is exactly two identities on the halves), `M.newton_signed_halves`
(§60, the integral form §79 later transports by σ₃), `M.lift_operator_kernel`,
`M.kill_is_a_carry` (§58 — **G1 is one bit**), `M.leaf_decomposition`,
`M.mass_law_mod4`, `M.fold_AIR`, `M.sextic_kill_target`, `M.quarter_fold`
(the prime 3 folds by *quarters* where 2 folds by halves), `M.corner_law`,
`M.full_config_fold`, `M.halving_law_w`, `M.deep_branch_criterion`,
`M.prime_choice_principle`.

**4 objects** — `O.lift_operator`, `O.kill_target`, `O.leaf_coordinate`,
`O.stratum` — and 3 concepts: `C.leaf_coordinates`, `C.witt_cocycle`,
`C.norm_two_factor`.

## Two REFUTED steps, which is the point of refutable steps

`M.halving_law_w` + `M.deep_branch_criterion` → `M.teichmuller_avoidance`, and
`M.prime_choice_principle` → `M.three_adic_unit_law`, are both banked
`standing: REFUTED`. **The formulas they run from are LIVE and correct** — the
halving law, the deep-branch criterion and the prime-choice principle are all
fine. What died is the instance at the end of each step. A structure that could
only refute nodes would have had to throw away three good identities to record
two false conclusions; the step-level standing is what lets the corpus keep both
facts at once.

## Superseded

`K.coding.chain_reduced_to_G1_and_G2` — the reduction of safety(3) to two
sentences about the bottom address bit. Not wrong, and not refuted: **bypassed**
by §§77–79, `killed_by 501df72`, successor
`K.coding.safety3_bypasses_the_open_links`. G1 and G2 themselves are kept as
`Q.G1_shallow` and `Q.G2_odd_odd`, each with its four equivalent forms and the
computation that would settle it, because they remain real structural questions
about the strata even though nothing now rests on them.

## The claim worth re-reading

`K.coding.the_two_primes_are_complementary`: both 2-adic residuals live in the
odd *label* digits the proportionality identity does not constrain, and the
3-adic law sees that same label bit as the quadratic character. That is a
structural reason to reach for one prime rather than the other on a given
stratum — the kind of thing that was in a synthesis and nowhere queryable.

**Batch bound:** commits — 17, ended at the §54 seam.

---

# BATCH 24 — gap backfill 4/29: O026 §§46–53, the circles and the crossing carry

*Cursor `065e2f48` → `9f7809ec`, 10 commits. Source:
`SYNTHESIS_SESSION_O026_46_53_20260904.md` @ `1495f5f`.*

The most elementary form the safety half reached: one ring extension, one carry,
one linear map, one pair of digits. Banked 12 formulas, 6 steps, 3 claims,
3 objects, 3 concepts, 2 bridges.

## The spine

`M.fold_square_zero` — the fold is `R_{2n} = R_n[W]/(W²)`, so **phase is the
first-order cancellation and the carry is the second-order term**. From it:
`M.circle_carry` in closed form, `M.crossing_is_odd` (the crossing count of a
lifted circle is `2^{M−3} ∓ 1`, odd), `M.structure_theorem` (every deep member is
a rotation of *one point plus full circles*, at every `N`), `M.lift_plane_V6`
(digits 1 and 5 read the two odd circles and the lift freedom is the fixed plane
`⟨w²+w³, w⁴⟩`, which cannot touch them), and `M.born_bound_deep` (`d* ≤ 5`,
spectrum `{0,1,3,4,5}` — 2 impossible by the shape of `V₆`).

Then the antipodal branch: `M.antipodal_carry_equation` makes it **linear** in the
circle coordinates, `M.pair_quarter_affine` makes the family's equation exactly
affine (which is how it was exhausted to `h = 256` by linear algebra over `𝔽₂`),
and `M.skeleton_identity` gives the base member in closed form at every conductor.

## Two identifications worth the whole batch

`M.unreachable_digits` — the digits the lift can never reach are `0, 2^k−1,
3·2^k−1`, and **these are §4's shallow gaps and §39's exceptional depths**: two
separately discovered digit sets are one object. That is exactly the
"reinvented under a second name" failure, caught here by the source itself.

`K.coding.two_coordinate_systems_are_one_equation` — the fold equation *is*
Newton's identity for the core, and its odd part is the proportionality of the
core's parity halves. So the corpus's two coordinate systems are one equation and
a result in either transfers. Banked with `C.naming_guard` as a concept, because
that is what the guard is for.

## Three objects, each with a `NOT:` that separates a real collision

- `O.circle` — the ⟨3⟩-orbits, **angular**; `NOT` the cells, which are radial.
- `O.crossing_carry` γ — **2-adic**, in the fold's square-zero extension;
  `NOT` the Witt cocycle `w`, which is the 3-adic Frobenius carry. Two objects
  called "the carry", one batch apart, and both now in the registry with the
  separation stated.
- `O.escape_depth` `d*` — a depth of the *target* measured from the conductor,
  `NOT` the rung and `NOT` `v(e₁)`.

## Two bridges, both fenced

`B.coding.physics.carry_is_holonomy` and
`B.coding.combinatorics.escape_is_coset_leader`, both `SHARED-MECHANISM` with a
fence saying the reading explains but does not prove — every proof in the arc
runs on the algebra of the coinvariants.

## Superseded

`K.coding.no_lane_had_a_complete_chain` — the §52–53 cross-lane audit. True when
written; superseded by §79, which completes the chain by a route none of the lanes
was pursuing.

**Batch bound:** commits — 10, ended at the §46 seam.

---

# BATCH 25 — gap backfill 5/29: O026 §§39–45, the kernel and the rung tower

*Cursor `9f7809ec` → `25a664e1`, 13 commits. Source: `THE_BOOLEAN_CHART.md` §16
@ `c426586` — the O lane's **canonical** document, declared so at `ecf1c9a0` and
rewritten at `30aa4173` "to state only what stands".*

## A source decision, recorded because it changes what the batch is

§§39–45 have no synthesis note. They do have the chart, which is the lane's
canonical document at HEAD and already carries its own corrections inline (§18's
retraction of L1 appears there struck through, in place). Reading it satisfies
Gate 0 — it is a note blob, not a commit message — and Gate 2 exactly, since it
*is* the current understanding. Anchors resolve at `c426586`; where a statement
originates in a specific section the harness name identifies it.

## Banked

`M.kill_depth` — the definition the whole safety half turns on: `kd(b) =
v(e₃(U_b)) − h` and, because `F(b) = A·b + t` is **affine in the sign word**,
`d*(S) = max{d : t ∈ im A + (z^d)}` is exact linear algebra. `M.lift_doubling`
(`d*(2S) = 2 d*(S)`, one line — the lift is the same element in a totally
ramified quadratic extension). `M.born_bound_measured`, `M.odd_shallow_gaps`
(no image element has valuation 0,1,3,5,7, so the born statement is a rank-≤2
system in six digits).

Then the branch structure: `M.pure_fibre_dichotomy` (the census splits in two,
exactly), `M.kernel_generators`, `M.generator_carries` (**every generator carry
is a unit** — the mechanism behind the deep-branch bound), `M.anomaly_depth`,
`M.antipodal_phase_conditions`, `M.cocycle_ratio` + `M.odd_halves_theorem`,
`M.chebyshev_failure` (phase *is* the failure of Chebyshev's `T₃` mod 4),
`M.rung_law_linear`, `M.primitive_lifted_dichotomy`.

## The first real contradiction of the gap, quarantined

**`|K| = n³/16` (§40) against `|K| = n³/2` (§§45–46).** A factor of 8, inside one
arc, both stated without noticing. §40's is `ker(σ₃−3)` on the *units of* `R_n`
and `[M]`; §45's is the pure-fibre *representative sets* and comes with a closed
form. They may be the same object under different normalisation — units versus
representatives modulo rotation, or an `N`/`n` convention — or two kernels
sharing a letter.

Not resolved, because I cannot source the resolution: it needs
`o026ah_pure_fibre_kernel.py` read against `o026ap_kernel_structure.py`, and the
corpus does not re-run computations. Quarantined with exactly that question. This
is the case PLAN Part III is built around, and guessing "probably a
normalisation" is what would have made it a confident wrong row.

## Two attestations, no new nodes

§40's quarter-spine identity `e₃(T) = (1−i)(σ₃μ − μ³)/3` is `M.triple_angle`,
banked last batch from §53; §45's kernel description is `M.structure_theorem`,
banked from §46. Both got provenance tuples rather than second nodes.

**Batch bound:** commits — 13, ended at the §39 seam.

---

# BATCH 26 — gap backfill 6/29: O026 §§27–38, the Witt dictionary and the escape

*Cursor `25a664e1` → `a676d9bd`, 14 commits. Source: `THE_BOOLEAN_CHART.md` §16
@ `c426586`.*

15 formulas, 11 steps, 3 claims, 3 concepts, 1 bridge.

## The dictionary that makes the whole half one congruence

`M.witt_dictionary` — in Witt components of the Teichmüller sum, `e₁ = x₀`,
`e₂ = −x₁`, `e₃ = x₃ − x₀x₁`, `e₄ = x₀x₃ − x₂`; **phase is `x₃ ≡ x₀x₁ (2)` and
dark is the same `(4)`**. The lift is Frobenius and the spine is Verschiebung, so
two operations the programme had been treating as its own inventions are the two
standard maps on Witt vectors.

`M.the_one_law` reads safety(3) off it, and
`K.coding.safety3_and_tiv_are_one_integer` records what falls out: **safety(3)
and TIV are the same integer at two primes.** That is a link between the two
halves of the prize, and it had no node.

## The escape, in four identities

`M.escape_digit_law` → `M.three_term_law` → `M.wrap_law` → `M.integer_moment_law`,
each a step with its own provenance. The chain says something the corpus could
not: the three things that can move a digit are the **angular carry**, the
**wrap**, and the **lift freedom**; the escape *is* the wrap; and the wrap is not
new data but the carry quotient between the integer triple moments and the mod-`h`
ones. The chain then closes onto `M.kill_depth` from last batch — the moment form
is why `F` is affine in the sign word.

## Also banked

`M.point_theorem` (an odd set with `e₂ ≡ 0` is a point — the smallest odd–odd
object, closed), `M.lift_subcase_mass2`, `M.multiplicative_coordinates`
(Frobenius = level shift, `σ₃` = unit rotation, antipode = half-turn: three
motions in one coordinate system), `M.core_is_small`, `M.circle_records`,
`M.fold_law`, `M.complement_dual`, `M.fold_of_core`, `M.pair_hosts`.

## Two retractions, recorded as a claim rather than lost in prose

`K.coding.two_retractions_inside_the_arc` — the size-6 cores were a pairing
artefact (the decomposition law had paired antipodes only within one sign
circle), and a finite reduction to conductor 16 failed because *the wrap is not
fold data*. Both were caught by re-deriving rather than by a counterexample,
which is worth having as a searchable row: it is the cheaper of the two ways to
find an error, and this corpus is being built partly to make it cheaper still.

## A budget raised deliberately, not silently

`formulas` passed its soft budget of 250 in spirit (215 now, and the S and R
lanes are still ahead). PLAN Part V.1 sets budgets so a registry can be
**reloaded in full at the start of every batch** — and `formulas` is *sharded by
area*, so it is never reloaded whole. The constraint binds on `domains`,
`regimes`, `objects` and `concepts`, which are single files and are at 11 / 4 /
37 / 96. Recorded here rather than adjusted quietly, per the same part.

## One bridge, fenced

`B.coding.physics.triorthogonal_towers` — `v(e₁) ≥ 2^J` iff the first `J`
bit-columns are `J`-orthogonal, phase iff the triple-sum columns are totally
orthogonal: the triorthogonal matrices of magic-state distillation, with Haah's
towers as the lift tower. Fenced as a dictionary, not an import — the conditions
match term for term, but no distillation theorem is used here and no bound here
is claimed for distillation.

**Batch bound:** commits — 14, ended at the §27 seam.

---

# BATCH 27 — gap backfill 7/29: O026 §§9–26, and L1's refutation read in place

*Cursor `a676d9bd` → `8a3f5bec`, 25 commits — the first batch to hit the commit
ceiling. Source: `THE_BOOLEAN_CHART.md` §16 @ `c426586`.*

17 formulas, 12 steps, 2 claims, 1 object.

## `M.kill_closed_form` is the batch

`𝓔 = a(γ(a) + E₂)`, `𝓞 = b(yγ(b) + E₂)`, `v(ē₃(T)) = min(2v(𝓔+𝓞), 2v(𝓞)+1)`, and
**darkness is `E₂` matching both spine defects, one twisted by `y`.** Every later
result in the arc is this formula evaluated somewhere: §10 on class-plus-pair,
§11 on the generic stratum, §25 on paddings, §26 on cross pairs.

## A third object called "the carry"

`O.spine_defect` `γ(x) = x² + σ₃(x)/x` is registered with a `NOT:` naming both of
the others: it is **not** the crossing carry `γ(g)` of the square-zero extension
(a function of a lift, banked batch 24) and **not** the Witt cocycle `w` (3-adic,
banked batch 23). Three objects, two of them sharing a letter, all live, now all
separated at the point of definition. This is the `δ*` failure the whole rebuild
was designed against, and it took three batches for the collision to appear.

## The refutation, read as a step

`M.L1_law` is banked `REFUTED`, `killed_by a1ad57d4`, with the counterexample in
full: `A = (2,7,9,13,15,17,24,28,30)`, `B = (2,3,4,7,8,9,14,15,17)` at conductor
32, `t = 7`, `m = 10`, excess 6. The detail that matters is recorded too — **all
such pairs satisfy §17's necessary conditions exactly** (`ν = 3`, defects at
depth 4), so the digit law never saw them.

And the *step* `M.digit_law` + `M.L2_theorem` → `M.L1_law` is `REFUTED` while
both sources stay `LIVE` and `PROVED`. `M.L1_shallow` (`t ≤ 3`, finite at
conductor 8) is banked separately and live: the shallow half of the law survives
its own refutation at depth. That three-way outcome — source live, step dead,
weakened conclusion live — is the shape this schema exists for.

The knock-on is recorded where it lands: `M.even_split_law` was a corollary of
L1 + L2 and is `MEASURED` again, with `holds_when` saying so.

## The rest

`M.L2_theorem`, `M.harmonic_form`, `M.E_and_N_laws`, `M.digit_law`,
`M.reflection_system` (records reflect *products* one octave down),
`M.antipodal_law`, `M.odd_depth_theorem`, `M.halves_classification` (which is
what turned the census into four named families), `M.odd_odd_mass_law`,
`M.sign_word_operator` (the born bound as three carry digits avoiding a rank-≤3
subspace — where the spectrum `{0,1,3,4,5}` comes from), and the two proved
edges: `M.padding_born_bound` and `M.crosspair_born_bound`.

## Two measured claims, both with the null that makes them mean something

`K.coding.no_single_reflection_is_bounded_alone` — each equation alone reaches
past its phase level (15/18, 16/24, 25/27); jointly the depth peaks at 13 of 16.
The null is each equation in isolation, which is the natural thing to try.

`K.coding.born_bound_not_inherited_along_padding` — the transfer law holds
exactly on the `h ≤ 32` census and fails at 64. The null is the census where it
holds, **which is why it was believed**. Same lesson as batch 22's mass horizon,
found independently.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 28 — gap backfill 8/29: the whole O lane, O001–O025

*Cursor `8a3f5bec` → `2167b1da`, 25 commits — the entire O lane fits in one
batch. Source: `THE_BOOLEAN_CHART.md` Parts I and II @ `c426586`.*

29 formulas, 22 steps, 9 claims, 2 objects, 6 concepts. **2026-09 is now out of
the sampling warning entirely**; only 2026-07 remains under-swept.

## Part I — the chart

The lane's founding move, and it is a unification: **`M.anf_is_the_transform`**
(the Hadamard butterfly is rank 1 mod 2, so there is no QFT here; the one
surviving butterfly is unitriangular) and **`M.depth_theorem`** (`v(f) = min{j :
the up-set parity of j is odd}`). Together they give
`K.combinatorics.one_transform_not_several`: **the corpus's ruler, its
Pascal–Lucas machinery, the rung equations as up-set parities, and "every readout
is the unitriangular binomial transform" are one transform.** Four separately
named machineries, collapsed — and it explains in advance why every
Fourier-shaped attempt in the programme failed.

With it: `M.half_turn_unique`, `M.shadow_sign_word` (a pair-free set *is* a
partial function), `M.address_ultrametric`, `M.phase_transformed` (the phase
condition with no algebra in it at all), `M.ultrametric_energy` `Δ`,
`M.boolean_fold_identity`, `M.level_below_criterion`, `M.anf_degree_law`,
`M.top_layer_law`, `M.localization_theorem`, `M.record_vector_fold`,
`M.pairfree_class_cap`.

## A name collision inside one document

The chart's §6 and §20 both say "the even-split law" and they are **not the same
statement**. §6: `p₀ = 0`, both parity halves have even size. §20: `v(e₁(S)) = 1
⟹ v(ē₃(S)) ≤ h−5`, a depth bound. Banked as `M.even_split_law_parity` and
`M.even_split_law`, with the quantitative one carrying a `refines` edge and each
`holds_when` naming the other. The chart is the lane's canonical document and
still carries the collision; a reader arriving through `dossier` now cannot miss it.

## Three methodology claims, which are the batch's most reusable rows

- **`K.coding.even_split_law_survived_its_own_falsifier`** — the law was
  *probed*, not promoted: 0 of 1,428,051 targeted shadows at `h = 32` against
  ≈6,219 expected at the control rate priced in the same run, 0 of 880,235 at 64
  against ≈977. The chart says why the run happened at all: *"the
  promote-without-probe pattern has cost this campaign three retractions."*
- **`K.coding.a_vacuous_kill_is_worse_than_none`** — if the law holds, a banked
  kill becomes true but vacuous. Pricing what a new law *buys* before promoting
  it is what caught that.
- **`K.coding.even_split_is_a_last_octave_statement`** — the digit system forces
  the law at mass 14 (0 of 12) and not at 6 or 10, where the survivors are
  exactly the maximally clustered vectors. Null: the same system uncapped, where
  many survive — so the forcing is the pair-free cap doing work, not the digits.

## Part II — the certificate

`M.spine_group_structure`, `M.epsilon_is_symplectic` (**the ε certificate is the
symplectic pairing against the one-step rotation** — a recipe becomes a
structure), `M.one_octave` (`UNVERIFIED`, and marked so: verified on 656 + 44 +
32 members and *not proved*), `M.tritone_identity`, `M.one_octave_closed_form`
(two convolutions and a submask test, no search in it), `M.resonance_law`,
`M.census_split_656`, `M.v_e1_spectrum`, `M.syzygy_kernel`,
`M.isometry_invariance`, `M.half_turn_locus`.

Two closed routes, both `TERMINAL` rather than refuted — true, and leading
nowhere: `M.arf_route_closed` (the form is singular from `g = 16`, so there *is
no* Arf invariant — stronger than failing to find one) and
`M.echo_does_not_recurse` (the folded system is not a smaller member's system,
0/40, so the certificate is flat rather than inductive — which explains a routing
decision in another lane).

## Four naming-guard claims

`K.coding.olane_tiv_is_not_the_corpus_tiv` (the lane's antipode symmetry is a
symmetry of the shadow; TIV's seat is the sign word — no identification
established), `K.coding.chirality_was_the_seventh_duplication` (the lane's
chirality result re-derives a banked S-lane theorem, *caught only when the word
was first grepped*), `K.coding.the_antipode_is_invisible_to_even_invariants`
(three independent structural reasons), and
`K.coding.certificate_blindness_is_correct`.

## Two housekeeping fixes, both recorded

**Budgets raised deliberately** — `formulas` 250 → 450 and `concepts` 100 → 130,
with the reasoning written into `corpuslib.BUDGETS` rather than into a commit
message. A budget exists so a registry can be reloaded in full each batch; that
binds on the single-file registries and not on `formulas`, which is sharded by
area and never reloaded whole. `concepts` is raised more cautiously and the next
raise should follow a consolidation pass, not precede one.

**`connectivity()` was under-counting.** It ignored a bridge's `via` and a
question's `about`, so a concept carried only by a bridge read as isolated. That
was a gap in the metric, not in the graph; fixed, and the fifteen genuine
isolates of this batch were given the edges the confrontation had already
established. Back to the pre-existing 1 claim + 1 formula.

**Batch bound:** commits — 25, the ceiling, and the O lane is complete.

**Correction to batch 28, same day.** Three of the steps added while connecting
the batch's isolates carried the *chart's* commit and path with anchors that
actually live in the two §§46–53 / §§54–70 synthesis notes. `build.py --lint
--anchors` refused all three by name. Fixed to their real blobs. Worth recording
because it is invariant 1 doing precisely the job it exists for — a provenance
tuple that pointed at a real file and a real commit, and whose anchor was not in
that blob, would have been invisible to every other check.

---

# BATCH 29 — gap backfill 9/29: the S lane's normative spine

*25 commits, S155 down. Source: `SAFETY.md` @ `c426586` §§0–6 — the **normative**
statement of the safety half, indexed by link rather than by round, and carrying
its own SAFETY(3)-proved banner at the top.*

22 formulas, 16 steps, 6 claims, 2 objects, 4 concepts.

## Gate 4's best catch yet: the node system is the pair equations

`SAFETY.md` §2 states the node system as
`(I) e₃(A) = x·e₁(A)e₂(B)`, `(II) x·e₃(B) = e₁(B)e₂(A)`.
That is `M.pair_equations`, already banked from O026 §60 — the *same two
identities*, in a different lane, with a different letter for the twist. No new
formula: a provenance tuple, which makes **four** independent attestations of one
identity (O026 §60, §79's synthesis, the O-lane census generator read mod 2, and
now the S lane's node system). The document says why that matters in its own
voice — *"independent re-derivation is the corpus's main cross-validation
mechanism… where two derivations disagreed a bug was found"* — banked as
`K.coding.re_derivation_is_the_cross_validation`.

## The elementary form, which should be the corpus's front page

`M.elementary_form`: `e₃(U) = Σ(M_s − M_{s+h})ζ^s`, so **safety(3) ⟺ for every
pair-free `T` the triple-sum count `M` is not `h`-periodic**. No ring, no
valuation, no fold, no families. Everything else in the corpus is an instrument
for proving that sentence.

## The operator with four names

`O.Psi` is registered with a `NOT:` that does real work: the mod-4 kill operator,
the leave-one-out pair map, the lifting operator and the census row generator are
**one object** — and the aliasing holds only on words supported on `S`, which is
stated as the operator's domain rather than discovered later. With
`M.psi_canonical`, `M.psi_splitting`, `M.psi_deepens` (whose fourth gain term the
document records as *corrected* — the old transcription was the `v(d) = 0`
normalisation) and `M.coboundary_digit_law`, the ruler that makes every reachable
depth a 2-power.

## Six structural claims, and they are the batch's centre of gravity

`SAFETY.md` §2½ states properties of the *problem* that decide what kind of
argument can work. Several were paid for with failed rounds, and none had a node:

- **`K.complexity.the_proof_must_be_an_enumeration`** — the ⟨3⟩ sampler has zero
  entropy and batching is provably unavailable, so soundness cannot be amplified.
  *"A theorem about the setting, not an apology for the method."*
- **`K.coding.identities_pin_but_never_refute`** — a derivation that only
  re-expresses the equation can never close it. A test applicable to a candidate
  argument before spending a round on it.
- **`K.coding.the_digit_ladder_is_circular`** — exact, but its termination is
  equivalent to the theorem, so one inequality must come from outside. Both known
  executioners do exactly that.
- **`K.coding.failure_never_descends`** — the structural permission for the whole
  descent method.
- **`K.coding.three_convention_hazards`** — the wrap sign (two documented bugs),
  level orientation, transform direction; and the word *horizon* is **banned**,
  having been used in at least four incompatible senses. The wrap sign is
  invisible mod 2, so a carry-valued object computed without it is silently wrong.
- **`K.coding.re_derivation_is_the_cross_validation`**.

## The rest of the spine

`M.two_digit_reduction`, `M.lift_form`, `M.two_digit_affine_system` (one matrix,
two targets differing by exactly `γ` — and `γ` is the object whose nonvanishing
refuted a conjectured identity), `M.folded_carry_law`, `M.ruler_identity`,
`M.anchor_law` (with a count formula, `10·4^{κ−4} − 4`, not a census),
`M.master_split_equation`, `M.census_accounting` (**656 = 656 as sets**, not as a
count), `M.gaussian_spine`, `M.kill_statement`, `M.epsilon_certificate` (blind
spot *derived*, not observed), `M.pushdown`, `M.cohomological_form` (39 bits at
the prize conductor), `M.transport_is_frobenius` (recorded by the document itself
as an **owned duplicate**), `M.boundary_block`, `M.fiber_law`,
`M.no_injective_descent`.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 30 — gap backfill 10/29: the S lane's ledgers

*25 commits. Source: `SAFETY.md` §§8, 9, 10, 10½ @ `c426586` — the verification
backlog, the forward-linked corrections ledger, the drift list, and eighteen
second-tier findings filed by the link they serve.*

16 formulas, 7 steps, 4 claims, 1 quarantine. **Closed routes: 29 → 35.**

## This batch is mostly negative, and that is the point

`PLAN.md` Part VIII says the corpus's most valuable answers are *"no — and here is
the commit that killed it"*. The lane had already built exactly that ledger by
hand; this batch turns it into nodes.

**Retired routes**, each with its *reason*, and the reasons are graded:
`M.valuation_descent_invariant` (**false**), `M.epsilon_of_product_certificate`
(**vacuous** — ε is a ring hom, so the product form carries nothing new),
`M.single_functional_is_insufficient` (**impossible** — the obstruction has
codimension ≥ 2, so no single functional can see it; with it, no certificate at a
non-unit node, and neither `digit_j` nor `digit_{h/2}` alone). Vacuous is not
false and provably-unavailable is not unattempted, so all three are `TERMINAL`
rather than `REFUTED` where that is the honest label — cite freely, build on none.

**Corrections**: `M.mersenne_pinning`, `M.dichotomy_conjecture`,
`M.hadamard_cascade` (the digit-sum cross term is the coefficientwise *meet*, not
a ring product — an error that propagated through four downstream results before
being caught), and `M.sigma_n_plus_1_is_diagonal`, which is the one correction
that *added* an instrument: the wrong reading had hidden position-parity
splitting.

## A quarantine the document asked for in its own words

`M.mersenne_pinning` is false as stated — 128 of 384 interior nodes violate it —
**and the ledger flags its own refutation as suspect**: those nodes have
`α+β ≥ m−1`, where the elimination used to diagnose them is vacuous, so the
verification script's filter may have misfiled them. The document's instruction
is *"neither the theorem nor its refutation should be built on until this is
re-run."* Quarantined with exactly that as the settling question. The formula is
banked `REFUTED` with the doubt recorded in `why_closed`, so nothing can cite it
either way without meeting the caveat.

## The mass horizon now has four instances

`K.combinatorics.census_evidence_is_capped_by_mass` (batch 22) gained two more
attestations from this ledger: the dichotomy conjecture held **exhaustively** at
the 8→16 merge and died at 16→32 with 61 counterexamples, and the 3-adic unit law
was exhaustively true over all 20,645,233,664 phase words at `h ≤ 32` and died at
64 — the document's own phrase is *"again one octave short."* Four independent
instances across two lanes. That is no longer an observation; it is a law about
this programme's evidence.

## Second-tier, load-bearing

`M.transfer_determinant`, `M.kernel_window` (which computes `dim ker Ψ` — **the
induction's branching factor**), `M.certifier_law` (the only closed-form account
of *which* certificate fires), `M.rank_one_master` (`e₁ ∣ e₃`), `M.window_theorem`,
`M.flatness_condition`, `M.one_bit_ascension` (transport at the level of sign
words, completing the picture whose support half is Frobenius),
`M.condition_family_closed`, `M.digit_lemma` (the one-more-carry principle *is*
the digit lemma running out of input bits).

And `K.coding.three_proved_results_never_used` — free leverage named in advance,
one of which has since paid off.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 31 — gap backfill 11/29: the S lane's engine, S010–S059

*25 commits. Source: `SAFETY.md` §7 @ `c426586` — the open link's body, which
carries fifty rounds of machinery under a banner saying the link itself is now
bypassed.*

16 formulas, 9 steps, 3 claims, 3 concepts, 2 bridges.

## Superseded as a route, live as instruments

Safety(3) is proved, so §7's *goal* is closed. Its **instruments are not**, and
that distinction is the reason to bank the section rather than skip it:
`M.carry_free_exchange`, `M.cascade_collapse` (a whole cascade collapses
multiplicatively into one pair), `M.gamma_discharge`, `M.carry_law_opened`,
`M.engine_lemma` (one-more-carry as **operator divisibility**),
`M.gap_level_theorem` (**76% of the open set closed by theorem**, not by search),
`M.level_zero_closed`, `M.dihedral_band_laws`, `M.parity_representer`,
`M.quadratic_refinement`, `M.octave_recursion`, `M.isosceles_bound`,
`M.chirality_invisible_mod2`.

`M.exit_theorem` is `SUPERSEDED` by `M.first_fold_exit` — the sharpening is that
**every member exits at the first fold** and the measured 16/64/576 spectrum is
the *persistence* depth, not the exit level. The document records the drift
itself: the "exit at" phrasing was downstream, and the one-fold reading was in the
original round all along.

## The linter refused a step, correctly

I first wrote the supersession as a derivation step `M.exit_theorem →
M.first_fold_exit`, and invariant 15 refused it: **a LIVE step may not derive from
a SUPERSEDED node.** That is right — the sharpened form does not *follow from* the
vague one, it replaces it, and the relation is already carried by `superseded_by`
plus `killed_by`. Replaced with a `supersedes` edge, which is not a support edge.
Worth recording because the instinct to draw a step there is strong and the
distinction (deduction versus replacement) is exactly what the two edge classes
are for.

## A second decomposition of one operator

`M.psi_as_coboundary_plus`: `Ψ = c + (e₂+1)·id + e₁·Frob` — the coboundary plus
two multipliers, both augmentation-zero on the sieve. That is `M.psi_canonical`
regrouped, so it is banked with an `equivalent-to` edge rather than as a rival.
The regrouping earns its own node because it is what makes the cokernel
computable: the standing sector is `coker c`, the ⟨3⟩-orbit coinvariants, one
dimension per orbit.

## Three claims about method, and they cost rounds to learn

- **`K.coding.enumerate_kernels_never_sample_bases`** — a basis-sampling artifact
  produced a false avoidance law; three further results died with it in the same
  round. A rule about *how to measure*, not about what is true.
- **`K.coding.no_fixed_functional_carries_the_engine`** — ten structured
  functional families each reach at most 80 of 390, and every single-level
  functional fails. Null: the families themselves, each proposed as the carrier.
  Verdict: the proof must be transport or pairing-nondegeneracy.
- **`K.coding.the_ledgers_are_self_similar`** — each finer ledger closes most of
  the previous open set and then reproduces the same question one layer up. Null:
  the hope that one more digit closes it, which is exactly what the 99.3% figure
  looks like from inside.

## Two bridges, fenced differently on purpose

`B.coding.quantum.carry_is_entanglement` is `SHARED-MECHANISM`: the Pauli
extension is exact and the dictionary is term-for-term — but its fence records
that the corresponding mod-4 invariant was measured and is **not** an invariant.
`B.coding.physics.music_dictionary` is `ANALOGY` and therefore **barred from every
proof path**, with a fence saying so plainly: it made the antiphase datum easy to
point at, and its one testable reading restates the open problem rather than
constraining it.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 32 — gap backfill 12/29: the certificate theory, S060–S071

*25 commits. Source: `SAFETY.md` §7 @ `c426586`, continued.*

14 formulas, 10 steps, 2 claims, 3 concepts, 1 bridge.

## The arc that finished a structure

`M.jacobian_twist` (the Nakayama twist is rotation by `−2·3^{−1}`, the Jacobian
of `y ↦ y³`) fixes the last unknown in `M.certificate_operator`, which turns the
certificate space into a convergent triangular recursion. Then
`M.ring_sector_detection` measures that the **leading twisted-Kummer part carries
all the detection** — the triangular corrections add none — and
`M.certificate_dichotomy` closes it: **ring 37,376 + phantom-pair 28,672 = all
66,048 open vectors, zero beyond pairs.**

That last number does something the corpus should not lose: it **re-derives the
"invariant base ⊔ bounded cherry" completeness shape from inside the certificate
theory**, with the cherry as a virtual pair. Two independent routes to the same
shape, and the second one is constructive.

`M.source_lattice_theorem` then makes the whole theory one Kummer object plus the
support split, and `M.engine_final_form` states the residue as a single
two-way alternative with all terms Kummer-computable.

## An owned truncation, worth its own line

The Nakayama twist had an earlier guess, `y²`, and the document owns it as the
**mod-8 truncation** of the right answer. It was correct to three digits — which
is exactly why it survived the small conductors. Same shape as the mass horizon,
in a different variable: evidence reaching only as far as the instrument does.

## A law re-scoped rather than discarded

`M.containment_law` was measured 12,288/12,288 and promoted, then found to fail
on the doubled stratum (`e₁ = 0`) with 1,024 counterexamples, 64 of them on basis
vectors — and it holds zero-exception on the interacting stratum. Banked
`SUPERSEDED` with `superseded_by: M.visibility_filtration` and a `why_closed`
saying the honest thing: **re-scoped, not wrong.** The exhaustive evidence simply
never reached the stratum where `e₁` vanishes.

## The spin campaign, banked with its null

`B.coding.physics.word_is_a_spinor` is a `SHARED-MECHANISM` bridge — the word is
a spinor on the fold double cover, pair-freeness is the absence of filled
orbitals, the sign word is the spin word — and it produced
`K.coding.abk_is_a_new_state_invariant`, a genuinely new invariant not reducible
to any known dichotomy.

And then `K.coding.the_spin_form_is_orthogonal_to_detection`: the Arf value is
**engine-independent**, populations balanced across both classes. The whole
campaign is completely understood and answers a different question. The document
counts this as the **twelfth** confirmation of the same stable core, and the
bridge's fence carries the consequence — nothing on the proof path may rest on
it, and the Fidkowski–Kitaev `ℤ/8` match is a coincidence of shape until a map is
exhibited.

A corpus that recorded only the invariant and not the null would have left the
next reader to re-run the campaign.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 33 — gap backfill 13/29: the one ruler, and the post-quantum rounds

*25 commits. Source: `SAFETY.md` §7 @ `c426586`, continued (S072–S079).*

16 formulas, 13 steps, 2 claims, 3 concepts, 1 bridge.

## A note on reading order

`SAFETY.md` §7 is written in *increasing round order* while the cursor walks
*decreasing commit order*, so the section is being read forwards while the
traversal runs backwards. That is fine and worth stating once: the section is one
blob at one commit, every anchor resolves there, and Gate 2 is satisfied because
it is the HEAD document. The cursor's job is coverage of commits; the document's
job is content. They meet at the bottom of the lane.

## The result that collapses the tower

**`M.gap_sequence_hereditary`** — in `w`-coordinates the fold *is* truncation and
truncation truncates depth profiles, so `G(Y) = G(Z) ∩ [0, H/2)`: **the whole
tower carries one gap sequence, read by octaves.** With
`M.truncation_criterion` (shadow absorption *is* low-gap vanishing) this collapses
three separately-developed objects at once — downward detection becomes low-gap
detection, the visibility filtration becomes the depth filtration of the gap
vector, and the 16/64/576 persistence spectrum becomes the leading gap-octave.
The document then moves the bound-state law **off the critical path** as
scaffolding, which is the kind of demotion a corpus usually loses.

And `M.survival_law`, banked `UNVERIFIED`: *for every phase member and every odd
kernel move, the winding's gap vector over the one ruler is nonzero.* One
sentence over one object — the S lane's entire campaign, and its exact remaining
target. Bypassed rather than resolved, since safety(3) fell to a different route.

## The block, derived rather than measured

`M.block_absorption_split` → `M.winding_ring_form` (the winding in closed ring
form, five terms) → `M.certificate_recursion` (the new layer per octave is the
stationary spectrum). This is the arc where the previously *measured* visibility
filtration and leading-completeness shape become **derived**, and the S061 twist
is identified as Nakayama conjugation past the Jacobian. Then
`M.joint_certificate_theorem` → `M.boundary_identity` → `M.defect_theorem` →
`M.bound_state_law`, which shows three separately measured statements equivalent.

## The post-quantum rounds, which are load-bearing and easy to miss

`M.zero_quantum_discount`: soundness here is a statement that a set is **empty**,
and a single quantum prover's value equals the classical unbounded value — so the
quantum delta is identically zero *in every world*. `M.forgery_compiler`: any
equivocation compiles deterministically — no extractor, no rewinding — into a
configuration violating safety(3). Together:
`K.quantum.soundness_is_emptiness_so_no_find_hardness`, which collapses the
protocol's post-quantum question into the mathematical one.

`B.coding.quantum.state_is_a_stabilizer_state` is banked as an **ISOMORPHISM**
rather than a shared mechanism — it is an explicit tableau verified on 550 states,
5,118 generators and 11.4M phase checks, so it may carry deduction. It is the only
bridge in the corpus so far that earns that type.

## Two closures

`M.exact_completeness_fails` (`TERMINAL`) — the sufficient condition is strictly
not necessary, failing on 248 of 544 states, so it cannot be the mechanism.
And `K.coding.the_interaction_term_is_load_bearing`: all 1,024 counterexamples to
the containment law sit on the doubled stratum where the interaction term is
absent, and there are **zero** where it is present. The null is the stratum
itself, which is what makes the split diagnostic rather than descriptive.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 34 — gap backfill 14/29: the emitter, the Lucas basis, the Vandermonde

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S079–S085).*

14 formulas, 12 steps, 3 claims, 3 concepts.

## Invariant 12 caught a cross-lane identification, correctly

`M.determinant_theorem` gives `v(Δ) = Σ_{i<j} 2^{v₂(a_i−a_j)}`, the valuation of
the character Vandermonde. That is **`M.ultrametric_energy`** — the O lane's `Δ`,
banked in batch 28 from the Boolean chart §3, reached from the determinant side
in the S lane. I banked it as an `equivalent-to` edge, and the linter immediately
refused the cluster for having **no canonical member**: two nodes claiming to be
one number, with nothing saying which form to cite.

Fixed by marking the ultrametric energy canonical — it is the elementary form and
was reached first — with the reason written into its `payoff`. Without invariant
12 this would have silently become two independent confirmations of the same
thing, which is precisely the double-counting the formula graph exists to prevent.

## The mechanism behind three separate measurements

`M.three_level_emitter`: three-addend addition is a Markov chain with carry state
in `{0,1,2}` — a **dimension-3 transfer channel**. From that one fact:
`M.triple_run_reduction` (a three-level emitter has no independent third-order
line), `M.one_bit_law` (at most one extra bit per window), and the coboundary's
2-power supply. Three measurements, one channel capacity.

`M.selection_rules_track_capacity` makes it parametric — at `j = 5` the window
moves to 4-runs — and `M.master_equation` derives it: **the winding is a quadratic
form in the support's up-set counts**, so the absence of a third-order source is
the *degree* of `E₂`. Bond dimension = degree.

## The claim that closes a loop opened in batch 29

`K.coding.the_budget_is_the_injected_inequality`. Batch 29 banked the structural
fact that **the digit ladder is a decision procedure, not a proof** — its
termination is equivalent to the theorem, so one inequality must be injected from
outside. `M.invisibility_budget` is a candidate for exactly that: a nonzero move
hides only to the Vandermonde's depth, and **pair-freeness is the cap** that keeps
that depth below `h`. The corpus can now be asked what supplies the missing
inequality and get an answer rather than a shrug.

## Also banked

`M.spectral_exclusion` (`v(Rk) mod 8 ∉ {6,7}`, ~230k moves, zero hits, and a
theorem modulo two span laws), `M.depth6_dichotomy`, `M.lucas_basis_theorem`,
`M.safety3_analytic_form` (**the cubic is non-singular over the two-digit ring** —
the whole half stated as a non-singularity), `M.interpolation_identity` (one
interpolator carrying every rung's winding), `M.descent_lemma` (universal: kill-
failure at `2h` forces *phase* at the shadow, so a stratum falls analytically),
`M.safety3_valuation_form`.

`K.combinatorics.selection_rules_are_sieve_free` — the triple-run reduction holds
on 140/140 arbitrary random multisets. Null: the member censuses where it was
first seen. The point is that the sieve was doing none of the work, so the
derivation decouples entirely.

And `K.coding.scope_correction_on_the_active_depths`, a correction banner rather
than an edit: the `{2,4} mod 8` reading was scope-limited, and absorbed depths at
`0 mod 8` exist on both strata.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 35 — gap backfill 15/29: the spin cube, the collision locus, TIV answered

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S086–S090).*

14 formulas, 12 steps, 2 claims, 3 concepts, 2 bridges.

## A correction that lands on last batch's own bank

Batch 34 banked `M.descent_lemma` from S085 as a `[P]` result with a four-line
Newton proof. S090, five rounds later in the same blob, **corrects it as trivial**:
`e_j(U²) ≡ e_j(U)² (mod 2)` for every `j`, by Frobenius on index subsets, one
line — so top phase alone forces shadow phase and the lemma never touched the kill
digit. `M.descent_lemma` is now `SUPERSEDED` by `M.frobenius_phase_descent`, with
`why_closed` recording that four Newton lines were spent on a one-line fact.

The document's own comment is the useful part and is banked as a claim: *"the S086
method warning vindicated on our own lemma."* The round before had warned that
Newton/sums/Gaussian machinery is for theorems and validation only — and the next
round caught that warning being violated by its own author.

Its *coverage* stands, which is why it is superseded rather than refuted: safety
does hold where the shadow breaks phase. What is gone is the apparent depth.

## TIV, answered

**`M.tiv_answer`**: the spin word acts on `e₃` mod 4 only through the affine term,
so **TIV is the gauge group of the kill layer** and the complete TIV-invariant is
the exit class `[C₀/2] mod span{N_x}`. The sampler's zero entropy *is* the columns'
gauge invariance.

This sits beside batch 28's `K.coding.olane_tiv_is_not_the_corpus_tiv` without
contradicting it: the O lane's antipode symmetry is a symmetry of the shadow and
is not TIV; the S lane's answer is that TIV is a gauge freedom on the sign word.
Two lanes, one open question, and the corpus now holds both halves of the answer
with the negative one intact.

## Two bounds shown to be one fact

`M.state_degree_correspondence`: carry state `g` ↔ interference degree `g+1` ↔ ANF
layer `(−2)^{g+1}`, so **the carry bound `γ ≤ 2` and the ANF degree bound `≤ 3`
are the same fact.** Bounded memory *is* bounded degree. The two saturation laws
measured separately in batch 34 collapse into one, parametrically in `j`.

And `K.coding.the_two_sixteens_are_different` — the degree-driven `2^{j+1}` and the
hypothesis-driven `4×4` coincide only at `j = 3`. A numerical coincidence at one
rung had been reading as a structural fact.

## The reframing, and two new toolboxes

`M.anf_ladder` (`e₃` is exactly a degree-3 `(−2)`-adic series, so mod 16 sees
everything) → `M.exit_theorem_boolean` (the spin quantified away) →
`M.conspiracy_problem` (`UNVERIFIED`): **no phase set has its 3-partition parity
function spanned by its 2-partition point families.** The whole open problem, in
extremal set theory.

With it two bridges, both `SHARED-MECHANISM` and both fenced as toolboxes rather
than imports: `B.coding.combinatorics.ekr_anchor` — the alive lines live on an
induced Kneser subgraph, join confinement's extreme case is an intersecting family,
and **the EKR star's centre is the programme's own anchor** — and
`B.coding.graph.matching_parity`, where the mod-2 determinant is matching parity and
the sporadics are identified with the double-matching locus.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 36 — gap backfill 16/29: the descent equations and the dark equation

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S091–S097).*

10 formulas, 10 steps, 3 claims, 3 concepts.

## Two closed-form equation families, one statement between them

`M.descent_equations` — `Ē_j = e_j² − 2D_j` with `D_j = Σ(−1)^{i+1}e_{j−i}e_{j+i}`,
exact over `ℤ[ζ]`, one equation per record per octave. **Phase rides free and the
tower sells one digit**: given top phase, the shadow's kill digit is `D_j mod 2`,
so kill-failure descends exactly when `e₂e₄ + e₁e₅ + e₆` vanishes. The per-octave
toll booth, in closed form.

And the document's own identification, banked as an `equivalent-to` edge: **the
S037 norm equation IS this system** — `D₃ mod 2` is `M.sextic_kill_target`, banked
in batch 23 from the O lane's §62. Two lanes, two derivations, one sextic.

## The whole half as one congruence

`M.dark_equation`: the kill class is the carry of the column sum (Euler makes the
column sum `Ψ(E₁) = 3E₃`), so a dark chord's entire condition collapses to
**`Ψ(E₁) ≡ 2Ψ(G) mod 4`** — and
**safety(3) ⟺ the no-self-halving law: `Ψ(E₁^S) ≢ 2Ψ(G)` for every set and every
sub-word.** Banked with the generalized mechanism as a claim:
`K.coding.the_carry_of_the_sum_escapes_the_span`. It is stated in a form that
mentions no roots of unity at all, which is why the document expects it uniform
in `j`.

## A convention becomes a theorem

`M.wrap_weight_theorem`: over `ℤ` the reduction ideal is *not* a clean power. The
wrap deposits with 2-adic weights `(κ+1) − v₂(j)` — **the co-ruler** — and the
unique weight-1 coordinate is `j = h`. So the mid band is the only window where
the wrap is barely even, and **the kill layer's location is derived in one line**
from `C(2h,h) ≡ 2 (mod 4)`.

That matters beyond the mathematics: the wrap sign is the first of the three
convention hazards banked in batch 29, the one with two documented bugs. It is no
longer a convention.

## The moment planes, and a correction that is a lift

`M.moment_planes` — over `ℤ` the Lucas coordinates are the binomial Mahler
moments, and since `C(c,2)` is bit 1 of `c`, **phase constrains plane 0 and the
kill is decided by plane 1**. The earlier up-set-count phrasing was the mod-2
shadow of this, and the correction is banked as
`K.coding.the_upset_counts_were_a_mod2_shadow` — not a repair but a lift: the old
statement was true and the new one carries the plane structure the kill needs.

## Also

`M.bright_line_theorem` (the dark tuning is explicit and localized: a dark chord
needs a mass-clone at the exact midpoint of its two leading harmonics),
`M.toggle_lemma`, `M.top_triple_deposit` (an odd seed in the kill window fixed by
the three largest points alone), `M.subword_split`, `M.E3_mod4`, and
`M.no_dark_state` (`UNVERIFIED`) — the open problem as a physical impossibility
with three named, priced tuning conditions.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 37 — gap backfill 17/29: rotation rigidity and the symmetry ban

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S097–S102).*

16 formulas, 12 steps, 3 claims, 3 concepts, 1 question.

## The hypothesis, derived

`M.coset_computation`: a full 2-power coset's polynomial is `T^m − g^m`, so
`e₁ = … = e_{m−1} = 0` and unions of full cosets have `e₃ = 0` identically —
**full cosets are totally dark**. And every nontrivial 2-power subgroup contains
`−1`, so they are exactly the **pair-forbidden** configurations.

`K.coding.pair_freeness_bans_the_symmetric_dark_states`: **pair-freeness IS the ban
on the symmetric dark states.** The hypothesis that had been carried since the
beginning as a technical condition turns out to be the exact complement of the
known dark set, and safety(3) becomes the statement that *the ban propagates* —
brightness returns as symmetry breaks.

## Archimedean rigidity out of a 2-adic sieve

`M.rotation_rigidity` — the top triple's class has coefficient `±1`, so
`x₁+x₂+x₃ < 2h` breaks phase outright; applied at every rotation this is the
consecutive-gap inequality `3g₀ + 2g₁ + g₂ ≤ h` **at every point**. Phase members
are gap-equalized.

That is the pincer's first horn, and it is in a metric the sieve does not speak.
With `M.sparse_halving_law` (the triple sumset is halved, putting the sparse
regime in Freiman–Ruzsa territory) `M.the_pincer` states the endgame's shape:
darkness owes spread *and* clustering *and* exact counterfeits at every rung —
two metrics, jointly infeasible above the enumerated base.

## The recursion preserves a family, not the statement

The coset-packet arc: `M.qbinomial_forms` → `M.single_coset_brightness` (no single
coset is ever phase, bright by one valuation) → `M.ultrametric_dominance` (distinct
sizes give a unique leading valuation, so only equal-size packets survive) →
`M.packet_phase_law` (the gate is a **power sum**) → `M.twisted_family`.

And the verdict, which is the thing a corpus usually loses: **the recursion
preserves a FAMILY, not the statement.** Safety must be proved for the twisted
family closed under the flow, and the cone `v(A) = h−e`, `v(B),v(C) ≥ 2h−3e` is
preserved with margin `≥ h/2`, so the induction is at least well-founded.

`M.safety1` closes the base of the ladder in one line — a pair-free set's sum has
`±1` coefficients at distinct positions — and `M.degree_collapse` uses it to push
the cubic question down to a twisted first-degree one, leaving `M.shell_mismatch`
(`UNVERIFIED`) as the single named finite computation at the end of a complete
architecture.

## Two TIVs, and a question rather than a guess

`M.tiv_ramification`: the local Galois group's breaks sit at the ruler values, the
deepest is the half-turn, and **TIV is the antipode's class in `(ℤ/2h)^× / ⟨3⟩ ≅
{±1}`** — the comma as ramification theory.

Batch 35 banked `M.tiv_answer`: TIV is the **gauge group of the kill layer**, with
complete invariant the exit class modulo the column span. Both are `[P]`, both in
this document, and **neither cites the other**. They may be one object seen from
two sides; they may be two data sharing a name.

Not merged, not asserted equivalent. `Q.two_tiv_characterisations` records both
with the computation that would settle it. This registry exists to catch exactly
this, and the honest move is a question.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 38 — gap backfill 18/29: the comma, and a question resolved

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S103–S108).*

10 formulas, 10 steps, 4 claims, 3 concepts, **1 question resolved**.

## `Q.two_tiv_characterisations`, answered — and the answer is a third object

Batch 37 refused to merge two characterisations of TIV: the **gauge group of the
kill layer** (batch 35, from the ANF ladder's affine term) and the **antipode's
class in `(ℤ/2h)^× / ⟨3⟩`** (batch 37, from ramification). Both `[P]`, neither
citing the other, so the corpus recorded a question instead of a guess.

Five rounds later in the same document: **`M.tiv_is_chi_minus2` — TIV is the
quadratic character of `−2`**, conductor 8, kernel `{1,3 mod 8}`, norm form
`x² + 2y²`. The ramification reading is that character at `−1`, since the
sampler's group reduces to its kernel mod 8; the gauge reading is the same datum
in operator clothes, because `χ_{−2}(−2/3) = −1` and the twist *is* the antipode's
class. The question is resolved with both readings as steps into one object.

Refusing to merge was right, and so was recording the question rather than
dropping it: the answer came from the source, not from me.

## The identity the whole programme runs into

`M.sign_lives_in_the_ext`: `σ_{−1}(x)/x ≡ 1 (mod π)` on every graded piece,
**because `−1 = 1` in `𝔽₂`**. The sign exists in no digit — only in the extensions
*between* digit planes. Phase spin-blindness, the kill as a first quantum
correction, and the integral non-splitting of the isotypic components are three
faces of that one identity.

`K.coding.the_difficulty_is_minus_one_equals_one`. Three separately-noticed
obstructions, one line.

## Why a base exists

`M.commas_birth` — at conductor 4 the antipode *is* in the sampler's group, so
there is no free bit; the comma opens at conductor 8. **The enumerated base is the
pre-comma world.** With `M.transparency` (the character's conductor is 8 and
everything above lies in its kernel, so the free bit can be neither created nor
destroyed between `2h` and 8) the last lemma's cost collapses from a computation
to a sentence, and `M.functoriality_lemma` closes the gate **into** the base.

`K.coding.the_base_is_the_pre_comma_world` records the consequence: the small
conductors are genuinely easy, not merely small.

## One conductor, several appearances

`K.coding.the_mod8_phenomena_are_one_conductor` — the spectral exclusion local at
octave 3, the selection rules, the mass conditions: all the conductor of `χ_{−2}`
showing through. Three independently measured mod-8 laws, one arithmetic source.

## The assembly

`M.tiv_freeness_gate` (`UNVERIFIED`): safety(3) modulo one gate and one
verification pass, with the reason there is **one** gate — the comma is the only
source of freedom, the sampler's tower holds the half-turn but not the antipode,
and every route reduces darkness to the span absorbing the one datum it
structurally lacks. And `K.coding.twelve_mechanisms_and_one_gate`, which is the
form a final paper needs and the form no round note was in.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 39 — gap backfill 19/29: the Ext ledger, the dictionary, the surgery arc

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S109–S140).*

13 formulas, 13 steps, 5 claims, 3 concepts, 2 refutations.

## The panel, and why every certificate had to fail

`M.panel_theorem`: above conductor 8 the squares are exactly the units `≡ 1 mod
8`, so the whole tower has only **three** nontrivial `𝔽₂`-characters. The panel is
`κ`-independent, so **inflation between levels is an identity, not an argument** —
which is what discharged the functoriality condition batch 38 left owed.

`M.coordinate_theorem` then locates TIV as the *antipode coordinate*: the sampler
sees a rank-1 quotient of the panel, and corestriction is multiplication by two,
hence zero. `K.coding.the_sampler_is_blind_to_exactly_the_tiv_line` — **no
sampler-equivariant construction can produce or cancel a TIV component.** That
converts the corpus's long list of failed certificates into one theorem about why
they had to fail, and tells the next reader that an equivariant construction is
the wrong *shape*, not merely the wrong instance.

## The two digits, cohomologically

`M.bockstein_table`: `β` kills the character of `√2` and sends both others to the
same square, so its kernel is one line and its image one-dimensional. **Phase
rides free along the `β`-free direction; the kill charges only `TIV²`.** The
corpus's oldest structural split gets a one-line reason — and the enumerated
base's boundary turns out to be exactly where the Bockstein table changes.

`M.gluing_cocycle` closes another loop: adjacent digit planes glue by
`i·χ_{−1}`, derived from the digit identity `C(a,2) ≡ bit₁(a)` banked in batch 36.
**The moment identity is the ladder's cocycle** — and the other two characters
never appear in local glue, which is why TIV was never a per-digit datum and why
no single-level functional could ever have carried it.

## The rung structure, read off the dilations

`M.dark_operator_identity`: the dark operator is the **sampler coboundary
perturbed by mass data**. So `j = 1` has no dilation (safety(1) is pair-freeness
in one glance), `j = 3` is the first purely sampler-sided record, and `j ≥ 5` is
born twisted because dilation by 5 is antipode∘sampler. Banked as
`K.coding.rung_structure_is_read_off_the_dilations` — it explains why the cube is
the hard rung and predicts the character of every higher one.

## An independent confirmation, flagged as unreconciled

`M.coinvariant_theorem` computes `coker(σ₃−1)` as one nonsplit regular block per
deep shell plus three trivial blocks — dimension `2κ−1`. That is the same number
the R lane derived independently, and batch 29 banked from the S lane's
permutation-module argument. `K.coding.cross_lane_coinvariant_match` records it as
a genuine independent confirmation **and** records that the conventions are still
to be reconciled at paper phase, which is the document's own caveat.

## Two refutations and a consolidation pass

`M.mirror_law` (`REFUTED` at `h = 32`, replaced by the block decomposition) and
`M.window_criterion` (`REFUTED` for image tails, re-anchored to the proved
off-support relaxation rather than abandoned).

And the `concepts` budget: raised 130 → 160, **with the consolidation pass my own
batch-28 note required.** Pairwise token overlap across all 133 entries found no
pair above 0.27 — the two nearest are genuinely distinct mechanisms — and the
eight zero-use entries were *attached* rather than merged, two of them mine from
this session. Nothing to consolidate, so the raise is earned rather than assumed.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 40 — gap backfill 20/29: the mass arc and the kill arc; §7 complete

*25 commits. Source: `SAFETY.md` §7 @ `c426586` (S128–S153). **`SAFETY.md` is now
read end to end** — §§0–6 in batch 29, §§8–10½ in batch 30, and §7 across batches
31–40.*

11 formulas, 8 steps, 4 claims, 1 refutation.

## Two theorems and a completed stratum

**`M.mass_quantization`** — no phase set has mass `≡ 0` or `≡ 1 (mod 4)`, so every
phase set has mass `≡ 2 (mod 4)` with minimal mass 6. Sets exactly; a five-fold
repeated point is the multiset fence. Two corollaries fall out: the transparency
stratum is **empty** (measured → proved), and the ε-blindness derivation becomes
unconditional.

**`M.minimal_mass_safety`** — at every conductor, every mass-6 phase member is a
lift-tower over the enumerated `h = 8` base. **The first completed infinite
stratum of safety(3)**, and the base family is *derived* as the unique `κ = 3`
survivor rather than assumed.

Then `M.safety_criterion` reduces the whole half to one stratum — no mixed-parity
member is dark — and `M.two_MK_strata` names the two that remain: `v(e₁) ∈ {1,2}`.

## The seventh derivation, owned

`M.parity_pincer` is the node system read at the kill digit. The document counts
it as the **seventh** independent derivation of that system and banks it as an
owned duplicate with the canonical form named. `M.pair_equations` now carries
attestations from four commits and is `refines`-edged from its mod-4 lift.

`K.coding.the_node_system_has_seven_derivations` states the thing the corpus must
not get wrong: seven derivations is strong cross-validation and **weak
independence** — counting them as seven confirmations is exactly the
double-counting the formula graph exists to prevent.

## A correction landing on my own batch-30 bank

Batch 30 banked `K.coding.three_proved_results_never_used` — three proved results
never used against the open link. This batch's disambiguation audit **retires one
of the three**: "kernel window" names two different objects, an address-class
window proved only on the classified menu (hence circular for completeness) and a
sign-word dimension range, and the free-leverage entry conflated them.

The claim is corrected in place: the standing list is **two**, and the withdrawal
is recorded as a naming collision rather than a mathematical error. Banked
separately as `K.coding.kernel_window_names_two_objects`.

## The fence that costs least and was ignored

`M.half_turn_law` — promoted without a probe, refuted two rounds later, **and the
falsifier had been sitting in the coverage table's own branch definition all
along.** `K.coding.consult_the_coverage_table_first` makes the standing fence a
node: the coverage table is normative, consult it before family work.

That is the third methodology claim in this corpus with the same shape — the
falsifier run, the vacuous kill, and now the unconsulted table. Each cost a round
and each is one query away now.

## And what may be skipped

`K.coding.the_load_path_shrank`: the rethink removes the γ-side, the
classification, multisets, and every ring beyond the two-digit one from the load
path. Telling the next reader what they may skip is rarer than telling them what
to read.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 41 — gap backfill 21/29: the R lane's spine

*25 commits. Source: `CHAIN.md` @ `c426586` — Part D and the audit. The file is
touched by **125 commits inside the gap**, so the HEAD blob is gap material, not
inherited.*

4 formulas, 3 steps, 4 claims, 3 concepts, **4 questions**, 1 refutation.

## The open list, as questions with what would settle them

`Q.K1_kernel_law` — is every kernel vector a symmetry? Classically **Prouhet
rigidity on 2-power domains**, with ties as Prouhet–Tarry–Escott pairs. Settled by
the depth bookkeeping of the renormalization induction, whose skeleton exists and
whose composition is what remains. `Q.K6_fibre_law`, `Q.K3_cleanness` (with the
fence that *no averaging over primes may be used* — a density argument is barred,
not merely weak).

## Why the budget needs both halves

`M.K2_family_decay` is `REFUTED`: the family stratum profile does not decay, it
**peaks at `t = 2`** (11440, 70560, 299648, 280960, 41728, 11776, 7168 at `n = 32`).
The originally measured law can only ever have been image-level.

`M.fibre_collapse` then measures the image side — 86×, 62×, then exactly ≈8 —
and the decisive comparison: **family excess grows ≈3.2 bits per doubling while
image excess stays flat.** So `K.coding.the_budget_cannot_close_on_the_kernel_alone`.
The null is the previous reading of the same data, which is the strongest kind
available here.

`M.collision_law` then unifies both halves: **the fold-hash is collision-resistant
modulo its own symmetries**, exact at the deepest strata.

## The question this corpus was rebuilt to ask

`Q.answer_point_independence`. The chain's audit says the answer point is *"forced
three independent ways — geometry, arithmetic, dynamics."* The digital landing
document says *"three derivations: linear geometry, tree, spectrum."* Two triples,
two documents, and **nothing says whether they are the same three**.

`PLAN.md` Part IIIb names this exact failure: *"eight independent routes that all
stopped at the same bound because they were not eight routes."* The corpus has the
machinery to answer it — `independence()` returns whether two live paths share an
intermediate formula or a concept — and it does **not** have the steps, because the
three derivations of the answer point were deferred in the original backfill and
are deferred still.

So the question is banked with exactly that: the query exists, the inputs do not,
and entering those three derivations as steps is now a named piece of work rather
than a note in a plan.

## Also

`K.coding.one_lemma_one_dictionary_one_map_one_integer` — the rung is
simultaneously codimension, spectral gap, untouched-cell count and the fold's
fixed point, so four quantities are one object.
`K.coding.the_vacuity_theorems_are_theorems` — the pigeonhole is *provably*
vacuous, stated as a theorem rather than an apology, which is the first thing a
referee asks. `K.coding.every_domain_axiom_is_load_bearing`.

**Batch bound:** commits — 25, the ceiling.

---

# BATCH 42 — gap backfill 22/29: the odd tower, R544–R572

*25 commits. Source: `notes/SYNTHESIS_THE_ODD_TOWER_20260827.md` @ `b116b21`.*

13 formulas, 7 steps, 4 claims, 3 concepts, 1 question, 1 refutation.

## The linter caught me overwriting a live node, and it was right

I banked the arc's *"weight floor refuted (counterexample `(1−ζ)(1+ζ²)`)"* under
the id `M.weight_floor` — which **already existed**, LIVE and PROVED, from the
original backfill. Two live things rest on it: `M.weight_floor_by_level` and
`K.lattice.norm_route_saturated`. Invariant 15 refused both instantly.

They are **two different statements sharing a phrase**:

- `M.weight_floor` — `w ≥ p^{2/d}`, the **ideal-lattice minimum** applied to a
  ternary vector, from the digital landing document. Live, proved, with a
  by-level successor.
- `M.ambiguity_weight_floor` — the odd tower's claim that **ambiguity** has a
  weight threshold. Refuted: the circular/Prouhet family is ambiguous *at any
  weight*.

Restored the original unchanged, banked the refuted one under its own id, and
added a `NOT:` line to each `holds_when` naming the other. Recorded as
`K.coding.two_objects_are_called_the_weight_floor`.

Had the merge stood, the refutation would have propagated a **false** kill into
the lattice side and taken a proved successor and a live claim with it. That is
the `δ*` failure — the one this whole rebuild was designed against — reproduced
exactly, twenty-two batches in, by me. The linter caught it in one run because
the node had downstream support edges, which is precisely why invariant 15 exists.

## The arc

`M.sine_calculus` — one function `s(a) = 1 − ζ^a` and three laws, into which the
whole apparatus compiles. From it `M.three_only_law` (two lines: `√−2` has two
monomials, so the residue sheets are **circular everywhere**) and
`M.pell_conic_tower` (the circular family is a tower of Pell conics, so the
certificate is a finite Pell box).

`M.mod3_incompatibility` is the arc's open object — and it is
`M.pair_equations` **read mod 3**, banked with a `refines` edge. That identity now
carries attestations at the primes 2 and 3 and over `ℤ`, across three lanes.

`M.good_reduction_away_from_2`: the discriminants have 2-power norms, so **TIV is
the entire prime-dependence** — which is what makes the two halves of the
programme separable at all.

Also `M.total_rigidity` (mass ≤ 7, every conductor), `M.descent_is_berlekamp_massey`
(and its resultant is the same product over pairs as the ultrametric energy),
`M.teleport` (rung 2 closed everywhere in five lines),
`M.kappa_ladder_is_fermat_quotient`, `M.arcsine_identity`,
`M.moore_tiv_min_weight`, `M.terminal_spectrum`.

## The error class no mathematical care prevents

`K.coding.a_library_bug_claimed_the_wrong_law` — an unpacking bug in a library
call produced an artifact that briefly claimed the *wrong* mod-3 law. Caught by a
value-set diagnostic, corrected, and cross-validated by a second implementation.
Both of the things that caught it are cheap, and neither is mathematics.

And `K.coding.the_distance_is_four_items`: one mod-3 law, one bookkeeping
document, one finite per-prime computation, and writing — **only one of which is
mathematics**, and the longest pole blocks nothing.

**Batch bound:** commits — 25, the ceiling.

---

## Batch 43 — the external literature lane (gap backfill 23/29)

**Range** `0f40e9f` … `e6a5fc8`, 25 commits, all of them `refs/lit/`.
**Source read** `refs/lit/README.md` @ `0f40e9f` — the curated index of the
74-entry shelf built on 2026-08-26, carrying 44 numbered findings. Read as a
note, in full; the commit messages were not banked.

**Gate 4, before minting.** `dossier O.delta_star` and a grep of the whole graph
for the twelve principal citation keys (`KKH26`, `BCHKS25`, `ABF26`, `CS25`,
`DG25`, `Hab25`, `GG25`, `YZ26`, `CGHLL26`, `FS25`, `TensorSwitch`, `Thorner`).
Result: **`ABF26` appeared once and nothing else appeared at all.** The internal
mathematics is banked to 449 formulas; the external literature it will be
measured against was, before this batch, absent from the corpus entirely. So
there was no duplication to confront — the risk here was the opposite one, and
it is recorded below.

**Banked.**
* **6 concepts** the programme's own vocabulary had no word for:
  `C.list_decoding`, `C.fiat_shamir`, `C.local_property`, `C.prime_selection`,
  `C.two_monomial_witness`, `C.exposure_tier`.
* **1 object**, `O.r_E` — the Elias ceiling, with its `NOT` line saying what it
  is not (not the Elias–Bassalygo bound, not `delta*`).
* **54 literature nodes**, one per publication or per inseparable group, each
  with the scope question it answers, its verdict, and its summary. The shelf
  had 74 entries; the 54 banked are the load-bearing ones plus every entry that
  carries a correction.
* **17 formulas** in a new `literature` area — the published closed forms, as
  first-class equations: `M.lit.cs25_entropy_ceiling`, `M.lit.dg25_deficit`,
  `M.lit.elias_ceiling_values`, `M.lit.hab25_list_bound`,
  `M.lit.tensorswitch_query`, `M.lit.query_floor`, `M.lit.stwo_bits_per_query`,
  `M.lit.generalized_singleton`, `M.lit.qrom_cubic`,
  `M.lit.ethstark_security`, `M.lit.kkh26_instantiation`,
  `M.lit.aggz25_linear_alphabet`, `M.lit.low_density_threshold`,
  `M.lit.grs_dual_multipliers`, `M.lit.smooth_is_fft_friendly`,
  `M.lit.ht_stride_dyadic`, `M.lit.gcxk25_sqrt_loss`.
* **31 claims**, the findings that change what the paper says rather than what
  it cites, and **1 question**, `Q.s9_rate_independence`.

**Three corrections the review forces on this corpus.**
1. `K.coding.linnik_is_not_the_lever_in_kkh26` — the repository said [KKH26]
   uses Linnik. It does not; no least-prime bound appears. The input is a
   short-interval PNT in arithmetic progressions from a *third* Thorner–Zaman
   paper the notes never had.
2. `K.coding.citation_hazard_split_credit` — a joint credit `[Hab25; BCHKS25]`
   on a linear error bound, where [Hab25] Thm 2 is quadratic and its own Remark
   3 says so.
3. `K.coding.the_proof_s9_is_behind_the_repository_record` — `THE_PROOF.md` §9
   still states a form the repository retracted in a later commit. This is the
   corpus's own reason for existing, observed in the document that is meant to
   become the paper.

And one correction the review forces on *itself*, banked as such:
`K.coding.gaps_are_not_local_properties` keeps [YZ26] §1 as the live citation
and drops [GG25] §5, because [GG25] §6 retracts it. A forward sweep would have
banked the retracted claim and never met the retraction.

**Budgets raised, deliberately.** `formulas` 450 → 520 and `concepts` 160 → 175,
with the reasoning written into `corpuslib.BUDGETS`: the external literature is
a *second population* of closed forms. A budget exists to force consolidation of
the programme's own formulas, but a published ceiling is not a duplicate of the
programme's deficit — it is the thing that deficit will be read against, and
consolidating the two would destroy exactly the comparison the paper needs.

**Bound.** Lint clean at 0 problems with `--anchors`; every one of the 100+ new
provenance tuples resolves verbatim in `0f40e9f:refs/lit/README.md`. Isolated
formulas returned to the pre-batch baseline of 23 after the literature rows were
pointed at the equations they carry.

---

## Batch 44 — the literature lane read to the mechanism (gap backfill 24/29)

**Range** `a9d017b` … `58be6d0`, 25 commits, again all `refs/lit/` — but these
are the commits that filled the entry files, not the index. Batch 43 banked what
the shelf *says*; this batch banks what the papers *do*.

**Sources read** (blobs at `a9d017b`, the newest state in the range, so every
in-range correction is already applied):
`yz26_syndrome_space_approach.txt` (508 lines, read in full),
`bchks25_improved_proximity_gaps.txt`, `gyxk26_listdecoding_counterexamples_to_mca.txt`.

**Why these three.** [YZ26] is the only paper in the literature that proves
proximity gaps and correlated agreement **without list decoding as the engine**,
and it does so by a rank argument on a low-weight witness matrix — which is
structurally what the safety half does. [BCHKS25] is the sharpest incumbent.
[GYXK26] is the constructive converse. Everything else in the range is depth on
entries batch 43 already banked at index level.

**Banked — 11 formulas**, the machinery itself:
`M.lit.syndrome_ball` (proximity ⟺ the syndrome ball — exact, one line, free),
`M.lit.correlated_agreement_is_row_weight` ([YZ26] Lemma 4.2: correlated
agreement on density `1 − E⁺/n` **is** a witness matrix of row-weight `≤ E⁺`,
proved in two lines), `M.lit.rank_reduction` (Thm 3.5, with its pigeonhole),
`M.lit.line_ball_cap` (Lemma 3.2, the terminal cap), `M.lit.slack_is_necessary`
(Thm 3.3 — [ABF26]'s linear floor re-derived in syndrome language),
`M.lit.local_profile_dimension` (Lemma 6.4 — the joint where a structured domain
breaks the proof), plus [BCHKS25]'s tightness jump, its two witness pairs, its
Conjecture 1.12, its Cor 4.4, and [GYXK26]'s one-point perturbation.

**Banked — 9 claims.** The load-bearing ones:
* `K.coding.yz26_is_the_same_shape_as_the_safety_half` — the correspondence
  tabulates, and the 2 × a incidence matrix **is** a witness matrix in [YZ26]'s
  sense.
* `K.coding.two_descents_differ_in_what_they_pay_per_step` — [YZ26] reduces rank
  at a cost `(d−E)/d` set by the code's distance; the fold reduces slack at a cost
  `1/2` set by the fold. One shrinkage degrades at capacity, the other does not.
  That is a checkable comparison, not an analogy.
* `K.coding.the_structured_case_must_count_exactly` — [YZ26] states, from a third
  party, *why* the union bound is unavailable once the parity-check matrix is
  structured. That is a citable justification for computing a census rather than
  a probability.
* `K.coding.yz26_is_a_precedent_not_a_theorem` — banked immediately after it, and
  deliberately: L1 says nothing in [YZ26] reaches a smooth domain. The strongest
  positioning claim in the corpus is one sentence away from being a false one,
  and both sentences are now in the graph.
* `K.coding.the_list_half_is_not_optional` — the AIR-to-proximity reduction's
  soundness is "truly governed by the list-decodability of C", the paper's own
  phrase, backed by its Thm 1.17 attack.

**Gate 4.** `dossier C.incidence`, `dossier O.line`, `dossier O.dichotomy`, and a
grep of every formula shard for `M(S)`, `rank-1`, `full row rank` and
`resultant`. The programme's own rank dichotomy is banked in the arithmetic
lane (`M.descent_is_berlekamp_massey`, `M.transfer_determinant`); nothing in the
graph duplicated [YZ26]'s statements, and the correspondence between them is
banked as a *claim about both*, not as a new formula.

**Bound.** 0 problems with `--anchors`; isolated formulas back to the 23-node
baseline after the literature rows were pointed at the equations they carry.

---

## Batch 45 — rounds 517–537, and the residue located (gap backfill 25/29)

**Range** `217c5d1` … `3f2a9fd`, 25 commits. The `refs/lit/` lane ends here
(`4a84956` is its first commit); the last four commits return to the programme's
own mathematics.

**Sources read**: `SYNTHESIS_SESSION_517_536_20260825.md` @ `988838d` (in full)
and `notes/PRIZE_PROOF_ROUND537_20260825.md` @ `b697e03` (in full). The
remaining `refs/lit` commits in this range fill entries batch 43 banked at index
level and batch 44 banked at mechanism level.

**The one that mattered — a generalisation, caught by Gate 4 rather than
overwritten.** The synthesis states `δ* = 1 − ρ − a*/n` with `a* − 1 = n/log₂|F|`
and `a* = 4097` at `n = 2^20`. The corpus already held `M.answer_point` as
`δ* = (n − κ − 2)/n`, i.e. `a* = 2`. At `n = 2^20` those are different numbers —
`0.4999981` against `0.496093` — and the mint guard would have refused the id.
They are not competitors: `a* = 2` is the law at `n = log₂|F| = 256`, which is
the instance `K.coding.problem_collapses_to_one_point` says the problem collapses
to. Banked as `M.answer_point_general` with a `generalizes` edge onto the
incumbent, which keeps its standing and its provenance. **Two months ago this
would have been an overwrite.**

**Banked — 13 formulas.** The six results of the session:
`M.bridge_census_is_error` (R525 — the census *is* the error, an equality, two
lines of rank algebra, no smoothness; this is also the `M(S)` rank dichotomy that
batch 44's [YZ26] correspondence pointed at and could not find in the graph),
`M.dual_is_the_locator` (R526), `M.base_count_exact` (R532 — `3^{N/2}`, hence
`c = log₂3/2`), `M.fold_generating_identity` (R533 — the whole fold in
`∏(1−tz) = A(z)B(z²)`), `M.accident_is_divisibility` (R534, with a
`derives-from` edge onto `M.weight_floor`: the floor is now a consequence, not an
input), `M.list_pays_one_more_condition` (R536). Then R537's residue:
`M.accident_count_orthogonality`, `M.accident_refinement`,
`M.effective_weight_floor`, `M.subgroup_below_gauss_range`,
`M.cube_below_smoothing_scale`, `M.instance_density`.

**A cross-lane confirmation, and it is the first one this rebuild has produced.**
R537 computes the instance density as `0.79 < 0.9408` and calls it low-density
subset sum. `M.lit.low_density_threshold` — banked two batches ago from
`refs/lit/low_density_subset_sum.txt`, which records that *"both rounds compare
against this number and neither cites it"* — is that threshold. The edge is now
in the graph in both directions.

**A supersession, and it is a naming one.**
`K.coding.two_objects_are_called_the_weight_floor` is superseded by
`K.lattice.three_objects_are_called_the_weight_floor`. The third is R537's
**effective** floor `w ≈ 29` against the AM-GM floor of 16 — and it is dated
2026-08-25, two days *before* the note that established the first two. A forward
sweep would have banked the count of two and stopped looking.

**Banked — 11 claims**, including the retraction ledger
(`K.coding.four_claims_retracted_in_one_session` — three of the four were the
session's own), the calibration fence
(`K.lattice.poisson_calibration_fences_the_evidence` — every toy-scale
measurement of the dirty side sits in the failing regime), and
`K.coding.answer_point_has_a_third_named_triple`: "three independent
derivations" is now asserted in three documents under **nine different names**,
with no two matched to each other anywhere. `Q.answer_point_independence` is
correspondingly worse, not better, and now says so.

**Bound.** 0 problems with `--anchors`; isolated formulas at the 23-node
baseline; one node moved to closed (45).

---

## Batch 46 — rounds 522–534 at the mechanism, the Lean lane, one Gate-0 exhibit (gap backfill 26/29)

**Range** `9fc5b3c` … `2760b27`, 25 commits — the round notes underneath the
synthesis batch 45 banked, plus seven Lean commits.

**Sources read**: `notes/PRIZE_PROOF_ROUND{524,528,531}_20260825.md` @ `9fc5b3c`,
`notes/LEAN_THE_PROOF_20260825.md` @ `f69cea7`, and the diff of `78bbc0b`.

**The Gate-0 exhibit.** Two commits in this range are titled **"r524 retracted"**
and **"r254 retracted"**. Their diffs *append the R524 construction* and say
`Banked (R524, e1d21443) — the attack half is now two monomials`. The message and
the content say opposite things, and the content is the load-bearing half of the
two-sidedness argument. A corpus mined from commit messages would have filed the
attack as REFUTED. Banked as `K.method.a_commit_said_retracted_while_it_banked`
— the first exhibit in this corpus where Gate 0 is not an argument but a
receipt.

**Banked — 7 formulas.** `M.monomial_attack` (R524: `f₁ = x^k`, `f₀ = x^{k+m}`,
`m = a*−1`, the challenge *is* the numeral, agreement exactly `κ + (a*−1)`),
`M.ca_fails_by_degree_count` (one line, no arithmetic hypothesis),
`M.batching_is_a_gcd` (R531 — the bridge on a *curve*: `gcd(P₀…P_{a−1})` of degree
`d` ⟺ exactly `d` bad challenges, with the line case at `ℓ = 2`, so this
`generalizes` `M.bridge_census_is_error`), `M.powers_cost_log_l`,
`M.ternary_is_binary_through_the_involution` (R531 §0 — the alphabet is forced by
two facts and nothing else), `M.tiv_counting_crossing` (R528 — a cube against a
covolume; `L* = 161.5` and the instance sits at `L = 128`), `M.two_determinants`.

**The sharpest thing in the range** is R528 §3: the proof runs on the *transfer*
determinant, which is a unit mod the prime ideal **with or without a TIV**,
while the residue is governed by the *lattice* determinant. It certifies two-term
relations; a TIV is a long one. That mismatch **is** the residue — which says
why no amount of sharpening the transfer argument can ever reach it. Banked with
its factor-by-factor non-vanishing.

**Banked — 7 claims**, including two ledger corrections the programme made
against itself (`K.coding.independent_challenges_neither_help_nor_hurt` — a claim
reasoned with in discussion and never banked, and it was wrong; and
`K.coding.the_margin_at_delta_star_is_under_five_bits` — 14.6 becomes
`14.6 − log₂ℓ`), `K.lattice.the_sis_regime_is_inverted` (same ring as SWIFFT,
opposite side of the counting bound, so Ring-SIS *hardness* is the wrong tool),
`K.coding.the_chain_is_machine_checked_section_by_section` (16 sections, 3034
jobs, 0 sorries, print-axioms clean — and it machine-checks
`M.answer_point_general`, which batch 45 banked one batch earlier from a
different document), and `K.coding.p_as_marked_is_not_p_written`, which names the
stage at which this programme's errors occur: *"surely the assembly is routine"*.

**Bound.** 0 problems with `--anchors`. Isolated formulas fell to 23 with no
claims isolated — every node banked this batch is reachable.

---

## Batch 47 — rounds 470–521, the chain's architecture (gap backfill 27/29)

**Range** `c4b7136` … `ff08047`, 25 commits.
**Source read**: `SYNTHESIS_SESSION_470_516_20260825.md` @ `d4484d1`, in full.

**Gate 4 first, and it found a hole.** A grep of every formula shard for the
chain's own mechanisms — the slack law, the step theorem, the staircase, the
depth recursion, the third generator, the renormalization — returned **nothing**.
The corpus had 497 formulas of the arithmetic engine and **not one of the
architecture that assembles them**: `M.corner_law`, `M.fold_law`,
`M.rung_law_linear` and the rest are all engine-lane objects with different
content. So this batch is not depth on banked material; it is a missing floor.

**Banked — 8 formulas.** `M.slack_law` (`σ′ = σ/2 − u`, terminating within
`log₂σ₀` folds at a corner or in emptiness — and it *predicted* a measured
emptiness that had been treated as a possible small-size fluke),
`M.step_theorem` (`(a−1) + F` slots, `F = max(0,(u−a)/2)`, freedom paid by slack
at rate two), `M.staircase` (`β(a,n) = β_free(n/2^{⌈log₂a⌉}) + O(1)`, with an
`implies` edge onto `M.answer_point_general` — the staircase's bracket entry
point *is* `a*`), `M.depth_recursion`, `M.sign_linearization` (the digital
Littlewood–Offord), `M.third_generator`, `M.renormalization`, and one filed
**REFUTED**.

**The refuted one is the batch's real finding.** The synthesis brackets the base
constant as `c ∈ [0.82, H]`, floor **proved-modulo**. Batch 45 banked R532's
exact value `c = log₂3/2`. That is **0.79248 — below the floor.** So this is not
a supersession by sharpening: the exact answer *violates* a lower bound that was
claimed as proved-modulo, and no document says which assumption failed. Banked as
`M.base_constant_bracket` (REFUTED, `killed_by` `a64bf30`) with a `contradicts`
edge, the claim
`K.coding.the_base_constant_broke_its_own_floor`, and a new question
`Q.which_floor_assumption_failed` — because anything else resting on the same
undischarged hypothesis is currently unaudited and the corpus cannot tell what it
is.

This is the sharpest case yet for backwards traversal: the bracket and the exact
value are six rounds and two documents apart, and a forward sweep would have
banked the floor, then banked the exact value, and never put the two numbers next
to each other.

**Banked — 7 claims**, including `K.coding.the_chain_is_six_steps` (the index
under which the rest of this corpus files),
`K.coding.a_smooth_domain_can_only_collide_with_itself` (the programme's own
depth–weight law reaching, from the inside, the same conclusion [YZ26] reaches
from the outside about structured parity-check matrices),
`K.coding.the_witness_is_an_extension_after_all` (falsified symbolically at R508,
partially resurrected at R512 by `d`-parity — the falsified form and the live
form must never be cited as one another), and
`K.coding.the_capacity_equation_has_a_quantization_threshold` (false at rung 3 by
a measured ×2.8, exact from rung 4).

**Bound.** 0 problems with `--anchors`; isolated formulas at the 23-node
baseline; closed nodes 45 → 46.

---

## Batch 48 — rounds 485–502 at the mechanism (gap backfill 28/29)

**Range** `9642137` … `2b973f4`, 25 commits. Batch 47 banked the architecture
from the synthesis; this batch reads the rounds that built it.

**Sources read**: `notes/PRIZE_PROOF_ROUND{493,494,497,499,500,502}_20260825.md`
@ `9642137`.

**Banked — 8 formulas.** `M.separation_lemma` (the 2-adic replacement for "a
degree-`m` polynomial has at most `m` roots" — five lines, and the only new one
of the three layers under unique decodability), `M.depth_weight_law`
(`depth(S) ≤ h − h/2^{v₂(|S|)}` with the `+1` lemma: *cancellation buys exactly
one digit, never more* — and it `implies` the separation lemma's extremals),
`M.product_difference_telescope`, `M.transport_isometry`, `M.bellman_seam`,
`M.telescoping_unique_decoding`, `M.family_telescope`, and one **REFUTED**.

**The transport isometry is the one to remember.** The certificate map is an
isometry from the 2-adic transport metric on configurations to the `𝔮`-adic
metric on values, up to grain, strata and one `h`-shifted sign sheet. Both sides
are ultrametric, so covering numbers are *exact partitions* — which is why
two-sidedness collapses into one ball count and the staircase's two ends need no
separate argument. The corpus had `M.staircase`'s claim that two-sidedness is
automatic; it did not have the reason.

**`M.telescoping_unique_decoding` closes a naming gap.** The corpus held
`M.collision_law` — *"the fold-hash is collision-resistant modulo its own
symmetries"*, MEASURED. This theorem **names those symmetries**: grain (the
domain's rotations and the flip) and strata identifications, re-booking by
`(a,u) ↦ (a+u)/2^τ`. Banked with a `refines` edge rather than as a second law.

**The REFUTED one.** `M.bad_le_family` — R502's conditional answer theorem said
safety at rung `a` holds whenever the telescoped base family fits
`A − O(log²n)`. It is true, and **vacuous at deployed scale** (`n = 2^41`),
because the polylog slack swamps the budget there. Found one round later by
pushing "unconditional" at it, and owned. Banked as
`K.coding.a_true_bound_that_is_vacuous_where_it_is_needed`: the clearest case in
this corpus of a result that survives every check except the one that matters,
and the check that found it was a *demand*, not a computation.

**Bound.** 0 problems with `--anchors`; isolated formulas at the 23-node
baseline; closed nodes 46 → 47.

---

## Batch 49 — the protocol dictionary (gap backfill 29/29 by count; the range is not yet exhausted)

**Range** `d496af5` … `90e504c`, 30 commits (rounds 462–484 and the four lens
notes).
**Source read**: `notes/PROTOCOL_DICTIONARY_20260824.md` @ `d496af5`, in full.

**Why this note above the twenty-three rounds in the range.** The rounds are
summarised by the R470–516 synthesis banked in batch 47. The dictionary is not:
it is the artefact that translates the programme's private vocabulary into
`[ABF26]`'s, and the user's stated failure mode — *"many times we reinvent things
with the same or equivalent framing"* — is exactly what a missing dictionary
causes.

**Banked — 4 formulas.** `M.census_identity` (`|Bad| = |ℱ|/⟨fibre⟩`, **exactly**),
`M.rung_is_excess_constraints` (`s = κ + a`, so `a−1` excess constraints: `a = 1`
is exactly determined and always solvable — that *is* the attack; `a = 2` is
marginal and is where the prize sits), `M.carry_grading_is_layer_locality` (`t`
counts how much corruption is local to this FRI layer, and the certificate reads
the tower at a height set by it), `M.safety_is_no_mixture`.

**`M.census_identity` corrects the record on a refuted node.** Batch 48 banked
`M.bad_le_family` (REFUTED — true and vacuous at deployed scale). This identity
shows *why*: `Bad ≤ ℱ` is the identity **with the fibre dropped to 1**. The
fibre is not slack in a bound; it is the prover's wasted work, and discarding it
is the step that emptied the theorem. Recorded on the live node, with an `about`
edge rather than a support edge onto the refuted one.

**A cross-lane confirmation, the second this rebuild has produced.**
`K.coding.the_certificate_map_expands`: the certificate map sends ≈2^124
configurations into a field of 2^255, so nothing forces a single collision.
Batch 46 banked `K.lattice.the_sis_regime_is_inverted` from R528's SWIFFT
dictionary — *SIS is interesting because the map compresses; TIV-freeness asks
it to be injective.* Same observation, two lanes, four days and two documents
apart, neither citing the other. The edge is now in the graph.

**Banked — 6 claims**, including `K.coding.the_protocol_dictionary` (the
translation table itself), `K.coding.the_merkle_intuition_inverts` (the
difference is the *quantifier*: a Merkle adversary wants one root with two
openings, a proximity adversary must cover a `γ` drawn after they commit — so
collisions are wasted adversarial work), `K.coding.abundance_is_binding_one_layer_up`,
and `K.coding.the_best_plans_are_not_the_most_numerous` (measured exhaustively at
the answer point: strata `t ≥ 4` hold 8 % of the option set and buy 45 % of the
coverage — what stops the prover at that end is **scarcity, not concealment**).

**Bound.** 0 problems with `--anchors`. One support-edge violation was raised by
the linter and fixed correctly rather than around: a LIVE identity may not
`refine` a REFUTED inequality, and the relation is history, not support.

---

## Batch 50 — rounds 441–461, and the history-free spine (gap backfill, 26 remaining)

**Range** `e4fe7e9` … `f973093`, 30 commits.
**Sources read**: `notes/PRIZE_PROOF_ROUND{450,453,461}*.md` @ `e4fe7e9`, and
`CHAIN_PAPER.md` @ `3314cf8`.

**The finding that justifies this whole corpus, stated by the repository itself.**
`CHAIN_PAPER.md` — *"the spine the paper is written from"* — opens by saying it
**carries no history: no supersessions, no retractions, no dead ends, no revision
log**, and names two other files that do. So the artefact the paper is written
from is structurally incapable of telling its writer that a statement was
retracted, and the two that can are not the ones being written from. Banked as
`K.method.the_paper_spine_carries_no_history`, edged to
`K.coding.the_proof_md_is_deliberately_stale` — which is the same failure,
observed later, in a second document.

**The fifth vacuity theorem, and it is the sharpest.**
`M.certificate_is_a_unit`: `cert = ±e_{j+1}(T) ≡ C(m,j+1) mod 𝔮`, so
`v_𝔮(cert) = 0` whenever `C(m,j+1)` is odd — and at rate ½, rung 2 that is
*always* the case on the alive pencils, by Lucas. The certificate carries **zero
𝔮-depth**, so the product formula says nothing about it and the archimedean route
is vacuous for its own reason. It retires depth, norm, volume and theta arguments
in one line. Measured at depth 0 on every alive pencil tested — in a round whose
main inference had just been falsified (0/392), and which says so.

**A retraction pair, banked as a pair.** R453 corrected the direction — binding
is an *attack* statement, and an upper bound on the image is a *lower* bound on
the average fibre — and then concluded from it that safety needs collision
abundance. The correction was right; the conclusion was killed seventeen rounds
later by the stratified measurement banked in batch 49. Both are now in the
graph: `K.coding.binding_was_the_wrong_target` LIVE, and
`K.coding.safety_needs_collision_abundance` REFUTED with its `killed_by`.

**Also banked**: `M.difference_sum_form` (the condition sees the antipodal
differences, the certificate the antipodal sums — the half-adder at the level of
the weights), `K.coding.the_route_is_assumption_free_by_repeated_choice` (with
its own fence: assumption-free is not finished), and `K.method.two_places`
— *never sum where the metric is an antichain; never classify where the metric
cancels.*

**Bound.** 0 problems with `--anchors`; closed nodes 47 → 48.

---

## Batch 51 — the last 26 commits, and the precedent (gap backfill COMPLETE)

**Range** `6ee32b7` … `bdd0790`. **The gap is closed: 714 of 714.**
**Sources read**: `notes/SYSTEMATIZATION_410_430.md` @ `6ee32b7` and
`notes/PRIZE_PROOF_ROUND429_20260820.md` @ `5940b46d`.

**The precedent.** `SYSTEMATIZATION_410_430.md` is this corpus's method, run
once before, in this repository, on a 22-commit window: *"Method: backwards. The
window is walked newest-first, and a later statement always wins."* Survivors
restated in current form; the rest filed in a supersession ledger and never
quoted forward. Its stated rationale is the one this rebuild was given:
**supersession recorded only in prose does not propagate** — the audit that
prompted it had found a corrected constant still living in **six paper-facing
files**.

And its sharpest line, banked as `K.method.a_retraction_that_did_not_propagate`:
a census figure survived three rounds after its basis was retracted, because a
later round silently re-imported the retracted flip lemma through a numerical
identity. *A retraction is not finished when it is written, only when everything
resting on it has been re-checked.* That is the whole argument for this corpus,
and the repository made it in August.

**Also banked**: `M.theta_ratio` (the budget is a ratio, not a difference —
`X + log₂(1+Θ) ≤ A`), `M.theta_first_stratum`, `M.folded_times_squarefree`,
`K.coding.the_census_is_tight_not_a_bound` (the crystal is an exactly realised
count, so no argument can reduce it and every remaining bit of effort belongs on
the excess), and `K.coding.three_names_for_the_unpaired_part` — TIV, the carry
word and the attack theorem's ternary vector are **one object**, identified
inside the repository after three lanes had named the same support three times.

**Checked, not assumed**: `M.budget`'s `log₂(1+N_0)` term against the ledger's
"budget as a difference → budget as a ratio" supersession. They are the same
statement in two notations (`Θ = N_0`), so nothing was superseded — recorded
here so the next reader does not re-open it.

---

# GAP BACKFILL COMPLETE — 714/714, batches 20–51

`STATE.json` moves to `mode: incremental`, watermark `c426586`, phase
`3-gate-0-repair`. Formula budget raised 520 → 560, deliberately, for the chain
lane's architecture — which was entirely unbanked and cannot be consolidated into
the engine lane it assembles.

**Counts, start → end of the gap backfill:**
`{claims 174, formulas 449, objects 42, concepts 139, literature 14, closed 44}`
→ `{claims 260, formulas 522, objects 43, concepts 145, literature 68,
questions 20, closed 48}`.
0 problems with `--anchors` at every one of the 32 batch bounds.

**What the backwards order bought**, with the node that records each:

1. `M.answer_point_general` — the general law arrived already knowing the banked
   instance, so `a* = 4097` at `n = 2^20` became a `generalizes` edge onto
   `a* = 2`, not a collision.
2. `K.lattice.three_objects_are_called_the_weight_floor` — the third object is
   dated **two days before** the note that established the first two.
3. `M.base_constant_bracket` (REFUTED) — a "proved-modulo" floor of `0.82` that
   the exact `log₂3/2 = 0.79248` violates, six rounds and two documents apart.
4. `K.coding.gaps_are_not_local_properties` — [GG25] §5's obstruction, retracted
   by its own §6.
5. `K.method.a_commit_said_retracted_while_it_banked` — Gate 0 as a receipt.

**Two cross-lane confirmations**, between nodes that do not cite each other:
`M.instance_density` (`0.79 < 0.9408`) against `M.lit.low_density_threshold`;
and `K.coding.the_certificate_map_expands` against
`K.lattice.the_sis_regime_is_inverted`.

**Next: P3, the Gate-0 repair sweep** — 148 nodes still carry
`read_depth: COMMIT`, and `M.budget` was one of them.

## Batch 52 — gap backfill 3 opens at HEAD: NS1003 §§119–125

**Span** `ba0f6f0` → `8e8876e` (13 commits, 8 substantive notes — the ceiling).
Cursor `6437fbe5` → `8e8876e`; 18/258 processed, 240 remaining.

The previous backfill's watermark was `c426586` (2026-09-05) and HEAD is now 258
commits above it — over the 50-commit threshold, so this is a **backfill and is
walked backwards**, not an increment. `STATE.json`'s `backfill` block is
re-opened as *gap backfill 3* with the old one demoted to `prior_backfill`.

**What the span contains.** Five lanes ran in parallel over these four days —
O026 §§122–171, NS1001 §§1–20, NS1002 §§21–28, NS1004 §§1–12 and NS1003
§§29–125 — and they merge into each other repeatedly. The backwards order matters
more here than usual because the later lanes retract each other *in place*.

**New object.** `O.wall_pair` — the wall pair `V_d` and its sections. Registered
with an explicit `NOT:` because the natural misreading is fatal: a section is a
set-theoretic section of `mu_{2h} → mu_h`, so **2^{h−2} distinct sections share one
class set** and the ground is only one of them. Several banked laws (§67's
ground-state law, §115's half circle, §121's corner decomposition) are about the
GROUND; the corresponding all-sections statements are separate results and are
filed separately.

**Nine claims, six formulas.** The load-bearing ones:

1. `K.coding.safety_off_the_corner_by_domination` — §120. The fold is the norm of
   `X ↦ −X` and forgets the section, so `e_j(T)² = (−1)^j([j+1] − 2Q_j)` and one
   line of domination gives `(K1)` for **every section** whenever `h ∤ d(j+1)`.
   This is the whole off-corner half of safety and it was **not** in the corpus.
2. `K.cyclotomic.wall_record_factors_along_the_tower` — §125. `P_T = ∏_i G_i(ζ^{2^i}X)`,
   exactly one deficient level `i = v₂d`, the removed class `0` being the bottom
   of the tower.
3. `K.cyclotomic.rigidity_is_flip_independent` — §125. Extends §115's half-circle
   law off the ground: **all `2^M` lift patterns share one profile.**
4. `K.cyclotomic.the_corner_is_a_containment_and_self_similar` — §125. `h | d(j+1)`
   is `{0,d} ⊆ Λ_{v₂(j+1)}`, and inside it the record factors as the same problem
   on the subgroup. The middle layer is the extreme case `b = k−1`, not a case.
5. `K.combinatorics.safety_is_a_balance_condition` — §124. Ring, valuation and
   rungs drop out of the statement of `(K1)`.

**Two fences, both recorded rather than re-derived later.**
`K.cyclotomic.the_galois_tree_is_a_merkle_tree` carries §120(e)'s genuine vanishing
record over `𝔽_257` — so a proof over `ℚ̄` cannot descend to a prime field by
valuation alone, and any unramified certificate is one-directional. And
`K.method.f2_turns_every_tie_into_a_census` names why the corner keeps producing
censuses: inside the ball the valuations tie, and over `𝔽_2` a tie can only be
broken by a parity.

**One closure.** `M.corner_depth_recursion_refuted` / `K.cyclotomic.four_corner_depth_models_are_dead`
— four models of the corner depth killed with reproducible witnesses (tree-distance
sums; ball-lifts-only; ball lifts plus shell parities; and the self-similar
recursion `V = (a+b−k+2)2^{k−1} − 2^a`, which fails at `h = 32, d = 16, j = 7` where
a section has depth `49 > V = 48`, and `49` is **odd**, which the recursion cannot
produce at all). Recorded because the failure's shape — the units decide, not the
metric — is what the next model has to respect.

Five anchors pinned and verified verbatim at their commits. `--lint`: 0 problems.

## Batch 53 — NS1003 §§112–118: where the ultrametric closes, and where it stops

**Span** `20d5507` → `1d5ab5c` (8 commits, 8 substantive notes).
Cursor `8e8876e` → `1d5ab5c`; 26/258 processed, 232 remaining.

**The load-bearing find is §113's depth theorem.** Every term of the wall-pair
ground has an explicit valuation `val(r) = [r>0](h − 2^{v₂r}) + 2^{v₂d}(2^{v₂(j+1−r)} − 1)`,
and the crystal is the **unique** minimal term as soon as `v₂d + v₂(j+1) < k`. A unique
minimum cannot cancel, so this closes the safety condition, for all `h` and **all
sections**, on the three quarters of wall pairs with `4 ∤ d`. Parametric, not a census.

**An independence, recorded as an edge rather than a duplicate.** §113 and §120 reach
the same off-corner conclusion by genuinely different routes seven sections apart —
§113 from the displacement expansion (crystal is the unique minimal term), §120 from
the fold identity (folded ground dominates twice the quadratic form). Filed as
`equivalent-to` with the two derivations named in `verified_how`, so `independence`
will report two costumes and not one.

**§112 closes the middle layer for `4 ∤ d`** — the hardest layer, three quarters of the
walls, proved parametrically and checked to `h = 512`. It also retracts §111(c)'s naive
K-filtration conjecture in place: the second rung at the antipodal wall is a full
correlation system with no orbit move inside.

**§114** folds a depth-`a` wall down to the odd wall `d/2^a` plus spectator half-circles,
which is where the corner law's dependence on `v₂d` alone comes from; it closes
`v₂d = 2` for every section and localises the middle-layer problem to `16 | d`.

**§115's atom is the generator of the whole ledger.** `q_m = 2/(1 − ζ^m)` is an
*integer* and the Cayley transform of the root, and its ruler `v(q_m) = h − 2^{v₂m}` is
the *same* exponent as §115's half-circle law and §125's flip-independent rigidity —
three appearances of one fact, now filed as one formula.

**Two method notes.** §118: every closed case closes by a unique minimum, and the
rung-2 systems are far too underdetermined for Chevalley–Warning or Ax–Katz to say
anything — fenced so they are not tried again. §117: transversality is an *absence*,
not a symmetry; the one thing symmetry does force is a parity — all `2^{k−1}`
Galois-fixed sections of the antipodal wall sit at exactly the ground's `5h/2 − 6`, so
the survivor count at rung 2 is even.

**Not banked**: §116's Hopf reading (three Hopf algebras, the uniserial first rung,
the wild second rung). Real, but the one lead it offers — quantum groups at a root of
unity for the `−6` — is superseded by §121/§122, which derive the `−6` outright.

`--lint`: 0 problems.

## Batch 54 — NS1003 §§106–111: the language the later sections speak

**Span** `f1015a8` → `62e39c9` (9 commits, 8 substantive notes).
Cursor `1d5ab5c` → `62e39c9`; 35/258 processed, 223 remaining.

This is where the vocabulary of §§112–125 is built, so it had to be read *after* them
and was: the backwards order meant every term was already familiar from its use.

**§109 is the identity everything else is written in.** `∏_{s<2h}(1+ζ^sX) = 1 − X^{2h}`,
so `e_j(T) = (−1)^j h_j(ζ^{T^c})` — a record is the complete homogeneous polynomial of
its **complement**. For a section the complement splits as defect plus crystal, which
is the split every later rung argument uses without re-deriving.

**§110 turns that into a calculus.** `h_m(ζ^S) = Σ_l C(m+n−1,l+n−1)h_l(w_S)` with
`w_s = ζ^s−1`: the digit ladder is the 2-adic Taylor expansion in the displacements, a
flip is the substitution `w_v ↦ w_v − 2ζ^v`, and by Kummer the `t`-th digit reads the
layers at the `t`-th dyadic refinement — **the fold in the layer index**, dual to the
fold in the position index. It also upgrades §107's `k = 1` rank to a theorem for all
`h` via `F_2[G] = F_2[a,b]/(a², b^{h/4})`.

**§108 is why the crystal picture works at all**: every non-constant coefficient of the
domain's generating function sits at `h − 2^{v₂t} ≥ 3h/4`, so for three quarters of an
octave *the domain is invisible* and a wall set's record is its negative's.

**§107** measures the rank law and states the two structural conditions the campaign
has been chasing ever since — **(R)** the rank law, mod 2 and provable, and **(T)**
transversality at the exhausting rung, generic but not structural. (T) is still what
is open at §125, five days and eighteen sections later; filing it here makes that
visible.

**§111** gives the antipodal wall's first rung in closed form — every Klein quadruple
of odd positions carries an even number of flips, plus two global parities — and the
reading that matters for the literature: pair records are Galois translates, so every
rung is an autocorrelation and **safety at the antipodal wall is a perfect-sequence
statement**. That names a shelf (difference sets, perfect sequences) the campaign has
not searched.

**§106** is the census those mechanisms are meant to replace: all wall pairs and
three-wall sets, all interior layers, all sections, closed at conductors 64 and 128.

**Not banked**: `THE_STORY_FOR_A_NEWCOMER.md` (both commits). Exposition, no new
result — but note its stated mechanism, *total ramification: one chain, residue field
`𝔽_2`, a 2-group Galois group*, is the same observation that §125 turns into
`K.method.f2_turns_every_tie_into_a_census`. Written down for a newcomer four days
before it was used.

`--lint`: 0 problems.

## Batch 55 — NS1003 §§98–105: the band certificate, and what it cannot see

**Span** `5c2681e` → `44bf8d9` (8 commits, 8 substantive notes).
Cursor `62e39c9` → `44bf8d9`; 43/258 processed, 215 remaining.

**§100's master equation is the biggest single result in this stretch.** *One*
polynomial generates every record of every section at every layer, as a weighted sum
of Newton divided differences at the wall nodes with the flipped points entering as
further nodes at successive octaves — proved in three steps. Mod 8 the Newton series
stops at third order, so the safety condition for a family becomes a single trace
test to `ℚ(ζ_8)`. The `2^{h−2}` sections are a divided-difference table.

**§104 explains the fifth fold.** `band = 1 + 2v₂(d)` to depth 4; inside it two speeds
run — the trunk two digits per fold, the residual one from the different floor — and
they **cross** at depth 5. So the certificate's stopping point is a crossing, not a
period, and the prize family sits four folds above an odd horizon: the deepest safe
tree. Design rules for a safe crystalline Merkle tree over a smooth domain fall out.

**§105 corrects a reading the campaign could easily have carried.** The fold of the
tree *is* FRI's fold. Past depth 4 what fails is the three-digit band test, not
safety: every record still has finite valuation in the same range as the certified
family's. §86's no-list is a no-list of **certificates**, not of safety.

**§103 + §99 locate `(E4)` exactly.** The product formula makes 2-adic content the
total archimedean size over the Galois orbit minus an odd part `m`; `m = 1` for
`d ≤ 4` and `m > 1` for the prize family, supported on primes `≡ ±1 mod 2h`. The band
certificate is prime-blind, and the only structural exclusion is size — which already
fails from conductor 64. Also fenced: the residual's branches cancel **collectively,
not pairwise** — the natural first guess `(m, m+h/2)` fails at leading order.

**§101's honest negative, kept**: the singles are spread over shells with cancellations
among them, so the residual is real and safety for all `h` is *not* proved by the
tower form. Recorded rather than smoothed over.

`--lint`: 0 problems.

## Batch 56 — NS1003 §§90–97: one identity under both ladders

**Span** `3f71c23` → `4c35ff3` (8 commits, 8 substantive notes).
Cursor `44bf8d9` → `4c35ff3`; 51/258 processed, 207 remaining.

**§94 is the unification.** `∏(A_s + cB_s) = Σ_S c^{|S|}∏B∏A`, read with three costs:
`c = 2` on the signs is a **flip** (one octave), `c = 1+i` on the antipodal pairs is a
**tower step** (half an octave), and dividing by the wall factors gives the bounces.
The campaign's two ladders are one identity at two costs — which is why a flip and a
fold are commensurable at all, and where the recurring half-octave comes from.
Recorded negative: the naive finite state on residues of the deleted point *fails*.

**§93 replaces a census with a test.** Mod 8 the band record is a quadratic Walsh
polynomial in the flips; pairs and triples are invisible in tie-free coordinates and
singles enter only through half-bits, so **depth ≤ 2 for every section is one affine
condition** `γ ∉ span{β_v}` — verified at conductor 1024 for all `2^510` sections.

**§96 arrives at the divided-difference reading from the other side.** One polynomial
in the *wall position* with Gaussian-binomial coefficients, every record its Newton
divided difference at the wall positions. §100 does the same four sections later in
the *layer* variable. Two directions, one structure — filed so `independence` sees it.

**§97 is the third independent statement of one diagnosis.** It says the uncertainty
principle is open for smooth domains *because the residue field is `𝔽_2`*.
`THE_STORY_FOR_A_NEWCOMER` said it a day earlier as total ramification; §125 says it
twenty-eight sections later as *a tie can only be broken by a parity*. None cites
another. Linked as `kin` (not support — neither is derived from the other), so the
corpus reports one diagnosis found three times rather than three findings.

`--lint`: 0 problems.

## Batch 57 — NS1003 §§87–92: a law that broke where its own rule said it would

**Span** `a3de455` → `3e22ac0` (13 commits, 8 substantive notes).
Cursor `4c35ff3` → `3e22ac0`; 64/258 processed, 194 remaining.

**The closure of this stretch is `G = 9h/4`.** §85 banked it as an identity; it holds
as a digit count at 128, 256, 512, 1024 and **fails at 2048**, where it is `2h`.
Retracted in place in §§85(f), 87(b). What makes it worth a node rather than a
footnote: **§89's cancellation rule, banked one section earlier, reproduces the run
and predicts the break** — and predicts `≥ 8` at 4096 by a second-order cancellation.
The mechanism outlived the identity it produced, which is the programme's own meta-law
running backwards.

**§89 fences the natural reading of domination.** It is *not* termwise — weight-2
configurations at valuation 8 cancel to 10 — but a global cancellation over the even
classes, whose first digit is the collapse identity and whose second is open. Its
(g5) is a genuine theorem at the prize conductor: the tail is multilinear in the 126
signs and its perturbative certificate closes for all `2^126` sections.

**§88 kills a bounded-memory reading before it could be built on.** The fine
transducer state **quadruples** per level (16, 64, ≥172) — not bounded. Only the coarse
state is stable at 10–12, and a section's fine part moves the phase and never the
valuation. The coarse automaton stays alive as the thing worth pursuing.

**A dating correction.** §91 proves `E_T(X)E_T(−X) = (1−X^{2h})/((1−X²)(1−ζ^{2d}X²))`
in the wave picture on 2026-09-09; §120 presents the same identity a day later as the
fold being the norm of the Kummer step. One result found twice from two pictures, not
a result and its corollary — recorded on the earlier node so the priority is right.

**Not banked**: §87's `G(h) = 4G(h/4)` tiling recursion, since §90 retracts the
invariant it rests on; §92's analytic reduction, whose residual (`N_c mod 4`) is
superseded by the later ladder work.

`--lint`: 0 problems; closed count 51 → 53.

## Batch 58 — NS1003 §§82–86, and the prize's lower half landing

**Span** `c122bb8` → `40b8709` (9 commits, 8 substantive notes).
Cursor `3e22ac0` → `40b8709`; 73/258 processed, 185 remaining.

**§82 is the foundation every later valuation stands on and almost never cites.** In
the Hasse-derivative coordinates `e_j(T) = Σ r_i(ζ−1)^i` and
`v(e_j(T)) = min_i(i + h·v₂(r_i))` **exactly, with no ties** — because the terms are
pairwise distinct mod `h`. That tie-freeness is *why* an exact valuation exists at all,
and therefore why the unique-minimum argument of §§113, 118, 120, 125 ever decides.
Banked as a formula so the later nodes have something to rest on.

**§85 retracts §84(b) one section after it was banked**, and the shape of the failure
is worth keeping: the section was claimed to drop out of the `ℚ(i)`-trace on the
evidence of conductors 32 and 64; at 128 there are **192 single-flip violations**. The
surviving invariant is the `ℤ[ζ_8]`-component, whose mod-2 half *is* a theorem at every
conductor. Filed with the moral attached — test a drop-out claim one conductor past
where it looks safe.

**§86's self-similarity is the same shape §125 finds later by a different route.** The
lowest-weight layer of the component is an exact unit-combination of four slices of the
same family one conductor-step down, so `(C0)`/`(C1)` are self-similar across
conductors. §125 reaches "the same problem one level down" through subgroup
containment; §86 reaches it through decimation. Two routes to one structure.

**The prize's lower half landed in this span** (`2d0bc31`): exact enumeration at radius
14 on `[0,83)` returns NONE after 18 899 s, giving `≥ 2^126.967 > 2^126.857` distinct
certificates — proved at the named prime with 0.11 bits to spare, later widened to
`2^127.55`. Banked, because it is the reason the whole remaining problem is the
**safety** half.

`--lint`: 0 problems; closed 53 → 54.

## Batch 59 — NS1003 §§78–81 and NS1004 §§6–12: the wall is one wall, and the corpus's own reason to exist

**Span** `dcb5480` → `dba4279` (13 commits, 10 notes — two are sweeps, one a synthesis
rewrite).  Cursor `40b8709` → `dba4279`; 94/258 processed, 164 remaining.

**NS1004 §§7–9 separates what is about the prime 2 from what is not.** The ground-state
law and the Frobenius tower hold at **every** prime — two lines from the q-binomial
theorem — and at `p = 2` the general law *is* §57's `h − 2^{v₂l}`, which the campaign
had stated only at 2. Exact at 11 conductors over `p = 2,3,5,7,11,13`. So the
difficulty is **not** that these laws are 2-adic accidents; by elimination it is the
residue field, which is where §97 and §125 independently arrive.

**§80 records the third sighting of one wall.** The decimation merge never disagrees
where it decides (1358 windows, no mismatch) but its coverage falls 62.5 → 33.6 percent
as `h` grows, and the undecided cases are *structural ties*. Filed as one wall seen in
a third coordinate system, not a third obstruction — which is why what is needed is a
tie-breaking mechanism, not a better coordinate system.

**§78–79 close a family outright.** A set with the 2-adic difference profile of an
interval is full-spark with exact valuations; every full section and every odd-step AP
fold has that profile, so safety closes on that family at *every* 2-power conductor.
Three names — interval profile, 2-adically balanced fold, complement-balanced — turn
out to be one condition.

**And the batch documents the corpus's own justification, from inside the campaign.**
NS1004 §§11–12's repo sweeps found that `fold-injective`, coined 2026-09-02, returns no
earlier hits *by construction*, while the object has a dense August history under
`pair-free`, `the Keystone` and `safety` — cited by none of the four then-current lanes.
And a literature brief written on 2026-09-08 *for this exact problem* had **zero**
occurrences in the lanes that needed it; one lane's wall was another lane's wall in a
third coordinate system. Banked as `K.method.a_new_name_hides_a_dense_prior_history`:
absence under a name is not absence of the object, which is why a dossier's unread
count matters more than its hit list.

`--lint`: 0 problems.

## Batch 60 — NS1003 §§72–77 and the audit: the tie, a fourth time, and two scope corrections

**Span** `93ca985` → `e73f926` (8 commits, 8 substantive notes).
Cursor `dba4279` → `e73f926`; 102/258 processed, 156 remaining.

**§74 is the fourth independent sighting of the tie**, and the sharpest: in the
Frobenius identity the convolution's minimal-valuation terms **always** tie — checked
on every divisible layer of 260 random fold-injective sets, no exception — so the
second layer is cancellation, never a readable leading term. The two-lemma proof shape
has no instance, and the chain proposal's route resting on it was withdrawn the same
day. With §80 (decimation coverage collapsing on structural ties), §97 (`𝔽_2` and the
uncertainty principle) and §125 (a tie broken only by parity), the corpus now records
one obstruction seen four ways rather than four obstructions.

**§§75–76 correct the scope of §§72–73 in place, one and two days after banking them.**
The descent covers only the **coordinate-section lines**; for a general line the base
residue is a rung-`j` silence against that line's own data, which no chain reduces to a
count. The `2^75.2` sub-box bound stands on the structured family — every line the
attack actually uses — and the characteristic-zero terminal is the safety condition at
conductor ≤ 256 for every interior layer, which is finite and therefore checkable.

**§77 names the object in symmetric-function language.** The minors are rectangular
Schur functions at roots of unity; **Lascoux's expansion *is* the 2-adic ladder**. The
exhaustive census at `n = 16` — 113 280 rectangular minors, all pair-free sets — finds
**no zero**, with the ladder deciding 98.9%.

**The recovery pass (`7f75598`) is banked as method**, because it found the same
failure mode twice more: a dictionary conflating two different named-prime objects, and
a "first effective statement at the named prime" that had been proved on the same ideal
three days earlier. Results retire under a vocabulary the next arc stops citing, and
then get conflated or re-proved — which is precisely what a provenance-carrying ledger
is for.

`--lint`: 0 problems; closed 54 → 55.

## Batch 61 — NS1003 §§66–71 and the chain proposal: the general theorem, and two conjectures dying in sequence

**Span** `aecb517` → `99014d6` (16 commits, 8 substantive notes).
Cursor `e73f926` → `99014d6`; 118/258 processed, 140 remaining.

**§65 is the general theorem the campaign had been using in special cases.** For any
rational `f` on a cyclic 2-group, the transform's zero set is a union of **2-adic
shells** (`σ_b(f̂(i)) = f̂(bi)`), and a gap of `a` consecutive frequencies forces period
`n/2^{⌊log₂a⌋}`. Five lines. The campaign's earlier gap theorem is the indicator-function
case in the top window. Checked on all 65 536 zero-one functions at `n = 16`.

**§66 turns that into a statement about deployed systems.** Over `𝔽_{p^f}` a gap closes
every shell with `2^{s+e(p)} ≤ a`, sharply, and `e(p)` is maximal — *no shell closes at
any rung* — exactly for `p ≡ 1, −1, n/2−1 (mod n)`: **the NTT- and circle-friendly
primes lose the entire fold tower.** That is a fact about the primes STARK systems
actually pick, not only about this proof.

**§68 explains the antipodal wall instead of observing it.** Depth ≥ 1 is a fold
property, the two-point complement expansion has every term's order known, and the
antipodal coset is the **unique** pair with threshold `v₂(j+1) ≥ 2`. That is why the
rigid family is the worst case everywhere in the campaign.

**§§69–70 are two conjectures dying one section apart, both the campaign's own.**
`(DR′)` falls to two-point folds with `16 | (a−b)` at the middle layer (valuations 138,
266, 282 verified exactly); its corrected successor `(DR_2)` falls to four-point folds
`{0,c,2c,c+h/2}` on layer `h/2−2`. Same pattern as the drop-out claim two batches
later in reading order and two days earlier in time: a locus conjecture read off the
smallest cases. Depth-at-most-2 itself is untouched, every value lying in `[2h, 5h/2−6]`.

`--lint`: 0 problems; closed 55 → 56.

## Batch 62 — NS1003 §§58–65: bounded depth, and the named prime as an ideal

**Span** `d0417d2` → `e9dc2aa` (12 commits, 8 substantive notes).
Cursor `99014d6` → `e9dc2aa`; **130/258 processed — halfway** — 128 remaining.

**§58 is the result that changed the safety half's shape.** `M(h) = min(h/2 + 2M(h/2),
5h/2 − 6)` with `M(4) = 2`, so from `h = 64` on it is `5h/2 − 6` — divisible by 4 and
not by 8. **The depth saturates at 2**, and §57's reading of unbounded depth is refuted
by it. `M = 2, 8, 24, 64, 154, 314, 634, 1274` at `h = 4…512`. From here the target
stops being "search for a vanishing record" and becomes "prove this recurrence": a
uniform valuation bound proves safety outright.

**§59 identifies the named-prime object.** The count is not a generic covolume-`p`
sublattice — the determinant forces a half-system of roots of unity, so the lattice is
**exactly the prime ideal `(p, ζ−g)`** of `ℤ[ζ_{2h}]`. The deployed prime has 2-adicity
32, so the conductor divides `p−1`, `p` splits completely, and the Galois group permutes
the primes simply transitively. That identification is what makes the certified-radius
route possible at all.

**§63–64 replace a census with linear algebra, for the first time in the campaign.**
Mod 4 the flip ladder is linear, so the depth-2 sections are the *kernel* of an
`𝔽_2`-linear map — codimension `h/8 + 2` for the rigid family — and §64 shows the
**shallow term alone** carries every kernel law, proving two of them by parity of
periods in `𝔽_2[ℤ/h]`.

**Boundary note.** This batch reaches `1239913`/`c4df75b`, the 2026-09-08 literature
review and its nine corpus entries — the newest commits the corpus had *already*
cited. From here down, the backfill runs into territory the previous sweep sampled
rather than swept, so absence below this point means unsearched, not absent.

`--lint`: 0 problems.

## Batch 63 — NS1003 §§46–57: the diagnosis, dated to its earliest statement

**Span** `c01ad9c` → `fcba35d` (13 commits, 8 substantive notes).
Cursor `e9dc2aa` → `fcba35d`; 143/258 processed, 115 remaining.

**§50 is the earliest statement of the campaign's central diagnosis, and the most
precise.** The safety condition *is* Chebotarev at prime-power order; Chebotarev is
Tao's additive uncertainty principle, false for combs at 2-power order and restored on
the fold-injective locus; and **Frenkel's p-adic proof is this campaign's own ladder
verbatim, failing at 2-power order because the residue field is `𝔽_2`.** Dated
2026-09-07 — three days before §125 says the same thing about a tie. Linked `kin` to the
other three statements, so the corpus now dates the diagnosis to its origin rather than
to its most recent restatement.

**§47 identifies two of the campaign's instruments as one.** For any element of the
ring, `mean_c|σ_c(x)|² = x (mod 𝔭)` — the Galois energy is odd exactly when the element
is a unit at the ramified prime. The archimedean energy and the 2-adic residue are one
quantity read two ways, which is why the two instruments keep returning the same
information and why neither alone will break a tie.

**§46 fences a whole class of routes before any effort went into them.** The prize's
quantity is an *equality* — a maximum of a probability over affine spaces,
information-theoretic, against an unbounded prover — so it cannot rest on hash-style
hardness, and the lattice regime is inverted relative to that literature.

**§54 trades depth for conductor**: the `r`-th 2-adic layer at conductor `n` is the
wrapping data of the same integer set at conductor `2^{r−1}n`. A layer becomes a
conductor. That is the self-similarity every later section uses.

**§57 sets the ceiling.** Exhaustive search at `n = 64` refutes the strengthened
condition: the rigid fold's middle-layer record is nonzero with every coefficient
divisible by 4. So the target is a depth bound of exactly 2, not 1 — which §58 then
supplies. (§57's own further reading, that the depth is unbounded, dies one section
later.)

`--lint`: 0 problems; closed 56 → 57.

## Batch 64 — NS1003 §§34–45: the recursion the domain actually provides

**Span** `b77d25c` → `d118bed` (15 commits, 8 substantive notes).
Cursor `fcba35d` → `d118bed`; 158/258 processed, 100 remaining.

**§37 is the structural find, and it dates §125's tower.** Splitting by **parity**
rather than by folding gives `E_T(X) = E_S(X)·E_U(ζX)` — Cooley–Tukey on record
polynomials — and fold-injectivity is preserved *exactly*: `T` is fold-injective at `n`
iff both halves are at `n/2`. The section also diagnoses the failure it replaces: the
campaign's earlier descent `T ↦ 2T` does **not** preserve fold-injectivity, which is
why an induction built on it never closed.

**Linked `generalizes`:** §125's tower factorisation *is* this butterfly iterated to
the bottom. §125 does not cite §37. The new content in §125 is the bookkeeping — the
levels of `[0,h)∖{0}` are exactly full, one transversal per level, so removing `d`
shortens exactly level `v₂(d)` and the removed `0` is the tower's bottom — but the
single step was banked eighteen sections earlier. Recorded so the corpus reports one
mechanism with a later refinement, not two independent discoveries.

**§§34–35 close the gap question as count-free.** A gap has four equivalent forms —
Wronskian critical point closing Riemann–Hurwitz on the nose, Prony sparsity, Hankel
rank drop, rank-`g` recurrence — and **none of them counts anything**; no gap can occur
at index 1 or 2. That is why the campaign's counting instruments were the wrong ones
here, and why the keystone was restated as block rigidity.

**§40 makes the residue finite.** The fourth moment of the first power sum *is* the
antipodally signed additive energy, so an exact zero of `e_4` has mass ≤ 57. A vanishing
record becomes a bound on the set's **mass** — the archimedean half of the pair §47
later shows is one quantity.

**§45 fences field descent with a reason.** Schmidt's theorem needs `α·ᾱ ∈ ℤ`,
equivalently `|σ_c(α)|` constant over embeddings — an archimedean flatness the record
system does not supply. Stated intrinsically, so it is clear what would have to be
proved for the technique to apply.

`--lint`: 0 problems.

## Batch 65 — NS1003 §§29–33 and NS1002 §§26–28: the safety condition as a pair count

**Span** `d762f1e` → `4b757ee` (11 commits, 10 notes — two are ledger/handoff).
Cursor `d118bed` → `4b757ee`; 169/258 processed, 89 remaining.

**§32 is the cleanest reformulation in the whole campaign.** From Ramanujan sums at a
2-power conductor, the Galois mean of the squared record is the **non-negative integer**
`R_j − R'_j` — ordered pairs of `j`-subsets with equal sums, minus those with antipodal
sums. So the safety condition is exactly `R_j > R'_j`: *equal-sum pairs strictly
outnumber antipodal-sum pairs*. No analysis in it at all. Safety at the second layer
follows in five lines, and vanishing is dilation-stable, so any counterexample is a
whole orbit.

**§§29–30 is the root of the valuation machinery, and the earliest `𝔽_2` statement yet.**
`v(ζ^s − ζ^t) = 2^{v₂(s−t)}`, so the p-adic Newton polygon of a record **is** the 2-adic
distance profile of the set from that point — and *because the residue field is `𝔽_2`,
every leading coefficient is a parity count*. Dated 2026-09-07, at the very start of the
NS1003 arc. The diagnosis §125 states was written down in the arc's opening section.

**NS1002 §28 is the campaign's only hypothesis-free safety statement.** A vanishing
record forces antipodal balance of the subset-sum counts, so the record is nonzero
whenever `C(k,j)` is odd — **every** multiset on a 2-power polygon, no fold-injectivity,
sharp. Verified on all 4741 vanishing records over all subsets at the tested conductors.
Later sections keep recovering it as a corollary (balance criterion, mod-`𝔭` shadow of
the tower, Walsh expansion); this is where it is actually proved.

**§31 unifies the prize's two halves as one count**: for a coset union the record
polynomial is a polynomial in `X^M`, so the certificate is a subset sum of roots of
unity and every census is a distinct-subset-sums count, evaluated exactly.

**§33** gives block rigidity a p-adic form with no tiling hypothesis: collinear locators
make the blocks **equipotential** sets for the ultrametric potential.

`--lint`: 0 problems.

## Batch 66 — NS1002 §§21–26 and NS1001 §20: one branch discharged, and why the other resists

**Span** `5a5a534` → `74ed9eb` (13 commits, 9 notes).
Cursor `4b757ee` → `74ed9eb`; 182/258 processed, 76 remaining.

**§24 discharges block rigidity in the affine branch outright, at the prize's own
parameters.** The fibre values there are *roots of unity*, so the Galois dilation
intertwines with the `a`-th power map; clearing denominators gives a polynomial of degree
`≤ 2ad` vanishing at `rM` points, hence identically, forcing `a | deg G` for every odd
`a ≤ r/2` and so `deg G = 0` — every block is a coset. Explicit sufficient bounds
(`r ≥ 26`, `M ≤ 15015`) that the deployed parameters meet.

**And §25 says why the other branch resists, in the same breath**: there the fibre
values are *not* roots of unity, so the Galois argument degenerates; the replacement is
that the parameters lie in the maximal totally real subfield — a strong-antichain
condition. That pairing is worth more than either half alone, so both are filed against
the same formula.

**§21 removes a literature dependency by proving the case.** The master congruence's
`X`-adic part forces the low power sums to vanish (closing the upper support range
unconditionally); its root-wise part gives the star identity, a resultant product and
the Szegő formula, which kill degree one in four lines.

**§23 closes the affine branch by squeezing, and records the margin.** The energy and
harmonic identities push the pencil's roots away from the origin; the star identity at
the extremal root pushes them away from the circle; the two are incompatible in an
explicit finite range. At the prize some root sits within `3e−5` of the circle — the
argument's actual room, written down rather than left implicit.

**§22 + §25** reduce the first branch to one residual degree being zero, equivalently the
dihedral tilings, with exhaustive evidence that a positive degree admits at most two
blocks.

`--lint`: 0 problems.

## Batch 67 — NS1001 §§14–20 and O026 §§166–170: what each instrument cannot do

**Span** `f22935d` → `68ccfc8` (22 commits, 9 notes — several merges).
Cursor `74ed9eb` → `68ccfc8`; 204/258 processed, 54 remaining.

This stretch is unusually rich in **fences with reasons**, which is the most valuable
kind of node the corpus can carry, and three of them are about the campaign's own
principal tools.

**NS1001 §19: the 2-adic place alone cannot finish.** Tree-uniformity is satisfied by
*every* orbit partition of the binary tree, so no condition read off the tree
distinguishes the intended partitions. That is why the affine branch had to be closed by
a Galois argument (§24) and an archimedean squeeze (§23) rather than p-adically.

**NS1001 §14: propagation must be characteristic-zero.** Null sets are abundant over the
prime field — about `2^60545` accidental ones per clique — and structured only over the
algebraic closure. So that link cannot be argued modulo the prime, and the syzygy
criterion makes every census-bearing family an excess intersection whose only known
source is the fold.

**NS1001 §15: the graph tools see only packing**, so colouring and clique methods cannot
reach the census. The right object is the block-locator pencil; for `M = 2` a Lang-type
theorem forces antipodal or mirror pairs, and for general `M` the torsion-point bounds
fall short **by about 1.4** — the shortfall quantified, so it is clear what improvement
would be needed rather than merely that the route is open.

**NS1001 §17** says which of the domain's symmetries carry information in the block
frame: the half rotation imposes nothing, the quarter rotation transfers the antipodal
partition, and the eighth root decouples quarter-orbits; the ultrametric localises every
profile difference to two sibling subtrees (exhaustive at `n = 64`).

`--lint`: 0 problems.

## Batch 68 — NS1001 §§1–13 and O026 §§146–161: what the problem is, in one sentence

**Span** `3bad14f` → `a16ba6b` (21 commits, 8 substantive notes).
Cursor `68ccfc8` → `a16ba6b`; 225/258 processed, 33 remaining.

**NS1001 §13 is the best one-sentence statement of the whole problem in the campaign.**
*The smooth domain enters exactly once, as the subgroup whose cosets are the fibres of
the pencil; the fold supplies the attack; and the safety half is the assertion that
nothing else supplies large fibres.* The periodic attack is precisely fold-invariance of
the fibre function at every null set — absent on polygons without subgroups. Banked as
`K.coding.the_smooth_domain_enters_exactly_once`.

**§§9–10 says exactly what a characteristic-zero proof would buy, and what it would
not.** The piercing count is upper semicontinuous, the bound is one first-order
sentence, so a proof over `ℂ` gives the safety half over `𝔽_p` for all large `p` — but
the threshold is **ineffective**. The attack side transfers effectively. So a deployed
guarantee needs a proof *at* the named prime, not a transfer.

**§§1–3 constrains the safety programme at the outset.** Over `𝔽_p` there are words with
no lift to `ℤ[ζ]`, which makes every Galois and vanishing-sum argument inapplicable: the
safety half must be **field-free**. That is precisely the class of argument the campaign
is strongest at, which is why the ineffective transfer above matters so much. It also
carries a correction: distinct certificates are separated by a *difference* of rungs,
not by one.

**§7 fences five routes as TERMINAL**, each at a named step rather than abandoned; and
§8 records that every algebraic-geometric count of this kind is **at least a million bits
off**, local structure saving only a constant.

**O026 §154** gives the campaign's first *unconditional* twisted census, below `2^100`,
from the same fourth-moment lever that bounds the mass of a vanishing record — one
instrument, two uses.

`--lint`: 0 problems; closed 57 → 58.

## Batch 69 — O026 §§122–153: the residual isolated, and GAP BACKFILL 3 CLOSED

**Span** `9f985fe` → `6d7e4ae` (33 commits, 8 substantive notes).
Cursor `a16ba6b` → `6d7e4ae`; **258/258 processed, 0 remaining. The gap is closed.**

**§145 is the most comprehensive fence in the corpus.** The residual is isolated as a
subspace-design bound — how many hyperplanes of the attacker's pencil contain a twisted
plane — equivalent to rung-2 piercing of the decimated word, which is exactly where the
descent stops. Six named techniques are each followed to where they stop: Galois and
vanishing-sum arguments, character sums, subspace designs, MacWilliams, norm floors,
counting. With the sizes recorded (`2^251.5` twisted sets, ~122 designable incidences,
`2^−3.5` expected accidents). That is what makes it a research problem rather than a gap
nobody has pushed on.

**§123 corrects the margin by widening the object, not by finding an error.** The prize
quantifies over *pairs*; the earlier sections counted one word. The answer point stands
with **3.8 bits of margin, not 33**.

**§§136–137, extended in §150**, narrow the attack surface: twists below the modulus are
free, block-independent twists cost one condition per block, and **only self-pierced
twists can move the certificate** — with three equivalent characterisations and a
size floor at the prize. §150 extends it to arbitrary rank-one directions, so the safety
map covers *all* census-bearing lines.

**§151 separates the two remaining counts by kind**: the lower rung is a lattice
enumeration (later carried out), the answer rung a second-generalized-Hamming-weight
condition in an NP-hard family.

---

### Gap backfill 3, closed — batches 52–69, 258 commits

`{claims 260, formulas 522, objects 43, closed 48}` → `{claims 355, formulas 553,
objects 44, closed 58}`. 0 problems at every one of the 18 batch bounds.

**What the backwards order bought**, with the node that records each:

1. `K.combinatorics.safety_is_chebotarev_at_prime_power_order` — the campaign's central
   diagnosis (*the residue field is `𝔽_2`*) dated to **§50, 2026-09-07**, at the arc's
   opening, not to its fourth restatement three days later. Three later statements
   linked `kin` to it.
2. `K.cyclotomic.wall_record_factors_along_the_tower` `generalizes`
   `K.cyclotomic.the_butterfly_is_the_recursion_the_domain_provides` — §125's tower is
   §37's butterfly iterated, **eighteen sections earlier**, uncited.
3. `K.coding.the_descent_covers_only_coordinate_section_lines` — §§75–76 correct the
   scope of §§72–73 one and two days *after* they were banked; read in the right order.
4. `K.cyclotomic.the_qi_trace_form_of_the_dropout_is_dead` — a section-independence claim
   established at two conductors and false at the third.
5. `K.padic.the_two_lemma_proof_shape_is_dead` with §§80, 97, 125 — **one tie seen four
   ways**, not four obstructions.

**Ten closures**, each with a reproducible witness or a named stopping step. **Three
priority corrections**: the energy identity (§91 before §120), the divided-difference
reading (§96 before §100), the diagnosis (§50 before §§97, 125).

`STATE.json` → `mode: incremental`, watermark `6437fbe5`. The commits above that
watermark are corpus batches 52–69 themselves and carry no mathematics to sweep.

## Batch 70 — GAP BACKFILL 4 opens at HEAD: the binomial form, and a tie three days old

**Span** `161b630b` → `a1d49811` (8 commits, 8 substantive notes — note-bound).
Cursor `6437fbe5` → `161b630b`; 8/60 processed, 52 remaining.

**Why a backfill and not an increment.** 77 commits sit above the watermark. Seventeen are
corpus batches 52–69 and carry no mathematics. The other 60 are one continuous prize run,
all dated 2026-09-11, and 60 > `backfill_threshold_commits` = 50 — so by `STATE.json`'s own
rule this is walked **backwards**. It paid on the first batch.

**The retraction that lands three days back.** `M.tie_free_coordinates` was banked
**PROVED, LIVE** on 2026-09-08: *`v(e_j(T)) = min_i(i + h·v_2(r_i))` exactly, with NO ties*.
Its own `holds_when` gives the argument — the quantities are pairwise distinct mod `h`
*"for i in [0,h)"* — so it establishes tie-freeness **within one octave** and was then carried
unconditionally. The tie sits exactly where the argument does not reach: at `h=32, d=16, j=7`
the minimisers are `i=10` and `i'=42 = 10+h`, `v_2` dropping by one. **Superseded** by
`M.parity_dichotomy`, `killed_by 32e7c5a7`. Read forwards, the 2026-09-11 run would have
re-banked the same statement as `(U)` and the 2026-09-08 node would still be live.

**What replaces it is stronger than what it replaced.** `M.parity_dichotomy`:
`v = min_i(h·v_2(N_i)+i)` **iff the minimiser count is odd**, strictly greater when even —
proved in two lines from the residue field being `F_2`. Two consequences the graph now records:

- it `generalizes` `K.method.a_unique_minimum_is_the_engine_of_every_proved_case` (2026-09-10,
  *"a unique minimal term cannot cancel"*) from `c = 1` to every odd `c`;
- it is `kin` to `K.method.f2_turns_every_tie_into_a_census` (2026-09-10), which stated the same
  thing as *"a reading, not a theorem"* and is not cited by the proof. **The reading was right
  and is now a theorem.**

**Two tombstones, both self-inflicted inside the run.** `M.v_le_i0` (a finite upper bound on
`v` would have closed `(K1)` outright) — 17 counterexamples, `killed_by 44446ad9`. And
`M.krawtchouk_forces_nonvanishing`, the Lloyd-style deduction `K_j ≠ 0 ⟹ e_j ≠ 0`, refuted
at `f65e3125` one commit after it was asserted. The second is the `PLAN.md` Part IIIb case
exactly: **both endpoints are fine and the step is wrong** — `Σ_i N_i𝔭^i` is not a unique
representation, since `𝔭^h` is an associate of `2`. It is banked as a `REFUTED` step under a
`PROVED` premise.

**Banked live:** `M.binomial_form` (the census gone as a *computation*: `N_i(F)` is a Walsh
coefficient), `M.suboctave_first_odd_wins` (the sub-octave half of `(K1)`, **proved**, every
family at once), `M.lucas_digits_of_zeta` (a carry jumps a full octave, so digits are Lucas),
`M.i0_is_finite_and_section_free`, `M.newton_polygon_of_the_slice_polynomial`, and the three
Krawtchouk nodes. `K.combinatorics.a_gap_forces_one_weight_class` — a gap forces `|F| = m/2`
exactly, for **any** leaf set, section and conductor.

**Two method claims.** `K.method.one_cell_carries_two_different_refutations`: `h=32, d=16, j=7`
at `v=49` broke the corner-depth recursion on 2026-09-10 and the tie-freeness reading on
2026-09-11 — the cheapest falsifier the campaign has, and a candidate corner law should meet it
first. `K.method.three_objects_are_called_N` — the dirt count `N_0(p)`, the occupancy counts
`N_a`, and now the binomial moments `N_i`, colliding at `N_0`; plus `Φ_j` for two things.

`--lint`: 0 problems. `{claims 355→359, formulas 553→564, steps 318→322, closed 58→61}`.

## Batch 71 — the tower as one recursion, and an inequality with no mechanism

**Span** `92d1eaa3` → `0e7c1f2e` (8 commits, 8 substantive notes — note-bound).
Cursor `161b630b` → `92d1eaa3`; 16/60 processed, 44 remaining.

**The run's own retraction, read before what it retracts.** `2c54cc73` withdraws the
domination derivation of **(D)** — and `(D)` itself survives. Banked exactly that way: the
inequality `M.descent_inequality_D` is `MEASURED`/`LIVE` on `33 868` sections, and the step
`M.crystalline_parity_split → M.descent_inequality_D` is `REFUTED` with its own witness
(`h=64, a=3`, ground section: the minimum is `62` at all sixteen **even** `u`, the `j'` term
`120`, the truth `98`). This is `PLAN.md` Part IIIb's case for the second time in two batches —
a `LIVE` conclusion under a `REFUTED` step — and it is the shape that matters here, because
`(D)` is the *last* stratum of `(K1)` on the wall-pair family.

**T1 was never about wall pairs.** `M.general_ground_is_h_n_of_removed_roots`:
`q_n = h_n(ζ_h^w : w ∈ R)` for **any** removal set. It grades the whole problem by `|R|` —
one removed class gives a unit and hence **no corner at all**, two gives the wall pair's
rotation condition, three or more a Schur vanishing condition. `M.general_T1` follows and
covers `100%` of layers at `|R|=1`, `87–93%` at `|R|=2,3,4`, zero violations. That is the
first time S1b's only unconditional row leaves the wall-pair family.

**Confirmed against a node four days older.** The descent's recursion
`max(k,a) = 2max(k−1,a−1) + h/2` with base `h−2` is exactly the `h/2 + 2M(h/2)` branch of
`M.exact_growth_law_depth_saturates` (2026-09-07, `MEASURED`, sequence `2, 8, 24, 64, 154,
314, 634, 1274`), which the older node banked with **no derivation**. Attested there rather
than minted again; the new material supplies the mechanism the older node was missing, and
`(D)` is precisely the gap in it.

**The merge tree, banked as machinery.** `M.two_leaf_node_is_one_distance` (a node stores
the 2-adic distance of its leaves, identical for all four sign choices),
`M.merge_rule_min_plus_parity` (ultrametric minimum **plus a parity count** — and ties are
*common*, `90` of `264`, with `87` going deeper, so this is explicitly **not** a domination
argument), `M.node_is_h_bits` (`R/2 = F_2[t]/(t^h)` as a ring; carry-free convolution;
lowest set bit; exact for one octave), `M.T1_constant_is_a_sum_of_level_payments`
(`2^a(2^b−1)` is one term per level, and the corner is *running out of levels*),
`M.crystalline_parity_split` (`specializes` `M.butterfly_split_by_parity`),
`M.brahmagupta_composition`, and the two antipodal nodes.

`M.corner_is_a_subgroup_containment` was **not** re-minted: `00af2620`'s "the walk closes
into whole rotations" is a second reason for the same criterion, so it is a reason recorded
in `M.T1_constant_is_a_sum_of_level_payments`, not a new node.

**Three claims.** `K.padic.the_tower_is_one_recursion_of_h_bits` — build = verify is exact
and deterministic below the last merge, and for every **odd** wall the whole tree is
section-free. `K.cyclotomic.T1_was_never_about_wall_pairs`.
`K.padic.the_descent_inequality_has_no_mechanism` — what is owed, and the route that looks
like it works and does not.

`--lint`: 0 problems. `{claims 359→362, formulas 564→576, steps 322→325}`.

## Batch 72 — the wall-pair theorem, and a four-day-old ceiling that was a ground

**Span** `3e349af6` → `618aff92` (8 commits, 6 substantive notes — commit-bound; `2c54cc73`
and `bab08d86` were read in batch 71's diff context and are anchored there).
Cursor `92d1eaa3` → `3e349af6`; 24/60 processed, 36 remaining.

**The scope finding, and it is the batch's most valuable row.** `(K1⁺⁺)` — *the maximum lies
in `[2h, 5h/2−6]`* — is refuted at `k=6` by a **two-line hand check**: at `h=64, d=32, j=31`
the section flipping the **single** class `8` has `e_j(T) = e_j(V) − 2ζ^8e_{j−1}(V∖8)` exactly,
with `v = 160` against a ceiling of `154`. Read at source, `M.exact_growth_law_depth_saturates`
(2026-09-07) defines `M(h)` as `v(e_j(T_h))` for **one family at one layer** — `T_h = [0,h)∖
{0,h/2}`, `j = h/2−1` — so `5h/2−6` is a **ground**, and it had been carried as a **ceiling over
sections**. The older node is therefore **not** refuted: it is `refines`d, its scope written
down, and `K.padic.the_saturation_law_is_a_ground_not_a_ceiling` records the distinction.
§58's `5h/2−6 < 3h` route to `(K1)` falls, and with it any constant-depth certificate for this
family — the ladder needs `Θ(log h)` levels.

Three tombstones this batch, each with a witness: `M.K1pp_ceiling`,
`M.corner_max_two_parameter_law` (`(a+b−k+2)h/2−2^a`; agrees at 23 of 28 classes, fails at 5,
and the true values are **non-monotone in `a`** and sometimes **odd**), and
`M.bounded_flip_weight_suffices` — exhaustively **true** at `h=8,16` and false from `h=32`,
which is the small-conductor accident that kept the census coming back.

**What it bought.** `K.cyclotomic.the_wall_pair_theorem`: four proved mechanisms give
`e_j(T) ≠ 0` with the valuation **exactly**, for every section, on all but one stratum. The
old residue was a quadrant (`4∣d` and `4∣j+1`); the new one is codimension one inside it —
`b = k−1` with `a ≥ 4`, three escaping classes out of `120` corner cells at conductor `256`.
`(K1)` is closed on this family at conductors `16, 32, 64`, the last by the theorem plus one
exact level-2 solve rather than by enumerating `2^30` sections.

Also banked: `M.corner_max_is_level1_filtration_distance` (the right object — exact, `O(m²)`,
no search), `M.real_form_middle_layer` (the corner middle layer has **no 2-adics in it at
all**: `ν_j = 2A_{j−1}` and `e_j(T)=0 ⟺ A_{j−1}=0`, a cancellation among squared absolute
values), `M.product_form_and_the_witt_ladder` (level 2 is a genuine **quadratic** form over
`F_2` — the precise reason the census kept returning), and `M.section_moments`, whose first
moment vanishes **exactly in the corner**, reached independently of the fold.

`--lint`: 0 problems. `{claims 362→365, formulas 576→585, closed 61→64}`.

## Batch 73 — the fold, the constants dissolving, and a flag that was right

**Span** `85931021` → `7f8c0684` (8 commits, 7 substantive notes).
Cursor `3e349af6` → `85931021`; 32/60 processed, 28 remaining.

**The fold was already banked twice, so it was attested, not minted.**
`P_T(X)P_T(−X) = Q(X²)` is `M.fold_forgets_the_section` (2026-09-10) and before that the
energy identity in the wave picture (2026-09-09). `7f8c0684` is the **third** statement and
is added as a provenance tuple. What *is* new goes in as its own nodes: `M.ground_dichotomy`
(§96's measured wall function **derived in two lines**, and "no cap case ever occurs — the cap
and the vanishing are the same condition"), `M.corner_recursion_is_v_of_2` (the octave in the
corner recursion **is** `v(2)`: every `h` the campaign tracked is this one constant), and
`M.flip_ladder_degree` (level `r` has degree `≤ r` in the flip indicator — so level 0 is
rigidity, level 1 **is** S1′ **derived rather than guessed**, level 2 is the quadratic form).

**The backwards order caught a flag being right and a measurement blocking it.**
`dbd0ba0e` — two commits *below* the refutation already banked in batch 72 — states the max
law, derives the `Θ(log h)` digit budget, and writes: *"That contradicts `(K1⁺⁺)`'s window
once `k ≥ 7` … coset sampling reaches `148` against a law value of `160` and a ceiling of
`154`, so it is not yet settled either way. **Nothing here refutes `(K1⁺⁺)`.**"* The `148` is
**below that cell's own ground of `154`** — a trapped hill climb, withdrawn two commits later,
and the cell falls to a *single flip*. Banked as
`K.method.the_search_under_reported_and_delayed_the_refutation`, with the rule it yields: a
search result below the cell's own ground is not a datum, it is a bug, and the ground is
always known in closed form.

**Two routes, one locus.** `M.s1_prime_certificate`: S1 + S2 + S1′ certify every (fold, layer)
cell in every scan **except the middle layer with `16 ∣ d`**. NS1003 §114 reached exactly that
set by the fold factorisation and the corner valuation law, and neither cites the other —
`kin`, banked as `K.cyclotomic.two_routes_land_on_the_same_residue_locus`. `16 = 2^4` is
`a ≥ 4`, four folds above an odd horizon, which is the prize family's own reading: the residue
is the instance, not a corner case beside it.

**The parity rule, a third time.** `M.s2_prime_singles_parity` — `v(L(F)) = w ⟺ |F ∩ V_w|`
odd — is `kin` to the merge rule and to the parity dichotomy. Three sightings, no citations
between them, one cause: the residue field is `F_2`.

Also `M.digit_r_certifies_iff` (digit `r` certifies ⟺ `max_F v < (r+1)h`, so `4, 8, 16` are
where the maximum crosses a multiple of `h` and not constants) and
`M.lam_leung_product_invariant` (one product, one parity, section-free; `38.5%` coverage at
`h=8`, zero vanishing records anywhere it fires in `3168` exhaustive checks).

`--lint`: 0 problems. `{claims 365→368, formulas 585→592}`.

## Batch 74 — the skeleton, the ball tree, and a residue that is an efficiency question

**Span** `1d19eff0` → `1cfc14b9` (8 commits, 7 substantive notes).
Cursor `85931021` → `1d19eff0`; 40/60 processed, 20 remaining.

**The repricing.** `notes/CRYSTALLINE_SAFETY_PLAN_20260911.md` states, at source, that binding
at the ramified place **already holds unconditionally**: the coefficients of `e_3` are bounded
by `C(m,3)`, so a record carried to `≈3log₂h` digits — one machine word per coefficient — has a
mod-`2^k` zero that **is** an exact zero, and the exact branch is empty by proved `ℤ`-safety(3).
So `(2D)`, the two-digit form, buys the efficient protocol and **rescues nothing**. Banked as
`K.coding.crystalline_binding_is_an_efficiency_question`. This is the kind of row a corpus
exists for: it changes what a reader would *do* about the open item.

**Three reductions turn an enumeration into a structure question.** `M.locus_L_h` (`(2D)` has
content only where the digit-0 word test is silent: `4` of `2^8`, `40` of `2^16` — and the
`40` is the same count as the census at conductor `16`), `M.psi_affine_equivariance`
(`C ∈ im Ψ` is an **affine invariant**, so one representative decides an orbit), and the
identification of the orbits with the campaign's own families — the antipodal wall pairs and
their decimations, so *the locus is not a new object*. `(2D)` then holds at `h=8` by **one**
check and at `h=16` by **four**, against `256` and `65 536`.

`Q.orbit_count_of_L_32` is banked as the note's own "single most informative number": it
decides whether `(2D)` is a theorem or a census.

**The skeleton leaves the same residue as the octave chain.** Four one-line identities — lift
form, Frobenius tower, duality, proved low layers — leave an **empty** residue at `h=8`, so
safety at conductor `16` is proved outright with no census and no section enumeration; at
`h=16` the residue is `59` of `36 016` cells, every one within `1` of the middle layer, and the
largest family is exactly the corner wall pairs. **Two independent routes, one residue.**

**The ball tree, three theorems.** `M.ramification_filtration_jumps_at_octaves` — the residue
field is `F_2`, so every ball splits in **two**, the tree of balls *is* the binary tree and a
`𝔭`-adic digit string *is* a Merkle path, not by analogy; the ramification groups drop exactly
at `i = 2^j−1`, which is what makes "earlier commitments persist" a theorem; and conjugation
has depth `2`, which is why the leading digit is conjugation-blind and every Hirota excess was
even and `≥4`. `M.T1_is_a_tree_distance` reads T1's constant as a difference of two tree
depths.

**And the negative, from a third direction.**
`K.complexity.the_merkle_step_has_no_bounded_state_automaton`: the smallest closing state width
is `3` at `h=8` and `12` at `h=16` — it **grows with the conductor**. Session 394's free branch
and §88's unbounded fine state say the same thing in two other vocabularies, none citing
another. The correction it carries: *more room toward the root* is true of the commitment tree
and **false** of the fold tower, where conditions are conserved and no level can be cheap.

`--lint`: 0 problems. `{claims 368→372, formulas 592→598, questions 20→21}`.

## Batch 75 — (TOE) is false, and the wall is a threshold

**Span** `08ca7623` → `99035831` (8 commits, 6 substantive notes).
Cursor `1d19eff0` → `08ca7623`; 48/60 processed, 12 remaining.

**A named campaign hypothesis is refuted, by a proof.** `(TOE)` — §77's "every Toeplitz minor
of size `Q ≤ m` is nonzero", the **general-line coverage of the safety half** — is FALSE.
`M.parity_imbalance_rectangle`: with `μ` the smaller parity class of the fold,
`τ(Q,w) = 0` whenever `μ < w ≤ m/2` and `h−m+w ≤ Q ≤ h−w`, for **every** pair-free lift. The
phases never enter, since `ε_c^h = 1` for even `h` — *the one place in the campaign where the
`2^m` sections are provably irrelevant.* `13/13` cells at `h = 16, 32, 64` exhibit the lacunary
product directly, so the **conclusion** falls, not just the criterion. `(TOE)` was never banked;
it goes in now as a tombstone with its refutation attached.

**Why it looked true, checked rather than asserted.** Every family the campaign ever closed is
parity-*balanced* — `|U| = 128` at conductor `256` is `V = ℤ/128`, split `64:64`; odd-step AP
folds alternate parity — and the `n = 16` scans (`62 704` and `138 128` minors) stop below the
size where the rectangle opens. **No banked closed case is contradicted**, and `(K1)` is
untouched (`Q = 1` inside the rectangle forces `m = h`, whose split is `h/2 : h/2`).

**The repair is a threshold, and it answers the standing "walls" question.**
`M.toe_aliasing_threshold`: `Q + m ≤ h ⟹ τ(Q,w) ≠ 0` — `6620` cells below, **zero** vanishing;
`44/19 360` above. `ζ^h = −1` **is** the wall of the box, and the two eigenspaces of the
aliasing are the even and odd classes of the fold. The prize's own rung (`a* = 8193` against
`h = 2^19`) sits six orders of magnitude below the threshold; **the exposure is in the
descent's base**, at conductor `256`, where `Q+m > 128` is reachable.

**And the corner shrinks to a list.** `M.half_circle_functional_equation`
(`Φ(ζX)(1+X) = Φ(X)(1−X)`, so `v(φ_t) = h − 2^{v₂(t)}` — **a measured law, now three lines**)
supplies the ground that `T2` needed, `M.T2_corner_b2` closes the whole `b = 2` stratum for
every section and every conductor, and with §114's `a = 2` the residual open corner is exactly
`a ≥ 3` **and** `b ≥ 3` — **thirteen cells at conductor `256`**.

**One contradiction recorded, not resolved.** L14's table agrees with §114's *off-diagonal* law
on all `21` cells in its regime — an independent confirmation — and **disagrees with its
diagonal clause on `5` of `8`**. The clause's wording admits two readings that coincide on
exactly the three agreeing cells, and the two scans reach different conductors. Filed as
`Q.the_corner_diagonal_clause` and added to `open_contradictions`: **reconciliation, not
retraction**, and it matters because the diagonal is where the deepest corner values live.

`--lint`: 0 problems. `{claims 372→375, formulas 598→603, questions 21→22, closed 64→65}`.

## Batch 76 — the parity rule dated to its earliest form, and the margin is the front

**Span** `7bb63e0d` → `e9285202` (8 commits, 7 substantive notes).
Cursor `08ca7623` → `7bb63e0d`; 56/60 processed, 4 remaining.

**The dating, which is what the backwards walk exists for.** `M.assignment_lemma` (`90935ebd`):
*`v(det M) = m` if the minimum-cost multiplicity `μ` is **odd**, and `> m` if **even**.* The note
calls it *"the campaign's entire mechanism restated with no ring in it: every case ever proved is
`μ = 1`; every open case is `μ` even."* That is the **earliest in-run statement of the parity
rule** — and the singles parity (batch 73), the merge rule (batch 71) and the **proved** parity
dichotomy (batch 70) are the same fact in three later coordinate systems, **none citing another**.
Read backwards, the proof arrived first and its earliest form last, which is how the four sightings
were seen to be one. Linked `kin`, with the date recorded.

**Two no-gos on the campaign's own tools, both proved.** `M.checkerboard_multiplicity`: the
optimum's multiplicity is `⌈n/2⌉!⌊n/2⌋!`, **odd iff `n ≤ 2`**, so the assignment bound is tight
**iff `q ≤ 1`** — and *the wall does not appear*, since for general `a` the cost matrix is `2^a`
times the same ruler matrix and assignment is scale-invariant. `M.rank2_theorem`: the mod-`𝔭`
shadow of any interior window is the checkerboard, of rank **exactly `min(2,n)`** — so the shortest
LFSR over `F_2` has length `2` *always*, Reeds–Sloane's first level is not weak but **constant**,
and all of `(TOE)`'s content lives strictly above the residue field.

**The correction that reprices the programme.** `7bb63e0d` corrects the run's own Finding 1: the
2026-09-08 audit was right that `THE_PROOF` and `THE_COMPLETE_CHAIN` are scoped to cyclotomic
lines, but **the O026 lane had already moved to general pencils at §123** and carries the
census-bearing free-row pencils to one field statement at conductor `256`. So the general line
**is** owned. What is exposed instead is quantitative and worse:

| round | extremal census | margin |
|---|---|---|
| §123 | `1.00·C(128,62) = 2^{124.08}` | `+2.78` bits |
| §146 | `1.25·C` | `+2.45` |
| §§162–164 | `1.35·C` | `+2.34` |
| *conditional* | `2.29·C` | `+1.58` |
| **false at** | `6.84·C = 2^{126.857}` | `0` |

**The binding risk is not that safety at `8193` is unprovable — it is that it may be FALSE**, and
§115 already moved the answer point once, from `4097` to `8193`. Banked with its trajectory.

**A second contradiction, recorded not resolved.** The corpus holds
`K.coding.the_answer_point_has_3_8_bits_of_margin_not_33`; this reproduction gives **2.78** at the
same §123 and says it matches the scoreboard to rounding. They may be measuring different menu
rungs. `Q.which_margin_holds_at_the_answer_point`, and into `open_contradictions` — the gap
between the two figures is **larger than everything three rounds of family-finding consumed**.

Also `M.half_circle_partial_sum_law`: `D = 0, 1, 2^{e+2}−5` by `e = v₂((j+1)/2)` alone, exact at
`h = 8…128` and **independent of `h`** — the `b = 2` ground law is its `e = 1` line, and the
statement mentions neither wall, section, corner nor conductor.

`--lint`: 0 problems. `{claims 375→377, formulas 603→608, questions 22→23}`.

## Batch 77 — the mod-4 law, and the corpus surfacing its own engine

**Span** `88a3b01d` → `db706085` (4 commits, 4 substantive notes).
Cursor `7bb63e0d` → `88a3b01d`; **60/60 processed, 0 remaining. The gap is closed.**

**The run's foundation, met last.** `M.mod4_law` (§126): for every `h`, every wall, every section
and every layer, `v(e_j(T)) = 0` for `j` even, `= 2^a` for `j ≡ 1 (mod 4)`, `> 2^a` for
`j ≡ 3 (mod 4)`. One formula, three residues — **no corner branch, no `d`-cases, no census over
the `2^{h−2}` sections**. Three quarters of every wall's layers get an explicit finite valuation
with the uniform ceiling `2^a ≤ h/2`.

**And the corpus is cited as its cause.** The engine is ORCH's **Theorem 41**, banked
2026-08-30 and *"cited by no NS or O026 section until now; the corpus sweep that closed gap
backfill 3 is what surfaced it."* Its three hypotheses are the wall-pair shape **verbatim**. The
content is *the parity of a count of Galois conjugates*: odd power sums are one Galois orbit at
`v(e_1)`, even ones sit in the index-2 subring and are deeper, so Newton's `(j+1)/2` surviving
terms decide — and `(j+1)/2` is odd exactly when `j ≡ 1 (mod 4)`. Banked as
`K.method.the_corpus_sweep_surfaced_the_engine`: the systematisation produced a **result**, not
just a retrieval.

`M.v_e1_is_two_to_the_a` closes the corner column `d = h/2`, `j ≡ 1 (mod 4)` — **the first corner
closure in the campaign from a parametric statement rather than a scan** — precisely because both
existing routes are silent there: §120(c)(ii) excludes it by hypothesis and §125(d)'s isosceles
law has an empty exterior at `b = 1, d = h/2`. And `safety(3)` is **not** an instance: `3 ≡ 3
(mod 4)` puts it in the open row.

`M.fold_descent_is_tight` closes a probe **negative**: NS1002 §27(b)'s certified period is
attained at every gap length over all `2^n` subsets at `n = 8, 16`, so the descent concedes
nothing and T1's off-by-one is specific to §120's energy identity, not a habit.

---

### Gap backfill 4, closed — batches 70–77, 60 commits

`{claims 355, formulas 553, objects 44, closed 58, questions 20}` → `{claims 379, formulas 611,
objects 44, closed 65, questions 23}`. **0 problems at every one of the 8 batch bounds.**

**What the backwards order bought**, with the node that records each:

1. `M.tie_free_coordinates` — banked **PROVED, LIVE** on 2026-09-08 as *"with NO ties"*. Its own
   `holds_when` confines the argument to `i ∈ [0,h)`; the tie sits at `i = 10`, `i' = 42 = 10+h`.
   **Superseded** by `M.parity_dichotomy`. Forwards, the run would have re-banked it as `(U)` and
   the three-day-old node would still be live.
2. `M.assignment_lemma` — the parity rule's earliest in-run form, *"every case ever proved is
   `μ = 1`; every open case is `μ` even"*. With the singles parity, the merge rule and the proved
   dichotomy: **one fact in four coordinate systems, none citing another.** Read backwards, the
   proof came first and its origin last, which is how they were seen to be one.
3. `K.method.the_search_under_reported_and_delayed_the_refutation` — the `(K1⁺⁺)` flag was raised
   two commits *before* the refutation and could not conclude, because a hill climb returned `148`
   **below that cell's own ground of `154`**.
4. `K.coding.the_live_risk_is_that_safety_at_8193_may_be_false` — the correction that the general
   line **is** owned, read before the audit it corrects; what is exposed is the margin, running
   `2.78 → 2.45 → 2.34` bits.
5. `K.coding.crystalline_binding_is_an_efficiency_question` — binding at the ramified place
   already holds unconditionally at `≈3log₂h` digits, so the two-digit residue is efficiency, not
   security.

**Seven closures**, each with a witness or a proof: `(U)`/tie-freeness, `v ≤ i_0`, the Lloyd-style
deduction, the `(K1⁺⁺)` ceiling, the two-parameter corner-max law, bounded flip weight, and
**`(TOE)` itself** — a named campaign hypothesis, refuted by proof with `13/13` exhibited
counterexamples.

**Two contradictions recorded, not resolved** — the corner diagonal clause and the answer-point
margin — both with the question that would settle them and both in `open_contradictions`.

**And one row the other way.** `K.method.the_corpus_sweep_surfaced_the_engine`: gap backfill 3
put a two-week-old theorem in front of the lane that needed it, and it closed three quarters of
every wall. That is the first time the systematisation is cited, at source, as the cause of a
mathematical result.

`STATE.json` → `mode: incremental`, watermark `a1d49811`.

---

## Batch 78 — L_32 answers the plan's own question, and the register is why there is nothing to sample

*Incremental, from `00ab2219` on `claude/prize-autonomous-20260911`. Two harnesses, both PASS;
`lint_ledger --anchors` clean at 0 problems.*

**The question the corpus was holding is answered, and the answer is negative.**
`Q.orbit_count_of_L_32` asked for the affine orbit count of the locus `L_h = {V ⊆ ℤ/h : e_3(V) = 0}`,
and quoted the plan calling it *"the single most informative number in this whole plan"*, with its
own criterion attached: small and wall-pair-or-decimation `⟹` the induction closes `(2D)`; growing
`⟹` `(2D)` has no parametric proof. Measured: **`|L_32| = 656` in 16 affine orbits, eleven of them
neither a wall pair nor a decimation of `L_16`**, and the orbit count **grows** — `1, 4, 16` at
`h = 8, 16, 32`. Both halves fail. `K.crystalline.the_locus_generation_conjecture_is_false_at_32`
is filed REFUTED with `killed_by 00ab2219`; the question is closed against it; `M.locus_L_h` now
carries the `h = 32` row and `M.two_digit_binding_2D` now says **census, not theorem**.

**What the negative does not cost.** `(2D)` itself passes all sixteen orbit checks, so it is *true*
at `h = 32` — by sixteen checks instead of `2^{32}` folds. And it was only ever the **efficient**
form: `K.coding.crystalline_binding_is_an_efficiency_question`, banked in batch 74, already priced
this residue at efficiency rather than security, because the `3log₂h`-digit binding is proved and
`ℤ`-safety(3) is proved. Batch 74's repricing is what makes this refutation cheap, and it was banked
four commits before the refutation landed. That is the second time the corpus's own earlier row
determined how to read a later result.

**Two new nodes on the other lane, and the second is the one with reach.**
`M.fold_is_a_polynomial_identity` — `2f'(X²) = f(X)+f(−X)` and `2Xg'(X²) = f(X)−f(−X)` hold as
identities of polynomials of degree `< n`, so one whole *level* of the crystalline tree is **one**
identity. It compresses the fold to `2` field elements per level (`≈1.3` KB over 21 levels at
`2^{-230.6}`) and **does not compress the binding**
(`K.crystalline.the_identity_compresses_the_fold_not_the_binding`): that route is FRI, which
`CRYSTALLINE.md` already names as *"a randomized shadow of Crystalline's canonical fold"*.

`M.efg_conservation` — `e f g = φ(n)` in `ℚ(ζ_n)`, with `e = v(2)` the register (**the octave**) and
`g` the number of places above `2` (**the sampling space**). Verified on twelve conductors spanning
totally-ramified, split and unramified. The consequence,
`K.crystalline.total_ramification_removes_the_sampling_space`: spending the whole degree on
ramification — which is exactly what creates the octave — forces `g = 1`, one place, nothing to
sample. **The register and the sampling space are the same index.** At the prize instance the smooth
domain `μ_{2^{20}}` fixes `n = 2^{20}`, so `g = 1` is forced by the problem statement, not chosen.
This is the first mechanism the corpus holds for *why* crystalline needs outside randomness, as
opposed to the observation that it does. The step records its own hypothesis honestly: it assumes a
Schwartz–Zippel-shaped argument, and a coin-free argument that does not sample places is not ruled
out by it.

**Two links `C.total_ramification` had been waiting for.** The concept was registered and used, but
until now nothing in the ledger connected it to the protocol question. `M.efg_conservation` is that
connection, and it makes `O.one_octave` and `O.crystal` one statement rather than two.

`STATE.json` → `mode: incremental`, watermark `00ab2219`.

---

## Batch 79 — the digit path is Merkle-shaped and not Merkle-strong

*Incremental, from `92e1911c`. One harness, PASS (M1–M5); `lint_ledger --anchors` clean.*

**The question was whether the opening path could be paid in digits instead of hashes.** The shape
already matched — `ns1003cv_crystalline_path.py` walks the **antipodal** index `c + m/2` at every
level, one sibling per depth, fold up, compare at the root — so what was missing was the price and
the guarantee. Both are now measured, and the second one is the finding.

**`M.digit_path_staircase`.** Each unit division consumes exactly **one binary digit** per
coefficient — `h` digits of `𝔭`-adic precision, which is `v(2) = h` in the other unit — so a sibling
at level `ℓ` is only used to `D − ℓ` digits, and `D = k+1` is exactly enough. Tight in both
directions at `h = 8, 16`: verifies at `k+1`, fails at `k`. The cost is therefore **triangular**,
`h·k(2D−k+1)/2`, against Merkle's **linear** `256k` — `14.4` MB against `640` B at the prize
instance. Precision is a shared budget every level draws down; a hash is minted fresh. That is the
whole gap, and the `h` out front is `φ(n)`.

**`K.crystalline.the_digit_path_cannot_authenticate_its_own_sibling`.** A Merkle path
*authenticates* its sibling; a digit path authenticates only the *arithmetic*, and the arithmetic is
blind to a **compensating** tamper: `(a+δ) + (b−δ) = a+b`, so perturbing the leaf by `δ` and the
level-`0` sibling by `−δ` passes every unit division and matches the root. Measured `0/20` at every
2-adic height, `δ` odd included, against two controls — the honest path verifies, and the same `δ`
on the leaf **alone** is caught `20/20` at level `ht(δ)` exactly. So `ns1003cv`'s binding is right
**exactly as written** — *one leaf against a fixed tree* — and does not survive an adversary who
also supplies the path. The step records that sharpening as its own hypothesis rather than
presenting it as a refutation.

**Fenced in place, nothing deleted.** `CRYSTALLINE.md` §2(3) — *"Binding without a hash
assumption"* — now carries a dated `[FENCE]` saying what it covers (the record, where it holds) and
what it does not (the opening path as a drop-in Merkle replacement). `ns1003cv`'s own docstring
carries the same fence. Neither claim is removed and neither is overstated any more.

**The mechanism, and it is the third sighting.** The fold is **`ℤ`-linear**, and a linear map cannot
authenticate its own inputs — linearity is exactly what makes the compensating pair invisible and
exactly what makes the fold exact and section-free. So the trilemma appears a third time, now at the
path: `g = 1` (batch 83) says there is no randomness inside the 2-adic structure; the counting bound
says there is no short information-theoretic coin-free commitment; the compensating pair says the
path cannot pin its own sibling. `K.crystalline.total_ramification_removes_the_sampling_space` now
carries **two attestations**, the second from this harness, and they are genuinely independent —
one is a place count, the other a linear-algebra blindness.

**`M.two_antipodal_merge_costs`, and it is also a naming guard.** The **lift** pair `(x, −x)`, what
the tree merges, costs the full octave `v_𝔭 = h`; the **class** pair `(c, c+h/2)` — the spin
`ζ^{h/2}` — costs `h/2`. Exact and `c`-independent at `h = 8, 16, 32`. A tower on the cheaper pair
halves the staircase **constant** and leaves its quadratic **shape**. The corpus now holds the two
"antipodals" as two priced objects rather than two readings of one word.

`STATE.json` → `mode: incremental`, watermark `92e1911c`.

---

## Batch 80 — the object exists and is one line; the short proof does not, and it is a pigeonhole

*Incremental, from `7abdeed2`. One harness, PASS (P1, P2); `lint_ledger --anchors` clean.*

**`M.orbit_sum_to_the_root` — the thing the question was reaching for.** Iterating the merge `k`
times collapses the whole tower into a single orbit sum over the `2^k`-th roots of unity,
`f_k(X^{2^k}) = 2^{-k}Σ_{j<2^k} f_0(ω^j X)`. Every antipodal pair at every depth is in it at once —
level `1` is `\{±1\}`, level `2` adds `\{±i\}`, level `ℓ` adds the `2^ℓ`-th roots. On coefficients
it is the `2^k`-decimation; in Galois terms the trace to the fixed field of `μ_{2^k}` over the
degree. Verified exactly in `ℤ[ζ_{2^k}]` at `k = 2…5`, with the orbit sum built term by term in the
ring rather than asserted by the character-sum collapse. **The tree is not a second construction:
it is this sum computed in `k` rounds instead of one.**

**And the same identity says why it is not a short proof.** Evaluating it at one point needs all
`2^k` orbit values. The tree trades those for `k` siblings that are `2^ℓ`-fold aggregates — the work
is conserved, and the question turns into the one the identity cannot answer: *did the prover
compute the aggregates honestly?* That is the same sentence batch 79 arrived at from the
compensating tamper, reached here from the opposite side.

**`K.crystalline.the_hash_buys_the_kernel_of_a_linear_map` — batch 79's tamper, counted.** The
level-`0`-to-root fold is `ℤ`-linear of **rank 1**, so its kernel has dimension `n−1` and every word
with the right root passes; measured at `n = 8, 16, 32` with the per-level ranks `n/2^ℓ` as a
control. A path check is one equation in `k+1` node slots, so it pins `1` of `k+1` where Merkle pins
`k+1` of `k+1`. **The hash buys exactly the `k` dimensions the linear map cannot see, and it has to
be non-linear, because what must be pinned IS the kernel of a linear map.** That is the third
independent statement of the same obstruction, and the first one that gives it a dimension count.

**`K.complexity.succinct_and_statistically_binding_is_a_pigeonhole` — the search is closed.** A
commitment of `c` bits binding `m > c` bits has a collision, so binding must be computational. Every
short scheme differs only in the assumption: KZG `48` B (pairing + setup), Pedersen/IPA `≈1.9` KB
(discrete log), lattice/SIS tens of KB, Merkle+FRI `40`–`200` KB (hash). The first three are not
post-quantum; the prize setting is a STARK setting. The digit path is the one row that assumes
nothing, and it is `14.4` MB **and** cannot pin its own sibling. Pedersen and KZG are not a way
around the counting bound — they pay it in assumption instead of bytes. The step records its own
hypothesis: this is the information-theoretic regime only, and against a bounded adversary the
conclusion inverts entirely.

**Filed honestly.** P1 and P2 are measurements and carry evidence records with nulls and scales; the
pigeonhole and the scheme table are an argument and literature respectively, and the harness prints
them under a heading that says so rather than under a PASS line.

`STATE.json` → `mode: incremental`, watermark `7abdeed2`.

---

## Batch 81 — the tower's subrings, and the ledger failing in the only way it can

*Incremental, from `7714732b`. One harness, PASS; `lint_ledger --anchors` clean. **Deliberately
lean**: a long design session produced sixteen candidate findings and only the verified core is
banked here. The hypotheses that died on the way — a dead prefix of one octave, nested leaf
quotients, an uncapped `2^ℓ` valuation rule, a witness chain that would rescue a coarse certificate
— are not recorded, because each was refuted by its own test within the same session and none was
ever load-bearing. The protocol engineering (lattice commitments, Solidity, gas) is also left out:
it is not this campaign's object.*

**Three formulas.** `M.subring_confinement` — the level-`ℓ` node lies in `ℤ[ζ_{2h/2^ℓ}]`, dimension
`h/2^ℓ`, values and witnesses alike; packing to those coordinates is lossless, so a path's witnesses
are geometric and sum to exactly `h`, making an opening **one node's worth of integers independent
of depth**. `M.leaf_is_a_quotient` — the leaf at `v₂(c)=a` reveals exactly `P mod Φ_{2h/2^a}`, and at
`a=0` the index map is a **signed permutation**, so one odd leaf is the whole message and the entire
tree, every node and every witness, is recomputed from it. `M.valuation_quantization` —
`v_𝔭(\text{level }ℓ) ∈ \min(2^ℓ,h)ℤ`, zero violations in `5\,525` nodes; the uncapped form is false
at the root and was corrected before banking.

**Three claims.** `K.crystalline.the_lift_is_forced` — the only subring containing `ζ_{2h}` is the
whole ring, so the factor `h` is `e` and is not an encoding choice; `φ(n)`'s fourth appearance.
`K.crystalline.the_two_primes_are_opposite` — `(e,f,g) = (h,1,1)` at `2` and `(1,1,h)` at the
BLS12-381 scalar prime, computed from the actual prime; every random-point argument lives at `r` and
none can live at `2`, and `f = 1` is why every leaf is one bit whose digit `0` is *global*.
`K.padic.cancellation_is_generic_not_exceptional` — the ultrametric minimum is attained in **`3.7\%`**
of merges and cancels in `96.3\%`, which puts a rate on the chain's already-`[X]` domination reading
and says a min-plus predictor is the wrong default for this tower.

**And one method row, which is the uncomfortable one.**
`K.method.a_proved_node_was_rederived_three_times`. `M.anf_is_the_transform` is filed **PROVED** and
says the Hadamard butterfly is rank `1` and singular mod `2`, naming the Möbius butterfly as its
replacement — which is exactly the rank-1 obstruction the design session re-derived three separate
times from measurement, each time as if new, and found only when the ledger was finally queried. The
corpus exists to stop this and here it failed in the only way it can: the node was correct, indexed
and simply unread. The cost was three re-derivations plus one overreaching generalisation from
them — *"a linear map cannot authenticate its own inputs"* — now retracted in place both in
`THE_OCTAVE_CHAIN.md` Finding 30(d) and in
`K.crystalline.the_digit_path_cannot_authenticate_its_own_sibling`, since Ajtai's hash is linear and
binding on short inputs with a random matrix. The claim about *this* fold stands; the general clause
is withdrawn.

`STATE.json` → `mode: incremental`, watermark `7714732b`.

---

## Batch 82 — digital decoding: the fold is its own syndrome, and its blind spot is the kernel

*Incremental, from `dafe5d9d`. One harness, PASS; `lint_ledger --anchors` clean. Two formulas, one
claim, one step — the lean bar from batch 81 held.*

**`M.decode_ambiguity_floor`.** The decode branch distinguishes the two children iff the **witness**
is nonzero, and `f_ℓ` is `P`'s `2^ℓ`-decimation, so once `2^ℓ ≥ \deg P` the level is constant and its
whole witness row vanishes. The first all-zero witness level is `⌈\log_2 \deg P⌉` **exactly** — at
`h = 16, 32` over seven degrees including non-powers of two — and the ambiguous merges number
`2^{k-ℓ^*}-1`. Both the floor and the count are checked, so a lucky floor would not pass. Since
`\deg P = ρn`, **the rate sets the decode depth**: `\log_2(ρn)` levels clean, `\log_2(1/ρ)` lost at
the top. At `ρ = 1/2` that is one ambiguous merge of `2^{20}-1` — so the branch is a non-issue at
the prize instance and the difficulty is entirely elsewhere.

**`M.fold_syndrome`.** An honest word folds with every unit division legal, so a failure *is* an
error report, and it names the error twice over: **level `= \mathrm{ht}(δ)`** and **index
`= c \bmod n/2^{\mathrm{ht}+1}`**, both exact at `50/50` in every cell of heights `0`–`4` against
one, two and three simultaneous errors. A level-`ℓ` merge pools `2^{ℓ+1}` leaves, so precision
trades against depth by exactly a factor two per height, and the level-`0` pair resolves by the
**sign** of the witness deviation, `300/300`. No Berlekamp, no syndrome polynomial, no key
equation — the parity tests the verifier already runs are the syndrome.

*(The first pass tested the index against `c \bmod n/2` at every height, which is right only at
`t = 0`. The corrected predicate is the capped coset and it is exact; the naive one is kept in the
harness's null so the test discriminates rather than merely agreeing.)*

**`K.crystalline.the_syndrome_is_blind_exactly_on_the_kernel`, and this is the row that matters.** A
merge fails iff the **sum** of its children is odd, so any pattern with even sum on every coset is
invisible at every level. Cancelling errors in one pair: `0/300`. Equal: `300/300`. Independent:
`300/300`. Random patterns at `t = 2,3,4,6`: `300/300` each. So the syndrome handles the generic
case **completely** and is blind **exactly** on the fold's kernel.

**Third independent sighting of one object.** The compensating tamper reached it from *commitment*
(Finding 30), `M.anf_is_the_transform`'s rank-1 Hadamard butterfly reached it from *linear algebra*
and has it `[PROVED]`, and the even-sum error pattern now reaches it from *decoding*. Three lanes,
one kernel. And it states the division of labour cleanly: **the syndrome is the generic case, and
`(K1)` is the statement about the kernel** — which is why digital decoding needs the theorem and
not the parity test.

**Fence.** Error localisation under sparsity, in the lift, at `h = 16, 32`. Not decoding to a
radius; `δ^*` is untouched and nothing here bears on `(D)`.

`STATE.json` → `mode: incremental`, watermark `dafe5d9d`.

---

## Batch 83 — targeted increment, 2026-09-18: the antipodal tower

**Not a backfill.** `dafe5d9d..HEAD` is **97 commits**, well past the ~50 the rule allows forward,
so this is *not* a walk of the gap and **the watermark does not move**. What was banked is a
targeted increment over the **top six commits only** — `f7308741`, `78860eca`, `3ea32635`,
`ad2bbb1c`, `6e94f354`, `d2cd5b09` — read **newest first**, in the session that produced them. The
91 commits from `d2cd5b09` down to `dafe5d9d` remain **unwalked**; batch 84 should start there and
go backwards.

The instruction was *"skip refutations, keep the corpus helpful and lean"*, so the three refutations
in those commits were **not** given nodes of their own. Two existing nodes had to change standing
anyway, because leaving them LIVE would have contradicted what was banked — that is maintenance, not
new refutation content, and the schema makes it structural: nothing REFUTED may be cited as support.

**Six nodes, two closures.**

`M.antipodal_tower_depth_law` — `v(e_{h/2−1}(T_h)) = min(h(k−1)/2, 13h/4 − 12)` on the explicit
family `V_h = [0,h)∖\{0,h/2\}`, `F_h = \{h/8, 3h/8\} ∪ \{v` odd `: h/2 ≤ v < h\}`, middle layer.
Exact at **nine** conductors `h = 8 … 2048`; `h = 2048` was predicted from the residual branch and
then computed. The residual branch is `2M(h/2) + 3h/4`, so it sits exactly `3h/4 − 6` above
`M.exact_growth_law_depth_saturates`'s ground — the new node attaches to the banked one rather than
restating it.

`K.padic.the_antipodal_tower_is_the_deepest_known_family` — deeper than every banked greedy climb by
`18.5–29.3 %` at `h = 128 … 1024`, and the only `v ≥ 3h` values known outside §106(d). Its `precise`
field carries the limitation **against** the claim: the exhaustive global maximum at `h = 16` is `30`
on a non-wall set against the tower's `24`, and §106(d)'s own sample reaches `406` against `384`. So
it replaces the climbs as a *lower bound*, not as a maximum.

`M.record_is_carried_by_one_ramification_half` — `v(e_j(T)) = 2v_h(β)` with `v_h(β) = 13h/8 − 6` and
`v_h(α) = 15h/8 − 5`; `β` binds at every conductor and `α` never decides. This is the useful half of
the round: the whole depth question on this family collapses to **one closed form one conductor
down**.

`K.padic.the_record_is_set_by_cancellation_not_domination` — **the row that matters.** `β`'s term
levels are dyadic (`190^{32}, 252^{16}, 258^{8}, 266^{4}, 282^{2}, 378^{1}` at `h = 256`), halving to
a unique top which is exactly the descent inequality's own index `r = h/4`. Every level below has
even multiplicity and cancels; the residue then cancels the top term as well, and `v_h(β)` is **not a
term level at all** — it sits exactly `h/8` above the top. So the valuation is produced by a cascade,
and **every domination or leading-term argument is excluded before it is tried**. That is a
constraint on the shape of any future proof, which is why it is banked as a claim and not as a note.

`M.runner_up_descent_inequality` `(D′)` — `v ≤ 2v_h(e_{j'}(A)) + 3h/4`, CONJ. The constant is the
*second* smallest value of the odd factor's proved profile, where the old inequality used the
smallest. Holds on the whole tower, equality on the residual branch, no violation in 120 random
sections at the conductors where the old one was verified. Its `holds_when` states plainly that the
constant is **not** explained by a single term — the runner-up term itself cancels — so the node
cannot be misread as a mechanism.

`Q.cascade_residue_lands_one_eighth_above` — the one thing owed. Every other ingredient is a closed
form, so the open obligation is the residue of one cancelling ladder, not a statement about safety in
general.

**Two closures, both forced by the above.** `M.descent_inequality_D` → REFUTED (`78860eca`):
violated by `12` at `h = 128` and by exactly `h/4` at `h = 256, 512, 1024`. `D4` verified it on
`33 668` sections *including* "200 sections at `h = 128` … across `a = 2,…,6`" — this witness is
`h = 128, a = 6`, and 200 out of `2^{126}` missed it. `K.padic.the_descent_inequality_has_no_mechanism`
→ REFUTED as superseded: **the reason it had no mechanism is that it is false.** Neither had anything
resting on it.

*Method note.* The harness behind all six reproduces three banked quantities — the odd factor's
valuation profile, the ground-state law, and the refuted inequality's own term-valuation step —
**before** being used for anything new. That is why a refutation of a node with `33 668` confirming
sections was allowed to stand on one family.

`STATE.json` → `mode: incremental`, watermark **unchanged** at `dafe5d9d`; `batch: 83`.

---

## Batch 84 — 2026-09-18: the 25 commits below `d2cd5b09`, walked backwards

**Bound that ended the batch: the 25-commit ceiling.** `8e7277f4` down to `2ab8996a`, all dated
2026-09-17, all substantive (each adds a note plus a harness) — 24 substantive notes in the window
against a ceiling of 8, so **Gate 0 was applied strictly**: the commit messages were the content
source and only one note was opened. Six of the seven nodes are therefore `read_depth: COMMIT`; they
were written at NOTE and **downgraded before the commit**, which is the honest reading and is
recorded here rather than quietly fixed. The exception is `M.cascade_ceiling`, whose note was read
and edited substantively earlier the same session.

**Gate 4 first.** The candidates were confronted against the graph before anything was written. Four
came back with **zero hits** — the equivalence chain, the cosine mean, the Klein gate, and the
Jordan-type closure. `M.cascade_collapse` and `M.gap_level_theorem` are *different* objects and do
not cover the cascade ceiling. `K.coding.safety_off_the_corner_by_domination` is the fold/Frobenius
domination for `h ∤ d(j+1)`, **not** the mod-2 corner form of `d4b3151c` — so that candidate is
adjacent to a 64-hit neighbourhood and was **deferred, not banked**: it needs a proper corner
confrontation, and minting into that area on a commit-message read is how a second name for one
object gets created.

**Seven nodes.**

`M.cascade_ceiling` `[PROVED]` — `e_j(T) ≠ 0 ⟹ v < h(⌊log₂C(n,j)⌋+1)`. Two elementary steps, no
hypothesis on `T`. Its value is structural: there are exactly two outcomes and never a third, so a
quantitative threshold *exists* to be proved rather than an infinite regress to be feared. Batch 78
already leans on it.

`M.vanishing_equivalence_chain` — five equivalent forms of the vanishing condition, ending in a
perfect-matching statement. This is the node that lets the problem be handed to a combinatorialist
with none of the campaign's apparatus. Its `holds_when` records which clause carries the hypothesis:
the matching equivalence **fails at `H = 6`**, so it is not a translation.

`K.cyclotomic.the_conductor_acceptance_test_screens_every_import` — the highest-leverage row in the
batch, and six commits converge on it. The condition is false at every conductor with an odd prime
factor and true on the full pair-free census at `H = 8, 16`, so a tool that cannot separate `H = 6`
from `H = 8` cannot close it. Twelve imports screened, all failed or already banked. The sharpest
case is in the evidence: Sylvester's clock and shift satisfy every Weyl–Heisenberg relation
*identically* at `d = 6` and `d = 8`.

`M.middle_record_is_one_real_cosine_mean` `[PROVED]` — at the middle layer the record is an explicit
unit times **one real number**. `K.cyclotomic.no_positive_kernel_can_certify_the_middle_record`
`[PROVED]` then closes the route that reformulation opens, with two independent obstructions, the
second stated in a hypothesis-blind form so repairs are ruled out too.

`K.graph.the_matching_graph_carries_no_clique_or_colouring_invariant` `[PROVED]` — the matching graph
is a disjoint union of complete bipartite graphs, so every clique and colouring invariant is
constant and the Delsarte/Lovász/Schrijver apparatus has no analogue. A closure that saves effort
rather than an instance.

`M.klein_parity_gate` `[PROVED]` — Lam–Leung plus complementation give a Klein four-group action;
odd `σ(U)` makes every orbit size 4, so `4 | C(2J,J)`, and Kummer turns that into `s_2(J) = 1 ⟹
σ(U)` even. Half the configurations excluded at every conductor, elementary throughout. It also
**locates** where a neighbouring conjecture broke: reflective sets have even rotation, so the
odd-rotation stratum the gate permits is disjoint from the reflective locus.

**Deferred, with reasons.** The mod-2 corner form (`d4b3151c`) — adjacent to a heavily populated
neighbourhood, needs a note-depth confrontation. The `(RSC)` refutation (`5130410d`) — zero hits in
the corpus, so it is genuinely unbanked and should be a closure in a later batch; not taken here
because the standing instruction for this stretch is to keep the corpus lean. The QI dictionary, the
FGKM `v_K = 2v_{K+}` conversion, the periodic-corner proof and the Jordan-type closure are all real
and all still unbanked.

`STATE.json` → `mode: incremental`, watermark **unchanged** at `dafe5d9d`; cursor `2ab8996a`;
**66 commits remain** in the gap. Batch 85 starts at `2ab8996a~1` and goes backwards.

---

## Batch 85 — 2026-09-18: the 25 commits below `2ab8996a`, walked backwards

**Bound: the 25-commit ceiling**, `97997c0e` down to `bb55aafa`. Notes opened: none — the commit
messages carried it, so every new node is `read_depth: COMMIT`. The backwards order paid twice, and
both times against material *this corpus banked two batches ago*.

**The two confrontations, which are the batch's real content.**

`97a1a507` and `bb55aafa` both bear directly on `K.padic.the_antipodal_tower_is_the_deepest_known_family`
(batch 83). Gate 4's verdict was **attest, do not mint** — both are implied by the existing claim, so
they became provenance tuples on it and their numbers went into its `precise` field:

- `97a1a507` is the *source* of the `h = 16` global maximum `30` that the tower claim already cites
  against itself, and it independently flags that every depth number for `k ≥ 5` is a climb on a
  family now known not to be optimal. Its conclusion **stands**.
- `bb55aafa` measured `644` at `k = 8` and concluded the `h(k−1)/2` law does not resume there. The
  tower gives `820` at that conductor, so **`644` is superseded as an estimate** — but the
  *conclusion* is right, since `820 ≠ 896` either. Recorded exactly that way: superseded number,
  surviving conclusion. That distinction is the whole reason for walking backwards.

**Four nodes.**

`K.padic.the_g_expansion_ceiling_is_one_sub_problem` + `Q.valuation_of_e_r_of_g` — the highest-value
pair in the batch, and four commits compose into it. The route's ceiling is not how well `v(e_r(g))`
can be computed but whether the minimum over `r` is attained **once**; uniqueness holds on 100 % of
layers at `h = 4` and 99.1 % at `h = 8`, and wherever unique it *is* the valuation. So the whole gap
is one sub-problem on an object whose factors have explicitly graded valuations. The question node
carries **two refuted guesses** so they are not retried, with the recorded reason they fail — a level
below `W_r` with an EVEN count does not vanish, it moves up and can land on `W_r` and cancel it —
and the literature verdict from `40be5304`.

`K.padic.the_r_star_theorem_is_exhaustive_at_h16` — zero violations in **143 489 070 layers**
exhaustively, the strongest verification in this stretch. Its evidence field records the
delimitation as sharply as the result: max `v` when it fires is exactly `h/2 − 1`, against `8, 30,
50, 106` when it does not. Exact and blind to the deep stratum at once, which is why the complement
is the place to attack.

`L.effective_manin_mumford_for_the_prize` `[NOT-FOUND]` — Martinez arXiv:1509.05898 Thm 1.3 verified,
and the generic route dies by a doubly exponential margin: `log₂ c_n ≈ 2^58` gives a bound near
`2^(2^58)` against a configuration space of `2^(2^19.66)`. **The bound exceeds the number of things
it would be counting.** Banked as literature because the negative is perishable and the `as_of`
matters; the summary records that this kills the *generic* bound, not a structure-exploiting route.

`Q.ladder_rungs` **closed, negatively.** Two corrections went into it: the entry was stale (rung 3
was already proved, and 426-P/Q subsume the whole ladder), and there is no rung-by-rung structure to
find — every rung is ONE law, which is why the question had zero downstream. It also now carries the
**terminology collision** that cost the first pass: "rung" there is the `u`-adic digit, not
`safety(a)`, and most of the corpus's "rung 3" hits are the other sense.

**Deferred, with reasons.** CM blindness (`2f1acb69` + its same-day scope correction `5052a36a`) —
71 hits in the neighbourhood, `C.blindness` already registered; needs a note-depth confrontation, not
a commit-message mint. The coset descent theorem (`c5fe874a`) — adjacent to
`K.coding.both_halves_of_the_prize_are_one_count`. The octave-map census isomorphism (`1e9fad13`, 0
hits) and the self-conjugate palindrome form (`97997c0e`) are real and still unbanked.

**`(DEPTH2)` deliberately left absent.** `35ad6d59` and `97a1a507` would have banked its sweep as a
positive; it is refuted as of `ad2bbb1c`. Since `(DEPTH2)` is not in the corpus at all, banking
neither side keeps the graph consistent — but a later batch that banks the sweep **must** bank the
closure with it, and this line is the warning.

`STATE.json` → `mode: incremental`, watermark **unchanged** at `dafe5d9d`; cursor `bb55aafa`;
**41 commits remain**. Batch 86 starts at `bb55aafa~1` and goes backwards.

---

## `[X]` Batch-numbering correction, 2026-09-18

The three batches I wrote today were first numbered **78, 79, 80**. Those numbers were **already
taken** — LOG.md has batches 78–82 from 2026-09-12 (`7d1f1459`, `7e32b0ac`, `a23a498f`, `62e8fa53`
and their merges). I trusted `STATE.json`'s `batch` field, which read **77** and was **stale**: it
was never advanced when batches 78–82 were written. The headings above are renumbered to **83, 84,
85**, and `STATE.json` now reads 85.

Recorded rather than silently fixed, because the cause is reusable: **`STATE.json`'s `batch` counter
and the LOG headings can drift, and the LOG is the authority.** A resuming context should take the
next batch number from `grep "^## Batch" corpus/LOG.md | tail -1`, not from `STATE.json`.

A second measurement error goes with it. I reported "97 commits in the gap", then 66, then 41, from
`git log <watermark>..HEAD`. That range is **not** the unprocessed set: this history is branchy, and
`dafe5d9d` does not dominate the older commits, which arrived through merges and were already
covered by gap backfill 3 (whose head `6437fbe5` sits inside the range). The genuinely unprocessed
mathematics above the watermark is **17 commits**, `7dce5385` down to `5a7e3374`, plus merge and
corpus-batch commits carrying no mathematics. Batch 86 takes exactly those and closes the gap.

---

## Batch 86 — 2026-09-18: the gap closes

**Bound: the work, not the ceiling.** 17 commits, `7dce5385` down to `5a7e3374` — the genuinely
unprocessed mathematics above the watermark, once the merge commits, the corpus-batch commits and
the range already covered by gap backfill 3 are excluded (see the numbering correction above). Notes
opened: none; every new node is `read_depth: COMMIT`.

**The row that mattered.** `5541434e` refutes a clause of
`K.combinatorics.safety_is_chebotarev_at_prime_power_order`, which was sitting **LIVE at status
PROVED** — the corpus's worst failure mode, a confident wrong row. Corrected rather than closed,
because two of its three clauses are the valuable part:

- the identification of the safety condition with Chebotarev at prime-power order, and of
  Chebotarev with Tao's additive uncertainty principle — **stands**;
- Frenkel's `p`-adic proof being this campaign's ladder, failing because the residue field is `𝔽_2`
  — **stands**, and is the diagnosis cited across the campaign;
- *"restored on the fold-injective locus, fold-injectivity exactly the hypothesis that replaces
  primality"* — **refuted**. Fold-injectivity excludes full combs but **not half-combs**:
  `{0,2,4,6} ⊂ ℤ/16` is the half-comb of `2ℤ/16`, is fold-injective, and violates the bound by 3.
  Exhaustive at `n = 8` and `n = 16`, and there is no threshold in the size.

The clause is removed from the statement, the refutation and its exhaustive scope go into `precise`,
and **status drops `PROVED → DERIV`**: the survivors are identifications, argued and valuable, not
theorems. What that costs is real — the route this row would have opened, Tao's argument closing the
condition in three lines, is closed. What is gained is that the row no longer claims a proof it does
not have. Also recorded there: restricted to fold-injective **half-systems** the additive form holds
with **equality**, so the principle is saturated rather than merely satisfied.

**Three nodes.**

`K.cyclotomic.the_energy_gate_closes_every_layer_but_one` `[PROVED]` — Cauchy–Schwarz on the peel
identity forces two integer energies to be equal. Archimedean, independent of the valuation gate,
and strictly stronger where they differ: 58 240 layers at `n = 32, |T| = 4` where the valuation gate
fires on none, and all 32 768 open layers at `|T| = 5`. With the binomial-parity gate it leaves
exactly one residue, `|T|` even at `J = |T|/2`. That is why every later reduction starts there.

`K.cyclotomic.the_peel_moves_the_problem_onto_reflection_symmetry` `[PROVED]` — at the surviving
layer the two records are conjugate up to a unit, so the ratio is a unit at 2 *and* at infinity.
**It proves that the 2-adic and archimedean invariants are blind there**, which is why that week's
attacks stalled — structurally, not for want of ingenuity. Its `verified_how` keeps the episode where
a bitmask sign error produced an impossible witness and **the proof caught the bug**. Its `precise`
carries forward that the strong target `(RSC)` was later refuted at size 9, since I read that
refutation two batches ago and would otherwise be banking a dead target.

`K.padic.the_parity_engine_cannot_fire_at_the_self_dual_layer` `[PROVED]` — closes a design space:
complementation acts under **every** bipartition, its unique fixed index is never minimal, so the
minimiser count is always even. The control is a different decomposition entirely — one-point
deletions — and it shows the same count, so the obstruction is not an artefact of splitting. This is
the same phenomenon batch 83 found one level up, where the dyadic term levels of the binding half all
cancel.

**Deferred.** `(ZOS)` (`7dce5385`, `90fb5cd9`) — its depth half is refuted by `a150d92b`, which I
read in batch 85; banking the conjecture without the closure would repeat exactly the `(DEPTH2)`
hazard flagged there, and banking both is more than this stretch's instruction allows. The Coleman
route, the generalised cancellation rule, and the three-statements correction on collision resistance
are real and unbanked.

**GAP CLOSED.** Everything above `dafe5d9d` is now processed: batches 83–86 covered the mathematics,
and the remainder are merge commits and corpus batches carrying none. `STATE.json` → watermark
**`7f575a03`**, the head this batch started from; `batch: 86`.

---

## Batch 87 — 2026-10-04: GAP BACKFILL 5 opens; the Refl-4 lane (2026-10-03/04), walked from the head

**The gap.** Watermark `7f575a03` (2026-09-18); head at start `70a30e7d`, at close `cdec00dc` — the head moved
three times during the batch (theorems lane `038538b7`, draft §98 `787cd0f8`, Lucas L17 `cdec00dc`), all read
before closing. 466 non-merge commits in the gap, none a corpus batch: **an increment far over 50, so a backfill,
walked backwards.** Unlike earlier gaps this one is concentrated in a handful of growing notes (the orthocentre
note alone has 225 commits, 1.1 MB), so the walk is **by note, newest lane first**, reading each note's blob at
its last commit — which already carries every in-text `[X]` — and provenancing each node to the commit that
introduced its section.

**Bound: notes, not commits.** Six notes: `DRAFT_refl4_20261002.md` (§§1–6, 88–98 in full; §§7–87 by heading and
commit message only), `DRAFT_refl4_lucas_20261004.md` (L9–L17 in full), `DRAFT_refl4_galois_20261004.md` (Γ1, Γ7,
Γ12), `DRAFT_refl4_theorems_20261004.md` (Θ3–Θ6, Θ9), `REFL4_WHAT_TO_PROVE_20261004.md` (whole), and
`MASTER_PLAN_20260927.md` (whole, for the object frame). ~110 commits. Every new node is `read_depth: NOTE` with
pinned anchors, all checked against their blobs before writing.

**Registered.** Objects `O.close_codeword`, `O.refl_configuration`, `O.refl_certificate`, `O.horizon_field`,
`O.deck_group`, `O.reduced_imbalance` — each with a `NOT:` line, because three of them are confusable with
September objects: the reflection certificate is not the record `e_j(T)`, the reduced imbalance is not the
antipodal deficiency, and **"horizon" is overloaded** — `C.horizon` is the dual face where rung 0 is solvable,
the October horizon is the folded polygon and its real cyclotomic field. Concepts `C.lucas_lehmer_fold`,
`C.manin_mumford`, `C.newton_polygon` (the corpus had a Newton-polygon literature node, formulas and claims, and
no concept — and `C.newton_map` is a different thing), `C.deck_descent`.

**Banked.** 16 formulas in a new shard `formulas/refl4.json`: the Lucas–Lehmer form of the certificate and
(Core₂) as `V_{n/8} ∤ P_k`; the fold law (mod 2 Frobenius, mod 4 the derivative); the tower identity
`(c_n−2)∏(c_m+2) = −2`; the tie-free valuation in three bases (canonical: the reduced imbalance; the
Eisenstein/tree form `equivalent-to` it, so it can never be counted as a second confirmation); the matching
theorem; the torsion-coset form; the theorems lane's relation-lattice dichotomy; the certificate in the horizon
field; norm × trace; the closed form; the five-pair factorisation; the wall-expansion inequality; the Boolean
resonance; the trace criterion; and **`M.steep_zero_free_annulus` as a REFUTED tombstone** (killed by `a8984c66`).
6 claims, 3 bridges, 4 new questions, 9 steps.

**What the backwards order bought.** (Steep) was the stated target of four documents for a day and a half
(draft §§17–88, `REFL4_WHAT_TO_PROVE` §2, Lucas L7–L8). Read from the head, it arrives already dead: the
census that kills it (`a8984c66`, `43eee969`) is read before the sections that aim at it, so it is banked once,
as a tombstone, and nothing rests on it. Same for the staircase reading of §91.3, corrected by §94 — not banked.

**The synthesis this batch was asked for — the same mechanism under several names, now linked.**
1. *The fold is one map in four dresses.* `B.dynamics.cyclotomic.lucas_lehmer_fold` (ISOMORPHISM): on
   `c = 2cos 4φ` the fold is `T(c) = c² − 2`, which is `C.power_map` seen through `C.joukowski`, is
   `C.frobenius` mod 2, and is `C.graeffe` on the generating polynomial. A question
   (`Q.fold_entropy_is_place_dependent`) asks whether the corpus's oldest open contradiction — fold entropy
   *nilpotent* (R62) vs *full shift* (R348) — is just this map read at two places.
2. *Lam–Leung, third use.* The matching theorem (L10.1) is `K.combinatorics.416A_is_lam_leung` again — attested,
   not re-minted — after 416-A (R426) and the wall-pair criterion (NS1003 §124). Bridge
   `B.cyclotomic.combinatorics.certificate_is_a_matching`.
3. *The tie-free formula, again.* `M.horizon_valuation_reduced` is `M.tie_free_coordinates` (superseded
   2026-09) on a new object, with the reduction modulo `t^n + 1` that keeps every index in one octave — exactly
   the hypothesis whose failure (a tie at `i` and `i + h`) killed the September node. Linked `kin` with a fence;
   `Q.does_reduction_cure_the_wall_pair_tie` names the one re-run that would tell whether the September tie was
   a coordinate artefact.
4. *Galois trace = decimation = aliasing.* `B.signal.cyclotomic.galois_trace_is_decimation` makes
   `B.coding_signal.aliasing` (a shared mechanism since August) an identity for the certificate.
5. *A literature sweep not repeated.* Draft §93.3 proposed effective Manin–Mumford (Aliev–Smyth) as a route to
   the prize size; `L.effective_manin_mumford_for_the_prize` (2026-09-16) had already verified the generic
   bound dead by a doubly exponential margin, leaving only structure-specific routes. The new claim
   `K.cyclotomic.reflection_manin_mumford_route_is_the_structured_one` records the reconciliation, and the
   literature node's `about` now includes `C.manin_mumford` so the next lane finds it. The theorems lane's
   dichotomy (Θ4.2) is exactly such a structure-specific route.
6. *The content bound* is equivalent to (Core₂) by the product formula — found independently three times
   on one day (draft §97.5, Lucas L15.3, theorems Θ6.1): one claim, three attestations.

**Not banked, deliberately.** §§7–87 of the main draft beyond what the late sections restate (they are the
ancestors of §§88–98, mostly `[D]` readings; the formulas that survived were banked from their final form);
Γ8–Γ11 of the Galois lane in detail (the failing-fold anatomy — it lives in the refuted target's `why_closed`
and in the questions); Lucas L0–L8 (dictionary and the shallow-regime theorem L7.3 — **owed**, it is a proved
statement that limits where (Steep) could fail).

**Lint:** 0 problems. `STATE.json` → backfill 5 open, cursor at the Refl-4 lane's first commit `72934763`.

---

## Batch 88 — 2026-10-04: the image note's close (§§88–91), the master plan and the lanes' closing round (2026-09-27)

**Bound: notes.** `THE_IMAGE_AND_THE_INDUCTION_20260920.md` §§88–91 (read in full at `61373eef`), `MASTER_PLAN_20260927.md`
(whole, all four commits), `FINAL_IDEAS_20260927.md` (whole). ~12 commits of 2026-09-27; the discussion and lane files of that
day are pointers into the same content and were not re-read. All nodes `read_depth: NOTE`, anchors verified.

**Banked.** Formulas (new shard `image`): `M.fold_on_the_error_side` (support stable under `μ_P` ⟺ codeword in `F[z^P]`),
`M.orbit_principle` (a non-even close codeword has a free deck orbit), `M.singularity_tower` (every close codeword even at
`n' = 4`, every level, every field), `M.twist_defect_is_the_phase_angle`, `M.answer_point_horizon_is_fixed` (`M = n/128`,
horizon `μ_128` for every `n`). Claims: `K.coding.e4_needs_a_characteristic_zero_input` (the barrier),
`K.coding.horizon_to_infinity_is_the_hard_direction`, `K.cyclotomic.rung2_census_is_the_characteristic_zero_census`,
`K.coding.the_lost_bit_is_not_tied_to_reflections` (Lane C's two-axes mechanism refuted the evening it was proposed),
`K.coding.tower_invariance_refutable_half_holds`. Questions for Conjectures I, II, III, IV (I is the uniform form of which
`Q.core2` is one level). One ANALOGY bridge (the lost bit as a spin structure), fenced off proof paths.

**Synthesis.**
1. *The barrier has an August twin.* `K.coding.e4_needs_a_characteristic_zero_input` (E4 false over `F_97`, `F_193`) and
   `K.coding.safety_cannot_be_domain_only_for_all_primes` (2026-08-20: modulo the prime above 2 all admissible primes are
   one element) are the two halves of the same division of labour — a characteristic-zero structure theorem plus a
   per-prime budget — reached five weeks and two frames apart, neither citing the other. Linked `kin`.
2. *The answer point meets the new frame.* `M.answer_point_horizon_is_fixed` uses `M.answer_point_corrected`
   (`a* = 2^{s*} + 1`): at the answer point the level is `a* − 1`. At the corpus's own `G.prize` instance (`n = 256`) this is
   **level 2 over `μ_128`** — exactly the stratum where (Core₂) says nothing and the dense cores have no closed form. Recorded
   in `holds_when`, not as a new claim.
3. *Conjecture II is the Refl-4 lane's thesis.* `Q.no_accident_in_characteristic_zero` points at Lam–Leung and at
   `M.certificate_matching_theorem`, where the additive half is already exact for one certificate; Conjecture IV points at
   the Lucas lane's dyadic rung series. Read backwards, the October lanes are the September conjectures being attacked.

**Not banked.** §§79–87 (their status is §88's erratum: mostly re-derivations, attributions corrected; the surviving
statements are §88.5's mirror closure and §88.3, the latter banked); §89.3–89.4 (the twist test: a filter, per Lane A not a
proof); §91.9 (one stabiliser measurement, superseded as evidence by Conjecture IV's `[T]` against).

---

## Batch 89 — 2026-10-04: the phase matrix and the image note's September 25 sections (§§48–78)

**Bound: notes.** `THE_PHASE_MATRIX_20260925.md` (§§0–3, 7–8, 15–16 and the fences, read in full at its last blob) and the image
note §§54, 57 for the measured census; §§48–78 otherwise by heading and the phase note's status table, which is their own
summary. ~45 commits of 2026-09-25. Nodes at `NOTE` depth, anchors verified.

**Banked.** `M.phase_matrix_certificate_equation` (the locator's deck-isotypic rows, `Φξ = −γΦη`, the reshape law),
`M.rung_is_one_phase` (the shift identity: one added point moves one phase), claims
`K.coding.fold_is_faithful_on_locators_and_lossy_on_sets`, `K.coding.superpositions_break_field_freeness` ((K) fails:
5024 vs 5005), `K.coding.only_symmetries_are_deck_and_one_mirror` (one productive axis, 5992/5992). Lam–Leung attested a
fourth time (281-A: "the half-polygon is a ℤ-basis", the only place an identity ever produced set structure). `Q.core2`
now names its three earlier costumes — E4, (O2Z) in phase-matrix form, Conjecture I one level up — so a lane meeting any of
them finds the others.

**A stale contradiction found closed.** `STATE.json` has listed *"fold entropy: nilpotent (R62) vs full shift (R348)"* as
open since batch 11. Batch 87 opened `Q.fold_entropy_is_place_dependent` on it; reading the dynamics shard for this batch
showed `K.dynamics.two_maps_share_the_name_fold` already resolves it (exponents `r ↦ 2r` vs points `z ↦ z²`). The question is
marked answered by that claim, kept as a record of the re-asking, and the stale line is removed from `STATE.json`. The
October Lucas–Lehmer map sits on the points side; the September locator/set split is a third reading of the same
distinction (linked `kin`, fenced). This is the corpus's own failure mode — a resolved item re-asked because the cursor
file did not say it was resolved — caught by reading the shard before writing.

**Not banked.** The toy censuses of §§73, 76–77 (per-twist counts at `n = 32`; their mechanism is banked through the phase
equation and the selection of symmetries), §§57's selection rule `j ≡ e' (mod M)` (owed — a `[P]` rule of the pinned
stratum), the retractions (Dark), (Pin) and the lift lemma (recorded in the phase note's fences; nothing in the corpus rests
on them).

---

## Batch 90 — 2026-10-04: the image note's first half (§§1–47, 2026-09-20/21) — an open contradiction answered, a refutation of the answer point withdrawn

**Bound: notes.** `THE_IMAGE_AND_THE_INDUCTION_20260920.md` §§24, 26–27, 33–36, 39, 42, 45–47 read in full; the rest by
heading; the census correction `35a0b98f` (Lane A A5.3) read in its diff of `THE_PROOF_CHAIN_20260920.md`. ~55 commits.

**The row that mattered: `Q.which_margin_holds_at_the_answer_point`, open since batch 76, answered from sources.** The
3.8-bit and 2.78-bit margins are the same rung in two census units — `C(127,62) = 2^123.126` (3.73 bits) and
`C(128,62) = 2^124.08` (2.78) — which image note §46.0 states outright ("a different convention, off by one bit = 26% of
the margin"). Neither binds: Lane A's A5.3, verified by hand the day before, shows the `C(128,62)`-unit rows never reserve
the label of the hole's clique ("the census of no line"); with the hole placed the known extremal is
`2.740 C_1 = 2^124.58`, **room 2.28 bits**. `M.answer_point_margin_trajectory` is superseded by the new
`M.answer_point_margin_hole_placed`, the question is marked answered, the 3.8-bit claim kept for its scope point and
linked as refined. The second listed open contradiction in `STATE.json` is removed with the first (batch 89).

**A refutation of the answer point, withdrawn — banked once, as a tombstone.** `M.answer_point_16385_candidate`
(`a* = 16385`, from Lane G's G28 reflection-stratum closed form) was accepted on 09-21 morning (§27) and withdrawn by
evening (§39–§42): the closed form over-counts exact ground truth at both measurable conductors and its growth factor
itself grows — a leading-term change, the type error §45.2 names. Read from the head, the withdrawal arrives first.
With it: `M.answer_point_leading_exponent_crossing` (attack side only, per §46's correction) and a derivation step into
`M.answer_point_corrected` — the answer point's derivation DAG had **zero** steps until this batch. And
`K.method.two_sizes_are_not_a_trend`, the rule the note adopted and then applied against its own side.

**New domain `D.alggeom`** (the twelfth, within budget) and concept `C.speciality`: the code is `L((N−1)∞)` on `P¹`, the
census excess is `h¹`, the fold's Prym is the mirror eigenspace. Bridge `B.alggeom.coding.code_is_a_riemann_roch_space`.
Claims `K.alggeom.six_vocabularies_for_one_wall` (one wall, six names — the corpus's thesis in the programme's own words)
and `K.alggeom.the_core_is_arithmetic_not_geometric`, linked `kin` to the September 27 barrier and the October Galois
verdict: **three negative verdicts on structural tools in three frames over two weeks — symmetry handles the symmetric
part and is silent on the rest.** The October `C.manin_mumford` belongs to this domain too; its claims are filed under
cyclotomic where they were banked.

**Not banked.** §§1–23 (Theorem L, momenta, the window/Padé reading: superseded as load-bearing by §47's collapse to
(O2Z)); §§28–32 (the (Gen)/(HT)/(Inc′) attempts, each a vocabulary of the one wall); §§37–38, 40–41, 43–44 (the ground
truth's intermediate states and the sheet ℤ/2 multiplicity, off the critical path per §47).

---

## Batch 91 — 2026-10-04: the orthocentre note's close (§§246–253) and its namesake — and a July theorem the corpus never held

**Bound: notes.** `THE_ORTHOCENTRE_THEOREM_20260918.md` §0–§2 and §§246, 252–253 in full, §§247–251 by their summaries in
§252–253 and the handoff; `HANDOFF_20260920_DECONV.md` whole; `notes/halasz_w2_proof.md` (2026-07-19) and
`Proxigap/DiagonalEnergy.lean`. ~10 commits of 2026-09-20 plus the July ones the handoff names.

**Banked.** `M.theorem_O` (the orthocentre theorem: at most three chords through a non-central, non-vertex point; the
altitude and mirror families; census `n(n−4)(n−8)/6 + n(n−4)²/8`); `M.inv_no_three_incidences` **as a REFUTED tombstone**
(killed by `b6cf218b`: three incidences of a real Möbius involution are three concurrent chords — Theorem O's own
families, `Θ(n'^3)` of them); `M.halasz_mobius_step_energy` (`R_2 ≤ 10ν²`, both fields, the latter under `r^{4/ν} > 144`);
`M.transfer_mass_floor` (the floor `μ ≥ r^{2|J|/φ(N)}`; the sheet-parity descent refuted by `1 + 2ζ_16`, norm 257);
`M.halasz_w2_bound` (July). Claims `K.method.rigidity_is_not_multiplicity`,
`K.method.vocabulary_misses_are_retrieval_failures`, `K.coding.classical_deconvolution_dies_at_unique_decoding`;
literature `L.poonen_rubinstein_polygon_diagonals` (PARTIAL: audits the census, interior points only); one
SHARED-MECHANISM bridge (the Littlewood–Offord signs are the sheet variables). Lam–Leung attested a **fifth** time — the
six-sine lemma is "real Lam–Leung at `2^m`".

**The retrieval failure, confirmed from inside the corpus.** The handoff of 2026-09-20 recorded that a proved, Lean-checked
Halász theorem from July had zero occurrences in the orthocentre lane while that lane was asking for exactly its Möbius
analogue. Checking the corpus for this batch: **it had no node either** — `ask` on "Halász anticoncentration" returned
Esseen and Littlewood–Offord concepts and nothing else. Now banked, with the Lean theorem as its `verified_how`, and linked
`kin` to the Möbius-step version (diagonal-exact on the moment curve; within a constant of the diagonal on the Möbius step,
which is all the layer cake needs). The second miss of that week, Frégier/"record ratio" against "chord", is the other half
of `K.method.vocabulary_misses_are_retrieval_failures`. Theorem O is now banked under both vocabularies.

**Lam–Leung's five uses, one theorem.** 416-A (even pencils, R426), 281-A/§124 (the wall criterion `N_a = N_{a+h}`),
Theorem O's six-sine lemma (concurrent chords, 09-18), the phase-matrix integrality (281-A, 09-25), and the reflection
certificate's matching theorem (10-04). Each re-derived it in its own coordinates; `K.combinatorics.416A_is_lam_leung` now
carries all five attestations, and the bridge `B.cyclotomic.combinatorics.certificate_is_a_matching` names the principle:
*"−1 is the only non-trivial thing a vanishing sum of 2-power roots of unity knows about"* (Theorem O §2).

**Not banked.** §§247–251 in detail (the McMillan-degree fold descent, the anchored structure theorem §249, (WE) §250 —
owed: (WE) is a node-count hypothesis the handoff calls the arithmetic half of the safety side).

---

## Batch 92 — 2026-10-04: the proof chain of 2026-09-20 — and SPINE-REVISION 2 (`G.prize` is the base of the tower)

**Bound: notes.** `THE_PROOF_CHAIN_20260920.md` (whole, at its creation `7523d387` and with the census correction
`35a0b98f`), the `(★′)` run's README, and `PRIZE_GRAPH.md`'s statement of the prize parameters. ~6 commits.

### SPINE-REVISION 2 — `G.prize` is the base of the tower, and the deployed instance gets its own regime

**What changed.** SPINE-REVISION 1 (2026-08-20) set `G.prize` to `n = 256` and rejected `n = 2^20` as *"imported from the
`μ_{2^20}` KKH coset family, not from this program's prize instance."* The proof chain's parameter table, the scoreboard
(`PRIZE_GRAPH`: *"at the prize `n = 2^{20}`, `M = 2^{13}`"*) and image note §91.7 all state `n = 2^{20}`, `N = 2^{19}`,
`a* = 8193` as the prize; and O026 locates `256` as *"the tower ends at conductor 256 … `2` at the base (conductor 256)"*.
So Revision 1's values are right **as the base level** (conductor `2n' = 256`, horizon `μ_128`, rung 2) and its reason for
rejecting `2^20` does not survive. **One instance, two levels.**

**Action, per `PLAN.md` Part VI's protocol.** Not a silent edit: `G.prize`'s note now carries the re-reading; a new regime
`G.prize_deployed` (`n = 2^20`, `a* = 8193`, `C_1 = C(127,62)`, budget `13.28 C_1`) holds deployed-level facts; the one new
deployed-level node (`M.answer_point_margin_hole_placed`) is re-filed there; batch 88's sentence in
`M.answer_point_horizon_is_fixed` that read `n = 256` as a block length is replaced in place with the reason. **Re-check of
what was judged against it:** `regime(G.prize)` lists ~85 nodes; a mechanical marker pass (recorded in
`Q.which_level_does_G_prize_describe`) finds 5 deployed-only, 6 base-only, 2 both and ~73 level-free (mostly named-prime
statements). None is re-filed blind — a marker is not a scope — so the question stays open with the pass as its first step.

### Banked

`M.contracted_two_term_lines` (Theorem A: the first proved case of the fold statement at a rung `2^j + 1`, the prize rung
included), `M.staircase_junction` (the Y: `a* = M + 1` iff `L1(M) ≤ B < L2(M/2)`; prize = junction + (K) + (★′)), with a
step between them; questions `Q.star_prime_ternary_lattice` (a TIV-type short-vector enumeration, ~2^39 nodes after a
Hölder cut, run started 2026-09-20, result not banked), `Q.fold_loses_nothing_and_step_B`, `Q.reduction_adds_nothing_K`.

**Synthesis.** `Q.fold_loses_nothing_and_step_B` records that the safety branch's open statement reappears a week later on
the error side as (Core₂)/Conjecture I and, the day after, as `h¹ = 0` off symmetry — the corpus now holds all three with
cross-pointers, so the next lane meets one statement, not three. `Q.reduction_adds_nothing_K` points at the one family where
(K) is proved (the concurrency transfer below the mass floor) and at Conjecture IV, its October form.

---

## Batch 93 — 2026-10-04: orthocentre §§205–240 through the RANKCORE and LANES handoffs — a literature record corrected, and my own batch-90 figure superseded

**Bound: notes.** `HANDOFF_20260920_RANKCORE.md` and `HANDOFF_20260920_LANES.md` (whole), orthocentre §207's (Q), §216 and
§225.10 at their commits, and the August literature note `LITSEARCH_TERNARY_CRITERION_20260816.md` §1–§4. ~40 commits.

**Correction of this backfill's own work (batch 90).** Batch 90 answered the margin question with Lane A's `2.74 C_1`
(2.28 bits) from the proof chain note's `[X]` marker — and missed a **second** `[X]` marker on the same line, because the
reading was truncated at 900 characters: orthocentre §225.10 (`e1229a20`, same day) counts the free base layer every pencil
carries, which makes the **π-pencil** the known extremal, `3.97 C_1 = 2^125.09`, **margin 3.35× = 1.74 bits**.
`M.answer_point_margin_hole_placed` is superseded by `M.answer_point_margin_pi_pencil` (filed under `G.prize_deployed`), the
question's answer is rewritten with both steps, and the cause is recorded here: *a truncated read of a line that carries two
corrections reads only the first.* Rule for the rest of this backfill: lines carrying `[X]` are read whole.

**A literature record corrected.** `L.dvornicich_zannier` (banked 2026-08-16, verdict FOUND, *"R96 reads them"*) overstated
its source: the August note says *"the Dvornicich–Zannier statement was not obtained at all — recorded as an action, not an
input."* On 2026-09-20 the RANKCORE handoff sought the same paper again, hit the same paywall, and called it *"the single
highest-value unresolved item in the safety half"*: whether the modular Conway–Jones inequality gives `k ≥ ℓ` at `N = 2^m`
(then every bounded-length matching transfers and the mass gate is unnecessary). Verdict → PARTIAL, the decisive question
written into the record, `about` extended to `C.manin_mumford`. **Asked twice, five weeks apart, never done** — the corpus
now says so where the next lane will look.

**Synthesis.** `K.cyclotomic.smoothness_is_what_kills_transfer` (Sep 20: at `r ≡ 1 mod n` the uniformiser is a unit and the
matching has no content over `F_r`; the condition is the smooth-domain condition) is linked to its August and October twins —
**the same diagnosis three times in three frames** (TIV, certificates, the reflection certificate) — and `about` the
existing bridge `B.coding_lattice.same_condition` (FRI's `n | p−1` is SWIFFT's condition). `C.manin_mumford` now carries
Tate–Voloch, under which (K) was named. Lam–Leung's claim gets its attribution precision: the matching form is
Rédei–de Bruijn–Schoenberg (orthocentre §232's correction), the counting form Lam–Leung/Conway–Jones.
`M.capacity_minus_symmetry` (§216) is linked `equivalent-to` the canonical answer point, so it cannot be counted as a second
derivation. `Q.no_accident_in_characteristic_zero` names its first costume, §207's (Q).

---

## Batch 94 — 2026-10-04: the opening of the gap (2026-09-18/19) — the master equality the corpus never held, and a name collision caught by the tool

**Bound: notes.** `HANDOFF_20260920_CHAIN.md` (the index of orthocentre §183–§204), orthocentre §183, §184, §192, §198
statements, `THE_STATEMENT_20260918.md` §0, `THE_TOTAL_DEPTH_LAW_20260918.md` §3½, and NS1001 §6(c) for (E0)'s source.
~120 commits, almost all orthocentre sections already summarised by the handoffs and the proof chain.

**Banked.** `M.E0_mca_is_the_certificate_census` — `ε_mca(C, 1−ρ−a/n) = max_ℓ |Cert_a(ℓ)| / |F|` *exactly* (NS1001 §6,
2026-09-06): **the corpus had no node for the equality every census figure in it is a value of.** Provenance first written to
the note's creating commit, where the anchor does not resolve; re-pinned to `8e24121a`, where the sentence was introduced.
`M.theorem_R_rich_pencils_are_folds` (k ≤ 14(1 − |Γ|/M): the fold is the only rich pencil), linked `kin` to NS1002's
affine-branch block rigidity; `M.orthocentre_window_theorem`; `M.butterfly_subadditivity_BF` **as a REFUTED tombstone**
(T ⊂ ℤ/64 with D = 74 > 72), linked to the locator/set claim that explains why set-side butterfly inductions fail.

**A collision caught by the tool, not by a reader.** Minting the September window theorem as `M.window_theorem` was refused:
the id holds SAFETY.md's 2026-09-05 *"the Boolean phase is the pair mod 2"*. Per APPROACH rule 7 the newcomer is banked under
its own id and `K.method.two_results_are_called_the_window_theorem` records the overload — the third such name in the corpus
after "weight floor" and "N".

---

## Batch 95 — 2026-10-04: the lane files (A, C, G, I, R, S; 2026-09-20..27) — only what the plan rests on

**Bound: notes, selectively.** The six lane files total ~1.3 MB of working entries, mostly ungated, each summarised into the
image note, the master plan or a handoff that earlier batches read. Read here: Lane A's A30.1–A30.2 (Lemma U, Lemma M), Lane
C's C26.2 (the horizon lemma), and the gate record of the deconvolution handoff. ~60 commits touch the lane files.

**Banked.** `M.lemma_U_chord_products_factor_uniquely` (chord products from a deep hole factor uniquely — the multiplicative
input of the master plan, true in `Z[ζ]` by the independence of cyclotomic units, false over every finite field) linked `kin`
to Lam–Leung as **the multiplicative half of matching** and to the barrier as one of the inputs it demands;
`M.horizon_lemma_subperiod_shape` (a sub-period-shaped set is a certificate over any field iff its base is — "accidents are
events of the base" as a theorem), linked to the fold on the error side; `K.method.the_review_gate_was_right_each_time` (3/4
blocked, all correct; the ungated stretch carried the week's worst errors).

**Not banked, deliberately.** Lane entries superseded by later gated statements (most of G1–G55, A1–A48, C1–C42, R1–R24, I1–I19,
S-entries) — the gated forms are banked from the image note, the master plan and the orthocentre note. Lane G's G28 survives
only as the tombstone `M.answer_point_16385_candidate`; A25's (PA1)/(SST) are recorded through the gate claim. A per-entry pass
of the lane files would belong to the P4 dossier sweep, not to this backfill.

**Lint with `--anchors`: 0 problems** — every anchor pinned in batches 87–95 resolves in its blob.

---

## Batch 96 — 2026-10-04: the head moved again (ten Refl-4 commits) — one of batch 87's PROVED rows refuted, one normalised

**Bound: the new head.** `cbb70385` … `1ef353b8`: draft §§99–100, Lucas L17.5–L20 and the L14.2 retraction, theorems lane
Θ5.2′–Θ5.6′ and Θ10. Read from their blobs at their commits.

**A PROVED row from this backfill, refuted.** `M.wall_expansion_inequality` (batch 87, from Lucas L14.2) is **false as stated**
(`ca540d67`, after the rigidity lane — a new session, proxigap-21 — checked every configuration of the 32-gon):
`[1,5,9,13,17]` at horizon 32 has `v = 84` while the wall bound gives 92; on the wall a factor `(σ_f + σ_l)` becomes
`(σ_f − σ_i)` and the coefficient is deeper than the true cofactor. Refuted, `downstream` empty (nothing had rested on it),
successor content banked as `M.telescoping_rigidity_form` (exact, evaluated at `C`). Batch 87's log line "a certificate needs a
tie" was the payoff of the refuted node; the tie reading survives through the near-certificates and L18.5, not through it.
*Forward risk of a backfill opened on a moving head: the newest section is the least reviewed. Batch 87 banked L14.2 four hours
after it was written.*

**A constant normalised.** `M.refl4_trace_criterion` carried draft 98.3's factor-2 slip (corrected in 99.4); superseded by
`M.refl4_trace_criterion_normalised`, nonvanishing unaffected.

**Banked.** `M.ladders_are_pell_coordinates` (§100: both ladders are the Pell coordinates of `∏(√2 + y_i)`; the configuration
polynomial at the diagonal eighth roots) linked `kin` to the August odd tower's `M.pell_conic_tower` — **the Pell structure
over `Q(√2)` found twice, five weeks apart, neither citing the other**; `M.exact_fold_sheet_hadamard` (L20: sheet lifts are the
Walsh–Hadamard transform of the certificate's components, a unique dominant component certifies every lift) linked to the
September locator/set claim — the lost sheet bit becomes a transform coordinate. `Q.vanishing_patterns_of_phi7` updated:
Φ₇ computed exactly (442,514 monomials), merge rigidity proved through rank two for seven pairs, rank three open.

**Lint with `--anchors`: 0 problems.**

---

## Batch 97 — 2026-10-04: GAP BACKFILL 5 COMPLETE — the 2026-09-19 sessions, the head's last commit, and a wiring pass

**Bound: the remainder.** `HANDOFF_20260919_EVENING.md` (the index of orthocentre §51–§159), orthocentre §51 at `1bff9c04`,
and the newest head commit `c27aef4a` (theorems lane Θ11). Then a connectivity pass over everything banked in batches 87–97.

**Banked.** `M.e2_h2_nonzero_mod4` (orthocentre §51: the fold's ℤ/2-grading makes the odd part of `e_2` a product of two
centres of gravity, so `e_2, h_2 ≢ 0 mod 4` on every pair-free set, every `m`) — linked `substitutes-into` O026's Theorem A,
which needs exactly safety(2) at rung 3; `M.newton_polytope_face_lemma` (Θ11: merge rigidity fails only through an edge
direction of the certificate's Newton polytope). `K.method.two_results_are_called_theorem_A` — the fourth overloaded name met
in this backfill (horizon, window theorem, Theorem A; weight floor and N were older).

**Wiring.** The linter's isolation count stood at 123 claims / 55 formulas / 18 questions; 37 of the isolated nodes were this
backfill's. Every new question now points `about` the formula it would settle, the open statements are chained `kin` in their
costume order — `Q.fold_loses_nothing_and_step_B` (09-20) → `Q.core2` (09-27) → `Q.symmetry_conjecture_I` (09-27);
`Q.no_accident_in_characteristic_zero` → `Q.vanishing_patterns_of_phi7`; `Q.reduction_adds_nothing_K` →
`Q.accident_budget_conjecture_IV`, `Q.K3_cleanness`; `Q.star_prime_ternary_lattice` → `Q.tiv` — and every new claim points at
the question it bears on. After: **106 / 50 / 5**, all remaining isolated nodes pre-date the gap.

### The synthesis, in one list — the same mechanism under several names, now linked

| mechanism | its costumes in the corpus (date, frame) | link |
|---|---|---|
| vanishing sums at 2-power order are antipodal (Lam–Leung / Rédei–de Bruijn–Schoenberg) | 416-A even pencils (08-20); wall criterion `N_a = N_{a+h}` (09-10); Theorem O's six-sine lemma (09-18); phase-matrix integrality (09-25); reflection matching theorem (10-04) | 5 attestations on `K.combinatorics.416A_is_lam_leung`; bridge `certificate_is_a_matching` |
| its multiplicative twin | Lemma U, chord products factor uniquely (09-27) | `kin` to Lam–Leung |
| the fold as one map | power map (Aug), Graeffe, Frobenius, Lucas–Lehmer `c ↦ c² − 2` (10-04); exponents vs points (Aug); locators vs sets (09-25); sheet–Hadamard (10-04) | bridge `lucas_lehmer_fold`; `two_maps_share_the_name_fold` ↔ `fold_is_faithful_on_locators_and_lossy_on_sets` ↔ `exact_fold_sheet_hadamard` |
| the tie-free valuation `min(j + n·v₂(c_j))` | wall-pair records (09-08, superseded for a tie across octaves); slice polynomial's Newton polygon (09-11); reflection certificate, reduced (10-04) | `kin` ×2, `Q.does_reduction_cure_the_wall_pair_tie` |
| only the prime 2 has structure; `n | r−1` kills transfer | TIV, all admissible primes one element mod the prime above 2 (08-20); (K) and the unit uniformiser (09-20); the fold is Frobenius only in char 2 (10-04) | `kin` chain; `about` the FRI/SWIFFT same-condition bridge |
| a field-free proof cannot exist | E4 false over `F_97`, `F_193` (09-27); geometry silent off the symmetric strata (09-21); Galois blind to the second digit (10-04) | `kin` triangle |
| one wall, many vocabularies | `h¹ = 0` off symmetry, (Trans), (Inc), (★)/(F), (Loc), (D′₂-dom′) (09-21); (O2Z), E4, (Core₂), Conjecture I (09-25..27) | `K.alggeom.six_vocabularies_for_one_wall`; the question chain above |
| Pell structure over `Q(√2)` | the odd tower's Pell conics (08-27); the two ladders as Pell coordinates (10-04) | `kin` |
| Halász layer cake on a fourth-moment energy | moment curve, diagonal-exact, Lean-checked (07-19); Möbius step, within `10ν²` (09-20) | `kin`; the July theorem banked for the first time |
| Manin–Mumford / Tate–Voloch | effective Manin–Mumford dead generically (09-16 literature); Lang's descent = the fold, the coset written down by matching (10-04); (K) as effective Tate–Voloch (09-20); elementary effective Lang–Laurent (10-04) | `C.manin_mumford`, literature `about` extended |

**GAP BACKFILL 5 COMPLETE.** 11 batches (87–97) over the 466 commits from `7f575a03` to `c27aef4a`, walked by note from the
head. Totals moved from `{claims 406, formulas 645, questions 30, bridges 39, objects 50, concepts 149, domains 11, regimes 4}`
at batch 87's first lint to `{claims 424, formulas 676, steps 345, questions 38, bridges 42, objects 50, concepts 150, domains 12, regimes 5, literature 83, closed 76}`. Two of this backfill's own rows were corrected inside it (batch 93: the margin;
batch 96: the wall inequality) and both corrections are logged with their cause. `STATE.json` → mode incremental, watermark
`c27aef4a`.

**Addendum before closing (same batch).** Six more Refl-4 commits landed between batch 96's head and the close
(`083282bb`, `487a76b8`, `b5c164c2`, `c27aef4a`, `2f1b8a06`, `86fd3c92`), among them a fifth lane's new note
(`DRAFT_refl4_rigidity_20261004.md`, R1–R7, the session that retracted L14.2). Read and banked: the telescoping form attested from
its source (rigidity R2); the Pell coordinates attested from Lucas L21 and draft §100.6; and
`K.cyclotomic.five_point_bound_detects_horizon_roots` — the certificate never exceeds its deepest five-point degeneration except
exactly on the near-certificates, which locates their excess in the double-wall Hessian of Φ₇, the object the 2-adic and Galois
lanes reached from their own sides. Watermark moved to `86fd3c92`. During the close a concurrent commit by another session in this
worktree made `git pull` report the branch moving under the fetch; nothing was lost (HEAD equal to `origin/main`, the worktree
holding only corpus changes), and the commit was retried after verifying that.

---

## Batch 98 — 2026-10-19: GAP BACKFILL 6 opens (2026-10-04 → 2026-10-20, 977 commits); merge of banker B9 — the reflection case from Θ61 to the October-11 seed induction

**Method of this backfill.** The gap is 977 commits and ~5 MB of notes, so it was read in 18 chunks by reader agents (each wrote a digest of verified anchors, checking later sections for [X] corrections), then banked lane by lane by banker agents writing staging files that are applied through `corpuslib.mint` and the full linter with `--anchors`. Merge order follows readiness; the newest-first discipline is kept inside each lane (the digests report standing at HEAD) and across lanes by a second wave banked against the merged first wave.


**Sources.** `notes/lanes/drafts/DRAFT_refl4_theorems_20261004.md` Θ61–Θ115 (2026-10-05/06; digest RF-B), `notes/CORE2_SHAPE_PROOF_20261008.md` (2026-10-08) and `notes/MOD_FOLD_PLANE_20261011.md` M1–M29 (2026-10-11; digest MF). The corpus held this lane up to Θ11 (2026-10-04). Every provenance tuple carries an anchor, checked in its blob (`apply_staging.py --anchors`, exit 0). All nodes are `read_depth: NOTE`: the readers read the notes, and I re-read the load-bearing sections myself (Θ113.1, Θ94.3, Θ104.1, Θ115 in full, M23's picture and order-of-zero claim, the CORE2 preface). Formula area `refl4`.

**One object, two notations.** The `G` of CORE2 and MOD_FOLD is the reflection certificate `Φ = 2G''` (`O.refl_certificate`). Their `N` is `n_1`, and "level 64" is horizon 64. The check is that "11,440 seven-class sets × 128 lifts" equals the 1,464,320 configurations of `K.cyclotomic.refl4_target_is_the_point_not_the_annulus`. So everything here hangs on the existing object. No second certificate object was minted.

**Banked: 2 objects, 3 concepts, 50 formulas (4 closed on arrival), 9 claims, 2 questions, 17 steps, 8 attestations, 7 edges on existing nodes, 3 question updates.**

- *Objects.*
  - `O.refl_relation_type` is the short-relation type `T(k)` and its coset `C_T`, with the loose / rigid / charged / free vocabulary. Θ63–Θ115 reason about it throughout.
  - `O.refl_seed` (WORKING) is a configuration with more than `(N−5)/2` quarter-turn pairs and `s ≤ 3` singles. Its NOT line separates it from the framework's "newborn" and from the square class.
- *Concepts.*
  - `C.coset_witness`: Parseval on the type's coset, so one witness point or one test function decides the type.
  - `C.exact_zero_opening`: a seed is an opened exact zero, graded by its open pairs.
  - `C.chiral_layers`: `z = iy − 2iσ⁻¹`, the 2-adic digits as layers.
  - No existing concept carried any of the three. `C.hilbert_90` and `C.coinvariants` are wall-pair mechanisms with the same names.
- *Theorems lane (25 formulas).*
  - The links of Θ115's backtracked chain:
    - L1 is `M.corner_form_at_the_pell_poles` (canonical) and rests on `M.pell_coordinates_nonzero_at_odd_counts`.
    - L2 is `M.core2_is_parseval_on_the_type_coset` (canonical).
    - L3 is `M.coset_test_function_bound`.
    - L4 is `M.laurent_threshold_face_resonance` with `M.closed_face_family`, `M.f_inf_two_point_valuation` and `M.linked_pair_reduces_to_f_inf`.
    - L5 is `M.chiral_expansion_of_the_certificate`, `M.corner_form_second_digit` and `M.tropical_valuation_conjecture` (CONJ).
    - L6 is `M.square_obstruction_perfect_square_norm`, `M.certificate_lagrange_identity` and `M.accident_forces_totally_nonpositive_norm`.
  - The closing mechanisms are `M.uncharged_top_harmonic`, `M.blocking_edges_are_deep_relations`, `M.hole_sum_elementary_function` and `M.pure_level4_hole_sum_valuation`.
  - The spectral line is `M.spectral_certificate` and `M.spectral_scale_criterion`; `M.pell_ladder_transfer_matrix` is the ladder in matrix form.
  - The rest: `M.odd_rung_stone`, `M.diagonal_certificate_at_the_hole`, `M.two_adic_gap_no_almost_accidents` and `M.mod4_collision_criterion_primitive`.
- *CORE2 and MOD_FOLD (25 formulas).*
  - The universal equation is `M.core2_resultant_form`. It is attested also from Θ104.1(ii), the same resultant over Q instead of Q(i).
  - The fold plane: `M.hole_norm_is_the_floor`, `M.certificate_is_an_imaginary_part`, `M.antipodal_pair_is_a_shear`.
  - The binary floor: `M.committee_parity_law`, `M.tile_tree_adder`, `M.lucas_divisibility_angle_rule` (MEASURED), `M.fold_basis_depth_frame`.
  - Where a lift acts: `M.byte_field_alignment`, `M.odd_part_lemma`, `M.lift_change_lemma` (MEASURED, because its proof uses one step that review M23 marks `[T]`).
  - The seed induction:
    - `M.seed_order_of_zero`, `M.open_pair_decomposition`, `M.octave_dilation_on_classes`, `M.frobenius_lift_octave_law`, `M.complementary_corners_identity`.
    - `M.mixed_term_depth` and `M.twist_free_transfer` (both MEASURED).
    - `M.W_star_seed_cap` and `M.lift_part_order_bound` (both CONJ with evidence).
  - FRI: `M.two_fold_erasable_error_sets`.
- *Questions.*
  - `Q.deep_face_forms_nonvanish` is the single missing theorem Θ115 names. It asks for nonvanishing of `F_1` (even counts) and `F_∞` (≥ 3 points) at the torsion points produced by symmetric faces. The first case is `F_∞` at three points, where the leading digit cancels universally.
  - `Q.seed_excess_bound` is the MOD_FOLD lane's one missing statement, (ET) / (W*).
- *Claims (9, one per section group).*
  - `K.cyclotomic.core2_is_proved_on_five_infinite_classes`: relation-free, loose pair / free coordinate, uncharged, five points, pure hole sums.
  - `K.cyclotomic.refl4_residue_is_one_statement_with_three_faces` (DERIV).
  - `K.cyclotomic.soft_routes_to_core2_are_closed`: uncertainty principle, compactness, "at infinity".
  - `K.coding.prize_prime_accidents_need_a_fraction_bound`.
  - `K.cyclotomic.the_circle_alone_cannot_prove_core2`.
  - `K.cyclotomic.level64_accidents_are_binary_rules`.
  - `K.cyclotomic.fold_plane_halves_cannot_be_bounded_separately`.
  - `K.cyclotomic.square_class_cancellation_is_not_torsion_approximation`.
  - `K.cyclotomic.seeds_must_be_bounded_at_their_birth_level`.

**Updated rather than duplicated** (Θ115 is the lane's endpoint, as the brief asked). Each update appends a dated STATUS to `settled_by`:
- `Q.core2` gets 2026-10-06 (chain L1–L3, the five closed classes, the residue, the missing theorem) and 2026-10-11 (the seed route, open as `Q.seed_excess_bound`). It also gains `about` edges to the L1/L2/L4 formulas and a `kin` edge to the new question.
- `Q.vanishing_patterns_of_phi7`: loose and free-coordinate patterns are degenerate; uncharged types never vanish; a linked pair reduces to `F_∞` of `n_1 − 2` points; the residue is the new question.
- `Q.refl4_trace_never_vanishes` gets CONTEXT. Traces of `Φ` itself vanish by τ-oddness. The odd power traces of the rapidity form a family of sufficient criteria beside the one integer that question asks about.

**Attested, not minted (restatements found by the confrontation).**

| existing node | restated at |
|---|---|
| `M.newton_polytope_face_lemma` | Θ76.1 (edge criterion; in_w commutes with restriction) |
| `M.core2_torsion_coset_form` | Θ67.1 (Pontryagin dictionary) |
| `M.exact_fold_sheet_hadamard` | Θ69.3 (parent recursion), Θ94.1 (Hadamard siblings) |
| `M.certificate_norm_times_trace` | Θ76.3 (Lorentzian rapidity form `ψ_0(θ + π/2) ≠ −ψ_0(θ)`) |
| `M.graeffe` | Θ104.1(iii) ("Graeffe is Pell") |
| `M.five_pair_factorisation` | CORE2 step 2.3, Θ68 (five-point law `v = 20 + n + E(S)`) |
| `K.cyclotomic.two_is_the_only_prime_with_structure` | Θ84.2 (no odd prime and no first 2-adic layer can decide) |
| `K.cyclotomic.content_bound_is_core2_not_a_step` | Θ81.1 (a uniform `v_2(Q_k)` bound is (Core₂)) |

**Closed on arrival (tombstones; no pre-existing node is closed).**
- `M.mod4_collision_criterion_for_phi` is SUPERSEDED by `…_primitive` (Θ81.3, `373152ee`). It is empty for `Φ = 2G''`. It is kept because the mistake of using `Φ` where `G''` belongs is the kind that gets re-derived.
- `M.lift_part_cap_grows_with_pairs` is SUPERSEDED by `M.lift_part_order_bound` (M23, `61f059c7`).
- `M.hidden_excess_half_turn_per_fold` is REFUTED by framework §194 (marker written in M24 at `6a656985`); its successor is `M.twist_free_transfer`.
- `M.naive_tie_lemma` is REFUTED by M27 (`863cb0bc`): 684 of 3,850 and 228 of 2,428 ties fail.
- Every other in-chunk `[X]` is banked only in its surviving form, with the retraction noted in that form's `holds_when`. These are:
  - MOD_FOLD: M2 "(iii) small"; M3 "v₂ = log₂(n/8)"; M5 "every tower reaches 3n/4"; M6 newborn; M11 "the cross term is a carry"; M12 "skeleton cut by the second digit"; M13 Galois invariance of relative digits; M14 the Walsh identification; M20's two readings; M21 zero-pair padding; M22 "e ↦ 2e"; M25 "every deep lift is an O–M tie" and per-seed ε_D ≤ 0; M27 (H) for three pairs.
  - CORE2: "accidents are ×5 twins".

**Confrontations that changed a decision.**
1. *Dropped as a restatement.* The antipodal merge rule `Φ(R, σ, −σ) = −c²Φ_{n_1−2}(R)` has no node of its own. It appears only inside step texts and the telescoping form. I banked it once, as `M.antipodal_pair_is_a_shear`, which is MOD_FOLD M3's form. That form adds content: the anti-certificate feels the shear even though the certificate does not. I attached CORE2 39.1 and Θ85.1(b) as provenance, instead of minting three costumes.
2. *Two results share the letter Ψ.* The corner form `Ψ(v, v')` of Θ113 is not the deck-average `Ψ = −½Tr(C*)` of `M.certificate_norm_times_trace`. Both write `G` as a Pell factor times a residual. The two are linked `kin` with a fence, and the corner form's `holds_when` says NOT. A `K.method.two_results_are_called_psi` claim seemed unnecessary because both nodes now say it; the coordinator may want one.
3. *A sign convention.* Θ110–Θ113 use `∏(ω + y_j) = b + ωa`, opposite in `b` to Θ0's `∏(Y − y_i) = Ya + b`. This is recorded in the corner form's `holds_when`. Nothing in the corpus contradicts it.
4. *The circle-only claim against the archimedean proofs.* CORE2 1.6 says no smooth-circle argument alone can prove (Core₂). The theorems lane closes classes by archimedean witnesses (Θ63, Θ75, Θ77). These do not contradict each other: Θ's witnesses use the relation lattice of `k`, which is the grid's arithmetic, through Parseval on the coset. The fence is written on the `kin` edge between the two claims.
5. *The square class against Laurent.* M2's negative (square-class cancellation is not torsion approximation) is compatible with Θ85.4's Laurent route, which concerns exact torsion cosets of exact zeros. M2 is about the depth of non-zeros. Linked `kin` with a fence.
6. *Generalisation, not a duplicate.* MOD_FOLD M20 restates FOLD_CALCULUS §II and the framework's §105 claim 1. `M.fold_basis_depth_frame` is the general fact `v(X) = min_k(k + n·v₂(s_k))` for any `X ∈ ℤ[ζ_{2n}]`. It `generalizes` the existing `M.horizon_valuation_reduced`, which is that fact applied to one element.

**The same mechanism under several names (new links).**

| mechanism | costumes (date, frame) | link |
|---|---|---|
| min-plus valuation with parity ties | wall-pair merge tree (`M.merge_rule_min_plus_parity`, Sept); five-point committees' parity law (CORE2, 10-08); tile-tree adder (M11, 10-11); tropical conjecture (Θ103, 10-06) | `kin` ×3, `substitutes-into`, a step |
| the fold's carry is the −2 of `2cos 2θ = (2cos θ)² − 2` | Lucas–Lehmer fold law mod 4 (10-04); Frobenius-lift octave law `δη = −1` (M25, 10-11) | `kin` with fence |
| Pell coordinates | ladders (10-04); secant at the hole (M1); ω-deformation, the spectral certificate (Θ106); transfer matrix (Θ114); exact valuations at odd counts (Θ94.3) | 4 × `refines` on `M.ladders_are_pell_coordinates` |
| the certificate lies in the τ-odd eigenline | horizon field `G'' = 2cos(2π/n)Z` (10-04); `G = A − σA = 2R₂(A)` (M8); `Φ ∈ ζ²K_0` (Θ83.1, Θ104.2) | `kin` ×2 |
| v ≡ 4 mod 8 | conjugation in the horizon field (10-04); term by term in the byte field (M21) | `kin` |
| one resultant | `Res_z(g_K, z^{n/2} − i)` (CORE2); `Res_t(P_k, t^n + 1)` (Θ104.1(ii)) | one node, two attestations |
| Laurent / Manin–Mumford | effective bound dead (literature, 09-16); the structured route survives (10-04); its threshold `2C(n_1)` made explicit (Θ85.4) | `refines`, `kin` ×2 |
| bad challenges | gcd of batched pencils (chain); FRI fold per merged class (M29) | `kin` |

**Steps** (17, each with its concept). The chain links are stone → Parseval → test function / uncharged; face lemma + dichotomy → Laurent face resonance; face family → `F_∞` bases and the linked pair; Pell coordinates + odd-count valuations → corner form → second digit (`C.chiral_layers`); elementary hole-sum function → `v(H_2) = 2n`; spectral certificate → scale criterion; Lagrange → square obstruction (`C.deck_descent`). The seed chain is shear → order of zero → open pairs → complementary corners (`C.exact_zero_opening`), plus five-point law → committee parity, imaginary part → Frobenius octave law (`C.frobenius`, `C.witt_cocycle`), and odd-part lemma → lift-change lemma.

**Left out, with reasons.**
- The concentration theorem Θ61–62 is `[P]` but covers only the relation-free regime that Θ63 already closes; Θ62.5 says so itself. It is weak.
- The QFT dictionary Θ73, the GWS mean-field Θ76.2 and the sampling/crystal framings Θ91–92 are framing. Θ92's exact half sits in the soft-routes claim.
- The `μ_8`-supported witness chain Θ65 is an obligation Θ115 does not use.
- Not banked from Θ: the FFT dictionary Θ80; Gauss sums and Stickelberger Θ98; Gauss periods Θ100; the rung recursion Θ78; the four-hole centre series Θ71–72.
- Not banked from CORE2: the exterior-jet merge; (R′) and the swap law (`[C]`/`[T]` on scratch scripts not in the repository, superseded in method by the seed programme); the Lucas rule for stacked twins.
- Not banked from MOD_FOLD: the tile dictionary, binary trigonometry, the hooks / Cauchy–Schwarz defect and the tier law of M1–M10; the per-family lift tables M13, M18, M19, M22 (they are the evidence of `K.cyclotomic.level64_accidents_are_binary_rules`); the orbit frame M21.4.
- The open questions of Θ74.4 (`Q(T)` is a dimension), Θ79.4 (an exact merge for charged relations) and Θ94.4 / Θ106.4 (`(Core_a)` for `a ≥ 3`) are mentioned in `holds_when` fields but not minted as questions. They are side conjectures with no later work.

**Quarantine.** None. Nothing in these notes contradicts a live node.

**For the parallel bankers (same lane) — links to make.**
- **B8** (DISCUSSION_core_readings, Θ12–Θ60):
  - If you mint the antipodal merge rule (Θ41), attest it onto `M.antipodal_pair_is_a_shear` or edge it `specializes`. The shear node already carries the merge-rule form in its `holds_when`.
  - If you mint the five-point law (Θ49.4), note that `M.five_pair_factorisation` was attested from Θ68 and CORE2 here.
  - If you mint the Pascal / no-tie expansion (Θ50.2), it is `kin` to `M.fold_basis_depth_frame`.
  - The Pell blocks (Θ57), the shadow (Θ33) and deep-pair rigidity (Θ52) are what `M.chiral_expansion_of_the_certificate`, `M.pell_coordinates_nonzero_at_odd_counts` and `M.tropical_valuation_conjecture` cite.
  - DISCUSSION §11.4 rechecks `M.diagonal_certificate_at_the_hole`. §12 and §13 cite Θ110–Θ115 and the Pell-pole sign convention.
- **B7** (KUMMER_TRACE_POINT_FORM): its ~line 5204 proves "the inequality of (W*) of §178" on the class of covered kinks. Link it `about` / `refines` to `M.W_star_seed_cap` and `Q.seed_excess_bound`.
- Minted ids, for linking: `O.refl_relation_type`, `O.refl_seed`, `C.coset_witness`, `C.exact_zero_opening`, `C.chiral_layers`, `Q.deep_face_forms_nonvanish`, `Q.seed_excess_bound`, `M.corner_form_at_the_pell_poles`, `M.core2_is_parseval_on_the_type_coset`, `M.closed_face_family`, `M.tropical_valuation_conjecture`, `M.W_star_seed_cap`, `M.open_pair_decomposition`, `M.antipodal_pair_is_a_shear`, `M.fold_basis_depth_frame`.

**What the chunk says is open.**
- *Theorems lane.* One statement read three ways, (α) / (β) / (γ), with the identity only `[D]`. Its missing theorem is `Q.deep_face_forms_nonvanish`, first at `F_∞^{(3)}`. Below the Laurent and Hadamard thresholds `max(2C(n_1), 4M(n_1))` the horizons are finitely many per `n_1`, but `C(n_1)` is not computed.
- *MOD_FOLD.*
  - (ET) / (W*), with two-pair (W*) down to one `F_2` cell and (T194²).
  - The generating rule of the lift-part cascades at every level.
  - Uniformity in N: (W*) weakens as about log₂N folds accumulate.
- **The prize is not proved** (every section says so).

**For the coordinator.**
1. Θ87, Θ89, Θ97 and Θ99 work at horizons 2^27–2^32 over 31- and 64-bit fields (Koala Bear, Baby Bear, Goldilocks). The note says it lacks the prize statement's exact quantifier. `K.coding.prize_prime_accidents_need_a_fraction_bound` is fenced to those fields in `precise`. My own reading, not banked: at the deployed answer point (BLS12-381, n = 2^20) one has `2n ≪ √p`. The Weil saving `(√p/m)^{n_1}` it describes would then not apply there.
2. There are 50 formulas, above the brief's rough 15–40. That is two digests with 245 entries. I merged where entries were one identity (Θ63 + Θ75.2, Θ110 + Θ113, Θ106 + Θ107, M2 + M8, M20 + M28, M24 + M25). The remaining splits each have their own `holds_when`.
3. `M.lift_change_lemma` is banked MEASURED, not PROVED. Its proof is `[P]` only given the framework's §114 step 2, which the M23 review downgrades to `[T]`. Upgrade it if a later note proves that step.

---

## Batch 99 — 2026-10-19: gap backfill 6, merge of banker B5 — the framework note §§66–134 (2026-10-10/11)

**Reconciled at merge (coordinator).** B5 was staged before batch 98 landed, so two of its nodes met B9's: (1) the antipodal merge rule — B5's `M.antipodal_merge_rule` (five sources from the refl4 draft 7.5 on) is kept as the identity, and B9's `M.antipodal_pair_is_a_shear` now `refines` it (same identity, `h = 2 − η² = −c`; the shear form adds the anti-certificate); (2) B5's object `O.seed` (the lift/newborn/dilation/seed labels of the induction over octaves) is renamed `O.octave_class` and linked `kin` to B9's `O.refl_seed`, so the name *seed* denotes one object.


Source: `notes/RADIX2_DFT_FRAMEWORK_20261009.md` lines 2929–5844 (commits `6fb8628f` … `9960beea`), with a peer session merged
into §§71, 74, 79, 94–95, 105–112, 114–125, 127, 130. Every PROVED node was read at its section in the note (§§66, 71, 105, 110, 114,
116, 127, 132 read in full here; the rest at the reader's verified anchors). All provenance tuples resolve (`--anchors` clean), and
a planted bad anchor was caught, so the check is live. Builder: `SCRATCH/work_B5/build.py`. Formula area `framework`.

**What this chunk is.** The framework's frame for the October reflection certificate `G` (the refl4 lanes' `G''`, with
`G = 2G''` up to a unit, so `v(G) = v(G'') + n`). It proves the arithmetic of the depth — the 4·odd law, the square-class
dichotomy — and then measures the depth's structure until the open part has a name: the excess over the floor `4N + n + E_min` is
a class-set **skeleton** plus a **unit part**, configurations with at most one quarter-turn pair are settled, and what is left is two
lemmas about **seeds**. In parallel it proves the exact zeros (the merge rule again) and shows that archimedean size gives a
linear depth bound for free and can never give the constant.

**Banked (minted).** 3 objects, 1 concept, 35 formulas, 6 claims, 1 question, 2 literature records, 7 steps.

- *Square classes* — `M.conjugation_reads_valuation_parity` → `M.four_odd_law` → (with `M.boundary_lemma_real_units`)
  `M.square_class_dichotomy`; `M.no_small_rotations`; `M.squaring_carry_one_turn`; `M.doubled_angle_excess` (the excess over the
  tie is the number of digits beyond a turn in which the two 2-adic Pell angles agree). All PROVED on the page, three steps.
- *Fold-plane dictionary, exact parts only* — `M.pell_fold_is_a_norm`, `M.imaginary_alphabet_turn_expansion`,
  `M.chiral_point_one_click` (the tick/click/turn vocabulary every later section uses), `M.chord_two_trees`.
- *Committee sum and skeleton* — `M.cauchy_binet_moment_determinant` (with the Gram norm form), `M.depth_relation_determinant`,
  `M.vandermonde_sum_law`, `M.skeleton_is_a_tree_shape_invariant`, `M.maximal_skeleton_dilation_law`, `M.byte_law` (with the
  floor law), `M.energy_is_the_multiplicity_of_one`, `M.parity_polynomial_fourth_power`.
- *Inheritance* — `M.octave_rule` (MEASURED; carries the §73/§130 negatives: no polynomial `R`, no element identity — the rule is
  2-adic only), `M.dilation_identity`, `M.odd_part_two_turns`, `M.five_point_odd_part_lemma` (PROVED, step from
  `M.five_pair_factorisation`), `M.hole_square_identity`, `M.one_pair_newborn_excess`, `M.lift_cube_spread`.
- *Zeros* — `M.antipodal_merge_rule`, `M.death_criterion` (vanishing direction proved, converse measured; coincidences are not
  zeros).
- *Census* — `M.level64_seven_point_excess_census`: 1,464,320 certificates, all nonzero, maximum 112 only on one orbit.
- *Open, as CONJ formulas* — `M.lemma_S_skeleton_bound` (seven points), `M.lemma_U_unit_bound` (scope narrowed to `N ≤ 9`).
- *Bounds* — `M.max_modulus_depth_bound` (PROVED), `M.shear_carries_the_prime_three` (MEASURED).
- Objects: `O.depth_excess`, `O.vandermonde_skeleton`, `O.octave_class` (each with a NOT line). Concept: `C.induction_over_octaves`.
- Claims: `K.cyclotomic.the_content_bound_exceptions_are_the_steep_violators`,
  `K.cyclotomic.archimedean_size_bounds_the_depth_only_linearly`, `K.cyclotomic.the_depth_bound_reduces_to_seeds`,
  `K.padic.committee_cancellation_is_a_whole_tree_phenomenon` (MEASURED, three harnesses against named nulls),
  `K.method.two_results_are_called_excess`, `K.method.two_results_are_called_skeleton`.
- Question: `Q.refl_depth_bound`, with its costumes listed in `asks` and edges to S, U, the angle form, the dichotomy, the max-modulus
  bound and the 2n − 16 tombstone. Literature: `L.aliev_smyth_torsion_coset_count` (PARTIAL), `L.davis_webb_pascal_mod4` (FOUND).

**Tombstones (minted REFUTED, both likely to be re-derived).** `M.content_bound_one_turn_above_floor`: killed by `8d6fb149`
(§131: fails on 18 Galois orbits of two-pair seeds at level 128, excess up to n + 16). `M.excess_bound_2n_minus_16_every_N`:
killed by `015e443b` (o026qn: 184 at (64, 11), 344 at (128, 27)). Both killing commits are in B4's range. B4 should **link to
these ids, not re-mint them**. The intra-chunk retractions (§65 Hensel at m = e, §72/73 polynomial R, §79 tier gap, §89
hole concentration, §111 lift threshold, §119 `G_∅ = −G_{x′y′}`, §126 coincidences and the Laurent level, §130 norm explanation)
are carried in the holds_when of the surviving node, or in the negative claim. None got its own tombstone, because none was cited
outside the note.

**Attested (six).** `K.cyclotomic.refl4_target_is_the_point_not_the_annulus` ← §115, the third independent code path for (Core₂)
at horizon 64. `M.horizon_valuation_reduced` ← §105: `v(G) = n·m + j*` is Theorem C. `M.certificate_in_horizon_field` ← §128:
`v_p(Norm G) ∈ 8Z`, the byte equals `[K:L]`. `K.cyclotomic.content_bound_is_core2_not_a_step` ← §127: the same product-formula
bound. `K.cyclotomic.reflection_manin_mumford_route_is_the_structured_one` ← §126: the Laurent level is not effective.
`K.cyclotomic.two_is_the_only_prime_with_structure` ← §128: accidents at the prize primes are fair darts.

**Updated.** `Q.core2` and `Q.vanishing_patterns_of_phi7` got STATUS appends (second census; the multiset zeros; float coset
check). Edge `M.telescoping_rigidity_form —uses→ M.antipodal_merge_rule`.

**Closed.** No pre-existing node: nothing in the chunk overturns a LIVE corpus node.

**Confrontations that changed a decision.**
1. *The 1,024 (reader: "very likely the same, not checked").* This is now verified at source and banked as a claim, not a fence.
   - The refl4 examples `[−63,−59,−55,−47,−31,−27,49]` and `[−63,−59,−55,−31,−27,−15,17]` reduce mod 64 to the class set
     `(1,5,9,17,33,37,49)`.
   - The refl4 fold `{1,17,33,49}+(5,37)+9` is that class set.
   - Both lanes select half the lifts by the parity of the four lift bits of the square (`rel(A) ⊕ rel(B)`).
   - The rigidity lane's valuations on all 128 lifts (164 for the 64 lifts with `v = w_0`, 196..228 for the rest, o026ga) are the
     framework's 228 and 260..292 (o026iz) minus `n = 64`.

   Result: one birth-level orientation tie, seen against two different inequalities.
2. *Merge rule.* The corpus has no standalone node for `G_N(…, x, −x, …) = −c² G_{N−2}`. It lives inside
   `M.telescoping_rigidity_form`, and the matching theorem and the coset form use it. The framework's §116 is the same identity,
   proved by the same Pell-matrix argument (`(J − η)(J + η) = 2 − η² = −c`). The decision was to mint `M.antipodal_merge_rule`
   once, with the refl4 draft 7.5 (2026-10-03), Lucas L3.1, rigidity R0 and framework §116 as provenance. Minting it as a
   framework node would have duplicated it. Its holds_when carries `NOT M.merge_rule_min_plus_parity`, because "merge rule" is a
   second overloaded name.
3. *The 4·odd law versus `M.certificate_in_horizon_field`.* It is the same congruence `v ≡ 4 mod 8`, reached by an independent
   route: conjugation's eigenvalue against the τ-eigenline over the horizon field. It is minted, because it adds
   `v = n + 4v_K(T)` and the tie parity, and linked `kin` with a fence, so `independence()` can see two routes.
4. *The content bound versus `K.cyclotomic.content_bound_is_core2_not_a_step`.* These are different statements about the same
   content. The refl4 claim is that a uniform bound is equivalent to (Core₂). The framework's is the specific bound
   `m ≤ ⌊floor/n⌋ + 1`, which is refuted. The tombstone carries a NOT pointing at the refl4 claim.
5. *(U).* The reader recorded it as later partly retracted. It is banked LIVE CONJ with `holds_when` "N ≤ 9 only", citing the
   `015e443b` text "Link (U) as stated … holds for N ≤ 9 only". The N-uniform consequence 2n − 16 is the tombstone.
6. *Lighthouse identity.* It is not minted separately. Its valuation form is the octave rule, and its element form is the closed
   route (no polynomial R, §73), so both live in `M.octave_rule`.

**The same mechanism under several names (cross-frame links made in this batch).**

| mechanism | costumes | link |
|---|---|---|
| antipodal pair factors out (merge rule) | refl4 7.5 (10-03), Lucas L3.1, rigidity R0/R2, theorems Θ26.4 (10-04); framework §116 "antipodal factorisation" (10-10); §132 death criterion | one node `M.antipodal_merge_rule`, 5 provenance tuples; `kin` → coset form, five-pair law; telescoping `uses` it |
| `v ≡ 4 mod 8` | horizon-field eigenline (refl4 L12, 10-04); conjugation parity (framework §66, 10-10); §113 "half-byte marker" | `kin` with fence; byte law `kin` |
| the level-64 exceptional fold | (Steep) violators (Galois lane, 10-04); five-point-bound failures (rigidity R5); content-bound exceptions / orientation ties (framework §§109–115) | claim `the_content_bound_exceptions_are_the_steep_violators`; attestation |
| product formula + archimedean size | content bound ⇔ (Core₂) (refl4 97.5, 10-04); maximum modulus (framework §127); "no archimedean bound reaches floor + c" (§77) | attest + claim `archimedean_size_bounds_the_depth_only_linearly` |
| Theorem C, `v = n·content + position` | `M.horizon_valuation_reduced` (Lucas L11); framework §105 odometer | attestation |
| accident exponents in bytes of 8 | `[K:L] = 8` (refl4 L12.3); dihedral orbit `{±1 + 32j}` (framework §128) | attestation |
| a flip costs one octave/turn | Blaschke factor (wall pairs, Sept); odd part two turns deep (framework §112) | `kin` |
| sign-choice Walsh–Hadamard decomposition | sheet lifts (Lucas L20); orientations of a quarter-turn pair (framework §117) | `kin` |
| ruler mass `Σ 2^{v₂}` | determinant theorem (engine); multiplicity of `x = 1` in F₂[x] (framework §105) | `kin` |
| odd-prime accidents have no structure | true by counting (refl4); fair darts at p ≡ 1 mod 128 (§128); the one structured case comes from the shear 2(N − 1) (§134) | attestation + `kin` |

**Naming hazards recorded.**
- *excess* has four meanings, recorded in `K.method.two_results_are_called_excess` and in the NOT line of `O.depth_excess`. Within
  the framework note itself, §§57–77 measure it over the tie and §98 onwards over the floor; the nodes say which.
- *skeleton* has three meanings, recorded in `K.method.two_results_are_called_skeleton`.
- *lift* is overloaded inside the note: a configuration admissible one level down, and a lift bit. This is recorded in the NOT
  line of `O.octave_class`.
- *merge rule* is recorded in the holds_when of `M.antipodal_merge_rule`.

**Contradictions.** None with the corpus. The reader's caveat (the framework's "excess" is not `O.Exc`) is honoured by the object
NOT line.

**Quarantined.** Nothing.

**Not banked: dictionary or framing with no downstream use in the chunk.** Logged here so the next reader knows it was seen:
- the glued tan/cot wave and its Fourier series, Weierstrass and second glue, Mercator, the zeta-series area and the 2-adic
  zeta/Bernoulli face, Dirichlet/Leopoldt in the fold plane;
- the Weil index (classical Gauss sum mod 2^m) and the reciprocity bridge;
- `√p` tangent products, tangent numbers mod 2, helix/ruler periodicities, the substitution matrices, the FFT windings, the
  half-turn deviation;
- fractional binomial rows, invariant factors (0,a,a,b,b) and even blocks, the sandwich, the pair-sum ceiling;
- the gradient-mirror closed form, content events, the carry at the maximum (folded into S), the tie chain (folded into U);
- the prize-prime menu and the "one accident costs p⁸" numbers, and the tail-thins-by-four statistic.

Three named targets are framings and were not minted as questions: effective 2-adic Leopoldt for the committee units, the
Weil-representation S-element, and RH as "bounded cancellation". They are [D]/[C] with nothing settling them.

**What the chunk says is open.** `Q.refl_depth_bound` has two parts:
- (S) for seven-point seeds: measured with 16 to spare at level 128, multi-order at equality;
- a linear unit bound for seeds, uniform in N. (U) as stated holds only for N ≤ 9; this part is open beyond that.

Nonvanishing itself (`Q.core2`) remains unconditional only through the level-64 and level-128 censuses. A linear depth bound is
free once `G ≠ 0`.

**Ids minted (for B2/B3/B4 and B7–B9 to link, not re-mint):**
- O.depth_excess, O.vandermonde_skeleton, O.seed
- C.induction_over_octaves
- M.conjugation_reads_valuation_parity, M.four_odd_law, M.boundary_lemma_real_units, M.square_class_dichotomy,
  M.squaring_carry_one_turn, M.doubled_angle_excess, M.no_small_rotations
- M.pell_fold_is_a_norm, M.imaginary_alphabet_turn_expansion, M.chiral_point_one_click, M.chord_two_trees
- M.cauchy_binet_moment_determinant, M.depth_relation_determinant, M.vandermonde_sum_law,
  M.skeleton_is_a_tree_shape_invariant, M.maximal_skeleton_dilation_law, M.byte_law, M.energy_is_the_multiplicity_of_one,
  M.parity_polynomial_fourth_power
- M.octave_rule, M.dilation_identity, M.odd_part_two_turns, M.five_point_odd_part_lemma, M.hole_square_identity,
  M.one_pair_newborn_excess, M.lift_cube_spread
- M.antipodal_merge_rule, M.death_criterion, M.level64_seven_point_excess_census
- M.content_bound_one_turn_above_floor (REFUTED), M.lemma_S_skeleton_bound, M.lemma_U_unit_bound,
  M.excess_bound_2n_minus_16_every_N (REFUTED)
- M.max_modulus_depth_bound, M.shear_carries_the_prime_three
- K.cyclotomic.the_content_bound_exceptions_are_the_steep_violators, K.cyclotomic.archimedean_size_bounds_the_depth_only_linearly,
  K.cyclotomic.the_depth_bound_reduces_to_seeds, K.padic.committee_cancellation_is_a_whole_tree_phenomenon,
  K.method.two_results_are_called_excess, K.method.two_results_are_called_skeleton
- Q.refl_depth_bound
- L.aliev_smyth_torsion_coset_count, L.davis_webb_pascal_mod4

Pointers for B4, which covers §§131, 135–249:
- §131's census should attest `M.lemma_S_skeleton_bound` and `M.maximal_skeleton_dilation_law`, and close nothing new: the
  content bound is already a tombstone here.
- §§154–159 make `M.vandermonde_sum_law` and `M.dilation_identity` theorems in the carry-free model. A `derives-from` step plus
  a status note is what they need, not new ids.
- §194 is the mechanism of `M.octave_rule`.
- o026qn is the source of the two refutations above, and U_lin is the surviving form of `M.lemma_U_unit_bound`.

The prize is not proved.

---

## Batch 100 — 2026-10-19: gap backfill 6, merge of banker B2 — the spine: framework §§349–402, the closing-proof assembly, STATE checkpoints 11–13 (2026-10-17/18)


Source: `notes/RADIX2_DFT_FRAMEWORK_20261009.md` lines 15747–end (commits `1923a734` … `3adc739a`), `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`
(`c845895d` and its five amendments `ea5b67cd`, `ef9ec3a3`, `dd32927a`, `2f7fe175`, `3bbc37fd`, `d60b611b`, `3adc739a`), and `STATE.md`
checkpoints 11–13. Digest `SCRATCH/digests/RX-H.md` (92 entries, every anchor re-verified against its blob). I read the closing-proof
assembly in full, and these framework sections at source: §351, §357, §358, §368, §385–386 (full text), the headings of §389, §392, §394
and §397–402, the body of §400, and the summary of §401. Everything else was banked at the reader's verified anchors. All
provenance tuples resolve: the dry run with `--anchors` is clean, with no REPORT and no LINT line. Builder: `SCRATCH/b2work/build_b2.py`.
Formula areas: `closing` for the (RB), peeling and cap material, and `framework` for the rest.

**What this chunk is.** This is the program's current reference frame (Gate 2). The **attack half is closed at BLS12-381**: rung
8192 is attacked by the two-term line's 3^82 ternary certificates, which are distinct modulo r by the finished (★′) enumeration.
The **safety half** reduces, by proved links, to one statement **(RB)**: at most 2^126.62 non-clique bad parameters on every line
over F_r at rung 8193. (RB) splits into three lemmas:
- (L1) structure, over any field;
- (L2) Step B, in characteristic 0;
- (L3) the field lemma at r.

Each lemma is proved on sub-classes and open in general. The margin at the answer point is about 1.74 bits. The framework part
supplies the pieces:
- *per-prime tools*: the norm bound, and the conjugacy lever, which reaches one line beyond Johnson and nothing extremal;
- *exact-half tools*: the first-turn shell and octave laws, the unit law, the odd Lucas lemma, the pairing lemma for the *model*
  minor, the true minor's special subtori, and the virtual-pairing descent;
- *the interleaved-code reading of the answer rung*: confinement, the clique layer C(128,63), level 256 at **rung three** with two
  minors, and the fold telescope down to one square-root lemma **(SR)**;
- *the census-bearing layer*: support form, conic peeling, the tangency dichotomy, the pointed base, and the pencil-free cap. The
  linear-type twisted layer is at most 9.69 C_1, so the census is at most 2^126.68 against 2^126.857 at BLS12-381, with every
  finite check at r done.

The BN254 attack candidate is recorded as a question, not a claim.

**Banked (minted).** 2 objects, 2 concepts, 43 formulas (39 LIVE, 4 tombstones), 9 claims, 4 questions, 12 steps, 1 quarantine item.

- *Per-prime.*
  - `M.level128_prime_ideal_lambda1`: the named-field values. λ₁ ≥ 15.59 at BN254 and 15.80 at BLS12-381, against √7 at BabyBear
    and Goldilocks. Weight thresholds 255, 15 and 3; at most 29 places for the level-256 minor. It `specializes`
    `M.transfer_mass_floor`, and its evidence includes o026sz and the 1,147-prime spectroscopy.
  - `M.conjugacy_lever_coordinate_line`: a_cert = 39,282 at BN254 and 39,088 at BLS12-381. It `derives-from` `M.transfer_mass_floor`.
  - `M.almost_all_primes_is_per_pencil_at_level_256`.
  - `M.second_moment_accident_bound`.
  - `M.accident_polynomial_coefficient_criterion`.
- *Attack side.*
  - `M.star_prime_distinctness_at_bls12_381` (closing; PROVED by exact enumeration, with an evidence record citing o026tx).
  - `M.free_row_pencil_closed_form`.
  - `M.free_row_pencil_distinct_ratios` (the pencil-counting theorem, p > 2^249).
  - `M.answer_point_in_stark_terms` (DERIV).
  - `M.extension_field_elias_threshold`.
- *Exact half.*
  - `M.richness_theorem_symmetric_functions` and `M.one_point_family_matrix_pencil`.
  - `M.first_turn_shell_law` and `M.first_turn_octave_law`.
  - `M.second_turn_sheet_formula`, `M.bezoutian_pairing_minor`, `M.exact_half_histogram_balance` and `M.tuned_pencil_ratio_collapse`.
  - `M.first_turn_unit_law_model_minor`, `M.odd_lucas_lemma`, `M.pairing_lemma_model_minor` and `M.first_turn_minor_quadratic_in_T1`.
  - `M.true_minor_special_subtori` and `M.virtual_pairing_descent`.
- *Interleaving and the answer rung.*
  - `M.frobenius_shift_on_kummer_fibre`, `M.shift_operator_kernel_bound` and `M.shift_window_certifies_no_coset_union`.
  - `M.confinement_lemma_interleaved`, `M.clique_layer_count` (closing) and `M.answer_rung_level_ladder`.
  - `M.fold_telescope_distinct_ratios` and `M.sr_measured_in_the_level256_model` (MEASURED: o026tu and o026tw, with nulls).
- *Census layer (closing).*
  - `M.layer_one_piercing_is_support`, `M.twisted_weight_of_a_product_coset` and `M.conic_peeling_two_completions`.
  - `M.tangency_dichotomy` and `M.pointed_base_record_point`.
  - `M.linear_type_twisted_layer_cap` (9.689 C_1 rigorous, census 2^126.68) and `M.rich_lines_at_r_are_torus_lines` (the finite
    checks at r).
- *Objects.*
  - `O.true_horizon_minor`: D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}. Its NOT line is the model minor.
  - `O.prime_ideal_lattice`: Λ_r = (p, ζ_{N'} − r). Its NOT lines are N_0, TIV and the (★′) lattice.
- *Concepts.*
  - `C.conic_peeling`: NOT `C.peeling`, which peels antipodal pairs off a configuration.
  - `C.interleaved_code`: one mechanism behind the level ladder, the shift-window theorem and the base-field Elias ceiling.
- *Claims (9).*
  - `K.coding.the_safety_half_is_reduced_to_one_statement_rb`.
  - `K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`.
  - `K.cyclotomic.the_pairing_lemma_closes_only_the_model_minor`.
  - `K.coding.the_conjugacy_lever_certifies_one_line_beyond_johnson`.
  - `K.cyclotomic.one_prime_offers_only_size_and_conjugates`: closed routes, gathered from §§359, 371, 373, 375 and 376.
  - `K.coding.on_the_census_layer_the_field_half_is_a_factor_two_statement`.
  - `K.coding.sign_layer_anticoncentration_cannot_supply_sr`.
  - `K.alggeom.the_exact_half_is_effective_manin_mumford_on_the_witness_hypersurface`.
  - `K.coding.capacity_proofs_cannot_certify_the_answer_points_periodic_sets`.

  None is within Jaccard 0.3 of an existing claim.
- *Questions (4 new).* `Q.rb_non_clique_bad_parameters`, `Q.sr_square_root_lemma`, `Q.chord_lemma` (Theorem A′ is folded into its
  settled_by) and `Q.bn254_rung_8193_attack_candidate`.
- *Steps (12).*
  - The attack half at r: (★′) + E0 + degree count → `M.answer_point_corrected`, via `C.certify_absence`.
  - Odd Lucas → unit law → pairing lemma (model minor).
  - `M.transfer_mass_floor` → λ₁ values, and → conjugacy lever.
  - Confinement → level ladder; confinement → clique layer; richness → clique layer.
  - Confinement + clique layer → fold telescope.
  - Support → conic → tangency.
  - Pointed base + twisted weights + rich lines at r + clique layer → cap.

  `independence(M.clique_layer_count)` now returns **2 independent paths**: richness via `C.monomial_pencil`, and confinement via
  `C.interleaved_code`. `independence(M.answer_point_corrected)` also returns 2.

**Tombstones (REFUTED, each likely to be re-derived).**

| tombstone | source | killed by | why it is likely to recur |
|---|---|---|---|
| `M.subset_sum_ratio_map_injective` | §350.4 | `f8616f3a` | on STATE's do-not-repeat list |
| `M.binary_factorisation_of_records` | §363.3 | `c0367f9b` | the leading orders keep suggesting it |
| `M.uniform_weyl_maximum_bound` | §377.3 | `422db9fc` | on STATE checkpoint 13's do-not-repeat list |
| `M.answer_point_for_almost_every_field_given_E` | §373.4, repeated in 380.3, 384.4, 386.4 and STATE | `c29bc697` (§387) | stated four times before the withdrawal |

The other in-chunk retractions are carried in the holds_when of the surviving node, because none is cited outside the note:

| retraction | carried by |
|---|---|
| §346.3 / §348.2 second class; §356.4–5 two points | `M.free_row_pencil_closed_form` |
| §361.3 coarse readings | `M.first_turn_shell_law` |
| §378.3 stratum coherence | the second-moment node's evidence verdict |
| §381/§383 "the prize's minor" | the pairing-lemma node, plus a claim |
| §390.5 BN254-vs-BLS (withdrawn in §392.6) | `M.shift_window_certifies_no_coset_union` |
| §396 additive valuation law | `M.virtual_pairing_descent` |
| §387's small-field rows | `M.answer_point_in_stark_terms` and `M.extension_field_elias_threshold` |

**Attested (26 nodes).**

| attested node | from |
|---|---|
| `M.transfer_mass_floor` | §368 and §385 |
| `M.answer_point_corrected` | assembly §1 |
| `M.E0_mca_is_the_certificate_census` | assembly 2.2 |
| `M.answer_point_margin_pi_pencil` | assembly §3 |
| `K.coding.the_live_risk_is_that_safety_at_8193_may_be_false` | assembly §3 |
| `K.coding.the_safety_half_must_be_field_free` | assembly §3 |
| `M.theorem_R_rich_pencils_are_folds` | assembly 4.1 |
| `K.lattice.the_lower_half_is_proved_at_the_named_prime` | assembly 2.4, as the independent NS1003 certificate |
| `M.contracted_two_term_lines` | assembly 4.2: (F) with equality including 8193 |
| `K.complexity.the_safety_half_transfers_from_characteristic_zero_but_ineffectively` | assembly 4.3 |
| `K.combinatorics.safety_is_chebotarev_at_prime_power_order` | §385: Chebotarev's lemma modulo an unramified prime |
| `K.coding.elias_ceiling_is_set_by_the_base_field` | §393 |
| `L.abf26_prize_document` | §393: the challenge is per code and two-sided |
| `L.cs25_crites_stewart` | §393 |
| `L.jlr26_withdrawn` and `K.coding.jlr26_is_withdrawn` | assembly §6: §390.2's citation is flagged |
| `K.coding.moment_method_closed_with_an_exact_criterion` | §394.5 |
| `M.reflection_twist_line` | §389 |
| `M.mca_almost_all_fields` | its own THE_ANSWERS anchor, now read |
| `Q.star_prime_ternary_lattice`, `Q.rich_lines_conjecture_III`, `Q.fold_loses_nothing_and_step_B`, `Q.accident_budget_conjecture_IV`, `Q.tiv`, `Q.n256_decision` and `Q.which_level_does_G_prize_describe` | the assembly |

**Closed.** `K.coding.census_and_residue_land_on_one_bracket` is now SUPERSEDED by
`K.coding.the_conjugacy_lever_certifies_one_line_beyond_johnson` (killed_by `c9082360`). Its sentence "the rung it cannot reach is where
the residue is already empty" overstates the case. Framework §385.5 shows that O026 §106's one-bracket-up Minkowski certificate is
only the base term of §125's conjunction:
- at rung 8193, levels k ≤ 12 are uncertified;
- at rung 16385, levels k ≤ 11 are uncertified;
- the coordinate line is certified only from a_cert ≈ 2^15.25.

The assembly lists this as conflict 6(b). The coincidence of the two rungs as arithmetic stands.

**Updated.**

| node | change |
|---|---|
| `Q.star_prime_ternary_lattice` | `answered: true`, `answered_by: M.star_prime_distinctness_at_bls12_381`; STATUS: complete 2026-09-24, BN254 open |
| `Q.n256_decision` | STATUS: at deployed scale "rung 2 at level 256" is the rung-8192 bracket, which is attacked at r. The answer rung is rung three, and the open statement is (RB). Not closed: whether the August standalone n = 256 instance is decided is not re-examined in the notes |
| `Q.which_level_does_G_prize_describe` | `status_note` |
| `Q.rich_lines_conjecture_III` | STATUS: this is (L1) |
| `Q.fold_loses_nothing_and_step_B` | STATUS: this is (L2), plus the quantitative (E) of §373 |
| `Q.accident_budget_conjecture_IV` | STATUS: this is (L3) |
| `Q.reduction_adds_nothing_K` | STATUS: the lever |
| `Q.tiv` | STATUS: the norm bound covers weight ≤ 15 at level 256 only; O3 is still a 2^84-node run |
| `M.mca_almost_all_fields` | `read_depth` → NOTE; holds_when SCOPE append |
| `G.prize.note` | the rung-2 = rung-8192 remark |

### The named open statements — ids for other bankers (the fold-clock banker links here)

| statement | id | status |
|---|---|---|
| (RB) the non-clique census on every line over F_r at 8193 | **`Q.rb_non_clique_bad_parameters`** (new) | OPEN |
| (L1) structure over any field (Lane G (0-i), Conjecture III) | **`Q.rich_lines_conjecture_III`** (existing; STATUS appended) | OPEN |
| (L2) census in char 0 = Step B, (★)/(F); quantitative (E) | **`Q.fold_loses_nothing_and_step_B`** (existing; STATUS appended) | OPEN |
| (L3) field lemma at r = Conjecture IV | **`Q.accident_budget_conjecture_IV`** (existing; STATUS appended); its (K) costume `Q.reduction_adds_nothing_K` | OPEN |
| (SR) square-root lemma, one-class lines, every level | **`Q.sr_square_root_lemma`** (new) | OPEN; measured in the model |
| chord lemma (with Theorem A′, its char-0 route) | **`Q.chord_lemma`** (new) | OPEN |
| BN254 attack at rung 8193 | **`Q.bn254_rung_8193_attack_candidate`** (new) | OPEN, both directions |
| (★′) at BLS12-381 | `Q.star_prime_ternary_lattice` | ANSWERED (BN254 run pending) |

(L1), (L2) and (L3) were **not** minted as new questions. Each is the same statement as an existing question: the assembly itself
says "this is Lane G's (0-i) and the master plan's Conjecture III", "(chain §3, Step B and (★)/(F))" and "the chain's (K), the
master plan's Conjecture IV, and framework §394's (SR)". The brief's rule is to prefer updating over minting a near-copy. Each
existing question now carries an "(Lk) of the closing-proof assembly" STATUS, and `Q.rb_non_clique_bad_parameters` points `about`
all three. The fold-clock note's own hypothesis (H) is not in this chunk. By its own statement it is a costume of (SR) and of the
second-moment form: "(H) follows from (C12): collisions of the minor at r within 12× of random" is `M.second_moment_accident_bound`'s
"2^8 times as clumped". Its banker should `kin` it to `Q.sr_square_root_lemma` and `M.second_moment_accident_bound`.

### Confrontations that changed a decision

1. **The norm bound is the fourth costume of one inequality.** Its earlier forms:
   - `M.lambda1` (classical);
   - `M.weight_floor` (TIV, Aug);
   - `M.accident_is_divisibility` (R534, "Parseval + AM-GM");
   - `M.transfer_mass_floor` (orthocentre §253, 2026-09-20, which already has the multi-place form r^{2|J|/φ}).

   Framework §368 and §385 re-derive it without citing those. So the inequality is **not** minted. The two framework anchors attest
   `M.transfer_mass_floor`, and only the new numeric content is minted: the named fields' λ₁ and the place count. That node
   `specializes` the floor.
2. **(★′) against `K.lattice.the_lower_half_is_proved_at_the_named_prime`.** Both say the attack half is proved at the named prime,
   with two independent certificates: NS1003's odd-complement family (margin 2^127.55) and the two-term line's 3^82 family. I minted
   the (★′) computation as a formula, because it settles a corpus question. I linked it `kin`, attested the old claim, and minted no
   claim restating "attack half closed".
3. **The clique layer has three costumes:** framework §357's comb-type bound C(128,63) (= C_1·128/63), §392.2's C(n/m, k/m + 1)
   (C(128,65) = C(128,63)), and Lane G G1.2 / assembly 3.2. They are banked as one node with two derivation steps from different
   concepts, so `independence()` sees two routes. It `substitutes-into` `M.answer_point_margin_pi_pencil`, as that node's free base
   layer C_0.
4. **`M.mca_almost_all_fields` is not given a deductive `refines`.** §387 narrows framework §288's 2^−93, not THE_ANSWERS'
   Theorem 143-A, whose 2^−101.7 is the August n = 256 instance. Reading THE_ANSWERS (6bef1bea) showed that its own table files the
   fraction under "safety: structured", with "all words" open. The scope correction is therefore sourced from both documents and
   appended to holds_when, and the new per-pencil node is linked `kin`. Its `read_depth` is raised to NOTE.
5. **The pairing lemma** is minted as a theorem about the **model** minor, with the true minor registered as an object whose NOT line
   names the model. A claim records that the horizon exact half is not closed. STATE checkpoint 13 already says "in the horizon
   model", so it does not conflict.
6. **`Q.n256_decision` is not closed.** At deployed scale its rung-2 statement is the rung-8192 bracket, and that bracket is attacked
   at r (★′). But the question was posed in August for an n = 256 code, and no note re-decides that instance. Closing it on my own
   inference would bank an unsourced conclusion.
7. **Naming hazards.**
   - "Window theorem" now names a third result (§390), linked `kin` to `K.method.two_results_are_called_the_window_theorem`.
   - "Theorem A′" is a third A, kept inside `Q.chord_lemma`'s settled_by rather than minted.
   - "Peeling" now has two meanings, separated by a new concept with a NOT line.
   - "Horizon" (height horizon, configuration horizon, horizon minor, `O.horizon_field`) is handled by object NOT lines only.

   The two `K.method.two_results_are_called_*` claims still say "two". The coordinator may wish to amend them.
8. **BN254 regime not registered.** Only one node is BN254-specific: the attack-candidate question. a_cert and the budgets are
   multi-field tables. That is below the brief's threshold of 3.

### The same mechanism under several names (links made in this batch)

| mechanism | costumes (date, frame) | link |
|---|---|---|
| norm floor, Parseval + AM-GM + p \| N(α) | `M.lambda1`; TIV weight floor (08-20); R534 divisibility; orthocentre mass floor and (K)'s gates (09-20); framework height horizon §349, norm bound §368, multi-place §385 (10-17/18) | 2 attestations on `M.transfer_mass_floor`; `specializes`; `derives-from`; `kin` ×2 |
| the clique layer C(128,63) | Lane G G1.2; comb-type bound §357; coset count §392.2; pi-pencil free base layer C_0 | one node, two independent steps, `substitutes-into` |
| attack-half certificate at r | NS1003 odd-complement (09); (★′) two-term line (enumerated 09-24, banked 10-18) | `kin` + attestation; question answered |
| Lam–Leung: vanishing ⇔ N/2-periodic histogram | `M.record_is_a_vanishing_sum…`, `M.vanishing_equivalence_chain`; framework §374.1 (minor); pairing lemma §383 | `kin` ×3 |
| Chebotarev / Frenkel at the ramified prime | `K.combinatorics.safety_is_chebotarev_at_prime_power_order`; §385.2 "Chebotarev modulo an unramified prime"; unit law §381–383 | attestation + `kin` |
| sign flips enter linearly with one-point amplitudes | `M.sign_linearization` (digital Littlewood–Offord); §366 second-turn sheet formula | `kin`, fenced: same identity not checked |
| one fold per level, telescoped | `M.family_telescope` (carry words), `M.telescoping_unique_decoding`; §394 fold telescope of ratios | `kin` |
| the interleaved base code | `K.coding.elias_ceiling_is_set_by_the_base_field` ([ABF26] L2.21); §390 shift kernel; §392 confinement; §393 δ_CS | new `C.interleaved_code`; `kin` ×4 |
| torsion cosets (Manin–Mumford / Laurent) | `M.core2_torsion_coset_form`, the reflection lane's route, `L.effective_manin_mumford_for_the_prize`; §388 witness hypersurface; §389/391 subtori | claim + `kin` ×3 |
| moments stop at the square root | `K.coding.moment_method_closed_with_an_exact_criterion` (TERMINAL); §394.5 sign-layer anti-concentration | claim + attestation |
| rich ⇒ symmetric | Theorem R in char 0 (09-19); rich lines at r = torus lines (§401–402) | `kin`; (L1) STATUS |
| base-field Elias radius | `M.lit.elias_ceiling_values` (0.4680); §393 δ_CS (0.4677–0.4678) | formula + `kin` + attestation |
| reflection twist e_3 = κe_1 | `M.reflection_twist_line` (O026 §162(c)); reflection quadruples on the true minor §389; τ-fibres ≤ 7 classes §402 | attestation, `uses`, `refines` |

### Contradictions and quarantine

- **Quarantined: the pi-pencil's twisted layer.** Two figures name it:
  - λ₂C_0 = 0.953 × 2.0317 C_1 = **1.94 C_1**, used by `M.answer_point_margin_pi_pencil` and by the assembly as (RB)'s lower bound;
  - framework §397's exact forced-label count **1.8147 C_1**, which it calls "the π-pencil's 0.94·C(128, 62)".

  They may be different weightings, but no note reconciles them. So the exact value `refines` only O026's 0.94·C(128,62) claim
  (`K.coding.pi_pencil_layer1_not_harmless`), and it sits `kin`-fenced beside the margin node. The question is written down.
- The digest's flags are resolved by "a later statement wins" or by scope:
  - *the almost-all fractions* (§367.4 2^−98, §372/373 2^−93, §387 2^−93.5 / 2^−53.5, corpus 2^−101.7): handled by scope, as above;
  - *the 3.6–3.8-bit vs 1.74-bit margin*: already answered in the corpus (`Q.which_margin_holds_at_the_answer_point`: units, and
    the pi-pencil supersedes);
  - *31 vs 29 places*: §376.4 is later, so 29 is banked;
  - *the model minor vs the prize minor*: §389 wins;
  - *(★′) open vs closed*: c845895d wins.
- No LIVE pair contradicts.

### Not banked, and why

These are [D] readings with no new exact content:
- the physics dictionaries of §§352, 354 (clumping kept inside the second-moment node), 355, 365 and 366;
- §364's Pascal-at-2 = DFT-at-p dictionary;
- §369's Spec Z[ζ] framing.

Exact, but with no per-prime or census content:
- §373's witness polynomial W_{2,1}, whose constant term is a cyclotomic unit;
- §370's relative-norm descent, which gains no bound.

The rest is carried inside other nodes:
- §364.5's "exceptional = resonant": in the λ₁ evidence verdict;
- §376's smooth-domain measurements: as evidence on the route-closure claim;
- §365's entropy profile: as evidence on the shell law;
- the half-period enhancement: in the octave law.

### What the chunk says is open

(RB), with (L1), (L2) and (L3) open in general. For one-class lines, (SR) at every level N ≥ 256; at level 256 it is one equation on
~2^243 exact-family sets plus common accidents of two minors. The chord lemma or Theorem A′. On layer 2: the ideal-type quadratic
nets (~0.59 C_1), the seven-lines-in-a-plane check, and layers ≥ 3. At BN254: its own (★′) run and the rung-8193 candidate. O3/TIV at
BLS12-381 (2^84 nodes). The many-variable Stepanov bound the field half would need. The quantitative (E) for general pencils. The
per-rate accounting of §§392–394 at rates 1/4 and 1/8. **The prize is not proved.**

---

## Batch 101 — 2026-10-19: gap backfill 6, merge of banker B3 — the framework note §§250–348 (2026-10-14/17)

**Wired at merge (coordinator), B2 × B3.** B2 (batch 100) and B3 were staged in parallel; the cross-chunk links B3 named are drawn here: the deployed-answer-rung claim (§392) `refines` the four rung-8192-scoped nodes of §§340, 367; §387's per-pencil node `specializes` §288's Markov budget (no duplicate kept); §356's free-row closed form `supersedes` the §346.2 tombstone; the §366 sheet formula is `kin` to the flip jet; §353's λ₁ is `kin` to the resonance-certificate claim it discharges; §§381–383 `kin` to the rank theorem; `O.prime_ideal_lattice` bound in the polygon-lattice formula. **Closed:** `K.padic.the_depth_saturates_at_two` SUPERSEDED by `K.padic.the_saturation_law_is_a_ground_not_a_ceiling` (as a ceiling it is refuted twice: k = 6, and §256's content three at conductor 256, `3e1d22f5`).


**Source.** `notes/RADIX2_DFT_FRAMEWORK_20261009.md`, digests RX-G (§306–§348, 2026-10-16/17) and RX-F (§250–§305,
2026-10-14/16). RX-G was banked first and RX-F second, so each correction was read before the text it corrects. Every anchor
came from the digests and was re-resolved against its blob: 216 entries, 100 commits, 0 failures, dates checked against
`git log`. Load-bearing sections were re-read in the note: §345–§348 (the retraction, the corrected census, the top-window
lemma), §316 (rank theorem) and §288 (prime averaging). Everything is `read_depth: NOTE`. Adjudication used STATE
CHECKPOINTS 8–13 and "THE PROOF PLAN" (2026-10-15) as the spine. Dry run `apply_staging.py B3.json --anchors`: exit 0, no
REPORT and no LINT lines.

**Counts.**
- 4 objects, 79 formulas (`area: "framework"`), 11 claims, 8 questions (all new), 5 literature records, 18 steps.
- 18 attestations onto existing nodes, 19 cross-node edges, 3 question updates, 1 quarantine entry.
- No pre-existing node is closed. Five tombstones are minted for retractions written inside the chunk: §336/§337 (the
  B/B′ pair), §338.1, §341, §346.2 and §275–§277.

Granularity: one formula per identity. Where the note re-derives the same identity in two sections, the result is one node
with two provenance tuples:
- §253 + §312 → `M.flip_jet_expansion`
- §305 + §309 → `M.two_weight_orbit_bound`
- §296 + §303 + §324.2 → `M.locator_odd_moment_factorisation`
- §282 + §289 + §290 → `M.integral_dft_cokernel`
- §291 + §343.3 → `M.configuration_torsion_is_skew_schur`
- §311 + §339.3 → `M.double_twist_law`

Claims are kept to findings that change what one would do (11 across 216 entries).

### Confrontations that changed a decision

- **Restatements were attested, not minted.** These §-results were already in the corpus under older names:
  - §252's tower identity, §278's Graeffe convolution and §323's Graeffe step are `M.descent_equations`, and §252 also
    attests `K.padic.the_frobenius_tower_moves_a_layer_to_a_conductor`.
  - §258's complement duality, §262's `h_r(S) = (−1)^r e_r(E)` and §345.3's "negative rows are complements" are
    `M.complement_identity_for_records`.
  - §262's dual-code key equation is `M.dual_is_the_locator`.
  - §254's one norm `E(X)E(−X) = (1 − X^{2h})/(1 − X^4)` is `K.cyclotomic.the_energy_identity_predates_its_fold_reading`
    at `d = h/2`. The new general form (§257) `generalizes` it.
  - §320's Walsh form `Σ_{|S|=j} Π s_i = K_j(wt s; t)` is `M.krawtchouk_first_moment`. The one-vertex 2-adic jet
    `derives-from` it.
  - §322's base-change valuation `v_π(Σ c_kπ^k) = min(k + h v₂ c_k)` is `K.padic.the_valuation_is_tie_free_hence_exact`.
  - §263 Cor 3 is `K.combinatorics.safety_is_a_balance_condition`.
  - §304's butterfly is `M.ternary_is_binary_through_the_involution`.
  - §294's Blaschke flip is `K.cyclotomic.a_flip_is_a_blaschke_factor_costing_one_octave`.
- **The single flip was already banked.** `M.flip_is_a_blaschke_factor` holds the single-flip identity, so the iterated
  `(−2)^{|I|}` jet was minted with a `generalizes` edge to it. A step then runs from the jet to `M.a_turn_is_a_degree`.
- **§256 and the depth-saturation nodes.**
  - §256's maxima 24, 64, 160 at `k = 4, 5, 6` are `M.corner_max_middle_layer_law` at `a = k − 1`, so §256 attests it.
  - The count law, its mechanism and content three at conductor 256 (32 sections, `v = 3h`) are new:
    `M.middle_record_count_law`, MEASURED, evidence o026sr and o026ss.
  - The §256 retraction text was added as provenance to the existing tombstone `M.K1pp_ceiling`.
  - `K.padic.the_depth_saturates_at_two` stays LIVE. `K.padic.the_saturation_law_is_a_ground_not_a_ceiling` already scopes
    it to one section, and the new node is linked to both by fenced `kin` edges. See the coordinator items below.
- **Tuned pencil ↔ proof chain.** §345.4's tuned pencil, whose words vanish at the defect and so repair the row's erosion,
  is the mechanism of `M.contracted_two_term_lines` (2026-09-20). That node's line `l_D`, with syndrome
  `(1 + γz^M)Λ_D`, is a pencil tuned to `D`. The link is a fenced `kin` from `K.coding.the_monomial_pencil_is_not_the_adversary`
  and from `M.one_class_word_vanishes_on_cosets`.
- **(Twist), (H) and the bottom (E) were not minted as new questions.** They are the same open statement as
  `Q.fold_loses_nothing_and_step_B` ("(star)/(F) and Step B"). That question got an appended STATUS and two provenance
  tuples. Two finer questions were minted instead:
  - `Q.quadric_on_the_divisor_set_is_torus_invariant`: §296's smallest inverse theorem and §309's chord-ring dichotomy, which
    are the same question.
  - `Q.prime_does_not_divide_the_resonance_integer`: the per-prime half.
- **Safety of single records.** `Q.safety_j` got an appended STATUS rather than a new question: extreme layers proved
  (§279), size ≤ 8 exhaustive at conductor 32 (§272, o026sx), and the `e_3` unit/descent result (§305).
- **Metric/SDP.** §268 is not a restatement of `K.coding.combinatorial_packing_route_is_dead`: that node is about packing,
  this one about Gram matrices of agreement sets. It was minted as a TERMINAL claim, with `kin` edges to that node and to
  `K.coding.three_regimes_and_why_the_window_is_open`.

### Retractions in the chunk, and how each is held

| retracted | killed by | held as |
|---|---|---|
| §336 Theorem B, §337 B′ ("one equation, independent of H") | 306c0748 (§345) | tombstone `M.theorem_B_coset_union_minus_defect_one_equation`, superseded by `M.coset_union_minus_defect_needs_amplitudes` (deductive `supersedes`) |
| §338.1 ratio theorem (`C(128,63)` hull-structured ratios) | 306c0748 | tombstone `M.hull_structured_ratio_theorem` |
| §341.2–3 census halved, "margin ≥ 4.5 bits", "window moves down one bit" | 306c0748 | tombstone `M.census_halved_by_rotation_invariance`; the identity stands as `M.monomial_pencil_rotation_invariance`; `Q.which_margin…` status note appended |
| §346.2 free-row ratio at the top window | a9e0d3ee (§348.2) | tombstone `M.free_row_top_window_ratio`, `contradicts` edge from `M.top_window_lemma` |
| §275–§277 Frobenius lift `ζ ↦ ζ²` and Buium δ₂ | 9dbd4cff (§278) | tombstone `M.frobenius_lift_on_the_ramified_ring` |
| §339.1 lift-minus-a-point rung, §342 statements 2, 4 | 306c0748 | `holds_when` of `M.polyphase_descent`, `M.hull_defect_strata` |
| §313 telescoping kernel | §314 | `holds_when` of `M.force_digits_and_kernels` |
| §327.5 entropy count | §328.3 | `holds_when` of `M.first_turn_group_ring_tower` |
| §330 depth `2^{14}` for offset `2^{15}` | §332 | `holds_when` of `M.degenerate_depth` (true depth `3·2^{13}`) |
| §322 / TRIANGLE_REPRESENTATIONS §3 "attack on the Descartes boundary" | §324.6 | `holds_when` of `M.descartes_window_bound_one_vertex` |
| §333 "≤ 2^32 bad primes per set" | §334.5 | `verified_how` of `K.padic.the_two_adic_calculus_has_no_analogue_at_the_field_prime` |
| §251 "1/ℓ of a turn"; §255 degree-2 certificate; §259 labels; §261 cusp lists; §264 "twice a list count"; §269 parity labels; §274 Galois shortcut; §286 (E) as a structure theorem; §296 Fourier on the cube | in-section | `holds_when` text, or a claim (`K.coding.e_is_a_count_not_a_structure_theorem`, `K.coding.fourier_on_the_sheet_cube_is_too_thin` TERMINAL) |

Lesson banked once, as `K.method.a_propagation_argument_proves_only_what_it_propagates`: a propagation argument proves what
it propagates; the vanishing it starts from is a condition that must be counted.

### The same mechanism under several names

| mechanism | here | older / other frames |
|---|---|---|
| a flip is a Blaschke factor; the jet in (−2) | `M.flip_jet_expansion`, `M.a_turn_is_a_degree` | `M.flip_is_a_blaschke_factor`, `K.cyclotomic.a_flip_is_a_blaschke_factor_costing_one_octave`, `K.padic.depth_two_for_all_sections_is_one_affine_condition`; framework §366 `M.second_turn_sheet_formula` (B2) |
| Graeffe on configurations (fold = squaring roots) | attests of `M.descent_equations`; `M.alternating_energy_is_the_folded_middle_record` | `M.frobenius_phase_descent`, `M.mixed_first_turn_descends`, `K.padic.the_frobenius_tower_moves_a_layer_to_a_conductor` |
| rung = period + 1 ("the band resonating with the period") | `M.lucas_gap_theorem` (Lucas gap + 1), `M.configuration_torsion_is_skew_schur` (band vs period), §330's Nyquist reading | `M.answer_point_margin_trajectory` (2^194.9 → 2^124.2 drop) |
| a defect-carrying (tuned) pencil | `M.one_class_word_vanishes_on_cosets`, `K.coding.the_monomial_pencil_is_not_the_adversary` | `M.contracted_two_term_lines`; B2's `M.free_row_pencil_closed_form` |
| symmetry saturates orbits | `M.two_weight_orbit_bound`, `M.monomial_pencil_rotation_invariance`, `M.burnside_census_of_symmetric_pencils` | `M.isometry_invariance`, `M.rotation_rigidity`, `Q.rich_lines_conjecture_III` |
| the record of a set is the complete function of its complement | attests of `M.complement_identity_for_records`, `M.dual_is_the_locator` | `K.cyclotomic.a_record_is_its_complements_homogeneous_polynomial` |
| Kummer carries with ultrametric weights | `M.arc_records_are_gaussian_binomials`, `M.carries_jump_a_turn`, `M.carry_polynomial_and_q_adic_turn_laws` | `M.kummer_mask`, `M.depth_theorem`, `M.squaring_carry_one_turn` (B5) |
| fold doubles depth | `M.two_arcs_gap_polynomial` (exact on arcs) | `M.octave_rule` (B5, reflection certificate) |
| prime ideal as the polygon lattice; resonance is a short vector | `M.polygon_lattice_is_the_prime_ideal`, `M.radix_levels_are_two_power_torsion_of_two`, `K.lattice.two_kinds_of_resonance_certificate` | `M.tiv_counting_crossing`, `K.lattice.the_two_counts_as_conditions_on_the_prime`; B2's `O.prime_ideal_lattice`, `M.level128_prime_ideal_lambda1` |
| 2 is the only prime with structure | `K.padic.only_at_two_are_the_digits_of_a_vertex_the_digits_of_its_exponent`, `K.padic.the_two_adic_calculus_has_no_analogue_at_the_field_prime` | `K.cyclotomic.two_is_the_only_prime_with_structure` (reflection lane) |

### Name collisions fenced

- **"Theorem A–D".** The letters name §273's set and §336–§337's set. This is recorded in
  `K.method.the_framework_reuses_theorem_letters`, with a `kin` edge to `K.method.two_results_are_called_theorem_A`.
- **"Half-turn".** `M.rigid_fold_sections_even_mod_half_turn` is a sharp congruence and is LIVE. `M.half_turn_law` is a
  per-zero ceiling and is REFUTED. They are linked by a `kin` edge marked as a name collision only.
- **"Arc".** `M.arc_records_are_gaussian_binomials` uses "arc" for consecutive vertices. `M.arc_gap` uses it for
  proximity-gap geometry.

### Not banked (log only)

These entries were left out as vocabulary, maps, toy evidence already absorbed into a banked node, or readings with no
statement to hold:
- **Maps and lists:** §306 "reverse Hensel" (framing); §318 proof-shape map and its do-not-repeat list (restated in STATE
  CHECKPOINTS 10–13); §297 reader map; §344 list-size framing (it restates the prize); §318 closed-routes summary.
- **Vocabulary:** §307 radix-arc object (inside the radix formula); §345 comb vocabulary (inside `O.lacunary_hull`);
  §283 pairs/twist module form; §295 renormalisation dictionary; §299 fat-point zeta; §300 Clifford spinor.
- **Minor identities:** §320 "no rank-one window without signs" (folded into the Descartes node's payoff); §321 Viète and
  "four moves"; §343 ballot first digit and Möbius ratio chain; §252 carry ladder; §254 depth deficit 12; §255 Galois
  move; §265 joint kernel.
- **Toy evidence:** §255 layer scan; §250 content census (absorbed in the count-law node); §260 radix lattice of 241;
  §261 two-frequency toy.
- **Moot or pointers:** §341 two-to-one question (moot after §346); §350 pointer (B2's chunk).
- **Readings:** §286 (F) as an exponential sum (its content sits in `Q.fold_loses_nothing_and_step_B` and
  `K.coding.fourier_on_the_sheet_cube_is_too_thin`); §291 cross-ratio dynamics ([D], "to the extent the fold squares the
  cross-ratio", nothing to hold).
- **Check B (§272):** the scratch run was not committed, so it is recorded only as an evidence record on
  `K.lattice.two_kinds_of_resonance_certificate`, with that caveat stated.

### Quarantine (1)

§340.3: at most `2·C(128,2) = 16 256` pair-free accidents at level 256. The note tags it "[P]-conditional": it assumes the
two inductions of §316 transfer to a two-layer window at `t = 126`, where the odd third Lucas layer is absent, and that
transfer is asserted rather than written. What would settle it: a hand or harness check of the window `{j, j+1}` at
conductor 32 or 64.

### Harness caveats

- §305's `[T]` results are attributed to o026sy, which is not in the repository at HEAD (`git ls-files` has no
  `experiments/o026sy*`).
- Both §305 nodes, `M.two_weight_orbit_bound` and `M.third_record_unit_and_zero_descent`, therefore say "proof on the page,
  census not in the repo".
- Every other harness named in this batch was confirmed present at its commit: o026sm, sp, sr, ss, st, su, sv, sw, sx, so.

### For the coordinator: cross-chunk wiring (B2 holds framework §349–§402; its nodes are not in the graph yet)

**§392 / §367: the answer rung.** B2's `K.coding.the_deployed_answer_rung_is_rung_three_at_level_256` should `refine` the
following nodes. Each already carries §392's anchor in its provenance and the scope sentence in `holds_when`:
- `M.monomial_field_half_at_rung_8192_is_one_minor` (§340.5, banked LIVE at its correct scope, rung 8192, rather than as a
  tombstone with no successor);
- `M.level_256_descent`;
- `M.three_critical_levels`;
- `M.valence_at_least_two_per_class`.

**§387: the 2^−93 bound.** B2's `M.almost_all_primes_is_per_pencil_at_level_256` duplicates the level-256 numbers of my
`M.prime_averaged_accident_budget`. Mine is the §288 source and states the general Markov inequality, with §387's narrowing
written into `holds_when`. Suggested wiring: B2's node `specializes` mine. Alternatively, attest mine with §387 and drop B2's
`expr` duplicate. B2's tombstone `M.answer_point_for_almost_every_field_given_E` is the withdrawn reading, so I did not mint
one.

**§351 / §356: the free-row census.**
- B2's `M.free_row_pencil_closed_form` is the corrected census formula. It should `supersede` my tombstone
  `M.free_row_top_window_ratio`, whose formula shape is the same with the top window in place of the point factor.
- B2's `M.free_row_pencil_distinct_ratios` (§351.3) is the resolution named in `M.census_halved_by_rotation_invariance`'s
  `why_closed`.
- §356's correction of "a second class costs a tooth" is in `M.single_defect_tuning_is_optimal`'s `holds_when`. If B2 mints
  a §356 node, it should `refine` that formula.

**§366: the second turn.** B2's `M.second_turn_sheet_formula` is the mod-4 truncation of `M.flip_jet_expansion` and of the
second clause of `M.a_turn_is_a_degree`. It is the same identity, so the link should be a `kin` or an attest.

**§353 / §368: the lattice certificates.**
- B2's `M.level128_prime_ideal_lambda1` discharges the request in `K.lattice.two_kinds_of_resonance_certificate` and
  `M.radix_levels_are_two_power_torsion_of_two`.
- B2's `O.prime_ideal_lattice` is the object behind my `M.polygon_lattice_is_the_prime_ideal`; rebind its symbol `p` once the
  object exists.

**§358 / §360–§361.** B2's `M.richness_theorem_symmetric_functions` is about
`Q.quadric_on_the_divisor_set_is_torus_invariant`.

**§381–§383.** B2's `M.odd_lucas_lemma`, `M.first_turn_unit_law_model_minor` and `M.pairing_lemma_model_minor` extend
`M.rank_theorem_pair_free` and `M.first_turn_digit_zero_criterion`, so `kin` edges are the right link. B2's
`M.virtual_pairing_descent` is `kin` to `M.polyphase_descent`.

**`K.padic.the_depth_saturates_at_two` needs a decision.** Its statement says "maximal valuation" and its payoff says "a
uniform valuation bound … this says the bound is 2". §256 (content three at conductor 256) is a second refutation of that
ceiling reading, after the k = 6 one already recorded on `M.K1pp_ceiling`. I left the node LIVE because
`K.padic.the_saturation_law_is_a_ground_not_a_ceiling` already re-scopes it, but closing it (SUPERSEDED by that ground claim)
is defensible.

### Ids minted (for other bankers to link, not re-mint)

- **Objects:** O.folded_multiset, O.lacunary_hull, O.resonance_integer, O.divisor_set
- **Formulas, RX-G (resonant primes, turns, rank theorem):** M.radix_levels_are_two_power_torsion_of_two,
  M.three_critical_levels, M.two_weight_orbit_bound, M.one_turn_census_is_the_security_parameter, M.a_turn_is_a_degree,
  M.paired_two_column_minor_parity, M.single_twist_law, M.double_twist_law, M.flip_jet_expansion,
  M.first_and_second_turn_conditions, M.force_digits_and_kernels, M.dyadic_block_leading_digit, M.rank_theorem_pair_free
- **Formulas, RX-G (first turn, digits, Lucas):** M.first_turn_digit_zero_criterion, M.mixed_first_turn_descends,
  M.pair_free_first_turn_count, M.degenerate_depth, M.zone_theorem, M.digit_formula_for_records, M.lucas_gap_theorem,
  M.krawtchouk_jet_one_vertex, M.descartes_window_bound_one_vertex, M.pencil_window_as_virtual_polygon,
  M.locator_odd_moment_factorisation, M.first_turn_group_ring_tower, M.window_does_not_descend_over_Fp,
  M.witnesses_are_divisor_points_on_pencil_quadrics
- **Formulas, RX-G (Pascal framing, hulls, descents):** M.defect_recursion_and_propagation,
  M.theorem_A_one_sheet_witnesses, M.theorem_B_coset_union_minus_defect_one_equation (REFUTED), M.hole_calculus,
  M.coset_union_minus_defect_needs_amplitudes, M.theorem_C_kronecker_row, M.theorem_D_twist_coordinates,
  M.hull_structured_ratio_theorem (REFUTED), M.census_halved_by_rotation_invariance (REFUTED), M.polyphase_descent,
  M.level_256_descent, M.two_singles_law, M.monomial_field_half_at_rung_8192_is_one_minor,
  M.monomial_pencil_rotation_invariance, M.hull_defect_strata
- **Formulas, RX-G (census and tuned pencils):** M.monomial_bottom_stratum_census, M.one_class_word_vanishes_on_cosets,
  M.free_row_top_window_ratio (REFUTED), M.single_defect_tuning_is_optimal, M.top_window_lemma,
  M.valence_at_least_two_per_class
- **Formulas, RX-F (sheet cube and depth):** M.alternating_energy_is_the_folded_middle_record, M.middle_record_count_law,
  M.rigid_fold_sections_even_mod_half_turn, M.carry_polynomial_and_q_adic_turn_laws, M.middle_layer_residue_balance,
  M.free_layer_partition_function_is_a_unit, M.layer_two_is_a_gauss_sum
- **Formulas, RX-F (the chain, twists, single records):** M.rank_one_incidence_for_mca, M.l_fold_descent,
  M.burnside_census_of_symmetric_pencils, M.linear_floor_from_proportional_folded_words, M.twist_theorem,
  M.cell_inequality, M.one_rung_level_set_telescope, M.no_pair_free_zero_record_at_conductor_32,
  M.one_class_pencils_never_twist, M.exact_census_polynomial_in_n, M.frobenius_lift_on_the_ramified_ring (REFUTED),
  M.pair_free_extreme_layers_nonvanishing, M.third_record_unit_and_zero_descent
- **Formulas, RX-F (modules, primes, arcs):** M.integral_dft_cokernel, M.relation_complex_three_places,
  M.cohen_lenstra_rank_one_probability, M.polygon_lattice_is_the_prime_ideal, M.prime_averaged_accident_budget,
  M.configuration_torsion_is_skew_schur, M.arc_records_are_gaussian_binomials, M.two_arcs_gap_polynomial,
  M.sheet_cube_replica_identity, M.carries_jump_a_turn, M.balance_theorem_prime_power_polygon
- **Claims:** K.padic.only_at_two_are_the_digits_of_a_vertex_the_digits_of_its_exponent,
  K.padic.the_two_adic_calculus_has_no_analogue_at_the_field_prime,
  K.method.a_propagation_argument_proves_only_what_it_propagates, K.coding.the_monomial_pencil_is_not_the_adversary,
  K.method.the_framework_reuses_theorem_letters, K.coding.free_twist_points_add_witnesses_not_ratios,
  K.lattice.two_kinds_of_resonance_certificate, K.coding.e_is_a_count_not_a_structure_theorem,
  K.coding.fourier_on_the_sheet_cube_is_too_thin (TERMINAL),
  K.coding.gram_and_sdp_list_bounds_are_vacuous_at_the_answer_point (TERMINAL),
  K.cyclotomic.odd_torsion_lives_in_the_pencil_not_the_configuration
- **Questions:** Q.per_level_lemma_first_turn, Q.rank_theorem_with_doubles, Q.closing_conjecture_hull_defect,
  Q.prime_does_not_divide_the_resonance_integer, Q.quadric_on_the_divisor_set_is_torus_invariant, Q.count_law_tie,
  Q.freiman_step_large_defect_is_periodic, Q.eq_sparse_odd_polynomials_equidistribute_on_mu_n
- **Literature:** L.krawtchouk_integral_zeros, L.buium_simanca_arithmetic_pde, L.buzzard_calegari_u2_slopes,
  L.furstenberg_blmv_times_two_times_three, L.myerson_gauss_periods_fixed_order

### What the chunk says is open

1. **The exact half for monomial pencils.** Three pieces remain:
   - the per-level lemma: the reverse inclusion of the combined-force kernel, and windows with no full forbidden zone;
   - the rank theorem with doubles, stated on imbalances;
   - the closing conjecture for hull/defect strata above `r₀`, whose three residues are hull-free sets, twist defects with no
     full coset, and non-monomial words.
2. **The exact half for the actual adversary.** The adversary is the defect-tuned pencil, and the monomial calculus does not
   bound it.
3. **(E) at the bottom.** Over `Q(ζ₁₂₈)` it is a finite statement. Its smallest form is the torus-invariance of quadrics
   that vanish on many divisors; equal weights are open.
4. **The field half at a named prime.** It reduces to `p ∤ R_N`. Prime averaging gives it only for most primes, only for one
   fixed integer pencil, and only at level 256.
5. **Older open items still standing at the end of the chunk:**
   - the count-law tie;
   - the Freiman step;
   - the (EQ) citation;
   - middle-layer single-record (E) for `3 ≤ j ≤ e − 3`.

The prize is not proved.

---

## Batch 102 — 2026-10-19: gap backfill 6, merge of banker B1 — the head: the fold-clock note (§§0–85, 2026-10-18..20), the peel, ratio-function and per-prime-Pascal notes, round note §173


Source: `notes/FOLD_CLOCK_FRAMING_20261018.md` (commits `285748c4` … `5df40359`), `notes/PEEL_TO_PENCIL_FREE_20261018.md`
(`3bbc37fd` … `2f9f210a`), `notes/RATIO_FUNCTION_20261018.md` and `notes/PER_PRIME_PASCAL_FOLD_20261018.md` (both `285748c4`),
`notes/PRIZE_PROOF_O026_20260902.md` §173 (`0dafe6fc`). Digests `SCRATCH/digests/FC-B.md` (newest first) and `FC-A.md`.
I read these at source: fold-clock §§12.2, 25.3, 26.3, 35.1, 36.1, 48–49, 57.3, 62, 65–68, 72.1, 76–78, 81–85, and peel §§0–5 together with
the BN254 passages in framework §§397/402 and closing-proof assembly §5.5. Everything else is banked at the readers' verified anchors.
Builder: `SCRATCH/work_B1/build_B1.py`. The dry run (`apply_staging.py --anchors`) against the live graph after batch 100 (B2 merged)
is clean: no REPORT lines, no LINT lines, exit 0. Formula areas: `foldclock` for the note, `closing` for the peel-note census material.

**What this chunk is.** It is the head of the repository, a day and a half of "continue / attempt" turns on the two halves left
by B2's spine.
- *Field half* (§§1–80): the accidents of the horizon window minor `D(T) = e₂e₃ − e₁e₄ = s_(2,2,1)(T)` at the one split prime r.
  Every route reduces to one property (H), and every technique in the literature is tested against it and closed with its reason.
  There is one new theorem, the strong linear theorem (the linear shadow, almost every prime), and one structural theorem, the
  crystal-prime theorem (the field half is the exact half when y > B).
- *Exact half* (§§81–85, 2026-10-20): the true minor's exact zeros as subtori. The leading-term lemma, the subtorus criterion
  (an extended-Pascal identity), the shift lemma (corrected), test vectors, the model coset table, and the rigidity theorem, whose
  positive-dimensional part is sketched and whose sporadic zeros are open.
- *Peel note*: the census-bearing carrier layer of linear type is closed at r at 11.42 C₁.

The prize is not proved (every source says so).

### Banked

- **Objects (2).**
  - `O.horizon_window_minor`: the fold-clock window minor. Its `NOT` points at B2's `O.true_horizon_minor`.
  - `O.crystal_prime`: a generalised Fermat prime. `NOT O.crystal`.
- **Concept (1).** `C.fold_clock`: the note's frame; the cost = entropy accounting of fold-clock 10.1 lives in its gloss.
- **Formulas (47; 45 LIVE, 2 tombstones).**
  - *The minor's exact algebra.* `M.window_minor_is_schur_221`, `M.minor_is_a_polynomial_in_four_power_sums`,
    `M.skew_schur_shared_factor`, `M.core_singles_decomposition`, `M.one_point_extension_quadratic` (with the pair step folded in),
    `M.extension_schwartz_zippel_bound`, `M.lucas_form_of_extension`, `M.descent_lemma_cores` (the descent lemma),
    `M.arc_minor_is_deaf`, `M.common_root_of_two_windows`, `M.exact_rank_one_locus_is_antipodal`,
    `M.accident_is_membership_in_an_index_p_hyperplane`, `M.horizon_minor_rank_four_quadric`.
  - *Counting at a prime.* `M.accident_count_fermat_congruence`: the degree-(r−1) wall, one formula with five attestations
    from four notes. Also `M.weyl_sum_count_identities`, `M.offdiagonal_energy_bound`, `M.weyl_sum_core_transform_factorisation`,
    `M.incidence_form_of_H`, `M.ratio_average_accident_bound`.
  - *Averaging and the linear shadow.* `M.first_moment_ternary_reduction`, `M.strong_linear_theorem` (with the o026uf evidence),
    `M.small_vector_prime_fraction_parametric` (critical conductor 256), `M.mass_theorem_horizon_average`.
  - *Crystal.* `M.crystal_prime_theorem` and `M.fermat_prime_first_moment_exact` (which `specializes` it).
  - *The answer point, parametrically.* `M.answer_point_bit_length_map`, `M.three_regimes_of_the_radius_at_r`,
    `M.random_line_bad_parameters_small_field`.
  - *Lines.* `M.carrier_line_ratio_characterisation`, `M.witness_relations_and_overlap_lemma`,
    `M.bad_parameter_divided_difference_and_sparse_recovery`.
  - *Exact half.* `M.leading_term_lemma`, `M.subtorus_criterion`, `M.vanishing_elementary_functions_of_polygon_sets` (the three
    involutions and the zoo of 72), `M.shift_lemma_with_mixed_conditions` (the corrected form), `M.coset_assembly_test_vectors`
    (with the t = 14 coset table as evidence).
  - *The prime r.* `M.jacobi_sums_generate_p_r`, `M.bls12_381_scalar_structure`, `M.height_excess_conserved_under_fold`.
  - *Measured.* `M.orbit_level_poisson_law_at_model`, `M.rung3_ideal_codimension_two_rate`.
  - *Peel (`closing`).* `M.census_linear_type_layer_bound`, `M.answer_point_margin_bare_evaluation` (MEASURED, conditional),
    `M.quadratic_type_census_reduction`, `M.polynomial_method_base_locus_degree`.
  - *Tombstones.* `M.energy_route_room_diagonal_omitted` (REFUTED, `581fec06`) and `M.minor_as_subset_sum_of_rank_one_matrices`
    (REFUTED, `285748c4`).
- **Claims (10).**
  - `K.coding.field_size_is_not_enough_safety_needs_primality`
  - `K.coding.the_window_minor_is_quadratic_in_the_locator`
  - `K.cyclotomic.averaging_proves_the_family_never_the_instance`
  - `K.cyclotomic.five_correlation_mechanisms_are_excluded_at_r`
  - `K.cyclotomic.amplitude_methods_cannot_reach_the_horizon`
  - `K.alggeom.the_exact_half_is_a_subtorus_classification`
  - `K.alggeom.only_the_torus_is_rich_after_peeling`
  - `K.coding.field_uniform_counting_bottoms_out_above_the_budget`
  - `K.coding.fold_induction_carries_only_pair_rich_witnesses`
  - `K.method.three_things_are_called_crystal`
- **Questions (5 new).**
  - `Q.degree_one_prime_genericity`: the paper conjecture of 68.3. Its earlier forms carry three attestations: the uniform
    Poisson law of 10.7, and (G0) of 26.2, amended at 50.1.
  - `Q.no_resonance_at_the_horizon_H`: (H).
  - `Q.collision_statement_C12`: (C12), the head of the energy chain. It `implies` (H).
  - `Q.rigidity_rank_one_window_implies_comb`: the rigidity theorem, including the sporadic zeros.
  - `Q.pair_statement_above_the_horizon`.
- **Updated (3).**
  - `Q.tiv`: a STATUS append. The strong linear theorem settles a stronger form on average. At r it stays undecided: BKZ-40 reaches
    norm² 366, the block-50 line never appeared, and a G6K sieve could exhibit a vector but not certify absence.
  - `Q.which_margin_holds_at_the_answer_point`: a status_note append with the bare-evaluation figure and the 11.42 C₁ upper bound.
  - `Q.chord_lemma`: the field-free unweighted identity of peel §4.
- **Literature (2).**
  - `L.bgk_subgroup_sums_at_the_prize` (PARTIAL; read in full 2026-10-19).
  - `L.bounded_complexity_equidistribution_at_one_prime` (NOT-FOUND; recalled, not looked up).
- **Steps (10).** Reduction → strong linear theorem; identities → off-diagonal bound; extension quadratic → Schwartz–Zippel bound,
  Lucas form, descent lemma; core–singles → incidence form, Weyl factorisation; leading-exponent crossing → bit-length map;
  criterion → shift lemma; B2's rich-lines and pointed-base nodes → the 11.42 C₁ census bound.
- **Attested (8).**
  - `M.lambda1` (fold-clock 42.4)
  - `M.answer_point_corrected` (61.1)
  - `M.complement_identity_for_records` (82.1: a restatement, as 84.5 says)
  - `M.answer_point_margin_pi_pencil` (10.30: 1.74 bits)
  - B2's `M.rich_lines_at_r_are_torus_lines` (peel §§3, 5): **not re-minted**
  - B2's `M.pointed_base_record_point` (peel 10.1)
  - B2's `M.uniform_weyl_maximum_bound` (per-prime-Pascal 0.1 withdraws the same statement in fold-clock 12)
  - B2's `Q.chord_lemma` (peel §4)
- **Closed:** none. **Quarantined:** 1 (below).

### Confrontations that changed a decision

1. **The bare-evaluation pencil against `M.answer_point_margin_pi_pencil`: REFINE, not supersede.** The peel note's 5.903 C₁ = 2^125.69
   is C₀(1 + λ₂) with λ₂ = 1.906. It would cut the BLS12-381 margin from 1.74 to 1.17 bits and break BN254's 5.542 C₁ by 0.09 bits.
   But peel §4 says "not to be entered in the assembly until the realising line is written down", and closing-proof assembly §5.5
   lists three conditions:
   - (i) a carrier line realising the pencil;
   - (ii) its certificates distinct modulo the prime (a (★′)-type statement);
   - (iii) λ₂ attained.

   The π-pencil's 3.97 C₁ is the census of a realised line. So the new node is a *conditional candidate extremal* with a `refines`
   edge, and the π-pencil node stays LIVE as the known realised extremal. B2's `Q.bn254_rung_8193_attack_candidate` now points
   `about` it. The matching upper bound moved too: the peel note's final 11.42 C₁ (exact τ-fibre bound) `refines` B2's
   `M.linear_type_twisted_layer_cap` (11.72 C₁). If the coordinator prefers the trajectory precedent (hole_placed → π-pencil was a
   supersession), the switch is one `close` on `M.answer_point_margin_pi_pencil`. I recommend waiting for (i)–(iii).
2. **The provenance map (fold-clock 84.5) wired as kin/attest.**
   - Laurent frame → `kin` `M.core2_torsion_coset_form`, `C.manin_mumford` (uses), and B2's
     `K.alggeom.the_exact_half_is_effective_manin_mumford_on_the_witness_hypersurface`.
   - Complement identity → attest of `M.complement_identity_for_records`. It was not minted.
   - Known families → `kin` B2's `M.true_minor_special_subtori`.
   - Pairing lemma → `kin` B2's `M.pairing_lemma_model_minor` (the Schur proof is an independent argument for a different window).
   - Framework-section nodes to wire when their bankers mint them:
     - **§344 / §344.4** (extended Pascal, "rank-one window ⇒ comb") ↔ `Q.rigidity_rank_one_window_implies_comb`,
       `M.subtorus_criterion`;
     - **§345** (hole calculus = the shift lemma; complement identity) ↔ `M.shift_lemma_with_mixed_conditions`. The digest says §345
       carries its own retraction; link it to the 85.1 correction;
     - **§382.3** (first-turn unit C(2ν−1,ν)² ≡ 1) ↔ `M.subtorus_criterion` (its example);
     - **§374** (parity rule) ↔ `M.subtorus_criterion`;
     - **§366.2** (second turn) ↔ `Q.rigidity_rank_one_window_implies_comb`;
     - **§288(i)** (F) ↔ `Q.pair_statement_above_the_horizon`;
     - **§353** (λ₁(𝔭₁₂₈) > 11.31) ↔ already B2's `M.level128_prime_ideal_lambda1`.
3. **The strong linear theorem against the TIV family.**
   - It is TIV on the half-system (weight ≤ 128, stronger than ≤ n/4), proved on average over primes. So `Q.tiv` is updated and
     points `about` it; no new question was minted.
   - `M.tiv_counting_crossing` (heuristic crossing 161.5 per prime) and `M.one_vector_one_prime` are `kin` with fences: the
     provable crossing m < 144 counts candidates against the *number of primes*.
   - `M.subgroup_below_gauss_range` is **refined, not contradicted**. Its "nontrivial bounds need |G| > p^{1/4}" is right for
     Gauss-sum/Stepanov savings. BGK gives a nontrivial but negligible p^{−γ} at every δ > 0 (7·10⁻⁴ bits at the prize). This is
     carried as a fenced `kin` from the new literature node, and `K.lattice.residue_is_blocked_for_stated_reasons` is linked the
     same way. FC-A had flagged this as a possible contradiction: it is wording, not substance.
4. **The energy chain 43.2 → 52.1 [X] → 67.1.**
   - The head form is banked: `M.offdiagonal_energy_bound` and `Q.collision_statement_C12`.
   - There is one tombstone, `M.energy_route_room_diagonal_omitted`. Its `why_closed` records both turns: 52.1 "kept the
     diagonal, route dead"; 67.1 "subtract it". The head `supersedes` the tombstone.
   - The head `refines` B2's `M.second_moment_accident_bound` (framework 392's sqrt(|S| + C) with the 2^8 clumping target). As B2
     asked, (H) and (C12) are `kin` to `Q.sr_square_root_lemma` and `M.second_moment_accident_bound`, with fences saying costume,
     not equality.
5. **"Crystal prime" is not `O.crystal`.** A new object with `NOT O.crystal`, plus `K.method.three_things_are_called_crystal`:
   the census count, the crystal/gas phase of the framing, and the prime class.
6. **B2 merged mid-batch: copies removed.**
   - My R₃ = 3 and pair-plane nodes were dropped in favour of attestations of `M.rich_lines_at_r_are_torus_lines`.
   - The exact-half nodes bind `D` to `O.true_horizon_minor`.
   - My minor object is rescoped to the fold-clock window, with `NOT O.true_horizon_minor`.
   - `M.mass_theorem_horizon_average` (fold-clock 12.2: 2^−103.8 with C(256,126)) `refines` B2's
     `M.almost_all_primes_is_per_pencil_at_level_256` (framework 288: 2^−93.5 with 2^256). The note itself says 12.2 is §288 with the
     hole-set count.
7. **The plain-power-sum error is recorded once.** The ternary-kernel lemma (10.7(ii), retracted 10.8), "four-term" (24.1) and the
   subset-sum form (ratio §7, retracted §8) are one error made three times. This gives one claim
   (`K.coding.the_window_minor_is_quadratic_in_the_locator`), one tombstone, and the correct form
   (`M.horizon_minor_rank_four_quadric`).

### Quarantine (1): the Dirichlet-frequency lemma, fold-clock 26.3

**The lemma is false as stated.** Take |H| = 1, p = 3, f = 1. The hypothesis |H| ≤ log₂p + 1 holds, yet ‖t/3‖ = 1/3 > 1/4 for both
t ≠ 0. The proof has two mistakes:
- it puts p points into 2^|H| boxes assuming only p > 2^{|H|−1};
- two points in a side-½ box differ by < ½ per coordinate, not ≤ ¼.

A side-¼ pigeonhole needs p > 4^|H|. At the horizon even the stated hypothesis fails (log₂ r = 254.86 < 255 = |H| − 1).

**What it affects.** The "2-bit Dirichlet shortfall" (43.5, 45.3, 47.4, 52.2, 56) is narrative, not a step of any [P] result. I did
not bank the lemma. `K.cyclotomic.amplitude_methods_cannot_reach_the_horizon` rests instead on:
- the Parseval floor in moment space (25.3(iii), correct);
- the bulk large spectrum (57.3);
- the per-prime-Pascal 0.1 extreme-value argument.

**What would settle it.** A corrected statement. For example, the antipodal symmetry leaves 128 effective coordinates, and Minkowski
on the frequency lattice looks to give a Weyl sum near 2^126.6 rather than 2^128. That is the banker's arithmetic, not banked.

### The same mechanism under several names

| mechanism | costumes in this chunk | pre-existing / B2 node |
|---|---|---|
| degree-(r−1) wall | fold-clock 12.5, 45.3, 58.2; ratio §4; per-prime-Pascal §3 | `K.coding.moment_method_closed_with_an_exact_criterion` (TERMINAL), `M.accident_polynomial_coefficient_criterion` |
| count = Fourier average = sign balance | 43.1, 52.2, 53.1; BS n = 2 (47.1); PS 0.1 | `M.second_moment_accident_bound`, `M.uniform_weyl_maximum_bound` [X], `M.sa_is_large_values` |
| mass method / divisor bound over primes | 12.2, 49.2, 48.2 (on small vectors), BGK Lemma 3 (57.4) | `M.almost_all_primes_is_per_pencil_at_level_256`, `C.markov_prime_counting`, `M.one_vector_one_prime` |
| torsion cosets / Laurent | 81.2, 83.1, peel "only the torus is rich", ratio §3 | `C.manin_mumford`, `M.core2_torsion_coset_form`, B2's effective-MM claim |
| field-uniformity (F_{q²}) no-go | 10.11, 12.4, 28.2, per-prime-Pascal 0.2, ratio §2, peel 12.4′ | `K.coding.e4_needs_a_characteristic_zero_input` (small-field cousin) |
| "conservation of excess" (two objects, one name) | 10.1 (cost vs entropy) and per-prime-Pascal §1 (height vs minimum) | recorded inside `M.height_excess_conserved_under_fold`; no `K.method` minted |
| ternary vector in the prime ideal | 46.2 (cos² coset mean), 48.1, 57.6, 58.4, 59.2 (theta) | `O.TIV`, `Q.tiv`, `Q.star_prime_ternary_lattice` |

### Contradictions

None live. The two internal retractions are banked as tombstones. The other corrections are banked in their correct form, with the
wrong form named in `holds_when`:
- the shift-lemma "iff" (84.1 → 85.1);
- the c = 3, 4 thresholds (49.3, `8c6d9e74`);
- the structured-census overstatement (23.2 / 39.2 → 54.1);
- the size-only threshold (45 722 at 28.2/70 vs 45 975 from §72's approximation).

### What the chunk says is open

1. **(H) at r**, or (C12) with 12× room. Every known method loses p^γ.
2. **The linear shadow at r.** Is there a ternary half-system vector in 𝔭_r? It is decidable, not certifiable.
3. **The rigidity theorem for the true minor.** The positive-dimensional part is sketched by induction. The non-coset bound |P| ≤ 6
   is stated. The sporadic exact zeros need the 2-adic second turn. The prize-size coset table was never reported.
4. **The pair statement**: averaged two-minor coprimality above the horizon.
5. **(L1)₀**, a characteristic-zero structure theorem plus elimination constants prime to r.
6. **Peel**: the quadratic-type classification, layers ≥ 3, and the base-locus statement at levels 256–1024.
7. **BN254**: open in both directions.

The prize is not proved.

---

## Batch 103 — 2026-10-19: gap backfill 6, merge of banker B8 — the discussion of the core readings (§§0–48, 2026-10-06/08), theorems lane Θ12–Θ60, the mixed-stratum draft


**Sources.**
- `notes/DISCUSSION_core_readings_20261006.md` §0–§48 (2026-10-06 to 10-08; digests DI-A and RF-A). This note had no node in the corpus before this batch.
- `notes/lanes/drafts/DRAFT_refl4_theorems_20261004.md` Θ11.6–Θ60 (2026-10-04/05). The corpus held Θ0–Θ11, and B9 (batch 98) banked Θ61–Θ115.
- `notes/lanes/drafts/DRAFT_mixed_stratum_20261004.md` (06dd051c, 2026-10-05, ungated). I read all of it myself.
- `notes/lanes/drafts/DRAFT_refl4_lucas_20261004.md` L23 (c14b6fb4).

**Provenance.** All 225 provenance tuples carry an anchor that resolves in its blob (`apply_staging.py --anchors`, exit 0, plus a separate pass over every tuple, quarantine included). Every node is at `read_depth: NOTE`. I re-read these sections myself: Θ11.6, Θ17, Θ19.4/Θ21, Θ33, Θ52, discussion §44.3–§45.1, the closing-proof assembly's margin line, and framework §392.

**Formula area.** `refl4`, except the four mixed-stratum formulas. Those are filed `census` beside `M.answer_point_16385_candidate`, because they are not about the reflection certificate. The brief said `refl4`, so the coordinator may refile them.

**Notation.** The discussion lane's `G` is the Pfaffian certificate. Its relation to the theorems lane is `G = Φ = 2G''`, so `v(G) = n + v(G'')`, and `N = n_1`. This is the same identification B9 used, so no second certificate object was minted.

**Banked:**

| kind | count |
|---|---|
| objects | 2 |
| concepts | 2 |
| formulas | 54 (2 closed on arrival as tombstones) |
| claims | 5 |
| questions | 3 |
| literature | 2 |
| steps | 14 |
| attestations | 26 |
| edges on existing nodes | 14 |
| updates | 5 (3 questions, 1 formula, 1 answered question) |
| quarantine | 1 |

#### What was minted

- **Objects.**
  - `O.refl_couple`: `{a, ia}`. Its NOT line separates it from an antipodal pair, which is a merge, and from a sibling pair. It is the framework's and MOD_FOLD's "quarter-turn pair" and the building block of `O.refl_seed`.
  - `O.refl_char2_shadow`: the shadow `T` of Θ33, with `G'' = e_{n_1}^2·T mod (1+i)`. Its NOT line separates it from `O.shadow`, the wall-pair index shadow, which shares the name.
- **Concepts.**
  - `C.clear_at_infinity`: a bounded family has one polynomial for every level, so its valuation is an envelope of lines in `n`.
  - `C.exterior_jet`: merging clusters is a wedge.
  - No existing concept carried either. `C.newton_polygon` and `C.lucas` are used beside them.
- **Galois tower and level-free closure (discussion §41–§44).**
  - `M.square_symmetries_are_galois_over_k`: `C_2 × C_4 = Gal(L/K)`, abelian, not `D_4`.
  - `M.different_of_the_chiral_tower`: `d = 2n + 8`.
  - `M.eisenstein_carry_is_a_quarter_turn`: `(ζ−1)^n = −2i(1+O(π^{n/2}))` and the resonance comparison (U).
  - `M.rung_expansion_needs_subfield_coefficients`.
  - `M.anomaly_coset_law` (MEASURED): `excess = 3n/4 + [H2]·min(2ℓ−8, n/4)`.
  - `M.anomaly_split_double_root` (MEASURED): a deep pair at the non-dyadic depth `n/8+4`.
  - `M.anomaly_certificate_is_level_free`.
  - `M.level_free_valuation_envelope`.
- **The local rules (discussion §45–§48).**
  - `M.exterior_jet_merge_is_a_wedge`, which carries the couple law and the pigeonhole `κ(j)`.
  - `M.lucas_stacking_rule`: a merge costs the chord times the lowest zero bit of the Hasse order.
  - `M.rung_scale_cluster_cost_table`.
  - `M.root_acceptance_rule`: `W_J` is a unit iff `J = {0,1,2,a,b}`.
- **Theorems lane Θ11.6–Θ60.**
  - Two census formulas from Θ11.6:
    - `M.refl4_trace_vanishes_on_68_orbits`.
    - `M.seven_pair_lojasiewicz_census`: `v − P ≤ −4` on all 45,760 orbits.
  - The face programme:
    - `M.face_formula_and_quarter_turn_kill` (refines `M.newton_polytope_face_lemma`).
    - `M.cyclotomic_balance_criterion`.
    - `M.four_hole_law`, the lane's central closed form, with the Cayley cocycle and the Pell-plane bilinear form in its `holds_when`.
    - `M.selection_law_coefficient_formula`, which includes the receded vertex and the root edge.
    - `M.deep_hole_divisor_descent`.
    - `M.receded_face_schur_character`.
  - The 2-adic side:
    - `M.content_law_over_gaussian_integers` (refines `M.horizon_valuation_reduced`).
    - `M.couple_chord_law`, merged with discussion §23.5's gauge form and H10's two-hole limit.
    - `M.reflection_shadow_formula`, which includes the "content is never one" result of Θ36.
    - `M.rank_one_lattices_are_shallow`.
    - `M.collapse_law`.
    - `M.hole_sum_is_merge_invariant`.
    - `M.hole_sum_is_a_galois_trace`, which also attests discussion §33.2.
    - `M.deep_pair_rigidity`.
    - `M.relation_free_valuation_window`: Θ53 and Θ54 merged.
  - The rest:
    - `M.certificate_norm_is_a_graeffe_iterate`.
    - `M.finite_field_equivalence_frobenius_is_quarter_turn`.
    - `M.certificate_at_the_total_collision`.
- **Discussion §0–§40.**
  - The archimedean side:
    - `M.polar_divisor_lemma`.
    - `M.corner_weights_are_odd_spectrum` (refines the four-hole law).
    - `M.deep_hole_value`.
    - `M.cube_identity_fails_on_antipode_free_sets`.
    - `M.flat_cosets_are_never_real`.
    - `M.odd_power_sums_are_flat_on_mechanisms`.
  - The characteristic-2 / 2-adic side:
    - `M.pfaffian_form_of_the_reflection_certificate`, the base of the whole committee machinery.
    - `M.char2_certificate_never_cancels`: the beats theorem.
    - `M.one_series_newton_polygon`.
    - `M.forced_zero_dimension_count`.
    - `M.q_integer_depth_lemma`.
    - `M.two_point_reduction`.
    - `M.swap_law_twin_committees`.
    - `M.couple_row_law`.
    - `M.rotation_polynomial`.
    - `M.hole_free_pfaffian`, which includes the five-point chord product.
- **Mixed stratum (all MEASURED, except the generating function, which is PROVED as a counting identity).**
  - `M.mixed_stratum_twist_decomposition`.
  - `M.mixed_stratum_pin_rule`: necessity [P]; sufficiency [T] at n′ = 16 and [M] at n′ = 32.
  - `M.mixed_stratum_per_skeleton_law`.
  - `M.mixed_stratum_skeleton_generating_function`: `(1+3y+y²)^{K−1}`, with only the exact n′ = 16 value of LB.
- **Claims (5).**
  - `K.cyclotomic.coarsest_anomaly_family_is_zero_free_at_every_level`: the first family closed at every level. The ×5-twin reading is noted as level-specific.
  - `K.cyclotomic.the_total_collision_expansion_cannot_decide_core2`: a route closed.
  - `K.cyclotomic.forced_zeros_are_axis_mirror_pairings`: chirality is the hypothesis that removes the forced zeros.
  - `K.cyclotomic.merge_rigidity_is_proved_for_block_balanced_and_two_block_families`.
  - `K.cyclotomic.characteristic_two_leaves_only_the_horizon` (DERIV).
- **Questions (3 new).**
  - `Q.mixed_stratum_reopens_the_answer_point`.
  - `Q.every_reflection_zero_is_a_mirror_pairing`: (Z), (SQ), (MR) in geometric form, (Z1), (Z2′).
  - `Q.archimedean_positivity_route`: Route B, the crowd lemma, the winning weight, the couple descent, and the seat lemma's thresholds.
- **Literature (2).**
  - `L.valuation_theorems_transplanted_to_the_reflection_certificate` (PARTIAL): Stickelberger, Ax–Katz and Adolphson–Sperber, re-proved on the page.
  - `L.okada_generalised_schur_p_function` (PARTIAL): a precise reference that was not fetched.

#### The two items that needed care

**(1) The mixed-stratum draft.** It is not resolved here.
- *Banked as measured facts on the level-2 line (rate ½):*
  - the twist decomposition (mirror ∪ mixed gives every twist γ at both conductors);
  - the pin rule;
  - the per-skeleton law;
  - the generating function.
- *Kept out of LIVE formulas on purpose.* The draft's LB values at n′ = 32, 64 and 128 (5.67, 492 and 1.02e6 C_1, i.e. 2^143.08) rest on sampled admissibility. A LIVE number "2^143.08 against B" would read as contradicting the LIVE `M.answer_point_margin_pi_pencil` (1.74 bits), even though the two are on different objects until the level transfer is proved. These values sit only in `Q.mixed_stratum_reopens_the_answer_point`.
- *The question.*
  - `about`: `M.answer_point_corrected`, `M.answer_point_16385_candidate`, `M.answer_point_margin_pi_pencil` and `O.rung`.
  - `asks`: the conjecture, with its four conditions.
  - `settled_by`: the draft's direct check (sample pin-admissible configurations at n = 256, confirm each is a certificate, estimate distinctness by collisions), then the transfer.
  - Two leads are noted there without being resolved. FINAL_IDEAS §2 is a one-step inclusion. Framework §392/§394 descends a one-class line at rung 8193 to level 256 at rung three. Whether that covers the ns1011 T2 line is not examined.
  - `kin` edges go to `K.method.two_sizes_are_not_a_trend` (the draft turns that lesson against the reversal itself), `K.coding.the_live_risk_is_that_safety_at_8193_may_be_false` and `K.coding.tower_invariance_refutable_half_holds`.
- *The quarantine entry* records the draft against the spine, with five anchored tuples: the draft §7 and §6, the closing-proof margin line, framework §392 and image note §42's "un-refuted".
- *Nothing LIVE contradicts anything LIVE.* No `contradicts` edge was drawn, and no existing answer-point node was touched.

**(2) Θ11.6.**
- `Q.refl4_trace_never_vanishes` is set `answered: true`, with `answered_by: M.refl4_trace_vanishes_on_68_orbits`, a `status_note`, and an ANSWERED line appended after B9's CONTEXT line.
- The trace vanishes on 68 seven-pair orbits at n = 64 where `G'' ≠ 0`.
- `M.refl4_trace_criterion_normalised` is refined in two ways:
  - a `refines` edge from the new MEASURED formula, which narrows its use as a decision procedure while leaving its implication intact;
  - a STATUS sentence appended to its payoff.
- The superseded `M.refl4_trace_criterion` cannot take a support edge, so it was left alone.

#### Attested, not minted

| existing node | restated at |
|---|---|
| `M.certificate_in_horizon_field` | §41.2 (`g = G/c(ζ) ∈ K`), §41.3 (`v ≡ 4 mod 8` via `e(L/K) = 8`), §20.2 (mirror parity) |
| `M.antipodal_merge_rule` | discussion §24 II.1 (four-hole proof); Θ17.4 / Θ26.4 (merge additivity `v = 8 + v(rest)`) |
| `M.antipodal_pair_is_a_shear` | discussion §39.1 (Pell-ladder proof by Pythagoras, `y² + w² = 4`) |
| `M.committee_parity_law` | §24 IV.3 (sieve theorem), §38.5 (five-point lemma), §38.6 (parity law), §26.4 (sieve at every radius) |
| `M.five_pair_factorisation` | §23.3 (five-point theorem), Θ49.4 (unit theorem: 20 = 4n_1), Θ32 (pair-sum law) |
| `M.chord_two_trees` | Lucas L23.1 (`v(y_l − y_i) = 2^{v_2} + 2`, the 20 as the twenty 2's of the inverse-pair factors) |
| `M.hole_sum_elementary_function` | Θ24.2 (first section of that number) / Θ50.1, the residue identity: the same Lagrange-average formula at a = 2 |
| `M.exact_fold_sheet_hadamard` | Θ12 (lifts of a fold are a Walsh transform) |
| `M.certificate_norm_times_trace` | Θ57.0 |
| `M.core2_torsion_coset_form` | Θ60.1; H14.1 (mechanism ⇔ wall) |
| `M.ladders_are_pell_coordinates` | §11.1 (Pell norm = hole content); H6 (Pell pole = relativistic sum) |
| `M.diagonal_certificate_at_the_hole` | §11.1 (all points at ζ_8) |
| `M.pell_fold_is_a_norm` | §17.2 (Graeffe `P_C(Y)P_C(−Y) = ±P_{C²}(Y² − 2)`) |
| `M.horizon_valuation_eisenstein_tree` | §22.6 (leaves `v_L(Z) = min_S(...)`) |
| `M.horizon_valuation_reduced` | §9 (coefficient space D) |
| `M.certificate_lagrange_identity` | §20.4 (`Δ = W² − G² = −4N(Q_1F)`) |
| `M.corner_form_at_the_pell_poles` | §13.3 (three-term skewness form) |
| `M.squaring_carry_one_turn` | §36.1 (fold law `d ↦ min(2d, d + n)`) |
| `M.fold_basis_depth_frame` | §41.4 (`ε_{j+1}² = ε_j − 2ε_{j+1}` is its `π_i² = 2π_i − π_{i+1}`) |
| `M.byte_field_alignment` | §23.2 / §38.4 (committee form) |
| `M.parity_polynomial_fourth_power` | §27.1 (`G(iX) = −G(X)`, `G_n = ζ_n H(ζ_{n/2})`) |
| `M.newton_polytope_face_lemma` | Θ11.6 (exact support of Φ_7 confirms the vertex structure) |
| `K.cyclotomic.galois_group_cannot_see_the_second_digit` | §41.8 (Galois alone cannot exclude accidental zeros) |
| `K.cyclotomic.the_circle_alone_cannot_prove_core2` | H12.4 (no purely metric statement), §21.3 (no rotation-invariant template) |
| `K.cyclotomic.two_is_the_only_prime_with_structure` | H13.4 (the imaginary does not protect primes) |
| `K.cyclotomic.core2_is_proved_on_five_infinite_classes` | Θ60.3 (antipodal degeneration, the earlier form of the free-coordinate class) |

#### Confrontations that changed a decision

1. **The merge rule.** B9's note asked for attestation onto `M.antipodal_pair_is_a_shear`. The corpus also holds the plain rule as `M.antipodal_merge_rule` (framework), which the shear `refines`. I split the texts by form: statements of the plain rule and its valuation (`8 + v(rest)`) go to the merge-rule node, and §39.1's Pythagoras proof goes to the shear. Nothing was minted.
2. **The committee expansion is already banked.** `M.byte_field_alignment` (B9, MOD_FOLD) carries "the exact Pfaffian committee form". So the §23.2/§38.4 expansion was attested there, and a step `M.pfaffian_form_… → M.byte_field_alignment` now records where it comes from.
3. **Lucas L23.1 is the framework's chord identity.** It is the chord identity `M.chord_two_trees` at chiral points (`k_i + k_j ≡ 2 mod 4`). The "20" of the five-pair law is `v(U_S) = 20` there. I attested it rather than minting it. L23.2 (the law is a cancellation, not a product) and L23.3 (a twelve-node interpolation, retracted the same day and never committed) are left in the note.
4. **The receded face, the hole-free Pfaffian and the five-point chord product are one symmetric function.** That function is `s_21(X)s_21(1/X) − (P_1P_{−1} − 1)²`, i.e. `|s_21|² − (|P_1|² − 1)²` on the circle. The three frames are Θ18.2, discussion §35.2 and §38.3, and `H_5 = ∏(x_i + x_j)` agrees across them. The two normalisations are not compared on either page, so they are two nodes joined by `kin` with a fence, not `equivalent-to`.
5. **The excess bound has a home.** `Q.refl_depth_bound` already holds the framework's excess-bound lineage (`2n − 16` [X], the content bound [X], (S) and (U)). The discussion lane's lineage was appended to it instead of minting a question for (R′): (P) → (R2), (E), (U) → (R) [X] → (R′) and the sum rule. It also gained `kin Q.seed_excess_bound`, the MOD_FOLD costume of the same bound. (R) was banked as a REFUTED tombstone (`M.excess_bound_r_one_carry`, killed_by 4596b4f9), because "bounded by one carry" is the natural reading of the coset law.
6. **Fold ladder and fold law.** The fold-ladder identity (§41.4) and the fold law (§36.1) are both already in the framework nodes. Only the Eisenstein / quarter-turn carry was minted.
7. **Chirality's identity half is banked; its zeros are new.** `G(iX) = −G(X)` is `M.parity_polynomial_fourth_power`, so it was attested. The mixed-set zeros are new, and they carry `K.cyclotomic.forced_zeros_are_axis_mirror_pairings`.
8. **Θ60.2 is false as worded.** Read literally, it fails at n_1 = 7, because two disjoint antipodal pairs reduce Φ_7 to Φ_3 = 0. The intended reading ("no admissible positive-dimensional torsion coset") is written into the `Q.vanishing_patterns_of_phi7` update. No question was minted.

#### Closed on arrival (tombstones; no pre-existing node is closed)

- `M.excess_bound_r_one_carry`: REFUTED by discussion §45.0 (4596b4f9), with counterexamples of excess n + 16 at n = 64 and n + 8 at n = 128.
- `M.klein_free_receded_factors_nonvanish`: REFUTED by Θ18.6.2 (fedd4b2b). It fails as `3e_3 − e_1e_2 = 0` on `{1, ζ_8, ζ_8³}`.
- *Other in-chunk [X] items*, banked in their surviving form with the retraction written into that form's `holds_when`:
  - Θ14.1 μ_16 reduction (in `M.cyclotomic_balance_criterion`);
  - Θ18.6.3 slicing dichotomy (in the merge-rigidity claim);
  - Θ24.3 rank-one hyperplane (in `M.rank_one_lattices_are_shallow`);
  - Θ46.3 one-coordinate injectivity (in `M.hole_sum_is_merge_invariant`);
  - the ×5-twin reading (in `M.anomaly_coset_law` and the anomaly claim);
  - §23.2's conditional Pfaffian, promoted by §32;
  - §31.3's quad-tie baseline (not banked).

#### The same mechanism under several names

| mechanism | costumes (date, frame) | link |
|---|---|---|
| one polynomial for every level | resultant `g_K(z)` (CORE2, 10-08); one series `GG(s) = g_K(1+s)` (disc. §26); level-free `Ψ(U,W)` over ℤ[ζ_16] (§44.1); envelope "clear at infinity" (§44.4) | `C.clear_at_infinity`, `kin` ×3 |
| the antipodal merge | four-hole proof (§24); Pell-ladder Pythagoras (§39.1); merge additivity +8 (Θ26.4); invariance of H after dividing by ∏c (Θ45); the shear (MOD_FOLD) | attestations + `kin` |
| a couple costs its hole content / half a carry | chord law (Θ26.5); kernel regauge (§23.5); two-hole edge law (H10); row law `(1−i)o + (1−i)²e` (§40); couple law in exterior jets (§45.2) | `O.refl_couple`, one node for the first three, `kin` between chord, row and jet |
| `\|s_21\|² − (\|P_1\|²−1)²` | receded Schur face (Θ18.2); hole-free Pfaffian (§35.2); five-point chord product (§38.3) | `kin` with fence |
| the certificate is a quarter-turn trace of one hole term | Galois trace `Tr_{K/K_0}(W_{h_1}ρ(h_1))` (Θ49); `8G = (1−τ_0)(1+τ_0²)T` (§33.2); `G = A − σA` (MOD_FOLD) | one node, attested twice; `kin` |
| a depth of `2^{v_2(u−1)}` | ramification number of `σ_u` (§41.4); q-integer depth lemma (§31/§33.1); the framework's tick/click/turn | `kin` ×2 |
| characteristic-2 shadow | `T` mod (1+i) (Θ33); Gram model `σ(X)` (§23.4); perfect square over F_2 (Galois lane); `G = x²P(x⁴)` (framework) | `O.refl_char2_shadow`, `kin` ×2 |
| flatness against a Galois-invariant bound | cube identity (§19.4); `s ≠ 0` for r ≥ 6 (H15.6); odd power sums flat on mechanisms (§21.2); `M.galois_energy_is_a_pair_count` (Sept, wall pairs) | a step via `C.archimedean_growth`, `kin` |
| the root relation `σ_{c′} = σ_c^{−3}` | root edge `2i^{n_1}(1−u)` (Θ24); blocking relations of the descent (Θ21); deep blocking edges (Θ76+) | `kin` ×2 |

#### Contradictions

None live. The one unresolved tension is the mixed-stratum draft against the answer point. It is quarantined and asked as a question, and it is not banked as a LIVE number.

#### What the chunk says is open

- **(R′)** and the sum rule: route ties do not stack to a full carry. Also the mixed-order leading term (§46.4), and whether the cascade stops at one carry for general shapes (§42.5).
- **(E)** e < 2n_0 and **(U)** at a resonance (§26.6).
- **(Z1)** no straddling radical, and **(Z2′)** `s_21(Y) ≠ 0` on chiral sets.
- The sibling-tie lemma (§29.6).
- The crowd lemma, the winning-weight bound and the couple descent (Route B).
- Route A's uncharged-relation slices (H15.8).
- The realisable killed-flat lemma (Θ18.6), and Θ60.2 in its intended reading.
- The finite window `4 ≤ d ≤ v(rest) + C(n_1)` of deep-pair rigidity.
- The domino obstruction (Θ58.4), and the effective p in the finite-field equivalence (Θ59.2).
- The mixed-stratum conjecture and its four conditions.

The prize is not proved.

#### Left out, with reasons

*Framings and dictionaries:*
- the orbifold / Chebyshev dictionary (§2);
- the SO(3) character with the Adams route (§3);
- the technique scan (§4);
- the Euler-spiral miniature (§7, H7);
- the topology of the wall (H4);
- the rapidity "no sign law" (H13.1);
- the nested-radical Gray code (H13.2);
- ω-circulant Plancherel (H13.6);
- the Viète bridge (§22.2);
- the share law (§23.1).

*Superseded within the chunk or recorded elsewhere:*
- the window (P) (§23.6, §25.5);
- the cascade cap 3.5ν_max (§28.3, kept as a number in the `Q.refl_depth_bound` STATUS);
- the thin sieve for `s_21` and the quad-tie law (§29, §31.3′);
- the even-case frequency, the staircase polynomial and the tree-matching sieve (§24 IV.4–5, §27.4);
- the unit Wronskian (§28.1);
- the parking leading monomial and the E_4 template (§18.2, §21.5–21.6);
- the amphitheater (H11);
- hole expansions (§35.5);
- the anomaly node cascade (§37.4).

*Theorems lane:*
- Θ13 (the defect-ratio form, `kin` to `M.refl4_closed_form` in content);
- Θ16 (Pell product form);
- Θ22 (curve-branch coverage law);
- Θ25 (law of scales);
- Θ37–38 (third digit and τ-commutator; the third digit is noted in the shadow formula);
- Θ47–48 (hyperbolic forms);
- Θ50 (domain transfers);
- Θ55–56 (illustrations, per Θ56.0);
- Θ59.3–5 (the first-order zero-displacement law).

*Literature quoted from memory and marked "to verify"* (the orbifold dictionary, Hurwitz–Markov, the circulant-Hadamard template) was not banked.

#### For B7 (KUMMER_TRACE_POINT_FORM, same lane): my minted ids, for reconciliation

- **Objects and concepts:** `O.refl_couple`, `O.refl_char2_shadow`, `C.clear_at_infinity`, `C.exterior_jet`.
- **Questions:** `Q.mixed_stratum_reopens_the_answer_point`, `Q.every_reflection_zero_is_a_mirror_pairing`, `Q.archimedean_positivity_route`.
- **Literature:** `L.valuation_theorems_transplanted_to_the_reflection_certificate`, `L.okada_generalised_schur_p_function`.
- **Claims:**
  - `K.cyclotomic.coarsest_anomaly_family_is_zero_free_at_every_level`
  - `K.cyclotomic.the_total_collision_expansion_cannot_decide_core2`
  - `K.cyclotomic.forced_zeros_are_axis_mirror_pairings`
  - `K.cyclotomic.merge_rigidity_is_proved_for_block_balanced_and_two_block_families`
  - `K.cyclotomic.characteristic_two_leaves_only_the_horizon`
- **Formulas:**
  - **Galois tower and level-free closure:**
    - `M.square_symmetries_are_galois_over_k`
    - `M.different_of_the_chiral_tower`
    - `M.eisenstein_carry_is_a_quarter_turn`
    - `M.rung_expansion_needs_subfield_coefficients`
    - `M.anomaly_coset_law`
    - `M.anomaly_split_double_root`
    - `M.anomaly_certificate_is_level_free`
    - `M.level_free_valuation_envelope`
    - `M.excess_bound_r_one_carry` [X]
  - **Local rules:**
    - `M.exterior_jet_merge_is_a_wedge`
    - `M.lucas_stacking_rule`
    - `M.rung_scale_cluster_cost_table`
    - `M.root_acceptance_rule`
  - **Θ-lane census and faces:**
    - `M.refl4_trace_vanishes_on_68_orbits`
    - `M.seven_pair_lojasiewicz_census`
    - `M.face_formula_and_quarter_turn_kill`
    - `M.cyclotomic_balance_criterion`
    - `M.klein_free_receded_factors_nonvanish` [X]
    - `M.four_hole_law`
    - `M.selection_law_coefficient_formula`
    - `M.deep_hole_divisor_descent`
    - `M.receded_face_schur_character`
  - **Θ-lane 2-adic side:**
    - `M.content_law_over_gaussian_integers`
    - `M.couple_chord_law`
    - `M.reflection_shadow_formula`
    - `M.rank_one_lattices_are_shallow`
    - `M.collapse_law`
    - `M.hole_sum_is_merge_invariant`
    - `M.hole_sum_is_a_galois_trace`
    - `M.deep_pair_rigidity`
    - `M.relation_free_valuation_window`
    - `M.certificate_norm_is_a_graeffe_iterate`
    - `M.finite_field_equivalence_frobenius_is_quarter_turn`
    - `M.certificate_at_the_total_collision`
  - **Mixed stratum:**
    - `M.mixed_stratum_twist_decomposition`
    - `M.mixed_stratum_pin_rule`
    - `M.mixed_stratum_per_skeleton_law`
    - `M.mixed_stratum_skeleton_generating_function`
  - **Discussion archimedean side:**
    - `M.polar_divisor_lemma`
    - `M.corner_weights_are_odd_spectrum`
    - `M.deep_hole_value`
    - `M.cube_identity_fails_on_antipode_free_sets`
    - `M.flat_cosets_are_never_real`
    - `M.odd_power_sums_are_flat_on_mechanisms`
  - **Discussion characteristic-2 / 2-adic side:**
    - `M.pfaffian_form_of_the_reflection_certificate`
    - `M.char2_certificate_never_cancels`
    - `M.one_series_newton_polygon`
    - `M.forced_zero_dimension_count`
    - `M.q_integer_depth_lemma`
    - `M.two_point_reduction`
    - `M.swap_law_twin_committees`
    - `M.couple_row_law`
    - `M.rotation_polynomial`
    - `M.hole_free_pfaffian`
- **Likely touch points with the KUMMER note.**
  - Its (W*)/(U_lin) material belongs on `Q.seed_excess_bound`, which `Q.refl_depth_bound` now links to by `kin`.
  - Any "excess bounded by one carry" statement should check `M.excess_bound_r_one_carry` [X] first.
  - Kummer-tower / Cayley-cocycle identities: the Θ30 cocycle is inside `M.four_hole_law`'s `holds_when`.

#### For the coordinator

1. **The mixed-stratum draft (quarantined).** It is the one item in this chunk that bears on the headline number. The cheapest settlement is the draft's own [M] check at n = 256.
2. **The mixed-stratum area.** The four mixed-stratum formulas are filed `area: census`, not `refl4`. Refile them if the brief's `refl4` was meant literally.
3. **Over the formula budget.** There are 54 formulas, above the 15–40 aim, from two digests with about 190 entries. I merged where the entries were one identity:
   - Θ33 + Θ36;
   - Θ53 + Θ54;
   - Θ17 + Θ30 + §16.3;
   - Θ17.3 + Θ23 + Θ24;
   - Θ26.5 + §23.5 + H10;
   - §19.4 + H15.6;
   - §35.2 + §38.3;
   - §45.1–45.3;
   - §46 + §45.4.
4. **The merge rule is held by two nodes.** `M.antipodal_merge_rule` and `M.antipodal_pair_is_a_shear` both hold it, the shear refining the rule. I attested to both, split by form. This deviates slightly from the brief's "attest onto the shear".
5. **Two identifications are left as readings.** `O.refl_char2_shadow`'s identification with the discussion lane's σ(X), and the receded face against the hole-free Pfaffian, are `kin` only. A one-line normalisation check in the notes would upgrade either to `equivalent-to`.

---

## Batch 104 — 2026-10-19: gap backfill 6, merge of banker B7 — the Kummer trace and point form (2026-10-11/12)

**Applied at merge (coordinator).** B7 staged while B5 (batch 99) was unmerged and held its links to B5's ids aside; applied here: the Gram identity `implies` the Vandermonde-sum law (`M.vandermonde_sum_law` upgraded MEASURED → PROVED, `333fec63`), B5's tombstone `M.excess_bound_2n_minus_16_every_N` attested with claim 6 rather than minted twice, and seven `kin` links (U_lin ↔ Lemma U, Theorem U ↔ Lemma S, the dilation law ↔ the dilation identity and the octave rule, committee orders ↔ the multiplicity of one, the cyclotomic multiplicity ↔ the merge rule, the box committee sum ↔ the Vandermonde skeleton). **A node from this backfill refuted inside it:** B9's `M.lift_part_order_bound` (`u ≤ n + 4` uniformly, LIVE CONJ since batch 98) is REFUTED by the exhaustive birth-level rows (`u = 140` at `(64, 11)`, `108` at `(64, 13)`, `148` at `(128, 27)`; `015e443b`; framework §178's matching [X]); successor `M.lift_part_linear_birth_bound`. Nothing rested on it. Same lesson as batch 96: a CONJ banked from one lane can be closed by the next lane's [X].


**Source.** `notes/KUMMER_TRACE_POINT_FORM_20261011.md`, all of it (§0–§27.11, 2026-10-11/12, about 160 commits `51dfe8c7 … accc0ded`), through digests KU-A (lines 1–3622) and KU-B (lines 3623–end). Two anchors point into `notes/ANTIPODAL_POSITIVITY_20261012.md` (`1e5d4b63`), which owns some retractions. Every provenance tuple carries an anchor that resolves in its blob. All 205 digest anchors were re-pinned before building; `apply_staging.py --anchors` exits 0, and a planted bad anchor and a planted dangling edge were both caught, so the check is live. All nodes are `read_depth: NOTE`. I re-read these myself: §0, Theorem 1 with its Kummer reading, §8, the Theorem U statement and status, §27.8's opening (units, rows, claim 6), the freeze and top-law blocks, the half-turn lemma with its (W*) sentence, the Pauli-count block, the §27.10 index, and framework §§60 and 178 for the cross-references. Formula area `kummer`. Builder: `SCRATCH/work_B7/build.py`.

**One object, two notations.** The note's `G = Φ_N(x_1, …, x_N)` is the reflection certificate, `Φ = 2G''` of `O.refl_certificate` up to a unit, so `v(G) = v(G'') + n`. Its `N` is `n_1`. This is the same identification B9 made for CORE2 and MOD_FOLD, so every formula binds `G` to the existing object. Two new objects were needed:
- `O.integer_lift_polynomial` (`B_J`). This is the one-variable integer polynomial at *unreduced* integer lifts. The freeze, the kink criterion, the half-turn lemma, lemma (F) and the tropical FRI rule are all stated on it.
- `O.box_committee_sum` (`σ_m`, `τ_m`, `U_5` of the boxcar points over F₂). This is the polynomial whose order is the skeleton.

**Banked: 2 objects, 1 concept, 39 formulas (1 a tombstone on arrival), 8 claims, 3 questions, 14 steps, 8 attestations, 7 edges on existing nodes, 4 question updates, 1 closure of a pre-existing node.**

- *Concept.* `C.two_adic_stieltjes`. No registered concept carried an S-fraction or positivity mechanism. The nearest ones are `C.mahler_moments` (moments) and `C.newton_polygon` (convexity), and neither is the interlacing.
- *The Kummer trace (§§0–9), 5 formulas.*
  - `M.hole_form_kummer_trace`: G is the trace over the cyclic quartic Kummer extension Q(ζ_2n)/Q(ζ_n/2). G = 0 iff y₀ = 0.
  - `M.window_four_power_sums`, which `substitutes-into` the hole form.
  - `M.point_form_cauchy_weights`.
  - `M.five_point_hole_frame_closed_form`. It has a step to `M.five_pair_factorisation` via `C.kummer`. That is a third, binary route to the five-point law, independent of the Pfaffian and Taylor routes.
  - `M.integer_polynomial_cyclotomic_nondivisibility`: (Core₂) ⟺ s^{n/4} + 1 ∤ Φ_a(s). There is a step from the hole form via `C.deck_descent`.
- *The characteristic-2 skeleton machine (§§10–27.7), 13 formulas.*
  - Building blocks:
    - `M.char2_staircase_hankel_form`: Lemma A, the three-term identity and condensation.
    - `M.fold_parent_square_plus_sine`: the master identity, with the chord law and the trigonometric dictionary.
    - `M.atom_law_submask_expansion`.
    - `M.valuated_code_weight`: Lucas weight, W_even, and the accident split.
    - `M.cherry_closed_floor`.
    - `M.restriction_ideal_of_openings`.
  - Laws:
    - `M.square_wave_law_seven_points` (Theorem U, two proofs; its `holds_when` carries the N = 9 and N = 17 failures).
    - `M.uniform_law_W_even` (PROVED under an odd least-family count; the general case is CONJ in `holds_when`).
    - `M.skeleton_dilation_law` (one fold doubles the skeleton and adds the sine bit).
    - `M.box_order_equals_geometric_order` ((Γ), CONJ, with Theorem 27.18 and the Lucas formula proved).
  - The squeeze side:
    - `M.committee_sum_moment_collapse`.
    - `M.committee_sum_order_is_a_root_multiplicity`.
    - `M.tropical_committee_gluing` (MEASURED: its proof lemma was refuted).
- *The bridge, lift side (§27.8), 6 formulas.*
  - `M.lift_part_linear_birth_bound`: (U_lin), CONJ with the rows as evidence.
  - `M.lift_flag_chain`.
  - `M.excess_is_the_distance_to_one_root`.
  - `M.quarter_turn_pair_trichotomy`.
  - `M.cos_sin_gram_minus_skeleton_square`.
  - `M.weighted_single_cluster_law`: tombstone, REFUTED, killed by `bd96c6e7`.
- *R2, the squeeze in characteristic 2, 5 formulas.*
  - `M.squeeze_stabilises_to_char2`: u = d(J), and B/2 = x u^{2N+1} Λ².
  - `M.two_adic_stieltjes_property` (CONJ, with evidence and an explicit "fails for random points").
  - `M.first_stieltjes_coefficients_integral` (g₁, g₂ proved; it `specializes` the conjecture).
  - `M.stieltjes_implies_the_squeeze` (the implication is proved for every odd N).
  - `M.twist_is_the_euler_derivative` ((Tw-formal) is a theorem).
- *R1 and the certificate polynomial, 8 formulas.*
  - `M.certificate_mod2_is_a_pell_wronskian` (top law, given the §60 degree structure, as the note says).
  - `M.frozen_excess_above_the_birth_window`.
  - `M.kink_cluster_criterion`.
  - `M.half_turn_parity_lemma`.
  - `M.antipodal_pair_cyclotomic_multiplicity` (MEASURED; the lower bound is proved).
  - `M.lemma_F_for_odd_attainment_seed_births` (proved at n ≥ 128).
  - `M.tropical_fri_rule`.
- *Link (C), 3 formulas.* `M.no_carry_below_three_quarter_turn` (Theorem A, Proposition B, Corollary T), `M.witt_split_of_the_committee_sum`, `M.char2_collision_identity` (Theorem C2).
- *Claims (8).* One per section group:
  - `K.cyclotomic.the_kummer_trace_forms_keep_the_cancellation`
  - `K.cyclotomic.the_skeleton_half_closes_and_the_lift_half_does_not`
  - `K.cyclotomic.the_lift_part_is_no_determinant_carry_or_quadratic_form`
  - `K.cyclotomic.no_symmetry_separates_the_root_from_the_root_of_unity`
  - `K.cyclotomic.the_squeeze_reduces_to_the_two_adic_stieltjes_property`
  - `K.cyclotomic.kink_accidents_are_confined_and_odd_attainment_births_are_closed`
  - `K.complexity.core2_at_fixed_n_points_is_a_finite_computation`
  - `K.method.two_traces_are_called_the_trace_of_the_certificate` (the naming hazard the readers flagged)
- *Questions (3 new).* These are the note's three named open fronts that no existing question covered.
  - `Q.doubly_cancelling_kinks`: R1's residue, (DK), and nonvanishing at kinks.
  - `Q.two_adic_stieltjes_property`.
  - `Q.link_C_beyond_three_quarter_turn`: the band law, (C_lin)/(C_sign), Witt-tie.
- *Updated, not duplicated.* Four questions got dated STATUS or CONTEXT appends: `Q.core2`, `Q.seed_excess_bound`, `Q.vanishing_patterns_of_phi7` and `Q.refl4_trace_never_vanishes`.
  - (U_lin) and the uniform-in-N lift question went into `Q.seed_excess_bound`, not into a new question.
  - The early [C]s of §5 (a ramification-break bound for Tr_{K/k}; the octave rule through the octic extension) were superseded in method by §27.8 within a day. They are carried in the hole form's `holds_when`/payoff and not minted.

**Closed: one pre-existing node.**
- `M.lift_part_order_bound` (B9, merged in batch 98, LIVE CONJ: "u ≤ e·n/2 + 4 at a seed's birth … lemma (U) u ≤ n + 4 uniformly in N") is now **REFUTED**.
  - `killed_by` is `015e443b` and `superseded_by` is `M.lift_part_linear_birth_bound`.
  - The note's exhaustive level-64 rows are each "a seed at its birth level" (I read the table at the source).
  - They give u = 140 at (64, 11), 108 at (64, 13) and 148 at (128, 27).
  - Claim 6 marks "(U) u ≤ n + 4" `[X]` for N ≥ 11, and the framework note's §178 carries the matching `[X]` ("Link (U) as stated, u ≤ n + 4, holds for N ≤ 9 only").
  - The seven- and nine-point data the bound was read from stand.
  - Nothing rests on it by a support edge (checked: there are no incoming edges or steps; `Q.seed_excess_bound` lists it only in `about`).

**Attested, not minted (restatements found in the confrontation).**

| existing node | restated at |
|---|---|
| `M.antipodal_pair_is_a_shear` | Cor 2.1, `G(X ∪ {x, −x}) = −(x² + x^{−2})²G(X)`. (x² + x^{−2})² = h² with h = 2 − η², "in two lines" from the hole form |
| `M.committee_parity_law` | Cor 7.2, the binary proof of v(G₅) = n + 20 + E |
| `M.byte_field_alignment` | §27.8 alignment law: u ≡ skeleton mod 8, and u = 0 on aligned skeletons. This is the same law, proved through the quarter turn's channel lemma instead of term by term |
| `M.horizon_valuation_reduced` | Theorem A (Newton criterion, `c49a4a70`) and the "one fixed polynomial" Newton form (`333fec63`) |
| `M.five_pair_factorisation` | ten-chord divisibility, B₅ = Π(X_i + X_j)·2M₁/(X₀⋯X₄)⁸ with the same 452-term cofactor; the char-2 R₅ with ord 20 |
| `M.open_pair_decomposition` | lemma (F)'s Möbius inversion c_A = Σ_{B⊆A}(−1)^{\|A−B\|}W^B around the antipodal locus |
| `K.cyclotomic.two_is_the_only_prime_with_structure` | no single odd modulus certifies G (2 of 31 nonzero certificates at level 32 are divisible by 3) |
| `K.cyclotomic.refl4_target_is_the_point_not_the_annulus` | the exhaustive level-64 rows, N = 7…15: no certificate vanishes |

**Confrontations that changed a decision.**
1. *The (W*) link B9 asked for.* Line 5204 says the half-turn lemma "proves the inequality of (W*) of §178" on kinks with a least odd offset o* ≤ n/2. Framework §178 itself has no displayed (W*). It is the campaign's name, and B9's `M.W_star_seed_cap` is that statement.
   - I banked `M.half_turn_parity_lemma —refines→ M.W_star_seed_cap`, with the note's sentence as provenance.
   - `verified_how` says plainly that reading "polygon value" as "depth of the fully open piece" is the note's identification, not mine.
   - `Q.seed_excess_bound` gets an `about` edge and a STATUS append.
2. *Two traces.* `M.refl4_trace_criterion_normalised` is Tr_{L/Q}(Z): one integer, a sufficient condition. The hole form is Tr_{K/k} over the quartic Kummer extension, and it is an iff.
   - The separation is written into the hole form's `holds_when` (an explicit NOT), on a `kin` edge with a fence, and in a `K.method` naming claim.
   - `Q.refl4_trace_never_vanishes` gets CONTEXT, not a change of question.
3. *"Excess".* It is the 2-adic depth v(G) − (4N + n + E_min), NOT `O.Exc`. Every formula that uses it says so in `holds_when`.
   - I did not mint an excess, skeleton or lift-part object. `M.committee_parity_law` already defines fe = sk + u.
   - B5's `O.depth_excess` and `O.vandermonde_skeleton` are pending. B5's `K.method.two_results_are_called_excess` / `…_skeleton` will cover the overload.
   - `O.box_committee_sum` is the polynomial, not the integer depth, and its NOT line says so.
4. *Theorem U and its own retraction.* The note proves the square-wave law at N = 7 and refutes it at N = 9 and N = 17. One node carries both. The counterexamples are in `holds_when`, the repair W_even is its own node, and there is no tombstone, because the law is true where it is stated.
5. *The tropical gluing is MEASURED, not PROVED.* `M.tropical_committee_gluing` was going to rest on the weighted single-cluster law (o026qp claim 139). The note itself refutes claim 139, which makes claim 140 `[X]` as a proof. So the gluing is banked MEASURED with evidence, and claim 139 is a tombstone.
   - The tombstone exists because the weighted law is the obvious lemma to reach for again.
   - It names the surviving corrected law (even clusters; Frobenius-power weights) and the sibling retractions: claim 171's node inequality, claim 167's S_k bound, claim 157's [P] part.
6. *Fold-time doubling (o026qr claim 14).* ANTIPODAL_POSITIVITY (A2) retracted the reading "gap doubles under k → 2k − 1". It is written as a NOT in `M.skeleton_dilation_law`'s `holds_when`, with the A2 anchor, rather than as a tombstone. The exact statement J → 2J is the node itself.
7. *Conditional proofs are labelled as such.* The top law is `[P]` only given framework §60's Pell-form degree structure, which was checked on 15 random sets. I kept it PROVED and wrote the hypothesis into `holds_when`, because it is the note's own `[P]`. The same holds for lemma (F) (proved at n ≥ 128; census at 64) and for `M.excess_is_the_distance_to_one_root`. The last one is `[P]` only given measured term depths, so it is banked MEASURED.

**The same mechanism under several names (new links).**

| mechanism | costumes | link |
|---|---|---|
| certificate = fixed integer polynomial at a root of unity | V_{n/8}(c) ∤ P_k(c) (Lucas–Lehmer, 10-04); Res_z(g_K, z^{n/2} − i) (CORE2, 10-08); s^{n/4} + 1 ∤ Φ_a(s) (hole frame, 10-11); Φ_{2n} ∣ B_J (10-12) | `kin` ×2 + object `O.integer_lift_polynomial` |
| a Galois trace of a fixed product | quadratic trace q₂τq₁ + norm (`M.certificate_norm_times_trace`); quartic Kummer trace (here); absolute trace (sufficient only) | `kin` ×2 with fences, `K.method` claim |
| min-plus gluing with a j(m − j) cross term, parity of minimisers | committee energies (`M.tile_tree_adder`); merge tree (`M.merge_rule_min_plus_parity`); committee-sum orders (here) | `kin` ×3 |
| order of the seed's zero (5 − s)/2 | quarter-turn pairs that may stay open (`M.seed_order_of_zero`); multiplicity of x^m + 1 in B_J (here); openings forced in char 2 (Lemma 24.1) | `kin` ×2 |
| inclusion–exclusion over open pairs | `M.open_pair_decomposition` (MOD_FOLD); lemma (F)'s Möbius inversion (here) | attestation + `kin` |
| δ-ring / Frobenius lift x → x² | octave law of the true certificate (`M.frobenius_lift_octave_law`); carry layer W = δ(σ) of the committee sum; exact Frobenius J → 2J of the skeleton | `kin` ×2 |
| characteristic-2 square plus a collision layer | (−1)^j e_j² + 2Φ_j (wall pairs); e₂ = c_N σ₅² (Theorem C2) | `kin` |
| v(G) = n + ord D(q₁q₂), the carry-free derivative | `M.twist_free_transfer` ([T], MOD_FOLD/framework §194); B_J/2 = e_N²D(Q) mod 2 (here, proved off kinks) | `refines` (adds "off kinks / above n*") |
| divisibility × angle | `M.lucas_divisibility_angle_rule`; chord = Dickson factor of the difference × parent unit of the sum | `kin` |
| the FRI round | soundness error over a field (`M.fri_round_error`); exact 2-adic valuation, a tournament on diameter differences (here) | `kin` |
| two kinds of accident | tree/digit accidents at 64 (MOD_FOLD); combinatorial/universal accidents of the carry-free sum (here) | `kin` |
| the five-point law v = n + 20 + E | Pfaffian/Taylor (refl4, 10-02/04); five-point closed form in the hole frame with a carry identity (here); R₅ in char 2 (here) | step (independent route) + attestations |

**Steps (14).** hole form → integer polynomial (`C.deck_descent`); five-point closed form → five-pair factorisation (`C.kummer`, `C.lucas`); fold identity → dilation law (`C.frobenius`, `C.butterfly`); closed floor + code weight → uniform law (hypothesis: odd least count); staircase Hankel → Theorem U (`C.frobenius`); Newton form + Wronskian → freeze (`C.newton_polygon`); tropical FRI → half-turn lemma and → freeze (`C.fold`; a later, independent derivation of each); Wronskian → stable squeeze; moment collapse + stable squeeze → Stieltjes ⇒ squeeze (`C.two_adic_stieltjes`; hypothesis written); five-pair factorisation + open pairs → lemma (F) (`C.exact_zero_opening`); Newton form → no carry below 3n/4 (`C.kummer`); shear → antipodal multiplicity; shear → quarter-turn trichotomy.

**Left out, with reasons.**
- §6 subset expansion and §9 committee depths (the open step (A) of framework §58 is not proved there).
- §§12–13 (Lemma C and the deepest-pair retraction): the route was closed inside the note and nothing later cites it.
- The Moore expansion (not used later).
- §21 generic order and GP, §22 twin products, §23 two halves, §27.2 tie lemma, §27.3 area form (folded into the closed floor's `holds_when`), §27.5c θ-calculus, §27.5d tensor law, §27.5e cube ties, §27.5j Adams calculus.
- The (S_comb)/(S_univ) and facet-tensor-law questions: superseded in method by the uniform law within the note.
- From KU-B: the node sums and rung/separation lemma of the direct R2 route (the note declares it secondary to the Stieltjes route); the pair laws δ_r, halving and μ = (0,0,1,1), whose residual group bound (R2 direct) is open but abandoned as the main line; the Prony form and the ladder (their content sits in the Stieltjes nodes' `holds_when`); interference across folds, the Dickson identity and rigid noise; the pair identities in characteristic 0; the integrality ablations (cited in the Stieltjes node).
- The intra-chunk `[X]`s are carried in their surviving node's `holds_when`. These are: the 27.2 "unique minimal defect"; the 27.4 peeled-term bound; the 27.5c termwise variation; per-type G2 and the r-tree ceiling; the 27.5f second-round near-twin, multi-way ties, SP17 and the cherry-term mis-statement; the (Γ-par) and power-of-2 escaped zero; plain binary forms; "one series class per flag step"; the 47e/52b/claim-19/claim-89 corrections; "D ≤ n/4"; and R1 as first stated. None was cited outside the note, so none got a tombstone.

**Quarantine.** None. Nothing in the note contradicts a live node. The one live node it overturns, `M.lift_part_order_bound`, is closed with its killing commit.

**Deferred for the coordinator (targets minted by B5, not yet merged).** These are in the staging file under `_deferred_after_B5`. The apply script ignores that key; apply them after B5 merges.
- `M.cos_sin_gram_minus_skeleton_square —implies→ M.vandermonde_sum_law`. The note: "the Vandermonde-sum law of framework §115 is now proved". Upgrade B5's node's status.
- Attest B5's tombstone `M.excess_bound_2n_minus_16_every_N` with claim 6 (`015e443b`). The tombstone is killed by a commit in this chunk; I did not mint a second one.
- `kin` links: (U_lin) ↔ `M.lemma_U_unit_bound` (B5 narrowed (U) to N ≤ 9); Theorem U ↔ `M.lemma_S_skeleton_bound`; the dilation law ↔ `M.dilation_identity` and `M.octave_rule`; root multiplicity ↔ `M.energy_is_the_multiplicity_of_one`; antipodal multiplicity ↔ `M.antipodal_merge_rule`; `O.box_committee_sum` ↔ `O.vandermonde_skeleton`; the Gram identity ↔ `M.cauchy_binet_moment_determinant`.
- `Q.seed_excess_bound` (B9) and `Q.refl_depth_bound` (B5) overlap. They should be linked `kin` or merged.

**For B8 (same lane, Θ12–Θ60, DISCUSSION_core_readings): ids minted here, for reconciliation.**
- Objects and concept: `O.integer_lift_polynomial`, `O.box_committee_sum`, `C.two_adic_stieltjes`.
- Formulas:
  - `M.hole_form_kummer_trace`, `M.window_four_power_sums`, `M.point_form_cauchy_weights`, `M.five_point_hole_frame_closed_form`, `M.integer_polynomial_cyclotomic_nondivisibility`
  - `M.char2_staircase_hankel_form`, `M.fold_parent_square_plus_sine`, `M.atom_law_submask_expansion`, `M.valuated_code_weight`, `M.square_wave_law_seven_points`, `M.cherry_closed_floor`, `M.uniform_law_W_even`, `M.skeleton_dilation_law`, `M.box_order_equals_geometric_order`, `M.committee_sum_moment_collapse`, `M.restriction_ideal_of_openings`
  - `M.two_adic_stieltjes_property`, `M.first_stieltjes_coefficients_integral`, `M.squeeze_stabilises_to_char2`, `M.stieltjes_implies_the_squeeze`, `M.twist_is_the_euler_derivative`, `M.committee_sum_order_is_a_root_multiplicity`, `M.tropical_committee_gluing`, `M.weighted_single_cluster_law` (REFUTED)
  - `M.lift_part_linear_birth_bound`, `M.lift_flag_chain`, `M.excess_is_the_distance_to_one_root`, `M.quarter_turn_pair_trichotomy`, `M.cos_sin_gram_minus_skeleton_square`
  - `M.certificate_mod2_is_a_pell_wronskian`, `M.frozen_excess_above_the_birth_window`, `M.kink_cluster_criterion`, `M.half_turn_parity_lemma`, `M.antipodal_pair_cyclotomic_multiplicity`, `M.lemma_F_for_odd_attainment_seed_births`, `M.tropical_fri_rule`
  - `M.char2_collision_identity`, `M.witt_split_of_the_committee_sum`, `M.no_carry_below_three_quarter_turn`
- Claims: the eight listed above. Questions: `Q.doubly_cancelling_kinks`, `Q.two_adic_stieltjes_property`, `Q.link_C_beyond_three_quarter_turn`.
- Where B8's material meets this chunk:
  - If B8 banks the five-point law (Θ49.4), note that it now has three routes. The step from `M.five_point_hole_frame_closed_form` is one; attest rather than re-mint.
  - The Pell blocks (Θ57) feed `M.certificate_mod2_is_a_pell_wronskian`, the Wronskian of the two leading Pell forms.

**What the chunk says is open.**
- Nonvanishing at the kinks of fixed lifts: doubly cancelling kinks; even attainment; e = 2 seeds; coincidence folds (`Q.doubly_cancelling_kinks`).
- The squeeze: the Stieltjes property from g₃ on (`Q.two_adic_stieltjes_property`).
- Link (C) above 3n/4 (`Q.link_C_beyond_three_quarter_turn`).
- A birth bound linear in n, with (U_lin) on half-byte seeds (`Q.seed_excess_bound`).
- The uniform law at even ties with several lone points.
- (Γ) at m = 5.
- **The prize is not proved** (every section says so).

---

## Batch 105 — 2026-10-19: gap backfill 6, merge of banker B10 — the framework note §§0–65 and the smooth-domain toolkit (2026-10-09/10)

**Applied at merge (coordinator).** B10 kept its minted set disjoint from the then-unmerged B7/B8 and listed the links; applied here: the Newton-slope criterion attested from framework §24, §27 and toolkit §19 onto `M.one_series_newton_polygon` (B8), the Okada / Schur-P identification attested from framework §12 and toolkit §22 onto `L.okada_generalised_schur_p_function` (B8), B8's tombstone `M.excess_bound_r_one_carry` pointed at its successor `M.excess_at_most_one_carry_over_the_floor`, and nine `kin`/`uses` links into B7's and B8's nodes (forbidden rotations ↔ the excess as the distance to one root; the Pell-vector determinant ↔ the Pell Wronskian; the exact-copy merge ↔ the exterior-jet wedge and the Lucas stacking rule). The excess-bound chain now reads (R) → (R′) one carry [X `896b5595`] → `n + c` [X `fe9ac92a`] → the content bound [X §131] / `2n − 16` [X `015e443b`] → `αn + c`: four retractions of one target, each a tombstone with its killing commit.


**Sources.**
- `notes/RADIX2_DFT_FRAMEWORK_20261009.md` §§0–65 (digest RX-B; commits `f1b76dce` … `6fb8628f`).
- `notes/SMOOTH_DOMAIN_TECHNIQUES_20261009.md` §§0–43, the whole note, with two sections numbered 42 (digest SD; `ce7382a5` … `b9847687`).

**Reading.**
- I re-read these sections in the note: framework §§1–3, 10, 16–17, 21, 22, 24, 40, 47–49, 57 and 64, and toolkit §§0, 8, 12, 17, 20–21, 29 and 40.
- I also read FOLD_CALCULUS §XIII / §XIII-bis at `1ecb02c1`, `896b5595` and `fe9ac92a`, the source of the two tombstones.
- Everything else was banked at the readers' verified anchors. Every node is `read_depth: NOTE`.

**Checks.**
- The dry run `apply_staging.py B10.json --anchors` exits 0 with no REPORT or LINT lines.
- A planted bad anchor was caught, so the anchor check is live.
- No collision with the ids in B1, B2, B3, B5, B7, B8 or B9.

**Areas and builder.** Formula areas are `framework` (RX-B) and `smooth` (SD). The builder is `SCRATCH/work_B10/build.py`.

**What the two notes are.**
- *The framework's opening.* It turns the reflection certificate `G = Φ_N(ζ^k)` (the refl4 lane's `2G''`) into one Fourier bin of an integer "wound" vector, so that an accident is half-turn periodicity of that vector. It proves the radix-2 butterfly theorems (A: stages measure, only stage 0 decides; B: a carry is a half-shift symmetry; C: content plus Lucas order). It then builds the fold plane, in which the certificate is twice an inner product and the excess over the tie is a cotangent depth and then a quadratic-defect conductor.
- *The toolkit.* It maps classical techniques onto the same certificate. Most of it is `[D]` reading. Its durable content is:
  - the mod-4 fold law;
  - the conductor-8 character split of the hole potentials;
  - the cascade programme: the self-financing budget, the exact-copy merge and the merge polynomial, which reduce everything to the forbidden-rotation hypothesis;
  - the budget theorem;
  - Weierstrass at infinity;
  - the conductor-256 excess tail with its `[X]`;
  - the birth-level retraction;
  - the counting verdict.

**Banked.** 3 objects, 1 concept, 37 formulas (2 REFUTED tombstones), 4 claims, 1 question, 4 literature records and 9 steps. Also 25 attestations, 8 edges on existing nodes and 5 updates.

- *Objects.*
  - `O.iwasawa_element`: `F_k(T)`, one power series for all levels.
  - `O.fold_plane`: the NOT line separates the configuration's quarter turn from the plane's reflection.
  - `O.merge_polynomial`: its roots are the forbidden rotations.
  - The toolkit's "energy-floor excess" was **not** minted. It is `O.depth_excess` (B5), and the symbols bind there.
- *Concept.* `C.quadratic_defect`, the local square theorem and the defect as a conductor. It is used by the Hensel bound, the dichotomy, the conductor formula, the norm-form mechanism and the Newton clock.
- *Framework formulas (24).*
  - The DFT dictionary: `M.certificate_is_the_fundamental_bin`, `M.interference_rule`, `M.butterfly_truncation_theorem`, `M.butterfly_digit_rule`, `M.unit_dft_kernel_is_the_accident_space`, `M.dft_unipotent_at_two_semisimple_at_p`, `M.dft_is_chord_vandermonde_times_sierpinski`.
  - The unit alphabet `M.hole_shifted_weyl_unit_orbits`.
  - The Chebyshev form `M.chebyshev_aliasing_certificate_condition`.
  - Branching and virtual antipodes: `M.staircase_branching_and_virtual_antipodes`, MEASURED because it is a numeric identity at random points.
  - `M.renormalisation_step`.
  - `M.iwasawa_weierstrass_depth_law`, which merges framework §22 with toolkit §36 Theorems 1–2.
  - `M.digit_fold_identity`.
  - `M.pell_mirror_relation`, MEASURED, with its proof open as a question.
  - `M.certificate_as_difference_of_folded_hole_chords`.
  - `M.certificate_is_twice_the_fold_plane_inner_product`, which carries the §57 shear.
  - `M.hensel_one_turn_bound_over_the_tie`, `M.tie_excess_is_one_turn_minus_twice_the_conductor`, `M.fold_plane_norm_form_one_digit_from_euclidean` and `M.tie_excess_is_the_depth_of_the_cotangent`.
  - `M.committee_expansion_with_spectator_weights` (MEASURED) and `M.level32_seven_point_census` (MEASURED, exhaustive).
  - `M.certificate_is_a_determinant_of_two_pell_vectors`.
  - `M.admissibility_is_a_free_action`, which merges framework §44 with toolkit §34. The two are worded independently on the same day.
- *Toolkit formulas (11).*
  - The mod-4 fold law `M.binary_identity_mod4_fold_law`.
  - The hole-potential character split `M.hole_potentials_split_by_conductor8_characters`.
  - The cascade programme: `M.self_financing_precision_budget` (a conditional theorem, PROVED), `M.exact_copy_merge_by_charge`, `M.merge_is_a_laurent_polynomial_in_the_turn` and `M.forbidden_rotation_hypothesis` (CONJ, the toolkit's single open lemma).
  - `M.budget_theorem_depth_plus_vanishing_phases`.
  - `M.admissible_family_size`.
  - `M.excess_tail_is_a_coin_per_digit_pair`, MEASURED. It has two evidence records: o026ia at level 64, exhaustive, and the interim conductor-256 census.
  - `M.newton_step_doubles_the_tie_excess`.
  - `M.halved_certificate_fold_agreement`, MEASURED. It carries the 3n/4 → n/2 correction and the Witt conjecture.
- *Claims (4, one per finding).*
  - `K.cyclotomic.generic_point_arguments_cannot_prove_core2`: torsion is obligatory, and generic-point 2-adic arguments cannot finish.
  - `K.cyclotomic.trigonometry_proves_the_floor_not_the_unit`: a closed route.
  - `K.padic.the_uniform_excess_bound_lives_in_the_collision_direction`.
  - `K.cyclotomic.counting_sees_the_turn_not_the_constant`: a closed route, the entropy half.
- *Question.* `Q.pell_mirror_relation`, the mirror relation `r_1 r_2 = ζ_n²`. The corpus had no node for it. §71 shows chirality does not force it, and §123 uses it as a mechanism.
- *Literature (4, all PARTIAL, as_of 2026-10-10).* The note fetched nothing, so every verdict here is recollection, and each summary says so.
  - `L.super_resolution_rayleigh_limit_recollection`
  - `L.iwasawa_tools_for_forbidden_rotations_recollection`
  - `L.named_unlikely_intersection_frames_recollection`
  - `L.artin_hasse_dwork_fold_integrality`
- *Steps (9).*
  - Theorem C → `M.horizon_valuation_reduced` (Lucas, total ramification).
  - The norm-times-trace form → the inner product (deck descent).
  - Inner product + Lagrange → Hensel; norm form + 4·odd → dichotomy; dichotomy → conductor (all via `C.quadratic_defect`).
  - Fundamental bin → Weierstrass law (Newton polygon).
  - Interference rule → exact-copy merge (ultrametric).
  - Exact-copy merge → merge polynomial (deck descent).
  - Fundamental bin → budget theorem (canonical embedding).

**Tombstones (two, both REFUTED, standing in their own records).** No pre-existing node is closed.
- `M.excess_at_most_one_carry_over_the_floor` is (R′) in its "one carry / no cancellation survives a full turn" form.
  - Provenance: framework §9 and §31, FOLD_CALCULUS §XIII-bis, toolkit §10.
  - Killed by `896b5595` (toolkit §40: 144 = n + 16 at conductor 256).
  - Superseded by the next tombstone.
  - Its `holds_when` names it the successor of the discussion lane's (R) (B8's `M.excess_bound_r_one_carry`).
- `M.excess_at_most_one_turn_plus_a_constant` is "excess ≤ n + c, c absolute".
  - Provenance: toolkit §40, FOLD_CALCULUS's 896b5595 amendment, framework §53.
  - Killed by `fe9ac92a` (FOLD_CALCULUS §XIII [X], 2026-10-11): the excess grows linearly in the level.
  - Linked `kin` to B5's 2n − 16 and content-bound tombstones.
  - The chain is now (R) → (R′) one carry → n + c → content bound → 2n − 16 → `Q.refl_depth_bound`'s αn + c.

These were minted rather than written into `holds_when` because "the excess stays within one carry / one turn" was the stated missing theorem in four notes (framework, toolkit, FOLD_CALCULUS, CORE2). Without a visible marker it is the most likely sentence to be re-derived.

**Attested, not minted (restatements found by the confrontation).**

| existing node | restated at |
|---|---|
| `M.horizon_valuation_reduced` | framework §2, Theorem C (content plus Lucas order) |
| `M.fold_basis_depth_frame` | §21 chord-product basis (`v(G) = min_k(k + n·v₂ s_k)`, no interference); §63 (mod 2^{content+1} the certificate is a chord product) |
| `M.total_ramification` | §22 Eisenstein helix `(1+π)^n + 1` |
| `M.energy_is_the_multiplicity_of_one` | §22 "chord valuation = number of torsion zeros it kills" (Strassmann count = multiplicity of x = 1 mod 2) |
| `M.core2_torsion_coset_form` | §24 Laurent/Lang (the zero-family list is corrected later by §126, already in `M.death_criterion`) |
| `M.radical_law` | §24 Rédei–de Bruijn–Schoenberg at a 2-power conductor |
| `M.certificate_norm_times_trace` | §25 fold-trace; toolkit §13 bilinear pairing `G = π(U)^T E^T M E′ π(iU)`; §36 N = 3 empty |
| `M.ladders_are_pell_coordinates`, `M.graeffe` | §38 Pell norm = folded e_N; §36 Pell coordinates as √2-parts |
| `M.hole_norm_is_the_floor` | §36 hole potentials |
| `M.certificate_lagrange_identity` | §47 Pythagorean identity |
| `M.square_class_dichotomy` | §64 quadratic-defect theorem (the peer session's) |
| `M.committee_parity_law` | §58 tier law; §59 conductor 256 (verified_how appended) |
| `M.five_pair_factorisation` | §59 `v(G_5) = n + v(Vand η)`; §61 tie law |
| `K.combinatorics.safety_is_chebotarev_at_prime_power_order` | §14, §17 restricted uncertainty; toolkit §9, §16 single-centre Frenkel gives only v > 0 |
| `L.tao_uncertainty_chebotarev`, `L.meshulam_uncertainty_abelian` | framework §17, toolkit §9 |
| `L.coleman_norm_operator` | toolkit §30 (Coleman power series named) |
| `L.aubry_langevin_stickelberger_p2` | toolkit §18 (Stickelberger / Gross–Koblitz named) |
| `K.cyclotomic.the_circle_alone_cannot_prove_core2` | toolkit §0 |
| `K.crystalline.the_two_primes_are_opposite` | toolkit §17 (star at p), §18 (fat point at 2) |
| `K.cyclotomic.archimedean_size_bounds_the_depth_only_linearly` | toolkit §29 (the lattice proof fixes the shape), §41 (identities transfer, inequalities do not) |
| `M.level128_prime_ideal_lambda1` | toolkit §32 (the (O3) weight-15 floor is the budget theorem, p^{1/64} ≈ 15.8) |
| `M.answer_point_horizon_is_fixed` | toolkit §32 (n = A at conductor 256) |
| `M.octave_rule` | toolkit §42 correction (holds_when appended with the birth-level counterexample) |

**Updates.**
- `Q.core2` gets a STATUS append listing the framework's and the toolkit's costumes of the reflection case, plus `about` edges to Theorem A and the branching node and a `kin` edge to the mirror question. The costumes are:
  - wound counts never half-turn periodic;
  - the restricted uncertainty principle;
  - T(5,N) inside T(m,N);
  - virtual antipodes;
  - non-reducibility to three charges;
  - the Rayleigh criterion;
  - a zero-free half-plane;
  - dynamical Manin–Mumford.
- `Q.refl_depth_bound` gets a STATUS append: the earlier constants are tombstoned, the cascade reduction is recorded, and the over-the-tie results are listed. It also gets four `about` edges.
- `M.octave_rule` holds_when: the toolkit's birth-level transient `(13,17,37,61,93,237,241)`.
- `M.committee_parity_law` verified_how: conductor 256 (o026gy; fraction 0.3386 in the toolkit census).
- `M.certificate_norm_times_trace` is set `canonical: true`. The new inner-product node is `equivalent-to` it (on the page: Tr(q₂σq₁) = 2⟨q₁,q₂⟩), and the cluster needs one canonical member.
- New edge: `M.square_class_dichotomy —implies→ M.hensel_one_turn_bound_over_the_tie`. Non-squares stop at n − 12.

**Confrontations that changed a decision.**
1. *The chord-product basis is B9's `M.fold_basis_depth_frame`.* It is already the general `v(X) = min_k(k + n v₂ s_k)`. I attested §21 there and minted only the matrix factorisation `V = T·Sᵀ` (with the Walsh form and the p-adic face), which that node lacks.
2. *The fold-trace (§25) is `M.certificate_norm_times_trace`.* The same identity, `G = i s[Tr(q₂τq₁) + 2(n₁−1)N(q₁)]`. Attested. The inner-product form adds the fold-plane reading and `v(G) = n + v(T̃)` on every configuration, so it is minted with `equivalent-to`.
3. *The Lagrange identity (§47) is B9's `M.certificate_lagrange_identity`.* That is the hyperbolic Lagrange identity H(v,w)² − det² = H(v,v)H(w,w) on the same Pell pair. Attested, not minted.
4. *The quadratic-defect theorem (§64) is B5's `M.square_class_dichotomy`, minus the boundary clause.* Attested. Only the discriminant form (excess over the tie = n − 2·conductor) and the §65 mechanism are new nodes, with steps into and out of the dichotomy.
5. *The Pell ratio as exp of a χ₈-twisted series (toolkit §12) is already inside B9's `M.corner_form_at_the_pell_poles`* (U = e^l, l = G(χ₈)L(P,χ₈)). The minted node is the character split of all four hole potentials plus the Möbius form of R, linked `kin` with a fence saying so.
6. *"Excess" has a fourth costume here.* The toolkit's "energy-floor excess" is `O.depth_excess`. Every bound over the TIE says so in `holds_when` (Hensel, conductor, cotangent, Newton). The toolkit §40 correction itself distinguishes the two (`K.method.two_results_are_called_excess` already records it).
7. *Two results are called "hole square".* The framework's §42 square of the four holes (my `M.certificate_as_difference_of_folded_hole_chords`) and B5's `M.hole_square_identity` (a quarter-turn partner running over μ₄). The two nodes are linked `kin` with a fence. No method claim was minted, since both nodes say it.
8. *The `[X]`s are banked in their surviving forms.*
   - §8 orbit basis fails above one fold → the unit-orbit node's holds_when.
   - §12 P_(4,3,2,1) for N ≥ 7 → the branching node.
   - §19 lift-independence for all sparse sets → the level-32 census node.
   - §32 trace depth is not the excess → the digit-fold node.
   - §57 exceptional regime was the shear → the inner-product node.
   - §60 pair-sum product → the determinant node.
   - §65 Hensel at m = e → the norm-form node.
   - §55 hypotenuse shorter than a leg (`857379c7`) and §54 equal legs (`c7127157`) → the cotangent node.
   - Toolkit §42a level independence → `M.iwasawa_weierstrass_depth_law` and `M.octave_rule`.
   - Toolkit §42b 3n/4 → the fold-agreement node.
   
   None of these was cited outside its note except (R′), which got a tombstone.
9. *The toolkit's v-normalisation is inconsistent* (§18/§23 write N(G) = 2^{v/2}, §29 writes 2^v). The budget node uses §29's normalisation and says so. Its other inconsistencies, C(64,5) against C(32,7) and n^n against (2n)^{2n}, sit in sections that were not banked.

**The same mechanism under several names (cross-frame links made here).**

| mechanism | costumes (date, frame) | link |
|---|---|---|
| depth = n·content + first odd Lucas/fold position | Lucas note L11 (10-04), framework Theorem C and §21 chord basis (10-09), §105 odometer, MOD_FOLD M20 (10-11) | attestations on `M.horizon_valuation_reduced`, `M.fold_basis_depth_frame`; step from the fundamental bin |
| certificate = Pell product's trace = inner product = determinant | Galois lane `norm_times_trace` (10-04), toolkit bilinear pairing §13 (10-09), framework §25/§47/§60 (10-09/10), MOD_FOLD imaginary part (10-11), Kummer note Pell Wronskian (B7, 10-12) | `equivalent-to`, attestations, `kin` |
| one series for all levels | discussion lane's one-series Newton polygon (B8, 10-07), framework §22 Iwasawa element (10-09), toolkit §36 Theorems 1–2 (10-10), FOLD_CALCULUS §VII | `O.iwasawa_element` + `M.iwasawa_weierstrass_depth_law`; the Newton-slope criterion is left to B8's node (see below) |
| admissibility = free action | framework §44 Chebyshev semigroup (10-10), toolkit §34 Γ = 1 + 4Z₂ (10-10), refl4 Lucas–Lehmer fold (10-04) | one node, `uses C.lucas_lehmer_fold`, `kin M.refl4_lucas_lehmer_form` |
| product-formula depth budget | orthocentre transfer mass floor (09-18), toolkit budget theorem (10-09), framework maximum modulus (10-10), λ₁ at level 128 | `generalizes M.transfer_mass_floor`, `kin M.max_modulus_depth_bound`, attestations |
| the excess beyond a polygon = closeness of a turn to a root | toolkit forbidden rotations (10-09), Kummer note's "excess is the distance to one root" (B7, 10-12) | `O.merge_polynomial`; the B7 link is deferred (below) |
| restricted uncertainty / Chebotarev at 2-power order | NS1003 (09-07), framework §14/§17, toolkit §9/§16 | attestations on the claim and both L records |
| Hensel's two-turn threshold | Frobenius carry one turn lower (B5 `squaring_carry_one_turn`), Hensel over the tie (§49), Newton clock (toolkit §42a) | `kin`, `uses C.quadratic_defect` |

**Contradictions.** None with live nodes. The two the chunk carries internally are resolved by the later text and banked in that form:
- toolkit §42a's level independence against its own correction;
- framework §55 against §47 and §157.

**Quarantine.** None.

**Not banked, with reasons.**
- *Readings and dictionaries.*
  - Framework: §§6–7, 26, 29, 31, 34, 35, 37–39, 43, 46, 48, 50–53, 56 and 62 (the cotangent fold series and its signed-binary reading are [P]/[T] but have no downstream use).
  - Toolkit: §§1, 2, 5, 6, 11, 14–16, 18, 22–28, 30–31, 33, 35, 37–39 and 41, beyond the attestations above.
- *Restated as costumes in question updates rather than minted.*
  - Framework: T(m,N) (§15), the regress of ties (§17), the renormalisation closure (§20), the first broken digit pair (§30), the ρ-unit form (§47), the even-tier descent (D) (§58).
  - Toolkit: non-reducibility (§12), Rayleigh (§7), the half-plane (§26), dynamical Manin–Mumford (§24), bounded excess C(d) (§10).
- *Not minted for other reasons.*
  - The toolkit's §32 census plan: superseded by later censuses.
  - The Herbrand negative: carried in the conductor node's `holds_when`.
  - The Artin–Hasse coefficients: carried in the literature record.
  - The pair form u = 24e₅ + Σ(ηᵢ−ηⱼ)²∏η: a symmetric-function identity with no downstream use.
  - The five-point closed form G₅/i: kept inside the determinant node.

**What the chunk says is open.**
- **(Core₂) itself.** It has no proof, and every framing here restates it. The new question is the mirror relation.
- **The excess bound.**
  - The forbidden-rotation hypothesis (CONJ) and the cascade lemma, in a form that must allow linear growth.
  - Over the tie, the square (split) case: how close the odd channel comes to √M̃.
  - Hilbert-symbol and unit-filtration leads, not computed.
- **The Witt-vector reading** of the certificate tower.
- **The conductor-256 census**, which is still interim.

The prize is not proved.

**For the coordinator.**
1. **B8 (unmerged) overlaps; I kept the minted set disjoint from it.** I dropped two candidates of mine that are the same result as B8 nodes from earlier dates (DISCUSSION, 10-06/08). Once B8 is merged, please:
   - (a) **Newton-slope criterion.** Attest these onto `M.one_series_newton_polygon`:
     - framework §24 `ec4ff88f` "requires the Newton polygon of the Iwasawa element to contain a segment of slope exactly `−1/n`";
     - §27 `011f0387` "**Consequence: deep coincidences are harmless** `[P]`.";
     - toolkit §19 `cdc53abe` "`V(1/n) ≤ V(1/2n) + j_0/(2n)`".
     
     Then add `M.iwasawa_weierstrass_depth_law —kin→ M.one_series_newton_polygon` and `—uses→ C.clear_at_infinity`. B8's concept is the same mechanism as the one I had drafted, so I did not mint it.
   - (b) **Okada / Schur-P identification.** Attest these onto `L.okada_generalised_schur_p_function`:
     - framework §12 `2d1df12a` "the hole-free certificate is, up to the Schur Pfaffian product, Okada's generalised Schur `P`-function";
     - toolkit §22 `ad418bed` "The certificate is a paired wavefunction with quasiholes".
     
     Then add `M.staircase_branching_and_virtual_antipodes —kin→ M.pfaffian_form_of_the_reflection_certificate`.
   - (c) **The (R) → (R′) chain.** Set B8's tombstone `M.excess_bound_r_one_carry` `superseded_by: M.excess_at_most_one_carry_over_the_floor`; its text names (R′) as the successor.
   - (d) **Exterior-jet links.**
     - `M.exact_copy_merge_by_charge —uses→ M.exterior_jet_merge_is_a_wedge` and `—kin→ M.lucas_stacking_rule` (toolkit §20 calls itself "the swap law and the stacked-twin rule in one formula").
     - `M.merge_is_a_laurent_polynomial_in_the_turn —kin→ M.rotation_polynomial` (fence: whole-configuration rotation against the relative rotation of a sibling pair).
     - `C.exterior_jet` for steps 8–9.
2. **B7 (unmerged), later than this chunk.** Add these `kin` links:
   - `M.forbidden_rotation_hypothesis —kin→ M.excess_is_the_distance_to_one_root`;
   - `M.halved_certificate_fold_agreement —kin→ M.witt_split_of_the_committee_sum`;
   - `M.certificate_is_a_determinant_of_two_pell_vectors —kin→ M.certificate_mod2_is_a_pell_wronskian`.
3. **FOLD_CALCULUS_20261009.md has no digest and no corpus node.** Its §§I–XII are the framework's theorems restated: the chord basis, the relation theorem, the helix, the energy theorem, Weierstrass, the budget. It only needs attestations. Its §XIII/XIII-bis is now the two tombstones.
4. **`canonical: true` was set on `M.certificate_norm_times_trace`, an older node.** It is required by the new equivalence. The new node could take the flag instead if preferred.

---

## Batch 106 — 2026-10-19: gap backfill 6, merge of banker B6 — places §§103–135, the independent fold-ω session, the triangle and antipodal-positivity notes, the fold calculus (2026-10-09..17)

**Wired at merge (coordinator), B6 × B7:** σ-profile convexity `kin` the tropical committee gluing and the 2-adic Stieltjes question; the one-tick lemma (L2) `kin` the Stieltjes question (one open statement in two notes); the Pell Wronskian `kin` the imaginary-alphabet turn expansion.


**Sources.** Digest `SCRATCH/digests/PL-B.md` (174 entries, every anchor re-resolved against its blob before use: 0 failures,
dates checked against `git log`). The notes:
- `notes/PLACES_AND_TRANSFORMS_20261014.md` §§103–135 (2026-10-16/17);
- `notes/TRIANGLE_REPRESENTATIONS_20261017.md` (read in full);
- `notes/INDEPENDENT_FOLD_OMEGA_20261016.md` (a18a4e5c, one commit; §§1–19 read in full, the rest at the reader's anchors);
- `notes/ANTIPODAL_POSITIVITY_20261012.md` and round note §172 (1e5d4b63; read in full);
- `notes/FOLD_CALCULUS_20261009.md` (§§XVII–XXVI read in full, §§I–XVI at the headings and anchors).

Everything is `read_depth: NOTE`. Builder: `SCRATCH/work_B6/build.py`. The dry run `apply_staging.py B6.json --anchors` exits 0,
with no REPORT and no LINT line. Formula areas:
- `places` for TRIANGLE;
- `independent` for INDEPENDENT_FOLD_OMEGA;
- `foldcalc` for FOLD_CALCULUS;
- `kummer` for ANTIPODAL, which is the Kummer-trace session's wrap-up and owns its harnesses.

**Counts.**
- 33 formulas, 6 claims, 8 questions (all new), 8 steps.
- 76 provenance tuples attested onto 41 existing nodes.
- 4 standalone edges, plus the edges carried inline on every new node.
- 3 updates, 1 quarantine item.
- No pre-existing node is closed, and no object or concept is minted.

#### 1. Places §§103–135: attested, not minted (the parallel note)

Places §n is framework §(n+200) in this range: the same commit writes both. B3 banked every one of these framework sections
(batch 101). So each places section became a provenance tuple on the framework node, with nothing minted. That is 59 tuples onto 33
nodes; the largest ones:

| places | framework node |
|---|---|
| §103 | `M.locator_odd_moment_factorisation` |
| §104 | `M.ternary_is_binary_through_the_involution` |
| §105, §109 | `M.two_weight_orbit_bound`, `M.third_record_unit_and_zero_descent` |
| §106, §125 | `K.padic.only_at_two_are_the_digits_of_a_vertex_the_digits_of_its_exponent` |
| §107–§108 | `M.radix_levels_are_two_power_torsion_of_two`, `M.three_critical_levels` |
| §109 | `M.one_turn_census_is_the_security_parameter`, `Q.quadric_on_the_divisor_set_is_torus_invariant` |
| §110 | `M.a_turn_is_a_degree` |
| §111 | `M.double_twist_law`, `K.coding.free_twist_points_add_witnesses_not_ratios` |
| §112 | `M.flip_jet_expansion`, `M.first_and_second_turn_conditions` |
| §113–§114 | `M.force_digits_and_kernels` (§113's telescope `[X]` is already in its `holds_when`) |
| §115 | `M.dyadic_block_leading_digit` |
| §116, §129 | `M.rank_theorem_pair_free` |
| §117, §119 | `M.first_turn_digit_zero_criterion`, `M.mixed_first_turn_descends`, `M.pair_free_first_turn_count` |
| §120 | `M.krawtchouk_jet_one_vertex`, `M.one_turn_census_is_the_security_parameter` (the 3.8-bit sign-bell margin) |
| §121, §126 | `M.lucas_gap_theorem` |
| §123 | `M.first_turn_group_ring_tower`, `M.descent_equations` |
| §124 | `M.pencil_window_as_virtual_polygon`, `M.descartes_window_bound_one_vertex` (the `[X]`) |
| §127–§128 | `M.first_turn_group_ring_tower` (§127's entropy `[X]` already held there) |
| §130–§132 | `M.degenerate_depth`, `M.digit_formula_for_records` |
| §133–§134 | `K.padic.the_two_adic_calculus_has_no_analogue_at_the_field_prime`, `M.window_does_not_descend_over_Fp`, `M.witnesses_are_divisor_points_on_pencil_quadrics` |
| §135 | `M.zone_theorem` |
| §129, §131, §135 | `Q.per_level_lemma_first_turn` (the reverse inclusion, still open) |

One note defect was banked as an update rather than a claim. Places §108 says the pair-free count "falls like `2^{256−1.5N}` … `2^{-4}` at
level 256". That exponent gives −128 at N = 256, so the `2^{-4}` must be the different one-pencil-quadric figure (2^252 divisors
against 2^256). The text is appended to the `holds_when` of `M.three_critical_levels`.

Not banked, logged only:
- §106's "reverse Hensel" is a framing, which B3 also left out at §306.
- §118 is a checkpoint summary.

#### 2. TRIANGLE: the Pascal base change minted, the staircase attested

- `M.pascal_matrix_is_the_base_change` is new, from TRIANGLE §§1–2. It covers:
  - `ζ^m = Σ C(m,k)π^k`, so record digits are `c = ΔP`;
  - `P^{-1} = DPD` (the antipode is the inverse base change);
  - the one-parameter group `P^s = exp(sL)`, with `P^2 ≡ I` mod 2;
  - a configuration as a `t × h` submatrix of the triangle, and the fold spreading its columns.
- The staircase `v_π(Σc_kπ^k) = min(k + h·v₂c_k)` was not minted.
  - **Confrontation.** This formula is already in the corpus four times:
    - `K.padic.the_valuation_is_tie_free_hence_exact`, which B3 attested from framework §322 (same commit, cbe28583);
    - `M.fold_basis_depth_frame`, i.e. FOLD_CALCULUS §II in the chord-product basis;
    - `M.horizon_valuation_reduced`, on the reflection certificate;
    - `M.escape_digit_law`, in the safety lane.
  - TRIANGLE's form is the one reduced below h, which is the fix for the ties that sank `M.tie_free_coordinates`.
  - Decision: attest it on the claim, and link the new node `kin` to `M.fold_basis_depth_frame`. The fence says the two
    bases differ by a unitriangular matrix that is ≡ I mod 2.
- The Descartes lemma, the one-vertex theorem and the `[X]` "attack on the boundary" were attested onto
  `M.descartes_window_bound_one_vertex`, which already holds the retraction.
- `M.unsigned_row_window_is_never_rank_one` is minted: the total positivity of `(1+X)^t`. Every one-vertex cancellation is a sign.
- `K.combinatorics.ax_katz_cannot_count_the_sheet_cube` is minted TERMINAL, `kin` to
  `K.coding.fourier_on_the_sheet_cube_is_too_thin`.
- `Q.archimedean_replacement_for_descartes` is minted, from TRIANGLE §6 item 1.

#### 3. INDEPENDENT_FOLD_OMEGA: the linear field half, minted

This is an independent session on the vertex sequence `ω^m` of the 2-power subgroup of F_p^×. The corpus had none of it. What was
minted:
- *The recursion.*
  - `M.subset_sum_law_folds_by_twisted_autocorrelation` (§§1–2).
  - `M.doubling_evaluates_the_linear_coefficient` (§3): `F_H ≡ 1` iff `ord_p 2 | |H|`.
  - `M.subset_sums_take_two_consecutive_values` (§4).
  - `M.index_two_subgroup_product_sign` (§5).
- *The deficit.*
  - `M.coset_deficit_bound` (§8): `|F_H| ≤ 2^{|H|}e^{-D/4}`, with the threshold `4 ln p ≈ 710`.
  - `M.coset_deficit_scan` (§9, MEASURED).
  - `M.logistic_chord_doubling` (§§11–12).
  - The named open lemma, as `Q.coset_deficit_separation` (§10).
- *The power-sum tape.*
  - `M.power_sum_recurrence_run_bound` (§13).
  - `M.split_prime_kills_a_three_term_sum_at_mu16` (§§13, 22): `1 + ζ₁₆ + ζ₁₆³ ≡ 0` above 17.
  - `M.gap_merge_formula` (§15): `L(E) = 2^v(L(R)+1) − 1`.
  - `M.odd_power_sums_see_only_the_asymmetric_part` (§17).
- *The sheet.*
  - `M.asymmetric_blank_run_census` (§§18, 24–29, MEASURED).
  - `M.character_sign_patterns_have_no_odd_zero` (§§31–33).
  - `M.odd_run_is_a_wronskian_run` (§§34–35).
  - `M.sign_cut_bound` (§§42, 44): `L ≤ M/2 − 2`.
- *FRI and the count.*
  - `M.fri_fold_zero_survives_one_challenge` (§§21, 45).
  - `M.odd_run_character_sum` (§§51–52).
  - `M.odd_run_count_small_prime_calibration` (§§52–53, 57, MEASURED).
- *Named open lemmas, as questions.*
  - `Q.asymmetric_gauge_odd_window` (§19): 4096 consecutive odd zeros.
  - `Q.odd_run_square_root_cancellation` (§51): the square-root threshold meets 2^-128 at L = 4096.
- *Claims (3).*
  - `K.coding.soft_routes_to_the_coset_deficit_are_closed` (TERMINAL; §§7, 12, 14).
  - `K.coding.no_halving_induction_bounds_the_odd_run` (TERMINAL). The note refutes its own hoped bounds: run ≤ 2, ≤ k−2,
    L(M) ≤ L(M/2)+1 and pencil run ≤ 2, at F_97, F_193 and F_257.
  - `K.padic.the_carry_depth_labels_a_field_zero_but_cannot_exclude_it` (§§20, 22–23).

Attested from this note:
- §13's characteristic-0 classification goes onto `M.spectral_gap_theorem_on_a_cyclic_2group`.
- §7 goes onto `M.subgroup_below_gauss_range`.

Harness caveats, written into `verified_how`:
- `experiments/o026sz_subgroup_deficit.py` is **untracked**. The tracked `o026sz_level128_lattice.py` is a different script.
- §§29, 36, 47, 52–55 name no script in the repository.
- `o026ta_asymmetric_run.py` is tracked. It shares its stem with the 2-adic lane's `o026ta_first_turn_images.py`.
- §55's second witness sheet is printed with 15 symbols. That is a note defect, recorded in the claim.

Not banked, logged only:
- §30 (automata), §40 (higher signs and Gauss sums), §47 (the odd tiling), §48 (the p-force: see the quarantine), §54 (the
  length-8 slope census), §62 (the minors restatement), §16 (folded into the gap-merge `holds_when`).

#### 4. ANTIPODAL_POSITIVITY and round note §172

**The reader's flag about (K1) is respected.** The note's "(K1)" is `e_j(T) ≠ 0` for pair-free `T`, which is
`Q.safety_j`. It is **not** `Q.keystone.K1`. Every link goes to `Q.safety_j`, and the fence says so.

Minted:
- the principle, `K.cyclotomic.antipodal_positivity_is_the_remaining_principle` (§0 together with R§172);
- `M.one_tick_law` (B1), linked `kin` to the class descent of `M.pair_free_extreme_layers_nonvanishing`;
- `M.middle_record_is_a_hafnian` (B2);
- `M.record_tangent_is_an_einstein_sum` (B3, merged with FOLD_CALCULUS §XVII's position split, which cites it). Its exp half is
  `M.locator_odd_moment_factorisation`, so it was attested there and connected by a step;
- `M.pair_free_record_cancellation_census` (B4, B6, B7, B8; MEASURED, o026qs);
- `M.sigma_profile_convexity` (A5–A6, MEASURED);
- `M.circle_formula_for_sigma_moments` (A7, MEASURED; its literal `[X]` is in `holds_when`);
- `M.blaschke_fibres_carry_clark_designs` (B9);
- `K.cyclotomic.archimedean_positivity_cannot_prove_record_nonvanishing` (B10 together with INDEPENDENT §57, TERMINAL);
- three questions: `Q.exchange_lemma_shortest_swap`, `Q.weighted_lam_leung_blaschke_rigidity` and `Q.birth_tick_lemma_L2`.

Directions 1, 3 and 5 (butterfly-pair positivity, reflection inheritance, Cartwright) went into a STATUS append on `Q.safety_j`,
not into new questions.

**RSC (B4) is held as data only.** The corpus has **no** RSC node, so there was nothing to link to. The census node's `holds_when` carries the scope
warning:
- (RSC) is false at |T′| = 9, n = 64 (`notes/RSC_REFUTED_20260917.md`, 5130410d);
- (DAP) survives.

Left to B7, the Kummer-trace banker, whose staging already carries the Stieltjes nodes:
- A1 "not generic";
- A2's `[X]` on fold-time doubling (B7 has it on `M.skeleton_dilation_law`);
- A4, tropical Hermite–Biehler;
- §1 R1/R2, and §5's retraction list (B7 has `M.weighted_single_cluster_law` REFUTED).

The "disk and tree" reading of §3 was not banked; it is a reading.

#### 5. FOLD_CALCULUS

**Sections I–XVI restate framework §§0–25 and SMOOTH_DOMAIN_TECHNIQUES §§0–28.** Those are digests RX-B and SD, which other
bankers are banking now, and their nodes are not yet in the graph. Minting them here would duplicate those nodes. Attested
instead:
- §§I–II go onto `M.fold_basis_depth_frame`. Its own `holds_when` already says "restated from FOLD_CALCULUS §II".
- §XX goes onto `M.imaginary_alphabet_turn_expansion`. **Confrontation:** `ξ = η − 2x⁻¹` with the Hasse expansion along
  `D = Σx⁻¹∂/∂η` is exactly §XX's "Taylor expansion along the conjugate field".
- §XXI goes onto `M.ladders_are_pell_coordinates`. **Confrontation:** `R ± √2 S = CD, AB / Πσ`, through the diagonal eighth
  roots, is §XXI's octagon-star factorisation.

Minted from §§XVII–XXVI, which are the note's own and have their own harnesses:
- `M.ruler_of_the_two_power_row`: `v₂C(2^m, j) = m − v₂(j)` is the fold time. One node carries three provenance tuples, from
  FOLD_CALCULUS §XVII, INDEPENDENT §43 and INDEPENDENT §38, because it was derived three times.
- `M.chirality_is_a_full_turn_deep`: `v(y_k − y_{−k}) = n + 2`.
- `M.octagon_dictionary_for_the_stars`, linked `kin` to `M.spectral_certificate`, which holds the same bilinear `W`.
- `M.antipodal_event_excess`: `excess = 28 + (E(rest) − floor)`, at most 84, which is below 2n at 64. It `derives-from`
  `M.antipodal_merge_rule` in the Ψ normalisation.
- `M.first_gram_radius_is_a_difference_correlation`.
- `M.first_gram_radius_census_level64`, MEASURED (o026rj). It is `kin` to `M.level64_seven_point_excess_census`: the same
  1,464,320 live sets.
- `Q.first_gram_radius_bound`, which is (G1).

§XIII's `[X]` and §§XIX/XXIII went into a STATUS append and attestations on `Q.refl_depth_bound`:
- the absolute constant c is refuted, and the excess is linear in n;
- the octagon induction, where steps 1–4 are exact and (G1), (G2) remain;
- the three residual digits (O), (W\*) and (D).

No tombstone was minted for "excess ≤ one carry", because RX-B's banker holds "(R′) retracted as an absolute constant" from the
framework side.

#### Quarantine (1)

- *The claim.* FOLD_CALCULUS §XXII says "Mersenne fields are the extreme attack case".
- *What it conflicts with.* INDEPENDENT §48: a Mersenne prime has a 2-Sylow subgroup of order 2, so no smooth domain of order ≥ 4
  lives in F_p^×. A prize prime `p ≡ 1 mod 2n` cannot be Mersenne.
- *What is banked.* Neither statement as a live claim.
- *What would settle it.* Which setting the sentence means: the circle group of order dividing p + 1, which lives in F_{p²}, or
  something else.

#### The same mechanism under several names (links made in this batch)

| mechanism | here | older or other frames |
|---|---|---|
| the coset split of a 2-power set (butterfly) | `M.subset_sum_law_folds_by_twisted_autocorrelation` (the subset-sum law over F_p) | `M.butterfly_split_by_parity` (one locator over Z[ζ]); `M.ternary_is_binary_through_the_involution` |
| 2 inside the domain / the domain inside ⟨2⟩ | `M.doubling_evaluates_the_linear_coefficient` | `M.radix_levels_are_two_power_torsion_of_two` (the dual condition, fenced) |
| the rung is one past a structural gap | `M.gap_merge_formula` (power-sum tape over F_p) | `M.lucas_gap_theorem` (2-adic), `M.fold_descent_is_tight`, `M.pencil_window_as_virtual_polygon` |
| odd power sums see only the asymmetric sheet | `M.odd_power_sums_see_only_the_asymmetric_part` | `M.locator_odd_moment_factorisation` (places §124, char 0) |
| a zero survives a fold for one challenge | `M.fri_fold_zero_survives_one_challenge` | `M.two_fold_erasable_error_sets` (MOD_FOLD M29) |
| the no-interference valuation staircase | TRIANGLE §1 (attested) | `K.padic.the_valuation_is_tie_free_hence_exact`, `M.fold_basis_depth_frame`, `M.horizon_valuation_reduced`, `M.escape_digit_law` |
| the Kummer ruler at a 2-power row | `M.ruler_of_the_two_power_row` (three derivations) | `M.kummer_mask`, `M.displacement_calculus`, PLACES §75 (PL-A) |
| min-plus gluing with a parity correction | `M.sigma_profile_convexity` | `M.merge_rule_min_plus_parity`, `M.tropical_valuation_conjecture` |
| the fold is root squaring | `M.logistic_chord_doubling` (`q(2x) = q(4 − q)`), `M.record_tangent_is_an_einstein_sum` (tanh doubling) | `M.lucas_lehmer_fold_law`, `M.graeffe`, `M.descent_equations`, `M.pell_fold_is_a_norm` |
| archimedean input alone cannot decide | `K.cyclotomic.archimedean_positivity_cannot_prove_record_nonvanishing` | `K.cyclotomic.the_circle_alone_cannot_prove_core2`, `K.cyclotomic.archimedean_size_bounds_the_depth_only_linearly` |
| one-challenge / one-ratio budgets | `M.odd_run_character_sum` (2^M against p^L) | `M.tiv_counting_crossing` (3^L against p), `K.coding.both_halves_of_the_prize_are_one_count` |

#### Contradictions

- None against a live corpus node.
- The reader's two intra-chunk tensions:
  - §108's number is held as an update;
  - the Mersenne sentence is in quarantine.

#### For the coordinator

**B7 (KUMMER_TRACE) links**, to add once both batches are merged:
- `M.sigma_profile_convexity` `kin` `M.tropical_committee_gluing` and `M.two_adic_stieltjes_property`.
- `Q.birth_tick_lemma_L2` `kin` `Q.two_adic_stieltjes_property`.
- FOLD_CALCULUS §XXIII step 4 is B7's `M.quarter_turn_pair_trichotomy`. Attest the FC anchor "The fold relation `Ψ(S²) = Ψ(S)² + δ`
  gives three cases" there.
- B7's `M.certificate_mod2_is_a_pell_wronskian` is `kin` to `M.imaginary_alphabet_turn_expansion`, which now carries FC §XX.

**RX-B and SD bankers.** FOLD_CALCULUS §§I–XVI should be attested onto their nodes, not minted. The anchors are verified in
`SCRATCH/work_B6/dig.json`, under ids `f3`–`f16`:

| FOLD_CALCULUS | RX-B node |
|---|---|
| §III | `rdbs-power-of-two-relations-are-antipodal` |
| §IV | `eisenstein-helix` |
| §V | `energy-is-torsion-zero-count` |
| §VII | `weierstrass-linear-growth-and-shell-zeros` / `iwasawa-element` |
| §IX | `fold-trace-of-the-pell-product` |
| §X | (budget) |
| §XIII | the (R′) retraction |
| §XV | (the 64+20 floor) |
| §XVI | `committee-expansion-with-spectator-weights` |
| §XIX (D) | `even-tier-descent-statement-D` |

**PL-A banker.**
- PLACES §75 (aa95ceb6) states the Pascal change of base, and the ruler `v₂C(2^k, j) = k − v₂(j)`.
- If PL-A mints these, it should attest `M.pascal_matrix_is_the_base_change` and `M.ruler_of_the_two_power_row` instead, or the
  coordinator should merge the nodes.

**RSC.** The corpus has no node for (RSC) or its 2026-09-17 refutation. A tombstone REFUTED by 5130410d would let the B4 data
link to it. That note is outside this chunk.

**FOLD_CALCULUS (W\*).** FOLD_CALCULUS's (W\*) ("a horizon zero never within 3/2 of a collector", framework §215) carries the same
label as MOD_FOLD's (W\*) in `Q.seed_excess_bound`. I did not check that they are the same inequality, so they are not linked.

#### What the chunk says is open

1. **The exact half.** The reverse inclusion of the kernel lemma (`Q.per_level_lemma_first_turn`), and (E) at conductor 128.
2. **The field half's linear coefficient.** The coset-deficit separation at |H| = 2^20 (`Q.coset_deficit_separation`).
3. **The field half's window.** The odd subwindow of 4096 (`Q.asymmetric_gauge_odd_window`) and its counting form
   (`Q.odd_run_square_root_cancellation`).
4. **Pair-free records.** (K1) through the exchange lemma, butterfly-pair positivity and (L2).
5. **The certificate's two-turn cap.** (G1) Gram radii (`Q.first_gram_radius_bound`) and (G2) seed births.
6. **The archimedean replacement of Descartes** for several vertices.

The prize is not proved.

---

## Batch 107 — 2026-10-20: gap backfill 6, merge of banker B4 — the framework note §131 and §§135–249 (2026-10-11..14)

**Coordinator decisions at merge.** (1) `M.lemma_S_skeleton_bound` CONJ → PROVED **for seven points only** (two live steps: Theorem U with the carry lemma, and the two-pair formula; the Kummer note calls the square-wave law "lemma (S) in its sharp form", `b661562b`). (2) B4's corrections to two batch-101 nodes are kept: `M.half_turn_law` is S148's wall-pair law refuted at S150, not a per-zero ceiling, so the overloaded name is recorded (`K.method.two_results_are_called_half_turn`). (3) The tombstone `M.per_zero_half_turn_ceiling` stands: §256 names it ("[X] retracted: the half-turn ceiling per zero (§233, §235)"), checked at source.


**Source.** `notes/RADIX2_DFT_FRAMEWORK_20261009.md`, lines 5845–11605:
- RX-E: §§188–249, written 2026-10-11 to 2026-10-14. Banked first, so that every correction was read before the text it corrects.
- RX-D: §131 and §§135–187, written 2026-10-11, with two `[X]` annotations of 2026-10-12 (`015e443b`).

All 242 digest anchors were re-resolved, and `apply_staging.py B4.json --anchors` exits 0 with no REPORT or LINT lines. A deliberately broken anchor was caught, so the check is live. Every node is `read_depth: NOTE`.

I re-read the load-bearing sections in the note myself:
- §154: the carry lemma, Schur, boxcar, census.
- §156: the square-wave law.
- §158: the butterfly.
- §164 and §175: the octagon formula and the reduction lemma.
- §§194, 196, 199, 200, 223, 226.
- §§233, 235, 241, 244.
- §256: the retraction that bears on this range.
- The SAFETY.md and S148/S150 texts behind `M.half_turn_law`.

The builder is `SCRATCH/work_B4/build.py`. Formula area: `framework`.

**Dependency on batches 100–102.** B3 (framework §§250–348) was already merged as batch 101 when I wrote this, so its ids are linked directly:
- `M.middle_record_count_law`;
- `M.frobenius_lift_on_the_ramified_ring` (the §278 tombstone);
- `M.carries_jump_a_turn`;
- `M.rigid_fold_sections_even_mod_half_turn`.

Two of this range's statements are read at their HEAD standing, which is set by B3's sections:
- §256 (`3e1d22f5`) retracts the per-zero half-turn ceiling of §§233/235 and (K1⁺⁺) in the form `8 ∤ e_j(T)` of §249. I banked the ceiling as a tombstone (below). §249's (K1⁺⁺) is attested onto the existing tombstone `M.K1pp_ceiling`.
- §278 (`9dbd4cff`) withdraws the δ-ring framing of §224 on the ramified ring. `M.certificate_witt_vector` is banked on the Laurent ring only, with a NOT line and a `kin` edge to B3's tombstone.

**Reconciled after batches 100–106 merged.** At the coordinator's request the dry run was re-run against the live graph, which now includes B7 (Kummer note), B10 (framework §§0–65 and the toolkit) and B6. It is clean, exit 0.
- The framework's §156 square-wave law is B7's `M.square_wave_law_seven_points` (Theorem U, PROVED). So I did not mint my own node. §§131, 156, 159 and §154's census were attested onto it.
- With Theorem U, lemma (S) at seven points is proved. The Kummer note reads it so itself (`b661562b`: "It is lemma (S) in its sharp form, because W ≤ 3n/4 and the model is exact below 3n/4"). `M.lemma_S_skeleton_bound` was therefore set to PROVED by `update/set`, with a live step from Theorem U plus the carry lemma. This is a coordinator item (below).
- Links were added to B7's `M.skeleton_dilation_law`, `M.fold_parent_square_plus_sine`, `M.lift_part_linear_birth_bound` (U_lin), `M.cherry_closed_floor`, `M.lift_flag_chain` and `M.excess_is_the_distance_to_one_root`. §167 was attested onto `M.atom_law_submask_expansion`, §173 onto `M.quarter_turn_pair_trichotomy`, and §178's U_lin text onto `M.lift_part_linear_birth_bound`. B7 refuted `M.lift_part_order_bound`, and its references here now point to U_lin.
- `M.vandermonde_sum_law` is now PROVED by B7 (`M.cos_sin_gram_minus_skeleton_square`), which settles B5's pointer elsewhere.
- B10's tombstones `M.excess_at_most_one_turn_plus_a_constant` (killed by §178's addendum `fe9ac92a`, which is in my range) and `M.excess_at_most_one_carry_over_the_floor` are linked by fenced `kin` from `M.conditional_linear_excess_bound`.
- **B11 (places §§0–102) is staged and not merged.** Its `_deferred_after_B4` block attests onto and edges to my ids: `M.product_formula_at_the_torsion_point`, `M.per_zero_half_turn_ceiling`, `M.orbit_formula_depth_is_a_resultant`, the closed-routes claim, `M.radix_law_octave_chord_basis`, `M.euler_characteristic_depth_formula` and `M.piercing_determinant_h_transform`. An in-memory merge of B4, then B11, then B11's deferred block gives 0 REPORT and 0 LINT. **B4 must merge before B11's deferred block.**

**Counts.** 1 object, 1 concept, 40 formulas, 6 claims, 2 questions, 1 literature record and 12 steps were minted.
- Of the 40 formulas, 2 are tombstones minted REFUTED and 38 are LIVE: 30 PROVED, 6 MEASURED, 1 CONJ, 1 DERIV.
- 51 attestations onto existing nodes.
- 3 edges on existing nodes.
- 10 updates: 5 STATUS or mechanism appends on formulas, one of which also sets `M.lemma_S_skeleton_bound` to PROVED; 3 question STATUS appends; and 2 corrections of mislabelled fields in batch 101.
- No pre-existing node is closed. Nothing is quarantined.

#### Banked

- **Object `O.lucas_order`** (FORMAL, §208). This is `j₀`, the carry-free order of `Ψ = G/(2i^N)`. The same number appears under four other names:
  - the first odd coefficient of `g_k`;
  - the Weierstrass degree;
  - `ord D(q₁q₂)`;
  - `4N + a + b`.

  §§200–244 reason about it constantly. Its NOT line separates it from the finite-level depth, from `O.depth_excess`, and from the c-adic order of `Q`.
- **Concept `C.square_wave_model`.** This is the carry-free model over `F₂((π))`. No existing concept carried it.
- **The square-wave lane (§§148–175).**
  - `M.carry_lemma_three_quarter_turn`: the skeleton equals its F₂ model below `3n/4`.
  - `M.committee_sum_is_staircase_schur`: `Σ Π(y_i+y_j) = s_{4321}`, together with the boxcar spectrum and Reed–Muller.
  - The square-wave law `skeleton ≤ W − 4` is not minted: it is B7's `M.square_wave_law_seven_points`, onto which §§131, 156, 159 and §154's census are attested.
  - `M.dilation_butterfly`.
  - `M.two_pair_reduction_lemma`: `G(0,0) = δ²X²`, plus Moore, Φ and the three-pair form.
  - `M.two_pair_seed_skeleton_formula`: PROVED for equidistant seeds, octagon included. The `−4` of `3n/4 − 4` comes from the odd side of a binomial parallelogram.
  - `M.five_point_pell_law`: MEASURED.
  - `M.level128_seven_point_census`: MEASURED.
  - `M.lift_law_only_at_equality`: MEASURED.
- **Fold-plane geometry.**
  - `M.fold_plane_misses_its_right_angle_at_two`: §157 claim 2, with the Cayley chart and §55's retracted hypotenuse sentence.
  - `M.angle_formula`: `G = uσ(z)(ρ+1)`, with the split-prime equivalence and the logistic map.
  - `M.collision_clock`.
  - `M.rotation_pencil`: §§147–151 in one node, since the programme stopped after §189.
- **The induction over N.**
  - `M.multi_pair_newborn_gap`: gap `≤ 5n/4 − 64` for every N, with the energy window. It `generalizes` `M.one_pair_newborn_excess`.
  - `M.survivors_are_odd_classes`.
  - `M.odd_tie_law`: PROVED given (D). It removes (U) as a separate link.
  - `M.conditional_linear_excess_bound`: DERIV. Its holds_when carries the whole superseded chain from §166 to §187.
- **Ties of openings.**
  - `M.cube_law_tied_openings` (§§188, 192, 193, 195).
  - `M.moment_formula_for_tied_openings` (§196, with §190's tie polynomial and its retracted uniform bound in holds_when).
  - `M.link_D_affine_plane_identity` (§197).
- **One series, the Chebyshev line, the radii.**
  - `M.octave_inequality`.
  - `M.power_series_zero_count`, which proves "newborn folds never gain".
  - `M.certificate_mod_two_committee_expansion`.
  - `M.chebyshev_line_collapse_factors`, which `implies` `M.refl4_lucas_lehmer_form` and adds the collapse factors.
  - `M.lucas_order_is_gram_smith_form`.
  - `M.root_approximation_at_the_seed_level`.
  - `M.accident_is_distance_to_sampling_point`.
  - `M.pascal_lift_law`.
  - `M.certificate_witt_vector`.
- **Turns.**
  - `M.radix_law_octave_chord_basis`.
  - `M.turn_conservation`: MEASURED, 91 harness readings and 192 scratch readings.
  - `M.least_action_and_turn_unit_anomaly`: `v(u_n+1) = 3/2` turn exactly.
  - `M.euler_characteristic_depth_formula`: MEASURED, 121/121.
  - `M.lucas_row_staircase`: MEASURED. It is the floor of the asymmetric law.
  - `M.orbit_formula_depth_is_a_resultant`.
  - `M.product_formula_at_the_torsion_point`: with §245's budget, and the retracted "accident orbits are clean".
- **Field side.**
  - `M.subset_sum_design_identity`: strength `2n − 1` against the moment `p − 1`, plus §240's small-generator table.
  - `M.piercing_determinant_h_transform`: with §243's "octaves add a bit".
- **The open statement.** `M.tie_lemma_half_turn_cap` is CONJ and LIVE.
- **Claims (6).**
  - `K.cyclotomic.lemma_S_is_a_characteristic_two_statement`.
  - `K.cyclotomic.the_orientation_free_half_of_the_seed_bound_is_proved`.
  - `K.cyclotomic.the_octave_induction_needs_only_a_tie_cap_and_the_radii` (DERIV).
  - `K.cyclotomic.the_level64_lift_accident_is_one_resonant_shape` (MEASURED).
  - `K.cyclotomic.low_complexity_probes_cannot_see_the_accident` (MEASURED, five closed routes).
  - `K.method.two_results_are_called_half_turn`.
- **Questions.**
  - `Q.octave_transfer`: (O) and (O-nv), with `about` edges to the inequality, the series and the H tombstone.
  - `Q.lucas_order_radii_bound`: (G1).
- **Literature.** `L.two_adic_depth_of_cyclotomic_sums_frames` (PARTIAL, as_of 2026-10-13) holds the §143/§148/§230 recall. No search was logged, so nothing in it is FOUND.
- **Steps (11).**
  - The butterfly, B7's `M.skeleton_dilation_law` and the carry lemma lead to `M.dilation_identity`.
  - The reduction lemma and Schur lead to the two-pair formula.
  - Two independent routes lead to `M.lemma_S_skeleton_bound`: the two-pair formula and the carry lemma (hypothesis: two-pair seeds only), and Theorem U (`M.square_wave_law_seven_points`) and the carry lemma (all seven-point configurations).
  - The merge rule leads to the multi-pair gap.
  - The open-pair decomposition and committee parity lead to the odd-tie law (hypothesis: (D)).
  - The cube law leads to the moment formula.
  - The twist-free transfer and the Frobenius lift lead to `M.octave_rule` (hypothesis: the law holds at X and X²) and to `M.octave_inequality`.
  - The mod-2 expansion leads to the Gram/Smith form.
  - The square-class dichotomy leads to root approximation.
  - The Chebyshev line and `M.core2_lucas_lehmer` lead to the orbit formula.

**Tombstones (2, both likely to be re-derived).**
- `M.zero_confinement_conjecture_H`, killed by `ec01c6ae` (§205). Conjecture H says every zero sits at a level at most the finest chord, and it would have given (O) outright. The counterexample is `(25,57,137,149,173,225,233)` at 128, which has 56 zeros at level 56 > 32.
- `M.per_zero_half_turn_ceiling`, killed by `3e1d22f5` (§256). It is the per-zero law (T4-ζ) of §§233, 235, 241 and 244.
  - The `why_closed` field states that the counterexample is on the record side (content three of `e_63` at h = 128). §249 had identified the record side with the lane's ceiling.
  - No Chebyshev-line reading at levels ≤ 256 violates the per-zero bound.
  - The tie cap is not named in the [X].

Every other in-range `[X]` is held in the `holds_when` of its surviving form:
- §55's hypotenuse sentence;
- §131's "top quad" sentence;
- §147's octagon-only and ρ-list samples;
- §190 claim 3 and the O–M addendum;
- §212's first version;
- §218's harness;
- §§222–225's "accident at 128" labelling;
- §231 claim 5;
- §239's chat claim;
- §245's clean orbits;
- §247's two-charge tie;
- §248's second-Witt hypothesis.

§179's half-turn per fold is not re-minted: it is the existing tombstone `M.hidden_excess_half_turn_per_fold` (MOD_FOLD M24). §§179, 174, 178 and 194 were attested onto it.

**Attested, not minted.**

| existing node | restated at |
|---|---|
| `M.pell_fold_is_a_norm`, `M.graeffe` | §137 `P(√2)P(−√2) = Πη_{2k}`; §198 Graeffe–Chebyshev `P_X(T)P_X(−T) = (−1)^N P_{X²}(T²−2)` |
| `M.hole_norm_is_the_floor`, `M.ladders_are_pell_coordinates` | §238 universal product formula `b + √(2s)a = Π(√(2s) − v_i)`, and §137 |
| `M.fold_plane_norm_form_one_digit_from_euclidean` | §135 metric `g = diag(1,−1) − π_K e_D⊗e_D` |
| `M.twist_free_transfer` | §194 (`G = i^N W`, 11,432/11,440), §178 addendum, §177 product rule, §165 Hilbert carry layers |
| `M.frobenius_lift_octave_law` | §199 `Ψ(X²) = Ψ(X)² + 2δΨ(X)` (the note says it is M25 claim 2); §201 `δ(a+b) = δa + δb − ab` |
| `M.octave_rule` | §§144, 151, 166, 168, 194 (exact conservation between collisions), plus a mechanism append and a step |
| `M.mixed_term_depth` | §189 `v(M) = 2n + 28 + 2dl + 2d`, split `O_a + O_b + M`, cap μ; §§183–184 char-2 square |
| `M.open_pair_decomposition` | §187 Möbius cube identity; §182 quarter-turn factor expansion (made exact by §187) |
| `M.seed_order_of_zero` | §161 seed three-term split |
| `M.five_pair_factorisation` | §199 `G₅ = 2iΠ(x_i+x_j)H₅` (452 terms, the same S); §155 quotient; §178 L1 |
| `M.W_star_seed_cap`, `M.lift_part_order_bound`, `Q.seed_excess_bound` | §178 (ET)/(W*) and its addendum; §187 `u ≤ e·n/2 + 4`; §190 O–M retraction; §198 char-2 form |
| `M.lemma_U_unit_bound`, `M.excess_bound_2n_minus_16_every_N` | §§146, 166, 178 (the `015e443b` [X] annotations), linked rather than re-minted, as B5 asked |
| `M.lemma_S_skeleton_bound`, `M.maximal_skeleton_dilation_law`, `M.content_bound_one_turn_above_floor` | §131 census, §146, §159 |
| `M.fold_basis_depth_frame` | §244 turn recursion `8d+4 = n·r + J_r` and §226's one-turn lemma, both the case `c < n` of that frame |
| `M.horizon_valuation_reduced`; `K.padic.the_valuation_is_tie_free_hence_exact` | §210 series depth formula; §249 identification `v(e_j) = h·r + J_r` |
| `M.certificate_in_horizon_field` | §243: the odd divisors of the norm are the split primes ±1 mod n/2 |
| `M.odd_part_lemma` | §217 parity halves |
| `M.halved_certificate_fold_agreement` | §151 fold polar `H(x²) = ωH(x)²` |
| `M.two_fold_erasable_error_sets` | §206 Cayley phase `γ* = −x(1+ρ)/(1−ρ)`, the same erasing challenge |
| others | §140 → `M.death_criterion`; §142 → `M.cauchy_binet_moment_determinant`; §143/§144 → `M.lucas_divisibility_angle_rule`; §145 → `M.depth_relation_determinant`; §148 → `M.tile_tree_adder`; §149 → `M.byte_law`, `M.imaginary_alphabet_turn_expansion`; §152 → `M.antipodal_merge_rule`; §153 → `M.certificate_is_an_imaginary_part`; §160 → `M.max_modulus_depth_bound`, `K.cyclotomic.archimedean_size_bounds_the_depth_only_linearly`; §§166/182/194 → `K.cyclotomic.the_depth_bound_reduces_to_seeds`; §§170/240 → `K.cyclotomic.two_is_the_only_prime_with_structure`; §§141/146 → `K.padic.committee_cancellation_is_a_whole_tree_phenomenon`; §§166/172 → `M.one_pair_newborn_excess`; §135/§154 → `M.level64_seven_point_excess_census`; §249 → `M.K1pp_ceiling` |

**Confrontations that changed a decision.**
1. **MOD_FOLD got there first.** The framework's §§189, 194, 199 and 178 are the same session as MOD_FOLD M23–M28. Four nodes were therefore attested, not re-minted:
   - `M.mixed_term_depth`;
   - `M.twist_free_transfer`;
   - `M.frobenius_lift_octave_law`;
   - `M.W_star_seed_cap` / `Q.seed_excess_bound`.

   §194 contributes its numbers through a holds_when append on `M.twist_free_transfer`. Those numbers are the Wronskian `G = i^N W` [P], 11,432/11,440 with the 8 exceptions on the §110 orbit, and the `a22164a5` correction.
2. **B5's pointer on §§154–159 holds only in part.** §158 makes the skeleton part of `M.dilation_identity` the radix-2 butterfly. The butterfly is [P]. Which half leads is [T] in the framework and proved in the Kummer note (`M.skeleton_dilation_law`). So the identity was given a step and a mechanism append. It stays MEASURED because its lift part is not covered.
   - No section in my range proves `M.vandermonde_sum_law`; B7 has since proved it from the Kummer note.
3. **The octave rule stays MEASURED.** §194 claim 4 proves conservation wherever the twist-free law holds at X and X². That law is [T], so the octave rule gains a step and a mechanism append, not a status change. The open part is `Q.octave_transfer`.
4. **The two-pair formula is PROVED, with its scope written.** §175 proves the reduction for equidistant seeds, and §164 claims 1–5 are identities. So every octagon seed is a theorem in the square-wave model.
   - By the carry lemma, those values (≤ 3n/4 − 4 < 3n/4) are true skeletons.
   - Swapped and unequal-energy seeds rest on §181, with the corrections computed to 128. The holds_when says so.
   - A step from the formula and the carry lemma to `M.lemma_S_skeleton_bound` carries the hypothesis "two-pair seeds only".
5. **"Half-turn" is overloaded, and batch 101 mislabelled one node.** B3's fence on `M.rigid_fold_sections_even_mod_half_turn` and the holds_when of `M.carries_jump_a_turn` call `M.half_turn_law` "a per-zero ceiling refuted in §256". I read SAFETY.md at `c426586` and the commit texts of S148 (`62fb1d1e`) and S150 (`8be4fe03`).
   - `M.half_turn_law` is the September wall-pair law that every phase set is half-turn closed (`S = S + h/2`). S150 refuted it with a phase set with `m_S² ≠ 0` at h = 16.
   - Both fields were corrected by `update/set`. Each now points at the right tombstone, and the per-zero ceiling is its own node.
   - The hazard is recorded in `K.method.two_results_are_called_half_turn`, which lists five results: SAFETY's law, the per-zero ceiling, the twisted model's half turn per fold, the tie lemma, and §257's half-turn lemma.
6. **What §256 kills, and what it does not.** The [X] sentence names the per-zero ceiling (§§233, 235) and (K1⁺⁺). It does not name §223's tie cap or §226's turn conservation.
   - The per-zero ceiling implies both, so killing it removes their proof route, not the statements.
   - The tie cap is banked LIVE CONJ and turn conservation LIVE MEASURED. Each node's holds_when says this.
7. **Other lanes' costumes, found by the confrontation.**
   - The Kummer trace note (same day) holds the same objects:
     - `M.char2_staircase_hankel_form` is the staircase committee sum in Hankel form;
     - `M.certificate_mod2_is_a_pell_wronskian` is Ψ mod 2 as a Wronskian;
     - `M.lemma_F_for_odd_attainment_seed_births` is odd attainment ⇒ G ≠ 0;
     - `M.witt_split_of_the_committee_sum` and `Q.link_C_beyond_three_quarter_turn` are link (C) beyond 3n/4.
   - Earlier framework sections hold `M.staircase_branching_and_virtual_antipodes` and `M.fold_plane_norm_form_one_digit_from_euclidean`.
   - All of these are linked by fenced `kin` edges or attestation. None was duplicated.
8. **Closed routes.** §141 attests `K.padic.committee_cancellation_is_a_whole_tree_phenomenon`. The new claim `K.cyclotomic.low_complexity_probes_cannot_see_the_accident` covers the probes that claim did not name:
   - the diagonal (§138);
   - two-word pencils (§246);
   - the sheet basis (§247);
   - odd mods (§248).

   It carries three evidence records with nulls.

**The same mechanism under several names.**

| mechanism | costumes | link |
|---|---|---|
| fold = Graeffe on the Pell product | Pell fold (B5 §§66–134); §137 diagonal; §151 fold polar; §198 Graeffe–Chebyshev; MOD_FOLD hole norm; the digital-lane Graeffe | attestations ×5 |
| the true certificate is one turn plus a carry-free derivative | MOD_FOLD M24–M28; framework §§177, 194, 199; Kummer note's Pell Wronskian mod 2 | attest + `kin` |
| odd count of cheapest terms ⇒ no cancellation | committee parity (CORE2); floor law (B5 byte law); §149 zero-ISI; §176 openings; §187 odd-tie law; §204 committee expansion mod 2; Kummer lemma (F) | attest, `kin` ×3, one step |
| merge rule / restriction rule | refl4 7.5, Θ41, framework §116 (B5, B9); §152 antipodal factor; §154 restriction `s_δ(y,t,t) = s_δ(y)`; §204 `Ψ̄(x,x,rest) = η⁴Ψ̄(rest)`; §182 p pairs | attest + `kin` + step to the multi-pair gap |
| the fold conserves the excess between collisions | §144 phase invariant; §160 2-adic share; §168 58/58; §194 Frobenius of `D(q₁q₂)`; §200 zeros never gain; §226 turn conservation | attests on `M.octave_rule` + step + `M.power_series_zero_count` |
| valuation = first nonzero digit in a basis of distinct valuations | Theorem C (Lucas L11); FOLD_CALCULUS fold basis; framework §§105, 210, 226 (octave-chord basis), 244 (turn recursion) | attests + `kin` from the radix law |
| half a turn | five results (see above) | `K.method.two_results_are_called_half_turn` |
| Schur functions of the configuration | rectangular minors (wall pair); staircase `s_4321` (§154); Hankel form (Kummer); `P_δ` branching (earlier framework) | `kin` ×3 |

**Contradictions.** None between live nodes. The one wrong statement found was batch 101's description of `M.half_turn_law`. It is a labelling error, not a mathematical contradiction, and is corrected above.

**Quarantine.** None.

**Not banked, with the reason.**
- §136 synthesis ("Frobenius coincidence of digit windows"): [D] framing; its content is in the square-wave nodes.
- §§139/140 necklace object: a finite model at 64, superseded by the square-wave model. It is cited only inside `M.collision_clock`.
- §141 translation covariance, §149 Cheung–Marks prediction, §150 Lagrange fair share, §152 nine-coefficient Hahn–Banach step, §153 cosine = sine and Hilbert defect, §155 full-horizon polygon (depth 3n): identities or data with no downstream use. The later chain replaced them.
- §147 first-order tie, §159 defect knockouts, §161 Hasse tie, §167 epicycles, §173 dominated/cancelling dichotomy, §179 "letters are squares": evidence or anatomy absorbed into the formulas that explain them.
- §191 fibre factorisation `1 − ω = Π(1 − x)`: classical.
- §207 two-term pencil at the rung (attack side; subset sums of μ₁₆ have depth ≤ 7): a toy instance of `M.contracted_two_term_lines`'s shape.
- §§219–220 four-moment form: a closed form with no downstream use.
- §234 pole-order law: corrected as "not general" by §238.
- §247 Gauss-sum phase [D]: named in `M.subset_sum_design_identity`'s holds_when. It is not a new question, because `Q.K3_cleanness` and `Q.tiv` already hold the field side.
- Objects not minted (vocabulary, budget):
  - opening and tied cube (§§182, 188);
  - the §110 orbit;
  - the Frobenius defect;
  - the sampling polynomial;
  - `g_k`;
  - `Q = Ψ/y₂`.

  Each is defined in the holds_when or symbols of the formula that uses it.

**What the chunk says is open.**
- The octave transfer (O)/(O-nv): `Q.octave_transfer`.
- The orientation cap (W*): `Q.seed_excess_bound`, in fold form `M.tie_lemma_half_turn_cap`, with its base `M.root_approximation_at_the_seed_level`.
- Link (D) beyond the proved cases.
- The radii bound (G1): `Q.lucas_order_radii_bound`.
- The field-side instance at the named prime.

After §256, "the third turn is bounded" is false on the record side, and no proof of the prize can rest on it. The prize is not proved.

**For the coordinator.**
0. **Status change on a batch-99 node.** `M.lemma_S_skeleton_bound` is set from CONJ to PROVED, for seven points. The grounds:
   - B7's Theorem U node, PROVED;
   - the carry lemma;
   - the Kummer note's explicit identification of the two (`b661562b`).

   Two live steps support it: Theorem U with the carry lemma, and the two-pair formula, which covers two-pair seeds only. Neither note writes the words "(S) is proved". If you want that literal sentence before changing a status, drop the `set` and keep the step.
1. I corrected two fields of batch-101 nodes by `update/set`:
   - the `edges` of `M.rigid_fold_sections_even_mod_half_turn`, which gains a second fenced `kin` to the new ceiling tombstone;
   - the `holds_when` of `M.carries_jump_a_turn`.

   If you prefer batches not to edit each other's nodes, drop those two updates and make the fix yourself. The evidence is in confrontation 5.
2. `M.per_zero_half_turn_ceiling` is closed on the strength of §256's explicit [X]. That counterexample is a record `e_j(T)`, not a Chebyshev-line certificate. If you read §249's identification [D] as too weak to transfer the refutation, the alternative is LIVE CONJ with a `contradicts`-free note. I followed the note's own retraction ("a later statement wins").
3. Batch 99 (B5) and batch 98 (B9) both hold the antipodal merge rule (`M.antipodal_merge_rule`, `M.antipodal_pair_is_a_shear`). I attested §152 to the first only, so the two are still not linked to each other.
4. These formulas carry their numbers from scratch runs that are not in the repository; the harnesses replay rows:
   - `M.level128_seven_point_census` (census128g.py, 2.5 h);
   - `M.two_pair_seed_skeleton_formula` (twopair3.py);
   - `M.odd_tie_law` (census128g, census64_9).

   Each `verified_how` says so.

**Ids minted (for later bankers to link, not re-mint).**
- **Object and concept:** O.lucas_order; C.square_wave_model.
- **Formulas:**
  - M.fold_plane_misses_its_right_angle_at_two, M.angle_formula, M.collision_clock, M.rotation_pencil
  - M.carry_lemma_three_quarter_turn, M.committee_sum_is_staircase_schur, M.dilation_butterfly
  - M.two_pair_reduction_lemma, M.two_pair_seed_skeleton_formula, M.five_point_pell_law, M.level128_seven_point_census, M.lift_law_only_at_equality
  - M.multi_pair_newborn_gap, M.survivors_are_odd_classes, M.odd_tie_law, M.conditional_linear_excess_bound
  - M.cube_law_tied_openings, M.moment_formula_for_tied_openings, M.link_D_affine_plane_identity
  - M.octave_inequality, M.power_series_zero_count, M.zero_confinement_conjecture_H (REFUTED), M.certificate_mod_two_committee_expansion, M.chebyshev_line_collapse_factors
  - M.lucas_order_is_gram_smith_form, M.root_approximation_at_the_seed_level, M.accident_is_distance_to_sampling_point, M.pascal_lift_law, M.tie_lemma_half_turn_cap, M.certificate_witt_vector
  - M.radix_law_octave_chord_basis, M.turn_conservation, M.least_action_and_turn_unit_anomaly, M.euler_characteristic_depth_formula, M.lucas_row_staircase
  - M.per_zero_half_turn_ceiling (REFUTED), M.orbit_formula_depth_is_a_resultant, M.product_formula_at_the_torsion_point, M.subset_sum_design_identity, M.piercing_determinant_h_transform
- **Claims:** K.cyclotomic.lemma_S_is_a_characteristic_two_statement, K.cyclotomic.the_orientation_free_half_of_the_seed_bound_is_proved, K.cyclotomic.the_octave_induction_needs_only_a_tie_cap_and_the_radii, K.cyclotomic.the_level64_lift_accident_is_one_resonant_shape, K.cyclotomic.low_complexity_probes_cannot_see_the_accident, K.method.two_results_are_called_half_turn
- **Questions:** Q.octave_transfer, Q.lucas_order_radii_bound
- **Literature:** L.two_adic_depth_of_cyclotomic_sums_frames

---

## Batch 108 — 2026-10-20: gap backfill 6, merge of banker B11 — the places note §§0–102 (2026-10-14/16), and its deferred links into batch 107


**Source.** `notes/PLACES_AND_TRANSFORMS_20261014.md` §0–§102, through the digest PL-A. The note was written as the intuition companion of RADIX2_DFT_FRAMEWORK §§243–302. Each places section shares its commit with a framework section, so the same blob pair carries both.

**Framework coverage at the time of this batch.**
- Framework §§250–302 is already banked in batch 101 (B3), and §§349–402 in batch 100 (B2). Their logs were read in full and every id was checked against the live graph.
- Framework §§188–249 belongs to B4, which is **staged but not merged**. B4.json appeared while this batch was being built and mints several places §0–§16 twins from the shared commits.
- Those duplicates were dropped from this batch. Their places provenance is carried under `_deferred_after_B4` (see the reconciliation section below).
- Batches 102–106 were merged during the build (B1, B8, B7, B10, B6). The final dry run is against that graph.

**Reading.** Read at source in the note:
- §0, §3 (all of it), §5, §7, §9, §11.2, §13, §14, §16–§21, §27–§28, §36–§37, §41–§47, §55, §57, §63–§68, §74–§81, §88.

Everything else was banked from the reader's verified anchors, opened where the decision depended on the wording.

**Anchors.** Every places anchor (116) was re-resolved by first appearance in the note's history. The S150 note and STATE.md anchors were checked by hand.

**Dry run.** `apply_staging.py B11.json --anchors` against the live graph after batch 106: exit 0, with no REPORT and no LINT lines. A simulated merge of B4.json, then B11 with its deferred block applied, is also clean (0 REPORT, 0 LINT; `work_B11/sim.py`). Builder: `SCRATCH/work_B11/build.py`. Formula area `places`.

**Counts.**
- 15 formulas: 12 LIVE (10 PROVED, 2 MEASURED) and 3 tombstones (2 REFUTED, 1 SUPERSEDED).
- 3 claims: 1 LIVE and 2 SUPERSEDED.
- 1 question, 1 literature record, 6 steps.
- 57 attestations onto live nodes, including §75 onto B6's `M.pascal_matrix_is_the_base_change` and `M.ruler_of_the_two_power_row`, as the coordinator asked.
- 5 updates, 0 closures of pre-existing nodes, 0 quarantine.
- Deferred until B4 merges: 7 attestations, 6 edges, 1 step and 1 update.

Most of the chunk restates batch 101, so most of the work is attestation. That is the expected outcome for a companion note.

### What was minted, and why it was not an attestation

| id | places § | what it adds that the corpus lacked |
|---|---|---|
| `M.level_polynomial_is_the_iterated_fold` | §0.2–0.3, §3.1 | `Π(c − τ) = φ^k(c)`, and `log\|N\|_v` at **every** place: one orbit read at three absolute values. Kronecker/Jensen make the archimedean mass linear in the level (o026sd). |
| `M.certificate_fold_is_colemans_norm_operator` | §3.2 | (FQ)(c²−2) = Q(c)Q(−c): the depth folds, the Lucas order is a tower invariant, and the depth is v₂ of the constant term of F^kQ (o026se). |
| `M.certificate_is_even_on_the_sheet_cube` | §13 | MEASURED (o026si). The certificate is even in the sheet signs, and its depth over the cube follows the law of a random element's valuation. |
| `M.odd_torsion_zeros_are_collisions_mod_4m` | §14 | MEASURED (o026sj). An odd-torsion zero occurs exactly when the configuration collides mod 4m. |
| `M.record_turn_recursion` | §16, §51 | v = h·r + J_r for the **records** e_j(T). Gives (K1) ⟺ Δ_j ≠ 0 and (K1⁺⁺) ⟺ r ≤ 2. Reproduces the NS1003 conductor-128 census, 3843 records (o026sk). |
| `M.turn_to_turn_formula` | §21 | R/2 ≡ K + P₁ + t^{h/2}Q₀ and the loss/tie/accident rule (o026sn, 32/32). B3 had banked §252's tower identity only. |
| `M.unfold_is_the_quadratic_formula` | §25, §67, §4.1 | E(±X) = P ± √(P²−N): the sheet is the sign of a square root, and the fold is one AGM step. This is the correction §67 rests on. Framework §255, which B3 left unbanked. |
| `M.macwilliams_agreement_form` | §35 | Exact Fourier/Laplace/slice/Padé forms of the list and pencil counts (places-only). |
| `M.davenport_hasse_is_graeffe_for_gauss_sums` | §46 | Duplication as the signature move at p; the Jacobi sums of 2-power order are p's digits in the polygon's ring. |
| `M.piercing_is_imbalance_vanishing_at_the_base` | §74, §76 | STATE's "proof in digit form", Steps 1–3: exact piercing ⟺ Δ_i = 0, and piercing at p ⟺ Δ̂_i(ω) = 0. The antipodal carry is inherited at p; the new carries are L_ω ∖ (x^{N/2}+1). |
| `M.three_stabilisers_rooted_at_the_antipode` | §81 | Set, pencil and bad-γ-set stabilisers, and which proof step needs which (beyond B3's Burnside node). |
| `M.fold_pushforward_couplings` | §60, §63, §65 | Boolean layer sum = Frobenius trace of the fold-pushforward. Couplings (−2)^{\|J\|} are weak at 2 and strong at p. Content r counts are Gauss sums of degree r−1. Traces are signed counts and the prize is an unsigned sup. |
| `K.padic.no_digit_step_between_two_and_p` | §57, §64, §67, §68 | The surviving form of "§64 torsion dynamics": a finite module splits into primary parts, so no single-configuration induction runs between 2 and p. |
| `Q.stickelberger_for_boolean_layers` | §46, §51 | "the first new theorem to aim for". No existing question asked it. |
| `L.mestre_two_adic_agm` | §67 | NOT-FOUND: the one cross-place AGM needs the AGM's place to be the field's characteristic. Cited from memory on the page. |

**Steps (6).** A seventh step, orbit formula → product formula, is deferred until B4 merges.
- Orbit formula → Coleman norm.
- Tie-free valuation → record turn recursion.
- Turn recursion + carry polynomial → turn-to-turn formula.
- Descent equations → quadratic formula.
- Balance theorem + prime-ideal lattice → piercing is imbalance vanishing.
- Flip jet → pushforward couplings.

### Confrontations that changed a decision

1. **The certificate's turn recursion is already banked: attest, do not mint.** B4 reached the same verdict independently and attests framework §244 onto `M.fold_basis_depth_frame`, the content form v = n·m + c. I attest §3.5 onto that node too, and put the §3.5 census there. The brief asked for 8d + 4 = n·r + J_r (§3.5 / framework §244) to be minted if no §244 node existed. None does. But `M.horizon_valuation_reduced` (refl4 lane) is literally the same law, for the same certificate at the same point t = ζ_{2n} after the same reduction mod t^n + 1: v = n·s(k) + ω, with s = the content and ω the first index of minimal 2-adic valuation, which is J_r.
   - The §3.5 anchor is attested onto that node, and the §3.5 census (79/79 one-turn exact, 17/17 third-turn deviations, o026sf) is appended to `M.fold_basis_depth_frame`'s holds_when.
   - What is new in §16 is the **records** form, with (K1) ⟺ Δ_j ≠ 0 and (K1⁺⁺) ⟺ r ≤ 2. That is minted as `M.record_turn_recursion` and linked `kin` to the certificate form.
2. **The carry polynomial for every prime is B3's.** §20 and framework §251 share commit 9cbd0630, and `M.carry_polynomial_and_q_adic_turn_laws` already holds Φ_{ℓh}(1+π) = π^{(ℓ−1)h} + ℓS_ℓ, the ℓ²-gon gain, the 3-adic no-turn census, and §19's retracted prediction. So §3.5's "the carry across a turn is the square" (the ℓ = 2 case) and §20 attest that node. The §20 retraction stays in its holds_when, where B3 put it; I minted no tombstone.
3. **§27 (content three) is `M.middle_record_count_law`.** It is attested together with §18 (160 = 5h/2 at h = 64) and §24 (the conductor-128 certificate). The §27 retraction text is attested onto the tombstone `M.K1pp_ceiling`.
   - The **certificate** form of the ceiling, d ≤ j + half turn (§0.5/§3.3/§3.5, measured on 106 readings), is B4's tombstone `M.per_zero_half_turn_ceiling`. A tombstone of my own was dropped; the three places anchors are deferred attestations onto B4's node.
4. **`M.exact_growth_law_depth_saturates` was LIVE with a wrong scope.** Its holds_when calls M(h) "the maximal record valuation of the worst family", but §18 and §27 show that the maximum over sections is (k−1)h/2. Reading the recurrence showed both laws in one formula:
   - **the uncapped recurrence** h/2 + 2M(h/2) is exactly (k−1)h/2, the periodic-section maximum;
   - **the cap** 5h/2 − 6 is the base section, whose corrections stop at 4h − 12.

   Scope appended, §24 anchor attested, node left LIVE (it is true of the base section). The coordinator may prefer SUPERSEDED, in line with `K.padic.the_depth_saturates_at_two`. That node is attested with §17, which re-asserted "the depth saturates at characteristic 8" on 2026-10-14, the same day §27 refuted it. That is the evidence that the wrong reading recurs.
5. **§55 is overturned by a later computation.** §55 says "Goldilocks is lattice-generic at every 2-power level", and STATE checkpoint 9 repeats it. Framework §353 (c0dbbc6a, o026sz) finds λ₁ = √7 at level 128 for Goldilocks and BabyBear, below the Gaussian heuristic 3.9: both small STARK fields **are** resonant there. §55 only compared the radix relation, at levels 16, 64, 256 and 1024. Later wins: the claim is banked SUPERSEDED by `M.level128_prime_ideal_lambda1`, killed by c0dbbc6a. The 241-toy excess (×1.4, ×1.6) is unaffected.
6. **`M.half_turn_law` was mis-described in the corpus.** B3's holds_when on `M.carries_jump_a_turn` calls it "a per-zero ceiling refuted in §256". At source (S148 62fb1d1e, S150 8be4fe03) it is something else: "every phase set is half-turn closed, m_S² = 0". Three LIVE or dead results now share the name:
   - S148's law, which is refuted;
   - the per-zero certificate ceiling, which is withdrawn;
   - the two-term tie gain ≤ h/2, which is LIVE (§102).

   B4 independently minted `K.method.two_results_are_called_half_turn` ("five results") and resets `M.carries_jump_a_turn`'s holds_when itself. So my naming claim and my edit to that node were dropped. The S150 and §102 anchors are deferred attestations onto B4's claim. What remains here: the S150 anchor attested onto `M.half_turn_law`, and its content appended to that node's holds_when (it had none). **No support edge** touches `M.half_turn_law`.
7. **The Coleman question is answered.** `L.coleman_norm_operator` (09-08) found the formula to match Coleman's operator but withdrew the setting: NS1003 s54's involution acts on the evaluation variable. §3.2 works with the certificate as a polynomial in c, evaluated at the tower points c_n. There −c_{2n} *is* the Galois conjugate of c_{2n}, so the norm is in the tower parameter: Coleman's setting holds, and (Q(c_n)) is Coleman's series. The record's first question is now YES for the certificate. The second stays NO: there are no units, and the depth along the tower is unbounded. STATUS appended, verdict kept PARTIAL.
8. **§5 image × fibre is `M.census_identity`**, attested. (#bad γ)·(largest list) ≥ C(s, r) is the census identity's partition, with max ≥ mean.
9. **§4.4 is `M.sqrt_barrier`**, attested: Weil error 2^128 = ε*|F|.
10. **§1.1 is `K.combinatorics.safety_is_chebotarev_at_prime_power_order`**, attested: vanishing DFT minors at 2-power order versus Chebotarev at a prime.
11. **§7.3 is `M.ladders_are_pell_coordinates`**, attested.
12. **(Twist) §33 and (E) §76 are `Q.fold_loses_nothing_and_step_B`**, attested, as B3 decided. **(F) §76 is `Q.accident_budget_conjecture_IV`**, attested with a STATUS appended. **§86 is `K.coding.e_is_a_count_not_a_structure_theorem`**. **§77 attests the tombstone `M.frobenius_lift_on_the_ramified_ring`**, and §71 attests `L.buium_simanca_arithmetic_pde`.
13. **§88's 2^−93 is `M.prime_averaged_accident_budget`**, attested. §387's narrowing is already in its holds_when. "One integer per level" attests `Q.prime_does_not_divide_the_resonance_integer`.
14. **Objects.** None registered (61/80).
    - `obj-polygon-lattice-L-omega` is B2's `O.prime_ideal_lattice` in the full Z^N embedding (L_ω/B = 𝔭, `M.polygon_lattice_is_the_prime_ideal`).
    - The sheet cube is the fibre of B3's `O.folded_multiset`.
    - Content r is the content of the imbalance (`O.reduced_imbalance`'s analogue).
    - The rigid fold, the core and the count K(W) live in `holds_when`.

### Tensions respected

- **§9 against §44.** §9's table puts the polygon at 2 "in the exp part, ζ = 1 + π, except the pair". §44 says that "2-adically the logarithm kills torsion: log ζ = 0 for every polygon vertex". §44 is right as a statement about the unit group of Q₂(ζ): every vertex is torsion. §9's row is true only as a coordinate statement: the binomial digits of (1+π)^s, where the calculus works. Neither row is banked as a formula. The surviving content is in `M.carries_jump_a_turn` (digits of a vertex are Lucas) and in the new `K.padic.no_digit_step_between_two_and_p`.
- **§64 against §67.** "The fold eats the top bit / the dive cannot come back" is wrong *along* the tower: the unfold is the quadratic formula. It is right *across* places. The tombstone `K.padic.the_fold_eats_the_top_bit` (SUPERSEDED by `M.unfold_is_the_quadratic_formula`, killed by 05e9117d) holds the wrong half; the claim `K.padic.no_digit_step_between_two_and_p` holds the right half.

### Retractions in the chunk, and how each is held

| retracted | killed by | held as |
|---|---|---|
| §0.5/§3.5 per-zero certificate ceiling; §27 "third turn bounded", (K1⁺⁺) | 3e1d22f5 | B4's tombstone `M.per_zero_half_turn_ceiling` (deferred attest); attest on `M.K1pp_ceiling` |
| §7.2 "accident orbits leak nothing" (a chat idea) | 4bab4525 | B4's `M.product_formula_at_the_torsion_point` holds_when (deferred attest of §7.2) |
| §13 "two-charge tie on the sheets" | 2a1f4578 | holds_when of `M.certificate_is_even_on_the_sheet_cube` |
| §14 the order of the second Witt coordinate decides the third turn (STATE do-not-repeat) | e3afd9da | tombstone `M.second_witt_coordinate_order_decides_the_third_turn` |
| §19/§20 "1/ℓ of a turn, the ℓ-gon" | 9cbd0630 | already in B3's `M.carry_polynomial_and_q_adic_turn_laws` holds_when (attested) |
| §25 degree-two certificate; "odd layers drop out" | 665fa788/3e1d22f5 | holds_when of `M.unfold_is_the_quadratic_formula` |
| §30 one-sheet = non-pair-free | 545d5b74 | already in `M.middle_layer_residue_balance` (attested with that anchor) |
| §32 cusps create lists | 5b7dcb7e | log only (B3 carried framework §261's in holds_when) |
| §36/§37 "MCA of a mixed pencil = twice a list count" | a7a3ca7d | tombstone `M.mixed_pencil_mca_is_twice_a_list_count`; standing form = `M.twist_theorem` (attested with §41) |
| §54/§55 rung-complex UCT; §57 the Tor reading of orphans (STATE do-not-repeat) | e521a2cf, 347cdf75 | tombstone `M.rung_complex_uct_and_tor_reading_of_orphans`, SUPERSEDED by `M.relation_complex_three_places` |
| §55 "Goldilocks lattice-generic at every level" | c0dbbc6a (framework §353) | `K.lattice.goldilocks_is_lattice_generic_at_every_two_power_level`, SUPERSEDED |
| §64/§66 "the fold eats the top bit" | 05e9117d | `K.padic.the_fold_eats_the_top_bit`, SUPERSEDED |
| §70–§72 Buium δ₂ / Frobenius lift at 2 | 9dbd4cff | existing tombstone `M.frobenius_lift_on_the_ramified_ring` (attested) |
| §76 (E) as a structure theorem | 74a88522 | existing `K.coding.e_is_a_count_not_a_structure_theorem` (attested) |
| §88's 2^−93 scope | framework §387 | existing holds_when of `M.prime_averaged_accident_budget` |

### The same mechanism under several names

| mechanism | here (places) | other frames already in the corpus |
|---|---|---|
| depth = content + order of t = 1 (no ties) | §3.5 8d + 4 = n·r + J_r; §16 v = h·r + J_r; §51 (μ, λ) | `M.horizon_valuation_reduced`, `M.fold_basis_depth_frame` (refl4); `K.padic.the_valuation_is_tie_free_hence_exact` (NS1003); `M.record_turn_recursion` (new) |
| the fold is the Graeffe / Coleman norm | §3.2 Coleman; §21 Frobenius tower; §25/§67 quadratic formula; §4.1 Landen/AGM; §46 Davenport–Hasse | `M.descent_equations`, `M.graeffe`, `L.coleman_norm_operator`, `M.alternating_energy_is_the_folded_middle_record` |
| the carry across a turn is the square (Kummer's central coefficient) | §3.5, §11.1 alias −2 = C(2^k, 2^{k−1}) mod 8, §20, §21 carry ladder | `M.carry_polynomial_and_q_adic_turn_laws`, `M.squaring_carry_one_turn` (B5), `M.carries_jump_a_turn`, `M.kummer_mask` |
| the product formula as a budget | §0.4, §7.1, §46, §88 | `K.cyclotomic.content_bound_is_core2_not_a_step`, `M.relation_complex_three_places`, `M.prime_averaged_accident_budget` |
| a turn is a Boolean degree | §22, §60, §65 | `M.flip_jet_expansion`, `M.a_turn_is_a_degree`, `M.flip_ladder_degree`, `M.product_form_and_the_witt_ladder` |
| piercing is antipodal balance | §34, §74, §76 | `M.balance_theorem_prime_power_polygon`, `K.combinatorics.safety_is_a_balance_condition`, `K.combinatorics.416A_is_lam_leung` |
| resonance = a short vector of the prime ideal | §15, §55, §74 | `M.radix_levels_are_two_power_torsion_of_two`, `M.polygon_lattice_is_the_prime_ideal`, `M.level128_prime_ideal_lambda1` |
| structure only at 2 | §44, §57, §64, §67, §68, §75 | `K.padic.the_two_adic_calculus_has_no_analogue_at_the_field_prime`, `K.cyclotomic.two_is_the_only_prime_with_structure`, `K.padic.no_digit_step_between_two_and_p` (new) |

### Not banked (log only)

- **§0.5 Dobrowolski route.** v₂ Res(Q, Q∘φ), "Not done". Its target is withdrawn, and it is noted in the tombstone's holds_when.
- **§1.3 "the attack is aliasing".** A reading; `C.aliasing` and `K.coding.the_attack_is_two_monomials` cover it.
- **§2.2 divided difference.** Its use is held by `M.bad_parameter_divided_difference_and_sparse_recovery` (foldclock). Framework §242's form is B4's.
- **§4 theta/Landen.** Folded into the unfold node.
- **§11.1 alias weights.** −2 = C(2^k, 2^{k−1}) mod 8 needs k ≥ 2.
- **§12, §15 solenoid/adeles.** Readings.
- **§17.** Corrected by §27; attested onto the superseded saturation node.
- **§19 master law.** Partly retracted; the surviving parts are in the turn-recursion nodes.
- **§30's field null "1/p ~ 0.3"**, which does not match 1/97 (reader's flag).
- **§§38–40, §44–§45, §48–§50, §52–§54, §56, §59, §61–§62, §66, §69–§73, §83, §85, §87, §89–§90, §92, §95, §97–§100.** Dictionaries, maps and readings with nothing to hold beyond the nodes above.
- **§83 "pairing selects torsion, never adds any".** B3 treated framework §283 as vocabulary, and I kept that decision.
- **§58 check B.** Scratch only; already on `K.lattice.two_kinds_of_resonance_certificate`.

### For the coordinator: reconciliation

**With B4 (framework §§188–249, staged).** B4 mints, from the same commits, five things this batch had also minted:
- the product formula, with the §245 factor structure in its holds_when;
- the per-zero ceiling tombstone (`M.per_zero_half_turn_ceiling`);
- the low-complexity-probes claim (decoder, sheet ties, odd zeros);
- the half-turn naming claim;
- the §226, §229 and §242 formulas.

My copies were dropped. The staging key `_deferred_after_B4` (ignored by the apply script) holds what to apply **after B4 merges**:
- **Attestations:**
  - `M.product_formula_at_the_torsion_point` ← places §0.4, §7.1, §7.2, §13;
  - `M.per_zero_half_turn_ceiling` ← §0.5, §3.5, §27;
  - `K.cyclotomic.low_complexity_probes_cannot_see_the_accident` ← §11.2, §13, §14;
  - `K.method.two_results_are_called_half_turn` ← S150, §102;
  - `M.radix_law_octave_chord_basis` ← §3.2;
  - `M.euler_characteristic_depth_formula` ← §3.3;
  - `M.piercing_determinant_h_transform` ← §2.2.
- **Update:** B4's product-formula node gets the o026sg orbit budget (31.57 = 20 + log₂ 3041), the o026si 16-gon budget and the §0.4 corollary. Its holds_when lacks these.
- **Edges:**
  - `M.level_polynomial_is_the_iterated_fold —generalizes→ M.orbit_formula_depth_is_a_resultant`;
  - `kin` from the Coleman node to the orbit formula, and from `K.padic.no_digit_step_between_two_and_p` to the product formula;
  - `kin` from the sheet-cube and odd-torsion formulas to B4's probes claim;
  - `kin` from `M.record_turn_recursion` to the per-zero ceiling.
- **Step:** orbit formula → product formula.
- **One judgement differs from B4.** B4 attests §249 onto the claim `K.padic.the_valuation_is_tie_free_hence_exact`. I minted the records' formula `M.record_turn_recursion`: v = h·r + J_r, Δ_j, and (K1⁺⁺) ⟺ r ≤ 2, with the o026sk census. The rule is that an equation is a formula. Both can stand.

**With B6 (places §§103–135, merged in batch 106).** Per the coordinator, places §75 (aa95ceb6) is attested onto B6's `M.pascal_matrix_is_the_base_change` (the Pascal change of base) and `M.ruler_of_the_two_power_row` (v₂ C(2^k, j) = k − v₂ j); nothing is minted for §75. The ids minted here, for later links:
- **Formulas:**
  - `M.level_polynomial_is_the_iterated_fold`, `M.certificate_fold_is_colemans_norm_operator`;
  - `M.certificate_is_even_on_the_sheet_cube`, `M.odd_torsion_zeros_are_collisions_mod_4m`;
  - `M.second_witt_coordinate_order_decides_the_third_turn` (REFUTED);
  - `M.record_turn_recursion`, `M.turn_to_turn_formula`, `M.unfold_is_the_quadratic_formula`, `M.macwilliams_agreement_form`;
  - `M.mixed_pencil_mca_is_twice_a_list_count` (REFUTED);
  - `M.davenport_hasse_is_graeffe_for_gauss_sums`, `M.piercing_is_imbalance_vanishing_at_the_base`, `M.three_stabilisers_rooted_at_the_antipode`, `M.fold_pushforward_couplings`;
  - `M.rung_complex_uct_and_tor_reading_of_orphans` (SUPERSEDED).
- **Claims:**
  - `K.padic.no_digit_step_between_two_and_p`;
  - `K.padic.the_fold_eats_the_top_bit` (SUPERSEDED);
  - `K.lattice.goldilocks_is_lattice_generic_at_every_two_power_level` (SUPERSEDED).
- **Question:** `Q.stickelberger_for_boolean_layers`.
- **Literature:** `L.mestre_two_adic_agm`.
- **Where B6's material meets these ids:**
  - §106 "digits to p" and §§107–108 resonant primes meet `M.piercing_is_imbalance_vanishing_at_the_base` and the Goldilocks supersession.
  - §110 "a turn is a degree" is `M.a_turn_is_a_degree` (B3), which this batch attests with §60.

**Decisions.**
- Whether to close `M.exact_growth_law_depth_saturates` (decision 4).
- Whether B3's sentence in `M.carries_jump_a_turn` should be edited rather than corrected by the appended text (decision 6).

### What the chunk says is open

1. **(Twist) = (E) + (F)** at twist > rung. (E) is a count in characteristic 0, (F) is equidistribution at the base ω. Held by `Q.fold_loses_nothing_and_step_B` and `Q.accident_budget_conjecture_IV`.
2. **The count-law tie** (`Q.count_law_tie`).
3. **The Freiman step** (`Q.freiman_step_large_defect_is_periodic`).
4. **The (EQ) citation** for sparse odd polynomials on μ_{2^K} (`Q.eq_sparse_odd_polynomials_equidistribute_on_mu_n`).
5. **The Stickelberger-type formula for Boolean layers ≥ 3** (`Q.stickelberger_for_boolean_layers`, new).
6. **Middle layers of "pair-free has no vanishing record"** (`Q.safety_j`).
7. **The inverse theorem** "many bad γ ⇒ near-symmetric pencil" (`Q.rich_lines_conjecture_III`).
8. **The residue (§94):** the points of a degree-8193 scroll among the squarefree divisors of X^n − 1. No theorem relates a degree to a torus.

**The prize is not proved.**

---

## Batch 109 — 2026-10-20: GAP BACKFILL 6 COMPLETE — the cross-lane synthesis (S1)


Source: the live graph after batch 108 (`2698bcee`), the eleven banker logs `SCRATCH/staging/B1…B11.log.md`, LOG.md batches 97–108,
and the notes at the anchors cited below. Nothing is minted except bridges. The pass adds edges, attestations and two text updates.
Builder: `SCRATCH/s1work/build_s1.py`; query helper `s1work/q.py`; the isolation scan `s1work/iso.py` (it diffs the graph at
`ef36bdc7^` against the live graph). The builder checks every candidate edge against the live graph and skips any pair already linked
in either direction (2 skipped). It re-resolves every new anchor (0 failures). Dry run `apply_staging.py S1.json --anchors`: exit 0,
no REPORT, no LINT.

**Counts.** 62 edges (45 `kin` with fences, 16 `about`, 1 `uses`), 18 provenance tuples attested onto 15 existing nodes, 2 updates,
4 bridges. No node minted, closed or quarantined.

### 1. Deferred wiring

**B1 (fold-clock) → framework sections.** Each section's node was found by its commit in `maps/RADIX2_DFT_FRAMEWORK_20261009.log`.

| request | framework node found | wired |
|---|---|---|
| §344 / §344.4 rigidity "rank-one window ⇒ comb" | **none**: B3 logged §344 as framing and did not bank it | the §344 sentence (`fc533ce7`) attested onto `Q.rigidity_rank_one_window_implies_comb`, the node that states it |
| §345 hole calculus ↔ shift lemma | `M.hole_calculus` (`306c0748`) | `kin` → `M.shift_lemma_with_mixed_conditions`; the fence records the §85.1 correction (mixed conditions not implied, so the identification covers the pure conditions only) |
| §382.3 first-turn unit ↔ subtorus criterion | no §382 node; the unit `C(2ν−1,ν)² ≡ 1` sits in `M.first_turn_unit_law_model_minor` (B2) | `kin` → `M.subtorus_criterion` |
| §374 parity / integral (E) ↔ subtorus criterion | `M.exact_half_histogram_balance` | `kin` → `M.subtorus_criterion` |
| §366.2 second turn ↔ rigidity | `M.second_turn_sheet_formula` | `Q.rigidity_… —about→` it (the sporadic zeros need the second turn) |
| §288(i) coprimality (F) ↔ pair statement | `M.prime_averaged_accident_budget` (`842d3758`) | `Q.pair_statement_above_the_horizon —about→` it, and `kin` → `Q.prime_does_not_divide_the_resonance_integer` |

**B6: FOLD_CALCULUS §§III–XVI onto the RX-B / SD nodes (B10), using the anchors in `work_B6/dig.json`.**

| FOLD_CALCULUS | anchor id | attested onto |
|---|---|---|
| §III relation theorem | f3 | `M.radical_law` |
| §IV helix | f4 | `M.horizon_valuation_reduced` |
| §V energy | f5 | `M.energy_is_the_multiplicity_of_one` |
| §VII infinite level | f7 | `M.iwasawa_weierstrass_depth_law` |
| §VIII parity, §XV floor 64 + 20 | f8, f15 | `M.committee_parity_law` |
| §IX fold-trace | f9 | `M.certificate_norm_times_trace` |
| §X budget | f10 | `M.budget_theorem_depth_plus_vanishing_phases` |
| §XII subtorus theorem (anchor found at `b25c2253`) | — | `M.core2_torsion_coset_form` |
| §XIII [X] absolute c refuted | f13 | tombstone `M.excess_at_most_one_turn_plus_a_constant` (its killing text) |
| §XIII-bis missing theorem and its correction | f14 ×2 | tombstone `M.excess_at_most_one_carry_over_the_floor` |
| §XVI committee theorem | f16 | `M.committee_expansion_with_spectator_weights` |
| §XXIII step 4 | `dd7c8929`, two anchors | `M.quarter_turn_pair_trichotomy` |

The §XXIII mapping was checked. Step 4 cites framework §222 as "the trichotomy" and states it through the fold relation
`Ψ(S²) = Ψ(S)² + δ`. B7's node states the same three regimes through the pair polynomial `P(u₀)`. The attestation holds, though the
parameterisations differ.

Not attested: §VI (duality) and §XI (snapshot). They are classical, with no RX-B node and no anchor in the B6 digest. §XIX (D) is
the even-tier descent, which B10 holds only as a costume in a question STATUS.

### 2. The same mechanism under several names — the links this pass adds

Each cluster was checked as a full pairwise matrix against the live graph. Most links inside one lane already existed; what was
missing were the costumes in different lanes. The table lists only the edges added here.

| mechanism | costumes (lane, date) | added |
|---|---|---|
| the tie-free valuation `min(k + n·v₂c_k)` | NS1003 (Sept); safety lane's escape digit law (Aug/Sept); framework §21 / FOLD_CALCULUS §II fold basis; framework §322 / TRIANGLE / places §16; Theorem C (refl4 L11, framework §2, places §3.5) | `kin` claim ↔ fold basis, claim ↔ Theorem C, escape law ↔ claim; **bridge** `B.padic.cyclotomic.tie_free_valuation_staircase` |
| a fixed integer polynomial does not vanish at a root of unity | CORE2 resultant `(z^{n/2} − i) ∤ g_K` (10-08); Lucas–Lehmer `V_{n/8} ∤ P_k` (10-04); Kummer `s^{n/4}+1 ∤ Φ_a` (10-11); Θ115's three faces | `kin` resultant ↔ Lucas–Lehmer; three-faces claim ↔ Kummer form ("a fourth face") |
| the field half as one equation on a thin set at one prime | (H), (C12) (fold-clock); (SR) (framework §394); Conjecture IV / (L3), (K); §288 resonance integer; §369 accident polynomial; (EQ) (framework/places); genericity of a degree-one prime; odd-run square root and coset deficit (independent session); the strong linear theorem as its linear case | `kin` resonance integer ↔ accident polynomial, resonance integer ↔ (H), (EQ) ↔ genericity, odd-run √ ↔ (SR), strong linear theorem ↔ coset-deficit separation |
| the fold is root squaring / Coleman's norm | Graeffe (Aug); Lucas–Lehmer fold law (10-04); Pell fold; descent equations; Coleman norm operator (places §3.2); Davenport–Hasse (places §46); logistic chord (independent) | `kin` Coleman ↔ Lucas–Lehmer law (+ `uses C.lucas_lehmer_fold`), Davenport–Hasse ↔ Graeffe; **bridge** `B.padic.cyclotomic.fold_is_colemans_norm_operator` |
| piercing = antipodal balance (Lam–Leung) | 416-A (Aug); NS1003 records; framework §374 histogram; places §74 imbalance; fold-clock exact rank-one locus; framework §383 pairing lemma | `kin` §374 ↔ places §74, §374 ↔ 416-A, fold-clock locus ↔ pairing lemma |
| exact zeros as structured subtori | rigidity question (fold-clock); (Z)/(MR) (discussion lane); virtual pairing (framework §391) | `kin` (Z) ↔ rigidity, rigidity `about` virtual pairing |
| two singles factor out a pair sum | framework §340 two-singles law, §378 model minor, §389 true minor; fold-clock core–singles decomposition | `kin` ×3 |
| one moving point gives a quadratic | framework §369 (≤ 2 accidents per one-point family); fold-clock extension quadratic; framework §398 conic peeling | `kin` ×2; **bridge** `B.coding.alggeom.one_moving_point_is_a_conic` |
| Schur functions of the configuration | NS1003 rectangular minors; framework §291 skew Schur, §154 staircase; fold-clock `s_(2,2,1)`; theorems-lane receded face | `kin` ×2; **bridge** `B.combinatorics.cyclotomic.certificates_are_schur_functions` |
| structure only at 2 | reflection lane (10-04); framework/places digit calculus; DFT unipotent at 2 (framework §16) | `kin` ×2 |
| Gauss sums of the pushforward | layer two (framework/places); content-r counts (places §60–65); Davenport–Hasse; Stickelberger question | `kin`, `about` the transplanted-valuation literature record |
| per-prime routes closed, and why | size and conjugates (framework §§371–386); amplitude methods (fold-clock); five mechanisms at r; low-complexity probes (framework §§138–248); soft coset-deficit routes (independent); sign-layer anti-concentration; √|F| barrier | 7 `kin` edges, joining what had been seven separate closed-route nodes |
| (G1): the Gram radii | FOLD_CALCULUS §XXV first Gram radius `t* ≤ n/4`; framework §208 radius sum `a + b` of the Lucas order | `kin` between the two questions and between the two formulas |
| the excess chain | (R) → (R′) → `n + c` → content bound / `2n − 16` → `αn + c` (B10's chain) | `Q.refl_depth_bound` `about` the content-bound tombstone; `Q.seed_excess_bound` `about` `M.W_star_seed_cap` (the rest was already linked) |

**Bridges (4)**, each with provenance reused from its member nodes, `via` concepts, and a fence where the identification is partial:
- **`B.padic.cyclotomic.tie_free_valuation_staircase`** (SHARED-MECHANISM). The fence: the lemma gives the depth once the
  coordinates are known, and says nothing about whether a coordinate is odd.
- **`B.padic.cyclotomic.fold_is_colemans_norm_operator`** (ISOMORPHISM, per places §3.2 and the Coleman record's answered
  STATUS). It also states that units and bounded depth along the tower do not follow.
- **`B.combinatorics.cyclotomic.certificates_are_schur_functions`** (SHARED-MECHANISM). The fence: each identification is proved
  separately.
- **`B.coding.alggeom.one_moving_point_is_a_conic`** (SHARED-MECHANISM). The fence: a constant-factor saving per peeled point, never
  the square-root saving.

### 3. Stale naming claims (updated, nothing minted)

- **`K.method.two_results_are_called_the_window_theorem`**:
  - `statement` is rewritten to name three results; the third is framework §390's shift-window theorem (`7b0dfdd3`, attested).
  - `payoff` gets an UPDATE line.
  - The `about` link to `M.shift_window_certifies_no_coset_union` already existed (B2's `kin`), so none was added.
- **`K.method.two_results_are_called_theorem_A`**:
  - `statement` is rewritten to list O026's Theorem A, the chain's Theorem A, the framework's §273 / §336 Theorems A and §397.4's
    Theorem A′ (`a0595263`, attested).
  - It gains an `about` link to `Q.chord_lemma`. Its `kin` link to `K.method.the_framework_reuses_theorem_letters` already existed.

The ids still say "two". Ids are permanent, and each payoff says so. Both new statements are under 400 characters and two sentences.

### 4. The open challenge to the answer point

`Q.mixed_stratum_reopens_the_answer_point` was already linked `kin` to `K.coding.the_live_risk_is_that_safety_at_8193_may_be_false`.
This pass adds three links:
- `kin` → `Q.rb_non_clique_bad_parameters`. The fence: the stratum's bad γ would be non-clique bad parameters, so the conjecture
  would refute (RB). The draft rests on sampled admissibility and an unproved level transfer, so neither node is evidence against the
  other yet.
- `about` → `K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`.
- `kin` → `Q.bn254_rung_8193_attack_candidate`. These are the two open attack candidates at rung 8193.

### 5. Isolation in batches 98–108

637 nodes were minted in the backfill (472 formulas, 77 claims, 38 questions, 21 objects, 17 literature, 12 concepts). By
`corpuslib.connectivity`, 10 had no edge in or out:
- the claim `K.coding.free_twist_points_add_witnesses_not_ratios`;
- the question `Q.archimedean_replacement_for_descartes`;
- 8 literature records.

All 10 are now wired:
- the claim `kin` → `M.tuned_pencil_ratio_collapse` (the same lesson: count ratios, not witnesses);
- the question `kin` → `Q.archimedean_positivity_route`;
- each literature record gets an `about` edge from the node whose open step it searched.

A stricter scan (no edge at all, field references ignored) also finds two formulas, `M.single_twist_law` and
`M.witnesses_are_divisor_points_on_pencil_quadrics`, now `kin` to the twist theorem and to the matrix-pencil formula. It also finds
17 objects and 4 concepts. Those are referenced by symbol bindings and step `via` fields by design, so they were not given edges.
Graph-wide isolation goes from 80 → 79 claims, 42 formulas (unchanged) and 5 → 4 questions. Every remaining isolated node predates
the gap.

### For the coordinator

1. **(G1) is held by two questions.** `Q.first_gram_radius_bound` (B6, FOLD_CALCULUS) and `Q.lucas_order_radii_bound` (B4,
   framework) are now `kin`. They are one open statement in two costumes: the first radius, and the radius sum. Merging them into
   the second, with the first's text in its settled_by, is defensible; I left both.
2. **Bridges add to the expected-leaf count.** The four new bridges are retrieved by `bridges` / `domain_map`, which is why bridge
   isolation rises from 28 to 32.
3. **Kept out on purpose.** The two quarantine items bearing on the margin are left as they are: the mixed-stratum draft (B8), and
   the π-pencil twisted layer, 1.94 vs 1.8147 C₁ (B2). Nothing in this pass settles them.

---

## THE FRONTIER AFTER GAP BACKFILL 6

Ranked by how much each changes the answer, with ties broken by how cheap the decisive step is. The attack half is closed at
BLS12-381 (`M.star_prime_distinctness_at_bls12_381`). The safety half is (RB). The margin at the answer point is about 1.74 bits;
on the linear-type layer it is 0.18 bit (census ≤ 11.72 C₁), and the peel note's 11.42 C₁ makes it 0.22 bit.

| # | open statement | corpus id | status | cheapest decisive next action (as the notes name it) | what it buys |
|---|---|---|---|---|---|
| 1 | The mixed stratum reopens a* = 8193 | `Q.mixed_stratum_reopens_the_answer_point` | OPEN challenge, [C]; quarantined; sampled LB 2^143.08 against 2^126.857 | The draft's own direct check at n = 256: sample pin-admissible configurations, confirm each is a certificate, count collisions for distinctness. Then decide whether the §392/§394 fold telescope covers the ns1011 T2 line | Either the answer point moves to ≥ 16385 (rate ½), or the only live challenge to 8193 is removed |
| 2 | (RB): ≤ 2^126.62 non-clique bad parameters on every line over F_r at 8193 | `Q.rb_non_clique_bad_parameters` | OPEN [C]; linear-type layer 2 closed (≤ 11.42 C₁) | Finish layer 2 at r: the seven-lines-in-a-plane finite check and the ideal-type quadratic nets (~0.59 C₁, framework §§400, 402). Then layers ≥ 3 | The safety half at BLS12-381, hence the prize there |
| 3 | (SR): one square root per window minor, every level, one-class lines | `Q.sr_square_root_lemma` | OPEN [C]; measured with room in the conductor-32 model (nonzero fibres < 0.06·√\|Z\|) | Level 256: the second minor's accidents on the exact virtual-pairing family (one equation on ~2^243 sets, needs c ≤ 4.4), plus the conductor-64/128 models (not run) | The field half of every one-class line; (L3) for the monomial pencil |
| 4 | (H) at r, via (C12) | `Q.no_resonance_at_the_horizon_H`, `Q.collision_statement_C12` | OPEN [C]; belief: zero accidents at r | (C12): the collision count of D(T) − D(T′) at r within 12× random. This is an additive-energy statement, the sum-product literature's shape, and every known method loses p^γ | The horizon closed with 1.8 bits of room; with its polynomial forms, everything arithmetic in the chain |
| 5 | (L1): many non-clique bad parameters ⇒ carrier line | `Q.rich_lines_conjecture_III` | OPEN [C]; proved from many clique certificates | The same conclusion from many twisted certificates; the fold-clock form (L1)₀ is a characteristic-0 structure theorem plus elimination constants prime to r | Step 6 of the chain: every rich line is covered |
| 6 | (L2) Step B, with the chord lemma on the census layer | `Q.fold_loses_nothing_and_step_B`, `Q.chord_lemma` | OPEN [C]; the unweighted chord bound is field-free (peel §4) | The Newton-polygon count of chords for tangent and degenerate pencils, the case the tangency dichotomy leaves (framework §399, "not yet carried out") | Twisted layer ≤ 7.18 C₁ with its field half included; Step B for general carrier lines |
| 7 | Rigidity: rank-one window ⇒ comb (exact half of the true minor) | `Q.rigidity_rank_one_window_implies_comb` | OPEN; positive-dimensional part sketched (fold-clock §85) | Write the induction on patterns ("mechanical"). Report the prize-size coset table at t = 126, started and never reported. The sporadic zeros need the 2-adic second turn | The exact half for every Hurwitz-type minor, with no census and no prime |
| 8 | BN254: the attack at 8193 and its own (★′) | `Q.bn254_rung_8193_attack_candidate` (and `Q.star_prime_ternary_lattice` for BN254) | OPEN both directions | The BN254 (★′) enumeration (same code, ~4 days at 5 threads), and write down a carrier line that realises the bare-evaluation pencil | The answer point at BN254 (8193 or 8194) |
| 9 | O3 / TIV at BLS12-381 (the linear shadow at r) | `Q.tiv` | OPEN; settled on average (strong linear theorem) | Run the 2^84-node enumeration with the Hölder cut and a BKZ-60 basis, which cut (★′)'s tree by ~2^15 (assembly §5.2). A G6K sieve can exhibit a vector but cannot certify absence | The base term at conductor 256; no ternary half-system vector in 𝔭_r |
| 10 | (Core₂) via the deep face forms | `Q.core2`, `Q.deep_face_forms_nonvanish` | OPEN; closed on five infinite classes (Θ115) | F_∞ at admissible triples, where the leading digit cancels universally (the first case named) | (Core₂) above the Laurent threshold: the reflection-case core (master-plan step 4) |
| 11 | The uniform excess bound, through (G1) and (G2) | `Q.refl_depth_bound`, `Q.lucas_order_radii_bound` / `Q.first_gram_radius_bound`, `Q.seed_excess_bound` | OPEN; four constants refuted (excess linear in n) | (G1): bound the first Gram radius beyond the level-64 census (max 16, so radius ≤ 60). (W\*): its root-approximation base at the seed level | excess ≤ αn + c, hence (Core₂) at every level |
| 12 | A Stickelberger formula for Boolean layers ≥ 3 | `Q.stickelberger_for_boolean_layers` | OPEN; layer 2 is a Gauss sum | "The first new theorem to aim for" (places §46/§51): the valuation of layer sums at p through Jacobi sums of 2-power order | A per-prime handle beyond size and conjugates, the one kind the closed-routes cluster says is missing |

**The prize is not proved.**

**GAP BACKFILL 6 COMPLETE.** 12 batches (98–109) over the 977 commits from `c7b29765` (2026-10-04) to `5df40359` (2026-10-20). Totals moved from `{claims 425, formulas 676, steps 345, questions 38, bridges 42, objects 50, concepts 150, literature 83, closed 76}` to the counts in `STATE.json`. `STATE.json` → mode incremental, watermark `5df40359`; the open contradiction on the answer point is recorded there.

---

## Batch 110 — 2026-10-20: the chain atlas opens — the three newest proof chains ingested as written

**What and why.** The repository holds about forty "proof chains" (root documents such as `THE_PROOF.md`, `THE_BEAUTIFUL_CHAIN.md`,
`THE_GENERAL_CHAIN.md`, `SAFETY_CHAIN.md`, and some twenty-five in `notes/`). Each assembles the prize from steps, in its own
vocabulary, at its own date, often for a target that has since moved. The user asked for a graph that links all of that work so a
route can be chosen later — explicitly **without** a canonical decomposition now ("there is no canonical, we will decide this later").

**Schema (`corpuslib`, linted).** `X.<chain>` records (file, date, target in the chain's words, anchored source); each chain's own
steps `X.<chain>.<step>` (label, statement, kind, the chain's own tag, anchored source) with **routes** (ANY suffices; a route has
children of the same chain — ALL needed — or corpus discharges, partials, an open question, a gap, closed attempts); and **typed links**
between steps of different chains, the only place chains meet: `same_statement`, `same_role`, `same_method`, `stronger_than`,
`weaker_than`, `splits_into`. Status is computed against the corpus now, beside the chain's tag: PROVED, CONDITIONAL, ASSUMED,
**UNBANKED** (the chain proves it, the corpus has no node to check it against), OPEN, **BROKEN** (the chain relied on a node that has
since died). `same_statement` clusters are computed — candidates for a canonical step, not chosen. Topics (`T.*`) are registered as an
empty collection for later.

**Ingested (newest first):** `X.closing` (`CLOSING_PROOF_ASSEMBLY_20261018.md`, 13 steps), `X.master` (`MASTER_PLAN_20260927.md`,
12 steps), `X.general` (`THE_GENERAL_CHAIN.md`, 2026-09-05 with ledgers to 10-16, 9 steps); 9 cross-chain links, two of them sourced
identifications by the assembly itself ((L1) = master step 6; (L3) = master step 7), giving the first two clusters.

**What the compile shows.** The attack half is PROVED in `X.closing`, with two independent routes for (★′). Every chain's safety
half is OPEN. Three steps that the chains call proved are UNBANKED — the general chain's flatness (link 1) and eigen-law (link 2), the
master plan's step 2 — the corpus never banked them as nodes. `X.general`'s Z-safety(3) is PROVED and plays the role of `X.closing`'s
(L2) (`same_role`): the exact half in two eras. No BROKEN step among the three — expected, since these are the newest chains.

**Views and tools.** `views/CHAIN_ATLAS.md` (chains, clusters, cross-chain links, each chain's step tree with routes, a Mermaid
diagram); MCP `chains` (atlas or one chain's tree) and `chain_step` (one step as a card: routes, tried, costumes, links to other chains
with their status, and everything else in the corpus linked to it). Lint 0 problems.

---

## Batch 111 — 2026-10-20: the chain atlas, second sitting — six September chains (09-16 .. 09-20) and THE_REDUCTION

**Ingested, as written:** `X.y0920` (`THE_PROOF_CHAIN_20260920.md`, the "Y": five mechanisms M1–M5, theorems T1/T2/T2b/T3, Theorem A,
the attempted Theorem B, both branches, the staircase junction; 18 steps), `X.statement0918` (`THE_STATEMENT_20260918.md`: (E0) → (S)+(C);
two routes for (S) — the cyclotomic-line route through (K1) and a section-free bound (B); its "what a proof cannot be" table entered as
`tried`), `X.symbolic0917` (the middle record as one real cosine mean, Y1–Y7), `X.exterior0916` (the descent theorem E4, the census
theorem E6, the refuted exhaustiveness of the middle window), `X.ternary0916` (links 1–9 and residues R1, R2, with its same-day [X] on
citations and novelty), `X.reduction0816` (`THE_REDUCTION.md`, 2026-08-16 with a 09-25 reading: the old target, reduced to one theta
inequality, closable by semistability + the external RSD conjecture). 45 steps; 18 new cross-chain links.

**Schema fix found by the data.** A route with children *and* a stated gap is a set of steps toward the goal, not a proof of it; the
compiler now keeps such a route OPEN (it had shown (★)/(F) as UNBANKED).

**What the atlas now shows.** Eight `same_statement` clusters, the largest two being the field half ((L3) = master step 7 = the Y's
(K)) and the characteristic-zero census ((L2) = the Y's (★)/(F) and Step B). The Y's (★′) — "not run" on 2026-09-20 — compiles PROVED
today through the enumeration that finished four days later. Many proved mechanisms of the September chains are UNBANKED: M2 the comb,
M3 the twist, M5 rung one, T2 transport, T3's bridge lemma / kernel scroll / rank-one lemma, the exterior chain's E4 and E6, the
ternary chain's link 4 and link 6, THE_REDUCTION's Theorems A and B. The cosine-mean step carries a note tying it to
`M.interference_rule` (the same two-beam factor, read at the archimedean and the 2-adic place).

---

## Batch 112 — 2026-10-20: the chain atlas, third sitting — six early-September chains (09-01 .. 09-11)

**Ingested, as written:** `X.complete0907` (`THE_COMPLETE_CHAIN.md` read with its audit `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md`:
(E0), the gap, (C), (K1), (K2), the bridge), `X.proposal0908` (`notes/PROOF_CHAIN_PROPOSAL_20260908.md`: L1–L6 and (Θ1)),
`X.safetychain0901` (`SAFETY_CHAIN.md`: Safety(3) mod 4, the safety criterion, (MK)), `X.geometric0905` (`THE_GEOMETRIC_PROOF.md`:
Z-safety(3) in six steps and the five-step simplification), `X.crystalline0911` (`notes/CRYSTALLINE_SAFETY_PLAN_20260911.md`: binding,
two-digit binding, the Newton-polygon route), `X.octave0911` (`THE_OCTAVE_CHAIN.md`: the (K1) wall, T1, T2, the residual corner, the
ceiling route, the descent inequality (D)). 31 steps; 19 new cross-chain links. Totals: 15 chains, 110 steps.

**What compiles.** The octave chain's ceiling route and (D) compile **BROKEN**: each rests on a node the corpus has since refuted
(`M.K1pp_ceiling`, `M.descent_inequality_D`). The proposal's (Θ1) is `same_statement` with the ceiling, so the atlas shows that
statement has one open route and one broken route. Safety(3) **mod 4** stays OPEN: its only proved route (the mass bound, O026 77–79)
proves the strictly weaker Z-form. It is entered as `partial` with a `stronger_than` link to Z-safety(3), and it clusters with the
general chain's mod-4 step and crystalline two-digit binding. Z-safety(3) now has two parallel proved routes: the general chain's links
0–4 and the geometric proof.

**New clusters.** Fifteen `same_statement` clusters (from eight). The newly visible ones: (C) across three eras (09-07, 09-16, 09-18);
(K1) across three; the bridge = proposal L4 = the 09-18 remainder (open and unowned in all three); (★′) = proposal L5; (E0) = the
closing assembly's exact identity; the general chain's link 3 = geometric step 1; Newton polygon = (TIV).

**Unbanked, newly seen:** the complete chain's gap lemma (proved for cyclotomic lines per the audit), proposal L1, the safety criterion,
geometric step 5. Nothing banked; lint 0 problems.

---

## Batch 113 — 2026-10-20: the chain atlas, fourth sitting — the four August chains (08-23 .. 08-30)

**Ingested, as written:** `X.paper0823` (`CHAIN_PAPER.md`, the 69-item forward-only spine: Theorem A, Theorem B modulo the census
law 68 and cleanness 62, the exact safety identity, the vacuity theorems, the digital theorem, the menu, the list side),
`X.beautiful0824` (`THE_BEAUTIFUL_CHAIN.md` rev 3: the ten lines), `X.digital0825` (`THE_DIGITAL_PROOF.md` v2: items 1–10 and
hypothesis (★)), `X.proof0825` (`THE_PROOF.md` through R538: the bridge, the chart, the six steps, the explicit attack, the list half
and open items 1–4). 48 steps; 27 cross-chain links. Totals: 19 chains, 158 steps; twenty `same_statement` clusters.

**Schema: `refuted_by`.** A step may now name LIVE corpus nodes that show its statement, as written, is false; it then compiles
BROKEN whatever its routes say. Used once: THE_PROOF's theorem and its safety half at a* = 2^{s*−1}+1 = 4097 are refuted by
`K.coding.the_safety_half_was_a_bracket_too_optimistic` (the safety half moved one bracket, to 8193). Their mechanisms stay PROVED:
the bridge, pin-or-pay, the slack law, the staircase's census, the attack, the list half. Shown in the atlas ("refuted ✗ by") and on
the MCP `chain_step` card.

**What the atlas now shows.** The August-to-October lineage of four statements is visible as clusters. The census-is-the-error bridge
= (E0) = the closing assembly's exact identity. THE_PROOF's open item 3 (the uniform bound: extremality or a section-free bound) = the
09-07 general-line bridge = proposal L4 = the 09-18 remainder: one open statement carried unchanged through four chains. THE_PROOF's
safety residue = CHAIN_PAPER's cleanness = the beautiful chain's line 10, `same_role` with the closing assembly's (L3) and with (TIV).
The menu (THE_PROOF 4 = CHAIN_PAPER 69) is open in both.

**For adjudication, not changed:** `M.staircase` is LIVE/PROVED and still states "hence a* = 2^{s*−1}+1", the clause that
`M.answer_point_corrected` supersedes. **Unbanked, newly seen:** THE_PROOF's chart (the factored resultant ±∏(u_i+u_j)), the gapped
locator, the fold's full-rank transfer, the gate; the digital proof's carry tree, window, pinning, receipt calculus; the beautiful
chain's lines 1–4, 7, 8; CHAIN_PAPER's Theorem A. Nothing banked; lint 0 problems.

---

## Batch 114 — 2026-10-20: the chain atlas, fifth sitting — six mid-August chains (08-13 .. 08-20)

**Ingested, as written:**
- `X.answers0816` (`THE_ANSWERS.md` with its R331–R333 audit and R217 two-gate form: δ*_mca = 125/256, δ*_list = 126/256, RSD as an
  assumption, gates (G1), (G2));
- `X.landing0820` (`LANDING_DIGITAL.md`: the answer at rung 2, the digital theorem, the crystal census, rigidity, the Keystone (K1)/(K2),
  TIV(n, 𝔭));
- `X.parametric0820` (`notes/CHAIN_PARAMETRIC.md`, superseded by CHAIN.md the same day: the budget as a ratio, open K1–K3);
- `X.links0814` (`notes/PROOF_CHAIN_20260814.md`: links 0–9, Lemmas A, B, C, routes (a) and (b));
- `X.ag0813` (`notes/PROOFCHAIN_ag_20260813.md`, with its same-day review withdrawing Lemma K);
- `X.elementary0813` (`notes/PROOFCHAIN_elementary_20260813.md`: lacunary cyclotomic divisors, the mixed last line).

49 steps; 28 cross-chain links. Totals: 25 chains, 207 steps; 23 `same_statement` clusters.

**What the atlas now shows.**
- **The answer at n = 256 moves four times in a week.** 125/256 (rung 3, 08-16) → the R331 candidate 126/256 (08-19) → LANDING's
  rung 2 = 126/256 (08-20) → CHAIN_PAPER puts rung 2 over the allowance, a* ≥ 3 (08-23). This is visible as a chain of `same_role`
  links between the four theorem steps.
- **The field half is one cluster across four documents:** THE_PROOF's residue = CHAIN_PAPER's cleanness = the beautiful chain's
  line 10 = LANDING's TIV(n, 𝔭).
- **The lattice input** (CHAIN_PARAMETRIC K3) is the same statement as THE_REDUCTION's residual ρ_σ(𝔭∖0) ≤ 6.2147. The RSD assumption
  is linked to both only by role, because K3 is a disjunction.
- **Proposition U** (unpaired size 0 or ≥ 3) appears in both 08-13 chains. It is linked by role to THE_PROOF's carry dichotomy
  (u = 0 or u ≥ a).

**Name clash recorded.** LANDING's (K1)/(K2) and THE_COMPLETE_CHAIN's (K1)/(K2) are different statements under one name. They are
linked `same_role` with a note, never `same_statement`.

**Unbanked, newly seen:**
- THE_ANSWERS: the list attack (2^{243.66}) and the N₁₆ ≤ 2^{105.2} packing bound;
- LANDING: rigidity;
- the 08-14 links 0, 3, 5, 9;
- most of the two 08-13 chains.

The 08-14 chain's "poly(n)/q, 83 bits to spare" carries a note: the later census is exponential at the answer point
(`K.coding.the_census_is_tight_not_a_bound`). Nothing banked; lint 0 problems.

---

## Batch 115 — 2026-10-20: the chain atlas, sixth sitting — the 09-20 handoff, the Lean side of THE_PROOF, the fold-clock conditional chain, CHAIN.md

**Ingested, as written:**
- `X.handoff0920` (`notes/HANDOFF_20260920_CHAIN.md`: the four open items, Theorems R, C, D, the window theorem; its "tried and
  failing" list as gap routes);
- `X.lean0825` (`notes/LEAN_THE_PROOF_20260825.md`: eight THE_PROOF sections mapped to `terminal-lean/TerminalLean/Chain/*`);
- `X.foldclock1019` (`notes/FOLD_CLOCK_FRAMING_20261018.md` §64, with §65's (H), §68's final conjecture and §70's
  what-is-proved-without-it table);
- `X.ledger0820` (`CHAIN.md` at its top level: C6, C16, C15, Part D's K1, K3–K6).

38 steps; totals 29 chains, 245 steps; 28 `same_statement` clusters.

**Schema: the LEAN status.** A route may name Lean declarations (`lean: ["path::name"]`). The lint checks that each file exists,
declares the name, and has no `sorry`. A route with Lean declarations and no corpus discharge compiles **LEAN** 🔷: machine-checked,
not banked. It ranks just below PROVED. A Lean route that states a scope gap does not count. The atlas view and the MCP card show
the declarations.

**The build was run, not trusted.** `terminal-lean` was rebuilt from scratch in this container (elan installed, `lake exe cache get`,
`lake build`): **3037 jobs, success, no `sorry`**. Its declarations:
- THE_PROOF's fold (full-rank transfer), pin-or-pay, slack law + corner + overshoot, and the bridge → `same_statement`, so those
  clusters carry a LEAN member;
- the chart (Pascal/Lucas clause), the antichain (root by root), the gapped locator (monomial pair, one level) and the gate (row,
  window, sign and corner-carry laws) → `weaker_than` the THE_PROOF step, because each covers only part of it.

THE_PROOF's fold step was UNBANKED with no corpus node; its statement is now machine-checked.

**What the atlas now shows.**
- **The fold-clock conditional chain:** under (A_r), the horizon, the levels above it, the quadratic types and the one-class levels
  compile CONDITIONAL. The census-bearing layer is PROVED unconditionally (`M.census_linear_type_layer_bound`). (L1) and the pair-poor
  strata stay OPEN, because their reduction to transversality "is a reading". The characteristic-zero remainder stays OPEN, with
  `K.cyclotomic.the_pairing_lemma_closes_only_the_model_minor` recorded as a tried route: the pairing lemma covers the model minor,
  not the prize's true minor.
- (H) is linked by role to the closing assembly's (L3) and to THE_PROOF's August residue.
- (L1) is one statement in three chains: closing L1 = master step 6 = fold-clock 64.2.6.
- CHAIN.md's K3 joins the five-member field-half cluster.

**Name clash recorded.** The handoff's mirror law (self-inversive locators, e_{t−j} = e_t·ē_j) is not the refuted `M.mirror_law` of
SAFETY.md (09-05). The two are not linked.

**Not ingested, by decision:** `LANDING.md` (a survey of the field, not a proof chain). Nothing banked; lint 0 problems.

---

## Batch 116 — 2026-10-20: the chain atlas, seventh sitting — the earliest chains (07-21 .. 08-13); the mapping is complete

**Ingested, as written:**
- `X.summary0813`: the 08-13 index. The elementary chain's last line `splits_into` its three chord cases, and the day's killed
  claims are recorded as gap routes.
- `X.assembly0813`: the unconditional pin δ* ∈ [0.40625, 0.496078] (P1, P3, P4), with its audit flag.
- `X.entropy0813`: zero / low / high occupancy entropy, Lemma FB*.
- `X.book0811`: the one-extra-point architecture, Lemmas I and II, five killed routes.
- `X.tree0811`: Theorem 146. The ledger, Theorem 145, (BOT) = (W) + (RIG), (BULK).
- `X.architecture0810`: six lemmas L1–L6.
- `X.compression0810`: squarefree divisors of z^u − 1 on a hyperplane, falsified and repaired the same day.
- `X.fifth0809`: Hölder, the pair term, GCD repulsion.
- `X.conditional0721`: the July conditional chain, N1–N6.
- `X.c1plan0724`: C1, Targets A–E, Missing Lemma X.

47 steps. **Totals: 39 chains, 292 steps, 153 cross-chain links, 29 `same_statement` clusters.** Statuses:

| status | steps |
|---|---|
| OPEN | 144 |
| UNBANKED | 71 |
| PROVED | 54 |
| LEAN | 9 |
| ASSUMED | 5 |
| CONDITIONAL | 5 |
| BROKEN | 4 |

**Lean, built.** The main `Proxigap/` project was rebuilt from scratch in this container: **3939 jobs, success, no `sorry`**.
Three steps now carry Lean routes into it:
- the July locator correspondence (`Proxigap/Locator.lean`);
- the 08-13 energy identity (`Proxigap/EnergyIdentity.lean`);
- the uncertainty equality case on architecture L3 (`Proxigap/Domain/Uncertainty.lean`). This route states a gap: only the
  equality case is formal, not its stability form.

Together with batch 115's `terminal-lean` build, every LEAN status in the atlas rests on a build run on 2026-10-20.

**Lineages the links now show:**
- July's C1 (quenched = annealed at one prime) → 08-11's exceptional-set theorem (2^−39.6) → 10-19's mass theorem (2^−103.8) and (H).
  The averaging road is visible end to end, and so is its end (P2).
- The averaged-count residue of 08-13 → route (b) of 08-14.
- The 08-10 architecture's L3 ("large lists are crystals") → 08-11's inverse theorem.

**Recorded, not changed:** the 08-11 tree assumes Weber (h⁺(256) = 1). THE_PROOF later calls it a theorem (Miller). The corpus holds
it only as bibliography (`L.spine_b_arithmetic`), so it stays ASSUMED with a note.

**The mapping is complete.** Every chain-shaped document named in the plan is ingested. `LANDING.md` (a survey) and the ~200 other
ORCH notes (rounds, not chains) are not. Nothing banked; lint 0 problems.

---

## Batch 117 — 2026-10-20: banking the chain atlas's missing steps

**What.** Every step the chain atlas showed as UNBANKED (71) or LEAN (9), plus 2 open steps with a missing node. Each was read in its
note before anything was minted. Totals:

| action | count |
|---|---|
| formulas minted | 59 (one refuted on arrival) |
| claims minted | 3 |
| attestations onto existing nodes | 10 |
| chain steps pointed at their nodes | 81 |

The atlas now has **no UNBANKED step and no LEAN-only step**. Step statuses moved as follows:

| move | steps |
|---|---|
| UNBANKED → PROVED | 60 |
| LEAN → PROVED | 9 |
| UNBANKED → OPEN | 9 |
| UNBANKED → BROKEN | 1 |

Corpus: 505 claims, 1207 formulas, 115 closed. Lint 0 problems.

**Attest before mint.** Ten steps restated nodes the corpus already held under other names:
- THE_PROOF's antichain resultant = `M.two_determinants`;
- the chart's Pascal clause = `M.digital_theorem`;
- the 08-13 pair factorization = `M.folded_times_squarefree`;
- Theorem B′ (PFREE, 08-13) = `M.accident_is_divisibility`;
- the general chain's eigen-law = `M.newton_e3_criterion`;
- the safety criterion = `M.safety_criterion`;
- Lean pin-or-pay and slack = `M.step_theorem`, `M.slack_law`;
- the Lean bridge = `M.bridge_census_is_error`.

The Lean declarations were attached as provenance. Their anchors are the `theorem` lines, at the commits that introduced them. Both
Lean projects were rebuilt on 2026-10-20 with no `sorry`.

**One statement, several chains: one node.**

| node | chains that state it |
|---|---|
| `M.top_gap_forces_coset_union` | the 08-13 AG chain ("Theorem A"); the entropy chain; THE_EXTERIOR_CHAIN's E4 (09-16) |
| `M.product_word_attack` | CHAIN C6 ("Theorem A"); CHAIN_PAPER 66; THE_ANSWERS' list attack 2^{243.66}; the beautiful chain's line 3 |
| `M.unpaired_part_is_empty_or_at_least_three` | Proposition U (08-13 AG chain); Proposition U′ (08-13 elementary chain) |
| `M.clique_agreement_is_row_agreement` | the Y's T3(a) (09-20); the 08-10 architecture's L1, there only sketched |
| `M.spectral_gap_theorem_on_a_cyclic_two_group` | NS1003 §65; the ternary chain's link 6 |
| `M.coordinate_line_census_at_rate_half` | E6; the coordinate-line corollary census(2^20, 8193) = 0 (characteristic zero) |

**Status as the corpus can support it, not as tagged.**
- **The free-image law** J(M) ≈ 2^M/(2M): MEASURED. The beautiful chain's line 8 tags it [P]; its source R464, R472 and
  PRIZE_STATUS keep it [M] (a fit to four points).
- **DERIV:** the digital proof's certificate pinning (computed at two strata only) and its receipt calculus (completeness by the
  Bass/Ennola citation); the DG25 MCA lower half (one constant flagged [verify]); the 08-11 ledger wall N(p) ≤ 1023 (COMMIT depth;
  the ledger not re-read).
- **The safety criterion:** the corpus holds it DERIV, while SAFETY_CHAIN tags it [P, S144]. Left as DERIV; listed for adjudication.
- **THM (external):** [Jo26] Thm 4.7, Cho26's tangent layer and cap, Garcia–Voloch/HBK, Kronecker.

**A refutation found while banking.** The 09-08 proposal's L1 reads: "coset lines: pierced at rung a ⟺ union of
μ_{2^{⌊log₂a⌋+1}}-cosets, all rungs".
- It is **one octave too strong at a = 2^k**, in the note's own rung convention (rung = gap + 1, its line 187).
- E4 gives μ_{2^k}-cosets, and E6 exhibits pierced sets with pair-free image.
- Exhaustive check: at n = 16, a = 4, the four pierced sets of the coordinate line are single μ₄-cosets, none a union of μ₈-cosets.
- It is correct for every a that is not a power of two.

Banked as a tombstone (`M.coset_lines_pierced_iff_union_of_mu_2_floor_log_cosets`, REFUTED, killed_by c5fe874a, superseded by E4). The
step carries `refuted_by`, so the proposal's chain root compiles BROKEN. The break is that one octave, not its other links.

**Names (the user's warning).**
- Every new node states its source label in `holds_when`, and ids are by content.
- Three disambiguation claims:
  - `K.method.the_early_chains_reuse_theorem_and_link_labels`: "Theorem A" names five results, "Theorem B" two, "L1" four, and
    Theorems C/D two each.
  - `K.method.the_rung_is_counted_two_ways`: rung = gap + 1 versus window length, which moves periodicity statements by one octave at
    powers of two.
  - `K.method.two_laws_are_called_mirror_and_two_are_called_corner`: the proved self-inversive mirror law versus the refuted
    `M.mirror_law`; THE_PROOF's corner theorem versus the 3-adic `M.corner_law`.
- Also recorded: the 09-17 symbolic chain cites `M.frobenius_identity`, which does not exist. Its identity is banked as
  `M.frobenius_identity_as_alternating_norms`.

**Left open on purpose (9).**
- THE_PROOF's gate: union-domination rides measured entry factors.
- Digital proof items 4 and 5 (DERIV).
- Beautiful line 8 (MEASURED).
- The 08-11 ledger (DERIV).
- The DG25 lower half (DERIV).
- The 08-14 season identity (COMMIT depth).
- The safety criterion (DERIV).
- CHAIN_PARAMETRIC Parts I–V (a superseded whole with two known errors).

## Batch 118 — the list challenge at 8193 (round note §174, a4fca430), 2026-10-20

Incremental, one commit. Banked:
- `K.coding.interleaving_is_free_for_the_list_in_the_prize_range` (PROVED, ⟨any⟩): a random projection reduces every interleaving degree to
  m = 1 whenever ε*²|𝔽| < 1, which is exactly |𝔽| < 2^256 at ε* = 2^−128. The chain step `X.answers0816.list_m` gains a route discharged by it.
- `K.coding.the_list_does_not_follow_mca_one_rung_later_at_8193` (PROVED, G.prize_deployed). It **supersedes**
  `K.coding.the_list_is_not_a_second_open_problem` (R536), killed_by a4fca430:
  - at 8193 counting attacks the list at rungs ≤ 4113;
  - the two-term bracket does not transfer, because a list pays the free certificate;
  - the safety direction stands with partner RS[n/2−1].
  The conjecture that the list answer is the counting threshold 4114 is [C] and kept out of the claim.
- `M.list_pays_one_more_condition` is fenced in `holds_when`, not superseded: the condition count is still true (the monomial identity);
  only "the list follows" and "not a second open problem" were tied to 4097.

Effect on the atlas: `X.proof0825.list` compiles BROKEN, because its only route rested on the superseded claim. That is the intended
reading: at 8193 it no longer holds. `X.answers0816.list_m` compiles PROVED.

## Batch 119 — the list follows MCA after all (round note §175, 1de01998), 2026-10-20

This corrects batch 118, same day.
- New: `K.coding.product_words_attack_the_list_through_a_star_minus_two` (PROVED). It **supersedes** batch 118's
  `K.coding.the_list_does_not_follow_mca_one_rung_later_at_8193` (killed_by 1de01998).
  - The in-between periodic check found the product word: one residue class mod B, one window row made a product condition.
  - It attacks the list through rung a*_MCA − 2 at every rate.
- `M.list_pays_one_more_condition`: batch 118's fence is withdrawn in `holds_when` (RESTORED note); R536 stands.
- `K.coding.interleaving_is_free_for_the_list_in_the_prize_range` is unaffected.
- `X.proof0825.list` gains a route. The attack direction is the new claim; the safety direction leaves a gap: CA safety of RS[n/2−1]
  at a*_MCA, the neighbouring-dimension (RB). The step now compiles OPEN, not BROKEN, which is the honest status: the attack is proved
  and the safety is (RB)-shaped.

## Batches 120–121 — the round note's §§103–124, never banked (synthesis scan, 2026-10-20)

**Why.** A coverage audit mapped each section of `notes/PRIZE_PROOF_O026_20260902.md` to the commit that added it. 104 of its 176
sections came from commits the corpus never cites, and the pencil arc (§§103–171, 2026-09-05/06) was almost entirely absent. Those
sections hold the tools that L1–L3 need. These batches bank §§103–124 from the note itself (read in full, anchors = section headings).

**Batch 120 (§§103–114), 13 formulas, 4 claims, new shards `tiv_arena`, `o2_closed_form`:**
- The TIV count as the rung-1 class product, and the dense-regime count (BGK).
- Fourier cannot certify TIV-freeness in the sparse regime (kin to the horizon's amplitude no-go).
- Minkowski against Gaussian at the arena: certified ranks per field; the small fields are TIV-free by enumeration.
- Cleanness ⟸ λ₁² > 64 at a cost of 2^84 nodes.
- The syndromes are windows of the high part.
- **The fold sends a line to a conic** (why the descent proves only coordinate lines), and the conditional Bézout bound.
- The integral/modular split.
- **TIV-freeness is the trace of one unit of the Gauss-period field**.
- The sporadic flat sets are Barker words.
- A tombstone for the census-5 "non-extremality" (a modular accident of F_97).

**Batch 121 (§§116–124), 17 formulas, 2 claims, 2 questions, 2 attestations:**
- Lines pierced by every periodic set; the augmentation principle; ground truth (the periodic family is extremal over all lines at conductor 16).
- Reciprocal duality collapse; the gap theorem for augmented multisets (CONJ).
- The coordinate descent ends at one silent record; **the terminal family is binomial, 2^{0.52N}** (refuting (L2)'s 3^{N/4}).
- The mirror theorem (a THIRD "mirror", linked to the naming claim).
- Cleanness search is cheap but certification is not.
- **The decimation lemma** (descent on the line, not the set).
- **Piercing is a linear recurrence, and the annihilators form a two-generated module** (Massey: the window is too short for an ideal).
- Agreement sets of a rational function; cyclotomic Waring decompositions (apolarity).
- **Distinct certificates force |T ∩ T'| ≤ t − a** (the bracket is the minimum distance).
- **The energy-defect theorem** (silent low records force antipodal symmetry up to O(√t)).
- Census-bearing mechanisms are unit relations.
- A pencil is its Bézoutian; the rank-one lemma; **the pencils-on-a-class theorem** (with ND₂ by pair variation).
- Questions: (SPLIT) and the 14-classes form of (S1), each pointed at what superseded it.
- Attested: `M.top_gap_forces_coset_union` (the Galois-shell proof) and `M.free_row_pencil_closed_form` (its §123 origin).

## Batches 122–125 — the round note's §§125–171, the rest of the pencil arc (synthesis scan, 2026-10-20)

All read in the note and anchored to section headings. 39 formulas, 6 claims, 2 questions, 2 attestations.
- **122 (§§125–133):**
  - the even/odd descent of the coordinate line (the shell theorem without Galois);
  - **the TIV level conjunction** (every level has density 0.79 and floor 16; only the base is computable; TIV^(k) is a BCH code with no ternary codeword);
  - the pencil descent onto the pair-base;
  - the Kummer law of a line;
  - the records as Fourier coefficients of the chord product (the circle decides three records per end, and additive energy governs the middle);
  - the augmentation principle for every line;
  - the transfer determinant is a 2-unit;
  - the odd shell has no archimedean shadow;
  - **the twist condition as a Wronskian degree** (kin to the October "four forms of a gap");
  - **the fibre theorem** (swap classes), the distance dichotomy and cores;
  - pierced sets as torsion points (the first appearance, 09-06, of the October subtorus framing);
  - **free points** (kin to the framework's spectral-window match).
- **123 (§§134–148):**
  - Galois-equivariant free points (PTE for general r);
  - Galois–norm compatibility;
  - **the block theorem**, with the self-piercing criterion (and the tombstone of Claim A inside it);
  - the finer layer closes over the ring;
  - the Plücker incidence of half-coset twists;
  - the one-free-point augmentation lemma;
  - **every designable twist family is a quadratic pencil**;
  - unaligned sets add no certificate;
  - level-k twists and the polyphase form;
  - **the locator-spanning theorem**;
  - the link dichotomy (Segre quadric).
  - Questions: (A1′) (flagged as NOT the fold clock's (A1)) and (IB)/(IB′) at conductor 256.
- **124 (§§149–160):**
  - the valuation method;
  - the block theorem for every rank-one word;
  - the pair split of a silent record (the ring side is a count; twisted certificates exist, ≥ 2^35.2 for (e_0, e_3));
  - the ten-step chain;
  - the attack's fibre constants. **Link:** `M.hard_cap`'s v₀ = π²/9 is the variance of log|1 + 2cos 2πx|;
  - the 82-pair gadget behind (★′) (and an attestation on the (★′) node);
  - the |c| = 4 point–line incidence (its twist point contains the horizon minor D);
  - the coset-invariance and upward-tower lemmas;
  - smoothness kills Frobenius, and the attacker lifts with covering radius about 11;
  - the finite place gives only size against r.
- **125 (§§161–171):**
  - the layer theorem and allowance equation (with the ineffective-transfer theorem);
  - the twist invariants at conductor 256 (I = (e₂e₃ − e₁e₄)/e₁ has all fibres of size 4);
  - the layer-2 geometric form;
  - μ-curves and hubs;
  - the induced small pencil;
  - **the shift recursion** (unconditional 1/(N+1−n) anti-concentration);
  - **Möbius rigidity of the record ratio**;
  - signed relation counts with the Halász moment inequality.

With batches 120–121, the pencil arc (§§103–171) is now in the corpus. What remains unbanked in the round note is the 2-adic arc §§0–45 (O1, closed in Z-form).

## Batches 126–127 — the image note's structured line, §§48–70 (synthesis scan, 2026-10-20)

Before these batches, only 19 corpus nodes cited `notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md`, and none cited §§48–70. The new formulas live in a new shard, `formulas/structured_line.json`.

- **126 (§§48–57):**
  - the row-parity trichotomy and the horizon pin;
  - **the polyphase criterion** (a certificate is a condition on the clique base alone; the defect is census-free);
  - the structured line's census is the characteristic-zero census;
  - the non-periodic certificates are one mirror identity (odd number of pairs about the antipode of the folded point);
  - the folded-Hankel degree rule (the staircase 613, 38, 1, 0);
  - the twist-phase selection rule (j ≡ e′ mod M), with (Dark) marked [X].
- **127 (§§58–70):**
  - γ as a chord-product wave (the pin is an angular centroid; dihedral γ = ∏sin/Σsin);
  - progression vs gap vs palindrome (gaps do not descend under the fold; the gap→progression conversion needs 281-A);
  - the dihedral stratum outgrows C₁ in certificates (exact to n = 512);
  - the fold of the two polygons (D_n → D_{n/2}; the RS code splits into quadratures; a line folds to two lines with the same γ);
  - the paired-phase identity, and the result that pure reflection closes a certificate only at M = 2 (§60.3 [X]);
  - the singularity end (one coset plus free points; γ_ω = −(x−ω)/(ζ^j−ω));
  - the rectangle table and the horizon split;
  - the ternary as the sheet channel, and the wrap;
  - **the remainder form**: the locator at the deep holes is proportional to its ends;
  - the weighted-wave form for any line;
  - the superposition pin;
  - **the emergent-symmetry theorem** ((i) and (iii) proved, (ii) a conjecture);
  - at M = 2, the extra row is 281-A and the rank condition is tanh-additivity.
  - Questions: `Q.emergent_symmetry_necessity` ((O2Z) on the line) and `Q.tanh_additivity_has_no_off_pole_solution` (image note 70.6).
  - Claims: the twist stratum is an M = 2 mechanism; strata, not lines, are related across octaves; the remainder-form chain has two open steps.
- **Links found:**
  - §59.5's six options per Klein orbit is `M.mixed_stratum_skeleton_generating_function`'s count;
  - §70's ratio ∏(α − w_i u)/(α + w_i u) is `M.four_hole_law`'s Cayley ratio ρ(h);
  - the tanh-additivity is the addition law of `M.record_tangent_is_an_einstein_sum`;
  - the FRI fold is a line through the two quadratures (`M.fri_fold_zero_survives_one_challenge`).
- **Update:** `M.gap_theorem_for_augmented_multisets` ((O2Z)) now records that its set-level reading fails on the level-2 structured line (image note 59.4); the census-in-γ reading is untouched.
- **Payoffs:** the six batch-126 formulas now have them.

## Batches 128–129 — the image note's §§71–91, from the superposition test to the error side (synthesis scan, 2026-10-20)

Already in the corpus before these batches: the fold on the error side, the orbit principle, the singularity tower, the twist defect, the answer-point horizon, Lemma U, the barrier, and the rung induction (`M.rung_is_one_phase`, now attested with §72).

- **128 (§§71–78):**
  - reflection needs one inversion orbit (the evaluation divisor must be two points; one reason for §63 and §68);
  - symmetry kills rows and the field fills the rest (claim);
  - the inductive invariant is the phase, not the atom (claim);
  - the rung-M census closed form and the transfer to rung M+1;
  - the four γ-collision laws on free bases, with the unexplained residue as a question;
  - the level-M/2 reading is two antipodal atoms;
  - the reflection lift in matrix form (symmetry iff ζ^{2j} = x^{2m′}; zero further agreements iff M = 2);
  - the twist sweep and the minus-twist negation;
  - the pool formula behind every rotation census;
  - the residual rule ω(A)X(R) = ζ^j Y(R) and the dense criterion arg X ∈ (2π/64)ℤ, with the dense-core law as a question;
  - the ends points and the Cayley ratio.
- **129 (§§79–91, with §88's erratum applied wherever it bears):**
  - the Cayley chart (free and dihedral are the two ends poles);
  - the moment form (z^M − x) | P_S + γL_S, which in characteristic zero *is* the certificate;
  - the code and syndrome bands and the total wave;
  - Cotes, with γ^M in closed form on every stratum and the Thales/Apollonius equivalence;
  - rung-2 accidents are prime-specific (seven primes, disjoint accident sets; "accidents stop" kept as [D]);
  - the locator mirror and the phase law;
  - a complete periodic family forces a carrier line (marked [X] on novelty: it is O026 §147(a) + §124(a));
  - the octave Galois group is the deck group (Kummer grading, 1/γ integral away from 2), with (H) as a question;
  - γ in half-angles and the sign law;
  - the twist test passes only sub-period extras (claim);
  - pulled-back words, lists and stars;
  - close codewords over the horizon field are even when M ≥ 2m′ (conditional on (H));
  - small-field extras by stabiliser type (claim).
- **Links found:**
  - the γ-map's Möbius merges ↔ `M.moebius_rigidity_of_the_record_ratio`;
  - the level-M/2 reading ↔ `M.horizon_lemma_subperiod_shape`;
  - the Cayley chart ↔ `K.cyclotomic.the_atom_generates_every_ground` and `M.four_hole_law`;
  - the octave Galois group ↔ `C.deck_descent`;
  - Cotes ↔ `M.coset_cosine_product_collapses`;
  - accidents ↔ `C.aliasing`.

## Batches 130–131 — the image note's octave arc, §§1–25 (synthesis scan, 2026-10-20)

None of §§1–25 had a corpus node. The new formulas live in a new shard, `formulas/image_octaves.json`.

- **130 (§§1–13):**
  - the fold in six coordinates;
  - the checkerboard rank of the folded syndrome matrix (the odd block's rank is the pair-free part);
  - a residue is one eigenvalue of an integer matrix (claim);
  - the layer-one count of a carrier line (K₁ ≤ n′/(k′−1));
  - the three windows at the prize (combinatorial 13.275, statistical B/√r = 2^−0.57, arithmetic r^{4/128} = 249.74);
  - the octave decomposition and profiles (hole/island/twist as three profiles; (F-oct) [C]);
  - the anchored ruler by dyadic power sums;
  - the supercharge and the Dirichlet kernel of a holed clique;
  - the census of vanishing records (structural / intra-octave / interference; 0 intra-octave at n ≤ 32);
  - **the sharp descent and the Padé dichotomy**, with the mixed descent (one octave of the chain note's Theorem B, "attempted, not proved" there) and the transparent-filter form (comb lines are filter-free below the horizon);
  - the window theorem by octaves (interference needs an overfull octave);
  - the window spectrum (plateau and defect levels);
  - the generalised diameter lemma in finiteness form, with its bounded cases and free zone as a question.
- **131 (§§14–25):**
  - GDL as a gcd with Φ_n, where accidents are momenta (none at the prize prime for d = 1, u = 3);
  - momenta by octaves (momenta see defects additively, records multiplicatively);
  - structure is pairing within an octave (claim);
  - δ* as a right triangle;
  - **Theorem L**: #Bad ≤ C(n′, k′+1) + D + ΣX_s for *every* line, so layer one needs no comb-line domination;
  - Theorem U with distinctness by counting;
  - a FRI round is a line, and δ* buys 131 queries (claim);
  - the three error terms reduced (D is a horizon list size 10.3 bits from the packing bound; no octave-by-octave count can close);
  - twists are mirror certificates, and symmetries descend (conditional comb-line bound 4.03 C₁ against the π-pencil's 3.97 C₁);
  - restriction against norm (the norm keeps the points and loses the equations);
  - the certificate-scroll directrix lemma ("boundedly many rational curves" is false as posed).
- **Links found:**
  - the mixed descent ↔ X.y0920.thmB (chain note Theorem B, the Padé window);
  - the dyadic ruler ↔ `M.top_gap_forces_coset_union` and `M.orthocentre_window_theorem`;
  - Theorem U ↔ `M.carrier_transport_of_bad_parameters` and `M.free_row_pencil_distinct_ratios`;
  - the scroll ↔ `M.rank_one_incidence_for_mca` and `M.link_dichotomy_segre`;
  - the two push-downs ↔ `M.two_functors` and `C.manin_mumford`.

## Batch 132 — the image note's §§26–47: ground truth, the stabiliser census, the collapse (synthesis scan, 2026-10-20)

Already in the corpus: the 16385 candidate's tombstone, the leading-exponent crossing with (H-unif)/(H-few), the six vocabularies, and the core being arithmetic.

- **New entries:**
  - **the census as a sum over the pointwise stabiliser** (Lane G's Theorem S, Lemma D, reflections descend cleanly, and a horizon-trivial line acquires no symmetry);
  - the transverse bound #Bad ≤ 2(n−N)/a ≈ n′, with the first moment 2^−3127750;
  - the specialization ordering, keys ≥ γ over ℂ ≥ γ over F_r (reduction merges and never splits);
  - **the ground-truth twist γ** at (16,8,3) (the ten values, a validation gate) and at (32,16,3) (2030 + 4241);
  - the sheet collapse of twist certificates (structural at two primes; the sheet ℤ/2 explains 1049 of 1421; a second non-group collapse is open as a question);
  - three claims: (INT) factors but the collapse can carry at most 1.68 of the 3.73 bits; (O2Z) has two gaps and a field-free spectral route; the 16385 candidate failed three independent ways.

With batches 126–132, every section of `notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md` (§§1–91) is now cited by the corpus.

## Batch 133 — the round note's §§87–100: gaps in the closed safety(3) arc (synthesis scan, 2026-10-20)

Most of the 2-adic arc (§§0–86) is in the corpus under other names, cited through other files: the L1/L2 laws, the E and N laws, the structure theorem, the cocycle ratio, the antipodal law, the born bounds, the Pell mass. What was missing:

- **the jet principle**: ℤ[ζ_{p^a}] → F_p[ℤ/p^m] is a ring map, and silence descends by Frobenius;
- the odd-phase termination conjecture, as a question (it gives a four-line proof of safety(3) on cyclic p-groups);
- **the silence digit system**: multiplier L_n(k) = 3n(n−1) − 3n·2^k + 2·3^k; termination at level 2 for p = 5, 7;
- the arc lemma (local safety at every conductor);
- the energy constant 12 is rigid, with the one-dilation alignment conjecture;
- **the unit criterion** σ₃(f) = f(p₂ − e₂): Kummer and the 2-adic mass law are one augmentation parity;
- the parity sieve and the geometric kit;
- **the F_T dictionary and the non-lacunarity conjecture** (safety at every rung as Chebotarev for prime-power DFT minors);
- **the transfer technique**: count primes by the product formula; ℤ-safety(3) ⟹ at most 5/64 of configurations are silent at the deployed prime.

The transfer technique is the one general method in this batch. It works for any symmetric family's minor, discriminant or resultant: energy bounds the norm, the norm bounds the bad primes, and symmetry transfers the count.

The views were rebuilt after batch 132: 0 problems. README counts updated to 533 claims, 1349 formulas, 88 questions and 118 closed.

## Batch 134 — every isolated node linked (synthesis scan, 2026-10-20)

Before this batch, 120 nodes had no edge in or out: 74 claims, 42 formulas and 4 questions, mostly from the 2-adic wall-pair era (THE_OCTAVE_CHAIN, SAFETY.md, the engine and crystalline lanes). Each got at least one edge (146 in all). Candidates were ranked by TF-IDF similarity and every edge was checked by hand: a `kin` edge with a fence where two nodes state the same thing in different costumes, and an `about` edge to the object, concept or question otherwise. Now 0 claims, formulas or questions are isolated.

Links worth knowing:
- **A tension, not an agreement.** `K.coding.the_safety_half_must_be_field_free` (a general F_p line has no lift) against `K.coding.e4_needs_a_characteristic_zero_input` (E4 on carrier lines is false over F_97 and F_193). They apply to different line classes; a proof must treat the two classes differently.
- **Two refutations attached to their repairs.** The refuted (TOE) and its refutation claim now point to the repair (TOE≤), `M.toe_aliasing_threshold`. `K.padic.safety_is_the_window_never_reaching_the_wall` is the same window condition.
- **An eigenvalue law.** `M.stationary_states_are_kummer` (σ₃v = E₂v) and `M.unit_criterion_at_rung_three` (σ₃f = f(p₂ − e₂)) are one Frobenius-at-3 eigen-equation.
- **Composite conductors.** `K.cyclotomic.the_conductor_acceptance_test_screens_every_import` and the F_T non-lacunarity counterexamples at ℤ/12 and ℤ/20 are the same fact.
- **Refuted tombstones.** Each now points at the node that superseded it: the corner two-parameter law, v ≤ i₀, bounded flip weight, the mirror law, the window criterion.

## Batches 135–136 — Lane G (geometry), G1–G22 (synthesis scan, 2026-10-20)

`notes/lanes/LANE_G_GEOMETRY.md` had no corpus citation at all, although the image note and the closing assembly lean on its results. New shard: `formulas/lane_g.json`.

- **135 (G1–G9), all over every field:**
  - the split-locator dictionary and the hole lemma (C₁ = binom(n′−1, k′+1) parametrically; the corpus's binom(n′−1, k′−2) agrees **only at rate ½**);
  - the split-locator census on hypersurfaces and flats (G2.1, G2.2: O026 §147(a) holds in every characteristic; the units 1.512 C₁ and 0.740 C₁);
  - **the quantitative rank-one lemma**: more than 1.512 C₁ clique-layer certificates make the line a carrier line; at a hole the threshold is 0.740 C₁; two rich holes force the carrier globally;
  - transversal flats and the envelope rank (the carrier pencil A + γB);
  - null clique unions, and the monodromy as the carry cocycle;
  - Galois orbits of holes over the horizon field.
- **136 (G13–G22):**
  - the R^rel audit (the diagonal must be removed; the restatement in orthocentre §222.1 is off by one; the theorem holds for virtual cliques);
  - the forced-twist envelope criterion and dichotomy, with (D′₂-dom) marked [X] and repaired;
  - the multi-form Bézout census and the transversality of twist flats (the twist-gluing route is dead);
  - **the record ratio is a Möbius involution** and incidences are lines (linked to the round note's `M.moebius_rigidity_of_the_record_ratio` and to Theorem O);
  - the arc law has no lift, and unit-entry minors have v_u ≥ j − 1 (the minor route to (Rank-core) is closed);
  - claim: (Rank-core) and (K) are torsion on and torsion near the variety; incidence proofs transfer to F_r and height proofs do not.

## Batches 137–138 — Lane G, G23–G55 (synthesis scan, 2026-10-20)

- **137:**
  - **the key-equation module is the kernel scroll** (Berlekamp–Massey = T3(c)'s scroll; per-parameter and census extremality are different phenomena);
  - (Loc), the inverse theorem for the flat census, in its first cases (c = 1 exact; half-coset flats (2/3)^{m−j} below and moment flats (ν/2)^{c−1} below), with the question `Q.loc_inverse_theorem_for_the_flat_census` (bottleneck: the d-point Littlewood–Offord bound);
  - the non-clique condition is an octave condition, with the census squaring each octave.
- **138:**
  - full cosets are strippable, and e₃ = 0 iff the triple-sums are antipodally balanced (the octave relaxation of ℤ-safety(3) is [X]);
  - **the census by generic rank**, #Bad ≤ r·binom(ν, d), over every field, with the question (Drop);
  - the twist acts on words, not on lines modulo the code (over F_r only the dihedral group acts on a line);
  - **the fusion lemma and the inversion row count** (M/2 − 1 equations left after a reflection, over every field; the norm form of (Core₂)), with the question (Mirror-4);
  - **time reversal fixes every close codeword** (real form, antiperiodic word, the runs bound; (No doublet) [C]);
  - claim: time reversal is the only symmetry that can carry (Core₂).
- **Links found:**
  - G46's row count and image note §63 / §75 are one statement in three languages (phases, matrices, rows);
  - G41's fusion lemma and `M.census_as_a_sum_over_the_pointwise_stabiliser`;
  - G51's time reversal and the image note's locator mirror (§84);
  - G23's scroll and the image note's directrix lemma (§25).

## Batches 139–140 — Lane A (algebra), A1–A48 (synthesis scan, 2026-10-20)

`notes/lanes/LANE_A_ALGEBRA.md` had one corpus citation. New shard: `formulas/lane_a.json`.

- **139:**
  - the hole lemma and the window lemma for comb lines (one criterion, every rung M..2M−1);
  - Theorem C⁺, rank one, and **the depth filter** (holes are free below the depth of a base; only primitive bases are constrained);
  - the punctured-window lemma, with [X] on orthocentre §205.3's F_r claim for interior residues;
  - the anti-periodicity of rank-two bases (separable records; (Rank₂) is the window theorem at its boundary);
  - **the layer weights and the two Step B mechanisms**: hub Θ(1) against constant-term Θ(n′), crossing at n′ = 44.6, so the campaign's checks were on the wrong side; exclusivity; the direction lemma;
  - Step B-2 in bits (0.45 bits short at the mean; 2.98 bits to sharpness);
  - claim: a census constant needs its power of n′.
- **140:**
  - **the matching lemma (Match)** (vanishing sums are involutions; m-free stabilisation);
  - (Rank-core) over F_r factorises, and the mass gate μ < r^{2/φ(h)} (15.80 at conductor 256, about 1 at the bottom of the tower);
  - hub rigidity from e₄ (hub multiplicity is 1, over Q and at r);
  - the fold descent for deconvolution and the tower-filter lemma (the 818 exceptional sets at n = 32 are two-scale products);
  - Lemma M and the crossing lemma (a family of certificates with frozen ends moves only periodic material);
  - the agreement-side certificate and its units;
  - Conjecture I in inertia form, with tower invariance as a counting test.

## Batch 141 — Lane C (arithmetic), C1–C23 (synthesis scan, 2026-10-20)

Source: `notes/lanes/LANE_C_ARITHMETIC.md`, which was almost entirely uncited (116 of 117 sections). Added 17 formulas, 3 claims and 3 questions in the new shard `formulas/lane_c.json`.

- **Constants:** the prize prime's 2-adicity and the gate table (G_7 = 249.74, G_8 = 15.80, multi-prime gate); principality near the gate.
- **Field tags of the safety branch.** Only three load-bearing ⟨0⟩ steps remain: M3, conjugation, and M1. M2 and §224.1 were mis-tagged.
- **Lifting lemmas:**
  - semicontinuity;
  - Hensel for proper configurations;
  - set-only transfer to non-alias objects;
  - the comb-line Bad decomposition.
- **(GR_r), stratified,** and its finite-flat reformulation. (Rank₂)⟨0⟩ + (NA₂) ⟹ (Rank₂) over F_r.
- **Short and long vanishing sums.** Layers |c| = 2, 4 of §139 add nothing mod r.
- **(★′) as ideal-lattice emptiness.** No Minkowski or transference argument can prove it.
- **Window gate** w·t < q^{2/n'}: the window stratum is empty at (4,2), and (4,3) is retracted.
- **Floor audit.** The wall is degree, not size. The reach index ϱ, and the mass wall q^{2/n'}, which is constant in the field.
- **Twelve-term concurrence:** it transfers at the quotient conductor. This is read as "no new concurrence mod r", following the C22 addendum.
- **Depth and carry:** depth carries t·log₂M bits (16 against 45 at the prize), and the carry is the only channel to the labels.
- **Alias-core relations** are products of records (at least 1792 terms at the prize). Over F_r the fold survives and the twist does not.
- **Padé uniqueness and (Fib)** ⟨any⟩. The gap is inert, and §138(c) is the equality case.
- **Gate and Halász** are one method at two dual groups.
- **Energy:** the exemption and the fold identity E(T) = M³E(C). (E-inv) is retracted.
- **(WE-count):** Prony, and harmonic quadruples.
- **Squeezed-window toy** (MEASURED): K_L ≤ 2.19, and the twist part is stable at about 0.25 C₁.
- **Claims:**
  - (K) is a good-reduction statement priced, not structured;
  - a characteristic-0 proof transfers iff r misses its norm product;
  - (K) is a uniform effective Tate–Voloch statement.
- **Questions:**
  - Q.na2_smallest_alias_instance;
  - Q.step_b2_as_a_power_sum_statement;
  - Q.we_count_partial_design_rank.

## Batch 142 — Lane C (arithmetic), C24–C42 (synthesis scan, 2026-10-20)

Rounds 5–8 of `notes/lanes/LANE_C_ARITHMETIC.md`. Before this batch only C26.2 (the horizon lemma) was cited. Added 12 formulas, 3 claims and 3 questions; two updates.

- **The minor ideal I_S and its three symmetries:**
  - deck ⟨any⟩;
  - Galois ⟨0⟩;
  - mirror ⟨0⟩, with the accident floor q^{8/n};
  - the barrier as a theorem, with one separating ideal 𝔑.
- **The twist test is membership in the horizon prime 𝔭_h𝒪_0.**
  - The chain of primes and its floors.
  - Horizon accidents are invisible to the test.
  - The caveat M² | 4n, which fails at the prize.
- **The accident law on average over primes:** X log H / Q. At rung 2 it is the plain first moment.
- **The final theorem over F_q:** #Bad ≤ B₀ + B₁, split into horizon and twist censuses.
  - **[X] the finite-flat form of (GR_r) is withdrawn** (45 against 26 at q = 97). This is written into M.gr_r_stratified_and_rank_two_over_f_r.
- **Uniform coordinates:** X = Φ⁻¹(Y_M) with dim Y_M = 2M. The descent gives equations, not a census.
- **(H) on the sub-period shape.** An accident costs one or two conditions. Lemma U fails mod 𝔭 by pigeonhole (about 2^9300 equal-bulk pairs at the prize).
- **The sheet form r_γ = ±c_R:**
  - the three-term identity;
  - sheet exchange;
  - the inversion pairing of zeros;
  - γ as a quotient of sheet sums.
- **Sheet-exchange base case:**
  - fibre coincidences are forced (at least 129 in one fibre at the prize);
  - the Lemma U hypothesis comes from the certificate alone.
- **Deck dividend:** (Core₂) ⟺ no free deck orbit, and 𝒩_odd ≤ ℒ_odd/M. Also (Core-count).
- **Conic form [X]** as an equivalence. **6.3** is circular and blind on the classes of index ≡ 0 mod M/2.
- **Dihedral inversions and the two classes of axes.** H¹(C₂, μ_M) = ℤ/2. (Axis) is recorded as refuted by the FINAL_IDEAS census.
- **Fibre uncertainty:** the stated mechanism is reversed; (Minor) is a conjecture.
- **Claims:**
  - vanishing sums, irreducibility and Galois are one input;
  - an accident is an event of the base;
  - the twist defect has a depth.
- **Questions:**
  - Q.horizon_lemma_full_form;
  - Q.sheet_exchange_base_case_forces_a_fibre;
  - Q.mechanism_of_the_lost_bit_at_rate_one_quarter.
- **Updates:** the squeezed-window node now carries the C24 narrowing.

## Batch 143 — Lane I (coding), I1–I19 (synthesis scan, 2026-10-20)

Source: `notes/lanes/LANE_I_CODING.md`, which was entirely uncited (23 of 23 sections). Added 14 formulas, 4 claims and 2 questions in the new shard `formulas/lane_i.json`.

**Formulas:**
- **The coding dictionary.** Interleaved RS and burst. The full window is the Metzner–Kapturowski radius. The rung is the Singleton defect. Twisted RS and Roth–Lempel. Wei's generalized Singleton bounds for μ and k. Repeated-root cyclic codes for the depth law. Rows with no standard name are listed.
- **Bases are constant-weight words of short interleaved RS[p, p−e−1].** Every classical radius theorem is vacuous on them.
- **The GL_M no-go and the coset lemma.**
  - The twist is the whole gain of the fold.
  - The coset layers j = −1, 0, ≥ 1.
  - The direction count: at least e + 1 locator directions.
- **Collisions are secant-flat incidences, and the ideal-pencil character sum.** Subset-product fibres are exact when gcd(s, N) = 1, so (Step B-2)'s right-hand side is exact at the prize.
- **The two-parameter layer weight** w(p,e) ≈ ρ^e σ^{p−e}. Lane A's w_j is its diagonal. The GGR frame cannot reach (Step B-2).
- **(Match):**
  - it is Rédei–de Bruijn–Schoenberg, not Lam–Leung;
  - the rank identity ρ_π = K/2 − dim(W_π ∩ ker Aᵀ);
  - [X] §232 table row 3.
- **The invariance-group bound and the Smith profile.** No number of bounded-modulus conditions closes a family. The arc and depth laws are uncapped.
- **(Rank-core) and (K) sit at opposite splitting types** (ramified at 2, split at r). The Bézout/Lang–Weil dichotomy.
- **The Liouville gate** is the only effective Tate–Voloch. Dvornicich–Zannier is vacuous: 1 + i + i ≡ 0 mod (1+2i).
- **The key-equation scroll has three names, and the gap alone is vacuous.**
- **The fold descent is restriction of scalars.** Σε = N is conserved; splitness becomes a norm; the sheet group is the fibre.
- **The excess is a Padé block.** The three ℤ/2s are an element, an automorphism and a torsor. The third carry is H².
- **The shell identity:** MacWilliams, Pless and Delsarte are shell-blind.
- **The Poonen–Rubinstein audit of Theorem O:** a₃ = ¼ Alt + ½ Mir, identically in n.

**Claims:**
- **The reduction dichotomy needs flatness.** This joins Lane I's I11.3 with Lane C's C26.4.
- **Tate–Voloch names (K) but cannot close it.** This joins I12.4 with C16.3.
- The programme advances on exact identities.
- Circle codes are a customer, not a supplier.

**Questions:**
- Q.configurations_one_pencil_can_carry;
- Q.pade_block_plus_defect_law.

## Batch 144 — Lane R (review), R0–R24 (synthesis scan, 2026-10-20)

Source: `notes/lanes/LANE_R_REVIEW.md`, which was not cited before (67 sections). Most of it is errata already folded into the notes. Banked here are only the reviewer's own derivations and the corrections that later statements make to nodes in this corpus: 6 formulas, 4 claims, 3 questions and three [X] updates.

**Formulas:**
- **The minimal-filter lemma.** Every split locator has a filter of degree a with A(0) ≠ 0 for the same window, so the retraction of §245.4 is total.
- **Padé uniqueness needs the cross-degree bounds.** These fail in the census regime.
- **The shifted-window census at n = 32** (MEASURED). It has 34042 unstructured sets with e ∈ {2, 3}, which refutes (PA1) and (SST). Also:
  - the lifted gap (e₀+1)M − 1 − d;
  - the gap law with its max(q, ·) branch;
  - e + def_M + 2(q_ext − h) = M − 1.
- **Mirror closure at rung M+1.** α = −c²x^{m'}ζ^j ᾱ for every set, so an accident needs a conjugate prime pair. A mass bound turns the structural census into a proof.
- **(H) follows from E4 on its strata.** The first non-implied test is at (64, 8), M' = 2. Barrier repairs: F_{97²}, and twist-fixed sets as a third case.
- **Close codewords:**
  - they are self-inversive;
  - a reflection exchanges the two centres;
  - the stabiliser surplus table (M ≥ 4 is s(⟨ρ⟩) ≥ 1);
  - the error set is pair-free on at least M + 3 classes;
  - hole-blind certificates are codewords with one pole.
- **The fibre as a modulated filter bank.** Equations left = active channels − 1. A phase of order ≥ 4 never comes alone in characteristic 0.

**Claims:**
- the exact-identities pattern is half fair (this narrows K.coding.the_programme_advances_on_exact_identities);
- the recurring slips the gate catches;
- symmetry and induction explain families, not dense cores;
- where the ground is firm.

**Questions:**
- Q.stab_every_certificate_is_a_fixed_point;
- Q.hb_hole_blind_certificates_are_padding;
- Q.c_res_prime_mixed_parity_determinants.

**[X] updates (later statements win):**
- M.pade_uniqueness_and_the_fibre_theorem: the cross-degree bounds.
- M.twelve_term_concurrence_transfers_at_the_quotient_conductor: the conductor descent is invalid, so 20/18/72 must not be quoted. The correct form is M.transfer_mass_floor.
- M.record_ratio_is_a_moebius_involution_and_incidences_are_lines: G22.4(b)'s "(C-res) negative" is retracted.

## Batch 145 — Lane S (scout), S0–S16 (synthesis scan, 2026-10-20)

Source: `notes/lanes/LANE_S_SCOUT.md`, which was not cited before. It is a concordance, so this batch banks its method, its findings about what the corpus already holds, and its attributions. 6 claims, 1 question, 1 attestation and 2 attribution updates.

**Claims:**
- **The fold test, run twice:** once through the fold and once at the archimedean place. Lane files come first, and "not found" in a sampled stretch means unsearched.
- **Five census constants are suspect by scaling.** They were verified below the crossover at n' = 44.6 and used at n' = 128. The precedent is O026 §120(b).
- **Seven vocabularies for the degeneration at r:**
  - shell closure;
  - aliases;
  - accidents;
  - cleanness/TIV;
  - the (IB′) rank drop;
  - (GR_r);
  - the ineffective P₀.
- **(K) was once stated as a rank drop** (O026 §153/§161: wedge-lattice cleanness, the second GHW) and never extended.
- **The gapped-multiple question was asked, refuted once, and dropped.** §109(e) asked it; §138(c)'s half-cosets refuted Claim A. The lacunary literature has not been searched.
- **The d = 3 conic residue of O026 §169 is the w = 2 Halász problem.** It was proved in July and never cited (w = c = d − 1).

**Question:** Q.gap_to_coset_bridge_for_loc (inverse LO gives a GAP; ORTH §194 packing gives a coset).

**Attestation:** the census-scaling rule now cites S7/S9.

**Attribution updates:**
- The fold descent's norm is R21 U1–U3; new in it is the conservation law Σε = N.
- The three carries have seven names; the H² carry is O026 §38's wrap.

## Batch 146 — Kummer trace note gaps, and the restart list (synthesis scan, 2026-10-20)

Source: `notes/KUMMER_TRACE_POINT_FORM_20261011.md`, the sections not yet in the shard `formulas/kummer.json`. Plus the closing round's list in `notes/lanes/FINAL_IDEAS_20260927.md`. The discussion note, the final-ideas tests and the phase-matrix note were checked and found already banked.

**Formulas:**
- **The θ-calculus and the fold cascade:**
  - Frobenius halves never cancel;
  - the pair rule o(k+1) = 2o(k) + 1;
  - def R(f) = 2^a − 1;
  - the parallelogram rule;
  - the quad lemma, where the odd half starts exactly at 2^{a+1} − 1.
- **The generic order of the committee sum, and twin products.**
  - Skeleton ≤ W − 1 on generic (GP) configurations.
  - The bare realisation violates the law on 12 of 19, so the code alone cannot prove it.
  - M² = S·M.
- **The fold of a committee sum, the tie lemma and the area form:**
  - one fold is one square root;
  - the residue mass of points on the circle;
  - σ₅ = V·h², with h a sum of dipole × dipole × squared distance.
- **The Klein cross-ratio and the tensor-tie law.** Independent ties add their crossing digits. [X] W − 1 fails at N = 17, repaired by W_even.

**Claim:** what to do first if the work restarts — reflection in real form; the sheet-exchange base case; classify cores; n = 64.

## Batch 147 — fold-clock note gaps (synthesis scan, 2026-10-20)

Source: `notes/FOLD_CLOCK_FRAMING_20261018.md`. The shard `formulas/foldclock.json` already holds 41 of its results; most of the uncited sections are `[D]` discussion. Added 3 formulas and 1 claim.

**Formulas:**
- **The Jacobi-sum signs are pinned at r** (MEASURED). The 2-adic distance to −1 picks a unique associate at every level, so J(χ,χ) = ζ¹⁹²·J₀ exactly at order 256.
- **The Weyl sums of the minor are real and their signs are random** (MEASURED). At the model: Gaussian, flat, and structureless in both the additive and the multiplicative spectrum.
- **The local rule (G1) tested at conductor 16** (MEASURED). It holds generically. There is a never-accidental 2-smooth family. The ⟨3⟩ class needs the decomposition types of the primes as its invariant. The Hankel profile has a large exact half of its own.

**Claim:** order is proved by construction, disorder by counting — the field half is a derandomisation.

## Batch 148 — mod-fold plane gaps (synthesis scan, 2026-10-20)

Source: `notes/MOD_FOLD_PLANE_20261011.md` M6 and M17, together with the M20 audit's corrections. Added 2 formulas in the `refl4` shard.

- **Binary trigonometry in the fold plane.**
  - Every pair is a half-angle split of its centre.
  - A quarter-turn pair is the hole split, a virtual point whose hole ratio is a square one level up.
  - Fold and dilation are the two binary shifts.
- **The lift part lives below one turn** (MEASURED). The committee expansion carries the whole depth, and the five-point units are not phases. Lifts are invisible in characteristic 2 [P].

The places and phase-matrix notes were checked: their uncited sections are expository or already banked under other anchors, and one is withdrawn (M.rung_complex_uct_and_tor_reading_of_orphans).

## Batch 149 — catch-up from the new HEAD: Conjectures A/B/U, the chain statements, round note §176–§186 (2026-10-21)

Source: `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (the statement of record), `notes/CONJECTURES_A_B_STRATEGY_20261020.md` §1–2, and round note §176–§186. Rule for this catch-up: one node per section. The audit row is the source, because it is the latest statement and already carries its [X]s. Retractions go into the holds_when text; nothing retracted is banked as live.

- **Questions:**
  - Q.conjecture_A_structure — in its surviving inequality form; (M2) and the subexponential sporadic count are [X] per §198;
  - Q.conjecture_B_reduction — with the random term;
  - Q.conjecture_U_associate_classes.
- **Formulas:**
  - the secant-flat incidence (any MDS code);
  - one-point rigidity (d(C) ≥ t + 3);
  - the subgroup, mirror and support lemmas — the two-position lemma is [X];
  - pull-back monotonicity (§176): a* = 8193 is now conditional on the 256-gon mixed-stratum count;
  - attack exponents and the structured count (§177, §189), with the conditional window δ* ∈ [0.4842, 0.4883];
  - the height lemma and the Markov transfer (§178, §180);
  - the initial-form theorem and the tie lemma (§179, §197, §213);
  - the Klein-four-group counts and their factorisation (§181, §184);
  - the parity and 2-adic descents (§182, §185);
  - the adjacency inequality and the second moment over primes (§183);
  - the free-fermion form (§186).
- **[X] update:** M.local_rule_g1_tested_at_conductor_16 — G1's rate claim is retracted by §190.

## Batches 150–152 — catch-up: round note §187–§224 (2026-10-21)

One node per section group, taken from the audit rows. Retractions stay inside holds_when: "rows minus congruences" withdrawn, the Galois-fixed prediction, G1/G4, (M2), the subexponential sporadic count, and the multilinear route. Added 15 formulas and 2 questions.

- **Equivariant count and structure:** the polyphase reduction and equivariant count (§187, §188, §194); the gcd structure of the minor map (§190); line decodability and the list decomposition (§192); the van der Corput witness, with the 2-adic leading-term dead end (§193, §195).
- **Census and Conjecture A:** the middle-window census and sporadic growth (MEASURED: §191, §196, §198, §199), with Q.m2_prime_barycentric_charges; the small-class and d-factor Flanders lemmas (§200, §201); Conjecture L for hyperplanes (§202).
- **Field side:** the structured families at the named prime, with the elimination certificate (§203, §207); the polyphase–apolar lemma and the charge bound (§204, §205); the Graeffe descent and nearly coset-closed zeros (§206, §209, §211); lattice reduction and Conjecture B at r (§208, §210); the middle window as arc masses (§212).
- **Defects and the middle window:** defects twist, lend and are erasures (§215, §216, §221, §223); the middle-window zero set, the lift theorem and the small-prime coincidences (MEASURED: §214, §217, §220, §222, §224), with Q.mode_lemma_for_the_middle_window; end windows and the square-root barrier (§218, §219).
- **Not banked:** the level-512 margin-5 certificate at r. It was still running at this HEAD.

## Batch 153 — catch-up: notes/CONJECTURE_A_SYMBOLIC_20261021.md (2026-10-21)

Five formulas and one question, one node for each group of CA sections. Every retraction stays inside its node.

- **Coset-depth factorization and the singles count** (CA1–CA3). [X] CA9(g): the largest family depends on the line.
- **Char-2 descent theorem for odd windows** (CA6, CA9, CA10). When κ = 1, the zero set is exactly the antipodal family, at every N. [X] CA12(b): the perturbation conjecture.
- **Dirac form, renormalization and Bloch–Floquet** (CA13–CA15). [X] CA15(d).
- **Structure theorem for monomial lines** (CA18–CA21): Green's theorem, distance, separation and reduction. [X] The rigidity conjecture is false at N = 64.
- **Odlyzko–Pólya transfers and the asymmetric rigid cores** (CA25). Kept in the same group: KKH as the coset family [D].
- **Question:** Q.landau_siegel_statement_for_free_orbits.

## Batch 154 — catch-up: notes/APOLAR_FORM_20261020.md and the new Lean files (2026-10-21)

- **M.bad_challenges_are_waring_decompositions** [P], from §1, §2 and generalisations (1)–(5):
  - Sylvester apolarity;
  - the divisor count on the catalecticant locus;
  - the block-circulant catalecticant, with lane K's index correction, and visible support;
  - the syndrome-gap principle, S-unit descent and Nullstellensatz elimination.
  - Its verified_how cites ApolarWindow.lean and RSParity.lean.
- **Q.statement_S_per_word** asks the current per-word form, read through window-visible support and distinct challenges, with sources (A)–(E). It also records four superseded forms, all [X]:
  - the first form;
  - the polyphase-support form;
  - (S_sparse) as first worded;
  - the four-source list.
- **Q.conjecture_AB_theta** covers AB_θ with its three corrections, and the constant form AB (K ≤ 2, scope).
- **M.power_saving_threshold_formula** [D]: θ*(δ), δ* = 1 − ρ − H/(θ_min b), and the conditional formula δ* = 1 − ρ − c*(ρ)/(2(b − λ)).
- **M.small_field_laboratory_for_conjecture_ab** (MEASURED): K ≤ 0.0017, θ ≥ 0.28 at margins ≥ 3, and the reflection subcubes.
- **Lean references added to the verified_how of existing nodes:**
  - one-point rigidity;
  - the subgroup locator;
  - the polyphase–apolar lemma;
  - the accident descent (the unit clause at the named prime).
- **Not banked:** the δ* < 0.4902 certificate at r, which is [C] until complete; and §4's table, which only restates nodes already banked.
