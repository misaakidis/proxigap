# R308 — THE SPORADICS, OPENED

Brief: `notes/BRIEF_R308_open_the_sporadics.md`, committed **before** the round at 3f958e3
(ninth brief under R298's remedy).
Verification: `experiments/r308_open_the_sporadics.py`, transcript `..._out.txt`
(exit 0, **19 checks, zero inconsistent**). Pure stdlib.
**Wolfram MCP remains unauthorized this session**; nothing here needed it.
Every carried number re-derived (R289), and the Burnside counts re-derived **from the
explicit sets** rather than from the counting formula.

---

## THE THREE RESULTS

> **1. THE CENTREPIECE — R307's headline SURVIVES.** The sporadic orbits at 7937, 14657
> and 15809 are **pairwise disjoint**, at the level of orbits *and* of sets. No shared
> configuration. It is about the prime.
>
> **2. THE PERTURBATIVE PICTURE DOES NOT EXIST.** 32 of 33 sporadic orbits sit at distance
> ≥ 2 from the loosest block family (35,960 sets), and **all 33** sit at distance ≥ 3 from
> the crystalline family. Sporadics are not blocks with a few elements moved. This is what
> the brief most wanted to find and it is **absent** (R269).
>
> **3. THE FIND — A THIRD SPECIES.** Exactly one orbit,
> **(0, 2, 9, 14, 32, 34, 41, 46)**, is **antipodally symmetric**: c = 0, four full
> antipodal pairs, fold-invariant, **N(p₁) = 0 exactly**. Its *first* syndrome vanishes in
> **characteristic zero**; only its second is a mod-p accident. **Half-crystalline** — and
> R299's (32,8) description does not contain it.

---

## 0. Extraction, and the counts re-derived from the objects

Sets containing 0 recovered by meet-in-the-middle on Z/64 ∖ {0} (choose 7), with the
dict side held at sizes ≤ 3 so the subsets themselves could be stored. Then reduced to
translation orbits and the 8 crystalline orbits removed.

| p | sets containing 0 | orbits | crystalline | **SPORADIC** |
|---|---|---|---|---|
| 7937 | 203 | 32 | 8 | **24** |
| 14657 | 55 | 13 | 8 | **5** |
| 15809 | 47 | 12 | 8 | **4** |

R307's Burnside counts (24 / 5 / 4) and Λ₀ = 120 sets in 8 orbits **reproduce from the
explicit sets**, by a route that shares no code with the counting sweep. Null re-derived:
μ = 1.0978 at (64,8,7937).

## 1. THE CENTREPIECE — run first, as instructed

    7937 ∩ 14657 = ∅        7937 ∩ 15809 = ∅        14657 ∩ 15809 = ∅

**Pairwise disjoint, and disjoint at the level of individual sets too**, not merely orbits.
So the anomaly is **not** "one distinguished configuration whose separator these three
primes happen to divide". Membership is genuinely p-dependent — the same structure the
corpus banks at (32,8), where the families at 1153 and 1217 have intersection exactly zero.

**R307's headline survives the one test that could have overturned it.** The question stays
where R307 left it: what do 7937, 14657 and 15809 share? `v₂(p−1)` stays refuted.

## 2. The objects themselves — printed, because nobody has looked

All 33 are in the transcript with their v₂ profiles. A sample of the 24 at 7937:

    (0, 1, 3, 15, 39, 42, 48, 55)     (0, 2, 4, 12, 18, 28, 48, 52)
    (0, 1, 7, 15, 16, 35, 42, 55)     (0, 2, 5, 23, 32, 34, 46, 50)
    (0, 1, 16, 40, 45, 49, 56, 61)    (0, 2, 9, 14, 32, 34, 41, 46)   <- the find
    (0, 2, 9, 12, 32, 39, 41, 57)     (0, 4, 14, 20, 32, 41, 52, 59)

## 3. Feature 2 — distance to a block. **The structure the brief wanted is absent.**

Three block families from the subgroup lattice of Z/64: `F8` (one coset of ⟨8⟩, 8 sets),
`F16` (two cosets of ⟨16⟩ = the crystalline family, 120 sets), `F32` (four antipodal
pairs, 35,960 sets). Distance = 8 − |S ∩ T|.

| family | distance distribution over the 33 |
|---|---|
| F32 | **0: 1**, 2: 6, 3: 8, 4: 18 |
| F16 | 3: 10, 4: 23 |
| F8 | 4: 8, 5: 12, 6: 13 |

**MY DRAFTED ABSENCE CLAIM WAS FALSE AND MY OWN CHECK CAUGHT IT** (R299g, fourth time this
session). I wrote "no sporadic orbit is a near-block". **One of the 33 is exactly a block.**

With that exception recorded rather than smoothed away: **32 of 33 sit at distance ≥ 2 from
F32**, the loosest and by far the largest family, and **all 33 sit at distance ≥ 3 from the
crystalline family F16**. There is no sporadic that is a crystal with one or two elements
moved. **The perturbative picture does not exist at this cell** — and the single exception
is not a perturbation either, but an exact block of the coarsest kind.

## 4. Features 3, 5, 8 — the antipodal coordinate, and the find

**A framing slip in the brief, flagged.** The brief asks for `c = 1_A − 1_B` on a pair
(A,B). **The object this round holds is not a pair**: at (64,8) a sporadic is a *single*
8-subset with two vanishing Fourier coefficients. The pair formulation belongs to the
(n,t,q) collision thread. The correct analogue — and the corpus's own coordinate — is
R299/R300's antipodal **difference** `c_r = [r∈S] − [r+32∈S]` and **sum** `a_r`. Reported
in those.

    ‖c‖² over the 33 sporadic orbits:   0: 1,   4: 6,   6: 8,   8: 18

### THE FIND — (0, 2, 9, 14, 32, 34, 41, 46)

Exactly one orbit has **c = 0**: all four antipodal pairs full ({0,32}, {2,34}, {9,41},
{14,46}), **fold-invariant**, **antipodally symmetric**, support a union of ⟨32⟩-cosets,
and — the arithmetic signature — **N(p₁) = 0 exactly**, verified by the negacyclic
determinant.

`c = 0` means **p₁ vanishes in characteristic zero**. So this object is **half-crystalline**:
its first syndrome is a genuine char-0 identity, and only its *second* is a mod-p accident.
It is not crystalline (p₂ does not vanish over Z, which is why it is not among the 120), and
it is not a generic sporadic. **A third species.**

**R299's (32,8) description does not contain it**: there every sporadic nucleus is `ζ^a v`
or `ζ^a(i−1)v` with ‖v‖² = 4, so ‖c‖² ∈ {4,8} and c ≠ 0 always.

### Feature 8 — R300's lattice reading does NOT extend

R300 measured λ₁² ∈ {4,5} at (32,8) with the nucleus weight spectrum **{4, 8}**. Here the
spectrum is **{0, 4, 6, 8}** — broader, with weight 6 present (impossible under R299's
(32,8) form) and weight 0 present (the find). **The tight two-value spectrum is cell-local.**

## 5. Features 3 (cont.) and 4 — support and the fold tower

- **R269 ABSENCE: no sporadic support is an arithmetic progression.** 0 of 33.
- **Exactly one support is a union of cosets** — the same half-crystalline orbit.
  The other 32 are unstructured in this sense.
- **The v₂ profile does not concentrate**: 22 distinct profiles over 33 orbits, the modal
  one occurring 4 times. **The fold tower does not organise the sporadics** — recorded as
  an absence, since the tower is the corpus's own coordinate and the natural place to look.

## 6. Feature 6 — 24 objects, not one object seen 24 ways

At each of the three primes, the only unit `u` with `u·(orbit set) = orbit set` is **u = 1**
— confirming R306's finding at this cell. The 24 orbits at 7937 fall into **24 distinct
unit-classes**. **No orbit's complement (m = 56) is a sporadic orbit.** So they are 24
genuinely distinct objects.

## 7. Feature 7 — the norm, and it **straddles** rather than separating

Norms computed exactly as negacyclic-circulant determinants in Z[ζ₆₄] and factored
completely (trial division + Pollard rho; **zero unresolved cofactors**, so R301's
factorisation-cost axis does not bind at φ = 32). p divides N(p₁) for every sporadic, as it
must — a sanity check on the whole extraction.

Of the 32 with nonzero norm: **24 have largest prime factor ≤ the defining prime** (norms
are 2^a times powers of p and small primes — *smooth apart from p*), and **3 carry a prime
factor above 10⁶**, the largest being **195,576,833**.

R305 found the height-extremal configuration is the **smoothest** possible value and
therefore contributes nothing to P_max. **The sporadic population straddles that
coordinate** — neither identified with the height-extremal locus nor disjoint from it.
**Recorded as a mixture rather than forced to a side.**

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298)

