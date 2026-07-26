# `Exc` is a fibre count for `A ↦ (e₁, e₂)` — and `k=2` is a theorem

*2026-07-26. Continues the formula thread of `exc_is_a_sixth_moment.md` (Formulas 1–8) but arrives
somewhere different: **the conjecture restated with no exponential sums at all.** The route is
Newton's identities, so this is the same thread as `c1_pi_newton_identity.md`.
Tags: `[THM]` proved · `[VERIFIED]` machine-checked this session · `[MEASURED]` empirical.*

---

## 1. Newton turns power sums into coefficients

A `(Σ, Σ²)`-collision is a pair of 3-multisets `A, B ⊂ μ_n` with `p₁(A)=p₁(B)` and `p₂(A)=p₂(B)`.
Newton's identities give `e₁ = p₁` and `e₂ = (p₁² − p₂)/2`, so over `F_p` (`p` odd) this is exactly

```text
e₁(A) = e₁(B)   and   e₂(A) = e₂(B) .
```

A `k`-multiset is determined by `(e₁, …, e_k)`. So a collision is a pair of multisets agreeing in
the **first two** elementary symmetric functions — and for `k=3` necessarily differing in `e₃`.

> **Restated algebraically.** `Exc` counts pairs of monic cubics
> `X³ − e₁X² + e₂X − e₃` and `X³ − e₁X² + e₂X − e₃′` with `e₃ ≠ e₃′`
> that **both split completely over `μ_n`**.

## 2. `k=2` is unconditional `[THM, VERIFIED 5/5]`

For `k=2` there is **no free coefficient**: a monic quadratic is `X² − e₁X + e₂`, and `(e₁,e₂)`
determines the multiset. Hence no collisions at all, and the 4th moment is exactly computable:

```text
(1/p²) Σ_{u,v ∈ F_p} |S(u,v)|⁴  =  2n² − n  =  D₂ ,        Exc₂ = 0 .
```

`[VERIFIED]` exact at `(n,p) = (8,73), (16,337), (16,257), (16,193), (32,1217)`.

**This is why `k=3` is the first hard case, and it is a sharper answer than "the sixth moment is
harder than the fourth."** The obstruction is one specific missing datum: we control `(e₁,e₂)` and
the multiset needs `e₃`. For `k=2` the list is complete; for `k=3` exactly one coefficient is free.

## 3. `Exc` as a fibre count `[THM, VERIFIED 11/11]`

Let `N(e₁,e₂)` be the number of **ordered** triples in the fibre and `o(A) ∈ {1,3,6}` the number of
orderings of a multiset `A`. Then `R₃ = Σ_{e₁,e₂} N²`, `D₃ = Σ_{e₁,e₂} Σ_A o(A)²`, so

```text
Exc  =  Σ_{(e₁,e₂)} [ N(e₁,e₂)² − Σ_{A in fibre} o(A)² ]
     =  2 · Σ_{ {A,B} distinct, same (e₁,e₂) } o(A)·o(B) .
```

`[VERIFIED]` both expressions agree exactly at all 11 primes with `Exc ≠ 0` across the **full
windows** at `n=16` and `n=32`. Also `Σ_A o(A)² = D₃ = 6n³−9n²+4n` exactly — the same `o(M)²`
weighting that produced Formula 7's diagonal polynomial.

**Measured: every colliding fibre contains exactly two multisets.** `[MEASURED 11/11, full window]`

| `n` | `p` | `Exc` | colliding fibres | all size 2? | per-fibre `2o·o′` | `Exc/n³` |
|---|---|---|---|---|---|---|
| 16 | 257 | 144 | 8 | ✓ | 18 = 2·3·3 | 9/256 |
| 16 | 337 | 576 | 16 | ✓ | 36 = 2·3·6 | 9/64 |
| 32 | 1217 | 4608 | 64 | ✓ | 72 = 2·6·6 | 9/64 |
| 32 | 1249, 2113, 2273, 2593, 2689, 3137, 4001 | 2304 | 32 | ✓ | 72 | 9/128 |
| 32 | 2017 | 1152 | 32 | ✓ | 36 | 9/256 |

No fibre of size `≥ 3` occurs anywhere in either window. Since `2o(A)o(B) ∈ {2,…,72}` is bounded:

> **Conj:SA ⟺ `#{ unordered pairs of distinct 3-multisets of μ_n agreeing in e₁ and e₂ } = O(n³)`.**

No exponential sums, no unit lattices, no arithmetic geometry. Elementary counting.

## 4. Why there is room `[DERIV]`

The map is `Sym³(μ_n) → 𝔸²(F_p)`, `A ↦ (e₁,e₂)`, from a source of size `≈ n³/6` into a target of
size `p² ≈ n⁴`. Birthday heuristic: `(n³/6)²/p² ≈ n²/36` collisions expected. The conjecture needs
`O(n³)` — **a factor `n` of slack**, the same slack Formulas 6–8 found by a different route.

Geometrically: `Sym³(μ_n)` sits in coefficient space `𝔸³`, and the conjecture says its projection to
the `(e₁,e₂)`-plane is *almost injective*, with `O(n³)` failures out of `n³/6` points.

## 5. `[MEASURED — flagged, not claimed]` `Exc` is quantised

Across both full windows `Exc ∈ {144, 576, 1152, 2304, 4608}` — every value `9·2^b`, all divisible
by **144**, and `Exc/n³ ∈ {9/256, 9/128, 9/64}` only. `Exc/n` is an integer throughout, consistent
with the corpus's `Exc = n·K_orb` normalisation.

`[CAUTION]` 11 nonzero data points at two values of `n`. The window-exponent episode is the standing
warning: a clean on/off at 30 primes dissolved at 400. This should be re-run at `n=64` before any
2-adic structure is claimed — but if it holds it is a strong constraint, since `Exc = O(n³)` with
`Exc ∈ 9·2^ℤ` would bound the exponent range to `O(log n)` values.

## 6. Next

1. Re-run §3–§5 at `n=64` (feasible: `n³/6 ≈ 43k` multisets per prime) — does the "exactly two per
   fibre" structure and the `9·2^b` quantisation survive?
2. If fibres are always size 2, `Exc ≍ #colliding pairs`, and the target becomes a clean
   incidence-geometry question about `Sym³(μ_n) → 𝔸²`.
3. Relation to `exc_is_a_sixth_moment.md` §Formula 8: the Gauss periods `G(2u), G(4u), G(6u)` there
   and the `e₃`-freedom here are two views of the same one-parameter slack; worth making explicit.
