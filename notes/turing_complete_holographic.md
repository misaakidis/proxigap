# Turing-complete holographic / optical computing — what exists, honestly

*2026-07-22, research agent (branch `claude/autonomous-research-brainstorm-6uyjyw`). New focus:
COMPUTATION (certification set aside). Charge: survey Turing-complete holographic/optical computing
rigorously; distinguish THEORETICAL models from PHYSICAL realizations; verify every
Turing-completeness result at source, never from memory. Discipline modeled on
`CORRECTION_only_math_certifies.md` and `time_crystal_direction.md` (both retracted overclaims made
"enthusiastically"). Framing: `optical_fft_with_dvd_light.md`, `optical_llm_token_speed.md`,
`graphene_plasmonic_gates.md`, `holography_connection.md`, `computing_over_the_field.md`,
`crystallic_computation_model.md`.*

**Tag key.** **[VERIFIED source]** = confirmed this session against the cited paper/PDF/abstract.
**[EXACT]** = a rigorous definitional or mathematical identity (elementary, not in dispute).
**[GROUNDED]** = a synthesis/judgment well-supported by the verified facts + framing, but not a single
cited theorem. **[OPEN]** = not settled. **[REFUTED]** = a tempting claim that is false; recorded so it
is not made.

---

## 0. VERDICT (front-loaded)

**Does a Turing-complete holographic/optical machine exist?**

