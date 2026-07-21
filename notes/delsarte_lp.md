# The spectrum-constrained Delsarte LP: a polynomial bound STRICTLY BEYOND the Johnson radius

*2026-07-21. Follow-up to the barrier of `rem_extreme_value.md` §22 (combinatorics using only the
minimum distance is capped at Johnson, because GV coincides there exactly). The escape: our distance
SPECTRUM is not arbitrary. Code: `experiments/delsarte_lp.py`. All LP values computed with a validated
Johnson-scheme Delsarte LP; all fibre spectra exact by full enumeration.*

---

## 0. Verdict

- **YES, the spectrum-constrained LP beats Johnson.** At `γ ≈ 1/8` — *strictly* beyond the Johnson
  threshold `γ > 1/4`, where Plotkin is **vacuous** and the unconstrained LP gives `10^{10}`–`10^{13}` —
  restricting the spectrum to multiples of `d₀` gives
  ```
             Λ_max  ≤  2n − 2        EXACTLY, for n = 16, 32, 64, 128, 256, 512.
  ```
  A **linear**, hence polynomial, bound where combinatorics previously gave nothing.

- **The controlling parameter is `r` = number of allowed distance classes** `= min(m,n−m)/d₀ ≈ 1/(4γ)…1/(2γ)`:

  | `r` | `γ` | LP bound | status |
  |---|---|---|---|
  | 1 | `≈1/4` | **2** | `O(1)` |
  | 2 | `≈1/8` | **2n − 2** | **polynomial — the advance** |
  | 4 | `≈1/16` | 1763 / 2.67e5 / 6.68e7 at `n=32/64/128` | **growth UNRESOLVED** |
  | 8 | `≈1/32` | worse still | unresolved |

  So the poly region is extended from `γ > 1/4` (Johnson) to `γ ≳ 1/8` — **a factor of 2 in `γ`**.
  Beyond that I cannot resolve it (§4.3).

- **The LP is TIGHT.** Greedy constructions of spectrum-restricted codes *achieve* the LP value
  exactly (30, 2, 4, 8, 16 in five cases). So `2n−2` is the true maximum of a code with this spectrum,
  and **no better spectrum-only argument exists**. In particular the spectrum route can give `poly(n)`
  but **can never give `O(1)`** (the truth at `n=16` is `Λ₀ = 6`, versus the tight spectrum bound 30).

- **The sporadic budget is extremely forgiving (Job 3).** Allowing forbidden mass `eps`,
  `LP(eps) ≈ (2n−2)(1 + 0.47·eps)` — **exactly linear, never vacuous**. So the bound stays `poly(n)`
  provided `eps = poly(n)`. **This is a far weaker requirement than the sharp sporadic count that
  §§10–16 of `rem_extreme_value.md` were stuck on.** And the measured `eps` for extremal fibres in
  the arithmetic regime is **exactly 0**.

---

## 1. The LP, and its validation

Johnson scheme `J(n,m)`: relation `R_i` is `|X \ Y| = i` (Hamming distance `2i`), `i = 0..D`,
`D = min(m, n−m)`.
```
   valency        v_i  = C(m,i)·C(n−m,i)
   multiplicity   μ_k  = C(n,k) − C(n,k−1)
   eigenvalues    P_i(k) = Σ_j (−1)^j C(k,j) C(m−k, i−j) C(n−m−k, i−j)      (Eberlein)
   dual           Q_k(i) = μ_k · P_i(k) / v_i
   LP:  max Σ_i a_i   s.t.  a_0 = 1,  0 ≤ a_i ≤ v_i,  a_i = 0 off the allowed set,
                            Σ_i a_i Q_k(i) ≥ 0   for k = 1..D.
```
(`a_i ≤ v_i` is valid — a fixed codeword has at most `v_i` neighbours in relation `i` — and is needed
to stop spurious unboundedness.)

