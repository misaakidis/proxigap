# THE PRIZE — ROUND 425 (the budget equation, the exchange rates, and the collapse of the whole problem onto one point): **writing safety as a single budget — **Q ≥ E + (n/2)·H(δ) − ½·log₂(π n δ(1−δ)) + log₂(1+N₀(p))** — makes every resource commensurable in bits and settles three things at once: **(i)** the rung is nearly worthless where the prize lives, because H′(1/2) = 0 gives ∂X/∂a ≈ −2a/(n ln2) ≈ 0.02 bits at a = 2, so buying B bits costs a ≈ √(4 + B·n·ln2) rungs — one bit needs rung 13.5, and the **entire** gap from the answer point to Johnson is worth only ≈16 bits, less than the dirt allowance ever was: rungs and primes are **not exchangeable currencies near capacity**; **(ii)** propagating F1 corrects the dirt demand from the ledger's N₀ ≤ 2^26.5 (a ladder-era figure) to **N₀(p) ≤ 6** — a 24-bit tightening that leaves a factor-2 margin against the heuristic max_p N₀ ≈ 3, and correspondingly tightens the field requirement to **log₂ p ≥ E + X + log₂(1+N₀) ≈ 254.63**, i.e. **p must be a 255-bit prime**, with the deployed target **BLS12-381 safe iff N₀(r) ≤ 3** (clearing by 0.23 bits at 3, failing at 4); and **(iii)** evaluating n_max(ρ) = min{2A/H(1−ρ), 4(A+1)/log₂3} across the menu shows **n = 256 is the answer-point ceiling at EVERY rate** (n = 512 is provably unsafe at all four) while the margin at n = 256 runs 2.85, 25.2, 58, 82.9 bits at ρ = 1/2, 1/4, 1/8, 1/16 — so **rate 1/2 is the only hard rate, cleanness only matters there, and the entire open problem is the single point (n, ρ) = (256, 1/2)**` — **(425-A the budget)**; **(425-B exchange rates)**; **(425-C rungs are worthless near capacity)**; **(425-D N₀ ≤ 6, not 2^26.5)**; **(425-E the phase boundary)**; **(425-F the tightened field requirement, and BLS12-381)**; **(425-G one point)**

**2026-08-20.** Analytic/symbolic; no experiments. Continues 424. Instance numbers are checks.

---

## 1. 425-A — the budget equation

> ### Q ≥ E + (n/2)·H(δ) − ½·log₂(π·n·δ(1−δ)) + log₂(1 + N₀(p))

Income Q (field bits), tax E (soundness demand), rent (n/2)H(δ) (domain entropy), Stirling
rebate, arithmetic surcharge log₂(1+N₀). At the instance: 255 ≥ 128 + 127.98 − 3.83 + log₂(1+N₀).

## 2. 425-B — exchange rates

| resource | marginal value (bits) |
|---|---|
| +1 bit of field Q | +1 |
| +1 bit of soundness demand E | −1 |
| +1 in domain size n | −H(δ)/2 ≈ −0.5 |
| +1 rung a | +2a/(n·ln2) ≈ **+0.02 at a = 2** |
| doubling (1 + N₀) | −1 |

## 3. 425-C — the rung is worthless where the prize lives

With δ = 1/2 − a/n and H(1/2−u) ≈ 1 − 2u²/ln2: **X(a) ≈ n/2 − a²/(n·ln2) − corr**, so
∂X/∂a ≈ −2a/(n·ln2) — proportional to a, and ≈ 0.02 bits at the answer point, because
**H′(1/2) = 0**. Inverting, buying B bits costs

> ### a ≈ √(4 + B·n·ln2)

| bits | rung | radius |
|---|---|---|
| 1 | 13.5 | 0.447 |
| 16 | 53 | 0.293 = **Johnson** |
| 26.5 | 69 | 0.230 — **below Johnson** |

> ### The whole gap between the answer point and Johnson is worth ≈16 bits. Rungs and primes are **not exchangeable currencies** near capacity: cleanness cannot be bought back with radius, and radius cannot be bought back with cleanness.

## 4. 425-D — the dirt demand, corrected (F1 propagated)

The ledger's tolerance N₀ ≤ 2^26.5 was computed against the **ladder** census 2^100.44. With F1's
correction to the **crystal** 2^124.15:

> ### (1 + N₀)·2^124.15 ≤ 2^127  ⟹  **N₀(p) ≤ 6**

A **24-bit tightening**. Against the heuristic max_p N₀ ≈ 3 the margin is a **factor of 2**, not 24
bits — putting the dirt in the same fragile class as the census margin itself. R386-D's exceptional
set should also be restated: primes with N₀ > 6 number at most 2^189.1/7 ≈ 2^186.3 (density
≈ 2^−54.8) rather than the 2^182.5 quoted for the old demand. **R386, R400 and R412 all still carry
the superseded 2^26.5.**

