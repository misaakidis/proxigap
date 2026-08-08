# BRIEF — R302: is BREAK 1b on the critical path to the prize?

Committed BEFORE the round. Third brief under R298's remedy.

## The question, in one sentence

Rows 1–15 of the dyadic audit are open (BREAK 1b) and I have been treating that as
THE gap. Before anyone spends a round on a per-pair energy hypothesis, decide whether
closing those rows buys anything AT THE PRIZE.

## Why I doubt it

`RIGIDITY.BRIDGE.THM` (THM, machine-checked) states its real hypothesis as a
NON-DIVISIBILITY, and says the size form is the lossy one, verbatim:

> `eval_ne_zero_of_not_dvd`: the Bezout evaluation's real hypothesis is **p ∤ c, no size
> used** (the |c| < p form WASTED A DIVISIBILITY INTO AN INEQUALITY; dropping size also
> drops c ≠ 0), so **a prime FAR BELOW |c| separates as long as it misses c** — the
> regime the census lives in, retroactively explaining why pairSep was the useful
> object: MEANT TO BE DIVIDED INTO, NOT COMPARED AGAINST.

Meanwhile the audit route reaches rigidity through `orbit_rigid_of_mult_of_norm_lt` —
a NORM SIZE condition — and at the prize the size boundary
log₂p = (n/4)log₂(4t) sits at 786,432 bits against 256 available, short by 3,072×.

So the suspicion: **BREAK 1b is a break in a route that is vacuous at the prize
regardless of whether it is repaired.**

## THE THREE OUTCOMES, ALL ACCEPTABLE, ONE PRE-REGISTERED AS MOST LIKELY

(a) **ON THE PATH** — the audit is what supplies the bridge's hypothesis at the prize,
    my reading is wrong, BREAK 1b stays top priority. Say so and say why.
(b) **OFF THE PATH** — the size route cannot reach the prize even fully repaired, so
    fifteen open rows leave the queue and the beyond-Johnson lane is a Λ_max result,
    not a prize route. State exactly what it still buys, because it buys something.
(c) **MY DISTINCTION IS THE FIFTH CONFLATION** — `norm_lt` and `not_dvd` are the same
    statement in different clothes, or one implies the other at the relevant cell.
    **THIS IS THE ONE I PRE-REGISTER AS MOST LIKELY**, because I have now merged two
    objects four times, and "size" versus "divisibility" is exactly the shape of merge
    I keep making. Do not spare me.

## Duties

1. **R296 SEPARATOR, RUN ON MY CENTRAL MOVE, NOT ON A SIDE CLAIM.** Name both
   predicates — `orbit_rigid_of_mult_of_norm_lt`'s hypothesis and
   `rigidity_of_pairSep`'s hypothesis — as they are written in Lean, not as I describe
   them. Exhibit an object satisfying one and not the other, or prove none exists.
   R299 and R300 both found my last briefs cited this rule and then failed to apply it
   to their own central move. This brief's central move IS the distinction.
2. **Read the Lean, not the ledger row.** R301-CHECK's whole result came from grepping
   `Domain/` after writing "not formalized" on a row's authority. `NormBound.lean`,
   `Rigidity15.lean`, `RigidityBridge.lean`, `PhasePlane.lean` are the authorities here.
   An audit finding is a quantity too, and must be re-derived (R289).
3. **If (b), say what the audit still buys.** The 1.57× beyond-Johnson region is real
   and machine-checked at row 0. It survives as a statement about Λ_max. Do not let a
   negative verdict on the prize path read as a retraction of that.
4. **Do not repair the route on my behalf.** If the answer is that both routes are
   vacuous at the prize and the bridge's hypothesis has no supplier at all, that is the
   most valuable outcome of the three and I want it stated plainly.

## Binding rules

R289 re-derivation · R296 separator · R294 widened span · R298 say-whether-you-looked ·
counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

"Probably off the path, worth further study." The round exists to remove or confirm
fifteen open rows. Return a verdict.
