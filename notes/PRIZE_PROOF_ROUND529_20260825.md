# PRIZE ROUND 529 — quantum safety at Johnson and at `δ*`: Grover halves the spare, the query count binds, and one bracket below `δ*` is the post-quantum optimum

**2026-08-25. Analytical; exact arithmetic on both soundness components.** A scope round, not a
proof round: what the program's own quantities say about FRI/AIR against a quantum prover, at the
classical Johnson radius and at our `δ*`. The conclusion is not the expected one — the
near-capacity gain **survives** quantization, provided one bracket of back-off.

---

## 1. Where Grover acts `[P — standard, in our idiom]`

A quantum prover's only lever is **Fiat–Shamir**: with the challenge a function he can evaluate
offline, any strategy succeeding with probability `ε` is amplified to certainty in `√(1/ε)`.
Interactive FRI keeps its classical soundness; the non-interactive version loses half of every
exponent. Nothing in the code, the fold, the numeral, or the census changes — Grover touches only
the comparisons. Three surfaces:

- **proximity** — grinding the batching/folding challenge into the bad set. Classical cost is the
  **spare width** `= \log_2|F| − \text{numeral}`; quantum is **half** of it.
- **queries** — grinding the query positions to miss the false leaves: `α^{−ℓ}` with `α = 1−δ`;
  quantum halves the exponent, so `ℓ` must satisfy `α^ℓ ≤ 2^{−2λ_q}`.
- **hash** — Grover second-preimage `2^{h/2}`; at `h = 256` that is `2^{128}` and not binding
  (truncated hashes or 128-bit sponge capacity would be).

**Grover gives him nothing else.** Constructing a horizon configuration is free (no search to
amplify); accidental configurations cost `2^{n/2}`; and TIV search is *low-density subset-sum*,
where classical lattice reduction beats Grover outright.

## 2. The two radii, side by side `[M — exact arithmetic, n = 2^{20}, ρ = ½, |F| = 2^{256}]`

| radius | `a` | base `N` | numeral | spare | **PQ proximity** | bits/query |
|---|---|---|---|---|---|---|
| Johnson `0.2929` | 217 160 | 4 | 3.2 | 252.8 | **126.4** | 0.500 |
| **`δ* = 0.4961`** | 4 097 | 128 | 101.4 | 154.6 | **77.3** | 0.989 |
| one bracket down `0.4922` | 8 193 | 64 | 50.7 | 205.3 | **102.6** | 0.978 |
| two brackets `0.4844` | 16 385 | 32 | 25.4 | 230.6 | **115.3** | 0.956 |
| unique decoding `0.2500` | 262 145 | 2 | 1.6 | 254.4 | **127.2** | 0.415 |

and the query counts that follow:

| radius | classical `λ=128` | PQ `λ_q=100` | PQ `λ_q=128` |
|---|---|---|---|
| Johnson | 256 | **400** | 512 |
| `δ*` | 130 | 203 — **proximity fails (77 bits)** | 259 — fails |
| **one bracket down** | 131 | **205** ✓ | 262 — fails |
| two brackets | 134 | 210 ✓ | 268 — fails |
| unique decoding | 309 | 482 ✓ | 617 — fails |

## 3. What this says `[four findings]`

**(i) 128-bit post-quantum proximity is unreachable with a 256-bit field.** The maximum is
`127.2` bits, attained only by folding to `N = 2` (i.e. `δ = ¼`), and it costs 617 queries.
Reaching a true 128 requires a wider register, full stop.

**(ii) Johnson is within one bit of PQ-optimal on proximity** (`126.4` of a possible `127.2`) —
but it pays for it with the least informative queries in the table (`0.5` bits each), hence
`2×` the proof.

**(iii) `δ*` as published is a classical-only parameter.** Its PQ proximity is `77.3` bits, short
of any serious post-quantum target. Anyone quoting `δ*` must quote it as a *classical* threshold.

**(iv) But the near-capacity gain survives — one bracket below `δ*` is the PQ optimum.** At
`a = 8193`, `δ = 0.4922`: proximity `102.6` bits (clears `λ_q = 100`) with **205 queries against
Johnson's 400**.

> ### **Half the proof size at equal post-quantum security.** The classical payoff of working near capacity is not destroyed by Grover; it costs exactly one bracket of back-off — the same back-off already recommended for classical safety margin.

## 4. The design rule

> `λ_{PQ} = \min\big(\tfrac{\text{spare}}2,\ \tfrac{ℓ·\log_2(1/α)}2,\ \tfrac h2\big)`

Two of the three move in opposite directions with `δ`: **smaller `δ` improves proximity and
degrades query informativeness**; the optimum is interior, and post-quantum it sits one bracket
below `δ*` rather than at Johnson. At sensible parameters the **query count is the binding
term** — not the radius and not the hash. So post-quantum parameter selection is a query-count
problem with a proximity side-constraint, and choosing the radius to maximize bits-per-query
subject to `spare/2 ≥ λ_q` is the whole rule.

## 5. The layered binding (why the leaves are not our problem)

The arithmetic fold compresses at fine scales and is injective at coarse ones, crossing at
density 1 — rank `161.5`, level `11.66`:

> **levels 0–11: only the Merkle hash binds** (arithmetic density `> 1`, astronomically many
> configurations per value). **Levels 12+: the arithmetic binds too.**

So a *false leaf* is a hash-layer break (Grover `2^{h/2}`, or — realistically — commit false
leaves and grind the queries to miss them), while **TIV is a coarse-scale break** on the other
side of the handoff. Our open item lives at the top of the tree; leaf binding is the hash's job
and is unaffected by anything in this program.

## Fences

§1 is standard quantum-search accounting stated in the program's idiom; §2 is exact arithmetic
on the census/query formulas, at one rate (`ρ = ½`) and one field size. This composes the
proximity and query components only — it is **not** a full protocol analysis (no FS transform
tightness, no measure-and-reprogram loss, no recursion). The arithmetic-layer open item (the
relation theorem / TIV) is **classical** and untouched by any of this. **The prize is not
proved.**
