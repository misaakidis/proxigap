# Polarization processing on one physical object

*2026-07-22, orchestrator. Dialogue capture; answers "can the machine use different
polarizations to process info on the same physical object?" Three stacked senses, the
first two exact. Canon terms.*

## 1. The fold IS a polarizing beam splitter [EXACT]

Every codeword on mu_n decomposes uniquely as f(x) = f_even(x^2) + x*f_odd(x^2): two
components with respect to the +/-x involution (the centrosymmetry doublet — each point of
mu_{n/2} has fibre {+/-x}, a two-state internal degree of freedom). The decimation step
processes BOTH components simultaneously on the same halved domain and recombines them
with the round challenge: f_gamma = f_even + gamma*f_odd — i.e. projection onto a
gamma-oriented axis. Reading: the fold = polarizing beam splitter (splits the two
orthogonal components carried by one object); the challenge gamma = the polarizer angle,
chosen randomly per round; soundness = a cheater must be consistent at every angle, and a
random angle catches inconsistency. Radix-2^k folds generalize to 2^k polarization states
per step (OAM-style multiplexing). All of this is standard FRI structure re-read; the
polarization language is exact, not decorative.

## 2. Interleaving = m-channel multiplexing with a NO-CROSS-TALK THEOREM [EXACT, session]

m interleaved codewords = m channels on the SAME physical domain (one object, m
polarization states in the generalized sense). The correlated-agreement / free MCA
interleaving results (680 Thm 4.7; our degree-stratified cluster theorem) are precisely
the statement that the channels do not interfere: agreement correlates across channels,
adversarial cross-talk is bounded by the same epsilon chain. Polarization-division
multiplexing with a proved isolation spec.

## 3. Extension components = birefringence [EXACT structure, physical analogy]

F_{p^2} over F_p is a two-component medium; conjugation = polarization flip; the circle /
twisted crystal (f=2, circle_ecfft_domains.md) processes conjugate pairs as one physical
object — double refraction (calcite). The base/probe split reads as: data polarized in
the base plane, challenges drawn from the full birefringent medium.

## Physical counterparts [VERIFIED tech, dictionary]

Polarization-division multiplexing (optical fiber, 2x capacity), OAM multiplexing (many
states), calcite double refraction, liquid-crystal displays (computing WITH polarization),
photoelastic stress analysis (stress read out through crossed polarizers — cf. the MEV/
piezo readings: interrogating hidden stress by polarized probes).

## One new question [OPEN]

The polarizer reading suggests a Bell-test-flavored soundness formulation: consistency
demanded at randomly chosen "analyzer angles" gamma_1, gamma_2 at successive layers —
is there a CHSH-like inequality bounding classical (cheating) strategies that honest
codewords saturate? Likely a re-dress of existing soundness algebra, but worth one look:
if a nontrivial inequality exists, it would give soundness a device-independent-style
statement.

## 5. The holographic machine, completed (2026-07-23 addendum — session upgrades)

*The user's formulation: "the holographic machine is a polarizing beam splitter." Confirmed —
§1 above is the [EXACT] core — and three results from this session complete it. Cross-refs:
`landauer_compression_band.md`, `geometry_of_c1_and_physics_verdict.md` §2/§4,
`archimedean_smart_sharpening.md`, `holographic_past_threshold.md`.*

- **"Holographic," precise (optical-recording sense).** The PBS sort `Φ: f ↦ (f_e, f_o)` is the
  LOSSLESS stage (dimension-preserving bijection, zero erasure — a physical beam splitter is
  unitary) `[DERIV, landauer_compression_band §2]`; the analyzer `g_α = f_e + α f_o` is the ONLY
  lossy step and its error IS the proximity gap; the Merkle/Fiat–Shamir transcript is the
  **hologram** — the Bennett history tape, soundness = consistency-checking the recorded
  interference record. Machine = **PBS cascade (log₂n stages, one per 2-adic digit = a photonic
  FFT mesh; DIT twiddles = waveplates before each PBS) + random analyzer + hologram.**
  Disambiguation: this is the OPTICAL sense of holographic; the AdS/CFT sense is fenced
  (`holographic_past_threshold.md`, export-only).
- **The machine's symmetry group IS the polarization group `[GROUNDED, ≈THM]`.** The monodromy is
  Class C: `USp(2) = SU(2)` = the polarization transformation group (Poincaré sphere). Frobenius
  class = polarization rotation angle θ; Sato–Tate = Haar on analyzer outcomes; trace readout
  `2cosθ` = Stokes parameter. The machine's noise statistics are polarization statistics by
  Katz–Sarnak, not by metaphor (`geometry_of_c1_and_physics_verdict.md` §4).
- **The honest boundary — a proved inversion `[DERIV]`.** Photonics is ℂ-native: the PBS machine
  physically realizes the ARCHIMEDEAN layer (μ_n ⊂ S¹, Parseval/Mahler = Layer 1 of the geometry
  note). This session proved the fine structure — exceptionality, the quenched worst case — is
  PURELY p-ADIC (`archimedean_smart_sharpening.md`: exceptional configs are archimedean-generic;
  selection is p²-divisibility). **The holographic machine embodies the annealed face and is
  structurally blind to the worst case; T1/C1 are the quenched warranty the optics cannot provide
  for itself.** This is the machine-side statement of the export verdict: physics gets the bulk,
  arithmetic keeps the tail. Paper placement: crystalware section, one paragraph, with this fence.
