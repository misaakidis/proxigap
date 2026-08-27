# PRIZE ROUND 577 — THE ANTICHAIN AND THE ODDS ARE THE SAME BLINDNESS: the ultrametric Hadamard equality in closed form (`v(e_r) = Σ smallest depths ⟺ one Lucas parity`), and the identification that ODD POINTS HAVE NO DEPTH — they all tie at the top of the tree, where the antichain has nothing to say

**2026-08-27. Horizon route, R573–R576 continued; requested focus: the ultrametric + the strong
antichain.** Most of this round is a re-reading of banked material (B42, B149(ii)(iv), R7's
two-place method rule, `THE_PROOF.md`'s antichain bullet) in the elementary language of R573–R574.
One thing in it is new and is the point of the round: the antichain separates configurations **by
depth**, and the odd points are precisely the ones that have no depth to be separated by — so the
antichain is blind on exactly the sector the fold is blind on, and for the same reason.
Verification: `experiments/r577_hadamard.py`.

---

## 1. The ultrametric, elementary `[banked; B149(ii), R417]`

Take two points of the cycle and fold — double the angle — until they collide. The number of folds
is the distance. The cycle is the leaves of a tree and folding walks toward the root; *the tree is
the metric*.

The one property that matters:

> ### **shallow beats deep absolutely.** Add something deep to something shallow and the result sits at the shallow depth *exactly*. The deep term cannot shift it, and no number of deep terms can gang up on it. There is no carrying (CHAIN §721). Deep things are not small — they are **invisible**.

That is the entire difference from the complex place, where many small terms do cancel a large one.

## 2. The strong antichain `[banked; THE_PROOF.md §"the ultrametric is a strong antichain", B42]`

Because shallow beats deep, a sum can vanish **only if its terms are tied in depth**. A tie is not
one route to cancellation; it is the only route. And the ties are classified: on this cycle the
sole minimal relation is a point and its opposite.

> ### one relation, and pair-freeness has banned it — a pair-free set has **no vanishing sub-sum whatever**; concretely `Res = ±∏(u_i+u_j) ≠ 0`, the one determinant of the proof.

Hence R7's method rule, which this round only restates: *never sum where the metric is an
antichain; never classify where the metric cancels.* Rigidity is a question about **ties**, not
about sizes — that is why the program lives at `𝔮` and not at the archimedean place.

## 3. The ultrametric Hadamard equality, in closed form `[P; verified 3985/3985]`

Work with the sines mod 2 of R574, `g_i = (1+w)^{x_i} + 1`, whose depth is `v(g_i) = lowbit(x_i)`.
Sort the depths `L_1 ≤ … ≤ L_m` and put `S_r = L_1 + … + L_r`; let `L` be the `r`-th smallest,
`a = #{depth < L}`, `b = #{depth = L}`.

> ### **`v(e_r(g)) = S_r` ⟺ `C(b, r−a)` is ODD** — the valuation is the sum of the `r` smallest depths *unless the boundary tie cancels mod 2*, and whether it cancels is a single Lucas parity.

Verified over 3,985 random configurations at `h = 32`: equality predicted and held 2,506 times,
strictly-deeper predicted and held 1,479 times, **zero failures**. This is B149(iv)'s "`v(det) ≥
Σ row-min`, equality iff the leading matrix is nonsingular over `𝔽₂` — decided by Lucas", written
out explicitly on the generators the odd machine actually uses.

*Reading*: the antichain gives you the answer for free whenever the depths are distinct
(`b = 1`, `C(1,1) = 1` odd — equality, nonzero). Ties are the whole of the difficulty, and the
tie-breaker is a binomial parity.

## 4. Odd points have no depth `[the round's new identification]`

Ask where a point sits in the tree. An even address survives a fold, moves onto the smaller cycle
and keeps going, landing at some deep level. An odd address does not survive one fold: its depth
is the minimum.

> ### **the even points spread through the tree at distinct depths, where the antichain separates them instantly; the odd points all pile up together at the shallowest level.** They are tied with one another by construction, and a tie is precisely what the antichain cannot adjudicate.

The two blindnesses are therefore one blindness, and both are the half-turn: *the fold cannot see
odd because odd is what the fold destroys; the antichain cannot see odd because odd has no room to
fall.*

**Consequence, exact.** Specialise §3 to the all-odd tie: `a = 0`, `b = e` (the number of odd
addresses), `r = 3`:

> ### `v(e_3(g)) = 3 ⟺ C(e,3)` odd — **which is exactly R574 §4's leading rung** (`e_3(U) = 0` forces `e ≢ 3 mod 4`). The first rung of the odd ladder *is* the ultrametric Hadamard equality, read at the maximal tie.

Verified separately: 1,247 configurations, zero failures.

## 5. What this buys, and what it does not

**Buys.** It explains, without any computation, why every even cell falls to one fold and every
odd cell survives every fold: the instrument that closes cells is depth-separation, and the odd
sector is depth-degenerate. It also fixes the shape of the remaining work — not "find a better
bound" but "adjudicate one maximal tie".

**Does not buy.** Nothing new is closed. §1–2 are banked; §3 is a closed form for a banked
inequality; §4 is an identification, not a theorem about the residue. The residue's tie is the
one the ladder reaches only to depth `h` (B160(iii)), and this round says why that is structural
rather than a limitation of technique.

## 6. Fences

§1, §2 and R7 are re-readings of banked items and claim no novelty. §3 is proved by the
leading-term count plus Lucas and verified at one scale (`h = 32`, random configurations, degrees
`r ≤ 4`); it is stated for the mod-2 generators `g_i`, not for `e_j(U)` in `ℤ[ζ]` — the two agree
only below depth `h`. §4 is an identification supported by §3's specialisation matching R574 §4
exactly; it is not a proof that the residue's tie cannot be adjudicated, only that the antichain
alone cannot adjudicate it.

**The prize is not proved.**

## 7. Next

**(a)** the maximal tie as the object of study: classify which depth-1 ties can survive the ladder
beyond the first rung; **(b)** whether a *second* metric (the sign channel at depth `≥ h`, or the
archimedean face) separates what depth cannot — that is the only place the two-place doctrine has
left to go; **(c)** fold §3 into the assembly's determinant bookkeeping, where B149(iv) is already
load-bearing.
