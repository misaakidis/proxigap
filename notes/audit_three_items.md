# Audit of the three items flagged as needing re-examination

*2026-07-20. Following the vacuity work. One of the three is serious: the
rigidity conjecture's supporting script prints a conclusion its own data
contradicts.*

---

## Item 3 (most serious): `Λ_max = X_0 = coset count`, "exact to s = 42"

`condensate_rigidity.md` states this as `[conj]`, *"confirmed EXACT (Λ_max =
coset count, zero gas) across every coset-composable arity to s = 42"*, citing
`experiments/condensate_conjecture.py`. **I re-ran it.** Its final line reads:

    CONJECTURE: argmax=0 (YES), and Lam = X00 ~ coset + small gas, at every s.

Its own output, all 15 rows:

| s | m | A | Λ_max | argmax = 0? | X00 | coset | gas00 |
|---|---|---|---|---|---|---|---|
| 20 | 6 | 0.241 | 4 | **NO** (340,0) | 0 | 0 | 0 |
| 24 | 3 | 0.006 | 8 | YES | 8 | 8 | 0 |
| 24 | 4 | 0.032 | **7** | **NO** | **6** | 6 | 0 |
| 24 | 6 | 0.404 | 28 | YES | 28 | 28 | 0 |
| 30 | 3 | 0.004 | 10 | YES | 10 | 10 | 0 |
| 30 | 4 | 0.028 | 9 | **NO** | 0 | 0 | 0 |
| 30 | 6 | 0.605 | 45 | YES | 45 | 45 | 0 |
| 36 | 3 | 0.004 | 12 | YES | 12 | 12 | 0 |
| 36 | 4 | 0.035 | **11** | **NO** | **9** | 9 | 0 |
| 36 | 6 | 1.158 | 66 | YES | 66 | 66 | 0 |
| 40 | 3 | 0.004 | 2 | **NO** | 0 | 0 | 0 |
| 40 | 4 | 0.036 | 10 | YES | 10 | 10 | 0 |
| 40 | 6 | **1.497** | 13 | **NO** (483,1228) | 0 | 0 | 0 |
| 42 | 3 | 0.003 | 14 | YES | 14 | 14 | 0 |
| 42 | 4 | 0.030 | 13 | **NO** | 0 | 0 | 0 |
| 42 | 6 | — | *skipped*, `C = 5.2·10⁶ > 4·10⁶` | | | | |

**Findings.**

1. **`argmax = 0` fails in 7 of 15 rows.** The printed summary asserts it holds
   "at every s". It does not.
2. **`Λ_max > X00` in two rows where the condensate is nonzero** — `(24,4)`:
   `Λ_max = 7` vs `X00 = 6`; `(36,4)`: `11` vs `9`. In those the maximum is
   attained *off* `z = 0` and *exceeds* the condensate. If those arities are in
   scope, they are direct counterexamples to `Λ_max = X_0 = coset count`.
3. **The single most gas-rich row is the worst.** `(40,6)`, `A = 1.497` — the
   only row with `A` substantially above 1, i.e. the only one where the gas is
   not negligible — has `argmax ≠ 0`, `X00 = 0`, and `Λ_max = 13` entirely
   gas-driven. The conjecture goes the wrong way exactly where it is tested.
4. **`gas00 = 0` everywhere, but 5 of those are vacuous**: rows with `X00 = 0`
   give `gas00 = 0 − 0`. "Zero gas at `z=0`" is not evidence where there is
   nothing at `z=0`.
5. **`A ≪ 1` in 12 of 15 rows** (`0.003`–`0.4`). The condensate is deterministic
   and `Θ(s/d)`; the gas at any fixed `z` is `~A`. So the condensate wins by
   arithmetic, not by rigidity. This is the same small-λ regime in which
   `X(0) = C(s/d₀,j/d₀)` held and outside which it failed
   (`condensate_measurement.md` §8 #8).
6. **`s = 42, m = 6` was skipped for cost**, so "to `s = 42`" covers only
   `m = 3, 4` at the largest `s`.

**Scope caveat, stated fairly.** The note's claim is qualified to *"coset-
composable arities"*. If that qualifier excludes `m = 4` at `s = 24, 36` then
finding 2 is out of scope and the conjecture survives those rows. **The
qualifier is not defined anywhere I can find**, and the script does not
implement it — it prints every arity and then asserts a conclusion over all of
them. Until "coset-composable" is pinned down, the supporting evidence cannot
be read as confirming the conjecture.

**Recommendation.** Downgrade the `[conj] confirmed EXACT to s = 42` language in
`condensate_rigidity.md` until either (a) "coset-composable" is defined and the
script restricted to it, or (b) the two `Λ_max > X00` rows are explained.
`Λ_max = X_0` remains plausible in the small-λ regime; it is **not** supported at
`A ≳ 1`, and `A ≳ 1` is the side that matters.

---

## Item 1: the κ-uniformity constant `C ≈ 1.35–1.6`

`experiments/k_scan_layer1.py` is a 19-line docstring with **zero executable
statements**. Git archaeology: the file has exactly one commit (`250e212`), and
**the executable code was never committed** — not in that commit, not in any
earlier one. Its header says results are "in notes/HANDOFF addendum / commit".

So the numbers `κ=3: 3.0/3.1, κ=4: 5.9/3.3, κ=5: 9.6/4.7` are **not reproducible
from this repository at all**.

**Impact: low, and now zero for the conclusion.** They were cited in
`layer1_all_k_680.md` §3 item 4 as the argument that the per-class constant is
uniform in `κ`. That argument is superseded: `C(κ) ≤ 4^κ` is now *proved*
(`notes/layer1_explicit_C0.md`). The measurement should be relabelled as
unreproducible and the claim should rest on the proof.

## Item 2: the converse classification's tested range

Verified on 15 values, **all `n ≤ 30`**. The three-prime half of the claim rests
on `n = 30` **alone**. `n = 105` is **inconclusive, not confirming**: the cost
gate drops `j ≥ 5` there (`C(105,5) ≈ 9.6·10⁷`), while at `n = 30` the first
counterexample appears at `j = 5`, so the search never reached the regime where
counterexamples live.

**Impact: nil for the prize setting** — `s = 2^v` is a prime power and the
converse there is a Lean theorem. The general classification should state its
tested range explicitly rather than "15 values".
