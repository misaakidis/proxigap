# Experiment: optical Fourier transform on a DVD (physical build protocol + simulation)

*2026-07-22. Companion to notes/optical_fft_with_dvd_light.md. Simulation:
experiments/optical_fft_dvd_sim.py (runs, pure numpy). This file = the physical bench spec.*

## Goal
Demonstrate the physical light property — a single lens performs the whole 2-D Fourier
transform of a written disc at the speed of light — and its honest limit (intensity-only
readout |FT|^2 loses phase, so it reads a PERIOD but cannot invert/certify).

## Bill of materials (salvage + cheap optics)
- DVD player/burner (source of: laser diode ~650 nm, focusing optics, photodiode).
- Collimating lens (turn the diode's cone into a wide parallel beam).
- A written DVD (the input amplitude mask: pit/land = dark/bright).
- A Fourier lens (any converging lens, f ~ 5-20 cm).
- A detector at the focal plane: a cheap CMOS camera with the IR filter removed (NOT the
  player's single photodiode — you need a 2-D array).
- Mounts, a dark box. (Laser safety: 650 nm class 3 — do not look into the beam.)

## Layout (reflective 4f)
laser diode -> collimator -> (wide coherent beam) -> written DVD area (amplitude mask)
   -> Fourier lens -> [FOCAL PLANE = the 2-D Fourier transform] -> camera.
The camera reads INTENSITY = |FT|^2 (the power spectrum). Phase is lost at detection.

## Procedure
1. Write a test pattern to the DVD (a 2-D binary bitmap laid out across tracks; or use a
   region of ordinary data whose track pitch is the known grating).
2. Illuminate an area coherently; capture the focal-plane image.
3. PERIOD-FINDING (dualization): for a periodic written pattern of period d, the captured
   |FT|^2 shows PEAKS whose spacing gives 1/d. Read d from the peak positions. This is the
   physical light doing period-finding (the CD-rainbow, quantified).
4. PHASE-LOSS CHECK: attempt to reconstruct the input from the captured |FT|^2 (inverse
   FFT with zero phase). It FAILS (the simulation shows ~0.5 mean error) — proving the
   optical readout cannot invert/certify, only the complex transform can.

## Expected results (validated in simulation)
- Complex-field FT (the lens itself): exact, invertible (sim: max err 2e-16).
- Intensity-only reconstruction: fails (sim: mean err ~0.5) — the phase problem.
- Period-finding: readable for >= ~4 periods across the aperture; too few periods (near DC)
  are unreadable (sim: P=2 fails, P>=4 exact) — the finite-aperture / scaling wall.

## Honest scope
This bench is an ANALOG Fourier ACCELERATOR / demonstrator: it does the transform in one
shot at light speed and can read periods (dualization), but it yields |FT|^2 (approximate,
~8-bit, phase lost). It CANNOT do the exact NTT the crystallic machine's CERTIFY needs —
that stays digital. The experiment's value: it makes "the lens is the Fourier transform"
and "why exactness needs arithmetic, not light" both physically visible.

## Prior art (searched 2026-07-22) — what people have actually done
VERDICT: the two halves of our experiment split cleanly in the literature — one half is a
well-trodden hobby project, the other (the computing use) is done with proper SLMs, NOT
with a DVD.

DVD AS A GRATING (the spectrometer half) — WIDELY DONE [VERIFIED]:
- DVD-R peeled to its transparent layer = a ~1350 lines/mm transmission grating (CD ~625);
  the standard cheap DIY spectrometer (cardboard + DVD + webcam/phone + free software like
  Theremino). ~1 EUR. Many builds: PhysicsOpenLab, Instructables, Hackaday, a smartphone
  refractive-index optosensor (PMC8839442), 3D-printed phone spectrometers.
- So "shine light through a DVD, read its diffraction" = a classic education/DIY experiment.
  Our period-finding demo (part C) is exactly this, quantified.

OPTICAL FOURIER COMPUTING (the computing half) — DONE, but with SLMs not DVDs [VERIFIED]:
- The 4f correlator (Marechal-Croce 1953) does the FT with lenses + an SLM at the Fourier
  plane; optical correlators reach ~300k frames/s; optical CNNs / amplitude-only Fourier
  neural nets (arXiv 2008.05853, 2103.09044) are current. The COMPUTING uses a
  reconfigurable LCD/DMD SLM, NOT a written disc.
- A DVD is a FIXED (write-once) amplitude mask, so it fits the 4f INPUT-mask slot but is not
  reconfigurable — nobody uses a DVD as the compute SLM (you'd use an LCD). Our note already
  says this (a DVD = a cheap fixed SLM).

WHAT NOBODY SEEMS TO HAVE DONE (the honest gap):
- Using a DVD specifically as the input mask of a 4f optical Fourier PROCESSOR to
  demonstrate period-finding/dualization AS THE READ-PATH OF A PROOF SYSTEM (our framing) —
  that connection (optical dualization <-> the crystallic verifier's read) appears novel as
  a FRAMING, though every physical PIECE is standard. The physics is old; the tie to
  Shor-dualization / the certify read-path is ours.
- Optical Gauss-sum FACTORING exists (NMR/optical/cold-atom, ~2007) but NOT on a DVD, and it
  does not scale (already noted in shor_in_crystal_form.md).

NET: the experiment reuses 100% standard, validated physics (DVD grating + 4f Fourier
optics); its only originality is the FRAMING (optical dualization as the machine's read
path) and the honest side-by-side of "light does the FT / light cannot certify".

## Can I run a zkVM "over" this optical experiment? — honest architecture
DIRECT ANSWER: NO. The optical bench and a zkVM are on opposite sides of the exact/
approximate wall. A zkVM needs EXACT F_p arithmetic + exact NTT + hashing + Merkle + FRI +
soundness; the optical bench gives an ANALOG |FT|^2 (approximate, ~8-bit, PHASE LOST). It
cannot perform ANY of the zkVM's exact/certify operations — not even accelerate the NTT
(the zkVM's NTT must be exact over F_p; optics returns an approximate power spectrum over C,
useless for the exact low-degree extension). The certify is digital, full stop.

WHAT THE OPTICAL BENCH CAN HONESTLY DO ALONGSIDE A REAL (DIGITAL) zkVM — three bounded roles:
1. DEMONSTRATION / PEDAGOGY: run the real zkVM in software (rust/), and use the optical
   bench to VISUALIZE the verifier's "diffract-and-read" step as literal light (dualization
   made visible). The light shows the principle; the silicon does the proof. A museum/
   teaching pairing, not a computation.
2. PHYSICAL RANDOMNESS: laser SPECKLE / shot noise -> a hardware entropy source (QRNG-style)
   for setup or prover blinding. Real but tiny; the arithmetic core stays deterministic
   (hash-based Fiat-Shamir needs no physical entropy, but setup/ZK-blinding can use it).
3. ARCHIVE (the strongest real combination): the DIGITAL zkVM produces the proof; BURN it to
   the DVD with its native RS coding -> a self-proving optical archive
   (dvd_player_and_zkevm.md). The DVD stores + error-corrects; it does not compute.

THE CONCRETE BUILDABLE PROJECT ("zkVM + optical experiment", each doing its honest job):
  a. Run a real zkVM / the rust/ crystalline prover on a CPU-FPGA -> proof pi.  [EXACT, digital]
  b. Burn (Diamantane record + pi) to a writable DVD via its RS interface.       [archive]
  c. Optical bench: illuminate a written pattern, show the |FT|^2 diffraction     [demo]
     peaks reading a period = the verifier's diffraction step, as light.
  d. (optional) speckle -> QRNG feeding setup entropy.                            [randomness]
Nowhere does light run the zkVM; light DEMONSTRATES one step, ARCHIVES the output, and
RANDOMIZES the setup. The proof itself is exact silicon arithmetic.

ONE LINE: you cannot run a zkVM over the optical experiment (analog |FT|^2 cannot do exact
F_p certify); run the zkVM in software and let the optical bench VISUALIZE the verifier's
diffraction, the DVD ARCHIVE the proof (RS-coded), and speckle RANDOMIZE the setup — three
honest roles, none of them the compute/certify, which stays digital.
