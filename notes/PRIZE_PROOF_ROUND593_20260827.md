# PRIZE ROUND 593 — THE ONE-FOLD INDUCTION: all levels share a SINGLE modulus `P^h + 1` and the Merkle tree is the subring chain `ℤ[P] ⊃ ℤ[P²] ⊃ ⋯`; the modulus is 2-adically irreducible (Eisenstein), so PRODUCTS ARE TRANSPARENT to the fold — rungs 1, 2 and `m` close inside the frame in a line each; fold-death is columnwise `g_c(−1) = 0`, equivalently an EXACT-VALUATION pairing of subset sums (`v₂(difference) = v₂(h)`, exactly); and the free bottoms are governed by CONVEX minimization — a tie needs an exact address coincidence

**2026-08-27. Symbolic round, building the induction the two-valuation frame opened (R592):
"every node carries a free anti-chain plus a fold".** This round makes that a working engine.
Toolkit unchanged and strict: ultrametric, anti-chain, digits, split — the one algebraic fact
proved below (irreducibility of the fold modulus) is itself a 2-adic/anti-chain statement
(Eisenstein = total ramification = the modulus's own strong anti-chain). Every closure below is
checked against its banked counterpart; all agree.

---

## 1. ONE FOLD, ONE CHAIN `[P]`

In `P := 1−Q`, the free lift is `ẽ_j = Σ_{|A|=j} P^{ΣA}` (nonnegative coefficients — R592 §1)
and the fold is the quotient by `(P^h + 1)`. Splitting addresses by parity puts the children's
lifts in `ℤ[P²]`, and — the key bookkeeping fact — the child fold relation is
`(P²)^{h/2} + 1 = P^h + 1`: **the same polynomial**. Iterating:

> ### every level of the Merkle tower works modulo the ONE polynomial `P^h + 1`; level `r` lives in the subring `ℤ[P^{2^r}]`; the split is the component decomposition along the chain; and fold-death at a node ⟺ fold-death of both components in the subring. Fully descended (`r = log₂ h`), with `X := P^h`: **`e_j(U) = 0 ⟺ (X+1)` divides every column polynomial `g_c(X) = Σ_f N_{c+fh} X^f`** — the columns of R592 §2, now the bottom of the chain.

## 2. THE MODULUS IS 2-ADICALLY IRREDUCIBLE — products are transparent `[P]`

Substituting `P = 1+q`: `(1+q)^H + 1 = 2 + Hq + ⋯ + q^H` with every middle binomial even
(`H` a 2-power — binary containment), constant term `2`, leading term `1`: **Eisenstein at 2**,
hence irreducible — total ramification, the modulus's own anti-chain. Consequence: if the fold
kills a **product**, it kills a factor. Three closures, one line each, inside the frame:

- **rung 1**: `ẽ₁`'s columns are the antipodal cells; pair-free = singleton columns = no
  balancing possible.
- **rung `m`**: `ẽ_m` is a single monomial; `P ∤ P^h+1`, so no monomial dies.
- **rung 2**: the odd bracket is the product `ẽ₁^A·ẽ₁^B`; by irreducibility its death passes to
  a factor — a child rung-1 death — contradicting pair-freeness. *(Third independent derivation
  of B152; agrees.)*

> ### The fold cannot kill products of survivors. The only mortal objects are **sums** of products — and the first such object in the tower is the rung-3 bracket pair: `E₃ = ẽ₃^A + P'·ẽ₁^Aẽ₂^B`, `O₃ = ẽ₂^Aẽ₁^B + P'·ẽ₃^B`, each a TWO-term sum of positive products. The open theorem, upstairs: `(P'^{h/2} + 1)` never divides both.

## 3. Fold-death is an EXACT-VALUATION condition `[P]`

`(X+1) | g_c` for a nonnegative-coefficient column means the column's weight on even floors
equals its weight on odd floors — equivalently the column's entries pair off across floor
parities, and any two paired sums differ by an **odd multiple of `h`**:

> ### **fold-death at rung `j` ⟺ the multiset of lifted `j`-subset sums pairs off with every pair-difference of 2-adic valuation EXACTLY `v₂(h)`.** Pair-freeness is the rung-1 instance (the only odd multiple of `h` within range is `±h`: antipodal pairs). And the condition **recurses losslessly**: paired sums share their low bit, and halving divides the differences by 2 — a valid pairing condition one level down the chain, with the exact valuation dropping by one.

The theorem, in one sentence of the frame's language: *addresses unpairable at rung 1 have sums
unpairable at every rung* — the anti-chain must propagate from the points to their sums.

## 4. The free bottoms are CONVEX `[P]`

Let `μ(i) :=` the sum of the `i` smallest addresses of a child — **convex in `i`** (its
increments are the sorted addresses). The bracket `E_j`'s term `b` has minimal degree
`φ(b) = b/2 + μ_A(j−b) + μ_B(b)`, a sum of convex sequences, so:

> ### the minimizing `b` forms an **interval**; when it is a single point the bracket's bottom coefficient is `1` (unique minimizers multiply), and fold-death **forces an occupied floor exactly `h` above the bottom**. A tie requires the exact coincidence `1 + (next two `B`-addresses) = (released two `A`-addresses)` — a codimension condition the anti-chain generically forbids.

So the frame's picture of the pair: two positive polynomials, each with (generically) a unique
bottom `1`, must **simultaneously** balance every column — and every forced balance propagates
down the chain by §3, each level demanding a new exact coincidence. Rigidity says the demands
are unmeetable; the banked certificates (B166/B167) confirm it at small conductors.

## 5. The induction route, assembled `[architecture]`

- **Node data** (all free, all explicit): the positive lifts, their sorted-address convex
  minima, the bottom-uniqueness flags along the chain.
- **Transport**: the split is lossless (§1); products are transparent (§2); pairings/columns
  descend with exact valuation bookkeeping (§3); bottoms merge by convex minimization (§4).
- **Closed inside the frame**: rungs `1`, `2`, `m`; every rung against products.
- **The single open brick** (unchanged in content, minimal in form): the two-term brackets
  `E₃, O₃` are never *both* divisible by the one modulus. The frame's new levers on it: bottom
  uniqueness + forced floors (§4), the exact-valuation recursion (§3), and irreducibility (§2 —
  e.g. death of `E₃` means `ẽ₃^A ≡ −P'ẽ₁^Aẽ₂^B` mod the modulus: a **unit-times-product**
  congruence between positive polynomials, whose two sides have independently known bottoms).

## 6. Fences

§1–§4 are proved as stated; §2's rung closures were checked against their banked counterparts
(R581/R587's rung-1 and rung-2, B152) and agree; the Eisenstein computation is binary
containment only. §3's pairing form is an equivalent reading of column divisibility (the
algebraic form is primary). §4's tie analysis is exact but the word "generically" is doing
honest work — tied bottoms exist and are not classified here. The bracket statement in §5
remains open — it is the theorem. No experiments were run. Nothing here touches the per-prime
side or the assembly.

**The prize is not proved.**

## 7. Next

**(a)** The congruence form of §5: both sides of `ẽ₃^A ≡ −P'ẽ₁^Aẽ₂^B` have unique bottoms at
known degrees `μ_A(3)` and `1 + μ_A(1) + μ_B(2)` — when these disagree mod the fold's column
structure, death of `E₃` is impossible outright; work out the exact condition and its `O₃`
mate, and check whether the **pair** of conditions can hold simultaneously (this is R592 §4's
depth-coincidence system, now with convexity constraining the depths); **(b)** the tied-bottom
stratum: classify the address coincidences that flatten `φ` and run the same argument on the
next coefficient; **(c)** re-derive B185 (the horizon) in the frame: at full support `μ` is
`i(i−1)`-rigid and every column structure is explicit — the frame should reprove it without the
negation involution.
