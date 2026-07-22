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
