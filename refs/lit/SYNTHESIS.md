# Synthesis — what the literature says, and what it cannot be made to say

**2026-08-26.** A reading of the 69-entry corpus in `refs/lit/` (85 PDFs) as a single argument,
written to be used when drafting the paper. `README.md` is the index and the findings
ledger; `ACTION_ITEMS.md` is the to-do; this file is the *view from above* — what the
field collectively holds, where it disagrees with itself, where `THE_PROOF.md` lands in
it, and — §7 — the honest register of everything that could not be retrieved and what
each omission costs.

Nothing here corrects `THE_PROOF.md` or `LANDING.md`; where the literature bears on a
claim, that is said as positioning, not as an audit.

---

## 1. The shape of the problem, in the field's own terms

Everything in this corpus is organised by one picture: a **ladder of radii** for a code
of rate `ρ`, and a **ladder of soundness notions** stacked on top of it.

```
    0 ────── (1−ρ)/2 ──────── 1−√ρ ─────────── r_E ──────────── 1−ρ ────── 1
             unique           Johnson          Elias             capacity
             decoding                          ρ = 1−H_q(r_E)    (= δ_min)

             ├─ proven ──────────────┤├─ conjectural ─┤├─ counting attacks ─┤
```

- **Unique decoding** `(1−ρ)/2` — lists of size 1, everything classical.
- **Johnson** `1−√ρ` — constant lists for *any* code, from distance alone. The last
  radius that is unconditional and structure-blind.
- **Elias** `r_E`, where `ρ = 1 − H_q(r_E)` — the **annealed** threshold: the radius at
  which the *expected* number of codewords in a ball crosses 1. Above it, first-moment
  counting produces crowded balls.
- **Capacity** `1−ρ` — the code's own distance for an MDS code, and the ceiling for
  correlated agreement.

Three soundness notions sit on that ladder, and the field's own summary is
`ε_pg ≤ ε_ca ≤ ε_mca`, **with all converses unknown** ([ABF26] §2). The prize's two
Grand Challenges are both two-sided and both about the *mutual* notion, which is the
strongest and least understood of the three.

A fourth axis, less often named, cuts across all of it: **which code, and which
evaluation domain.** Random domains, generic RS, folded RS, multiplicity codes and
smooth-domain RS behave differently, and almost every apparent contradiction in this
literature dissolves once the domain is named.

---

## 2. Five things the literature actually agrees on

**(1) Johnson is safe, and nothing beyond it is unconditional.**
[Hab25] gives mutual correlated agreement for RS **up to the Johnson radius** — the
incumbent positive result for the prize's exact code. [BCIKS20] and [BCHKS25] carry the
proximity-gap machinery to the same place by a different route. Above Johnson, every
positive statement in the corpus is either conjectural ([BCIKS20] Conj 8.4, [CS25]'s
entropy-form repairs, [CGHLL26] Conjectures 1–2) or bought with a structural change to
the code (folding, multiplicity, randomisation).

**(2) Structure hurts; randomness helps; the alphabet is the hinge.**
This is the oldest and most stable fact in the corpus, and it is *older than anyone
cites it as being*: [JH01]'s 2001 abstract already says RS is "limited by worst case
codeword configurations, but that with randomly chosen codes over large alphabets, more
errors can be corrected." Twenty-four years later the same sentence is [BGM23], [AGL24],
[AGGZ25] on the positive side and [BKR06], [GHSZ02], [KKH26] on the negative — with the
large-alphabet qualifier surviving verbatim as [AGL24]'s `|𝔽| ≥ n + k·2^{10ℓ/η}`.

**(3) The counting bound is the boundary, and it is not slack.**
The threshold `C(n,a)/q^{a−k} < 1` is due to [JH01], used by [CW04] to define `ĝ`, and
proved **two-sidedly** by [GHSZ02] Lemma 19: `(1/e)·C(n,a)q^{k−a} ≤ E_x[|B(x,n−a)∩C|] ≤
C(n,a)q^{k−a}` for any MDS code with `n < q+k−1`. At `n = 2²⁰`, `q = 2³¹−1` the entire
factor-of-`e` gap is worth **0.05 of one integer rung** (≈`5·10⁻⁸` in relative radius).
And that threshold *is* `r_E`: bisecting the binomial gives 0.467838 / 0.722516 /
0.855803 / 0.925117 at `ρ` = ½ / ¼ / ⅛ / 1/16, matching `_tables/TABLE_1_deficit.txt`
Case B computed from `ρ = 1 − H_q(r_E)` at every decimal. Two definitions, forty-four
years apart, one number.

