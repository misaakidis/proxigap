# PRIZE ROUND 615 — THE CONVERSE BRICK, CORRECTED AND HALF-BUILT: the complete census shows `𝔅_{j=3}` is **larger than conjectured** (owned) — family ∪ ball-doubled members ∪ the **COMPLEMENT CLASS** `ℤ/h ∖ \{c, c+h/2\}` ∪ a deeper nested class — organized as a TOWER ("full outside a subball, structured pair inside"); the doubled members reduce by the ball map (conductor induction); and **the complement class DIES AT THE LADDER at every conductor**: `C(h−2,3)/2 ≡ 0` and `K ≡ 1` (via R612's partition-parity lemma at scale `h` plus a boundary cancellation, exhaustively verified)

**2026-08-27. Experimental + symbolic round on the converse
(`experiments/r615_{census,complement,compladder,allc}.py`).** The converse as conjectured in
R590/R614 was **incomplete — correction owned**: `𝔅` is closed under the ball embedding
(`S ↦ 2S, 2S+1`), so doubled members of smaller conductors belong to it, and the census reveals
in addition a co-side class the earlier table had hidden (at `h = 8` it *coincides* with the
family, which is what masked it).

---

## 1. The complete census `[M; exhaustive at h = 8, 16]`

`𝔅_{j=3}(8)` = the 4 family members (which equal `ℤ/8 ∖ \{c, c+4\}` — the coincidence).
`𝔅_{j=3}(16)` = **24 family** (mass 10) ∪ **8 ball-doubled** `h=8` members (mass 6,
single-class) ∪ **8 complement-class** members `ℤ/16 ∖ \{c, c+8\}` (mass 14). At `h = 32` a
random hunt (300k) found the three classes plus exactly one deeper member:
`(ℤ/32 ∖ 4ℤ) ∪ \{12, 20\}` — **full outside the subball `4ℤ`, plus a structured pair inside
it**: the family pattern one scale down. The emerging structure:

> ### `𝔅_{j=3}` is a **tower**: branching members are "full outside a 2-adic subball, plus a 2-point structured pair inside", one class per scale (family = coarsest, complement class = the pair-scale, the `h=32` find = the next), and single-class members are ball-embeddings of smaller conductors. `[conjectural beyond h = 16; generation law not yet proved]`

Single-class members need no new proof: by R602 §2's cluster reduction, their configurations
reduce to a smaller conductor — **conductor induction disposes of them** given the branching
classes die at every level.

## 2. THE COMPLEMENT CLASS DIES AT THE LADDER `[P as marked]`

For `S = ℤ/h ∖ \{c, c+h/2\}` (mass `h−2 ≡ 2 (mod 4)`), the top ladder line demands
`K ≡ C(h−2,3)/2 (mod 2)`:

- **`C(h−2,3)/2 ≡ 0`** `[P]`: the numerator's 2-adic valuation is exactly `3` (`h−2 = 2·odd`,
  `h−4 = 4·odd`), so `C(h−2,3) ≡ 0 (mod 4)`.
- **`K(full circle) ≡ 1`** `[P]`: the window count reduces by reflection to
  `N(h−1) + N(h−2)` — **R612's partition-parity lemma, verbatim at scale `h`** — which is odd.
- **the boundary terms cancel** (`A_c + A_{c+h/2} + B ≡ 0`): interval-parity computation in the
  R612 style; verified exhaustively for **every** `c` at `h = 8, 16, 32, 64` (and sampled at
  128), full write-out deferred. `[P-sketch; exhaustive verification]`

> ### Hence `K ≡ 1 ≢ 0`: **every complement-class member fails a proved necessary condition of death, at every conductor.** ([LIN] also fails on them — measured — a second, redundant kill.)

## 3. The state of terminal `j = 3` `[assessment]`

Dead by proof: the family (three layers, R590/R612/R614); the complement class (§2); all
single-class members (conductor induction). Dead by measurement, awaiting parametric proof: the
deeper tower classes (one representative known). Open: the **generation law** — that the tower
of "full-outside-a-subball + pair" classes plus ball embeddings exhausts `𝔅_{j=3}` — now the
precise content of the converse brick. Two encouraging structural facts: every class found so
far dies at an *already-proved* layer, and the tower's self-similar shape is exactly R589 §4's
descent-closed structure, which is the designated proof tool for the generation law.

## 4. Fences

§1 is exhaustive only at `h ≤ 16`; the `h = 32` picture rests on a 300k random hunt (structured
members of other shapes could hide). §2's boundary lemma is verified, not fully written. The
tower conjecture and the generation law are open; the deeper classes' deaths are unproved. The
corrections to R590 §1's converse conjecture and R614 §4's "single brick" framing are owned:
the brick is a classification-plus-kill program, of which two classes are now fully closed.
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The generation law via the descent: a branching `𝔅`-member's split satisfies the mod-2
pair; R589 §3's four-equation system on grandchildren + the chain-ring structure
(`𝔽₂[w]/(w^{H})` — every element a unit times `w^v`) should force the "full-outside-a-subball"
shape level by level; **(b)** the deeper tower classes' ladder/[LIN] status parametrically (the
`h=32` member's kill layer — measure first); **(c)** write out §2's boundary lemma.
