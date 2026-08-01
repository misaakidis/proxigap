# HANDOFF — the quantum/physics layer, session of 2026-08-01

Scoped to the **physics layer**, not the prize. `Proxigap/Domain/HANDOFF.md` remains
the program-level handoff (the problem, the object, the target) and nothing here
supersedes it. **BIT-GAIN ON `harith`: ZERO.** Not one result below moves the prize.

Sixteen commits, `8ffc66f` … `8bf0078`. Full build 3705 jobs green throughout; ledger
477 claims, lint clean; analysis-quarantine lint clean.

---

## 1. The picture

*Written at the end of the session, from context, as a single connected account rather
than a list of results. Every load-bearing sentence here has a ledger claim or a
`.lean` theorem behind it; the fences are in §§2, 5, 6, and where this section and those
disagree, those win.*

### The object

There is one object. It is a finite Heisenberg pair over `ℤ/n` with `n = 2^v` — a clock
`A` and a shift `B` with `AB = ζBA` — together with the `2`-adic valuation on the index
set. Everything else in the physics layer is a statement about *that*, in one of two
directions.

Nothing is a manifold. Nothing is continuous. The topology is ultrametric: the index set
is the boundary of a binary tree (the Bruhat–Tits tree `𝒯₂` at `p = 2`), totally
disconnected, no order, no angles. This is not an approximation to a smooth thing — it is
the thing, and several would-be physicalities fail precisely because there is no
manifold to host them.

### Two directions, one tower

**Radially** (the fold `T`, the `v₂` filtration, `DepthSector k`) the structure is a
tower of Hilbert spaces with contractions between levels, not a single space. `T*T =
2·P_even`, `TT* = 2·I`; normalized, `S = T/√2` is a **co-isometry**, `SS* = 1 ≠ S*S`. The
matrix of the radial dynamics is real and non-negative in the natural basis, so this
direction is **phase-free**. Its induced stochastic process is *divisible* (`Θ =
pullback/√2`), which by Barandes's criterion makes it classical. Depth is time; the
filtration is the arrow.

**Angularly** (characters, the Fourier/Galois structure, the metaplectic
representation) lives all the phase. Interference, uncertainty and the `ζ₈` anomaly are
here. This direction is **indivisible**, and the obstruction is not the usual
negativity-of-quasi-probabilities argument but something stronger and exactly
locatable: a **rank obstruction at `(ŜT)³`** — `Γ(1←0)` has rank `1`, `Γ(3←0)` has rank
`n`, so no intermediate-time factorization exists at all. That is the same place the
Weil index sits.

The two directions do not commute and do not form a product. They form a **semidirect**
one: `fold ∘ (×u) = (×u²) ∘ fold`. Squaring the angle each time you halve the radius is
the whole content of the coupling, and it is why the "two axes" slogan was wrong and the
"one Hilbert space per level, with contractions" description is right.

### What is forced rather than assumed

The strongest results are the ones that make a postulate into a theorem.

* **Uniqueness of the representation.** Stone–von Neumann plus Schur (`commutant_scalar`,
  the commutant of an irreducible clock–shift pair is `ℂ·1`) — unique up to a *unique*
  isomorphism. There is no choice of quantization.
* **The Born rule, conditionally.** The unique **tracial** state on `M_n(F)` is
  `trace/n` (`UniqueTrace.lean`, field-agnostic). Given that the observable algebra is
  all of `M_n`, uniform amplitudes are forced. **The conditional matters**: traciality is
  a real assumption doing most of the work, and the double commutant step is still not
  formalized. See §2.
* **Uncertainty, attained and analysis-free.** `|supp| · |supp 𝓕| = n` **exactly**
  (`SelfDual.lean`) — the Donoho–Stark bound, met with equality, over any field, with no
  inequality and no limit anywhere in the proof. Self-duality is `⟺ d² = n`.
* **The root is the constants.** Only the trivial character `χ₀` reaches depth `v`
  (`FoldNetwork.lean §4`). The singularity of the tower is not a mysterious locus; it is
  the constant function, and "root ≡ singularity" is a corollary.

