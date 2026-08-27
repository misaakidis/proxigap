# PRIZE ROUND 600 — PROOF BY CONTRADICTION, RUN IN THE PURE FRAME: the CONSISTENCY THEOREM (the determinant ladder PINS but can never REFUTE — any proof must inject configuration data); the SELF-RECONSTRUCTION form of death (every deleted point is named by the rest: `z = −e₃(U∖z)/e₂(U∖z)`) with the DELETION DEPTH LAW (`v(e₃) = v(e₂)` at every one-point deletion — `m` simultaneous ultrametric equalities); and the DELETION-TIE SYSTEM: for every pair of points, three deletion depths must tie at their minimum, with the pair's own 2-ADIC DISTANCE (`2^{v₂(d+h)}`) as the middle weight — the strong antichain enters through the configuration's distance profile

**2026-08-27. Symbolic round: proof approaches (contradiction, descent) executed inside the
smooth 2-adic ultrametric + strong antichain frame with the determinant — no subcases, no
residues, no mass classes.** One negative theorem (a filter on all future attempts), two new
necessary systems in pure depth language, and the descent verdict. Everything is an identity or
a one-line ultrametric argument.

---

## 1. THE CONSISTENCY THEOREM — the determinant pins, it cannot refute `[P]`

The master identity `rs ≡ pq` (R597) holds for **any** four series forming an outer product —
independently of the seam. Substituting the pair into the pinned ladder closes it identically
(e.g. `s₁ = e₁(A)ζ'e₃(B) + e₃(A)e₁(B)`, and inserting the pair's two equations gives
`−e₁(A)e₁(B)[e₂(A) + ζ'e₂(B)] = −Y₂X₂` — exactly the pinned value). Hence:

> ### the rank-one determinant ladder is **complete but never contradictory**: assuming death, every ladder relation is automatically satisfied. **No proof of the seam lemma can come from the merge identities alone; a contradiction must inject data of actual configurations** — positivity of the lift, the convex bottoms, the distance profile. (This explains, in one stroke, why every purely formal route of the campaign terminated in a reformulation.)

## 2. SELF-RECONSTRUCTION and the deletion depth law `[P]`

Assume `e₃(U) = 0`, `U` pair-free. Deleting one point: `e₃(U) = e₃(U∖z) + z·e₂(U∖z)`, so

> ### **every deleted point is named by the remaining ones**: `z = −e₃(U∖z)/e₂(U∖z)` for all `z ∈ U` — a dying configuration is a fixed point of its own sub-ratio map. Since each `z` is a **unit**, this forces the **deletion depth law**: `v\big(e₃(U∖z)\big) = v\big(e₂(U∖z)\big)` for every `z` — `m` simultaneous depth equalities, each a TieMin statement about a deleted tree, with no case analysis anywhere.

## 3. THE DELETION-TIE SYSTEM — where the antichain enters `[P]`

Deleting two points (`W = U∖\{z, z'\}`, position difference `d`):
`e₃(W) + (z{+}z')·e₂(W) + zz'·e₁(W) = 0` — a **three-term** vanishing sum. The ultrametric
forces its minimum depth to be attained at least twice, and the middle term's weight is the
pair's 2-adic distance (`v(z+z') = 2^{v₂(d+h)}`, by L1; finite exactly because `U` is
pair-free):

> ### for **every** pair `\{z, z'\} ⊆ U`: among the three depths `v(e₃(W))`, `v(e₂(W)) + 2^{v₂(d+h)}`, `v(e₁(W))`, **the minimum is attained at least twice.** `C(m,2)` conditions, one per pair, each carrying the pair's own 2-adic distance — the strong antichain now acts through the configuration's **distance profile**, which is configuration data of exactly the kind §1 demands.

The system is heavily over-determined in appearance: deletions overlap (each `W` appears in one
condition, each `V = U∖z` in `m−1` expansions), the one-point law (§2) pins `v(e₃(V)) = v(e₂(V))`
on every `V`, and the distance weights `2^{v₂(d+h)}` range over the profile's scales. A
contradiction would issue from two pairs of different scales forcing inconsistent ties through
shared deletions — the concrete program that §1 licenses and the frame's tools (depth recursion,
TieMin, convex bottoms) can compute.

## 4. The descent verdict `[P/assessment]`

- **Descent on conductor is constructively blocked**: children of a dying node are pinned
  *nonzero* (R591 §4) — death is created at a seam, never inherited, so there is no smaller
  dying node below.
- **Descent on mass transforms, it does not descend**: deleting points converts death into the
  unit-ratio condition of §2 — not a smaller death.
- **The right descent variable is depth**: death asserts `v = ∞` at the top while §2–§3 force a
  web of *finite, matched* depths across the deletion lattice, computable level by level. The
  by-contradiction program in its final shape: **show the matched-depth web of §2–§3 is
  unsatisfiable against the depth recursion** — infinite descent on the depth of the shallowest
  violated tie.

## 5. Fences

§1 is proved (the substitution computation is displayed; generality is the outer-product
identity). §2 and §3 are proved as stated — they are necessary conditions extracted from one
equation by unit structure and the ultrametric; they inject no case analysis and no counting.
§4's program is a direction: the unsatisfiability of the matched-depth web is **open** — it is
the seam lemma in its by-contradiction form. No experiments were run. Nothing here touches the
per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Compute the deletion depths in the two extreme scales of the distance profile: the
2-adically deepest pair (maximal `2^{v₂(d+h)}` — the near-antipodal pair) makes its middle term
heaviest, forcing the tie onto `v(e₃(W)) = v(e₁(W))`; the shallowest pair forces the opposite
shape; propagate both through shared deletions and look for the first inconsistency; **(b)** the
one-point law against the convex bottoms: `v(e₃(V)) = v(e₂(V))` is, upstairs, a coincidence of
two bottom-column structures — check it against the wrap/Kummer-closed families (it should fail
there instantly, re-proving those closures and calibrating the tool); **(c)** formalize the
depth-descent of §4 as a well-founded induction and identify its base.
