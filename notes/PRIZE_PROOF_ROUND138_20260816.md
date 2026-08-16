# THE PRIZE — ROUND 138: the residual is a *frozen* Random Energy Model; the Hecke–Fourier expansion of the residual; the LP is a truncated moment problem with an empirical (4/3)^n law

**2026-08-16.** The Derrida/GREM, quantum-mechanics, Riemann/Ramanujan and Pascal pointers, worked
end-to-end. One exact computation (the REM phase diagram of the theta), one exact structural
identification (the LP cone = truncated Hausdorff moments), one exact expansion (theta as a
Fourier series on the Arakelov class group), one Ramanujan-style constant identification, and one
checked dead end.

> **A. THE PHASE DIAGRAM (exact; shell counts = coefficients of `θ₃(x)^{128}`, big-integer).**
> The residual `ρ_σ(𝔭∖0) = Σ_m N_m q^m` is a partition function at inverse temperature
> `β = ln(1/q) = 0.6828`. Over the disorder (random index-`p` sublattices), `μ_m = N_m^{ℤ^{128}}/p`:
>
> | quantity | value |
> |---|---|
> | **entropy edge** `m*` (first `μ_m ≥ 1`) = typical `λ₁²` of a random index-`p` lattice | **126** (GH formula gives ≈ 124) |
> | **annealed saddle** `m_ann = argmax μ_m q^m` | **92** (`μ_{92} = 2^{−28.3}` — typically empty) |
> | arithmetic reach: certificate / Jensen / units+Cl | 16 / 28.2 / 31 |
> | `E[Z]` (annealed; **corpus heuristic reproduced exactly**) | `2^{−114.07}` |
> | frozen-tail part of `E[Z]` (shells `m < m*`) | `2^{−114.08}` — i.e. **all of it** |
> | typical `Z` (occupied shells only) | `2^{−121.39}` |
> | RSD-conditional bound (R132) | `2^{−7.59}` |
> | needed | `2^{+2.64}` |
>
> ### `m_ann = 92 < m* = 126`: **the model is frozen.**
> The annealed average is carried entirely by shells that are typically empty; the
> annealed–quenched gap is 7.3 bits; and the corpus's `E[ρ²] ≤ 2^{36}` against `E[ρ]² = 2^{−228}`
> is **condensation, not looseness** — in a frozen REM the moments are dominated by rare
> single-vector events, and no moment method can cross from density to pointwise.
>
> **Consequences.** (i) The corpus's density-of-bad-primes bounds *are* Derrida's truncated first
> moment — provably the right disorder-average tool in the frozen phase; their limitation is the
> phase, not the execution. (ii) The arithmetic tools (16 / 28 / 31) cover only a quarter of the
> typically-empty zone `[1, 126]`; the saddle 92 sits in the uncovered three quarters — a sharp
> statement of the terrain. (iii) In GREM terms the fold hierarchy is a tree whose deeper levels
> have `q_d = 2^{−1/ν(d)} → 1` (R130): **only level `d = 2` freezes** — the GREM reading of "`d=2`
> is the only ternary level".

---

## 1. The Hecke–Fourier expansion (the Riemann pointer, made exact)

`ρ_σ(·)` is a function on the compact abelian group `Pic⁰(O_K)` (R137 §2), so it has an exact
Fourier expansion over `characters of Cl` × `torus modes`:

> ### `ρ_σ(𝔭) = Σ_{χ ∈ Ĉl} Σ_{ν} c_{χ,ν}(σ) · χ([𝔭]) e^{i⟨ν, u(𝔭)⟩}`,
> `u(𝔭)` = the log-unit holonomy of `𝔭`; the `c` are class-theta transforms (Hecke's theta–L
> correspondence: at fixed `σ` they are finite Fourier coefficients of the class thetas).

Two decay facts, one per direction:

- **Torus modes decay exponentially**: the twisted theta `Σ exp(−πΣ_j e^{2u_j}|z_j|²/σ²)` is
  analytic in the strip `|Im u_j| < π/4` (beyond it the twisted Gaussian loses positivity), so
  `|c_ν| ≲ e^{−(π/4)‖ν‖₁}`. Summable per mode — but the 63-dimensional mode sum still carries
  `ℓ¹`-mass `≈ (1+2/(e^{π/4}−1))^{63} ≈ 2^{90}`.
- **Class characters do not decay**: `2^{63.18}` coefficients of comparable size.

