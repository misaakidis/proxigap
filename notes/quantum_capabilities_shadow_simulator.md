# Quantum capabilities of the shadow simulator

*2026-07-23, machine-algebra thread, answering the user. Extends simulator_of_the_shadow.md.
Citation pass by a verification agent (exact strings patched per its verdicts). Tags as
usual; sequel/Appendix-B grade. The load-bearing fences of the two-shadows dictionary
(physical_crystal_of_the_domain.md) apply throughout.*

## 0. One-paragraph answer

Four genuinely quantum capabilities, in ascending depth: (1) COHERENT WALKS — the
platform prepares superpositions whose short-time diffraction dynamics is a
continuous-time quantum walk on the rank-4 PARENT lattice ℤ[ζ_8] (demonstrated); (2)
QUANTUM PHASE TRANSITIONS — single-particle localization and, with interactions, the
non-ergodic 2D Bose glass, probed through matter-wave coherence (demonstrated); (3)
INHERITED TOPOLOGY, the deep one — quasiperiodic systems quantum-mechanically REMEMBER
their parent's dimensions: 1D quasiperiodic chains carry 2D quantum-Hall topology and
2D quasicrystals carry 4D quantum-Hall topology (second Chern number), physically
accessed by adiabatic pumping of the PHASON coordinate — a translation in the internal
(perpendicular) space of the cut-and-project scheme, i.e. steering through the parent's
extra dimensions; measured in cold atoms and photonics (the 2018 twin Nature pump
experiments); (4) MANY-BODY FRONTIER — quasiperiodic many-body localization
(demonstrated in 1D; open in 2D on this platform). What it is NOT: a gate-model quantum
computer (analog Hamiltonian simulator — no universal gates, no error correction), not
an oracle for the arithmetic shadow (crossing fence), and its outputs remain
uncertified measurements (compute–certify hybrid is the only bridge). Nothing here
factors: the Shor fence stands — a simulator of the shadow holds no hidden period.

## 1. Demonstrated on the eightfold platform [VERIFIED lit]

- **Coherent superposition / quantum walk in the parent**: short-time diffraction
  dynamics = continuous-time quantum walk on the homogeneous 4D tight-binding lattice
  (Viebahn et al., PRL 122, 110404 (2019), their abstract language) — the quantum
  coherence lives on the rank-4 module, i.e. the parent ℤ⁴ ≅ ℤ[ζ_8].
- **Single-particle quantum phase transition**: depth-driven extended → critical →
  localized at V₀ ≈ 1.78 E_rec (Sbroscia et al., PRL 125, 200604 (2020)).
- **Many-body quantum phase**: superfluid ↔ 2D Bose glass, phase diagram mapped,
  non-ergodicity probed via coherence (Yu–Bhave–Reeve–Song–Schneider, Nature 633,
  338–343 (2024)).

## 2. The deep capability: the shadow carries the parent's topology [VERIFIED lit;
dictionary line FRAMING]

- 1D quasiperiodic (Harper/AAH) chains inherit 2D quantum-Hall topology; boundary
  states pump as the potential's phase — the PHASON coordinate — is cycled (Kraus–
  Lahini–Ringel–Verbin–Zilberberg, PRL 109, 106402 (2012), photonic demonstration).
- 2D quasiperiodic systems inherit 4D quantum-Hall topology — a second-Chern-number
  response (Kraus–Ringel–Zilberberg, PRL 111, 226401 (2013)).
- Both measured through topological charge pumps in 2018: cold atoms (Lohse–Schweizer–
  Price–Zilberberg–Bloch, Nature 553, 55 (2018)) and photonic waveguide arrays
  (Zilberberg–Huang–Guglielmon–Wang–Chen–Kraus–Rechtsman, Nature 553, 59 (2018)).
- The knob is the PHASON: in cut-and-project language, a phason is a translation in the
  INTERNAL (perpendicular) space, as opposed to a phonon (physical-space translation)
  (Socolar–Lubensky–Steinhardt, PRB 34, 3345 (1986) for the phonon/phason distinction;
  Baake–Grimm 2013 for the shifting-acceptance-window wording). Pumping the phason
  literally steers the system through the parent's extra dimensions and reads out the
  parent's Chern topology.
