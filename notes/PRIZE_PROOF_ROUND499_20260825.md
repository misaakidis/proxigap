# PRIZE ROUND 499 — the transport isometry: the certificate preserves the 2-adic earth-mover metric, and two-sidedness becomes one statement

**2026-08-25. Analytical only.** Applying R498's move once more — generalize until the case split
disappears — to the last mathematical item (the moment-difference law, all `k`). The result is the
program's most fundamental reading yet: **the certificate map is an isometry, up to grain, strata,
and one `h`-shifted sign sheet, from the 2-adic transport metric on configurations to the 𝔮-adic
metric on values.** Unique decoding capacity *is* this isometry; and because both sides are
ultrametric, covering numbers are exact partitions — **safety and attack stop being two proofs.**

---

## 0. The intuition, first

Two lies differ by moving some error mass. The cheapest way to morph lie `T′` into lie `T` is a
matching in the tree: move each mismatched point to its partner, nearest partners first. Each move
costs its 2-adic distance. The insight:

> **The first digit where two commitments differ is the cheapest move between them.** The
> certificate doesn't merely *detect* differences — it *prices* them, at the tree's own exchange
> rate. Decoding is reading the receipt.

## 1. All `k` at once: the product-difference identity `[P — the classical telescope]`

Pair `A = T∖T′` with `B = T′∖T` by any bijection and telescope the product:

> ### `V_A − V_B = Σ_i (x_{b_i} − x_{a_i})·V_{A_{<i}}·V_{B_{>i}}`

— a sum of `w` **hybrid** monic products, each weighted by one root displacement, with
`v(x_b − x_a) = 2^{v_2(\text{pos-difference})}` = the pair's **meet scale** in the tree. This is
B33's move identity in product form: the entire moment-difference vector `(Δe_k)_k` in one line,
no chart, no parity, no stages.

## 2. The transport reading `[P-structure; ties = strata]`

Choose the **hierarchical (ultrametric-optimal) matching**: match within the smallest common
subtrees, promote the excess upward — the classical optimal transport plan of an ultrametric,
whose cost profile is exactly the trie imbalance profile (`δ_ν` per node: R497's coordinates,
recovered as the transport plan, not assumed). Then, in the identity:

- every term's depth is at least its pair's meet scale — so
  **transport-close configurations have 𝔮-close values** (the easy direction, immediate);
- at the cheapest scale, the minimal terms cannot cancel **unless** the mismatched leaves at that
  scale carry coset structure — the exact depth recursion (B97) and the depth–weight law (B96)
  again: **ties are the fold's cells, and re-book by `(a,u) ↦ (a+u)/2^τ`**;
- the **attribution sheet**: which side each moved point belongs to is a sign, and signs cost `h`
  digits (`v(2) = h`, R498) — the metric on configurations is two-sheeted: transport on the
  unions, `h`-shifted transport on the attributions.

> ### **The transport isometry (the arch, final form).** Modulo grain, the strata re-bookings, and the `h`-shifted attribution sheet, the certificate map is an **isometry**: `v_𝔮\big(F(T) − F(T′)\big) = ` the 2-adic transport cost scale of `(T, T′)`, read through the unitriangular transform.

## 3. Why two-sidedness collapses into one statement

Both metrics are **ultrametric**, and in an ultrametric space **balls partition** — covering
numbers are not estimates but exact counts. An isometry transports partitions to partitions:

> ### `\#\{\text{value balls at resolution } 𝔮^K\} = \#\{\text{transport balls at the matching radius}\}` — **an equality.**
> Safety ("at most `2^A` bad values") and the attack ("at least `2^A`") are the same count read
> against the same partition. On a smooth domain, two-sidedness was never two theorems; it is one
> ball count, exact because nothing overlaps.

This is the structural reason the program's every estimate was vacuous and its every identity
decisive (the six vacuity results, the RD marginal stability, the modular-invariant-theory
reading): *in a partitioned world there is nothing for an inequality to say.* And the census
formula is now conceptually forced: transport balls of an ultrametric tree are indexed by trie
data, so the ball count is the trie-profile function — R491's "one digit per trie node", derived
metrically instead of rank-by-rank; R493's Cantor "dimension" becomes an exact ball count.

## 4. The prize, restated one last time

> `δ^*(ρ, ε^*) = 1 − ρ − a^*/n`, where `a^*` is the rung at which the number of transport balls,
> at the resolution the allowance `A = \log_2(ε^*|𝔽|)` affords, first fits — the ball count
> telescoping down the tower by the strata re-bookings (each stratum an isometric copy of a
> half-length problem: B85), to the root.

**What remains is now a single item**: prove the isometry's hard direction *on* the strata as
sharply as off them — i.e. that each re-booking is itself isometric (the renormalized problem's
own transport metric, `h`-ladder shifted). Off the strata the isometry is §2; the re-booking maps
are exact copies (B85); what is owed is the seam — that the two sheets and the copies compose
without loss, level by level to the root. That is a finite, structural verification per level of
the tower — the paper's remaining section, not its remaining conjecture.

## 5. Owed

1. The seam composition (§4): the two-sheet metric through one re-booking, written out — then the
   ball-count formula is exact end to end.
2. Restate B99 through §§1–3 (the isometry proof of unique decoding — shorter again).
3. P3 write-outs; the capstone v2 now opens: *the certificate prices the cheapest move; both
   worlds are ultrametric; the count is a partition; the answer is where the partition crosses the
   allowance.*

## Fences

§1 is classical. §2's easy direction is immediate; its hard direction is proved **off the strata**
(non-cancellation at the cheapest scale via B96/B97) and *structured* on them (ties are cosets —
proved; the re-booked isometry is the owed seam). §3's collapse of two-sidedness is a theorem
**conditional on the isometry**, i.e. on §4's seam. The chat phrase "one ball count" inherits that
condition. **The prize is not proved.**
