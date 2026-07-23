# Crystalware, strengthened: the materials science of information

*2026-07-23, machine-algebra thread, answering the user's diagnosis that Movement III
(Crystalware) is still weak. This note reframes it and gives it its deliverable. All
materials facts below are agent-verified [VERIFIED lit] (10/10 confirmed: point groups,
device roles, references, tallies). Tags as usual; the whole section is sequel /
Appendix-B grade, credited — its contribution is an ORGANIZATION, not new physics.*

## 0. The reframing that fixes the weakness

The weak Crystalware asked **"which symmetry class computes?"** — ill-posed. It is the
source of the retracted 2^k pun (CORRECTION_only_math_certifies.md): compute, certify,
and general store are NOT single response tensors, so Neumann's principle cannot license
them, and pretending it does was the overclaim.

The strong Crystalware **inverts the logic**. Do not ask which symmetry computes. Start
from the crystals we ALREADY use to process information — silicon, quartz, silica fiber,
lithium niobate, superconductors, diamond, the optical lattices in the lab — read off the
property each one actually provides, and organize them by the **algebraic von Neumann
organ** (von_neumann_algebra_map.md) they serve. This is empirical, not speculative. The
deliverable is exactly what the user described: **a catalog of crystals and their
information characteristics** — crystal → symmetry/property → information role → machine
organ → status. A materials science of information.

## 1. The columns — the algebraic Neumann organs (what must be provided)

The machine's organs, each an algebraic role (von_neumann_algebra_map.md, three-level
dichotomy):
- **CA** — arithmetic: F_p arithmetic, the butterfly. [group + idempotent]
- **M** — the record/memory: idempotent WRITES; storage = broken symmetry.
- **CC** — control + clock: the group of units + the temporal lattice (time = ×g).
- **I/O** — transduce / modulate / sense: tensor-mediated coupling to the world.
- **MOVE** — lossless transport / interconnect.
- **vitreous organ** — the quench (a glass; commit + hide).
- **certifying organ** — the non-invertible fold (query).
These are the functional slots. Some are GROUP organs (reversible: CA-compute, CC,
MOVE), some are IDEMPOTENT organs (irreversible: M, certify) — §4.

## 2. The rows — real information crystals (what provides it) [catalog]

Status: [DEPLOYED] = in production hardware today; [LAB] = experimental; [ANALOGY] =
dictionary only. Symmetry class in Schoenflies (Hermann–Mauguin).

| crystal (material) | symmetry class | property | organ | licensed by | status |
|---|---|---|---|---|---|
| **Silicon** (diamond-cubic) | O_h (m-3m), centrosymmetric | semiconductor band gap; the transistor = a switchable flip-flop | CA + M + CC (the whole vN core on one crystal) | band structure (NOT a tensor) | [DEPLOYED] |
| **α-Quartz** (SiO2) | D3 (32), chiral, piezoelectric | piezoelectric resonance → frequency reference | CC (the clock — literally the "quartz clock") | Nye: piezo tensor survives (acentric) [EXACT] | [DEPLOYED] |
| **Silica glass** (fiber) | amorphous (no lattice) | ultralow-loss guided light (~0.2 dB/km) | MOVE (the interconnect/bus) | transparency + TIR (glass, not symmetry) | [DEPLOYED] |
| **Lithium niobate** (LiNbO3) | C3v (3m), acentric ferroelectric | Pockels effect; photorefraction | I/O modulate (EO modulators); STORE (holographic) | Nye: rank-3 EO tensor survives [EXACT] | [DEPLOYED] |
| **Ferroelectric** (PZT, HfO2) | polar, broken symmetry | switchable domain polarization | M (FeRAM nonvolatile bit) | broken symmetry / π0 domain label | [DEPLOYED] |
| **Ferromagnet** (racetrack) | broken symmetry | domain-wall position | M (racetrack/MRAM bit) | π0/π1 defect label (Mermin) | [DEPLOYED] |
| **Superconductor** (Nb, RSFQ) | broken U(1), π1=Z | single flux quantum Φ0 = h/2e; Josephson switch | reversible CA + M (flux memory) | π1 topological integer | [DEPLOYED] |
| **Diamond** (NV centers) | cubic lattice + point defect | optically-addressable spin qubit (room-T) | quantum M / sensing | defect state (NOT a bulk tensor) | [DEPLOYED/LAB] |
| **NTT butterfly** on FPGA/ASIC (silicon) | the μ_n domain realized | F_p arithmetic as the butterfly dataflow | **CA** — today's literal crystal of OUR domain | the cyclic 2^k structure (algebraic) | [DEPLOYED — ours] |
| **Photonic mesh / SLM** (Si-photonics, LiNbO3) | acentric optical media | analog optical matrix multiply | analog COMPUTE accelerator | Nye EO + free-space Fourier optics | [DEPLOYED/LAB] |
| **Optical lattice / quasicrystal** (cold atoms) | engineered 8-fold (Z[ζ8] shadow) | programmable geometry; ⟦5,1,3⟧-scale qubits | the protection organ (holographic codes) | cut-and-project geometry | [LAB] |

