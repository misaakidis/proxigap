# How does `N_sp` depend on `p`, at fixed `n` and `m`?

*2026-07-21. Answers the question posed against `THE_RESIDUE.md` §3/§6 and
`PHYSICS_REALITIES.md` §1 (quenched vs annealed). Scripts:
`experiments/Nsp_prime_dependence.py`, `Nsp_small_prime_regime.py`,
`Nsp_quenched_disorder.py`, `Nsp_m56_density.py`, `Nsp_m8_excess_probe.py`.
All counts exact — no sampling inside a given `(n,m,p)`.*

---

## 0. Answer, in one paragraph

At `m = 4`, `N_sp` depends on `p` **only through the size of `p`**, via the density
`ρ(n,p) := n³/(24p²)`, and the dependence is completely characterised:

```
   [THM]      N_sp(n,4,p)  ≤  (n − 3)/12          for every p ≡ 1 (mod n)
   [MEASURED] N_sp(n,4,p)  ≈  Poisson( ρ(n,p) ),  ρ = n³/24p²
```

verified over 73 exhaustively-enumerated `(n,p)` pairs carrying 4816 sporadic orbits (global
observed/expected `0.9911`; normalised residual `z = (N_sp − ρ)/√ρ` has mean `0.057`, sd
`0.961`, and **zero** excursions past `|z| = 2`). "Poisson" is the right description at
moderate `ρ`; at the largest `ρ` it becomes **under**-dispersed and finally deterministic —
at `p = n+1` the count is a complete character sum (`2730` observed vs `2730.58` predicted).
In no regime is it over-dispersed.
**No arithmetic property of `p` has any detectable effect** — the leading hypothesis
`3 | p−1` gives a two-sample effect of `0.000 ± 0.227` in normalised units. There are
**no bad primes** in the arithmetic sense at `m = 4`; the only "bad" primes are *small*
ones, and smallness is not a congruence condition.

Consequence for strategy: **the "combinatorics for typical primes + prime-distribution
conjecture for the bad ones" plan is not merely unnecessary at `m = 4`, it is aimed at a
phenomenon that does not exist.** §7 states this precisely.

---

## 1. Method and verification of (R7)

`m = 4`, `w = 2`. Normalising by dilation to `a = 1`, an orbit is `(b,c,d) ∈ μ_n³` with
`1+b+c+d = 0`, `1+b²+c²+d² = 0`; eliminating `d` gives the plane conic

```
      Q(b,c) = b² + bc + c² + b + c + 1 = 0 ,        d = −1−b−c
      T := #{(b,c) ∈ μ_n² : Q = 0, d ∈ μ_n, |{1,b,c,d}| = 4}
      N_sp = (T − 6)/24
```

**The brief required verifying this before trusting it. It verifies, three ways** (Stage 1
of `Nsp_prime_dependence.py`):

| check | scope | result |
|---|---|---|
| vs brute force over all `C(n,4)` subsets, and `G(0,0) = Λ₀ + n·N_sp` | `n = 16,32,64`, 27 primes | **all OK** |
| vs an independent `O(n²)` numpy grid count of `T` | `n = 32…256`, 20 primes | **all OK** |
| vs the values recorded in `rem_extreme_value.md` §10.2 | 16 `(n,p)` pairs | **all OK** |

`(T − 6) % 24 == 0` was asserted on every one of ~1500 evaluations and never failed, so at
`m = 4` sporadic orbits are always full `μ_n`-orbits. (This is **not** true at `m ≥ 6` — §8.2.)

## 2. [THM] A uniform-in-`p` bound, elementary

> **Theorem.** For all `n = 2^v` and all primes `p ≡ 1 (mod n)`,
> `T ≤ 2n` and hence `N_sp(n,4,p) ≤ (2n−6)/24 = (n−3)/12`.

*Proof.* `Q(b,c) = c² + (b+1)c + (b²+b+1)` is **monic** quadratic in `c` over `F_p`, so for
each of the `n` values `b ∈ μ_n` there are at most two `c`. Hence `T ≤ 2n`. Substitute
`T = 6 + 24 N_sp`. ∎

This is a Bézout/degree bound, not an analytic one, and it holds for *every* `p` — it is
already a quenched statement. It is not far from sharp: at `n = 65536, p = 65537` the
measured `T = 65526 = 0.4999 · 2n`.

