# The milestone strip, measured — `Λ_max` at the near-Johnson end, and where the proof gap now sits

*2026-07-27. Every `Λ_max` run in this corpus has been at `w = O(1)`, i.e. `γ = O(1/n)`, which
the degree–capacity dichotomy places on the wrong side of the axis. This is the first
measurement **inside** the milestone strip `γ ∈ (1/8, √ρ−ρ)`, where `B = n/d₀ = 4`. Scripts:
`experiments/milestone_B4_lambda_max.py`, `experiments/t_block_elimination.py`.*

---

## 1. Three exact structural facts, each verified so it could fail

`n = 2^v`, `p ≡ 1 (mod n)`, `μ_n ⊂ F_p^×`, `E_w(M) = (p_1(M),…,p_w(M))`,
`Λ_max = max_z |E_w^{-1}(z)|`. `d₀` = least power of two exceeding `w`, `B = n/d₀`.

> ### `[THM D]` Complement duality
> `p_r(μ_n) = 0` for `1 ≤ r < n`, so `p_r(M^c) = −p_r(M)`: **the syndrome map on complements is
> negation.** Hence `E_w^{-1}(−z) = {M^c : M ∈ E_w^{-1}(z)}` and
> ```text
>       Lambda_max(m, w)  =  Lambda_max(n - m, w)     exactly,
> ```
> i.e. `(ρ, γ) ↦ (1 − ρ − 2γ, γ)`. At `ρ = 1/2, γ = 5/32` this sends the milestone point to
> `ρ' = 3/16` at the same `γ` — **both strictly below their own Johnson radii**, so the strip is
> closed under the duality and the high-rate and low-rate halves are the same problem.
>
> Verified two ways: directly on 200 random subsets, and by the table below, where every
> `m ↔ n−m` pair returns the identical `Λ_max`.

> ### `[THM C]` Block convolution
> `μ_n = ⨆_{j<B} g^j μ_{d₀}` is the factorisation `X^n − 1 = ∏_j (X^{d₀} − c_j)`. Writing
> `M_j = g^j S_j` with `S_j ⊂ μ_{d₀}`,
> ```text
>       p_r(M)  =  Sum_{j<B} (g^r)^j  p_r(S_j) .
> ```
> The syndrome is a **DFT-like `B`-term combination of the block syndromes**, with weights
> `(1, t, t², t³)`, `t = g^r`. This is what "four-fold sumset representation question" means,
> made explicit. Verified.

> ### `[THM S]` Seed decomposition, and the sandwich
> Every `M` factors **uniquely** as `M = (⋃ of t full blocks) ⊔ S` with `S` block-free, and
> `syn(M) = syn(S)` because a full block's locator `X^{d₀} − c` has coefficients only in degrees
> divisible by `d₀ > w`. Therefore
> ```text
>    Lambda_max  =  max_z  Sum_{S block-free, syn(S) = z}  C( B - t(S), (m - |S|)/d_0 )
> ```
> and, since `C(B,·) ≤ 2^B`,
> ```text
>    Lambda_0^gen   <=   Lambda_max   <=   2^B * Psi ,
>    Psi := max_z #{ S block-free : syn(S) = z, |S| = m mod d_0 } .
> ```
> **At `B = 4` the milestone is exactly: the syndrome map is `poly(n)`-to-one on block-free
> sets.** Nothing else is in the way — the constant is `2^B = 16`.

### `[THM]` The seed-extended condensate in closed form

A block-free `S` of size `s` meets at least `⌈s/(d₀−1)⌉` blocks, and the `t = (m−s)/d₀` full
blocks must come from the untouched ones, so the free lower bound is

```text
   Lambda_0^gen  =  max over s = m (mod d_0)  of  C( B - ceil(s/(d_0-1)),  (m-s)/d_0 ) .
```

At `B = 4` this is `C(4, m/d₀)` when `d₀ | m` and `C(3, ⌊m/d₀⌋)` otherwise — i.e. `1, 3, 4` or
`6`, never more.

## 2. `[MEASURED]` The gas is empty

`Λ_max` computed **exactly** (full enumeration, base-`p` packed syndromes, sorted) at every
`(k,w)` in the strip with `C(n, min(m,n−m))` affordable.

