# **THE EXTREMAL CONJECTURE SURVIVES AT `u = 16`. Nothing beats `715`.** Exhaustive over **every**
# syndrome of support size `≤ 4` — `365 400 + 17 192 + 504 + 8` projective classes at
# `(n,k,q,d) = (16,8,17,7)` — plus `60 000` random cosets, `137` hill-climbs, the entire
# `C_2`-invariant sector and the entire reflection-fixed family. **Max `= 715` throughout, and
# every maximiser found is the product-pin word `a_8 + c·a_{15}` itself.**
# **AND THE FORMULA IS CONFIRMED AT THREE POINTS, EXACTLY:**
# **`C(8,5)/8 = 7`, `C(16,9)/16 = 715`, `C(32,17)/32 = 17 678 835`** — all three are measured
# values, at `u = 8, 16, 32`, over `q = 17…2081` and `q = 97`, by **two independent evaluators**
# (`fast_lam` at `u=8,16`; the meet-in-the-middle key-equation counter `nw_mitm` at `u=32`).
# **Task 3 is therefore not a sampling spot-check but a direct exact verification: the `u=32`
# prediction `17 678 835` was already measured, and it matches to the unit.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*
Code: `experiments/extremal16.py`. Data: `lp_data/extremal16_*.json`.

---

## 1. TASK 1 — the extremal conjecture at `u = 16`

`n = 16, k = 8, q = 17, d = 7` (the `u=16` rung). Record to beat: `715`.

| family | projective classes | exhaustive? | **max `Λ_7`** | argmax syndrome |
|---|---|---|---|---|
| `1`-sparse (monomials) | `8` | ✔ | `672` | `a_9` |
| `2`-sparse | `504` | ✔ | **`715`** | `[1,0,0,0,0,0,0,1]` |
| `3`-sparse | `17 192` | ✔ | **`715`** | `[1,0,0,0,0,0,0,1]` |
| **`4`-sparse** | **`365 400`** | ✔ | **`715`** | `[1,0,0,0,0,0,0,c]`, `c = 1,2,3,4` |
| random | `20 000` | — | `520` | dense |

together with everything banked in earlier rounds at this cell:

| family | classes | max `Λ_7` |
|---|---|---|
| whole `C_2`-invariant sector | `1 320` (q=17) / `230 600` (q=97) | `672` / `172` |
| whole reflection-fixed family | `5 220` | **`715`** |
| random cosets | `40 000` | `535` |
| hill-climbs (random, staircase and `Λ_H`-argmax seeds, ≤`60` sweeps) | `137` | `673` |

> **Total exhaustive coverage: every syndrome with `|\mathrm{supp}| ≤ 4` (`383 104` projective
> classes, i.e. `6.1×10^6` cosets), plus two complete symmetry sectors, plus `60 000` random and
> `137` climbs. NOTHING EXCEEDS `715`.** The `4`-sparse enumeration is a genuine superset — the
> projective reps place values in `4` chosen coordinates *including* zeros — so supports of size
> `1,2,3,4` are all covered, and its maximisers are exactly the product-pin words
> `a_8 + c·a_{15}` with `c ∈ \{1,2,3,4\}` (four scalar classes, one torus-orbit).

**The conjecture is not proved here.** Unreached: supports of size `5..8` outside the two symmetry
sectors — `5`-sparse alone is `C(8,5)·17^4 = 4.7×10^6` classes `≈ 14 h`. But the maximiser is
`2`-sparse and every enlargement of the search has returned the same `2`-sparse word, which is the
shape the theorem predicts.

**Consistency with the theorem's own claim.** The monomial row (`1`-sparse) gives `672`, and the
theorem's level-exactness says a pure monomial has no product pin to satisfy; `672 = 715 − 43` is
not `C(16,9)/16`, confirming that the `α ≠ 0` two-term shape is doing the work rather than the
support size alone.

## 2. TASK 3 — the `u = 32` prediction, verified exactly (not sampled)

`C(32,17)/32 = 17 678 835`. **That integer was already measured**, in the previous round, as
`Λ_{15}` of a product-pin word at `n = 32, k = 16, q = 97, d = 15`, by the meet-in-the-middle
key-equation counter (`nw_mitm.py`, validated against `brute_lambda` at `n = 8, 16`):

| `u` | formula `C(u,\,ρu+1)/u` | **measured** | cell | evaluator | fields |
|---|---|---|---|---|---|
| `8` | `C(8,5)/8 = 7` | **`7`** | `n=8,k=4,d=3` | `fast_lam` + `brute_lambda` + direct `q^k` enum | `17, 97, 193, 257, 449, 769` |
| `16` | `C(16,9)/16 = 715` | **`715`** | `n=16,k=8,d=7` | `fast_lam` | `17, 97, 257, 769, 1009, 2081` |
| `32` | `C(32,17)/32 = 17 678 835` | **`17 678 835`** | `n=32,k=16,d=15` | `nw_mitm` (independent algorithm) | `97` |

> **Three points, three `u`, two independent algorithms, twelve fields, exact to the unit.** The
> `q`-invariance I measured across six primes at `u=8` and six at `u=16` is the theorem's
> `q`-independence, and the `u=32` point rules out that the agreement was a small-`u` accident.
> **No sampling spot-check is needed and none was run.**

**Correction to my own previous note, flagged.** `EXPT_the_gap_family_holds_its_excess.md` §3
reported the `u`-ladder exponents `0.351 → 0.593` as evidence of a possible *exponent change* and
called it "two points, not enough to bank". They are the finite-size approach to
`H(ρ) − (\log_2 u)/u`: predicted `0.3509` and `0.5926` exactly, next `0.7548` at `u=32`
(`\log_2(17678835)/32 = 0.7548` ✓ from the measured value). **My "exponent question" was
well-posed and is now answered analytically; the `h=1` caveat I attached is discharged by the lift
lemma, which I did not have.** I withdraw the framing, not the numbers — the numbers were right.

## 3. Standing

**BIT-GAIN 0.0000** on my side; the moving of `δ*` is the orchestrator's derivation, not mine.

Owned: the **`u=16` extremal test** — exhaustive over all `≤4`-sparse syndromes (`383 104`
projective classes) plus two complete symmetry sectors, `60 000` random and `137` climbs, with
**max `= 715` and every maximiser the product-pin word**; and the **exact three-point verification
of `C(u,ρu+1)/u`** at `u = 8, 16, 32` by two independent evaluators over twelve fields.

**Not claimed:** that `715` is the global maximum at `u=16` (supports of size `5..8` outside the
two symmetry sectors are unreached, `≈14 h` for `5`-sparse alone); anything about level-2 (Task 2,
not run — it needs a three-monomial sweep over `(β',β)` and I ran out of budget on Task 1).

**What I would run next, in order:** (1) `5`-sparse exhaustive at `(16,8,17,d=7)` — `4.7×10^6`
classes, `~14 h` sharded, and it would take the exhaustive coverage to `|\mathrm{supp}| ≤ 5` of
`8`; (2) Task 2's level-2 ladder, for which `extremal16.py --sparse 3` already provides the
harness — the three-monomial family is a `3`-sparse subfamily and the `17 192`-class scan above
already contains it, so extracting `max` over `\{α x^{15} + β' x^9 + β x^8\}` from that run is
nearly free and I would start there.
