# Lit sweep #19: cross-domain sweep (elliptic curves/modular forms, coding theory,
cryptography) for the `R_3` 6th-moment / Target-E gap

*2026-07-20. External commission: five parallel deep-research threads asked
whether techniques from (A) Salié/Kloosterman-moment number theory, (B) folded
Reed–Solomon / linear-algebraic list decoding, (C) dual-BCH / Kloosterman
weight-distribution coding theory, (D) subgroup-curve incidence / arithmetic
geometry, (E) STARK/FRI proximity-gap proofs, (F) vanishing-sums-of-roots-of-
unity / Littlewood–Offord theory, could crack `R_3 ≤ C s^3` (Target E,
`conic_subgroup_problem.md`; current record `R_3 ≤ C s^{11/3}` via
`targetE_corvaja_zannier.md`, proven **exhausted** at that exponent by
`targetE_stepanov_ceiling.md`). Object: `G(t,u) = Σ_{a∈μ_s} e_p(ta+ua^2)`,
`R_3 = (1/p^2)Σ_{t,u}|G(t,u)|^6`, `s=2^v ≍ √p`. Every angle was cross-checked
against this repo's own `lit_sweep1–18` series and the `targetE_*` notes
before verdicting — the headline finding is convergence, not novelty: the
external sweep independently re-derived most of what `lit_sweep9`,
`lit_sweep11`, `lit_sweep13`, `lit_sweep17` already found, at a coarser grain.
No angle beats the banked `s^{11/3}`, and no angle refutes the in-house
diagnosis of exactly where the remaining `s^{2/3}` lives.*

---

## A. Salié sums / Kloosterman moments (monodromy, Kuznetsov, Katz)

### A1. Salié's closed form — real, but full-field only

**Cite.** H. Salié, *Über die Kloostermanschen Summen `S(u,v;q)`*, Math.
Zeitschrift **34** (1932) 91–109. Modern form (Iwaniec–Kowalski style,
attributed to Sarnak): for `T(a,b;p)=Σ_x(x/p)e_p(ax+bx^{-1})`,
`T(a,b;p)=T(a,0;p)·Σ_{y^2≡4ab}e_p(y)`, a quadratic Gauss sum times a `0`- or
`2`-term sum, giving `|T(a,b;p)|≤2√p` exactly (not just Weil-bounded).

**Transfer.** Full sum over `x∈F_p^*` only. **Not applicable** as stated —
`G(t,u)` restricted to a fixed `t` is a Salié-*shape* sum but restricted to
`μ_s`, not all of `F_p^*`.

### A2. Subgroup-restricted Salié sum — genuinely absent from the literature

Searched explicitly: "Salié sum subgroup," "restricted Salié sum," "twisted
Kloosterman sum subgroup character." **[NOT FOUND]** — no evaluation,
recursion, or moment identity for `Σ_{x∈H}(x/p)e_p(ax+bx^{-1})`, `H` a proper
multiplicative subgroup, anywhere in 90+ years of Salié-sum literature.
**Confirmed independently: this repo has zero mentions of "Salié" anywhere in
`notes/*.md`** (`grep -li Salie notes/*.md` → empty) — genuinely unexplored
by this corpus too, not just missed by the external search.

**Verdict.** A real gap, but a gap with **no existing scaffolding** — closing
it would mean building a new evaluation from scratch (90 years of Salié-sum
work never needed the subgroup-restricted case), not importing a theorem.
High-risk, gated on new mathematics, not literature.

### A3. Kuznetsov / Katz monodromy / Fu–Wan moments — dead end, wrong sum

**Cite.** N. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*,
Princeton UP, 1988; L. Fu–D. Wan power-moment papers (arXiv:1108.0746,
1306.4104); Iwaniec–Sarnak/Kuznetsov trace-formula literature; Ping Xi,
*Moments and equidistributions of multiplicative analogues of Kloosterman
sums*, Acta Arith. **206** (2022) 245–275.

