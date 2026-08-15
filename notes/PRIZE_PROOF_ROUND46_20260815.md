# THE PRIZE, RIGOROUSLY — ROUND 46: crystals and sporadics are anti-correlated, and R45's headline needs splitting
**2026-08-15.** Round 45 ranked frequency sets by **total** solutions. That statistic conflates two
populations with opposite meanings, and separating them corrects the headline and exposes a
mechanism.

> **The two populations move in opposite directions.** Across all `w`-subsets of frequencies, as the
> number of fold levels touched rises, **crystals vanish and sporadics appear**:
>
> | levels touched | sets | median sporadics | fraction with **zero** sporadics |
> |---|---|---|---|
> | 1 | 60 | **0** | **1.000** |
> | 2 | 275 | 0 | 0.782 |
> | 3 | 120 | **8** | **0.067** |
>
> **A one-level row set has a large crystal space and no accidents at all; a three-level set has no
> crystals and nothing but accidents.**
>
> **The correction.** R45's claim that the band is extremal holds for the **total** — which is the
> right statistic for the prize, since every band-vanishing pair contributes to `B`. It does **not**
> hold for the sporadic count: at `(16,2,4,97)` the band `{1,2}` is **rank 74 of 105**, in the worst
> quartile, and 45 of the 105 sets have zero sporadics while the band has 56.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. The two statistics answer two different questions

| statistic | what it measures | which question |
|---|---|---|
| **total** band-vanishing pairs | the list size `\|Λ\|`, hence `B`, hence `ε_mca` | **the prize** — crystals and sporadics both count |
| **sporadic** pairs only | whether the blocks are the only structured family | **the completeness/milestone question** |

R45 measured the first and stated a conclusion that reads as if it settled both. It does not.

## 2. Separated, at three cells

A pair is a **crystal** for a row set `R` iff every row vanishes in `Z[ζ_n]` — tested by exact norms,
not inferred.

| cell | band | sporadics | crystals | total | rank by **sporadics** | sets with zero sporadics |
|---|---|---|---|---|---|---|
| `(16,3,4,97)` | `{1,2,3}` | **0** | 6 | 6 | **1 of 455** | 283 of 455 |
| `(16,2,4,97)` | `{1,2}` | **56** | 6 | 62 | **74 of 105** | 45 of 105 |
| `(16,3,4,193)` | `{1,2,3}` | **0** | 6 | 6 | 65 of 455 (tied) | 351 of 455 |

At `w = 3` the band's six solutions are **all crystals and no accidents** — better than R45's "rank 1
of 455" conveyed, because the six are the honest block family rather than a residue of noise. At
`w = 2` the same band carries 56 accidents and sits in the worst quartile.

## 3. Why the band nonetheless wins on the total: accidents replace crystals, and there are more of them

At `(16,3,4,97)`, comparing the band with the sets that touch the maximum three levels:

> **band** `{1,2,3}`: 2 levels ⟹ `d₀ = 4` ⟹ crystals of size 4 exist ⟹ **6 crystals + 0 sporadics = 6**
> **3-level sets**: `d₀ = 8` ⟹ no crystal of size 4 exists ⟹ **0 crystals + 8 sporadics = 8**

Touching one more level **does** destroy the crystal family — exactly as Theorem R-A and R-X predict,
since more levels forces a larger `d₀` and a coset then has more elements than `a`. But the total
goes **up**, because the vacated room fills with mod-`p` accidents, and there are more of them than
there were crystals.

> **Killing the structured family does not pay.** The crystal count is small and rigid; the accident
> count is larger and fills whatever space the constraints leave. The contiguous band sits exactly at
> the turning point — the crystal space reduced to its smallest nonzero size, before the accident
> supply takes over. That is why it minimises the total.

This is the design-side view of the corpus's `MILE.NO.COUNTING` — *"structure is invisible to
counting"* — and it is the first time the two populations have been watched trading off against each
other under a controlled change of the problem.

## 4. Consequence: the two grand challenges pull in opposite directions

`LANDING` §9 asks whether the list-decoding and MCA challenges collapse into one. On band design they
do not, and the tension is now quantified:

- **Minimising the list** (the prize) wants the *total* minimised — achieved near the contiguous band,
  where a small crystal family is preferred to a larger accident population.
- **Minimising sporadics** (completeness) wants *one level* — all-odd row sets, which admit **zero**
  accidents at every cell tested, but pay with a crystal space of 210 against the band's 6.

**A row set cannot do both**: crystals and sporadics are anti-correlated across the whole space of
`w`-subsets, and the total is minimised strictly between the extremes.

## 5. Fences

§2's crystal/sporadic split is exact — characteristic-zero vanishing tested by integer norms over
`Z[ζ_n]` for every row, not inferred from `p`-independence. §2 and §3 are exhaustive over **all**
`w`-subsets of `{1,…,n−1}` at the stated cells, with solution counts computed by syndrome bucketing
over all `C(n,a)` subsets. All at `n = 16` and `a = 4`; the third row shows the `p`-dependence of the
*ranking* (65 rather than 1 at `p = 193`, from ties at zero), so ranks are prime-specific while the
"zero sporadics" property of the band at `w = 3` holds at both primes tested. §3's mechanism is stated
for `a = 4`, where `d₀ = 8 > a` makes the crystal family empty; at other sizes the turning point moves
and this was not mapped. §4's claim that a row set cannot do both is read off the anti-correlation in
§1 and is **not proved**. **The prize is not proved.**
