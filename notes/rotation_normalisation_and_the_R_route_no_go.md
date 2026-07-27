# Rotation normalisation puts `Σ_z C(h,2)` at `n = 1024` within 6 seconds — and the exact moments of `R` close the `R`-route with a number

*2026-07-26. Two results and one no-go, all on the `T₂` lane. §1 is a tool: an exact evaluator of the
Conj:SA quantity at `O(n³)` time and `O(n)` memory, validated against direct census. §2 computes the
moments of the other agent's `R(z)` exactly and finds it is Poisson to second order unconditionally.
§3 uses §2 to close the `R`-route — the direction both of us were pushing — with a quantitative
obstruction rather than a hunch. Script: `experiments/rotation_normalized_h3.py`.*

---

## 1. Lemma 6 and the evaluator `[THM + VALIDATED]`

> ### `[LEMMA 6 — rotation normalisation]`
> `μ_n` acts on 3-multisets by `A ↦ wA`. This carries the fibre over `(e₁,e₂)` **bijectively** onto
> the fibre over `(we₁, w²e₂)`, so **`h` is constant on rotation orbits**, and every fibre with
> `h ⩾ 2` is rotation-equivalent to one containing a multiset that contains `1`.

So scanning only the `n(n+1)/2` normalised multisets `{1, u_b, u_c}` sees everything. Combined with
the value trichotomy — `h(z) = #{values of φ_z that split over μ_n}`, computable in `O(n)` for one
`z` — this replaces the `O(M) = O(n³)`-with-`O(n³)`-memory census by an `O(n³)`-time,
**`O(n)`-memory** scan.

**It returns the exact global quantity, not just a predicate.** A colliding pair `{A,B}` is disjoint
(disjointness lemma), so exactly `d_A + d_B` of the `n` rotations put a `1` into `A ∪ B`, where `d`
counts *distinct* elements. Weighting each sighting by `n/(d_A+d_B)` recovers

```text
      Σ_{z ∈ F_p²} C(h(z),2)          — the Conj:SA quantity itself, exactly.
```

| validation vs direct census | primes | result |
|---|---|---|
| `n = 24, 48, 96` (`3∣n`, `h_max = 8, 16, 32`, incl. the fully-stabilised `(0,0)`) | all tried | **exact** |
| `n = 64` | all tried | **exact** |
| `n = 256, p = 65537` vs the banked `7680` | — | **exact** |

**Cost.** The `n = 512` histogram that took the other agent 90 minutes takes **0.7 s**. `n = 1024`
takes 6 s; `n = 2048` is reachable.

`[THREE BUGS, ALL FROM DEGENERATE MULTISETS]` `{x,x,y}` has a *double* root, so its value has only
**two** distinct preimages. (a) Counting distinct rather than multiplicity-weighted preimages made
such multisets invisible — `n = 256` returned `5504` against the banked `7680`. (b) The detection
threshold is therefore `R ⩾ 6`, **not** `R ⩾ 9`. (c) At a syndrome with nontrivial rotation
stabiliser — `e₁ = 0` (stabiliser `{±1}`), or `(0,0)` (stabiliser all of `μ_n`) — only pairs with a
member containing `1` are sightings of the normalisation; without that restriction `n = 48` returned
`1008` against the true `168`. All three were caught by the direct-census cross-check, which is the
argument for always writing the slow version first.

---

## 2. The exact moments of `R` `[THM + VERIFIED]`

Let `R(z) = #{x ∈ μ_n : φ_z(x) ∈ μ_n}`, the other agent's L1 quantity, with `3h(z) ⩽ R(z)`. Sum over
**all** `z ∈ F_p²`, not just syndromes. For `x ≠ 0` the map `z ↦ φ_z(x)` is a surjective affine map
`F_p² → F_p`; for `x ≠ y` the map `z ↦ (φ_z(x), φ_z(y))` is a **bijection** `F_p² → F_p²`, its linear
part having determinant `xy(y−x) ≠ 0`. Hence, with no error term and no hypothesis:

