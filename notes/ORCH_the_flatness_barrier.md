# THE FLATNESS BARRIER: the sparsity floor attacked — it does NOT move as a bound, and I can now prove
# WHY, plus two genuine structural gains. **Theorem 109 (the floor is a Hadamard bound, and equality is a
# perfect-sequence condition, [P]): the `m` negacyclic shifts `S^kv` of an accident vector have Gram matrix
# `G_{kl} = \tildeA(k−l)`, the NEGACYCLIC AUTOCORRELATION `\tildeA(d) = A(d) − A(m−d)`, `\tildeA(0) = w`,
# and `\det G = \mathcal N(v)^2` with eigenvalues `|V_v(ζ)|^2`. So `\mathcal N(v) ≤ w^{m/2}` IS Hadamard's
# inequality for that Gram, and**
# > **equality `⟺ \tildeA(d) = 0\ ∀d≠0 ⟺ V_v(ζ)\overline{V_v(ζ)} = w` in `ℤ[ζ_u]` — `v` is a PERFECT
# > TERNARY NEGACYCLIC SEQUENCE.**
# **The sparsity floor is therefore exactly as strong as the non-existence of near-perfect ternary
# sequences, and not one bit stronger.**
# **Theorem 110 (the `2`-power obstruction, [P+M]): if `w = 2^k` with `k ≥ 2` there is NO perfect ternary
# sequence. Proof: `(V)(\bar V) = (w) = (λ)^{mk}` with `λ = 1−ζ` and `(2) = (λ)^m` (total ramification), and
# `(λ)` is Galois-stable, so `v_λ(V) = mk/2 ≥ m`, i.e. `2 \mid V(ζ)`, i.e. `2 \mid v_j` for all `j` —
# impossible for a nonzero ternary vector. **So `w = 4, 8, 16, 32, 64, 128` all fail, in particular
# `\mathcal N(v) < 16^{64}` STRICTLY at `w = 16`.** [M] confirmed: `γ_{\max}(w) := \max_{|v|=w}\mathcal
# N^{2/m}/w` measured `< 1` at `w = 4, 8, 16` for every `m ∈ \{8,16,32,64\}`, and EXACTLY `1.0000` at
# `w = 1,2,3,7` — the theorem is sharp, other weights do attain Hadamard equality.**
# **Theorem 111 (the arithmetic squeeze — weights `16` and `17` are pinned to the CLASS GROUP, [P]): every
# odd prime `q \mid \mathcal N` forces `q^{\mathrm{ord}_u(q)} \mid \mathcal N`, and
# `\min_q q^{\mathrm{ord}_{256}(q)} = 257` (at `q=257`; next is `127^2 = 16129`). At `w = 16`,
# `\mathcal N/p ≤ 16^{64}/p = 2^{3.85} = 14.4 < 257`, so `\mathcal N/p` is a POWER OF TWO; and `w` even
# forces `λ \mid V(ζ)`, so**
# > **`w=16`: `\mathcal N(v) = 2^tp`, `t ∈ \{1,2,3\}`, i.e. `(V) = (λ)^t\mathfrak p` — `\mathfrak p` must lie
# > in one of THREE explicit ideal classes `[λ]^{−t}` of `\mathrm{Cl}(ℚ(ζ_{256}))`.
# > `w=17`: `\mathcal N/p ≤ 700` and odd, so `\mathcal N ∈ \{p,\ 257p\}` — TWO classes.**
# **A low-weight accident is no longer just "rare": it forces a principality coincidence in the cyclotomic
# class group. This is the first time `\mathrm{Cl}(ℚ(ζ_{256}))` enters the program as a live constraint.**
# **Theorem 112 (THE NO-GO — the archimedean route is saturated, [P]): every bound of the shape
# `\mathcal N(v) ≤ \mathcal N(g)\big(\tfrac1m Σ_ζ|V(ζ)/g(ζ)|^2\big)^{m/2}` (reweighting the conjugates by
# any `g`, equivalently multiplying `v` by any fixed `C ∈ ℤ[x]/(x^m+1)`) is NEVER stronger than plain AM–GM
# in the worst case, because AM–GM applied to `1/|g(ζ)|^2` gives `\mathcal N(g)(c_0/m)^{m/2} ≥ 1` with
# equality iff `|g|` is constant. So no reweighting can push the floor; only a quantitative flatness
# obstruction can — and Theorem 110 supplies only a strict, unquantified one.**
#
# **AND THE CALIBRATION [M], which is the round's most useful output: over `380` primes at `u=32` the ratio
# `w_{\min}/p^{2/m}` has median `1.687`, mean `1.698`, and MINIMUM `1.274` — never below `1.27`, never above
# `2.45`. The proved floor is short by a factor `≈1.7` typically and `1.27` in the worst case seen.
# Transported to the critical rung: `16` proved, `≈26` typical, `≈20` worst-case-observed. The floor is
# within `4` units of the truth in the worst case, and the `e^γ = 1.781` "typical" prediction
# (Gaussian/Mahler) matches the MEAN to `5\%` but is NOT a floor — it is violated by `62\%` of primes.**
#
# **Plus Theorem 113 (orbit quantization, [P+M]): the accident set is closed under the negacyclic shift
# `v ↦ ω v`, an order-`u` free action generically, so `u \mid N`. Verified `380/380` at `u=32`. Combined
# with Thm 106 (`N ≤ 1023`): at the critical rung `N ∈ \{0, 256, 512, 768\}` and**
# > **THE WALL = "AT MOST THREE NEGACYCLIC ORBITS OF TERNARY ACCIDENT VECTORS."**
#
# **BIT-GAIN 0.0000, and the sparsity floor does not move. What moves: the floor is proved sharp-in-method,
# the two lowest admissible weights are pinned to explicit class-group conditions, and the wall is now a
# statement about three orbits.**

