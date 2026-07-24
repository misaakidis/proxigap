# HANDOFF — Information Crystals / Proximity Prize work

*2026-07-22 (updated 2026-07-23). Orientation for a parallel agent, a future session, or the
user. Read this first. The discipline of this whole effort: state exactly what is PROVED, what is
MEASURED, what is CONJECTURAL, and what is ANALOGY — and never let the (beautiful) physical framing
masquerade as the contribution.*

> **⭐ FOR C1 CONTINUATION, READ FIRST: `CAMPAIGN_STATE_AND_NEWMATH_INTUITION.md`** — the durable
> distillation of where C1 stands (= Elliott–Halberstam for the Class-C monodromy family; ONE named
> open lemma; the `C=4` moment-wall is now a two-sided theorem; the `w=2` case is d⁴-forced) and,
> crucially, the **new-math intuition** (attack the TRACE not the dimension; it's a PERIOD problem not
> a statistics one; the fixed-κ dodge; believe the self-averaging). That note + FLAGSHIP §6 are the
> C1 spine.

## 1. THE PROJECT AND THE REAL CONTRIBUTION
Context: Ethereum Foundation Proximity Prize; ePrint 2026/680 (worst-case Reed-Solomon list
decoding / MCA / proximity gaps on smooth 2-power domains mu_n subset F_p^x).
THE CONTRIBUTION (honest, narrow — this is the paper):
- New WORST-CASE list-decoding / PROXIMITY-GAP bounds for RS codes on smooth 2-power domains
  mu_n, PAST the Johnson radius (the "melting curve"; Lambda_max = worst-case list size).
- The ARITHMETIC SELF-AVERAGING conjecture (C1) and its evidence.
- Two ARTIFACTS: Diamantane (compressor) and Crystalline (STARK/prover).
EVERYTHING physical/optical/materials/machine/hologram is ANALOGY, DEMONSTRATION, or SEQUEL
material — NOT the contribution. (See notes/what_do_we_contribute.md — the re-anchoring.)

## 2. KEY RESULTS (proved / measured / conjectural)
- Norm rigidity theorem [THM]: each decimation step (fold mu_n->mu_{n/2}) contributes a full
  factor log p; gives char-0 rigidity past Johnson inside the prize box (margins 81-84 bits).
