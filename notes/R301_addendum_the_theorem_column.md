# R301 ADDENDUM — the theorem column was never read forward

Written while answering the coordinator's "what next" question, not during the round.
Verification: `experiments/r301_addendum_theorem_column.py` (+ `_out.txt`).
Both items are derived here from definitions; neither was in R301.

---

## 1. Correction to my own R301 row: the third axis is soft where it matters

I banked "past φ = 64 the binding cost is integer factorisation of the ledger values" as a third
frontier axis. **That overstates it.** P_max enters a verdict through two comparisons needing
opposite knowledge:

- **BELOW(p)** fires when p ≤ P_max → needs a **LOWER** bound on P_max.
- **ABOVE(p)** fires when p > P_max → needs an **UPPER** bound on P_max.

Partial factorisation yields a lower bound. **BELOW — the direction carrying the applied payoff
— is certifiable from partial factorisation. ABOVE is not.**

Quantified at (256,2), where 428 of 6 210 values resisted: the axis binds **exactly the band
2^147.60 < p ≤ 2^192 and nothing else**. BabyBear and Goldilocks are BELOW-certified by the lower
bound; BN254-Fr (2^253.60) and Stark252 (2^251) sit **above R281's bound itself** at that cell and
so are ABOVE-certified for free. **The axis binds no verdict currently in the table.** It would
first bind at (512,2).

And the practical consequence: certifying BELOW at (512,2) needs **one** admissible prime factor
above 2^253.6 in **one** ledger value — not the factorisation of all of them. At (128,2) the
witness was N = 2²·P_max, found by stripping powers of two and testing the cofactor for primality.
**The enumeration (1.73 h) dominates; the factoring half is a cofactor-primality pass, not a
sieve.** The coordinator's read was right and mine was wrong.

## 2. The larger correction: 94.3% of R292's table never needed the enumeration

R281's bound is a theorem: log₂ P_max(n,t,q=1) ≤ (φ/2)·log₂(4t). R292 read that column as a
**failure** ("at (128,2) the theorem is 32 bits too weak"). **The inverse reading was never
taken:** wherever the bound falls *below* a field prime, the theorem **certifies ABOVE in closed
form, with no ledger at all.**

Applied to R292's own 22 alive q=1 cells × 4 admissible primes = **88 marks**:

| | count | share |
|---|---|---|
| decided by R281's theorem alone, no enumeration | **83** | **94.3%** |
| genuinely required the enumerated ledger | **5** | 5.7% |

All five are BabyBear, at (32,4), (32,8), (32,12), (32,15), (64,2). **The largest R281 bound over
all 22 alive cells is 48 bits** — below Goldilocks' 64 — so R292's headline "Goldilocks, BN254-Fr
and Stark252: zero cells below, 25 of 25 above" is **a corollary of R281 in closed form**. The
exponential enumeration is not what established it.

### The crossing boundary, in closed form

Theorem-free region: **n < 4·log₂(p) / log₂(4t)** — a **hyperbola in (n,t)**, not a frontier in n.

| prime | log₂ p | n\* | first rung ≥ n\* | measured first BELOW |
|---|---|---|---|---|
| BabyBear | 30.91 | 41.2 | (64,2) | **(64,2)** [R292] |
| Goldilocks | 64.00 | 85.3 | (128,2) | **(128,2)** [R301] |
| BN254-Fr | 253.60 | 338.1 | (512,2) | not reached |
| Stark252 | 251.00 | 334.7 | (512,2) | not reached |

**Two for two on the two cells anyone has measured**, and both unmeasured predictions land on the
same rung.

**The two halves kept apart (R287).** The **theorem** half — P_max ≤ 2^((φ/2)log₂(4t)), so no
crossing can occur strictly inside the hyperbola — is free, unconditional, and is what §2 uses.
The **fit** half — that P_max actually lands at 0.71–0.77 of the bound (0.7322, 0.7531, 0.7143,
0.7688 over four rungs) and so crosses immediately outside it — is **four points and may not be
cited as a bound.** It is why the boundary *predicts* well; it is not why it *holds*.

### What this does to the lane

R292's banked rule is "for cells where the ledger is computable, the gap is a theorem." §2 shows
that is not what carried its own table. The rule the evidence supports is stronger and needs no
ledger:

> **For every cell with (φ/2)·log₂(4t) < log₂ p, the gap is a theorem — unconditionally, at no
> computational cost, at every n.**

The enumerated ledger is needed only in the band between that hyperbola and where P_max lands —
about **one rung**. **The computable frontier and the crossing boundary are different curves, and
the program has been spending exponential precomputation to reach the second while the first was
free.** My own R301 is an instance: it enumerated (128,2) to establish a crossing the closed form
already located, and the enumeration's real value was the *exact witness*, not the *verdict*.
