# THE PRIZE — ROUND 657 (2026-08-28): THE DIGIT LADDER — closed forms for the low ANF digits of the mod-4 kill operator, the **3-digit prefix collapse**, and two negative results owned (the two-line descent invariant is FALSE; one certificate family was vacuous)

**Script:** `experiments/r657_ladder.py` (assert-driven, all sections pass). Continues R656 by
climbing the digit ladder of the kill operator with nothing but Boolean-ring, ANF and ultrametric
tools, as instructed.

---

## 1. THE DIGIT CALCULUS `[P]`

In the `w`-basis `R_h = 𝔽₂[w]/(w^h)` multiplication is ordinary polynomial multiplication, so

> `digit_k(fg) = Σ_{i+j=k} digit_i(f)·digit_j(g)` (convolution), and by Lucas `digit_i(x^s) = [i ⊆ s]`,
> while squares are supported on **even** digits: `digit_{2j}(g²) = digit_j(g)`, `digit_{odd}(g²) = 0`.

The kill operator's rows are `Ψ(x^s) = x^s·e₂(S∖s)` (verified against an independent construction),
and with `u := e₂+e₁²`, `a_s := e₁+x^s`, `N(a,b) := a²+ab+b²`:

> `e₂(S∖s) = u + N(a_s, x^s)`.

Those four facts give everything below — no Newton work, no sums, no sporadics.

## 2. THE LOW RUNGS, IN CLOSED FORM `[P + verified exact]`

> ### `digit₀(Ψ(x^s)) = 0` (R656)
> ### `digit₁(Ψ(x^s)) = d₁(u) + d₁(e₁) + n·(s mod 2)`
> ### `digit₂(Ψ(x^s)) = d₂(u) + d₁(e₁) + d₂(e₁) + (s mod 2)·(1 + d₁(u))`

(`n = |S|`, `d_k = digit_k`.) Both formulas verified exact on every Boolean survivor at `h = 8, 16`.

**Rung 1 has a dichotomy.** For `n` even (which the Boolean phase forces up to `n ≡ 1 mod 4`) the
`s`-dependence drops out, so with `γ := d₁(u) + d₁(e₁)`: either `γ = 0` and `digit₁` annihilates the
**whole** row space — a second certificate — or `γ = 1`, every row has `digit₁ = 1`, and then
`digit₁(Ψ(d)) = |D| mod 2` for `d = Σ_{s∈D}x^s`: not a kill but a **parity constraint on the
solution set**.

## 3. THE PREFIX COLLAPSE `[P + verified]`

`digit₂` involves `[2 ⊆ s]` twice — through `digit₂(a_s)` and through `digit₂(a_sx^s)` — and the two
occurrences **cancel**. Hence:

> ### The first three ANF digits of every row depend on `s` **only through `s mod 2`**. The 3-digit prefix of the row space therefore has rank `≤ 2` inside a 3-dimensional space: **a free annihilating functional always exists at depth 3.**

Measured: each member's rows realise at most 2 distinct 3-digit prefixes (`h = 8`: always 1;
`h = 16`: 1 for 8 members, 2 for 32), prefix rank `≤ 1`. The depth-3 certificate kills 32/40 at
`h = 16` — the same set as `ε`, because the residue's `F` also has vanishing low digits.

The collapse does not continue for free: `digit_k` depends on `s` through `[i ⊆ s]` for `i ≤ k`,
i.e. through `s mod 2^{⌊log₂k⌋+1}`, and beyond depth 3 the class count overtakes the prefix
dimension. **Depth 3 is where the free functional runs out.**

## 4. THE VALUATION CERTIFICATE `[P]`

`span(rows) ⊆ (w^ν)` with `ν := min_s v(e₂(S∖s))`, so **`v(F) < ν` kills** — an ideal-theoretic
strengthening of R656 (which is the case `ν ≥ 1`, proved, with `v(F) = 0`). Coverage: 4/4, 32/40,
**576/656** at `h = 8/16/32`, leaving **80** at `h = 32` (masses 10, 18, 26; ranks `n−3`, `n−3`,
`n−5`).

## 5. TWO NEGATIVE RESULTS, OWNED `[M]`

**(a) The two-line descent invariant is FALSE.** The merge brackets give, for a collision with both
children nonempty, `v(e₃(A)) = v(e₁(A)) + v(e₂(B))` and `v(e₃(B)) = v(e₂(A)) + v(e₁(B))`. Summing,
an inequality `v(e₃(T)) ≤ v(e₁(T)) + v(e₂(T))` valid for all ternary `T` would close safety(3)
immediately. **It is false** — measured `292/1500` random ternary configurations violate it (e.g.
`(v(e₁),v(e₂),v(e₃)) = (1,0,3)` at `h = 8` and `h = 16`). That induction does not exist, and the
route is closed rather than merely unfinished.

**(b) A certificate family was vacuous.** I scanned functionals `g ↦ ε(c·g)`; `ε` is a **ring
homomorphism**, so `ε(cg) = ε(c)ε(g)` and the entire family collapses to `ε`. The correct dual
family is the socle pairing `φ_c(g) = τ(c·g)`, `τ = digit_{h−1}`; since `digit_j(g) = τ(w^{h−1−j}g)`,
the digit functionals of §2–§3 are exactly its `c = w^{h−1−j}` members. (A separate scare — two
computations disagreeing about the residue's row depths — was **my misreading of a rank table**,
not a defect: the rows were re-derived independently and agree.)

## 6. WHERE SAFETY(3) STANDS

Proved, all conductors: the Boolean phase forces `e₁(e₂+e₁²) = σ₃(e₁)`, hence `e₂+e₁²` is a unit,
hence `n ≡ 1, 2 (mod 4)`, hence `ε` annihilates the whole mod-4 row space (R656); the row digits
`0, 1, 2` are known in closed form and collapse to two classes (this round); and `v(F) < ν` kills.
Measured coverage 576/656 at `h = 32`.

> ### **What remains is one statement.** For a Boolean survivor whose `F` is as deep as its rows (`v(F) ≥ ν`) — necessarily one with an `i`-invariant part (R656 §3) — show `F ∉ Ψ(V_S)`. Depth 3 provides no free functional there, so the argument must come from the `(1+i)`-adic side: the Gaussian island of R651/R652, not the `w`-adic ladder.

**The prize is not proved, and safety(3) is not proved.** What this arc adds is a complete, verified
reduction of safety(3) to that one statement, one unconditional certificate covering most of it, the
mechanism (half-cliques, flat layers, one depth budget), and two closed routes marked closed.
