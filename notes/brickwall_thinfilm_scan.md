# Brick wall / thin film near the horizon — deep-read note

Liu & Zhao, "The entropy calculated via brick-wall method comes from a
thin film near the event horizon", Int. J. Mod. Phys. A **16**(23)
(2001) 3793–3803 (received 11 Dec 2000). User-supplied PDF, read in
full by the ORCHESTRATOR (not a scanner report — I read all 11 pages
directly, so quotes below are first-hand). Feeds R113. Not banked.

The user's framing: *"the same phenomenon in black holes is called
brick-wall"* — and the paper's own title asserts exactly that
identification, which is why this note sits beside
`notes/crystalfilm_scan.md`.

## 1. The original brick wall ('t Hooft 1985, ref. 6 in the paper)

- SETUP. Schwarzschild, `ds² = −(1−2M/r)dt² + (1−2M/r)^{-1}dr² + …`,
  horizon `r = 2M`, `T = 1/β = 1/(8πM)`. Scalar field, WKB:
  `k_r² = [(1−2M/r)^{-1}E² − (m₀² + l(l+1)/r²)](1−2M/r)^{-1}`.
- The free energy `βF = Σ_E ln(1−e^{−βE})` → `−β∫Γ(E)/(e^{βE}−1) dE`
  with `Γ(E)` the state count, via the semiclassical rule
  `Γ(E) = ∫(2l+1)dl (1/π)∫k_r dr`.
- **THE DIVERGENCE AND THE CUTOFF (exact):** *"due to the divergence of
  state density near the horizon, one must assume that the wave
  functions should have a cutoff distance `h` from the horizon. In the
  meantime, we need an infrared cutoff `L`."* Integration region
  `r_h + h ≤ r ≤ L`, `L ≫ r_h`. So: **TWO cutoffs, UV (`h`, the brick
  wall) and IR (`L`).**
- Result (their eq. 14), keeping leading terms `h^{-1}`, `L³`, log:
  `F = −(2π³/45β⁴)(16M⁴h^{-1} + (1/3)L³ + 32M³ ln(L/h))`.
- **THE THREE TERMS AND THE HAND-WORK (exact):** *"the first term is
  the only one that is proportional to the area of black hole horizon,
  and the following two terms must be abandoned. The second term
  including `L³` was explained as a contribution of the vacuum
  surrounding the black hole, and the last term was simply neglected."*
- **THE TUNING (their eq. 15):** `S = β²∂F/∂β = (1/4)·A_h/(90βh)`, so
  `S = (1/4)A_h` **iff** `h = T/90 = 1/(90β)`. The Bekenstein–Hawking
  value is obtained **by choosing the cutoff**, not by deriving it.
- Also forced: the **little-mass approximation** `m₀ = 0`, needed only
  to separate the `E` and `r` integrations.

## 2. The improvement: a THIN FILM, not a half-space

- **THE MOVE (exact):** *"Now that the density of quantum states near
  the black hole horizon is divergent, why do we not think of only an
  infinitesimal thin layer near the horizon so that the sum of states
  in the thin layer may be definite. One can take that the free energy
  of a black hole is contributed only by the thin layer."*
- Integration region becomes `r_h + ε ≤ r ≤ r_h + ε + δ`: **`ε` = the
  film's distance from the horizon, `δ` = its thickness.** Both
  infinitesimal.
- Result (eq. 17): `F = −(32π³M⁴/45β⁴)·δ/(ε(ε+δ))`, and (eq. 18)
  `S = (1/4)·(A_h/90β)·δ/(ε(ε+δ))`, giving `S = (1/4)A_h` **iff**
  `δ/(ε(ε+δ)) = 90β = 90/T`.
- **WHAT THE RESTRICTION BUYS (all three drawbacks, exact):** the `m₀²`
  term *"disappears naturally because of the thin film model … in
  contrast to the original brick-wall method where `m₀ = 0` is
  arbitrary"*; and *"The term including `L³` and the logarithm term do
  not appear now."* I.e. **the unwanted terms are never generated
  rather than subtracted** — the improvement is a RESTRICTION OF THE
  DOMAIN OF INTEGRATION, not a cancellation.
- Structural point worth keeping: only the **combination**
  `δ/(ε(ε+δ))` appears — position and thickness are not separately
  meaningful, one tuned combination is.
- **THE MOTIVE (exact):** *"the fundamental problem is why the entropy
  of scalar field or Dirac field surrounding a black hole is the
  entropy of the black hole itself … The entropy calculation of a black
  hole should be only related to its horizon."* The film localizes the
  entropy AT the horizon.

## 3. Schwarzschild–de Sitter: the payoff case

- Two horizons (`r_h` black hole, `r_c` cosmic) from the cubic
  `1 − 2M/r − Λr²/3 = 0` (`9M²Λ < 1`), with **different surface
  gravities hence different temperatures** — so the total system is in
  **thermal NON-equilibrium** and *"it is impossible to calculate the
  entropy of this space–time via the original brick-wall method"*
  (which is built on equilibrium thermodynamics).
