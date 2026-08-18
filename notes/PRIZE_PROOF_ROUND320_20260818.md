# THE PRIZE — ROUND 320 (computed): **R125's family derived from first principles — the free condition is the COMPLEMENT PRODUCT, and it is a `ℤ/n` condition, not an `𝔽_p` one** (`h_m(S) = (-1)^me_m(S^c)` for `m < n`, because `\prod_{x∈μ_n}(1-xt) = 1-t^n`; at rung 1 the single residual condition is `e_{|S^c|}(S^c) = \prod_{x∈S^c}x ∈ μ_n`, hence a fibre of exactly `C(n,s)/n` — **verified: `16` distinct values, each with fibre exactly `715`, and `|Λ| = 715` for `w = x^{15}+x^8` at three primes against `0` for a random word**); **319-A is corrected** — the residual conditions are *not* `(e_1(S), e_2(S))` in general, they live on the **complement**; the connectivity lemma **is** verified where it applies (max `e_1`-fibre `35 = C(7,4)` and `56 = C(8,5)`, the unpaired part `Q` invariant, and the only deviation is at `p = 1153` where char-`p` relations exist); and an attempted extension to rung 2 **predicted `≈500` and measured `1` — refuted by its own test**

**2026-08-18.** Instruction: brainstorm and continue in the most promising directions. The named
item from 319 was the connectivity lemma; pursuing it produced one derivation, one correction and
one refutation.

---

## 1. 320-A — the identity that runs everything

For `S ⊂ μ_n`, `\;\sum_m h_m(S)t^m = \prod_{x∈S}(1-xt)^{-1}`, and `\prod_{x∈μ_n}(1-xt) = 1-t^n`, so

> `\displaystyle \sum_m h_m(S)\,t^m \;=\; \frac{\prod_{x∈S^c}(1-xt)}{1-t^n} \;\;\Longrightarrow\;\; \boxed{\,h_m(S) \;=\; (-1)^m e_m(S^c)\quad (m<n).\,}`

> ### **320-A.** The residual conditions of the interpolation live on the **complement** `S^c`, not on `S`. That matters because `|S^c| = n-s` is *small* (`126` at the prize, `7` at `n = 16`) — and because the **top** symmetric function of a set of `n`-th roots of unity is its **product, which lies in `μ_n`.**

## 2. 320-B — R125's family, derived and verified

Solving `w = Z_S g + c` triangularly from the top, with `w` monic of degree `n-1`, gives
`g_{(n-1-s)-i} = h_i(S)`, and the single residual condition at rung 1 (`s = k+1`) sits at `x^k`:

> `h_{n-1-k}(S) \;=\; w_k \quad\Longleftrightarrow\quad e_{|S^c|}(S^c) \;=\; \prod_{x∈S^c}x \;=\; \text{const}.`

At `n = 16, k = 8, s = 9`: `|S^c| = 7`, the condition is `\prod_{x∈S^c}x = 1`. Measured:

| test | result |
|---|---|
| distribution of `\prod_{x∈S^c}x` over all `C(16,9) = 11440` subsets | **exactly 16 distinct values, each with fibre exactly 715** |
| is the value always in `μ_{16}`? | **yes** |
| `|Λ|` for `w = x^{15}+x^8` at agreement 9, `p = 65537 / 12289 / 1153` | **715 / 715 / 715 distinct codewords** |
| `|Λ|` for a random word, same parameters | **0** |

> ### **320-B.** R125's family is exactly `\{S : \prod_{x∈S^c}x = \text{const}\}`, of size `C(n,s)/n`, and the condition is `\;\sum_{i∈S^c} i ≡ \text{const} \pmod n\;` — **linear in the exponents over `ℤ/n`**. That is why it is free: it costs `\log_2 n = 8` bits instead of `\log_2 p = 255`. `2^{243.66} = C(256,129)/256` is this, at the prize.