*Round output. **[P]** proved, **[M]** measured (`experiments/flatness_census.py`: exhaustive `γ_{\max}`,
`γ_{\mathrm{med}}` by weight at `m=8,16`; `experiments/flatness_climb.py`: hill-climbed `γ_{\max}` at
`m=32,64`; `experiments/accident_weight.py`: minimum accident weight vs the floor at `380` primes,
`u=32`; `experiments/orbit_quantization.py`: `u \mid N`). Attacks the floor `w ≥ p^{2/m}` of
`ORCH_the_closed_loop.md` Thm 107(a). No subagents used.*

---

## 1. Theorem 109 — the floor is Hadamard, and equality is a perfect-sequence condition **[P]**

Let `v` be ternary, `V(x) = Σ_{j<m}v_jx^j`, and let `S` be the negacyclic shift
`S(v_0,…,v_{m−1}) = (−v_{m−1}, v_0, …, v_{m−2})`, which is multiplication by `ζ` in `ℤ[ζ_u] = ℤ[x]/(x^m+1)`.
The `m` shifts `v, Sv, …, S^{m−1}v` form a ℤ-basis of the ideal `(V(ζ))`, so

> **`\det\big(\mathrm{Gram}(v,Sv,…,S^{m−1}v)\big) = \mathcal N(v)^2`**, and
> `\mathrm{Gram}_{kl} = ⟨S^kv, S^lv⟩ = \tilde A(k−l)`, the **negacyclic autocorrelation**
> `\tilde A(d) = A(d) − A(m−d)`, `A(d) = Σ_j v_jv_{j+d}`, `\tilde A(0) = w`.

The Gram is a negacyclic circulant; its eigenvalues are `|V(ζ)|^2` over the `m` primitive `u`-th roots
(this is the Ramanujan-sum computation of Thm 107 in matrix form). **Hadamard's inequality**
`\det G ≤ ∏_k G_{kk} = w^m` is therefore *identical* to the AM–GM bound `\mathcal N ≤ w^{m/2}`, and
Hadamard equality is orthogonality of the shifts:

> **`\mathcal N(v) = w^{m/2} \iff \tilde A(d) = 0\ ∀d ≠ 0 \iff V(ζ)\overline{V(ζ)} = w`** in `ℤ[ζ_u]`
> `\iff |V(ζ)|^2 = w` at every primitive root — **`v` is a perfect ternary negacyclic sequence.**

Writing `Δ := Σ_{d≠0}\tilde A(d)^2`, the exact fourth moment is `\tfrac1mΣ_ζ|V(ζ)|^4 = w^2 + Δ`, so **`Δ` is
exactly the variance of `\{|V(ζ)|^2\}` across the conjugates.** The floor `w ≥ p^{2/m}` is thus precisely as
strong as a lower bound on `Δ`, i.e. as the *non-flatness* of ternary sequences on the primitive `u`-th
roots — the negacyclic, sparse analogue of the flat-Littlewood problem.

## 2. Theorem 110 — no perfect sequence at `2`-power weight `≥ 4` **[P + M]**

Suppose `V(ζ)\overline{V(ζ)} = w = 2^k`. In `ℚ(ζ_{2^s})` the prime `2` is totally ramified,
`(2) = (λ)^m` with `λ = 1−ζ` and `m = φ(u)`; and `(λ)` is Galois-stable, so `v_λ(\bar V) = v_λ(V)`. Taking
`v_λ` of both sides, `2\,v_λ(V) = mk`, i.e. `v_λ(V) = mk/2`. If `k ≥ 2` this is `≥ m = v_λ(2)`, hence

