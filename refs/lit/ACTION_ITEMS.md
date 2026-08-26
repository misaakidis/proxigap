# Action items from the literature review

Running list. Each item names the file that raised it. Status: `OPEN` / `DONE` /
`DECIDE` (needs your call, not mine).

---

## A. Things to fix in the repository's own documents

| # | item | source | status |
|---|---|---|---|
| A10 | **`LANDING.md` §12 lists [JLR26] arXiv 2601.10047 with no status.** The paper is **withdrawn**. Mark it, and cite [GG25] Thm 1.2 / Cor 4.10 for the folded-RS capacity result instead. | `jlr26_withdrawn.txt` | **OPEN** |
| A11 | **`LANDING.md` has no entry for [YZ26]** (arXiv 2605.07595) — a 2026 proximity-gaps paper that proves CA *without list decoding*, in syndrome space. `notes/lit_2026_proximity_papers.md` refers to a `refs/2605.07595v2.pdf` that is not in `refs/`; it is now in `refs/lit/_pdf/`. | `yz26_*.txt` | **OPEN** |
| A9 | **`refs/REFS_THE_LANDSCAPE.md`'s "W4" aim is dead.** It proposes capping [KKH26] by a matching *upper* bound on `E_α[\|L(α)\|]`. [BCHKS25] Lemma 6.1 is **tight** — the authors give the witness family (perfect `A`-th powers of degree-1 polynomials on `S = 𝔽_q`, `A \| q−1`). Mark it closed so no further effort goes there. | `bchks25_*.txt` §11 | **OPEN** |
| A1 | `LANDING.md` §11's picture prints `ε_mca ≤ O_ρ(n/(η⁵|𝔽|)) [Hab25; BCHKS25]`. [Hab25] Thm 2 is **quadratic** (`|E| ≤ (ℓ⁷/3)(ρn)²`) and its Remark 3 says so. Split: radius → [Hab25], error → [BCHKS25] Thm 1.5. | `hab25_*.txt` §7 | **OPEN** |
| A2 | `LANDING.md` §12 lists [Hab25], [GG25], [DG25], [GCXK25], [Jo26] as "not local". They are now local in `refs/lit/_pdf/`. Update the table. | `README.md` | **OPEN** |
| A3 | `LANDING.md` §12 cites [Jo26] as ePrint 2026/891. `refs/jo_eprint_2026-1432.pdf` is a **different paper** (2026/1432). Make sure the two are not conflated anywhere. | `jo26_*.txt` header | **OPEN** |
| A4 | "[ABF26] item 4.7" names different statements in different versions — Lemma 4.7 (factor `s`) in the version [Jo26] quotes, Theorem 4.7 (equality, citing [Jo26]) in the local `2026-680.pdf`. Pin the version wherever it is cited. | `jo26_*.txt` §4 | **OPEN** |
| A5 | `THE_PROOF.md` §9 states `c = H(μ)` "closed at R519"; commit `a64bf30` records `c = log₂(3)/2` with the `H(μ)` form retracted. The two documents disagree. | `README.md` finding 7 | **DECIDE** |
| A6 | `THE_PROOF.md` has **no bibliography at all**. Spine B supplies the entries; they need to be inserted at §2½, §3, §4, §7, §8, §9, §10, §11. | all Spine B files | **OPEN** |

## B. Things the paper must contain (raised by the review, not by me)

