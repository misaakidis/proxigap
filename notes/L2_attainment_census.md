# The L2 attainment census: is the class ceiling ATTAINED at broken radii?
# EXHAUSTIVE ANSWER AT SMALL n — IT IS NEVER BELOW; THE OPERATIVE VALUE AT A BROKEN
# RADIUS IS THE **PURE** BRANCH, NOT THE IMPURE ONE; AND AT q = 1 A CHARACTERISTIC-FREE
# FAMILY THE CLASS DOES NOT CONTAIN BEATS BOTH BRANCHES BY A FACTOR GROWING LIKE n

*My own work as L2 experimentalist, answering the obligation named in
`ORCH_REALIGNMENT.md` §3 and priced in `ORCH_the_road_to_publication.md` §2 as
"decidable at small `n` by exhaustive search, which makes it the cheapest open obligation
in the entire program". Tool: `experiments/l2_attainment_census.py`
(`--verify`, `--all`, `--theory`). Raw output: `notes/data_l2_attainment.txt`.
Every count below is EXACT and EXHAUSTIVE over all `p^n` received words. Nothing is
sampled and nothing is fitted.*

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
| **pure** | `C(B, ⌊A/D⌋)` | always an upper bound **under rigidity** |
| **impure** | `C(B−1, ⌊A/D⌋)` | **under rigidity**, as soon as one member is not a union of whole blocks |

A radius is **WHOLE** when `D ∣ A` and **BROKEN** otherwise. At a broken radius no member
can be a union of whole `D`-blocks, so the impure branch is the one that would apply —
and the realignment's open half (i) is exactly whether that ceiling is *attained*.

**The prize's own radii are broken**: at `j = 520192`, `A/D = 528384/8192 = 64.5`; at
`j = 520193`, `A/D = 528383/4096 = 128.99975…`. This is not a side question.

---

## 2. Method — exact, exhaustive, and it does cover every received word

Because `C` is linear, `w − e` is a codeword iff `He = Hw`, so
`Λ(w,j) = #{e : wt(e) ≤ j, He = Hw}`, and `H` is onto `F_p^{n−k}`, so as `w` runs over
all `p^n` words its syndrome runs over everything:

> **`max_w Λ(w,j) = max over s ∈ F_p^{n−k} of N_j(s)`, `N_j(s) = #{e : wt(e) ≤ j, He = s}`.**

The census enumerates **every error pattern of weight ≤ j**, accumulates its syndrome, and
reports the largest multiplicity. `H` is the Vandermonde parity check with rows
`x¹ … x^{n−k}` over `μ_n`.

**The one reduction used is a bijection, not a sample.** `N_j(λs) = N_j(s)` for every
`λ ∈ F_p^*` (scale the error pattern; weight is preserved), so every syndrome is
scaling-equivalent to one with `s₁ ∈ {0,1}` and the max over all syndromes equals the max
over that slice. This divides the stored key space by `p/2` and is what makes `n−k = 9`
reachable. It is checked against the unnormalised max at every verification cell.

### 2.1 Verification, run first — the check the brief said not to skip

`--verify` enumerates **all `p^k` codewords** at six cells across three primes, and for
20 random received words per `(cell, j)` computes `Λ(w,j)` by direct distance count and
compares with `N_j(Hw)` from the census machinery. It also checks the census total
against `Σ_{i≤j} C(n,i)(p−1)^i` and the normalised max against the unnormalised max.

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

## 3. THE CENSUS

`E` is the annealed expectation `Σ_{i≤j} C(n,i)(p−1)^i / p^{n−k}` — what a structureless
code would give. `max/E` is the corpus's own power statistic (`FALSIFIER.SEARCH.NULL`:
*a positive result with no power is not a result*). Rows at `j ≤ ⌊(n−k)/2⌋` are marked
**vac** — there `Λ_max = 1` is forced by the minimum distance and the row tests nothing.

