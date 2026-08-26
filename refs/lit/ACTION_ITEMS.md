# Action items from the literature review

Running list. Each item names the file that raised it. Status: `OPEN` / `DONE` /
`DECIDE` (needs your call, not mine).

---

## A. Things to fix in the repository's own documents

| # | item | source | status |
|---|---|---|---|
| A1 | `LANDING.md` §11's picture prints `ε_mca ≤ O_ρ(n/(η⁵|𝔽|)) [Hab25; BCHKS25]`. [Hab25] Thm 2 is **quadratic** (`|E| ≤ (ℓ⁷/3)(ρn)²`) and its Remark 3 says so. Split: radius → [Hab25], error → [BCHKS25] Thm 1.5. | `hab25_*.txt` §7 | **OPEN** |
| A2 | `LANDING.md` §12 lists [Hab25], [GG25], [DG25], [GCXK25], [Jo26] as "not local". They are now local in `refs/lit/_pdf/`. Update the table. | `README.md` | **OPEN** |
| A3 | `LANDING.md` §12 cites [Jo26] as ePrint 2026/891. `refs/jo_eprint_2026-1432.pdf` is a **different paper** (2026/1432). Make sure the two are not conflated anywhere. | `jo26_*.txt` header | **OPEN** |
| A4 | "[ABF26] item 4.7" names different statements in different versions — Lemma 4.7 (factor `s`) in the version [Jo26] quotes, Theorem 4.7 (equality, citing [Jo26]) in the local `2026-680.pdf`. Pin the version wherever it is cited. | `jo26_*.txt` §4 | **OPEN** |
| A5 | `THE_PROOF.md` §9 states `c = H(μ)` "closed at R519"; commit `a64bf30` records `c = log₂(3)/2` with the `H(μ)` form retracted. The two documents disagree. | `README.md` finding 7 | **DECIDE** |
| A6 | `THE_PROOF.md` has **no bibliography at all**. Spine B supplies the entries; they need to be inserted at §2½, §3, §4, §7, §8, §9, §10, §11. | all Spine B files | **OPEN** |

## B. Things the paper must contain (raised by the review, not by me)

| # | item | source | status |
|---|---|---|---|
| B1 | **State which field the theorem is for.** Prime field (Case A of Table 1) vs deployed sextic-KoalaBear (Case B). By [ABF26] Lemma 2.21 the Elias ceiling is set by the **base** field, and the two cases differ by a factor ~4 in the shortfall. One sentence in the theorem statement. | `_tables/TABLE_1_deficit.txt` Case B | **OPEN** |
| B2 | **The rate-independence question.** §9's `a*` does not depend on `ρ`; all three literature predictions do. Either explain why the census does not see `ρ`, or write the `H(μ_ρ)` per-rate bookkeeping that §11 item 5 already lists as unwritten. | `TABLE_1` Case A | **OPEN** |
| B3 | **Put the Elias/CS25 ceiling next to the ρ=½ tie-break.** §11 item 2 declares `a* ∈ {4097, 8193}` open; the ceiling sits at 4111 — *inside* that window. Whichever way the tie-break resolves, this computation belongs beside it. | `TABLE_1` Case A | **OPEN** |
| B4 | **Position the attack against [KKH26] explicitly**, itemised: same certificate (`e₁` of a small set), different arithmetic input (radix congruence vs resultant bound + Thorner–Zaman), different regime (concrete at fixed `n`, `|𝔽|` vs asymptotic `|𝔽| = poly(n)`). | `_tables/TABLE_2_attacks.txt` §C | **OPEN** |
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
| C1 | **[BCHKS25] §6** — the value-distribution lemma. It is the actual home of the only probabilistic step in the KKH attack (KKH's "Lemma 3", misattributed to [BCI⁺20]), and the published thing §2¾'s bridge should be compared against. | `bchks25_*.txt` §11 | **OPEN** |
| C2 | **[BCHKS25] §7** — the construction [KKH26] inherits. Needed for the attack positioning (B4). | `bchks25_*.txt` §11 | **OPEN** |
| C3 | **[GG25] §§3–5** — line-/curve-decodability proofs. Needed if the paper claims a relationship between §2¾ and Def 3.1. | `gg25_*.txt` header | **OPEN** |
| C4 | **[Hab25] — check for a newer version.** The note says a verbose update incorporating [BCHKS25]'s improvements "will be posted thereafter". Do not quote the error term without checking. | `hab25_*.txt` L2 | **OPEN** |
| C5 | **[DG25] §§2–5** proofs, in particular the controller expressions in Thms 3.10/3.16 — needed to make any finite-`n` use of the estimates rigorous. | `dg25_*.txt` header | **OPEN** |

## D. Phases still to run

| phase | scope | status |
|---|---|---|
| 1 | Spine A full depth (11), Spine B compact (10) | **DONE** |
| 5 | the two tables | **DONE** |
| 2 | second ring of Spine A: [BGKS20], [BKS18], [AHIV17], [ACFY25] WHIR, [Zei24], [Hab24], [GKL24], [ZCF24] BaseFold, [BCGM25], [CGHLL26], [FS25], [BCFW25], [JLR26] | **NEXT** |
| 3 | list-decoding ring: [ST20], [AGL24], [BGM23], [GZ23], [CZ25], [GK16], [GR08], [GGR11], [BKR06], [GHSZ02], [JH01], [CW07], [BDG24], [KR26] | OPEN |
| 4 | the 15 undigested local PDFs in `refs/` — keep-or-drop, then digest the keepers | OPEN |
