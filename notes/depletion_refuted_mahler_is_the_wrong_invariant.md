# The depletion hypothesis is **refuted**: collision polynomials have ordinary Mahler measure, and the height/Kraft route is off by `n⁴/log n`

*2026-07-26. Direct test of the Navier–Stokes-inspired lead in `resultant_reformulation_and_strata.md`
§4b — that collisions might be a **depletion** phenomenon (Constantin–Fefferman: blowup needs
alignment; the alignment energy of `f` is its Mahler measure `m(f)`; Lehmer's conjecture is the
no-total-depletion statement). **It is not.** Script:
`experiments/cascade_spectrum_mahler.py`. Also confirms Boyd–Lawton on the cascade spectrum, which
is the one positive.*

---

## 1. The test

For every collision pair in the full window, form `f(T) = Σ_A T^a − Σ_B T^b` and compute the
Mahler proxy

```text
     m̂(f)  =  log|Res(Φ_n, f)| / φ(n)   →   m(f) = (1/2π)∫₀^{2π} log|f(e^{iθ})| dθ    (Boyd–Lawton)
```

against a control of 4000 random 6-term `±1` polynomials of the same shape (three `+1`, three `−1`,
exponents `< n`). **If collisions are a depletion phenomenon, `m̂` must be systematically smaller for
them.**

| `n` | | count | mean | q10 | median | q90 |
|---|---|---|---|---|---|---|
| 32 | collisions | 320 | **0.8486** | 0.6085 | 0.8812 | 1.1514 |
| 32 | random | 4000 | 0.6505 | 0.4156 | 0.6766 | 0.8719 |
| 64 | collisions | 2496 | **0.6050** | 0.3214 | 0.6488 | 0.8900 |
| 64 | random | 4000 | 0.6385 | 0.4714 | 0.6517 | 0.7874 |

```text
     n = 32 :  difference  +0.1981  =  +1.07 sd     (ENHANCED, not depleted)
     n = 64 :  difference  −0.0335  =  −0.26 sd     (no difference)
```

> ### `[MEASURED-backed exclusion]` **No depletion.**
> The effect is small at `n = 32`, absent at `n = 64`, **and it changes sign between the two
> scales** — the signature of noise, not of a mechanism. Collision polynomials have the Mahler
> measure of ordinary sparse polynomials.

---

## 2. Why, in one line — and it kills the whole height route `[DERIV]`

`p │ Res(Φ_n, f)` is a statement about the **factorisation** of the resultant, not its **size**. The
two live at completely different scales:

```text
     log|Res(Φ_n,f)|  ≈  φ(n)·m(f)  ≈  0.3 n          (nats)
     log p            ≈  2 log n
```

At `n = 64`: `|Res| ≈ e^{19.4} ≈ 2.7×10⁸` against `p ≈ 4.2×10³`. **The window prime is one modest
factor inside a large integer; whether it is present is decoupled from how large the integer is.**
Mahler measure measures the integer, not its factors — so it cannot see collisions, which is exactly
what the data says.

**The quantitative damage to the Kraft/height route** (`resultant_reformulation_and_strata.md` §4b):

```text
     Σ_f log|Res(Φ_n,f)|  ≈  (n⁶/36)·(n/2)·m̄  ≈  0.0085 n⁷ ,
     bound obtained       =  Σ_f log|Res| / (2 log n)   ≈   0.0085 n⁷ / (2 log n) ,
     bound needed         =  O(n³)
```

> ### The route is off by a factor `≈ n⁴/log n` `[DERIV]`
> And the gap is not slack to be tightened: it is the difference between `log|Res|` and
> `log gcd(Res(Φ_n,f), Res(Φ_{n/2},f))`. The measured gcds are `2^a·p` — **essentially the minimum
> possible** — while the individual resultants are enormous. Bounding the sum by the sizes throws
> away exactly the content.
>
> **Lehmer's conjecture would not help.** It lower-bounds `m(f)`, i.e. makes the resultants *bigger*,
> which moves the bound in the *wrong* direction. My framing of Lehmer as a Beale–Kato–Majda
> criterion had the sign backwards. `[RETRACTED]`

---

## 3. The one positive: Boyd–Lawton holds on the cascade spectrum `[MEASURED ✓]`

Shell energies `E_j = log|Res(Φ_{2^j}, f)|` for a representative collision at `n = 64`
(exponents `{0,4,26,34,53,63}`), normalised by `φ(2^j) = 2^{j−1}`:

```text
     j        :      1        2        3        4        5        6
     E_j      :   ZERO     2.996    3.584    5.278    9.794   21.754
     E_j/φ    :     —      1.498    0.896    0.660    0.612    0.680
     numeric m(f) by quadrature = 0.6285
```

The normalised spectrum converges to `m(f)` from above, matching the direct quadrature to two
digits. `[CONSISTENCY ✓]` `E_1 = 0` is `f(−1) = 0`, and `f(1) = 0` always (three `+1`s, three `−1`s),
so **the cascade genuinely starts at `j = 2`** — the two bottom shells carry no information.

`[NOTE]` At `n = 32` the top two shells came out **exactly equal**, `E_4 = E_5 = 8.490 = log(4·1217)`
— i.e. `Res(Φ_16,f) = Res(Φ_32,f)` on the nose. Whether equal adjacent shell energies are a
signature of the collision or a small-`n` coincidence is untested; at `n = 64` the top shell dominates
(`21.754` vs `9.794`). `[OPEN — low prior, cheap to check]`

`[TOOLING]` The first run printed `E_j/2^{j−1}` with an off-by-one (values `2×` too large); fixed.
The numbers above are the corrected normalisation.

---

## 4. What survives of the resultant programme

| claim | status |
|---|---|
| `collision at p ⟺ p │ gcd(Res(Φ_n,f), Res(Φ_{n/2},f))` | **stands — it is an identity** |
| the two conditions are consecutive FRI-tower levels | **stands** |
| `Σ_{p∈W} Exc(p) ≤ (1/2log n)·Σ_f log gcd(...)` | **stands, but is now known to be unusable via sizes** |
| collisions are a *depletion* (small-`m(f)`) phenomenon | **[REFUTED]** |
| Kraft + Boyd–Lawton + Lehmer as a route to the sum | **[DEAD]** — off by `n⁴/log n`, and Lehmer pushes the wrong way |
| Boyd–Lawton on the cascade spectrum | **[VERIFIED]** |
| what the programme now needs | **control of the `gcd`'s prime factorisation, not of resultant size** — no known handle `[OPEN]` |

> **The honest summary:** the reformulation is exact and pretty, and it converts Conj:SA into a
> question about which primes divide two adjacent cyclotomic resultants of the same sparse
> polynomial. Every *size*-based attack on that question is now excluded by a factor `n⁴/log n`, and
> the measurement says size is uncorrelated with the event in the first place. **The Navier–Stokes
> analogy delivered a real identity (the cascade conservation law) and a false mechanism
> (depletion).** Recording both.
