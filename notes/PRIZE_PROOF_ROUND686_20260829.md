# THE PRIZE — ROUND 686 (2026-08-29): **KERNEL DEPTH QUANTIZATION** — the branching factor is bounded by the antipodal pairs in the support

**Symbolic round — no computations run.** Continues R685. Target: the pole cost `dim ker Ψ`.

---

## 1. THE QUANTIZATION THEOREM `[P]`

The kernel ledger (R685) reads `min(v+G, h) = min(v+H, h)` with `v = v(d)`,
`G = min(2^{v₂(v)}, v(c(u_d)))`, `H = v(1+e₂+e₁d)`, `α = v(e₁)`, `β = v(1+e₂)`.

- **Capped branch**: both sides `≥ h` requires `2^{v₂(v)} ≥ h−v`; with `2^{v₂(v)} ≤ v` this forces
  `v ≥ h/2`.
- **Uncapped branch**: `H = G ≤ 2^{v₂(v)}`. If `β > α+v` then `H ≥ α+v > v ≥ 2^{v₂(v)}` —
  impossible. So `β ≤ α+v`, hence `H ≥ β`, hence `β ≤ 2^{v₂(v)}`.

> ### Every kernel element satisfies `v(d) ≥ h/2` **or** `2^{v₂(v(d))} ≥ v(1+e₂)` — i.e. its depth is divisible by `2^{⌈log₂ β⌉}`.

Shallow kernel elements have **quantized depths**; in particular if `β ≥ 2` no kernel element of
depth `< h/2` has odd depth.

*Check (`h = 8`, `S = {1,2,3,5,6,7}`):* measured kernel depths 4, 4, 6 — all `≥ h/2 = 4`, so the
theorem is vacuous precisely there. That is why the smallest object showed nothing, and it is a
warning that this constraint needs a **larger** conductor to bite.

## 2. THE DEEP PART IS COMBINATORIAL `[P]`

`(w^{h/2}) = ker π` (the fold), so `d ∈ V` has `v(d) ≥ h/2` iff `π(e₁(T)) = 0` iff every antipodal
cell is evenly covered by `T`:

> ### `V ∩ (w^{h/2}) = { T ⊆ S : T is a union of antipodal pairs }`, of dimension `p(S)` = **the number of antipodal pairs contained in `S`**.

## 3. THE BRANCHING BOUND `[P]`

> ### `dim ker Ψ ≤ p(S) + (\text{the quantized shallow part})`

The **pole cost** — the determinant route's open item (R680) — is therefore bounded by the number
of antipodal pairs in the support, plus a correction whose depths are forced onto multiples of
`2^{⌈log₂β⌉}`. When `β` is large the shallow part is heavily quantized and the branching is
essentially `p(S)`.

*Check:* `h = 8`, `S = {1,2,3,5,6,7}` has pairs `{1,5},{2,6},{3,7}` so `p = 3`, and the measured
`dim ker = 2 ≤ 3` ✓.

## 4. WHY THIS IS THE RIGHT KIND OF BOUND

`p(S)` is a **support statistic that the ledger already tracks** — antipodal pairs are the fold's
fibres, the leaves of the ball tree, and the thing pair-freeness was spent on. So the branching
factor is controlled by the same object the whole tower is built from, not by an auxiliary
quantity. It also predicts the qualitative behaviour: **dense configurations (many antipodal pairs)
branch more**, which is consistent with the census growing rather than thinning.

## 5. STATUS

`[P]` §§1–3, from the ledger and the fold. Asserts owed: the quantization theorem against measured
kernels at `h = 16, 32` (**where it is not vacuous**); `dim(V ∩ ker π) = p(S)`; and whether
`dim ker Ψ ≤ p(S)` holds outright — the sharper statement the `h = 8` datum is consistent with.

**Safety(3) is not proved; the prize is not proved.**
