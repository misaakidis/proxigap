# The AC inverter and the helium-4 crystal

*2026-07-22, orchestrator. Dialogue capture, continuing machine_fluids_and_water.md;
Appendix B candidates. Closes the loop on the user's earlier supersolid-helium prompt.
Grounding tags per the admissibility rule.*

## AC inverter = the NTT (DC ⇄ AC), and the whole signal-processing floor under §9.1

- Coefficient form = DC (static, stored); evaluation on μ_n = AC (the characters x↦x^k ARE
  the pure tones of the finite field; μ_n is the phasor circle). The NTT butterfly is the
  inverter, switching representations; two-adicity = the bank of available harmonics
  (octaves 2^k); Montgomery entry/exit = the DC link. [Grounded: definitional.]
- The decimation step is sample-rate halving, so FOLDING IS ALIASING: the folding fibres
  are precisely the alias classes under decimation. "The bad list = the classified folding
  fibres" reads in DSP as "the aliases are enumerated." Canon consistency: our own term
  "decimation" imports this for free. [Grounded: exact correspondence.]
- Diamantane IS Prony's method (1795): a w-sparse M is a sum of w tones; the 2w syndromes
  are 2w samples; Berlekamp-Massey = Prony recovery; the melting curve at 2w is the
  algebraic Nyquist rate for sparsity. Citable lineage: Prony → BM → compressed sensing's
  2w bound. [Grounded: the implementation literally does this.]

## Helium-4 = the quantum crystal; Diamantane is a supersolid

- He-4 refuses to crystallize at any T without ~25 atm of pressure: zero-point motion
  keeps it liquid. Informational reading: some order exists only under external pressure
  (constraints); and even the perfect condensate retains zero-point cost — a floor that
  cooling cannot remove (candidate reading of the O(log n)/opacity floor). [HEURISTIC]
- Superfluidity = flow without friction = linear/homomorphic update flow (O(log n)
  insert/delete through the syndrome, no re-encode). [Grounded: linearity, rust-measured.]
- SUPERSOLID = crystalline order AND superflow coexisting. This is Diamantane's defining
  combination: rigid (committed, verifiable syndrome lattice) AND flowing (frictionless
  linear updates). Ordinary compressors are liquid (flow, no rigidity); hash/Merkle
  commitments are classical crystals (rigid, no flow — updates recompute). Diamantane
  occupies the supersolid corner. Sharper: the He-4 supersolid mechanism is a VACANCY
  CONDENSATE — defects themselves condense and flow through the rigid lattice; a Diamantane
  update is exactly a mobile vacancy/interstitial moving through the syndrome at O(log n).
  [Mechanism mapping HEURISTIC; the rigid+flowing combination itself is grounded.]
- Quantum melting: He-4 warns that quantum fluctuation alone can melt classical order.
  Our split survives it correctly: the hash shell takes the Grover discount (partial
  quantum softening); the arithmetic core is a counting fact — the crystal that cannot
  quantum-melt. [Grounded: pq_security_lens.md.]
- Vocabulary note: "condensate" (canon, Amendment 4) aligns with the Bose-condensed
  fraction; He-4 is the bosonic case — no exclusion obstruction to total condensation,
  matching the condensate's O(1) index.

## Addendum: the air-conditioning inverter (the intended reading)

A fixed-speed air conditioner is bang-bang: the compressor runs at full power or not at
all, over-cooling and restarting against a varying heat load, paying start/stop losses and
temperature ripple. An inverter drive modulates compressor frequency continuously to MATCH
the load.

Transfer, on top of the refrigerant entry (challenges pump out adversarial entropy):
- Classic FRI is the fixed-speed unit: one rate, one challenge regime, uniform query
  discipline regardless of how the per-round heat load varies down the tower — deep rounds
  are over-cooled.
- The inverter is per-round load matching: re-tune rate/arity/security allocation each
  decimation round to the actual residual error. This is not hypothetical — STIR ("Shift
  To Improve Rate") and WHIR do exactly this, re-adjusting rate per round for their
  query savings. STIR/WHIR are inverter air conditioners; the analogy classifies existing
  systems rather than inventing one. [Grounded: STIR/WHIR at source via field_staircase
  note's literature check.]
- Start/stop losses = per-proof setup overhead; recursion/amortization = continuous
  operation. [HEURISTIC]
- Design question the reading poses for Crystalline [OPEN]: the tower's per-layer heat
  load is computable from the norm rigidity accounting — a load-matched (inverter) query
  and grinding-insulation schedule per layer, replacing the uniform worst-case schedule.

## CORRECTION (2026-07-22, user-caught): "supersolid Diamantane" is an analogy, not a material

The user correctly challenged "supersolid Diamantane." Disentangling three collided things:
1. DIAMANTANE (our compressor): a mathematical/software object (rust/). Real as math.
2. Diamantane the MOLECULE: a real diamondoid (C14H20), a rigid diamond-lattice fragment.
   It is NOT a supersolid — just a stiff molecule, no superflow.
3. SUPERSOLID: a physical phase (diagonal crystal order + off-diagonal superfluid order).
   HONEST PHYSICS STATUS: confirmed only in ultracold DIPOLAR quantum gases (dysprosium/
   erbium, 2019, Nature — Tanzi/Böttcher/Chomaz). NOT established in helium-4: the
   Kim-Chan 2004 torsional-oscillator claim was reinterpreted as defect plasticity and
   effectively retracted (~2012). No diamondoid is a supersolid.

THEREFORE, corrections to this note's earlier text:
- "Diamantane IS a supersolid" OVERSTATED. Correct claim: our compressor has a MATHEMATICAL
  property — rigid commitment (the syndrome lattice) + cheap O(log n) incremental update —
  that is ANALOGOUS to the supersolid ideal (order coexisting with flow). The property is
  GROUNDED (rust-measured update cost); the physics label is an ANALOGY, tag [ANALOGY],
  and must not read as a material claim.
- The "vacancy condensate" mechanism I invoked is the CONTESTED helium-4 story, not
  settled physics — demote to [HEURISTIC, contested] or drop; if a physical exemplar is
  wanted, cite the 2019 dipolar-gas supersolids, not helium-4.
- Paper impact: the §9.1 characterization of Diamantane must say "supersolid-LIKE
  (rigid + incrementally updatable)" as an explicit analogy, or drop the word. The
  grounded content is linearity/robustness/composability; "supersolid" is decoration.
Lesson logged: a vivid physics NAME invited a material claim the math never made. The
admissibility rule applies to names, not just sentences.
