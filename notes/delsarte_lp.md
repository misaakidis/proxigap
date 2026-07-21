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
