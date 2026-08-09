# The L2 attainment census: is the class ceiling ATTAINED at broken radii?
# EXHAUSTIVE ANSWER AT SMALL n — IT IS NEVER BELOW; THE IMPURE BRANCH IS A FLOOR AND NOT
# A CEILING; THE BROKEN RADIUS DOES BUY SOMETHING ONCE ALL WITNESSES ARE ALLOWED; AND AT
# q = 1 A CHARACTERISTIC-FREE FAMILY THE CLASS DOES NOT CONTAIN BEATS BOTH BRANCHES BY A
# FACTOR GROWING LIKE n

*My own work as L2 experimentalist, answering the obligation named in
`ORCH_REALIGNMENT.md` §3, priced in `ORCH_the_road_to_publication.md` §2 as "decidable at
small `n` by exhaustive search, which makes it the cheapest open obligation in the entire
program", and derived analytically for one witness class in `ORCH_the_L2_bound.md` §2.
Tool: `experiments/l2_attainment_census.py` (`--verify`, `--all`, `--theory`, `--witness`). Raw output:
`notes/data_l2_attainment.txt` (verbatim run output; the cell-8, `--theory` and `--witness` blocks were produced by their own invocations because the combined `--all` run exceeded its wall clock on cell 8, and the file says so at that point). Every count below is EXACT and EXHAUSTIVE over all `p^n`
received words. Nothing is sampled and nothing is fitted.*

**BIT-GAIN 0.0000.** Nothing here bounds `Λ_max` at the prize and `δ*` is not moved.

---

## 1. The question, in the corpus's own variables

For `RS[F_p, μ_n, k]` with `n` a 2-power dividing `p−1`, put

  `Λ_max(j) = max over received words w of #{codewords c : agr(w,c) ≥ n−j}`.

With `q = n−k−j`, `D = d₀(q)` = the smallest power of two **strictly greater** than `q`,
`B = n/D` and `A = n−j`, the class (coset / comb / [ABF26] Thm 3.15) family has the
two-branch ceiling of `ANCHORED.TWOBRANCH.THM`:

| branch | value | when it applies |
|---|---|---|
| **pure** | `C(B, ⌊A/D⌋)` | an upper bound **under rigidity** |
| **impure** | `C(B−1, ⌊A/D⌋)` | **under rigidity**, as soon as one member is not a union of whole blocks |

A radius is **WHOLE** when `D ∣ A` and **BROKEN** otherwise. At a broken radius no member
can be a union of whole `D`-blocks, so the impure branch is the one that would apply, and
the open half (i) is exactly whether that ceiling is *attained*.

**The prize's own radii are broken**: at `j = 520192`, `A/D = 528384/8192 = 64.5`; at
`j = 520193`, `A/D = 528383/4096 = 128.99975…`. This is not a side question.

**What `ORCH_the_L2_bound.md` predicts, and what this experiment adds.** That note derives,
for witnesses of the restricted form `w = W(X^{n/u})` and modulo a named open lemma, that
`Λ(w,j)` is *constant across the broken window* — the extra agreement point buys one
polynomial root against `q` conditions, overdetermined by `q−1`. **This experiment
quantifies over ALL witnesses, not that class.** That difference turns out to be the whole
story.

---

## 2. Method — exact, exhaustive, and it does cover every received word

Because `C` is linear, `w − e` is a codeword iff `He = Hw`, so
`Λ(w,j) = #{e : wt(e) ≤ j, He = Hw}`; and `H` is onto `F_p^{n−k}`, so as `w` runs over all
`p^n` words its syndrome runs over everything:

> **`max_w Λ(w,j) = max over s ∈ F_p^{n−k} of N_j(s)`, `N_j(s) = #{e : wt(e) ≤ j, He = s}`.**

The census enumerates **every error pattern of weight ≤ j**, accumulates its syndrome, and
reports the largest multiplicity. `H` is the Vandermonde parity check with rows
`x¹ … x^{n−k}` over `μ_n`.

