# Scan: Axiom A / Ergodic theory / Ergodic flow / Ornstein
# isomorphism theorem

Scanner batch (2026-08-04), transcribed verbatim by the
orchestrator from the read-only scanner's report (the scanner
cannot write files; transcription is faithful to its text).
Feeds R211 with notes/ergodic_round.md. Encyclopedia-absent vs
literature-absent kept distinct throughout.

## 1. Axiom A (en.wikipedia.org/wiki/Axiom_A)

- DEFINITION, found, exact: "Let M be a smooth manifold with a
  diffeomorphism f: M→M. Then f is an axiom A diffeomorphism if
  the following two conditions hold: 1. The nonwandering set of
  f, Ω(f), is a hyperbolic set and compact. 2. The set of
  periodic points of f is dense in Ω(f)."
- STABLE/UNSTABLE SPLITTING definition: CONFIRMED ABSENT (no
  explicit tangent-bundle decomposition on the page).
- STRUCTURAL STABILITY, found, exact: "An important property of
  Axiom A systems is their structural stability against small
  perturbations. That is, trajectories of the perturbed system
  remain in 1-1 topological correspondence with the unperturbed
  system." And: "A diffeomorphism f is omega stable if and only
  if it satisfies axiom A and the no-cycle condition."
- SPECTRAL DECOMPOSITION (basic sets): CONFIRMED ABSENT.
- SRB MEASURES: CONFIRMED ABSENT.
- Expanding-maps-as-no-stable-direction: CONFIRMED ABSENT.

## 2. Ergodic theory (en.wikipedia.org/wiki/Ergodic_theory)

- MEASURE-PRESERVING SYSTEM: no boxed definition; used as
  working notation: "Let T: X→X be a measure-preserving
  transformation on a measure space (X,Σ,μ)..."
- ERGODICITY, found, exact: "T is ergodic if for every E in Σ
  with μ(T⁻¹(E) Δ E)=0 (that is, E is invariant), either
  μ(E)=0 or μ(E)=1."
- BIRKHOFF, found, exact with hypotheses: "lim_{n→∞}
  (1/n)∑_{k=0}^{n−1} f(T^k x) = (1/μ(X))∫f dμ for almost all x"
  — holding "when T is ergodic, μ is invariant, and f∈L¹(μ)."
- WEAK/STRONG MIXING: CONFIRMED ABSENT (hyperlink only).
- KOLMOGOROV–SINAI ENTROPY: CONFIRMED ABSENT (referenced, not
  defined).
- Doubling map / Bernoulli shift examples: CONFIRMED ABSENT
  from this page. FOLLOW-UP on the dedicated "Dyadic
  transformation" page: expansion rate 2 SOURCED ("the
  denominator ... is the Jacobian determinant of the
  transformation, here it is just the derivative of T and so
  T′(y) = 2"); KS entropy = log 2 CONFIRMED ABSENT even there;
  Lyapunov exponents CONFIRMED ABSENT there. Net: the
  expansion-rate-2 fact is sourced; KS-entropy = log 2 and any
  Lyapunov statement are LITERATURE-STANDARD-BUT-ENCYCLOPEDIA-
  THIN — a precisely located gap, own-knowledge-fenced until a
  non-encyclopedia source is fetched.

## 3. Ergodic flow (en.wikipedia.org/wiki/Ergodic_flow)

- FORMAL FLOW DEFINITION: CONFIRMED ABSENT (page assumes it).
- NAMED EXAMPLES, found: geodesic flow and horocycle flow on
  closed hyperbolic surfaces ("ergodic flows occur in geometry,
  through the geodesic and horocycle flows of closed hyperbolic
  surfaces"; the flows identified with actions of the diagonal
  subgroup A and lower-unitriangular subgroup N on the unit
  tangent bundle); induced flows; special flows.
- SUSPENSION / FLOW-UNDER-A-FUNCTION: PRESENT under the name
  "flows built under ceiling functions" ("A ceiling function h
  is a function in A with h ≥ ε1 with ε > 0") — dense,
  specialist-level treatment.

## 4. Ornstein isomorphism theorem
##    (en.wikipedia.org/wiki/Ornstein_isomorphism_theorem)

- STATEMENT, found, exact: "if two Bernoulli schemes have the
  same Kolmogorov entropy, then they are isomorphic" — restated:
  "two Bernoulli shifts with the same entropy are isomorphic as
  dynamical systems."
- COMPLETENESS + SHARPNESS, found: entropy is a complete
  invariant for Bernoulli systems, and "The result is sharp, in
  that very similar, non-scheme systems do not have this
  property; specifically, there exist Kolmogorov systems with
  the same entropy that are not isomorphic."
- SCOPE (systems known Bernoulli), found: "finite stationary
  stochastic processes, Markov chains, subshifts of finite
  type, Anosov flows, Sinai's billiards, ergodic automorphisms
  of the n-torus, and the continued fraction transform"; plus
  "factors of Bernoulli shifts are isomorphic to Bernoulli
  shifts."
- LIMITATION GAP: the Kolmogorov-not-Bernoulli sharpness is
  stated but NO concrete named counterexample pair is given on
  the page.

## Scanner's three-line digest (verbatim)

Axiom A's core definition, Ω-stability, and structural stability
are cleanly sourced; spectral decomposition/basic sets and SRB
measures are confirmed absent from that page. Ergodic theory's
page nails the ergodicity definition and Birkhoff's theorem
exactly but is thin on mixing/entropy/doubling-map content — the
doubling map's expansion-rate-2 fact was recovered from a
separate dedicated page, while KS-entropy=log(2) and Lyapunov
exponents remain unsourced from any Wikipedia page checked.
Ergodic flow gives real content on geodesic/horocycle flows and
ceiling-function suspensions but no formal flow definition;
Ornstein's theorem is fully and precisely sourced, including its
sharpness caveat and Bernoulli-system scope list, though without
a concrete Kolmogorov-not-Bernoulli counterexample.
