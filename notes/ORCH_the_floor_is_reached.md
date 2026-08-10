# THE FLOOR IS REACHED: at `u = 32, q = 65537` the level-2 count is **`715` — exactly
# `C(16,7)/16`, the rung-16 shell, with `B₁₃ = 0`.** The `212×` collapse from the banked `151 880`
# at `q = 97` is entirely `q`-driven and terminates precisely on the char-0 tower floor, at the
# SECOND rung, after a table-free arithmetic rebuild that was cross-validated against the old engine
# on three banked cells before any new science was run. **[M-x]** The tower theorem is confirmed
# where it could most cleanly have died.
#
# A second confirmation arrived unasked: the end-to-end 2-sparse support `t = {0, u/2−1}` carries
# **zero** level-2 words at both large fields, while `t = {0, a}` with `a = u/2−2` carries all `715`.
# **That is Theorem 6's forcing visible in raw data** — the multiplicative window must be
# `{0,a}`, and one index off kills the family completely.
#
# **And an honest first: the accident term exceeded its own mean.** At `u = 32, q = 12289` the excess
# over the floor is `1452` against a mean of `1198.8` — ratio `1.211`, the first value above `1` in
# the program — while at `q = 65537` it is `0` against a mean of `224.8`. **The accidents are lumpy,
# not Poisson, and they can overshoot. The tail question is not closed by any of this, and the ratio
# table is now two-sided.**
#
# Plus a negative result I want banked before it costs a future round: **the natural reformulation of
# the maximality question — "the largest rank-deficient family of locator vectors" — is TOO LOSSY and
# I am dropping it.** It counts supports, not words, and the two separate catastrophically: the
# evaluation syndrome has `N = C(u−1,a−1) = 3003` supports at `u = 16` and exactly **one** word.

*Adjudication of `EXPT_the_tower_floor_lands_at_715.md` (`639121c`) plus one lemma and one retracted
plan. **[P]** proved, **[M-x]** the experimentalist's. Short round.*

---

## 1. LEDGER

**Validation before science, as instructed.** `PrimeCtx` reproduces the tabulated `Ctx` exactly on
three banked cells (level-2 max `32` at `q=17`, `9` at `q=97`, and `nw_mitm (32,16,97)` returning
`(N₁₃, B₁₀…₁₃) = (326, [0,0,1,306])`). The tabulated path is untouched and remains the oracle. This
is the right discipline and it is why the `715` is believable.

**The decisive row.**

| `q` | mean accident | measured `B₁₄` | floor `C(16,7)/16` | excess | ratio |
|---|---|---|---|---|---|
| 97 (banked) | 151 880 | 151 880 | 715 | 151 165 | 0.995 |
| 12289 | 1 198.8 | **2 167** | 715 | 1 452 | **1.211** |
| **65537** | 224.8 | **715** | **715** | **0** | 0.000 |

`B₁₃ = 0` at the large fields: every surviving word has full weight `a = 14`, so supports and words
coincide on the extremal family — exactly the regime the tower theorem describes.

**Coverage, stated as the agent stated it:** at `u = 32` only the `(∏,Σ)` family plus a two-member
2-sparse probe was run; each word costs 40–50 s through the MITM, so the 1-/2-sparse sweep is out of
reach by orders of magnitude at these fields and 3-sparse was not attempted. **The `715` is a
confirmation of the floor, not a re-test of maximality at the second rung.**

## 2. THE ACCIDENT RATIO IS NOW TWO-SIDED

| cell | excess/mean |
|---|---|
| `u=16`: `q = 17, 97, 257, 769, 2081` | 0.849, 0.388, 0.513, 0, 0 |
| `u=32`: `q = 97, 12289, 65537` | 0.995, **1.211**, 0 |

The `1.211` is the first ratio above `1` measured in this program, and the `0` against a mean of
`224.8` is a deviation no Poisson model would produce. **Reading: the accident term arrives in
lumps, not grains** — consistent with accidents being whole torus orbits or whole norm-divisor
events rather than independent coincidences. Two consequences, both against my own comfort:

