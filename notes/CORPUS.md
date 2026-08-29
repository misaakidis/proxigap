# CORPUS — domain and research reading map

Index of notes, primers, verification code, and Lean modules for understanding the Proximity Prize arithmetic program (smooth-domain RS, \(\mu_s\), two-fluid / REM transfer, STARK-prime admissibility).

**Start here if new:** [program_frame_680_G.md](program_frame_680_G.md) → [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md) → [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) → [primer_monodromy_mellin_V.md](primer_monodromy_mellin_V.md) → [core_problem_gram.md](core_problem_gram.md) → [theorem_G_tame.md](theorem_G_tame.md) → [boneh_to_gram.md](boneh_to_gram.md) → [proximity_prize_report.md](proximity_prize_report.md).  
**One-page frame (680 / FRI / (G) / physics honesty):** [program_frame_680_G.md](program_frame_680_G.md).  
**MCA→\(N_t\) approach (680 language):** [primer_approach_680.md](primer_approach_680.md).  
**(V) / Track A vocabulary:** [primer_monodromy_mellin_V.md](primer_monodromy_mellin_V.md).  
**(G) [THM]:** [core_problem_gram.md](core_problem_gram.md) · [theorem_G_tame.md](theorem_G_tame.md).  
**B2 / A3 attack:** [live_routes_B2.md](live_routes_B2.md) · [prove_B2_assemble.md](prove_B2_assemble.md) · [prove_A3_pert.md](prove_A3_pert.md).  
**Next after (G):** [live_routes_B2.md](live_routes_B2.md) — character-sum \(J_3(\mu_s)\), joint Larsen, poly-slack schema.  
**Coset / MDS / geometry primer + Track B:** [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md).  
**\(N_t\) attack plan:** [Nt_attack.md](Nt_attack.md).  
**Physics transfer (honesty):** [lit_crypto_physics_transfer.md](lit_crypto_physics_transfer.md) — solid for \(\mu_s\) bookkeeping; not a proof of (G) or MCA.

---

## 1. Primers (build intuition)

| File | Role |
|---|---|
| [primer_approach_680.md](primer_approach_680.md) | MCA → \(N_t\) in ABF 680 language; conjecture packaging |
| [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md) | Coset/MDS geometry of \(N_t\), open kernel, Track B FRI weakening |
| [Nt_attack.md](Nt_attack.md) | Operative Track A/B attack plan after the primers |
| [first_principles_accidental_energy.md](first_principles_accidental_energy.md) | Step-by-step derivation: \(E^+\) identity (Lean spine) → two-fluid → average \(O(s^{m+1}/p)\) vs sharp \(s^m/p\) |
| [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) | Physics/math toolkit from first principles: probability → REM → two-fluid → cyclotomic bridge |
| [core_problem_gram.md](core_problem_gram.md) | **(G) [THM]** — Gram of twist tensors \(T_J\) near-orthonormal, uniform in \(d\) |
| [boneh_to_gram.md](boneh_to_gram.md) | **Boneh ↔ (G)** — prize MCA/list ← Vinogradov ← (V) ← (G); lemma IDs B0–B6; next = A3/B4 |
| [target_B4_vinogradov_w2.md](target_B4_vinogradov_w2.md) | Target lemma B4 — \(w=2\) Vinogradov / \(R_k=D_k+N_k\) under (G)+A3; empirics |
| [target_A3_propagation.md](target_A3_propagation.md) | Target A3/B3 — propagate seed \(k=3\) to all \(k\) (mono or pert) |
| [target_B5_gapB.md](target_B5_gapB.md) | Target B5 / Gap B — Vinogradov ⇒ \(\lvert\Lambda\rvert\) or \(N_t\) |
| [program_frame_680_G.md](program_frame_680_G.md) | **One-page frame** — 680/FRI goal, (G) status, physics-transfer honesty |
| [theorem_G_tame.md](theorem_G_tame.md) | **Theorem (G)** — uniform in \(d\); selection rule → Katz on smooth quadric |
| [prove_A3_pert.md](prove_A3_pert.md) | **B2/A3** — B2_weak [THM]; A3-pert reduction |
| [prove_B2_assemble.md](prove_B2_assemble.md) | **B2_assemble** — NP identity; coset support; Door A refuted |
| [live_routes_B2.md](live_routes_B2.md) | **Live routes** — regime map; MM/JL/poly-slack; \(E_\times\) honesty |
| [prove_G_matching_variety.md](prove_G_matching_variety.md) | Matching expansion [THM]; reduction apparatus |
| [prove_G_purity.md](prove_G_purity.md) | Transversality / tame Euler scaffolding for G_tame |
| [M4_betti_stability.md](M4_betti_stability.md) | Stratification; \(p^3\) iff paired; empirics |
| [primer_monodromy_mellin_V.md](primer_monodromy_mellin_V.md) | **(V) vocabulary** — monodromy, Frobenius, Mellin/\(g\cdot g\), \(C3_J(k)\), convolution thm, Tannakian orthogonality |
| [tannakian_assembly_identify.md](tannakian_assembly_identify.md) | Name \(\mathcal G_J=F_{j_1}\otimes F_{j_2}\otimes F_{j_3}\); free vs not-free (I1–I5); I3 probe |
| [lit_crypto_physics_transfer.md](lit_crypto_physics_transfer.md) | Crypto/coding papers using physics transfer (REM/spin-glass) vs FRI lineage — intersection [NOT FOUND] |
| [minimal_reading_list.md](minimal_reading_list.md) | Annotated external bibliography (Derrida, BCMN, Bovier–Kurkova, Lam–Leung, ABF/BCHKS/KKH, …) |

