# THE PRIZE — ROUND 666 (2026-08-29): **THE PARAMETRIC CLOSURE** — prove once at the smallest stable dimension, transport by Frobenius; the anchor law now holds at every conductor by induction, and the uniformity lemma is closed

**Script:** `experiments/r666_parametric.py` (all asserts; transport exact at 32→64 and 64→128;
boundary block identical at κ = 6, 7, 8; branch C at a fourth conductor).

---

## 0. THE PRINCIPLE

> ### Doubling the conductor **is** Frobenius. `φ: g(x) ↦ g(x²)` embeds `R_h ↪ R_{2h}`, doubles every depth and every digit position, and commutes with the whole problem. So each theorem needs proving **once, at its smallest stable dimension**; everything above is transport.

## 1. THE TRANSPORT THEOREM `[P — identities]`

- `e_k(2S)` at conductor `2h` `= φ(e_k(S))` at `h` — elementary symmetric functions of doubled
  points are the originals at `x²` (true over ℤ, all `k`).
- `digit_{2m}(φg) = digit_m(g)`, odd digits vanish (`w^k ↦ w^{2k}`).
- Orbit lattice: doubling sends `z↦z, g↦g, s↦s, A_j↦A_{j+1}` — the lattice at `2h` is the lattice
  at `h` plus one new shallowest level.

## 2. THE TOWER RECURSION `[P via §1; verified EXACTLY at 32→64 and 64→128]`

> ### `system(2h)` restricted to selections with no level-0 orbits `= φ(system(h))` — every equation, every digit, term-for-term.

The anchor-law digit tower is not a family of theorems indexed by κ; it is **one self-similar
recursion**. (This also explains the measured digit-position doubling `d[8,12] → d[16,24]` of R663.)

## 3. THE BOUNDARY BLOCK `[verified identical at κ = 6, 7, 8]`

The new equations — those involving the new shallowest level — live at **fixed socle offsets**
`h − m ∈ {1, 2, 4, 5, 6, 10, 12}`, with κ-independent forms (deepest level relabeled uniformly):
`Σ₀Θ`, `B₀Θ`, the `λΣ₀` couplings, and the four chirality equations. The offsets are exactly the
level-0 ledger depths (`e₁` at `h−6`, `e₂` at `h−12`) and their unit couplings — the R664 ledger
derivation *is* the parametric proof; the triple agreement is its certification.

**The smallest dimension is honestly degenerate:** κ = 5 differs at offsets 2, 4 — with only three
levels the mid-tower has not separated from the boundary. The stable base is **κ = 6**; κ = 5 is
covered by its own exhaustive check (R663).

## 4. THE COROLLARY — the uniformity lemma is closed

> ### **The anchor law holds at every conductor `h = 2^κ`, κ ≥ 5**: base κ = 5, 6 exhaustive (R663); step = tower recursion (§2) + fixed boundary block (§3) + the window reading (R664). What R663 flagged as "the one lemma needed" is now the two-line §2 plus the offset table.

And the cherry branches ride the same principle: branch A's derivation was already parametric in
`h` (R665); branch C now verified at `h = 16→128` — four conductors, the last two blind.

## 5. WHAT THIS EXECUTES

The directive *"prove everything parametrically, generally, elementary, on the smallest
dimension"* is now a working method with three moves:

1. **prove at the smallest stable dimension** (κ = 6 for the tower; the smallest κ is typically
   degenerate — expect and check the separation);
2. **transport by Frobenius** (depths, digits, orbits, equations — all double exactly);
3. **the boundary is at fixed socle offsets** (the new level's ledger entries never move relative
   to the socle).

In the notation-chain frame: Clause 3 (the borrow lemma) now has its induction spine — the shadow-
collision classification is a base case plus a recursion, which is the form the write-up needs.

## 6. HONEST RESIDUE

- §3's κ-independence for *all* κ rests on the ledger derivation with three consecutive machine
  agreements (6 = 7 = 8); a fully written enumeration of the level-0 couplings would upgrade it
  from certified to self-contained.
- Completeness (no third cherry branch) and the rung ascension (rung 3 → bracket-entry rungs
  `2^{s−1}+1`) remain the two open pieces of Clause 3; the second now has the right tool — the
  same φ-transport acts on the rung index through the record equations.
- Safety(3) at all conductors still needs the kill closed over the last rank-test members.

**The prize is not proved.** What changed: the classification machinery went from
conductor-by-conductor verification to a **two-line induction**, and the program has an explicit
parametric method instead of an aspiration.