Note what these have in common: each is a statement about *one operator or one group*.
That is the class of claim that survived this session. Claims about *correspondence*
between our structure and a named physical theory mostly did not.

### The crystal

The crystal is the `μ_D`-periodic configuration, and it is the model's **dark state**: it
vanishes on every band row `1..q`, so the observer cannot see it. Three readings of one
identity `D·B = n`:

* symplectic — isotropy of the Lagrangian `L = ⟨(B,0),(0,D)⟩`;
* uncertainty — `|supp| · |supp 𝓕| = n`;
* spatial — observer budget × size of intrinsic space.

Read spatially, **space is intrinsic**: a `μ_D`-periodic thing is really a function on
the quotient `μ_n/μ_D ≅ μ_B`, carrying the ultrametric of depth `log₂ B`. The more you
can measure, the less space there is, product pinned at `n`. And the recursion
**terminates** — only `2^(B/2)` of `2^B` block-sets are themselves crystalline
(`2^(−64)` at the prize). One level deep, not fractal, not self-similar all the way
down.

The crystal is also **universal**: it is a class of objects with many configurations, and
the excitations of a given configuration are what one would call its matter and fields.
That is the honest form of the "we are the model" claim — a statement about a class, not
a cosmology.

### Time, and why unitarity is not fundamental here

Time is depth. One tick is one fold, and the fold is a co-isometry, not a unitary:
`SS* = 1` but `S*S ≠ 1`. Information is *lost going in*, exactly and quantifiably — the
defect `2‖f‖² − ‖Tf‖²` **is** a Dirichlet energy `Σ|f(y) − f(−y)|²`, and it vanishes iff
the state already has depth ≥ 1 (`univ/Completeness.lean`). So evolution preserves norm
precisely on the deep states and strictly contracts everything else.

Light cones are balls; the causal order *is* the divisibility order; the maximal
propagation rate is one shell per tick. There is no separate metric to derive — the
ultrametric is the metric.

The uncomfortable consequence is recorded rather than resolved: this is a
probability-*loss* structure, which collides head-on with the Page-curve reading of
unitarity. §6 keeps that collision open on purpose; it is a judgement call, not a
computation.

### Measurement

Measurement is **band restriction**: an observer with budget `q` sees rows `1..q` and
nothing else. This is not an interpretation bolted on; it is the only notion of partial
access the object has.

Resolution halves per fold. At the prize the band goes blind at fold 13, which
reproduces "radical deficit exactly 1" — the same number arrived at from the coding
side. That coincidence is the single best piece of evidence that the measurement story
and the prize structure are about the same object.

Dark ⟹ support ≥ `d₀(q) > q`: to be invisible you must fill a whole block. Anything more
localized than a block *must* show up in the band. Invisibility costs spread — which is
the uncertainty theorem again, wearing its physical clothes.

### Geometry, coding, holography

Holography here is not an analogy imported from gravity; it is what coding theory does.
A code is bulk data determined by boundary syndromes, and the horizon is **information
capacity** — the budget `q`, the band width. As a *locus*, a place in the space, the
horizon is dead: banked and not revivable. As capacity it is load-bearing throughout.

On Ricci flow: same shape, different mechanism. We are the flow's **fixed point**
(constant curvature), and on Perelman's technical heart — no-local-collapsing — we are
the **opposite** case, since our tower collapses completely by design. One row transfers
(monotone functional ⟹ no nontrivial periodic orbits), cheap on our side and deep on
his.

### Matter, mass, spin

**Mass is the energetic price of localization.** A spread state is dark and free; a
localized state is bright and costs energy. Exactly: `H({x}) = q` for every single point.
Complements have equal energy (`E_w(M^c) = −E_w(M)`), so a particle/antiparticle pair of
equal mass comes for free.

