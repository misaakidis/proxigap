# SCAN: torsion, flatness, and the Tor-summand framing

Read-only. Ledger queried directly from `corpus/ledger.json` (**810 claims**, up from 794).
Nothing banked, nothing committed. All arithmetic below is exact integers; scripts in the
session scratchpad, reproducible from the code quoted inline.

**Sync verified first, as instructed.** `git fetch` + `git log --all` now shows all three of
my scans committed — `648d80a` (reach to last orbit), `8239765` (technique sweep), `277757d`
(per-prime multiplier). `THE_RESIDUE.md` §5 confirmed at **21 rows = 19 distinct classes**,
including `λ-rings / Adams / Witt`, `Lorentzian polynomials / matroid Hodge theory`, and
`cyclic polytopes / Upper Bound Theorem`. My earlier "files lost" report was a stale tree on
my side; the coordinator's correction is right and mine was wrong. Also noted: `ef62f8e`
(R312 brief) takes up the n = 128 transport test recommended at the end of the last scan.

---

## VERDICT IN ONE LINE

**It is banked — and it is worse than banked: the framing is REFUTED, not merely vacuous.**
The elementary-divisor prong is `SINGLEROW.MULTIPLICITY.THEOREM` (MEASURED), which is R20's
**Prong A, and it was closed NEGATIVELY**. The correct description is R299's lattice form.
And two independent computations below show that the specific identifications proposed —
*sporadics = Tor summand*, *harith = flatness* — are **false as stated**: the Tor term is
**identically zero at every admissible prime**, and sporadics are **not elements of
`ker(M ⊗ F_p)` at all**.

---

## 1. IT IS BANKED — the owning rows

### 1.1 `SINGLEROW.MULTIPLICITY.THEOREM` (MEASURED) — R20 Prong A, closed negatively

This row anticipates the entire module-theoretic framing and disposes of it. Verbatim:

> "**PRONG A CLOSED NEGATIVELY**: THE MULTIPLICITY q/2 IS A SINGLE-ROW PHENOMENON, AND **EVERY ELEMENTARY-DIVISOR REFINEMENT TRADES IT AWAY FASTER THAN IT SAVES SIZE.** (1) **NO CORANK MOD p**: over ZZ[zeta]/P = F_p the band map is c -> (c(g^r))_{r<=q}, i.e. the RS/BCH parity-check matrix H = (g^{ri}), **of FULL RANK q by Vandermonde**; its kernel has dimension n-q and band-killing **is not a rank defect at all**, so **the Smith normal form of the mod-p map is trivial (d_1 = ... = d_q = 1)** and the whole content is that c is a +-1 vector inside a huge kernel. **Any elementary-divisor structure must live over ZZ[zeta], not over F_p.**"

And the annihilator idea is not merely banked but **already implemented**:

> "(2) **THE RIGHT INVARIANT IS THE CONTENT IDEAL, AND pairSep ALREADY IS IT**: band-killing at p is equivalent to I := (x_1,...,x_q) contained in P, whence p | N(I) and N(I) divides gcd_r N(x_r) -- which is exactly the sweep's gcd column, so **pairSep's gcd is the Fitting-ideal invariant the prong proposes**, one level below the norm, and **the repo has been computing it all along.**"

So: *"the annihilator is the norm ledger"* — **banked, and computed in every sweep.** Your
framing's third clause is a correct redescription of an existing column.

### 1.2 `SPORADIC.IS.A.NONZERO.LATTICE.POINT.OVER.THE.CHAR.ZERO.ORIGIN.AND.THE.TOPOLOGICAL.FACE.IS.EMPTY.BY.THEOREM` (THM) — R299, the correct description

> "**A SPORADIC IS A NONZERO POINT OF AN INDEX-p LATTICE WHOSE CHARACTERISTIC-ZERO COUNTERPART IS THE ORIGIN.** The band's vanishing conditions are LINEAR mod p on small integer vectors, so their solution sets are **lattices of covolume p**; char-zero vanishing is EXACTLY the zero vector; so crystalline = the origin and sporadic = **a nonzero point short enough to be a legal configuration**... both read '**mod-p vanishing strictly exceeds char-0 vanishing, and a sporadic is a witness of the excess**'."