- Dictionary line [FRAMING]: **the quantum capabilities of the shadow are the
  topology of the parent** — the same structural fact as our two-shadows parentage
  (the shadow never forgets ℤ[ζ_n]), now stated by quantum transport instead of by
  ring homomorphism. Fence: this is the OPTICAL shadow's memory of the parent; it says
  nothing about μ_n.

## 3. Frontier [VERIFIED lit for 1D; open beyond]

- Quasiperiodic many-body localization demonstrated in 1D (Schreiber et al., Science
  349, 842 (2015)); the 2D interacting eightfold platform (Bose-glass line above) is
  the current edge — 2D quasiperiodic MBL is open territory.
- Critical/multifractal states at quasiperiodic transitions: studied theoretically;
  platform-accessible.
- Tweezer-array quasicrystal geometries [VERIFIED, geometry only]: single Sr atoms
  trapped in a PENROSE-tiling tweezer arrangement (225 traps) on a Rydberg-capable
  metasurface platform (Holman et al., Nature 2025, arXiv:2411.05321) — a trap-GEOMETRY
  demonstration, not a quasicrystal-physics study; NO dedicated Rydberg quasicrystal
  quantum-simulation experiment or proposal was found — do not claim one. (And it is
  Penrose, not Ammann–Beenker.)
- Phason steering as programmable hardware [VERIFIED, attribution corrected]: full
  translational AND phasonic control of an eightfold quasiperiodic optical lattice is
  demonstrated by the Yale group (Neely–Wilson–Everly–Yao–Zanetti–Brown, "Programmable
  Dynamic Phase Control of a Quasiperiodic Optical Lattice," arXiv:2604.07631, 2026;
  >70 dB phase-noise suppression) — an ENABLING capability; topological pumping on such
  a platform is not yet demonstrated. NOT a Cambridge capability: their relative-phase
  control is lattice stabilization only. So the §2 program (pump the phason, read the
  parent's second Chern number on the eightfold shadow) is, as of this note, hardware-
  ready but physics-undone — a real experiment waiting to happen, not ours to claim.

## 4. What it is NOT [fences, all standing]

- Not a gate-model quantum computer: an analog Hamiltonian simulator — no universal
  gate set, no qubits in the computational sense, no quantum error correction; its
  "program" is geometry + depth + phases, its output a measurement with error bars.
- Not an oracle for the arithmetic shadow: no measurement evidences a proximity gap, a
  list bound, or C1 (shadow-crossing fence).
- Not self-certifying: analog ≠ exact; the only bridge to conviction is the
  compute–certify hybrid on quantized CLAIMS (rethink_and_ideas.md #3).
- Not a factoring machine: no hidden period exists anywhere in this system to extract
  (the corpus's Shor/opacity fence, 52d0a05, unchanged).

## References introduced by this note (agent-verified; strings per the pass)

Kraus–Lahini–Ringel–Verbin–Zilberberg, PRL 109, 106402 (2012) · Kraus–Ringel–
Zilberberg, PRL 111, 226401 (2013) · Lohse–Schweizer–Price–Zilberberg–Bloch, Nature
553, 55–58 (2018) · Zilberberg–Huang–Guglielmon–Wang–Chen–Kraus–Rechtsman, Nature 553,
59–62 (2018) · Schreiber et al., Science 349, 842–845 (2015) · Socolar–Lubensky–
Steinhardt, PRB 34, 3345–3360 (1986) + Baake–Grimm (2013) [phasons = internal-space
translations / window shifts] · Holman et al., Nature (2025), arXiv:2411.05321
[Penrose tweezer geometry, Rydberg-capable] · Neely–Wilson–Everly–Yao–Zanetti–Brown,
arXiv:2604.07631 (2026) [programmable phasonic control, Yale] · (plus the
eightfold-platform trio already cited in simulator_of_the_shadow.md).
