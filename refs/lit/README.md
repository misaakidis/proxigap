# `refs/lit/` — the literature review for the paper

**Started 2026-08-26.** One plain-text file per publication, written so that the
paper can be drafted **without reopening the papers**. Source documents are
`LANDING.md` (the field's picture) and `THE_PROOF.md` (what the paper argues).

---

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
| `gg25_optimal_proximity_gaps.txt` | [GG25] | line-/curve-decodability; capacity for folded RS, multiplicity, random-domain RS, random linear/LDPC/AEL. **Defines the shape of the hole the prize's code sits in** |
| `dg25_distances_of_random_words.txt` | [DG25] | **Thm 2.5** (`err ≥ ((q−1)/q)·Pr[random word close]`) — domain- and characteristic-independent; sharp ball-volume estimates; eq. (3), a competing closed form for the deficit; and the §1.5 query table (the prize's value, quantified) |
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
| `cghll26_stwo_whitepaper.txt` | [CGHLL26] | the deployed system (`p = 2³¹−1`, **circle** domain — not a 2-power multiplicative coset) |
| `bcfw25_linear_time_accumulation.txt` | [BCFW25] | its **Lemma D.3** is [ABF26] Lemma 2.21: an extension code's list *is* the interleaved base code's list |
| `bbhr18_stark_and_the_fri_query_conjecture.txt` | [BBHR18] | origin of the **FRI query conjecture** and of the "factor ≈2 in argument size" claim |
| `ahiv17_ligero.txt` | [AHIV17] | the **collinearity lemma** (App. A) — final step of most CA theorems |
| `bks18_worstcase_to_averagecase.txt` | [BKS18] | double Johnson; the historical predecessor (venue is CCC 2018, not CCS) |

## Spine A, protocol layer — FRI, AIR, DEEP, and the deployed systems

Where a proximity-gap theorem turns into a security number. `_tables/TABLE_3_protocol_chain.txt`
is the dependency chain end to end.

| file | key | why it matters |
|---|---|---|
| `hab22_fri_summary_deep_ali_air.txt` | [Hab22] | **the connective tissue.** CA → FRI → PCS → DEEP-ALI → AIR, with error bounds at each step, and **§5.4 "Beyond the Johnson bound?"** — the prize question from the protocol side. Contains the fold in full |
| `fri18_fast_rs_iopp.txt` | [BBHR18a] | the protocol. Strictly-linear prover is **why the domain must be smooth**; the fold at `a=2` is §5's parity split verbatim |
| `sta21_ethstark_documentation.txt` | [Sta21] | the **toy problem**, its conjectured security `1/\|𝔽\| + ρᵗ`, grinding, and `λ ≥ min{ζ+Rs, log₂\|K\|}−1`. The baseline [BCHKS25] §8.3 beats |
| `hlp24_circle_starks.txt` | [HLP24] | **scope-critical**: S-two's domain is the *circle curve*, not a 2-power coset — but Appendix A transfers CA to circle codes, so the honest verdict is "applies after transfer", not "does not apply" |
| `stir24_shift_to_improve_rate.txt` | [ACFY24a] | the **other lever** on argument size — rate-shifting, already worth 1.25×–2.46× |

## Spine A, list-decoding ring

Phase 3. Grouped the way the field cites them; the full statements are already in
the `[ABF26]` entry §5, so these carry bib accuracy, limitations, and relation.

| file | covers | why it matters |
|---|---|---|
| `lms25_local_equivalence.txt` | [LMS25] | the probabilistic engine [YZ26] and [GG25] both run on — and the source of the caveat that **proximity gaps are not local properties**, so the transfer machinery cannot reach them |
| `yz26_syndrome_space_approach.txt` | [YZ26] | **Tier 1, was missing entirely.** Proximity gaps and CA **without list decoding as the engine** — a syndrome reformulation, a low-weight witness matrix, and a rank-reduction argument. Structurally what §2¾ and §5 do. Poses THE_PROOF's own question in print |
| `jlr26_withdrawn.txt` | [JLR26] | **withdrawn by the authors** — do not cite as a result; `LANDING.md` §12 lists it without status |
| `gyxk26_listdecoding_counterexamples_to_mca.txt` | [GYXK26] | **Tier 1, found on the local shelf.** List-decoding counterexamples ⟹ MCA error lower bounds, **constructively**, with explicit witness pairs and a structure-preserving version. Absent from `LANDING.md` |
| `st20_generalized_singleton_bound.txt` | [ST20], [BDG24], [AGL23] | the generalized Singleton bound `δ ≤ (ℓ/(ℓ+1))(1−ρ)`, and the **exponential-alphabet price** of attaining it |
| `random_rs_reaches_capacity.txt` | [BGM23], [GZ23], [AGL24], [AGGLZ25] | RS **does** reach capacity — on a *random* domain. The prize's domain is maximally structured; the whole difficulty is derandomisation |
| `folded_rs_subspace_designs_multiplicity.txt` | [GR08], [GK16], [GW13], [KSY14], [CZ25], [BCDZ26] | folded RS solves **both** challenges; the obstruction is economic (Table 9's size column, `s = O(1/η²)` inherent) |
| `ggr11_interleaved_lists.txt` | [GGR11] | the interleaved list bound — **degrades exactly where the prize lives**, and its tightness is open ([ABF26] §7.3) |
| `bad_words_for_structured_rs.txt` | [BKR06], [GHSZ02], [JH01], [CW07] | the pre-2026 negative results, with a **miss-table** showing exactly which gap [KKH26] closed |
| `kr26_survey_list_decoding_polynomial_codes.txt` | [KR26] | the 2026 survey — one citation to discharge the background |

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

`_pdf/` holds the sixteen papers fetched during this review that were not
previously local: [Hab25], [GG25], [DG25], [GCXK25], [Jo26], [BGKS20], [ACFY25],
[Zei24], [Hab24], [GKL24], [ZCF24], [BCGM25], [CGHLL26], [FS25], [BCFW25],
[BBHR18].

`_tables/` holds the Phase 5 deliverables: `TABLE_1_deficit.txt` (four published
predictions for `δ*`, side by side, at the four menu rates and two field
settings — validated by reproducing [ABF26] Table 9 to three decimals) and
`TABLE_2_attacks.txt` (eleven attack constructions on one axis).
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

**Reading gaps.** Seventeen of twenty-five discharged, including every one originally
named as highest-value. What remains is listed in `ACTION_ITEMS.md` — chiefly
[BCHKS25] §§6–7 (the value-distribution lemma and the construction [KKH26]
inherits), [GG25] §§3–5, and locating [YZ26] and [JLR26].

**Phase 5 — the two tables.** Not more entries: the two objects the paper needs
and does not have.
  * **The deficit table.** `δ*` predicted by §9, by [CS25] Conj 3, by [DG25]
    eq. (3), and by [ABF26] Table 9 — at `ρ ∈ {½,¼,⅛,1/16}`, `n = 2^20`,
    `log₂|𝔽| ∈ {186, 255}`.
  * **The attack-comparison table.** [KKH26] §2, [KKH26] App. A, [ABF26] Cor C.6,
    [ABF26] Cor C.7, [CS25] Cor 1, and R524 — columns: witness pair, certificate,
    arithmetic input, radius, field-size requirement, asymptotic or concrete.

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