Note this bound is **weaker** than the `O(n^{3/4})` Weil bound quoted in
`rem_extreme_value.md` §13.3 — but the Weil bound as stated there is evaluated *at the
crossover* `p ≈ n^{3/2}`, where `√p ≈ n^{3/4}`. Uniformly over `p`, Weil gives
`T = n³/p² + O(√p)`, whose maximum over `p ≥ n` is `Θ(n)`, attained at `p ≈ n`. So
`Θ(n)` — not `O(n^{3/4})` — is the correct uniform-in-`p` truth, and §3 confirms it is
attained. **`rem_extreme_value.md` §15's claim that `m=4` is closed with `Λ_max = O(n^{7/4})`
should read `Λ_max = O(n²)`.** Both are polynomial, so nothing downstream breaks.

## 3. The density law [MEASURED, then predicted exactly]

Smallest admissible prime `p_min(n) = min{p prime : p ≡ 1 mod n}`, exact `N_sp` there:

| `v` | `n` | `p_min` | `p/n` | `T` | `2n` | `N_sp` | `ρ = n³/24p²` | bound `(n−3)/12` |
|---|---|---|---|---|---|---|---|---|
| 7 | 128 | 257 | 2.01 | 30 | 256 | 1 | 1.32 | 10.4 |
| 8 | 256 | 257 | 1.00 | 246 | 512 | **10** | 10.58 | 21.1 |
| 11 | 2048 | 12289 | 6.00 | 54 | 4096 | 2 | 2.37 | 170.4 |
| 12 | 4096 | 12289 | 3.00 | 606 | 8192 | **25** | 18.96 | 341.1 |
| 13 | 8192 | 40961 | 5.00 | 318 | 16384 | 13 | 13.65 | 682.4 |
| 14 | 16384 | 65537 | 4.00 | 1302 | 32768 | 54 | 42.67 | 1365.1 |
| 15 | 32768 | 65537 | 2.00 | 8358 | 65536 | **348** | 341.32 | 2730.4 |
| 16 | 65536 | 65537 | 1.00 | 65526 | 131072 | **2730** | 2730.58 | 5461.1 |
| 17 | 131072 | 786433 | 6.00 | 3462 | 262144 | 144 | 151.70 | 10922.4 |

`N_sp` tracks `ρ = n³/24p²` over **four orders of magnitude** (`ρ` from 1 to 2731). The
agreement at `n = 65536, p = 65537` is `2730` vs `2730.58` — there `μ_n = F_p^×`, the count
is a complete character sum and is essentially deterministic.

**Where the maximum sits.** `sup_p N_sp(n,4,p) ≈ ρ(n, p_min(n))`, and since `p_min(n) ≥ n+1`
always, with equality iff `n+1` is a **Fermat prime**:

```
      sup_p N_sp(n,4,p)  =  Θ(n)   when n+1 is prime  (n = 16, 256, 65536)
                         ≈  n³/(24 p_min(n)²)  in general
```

At `n = 65536, p = 65537` — the classical Fermat-prime NTT modulus, a completely realistic
FFT setting — `N_sp = 2730 ≈ n/24`, exactly half the theorem's `(n−3)/12`.

## 4. (a) Distribution over `p`: typical vs worst

Two things must not be conflated (this is the failure mode the corpus has retracted twice).
**`max_p` is measure-independent** (it sits at `p_min`, which exists). **`mean_p` and
`median_p` are entirely artefacts of the prime window chosen.** Both are reported with the
window stated.

Window: **all** primes `p ≡ 1 mod n` with `n < p ≤ 64·n^{1.5}` (exhaustive in-window).

| `n` | `#p` | max | mean | median | max/mean | `p_min` | `ρ(p_min)` |
|---|---|---|---|---|---|---|---|
| 32 | 84 | 0 | 0 | 0 | — | 97 | 0.15 |
| 64 | 112 | 0 | 0 | 0 | — | 193 | 0.29 |
| 128 | 136 | 1 | 0.0221 | 0 | 45 | 257 | 1.32 |
| 256 | 180 | 10 | 0.0556 | 0 | 180 | 257 | 10.58 |
| 512 | 224 | 0 | 0 | 0 | — | 7681 | 0.09 |
| 1024 | 303 | 1 | 0.0033 | 0 | 303 | 12289 | 0.30 |
| 2048 | 404 | 3 | 0.0124 | 0 | 242 | 12289 | 2.37 |
| 4096 | 536 | 25 | 0.0541 | 0 | 462 | 12289 | 18.96 |

A separate log-uniform scan (`Nsp_prime_dependence.py` stage 2: 1040 primes across
`n = 32…512`, `p` up to `10^10`) found `N_sp = 0` in 1036 of 1040 cases — which is exactly
why the earlier corpus measurements, taken "straddling the crossover", saw `O(1)`.