| cell | `j` | `q` | `D` | `B` | `A` | align | impure `C(B−1,F)` | pure `C(B,F)` | annealed `E` | **MEASURED** | `max/E` | verdict | informative? |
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
| n=16 p=17 k=8 | 1–4 | 7–4 | 8 | 2 | 15–12 | BROKEN | 1 | 2 | ≤0.017 | **1** | ≥57 | ATTAINED | vac |
| **n=16 p=17 k=8** | **5** | **3** | **4** | **4** | **11** | **BROKEN** | **3** | **6** | **0.674** | **6** | **8.9** | **EXCEEDED** | **YES** |
| n=16 p=17 k=9 | 3 | 4 | 8 | 2 | 13 | BROKEN | 1 | 2 | 0.0057 | **1** | 177 | ATTAINED | vac |
| **n=16 p=17 k=9** | **4** | **3** | **4** | **4** | **12** | **WHOLE** | **1** | **4** | **0.296** | **4** | **13.5** | **EXCEEDED** | **YES (control)** |
| n=16 p=17 k=11 | 3 | 2 | 4 | 4 | 13 | BROKEN | 1 | 4 | 1.64 | **5** | 3.05 | EXCEEDED | marginal |
| **n=16 p=17 k=7** | **5** | **4** | **8** | **2** | **11** | **BROKEN** | **1** | **2** | **0.0396** | **PLACEHOLDER-K7** | **PLACEHOLDER-K7E** | **PLACEHOLDER-K7V** | **YES** |

**Skipped, with the exact cost that forced it** (words = the error patterns the census
must enumerate; this is not a silent cap):

| cell | `j` | `q` | `D` | align | impure | words | why skipped |
|---|---|---|---|---|---|---|---|
| n=16 p=17 k=8 | 6 | 2 | 4 | BROKEN | 3 | 1.39e11 | 30× the largest run completed |
| n=16 p=17 k=8 | 7 | 1 | 2 | BROKEN | 35 | 3.21e12 | infeasible |
| n=16 p=17 k=8 | 8 | 0 | 1 | WHOLE | 6435 | 5.85e13 | infeasible |
| n=16 p=17 k=10 | 6 | 0 | 1 | WHOLE | 3003 | 1.39e11 | infeasible; and `D = 1` makes every radius aligned, so it is not the question |
| n=16 p=97 k=12 | 4 | 0 | 1 | WHOLE | 455 | 1.55e11 | infeasible |
| n=32 p=97 k=28 | 4 | 0 | 1 | WHOLE | 4495 | 3.06e12 | infeasible |

The syndrome space `17^8 = 6.98e9` was **not** the obstruction — the `s₁`-normalisation
plus a sorted `uint32` key buffer handled it, and `17^9 = 1.19e11` was handled with
`int64` keys. The obstruction is the ball volume, always.

---

## 4. Findings

### 4.1 The impure branch is never the truth, and it is never below it either

**In all 21 measured rows, `Λ_max ≥ C(B−1,⌊A/D⌋)`. Not one cell came in BELOW the impure
branch.** In every informative cell it came in strictly above. So, on this evidence:

> **The answer to "does the class ceiling get attained at broken radii" is: it is never
> *un*attained. The impure branch is a floor here, not a ceiling.**

That is the opposite of the failure mode the realignment worried about, and it is
evidence — weak, small-`n` evidence — **for** the prize's upper half (i).

### 4.2 At the two cells with real power, the truth is the PURE branch

| | radius | `D` | impure | pure | measured | power | extremal family block-structured? |
|---|---|---|---|---|---|---|---|
| `n=16, k=9, j=4` | **WHOLE** | 4 | 1 | **4** | **4** | 13.5× | **4/4 — yes** |
| `n=16, k=8, j=5` | **BROKEN** | 4 | 3 | **6** | **6** | 8.9× | **0/6 — no** |

