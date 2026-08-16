# THE PRIZE — ROUND 106: the frequency, the Dirichlet series (which is entire), and where complex analysis actually enters
**2026-08-16.** Asked for the frequency of the exceptional primes, a Dirichlet series, and
complex-analytic technique including analytic continuation. All three are computable at `n = 16`
where R105 closed the set. One is a clean positive, one is a clean negative, and the third is a
verified asymptotic that licenses the extrapolation to the prize.

> **A. THE FREQUENCY.** Heuristic: `p` is exceptional iff some ternary `d` has `p ∣ N(β_d)`, so
> `Pr[p exceptional] ≈ 3^{h}·φ(n)/p`. At the prize (`h=128`, `p≈2^{255}`):
>
> > **`Pr ≈ 2^{−45.1}`, against R105's *unconditional* `2^{−36.7}` — the truth is expected only
> > 8.4 bits below the proved bound.** For a union bound that is unusually tight.
>
> **B. THE DIRICHLET SERIES IS FINITE, HENCE ENTIRE — there is nothing to continue.**
> `Z(s) := Σ_{0≠d} |N(β_d)|^{−s}` has `3^h−1` terms. Measured at `n=16`:
> `Z(0) = 6560`, `Z(1) = 553.67`, `Z(8) = 305.00`, and **`Z(s) → 304` as `s→∞` — the number of
> ternary `d` with `β_d` a UNIT.** No pole, no continuation, no zeros to exploit. **Recorded as a
> negative**: `Exc` is a set of prime *divisors of a finite list*, not a multiplicatively structured
> set, so it carries no `L`-function.
>
> **C. WHERE COMPLEX ANALYSIS DOES ENTER: the Mahler measure.**
> `log|N(β_d)| = Σ_c log|σ_c(β_d)|` is a **logarithmic potential**, and for random ternary `d` it
> obeys the classical random-polynomial asymptotic
>
> > **`E[log₂|N|] = (h/2)(log(2h/3) − γ)/ln 2`,  `sd ≈ √(h·π²/24)/ln 2`.**
>
> **Verified at `h=8`: predicted `6.329`, measured `6.595` — ratio 1.042.** Extrapolated to
> `h=128`: **`357.3 ± 10.5` bits** — so essentially every norm exceeds `2^{255}` by ten standard
> deviations, which is exactly what makes the frequency heuristic in **A** valid.
>
> **D. AND THE NORM DISTRIBUTION IS DOMINATED BY `p_min`.** At `n=16` the commonest norms are
> `17` (9.76%), `289 = 17²` (6.83%), `34`, `68`, `578 = 2·17²` — **the smallest admissible prime
> `17 = n+1` and its powers.** The same `p_min` dominance R81 measured in the gap map, now visible
> in the norms.

---

## 1. The frequency, and why R105's bound is nearly sharp

`p` exceptional ⟺ `β_d ∈ 𝔭'` for some ternary `d` and some prime `𝔭'` above `p` ⟺ `p ∣ N(β_d)`.
Treating `N(β_d)` as a random integer of its size, `Pr[p ∣ N] ≈ φ(n)/p` (there are `φ(n)` primes
above `p`), so over `3^h` vectors

> `Pr[p exceptional] ≈ 3^h·φ(n)/p = 2^{202.88 + 7 − 255} = 2^{−45.1}`.

R105 proved `≤ 2^{−36.7}` unconditionally. **The gap is 8.4 bits.** Given that R105's argument is a
union bound over `3^{128}` objects, being within 8.4 bits of the heuristic is a good sign that the
bound is not badly lossy.

**Validity check.** The heuristic needs `p ≲ |N_d|` — a prime cannot divide a smaller integer. At
`n=16` that cutoff bites hard (`max|N| = 2401`, and the largest exceptional prime is 881, with
*none* above it). At the prize it does not: `log₂|N| = 357.3 ± 10.5`, so `2^{255}` is **ten standard
deviations below** the typical norm and essentially every `d` is eligible. **The `n=16` behaviour
does not extrapolate; the reason it does not is computed, not assumed.**

## 2. The Dirichlet series — a clean negative

| `s` | 0 | 0.25 | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|---|
| `Z(s)` | 6560 | 2374.08 | 1143.97 | 553.67 | 379.17 | 320.42 | 305.00 |

`Z` has finitely many terms, so it is **entire**; `Z(0) = 3^h−1` and `Z(∞) = #units = 304`.

> **There is no analytic continuation to perform and no pole or zero encoding `Exc`.** The reason is
> structural: `Exc` is the set of prime divisors of a *finite explicit list of integers*, not a
> multiplicative object. A zeta function needs an Euler product; ours has none.

This closes the "L-function for `Exc`" idea, and it is worth having closed — the shape of the
problem invites it.

**One by-product worth keeping**: `Z(∞) = 304` says there are **304 ternary vectors whose `β_d` is
a cyclotomic unit** — `19` full `α`-orbits (R105 §B), far more than the `2h = 16` trivial ones
(`±ζ^i`). Unit-shaped ternary vectors are a structured sub-family nobody has looked at.

## 3. Where the complex analysis is real

The genuinely analytic content is **not** a Dirichlet series but the **logarithmic potential**
`log|N(β_d)| = Σ_c log|σ_c(β_d)|` — i.e. the Mahler measure of `f_d` restricted to the primitive
`n`-th roots of unity. For `d` iid uniform ternary, `β_d` is asymptotically complex Gaussian with
`E|β|² = 2h/3`, and `E[log|Z|] = ½(log σ² − γ)` gives the asymptotic in **C** above.

| `h` | predicted `E[log₂\|N\|]` | measured | ratio | sd |
|---|---|---|---|---|
| 8 | 6.329 | **6.595** | **1.042** | 2.62 |
| 128 | **357.27** | — | — | **10.47** |

**A 4% fit at `h = 8`** is what licenses using the asymptotic at `h = 128`, and it is the only
extrapolation in §1.

## 4. The `p_min` dominance

Top norms at `n=16` by frequency: `17` (640×), `289 = 17²` (448×), `34`, `113`, `68` (384× each),
`1` (304×), `2` (256×), `578 = 2·17²` (192×). **The smallest admissible prime `17 = n+1` and its
powers dominate the entire distribution.**

> This is the same phenomenon R81 measured from the other side — the rounding gap populated only at
> `p = p_min`, and the two populated cells both at `p = 257 = 2^8+1`. **Norms concentrate on the
> smallest admissible prime, so that is where solutions live.** Two independent measurements of one
> fact.

## 5. Fences

§1's frequency is a **heuristic** (norms treated as random integers of their size); its validity
condition (`p ≲ |N_d|`) is checked, and the `n=16` data is explicitly *not* used as evidence for the
prize since the cutoff behaves differently there. §2's `Z(s)` values are exact, computed from the
full norm distribution at `n=16`; the claim "no `L`-function" is a structural observation, not a
theorem that no useful analytic object exists. §3's Gaussian derivation is standard for random
polynomials but the ternary coefficients are not exactly Gaussian at `h=8`; the 4.2% discrepancy is
consistent with that and is reported rather than smoothed. §4's dominance is measured at one `n`.
**Nothing here bounds the prize; one heuristic frequency, one negative, one verified asymptotic.
The prize is not proved.**