But the twist is the interesting half. At *small* `q/n` — and the prize sits at
`q/n ≈ 2^−8`, deep in that regime — the minimum-energy non-dark configuration is **not a
point**. It is an extended near-dark configuration: **the gas is lighter than any
particle**, by a factor of 18 already at `n = 16, q = 2`. Whether `GAP(n,q)` stays
bounded below as `n` grows at fixed `q/n` is open, and it is a `harith`-*shaped* question
that is explicitly **not** identified with `harith`, still less with Yang–Mills.

Two things are currently called "mass" — `m_ℓ = 2^ℓ` (ramification depth, a property of a
*mode*) and `H(M) = Σ|p_r(M)|²` (a property of a *configuration*, resting on a
Hamiltonian that is **defined, not derived**). Unreconciled. Always say **band-energy
mass** for the second, never bare mass. See §6.

Spin, entanglement and wormholes belong to the angular direction, on its Hilbert space —
that is where the phase is, so that is the only place they could live. This is the least
settled part of the picture and should be read as orientation, not result.

### What is structurally absent

Not "unproven" — *absent*, with reasons:

* **No entanglement** in the usual sense: Lagrangian ⟹ zero logical operators. There is
  nothing to entangle.
* **No exchange statistics**, hence no fermion/boson distinction from within.
* **No einselection** — no environment, nothing to decohere against.
* **No gas witness** at any reachable parameter, in char 0 (forced by `Crystal.lean`) or
  char `p`. Read this as absence of evidence, not evidence of absence.
* **No map from energies to evolutions.** This is the theory's binding constraint and
  the sharpest open question in it: `H` is a defined functional, and until something
  carries it to a generator, "Hamiltonian" is a name.

In characteristic `p` the picture is cleaner in one specific way: interference is exact
and uncertainty is sharp *without any squaring*. Probability, not interference, is what
needs an ordered field. That is a real structural insight about what the Born square is
for.

### The shape of the whole thing

A binary tree, folding inward one level per tick. The radial direction is classical,
contractive, phase-free, and is time. The angular direction carries all the phase and is
irreducibly indivisible, with the obstruction pinned at `(ŜT)³` where the Weil index
lives. The crystal is what the observer cannot see, and its size and the observer's
budget multiply to `n`. Measurement is looking at the first `q` rows. Mass is what
localization costs. Space is the quotient by the invisible part. There is one
representation, one state, and one level of recursion.

**And none of it moves `harith`. BIT-GAIN: ZERO.** The physics layer is a dictionary
whose entries are individually checkable and whose interpretive glue has a historical
survival rate near 30% (§8). Read it as such.

---

## 2. Read this next: what got corrected

More was corrected than added, and **two of the corrections reversed the corpus's own
prior corrections**. If you read nothing else, read this.