| # | item | source | status |
|---|---|---|---|
| B1 | **State which field the theorem is for.** Prime field (Case A of Table 1) vs deployed sextic-KoalaBear (Case B). By [ABF26] Lemma 2.21 = [BCFW25] Lemma D.3 the Elias ceiling is set by the **base** field, and the two cases differ by a factor ≈4 in the shortfall. One sentence in the theorem statement. Now corroborated by [FS25], which instantiates the same effect at deployed parameters and gets 2^−116.5. | `TABLE_1` Case B, `fs25_*.txt` | **OPEN** |
| B13 | **Quote [BCGM25]'s own statement of the barrier** in the introduction: "all known analyses that establish distance preservation for generators (including those in this paper) are limited by the list-decoding bound of the given code C." A 2026 paper naming the obstacle the work claims to pass. | `bcgm25_*.txt` L1 | **OPEN** |
| B14 | **Use [BCGM25]'s zero-evading frame.** Its Theorem 1 has the shape `ε_mca ≤ ε_ZE × overhead`. If the safety half reads `ε_mca ≤ census/|𝔽|`, the comparison is immediate and favourable — a census is a finer object than a zero-evading error. | `bcgm25_*.txt` | **DECIDE** |
| B15 | **Cite [BCGM25] §4's toolbox** (linear transformations, tensor products, matrix-vector composition) rather than redoing the batching bookkeeping by hand. Ties directly to B11. | `bcgm25_*.txt` | **OPEN** |
| B31 | **Cite [BBHR18a] Protocol 1 / [Hab22] §3.1 for the fold.** §5's parity split *is* the FRI fold at `a=2` and §4's involution tree *is* `ker(π)`. One sentence, and it establishes that the central operation is the deployed one. | `fri18_*.txt` §5 | **OPEN** |
| B32 | **Use [Hab22] §5.4 as the motivation paragraph.** No proximity statement beyond Johnson ⟹ no DEEP-ALI security beyond Johnson ⟹ the only route on offer ([BGKS20] Conj 21) is false. By a StarkWare/Polygon author. Pair with [ABF26] §6.4. | `hab22_*.txt` §7 | **OPEN** |
| B33 | **Answer "why smooth domains?" from the protocol side.** [BBHR18a]'s strictly-linear prover needs an FFT domain; the structure is imposed by the protocol, not chosen. §2½'s "smoothness means the fold exists" is the same fact from the other side. | `fri18_*.txt` L2 | **OPEN** |
| B34 | **Name the other levers, or the motivation overclaims.** STIR already delivers 1.25×–2.46× by rate-shifting; folded RS reaches capacity but the alphabet eats it; grinding gives ζ free bits. Say the levers compose. | `TABLE_3` | **OPEN** |
| B35 | **State the deployment scope in AIR terms** ([Hab22] §5.2): an AIR over an FFT domain `H`, blow-up `β = 1/ρ`, `k = \|H\|`, `\|D\| = β\|H\|` — not in the abstract language of "systems in use". | `hab22_*.txt` §7 | **OPEN** |
| B36 | **The ethSTARK grinding detail bears on the repo's algebraic-FS finding** (commit 4924046): ethSTARK grinds with **Blake2s**, non-algebraic, and only before FRI query selection. The risk analysis applies to systems using an *arithmetic* FS hash. That distinction is the difference between a live issue and a hypothetical. | `sta21_*.txt` | **OPEN** |
| B16 | **Be careful with S-two — and state the trade.** Its domain is the **circle** curve over `p = 2³¹−1`. [HLP24] App. A: the Johnson-radius CA theorems reach circle codes *verbatim, because they assume nothing about the evaluation domain*. **A smoothness-exploiting result has no such free ride.** Recommended sentence is drafted in `hlp24_*.txt` §"Relation". The general point — incumbents are weaker but portable, a smoothness-using theorem is stronger but not — is worth making explicitly. | `hlp24_*.txt`, `cghll26_*.txt` | **OPEN** |
| B37 | **[BCHKS25] §1.4.5 is the sharpest statement that the list half is not optional**: the AIR-to-proximity reduction's soundness is "truly governed by the list-decodability of `C` (for list size `q`)", with `Pr[…] ≤ O(L²k/q)` and the matching Ω(1/n) attack. Pair with Thm 1.9 for B8. | `bchks25_*.txt` §14 | **OPEN** |
| B38 | **[YZ26] Thm 3.3 re-derives the linear floor in syndrome language** ([ABF26] Lemma 4.16 / [BCIKS20] Remark 1.1(c)), and shows a *positive slack* `E⁺ > E` is necessary over constant-size alphabets. Worth citing when stating the trivial lower bound. | `yz26_*.txt` §3c | **OPEN** |
| B39 | **[BCHKS25]'s Siegel's-Lemma trick deliberately oversizes the error-locator** and restores the distance afterwards with the collinearity lemma. §§4/6's rung-and-gap bookkeeping is about locator degrees too — a comparison paragraph is cheap and situates the method. | `bchks25_*.txt` §13 | **OPEN** |
| B18 | **Cite [GYXK26] at §11 item 4.** It is the published arrow saying the *attack* side transfers from list decoding to MCA — which is what "the attack transfers verbatim" claims. Note its one-coordinate perturbation leaves the smooth family (its L1), which is both the caveat and an open question the paper could pose. | `gyxk26_*.txt` §5 | **OPEN** |
| B19 | **Name §4's gap condition as a moment subset sum constraint** alongside [ABF26] Def C.3. It makes the size of the §§8–9 census claim legible: an exact count for a system that is NP-complete in general. | `gottig_*.txt` | **OPEN** |
| B20 | **Cite [Siv10], not only [LL00], for §3's antichain** — THE_PROOF's sets are sets, and Sivek is the distinct-roots theorem. | `lamleung2000_*.txt` §2 | **OPEN** |
| B17 | **Say "three names, one object"** in the preliminaries: correlated agreement = line decodability [GG25] = collinearity of proximates [Hab24]. [KKH26]'s Related Work does this; reproduce it. | `hab24_*.txt` | **OPEN** |
| B2 | **The rate-independence question.** §9's `a*` does not depend on `ρ`; all three literature predictions do. Either explain why the census does not see `ρ`, or write the `H(μ_ρ)` per-rate bookkeeping that §11 item 5 already lists as unwritten. | `TABLE_1` Case A | **OPEN** |
| B3 | **Put the Elias/CS25 ceiling next to the ρ=½ tie-break.** §11 item 2 declares `a* ∈ {4097, 8193}` open; the ceiling sits at 4111 — *inside* that window. Whichever way the tie-break resolves, this computation belongs beside it. | `TABLE_1` Case A | **OPEN** |
| B4 | **Position the attack against [KKH26] explicitly**, itemised: same certificate (`e₁` of a small set), different arithmetic input (radix congruence vs resultant bound + Thorner–Zaman), different regime (concrete at fixed `n`, `|𝔽|` vs asymptotic `|𝔽| = poly(n)`). | `TABLE_2` §C | **OPEN** |
| B24 | **Frame the safety half as the structured answer to [YZ26]'s question** — "does one actually need the list-decoding theory of a code in order to prove a proximity gap for that code?" [YZ26] answers no for *random* codes; a census answers no for the *maximally structured* case. Cite in the **introduction**. Pair with [BCIKS20] Remark 5.1 and [Hab25] fn. 2 — three independent statements of the same open problem, from 2020, 2025, 2026. | `yz26_*.txt` §7(i) | **OPEN** |
| B25 | **Write the [YZ26] correspondence table**: syndromes ↔ the GRS dual of §2¾; low-weight witness matrix ↔ the gapped locator of §4; rank-reduction ↔ `rank M(S)` and §5's resultant; union bound over a random parity-check matrix ↔ an exact census. **Highest-value expository paragraph available to the safety half.** | `yz26_*.txt` §7(ii) | **OPEN** |
| B26 | **Use [YZ26]'s own explanation of why the smooth case needs an exact count.** For random linear codes the last step is a union bound; for random RS it is unavailable "because the parity-check matrix is structured" and [LMS25]'s local-profile theorem substitutes. A smooth domain has no randomness left, so neither substitute exists. **A third-party justification for computing a census rather than a probability.** | `yz26_*.txt` §7(iii) | **OPEN** |
| B28 | **The two-monomial template is the field's, not any one paper's.** Six constructions use it: [BCHKS25] §5 (char 2, `Λ(W)` of a subspace polynomial), [BCHKS25] §7 (prime, `z = s − Σeᵢ`), [KKH26] §2 and §3, [ABF26] Cor C.7, and R524. State it once as the common shape, then say what is different — only the arithmetic input. | `TABLE_2` §C1 | **OPEN** |
| B29 | **"Proximity gaps are not local properties" is stated in print by two independent 2026 papers** ([YZ26] §1.1, [GG25] §5.3) and is what stops the [LMS25] random-ensemble machinery from reaching them. A third-party statement of exactly the obstruction a deterministic census works around — worth quoting rather than asserting. | `lms25_*.txt` §5 | **OPEN** |
| B30 | **Compare shrinkage factors with [YZ26].** Its rank-reduction pays `(d−E)/d` per step, which → 0 as `ρ → 1−R`; that is where its ε-loss comes from. §10 says the fold's eigenvalue is ½, radius-independent. If that holds up, it structurally explains why one method stops at `1−R−ε` and the other reaches `1−ρ−a*/n`. | `yz26_*.txt` §7(ii-b) | **OPEN** |
| B27 | **State the [BCHKS25] Thm 1.9 / [YZ26] tension explicitly.** 1.9 says list bounds are a *prerequisite* past Johnson for RS; [YZ26] says list decoding is not needed as the *engine*. Compatible, but a reader will hear a contradiction unless both are stated. | `yz26_*.txt` §2 | **OPEN** |
| B21 | **The two-monomial witness pair is [BCHKS25] Theorem 7.1's**, not new to R524: Thm 7.1 takes `f = x^{n−ℓc}`, `g = x^{n−(ℓ+1)c}`; R524 takes `(x^{k+m}, x^k)`. Same shape, same degree-count farness, same `e₁` certificate. **Say so, and make the contribution the distinctness input** (`ord_p(r) = 256` vs `\|E^{(+ℓ)}\| ≥ a`). Presented as a new construction it invites the referee to find Thm 7.1. | `TABLE_2` §C3 | **OPEN** |
| B22 | **Trace the quotienting lineage** in one line: [BCHKS25] §6.2 quotients by a **point** (`x−α`); [KKH26] App. A quotients by a **coset** (`x^m − z^m`) — and the coset version is exactly what keeps the witness inside a smooth domain. | `TABLE_2` §C3c | **OPEN** |
| B23 | **[BCHKS25] Remark 7.3's Mersenne mechanism is signed binary positional arithmetic** (`G = ⟨−2⟩`, `e_i = (2b_i − 1)2^i`, `Σ e_i ≡ u`). That is structurally the same move as R523's radix congruence with `ord_p(r) = 256`. A comparison paragraph makes R523 look like a known technique applied at a new conductor, rather than an assumption. | `bchks25_*.txt` §12 | **OPEN** |
| B5 | **Claim the right novelty in the abstract.** Table 2 §C4: every proved prime-field/smooth-domain attack needs `|𝔽| = poly(n)`. A *concrete* attack at fixed `n` and fixed `|𝔽|` is what nobody has published — that, not the radius, is the differentiator. | `TABLE_2` §C4 | **DECIDE** |
| B6 | **Name §4's gap condition as a `(G,r,a−1)`-useful family** ([ABF26] Def C.3). One sentence; places the normal form inside a published framework. Also reproduce the C.6-vs-C.7 degree-window trap, which is why the wide window is mandatory at exact prize rates. | `abf26_*.txt` §13, `TABLE_2` §C5 | **OPEN** |
| B7 | **Frame the method against the incumbents' own open question.** [BCIKS20] Remark 5.1 and [Hab25] footnote 2 both ask whether the conclusion can be reached without function fields and power series. A proof that avoids them answers that. Strongest available framing, independent of radius. | `hab25_*.txt` §7 | **OPEN** |
| B8 | **Present the list half as *forced*, not extra.** [BCHKS25] Thm 1.9 says list bounds are a prerequisite past Johnson; [CS25] Thm 2 is the converse. §11 item 4 currently reads as an optional deliverable. | `bchks25_*.txt` §10 | **OPEN** |
| B9 | **Cite [Jo26] early** for why a base-code `δ*` is the right object (interleaving is free for MCA). Justifies the scope of the whole paper in one sentence. | `jo26_*.txt` §6 | **OPEN** |
| B10 | **Cite [DG25] Conjecture 5.1** for why the asymptotic refutations do not bite at fixed `ρ`, fixed `n`: its amendment restricts to families with relative rate and shortfall bounded below — which the prize menu is. | `dg25_*.txt` §8 | **OPEN** |
| B11 | **Reconcile the powers-of-γ batching ledger** (repo: "costs up to `log₂(l)` bits") with [Jo26]'s *exact* transfer for the univariate-powers generator. Same operation, two accountings. | `jo26_*.txt` §6 | **OPEN** |
| B12 | **Add a conventions paragraph.** `k` = degree vs dimension; `m` overloaded three ways; "capacity" = `δ_min` vs Elias radius; `δ` vs `θ`. Plus a private-vocabulary dictionary (delay = carry, slack = `m−a`, rung = gap+1). | `abf26_*.txt` §14 | **OPEN** |

