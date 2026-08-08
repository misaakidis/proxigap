# BRIEF — R306: the m-dependence — the p=7937 outlier, and the λ-ring/ghost framing

Committed BEFORE the round. Seventh brief under R298's remedy.

## Why this round, and why these two things together

`THE_RESIDUE.md` §5 lists SEVENTEEN excluded tool classes, each with a structural reason. I
read it before writing this brief — the first time I have done that, and it is the fix R300
named ("the corpus's negative knowledge is not reachable from where briefs get written").
Against that list almost everything I would have reached for is already dead. Two things
survive, and they are the empirical and algebraic faces of the SAME parameter.

`THE_RESIDUE` names the binding difficulty outright: monotonicity in w collapses the window to
a single threshold but **"gives no leverage on uniformity in `m`, which remains the binding
difficulty."**

## HALF ONE — the one measured sign of arithmetic structure, never chased

`THE_RESIDUE` §6, its own words:

> "**the `p = 7937` outlier is the first sign of genuine arithmetic (non-density) structure in
> `N_sp` at large `p`, absent at `m = 4` — i.e. the `m`-dependence showing teeth precisely where
> the residue lives.**"

At `n = 64, m = 6`: `N_sp = 3` at `p = 7937 ≈ 1.94 n²`, **161× the density null**, at a prime
well inside the regime the old sample called safe. Everywhere else `N_sp ≈ Poisson(n³/24p²)` —
**pure density, not arithmetic**, verified over four decades (`2730.58` predicted vs `2730`
measured at `n=65536`).

**Re-derive it. Do not trust it.** The same §6 records that the neighbouring claim
(`N_sp ≤ 2` at `m = 5,6`) was REFUTED as an `n ≤ 32` sampling artefact "of the same small-sample
cap kind as the five `p_min` errors". The outlier is the CORRECTED finding from that refutation,
not the artefact — but a corrected finding is still a carried quantity (R289), and this program
has now caught a 26× arithmetic error (R285) and a 293× one (mine) inside verdicts that
survived. **Recompute `N_sp(64, 6, 7937)` and the null from scratch.**

Then the question: **is it arithmetic or is it a tail?** A Poisson null with mean `μ` produces a
3 sometimes. Compute the exact tail probability, and — this is the part that decides it —
**compute it over the whole scanned prime population, not for this prime alone.** A 161× outlier
that is the max of ten thousand draws is not an anomaly. If after that correction it is still
significant, say what makes 7937 special (it is prime, ≈1.94n²; is it `1 mod 64`? what is
`v₂(p−1)`? does it sit at a banked boundary?). If it is not, retire it and say so — retiring a
lead is a complete round.

## HALF TWO — the framing, with its kill pre-registered FIRST

"The first `w` power sums agree" is exactly "**the Adams operations `ψ¹…ψ^w` agree**". And the
map from a multiset to its power-sum vector **is the ghost map of the big Witt ring**. The ghost
map `W(A) → A^ℕ` is injective for torsion-free `A` and NOT when `A` has p-torsion. Therefore:

> **A sporadic is precisely a failure of ghost-map injectivity at characteristic p.**

If that is right it is not an analogy, it is the same definition in another vocabulary — and
Witt theory has an exact account of how the ghost map fails (**Dwork's lemma / the ghost
congruences** characterise the realisable vectors). Since `n = 2^v`, the typicality prime is
**2**, so this acts at place 2 — the fold tower — but on the **SYNDROME** side, whereas every
banked place-2 result (Vladimirov, hierarchical forms, FoldNetwork, R70) is on the **DOMAIN**
side. That asymmetry is the whole reason I think it may be new.

**THE KILL, AND RUN IT BEFORE ANYTHING ELSE.** §5 expels the λ / signed-rung programme because
"`λ(−1) = (−1)^{n/2} = +1` for `v ≥ 2`, so λ is **trivial on the fold fibre** and factors through
`a ↦ a²` … **the fold is quotiented away before the machinery starts**." If the Adams operations
`ψ^k` factor the same way, this framing is that programme in new clothes and is dead on arrival.
**Check `ψ^k` against the fold fibre first.** If it dies there, say so in a paragraph and stop —
that is a complete round and it closes an eighteenth class with a structural reason, which is
worth more than a survey.

Second kill if the first misses: check whether the ghost congruences say anything at **w ≤ q**,
i.e. in the truncated regime we actually live in. Dwork's congruences are statements about the
FULL ghost vector; a truncation may make them vacuous. Price that before drawing consequences.

## RIDER — task #79 has been pending since early in the program

"generating-function identity check against census data". A claim uniform in `m` is naturally a
statement about `∏(1 + x_i T)` — all the `e_m` at once — which is exactly why monotonicity in `w`
buys nothing there, and exactly the object a λ-ring governs. If half two survives its kills,
this is its natural instrument and it is already queued. If half two dies, run the identity check
anyway; it is cheap and it has been sitting unrun.

## ONE PARAGRAPH ONLY — price BKK, do not run it

Every excluded class bounds a max by first bounding a sum (§5: "any such bound reaches a max only
via `max ≤ (Σ c_z²)^{1/2}`", giving `2^{n/4}` against a truth of `O(1)`). The BKK / mixed-volume
bound counts solutions of a sparse system directly, with no aggregate — a different mechanism
class, and not on the table. **My pre-assessment is VACUOUS**: adjoining `x_i^n = 1` inflates the
Newton polytopes and Bézout already gives `n^m`. Confirm or refute in one paragraph. Do not spend
the round here.

## Binding rules

R289 re-derivation — the outlier, the null, the 161×, and `n³/24p²` are all carried quantities ·
R296 separator bound to the ghost-map identification, not to a side claim · R294 widened span —
one prime at one cell is not a span · R297 over-merging · R298 say-whether-you-looked · R269
absence discipline · counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED ·
BIT-GAIN.

## Failure condition

Reporting the outlier as significant without a multiple-comparisons correction over the scanned
population. And proposing the ghost framing as promising without running the `ψ^k`-versus-fold
check that would kill it.
