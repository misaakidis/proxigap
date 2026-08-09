# BRIEF — R309: has N = 0 ever been observed where E[N] > 1?

Committed BEFORE the round. Tenth brief under R298's remedy.

## The question

harith is the conjunction **N = 0 AND E[N] > 1**. The second clause is what makes it hard:
it is why condensation is *required*, and why R293 banked that a concentration proof would
DISPROVE it.

Two independent certification mechanisms have now been closed for the same reason:

- **R305**: item (4)'s criterion "fires only where the first moment already gives zero —
  non-vacuous exactly where it is unnecessary."
- **R300**: the containment class — the container is empty "if and only if that annealed
  count is below 1, which is exactly the condition under which the plain first-moment bound
  already proves N = 0 with no lattice theory at all."

So every mechanism the program owns certifies N = 0 **only in the regime where nothing
needed certifying.** Which raises:

> **Is there a single cell in this corpus where N = 0 was VERIFIED and E[N] > 1?**

If not, the program has never observed the phenomenon it is trying to prove — only its
trivial instances — and every "confirmation" to date is a confirmation of finiteness, not
of condensation.

## THE KILL I PRE-REGISTER AGAINST MY OWN QUESTION, AND IT MAY WELL FIRE

**This may already be answered and I may be about to make my seventh premise error.** Check
these FIRST, before any new computation:

- **R149** is recorded in the task list as adjudicating "#139 condensation at n=128". If it
  already exhibits E[N] > 1 with N = 0 measured, my question is ANSWERED and this round is a
  retrieval, not a discovery. Say so plainly — that is the outcome this program keeps
  producing (R299 found the description in a note field; R301 found the answer in a printed
  column read forward), and it is a complete round.
- **R293** closed the #139 register with an infeasibility verdict and banked "condensation is
  FORCED by the cutoff theorem". Read what *forced* means there: forced as a logical
  consequence of the cutoff, or forced as an observed phenomenon? Those are different and
  the distinction is the whole round.
- **THE_RESIDUE §6** records `Λ_max ≈ max(A, Λ₀)` where `A` is the saturation/annealed term.
  If `A > 1` is exactly the regime where `Λ_max` is large, then the answer may be structural
  rather than empirical — i.e. N = 0 with E[N] > 1 may never occur at ANY cell, which is a
  different and much more serious finding.

## DEFINITIONAL CARE, DEMANDED IN ADVANCE

I have now conflated two threads three times (the (n,t,q) collision thread versus the
(n,m,w) fibre thread; most recently R308 caught me specifying a pair where the object is a
single set). **Fix the objects before computing anything:**

- Which N? `N_sp` (sporadic count), `N(p)` (norm-ledger count), or `Λ_max`? They are not the
  same and their expectations are not the same.
- Which E? The Poisson null `n³/24p²` used at m=4/6, the annealed `#δ/p`, and the
  saturation term `A` are three different quantities.
- State the pairing you are using and exhibit one cell where two of the candidate
  definitions disagree, so the choice is visible rather than assumed.

## The measurement, if the retrieval does not settle it

Over every cell in the corpus where the relevant N was **verified** (exhaustively, not
sampled), tabulate `(cell, E[N], N)`. Then partition:

- **E[N] < 1, N = 0** — trivial confirmations. Count them.
- **E[N] > 1, N = 0** — **the non-trivial instances. These are the only places the real
  mechanism could be visible, and if any exist they are the highest-value objects in the
  corpus.** List them explicitly.
- **E[N] > 1, N > 0** — the counting heuristic working normally.
- **E[N] < 1, N > 0** — outliers; R306/R307 found three such primes.

## The three outcomes

- **(a) Non-trivial instances exist.** Name them. Every subsequent round should point at the
  smallest one, because it is the minimal cell where harith is a real claim.
- **(b) None exist, and the corpus has verified enough cells for that to be meaningful.**
  Then condensation has never been observed, harith's required mechanism has zero empirical
  support, and the honest posture inverts toward hunting a counterexample rather than a
  proof. **Say this plainly if it is what the data shows — it is the most consequential
  thing the program could learn, and I would rather have it than a comfortable answer.**
- **(c) The verified-cell population is too small to distinguish (a) from (b).** Then say how
  many cells would be needed and whether any is affordable. An underpowered null is not a
  null — R307 caught exactly that error at m=4 (Σμ = 0.575, the population empty by
  construction).

## Binding rules

R289 · R294 span · R298 say-whether-you-looked · **R269 absence discipline, which is the
central risk here — "no non-trivial instance found" must be distinguished from "no
non-trivial instance is detectable at the cells swept"** · counting law · rendering-map law ·
GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Answering (b) from a cell population that could not have shown (a). That is the same error
R307 caught, and this brief hands you the same opportunity.