**The one reduction used is a bijection, not a sample.** `N_j(λs) = N_j(s)` for every
`λ ∈ F_p^*` (scale the error pattern; weight is preserved), so every syndrome is
scaling-equivalent to one with `s₁ ∈ {0,1}` and the max over all syndromes equals the max
over that slice. This divides the stored key space by `p/2` and is what makes `n−k = 9`
(syndrome space `17⁹ ≈ 1.19 × 10¹¹`) reachable. It is checked against the unnormalised max
at every verification cell.

**Second, independent recount.** For every reported maximum the argmax syndrome is fed to
a completely different algorithm — support-by-support exact linear solve, `Σ_{i≤j} C(n,i)`
small systems instead of the whole ball — and the number of solutions is asserted equal to
the census maximum. It matched at every inspected cell.

### 2.1 Verification, run first — the check the brief said not to skip

`--verify` enumerates **all `p^k` codewords** at six cells across three primes, and for 20
random received words per `(cell, j)` computes `Λ(w,j)` by direct distance count and
compares with `N_j(Hw)` from the census machinery. It also checks the census total against
`Σ_{i≤j} C(n,i)(p−1)^i` and the normalised max against the unnormalised max.

| cell | `p^k` codewords enumerated | `j` checked | totals | normalised = full max | 20 random words |
|---|---|---|---|---|---|
| `n=8, p=17, k=2` | 289 | 1–3 | ✓ | ✓ | ✓ |
| `n=8, p=17, k=3` | 4,913 | 1–4 | ✓ | ✓ | ✓ |
| `n=8, p=17, k=4` | 83,521 | 1–3 | ✓ | ✓ | ✓ |
| `n=8, p=17, k=5` | 1,419,857 | 1–2 | ✓ | ✓ | ✓ |
| `n=4, p=97, k=2` | 9,409 | 1–2 | ✓ | ✓ | ✓ |
| `n=4, p=5,  k=2` | 25 | 1–2 | ✓ | ✓ | ✓ |

**18 `(cell, j)` combinations, 360 brute-force word checks, zero mismatches.**

---

## 3. THE CENSUS — 28 exact rows

`E` is the annealed expectation `Σ_{i≤j} C(n,i)(p−1)^i / p^{n−k}` — what a structureless
code would give. `max/E` is the corpus's own power statistic (`FALSIFIER.SEARCH.NULL`:
*a positive result with no power is not a result*). Rows at `j ≤ ⌊(n−k)/2⌋` are marked
**vac** — there `Λ_max = 1` is forced by the minimum distance and the row tests nothing.

