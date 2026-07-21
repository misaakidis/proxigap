# Proof attempt: extremal-incompatibility for `3∤s`

*2026-07-20. Attack on the live conjecture of
`targetE_extremal_incompatibility.md`. **Outcome: the `(0,0)` dichotomy is a
THEOREM; when `3|s` the Stepanov-scale extremal is exactly that fiber; when
`3∤s` the conjecture reduces to bounding nonzero `(u,v)`-fibers, with no
char-0 input left. A full `δ>0` proof is not reached — the residual is a
genuine mod-`p` counting problem on non-cube conics.***

## Theorem A — the `(0,0)` dichotomy `[THM]`

Let `C_{0,0}: r² + r r' + r'² = 0` and `N(0,0) = #(μ_s² ∩ C_{0,0})`.

> **`N(0,0) = 2s` if `3|s`, and `N(0,0) = 0` if `3∤s`.**

*Proof.* For `r,r' ∈ μ_s` with `r' ≠ 0`, the equation is
`(r/r')² + (r/r') + 1 = 0`, so `ζ := r/r'` is a primitive cube root of unity.
Hence a solution exists in `μ_s` iff `ω ∈ μ_s` iff `3|s`.

If `3|s`, the solutions are exactly the ordered pairs of distinct elements from
a cube triple `{c, cω, cω²}` with `c ∈ μ_s`. There are `s/3` such triples
(parametrized by `c³ ∈ μ_{s/3}`), and each contributes `3·2 = 6` ordered pairs,
total `N(0,0) = (s/3)·6 = 2s`. ∎

*Verified:* at `ρ≈1`, for `s∈{12,24,48}` one has `maxN = N(0,0) = 2s`; for
`s∈{16,32,64}` one has `N(0,0)=0` and `maxN` attained at `(u,v)≠(0,0)`.

## Corollary — where CZ extremals live `[THM + MEASURED]`

> **When `3|s`, the collision pencil realizes `N = 2s ≥ s^{2/3}` at `(u,v)=(0,0)`,
> for every `p ≡ 1 (mod s)`.** So CZ’s `s^{2/3}` branch is sharp (in fact weak)
> on this pencil precisely on the cube locus — and that locus is char-0,
> classified by Route 1(a).

When `3∤s`, Theorem A kills the only char-0 extremal. Every remaining large
fiber is a **mod-`p` accident** at some `(u,v)≠(0,0)`.

## Reduction of the conjecture

> **Conjecture B (residual).** If `3∤s`, `s ≤ √p`, and `(u,v) ≠ (0,0)`, then
> `N(u,v) ≤ C s^{2/3−δ}` for some absolute `δ>0`
> (or `≤ C(s²/p)(\log s)^C`).

Equivalently Conjecture B + Theorem A ⇒ extremal-incompatibility on the prize
domain `s=2^v`.

**Why this is progress.** Route 1(a) already gives `R_3(ℂ)=D_3` for `3∤s` —
no non-diagonal char-0 solutions at all. So Conjecture B has **no char-0
content**: it is purely about how often two distinct `μ_s`-triples share
`(e_1,e_2)` after reduction mod `p`, on a conic that is never
multiplicatively adapted (`r²+rr'+r'²` leading form).

## What was tried toward Conjecture B

### 1. Weil on a single nonzero fiber — too weak

Parametrizing `C_{u,v}` and expanding `1_{μ_s}` gives
`N = s²/p + O(√p)`. At `ρ≤1`, main term `≤1` and error `O(s)` — worse than
`s^{2/3}`. No use of `3∤s` or `(u,v)≠(0,0)`.

### 2. Stepanov / HBK — density-blind, `3∤s`-blind

Gives `N ≤ C s^{2/3}` uniformly, including at `(0,0)` when `3|s` (where the
truth is `2s`, so the bound is correct but loose). Does not see `3∤s`.
Ledger forbids pushing below `2/3` by box-tuning
(`targetE_conic_density_aware.md`).

### 3. Second-moment dispersion — wrong order

`∑_{u,v} N² = s⁴ + R₂ p − E₂⁺` is trivial-term-dominated (`targetE_own_objects.md`);
cannot isolate the max of nonzero fibers.

### 4. Char-0 uniqueness + lifting — circular at prize

For `3∤s`, each `(u,v)` has at most one size-3 multiset in `μ_s(ℂ)`. Collisions
mod `p` mean a cyclotomic norm vanishes at `p`. Counting such `p` at fixed
tuple is Kambiré’s resultant (wrong direction); counting tuples at fixed `p≈s²`
is the original problem (`targetE_relative_norm_exact.md`).

### 5. Structural hope — never-adapted + no cubes

The leading form never gives a subtorus (`rr'=c`), and `(0,0)` is empty when
`3∤s`. Every known mechanism for `N ≫ s^ε` on degree-2 curves in `μ_s²` is
either adapted or cubical. **This is the moral of Conjecture B, not a proof.**

## Measured support for Conjecture B

At `ρ≈1`, `3∤s` (incl. `s=2^v≤128`):

| `s` | `maxN` | at `(u,v)` | `N(0,0)` | `N/s^{2/3}` |
|---|---|---|---|---|
| 16 | 9 | `(1,241)` | 0 | 1.42 |
| 32 | 11 | `(59,720)` | 0 | 1.09 |
| 64 | 13 | `(140,3499)` | 0 | 0.81 |
| 128 | 16 | (nonzero) | 0 | 0.63 |

Fit `N/s^{2/3} ∼ s^{-0.39}`. Extremal `(u,v)` is never `(0,0)`.

## What a proof of B needs

A method that uses **both**:

1. `(u,v) ≠ (0,0)` (equivalently: `C_{u,v}` does not contain a coset of `μ_3`), and
2. density `s ≤ √p` (or `3∤s` as a proxy for no cube automorphism),

to beat the degree/`|G|`-only bound `s^{2/3}`. Candidates:

- **Shkredov-type energy increment** on the two-condition count
  `#{m: F_1(m),F_2(m)∈μ_s}` for degree-2 `F_i` attached to nonzero `(u,v)` —
  open even for one quadratic membership (`two_condition_stepanov.md`);
- **Pencil-averaged** bound on `#{(u,v)≠0: N(u,v) > T}` using the exact
  `∑ N²` identity with the `(0,0)` term removed when `3∤s`;
- **Finite-field subspace / non-adapted CZ** specialized to disc-`−3` and
  `u,v` not both zero.

## Partial positive results banked here

| statement | status |
|---|---|
| `N(0,0) ∈ \{0,2s\}` by `3∤s` / `3|s` | **[THEOREM]** |
| `3|s` ⇒ `max N ≥ 2s`, achieved at `(0,0)` | **[THEOREM]** |
| `3∤s` ⇒ extremal fiber ≠ `(0,0)` at tested prize points | **[MEASURED]** |
| Conjecture B (`δ>0` on nonzero fibers) | **[OPEN]** |
| Target E / `max N=O(1)` | **[OPEN]** — needs B + density |

## Honest verdict

The attack **succeeds** at turning “extremal-incompatibility” into a clean
split: one theorem (cubes at the origin) plus one residual conjecture (nonzero
fibers when cubes are absent). It **does not** prove any `δ>0`. The residual
is exactly Target E’s mod-`p` core with the char-0 obstruction excised —
progress in clarity, not in the bound.
