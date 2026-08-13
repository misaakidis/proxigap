# THE GAUSS-CIRCLE ANGLE, ATTACKED: wrong problem, right wall — and a retraction
**2026-08-13.** Last round flagged the Gauss circle problem as "real contact — same wall, older
name." Attacking it settles three things and forces one retraction. **(A) It is the wrong
classical problem**: the binding boundary is a *multiplicative hyperboloid*, whose flat coordinate
directions are the signature of the **Piltz divisor / Landau ideal-counting** problem, not the
sphere. Converting each classical error exponent into bits at the prize's parameters: Gauss circle
buys **20 bits**, Landau **10 bits**, and Piltz is not weak but **inapplicable** — our `k` sits
*above* the line `k = o(log x / log log x)` at both scales. Against the required **128**. **(B)**
The discrete-vs-continuous discrepancy, measured across `m = 4…128`, is governed by the
*dimension* and not the volume; the most generous extrapolation gives 39 bits, the honest tail
gives 12. **(C)** The pre-registered Hardy–Landau resonance is **absent**, and looking for it
**retracts a causal claim I made last round**: the on-ray atom is a *low-radius* object and serves
*fewer* primes than size-matched typical, so it is not the source of the accident excess. Code
`experiments/gauss_circle_20260813.py`, data `notes/data_gauss_circle.txt`. HANDOFF untouched.

---

## 1. Wrong problem: it is Piltz/Landau, not Gauss circle

The accident body is a ball intersected with `{Π_t x_t ≥ p}`. A sphere has curvature bounded
below — that is what makes the circle problem's error `R^{d−2}` (sharp for `d ≥ 5`). The
multiplicative hyperboloid is **asymptotically flat in the coordinate directions**, and flat
directions are the *divisor* problem's signature: at `m = 2`, `{x₁x₂ ≤ T}` is literally Dirichlet's
divisor region, and at general `m` it is Piltz's `D_m`. Counting algebraic integers by norm is
Landau's ideal theorem. Since `INFLATED_CONE` §4 measured that carriers sit against **that**
boundary and not the sphere, the binding half is the divisor problem.

**Correction to `INFLATED_CONE` §5**, which named this row "Gauss circle problem — real contact,
same wall, older name." The sphere half is Gauss circle; the *binding* half is Piltz/Landau, and
the two have different error theories. Same wall, but a different older name.

Each theory, converted to bits of relative accuracy:

| scale | `d = m` | `log₂ x` | Gauss circle (`R^{−2}`) | Landau (`x^{−2/(d+1)}`) | Piltz valid? |
|---|---|---|---|---|---|
| census (`N=16`) | 8 | 19 | 3.0 bits | 4.3 bits | `k = 8` vs limit **5** — no |
| prize point | 1,048,576 | 5,240,000 | **20.0 bits** | **10.0 bits** | `k = 1.05M` vs limit **240,451** — no |

Required: **128 bits**. Short by 108 and 118 respectively. Piltz's asymptotic
`D_k(x) ~ x·P_{k−1}(log x)` needs `k = o(log x / log log x)`; we are above that line by 1.6× at the
census and 4.4× at the prize — **the expansion does not exist in our regime**, main term included.
That both scales sit on the same side of the line is the one piece of good news: **the census is
regime-faithful to the prize for this question.**

> **The shape of the wall, in one line.** Every classical counting theorem delivers relative
> accuracy `vol^{−Θ(1/d)}`. Our instances have `log(vol) = Θ(d)` — `2^M` sign patterns in dimension
> `M` — so `vol^{−Θ(1/d)} = e^{−Θ(1)}`: **a constant factor, never a power saving.** The classical
> machinery is dimensionally exhausted before it starts. The classical wins all live at `d` fixed,
> `R → ∞`; we are permanently at `R = O(1)` lattice units with `d → ∞`, the opposite corner.

## 2. The discrepancy, measured — and a modelling trap

"Lattice points vs volume" here is "sign patterns vs the sphere." **The radius must be matched**:
an unconstrained Gaussian fluctuates in `‖w‖` by a relative `√(2/m)`, which alone shifts `log|N|`
by `Θ(√m)` and swamps the discrepancy. (My first run made exactly this mistake and reported a
spurious `m^{−0.575}`.) With `w` uniform on `‖w‖ = √m`, the comparison is exactly the accident
body's own cross-section:

| `m` | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| KS distance | 0.7064 | 0.3797 | 0.0969 | 0.0332 | 0.0225 | 0.0148 |
| local slope | — | −0.90 | −1.97 | −1.55 | −0.56 | −0.61 |
| KS·`vol^{2/(d+1)}` | 2.14 | 1.30 | 0.36 | 0.13 | 0.088 | 0.058 |

**Pre-registration (B) said Berry–Esseen `m^{−1/2}`; the measured decay is faster and not a clean
power.** The speed-up is structural — cube and sphere both have vanishing odd moments, so the
leading Berry–Esseen term cancels and the discrepancy starts at the next order. The
`vol^{2/(d+1)}`-corrected column is not flat, confirming the volume is not the governing variable.

