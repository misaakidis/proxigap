# The crystalic ALU, LLM speed, the certify primitive, and the first small machine

*2026-07-22, orchestrator. Dialogue capture; engineering-grounded, honest estimates.
Calibrated to rust/ benchmarks and field_search_artifacts.md. Tags per admissibility rule.*

## 1. The crystalic ALU

Native type: F_p element (BabyBear, 31-bit, fits a 32-bit register with 1 guard bit;
products are 62-bit, held in a 64-bit accumulator with lazy reduction). NOT a boolean ALU.
Instruction set (the crystal ISA), in ascending fusion:
- ADD/SUB mod p: one 32-bit add + conditional subtract of p. 1 cycle.
- MUL mod p: 31x31 -> 62-bit multiply + Solinas reduction (2 shifts, 2 adds, 1 correct) —
  the reason BabyBear was chosen: reduction is shift-add, no division. 1-3 cycles.
- BUTTERFLY (the native SIMD op, the fold's atom): (a,b,w) -> (a+wb, a-wb). One mul, two
  add/sub. This is the ALU's characteristic instruction — a boolean ALU's core is
  AND/ADD; the crystalic ALU's core is the butterfly. A radix-2 NTT is n/2 log n of these.
- POSEIDON-ROUND (fused macro-op): MDS multiply (the diffusion/crystal layer, a fixed
  circulant = character-diagonal) + power-map S-box x^5 (the confusion/quench layer). The
  hash and the arithmetic share this datapath — one ALU, both phases (crystalware v2).
Microarchitecture: a butterfly pipeline (the "vector unit"), a scalar mul-add lane, a
Poseidon core, one shared reduction unit. Twiddle-factor ROM = the character table.
The condensate index + melting-curve gauge = a status register (a comparator on residual
weight). No branch predictor matters; the workload is data-oblivious (a security feature:
constant-time by construction).

## 2. How fast would an LLM run? [honest, load-bearing distinction]

The crystal does NOT make an LLM compute faster. The LLM runs on its native GLASS
hardware (GPU) at full speed; crystalware adds CERTIFICATION, not acceleration. Three
numbers:
- NATIVE inference (glass/GPU): unchanged — the crystal is not in the compute path.
- PROVED inference (zkML, dense net): today ~10^5-10^6x slower than native to PROVE —
  a forward pass that runs in 10 ms proves in minutes-to-hours. VERIFICATION is
  milliseconds regardless. So: expensive to certify once, trivial to check forever.
- RECRYSTALLIZED inference (structured circuits): the pilot measured ~10^3-10^6x cheaper
  than naive proving for Fourier/character-structured circuits (recrystallization_pilot).
  The gain is real only for the parts that were secretly crystals; dense superposition
  stays at the 10^6x wall.
Honest headline: crystalware makes an LLM's output TRUSTWORTHY, not FAST. "How fast" is
the wrong axis; the right metric is proving throughput (constraints/sec) and verify
latency (ms). Rust bench calibration: Crystalline at n=2^20 proves in ~3 s, verifies in
~10 ms; an LLM layer is many such circuits.

## 3. What is "the certify"?

The certify is NOT an ALU instruction — it is the whole-machine operation that consumes an
execution TRACE (the AIR spacetime-crystal) and emits a CERTIFICATE that the trace is a
valid run of the program. Concretely = the Crystalline prover: commit the trace (Merkle
over Poseidon), fold it down the decimation tower with Fiat-Shamir challenges, emit the
query openings. Its output is a few hundred KB that anyone verifies in ms without re-running.

The Neumann-table reading (Block II) — "certification needs odd-dead + gapped +
forbidden-2^k-order simultaneously, no material has all three, so only mathematics certifies"
— is an ANALOGY, not an impossibility. **[CORRECTED per CORRECTION_only_math_certifies.md]**
Certification is a *mathematical operation* (arithmetization + IOP + Schwartz-Zippel), and it
runs on ordinary matter exactly like any other computation — the Crystalline prover above is
software on the same silicon as the compute, just as TLS, secure boot, and code signing
certify on commodity chips every day. The certify is not a block matter cannot supply; it is
the one function we choose to implement *informationally* (as an IOP over F_p) rather than
with a material response tensor — a dictionary entry, not a theorem. The "forbidden 2^k"
imagery, unpacked, is just FFT-friendliness: the evaluation domain needs a 2^k-th root of
unity, which exists iff 2^k | p−1, i.e. v₂(p−1) ≥ k (a 2-power-smooth prime) — the algebraic
order of a field element, unrelated to the spatial crystallographic restriction on Euclidean
lattices. The certify remains the machine's reason to exist: it turns a private computation
into a public fact.

## 4. Materials easy to source + the first small machine (staged, real BOM)

- TIER 0 — TODAY, $0: the rust/ workspace on any laptop/Raspberry Pi. `cargo test` proves
  and verifies real BabyBear statements now. This IS a working crystalware machine in
  software. Start here.
- TIER 1 — ~$150-300, weeks: Artix-7 FPGA board (Digilent Arty A7-100T). Butterfly +
  Solinas reduction + Poseidon2 + Merkle in HDL; verifier fits trivially, prover to
  n~2^14 in BRAM. Sourcing: the board is off-the-shelf; the quartz CLOCK is already on it
  (the piezo class-32 element, no extra part); randomness from an on-chip ring-oscillator
  TRNG or /dev/urandom for a demo (a real QRNG is a $1k+ optional upgrade, not required).
- TIER 2 — ~$5-10k: Alveo U55C (HBM) for n=2^20 streaming NTT — the performance prover.
  Only needed for real throughput; skip for a demonstrator.
- The DEMONSTRATOR (the Crystallographer's Bench, physical_machine_engineering.md): FPGA
  computes; add a Wollaston prism + motorized half-wave plate (~$300 optics) to DISPLAY
  the fold as literal polarization; a Bitaxe (~$200) as the grinding space-heater; a CVD
  diamond plate for the SHG-dark centrosymmetry demo (optional, museum tier).
Easiest real materials, ranked: silicon (the FPGA — everything), quartz (already the
clock), fused silica (a laser-engraved key tile, ~$0 at a maker space). Hardest/optional:
NV-diamond, single-plasmon optics — museum/research tier, never needed to PROVE.

Build order: run rust today -> port the butterfly+reduction to HDL, cross-check against
rust -> add Poseidon+Merkle -> close the FRI loop on the FPGA -> (optional) bolt on the
optical display. The verifier-first path (Tier 3 embedded verifier) is the cheapest useful
product: a wire-speed certificate checker in an FPGA corner.