| cell | `j` | `q` | `D` | `B` | `A` | align | impure | pure | annealed `E` | **MEASURED** | `max/E` | verdict | informative? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n=16 p=17 k=12 | 1 | 3 | 4 | 4 | 15 | BROKEN | 1 | 4 | 0.0031 | **1** | 325 | ATTAINED | vac |
| n=16 p=17 k=12 | 2 | 2 | 4 | 4 | 14 | BROKEN | 1 | 4 | 0.371 | **1** | 2.7 | ATTAINED | vac |
| n=16 p=17 k=12 | 3 | 1 | 2 | 8 | 13 | BROKEN | 7 | 28 | 27.8 | **35** | 1.26 | EXCEEDED | no power |
| n=16 p=17 k=12 | 4 | 0 | 1 | 16 | 12 | WHOLE | 455 | 1820 | 1456 | **1820** | 1.25 | EXCEEDED | no power |
| n=16 p=97 k=12 | 1 | 3 | 4 | 4 | 15 | BROKEN | 1 | 4 | 1.7e−5 | **1** | 5.8e4 | ATTAINED | vac |
| n=16 p=97 k=12 | 2 | 2 | 4 | 4 | 14 | BROKEN | 1 | 4 | 0.0125 | **1** | 79.9 | ATTAINED | vac |
| n=16 p=97 k=12 | 3 | 1 | 2 | 8 | 13 | BROKEN | 7 | 28 | 5.61 | **35** | 6.24 | EXCEEDED | **yes** |
| n=32 p=97 k=28 | 1 | 3 | 4 | 8 | 31 | BROKEN | 1 | 8 | 3.5e−5 | **1** | 2.9e4 | ATTAINED | vac |
| n=32 p=97 k=28 | 2 | 2 | 4 | 8 | 30 | BROKEN | 1 | 8 | 0.0517 | **1** | 19.4 | ATTAINED | vac |
| n=32 p=97 k=28 | 3 | 1 | 2 | 16 | 29 | BROKEN | 15 | 120 | 49.6 | **155** | 3.12 | EXCEEDED | marginal |
| n=16 p=17 k=10 | 1 | 5 | 8 | 2 | 15 | BROKEN | 1 | 2 | 1.1e−5 | **1** | 9.4e4 | ATTAINED | vac |
| n=16 p=17 k=10 | 2 | 4 | 8 | 2 | 14 | BROKEN | 1 | 2 | 0.0013 | **1** | 779 | ATTAINED | vac |
| n=16 p=17 k=10 | 3 | 3 | 4 | 4 | 13 | BROKEN | 1 | 4 | 0.0963 | **1** | 10.4 | ATTAINED | vac |
| n=16 p=17 k=10 | 4 | 2 | 4 | 4 | 12 | WHOLE | 1 | 4 | 5.04 | **11** | 2.18 | EXCEEDED | weak |
| n=16 p=17 k=10 | 5 | 1 | 2 | 8 | 11 | BROKEN | 21 | 56 | 195 | **273** | 1.40 | EXCEEDED | no power |
| n=16 p=17 k=8 | 1 | 7 | 8 | 2 | 15 | BROKEN | 1 | 2 | 3.7e−8 | **1** | 2.7e7 | ATTAINED | vac |
| n=16 p=17 k=8 | 2 | 6 | 8 | 2 | 14 | BROKEN | 1 | 2 | 4.4e−6 | **1** | 2.3e5 | ATTAINED | vac |
| n=16 p=17 k=8 | 3 | 5 | 8 | 2 | 13 | BROKEN | 1 | 2 | 3.3e−4 | **1** | 3.0e3 | ATTAINED | vac |
| n=16 p=17 k=8 | 4 | 4 | 8 | 2 | 12 | BROKEN | 1 | 2 | 0.0174 | **1** | 57.4 | ATTAINED | vac |
| **n=16 p=17 k=8** | **5** | **3** | **4** | **4** | **11** | **BROKEN** | **3** | **6** | **0.674** | **6** | **8.9** | **EXCEEDED** | **YES** |
| n=16 p=17 k=9 | 1 | 6 | 8 | 2 | 15 | BROKEN | 1 | 2 | 6.3e−7 | **1** | 1.6e6 | ATTAINED | vac |
| n=16 p=17 k=9 | 2 | 5 | 8 | 2 | 14 | BROKEN | 1 | 2 | 7.5e−5 | **1** | 1.3e4 | ATTAINED | vac |
| n=16 p=17 k=9 | 3 | 4 | 8 | 2 | 13 | BROKEN | 1 | 2 | 0.0057 | **1** | 177 | ATTAINED | vac |
| **n=16 p=17 k=9** | **4** | **3** | **4** | **4** | **12** | **WHOLE** | **1** | **4** | **0.296** | **4** | **13.5** | **EXCEEDED** | **YES (control)** |
| n=16 p=17 k=11 | 1 | 4 | 8 | 2 | 15 | BROKEN | 1 | 2 | 1.8e−4 | **1** | 5.5e3 | ATTAINED | vac |
| n=16 p=17 k=11 | 2 | 3 | 4 | 4 | 14 | BROKEN | 1 | 4 | 0.0218 | **1** | 45.8 | ATTAINED | vac |
| n=16 p=17 k=11 | 3 | 2 | 4 | 4 | 13 | BROKEN | 1 | 4 | 1.64 | **5** | 3.05 | EXCEEDED | marginal |
| **n=16 p=17 k=7** | **5** | **4** | **8** | **2** | **11** | **BROKEN** | **1** | **2** | **0.0396** | **3** | **75.7** | **EXCEEDED** | **YES** |

**Skipped, with the exact cost that forced it** (words = the error patterns the census must
enumerate; this is a stated omission, not a silent cap):

