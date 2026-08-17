# THE PRIZE — ROUND 193: the information-theoretic chain — **Lemma 193-A** (the Gibbs-variational bound, one line), **Lemma 193-B** (its local sign flips exactly at `t = 1`, dovetailing with the cold-side reduction), the clean sufficient condition **fails globally** (the third local-to-global shortcut destroyed), and the surviving final statement is a **softness budget with four measured orders of magnitude of slack**

**2026-08-17.** Worked directly on the candidate final statement for the given-field half, in the
requested register (elementary, information-theoretic), then backtracked hard.
Measurements: `experiments/prize_round193_gibbs_20260817.py`.

## 1. Lemma 193-A (proved) — the variational bound

The Gibbs variational principle (`log Z = max_μ [H(μ) − πt·E_μ[Q]]`, elementary information
theory) applied twice — equality at `μ_c` (the dispersed field's own Gibbs measure), inequality
when `μ_c` is tested against the cube — gives in one line:

> ### `log F(c) − log F(1) ≤ πt·E_{μ_c}[Q_1 − Q_c] = −πt·S1(c,t)`,  `S1 = Σ_k (c_k−1)·E_{μ_c}[q_k]`.

So `S1 ≥ 0` suffices for 189-B at `(c,t)`. The structure is exactly the stability-vs-alignment
fight, now in expectation form:

`S1 = Ē·m·(AM(c) − 1)` **[stability's positive term]** `+ Σ_k(c_k−1)(E[q_k] − Ē)`
**[Gibbs anti-correlation, negative — the dispersed field under-populates its stiff modes]**.

## 2. Lemma 193-B (proved) — the local sign flips at `t = 1`

Linear response with R190's covariance (`dE[q_k]/dc_l = −πt·Cov(q_k,q_l)`,
`Cov = 4μ₂²I + bJ`) gives, along `c = e^{δ}`, `Σδ = 0`:

> ### `S1 = μ₂·(1 − 2ψ(t))·‖δ‖² + O(δ³)` — **positive iff `t > 1`** (`ψ(t) < ½ ⟺ t > 1` by the functional equation `ψ(t)+ψ(1/t)=1`).

**The dovetail:** the information-theoretic chain works *only* on the cold side — and Lemma 191-A
independently says the cold side is all that is needed. Two different arguments, derived two
rounds apart, select the same half-line and meet at the self-dual point `t = 1`, `ψ = ½`.

## 3. The backtrack: the clean condition fails globally — with an exponentially collapsing deficit

`S1 ≥ 0` tested on 39,600 stable dispersions (`h = 4, 8`, spreads to 1.4, five temperatures):

| `t` | `S1 < 0` (worst ensemble) | **worst deficit `−S1`** | 189-B violations |
|---|---|---|---|
| 0.6 | **100 %** | `6.5·10^{−1}` | 0 |
| 1.0 | ~100 % | `4.5·10^{0}`→`2.6·10^{−1}` | 0 |
| 1.5 | 4–57 % | `1.0·10^{0}`→`2.2·10^{−2}` | 0 |
| 3.0 | 1–44 % | `9.6·10^{−3}` | 0 |
| **4.6** | 0.4–42 % | **`8.5·10^{−6}`** | 0 |

Three readings, all load-bearing:

- **The clean condition is false** — the third local-to-global shortcut destroyed by measurement
  (shells R189, geodesics R191, one-sided Gibbs here). The pattern is now a law of this problem:
  *every exact-looking pointwise mechanism fails while the global inequality holds.*
- **The sign structure obeys 193-B exactly**: universal failure for `t ≤ 1`, failures shrinking in
  both frequency and (dramatically) magnitude for `t > 1`.
- **The deficit collapses exponentially on the cold side** — five orders of magnitude between
  `t = 1` and `t = 4.6` — because `E[q_k] = O(e^{−πt})` once the Gibbs measure freezes onto the
  minimal shell.

## 4. The surviving final statement — a softness budget

The prize needs factor 7.18 at the dualised temperature `t′ = 4.6` (191-A), i.e. an *allowance*
`−S1 ≤ log(7.18)/πt′ = 0.136`. Measured worst deficit there: `8.5·10^{−6}` — **four orders of
magnitude inside the budget** on random ensembles. So the candidate final statement is:

> **FINAL-U-v3 (the softness budget).** At `t′ = 4.6`, for every stable dispersion `c`:
> `πt′·Σ_{x≠0}(‖x‖² − Q_c(x))_+·e^{−πt′Q_c(x)}/Z_c ≤ log 7.18`.
> Only vectors *softer than flat* contribute, each weighted `e^{−πt′}` at best — the statement is
> reverse Minkowski **weakened by an exponential weight and a factor 7.18**, and it implies the
> prize's given-field residual for principal ideals via 193-A + 191-A + 189-A.

Honest adversarial caveat: random sampling does not explore deep vertices; a single soft vector
with `‖x‖² ≈ 10⁶` and `Q_c ≈ 1` would exhaust the budget, so the budget is a *counting statement
about long soft vectors* — the alignment obstacle again, but now carrying an `e^{−πt}` weight and
`10⁴` of measured slack, the weakest quantitative form the campaign has reached.

## 5. The downstairs mirror (the Boolean-lattice reading, brief)

The entropy chain rule `H(T) = H(T⁺) + H(T⁻|T⁺)` **is** the information-theoretic form of
192-A's transfer recursion: `log(count) ≤ H(T⁺) + E[log count_{v−1}(u(T⁺))]`, with the crystal
saturating it Vandermonde-wise (R192's measured decomposition). The downstairs alignment lemma is
thus a **Shearer-type inequality** on the pair lattice — the same "budget" statement in entropy
units. One species of obstacle, two budgets: softness upstairs, alignment downstairs.

## Fences

193-A is a complete one-line proof (variational principle). 193-B is a complete second-order
computation (linear response + R190's verified Cov) — the `O(δ³)` is not controlled, so it is a
local law; its predictions match the measured sign pattern at all five temperatures. §3's tables
are box-truncated thetas, random ensembles, `h ≤ 8`; §4's budget is *measured* on those ensembles
only — adversarial/deep-vertex configurations are explicitly not covered, and the budget
statement is open. §5 is a restatement of 192-A, exact. Principality still assumed (189-A).
**No bound moved. The prize is not proved — the given-field half now rests on one exponentially
weighted counting statement with four measured orders of slack.**
