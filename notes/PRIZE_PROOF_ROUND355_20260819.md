# THE PRIZE — ROUND 355 (settled): **exotics DO exist at `r = 105 = 3\cdot5\cdot7`** — the odd three-prime case is closed with an explicit, minimal, triply-verified certificate of size **14**, and the general mechanism is now visible: R354's bonus lemma (*the three-term shape `L_i + L_j - L_k` needs `p_k = 2`*) was correct but is **not** an obstruction — the true mechanism uses `p_k + 1` terms, **puncture `p_k` lines and let their punctures be a line of the remaining direction**; at `r = 30` that is `2+1 = 3` terms (size `6`), at `r = 105` it is `3+1 = 4` terms: `\;L_c(7) + L_b(5) + L_b'(5) - L_a(3) = 14\;`, with the three punctures `\{20,55,90\}` **being** the `a`-line exactly; the witness is verified three independent ways — membership in `𝒦` by exact cyclotomic reduction, **line-freeness** (hence exotic a priori), and non-decomposability by exact cover — and is a **minimal vanishing set** (its only nonempty vanishing subset is itself); exotics at `105` are moreover **abundant**, appearing in the first `15` feasible samples of the R354 slice construction; so the crystal's exotic stratum is a genuine three-prime phenomenon and **not** a two-adic accident

**2026-08-19.** Computed + certified (`experiments/odd_exotic_105_20260819.py`,
`experiments/exotic105_certificate_20260819.py`). Settles the question left open in R354 §4.
Coordinates: `ℤ/105 ≅ ℤ/3 × ℤ/5 × ℤ/7` by CRT, `j \mapsto (j\bmod3,\,j\bmod5,\,j\bmod7)`; a
**line** is a coset of a prime-order subgroup (i.e. one coordinate free, the other two fixed).

---

## 1. The certificate

> ### `\;T = \{0, 13, 15, 30, 34, 41, 45, 60, 62, 75, 76, 83, 97, 104\} ⊂ ℤ/105,\qquad |T| = 14.`
>
> In CRT coordinates `T` is
> `\{(0,0,c) : c ≤ 5\} \;∪\; \{(1,b,6) : b ≥ 1\} \;∪\; \{(2,b,6) : b ≥ 1\}`.

| check | method | result |
|---|---|---|
| `T ∈ 𝒦(μ_{105})`, i.e. `\sum_{j∈T}ζ_{105}^{\,j} = 0` | exact reduction mod `Φ_{105}`, integer arithmetic | **true** |
| **line-free** (contains no full prime-coset) | all `71` lines tested | **true** — hence exotic *a priori* |
| **non-decomposable** | exact cover by disjoint lines, exhaustive | **true** (no partition exists) |
| **minimal** vanishing set | meet-in-the-middle over all `2^{14}` subsets | **true** — the only nonempty vanishing subset is `T` itself |

## 2. The mechanism — and the correct reading of R354's lemma

> ### `\;\mathbb 1_T \;=\; \underbrace{\mathbb 1_{L_c}}_{7\ \text{pts}} \;+\; \underbrace{\mathbb 1_{L_b}}_{5} \;+\; \underbrace{\mathbb 1_{L_b'}}_{5} \;-\; \underbrace{\mathbb 1_{L_a}}_{3} \;=\; 14\ \text{points},`
>
> with `L_c` the `c`-line at `(a,b) = (0,0)`, `L_b` the `b`-line at `(a,c) = (1,6)`, `L_b'` the
> `b`-line at `(2,6)`, and `L_a` the `a`-line at `(b,c) = (0,6)`. The three subtracted points are
> `\{20, 55, 90\}` — **exactly the `a`-line** — and each lies on a different one of the three
> added lines. Every entry lands in `\{0,1\}` because each added line is punctured exactly once.