| cell | `j` | `q` | `D` | align | impure | words | why skipped |
|---|---|---|---|---|---|---|---|
| n=16 p=17 k=8 | 6 | 2 | 4 | BROKEN | 3 | 1.39e11 | 30× the largest run completed (4.70e9) |
| n=16 p=17 k=8 | 7 | 1 | 2 | BROKEN | 35 | 3.21e12 | infeasible |
| n=16 p=17 k=8 | 8 | 0 | 1 | WHOLE | 6435 | 5.85e13 | infeasible |
| n=16 p=17 k=10 | 6 | 0 | 1 | WHOLE | 3003 | 1.39e11 | infeasible; `D = 1` makes every radius aligned, so it is not the question |
| n=16 p=97 k=12 | 4 | 0 | 1 | WHOLE | 455 | 1.55e11 | infeasible |
| n=32 p=97 k=28 | 4 | 0 | 1 | WHOLE | 4495 | 3.06e12 | infeasible |

The syndrome space was never the obstruction: `17⁸ = 6.98e9` was handled by the
`s₁`-normalisation plus a sorted `uint32` key buffer, and `17⁹ = 1.19e11` with `int64`
keys. **The obstruction is always the ball volume**, and it caps the census at
`≈ 5 × 10⁹` error patterns per cell (≈ 7 minutes).

---

## 4. Findings

### 4.1 The impure branch is a FLOOR here, never a ceiling

**In all 28 rows, `Λ_max ≥ C(B−1,⌊A/D⌋)`. Not one cell came in below it.** In every
informative cell it came in strictly above.

> **Answer to "do broken radii attain the ceiling anywhere": they attain it everywhere it
> can be tested — never once falling short — and at every informative radius they exceed
> it. The impure branch `C(B−1,⌊A/D⌋)` is not the operative value at a broken radius.**

That is the opposite of the failure mode the realignment worried about, and it is
evidence — weak, small-`n`, small-`q` evidence — **for** the prize's upper half (i).

**One distinction that must not be lost in that sentence.** "The ceiling is attained" does
*not* mean "the class construction attains it". At the aligned control (§4.2) the family
achieving the value *is* the coset family, exactly. At every informative BROKEN radius
(§4.3) the family achieving the value is **not** block-structured at all — the value is
reached, and exceeded, by something else. Reading §4.1 as "the coset construction works at
broken radii" would be wrong in every cell where it was tested.

### 4.2 At the aligned control the pure branch is exactly attained by the coset family

`n=16, p=17, k=9, j=4`: `q=3`, `D=4`, `B=4`, `A=12 = 3·4` **WHOLE**, impure 1, pure 4,
`E = 0.296`, **measured 4**, `max/E = 13.5`.

The argmax syndrome is `[0,0,0,1,0,0,0]` — supported on row 4 alone, which is exactly the
signature of an error equal to a scalar multiple of a `μ₄`-coset indicator, since
`Σ_{x∈coset} x^r = 0` unless `4 ∣ r`. The four members are the four `μ₄`-cosets, pairwise
disjoint, each with a constant value; the agreement sets are the four ways to choose three
whole blocks; **4/4 are block-structured**. `C(B,⌊A/D⌋) = C(4,3) = 4`, attained exactly, by
the coset family, with nothing else in the fibre.

This is the positive control the brief asked for, and it is much sharper than the one the
brief named (see §4.6).

### 4.3 At broken radii the truth is at least the PURE branch, and at the strongest-power cell it exceeds it

| cell | radius | `D` | impure | pure | **measured** | power | block-structured? |
|---|---|---|---|---|---|---|---|
| `k=11, j=3` | BROKEN `A=13=3·4+1` | 4 | 1 | 4 | **5** | 3.05× | 0/5 |
| `k=8,  j=5` | BROKEN `A=11=2·4+3` | 4 | 3 | 6 | **6** | 8.9× | 0/6 |
| `k=7,  j=5` | BROKEN `A=11=1·8+3` | 8 | 1 | 2 | **3** | **75.7×** | 0/3 |

Three readings, in decreasing confidence:

1. **The impure decrement `B → B−1` does not bite at a broken radius.** Measured/impure is
   5, 2, 3. The extra non-block agreement points do not cost the factor the decrement
   charges for them.
2. **The pure branch is not a ceiling either.** At the highest-power cell in the entire
   census (`k=7, j=5`, `max/E = 75.7`, so this is emphatically not noise) the truth is
   **3 against a pure branch of 2** — and 2 is the *total number of `μ₈`-blocks*, so no
   block-derived family can reach 3 at all. `k=11, j=3` says the same at 3.05× power
   (5 against 4).
