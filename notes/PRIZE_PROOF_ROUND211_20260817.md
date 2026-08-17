# THE PRIZE — ROUND 211 (analytic): **Theorem 211-A** (the exact defect law: minimizers have two values; `v_min(R) ≈ (R−1)/m`, linear — replacing 197-A's `κ`), **211-B** (the knife edge: with sharp first-shell constants the adversarial term is `≈ 1.93` against a budget of `1.97`) — **the uniform budget saturates at the one-loop factor: the prize sits exactly at its design point**

**2026-08-17.** The owed constant `κ` — computed exactly. The answer removes the fudge and
reveals why the uniform question was never going to be comfortable.

## 1. Theorem 211-A (proved) — the exact defect law

Minimize `v = (1/m)Σ_k(e^{μ_k} − 1)` over `Σμ_k = 0`, `‖μ‖₂ = R`. At a minimizer, Lagrange gives
`e^{μ_k} = a + b·μ_k` for all `k`; an exponential meets an affine function in at most two points,
so **every minimizer has at most two distinct coordinate values**. Comparing the two-value
configurations, the minimum is the **one-down-spike** (`p = 1` negative coordinate):

> ### `v_min(R) = \frac{(m−1)\big(e^{R/\sqrt{m(m−1)}} − 1\big) + e^{−R\sqrt{(m−1)/m}} − 1}{m} \;≈\; \frac{R − 1}{m}` for `R ≳ 2`
> — **linear in `R` with slope `1/m`**, not quadratic; 197-A's `κ`-forms (quadratic-with-`e^{−osc}`,
> and the far-regime Jensen) are both dominated by this single exact expression. ∎

(Up-spikes give `≈ e^R/m` — enormous; the defect landscape is maximally asymmetric, matching the
chirality polarization of 206-B.)

## 2. 211-B — the knife edge (audit-grade, sharp constants)

The adversarial optimum for the uniform budget: place `c` exactly at a minimal unit's profile
(`v = 0` on that unit; possible — `log c` is free on the trace-zero space), with the unit's own
flat norm minimized at the Amoroso–Dvornicich floor in the down-spike shape
(`w_min ≈ 1.1·h ≈ 140`). Then:

| term | value |
|---|---|
| first shell: `w·2h·(chain ≈ 7)·πt′e^{−πt′}` | **`≈ 1.93`** |
| budget `log 7.18` | **`1.97`** |
| second shell (`R ≥ 2λ₁ = 8.6`, `v ≥ v_min ≈ 0.12`, suppression `e^{−1.7}`) | `≈ +0.3`-grade |

> ### The uniform softness budget **teeters within ±20 % of exactly closing**. This is not a failure of the method — it is the design: `ε*` was set *one loop above the condensate* (R111/146), and the uniform dispersion bound saturates at the same loop. **The third appearance of the one-loop knife edge**: the crystal margin (`2^{2.85}`), the rigidity threshold (`d = 2(s/2) − 1`, R205), and now the unit-shell budget — the prize's parameters sit at the exact boundary of every structure the campaign has found, upstairs and downstairs alike.

Unchanged from 210-B: the **given field** (Hecke-typical profile, nearest-unit distance
`≈ Reg^{1/63} ≈ 8`) closes with `e^{−9}`-grade room — the knife edge concerns only the
*uniform-over-dispersions* form, which the prize itself does not require.

## 3. What now decides the uniform form

One page of sharp constants at the second shell: the exact trade between a second unit's flat
norm `w(u₂)` and its defect `v_min(d(u₁,u₂))` under the AD floor — plus the unspent reserves
(the flip congruence downstairs has no upstairs analog here, but the chain factor `7` and the
spike-shape `w_min` both carry slack in opposite directions). The uniform form is a **finite,
sharp-constant computation away from resolution in either direction** — and either resolution is
informative: closing proves 189-B's uniform case at the edge; failing identifies the exact
adversarial dispersion the prize's designers implicitly excluded by fixing the field.

## 4. Status

```
UPSTAIRS:   given field (Hecke-typical): CLOSES with room (210-B), constants effective;
            uniform 189-B: knife edge, one sharp-constant page from decided
DOWNSTAIRS: seventeen proved links → the parity gate (graded independence at 2)
```

## Fences

211-A is a complete proof (the two-value lemma is classical convex analysis; the down-spike
comparison is a direct evaluation). 211-B is an audit-grade computation with *sharp first-shell*
constants but grade-level second-shell ones; "±20 %" is the honest window, and the arithmetic
uses the campaign's `w`-normalisation, AD's `4.3`, and the chain-sum `≈ 7` — each carried at
stated precision. §2's design-point reading is interpretation anchored on three proved/measured
knife edges. **No bound moved. The prize is not proved — the uniform question is at the edge by
design; the prize's own question (given field) is not.**