**Validation.** The sandwich `greedy ≤ A(n,2t,m) ≤ LP` and `LP ≤ Plotkin` (Delsarte is at least as
strong as Plotkin) must both hold. Checked on 13 parameter sets — **all pass**:

| n | m | t | greedy lb | LP (`i≥t`) | Plotkin | ok |
|---|---|---|---|---|---|---|
| 16 | 8 | 3 | 66 | 150.000 | vacuous | ✓ |
| 16 | 8 | 5 | 4 | 5.000 | **5.000** | ✓ |
| 16 | 8 | 8 | 2 | 2.000 | **2.000** | ✓ |
| 10 | 5 | 3 | 6 | 6.000 | **6.000** | ✓ |
| 12 | 4 | 4 | 3 | 3.000 | **3.000** | ✓ |
| 20 | 10 | 4 | 65 | 244.432 | vacuous | ✓ |
| … 7 more … | | | | | | ✓ |

Note `LP = Plotkin` exactly wherever Plotkin applies — confirming §22's finding that Plotkin is sharp
in the Johnson region, and that **all the gain must come from the spectrum restriction**.

---

## 2. JOB 1 — the measured spectrum

Exact: enumerate all `C(n,m)` subsets, group by `(e_1..e_w)`, tabulate `i = |M \ M'|` over all pairs
within each fibre. `d₀` = least power of 2 exceeding `w`.

| n | p | m | w | `d₀` | pairs | on multiples of `d₀` | **OFF** | spectrum (`*` = off-multiple) |
|---|---|---|---|---|---|---|---|---|
| 16 | **257** | 8 | 3 | 4 | 423 | **100.0 %** | 0 % | `4:420  8:3` |
| 16 | **257** | 6 | 3 | 4 | 168 | **100.0 %** | 0 % | `4:168` |
| 16 | **257** | 10 | 2 | 4 | 664 | 92.8 % | 7.2 % | `4:616  6:48*` |
| 16 | **257** | 8 | 2 | 4 | 1831 | 84.3 % | 15.7 % | `4:1540  6:288*  8:3` |
| 16 | 97 | 8 | 2 | 4 | 11927 | 36.4 % | 63.6 % | `3:4032* 4:4340 5:3360* 6:144* 7:48* 8:3` |
| 16 | 17 | 8 | 2 | 4 | 280575 | 37.3 % | 62.7 % | `3:88704* 4:104580 5:67200* …` |

**The premise is confirmed — but only in the arithmetic regime.** When `A = C(n,m)/p^w ≪ 1` (large
`p`) the spectrum concentrates on multiples of `d₀` (84–100 %). When `A ≫ 1` (small `p`) the fibre is
full of annealed collisions with arbitrary distances and the off-multiple mass is the *majority*
(63–70 %). Since the challenge lives at `A ≪ 1`, this is the favourable case — **but the restriction
is not unconditional and must not be stated as such.**

**Refinement (worth recording).** At large `p` every observed `i` is **even** — `{4,6,8}`, `{4,6}`,
`{4,8}` — never odd, whereas at `p = 17, 97` odd `i` appear freely. The "even but not `≡ 0 mod d₀`"
part is exactly the `μ_2`-stabiliser (antipodal-pair) content identified in `rem_extreme_value.md`
Step 1(1). So the true char-`p` spectrum is supported on multiples of **2**, with most mass on
multiples of `d₀`.

**Measured `eps` (inner-distribution mass on forbidden classes) for the LARGEST fibre:**

| n | p | m | w | `L` | inner distribution `a_i` | **`eps`** |
|---|---|---|---|---|---|---|
| 16 | 257 | 8 | 2 | 6 | `4:4.000  8:1.000` | **0.0000** |
| 16 | 193 | 8 | 2 | 6 | `4:4.000  8:1.000` | **0.0000** |
| 16 | 257 | 8 | 3 | 6 | `4:4.000  8:1.000` | **0.0000** |
| 16 | 257 | 10 | 2 | 4 | `4:2.500  6:0.500*` | 0.5000 |
| 16 | 97 | 8 | 2 | 8 | `3:1.500* 4:2.500 5:2.250* 6:0.750*` | 4.5000 |
| 16 | 17 | 8 | 2 | 54 | `3:14.222* 4:23.556 5:14.222* 8:1.000` | 28.4444 |