| `n` | points in strip | `Λ_max` range | `Λ_max = Λ₀^gen` | exceptions |
|---|---|---|---|---|
| 16 | 54 (3 primes) | `1 … 6` | 50 / 54 | `+1` at `w=2` (the `γ=1/8` edge), `p=257` only |
| 32 | **32** (`p=1153`, `w=4,5,6,7`) | `1 … 4` (8×`1`, 20×`3`, 4×`4`) | **32 / 32** | **none** |

The rows that matter — the `ρ = 1/2` milestone points, and the point closest to Johnson:

```
     p   k   w   m    rho   gamma  Johnson  d0  B    #subsets  Lam_max  Lam_0^gen  gas
  1153  16   5  21  0.500  0.1562   0.2071   8  4   129024480        3          3   OK
  1153  16   6  22  0.500  0.1875   0.2071   8  4    64512240        3          3   OK
  1153  14   7  21  0.438  0.2188   0.2239   8  4   129024480        3          3   OK
```

`Λ_max = 3` at `ρ = 1/2` for both `γ = 0.156` and `γ = 0.188` against a Johnson radius of
`0.207`; and at `γ = 0.2188` — only `0.005` below Johnson, the tightest point reachable — still
`3`. Every `m ↔ n−m` pair in the sweep returns the identical value, which is `[THM D]` confirmed
32 times over.

> ### `[FINDING]` Inside the milestone strip, `Λ_max` is not merely `poly(n)` — it is **`O(1)`,
> and it equals the seed-extended condensate exactly.** The gas contributes **nothing** at
> `n = 16, 32` except a single `+1` at the `γ = 1/8` boundary at one prime.

Two caveats stated up front. `n ∈ {16, 32}` is two sizes, and `Λ₀^gen` is itself `O(1)`, so a
`poly(n)` gas would be invisible at these sizes; and `B = 4` forces `m ≥ w ≥ n/8`, so `C(n,m)`
grows past enumeration at `n = 64` (the cheapest strip point there is `C(64,9) ≈ 2.7×10^{10}`).
**This is evidence for the milestone, not a proof, and it cannot be extended by brute force.**

The structureless (Poisson) null predicts a max of `1`–`4` at these sizes, so the measurement is
*consistent with* no structure beyond the condensate — it does not by itself exclude a gas that
switches on later.

## 3. `[THM]` What can be proved: `t`-block elimination

> **Theorem.** Let `t` be the largest integer with `⌊tm/B⌋ ≤ w`. Then
> ```text
>       Lambda_max(m, w)   <=   C(B, t) * 2^{(B-t) d_0} .
> ```
>
> *Proof.* Fix `z` and `M` in the fibre. Order the blocks by occupancy; the `t` least-occupied
> hold `u ≤ ⌊tm/B⌋ ≤ w` elements, since the average of the `t` smallest of `B` numbers is at most
> the overall average. Let `U` be their union, `R = M ∖ U`. Then `|U| = m − |R|` is determined by
> `R`, and `p_r(U) = z_r − p_r(R)` for `r ≤ w ≥ |U|`, so Newton's identities give
> `e_1(U),…,e_{|U|}(U)`, hence `σ_U`, hence `U`. So `M` is determined by which `t` blocks are the
> least occupied (`≤ C(B,t)`) together with `R` (`≤ 2^{(B−t)d₀}`). ∎

`t = 1` is exactly the corpus's `IT.INJECTIVITY` (`Λ_max ≤ 2^{n−d₀}`). The content is `t ≥ 2`,
which needs `t ≲ Bγ/(ρ+γ) ≈ 1/(2(ρ+γ))` — low rate at fixed gap. Asymptotically the bound is
`2^{nρ/μ}` with `μ = ρ+γ`, and it beats the trivial `C(n,m) = 2^{nH(μ)}` exactly when
`γ/μ > 1 − H(μ)`.

