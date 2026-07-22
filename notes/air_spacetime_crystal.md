# AIR as a time crystal: making the identification rigorous (or demoting it)

*2026-07-22, research agent (branch `claude/autonomous-research-brainstorm-6uyjyw`). Charge: take the
AIR-as-spacetime-crystal identification of `physical_zkvm_crystals.md` §1 and either make it rigorous
enough for the paper or demote it honestly. Terminology follows `paper_terminology_policy.md` +
Amendments 1–6 (never "rung"; decimation step / layer / round). Tags: **[VERIFIED source]** =
confirmed against the AIR/STARK references this session; **[EXACT]** = a rigorous, definitional
identity; **[SUGGESTIVE]** = analogy-level, not a theorem.*

> **⚠ LABEL CORRECTION (2026-07-22, appended §7; see `time_crystal_direction.md`).** The word **"time
> crystal"** in this note's title and throughout §0–§2/§6 is a **[MISNOMER]** and must be retired. A
> (discrete) time crystal is *defined* by the **spontaneous BREAKING** of time-translation symmetry;
> the AIR trace's uniform transition rule is that symmetry, **unbroken** — the opposite property. The
> correct term is **temporal lattice** (or, in-canon, **"the trace crystal on the time axis"**). Every
> EXACT statement below survives verbatim under the corrected label; only "time/spacetime crystal" is
> wrong. Read §7 before lifting anything from §0–§2.

---

## 0. VERDICT (front-loaded)

**The identification is REAL but must be sharpened and split.** One core statement is exact and
source-verified; the surrounding "spacetime crystal / defect / soundness" language is either an
overstatement or collides with the paper's own canon, and must be demoted.

- **What is EXACT and paper-worthy (one line):** *the Reed–Solomon code this paper studies is the
  low-degree extension of an AIR execution trace; the paper's evaluation domain `μ_n` is exactly the
  STARK LDE domain, the trace lives on the order-`T` subcrystal `⟨g⟩ ⊂ μ_n` (`n = blowup·T`), and
  an AIR's uniform transition constraints are the discrete translation invariance of that crystal —
  advancing one clock cycle is literally multiplication by the domain generator `g`.* This is a
  rigorous bridge from the paper's object to the STARK object, verified at source.

- **What breaks it (the honest correction):** the note's "2D **spacetime** crystal (rows = time,
  columns = space)" **overstates** the symmetry. Only the **time axis** is crystalline: the transition
  constraints are translation-invariant along rows, but they are *not* translation-invariant across
  registers (each column plays a distinct role). The correct object is a **1-dimensional time crystal
  with a `w`-register motif** (the registers are the basis/atoms inside one unit cell, not a second
  lattice axis). This is not a demotion of substance — it is the crystallographically precise form,
  and it maps *perfectly* onto the paper's "`μ_n` is a one-dimensional lattice on the circle."

- **What must be demoted (collision):** "a cheating step = a defect" and "soundness = defect detection
  from few samples" are **[SUGGESTIVE]** and, worse, **collide with the paper's canon**: Amendment 4
  fixes *defect = the collision configuration (exceptional collision)* in the LIST problem on the
  *code* domain — a number-theoretic object. An AIR "bad transition" is a different thing that shares
  the word. These readings go to the analogy ledger (Appendix B), never the body, and must carry a
  disambiguation.

- **Placement ruling:** a **short remark in the body** (drafted in §5 below), landing beside
  Crystalline (§9.2) or the comparative section, carrying **only** the EXACT nested-crystal statement.
  The metaphor layer (spacetime crystal, cheating-step-as-defect, soundness-as-crystallography) goes
  to **Appendix B** stamped EXPOSITORY. No sequel needed; the exact content is a paragraph, the rest
  is a ledger row.

---

## 1. The AIR formalism at source [VERIFIED source]

Verified this session against: the ethSTARK documentation (ePrint **2021/582**, Ben-Sasson–Brownstein–
Carmon–Kolesnikov–Meir–Riabzev — abstract + field-standard summary; the PDF itself was origin-blocked
403 at eprint this session, so the trace/constraint definitions below are confirmed via the concurring
secondary sources rather than a primary-PDF read), the Three Sigma AIR tutorial, the Winterfell API
documentation (`docs.rs/winterfell`), StarkWare's *Arithmetization I*, and the zkEVM constraint survey
(arXiv 2510.05376). All five agree on the following, which is what the identification needs.

