# What causes a conflict, and how someone would fabricate one

*2026-09-17. Harness `experiments/ns1003fg_adversary.py` (`PASS A1 … A5`, ~3 min, stdlib).
Defensive analysis of the prize's own safety claim. **`(K1)` and the prize are not proved — "no
attack found" is not a safety proof.***

---

## 1. Two definitions, both banked, and they are the same event

**Combinatorial** (`PRIZE_PROOF_ROUND335 §4`). A **conflict** is an edge of the conflict graph
`G1`: vertices are the `k`-subsets (decoding supports), and an edge joins two that agree in `≥ k`
points. At **rung 0** — unique decoding, agreement `≥ k` — the MDS balls of radius `(d−1)/2` have
disjoint interiors, so

> **`G1` is edgeless: at the unique-decoding radius a conflict cannot exist.**

That is the strong antichain of decoding supports. Edges appear only **above** the unique-decoding
radius, where the balls begin to overlap. `ROUND272`'s model formulation says what an edge is
concretely: *"every conflict is a shared `±`-free 3-core"*.

**Algebraic** (`NS1003 §105(c)`). A **collision** is a section with `e_j(T) = 0` — *"a sign pattern
on the domain under which the antipodal subset-sum counts balance at every position"* — which is
exactly `(K1)`'s negation.

**Ball language** (`ROUND602 §1`) makes them one statement:

> **death at record `j` = the `j`-sum multiset admits a perfect pairing into deep siblings** —
> matched sums agree on every bit below the top and differ at the top.

---

## 2. The cause is one thing, and it is forced by Lam–Leung

A vanishing sum of `H`-th roots of unity is an `ℕ`-combination of `μ_p`-cosets, `p ∣ H`. At
`H = 2^k` the **only** available coset is the antipodal pair `\{z, −z\}`. So:

> **A conflict requires antipodal cancellation among the `j`-subset sums.**
> Fold-injectivity forbids antipodal pairs among the **inputs**. Whether the cancellation can
> re-emerge one level up, among the **subset sums**, is exactly `(K1)` — and is open.

This is why the subgroup lattice being a *chain* (`ns1003fe` C2) is the whole content: at a
conductor with an odd prime factor there is a *second*, independent coset to use.

---

## 3. The fabrication that works — free, deterministic, no search `[P]`

> For any odd `p ∣ H`, take **`T = \{0,\;H/p,\;2H/p,\;…,\;(p−1)H/p\}`**.
> It is **pair-free** (an antipodal pair needs a difference `H/2`, never a multiple of `H/p` for
> odd `p`) and **`e_1(T) = Σ_{i<p}ζ_p^{\,i} = 0`**.

Verified at all **36** conductors `H = p·2^a` for `p ∈ \{3,5,7,11,13,17\}`, `a ≤ 5` (A1). The
smallest: `H = 6`, `T = \{0,2,4\}` — no two differ by 3, and `1 + ω + ω^2 = 0`.

**Cost: zero.** One line, no search, no solver. This is the *coset union* that `§105(c)` reports as
the only source of vanishing records in the exhaustive censuses.

---

## 4. Why that attack has no input at a two-power conductor `[P]`, exhaustive

Over **all** subsets of `ℤ/H`, not just pair-free ones (A2):

| `H` | subsets | with a vanishing record | of those, containing an antipodal pair |
|---|---|---|---|
| `8` | `247` | `39` | **`39`** |
| `16` | `65\,519` | `2\,207` | **`2\,207`** |

> **Every vanishing record at `H = 8` and `H = 16` comes from a set that contains an antipodal
> pair.** Not most — all of them.

So at a two-power conductor the fabrication needs precisely the one coset the hypothesis removes by
construction. That is the whole of `(K1)`, stated as an attack requirement.

**Fence.** Exhaustive at `H = 8, 16`; `[T]` beyond. **The prize is not proved.**

---

## 5. The accidental route finds nothing `[T]`

`5\,788` random pair-free sets, `37\,865` `(set, j)` cells at `h = 8, 16, 32`: **zero** vanishing
records (A3). Consistent with `§105(c)`'s *"no vanishing record has been found for any pair-free set
at any conductor"*.

---

## 6. What an attacker *can* do today — and why it is not a conflict

`§105(c)`: the record mod `8` is a **quadratic form in the sign bits** (`§93` Thm 1), so an attacker
who wants to **pass the cheap certificate** at depth `≥ 5` solves a quadratic system over `𝔽_2`, and
often will — `§105(b)` measured `15/40` and `21/40` of random sections already doing so at conductor
`256`, against `0/40` at depth `4`.

**That targets the test, not the record.** Failing the band test proves nothing either way. The
record itself stays a unit times a finite power of `𝔭`:

| family | sections | min `v` | median `v` | max `v` | **actually zero** |
|---|---|---|---|---|---|
| `h=16, d=8, j=5` | 200 | 8 | 8 | 8 | **0** |
| `h=32, d=16, j=7` | 60 | 38 | 38 | 49 | **0** |
| `h=32, d=8, j=7` | 60 | 38 | 38 | 40 | **0** |

**`[X]` A measurement I corrected before banking.** My first version of A4 used `v ≥ 3` as a proxy
for "the three-digit band test is inconclusive" and reported `100 %` at every family. That proxy is
**vacuous**: the band is a three-digit projection *relative to a family's ground*, not an absolute
threshold, and every record here is far deeper than 3. The table above reports what was actually
measured; `§105(b)`'s inconclusive rates are **cited, not re-derived**.

**Fence.** A4 measured on the stated samples. **The prize is not proved.**

---

## 7. How far the best attempt gets `[T]`

| `h` | deepest `v` reached by search | a collision needs | campaign records sit near `3h/2` |
|---|---|---|---|
| 8 | 8 | `∞` | 12 |
| 16 | 26 | `∞` | 24 |
| 32 | 28 | `∞` | 48 |

Every record found is finite. The gap between "deep" and "a conflict" is **every remaining digit** —
`§105(c)`'s point that a collision at valuation `≈ 3h/2` would need all `≈ 3h/2` further digits to
cancel collectively, *"for which no structure is known that an attacker could steer"*.

---

## 8. Where an attacker's freedom actually lives

Worth naming, from `ns1003ff`: the merge tree's **even ties**. At every depth, `22–61 %` of nodes
have a parent whose valuation is **not** determined by the children's valuation profiles. That is not
itself a conflict — but it is the only place in the whole structure where the record is not pinned by
the data one level down, and unlike the binomial form's tie (`ns1003fe`) it is **coordinate-free**,
so it cannot be argued away by a change of representation.

An attack, if one exists, has to live there: it would have to steer a collective cancellation through
`≈ 3h/2` digits of even ties. Nothing in the campaign knows how to do that, and nothing in the
campaign proves it impossible.

**Fence.** §8 is assessment. **`(K1)` and the prize are not proved.**