Your intuition — *mod-p vanishing exceeds char-0 vanishing* — is **exactly right and exactly
banked**. What is wrong is the homological *name* for it. The banked form says the excess is
a **short lattice point inside a box**; §2 below shows it is provably **not** a Tor term.

### 1.3 The same row kills the UCT import at its root

> "**TOPOLOGICAL: EMPTY, AND EMPTY BY A THEOREM** -- the only integer that ever looked topological, 1408 of which 1384 (98.3 percent) is sporadic, is a GRAPH'S FIRST BETTI NUMBER, and **the fold tower has cycle rank 0 because a tree has no cycles**... and **R126 PROVES no eps-invariant quantity can see the sporadics, so there is no invariant to build a face out of.**"

The universal coefficient theorem is a statement about `H_*(X; Z)` of a space. The corpus has
a **THM** that the topological face is empty: cycle rank 0, and no ε-invariant detects
sporadics. **There is no `X` whose homology could carry the Tor summand.**

---

## 2. THE REFUTATION — two computations

### 2.1 A sporadic is NOT an element of `ker(M ⊗ F_p)`

Your map is `M : Z^n → Z[ζ_n]^w`. Over `Z`, `Z[ζ_64] ≅ Z^32`, so `M ⊗ F_p` has target
`(Z[ζ]⊗F_p)^w = ((Z/p)[x]/(x^32+1))^w` — **32 coordinates per power sum**. The *sporadic*
condition is vanishing after the **further** quotient `Z[ζ] → Z[ζ]/P = F_p`, which is **one**
coordinate. These are different conditions, and the difference is not subtle.

Taking a genuine sporadic at `p = 7937` (support-6 balanced, non-char-0, found by exhaustive
search):

```
sporadic witness at p=7937:   +1 at (0, 1, 19)   -1 at (5, 14, 23)
balanced? sum = 0    support = 6

(B) image in Z[zeta]/P = F_p   (the sporadic condition):
    sum c_i g^i   mod p = 0
    sum c_i g^2i  mod p = 0                       <-- vanishes

(A) image in Z[zeta] (x) F_p = (Z/p)[x]/(x^32+1)  (what Tor over Z measures):
    chat(1) coords all zero mod p?  False   nonzero coords: 6
    chat(2) coords all zero mod p?  False   nonzero coords: 6      <-- does NOT vanish

char 0: chat(1) = 0 in Z[zeta]?  False
```

**The sporadic satisfies the sporadic condition and fails the `ker(M ⊗ F_p)` condition in 6 of
32 coordinates.** So the proposed identification

> "A SPORADIC IS AN ELEMENT OF ker(M ⊗ F_p) NOT IN ker(M) ⊗ F_p"

**is false.** The sporadic is not in `ker(M ⊗ F_p)` at all. The operation that manufactures
sporadics is **localization at a height-one prime `P` of `Z[ζ_n]`** — one of the `φ(n)` primes
above `p` — not base change `Z → Z/p`. Your list's *Localization of a module* link names the
right operation; the UCT/Tor link names the wrong base.

This is the corpus's own banked caution, in `RIGIDITY15.THM` (THM): "R15.3's multiplicity
count (p^{q/2} | Res) is **NOT a mod-p statement — reduction mod p collapses the band into one
condition and forgets multiplicity**".

### 2.2 The module IS flat at every admissible prime — unconditionally — and harith is open anyway

Do it properly over `R = Z[ζ_64]` (class number 1 here, so SNF exists). `M_R : R^n → R^w`,
`w = 2`. Flatness of `coker M_R` at `P` ⟺ `Tor_1^R(coker, R/P) = 0` ⟺ the `w×w` minors are not
all in `P`. The minors are `ζ^{i+2j} − ζ^{j+2i} = ζ^{i+j}(ζ^{j} − ζ^{i})`. Computing every one
of them exactly (Bareiss determinant of the multiplication matrix on `Z[x]/(x^32+1)`):