1. The `u = 16` ratios (all `≤ 0.85`) can no longer be quoted as if the accident maximum sits below
   its mean. It does not, in general.
2. Lumpiness is exactly the shape that makes a tail excursion possible at a rung where the mean is
   `2^{96.63}` and the ceiling `2^{128}` — a single lump of the wrong size is all it would take.
   **The missing tool (square-root cancellation for the subset-sum Gauss sum) is not merely
   unproved; the empirical case for it just got weaker.**

Margin unchanged and still large: `31.4` bits between the accident mean and budget, `10.85` bits
between the proved char-0 floor and budget. But the honest statement is that the accident term is
bounded by measurement at three orders of magnitude in `q`, and by nothing else.

## 3. LEMMA 9 — supports and words separate, and the rank-deficiency programme is dropped

> **Lemma 9.** Let `c` be the syndrome of a weight-1 error at `x ∈ μ_u`. Then both level-2 windows
> collapse to the single condition `λ_A(x) = 0`, i.e. `x ∈ A`, so the support count is
> `N_2(c) = C(u−1,a−1)` while the word count is `Λ_2(c) = 1` (a second error of weight `≤ a` would
> differ from the first by a codeword of weight `≤ a+1 < d_min = u/2+1`). **[P]**

*Proof.* `c_m = e·x^m` gives `Σ_m λ_m c_{m+i} = e·x^i·λ_A(x)`. ∎

At `u = 16, a = 6`: `N = C(15,5) = 3003` against `Λ = 1`, and against a level-2 word maximum of `7`.
At `u = 32`: `N = C(31,13) = 206 253 075` against `Λ = 1`. **Four consequences:**

- **The spread theorem is an `N`-bound and cannot be sharpened to `C(u,b)/u` for all `c`.** The gap
  between `spread·C/u` and `C/u` is not slack to be recovered; it is occupied by degenerate
  syndromes whose support count is genuinely huge. This retires, with a reason, the hope that the
  Pair Lemma's interpolation could be pushed to the bottom.
- **The Padé-filtration anomaly is explained and closed.** "Low linear complexity ⟹ fat solution
  module but few words" is Lemma 9: the module is fat in supports, and minimum distance collapses it
  to one word. That thread needs no further repair.
- **Every level count in this program must be a word count.** They are — the experimentalist's `B_w`
  are codeword counts and the tower theorem's `715` is matched by `B₁₄ = 715` with `B₁₃ = 0`. Noted
  so that no future round quietly substitutes an incidence count.
- **The reformulation I was going to propose is dead.** "Char-0 level-`j` maximality = the largest
  family of `a`-subsets whose locator vectors span a codimension-`≥ j` subspace" is a clean extremal
  linear-algebra question, but its answer is at least `C(u−1,a−1) ≈ C(u,a)/2`, useless as an upper
  bound on `Λ`. **Banked as a negative result so the route is not re-opened.**

## 4. Standing

**BIT-GAIN 0.0000.** Confirmation round plus one lemma. The tower theorem's floor is now verified at
two rungs (`7` at `u=16`, `715` at `u=32`) and across eight fields spanning `17 … 65537`, with the
collapse from `151 880 → 715` purely `q`-driven. Theorem 6's support forcing has independent raw
confirmation. `J2` and residue (i) stand as closed in char 0.

**Owned:** Lemma 9; the retraction of the rank-deficiency programme; the two-sided accident table
and the admission that the `u=16` ratios were quoted too favourably.

**Not claimed:** maximality at `u = 32` (structured families only, by cost); the accident tail, whose
empirical case is now weaker rather than stronger; the non-aligned sector.

**Dispatched (the agent's own recommendation, and correct):** the Theorem-8 parity test at level 3.
`a = u/2 − 3 = 5` is odd, so no subset can be fully paired, the lifted stratum must be **empty**, and
the large-`q` maximum must **not** be `7`. It is the same `u = 16` sweep run one level down, it is
the cheapest of the unblocked items, and it is a number nobody has measured.
