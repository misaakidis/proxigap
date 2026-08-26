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

`_pdf/` holds the five papers fetched during this review that were not previously
local: [Hab25], [GG25], [DG25], [GCXK25], [Jo26].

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

---

## The plan

**Phase 1 — done (this pass).** Spine A at full depth (11 files), Spine B compact
(10 files), five missing PDFs fetched, bib data verified against Crossref.

**Phase 2 — the second ring of Spine A.** Cited in `LANDING.md`, load-bearing for
the related-work section, not yet local:
[BGKS20] DEEP-FRI 2019/336 · [BKS18] · [AHIV17] Ligero · [ACFY25] WHIR 2024/1586
· [Zei24] Khatam 2024/1843 · [Hab24] 2024/1571 · [GKL24] 2024/1810 · [ZCF24]
BaseFold · [BCGM25] 2025/2051 · [CGHLL26] S-two 2026/532 · [FS25] 2025/2197 ·
[BCFW25] 2025/753 · [JLR26] arXiv 2601.10047. Same schema, medium depth
(bib / claim / limitation / relation). ~2 passes.

**Phase 3 — the list-decoding ring.** [ST20] · [AGL24] · [BGM23] · [GZ23] ·
[CZ25] · [GK16] · [GR08] · [GGR11] · [BKR06] · [GHSZ02] · [JH01] · [CW07] ·
[BDG24] · [KR26] (the recent survey). Mostly one-paragraph entries keyed to
`LANDING.md` §5; the exceptions are [ST20] and [CZ25].

**Phase 4 — close the undigested local shelf.** Fifteen PDFs in `refs/` have no
digest and are unreferenced by `LANDING.md`; several are Spine B
(`dvornicich_zannier`, `sivek`, `mansfield-mudgal`, `lam-leung`, `zhu-wan`,
`brakensiek-gopi-makam`, `gyxk_2607.10572`). Decide keep-or-drop, and digest the
keepers.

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