Extrapolating the **most favourable** observed rate `m^{−1.97}` to `m = 2^20` gives **39 bits**
against 128 — short by 89. The honest tail slopes (`m = 64, 128`) settle near `−0.58`, giving
**12 bits**. The conclusion survives a factor-3 error in the exponent either way.

## 3. The Ω side: no resonance, and a retraction

Hardy–Landau's `Ω(R^{1/2})` for the circle problem comes from `r(n)` spiking on integers with many
representations. The analogue: does a single configuration serve many primes at once, and are
those the flat ones? Measured with a **size-matched control** (bigger norms trivially have more
prime factors), `ω(N)` = number of distinct primes dividing the norm = number of primes that one
configuration serves:

| deficit `D` | weight | mean `log₂|N|` | mean `ω` | size-matched expected | excess |
|---|---|---|---|---|---|
| **exactly on ray** | 361,728 | **6.93** | 0.934 | 1.104 | **−0.171** |
| (0, 1] | 3,552,640 | **13.01** | 1.935 | 1.885 | +0.050 |
| (1, 2] | 5,543,680 | 12.41 | 1.819 | 1.867 | −0.049 |
| (2, 4] | 10,445,574 | 11.80 | 1.812 | 1.808 | +0.004 |
| (4, 8] | 13,987,578 | 10.12 | 1.700 | 1.684 | +0.016 |
| > 16 | 1,186,432 | 3.82 | 1.040 | 1.062 | −0.022 |

Size-matched permutation null (200 shuffles) for the ray bin: sd 0.0178, observed **−0.171**, i.e.
**−9.6σ**. And the concentration ledger is reproduced by a full reshuffle of the same `ω` values
(top 1% carry 1.77% vs null 1.63%; top 10% carry 17.04% vs null 16.07%) — the mild excess over the
diagonal is **dispersion of `ω`, not resonance**.

> **RETRACTION.** `INFLATED_CONE` §2 said the on-ray atom "is the geometric source of the accident
> excess." That causal clause is wrong and is withdrawn. The atom is a **low-radius** object —
> mean `log₂|N| = 6.93` against 13.01 just off the ray — because the exactly-flat ternary vectors
> are the near-monomial ones (`w = ±e_j`, `±2e_j`, …), whose norms are tiny. They therefore serve
> *fewer* primes than size-matched typical, significantly so. The atom is real and the flatness
> excess (`INFLATED_CONE` §2's 17,416× at `θ = 0.0625`) is real; the *attribution* was not. What
> survives as a candidate is the **near-ray band at large radius** — the `(0,1]` row, the only one
> with a positive excess and the largest mean norm in the table. That is a much narrower target and
> a much weaker signal (+0.050 against a 0.018 sd on the ray bin's scale).

**Consequence for the prize's two-sided requirement.** I went looking for an Ω-mechanism because a
provable *lower* bound on the accident count is half of what the prize asks. There isn't one here:
at census scale the configurations behave like independent draws with respect to which primes they
serve. That is consistent with `RAY_ON_SPHERE` §2 (density inside the cone sits at the naive `8/p`
to within 1.7×) and with `CONCENTRATION_139`, and it is the third independent measurement pointing
the same way.

## 4. What the angle actually delivered

Nothing toward the prize, and the reason is now precise rather than atmospheric:

1. **The classical name was wrong** and the right one (Piltz) is *inapplicable in our regime*, not
   merely weak — its expansion needs `k = o(log x/log log x)` and we are above the line.
2. **Every classical counting theorem's saving is `vol^{−Θ(1/d)}`**, which is `Θ(1)` when
   `log vol = Θ(d)`. That is a structural statement about our corner of the parameter space, and it
   explains uniformly why Gauss circle (20 bits), Landau (10 bits), and the measured discrepancy
   (12–39 bits) all land two orders of magnitude short of 128.
3. **The Ω side is empty at census scale**, which closes the "lower bound by resonance" route and
   retracts a causal claim from last round.

The one thing worth carrying forward: the census scale and the prize point sit on the *same side*
of the Piltz line, at 1.6× and 4.4×. Small-scale measurement is regime-faithful here, which is not
something we can say about most of the program's census work.

**Fences.** §1's exponents are standard results quoted, not re-derived; the bit conversions are
arithmetic on our parameters, and the `log₂x = 5.24M` figure is carried from `CONCENTRATION_139`.
The Gauss-circle row is applied *optimistically* to a body that is not a ball, so 20 bits is an
over-estimate. §2 is a Monte-Carlo measurement at `m ≤ 128` extrapolated to `m = 2^20`; the local
slopes are not stable and both a generous and an honest reading are given. §3 is exhaustive on the
`N = 16` catalogue with a permutation null; "no resonance" is a measurement at one scale, not a
theorem, and the `(0,1]` band's `+0.050` is not itself tested against its own null. Nothing here
advances the prize; the strip remains open. HANDOFF untouched per instruction.
