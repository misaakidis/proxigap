# Engineering the machine physically — the integrated apparatus

*2026-07-22, orchestrator workflow. Writer stage. Takes the seventeen-component graph of
`machine_design.md`, the canonical vocabulary of `CANON.md` (Amendment 6: "rung" retired →
**layer** for a committed tower level, **decimation step** for one fold μ_m → μ_{m/2},
**norm rigidity theorem** for the melting-curve law), and the honest-boundary discipline of
`PHYSICS_REALITIES.md` (§6: record analogies so they are never mistaken for results), and
renders one buildable instrument. Every judge issue is folded in, annotated inline as
`[JUDGE]`, and never dropped. Companion to `physical_zkvm_crystals.md`, `machine_design.md`,
`polarization_processing.md`, `inverter_and_helium.md`, `fiat_shamir_quench.md`.*

---

## 0. The ruling that resolves the substrate conflict

Five studies compete to host the same graph. They disagree on the one question that matters —
*what actually computes the finite field*. Study 1 (photonic) wants light; Study 2
(diamond/NV) wants a crystal; Study 4 (FPGA/BabyBear) wants silicon; Study 3 (thermodynamic)
wants a refrigeration cycle to *account* for it; Study 5 (hybrid museum) splits computation
from display. The corpus already holds the tie-breaker — the honest boundary of
`physical_zkvm_crystals.md`, restated three independent ways in `PHYSICS_REALITIES.md` (§1
ground-state degeneracy, §4 coding, §5 number theory): **our substrate must be exact and
extremal, never averaged.**

**Ruling — one machine, three substrates, strict division of labor (Study 5 architecture):**

- **Electronic (the sole computer).** Every genuine `F_p` operation runs in an FPGA over
  BabyBear `p = 2^31 − 2^27 + 1 = 0x78000001` — the regime the repo's `crystalline` crate
  proves and verifies today (`n = 2^10`, rate `1/8`, `num_queries = 32`,
  `LAYER_SYNDROME_LEN = 8`, `CONDENSATE_BLOCKS = 8`). Study 4's Crystalline Bench, adopted
  verbatim as the arithmetic floor: exact, extremal, already real in the code.
- **Solid-state (store + icon + certification bench, never a computer).** A centrosymmetric
  CVD diamond is the committed medium and visible workpiece μ_n. It *stores* (NV defects /
  GST phase-change cells), *testifies* (its Fd-3m inversion symmetry is a true `±x`
  involution), and is *read by real crystallography*. Study 2, demoted from "processor" to
  "trusted-store + QC bench" — the only role §1 permits.
- **Opto-cryo-mechanical (transcript-driven display skin).** A synchronized physical layer —
  polarizing fold optics, calcite birefringence, a refrigerant loop, a vacuum dewar, a
  probe-laser diffraction stage — *illustrates* the mathematics the FPGA computes, every
  motion driven by the real Fiat–Shamir transcript, not a canned animation. Studies 1, 3, 5
  unified.

**The three honest exceptions** — where a physical process genuinely *is* the mathematics:
1. the **QRNG** — a laser diode's spontaneous-emission phase diffusion is genuine quantum
   entropy; the verifier's coins are physically real;
2. the **grinding ASIC** — a Bitcoin-class SHA-256 miner genuinely performs `2^ζ` hashes; the
   Fiat–Shamir energy barrier is real joules, not a metaphor;
3. the **optical RNS one-hot butterfly** (Study 1) — light *exactly* computes mod-p by
   carry-free spatial routing, flagged heroic because it costs `O(p)` modes and does not scale.

Everything else that appears to compute in the physical layer is silicon wearing a costume.

---

## 1. The chosen demonstrator concept

