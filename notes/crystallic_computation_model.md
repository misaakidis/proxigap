# The computational model of the crystallic machine: gates, model, what is new

*2026-07-22, writer stage. The judged chapter for the paper's foundations. Body = the
verified draft: every claim source-checked, every honesty-judge correction applied inline
(annotated or downgraded, never dropped). The VERIFICATION section records each
source-verified claim and each correction; the PRIOR-ART LEDGER separates the established
model — arithmetic circuits, IOP, delegation — from what the corpus adds — the crystal
OBJECTS, not the model. Admissibility tags retained. Supersedes the orchestrator's
discussion draft.*

---

A model of computation is fixed by three answers: what the primitive operations are, how a
computation proceeds through them, and what — if anything — the resulting machine adds to
the ones that came before it. Turing fixed them for the tape and head, von Neumann for the
stored program, Shannon for the algebra of switching. This chapter fixes them for the
crystallic machine, and the honest result is that its novelty is narrowly located: the
model of computation is old and owned; what is new is the object the machine certifies and
the resource it makes cheap. The four sections below state the gates, the model, the
generational claim in its most defensible form, and the one distinction — compute is not
certify — on which the whole account rests.

---

## 1. The gates

**Arithmetic gates, with boolean logic as a special case.** The primitive operations are
not AND, OR, NOT. They are addition and multiplication in a finite field, F_p. A
computation is an arithmetic circuit over F_p: a directed acyclic graph whose leaves are
variables and constants and whose internal nodes are + and × gates, its size counted in
gates. This is not a new model. It is the arithmetic-circuit model of algebraic
complexity, five decades old — the setting in which Strassen and Valiant framed the
complexity of computing polynomials, surveyed by Shpilka and Yehudayoff. Two gates, add and
multiply, over a field.

Boolean logic is recovered inside this model as a strict special case, through the standard
arithmetization gadgets. A bit is a field element x forced into {0,1} by a single
constraint, x² = x — equivalently x(x−1) = 0, which over a field has exactly the two roots
0 and 1. The connectives are then polynomials:

- NOT(x) = 1 − x,
- AND(a,b) = ab,
- OR(a,b) = a + b − ab,
- XOR(a,b) = a + b − 2ab.

One point of precision, honestly flagged: the forms carrying an ab or 2ab term are the
large-prime (characteristic ≠ 2) arithmetization. Over F₂ the term 2ab vanishes and XOR
collapses to plain addition, a + b, while OR becomes a + b + ab. The truth tables agree in
every case; the characteristic of the field decides which polynomial writes them. This is
the sense in which the arithmetic gate set subsumes boolean logic rather than competing
with it: Shannon's algebra of switches is the image of field arithmetic under the
constraint x² = x.

**The deep statement: gates are constraints, not transformations.** A boolean machine
transforms bits — current flows forward through gates, each gate applying its operation to
produce the next value. The arithmetic model admits a second reading, and it is the one the
machine actually uses. Arithmetize a circuit by assigning a variable to every wire. A gate
is then no longer an operation performed but a relation to be satisfied: a gate computing g
on its inputs, with output wire y, becomes the polynomial constraint

  g(inputs) − y = 0.

An AND gate ab with output c becomes ab − c = 0; a bit becomes x² − x = 0; an addition
a + b with output c becomes a + b − c = 0. The full assignment of field elements to all
wires is the witness, or trace. In this reading a computation is not a forward pass but the
exhibition of an assignment satisfying every constraint at once; verification is the act of
checking that each relation holds. The gate has become a checkable relation rather than an
operation applied — a function g(x) = y re-expressed as the vanishing relation
g(x) − y = 0.

This is the substance behind "gates are constraints, not transformations," and it is
exactly right. It is also not this machine's invention, and the chapter says so plainly.
Assigning a variable per wire and replacing each gate by a vanishing constraint is
arithmetization — the move at the heart of the PCP theorem of the early 1990s and the
explicit operating principle of every deployed SNARK and STARK. The three arithmetization
schemes in production are precisely this gate-as-constraint model in three dialects:

- **R1CS** writes each constraint as (Az)·(Bz) = (Cz) — one multiplication per constraint,
  additions free;
- **Plonkish** writes a single gate equation q_L·a + q_R·b + q_M·ab + q_O·c + q_C = 0 with
  per-row selector coefficients, yielding custom gates;
- **AIR** writes a fixed transition polynomial on consecutive rows f(x), f(gx) that must
  vanish on the trace domain, enforced by division by the vanishing polynomial Xᵀ − 1.