3. **None of these families is block-structured.** 0/5, 0/6, 0/3. Where the two-branch
   value happens to be matched numerically (`k=8, j=5`: 6 = `C(4,2)`), it is *not* the
   coset family reappearing — the six weight-5 supports straddle two or three `μ₄`-blocks
   each and meet pairwise in exactly one point (14 of 15 pairs) or not at all (1 pair).

**Against `ORCH_the_L2_bound.md` §2's derivation.** The census does not measure that
note's restricted witness class — it measures the maximum over all `w` — so it can neither
confirm nor refute the derivation *on its own terms*. §4.5 measures the restricted class
directly and separately. What the three rows above do settle is the **extension** of the
derivation's conclusion from `Λ(W(X^{n/u}), j)` to `Λ_max(j)`:

> **That extension is false at small `n`.** At `k=7, j=5` and `k=11, j=3` the broken radius
> buys a factor 1.5 and 1.25 over the *pure* branch and 3 and 5 over the impure one, and
> the witnesses that do it are not block-structured, hence not of the form `W(X^{n/u})`.
> **The restriction to `w = W(X^{n/u})` is load-bearing, not cosmetic.**

The overdetermination count ("one root against `q` conditions, overdetermined by `q−1`") is
a statement about *that* witness's `g`-polynomial. It does not bound the maximum over
witnesses, because the extremal witnesses at these cells are not of that form — and that
matters directly, because `ORCH_the_L2_bound.md`'s downstream move (predicting `δ*` shifts
to `1/2 − 1/512 − 2^−20`) treats the witness-class theorem as a statement about `Λ_max`.

### 4.4 THE LOUD ONE: at `q = 1` a characteristic-free family beats BOTH branches, and its lead grows like `n`

Four exhaustive cells and one exact identity. **At `q = 1` (i.e. `j = n−k−1`) with `j` odd,
`Λ_max = C(n,j)/n` exactly:**

| cell | `j` | measured `Λ_max` | `C(n,j)/n` | impure | pure |
|---|---|---|---|---|---|
| n=16 p=17 k=12 | 3 | 35 | 35 | 7 | 28 |
| n=16 p=97 k=12 | 3 | 35 | 35 | 7 | 28 |
| n=32 p=97 k=28 | 3 | 155 | 155 | 15 | 120 |
| n=16 p=17 k=10 | 5 | 273 | 273 | 21 | 56 |

**The same value at `p = 17` and `p = 97`** already says the effect is not a mod-`p`
sporadic. It is not — it is a characteristic-free identity.

**The mechanism, derived and then checked.** A weight-`t` error on support `T` realises a
syndrome `s` iff `s` lies in the span of the columns `(x, x², …, x^m)`, `x ∈ T` — that is
`m − t = q` conditions. Expanding the `(t+1)×(t+1)` determinant `det[cols(T) | s]` along
the `s` column, every minor is a generalised Vandermonde equal to
`e_t(T)·e_{m−r}(T)·V(T)`, so at `q = 1` the single condition is

> `Σ_{r=1..m} (−1)^r s_r e_{m−r}(T) = 0`,  `e₀ = 1`.

Taking **`s = (1, 0, …, 0, α)`** kills every middle term and leaves

> **`e_t(T) = ∏_{x∈T} x = ±α` — a FIXED PRODUCT of the support.**

The rotation `x ↦ μx` multiplies `e_t` by `μ^t`, and `gcd(t,n) = 1` whenever `t` is odd and
`n` is a 2-power, so the `t`-subsets spread evenly over the `n` possible products and the
family has size exactly `C(n,t)/n`; the values are then forced by Vandermonde inversion, so
it is exactly that large and no larger. The census's argmax at `n=16, k=12, j=3` is
syndrome `[1,0,0,1]`, and all 35 of its supports have exponent-sum `≡ 0 (mod 16)` — the
predicted product class, on the nose.

`--theory` solves the actual `F_p` system for every `t`-subset — assuming none of the above
— and confirms it as a **certified lower bound** far past where the census can reach:

