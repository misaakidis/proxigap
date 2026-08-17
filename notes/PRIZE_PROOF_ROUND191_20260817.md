# THE PRIZE — ROUND 191: **Lemma 191-A (cold-side reduction) proved** — the prize's hot-temperature inequality is Poisson-equivalent to a cold one where the cube's local margin is 0.99997; the geodesic mechanism is **refuted**; and the symmetrized inequality `F(c)+F(1/c) ≤ 2F(1)` survives 10,800 dual pairs

**2026-08-17.** Continuing R190 §4's queue. One lemma proved, one mechanism killed, one new
intermediate target. Measurements: `experiments/prize_round191_coldside_20260817.py`.

## 1. Lemma 191-A (proved) — WLOG the cold side

> In the dispersion family: **(i)** `G(c)^{−1} = G(1/c)` (same eigenvectors, inverted
> eigenvalues); **(ii)** Poisson summation with `det G = 1` gives
> `F(c,t) = t^{−h/2}·F(1/c, 1/t)`; **(iii)** stability (all sublattice covolumes ≥ 1) is
> self-dual under `L ↦ L*` (the Harder–Narasimhan/Grayson–Stuhler filtration dualises —
> classical). Hence
> ### `F(c,t) ≤ F(1,t)` for all stable `c` ⟺ `F(c,t′) ≤ F(1,t′)` for all stable `c`, `t′ = 1/t`,
> and the dispersion problem needs proving **only for `t ≥ 1`**, where the local margin of
> Theorem 190-A is `1 − ψ(t) = ψ(1/t) ≥ ½`.

**What this does for the prize:** the prize's temperature `t₀ ≈ 0.217` — where 190-A's margin is
a razor-thin `2.99·10^{−5}` — dualises to `t₀′ ≈ 4.6`, where the margin is
`1 − ψ(4.6) = 0.99997`. **The hot, delicate evaluation the prize actually makes is
Poisson-equivalent to a cold one in which the cube's local defence is essentially total.** The
hard shells migrate correspondingly (the theta peak moves to the dual lattice's mid-shells), but
the trade is real: all local analysis can now be done where the curvature is order 1.

**A measured bonus (unproved):** the `λ₁`-only constraint *also* behaved self-dually — in
**10,800 stable samples, `λ₁(G(c)) ≥ 1` never once failed to give `λ₁(G(1/c)) ≥ 1`** (0
failures at `h = 4` and `8`, spreads up to 1.1). If that is a theorem for negacirculant forms, the
weak and strong forms of 189-B coincide; recorded as a conjecture-grade observation.

## 2. The geodesic mechanism — refuted

The hoped-for globalisation of 190-A was monotonicity of `φ(s) = log F(c^s)` along log-geodesics,
equivalently the correlation inequality `D(c) = E_{G(c)}[Σ_k log(c_k)·c_k·q_k] ≥ 0`. Measured:

| `h` | spread | stable `c` | monotonicity violations | `D(c) < 0` |
|---|---|---|---|---|
| 4 | 0.3 | 3000 | 0 | 0 |
| 4 | 0.7 | 3000 | **164** | **208** |
| 4 | 1.1 | 3000 | **661** | **687** |
| 8 | 0.6 | 400 | 1 | 1 |

> **`φ` is not monotone along geodesics, and the correlation inequality is false** — for deep
> stable `c` the theta *rises* along part of the path from the cube — **yet it never once ends
> above the cube** (R189: zero violations on the same ensembles). The landscape breathes below
> the ceiling. Any proof must control the endpoint, not the path — consistent with R189's
> shell-refinement failure: this problem systematically destroys its own local-to-global
> shortcuts.

## 3. Conjecture 191-B — the symmetrized inequality (new intermediate target)

> **`F(c) + F(1/c) ≤ 2·F(1)` for every `c > 0` with `∏c_k = 1` such that both `c` and `1/c` are
> stable.**

Status: **0 violations in 10,800 dual pairs** (every stable sample, since `λ₁`-duality never
failed). Why it is the right intermediate:

- it is manifestly **self-dual** — invariant under `c ↦ 1/c` composed with `t ↦ 1/t`;
- its Hessian at the cube is exactly **twice Theorem 190-A** (both terms contribute the same
  `2πtμ₂(ψ−1)‖δ‖²` — the linearisations of `c` and `1/c` are `±δ` and the second-order terms
  add), so the local case is *already proved*;
- it is weaker than 189-B (does not bound `F(c)` alone) but strictly stronger than nothing: at
  the prize's evaluation it would give `F(c,t₀) ≤ 2F(1,t₀) − F(1/c,t₀) ≤ 2F(1,t₀)` — a factor-2
  bound where 7.18 is available. **If 191-B is provable, the prize's given-field residual
  follows with room to spare** (for principal ideals; `2 < 7.18`).

The symmetric structure also suggests the proof shape the asymmetric problem lacks: the pair
`e^{−πtQ_c(x)} + e^{−πtQ_{1/c}(x)}` has `Q_c + Q_{1/c} = Σ(c_k + 1/c_k)q_k ≥ 2‖x‖²`, so each
pair's *arithmetic mean of exponents* dominates the cube's — the failure mode is only the
convexity of `exp`, and it is now a **two-point** convexity defect (bounded by the pair's spread)
rather than an unstructured one. The open step is summing the pair defects against the stability
constraint.

## 4. Where the campaign stands on the given-field half

| statement | status |
|---|---|
| dispersion reformulation (principal ideals) | **Theorem 189-A** |
| wall rigidity (`λ₁ = 1` ⟹ cube) | **Theorem 188-A** |
| local maximality at every `t`, exact constant | **Theorem 190-A** |
| WLOG `t ≥ 1` (margin ≥ ½) | **Lemma 191-A** |
| shell-wise refinement | **false** (R189) |
| geodesic monotonicity | **false** (this round) |
| symmetrized bound `F(c)+F(1/c) ≤ 2F(1)` | conjecture, 0/10,800 |
| full 189-B / deep vertices | open |
| non-principal extension | owed |

## Fences

191-A(iii) cites the classical self-duality of semistability; (i)–(ii) are two-line computations.
The `λ₁`-only self-duality is **measured only** (10,800 samples, small `h`). §2's refutation is
definitive on its ensembles; the "never ends above the cube" pairing with R189 is the same
ensembles' theta test. 191-B's Hessian claim is a direct sum of two applications of 190-A's
computation (signs `±δ` both give the same quadratic form) — checked symbolically, not yet
written as a separate verification. The factor-2 consequence assumes 191-B *and* principality.
**No bound moved. The prize is not proved.**