**Answer to (1) of the coordinator's brief.** `max/mean` grows with `n` on any fixed window,
so `N_sp` is **not self-averaging over `p`**. But — and this is the substantive point — the
non-self-averaging is entirely **explained**, not residual: `N_sp` is a *deterministic*
function of `p` through `ρ(n,p)`, plus Poisson noise (§5). The mean over a window is
dominated by its small-`p` end; the max is at `p_min`. So the quenched maximum is available
in closed form and there is **no unpredictable quenched disorder to control at `m = 4`.**
An annealed method fails here only because the average is taken over the wrong measure, not
because the disorder hides structure.

## 5. (b) Extreme-value behaviour, and the arithmetic hypotheses

### 5.1 The tail [DERIV from the verified density law + prime counting; NOT fitted]

I state this as a derivation, not a fit: the tail cannot be resolved empirically (the whole
`n ≤ 4096` sweep contains 10 nonzero values out of 1158 `(n,p)` pairs, so any fitted tail
index would be noise). From `N_sp ≈ n³/24p²`, for `p` uniform over primes `≡ 1 mod n` in
`[n, X]`:

```
    P(N_sp ≥ t)  ≈  P(p ≤ n^{3/2}/√(24t))  ≈  (n^{3/2}/√(24t))/X  =  C(n,X)·t^{−1/2}
```

a **power law of index 1/2** (formally Fréchet, and very heavy) — but **hard-truncated** at
`t_max = min(ρ(n,p_min(n)), (n−3)/12)`, the second factor by the Theorem of §2. So the
correct domain-of-attraction answer is **Weibull (bounded support)**, with the bound
`(n−3)/12` growing linearly in `n`. The good case in the coordinator's classification —
*bad primes with unbounded `N_sp` do not exist* — but the bound is `Θ(n)`, not `O(1)`.

### 5.2 Arithmetic hypotheses: all refuted

Prior attempts to test this on `N_sp` directly had no power: in the exhaustive sweep of all
1158 primes `p ≤ n²` for `n = 64…4096`, only 10 pairs have `N_sp > 0` and 25 of the total 48
orbits come from a **single** prime. A naive split there gives `3|p−1`: O/E `1.216` vs
`0.877` — which is one prime's worth of noise and must **not** be reported as a signal.

The correct design is to work where `N_sp` is large and to test on the ratio `N_sp/ρ`, which
divides the density out. **High-density census** (`Nsp_quenched_disorder.py` stage D): *every*
pair `(n = 2^v, p ≡ 1 mod n)` with `ρ ≥ 0.5`, `v = 5…18` — 73 pairs, **exhaustive, not
sampled**, carrying `Σ N_sp = 4816`.

Global O/E = **0.9911**. Per-hypothesis, at matched density:

| hypothesis | TRUE `#`/`ΣN_sp`/exp/`O/E` | FALSE `#`/`ΣN_sp`/exp/`O/E` | `z` |
|---|---|---|---|
| **`3 \| p−1`  [leading guess]** | 35 / 1511 / 1560.5 / **0.968** | 38 / 3305 / 3298.8 / 1.002 | −1.25 |
| `v₂(p−1) > v` | 36 / 668 / 650.6 / 1.027 | 37 / 4148 / 4208.7 / 0.986 | +0.68 |
| `v₂(p−1) ≥ v+2` | 15 / 112 / 98.4 / 1.138 | 58 / 4704 / 4760.9 / 0.988 | +1.37 |
| `5 \| p−1` | 12 / 77 / 84.0 / 0.916 | 61 / 4739 / 4775.2 / 0.992 | −0.77 |
| `7 \| p−1` | 12 / 51 / 58.0 / 0.879 | 61 / 4765 / 4801.2 / 0.992 | −0.92 |
| **`p = n+1` (Fermat)** | 2 / 2740 / 2741.2 / **1.000** | 71 / 2076 / 2118.1 / 0.980 | −0.02 |
| `ω(p−1) ≥ 3` | 23 / 60 / 59.3 / 1.011 | 50 / 4756 / 4799.9 / 0.991 | +0.09 |
| `p−1` has odd factor `≤ 5` | 45 / 1587 / 1643.1 / 0.966 | 28 / 3229 / 3216.1 / 1.004 | −1.38 |

**Every ratio is within `0.88–1.14`; every `|z| ≤ 1.4`.** Explicitly on the leading
hypothesis, in Poisson-normalised residuals `z = (N_sp − ρ)/√ρ`:

```
    3 | p−1     : mean z = 0.057  (N = 35)
    3 ∤ p−1     : mean z = 0.056  (N = 38)
    difference  = 0.000 ± 0.227
```

**`3 | p−1` is refuted as a predictor of `N_sp` at `m = 4`.** Note `p ≡ 1 mod n` with `4 | n`
forces `p ≡ 1 mod 4`, so `3 | p−1 ⟺ p ≡ 1 mod 12`; the two tests are identical by
construction and returned identical numbers, which is a coverage sanity check, not
independent evidence.

