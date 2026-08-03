# Gauge theory — focused review against the corpus

Orchestrator note (2026-08-03, user: "do a focused lit review on
gauge theory," Wikipedia page). Scanner dispatched (raw-fetch; its
transcription will land beside this note). Structure: what the corpus
already holds on gauge (three banked facts), what the review adds
(two new lenses, one registered question), and the honest overall
verdict. Feeds R146. Not banked.

## The banked gauge inventory (consult-backwards first)

1. **THE GAUGE SECTOR IS ABSENT — a theorem-grade named absence.**
   R104 banked it; R138.5 (Noether II) confirmed it from the other
   side: the second Noether theorem is NOT POSABLE here — the
   would-be local-symmetry role (the ε-family) fails, and the one
   exact identity found (Q + E_even = n·t) is ORTHOGONALITY, not
   Bianchi. The crystal has global covariance (AGL) and no local
   gauge freedom. Every import below must survive this.
2. **"Gauge" already has an in-model meaning: generator artifact.**
   R102's lesson (raw block-shape is generator-dependent; 8 = 185^17
   caught in the act) is exactly gauge-dependence = unphysical
   coordinate choice; the covariance audit (P6, builder job 3 in
   flight) is the model's gauge-fixing program; B6's
   species-vs-orbit method is its Faddeev–Popov (counting orbits,
   not representatives). This usage is DESCRIPTIVE (redundancy of
   description) — matching the modern view of gauge symmetry, and
   needing no dynamics.
3. **Anomaly vocabulary is banked at mod 8.** R100 (Maslov = the
   mod-8 anomaly, A3 its signature) + the sourced CS
   framing-anomaly formula (#116); R101 banked BRST as naming the
   type count. These are NAMINGS with fences, not mechanisms.

## What the review adds — two lenses and a question

**LENS 1 (the sharp one): characters = flat gauge fields on the
ring; the momentum face = gauge moduli.** A flat U(1) connection on
a circle is classified by its holonomy; the discrete version on the
n-cycle: flat 𝔽/U(1)-valued connections up to gauge equivalence =
characters of ℤ/n = Ĝ. So the crystal's dual/angular/momentum face
(the "phase is the angular" identification, d659371) IS the moduli
space of flat gauge fields on the domain-as-ring, and a character
evaluation is a WILSON LOOP (holonomy around the cycle — the
Aharonov–Bohm observable: phase without local field). This composes:
R143's character law (canonical phases = characters) reads as "the
canonical amplitudes are Wilson-loop values"; the banked rotation
number (AngularMomentum.lean) is the winding that the holonomy
measures. Precondition test expected to PASS (needs only the cycle
structure + characters, both banked). NOTE the tree/ring split:
the ultrametric tree has NO loops (no holonomy — matches the trivial
bundle, angular note row 8); all holonomy lives on the archimedean
ring — gauge structure is an ANGULAR-face phenomenon, consistent
with banked fact 1 (the tree side has no gauge sector to find).

**LENS 2: gauge-fixing = the covariance audit, Faddeev–Popov = orbit
counting.** Already half-banked (fact 2); the review's contribution
is the NAMING at its standard home — one sentence each once the
audit lands. No new content.

**REGISTERED QUESTION (the honest extension frontier): the lattice
gauge extension.** Wilson's lattice gauge theory puts group elements
on EDGES with matter on vertices and a plaquette (flatness) action.
The crystal has vertex data only. A gauge EXTENSION in the R124/R142
sense would add edge variables on the cycle (or tree) with a design
law tying flatness to the crystal condition. Is there any banked
phenomenon that WANTS this (an observable that is a function of edge
differences rather than site values)? Candidate: the antipodal-pair
bookkeeping (bonds, Q = (n/2)B) is edge-shaped — the Kekulé/dimer
covering (cc1a6fe) as matter on a matching. Register as a question
with the R138.5 fence attached: if no banked observable needs edge
variables, the extension is unmotivated and the absence row stands.

## The honest verdict (pre-scan)

Gauge theory's three pillars — local redundancy, connection/curvature,
holonomy observables — land in-model as: (1) redundancy = generator
choice, already banked and DYNAMICS-FREE; (2) connection/curvature =
absent (no gauge sector, theorem-grade); (3) holonomy = PRESENT and
banked under other names (characters, rotation number) but ONLY on
the angular/ring face. One sentence: **the crystal has gauge
REDUNDANCY and gauge HOLONOMY but no gauge DYNAMICS — the middle
pillar is the named absence, and the two outer pillars were banked
before they were named.** The mod-8/framing-anomaly material is the
one place a "gauging obstruction" reading might attach — flag only,
R100's fences intact.

## For R146

(a) Adjudicate LENS 1 (characters = flat connections/Wilson loops on
the ring; momentum face = gauge moduli): precondition test, then
naming-bar banking; must state the tree/ring split explicitly and
cite R143-as-landed + AngularMomentum + d659371's addendum. (b) The
three-pillar verdict as a summary claim (redundancy banked / dynamics
absent / holonomy angular) citing R102, R104/R138.5, and lens 1.
(c) One-sentence namings contingent on the builder's covariance audit
landing: gauge-fixing and Faddeev–Popov at their standard homes.
(d) The lattice-gauge extension: REGISTER the question (do not
develop) with the edge-shaped-observable test as its gate. (e) The
anomaly flag: whether "obstruction to gauging AGL" is even POSABLE
given fact 1 — one paragraph, expected fence-and-close. (f) Consume
the scanner's file (Weyl attribution; the redundancy-not-symmetry
phrasing if sourced; Noether-II linkage if present — R138.5 stakes).
(g) Fences: no dynamics on the base object; no claim that the
absence of gauge dynamics is a deficiency (it is a result); nothing
feeds BIT-GAIN.