**What they prove.** Moments `Σ_a Kl(a;p)^k` (or spectral aggregates) where
the *inner* sum `Kl(a;p)=Σ_{x∈F_p^*}e_p(x+a/x)` always runs over the **full**
`F_p^*`; the moment/aggregation is over the outer parameter `a` (or the
modulus, or a twisting character), never over a restriction of the inner
summation variable to a subgroup.

**Transfer.** **Dead end.** The sheaf-theoretic monodromy computation (Katz)
and the Kuznetsov spectral identity are built on the full Kloosterman sheaf on
`G_m`; restricting `x` to `μ_s` destroys the geometric object these theorems
are about. Even the most surface-tempting hit — S. R. Garcia & G. Todd,
*Supercharacters, Elliptic Curves, and the Sixth Moment of Kloosterman Sums*,
J. Number Theory (2019), arXiv:1804.07397, a **literal** 6th moment
`Σ_{u∈F_p}K_u^6` evaluated via an elliptic-curve Frobenius trace — still sums
`u` over the whole field. **This repo has no note discussing dual-BCH or
Kloosterman-moment coding theory at all** (confirmed by grep) — a genuinely
new negative result for the corpus, not a rediscovery.

### A4. Subgroup Weil/Kloosterman sums — real technique family, already fully banked in-house

**Cite.** J. Bourgain, M. Garaev, *Sumsets of reciprocals in prime fields and
multilinear Kloosterman sums*, Izv. Math. (2014), arXiv:1211.4184; A. Ostafe,
I. Shparlinski, J. F. Voloch, *Weil sums over small subgroups*, Math. Proc.
Cambridge Phil. Soc. **176** (2024) 39–53, arXiv:2211.07739, Thm 1.1:
`|S(G;f)| ≪ τ p^{-η_n(ε)}` for `deg f=n`, subgroup order `τ≥p^{3/7+ε}`.

**Cross-check.** **Already fully catalogued in this repo**, independently and
in more depth: `notes/lit_sweep9_Dickson_fibers_subgroup.md` §6 and
`notes/lit_sweep13_growing_w_monodromy_V.md` §3.3 both quote Thm 1.1
verbatim and log it as "best pointwise Weil-over-subgroup below `√p`." It
bounds a **single fixed-`(t,u)`** Weil sum, not a 6th moment — already used
elsewhere in the corpus for exactly that purpose, not a new lever for `R_3`.

**Verdict.** Real, correct, and **zero new information** — the external
search reproduced a citation this corpus already has on file.

---

## B. Folded Reed–Solomon / linear-algebraic list decoding

**Cite.** V. Guruswami, A. Rudra, *Explicit Codes Achieving List Decoding
Capacity*, IEEE Trans. Info. Theory **54**(1) (2008) 135–150; Guruswami–Wang,
CCC 2011 / IEEE TIT 2013 (linear-algebraic variant); Kopparty–Ron-Zewi–Saraf
(–Wootters), *Improved List Decoding of Folded RS and Multiplicity Codes*,
SIAM J. Comput. **52**(3) (2023) 794–840 (arXiv:1805.01498); Tamo 2024 IEEE
TIT; Chen–Zhang 2024; Srivastava 2025.

**What they prove.** All fold via `a ↦ γ^i a` — multiplication by a fixed
generator, cycling through cosets. List size `q^{O(1/ε)}` (or better, down to
`(1/ε)^{O(1/ε)}`, independent of block length) at agreement `1-R-ε` for fixed
rate `R`. **Purely linear** fold; Wronskian/interpolation-matrix or
polynomial-method proofs.

**Transfer.** **Dead end, confirmed on every axis.** (1) The fold is linear
(`a↦γ^i a`), never the quadratic `a↦a^2` the target problem needs — no
variant in this literature uses a non-injective/non-multiplicative fold.
(2) The regime is fixed-rate-near-capacity list size vs. Hamming ball, not a
fixed-density (`s≍√p`) moment of an exponential sum — different objects
entirely (combinatorial/algebraic Wronskian arguments, not Fourier-analytic).
(3) **This repo's own `literature.md`, `cluster_count_Nt.md`, and
`lit_sweep3/4_*.md` already survey the entire Guruswami family** (Guruswami–
Sudan, Guruswami–Vardy, Guruswami–Smith, Guruswami–Indyk, Guruswami–Rudra
list-recovery limits) exhaustively, in the MCA/`N_t` track, and reach the same
`[BREAKS]` / wrong-quantifier verdicts independently. No new ground.

