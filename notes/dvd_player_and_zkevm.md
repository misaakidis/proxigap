# Can I play with a DVD player and write a program that runs zkEVM?

*2026-07-22, orchestrator. Honest, concrete. Two different machines; one delightful
overlap. Tags per admissibility rule.*

## Direct answer
- RUN A zkEVM: YES — as SOFTWARE on an ordinary computer (CPU/GPU/FPGA). Open zkEVMs exist
  (Scroll, Polygon zkEVM, zkSync, RISC Zero); our rust/ workspace is a minimal crystalline
  prover you can run today with `cargo test`. You do NOT need a DVD player for this.
- USE A DVD PLAYER as the zkEVM substrate: NO. A DVD player is a fixed-function device
  (spin, focus laser, read reflected intensity -> bits, error-correct, output stream); its
  chip is not programmable for arbitrary computation, and its optics are ANALOG
  (approximate). A zkEVM needs EXACT F_p arithmetic + hashing + FRI = a digital machine.
  Analog optics cannot do the exact CERTIFY (the recurring analog/exact wall).

## The delightful overlap [VERIFIED / GROUNDED]
Every CD/DVD player ALREADY CONTAINS A REED-SOLOMON DECODER (CD: CIRC; DVD: RS Product
Code, over GF(2^8)) running on every disc. RS decoding is a piece of our machine's
decoding machinery (Diamantane's ancestor — the same Berlekamp-Massey syndrome decoder,
over the ADDITIVE/binary branch GF(2^8), not our multiplicative F_p). And the read path is
literally our verifier's shape: laser = the query/probe, disc track = a physical grating /
committed public record, photodiode = the sampling, RS decoder = error-correction. So a DVD
player is a physical embodiment of "SHINE LIGHT AT A CRYSTAL, SAMPLE IT, RS-DECODE" — the
READ-AND-CORRECT half of the picture, for a PUBLIC disc, fixed-function. It is why RS
decoders (Diamantane's cousin) sit in a billion living rooms.
BUT: it READS and CORRECTS; it does NOT PROVE. No commitment, no Fiat-Shamir, no folding,
no soundness. Reading a public disc != certifying a private computation.

## "Manually playing" with the optics [real hobbyist scope]
You can repurpose the laser + lens + photodiode as an optical bench (real hacks: DVD-laser
microscopes, spectrometers) and DEMONSTRATE DIFFRACTION — shine the laser at a disc/grating,
see the orders = the reciprocal lattice (dualization, physical). That is a genuine physics
demo of the Fourier/diffraction principle. It is NOT computation and NOT a zkEVM.

## The honest split (the whole answer)
- DIGITAL zkEVM -> write software, run on a real computer (rust/ is the seed). Exact,
  provable. THIS is "a program that runs zkEVM".
- DVD OPTICS -> a diffraction/dualization demo + an RS decoder you can watch work.
  Approximate, illustrative, fixed-function. NOT the zkEVM.
They meet at ONE concept (read a crystal by light + RS-decode) which a DVD player physically
realizes for a public disc — but the zkEVM's proving lives entirely on the digital side.

## One line
Write and run the zkEVM as software on a normal computer (our rust/ is a working seed);
a DVD player can't run it (fixed-function, analog) but it is a charming physical instance of
the machine's READ path — laser-probe + grating-record + photodiode-sample + Reed-Solomon
decode — a device that reads and corrects a public crystal but proves nothing.