## 3. The two honest regimes — the load-bearing fence

The catalog has TWO kinds of row, and conflating them was the old error:

- **TRANSDUCER organs** (clock, modulate, sense, move-EO, route): the Nye symmetry →
  property map is EXACT. n_G(W) > 0 licenses the role (symmetry_tensor_map.md): quartz's
  piezo tensor survives in 32 → it can clock; LiNbO3's rank-3 EO tensor survives in 3m →
  it can modulate; centrosymmetric crystals are odd-dead (no piezo/EO). This half is
  well-posed device physics [EXACT, Nye 1957].
- **COMPUTE / STORE / CERTIFY organs**: NOT tensor-mediated. Compute = BAND STRUCTURE
  (silicon's gap, not a response tensor); store = BROKEN SYMMETRY / defects (ferroelectric
  domains, trapped flux — π_n labels, not tensors); certify = an ALGORITHM running on
  ordinary matter. The crystal→organ mapping here is EMPIRICAL / engineering, NOT a
  symmetry theorem. Tag every such row [empirical], never [Nye]. Pretending these were
  symmetry theorems is exactly the retracted overclaim; the catalog states them as the
  engineering facts they are.

So the catalog is honest precisely by carrying the licensing column: [EXACT] for
transducers, [empirical] for compute/store/certify.

## 4. The spine — the dichotomy organizes the whole catalog

