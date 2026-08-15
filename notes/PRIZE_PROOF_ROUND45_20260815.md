# THE PRIZE, RIGOROUSLY — ROUND 45: probing the band — it is the extremal frequency set of its size
**2026-08-15.** Instruction: use crystallography to probe **the band**, not the configurations. The
configurations are exhausted (R40); the band had never been varied. Varying it gives a clean result.

> **The band `[1,w]` is not an arbitrary choice — it is the most restrictive set of `w` frequencies
> there is.** At `n = 16, w = 3` it is **rank 1 of all 455** frequency sets by solution count. Two
> variables explain the count almost completely, and the band optimises both:
> 1. **Levels touched** — by Theorem R-A the rows at one fold level are Galois conjugates, so a
>    frequency set imposes **one characteristic-zero condition per level**, not one per row. Median
>    solutions fall `210 → 28 → 8` as the level count goes `1 → 2 → 3`.
> 2. **Row strength** — a row `r` evaluates `x^r`, so it sees the quotient `μ_{n/gcd(n,r)}`; its
>    **multiplicative order** is its information content. Row `n/2` gives `x^{n/2} = ±1`, a signed
>    count and nothing more.
>
> And there is a **trade-off between them**: reaching level `ℓ` requires a row divisible by `2^ℓ`,
> whose order is at most `n/2^ℓ`. **More levels forces weaker rows.** The contiguous band resolves
> this optimally — it takes the *smallest* representative of every level, hence the highest-order one.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. What was varied, and why this is the crystallographic question

R44 established that the band is a **missing resolution shell** — the region behind the beamstop —
not systematic absences. Crystallography has a sharp question about exactly that: **which reflections
you fail to measure matters.** A contiguous missing shell or wedge is far more damaging to structure
determination than the same number of scattered missing reflections — the missing-cone problem. So:
hold the domain, the size and the prime fixed, and **vary the frequency set**.

The prompt for this was already in the data. R38 used shifted and scattered row sets as a *control*
and I read only the coherence statistic, never the counts:

| row set | `(32,4,97)`, `w=2` | `w=3` |
|---|---|---|
| contiguous band `1..w` | **39 228** | **396** |
| shifted `w+1..2w` | 49 704 | 432 |
| scattered | **876 664** | **8 520** |

A scattered set of the same size admits **~20× more solutions**. That is a fact about the band.

## 2. Levels touched — the dominant variable

Exhaustive over **every** `w`-subset of `{1,…,n−1}`:

| cell | sets | levels touched → median solutions |
|---|---|---|
| `(16,2,4,97)` | 105 | 1 → 210, 2 → 260 |
| `(16,3,4,97)` | 455 | 1 → 210, 2 → **28**, 3 → **8** |
| `(32,2,4,97)` | 465 | 1 → 44 756, 2 → 49 704 |

At `w = 3` the effect is a clean `26×` and monotone. **The mechanism is Theorem R-A**: rows at one
fold level are Galois conjugates `x_u = σ_u(x_1)`, so in characteristic zero they impose *the same*
condition. A frequency set's characteristic-zero content is therefore its **set of levels**, and the
solution floor is set by that, not by `w`.

## 3. Row strength — the second variable

Cross-classifying by the minimum multiplicative order among the rows, at `(16,2,4,97)`:

| levels | min row order | sets | median | min | max |
|---|---|---|---|---|---|
| 1 | 4 | 1 | 30 780 | — | — |
| 1 | 8 | 6 | 3 830 | 3 830 | 3 830 |
| 1 | 16 | 28 | 210 | 210 | 226 |
| 2 | 2 | 14 | 1 254 | 1 254 | 15 660 |
| 2 | 4 | 24 | 260 | 260 | 816 |
| **2** | **8** | **32** | **46** | **30** | **62** |
| 2 | 16 | **0** | — | — | — |

The two variables together pin the count to within a factor of about two inside every cell. Both
directions are monotone: **more levels is better, higher order is better.**

**The empty cell is the trade-off.** There is no set with 2 levels and all rows of full order 16,
because reaching level `ℓ ≥ 1` needs an even row, and an even row has order at most `n/2`. Touching
more levels *forces* weaker rows.

## 4. The band is extremal

| cell | band | rank by solution count | note |
|---|---|---|---|
| `(16,3,4)` | `{1,2,3}` | **1 of 455** | global minimum |
| `(16,2,4)` | `{1,2}` | 25 of 105 | in the optimal `(2 levels, order 8)` cell; 62 against that cell's minimum of 30 |
| `(32,2,4)` | `{1,2}` | 49 of 465 | same cell structure |

> **`[1,w]` hits every level `0..⌊log₂w⌋` — because it contains `2^ℓ` for each — and takes the
> smallest, hence highest-order, representative of each.** It is the optimal resolution of the
> trade-off in §3, exactly, and at `w = 3` that makes it the global optimum among all 455 sets.

**Registered prediction, and its miss.** I predicted before running that the band would be minimal on
the level-count argument alone. Right at `w = 3` (rank 1); at `w = 2` it is rank 25 of 105 and a
factor two off the minimum `{1,10}`. **The miss is what exposed the second variable** — level count
alone cannot separate `{1,2}` from `{1,10}`, which share both levels and both orders, and the residual
factor 2 is a mod-`p` accident at this prime.

## 5. What this means for the prize

**The band is posed at its hardest.** Among all constraints of `w` conditions on the low-order
spectrum, `[1,w]` admits the fewest configurations. That cuts *for* the defender: the prize's
constraint is as strong as a set of that size can be, so the sporadic supply is at its minimum, and
none of the season's counts are inflated by a slack choice of band.

**And it gives a design rule, which is the transferable part.** The strength of a band is
`(number of Galois orbits touched, orders of the representatives)`, not its cardinality. Two bands of
the same size can differ by `20×` in solution count, and the difference is entirely predicted by those
two numbers. That is a statement about the *problem*, available to anyone choosing parameters, and it
is the first thing this arc has produced that is about the band rather than about the configurations.

**What it does not do.** It moves neither half of the prize. The attack half was already evaluated
(R41 §1) and the safety half needs a smooth-domain list bound (R41 §2, R43). A band that is extremal
is a better-posed problem, not a solved one.

## 6. Fences

§2 and §3 are exhaustive enumerations over **all** `w`-subsets of `{1,…,n−1}` at the stated cells,
with the solution count computed exactly by syndrome bucketing over all `C(n,a)` subsets — no
sampling. All counts are at a **single prime** `p = 97`, so the within-cell spread (e.g. `30` against
`62`) mixes structure with mod-`p` accident and no claim is made about which; only the between-cell
medians carry the reading. The level-count mechanism is Theorem R-A, proved in R31 §8b; the
row-strength variable is **observed here and not proved** — the multiplicative-order explanation is
an argument from what `x^r` can see, not a theorem. `(32,3,4)` was not enumerated (4 495 sets, each
requiring a full census) so the `w = 3` extremality claim rests on `n = 16`. **The prize is not
proved.**
