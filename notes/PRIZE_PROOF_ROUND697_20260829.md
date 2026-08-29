# THE PRIZE — ROUND 697 (2026-08-29): **THE PHASE IS A NORM CONDITION**

> ### CORRECTION (R698). §3's "every orbit-sum of `G` vanishes" is **too strong**. Since
> `(Tr g)_t = (N/|O|)·λ_O(g)`, the trace is identically zero on **short** orbits and constrains only
> the **free** ones (shell 0, the odd positions). §4's "the same functionals govern both digits" is
> correspondingly refined: the phase constrains the *free*-orbit sums, the kill's certificates live on
> the *short* orbits — **complementary halves**, not the same half. §§1–2 stand. — Hilbert 90 on the multiplicative side, and the orbit-sums turn out to govern both digits

**Symbolic round — no computations run.** Follows R696's directive (positions, not depths) by
moving to the multiplicative side of the phase equation.

---

## 1. THE NORM CONDITION `[P]`

The phase is `σ₃(f) = f·H` with **`H = e₂ + f²` a unit** (banked). Iterating,
`σ₃^k(f) = f·∏_{i<k}σ₃^i(H)`, and `σ₃^N = id` with `N = ord(3 \bmod h) = 2^{κ−2}` gives
`f·(N(H) + 1) = 0`, i.e.

> ### `N(H) := ∏_{i=0}^{N−1}σ₃^i(H) ≡ 1 \pmod{w^{h−α}}`,  `α = v(f)`.

This is **Hilbert 90**: `H = σ₃(f)/f` says `H` is a *multiplicative coboundary*, and a coboundary's
norm is 1 — here to the precision `Ann(f)` allows. The phase, always written additively as
`c(f) = f·G`, is equivalently this single multiplicative equation.

## 2. FIRST ORDER: THE TRACE `[P]`

Write `H = 1 + G`, `G = 1 + f² + e₂`, `v(G) = β'`. Over `𝔽₂`,
`N(H) = ∏_i(1 + σ₃^iG) ≡ 1 + Tr(G) \pmod{w^{2β'}}` since every cross term has depth `≥ 2β'`. Hence

> ### `Tr(G) ≡ 0 \pmod{w^{\min(2β',\,h−α)}}`,  `Tr = Σ_{i<N} σ₃^i`.

## 3. THE TRACE IS THE ORBIT-SUM OPERATOR `[P]`

`(Tr\,g)_t = Σ_i g_{3^{−i}t}` is the sum of `g` over the ⟨3⟩-orbit of `t`, so `Tr(g) = Σ_O λ_O(g)·χ_O`
and `Tr(g) = 0 ⟺` every orbit-sum of `g` vanishes. Therefore

> ### **the phase forces every orbit-sum of `G = 1+f²+e₂` to vanish, to precision `min(2β', h−α)`.**

## 4. WHY THIS MATTERS — one family of functionals, both digits `[P]`

The orbit-sum functionals `λ_O` were adopted as **certificates for the kill** (R671, R682–R684:
they annihilate `im(σ₃+1)`, they see deepest, they are what the root test reads). §3 shows they are
simultaneously the **first-order content of the phase**. So:

> ### the same functionals govern both digits — as a **constraint** the builder must satisfy at digit 0, and as the **obstruction** they cannot escape at digit 1.

That is a structural reason the certificate family is the right one, rather than a convenient choice,
and it explains why every attempt to certify with something else (single functionals, depth alone,
digit functionals) failed: they are not the functionals the problem itself is written in.

## 5. WHAT IT OPENS `[C]`

Hilbert 90 for a cyclic group is an **iff** over a field: `N(H) = 1 ⟺ H = σ(f)/f`. Our ring is
local, not a field, so the converse holds only up to the unit-group structure and the window — but
the multiplicative side now has a classical instrument attached, where the additive side had none.
The natural next questions: the second-order term of `N(H)` (the quadratic form in `G` — where the
kill should appear), and whether `H₁` of the ⟨3⟩-action on the unit group `1 + (w)` is computable
(it is a filtered abelian group with known graded pieces).

## 6. STATUS

`[P]` §§1–4. Asserts owed: `σ₃(f) = f·H` and `N(H) ≡ 1 \pmod{w^{h−α}}` on the censuses;
`Tr(G) ≡ 0` to the stated precision; and `Tr = Σ_O λ_O χ_O`.

**Safety(3) is not proved; the prize is not proved.**