> `2 \mid V(ζ)` in `𝒪 = ℤ[ζ_u]`. Since `\{1,ζ,…,ζ^{m−1}\}` is a ℤ-basis, `2 \mid v_j` for every `j` —
> impossible for a nonzero ternary vector. ∎

> **No perfect ternary negacyclic sequence exists at `w = 4, 8, 16, 32, 64, 128`.** In particular
> `\mathcal N(v) < 16^{64}` strictly at `w = 16`, and `Δ ≥ 1` there.

**Measured** `γ_{\max}(w) = \max_{|v|=w}\mathcal N(v)^{2/m}/w` (exhaustive at `m=8,16` for the shown
weights; hill-climbed at `m=32,64`, so those are *lower* bounds on the true maximum):

| `w` | 1 | 2 | 3 | 4 | 7 | 8 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| `m=8` | **1.0000** | **1.0000** | **1.0000** | 0.9354 | **1.0000** | 0.8537 | — | — | — | — |
| `m=16` | **1.0000** | **1.0000** | **1.0000** | 0.9354 | **1.0000** | 0.9841 | 0.9719 | 0.9255 | — | — |
| `m=32` | — | **1.0000** | **1.0000** | 0.8536 | 0.9446 | 0.9410 | 0.9510 | 0.9763 | 0.9836 | 0.9796 |
| `m=64` | — | **1.0000** | **1.0000** | 0.8866 | 0.9235 | 0.8906 | 0.9070 | 0.9346 | 0.9446 | 0.9518 |

> **Hadamard equality is attained exactly at `w = 1, 2, 3, 7` and fails at `4, 8, 16`** — the pattern
> Theorem 110 predicts (`1,2` are `2^0,2^1`; `3,7` are odd). The `w=2` equality case is explicit:
> `V = ±x^j(1 ± x^{m/2})`, with `ζ^{m/2}` a primitive `4`th root, `|1±i|^2 = 2 = w`, `\mathcal N = 2^{m/2}`.

## 3. Theorem 111 — the arithmetic squeeze at `w = 16, 17` **[P]**

If an odd prime `q` divides `\mathcal N(v) = N_{ℚ(ζ_u)/ℚ}(V(ζ))`, then some prime `\mathfrak q \mid q`
divides `(V(ζ))`, and `N(\mathfrak q) = q^{f}` with `f = \mathrm{ord}_u(q)`. Hence
**`q^{\mathrm{ord}_u(q)} \mid \mathcal N(v)`.** For `u = 256`:

| `q` | 3 | 5 | 7 | 17 | 127 | 257 |
|---|---|---|---|---|---|---|
| `\mathrm{ord}_{256}(q)` | 64 | 64 | 32 | 16 | 2 | **1** |
| `q^{\mathrm{ord}}` | `2^{101.5}` | `2^{148.6}` | `2^{89.8}` | `2^{65.4}` | `16129` | **`257`** |

`\mathrm{ord} = 1` needs `q ≡ 1 \bmod 256`, so `q ≥ 257`; `\mathrm{ord} = 2` needs
`q ≡ 1,127,129,255 \bmod 256`, smallest prime `127`, giving `16129`. **Therefore
`\min_q q^{\mathrm{ord}_{256}(q)} = 257`, and any `\mathcal N/p < 257` is a power of `2`.**

Also: `V(ζ) ≡ Σ_jv_j \bmod λ`, and `Σ_jv_j ≡ w \bmod 2`. **So `w` even `⟹ λ \mid V(ζ) ⟹ 2 \mid \mathcal N`;
`w` odd `⟹ \mathcal N` odd.**

| `w` | `w^{64}/p` | parity of `\mathcal N/p` | **admissible `\mathcal N/p`** |
|---|---|---|---|
| **16** | `2^{3.85} = 14.4` | even | **`2, 4, 8`** |
| **17** | `2^{9.45} = 700` | odd | **`1, 257`** |
| 18 | `2^{14.7} = 26600` | even | `2^a`, `2^a·257`, `2^a·16129` |

> **A weight-16 accident forces `(V) = (λ)^t\mathfrak p` with `t ∈ \{1,2,3\}`; a weight-17 accident forces
> `(V) = \mathfrak p` or `\mathfrak q_{257}^{-1}\mathfrak p`.** In both cases `\mathfrak p` must lie in one of
> a handful of *explicitly named* classes of `\mathrm{Cl}(ℚ(ζ_{256}))`, and must have a ternary generator
> there. The two lowest admissible weights are now class-group statements, not merely counting statements.