**(a) The trace is a matrix over `𝔽`.** An algebraic execution trace is a matrix of field elements
with `T` rows and `w` columns: a **row** is the full machine state at one clock cycle (the *time*
index `t = 0,…,T−1`); a **column** is one **register**, tracked over the whole execution (the *state*
/ *space* index). [VERIFIED source: Three Sigma; Winterfell "2D matrix, rows = steps, columns = state
registers"; arXiv 2510.05376 "matrix of field elements with `T` rows and `w` columns, `T` = cycles,
`w` = width of state".]

**(b) The trace domain is a multiplicative subgroup; row `t` is `g^t`.** The rows are indexed not by
`0,…,T−1` but by a **multiplicative subgroup** `D = {1, g, g², …, g^{T−1}} ⊆ 𝔽^×`, where `g` is a
generator of order `T`. Row `i` is associated with the domain point `g^i`. [VERIFIED source: Three
Sigma verbatim — *"There exists an element `g` such that `D = {1, g, g², …, g^{n−1}}`"* and *"each row
`i` of the trace associates with consecutive powers of `g`"*.] This is the object the whole
identification rests on: **the time axis of the computation is the multiplicative group `⟨g⟩`, and the
clock index `t` is the exponent of `g`.**

**(c) "The next row" is multiplication by `g` (the translation).** Advancing one clock cycle
`t ↦ t+1` is the domain map `x ↦ g·x` (`g^t ↦ g^{t+1}`). [VERIFIED source: Three Sigma — *"the
multiplicative generator `g` enables the next-row transition through multiplication"*; Winterfell's
`EvaluationFrame` presents exactly the *current* row `f(x)` and the *next* row `f(g·x)` to every
constraint.] **Time is the multiplicative translation on the domain** — this is literal, not a
metaphor.

**(d) Transition constraints are uniform, local polynomials in adjacent rows.** A *fixed* set of
transition constraints is applied **uniformly to every consecutive row pair**; each constraint is a
polynomial referencing the columns of row `i` and row `i+1` (i.e. of `f(x)` and `f(g·x)`), and must
**vanish on the trace domain** (all rows except the last, for a two-row constraint). [VERIFIED source:
arXiv 2510.05376 — *"a fixed set of transition constraints applied uniformly to every consecutive row
pair"*; StarkWare *Arithmetization I* — *"the same verification procedure is applied to each pair of
rows"* and each row is checked *"relying only on rows that are close to it"*; Winterfell — a valid
computation requires the constraints "evaluate to all zeros" on valid transitions.] The enforcement is
by division by the subgroup **vanishing polynomial `X^T − 1`** (last row(s) excluded via the
transition-domain divisor). [VERIFIED source: Winterfell "constraint divisor `(X^n − 1)`"; Three Sigma
"vanishing polynomial, roots at every element of the domain".]

**(e) Boundary constraints fix cells to constants.** A boundary (a.k.a. *assertion*) constraint
enforces equality between a specified cell (row, column) and a fixed value — typically the first row
(inputs) and last row (outputs). [VERIFIED source: ethSTARK summary — *"boundary constraints enforce
equality between some cells of execution and a set of constant values"*; Winterfell `Assertion`,
first-/last-step examples.]

**(f) The LDE lifts the trace onto a larger crystal.** The trace (degree `< T`) is interpolated and
re-evaluated (**low-degree extension**) on a larger multiplicative domain of order `n = blowup·T`
(`blowup = 1/rate`), on which FRI tests proximity. That larger domain is the paper's `μ_n`.
[VERIFIED source: Winterfell "LDE with blowup factor (default 8)"; standard FRI/STARK.]

---

## 2. The precise identification [EXACT]

Put (a)–(f) together. A crystal, in the paper's own usage (`general_crystal_theorems_G1-G4.md` §0), is
*"a one-dimensional arithmetic lattice on the circle"* `μ_n ⊆ 𝔽_p^×`, whose discrete translation
symmetry is realized as **multiplication by the generator**. The AIR trace domain `⟨g⟩` is exactly
such a lattice, at order `T`. Hence:

> **The AIR identity [EXACT].** An AIR is a **translation-invariant, finite-range, local constraint
> system on a one-dimensional multiplicative crystal.** The lattice is the trace domain `⟨g⟩ ≅ ℤ/T`
> (the time axis); one unit cell is one clock cycle; the `w` registers are the **motif** (the basis of
> atoms inside the cell). *Translation invariance* = the same transition polynomial at every row
> (fact (d)), which on `⟨g⟩` is invariance under the shift `x ↦ g·x`. The *interaction range* is the
> row-window of the transition constraints (two rows for the usual `f(x), f(g·x)` form; `c` rows for a
> depth-`c` constraint). **Boundary constraints are the surface termination** — the crystal is a finite
> strip `t = 0,…,T−1`, and boundary/assertion constraints are the two capped faces (fact (e)). A
> **valid trace is a defect-free configuration** of this crystal; a failed transition is a local
> lattice defect (fact (d) — but see §4 for the terminology collision).

And the load-bearing, paper-facing consequence:

> **The nested-crystal statement [EXACT, source-verified].** The RS code the paper studies **is** the
> low-degree extension of an AIR trace. The paper's `μ_n` **is** the STARK LDE domain; the trace lives
> on the order-`T` subcrystal `⟨g⟩ ⊂ μ_n`, and `[μ_n : ⟨g⟩] = n/T = blowup = 1/rate`. The STARK stack
> is therefore **two nested information crystals**: the *trace crystal* (the computation record, order
> `T`) sitting inside the *code crystal* (the RS/LDE object the paper's theorems act on, order `n`),
> at index equal to the inverse rate.

This is the rigorous bridge. It is what earns Crystalline (§9.2) its place: the object the paper spends
eight sections analyzing is not *like* a STARK trace — it *is* the code that a STARK trace generates,
one crystal up.

**The dictionary (each row tagged):**

| AIR / STARK object | crystal object | tag |
|---|---|---|
| trace domain `⟨g⟩`, order `T` | 1D multiplicative crystal (time lattice `ℤ/T`) | [EXACT] |
| clock index `t` | exponent of `g` (lattice coordinate) | [EXACT] |
| "next row", `x ↦ g·x` | unit translation of the crystal | [EXACT] |
| `w` registers (columns) | motif / basis inside one unit cell | [EXACT] |
| uniform transition constraint | discrete translation invariance | [EXACT] |
| constraint row-window (`f(x),f(gx),…`) | interaction range | [EXACT] |
| boundary / assertion constraints | surface termination (capped faces) | [EXACT] |
| vanishing polynomial `X^T − 1` | the lattice (its zero set = all sites) | [EXACT] |
| low-degree extension to order `n` | embedding into the code crystal `μ_n` | [EXACT, source-verified] |
| valid trace | defect-free configuration | [SUGGESTIVE — see §4] |
| cheating step / soundness | defect / defect detection | [SUGGESTIVE, collides — §4] |
| the whole trace as a "spacetime crystal" | overstatement: 1D time crystal + motif | corrected in §0/§1 |

---

## 3. Honest limits: which AIR features preserve or break the crystal

The clean picture of §2 is the *bare* AIR (uniform local transition + boundary). Real deployed AIRs
carry three additions. Classified:

**(a) Periodic / preprocessed columns — PRESERVE (as a superlattice).** [VERIFIED source: Plonky3/SP1
"preprocessed" (fixed, setup-time) traces; a column with a period-`ρ` repeating pattern.] A column
whose value depends on `t mod ρ` (a fixed round-constant schedule, a selector that turns a subcomputation
on every `ρ` steps) is **not** invariant under the unit translation `x ↦ g·x` — it is invariant only
under `x ↦ g^ρ·x`. Crystallographically this is exactly an **enlarged unit cell**: the true period is
`ρ` rows, the crystal is a **superlattice** `⟨g^ρ⟩` with a `ρ·w` motif. It is *still a crystal*, with a
smaller translation group (`ℤ/(T/ρ)`); the constraints are translation-invariant at the coarser period.
The paper's own machinery already has this exact phenomenon: `general_crystal_theorems_G1-G4.md` G1
treats *periodic columns of period `ρ`* as the crystallographic content of enlarged cells, and the
"superlattice" reading is the honest one. **Verdict: preserves crystallinity; enlarges the unit cell.**

**(b) Permutation / lookup arguments (grand product, LogUp) — BREAK locality (replace with a global
accumulator + one boundary).** [VERIFIED source: LogUp, ePrint 2022/1530; the running-total column.]
A permutation or lookup argument adds a **running-accumulator column** `acc` with the *local* transition
`acc(g·x) = acc(x) + h(x)` (a fraction, in LogUp) **plus a single global boundary** `acc(g^{T−1}) = 0`
(total telescopes to zero iff the multiset/permutation relation holds). The *local* transition is still
a translation-invariant nearest-row rule — but its **purpose** is to certify a **long-range**,
order-independent (permutation-symmetric) relation among *all* rows. This is genuinely **not** the
nearest-neighbour bonding of §2: it is a global topological/order check realized through a boundary
condition on an accumulator. **Verdict: the local form is preserved, but the argument imposes
long-range order that no finite-range bond can express** — the crystallographic analogue is a
*global order parameter* (a magnetization / winding number read off the boundary), not a bond. Note
the note's own line "permutation/lookup arguments = long-range order checks" is right in spirit; the
precise statement is *long-range order certified by a boundary condition on a local accumulator*.

**(c) Random linear combination / constraint aggregation (DEEP-ALI) — OUTSIDE the crystal.** The
prover combines all constraints with verifier randomness `α_i` into one composition polynomial, tested
at an out-of-domain (DEEP) point. This is **not** a feature of the trace lattice at all — it is the
*verifier's measurement apparatus* (the interactive-proof layer, `round` in canon). It neither
preserves nor breaks the crystal; it lives one level up, in Crystalline's `round`s, not in the AIR.
**Verdict: not a crystal property — it is the probe, not the sample** (this is exactly the paper's
"bulk and instrument, one lattice" image from `paper_v4_prep.md` §9.2).

**Summary of the interaction-range / unit-cell reading.** Bare AIR = simple crystal (cell = 1 row,
motif = `w` registers, range = constraint depth). Periodic columns = superlattice (cell = `ρ` rows).
Lookups = simple crystal + a boundary-read global order parameter. Aggregation = the instrument.

---

## 4. Connection to the corpus (one paragraph each, honestly tagged)

**G3 (the symmetry group) — a genuine EXACT identity, plus one honest overreach.** G3
(`general_crystal_theorems_G1-G4.md`) classifies the symmetries of the *fibre/LIST* structure on the
code domain: the **dilation group** `M ↦ λM`, `λ ∈ μ_n` (order `n`), is the full domain-induced
symmetry, while **domain Galois** `a ↦ a^c` permutes the constraint indices `j ↦ cj` and does **not**
preserve the window `{1,…,w}`. Transport this to the trace domain and it becomes crisp and correct.
A dilation `x ↦ g^s·x` sends `g^t ↦ g^{t+s}` — it is **exactly a cyclic time-translation by `s`
rows** [EXACT]. So *G3's dilation group is literally the group of clock-shifts of the execution*, and
"the dilation group is the full symmetry" reads, on the trace, as "the crystal's space group in 1D is
just its translation group, of order `T`." The subtlety the note's phrasing ("dilations = time
rescalings?") gets slightly wrong is worth stating exactly: a true **time *rescaling*** `t ↦ c·t` is
`g^t ↦ g^{ct}`, i.e. `a ↦ a^c` — that is **G3's Galois action, not its dilation**, and G3 proves it
*breaks the window*; on the trace it breaks nearest-row **locality** (`g^t, g^{t+1}` map to `g^{ct},
g^{ct+c}`, no longer adjacent). So the exact statement is: **dilation = time-translation (a symmetry);
clock-rescaling = Galois (breaks locality) — and "Galois breaks the window" is the same fact as
"rescaling the clock destroys nearest-neighbour bonding."** [EXACT for the group action.] The
**overreach to avoid:** G3 is a theorem about the *syndrome map `E_w`* (the LIST problem), not about
AIR transition polynomials; the *group identity* (dilation ≅ translation) transfers exactly, but
"G3 classifies the AIR's symmetries" does **not** — those are different constraint systems on the
same lattice. Keep the group identity; drop the claim that G3's classification governs AIR.

**The fold / G4 (the RG flow) — EXACT for the map, EXPOSITORY for "flow".** G4's fold is `x ↦ x²`, the
norm map of the function-field 2-tower, canon-named the **decimation step** (Amendment 6). On the trace
domain, whose coordinate *is* time, `x ↦ x²` is **decimation *in time*** in the exact signal-processing
sense (decimation-in-time FFT): it halves the `T` clock indices, pairing antipodal rows `g^t` and
`g^{t+T/2} = −g^t`. This is *the same map* as FRI folding on the LDE and *the same map* as G4's norm
identity `σ_M(X)σ_M(−X)(−1)^m = σ_{M²}(X²)` [EXACT — one map, three names, already reconciled: canon
"decimation step" is noted to sit on both floors, DIT-FFT and RG]. So "decimation-in-time = the fold =
FRI = G4" is an exact identity of maps, and it is genuinely clarifying that the FFT's *decimation in
time* and physics's *decimation RG* are the same operator precisely because **the trace's time axis is
the multiplicative crystal G4 flows down.** The **"RG flow" reading** (a temporal process, `s = √p` as
fixed point, "melting as dynamics") stays **EXPOSITORY**, exactly as G4.1 already stamps it: the flow
and its norm identity are EXACT; the process/temperature language is expository. No change to that
ruling; the AIR frame only adds that the flow's variable is, on the trace, literally the clock.

**The defect language — SUGGESTIVE and COLLIDING; demote.** The note says "cheating step = point
defect; soundness = defect detection from few samples." Two honest problems. (i) **Word collision.**
`paper_terminology_policy.md` Amendment 4 has already fixed **defect** = *the collision configuration
(exceptional collision)* in the LIST problem on the **code** domain — a number-theoretic object with a
measured **defect spectrum** (`N = ±2^a p^{⌈w/2⌉}`, the exceptional-prime family). An AIR "bad
transition" is a *different* object (a wrong row in a computation), and importing "defect = cheating
step" into the body would overload the paper's most load-bearing crystal term. (ii) **Layer confusion.**
"Soundness = detection from few samples" describes **FRI/proximity** query complexity (the 680 layer:
few queries → soundness error, about distance from the *code*), not the paper's list-rigidity content
(T1–T5, C1), and it is *not* "defect detection" in the defect-spectrum sense. Verdict: **[SUGGESTIVE]**,
send to Appendix B, and require an explicit disambiguation sentence ("the AIR sense of *defect* — a
faulty transition — is distinct from this paper's *defect* = exceptional collision"). The one salvageable
exact nugget: *proving = certifying the trace's low-degree extension is close to the code crystal,
tested at few sites* is a fair gloss of FRI and can be cited to 680, but it must not be dressed as
"defect detection."

---

## 5. Ruling and DRAFT remark

**Ruling.** A **short body remark**, carrying only the EXACT nested-crystal statement (§2), landing at
Crystalline (§9.2) — or, if the paper-writer prefers, in the comparative section beside the G2 dichotomy
and the Kyber `f=2` identity (`paper_v4_prep.md` §5), since it is the same "our crystal is literally
this deployed object" move as the Kyber remark. Everything else — the "spacetime crystal" picture,
cheating-step-as-defect, soundness-as-crystallography, the NV-diamond / self-assembly material of
`physical_zkvm_crystals.md` §2–5 — stays in **Appendix B (analogy ledger)** stamped EXPOSITORY, with the
defect-word disambiguation. No appendix-length treatment and no sequel are warranted: the exact content
is one paragraph. Criterion satisfied — only exact content reaches the body.

**DRAFT remark for the paper writer** (classical register; 5–10 sentences; the paper-writer owns
`tex/` — this is a draft to lift or discard, not an edit):

> *DRAFT — Remark (the trace is the crystal one level down).* The Reed–Solomon code studied here is
> precisely the low-degree extension of an algebraic execution trace. In the STARK arithmetization an
> execution trace is a matrix of field elements whose rows are indexed by a multiplicative subgroup
> `⟨g⟩ = {1, g, …, g^{T−1}}`: the clock index `t` is the exponent of the generator, and advancing one
> cycle is multiplication by `g`. Time is thus the discrete translation of a one-dimensional
> multiplicative lattice, the registers are the motif carried at each site, and the transition
> constraints — one fixed polynomial imposed at every row — are exactly that lattice's translation
> invariance, with boundary constraints as its two terminating faces. Interpolating and re-evaluating
> the trace on a larger subgroup of order `n = blowup·T` places it on the evaluation domain `μ_n` of
> the present paper. The prover's object and ours are therefore the same crystal at two scales: a
> trace crystal `⟨g⟩` of order `T` nested, at index equal to the inverse rate, inside the code crystal
> `μ_n` whose list geometry the preceding sections classify. It is in this exact sense — not by analogy
> — that Crystalline proves statements about executions by certifying the code crystal into which each
> execution is lifted. (The physical time-crystal reading, and the reading of a faulty transition as a
> lattice defect, are recorded in Appendix B; note that *defect* is reserved in this paper for the
> exceptional collisions of Section 5, a distinct object.)

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| trace = `T×w` matrix, rows = cycles (time), columns = registers (state) | [VERIFIED source: Three Sigma; Winterfell; arXiv 2510.05376] |
| trace domain `D = {1,g,…,g^{T−1}}`, subgroup of order `T`, row `i` ↔ `g^i` | [VERIFIED source: Three Sigma verbatim] |
| next row = multiplication by `g` (`x ↦ g·x`) | [VERIFIED source: Three Sigma; Winterfell EvaluationFrame current/next] |
| transition constraints = one fixed polynomial applied uniformly to every consecutive row pair, vanishing on the trace domain via `X^T−1` | [VERIFIED source: arXiv 2510.05376; StarkWare Arithmetization I; Winterfell] |
| boundary/assertion constraints fix cells to constants (first/last row) | [VERIFIED source: ethSTARK summary; Winterfell Assertion] |
| LDE lifts the trace to a larger subgroup of order `n = blowup·T` | [VERIFIED source: Winterfell blowup; standard FRI/STARK] |
| ethSTARK PDF (2021/582) origin-blocked (403) this session; primary-PDF definitions confirmed via concurring secondary sources | [noted honestly] |
| periodic/preprocessed columns exist (period `ρ` schedules) | [VERIFIED source: Plonky3/SP1 preprocessed traces] |
| lookup/permutation = running accumulator + global boundary `acc=0` (LogUp) | [VERIFIED source: ePrint 2022/1530] |
| AIR = translation-invariant local constraint system on `⟨g⟩`; time = mult by `g` | [EXACT] |
| nested-crystal statement (`⟨g⟩ ⊂ μ_n`, index = 1/rate) | [EXACT, source-verified] |
| bare AIR is a **1D time crystal + `w`-register motif**, not a 2D spacetime crystal | [EXACT correction to `physical_zkvm_crystals.md` §1] |
| periodic columns = superlattice / enlarged unit cell | [EXACT] |
| dilation (G3) ≅ time-translation on the trace; clock-rescaling = Galois = breaks locality/window | [EXACT for the group action] |
| "G3 classifies AIR symmetries" | [SUGGESTIVE — overreach; drop] |
| fold/decimation-step (G4) = decimation-in-time = FRI fold `x↦x²`, one map | [EXACT]; "RG as process" [EXPOSITORY, per G4] |
| cheating step = defect; soundness = defect detection | [SUGGESTIVE, collides with canon *defect*; demote to App. B with disambiguation] |

*Primary references (for the paper's `.bib`, paper-writer's call): ethSTARK, ePrint 2021/582
(Ben-Sasson et al.); the original STARK/APR-ALI paper, ePrint 2018/046 (Ben-Sasson–Bentov–Horesh–
Riabzev); LogUp, ePrint 2022/1530 (Haböck). No files outside `notes/` touched; no experiments run.*

---

## 7. CORRECTION — "time crystal" is a MISNOMER; the object is a TEMPORAL LATTICE

*Appended 2026-07-22 (physics-audit agent, same branch). Full audit: `time_crystal_direction.md`.
This section supersedes the label "time crystal" / "spacetime crystal" everywhere above. It does NOT
retract any EXACT statement — only the physics term of art.*

**The error.** This note demoted "2D spacetime crystal" to "**1D time crystal** + `w`-register motif"
(§0, §1, §2, §6) and treated that as the crystallographically precise form. The word **"time
crystal,"** however, is a physics term of art with an exact meaning that is the **opposite** of what
the AIR has:

- A **(discrete) time crystal** is *defined* by the **spontaneous BREAKING** of (discrete) time-
  translation symmetry — a driven many-body state that responds at a period **longer** than the drive
  (subharmonic / period-doubling), stabilized by MBL or prethermalization, rigid to perturbation.
  [VERIFIED source: Wilczek, PRL 109 160401 (2012) = the ground-state SSB proposal; Watanabe–Oshikawa,
  PRL 114 251603 (2015) = *Absence of Quantum Time Crystals*, the equilibrium no-go; the Floquet DTC
  reviews (Else/Khemani/Yao); realized Google Sycamore, Nature 30 Nov 2021, and Randall et al.,
  Science 2021.]
- The **AIR trace** has the **opposite** property: the transition rule is **uniform** — the *same*
  transition polynomial at every clock cycle (fact (d) above) — which **is** discrete time-translation
  symmetry, **unbroken**. The lattice `⟨g⟩` is imposed by construction (the clock is discrete a
  priori); nothing spontaneously breaks anything. A structure that HAS a symmetry is not a crystal
  that BREAKS it.

So "AIR = time crystal" is not an overstatement of degree — it is an **inversion**. If anything, the
AIR is the analogue of the **Floquet drive** (the symmetric substrate on which a DTC could form), not
of the symmetry-broken crystal. [MISNOMER.]

**The corrected label.** The AIR domain `⟨g⟩` is a **temporal lattice** — a one-dimensional arithmetic
lattice whose coordinate is the clock. Equivalently, inside this paper's own canon (where "crystal" =
"an arithmetic lattice on the circle," an *imposed* periodic structure, not an SSB claim —
`general_crystal_theorems_G1-G4.md` §0), it is **"the trace crystal, oriented along the time axis."**
Both are correct; **never** "time crystal" or "spacetime crystal." The nested-crystal statement of §2
is unaffected: *the trace crystal `⟨g⟩` (order `T`, a temporal lattice) nested inside the code crystal
`μ_n` (order `n`) at index `1/rate`* — verbatim, minus the two words.

**Two consequences for the ledgers above:**

- §2 dictionary, final rows: "the whole trace as a spacetime crystal → 1D time crystal + motif" is
  **replaced** by "→ **temporal lattice** (trace crystal on the time axis); NOT a physics time
  crystal." §6 ledger row "bare AIR is a **1D time crystal + motif**" → "bare AIR is a **temporal
  lattice** (trace crystal, time axis) + `w`-register motif; the 'time crystal' label is a
  **[MISNOMER]** — the AIR *has* the time-translation symmetry a DTC *breaks*."
- The FOLD is **not** the rescue either. One might hope the fold's period-doubling (`n → n/2`) is the
  DTC-like object, since period-doubling is the DTC signature. It is a **pun**: the fold doubles a
  **lattice constant** under a **symmetry-preserving** coarse-graining (decimation-in-time, exactly as
  §4 already frames it), whereas DTC period-doubling doubles a **dynamical response period** under
  **symmetry-breaking**. Opposite symmetry status, opposite direction (coarsen vs add a slower mode),
  different sense of "period." §4's stamping of the fold as decimation-in-time (EXACT) / RG-as-process
  (EXPOSITORY) was already correct and made no DTC claim; this note only forecloses the leap. See
  `time_crystal_direction.md` §3.

**What is admissible for the paper.** All EXACT content survives (temporal lattice; uniform transition
= discrete time-translation symmetry; nested `⟨g⟩ ⊂ μ_n`; fold = decimation-in-time). The DTC connection
is a **NAME, not a mechanism** — no MBL / prethermal / subharmonic-rigidity physics transfers (no drive,
no heating, no SSB in the AIR/FRI setting). The only admissible DTC appearance is the one already
correctly scoped in `physical_machine_engineering.md`: a DTC as an *illustration of the clock
constraint's rigidity* in a museum demonstrator, explicitly tagged [ANALOGY], never as the machine's
object or mechanism. Disambiguation sentence for the paper: see `time_crystal_direction.md` §5.