```
distinct |N(2x2 minor)| values: [2, 4, 16, 256, 65536, 4294967296]
zero minors present (degenerate column pairs)?  False
EVERY nonzero minor norm a power of 2?          True
gcd of all nonzero minor norms = 2
```

**Every minor norm is a power of 2.** So every minor is a **unit at every odd prime**, the
Fitting ideal is the unit ideal at `P`, the SNF at `P` is trivial, and

> **`Tor_1^R(coker M_R, R/P) = 0` for EVERY admissible prime, unconditionally.**

This reproduces `SINGLEROW.MULTIPLICITY.THEOREM`'s banked "the Smith normal form of the mod-p
map is trivial (d_1 = ... = d_q = 1)" by an independent route, and it settles the proposed
identification:

> "harith = THE RELEVANT MODULE IS p-TORSION-FREE AT ADMISSIBLE PRIMES, i.e. FLAT"

**The module is flat at every admissible prime. harith is open. Therefore harith is not
flatness.** The proposed equivalence has a true right-hand side and an open left-hand side —
it is refuted, not merely unproven. The reason is structural and worth keeping: the failure is
**not a rank defect**. Both kernels have the full expected dimension; the entire content is
that a `{−1,0,1}`-**box** meets a lattice in a nonzero point. Boxes are invisible to flatness.

### 2.3 Your item 3 — "hunt for theorems constraining Tor without computing it"

I did, and the hunt is **empty for a reason that supersedes it**. Vanishing criteria (the local
criterion for flatness; Auslander–Buchsbaum; Fitting-ideal support bounds) all conclude
`Tor = 0`. **Here `Tor = 0` is already a theorem** (§2.2). A criterion that certifies a
vanishing which is unconditionally true adds nothing — and, critically, the sporadics survive
that vanishing. So the class you hoped might be non-vacuous is non-vacuous *in general* and
**inert on this object**, because the object's difficulty was never located in Tor. This is
the sharpest available form of the answer to your item 3, and it is stronger than the
"exactly true and exactly vacuous" outcome you pre-registered.

---

## 3. THE READING LIST, ITEM BY ITEM