The catalog splits along the group/idempotent line (the session's through-thread):
- **GROUP organs** (reversible, dissipation-free in principle): CA-compute, CC-control,
  MOVE-transport. Provided by SYMMETRY — the crystal's point/translation group. Silicon
  logic's reversible core, quartz's oscillation, fiber's lossless transport.
- **IDEMPOTENT organs** (irreversible, Landauer-priced): M-store, certify. Provided by
  BROKEN symmetry / defects / non-invertible maps — never by a perfect crystal's
  symmetry (a perfect crystal cannot store, hologram_memory_or_processor.md §2). Every
  storage crystal in the catalog is a broken-symmetry crystal: ferroelectric domains,
  magnetic domains, trapped flux. The certifying organ is the crystal's own
  non-invertible fold (the norm map, G4).
This is WHY the catalog looks the way it does: symmetry gives you the reversible organs;
you must BREAK symmetry (or run a non-invertible map) to get memory and certification.
The materials science of information is the materials science of that split.

## 5. What we already deploy (the user's point, grounded)

The user's intuition — "we already use crystals as CPU, fiber, experiments" — is the
empirical backbone:
- **CPU = silicon** (O_h): the entire von Neumann core (CA+M+CC) on one centrosymmetric
  crystal. Centrosymmetry means silicon is odd-dead as a transducer — it computes, it
  does not transduce; a different crystal (quartz, LiNbO3) is bolted on for clock/IO.
- **Fiber = silica glass**: MOVE. Amorphous — the glass phase, the same two-fluid
  vocabulary as our condensate/quench.
- **Clock = quartz**: CC, via piezoelectricity — the one deployed crystal-as-clock, and
  a Nye-licensed transducer.
- **Ours, deployed**: the NTT butterfly on BabyBear/Goldilocks FPGA/ASIC IS the μ_n
  domain realized in silicon — today's literal physical crystal of the domain
  (physical_crystal_of_the_domain.md), serving the CA organ.
- **Experiments**: the eightfold optical lattice (the geometric shadow of Z[ζ8],
  programmable), the ⟦5,1,3⟧ realizations (protection organ, built in NMR + superconducting
  qubits), and the optical matmul mesh — see §6.

## 6. The capstone tie — the compute–certify hybrid IS a two-crystal machine

The strongest grounding, and it is something we BUILT this session: the compute–certify
hybrid (compute_certify_step1/2.md) is literally a **two-crystal Crystalware machine**:
- an **optical crystal** (photonic mesh / SLM / LiNbO3) does the analog matmul — fast,
  approximate, uncertified — the COMPUTE organ;
- a **silicon crystal** (Crystalline, the DEEP-ALI STARK we hardened + generalized to a
  direct matmul certificate) certifies the quantized claim in F_p — the CERTIFY organ.
Two crystals, two organs, one machine: analog optics computes, the arithmetic crystal
certifies. The certify organ is running code (rust/crystalline/src/air.rs); the compute
organ is deployed photonic hardware. **Crystalware is not a metaphor here — it is the
architecture of the verified-approximate-computation machine, with each organ a real
crystal, and we built the hard organ.** [This is the one place Crystalware earns
"contribution" grade rather than "catalog": the COMPOSITION optical-compute + F_p-certify
is the genuine open synthesis, rethink_and_ideas.md #3, now with a working certify half.]

## 7. The outcome (answering the user directly)

Yes — the Crystalware section's deliverable is exactly what you said: **crystals and their
information characteristics**, laid out as a catalog and organized by the algebraic von
Neumann organs. What makes it strong rather than weak:
1. It INVERTS the ill-posed question (empirical crystals → organs, not symmetry →
   function), so it never overclaims.
2. It carries the honest licensing split (§3): Nye-exact for transducers, empirical for
   compute/store/certify.
3. It is organized by the group/idempotent dichotomy (§4), which EXPLAINS the catalog
   rather than just listing it (symmetry → reversible organs; broken symmetry → memory).
4. It is grounded in deployed hardware (§5) including our own (the butterfly on silicon).
5. It has one genuine contribution, not just a table (§6): the two-crystal compute–certify
   machine, whose certify organ we built this session.

Contribution grade: the ORGANIZATION (Neumann-organ columns × empirical-crystal rows,
split by group/idempotent) is credited to Nye 1957 (transducer licensing) + Beyond
Silicon 2026 (substrate taxonomy); the two-crystal hybrid (§6) is the sequel's one real
synthesis. Never new physics; a new table plus one built machine.

## 8. Structure for the paper/sequel

Movement III (Crystalware) = §0 reframing → §2 catalog → §3 fence → §4 dichotomy-as-
organizer → §5 deployed → §6 the two-crystal hybrid (the payoff). This replaces the
symmetry-class-computer framing (keep symmetry_class_computer.md only as the transducer
sub-table with its [CORRECTED] banner). The ladder still closes: crystallic machine →
computer → computing → crystalware (the deployed register), now with a catalog and a
built two-crystal instance rather than a symmetry-→-function overclaim.

## References (all materials facts agent-verified [VERIFIED lit]; corpus for the frame)

Silicon: diamond-cubic, Fd-3m (No. 227), m-3m (O_h), centrosymmetric (Materials Project
mp-149) · α-quartz: trigonal 32 (D3), chiral, piezoelectric; the watch crystal runs at
2^15 = 32768 Hz · LiNbO3: 3m (C3v), ferroelectric, Pockels + photorefractive (MZ
modulators; holographic storage) · optical fiber: amorphous silica, ~0.2 dB/km near 1550
nm (best ~0.14), total internal reflection · RSFQ: bit = one flux quantum Φ0 = h/2e ≈
2.07e-15 Wb in a Nb loop (Likharev & Semenov, IEEE Trans. Appl. Supercond. 1(1), 3–28,
1991; precision note: SFQ pulses have time-integral Φ0, stored bits = trapped flux) · NV
diamond: room-T optically-addressable S=1 electron-spin qubit (nuclear-spin memory) ·
FeRAM (PZT / HfO2 polarization); racetrack (Parkin–Hayashi–Thomas, Science 320, 190,
2008; precision note: commercial MRAM = MTJ free-layer magnetization, domain walls are
specifically the racetrack mechanism) · photonic matmul (Shen et al., "Deep learning with
coherent nanophotonic circuits," Nat. Photonics 11, 441–446, 2017; 56-MZI silicon mesh)
· point-group tallies 11 centric / 21 acentric / 20 piezo / 10 polar; 432 (O) is the sole
acentric-but-not-piezoelectric class. Corpus: von_neumann_algebra_map.md,
symmetry_tensor_map.md, crystal_groups_and_information.md, hologram_memory_or_processor.md,
physical_crystal_of_the_domain.md, compute_certify_step1/2.md, Nye 1957, Beyond Silicon
(arXiv:2604.09833).
