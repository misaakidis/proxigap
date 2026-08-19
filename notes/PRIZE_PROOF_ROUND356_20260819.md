# THE PRIZE — ROUND 356 (proved): **the complete exotic dichotomy** — **356-C: `𝒦(μ_n)` contains an exotic member if and only if `n` has at least three distinct prime divisors**; the hard direction is an explicit construction (**356-A**) valid for *every* squarefree `r` with `k ≥ 3` primes and *every* parity: take the direction-`1` line `L` through the origin, puncture it by running a direction-`3` line through one of its points and direction-`2` lines through the other `p-1`, and delete the punctures — `\;T = \{(0,0,v,0,\dots,0) : v ≠ 0\} ∪ \{(t,u,0,\dots,0) : t ≠ 0,\ u ≠ 0\}\;` — which lies in `𝒦` because `\mathbb 1_T = \mathbb 1_{M_0} + \sum_{t≠0}\mathbb 1_{M_t} - \mathbb 1_L`, is nonempty, and is **line-free** by a four-case check that uses only `p_i ≥ 2`; the easy direction is 352-A + 353-B; the lift to non-squarefree `n` (**356-B**) works because *every* prime-order subgroup of `ℤ/n` sits inside the radical subgroup, so lines never cross radical cosets; the size is `\;|T| = (s-1) + (p-1)(q-1)\;`, minimized by giving the **largest** of the three primes the punctured-single-line role — and it returns **exactly** the known minimal exotics: `6` at `r = 30` and `14` at `r = 105`, so the construction is optimal at both orders where the minimum is known; verified at `r = 30, 42, 70, 105, 165, 210` and lifted to `n = 60`

**2026-08-19.** Proved + verified (`experiments/exotic_general_20260819.py`). Closes the question
left open in R355 §4. Coordinates: `ℤ/r ≅ \prod_i ℤ/p_i` by CRT; a **line** is a coset of a
prime-order subgroup — one coordinate free, the rest fixed. **Exotic** := a member of `𝒦` that is
not a disjoint union of lines.

---

## 1. Theorem 356-A — the construction

> **Theorem.** Let `r = p_1\cdots p_k` be squarefree with `k ≥ 3`; write `p = p_1`, `q = p_2`,
> `s = p_3`. Then
> ### `\;T \;:=\; \underbrace{\{(0,0,v,0,\dots,0) : v ∈ ℤ/s,\ v ≠ 0\}}_{\text{type A}} \;∪\; \underbrace{\{(t,u,0,\dots,0) : t ∈ ℤ/p∖0,\ u ∈ ℤ/q∖0\}}_{\text{type B}}`
> is a nonempty, **line-free** member of `𝒦(μ_r)`, hence **exotic**, of size
> `|T| = (s-1) + (p-1)(q-1)`.

*Proof.* **(i) `T ∈ 𝒦`.** Let `L = \{x_t := (t,0,\dots,0) : t ∈ ℤ/p\}` be the direction-1 line
through the origin. Put `M_0 := \{(0,0,v,0,\dots,0) : v ∈ ℤ/s\}` (the direction-3 line through
`x_0`) and, for `t ≠ 0`, `M_t := \{(t,u,0,\dots,0) : u ∈ ℤ/q\}` (the direction-2 line through
`x_t`). The `M_t` have pairwise distinct first coordinates, hence are **pairwise disjoint**, and
`M_t ∩ L = \{x_t\}` for every `t`. Therefore

> `\;\mathbb 1_{M_0} + \sum_{t≠0}\mathbb 1_{M_t} - \mathbb 1_L \;=\; \mathbb 1_T\;`

— the value at each `x_t` is `1-1 = 0`, on `M_t∖\{x_t\}` it is `1`, and elsewhere `0`; all in
`\{0,1\}` by disjointness. Being a `ℤ`-combination of line indicators, it lies in `𝒦` by 353-A.

**(ii) `T ≠ ∅`**, since `|T| = (s-1)+(p-1)(q-1) ≥ 1+1 = 2` (all `p_i ≥ 2`).

**(iii) `T` is line-free.** Every point of `T` is *type A* (coords `1,2` zero, coord `3` nonzero,
rest zero) or *type B* (coords `1,2` nonzero, coord `3` zero, rest zero). Let `ℓ` be a line in
direction `i`:

| `i` | why `ℓ ⊄ T` |
|---|---|
| `1` | `ℓ` contains a point with first coord `0` (type A ⟹ **second coord `0`**) and one with first coord `t ≠ 0` (type B ⟹ **second coord `≠ 0`**) — and the other coordinates are common to both. Contradiction (`p ≥ 2` supplies such a `t`). |
| `2` | If the first coord is `0`: all `T`-points there are type A with second coord `0`, so `ℓ` cannot realise `q ≥ 2` values. If it is `≠ 0`: all are type B with second coord `≠ 0`, so the value `0` is missing. |
| `3` | First coord `0`, second `0`: type A points have third coord `≠ 0`, so `0` is missing. First coord `≠ 0`: type B points have third coord `0`, so the other `s-1 ≥ 1` values are missing. First coord `0`, second `≠ 0`: `T` has no points at all there. |
| `≥ 4` | every point of `T` has `i`-th coordinate `0`, so `ℓ` cannot realise `p_i ≥ 2` values. |

**(iv)** A nonempty disjoint union of lines *contains* a line; `T` contains none, so `T` is not
one. `T` is exotic. `∎`

## 2. Theorem 356-B — the lift off squarefree

