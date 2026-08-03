# Constants from the crystal, Euler's bridge, the moments lens, and Ω

Orchestrator note (2026-08-03, user's four asks: what other physics
constants derive from the crystal? constants between radial and
angular are connected with Euler's identity; explore the moments
lens; brainstorm around Ω). Feeds R163 (after R162). Not banked.

## 1. The constants inventory — what derives and what cannot

The banked provenance trichotomy (R133) organizes the answer; the
sharp line the inventory draws:

- **DERIVED (substrate — counts and exchange rates):** ln 2 (the
  exchange rate; H = ln 2 per step, R129/R153); the rate meter
  s = log₂(1/rate) (R158, three instrument coordinates); the flat
  quantum n/2 and the two-bond excitation cost n (R150/R156); the
  39 = 2v−1 symmetry bits (R143's derivation); the fidelities 2^{−B}
  (R144); √2 = ζ₈+ζ₈⁻¹ and the μ₈ family (class 2, in the crystal);
  the quantized canonical phases (characters, R143); Λ/Ω counting
  constants (the vacuum triple, R132).
- **PRICED (rendering — class 3):** π, e (removable), √π and the
  16√π sliver (R61), ζ(2) = π²/6 (R130) — charged when the substrate
  is drawn on the circle, never derived from it.
- **ABSENT ON PRINCIPLE (couplings):** G, α, particle masses in
  external units — the model has NO couplings (R122's matter without
  interactions; no gauge dynamics; no forces). c is trivial rather
  than derived: one layer per step is the only speed (the fold is
  the clock). ℏ stays the P19 flag (integrality vs n/2 — unforced).
- One sentence: **the crystal derives every constant that is a count
  or an exchange rate, prices every constant that is a rendering,
  and refuses every constant that is a coupling** — with R54's
  validation table to be consulted as the prior art on which
  physical constants were already adjudicated.

## 2. Euler's identity as the radial/angular bridge — the user's
##    thesis is a STITCH on banked results

The user: constants between radial and angular are connected with
Euler's identity. The banked pieces: R129 banked "Euler's identity
as the fold's kernel"; R161 verified the spectral fold is squaring
with kernel {z : z² = 1} = {1, −1}. And −1 = e^{iπ} IS Euler's
identity. Composition: **the one element connecting the two faces is
the ANTIPODE σ (= −1 on the rendered circle), and Euler's identity
is its archimedean name: e^{iπ} = −1 equates the radial exponential
(base e — the continuum's spelling of the halving) with the angular
half-turn (π — the rendering's price of half a circle).** Every
radial↔angular constant exchange passes through the antipode: the
bonds are antipodal pairs, the flux sector is flux-π (R146 — the
SAME half-turn), the fold's kernel is σ, and the temperature
formula's ln arises as the radial reading of the same exchange. So
the thesis banks as: **Euler's identity is the rendered name of the
antipode — the exchange rate between the crystal's two faces.**
(Cite R129 exactly as banked — its two-e fence travels; the flux-π
identification cites R146's corrected sector.)

## 3. The moments lens, explored (three items beyond R162's fourth
##    name)

- **Delsarte/LP = classical moment-problem bounds.** Bounding a
  measure given finitely many moments is the Markov–Chebyshev
  tradition; the trigonometric face is Toeplitz/Carathéodory
  positivity — and the corpus's character-PSD material and the
  audited Delsarte chain (AUDIT-199) are exactly this: LP bounds
  from moment constraints with positivity. PLACEMENT claim: the
  bound ledger's classical home is the truncated moment problem
  (own-knowledge names fenced until scanned).
- **Prony/BM = atomic-measure moment recovery.** Diamantane's
  decoder recovers a t-atomic measure from 2w moments — the
  truncated moment problem's constructive face (banked #65
  super-resolution contact). Stitch.
- **The moment-map question: pun or theorem?** The corpus holds two
  "moments": the syndrome (measure moments) and the symplectic
  moment map (R67's reduction; QuantizedMoment.lean). In the
  classical theory they MEET: coadjoint orbits are moment-map
  images, and R106 banked orbits as the quantization mechanism. The
  question for R163: is "the probe's moment sequence = a moment map
  for the phase-plane action" a theorem in-model or a pun? Either
  answer is content (a theorem unifies the two Lean homes; a pun
  gets a disambiguation fence like R157's "perceive").

## 4. Brainstorm around Ω — four Ωs, one meeting point

The corpus carries four Ωs: (a) Ω(B), the microcanonical count
(S = ln Ω); (b) the vacuum Ω = C(n/2, t/2) (R132's triple); (c) the
density parameter Ω = 1 (R162 in flight — the knife-edge as
critical density); (d) Chaitin's Ω, present only as a CONTRAST. The
brainstorm's two products:

- **THE MEETING POINT (candidate claim): the two thermodynamic Ωs
  and the cosmological Ω meet at criticality — Ω_density = 1 (the
  knife-edge) is exactly where Ω_count condenses** (the measured
  condensation: true count crashes to 0 at the capacity boundary
  while annealed Ω stays large — R149's four-n result). The
  flatness tuning and the condensation phenomenon are one point
  seen from cosmology and from counting. Composes A0's hinge +
  R149 + R162-as-lands; dictionary fences.
- **THE CHAITIN CONTRAST (a named non-identity worth one row):**
  Chaitin's Ω is uncomputable; harith is DECIDABLE (Robinson Q,
  banked) but compression-hard (~10^6 orders, R92/R111). The
  model's difficulty is Chaitin-SHAPED (incompressibility) without
  being Chaitin-TYPED (uncomputability) — the row exists to prevent
  the conflation.

## Addendum (user, mid-round): compute the Friedmann decomposition
## for the infinite code crystal

The Friedmann budget H²/H₀² = Ω_R·a⁻⁴ + Ω_M·a⁻³ + Ω_k·a⁻² + Ω_Λ
distinguishes components by their SCALING with the scale factor. The
crystal's expansion history is banked and exact: a(k) = 2^k, H = ln 2
per step, CONSTANT — zero drift at every epoch (R153; the geometric
layer ladder measured, R142d). A constant H forces the decomposition
uniquely:

    **Ω_Λ = 1;  Ω_R = Ω_M = Ω_k = 0  — exactly, at every epoch.**

The infinite code crystal is a PURE-Λ (de Sitter) universe: no
radiation term (nothing dilutes as a⁻⁴), no matter term (nothing
dilutes as a⁻³ — the conserved total does not thin into the new
layers; each level's content is fresh surface data, R154's
no-assembly result), no curvature term (the rendered spatial
geometry is flat; in-model the three-curvatures row R160 says the
substrate has no curvature number to contribute). MANDATORY FENCE
(R162's earned row, quoted): **Ω_total = 1 here is a fit-or-tautology,
never evidence** — the decomposition is exact BY CONSTRUCTION of the
self-similar tower, and its value is the CONTRAST, not a match.

The contrast with the measured universe (Planck: 69.1% Λ, 25.9% dark
matter, 4.9% baryonic) is the computation's actual content: the
crystal SEPARATES two budgets that ΛCDM mixes —
- the EXPANSION budget: 100% Λ-like (self-similarity — the doubling
  needs no fuel and never decelerates);
- the CONTENT/VISIBILITY budget: the dark fraction 2^k/n (R162's
  banked monotone), rising from ~0 to exactly 1 at the terminus —
  matter appears in THIS budget (as weight, the conserved total),
  not in the expansion budget.
In ΛCDM, matter density decelerates expansion (Ω_M enters H²); in
the crystal it cannot — the arrow's rate is structural. A
crystal-universe reading therefore requires: expansion history
EXACTLY de Sitter (the banked w = −1 falsifiable shape, R153/R154)
AND a content budget whose dark share grows with age (R162). The
Planck 69/26/5 numbers live at one epoch of the second budget and do
not decompose the first — the two budgets' conflation is, in the
crystal reading, why dark energy and dark matter look like two
mysteries instead of one structure and one filter. Dictionary
throughout; A0 untouched.

## For R163 (after R162)

(a) Bank the constants-inventory line (counts/exchange rates vs
renderings vs couplings) — consult R54's validation table FIRST and
inherit; the inventory is a stitch over ~10 cites. (b) Bank the
Euler-bridge claim (Euler's identity = the rendered name of the
antipode; the radial/angular exchange rate; R129 + R161 + R146
cites; two-e fence travels). (c) The moments trio: Delsarte-as-
moment-bounds placement; Prony stitch; the moment-map pun-or-theorem
adjudication. (d) The Ω meeting-point claim + the Chaitin contrast
row. (e) Fences: dictionary for cosmology; A0 untouched; counting
law on the moment-problem namings (R162's fourth name is the
antecedent); own-knowledge names (Markov–Chebyshev, Carathéodory,
Hamburger) fenced; nothing feeds BIT-GAIN.
