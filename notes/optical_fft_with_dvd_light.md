# Using the DVD's physical LIGHT to do the FFT (optical Fourier transform)

*2026-07-22, orchestrator. User wants the physical light property (not digital storage).
Real optical computing; honest constraints. Tags per admissibility.*

## The physical light property [EXACT optics]
Coherent light through/off a spatial pattern, propagated to the FAR FIELD (or through a
LENS to its focal plane), produces a light distribution = the FOURIER TRANSFORM of the
pattern (Fraunhofer diffraction). A single LENS does the ENTIRE 2-D Fourier transform in
ONE PROPAGATION, in parallel, at the speed of light — no Cooley-Tukey stages, no
butterflies, no transposes. This is the whole appeal.

## The build (manual, from DVD parts) [buildable, real]
1. Take the laser diode from the DVD player; COLLIMATE it to a wide coherent beam (add a
   collimating lens) — you need an EXTENDED beam, not the player's focused spot.
2. The written disc is your INPUT MASK: the pit/land pattern is a reflective AMPLITUDE
   pattern = the bits you wrote (dimension 1 along a track, or 2-D across many tracks).
3. Illuminate an AREA of the disc coherently (reflective 4f geometry).
4. Place a LENS; at its focal (Fourier) plane the light is the 2-D Fourier transform of the
   illuminated pattern.
5. Put a DETECTOR ARRAY / CAMERA at the focal plane and read the pattern.
This is a 4f optical Fourier processor with the DVD as a fixed (write-once) amplitude SLM.

## The hard constraints [honest — these are the whole catch]
1. STOCK PLAYER CANNOT DO IT: a DVD player focuses to ONE spot and reads ONE photodiode
   (intensity of a single pit). It has NO 2-D detector for the Fourier plane. You must
   REBUILD the optics (wide beam + Fourier lens + camera). "Use the light property" =
   extract the laser and build an optical bench; the player as-is only reads spots.
2. YOU GET |FT|^2, NOT THE FT: the detector reads INTENSITY => the POWER SPECTRUM
   (magnitude squared), PHASE LOST. Good for spectral analysis / correlation / pattern
   recognition; NOT the complex transform.
3. ANALOG => APPROXIMATE (~8 bits), not exact. This is the recurring wall: the exact NTT
   the machine's CERTIFY needs CANNOT be done this way. Optics gives an approximate
   |FT|^2; F_p exactness requires digital arithmetic.
4. AMPLITUDE-ONLY input (pit=dark/land=bright); phase input is hard (pit depth gives a
   little). Resolution set by the ~0.74 um pit pitch (the max spatial frequency).

## The clean contrast (this vs the digital out-of-core FFT)
- DIGITAL (fft_on_dvd_dimensions.md): FFT = staged butterflies + TRANSPOSES (Cooley-Tukey),
  disc = memory, CPU computes, EXACT, O(N log N), I/O-bound. Serves the machine's NTT.
- OPTICAL (this): FFT = ONE lens, ONE propagation, whole transform in parallel at light
  speed; disc = input mask; APPROXIMATE |FT|^2, analog, needs a detector array. An analog
  Fourier ACCELERATOR / demo, NOT the exact certifier.

## Where it fits the machine [honest placement]
The optical FT is an ANALOG COMPUTE accelerator (Fourier-domain tasks: spectral analysis,
correlation, pattern matching), living behind the Freivalds spot-check boundary — the
compute layer, never the certify. A DVD-laser optical bench is a cheap, real demonstrator
of "the lens does the Fourier transform at the speed of light" (dualization made physical),
and it can approximately accelerate Fourier-domain work — but the machine's EXACT NTT and
its soundness stay digital. Physical light shows the principle and accelerates the
approximate; it cannot certify.

## One line
Extract the DVD laser, collimate it, use the written disc as a reflective amplitude mask,
and a single lens gives the 2-D Fourier transform at its focal plane at the speed of light —
the physical light property doing the whole FFT in one shot; but you must rebuild the optics
(the stock player reads one spot), you get the analog POWER SPECTRUM |FT|^2 (phase lost, ~8
bits), so it is a cheap optical Fourier ACCELERATOR/demo, not the exact NTT the certify
needs.