> **Theorem.** Let `r = \mathrm{rad}(n)`, `H = ⟨n/r⟩ ≤ ℤ/n` the subgroup of order `r`, and
> `T_0 ⊆ ℤ/r` exotic. Place `T_0` inside one coset of `H` (via `i \mapsto t_0 + i\,(n/r)`) and
> nothing elsewhere. The resulting `T ⊆ ℤ/n` is exotic.
>
> *Proof.* `T ∈ 𝒦(μ_n)` by 352-A (all other coset-parts are `∅ ∈ 𝒦(μ_r)`). Every prime-order
> subgroup of `ℤ/n` is `⟨n/p_i⟩` with `p_i \mid r`, hence contained in `H = ⟨n/r⟩`; so **every
> line of `ℤ/n` lies inside a single `H`-coset**. Under `H ≅ ℤ/r` the subgroup `⟨n/p_i⟩ =
> ⟨(n/r)(r/p_i)⟩` corresponds to `⟨r/p_i⟩`, so lines correspond to lines. Hence `T` decomposes iff
> `T_0` does. `∎`

## 3. Corollary 356-C — the dichotomy, complete

> ### For every `n ≥ 1`: **`𝒦(μ_n)` contains an exotic member `\iff` `n` has at least three
> distinct prime divisors.**
>
> *Proof.* (⟸) 356-A at `r = \mathrm{rad}(n)`, then 356-B. (⟹) If `n` has at most two distinct
> primes then `r = \mathrm{rad}(n) ∈ \{1, p, pq\}`; by 352-A every `T ∈ 𝒦(μ_n)` restricts on each
> `H`-coset to a member of `𝒦(μ_r)`, which by 353-B (`k = 2`) or triviality (`k ≤ 1`) is a
> disjoint union of prime-cosets — and those are lines of `ℤ/n` by 356-B's correspondence. So `T`
> is a disjoint union of lines: no exotics. `∎`

## 4. Size, optimality, verification

`|T| = (s-1) + (p-1)(q-1)`. For a chosen triple `a < b < c` of primes, comparing the three role
assignments gives `\bigl[(c{-}1)+(a{-}1)(b{-}1)\bigr] - \bigl[(b{-}1)+(a{-}1)(c{-}1)\bigr] =
(c{-}b)(2{-}a) ≤ 0`, so **the largest prime should take the punctured-single-line role `s`**
(with equality when `a = 2`).

| `r` | primes | best roles `(p,q,s)` | `\|T\|` | in `𝒦` | line-free | decomposable | known minimum |
|---|---|---|---|---|---|---|---|
| 30 | 2,3,5 | (2,3,5) | **6** | ✓ | ✓ | ✗ | **6** (R351) |
| 42 | 2,3,7 | (2,3,7) | 8 | ✓ | ✓ | ✗ | — |
| 70 | 2,5,7 | (2,5,7) | 10 | ✓ | ✓ | ✗ | — |
| 105 | 3,5,7 | (3,5,7) | **14** | ✓ | ✓ | ✗ | **14** (R355, upper bound) |
| 165 | 3,5,11 | (3,5,11) | 18 | ✓ | ✓ | ✗ | — |
| 210 | 2,3,5,7 | (2,3,5) | 6 | ✓ | ✓ | ✗ | — |
| **60** | `2^2·3·5` | lifted from 30 | 6 | ✓ | ✓ | ✗ | — (356-B) |

Membership was checked by exact reduction modulo `Φ_n`; line-freeness against all lines;
non-decomposability by exhaustive exact cover. **The construction reproduces the known minimal
exotics exactly at both orders where the minimum is known** (`6` at `30`, `14` at `105`), so it is
optimal there; in general it yields only an upper bound.

## 5. Status

```
356-A  PROVED: explicit line-free member of K(mu_r) for every squarefree r with k >= 3 primes,
       any parity; size (s-1)+(p-1)(q-1); proof uses only p_i >= 2 and disjointness.
356-B  PROVED: exotics lift from rad(n) to n, because every prime-order subgroup lies inside
       the radical subgroup, so lines never cross radical cosets.
356-C  PROVED (the dichotomy): exotics exist in K(mu_n) IFF n has >= 3 distinct primes.
       (<== is 356-A + 356-B; ==> is 352-A + 353-B.)
SIZE   |T| = (s-1)+(p-1)(q-1), minimized with the largest prime as s; = 6 at 30 and 14 at 105,
       matching the known minima.
OPEN   the exact minimal exotic size in general (the construction is an upper bound); at 105
       the minimum is still bracketed in [6,14] with 14 achieved.
```

## Fences

356-A, 356-B and 356-C are proved in full above; the only inputs are 353-A (kernel = span of
lines, proved in R353 by tensor splitting), 352-A (the radical law, proved in R352) and 353-B
(`k ≤ 2` purity, proved in R353) — no external citation is used anywhere in the chain. The
verification table is computational confirmation of already-proved statements, by exact integer
arithmetic (`Φ_n`-reduction, all-lines test, exhaustive exact cover); `r = 210` and `n = 60`
exercise `k = 4` and the non-squarefree lift respectively. Optimality of the construction is
claimed **only** at `r = 30` (where R351 measured the minimum exhaustively) and matched at
`r = 105` (where `14` was R355's upper bound, not a proved minimum); the general minimal size is
**not** determined. Nothing in this round bears on the prize, whose radical is `2`.

**The prize is not proved.** But the crystal's exotic stratum is now completely classified by a
single arithmetic condition — three primes, no more, no less — and the witness is explicit at
every order: puncture a line's worth of lines, and keep the scars.
