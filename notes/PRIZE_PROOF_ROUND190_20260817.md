# THE PRIZE — ROUND 190: **Theorem 190-A proved** — the cube is a strict local maximum of the dispersion problem at every temperature, **and the margin is exactly the modular anomaly**: `φ″ = 2πtμ₂‖δ‖²(ψ(t)−1)` with `ψ(t)+ψ(1/t) = 1`

**2026-08-17.** Asked to solve the convex program. The **local** half is now a theorem, with an
exact constant; the global half is organised but open. Verification:
`experiments/prize_round190_localdispersion_20260817.py` (all identities to `10^{−15}`–`10^{−4}`).

## 1. The convex program (structure, from R189 §5.3)

Variables `c ∈ ℝ_{>0}^m`, `m = h/2`. Objective `F(c) = Σ_{x∈ℤ^h} e^{−πt Q_c(x)}`,
`Q_c(x) = Σ_k c_k q_k(x)`, with `q_k(x) = (2/h)|x̂(k)|² ≥ 0` and **`Σ_k q_k(x) = ‖x‖²`**
(Parseval over the odd characters). Constraints:

- **stability**: `Q_c(x) ≥ 1` for all `x ≠ 0` — half-spaces in `c`;
- **covolume**: `∏c_k ≥ 1` — a *convex* set (superlevel set of a log-concave function; midpoint:
  `∏((c+c')/2) ≥ √(∏c·∏c') ≥ 1`), and the relaxation from `= 1` is exact since `F` is
  coordinatewise decreasing.

`F` is a sum of `e^{linear(c)}` — **log-convex in `c`** — over a **convex** feasible set `S`. So
the maximum is at extreme points. Two exact facts about the extreme-point landscape:

- The norm-1 vectors `±e_j` all give the *same* constraint `AM(c) ≥ 1` (their `q`-profile is flat:
  `q_k(e_j) = 2/h ∀k`). **`{AM = 1} ∩ {GM = 1} = {cube}`** — 188-A as an AM–GM pinch: the cube is
  the unique extreme point pinned by norm-1 vectors alone.
- Any other vertex has an active `x` with `w = ‖x‖² ≥ 2`, forcing the `q(x)/w`-weighted mean of
  `c` to equal `1/w ≤ ½` — deep vertices are strongly unbalanced, and weighted-AM–GM gives the
  quantitative anti-alignment `Σ_k q_k(x)·log c_k ≤ −w·log w`.

## 2. Theorem 190-A (local dispersion) — proved

> **For every `t > 0` and every direction `δ ≠ 0` with `Σδ_k = 0`, the path `c(σ) = e^{σδ}`
> (which stays on `∏c = 1` and stays stable, since `AM ≥ GM = 1` holds automatically) satisfies
> `φ′(0) = 0` and**
> ### `φ″(0) = 2πt·μ₂(t)·‖δ‖²·(ψ(t) − 1) < 0`,  `ψ(t) := 2πt·μ₂(t)`,
> **where `μ₂(t)` is the second moment of the one-dimensional discrete Gaussian. The cube is a
> strict local maximum of `Θ` along every dispersion direction, at every temperature.**

**Proof.**
1. *(Wick at the cube.)* Under the cube Gibbs measure the coordinates `x_j` are iid symmetric
   discrete Gaussians. With `μ₂ = E[x²]`, `μ₄ = E[x⁴]` and
   `E[x_a x_b x_c x_d] = μ₂²(δ_{ab}δ_{cd}+δ_{ac}δ_{bd}+δ_{ad}δ_{bc}) + (μ₄−3μ₂²)δ_{abcd}`, the
   character sums give (all cross-frequency terms vanish because sum- and difference-frequencies
   are even and nonzero):
   `E[q_k] = 2μ₂`,  `Cov(q_k,q_l) = 4μ₂²·δ_{kl} + 4(μ₄−3μ₂²)/h`.
   *(Verified: `E` exact, `Cov` deviation `≤ 10^{−15}` at `h = 4, 8`.)*