**The extremal fibre in the arithmetic regime has `eps = 0` exactly** — its inner distribution
`{4: 4, 8: 1}` is a pure coset-exchange code (it is the `z=0` fibre, the `μ_4`-coset family).

---

## 3. JOB 2 — the LP beats Johnson

`n = 64, m = 32` (`μ = 1/2`, Johnson threshold `γ > 1/4`, i.e. `w ≥ 15`):

| w | `d₀` | `γ` | region | Plotkin | LP `[i ≥ w+1]` | **LP `[i ∈ d₀ℤ]`** | allowed |
|---|---|---|---|---|---|---|---|
| 4 | 8 | 0.078 | beyond | vacuous | 2.57e+10 | **2.67e+05** | {8,16,24,32} |
| 7 | 8 | 0.125 | beyond | vacuous | 4.34e+09 | **2.67e+05** | {8,16,24,32} |
| 8 | 16 | 0.141 | beyond | vacuous | 3.89e+08 | **126** | {16,32} |
| 10 | 16 | 0.172 | beyond | vacuous | 2.72e+06 | **126** | {16,32} |
| 12 | 16 | 0.203 | beyond | vacuous | 2.09e+04 | **126** | {16,32} |
| 14 | 16 | 0.234 | beyond | vacuous | 460.4 | **126** | {16,32} |
| 16 | 32 | 0.266 | IN | 17.00 | 17.00 | **2** | {32} |
| 24 | 32 | 0.391 | IN | 2.78 | 2.778 | **2** | {32} |

At `w = 8` (`γ = 0.141`, well beyond Johnson): Plotkin vacuous, unconstrained LP `3.9e8`,
**constrained LP `126`**. The gain is `10^6`.

### 3.1 The headline: `2n − 2`, strictly beyond Johnson

Taking `w = n/8` (so `d₀ = n/4`, `γ ≈ 1/8`, strictly beyond the `1/4` threshold):

| n | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|
| Plotkin | vacuous | vacuous | vacuous | vacuous | vacuous | vacuous |
| **LP `[i ∈ d₀ℤ]`** | **30** | **62** | **126** | **254** | **510** | **1022** |
| `2n − 2` | 30 | 62 | 126 | 254 | 510 | 1022 |

**Exact match at every `n`.** This is the advance: a linear bound in a region where every
distance-only argument is provably vacuous.

### 3.2 The LP is tight — so this is the *best possible* spectrum-only bound

Greedy construction of codes whose spectrum lies in `d₀ℤ` (not merely `d ≥ 2(w+1)`):

| n | m | `d₀` | **greedy construction** | **LP bound** | `Λ₀ = C(n/d₀, m/d₀)` |
|---|---|---|---|---|---|
| 16 | 8 | 4 | **30** | **30** | 6 |
| 16 | 8 | 8 | **2** | **2** | 2 |
| 12 | 6 | 4 | **4** | **4** | — |
| 14 | 7 | 4 | **8** | **8** | — |
| 16 | 10 | 4 | **16** | **16** | — |

Construction meets bound in **5 of 5**. Two consequences:
1. `2n−2` is not an artefact — it is the **true maximum** of a spectrum-restricted constant-weight code.
2. **A second barrier.** Since the bound is attained, no argument using only the spectrum can do
   better than `2n−2`. The truth at `n=16` is `Λ₀ = 6`, versus 30. **The spectrum route yields
   `poly(n)` and provably cannot yield `O(1)`.**

---

## 4. JOB 3 — the sporadic budget

Relax: allow total inner-distribution mass `≤ eps` on forbidden classes (`i ≥ 2`, off `d₀ℤ`).