- v=1 law [THM]: mod-p^2 separation at half the threshold.
- Delineation [THM]: the "missing log n" = residue degree f = ord_n(p); f=1 <=> n|p-1 <=>
  complete splitting <=> FFT-friendly (THE ROOT). f is the organizing quantity of the whole
  structure (candidate paper spine — notes/rethink_and_ideas.md #1).
- Degree-stratified cluster theorem [THM]: unconditional MCA / proximity gaps PAST JOHNSON
  for bounded-degree generator lines (incl. FRI folding lines); chain eps_pg<=eps_ca<=eps_mca.
- G1-G4 general crystal theorems (classification / additive-vs-multiplicative dichotomy /
  symmetry group / fold=norm-map RG).
- C1 [CONJECTURE, amended]: over the prime ensemble, quenched = annealed up to poly(n);
  primes interchangeable up to a CLASSIFIED SPARSE family of exceptional primes with bounded
  effect (= "no glass phase").
- **C1 RELOCATED (2026-07-23) — the single biggest status shift.** The FIXED-WORD `Λ_max=Λ₀` at
  the deployed prize box is now a [THM] (frozen strip: deployed `p≈2^200` is above both the
  ~146-bit injectivity threshold and the ~175-bit list constraint; T1 + a Pascal identity). So C1
  is NO LONGER needed for the fixed-word problem at deployment. **C1's sole remaining residual is
  the HIGH-DEGREE LINE SECTOR** of the degree-stratified cluster theorem (T4): `C+⟨f₂⟩` with
  high-degree generator `f₂` has no in-phase RS superset, so rigidity can't reach it. That sector
  is under active attack (workflow, §8). See `notes/FLAGSHIP_PROOF_LEDGER.md` (canonical status of
  T1–T5, C1 + Lean sorry-audit) and `notes/STATUS_convolution_residual_inequality.md`.
- **The Hamiltonian [DERIV, VERIFIED] (2026-07-23).** `Λ_max` = worst-case ground-state degeneracy
  of a circulant Dirichlet-coupled diluted spin chain on `μ_n`; soundness = spectral gap; fold =
  block-spin RG; `f=ord_n(p)` = mode degeneracy. Placed in paper Part I core (`our_hamiltonian.md`,
  `machine_has_a_hamiltonian.md`; magnetism physics fenced to the analogy appendix,
  `magnetism_and_information.md`, `natural_crystal_self_averaging_conjecture.md`).
- **Geometry of C1 + physics verdict [synthesis, 2026-07-23]** — `geometry_of_c1_and_physics_verdict.md`.
  The positive characterization: C1's object = the SUP-NORM of a Frobenius trace function on a
  symplectic-monodromy sheaf over the cyclotomic base `μ_n⊂S¹` (Class A, not Griffiths; height-rarity
  on the circle × sup-norm on the SL₂/USp manifold; the `log n` = the `L²→L^∞` mean→max gap). Plus:
  (i) "no glass" ≠ C1 (condensate `Λ₀` proved vs moving cluster `N̄` open); (ii) the three-part physics
  verdict (believe C1, prove it with arithmetic — SEVEN faces, one wall: moment/RMT/monodromy/spin-
  glass/Harris/Griffiths/SDRG all annealed-bulk, blind to the quenched tail); (iii) the PROVABLE
  export bridge (our monodromy is Altland–Zirnbauer Class C = spin-singlet BdG superconductors;
  Katz–Sarnak gives the shared `USp` bulk law — same in the bulk, different in the tail).
- Exceptional primes {1217,1249,2113,2273,2657} [MEASURED]; resultant discriminator
  (predictive 5/5); disguise ceiling; capacity law (quenched=annealed death, Poisson). The
  mining study: planted-defect fields are effectively impossible + defender wins.

## 3. DELIVERABLES (all on main now)
- rust/ : Diamantane + Crystalline, tested (cargo test passes), BabyBear + Goldilocks; the
  working reference / zkVM-in-miniature. Runs today.
- tex/ : paper prep — paper_v4_prep.md (dossier), the v3 Part-II narrative in
  paper2_crystallic_machine_scoping.md, figures. THE PAPER IS NOT WRITTEN YET (held for the
  user's GO).
- experiments/ : python validators (field search, defect census, SDP probe, optical FFT sim,
  trust metrology, etc.).
- notes/ : the full research corpus (see the map, sec 8).

## 4. CORRECTIONS LEDGER — DO NOT REINTRODUCE THESE OVERCLAIMS
This session retracted many; the retractions ARE part of the honest record:
- "supersolid Diamantane" -> an ANALOGY (rigid+updatable), NOT a material.
- "photorefractive keeps the KV-cache" -> NO; electronic memory does (destructive read etc.).
- "only mathematics certifies / the forbidden C_{2^k} class certifies" -> RETRACTED (a
  spatial-symmetry vs algebraic-order PUN; certify is SOFTWARE that runs on ordinary matter;
  the real fact is v_2(p-1) >= k). notes/CORRECTION_only_math_certifies.md.
- "AIR = time crystal" -> MISNOMER; AIR is a TEMPORAL LATTICE (has time-translation symmetry;
  a time crystal BREAKS it). "time crystal = the engine" also a misnomer (it is a memory/
  clock, not the runner).
- "instant LLM / run zkVM over optics" -> NO; certify != compute; analog != exact.
- "we built a graphene processor / a holographic machine" -> NO; we built a silicon
  certifier + a materials FRAME.
- "recursion regenerates certainty" -> NO; recursion is a SIZE compactor; doubt only
  ACCUMULATES (logarithmically, log2 k bits over k hops). Recursive Fiat-Shamir soundness is
  genuinely OPEN.
- (2026-07-23) the convolution activity `Σ_S C(n/4,(m−|S|)/4) ≤ Λ₀` (translate_cluster_hierarchy
  §2/§4/§5) is FALSE: it over-counts (condensate can't reoccupy the seed's cosets). Correct
  activity `C(n/4−τ(S),·)`; the true fibre decomposition is now a [THM]. See STATUS note.
- (2026-07-23) the "t is load-bearing beyond the size-floor" injection headline was REFUTED by its
  own verifier (artifact of an impossible coset-floor `s/4` vs the honest `⌈s/3⌉`).

## 5. EXACT CROSS-FIELD BRIDGES (real, citable — the honest yield of the exploration)
- CRYSTALS-Kyber/Dilithium rings ARE our cyclotomic lattices; Kyber's incomplete NTT = our
  residue-degree f=2. [VERIFIED]
- AME/MDS/RS: our RS/MDS codes CONSTRUCT the perfect tensors (AME states) that build
  holographic (HaPPY) codes -> "our codes ARE perfect tensors". [VERIFIED, promotable]
- Circle STARKs = f=2 twisted crystal (conjugation); ECFFT = isogeny-chain, sequel.
- Melting curve <-> code BIRTHDAY BOUND (grounded rhyme; sharpness via the proximity gap).

## 6. THE PAPER (decisions vs pending)
- Title: "Information Crystals" locked; second half "Crystallic Machines" (my rec) vs
  "Holographic Machines" (user leaning; coherent because holograms live in crystals) —
  USER DECIDES. Holography has founding pedigree (BFLS "holographic proofs" = original name
  for PCPs) -> put it in the intro regardless.
- ONE merged paper. Part I = the crystals/math (construction -> classification -> melting
  curve -> disorder -> proximity gaps -> self-averaging). Part II = the machine, narrative
  v3 (Turing/von-Neumann register: QUESTION -> examiner abstracted -> ORGAN ANATOMY (EDVAC +
  two new organs: the vitreous/glass + the certifying organ) -> theorems -> composition ->
  limits/use).
- HELD: nothing is written until the user's GO. The paper agent has the dossier.
- SCOPE to lock: paper = math + exact bridges + tagged analogy ledger (Appendix B); SEQUEL =
  the crystallic machine / "materials science of information" (Neumann table, optics, the
  whole physics frame).

## 7. OPEN DIRECTIONS (ranked, notes/rethink_and_ideas.md)
1. Elevate f = ord_n(p) to the organizing quantity (free, ours, grounded).
2. Verified APPROXIMATE computation (compute-certify hybrid): certify an analog/optical
   matmul-to-tolerance with an exact F_p proof of the quantization. The one genuine open
   synthesis that is ours.
3. Exceptional-prime SETUP-INSPECTION as a deployable protocol (provenance+ceiling+
   discriminator).
Lower: perfect-tensor re-derivation of proximity gaps; birthday-bound-sharpness framing;
Neumann-table-for-computing (Nye x Beyond-Silicon composition — Appendix grade, well-posed
ONLY for transducer functions, ill-posed for compute/certify; beyond_silicon note).

## 8. PARKED / IN FLIGHT
- Measurements PARKED (environment-limited, non-blocking, cited as "in progress"):
  <SDP-3> (level-3 character SDP; experiments/run3fast.py + sos6_character_sdp.py) and
  <P(12)> (m=12 defect edge; experiments/defect_edge_m12.py). Run in a STABLE long-running
  env; both resume from incremental JSON. Container here restarts every ~1-2h and kills them
  before first checkpoint.
- IN FLIGHT (2026-07-23): the HIGH-DEGREE LINE SECTOR attack (workflow) — four angles (algebraic
  RS-locator packing; Lemma A2 small-e₂ gas; FRI descent + large-e₂=near-codeword reduction;
  counterexample hunt), adversarially verified. This is the sole remaining C1 residual (§2); the
  deployable FRI/large-e₂ case may close, the small-e₂ generic case is C1 proper. FOLD verified
  results into main + FLAGSHIP_PROOF_LEDGER when it lands.
- Prior: the "insightful-directions" and proof-campaign rounds have landed; the convolution-residual
  workflow landed the retraction + sharpened reduction (§4, STATUS note).

## 9. GIT & WORKFLOW
- MAIN is now the working branch (merged all 182+ session commits). Commit on main;
  pull-before-push (a parallel agent + background workflow agents also touch the repo).
- Old feature branch claude/autonomous-research-brainstorm-6uyjyw = background-agent staging;
  merge its commits into main as they arrive.
- Committer: noreply@anthropic.com. NEVER force-push main.

## 10. NOTES MAP (where to find what)
- Re-anchoring/scope: what_do_we_contribute.md, rethink_and_ideas.md, paper2_crystallic_
  machine_scoping.md, paper_v4_prep.md.
- Core math: FLAGSHIP_PROOF_LEDGER.md (START HERE — canonical T1–T5/C1 status + Lean audit),
  audit_norm_per_rung_PROMOTED.md, incomplete_splitting_delineation.md,
  cluster_count_covered_cells_degree_stratified.md, prize_claim_envelopes_in_phase.md,
  general_crystal_theorems_G1-G4.md, glass_reading_of_self_averaging.md,
  STATUS_convolution_residual_inequality.md, our_hamiltonian.md.
- Conjecture/evidence: pte_bridge_and_pure_products.md, pte_discriminator_predictive_tests.md,
  gas_death_capacity_law.md, adversarial_parameter_mining.md.
- Exact bridges: pq_crystals_connections.md, ads_cft_connection.md, tensor_framing.md,
  circle_ecfft_domains.md.
- Corrections: CORRECTION_only_math_certifies.md (+ the ledger in sec 4 above).
- Analogy ledger / machine / optics (SEQUEL): symmetry_class_computer.md, machine_design.md,
  holography_connection.md, shor_in_crystal_form.md, crystallic_computation_model.md,
  computing_over_the_field.md, beyond_silicon_and_the_algebraic_formula.md, and the many
  crystal_* / *_crystal.md notes.
- Terminology authority: paper_terminology_policy.md (Amendments 1-6; canon terms; "rung"
  is RETIRED -> decimation step / layer / round).
