# THE PRIZE — ROUND 641 (2026-08-28, symbolic + sweeps): THE PAIR-SIBLING THEOREM — a 2-element class collapses the sibling system to an EIGENSET condition; exhaustive δ-sweeps at m = 16, 32; the family MUTATION; cocycle rigidity mod w̄⁴; the first safety kills at conductor 64

**Scripts:** `experiments/r641_pairsweep.rs` (all `2^32` subsets × five δ's + the both-odd
probe, ~5 s), `experiments/r641_pairsibling.py` (every claim asserted). Continues R640 §5
item 1; every hand identity machine-checked before use.

---

## 1. THE REDUCTION [P]

For a both-proper collision whose class `B = {b, b+δ}` has two elements (`e₃(B) = 0`,
`e₂(B) = x̄^{2b+δ}` a monomial), the sibling system collapses to **two conditions on `A`
alone** — no depth-2 needed:

> ### (P1) `e₃(A) = x̄^{2b+δ+1}·f_A` — `A` is an **eigenset** of the triple-digest
> ### (P2) `(1+x̄^δ)·e₂(A) = 0` — i.e. `v(e₂(A)) ≥ m − 2^{v₂(δ)}`

Define `EIG(m; c, j) := {A proper : e₃(A) = x̄^c f_A, v(e₂(A)) ≥ m − 2^j}`; the pair-sibling
strata are `EIG(m; δ+1, v₂(δ))` up to translation. Via Girard, (P1) is the universal node
equation with carry `K = x̄^c + f² + e₂` — the monomial-shifted-carry stratum, met from below.

## 2. COCYCLE RIGIDITY MOD w̄⁴ [P]

For **every** unit `u`: expanding `σ̄₃(u)` and `u^{-1}` digit-by-digit, both equal
`1 + u₁w̄ + (u₁+u₂)w̄² + (u₁+u₃)w̄³ (mod w̄⁴)`, hence their product is a square:

> ### `σ̄₃(u)/u = 1 + u₁w̄² (mod w̄⁴)`, so `v(σ̄₃(u) + u³) ≥ 4` on units

(min over 5000 random units at m = 32: exactly 4). Digit consequences for (P1): the carry
bracket is a unit iff `|A| ≡ 0, 3 (mod 4)`; and `v(f_A) ≡ δ+1 (mod 2)` — the depth-parity
lemma re-derived in one line since (P2) makes `e₂` invisible below the socle.

## 3. THE SWEEPS [exhaustive at m = 16 and m = 32]

| δ class | m = 16 | m = 32 |
|---|---|---|
| δ odd | 2 solutions, 12-element, mixed parity | 2 solutions, 12-element, **all-odd** |
| δ ≡ 2 (mod 4) | **empty** | **empty** |
| δ = 4 | **empty** | **empty** |
| δ = m/4, m/2 | cube `x̄^ρw̄^{13}` | cube `x̄^ρw̄^{29}` (both δ = 8, 16) |
| both-odd probe (`|B|=1`: `e₂ = e₃ = 0`) | empty (census) | **empty** |

## 4. THE MUTATION AND THE ALL-ODD REDUCTION [P + exhaustive]

The δ-odd family cannot keep its m = 16 shape: (P2) with δ odd forces `e₂(A) ∈ {0, Z̄}`, and
the complement transform turns that into `Q(Ā) := Σ_{i≤j}x̄^{a_i+a_j} ≈ Z̄` — but the closed
pair-sum digest of a `k`-set has at most `k(k+1)/2` monomials, which cannot cover the `m/2`
socle ones once `m ≥ 32` with `k = 4`. **The family mutates instead of scaling**: at m = 32
both solutions are all-odd, and the parity transform gives an exact recursion:

> ### `A` all-odd solves (P1),(P2) with δ odd at `m` ⟺ `Y = (A−1)/2` satisfies `e₃(Y) = f_Y` and `e₂(Y) = 0` at `m/2`

— the EIG tower is **self-similar** (`EIG(m; even, 0)` all-odd ⟺ `EIG(m/2; 0, −∞)`).
Conductor 16 has exactly two such `Y` (the sweep's solutions are exactly their lifts
`2Y+1`); conductor 8 has none (why m = 16's solutions had to be mixed-parity). The census
census-shape at each conductor is the previous conductor's Y-census — small-conductor
extrapolation fails *by mechanism*, not accident.

## 5. THE CUBE FAMILY IS CONDUCTOR-UNIFORM [P-route + verified]

New tool, the **cube e₃-recursion** (`z = x̄^{2^e}`, `e ∉ bits(k)`):

> ### `e₃(cube(k+2^e)) = w̄^{2^e}·[(1+z+z²)·e₃(cube k) + z·w̄^k·e₂(cube k)]`

(50/50 exact). With `e₂(x̄^ρw̄^k) = Σ_{e∈bits(k)}x̄^{2^e+2ρ}w̄^{2(k−2^e)}` (R639) this computes
every cube digest in closed form: `e₂(cube w̄^{m−3}) = x̄^{m/2+2ρ}w̄^{m−6}`, so (P2) holds iff
`2^{v₂(δ)} ≥ 6`, i.e. `δ ≡ 0 (mod 8)` — matching the sweep (δ = 8, 16 at m = 32; δ = 8 at
m = 16), and the cube `x̄^ρw̄^{m−3}` appears at every conductor.

## 6. SAFETY AT CONDUCTOR 64 — first probes [verified]

The m = 32 solutions generate **six sporadic both-proper collisions at h = 64** (sizes 14,
18) — beyond any census (`2^64` is unreachable exhaustively). All six are genuine
(`e₃ ≡ 0 mod 2`) and **all six are killed mod 4**. The branch calculus now *generates*
collisions at unreachable conductors and the kill layer holds on every one produced so far.

## 7. Open, in order

1. δ ≡ 2 (4) and δ = 4 emptiness as a theorem (measured at two conductors; the `Q`-monomial
   count plus §2's digit ladder is the route — the contradiction sits above depth 4, where
   §2's rigidity ends; next digit block of `σ̄₃(u)/u` needed).
2. The Y-system (`e₃ = f`, `e₂ = 0`) at general conductor — the δ-odd family's true
   recursion base; classify its solutions (2 at 16, 0 at 8; conductor 32 needs a sweep).
3. `|B| > 2` thin classes (cubes, cherry-webs) by the same collapse — completes the m = 16
   five-orbit classification as a theorem.
4. Both-odd: the `|B| = 1` probe is empty through m = 32; `|B| = 3` unswept.
