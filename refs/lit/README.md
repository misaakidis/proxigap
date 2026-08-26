# `refs/lit/` — the literature review for the paper

**Started 2026-08-26.** One plain-text file per publication, written so that the
paper can be drafted **without reopening the papers**. Source documents are
`LANDING.md` (the field's picture) and `THE_PROOF.md` (what the paper argues).

---

**Correctness and novelty:** [`ASSESSMENT.md`](ASSESSMENT.md) — written on the premise
that `THE_PROOF.md` §11's proved list is proved. Three results: (a) under the prize's own
`|𝔽| < 2²⁵⁶` cap, [KKH26] as certified by [ABF26] Lemma C.2 **never clears `ε*|𝔽|`, at any
`n` or rate** — which is both the answer to the obvious referee objection and the real
novelty claim for the attack half; (b) `a*` is **not rate-independent** — at `ρ = 1/16` it
is 2049, not 4097; (c) what remains, and how big it is.

**Start here if you are drafting the paper:** [`SYNTHESIS.md`](SYNTHESIS.md) — the corpus
read as one argument (what the field agrees on, where it disagrees with itself, the
1957→2026 chronology, where `THE_PROOF.md` sits in it, the citation traps this review
fell into, and **the full register of papers that could not be retrieved** and what each
omission costs). This file stays the index and the findings ledger.

## How the files are organised

`<key>_<slug>.txt`, one per publication (a few group two or three inseparable
classical items). Every file carries the same sections:

| § | contents |
|---|---|
| header | tier, role in one paragraph, **read status**, local path |
| 1 | **BIB ENTRY** — BibTeX, verified; plus which version to cite |
| 2 | **NOTATION AS THAT PAPER FIXES IT** — because the conventions clash |
| 3 | **THE WORK** — what is claimed, in the paper's own words where it matters |
| 4 | **METHODOLOGY** — the proof architecture, in enough detail to reuse |
| 5 | **CONTRIBUTIONS** — *every* numbered item, with full statements |
| 6 | **LIMITATIONS** — enumerated `L1…Ln`, including scope traps |
| 7 | **RELATION TO `THE_PROOF.md`** — where it is the incumbent, the competing prediction, the precedent, or the hazard; and *where in the paper to cite it* |
| 8 | **CONVENTION / NUMBERING WARNINGS** — verified at source |

§7 is the section that does not exist in the `refs/DIGEST_*.md` files, and it is
the reason this directory exists rather than more digests.

Two departures from uniform depth, both deliberate:
* **Spine A** (proximity / correlated agreement) is written at full depth — these
  are the papers the related-work section must engage.
* **Spine B** (arithmetic machinery) is written compactly — bib, statement,
  limitations, and the pointer into `THE_PROOF.md`.

---

## Spine A — proximity gaps, correlated agreement, list decoding

The papers the related-work and positioning sections are made of.

| file | key | why it matters |
|---|---|---|
| `abf26_arnon_boneh_fenzi_open_problems.txt` | [ABF26] | **the prize document.** Both challenges, all definitions, the soundness formula (Lem 6.6), the linear floor (Lem 4.16), **Table 9** (the survey's own Elias ceiling at ρ=½, unfolded row included), and **Appendix C** — the closest published relative of the R524 attack |
| `bciks20_proximity_gaps_rs.txt` | [BCIKS20] | the foundational positive result. Thm 1.2/1.4, the repaired Polishchuk–Spielman Lemma 4.3, the eight-step GS-over-`F_q(Z)` proof, Claim 8.1 (folding), Conjecture 8.4, and the **numbering warning** (no "Conjecture 1", no "Lemma 3") |
| `bchks25_improved_proximity_gaps.txt` | [BCHKS25] | sharpest error (Thm 1.5, linear in `n`), tight at Johnson (Cor 1.7), **Thm 1.9: list-decoding bounds are a *prerequisite* past Johnson**, and Defs 1.10/1.11 (admissibility) — the field's own name for the R523 arithmetic input |
| `cs25_crites_stewart_conjectures.txt` | [CS25] | the refutations and the **entropy-form conjectures**; "Our Conjecture 3" is the conjecture the prize lives under. **Cor 1's `n−f−k ≤ n/log₂q`** is a published ceiling in `THE_PROOF`'s own coordinate `a*` |
| `kkh26_failure_of_proximity_gaps.txt` | [KKH26] | **the nearest neighbour of the attack half.** Full construction, Lemma 1, the TZ24 input, Remark 5, Appendix A, and the `s = 256` instantiation landing on `n = 2^20, k = 2^19, δ* = ½` at **gap 8192** |
| `hab25_mca_up_to_johnson.txt` | [Hab25] | **the incumbent for the exact code**: MCA up to Johnson. Was *not local*; fetched. Contains the Lemma 1 collinearity argument that is the published sibling of §2¾'s bridge, and the **citation hazard** in `LANDING.md` §11 |
| `gg25_optimal_proximity_gaps.txt` | [GG25] | line-/curve-decodability; capacity for folded RS, multiplicity, random-domain RS, random linear/LDPC/AEL. **Defines the shape of the hole the prize's code sits in.** Carries a **CORRECTION section**: §5's local-property obstruction is technical and §6 retracts it — cite [YZ26] §1 for the live claim |
| `dg25_distances_of_random_words.txt` | [DG25] | **Thm 2.5** (`err ≥ ((q−1)/q)·Pr[random word close]`) — domain- and characteristic-independent; eq. (3), a competing closed form for the deficit; the §1.5 query table. Now with §§3–5 in full: **Thm 3.10's four controllers** (the fourth needs `n−z = o(√n)`, so DG25 is a *near-covering-radius* result), Cor 3.17, **Lemma 4.3's Ingham prime-gap argument**, and Conjecture 5.1 with its authors' own disclaimer |
| `gcxk25_listdecodability_to_proximity_gaps.txt` | [GCXK25] | list-decodability ⟹ MCA, black-box, **with a square-root loss** — which is exactly why it cannot deliver the list half for free |
| `jo26_interleaving_stability.txt` | [Jo26] | interleaving is free for MCA — **why a base-code `δ*` is the right object**. Plus the ABF26-versioning warning on "item 4.7" |
| `kam26_kambire_explicit_constants.txt` | [Kam26] | explicit constants for the KKH route; **its `ρ < ½` restriction is its own, not KKH's** |

## Spine A, second ring — protocols, generators, and the deployment context

Phase 2. Medium depth: bib, what it does, the items cited downstream, limitations,
relation.

| file | key | why it matters |
|---|---|---|
| `fs25_small_field_snargs.txt` | [FS25] | **promoted to Tier 1.** The published third-party version of the base-field effect: a list-decoding attack at deployed parameters giving **2^−116.5 where 128 bits were conjectured** (ρ=½, t=128, 31-bit base field) |
| `bcgm25_all_polynomial_generators.txt` | [BCGM25] | *all* polynomial generators have MCA for every linear code; isolates **zero-evasion** as the necessary condition. Its own §1: every known analysis "is limited by the list-decoding bound of the given code" — the barrier, in the field's words |
| `acfy25_whir.txt` | [ACFY25] | source of the **MCA definition** and of **Conjecture 4.12** — the conjecture the prize inherits |
| `bgks20_deep_fri.txt` | [BGKS20] | DEEP quotienting (root of every later attack), 1.5 Johnson, Conjecture 2.3, and **Lemma 3.3 — the CA/list-decoding separation** |
| `zei24_khatam.txt` | [Zei24] | independent origin of MCA ("strong correlated agreement"); 1.5 Johnson for all linear codes via set-intersection games |
| `hab24_basefold_list_decoding.txt` | [Hab24] | "collinearity of proximates" — the third name for correlated agreement |
| `gkl24_linear_proximity_gaps.txt` | [GKL24] | linear-in-`n` MCA within 1.5 Johnson; the bound [BCGM25] recovers |
| `zcf24_basefold.txt` | [ZCF24] | where MCA was first found to be *necessary*; isolates **foldability** as the property |
| `cghll26_stwo_whitepaper.txt` | [CGHLL26] = [Sta25] | **promoted to Tier 1-adjacent, 689 lines.** The deployed system (`p = 2³¹−1`, QM31 so `log₂\|𝔽\| = 124`, circle domain). Appendix A.2's Thms 25/28/29/31; **Appendix A.5's prime-field conjecture** — *"there could be something special about prime fields ... the absence of (non-trivial) additive subspaces"* — Conjectures 1–2 up to the Elias radius, Theorem 22 (BCS), Tables 4–6, and the **0.83β–0.91β bits/query** price of [CS25]+[KKH26] |
| `bcfw25_linear_time_accumulation.txt` | [BCFW25] | its **Lemma D.3** is [ABF26] Lemma 2.21: an extension code's list *is* the interleaved base code's list |
| `bbhr18_stark_and_the_fri_query_conjecture.txt` | [BBHR18] | origin of the **FRI query conjecture** and of the "factor ≈2 in argument size" claim |
| `ahiv17_ligero.txt` | [AHIV17] | the **collinearity lemma** (App. A) — final step of most CA theorems |
| `bks18_worstcase_to_averagecase.txt` | [BKS18] | double Johnson; the historical predecessor (venue is CCC 2018, not CCS) |
| `krs25_fiat_shamir_attack_gkr.txt` | [KRS25] | **the first Fiat–Shamir break of a protocol not designed to fail** (GKR + MLPCS). Construction 1 in four lines; Thm 2's functionally-equivalent backdoored circuit. The primary source for the repo's own ALGEBRAIC FS RISK note |
| `bcs16_cms19_cch18_the_transform_layer.txt` | [BCS16], [CMS19], [CCH+19] | **the top rung of TABLE_3.** State-restoration attacks; Thm 1.2 (IOP → NIROP) = [CGHLL26] Thm 22 without constants; Thm 1.5's tight binomial degradation (*why* the field needs RBR); **CMS19 Defs 8.3–8.5 — the round-by-round errors every `ε_pg`/`ε_ca`/`ε_mca` refers to**; and the quadratic quantum bound |
| `pcs_ring_the_commitment_layer.txt` | Aurora, Brakedown, Blaze, Ligerito, ARC, TensorSwitch, Binius, ECFFT II | **the demand side**: which code, which agreement property, which radius, which field, for each. **Three exposure tiers**, code-switching's indirection, and **TensorSwitch's `λ/(−log(1−δ²))`** — the best published answer to "what is a larger δ worth?" |

## Security and quantum scope — supporting the two scope rounds

Added for `notes/PRIZE_PROOF_ROUND529_20260825.md` (quantum, commit `fc0840e`) and
`notes/PRIZE_PROOF_ROUND530_20260825.md` (algebraic Fiat–Shamir, commit `4924046`).
Action items are the `Q` and `S` blocks in `ACTION_ITEMS.md`.

| file | key | why it matters |
|---|---|---|
| `quantum_security_ring.txt` | [Gro96], [BBBV97], [DFMS19], [LZ19], [CMS19], [CMSZ21] | **the one substantive correction to Round 529**: the proved QROM bound for BCS is **cubic** in the query budget on the hash term ([CMS19] Thm 8.6's `t³/2^λ`), so ≈(λ−σ)/3 not λ/2 — capping the *guarantee* near 85 bits at h = 256, where the round quotes the *generic attack* figure 2^{h/2}. Both correct about different things. **The headline survives**: the cubic term shifts every row equally |
| `arithmetization_oriented_hashes_and_the_algebraic_fs_risk.txt` | [ACGKLRS19b], [GKRRS21], [BBLP24], [GKKSS25], [MSS26] | **the strongest support in the corpus, and it postdates the round**: two independent 2025–26 papers report *"the first examples where finding preimages is easier than solving the corresponding CICO problem"* — Round 530's exact mechanism. Plus the Jarvis/Friday precedent, and FreeLunch's lesson that **system shape, not nominal degree, decides the cost** |
| `fs_defences_ay25_bbh19.txt` | [AY25], [BBH+19] | the two ends of [KRS25]: its unconditional 2019 prior art, and XFS — **3-message protocols only**, so it does not yet cover FRI, STIR, WHIR or S-two |
| `low_density_subset_sum.txt` | [LO85], [CJLOSS92] | the **0.9408** threshold both rounds compare against and neither cites, with the two caveats it needs (average-case; ternary density) |
| *(appendices)* | [ARU14], [Unr16], [Zha19] | folded into `quantum_security_ring.txt`: **the pick-one trick** (why quantum rewinding fails *provably*, not merely unsolved), **collapsing** (necessary *and* sufficient — ePrint 2022/786), and **the recording barrier** (why the quantum constants are worse — Grover explains the attacker's speedup, this explains the reduction's loss) |
| *(appendices)* | [ACL25], the 2024–26 Poseidon wave | folded into the algebraic-FS entry: **the Ethereum Foundation's own Poseidon CICO bounty** (Nov 2024, $20k+ paid), CICO-1 solved to **28/31 rounds**, and **CheapLunch's multi-output extension** — the closest technical relative of the round's system shape |

## Spine A, protocol layer — FRI, AIR, DEEP, and the deployed systems

Where a proximity-gap theorem turns into a security number. `_tables/TABLE_3_protocol_chain.txt`
is the dependency chain end to end.

| file | key | why it matters |
|---|---|---|
| `hab22_fri_summary_deep_ali_air.txt` | [Hab22] | **the connective tissue.** CA → FRI → PCS → DEEP-ALI → AIR with error bounds at each step; the fold in full; §5.4 "Beyond the Johnson bound?". Now with §§3.3–3.7 and §4: **Thm 2's `ε_C`/`ε_Q` split**, Remark 3 (affine batching of many costs what two costs), the 66/112/128-bit ledger, §4.2's list-commitment degradation, and **§3.6's admission that Conjecture 8.4 was "stated isolated from any general conjectured properties on Reed–Solomon codes"** |
| `fri18_fast_rs_iopp.txt` | [BBHR18a] | the protocol. Strictly-linear prover is **why the domain must be smooth**; the fold at `a=2` is §5's parity split verbatim |
| `sta21_ethstark_documentation.txt` | [Sta21] | the **toy problem**, its conjectured security `1/\|𝔽\| + ρᵗ`, grinding, and `λ ≥ min{ζ+Rs, log₂\|K\|}−1`. The baseline [BCHKS25] §8.3 beats |
| `hlp24_circle_starks.txt` | [HLP24] | **scope-critical, and the earlier reading here was wrong.** Appendix A performs **no transfer** — Thms 4 and 5 reach circle codes *for free because they make no assumption on the evaluation domain*. **So a theorem that *does* use smoothness gets no free ride.** |
| `stir24_shift_to_improve_rate.txt` | [ACFY24a] | the **other lever** on argument size — rate-shifting, already worth 1.25×–2.46× |

## Spine A, list-decoding ring

Phase 3. Grouped the way the field cites them; the full statements are already in
the `[ABF26]` entry §5, so these carry bib accuracy, limitations, and relation.

| file | covers | why it matters |
|---|---|---|
| `lms25_local_equivalence.txt` | [LMS25] | the probabilistic engine [YZ26] and [GG25] both run on, now recorded in full: b-local profiles, Lemma 4.1, **Example 4.2 (the first moment is *not* tight)**, Prop 4.3's min-over-subspaces fix, and §7's 𝔽_q(X) martingale. The durable scope point is the **ensemble-vs-single-code** axis — see the correction in `gg25_*.txt` |
| `yz26_syndrome_space_approach.txt` | [YZ26] | **Tier 1, was missing entirely.** Proximity gaps and CA **without list decoding as the engine** — a syndrome reformulation, a low-weight witness matrix, and a rank-reduction argument. Structurally what §2¾ and §5 do. Poses THE_PROOF's own question in print |
| `ll96_dz02_vanishing_sums_mod_p.txt` | [LL96], [DZ02] | **added 2026-08-26 — the published home of ★/TIV, and both PDFs were on the local shelf undigested.** A ternary accident of weight `w` **is** `w ∈ W_p(N)`. [LL96] says in print there is **no viable conjecture** on `W_p(m)`'s structure, proves only large-weight results (threshold `≈ 2^248` at our parameters, against weights `≤ 128`), and Remark 2.7 names **total splitting of `Φ_m` mod `p` as exactly where its classification fails** — which is what smoothness forces. [DZ02]'s `p=2` decomposition **is our fold**. Carries the load-bearing mod-`(ℓ)` vs mod-`𝔭` distinction |
| `polynomial_pell_false_friend.txt` | [AZ04], [MZ], self-inversive ring | **negative/scoping entry.** The polynomial-Pell theory (Pellian vs non-Pellian, torsion at infinity, hyperelliptic continued fractions) is **genus ≥ 1**; our `P² − y·Q² = E_{T²}` has `D = y` of degree 1, curve `v² = y` rational, so it is a split-norm identity and **item 49c cannot be discharged by citing that literature**. Also records: self-inversive literature answers the converse question only, and the **char-0 horizon corner (49b) has no literature at all** |
| `mm23_quadratic_vinogradov_finite_fields.txt` | [MM23] | Simultaneous first/second-moment matching in `𝔽_p` — the Prouhet neighbourhood of K1, at degree 2. **A counting result** (`J_s(A) ≪ \|A\|^{2s−2−1/9}`), so the wrong side of item 15; useful as calibration for how hard degree-2 already is analytically |
| `yz25_galois_ring_list_decoding.txt` | [YZ25] | **added 2026-08-26, after the main review — the sweep had no Galois-ring query.** List decoding of RS/FRS over **Galois rings**, by the **same two authors as [YZ26]** (checked: two distinct papers, and neither cites the other). §7 organises the bad list by a **p-adic congruence tree**, passes each node to a residual FRS instance **over the residue field**, and recombines by a tree decomposition identity + threshold inequality. **The nearest published neighbour of the digital framing — the novelty claim must be stated against it.** Its Lemmas 7.9/7.10 are a borrowable, *lossy* census-recursion technique |
| `jlr26_withdrawn.txt` | [JLR26] | **withdrawn by the authors** — do not cite as a result; `LANDING.md` §12 lists it without status |
| `gyxk26_listdecoding_counterexamples_to_mca.txt` | [GYXK26] | **Tier 1, found on the local shelf.** List-decoding counterexamples ⟹ MCA error lower bounds, **constructively**, with explicit witness pairs and a structure-preserving version. Absent from `LANDING.md` |
| `st20_generalized_singleton_bound.txt` | [ST20], [BDG24], [AGL23] | the generalized Singleton bound `δ ≤ (ℓ/(ℓ+1))(1−ρ)`, and the **exponential-alphabet price** of attaining it |
| `random_rs_reaches_capacity.txt` | [BGM23], [GZ23], [AGL24], [AGGLZ25] | RS **does** reach capacity — on a *random* domain. The prize's domain is maximally structured; the whole difficulty is derandomisation |
| `folded_rs_subspace_designs_multiplicity.txt` | [GR08], [GK16], [GW13], [KSY14], [CZ25], [BCDZ26] | folded RS solves **both** challenges; the obstruction is economic (Table 9's size column, `s = O(1/η²)` inherent) |
| `ggr11_interleaved_lists.txt` | [GGR11] | the interleaved list bound — **degrades exactly where the prize lives**, and its tightness is open ([ABF26] §7.3) |
| `bad_words_for_structured_rs.txt` | [BKR06], [GHSZ02], [JH01], [CW07] | the pre-2026 negative results, with a **miss-table** showing exactly which gap [KKH26] closed |
| `ghsz02_combinatorial_bounds_list_decoding.txt` | [GHSZ02] IEEE-IT 48(5), primary, **fetched 2026-08-26** | **the two-sided counting bound (Lemma 19)** — `(1/e)·C(n,a)q^{k−a} ≤ E_x[\|B(x,n−a)∩C\|] ≤ C(n,a)q^{k−a}` for any MDS code, verified here on three RS codes, which pins the annealed threshold to **1/20 of one coordinate** at deployed parameters and identifies it with `r_E` to every decimal computed. Plus **Conjecture 9** (Johnson conjectured tight for the *worst* code of a given distance), the `U_ℓ`/`L_ℓ` vocabulary that separates the prize's question from the capacity results, and everything [GHSZ02] reports about the still-paywalled [JH01] |
| `kr26_survey_list_decoding_polynomial_codes.txt` | [KR26] | the 2026 survey — one citation to discharge the background |
| `aggz25_random_rs_linear_alphabets.txt` | [AGGZ25] | **the load-bearing evidence under S-two Conjecture 1.** Random RS at capacity with **linear** alphabet `q ≥ n + k·2^{10L/ε}`; the agreement-hypergraph / weak-partition-connectivity / **Reduced Intersection Matrix** framework (ancestor of [LMS25]'s local profiles); and §5's reproduction of **[BKR10]'s subspace-polynomial mechanism** |
| `list_recovery_ring.txt` | [KRSW23], [Tam24], [Sri25], [CZ25], [AHS25], [BCDZ25a/b], [JS25] | **where "constant list size" comes from**, hence the shape of S-two Conjecture 1. The pruning argument in full; the subspace-design dimension-decay condition; [BCDZ25a]'s discrete Brascamp–Lieb route. **All of it folded RS / subspace-design / random RS — none of it plain RS on a smooth domain** |

## Coding theory and information theory — the frame everything else sits in

| file | covers | why it matters |
|---|---|---|
| `reed_solomon_mds_and_weight_enumerators.txt` | [RS60], [Sin64], MDS, GRS duality, [MS77] Ch. 11 | **the code itself.** The GRS dual's multipliers are `1/V_D'(x)` — that *is* §2¾'s `λ_i`; on `μ_n` it becomes `x/n`. Plus the **exact MDS weight enumerator, verified here against brute force on four RS codes**, and two findings: the weight distribution **cannot see the evaluation set**, and [DG25]'s Lemma 3.13 bound is already exact to `1 + O(1/q)` |
| `classical_rate_distance_bounds.txt` | Hamming, Singleton, Plotkin, GV, Elias–Bassalygo, LP | **resolves the Elias name collision.** `r_E` is *not* the Elias–Bassalygo bound; it is the q-ary Johnson radius of the EB-extremal distance at rate ρ (verified: both = 0.467838 at ρ = ½ over 2³¹−1). **Reframing: RS is Singleton-extremal but not EB-extremal, and the prize's window is the gap between the two extremalities** |
| `information_theory_capacity_and_list_decoding.txt` | [Sha48], [Eli57]/[Woz58], the capacity theorem | the capacity transition is a **list-size** transition, not a possibility one — which is what [KKH26], [DG25] and [CS25] actually prove. And **"the prize is quenched, the random-code literature is annealed"** — the shortest correct form of the scope argument. Flags that **Shannon is the wrong citation for "capacity"** here |

## Decoding — the literature the paper's own title names

`THE_PROOF.md` is titled *"unique decoding of smooth domains"*; its §2¾ builds a
GRS dual and calls it a syndrome; its §4 says "a lie is a **gapped locator**".
Every one of those objects has a classical name, and the corpus had none of them.

| file | covers | why it matters |
|---|---|---|
| `classical_decoding_locators_and_the_key_equation.txt` | PGZ, Berlekamp–Massey, Forney, Sugiyama, Gao | **the dictionary**: `V_T` is the error-locator, `e_j(T)` its coefficients, `λ_i` the GRS syndrome map with the textbook multipliers `1/V_S'(x)`, and §2¾'s rank-1 condition is two key equations sharing a locator. §5's Bézout/resultant argument is the Euclidean decoder's algebra **run backwards**. And the observation it produces: classical decoding solves for Λ given syndromes; **§4 fixes a shape for Λ and counts which error sets realise it** — the inverse problem, which is why a census appears where an algorithm would |
| `cyclic_bounds_bch_ht_roos_shift.txt` | BCH, Hartmann–Tzeng, Roos, van Lint–Wilson | a run of consecutive vanishing coefficients **is** the BCH family's hypothesis. Records the hierarchy and three unasked questions about `n = 2^b` — including that HT's stride condition `gcd(c,n) < δ` reads `2^{v₂(c)} < δ`, which is §3's shell grading in the stride variable. **States the caveat honestly**: these bound a *code's* distance from its *zero set*, not an *error set* |
| `fast_decoding_on_smooth_domains.txt` | Gao, Gao–Mateer, LCH, and the FFT-friendly line | ***"smooth" is "FFT-friendly"*** — the condition is literally `n \| q−1`. And the observation: in char 2 the additive structure buys **both** the additive FFT **and** the subspace-polynomial counterexamples, which sharpens [CGHLL26] A.5's conjecture into one mechanism with three consequences |
| `hardness_of_decoding_rs.txt` | Guruswami–Vardy, Cheng–Wan | **the scope result**: GV's NP-hardness *constructs its own evaluation set* from the 3DM instance over `F_{2^{3t}}`, so it says nothing about a fixed 2-power coset of a prime field. And Cheng–Wan's `ĝ` window is **this corpus's window, named in 2004** |

## Spine B — the arithmetic machinery

`THE_PROOF.md` names Lucas, Kummer, Bass, Ennola, Miller, Weber, Hensel, Pell,
Kraft — **and contains no bibliography at all**. These files supply it.

| file | covers | pinned to |
|---|---|---|
| `lucas1878_binomial_congruence.txt` | Lucas's theorem, the `p=2` run/window corollaries | §2½, §3, §8 row & window laws, §9's dyadic brackets |
| `kummer1852_carries_and_binomials.txt` | Kummer's carry theorem; the Lucas/Kummer dictionary | §2½ ("the counting shadow of the slack tax"), §8 delays |
| `eli57_johnson62_the_classical_radii.txt` | Elias, Johnson, Guruswami–Sudan; the radii ladder | §1 scope, §11 item 4 |
| `lamleung2000_conwayjones1976_vanishing_sums.txt` | vanishing sums of roots of unity | §3 antichain, §7 corner, §9 horizon, §11 "uniquely decodable" |
| `zhuwan2011_liwan2008_subset_sums.txt` | `k`-subset sums over multiplicative subgroups | §11 item 1 — *names* the open item's problem class |
| `miller2014_weber_class_number.txt` | `h⁺(256) = 1`, unconditional | §11 item 1's only named theorem |
| `bass1966_ennola1972_cyclotomic_units.txt` | cyclotomic-unit relations | §2½ "complete by Bass/Ennola", §11 frame |
| `apostol1975_resultants_cyclotomic.txt` | resultants of cyclotomic polynomials | §3's one determinant; the contrast with KKH Lemma 1 |
| `deep_holes_of_reed_solomon_codes.txt` | Cheng–Murray and the deep-hole literature | §11 R524's "the classical deep holes" |
| `kraft_mcmillan_and_the_coding_theorem.txt` | Kraft, McMillan, unique decodability | §11's closing coding theorem |
| `gottig_perez_privitelli_moment_subset_sum.txt` | the **moment subset sum problem** | §4's gap condition = [ABF26] Def C.3's useful family, *named* |
| `prime_selection_thornerzaman_linnik_dirichlet.txt` | Dirichlet, Linnik, Thorner–Zaman ([TZ23] ≠ [TZ19]) | **the arithmetic input that puts [KKH26] in a deployable field size** — Dirichlet gives an exponential prime, prime selection gives `p ∈ [n^β, n^{2β}]`. And [DG25] Lemma 4.3 independently needs **Ingham**'s prime-gap theorem: *both* refutations of the capacity conjecture rest on prime distribution |

`_pdf/` holds the papers fetched during this review that were not previously
local — thirty-four at last count: [Hab25], [GG25], [DG25], [GCXK25], [Jo26],
[BGKS20], [ACFY25], [Zei24], [Hab24], [GKL24], [ZCF24], [BCGM25], [CGHLL26],
[FS25], [BCFW25], [BBHR18stark], [BBHR18fri], [Sta21], [ACFY24a], [HLP24],
[YZ26], [LMS25], [Hab22], and then the later round: [AGGZ25], [KRS25], [BCS16],
[CMS19], [CCH+18], [BCRSVW19], [GLSTW23], [BCFRRZ25], [NA25], [BMNW25],
[BFRW25], [DP24], [BSCKL22].
Not obtained: [BKR10] (IEEE-IT, paywalled — but §5 of [AGGZ25] reproduces its
mechanism in three lemmas), [JLR26] (withdrawn), [HHM25] (identified as
Haböck–Hamelink–Milson, *Lifted FRI*, "to appear soon").

`_tables/` holds the Phase 5 deliverables: `TABLE_1_deficit.txt` (four published
predictions for `δ*`, side by side, at the four menu rates and two field
settings — validated three independent ways: by reproducing [ABF26] Table 9 to
three decimals, by matching [FS25] Table 1 at all four rates, and by inverting
**[CGHLL26] Table 6's own `log₂(1−r_E)` column**, which agrees to 3–4 decimals)
and `TABLE_2_attacks.txt` (eleven attack constructions on one axis — an axis
[CGHLL26] Remark 38 independently states in print).
`deficit_table.py` regenerates Table 1.

`INVENTORY_local_shelf.md` is the Phase 4 sweep of the fifteen undigested PDFs in
`refs/` — what each one actually is, which were promoted, which are other threads.

`_tables/TABLE_3_protocol_chain.txt` traces a proximity-gap theorem all the way
to a deployed security number, and marks the one link that is missing.

`ACTION_ITEMS.md` is the running to-do list.

---


## What this review found, as findings

Recorded here because they change what the paper should say, not just what it
cites.

1. **`THE_PROOF.md` has no bibliography.** It names Lucas, Kummer, Bass, Ennola,
   Miller, Weber, Hensel, Kraft and "the classical deep holes", and cites none of
   them. Spine B fixes this. The largest single gain from this review is that
   §§2½/3/8/9 can now be presented as *standing on classical ground* rather than
   as new machinery — which is a stronger position, not a weaker one.
2. **[Hab25] was not in the repository** — the single most important incumbent
   for the exact code. Now local, read, and written up.
3. **A citation hazard in `LANDING.md` §11.** The picture prints
   `ε_mca ≤ O_ρ(n/(η⁵|𝔽|)) [Hab25; BCHKS25]`. [Hab25] Thm 2 is **quadratic**
   (`|E| ≤ (ℓ⁷/3)(ρn)²`), and its Remark 3 says so. Split the credit: radius to
   [Hab25], error to [BCHKS25] Thm 1.5.
4. **"[ABF26] item 4.7" names different statements in different versions** —
   Lemma 4.7 with a factor `s` in the version [Jo26] quotes; Theorem 4.7 with
   equality, citing [Jo26], in the local PDF. Verified against `2026-680.pdf`.
5. **[ABF26] Table 9 (§6.4.2) is the survey's own Elias ceiling at `ρ = ½`**, in
   the deployed field, with the unfolded code as its `s = 2^0` row. Any `δ*`
   claim at `ρ = ½` will be read against it first.
6. **Three published closed forms compete with §9's deficit**, and none of them
   is currently in `THE_PROOF.md`: [CS25] Claim 1 (`≤ 1/log₂q`), [DG25] eq. (3)
   (`ρ log₂(e/ρ)/log₂q`), and [ABF26] Table 9. §9's `a*/n ≈ H/A` is
   *rate-independent*; two of the three competitors are not. That difference is
   visible at a glance and should be addressed head-on rather than left for a
   referee.
7. **`THE_PROOF.md` §9 is behind the repository's own record**: it states
   `c = H(μ)` as closed at R519, while commit `a64bf30` records
   `c = log₂(3)/2` with the `H(μ)` form retracted. Flagged, not touched.
8. **`THE_PROOF`'s §4 gap condition `e₁ = ⋯ = e_{a−1} = 0` is exactly a
   `(G, r, a−1)`-useful family** in [ABF26] Def C.3's language. Saying so gives
   the whole §4 normal form a published name in one sentence.
9. **[BCIKS20] Remark 5.1 and [Hab25] footnote 2 both pose, as open, whether the
   conclusion can be reached without function fields and power series.** A proof
   that avoids them answers a question the incumbents asked. This is the
   strongest available framing for the method, independent of radius.
10. **The Elias ceiling is set by the *base* field, not the extension field** —
   [ABF26] Lemma 2.21 = [BCFW25] Lemma D.3. Reproducing [ABF26] Table 9 confirms
   it: the survey's own ceiling uses `H_{|B|}` with `|B| = 2³¹`, not `H_{|F|}`.
   At ρ=½ that moves the ceiling from `δ ≈ 0.496` (prime field) to `δ ≈ 0.468`
   (sextic KoalaBear). [FS25] is the published third-party statement of the same
   effect, with `2^−116.5` at deployed parameters — the same number as Table 9's
   unfolded row. **Which field the theorem is stated for is therefore a
   first-order scope decision, not a detail.**
11. **Two load-bearing papers were sitting undigested in `refs/`.**
   `gyxk_2607.10572.pdf` is [GYXK26], *List-Decoding Counterexamples Yield Lower
   Bounds on MCA Error* — the converse of [GCXK25], constructive, July 2026, and
   nowhere in `LANDING.md`. `gottig-perez-privitelli_2401.06964.pdf` is the
   **moment subset sum problem**, which is [ABF26] Def C.3's useful-family
   condition and THE_PROOF §4's gap condition under a third name.
12. **[Siv10] is a sharper citation than [LL00] for §3's antichain**: THE_PROOF's
   sets are sets, and Sivek's theorem is the *distinct*-roots version. Local, and
   was unused.
13. **[YZ26] asks THE_PROOF's question in print, and answers it for random codes.**
   *"Does one actually need the list-decoding theory of a code in order to prove a
   proximity gap for that code?"* — answered no for random linear codes, via a
   **syndrome-space reformulation, a low-weight witness matrix, and a
   rank-reduction argument**. That is the shape of §2¾'s incidence matrix and
   §5's resultant. It also says why the structured case must differ: the final
   union bound over a random parity-check matrix is unavailable once the matrix
   is structured. Absent from `LANDING.md`; found via [GYXK26], itself found on
   the undigested shelf.
14. **[JLR26] is withdrawn.** `LANDING.md` §12 and [ABF26] Thm 4.14's
   "independently in part [JLR26]" both carry it without status.
15. **The two-monomial witness pair is the field's template, not any one paper's.**
   Six constructions share it — [BCHKS25] §5 (char 2, certificate `Λ(W)` = the
   first non-leading coefficient of a *subspace* polynomial), [BCHKS25] §7
   (prime fields, `z = s − Σeᵢ`), [KKH26] §2 and §3, [ABF26] Cor C.7, and
   THE_PROOF R524. Always two monomials whose exponent gap is the fold/coset
   size, always the certificate read off the first non-leading coefficient of a
   vanishing polynomial. The differentiator is only the arithmetic input.
16. **"Proximity gaps and correlated agreement are not local properties"** — said
   independently by [YZ26] §1.1 and [GG25] §5.3. That is exactly why [LMS25]'s
   random-ensemble equivalence, powerful as it is, cannot deliver them, and why
   each proximity-gaps paper builds its own bridge to it.
17. **[BCHKS25] Lemma 6.1 is tight**, with an explicit witness family — so the
   repository's "W4" aim (capping [KKH26] by an upper bound on the same
   expectation) is closed.
18. **The prize is the one unproved link in an otherwise complete chain.**
   [Hab22] §5.4: the conjectured FRI soundness "is not good enough to argue the
   security of DEEP-ALI beyond the Guruswami–Sudan list decoding bound", and the
   only route offered — [BGKS20] Conjecture 21 — is now false. Every other link
   from the code to the deployed number is proved and citable.
19. **The scope argument and the ceiling argument are the same argument.**
   [Hab22] §5.3 explains why deployments sample challenges from an *extension*
   field (resampling FRI challenges costs proof size; extension sampling does
   not). That is exactly why the base field is small, and therefore why Case B
   of Table 1 is the relevant column at deployed parameters.
20. **S-two's domain is the circle curve, not a 2-power multiplicative coset** —
   but [HLP24] Appendix A transfers correlated agreement to circle codes, so the
   right claim is "applies after an Appendix-A-style transfer".
21. **Two independent 2026 papers report that the local-property machinery does
   not reach proximity gaps** — [YZ26] §1.1 states it flatly, and [GG25] §5
   records having *tried* the cast and found it doesn't fit (their Def 2.26 needs
   pairwise-distinct codewords; containment needs "no ℓ+2 all equal"). Their
   workaround costs `|𝔽| > a^{2ℓ+2}` and they call it "quite lossy", explicitly
   inviting a reworking. From the authors who built the machinery.
22. **Correlated agreement reaches circle codes for free — *because* it is
   domain-agnostic.** [HLP24] App. A: Thms 4/5 "do not make any assumptions on
   the form of the evaluation domain". So the incumbents are weaker (Johnson) but
   **portable**; a smoothness-exploiting theorem is stronger but **not**. That
   trade is worth stating explicitly, and it corrects a softer reading I recorded
   a round earlier.
23. **[BCGM25] states the barrier in one sentence, from 2026**: "all known
   analyses that establish distance preservation for generators (including those
   in this paper) are limited by the list-decoding bound of the given code C."
   That is the sentence to quote in the introduction.
24. **StarkWare's own whitepaper conjectures, in print, that prime fields may be
   different — and names a mechanism.** [CGHLL26] Appendix A.5: *"In prime
   fields however, the situation is much less clear. All known counter examples,
   including the most significant one from Krachun and Kazanin, seem only be able
   to tackle the issue near capacity, and the reason for this might very well be
   **the absence of (non-trivial) additive subspaces**. In other words, there
   could be something special about prime fields that enables good list and
   curve-decodability properties beyond the Johnson radius."* This is the closest
   published third-party statement to `THE_PROOF` §3's thesis found anywhere in
   the corpus. **Same direction, different mechanism** (absence-of-additive-
   structure vs a positive carry/staircase structure) — and it is a *safety*
   conjecture, so it must not be presented as endorsing a construction.
25. **`TABLE_1` Case B is now confirmed by a third independent source.**
   [CGHLL26] Table 6's `log₂(1−r_E)` column inverts to `r_E = 0.4680 / 0.7225 /
   0.8554 / 0.9252` at `ρ = 2^{−1..−4}` over `p = 2³¹−1`; Case B computed
   `0.4678 / 0.7225 / 0.8558 / 0.9251`; [FS25] Table 1 gives `0.47 / 0.72 / 0.86
   / 0.93`. **The methodology is settled.**
26. **The deployed cost of [CS25] + [KKH26] is published, and it is 9–17%.**
   [CGHLL26] p.46: the legacy conjectures priced FRI at `β` bits per query; the
   Elias ceiling plus exponential list growth degrade this to **`0.83β–0.91β`**,
   and the gap between proven-Johnson and conjectured-Elias security is roughly
   **2× in proof size**. That is the commercial value of the Grand Challenges,
   stated by the vendor.
27. **The capacity conjecture was refuted twice, and *both* refutations were
   delivered by prime-distribution theorems.** [KKH26] needs Thorner–Zaman-style
   prime selection to bring `p` down to `poly(n)`. [DG25] Lemma 4.3 needs
   **Ingham**'s theorem (a prime in `(x, x+x^{5/8+ε})`) merely to make its
   parameter family non-empty, and its Remark 4.4 draws the technique's boundary
   `α < ½` using Baker–Harman–Pintz and Lindelöf/RH. Different authors,
   different theorems, same discipline.
28. **And they fail for entirely different reasons.** [DG25] Thm 4.14 is a
   *covering* argument — inclusion–exclusion to second order on Hamming balls,
   using nothing about RS beyond MDS-ness — so it holds for **every** MDS code at
   those parameters, which is why its §5 must force `k` and the shortfall to
   `Ω(n)`. [KKH26]'s failure is genuinely structural. A degenerate-parameter
   failure and a structural failure, refuting the same statement.
29. **Three generations of the same conjecture, the first two disclaimed in print
   by their own proposers.** [Hab22] §3.6 on Conjecture 8.4: it was *"stated
   isolated from any general conjectured properties on Reed–Solomon codes ...
   rather justified by '[to the best of our knowledge...] nothing seems to
   contradict'."* [DG25] §5 on its own amendment: *"our confidence that
   Conjecture 5.1 is true as written is rather low."* [CGHLL26] Conjecture 1 is
   the third — and the first with a stated mechanism and a calibration against a
   known counterexample.
30. **`ε_mca ≤ 2⁻¹²⁸` is unreachable in one shot in the deployed system.**
   S-two's extension is QM31, `log₂|𝔽| = 124`. Security is stated **per query**
   at `λ = 100` via [CGHLL26] Thm 22, with ≤26 bits of grinding. Any comparison
   with [ABF26]'s `ε* = 2⁻¹²⁸` must name the normalization.
31. **The scope claim has three tiers, not two.** *No exposure*: Brakedown,
   Ligerito, Binius's own commitment, Blaze's RAA layer. *Exposed via a
   conjecture with a published price*: ARC (a factor 2 in Merkle openings),
   S-two. *Exposed by hypothesis*: **TensorSwitch**, whose main theorem reads
   "any linear code with rate ρ, list-decoding and correlated agreement up to δ",
   query complexity `λ/(−log(1−δ²))`. And tier one is **not closed under
   composition** — code-switching decouples the encoding code from the proximity
   code.
32. **Both Grand Challenges are needed, and the reason is out-of-domain
   sampling.** Correlated agreement buys the batching round; the list size buys
   the out-of-domain round, which every deployed past-Johnson system runs
   (DEEP-FRI, STIR, WHIR, ARC, TensorSwitch twice, S-two's DEEP round). This is
   the best available one-paragraph justification for covering both halves.
33. **A correction to finding 20-era material: [GG25] does *not* say proximity
   gaps are not local properties.** Its §5 obstruction is the pairwise-
   distinctness clause of [LMS25] Def 2.26, and **its own §6 retracts it**. Cite
   [YZ26] §1 for the live claim. The durable scope argument is the
   ensemble-vs-single-code axis, which no version of [GG25] touches.
34. **The FRI query conjecture's ancestor was a two-paper key collision.** There
   are two [BBHR18]s by the same four authors: the STARK ePrint (2018/046, the
   query conjecture) and the ICALP FRI paper (the fold and its soundness). This
   corpus now uses `BBHR18stark` / `BBHR18fri` and never a bare key.
35. **[Sta25], cited by [BCHKS25] §4, is the S-two whitepaper — and the numbering
   drifted.** Published Theorem 22 is the BCS/CMS transform, *not* a correlated-
   agreement statement; the CA content is published Thms 25/28/29/31. Anyone
   chasing the citation lands on the wrong theorem.
37. **Two 2025–26 papers independently confirm Round 530's mechanism.**
   [GKKSS25] (ePrint 2025/954) and [MSS26] (ePrint 2026/306) each report *"the
   first examples where finding preimages is easier than solving the
   corresponding CICO problem"* — i.e. a **relaxed, cheaply parametrized target
   is strictly easier than a prescribed one**, and the CICO-based security
   evaluations these hashes were sized against did not capture it. That is
   exactly the observation the algebraic-FS round makes. **Quote their caveat
   with them**: the gains, even at 2^106, are absorbed by the algebraic security
   margin.
38. **The proved QROM bound is cubic where the quantum round assumes quadratic.**
   [CMS19] Thm 8.6 gives `O(t²ε + t³/2^λ)`. The first term is the halving the
   round assumes; the second caps the *proved guarantee* near 85 bits at
   h = 256, against the round's `2^{h/2} = 2^128` **generic attack** figure.
   Both are correct about different things — and the round's own fences already
   anticipate it. **The conclusion survives**: the cubic term is a uniform
   additive constraint that shifts every row of its table equally.
39. **Grover is a ceiling on a structured problem, never a floor.** [BBBV97]'s
   Ω(√N) optimality holds only for *unstructured* search — which is precisely
   why the algebraic-FS round matters, and why "both routes halve" should read
   "both **generic** routes halve".
40. **Of the three Fiat–Shamir defences in this corpus, only one is both
   uncontested and deployable today.** Restrict the circuit ([KRS25] — rebutted
   in print by [AY25] as *"highly impractical"*); XFS's proof-of-work ([AY25] —
   **3-message protocols only**, so it does not cover any system here); or use a
   non-algebraic **challenge** hash even when the tree hash is algebraic. The
   third restricts the *hash*, not the circuit, so [AY25]'s objection does not
   reach it.
41. **The base-field/extension-field split now has four independent
   appearances**: [FS25]/[BCFW25] on the Elias ceiling, [BFRW25] Remark 1.3 on
   prover cost, [DP24b]'s ring-switching pushing the base field to 𝔽₂, and the
   algebraic-FS round's extension-field mitigation (the bad set consists of
   symmetric functions of domain points and so lives in the **base** field).
42. **[BMMS25b] proves the honest ceiling on what the prize can buy**: *"when
   proving proximity to constant-rate codes, one cannot construct IOPPs with
   query complexity better than O(λ)."* A better δ improves the **constant** in
   λ/(−log(1−δ)); it never removes the λ. **Quoting the bound makes the claim
   more credible, not less.**
43. **The field is routing around the problem the prize poses.** Blaze's RAA
   codes, SwitchFold's quasi-Abelian codes and Bolt's "proof-system friendly"
   code are three new families in eighteen months, introduced because the
   Reed–Solomon proximity theory is the bottleneck — **at the cost of codes whose
   own proximity properties are unproven.**
44. **Linnik is not the lever in [KKH26], and this corpus said otherwise until
   §2.3 was read.** No least-prime bound is used. Lemma 2 is a pigeonhole
   between two counts of primes, powered by **[TZ24] Corollary 3.1** — a
   short-interval PNT in arithmetic progressions, uniform over all φ(n) residue
   classes, stated *"for any smooth integer n (in particular a power of two)"*.
   A **third** Thorner–Zaman paper, absent from the repository's notes.
36. **An orthogonal, already-demonstrated deployed hazard exists, and it is not
   about proximity gaps.** [KRS25] breaks Fiat–Shamir for GKR + MLPCS — the first
   such break of a protocol not designed to fail — and [CGHLL26] §5.4 concedes
   *"it is hard to reason that certain circuits are not hiding the logic of the
   Fiat–Shamir round."* Naming it is a point in the paper's favour: it shows
   where the real deployed risk currently sits.

### Findings from the 2026-08-26 reread of `LANDING.md` + `THE_PROOF.md`

45. **The ĝ threshold everyone in this corpus attributes to Cheng–Wan is
   Justesen–Høholdt's, 2001.** [CW04] calls it *"a simple bound given by
   Justesen and Hoholdt [10]"*, and reference [10] is exactly `LANDING.md`
   §5.2's [JH01]. It is stated there **"on the average"** — an explicit
   first-moment count, i.e. the annealed side, named as such twenty-five years
   before [CS25] gave it that name. **The bound at the centre of the Grand
   List-Decoding Challenge has a 2001 provenance the corpus was not citing.**
46. **And [JH01] proves the positive direction too, which no secondary here
   reports.** [CW04], immediately after: *"In the same paper, Justesen and
   Hoholdt also gave an upper bound for the radius of the Hamming balls
   containing a constant or less number of codewords."* That is the Grand
   List-Decoding Challenge's own statement — a radius below which lists stay
   bounded — for MDS codes, in 2001. [ABF26] §3.2's Theorem 3.14 quotes only
   [JH01]'s *negative* Theorem 2, so the corpus has been seeing half the paper.
   **Obtaining [JH01] is now the single highest-value unfetched reference
   (C56).**
47. **A transcription hazard worth stating once, because it bit this corpus.**
   The arXiv PDF text layer **drops fraction bars**: [CW04]'s
   `C(n,g)/q^{g−k}` extracts as `C(n,g)·q^{g−k}`, which is the same symbols in
   the wrong relation and *increases* in `g`, so no smallest-`g` threshold
   exists. `LANDING.md` had it right; `hardness_of_decoding_rs.txt` had it
   wrong until 2026-08-26. **Every displayed quotient pulled from a PDF in this
   corpus should be checked against the rendered page, not the text layer.**
48. **`LANDING.md` §12's "Not local" list is stale — all 13 checked references
   are now on the shelf.** [GG25] 2025/2054, [Hab25] 2025/2110, [Hab24]
   2024/1571, [DG25] 2025/2010, [GCXK25] 2025/870, [GKL24] 2024/1810, [Zei24]
   2024/1843, [ACFY25] 2024/1586, [BGKS20] 2019/336, [CGHLL26] 2026/532,
   [FS25] 2025/2197, [Jo26] 2026/891, [BCGM25] 2025/2051 are all in
   `refs/lit/_pdf/` (filed by ePrint number — which is why a filename grep for
   the citation key finds nothing), and [BKS18], [AHIV17], [ST20], [Eli57],
   [Joh62] and [AGL24] all have dedicated entries. What is *genuinely* still not local, and
   the list worth keeping, is four items: **[JH01]** (C56), **[BKR10]**
   (paywalled; reproduced in [AGGZ25] §5), **[JLR26]** (withdrawn), **[HHM25]**
   (unpublished), plus **[TZ24]** Math. Z. 306(3), needed only if a constant is
   quoted.
49. **`THE_PROOF.md` §1's deployed-scope sentence is right for the *proven*
   column and needs one clause for the *conjectured* one.** S-two's own example
   parameters ([CGHLL26] §5.5) come in two columns: **Table 5** is the proven
   Johnson-regime configuration (`θ < 1−√ρ` throughout — the sentence holds
   exactly), while **Table 6** runs at `θ` just under the **Elias radius**, on
   Conjectures 1–2 — `log₂(1−θ) = 2.65` against `log₂(1−r_E) = 2.79` at
   `ρ = ⅛`, i.e. **θ ≈ 0.842 versus a Johnson radius of 0.646**. So a deployed
   system already *publishes* a conjectured configuration above Johnson, and
   the tightness counterexample is aimed precisely at that column. **This
   strengthens the scope paragraph rather than weakening it**: it names the
   real target instead of a hypothetical "capacity-seeking proposal", and
   Table 6's own `1−r_E` values reproduce `TABLE_1_deficit.txt` Case B to 3–4
   decimals (finding 25).
50. **Two Cheng–Wan labels, one paper — and a third paper hiding behind the
   third label.** `LANDING.md` §5.2's [CW07] (SIAM J. Comput. 37(1)) and
   `hardness_of_decoding_rs.txt`'s [CW04] (FOCS'04) are the **same work**;
   [CW08] *Complexity of decoding positive-rate Reed–Solomon codes* is a
   **different, later** paper that removes the rate→0 restriction and appears
   in `LANDING.md` **not at all**. Pick one label for the first before the
   bibliography freezes, and add the second — it is the one whose hardness
   result survives at constant rate, which is the deployed regime.
51. **The annealed count is not an upper bound the corpus is chasing — it is
   the truth, to a twentieth of one coordinate.** [GHSZ02] Lemma 19, fetched
   while chasing [JH01], sandwiches it for *any* MDS code:
   `(1/e)·C(n,a)q^{k−a} ≤ E_x[|B(x,n−a) ∩ C|] ≤ C(n,a)q^{k−a}`, on the single
   hypothesis `n < q+k−1`. A factor of `e` is 1.443 bits; one rung of `a` is
   worth 27–31 bits at `n = 2²⁰`, `q = 2³¹−1`. **So the entire two-sided gap is
   0.046–0.053 of one rung — about `5·10⁻⁸` in relative radius.** Verified
   numerically on RS[6,3]₇, RS[10,4]₁₁, RS[16,4]₁₇ (both inequalities hold at
   every radius, worst observed slack 1.77 against `e = 2.718`). The proof is
   fifteen lines and is reproduced in the entry.
52. **`TABLE_1`'s Case B is now confirmed a fourth way, from a definition that
   shares nothing with the other three.** Bisecting `C(n,a)·q^{k−a} < 1` — a
   pure binomial count — gives `(n−ĝ)/n` = 0.467838 / 0.722516 / 0.855803 /
   0.925117 at `ρ` = ½ / ¼ / ⅛ / 1/16, against Case B's 0.4678 / 0.7225 /
   0.8558 / 0.9251 computed from `ρ = 1 − H_q(r_E)`. **The 2001 counting
   threshold and the 1957 entropy radius are one number**, and finding 51 says
   they cannot separate by more than a twentieth of a coordinate.
53. **The general-code answer to the prize's question is Johnson — and in the
   binary linear world that is a theorem, not a conjecture.** [GHSZ02]
   Conjecture 9: for every `0 < δ < 1/2`,
   `L^const(δ) = L^poly(δ) = ½(1−√(1−2δ))` — the binary Johnson radius — where
   `L_ℓ(δ)` is the list-decoding radius of the **worst** code of distance `δ`.
   Chasing it (C57) closed it: [Gur02] (STOC 2002) proves it **under Artin's
   primitive-root conjecture**, and [GS03] Guruswami–Shparlinski (SODA 2003,
   two pages) makes it **unconditional** at the cost of an additive slack,
   `L(δ) ≤ J(δ) + γ₀` for a very small absolute constant. **The caveat that
   keeps the prize alive must travel with the claim: the entire line is binary
   *linear* codes**, while the prize is q-ary with `n/q < 2⁻²¹⁶`. And
   [JH01] supplies the only large-alphabet evidence: [GHSZ02] §II-B reports it exhibits MDS
   families with `Rad(C,c) ≤ 1−√(1−δ)` — the q-ary Johnson radius — **for every
   constant `c`**, with the escape clause being *fixed* alphabet size, which is
   not the prize's regime. **So a `δ*` above Johnson is not "strengthening a
   classical guarantee" against a neutral background; it is asserting that RS
   on a smooth domain escapes a general-code ceiling that is a theorem over
   `𝔽₂` and a conjecture-plus-MDS-instance over large alphabets — a stronger
   and more interesting claim than THE_PROOF §1 currently makes.**
54. **The prize's two Grand Challenges are `L`-questions; the capacity results
   are `U`-questions, and [GHSZ02] built the vocabulary for the distinction in
   2002.** `U_ℓ(R) = sup{Rad(C,ℓ) : rate(C) ≥ R}` is the *best* code of a rate;
   `L_ℓ(δ) = inf{Rad(C,ℓ) : Δ(C) ≥ δ}` is the *worst* code of a distance. The
   prize fixes one structured family and asks for its radius — the `L` side.
   [BGM23]/[AGL24]/[AGGZ25] answer the `U` side, which is exactly why they are
   existential and do not transfer. Zyablov–Pinsker's `U^const(R) = U^poly(R) =
   H⁻¹(1−R)` is the capacity theorem in this notation, and Blinovsky's
   `U^const_c(R) < H⁻¹(1−R)` for every constant `c` is the same phenomenon as
   `ℓ(θ)` blowing up at `r_E`.
55. **Beating Gilbert–Varshamov *implies* bad list decoding, by one line.**
   [GHSZ02] §II-B: for any code above the GV bound, the expected number of
   codewords within the minimum distance of a random received word is
   **exponential** — so `L^poly_q(δ) < δ`. RS is MDS, hence maximally above GV
   at every rate. **This explains why the attack band hugs `1−ρ` with no new
   machinery**: Singleton-extremality *is* ball-crowding at the distance radius.
   It is also the cleanest statement of the tension the whole prize sits inside
   — rate-distance excellence and list-decoding excellence pull opposite ways.

---

## The plan

**Phase 1 — done (this pass).** Spine A at full depth (11 files), Spine B compact
(10 files), five missing PDFs fetched, bib data verified against Crossref.

**Phase 2 — done.** The second ring of Spine A: 13 entries, 11 PDFs fetched.
Not obtained: [JLR26] arXiv 2601.10047 (404).

**Phase 5 — done.** The two tables, in `_tables/`.

**Phase 3 — done.** The list-decoding ring, 7 grouped entries.

**Phase 4 — done.** All fifteen undigested PDFs identified; see
`INVENTORY_local_shelf.md`. Two promoted to full entries, four folded into
existing ones, nine identified as other threads of the repository.

**Phase 6 — done.** The transform layer ([BCS16], [CMS19], [CCH+]), the
commitment layer (Aurora, Brakedown, Blaze, Ligerito, ARC, TensorSwitch, Binius,
ECFFT II), the pruning/list-recovery ring, [AGGZ25], [KRS25], and Spine B's
prime-selection entry.

**Reading gaps — all closed.** Fifty-four items opened, fifty-four discharged.
Four primaries were not obtainable and are recorded with their reasons and their
secondary sourcing: [BKR10] (IEEE paywall — reproduced in [AGGZ25] §5),
[JLR26] (withdrawn), [HHM25] (unpublished, "to appear soon"), [Fis05] (Springer
only — sourced through [AY25] §1.1 and [ARU14] §8). Two items were closed as
*not needed* once read: Linnik's constant (C42 — [KKH26] uses a short-interval
density theorem, not a least-prime bound) and C45 (settled in substance by
[BFRW25] §2.5).

**What the tables became.**
  * `TABLE_1_deficit.txt` — `δ*` predicted by §9, by [CS25] Conj 3, by the Elias
    ceiling and by [DG25] eq. (3), at `ρ ∈ {½,¼,⅛,1/16}`, `n = 2^20`, two field
    settings. **Case B validated three independent ways** (see finding 25).
  * `TABLE_2_attacks.txt` — eleven attack constructions on one axis, the axis
    [CGHLL26] Remark 38 independently states in print.
  * `TABLE_3_protocol_chain.txt` — eleven links from a proximity gap to a
    deployed security number. Its top rung is now sourced: [BCS16] Thm 1.2 and
    [CMS19] Defs 8.3–8.5, with [CGHLL26] Thm 22 as the version carrying constants.

---

## How I would improve this beyond the brief

1. **Make §7 the deliverable, not §5.** Digests already exist for the local
   papers. What no file in the repository has is *"cite this, here, for this
   sentence"*. Every entry now carries it, and the two tables in Phase 5 are the
   same instinct pushed one step further — they are what a referee will construct
   if the paper does not.
2. **Two spines, not one.** `LANDING.md` is a complete map of the coding-theory
   literature and a blank page for the arithmetic. `THE_PROOF.md` is the reverse.
   A review that follows only `LANDING.md` would have missed that the proof's
   named inputs — Lucas, Kummer, Miller, Bass/Ennola — are uncited.
3. **Enumerate limitations as `L1…Ln`, including scope traps.** "Theorem 3 needs
   `d ≥ 2`", "[Kam26]'s `ρ < ½` is its own restriction", "Cor 1.7 is char 2
   only", "[ZW11] needs small index" — these are the errors that survive review
   and then get caught, and they are cheap to record once.
4. **Record read status honestly per file.** "§1 read, §§2–8 proofs not read" is
   more useful than a uniform claim of coverage, and it makes the next pass
   schedulable.
5. **Verify bibliographic data at source.** Every Spine B entry was checked
   against Crossref (Ennola is *J. Number Theory* **4** (1972) 236–247, not 1978;
   Apostol's resultant paper is *Math. Comp.* **29** (1975) 1–6, with the 1970
   PAMS companion for `Res(Φ_m,Φ_n)`).
6. **Track numbering drift explicitly.** "[BCI⁺20] Conjecture 1" is Conjecture
   8.4; "[BCI⁺20] Lemma 3" is KKH's own, proved in [BCHKS25] §6; "[ABF26] 4.7"
   changed between versions. Three separate miscitation traps, all now recorded
   in the files that would trigger them.
7. **Where the literature already names something the proof calls by a private
   name, say so.** `(G,r,q)`-useful families (Def C.3) for the gap condition;
   admissibility (Def 1.11) and `k`-subset sums for the R523 input; carries for
   delays; deep holes for the attack pair. Each is a one-sentence change that
   converts an apparently exotic construction into a recognisable one.
