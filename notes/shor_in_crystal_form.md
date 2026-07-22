# Shor in crystal form: diffraction of a hidden periodic crystal

*2026-07-22, orchestrator. User: "what is Shor in crystal form?" A clean, EXACT
translation (diffraction = Fourier is literal). Tags per admissibility rule.*

## The translation, step by step
Shor factors N by finding the ORDER r of a mod N (the period of x -> a^x mod N). In
crystal language:
1. THE HIDDEN CRYSTAL: the function f(x) = a^x mod N is a 1-D CRYSTAL — perfectly periodic
   with lattice constant r (the order). r is UNKNOWN = the secret lattice spacing. [EXACT]
2. GROW IT IN SUPERPOSITION: the quantum computer prepares the periodic state over
   exponentially many x in one shot — it GROWS a crystal too large to hold classically.
   This is the quantum-only step (the substrate, not the transform). [EXACT]
3. DIFFRACT IT: the QFT is DIFFRACTION. Diffraction is literally the Fourier transform of a
   structure (Fraunhofer/X-ray: real-space density -> reciprocal-space pattern). Applying
   the QFT to the periodic state produces sharp BRAGG PEAKS at multiples of 2^k/r — the
   RECIPROCAL LATTICE of the hidden crystal. Real-space period r -> reciprocal peaks at
   ~1/r. [EXACT]
4. READ THE LATTICE CONSTANT: measure a Bragg peak -> a multiple of 1/r -> continued
   fractions -> r -> a factor of N. Factoring = reading the reciprocal-lattice spacing.

ONE LINE: Shor GROWS the hidden periodic crystal a^x mod N in quantum superposition,
DIFFRACTS it with the QFT, and READS its Bragg peaks (reciprocal lattice) to measure the
period — the period is the factor. Factoring IS the crystallography of a^x mod N.

## Why this makes the peaks sharp [GROUNDED]
Bragg peaks are sharp iff the crystal is PERFECT (exactly periodic). a^x mod N is exactly
periodic => delta-sharp peaks => r is read cleanly. Imperfect/smeared periodicity would
broaden the peaks (Debye-Waller / disorder). The sharpness of factoring = the perfection of
the hidden crystal.

## The symmetry with OUR machine [the payoff]
Our verifier and Shor are THE SAME ACT — diffraction (reading Bragg peaks / Fourier
coefficients) — applied to OPPOSITE objects:
- OUR VERIFIER: diffracts a PUBLIC codeword to check it is a clean low-degree crystal
  (verification). Period KNOWN (chosen, smooth) — we never need to find it; we use the
  fold (known factorization).
- SHOR: diffracts a HIDDEN periodic function to EXTRACT its unknown period r (secret).
Same crystallographic principle (information in a periodic structure is revealed by its
diffraction pattern); opposite epistemic setup (public vs hidden period). This is the
order-knowledge toggle (squaring trinity) in diffraction form: KNOWN period -> our crystal
(fold, no diffraction needed to find it); UNKNOWN period -> Shor's crystal (diffract to
find it).
And the quantum/classical split: we diffract a POLYNOMIAL-SIZE public crystal classically;
Shor must diffract an EXPONENTIAL hidden crystal, which only superposition can grow. Same
transform (NTT = QFT), different substrate and different secret.

## Honest fence
"Diffraction = QFT = Fourier" is EXACT. "Grows the crystal" = the honest name for
quantum superposition (the real speedup source). Our machine cannot perform step 2 (no
superposition) and has no hidden crystal to diffract (public structure) — so it holds the
diffraction apparatus (the transform) but neither Shor's substrate nor Shor's secret
(can_we_do_shor.md).

## The Shor OPERATION on crystals: dualization (reciprocal-lattice extraction)
User: "what is the Shor operation on crystals?" Cast as an operation [EXACT translation of
standard HSP/QFT facts]:

DEFINITION. Shor's operation on a crystal = RECIPROCAL-LATTICE EXTRACTION:
  input:  a HIDDEN crystal — a function periodic on an unknown sublattice H (period r),
          given as a black-box oracle.
  output: H itself (the period r / the real-space lattice constant).
  method: apply the group Fourier transform (QFT). A function periodic on H maps to a
          function SUPPORTED ON THE ANNIHILATOR H^perp (the reciprocal/dual lattice,
          spacing ~ M/r). Measure a point of H^perp (a Bragg peak) -> read H.
So Shor's operation is DUALIZATION: real crystal -> reciprocal crystal; the unknown
real-space period r becomes a measurable reciprocal-space spacing 1/r. It is the
crystallographer's fundamental operation (real space <-> reciprocal space) applied to a
crystal one cannot see directly, made feasible by the quantum ability to HOLD and
TRANSFORM an exponentially large crystal in polynomial time.

