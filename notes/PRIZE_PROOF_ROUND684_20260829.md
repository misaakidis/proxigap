# THE PRIZE — ROUND 684 (2026-08-29): **THE ADJOINT CONTRACTS** — the pullback's depth law, and why every certificate that works is a single coefficient

**Symbolic round — no computations run.** Continues R683 (the adjoint) and R682 (visibility).

---

## 1. THE PULLBACK'S DEPTH LAW `[P, tight]`

`√ = σ₂^*` is the index-halving pullback `(√μ)_s = μ_{2s}`. From `⟨√μ, d⟩ = ⟨μ, d²⟩` and
`Ann(w^d) = (w^{h−d})`:

> ### `v(μ) ≥ D ⟹ v(√μ) ≥ (h+D)/2` — the pullback pushes **toward the socle**.

Tight at both ends: `√1 = 1 + x^{h/2} = w^{h/2}` against the bound `h/2`; `√Z = Z` against `h−½`.
(Frobenius doubles depth; its adjoint half-averages it against the socle — the two are dual
statements about the same map.)

## 2. `Ψ*` IS ALSO A CONTRACTION `[P]`

In `Ψ^*(λ) = σ_{3^{-1}}λ + √(ê₁λ) + ê₂λ`, the first and third terms both have depth `v(λ)` and both
reduce to `λ` modulo `w^{v(λ)+1}` — `σ` preserves the leading digit, and `ε(e₂) = 1` on the phase —
so they **cancel at leading order**. With §1 putting the middle term deeper still:

> ### `v(Ψ^*(λ)) ≥ v(λ) + 1`.

The same mass-law cancellation that makes `Ψ` deepen makes its adjoint deepen. (Dual pair worth
recording: `Ψ(Z) = 0` and `Ψ^*(ε) = 0` — the socle is in `ker Ψ` on the whole ring, the
augmentation in `ker Ψ^*`.)

## 3. WHY CERTIFICATES ARE SINGLE COEFFICIENTS `[P — the convergence]`

A certificate needs `supp(Ψ^*λ) ∩ S = ∅` (R683). Since `Ψ^*` deepens, and deep elements have
**large support** (the depth–weight bound, R678), a usable certificate wants `Ψ^*λ` **shallow**,
hence `λ` shallow. Meanwhile R682's visibility lemma says a functional sees to depth
`h − v(χ_λ)` — so **shallow functionals see deepest**.

> ### The two criteria agree. Shallow functionals both annihilate best and see deepest — which is why every certificate that has actually worked (R661's, R680's singletons) reads a **single coefficient**, the shallowest functional there is (`v(χ) = 0`).

This is a structural explanation of a pattern that had been observed three times and attributed to
luck each time.

## 4. THE SEARCH, ORDERED `[P]`

Certificates should be enumerated by `v(λ)` ascending — coefficients first, then depth-1
functionals, and so on — with two independent reasons for the order (support and visibility), not
by orbit size or by any notion of "natural" symmetry. Everything needed to run the order is in the
orbit ledger.

## 5. WHAT IT DOES NOT GIVE

Still no new kill: `codim ≥ 2` rules out a single universal `λ`, so per-member search remains.
What is new is that the search space is now *ordered by a proved criterion* rather than swept.

## 6. STATUS

`[P]` §§1–4. Asserts owed: the pullback depth law (both tight cases); the adjoint contraction on
random `λ`; and the claim that at `h = 16, 32` every working certificate has minimal `v(λ)` among
those annihilating its member's image.

**Safety(3) is not proved; the prize is not proved.**