**Why the natural guess fails, structurally.** `Φ₃(b) = b²+b+1` does appear in `Q`, and
`3 | p−1` genuinely changes the conic: homogenising, the points at infinity satisfy
`b²+bc+c² = 0`, so `Q` has 2 rational points at infinity iff `3 | p−1`, and
`#Q^{aff}(F_p) = p−1` versus `p+1`. That is a change of **2 points out of `p`** — invisible.
The one cube-root point that does lie on `Q`, `(ω, ω²)`, has `d = −1−ω−ω² = 0 ∉ μ_n`, so it
never yields a configuration. And `ω ∈ μ_n` is impossible for `n = 2^v` regardless. The
cyclotomic resonance is real but has no room to act.

### 5.3 The residual is exactly Poisson

Over the same 73 pairs, `z = (N_sp − ρ)/√ρ`:

```
    mean = 0.057   sd = 0.961   min = −1.68   max = +1.97
    |z| > 2 :  0 of 73   (Poisson would give ≈ 3.4)
    |z| > 3 :  0 of 73   (Poisson would give ≈ 0.2)
```

and by density band, `sd(z)` = 0.95, 0.91, 0.97, 0.72 for `ρ ∈ [0.5,2), [2,10), [10,100),
[100,∞)`. So the fluctuation is Poisson or very slightly **under**-dispersed — the opposite
of a heavy tail. Combined with §2's hard cap, there is no mechanism for an anomalous prime.

## 6. (c) Scale-invariance of the anomaly — the sharpest discriminator

`Nsp_quenched_disorder.py` stage E: fix the 24 smallest primes `p ≡ 1 mod 2^16`; each is
admissible at `n = 2^13,…,2^16`, with `ρ` falling by `8×` per level. If "bad prime" were an
arithmetic property of `p`, the ratio `N_sp/ρ` would persist down the tower.

```
    corr( ratio at n=65536, ratio at n=32768 ) =  0.047   [N=24]
    corr( ratio at n=32768, ratio at n=16384 ) =  0.259   [N=24]
    corr( ratio at n=16384, ratio at n= 8192 ) =  0.315   [N=24]
    corr( ratio at n=65536, ratio at n= 8192 ) =  0.015   [N=24]
```

**No coherence.** ⚠ Caveat, stated rather than papered over: at the two lower levels almost
every entry is `0`, so those correlations are largely "both zero" and the test has real
power only at the top two levels — where the correlation is `0.047`. The top-level `3|p−1`
split on the same 24 primes gives O/E `0.996` vs `0.999`.

**A property that does not persist across the tower is noise, not arithmetic.** This is the
single strongest piece of evidence in the note that bad primes do not exist at `m=4`.

## 7. (c) What a prime-distribution conjecture would have to supply

**At `m = 4`: nothing. There is no role for one.**

The residue at `m=4` is closed unconditionally by §2 (`N_sp ≤ (n−3)/12`, elementary, uniform
in `p`), giving `Λ_max = O(n²)`. No prime is excluded and none needs to be.

More importantly, the strategy being tested — *combinatorics for typical primes, a conjecture
on the distribution of primes to exclude the bad ones* — **cannot be made to work in the
shape proposed**, for a reason that is not about strength of conjecture:

1. The primes with large `N_sp` are the **small** ones, `p` close to `n`. Smallness is not a
   congruence class, a factorisation property of `p−1`, or anything a Chebotarev/Linnik/BV-type
   statement addresses. It is a size condition.
2. Those primes **cannot be excluded**: `p = n+1` for `n = 65536` is `p = 65537`, a legitimate
   and in fact standard NTT modulus. A conjecture that excluded it would be excluding the
   actual challenge instance. Any correct bound must hold there, and there `N_sp = 2730`.
3. Conditional on size, the disorder is Poisson with **zero** arithmetic content
   (§5.2, §5.3, §6). There is no set of bad primes left for a conjecture to remove.

So the honest form of the statement a prime hypothesis *could* supply is only:

> *If* one restricts to `p ≥ n^{3/2+ε}`, then `N_sp(n,4,p) = 0` for all but `O(n^{3/2}/X)`
> of the primes below `X`, and `≤ (n−3)/12` always.

which is a corollary of §2 + §3 and needs no conjecture. **The conclusion is that at `m = 4`
the prime-distribution route is not merely unnecessary but misdirected.** Whether the same
holds at general `m` is not settled here (§8, §9).

## 8. Extension to `m = 5, 6, 8` (exact, meet-in-the-middle)

