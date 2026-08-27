# PRIZE ROUND 602 — THE ULTRAMETRIC ARCHITECTURE: the Merkle tree IS the 2-adic ball tree (children share address-bit prefixes — the hash intuition is a theorem); pair-freeness = NO DEEP SIBLINGS (the distance-`h` sphere is empty); a shared prefix is FREE — single-ball configurations reduce to a smaller conductor, so all content lives at BRANCHING nodes of the pruned tree; death is a PREFIX-LOCKED pairing of sums; and the one missing ultrametric lemma, stated: three-fold addition with carries cannot convert a deep-sibling-free set into a perfectly deep-sibling-paired multiset

**2026-08-27. Symbolic round, answering "is there an ultrametric proof?" — yes as an
architecture, with every piece proved except one named transfer lemma; and the questioner's
prefix intuition is exactly right, in a form strong enough to be a new reduction.** All
derivations are one-line ultrametric arguments; the new reduction was checked against the frame
(it re-derives the split's self-similarity from the other side and strengthens it).

---

## 1. The ball dictionary `[P]`

The address space `ℤ/n` carries the 2-adic ultrametric; its ball tree — balls = residue classes
mod `2^d`, nested or disjoint, siblings = the two half-balls — **is** the merge tree: children
of a node share their low-bit prefix, exactly the hash picture. In this metric:

> ### **pair-freeness = the distance-`h` sphere is empty**: the only element of `ℤ/2h` with `v₂ = k−1` is `h` itself, so "no two addresses differ by `h`" says the address set contains **no deep siblings** — no two points in a common bottom cherry of the ball tree. And **death at record `j` = the `j`-sum multiset admits a perfect pairing into deep siblings of the sum space** (matched sums agree on every bit below the top and differ at the top — R593 §3's exact-valuation law, in ball language).

## 2. A shared prefix is FREE — the cluster reduction `[P]`

If all addresses lie in one proper ball `c + 2^dℤ/n`, substitute `y = c + 2^d y'`: every record
transforms by a unit monomial, `e_j(U) = ζ^{jc}·e_j(U')`, where `U'` is a configuration on the
smaller circle `μ_{n/2^d}` — and pair-freeness transfers exactly (`2^d(y'−y'') ≡ h ⟺
y'−y'' ≡` the smaller antipode). Hence:

> ### **single-ball configurations reduce to a smaller conductor.** Unary nodes of the tree (prefix shared by all points) are free twists; by induction, rigidity needs to be proved only at configurations whose **pruned tree branches at the root** — all content lives at branching nodes. The Merkle intuition "nodes merge children sharing a prefix" is not just a picture: shared prefixes carry **zero** information, and the proof obligation is exactly the branching skeleton.

(This re-derives the split's self-similarity from the metric side and strengthens it: the
merge frame's empty-child cases are now systematically eliminated, not just handled.)

## 3. Pairings are prefix-locked and descend the pruned tree `[P]`

A death pairing matches sums agreeing on all low bits; the sum's low bits are the prefix-sums
of the points **plus the carry chain** (R596 §3's adder). So matched triples must present
identical prefix-sums-with-carries at every scale: the pairing respects the ball tree level by
level, and halving descends it with the critical valuation dropping by one (R593 §3) — now with
§2's normalization, the descent moves along the **pruned** tree only.

## 4. The ultrametric proof — architecture complete, one lemma missing `[the answer]`

The proof by induction on the pruned tree exists in skeleton: base cases all closed — a
non-branching node reduces to a smaller conductor (§2); interval/arc geometry closes by Kummer
carry and wrap (R594/R598); the horizon closes by the odd fiber (R596 §2). The inductive step
at a branching node is the seam, and in this round's language it is a single named statement:

> ### **THE TRANSFER LEMMA (open — the theorem).** Let a multiset of addresses be deep-sibling-free. Then the multiset of its three-fold sums, carries included, never admits a perfect deep-sibling pairing. — Rung 1 is the hypothesis; rung 2 has the product proof; rung 3 is the first case where addition genuinely mixes prefixes through the carry chain, and the lemma says the mixing can never be perfectly aligned.

Everything the campaign knows fits this statement's constraints: it must be Galois-equivariant
(R599 §3), it cannot follow from the merge identities alone (R600 §1), its parity layer is
matchability (R601 §3), and its habitat is branching, wrapping, spread configurations (§2 here,
R594, R598). The ultrametric proof of the prize is this one lemma plus the architecture above.

## 5. Fences

§1–§3 are proved as stated (one-line arguments; §2's transfer of pair-freeness and the monomial
twist were verified by direct substitution). §4 names the open lemma — it is the seam, in its
most metric costume; no claim of proof. No experiments were run. Nothing here touches the
per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Use §2 aggressively: normalize every attack to branching-root configurations — in the
matching classification (R601) this quotients away all unary structure and shrinks the relation
lattices; **(b)** the transfer lemma at the first branching scale: both half-balls occupied —
the pairing must either match within half-balls (descend, induction) or across (the carry
couples them); formalize the across-case as the only new content and confront it with the
deletion-tie system (R600 §3); **(c)** re-examine the Boolean family under §2: its pruned tree
(full class ⊔ pair) has a specific two-branch skeleton — the smallest branching shape that
survives parity, and the natural first target for (b).
