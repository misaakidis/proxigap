# THE PRIZE — ROUND 648 (2026-08-28): j = 9 — the first composite record needs a THIRD kill block; the naive depth law refuted and refined; SAFETY(9) EXHAUSTIVE AT h = 32; rigidity intact by exact evaluation

**Scripts:** `experiments/r648_j9.rs` (census + mod-4 kill over `2^32`, 7.4 s),
`experiments/r648_j9_mod16.py` (mod-8 layer + exact integer evaluation).

---

## 1. THE BAND STRUCTURE OF 9 [P + verified]

`9 = 3²`: `d₊ = v₂(9−1) = 3`, `d₋ = 1`. So `σ₉` is the **identity** at conductor 8 (a fully
trivial zone — the first record with one) and an involution exactly at 16, where it is the
**odd-cherry flip** (evens fixed, odds paired `s ↔ s+8`). At that first involution level
the `invariant + even ⟺ eigen` law HOLDS (2047/4095, zero violations — supporting
"the law holds at a record's first involution level, breaks only at a second", cf. j = 7),
and the norm `w·σ₉(w) = {0,1,9,10}` is invariant and eigen (twist 0): births at 16.

## 2. THE THREE-BLOCK KILL [exhaustive]

| layer | count |
|---|---|
| census at h = 32 (all `2^32`, `\|S\| ≥ 9`) | 80,516 |
| survive mod 4 | 8,896 — **all `\|S\| = 18 = 2j`**, one family |
| survive mod 8 (quadratic word-form layer) | 78 |
| survive mod 16 | **0** |

The 78 were finished by **exact integer evaluation**: for every mod-8-passing word of every
member (16 words each), `e₉(U)` computed exactly in `ℤ[x]/(x^{32}+1)` — no exact zero
exists (rigidity(9) intact at this scale), and the maximal 2-adic depth reached is exactly
3 digits: every word dies at mod 16.

> ### **SAFETY(9) holds exhaustively at `h = 32`, and needs THREE digit blocks past the Boolean phase — the deepest tower yet.**

## 3. THE DEPTH LAW, REFUTED AND REFINED

The R647 law "`v₂(j²−1) − 1` blocks" predicted two blocks for j = 9 (`v₂(80) = 4`); the
truth is three. The data now reads, as `(d₊, d₋ → blocks)`:

> `3: (1,2 → 1)  5: (2,1 → 1)  7: (1,3 → 2)  9: (3,1 → 3)`

No simple function of `(d₊, d₋)` fits all four (`max−1` fails only 9). Two candidate
refinements: **compositeness** (`σ₉ = σ₃²` — the record contains the record 3, and its
collisions can stack 3's tower on top of their own), and **`d₊`-dominance** (the trivial
zone depth feeding the word extra freedom: the deep family's words gain a digit per level
of trivial action). Discriminating experiments, cheap with the existing harness: `j = 11`
(`(1,2)`: predict 1 block), `j = 17` (`(4,1)`, prime: `d₊`-dominance predicts 4 blocks,
compositeness predicts fewer), `j = 15` (`(1,4) = 3·5`, composite with deep `d₋`).

## 4. Standing scoreboard

Safety exhaustively verified over the full `2^32` space for records **j = 3, 5, 7, 9** —
kill depths 1, 1, 2, 3 blocks — roughly 362,000 collisions, zero survivors, zero exact
zeros. The `W₃`/`W₄` machinery (quadratic word-forms; exact finishing) is built and
`j`-uniform.

## 5. Open, in order

1. The depth law (`j = 11, 15, 17` runs; then the theorem).
2. Decompile the deep families (j = 7's 3,328 at `|S| = 14`; j = 9's 8,896 at `|S| = 18` —
   both single-size, interval/arc-shaped: likely the wrap/arc calculus of R594 reborn).
3. The transported certificates one block deeper (R644's scheme at `W₃`).
4. Unchanged: the synthesis roadmap.