2. *(The Hessian.)* `φ(σ) = log F(e^{σδ})`; `φ′ = −πt·E_G[Σδ_k c_k q_k]`, which vanishes at
   `σ = 0` by symmetry of `E[q_k]`. On the trace-zero hyperplane the `J`-part of `Cov` dies, so
   `Var(Σδ_kq_k) = 4μ₂²‖δ‖²`, and
   `φ″(0) = π²t²·4μ₂²‖δ‖² − πt·2μ₂‖δ‖² = 2πtμ₂‖δ‖²(2πtμ₂ − 1)`.
   *(Verified by finite differences: ratios `0.9982–1.0000` across `h = 4, 8`, `t = 0.6, 1`.)*
3. *(The modular anomaly closes it.)* Jacobi `θ(t) = t^{−1/2}θ(1/t)` differentiates, via
   `ψ(t) = −2t·(log θ)′(t)`, to the functional equation
   ### `ψ(t) + ψ(1/t) = 1`.
   Since `μ₂ > 0` gives `ψ > 0` everywhere, `ψ(t) = 1 − ψ(1/t) < 1` **strictly for every
   `t > 0`**. Hence `φ″(0) < 0`. ∎
   *(Verified to `10^{−9}` at four temperatures; `ψ(1) = ½` exactly — `μ₂(1) = 1/4π` — the
   self-dual point.)*

**What the constant means.** The condition `ψ < 1` says *the discrete Gaussian is strictly
sub-continuum* — the continuum Gaussian has `2πt·E[x²] = 1` exactly, and the whole second-order
inequality is the gap between `ℤ` and `ℝ`. **The Kramers–Wannier self-duality of the cube
(R189) supplies the sign of its own Hessian**: the margin at temperature `t` is precisely the
anomaly `ψ(1/t)` at the dual temperature.

## 3. The margin at the prize's temperature — thin, and honestly so

At the prize's `t₀ ≈ 0.217`: margin `1 − ψ(t₀) = ψ(1/t₀) ≈ 2.99·10^{−5}`. The local theorem
holds at **every** `t`, but the hot side is nearly degenerate — the second-order defence of the
cube is exponentially thin exactly where the prize evaluates it. This quantifies, in one number,
why the residual binds at the theta peak (`‖r‖² ≈ 92`, R111-era) and why RSD at the prize's
temperature is delicate: the inequality survives there on `3·10^{−5}` of local curvature plus
whatever the global geometry adds.

## 4. What remains for full 189-B, stated exactly

The convex program reduces it to: **`F(vertex) ≤ F(cube)` for every deep vertex of `S`** (active
vectors of norm² `w ≥ 2`, weighted mean `1/w`, anti-alignment `Σq_k log c_k ≤ −w log w`). R189's
negative (cumulative counts fail) rules out shell-wise comparison; 190-A rules the neighbourhood
of the cube; the open content is the *middle* of the landscape. Candidate tools, in order: the
`c^s` interpolation with 190-A as the endpoint derivative; the self-duality `c ↦ 1/c` pairing
vertices with anti-vertices; and the anti-alignment inequality as a per-vertex upper bound on the
hot terms.

## Fences

§1 is exact convex analysis (the AM–GM convexity of `{∏c ≥ 1}` and the exactness of the
relaxation are two-line proofs). §2 is a complete proof; its two computational steps (Wick, the
Hessian) are verified numerically to the stated precision, and the functional equation is
classical (Jacobi). The theorem is **local** — it bounds nothing at finite distance from the
cube — and lives on the *dispersion family* (negacirculant forms = principal-ideal twists, 189-A);
the non-principal extension is still owed. §3's `t₀` uses the campaign's `q = 0.5052`
correspondence. §4 is a programme. **The dispersion problem 189-B is not proved; the prize is not
proved — but its local half is now a theorem whose constant is the modular anomaly.**
