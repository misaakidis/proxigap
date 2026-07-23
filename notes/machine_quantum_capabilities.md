# Quantum capabilities of the machine

*2026-07-22, orchestrator. Dialogue capture; extends pq_security_lens.md from posture to
capability. Tags per admissibility rule.*

## A. Immunity, priced exactly [GROUNDED]

- The bulk cannot quantum-melt: the arithmetic core is a counting fact, no computational
  assumption to attack (pq_security_lens.md).
- Shor finds nothing: Shor extracts HIDDEN periodicity/discrete logs. The crystal's cyclic
  structure is PUBLIC — nothing is committed to the hardness of its group. You cannot
  steal what is displayed; the opacity principle protects by having no secret to reveal.
  Contrast KZG/pairings (Shor-broken), which is why hash-based STARK migration exists.
- The shell is Grover-discounted EXACTLY: barrier heights halve (grinding zeta -> zeta/2,
  query soundness bits halve); Grover optimality means doubling kappa restores the spec —
  a priced renovation, not a breach. Post-quantum soundness of the
  Kilian/Fiat-Shamir shell has literature backing (Chiesa-Ma-Spooner-Zhandry line)
  [VERIFIED field].

## B. Quantum-certified refrigerant [capability, real technology]

Device-independent randomness expansion (Bell-test-certified QRNGs) feeds the challenge
reservoir with entropy whose quality is certified by nonlocality — no trust in the device.
The cooling loop's working fluid becomes provably pure. Natural fit: the machine's fold IS
a polarizing beam splitter (polarization_processing.md); Bell tests are the same optics at
two stations.

## C. Quantum workpiece: quantum crystals on our lattice [VERIFIED field]

Quantum polynomial (RS) codes over F_p (Aharonov-Ben-Or fault tolerance) are CSS codes
evaluated on our domains — quantum information protected by OUR crystal's order. QEC
generally = crystalline order for quantum data (topological codes = its most rigid form).

**Quantum Diamantane [RESOLVED → NEW-OBJECT, `quantum_diamantane.md`].** Coherent isometry
`V:|M⟩ ↦ |E_w(M)⟩` on w-sparse supports exists iff above the classical melting curve
([MEASURED] hydrogen atom); no-cloning dissolved by `V†`; classical double-duty splits into
Knill–Laflamme `2w+1` vs Schumacher `S(ρ)`. Exact-linear opacity ≈2 [FORCED]
(`quantum_c1_probe.md`); entropy floor needs dropping the syndrome interface. `E_w`
Shor/HSP [KILLED] (`quantum_Ew_attack_probe.md`). Supersolid updates = transversal gates,
ceiling Eastin–Knill. Closest family: Aharonov–Ben-Or Galois-qudit RS on `μ_n`.

## D. Entangled provers: reach vs hazard [VERIFIED: MIP* = RE; hazard banked]

With two entangled provers and a classical verifier, interactive proofs verify all of RE
(Ji–Natarajan–Vidick–Wright–Yuen). Entanglement upgrades the certainty machine's reach from
NP-time-bounded testimony to everything enumerable — **as capability**.

**Honest correction (`bell_soundness.md`, closes `polarization_processing.md` §OPEN).** The
single-machine polarizer reading of the fold is classically local (LHV; no Bell violation;
CHSH correlator sits at the classical bound `|S|≤2` — a re-dress of FRI per-round
soundness). Only a *split-prover* deployment is a nonlocal game. There, classical
low-degree-test soundness **does not transfer** to entangled provers (Natarajan–Vidick
repair; the 1302.1242 claim failed). Split-prover Crystalline: entangled cheating is an
**attack surface**, not a feature — sequel/future-work, not a paper-body result.

## E. The pleasing inversion [GROUNDED — sharpened]

Verifying QUANTUM computation classically (Mahadev) currently rests on an **extended
noisy trapdoor claw-free family** — concrete basis: quantum-hard LWE with superpoly
noise (`mahadev_inversion_probe.md`). Hashes/QROM can *compile* such protocols; they do
not replace the secret trapdoor. Our RS/FRI core on public `μ_n` is information-theoretic
classical-oracle verification — no hidden claw, no dual-mode keys, no extracted-state
binding — so it cannot host Mahadev-style CVQC without importing a different hardness
assumption. Generic-TCF / isogeny candidates exist in the literature; no mature
hash-only, code-based, or public-`μ_n` CVQC found. **Slogan:** lattice crystals verify
quantum computation (computational); ours certify classical computation
(information-theoretic) — [GROUNDED] as a labor split, [ANALOGY] as “two crystal
families,” [NO-BRIDGE] as a shared protocol substrate.