| `eps` | n=32 | n=64 | n=128 | n=256 | ratio to `2n−2` at n=256 |
|---|---|---|---|---|---|
| 0 | 62 | 126 | 254 | 510 | 1.00 |
| 0.01 | 62.18 | 126.49 | 255.12 | 512.39 | 1.005 |
| 0.1 | 63.79 | 130.85 | 265.18 | 533.94 | 1.05 |
| 1 | 79.89 | 174.54 | 365.8 | 749.41 | 1.47 |
| 4 | 133.6 | 320.2 | 701.2 | 1467.6 | 2.88 |
| 16 | — | — | — | 4341 | 8.51 |
| 256 | — | — | — | 6.18e4 | 121.2 |
| 65536 | — | — | — | 1.53e7 | 3.0e4 |

**The degradation is exactly linear: `LP(eps) ≈ (2n−2)·(1 + 0.47·eps)`, and it NEVER goes vacuous.**
Hence
```
        eps = poly(n)   ⟹   Λ_max ≤ poly(n).
```
**This is the most useful thing in this note.** The `N_sp` residue of `rem_extreme_value.md` §15 asked
for a `poly(n)` bound on the sporadic count; here the LP asks only for a `poly(n)` bound on the
sporadic *inner-distribution mass* — and tolerates it with only a linear loss. Measured `eps` for the
extremal fibre in the arithmetic regime is **0** (§2).

---

## 5. JOB 4 — proved vs assumed

```
   PROVED (Delsarte, given the spectrum):  a constant-weight code in J(n,m) whose nonzero
        distance classes lie in d0*Z has size <= 2n-2 when r = min(m,n-m)/d0 = 2.
        Tight (construction attains it).

   PROVED (char 0, this corpus):  collisions in a fibre are mu_{d0}-coset exchanges,
        so |M \ M'| is a multiple of d0.  => spectrum restriction holds EXACTLY in char 0.

   ASSUMED (char p):  the sporadic pairs contribute inner-distribution mass eps = poly(n).
        MEASURED: eps = 0 for extremal fibres at A << 1 (n=16); eps = 4.5, 28.4 when A >> 1.

   THEREFORE, conditional on eps = poly(n):
        Lambda_max  <=  (2n-2)(1 + O(eps))  =  poly(n)     at gamma ~ 1/8,
        a region where Plotkin/Johnson is vacuous and no distance-only argument can work.
```

**The conditionality is real and must travel with the statement.** This is not an unconditional
theorem; it is a reduction of the max-fibre bound at `γ ≈ 1/8` to a `poly(n)` bound on sporadic
spectral mass — which is strictly weaker than anything previously required.

---

## 6. Coverage and caveats — plainly

- **The `r=4` case (`γ ≈ 1/16`) is UNRESOLVED.** LP values `1763, 2.67e5, 6.68e7` at `n=32,64,128`;
  `log₂(LP)` differences per doubling are `7.24, 7.97`. A fixed polynomial `n^c` would give a
  *constant* difference `c`; the observed increase is slight and **two differences cannot
  distinguish `n^8` from super-polynomial**. `n=256` fails numerically even with exact rational row
  normalisation (the LP becomes degenerate). **This is the single most important open computation:
  if `r=4` is polynomial, the region extends to `γ ≈ 1/16` and plausibly further.** I do not claim
  it is super-polynomial.
- The `2n−2` law is verified for `n ≤ 512`; `n = 1024` overflows float64 in the Eberlein evaluation.
- **Spectra and `eps` are measured at `n = 16` only** (full enumeration is `C(n,m)`), across
  `p ∈ {17, 97, 193, 257}` and `w ∈ {2,3,4}`. The `eps = 0` observation rests on three fibres.
  It should not be extrapolated without a larger measurement.