**The general mechanism.** Choose a direction `k`. Take a line `L_k` in direction `k`, with its
`p_k` points `x_1,\dots,x_{p_k}`. Through each `x_i` take a line `M_i` in some direction `≠ k`,
the `M_i` pairwise disjoint. Then

> `\;\mathbb 1_{\bigcup_i (M_i \setminus \{x_i\})} \;=\; \sum_i \mathbb 1_{M_i} \;-\; \mathbb 1_{L_k}\;` — a `0/1` member of `𝒦` with `p_k + 1` terms.

At `r = 30` the smallest prime is `2`, so two punctured lines suffice: `3` terms, size
`5 + 3 - 2 = 6` (R353-C). At `r = 105` the smallest prime is `3`, so **three** punctured lines are
needed: `4` terms, size `7 + 5 + 5 - 3 = 14`. **R354's bonus lemma is untouched** — it says only
that the *three-term* shape forces `p_k = 2`, which is true; what it does **not** imply, and what
this round settles, is that odd orders lack exotics. They do not.

**Why two primes still cannot do it.** With `k` the only remaining direction, the punctured lines
`M_i` must all lie in the *one* other direction, and then `\bigcup_i(M_i∖\{x_i\})` is a product
set that re-partitions into lines — decomposable. This is 353-B in another guise, and it is why
the phenomenon starts at exactly three primes, for every parity.

## 3. Abundance

The witnesses were produced by the R354-A slice construction (`a`-direction of size `3`, so
`M ↔ (A, N_1, N_2)` with `N_i` additive `\{-1,0,1\}` on `5×7`): **the first `15` feasible
`(N_1,N_2)` pairs already yielded `3` line-free members** (sizes `33, 34, 33`), each verified in
`𝒦` and non-decomposable, and each a minimal vanishing set. Exotics at `105` are not scarce
objects requiring a search — they are typical once the construction is fed compatible slices, and
the size-`14` witness came from a systematic sweep over small-support slice pairs.

## 4. What is settled, and what is not

```
SETTLED   exotics exist at r = 105 (all primes odd): explicit size-14 minimal certificate,
          verified in K exactly, line-free, non-decomposable, minimal.
SETTLED   the mechanism: puncture p_k lines, their punctures forming a line of direction k;
          (p_k + 1) terms.  r = 30: 3 terms, size 6.  r = 105: 4 terms, size 14.
SETTLED   R354's bonus lemma stands but does not obstruct odd orders -- it constrains only the
          three-term shape.
NOT       the exact minimum exotic size at 105.  14 is an UPPER BOUND from a sweep over slice
SETTLED   pairs of support <= 22; sizes 3, 5, 7 are cosets, so the minimum lies in [6, 14].
NOT       a general theorem "exotics exist for every r with >= 3 prime factors" -- the
SETTLED   construction above needs the M_i to be pairwise disjoint and the result to be
          line-free, which was checked here at 30 and 105, not in general.
```

## Fences

The certificate's three checks are independent and exact: membership by integer reduction modulo
`Φ_{105}` (no floating point, and independent of the structure theory of 352–354), line-freeness
by testing all `71` lines, non-decomposability by exhaustive exact cover, minimality by
meet-in-the-middle over all `2^{14}` subsets. The signed-line identity of §2 is displayed and was
verified entry by entry. §2's "general mechanism" is stated as a construction and verified at
`r = 30, 105`; it is **not** proved to produce a line-free (hence exotic) set for every `r` with
three or more primes — the disjointness of the `M_i` and the absence of stray lines must be
checked per instance, and §4 records this. The abundance claim in §3 is an observation about one
sampling procedure, not a density statement about `𝒦`. The minimum exotic size at `105` is
**not** determined (bracketed in `[6,14]`). Nothing in this round bears on the prize, whose radical
is `2` and whose crystal was closed in R353.

**The prize is not proved.** But the odd three-prime case is: exotics are a three-prime
phenomenon, not a two-adic one — puncture three lines, and let their scars be the fourth.
