# Navier–Stokes / Hodge / Reynolds — literature scan

Scanner report (feeds R103, task #166, 2026-07-30), transcribed by the
orchestrator. Three Wikipedia pages (live HTML). Not banked — for
R103 to adjudicate.

## 1. Navier–Stokes existence and smoothness

- (a) Official statement (exact): "Prove or give a counter-example …
  In three space dimensions and time, given an initial velocity field,
  there exists a vector velocity and a scalar pressure field, which
  are both smooth and globally defined."
- (b) SUPERCRITICALITY: present ONLY as a name-drop — "In 2016,
  Terence Tao … formalizes the idea of a 'supercriticality barrier'
  for the global regularity problem." The mechanism (energy estimates
  too weak at small scales, the scaling mismatch) is NOT explained on
  the page. GAP: if the cascade-as-fold-tower argument needs the
  mechanism, Tao 2016 is the primary source (not fetched).
- (c) Partial results (exact): 2D solved; Leray small-data global
  existence; Leray weak solutions ("may not satisfy the equations
  pointwise but do satisfy them in mean value" — note the
  aggregate-vs-pointwise phrasing IN THE SOURCE). The weak-vs-strong
  gap framing is not explicit on the page.
- (d) The page's own why-hard: the nonlinear convection term (v·∇)v.

## 2. Hodge conjecture

- (a) Statement (exact): non-singular complex projective X — "every
  Hodge class on X is a linear combination with rational coefficients
  of the cohomology classes of complex subvarieties."
- (b) Analytic-vs-algebraic tension: CONTENT-level PARAPHRASE, not a
  single quotable sentence (harmonic-form classes vs subvarieties;
  "which cohomology classes in H^{k,k} come from complex
  subvarieties?" is the page's own question form).
- (c) STRONGEST HIT: codim-1 PROVEN (Lefschetz (1,1): "Any element of
  H²(X,ℤ) ∩ H^{1,1}(X) is the cohomology class of a divisor … the
  Hodge conjecture is true for H²"), higher codim open, AND the named
  obstruction: "the Griffiths transversality theorem shows that this
  approach cannot prove the Hodge conjecture for higher codimensional
  subvarieties" — not merely unproven higher up; the natural
  generalization of the codim-1 technique is BLOCKED by a named
  theorem.
- (d) Integral version FALSE (Atiyah–Hirzebruch torsion example;
  Kollár: even mod-torsion versions fail) — rational coefficients are
  load-bearing.
- (e) Why-it-resists: INFERRED, not quotable ("no general mechanism to
  construct algebraic cycles from Hodge-theoretic data" is a
  synthesis).

## 3. Reynolds number

- Ratio of inertial/convective to viscous forces; low = laminar,
  high = turbulent.
- Critical values: pipe flow laminar < 2300, turbulent > 2900 — a
  TRANSITION BAND (2300–2900), not a sharp value; flat plate
  ~5×10⁵; packed beds 10/2000. Nuance for the ε_c comparison: the
  classical transition is a band, not an infinitely sharp boundary.

## Scanner's flags

- Strongest CONTENT: Hodge's codim-1-proven/higher-blocked structure
  WITH the named Griffiths-transversality obstruction — sharper than
  the expected match (the simplest stratum is proven AND the
  obstruction to generalizing is itself a theorem — compare our
  R92-style 'the induction dies at a named shell').
- Notable source phrasing: Leray weak solutions satisfy the equations
  "in mean value" not "pointwise" — the aggregate-vs-pointwise gap in
  the source's own words.
- Gaps: NS supercriticality mechanism (needs Tao 2016); Hodge
  why-it-resists (synthesis only).
- Nuance: classical Reynolds transitions are BANDS; our #163 sweep
  will say whether ε_c is sharp or banded — a genuine discriminator
  between transition phenomenologies.