| `n` | `p` | `k` | `j` | fixed-product family | `C(n,j)/n` | impure | pure | vs impure |
|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 12 | 3 | 35 | 35 | 7 | 28 | 5.0× |
| 16 | 97 | 12 | 3 | 35 | 35 | 7 | 28 | 5.0× |
| 16 | 17 | 10 | 5 | 273 | 273 | 21 | 56 | 13.0× |
| 32 | 97 | 28 | 3 | 155 | 155 | 15 | 120 | 10.3× |
| 32 | 97 | 26 | 5 | 6293 | 6293 | 105 | 560 | 59.9× |
| 64 | 193 | 60 | 3 | 651 | 651 | 31 | 496 | 21.0× |
| 128 | 257 | 124 | 3 | 2667 | 2667 | 63 | 2016 | 42.3× |

In every one it also **beats the pure branch**. The closed forms at `j = 3` make both
comparisons exact: the family is `C(n,3)/n = (n−1)(n−2)/6`, the impure branch is
`n/2 − 1`, and the pure branch is `n(n−2)/8`. So

> **family / impure = `(n−1)/3` — linear in `n`** (5, 10.3, 21, 42.3 at `n = 16, 32, 64, 128`),
> **family / pure = `8(n−1)/6n` → `4/3`** — bounded, but above 1 at every `n`.

The class family is therefore not merely beaten at these radii; it is beaten by a margin
that diverges.

**This is the corpus's own `e₃`-indexing wearing a new hat.**
`littlewood_offord_sweep_closed.md` §4a banks *"a 3-element multiset of `μ_n` is the root
set of `T³ − e₁T² + e₂T − e₃` with `e₃ = x₁x₂x₃ ∈ μ_n`, so the fibre is indexed by `e₃`,
giving `h(z) ≤ n`"*, and calls it *"essentially attained"*. What is new is that the same
indexing is the **extremal family for the list problem** at `q = 1`, and that the
coset/comb family — the corpus's and [ABF26]'s only construction — is not extremal there by
a margin that grows with `n`.

### 4.5 The restricted witness class, measured directly against `Λ_max`

`ORCH_the_L2_bound.md` §2 quantifies over `w = W(X^{n/u})` — words constant on the cosets
of `μ_{n/u}`, of which there are exactly `p^u`. That class is enumerable at small `u`, so
the two maxima can be compared inside one census: build the full syndrome→count map
(unnormalised, feasible at `n−k ≤ 6`) and look the restricted class up inside it
(`--witness`).

The class the census should be compared against is the one matching the cell's own block
size: `w` constant on the cosets of `μ_D`, i.e. **`u = n/D`**.

| cell | `q` | `D` | align | class impure | class pure | `u = n/D` | max `Λ` over `w = W(X^{n/u})` | `Λ_max` (all `w`) |
|---|---|---|---|---|---|---|---|---|
| n=16 p=17 k=11 j=3 | 2 | 4 | **BROKEN** | **1** | 4 | **4** (83,521 words) | **1** | **5** |
| n=16 p=17 k=10 j=4 | 2 | 4 | **WHOLE** | 1 | **4** | **4** (83,521 words) | **4** | **11** |
| n=16 p=17 k=12 j=3 | 1 | 2 | BROKEN | 7 | 28 | 8 — `p^8 = 7e9`, **not enumerable** | (u=4: 1; u=2: 1) | 35 |

Read the first two rows together and the derivation is **confirmed exactly, on its own
terms**:

> **The restricted witness class attains the class two-branch value on the nose — the
> PURE branch at an aligned radius (`4 = C(4,3)`), the IMPURE branch at a broken one
> (`1 = C(3,3)`). The broken radius buys that witness class nothing, precisely as
> `ORCH_the_L2_bound.md` §2 derives.**

And read against the last column, the extension to `Λ_max` fails just as exactly:
`5` against `1` at the broken radius, `11` against `4` at the aligned one. **The
derivation is right about its witnesses and the witnesses are not extremal.**

Two honest limits on this sub-experiment. The `q = 1` cells have `D = 2`, so their matching
class is `u = 8` with `p^8 ≈ 7 × 10⁹` words — **not enumerable**, and the `u = 2, 4` classes
tested there are the wrong (coarser) ones, which is why they return 1 rather than 7; that
row proves nothing and is shown only so the gap is visible. And the full syndrome→count map
this test needs caps it at `n−k ≤ 6`, so the two decisive broken cells of §4.3
(`k=8, j=5` at `n−k=8` and `k=7, j=5` at `n−k=9`) could not be given the same treatment.

