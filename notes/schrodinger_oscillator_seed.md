# Schrödinger equation / harmonic oscillator — seed note

User-supplied excerpts (2026-07-31, from the Wikipedia Schrödinger
equation page) + orchestrator candidates. The quotes below are
USER-SUPPLIED, not scanner-verified — quote-grade for the round but
flag the provenance. Feeds R119 (after R118). Not banked.

## The supplied content (exact)

- Time-independent equation: stationary states are standing waves;
  `Ĥ|Ψ⟩ = E|Ψ⟩`, an eigenvalue equation, used when the Hamiltonian is
  time-independent; "even in this case the total wave function is
  dependent on time."
- Harmonic oscillator: `Eψ = −(ℏ²/2m)ψ'' + ½mω²x²ψ`; solutions =
  Gaussian × Hermite polynomials; ladder generation
  `(x − (ℏ/mω)d/dx)^n` on the Gaussian; eigenvalues
  `E_n = (n + ½)ℏω`; `n = 0` the ground state, its energy the
  ZERO-POINT ENERGY, its wave function a GAUSSIAN; "the energies of
  bound eigenstates are discretized."

## Orchestrator candidates (pre-registered, NOT adjudicated)

1. **The crystal has ONLY the time-independent equation.** R78:
   everything is a standing wave; R105/R107: no dynamics. So the
   time-independent equation is not a simplification here — it is the
   WHOLE theory. The time-dependent equation's counterpart fails for a
   banked structural reason: Schrödinger evolution is UNITARY, while
   the crystal's only evolution (the fold) is a CO-ISOMETRY with
   `T*T ≠ TT*` (M7) — coarse-graining, not Hamiltonian flow. Candidate
   clean claim: "the crystal's time evolution is measurement-shaped
   (co-isometric), not Schrödinger-shaped (unitary); hence stationary
   states are the entire state space."
2. **The crystal's Hamiltonian has NO KINETIC TERM.** The banked
   energy `Q` is diagonal in the position basis (a pure potential), so
   EVERY configuration is a stationary state — one line explaining
   no-dynamics + standing waves + position-basis stationarity
   together. The missing kinetic term is exactly the missing
   symbol/dispersion (R105). The natural kinetic candidate exists and
   is BANKED: the Vladimirov operator with exact constants (R70). So
   the round's constructive question: does `H = Vladimirov + Q` define
   a crystal Schrödinger operator whose spectrum says anything about
   banked objects — or is adding a kinetic term precisely the move the
   domain refuses (it would mint dynamics the theory provably lacks)?
   Triage hard.
3. **The comb as the Gaussian ground state — the strongest banked
   chain.** The oscillator ground state is THE Gaussian = the
   minimum-uncertainty state, and Hermite–Gaussians are the
   eigenfunctions of the FOURIER TRANSFORM. Banked, machine-checked:
   the crystal comb is a stabilizer state (#67) AND the Donoho–Stark
   EQUALITY case (#91) — i.e. the finite minimum-uncertainty object.
   Candidate identification: **comb = the crystal's oscillator ground
   state** (Gaussian's structural role, discrete avatar). Supporting
   contact: DFT eigenvalues are `i^k` (order 4, multiplicities by
   `n mod 4`) — adjacent to the banked S/T Stone–von Neumann identity
   (#53) and the mod-8/ζ₈ material (R100/R104). Kill-test: does the
   comb sit in a LADDER (an `a†` analogue generating excited discrete
   Hermite states that mean anything here), or is the ground state
   alone the whole contact?
4. **Zero-point energy: two faces, split them.** Numerically: the
   crystal's ground state has `Q = 0` EXACTLY — no zero-point energy
   in the fold energy (contrast `½ℏω > 0`). Structurally: zero-point
   energy's content is "the ground state saturates the uncertainty
   bound" — and THAT is banked MC (#91, combs = Donoho–Stark
   equality). So the honest statement: the crystal has zero-point
   UNCERTAINTY (exactly saturated) with zero zero-point ENERGY —
   because there is no kinetic term to price the uncertainty.
   Candidate addition to L4's halves bookkeeping; check against the
   dead-halves ledger before minting.
5. **Discretization: different mechanisms, do not identify.** Their
   discreteness comes from CONFINEMENT (bound states); ours from
   INTEGRALITY (`Q = nB`, `B` an integer). The conclusions rhyme, the
   mechanisms differ — the R110-style triage applies (eleventh-plus
   costume risk). One-line adjudication expected.
