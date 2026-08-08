# SCAN: screened technique sweep for the prize

Read-only. Ledger queried directly from `corpus/ledger.json` (794 claims) with python.
`notes/THE_RESIDUE.md` read in full (§0 statement, §1 window, §2 formulations R1–R8, §5
excluded classes). Nothing banked, nothing committed.

**Headline: the sweep returned no surviving new import. Two of the flagged domains were
already killed inside the corpus, and the one the coordinator ranked first (Lorentzian /
matroid log-concavity) dies by an exact argument from a banked THM. The single highest-value
item is not an import at all — it is the corpus's own Corvaja–Zannier ladder, whose binding
failure is clause (b) and nothing else.**

---

## STEP 0 — Two corrections to the tasking before anything else

**(i) The exclusion count.** §5 has **18 table rows**, but "moment methods" appears twice
(rows 1 and 15, two different reasons), so it is **17 distinct classes** — the coordinator's
count is right on classes. R306's ghost/Witt/Adams row makes 18. The owning row is
`THE.GHOST.WITT.ADAMS.FRAMING.IS.CLOSED.A.SPORADIC.IS.A.TRUNCATION.FAILURE.NOT.A.CHARACTERISTIC.P.FAILURE.OF.THE.GHOST.MAP`
(**THM**), and its operative sentence is:

> "Newton's identities m*e_m = sum_{i<=m} (-1)^{i-1} e_{m-i} p_i determine (e_1..e_m) from (p_1..p_m) provided 1..m are invertible, i.e. PROVIDED p > m ... In every banked regime p >= n^2 while m is 4, 6 or 8, so THERE IS NO GHOST-MAP FAILURE AT ALL. A sporadic is a TRUNCATION."

Its fence names the escape condition precisely — "If a cell were ever posed with p <= m the
Newton argument would lapse" — and no banked cell is of that shape.

**(ii) There is already a screening spec in the ledger, and the tasking did not cite it.**
`THE.WALLS.ARE.THE.SPEC.FOUR.CONSTRAINTS.ANY.PROOF.OF.HARITH.MUST.SATISFY` (**DERIV**) and
`JOHNSON.THREE.CONSTRAINTS` (**THM**). The four constraints are: (1) structural not estimate
— "ANY DESIGN WHOSE ENGINE IS AN ESTIMATE IS DEAD"; (2) split-seeing — "ANY DESIGN WHOSE
OUTPUT IS A TOTAL IS DEAD"; (3) p-specific — "ANY DESIGN THAT DOES NOT USE p IS DEAD"; (4)
trivial-decomposition-surviving — "ANY DESIGN WHOSE SYMMETRY IS THE DECOMPOSITION GROUP IS
DEAD". These map onto (a)/(f), a genuinely **new** constraint not in (a)–(f), (c)/(d), and
(d) respectively.

> **Constraint (2) is not in the tasking's (a)–(f) and it kills things (a)–(f) let through.**
> "AN INDEX IS A TOTAL" and "PROTECTION IS EXACTLY WHAT MAKES IT BLIND" — any tool whose
> output is an index, a trace, a dimension, or a class number cannot see the collision split.
> I used it below and it does independent work (it is what kills the Hodge/χ-style imports
> before any characteristic-p argument is needed).

**(iii) A decisive reading point for screening, worth stating explicitly because the
log-concavity proposal turns on it.** In §0, `Λ_max(m,w) := max_z #{...}` — **the max is over
`z`, the syndrome value, not over `m`.** Uniformity in `m` is a *quantifier*, not the max.
So clause (a) is a demand about `max_z`, and clause (b) is a separate demand about the `∀m`.
A technique addressing the `m`-axis does not thereby address (a). This distinction is what
decides the top-ranked candidate below.

---

## THE RESIDUE (what survives screening)

**One item, and it is not new.**

### R-1. The Corvaja–Zannier / Voloch / OSV pointwise subgroup-point ladder

**Already in the corpus.** Owning rows: `CZ.LADDER.UNIFIED` (**THM**) and `OBJ.EXC.RECORD`
(**THM**).