---

## C. Dual-BCH / Kasami / Kloosterman weight distributions

**Cite.** T. Kasami, *Weight Distribution of BCH Codes*, in Bose–Dowling
(eds.), UNC Press, 1969; Lachaud–Wolfmann, *The Weights of the Orthogonals of
the Extended Quadratic Binary Goppa Codes*, IEEE TIT **36**(3) (1990);
Charpin–Helleseth–Zinoviev, *The Divisibility Modulo 24 of Kloosterman Sums on
`GF(2^m)`*, J. Combin. Theory Ser. A **114** (2007) 322–338 (+ companion
arXiv:0801.2988).

**What they prove.** Weight distribution / coset-weight of binary BCH-like
codes expressed via Kloosterman sums `K(a)=Σ_{x∈F_{2^m}^*}(-1)^{Tr(x^{-1}+ax)}`
over the **full** field `GF(2^m)`, `a` ranging over the whole field. Divisibility
(mod 24) results, not moment inequalities.

**Odd/prime-characteristic analogues checked separately** (Moisio 2007 via
Pless power-moment identity on Zetterberg codes; the Garcia–Todd 6th-moment
paper of §A3): fixes the characteristic mismatch but **not** the domain
mismatch — still a full-field sum.

**Transfer.** **Clean dead end on two independent grounds**: characteristic-2
vs. `F_p`, and full-field sum vs. subgroup-restricted sum. No result in this
literature restricts the summation index to a multiplicative subgroup at
anything resembling `√p` density. **This repo has zero notes on dual-BCH or
Kasami weight distributions** — the first time this angle has been checked
in-house, and it comes back negative on structural grounds, not "not yet
tried."

---

## D. Subgroup-curve incidence / arithmetic geometry

### D1. Corvaja–Zannier and predecessors — already imported, already exhausted

**Cite.** Bombieri–Masser–Zannier, IMRN 20 (1999) 1119–1140; Corvaja–Zannier,
*Greatest common divisors of `u-1,v-1` in positive characteristic and rational
points on curves over finite fields*, JEMS **15** (2013) 1927–1942; A. Garcia,
J. F. Voloch, *Fermat curves over finite fields*, J. Number Theory **30**
(1988) 345–356 (`|G∩(G+μ)|≤4|G|^{2/3}`, refined constant in S. Mattarei,
arXiv:math/0511339 — exponent unchanged).

**Cross-check.** **Already the corpus's own banked result.**
`notes/targetE_corvaja_zannier.md` imports exactly the JEMS-2013 + García–
Voloch pair to get `R_3≤Cs^{11/3}`, and `notes/targetE_stepanov_ceiling.md`
then proves — by re-deriving the Corvaja–Zannier bound via a direct Stepanov
auxiliary-polynomial construction — that this `s^{2/3}` per-conic ceiling is
**exact and unimprovable by any degree/subgroup-only argument**: the
construction is coefficient-blind and density-blind, provably cannot see that
the target conic's `s^2/p≈O(1)` measured density is far below the `s^{2/3}`
worst case the theorem is built to be sharp for. Mattarei's improved constant
does not change the exponent, so it changes nothing here.

**Verdict.** Not a new lead — the external search rediscovered the corpus's
own current record, one file removed.

### D2. Shkredov–Vyugin (critical-density additive combinatorics) — already checked, already ruled out at the needed granularity

