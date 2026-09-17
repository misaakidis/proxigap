# `Q.ladder_rungs` answered: rungs 3…k−1 give nothing new, and the ladder stops at the octave

*2026-09-17. Harness `experiments/ns1003et_ladderrungs.py` (`PASS L1 … L5`). A frontier question
closed, negatively. Nothing here proves `(K1)`.*

---

## 0. The question, and two corrections to it

The corpus frontier carries:

> **`Q.ladder_rungs`** — *"The fold ladder gives `e_j(π^t T) = 0 mod 2` at every level `t`. Rung 1
> is 416-A and rung 2 is 418-E. What do rungs 3..k−1 give?"* — downstream count **0**, gloss
> *"unknown — and that is the point: **the range was never touched**."*

**(i) The entry is stale.** `R426-O` already proved the address-digit law **at rung 3**
(*"426-O address-digit law at rung 3 — proved; leading coefficient `C(M₁,ν)`"*), and `426-P`/`426-Q`
give the closed form that subsumes the whole ladder. Rung 3 was touched, a month before the
frontier said it wasn't.

**(ii) There is no rung-by-rung structure to find.** Rungs 1, 2, 3 and every higher rung are **one
law** (§2). That is the substantive answer, and it is why the question had no downstream.

> ⚠ A terminology collision cost the first pass here and is worth recording: **"rung" in
> `Q.ladder_rungs` means the `u`-adic *digit*, not `safety(a)`**. Most of the corpus's "rung 3"
> hits (TIV at rung 3, rung-`a` pencils) are the *other* sense and are unrelated.

## 1. The closed form `[P]`, exact over ℤ

With `w_c := 1 − ζ^c` and `h_ν := e_ν(\{w_c : c ∈ T\})`, substituting `θ = z/(1+z)` in
`∏_c(1+ζ^c z)` gives

> **`e_j(T) = Σ_ν (−1)^ν \binom{t−ν}{j−ν} h_ν`**

— an identity over `ℤ`, not merely mod 2. (This is `418-A`/`426-O` re-derived in the `(K1)`
coordinates; verified 1206 cells, 0 bad.)

## 2. The rung law — all `ν` at once `[T]`

`v(1 − ζ^c) = 2^{v₂(c)}`, so the ladder is a **knapsack on the lowbit census**
`N_i := \#\{c ∈ T : v₂(c) = i\}`:

> **`v(h_ν) ≥`** the greedy fill — take `ν` from the cheapest level up; landing at level `i` having
> taken `r` there gives `Σ_{l<i} N_l 2^l + r·2^i` — **with equality iff the single binomial
> `\binom{N_i}{r}` is odd**, i.e. by Lucas **iff `bits(r) ⊆ bits(N_i)`**.

Verified 1206 cells, 0 bad. **The leading coefficient is one binomial, not a product**, because the
greedy choice is forced except at the level where the fill lands.

So **rung `ν` reads one binomial mod 2, and as `ν` runs the ladder reads off the binary digits of
the lowbit census**:

| rung | reads | is |
|---|---|---|
| 1 | `N_0` (the odd elements) | **416-A** |
| 2 | `N_1` | **418-E** ("bit-0 and bit-1 counts both even") |
| 3 | `N_2` | **426-O** |
| 4 … k−1 | `N_3 … N_{k−1}` | **the same formula** |

`L3` checks `ν = 1,2,3` are one law at three values of `ν`. **Rungs 3…k−1 contain no new
phenomenon.**

## 3. Fold-injectivity, in the ladder's own coordinates `[P]` + `[T]`

Levels `i ≥ k` are `c ∈ \{0, h\}` — an **antipodal pair**. So

> **fold-injectivity says exactly `N_{≥k} ≤ 1`.**

Verified, max 1 over 139 776 sets. The hypothesis constrains **one level, the deepest**, and nothing
else. That is a clean statement and it is the one reusable thing this note produces: the lowbit
census `(N_0,…,N_k)` is a coordinate system in which the hypothesis is a single inequality.

## 4. Why it does not help — the ceiling `[T]`

`426-P` deletes a term whose coefficient `\binom{t−ν}{j−ν}` is even, justified because *"`v(2) =
2^{a−1}` is beyond every digit we are reading"*. **That premise holds only while `v < v(2) = h`,
i.e. at depth 0.** At depth `≥ 1` the deleted terms return at valuation `v(h_ν) + h·v₂(C)`, their
leading coefficients **combine** rather than merely tie, and the analysis breaks.

Measured. On small sets the criterion looks perfect — and that is a trap: **`max v(e_j) = 0` there**,
so it is 100 % of the trivial regime. On sets that actually carry depth (the wall family
`V = ℤ/h ∖ \{0,h/2\}` with a deterministic spread of sections, `max v = 24 = 1.5h`, 90/390 cells at
depth `≥ 1`):

> **180 correct, 210 wrong — 54 % failure.**

**The ladder is a depth-0 instrument.** It does not reach the regime where `(K1)` is hard, which is
`depth ≥ 1` by every measurement in `THE_ONE_OPEN_PROBLEM`.

## 5. What to take away

- `Q.ladder_rungs` should be **closed**: rungs 3…k−1 give the same law as rungs 1–2, and the answer
  to "what do they give" is *the lowbit census, read through Lucas, below the octave only*.
- The frontier's *"never touched"* gloss is wrong and should be corrected — `426-O` did rung 3.
- The one **positive** residue: `N_{≥k} ≤ 1` is fold-injectivity in ladder coordinates, and the
  lowbit census is a coordinate system worth keeping.
- This is a fourth instance of the campaign's recurring failure mode — **a law verified where the
  phenomenon is absent**. The first pass here reported 100 % coverage on a sample whose maximum
  valuation was **zero**. Compare `M.bounded_flip_weight_suffices`, `M.teichmuller_avoidance`,
  `M.three_adic_unit_law`. **Check that the sample carries the phenomenon before reading a
  coverage number**; `L5` asserts `deep > 0` for exactly this reason.

## Fence

§1 and §3 are proved and verified; §2 is `[T]` at `h = 16` over the stated census; §4 is `[T]` on
the stated deterministic sample and is a measurement of *this* criterion, not a proof that no
refinement of the ladder reaches depth. The claim that `426-O` predates the frontier entry is a
reading of the round note's own section list.

**The prize is not proved.**