All three express a computation as polynomial identities that vanish on a domain, and all
three are provably unified by the Customizable Constraint System (CCS) framework. The
paradigm inversion — from forward-transformation logic to satisfy-a-constraint logic — is
real and worth stating clearly, but it is a paradigm the machine *adopts*, not one it
originates. Presenting it as a crystallic discovery would misattribute the
PCP/arithmetization tradition.

**The butterfly, placed honestly.** One composite operation earns its own name because it
recurs: the butterfly (a, b, w) ↦ (a + wb, a − wb), a three-gate subcircuit (one
multiplication, two additions) that is the characteristic step of the fast Fourier and
number-theoretic transforms. It sits in two places at once. As part of a computation being
proved, an NTT is arithmetized like anything else, as custom gates or AIR constraints. But
it is also the engine of the verifier's own low-degree test: the FRI fold combines the two
points x and −x, which share the square x², into

  p₁(x²) = ½·[p₀(x) + p₀(−x)] + β·[p₀(x) − p₀(−x)]/(2x),

which is exactly an inverse butterfly with the verifier's random challenge β as twiddle — a
decimation-in-time step. One precision correction, applied and not dropped: the two-to-one
map underlying *this* formula is squaring, x ↦ x² — the quotient by {±1} that makes x and
−x share x², and this is the large-prime, characteristic-≠2 *multiplicative* FRI fold. An
earlier framing called this map "the field-tower norm map"; that name is wrong for the
object shown, because squaring is not the field norm — N_{F_{q²}/F_q}(x) = x·x^q = x^{q+1},
not x². The norm-map (and trace-map) reading of folding belongs to a *different* regime:
the additive-NTT over binary tower fields (FRI-Binius; Diamond–Posen, 2024), characteristic
2, where the folding maps are subspace/trace-based. For the multiplicative fold in the
formula the accurate names are the FRI fold and the squaring / decimation-in-time step; the
norm-map name is admissible only in the binary-tower construction, a separate
characteristic and a separate map.

It is tempting to promote the butterfly to the arithmetic machine's clock-tick, the
analogue of AND for the boolean machine. That claim is too strong, and the chapter does not
make it. The butterfly is the characteristic operation of the transform and of FRI folding
— the certify datapath — but a general AIR transition constraint is an arbitrary low-degree
polynomial in adjacent rows, not necessarily a butterfly. The genuine universal instruction
is the generic add/multiply gate, and the generic transition constraint it composes into;
the butterfly is a specific, important composite of them, the AND-analogue only *within*
the transform and certification datapath.

---

## 2. How computation works: the model, and what is new in it

**The compute half.** A computation over F_p whose values are field elements rather than
bits has a nearest named machine model: the Blum–Shub–Smale (BSS) algebraic machine, whose
registers hold field elements and whose steps are unit-cost field arithmetic with a branch
test — and the branch is field-dependent, a point the honest account must state, because
the canonical model turns on it. Over an *ordered* field like R the BSS branch is a **sign
test**, "x ≥ 0"; over an *unordered* field like C or F_p it is an **equality/zero test**,
"x = 0" (Blum–Shub–Smale, Bull. AMS 1989; Blum–Cucker–Shub–Smale, *Complexity and Real
Computation*, 1998). This is the model that defines P and NP over a ring. BSS is the right
lineage to cite and the wrong model to equate with. Its distinctive power lives over
*infinite* fields, R and C, where unit-cost exact real arithmetic, uncountable inputs, and
— decisively — the sign test that decides semi-algebraic sets give it strength a Turing
machine lacks; over a finite field F_p — the crystallic setting — there is no order to
test, only the equality branch survives, and the BSS machine provably reduces to the
ordinary Turing machine. So "the crystallic machine is a BSS machine" overclaims. The
honest placement is that over F_p the model's content is exactly the
arithmetic-circuit / arithmetization tradition, with BSS named as the nearest field-machine
ancestor — and the collapse of the sign test to the equality test is itself part of why the
finite-field member is not the powerful real one. The corpus reaches the same placement
through the Real RAM: the crystallic machine is Real RAM with R replaced by F_p, a
substitution that makes constant-time arithmetic honest — a 31-bit multiply really is a
constant-cost operation, not an idealization — removes Real RAM's floor/mod pathology, and,
decisively, supplies the finite domain that certification requires.

