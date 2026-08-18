# THE PRIZE — ROUND 319 (computed): **the all-words quantifier is a max-fibre problem, and its fibres are vanishing sums** — a codeword agreeing with `w` on `S` forces `g` triangularly, leaving exactly the two pinned conditions `e_1(S) = λ`, `e_2(S) = ν`, so `|Λ(w)| = \#\{S : (e_1,e_2)(S) = (λ,ν)\}` and **the all-words quantifier is `\max_{(λ,ν)}` of that fibre**; two subsets share a fibre **iff their signed difference is a vanishing sum of `n`-th roots of unity mod `p`** — which is the campaign's own 281-A/B/C object — and **measured exhaustively at `n = 16` over five primes the max fibre is `3` at every generic prime**, with the colliding triples identified explicitly as `\sum_j(-1)^jα^{2j+1} = 0` and `(1-α)\sum_jα^{4j} = 0`, i.e. **universal, characteristic-free** vanishing sums that fold to **zero** in `ℤ[ζ_n]` and are therefore invisible to the relation lattice (which is why R312's "zero ternary relations" and a fibre of `3` coexist without contradiction); the `p = 17` run reproduces `THE_ANSWERS.md`'s `32` against the background `27.7` exactly; and a first attempt — bounding the fibre by **square-root cancellation** — is **refuted in the same round** by the proved rung-1 attack (`2^{243.66} ≫ \sqrt{C(256,129)} = 2^{125.83}`)

**2026-08-18.** Instruction: now attack the all-words quantifier — the single remaining wall after 318.

---

## 1. 319-A — the all-words quantifier, restated exactly

A codeword `c` (deg `< k = 128`) agrees with `w` on `S`, `|S| = s`, iff `Z_S \mid (w - c)`, i.e.

> `w \;=\; Z_S\,g \;+\; c, \qquad \deg Z_S = s,\;\; \deg g ≤ n-1-s,\;\; \deg c < k.`

Matching coefficients from the **top** down, `x^{n-1}` to `x^{s}`, determines `g` **triangularly**
(`g_{n-1-s}` from `w_{n-1}`, then `g_{n-2-s}`, …) — uniquely, given `S` and `w`. What remains are the
`s - k` coefficients `x^{s-1}\dots x^{k}`, and the first two of them are exactly

> `e_1(S) = λ, \qquad e_2(S) = ν`

the `x^{k+1}` and `x^{k}` matches (`Z_S = x^s - e_1x^{s-1} + e_2x^{s-2} - \dots`). Hence:

> **[CORRECTED IN ROUND 320.]** 319-A below is **wrong as a general statement**. The residual
> conditions live on the **complement** `S^c` via `h_m(S) = (-1)^me_m(S^c)` (`m<n`), and the
> `(e_1,e_2)` form holds only for words with top coefficients `(1,-λ,ν)`. Measured gap at
> `n=16, s=9`: max `e_1`-fibre `35` against R125's `715`. See
> `notes/PRIZE_PROOF_ROUND320_20260818.md`. The connectivity lemma of §5–6 **is** verified.

> ### **319-A.** `\;|Λ(w)| \;=\; \#\{\,S ⊂ μ_n : |S| = s,\ e_1(S) = λ,\ e_2(S) = ν\,\}\;` and **the all-words quantifier is exactly `\max_{(λ,ν)}` of the fibre of `S \mapsto (e_1(S), e_2(S))`.** No word remains in the statement — `w` enters only through `(λ,ν)`.

The budget, computed:

| | `C(256,s)` | codomain | average fibre | allowance |
|---|---|---|---|---|
| list, rung 2 (`s = 130`) | `2^{251.628}` | `p^2 = 2^{510}` | `2^{-258.37}` | `2^{127}` |
| MCA, rung 3 (`s = 131`) | `2^{251.572}` | `p^3 = 2^{765}` | `2^{-513.43}` | `2^{127}` |
| rung 1 (`s = 129`) | `2^{251.662}` | `p = 2^{255}` | `2^{-3.34}` | `2^{127}` |

The average fibre is astronomically below `1`. **The whole question is the maximum.**

## 2. A first attempt, and its refutation in the same round

Fourier inversion gives `\#ψ^{-1}(λ,ν) ≤ \max_{(a,b)≠0}\bigl|\sum_{|S|=s} e_p(a\,e_1(S)+b\,e_2(S))\bigr|`,
and square-root cancellation would give `\sqrt{C(256,130)} = 2^{125.814}` — **`1.19` bits under the
allowance.** Tempting, and it would supply exactly half of R135's `124.6`-bit drop.

**It is false.** At rung 1 the same heuristic gives `\sqrt{C(256,129)} = 2^{125.83}`, while the
**proved** attack (318 §0) exhibits `2^{243.66}`. The exponential sum has essentially *no*
cancellation there — because `e_1(S)` is a sum of roots of unity and its fibres are governed by
vanishing sums, not by equidistribution. R125's `μ_n`-fibre bonus is precisely this failure.

> **Recorded as a dead route.** Any argument that treats `(e_1,e_2)` as equidistributed is refuted
> by the campaign's own rung-1 attack, by `118` bits.

## 3. 319-B — what the fibres actually are

Two subsets `S, S'` of the same size lie in the same `e_1`-fibre iff

> `\sum_{x∈S} x - \sum_{x∈S'} x \;=\; \sum_i ε_i α^i \;≡\; 0 \pmod p, \qquad ε := \mathbf 1_S - \mathbf 1_{S'} ∈ \{0,\pm1\}^{n}.`

