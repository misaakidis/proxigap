# THE PRIZE — ROUND 150: reconsidering 149 — line-covariance was the wrong notion, the correct dynamics are cluster tries with affine fold-lines, and two errors are repaired

**2026-08-16.** Prompted to reconsider R149's framing. The reconsideration found two genuine
errors, repaired both, and the corrected picture is sharper: the family-level classification
survives (and simplifies), while the word-level survival turns out to be an explicit
**affine-line incidence recursion** — self-similar, as everything in this problem ultimately is,
but now inside finite-dimensional explicit coordinates.

## 1. The two errors in R149

**Error 1 — "both-odd pairs die" is false at the family level.** A both-odd line
`{x^e + tx^f}` folds to `βx^{e′} + βt·x^{f′}`: no *fixed* line absorbs it (the basepoint moves
with `β`) — my rank test correctly reports non-line-covariance — but the union over `β` is the
**2-parameter cluster** `F_{{e′,f′}}`. The attack family does not die; it *grows a parameter*.
Line-covariance was too narrow a notion: the adversary's objects must be clusters from the start.

**Error 2 — but "clusters always survive" is also false at the word level (measured).** The
both-odd word's fold-orbit `(β, βt)` has a **frozen parameter ratio** `t`; measured at
`(e,f) = (11,9)`, `n = 16`: upstairs agreement 9/16, downstairs agreement **4/8 for every one of
the 96 challenges** — total death, while the C.5 even-odd word (`λβ` sweeping) survives for
40/97 challenges (R148). Family-covariance and word-survival are different things, and R149
conflated them. What the rank condition was *really* detecting is the **β-sweep vs β-freeze**
distinction.

## 2. The corrected classification (what is actually true, all verified)

> **(a) Family dynamics (exact, unconditional).** Every monomial cluster `F_T` is
> fold-covariant: `F_T → F_{⌊T/2⌋}`, coefficients recombining by the R125 fiber map
> `λ′_g = Σ_{⌊e/2⌋=g} λ_e β^{e mod 2}`. No condition on `T` — the both-odd repair.
>
> **(b) The trie structure (exact).** Exponents `e, f` **merge at fold-step `msb(e⊕f)+1`** —
> R149's depth formula was the *collision time*, not a death time. The cluster's parameter
> count at level `j` is the trie width `|⌊T/2^j⌋|` (C.5 `{10,9}`: widths `2,2,1,1` — death at
> the collision, matching R148's measured trajectory exactly). Two monotonicity facts, proved:
> **high stays high** (`e ∈ [2^{m−1},2^m) ⟹ ⌊e/2⌋ ∈ [2^{m−2},2^{m−1})` — high clusters are
> forever-covariant attacks) and **width is nonincreasing** — so the binding structural
> constraint is the top level.
>
> **(c) Word-level survival = affine-line incidence (exact coordinates, new).** A word
> `Σ_{e∈T} λ_e x^e` folds to the downstairs cluster point
> ### `λ′_g(β) = A_g + B_g·β`, `A_g = Σ_{even e ↦ g} λ_e`, `B_g = Σ_{odd e ↦ g} λ_e`
> — **an affine line in the downstairs parameter space**. The word survives a `β`-fraction equal
> to the incidence of this line with the downstairs *good locus* (parameters whose word is
> `δ`-close). β-sweep (`B` independent of `A`) = survivable (C.5: 40/97 measured); β-freeze
> (`B ∥ A`, e.g. both-odd) = death (0/96 measured). **Law 3 (MCA = line–tube incidence) recurs
> *inside* the cluster coordinates at every level — the survival recursion is self-similar.**

## 3. What survives from R149, what changes

| R149 claim | status after reconsideration |
|---|---|
| bit-drop law `fold_β(x^e) = β^{e mod 2}x^{⌊e/2⌋}` | **stands** (exact) |
| covariant families = monomial clusters | **stands, simplified**: *all* clusters, no parity condition |
| depth formula `msb(e⊕f)+1` | **reinterpreted**: it is the **trie collision time**; the divisibility quirk was line-bookkeeping (whether the basepoint's dropped bits stay zero) |
| "both-odd ⟹ death" | **wrong at family level** (grows a cluster), **right at word level for frozen ratios** (measured 0/96) — the correct dichotomy is β-sweep vs β-freeze, i.e. `B ∦ A` vs `B ∥ A` |
| attacks = high clusters = border-rank strata | **stands** (high-invariance now proved as the reason they persist) |
| count ceiling `2^{126.895}` | **stands** (independent of the repaired parts) |
| "S4 solved ⟹ all-words reduces to N4" | **revised to N4′** below |

## 4. N4′ — the corrected reduction

The classification now says: every fold-surviving attack lives inside an explicit trie of
monomial clusters, with the word's `β`-orbit an explicit affine line at each level. So:

> **N4′ (the remaining all-words content, FRI frame).** Bound, at each level, the fraction of
> challenges for which the affine fold-line `A + βB` meets the good locus — where the good locus
> at level `j` is itself defined by level `j−1`'s question. By (b)'s monotonicity the ambient
> structure only shrinks down the tower, and the base is inside Johnson (a theorem); the content
> is the per-level incidence bound, which is `ε_mca`-shaped one level down.

This is weaker than R149's advertised reduction ("count the covariant families and be done") —
the survival recursion does not disappear — but it is *exact*, and the genuine gain stands: **the
attack space is finite-dimensional and explicit at every level** (tries + affine lines in named
coordinates), rather than "all words." The self-similarity is not a failure of the frame; it is
the frame — the recursion's fixed point is where the prize's parameters sit (R146), and N4′ is
the local (one-level) statement whose iteration is the whole safety half.

## 5. Fences

§1's measurements: `(11,9)` at two `t`-values, all 96 nonzero challenges, exact interpolation
distances; the C.5 comparison is R148's full sweep. §2(a) verified on random 4-clusters (R149)
plus the both-odd reachability argument (reparametrization `s = βt`, all `u ≠ 0`); (b)'s two
monotonicity facts are one-line bit arithmetic, checked exhaustively for `m ≤ 8`; (c)'s
coordinates are exact algebra, and the sweep/freeze dichotomy is measured at one pair each —
the general `B ∥ A ⟺` freeze statement is derived, not swept. §4's N4′ is a *formulation*; no
bound moved. R149's note should be read with this round's table; its commit stands as history.
**The prize is not proved.**
