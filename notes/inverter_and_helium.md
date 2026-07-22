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
