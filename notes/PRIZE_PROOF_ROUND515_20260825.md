# PRIZE ROUND 515 — the step theorem for all `(a, u)`: one stack, one determinant, one budget — freedom is paid by slack at rate two

**2026-08-25. Analytical only.** The per-step elimination, written once for every rung and every
stratum, with Lucas as the gate and Bellman as the assembly. After this round the telescope has no
case analysis left — only one theorem applied per fold.

---

## 1. The step theorem `[P — each part as marked]`

Fix a live pencil, a stratum `(a, u)` with `u ≡ a (mod 2)` (the parity law, B83), `U` pair-free,
channels `(A_U, B_U)` of degrees `(⌈u/2⌉, ⌈u/2⌉−[u\text{ even}])`.

**(i) Rank — two lines, all truncations.** The `a−1` conditions are the truncated band stack of
`(A_U, B_U)`. A row dependency is a pair `(p, q)` of bounded degrees with `pB_U + qA_U = 0`;
coprimality (`\mathrm{Res} = ±∏(u_i+u_j) ≠ 0` — the pair-free theorem) forces `A_U \mid p` with
`\deg p < \deg A_U`, so `p = q = 0`: **full row rank `a−1`, at every truncation.** *(At `u = 0`
the `B`-rows are identically zero — stuffing — and the stack is the `A`-rows alone: the
cell-closed descent `a ↦ a/2`.)*

**(ii) The free dimension.** The stack touches `L = (a−1) + F` window slots with

> ### `F = \max\big(0,\ \tfrac{u−a}{2}\big)` — integral by the parity law, and verified against every computed case: `(2,2), (3,1), (3,3), (4,0), (4,2), (4,4) → F = 0`; `(3,5), (4,6) → F = 1`.

**(iii) Pinned (`F = 0`, carry ≤ rung).** Full rank on exactly the touched slots: **the window is
zero — the gap descends intact**, and the certificate is the next coefficient of the gapped
half-length locator: *the same problem one level down.* The ladder step; absorption automatic
(degenerate appending, B114).

**(iv) Free (`F > 0`, carry > rung).** The window is an `F`-dimensional space; the certificate is
an affine functional on it; its value set is an **affine image of `F` level-down window
coordinates**. Substituting `u = a + 2F` into the slack law `σ′ = σ/2 − u`:

> ### `σ′ = σ/2 − a − 2F` — **freedom is paid by slack at rate two.** The total freedom along any telescope is at most `σ_0/2`: the value function has a finite, explicit dimension budget.

**(v) The Lucas gate.** Which rows are stuffing, which pencils are live, and the delays are one
object: the binomial-transform parity pattern (`β_{\text{cell}} = \binom{m−1}d`,
`β_{\text{sign}} = \binom{m−2}{d−1}`, the Pascal column). On every computed rung the live pencils
have the odd-`d` elimination — the even-`d` variant (R508's) occurs only off the live set; the
general gate is Kummer bookkeeping on the gap's `a−1` consecutive binomials. `[computed pattern;
the general bookkeeping mechanical]`

**(vi) The Bellman assembly.** Define `Φ(σ, a)` = the value structure at slack `σ`, rung `a`:

> ### `Φ(σ, a) = ⋃_{u ≡ a (2)} \mathrm{affine}_{F(u,a)}\Big[\,Φ\big(\tfrac σ2 − u,\ \tfrac{a+u}2\big)\Big]`, `Φ(0, ·) = \text{torsor}`, `Φ(<0, ·) = ∅`

— one recursion; the census is its evaluation; **building and verifying are its two evaluation
orders**, agreeing at every rung by uniqueness (B102). Nothing else exists in the telescope.

## 2. What was "ugly", seen from the horizon

Every residual of the last thirty rounds is a clause of §1, named:

| the residual | its clause |
|---|---|
| per-pencil parities, kills, delays | the Lucas gate (v) — one parity matrix, not case analysis |
| the leak / boundary dust | `F > 0` strata — freedom bought at slack-rate two, landing corner-sized (iv) + the slack law |
| the `u = 6` emptiness at rung 4 | overshoot `σ′ < 0` — the slack law's prediction, not a kill |
| the collision/abundance saga | the fibres of (iii)'s pinned maps and (iv)'s affine images — grain and the stack's kernel, i.e. the resultant again |
| R508's falsification | the even-`d` elimination, which the gate keeps off the live set |

From the horizon the chain is: **gap ⟶ stack ⟶ pin-or-pay ⟶ corner** — the four words of the
proof. The determinant that powers every arrow is the same one (`∏(u_i+u_j) ≠ 0`), and the budget
that ends every path is the same one (`σ/2` per fold, freedom at rate two).

## 3. What remains — assembly only

1. **The Lucas gate, general** (v): the Kummer bookkeeping for the live set at every `(m, a)` —
   mechanical, one appendix.
2. **The Bellman evaluation** (vi): compose the affine images along numerals to the corners — the
   census formula and the ladder arithmetic; the answer point `δ^* = 1 − ρ − a^*/n` reads off it.
3. Write-outs (general words in the banded category ride the same stack; rates = readout depth;
   the list side = more windows; (★); Lean; paper).

## Fences

§1(i)–(iv) are proved as stated ((i) is two lines; (ii) verified against all computed cases;
(iii) is B114's argument in general form; (iv) is arithmetic on the slack law). §1(v) is proved
at the computed rungs and mechanical in general — it is the one clause still resting on
bookkeeping. §1(vi) is the assembly frame, its uniqueness proved (B102), its evaluation the
remaining work. **The prize is not proved.**
