# THE PRIZE — ROUND 381 (analytic; the user's Merkle-budget intuition, audited): **correct, with two dressings — the *price* is constant (the prime's line and the allowance never change), the *budget* halves per merge (availability), so danger grows toward the horizon and the capacity is the unique crossing; "balls big enough" is true and proved for the tree's own cells at the capacity rung (26.6 bits of room), the overlap that remains to forbid is not geometric but census — the unscheduled collisions of the folding hash — and the still-open half is exactly that no line's unscheduled collisions exceed the 2.2–2.85-bit leftover** — **(381-A, the intuition confirmed)** building the tree is Merkle aggregation leaf-side-at-the-horizon: rung `2^h` bills merge level `h+1`, each merge **halves the spendable exponent** (`2^{201.9} \to 2^{100.4} \to 2^{49.7}` …) while the **price is rung-independent** (`ε^\ast|𝔽| = 2^{127}`, set by the prime and the target alone — the value space `𝔽_p` is the same at every rung); hence the danger gradient points at the horizon: margins `-74.9` (rung 1, overflow — this is what pins the capacity from above, 372), `+2.2`–`2.85` (rung 2, the capacity), `+77` and widening beyond; **(381-B, uniqueness of the crossing)** the census is monotone in the radius (machine-checked) and the ladder halves per level, so there is **exactly one crossing and no re-entry**: the capacity is a stable integer, not a knife edge (the adjacent-rung drop is `101` bits); **(381-C, what is proved of "big enough")** at the capacity rung the tree's own cells are big enough, provably: the scheduled collision census of the first unpaid merge is `\tfrac{3^{64}-1}2 = 2^{100.44} ≤ 2^{127}` with `26.6` bits of room (ternary-generic), unique decoding on cells never collides at any depth (335-F), and the ultrametric packing has zero kissing at every level — **the tree half of the user's requested theorem is a theorem**; **(381-D, the dressing that matters)** at the capacity radius the *Hamming* balls overlap and must (past Johnson — 373-B), so "avoid ball overlaps" must be read as **census, not geometry**: what remains to prove is that the *unscheduled* collisions — sporadic strata (the merges the configuration has not pre-paid, spread by the boundary tower) and the prime's extra erasures (dirty-`𝔭`, window-localized by 374-C) — stay within the `2.2`–`2.85`-bit leftover, over **every** line at once: the universal half, in the user's language: *the leaf-side cells at the last passing rung are big enough iff the first unpaid merge's unscheduled collision census fits the leftover budget*

**2026-08-19.** Analytic; no computation. Audit of the user's stated intuition against the
ledger. Sources: 335-F, 372, 373-B, 374, 379-D, 380, the paper §§14, 16.

---

## 1. 381-A — the budget picture, exact

| rung `a = 2^h` | merge billed | spendable exponent (ladder) | price | margin |
|---|---|---|---|---|
| 1 | level 1 | `2^{201.87}` | `2^{127}` | **`-74.9` (overflow)** |
| **2** | **level 2** | `2^{100.44}` | `2^{127}` | **`+26.6` tree / `+2.2`–`2.85` all-lines measured** |
| 4 | level 3 | `2^{49.66}` | `2^{127}` | `+77.3` |
| 8 | level 4 | `2^{24.28}` | `2^{127}` | `+102.7` |

Two clauses of the intuition, dressed: *"the space is the same at all rungs"* — yes for the
**price** (the prime's challenge line and the allowance; the crystal itself shrinks per rung,
so the constant object is the price, not the crystal); *"halving the available space"* — yes
for the **budget** (each merge halves the quotient, hence the spendable exponent). Constant
price against a halving budget is the whole shape of the problem, and the danger gradient
points at the horizon exactly as stated.

## 2. 381-B — one crossing, stable

The censuses are monotone in the radius (machine-checked antitonicity), and the ladder halves
per level against a fixed price: the good set of rungs is an up-set, the crossing is unique,
and the adjacent-rung gap is `101` bits — the capacity is a stable integer. ("More dangerous
toward the horizon" is a theorem: the margin is monotone in the rung.)

## 3. 381-C — the proved half of "big enough"

Three statements already secure the tree's own cells at the capacity rung: zero ultrametric
kissing at every level (the strong antichain); unique decoding over disjoint cells collides
never, at any depth (335-F); and the scheduled census of the first unpaid merge at rung `2` is
`2^{100.44}`, `26.6` bits inside the price (the ladder, ternary-generic). **On the tree, the
cells at the capacity are big enough — proved.** The overflow at rung `1` (proved,
unconditional on the list side, ternary-generic on the MCA side; 372) is what pins the capacity
against the horizon from above.

## 4. 381-D — the one dressing the intuition needs

Past Johnson, Hamming balls of the capacity radius overlap enormously and no theorem can say
otherwise (373-B): *"avoid ball overlaps"* must be read in the census sense — bound the
**unscheduled collisions** of the folding hash. These live in exactly two channels, both
already named: the sporadic strata (configurations that have not pre-paid their merges; their
bills spread across levels by the boundary tower, and by 374-D must be priced at **image**
level), and the prime's extra erasures (dirty-`𝔭`; one coordinate, one level, inside the
`ℓ^2`-window by 374-C; the `w ≈ 64` shell outside it). So the user's requested theorem, stated
exactly:

> ### **(the universal half, Merkle form)** at the capacity rung, for every line at once: the unscheduled collision census of the first unpaid merge is at most `2^{2.2}`–`2^{2.85}` times nothing beyond the scheduled one — the leftover budget. The tree half is proved; this half is T3/T4/T5, measured safe at six orders and open in general.

## Fences

This is an audit round: 381-A/C assemble proved statements, 381-B is the monotonicity already
in the paper, 381-D restates the open universal half in the user's language and adds no bound.
The `+2.2`–`2.85` all-lines figure at rung `2` remains *measured* (six orders), not proved; the
`26.6`-bit figure is the tree stratum's and is conditional on ternary-genericity at the named
prime (unconditional in char `0`). No experiments run.

**The prize is not proved.** The intuition stands with its two dressings: constant price,
halving budget, danger at the horizon, capacity at the unique crossing — the tree's cells there
are provably big enough, and what remains is that nobody's unscheduled collisions, summed over
every line, exceed a leftover of between two and three bits.
