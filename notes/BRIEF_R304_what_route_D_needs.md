# BRIEF — R304: what a route-D certificate must be, and is admissibility itself the obstruction?

Committed BEFORE the round. Fifth brief under R298's remedy.

## Where we are

R302 closed route S: `orbit_rigid`'s hypothesis and `rigidity_of_pairSep`'s constrain the
SAME integer and demand OPPOSITE divisibility of it, and route S is not merely unproven at
the prize but FALSE (hsize demands GM < 2 while GM ≤ 2√t is tight). R303 retired the one
structure I thought might feed route D. **Route D is the only live prize path and it has
no candidate supplier.** This round is about what a supplier would have to be.

## The restatement I want checked FIRST, because everything else rests on it

`pairSep n r A B = sepRes n (expPoly r A − expPoly r B)` is the NORM of c(ζ^r) in Z[ζ_n],
c = 1_A − 1_B in {−1,0,1}. Admissibility makes p split completely, so primes above p
correspond to embeddings ζ ↦ ω^u. Therefore:

> **p | pairSep(n,r,A,B) ⟺ ĉ(r) = 0 in F_p.**

If that is right, route D's requirement is exactly: **the mod-p DFT of c does not vanish
identically on the band.** VERIFY THIS BEFORE PROCEEDING. If it is wrong the rest of the
brief is worthless and I want to know in one paragraph. If it is right, it should be banked
on its own — it converts a divisibility question into a non-vanishing question, and those
have different toolboxes.

## Three candidates I have already pre-assessed, so the round need not rediscover them

**(i) BCH / MDS — the mechanism that WOULD close it, pre-registered as vacuous.**
A nonzero vector with support ≤ q cannot have q CONSECUTIVE Fourier zeros (rows r=1..q form
a Vandermonde in the ω^j). That is RS minimum distance and it would close harith outright.
At the prize supp(c) ≈ 2t ≈ n = 2^20 against q = 4096, so it is vacuous. THE ONLY LIVE
QUESTION: does the antipodal/dyadic reduction shrink EFFECTIVE support below q? R299 puts
the two syndrome conditions in dims n/2 and n/8 (2^19 and 2^17 at the prize) — still far
above q, so I expect no. Confirm or refute in a paragraph; do not spend the round here.

**(ii) Sparse-polynomial root counts in a multiplicative subgroup (the Prony /
super-resolution lane) — pre-registered as vacuous for the same reason.** c is DENSE at the
prize, not sparse. Check whether the corpus already expelled this (R65's Prony scan, R185's
"Prony boundary") before spending anything on it. This is the import lane and it is expelled.

**(iii) THE COMPOSITION I ACTUALLY WANT ADJUDICATED — and it is mine, unbanked, crossing
three rows, which is the exact shape of the error that has been load-bearing five times.**

- `GALOIS.BAND.ORBIT.UNGATED` (THM): "CHAR-0 RIGIDITY IS PURE GALOIS EQUIVARIANCE"
- R297 (THM): Aut(F_p) = 1 by Fermat; p splits completely so σ PERMUTES the primes above p;
  "there is no map on F_p for it to reduce to"
- R212 (DERIV): admissible primes are exactly those with TRIVIAL FROBENIUS in Q(ζ_n)/Q

Composed: **THE CONDITION THAT MAKES THE CENSUS EXIST IS THE CONDITION THAT KILLS THE
CHAR-0 MECHANISM.** n | p−1 is required for μ_n ⊂ F_p, and it is precisely trivial
Frobenius, which is precisely the death of Galois equivariance. You cannot have the object
without losing the lever.

**RUN R296's SEPARATOR ON THIS, NOT ON A SIDE CLAIM.** Name the predicate each of the three
rows establishes; exhibit an object satisfying some and not others, or show none exists.
Watch for: "trivial Frobenius in Q(ζ_n)/Q" vs "Aut(F_p) = 1" being the same fact stated
twice (in which case the composition has two premises, not three, and is weaker than it
reads); and for the char-0 rigidity row's scope, since it is stated at specific v and q.

If the composition holds, the deliverable is a NAMED REQUIREMENT: route D needs a
SUBSTITUTE FOR GALOIS EQUIVARIANCE AT CHAR p. That is a sharper search target than "a
non-divisibility certificate" and I would bank it as the round's product.

If it does not hold, say why, and say what the obstruction actually is instead. A corrected
obstruction is worth more than a confirmed one.

## What I do NOT want

A survey of non-vanishing techniques. A new import (the import lane is expelled — R290's
expulsions, R295's large sieve, R300's geometry of numbers, R261's registry). And no
mechanism proposed without checking THE_RESIDUE's excluded-tool table first, since that
table is where my last-but-one premise came from.

## Binding rules

R289 re-derivation · R296 separator BOUND TO THE CENTRAL MOVE · R294 widened span ·
R297 over-merging · R298 say-whether-you-looked · counting law · rendering-map law ·
GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Confirming the composition without running the separator on it. Five of my briefs have now
had a load-bearing composition error; assume this is the sixth until shown otherwise.