> ```text
>      Σ_z R(z)    =  n²p                                                    [EXACT]
>      Σ_z R(z)²   =  n²p  +  n³(n−1)                                        [EXACT]
>      Σ_z R(z)³   =  n²p  +  3n³(n−1)  +  Σ_{x,y,w distinct} |Π_{xyw} ∩ μ_n³|
> ```

`Π_{xyw}` is the affine **plane** that is the image of `z ↦ (φ_z(x),φ_z(y),φ_z(w))`, cut out by the
single linear form `(λ,μ,ν) = (yw(w−y), wx(x−w), xy(y−x))` — the cross product of `(x²,y²,w²)` and
`(x,y,w)`. Verified exactly at `n = 8, 16` by brute force over all `p²` syndromes.

**The second identity is a design axiom in disguise.** `Σ_z C(R,2) = (ΣR² − ΣR)/2 = n³(n−1)/2`,
and `n³(n−1)/2 = C(n²,2) − n·C(n,2)` — the number of pairs of points of `μ_n × μ_n` with **distinct
abscissae**. So:

> **Two points of `μ_n × μ_n` with distinct abscissae lie on exactly one curve `y = φ_z(x)`.**
> The incidence structure (points `μ_n × μ_n`, blocks the curves) is a partial linear space in which
> every cross-column pair is covered exactly once — a partial transversal design on `n` groups of
> size `n`. The second moment of `R` carries no arithmetic at all; it is this axiom.

**Consequently `R` is Poisson to second order, unconditionally.** With `λ := n²/p ∈ (1/4,1)` in the
window, `E R = λ` and `E R² = λ + λ²` — *identically*, matching `Poisson(λ)` on the nose. **The first
deviation from Poisson is at the third moment, and it is exactly a weighted 3-term Kronecker count in
`μ_n`.** Measured hard part vs. its random value `n(n−1)(n−2)·n³/p`: `1.018, 1.068` at `n = 8`,
`1.14, 1.13` at `n = 16` — an excess of the expected sign, at two scales only, so **no exponent is
claimed** (see the standing rule about "exactly" at untested scales).

---

## 3. The `R`-route is closed — with a number `[DERIV]`

`3h ⩽ R` plus information about `R` is the natural route, and it is the one Lemmas 1–3 opened.
**It cannot work, and the failure is not marginal.** Suppose `R` were *perfectly* Poisson`(λ)` at
every order — strictly more than anyone can prove. Since `E[R·1_{R⩾k}] = λ·P(X ⩾ k−1)`:

```text
      T₂  ⩽  (1/3) Σ_{z: R⩾6} R(z)  =  (1/3) p²λ·P(X ⩾ 5)  =  (1/3) p n² P(X ⩾ 5) ,
      so   T₂ / M  ≈  2p·P(X ⩾ 5) / n  ≈  0.0073·n        at λ = 1 .
```

> That **exceeds the trivial `T₂ ⩽ M` for `n ≳ 137`**, and it grows. Using the generic threshold `9`
> (legitimate once degenerate members are peeled off separately) only changes the constant:
> `2.04·10⁻⁵·n`, still growing. Conj:SA needs `T₂/M = O(n^{−2/3})`.

**The diagnosis is a mass mismatch, not a slack in an inequality.** `Σ_z R = n²p ≈ n⁴` while
`Σ_z 3h = 3M ≈ n³/2`: genuine multiset mass is a `n/(2p) ≈ 1/(2n)` fraction of `R`'s mass. Passing
from `h` to `R` discards the **splitting** condition — that the third root of `φ_z(T) − v` also lies
in `μ_n` — and that condition is where all the arithmetic lives. Any argument that bounds `h` by `R`
pointwise and then sums inherits the factor `n` **exactly**, whatever is known about `R`.

