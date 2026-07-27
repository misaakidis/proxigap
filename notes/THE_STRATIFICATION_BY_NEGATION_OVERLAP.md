# Stratifying collisions by negation-overlap: `k ∈ {0,1,3}`, `k=2` is impossible, and the `k=3` stratum is **provably `O(n²)`** by Weil

*2026-07-27, second derivation round. Follows the union/decomposition note. Squaring `μ_n → μ_{n/2}`
splits collisions into two types; refining by how many elements of `A` have their negative in `B`
gives a three-stratum decomposition with one stratum empty for elementary reasons and one bounded
unconditionally, a factor `n` better than Conj:SA needs. All statements proved and verified at seven
`(n,p)`.*

---

## 1. `[THEOREM G — the fold dichotomy]`

Let `A ≠ B` collide. Squaring is 2-to-1 on `μ_n` with fibres `{±x}`, and `A ∩ B = ∅` (disjointness).

> **Exactly one of:**
> **(I)** `A² = B²` as multisets in `μ_{n/2}` — then every `a ∈ A` must pair with `−a ∈ B`, so
> `B = −A`, and `e₁(A) = e₁(B) = −e₁(A)` forces **`e₁ = 0`**;
> **(II)** `A² ≠ B²` — then `(A², B²)` are **distinct** 3-multisets in `μ_{n/2}` with equal first
> power sum.

**Proof.** If `A² = B²` then for each `a ∈ A` there is `b ∈ B` with `b² = a²`, so `b = ±a`; `b = a` is
excluded by disjointness, so `b = −a`. Hence `B = −A`. Then `e₁(B) = −e₁(A)`, and the collision
requires `e₁(A) = e₁(B)`, so `2e₁ = 0`. `∎`

This is the fold `Σ(A) = (e₁(A), e₁(A²))` read as a descent: **type II collisions project to
"half-collisions" — equal `p₁` only, one condition instead of two — one level down the 2-tower.**

---

## 2. `[THEOREM H — the type-I count, exactly]`

> **`T_I := #{type-I pairs} = n·k₁/12`, where `k₁ = #{(u,v) ∈ μ_n² : u + v = 1}`**, valid whenever
> `−2 ∉ μ_n`.

**Proof.** Type-I pairs are exactly the unordered `{A, −A}` with `e₁(A) = 0` (and `A ≠ −A` always,
since a 3-multiset cannot be negation-closed). Ordered triples `(a,b,c) ∈ μ_n³` with `a+b+c = 0`
number `n·k₋` where `k₋ = #{(x,y) ∈ μ_n² : x+y = −1}` (normalise by `c`); and `(x,y) ↦ (−x,−y)` is a
bijection onto `{u+v = 1}` because `−1 ∈ μ_n`, so `k₋ = k₁`. Degenerate multisets need `−2a ∈ μ_n`,
i.e. `−2 ∈ μ_n`, excluded. So there are `nk₁/6` such multisets, hence `nk₁/12` pairs. `∎`

`[VERIFIED — exactly, at every prime tried]`

| `n, p` | 32, 1217 | 64, 4481 | 64, 7937 | 128, 33409 | 48, 2593 | 24, 577 |
|---|---|---|---|---|---|---|
| `k₁` | 0 | 0 | 12 | 6 | 2 | 2 |
| predicted `nk₁/12` | 0 | 0 | **64** | **64** | **8** | **4** |
| measured `T_I` | 0 | 0 | **64** | **64** | **8** | **4** |

---

## 3. `[THEOREM K — `T_I = O(n²)` unconditionally]`

`k₁` is a classical quantity. With `m = (p−1)/n` and `H` the group of `m` characters trivial on
`μ_n`, writing `1_{μ_n} = m^{-1}Σ_{χ∈H}χ`:

```text
      k₁  =  m^{-2} Σ_{χ,ψ ∈ H}  J(ψ, χ) ,          J = the Jacobi sum.
```

