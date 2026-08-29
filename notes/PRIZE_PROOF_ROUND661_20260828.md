# THE PRIZE — ROUND 661 (2026-08-28): **THE GAUSSIAN-PAIR FAMILY, CLOSED** — a proved kill for an explicit infinite family at every conductor, by a pure support argument: the fold puts every row on the subgroup `nℤ`, and the target's `x^u` coefficient escapes it

**Script:** `experiments/r661_family.py` (every step of the proof asserted, `h = 16 … 256`). Executes
route 1 of the R660 handoff — the symbolic family computation.

---

## THE THEOREM `[P]`

> ### Let `h = 2^κ`, `1 ≤ i ≤ κ−2`, `n = 2^i`, `C = H_i = nℤ/h` (so `q = |C| = h/n ≥ 4`), `u = n/2`, and
> ### `S = C ⊔ {u, u + h/2}`.
> ### Then `S` lies in the Boolean phase, and **`F ∉ Ψ(V_S)`** — so `e₃(U) ≠ 0` for **every** sign vector on `S`. The family is killed at every conductor.

## THE PROOF

**(1) The fold kills the coset.** `π: R_h → R_{h/2}` is ANF-digit truncation (R659). Since
`h/2 ∈ H_i`, every fibre of `C` is doubly covered, so `π(e₁(S)) = 0`; and `π(e₂(S)) = c²` with
`c = e₁(S̄)`, `S̄ = H_i' ⊔ {ū}` — R658's Gaussian normal form.

**(2) The level-1 rows are two monomials on `nℤ`.** `γ' = w^{h/2−n}` is the `H_i'`-coset sum, and
`γ'² = w^{h−2n} = 0` in `R_{h/2}` because `n ≤ h/4`. Hence

> `Ψ'(x^t) = x^t(γ'² + x^{2ū} + x^{2t}) = x^{t+2ū} + x^{3t}`,

and since `2ū = n` and `t ∈ nℤ`, **both exponents lie in `nℤ/(h/2)`: every level-1 row is supported
on the subgroup `nℤ`.**

**(3) The target escapes that subgroup.** In
`e₃(S) = e₃(C) + (x^u+x^v)e₂(C) + x^{u+v}e₁(C)` the first term is supported on `nℤ` and the third on
`h/2 + nℤ`; `u = n/2` lies in neither, so only the middle term reaches `x^u`:

> `(e₃S)_u = (e₂C)_0 − (e₂C)_{h/2}`.

Both coefficients are elementary coset counts:
- `(e₂C)_0`: only sums `α+α' = h` reach position `0`, i.e. `α ∈ nℤ ∩ (0, h/2)` — `q/2 − 1` pairs,
  each contributing `−1`. So **`(e₂C)_0 = 1 − q/2`**.
- `(e₂C)_{h/2}`: sums `= h/2` give `α ∈ nℤ ∩ [0, h/4)`, i.e. `q/4` pairs at `+1`; sums `= 3h/2` give
  `α ∈ nℤ ∩ (h/2, 3h/4)`, i.e. `q/4 − 1` pairs at `−1`. So **`(e₂C)_{h/2} = 1`**.

Hence **`(e₃S)_u = −q/2`**, so `F_u = (q/4 mod 2)` and `F_{u+h/2} = 1 − F_u`, giving **`(πF)_u = 1`**.

**(4) Conclude.** `u = n/2 ∉ nℤ`, so `πF` is not in the span of the level-1 rows; `π` is `𝔽₂`-linear,
so a certificate downstairs lifts: `F ∉ Ψ(V_S)`. ∎

Verified at `h = 16, 32, 64, 128, 256` — every step asserted, plus an independent direct span test
as a cross-check (20/20).

## WHY THIS FAMILY WAS THE HARD ONE

It is exactly the residue R659–R660 kept hitting: `e₁(S)` lies in the **imaginary hyperplane**
(`S` is `i`-invariant), so the whole configuration is invisible from the origin — `ε(F) = 0` — and
no digit functional, no depth comparison and no single functional can reach it (R660 §2–3). The
certificate that works is neither: it is a **support** statement one fold coarser. The fold
collapses the coset to nothing, which is precisely what confines the rows to `nℤ` and lets the one
surviving coefficient `x^{n/2}` stick out.

## SCOPE — what this does and does not close `[M]`

This is the **Gaussian-pair slice** (`v = u + h/2`). Over the whole `coset ⊔ pair` family:

| | `h=32` | `h=64` | `h=128` |
|---|---|---|---|
| Gaussian pairs, `ε` at level 0 | 1 | 1 | 1 |
| Gaussian pairs, **support certificate** (this round) | 2 | 3 | 4 |
| non-Gaussian pairs, `ε` at level 0 | 6 | 14 | 30 |
| non-Gaussian pairs, still needing the level-1 **rank test** | **2** | **8** | **22** |

So the Gaussian pairs are **fully closed in closed form at every conductor**; the non-Gaussian pairs
are mostly killed by `ε` but a growing remainder still rests on a rank test, and the mass-26
"coset ⊔ 10-element remainder" members of the h=32 residue are untouched.

**Safety(3) is not proved, and the prize is not proved.** What is new: the first member of the
residue to fall to a *proof* valid at all conductors, and the shape of the argument that did it —
fold, confine the rows to a subgroup, and read one escaping coefficient.

## NEXT

The same three-step template applied to (a) non-Gaussian pairs (`π(e₁) ≠ 0`, so step (1) changes and
the rows are no longer confined to `nℤ` — the level-1 instance needs its own normal form), and
(b) the `coset ⊔ larger remainder` shapes. Then the classification (*every collision contains a
subgroup coset*, 0/656 exceptions measured) remains the other half of safety(3).
