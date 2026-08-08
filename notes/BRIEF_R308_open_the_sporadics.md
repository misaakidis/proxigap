# BRIEF — R308: open the sporadics and look inside

Committed BEFORE the round. Ninth brief under R298's remedy.

## Why now

Every round this session has characterised sporadics **statistically** — counts, tails,
nulls, ratios, spans. Not one has opened one up. R307 ended with the right instruction:

> "Look at the **sets**, not the primes. 24 explicit sporadic orbits at one enumerable
> cell, and nobody has ever inspected a sporadic set at n=64."

We now hold the largest explicit sporadic population the corpus owns anywhere: **24 orbits
at (n=64, m=8, p=7937) against a null of 1.098**, plus whatever sits at 14657 and 15809.
This round reads them.

## THE CENTREPIECE, AND IT CAN OVERTURN R307's OWN HEADLINE

R307 concluded "it is not about m, it is about the prime". That conclusion has never been
tested against the only thing that could refute it:

> **Are the sporadic sets at 7937, 14657 and 15809 THE SAME SETS, or different ones?**

- **Same (or overlapping)** — then it is about the **configuration**, not the prime, and
  R307's headline is wrong in the direction nobody checked. The three primes would be
  those that happen to divide a distinguished configuration's separator.
- **Disjoint** — then "about the prime" survives, and the question sharpens to what those
  three primes share arithmetically (given `v₂(p−1)` is already refuted in both
  directions).

Do this FIRST. It is cheap, it is decisive either way, and it is the only test that can
overturn the standing verdict.

## What to measure on each sporadic pair (A,B)

Report the raw objects, not summaries. For each of the 24 orbits:

1. **The sets themselves.** Print A and B as subsets of Z/64. Do not paraphrase them.
2. **Distance to a block.** Hamming distance from A (and from B) to the nearest
   block-structured configuration. If sporadics are near-blocks, that is a perturbative
   structure and it is the single most useful thing this round could find.
3. **The difference c = 1_A − 1_B**: support, weight, and whether the support is a union
   of cosets, an arithmetic progression, or unstructured.
4. **The v₂ profile** of A, B, and supp(c) — how the elements distribute across the fold
   shells. The tower is the corpus's own coordinate; use it.
5. **Fold and antipodal structure.** Is A fold-invariant? antipodally symmetric? R306
   established `p_k(σS) = (−1)^k p_k(S)`, so odd power sums vanish on antipodally
   symmetric sets — check whether sporadics sit on or near that locus.
6. **Orbit relations.** Are the 24 orbits related to one another under units (Galois),
   under translation, under complement `m ↔ n−m`, under the fold? 24 could be one object
   seen 24 ways, or 24 objects. Say which.
7. **The norm and its factorisation.** `N(x₁)` for each, factored. 7937 divides it by
   construction — what else does? Is the cofactor smooth or rough? R305 found the
   height-extremal configuration is the *smoothest* value and therefore contributes
   nothing to P_max; check whether sporadics sit at the rough end.
8. **Against R299/R300's lattice reading.** A sporadic is a nonzero short vector in an
   index-p lattice; R300 measured `λ₁² ∈ {4,5}` at (32,8). Compute the actual weights here.
   Does the (32,8) finding extend to (64,8), or is it cell-local?

## Rules that bind

- **R269 absence discipline.** If a structure is absent — no near-blocks, no coset
  supports, no orbit relations — say so explicitly. An absent structure at a population
  of 24 is a real result and I want it recorded, not omitted.
- **R289.** Re-derive the 24 and the null 1.098 rather than carrying them from R307.
- **The Burnside correction from R307 applies here**: `N_sp = raw/n` is invalid at m=8
  (Λ₀ = 120 = C(16,2), 8 non-free orbits). Count orbits properly.
- **R294 span.** One cell. Say so. Anything found here is a hypothesis about (64,8,7937)
  until it is checked at 14657 and 15809 — which is why the centrepiece comes first.
- **Do not fit.** With 24 objects and many features, something will correlate. State in
  advance which features you are examining (the eight above), and treat anything else you
  notice as a hypothesis for a later round, flagged as post-hoc.
- Counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Returning a statistical summary of 24 objects instead of the 24 objects. The entire point
is that nobody has looked.