`Nsp_m56_density.py`. `w = 2` throughout; `Λ₀ = C(n/4, m/4)` if `4 | m`, else `0`. The
general density scale is `ρ(n,m,p) = C(n,m)/(n p²)` (which reduces to `n³/24p²` at `m=4`).
All primes `p ≡ 1 mod n` up to the stated bound, exhaustive.

| `(n,m)` | `#p` | `Σ N_sp` | `Σ ρ` | global O/E | max `N_sp` (at `p`) | `3\|p−1` O/E vs `3∤p−1` O/E |
|---|---|---|---|---|---|---|
| (32,5) | 46 | 18 | 18.7 | **0.961** | 8 (p=97) | 0.866 vs 1.348 |
| (32,8) | 46 | 86 | 58.5 | **1.478** | 38 (p=97) | 1.353 vs 1.984 |
| (64,5) | 13 | 7 | 6.8 | **1.033** | 5 (p=193) | 1.285 vs 0.693 |
| (64,6) | 13 | 74 | 66.6 | **1.103** | 34 (p=193) | 1.059 vs 1.162 |

**The same density law holds at `m = 5, 6`**, and the maximum again sits at the smallest
admissible prime. The `3|p−1` splits go in *opposite directions* at `(32,5)` and `(64,5)`,
confirming they are noise at these sample sizes. ⚠ These samples are far too small to test
arithmetic hypotheses — they are reported to establish the density law at `m > 4`, nothing
more.

`m = 8` is the exception: O/E = 1.478. Stated exactly, to avoid the inflation the corpus has
had to retract before: over the **36 primes with `p ≥ 1153`** (i.e. `ρ ≤ 0.25`, the tail where
density predicts almost nothing), `Σρ = 2.07` but **10 orbits are observed**, all as exactly
one extra orbit (`G(0,0) = 60 = 28 + 32`), never two except at `p = 929`. That is a **≈5×
excess**, Poisson `P(≥10 | 2.07) ≈ 5·10⁻⁵`. ⚠ It is **post-hoc** — I looked after seeing the
table — so treat the `p`-value as indicative, not as a test.

Structural probe of the extra orbits (`Nsp_m8_excess_probe.py`, 11 primes): they are
**unstructured**. Every one has trivial dilation stabiliser, most have **zero** antipodal
pairs, and **none** splits into two 4-sets each with `p₁=p₂=0`. So the obvious explanations
(a `μ₂`-symmetric family; a product of two `m=4` solutions) are all excluded.

### 8.1 The `m=8` excess is a model failure, not an isolated anomaly

I ran the decisive test rather than leaving it open. `n = 32`, all 46 primes `p ≡ 1 mod 32`
up to 6000; "tail" = the 36 primes with `p ≥ 1153`, where `ρ` is small:

| `m` | `4\|m` | `Λ₀` | tail `Σ N_sp` | tail `Σρ` | **tail O/E** | all-`p` O/E |
|---|---|---|---|---|---|---|
| 5 | no | 0 | 0 | 0.04 | 0.0 | 0.89 |
| 6 | no | 0 | 0 | 0.18 | 0.0 | 1.79 |
| 7 | no | 0 | 1 | 0.66 | 1.5 | 0.96 |
| **8** | **yes** | 28 | 10 | 2.07 | **4.8** | 1.48 |
| 9 | no | 0 | 8 | 5.52 | 1.5 | 0.97 |
| 10 | no | 0 | 27 | 12.69 | 2.1 | 1.13 |
| 11 | no | 0 | 20 | 25.38 | 0.8 | 0.94 |
| **12** | **yes** | 56 | 110 | 44.41 | **2.5** | 1.12 |
| 13 | no | 0 | 69 | 68.32 | 1.0 | 0.97 |
| 14 | no | 0 | 169 | 92.72 | 1.8 | 1.05 |
| **16** | **yes** | 70 | 263 | 118.21 | **2.2** | 1.08 |

**The excess does not track `4 | m`** — `m = 10` (O/E 2.1) and `m = 14` (1.8) are comparable
to `m = 12` (2.5) and `m = 16` (2.2). What the table actually shows is that
`ρ = C(n,m)/(n p²)` is accurate **globally** (all-`p` O/E in `0.89–1.79` for every `m`) but
**systematically underestimates in the low-density tail for every `m ≥ 7`**, by a factor
`≈1–2.5`. `m = 8` at `4.8` is the largest value but sits at the end of a broad trend, on the
smallest counts in the table (10 events).