The demonstrator is **Study 5, "The Crystallographer's Bench,"** with Study 4's Crystalline
Bench as its literal computational heart (the two are one object: Study 4 is the circuit board
inside Study 5's glass case). It is the only study that instantiates the full seventeen-node
graph *and* the payload sentence of `machine_design.md` — "one machine, two duty cycles, one
guarantee read twice."

A glass-cased tabletop instrument, one **PROVE** button, two duty cycles on one FPGA and one
shared cold head; the difference is only which control-loop (dashed) edges are energized:

- **Static cycle (Diamantane alone → losslessness).** Path `IN → plant → crystal → press →
  decompression, gauge green`. One layer is pressed to its syndrome, stamped into a physical
  coupon, weighed against the freezing threshold, and losslessly reconstructed — the one
  guarantee read as compression.
- **Interactive cycle (Crystalline → soundness).** The full cased, quenched FRI loop runs: the
  cold head frosts as challenges cycle, the analyzer snaps to a fresh random angle γ each
  round, a quench freezes each Fiat–Shamir challenge, diffraction spots flash at the 32
  sampled angles, the verdict lamp crystallizes to PROVEN iff no defect surfaces at any
  sampled angle — the same guarantee read as soundness.

This is "Crystalline is Diamantane iterated with challenges and commitment" made a thing a
visitor watches one object do twice.

---

## 2. Assembly-by-assembly physical realization (as corrected by the judges)

| Component (graph node) | Physical realization | Named technology | Feasibility tier — corrected |
|---|---|---|---|
| **Defect inspector** (setup gate) | (a) provenance auth + resultant discriminator `Res(Φ_n, f_D)` in silicon; (b) QC bench: crossed-polariscope + XRD | NXP SE050 / TPM 2.0; FPGA; benchtop powder XRD; SHG-null bench for centrosymmetry | TODAY (arithmetic). **[JUDGE] XRD certifies only translational space-group content (Bravais + glide/screw via systematic absences); it CANNOT certify centrosymmetry — Friedel's law makes intensities centrosymmetric ("adds a false center"). The inversion center is certified by the design's own correct observable: forbidden dipole SHG (χ⁽²⁾ = 0 in centrosymmetric media), backed by E-value intensity statistics. XRD ≈ $30k–100k+, a facility line item, not a $350–600 line.** |
| **DC link** (Montgomery coupler) | exact `a ↦ a·R mod p` change of basis in FPGA; index-matched sight glass on the display path | Montgomery multiplier; AR coating / index-matching fluid | TODAY. **[JUDGE] "Fresnel loss vanishes exactly when the two sides share a coordinate frame" is an overclaim on two counts: the control variable is index match (not coordinate frame), and matching is exact only at a single wavelength/angle for AR, or to the fluid's ~10⁻³ index tolerance otherwise — strong SUPPRESSION, not exact elimination. Montgomery math stays exact.** |
| **Inverter (NTT)** | radix-2 NTT butterfly, coefficient ⇄ evaluation; analog MZI/Fourier display alongside | FPGA DSP48 over BabyBear; optical MZI (display only) | TODAY (FPGA). Analog display = shadow (§4.1). |
| **Clock** t↦g·t | modulus-n DDS phase accumulator, unit increment `j ↦ j+1 mod n`, disciplined by an atomic reference | **[JUDGE] Microchip SA.45s CSAC (cesium, chip-scale, ~$3k) OR Microchip SA65 rubidium MAC (~$1.5k) — pick one, match species. "CSAC SA65 cesium" conflates the two: SA65 is a rubidium Miniature Atomic Clock, the cesium CSAC is the SA.45s.** | TODAY. DDS is exactly faithful; DTC illustration only (§4.4). |
| **Crystal μ_n** | centrosymmetric CVD diamond workpiece; live scope Lissajous / RF-spectrum readout | CVD diamond plate (Fd-3m); RF spectrum analyzer | TODAY as display/icon. IMPOSSIBLE-as-stated as a computer (§4.3). |
| **Interleave manifold** | m codewords as polarization-division / OAM channels; photonic-lantern demux | PDM/OAM telecom optics, photonic lantern / MPLC (>20 dB isolation) | TODAY. No-cross-talk is *proved* digitally; optics only measures (§4.10). |
| **Polarizing beam splitter** (fold) | `f_γ = f_even + γ·f_odd` — H/V encode even/odd, Wollaston splits, motorized analyzer projects onto γ | Wollaston/Glan-Thompson prism, motorized half-wave-plate analyzer | TODAY. Projection geometry exact; field-value of γ is shadow (§4.2). |
| **Diamantane press** | field-swapped Reed–Solomon decoder: `2w` power-sum syndromes, BM systolic array, Chien/Forney; 8 popcounts for condensate index; result frozen into physical store | FPGA (`compress::syndrome_of_support`, Prony/BM); GST phase-change cells / 5D fs-written silica voxel | TODAY (arithmetic in FPGA). **[JUDGE] The store is a fabrication step done OFF-instrument at a facility (fs-laser micromachining station ~$100k+, often + anneal for NV formation); price the WRITTEN coupon cheaply, the WRITER as capital. Multilevel GST is research-grade, drift-limited — the benchtop unit stores 1–2 bits/cell reliably; "38 levels" is a lab demo, not an off-the-shelf part.** |
| **Melting-curve gauge** | magnitude comparator `residual_weight ≤ w` + root-count and syndrome self-checks; real load-cell / melting-curve needle face | LM339 comparator + load cell; `AboveMeltingCurve{residual_weight, budget}` | TODAY. Threshold exact; thermal needle is faithful metaphor (§4.9). |
| **Extension reservoir** F_{p^k} | sized `k·log₂ p`-bit entropy pool, gauged in bits and in liters of birefringent charge | calcite/Kerr birefringent cell; digital field arithmetic | TODAY. Bits-ledger exact; heat-capacity identity only via Landauer (§4.5). |
| **Refrigerant loop** | one cold-head cycle per verifier query; frosts visibly as queries run | **[JUDGE] Stirling/pulse-tube cryocooler for any genuine cryo function (single-shot NV readout); Peltier TEC for the visible frost/dew display ONLY. Peltier is NOT cryogenic — it bottoms out ~200–230 K; only the Stirling reaches sub-100 K, and the vacuum dewar is the insulation for the cryocooler, not the Peltier. NV centers work at 300 K, so "cryo" here is display framing, not an operating requirement.** | TODAY (display). Ledger faithful, ~20 orders oversized (§4.6). |
| **Inverter drive** | variable-frequency drive slaved to the per-layer STIR/WHIR query schedule; compressor pitch rises/falls with residual-error load | SiC VFD (scalar today); multi-axis vector drive (5-yr) | TODAY (scalar). One-axis shadow of a 3-axis schedule (§4.15). |
| **Insulation** ζ | vacuum-dewar wall thickness = grinding barrier height; barrier *enforced* by a grinding ASIC that genuinely burns `2^ζ` hashes | **[JUDGE] Bitaxe Gamma (BM1370). NOT an unmodified drop-in: it is hardwired for Bitcoin SHA256d against a stratum job/target, so binding the grind to THIS transcript needs custom stratum-job-spoofing firmware (craft a header committing to the transcript, set difficulty = ζ). It also computes SHA256d, the wrong primitive for the casing (single SHA-256). Real component, real joules (~1 TH/s ≈ 2⁴⁰/s); "unmodified" dropped.** | TODAY (with firmware). |
| **Quench unit** | commitment-gated Fiat–Shamir `state ← SHA256(state ‖ roots ‖ syndromes)`; sample-and-hold avatar (early-fire = false-proof attack demo) | SHA-256 core; S/H aperture | TODAY. RBR soundness = no metastable state. |
| **Casing** | Merkle vector commitment + Fiat–Shamir sponge; optical-PUF enclosure seal (device identity, NOT the commitment) | FIPS 180-4 single-SHA-256 soft core (secworks-class, KAT-checked); optical-PUF speckle token | TODAY. Only legitimately Grover-discounted component (√-speedup, exponent halved). PUF ≠ Merkle (§4.13). |
| **Sampling ports** | 32 ports fetch `(lo, hi)` sibling pairs from BRAM, verify both Merkle paths, run `fold_pair(lo, hi, γ, x)`; display shows spots at the 32 sampled angles | FPGA BRAM + Merkle verifiers; SLM/diffractive display element | TODAY. **[JUDGE] The visible 32-spot ring is produced by an addressable grating / SLM / fixed diffractive element — NOT optical Bragg off the diamond lattice (visible λ cannot Bragg off a ~0.36 nm lattice; that needs X-rays). "Bragg / systematic absences" is reserved strictly for the X-ray QC bench.** |
| **Verifier** | single lamp crystallizes to PROVEN iff no defect at any sampled angle; static cycle reconstructs M losslessly at the same panel | FPGA verdict logic + indicator | TODAY. |
| **QRNG** (exception 1) | laser-phase-noise entropy → SP800-90B extractor; interactive-mode coins + randomness beacon | ID Quantique Quantis / integrated vacuum-fluctuation module (~$1k–3k) | TODAY (genuine quantum entropy). |
| **Grinding ASIC** (exception 2) | genuine `2^ζ` SHA-256 work, vented as a metered space heater | Bitmain BM1370 / Bitaxe | TODAY (see Insulation firmware caveat). |

---

## 3. Signal-path walkthrough (following the graph's edges)

Solid = data flow; dashed = control/randomness/certification. The message goes `IN → PROVEN`.

**Setup gate (dashed, once, before anything is trusted).** Two *different kinds* of thing
happen. (a) A secure element authenticates provenance and the FPGA computes the resultant
discriminator `Res(Φ_n, f_D)` to reject exceptional-prime or disguised-domain instances — the
real binding gate, pure arithmetic, a *computed rational integer*. (b) In parallel, as genuine
QC, the diamond blank is inspected on a crossed-polariscope and by an XRD. **[JUDGE] The XRD
certifies only the host's TRANSLATIONAL symmetry (Bravais lattice + glide/screw axes) via
systematic absences — the extinction rule = systematic-absence lemma analogy holds there. It
CANNOT certify the inversion center: Friedel's law forces the diffraction pattern to look
centrosymmetric either way. Centrosymmetry is certified separately by the forbidden dipole
SHG (χ⁽²⁾ = 0), the design's own correct observable, plus E-value intensity statistics.** The
discriminator is computed; neither is measured by the other.

**DC link (solid, entry coordinate change).** Authenticated bytes enter the Montgomery-form
coupler `a ↦ a·R mod p` — an exact invertible change of basis applied once at entry, once at
exit. On the display path this is an index-matched sight glass; **[JUDGE] the AR coating /
index-matching fluid strongly suppresses Fresnel loss (exact only at one wavelength/angle),
governed by the index match, not by any shared coordinate frame.**

**Inverter + Clock + Crystal (solid data, dashed time base).** The FPGA's radix-2 NTT
butterfly converts coefficient form to evaluation form on μ_n; two-adicity is the octave bank
of decimation stages. The Clock is *exactly* faithful: writing `x = g^j`, multiply-by-
generator is `j ↦ j+1 mod n`, literally a modulus-n DDS phase accumulator with unit increment,
disciplined by an atomic reference **[JUDGE — Microchip SA.45s CSAC (cesium) or SA65 rubidium
MAC; the SA65 is rubidium, not the cesium CSAC]** whose isochronous ticks are AIR translation
invariance. μ_n is displayed as the centrosymmetric diamond and on a live scope. The NTT is
genuine computation; the diamond and scope are faithful readouts.

**Interleave manifold (solid, m channels).** The m committed codewords ride one carrier as
polarization-division / OAM channels (>20 dB measured isolation), demultiplexed by a photonic
lantern. The no-cross-talk theorem is the *proved* version of that datasheet line — shipped as
a theorem, enforced digitally; the optics only measures.

**Polarizing beam splitter — the fold (solid data, dashed challenge).** `f_γ = f_even + γ·f_odd`:
even on H, odd on V, a Wollaston separates the doublet on the halved domain μ_{n/2}, a
motorized analyzer — its angle driven by the *real* Fiat–Shamir γ on the dashed challenge edge
— projects onto the γ-axis. The projection geometry is exact Jones calculus; the field-*value*
of γ is the shadow (§4.2).

**Diamantane press (solid, per-layer compression).** Study 4's field-swapped Reed–Solomon
pipeline: `2w` power-sum syndrome accumulators (Prony/Berlekamp–Massey — the algebraic Nyquist
rate at `2w`), a BM systolic array, a Chien/Forney root scanner, all over BabyBear. Eight
popcounts (`CONDENSATE_BLOCKS = 8`) extract the condensate index — the supersolid update port
— flagging fully-occupied μ_{n/8}-cosets invisible to the `2w < n/8` syndrome window (the
systematic-absence lemma again). The *result* is then frozen into physical storage. **[JUDGE]
Storage is written OFF-instrument at a facility (fs-laser micromachining ~$100k+): GST
phase-change cells or 5D birefringent voxels. And the melt-quench mapping was inverted —
correct PCM thermodynamics: melt-quench (rapid cooling from the melt) = RESET = AMORPHOUS,
disordered, the "gas" write; a slower sub-melt crystallization anneal = SET = ordered, the
"condensate" write. So "freeze" for committing the ordered state ties to the crystallization
anneal, NOT the quench; the quench is the disorder-write. The benchtop coupon stores 1–2
bits/cell reliably; multilevel is research-grade and drift-limited.** The syndrome is computed
in silicon; the phase change only stores it and the order/disorder bit.

**Melting-curve gauge (dashed, admissibility).** A magnitude comparator asserts admissible iff
`residual_weight ≤ w` (`AboveMeltingCurve{residual_weight, budget}`), joined by `root-count ==
deg(σ)` and a syndrome self-check. The display face is a load-cell / melting-curve needle that
enters a green zone at the unique-decoding threshold, with clean failure below — the **norm
rigidity theorem's** honest refusal. Exact integer arithmetic; thermal needle is metaphor.

**Challenge control loop (dashed — reservoir → refrigerant → drive → insulation → quench).**
The entropy budget rendered as Study 3 thermodynamics. Coins are drawn *cold* (maximally
uniform) from a laser-phase-noise **QRNG** through a certified SP800-90B extractor — the one
genuinely-quantum source and a public beacon. They fill the **Extension reservoir** F_{p^k},
a `k·log₂ p`-bit pool gauged in bits and in liters of birefringent charge. Each query clocks
one cycle of the **Refrigerant loop**; **[JUDGE] a Peltier gives the visible frost/dew-point
display only — it is not cryogenic (~200–230 K floor). Genuine cryo (e.g. single-shot NV
readout) needs a Stirling/pulse-tube cold finger inside the vacuum dewar. NV centers operate
at 300 K, so "cryo" is display framing, not a physical operating requirement here.** The
compressor is driven by the **Inverter drive** — a scalar SiC VFD slaved to the STIR/WHIR
schedule, pitch rising and falling per layer. The **Insulation** is a vacuum dewar whose wall
thickness *is* the grinding barrier ζ, enforced by the grinding ASIC **[JUDGE — Bitaxe/BM1370,
requiring custom stratum-job-spoofing firmware to bind the grind to the transcript, and noting
the SHA256d vs single-SHA-256 primitive mismatch; not an unmodified drop-in]** that genuinely
burns `2^ζ` hashes and vents the heat as a metered space heater. The **Quench unit** is the
commitment-gated Fiat–Shamir hash `state ← SHA256(state ‖ roots ‖ syndromes)`; its avatar is a
sample-and-hold whose aperture, fired a microsecond *before* the Merkle root latches, stages a
real false-proof attack (the KRS grinding attack) — RBR soundness dramatized as no metastable
state.

**Casing (solid/dashed, commitment).** A bare FIPS 180-4 single-SHA-256 soft core computes the
Merkle vector commitment over layer digests and doubles as the Fiat–Shamir sponge — the real,
openable casing, and the *only* legitimately Grover-discounted component (√-speedup on hash
preimage; the arithmetic core is a counting fact with no quantum-search structure,
`pq_security_lens.md`). An optical-PUF speckle token seals the enclosure as an unclonable
*device* identity — explicitly **not** a stand-in for the Merkle commitment.

**Sampling ports (dashed queries → solid reads).** The sponge squeezes a query index
(`transcript.challenge_index(n)`); each of 32 ports fetches `(lo, hi)` from BRAM, verifies both
Merkle paths, and runs `fold_pair(lo, hi, γ, x)` against the next layer. **[JUDGE] In the
display a probe laser and an addressable grating / SLM flash discrete spots at the 32 sampled
angles — this is NOT optical Bragg off the diamond lattice (visible light cannot Bragg off a
~0.36 nm lattice; Bragg is an X-ray phenomenon, reserved for the QC bench). The spots show
which leaves were asked; the consistency and path checks run in silicon.**

**Verifier (dashed, the crystallographer).** One lamp crystallizes to PROVEN iff no defect
surfaces at any sampled angle. On the static Diamantane cycle the same core reconstructs `M`
losslessly at the same panel.

---

## 4. Where the physics stops being the math

Every point where a physical component only *shadows* the finite-field operation —
`PHYSICS_REALITIES.md` §6 discipline turned on the hardware.

1. **Inverter analog display.** Computes the DFT over ℂ — the characteristic-0 analytic
   shadow of the NTT. Analog amplitude addition never reduces mod p and is never exact.
   Faithful in the multiplicative silhouette (roots of unity, `x↦x^k`, butterfly graph,
   twiddle rotation all map: μ_n(F_p) ≅ μ_n(ℂ)); false in the additive flesh (`a±b`, reduce
   mod p). Visualizer only; only the FPGA NTT's transcript is accepted.

2. **Polarizing-beam-splitter fold.** Even/odd projection is exact Jones calculus, but γ is a
   *finite-field element* while a wave-plate angle is a *real continuous* angle; over ℂ the
   projection matches only projectively (`γ' = tan γ`). Linear geometry exact; field-value of
   the challenge is the shadow, angle-synchronized to the digital γ but never certifying it.

3. **Crystal μ_n (diamond).** Centrosymmetry is *real and load-bearing*: Fd-3m has a true
   inversion center, its forbidden SHG **[JUDGE — this, not XRD systematic absences, is the
   genuine centrosymmetry certifier: Friedel's law makes XRD blind to the inversion center]**
   is the physical sibling of the vanishing-χ⁽²⁾ selection rule, giving `±x` a genuine
   physical counterpart. But the lattice does **not** carry the cyclic group law `x↦g·x`; the
   phasor-circle ordering is an *addressing convention* over a 3D fcc-diamond lattice. It
   stores and testifies; it does not compute. (Display: feasible. Computer: impossible-as-stated.)

4. **Clock t↦g·t.** *Mostly faithful* — the DDS accumulator is exactly `j↦j+1 mod n`, and the
   atomic reference is genuine isochronous stability. **[JUDGE — the atomic reference must be
   correctly named: cesium CSAC = SA.45s, rubidium MAC = SA65; "CSAC SA65 cesium" is a
   conflation.]** The *shadow* is only the discrete-time-crystal illustration: its subharmonic
   order pictures the constraint's rigidity but is not literally multiplication-by-g in F_p.

5. **Extension reservoir F_{p^k}.** "Heat capacity = k·log p" is exact as a *bits-per-draw
   ledger*; its equation with a literal J/K heat capacity holds only via Landauer. Calcite
   double-refraction is a faithful analogy for the two-component F_{p²} medium (conjugation =
   polarization flip), but the field structure is enforced digitally; the birefringence is a
   picture.

6. **Refrigerant loop.** A faithful *ledger* (joules-moved per cycle beside bits-removed per
   query) and directionally correct (paying work to hold low entropy = spending queries to
   hold low uncertainty; grinding = a heat leak). But logical entropy per query is ~10⁻²⁰ J/K
   (~10⁻¹⁷ J for a ~10⁴-bit proof), while a macroscopic loop moves ~10¹⁷–10²⁰× more — the
   demonstrator is deliberately, instructively oversized by ~20 orders. **[JUDGE — additional
   shadow: the Peltier stage reaches only ~200–230 K and provides frost theater, not
   cryogenics; the thermodynamic framing illustrates the accounting, it is not an identity.]**

7. **Insulation ζ.** Wall-thickness-as-barrier-height is faithful, but the enforced grinding
   cost lives in the SHA-256 ASIC as *real* `2^ζ` work; the dewar wall is its stand-in.
   **[JUDGE — the ASIC needs stratum-job-spoofing firmware to bind the grind to the transcript
   and computes SHA256d, not the casing's single SHA-256; "unmodified drop-in" was false.]**

8. **Diamantane press storage (GST / 5D voxel).** Phase-change and birefringent voxels
   faithfully store the pressed layer and the order/disorder bit, and the phase transition
   faithfully pictures the ship-time write. But they do **not** compute the syndrome — power-
   sums, BM, Chien/Forney are silicon arithmetic. **[JUDGE — and the direction was inverted:
   melt-quench = amorphization = the DISORDERED "gas" write (RESET); the slower sub-melt
   crystallization anneal = the ORDERED "condensate" write (SET). "Freeze into the ordered
   state" must attach to the crystallization anneal, not the quench.]**

9. **Melting-curve gauge.** Threshold logic exact (`deg σ` vs `w`, clean failure below = the
   norm rigidity theorem's honest refusal). The thermal/weight needle is an exact *metaphor*
   for a comparator, not new math.

10. **Interleave manifold.** PDM/OAM transport and its measured >20 dB isolation are faithful
    as analogy to the no-cross-talk theorem, but the MCA correlated-agreement bound is
    *proved* (digital, ε-bounded against an adversary); photonics only *measures* isolation.
    The machine ships the datasheet line as a theorem — that gap is the point.

11. **Sampling ports (diffraction display).** The spots faithfully show *which* leaves were
    queried at *which* angles, but fold-consistency and Merkle-path checks run in silicon; the
    spots do not certify. **[JUDGE — the visible spots come from an SLM / written grating, NOT
    optical Bragg off the diamond lattice; visible light cannot Bragg off a ~0.36 nm lattice.]**
    The ADC variant is faithful only in the heroic optical build, and even there recovering
    the exact BabyBear element from a quantized intensity needs its own recursive Reed–Solomon
    layer.

12. **Defect inspector.** **[JUDGE — corrected] XRD systematic absences genuinely certify the
    host's TRANSLATIONAL symmetry (Bravais + glide/screw) — the extinction rule =
    systematic-absence lemma analogy — but NOT centrosymmetry (Friedel's law). The inversion
    center is certified by forbidden SHG (χ⁽²⁾ = 0) and E-value statistics, not by
    diffraction.** Crossed-polariscope birefringence genuinely catches disguised strain. The
    resultant discriminator `Res(Φ_n, f_D)` is a *computed rational integer*, not a
    diffraction observable. The diffractometer certifies the host's lattice; it does not
    measure the discriminant.

13. **Casing (optical PUF).** The speckle token is a genuine physical commitment via
    unclonability — but to the *device*, not the transcript. It does not compute SHA-256, has
    no Merkle openable-path structure, rests on physical unclonability not collision-
    resistance, and has no Grover structure. Mapping the PUF onto the layer-digest commitment
    would be wrong math; the SHA-256 Merkle ASIC is the real casing.

14. **DC link (oil).** Montgomery form is an *exact* invertible change of basis. **[JUDGE — the
    index-matching oil / AR coating SUPPRESSES (does not exactly eliminate) real Fresnel loss,
    exact only at a single wavelength/angle, governed by the index match, not a shared
    coordinate frame]** — and only on the optical display path; the digital DC link is a fixed
    permutation of the one-hot modes.

15. **Inverter drive (VFD).** The STIR/WHIR mapping is faithful and its algorithmic precedent
    is real, but a scalar VFD modulates one axis only (frequency → queries/layer); the
    protocols re-tune rate *and* arity *and* security allocation, so full fidelity needs a
    multi-axis vector drive. The single-frequency knob is a 1-D shadow of a 3-D schedule.

**The single deepest lesson, plainly:** finite-field exactness lives in *discrete, carry-free
routing and comparison* — permutations of one-hot modes and integer syndromes in silicon —
never in the amplitude of an analog beam or the phase of a lattice. Optics and crystals carry
the *geometry* perfectly (the multiplicative circle μ_n, the `±x` centrosymmetry, the fold
projection, the extinction rule) and the *arithmetic* only as a shadow. The beautiful
interferometer computes the wrong field fast; the humble routing network computes the right
field slowly; only the routing network's transcript is accepted. Every seam where the two
diverge is labeled on the exhibit rather than fudged.

---

## 5. Bill-of-materials sketch by tier

**[JUDGE] The BOM is split into two honest tiers. The earlier "~$350–600 unit that actually
proves" was only sane for the FPGA + comparator + Bitaxe subset; the QC bench, quantum-entropy
source, and full display layer push a complete apparatus into five-to-six figures. Unpriced
line items (XRD, QRNG, fs-writer) are now priced, and no total is built on the low end of
every line at once.**

### TODAY — PROVER CORE (the subset that genuinely proves — ~$400–700)
- FPGA board: **AMD Artix-7 100T (Arty A7)** — **[JUDGE — budget ~$330–380, not $300; street
  price crept above the old $249 MSRP]**. Hosts the fully-parallel arithmetic floor: BabyBear
  DSP48 field ALU (Montgomery), Diamantane press (syndrome + BM + Chien/Forney), condensate
  extractor, melting-curve comparator, 32 sampling ports, bare single-SHA-256 Merkle +
  Fiat–Shamir sponge.
  - Cheaper alt: **Lattice ECP5 (LFE5UM-85F, ~$150)** — **[JUDGE — on the small ECP5 the 32
    ports and SHA cores are heavily TIME-MULTIPLEXED/serialized, not 32 parallel ports; the
    fully-parallel floor belongs on the Artix-7 100T tier.]**
- On-board SRAM/DDR for committed layers; USB-UART host link and power (~$20).
- Load cell + LM339 comparator for the melting-curve needle (~$15).
- **Bitaxe Gamma daughterboard (BM1370, ~$150)** as the grinding-PoW insulation stage —
  **[JUDGE — requires custom stratum-job-spoofing firmware to bind the grind to the transcript;
  SHA256d vs single-SHA-256 mismatch noted; not "unmodified".]**

### TODAY — FULL APPARATUS (add the QC bench, entropy source, display — realistically 5–6 figures)
- **QC bench:** benchtop powder XRD **[JUDGE — ~$30k–100k+, a facility line]** + crossed-
  polariscope + SHG-null bench (the actual centrosymmetry certifier); secure element
  (SE050/TPM 2.0) for provenance.
- **Entropy source:** laser-phase-noise / avalanche **QRNG (ID Quantique Quantis, ~$1k–3k)** +
  SP800-90B extractor.
- **Time base:** **[JUDGE — Microchip SA.45s CSAC (cesium, ~$3k) OR SA65 rubidium MAC (~$1.5k)
  — matched species]**; disciplined XO if omitted.
- **Display optics (all deployed hardware):** Wollaston/Glan-Thompson prism + motorized HWP
  analyzer; calcite birefringent block; PDM/OAM (de)mux; **[JUDGE — Peltier TEC for frost
  display; Stirling/pulse-tube cold finger for any genuine cryo]**; vacuum dewar; probe laser +
  photodiodes and an **addressable grating / SLM** for the 32-spot ring **[JUDGE — spots come
  from the SLM, not diamond-lattice Bragg]**; cholesteric thermochromic strip; optical-PUF
  speckle token as the enclosure seal.
- **The medium:** CVD centrosymmetric diamond as the μ_n icon; at small `n ~ 16–64` a modest
  NV array as a physically-committed witness; **[JUDGE — GST cells store 1–2 bits/cell reliably
  on the benchtop; multilevel PCM is research-grade and drift-limited.]**
- **The WRITER (capital, off-instrument):** **[JUDGE — femtosecond-laser micromachining station
  (~$100k+, + positioning stage, often + anneal for NV formation) writes the coupons; it is a
  FACILITY capability. Price the WRITTEN coupon (cheap) separately from the WRITER (expensive).
  The instrument does not write voxels/NV at benchtop cost.]**

### 5-YEARS (integration, not invention)
- Integrated per-layer optical syndrome+recovery: diffractive/D2NN moment-extractor +
  compressive single-pixel capture feeding an FRI/Prony estimator, co-packaged with the press.
- A rewritable-yet-Merkle-committed store realizing the supersolid update port as a genuine
  `O(log n)` edit — flagged **NOVEL** (no medium is simultaneously commitment-bound and
  frictionlessly editable without re-encode).
- Multi-axis field-oriented vector drive replacing the scalar VFD (co-tune rate, arity,
  security per layer with full STIR/WHIR fidelity).
- Larger addressable NV arrays and single-shot NV readout (this is where the Stirling
  cryocooler earns its keep) to push the diamond witness up in `n`.

### HEROIC (physically possible, decades or breakthroughs away)
- Study 1's optical RNS one-hot butterfly computing the **exact** NTT over a real NTT prime
  (e.g. `p = 12289`, two-adicity 12) in passive nanophotonic routing — the right field in
  light, but `O(p)` modes per value; small-prime showpiece only.
- An ADC-based optical sampling port recovering the *exact* BabyBear element from a quantized,
  noisy diffraction-spot intensity — needs its own recursive Reed–Solomon layer on the analog
  readout.
- The one-atom-per-bit trace boule (~10⁹ atoms, ~0.3 µm crystallite for a 2²⁰-row trace).

### IMPOSSIBLE-AS-STATED (named so no one builds them)
- An analog/optical engine computing the exact NTT over the full extension field F_{p^k} at
  cryptographic scale (analog amplitude addition never reduces mod p).
- A literal one-Landauer-engine-per-query loop moving ~10⁻²⁰ J/K — far below the thermal-noise
  floor; only the deliberately-oversized demonstrator is buildable.
- The diamond lattice *itself* running the NTT/fold through its physical modes (it stores and
  testifies; it does not compute).
- **[JUDGE — moved here from HEROIC:] a discrete time crystal used as the machine's *actual*
  frequency standard. A DTC's subharmonic response has a period that is an integer multiple of
  the EXTERNAL drive period — it is phase-locked to and defined relative to the drive, so it
  provides no independent or absolute reference. Rigidity against perturbation does not create
  an absolute time base; you still need the drive clock. The atomic reference (cesium/rubidium)
  remains the only genuine absolute time base; the DTC stays an *illustration* of the clock's
  rigidity.**

---

## 6. The creative twists worth keeping

1. **One object, read twice.** The static Diamantane cycle and the interactive Crystalline
   cycle run on one FPGA and one cold head; a visitor watches a single object demonstrate
   compression, then soundness — the canonical relation sentence made physical.
2. **The three honest exceptions, and only three.** QRNG (real quantum coins), grinding ASIC
   (real `2^ζ` joules), optical RNS butterfly (light exactly computes mod-p for small p). Every
   other "computing" component is silicon in a costume, and the exhibit says so.
3. **The disorder ledger you can read in two units.** The extension reservoir gauged
   simultaneously in bits and in liters — "26 queries / +15.5 bits" as a fuller tank.
4. **Security you can feel.** The grinding ASIC vents `2^ζ` hashes as a metered space heater;
   the dewar wall *is* the barrier height. (With the firmware caveat now attached.)
5. **The false-proof attack, staged.** A sample-and-hold fired before the Merkle root latches
   dramatizes RBR soundness as "no metastable state" — the KRS grinding attack you can watch.
6. **The centrosymmetry certifier is the crystal's own forbidden harmonic.** After the judge
   correction this is *stronger*, not weaker: the SHG-null (χ⁽²⁾ = 0) is the deepest genuinely-
   faithful mapping in the machine — a real physical selection rule standing in for the
   vanishing-character selection rule — while XRD honestly certifies only the translational
   lattice.
7. **The medium as a pocketable proof.** One proof frozen into a GST cell or a 5D silica voxel
   — a speck you carry — with the order/disorder bit written by the correct thermodynamic step
   (crystallization anneal for the ordered commit, melt-quench for the disorder write).