The compute half alone does not describe the machine, because an arithmetic circuit or a
BSS machine computes and then forgets — its trace is ephemeral and private. The machine's
defining addition is that its execution is *materialized* as a trace and made checkable by
a stranger. The precise object is arithmetic-circuit satisfiability with a nondeterministic
witness: the prover exhibits the trace; the constraints of §1 pin it down; and it is
verified not by re-reading the trace but by an Interactive Oracle Proof.

**The verify half.** The Interactive Oracle Proof (IOP) — Ben-Sasson, Chiesa, Spooner, 2016
— is the model the machine's verification actually inhabits. It is a multi-round protocol
in which the verifier has *oracle* (probabilistic query) access to each prover message
rather than reading it in full. The IOP generalizes two older models as special cases: the
PCP (its non-interactive, single-oracle case) and the interactive proof IP (its full-read
case); it captures NEXP, and the FRI low-degree test is an IOP of proximity. The soundness
mechanism is Schwartz–Zippel: a nonzero low-degree polynomial vanishes at a random point
with probability at most deg/|F|, so checking the committed constraint polynomials at
random points catches a cheating trace with high, tunable probability, amplified to a
chosen number of soundness bits. Here finiteness is not a convenience but a precondition —
one cannot sample a random point of an infinite field to bounded error, cannot
Merkle-commit a real number, cannot bound a soundness error without a finite domain. Real
RAM and BSS can compute but cannot self-certify; F_p is what buys certification.

