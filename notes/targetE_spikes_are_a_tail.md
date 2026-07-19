> **Note on the notation collision.** `s` in the corpus means the *sizes of the
> subgroups* `μ_s`, not the prime.

# The spikes are a tail, not a structure — and two of my claims fall with it

*2026-07-19. Prompted by the question "is this something common in prime
numbers?" — which turned out to be the right frame, and to invalidate two things
I had asserted.*

---

## 1. Four structural hypotheses, all refuted

At the worst point (`s = 96`, `p = 5857`: 113 free orbits vs baseline 6.60,
ratio 17.1), I tested every structural mechanism I could name
(`experiments/targetE_p5857.py`):

| | hypothesis | result |
|---|---|---|
| H1 | `A ∪ B` confined to a coset of a proper subgroup `μ_k` | **no** — 111/113 need the full `μ_96` |
| H2 | repeated elements drive it | **no** — 2/113, matching the control |
| H3 | `B = λ·A^t` (rotation ∘ power map) | **no** — 5/113 |
| H4 | arithmetic of `p`: `d = (p−1)/s`, `p+1`, factorisations | **no pattern** — `d=61` prime at one spike, `d=78=2·3·13` at the other |

**The individual collisions are generic. There are simply ~17× too many of
them.** That is not what a structural family looks like.

## 2. The right frame: an error term with a fluctuation law

`R_3(𝔽_p)` is a point count and `excess` is its error term; via
`route1_character_attack.md` §1 it is governed by the 6th moment of the coset
sums `W_m(t)`, i.e. by an exponential sum. The standard behaviour of such sums is
**square-root cancellation typically, sporadic large values, and no congruence
characterisation of which primes** — large values come from Frobenius eigenvalue
phases aligning, not from an arithmetic property one can test.

The familiar analogues: `a_p` for elliptic curves (Hasse bound, Sato–Tate, with
near-extremal *"champion primes"* studied for **frequency** but not
characterised individually), and Kloosterman sums (vertical Sato–Tate, Katz).

> **Refined in `champion_prime_analogy.md`.** The champion-prime analogy is apt
> for the **birthday** component (dominant at `p ≈ s²`, where the main term
> `6s³ ≈ 6p^{3/2}` genuinely grows with `p`) and **wrong** for the **algebraic**
> component (dominant at `p ≫ s²`, where at fixed `s` the main term does not
> grow at all and the excess is a degeneration, not a fluctuation). The right
> analogue there is Serre's *exceptional primes* / divisibility, and the
> flat-per-dyadic-band profile is the signature that tells them apart. Also:
> "champion" is `a_p = −⌊2√p⌋` specifically; *extremal* is the general notion.

> **So "what is special about 5857?" is probably mis-posed. Nothing is. It is a
> draw from the tail.**

## 3. The falsifiable consequence — and it fires

A tail law and a hard ceiling differ in one testable way:

> **Tail law**: `max_p excess` over a window of `N` primes **grows with `N`**.
> **Hard ceiling**: it saturates.

`experiments/targetE_growth.py` over the wider window `p ∈ [0.5s², 4s²]`, running
max as primes are added:

| `s` | `n=1` | `n=2` | `n=4` | `n=8` | `n=16` | `n=32` | full |
|---|---|---|---|---|---|---|---|
| 64 | 3.38 | 4.50 | 4.50 | 4.50 | **4.50** | **18.00** | 18.00 (55 primes) |
| 96 | 3.75 | 6.00 | 6.00 | **41.62** | 41.62 | 41.62 | 41.62 (103 primes) |

**The max grows with the window.** The tail framing is confirmed and the ceiling
reading is refuted.

## 4. What this costs me — two retractions

### 4.1 `max_p excess ≍ 4.5 s²` is **RETRACTED**

`prize_quantifiers_over_p_s.md` §3 reported `max/s² = 2.25, 4.50, 4.50, 4.22,
5.20` across `s = 16…256` and called it "remarkably stable across an 8× range".
**That was an undersampling artifact.** At `s = 64` the value is `4.50` over 16
primes and `18.00` over 55.