* **`ST.WEIL.CENTRAL.MEASURED`'s statement was right all along.** It said "τ primitive
  2n-th root … `(S·T_quad)³ = c·I`". The `Metaplectic.lean` 468357a formalizer audit
  "corrected" that to the parity form — but the harness's code used `ζ_n^{j²} = τ^{2j²}`,
  the **square** of the Weil phase. With that operator the cube is proportional to
  **nothing** (not `I`, not `J`, not `S²`), so the audit corrected a correct statement to
  match incorrect code. *A citation is not an audit* (R108's own lesson) applies to
  formalizer audits too.
* **`SEVEN.PHENOMENA`'s B1 parenthetical has the two products swapped.** It reads
  "co-isometry (`T*T = 1 ≠ TT*`)". Canonical R35 is `T*T = 2·P_even`, `TT* = 2·I`; for
  `S = T/√2` the correct pair is `SS* = 1 ≠ S*S`. B1's conclusion is unaffected, but the
  `√2` is **not** cosmetic — it decides both the Hofmann–Schneider criterion and the Born
  normalization. Fenced on the note; **the statement itself is still wrong** and wants
  fixing.
* **My own Born claim overclaimed by `n²−1` dimensions.** "No freedom left in the state"
  is false: `M_n(ℂ)` has an `n²−1`-dimensional simplex of states and only the *tracial*
  one is unique. Worse, traciality forces `ρ = I/n` by itself, so the assumption is most
  of the conclusion. Corrected to the conditional; the Lean theorem was always fine.
* **"The radial axis is classical" was the wrong slogan** — the fold is an operator
  between complex inner-product spaces and I proved an `ℓ²` bound about it. Correct form:
  **the radial dynamics is phase-free**, its matrix being real and non-negative in the
  natural basis. And the "two axes" picture is the wrong shape: it is **one Hilbert space
  per level**, a tower with contractions, the two directions forming a *semidirect*
  product (`fold ∘ (×u) = (×u²) ∘ fold`).
* **Two of my claims needed reconciling against R122's binding stopping line** — see §6.

**The pattern, and the thing to carry forward:** four separate instances in one session
of *prose overreach on top of correct mathematics*. Every Lean theorem stated below held
up; several of the sentences wrapped around them did not. All four were caught the same
way — **by pulling the ledger claim verbatim instead of trusting a summary of it**,
including summaries I had written an hour earlier.

---

## 3. New Lean, all sorry-free, standard axioms, no `native_decide`

| file | content |
|---|---|
| `Domain/StoneVonNeumann.lean` (+`commutant_scalar`) | **Schur**: the commutant of an irreducible clock–shift pair is `ℂ·1`. Completes SvN — unique up to a *unique* isomorphism. Also corrects a **misfiling**: the header had deferred Schur to `Commutant.lean`, which is a *different* commutant (configuration self-maps, a groupoid). |
| `Domain/SelfDual.lean` | **strongest thing here, and field-agnostic.** `p_r(μ_d) = d` for `d ∣ r` (the missing half of `Vanishing`); `\|supp\|·\|supp 𝓕\| = n` **exactly** — the Donoho–Stark bound *attained*, with no analysis at all; and self-duality `⟺ d² = n`. |
| `Domain/UniqueTrace.lean` | the unique **tracial** state on `M_n(F)` is `trace/n`. Field-agnostic. See §2 for what it does *not* say. |
| `Domain/PAdicChar.lean` | §1.1 of Blanco Cabanillas (TFG, UB 2022): the additive character of `ℚ_p`, trivial exactly on `ℤ_p`. |
| `Domain/Symplectic.lean` | §1.2 of the same: Lagrangian subspaces, Prop 1.17 all five parts, even-dimensionality. |
| `univ/Completeness.lean` | the metric statement `FoldNetwork` defers: `‖Tf‖² ≤ 2‖f‖²`, equality **iff** depth ≥ 1; the defect **is** a Dirichlet energy; the iterated form via `pullback`. |
| `univ/Hamiltonian.lean` (+§3) | `H(A⊔B) = H(A)+H(B)+interaction`, nonzero witness, and vanishing on dark configurations. |
| `Domain/FoldNetwork.lean` (+§4) | **the root is the constants**; only `χ₀` reaches depth `v`. |

Thirteen claims banked, 6 THM / 7 DERIV. IDs in the commits.

---

## 4. The one organising idea, stated correctly

> **All *phase* content is angular.** The radial direction (fold, `v₂` filtration) carries
> time, entropy and the arrow, and is *phase-free* — its induced stochastic process is
> divisible, hence classical by Barandes's criterion. The angular direction (characters,
> Galois, metaplectic) carries phase, interference and uncertainty, and is **indivisible**,
> with a **rank obstruction at `(ŜT)³`** — exactly where the Weil index lives.

The corpus had been calling the fold "the dynamics"; that object is phase-free, which is
why measurement and decoherence looked unanswerable — they were being asked of the wrong
direction. Caveats in §2 (it is a tower, not a product; semidirect, not direct).

---

## 5. What is proved dead or structurally absent — do not re-attempt

* **Ricci flow / Perelman.** Assessed and recorded on `RIEMANN.WE.ARE.THE.MODEL`'s note.
  Same shape, different mechanism. We are the flow's **fixed point** (constant curvature
  — the claim's own "we are the model" applied to flows), and on his technical heart
  (no-local-collapsing) we are the **opposite case**: our tower collapses completely by
  design. One row fires — monotone functional ⟹ no nontrivial periodic orbits — cheap
  on our side, deep on his.