> `CZ.LADDER.UNIFIED`: "The corpus's two exponent ladders are ONE ladder: alpha = 3 - k, where h_max << n^alpha is the per-fibre Corvaja-Zannier exponent and N(lambda) <= p^2 (n/lambda^2)^k is the large-values exponent. k=2 gives n^4 (the exact fourth moment), k=7/3 gives alpha=2/3 and n^{11/3} (pointwise Corvaja-Zannier/Voloch, = OSV 2024), k=2.4 gives alpha=3/5 and n^{18/5} (two-condition Stepanov, banked), k=3 gives alpha=0 and Conj:SA."

Mechanism: bound the number of points of a fixed variety lying on a multiplicative-subgroup
grid, **pointwise** (`h_max`), not on average.

**Spec check, conservatively:**
- **(a) SATISFIED.** `h_max << n^α` is a genuine max bound, not reached through a sum. This
  is the one place in the swept space where (a) is met by a live tool.
- **(c) SATISFIED.** It consumes the actual polynomial equations cutting the locus.
- **(d) SATISFIED.** Native to `F_p`; no lifting, no Frobenius, no char-0 model.
- **(e) SATISFIED.** No group action on the instance space required.
- **(f) SATISFIED.** Quenched — a bound at the fixed `p`, not an ensemble average. The
  banked `m = 4` instance is explicitly described as "a genuine quenched bound".
- **(b) FAILS.** This is the whole difficulty. The tool is per-fibre at *fixed* `m`; as `m`
  grows the locus's dimension grows. §4 records the route as "**provably vacuous for every
  `m ≥ 5`**", and the `m = 4` success — `N_sp(n,4,p) ≤ (n−3)/12` **uniformly in `p`** [THM] —
  is uniform in `p` and *not* in `m`.

**So the residue is a single-clause residue: (a),(c),(d),(e),(f) are all met by an existing
banked tool, and (b) alone is unmet.** That is a sharper statement of the difficulty than
"we need a new technique," and it agrees exactly with §1's own sentence: "This gives **no**
leverage on uniformity in `m`, which remains the binding difficulty."

**The one concrete external lever, and its 2025–26 status.** By `CZ.LADDER.UNIFIED`,
"improve Corvaja-Zannier at the critical exponent" and "raise the large-values exponent k"
are the *same request*; `k = 3` (α = 0) is the target. The corpus's own external positioning
row, `OUR.MOMENT.IS.MANSFIELD.MUDGAL...` (**DERIV**), identifies the object as a **quadratic
Vinogradov mean value** and states the general-set state of the art:

> "Their best proved bounds are far from it -- Theorem 1.3 gives J_s(A) << |A|^{2s-2-1/9} for s >= 3 and |A| << p^{1/2} ... at s = 3 that is n^{3.889} against the n^3 we need, and they state that even J_s(A) << |A|^{2s-3+eps} REMAINS OPEN FOR GENERAL SETS."

