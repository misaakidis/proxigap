# The converse of (a): E_w = 0 forces μ_d-invariance, on 2-power domains

*2026-07-20. Pins the **condensate** — the characteristic-zero fiber over
`z = 0` — exactly, when `s = 2^v`. This is *not* the same as
`condensate_measurement.md` §1's 𝔽_p statement; see the Corollary. Companion to `Proxigap/Condensate.lean` (half (a))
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

**Corollary (char 0).** For `s = 2^v`, the char-0 fiber over `0` — the
condensate — is exactly `C(s/d₀, j/d₀)`, in both directions.

**Not a corollary: the 𝔽_p statement.** `X(0)` over 𝔽_p counts condensate *plus*
gas-at-zero. (a)+(b) give `X(0) ≥ C(s/d₀, j/d₀)` in any characteristic; the
converse is char-0 and does **not** upgrade that to equality. At `(s,j,w) =
(32,6,2)` the condensate is `0` while `X(0) = 64` (`p=193`) and `32` (`p=449`) —
p-dependent, pure gas. `condensate_measurement.md` §1's equality is a **measured
small-λ** statement, not a theorem.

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

## Scope: exactly which `s` the converse holds for

**Settled.** The converse is **false in general**, and the boundary is sharp:

> It holds iff `s` is a **prime power** or **squarefree with exactly two prime
> factors**. It fails for every other `s`.

**Counterexample at `s = 30`**, verified directly:

    M = {ζ⁰, ζ¹, ζ¹⁰, ζ¹⁶, ζ²⁰} ⊆ μ₃₀
      {0,10,20} is a μ₃-coset      (sums to 0)
      {1,16}    is a μ₂-coset      (sums to 0), and is DISJOINT from it
      p₁(M) = 0, yet M is invariant under no subgroup of order > 1.

120 such sets at `j=5`, 780 at `j=7`.

**Mechanism** — elementary, not exotic Conway–Jones. A μ_p-coset and a μ_q-coset
can be disjoint exactly when `μ_p·μ_q ≠ μ_s`, i.e. when `pq ≠ s`:

| `s` | `μ_p·μ_q` | disjoint cosets? | converse |
|---|---|---|---|
| 6, 10, 14, 15, 21 | `= μ_s` | no — always meet, by CRT | holds |
| 8, 9, 16, 25, 27 | (one prime) | n/a | holds |
| 12, 18, 20, 24, 30 | `⊊ μ_s` | **yes** | **fails** |

This is why `s = 15` survives: with `s = pq` squarefree, every μ_3-coset meets
every μ_5-coset, so a *set* can never mix them and must be purely one or the
other. Predicted, then verified on all 15 values above — **all `n ≤ 30`**; the
three-prime half of the classification rests on `n = 30` alone, and `n = 105` is
**inconclusive**, not confirming (the cost gate drops `j ≥ 5`, while the first
counterexample at `n = 30` appears at `j = 5`). No mispredictions
(`experiments/converse_offprime_search.py`).

**Consequence for us.** `s = 2^v` is a prime power, so the prize setting sits
strictly inside the region where the converse holds. This upgrades "the 2-power
domain makes the proof cheap" to something stronger: **the 2-power domain is
what makes the statement true at all.** The condensate is the *entire* `z = 0`
fiber only because the domain has one prime.

## Lean status: **formalized**

`Proxigap/ConverseBase.lean` + `Proxigap/Converse.lean`, standard 3 axioms, 0
`sorry`, non-vacuity checked by instantiation at `s = 4`, `M = {1,−1}`, `ζ = i`.

    converse : IsPrimitiveRoot ζ (2^(T+u)) → (∀ a ∈ M, a^(2^(T+u)) = 1) →
               2^T ≤ 2*w → (∀ i, 1 ≤ i → i ≤ w → ∑ a ∈ M, a^i = 0) →
               ∀ a ∈ M, ζ^(2^u) * a ∈ M

`2^T ≤ 2w` is the minimality condition `2^(T−1) ≤ w`, so this subsumes the
statement above; the conclusion is `μ_{2^T}`-invariance (`ζ^(2^u) = ζ^(s/2^T)`).
Note the tower consumes only the *dyadic* power sums `p_1, p_2, p_4, …` among the
`p_1 … p_w` supplied.

Structure as built:

1. `ConverseBase.vanishing_iff` / `neg_mem_of_sum_eq_zero` — the base lemma.
   Mathlib has no Lam–Leung and no vanishing-sums theory, so this was built from
   `cyclotomic_eq_minpoly_rat`, `degree_cyclotomic`, `minpoly.dvd`.
2. `Converse.fiber_card` — fibers of `x ↦ x^(2^t)` on a `μ_{2^t}`-invariant set
   are full cosets, so have `2^t` elements.
3. `Converse.step` — one induction step.
4. `Converse.tower` / `Converse.converse` — the iteration.

The original scope estimate below was written before the build; kept for
calibration.

The decomposition as estimated:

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