- The thin-film method still works because **each film is locally
  equilibrium**: *"Although the total system is thermal nonequilibrium,
  the thin film can be taken as a thermal equilibrium system."*
- Two films, two tunings (eq. 30): `δ_c/(ε_c(ε_c+δ_c)) = 90/T_c` and
  `δ_h/(ε_h(ε_h+δ_h)) = 90/T_h`, giving `S = (1/4)A_c + (1/4)A_h`.

## 4. Reading notes for R113 (candidates, NOT adjudicated)

- **A. The band as the film.** Their claim "all the entropy comes from
  a thin shell, not the bulk" is our holographic reading (R93) in its
  physics home. Test: is our band a *shell of the object* or a *probe
  of the observer*? R109 says the latter — a possible type mismatch.
- **B. The tuning rhyme, and its poison.** `h = T/90` (or the `δ,ε`
  combination) is an arbitrary parameter FIXED BY MATCHING to the known
  answer `A/4`. Our knife-edge `q·log₂p = n` is by contrast **derived**
  (capacity), not fitted. So the rhyme is real but the ANALOGY RUNS
  THE WRONG WAY: transporting the brick-wall move to us would be
  circular (choose the band to give the known count). Sharpest
  kill-test of the batch — and if it holds, the honest product is a
  CONTRAST, not an identification.
- **C. Restriction vs subtraction — the one live idea.** R111 killed
  the sieve because its main term could be neither exact nor cheap.
  The thin-film move is NOT inclusion–exclusion: it **shrinks the
  domain so the unwanted terms never arise** (`L³` and the log simply
  never appear). Does a domain-restriction analogue exist for the
  count — a sub-region of configuration space provably carrying the
  whole answer? Note the trap: their restriction is justified *by the
  divergence*, and ours has none (item D).
- **D. THE STRUCTURAL DISANALOGY.** Their cutoff regulates a genuine
  DIVERGENCE (state density blows up at the horizon). R110 banked
  **finitely many scales** (fold filtration closes at `v = log₂n`) and
  R109 banked that our obstruction is **cost, not pathology**. A finite
  but unaffordable count is not a divergence. If the brick-wall
  mechanism *requires* a divergence to regulate, the frame is VOCAB.
- **E. The convention-defined-transition pattern (third instance).**
  R107 banked the offset yield point as *"arbitrarily defined"*; here
  the cutoff is fitted; ours (`ε_c`) had two convention values. Three
  independent literatures where the transition parameter is a
  CONVENTION — and ours is the one with a derived alternative.
- **F. Two horizons, two temperatures, one nonequilibrium system.**
  Local-equilibrium films where no global equilibrium exists. Possible
  contact with the R103.4 bimodality (two branches in the transition
  band) and with R105's no-symbol/configuration-dependence finding —
  or a pun. Adjudicate, do not assume.

---

## 5. Mukohyama & Israel 1998 (scanner report, raw-PDF verified)

"Black holes, brick walls and the Boulware state", Phys. Rev. D **58**,
104005 (1998), arXiv:gr-qc/9806012 (YITP-98-35). Scanner downloaded the
PDF by curl and ran pdftotext itself — every quote below checked against
raw extracted text, not a fetch summary. No erratum/withdrawal.

- CONTRIBUTION: not a criticism and not a generalization (NO Dirac
  field, NO Kerr — searched, zero hits; real scalar throughout) but a
  REINTERPRETATION — the brick-wall configuration's correct ground
  state is the BOULWARE state, and once identified, the feared huge
  near-wall energy densities and back-reaction cease to be problems.
  Their summary: 't Hooft's model *"does provide a perfectly
  self-consistent description of a configuration which is
  indistinguishable from a black hole to outside observers …
  providing one accepts the ad hoc but plausible ansatz (3.20) for a
  Planck-length cutoff near the horizon."*
- (1) THE CUTOFF — fit, but a UNIVERSAL fit. They impose
  `S_wall = S_BH at T_∞ = T_H` (eq. 3.19) and solve for the wall
  altitude: **`α = l_pl·√(N/90π)`** (eq. 3.20), *"very near the Planck
  length if the effective number N of basic quantum fields in nature is
  on the order of 300."* Their defence: *"It is significant and crucial
  that the normalization (3.20) is universal, depending only on
  fundamental physics, and independent of the mechanical and
  geometrical characteristics of the system."* Their own epistemic
  label, verbatim: *"ad hoc but plausible."* So — fitted ONCE, then
  system-independent. **THE CUTOFF IS SET BY A SPECIES COUNT.**
- (2) THE DIVERGENCE: *"the coefficient of proportionality is formally
  infinite, corresponding to the fact that modes of arbitrarily small
  wavelength can exist close to the horizon or partition. (This,
  incidentally, yields the correct answer—infinity—for the entropy of a
  classical black hole.) But an infinitely sharp boundary violates
  quantum mechanics."* Wall terms `∝ α^{-2}`, diverging as `α→0`.
  So the divergence is real classically; what is unphysical is the
  infinitely sharp boundary.
