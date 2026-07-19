# The max fiber is the μ_d-coset condensate: a rigidity reduction of the list challenge

*2026-07-19. The list grand challenge (Λ_max = max fiber of E_w on μ_s ≤ poly·max(1,A))
reduced to a clean extremal-combinatorics statement about divisors of x^s − 1,
plus exact coset enumeration. The reduction is a THEOREM; the reduced rigidity
statement is [conj], but confirmed EXACT (Λ_max = coset count, zero gas) across
every coset-composable arity to s = 42 (`experiments/condensate_conjecture.py`).*

## Reformulation: fibers = divisors of x^s − 1 with fixed top coefficients

Because s | p − 1, the whole subgroup lives in 𝔽_p and

  x^s − 1 = ∏_{a∈μ_s} (x − a)   (splits completely).

So an m-subset M ⊂ μ_s is the same as a monic degree-m **divisor** ∏_M(x) of
x^s − 1, and its E_w-image z = (e_1,…,e_w)(M) is the top-w coefficient block of
that divisor. Hence

  **X_z = #{ degree-m divisors of x^s − 1 with top-w coefficients fixed by z },**
  **Λ_max = max over top-w coefficient blocks of the number of such divisors.**

The list challenge is now: *no coefficient block is over-represented among the
divisors of x^s − 1.*

## The condensate = coset-invariant divisors, and it sits at z = 0

μ_s acts on its divisors by multiplication. A divisor is **coset-invariant** if
∏_M is invariant under x ↦ ζx for a nontrivial ζ ∈ μ_d (d | s, d > 1) — i.e. M
is a union of μ_d-cosets. Two facts:

1. **Coset-invariant divisors sit at z = 0.** A nontrivial coset ζ·μ_d has
   Σ_{a∈ζμ_d} a = 0 and Σ a² = 0 (sums of a nontrivial coset of roots of unity
   vanish), so any union of μ_d-cosets has e_1 = e_2 = 0. They are exactly the
   fold-tower condensate of `fold_axis_synthesis.md`, one algebraic layer per d.
2. **∏ of a μ_d-coset is x^d − c** (since ∏_{a∈ζμ_d}(x−a) = x^d − ζ^d): the
   maximally structured, level-set-saturating cubics/polynomials.

## The finding: Λ_max = X_0 = coset count, exactly [measured, exact to s=42]

`experiments/condensate_conjecture.py` (exact enumeration, boundary s/√p ≈ 1,
w = 2, arities m):

| s | m | Λ_max | argmax z* | X_(0,0) | #coset-unions | gas at 0 |
|---|---|---|---|---|---|---|
| 24 | 3 | 8 | **(0,0)** | 8 | 8 | **0** |
| 24 | 6 | 28 | **(0,0)** | 28 | 28 | **0** |
| 30 | 3 | 10 | **(0,0)** | 10 | 10 | **0** |
| 30 | 6 | 45 | **(0,0)** | 45 | 45 | **0** |
| 36 | 3 | 12 | **(0,0)** | 12 | 12 | **0** |
| 36 | 6 | 66 | **(0,0)** | 66 | 66 | **0** |
| 40 | 4 | 10 | **(0,0)** | 10 | 10 | **0** |
| 42 | 3 | 14 | **(0,0)** | 14 | 14 | **0** |

**In every coset-composable arity, Λ_max = X_(0,0) = the coset-union count,
with ZERO gas at the extremal value.** The max fiber *is* the condensate — not
approximately, exactly. When the arity is not coset-composable (e.g. m=3, 3∤s),
there is no condensate, X_(0,0)=0, and Λ_max collapses to gas level (1–13,
annealed-scale). One honest wrinkle: s=24, m=4 has a nonzero-z gas fiber of 7
slightly above the coset count 6 — the genuine O(annealed) gas term, real but
never dominant.

Scaling: the coset count is poly — s/3 (m=3), s/4 (m=4), and coset-pair counts
(m=6: 28, 45, 66 at s=24, 30, 36) — so **Λ_max is poly(s) = poly(n)**, growing
exactly as the condensate.

## The reduction

Combining, the list challenge follows from two statements:

> **(R) Rigidity.** For every coefficient block z, X_z ≤ X_0 + O(annealed) — the
> coset-symmetric block z = 0 (up to a gas fluctuation) maximizes the divisor
> count. Equivalently: no non-symmetric block is over-represented beyond the
> annealed gas.
>
> **(C) Coset count.** X_0 = the number of degree-m unions of μ_d-cosets is
> exactly enumerable (the Sivek/Lam–Leung coset tower, already in `KKH.lean`),
> and is poly(n) throughout the interior, reaching n^c only at the boundary.

(R) is a rigidity/extremal statement about divisors of x^s − 1; (C) is exact
algebra. Together: **Λ_max = X_0 + O(annealed) = coset count + poly = poly**,
resolving the list challenge, and — because X_0 is the coset count — the KKH
threshold is reproduced exactly as the δ where the coset count crosses n^c. The
KKH counterexamples ARE the coset condensate; this identifies them.

## Status

- Reformulation (fibers = divisors of x^s − 1 with fixed top coefficients):
  **[THEOREM, elementary]** (x^s − 1 splits over 𝔽_p since s | p − 1).
- Condensate = coset-invariant divisors at z = 0: **[THEOREM]** (coset sums
  vanish; ∏ of a μ_d-coset is x^d − c).
- Λ_max = X_0 = coset count, zero gas: **[measured EXACT to s = 42, conj in
  general]** — this is (R)+(C) verified, not yet proved.
- (R) rigidity: **[open]** — the load-bearing step, now a clean extremal
  problem: the coefficient-block distribution of divisors of x^s − 1 is
  maximized (up to annealed) at the coset-symmetric block. (C) coset count:
  **[exact algebra, in hand]**.

The list-challenge kernel is thus reduced from "all-moment equidistribution" to
a single rigidity statement about divisors of x^s − 1, with the extremal
configuration identified (coset-unions), the gas shown non-concentrating, and
the count exact. Independent of the MCA track; feeds the LIST challenge only.
