# BRIEF — R310: the third species — falsifier, and the full pattern taxonomy

Committed BEFORE the round. Eleventh brief under R298's remedy.

## What R308 found, and why it is a vocabulary correction rather than a data point

One object at (64, 8, 7937) — **(0, 2, 9, 14, 32, 34, 41, 46)** — has `c = 0`, all four
antipodal pairs full, fold-invariant, antipodally symmetric, and **N(p₁) = 0 exactly**. Its
FIRST syndrome vanishes in **characteristic zero**; only its second is a mod-p accident.
Half-crystalline: not among the 120, not a generic sporadic.

R308's reading, which is the important part:

> **Crystalline-versus-sporadic is not a dichotomy.** A configuration has a char-0 vanishing
> **PATTERN** over the w coordinates, not a bit. At w = 2 there are four patterns and the
> corpus names two. And the dichotomy is **an artefact of the cell at which the vocabulary
> was fixed** — at (32,8) every nucleus has ‖c‖² ∈ {4,8}, so `c ≠ 0` always.

If that holds, the taxonomy the whole program reasons in is incomplete, and it has been
incomplete since the vocabulary was set.

## The round, in two parts

### Part one — the falsifier R308 named and could not run

**Do `c = 0` sporadics exist at 14657, 15809, or at (32,8)?**

- Found elsewhere ⟹ the third species is real, recurrent, and the vocabulary must be rebuilt
  around the pattern rather than the bit.
- Found nowhere else ⟹ it is a singleton at one prime at one cell, and should be recorded as
  a curiosity with its span stated, NOT as a species.

R308 predicts `c = 0` is impossible at (32,8) by the ‖c‖² ∈ {4,8} argument. **Verify that
argument rather than inheriting it** — if it is right, (32,8) cannot falsify anything and
only the two other primes at (64,8) are informative, which halves the evidence and must be
said out loud.

### Part two — enumerate all four patterns, with counts

At w = 2 a configuration's char-0 vanishing pattern over `(p₁, p₂)` has four values:
`(≠0,≠0)`, `(=0,≠0)`, `(≠0,=0)`, `(=0,=0)`. The corpus names two of them.

**Enumerate the full population at (64,8) and count each pattern**, separately for
crystalline, sporadic, and everything else. Specifically:

1. Which patterns are non-empty? Give exact counts, not existence statements.
2. **The converse pattern `(≠0, =0)` is unlooked-for** — R308 named it as the obvious next
   measurement. Does it occur? If yes it is a fourth species and needs a name.
3. `(=0,=0)` is presumably the crystalline family — **verify that rather than assuming it**,
   since that identification is exactly the kind of thing the vocabulary artefact would hide.
4. State whether the pattern is invariant under the unit action and under the antipodal map,
   so we know whether "pattern" is a property of an orbit or only of a set.

## Bindings

- **R289.** Re-derive R308's 24/5/4, the 120 crystalline, and the ‖c‖² ∈ {4,8} claim. R308
  itself re-derived R307's counts by an independent route and found them sound; do the same
  here rather than inheriting.
- **R269 absence discipline.** An empty pattern is a result. If `(≠0,=0)` is empty at a
  population where it *could* have appeared, that is worth more than a survey — but you must
  show the population was large enough to have shown it.
- **R294 span.** One n, one m, one w. Anything found is a statement about (64,8) until
  checked elsewhere. Say so.
- **R308's own overreach is the warning**: it drafted "no sporadic is a near-block" and "no
  sporadic is antipodally symmetric", and **both were falsified by the same single object**.
  A population of 33 supports very few universal statements. Prefer counts to quantifiers.
- Counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Declaring a third species from one object. The falsifier is part one for exactly that reason,
and if it comes back negative the honest verdict is "singleton, span one prime one cell".