- (3) THIN LAYER — PRESENT THREE YEARS BEFORE Liu–Zhao, independently
  (1998 vs 2001, so neither endorsement nor criticism is possible):
  the combined stress-energy *"remains bounded near horizons, and
  integrates virtually to zero for a very thin layer near the wall"*;
  and the near-wall gas contribution is *"proportional to the wall
  area, and diverging like (∆r)^{-1} when ∆r→0."*
- (4) THE VOLUME TERM: neither subtracted nor renormalized nor
  defended — set aside as expected and uninteresting: *"A volume term,
  proportional to (4/3)πL³, representing the entropy and mass-energy of
  a homogeneous quantum gas in a flat space … This is the result that
  would have been expected, and we do not need to consider it in
  detail."*
- (5) ENTANGLEMENT — endorsed as the promising reading but explicitly
  held at arm's length: entanglement entropy *"is proportional to the
  area of the dividing wall … However, the coefficient of
  proportionality is formally infinite"*, and the caveat, theirs:
  *"the concentration of entropy at the wall is an artifact of the
  model or of the choice of Fock representation … localization of
  entanglement entropy is not an entirely well-defined concept … or
  invariant under changes of the Fock representation."* R113 must NOT
  treat this paper as settling the entanglement reading either way.

### Scanner's flags
- Strongest: the "ad hoc but plausible / universal" self-assessment
  (the precise fit-vs-derivation answer, in the authors' words), and
  the species-count cutoff formula `α = l_pl√(N/90π)`.
- The thin-layer picture is independently PRIOR to Liu–Zhao.
- The paper's own open question: wall-localized entropy may be a
  representation artifact.

---

## 6. Zaslavskii 2003 (scanner report, raw-PDF verified) — NOT a brick-wall paper

"Boulware state and semiclassical thermodynamics of black holes in a
cavity", O. B. Zaslavskii, Phys. Rev. D **68** (2003) 127502,
arXiv:gr-qc/0310090v1. Same raw-PDF verification discipline.

**HEADLINE: the paper is about the HAWKING TEMPERATURE, not entropy.**
It shares the Boulware-state/reflecting-shell setup with
Mukohyama–Israel but answers a different question, so four of the five
requested items are CONFIRMED ABSENT (cutoff-fixing, thin-film
localization, volume term, entanglement/species/holographic bound —
zero hits for "entangl", "species", "holograph", "information").

- ABSTRACT (verbatim, load-bearing): the quantum correction to the
  Hawking temperature *"is proportional to the integral of the trace of
  the total quantum stress-energy tensor over the whole space from the
  horizon to infinity. For the shell, sufficiently close to the
  horizon, the leading term comes from the boundary contribution of the
  Boulware state."*
- THE GAP IT FILLS (exact): *"it was usually implied that the region
  outside the shell represents the usual vacuum, giving no contribution
  to thermodynamics. Meanwhile, actually the space outside the shell is
  not empty."*
- ON ENTROPY (exact, and why it cannot arbitrate Liu–Zhao): *"The outer
  region does not contribute to the entropy either since the Boulware
  state does not possess thermal properties."* A zero-entropy
  non-thermal state — a different regime, not a verdict on the
  thin-film claim.
- THE DIVERGENCE (the one on-target item, exact): *"If the radius of
  the shell decreases further, `T_µν^B` diverges like `(1 − r₊/R)^{-2}`,
  quantum backreaction fails to be small, and the perturbation theory
  ceases to work."* Framed as the HONEST LIMIT OF VALIDITY, explicitly
  NOT as something to regulate away — the opposite epistemic move from
  't Hooft's regulate-and-fit. Same power-law SHAPE as the `α^{-2}`
  divergence in Mukohyama–Israel, different question.
- CITATION LINK: none in either direction between the two papers; no
  shared authors. (Zaslavskii's ref. [7] cites W. Israel's classical
  junction-conditions paper, Nuovo Cimento B 44, 1 — printed "1996",
  almost certainly a typo for 1966; unrelated topic, not a link.)

### Orchestrator note (feeds the stress-tensor thread, DEEP §"THE STRESS
### TENSOR AND THE CAPACITY LEDGER")

Zaslavskii's formula shape — an observable equal to **the integral of
the TRACE of the stress tensor over the whole space** — transports to us
as a NULL: our Patterson's trace is `P(0) = t` (fixed by the weight
constraint) and its integral is `Σ_u P(u) = t²` (fixed). Both are
constants of the problem, carrying zero configuration-dependent
information. So the trace-integral observable is **blind by
construction** here, which CONFIRMS the R97/R98 totals-never-split
ceiling from an independent direction: even the physics literature's
own stress-tensor observable is a total.