* **The theta multiplier.** My conjecture that the metaplectic anomaly is a theta
  multiplier is **withdrawn**. The self-dual coset *is* a Fourier eigenvector, but with
  eigenvalue **1**, not `ζ₈`, and the quadratic twist is not an eigenvector at all.
* **Self-similarity.** The recursion **terminates**: only `2^(B/2)` of `2^B` block-sets are
  themselves crystalline, i.e. `2^(−64)` at the prize. One level deep, not fractal.
* **Gas witnesses.** Every reachable parameter gives crystal-only dark states, in char 0
  *and* char p. In char 0 this is forced by `Crystal.lean`. Don't read the absence as
  evidence either way.
* Standing and unaffected: no entanglement (Lagrangian ⟹ zero logical operators), no
  exchange statistics, no einselection, horizon dead as a locus (alive as *capacity*).

---

## 6. Two collisions left open on purpose

* **Hofmann–Schneider vs the Page curve.** `univ/Completeness.lean` supplies a
  probability-*loss* criterion; `notes/black_holes_in_our_research.md` fences "no
  information-LOSS reading. The modern lesson is unitarity (Page curve)." One must give.
  I recorded it across five commits rather than quietly picking a side — **this is a
  judgement call for the user, not the reasoner.**
* **Two things now called "mass."** Banked R50.3: `m_ℓ = 2^ℓ`, ramification depth, a
  property of a *mode*. Mine: `H(M) = Σ|p_r(M)|²`, a property of a *configuration*, resting
  on a Hamiltonian that is **defined, not derived**. Unreconciled and possibly
  unreconcilable. Quote mine as **band-energy mass**, never bare.

---

## 7. Queue, ranked by (would-settle-something) × (reachable)

1. **Double commutant in Lean.** Makes "the algebra is all of `M_n(ℂ)`" machine-checked and
   completes the (now conditional) Born chain. A dimension count. **Named five times this
   session and never attempted** — see §8.
2. **Is there any map from energies to evolutions?** The sharpened form of the theory's
   binding constraint. Currently an *observation*, and observations of absence are exactly
   what this program over-reaches on.
3. **A gas witness**, or a proof none exists. `harith` from the measurement side.
4. **Is `GAP(n,q)` bounded below as `n` grows at fixed `q/n`?** The non-trivial mass-gap
   question; trivially positive at each finite `n`.
5. Cheap and specified: the three `powFibre` lemmas R52.1 asks for (still in no `.lean`
   file); `H({x}) = q` in Lean (one line); wire the quarantine lint into CI (**it caught a
   real omission today only because I ran it by hand**); fix `SEVEN.PHENOMENA`'s statement.
6. `ST.WEIL.CENTRAL.MEASURED`'s **gas-vector** half — the subgroup half resolved into
   self-duality; the quadratic-residue gas vector is untouched.

---

## 8. The habits that mattered

**Pull claims verbatim.** Four prose errors, all caught by `get_claim`, none by memory or
by a subagent's summary. Subagent reports were reliable on *where* things are and
unreliable on *exactly what they say*.

**Attempt the deferred item.** "Root = singularity" was deferred four rounds on my
judgement that it "needs a definition chosen, not a computation run." It was a one-line
corollary of a banked theorem plus a degenerate-fibre observation. The deferral cost more
than the work. Item 1 of §7 has exactly the same smell.

**Expect interpretations to die.** My hit rate on *interpretations* this session ran near
the corpus's historical ~30%; the Lean held at 100%. The survivors were statements about
**one operator or one group**; the casualties were statements about correspondence. That
ratio should be the prior, including for everything in `notes/two_axis_theory.md`, which
was corrected three times in one day and should probably be demoted from "theory" to
"dictionary with fences."

**Three of the four framing errors were caught by the user, not by my own audit.** The
audit found the Born overclaim; the user found the Hilbert-space inconsistency, the
holography-is-coding correction, and the "we do have horizon/radial/geodesics" correction.
Self-audit is necessary and demonstrably not sufficient here.
