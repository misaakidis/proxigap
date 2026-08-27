# PRIZE ROUND 594 — TOWARD THE GENERIC SEAM LEMMA: the WRAP LEMMA (an arc of width `< h/j` is immortal at record `j` — death must wrap the fold), the FORCED-ADDRESS EQUATIONS (generic death demands four exact resonances), and the POLYGON CRITERION (a bracket dies only if the modulus's DIAGONAL enters its jet polygon — one geometric object replacing all digit machinery). Honest verdict: the lemma is **not closed** — its residue is "`H` tie-raises cannot co-occur", and a measured hint says individual death may already be impossible on the core

**2026-08-27. Symbolic round: the attempted proof of the generic seam lemma, with what it did
and did not yield.** Toolkit unchanged: positivity, unique extremes, columns, exact-valuation
pairing, and the 2-adic Newton polygon (whose additivity under products is the ultrametric
itself). Three theorems are proved; the lemma is not. The failure is localized precisely, which
is this round's value. Setting: children `A, B` pair-free with addresses in `[0, 2H)`,
`H = h/2`; brackets `E₃ = ẽ₃^A + X·ẽ₁^Aẽ₂^B`, `O₃ = ẽ₂^Aẽ₁^B + X·ẽ₃^B`; death = divisibility
by `X^H + 1`; joint death `⟺ (P^h+1) | ẽ₃(parent)`.

---

## 1. THE WRAP LEMMA `[P]`

If a polynomial's degree spread is `< H`, no two of its degrees share a column, so every column
polynomial is a monomial and `(X^H+1)`-death is impossible. Applied to the parent's record `j`
(degree spread `≤ j·(address spread)`):

> ### **if a pair-free configuration's addresses lie in an arc of width `< h/j`, its record `j` cannot die** — at any conductor, any mass. Death requires the `j`-sums to **wrap the fold**: the configuration must span the circle. (Consistent with, and explaining, the banked small-`𝔟` branch and the spread-out shape of every known Boolean survivor.)

## 2. The forced-address equations `[P]`

In the generic stratum both extremes of each bracket are uniquely attained with coefficient `1`
(convexity, R593 §4), and a weight-1 floor can only balance against odd floors of its own
column. Hence death of `E₃` forces **an occupied degree exactly an odd multiple of `H` above its
bottom and below its top**, and likewise for `O₃`:

> ### generic joint death imposes **four exact address equations** — e.g. at `E₃`'s bottom, either a `3`-sum of `A` equals `a₁+a₂+a₃ + (2r+1)H`, or a product degree `1 + a + (2`-sum of `B)` does — each a codimension-1 resonance among the addresses, with the exact 2-adic valuation `v₂ = v₂(H)` built in.

These are necessary only; they carve the death locus into an explicit thin variety but do not
empty it.

## 3. THE POLYGON CRITERION `[P]`

Write `u := X − 1`. The modulus is `X^H + 1 = 2 + Σ_{i≥1} C(H,i)u^i`; every interior lattice
point `(i, v₂C(H,i))` lies strictly above the segment from `(0,1)` to `(H,0)`, so its 2-adic
Newton polygon is a **single edge of slope `−1/H` and horizontal span `H` — the diagonal.**
Newton polygons of products add (Minkowski) — the ultrametric fact — so:

> ### a bracket dies **only if its jet polygon** (lower hull of `(d, v₂(J_d))`, `J_d` the `d`-th binomial moment — nonnegative, since the lift is positive) **contains the diagonal**: an edge of slope exactly `−1/H` spanning `H`. The Boolean window (R589) is precisely the polygon's left face (`v₂(J_d) ≥ 1` for `d < H`); the "one-halving" layers are its interior lattice points; every digit condition of R588–R590 is a point of this one geometric object.

Moreover jets of the two bracket terms **add without sign** (`J_d(E₃) = J_d(ẽ₃^A) +
J_d(Xẽ₁^Aẽ₂^B)`), so the bracket's polygon lies on the min-hull of the two terms' polygons
**except where their heights tie** — and only a tie can raise a point. Acquiring the diagonal
that the min-hull does not already have therefore requires **tie-raises at up to `H` positions
simultaneously**, each a codimension-1 coincidence of 2-adic depths.

## 4. The honest verdict `[owned]`

> ### **The generic seam lemma is not proved.** What is proved: death is confined to wrapped, resonant configurations whose bracket polygons carry the diagonal. What resists: no invariant yet forbids the `H` simultaneous tie-raises; positivity controls coefficients and the polygon controls depths, but death lives in their interplay, and every route tried this round reduced at that point to a known certificate layer.

The lemma's final reduced form: **"on the core (`α, β ≥ 3`), the `H` tie-raises that would lay
the diagonal under a bracket's polygon cannot co-occur."** One quantified statement; its
negation is a codimension-`H` locus meeting the (dimension-`~2H`) configuration space — the
right shape for a theorem, without a proof yet.

**A measured hint, recorded as a conjecture**: in the exhaustive census at `n = 16` and 320k
samples at `n = 32` (R586), *individual* bracket death at `j = 3` occurred **only** with a
mass-2 child (`(4,2)` and `(2,4)` splits). **Conjecture: on the core `α, β ≥ 3`, a single
bracket already cannot die** — if true, simultaneity is never needed and the seam lemma follows
from a one-bracket statement. This would also explain *why* the measured deaths need a monomial
`ẽ₂^B`: only a monomial partner is rigid enough to shadow `ẽ₃^A` column-by-column.

## 5. Fences

§1–§3 are proved as stated (§3's additivity is the standard ultrametric polygon theorem; the
modulus's polygon was computed from binary containment alone). §2 and §3 are necessary
conditions — nothing here is claimed sufficient. §4's conjecture rests on R586's censuses
(exhaustive only at `n = 16`) and should be tested at `n = 32` exhaustively on the residue cell
when experiments resume — **it is the cheapest decisive measurement now available**. The seam
lemma remains open; it is the theorem. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Decide the one-bracket conjecture: symbolically, attack "`ẽ₃^A ≡ −X·ẽ₁^A·ẽ₂^B` mod
`(X^H+1)` needs `ẽ₂^B` a monomial" — a statement about a positive product shadowing a positive
polynomial columnwise, where `β ≥ 3` makes the product's column profile provably *wider* than
`ẽ₃^A`'s in some column (a width-mismatch argument — the wrap lemma's tool, one level deeper);
**(b)** if (a) resists symbolically, the `n = 32` residue-cell census decides it empirically
first; **(c)** the tie-raise structure: formalize "codimension `H`" — whether the tie system is
overdetermined already over `𝔽₂` linear algebra on the jet parities.