- **(a) As a THEORETICAL model — YES, and it is proved. [VERIFIED source]** Two independent optical
  models are established as Turing-universal:
  1. The **continuous space machine (CSM)** of **Naughton & Woods** — Turing-universal, and in its
     unbounded form *super*-Turing (decides a Type-2/Turing-undecidable ω-language). [VERIFIED source:
     Naughton, MCU'01; Woods–Naughton, *On the Computational Power of a Continuous-Space Optical Model*]
  2. **Geometric ray/beam tracing** — 3D optical beam tracing is **undecidable / PSPACE-hard**
     (Reif–Tygar–Yoshida, FOCS 1990), and **2D ray tracing with ABCD thin lenses + plane mirrors is
     Turing-complete** (arXiv:2606.24218, 2026). [VERIFIED source]
  **But the universality lives entirely in the idealization.** Every one of these models is universal
  *only because it assumes* one of: (i) unit-cost **nonlinear** primitives the model grants for free
  (pointwise image *multiplication* and amplitude *thresholding* in the CSM), (ii) **unbounded**
  spatial/amplitude resolution (exponential physical resource), or (iii) **exact real coordinates and
  unbounded ray bounces** (ray tracing). Woods himself flags his own PSPACE-in-poly-time results as
  "quite unrealistic from the point of view of optical implementations." [VERIFIED source]

- **(b) As a SCALABLE PHYSICAL device — NO. [GROUNDED]** No optical/holographic machine has ever
  scaled to a general-purpose CPU, for four verified reasons that are the same walls the framing notes
  already named: **weak/power-hungry nonlinearity** (THE bottleneck — the missing cascadable optical
  transistor), **no scalable optical RAM** (bistable latches exist but do not compose into a register
  file), **the O-E-O (optical→electronic→optical) tax** on every nonlinear/feedback step, and
  **analog ≈ 8-bit precision** (no exact arithmetic). Optics supplies the *linear* layer beautifully
  and cheaply; it does not supply the other three Turing ingredients at scale.

- **(c) What optics LACKS, in one line. [EXACT + GROUNDED]** A composition of linear maps is a single
  linear map. Holograms, 4f correlators, and diffractive nets are all linear optics, so **a stack of
  them collapses to one matrix** — verified empirically for diffractive nets ("the entire diffraction
  phenomenon between input and output planes can be squeezed into a single matrix operation"
  [VERIFIED source]). Linear optics therefore can *never* be Turing-complete on its own: it has the
  linear-algebra ingredient and (via volume holograms) a memory ingredient, but it lacks **nonlinearity**
  and **feedback/branching (control flow)**. Universality requires bolting those two on.

- **The holographic specialty. [GROUNDED]** Holography contributes exactly the **LINEAR + MEMORY**
  substrate: a *stored linear operator* (a recorded matrix/weight bank), *delocalized associative
  memory* (content-addressable recall), and a *massively parallel interconnect* (Psaltis's volume-
  holographic weights). It is never itself the nonlinearity or the controller. In every working
  "holographic computer" (Psaltis optical neural nets), the nonlinearity is supplied by *separate*
  nonlinear devices/detectors and the control by external electronics. **Holography is the substrate a
  universal machine is built *on*, not a universal machine.**

- **The minimal recipe to make our holographic bench Turing-complete. [GROUNDED]**
  `LINEAR (have it: 4f / hologram / D2NN)` **+** `NONLINEARITY (add: graphene saturable absorber or SOA
  or photodetector square-law as the activation, and the pointwise product for fan-in)` **+**
  `STATE/MEMORY (add: an optical bistable flip-flop/latch, or the volume hologram as a slow store)`
  **+** `FEEDBACK/BRANCHING (add: a re-injection loop whose thresholded output is the conditional)`.
  That object is exactly a **nonlinear analog recurrent network** — Siegelmann–Sontag territory:
  Turing-complete with finite precision + unbounded time. Physically it is a noisy analog dynamical
  system, not an exact digital CPU.

- **The honest analog-vs-exact placement. [GROUNDED, per `computing_over_the_field.md`,
  `crystallic_computation_model.md`]** Such a machine computes over **R/C approximately** — it is the
  **Real-RAM / BSS analog computer over the continuum**, *not* exact F_p arithmetic. In the
  idealization of exact reals it is even super-Turing (Siegelmann–Sontag), but that extra power is a
  **precision artifact** that analog noise destroys (~8 usable bits). It is powerful for approximate,
  parallel, light-speed linear algebra; it is **useless for exact or self-certifying computation**
  (you cannot Merkle-commit a real number, cannot sample R to bounded error). Fast-analog and
  exact-certified are, as ever, *different machines*.

**One sentence.** *A Turing-complete holographic machine exists on paper and only on paper: the
optical models that are provably universal buy their universality with assumed unit-cost nonlinearity,
unbounded resolution, or exact-real coordinates — and the moment you build it, holography gives you
only the linear-map-plus-memory half, so you must add a nonlinearity, a latch, and a feedback loop,
at which point you have an analog recurrent computer over R that is fast, parallel, approximate, and
not the exact digital CPU the idealization advertised.*

---

## 1. The requirements for Turing-completeness, and exactly what optics supplies

A machine is Turing-complete iff it can simulate an arbitrary Turing machine. The standard ingredient
decomposition (the one the charge names):

| ingredient | what it does | optics |
|---|---|---|
| **linear ops** (add, weighted sum, transform) | the arithmetic/datapath | **easy, native, light-speed** — lens = 2-D Fourier transform in one propagation (`optical_fft_with_dvd_light.md`); hologram/4f = a stored matrix–vector product; D2NN = a fixed linear operator |
| **nonlinearity** (thresholding, AND/multiply, activation) | makes gates *restore* and *decide*; the only way to break linear separability | **the wall** — weak in ordinary media; needs a nonlinear material (graphene SA, SOA, saturable absorber, microring) or an O/E detour |
| **memory / state** | holds the tape/registers between steps | **partial** — volume holograms store (slow, analog); bistable latches store 1 bit; **no scalable optical RAM** |
| **feedback / branching** (control flow) | conditional next-step; the loop that makes it a *machine* not a *function* | **the second wall** — needs a re-injection loop + a thresholded conditional; every pass through it pays the O-E-O tax |

**Why linear-only optics is NOT Turing-complete. [EXACT]** A hologram, a 4f correlator, and a
diffractive deep neural network (D2NN) are all *linear* in the optical field: free-space propagation is
linear, and multiplying by a fixed phase/amplitude mask is linear. The composition of linear maps is a
linear map. So **a cascade of N diffractive/holographic layers, with no nonlinearity between them,
computes exactly one linear operator** — no more expressive than a single layer. This is not a
philosophical claim; it is verified for diffractive nets at source: *"For an all-optical D2NN made of
linear optical materials, the entire diffraction phenomenon that happens between the input and output
planes can be squeezed into a single matrix operation"* [VERIFIED source: PMC10302459 and the D2NN
literature]. A single linear map cannot compute AND/XOR of nonlinearly-separable inputs, cannot restore
logic levels, cannot branch — hence cannot be universal. In practice the one nonlinearity in a "deep"
D2NN is the **photodetector square-law** at the output (an O/E step), not an optical one [VERIFIED
source]. **Corollary [REFUTED]:** "holography is Turing-complete" is false as stated; holography is the
*linear + memory* substrate, and needs nonlinearity + feedback + control bolted on.

