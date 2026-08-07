# BRIEF — R300: is the sporadic lattice an IDEAL lattice? The ζ-stability test

Committed BEFORE the round (R298's remedy; second brief under the rule, after ad0fb2f).

## Why this round exists

R299 recovered a banked THM that no round had retrieved:

> a sporadic is a NONZERO POINT OF AN INDEX-p LATTICE WHOSE CHARACTERISTIC-ZERO
> COUNTERPART IS THE ORIGIN.

The prize lane is stuck in a shape we proved is unusable: harith is N = 0 with E[N] > 1,
so it REQUIRES condensation, and a concentration proof would DISPROVE it. That kills the
probabilistic route by theorem. Geometry of numbers is a DETERMINISTIC counting tool, which
is exactly the type the probabilistic frame could not supply — and "first bound on V via
geometry of numbers" has been sitting unactioned as a consultation item.

## My conjecture (MINE, UNBANKED — attack it)

- Covolume p, dimension d ⇒ Minkowski: λ₁ ≲ √d · p^{1/d}. This is an UPPER bound on the
  shortest vector, so it can only force sporadics to EXIST. That direction is still a real
  theorem: wherever the band's cutoff exceeds the Minkowski radius, the gap FAILS
  unconditionally, with no census.
- Harith needs a LOWER bound on λ₁, which general lattices do not admit — but IDEAL lattices
  do: for I ⊂ 𝒪_K, AM-GM on the field norm gives λ₁ ≥ √d · N(I)^{1/d}. With N(I) = p this
  MATCHES Minkowski up to a constant.
- Therefore: IF the sporadic lattice is ζ-stable, λ₁ is pinned from both sides and harith
  collapses to a constant-factor question at the cutoff — which is the knife-edge character
  every other lane has independently reported.

## THE MOST LIKELY KILL, PRE-REGISTERED SO IT CANNOT BE QUIETLY AVOIDED

**The norm may not be Euclidean.** Minkowski and the AM-GM ideal bound are statements about an
ARCHIMEDEAN norm on a real embedding. The band's cutoff is a SUPPORT / WEIGHT condition, which
is Hamming-type. If the "short" in the banked THM is short-in-Hamming and not short-in-Euclidean,
the entire bridge is a costume and the round's verdict is REFUTED. **Settle this FIRST, before any
computation, by quoting the owning row's own definition of the norm.** Do not infer it from the
word "short". If the row does not fix a norm, say so and grade the whole conjecture as not-posable
rather than repairing it for me.

Second candidate kill: the lattice may sit in Z^d with no ring action at all, in which case
"ideal lattice" has no referent and only the Minkowski (existence-forcing) half survives — which
is still worth banking on its own.

## What to do, in order

1. **Retrieve the owning row** for the lattice description and quote it. Fix: the ambient module,
   the norm, what "index p" indexes into, and what the char-0 counterpart is. R289: re-derive.
2. **Make the lattice explicit** at a cell where sporadics actually exist — (32,8) at the eight
   primes. Produce a basis. Verify covolume = p by determinant, not by citation.
3. **The ζ-stability test.** Does multiplication by ζ_n (equivalently the fold's rotation / the
   cyclic shift) map L into L? This is a rank check on the image basis. If YES, exhibit the ideal
   I and check N(I) = p.
4. **Only if 3 succeeds:** compute λ₁ exactly (the dimension is small enough for exhaustive or
   LLL), and place it against BOTH bounds. Then place the band's cutoff B against λ₁. The
   deliverable is the sign of (B − λ₁) and how close to a constant factor the pinning is.
5. **Whatever happens, bank the Minkowski half separately** — the existence-forcing criterion is
   independent of ideal structure and is a theorem about when the gap FAILS. That is a real
   STARK-facing result even if the ideal route dies.

## Rules binding this round

- **R296 SEPARATOR PROMPT** — before composing the lattice relation with the band relation, name
  both predicates and exhibit an object satisfying one and not the other. R299 found my last brief
  cited this rule and then failed to run it on its own central move. Do not repeat that.
- **R289 RE-DERIVATION** — no number crosses the boundary un-re-derived: the eight primes, the 44,
  the covolume, d, the cutoff.
- **R297 OVER-MERGING CONTROL** — if the ideal-lattice frame is made to cover more cells and fits
  no worse, it was fitting.
- **R298's addition** — when reporting no citation errors, SAY WHETHER YOU LOOKED.
- Counting law, rendering-map law, GATE COUNTS DERIVED NEVER CARRIED, BIT-GAIN.

## What makes this round a success

Either a pinned λ₁ with the cutoff placed against it, or a clean REFUTED with the norm mismatch
named. A "promising, needs more work" verdict is a failure of this round.
