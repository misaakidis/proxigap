# BRIEF — R301: re-price the (128,2) q=1 enumeration under a lattice cost model

Committed BEFORE the round (R298's remedy).

## Why this round exists

The (128,2) q=1 enumeration is the only thing that would settle Goldilocks. It is parked on
R281's bound, which gives ~96 bits against a 64-bit prime, with the barrier identified as
FIELD DEGREE, not pair count.

R299 recovered that a sporadic is a nonzero short vector in an index-p lattice. **A parked
infeasibility verdict computed under the wrong cost model is worth re-pricing before anything
else gets built.** 96 bits of naive search over a set of short lattice vectors is not 96 bits
of work — it is SVP/enumeration, where LLL and BKZ are mature and routinely handle far worse.

## The honest possibility that would end this round in one paragraph

**The 96 bits may not be over lattice points at all.** If R281's budget is over field-degree or
extension structure — objects with no lattice interpretation — then reduction buys exactly
nothing and the parked verdict stands unchanged. Determine this FIRST by reading R281's own
cost derivation and stating what its exponent counts. If it is not a point count, report
UNCHANGED and stop; that is a complete and successful round.

## What to do, in order

1. **Retrieve R281** and quote its bound with the derivation, not the headline. State precisely
   what the ~96 bits enumerate. Re-derive the exponent (R289).
2. **Decide the type question:** is the enumeration target a set of lattice points in a lattice
   we can write a basis for? Name the lattice or report that none exists.
3. **If it is a point count:** estimate the reduced cost honestly. Dimension, covolume, target
   norm; then a standard BKZ/enumeration cost estimate with the block size stated. Do not report
   a speedup without stating the model and its assumptions — a cost estimate carried from
   folklore is exactly the error class this program keeps catching.
4. **Place the result against the 64-bit prime.** The deliverable is: does the frontier MOVE, and
   if so by how many cells on each of its two axes (pair count and field degree)?
5. **If the frontier moves at all, say which STARK-relevant cells enter the unconditional regime.**
   That is the applied payoff — "for cells where the ledger is computable, the gap is a theorem."

## Rules binding this round

- **R289 RE-DERIVATION**, **R294 WIDENED SPAN** (a cost claim quantified over dimension is exactly
  the shape that rule governs), **R296 SEPARATOR PROMPT**, R298's say-whether-you-looked.
- Counting law, rendering-map law, GATE COUNTS DERIVED NEVER CARRIED, BIT-GAIN.

## Coordination

R300 (the ζ-stability test) runs in parallel and shares the lattice object. **Do not duplicate
its work** — R300 owns the ideal-structure question and the λ₁ measurement; this round owns the
cost model. If you need the lattice basis, derive it yourself at YOUR cell (128,2), which is a
different cell from R300's (32,8). If your conclusion depends on whether the lattice is an ideal
lattice, state the dependence and give both branches rather than waiting.
