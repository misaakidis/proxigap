# Phase 4 — the undigested local shelf in `refs/`

Fifteen PDFs in `refs/` had no digest and no entry in `LANDING.md`. Identified by
reading page 1 of each. **Two were load-bearing for the prize and are now written
up; four more belong to Spine B; the rest are from other threads of the
repository and are out of scope for this review.**

## Promoted — written up in `refs/lit/`

| file | what it actually is | entry |
|---|---|---|
| `gyxk_2607.10572.pdf` | **[GYXK26] Gao–Yang–Xu–Kan, *List-Decoding Counterexamples Yield Lower Bounds on Mutual Correlated Agreement Error*** (arXiv 2607.10572, 12 Jul 2026). The converse of [GCXK25], by an overlapping team. Constructive, with explicit witness pairs; structure-preserving version for indexed code families; AG and RS corollaries. **Directly on the prize's question and absent from `LANDING.md`.** | `gyxk26_listdecoding_counterexamples_to_mca.txt` |
| `gottig-perez-privitelli_2401.06964.pdf` | **[GPP24] Göttig–Pérez–Privitelli, *An approach to the moments subset sum problem…*** (arXiv 2401.06964). The **moment subset sum problem** — pinning the first `m` power sums of a `k`-subset — which is [ABF26] Def C.3's `(G,r,m)`-useful family and THE_PROOF §4's gap condition. | `gottig_perez_privitelli_moment_subset_sum.txt` |
| `brakensiek-gopi-makam_2206.05256.pdf` | **[BGM23]**, *Generic Reed–Solomon Codes Achieve List-Decoding Capacity* (STOC 2023). | `random_rs_reaches_capacity.txt` |
| `lam-leung_math-9511209.pdf` | **[LL00]**, *On vanishing sums of roots of unity* (J. Algebra 224). | `lamleung2000_conwayjones1976_vanishing_sums.txt` |
| `zhu-wan_1101.0289.pdf` | **[ZW11]**, subset sums over multiplicative subgroups. | `zhuwan2011_liwan2008_subset_sums.txt` |
| `sivek_integers-2010-A31.pdf` | **[Siv10]** Sivek, *On vanishing sums of **distinct** roots of unity* (INTEGERS 10 (2010) #A31, 365–368). The **distinct-roots** refinement of Lam–Leung — which is the version a *pair-free* set needs. | folded into `lamleung2000_…txt` §2 |
| `dvornicich_zannier_2002_archiv_math.pdf` | **[DZ02]** Dvornicich–Zannier, *On sums of roots of unity* (Archiv der Math. 79). | cited in `lamleung2000_…txt` §1 |
| `mansfield-mudgal_2310.02950.pdf` | **[MM23]** Mansfield–Mudgal, *A quadratic Vinogradov mean value theorem in finite fields* (arXiv 2310.02950). Bounds `J_s(A)` = solutions of the **simultaneous linear + quadratic** system over `A ⊆ 𝔽_p`, `\|A\| ≪ p^{1/2}`. This is the **`m = 2` moment subset sum energy** — one rung above the additive energy. | cited in `gottig_…txt`, `zhuwan2011_…txt` |

## Out of scope for this review — other threads of the repository

Identified and left alone. None bears on the proximity prize; all belong to the
monodromy / exponential-sums / physics threads in `notes/`.

| file | what it is |
|---|---|
| `kt18_141.pdf` | Katz–Tiep, *Exponential sums, hypergeometric sheaves, and monodromy groups* |
| `10325400.pdf` | Katz–Tiep, *Hypergeometric sheaves and finite symplectic and unitary groups* |
| `fu_local_fourier_transformations.pdf` | Lei Fu, *Calculation of ℓ-adic Local Fourier Transformations* (math/0702436) |
| `laumon_1987_transformation_de_fourier.pdf` | Laumon, *Transformation de Fourier…* — the source Fu's paper computes against |
| `FKM_study_in_sums_of_products.pdf` | Fouvry–Kowalski–Michel, *A study in sums of products* |
| `1807.02721v3.pdf` | Lawrence–Venkatesh, *Diophantine problems and p-adic period mappings* |
| `2205.05705v2.pdf` | Pedraza–Russo–Svesko–Weller-Davies, *Computing spacetime* (Gravity Research Foundation essay) |
| `glstw_treepacking.pdf` | has a digest (`DIGEST_glstw_treepacking.md`) |
| `crystal_lecture_structure_and_symmetry.md` | repository-internal lecture notes |
| `cho26_universal_caps_v12.txt` | has a digest (`DIGEST_cho26_universal_caps.md`) |

**Recommendation:** leave the out-of-scope group in `refs/` but note in
`LANDING.md` §12 that `refs/` serves several threads, so absence from the §12
table does not mean a file is unused. The five Spine B files above should be
added to §12.

## 2026-08-26 — `LANDING.md` §12's "Not local" list, rechecked

The reread of `LANDING.md` re-tested every reference §12 lists as *"Not local
(cited above from the papers that quote them)"*. **Thirteen of them are now on
the shelf**, fetched during phases 2–6 and filed in `refs/lit/_pdf/` **by ePrint
number**, which is why a filename grep for the citation key finds nothing:

| §12 says "not local" | actually at |
|---|---|
| [GG25] 2025/2054 | `_pdf/2025-2054.pdf` |
| [Hab25] 2025/2110 | `_pdf/2025-2110.pdf` |
| [Hab24] 2024/1571 | `_pdf/2024-1571.pdf` |
| [DG25] 2025/2010 | `_pdf/2025-2010.pdf` |
| [GCXK25] 2025/870 | `_pdf/2025-870.pdf` |
| [GKL24] 2024/1810 | `_pdf/2024-1810.pdf` |
| [Zei24] 2024/1843 | `_pdf/2024-1843.pdf` |
| [ACFY25] (WHIR) 2024/1586 | `_pdf/2024-1586.pdf` |
| [BGKS20] (DEEP-FRI) 2019/336 | `_pdf/2019-336.pdf` |
| [CGHLL26] 2026/532 | `_pdf/2026-532.pdf` |
| [FS25] 2025/2197 | `_pdf/2025-2197.pdf` |
| [Jo26] 2026/891 | `_pdf/2026-891.pdf` |
| [BCGM25] 2025/2051 | `_pdf/2025-2051.pdf` |

[BKS18], [AHIV17], [ST20], [Eli57], [Joh62] and [AGL24] all have dedicated
entries: `bks18_worstcase_to_averagecase.txt`, `ahiv17_ligero.txt`,
`st20_generalized_singleton_bound.txt`,
`eli57_johnson62_the_classical_radii.txt` (covers both [Eli57] and [Joh62]) and
`random_rs_reaches_capacity.txt` ([AGL24]).

**What is genuinely still not local**, and is the list worth keeping in §12:

| ref | why | status |
|---|---|---|
| **[JH01]** Justesen–Høholdt, IEEE-IT 47(4):1604–1609, 2001 | **confirmed closed access everywhere** — OpenAlex `oa_status: closed`, no repository full text; Crossref's only link is an IEEE staging PDF returning 418; DTU Orbit search returns 403 | **C56 mostly discharged by substitute.** Chasing it produced the [GHSZ02] primary (`ghsz02_combinatorial_bounds_list_decoding.txt`), which is [JH01]'s reference [16] and reports both of the things wanted: the counting bound appears **two-sidedly, with proof**, as [GHSZ02] Lemma 19, and §II-B states the positive result — MDS families with `Rad(C,c) ≤ 1−√(1−δ)`, the q-ary Johnson radius, for every constant `c`. Only [JH01]'s *"certain values of δ"* remain unknown (C58). |
| **[Gur02]** Guruswami, *Limits to list decodability of linear codes*, STOC 2002, 802–811 | ACM-only | **C57 done at abstract depth** — proves [GHSZ02] Conjecture 9 under **Artin's primitive-root conjecture**. Not needed as a primary. |
| **[GS03]** Guruswami–Shparlinski, *Unconditional proof of tightness of Johnson bound*, SODA 2003, 754–755 | ACM-only, 2 pp. | **C57 done at abstract depth** — removes Artin, giving `L(δ) ≤ J(δ)+γ₀` unconditionally. Binary linear codes only. Not needed as a primary. |
| **[BKR10]** | paywalled | reproduced in [AGGZ25] §5; recorded as unobtainable |
| **[JLR26]** | withdrawn by the authors | recorded as unobtainable |
| **[HHM25]** | unpublished | recorded as unobtainable |
| **[TZ24]** Math. Z. 306(3) | not fetched | needed only if a constant is quoted (C43) |

Note the same caveat as the recommendation above: this is a note *about* §12, not
an edit to it.

## The one follow-up this sweep generated

`gyxk_2607.10572.pdf` §1 cites **[YZ26]** — "a syndrome-space approach for
random linear codes" — which appears nowhere in `LANDING.md` or in any entry
here. Tracked as ACTION_ITEMS C10.
