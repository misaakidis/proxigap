# A physical companion conjecture: a screw-symmetric crystal has no glass phase

*2026-07-23, physics-literate research agent. Charge: state and GROUND a PHYSICAL companion
conjecture to the arithmetic self-averaging conjecture C1 (HANDOFF §2), with a rigorous
pun-guard fence. C1 says: over the prime disorder `p`, the worst-case list size `Λ_max`
equals the annealed/typical value up to a sparse, classified, bounded exceptional family of
primes ("no glass phase"), and this holds PAST the Johnson radius (internal name: the
"melting curve") where naive list decoding fears exponential blow-up. This note builds the
PARALLEL statement in condensed-matter physics — a natural crystal whose symmetry matches our
domain does not glass under quenched disorder — verifies the physics at source, and fences the
analogy so a coding parameter can never masquerade as a physical one.*

*Companions and axis-distinction: `glass_reading_of_self_averaging.md` (the C1 = "arithmetic is
a fluid not a glass" reading; the melting-curve-as-freezing-threshold picture),
`incomplete_splitting_delineation.md` (the Frobenius/rank-collapse mechanism, `f = ord_n(p)`),
`audit_norm_per_rung_PROMOTED.md` §1 (the condensate / worst-case `Λ_max`),
`glass_self_averaging.md` (a DIFFERENT axis — see the Fence §3.5: that note is the INPUT axis,
crystal-processor vs neural-glass; this note is the PRIME/disorder axis, natural crystals).*

**Tagging legend (every line carries one).**
`[PHYSICS, cited: author year]` = a physics fact verified at source this session.
`[ANALOGY]` = the transfer of a physics fact onto our domain (not itself a physics fact and
not a theorem about `μ_n`). `[CONJECTURE]` = the companion conjecture itself.
`[UNVERIFIED]` = stated but not confirmed; asserted nowhere below as fact.

---

## 0. The conjecture, one line

> **[CONJECTURE / ANALOGY] (screw-crystal no-glass).** A physical crystal whose symmetry
> matches our domain — a one-dimensional cyclic **screw lattice** of cyclic order `2^k`, screw
> pitch `f` (the physical stand-in for the Frobenius order `f = ord_n(p)`), with antipodal
> inversion `−1` — does **not** develop a glass phase under quenched substitutional (dopant)
> disorder. Its extensive free energy self-averages across the entire phase diagram, including
> **past the ordering (freezing) boundary** that is the physical analog of the Johnson radius /
> melting curve, because the crystal symmetry precludes the **frustration** a glass transition
> requires.

This is a companion in the physical domain, **not** a restatement of C1 and **not** evidence
for it. The Fence (§3) is mandatory reading before the conjecture is used anywhere.

---

## 1. The physics, verified at source

Five facts, each with the exact statement, the direction (which side is glassy), and a
citation checked this session. Extractions are from the primary literature and standard
reviews; where a claim rests on a review rather than the original paper it is marked.

### 1.1 Self-averaging: definition, and which observables have it [PHYSICS, cited: Aharony–Harris 1996; Guerra–Toninelli 2002; Pastur–Shcherbina 1991]

- **Definition.** An extensive observable `X_N` is *self-averaging* if its sample-to-sample
  relative fluctuation vanishes in the thermodynamic limit: `R_X = Var(X_N)/E[X_N]^2 → 0`
  (equivalently `Var(X_N/N) → 0` for an intensive density). *Strong* self-averaging is
  `R_X ∼ N^{-1}`, *weak* is `R_X ∼ N^{-a}` (`0<a<1`), *non*-self-averaging is `R_X → const > 0`.
  [PHYSICS, cited: Aharony–Harris, PRL 77, 3700 (1996), "Absence of Self-Averaging and Universal
  Fluctuations in Random Systems near Critical Points" — the paper that fixed the
  strong/weak/non classification.]
- **The free energy self-averages (broadly).** For the Sherrington–Kirkpatrick (SK) mean-field
  spin glass, the free energy per spin converges and is self-averaging: Guerra–Toninelli proved
  existence and almost-sure convergence of the infinite-volume free energy via an interpolation /
  concentration-of-measure argument [PHYSICS, cited: Guerra–Toninelli, Commun. Math. Phys. 230,
  71–79 (2002), "The Thermodynamic Limit in Mean Field Spin Glass Models"]; the quantitative
  concentration `Var(f_N) → 0` (variance of the free energy vanishes) is due to Pastur–Shcherbina
  [PHYSICS, cited: Pastur–Shcherbina, J. Stat. Phys. 62, 1 (1991)]. **Free energy self-averages
  even inside the glass phase.**
- **The order parameter does NOT self-average (in the glass phase) — get the direction right.**
  The object that fails self-averaging is the **overlap distribution** `P(q)` (the
  Parisi order parameter). In a replica-symmetry-broken (glassy) phase, `P(q)` is
  *non-self-averaging*: apart from the two delta peaks at `±q_EA` present in almost every sample,
  the locations and weights of the overlap peaks fluctuate from sample to sample and **do not
  converge** as `N → ∞` [PHYSICS, cited: Mézard–Parisi–Virasoro, *Spin Glass Theory and Beyond*,
  1987; Pastur–Shcherbina, J. Stat. Phys. 62, 1 (1991), "Absence of self-averaging of the order
  parameter in the SK model"; corroborated numerically for 3D Edwards–Anderson]. So the correct
  statement is: **free energy self-averages; the overlap/order-parameter distribution is the
  non-self-averaging signature of the glass.** Failure of self-averaging *of `P(q)`* is the
  technical announcement of the glass phase (this is exactly the reading of
  `glass_reading_of_self_averaging.md` §1, now with the correct observable named).

### 1.2 The de Almeida–Thouless (AT) line is the boundary self-averaging ↔ glass [PHYSICS, cited: de Almeida–Thouless 1978]

de Almeida and Thouless performed a stability analysis of the replica-symmetric (RS) SK
saddle point and found it is a maximum at high temperature / high field but becomes **unstable**
below a line in the `(T, h)` plane. **Below the AT line** the RS solution is unstable and
replica symmetry breaking (RSB) sets in: the glassy phase, many pure states, `P(q)`
non-self-averaging. **Above / outside the AT line** the RS solution is stable: a single pure
state, `P(q)` trivial, order parameter self-averaging. [PHYSICS, cited: de Almeida–Thouless,
J. Phys. A 11, 983 (1978), "Stability of the Sherrington–Kirkpatrick solution of a spin glass
model".] Direction, stated flatly: **glassy = the low-temperature / low-field side, below the
line.** The AT line is thus the physical object that plays the role our Johnson radius / melting
curve plays [ANALOGY] — the boundary past which a *generic* disordered system is feared to go
glassy. The companion conjecture (§0) asserts that for the screw symmetry **no such glassy region
exists** — there is no AT line at `T > 0`, self-averaging holds across the whole diagram.

### 1.3 One-dimensional short-range systems do not order at `T > 0` — the honest caveat [PHYSICS, cited: van Hove 1950; Binder–Young 1986]

A 1-D system with short-range interactions has **no finite-temperature phase transition**
(van Hove's theorem for hard-core 1-D fluids; the Landau domain-wall / entropy argument for
1-D spin chains) [PHYSICS, cited: van Hove, Physica 16, 137 (1950); standard Landau argument].
For spin glasses specifically, **1-D short-range spin glasses order only at `T = 0`** — no glass
transition at positive temperature [PHYSICS, cited: Binder–Young, Rev. Mod. Phys. 58, 801
(1986), the standard spin-glass review]. **This is the caveat that keeps the literal 1-D reading
of the conjecture from being interesting:** our domain `μ_n` is *literally* one-dimensional (a
cyclic ring), so the literal physical statement "it doesn't glass" is very nearly a theorem —
but for a **trivial dimensional reason** (1-D can't glass at `T>0`), not for the arithmetic
reason C1 rests on. See Fence §3.3. The exception that reopens non-triviality: 1-D systems with
**long-range** (power-law) interactions *can* have a finite-`T` transition when the decay
exponent is small enough [PHYSICS, cited: standard result; the 1-D long-range spin glass of
Kotliar–Anderson–Stein, PRB 27, 602 (1983)].

### 1.4 Imry–Ma: symmetry protects order against random fields [PHYSICS, cited: Imry–Ma 1975]

Under a weak quenched random field, the lower critical dimension below which order is destroyed
**depends on the symmetry class**: `d_l = 2` for **discrete** (Ising) symmetry, `d_l = 4` for
**continuous** (`O(n)`, XY/Heisenberg) symmetry. A discrete-symmetry order parameter therefore
survives a weak random field in dimensions `2 < d`, where a continuous one (needing `d > 4`)
does not. [PHYSICS, cited: Imry–Ma, PRL 35, 1399 (1975), "Random-Field Instability of the Ordered
State of Continuous Symmetry".] The physics content we borrow: **the symmetry class, not just the
dimension, sets whether quenched disorder destroys order** [ANALOGY]. This is what makes the
companion conjecture non-vacuous *away* from the trivial 1-D regime — see §2.2 and Fence §3.3.

### 1.5 Frustration is the prerequisite for glassiness [PHYSICS, cited: Toulouse 1977; Binder–Young 1986]

A spin glass requires **frustration** — the impossibility of simultaneously satisfying all
local interactions — producing a rugged many-valley free-energy landscape. Frustration is the
recognized *sine qua non* of the glass phase; disorder alone, without frustration, does not
glass. [PHYSICS, cited: Toulouse, Commun. Phys. 2, 115 (1977), "Theory of the frustration effect
in spin glasses: I"; Binder–Young 1986 review: "disorder + frustration" are the two ingredients.]
**Honest subtlety, stated:** frustration need not come from disorder — *geometric* frustration
(e.g. antiferromagnetic kagome / triangular lattices) can drive glassiness without quenched
disorder [PHYSICS, cited: standard; e.g. frustration reviews]. So the load-bearing clause of the
conjecture is that the screw symmetry is itself **geometrically unfrustrated**; if the lattice
geometry induced frustration, the conjecture would fail regardless of the arithmetic parallel
(Fence §3.6).

**Why the `2^k` screw lattice is unfrustrated [ANALOGY, with a [PHYSICS] kernel].** A cyclic ring
of **even** circumference is bipartite, hence has no odd-cycle frustration for
nearest-neighbour antiferromagnetic coupling [PHYSICS, elementary]; our cyclic order is `2^k`,
always even, so the nearest-neighbour screw ring is unfrustrated. The 2-power smoothness that
makes the arithmetic domain FFT-friendly is, read physically, exactly the parity that makes the
ring bipartite — a genuine rhyme, tagged [ANALOGY], **not** a shared mechanism (Fence §3.2).
Longer-range couplings on the ring can reintroduce frustration, which is precisely the
long-range regime (§1.3) where the conjecture stops being trivial.

### 1.6 The modern quantitative form: competing-orderings / glass-forming-ability [PHYSICS, cited: Tanaka group PRX 2018; Perim et al. 2016; grounding added 2026-07-23]

The classical Toulouse frustration criterion (§1.5) has a modern, *quantitative* successor that
sharpens exactly the clause the conjecture needs. The glass-forming-ability (GFA) literature
recasts "frustration" as **competing orderings**: a system glasses to the degree that it hosts
**multiple distinct structures of similar energy but incompatible symmetry**, which compete and
mutually block each other from reaching the critical nucleus — the *confusion principle*.
[PHYSICS, cited: H. Tanaka group, "Glass Forming Ability in Systems with Competing Orderings,"
Phys. Rev. X 8, 021040 (2018); Perim et al., "Predicting Bulk Metallic Glass Forming Ability with
the Thermodynamic Density of Competing Crystalline States," arXiv:1601.08233 — a computable
descriptor: the density of near-degenerate crystalline competitors predicts GFA.] High GFA ⇔ many
incompatible competitors; **low GFA (readily crystallizes, does not glass) ⇔ a single dominant
ordering with no incompatible competitor.**

**Why this grounds the conjecture more tightly than bare frustration [ANALOGY, over a [PHYSICS]
predictor].** Read across the dictionary (§2.1): μ_n's structure has a **single, classified,
dominant ordering** — the `μ_{d₀}`-coset condensate hierarchy (the `Λ₀` stratum of `audit_norm_
per_rung_PROMOTED.md`). There is **no incompatible competing ordering** of comparable weight: the
Frobenius/`f`-structure produces one coset lattice, not several mutually-frustrating ones (contrast
the ADDITIVE domains, where BKR subspace-polynomial configurations ARE a native competing family —
`it_lens_for_fri_starks.md` §3.2 — exactly the "competing orderings" that, on the frustration
reading, would predict those domains DO glass, matching that the additive side hosts the known
super-poly list construction). So the competing-orderings predictor comes out **low-GFA / no-glass
for μ_n and high-GFA / glass for additive domains** — reproducing, from the physics side, the same
additive-vs-multiplicative asymmetry the deep-hole `(x−a)`-twist exposed arithmetically
(`deep_hole_counterexample_attempt.md`: multiplicative deep holes collapse to the single condensate
stratum; additive ones do not). Two independent readings — arithmetic (twist collapse) and physical
(no competing ordering) — predict the same no-glass, which is the honest strength of the grounding.

**A real-material instance: solid helium [PHYSICS, cited; added 2026-07-23].** The cleanest physical
realization of the competing-orderings prediction is **solid helium** — the archetypal quantum
crystal. Its α phase is **hcp, space group `P6₃/mmc`, which contains a 6₃ screw axis** [PHYSICS,
standard], and helium **never forms a glass**: it is single-component, unfrustrated, with one
dominant ordering and no incompatible competitor — exactly the low-GFA/no-glass regime above, and a
concrete crystal that *carries* a screw axis while not glassing. **Causation fence (load-bearing):**
helium's no-glass is caused by its being **unfrustrated/pure**, NOT by the 6₃ axis — so helium
instances the *frustration/competing-orderings* mechanism (§1.5–1.6), not a "screw ⇒ no glass"
mechanism (which remains the [ANALOGY] of §3.2, screw-as-visual-rhyme). Two further honest rhymes,
each tagged: (i) helium stays crystalline past the *classical* Lindemann melting criterion
(Lindemann ratio ≈ 0.2, ~2× classical) because zero-point coherence holds it — structurally
mirroring our rigidity holding the list bounded **past Johnson** (the internal "melting curve")
[ANALOGY, structural rhyme]; (ii) **the two knobs, correctly separated (CORRECTION 2026-07-23 — an
earlier draft mis-called `p` the "pressure").** Helium has TWO independent ingredients and μ_n has the
same two: **(pressure)** = the **proximity gap `γ = w/n`**, the tuning parameter with critical value
`γ_c` = the melting curve [corpus: `ENTROPY_AND_CRITICAL_TEMPERATURE.md`, "γ … like pressure or
doping"] — crank `γ` up (back off from capacity) → frozen; release it (`γ → γ_c`, toward capacity) →
melts; helium's ≥25-bar critical freezing pressure is exactly this critical-`γ` axis. **(coherence
strength)** = **`log p`** (the arithmetic zero-point, "log p per fold") — bigger `p` = stronger
coherence = the crystal stays frozen at *lower* pressure (smaller `γ`, nearer capacity) than the
classical (Johnson) melting point allows. **The covered strip `(γ*, γ_J)` IS the coherence-extended
frozen region** — the arithmetic analog of helium's Lindemann-0.2 "holds past classical melting."
So coherence (`log p`) buys the past-Johnson region; pressure (`γ`) is where you sit within it.
[ANALOGY, parametric rhyme; the γ=pressure identification is corpus-established]. **(iii) Compressibility is NOT a
disanalogy — CORRECTION 2026-07-23.** An earlier version fenced helium's high compressibility as a
disanalogy ("helium soft, our rigidity stiff") — that **conflated two independent rigidities** and is
**retracted**. Mechanical rigidity (bulk modulus / resistance to squeezing) and *order* rigidity
(does the crystalline/list order survive) are different axes. Helium is mechanically **soft** AND
order-**rigid** (holds hcp under 30 % compression, never glasses); μ_n is likewise mechanically
**compressible** (the fold halves it each decimation; the construction is literally a *compressor*,
Diamantane) AND order-**rigid** (the list stays `Λ₀`-bounded through the fold — "log p per fold").
On **both** axes they agree, and the hinge is **coherence**: quantum zero-point coherence lets helium
be soft-yet-ordered; arithmetic coherence (complete splitting `f=1`, character-orthogonality /
equidistribution — THE ROOT, preserved by the norm-map fold) lets μ_n be compressible-yet-order-rigid.
A *classical* crystal shatters/melts under that compression; a *coherent* one deforms and keeps its
order. **This sharpens the conjecture's mechanism:** a glass is the *loss* of phase coherence, so
"no glass" = coherence maintained = (rigorously) the character sums stay **equidistributed** = **big
monodromy** — i.e. the coherence reading points at the monodromy/random-matrix route (Layer-2), the
live rigorous attack on C1. [ANALOGY for the physics transfer; the coherence↔equidistribution↔
monodromy identification is the [REAL] route, `layer2_monodromy_attempt.md`.]

**Fence (unchanged, reinforced §3.6):** this is a *predictor*, not a proof — GFA descriptors are
heuristics, the glass transition is unsolved, and the transfer to μ_n is [ANALOGY] (exact only at
the partition-function level; "helium does not know about μ_n"). The competing-orderings criterion
makes the conjecture's clause **falsifiable in the physics** (find an incompatible competing coset
ordering on μ_n and it would predict glass) and grounds "screw ⇒ no glass" in a live, cited,
quantitative literature rather than a bare analogy — but it does not touch C1's proof status.

---

## 2. The correspondence, and where it becomes non-trivial

### 2.1 The dictionary [ANALOGY throughout]

| C1 / arithmetic side | physical companion side | tag |
|---|---|---|
| prime `p` (the disorder) | quenched substitutional / dopant disorder | [ANALOGY] |
| `Λ_max(p)` = worst-case list size (extensive response) | extensive free energy `F_N` | [ANALOGY] |
| C1: quenched `Λ_max` = annealed prediction over primes | free-energy self-averaging `Var(F_N/N)→0` (§1.1) | [ANALOGY] |
| "no glass phase" clause of C1 | `P(q)` stays self-averaging / no RSB (§1.1–1.2) | [ANALOGY] |
| exceptional primes (sparse, classified, bounded) | isolated lattice defects / rare disorder realizations | [ANALOGY] |
| Johnson radius = the "melting curve" (internal name) | AT line / magnetic ordering (freezing) boundary (§1.2) | [ANALOGY] |
| Frobenius rank collapse `φ(n) → 1`, `f = ord_n(p)` (the arithmetic engine) | screw symmetry + absence of frustration (the physical engine) | **different engines — Fence §3.2** |

The last row is deliberately **not** an equivalence: it is the pair of *distinct* mechanisms
that produce the *same* macroscopic shape. That distinction is the whole point of the Fence.

### 2.2 Where the physical conjecture is non-trivial [CONJECTURE]

The literal 1-D short-range reading is nearly a theorem for a trivial reason (§1.3). The
conjecture earns its keep only in a regime where a glass transition is *otherwise possible*, so
that "screw symmetry forbids it" is real content:

- **higher-dimensional crystals carrying the screw symmetry** (a 3-D crystal with a `2^k` screw
  axis and antipodal inversion), where `T > 0` glassiness is generically available; or
- **1-D chains with long-range interactions** (§1.3), where a finite-`T` transition exists.

In either regime the conjecture is: *the screw + antipodal symmetry class is geometrically
unfrustrated (§1.5), and by an Imry–Ma-style symmetry protection (§1.4) this precludes the
RSB/glassy phase that quenched disorder would otherwise induce — so `P(q)` remains
self-averaging and there is no AT line.* [CONJECTURE, resting on [PHYSICS] §1.4–1.5 as
motivation, not proof.] Whether the specific screw+antipodal class actually enjoys Imry–Ma-grade
protection in `d ≥ 2` is **[UNVERIFIED]** — it is the open physical content, asserted nowhere
above as established.

---

## 3. Fence (the pun guard) — mandatory

This section exists so the analogy cannot be misread as more than it is. Each clause is flat.

### 3.1 Companion, not restatement; not evidence

This is a **conjecture in condensed-matter physics**, standing on its own. It is **not** a
restatement of C1 and **not** evidence for C1. **Neither implies the other.** A proof (or
refutation) of the physical conjecture would say nothing about `Λ_max(p)` on `μ_n`, and C1 says
nothing about spin configurations on a crystal. They are two conjectures that happen to have the
same silhouette. [Fence]

### 3.2 The mechanisms DIFFER — same shape, different engine

C1's good behaviour is **arithmetic**: Frobenius rigidity `φ: x ↦ x^p` collapses a `φ(n)`-
dimensional character space to rank 1 at complete splitting (`f = ord_n(p) = 1`,
`incomplete_splitting_delineation.md` §1, `THE_ROOT`), and that rank collapse is what pins the
worst case to the typical value. The physical protection is **dimensionality + absence of
frustration** (§1.3–1.5): a different engine entirely. The screw "pitch" `f` is a *visual* rhyme
for the Frobenius order `f`; the bipartite-from-`2^k` observation (§1.5) is a *parity* rhyme for
2-power smoothness. **Rhymes, not shared physics.** Do not let the shared symbol `f` or the
shared factor `2^k` be read as a mechanism transfer. [Fence]

### 3.3 The literal 1-D reading UNDERSELLS the arithmetic difficulty

Because our domain is literally a 1-D ring, the literal physical statement "no glass" is nearly a
**theorem** — 1-D short-range systems cannot glass at `T > 0` (§1.3) — for a **trivial dimensional
reason the arithmetic version does not enjoy**. C1 is a genuine open conjecture about a `φ(n)`-
dimensional collision structure; the physical analog, read literally, is almost free. So the
analogy **flatters the wrong side**: it makes the hard arithmetic fact look easy. The honest use
is to migrate the physical conjecture to a regime where glassiness is possible (§2.2) — and even
there it does not become C1, it becomes a *harder, separate* physics question. State the
underselling out loud whenever the analogy is invoked. [Fence]

### 3.4 "Beyond Johnson" is NOT a physical quantity

The Johnson radius is a coding-theoretic threshold (a list-decoding radius in `γ`). It has **no
intrinsic physical meaning.** The only honest physical anchor is the map
**Johnson radius ↔ AT line / melting (freezing) boundary** (§1.2, §2.1). Do not let "past the
Johnson radius" travel into the physics side as if it were a temperature, a field, or a phase
boundary in its own right. When the coding statement says "past Johnson", the physics statement
says "past the ordering boundary a generic disordered magnet would have"; those are matched by
stipulation, and the coding parameter must never masquerade as the physical one. [Fence]

### 3.5 Different axis from `glass_self_averaging.md` — cross-reference, do not merge

`glass_self_averaging.md` runs on the **INPUT axis**: at fixed parameters an adversary chooses the
worst input, and it contrasts a crystal *processor* (input-defects sparse) against a neural
*glass* (adversarial examples dense). **This** note runs on the **PRIME / disorder axis**: nature
draws the disorder `p`, the observable is `Λ_max(p)`, and the physical object is a *natural
crystal* under quenched dopant disorder. These are orthogonal axes (the axis table of
`glass_self_averaging.md` §2.1 is the authority). They must be cross-referenced but **never
merged**: the input-axis glass failure and this prime-axis no-glass conjecture are about different
choosers, different observables, and different physical systems. [Fence]

### 3.6 Frustration is a real precondition the conjecture depends on

The conjecture is only as good as the claim that the screw + antipodal symmetry is
**unfrustrated** (§1.5). Geometric frustration can glass a system with no disorder at all; if the
screw geometry (with whatever interaction range is physically intended) turns out frustrated, the
conjecture is **false** on physical grounds, independent of anything arithmetic. The unfrustrated-
ness is asserted for the nearest-neighbour `2^k` ring (bipartite) and is **[UNVERIFIED]** for the
long-range and higher-`d` screw structures where the conjecture is non-trivial (§2.2). [Fence]

---

## 4. Status ledger

| # | claim | tag |
|---|---|---|
| 1 | self-averaging `= Var(X_N)/E^2 → 0`; strong/weak/non classification | [PHYSICS, cited: Aharony–Harris 1996] |
| 2 | SK free energy converges + self-averages (thermodynamic limit, a.s.) | [PHYSICS, cited: Guerra–Toninelli 2002] |
| 3 | `Var(f_N) → 0` (free-energy concentration) | [PHYSICS, cited: Pastur–Shcherbina 1991] |
| 4 | overlap `P(q)` is NON-self-averaging in the RSB/glass phase (the correct non-SA observable) | [PHYSICS, cited: Mézard–Parisi–Virasoro 1987; Pastur–Shcherbina 1991] |
| 5 | AT line = boundary RS/self-averaging (above) ↔ RSB/glassy (below) | [PHYSICS, cited: de Almeida–Thouless 1978] |
| 6 | 1-D short-range: no `T>0` transition; 1-D spin glass orders only at `T=0` | [PHYSICS, cited: van Hove 1950; Binder–Young 1986] |
| 7 | 1-D LONG-range CAN have a finite-`T` transition (reopens non-triviality) | [PHYSICS, cited: Kotliar–Anderson–Stein 1983] |
| 8 | Imry–Ma: `d_l = 2` discrete vs `d_l = 4` continuous — symmetry protects order | [PHYSICS, cited: Imry–Ma 1975] |
| 9 | frustration is the prerequisite for glassiness; unfrustrated ⇒ no glass; geometric frustration can substitute for disorder | [PHYSICS, cited: Toulouse 1977; Binder–Young 1986] |
| 10 | `2^k` ring is bipartite ⇒ nearest-neighbour AFM ring unfrustrated | [PHYSICS, elementary] + [ANALOGY] to 2-power smoothness |
| 11 | the correspondence dictionary (prime↔dopant disorder; `Λ_max`↔`F_N`; Johnson↔AT line; C1↔free-energy SA) | [ANALOGY] |
| 12 | the screw-crystal no-glass companion conjecture | [CONJECTURE] |
| 13 | Imry–Ma-grade protection for the screw+antipodal class in `d ≥ 2`; unfrustratedness of the long-range/higher-`d` screw | [UNVERIFIED] |
| 14 | Fence: companion not restatement, not evidence; neither implies the other | [Fence] |
| 15 | Fence: mechanisms differ (arithmetic rank collapse vs dimensionality+frustration); `f`, `2^k` are rhymes | [Fence] |
| 16 | Fence: literal 1-D reading nearly a theorem for a trivial reason ⇒ analogy undersells C1 | [Fence] |
| 17 | Fence: "beyond Johnson" is not physical; only Johnson↔AT-line is honest | [Fence] |
| 18 | Fence: distinct axis from `glass_self_averaging.md` (prime/disorder vs input); cross-ref, don't merge | [Fence] |

---

## Sources (verified this session)

- Aharony, Harris, "Absence of Self-Averaging and Universal Fluctuations in Random Systems near
  Critical Points", Phys. Rev. Lett. 77, 3700 (1996).
- Guerra, Toninelli, "The Thermodynamic Limit in Mean Field Spin Glass Models", Commun. Math.
  Phys. 230, 71–79 (2002).
- Pastur, Shcherbina, "Absence of self-averaging of the order parameter in the Sherrington–
  Kirkpatrick model", J. Stat. Phys. 62, 1–19 (1991) (free-energy concentration + order-parameter
  non-self-averaging).
- Mézard, Parisi, Virasoro, *Spin Glass Theory and Beyond*, World Scientific (1987) (P(q)
  non-self-averaging in RSB).
- de Almeida, Thouless, "Stability of the Sherrington–Kirkpatrick solution of a spin glass
  model", J. Phys. A 11, 983 (1978).
- van Hove, "Sur l'intégrale de configuration pour les systèmes de particules à une dimension",
  Physica 16, 137 (1950); Binder, Young, "Spin glasses: Experimental facts, theoretical concepts,
  and open questions", Rev. Mod. Phys. 58, 801 (1986) (1-D spin glass orders only at T=0).
- Kotliar, Anderson, Stein, "One-dimensional spin-glass model with long-range random
  interactions", Phys. Rev. B 27, 602 (1983).
- Imry, Ma, "Random-Field Instability of the Ordered State of Continuous Symmetry", Phys. Rev.
  Lett. 35, 1399 (1975).
- Toulouse, "Theory of the frustration effect in spin glasses: I", Commun. Phys. 2, 115 (1977).

---

## Reviewer pass (orchestrator, 2026-07-23) — pun guard attacked, fence holds

Attacked the analogy directly; the Fence (§3) survives. Verified independently: the AT-line
direction (glassy = below/low-field side) and the "free energy self-averages even in the glass,
but `P(q)` does not" subtlety are stated correctly — the non-self-averaging observable is named
right. §3.3 is the load-bearing honesty: the literal 1-D reading is nearly free (van Hove), so the
analogy flatters the wrong side; this is admitted, not buried. **One refinement for future use
[ANALOGY, sharper]:** the `Λ_max ↔ F_N` row (§2.1) pairs a *worst-case/extremal* coding quantity
with the *typical* free energy; the tightest physical match to "worst realization = typical" is
free-energy self-averaging **plus** absence of large deviations (ground-state / extreme-value
concentration), not free-energy concentration alone. Does not change the verdict — the row is
already tagged [ANALOGY] and the extremal nuance lives inside "no glass". Verdict: **companion
conjecture is sound and paper-appendix-usable as fenced; it is not, and is not presented as,
evidence for C1.**