- The spectrum restriction is stated for multiples of `d₀`; §2 shows the honest char-`p` support is
  multiples of **2**, with the gap between "multiple of 2" and "multiple of `d₀`" being exactly the
  sporadic mass `eps`. The LP was run with the `d₀` restriction, so its validity depends on that gap
  being budgeted — which is what §4 does.
- I did **not** verify that the greedy spectrum-restricted constructions are realisable as *fibres*;
  they are abstract codes. That is the point (they establish tightness of the spectrum-only bound),
  but it means the true `Λ_max` may be far below `2n−2` — indeed `Λ₀ = 6` vs `30` at `n=16`.
- LP values are floating point via HiGHS; the `r=2` results are exact integers `2n−2` and reproduce
  identically across runs, so I regard those as reliable. The `r≥4` values are not.

---

# §7 — JOB 2 FIRST: the `n^{r−1}` law is REFUTED; the LP caps at `r ≤ 2`

*2026-07-21. Reporting the law question first, as instructed, because it resolves negatively and
that bounds the whole route.*

## 7.1 Certified bounds — method

Floating-point primal values were unreliable past `n = 128`. Two fixes, both now in
`experiments/delsarte_dual.py`:

1. **Certified dual.** Any feasible dual `y` gives a rigorous bound `1 + Σ_k μ_k y_k` — no reliance on
   solver convergence. The dual has only `r = |A|` constraints, so an optimal basic solution has `≤ r`
   nonzeros: identify that support numerically, then solve the `r × r` system and **verify feasibility
   in exact `Fraction` arithmetic**. The reported numbers are therefore *proofs*, not solver output.
2. **Per-column scaling.** The real bug: `Q_k(i)` spans ~10 orders of magnitude *across `i`*, so a
   single global (or even per-row) scale drove the rhs to `1e−18`, below HiGHS's feasibility
   tolerance — the solver then returned `y = 0` and a bound of 1. Rescaling `y_k = u_k / max_i|Q_k(i)|`
   puts every matrix entry in `[−1,1]` with rhs `1`. This is what unlocked `n ≥ 64`.

## 7.2 The ladder (all values CERTIFIED, exact rational dual)

| `r` | `n` | certified LP | local degree `Δlog₂LP / Δlog₂n` |
|---|---|---|---|
| 1 | 16 … 1024 | **2** (every `n`) | **0** |
| 2 | 16 | 30 | — |
| 2 | 32 | 62 | 1.047 |
| 2 | 64 | 126 | 1.023 |
| 2 | 128 | 254 | 1.011 |
| 2 | 256 | 510 | 1.006 |
| 2 | 512 | 1022 | 1.003 |
| 2 | 1024 | **2046** | **1.001 → exactly 1** |
| 3 | 48 | 3 338.5 | — |
| 3 | 96 | 86 115 | **4.689** |
| 3 | 192 | 4 707 406 | **5.773** |
| 4 | 32 | 1 763.3 | — |
| 4 | 64 | 267 275 | **7.244** |
| 4 | 128 | 6.602e+07 | **7.948** |

**`r = 2` is now certified as exactly `2n − 2` for `n = 16 … 1024`.** That result is rigorous.

**But the law `LP ~ c_r n^{r−1}` is false.** It predicts local degree `r−1 = 2` at `r=3` and `3` at
`r=4`; the measured degrees are `4.7–5.8` and `7.2–7.9`. Worse, **the local degree INCREASES with `n`**
in both cases — a fixed polynomial `n^c` has *constant* local degree `c`. The second differences of
`log₂ LP` against `log₂ n` are `+1.08` (`r=3`) and `+0.70` (`r=4`), consistent with quasi-polynomial
`n^{Θ(log n)}` growth. For contrast, at `r = 2` the local degree *decreases* to exactly 1.

**Verdict on Job 2: the hypothesis fails. The LP does NOT cover the interior band.** It gives a
polynomial bound only for `r ≤ 2`, i.e. `γ ≳ 1/8`, and there is no `n^{1/(4γ)}` law reproducing the
KKH boundary from the LP side. That consistency check is not available.

