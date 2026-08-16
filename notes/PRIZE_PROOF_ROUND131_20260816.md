# THE PRIZE — ROUND 131: R125 §C stands; the subagent's `gcd` correction is wrong, and the true refinement is about *how many* class sizes there are
**2026-08-16.** The subagent proposed that R125 §C's `1/n` bonus is really `n/gcd(b,n)`, flagging it
as falsifiable at `n ≤ 20` and untested. Tested: **the correction is wrong**, and the reason it is
wrong identifies the right statement.

> **A. MEASURED.** `max_{c}|Λ(x^{n−1}+c·x^k, δ)|` at the `j=1` rung, `b = n−k−1`:
>
> | `n` | `k` | `b` | `gcd(b,n)` | `C(n,b)/n` (R125) | `C(n,b)·gcd/n` (proposed) | **measured** |
> |---|---|---|---|---|---|---|
> | 16 | 8 | 7 | 1 | **715** | 715 | **715** |
> | 12 | 6 | 5 | 1 | **66** | 66 | **66** |
> | 16 | 7 | 8 | 8 | 804.38 | 6435 | **810** |
> | 16 | 9 | 6 | 2 | 500.50 | 1001 | **504** |
> | 16 | 11 | 4 | 4 | 113.75 | 455 | **116** |
> | 12 | 5 | 6 | 6 | 77.00 | 462 | **80** |
>
> **The proposed `C(n,b)·gcd(b,n)/n` overshoots by up to `8×`. R125's `C(n,b)/n` is right.**
>
> **B. WHY, AND WHAT THE RIGHT REFINEMENT IS.** `∏_{u∈B}u = α^{Σ_{i∈B}i}`, and the cyclic shift
> `B ↦ B+1` moves the exponent sum by `b`. So the shift acts on `ℤ/n` by `s ↦ s+b`, and the class
> sizes are **constant on cosets of `⟨b⟩`** — verified `True` in all 8 cells. But the *image* of
> `B ↦ Σ` is all of `ℤ/n` (a single transposition `i ↦ j` changes the sum by `j−i`, arbitrary).
>
> > **`gcd(b,n)` bounds the number of DISTINCT class sizes, not the bonus.** The proposed correction
> > confuses the orbit of one value under shifts with the image of the whole map.
>
> | `n, b` | `16,8` | `16,7` | `16,6` | `16,4` | `12,6` | `12,5` | `20,9` | `20,8` |
> |---|---|---|---|---|---|---|---|---|
> | `gcd(b,n)` | 8 | 1 | 2 | 4 | 6 | 1 | 1 | 4 |
> | # distinct class sizes | 4 | **1** | 2 | 3 | 4 | **1** | **1** | 3 |
> | max vs `C(n,b)/n` | 810 / 804.38 | **715 / 715** | 504 / 500.50 | 116 / 113.75 | 80 / 77 | **66 / 66** | **8398 / 8398** | 6310 / 6298.5 |

---

## 1. The clean statement

> **When `gcd(b,n) = 1` the cyclic shift acts transitively on `ℤ/n`, so *every* class has exactly
> `C(n,b)/n` members and the family size is exact.** When `gcd(b,n) = g > 1` there are at most `g`
> distinct class sizes and the max exceeds `C(n,b)/n` by a small amount forced by `n ∤ C(n,b)`.

That is why `715`, `66` and `8398` came out as exact integers in R124/R125 and the `gcd > 1` cells
did not: those three all have `gcd(b,n) = 1`.

**At the prize the clean case holds.** At the `j=1` rung, `b = n−k−1 = 127` and `gcd(127,256) = 1`,
so all `256` classes are exactly equal and the family is exactly `C(256,127)/256 = 2^{244.66}`. The
proposed correction would have applied only at rungs where `gcd(b,n) > 1`, and would have been wrong
there too.

## 2. Note on the exchange

This is a correction to a correction, and it is worth recording as such: the subagent's structural
instinct (that the cyclic shift governs the invariant's image) was right and is what produces §B's
equivariance; only the conclusion drawn from it was wrong. The claim came flagged as untested and
falsifiable at `n ≤ 20`, which is exactly how it should have come, and testing it took one
computation.

## 3. Fences

§A's measured column maximises over `c ∈ μ_n ∪ {0,1}` in the word `x^{n−1}+c·x^k` at one prime per
cell (the smallest prime `≡ 1 mod n` above `400n`), so it is a **lower** bound on
`max_w|Λ|` — but it matches `C(n,b)/n` exactly in the three `gcd = 1` cells, and R124's independent
best-improvement search over arbitrary words also topped out at `715` at `n=16, k=8`, so the
identification is solid there. §B's equivariance is exact combinatorics, verified by direct
enumeration of all `C(n,b)` subsets in all 8 cells. The bound "# distinct sizes `≤ gcd`" is observed
(measured 4, 2, 3, 4, 3 against `gcd` 8, 2, 4, 6, 4) — the further collapse is presumably from
`B ↦ −B`, which I have not checked. **No bound on the prize is affected. The prize is not proved.**