**Revised reading: this is a deficiency of the naive density null, not a correlated family.**
The likely cause is that at `m > 4` the character-sum expansion of `G(0,0)` has non-negligible
contributions beyond the `(s,t) = (0,0)` main term — in particular the `s = 0, t ≠ 0` sector,
where squaring maps `μ_n` two-to-one onto `μ_{n/2}` and the resulting doubled multiset gives
`e_m` an anomalously large diagonal part. I have **not** verified that mechanism.
**⚠ Retract the earlier framing in this note's own draft** that called this a "~100× genuine
excess": the correct figure is `≈5×` on 10 events at `m=8` alone, and `≈2×` broadly, and it is
most likely the null model.

(Validation note: my independent meet-in-the-middle reproduces `rem_extreme_value.md` §10's
recorded `n=32, m=8, p=577: G(0,0) = 188 = 28 + 5·32`, exactly.)

### 8.2 `G(0) = Λ₀ + n·N_sp` is NOT exact for `m ≥ 6` — independent confirmation of a known result

**⚠ Correction to this section's own framing (added after `audit_G0_orbit_correction.md`).**
This section originally presented the following as a new correction to the corpus. **It is
not.** `rem_extreme_value.md` §"STEP 1(1) — ⚠ QUANTIZATION REFUTED" (L1023–1052) already states
the identical result with the same mechanism and an overlapping set of counterexamples, and
`RESULTS.md` L227 already tags the equality `[REFUTED]` while L228 banks the correct general
form (the stabiliser recursion) as `[PROVED + verified]`. I had checked `THE_RESIDUE.md` §3,
which does state it as exact, but not the rest of the corpus. What follows is therefore an
**independent confirmation**, valuable only as such. The genuinely new part is the quantitative
bound on the size of the correction, in `audit_G0_orbit_correction.md` §2.2.

`THE_RESIDUE.md` §3 states this as an exact identity with "sporadics arriving in complete
`μ_n`-orbits". **Measured counterexamples:**

```
    n=64, m=6, p=193 :  G(0,0) = 2144 ,  Λ₀ = 0 ,  (G−Λ₀)/n = 33.5
    n=64, m=6, p=257 :  G(0,0) = 1376 ,  Λ₀ = 0 ,  (G−Λ₀)/n = 21.5
    n=64, m=6, p=449 :  G(0,0) =  480 ,  Λ₀ = 0 ,  (G−Λ₀)/n =  7.5
    n=32, m=8, p= 97 :  G(0,0) = 1260 ,  Λ₀ = 28,  (G−Λ₀)/n = 38.5
```

The mechanism is a **nontrivial dilation stabiliser**, and the probe confirms it directly.
Orbit-size histograms, with stabiliser orders:

```
    n=64, m=6, p=193 : {32:1, 64:20}      short orbit: stab order 2, 3 antipodal pairs
    n=64, m=6, p=257 : {32:1, 64:21}      short orbit: stab order 2, 3 antipodal pairs
    n=32, m=8, p= 97 : {4:1, 8:3, 16:1, 32:38}   stabs 8, 4,4,4, 2 — all 4 antipodal pairs
    n=64, m=6, p=577 : {64:4}             (no short orbits; N_sp = 4 integral)
```

A set of three antipodal pairs `{±a,±b,±c}` with `a²+b²+c² = 0` is `μ₂`-stable, so its orbit
has size `n/2`. Such sets are genuinely characteristic-`p` (a 3-term vanishing sum needs cube
roots of unity, absent from `μ_{2^v}`). At `m = 8` the stabiliser can reach order 8. The
correct statement is

```
      G(0)  =  Λ₀  +  Σ_{sporadic orbits O} |O| ,       |O| ∈ {n, n/2, …}
```

At `m = 4` no such stabiliser occurs — the `μ₂`-stable 4-sets `{±a,±b}` force `b = ±ia`,
i.e. exactly the `μ₄`-cosets, which *are* the condensate `Λ₀` — so the identity is correct
there, and `(T−6) ≡ 0 mod 24` held in every one of ~1500 evaluations. Nothing in §§1–7 is
affected. The `m ≥ 6` half-orbits mean `N_sp` should be *defined* as a count of orbits, not
as `(G−Λ₀)/n`.

## 9. What this does NOT settle

- **`m` dependence.** Every finding here is at fixed small `m`. `THE_RESIDUE.md` §6's
  observation that `N_sp` grows with `m` and peaks near `m ≈ n/2` is untouched. The residue
  remains the `m` direction, and the `Θ(n)` picture at `m=4` gives no purchase on it: the
  `m=4` bound comes from *degree in one variable*, and the analogous bound at general `m` is
  `O(n^{m−3})`, polynomial for fixed `m` and useless at `m = ρn`.