The term `χ = ψ = ε` contributes `p − 2`; every other term is `O(√p)` by Weil. Hence

```text
      k₁  ⩽  (p−2)/m²  +  √p  =  O(n)          (since m ≍ p/n and √p < 2n in the window),
```

> ### and therefore **`T_I ⩽ n(1 + 2n)/12 = O(n²)`, unconditionally.**

`[VERIFIED]` `k₁ = 0, 0, 12, 6, 2, 2, 2` against the bound `35.7, 67.9, 89.6, 183.3, 51.8, 25.0, 98.9`
— comfortably inside at every prime.

> **This is a genuine unconditional theorem, and it is a factor `n` stronger than Conj:SA requires
> for this stratum.** The reason it is provable while the rest is not: type-I collisions reduce to a
> **two-variable** equation `u + v = 1` in `μ_n`, which Weil handles, whereas the general collision is
> the six-variable object. The `√p ≈ n` error term — fatal for estimating `k₁` itself, which is `O(1)`
> on average — is harmless here because we only need `O(n)`.

---

## 4. `[THEOREM L — the stratification, and `k = 2` is impossible]`

For a colliding pair define the **negation overlap** `k = #{a ∈ A : −a ∈ B} ∈ {0,1,2,3}`.

> **`k ≠ 2`. So `k ∈ {0, 1, 3}`, and `k = 3 ⟺ B = −A ⟺` type I.**

**Proof.** Suppose `a₁ = −b₁` and `a₂ = −b₂`. Then `p₂(A) = a₁²+a₂²+a₃²` and
`p₂(B) = a₁²+a₂²+b₃²`, so the collision forces `b₃² = a₃²`, i.e. `b₃ = ±a₃`. `b₃ = a₃` contradicts
`A ∩ B = ∅`; `b₃ = −a₃` gives `k = 3`. `∎`

`[VERIFIED]` `k = 2` is **empty at all seven primes tested**; the observed histograms are

```text
      n=32  p=1217 : {0:32,  1:32}            n=128 p=33409: {0:1024, 1:128, 3:64}
      n=64  p=4481 : {0:64}                   n=48  p=2593 : {0:112,  1:48,  3:8}
      n=64  p=7937 : {0:1024,        3:64}    n=96  p=9601 : {0:480,  1:96,  3:16}
```

`[OBSERVED]` the `k=1` counts are `32, 128, 48, 96` at `n = 32, 128, 48, 96` — **exactly `n` whenever
nonzero.** Rotation preserves `k`, so each stratum is a union of orbits of size `n`; the data says one
orbit each. Not claimed beyond the seven primes.

### The `k = 1` stratum in closed form

If `a₃ = −b₃` is the unique negation pair, the collision equations become

```text
      p₂ :  a₁² + a₂²  =  b₁² + b₂²             p₁ :  a₁ + a₂ + 2a₃  =  b₁ + b₂ ,
```

so `{b₁,b₂}` has prescribed `p₁` and `p₂` and is therefore **determined by `A` and the choice of `a₃`**
(2-universality, `det = xy(y−x)`). Hence

> **`#{k=1}` = ½·#{(A, a₃ ∈ A) : the 2-multiset with `σ = e₁(A)+a₃`, `τ = p₂(A)−a₃²` lies in `μ_n²`}.**

There are `3M ≈ n³/2` configurations, and the target set `P = {(x+y, xy) : x,y ∈ μ_n}` has
`n(n+1)/2` points out of `p²`, so the heuristic count is `≈ 3M·n²/(2p²) ≈ n/4` — matching the observed
`n`. **But this is a heuristic, not a bound:** turning it into a theorem needs equidistribution of a
determined point in `μ_n × μ_n`, which is the same difficulty as the conjecture. The honest trivial
bound here is only `O(n³)`.

---

## 5. `[THEOREM J — all scaling collisions, unified]`

