# PRIZE ROUND 609 — THE TERNARY CHEAT CALCULUS: the discrepancy of a matched pair obeys `2δ_{d+1} = δ_d + β_d` (a five-state walk driven by the column differences), cheats are EXCURSIONS whose minimal form is the CARRY TRADE `(+2, −1)` — "two bits at level `d` for one at level `d+1`" — so **all cheating is nonstandard binary rewriting**; rung 1 is free because a one-input adder has no carries (no cheats exist at `j = 1`); and the transfer lemma becomes a TILING statement: the triple set cannot be perfectly tiled by realizable walks ending in the odd-top condition

**2026-08-27. Symbolic round, executing R608 §5(a): the cheat calculus, derived completely.**
Everything is elementary binary arithmetic; the automaton is exact (with its 9-state refinement
noted); the calibration against rung 1 comes out perfectly.

---

## 1. The discrepancy recursion `[P]`

For a matched pair `(T, T̃)` with column counts `b_d, b̃_d ∈ \{0..3\}` and carries
`c_d, c̃_d ∈ \{0,1,2\}`, set `δ_d := c_d − c̃_d` and `β_d := b_d − b̃_d`. Output-bit equality
below the top forces `β_d ≡ δ_d (mod 2)`, and the adder transitions subtract to:

> ### `2δ_{d+1} = δ_d + β_d`,  `δ_0 = 0` — equivalently `δ_d = 2^{−d}·Σ_{i<d} 2^i β_i`: **the cheat state is the running 2-adically-weighted column imbalance, renormalized.** Integrality of `δ` *is* the output-equality parity; the bound `|δ| ≤ 2` is automatic. The top condition (opposite bits at `k−1`) reads `δ_{k−1} + β_{k−1}` odd.

## 2. The automaton `[P]`

States `δ ∈ \{−2, −1, 0, 1, 2\}`; a step to `δ'` carries the label `β = 2δ' − δ`, allowed when
`β ∈ [−3, 3]`:

| from | to (label `β`) |
|---|---|
| `0` | `−1 (−2)`, `0 (0)`, `+1 (+2)` |
| `±1` | `∓1 (∓3)`, `0 (∓1)`, `±1 (±1)`, `±2 (±3)` |
| `±2` | `0 (∓2)`, `±1 (0)`, `±2 (±2)` |

The **aligned pair** is the constant-`0` walk with all labels `0` (R608 §3, recovered). The
exact pair-state is `(c, c̃)` (nine states); the `δ`-automaton is its faithful quotient for the
recursion, and the necessary envelope for realizability. For `j`-fold sums the state space is
`\{−(j−1), …, j−1\}` — **ternary is the signature of `j = 3`**.

**Calibration `[P]`**: at `j = 1` there are no carries, `β ∈ \{−1,0,1\}` meets the parity
constraint only at `β = 0`, and the automaton has a single state — **no cheats exist: twins of
single addresses must be aligned, which pair-freeness forbids. Rung 1 is free because a
one-input adder is carry-free.** (Rung 2's automaton admits cheats; its closure came from the
multiplicative structure — the calculus is necessary, not sufficient, and says so.)

## 3. Cheats are nonstandard binary rewriting `[P]`

A cheat is an excursion of the walk from `0`. The minimal closed excursions are
`0 → ±1 → 0` with label pairs `(±2, ∓1)`, contributing `2^d·(±2) + 2^{d+1}·(∓1) = 0`:

> ### **the minimal cheat is the carry trade `2·2^d = 2^{d+1}`** — two extra set bits at one level exchanged for one at the next. Every excursion is a chain of such trades (all closed label sequences satisfy `Σ β_i 2^i = 0` with the walk constraints): **the cheat group is exactly the rewriting calculus of nonstandard binary representations**, tracked by the borrow `δ`. An open excursion reaching the top with `δ_{k−1} + β_{k−1}` odd is a twin whose `h`-difference is manufactured from carry trades rather than word columns.

## 4. The transfer lemma as a tiling statement `[statement — open]`

A death pairing tiles all `C(m,3)` triples by matched pairs, each pair a walk of the automaton
whose labels `β_d` must be **realized** as differences of actual column counts of 3-subsets of
a pair-free address set (a `±3` label needs all three addresses of one triple to differ from
all three of the other at that bit — the strongest single demand the calculus contains), and
each walk must end in the odd-top condition. **The transfer lemma = no perfect tiling exists.**
The aligned tiles are the sign phase (word-column pairs on equal support statistics; the
horizon's odd class kills aligned-only tilings there); the cheating tiles are constrained by
realizability and by the global conservation of column sums across the tiling — the accounting
identity to exploit next.

## 5. Fences

§1–§3 are proved (the transition table was enumerated exhaustively over the state and label
ranges; the `j = 1` calibration and the recursion's closed form were checked directly). §4 is
the lemma's new equivalent form, open. The `δ`-automaton is exact as a quotient; finer
realizability lives in the 9-state product and in the address-space constraints, neither of
which is resolved here. No experiments were run. Nothing here touches the per-prime side or the
assembly.

**The prize is not proved.**

## 6. Next

**(a)** Realizability: which labels are possible per level given pair-freeness — in particular
`β = ±3` and consecutive `±2`s interact with the configuration's bit-columns; derive the
excluded label patterns; **(b)** the conservation law: summing labels over a perfect tiling,
each bit-column's total is fixed by the configuration — write the tiling's global accounting
identity and test whether the odd-top requirements are jointly compatible with it (this is the
lemma's first genuinely global constraint in the calculus); **(c)** the aligned sector against
R590's `[LIN]` (unchanged from R608 §5(b)).