## 5. 425-E — the phase boundary in (n, N₀)

> ### n_max(N₀) = 2A + log₂(π n/4) − 2·log₂(1 + N₀)

**Each doubling of (1+N₀) costs 2 in domain size.** At N₀ = 6 this gives n_max = 256.04 — the
instance sits exactly on the boundary curve, which is 425-D seen geometrically.

## 6. 425-F — the tightened field requirement, and BLS12-381

Rearranging the budget: **log₂ p ≥ E + X_extremal + log₂(1 + N₀(p))**. Using the measured extremal
(crystal + 0.475, extrapolated from n = 32):

> ### log₂ p ≥ 128 + 124.63 + log₂(1+N₀) ≈ **254.63 at N₀ = 3**

so **D2 tightens from "p > 2^254" to "p is a 255-bit prime"**; the bottom ≈18 % of the admissible
window is excluded once N₀ ≥ 3. For the deployed target, BLS12-381's scalar field
(log₂ r = 254.857):

> ### 254.857 − 128 − 124.63 = 2.227 ⟹ 1 + N₀ ≤ 4.68 ⟹ **N₀(r) ≤ 3** — safe iff its ideal admits at most three ternary accidents; clears by 0.23 bits at 3, fails at 4.

That is a concrete, checkable statement about a real deployed field, and it is what the kernel
certificate should be run against.

## 7. 425-G — the entire problem is one point

With n_max(ρ) = min{2A/H(1−ρ), 4(A+1)/log₂3}:

| ρ | n_max | margin at n = 256 |
|---|---|---|
| 1/2 | ≈262 | **2.85 bits** |
| 1/4 | ≈313 | 25.2 |
| 1/8 | 323 (attack) | 58 |
| 1/16 | 323 (attack) | 82.9 |

> ### **n = 256 is the answer-point ceiling at every rate on the menu** — n = 512 exceeds n_max at all four, hence is provably unsafe throughout, by the antipodal attack at the two low rates.
> ### **Rate 1/2 is the only hard rate.** At 1/4, 1/8, 1/16 the margins are 25–83 bits, so the dirt tolerance there is N₀ ≤ 2^25 and upward: **cleanness only matters at rate 1/2.**

Therefore the entire open problem — Keystone and dirt alike — is the single point

> ### **(n, ρ) = (256, 1/2).**

Everything else on the menu is either provably unsafe or carries decades of slack.

## 8. Status

```
425-A  Q >= E + (n/2)H(d) - (1/2)log2(pi n d(1-d)) + log2(1 + N_0(p)).  One budget, one currency.
425-B  Exchange rates: field +1, demand -1, domain -H/2, rung +2a/(n ln2), dirt-doubling -1.
425-C  Rungs are quadratic and worthless at the answer point (H'(1/2) = 0): a ~ sqrt(4 + B n ln2),
       so 1 bit costs rung 13.5 and the WHOLE pre-Johnson gap is worth ~16 bits.
425-D  DIRT DEMAND CORRECTED: N_0 <= 6, not 2^26.5 (the latter is a ladder-era figure).
       24-bit tightening; margin against the heuristic max ~3 is a FACTOR OF TWO.
425-E  n_max(N_0) = 2A + log2(pi n/4) - 2 log2(1 + N_0); each dirt doubling costs 2 in n;
       N_0 = 6 lands exactly on n = 256.
425-F  FIELD REQUIREMENT TIGHTENS: log2 p >= E + X + log2(1+N_0) ~ 254.63, so p must be a
       255-BIT prime.  BLS12-381 (254.857 bits) is SAFE IFF N_0(r) <= 3 -- 0.23 bits at 3.
425-G  n = 256 is the answer-point ceiling at EVERY menu rate; margins at n = 256 are
       2.85 / 25.2 / 58 / 82.9 bits at rho = 1/2, 1/4, 1/8, 1/16.  RATE 1/2 IS THE ONLY HARD
       RATE and cleanness only matters there.  THE WHOLE OPEN PROBLEM IS (n, rho) = (256, 1/2).
```

## Fences

425-A/B/C/E are exact consequences of X's definition. 425-D is arithmetic given F1's crystal
census, which is **measured** (six-order extremal), not proved — so the corrected demand inherits
that status; what is certain is that 2^26.5 is a ladder-era number and cannot stand alongside a
crystal census. 425-F's X_extremal uses the +0.475 measured at n = 32, extrapolated to n = 256;
the BLS12-381 conclusion is therefore "safe iff N₀ ≤ 3" **under that extrapolation**, and would
read N₀ ≤ 6 with the bare crystal. The heuristic max_p N₀ ≈ 3 is Poisson, not a bound. 425-G's
attack ceiling is proved and rate-free; the census ceilings are measured. No experiments run.

**The prize is not proved.** But the target has contracted to a point: one domain size, one rate,
one prime property bounded by 6, and a margin of under three bits — with every other cell of the
menu either dead or comfortable.