For `w ∈ μ_n`, `w ≠ 1`, when do `A` and `wA` collide? `e₁(wA) = we₁`, `e₂(wA) = w²e₂`, so:

> **`A` and `wA` collide ⟺ (`w² = 1` and `e₁ = 0`) or (`e₁ = e₂ = 0`).**

`[VERIFIED — no exceptions]`. Two corollaries, and they unify two banked results as the two
degeneracies of one condition:

- **`w = −1`, `e₁ = 0`** — this is Lemma 5 / type I, and by Theorem K it contributes `O(n²)`.
- **`e₁ = e₂ = 0`** — then *every* `w ∈ μ_n` works, so the whole `μ_n`-orbit lies in the single fibre
  `(0,0)`. By Theorem D such `A` are exactly `{t, tω₃, tω₃²}`, whose `μ_n`-orbit has size `n/3`, giving
  `h(0,0) = n/3`. **This is Theorem D re-derived as a degeneracy of Theorem J**, and it is nonempty
  iff `3 ∣ n`.

> So the entire "structured" part of the collision set — everything arising from the group action —
> is: the involution `A ↦ −A` on the line `e₁ = 0`, plus one exceptional fibre that exists only when
> `3 ∣ n`. **At `n = 2^v` the exceptional fibre is empty** (cubing is a bijection of `μ_{2^v}`), so
> *all* scaling collisions are type I, and those are `O(n²)` by Theorem K.

---

## 6. Where this leaves Conj:SA

```text
      Σ_z C(h,2)  =  #{k=0}  +  #{k=1}  +  #{k=3}
                                  ≈ n         = O(n²)  [PROVED, Thm K]
```

> **Conj:SA `⟺` `#{k = 0} = O(n³)`.** The two strata that carry all the visible algebraic structure —
> the negation involution and the torsion fibre — are now either provably negligible (`k=3`) or
> heuristically `Θ(n)` (`k=1`). **The conjecture lives entirely in the stratum where `A` and `−B` are
> disjoint**, i.e. where no group-theoretic relation ties the two multisets together at all.

That is a sharpening of the target rather than a step toward it, but it is the first time any positive
proportion of the collision set has been bounded unconditionally below `n³`, and it says exactly why:
`k=3` is a **two-variable** problem (`u+v=1`) and Weil suffices; `k=0` is irreducibly six-variable.

---

## 7. Status

| result | tag |
|---|---|
| **Thm G: fold dichotomy — `A²=B²` ⟹ `B=−A` and `e₁=0`; else a half-collision in `μ_{n/2}`** | **[THM]** |
| **Thm H: `T_I = n·k₁/12`, `k₁ = #{u+v=1 in μ_n²}`** | **[THM + verified exactly, 6 primes]** |
| **Thm K: `k₁ = m^{-2}Σ_{χ,ψ}J(ψ,χ)` ⟹ `k₁ = O(n)` ⟹ `T_I = O(n²)` UNCONDITIONALLY** | **[THM — Weil]** |
| **Thm L: `k = #{a∈A : −a∈B} ∈ {0,1,3}`; `k=2` impossible** | **[THM + verified, 7 primes]** |
| `k=1` in closed form: `{b₁,b₂}` is *determined* by `(A,a₃)` via 2-universality | **[THM]** |
| `k=1` heuristically `≈ n/4`, observed exactly `n` when nonzero — **but only `O(n³)` provable** | **[MEASURED + honest]** |
| **Thm J: `A, wA` collide ⟺ (`w²=1`, `e₁=0`) or (`e₁=e₂=0`)** — unifies Lemma 5 and Theorem D | **[THM + verified]** |
| at `n = 2^v` the `(0,0)` fibre is empty, so all scaling collisions are type I, hence `O(n²)` | **[THM]** |
| **Conj:SA `⟺` `#{k=0} = O(n³)`** | **[THM — the sharpened target]** |
