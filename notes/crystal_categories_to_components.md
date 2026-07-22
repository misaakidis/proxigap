# What each crystal category provides for the machine's components

*2026-07-22, orchestrator. Consolidation: maps the crystal TAXONOMY (phases; symmetry
classes C_n/D_n/mixed-radix/forbidden; role-objects) onto the machine COMPONENTS (RAM
terms + commit/certify/verify). Grounded content from G1-G4, the phase doctrine, and the
computation-model notes; dictionary parts tagged.*

## Level 1 — by PHASE (the fundamental division)
- CRYSTAL phase (ordered, low-degree, high-symmetry) PROVIDES: the CODE (Reed-Solomon low-
  degree extension), the TRANSFORM (NTT), cheap ALGEBRA (the ALU's native ops), and
  CERTIFICATION (low-degree => checkable by random sampling). Property contributed: ORDER =
  CHECKABILITY; selection rules => soundness by forbidden channels.
- GLASS phase (amorphous, mixing, high-degree) PROVIDES: the HASH (Poseidon), the COMMIT
  (Merkle binding), the QUENCH (Fiat-Shamir challenges), and CONCEALMENT (zero-knowledge).
  Property: DISORDER = HIDING; the flat spectrum defeats distinguishers.
  [These two are the machine's two working phases; crystalware_v2.]

## Level 2 — by SYMMETRY CLASS (within the crystal phase)
- CYCLIC C_{2^k} (base domain mu_n, centrosymmetric) PROVIDES: the DOMAIN and the
  NTT/transform (multiplicative face => roots of unity); the CLOCK (time = x g); the FOLD
  (norm map). Property: the roots of unity that make the FFT EXIST; centrosymmetry => the
  selection rule => odd-response protection (soundness by nonexistence). [G1, G3, G4]
- DIHEDRAL D_{2^k} (circle / f=2 twist, the extension) PROVIDES: the EXTENSION field /
  CHALLENGE space (soundness amplification, ~k log p bits/query); the birefringent probe
  medium; Circle STARKs as an alternative domain. Property: the MIRROR (conjugation) the
  twist adds to the cyclic class. [circle_ecfft_domains, point_group_placement]
- MIXED-RADIX (cube-triples, non-centrosymmetric) PROVIDES: the RESPONSIVE / piezoelectric
  domains (alternative crystal systems), at the cost of the defect-richer branch. Property:
  response (trades the selection-rule protection for generality). [G1, G2, piezo note]
- "FORBIDDEN" C_{2^k} (the FFT-friendly domain) PROVIDES: the CERTIFIER — the certify
  operation (arithmetization + IOP). Property: the domain carries a 2^k-th root of unity,
  which is what makes the FFT/NTT exist. **[CORRECTED per CORRECTION_only_math_certifies.md]**
  The "order beyond the crystallographic restriction / a component matter cannot supply /
  necessarily informational" gloss (Neumann table Block II) is an ANALOGY, not an
  impossibility: certification is a mathematical operation that runs on ordinary matter like
  any computation (TLS/secure boot/STARKs all certify on commodity silicon). The real
  algebraic fact is v₂(p−1) ≥ k, i.e. 2^k | p−1 (a 2-power-smooth prime) — the multiplicative
  order of a root of unity in F_p, unrelated to the spatial crystallographic restriction on
  Euclidean lattices. The certify is simply the one component we implement informationally
  (an IOP over F_p) rather than with a material response tensor.
  [symmetry_class_computer, point_group_placement]

## Level 3 — by ROLE-OBJECT (the specific crystals as components)
- The DOMAIN crystal mu_n -> provides the evaluation domain / the "address space" of the
  transform.
- The TRACE crystal (AIR temporal lattice / trace crystal on the time axis — **NOT a "time
  crystal"**; that physics term names SSB of time-translation symmetry, the opposite of the
  trace's uniform-rule symmetry; see time_crystal_direction.md, crystal_theory_and_component_mapping.md)
  -> provides the MATERIALIZED execution: memory +
  registers + program counter laid out over time as one certifiable object.
- The EXTENSION crystal F_{p^k} -> provides the verifier's randomness / soundness bits.
- DIAMANTANE (compressor crystal) -> provides MEMORY / COMPRESSION (condensate + syndrome).
- CRYSTALLINE (prover) -> provides the CERTIFY (fold + query over the committed trace).

## The additive/subspace category (the contrast, not used by our machine)
- ADDITIVE / subspace crystals (Binius/BKR, char-2 towers) PROVIDE bit-native operations
  cheaply, but by G2 carry N^Theta(m)-growing defect forms vs our O(1) — the defect-rich
  branch. They serve a DIFFERENT machine (binary-field), included only as the classified
  contrast. [G2 dichotomy]

## The one-paragraph synthesis
Two phases run the machine: the CRYSTAL phase gives order, hence code, transform, algebra,
and certification; the GLASS phase gives disorder, hence hashing, commitment, and
concealment. Within the crystal phase, the CYCLIC class gives the transform and the
protective centrosymmetry, the DIHEDRAL twist gives the extension/challenges, the MIXED-
RADIX class gives responsive (but less protected) alternatives, and the "FORBIDDEN" class is
the certifier — the component we implement informationally (an IOP over F_p) rather than with
a material response tensor, an analogy and not an impossibility (see the corrected bullet
above). The role-objects (domain, trace, extension,
Diamantane, Crystalline) are these categories instantiated as the actual components. Each
category earns its place by the tensor/selection-rule algebra (physics-grade where marked),
and the load-bearing soundness is the crystal phase's low-degree checkability — our theorems.