| # | link | mechanism (1 line) | verdict |
|---|---|---|---|
| 1 | [Torsion (algebra)](https://en.wikipedia.org/wiki/Torsion_(algebra)) | torsion submodule = elements killed by a nonzerodivisor | **Banked**: `SINGLEROW.MULTIPLICITY.THEOREM`, Prong A closed negatively; and §2.2 — the relevant torsion is supported at the prime above **2**, never at admissible `p` |
| 2 | [Analytic torsion](https://en.wikipedia.org/wiki/Analytic_torsion) | regularized determinants of Hodge Laplacians | **Dead**, §5 below — full paragraph as requested |
| 3 | [Universal coefficient theorem](https://en.wikipedia.org/wiki/Universal_coefficient_theorem) | `H(X;Z/p) = H(X;Z)⊗Z/p ⊕ Tor(H(X;Z),Z/p)` | **Refuted twice**: Tor ≡ 0 (§2.2), and the topological face is empty by THM (§1.3) — no `X` to take homology of |
| 4 | [Rank of an abelian group](https://en.wikipedia.org/wiki/Rank_of_an_abelian_group) | free rank / rank-nullity bookkeeping | **Banked and negative**: "band-killing **is not a rank defect at all**" (`SINGLEROW`) — both kernels have full expected rank |
| 5 | [Localization of a module](https://en.wikipedia.org/wiki/Localization_(commutative_algebra)#Localization_of_a_module) | invert everything outside a prime | **Right operation, wrong ring** — the program localizes at `P ⊂ Z[ζ_n]`, not at `p ⊂ Z` (§2.1). Already what R15/R299 do by hand; naming it changes nothing |
| 6 | [Annihilator](https://en.wikipedia.org/wiki/Annihilator_(ring_theory)) | ideal killing a module | **Banked and already computed**: "pairSep's gcd **is** the Fitting-ideal invariant the prong proposes... **the repo has been computing it all along**" |
| 7 | [Arithmetic dynamics](https://en.wikipedia.org/wiki/Arithmetic_dynamics) | heights/orbits of preperiodic points | **Excluded class #18 in new clothes** — §4 below |
| 8 | [Flat module](https://en.wikipedia.org/wiki/Flat_module) | `−⊗M` exact | **Refuted**: flat at every admissible prime unconditionally (§2.2), harith open |

**Screened against the banked spec** (`THE.WALLS.ARE.THE.SPEC.FOUR.CONSTRAINTS` +
`JOHNSON.THREE.CONSTRAINTS`), the whole family fails **constraint (2), split-seeing**:
*"ANY DESIGN WHOSE OUTPUT IS A TOTAL IS DEAD"*, since *"AN INDEX IS A TOTAL"* and
*"PROTECTION IS EXACTLY WHAT MAKES IT BLIND"*. A Tor group, a rank, an elementary divisor, an
annihilator ideal and a torsion invariant are **all totals** — they are indices of the module,
and none of them distinguishes *which* configurations collide. This is the same clause that
killed the Hodge/χ imports in the technique sweep, and it applies here before any
characteristic-p argument is needed.

---

## 4. ARITHMETIC DYNAMICS — it is excluded class #18 in new clothes, and it degenerates besides

Mechanism: study `x ↦ x^2` on `G_m` via heights, preperiodic points, and equidistribution of
orbits.

**It is the banked class.** §5 row 18 is `fold / RG descent on the tower`, reason: "lift
multiplicity matches the counting heuristic to within a percent (**no arithmetic rigidity**);
`Σ log₂ C_u ≈ n/p^γ` needs `γ log₂ p ≳ log₂ n` against a truth needing `≳ 1`. Loss factor =
number of rungs; the diagonal is re-paid at each. **One rung worsens the quantity, 18/18.**"
Our fold **is** `x ↦ x²` on `μ_n`; arithmetic dynamics is the standard vocabulary for that map.
**Answer to your question: yes, it is that class renamed.**

**And it degenerates independently, in the way this program keeps finding.** The field's
classification theorem for our map is total: for `z ↦ z²`, "the points whose orbits are finite
in the complex domain are **the roots of unity and 0**"
(https://arxiv.org/pdf/1704.02661, https://swc-math.github.io/aws/2010/2010BenedettoNotes-09Mar.pdf).
Our domain **is** `μ_n` — so **every point of the domain is preperiodic**, the classification's
output is the whole space, and it separates nothing. This is precisely the degeneration I
recorded for Manin–Mumford in the technique sweep (over `F̄_p` every point is torsion, so the
"unlikely" intersection is universal) reappearing in dynamical vocabulary. It also fails
**split-seeing**: "the set of preperiodic points" is a total.

On the specific question of *counting or divisibility rather than orbit structure*: the
counting results in the field are **finiteness statements for rational preperiodic points of
maps of degree ≥ 2 over number fields**, plus recent preperiodic-point-counting in arithmetic
statistics (https://arxiv.org/html/2606.14468, https://arxiv.org/pdf/2306.00933). These count
**preperiodic points**, of which we have all `n` of them by construction; none of them counts
**fibres of a power-sum map**, and none produces a divisibility statement at a fixed split
prime. **Swept and empty.**

---

## 5. ANALYTIC TORSION — the real paragraph, and the real reason

Mechanism: for a closed odd-dimensional Riemannian manifold `M` with a flat Euclidean bundle,
Ray–Singer torsion is `∏_q det(Δ_q)^{(−1)^q q/2}`, the alternating product of **zeta-regularized
determinants of Hodge Laplacians**; Cheeger–Müller proves it equals Reidemeister torsion
(https://www.pnas.org/doi/10.1073/pnas.74.7.2651, https://ncatlab.org/nlab/show/analytic+torsion).

It is dead, and not by the lazy reason. The lazy reason ("archimedean routes have died here")
is not good enough, because a dead *route* is not a dead *definition*. The real reason is that
**every input the definition requires is a structure the corpus has PROVED absent**, and it is
proved rather than observed:

1. **No inner product, hence no Laplacian.** `THE.FINITE.PLACE.HAS.NEITHER.ORDER.NOR.ANGLE.AND.THE.QUANTIFIER.IS.THE.CLOSED.POINT` (**THM**): Jordan–von Neumann gives that a norm comes from an inner product iff the parallelogram law holds; the `p`-adic absolute value violates it structurally, "**THEREFORE Q_p HAS NO INNER PRODUCT AND HENCE NO ANGLES**", and combined with non-orderability, "**THE FINITE PLACE HAS NEITHER ORDER NOR ANGLE**". A Hodge Laplacian is built from a metric on forms — an *angle* computation. The row states the general consequence explicitly: the two operations the finite place cannot perform are exactly *order comparison* (size bounds) and *angle computation* (Parseval, Cauchy–Schwarz, Gram).
2. **Nothing to take the determinant of.** Ray–Singer needs a spectrum with a zeta function admitting meromorphic continuation. Our object is a finite set; every "spectrum" is a finite multiset and its zeta function is a finite sum needing no continuation — the regularization that *is* the definition's content has nothing to regularize.
3. **The topological side it computes is empty.** Cheeger–Müller identifies analytic with **Reidemeister** torsion, a topological invariant of a CW complex with a flat bundle. R299 (**THM**) proves the topological face empty: cycle rank 0 (the fold tower is a tree), and *"R126 PROVES no eps-invariant quantity can see the sporadics"*. So even granting the analytic side, the quantity it equals is one the corpus has proved blind to the object.
4. **And the archimedean budget is measured spent.** §5 row 3 (geometry of numbers): the bound "`3^{(1−γ)n}` ... **and it is attained**". `HEIGHT.FAMILY.IS.DIRECTION.WRONG...` (DERIV): the whole Mahler/Lehmer family gives **lower** bounds where an upper bound is needed — "the family is LOGICALLY INERT, 0.0000 bits".

**Verdict: dead on definition, not merely on track record — three of the four reasons are THM-graded and none is an appeal to past failure.**

---

## 6. Swept and found empty (recorded so the next round does not re-sweep)

| domain | result | reason |
|---|---|---|
| Tor / UCT / homological algebra over `Z` | **refuted** | `Tor_1 ≡ 0` at every admissible prime (computed); sporadic not in `ker(M⊗F_p)` (computed); topological face empty by THM |
| flatness as a characterization of harith | **refuted** | flat unconditionally at every admissible `p`; harith open |
| elementary divisors / Smith normal form | **banked, negative** | `SINGLEROW.MULTIPLICITY.THEOREM`, R20 Prong A closed negatively |
| annihilator / Fitting ideals | **banked, already computed** | "pairSep's gcd **is** the Fitting-ideal invariant... computing it all along" |
| localization | **right operation, banked implicitly** | at `P ⊂ Z[ζ_n]`, not `p ⊂ Z`; R15/R299 already do it |
| rank of an abelian group | **banked, negative** | "not a rank defect at all" |
| arithmetic dynamics | **empty** | excluded class #18 renamed; classification is total (all of `μ_n` is preperiodic); fails split-seeing |
| analytic torsion / Ray–Singer / Cheeger–Müller | **empty** | no inner product (THM), nothing to regularize, topological side empty (THM), archimedean bound attained |
| vanishing/flatness criteria for Tor | **empty** | they certify a vanishing that is already unconditionally true here |

---

## 7. Ranked first

**`SINGLEROW.MULTIPLICITY.THEOREM` — as a result to *read*, not a route to take.**

It is the one item on this scan that changes what the program should do next, because it
already contains the answer to the framing *and* the answer to the obvious next move. It says
(i) elementary divisors were tried and closed negatively; (ii) the right invariant is the
content ideal and **the repo has been computing it all along**; and (iii) the reason no
refinement helps is a **trade-off theorem** — "MULTIPLICITY COLLAPSES FROM q/2 = 2048 TO 1"
while "archimedean cost multiplied by 1293", so "**BOTH ENDS MOVE THE WRONG WAY**". That is a
priced, structural obstruction to the entire Fitting-ideal/annihilator refinement family, not
a failed attempt.

If a single new item is wanted from this scan, it is the sharpened statement in §2.2, which I
would offer as a **candidate twentieth excluded class** for §5, phrased so it kills the family
rather than the instance:

> **module-theoretic / homological invariants (Tor, flatness, elementary divisors, rank, annihilator).** The syndrome map's `w×w` minors are `ζ^{i+j}(ζ^j − ζ^i)`, whose norms are powers of 2 (computed: `{2, 4, 16, 256, 65536, 2^32}`, none zero), so every minor is a **unit at every admissible prime**: the Fitting ideal is the unit ideal at `P`, the SNF is trivial, and `Tor_1(coker, R/P) = 0` **unconditionally**. The module is flat at every admissible prime while harith is open, so harith is **not** a flatness statement. Band-killing is **not a rank defect**; both kernels have full expected dimension and the entire content is that a `{−1,0,1}`-**box** meets a covolume-`p` lattice in a nonzero point (R299). Boxes are invisible to every invariant in this family, and every such invariant is a **total**, failing banked constraint (2).

Not banked by me. Offered for the coordinator's decision.

---

## 8. File written, and one environment note

`/home/user/proxigap/notes/SCAN_torsion_flatness.md` (this file). Nothing banked, nothing
committed, ledger untouched.

Environment: the **Wolfram MCP server still requires authentication** and is unusable in this
non-interactive session — authorize via claude.ai connector settings, or `/mcp` in an
interactive session. It was not needed here; all cyclotomic norms and determinants were
computed exactly in Python (Bareiss over `Z[x]/(x^32+1)`).

**Sources:**
- [Torsion (algebra)](https://en.wikipedia.org/wiki/Torsion_(algebra)) · [Analytic torsion](https://en.wikipedia.org/wiki/Analytic_torsion) · [Universal coefficient theorem](https://en.wikipedia.org/wiki/Universal_coefficient_theorem) · [Rank of an abelian group](https://en.wikipedia.org/wiki/Rank_of_an_abelian_group) · [Localization of a module](https://en.wikipedia.org/wiki/Localization_(commutative_algebra)#Localization_of_a_module) · [Annihilator](https://en.wikipedia.org/wiki/Annihilator_(ring_theory)) · [Arithmetic dynamics](https://en.wikipedia.org/wiki/Arithmetic_dynamics) · [Flat module](https://en.wikipedia.org/wiki/Flat_module)
- [Ray & Singer, *Analytic torsion and Reidemeister torsion*, PNAS 74 (1977) 2651](https://www.pnas.org/doi/10.1073/pnas.74.7.2651) · [analytic torsion (nLab)](https://ncatlab.org/nlab/show/analytic+torsion)
- [On the Arithmetic Dynamics of Monomial Maps, arXiv:1704.02661](https://arxiv.org/pdf/1704.02661) · [Benedetto, *Non-archimedean dynamics in dimension one*](https://swc-math.github.io/aws/2010/2010BenedettoNotes-09Mar.pdf) · [Counting preperiodic points, arXiv:2606.14468](https://arxiv.org/html/2606.14468) · [Distribution of preperiodic points, arXiv:2306.00933](https://arxiv.org/pdf/2306.00933)
