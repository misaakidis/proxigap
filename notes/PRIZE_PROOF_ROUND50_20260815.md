# THE PRIZE, RIGOROUSLY — ROUND 50: R-C mod `p` is FALSE, with an explicit witness — and the failure is localised
**2026-08-15.** R49 registered a Bieberbach-style uniformity in `n` as the missing proof shape. It is
achievable, and achieving it immediately produced a **counterexample**. The mod-`p` form of
Theorem R-C — the corpus's `harith_conf`, measured `96/96` and carried as the smallest open rigidity
statement — **is false as stated.**

> **Witness.** At `p = 257`, `n = 256`, `w = 4`:
>
> > **`S = {17, 58, 115, 164, 172, 245} ⊂ μ_256 ⊂ F_257^×`**
> >
> > `p_1(S) = p_2(S) = p_3(S) = p_4(S) = 0 (mod 257)`, `|S| = 6`, and `d₀ = 8`.
>
> Six elements, invisible to the first four reflections, **not a coset**, and strictly below the
> crystal scale. It is the root set of `X^6 + X + 111`.
>
> **The failure is confined to the degenerate regime.** `257 = 2^8 + 1` is a Fermat prime, so
> `μ_256` *is* the whole group `F_257^×` and `n = p − 1`: the full-length case, which is not a prize
> domain. Across eleven cells the criterion `n^s ≳ s!·p^{s−2}` predicts exactly where solutions
> appear, and only the degenerate cell exceeds it.

---

## 1. The uniformity, achieved

Two observations collapse the decision problem from `(s, n, p)` to `(s, p)`:

1. **Monotonicity.** `μ_n ⊆ μ_{2n}` whenever both live in `F_p^×`, so a solution in `μ_n` is a
   solution in `μ_{2n}`. For fixed `p` the **maximal 2-power subgroup**, of order `2^{v₂(p−1)}`,
   therefore dominates every `n` at that prime.
2. **Two roots determine the trinomial.** If `x ≠ y` are roots of `X^s + aX + b` then
   `a = −(x^s − y^s)/(x − y)` and `b = −x^s − ax`. Every splitting trinomial arises from an ordered
   pair of its own roots, so enumerating the `n²` pairs is **complete** — and far cheaper than the
   `p²` coefficient pairs when `p ≫ n`.

> **One computation per `(s, p)` settles every `n` at that prime.** That is the uniformity R49 §3
> registered as the missing shape. It was available, and it is what found the counterexample.

## 2. The refutation

| `p` | `n_max` | `s` | pairs | splitting trinomials |
|---|---|---|---|---|
| 17 | 16 | 6, 7 | 56, 88 | 0, 0 |
| 97 | 32 | 6, 7 | 432, 432 | 0, 0 |
| 193 | 64 | 6, 7 | 1568, 1760 | 0, 0 |
| **257** | **256** | **6** | **16 768** | **256** |
| 257 | 256 | 7 | 17 024 | 0 |
| 641 | 128 | 6, 7 | 7360, 6848 | 0, 0 |
| 769 | 256 | 6, 7 | 26 496, 26 240 | 0, 0 |
| 881 | 16 | 6, 7 | 120, 120 | 0, 0 |

Verified directly rather than inferred: the witness above has all six roots distinct, all in `μ_n`,
all four required power sums zero, and is not a coset of any `μ_d`. `p_5 = 252` and `p_6 = 105` are
nonzero, as they must be.

**So the unqualified statement is false**, and the corpus's `harith_conf` needs a hypothesis.

## 3. Where the line is

A random degree-`s` polynomial over `F_p` splits completely with probability `≈ 1/s!`, and each root
must additionally land in `μ_n`, weight `(n/p)^s`. So splittings are expected once

> **`p²·(n/p)^s / s! ≳ 1`, i.e. `n^s ≳ s!·p^{s−2}`.**

| `p` | `n` | `n^s / (s!·p^{s−2})` | observed |
|---|---|---|---|
| 113 | 16 | `1.4·10^{−4}` | 0 |
| 97 | 32 | 0.017 | 0 |
| 641 | 128 | 0.036 | 0 |
| 193 | 64 | 0.069 | 0 |
| 17 | 16 | 0.28 | 0 |
| 769 | 256 | **1.12** | **0** |
| **257** | **256** | **89.6** | **256** |

The criterion is right in order of magnitude at all eleven cells, including the borderline one
(`p = 769`, ratio `1.12`, observed `0`) — and only the degenerate cell `n = p − 1` clears it.
Degeneracy alone is not sufficient: `p = 17` is also a Fermat prime with `n = p − 1`, and its ratio
`0.28` correctly predicts zero.

## 4. What survives, and what must be restated

| statement | status after this round |
|---|---|
| **R-C, characteristic zero** (R42) | **unaffected** — proved, and the counterexample is a mod-`p` phenomenon |
| **R-C′** (R47): `s ≤ w+1 ⟹ S` is a coset, `s ≥ d₀` | **unaffected** — the witness has `s = w+2`, exactly the case R47 left open |
| R48's characteristic-zero trinomial argument | **unaffected** — it proves `a = 0` over `ℂ`, where the witness does not live |
| the `96/96` measurements (R42 §2, R47) | **unaffected** — every cell there had `n ≪ p` |
| **R-C mod `p`, unqualified** | **FALSE** |
| the corpus's `harith_conf` | **needs the hypothesis `n ≪ p`** |

The corrected statement is a conditional one, and its condition is now explicit: **the doubling of the
BCH bound from `w+1` to `d₀` holds when the domain is small relative to the field, and fails when the
domain fills it.** That is the same "full-length is degenerate" boundary Round 26 flagged after the
`q = 13, n = 12` cell, arrived at independently and now with a witness rather than a caveat.

## 5. At the prize

`n = 2^{20}`, `log₂p = 255`, `s = w+2 = 4098`:

> `n^s = 2^{81 960}` against `s!·p^{s−2} > 2^{1 044 480}` — short by a factor `2^{962 520}`.

So the failure mode is astronomically far from the deployed parameters, and the prize's domain is
about as far from full-length as it is possible to be. **But that is the heuristic, not a theorem**;
what the round establishes at prize scale is only that the counterexample's mechanism does not
operate there.

## 6. Fences

§1's two observations are proved in the text; the pair-enumeration is complete because a splitting
polynomial of degree `≥ 2` has at least two roots. §2's counterexample is verified directly —
roots distinct, in `μ_n`, power sums recomputed, coset test run — and is not an inference from the
count. The sweep covers eleven primes and `s ∈ {6,7}` only; other `(s,p)` are untested and the
"0" entries are proofs for their own cells alone. §3's criterion is a **first-moment heuristic**,
matched at eleven cells; it is not derived and the agreement at the borderline cell is a single data
point. §5's arithmetic follows from §3 and inherits its heuristic status. **The prize is not proved.**