## C. Reading gaps to close

| # | item | why | status |
|---|---|---|---|
| C1 | **[BCHKS25] §6** — the value-distribution lemma (KKH's "Lemma 3"). | `bchks25_*.txt` §11 | **DONE** — Lemma 6.1 + proof + the tightness remark now in `bchks25_*.txt` §11 |
| C2 | **[BCHKS25] §7** — the construction [KKH26] inherits. | `bchks25_*.txt` §12 | **DONE** — Thm 7.1 + all three instantiations + Remark 7.3 now in `bchks25_*.txt` §12 |
| C12 | **[BCHKS25] §5 and §8.3.** | `bchks25_*.txt` §§12b, 12c | **DONE** — §5's two-monomial char-2 construction, `Λ(W)`, Thm 5.1 (diversity); §8.3's ethSTARK attack (Lemma 8.4). Still unread: §§2–4 and §5's *proof* of Thm 5.1 (C18) |
| C18 | **[BCHKS25] §1.3.3 and §1.4.5** — the Siegel's-Lemma mechanism and the AIR-to-proximity framing. | `bchks25_*.txt` §§13–14 | **DONE** — including the deployed regime (δ≈0.75, q≈2^120, n≈2^20; 1/q negligible, 1/n noticeable). §§2–4 and §5.1–5.4 *proofs* still unread (C24) |
| C3 | **[GG25] §3** — curve-decodability. | `gg25_*.txt` §5b | **DONE** — Defs 3.1–3.2, Lemma 3.3, Thms 3.4–3.6, Remark 3.8, Cor 3.9 recorded. §§4–5 still unread (C15) |
| C15 | **[GG25] §§4–5.** | `gg25_*.txt` §5c | **DONE** — Lemma 4.1, Remarks 4.2–4.3, Algorithms 1–2, Def 4.4, Thm 4.5, Def 5.1, Props 5.3–5.4. **§5 states that curve-decodability does *not* fit the local-property framework.** §§4.3–4.4, 5.3–5.5 still unread (C23) |
| C4 | **[Hab25] — check for a newer version.** The note says a verbose update incorporating [BCHKS25]'s improvements "will be posted thereafter". Do not quote the error term without checking. | `hab25_*.txt` L2 | **OPEN** |
| C5 | **[DG25] §§2–5** proofs, in particular the controller expressions in Thms 3.10/3.16 — needed to make any finite-`n` use of the estimates rigorous. | `dg25_*.txt` header | **OPEN** |
| C6 | **[BCFW25] Appendix D** — Lemma D.3. | `bcfw25_*.txt` | **DONE** — Defs D.1–D.2, Lemma D.3 + full proof recorded; the Case B chain is now sourced end-to-end |
| C7 | **[FS25] §4.3** — the concrete instantiation. | `fs25_*.txt` | **DONE** — worked example and their Table 1 recorded; **independently validates Table 1 Case B at all four rates** |
| C16 | **[FS25] §§3.5–4.2** — the derivation. | `fs25_*.txt` | **DONE** — Lemma 3.5, **Cor 3.6** (the base-field step, now doubly sourced), Def 4.1, Construction 4.2, Lemmas 4.3/4.4 |
| C8 | **Disambiguate [BBHR18]**: the STARK paper (ePrint 2018/046, local) and the FRI paper (ICALP 2018) are both cited under that key. | `bbhr18_*.txt` bib | **OPEN** |
| C9 | **[JLR26]** — located. **It is WITHDRAWN** (arXiv 2601.10047, withdrawn by F. G. Jeronimo, v2 10 Jun 2026). | `jlr26_withdrawn.txt` | **DONE** |
| C10 | **[YZ26]** — located, fetched, read (§1). Yuan & Zhu, arXiv 2605.07595v2. **Syndrome-space, rank-reduction, no list decoding as engine.** | `yz26_syndrome_space_approach.txt` | **DONE** |
| C13 | **[YZ26] §1.2** — the syndrome reformulation, witness matrix, rank-reduction lemma, local-profile substitution. | `yz26_*.txt` §3b | **DONE** — and the §§2¾/5/7 correspondence is now written out precisely |
| C14 | **[LMS25]** — located, fetched, read (§1). Levi–Mosheiff–Shagrithaya, FOCS 2025, arXiv 2406.02238. | `lms25_local_equivalence.txt` | **DONE** |
| C17 | **[YZ26] §3** — the formal statements and proofs. | `yz26_*.txt` §3c | **DONE** — Lemmas 3.1/3.2 with proof, **Thm 3.3 (slack is necessary)**, Def 3.4, **Thm 3.5 (rank reduction, proved)**, Cor 3.6, Thm 3.7 |
| C22 | **[YZ26] §§4–6** — affine spaces, curves, and the random-RS local-profile step (Lemmas 6.4/6.5, Thm 6.6), plus Appendix A. | `yz26_*.txt` L5 | **OPEN** |
| C20 | **[HLP24] Appendix A.** | `hlp24_*.txt` | **DONE — and the answer reverses my earlier reading.** Thms 4/5 reach circle codes *for free because they make no assumption on the evaluation domain*. Appendix A performs **no transfer**; it observes none is needed. **A smoothness-using result therefore does *not* get a free ride.** |
| C21 | **[Hab22] §§3.3–3.5** (batching and the FRI soundness bounds) and **§4** (FRI as a PCS) — skimmed only. | `hab22_*.txt` | **OPEN** |
| C19 | **[LMS25] §6** — Thm 3.10 and **Prop 6.1**, the statement [YZ26] imports. | `lms25_*.txt` | **DONE** — §§2.3, 4, 7 still unread (C25) |
| C11 | **[GYXK26] §1.2/§1.3** — the method and the contrast with the quotienting route. | `gyxk26_*.txt` §§3, 3b | **DONE** — §1.2 describes the method completely; the §§2+ formal proofs add little and are deprioritised |
| C23 | **[GG25] §§4.3–4.4, 5.3–5.5** — curve decoding for subspace-design codes, and the V-decoding/local-property transfer for random linear, LDPC, RS and AEL codes. | `gg25_*.txt` | **OPEN** |
| C24 | **[BCHKS25] §§2–4 proofs** and **§§5.1–5.4** (the second-moment proof of Thm 5.1). | `bchks25_*.txt` §15 | **OPEN** |
| C25 | **[LMS25] §§2.3, 4, 7** — the LCL framework, the RLC threshold theorem, and the potential-function analysis. | `lms25_*.txt` L5 | **OPEN** |

## D. Phases still to run

| phase | scope | status |
|---|---|---|
| 1 | Spine A full depth (11), Spine B compact (10) | **DONE** |
| 5 | the two tables | **DONE** |
| 2 | second ring of Spine A — 13 entries, 11 PDFs fetched ([JLR26] not obtained, see C9) | **DONE** |
| 3 | list-decoding ring — 7 grouped entries | **DONE** |
| 4 | the 15 undigested local PDFs — all identified; see `INVENTORY_local_shelf.md` | **DONE** |
| — | **all five phases complete.** What remains is the reading gaps C1–C11 and the paper-facing items B1–B20. | — |