## 7.3 JOB 1 — `r = 4` resolved: not polynomial

The question I declined to call last round is now answered as far as the data can: with certified
bounds and a third point, `r=4` has local degree `7.24 → 7.95`, **increasing**. That is inconsistent
with any fixed polynomial over the measured range. Combined with `r=3` showing the same signature
(`4.69 → 5.77`), the pattern is systematic, not noise.

**⚠ Caveats, stated plainly.**
- Three points per `r`, hence **two** slope estimates each. That is enough to reject a *constant*
  local degree but not enough to pin the true growth (`n^{Θ(log n)}` vs `2^{Θ(n^α)}` vs a polynomial
  of very high degree with slow convergence). I claim **"not a fixed polynomial over the range
  tested"**, not a proven super-polynomial lower bound.
- `n = 256+` at `r ≥ 3` still fails: the numeric support identification degenerates. I tried five
  tolerance settings and exact-rational fallbacks.
- Certified dual bounds are upper bounds on the LP optimum. Where the primal was also trustworthy
  they agree (`r=4, n=32`: 1763.28 both; `n=64`: 267274.9 both), so the dual is optimal there. At
  `n=128` the certified `6.6019e7` is *below* the numeric primal `6.6833e7`, confirming the primal
  was the inaccurate one and the certified value is the reliable figure.

---

# §8 — JOB 3: the `eps` distribution, widened (and a correction)

Measured over **all** fibres, not just extrema, in the challenge regime:

| n | p | m | w | `A` | `Λ_max` | mean `eps` | median | max | `frac(eps=0)` | **`eps` of extremal fibre** |
|---|---|---|---|---|---|---|---|---|---|---|
| 64 | 1153 | 4 | 2 | 0.478 | 16 | 0.284 | 0.000 | 2.00 | 69.7 % | **0.00** |
| 64 | 769 | 4 | 2 | 1.074 | 16 | 0.257 | 0.000 | 2.00 | 71.2 % | **0.00** |
| 64 | 449 | 4 | 2 | 3.152 | 16 | 0.516 | 0.500 | 2.86 | 41.9 % | **0.00** |
| 32 | 1153 | 6 | 2 | 0.682 | 11 | 0.795 | 1.000 | 4.57 | 32.3 % | 4.00 |
| 32 | 1217 | 6 | 2 | 0.612 | 14 | 1.200 | 1.000 | 7.71 | 9.8 % | **7.71** |
| 32 | 1409 | 6 | 2 | 0.457 | 11 | 0.951 | 1.000 | 4.00 | 14.3 % | 4.00 |
| 32 | 193 | 6 | 3 | 0.126 | 7 | 0.808 | 1.000 | 3.00 | 0 / 1.43 | 0.00 / 1.43 |
| 32 | 257 | 6 | 3 | 0.053 | 8 | 0.819 | 1.000 | 2.00 | 19.8 % | 1.25 |

**⚠ CORRECTION to §2.** The `eps = 0` seen at `n = 16` was **not** general — it was an artefact of
`d₀ | m` there (`m=8`, `d₀=4`), where the extremal fibre is the pure `μ₄`-coset family. When
`d₀ ∤ m` (`m=6`, `Λ₀ = 0`) the extremal fibre is *itself* sporadic and `eps` is `1.25 – 7.71`.

**Honest reading:** `eps` is `O(1)` across everything measured (`0 … 7.71`), comfortably inside the
LP's tolerance — `eps = 8` costs only a factor `≈ 4.8` by §4's linear law, still `poly(n)`. But it is
**not** identically zero, and `frac(eps = 0)` varies from 9.8 % to 71 %. No trend in `n` is
established (two values of `n`).

