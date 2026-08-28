# THE PRIZE — ROUND 649 (2026-08-28): THE KILL POLYTOPE — the frontier geometry of the multi-prime certificates; the (1,1)-vertex kills j = 9's whole deep family; the mod-3 face kills the complete j = 3 census; the one-bit ascension law makes the polytope lift-invariant

**Scripts:** `experiments/r649_frontier.rs` (the frontier walker: pure mod-p faces by
Gray-walk over sign words with flip-updates; the mixed mod-12 test over the affine mod-4
word spaces). Motivated by the convex/projective brainstorm; this round banks its
measurements and the transport theorem.

---

## 1. THE OBJECT: the kill polytope `K_j`

For record `j`, label certificates by multi-prime digit budgets `(a₂; a₃, a₅, …)`:
"`a₂` extra 2-blocks past the Boolean phase, `a_p` p-adic digits at the odd primes" — the
certificate at `(a₂; a₃)` is "no sign word makes `e_j(U) ≡ 0 mod 2^{a₂+1}·3^{a₃}`".
`K_j` := the set of sufficient budgets. Everything measured this arc is a boundary point:

| record | vertices measured | note |
|---|---|---|
| j = 3 | `(1; 0)` [R638] and **`(0; 1)`** [this round] | the pure mod-3 face kills the COMPLETE census (all 592 members with `\|S\| ≤ 22`; the 64 large combs above the enumeration cap remain to check) — B172's law confirmed beyond circular sheets: the two axis intercepts of `K₃` are both real |
| j = 5 | `(1; 0)` [R646] and **`(0; a₅=1)`** [completed: pure mod-5 kills the census ≤ 20-cap; see R650 §4] | |
| j = 7 | `(2; 0)` [R647] | mixed vertices unprobed |
| j = 9 | `(3; 0)` [R648] and **`(1; 1)`** [this round] | **mod 12 kills ALL 8,896 mod-4 survivors** — one 3-digit replaces two 2-blocks; the "j = 9 anomaly" was the projection of a cheap mixed vertex onto the 2-axis (`9 = 3²` activates a second 3-adic direction) |

## 2. THE DIMENSIONAL ARCHITECTURE

Six apparent axes, four real ones:

1. **Depth = word-degree** (one axis, two descriptions): block `ℓ` of the kill IS the
   degree-`ℓ` elementary symmetric of the word (`Π(1−2ε) = Σ(−2)^ℓ e_ℓ(ε)`) — why mod 8
   was a quadric and mod 16 a cubic.
2. **The tree axis** (conductor): pure transport, no births above the involution band;
   exchange rate `v(2) = h` reprices depth as the tree ascends.
3. **The record grading** `j`: selects the active axes — every prime `p ≤ j` opens a
   `p`-adic direction (Newton denominators `j!`; Frobenius collapses `ψ^p ≡ F_p`), with
   multiplicity from `j`'s factorization (`9 = 3²` ⟹ a second 3-digit — spent in §1).
4. **The odd-prime axes**: where `K_j`'s nontrivial faces live. The banked 3-ONLY LAW
   (B166/167, auxiliary support = {3} for j = 3) is the `j = 3` instance of "primes ≤ j
   only".

**The bottom collapse:** at small conductors the distinct involutions — reality `±`, the
record's `σ_j` on its involution band, the cherry-fold, the first digit — identify as one
`ℤ/2`; the sporadic sector is the locus of that collapse (R643), and below the 2-adics
sits the Boolean lattice with its incidence algebra: digits = containment counts, and the
Möbius function `μ = ±1` is the reality involution seen from the bottom. The norm's
support `{0,1,3,4} = {000,001,011,100}` is a maximal chain of the low-bit lattice plus the
complementary bit — the minimal chain-plus-mirror configuration.

## 3. THE ONE-BIT ASCENSION LAW [P + verified]

> ### The digest transport `e_k(2X+δ) = z^{kδ}·ι(e_k(X))` is exact **over ℤ** (representatives do not wrap), simultaneously for all `k`. Hence it transports EVERY face of the kill polytope at once — every Witt layer, every mod-p face, every mixed certificate — by one wrap-free monomial-twisted embedding: **`K_j` is invariant under pure parity lifts.**

Verified: lifting j = 9 deep-family members to `h = 64`, the entire pattern reproduces —
still collisions, still mod-4 survivors with the same solution dimension, still dead at
the `(1,1)`-vertex mod 12. The frontier geometry is *defined at the birth conductor* and
merely carried up the tower; adding a mirror (one bit) moves nothing.

## 4. Open, in order

1. The j = 5 diagonal face (running); the j = 7 mixed vertices; j = 9's pure-3 axis.
2. The 64 large j = 3 combs above the word-enumeration cap (structural argument or MITM).
3. **Convexity of `K_j` as a theorem**, and the exchange law (why one 3-digit ≈ two
   2-blocks at `j = 9` — Newton-denominator bookkeeping `v_p(j!)` is the suspect).
4. The Ax–Katz/Adolphson–Sperber formalization: kill layers as intersections of degree-
   `1..L` hypersurfaces over `𝔽₂`; survivor counts' 2-divisibility; depth = Newton-above-
   Hodge with the Hodge bound from the word-forms' convex polytope.
5. The one-mirror induction: axiomatize "add one bit" at the incidence/Möbius level and
   rebuild the tower's geometry from strictly below the 2-adics.