That is the same factor `n` as in Lemma 2's `Σ C(h,2) ⩽ n⁴/36`, and it explains why sharpening `h ⩽ n/3`
(from `h ⩽ n`) improved the constant and not the exponent. It also matches the clustering no-go from
earlier today: at a genuine syndrome, `≈95 %` of conic points are already full multisets, so the
"rare clustering" the `R`-route wants to exploit is not there to exploit.

`[SCOPE]` This closes `3h ⩽ R` **as a pointwise bound followed by summation**. It does not close
arguments that use `R` *together with* the splitting condition — Corvaja–Zannier's `R ≪ n^{2/3}`
remains the best pointwise input we have, and it is what gives `n^{11/3}`.

---

## 4. The census cannot settle `h_max` at `n = 2^v` — a power analysis `[DERIV + CALIBRATED]`

Both of us have been treating "push the `h_max` census one more octave" as the decisive move. **It is
not**, and the new evaluator is what makes the calculation checkable.

**The right unit is the rotation ORBIT, not the syndrome.** Lemma 6 quantises everything: if one
fibre has `h ⩾ 3` then so do all `n` fibres in its orbit, so

```text
      T₂  ∈  {0} ∪ [3n/2, ∞)          — there is no such thing as a small nonzero tail.
```

A Poisson model applied to individual syndromes therefore cannot be right; applied to **orbits** it
is. With `λ = M/p²`, the number of orbits per prime is `p²/n` and

```text
      #{h ⩾ 2 orbits}/prime  ≈  M²/(2np²)  =  n/72        at the window floor
      #{h ⩾ 3 orbits}/prime  ≈  M³/(6np⁴)  =  1/1296      at the window floor — CONSTANT in n.
```

