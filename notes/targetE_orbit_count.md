# The orbit count: one family explained exactly, one spike unexplained

*2026-07-19. Executes the probe named at the end of `why_powers_of_two.md` §6 —
explain `#orbits` in `excess ≈ 72s × #orbits` rather than the excess itself.
`experiments/targetE_orbits.py`.*

**Result: the structured family is identified and proved (and it is exactly the
`3 | s` effect the FRI story predicts). But the free-orbit count has genuine
spikes that are neither that family nor statistical noise, and those remain
unexplained.**

---

## 1. Setup

`μ_s` acts on the collision set by `(A,B) ↦ (λA, λB)`, so

    excess = Σ_orbits |O| · w(O),      w(O) = ord(A)·ord(B).

Measured across 21 `(p,s)` points: **every weight is 36** (both multisets
all-distinct) apart from two orbits of weight 18, and **every orbit size is
either `s` or `s/3`**. So the decomposition is clean and `#orbits` is the
structural content.

**Birthday baseline.** `excess ≈ s^6/p²` (`= N_3`, confirmed in
`targetE_excess.md` §2) and `excess ≈ 36s·#orbits` give

    #orbits_baseline = s^5 / (36 p²),     which at p ≈ s² is ≈ s/36.

## 2. The short orbits are exactly the characteristic-zero family [THM]

> **Lemma.** The stabiliser in `μ_s` of a 3-element multiset `A ⊆ μ_s` is trivial
> or of order 3.
>
> *Proof.* If `λA = A` with `λ` of order `q`, then multiplication by `λ` permutes
> `A`, and that permutation has order `q`, so `q` divides the lcm of its cycle
> lengths, whence `q ∈ {1,2,3}`. If `q = 2` then `λ = −1` and `A` is closed under
> negation; a 3-element multiset closed under `x ↦ −x` must contain a fixed
> point, i.e. some `x` with `−x = x`, impossible in `𝔽_p^×` for odd `p`. So
> `q ∈ {1,3}`. ∎

Hence **the only possible structured orbit is the `μ_3`-invariant one**, which
exists iff `3 | s`, and is the cube-root triple `{c, cω, cω²}`. This is the
orbit-level form of the FRI ⟺ Lam–Leung story in `why_powers_of_two.md`:
**3 is the unique special odd prime**, which is why the `odd(s)` sweep found no
signal from `odd(s) = 7, 17, 19` (`why_powers_of_two.md` §5).

**Confirmed exactly, two ways.** Predicted number of short orbits when `3 | s`:
`(s/3)(s/3 − 1)` ordered pairs of cube-root triples, orbit size `s/3`, giving
`s/3 − 1` orbits.

| `s` | predicted `s/3 − 1` | observed short orbits | orbit size `s/3` |
|---|---|---|---|
| 96 | **31** | **31** (at all 4 primes tested) | **32** ✓ |
| 66 | **21** | **21** (at all 3 primes tested) | **22** ✓ |

And by direct inspection of discrete logs, the size-32 representatives at `s = 96`
are `A_logs = (0, 32, 64)` — i.e. `{1, ω, ω²}` with `32 = 96/3`. **Exactly the
cube-root triples.**

> These are characteristic-zero solutions, already counted by
> `route1a_char0_theorem.md`'s `[3|s]·(4s²−12s)` term and therefore **already
> subtracted** from `excess`. Their contribution `31 × 32 × 36 = 35712` at
> `s = 96` matches `4s² − 12s = 35712` **exactly**.

So: the visibly-structured orbits are fully explained, fully proved, and are *not*
part of the excess.

## 3. The free orbits: baseline on average, but with real spikes

Free orbits (size `s`) *are* the excess. Aggregated over the 21 sampled
`(p,s)` points in the band `p ∈ [0.9s², 1.3s²]`:

    observed 48   vs   baseline 45.31   —   ratio 1.06.

That is excellent agreement and suggests the excess is unstructured. **It is not
the whole story.** Taking the *worst* prime for `s = 96` over the wider window:

| `s` | `p` | short orbits | **free orbits** | baseline | ratio |
|---|---|---|---|---|---|
| 96 | **5857** | 31 (char-0) | **113** | 6.60 | **17.1** |
| 96 | 7489 | 31 (char-0) | **50** | 4.04 | **12.4** |
| 96 | 8353 | 31 | 2 | 3.25 | 0.6 |
| 96 | 8641 | 31 | 0 | 3.03 | 0.0 |

> **113 free orbits against a mean of 6.6 is not a Poisson fluctuation** (that is
> a ~17σ-scale event for a count variable with mean 6.6). There is genuine
> structure at `p = 5857` that §2's lemma does not cover — the orbits are *free*,
> so they carry no rotational symmetry to explain them.

Representative free orbits at `s=96, p=5857` (discrete logs):

    A=(0, 0, 63)  B=(1, 17, 46)        A=(0, 7, 33)  B=(34, 41, 88)
    A=(0, 0, 49)  B=(15, 18, 31)       A=(0, 7, 14)  B=(23, 87, 95)

Note several `A` with a **repeated element** and several containing the value 7 —
but the canonical form is lex-min under rotation, which forces a leading 0 and
may manufacture apparent regularity. **I am not claiming a pattern here.**

## 4. What this does and does not settle

| question | status |
|---|---|
| decomposition `excess = Σ\|O\|·w(O)`, weights 36, sizes `s` or `s/3` | **[MEASURED]** 21 points, uniform |
| stabilisers are trivial or order 3 | **[THM]** §2 |
| short orbits = cube-root triples = the char-0 term | **[THM + verified exactly]** §2 |
| 3 is the unique special odd prime | **[THM]** §2 — explains the `odd(s)` sweep's null result |
| free orbits ≈ birthday baseline *typically* | **[MEASURED]** ratio 1.06 aggregate |
| free-orbit **spikes** (17× at `s=96,p=5857`) | **[OPEN]** — real, not noise, not §2's family |
| why `s = 2^v` is stable | **[OPEN, narrowed]** — see below |

**The narrowing is the useful part.** The original question was "why are powers of
two better behaved?" It is now: **why are the free-orbit spikes milder for
`s = 2^v`?** Observed worst-case free-orbit ratios: `s=128 → ≈3.8`,
`s=96 → 17.1`. Both exceed baseline; the powers of two simply spike less. That is
a sharper and more tractable question than the one it replaces, and it is *not*
answered by the cube-root family, which is now fully accounted for.

## 5. Honest scope, and a reading I had to abandon

- **I nearly concluded "the excess is unstructured, the erratic max is Poisson
  noise."** The aggregate ratio of 1.06 supported it. Checking the *worst* prime
  rather than the sampled band refuted it — 113 orbits vs 6.6. **Aggregate
  agreement with a baseline is not evidence of absence of structure in the tail**,
  and I would have filed the wrong conclusion had I stopped at §3's first line.
- Sample sizes remain small: 3–4 primes per `s` for orbit decomposition, one
  worst-prime probe. The `s=2^v` worst-case ratio `≈3.8` rests on few points.
- The apparent regularities in §3's representative list are **not** claimed as
  structure; the canonicalisation biases their appearance.
- §2's lemma is proved and its numerical predictions (`31`, `21`, and the exact
  `35712`) are confirmed, so that half is solid independently of the rest.