### 4.6 Most of the briefed cells have no power — a correction to the brief

Of the 28 rows: **18 are vacuous** (at or inside the unique-decoding radius `⌊(n−k)/2⌋`,
where `Λ_max = 1` is forced by `d_min` and nothing is being tested), **3 more have
`max/E < 2`** (generic fluctuation — the `FALSIFIER.SEARCH.NULL` regime), **3 sit at
`2 ≤ max/E ≤ 3.2`** (marginal), and only **4 carry `max/E ≥ 6`**.

The brief's cell 3 (`n=16, p=17, k=10`) was chosen because "these include broken cells with
`D ≥ 4`, which are the ones my derivation actually speaks to". Its `D ≥ 4` broken radii are
`j = 1, 2, 3` and its unique-decoding radius is 3: **all three are forced to 1 by the
minimum distance and test nothing.** The same is true of cell 1's `j = 1,2`, cell 5's
`j = 1,2`, and cell 2's `j = 1,…,4`. That is why I added `k = 9, 11, 7`: they are the
`D ≥ 4` cells where `j` exceeds the unique-decoding radius *and* the class prediction
exceeds the annealed count.

**The `D ≥ 4` broken radii that actually probe the question are exactly three**:
`k=8, j=5` (`D=4`, `q=3`, power 8.9), `k=7, j=5` (`D=8`, `q=4`, power 75.7), and
`k=11, j=3` (`D=4`, `q=2`, power 3.05). Everything else in the census is vacuous, aligned,
or powerless. Three cells, all at `n = 16`, all at `q ≤ 4`. **That is the whole evidential
base for the transferable question, and it should be quoted with that size attached.**

### 4.7 Where a measured value exceeds every class prediction with power — reported loudly

Four rows exceed **both** branches with `max/E > 3`:

| cell | measured | pure | impure | `max/E` |
|---|---|---|---|---|
| n=16 p=97 k=12 j=3 | 35 | 28 | 7 | 6.24 |
| n=32 p=97 k=28 j=3 | 155 | 120 | 15 | 3.12 |
| n=16 p=17 k=11 j=3 | 5 | 4 | 1 | 3.05 |
| **n=16 p=17 k=7 j=5** | **3** | **2** | **1** | **75.7** |

Three further rows exceed both branches at lower power and are listed for completeness
rather than as evidence: `n=16 p=17 k=10 j=4` (11 against pure 4, `max/E = 2.18`, and note
this one is at an **aligned** radius), and the two `q = 1` rows at `p = 17`
(`k=12 j=3`: 35 against 28 at 1.26×; `k=10 j=5`: 273 against 56 at 1.40×) — the same
fixed-product family as §4.4, but at `p = 17` it is indistinguishable from the annealed
count and only the `p = 97` cells give it power.

**At these cells the two-branch ceiling is false as an unconditional statement.** The
ceiling is of course *conditional on rigidity* (`RigidPair`), so what these rows strictly
show is that **rigidity fails at `q ≤ 4` in the high-rate regime** — and for the first
three, it fails for a **characteristic-zero** reason (identical counts at `p = 17` and
`p = 97`; the fixed-product family exists over `Z`), not a mod-`p` one. The corpus has been
treating failures of rigidity as sporadic events; these are not.

---

## 5. What these cells can and cannot say about the prize

**Which cells probe the transferable question, plainly.** The prize's open half (i) is
attainment at `j = 520193`, where `q = 4095`, `D = 4096`, `B = 256`, `A/D = 128.99975…` —
**BROKEN**, with `D ≫ 4` and `q ≫ 4`. The rows here that are broken, have `D ≥ 4`, sit past
the unique-decoding radius and carry power are the three of §4.6, at `n = 16` and `q ≤ 4`.

**What transfers, stated as weakly as the evidence deserves.**