IT ACTUALIZES THE CRYSTAL'S ONE PHYSICAL PROPERTY: diffraction (hidden_periodic_crystal.md
said the comb's only genuine physical property is diffraction). Shor's operation = perform
that diffraction and read it. Nothing more exotic than "take its reciprocal lattice."

CONTRAST WITH OUR OPERATIONS ON CRYSTALS [the payoff]:
- Our FOLD (decimation): mu_n -> mu_{n/2}, squaring — a real-space COARSE-GRAINING that
  halves the crystal, staying WITHIN one crystal family (an endomorphism). Same-space.
- SHOR (dualization): real crystal -> RECIPROCAL crystal, extract the spacing. Cross-space
  (real -> reciprocal).
- Both run on the SAME engine (the Fourier transform: NTT = QFT), but the fold USES it to
  coarse-grain and Shor USES it to DUALIZE-and-measure. Our verifier also diffracts, but to
  CHECK a KNOWN crystal, not to extract a hidden period.
So the three crystal operations of this whole story, by what they do to a crystal:
  FOLD = decimate (halve, same space);  VERIFY = diffract-and-check (known crystal);
  SHOR = dualize (reciprocal lattice of a HIDDEN crystal, read the spacing).
The order-knowledge axis picks which you need: known spacing -> fold/verify; unknown
spacing -> Shor's dualization to find it.

ONE LINE: the Shor operation on a crystal is DUALIZATION — compute its reciprocal lattice
by Fourier transform and read the Bragg peaks to recover the hidden period; it is the
crystallographer's real<->reciprocal duality applied to an unseeable, exponentially large
crystal that only superposition can hold.

## How to PHYSICALLY dualize a crystal
User: "how can I physically dualize a crystal?" Answer [EXACT physics]: by DIFFRACTION.
Dualization (real lattice -> reciprocal lattice) is not a computation you run on a physical
crystal — it is a MEASUREMENT. Put the crystal in a coherent beam; the far-field / focal-
plane pattern IS its reciprocal lattice. A LENS (or free-space propagation to the far
field) performs the Fourier transform physically, at the speed of light (Fraunhofer
diffraction = Fourier transform of the structure).

REAL METHODS (pick by wavelength ~ lattice spacing):
- X-RAY DIFFRACTION (XRD): X-rays (~0.1 nm) at a crystal -> Bragg spots at reciprocal-
  lattice points (nl = 2d sin th). Laue / powder / single-crystal diffractometry. THE
  standard.
- ELECTRON DIFFRACTION (in a TEM): the diffraction pattern is a direct image of a section
  of the reciprocal lattice (Ewald-sphere cut).
- NEUTRON DIFFRACTION: for magnetic / light-atom structure; same reciprocal-lattice
  readout.
- OPTICAL (grating / photonic crystal): a laser through a period-d grating -> diffraction
  orders at spacing ~1/d. Tabletop demo: a CD/DVD track (~1.6 um) diffracts white light
  into a rainbow; the order angles give 1/period. You literally dualize a CD by shining
  light on it.

THE ONE HONEST CATCH — the PHASE PROBLEM: diffraction measures |F|^2 (intensities), NOT
the phases. So physical dualization gives the reciprocal-lattice GEOMETRY (spot POSITIONS
= the lattice spacing) + intensities, but loses the phase. For PERIOD-FINDING (Shor's goal
= the spot positions / spacing) this is ENOUGH. For full real-crystal RECONSTRUCTION you
must additionally solve the phase problem (direct methods). Diffraction hands you the
reciprocal lattice; it does not hand you the phases for free.

CONNECTION [honest]:
- Shor's QFT = the quantum version of this diffraction, on an EXPONENTIALLY LARGE hidden
  crystal you could never physically build/illuminate — that size is the quantum
  advantage.
- Our verifier does the EXACT ARITHMETIC dualization (the NTT / character coefficients) on
  a PUBLIC crystal in F_p — no phase loss, exact, because it is arithmetic not analog.
- PUN GUARD: you can physically diffract a real MATERIAL crystal (atoms) or a real grating.
  You CANNOT literally shine X-rays at mu_n or at the abstract hidden comb — they are
  algebraic/quantum objects, not materials; "dualizing" them means the arithmetic NTT
  (exact) or the quantum QFT (Shor), or building a physical proxy grating of the right
  spacing and diffracting THAT. Physical diffraction is analog/approximate (+ phase
  problem); exact dualization needs the arithmetic.
ONE LINE: physically dualize a crystal by diffraction — a coherent beam plus a lens turns
the crystal into its reciprocal lattice at the speed of light; you read the spacing
directly (that is Shor's goal) but lose the phases (the phase problem), and only a real
material or grating can be diffracted, never an abstract crystal.