> ### **319-B.** The fibre structure of the all-words problem **is** the vanishing-sums problem: two subsets collide iff their signed difference is a ternary vanishing sum of `n`-th roots of unity mod `p`. That is 281-A/B/C's object, and it is the same object the relation lattice `(p,\,ζ-α) ⊂ ℤ[ζ_{256}]` was built to search.

## 4. 319-C — measured exhaustively at `n = 16`

`experiments/prize_round319_allwords_fibre_20260818.py`, all `C(16,s)` subsets, five primes:

| `p` | `\log_2 p` | `s` | `C(16,s)` | `C/p^2` | **max fibre** |
|---|---|---|---|---|---|
| 17 | 4.09 | 10 | 8008 | 27.71 | **32** at `(0,0)` |
| 97 | 6.60 | 10 | 8008 | 0.851 | 5 |
| 1153 | 10.17 | 9/10/11 | — | 0.006 | **3** |
| 12289 | 13.59 | 9/10/11 | — | 0.0001 | **3** |
| 65537 | 16.00 | 9/10/11 | — | 0.0001 | **3** |

- **`p = 17` reproduces `THE_ANSWERS.md` exactly**: max `32` against the background `C(16,10)/p^2 =
  27.7`, confirming R122's "35" as a small-`p` artefact. Independent re-derivation.
- **At every generic prime the max fibre is `3`** — flat in `p`, including at `p = 65537`, the design
  scaling where R312 measured **zero** ternary relations in the relation lattice.

### The size-3 fibres, identified

Inspecting one maximal fibre at `p = 65537` and taking pairwise differences gives, every time,
weight-8 vectors with alternating signs:

> `α - α^3 + α^5 - α^7 + α^9 - α^{11} + α^{13} - α^{15} \;=\; α\dfrac{1-α^{16}}{1+α^{2}} \;=\; 0`
> `(1-α)(1 + α^4 + α^8 + α^{12}) \;=\; (1-α)\dfrac{1-α^{16}}{1-α^{4}} \;=\; 0`

> ### **319-C.** These are **universal** vanishing sums — geometric series over cosets of the subgroups of `μ_n`. They hold for **every** `p`, in characteristic zero, and they **fold to the zero vector** in `ℤ[ζ_n] = ℤ[x]/(x^{n/2}+1)`. That is why R312's "zero ternary relations" and a persistent fibre of `3` coexist with no contradiction: **the relation lattice sees only the char-`p` enlargement, because the universal part has been divided out by construction.**

## 5. 319-D — the corrected split, and where it lands

> ### **319-D.** `\;\max\text{-fibre} \;=\; (\text{universal, characteristic-free part}) \;\times\; (\text{char-}p\text{ enlargement}).`
>
> - **Universal part** — cosets of `μ_n`'s subgroups, `p`-independent, classified in char 0 by
>   281-A/B (antipodal, two lines). At `|S|` fixed this is **one layer of the antipodal cube**,
>   `\max_j C(127,j) = C(127,63) = 2^{123.17}` — **`3.83` bits under the allowance `2^{127}`** (318-A).
> - **Char-`p` enlargement** — 281-C's sparse `𝔭`-divisibility, i.e. a nonzero ternary vector of the
>   relation lattice: decided by **one `2^{28.63}`-node certified enumeration** (317-B), heuristically
>   empty with a **`53`-bit** margin (312-B, `(3/4)^{128} = 2^{-53.12}`).

So the all-words quantifier — listed in `THE_ANSWERS.md` as the single remaining `[OPEN]` wall —
**splits into one piece the campaign has already proved unconditionally and one piece it has already
costed.** Attacking it walks into the same computation for the third time (318-D was the second).

---

## 6. What is genuinely still missing

Being precise, because the split above is a *reduction*, not a proof:

1. **Connectivity.** 319-D treats the fibre as generated by *minimal* swaps. That the whole fibre is
   so generated needs the vanishing sum `S △ S'` to **decompose** into minimal universal ones. 281-B's
   "two lines" should give it; **it is not written.** This is the load-bearing gap.
2. **The `e_2` cut.** The universal bound `C(127,63)` is one layer of the `e_1`-cube; the `e_2`
   condition cuts it further. Measured at `n=16` the cut is severe (`3` against a cube layer of
   `C(7,3) = 35`), so the bound is **loose in our favour** — but by an unquantified amount.
3. **`n = 16 → 256`.** The measured `3` is one data point. The universal orbit's growth law has not
   been measured at `n = 32` or `64`, and the `2^{123.17}` figure is a bound, not the measured orbit.

---

## Fences

- §2's refutation is the round's most reliable content: **square-root cancellation is false here**,
  and the campaign's own rung-1 attack proves it by `118` bits.
- §4 is exhaustive and exact at `n = 16` (all `C(16,s)` subsets, integer arithmetic). It is
  **one length**, and `n = 16` has `8` antipodal pairs against `128` — the extrapolation to the prize
  is structural, not numerical.
- §5's split is a **reduction with an unwritten connectivity lemma** (§6.1). Until that is written,
  319-D is a statement about how the pieces relate, not a proof that they exhaust.
- `C(127,63) = 2^{123.17}` bounds the universal part **at one layer**; the `e_2` cut makes it loose,
  and no attempt was made to make it tight.
- 312-B remains a heuristic count, not a bound.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the last wall has a shape now: the all-words quantifier is a
max-fibre problem, its fibres are vanishing sums, the characteristic-free part is `3.83` bits under
the allowance, and the only enlargement is the char-`p` one the relation lattice was built to
certify — **the same `2^{28.63}` nodes, for the third time.** What is missing is one connectivity
lemma, and it is now the single named item.