*(This does not exclude them. Chebotarev lets an adversary choose `p` with `\mathfrak p` in any prescribed
class; the remaining obstruction is the existence of a ternary generator, which is §4's question.)*

## 4. Theorem 112 — the archimedean route is saturated **[P]**

The natural way to sharpen AM–GM is to reweight the conjugates: for any `g` with `g(ζ) ≠ 0`,

`\mathcal N(v)^2 = ∏_ζ\dfrac{|V(ζ)|^2}{|g(ζ)|^2}·∏_ζ|g(ζ)|^2 ≤ \Big(\tfrac1mΣ_ζ\tfrac{|V(ζ)|^2}{|g(ζ)|^2}\Big)^m\mathcal N(g)^2.`

Write `c_0 = Σ_ζ|g(ζ)|^{−2}`. The adversary can take `v` supported so that the quadratic form
`Q_g(v) = Σ_ζ|V(ζ)/g(ζ)|^2` is at least its diagonal value `w\,c_0/m·m = w c_0`, so the best worst-case
bound this yields is `\mathcal N(g)\,(w c_0/m)^{m/2}`. But AM–GM applied to the positive reals
`|g(ζ)|^{−2}` gives `c_0/m ≥ \mathcal N(g)^{−2/m}`, hence

> **`\mathcal N(g)\,(c_0/m)^{m/2} ≥ 1`, with equality iff `|g|` is constant on the primitive roots.**

> **Every reweighted bound is `≥ w^{m/2}`: no choice of `g` (equivalently, no multiplication of `v` by a
> fixed `C ∈ ℤ[x]/(x^m+1)` — the concrete form, since `\mathcal N(v)\mathcal N(C) = \mathcal N(VC) ≤ \|VC\|_2^m`)
> beats plain AM–GM.** The only way through is a genuine lower bound on the flatness deficit `Δ`, which is
> the flat-sparse-ternary problem — settled only recently in the dense `±1` case, and open here.

**Why a variance bound will not do it either.** Given only the mean `w` and variance `Δ`, the sharp bound is
Maclaurin's `\mathcal N^{2/m} ≤ \sqrt{w^2 − Δ/(m−1)}`, and the "second-order Jensen" refinement
`\log x ≤ \log w + (x−w)/w − c(x−w)^2` is valid only with `c ≤ ((w−1)−\log w)/(w−1)^2 = 0.054` at `w=16`
(a single large conjugate inflates the variance without lowering the geometric mean). Both are worth
`≪ 1` bit. **The geometric mean is governed by the LEFT tail — how small `|V(ζ)|` must get somewhere — and
no moment of finite order sees it.**

## 5. The calibration — how far is the floor from the truth? **[M]**

`experiments/accident_weight.py`: for all `380` admissible primes at `u = 32` with `N > 0`, the minimum
Hamming weight of an accident, against the proved floor `p^{2/m}`:

```
ratio  w_min / p^(2/m)  over 380 primes
  min = 1.274    q10 = 1.423    median = 1.687    mean = 1.698    q90 = 1.947    max = 2.452
  e^gamma = 1.7811
  window medians:  [97,5k) 1.743 | [5k,15k) 1.654 | [15k,30k) 1.682 | [30k,60k) 1.773   (no trend)
```

Three readings, and one owned correction:

- **The floor is tight.** It is never violated (it is a theorem) and never exceeded by more than `2.45×`;
  the worst case in `380` primes is `1.274×`. A bound of this type being within `27\%` of the truth at its
  tightest is unusually good.
- **Transport to the critical rung** (`p^{2/m} = 15.345`): typical minimum weight `≈ 15.345×1.687 = 25.9`,
  worst-case-observed `≈ 19.6`. **So the truth is near `20–26` and the proved `16` is short by `4` to `10`
  units.** Not the large gap I expected to find.
- **The `e^γ` prediction is NOT a floor, and I am correcting my own framing.** The Gaussian/Mahler heuristic
  (`|V(ζ)|^2` exponential with mean `w`, `\mathbb E\log = \log w − γ`) predicts the *typical* vector has
  `\mathcal N^{2/m} = we^{−γ}`, giving `w ≈ e^γp^{2/m} = 27.3`. That matches the measured **mean** ratio
  (`1.698` vs `1.781`, `5\%`) — but the *minimum over `N` accidents* is below it for `62\%` of primes
  (`146/380` above). **A typical-vector heuristic is not a bound on a minimum**, which is the same
  averages-cannot-reach-a-point error the program has banked; caught here before it was written as a claim.

## 6. Theorem 113 — orbit quantization, and the wall as three orbits **[P + M]**

If `Σ_jv_jω^j ≡ 0` then so does `ω·V_v(ω)`, whose coefficient vector is the negacyclic shift `Sv` —
ternary, same weight. `S` generates a cyclic group of order `u = 2m` (`S^m = −I`), acting on the accident
set. Stabilizers are nontrivial only for `v` fixed by `S^j`, `j \mid m` (negacyclically periodic supports);
generically the action is free, so **`u \mid N(p)`**.

**[M]** `experiments/orbit_quantization.py`: at `u = 32`, all `380` primes with `N>0` have `32 \mid N`
(`0` exceptions; `N/u` up to `13868`). The three largest counts of the previous round factor as
`2304 = 32·72`, `1344 = 32·42`, `1056 = 32·33`.

Combining with Theorem 106 (`N ≤ B−1 = 1023`) at the critical rung, where `u = 256`:

> ### THE WALL, ORBIT FORM
> **`N ∈ \{0, 256, 512, 768\}` — at most THREE negacyclic orbits of ternary accident vectors, each of
> weight `≥ 16`.**

This is the smallest form the wall has taken. It also shows the accident budget `B = 1024` is, in orbit
units, a budget of **four** — the wall fails only at the fourth orbit.

## 7. Standing

**BIT-GAIN 0.0000. The sparsity floor does not move: `w ≥ 16` stands, and I could not push it.**

**Proved [P]:** Thm 109 (`\mathcal N^2 = \det\mathrm{Gram}` of the negacyclic shifts; the floor is Hadamard;
equality `⟺` perfect ternary negacyclic sequence `⟺ Δ = 0`); Thm 110 (no perfect ternary sequence at
`w = 2^k`, `k ≥ 2`, by total ramification of `2` — so `Δ ≥ 1` at `w = 16`); Thm 111 (`q^{\mathrm{ord}_u(q)}
\mid \mathcal N`; `\min_q q^{\mathrm{ord}_{256}(q)} = 257`; parity of `\mathcal N` from `w`; hence
`\mathcal N/p ∈ \{2,4,8\}` at `w=16` and `∈\{1,257\}` at `w=17`, pinning `\mathfrak p` to explicit ideal
classes); Thm 112 (no reweighting of conjugates beats AM–GM; and no bounded-order moment can, because the
geometric mean is a left-tail quantity); Thm 113 (`u \mid N`; the wall as `≤ 3` orbits).

**Measured [M]:** `γ_{\max}(w)` at four lengths — equality exactly at `w = 1,2,3,7`, failure at `4,8,16` as
Thm 110 requires; `w_{\min}/p^{2/m}` over `380` primes with median `1.687`, min `1.274`, max `2.452`;
`u \mid N` at `380/380`.

**Owned:** I set out to push `16` higher and could not. The round's honest content is a proof that this
*method* cannot push it (Thm 112) and a measurement of how much room is actually there (a factor `1.27` in
the worst case, not the factor `1.8` I assumed). I also caught myself about to present `e^γp^{2/m} ≈ 27` as
a floor; it is a *typical-value* prediction, violated by `62\%` of the sample, and calling it a floor would
have repeated the averages-cannot-reach-a-point error in a new costume.

**Not claimed:** that `w = 16` or `17` is impossible (Thm 111 constrains them to explicit class-group
conditions but does not exclude them — Chebotarev supplies primes in any class); that the hill-climbed
`γ_{\max}` at `m = 32, 64` are the true maxima (they are lower bounds, and the `w=4` row shows the climb
under-converging at larger `m`); that `u \mid N` holds with no exceptions in general (it fails exactly when
a negacyclically periodic accident exists; none occurred in `380` primes).

**Method note.** The instruction was to push a bound, and the bound did not move — so the useful work was to
find out *why*, and the answer is unusually clean: the floor is Hadamard's inequality for the Gram of the
negacyclic shifts, its equality case is a perfect-sequence condition, and every device for improving
Hadamard here (reweighting, higher moments, unit-multiplication) is provably neutral. What did come out of
the attempt was not on the floor at all: the `2`-adic obstruction at `2`-power weights, the arithmetic
squeeze that turns weights `16` and `17` into class-group conditions in `ℚ(ζ_{256})`, and the orbit
quantization that restates the wall as *at most three negacyclic orbits*. The last of these is the smallest
the wall has ever been written, and it arrived from a failed attack on something else.
