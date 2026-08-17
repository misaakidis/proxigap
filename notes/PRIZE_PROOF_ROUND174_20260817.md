# THE PRIZE — ROUND 174 (brainstorm): **the crystal is not unique** — there is one for every Möbius involution of `μ_n`, and they are the fold's and Chebyshev's pullbacks; plus the T-count/list correction that derives 151-A

**2026-08-17.** Brainstorming R172's formulation produced a structural correction worth more than
a new bound.

## 1. Setting: `T` is a divisor of `X^n − 1`, and the crystal is a *pullback*

R172: `T ↔ P_T = ∏_{y∈T}(X−y)`, and since `X^n − 1 = ∏_{y∈μ_n}(X−y)`, the admissible `T` are
exactly the **monic degree-`d` divisors of `X^n − 1`** (`d = n−k−a`); the rung-`a` criterion is
`a` linear conditions on the coefficient vector.

The crystal works because antipodal `T` give `P_T = (X−y₀)·Q(X²)` — a family spanning only
`(n−k)/2` dimensions, so **one word can annihilate the entire band**. In one phrase: *the crystal
is the set of divisors pulled back along the fold*, which is exactly the campaign's
"cover-pulling" / R170's "Julia-covering" made literal.

> **Attribution (added R175):** this pullback family is the corpus's **condensate**
> (`notes/converse_condensate_2power.md`: *"the locator is a pullback along the `t`-fold FRI fold
> `x ↦ x^{2^t}`"*, with a converse theorem and Lean files). §1 is a **rediscovery**; credit belongs
> there. What is new below is §2.

## 2. The finding: `x ↦ −x` is not the only involution

The Möbius maps preserving `μ_n` are the rotations `x ↦ ζx` and the **inversions `x ↦ c/x`**.
An inversion is fixed-point-free iff `x² = c` is unsolvable in `μ_n`, i.e. iff `c` is a
**non-square** — `n/2` of them. Its pairs are `{y, c/y}` with
`(X−y)(X−c/y) = X² − (y + c/y)X + c`, so an `ι_c`-symmetric set has

> `P_T(X) = X^m · Q(X + c/X)`  — a **Joukowski/Chebyshev pullback**,

spanning `span{X^{m−i}(X²+c)^i}`, again of dimension `(n−k)/2`. **So the same trick applies, and
every such involution yields a crystal of the same size.**

**Verified exhaustively at `n=16, k=8, p=100049`** (`experiments/prize_round174_involution_crystals_20260817.py`),
all `C(16,7)` sets `T` enumerated:

| involution | T-count | all symmetric? |
|---|---|---|
| `x ↦ −x` (the known crystal) | **35** | 35/35 |
| `x ↦ α^c/x`, `c = 1,3,5,7,9,11,13,15` (non-squares) | **35** each | 35/35 each |
| `x ↦ 1/x` (square `c`, `y₀` = a fixed point) | 35 | 35/35 |
| `x ↦ α²/x` (square `c`, `y₀` *not* a fixed point) | 24 | 20/24 — degraded |

`35 = C(7,3)` is exactly the predicted `C(n/2−1,(n−k−2)/2)`. Forward-checked at `n=32` and
`n=64` (1500 sampled family members per involution, **zero criterion failures**), with the
`W`-space of the predicted dimension `(n−k)/2` (4, 8, 16).

**Two structurally inequivalent types.** `x↦−x` is a *rotation* and `x↦c/x` is a *reflection* —
different conjugacy classes in `PGL₂`, so these are not related by the domain's symmetry group.
Counting `(involution, marked point y₀)` pairs at `n=256`: `256` antipodal `+ 128·256`
non-square-inversion `+ 128·2` square-inversion `≈ 2^{15}` crystal families, each carrying a
`64`-dimensional space of admissible syndromes.

> ### The extremal locus is not a point. It is `≈ 2^{15}` families of dimension 64, indexed by the degree-2 Möbius quotients of `μ_n` — precisely the power map (the fold) and the Joukowski/Chebyshev map, which R170 identified as two of the three exceptional families of complex dynamics.

## 3. The T-count / list correction — and why it *derives* 151-A

R172 spoke of "the list" where it counted `T`. These differ:

`T\text{-count}(a) = Σ_{b≥a} L_b · C(k+b, k+a)`, `L_b` = #codewords at agreement exactly `k+b`.

Equivalently — and this is the clean form — **the rung-`a` list is the number of vectors of
weight `≤ n−k−a` in the coset of `w`**, and each valid `T` is a superset of one such support.
Two consequences:

- **The crystal is *pure*.** All 35 of its `T` give *distinct* codewords, because rung 2 is
  empty (R172, measured): two `T` giving the same codeword would force agreement `≥ k+2`.
  So for the crystal, T-count = list. (This makes R172's construction airtight.)
- **The big impure families are the near-codewords, and they collapse.** For any fixed `g` of
  degree `s` splitting in `μ_n`, the family `{g·h}` has `C(n−s,d−s)` members (e.g. `2^{252.7}` at
  `s=1`) and lies in a codimension-`s` subspace — but every member contains `supp(g)`, so they
  all give the **same** codeword. In apolarity terms the moment functional has rank `s`, its
  apolar ideal `F^⊥ = (g_s, g_{d+2−s})` contains `g_s`, and all multiples of `g_s` are one
  codeword. **That is Theorem 151-A** ("genuine Prony rank `≤ a` ⟹ list `≤ 1`), derived rather
  than assumed.

So the sharp question is purity: *which linear sections of the divisor set are large **and**
pure?* The crystal families of §2 are the known answer at codimension 1; safety at rung 2 asks
that none exist at codimension 2.

## 4. What this changes

Nothing about the bounds — all crystals have the same size, so the list is still `≈2^{125}` and
`δ*_list ≤ 126/256` stands. What changes is the **difficulty estimate for the sharp half**:

> The campaign's rung-3 route (R165: inverse-LO **stability** — "the extremal fiber is the
> crystal and near-extremal fibers are near-crystal") must now classify a `≈2^{15}`-component,
> 64-dimensional extremal variety rather than a single orbit. Stability theorems are hard exactly
> in proportion to the size of their extremal locus, and this one is far larger than assumed.

It also sharpens the target: the extremals found so far are *exactly* the degree-2 Möbius
quotients. A natural conjecture, and the right next question:

> **Conjecture 174-A.** Every maximal pure rung-1 family is a pullback along a degree-2 Möbius
> quotient of `μ_n` (equivalently: along the fold or a Joukowski map), marked at one point.

If true, the extremal classification is complete and rung-3 stability becomes a statement about
one explicit variety. It is testable: exhaust `n=16` over all syndromes and check that no
non-pullback family reaches 35.

## Fences

§2's verification at `n=16` is **exhaustive over all `T`** for each of the 10 involutions listed;
`n=32`/`n=64` are forward checks (family ⊆ criterion), not exhaustive maxima. §2's count `2^{15}`
is a count of `(involution, y₀)` pairs, not of inequivalent orbits — the *proved* inequivalence
is only the rotation-vs-reflection dichotomy. §3's identities are exact; the derivation of 151-A
is a re-derivation in the apolarity language, not a new theorem. §4's Conjecture 174-A is
**untested** — the natural next experiment. **No bound moved. The prize is not proved.**