1. **The direction of the answer.** In 28 rows, none came in below the impure branch, and
   the informative ones all came in above. If that persists at `j = 520193`, the class
   ceiling there is attained and `δ* ≤ 520192/2^20`, closing half (i). This is the one
   place the census speaks to the prize, and it speaks in favour.
2. **The branch question is immaterial at the prize.** `C(256,128)/C(255,128) = 2` exactly,
   and both are `≈ 2^251` against a budget of `2^128` — so at `j = 520193` *either* branch,
   if attained, refutes the budget, and which one is right does not matter. Symmetrically
   at `j = 520192` both branches are *under* budget (`C(127,64) = 2^123.17`,
   `C(128,64) = 2^124.17` against `2^128`), so nothing there is decided by the distinction
   either. **What matters at the prize is attainment at all, not which binomial.** The
   census answers the attainment question in the affirmative at every scale it can reach.
3. **The two-branch law is not unconditional, and the census shows exactly where it
   breaks**: where rigidity breaks, which at `q ≤ 2` is by a factor growing like `n`. That
   is a caveat on citing `C(B−1,F)` without the rigidity hypothesis attached.
4. **The witness-class restriction in `ORCH_the_L2_bound.md` is load-bearing, and §4.5
   measures exactly how much.** Its theorem is about `w = W(X^{n/u})`, and where that class
   is enumerable the theorem is **exactly right** — the class attains `C(B,F)` at an
   aligned radius and `C(B−1,F)` at a broken one, and the broken radius buys it nothing.
   But `Λ_max` is a maximum over all `w`, and it came in at `11` against the class's `4`
   and at `5` against the class's `1`. The note's predicted move of `δ*` to
   `1/2 − 1/512 − 2^−20` treats the witness-class theorem as a statement about `Λ_max`;
   at every small cell where both can be measured, that identification is false.

**What does NOT transfer, and this is the strongest finding in the note.** The `q = 1`
fixed-product family **has no prize analogue.** It exists precisely because there is exactly
*one* excess condition, so a single symmetric function of the support can be tuned. At the
prize `q = 4096`, and the same expansion gives **4096 conditions** on the elementary
symmetric functions of a 520192-subset; nothing in this census says whether that system has
a large solution set. **The census's most striking result is also its least transferable
one**, and reading it as evidence about the prize would be exactly the error
`FALSIFIER.SEARCH.NULL` was written to prevent.

**And the standing warning applies in full.** Every cell has `n ≤ 32` and `q ≤ 5`. The
corpus's record is that two results which looked structural at `n = 32` died at `n = 64`,
and R312's triage rule says an identity about a fixed finite list transports while "at this
`n` the maximum is `X`" should be assumed local. **`Λ_max = C(n,j)/n` at `q = 1` is of the
first kind** — an identity with a derivation, certified at `n = 16, 32, 64, 128`. **The
readings of §4.3 are of the second kind** and should be assumed local until re-run at
`n = 32`, which needs about `4 × 10¹¹` error patterns at the corresponding radius and is
therefore the next real cost in this line.

---

## 6. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max` at the prize, no movement in `δ*`, no route
minted. Three cells carry the transferable question and they are all at `n = 16`, `q ≤ 4`.

**Owned.** An exhaustive, brute-force-verified census of `Λ_max(j)` at 28 `(cell, radius)`
combinations across three primes and two block lengths, with the annealed null computed for
every row so noise is separated from structure, and with every reported maximum recounted
by an independent algorithm; the finding that **the impure branch is never the truth and
never even an upper bound in these cells**; an exact positive control in which the coset
family attains `C(B,⌊A/D⌋)` at an aligned `D = 4` radius, with the argmax syndrome carrying
the block signature `[0,0,0,1,0,0,0]`; three informative broken `D ≥ 4` radii, at all of
which the truth is at least the pure branch, at two of which it strictly exceeds it, and at
none of which the extremal family is block-structured; and the `q = 1` identity
`Λ_max = C(n,j)/n` with its derivation, its certification up to `n = 128`, and its
identification with the corpus's banked `e₃` indexing.

**Not claimed.** Nothing about `q > 5`. Nothing at `n > 32` by census (only by
construction). The six skipped radii are listed with their exact costs. The
"branch question is immaterial at the prize" reading of §5.2 is arithmetic on two
binomials, not a claim that half (i) is settled — it is not.