**Cite.** I. V. Vyugin, I. D. Shkredov, *On additive shifts of multiplicative
subgroups*, Sb. Math. **203** (2012) 844–863, arXiv:1102.1172. Cor. 1.2:
`k`-fold shift intersections `≪_k |R|^{1/2+α_k}`, `α_k→0`; single-shift
`|R∩(R+μ)|≪|R|^{2/3}`; sumset `|R±R|≫|R|^{5/3}/log^{1/2}|R|` for `|R|≪p^{1/2}`
— genuinely reaches the critical `s∼√p` scale, the strongest hit of the whole
sweep on "does anything work exactly at this density."

**Cross-check — this is where the external sweep's coarser grain shows.**
`notes/lit_sweep17_two_condition_Stepanov.md` already ran this exact question
at the resolution the target problem actually needs: Target-E's `N(u,v)` is a
**two-condition** membership (`F_1(m),F_2(m)∈μ_s` simultaneously, from one
rational parametrization of a fixed conic), not a `k`-fold *shift*
intersection. §2 of that sweep explicitly checks whether Vyugin–Shkredov's
`k≥2` exponent improvement (`2/3→3/5→…`) transfers to the two-condition
quadratic-rational Stepanov ledger used for `N(u,v)`, and finds: **[NOT
FOUND]** — "a third rational membership `F_3(m)∈μ_s` improves the exponent
in the *additive-shift* ledger, but the *frequency-Stepanov* ledger for
degree-2 rationals sticks at `2/3` regardless," because each added frequency
in that construction costs degree `∼s`, unlike an added shift condition.

**Verdict.** Genuinely the closest hit in the whole sweep, and still a
**confirmed dead end** for this specific object — checked in-house one level
deeper than the external search reached.

---

## E. STARK/FRI proximity-gap proofs

