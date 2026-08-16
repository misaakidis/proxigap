# THE PRIZE — ROUND 121: the safety side, measured — and it turns out to be the same inequality as the attack side
**2026-08-16.** First real safety-side data. A new exact tool computes `|Λ(w,δ)|` for any given word
with no syndrome space and no search; measured at `n=16` the lists in the band are small and the
multiplicative domain is **not** distinguishable from a generic one. The reason it could not be is
the interesting part: the safety side is a **max-to-mean** statement about list size, and the ratio
it needs at the prize is `2^{385}` while at `n=16` it is `1.8`. And when that ratio is computed at
the next rung down, it reproduces the programme's `2.85` bits exactly — from a completely
independent calculation.

> **A. AN EXACT TOOL.** Every codeword within distance `δ` of `w` agrees on `n−T ≥ k` positions, so
> it is the interpolant of `w` through **some** `k`-subset of its agreement set. Enumerating all
> `C(n,k)` subsets, interpolating (one Lagrange tensor, reused for every `w`), and keeping the
> interpolants with total agreement `≥ n−T` therefore finds **every** list element.
> `|Λ(w,δ)|` is exact for a given `w`, with **no `p^{n−k}` syndrome space** — R117 §A's identity
> gives the true max but needs `p^{n−k}`; this needs only `C(n,k)`.
>
> **B. MEASURED AT `n=16, k=8`** (seeded hill climb over `w`; a uniformly random `w` has an empty
> list and no gradient, which stalled the first run at 0):
>
> | `p` | domain | `T=5` (`δ=0.3125`) | `T=6` (`δ=0.3750`) | `T=7` (`δ=0.4375`) |
> |---|---|---|---|---|
> | 97 | `μ_16` | 1 | 6 | 138 |
> | 97 | random | 1–2 | 6 | 142–146 |
> | 257 | `μ_16` | 1 | 4 | **79** |
> | 257 | random | 1 | 3–4 | 63–72 |
>
> > **Lists in the band are small (1–150), and `μ_16` versus generic domains is within search
> > noise** — above at `p=257`, below at `p=97`. **The band reading's prediction is not confirmed
> > here.**
>
> **C. AND HERE IS WHY IT COULD NOT BE.** The mean over random words is exact in closed form,
> `E_w|Λ(w,δ)| = p^{k−n}Σ_{i≤T}C(n,i)(p−1)^i`, so the measurement can be normalised:
>
> | `n=16` | `T=5` | `T=6` | `T=7` |
> |---|---|---|---|
> | mean (`p=257`) | 0.000253 | 0.119 | 43.4 |
> | measured max | 1 | 4 | 79 |
> | **max/mean** | **3956** | **33.7** | **1.82** |
>
> and at the prize, `E_w|Λ| = C(256,T)·p^{T−128}`:
>
> | rung `t` | `δ` | `log₂` mean | `log₂` needed (`2^{127}`) | **`log₂` max/mean required** |
> |---|---|---|---|---|
> | 1 | 0.4960938 | −3.34 | 127 | **130.34** |
> | **2** | **0.4921875** | **−258.37** | 127 | **385.37** |
> | 3 | 0.4882812 | −513.43 | 127 | **640.43** |
> | 4 | 0.4843750 | −768.51 | 127 | 895.51 |
>
> > **The safety side is exactly a max-to-mean bound on the list size, and the ratio it must control
> > is `2^{385}` at the attack's rung. At `n=16` that ratio is `1.8`.** No small-parameter
> > experiment can see the safety side — this is R107's verdict with the number attached.

---

## 1. The consistency check that ties the programme together

At rung `t = 3` — the one the whole attack-side residual is about — the required max-to-mean ratio is
`2^{640.43}`. The crystal gives `max_λ N(λ) ≥ C(128,65) = 2^{124.15}` against a mean of `2^{−513.43}`,
i.e. a ratio of

> **`2^{124.15 + 513.43} = 2^{637.58}` — short of `2^{640.43}` by exactly `2.85` bits.**

That is the programme's number, re-derived from an entirely independent calculation (average list
size over random words) that never mentions ternary vectors, ideal lattices, or the fold. **R83 §4,
R94 §C, R111 §C and this round now agree on `2.85` through four different routes.**

## 2. This corrects my own strategic reading of the previous round

I said the attack side's last `2.85` bits had absorbed ~35 rounds while the safety side — the prize's
real blocker — had nothing. §1 says that framing was wrong:

> **The attack-side residual and the safety-side requirement at rung 3 are the same inequality.**
> Open 111-A is `max_λ N(λ) ≤ 2^{127}`; safety at `δ ≤ 1−ρ−3/n` is `max_w |Λ(w,δ)| ≤ 2^{127}`; and
> `max_λ N(λ)` is exactly the coset-structured part of `max_w |Λ|`.

The two differ only in the quantifier: the attack side asks about **structured** words, the safety
side about **all** words. So the 35 rounds were not spent on the wrong half — they were spent on the
structured case of the right statement. What remains genuinely extra on the safety side is
"no unstructured word beats the crystal", and R117/R118 give the only known mechanism for a large
max (the involution), which is structured.

## 3. What is now measurable and what is not

- **Measurable**: `|Λ(w,δ)|` exactly for any word, at any `(n,k,p)` with `C(n,k)` tractable — up to
  `n=24, k=12` (`C = 2.7×10^6`). The mean is closed-form. So the **max/mean ratio** is measurable at
  small parameters.
- **Not measurable**: the regime that matters. The required ratio grows by `255` bits per rung
  (`log₂ mean` drops by `log₂ p` each time `T` drops by one), so it is `2^{130}` at rung 1 and
  `2^{385}` at rung 2 — while every reachable cell sits at `O(1)`–`O(10^3)`.
- **The right small-parameter question** is therefore not "how big is the list" but **"how fast does
  the max/mean ratio grow with `p` at fixed `δ` and `n`"** — measured here as `219 → 3956` at `T=5`
  going from `p=97` to `p=257`, i.e. roughly `p^{3.0}`. Extrapolating that exponent, rather than the
  list size, is the only small-parameter route to the prize's regime, and it is a much better-posed
  extrapolation than any this programme has attempted.

## 4. Fences

§A is exact and its correctness argument is one line (`n−T ≥ k`), which holds for every radius
tested. §B's numbers are **lower** bounds on `max_w|Λ|` — the best found by 4 restarts × 110
hill-climb steps — so "within search noise" is a statement about the search, not a theorem that the
domains are equivalent; a better search could separate them. The first run of this experiment
reported all zeros; it seeded from uniformly random words, whose lists are empty and whose
single-coordinate neighbours are also empty, so the climb had no gradient. That run is discarded and
the seeded version is reported. §C's mean is exact; the prize rows use
`E = C(256,T)p^{T−128}` with the sub-leading terms dropped, which changes `log₂ mean` by `< 1`. §1's
`2.85` agreement is exact arithmetic given `C(128,65)` and the mean, but both were already known
quantities — the content is that they combine to the same deficit by a different route, not a new
bound. §2 is a correction to a judgement of mine, not to a theorem. §3's `p^{3.0}` is fitted to
**two** points at one cell and should not be trusted as an exponent; it is offered as the right
*quantity* to measure, not as a measured law. **No bound on the prize is proved, and the safety side
still has no theorem above `1−√ρ`. The prize is not proved.**
