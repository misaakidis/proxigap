# The converse of (a): E_w = 0 forces μ_d-invariance, on 2-power domains

*2026-07-20. Closes the direction that `condensate_measurement.md` §1 asserted
from measurement: `X(0) = C(s/d₀, j/d₀)` holds as an **equality**, not just a
lower bound, when `s = 2^v`. Companion to `Proxigap/Condensate.lean` (half (a))
and `Proxigap/CondensateCount.lean` (half (b)).*

## Correction to the earlier framing

Both Lean modules' docstrings, and `condensate_measurement.md` §7.2, said this
step needs "the full Lam–Leung/Sivek classification." **That was an
overstatement.** On `s = 2^v` it needs only the *single-prime* case of Lam–Leung,
which is elementary: `Φ_{2^v}(X) = X^{s/2} + 1`. The hard multi-prime theory
(Lam–Leung proper, Conway–Jones) is not involved. The domain being a 2-power is
doing real work — see `why_powers_of_two.md`.

## Locator form (the useful restatement)

Put `f_M(X) = ∏_{a∈M}(X − a)`, so `f_M | X^s − 1` and `deg f_M = j`. In
characteristic 0, Newton's identities make `1..w` invertible, so

    p_1 = … = p_w = 0   ⟺   e_1 = … = e_w = 0
                        ⟺   f_M has no X^{j−1}, …, X^{j−w} term.

The condensate is `{f : f(X) = h(X^d)}`. In this form **half (a) is one line**:
`h(X^d)` is supported on exponents divisible by `d`, and since `d | j`, none of
`j−1, …, j−w` is divisible by `d` when `w < d`. All those coefficients vanish.

This is also the FRI reading: `f(X) = h(X^d)` says the locator is a **pullback
along the `t`-fold FRI fold** `x ↦ x^{2^t}`, whose fibers are exactly the
μ_d-cosets. The condensate is the family of cheating configurations that are
constant on fold fibers — the ones folding cannot resolve. See
`direction_condensate_certified_fri.md`.

## Base lemma (Lam–Leung at the prime 2)

> For `s = 2^v` and any `c : ℤ/s → ℤ_{≥0}`:
> `∑_k c_k ζ^k = 0  ⟺  c_k = c_{k+s/2}` for all `k`.

*Proof.* `Φ_{2^v}(X) = X^{s/2} + 1` is irreducible over ℚ, so
`{1, ζ, …, ζ^{s/2−1}}` is a ℚ-basis of ℚ(ζ), and `ζ^{s/2} = −1`. Hence
`∑_k c_k ζ^k = ∑_{k < s/2} (c_k − c_{k+s/2}) ζ^k`, which vanishes iff every
coefficient does. ∎

## Theorem

> Let `s = 2^v`, `M ⊆ μ_s`, char 0, and `p_1(M) = … = p_w(M) = 0`. Let `d = 2^t`
> be least with `d > w`. Then `M` is μ_d-invariant.

*Proof.* Induction on `t`, via **Claim(t)** for `t ≥ 1`: if `p_i(M) = 0` for all
`1 ≤ i ≤ 2^{t−1}`, then `M` is `μ_{2^t}`-invariant.

**t = 1.** Apply the base lemma to `c = 1_M`: `1_M(a) = 1_M(−a)`, i.e.
μ_2-invariance.

**t → t+1.** Put `e = 2^t`. The hypothesis includes `i ≤ 2^{t−1}`, so by IH
`M = ⊔_l b_l μ_e`. Then

    p_e(M) = ∑_l ∑_{u ∈ μ_e} (b_l u)^e = ∑_l b_l^e · |μ_e| = e · ∑_l b_l^e,

so char 0 gives `∑_l b_l^e = 0`. The `b_l^e` are **distinct** elements of
`μ_{s/e}`, since `b^e = c^e ⟺ b/c ∈ μ_e ⟺` same coset. Apply the base lemma in
`μ_{s/e}` — still a 2-group — to the indicator of `{b_l^e}`: that set is stable
under negation. Negation is a fixed-point-free involution, so it induces a
**perfect matching** `l ↔ l'` on the cosets. From `(b_{l'}/b_l)^e = −1` we get
`b_{l'}/b_l ∈ μ_{2e} ∖ μ_e`, whence

    b_l μ_e  ⊔  b_{l'} μ_e  =  b_l μ_{2e}.

So `M` is a disjoint union of `μ_{2e}`-cosets, i.e. `μ_{2^{t+1}}`-invariant. ∎

For general `w`: minimality of `d = 2^t` gives `2^{t−1} ≤ w`, so the hypothesis
`p_1 = … = p_w = 0` contains Claim(t)'s hypothesis. ∎

**Corollary.** For `s = 2^v`, `X(0) = C(s/d₀, j/d₀)` exactly, in both directions.

## Verification

`scratchpad/conv.py`, `conv2.py` — exhaustive over all `j`-subsets, comparing
`{M : p_1..p_w = 0}` against `{M : μ_d-invariant}` as **sets**, with vanishing
tested in `ℤ[ζ_s]` via the basis criterion.

| s | w | j | both sides | note |
|---|---|---|---|---|
| 8, 16, 32 | 1–3 | 1–6 | equal | base case + first step |
| 16, 32 | 2–3 | 8 | 6 / 28 | first step, `d = 4` |
| 16, 32 | 4–7 | 8 | 2 / 4 | **second step**, `d = 8` |
| 16 | 4–7 | 4, 12 | 0 / 0 | `d ∤ j` |

No mismatches. The second step is the one that is not the base case, so it is
the row that matters.

**Void rows.** An earlier run included `s = 24`. Those results are **discarded**:
the basis criterion `c_k = c_{k+s/2}` is only *sufficient* when `s` is not a
2-power (a full μ_3-coset sums to zero without antipodal symmetry), so the test
undercounts and verifies a stronger statement than the intended one.

## Scope

Nothing here claims the converse for general `s`. An attempted `s = 15`
counterexample failed for a structural reason — μ_3- and μ_5-cosets in μ_15
always intersect (CRT), so they cannot be disjointly unioned into a set — so the
question is **open here**, not answered negatively. It is also not needed: the
prize domain is `s = 2^v`.

## Lean status

Not formalized. The realistic decomposition:

1. **Base lemma.** mathlib has the pieces — `cyclotomic_prime_pow_eq_geom_sum`
   (gives `Φ_{2^v} = X^{s/2} + 1`), `cyclotomic.irreducible_rat`,
   `cyclotomic_eq_minpoly_rat`, `PowerBasis.linearIndependent_pow` (no
   `IsCyclotomicExtension` hypothesis, so it works in ℂ directly). There is **no
   Lam–Leung and no theory of vanishing sums of roots of unity in mathlib** —
   confirmed by search — so this must be built.
2. **The induction.** Coset bookkeeping; `CondensateCount.lean`'s `Saturated`/
   `sat` machinery is the right substrate, but the matching argument
   (fixed-point-free involution ⟹ cosets pair into double cosets) is new work.

Estimate: a session's work, most of it in (1).
