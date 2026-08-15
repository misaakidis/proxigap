# THE PRIZE — ROUND 88: the conditioned second moment is R87, and the law's real validity threshold
**2026-08-16.** Executing the cross-science brainstorm's items 1 and 3: import the random-CSP
weighted second moment (the one technique P-M1 leaves open), and take sphere packing's warning
seriously by trying to *falsify* R87. Script `experiments/prize_round88_second_moment_20260816.py`.

> **A. THE NAIVE SECOND MOMENT FAILS, EXACTLY AS THE k-SAT ANALOGY PREDICTED.** The free bound
> `M ≤ √E`, `E := Σ_λ|c_λ|² = #{(S,S') : p_r(S)=p_r(S')}`, overshoots the truth by **3.9–4.5× at
> `q=1` and 19–30× at `q=2`** — and at prize scale by `≈ 2^{41}`.
>
> **B. AND THE FAILURE IS *ENTIRELY* THE CLUSTERING.** At large `p`, `E` equals the same-`d` pair
> count `Σ_z C(n/2,z)2^z C(n/2−z,(s−z)/2)²` **exactly** — ratio `1.0000`. (At `p=257`, inside the
> exceptional regime, that ratio drops to `0.15`.) The variance is carried by pairs sharing a
> ternary vector, and by nothing else.
>
> **C. SO THE CONDITIONED SECOND MOMENT *IS* R87.** Conditioning on `d` leaves exactly the
> level-1 problem, which is R87's recursion. **P-M1's route (i) is already taken**, and no further
> leverage is available from moments. Everything now rests on the ternary criterion.
>
> **D. FALSIFICATION: 24 further divisible cases at primes `100×` the threshold — 0
> counterexamples.** But see §3: my first run produced **six**, all at primes far below the
> criterion's own threshold. They are the exceptional-prime phenomenon R85 predicted, i.e. they
> *confirm* the theory. I nearly reported them as refutations.
>
> **E. AND THE REAL VALIDITY THRESHOLD IS NOT `3^{n/2}/p`.** It is the **weighted background**
> `(C(n,s) − crystal)/p`. Measured: the excess tracks that prediction to **3–9%** while it is
> large, then **drops discontinuously to exactly 0**. At `n=32` the law already holds at every
> prime tested, down to `3^{16}/p ≈ 10³`.

---

## 1. The second moment, measured

`M ≤ √E` is free. What it delivers:

| `n` | `s` | `q` | `p` | `C(n,s)` | true `M` | `E` | `√E` | **`√E/M`** | same-`d` pairs | same-`d`/`E` |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 6 | 1 | 65537 | 8,008 | 56 | 48,048 | 219.2 | **3.91** | 48,048 | **1.0000** |
| 16 | 8 | 1 | 65537 | 12,870 | 70 | 97,444 | 312.2 | **4.46** | 97,444 | **1.0000** |
| 16 | 10 | 1 | 65537 | 8,008 | 56 | 48,048 | 219.2 | **3.91** | 48,048 | **1.0000** |
| 16 | 8 | 2 | 65537 | 12,870 | 6 | 13,716 | 117.1 | **19.52** | — | — |
| 16 | 6 | 2 | 65537 | 8,008 | 3 | 8,344 | 91.3 | **30.45** | — | — |
| 16 | 8 | 1 | **257** | 12,870 | 70 | 657,572 | 810.9 | 11.58 | 97,444 | **0.1482** |

Two readings:

1. **The overshoot grows with `q`** — 4× at `q=1`, 20–30× at `q=2`. At the prize's `(s_res, r, q) =
   (256, 130, 1)` the same computation gives `√E ≈ 2^{165}` against a true max of `2^{124.15}`: a
   factor `2^{41}`. **The free second moment is not close.**
2. **`same-d/E = 1.0000` at `p = 65537`.** So

> **`E = Σ_z C(n/2,z)·2^z·C(n/2−z,(s−z)/2)²` exactly**, whenever `L_p` has no nonzero vector with
> entries in `{−2,…,2}`.

That is an exact identity, and it says the entire variance is the clustering — the k-SAT diagnosis
verbatim. The `p=257` row, where the ratio falls to `0.15`, is the same statement seen from inside
the exceptional regime.

## 2. Why conditioning gives nothing new

The random-CSP repair is to condition on the statistic carrying the correlation. Here that
statistic is `d(S)`, and conditioning on it leaves: a subset `T ⊆ μ_{n/2}` with `|T| = (s−z)/2`,
carrying the surviving `⌊q/2⌋` conditions. **That is R87's recursion, verbatim.**

> So the weighted second moment does not extend R87 — **it re-derives it.** The good news is that
> P-M1's route (i) ("exploit that witness constraints are dependent in a helpful direction") is
> therefore *already executed*, with the dependency identified (the crystal) and its contribution
> in closed form. The bad news is that the moment method is now exhausted in both directions:
> P-M1 closed the unweighted version, and this round closes the weighted one.

**Everything the programme has now rests on one statement: the ternary criterion.**

## 3. The falsification attempt, and a correction I owe

Following the brainstorm's §2 caution — *in dimensions 10, 11 and 13 the best known sphere
packings are not lattices, so crystal-optimality can fail* — I widened R87's search to larger `q`
(up to 7), larger `n` (32, 64) and more `s`.

**The first run reported six counterexamples**, e.g. `n=32, s=6, q=1, p=193`: max `4,880` against
a crystal of `560`, and `n=64, s=4, q=2, p=193` with `argmax = (7,11) ≠ 0`. Every one of them was
run at a prime **far below the criterion's own threshold** — at `n=32, p=193` the expected number
of nonzero ternary vectors in `L_p` is `3^{16}/193 = 2.2×10^5`. **The test was outside its regime
and proved nothing; the "counterexamples" are the exceptional-prime phenomenon R85 predicted, so
they confirm the theory rather than refute it.** Recorded because I had them on screen as
refutations before checking the regime.

Rerun at primes `100×` the threshold: **24 divisible cases, 0 counterexamples**, `argmax = 0`
throughout. Added to R87's 31, the law now has **no exception at any parameter where it is
claimed to apply.**

## 4. The real validity threshold

Sweeping `p` across the threshold (each row exhaustive):

| `n` | `s` | `q` | `p` | `3^{n/2}/p` | max class | crystal | max/crystal |
|---|---|---|---|---|---|---|---|
| 16 | 8 | 1 | 17 | 385.9 | 758 | 70 | 10.83 |
| 16 | 8 | 1 | 97 | 67.6 | 198 | 70 | 2.83 |
| 16 | 8 | 1 | **673** | **9.75** | **70** | 70 | **1.0000** |
| 16 | 8 | 1 | 6,577 … 6.5M | ≤ 1 | 70 | 70 | 1.0000 |
| 32 | 4 | 1 | **43,201** | **996** | **120** | 120 | **1.0000** |
| 32 | 6 | 1 | **43,201** | **996** | **560** | 560 | **1.0000** |

> **`3^{n/2}/p` is the wrong statistic.** At `n=32` the law holds at every prime tested, including
> where the ternary count exceeds `10³`. The right statistic is the **weighted background**
> `(C(n,s) − crystal)/p`, because a ternary vector with `z` nonzeros contributes only
> `C(n/2−z,(s−z)/2)`, not 1:
>
> | `n=16, s=8` | `p=17` | `p=97` | `p=673` |
> |---|---|---|---|
> | predicted excess `(C(n,s)−cry)/p` | 752.9 | 132.0 | 19.0 |
> | **measured excess** | **688** | **128** | **0** |
> | ratio | 0.91 | 0.97 | — |
>
> **The excess tracks the background to 3–9% while it is large, then falls discontinuously to
> exactly zero** — the same sharp transition R81/R84 measured in the gap map, and the same
> "exceptional primes only" structure R84 §3 found.

**At the prize** (`s_res = 256`, `r = 130`, `p ≈ 2^{255}`): the weighted background is
`(C(256,130) − C(128,65))/p = 2^{−3.37}`, and the rung needs an excess of `2^{126.8}`. So the
deviation required is `2^{130.2}` — R83 §4's number, now on the statistic that actually governs the
transition rather than on the conservative ternary count.

## 5. Fences

§1's overshoot factors are measured at `n=16` only; the prize-scale `2^{41}` is the same formula
evaluated, not a measurement. §1's exact identity for `E` holds under the `{−2..2}` no-short-vector
condition, which is *stronger* than the ternary criterion and is itself only measured. §2's claim
that the conditioned second moment "is" R87 is a structural observation, not a theorem that no
other conditioning could work — a different statistic might do better, and I have not searched for
one. §3's rerun uses `n ≤ 64`, `s ≤ 6`, `q ≤ 6`: still small. §4's "discontinuous drop to zero" is
observed at three primes at one `(n,s,q)`; the transition point between `p=97` and `p=673` is **not
localised**. The prize extrapolation in §4 crosses four doublings of `n` and 240 bits of `p`.
**Nothing here is a safety proof, and the moment method is now closed in both its weighted and
unweighted forms. The prize is not proved.**