**The framing half.** The reason to build such a thing is delegation of computation, in the
sense opened by Goldwasser–Kalai–Rothblum ("Delegating Computation: Interactive Proofs for
Muggles," STOC 2008): the prover runs in polynomial time, a client verifies rather than
re-executes, and the soundness error is a budgeted parameter. One qualification the honest
account keeps, and does not gloss: GKR's *near-linear-time verifier* is a theorem about
log-space-uniform circuits of small (polylog) **depth** (NC-type), with verifier time and
round complexity growing with that depth — it is not, by itself, delegation of *arbitrary*
polynomial-time (poly-depth) computation with a succinct verifier. That fully general
delegation is delivered by the later SNARK/STARK machinery built on IOPs, which this
chapter credits separately. GKR is the correct citation for the delegation *asymmetry* —
the prover works, the client only checks, soundness is a budgeted parameter — not for a
blanket near-linear verifier across all of P.

The phase structure the machine advertises resolves into three steps, not two, and their
names must carry the cost asymmetry §4 insists on. COMPUTE runs the program and produces
the trace, on any hardware. PROVE commits the trace and answers the verifier's queries —
the *expensive* step, seconds to minutes. VERIFY samples the certificate — the *cheap*
step, milliseconds, the one a stranger runs. Collapsing prove and verify into a single
"CERTIFY that samples it" would name the whole certify operation after its cheap half and
hide its dominant cost, the exact blur §4 spends its length correcting. And even split
correctly, this is not a new model distinction but exactly the prover/verifier role split
built into IP, PCP, and IOP, combined with the delegation asymmetry. Naming the phases adds
vocabulary, not a new computational model.

**What is new in the model, honestly: nothing.** The model of computation decomposes
cleanly and completely into three named, dated, owned components: arithmetic
circuits / arithmetization over F_p (Valiant's algebraic setting, with VP/VNP as its
complexity classes and the guess-and-verify shape as its NP — cited for the gate set and
the algebraic-NP form, not as the machine, since VP/VNP are classes of polynomial
*families* while the machine's per-instance object is a single circuit); the IOP as the
verification model (2016, realized as STARK/FRI); and delegation / verifiable computation as
the framing (2008). This is the same model every modern transparent SNARK and STARK uses.
The genuine novelty of the surrounding work lives not in the model, and not in the *objects*
either where those objects are standard ones renamed — it lives in the **theorems about the
objects and the field design under them**. Three clarifications, each a correction applied:

- The "information crystals" are, as objects, the ordinary STARK trace low-degree-extension
  Reed–Solomon codes — the standard object at the center of every STARK. Organizing their
  evaluation domain by a lattice/circle is not a new object either: the circle and
  elliptic-curve evaluation domains are established prior art (Circle STARKs; ECFFT),
  adopted for 2-smoothness. So the code is not the novelty. The novelty is the new
  *theorems* about these codes.
- The soundness setting itself — the list-decoding / proximity-gap law ("how many words are
  close to the code but encode a bad trace") — is inherited, standard apparatus
  (Ben-Sasson–Carmon–Ishai–Kopparty–Saraf proximity gaps, and the capacity conjectures
  every deployed STARK cites). It is the field's shared foundation, not this theory's own
  mathematics. What *is* this theory's own is the specific increment inside that framework:
  proximity gaps **above the Johnson radius** — the melting curve and Λ_max — sharpening the
  law for Reed–Solomon codes over smooth (2-power) domains, together with the arithmetic
  self-averaging conjecture that the paper coins.
- The two engineered artifacts are Diamantane and Crystalline. Diamantane is not "the
  optimal compressor" in any proven sense: it is the *empirically minimal base field* — the
  smallest prime sitting just above the melting curve for a given deployment point, located
  by search, not asserted, and shifting with the deployment point; its compression is the
  lossless map M ↦ E_w(M) + condensate index on sparse supports (the base-field /
  commitment layer, whose optimality is measured for one criterion, not a global theorem).
  Crystalline is the prover.

One should not sell a new model of computation; one presents new crystals — meaning new
theorems about standard codes, and a field design under them — inside the standard
argument-system model. The RAM half is theorized with Real-RAM / arithmetization and claims
nothing; the commit–certify–verify triad on the materialized trace is where the theory's
own increment lives: the proximity-gaps-above-Johnson bound that sharpens the inherited
list-decoding soundness law for these codes.

**The universality note, kept in its lane.** That one fixed machine can certify every
execution, including that of its own verifier (recursion), is Church–Turing universality of
the underlying zkVM instruction set together with recursive proof composition — both
standard, deployed practice. It certifies *execution*, not truth; the recursively-enumerable
ceiling stands; each proof certifies an NP-style statement because nondeterministic
witnesses are free. "This machine processes certainty" is a statement about a new deployed
object within the existing model — not a new universality class.

---

## 3. What is the new generation

The sharpest question the machine invites is whether it is a new generation of computing,
and it must be answered without inflation. Begin with what it is not. It is not a new
material. Today's computers are already built from crystals and glass: silicon is a crystal,
the optical fibre carrying the internet is amorphous silica — a glass — and phase-change
memory already computes with the glass–crystal transition itself. Even optical computing,
whatever its merits, is a speed-and-material story. The crystallic machine is orthogonal to
the material axis, and the point is worth making precisely: the transistor was a *material*
change — vacuum tube to doped silicon — inside an unchanged paradigm (boolean logic,
optimized for speed). The proposal here has the opposite shape: potentially the same
material, silicon, with a changed paradigm.

The change is best stated as an axis. Computing has historically optimized speed, and
secondarily energy. The resource this machine makes cheap is neither: it is *verifiability*
— the trustworthiness of an output, rendered as a computed, budgeted quantity measured in
soundness bits. An output stops being a claim that must be trusted or re-run and becomes a
portable fact that any stranger verifies cheaply.

The corpus offers a crystallographic reading of the whole computer, and it must be labeled
for what it is: an analogy, not an impossibility theorem. The reading assembles a machine
block by block from crystal classes that compute, store, clock, transduce, move, and
display, and observes that the certifying transform — the C_{2^k}-symmetric number-theoretic
transform — needs a 2^k-fold order that the crystallographic restriction theorem forbids to
a physical lattice (Euclidean lattices admit only 1-, 2-, 3-, 4-, and 6-fold rotation). The
parallel is evocative, but the two orders are unrelated objects: the crystallographic
theorem governs the *spatial* rotational symmetry of a physical lattice, whereas the 2^k the
NTT needs is the *algebraic* order of a root of unity in F_p. No physical crystal symmetry
bears on whether certification is realizable, because nobody builds the NTT out of a
spatially 2^k-symmetric solid — one simply computes mod p, in a field chosen so that 2^k-th
roots of unity exist. The real technical content is mundane and arithmetic: the 2-adic
valuation v₂(p−1), and the circle-versus-multiplicative evaluation-domain choice (ECFFT and
its kin) that buys 2-smoothness — no restriction theorem anywhere in sight. The chapter's
own next observation confirms the point: every laptop is already such a hybrid — silicon
computes, and the same silicon runs, in software, the certificate check in its secure boot
and its TLS. Commodity matter supplies execution certification perfectly well. So the honest
statement is not "matter cannot furnish certainty" and not "there is exactly one function no
crystal class in nature can supply"; it is that certainty is furnished by *choosing to
compute in F_p*, where the needed roots of unity exist, and the crystallographic restriction
theorem is a memorable parallel that constrains nothing about computation.

Here is the line, and the chapter stays on the defensible side of it. The **defensible**
claim is modest and true: certainty/verifiability is a genuine resource, distinct from speed
and energy, that this class of machine makes cheap as a first-class output — and it is fair
to name a machine by the quantity it makes cheap, as the electronic generation was named for
speed. The claim becomes **marketing** at two specific points, both of which the honest
account declines. First, the axis was not newly opened here. Delegation and verifiable
computation named and formalized "the prover works, the client only verifies, and soundness
is a budgeted parameter" in 2008; the contribution is not the axis but a concrete object
that instantiates it well. To present the certainty axis as a discovery would be to
re-announce that result. Second, the lineage sentence — the engine processes work, the
computer processes calculation, the network processes communication, this machine processes
certainty — is a framing device, not a technical result. It is fair as rhetoric and false as
taxonomy: the machine is a new deployed object inside the existing argument-system model, not
a new model of computation and not a new universality class. The generational framing earns
its keep only so long as "generation" names *which quantity is made cheap* on largely the
same silicon; the moment it is read as a new kind of computer, or a new physics, it has
crossed into advertisement. The honest one-liner: not a new computer — a new axis, certainty
as a computed quantity, on the old silicon.

---

## 4. Compute is not certify

Everything above rests on one distinction that is easy to blur and must be stated once,
cleanly: to compute is not to certify. They are separate operations with opposite cost
profiles, and conflating them produces two persistent misconceptions.

The first is that the machine "runs a STARK in one go," as if the proof were a fast
instruction the processor executes. It is not. The STARK is not something the machine
executes; the STARK *is* the certify operation — the means by which the machine proves that
it ran a program. And it is not instant. The costs are sharply asymmetric. Producing the
trace requires actually running the program: the constraint view of §1 relocates the forward
computation into witness generation, it does not remove it. Proving — committing to the
trace and answering the verifier's queries — is the expensive phase, on the order of seconds
to minutes. What is cheap, on the order of milliseconds, is *verifying*: the single check a
stranger performs. The "one go" belongs to verification alone. The correct sentence is: the
machine runs a program, then certifies the entire run with one proof that anyone verifies in
one cheap check.

The second misconception is that such a machine could produce, say, a large-language-model
token "instantly," or that certainty is a form of speed. It is not. Certainty and speed are
different axes. The crystallic machine does not make an LLM token faster; it makes an LLM
token *trustworthy* — it can certify that the token was produced by the committed weights
running the committed computation. Speed is the job of the underlying hardware, glass or
silicon; the crystal adds certainty on top, at its own cost. And even the certainty it adds
is bounded in scope. For a neural network — a glass processor that computes by relaxation
and has no per-step specification — certification reaches the *mechanics* (that the inference
trace is faithful to the committed weights: this transfers fully) but not the *judgment*
(that the output is "correct": there is no specification to check against), and statistical
certification of behavior would require the network to self-average over its inputs, which
current neural glasses do not, because their adversarial inputs are dense rather than a
sparse, classified family.

The machine certifies that a computation ran as claimed. It does not make computation free,
instant, or cheaper, and it does not certify that the computation was the right one to run.
The quantity it adds is verifiability — a budgeted resource, never speed. That single
discipline is what keeps every claim in this chapter on the defensible side of the line.

---

## VERIFICATION

*Every claim source-checked, and every judge correction applied. Corrections are applied by
annotation or downgrade — never by dropping the underlying claim. Tag key: [VERIFIED] =
confirmed against the primary literature; [CORR-A] = correction applied by annotation
(caveat added, claim kept); [CORR-D] = correction applied by downgrade (claim weakened to
its defensible core).*

### A. Source-verified claims

1. **[VERIFIED]** Arithmetic-circuit model of algebraic complexity: primitives +, × over a
   field; size counted in gates. Strassen; Valiant (VP/VNP); survey Shpilka & Yehudayoff,
   *Arithmetic Circuits: A Survey of Recent Results and Open Questions* (2010). Cited for the
   gate set and the algebraic-NP form only; VP/VNP classify polynomial *families*, the
   machine's per-instance object is a single circuit.
2. **[VERIFIED]** Boolean arithmetization gadgets: bit ≡ x² = x (roots exactly {0,1} over a
   field); NOT = 1−x, AND = ab, OR = a+b−ab, XOR = a+b−2ab in characteristic ≠ 2; over F₂,
   XOR → a+b and OR → a+b+ab. Truth tables checked in every case. Standard.
3. **[VERIFIED]** Gate-as-constraint = arithmetization (variable per wire; gate → vanishing
   relation g(inputs)−y = 0). The move at the heart of the PCP theorem (early 1990s) and the
   operating principle of every deployed SNARK/STARK. Not a crystallic invention.
4. **[VERIFIED]** The three production arithmetizations: R1CS (Az)·(Bz) = (Cz); Plonkish
   q_L a + q_R b + q_M ab + q_O c + q_C = 0; AIR transition f(x), f(gx) vanishing on the
   trace domain via Xᵀ−1. Unified by CCS (Customizable Constraint System).
5. **[VERIFIED]** Butterfly (a,b,w) ↦ (a+wb, a−wb): one multiply, two adds; the
   characteristic FFT/NTT step. Not the universal instruction (see A6, and §1).
6. **[VERIFIED / CORR-A]** Odd-characteristic multiplicative FRI fold
   p₁(x²) = ½[p₀(x)+p₀(−x)] + β[p₀(x)−p₀(−x)]/(2x); its two-to-one map is squaring x ↦ x².
   Correction: this is NOT the field norm — N_{F_{q²}/F_q}(x) = x^{q+1} ≠ x². The "norm/trace
   map" reading of folding is correct only in the additive-NTT / binary-tower regime
   (FRI-Binius; Diamond–Posen, 2024), characteristic 2 — a different construction. See B2.
7. **[VERIFIED / CORR-A]** BSS algebraic machine: field-element registers, unit-cost
   arithmetic, field-dependent branch — sign test "x ≥ 0" over ordered fields (R),
   equality test "x = 0" over unordered fields (C, F_p); defines P/NP over a ring.
   Blum–Shub–Smale, Bull. AMS 1989; Blum–Cucker–Shub–Smale, 1998. Over finite F_p the sign
   test is meaningless and BSS reduces to a Turing machine. See B1.
8. **[VERIFIED]** Real RAM: real registers; +, −, ×, ÷, comparison unit-cost; floor/mod
   forbidden (would yield PSPACE-complete power); closely resembles BSS. The crystallic
   machine = Real RAM with R replaced by F_p.
9. **[VERIFIED]** IOP — Ben-Sasson, Chiesa, Spooner, *Interactive Oracle Proofs*, TCC 2016.
   Multi-round, oracle (query) access to prover messages; generalizes PCP (single-oracle,
   non-interactive) and IP (full-read); captures NEXP; FRI is an IOP of proximity.
10. **[VERIFIED]** Schwartz–Zippel: a nonzero degree-d polynomial vanishes at a uniform
    random point with probability ≤ d/|F|. The soundness mechanism; requires a finite field
    (cannot sample R to bounded error, cannot Merkle-commit a real, cannot bound error).
11. **[VERIFIED / CORR-A]** Delegation — Goldwasser, Kalai, Rothblum, *Delegating
    Computation: Interactive Proofs for Muggles*, STOC 2008. Correction: the near-linear
    verifier is a theorem for log-space-uniform, bounded-depth (NC-type) circuits with
    depth-dependent cost, NOT for arbitrary poly-time; general poly-time delegation with a
    succinct verifier is delivered by later SNARK/STARK/IOP machinery. See B3.
12. **[VERIFIED / CORR-D]** Crystallographic restriction theorem: Euclidean lattices admit
    only 1-, 2-, 3-, 4-, 6-fold rotation (5-fold and >6 forbidden). Correction: this governs
    *spatial* lattice symmetry and is unrelated to the *algebraic* order of a root of unity
    in F_p; it constrains nothing about the realizability of certification. See B4.
13. **[VERIFIED / CORR-D]** Proximity-gap / list-decoding soundness law —
    Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for Reed–Solomon Codes*, FOCS
    2020, and the capacity conjectures every deployed STARK cites (some refuted 2025–26).
    This is inherited, standard apparatus, not this theory's own mathematics. See B6.
14. **[VERIFIED / CORR-D]** The trace low-degree-extension Reed–Solomon code is the standard
    STARK object; lattice/circle evaluation domains are established prior art (Circle STARKs
    — Haböck–Levit–Papini, ePrint 2024/278, over Mersenne31; ECFFT —
    Ben-Sasson–Carmon–Kopparty–Levit, 2021), adopted for 2-smoothness. The "information
    crystal" is this code renamed; the novelty is elsewhere. See B5.
15. **[VERIFIED]** Universality/recursion: Church–Turing universality of the zkVM
    instruction set plus recursive proof composition — standard, deployed. Certifies
    *execution* not truth; the RE ceiling stands; each proof certifies an NP-style statement
    (free nondeterministic witness).

### B. Judge corrections applied (annotate or downgrade, never drop)

- **B1 — BSS branch operation (§2). [CORR-A]** "Branching on equality" stated as the general
  rule understated the canonical real model. Applied: made the branch field-dependent — sign
  test over ordered fields (R), equality/zero test over unordered fields (C, F_p) — with the
  1989/1998 citations. This *reinforces* the thesis: over F_p only the equality branch
  survives, part of why the finite-field BSS machine collapses to a Turing machine. Claim
  kept, sharpened.
- **B2 — "field-tower norm map" for the odd-characteristic fold (§1). [CORR-A/D]** The name
  was wrong for the ½/(2x) multiplicative formula, whose map is squaring x ↦ x² (the norm is
  x^{q+1}). Applied: relabeled the shown map as the FRI fold / squaring / decimation-in-time,
  and relocated the norm/trace-map name to the binary-tower FRI-Binius regime (Diamond–Posen,
  2024) where it is correct. The three-names claim is downgraded to two for this object and
  the norm name annotated into its proper characteristic. Not dropped.
- **B3 — GKR "verifier in nearly linear time" (§2). [CORR-A/D]** "The exact sense of GKR,"
  applied to arbitrary poly-time, overstated the theorem. Applied: qualified GKR's
  near-linear verifier to log-space-uniform, bounded-depth (NC-type) circuits with
  depth-dependent cost, and credited general poly-time delegation to the later SNARK/STARK/IOP
  machinery; corrected the title to *Delegating Computation: Interactive Proofs for Muggles*
  (STOC 2008). GKR retained as the citation for the delegation *asymmetry*.
- **B4 — crystallographic restriction as impossibility (§3). [CORR-D]** "Exactly one function
  no crystal class in nature can supply: execution certification" and "matter cannot furnish
  certainty" gave a metaphor the force of a theorem, and were falsified by the draft's own
  next sentence (every laptop certifies in software). Applied: demoted to an explicit analogy
  — spatial lattice symmetry vs. algebraic root-of-unity order are unrelated; certification is
  realized by choosing to compute in F_p (where 2^k-th roots exist), the real content being
  v₂(p−1) and the circle/ECFFT domain choice; commodity silicon already performs certificate
  checks. The two overclaim sentences are dropped as *claims*; the crystallographic reading is
  kept, labeled as a memorable parallel that constrains nothing. **[This is the single worst
  overclaim the honesty judge caught.]**
- **B5 — "information crystals" listed as novelty (§2). [CORR-D]** An information crystal is
  the ordinary STARK trace-LDE Reed–Solomon code; the circle/ECFFT evaluation domain is
  established prior art. Applied: removed the code from the novelty ledger, credited
  Circle-STARK/ECFFT, and relocated the novelty to the theorems ABOUT the codes (proximity
  gaps above Johnson).
- **B6 — proximity-gap law as "the theory's own mathematics" (§2). [CORR-D]** The
  list-decoding / proximity-gap law is the field's inherited foundation (BCIKS). Applied:
  attributed the law to the existing literature and narrowed the ownership claim to the
  specific increment — proximity gaps above the Johnson radius (the melting curve, Λ_max) for
  RS codes over smooth domains, plus the arithmetic self-averaging conjecture.
- **B7 — "Diamantane (the optimal compressor)" (§2). [CORR-D]** "Optimal" carried no metric,
  class, or proof. Applied: downgraded to the empirically minimal base field just above the
  melting curve for a given deployment point, located by search and shifting with the
  deployment point; scoped "compressor" to its defined map M ↦ E_w(M) + condensate index on
  sparse supports (a base-field / commitment layer, measured-optimal for one criterion, not a
  global theorem).
- **B8 — two-phase COMPUTE/CERTIFY "samples it" (§2). [CORR-A]** Naming the certify operation
  after its cheap half lumped the expensive prove step with cheap verify sampling — the exact
  blur §4 corrects. Applied: split into three cost-labeled steps — COMPUTE (produce trace),
  PROVE (commit and answer queries: expensive), VERIFY (sample: cheap) — and noted this is the
  standard IP/PCP/IOP role split plus delegation, not a new model distinction.

---

## PRIOR-ART LEDGER

*The load-bearing separation. The model of computation is entirely established and owned; the
corpus adds objects and theorems that sit INSIDE that model, not a new model. What a
skeptical complexity theorist signs is the left column as "old" and only the narrow right
column as "ours."*

### ESTABLISHED (not ours — the model and its standard apparatus)

| Component | Owner / date | Role in the machine |
|---|---|---|
| Arithmetic circuits / arithmetization over F_p | Strassen, Valiant (VP/VNP); Shpilka–Yehudayoff survey | The gate set (+, ×) and the guess-and-verify (algebraic-NP) shape |
| Boolean-in-arithmetic gadgets (x²=x; AND/OR/XOR polynomials) | Standard arithmetization (PCP era) | Boolean logic as a strict special case of field arithmetic |
| R1CS / Plonkish / AIR; unified by CCS | Deployed SNARK/STARK practice; CCS (Setty–Thaler–Wahby) | The gate-as-constraint model in three production dialects |
| Interactive Oracle Proof (IOP), generalizing PCP and IP | Ben-Sasson–Chiesa–Spooner, 2016 | The verification model; captures NEXP; FRI is an IOP of proximity |
| Schwartz–Zippel random-point soundness | Classical | Why sampling a finite field catches a cheating trace |
| Delegation / verifiable computation | Goldwasser–Kalai–Rothblum, STOC 2008 (+ later SNARK/STARK for general poly-time) | The framing: prover works, client verifies, soundness budgeted |
| BSS algebraic machine; Real RAM | Blum–Shub–Smale 1989 / BCSS 1998; Real-RAM tradition | The nearest field-machine ancestor; F_p is the finite member |
| Reed–Solomon trace-LDE code | Standard STARK object | The "information crystal" as an object — a renamed standard code |
| Circle / ECFFT evaluation domains | Circle STARKs (Haböck–Levit–Papini 2024/278); ECFFT (Ben-Sasson–Carmon–Kopparty–Levit 2021) | The lattice/smooth evaluation-domain choice for 2-smoothness |
| Proximity-gap / list-decoding soundness law | Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, FOCS 2020 (+ capacity conjectures) | The inherited soundness framework the increment sharpens |
| Church–Turing universality + recursive proof composition | Standard, deployed | One machine certifies every execution, including its own verifier |
| AO hashes (Poseidon, Rescue), BabyBear-class fields, FRI-Binius binary towers | Deployed crystalware; Diamond–Posen 2024 | The engineering register; binary-tower FRI is where norm-map folding is correct |

### WHAT THE CORPUS ADDS (ours — the OBJECTS and theorems, not the model)

| Contribution | What it is | What it is NOT |
|---|---|---|
| **Arithmetic self-averaging** (the one coined term) | The conjecture that the quenched system equals the annealed one — primes are interchangeable disorder | Not a new model of computation; a number-theoretic statement about the codes' behavior over disorder (the prime) |
| **Proximity gaps above the Johnson radius** — the melting curve, Λ_max | The specific new soundness bound for Reed–Solomon codes over smooth (2-power) domains, sharpening the inherited proximity-gap law | Not the proximity-gap law itself (that is BCIKS); only the increment above Johnson |
| **Field-design results** over smooth domains | The delineation by residue degree f = ord_n(p); norm rigidity; the circle domain as an f = 2 "twisted crystal"; the 2-adic-valuation / ECFFT domain analysis | Not a new evaluation-domain construction; new *theorems* about established (circle/ECFFT/multiplicative) domains |
| **Diamantane** (engineered artifact) | The empirically minimal base field just above the melting curve for a deployment point (located by search); its lossless map M ↦ E_w(M) + condensate index | Not "the optimal compressor" — no global-optimality theorem; a measured local optimum for one criterion; a base-field / commitment layer |
| **Crystalline** (engineered artifact) | The prover instantiating the above | Not a new proof system class; a construction inside the standard IOP/STARK model |
| **The crystallographic / crystallic framing** | A vocabulary and analogy (C_{2^k} "forbidden symmetry"; crystal vs. glass; certainty as an axis) that organizes exposition | Not a theorem, not a new universality class, not a physical constraint on computation — a memorable parallel only |

**The line, stated once.** The model is old and owned end to end: arithmetic-circuit
satisfiability, certified by an IOP, under the delegation framing — identical to every
transparent SNARK/STARK. Everything genuinely new is confined to the right column, and even
there the *objects* (the RS code, the evaluation domains) are standard; what is authentically
the corpus's own is the layer of **theorems** on top of them — proximity gaps above Johnson
(the melting curve / Λ_max) and the arithmetic self-averaging conjecture — plus the two
engineered artifacts that instantiate them. Not a new model, not a new class, not a new axis
of computation: a new crystal — new soundness mathematics for a standard code — inside the
old argument system.