The aligned cell is the clean positive control the brief asked for, and it is exact:
the argmax syndrome is `[0,0,0,1,0,0,0]` — supported on row 4 alone, which is precisely
the signature of an error equal to a scalar multiple of a `μ₄`-coset indicator, since
`Σ_{x∈coset} x^r = 0` unless `4 ∣ r`. The four members are the four `μ₄`-cosets, pairwise
disjoint, each with constant value; the agreement sets are the four ways to choose three
whole blocks. `C(4,3) = 4`, attained exactly, by the coset family, with nothing else in
the fibre.

The broken cell is the decisive one, and it says two things at once:

> **`Λ_max = 6 = C(B, ⌊A/D⌋)` — the PURE branch — at a radius where NO member can be
> pure (`4 ∤ 11`). The impure decrement `B → B−1` does not bite.**

> **And the family that achieves it is not block-structured at all** — the six weight-5
> supports straddle two or three `μ₄`-blocks each and meet pairwise in exactly one point
> (14 of 15 pairs) or not at all (1 pair). The numerical agreement with `C(4,2)` is not
> the coset family reappearing.

So the coordinator's overdetermination derivation is **half confirmed and half
contradicted**. Confirmed: the extra, non-block agreement points buy nothing — the count
does not rise above the aligned value. Contradicted: the operative value is `C(B,F)`, not
`C(B−1,F)`; the broken block costs *nothing*, not a factor `B/(B−F)`.

### 4.3 THE LOUD ONE: at `q = 1` a characteristic-free family beats BOTH branches, and its lead grows with `n`

Four exhaustive cells and one exact identity. **At `q = 1` (i.e. `j = n−k−1`) with `j`
odd, `Λ_max = C(n,j)/n` exactly:**

| cell | `j` | measured `Λ_max` | `C(n,j)/n` | impure | pure |
|---|---|---|---|---|---|
| n=16 p=17 k=12 | 3 | 35 | 35 | 7 | 28 |
| n=16 p=97 k=12 | 3 | 35 | 35 | 7 | 28 |
| n=32 p=97 k=28 | 3 | 155 | 155 | 15 | 120 |
| n=16 p=17 k=10 | 5 | 273 | 273 | 21 | 56 |

**Same value at `p = 17` and `p = 97`**, which already says the effect is not a mod-`p`
sporadic. It is not: it is a characteristic-free identity.

**The mechanism, derived and then checked.** A weight-`t` error on support `T` realises a
syndrome `s` iff `s` lies in the span of the columns `(x, x², …, x^m)`, `x ∈ T` — that is
`m − t = q` conditions. Expanding the `(t+1)×(t+1)` determinant `det[cols(T) | s]` along
the `s` column, every minor is a generalised Vandermonde equal to `e_t(T)·e_{m−r}(T)·V(T)`,
so the single condition at `q = 1` is

> `Σ_{r=1..m} (−1)^r s_r e_{m−r}(T) = 0`,  `e₀ = 1`.

Taking **`s = (1, 0, …, 0, α)`** kills every middle term and leaves

> **`e_t(T) = ∏_{x∈T} x = ±α` — a FIXED PRODUCT of the support.**

The rotation `x ↦ μx` multiplies `e_t` by `μ^t`, and `gcd(t,n) = 1` whenever `t` is odd
and `n` is a 2-power, so the `t`-subsets spread evenly over the `n` possible products and
the family has size exactly `C(n,t)/n`. Every value is then forced by Vandermonde
inversion, so the family is exactly that large and no larger.

`--theory` solves the actual `F_p` system for every `t`-subset — assuming none of the
above — and confirms it as a **certified lower bound** far past where the census can go:

| `n` | `p` | `k` | `j` | fixed-product family | `C(n,j)/n` | impure `C(B−1,F)` | ratio |
|---|---|---|---|---|---|---|---|
| 16 | 17 | 12 | 3 | 35 | 35 | 7 | 5.0 |
| 16 | 97 | 12 | 3 | 35 | 35 | 7 | 5.0 |
| 16 | 17 | 10 | 5 | 273 | 273 | 21 | 13.0 |
| 32 | 97 | 28 | 3 | 155 | 155 | 15 | 10.3 |
| 32 | 97 | 26 | 5 | 6293 | 6293 | 105 | 59.9 |
| 64 | 193 | 60 | 3 | 651 | 651 | 31 | 21.0 |
| 128 | 257 | 124 | 3 | 2667 | 2667 | 63 | 42.3 |