| `n` | `ρ` | `γ` | Johnson | `t` | this bound | `IT.INJECTIVITY` | trivial `C(n,m)` | **gain** |
|---|---|---|---|---|---|---|---|---|
| 64 | 0.031 | 0.125 | 0.1455 | 3 | `2^{18.0}` | `2^{48}` | `2^{37.1}` | **19.1 bits** |
| 256 | 0.023 | 0.125 | 0.1297 | 3 | `2^{66.0}` | `2^{192}` | `2^{151.3}` | **85.3 bits** |
| 1024 | 0.021 | 0.125 | 0.1251 | 3 | `2^{258.0}` | `2^{768}` | `2^{610.6}` | **352.6 bits** |
| 1024 | 0.043 | 0.125 | 0.1643 | 2 | `2^{514.6}` | `2^{768}` | `2^{663.8}` | **149.2 bits** |

15 772 `(n,k,w)` points below Johnson at `B = 4` have `t ≥ 2`. Consistency: the bound is
respected at all 23 measured points.

It is **arithmetic**, not metric — it uses the binomial factorisation of `X^n − 1`, so it is not
capped by `GV = Johnson` — and it is not a moment, so `T3` does not apply. It therefore clears
`JOHNSON.THREE.CONSTRAINTS`, unlike the whole `Exc` line.

> ### `[STATUS]` But it is **exponential everywhere**, so it is **not** the milestone.
> `2^{n/4}` at its best. What it does is improve the standing unconditional bound in a region
> strictly below Johnson, by up to a factor `2^{n/2}`.

## 4. Where the proof gap now is, precisely

By `[THM S]` the milestone at `B = 4` is `Ψ ≤ poly(n)`: distinct block-free sets have distinct
syndromes, up to `poly(n)` multiplicity. Three routes were checked and none closes it:

| route | why it fails |
|---|---|
| pairwise intersection (Johnson-style) | two distinct members of a fibre meet in `≤ k−1` points — the *only* metric fact, and `GV = Johnson` caps it exactly at `√ρ−ρ` |
| eliminate two blocks unconditionally | given `z` and two blocks, the other two are constrained by `w` equations but not determined; the residual is a `B = 2` problem on `μ_{n/2}`, and folding it needs `max_z` of a convolution — Cauchy–Schwarz or `‖·‖_∞ Σ` both give exponential |
| `t`-block elimination pushed further | `t ≤ B−1` always (`t = B` needs `m ≤ w`), so the exponent `n(1−2γt)` never reaches `0` |

What the measurement adds is a sharper target than "`poly(n)`". `Λ_max = Λ₀^gen` says that **no
syndrome accumulates more seed-mass than a single best seed carries** — the sum over seeds never
beats its own largest term. Stated carefully, that is weaker than `Ψ = 1` (two seeds each
contributing `1` would total `2 < 3` and be invisible), but it is much stronger than
`Ψ = poly(n)`, and it suggests the right statement to attempt is **injectivity of the syndrome
map on block-free sets of size `≤ w`** — which is in fact *automatic*: for `|S| ≤ w`, Newton
determines `σ_S`. So the whole open part of `Ψ` lives on block-free seeds of size `> w`, and at
`B = 4` those occupy at least two blocks, hence carry at most `C(2,·) ≤ 2` full-block choices.

> ### `[REDUCTION]` At `B = 4`, `Λ_max ≤ 3 + 2·Ψ_>` where `Ψ_>` counts block-free seeds of size
> `> w` sharing a syndrome. The `|S| ≤ w` part of the seed sum is provably at most `3`.

| claim | tag |
|---|---|
| `[THM D]` complement duality `Λ_max(m,w) = Λ_max(n−m,w)` | **[THM]** proved + verified two ways |
| `[THM C]` block convolution `p_r(M) = Σ_j (g^r)^j p_r(S_j)` | **[THM]** proved + verified |
| `[THM S]` seed decomposition and `Λ₀^gen ≤ Λ_max ≤ 2^B Ψ` | **[THM]** proved |
| `Λ₀^gen` closed form; `∈ {1,3,4,6}` at `B = 4` | **[THM]** |
| `t`-block elimination `Λ_max ≤ C(B,t)2^{(B−t)d₀}` | **[THM]** proved, generalises `IT.INJECTIVITY` |
| `Λ_max = Λ₀^gen` throughout the strip | **[MEASURED]** `n = 16, 32` only |
| `Λ_max = poly(n)` in the strip (the milestone) | **[OPEN]** — unchanged |
| the measurement can be extended by brute force | **[FALSE]** — `n = 64` needs `C(64,9) ≈ 2.7×10^{10}` at the cheapest strip point |