Worse, I explicitly ran a sampling check there and concluded the ceiling was
real, because the running max "saturates at the first prime" at `s = 128`. **That
check was too narrow**: it varied `n` inside a fixed window `[0.5s², 2s²]` and I
read a plateau as saturation. A heavy-tailed variable plateaus for long stretches
between jumps — the s=64 row above sits at 4.50 from `n=2` to `n=16` and then
jumps 4×. **Plateaus are not ceilings, and I should not have read one as the
other.**

### 4.2 "Powers of two are more stable" is **IN DOUBT** (and §5 does not rescue it)

`why_powers_of_two.md` §5 concluded the distinguishing feature of `s = 2^v` was
*stability*. With comparable sampling that gap narrows a lot:

    s=64  (2^6):  max/mean = 17.5      s=96 (2^5·3):  max/mean = 27.6

Both have heavy tails of the same character; the residual difference is within
what the differing prime counts (55 vs 103) could produce. **The open question
"why are the free-orbit spikes milder for `s = 2^v`" may be a question about an
artifact.** It should not be pursued until §5's measurement settles whether the
gap survives equal sampling.

## 5. What survives, and the corrected statement

**Target E's status is now genuinely uncertain** — see the pending measurement
below. What survives unconditionally is only the mean:

- `mean_p excess ≍ N_3 ≍ s²` — **unaffected**, and confirmed again here
  (`mean/s² = 1.03` at `s=64`, `1.51` at `s=96`).
- `max_p excess` — **not** `≍ 4.5s²`. If it grows like `s²·log(#primes)` and the
  window holds `≈ s/log s` primes, the right statement is

      max_p excess = O(s^{2+o(1)}) = o(s³),

  which would still give Target E with `η = O(s^{−1+o(1)}) → 0`. **This is a
  conjecture matching the framing, not a measurement — and the first two data
  points below run against it.**

**Measurement, now complete.** Full-window `max/s²` for powers of two,
`p ∈ [0.5s², 4s²]`:

| `s` | #primes | `mean/s²` | `max/s²` | `max/mean` | **`max/s³`** |
|---|---|---|---|---|---|
| 32 | 28 | 1.00 | 4.50 | 4.5 | 0.1406 |
| 64 | 55 | 1.03 | 18.00 | 17.4 | 0.2812 |
| 128 | 85 | 0.88 | 5.06 | 5.7 | **0.0396** |

> **The `s⁴` scare dissolves.** `max/s³` goes `0.1406 → 0.2812 → 0.0396`: the
> apparent doubling from `s=32` to `s=64` was a fluctuation, not a trend, and
> `s=128` is 7× *below* `s=64`. **I was one data point away from reporting that
> Target E fails.**

**But the measurement does not settle Target E either.** `max/s²` reads
`4.50, 18.00, 5.06` — the statistic is so erratic that three values cannot
determine a growth exponent. What it does establish:

- **`mean/s² = 1.00, 1.03, 0.88` — flat.** `mean_p excess ≍ N_3 ≍ s²` is solid,
  now over full windows.
- `max_p excess` is heavy-tailed with `max/mean` between 4.5 and 17.4, varying
  non-monotonically in `s`. **No exponent is extractable at these sizes.**

> **Honest status of Target E: `[OPEN]`, neither supported nor threatened by this
> data.** Determining `max_p excess` needs either far larger `s` (costly: the
> collision count is `Θ(s³)` per prime, over `Θ(s/log s)` primes) or a
> theoretical tail law of the kind §2 points to — the latter is the better route,
> and is what the Sato–Tate-style framing is *for*.

## 6. Lesson

Three times in this session a favourable reading came from a statistic I had not
sampled hard enough, and each time the check that caught it was *widening the
sample*, not reasoning harder. The specific failure mode worth remembering:

> **A heavy-tailed maximum plateaus between jumps. Observing a plateau — even a
> long one, even "saturating at the first sample" — is not evidence of a
> ceiling.** For any `max`-based statistic, the sample size must be varied over
> at least an order of magnitude before stability is claimed.