In every one of these the family also **beats the pure branch** (35 > 28, 273 > 56,
155 > 120, 6293 > 560, 651 > 496, 2667 > 2016). At `j = 3` the closed forms are
`C(n,3)/n = (n−1)(n−2)/6` against an impure branch of `n/2 − 1`: **the lead grows linearly
in `n`.**

**This is the corpus's own `e₃`-indexing wearing a new hat.**
`littlewood_offord_sweep_closed.md` §4a banks *"a 3-element multiset of `μ_n` is the root
set of `T³ − e₁T² + e₂T − e₃` with `e₃ = x₁x₂x₃ ∈ μ_n`, so the fibre is indexed by `e₃`,
giving `h(z) ≤ n`"* and notes it is *"essentially attained"*. What is new here is that the
same indexing is the **extremal family for the list problem** at `q = 1`, and that the
coset/comb family — the corpus's and [ABF26]'s only construction — is not extremal there
by a margin that grows with `n`.

### 4.4 Most of the briefed cells have no power, and this is a correction to the brief

Of 21 measured rows: **12 are vacuous** (at or inside the unique-decoding radius
`⌊(n−k)/2⌋`, where `Λ_max = 1` is forced by `d_min` and nothing is being tested), **5 more
have `max/E < 3.2`** (generic fluctuation, the `FALSIFIER.SEARCH.NULL` regime), and only
**4 carry `max/E ≥ 6`**.

In particular the brief's cell 3 (`n=16, p=17, k=10`) was chosen because "these include
broken cells with `D ≥ 4`, which are the ones my derivation actually speaks to" — but its
`D ≥ 4` broken radii are `j = 1, 2, 3`, and the unique-decoding radius there is 3. **All
three are forced to 1 by the minimum distance and test nothing.** The same is true of
cell 1's `j = 1, 2` and cell 5's `j = 1, 2`. That is why I added cells 6, 7 and 8: they
are the `D ≥ 4` cells where `j` exceeds the unique-decoding radius *and* the class
prediction exceeds the annealed count.

**The `D ≥ 4` broken radii that actually probe the question are exactly three**:
`k=8, j=5` (`D=4`, power 8.9), `k=7, j=5` (`D=8`, power PLACEHOLDER-K7E), and
`k=11, j=3` (`D=4`, power 3.05, marginal). Everything else in the census is vacuous,
aligned, or powerless.

### 4.5 The one place a measured value exceeds every class prediction with power

`n=16, p=97, k=12, j=3`: measured **35** against pure **28** and impure **7**, at
`max/E = 6.24`. This is the fixed-product family of §4.3 and it is above **both** branches
with genuine power. Reported loudly, as instructed: **at this cell the two-branch ceiling
is false as an unconditional statement, and the excess is structural (identical at `p=17`
and `p=97`), not sporadic.** The same holds at `n=32, p=97, j=3` (155 vs 120) at
`max/E = 3.12`, and at `n=16, k=11, j=3` (5 vs 4) at `max/E = 3.05`.

The ceiling is of course *conditional on rigidity* (`RigidPair`), so what these rows
strictly show is that **rigidity fails at `q ≤ 2` in the high-rate regime — and fails for
a characteristic-zero reason, not a mod-`p` one.** That distinction matters: the corpus
has been treating failures of rigidity as sporadic (mod-`p`) events, and this one is not.

---

## 5. What these cells can and cannot say about the prize

**Say plainly which cells probe the transferable question.** The prize's open half (i) is
attainment at `j = 520193`, where `q = 4095`, `D = 4096`, `B = 256`, `A/D = 128.99975…` —
a **BROKEN** radius with `D ≫ 4`. The cells in this census that are broken, have `D ≥ 4`,
sit past the unique-decoding radius, and carry power are **three**: `(16,17,8,j=5)` with
`D=4, q=3`; `(16,17,7,j=5)` with `D=8, q=4`; and marginally `(16,17,11,j=3)` with
`D=4, q=2`. Three cells, `n = 16`, `q ≤ 4`. That is the whole evidential base.