**The three hard requirements on the added nonlinearity. [VERIFIED source]** An all-optical logic
element must have (i) **cascadability** (output drives the next gate's input), (ii) **fan-out** (one
output drives several inputs), and (iii) **logic-level restoration** (output swing tighter than input,
i.e. an abrupt, saturating transfer curve). Cascadability and fan-out are "the most difficult
requirements to meet"; the lack of a strong, low-power, integrable optical nonlinearity "remains a key
bottleneck for optical computing" [VERIFIED source: azooptics / PhotoniX review / liquid-crystal
optical-transistor paper]. This is the physical form of "the nonlinearity wall" in
`optical_llm_token_speed.md`.

---

## 2. THEORETICAL MODELS — verified at source (what is genuinely proved vs hype)

### 2.1 Woods–Naughton continuous space machine (CSM) — the canonical optical model

**[VERIFIED source: Woods PhD thesis 2005 "Computational complexity of an optical model of
computation"; Woods, "Optical Computing and Computational Complexity", UC 2006; Woods–Naughton,
"Parallel and Sequential Optical Computing", OSC 2008 — text extracted from the PDFs this session.]**

- **The model.** The CSM computes in discrete timesteps over a number of **two-dimensional
  complex-valued images of fixed size and arbitrary spatial resolution**; data *and* program are stored
  as images. The constant-time primitive operations are:
  - `h`, `v` — the **discrete Fourier transform** along each axis (this is the lens/Fraunhofer step —
    **linear**, the optics-native part);
  - `*(i1,i2;i3)` — **pointwise multiply the two images** at i1,i2 → i3 (**nonlinear**: bilinear in
    the *data*, the fan-in coupling);
  - `+(i1,i2;i3)` — pointwise add (linear);
  - `ρ(i1,zl,zu;i2)` — **amplitude threshold/filter** with lower/upper thresholds (**nonlinear**: the
    activation/decision);
  - copy, scale.
  Complexity is measured in seven resources: time, grid, spatialRes, **amplRes** (amplitude
  resolution), **phaseRes**, **dyRange** (dynamic range), freq. [VERIFIED source]

