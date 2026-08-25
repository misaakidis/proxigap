# PRIZE ROUND 509 — the root comparison formalized: descent bisimulation, receipts in the cyclotomic-number lattice, and the fold lemma as a rewriting problem

**2026-08-25. Analytical/symbolic.** Formalizing "read both values to the singularity and match
receipts" (R508). The formal objects: a **descent dynamical system** whose transitions are the
pinning eliminations, a **bisimulation** as the equality notion, and — the round's substantive
finding — the receipts live in the **cyclotomic-number lattice**, where the fold's own
distribution relation is the level-shifting rule and the classical completeness theorem for
cyclotomic-number relations anchors the calculus. The fold lemma becomes a *rewriting problem* in
an explicit, classically-understood relation system.

---

## 1. The descent dynamics `[definitions + P for the transitions]`

- **States**: `(N, D, θ)` — a length, a value-producing datum `D` (a stratum seed `(V, U,
  \text{window})` or a base seed `(W, \text{window})`), and an accumulated twist `θ ∈ ℤ[ζ]`.
- **Transitions** (one fold): the pinning elimination (R507) descends `D` to a level-`N/2` datum
  and **emits** its twist into `θ` (`θ ↦ θ·\text{twist}`). Proved at the computed `(a,u)`; the
  general transition is the mechanical Sylvester elimination (B84).
- **Silent moves**: the failure groupoid's generators (grain; strata re-bookings; adjacent-family
  moves — B103).
- **Termination**: the root, where the residual datum is a unit (grain).

> ### **Value = root-unit × the product of emitted twists.** Two seeds have equal values iff they are **bisimilar**: their descents can be matched step-by-step (silent moves allowed) with equal accumulated twists up to units, meeting at the root. "Building and verifying meet at every rung" is the bisimulation's coinduction; B102's Bellman uniqueness is its engine.

## 2. The receipts are cyclotomic numbers `[P — one line each]`

Every emitted twist is built from carry-resultants, and every resultant factor is a **cyclotomic
number** up to units:

> `u_i + u_j = u_i(1 + ζ^{Δ}) = (\text{unit})·(1 − ζ^{Δ + n/2})` — every pairwise sum is
> `unit × (1 − ζ^e)`.

And the tower's level-shifting rule for these is the fold's own **distribution (norm) relation**:

> `N_{2N→N}(1 − ζ_{2N}^e) = (1 − ζ_{2N}^e)(1 + ζ_{2N}^e) = 1 − ζ_N^e` — *the fold identity of
> cyclotomic numbers*: a level-`2N` factor and its antipodal twin fuse into one level-`N` factor.

So a receipt is an **exponent vector over the cyclotomic-number lattice** (which `(1 − ζ^e)`'s, at
which levels, to which powers), the root comparison is receipt equality **modulo the relation
lattice**, and the classical completeness theorem for cyclotomic-number relations
(Bass/Ennola: the distribution and Galois relations generate all multiplicative relations up to
units and torsion) says the calculus is **complete** — nothing outside it can make two receipts
collide. The one structure beyond the pure lattice: the `ε`-denominators of the pinned twists
(`\mathrm{Res}/ε_1`), whose integrality **on the family** couples adjacent levels — the third
generator's algebraic face, carried by the conditions (`ε_1 \mid ε_3w_1`-type, from (II)).

## 3. The fold lemma as rewriting `[the formal target]`

- **The base program** emits its twists level by level: one carry-resultant per fold, down to the
  root — a receipt in "standard form".
- **The stratum program** emits a large twist **early** (`\mathrm{Res}(A_U,B_U)/ε_1` at the first
  fold) and then descends its shared locator's scalar.

> ### **Fold lemma, receipt form**: every stratum receipt **rewrites**, via the distribution relations (+ Galois + units), into a base receipt — and conversely. Equality of value sets = the rewriting system's confluence between the two emission patterns.

The rung-3 leak, in these terms: the `(1,1)` split's early twist (`ε_3·\mathrm{Res}/ε_1`) contains
a factor (`ε_3` — a *sum*, not a cyclotomic-number product) that the one-fold-short descent cannot
rewrite into standard form — **the leak is a receipt visibly outside the base pattern**, and the
calculus proves *non*-membership as readily as membership. (To be executed: the 64 leaked values'
receipts, from the stored data.)

## 4. Why this formalization is the right one

- It is **on-domain and classical**: the receipt lattice is the cyclotomic-number/Kubert–Lang
  distribution structure — the smooth domain's own multiplicative theory, with a completeness
  theorem already in the literature.
- It is **counting-free**: membership and non-membership are decided by rewriting in an explicit
  relation calculus.
- It realizes the Merkle intuition exactly: the receipt is the commitment's audit trail; the
  distribution relation is what one fold does to the trail; bisimulation is "the two audits agree
  at every rung"; the root is where trails are compared.
- The remaining mathematics is localized: **(i)** the general pinned transition (mechanical);
  **(ii)** the rewriting confluence at one fold of the lowest rung (`(4,4)`: does
  `\mathrm{Res}/ε_1 ·` (level-`N` scalar receipt) rewrite to a base emission? — one concrete
  calculation in the calculus); **(iii)** the `ε`-integrality bookkeeping (the level coupling).

## 5. Owed

1. Execute the `(4,4)` rewriting calculation — the fold lemma's first full case in the calculus.
2. The leak's receipts extracted and shown non-rewritable (the boundary term *computed* in the
   calculus).
3. The base evaluation (rung 2) as scoped; then the ladder.

## Fences

§1's definitions are standard once stated; the transitions are proved where the pinning is
(R507's cases; general case mechanical). §2's identities are one-liners; the completeness anchor
is classical (cited, not re-proved) and applies to the unit-modulo multiplicative structure — the
`ε`-coupling is *outside* it and handled by the family's integrality, proved at the checked cases.
§3 is the formal target, not yet executed. **The prize is not proved.**