## F. Holographic anatomy (cross-cuts quantum) [GROUNDED + VERIFIED bridges]

- **RS codeword = digital hologram** (delocalization = LDE); list decoding = ghost images;
  `Λ_max` = ghost count (`holography_connection.md`).
- **Holographic organs = protection/certifier, not CA** — Eastin–Knill → Cree → Steinberg;
  hologram remembers by symmetry, computes only by breaking it
  (`hologram_memory_or_processor.md`).
- **Shared object with AdS/CFT-as-QEC:** RS/MDS → perfect tensors / AME → HaPPY tiles; we
  live *past* the melting curve (list), they live *within* unique erasure decoding
  (`ads_cft_connection.md`). Ghost≠wedge; RT≠`Λ_max` [NUMEROLOGY fenced].
- **Hamiltonian reading:** certifier tests membership in the low-energy manifold of
  `H(δ)=Σ|S_j(δ)|²`; proximity gap ≅ spectral gap; fold tower = block-spin RG = holographic
  radial coordinate — energy to *test*, not dynamics to *run*
  (`machine_has_a_hamiltonian.md`). C1 = worst-case ground-state degeneracy [OPEN].
- **Alphabet fence:** qubit perfect tensors stop at 6 legs; large-alphabet MDS is the unique
  source of exactly-perfect holography (`heterogeneous_holographic_vs_our_crystals.md`).
- **Black-hole axis = rate:** a narrow protected-vacuum / capacity-for-protection
  framing only, not a new soundness, capacity, or cryptographic capability
  (`black_hole_capability_probe.md`). Melting ≠ horizon; quench is only architecturally
  analogous to scrambling [ANALOGY; NO-BRIDGE].
- **Magic ⟂ `f`:** transversal non-Clifford availability is not predicted by residue degree
  even on `F_{p^f}` / circle (`magic_above_f_probe.md`); defining-set Schur/Minkowski
  structure is the criterion — and **same `(f,|Ū|)` can give opposite CSS-T verdicts**
  (`minkowski_defining_set_magic_probe.md`, `n=15` witness).
- **Title-neighbour fence:** arXiv:2512.00607 is a conditional classical deterministic-
  computation geometry paper, with no quantum resource, verification mechanism, or
  holographic-physics transfer (`arxiv_2512_00607_probe.md`) [NO-BRIDGE].

## G. Live open analogies (sequel-grade)

1. ~~Does `f` govern transversal-T on `μ_n⊂F_p^×`?~~ **CLOSED — vacuous**
   (`f_vs_transversal_T_probe.md`). ~~Dimension above: does `f`/`|Ū|` track magic
   on `F_{p^f}` / circle?~~ **CLOSED — no** (`magic_above_f_probe.md`).
   ~~Same `f` and `|Ū|` ⇒ same CSS-T?~~ **CLOSED — NO** (`minkowski_defining_set_magic_probe.md`):
   exact opposite verdicts at `n=15`, `f=4`, `|Ū|=5` (PASS `C1` vs FAIL `C3`);
   Minkowski geometry of defining sets decides, not residue-degree summaries.
2. ~~Mahadev CVQC on our crystals?~~ **CLOSED** — needs eTCF/trapdoor (LWE concrete);
   public `μ_n` FRI has no such secret (`mahadev_inversion_probe.md`).
3. ~~Constrained quantum-C1 (Diamantane interface + near-`S(ρ)`)?~~ **CLOSED — forced
   ≥2 for exact interface** (`constrained_quantum_c1_probe.md`); named route only via
   average-case/approximate matched syndrome coding (drops exact all-support recovery).
4. ~~DQI/RS soft-decoder → `E_w` forgery?~~ **CLOSED — non-transfer**
   (`dqi_Ew_residual_close.md`); optimization/coset-sampling ≠ sparse fibre/opening.
5. ~~Black-hole rate axis as capability framing~~ **CLOSED — narrow framing only**:
   protected-vacuum / capacity-for-protection vocabulary; no new capability or transfer
   theorem (`black_hole_capability_probe.md`).
6. Split-prover FRI under entanglement — **OPEN HARD / proof gap only**: no published
   entangled-soundness theorem, attack, or repaired FRI construction
   (`entangled_fri_soundness_probe.md`).

**Closed this round (cumulative):** fold ≠ Petz; Mahadev needs eTCF; `f` vacuous
on-domain; magic ⟂ `f` even above; DQI ↛ `E_w` forgery; black-hole = framing only;
constrained quantum-C1 forced ≥2 under exact interface.