**Cite.** Ben-Sasson–Bentov–Horesh–Riabzev (FRI), ICALP 2018; Ben-Sasson–
Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for Reed–Solomon Codes*, FOCS
2020 / JACM 2023 (= BCIKS20/654, already this repo's #1 hub citation);
capacity-regime failures: Kambiré, arXiv:2604.09724, and IACR 2025/2046
(Crites–Stewart) — both **already the corpus's own "capacity-kill" hub
citations** in `literature.md` §1; Haböck–Levit–Papini, *Circle STARKs*,
IACR 2024/278; Diamond–Posen, IACR 2023/1784 (EUROCRYPT 2025) and 2024/504
(binary-tower fields, not circles — corrects a conflation in the original
brief).

**What they prove.** Combinatorial closeness-to-code (Hamming-ball list-size)
statements, proved via Berlekamp–Welch/Guruswami–Sudan-type decoding
algorithms or correlated-agreement arguments — the object is "is this vector
near *some* codeword," not a moment of an exponential sum.

**Transfer.** **Confirmed dead end**, and the corpus already knew why: its own
`literature.md` "Gap in the graph" section states outright that this whole
citation neighborhood is "dense on CA/MCA soundness and capacity failures,
sparse on the condensate+gas kernel" — i.e., the corpus had already filed
proximity-gap literature as structurally disjoint from the character-sum
moment kernel that `R_3`/Target E lives in, before this sweep ran. The shared
ingredient (2-power smooth domain) is cosmetic; list-size combinatorics and
`L^6`-norm-of-exponential-sum bounds do not share proof machinery.

---

## F. Vanishing sums of roots of unity / Littlewood–Offord

### F1. Lam–Leung rigidity — already exploited in-house, already shown insufficient for the actual gap

**Cite.** T. Y. Lam, K. H. Leung, *On Vanishing Sums of Roots of Unity*,
J. Algebra **224** (2000) 91–109. For `m=2^v`: every vanishing `Z`-linear
combination of `m`-th roots of unity decomposes into antipodal pairs
`{ζ,-ζ}` — no other minimal relations.

**Cross-check — this is the strongest convergence finding of the whole
sweep.** `notes/why_powers_of_two.md` already uses exactly this theorem, twice
independently, to **prove** `R_3(ℂ)=D_3(s)` exactly for `s=2^v` (char-0
exactness, `[THEOREM]`) — this is *already* the diagonal/exact-coincidence
term any bound on `R_3` starts from. The same note then **explicitly tests
and refutes** the natural extrapolation that this char-0 rigidity governs the
mod-`p` excess (§4–5: predicted `odd(s)`-dependence of `max excess/s^2` is
falsified by direct computation; `s=56` beats every power of two tested).
**The external sweep's own verdict — "the exact-vanishing rigidity governs
the diagonal, not the off-diagonal bulk that separates `s^3` from
`s^{11/3}`" — is the identical conclusion this repo already reached and
recorded**, independently, one day earlier.

### F2. Inverse Littlewood–Offord / joint anticoncentration — genuinely absent, and already known to be absent

**Cite.** Tao–Vu, Ann. of Math. **169** (2009); Nguyen–Wood, Invent. Math.
**228** (2022) Thm 7.3; Ferber–Jain–Luh–Samotij, J. Lond. Math. Soc. **103**
(2021) 1334–1362 (arXiv:1904.10425).

**What's missing.** A joint anticoncentration statement for the pair
`(Σε_j r_j, Σε_j r_j^2)` — the sign layer paired with its own quadratic fold —
reaching the product-of-marginals scale `poly/p^2`. **[NOT FOUND]** by the
external search.

**Cross-check.** `notes/lit_sweep10_Littlewood_Offord_signlayer.md` and
`notes/lit_sweep11_condensate_joint_LO.md` already ran this search at
materially greater depth (checking Halász `d=2` over `R`, bilinear/quadratic
LO à la Costello and Kwan–Sauermann, vector inverse-LO) and reached the
**identical** `[NOT FOUND]` verdict for both "Piece A" (condensate/GAP
counting inside `μ_s`) and "Piece B" (joint sign+fold anticoncentration) —
explicitly diagnosing Piece B as "a genuine absence... bilinear LO does not
fill it." The external sweep independently rediscovered this exact gap.

**Verdict.** This is the one place where "genuinely absent from the
literature" and "genuinely still open in-house" coincide exactly — not a new
finding, but a **corroborated** one: two independent searches (this repo's
own sweep #11, and the external commission) agree there is no existing
theorem here. That makes it a legitimate target for **new** theorem-building,
not a place to keep searching.

---

## Cross-domain angle summary

| Angle | Best external hit | Already banked/ruled out in-house? | Net new information |
|---|---|---|---|
| A. Salié/Kloosterman | Subgroup Salié eval — absent; Katz/Kuznetsov moments — wrong sum; OSV small-subgroup Weil sums — real but single-sum, not 6th moment | OSV already in `lit_sweep9`/`13`; dual-BCH angle (Kasami) never checked before | **New (negative):** dual-BCH/Kloosterman-moment coding theory confirmed structurally inapplicable (char + domain mismatch) — first time checked |
| B. Folded RS | Guruswami-Rudra/Wang/KRZSW — linear fold only | Yes — `literature.md`, `cluster_count_Nt.md` already exhaust the Guruswami family | None |
| C. Dual-BCH | Kasami/Berlekamp/CHZ — char-2, full-field | No prior note existed | **New (negative):** first in-house check, confirms dead end |
| D. Subgroup-curve incidence | Corvaja–Zannier/García–Voloch — already the banked `s^{11/3}`; Shkredov–Vyugin `√p`-regime shift bounds | Yes — `targetE_corvaja_zannier.md`, `targetE_stepanov_ceiling.md`, `lit_sweep17` all cover this at finer grain | None — confirms the in-house ceiling is real and already the best available |
| E. FRI/STARK proximity gaps | BCIKS20, capacity-failure papers — combinatorial list-size, wrong object | Yes — `literature.md` hub already files this as disjoint from the moment kernel | None |
| F. Vanishing sums / LO | Lam–Leung rigidity — governs diagonal only; joint sign+fold LO — absent | Yes — `why_powers_of_two.md` (Lam–Leung), `lit_sweep10`/`11` (joint LO) reach identical verdicts | None, but **corroborates** Piece B (joint sign+fold anticoncentration) as the sharpest-scoped open gap |

---

## Ranked shortlist

**Honest framing first.** None of the five cross-domain literature angles
commissioned — elliptic curves/modular forms, folded-code list decoding,
dual-BCH weight enumeration, subgroup-curve incidence beyond what's already
imported, or STARK/FRI proximity gaps — supplies a technique that beats or
even matches the banked `s^{11/3}`, and none refutes the in-house diagnosis
(`targetE_stepanov_ceiling.md`) that the remaining `s^{2/3}` requires a
**density-aware** argument that no degree/subgroup-only method (Stepanov,
Weil, Corvaja–Zannier as currently stated) can supply. This is a genuine
negative result, not a failure of search effort — the external sweep and this
corpus's own `lit_sweep1–18` series converge on the same boundary from two
independent directions.

1. **Most promising — not a citation, a method already identified in-house:
   Stepanov-on-average over the `(u,v)` pencil.** `lit_sweep17` §Strand 4
   already names the template (Heath-Brown–Konyagin's multi-value Stepanov
   for Heilbronn's sum, Q. J. Math. 51 (2000)): run one auxiliary polynomial
   against **many conics simultaneously**, converting the per-fiber
   `N(u,v)≤Cs^{2/3}` into a moment bound `Σ_{u,v}N(u,v)^2` or a tail bound
   `#{(u,v):N(u,v)>T}`, which is exactly what `R_3=Σ N(u,v)^2` needs and is
   structurally different from (and untried relative to) the single-fiber
   argument that provably ceilings at `s^{2/3}`. No paper doing this for a
   2-parameter conic pencil was found by either search — a genuine gap, with
   a genuine template to adapt.
2. **Joint sign+fold Littlewood–Offord (Piece B).** Doubly-confirmed absent
   (external search + `lit_sweep11`). Would need new theorem-building
   (anticoncentration for `(Σε_jr_j, Σε_jr_j^2)` jointly, `r_j∈μ_s`) rather
   than import, but is now the most precisely-scoped open lemma in the whole
   corpus on this question, corroborated from two independent directions.
3. **Subgroup-restricted Salié evaluation (speculative, high-risk).** No
   existing scaffolding anywhere in the literature; would require deriving a
   `μ_s`-restricted analogue of Salié's 1932 reduction from first principles.
   Worth a short exploratory pass only if 1–2 stall, since a closed form (even
   partial) for `G(t,u)` at fixed `t` would be a fundamentally different kind
   of tool than every additive-combinatorics approach tried so far.

**Single most promising: #1, Stepanov-on-average over the pencil.** It is the
only lead in this entire sweep — internal or external — that (a) targets the
exact `Σ N(u,v)^2` object `R_3` needs rather than a per-fiber worst case,
(b) has a published precedent for the *method* (HBK's multi-value Stepanov
for Heilbronn's sum) even though not for *this* pencil, and (c) was
independently flagged as the top strand by this corpus's own `lit_sweep17`
before this cross-domain commission ran — i.e., two independent searches
(one narrowly scoped to Stepanov variants, one broadly scoped across EC/
coding/crypto) agree it is the best next move. It is a research problem, not
a literature-import — nobody has published it — but it is the shortest
distance from `s^{11/3}` to `s^3` visible from either search.

## Status

| item | status |
|---|---|
| A–F cross-domain sweep, 5 external threads + full internal cross-check | **complete** |
| Any angle beats banked `R_3≤Cs^{11/3}` | **No** |
| Any angle refutes the Stepanov-ceiling diagnosis (`targetE_stepanov_ceiling.md`) | **No** — independently corroborated |
| Genuinely new dead ends recorded (not previously checked in-house) | Dual-BCH/Kasami/Kloosterman weight distributions (§C); subgroup-restricted Salié sums (§A2) |
| Genuinely corroborated open gap (checked twice, independently, same verdict) | Joint sign+fold Littlewood–Offord, Piece B (§F2) |
| Best next move | Stepanov-on-average over the `(u,v)` pencil (§Ranked shortlist #1) — a method to develop, not a citation to import |