- **Turing-universality. [VERIFIED source]** Naughton, *Continuous-space model of computation is Turing
  universal* (MCU'01): the CSM sequentially simulates any Turing machine with only a constant-factor
  time slowdown. The first universality proof used **constant grid but spatialRes exponential in the TM
  space**. The CSM also simulates **Type-2 Turing machines**, and there is an ω-language that is
  Type-2/TM-**undecidable** but CSM-**decidable** — i.e. in its unbounded form the CSM is *super*-Turing
  (this is the "arbitrary real inputs ⇒ power via nonuniformity" clause). [VERIFIED source:
  Woods–Naughton MURAL abstract: "a problem solvable with our model that is not Type-2 computable"]

- **Complexity characterizations (the restricted C2-CSM). [VERIFIED source]** The **C2-CSM** fixes
  amplRes = phaseRes = 2 (binary amplitude and phase) — the physically-motivated discrete restriction.
  Results:
  - **Parallel computation thesis verified:** "C2-CSMs computing in time T(n) are no more powerful than
    O(T²(n)) space-bounded deterministic Turing machines," and conversely parallel time corresponds
    within a polynomial to Turing **sequential space**.
  - **NC:** `NC ⊆ C2-CSM–SPACE,TIME(n^O(1), log^O(1) n)` (polynomial space, polylog time).
  - **PSPACE:** "polynomial-time C2-CSMs accept the PSPACE languages."

- **THE RESOURCE CATCH — and Woods states it himself. [VERIFIED source]** The PSPACE-in-polynomial-time
  result is **not** free lunch. Woods writes: *"to solve PSPACE-complete or NP-complete problems would
  require exponential space,"* and *"these results make use of exponential space-like resources. In
  particular, these algorithms used exponential spatial resolution (number of pixels)."* If you instead
  hold spatial resolution constant, you get the same classes only by making **amplRes and dyRange
  exponential** — which Woods calls *"an even more unrealistic method of optical computing"* — noting
  *"accurate multiplication of such values in optics is difficult"* and, bluntly, *"this kind of CSM is
  quite unrealistic from the point of view of optical implementations."* [VERIFIED source]
  **This is the identical wall as Gauss-sum factoring and the optical NP-solvers below:** the exponential
  cost is *conserved* — it moves from time into some physical resource (pixels, amplitude levels, energy),
  never vanishes. The honest reading of the CSM: it is a rigorous, Turing-universal *model* whose
  headline complexity results are powered by (a) assumed unit-cost nonlinear primitives (`*`, `ρ`) and
  (b) exponential spatial/amplitude resolution.

### 2.2 Geometric ray/beam tracing is Turing-powerful — but as idealized real-coordinate dynamics

- **Reif–Tygar–Yoshida (FOCS 1990), *The computability and complexity of optical beam tracing*.
  [VERIFIED source]** In purely geometrical optics, the ray-tracing decision problem (does a ray from a
  given start reach a given target?) is, depending on the element set, **undecidable**, **PSPACE-hard**,
  or **in PSPACE**. 3D systems of reflective objects (rational quadratic surfaces) or refractive objects
  (rational linear) give **undecidability**; the PSPACE-hardness is by "free path encoding" where **"the
  position of the ray encodes the memory of the Turing machine."** So *the ray coordinate is the tape*.
- **arXiv:2606.24218 (2026), *The 2D Ray Tracing Problem using ABCD Lenses and Mirrors is Turing
  Complete*. [VERIFIED source]** Answers the 1994 open question of whether 3D is needed: **2D** ray
  tracing with thin lenses (ABCD paraxial model) + plane mirrors is Turing-complete, by simulating a
  **reversible Turing machine** via a restricted 2-variable, linear-function flowchart realized
  geometrically. Uses **rational-valued inputs, spaces, and matrix entries**.
- **Honest reading. [GROUNDED]** This is a real and clean result, but note precisely what it is and is
  *not*: (i) The computation is the **discrete dynamical system of the ray's position/direction**, not
  linear *wave* optics computing by superposition — the individual ABCD segments are linear, but the
  **branching** is *geometric* (which mirror/edge the ray meets), a piecewise structure, exactly like
  billiards / piecewise-affine maps being Turing-complete. (ii) It is an **idealized model**: exact
  rational coordinates and **unbounded numbers of bounces** = unbounded precision + unbounded time.
  Physical rays diverge, attenuate, and blur, so a real bench realizes only a bounded prefix. It is the
  optical cousin of Siegelmann–Sontag (§3.3): universal in the idealization, precision-bounded in
  reality.

### 2.3 Reif–Tyagi parallel-optics complexity — speedup, not sequential universality

**[VERIFIED source: Reif & Tyagi, *Efficient parallel algorithms for optical computing with the DFT
primitive*, Applied Optics 36(29):7327, 1997.]** Optics performs an n-point DFT in **unit time** (a
nontrivial PRAM computation), captured by two models (DFT–VLSIO, DFT–circuit). Efficient parallel
algorithms follow for matrix/polynomial computation, sorting, string matching — within a polylog factor
of the optical lower bounds. Woods interprets this, plus Caulfield's unbounded-fan-in observation, as
optics naturally living in the **AC / TC** (unbounded-fan-in, threshold) parallel circuit classes.
**Placement [GROUNDED]:** this is about **parallel speedup within P/NC**, i.e. optics as a fast parallel
*coprocessor*, not about a single optical device being a sequential universal machine. It is the
strongest *honest* pro-optics computational-complexity result: light-speed massively-parallel linear
algebra + unbounded fan-in.

### 2.4 "Optics solves NP-complete problems" — the resource catch, verified

**[VERIFIED source]** A family of optical machines "solve" NP-complete problems (TSP, subset-sum,
3-SAT, Hamiltonian path) by physical brute force — an exponential number of traveling beams / delayed
paths / masked wavelengths explore all candidates in parallel (Oltean et al.; Shaked et al.; the
"trading space for time" architectures). **The catch is conserved exponential cost, always:**
- the number of **photons** required scales like N^N (energy blows up), and/or
- the **initialization/setup time** blows up: the **Haist–Osten erratum** to their optical-TSP scheme
  concedes that setting up the experiment "grows exponential with the number of cities," so the total
  time is exponential, not the advertised quadratic. [VERIFIED source]
**Verdict [GROUNDED]:** optics does **not** reduce the complexity of NP-complete problems; it relocates
the exponent from time into photons/space/energy/setup. Same physics as the CSM PSPACE result and as
Gauss-sum factoring: the exponential is never removed, only moved. Claims of "efficient optical NP
solving" are hype in every case audited.

---

## 3. PHYSICAL INGREDIENTS — state of the art (what cascades, what does not)

### 3.1 All-optical nonlinearity / logic gates — the bottleneck ingredient
**[VERIFIED source + VERIFIED, corpus `graphene_plasmonic_gates.md`]** Real demonstrated primitives:
SOA-based (semiconductor optical amplifier) gates and SR latches; **saturable absorbers** (a threshold
nonlinearity — the natural optical *activation*; graphene saturable absorbers mode-lock lasers
commercially); **microring resonators** (bistable/thermo-optic switching); **graphene plasmonic gates**
(single-plasmon-level nonlinearity; √SWAP, room temperature, ~100s-nm footprint — Calafell et al., npj
QI 2019); nonlinear liquid-crystal "optical transistors." **What stands / falls:** the *interaction*
exists (graphene's gaplessness → strong χ⁽³⁾, the "photons don't interact" objection FALLS); but
**cascadability + fan-out + logic-level restoration at low power** remain unmet at integration density
— the reason there is still no practical "optical transistor" you can wire into a CPU. This is the
`graphene_plasmonic_gates.md` three-phase doctrine's INTERACT block: *gapless graphene interacts, it
does not store.*

### 3.2 All-optical memory / flip-flops — real bits, no RAM
**[VERIFIED source]** All-optical bistable memory is demonstrated in several technologies: **coupled
laser diodes** (cross-coupled bistable laser), **SOA-based Mach–Zehnder SR latches** and clocked D
flip-flops, **injection-locked V-cavity lasers**. Performance: set/reset pulses ~0.2–1 pJ, switching
~75–150 ps, repetition up to ~2 GHz, contrast ~11 dB. **[GROUNDED]** So a *single* optical bit of state
exists and is fast. What does **not** exist is the composition into a scalable **register file / RAM** —
holding thousands of mutually-addressable bits with restoration, the way SRAM does. Optical memory in
practice is either (i) a few discrete latches or (ii) *delay-line* storage (light in flight — volatile,
capacity = length/c) or (iii) the volume hologram (§4, slow, analog). Requires a **gap** to pin a state
(`graphene_plasmonic_gates.md`: gapless media cannot store).

### 3.3 Feedback: photonic reservoir computing — a dynamical system, NOT Turing-complete
**[VERIFIED source]** Photonic reservoir computing (delay-line and network reservoirs) is the leading
*recurrent* optical-computation paradigm and is genuinely powerful: it is a **universal approximant of
fading-memory filters** (Grigoryeva–Ortega, *Echo state networks are universal*, 2018; *Fading memory
echo state networks are universal*, 2020). **But "universal" here means universal *function
approximation of stable filters*, not Turing-completeness. [EXACT]** The defining **fading-memory /
echo-state property** says the influence of the far past *decays to zero* — the reservoir *forgets*.
A Turing machine needs **unbounded, non-decaying memory** (an arbitrarily long tape read back exactly).
A fading-memory system is the *opposite* of unbounded memory, so a reservoir computer is **not**
Turing-complete; it is a trainable analog dynamical filter. (Do not conflate the two universalities —
this is the same category error as "D2NN is universal" in §1.)

- **The recurrent-net bridge (the honest way feedback CAN reach universality). [VERIFIED source]**
  Siegelmann–Sontag: a **recurrent neural network with rational weights** IS **Turing-complete**
  (arbitrary-but-finite precision + unbounded time); with **real weights** it is **super-Turing**
  (= Turing machine with advice; decides *non-recursively-enumerable* languages). **[GROUNDED]** The
  super-Turing power is manufactured entirely by **exact infinite-precision reals** — physically
  unrealizable (analog noise). This is the exact theoretical statement of the framing's "analog ≠
  exact": a nonlinear analog recurrent optical machine is Turing-complete *if* you grant it finite
  exact precision and unbounded time, and its apparent *beyond*-Turing power is a precision artifact.

### 3.4 Holographic memory + interconnects (Psaltis) — the substrate, cascade-limited
**[VERIFIED source]** Demetri Psaltis' program (from 1987): optical neural nets whose **interconnects
are volume holographic gratings recorded in photorefractive crystals**, formed *adaptively and
self-aligning* (learned weights); optical **associative memories** (content-addressable recall);
"holographically interconnected **nonlinear** devices." **[GROUNDED]** Two lessons: (i) holography
supplies the **linear interconnect / stored weight matrix** and the **associative (content-addressable)
memory** — a *memory-retrieval* primitive, not control flow; (ii) the **nonlinearity is a separate
device** (nonlinear thresholding elements/detectors between holographic layers), and the control is
external electronics. Even the canonical "holographic computer" is *holography-for-the-linear-part +
bolt-on nonlinearity + electronic control*.

### 3.5 What cascades, what does not — the O-E-O tax (why optics never became a CPU)
**[GROUNDED, per `optical_llm_token_speed.md`]** The linear layer cascades freely in the optical domain
(that is why the *forward pass* of a neural net is fast in glass). The **nonlinearity and the feedback
loop do not** cascade cheaply: each typically forces an **optical→electronic→optical** conversion
(detector → logic/sample → modulator), which reintroduces electronic latency, energy, and ~8-bit
quantization — and this O-E-O step *dominates* end-to-end latency. Every Turing ingredient optics is
weak at (nonlinearity, state, branching) is precisely a point where the signal must leave the optical
domain. That is the mundane, decisive reason optics has scaled as a **linear coprocessor** (interconnect,
matrix–vector, DFT) and **never as a general CPU**.

---

## 4. THE HOLOGRAPHIC SPECIALTY — what holography adds over generic optics

Generic linear optics already gives you the lens-Fourier transform and free-space propagation.
**Holography adds four things, all on the LINEAR + MEMORY side [GROUNDED, per `holography_connection.md`]:**
1. **A stored linear operator** — a hologram *records* a specific matrix/transfer function (the weight
   glass, the 4f filter plane is a Fourier hologram). You can store and swap trained operators.
2. **Delocalized / associative memory** — the hologram's defining property is delocalization (any
   fragment reconstructs the whole scene, blurrier); as *associative memory* it is content-addressable
   recall. This is the "digital hologram = RS codeword" structural identity of `holography_connection.md`
   §1 (delocalized encoding), used here as *memory*, not certification.
3. **Massively parallel interconnect** — volume holograms implement dense, reconfigurable all-to-all
   optical wiring (Psaltis) — the one thing electronics is genuinely bad at.
4. **Learned transforms** — photorefractive holograms record weights *adaptively* (holographic neural
   nets).

**Is there a genuine Turing-complete "holographic machine"? [GROUNDED — the key negative.]** No — not
from holography alone, and for the §1 reason: all four contributions above are **linear + memory**. A
hologram is a *stored linear map* and a *store*; composing holograms is still one linear map. **In every
realized holographic computer the nonlinearity and the control flow come from outside the hologram**
(nonlinear devices, detectors, electronics). So the accurate statement is: **holography is always the
LINEAR + MEMORY substrate a universal machine needs, never the nonlinearity or the controller.** It is
half (arguably 1.5) of the four Turing ingredients, supplied superbly; it is not the whole.

---

## 5. HONEST PLACEMENT — analog over R, not exact over F_p

**(a) The computational-model placement. [GROUNDED, per `crystallic_computation_model.md` §2,
`computing_over_the_field.md`]** A holographic/optical machine's native values are **continuous complex
amplitudes**. Its model of computation is therefore the **Real-RAM / Blum–Shub–Smale (BSS) algebraic
machine over R (or C)** — registers hold field elements of an *infinite* field, unit-cost arithmetic.
Note the branch: over an *ordered* field (R) BSS branches on a **sign test** `x ≥ 0` (a physical
comparator/thresholder can approximate this — it is the optical activation!); over C the branch is an
equality test. This is a *different* member of the Real-RAM/BSS family from the machine in
`crystallic_computation_model.md`, which is **Real-RAM with R replaced by the finite field F_p**. The
contrast is the whole point:

| | holographic/optical machine | the crystallic (certifying) machine |
|---|---|---|
| values | continuous amplitudes ∈ C | field elements ∈ F_p (finite) |
| model | Real-RAM / BSS **over R/C** | Real-RAM **over F_p** |
| arithmetic | **approximate** (~8 bits, analog noise) | **exact** (a 31-bit multiply is exact) |
| branch | sign/threshold test (analog) | equality/zero test (exact) |
| can self-certify? | **no** — can't commit a real, can't sample R to bounded error | **yes** — Schwartz–Zippel needs a finite domain |
| power in idealization | Turing-complete (finite precision) → super-Turing (exact reals, Siegelmann–Sontag) | Turing-complete; over F_p the BSS sign test vanishes and it *reduces to a TM* |

**(b) Why "analog ≠ exact" is the load-bearing distinction. [GROUNDED]** The optical machine's
theoretical strength (BSS-over-R, exact-real super-Turing) is precisely what physics denies it: analog
noise caps usable precision at ~8 bits, so the exact-real power is unreachable and the exact-F_p
certification is impossible. It is a **fast, parallel, light-speed, approximate** linear-algebra engine
— excellent as a compute *accelerator* behind a Freivalds/spot-check boundary
(`optical_llm_token_speed.md`), and a rigorous BSS-over-R model on paper — but it computes over the
continuum *approximately*, never exact F_p, and **cannot certify itself**.

**(c) Does a Turing-complete holographic machine EXIST? — the three-part answer.**
- **Theory: YES [VERIFIED source].** The CSM is Turing-universal (Naughton MCU'01) and super-Turing in
  its unbounded form; geometric ray tracing is undecidable/Turing-complete (Reif–Tygar–Yoshida 1990;
  arXiv:2606.24218 2026); a nonlinear analog recurrent optical net is Turing-complete in the rational
  Siegelmann–Sontag sense. Universality is *proved*, but always with an idealization (assumed nonlinear
  unit-ops, unbounded resolution, or exact reals).
- **Scalable physical device: NO [GROUNDED].** Blocked by weak/power-hungry nonlinearity (no cascadable
  optical transistor at density), no optical RAM, the O-E-O tax, and ~8-bit analog precision — the four
  reasons optics is a coprocessor, never a CPU.
- **Minimal recipe for our bench [GROUNDED].** To upgrade the holographic bench from "linear + memory"
  to Turing-complete, add exactly the two missing ingredients:
  1. **Nonlinearity** — a graphene saturable absorber (optical thresholding = the activation) and/or a
     square-law detector, plus the pointwise product for multiplicative fan-in;
  2. **Feedback + branching** — an optical (or O-E-O) loop that re-injects the thresholded output as the
     next input, the threshold decision serving as the conditional branch; the volume hologram or a
     bistable latch holds state across iterations.
  The result is a **nonlinear analog recurrent machine over R** — Turing-complete with finite precision
  + unbounded time, *approximate* in practice, and *not* the exact-F_p certifier. Fast-and-universal
  (analog) and exact-and-certified (digital) remain different machines.

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| CSM operations: h/v = DFT (linear), `*` = pointwise image multiply (nonlinear), `+` = add, `ρ` = amplitude threshold (nonlinear), copy/scale; 7 resource measures (spatialRes, amplRes, phaseRes, dyRange, …) | [VERIFIED source: Woods 2006 review + OSC 2008, PDF text extracted] |
| CSM is Turing-universal (constant-factor slowdown); super-Turing in unbounded form (decides a Type-2/TM-undecidable ω-language) | [VERIFIED source: Naughton MCU'01; Woods–Naughton MURAL abstract] |
| C2-CSM (amplRes=phaseRes=2): verifies parallel computation thesis (parallel time ↔ TM sequential space; T(n) time ⊆ O(T²) space DTM); NC ⊆ C2-CSM(poly space, polylog time); poly-time C2-CSM accepts PSPACE | [VERIFIED source: Woods review + OSC08] |
| PSPACE/NP-in-poly-time requires EXPONENTIAL spatialRes (pixels), or exponential amplRes/dyRange ("even more unrealistic"); Woods: "quite unrealistic from the point of view of optical implementations" | [VERIFIED source: OSC08 PDF, Woods' own caveat] |
| 3D optical beam tracing undecidable / PSPACE-hard; "ray position encodes the TM memory" | [VERIFIED source: Reif–Tygar–Yoshida, FOCS 1990] |
| 2D ABCD lenses+mirrors ray tracing is Turing-complete (reversible TM via 2-var linear flowchart; rational coords) | [VERIFIED source: arXiv:2606.24218, 2026] |
| Reif–Tyagi: optical DFT in unit time; DFT-VLSIO/DFT-circuit; efficient parallel algs within polylog of optical lower bounds; unbounded fan-in ⇒ AC/TC — parallel speedup, not sequential universality | [VERIFIED source: Reif–Tyagi, Appl. Opt. 1997] |
| Optical NP-complete "solvers" trade exponent time→photons (~N^N)/space/energy; Haist–Osten erratum: setup time exponential ⇒ total exponential | [VERIFIED source: Oltean et al.; Haist–Osten erratum; ScienceDirect "masking traveling beams"] |
| Linear D2NN cascade collapses to a single matrix operation; nonlinearity via photodetector square-law (O/E) | [VERIFIED source: PMC10302459; D2NN literature] |
| All-optical logic needs cascadability + fan-out + logic-level restoration; weak/low-density optical nonlinearity is THE bottleneck | [VERIFIED source: azooptics; PhotoniX review; Sci.Rep. liquid-crystal optical transistor] |
| Graphene plasmonic single-plasmon √SWAP (Calafell npj QI 2019); graphene saturable absorber = optical threshold nonlinearity; gapless ⇒ interacts, does not store | [VERIFIED, corpus: `graphene_plasmonic_gates.md`] |
| All-optical flip-flops real: coupled laser diodes, SOA-MZI SR latch, V-cavity; ~0.2–1 pJ, 75–150 ps, ≤2 GHz; single bit, no scalable RAM | [VERIFIED source: Optica/Wiley/Springer flip-flop papers] |
| Reservoir/echo-state computing = universal *fading-memory filter* approximator, NOT Turing-complete (fading memory = forgets far past = opposite of unbounded tape) | [VERIFIED source: Grigoryeva–Ortega 2018/2020] + [EXACT] |
| Siegelmann–Sontag: rational-weight RNN = Turing-complete (finite precision, unbounded time); real-weight RNN = super-Turing (=TM+advice; non-r.e. languages) — super-Turing is an exact-real precision artifact | [VERIFIED source] |
| Psaltis: volume-holographic photorefractive interconnects = adaptive linear weights; optical associative (content-addressable) memory; nonlinearity in *separate* devices | [VERIFIED source: Psaltis optical neural nets 1987–1990; Nature 1990, 2020] |
| Holographic machine = Real-RAM/BSS over R/C, approximate (~8 bit); ≠ exact F_p; cannot self-certify (no commit-a-real, no sample-R-to-bounded-error) | [GROUNDED, per `computing_over_the_field.md`, `crystallic_computation_model.md`, `optical_llm_token_speed.md`] |
| "Holography is Turing-complete" (as stated) | [REFUTED — linear substrate only; composition of linear maps is linear] |
| "Optics solves NP-complete problems efficiently" | [REFUTED — exponential resource is conserved, not removed] |
| "Reservoir/D2NN universality = Turing-completeness" | [REFUTED — universal *approximation*, not universal *computation*] |

*No files outside `notes/` touched. No experiments run (literature/definitional audit). PDFs of the
Woods thesis/review/OSC08, the 2026 ray-tracing paper, and the Reif–Tygar–Yoshida / Reif–Tyagi results
were read at source this session; framing drawn from the six cited in-repo notes.*