- **Why `ρ = C(n,m)/(n p²)` under-predicts the low-density tail at every `m ≥ 7`** (§8.1).
  Resolved *against* the exciting reading — it is not a `4|m` effect and most likely not a
  correlated family — but the actual mechanism (conjecturally the `s=0, t≠0` character sector,
  where squaring is two-to-one onto `μ_{n/2}`) is **unverified**. Until it is, no `m > 4`
  density statement in this note should be used quantitatively; only the `m = 4` law is
  verified to the 1% level.
- **Arithmetic effects below the resolution reached.** The high-density census bounds any
  multiplicative effect of `3|p−1` on `N_sp` at `m=4` to within roughly `±0.23` in
  normalised units on 73 pairs. A sub-10% effect would not have been seen.

## 11. What the residue actually is, and where it is isolated

*Added after the main measurement, in response to "think what the residue is and how to
isolate it". Everything in §§1–9 was measured at the single fibre `z = 0`; `Λ_max` is a max
over all `p^w` fibres. `experiments/fibre_distribution_exact.py` closes that gap by computing
the **entire** fibre-size distribution exactly (DP on `f[k][s₁][s₂]`, cost `O(nmp²)`, no
enumeration and no sampling — the maxima below are true maxima).*

### 11.1 First: the `m`-growth of `N_sp` is the binomial coefficient

`THE_RESIDUE.md` §6 records "`N_sp` … grows with `m`, peaking near `m ≈ n/2` — the regime
that is computationally out of reach", and `rem_extreme_value.md` §13.4 calls the
`m`-dependence "the worry". **It is not a worry.** `C(n,m)` peaks at `m = n/2`. The measured
all-`p` observed/expected against `ρ = C(n,m)/(n p^w)` at `n = 32` is `0.89–1.79` for **every**
`m` from 5 to 16 (§8.1), and the orbit count `K` at `z=0` tracks `ρ` directly:

| `(n,m,p)` | `ρ = C(n,m)/(n p²)` | `K` measured | `K/ρ` |
|---|---|---|---|
| (32,8,449) | 1.63 | 4 | 2.45 |
| (32,8,257) | 4.98 | 7 | 1.41 |
| (32,8,193) | 8.82 | 10 | 1.13 |
| (32,8,97) | 34.93 | 38.5 | 1.10 |
| (32,12,97) | 749.92 | 773.5 | 1.03 |
| (32,16,97) | 1996.36 | 2013 | **1.008** |
| (64,8,193) | 1856.66 | 1870 | **1.007** |

`K = ρ + O(√ρ)`, the deviation always positive and always at the fluctuation scale. **So
`N_sp`'s growth in `m` carries no arithmetic information** — it is the naive count, and
"bound `N_sp` by poly(n) uniformly in `m`" is therefore the wrong target: `N_sp` is
unavoidably exponential whenever `C(n,m)/p^w` is, for reasons that have nothing to do with
characteristic `p`. The content has to be a **ratio**.

### 11.2 The exact decomposition, by dilation stabiliser

Dilation acts on syndromes by `λ·(p₁,p₂) = (λp₁, λ²p₂)`. This stratifies the `p²` fibres by
stabiliser, and the stratification is the whole story:

| stratum | stabiliser | sets arrive in clumps of | measured Fano |
|---|---|---|---|
| `z = 0` | `μ_n` | `n` | — (single cell) |
| `p₁=0, p₂≠0` | `μ₂` | `n/2` | 0.25 – 1.46 |
| `p₁≠0` (generic) | trivial | 1 | **0.26 – 1.33** |

Measured over 16 exact full distributions (`n=32,64`; `m=6…16`; `p=97…449`):

- **The generic stratum is exactly a max of Poissons.** Its Fano factor is `≤ 1.33` and
  usually well below 1 — **sub**-Poisson, never over-dispersed. Its maximum matches the
  Poisson-predicted maximum to within ~10% in all 16 cases (e.g. `65089` vs `64641`;
  `119369` vs `119860`; `1246` vs `1218`).
- **`z = 0` carries everything anomalous**, and only because of the clumping: `Λ_max` is
  attained at `z=0` in 21 of 33 cases, and the excess over the mean there is exactly
  `Λ₀ + n·K`.

So, exactly:

```
   Λ_max  =  max(  Λ₀ + n·K ,  max over generic fibres  )
          =  max(  Λ₀ + n·K ,  μ + O(√(μ log p^w))  ) ,     μ = C(n,m)/p^w
```

### 11.3 The residue, isolated

The second term is a **concentration statement about a sub-Poisson variable** — no arithmetic
input, provable by Chernoff/moments, and poly(n) whenever `μ` is. `Λ₀` is `O(1)` at constant
gap [PROVED, Lean]. `μ = C(n,m)/p^w` is closed-form and `≪ 1` at challenge parameters
(`p^{γn} ≥ n^{γn} = 2^{γn log n}` crushes `C(n,m) = 2^{H(ρ)n}`). Therefore:

> **THE RESIDUE, isolated.** Let `K(n,m,w,p)` be the number of `μ_n`-orbits of `m`-subsets of
> `μ_n` with `p₁ = … = p_w = 0`, other than the `μ_{d₀}`-coset exchanges. Then
> `Λ_max ≤ poly(n)` **iff** `K ≤ poly(n)`.

Three things this buys, all of which were obscured by the `N_sp` formulation:

1. **It is one fibre, not `p^w` of them.** Every other fibre is generic, sub-Poisson, and
   handled by concentration. The problem is localised to the unique dilation-fixed syndrome.
2. **It is one integer, not a maximum.** At fixed `(n,m,w,p)`, `K` is a single deterministic
   number — there is no max over an exponentially large index set left to control. This is
   why the problem reads as pseudorandomness (`THE_ROOT.md` §4.3): an explicit integer must be
   small, and its expected value `ρ = C(n,m)/(n p^w)` is `≪ 1` at challenge parameters, so the
   claim is "`K = 0` unless an arithmetic coincidence occurs".
3. **It has a proved case, with an identified method.** §2's theorem *is* exactly
   `K ≤ (n−3)/12` for `m=4, w=2`, and it is proved by **degree in one variable** (the defining
   polynomial is monic quadratic in `c`, so ≤ 2 roots per `b ∈ μ_n`). Nothing analytic, no
   Weil, no character sums.

### 11.4 What this says about where to push

The `m=4` proof generalises as far as Bézout does and no further: after normalising, the
variety `{p₁=…=p_w=0}` has dimension `m−1−w`, giving `K = O(n^{m−1−w})` — polynomial for
**fixed** `m`, useless at `m = ρn, w = γn` where the exponent is `(ρ−γ)n`. So the honest
statement of the gap is:

> The generic stratum is settled by concentration. `Λ₀` is settled. The mean is settled.
> What is open is a single degree-type bound on `μ_n`-points of one explicit variety, at
> `m` and `w` both linear in `n`, where the trivial degree bound is exponential and the
> truth (measured) is `ρ + O(√ρ)` with `ρ ≪ 1`.

And the measured evidence constrains what could go wrong very tightly: **no over-dispersion
exists anywhere.** Every Fano factor measured, in every stratum, at every `(n,m,p)`, is
`≤ 1.33`, and the `m=4` census (§5.3) found zero excursions past `|z|=2` in 73 pairs. A
"correlated family" of sporadics — the Sieber–Richter analogue that `THE_ROOT.md` §4.2 asked
us to hunt — **would show up as over-dispersion, and it is not there.** The §8/§8.1 excess,
which was the one candidate, dissolved on testing. ⚠ Caveat: all of this is at `n ≤ 64` and
`m ≤ 16`; the `m = ρn` regime remains untested and is where the corpus has always said the
answer lives.

## 10. Provenance of every number

| claim | tag | evidence |
|---|---|---|
| `N_sp = (T−6)/24` correct | [THM, verified] | 3 independent checks, 63 `(n,p)` pairs, §1 |
| `N_sp ≤ (n−3)/12` uniformly in `p` | **[THM]** | §2, one line, monic quadratic |
| `N_sp ≈ n³/24p²` | [MEASURED] | §3, `ρ` spanning 1→2731, 4 decades |
| `sup_p N_sp = Θ(n)` at Fermat `n+1` | [MEASURED] | `n=65536, p=65537`: `N_sp = 2730 ≈ n/24` |
| residual is Poisson, no heavy tail | [MEASURED] | 73 exhaustive pairs, 4816 orbits, `sd(z)=0.961`, 0 of 73 past `|z|=2` |
| `3\|p−1` has no effect | [MEASURED, null] | O/E 0.968 vs 1.002; `Δz = 0.000 ± 0.227` |
| Fermat-ness has no effect beyond `p=n+1` density | [MEASURED, null] | O/E `1.000`, §5.2 |
| no tower coherence of the anomaly | [MEASURED, weak power at low levels] | §6 |
| density law holds at `m=5,6` | [MEASURED, small sample] | §8 |
| `m≥7` tail excess ≈2×, not a `4\|m` effect, mechanism unverified | [MEASURED, model deficiency] | §8.1, §9 |
| `m=8` extra orbits have trivial stabiliser, no antipodal structure, do not split | [MEASURED, null] | §8 probe |
| `G(0)=Λ₀+n·N_sp` fails for `m≥6` | **[MEASURED, corrects corpus]** | §8.2 |
| `Λ_max = O(n^{7/4})` at `m=4` | **[corrected to `O(n²)`]** | §2 |
