# A two-axis theory of quantum physics on the code crystal — PROPOSAL

**Status: PROPOSAL, unadjudicated.** Nothing here is banked as a claim. Every line
carries a status tag; the tags are the point. Written 2026-08-01.

The organising discovery is `FOLD.IS.CLASSICAL.INDIVISIBILITY.IS.METAPLECTIC.AND.THE.OBSTRUCTION.IS.RANK`
[DERIV]: **the fold is a divisible, hence classical, stochastic process, and all
quantum content is angular.** The corpus had been calling the fold "the dynamics",
and that single conflation is why measurement, decoherence, and collapse looked
unanswerable — they were being asked of the wrong axis.

This note asks what theory you get if you take the split as a *founding axiom*
rather than a discovery.

---

## I. The one structural principle

> **Axis separation.** The radial direction carries *dynamics* and is classical.
> The angular direction carries *observables* and is quantum. Nothing crosses
> shells except by folding.

The last sentence is `DEEP.md`'s own banked wording ("Galois action = SPACELIKE,
fold = TIMELIKE"). What is new is the middle clause — that the timelike axis is
*classical* — and that it is promoted from observation to axiom.

| | **radial** | **angular** |
|---|---|---|
| object | the fold `T`, the `v₂` filtration, the tower | characters, Galois `(ℤ/n)ˣ`, metaplectic |
| acts | *between* levels, `ℂ[μ_n] → ℂ[μ_{n/2}]` | *within* a level |
| role | time, entropy, the arrow | observables, phase, interference |
| character | **phase-free**, dissipative, **divisible** | quantum, unitary, **indivisible** |
| fixes the crystal? | yes, for any `D·B = n` | only at `D = B = √n` |

**Read this table with two corrections** [both 2026-08-01]. (i) The radial row says
*phase-free*, **not** "classical": the fold is a bounded operator between complex
inner-product spaces and §IV.1's theorem is an `ℓ²` bound about it, so the radial axis
is not Hilbert-space-free. What is true is that its matrix is real and non-negative in
the natural basis, so `Θ` is recoverable from `|Θ|²`. The headline is therefore *all
**phase** content is angular*. (ii) These are **not two independent axes**. There is one
Hilbert space per level; the angular operators act within a level and the radial one maps
between levels. The object is a **tower of Hilbert spaces with contractions**, each
carrying a unitary representation — the UHF/AF shape — and the two directions form a
*semidirect* product (`fold ∘ (×u) = (×u²) ∘ fold`), not a product. A two-column table
overstates the separation.

---

## II. Primitives and axioms

Deliberately thin. The base is *two integers*.

**Primitives.**
- **P1.** A finite cyclic group `μ_n`, `n = 2^v`. (The boundary of the tree; the
  leaves.) [banked setup]
- **P2.** A field `F` with `μ_n ⊆ F*` — either `𝔽_p` with `p ≡ 1 mod n`, or `ℂ`.
  [banked setup]
- A **state** is a function `μ_n → F`; a configuration is a subset (its indicator).

**Axioms.**
- **A1** (axis separation) — §I. **This is the only new axiom.**
- **A2** (dynamics) — time evolution is the fold `T`, one step down the `v₂`
  filtration. There is exactly one dynamics, it is **not unitary**, and its
  consistency condition is one-sided norm non-increase, not unitarity.
  [`FOLD.CONTRACTION.IS.QUANTUM.COMPLETENESS…`, THM in Lean]
- **A3** (observables) — an observable is a **band**: a finite set of characters.
  Measurement is Fourier restriction to the band; the record is the syndrome.
  [`MEASUREMENT.IS.BAND.RESTRICTION…`, DERIV]
