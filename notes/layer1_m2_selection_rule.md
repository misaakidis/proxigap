# `m₂` in closed form — the `(3,4)` anomaly explained, and a selection rule

*2026-07-20. Chasing the one unexplained entry in
`layer1_rank_confirmation_limit.md` §6 — `(3,4)` at `p = 2017` has `m₂ = 1.121`
where every other row has `≈ 1`, and it reproduces exactly. It is not an anomaly.
`m₂` has a closed form; the deviation is the generic `O(p^{-1/2})` term at
near-maximal phase alignment; and the same closed form yields a **selection
rule** bearing on the `A0(4)` ledger row.*
`experiments/layer1_ik_moments_normalized.py`.

---

## 1. Closed form `[THM]`

With `w(a) = ρ(a)e_p(a^i)` and `K(t) = p^{-1/2}Σ_a w(a)e_p(t a^k)`, the `t`-sum
collapses: `Σ_t |·|² = p·Σ_{a^k=b^k} w(a)\overline{w(b)}`, and `a^k = b^k` iff
`b = aζ` with `ζ ∈ μ_g`, `g = gcd(k, p−1)`. Hence

> **`m₂ = (1/p) Σ_{ζ ∈ μ_g} \overline{ρ(ζ)} · S(ζ)`,  `S(ζ) = Σ_{a≠0} e_p(a^i(1−ζ^i))`**

with `S(ζ) = p−1` when `ζ^i = 1`, and otherwise a character sum with
`|S(ζ)| ≤ (gcd(i,p−1)−1)√p` (Weil).

**Verified to machine precision** against the direct computation — residual
`≤ 8·10⁻¹⁵` at `(3,4)`, `(2,3)`, `(1,3)` and `p = 1009, 2017, 4093`.

## 2. The `(3,4)` "anomaly" `[EXPLAINED]`

Full-size terms need `ζ ∈ μ_g` with `ζ^i = 1`, i.e. `ζ ∈ μ_m`,
`m := gcd(i,k,p−1)`. Every row run so far has `gcd(i,k) = 1`, so only `ζ = 1`
contributes fully and `m₂ = 1 + (small)`. The small part is `g−1` character sums,
each `≤ (gcd(i,p−1)−1)/√p`:

| row | `g−1` | bound per term | max total | observed `m₂−1` |
|---|---|---|---|---|
| `(2,3)`, `p=1009` | 2 | `1/√p = 0.032` | `0.063` | `−0.066` |
| `(2,3)`, `p=2017` | 2 | `0.023` | `0.045` | `−0.046` |
| **`(3,4)`, `p=2017`** | 3 | `2/√p = 0.041` | **`0.134`** | **`+0.121`** |
| `(3,4)`, `p=1009` | 3 | `0.059` | `0.178` | `−0.034` |

So the `(3,4)`/`2017` entry is the three correction terms landing **almost in
phase** — `90 %` of the maximum the bound allows. At `p = 1009` the same three
terms partly cancel. Nothing is wrong with that row.

This also **derives** the note's empirical rule: `layer1_ik_sheaf_invariants.md`
observed the `(2,3)` deficit "tracks `2/√p`". It is exactly `g−1 = 2` terms of
size `(gcd(2,p−1)−1)/√p = 1/√p`.

And it explains why `i = 1` rows are always clean: there `S(ζ) = Σ_a e_p(a(1−ζ))
= −1`, so the correction is `O(1/p)`, not `O(p^{-1/2})`.

## 3. A selection rule `[THM]`, pre-registered and confirmed

The map `a ↦ ζa` for `ζ ∈ μ_m`, `m = gcd(i,k,p−1)`, fixes both `a^i` and `a^k`,
so the whole sum carries a factor `Σ_{ζ∈μ_m} ρ(ζ)` — which is `m` if `ρ|μ_m` is
trivial and **`0` otherwise**. Therefore

> **`m₂ ≈ m` when `ρ` is trivial on `μ_{gcd(i,k,p−1)}`, and the trace function
> vanishes *identically* when it is not.**

Predicted before measuring, then measured:

| `(i,k)`, `p` | `m` | `ρ\|μ_m` | predicted `m₂` | measured |
|---|---|---|---|---|
| `(2,4)`, 1009 | 2 | trivial | **2.00** | 2.059 |
| `(2,4)`, 4093 | 2 | **nontrivial** | **0.00** | **0.0000** |
| `(2,6)`, 1009 | 2 | trivial | 2.00 | 1.868 |
| `(3,6)`, 1009 | 3 | trivial | 3.00 | 3.176 |

At `(2,4)`, `p = 4093`: `max_t|K(t)| = 1.6·10⁻¹⁵`. The sheaf's trace function is
**identically zero**, not merely small.

## 4. Two consequences

1. **The moment table's normalisation silently assumes `gcd(i,k) = 1`.** At
   `gcd(i,k) = m > 1` the correct baseline is `m₂ = m`, not `1`, and every
   moment read-off is off by `m^j` unless the scale-invariant ratios of
   `layer1_ik_moments_recheck.md` §3 are used. All rows in the published table
   happen to have `gcd(i,k) = 1`, so it has not bitten — but it would.
2. **The `A0(4)` ledger row ("determinant / selection rule") is listed as *not
   attempted*.** This is a selection rule of exactly that kind, in closed form
   and machine-verified: the pair `(𝓕^{(i,k)}, ρ)` is non-degenerate only when
   `ρ` is trivial on `μ_{gcd(i,k,p−1)}`.

## 5. Not established

- §3 is a statement about the **trace function**, i.e. about `H^*_c` Euler
  characteristics, not a proof about the sheaf `𝓕^{(i,k)}` itself. Calling it the
  `A0(4)` analogue is a claim about *relevance*, not a claim that the row is
  closed. It is not closed.
- The Weil bound in §1 is cited, not proved here.
- §2 explains the size of the deviation, not its sign or phase; "near-maximal
  alignment" is a description, not a prediction. I cannot say in advance which
  primes will align.
- Nothing here affects `layer1_rank_confirmation_limit.md`'s conclusion: the
  `k ≥ 4` saturation is driven by the collapsing `m!` gaps, which this does not
  touch.
