# THE PRIZE — ROUND 647 (2026-08-28): THE j = 7 TEST — the regime change is real: the invariance law breaks at 7's second involution level, the mod-4 kill leaves ONE family of 3,328 survivors, and the THIRD digit block kills them all; SAFETY(7) EXHAUSTIVE AT h ≤ 32

**Scripts:** `experiments/r647_census7.rs` (the `2^32` j = 7 census, 5.9 s),
`experiments/r647_kill7.rs` (the mod-4 kill over 280,040 members, 2.6 s),
`experiments/r647_j7.py` (invariance tests, h = 16 level, the mod-8 machinery).
R646 §5.1's `ord(7)` misstatement was corrected in place before this round (owned there).

---

## 1. THE CORRECTED PREDICTIONS, AND WHAT HAPPENED

`v₂(7²−1) = 4` — one deeper than 3 and 5 — so 7 has TWO involution conductors (8 and 16),
`σ₇` at 8 is inversion (the norm degenerates to the cube germ `x⁻¹w²`), the mixed norm
`{0,1,7,8}` is born at 16, and the kill obstruction can sit one digit deeper. All four
predictions realized:

- **The invariance law breaks.** At 8, `invariant + even ⟺ D₇-eigen` holds (15/31). At the
  second involution level 16 it FAILS (127/511 with violations; the invariant norm
  `{0,1,7,8}` is NOT an eigenvector). The true criterion is
  `1 + g^{j−1} ≡ monomial (mod Ann(g))`: evenness is only the unit-ness half; sufficiency
  needs depth, which 7's larger invariant sector lacks. R643's law was a (3,5)-landscape
  fact — the mechanism keeps the criterion, drops the shortcut.
- **The census explodes:** 0 / 76 / **280,040** at `h = 8/16/32` (exhaustive `2^32`), odd
  sizes present.

## 2. THE THIRD DIGIT BLOCK [the round's headline]

> ### The mod-4 kill leaves **3,328 survivors — a single family, all `|S| = 14`, both-proper**: for each, sign words exist with `e₇(U) ≡ 0 (mod 4)`. The safety tower must go one block deeper — exactly what `v₂(7²−1) = 4` predicts. And it suffices: expanding `e₇(U) ≡ E − 2Σε_sD_s + 4Σ_{s<t}ε_sε_tD_{st} (mod 8)`, with `W(ε) = (E−2ΣεD)/4` **affine-linear** on the mod-4 solution space [P] and the pair term quadratic, the mod-8 evaluation over every solution word of every survivor finds **zero alive**.

> ### **SAFETY(7) holds exhaustively at `h ≤ 32`** (76/76 at 16 in two blocks; 280,040/280,040 at 32, of which 3,328 need the third block).

First occurrence of a third-block kill in the campaign. The general law this establishes
empirically: **the tower depth is governed by the record's own Wieferich-type datum
`v₂(j²−1)`** — the digit where the record's degeneracy deviation lives is the digit where
its sporadics die.

## 3. What this changes in the fundamental chain

R2 (transversality) is not "two blocks always": it is "`v₂(j²−1) − 1` blocks past the
Boolean phase" (measured: j = 3, 5 need one, j = 7 needs two on one family). The mod-8
machinery — quadratic word-forms on the affine solution space, the affine-linearity of the
halved residual — is now built and reusable; it is the `W₃` (length-3 Witt) layer of the
same non-lifting principle.

## 4. Open, in order

1. Decompile the 3,328-family (its birth origin — presumably the conductor-16 invariant
   sector whose eigen-failure §1 measured; its fold profile spans many valuation pairs).
2. The transported mod-8 certificate (R644's scheme one block deeper) — one `W₃` constant
   for the family at every conductor.
3. The general-`j` statement of the depth law (`v₂(j²−1)` blocks) and the refined birth
   criterion (`1+g^{j−1} ≡ monomial mod Ann`).
4. Unchanged: the synthesis roadmap (base constants, fixed-origin, webs, mod-3).