---

## 2. Research state (claims and lab record)

| File | Role |
|---|---|
| [prize_face_hamming_agreements.md](prize_face_hamming_agreements.md) | **Prize-face briefing** — formal \(\lvert\Lambda\rvert\) / MCA statement, reduction tree to μ_s / A.5.3\*\*, missing links, attack lemmas PF.1–PF.6 |
| [core_object.md](core_object.md) | **Canonical object statement** (post-review): max-fiber problem for truncated symmetric maps on μ_{2^v}-subsets; polarity map (spread vs fiber); corrected citations |
| [s_census_pricing.md](s_census_pricing.md) | **S-sector pricing**; live-pair \(p^{-2}\) FAIL → fiber-codim split \(N_1{=}96\), \(N_2{=}4384\) [FACT-C] |
| [audit_rsmca_unsafe.md](audit_rsmca_unsafe.md) | Partial audit of rs-mca unsafe staircase: collision-pricing layer PASS (margins reproduced ±5 bits); conversion layer still pending |
| [rung_theorem.md](rung_theorem.md) | **Rung Theorem** [THEOREM] — two-word descent identity, proof, E-type lemma, enumerator scope (\(m\le5\)), Lean sketch |
| [merge_lemma_CA_line.md](merge_lemma_CA_line.md) | Merge Lemma CA/line variants [DERIV] — pencil per slope; evenness of both words; Paper C ledger separation |
| [descent_rung_packet_experimental.md](descent_rung_packet_experimental.md) | Experimental descent-rung Curve packet (`descent-rung-curve-v0`); worked (64→32); not rs-mca authority |
| [descent_certificate_roadmap.md](descent_certificate_roadmap.md) | **Operative roadmap** — Descent Certificate path to the adjacent staircase; rung theorem RS_n → RS_{n/2} ⊕ Curve_{n/2} |
| [DIRECTION.md](DIRECTION.md) | **Session direction** — almost-all-\(f\) north star (post T1–T5); kill criteria (2026-07-18) |
| [proximity_prize_report.md](proximity_prize_report.md) | **Corrected claims only** — current state, two-fluid law, open problems, file map |
| [submission_stark_prime_admissibility.md](submission_stark_prime_admissibility.md) | **Submission draft** — empirical admissibility, §A theorems + A.5 / A.5.2 / Lemma A.5.2\* / §A.5.3 pair-vanishing / Bass-box gap + S1 obstruction |
| [multiplace_obstruction.md](multiplace_obstruction.md) | S1/S2/S3 obstruction report for Lemma A.5.3.9 (\(\|\lambda\|_2\) / Bass \(\|c\|_\infty\)) |
| [archimedean_cancellation.md](archimedean_cancellation.md) | Archimedean \(\|\lambda(u)\|_2\) mid-flight: polylog target **obstructed** (Bass columns \(\Theta(\sqrt{s})\)) |
| [lit_verify_A536_deep_research.md](lit_verify_A536_deep_research.md) | Lit verify Q1–Q7 for Thm A.5.3.6 (MRSS range, TZ 12/5, averaged energy absence, gcd/torsion citations) |
| [lit_verify_dyadic_object.md](lit_verify_dyadic_object.md) | Lit verify Q1–Q6 + R1–R4 for dyadic-tree census / two-word rung: no FRI census identity; MZ Pell does not transfer; FACT-C reruns |
| [linkA_quenched_transfer.md](linkA_quenched_transfer.md) | **Link A working note** — quenched transfer; Mixed/Quarter LA; stratification; Cond recursion; T1 precise + Lean sketch |
| [lit_verify_resonance_privacy.md](lit_verify_resonance_privacy.md) | Lit verify Q1–Q6: Bass/Ennola, house≤4 gap, Weber \(h^+\), BCZ privacy mirror, 2-param Zsigmondy absence |
| [literature.md](literature.md) | **Citation neighborhood** — reverse-cite map of BCIKS/CS/KKH/ABF hubs; ranked by Proxigap interest; graph gap [NOT FOUND] |
| [ethereum_fri_pcs.md](ethereum_fri_pcs.md) | **Ethereum ↔ Proxigap** — FRI/RS prover PCS only; design knobs |
| [cluster_count_Nt.md](cluster_count_Nt.md) | Lit sweep Q1–Q5: cluster count \(N_t\) / RS+one-row coset weights; [BREAKS]/[NOT FOUND] |
| [lit_sweep3_mixed_coset_subset.md](lit_sweep3_mixed_coset_subset.md) | Lit sweep #3: mixed ensembles (B8), coset-leader normalization (B10), subset-restricted RS (persistent sector); Q3 synthesis = new open problem |
| [lit_sweep4_restricted_list_Z.md](lit_sweep4_restricted_list_Z.md) | Lit sweep #4: lists on agreement set \(S\subset\mu_n\) beyond Johnson; Q1–Q4 + fiber-free attack (680 vocab; worst-case residue vs B8/reserve) |
| [lit_sweep5_list_interior_maxfiber.md](lit_sweep5_list_interior_maxfiber.md) | Lit sweep #5: **list** grand challenge — \(\Lambda_{\max}\le\mathrm{poly}\cdot A\) in open interior reserve band (\(E_w\) form); independent of MCA |
| [lit_sweep6_structure_remainder_methods.md](lit_sweep6_structure_remainder_methods.md) | Lit sweep #6: **methods** — √q-free structure-plus-remainder techniques for gas/residual fiber bounds (not the RS object) |
| [lit_sweep7_energy_powersum_kernel.md](lit_sweep7_energy_powersum_kernel.md) | Lit sweep #7: **converged kernel** — higher-order energies & joint power-sum equidistribution on \(\mu_s\); quantity-dependent √q |
| [lit_sweep8_X0_joint_vanishing.md](lit_sweep8_X0_joint_vanishing.md) | Lit sweep #8: \(X_0\) / max fiber of joint power sums on \(\mu_s\), \(s\sim\sqrt{p}\), \(w\ge 2\) — ranked theorems |
| [lit_sweep9_Dickson_fibers_subgroup.md](lit_sweep9_Dickson_fibers_subgroup.md) | Lit sweep #9: Dickson value sets / fibers on \(\mu_s\), \(s\sim\sqrt{p}\); multivariate target [NOT FOUND] |
| [lit_sweep10_Littlewood_Offord_signlayer.md](lit_sweep10_Littlewood_Offord_signlayer.md) | Lit sweep #10: Erdős–LO anticoncentration over \(\mathbb F_p\) for signed sums on \(\mu_s\); sign condensate; joint fold decorrelation [NOT FOUND]s |
| [lit_sweep11_condensate_joint_LO.md](lit_sweep11_condensate_joint_LO.md) | Lit sweep #11: (A) count inverse-LO condensates in \(\mu_s\); (B) joint sign+fold anticoncentration — both poly-count / joint annealed [NOT FOUND] |
| [lit_sweep12_Stepanov_E_collision.md](lit_sweep12_Stepanov_E_collision.md) | Lit sweep #12: Stepanov/subgroup-curve tools for \(E(A)\) collision count + claim validation (a)–(f) |
| [lit_sweep13_growing_w_monodromy_V.md](lit_sweep13_growing_w_monodromy_V.md) | Lit sweep #13: proving (V) — growing-\(w\) monodromy / subgroup Vinogradov / CLT; 2025–2026 pass |
| [lit_sweep14_diagonal_lacunary_Jacobi.md](lit_sweep14_diagonal_lacunary_Jacobi.md) | Lit sweep #14: diagonal / lacunary / Jacobi faces of \(M_k\) (AP exponents; Stickelberger; HD; char-0 Vinogradov; conditional FRI) |
| [lit_sweep15_assembly_hypergeometric_Mellin.md](lit_sweep15_assembly_hypergeometric_Mellin.md) | Lit sweep #15: assembly near-orthogonality — FF hypergeometric / Katz Mellin / Gauss angles / Salié / Weil II / 2026 ePrints |
| [fold_moment_recursion.md](fold_moment_recursion.md) | **Direction (b), 13 rounds** — moment-level fold recursion for \(w\)-growth. Split exact; \(S_{\max}=\binom{2\kappa}{\kappa}\) ⇒ no pointwise proof; Newton triviality (\(w\ge\kappa\Rightarrow R=D\)); reduction of (b) to one one-sided bound on \(\delta_N\); completion + moment identities. Retractions logged in §16 |
| [lit_sweep16_CE_FKM_largesieve.md](lit_sweep16_CE_FKM_largesieve.md) | Lit sweep #16 (6 strands): coset \(\sum F(J;J')\) — C&E / FKM / GKR / order-\(d\) LS / mixing / July-2026 ePrint; verdict = FKM+GKR |
| [lit_sweep17_two_condition_Stepanov.md](lit_sweep17_two_condition_Stepanov.md) | Lit sweep #17: 2-condition Stepanov / \(\mu_s\) intersections — HBK \(s^{2/3}\), multi-shift, large-\(d\) residues, Stepanov-on-average; verdict = pencil-averaged Stepanov |
| [lit_sweep18_conditioned_R_k.md](lit_sweep18_conditioned_R_k.md) | Lit sweep #18: conditioned signed energy \(R_k\) of square-root atoms under \(\sum c=\sum c'\) — averaged LO / KSSZ roots / post-2024; lemma **[NOT FOUND]** |
| [lit_sweep19_cross_domain_R3_moment.md](lit_sweep19_cross_domain_R3_moment.md) | Lit sweep #19: cross-domain (Salié / folded-RS / dual-BCH / incidence / FRI / LO) for Target-E \(R_3\); no beat of \(s^{11/3}\) |
| [lit_sweep20_pointwise_FF_circle_annulus.md](lit_sweep20_pointwise_FF_circle_annulus.md) | Lit sweep #20: pointwise wall \(E^+(f(H))\) / conic–grid; FF critical-range model; circle STARKs CA; annulus \(E_3\) (partially refute “uncovered”) |
| [fetch_OSV_Shkredov_2003.md](fetch_OSV_Shkredov_2003.md) | Verbatim fetch: OSV Thm 1.1 (\(\eta_2=1/54\) at \(\sqrt p\)); arXiv:2003.06165 (not Kerr; \(H^{1-31/2880+o(1)}\)); Shkredov Prop 18 \(E_3\) asymptotic |
| [lit_sweep21_signed_largesieve.md](lit_sweep21_signed_largesieve.md) | Lit sweep #21: signed / non-positive LS & twisted energies \(E^\lambda\); \(E(\Gamma)-8E(\Gamma^2)\) — all **[NOT FOUND]**; confirms ⅛-rung sign-blindness |
| [lit_sweep22_joint_PQ.md](lit_sweep22_joint_PQ.md) | Lit sweep #22: joint \((P,Q)\) incomplete quadratic sums & twists — Mellin joint FOUND full-field; incomplete/6th-Gaussian/Salié-joint/⅛/mixed moments all **[NOT FOUND]** |
| [lit_sweep23_Laurent_GCD.md](lit_sweep23_Laurent_GCD.md) | Lit sweep #23: effective Laurent / torsion mod \(p\) / GCD — Aliev–Smyth FOUND; MM-mod-\(p\) count **[NOT FOUND]**; Levin FOUND; Silverman FF char-\(p\) GCD obstruction |
| [lit_sweep24_VMVT_Hua_EC_decoupling.md](lit_sweep24_VMVT_Hua_EC_decoupling.md) | Lit sweep #24: Hua/VMVT on subgroups; EC along \(\mu_{2^v}\); \(\ell^2\)-decoupling→\(\mathbb F_p\) — MM partial FOUND; subgroup Hua / tower-EC / FF BD-decoupling all **[NOT FOUND]** |
| [lit_sweep25_Sinnott_Weber_BakerYu.md](lit_sweep25_Sinnott_Weber_BakerYu.md) | Lit sweep #25: Sinnott/FW \(\mu=0\); splitting-boundary vals; Weber \(h^+\); \(p\)-adic Baker–Yu — Sinnott→divisibility-count & avg Baker–Yu **[NOT FOUND]** |
| [lit_sweep26_self_averaging.md](lit_sweep26_self_averaging.md) | Lit sweep #26: (arithmetic) self-averaging — physics FOUND; phrase **[NOT FOUND]**; ANT analogues (BV/variance) FOUND as shape; direct transfer blocked |
| [lit_sweep27_conjectures_imply_R3.md](lit_sweep27_conjectures_imply_R3.md) | Lit sweep #27: do GRH/EH/Lindelöf/SP/energy/MM/Katz/Cramér imply \(R_3\ll n^3\)? — **None do**; energy insufficient; mod-\(p\) GCD & growing Deligne **[NOT FOUND]** |
| [lit_sweep28_BCH_ternary_near_min_weight.md](lit_sweep28_BCH_ternary_near_min_weight.md) | Lit sweep #28: ternary near-min-weight of **split** \(p\)-ary BCH (\(n\mid p-1\), \(\delta=\gamma n\)) — classical/KL/Ding miss regime; poly(\(n\)) gas bound **[NOT FOUND]** |
| [lit_sweep29_Costas_sporadic_algebraic.md](lit_sweep29_Costas_sporadic_algebraic.md) | Lit sweep #29: Costas sporadics vs Welch/LG — extinction **conjectured** (not proved); zero sporadics at \(n=28,29\); poly bound / symmetry⇒algebraic **[NOT FOUND]**; Welch \(=\) \(\mathbb F_p^\times\) exp map, count \(2(p-1)\varphi(p-1)\) |
| [lit_sweep30_external_search_A_E.md](lit_sweep30_external_search_A_E.md) | Lit sweep #30: EXTERNAL_SEARCH_PROMPT Targets A–E — higher-dim `#(V∩H^r)` **[NOT FOUND]**; MV `P(0,0)` only partially relaxed; RS lossless impossibility only for natural GUV construction; moment-curve/`w=Θ(n)` & split-BCH intermediate cosets **[NOT FOUND]** |
| [lit_sweep31_unit_eq_subspace_RS_condenser.md](lit_sweep31_unit_eq_subspace_RS_condenser.md) | Lit sweep #31: char-p unit eq / Subspace-mod-p / RS lossless — Voloch–Koymans 2-term FOUND (split case exceptional); Evertse torsion exp in `k²`; Subspace analogue **[NOT FOUND]**; RS impossibility only GUV 6.9; KSV `P^♯`=lowest homogeneous (arXiv:2005.05315 confirmed) |
| [lit_sweep32_toric_MM_vanishing_modp_bridge.md](lit_sweep32_toric_MM_vanishing_modp_bridge.md) | Lit sweep #32: quantitative toric MM (poly(`n`) at `r=Θ(n)` **[NOT FOUND]**); vanishing sums mod `p` weights FOUND / counting **[NOT FOUND]**; DM→automaton decidability not counts; RS↔MM bridge **[NOT FOUND]**; Kalev = derivatives not PV/squaring |
| [lit_sweep33_PHYSICS_SEARCH_PROMPT.md](lit_sweep33_PHYSICS_SEARCH_PROMPT.md) | Lit sweep #33: PHYSICS_SEARCH_PROMPT — ice/dimer exact counts local-only; global Fourier **[NOT FOUND]**; subextensive entropy FOUND (CLS/`N^{2/3}`) but local packing; config-vs-random QMC **[NOT FOUND]** |
| [PHYSICS_SEARCH_PROMPT.md](PHYSICS_SEARCH_PROMPT.md) | Physics-literature agent prompt (constrained lattice counting); executed as sweep #33 |
| [lit_sweep34_code_CFT_padic_holography_latticeVOA_modp.md](lit_sweep34_code_CFT_padic_holography_latticeVOA_modp.md) | Lit sweep #34: does a "universe" over our domain exist already? — code→CFT dictionaries FOUND (Yahagi 2022 + active 2022–2026 field) but via Construction-A lattice lift, not our route; p-adic AdS/CFT on the Bruhat–Tits tree FOUND with a Reed–Solomon/`P^1(F_q)` touchpoint (unverified at full strength); lattice VOA mod `p` FOUND (Dong–Griess); our exact power-sum/Fourier construction **[NOT FOUND]** anywhere |
| [lit_sweep35_padic_oscillator_vacuum_and_domain_SL2_metaplectic.md](lit_sweep35_padic_oscillator_vacuum_and_domain_SL2_metaplectic.md) | Lit sweep #35: real p-adic oscillator vacuum (Vladimirov–Volovich 1989, read directly) is a constant-modulus quadratic character, not a ball indicator — corrects an earlier guess, our object still does not match it, now for the right reason; ladder-kernel double spike DERIVED from a discrete double-well recursion, overlap → 1.000000; domain's own `S,T` satisfy the metaplectic `SL2(Z)` braid relations **exactly** (checked, not projective-up-to-unknown-phase) once Gauss-sum-phase-corrected |
| [EXTERNAL_SEARCH_PROMPT.md](EXTERNAL_SEARCH_PROMPT.md) | Self-contained external-agent prompt (Targets A–E); executed as sweep #30 |
| [rank2_cone_vanishing.md](rank2_cone_vanishing.md) | Evans–Greene linearization REFUTED; cone vanishing \(\Rightarrow\) exact \(R_\circ=-g(\rho)^2 g(\eta)\) for \(p\equiv5\pmod8\) |
| [a2_door_digit_weights.md](a2_door_digit_weights.md) | A2 door: digit-sum shortcut **REFUTED**; residual = geometry of \(\mathcal G_J\) |
| [jacobi_kernel_w2.md](jacobi_kernel_w2.md) | Mellin kernel \(M_j=g(\rho^j\chi^2)g(\overline\chi)\) — kernel layer of A2′ |
| [moment_assembly_w2.md](moment_assembly_w2.md) | Assembly layer — \(C3_J\) convolutions; (V) ⇔ near-orthogonality |
| [first_class_theorem.md](first_class_theorem.md) | First proved non-paired class: \(d=4\), \((0,0,0)\) vs \((0,2,2)\) |
| [inspiration_cross_domain.md](inspiration_cross_domain.md) | Cross-domain analogues for \(N_t\) + persistent sector (sparse zeros, Levenshtein, spiked models) |
| [primer_approach_680.md](primer_approach_680.md) | **Textbook primer** — 680 language from RS/MCA to \(N_t\) reduction (self-contained) |
| [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md) | Coset/MDS geometry of \(N_t\), B21–B22, open kernel, Track B |
| [Nt_attack.md](Nt_attack.md) | **Operative attack** — Track A coset lemmas A1–A3; Track B FRI B1–B3; kill/success criteria |
| [proximity_prize_session_archive.md](proximity_prize_session_archive.md) | Append-only lab notebook (derivations, retractions, chronology) |
| [proximity_prize_note.md](proximity_prize_note.md) | Earlier compact note (partially superseded by report) |
| [rs-list-decoding-smooth-domains-notes.md](rs-list-decoding-smooth-domains-notes.md) | Broader RS / smooth-domain list-decoding notes |
| [subset-sum-law.md](subset-sum-law.md) | Subset-sum / onset heuristics |