**I swept 2025–2026 for an improvement and found none.** Mansfield–Mudgal, *A Quadratic
Vinogradov Mean Value Theorem in Finite Fields*, arXiv:2310.02950, Q. J. Math. 75:3 (2024)
1007–1029 (https://arxiv.org/abs/2310.02950, https://academic.oup.com/qjmath/article/75/3/1007/7721813)
remains the record for general `A`. **Swept and empty.**

⚠ **Honest fence on R-1.** The mean-value/moment *form* of this ladder is covered by §5's two
moment rows ("the circularity switches on exactly at the order where the bound becomes
useful"). Only the **pointwise** `h_max` half satisfies (a). Any future round must use the
pointwise half and may not substitute the mean-value half for it. And the corpus's own DERIV
row flags that the needed input rests on μ_n being **non-generic** — "the scan found NO
theorem and NO counterexample for that: it is open."

---

## THE KILLS (each with the clause or the corpus row that kills it)

### K-1. Croot–Lev–Pach / slice rank / polynomial method — **ALREADY IN THE CORPUS, killed circular**

Owning row: `COUNTING.FRAME.UNGATED.LP.LIVE` (**MEASURED**), verbatim:

> "CLP/SLICE RANK UNGATED (p enters only through a monomial count, so the 108-bit logic does not apply) BUT CIRCULAR: CLP's engine needs the restricted tensor to be DIAGONAL, which encodes 'no nontrivial solutions'; our fibre is the exact opposite, every pair IS a solution, so the restricted tensor is ALL-ONES with slice rank 1, and the mechanism bounds INDEPENDENT SETS while we need to bound a CLIQUE. The diagonal version is circular since the slice rank of the diagonal tensor on the fibre IS |Lambda|, so 'slice rank <= B' is the conclusion not a hypothesis."

The row carries a standing instruction: "**DO NOT SPEC THE TOY TENSOR COMPUTATION -- its
answer is known in advance.**" Same row also kills, in the same sentence, **Combinatorial
Nullstellensatz** ("proves non-vanishing, not upper bounds on counts"), **Chevalley–Warning**
("the system is LINEAR in the indicators so sum of degrees = q = 4096 < n = 2^20 ... silent
on {−1,0,1}-solutions"), **Weil/Deligne** (needs exponent ≥ 0.5 against 0.078, deficit 108
bits) and **Stepanov/Heath-Brown–Konyagin/Burgess** (needs exponent ≥ 0.25 against 0.078).

**Domain "additive combinatorics and the polynomial method" is therefore pre-swept and
closed.** Dvir/Kakeya, not separately named in the ledger, is the same engine (a polynomial
vanishing to force degeneracy) and dies on the same circularity: our fibre is the maximally
non-degenerate configuration for that engine.

### K-2. Lorentzian polynomials / Adiprasito–Huh–Katz / matroid log-concavity — **DEAD, and this is the coordinator's top-ranked candidate**

`grep` for ADIPRASITO / HUH / MATROID / LORENTZIAN-as-technique over all 794 claims returns
**no row** — so this is genuinely not in the corpus, and the coordinator was right that it is
un-swept. It nevertheless dies, twice, and the first kill is exact.

**Kill 1 — the direct route is impossible by a banked THM.** The literature is unambiguous
that **M-convex support is a NECESSARY condition** for a polynomial to be Lorentzian:
Brändén–Huh, *Lorentzian polynomials* (https://web.math.princeton.edu/~huh/Lorentzian.pdf);
"One necessary condition for a polynomial to be Lorentzian is that its support must be
M-convex... equivalent to having a generalized permutahedron as its Newton polytope."
M-convexity **is** the symmetric exchange property: for α, β in the support and any `i` with
`α_i > β_i`, there must exist `j` with `α_j < β_j` and `α − e_i + e_j` in the support.

Apply this to the natural object — the generating polynomial of a fibre, support
`J = {1_M : |M| = m, E_w(M) = z}`. Take `M ≠ M'` in `J` and `i ∈ M\M'`. Exchange demands some
`j ∈ M'\M` with `(M\{i})∪{j} ∈ J`. That set is at **Hamming distance exactly 2** from `M`.
But **(R4) [THM]** states the fibre is a constant-weight code of "minimum distance
`≥ 2(w+1)`", and `w = γn ≥ 1`, so `2(w+1) ≥ 4 > 2`. Contradiction.

> **Therefore the fibre's support is M-convex if and only if the fibre has at most one
> element — i.e. the Lorentzian hypothesis is available exactly when `Λ = 1`, which is the
> conclusion, not a hypothesis.**

This is the **same circularity shape as the banked slice-rank kill** (`'slice rank <= B' is
the conclusion not a hypothesis`), arrived at through a different mechanism, and it is
derivable in three lines from a THM already in `THE_RESIDUE.md` §2. It kills the entire
family at once — matroid basis systems, generalized permutohedra, Mason's conjecture
machinery, Anari–Liu–Oveis Gharan–Vinzant — because all of them require exchange, and
**large minimum distance is precisely anti-exchange**. It is adjacent to, but sharper and
different from, §5's "combinatorial / packing" row.

**Kill 2 — the indirect route is aimed at the wrong axis and buys something already owned.**
Applying log-concavity to the sequence `m ↦ Λ_max(m,w)` addresses **(b)**, not **(a)**: by
STEP 0 (iii) the max in (R) is `max_z`, and log-concavity says nothing about it. Worse, what
log-concavity in `m` would deliver — collapse `∀m` to a single peak — is **already banked by
an exact involution**, §1: "Complement duality. `m ↔ n−m` is a genuine fibrewise involution
on `Λ_max`, via `z ↔ −z` **[THM, from `p_j(μ_n) = 0` for `j ≤ w < n`; 15/15 exhaustive]**. Its
fixed point is `m = n/2`, which is where `N_sp` is measured to peak — the maximum sits at the
self-dual point." So the indirect route would re-derive, by heavy machinery and only
heuristically, a location the corpus already has as a theorem — and would still supply **no
bound on the peak value**, which is the entire problem. **BIT-GAIN 0 on both routes.**

**Note on the one place log-concavity does appear in the ledger:** rows
`C1.NEEDS.A.WEIGHTED.SUM.OVER.J...` (DERIV) and `C1.INEQUALITY.AS.STATED.FAILS.AT.N32...`
(MEASURED) use log-concavity of *binomial coefficients* as a routine algebraic step inside
C1's restatement. That is elementary and is not an AHK/Lorentzian import; it does not
constitute prior coverage of this domain, and it does not rescue it.

### K-3. Unlikely intersections — Manin–Mumford in `G_m`, Bombieri–Masser–Zannier, Zilber–Pink, Amoroso–Viada — **DEAD on (d), by total degeneration**

The whole family asks: a subvariety meets the torsion / a subgroup in an "unlikely" (hence
small, hence bounded) set. **In our setting the intersection is not unlikely — it is
everything.** Over the algebraic closure of a finite field every point is torsion: "If the
field is an algebraic closure of a finite field and X is any closed subvariety of an abelian
variety A, then any point of X over that field is a torsion point, and thus X always has
dense torsion points" (Manin–Mumford survey material, e.g.
https://swc-math.github.io/notes/files/99Tzermias.pdf; see also
https://arxiv.org/pdf/1603.09083). Our points live in `μ_n ⊆ F_p^×`, and every element of
`F_p^×` has finite order. The hypothesis that makes the family's theorems non-vacuous is
absent by construction. **Fails (d).**

The positive-characteristic *repairs* (Scanlon; Pink–Rössler) restore content by replacing
"torsion" with **Frobenius-invariance** (ψ-invariant subvarieties). That repair dies on the
second half of (d) and on §5's own row: "difference-set / Galois | `p ≡ 1 (n)` ⟹ splits
completely ⟹ Frobenius trivial". **A repair whose engine is Frobenius cannot run where
Frobenius is trivial.** Two independent kills.

Amoroso specifically is additionally covered by an existing row —
`HEIGHT.FAMILY.IS.DIRECTION.WRONG.AND.THE.ESTIMATE.IS.ATTAINED` (**DERIV**): "EVERY theorem
in the named family is also a lower bound — Lehmer's conjecture... Bogomolov/Zhang/
Amoroso-David. TWO LOWER BOUNDS NEVER CONFLICT... the family is LOGICALLY INERT, 0.0000 bits."
**Also fails direction, independently of (d).**

Related: `KSV.LEVER.RETRACTED.TWICE` (**THM**) records a prior import from this neighbourhood
retracted twice, with the lesson "a retraction that lives only in note prose is invisible to
retrieval; retractions need claims."

### K-4. Model theory / o-minimality / Pila–Wilkie — **DEAD on (d)**

"o-minimality has no counterpart over a function field" — and the working replacements
(Binyamini–Kato rigid-analytic Pila–Wilkie; 1-h-minimality) count rational points in
`Q_p`-analytic or `F_q((t))`-analytic sets, i.e. they **require a valuation and a height**
(https://arxiv.org/html/2107.03643v3, https://arxiv.org/pdf/2506.19411). `F_p` is a finite
residue field: no non-trivial valuation, no height, no transcendence, and the counting object
is a finite set of size `p^w` rather than points of bounded height on a transcendental set.
Every input the method consumes is absent. **Fails (d).** Also fails (a): Pila–Wilkie yields
sub-polynomial bounds *after removing the algebraic part*, and our locus **is** the algebraic
part.

### K-5. Tropical and toric methods — **SWEPT AND EMPTY, fails (d)**

Sweep returned no point-counting theorem for subvarieties of a torus on a subgroup grid over
a finite field (search returned only correspondence/curve-counting and degeneration material:
https://arxiv.org/pdf/math/0610878, https://arxiv.org/pdf/1206.1925). Structurally,
tropicalization requires a non-archimedean **valuation** to tropicalize along; `F_p` carries
only the trivial valuation, whose tropicalization collapses to a point. **Domain recorded as
swept-and-empty so it is not re-swept.**

### K-6. Proof complexity and algebraic complexity lower bounds — **WRONG DIRECTION, and pre-empted**

These produce **lower bounds on proof size** (barriers), never an **upper bound on `Λ_max`**,
so they cannot prove the prize by construction. Two banked rows already occupy this ground:
`THE.WALL.IS.THE.LARGENESS.USEFULNESS.SEPARATION.A.NATURAL.PROOFS.TYPE` (**DERIV**) — a
Razborov–Rudich natural-proofs *type* for the missing proof, explicitly "BIT-GAIN 0.0000; the
product is a TYPE for the missing proof" — and
`HARITH.IS.AN.INCOMPLETENESS.PHENOMENON.WITH.NO.INCOMPLETENESS.THEOREM` (**DERIV**), which
records that R39.5 proved the prize **decidable**, so "every true Sigma_1 sentence is provable
ALREADY IN ROBINSON ARITHMETIC Q... a classical conservativity or independence theorem is not
merely unavailable but VACUOUS." **There is no independence to exploit.**

### K-7. Extremal set theory beyond Delsarte (spread approximation, junta method, sunflower) — **DEAD by GV = Johnson**

No ledger row names these (SUNFLOWER/JUNTA return 0 hits), so the domain is un-swept — but it
dies as a class without needing a paper. These methods see a family through its **distance /
intersection structure**, and §5's packing row is exactly this: "combinatorial / packing | GV
threshold coincides **exactly** with Johnson (proved identity)". `JOHNSON.THREE.CONSTRAINTS`
(**THM**) states the consequence as a screening rule: any method cracking Johnson must be
"(i) ARITHMETIC not metric, since GV = Johnson caps every distance-only argument exactly at
sqrt(rho)-rho". **Fails (c)** — it consumes the fibre's distance profile, not the arithmetic
of `E_w`. This is the same clause that kills the entropy method (§5's Shearer/Han row: "it
sees **only** the distance property of the constant-weight code").

### K-8. Equidistribution and homogeneous dynamics — **DEAD on (f) and on §5's averaging row**

Measure-classification (Ratner-type) requires a Lie/algebraic group acting on a homogeneous
space with an invariant measure, and delivers **equidistribution statements**, i.e. averaged
counts. Two kills: **(f)** — the target is `N = 0` while `E[N] > 1`, and an equidistribution
statement is precisely a concentration statement, so proving it would *disprove* the target
(the corpus's own form: `THE.WALLS...` (1) "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH");
and §5's "averaging over `p` | Fubini-circular; norm relaxation loses exactly `φ(n)`".
Also fails **(e)** in the same way random self-reduction does — §5's RSR row proves "There is
no candidate group at all."

### K-9. Coding theory 2024–2026 on list-decoding and proximity gaps — **swept; two new papers, neither touches (R)**

- **arXiv:2604.09724, "Proximity Gaps Conjecture Fails Near Capacity over Prime Fields"**
  (https://arxiv.org/abs/2604.09724). Abstract, verbatim: *"In this report we flesh out a
  sketch by Krachun and Kazanin to prove that for a certain family of Reed-Solomon codes,
  proximity gaps fail at radii that are O(1/log n) below the capacity rate of the code, where
  n is the length of the code."* **This does not reach the open window, for three reasons —
  the same three the corpus already banked against Diamond–Gruen.** (1) It is a **ball-coverage
  / proximity-gap** counterexample, whereas (R) is the **list-size** side, and TR25-169 Thm 1.9
  runs *gaps ⟹ list bounds*, so a gap failure does not imply a list failure. (2) Its radius is
  `O(1/log n)` from capacity, i.e. `γ = O(1/log n)` — **the KKH strip, which §1 already records
  as `FALSE` and which the corpus independently re-derived via `Λ₀ = 2^{(H(ρ)/2)(1/γ)}`.** It
  lands on a boundary we own. (3) Field size is **linear in `n`**, against our `p ≥ n²`
  (saturation) and the prize's `n = 2^20`, `p ≈ 2^256`. ⚠ Points (1) and (3) come from
  automated extraction of the PDF, not a line-by-line read; **re-verify at source before any
  citation.** Point (2) is from the verbatim abstract.
- **arXiv:2607.08516, "Locality of Curve-Decoding and Improved Proximity Gaps"**
  (https://arxiv.org/abs/2607.08516). Abstract, verbatim: *"In this work, we obtain improved
  proximity gaps for random ensembles of codes, including random linear codes, Reed-Solomon
  codes with random evaluation points, and Gallager's ensemble."* **Random ensembles only.**
  Our evaluation set is `μ_n`, a structured multiplicative subgroup, not random points — and
  there is no transitive action to transport an ensemble result to our fixed instance, which
  is **exactly §5's random-self-reduction exclusion, clause (e)**. Also **(f)**: an ensemble
  result is annealed. Also proximity gaps, not list size.
- **One externally confirming sentence, worth recording as it independently certifies the
  corpus's own framing:** the 2025–26 proximity-gaps literature states that *"Improved bounds
  on the list-decoding radius of Reed-Solomon codes is a prerequisite for any new proximity
  gaps results beyond the Johnson radius"* (https://eccc.weizmann.ac.il/report/2025/169/,
  https://eprint.iacr.org/2025/2055). This matches §0's audited claim that "Our `Λ_max`-first
  framing is externally certified, not merely strategic," and **strengthens** it: as of 2026
  the field still treats the list-size bound as the prerequisite.

**Domain verdict: nothing external currently reaches into the open window** — §0's sentence
still holds after a 2026 re-sweep.

---

## Domains swept and found empty (recorded so the next round does not re-sweep)

| domain | result | why |
|---|---|---|
| additive combinatorics / polynomial method (CLP, slice rank, Dvir, Comb. Nullstellensatz, Chevalley–Warning) | **pre-killed in corpus** | `COUNTING.FRAME.UNGATED.LP.LIVE` — circular; conclusion-as-hypothesis |
| unlikely intersections (Manin–Mumford `G_m`, BMZ, Zilber–Pink, Amoroso–Viada) | **empty** | (d): all points torsion over `F̄_p`; repair needs Frobenius, ours is trivial |
| model theory / o-minimality / Pila–Wilkie | **empty** | (d): no o-minimal counterpart in char p; replacements need valuation + height, `F_p` has neither |
| log-concavity / Hodge theory for matroids (AHK, Lorentzian) | **empty** | M-convexity fails by (R4) min-distance THM; indirect route hits (b) not (a) and is pre-owned by complement duality |
| tropical and toric | **empty** | (d): tropicalization needs a non-trivial valuation |
| proof complexity / algebraic complexity | **empty** | wrong direction (lower bounds on proofs); prize is decidable, no independence |
| extremal set theory beyond Delsarte (spread approx., junta, sunflower) | **empty** | (c)/GV = Johnson: distance-only methods cap exactly at Johnson |
| equidistribution / homogeneous dynamics | **empty** | (f) concentration would disprove the target; (e) no group; §5 averaging row |
| coding theory 2024–2026 (list decoding, proximity gaps) | **empty for (R)** | two new papers: ball-coverage and random-ensemble respectively; neither is a list-size bound at constant rate |
| quadratic Vinogradov mean value 2025–2026 | **empty** | no improvement past Mansfield–Mudgal 2024 found |

---

## Already in the corpus under a different name

| I searched for | it is banked as | grade |
|---|---|---|
| Croot–Lev–Pach / slice rank | `COUNTING.FRAME.UNGATED.LP.LIVE`; also `DELSARTE.LP.ROUTE.CLOSED` | MEASURED |
| Corvaja–Zannier / Voloch / OSV 2024 | `CZ.LADDER.UNIFIED`, `OBJ.EXC.RECORD` | THM |
| quadratic Vinogradov / `J_s(A)` mean value | `OUR.MOMENT.IS.MANSFIELD.MUDGAL.J.S...` | DERIV |
| Amoroso / Bogomolov / Lehmer height family | `HEIGHT.FAMILY.IS.DIRECTION.WRONG...` | DERIV |
| Kulkarni–Shparlinski–Voloch-type systems lever | `KSV.LEVER.RETRACTED.TWICE` | THM |
| λ-ring / Witt / ghost map / Adams operations | `THE.GHOST.WITT.ADAMS.FRAMING.IS.CLOSED...` | THM |
| Razborov–Rudich natural proofs | `THE.WALL.IS.THE.LARGENESS.USEFULNESS.SEPARATION...` | DERIV |
| Gödel / independence | `HARITH.IS.AN.INCOMPLETENESS.PHENOMENON...` | DERIV |
| Minkowski / geometry of numbers | `MINKOWSKI.EXISTENCE.FORCING.IS.TRUE.AND.VACUOUS.HERE...`, `THE.RELAXATION.BARRIER...` | THM |

---

## One shape-level observation, recorded as a QUESTION and not as a candidate

The coordinator's instinct — *bound a max by its neighbours rather than by a sum* — is, I
think, the right shape, but log-concavity is the wrong instrument for it (K-2). The
instrument of that shape that **already works** in this corpus is a **nesting/monotonicity**
statement, and the corpus has exactly one, in `w`: §1, "`Λ_max(m,w+1) ≤ Λ_max(m,w)` **[THM:**
the `(w+1)`-st power-sum constraint refines the fibres of the `w`-th, so fibres nest**]**".
That single theorem collapses the entire `γ` window to one threshold.

The exact analogue on the other axis — a nesting in `m` — would collapse the `∀m` quantifier
the same way and would therefore attack **(b)** with a mechanism already proven to work on
this object. **I did not find such a statement in the ledger, and I did not find a technique
in the literature that would supply one.** I am recording it as a question, explicitly **not**
as a found candidate and **not** as a claim that it is true: fibres nest in `w` because adding
a constraint refines a partition, and there is no evident reason changing `m` should refine
anything. Flagged only because it is the one place where the corpus's own single most
leveraged theorem has an un-asked analogue.

---

## Ranked first, with reason

**The Corvaja–Zannier pointwise ladder (R-1) — and the reason is that it is the only object
found, internal or external, that satisfies five of the six clauses.**

Everything else in this sweep fails at least one of (a), (c), (d), (e), (f) — structurally,
before any parameter is computed. R-1 fails **only (b)**. That converts the search problem
from "find a technique satisfying (a)–(f)" to the strictly narrower "find the `m`-uniformity
for a tool we already have," which is both a smaller target and one with a banked, exactly
priced ladder (`α = 3 − k`; we hold `α = 3/5`, we need `α = 0`) and a named external lever
(the quadratic Vinogradov exponent for **multiplicative subgroups** as opposed to general
sets, which the corpus records as open with "NO theorem and NO counterexample").

**But I want to be honest about what that ranking is worth.** R-1 is not a new import — it is
already banked at THM. The sweep's actual result is that **the five flagged frontier domains
produced no new import that survives screening**, and that the corpus's negative knowledge
was, once again, ahead of the search: two of the five domains (polynomial method, and the
height/unlikely-intersection neighbourhood) were already closed in rows the tasking did not
cite. The most useful new artefact this scan produced is not a candidate but a **kill**: the
M-convexity argument in K-2, which closes the entire matroid/Hodge/log-concavity family in
three lines from a theorem already sitting in `THE_RESIDUE.md` §2, and which should be added
to §5 as the nineteenth excluded class if the coordinator agrees.

---

## File written

`/home/user/proxigap/notes/SCAN_technique_sweep.md` (this file). Nothing banked, nothing
committed, ledger untouched.

**Sources:**
- [Brändén–Huh, *Lorentzian polynomials*](https://web.math.princeton.edu/~huh/Lorentzian.pdf)
- [Tzermias, *The Manin–Mumford conjecture: a brief survey*](https://swc-math.github.io/notes/files/99Tzermias.pdf)
- [Survey on the geometric Bogomolov conjecture](https://arxiv.org/pdf/1603.09083)
- [A Pila–Wilkie theorem for Hensel minimal curves](https://arxiv.org/html/2107.03643v3)
- [Counting rational points on transcendental curves in valued fields](https://arxiv.org/pdf/2506.19411)
- [Mansfield–Mudgal, *A Quadratic Vinogradov Mean Value Theorem in Finite Fields*](https://arxiv.org/abs/2310.02950) / [QJM 75:3 (2024)](https://academic.oup.com/qjmath/article/75/3/1007/7721813)
- [Proximity Gaps Conjecture Fails Near Capacity over Prime Fields, arXiv:2604.09724](https://arxiv.org/abs/2604.09724)
- [Locality of Curve-Decoding and Improved Proximity Gaps, arXiv:2607.08516](https://arxiv.org/abs/2607.08516)
- [On Proximity Gaps for Reed–Solomon Codes, ECCC TR25-169](https://eccc.weizmann.ac.il/report/2025/169/) / [ePrint 2025/2055](https://eprint.iacr.org/2025/2055)
- [A Tropical Toolkit](https://arxiv.org/pdf/math/0610878)
