# THE PRIZE — ROUND 129: the deeper rungs — premise verified, and a correction to my own margin table
**2026-08-16.** Asked whether safety is provable a rung or two below `δ*`. The premise checks out
exactly. The arithmetic I gave for it did not, and the correction removes the conclusion.

> **A. THE PREMISE HOLDS, EXACTLY.** At rung `t = d+1` the family must have `p_1,…,p_{d−1}` pinned;
> a union of `μ_d`-cosets has them all zero identically, giving `C(n/d, r/d)`. Measured by exact DP
> over `𝔽_p^{d−1}` at `n=16, k=8`:
>
> | `d` | `t` | `r` | crystal | `p` | background `C(n,r)/p^{d−1}` | `max_λ N(λ)` | argmax `= 0`? |
> |---|---|---|---|---|---|---|---|
> | 2 | 3 | 10 | 56 | 241 | 33.23 | **56** | yes |
> | **4** | **5** | **12** | **4** | 17 | 0.370 | **4** | yes |
> | **4** | **5** | **12** | **4** | 97 | 0.0020 | **4** | yes |
> | **4** | **5** | **12** | **4** | 113 | 0.0013 | **4** | yes |
>
> **At `d = 4` the crystal is the maximum exactly, at every prime, with no correction at all** —
> even at `p = 17`, because with `d−1 = 3` pinned conditions the background falls like `p^{−3}`.
>
> **B. AND THE MARGINS ARE REAL.** Requirement `2^{127}` against the crystal `C(n/d, n/(2d)+1)`:
>
> | `d` | `δ = 1−ρ−(d+1)/n` | crystal | **margin** |
> |---|---|---|---|
> | 2 | 0.48828125 | `2^{124.15}` | `2^{2.85}` |
> | 4 | 0.48046875 | `2^{60.62}` | `2^{66.38}` |
> | 8 | 0.46484375 | `2^{29.08}` | `2^{97.92}` |
> | 16 | 0.43359375 | `2^{13.48}` | `2^{113.52}` |
>
> **C. BUT MY CLAIM THAT THE TRIVIAL BOUND CLOSES THEM WAS WRONG.**

---

## 1. The correction

I asserted that at `d = 8` the trivial bound `crystal·θ(q)^{n/d}` already proves safety with 63 bits
to spare. **That is false.** `θ(q)^{n/d}` is the `d = 2` trivial bound and it does not carry.

At level `d`, Theorem A generalises correctly — the deviation datum per coset is
`x_i := (s_1(T_i),…,s_{d−1}(T_i))`, the **nonconstant Fourier coefficients of `1_{T_i}`** on `μ_d`
(so `x_i = 0` ⟺ `T_i ∈ {∅, μ_d}` ⟺ the coset is free), and

> `N(λ) = Σ_{(x_i) : Σ_i α^{ij}x_i^{(j)} = λ_j ∀j} C(m − k(x), (r − a(x))/d)`, `m = n/d`,

which at `d=2` is exactly R111-A. But the **deviation alphabet has `2^d − 2` nonzero symbols per
coset**, not 2. With the weight ratio `W(k)/W(0) ≈ 2^{−k}` (which does hold for every `d`), the
trivial bound is therefore `≈ (1 + (2^d−2)/2)^{n/d} = 2^{n(d−1)/d}`:

| `d` | 2 | 4 | 8 | 16 |
|---|---|---|---|---|
| alphabet `2^d−2` | 2 | 14 | 254 | 65534 |
| `crystal × trivial` | `2^{252.15}` | `2^{252.62}` | `2^{253.08}` | `2^{253.48}` |
| total `Σ_λ N(λ) = C(n,r)` | `2^{251.63}` | `2^{251.49}` | `2^{250.95}` | `2^{248.79}` |

> **The trivial bound is `≈ 2^{252}` at every rung — it is just "max ≤ total", and it closes
> nothing anywhere.** My table's "PROVED" column was this quantity mis-evaluated as `θ(q)^{n/d}`.

## 2. What the corrected picture says

The gain must come, at every rung, from the **lattice condition** — the `p^{−(d−1)}` suppression —
i.e. from the level-`d` analogue of `ρ_σ(L)`. At `d = 2` that analogue is Open 111-A: needed
`2^{2.85}`, proved `2^{102.46}`, heuristic `2^{−114.07}`.

**For `d ≥ 4` I have not computed it.** So the honest status of "back off two rungs" is:

- **the target is `2^{66.38}` at `d=4` and `2^{97.92}` at `d=8`, instead of `2^{2.85}`** — a genuine
  and large relaxation, and §A shows the structure it must beat really is just the crystal;
- **whether the level-`d` theta comes in under those targets is unknown**, and the `d=2` evidence
  (proved `2^{102.46}` against a heuristic `2^{−114}`) suggests the proved bound may not shrink with
  `d` even though the target grows — in which case `d=8`'s `2^{97.92}` target against a `d=2`-like
  proved value of `2^{102}` would still be short, by `4` bits rather than `100`.

**That last reading is the one worth testing**, and it is a real prospect: `4` bits short instead of
`100` is a different kind of problem. But it is a guess about a quantity I have not computed, and I
have already been wrong once in this round by guessing at exactly this kind of extrapolation.

## 3. Fences

§A is exact DP over `𝔽_p^{d−1}`, all `p^{d−1}` classes enumerated, at `n=16` only; the `d=4` rows
are three primes. §B is arithmetic on `C(n/d, n/(2d)+1)` and is exact. §1's generalisation of
Theorem A is derived (the Fourier characterisation of `x_i = 0` is exact: `(s_0,…,s_{d−1})` is the
DFT of `1_T`, so `x = 0` iff `1_T` is constant) but **not verified numerically**, and the weight
ratio `≈ 2^{−k}` is an asymptotic reading of `C(m−k,(r−a)/d)/C(m,r/d)` with `a ≈ kd/2`, not a proved
inequality. §1's trivial-bound table uses that reading. **The previous round's claim that safety is
provable at `δ ≤ 0.46484375` by the trivial bound is withdrawn.** §2's final paragraph is explicitly
a guess. **No bound on the prize is proved. The prize is not proved.**