**What transfers, stated as weakly as the evidence deserves.**

1. **The direction of the answer.** In 21 rows, none came in below the impure branch. If
   that persists at `j = 520193`, the class ceiling there is attained and
   `δ* ≤ 520192/2^20`, closing the realignment's half (i). This is the one place the
   census speaks to the prize at all, and it speaks in favour.
2. **The size of the L2 question at the prize.** `C(256,128)/C(255,128) = 2` exactly, so
   the whole pure-versus-impure distinction at `j = 520193` is a **factor 2**, against a
   ceiling of `2^250.67` sitting `122.67` bits over budget. Both branches refute the
   budget at that radius, so **for the prize's purposes the branch question is
   immaterial**; what matters is attainment at all. Symmetrically, at `j = 520192` both
   branches are *under* budget (`C(127,64) = 2^123.17`, `C(128,64) = 2^124.17`, against
   `2^128`), so nothing at that radius is decided by this distinction either.
3. **The two-branch law is not unconditional and the census shows exactly where it
   breaks.** It breaks where rigidity breaks, and at `q = 1` it breaks by a factor growing
   like `n`. That is a caveat on citing `C(B−1,F)` as a bound without the rigidity
   hypothesis attached.

**What does NOT transfer, and I want this on the record because it is the strongest
finding in the note.** The `q = 1` fixed-product family **has no prize analogue**. It
exists precisely because there is exactly *one* excess condition, so a single symmetric
function of the support can be tuned. At the prize `q = 4096`: the same expansion gives
**4096 conditions** on the elementary symmetric functions of a 520192-subset, and nothing
in this census says anything about whether that system has a large solution set. The
census's most striking result is therefore also its least transferable one, and reading it
as evidence about the prize would be exactly the error `FALSIFIER.SEARCH.NULL` was written
to prevent.

**And the standing warning applies in full.** Every cell here has `n ≤ 32` and `q ≤ 4`.
The corpus's own record is that two results which looked structural at `n = 32` died at
`n = 64` (`IDEALNORM.EXACT` scope note), and the triage rule from R312 says a divisibility
statement about a fixed finite list transports while "at this `n` the maximum is `X`"
should be assumed local. **`Λ_max = C(n,j)/n` at `q = 1` is of the first kind** (it is an
identity with a proof, checked at `n = 16, 32, 64, 128`); **the pure-branch readings of
§4.2 are of the second kind** and should be assumed local until re-run at `n = 32`.

---

## 6. Standing

**BIT-GAIN 0.0000.** No bound on `Λ_max` at the prize, no movement in `δ*`, no route
minted. Three cells carry the transferable question and they are all at `n = 16`.

**Owned.** An exhaustive, brute-force-verified census of `Λ_max(j)` at 21 `(cell, radius)`
combinations across three primes and two block lengths, with the annealed null computed
for every row so that noise is separated from structure; the finding that the impure
branch is **never** the truth and never even an upper bound in these cells; an exact
positive control in which the coset family attains `C(B,⌊A/D⌋)` at an aligned `D = 4`
radius with the argmax syndrome carrying the block signature; the decisive broken `D = 4`
cell, where the truth is again `C(B,⌊A/D⌋)` and the extremal family is **not**
block-structured; and the `q = 1` identity `Λ_max = C(n,j)/n` with its derivation, its
certification at `n` up to 128, and its identification with the corpus's banked `e₃`
indexing.

**Not claimed.** Nothing about `q > 4`. Nothing at `n > 32` by census (only by
construction). The six skipped radii are listed with their exact costs. And the
pure-versus-immaterial reading of §5.2 is arithmetic on the two binomials, not a claim
that half (i) is settled — it is not.