---

## Tools (CAS / formalization)

| Tooling | Role |
|---|---|
| [NIX.md](NIX.md) — `nix develop` | Sage + PARI/GP (`gp`) + Python empiric shell |
| Wolfram MCP | Interactive symbolic checks (Cursor MCP `user-wolfram`) |
| Lean / `elan` + `lake` | Mechanized claims under `../Proxigap/` (see §4) |

---

## 3. Computations and verification

| File | Role |
|---|---|
| [reproduce.py](reproduce.py) | Entropy tables, energies, vanishing sums, birthday (BabyBear), V₄/V₆, Poisson scans |
| [verify_avg_v4.py](verify_avg_v4.py) | Ensemble \(\mathbb{E}_p[T_{\mathrm{acc}}]\) vs \(s^4/p\); weight-6 excess vs \(s^6/p\) |
| [verify_birthday.py](verify_birthday.py) | Birthday + Garwood CIs; Goldilocks barrier; exact small-\(s\) coverage |
| [verify_A5_norms.py](verify_A5_norms.py) | Dyadic \(\Omega\)-mass of cyclotomic norms among \(p\equiv1\pmod s\) (A.5 probe; s=8,16,32) |
| [verify_pair_vanishing.py](verify_pair_vanishing.py) | Off-diagonal \(\gcd(N_\tau,N_{\tau'})\) on \(p\equiv1\pmod s\) (§A.5.3; s=8,16 only) |
| [verify_offdiag_sage.sage](verify_offdiag_sage.sage) | Same probe via Sage `CyclotomicField` (`nix develop -c sage …`) |
| [verify_resonance.py](verify_resonance.py) | Tail level-set profile \(d(p)\) split at \(X_{\mathrm{TZ}}\); \(s=32\) resonant-pair \(\mathbb{Q}[x]\)-gcd scan + mod-\(p\) alignment (§A.5.3, Thm A.5.3.6 empirics) |
| [verify_levelset.py](verify_levelset.py) | Level-set attack (Lemma A.5.3.7): fast orbit generation to \(s=64\), \(d(p)\) profiles, \(V(X)\), Off\(_{\mathrm{orb}}\), coincidence anatomy |
| [verify_unit_resonance.py](verify_unit_resonance.py) | Verifies \(\alpha'=u\,\pi^k\sigma_t(\alpha)\) unit resonances for coincidence pairs (associate test via mutual integrality in \(\mathbb{Z}[\zeta_s]\)) |
| [verify_resonance_census.py](verify_resonance_census.py) | Exhaustive resonance census \(R(s)\) via odd-norm-part classes + associate tests; three-channel tail anatomy (\(s\le64\)) |
| [verify_bass_coords.py](verify_bass_coords.py) | Bass coordinates of resonance units (log-lattice solve + iterative refinement + exact verification); \(\|c\|_\infty\le2\) for all 253 units |
| [verify_linkA.py](verify_linkA.py) | Link A smallest experiment: excess-collinearity list census over word classes (n=16, m=3, g=1; p=97/193) |
| [verify_linkA2.py](verify_linkA2.py) | Link A v2: subset/interpolation algorithm (\(p\)-independent cost), m=5 split test, P-C accident comparison (97/193/241), condensate max 122 |
| [verify_linkA_pairLA.py](verify_linkA_pairLA.py) | Link A T-A: pair linear algebra deriving Mixed=32 and Quarter_cap=64 (\(v_2\ge5\) gate); nearby \((m,g)\) predictions |
| [verify_linkA_strat.py](verify_linkA_strat.py) | Link A T-B: stratification \(E+M+Q+O\); predict-then-run at \(p=353\) — **FAIL** (floor-like despite \(v_2=5\)) |
| [verify_linkA_recursion.py](verify_linkA_recursion.py) | Link A T-C: Cond tower recursion — (16,5,1) PASS 122/70; (16,3,1) gas FAIL; (32,m) Even-slot counterexample |
| [verify_linkA_n32_sectors.py](verify_linkA_n32_sectors.py) | n=32 sector dissection; blind p=193 **FAIL** (fiber max ≈ annealed) |
| [verify_linkA_gas_cond.py](verify_linkA_gas_cond.py) | Gas-aware Cond: blind p=353 mild FAIL \(\theta=1.14\) vs \(\le1.08\); qualitative gas law OK |
| [verify_rung32.py](verify_rung32.py) | Rung (32→16) even-word identity: even/mixed sectors vs level-16 RS + norm-form accounting |
| [verify_rung_curve.py](verify_rung_curve.py) | Curve enumerator (5-subsets-with-signs) + descent \(\Lambda_{12}(64,5)=1+0\) |
| [verify_rung_transition.py](verify_rung_transition.py) | Transition edge \(a\in\{8,9\}\) at (32,5): direct vs descent; curve \(O(10)\to0\) [FACT-C] |
| [verify_rung128.py](verify_rung128.py) | Double descent \(\Lambda_{14}(128,5)=0+0\) at \(p{=}257\); exhaustive Curve\(_{14}(64)\); wall-clock FAIL vs flat scaling |
| [verify_rung2w.py](verify_rung2w.py) | Two-word rung identity for arbitrary words (interleaved + S-sector accounting) |
| [verify_rate_half.py](verify_rate_half.py) | Rate-1/2 prize-shape toy: subcritical S empty; fiber S=4 E-lemma atom |
| [verify_almost_all_f.py](verify_almost_all_f.py) | Almost-all-\(f\) moments over fiber disorders; toy \(\mathbb E[T]\approx0.6\)–\(0.7\), \(\mathrm{frac}(T{=}0)\approx0.83\)–\(0.85\) [FACT-C] |
| [verify_almost_all_f_p3.py](verify_almost_all_f_p3.py) | Cell independence: hit \(\le2/p\), diff-cell indep HOLD; same-cell may anti-correlate |
| [verify_live_pair.py](verify_live_pair.py) | Live-pair atom solve ≡ list enumerator [FACT-C] |
| [verify_live_pair_delta.py](verify_live_pair_delta.py) | Fiber-codim split: \(N_1{=}96\), \(N_2{=}4384\) (linear); live-pair price is \(N_1/p\) only [FACT-C] |
| [verify_live_pair_N1.py](verify_live_pair_N1.py) | Geometric ID of the 96: pair+sing \(c_{\mathrm{sing}}=-c_{\mathrm{full}}\) + 3-sing split [FACT-C] |
| [verify_live_pair_signs.py](verify_live_pair_signs.py) | Exact N1 Boolean dictionary (AP3+weights / opposite-cell+pairings) = codim-1 [FACT-C] |
| [verify_live_pair_codim.py](verify_live_pair_codim.py) | Cell-sum probes: continuous pairing ↛ cd=1; finite cut = pred [FACT-C] |
| [verify_live_pair_lemma.py](verify_live_pair_lemma.py) | Weight-matching lemma: \(\ker\rho=y\wedge y^3\); cd=1 iff \(\langle v,W\rangle=0\) [DERIV] |
| [verify_live_pair_weil.py](verify_live_pair_weil.py) | Exact N1 live rate \((p-1)/p^2\); λ linear on fiber plane; no Weil at toy [FACT-C] |
| [verify_live_pair_blocks.py](verify_live_pair_blocks.py) | 24 N1 blocks share fiber normals; \(\{E,-E\}\times\{\sigma,-\sigma\}\) [FACT-C] |
| [verify_live_pair_lift32_cover.py](verify_live_pair_lift32_cover.py) | N1(32) cover A∪B∪C: 70560 geos, recall 1, bound \(N_1\le1.13\cdot10^6\) [FACT-C] |
| [verify_live_pair_lift32_signs.py](verify_live_pair_lift32_signs.py) | N1(32) live-geo A4∪B4∪C: \(N_{1,4}=6528\); live2 residual [FACT-C] |
| [verify_live_pair_Alive2.py](verify_live_pair_Alive2.py) | A-live2 census: \(a(p)\) non-monotone; empty at tested \(p\ge673\) [FACT-C] |
| [verify_live_pair_Alive2_dict.py](verify_live_pair_Alive2_dict.py) | One-mid feature mine; signs complementary; no cheap exact Boolean [FACT-C] |
| [verify_live_pair_Alive2_mod.py](verify_live_pair_Alive2_mod.py) | Death-law hunt: bq/xor/and/odd-part FAIL; \(a(p)=0\) all tested \(p>641\) [FACT-C] |
| [verify_live_pair_lift64.py](verify_live_pair_lift64.py) | n=64 lift probe: rank=17; cd∈{1,2}; \(\widehat N_1\sim10^9\) [FACT-C] |
| [verify_live_pair_lift64_seed.py](verify_live_pair_lift64_seed.py) | n=64 omit-mate seed: \(\widehat N_1\sim10^7\); E-occ cover types [FACT-C] |
| [verify_almost_all_f_lift32.py](verify_almost_all_f_lift32.py) | Lift almost-all: \(\mathbb E[T]\sim6528/p\); frac0 FAIL at toys; \(T\in4\mathbb Z\) [FACT-C] |
| [verify_live_pair_lift32_blocks.py](verify_live_pair_lift32_blocks.py) | Lift blocks: 1632 atoms; normals merge to size-8; all-or-nothing fire [FACT-C] |
| [verify_live_pair_lift32_rate_exact.py](verify_live_pair_lift32_rate_exact.py) | Exact lift rate: all 6528 N1₄ configs linear \(H,\lambda\); \(\mathbb E[T]=6528(p-1)/p^{2}\) [FACT-C] |
| [verify_rigidity.py](verify_rigidity.py) | Rigidity calibration: Bass \(\sigma_{\min}\) (~const) + check of Myerson/Barber \(f(4,s)=4\sin^2(\pi/s)\) (\(s\le256\)) |
| [verify_multiplace.py](verify_multiplace.py) | Experimental \(\|\lambda\|_2/\|\lambda\|_\infty\) probe toward Lemma A.5.3.9 (float path; exact census remains `verify_bass_coords.py`) |
| [verify_small_places.py](verify_small_places.py) | S1 falsification: small-place counts vs \(\|\lambda(\alpha)\|_2=\Theta(\sqrt{s})\) bulk; constant-sum kill example |
| [verify_archimedean_cancel.py](verify_archimedean_cancel.py) | Resonance \(\|\lambda(u)\|_2\) vs triangle / \(|k|\) / \(s\); Bass column norms; cancel-ratio census |
| [verify_pf4_fibers.py](verify_pf4_fibers.py) | PF.4₀ tiny-\(s\) \(e_1\)-fibers vs Tower/GasComb; injectivity capped at \(s\le16\); log `data_s128/pf4_full.log` |
| [verify_pf4_half_collisions.py](verify_pf4_half_collisions.py) | PF.4½: \(s=32\) restricted injectivity \(k\le8\), collision sample, layer-formula check; log `data_s128/pf4_half_collisions.log` |
| [multiplace_obstruction.md](multiplace_obstruction.md) | Obstruction report: S1 shortcut fails; S2/S3 status; controlling quantity = bulk log-profile / cancellation |
| [archimedean_cancellation.md](archimedean_cancellation.md) | \(\|\lambda(u)\|_2=\Theta(\sqrt{s})\) obstruction to A.5.3.9 polylog upgrade |
| [prize_face_hamming_agreements.md](prize_face_hamming_agreements.md) | Hamming-agreement / \(\Lambda\) prize-face reduction (§5.4 PF.4₀; §5.4½ PF.4½) |
| [verify.py](verify.py) / [verify_plan.py](verify_plan.py) | Smaller verification / planning scripts |
| [explore.py](explore.py) | Exploratory scans |
| [proximity-visual.html](proximity-visual.html) | Visual explainer |

---

## 4. Lean formalization (`../Proxigap/`)

| Module | Role |
|---|---|
| [EnergyIdentity.lean](../Proxigap/EnergyIdentity.lean) | Mechanized \(E^+=3s^2-3s+24s\cdot V_4\) (0 `sorry`) |
| [KKH.lean](../Proxigap/KKH.lean) | KKH-related formalization |
| [Moments.lean](../Proxigap/Moments.lean) | Moment machinery |
| [Agreement.lean](../Proxigap/Agreement.lean) / [Protocol.lean](../Proxigap/Protocol.lean) / [Challenges.lean](../Proxigap/Challenges.lean) | Prize / protocol scaffolding |
| [Code.lean](../Proxigap/Code.lean), [Johnson.lean](../Proxigap/Johnson.lean), [Basic.lean](../Proxigap/Basic.lean), … | Supporting library |

Root import: [Proxigap.lean](../Proxigap.lean).

---

### Curves (powers-of-one-challenge batching) — unique-decoding band

- `../Proxigap/CurveDecoding.lean` — [GGSW26] definitions; `ℓ = 1` recovers lines.
- `../Proxigap/CurveDichotomy.lean` — pointwise dichotomy; `card_curve_roots_le`.
- `../Proxigap/CurveAgreement.lean` — curve correlated agreement with **no proximity
  loss** and the curve proximity gap, `ε = ℓn/|F|` at `(ℓ+2)δ < δ_min`; sharpens the
  `ℓ = 1` line results of `ProximityGap.lean`.
- `../Proxigap/CurveProtocol.lean` — curve-batched Construction 6.9, upper and lower
  bounds, 𝔽₉₇ and KoalaBear cards (FRI folding factor 16).
- `../Proxigap/Domain/CurveCard.lean` — the same on `Smooth` domains, at both
  radii (`Smooth.curveBatchSoundnessLE_uniqueDecode` and
  `Smooth.curveBatchSoundnessLE_fullRadius` / `batchSoundnessLE_fullRadius` /
  `caErrorLE_fullRadius` / `pgErrorLE_fullRadius`).
- Note: [`CURVE_UNIQUE_DECODING_20260829.md`](CURVE_UNIQUE_DECODING_20260829.md).
- Experiment: `../experiments/curve_batching_ud.py` (measured extremum `ℓ(δn+1)`).

### The full unique-decoding radius `δ_min/2` — **reached**

- `../Proxigap/BerlekampWelch.lean` — BW correctness over any field (not in mathlib).
- `../Proxigap/CorankOne.lean` — corank `≤ 1` ⟹ nonzero adjugate (not in mathlib).
- `../Proxigap/FormalBW.lean` — the square BW matrix over `𝔽[Z]`, `deg_Z det ≤ ℓ(t+1)`,
  and the adjugate as a degree-bounded kernel vector.
- `../Proxigap/FormalBWSolution.lean` — kernel ⟷ BW pair, specialization along a ring
  hom, root counting over a domain.
- `../Proxigap/CurveUniqueDecoding.lean` — **the theorem**: curve correlated agreement
  at `k + 2t ≤ n`, i.e. `δ < δ_min/2`, with no proximity loss.  One row short of
  square, squared up by a duplicated row; run at the maximum error count.
- `../Proxigap/CurveUDCard.lean` — the RS card, `CurveCAErrorLE` / `CurvePGErrorLE`,
  curve-batched Construction 6.9, the `ℓ = 1` **line** chain at `δ_min/2`
  (`caErrorLE_RS_fullRadius`, `pgErrorLE_RS_fullRadius`,
  `batchSoundnessLE_RS_fullRadius` — above `ProximityGap`'s `δ_min/3` band), and
  three cards: KoalaBear folding factor 16 at `δ = 1/4`, KoalaBear two-word at
  `δ = 1/4`, 𝔽₉₇ two-word at `δ = 1/3`.
- Notes: [`TOWARD_DELTA_MIN_HALF_20260829.md`](TOWARD_DELTA_MIN_HALF_20260829.md)
  (the route and the obstruction as first seen — **superseded**) and
  [`DELTA_MIN_HALF_REACHED_20260829.md`](DELTA_MIN_HALF_REACHED_20260829.md)
  (the two fixes, the ledger, the measurement).
- `../Proxigap/CurveSharpLimit.lean` — **the sharp constant `ℓ(⌊δn⌋+1)` REFUTED above
  the elementary band**: a far tuple on `μ₄ ⊆ 𝔽₉₇` (`k=2`, `δ=1/4 < δ_min/2`) with
  four good challenges against `ℓ(⌊δn⌋+1)=2`.  Standard axioms.
- Experiments: `../experiments/curve_sharp_constant_limit.py` (**exhaustive**; the
  dichotomy `(ℓ+2)δ < δ_min` ⟹ extremum `= ℓ(e+1)`, otherwise `≈ ℓn`) and
  `../experiments/curve_full_radius_ud.py` (the earlier *sampled* run, whose
  extrapolation to the whole band is retracted — see the correction banner in
  `DELTA_MIN_HALF_REACHED_20260829.md`).

## 5. External primary sources (prize / coding)

Linked with commentary in [minimal_reading_list.md](minimal_reading_list.md); reverse-cite map in [literature.md](literature.md). Short list:

- ABF — ePrint [2026/680](https://eprint.iacr.org/2026/680) (prize open problems)
- [proximityprize.org](https://proximityprize.org/)
- BCHKS — ePrint [2025/2055](https://eprint.iacr.org/2025/2055) (admissibility)
- KKH — ePrint [2026/782](https://eprint.iacr.org/2026/782) (near-capacity failure)
- Crites–Stewart — ePrint [2025/2046](https://eprint.iacr.org/2025/2046)
- Local PDF if present: [../2026-680.pdf](../2026-680.pdf)

---

## 6. Suggested reading paths

**Path A — understand the problem (½–1 day)**  
1. [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md)  
2. [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md) Parts I–IV  
3. [proximity_prize_report.md](proximity_prize_report.md) §§1–6  

**Path B — understand our contributions (1–2 days)**  
1. Path A  
2. [submission_stark_prime_admissibility.md](submission_stark_prime_admissibility.md) §§3–5, §A  
3. Skim [verify_avg_v4.py](verify_avg_v4.py) + [verify_birthday.py](verify_birthday.py)  
4. [EnergyIdentity.lean](../Proxigap/EnergyIdentity.lean)  

**Path C — research depth (ongoing)**  
1. [minimal_reading_list.md](minimal_reading_list.md) in order  
2. [proximity_prize_session_archive.md](proximity_prize_session_archive.md) §§14–15  
3. Conjecture A.5 attack sketch in submission §A.5.1–A.5.3 (finite-integer formulation; Pierce mismatch; pair-vanishing / Lemma A.5.2\*; sparse-resultant height lead closed negatively)  
4. [`verify_A5_norms.py`](verify_A5_norms.py) + [`verify_pair_vanishing.py`](verify_pair_vanishing.py) — dyadic \(\Omega\)-mass and off-diagonal gcd sanity (s≤16 for pairs)

---

## 7. Status tags (used across notes)

| Tag | Meaning |
|---|---|
| `[FACT-C]` | Exact computation in-repo |
| `[FACT-L]` | Literature fact |
| `[DERIV]` | Derived here |
| `[CONJ]` | Conjecture with stated evidence |
| `[OPEN]` | Open problem |
| `[THEOREM]` | Claimed proved in the submission draft |

---

*Last updated: §33 n=64 omit-mate seed \(\widehat N_1\sim10^7\); occupancy cover types. Next: bound the cover.*