`[CALIBRATION]` The `h ⩾ 2` prediction is confirmed: at `n = 512` it gives `512/72 = 7.1` orbits per
prime, and the measured `Σ_z C(h,2) = 3584 = 7.0·n`. Prime-by-prime the ratio of measured to
predicted `Σ_z C(h,2)` is `0.98, 0.86, 1.03, 0.77`. **The pair count is exactly what independent
uniform syndromes predict.** (The one outlier on record, ratio `8.24` at `n = 256, p = 65537 = n²+1`,
is the corpus's known hot prime.)

Now integrate the `h ⩾ 3` rate over a full window, weighting by `(n²/p)⁴`:

```text
      E[ #{h ⩾ 3 orbits} per FULL window ]  ≈  n / (3888 · ln p)
              n = 512 : 0.011        n = 1024 : 0.019        n = 2048 : 0.036
```

> ### `[CONSEQUENCE — this changes the plan]`
> A full-window census at `n = 1024` has a **≈2 % chance** of containing a single `h ⩾ 3` event.
> **"`h_max = 2` through `n = 1024`" is therefore not evidence for `h_max = 2`; it is what pure
> randomness predicts, and it would take `n ≈ 10⁵` before a census had even coin-flip power.**
> The measurement I asked the other agent for, and then built the machinery to do myself, is
> *worth having* — it is the exact `Σ_z C(h,2)` at a new scale — but it **cannot** settle `h_max`,
> and neither of us should plan around it.

**The same calculation says where the phenomenon actually lives.** The generic rate at `n = 112` is
`0.0027` events per window, yet `h_max = 3` is *observed* there (`p = 48049`) — about `370×` the
generic rate. Together with `h_max = n/3` at `3∣n` (Theorem D, the Corvaja–Zannier torsion coset),
this says the `h ⩾ 3` phenomenon is **carried by the non-`2^v` families' extra torsion structure**,
not by generic randomness. `n = 2^v` is the family with the *least* of it — which is why its tail is
empty, and why that emptiness is uninformative about the general conjecture.

**And it says Conj:SA is comfortable.** The same model gives `E[T₂] ≈ 3n/1296 = Θ(n)`, against the
`O(n^{7/3})` the tail split needs — a margin of `n^{4/3}`, on top of the free term's `180×`.

---

## 4b. Where the orbit-Poisson law holds, and where it does not `[MEASURED]`

Full windows, every prime, exact. Mean `Σ_z C(h,2)` against the prediction `M²/(2p²)`, binned by
`p/n²` (bins include the zero primes, so this is not conditioned):

| `p/n²` | `n = 128` ratio | `n = 256` ratio |
|---|---|---|
| `[1, 1.5)` | 1.15 | 1.86 |
| `[1.5, 2)` | 2.64 | 1.08 |
| `[2, 3)` | **3.03** | 1.39 |
| `[3, 4)` | 2.75 | **2.79** |

> **The law is accurate at the window floor and underestimates by `2–3×` in the upper window** —
> `Σ_z C(h,2)` decays in `p` distinctly slower than the independence model's `p^{−2}`. This matters
> because Conj:SA is a `sup_p` statement and **the sup is often attained in the upper window**: the
> hot prime at `n = 128` is `p = 33409`, at `p/n² = 2.04`.

`[CAVEAT — and it applies to my own floor samples]` The `n = 1024` (40 primes) and `n = 2048`
(10 primes) runs above sample only `p/n² ⩽ 1.03`, exactly the region where the law is accurate. Their
per-prime ratios (`1.69 … 0.84` and `1.25 … 0.64`) therefore confirm the law **at the floor** and say
nothing about the sup.

`[SELF-CORRECTION — the `n = 512` full window is now in, and it kills a number I published]` I quoted
`sup/mean = 1.48` at `n = 512`. **That was wrong**: I divided the sup by the *floor* Poisson value
`n²/72`, which is the largest value the prediction takes anywhere in the window, not by the window
mean. Full window, 221 primes, 174 nonzero, total `274432 = 0.0020 n³`, mean `1242`, sup `5376` at
`p = 288257`. So `sup/mean = 4.3`, not `1.48`, and my inference "by `n = 512` the sup is
Poisson-consistent" does not follow.

The statistic that *does* trend is the sup over the window of each prime's ratio to **its own**
prediction:

| `n` | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|
| `max_p` (measured / own Poisson) | 28.6 | **65.5** | 52.2 | 25.6 | **11.7** |
| `sup_p Σ_zC(h,2) / n²` | 0.063 | 0.266 | 0.074 | 0.117 | **0.021** |
| `sup / window mean` | 4.6 | 21.4 | 10.0 | 19.2 | 4.3 |
| window total `/n³` | 0.0098 | 0.0095 | 0.0040 | 0.0032 | 0.0020 |

The first row decreases over four octaves and is the honest form of "hot primes are a small-`n`
effect". The third row does **not** trend. I am reporting both rather than the one that flatters the
story, and `n = 1024` is still running.

`[COMPLETED — `n = 1024`, full window, 430 primes]`

| `n` | 32 | 64 | 128 | 256 | 512 | **1024** |
|---|---|---|---|---|---|---|
| `sup_p Σ_z C(h,2)` | 64 | 1088 | 1216 | 7680 | 5376 | **24576** |
| `/n³` | 0.00195 | 0.00415 | 0.00058 | 0.00046 | 0.000040 | **0.000023** |
| `/n²` | 0.063 | 0.266 | 0.074 | 0.117 | 0.021 | **0.023** |
| `max_p` (measured / own Poisson) | 28.6 | 65.5 | 52.2 | 25.6 | 11.7 | **7.3** |
| `sup` / window mean | 4.6 | 21.4 | 10.0 | 19.2 | 4.3 | **5.8** |
| window total `/n³` | 0.0098 | 0.0095 | 0.0040 | 0.0032 | 0.0020 | **0.00169** |
| primes with `h ⩾ 3` | 0 | 0 | 0 | 0 | 0 | **1 of 430** |

Fitted, `sup_p Σ_z C(h,2) ≈ n^{1.50}` over all six scales and `n^{1.25}` over the last four — against
the `n³` Conj:SA allows. **`sup/n³` falls monotonically over five octaves**, so the measured constant is
not merely bounded, it is going to zero in this range.

The `max_p`-ratio row now decreases monotonically from `n = 64` onward — `65.5, 52.2, 25.6, 11.7, 7.3`,
five points across four octaves. That is the strongest form of "the hot-prime excess is a small-`n`
effect" the data supports. `sup`/mean still does not trend (`4.6, 21.4, 10.0, 19.2, 4.3, 5.8`).

`[CAVEAT I am obliged to attach]` I have had five "trends" break exactly one scale past the last one
tested, most recently `h_max = 2` — which broke **in this very window**. A five-point monotone decrease
is evidence, not a law, and `n = 2048` is the scale that would test it.

Window totals: `320, 2496, 8320, 53248` at `n = 32, 64, 128, 256` — successive ratios `7.8, 3.3, 6.4`
against the `≈7.6` predicted by `total ≈ n³/(24 ln p)`. Consistent within the noise of four points.

---

## 5. Status

| item | tag |
|---|---|
| **Lemma 6 (rotation normalisation): `h` constant on `μ_n`-orbits; scan `{1,u_b,u_c}` only** | **[THM]** |
| exact orbit weight `n/(d_A+d_B)` ⟹ exact global `Σ_z C(h,2)`, `O(n³)` time / `O(n)` memory | **[THM + VALIDATED]** |
| validated vs direct census at `n = 24, 48, 64, 96` and vs banked `7680` at `n = 256` | **[MEASURED — exact]** |
| `n = 512`: 90 min → **0.7 s**; `n = 1024`: 6 s; `n = 2048` reachable | **[MEASURED]** |
| `Σ_z R = n²p`, `Σ_z R² = n²p + n³(n−1)` | **[THM + VERIFIED]** |
| equivalently: two points of `μ_n×μ_n` with distinct abscissae lie on **exactly one** curve | **[THM]** — a design axiom, arithmetic-free |
| `R` is `Poisson(n²/p)` **identically** at moments 1 and 2; first deviation at moment 3 | **[THM]** |
| moment 3 `=` weighted 3-term Kronecker count, weights `(yw(w−y), wx(x−w), xy(y−x))` | **[THM]** |
| **`3h ⩽ R` + any `R`-information cannot give Conj:SA: even perfect Poisson gives `T₂/M ≈ 0.0073n`** | **[DERIV — NO-GO]** |
| the loss is the mass mismatch `Σ3h / ΣR ≈ 1/(2n)`, i.e. the discarded splitting condition | **[DERIV]** |
| `T₂ ∈ {0} ∪ [3n/2, ∞)` — Lemma 6 quantises the tail; there is no small nonzero `T₂` | **[THM]** |
| orbit-Poisson: `#{h⩾2 orbits}/prime ≈ n/72` — **measured `7.0·n` vs predicted `7.1·n` at `n=512`** | **[DERIV + CALIBRATED]** |
| `#{h⩾3 orbits}/prime ≈ 1/1296`, **constant in `n`**; per full window `≈ n/(3888 ln p)` | **[DERIV]** |
| **a full-window census at `n=1024` has ≈2 % power; `h_max = 2` there is uninformative** | **[DERIV — changes the plan]** |
| the observed `h_max = 3` at `n = 112` is `≈370×` the generic rate ⟹ carried by torsion structure | **[DERIV]** |
| heuristic `E[T₂] = Θ(n)` against the `O(n^{7/3})` needed — margin `n^{4/3}` | **[DERIV]** |
| `[BUG, silent]` `x(x(x−e₁)+e₂)` overflows int64 once `p³ > 2^63`, i.e. from `n = 1024` up | **[CAUGHT]** — by the integrality assert on the orbit weights, not by inspection |