- **A4** (budget) — an observer's band has size `q ≪ n`.
  [R128 B2's "budget-limited probe", banked]

No continuous parameter appears. The whole family is fixed by `(v, log₂ p)`
[`NINE.ARGUMENTS…`, DERIV].

---

## III. What is derived rather than assumed

This is the case for the theory. Each item is something textbook QM *postulates*.

| Postulate in QM | Here | Status |
|---|---|---|
| Hilbert space, its dimension | forced: from the clock–shift relations alone, exactly one irrep, dimension exactly `n` | **THM**, Lean (`StoneVonNeumann`) |
| observables form an algebra | forced: commutant `= ℂ·1`, so the algebra is all of `M_n(ℂ)` — simple, unique trace, no superselection | **THM** (Schur) + DERIV (double commutant, unformalized) |
| uncertainty relation | derived, and **sharp**: `\|supp f\|·\|supp f̂\| ≥ n`, attained exactly by blocks | **THM**, Lean, field-agnostic (`SelfDual`) |
| interference | derived and **exact**: subgroup power sums vanish identically — stronger than archimedean, which only cancels approximately | **THM** (`psum_block_eq_zero`) |
| arrow of time | derived, algebraically: `T*T ≠ TT*` gives a direction with no ensemble, no coarse-graining, no environment | **THM** (B1) |
| the second law *and* least action | one statement: the norm defect **is** a discrete Dirichlet energy, so the arrow is gradient descent and the crystal is its minimiser | **THM**, Lean (`l2Sq_defect_eq_odd_energy`) |
| ~~the Born rule~~ **the unique *tracial* state is uniform** | **THM** for the conditional (`UniqueTrace`, Lean, field-agnostic) — **but this is NOT a derivation of Born**: `M_n(ℂ)` has an `n²−1`-dimensional simplex of states and traciality forces `ρ = I/n` by itself, so the assumption is most of the conclusion. Corrected on audit. |
| a preferred basis | the character basis, because it diagonalises the Galois action — a *symmetry* mechanism, **not** einselection | DERIV |
| quantum ≠ classical | the metaplectic layer is **indivisible** with a rank obstruction at `(ŜT)³`; the fold is divisible | DERIV |

Also derived: the metaplectic anomaly is the **Weil index** `ζ₈`, `n`-independent,
with `(ŜT)²⁴ = I` the eta/theta 24 [DERIV]; and `√2 = ζ₈ + ζ₈⁻¹` is simultaneously
the fold's operator norm, the Born normalisation, and B5's dichotomy-breaking
irrational — one root of unity doing four jobs [DERIV].

---

## IV. The four distinctive claims

Where this differs from textbook QM in substance, not vocabulary.

### 1. Unitarity is not fundamental. It is what happens on the crystal.

The strongest idea here, and nearly proved. `foldT_l2Sq_eq_iff_mem_depthSector_one`
[**THM**, Lean] says the fold is norm-preserving **exactly** on radial depth `≥ 1`,
and `l2Sq_pullback` [**THM**, Lean] says depth `k` gives exactly `k` lossless folds.
So:

> **Unitary evolution is evolution restricted to the crystal.** Off it, evolution is
> strictly contracting, at a rate equal to the Dirichlet energy of the slope.

This is not vacuous, because it says *when* unitarity fails and *by how much*.
"Why is the world unitary?" becomes "because it is crystalline, and unitarity holds
exactly there" — with a computable failure mode rather than an appeal.

**Fence** [DERIV, this session]: crystallinity is **scale-relative**. Depth `k` buys
exactly `k` lossless folds and no more; past its own depth the crystal is generic and
dissipates like anything else.

### 2. Probability is not a postulate; it is what passing to `ℂ` costs.

Two tiers, and the boundary is the analysis quarantine
[`CHAR.P.CIRCLE.GIVES.INTERFERENCE.WITHOUT.INTENSITY…`, DERIV]:

- **char `p`**: superposition, exact interference, phase, frequency, and a sharp
  uncertainty relation — with **no probability at all**, because `|·|²` needs an
  *ordered* field and `𝔽_p` has none.
- **`ℂ`**: intensities exist, and the state is then *forced* — unique trace on UHF.

So the Born rule is a consequence of wanting intensities, not an axiom. And
interference is the more primitive phenomenon: it survives where probability cannot.

### 3. Measurement and time evolution are the two legs of one factorization.

`D·B = n` splits the tower. The band exhausts the `D`-leg in `log₂D` folds; the
remaining `log₂B` folds are the `B`-leg [DERIV, this session, exact at four
parameter sets]. Along the way, **measurement resolution halves per fold** — one bit
of information about the initial state per tick, the epistemic counterpart of B1.

And the crystal is the **dark state** of a band measurement — zero syndrome, by
admissibility [reading of `Ew_block_eq_zero`]. With `crystal_eq_stationary` that is
a two-axis characterisation: *radially the fixed point, angularly invisible* —
dynamically inert and epistemically dark, both within its depth.

### 4. The classical/quantum boundary is an axis, not a scale.

No decoherence is needed and none is available: R106 killed "powder = decoherence"
on three counts, and the einselection mechanism was **unsourced**. Under A1 that is
the expected outcome — classicality is not emergent from environment coupling,
it *is* the radial axis, and always was. This is a genuinely different stance from
decoherence programmes, and it retroactively explains why every decoherence hunt in
this corpus failed.

---

## V. What the theory forbids, structurally

Not gaps in effort — each follows from something proved.

| Absent | Because |
|---|---|
| entanglement | crystal is Lagrangian ⟹ `N(S) = S` ⟹ **zero logical operators** ⟹ one stabilizer state, no tensor factorization |
| density-matrix freedom | the trace is **unique**; the state is determined, not underdetermined |
| exchange statistics | no `S_B`-representation off the crystal; configurations are `Finset`-valued (subsets, not multisets) hence entirely antisymmetric |
| Bohmian trajectories | `v = ∇S/m` needs a phase gradient; totally disconnected ⟹ no gradient |
| the measurement problem | one evolution, so the paradox is **not statable** |
| horizon as a locus | killed twice; survives only as an information-**capacity** surface |

---

## VI. Honest assessment

**The decisive weakness — RESTATED, because the first version was false.** It is *not*
that there are no interactions: `INTERACTION.EXISTS.AND.IS.INTERFERENCE…` [**THM**,
Lean] shows the energy is **not** additive on disjoint unions, the defect is exactly the
interference cross term, and it is nonzero (witness `interaction 1 {1} {-1} = -2`). What
is true is that it vanishes *exactly on the dark configurations*, so "the crystal has
matter and no interactions" is right about the **crystal** and wrong about the model.

The real weakness is sharper: **interaction energy without interaction dynamics.** The
cross term exists but cannot act, because the dynamics is the fold and the fold is fixed
by the domain's arithmetic rather than *generated* by `H` — there is no `exp(-iHt)` and
no time parameter for one. So the binding constraint is the absence of any **map from
energies to evolutions**. That is still fatal for describing anything with parts, and
still the first thing an honest reader will say; but the earlier phrasing was false and
this one is not. (That absence is an observation about what the theory contains, not a
theorem — it is not formalized and probably cannot be.)

**The token claim is dead.** Every empirical row audited to zero: flatness 0 bits,
holography a units convention, deployment not an independent sample. H1 is
*falsified* by published data (Pizzi–Knolle–Nunnenkamp 2021); H1′ is the repair. So
this is a theory of a **class of mathematical objects**, not a claim about our
universe, and it should be presented that way.

**What it genuinely has.** A very thin base (two integers, one new axiom) from which
an unusual amount is *derived* rather than postulated — dimension, algebra,
uncertainty, interference, the arrow, least action, and (conjecturally) the Born
rule. And a sharp, novel stance on unitarity.

**Mortality warning.** This program's physics interpretations have historically had
roughly a 70% mortality rate on audit ([VOCAB], [PUN], [KILLED as decorative],
"true and empty", [NUMEROLOGY], 5-of-7, 2-of-6). Expect several rows of §III–IV to
die. The survivors have always been statements about *one operator or one group*,
provable in isolation; the casualties have always been statements about
correspondence to the world.

---

## VII. What would move it

Ranked by (would-settle-something) × (reachable):

1. ~~**Formalize the Born derivation.**~~ **DONE at the finite level**
   (`UniqueTrace.tracial_state_unique`, THM, field-agnostic). Remaining: the
   double-commutant step for an end-to-end result, and UHF theory — absent from
   mathlib — for tower-stability.
2. ~~**Interactions, or a proof that there are none.**~~ **DONE, and it went the other
   way**: interactions exist and vanish exactly on the crystal (THM). The live question
   is the sharper one — is there *any* map from energies to evolutions? If not, that
   should become a theorem rather than an observation.
3. **Vacuum uniqueness at char `p`** — `harith`, and provably needing an archimedean
   input [R44]. The theory's one genuinely open mathematical problem.
4. **A gas witness.** Every reachable parameter gives crystal-only dark states, in
   both characteristics. Either exhibit an unstructured dark state or prove none
   exists; this is `harith` from the measurement side.
5. **Resolve the unitarity fence.** Since crystallinity is scale-relative, "the world
   is unitary because it is crystalline" needs a depth budget. What sets it?

---

*Vocabulary check per `map_680.md`: this note introduces no new names. "Radial",
"angular", "band", "crystal", "fold", "shell", "dark state" are all banked terms;
"axis separation" is a label for a banked sentence, not a new object.*

---

## VIII. Space is intrinsic to the crystal — and it is `μ_B`

Added 2026-08-01. Banked as `INTRINSIC.SPACE.IS.MU.B.AND.THE.RECURSION.TERMINATES`
[DERIV]; the identification is a proposal, its two consistency conditions are verified.

A crystal is `μ_D`-periodic, so intrinsically it is not a configuration *in* `μ_n` but a
function on `μ_n / μ_D ≅ μ_B`, `B = n/D`, with the ultrametric of depth `log₂B`. **That
is the crystal's own space, and the `log₂B` folds acting on it are its own time.** At the
prize: `B = 128` points, depth 7 — the same 7 §IV.3's follow-up called the leftover
`B`-leg, which under this reading is not leftover but *is* intrinsic spacetime.

**`D·B = n` now has three readings**: symplectic isotropy [banked], the uncertainty
relation `|supp|·|supp 𝓕| = n` [**THM**], and *observer budget × intrinsic space size*.
Since `D = d0(q)`, the third gives `B = n/d0(q)` — **the more you can measure, the less
space there is**, product pinned at `n`. An uncertainty relation between *observation and
extent*.

**Check 1, self-consistency: passes.** Iterating B7 gives
`p_{Dr}(crystal on μ_n) = D·p_r(blocks on μ_B)`, verified at five `(n,D)` and provable in
one line. Corollary: intrinsic row `r` pulls back to row `D·r > q`, so **every intrinsic
row lies outside the original band** — information about the crystal necessarily lives
where the band cannot see it, exactly as "the crystal is the dark state" requires.

**Check 2, recursion: terminates.** The block-set is itself crystalline for exactly
`2^(B/2)` of `2^B` block-sets — fraction `2^(-B/2)`, at the prize `2^(-64)`. So
**self-similar-all-the-way-down is false; the structure is one level deep.** The
crystallinity is consumed by the quotient, since the image of a union of `j` cosets of
`μ_D` is an *arbitrary* `j`-subset of `μ_B`.

**Limits.** Intrinsic space inherits `SPATIALITY.IS.DIRICHLET`'s verdict — no order, no
angle, totally disconnected — so it is a tree boundary and **can never be a manifold**.
And 128 points with 7 ticks is not a cosmology; it is survivable only because the token
claim is already dead.