Six checkable citations. **Zero load-bearing errors** — third brief running with none.

**Correct (six).** R307's closing recommendation quoted verbatim; 24 orbits at (64,8,7937)
against a null of 1.098 (both re-derived exactly); the Burnside correction and Λ₀ = 120 =
C(16,2) with 8 non-free orbits; R306's `p_k(σS) = (−1)^k p_k(S)`; R300's λ₁² ∈ {4,5} at
(32,8); R305's height-extremal-is-smoothest finding.

**One framing slip, not a citation error** (§4): the brief specifies the measurement on a
pair (A,B) with `c = 1_A − 1_B`, but the (64,8) object is a single set. Adapted to the
antipodal difference, which is the corpus's own coordinate for exactly this.

**NO RULE IS MINTED.** R269 did the work it exists to do — three times, and it caught my
own overreach twice.

## SPAN (R294) AND WHAT IS NOT SETTLED

**One cell**, (n,m) = (64,8), three primes. The half-crystalline species is **one object**;
whether it is a general phenomenon or a coincidence at 7937 is untested, and the cheapest
test is whether c = 0 sporadics exist at other primes and other cells — a well-posed
question this round does not answer. No prime class explains 7937, 14657, 15809; that
remains the open question R307 left.

## LEDGER / GATES / BIT-GAIN

**Counting law.** Opening 33 objects supplies no constraint, no bound and no computation on
harith. The find is one configuration at one cell; the absences are absences.
**BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer, a subset of
Z/64, or an element of Z[ζ₆₄].

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **403** applications /
**0** passes; rendering map **50** invocations / **0** maps. Ledger **803 → 805**
(+2 claims, 3 typed edges), lint **0 problem(s) / 805 claims**.

**Views**: `git diff --stat corpus/views/` checked against HEAD before commit; typed-link
counts rise, not fall. Regenerations left out of the commit as in R303/R306/R307.