**(4) The prize's cell was reached exactly once, in 2026.**
The miss-table in `bad_words_for_structured_rs.txt` is the cleanest statement of this:
[BKR06] needs extension fields and the full domain; [GHSZ02] Cor 20 needs `n = q` (a
domain that *cannot* be smooth, since `n ∤ q−1`) and rate → 0; [JH01] needs constant
block length; [CW04] is about algorithms, not combinatorics. **[KKH26] — prime fields,
smooth domains, constant rate, growing `n` — is the only construction in the prize's own
cell**, with [Kam26] as its explicit-constants companion.

**(5) The field is routing around the problem rather than solving it.**
Blaze's RAA codes, SwitchFold's quasi-Abelian codes and Bolt's "proof-system friendly"
code are three new families in eighteen months, introduced because RS proximity theory
is the bottleneck — at the cost of codes whose own proximity properties are unproven.
[BMMS25b]'s matching `Ω(λ)` lower bound for constant-rate codes says how much of that
detour is honest ceiling and how much is avoidable.

---

## 3. Four live seams — where the literature disagrees with itself

**(a) Is the general-code ceiling Johnson or capacity?**
[GHSZ02] Conjecture 9 says the *worst* code of a given distance list-decodes exactly to
the Johnson radius and no further — and in the binary linear world this is now
essentially a theorem: [Gur02] under Artin's primitive-root conjecture, [GS03]
unconditionally up to an additive `γ₀`. Against that, the capacity results
([BGM23], [AGL24], [ST20]'s generalized Singleton) say the *best* code of a rate reaches
`1−ρ`. **These do not contradict each other — they are answers to different questions,
and [GHSZ02] built the vocabulary for the distinction in 2002:** `U_ℓ(R) = sup{Rad(C,ℓ) :
rate ≥ R}` versus `L_ℓ(δ) = inf{Rad(C,ℓ) : Δ(C) ≥ δ}`. The prize fixes one structured
family and asks for its radius — an `L`-question. The capacity literature answers the
`U`-question. That is precisely why the capacity results are existential and do not
transfer, and saying so with a 2002 citation is worth a paragraph.

**(b) Are proximity gaps a "local property"?**
The corpus recorded, for a while, that [GG25] says they are not. **It does not, and §6
retracts §5's obstruction** — the real obstruction is the pairwise-distinctness clause of
[LMS25] Def 2.26. [YZ26] and [LMS25] independently do state that proximity gaps and
correlated agreement are not local properties, so the random-ensemble transfer machinery
does not reach them; that is the accurate form of the claim, and it is the reason the
smooth deterministic case resists every existing probabilistic method. This one is
recorded as a live citation hazard, not a settled fact — see §6.

**(c) How tight is interleaving?**
[ABF26] §7.3 poses it as open. [GGR11] Thm 2.5 answers a neighbouring version: for
*any* code, the list-decoding **radius** is unchanged under `m`-wise interleaving, with
`ℓ(C^⊙m, η) ≤ C(b+r,r)·ℓ(C,η)^r` **independent of `m`** — but only strictly inside the
distance, since `ℓ(C^⊙m, δ) ≥ 2^m` at the boundary. So the interleaved list is constant
below `δ` and exponential in `m` exactly at it. The prize's attack band sits against that
boundary, and [Jo26]'s interleaving-stability results are the modern continuation.

**(d) Do the deployed systems run above Johnson?**
Both answers are correct and the columns must be named. S-two's **Table 5** is the proven
configuration, confined by construction to `θ ∈ [δ/2, 1−√(1−δ))` — at or below Johnson.
S-two's **Table 6** is the *conjectured* configuration, running at `θ` just under the
Elias radius: at `ρ = ⅛`, `θ ≈ 0.841` against a Johnson radius of 0.646 and `r_E =
0.855`. So a deployed system already publishes a configuration above Johnson, on
Conjectures 1–2. Any scope claim about "systems in use" should name the column.

---

## 4. The chronology that makes the best related-work section

The single most useful thing this review found is that the modern framing is
twenty-five years old, and the arc is citable end to end:

| year | what happened |
|---|---|
| 1957–62 | [Eli57] introduces list decoding; [Joh62] gives the structure-blind radius. The two radii the whole field still lives between. |
| 2001 | **[JH01]** re-initiates combinatorial bounds for list decoding (so [GHSZ02] §I). Gives the averaged counting bound `C(n,g)/q^{g−k}`, an upper bound on the radius for constant lists, MDS families where **Johnson is tight for constant lists**, and — in its abstract — the structured-vs-random dichotomy with the large-alphabet qualifier. |
| 2002 | **[GHSZ02]** builds the `U`/`L` vocabulary, proves the counting bound two-sidedly (Lemma 19), and conjectures Johnson tight for the worst code of a distance (Conj 9). **[Gur02]** proves Conj 9 under Artin. |
| 2003 | **[GS03]** removes the assumption, up to an additive constant. |
| 2004–08 | **[CW04]/[CW07]** turn the counting threshold into a discrete-log hardness reduction and name the open window between Johnson and `ĝ` — *the same window this corpus is about*. **[CW08]** removes the rate → 0 restriction. |
| 2006 | **[BKR06]** — superpolynomial lists below Elias for RS over binary extension fields, via subspace polynomials. |
| 2018–20 | **[BKS18]**, **[BCIKS20]** — proximity gaps as a protocol primitive; Conjecture 8.4. **[ST20]** — generalized Singleton. |
| 2023–25 | Random/generic RS reach capacity ([BGM23], [AGL24], [AGGZ25]). [Hab25] — MCA up to Johnson. [CS25] refutes the original conjectures and proposes entropy-form repairs. [GG25], [GCXK25], [GYXK26] — the equivalence and its converse. |
| 2026 | **[KKH26]** reaches the prize's cell. **[ABF26]** poses the two Grand Challenges. |

Two sentences of related work, twenty-five years of range: *Justesen and Høholdt observed
in 2001 that Reed–Solomon codes are limited by worst-case codeword configurations while
randomly chosen codes over large alphabets are not, and Guruswami–Håstad–Sudan–Zuckerman
conjectured the following year that the Johnson radius is exactly where bounded lists stop
for the worst code of a given distance. Both statements are still the state of the art;
the Proximity Prize is the request to make them quantitative on smooth domains.*

---

## 5. Where `THE_PROOF.md` sits in this

Positioning only — offered as material for §1 and §11, not as a correction.

1. **`δ* = 1−ρ−a*/n` is an `L`-side answer**, which is the rarer and harder kind. The
   corpus's positive literature is almost entirely `U`-side, so the natural comparison
   set is small: [Hab25] (proven, Johnson), [KKH26] (attack, near capacity), and the
   conjectural columns of the deployed systems. That is a short and favourable list.
2. **The scope sentence gets stronger, not weaker, when Conjecture 9 is named.** Being
   above Johnson is not "strengthening a classical guarantee" against a neutral
   background; it is claiming that RS on a smooth domain escapes a ceiling that is a
   theorem over `𝔽₂` and a conjecture-plus-MDS-instance over large alphabets. The
   burden that creates is exactly what the two-sidedness of `δ*` is for.
3. **The relation to `r_E` is rate-dependent, and the corpus has it pinned four ways.**
   `δ*` sits *above* the Elias radius only at `ρ = ½` (by `1.4·10⁻⁵`, with `a* = 4097`;
   `a* = 8193` clears it) and below at ¼, ⅛, 1/16. `TABLE_1`'s Case B is now confirmed
   by: the entropy definition, S-two's published `log₂(1−r_E)` column, the binomial
   bisection of §2(3), and [GHSZ02] Lemma 19's factor-of-`e` sandwich bounding how far
   the two can ever separate.
4. **The fold has ancestors worth acknowledging.** The power map onto a multiplicative
   subgroup (`ψ : x ↦ x^m`) is [ABF26] Def C.3's machinery, [KKH26]'s engine, and —
   surprisingly — [GHSZ02] Lemma 14's construction in 2002, where codewords `P(x) =
   R(x)^p` are forced into `S ∪ {0}`. And [GHSZ02] Thm 13 gets a **sum-free
   multiplicative subgroup out of BCH minimum distance** rather than out of cyclotomy —
   an entirely different route to §4's gap condition than Spine B's Lam–Leung / Sivek /
   Zhu–Wan line.
5. **`§2¾`'s GRS dual is the textbook dual.** The multipliers `1/V_D'(x)` are the
   standard GRS duality multipliers, becoming `x/n` on `μ_n`. That is a feature for the
   write-up: the bridge is classical, and can be cited rather than derived.
6. **One free explanation.** [GHSZ02] §II-B: any code above the Gilbert–Varshamov bound
   has an *exponential* expected number of codewords within its own minimum distance of
   a random word. RS is MDS, hence maximally above GV. **That is a one-line reason the
   attack band hugs `1−ρ`**, costing no new machinery: Singleton-extremality *is*
   ball-crowding at the distance radius.

---

## 6. Citation hygiene — the traps this review actually fell into

Recorded because each of these cost time, and each would cost a referee's confidence.

- **PDF text layers drop fraction bars.** [CW04]'s `C(n,g)/q^{g−k}` extracts as
  `C(n,g)·q^{g−k}` — same symbols, inverted relation, and the wrong one *increases* in
  `g` so no threshold exists. This corpus carried the wrong form for weeks; `LANDING.md`
  had it right. **Check every displayed quotient against the rendered page.** The same
  hazard is live right now in [GGR11] Thm 2.5's `r`, whose log base the extraction loses.
- **Attribution drifts upward.** The `ĝ` bound is [JH01]'s, not Cheng–Wan's. [CW04] says
  so explicitly and no downstream paper repeats it.
- **`[CW07]` and `[CW04]` are one paper**; `[CW08]` is a different, later one that removes
  the rate → 0 restriction and appears in `LANDING.md` not at all. Pick one label for the
  first before the bibliography freezes and add the second.
- **[JLR26] is withdrawn** (arXiv 2601.10047, "withdrawn by Fernando Granha Jeronimo", no
  PDF). Do not repeat [ABF26]'s "independently in part [JLR26]" parenthetical without
  marking it; cite [GG25] Thm 1.2 / Cor 4.10 instead.
- **[GG25] §6 retracts §5.** The corpus asserted the retracted version for a while.
- **[BKS18] is CCC 2018, not CCS** — [ABF26]'s citation key has the venue wrong.
- **`k` and `ρ` differ across the primaries.** [BCIKS20]: degree ≤ `k`, dimension `k+1`,
  `ρ = (k+1)/n`. [ABF26]/[CS25]: dimension `k`, `ρ = k/n`. [KKH26]: degree ≤ `k`. And
  `m` means interleaving degree, GS multiplicity, or coset size depending on the paper.
- **"Capacity" is overloaded**: in this literature it usually means `δ_min ≈ 1−ρ`, not
  the list-decoding capacity `H_q^{-1}(1−ρ)`. Both usages appear in papers this corpus
  cites side by side.
- **Local PDFs are filed by ePrint number**, so a grep for a citation key finds nothing.
  `LANDING.md` §12's "Not local" list is stale for that reason — 13 of its entries are on
  the shelf.

---

## 7. The papers that could not be retrieved

Three categories, kept separate because they cost different things. **Category A is the
only one that represents a failure**; B is a deliberate convention; C is a depth choice.

### A. Sought and genuinely unobtainable

| ref | what it is | why it failed | what stands in for it | what is still missing |
|---|---|---|---|---|
| **[JH01]** Justesen–Høholdt, *Bounds on list decoding of MDS codes*, IEEE-IT 47(4):1604–1609, 2001 | **The most valuable unretrieved paper in the corpus.** Origin of the `C(n,g)/q^{g−k}` threshold; an upper bound on the radius for constant-size lists; MDS families where Johnson is tight; the structured-vs-random dichotomy. | Closed access at every route tried: OpenAlex `oa_status: closed`, `any_repository_has_fulltext: false`; Crossref's only link is an IEEE staging PDF returning 418; DTU Orbit's search returns 403; no ISIT/preprint version located. | **[GHSZ02]**, which is its reference [16] and reports it twice (§I for the historical role, §II-B for `Rad(C,c) ≤ 1−√(1−δ)`); **[CW04]** for the counting bound and the positive direction; the publisher's abstract for the dichotomy. Between them the *content* is covered. | Its **"certain values of δ"** — the parameter window in which its MDS families make Johnson tight. If the prize's menu rates fall inside it, [JH01] constrains the Grand List-Decoding Challenge directly. Tracked as **C58**, and it is the one open question in this corpus that no secondary can answer. |
| **[BKR10]** Ben-Sasson–Kopparty–Radhakrishnan, IEEE-IT 56(1):113–120, 2010 (journal version of [BKR06]) | The subspace-polynomial limits to list decoding RS over binary extension fields. | IEEE paywalled. | The FOCS'06 version's statements via [ABF26] §3.2, [BCHKS25] §5, [CGHLL26] A.5; and **[AGGZ25] §5 reproduces the result**. | Nothing load-bearing. The journal version is retitled ("Limits to..."), which matters only for the bibliography. |
| **[JLR26]** Jeronimo–Liu–Rajpal, *Optimal Proximity Gap for Folded Reed–Solomon Codes via Subspace Designs*, arXiv 2601.10047 | Would have been a folded-RS proximity-gap result. | **Withdrawn by the authors**; arXiv states "No PDF available". Verified. | [GG25] Thm 1.2 / Cor 4.10 (= [ABF26] Thm 4.14) covers the folded-RS capacity-regime statement and is not withdrawn. | Nothing — but the *citation* is a live hazard (§6). |
| **[HHM25]** Haböck–Hamelink–Milson, *Lifted FRI: A uniform multi-domain polynomial commitment scheme* | S-two §6 says lifted FRI makes **cross-domain correlated agreement free**, which would remove a layer of the multi-table analysis and Remark 23's unproved mixed-domain Merkle extractor with it. | **Not yet public** — S-two's own reference list says "to appear soon". | Nothing. | Everything. This is the one unretrieved paper that could *change* the analysis rather than just support it. Worth watching for. |
| **[Gur02]** Guruswami, *Limits to list decodability of linear codes*, STOC 2002, 802–811 | Proves [GHSZ02] Conjecture 9 under **Artin's primitive-root conjecture**. | ACM DL only; ECCC and author-page routes did not resolve. | The published abstract, which names the result and the hypothesis. | The proof, and whether its argument is binary-only. Superseded in practice by [GS03]. |
| **[GS03]** Guruswami–Shparlinski, *Unconditional proof of tightness of Johnson bound*, SODA 2003, 754–755 | Removes Artin: `L(δ) ≤ J(δ) + γ₀` unconditionally, `γ₀` "a very small absolute constant". | ACM DL only. Two pages. | The published abstract. | The value of `γ₀`. If the paper ever quotes the Johnson-tightness result numerically, this is needed. |
| **[Fis05]** Fischlin, *Communication-Efficient Non-Interactive Proofs of Knowledge with Online Extractors*, CRYPTO 2005 | The alternative de-interaction transform. | Springer-only; not on ePrint. | [AY25] §1.1 and [ARU14] §8, both read — and they settle it: Fischlin is **not** an escape hatch, on three independent grounds (it needs special soundness, which the targeted circuit families lack; it is quantum-insecure relative to an oracle via the pick-one trick; and it does not apply to multi-round public-coin IOPs). | Nothing load-bearing. |
| **[GGR11]** — *now retrieved* | | Was listed here; **arXiv:0811.4395 found 2026-08-26** and is now local. SICOMP itself is closed. | — | — |
| **[BKS18]**, **[AHIV17]** — *now retrieved* | | Were recorded as "no local copy"; **both were one URL away** — CCC 2018 is open-access LIPIcs, and Ligero's full version is ePrint 2022/1608. A cautionary entry: "not local" was a search failure, not an access failure. | — | — |
| **[TZ24]** Thorner–Zaman, *Refinements to the PNT for arithmetic progressions*, Math. Z. 306(3), 2024 | Corollary 3.1 is the short-interval PNT in APs that powers [KKH26] §2.3's prime selection. | Not fetched (journal). | [KKH26] §2.3 quotes the corollary verbatim. | Only needed if a constant is quoted from it. Tracked as C43. |
| **[AMS12]** | Identified in the hardness thread, not read. | Not pursued. | — | Unknown; low priority. |
| **[AFK23]** Thm 5, **[CCHLRR18]** Prop 5.5, **[BMNW24]** | Round-by-round soundness of parallel repetition; ARC's bounded-depth predecessor. | Primaries not read. | [BFRW25] §2.5 and ARC §§1.2, 2.1 quote the needed statements, which suffice for B82 and B2/B5. | The proofs. |

### B. Deliberately not fetched — the classical layer

Per the two-tier depth convention ("for arithmetic no need to go very deep"), the
following are recorded from standard statements and secondary literature rather than
from primaries, and the entries say so:

- **Decoding**: Berlekamp, Massey, Forney, Peterson–Gorenstein–Zierler, Sugiyama et al.,
  Gao's syndromeless decoder.
- **Cyclic-code bounds**: BCH, Hartmann–Tzeng, Roos, van Lint–Wilson (the AB-method).
  Four of five primaries unfetched; [ZB12] read at abstract depth.
- **Rate–distance bounds**: Hamming, Plotkin, Singleton, Gilbert, Varshamov,
  Elias–Bassalygo, Delsarte LP.
- **Information theory**: Zyablov–Pinsker, Kraft, McMillan, the coding theorem.
- **Fast transforms**: [LCH14], Gao–Mateer additive FFT.
- **[Eli57]** (Wescon 1957) and **[Joh62]** — the radii themselves.
- **MacWilliams–Sloane** Ch. 11 for MDS weight enumerators.

**The risk this creates is normalisation, not correctness.** Conventions differ across
sources for syndrome indexing, `k` vs `k+1`, and whether distance is `d` or `d−1`. Every
such entry carries an explicit warning not to quote a numbered statement without opening
the primary. Two of these were *verified computationally instead of by citation* — the
exact MDS weight enumerator (brute-forced against all `q^k` codewords for four small RS
codes) and [GHSZ02] Lemma 19 (checked on three) — which is the right substitute when a
formula matters and the primary is a textbook.

### C. Retrieved but read only at abstract or statement depth

`_pdf/` holds 85 files; not all have been read to the same depth, and the corpus records
this per entry. Notable: **[ACFY25]** (WHIR) and **[BGKS20]** (DEEP-FRI) — abstracts only;
**[BCHKS25]** §§2–4 and §5.1–5.4 proofs — not read; **[GG25]** §§5.1–5.3 — not read;
**[CS25]** Lemmas 1–2, Claims 2–4, Thms 2–3 — not read closely; **[GYXK26]** §§2+ — not
read; **[FS25]** §§2–4.2 — not read; **[BKS18]**, **[AHIV17]**, **[GGR11]** — fetched today,
front matter only. The quantum and algebraic-FS rounds ([DFMS19], [CMSZ21], [Zha19],
[ARU14], [Unr16], the Poseidon wave) are at abstract-plus-key-statement depth throughout.

**None of these gaps blocks a paper draft.** Each entry names what would have to be
opened before a numbered statement from it is quoted.

---

## 8. What I would do next, in order

1. **C58** — [JH01]'s tightness window. The only unretrieved item that could constrain
   the Grand List-Decoding Challenge. Try an ISIT 2000 extended abstract, a DTU library
   request, or an author email.
2. **Watch for [HHM25]**. It is the only unretrieved paper that could change an analysis.
3. **Read [GGR11] §3** now that it is local — the interleaving bounds are directly on
   [ABF26] §7.3's open question, and the boundary behaviour (`ℓ ≥ 2^m` at `δ`) is sharp.
4. **Adopt the `U`/`L` vocabulary for one paragraph.** It is the cheapest way to explain,
   with a 2002 citation, why the capacity results do not transfer.
5. **Settle the [CW04]/[CW07] label and add [CW08]** before the bibliography freezes.
6. Only then, the paper-facing B/Q/S action items, which remain unauthorised.
