# THE PRIZE — ROUND 685 (2026-08-29): **PHASE AND KERNEL ARE ONE EQUATION** — and kernel elements are forced deep

**Symbolic round — no computations run.** Continues R680–R684. Target: the branching factor
`dim ker Ψ`, which is the pole cost (R680).

---

## 1. THE UNIFICATION `[P]`

`Ψ(d) = σ₃(d) + e₁d² + e₂d = c(d) + d(1+e₂) + e₁d²`, so

> ### `d ∈ ker Ψ ⟺ c(d) = d·(1 + e₂ + e₁·d)`.

The Boolean phase is `c(e₁) = e₁·(1 + e₂ + e₁·e₁)` — **the same equation asked at `d = e₁`**. Hence

> ### the phase **is** the statement that `e₁` solves the kernel equation; `e₁ ∈ ker Ψ` is a restatement, not a coincidence.

One equation, two readings: the phase asks it at one point, the kernel asks it everywhere.

## 2. THE LEDGER EQUATION, WITH ITS WINDOW `[P — cap owned]`

Taking depths of both sides, with `v = v(d)`, `u_d` the unit part, and the general coboundary law
`v(c(d)) = v + min(2^{v₂(v)}, v(c(u_d)))`:

> ### `min( 2^{v₂(v)},\ v(c(u_d)),\ h−v ) = min( v(1+e₂+e₁d),\ h−v )`.

*(Correction owned mid-derivation: I first wrote this without the `h−v` caps. The equation lives in
`R_h`, so both sides are capped by the annihilator; the uncapped form falsely excludes the deep
kernel elements — e.g. `d = e₁(odds)` at `h = 8`, where `c(d) = 0` and only the cap saves it.)*

## 3. KERNEL ELEMENTS ARE DEEP `[P]`

Write `α = v(e₁) ≥ 1`, `β = v(1+e₂) ≥ 1` (both ≥ 1 on the phase, by the mass law). Suppose
`α + v < β`. Then the right side is `α+v`, while the left is at most `2^{v₂(v)} ≤ v < α+v` —
impossible. So, where the cap does not intervene, `β ≤ α + v`:

> ### `v(d) ≥ min( β − α,\ (h−α)/2 )` for every kernel element.

**The kernel lives deep**, at a depth set by how far `e₂` is from 1 relative to how deep `e₁` is.

*Check (`h = 8`, `S = {1,2,3,5,6,7}`):* `e₁ = w⁴+w⁷` (`α = 4`), `1+e₂ = w⁴+w⁶` (`β = 4`), so the
bound is vacuous — and the measured kernel sits at depths 4, 4, 6. Consistent, and honest evidence
that the bound is real but not yet sharp.

## 4. WHAT THIS BUYS `[C]`

`dim ker Ψ` is bounded by the dimension of `V ∩ (w^{v_min})` plus one (for a possible unit
element), so a sharper `v_min` is directly a sharper branching bound — i.e. directly the pole cost.
The route to sharpening: the bound above uses only the *leading* comparison; the finer digits of
`min(2^{v₂(v)}, v(c(u_d)))` against `v(1+e₂+e₁d)` are untouched, and the ruler term
`2^{v₂(v)}` says the constraint is strongest exactly when `v` is **odd** or lightly 2-divisible.

## 5. STATUS

`[P]` §§1–3. Asserts owed: the kernel equation form; the capped ledger equation on random `d`; the
depth bound against the measured kernels at `h = 8, 16`; and whether `dim ker Ψ ≤ 1 + dim(V ∩ (w^{v_min}))`
is ever tight.

**Safety(3) is not proved; the prize is not proved.**