So the expansion is consistent with the needed mean-to-max ratio (`2^{117} ≤ 2^{90+63}`) but needs
joint square-root-type cancellation. The variance over `Pic⁰` is a Rankin–Selberg-type integral;
with the corpus's second moment `2^{36}`, Chebyshev gives density statements 15+ bits short of
pointwise even assuming full square-root cancellation. **Identity worth keeping: the residual is a
character sum over the class group with theta-weights — "Pólya–Vinogradov for `Ĉl` at one prime"
is its exact analytic-number-theory name, and §A explains why its moments cannot resolve it.**

## 2. The Pascal pointer: the R135 cone is a truncated Hausdorff moment problem

The limit-LP constraints `L_u(f) = Σ_m (−1)^m C(n−u,m) f(u+m) ≥ 0` are the first `d` **Hausdorff
moment conditions**: a sequence with *all* alternating differences nonnegative is exactly a moment
sequence `f(a) = ∫₀¹ x^a dμ(x)`, `μ ≥ 0` (completely monotone). The truncation `f(a ≥ d) = 0` is
incompatible with any nonzero `μ` — **the LP prices precisely the breakdown of the moment
representation at the code's distance**, and the geometric interior point `f(a) = z^{a−T}` is the
single-atom measure `δ_z`.

**The Ramanujan identification.** The exact LP values give slopes of `log₂(LP) − T` per unit `n`:

| `n` interval | 16→24 | 24→32 | 32→48 | 48→64 |
|---|---|---|---|---|
| slope | 0.2838 | 0.3382 | 0.3823 | **0.4145** |

against `log₂(4/3) = 0.41504` — a four-decimal match at the largest size:

> ### `LP(t=3) ≍ 2^T · (4/3)^{n−c}` (empirical; `c ≈ 18`), giving `2^{223.8}` at the prize.

The constant `4/3` should fall out of the dual extremal-polynomial problem (a degree-`<d`
Chebyshev-type problem on the truncated moment cone) — open, and now a well-posed classical
question. This joins `e^γ` (R137: the width of the archimedean window) in the collection of
constants the problem keeps producing.

## 3. The quantum-mechanics line

`ρ_σ(𝔭)` is the **heat trace** of the flat torus `ℝ^{128}/𝔭` at one fixed time (Poisson: the
eigenvalue side is the dual lattice). The residual is a *one-time* heat-trace comparison with the
cubic torus — "can you hear that the ideal is generic?" — and the RSD conjecture is exactly the
statement that among *stable* flat tori of unit volume, the cubic torus is the hottest at every
time. Kac's question, in the category the prize needs it.

## 4. Elements within and across their sets — closed cleanly

Within one orbit: R137's circulant frame (Gram spectrum = modulus profile). Across two short
vectors `β, β′`: AM–GM + Cauchy–Schwarz on the joint moduli gives
`√(m m′) ≥ (|N(β)N(β′)|)^{1/128} ≥ p^{1/64}` — **the pair inequality collapses to the single-vector
certificate** (equality needs joint flatness *and* proportional profiles, both forbidden by R137
§B). No new bound lives at the pair level; the first genuinely new information is the full orbit
(64 moduli) — consistent with the spectral-measure LP direction (R137 §3) being the right "across"
formulation. *(A first pass produced a fake `λ₁² ≥ 251` from an exponent slip — caught because it
contradicted the certificate; recorded per the session's correction discipline.)*

## 5. Fences

§A: shell counts are exact integers (`θ₃^{128}` by repeated squaring, degree 300); `m* = 126`,
`m_ann = 92`, and `E[Z] = 2^{−114.07}` reproduce R112/R111 independently — the strongest
cross-check the heuristic has had; "typical Z" uses the convention `Σ_{m≥m*} μ_m q^m` (occupied
shells), one of several reasonable definitions; the script's printed GH line (31.2) used a wrong
constant — the correct GH `(n/2πe)·p^{1/64}·(πn)^{1/n} ≈ 124` agrees with `m*` and is what the
note reports. The frozen-phase *conclusions* (density = truncated first moment; moments cannot
reach pointwise) are structural readings, standard in REM theory, not new theorems. §1: the strip
`|Im u| < π/4` and the resulting decay are derived but not numerically tested; the `2^{90}` mode
mass is a triangle-inequality accounting; the variance-route arithmetic uses the corpus's `2^{36}`
at face value. §2: the Hausdorff identification is exact textbook; the `(4/3)^n` law is an
empirical fit to five exact values with a monotone-increasing slope — the identification with
`log₂(4/3)` rests on the last interval; deriving it is open. §4's collapse is a two-line proof.
**No bound on the prize is improved. The prize is not proved.**