> **⚠ CORRECTION (2026-07-21) — the range `0 … 7.71` is a `p_min` sampling artefact, and it
> excludes this note's own data.** §2's table already records `eps = 28.4444` at
> `(n,p) = (16,17)`, and `17 = p_min(16)`. The §8 survey above uses
> `p ∈ {193,257,449,769,1153,1217,1409}`, which for `n=32` (`p_min=97`) and `n=64` (`p_min=193`)
> never samples `p_min`. Exhaustive re-measurement at `n=16` over **all** primes `p ≡ 1 mod 16`
> up to 1201 (132 cells): **every** cell exceeding `7.71` is at `p = 17 = p_min`
> (`m=8`: `29.55`; `m=6`: `21.50`; `m=10`: `21.50`).
>
> **Correct statement:** `eps` is `O(1)` for `p ≳ 5·p_min`; at `p_min` it is a constant *fraction*
> of `Λ_max − 1` (measured `0.54–0.69`) and grows with `Λ_max`. Measured
> `corr(eps, Λ_max−1) = 0.959`.
>
> This is the same failure mode catalogued in `audit_G0_orbit_correction.md` §6 — the sixth
> instance. See `eps_polynomial_attack.md` §2. **And see §8.1 below: the caveat there is not a
> warning about one strategy but half of an equivalence — `eps = poly(n) ⟺ Λ_max = poly(n)`, so
> this hypothesis is not weaker than the residue.**

## 8.1 What a proof of `eps = poly(n)` would require — and a circularity warning

`eps` is the per-codeword count of *sporadic pairs*: `eps = (#ordered pairs at off-`d₀` distance)/L`.

- **It is weaker than bounding `N_sp`.** `N_sp` counts sporadic orbits (absolute); `eps` is a *ratio*
  of sporadic pairs to codewords. A fibre could have many sporadic elements yet small `eps` if most
  *pairs* within it are coset exchanges.
- **But it is not independent of the goal.** Trivially `eps ≤ L − 1 ≤ Λ_max − 1`. So
  `Λ_max = poly(n)` ⟹ `eps = poly(n)`, and substituting the trivial bound into
  `Λ_max ≤ (2n−2)(1 + 0.47·eps)` gives `Λ_max ≤ (2n−2)(1 + 0.47(Λ_max−1))`, which is **vacuous**.
  **The LP cannot bootstrap its own hypothesis.** An independent argument for `eps = poly(n)` is
  required, and §4's forgiving tolerance does not remove that need.
- I have **not** examined the corpus's syndrome-norm invariant or window-vanishing results and cannot
  say whether either yields `eps = poly(n)`. That check is outstanding and I decline to guess.

---

# §9 — Revised verdict on the LP route

```
   r = 1   (gamma ~ 1/4)  : LP = 2         CERTIFIED, all n <= 1024.        O(1).
   r = 2   (gamma ~ 1/8)  : LP = 2n - 2    CERTIFIED, all n <= 1024.        POLYNOMIAL.
                            Strictly beyond the Johnson radius, where Plotkin is vacuous.
                            TIGHT (greedy constructions attain it) => best possible
                            spectrum-only bound; cannot give O(1).
   r >= 3  (gamma <~ 1/12): local degree INCREASES with n (4.7->5.8 and 7.2->7.9).
                            Not a fixed polynomial over the tested range.  The LP route
                            appears to STOP here.
```

**So the LP buys exactly one octave in `γ`: from `γ > 1/4` (Johnson) to `γ ≳ 1/8`.** It does not
reach the interior band, and the hoped-for `n^{1/(4γ)}` law connecting to the KKH boundary does not
exist. Within that octave the result is real, certified, and conditional only on `eps = poly(n)` —
but §8.1 shows that condition is not free.

**Coverage for §§7–9.** All `r ≤ 2` values are exact rational certified duals, `n ≤ 1024`.
`r = 3, 4` rest on three certified points each; `n ≥ 256` is beyond the numerics. The `eps` survey
covers `n ∈ {32, 64}`, `m ∈ {4, 6}`, `w ∈ {2, 3}`, eight `(n,p,m,w)` combinations, full enumeration.