> ### **320-C — why the bonus is one-shot, derived.** Only the **top** symmetric function `e_{|S^c|}(S^c)` is a product of roots of unity and hence `μ_n`-valued. Every lower `e_j(S^c)` is a sum of products and ranges over `𝔽_p`. `THE_ANSWERS.md` observed "one free condition = one rung"; this is the reason.

## 3. Corrections

**319-A is wrong as stated.** It claimed `|Λ(w)| = \#\{S : (e_1(S),e_2(S)) = (λ,ν)\}` for all words.
The correct statement is 320-A/B: the conditions are on `S^c`, and the `(e_1,e_2)` form in
`THE_ANSWERS.md` is for words with top coefficients `(1,-λ,ν)` specifically. The measured gap is
large — at `n = 16, s = 9` the max `e_1`-fibre is `35` while R125's fibre is `715`, a factor `20`.

**And an attempted extension is refuted by its own test.** Carrying 320-A to rung 2 (`s = 10`,
`|S^c| = 6`) suggested that `h_7(S) = -e_7(S^c) ≡ 0` is automatic, leaving only the `μ_n`-valued
product and a fibre of `C(16,10)/16 ≈ 500`. **Measured: `1`** (three constructed words), with `0` for
a random word and `0` for R125's word. The index bookkeeping is wrong somewhere and the campaign's
own statement — two genuine conditions at rung 2, one costing the full `\log p` — is what the data
supports. **Recorded as refuted, not repaired.**

## 4. What survives of 319 — the connectivity lemma, verified

The lemma (from the prime-power classification of vanishing sums of roots of unity: for `n = 2^v`
every non-negative vanishing sum is a non-negative combination of antipodal pairs) says: if
`e_1(S) = e_1(S')` and there are no char-`p` relations, then `S∖S'` and `S'∖S` are each **unions of
antipodal pairs**, so the unpaired part `Q` is a fibre invariant and the fibre is one layer of a cube.

Measured exhaustively at `n = 16`:

| `p` | `s` | max `e_1`-fibre | prediction `C(n/2-|Q|,(s-|Q|)/2)` | `Q` invariant? |
|---|---|---|---|---|
| 65537 | 9 | **35** | `C(7,4) = 35` ✓ | **yes** |
| 65537 | 10 | **56** | `C(8,5) = 56` ✓ | yes |
| 12289 | 9 | **35** | 35 ✓ | yes |
| **1153** | 9 | **36** | 35 ✗ **by exactly one** | — |

> ### **320-D.** The connectivity lemma is exact at every prime **above** the design scaling, and the *only* deviation is at `p = 1153`, where `3^8/p = 5.7` char-`p` relations are expected. **The char-0 / char-`p` split of 281-B/C is visible directly in the fibre data, and it is worth exactly one element at `n = 16`.**

---

## 5. Where this leaves the all-words attack

- The conditions are complement conditions (320-A). The complement is **small** (`126` of `256`),
  which is a much better object to enumerate over than `S`.
- Exactly one condition is free, and it is a `ℤ/n` linear condition on exponents (320-B/C).
- The fibre structure under the *remaining* `𝔽_p` conditions is governed by vanishing sums, and the
  char-0 part is classical and verified (320-D).
- **Not yet known:** the correct residual-condition bookkeeping at rung 2. §3's refutation says the
  naive index count is wrong; until it is redone correctly, 319's reduction of the all-words
  quantifier does not stand.

## Fences

- **320-A/B/C are derived and verified** (`n = 16`, exhaustive, three primes, plus a direct
  list-count for `w = x^{15}+x^8` giving `715` and for a random word giving `0`).
- **319-A is retracted.** The `(e_1,e_2)` framing is not the general case.
- **§3's rung-2 extension is refuted** by direct measurement (`predicted ≈500, measured 1`). It is
  recorded as a failure, not fixed.
- 320-D is `n = 16` only; the lemma's proof rests on the classical prime-power classification of
  vanishing sums, which is cited from memory and **not checked against a source this round**.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** This round bought one thing solidly — **the free condition is the
complement product, a `ℤ/n` condition worth `8` bits against `255`** — and cost two: 319-A's framing
and a rung-2 prediction that its own test destroyed.
