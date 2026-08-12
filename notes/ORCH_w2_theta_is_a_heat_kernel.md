# W2 run: Θ* is a heat kernel, Poisson checks the framework, and the (DG) threshold
# was a maximum where the object is a sum — the crossover moves from m = 8 to m = 32

*W2 was: "Brownian motion on the wall" — `Θ*` is a Gaussian lattice sum, so import
heat-kernel technology in place of Cartwright–Field, which fell 504 bits short. **The
heat-kernel view did not supply a new bound. It supplied a correction to the banked
criterion**, and the correction flips 8 of 12 measured cells.*

Script `experiments/w2_theta_heat_kernel.py`, data `notes/data_w2_theta.txt`.

---

## 1. Poisson summation, and the framework survives a hard check **[P + M]**

`Θ*` is the heat kernel on a torus at fixed time, so it obeys an exact functional equation.
With `L = L_p` (covolume `p`), `L* = L_p*` (covolume `1/p`), `s = p^{1/m}`, and `s^m = p`:

> **`Θ* = Σ_{y∈L*} e^{−πs²‖y‖²} = (s^{−m}/covol(L*))·Σ_{v∈L} e^{−π‖v‖²/s²} = Σ_{v∈L_p} e^{−π‖v‖²/s²}`**

— **the dual-side and primal-side theta series are literally the same number.** Computed
independently on both sides:

| `m` | `p` | `Θ*` dual | `Θ*` primal | agree |
|---|---|---|---|---|
| 4 | 17 | 1.303964 | 1.303964 | ✓ |
| 4 | 41 | 1.341263 | 1.341263 | ✓ |
| 4 | 73 | 1.360498 | 1.360498 | ✓ |
| 4 | 97 | 1.289163 | 1.289163 | ✓ |

**Agreement to six decimals, 4/4.** This is the first end-to-end check of the `Θ*`
framework, and it passes — the dual-ideal formulation and the primal sparsity formulation
are one object. *(It also independently confirms the banked `m = 4` failure: `Θ*−1 ≈
0.29–0.36` against `ε = 0.016`.)*

## 2. The correction: the banked threshold is a MAX, the object is a SUM **[P]**

`ORCH_the_diophantine_generic.md` §3 states, correctly, that `Θ* < 1+ε` **requires** every
`d_j` to exceed `√(ln(1/ε)/π) = 1.1473`. That is a **per-vector, necessary** condition. But
`Θ*−1` is the **sum** over all nonzero lattice points, and `M` is a **shift-stable ideal**
(banked, verified at 9 cells), so every `x ∈ M` carries an orbit `{±ζ^i x}` of **≥ 2m
vectors of equal norm**. Hence

> **`Θ*−1 ≥ 2m·e^{−π·ratio²}`, and the SUFFICIENT threshold is `√(ln(2m/ε)/π)`, not
> `√(ln(1/ε)/π)`.**

In heat-kernel language: the kissing number is the **multiplicity of the first excited
state**, and the max-vs-sum gap is exactly `log(multiplicity)`.

## 3. Re-verdicting the banked cells — 8 of 12 flip

| `m` | `ratio` | banked verdict | sum threshold | `2m·e^{−πr²}` vs `ε` | **corrected** |
|---|---|---|---|---|---|
| 4 | 1.101 / 1.149 | fails / **CLEARS** | 1.4065 | 1.8e-1 / 1.3e-1 > ε | **FAILS** |
| 8 | 1.152 – 1.200 | **CLEARS** 3/3 | 1.4828 | 1.7e-1 – 2.5e-1 > ε | **FAILS** |
| 16 | 1.197 – 1.377 | **CLEARS** 3/3 | 1.5555 | 8.3e-2 – 3.5e-1 > ε | **FAILS** |
| 32 | 1.715 – 1.762 | CLEARS | 1.6248 | 3.7e-3 – 6.2e-3 < ε | **CLEARS** |
| 64 | 2.263 – 2.468 | CLEARS | 1.6914 | 6.3e-7 – 1.3e-5 < ε | **CLEARS** |

> **The (DG) crossover moves from `m = 8` to `m = 32`.** The banked escalation's headline —
> *"m = 4 fails 3/3, m = 8 clears 3/3"*, and "27/27 cells clear" from `m = 8` up — is
> **correct against the per-vector threshold and wrong against the sufficient one.** Eight of
> the twelve spot-checked cells flip. At `m ≤ 16` the first orbit alone already puts `Θ*−1`
> above `ε`, and the direct computation in §1 confirms it at `m = 4`.

## 4. The prize rung — (DG) survives, for a reason the correction makes clearer

| `m` | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| mean ratio | 1.125 | 1.183 | 1.302 | 1.738 | 2.365 |
| `ratio/√m` | 0.563 | 0.418 | 0.326 | **0.307** | **0.296** |

`ratio/√m` is **not** constant at small `m`, so the `√m` law is asymptotic and the fit must
use the large-`m` tail (`m ≥ 32`), giving `c = 0.3015` and **`ratio(128) ≈ 3.41`** against a
sufficient threshold of **1.7554** — **margin 1.94×**.

> **The ratio grows like `√m`; the corrected threshold grows only like `√(ln m)`. So the
> margin grows like `√(m/ln m)` and (DG) survives the correction at the prize** — but it
> survives *asymptotically*, not from `m = 8`. The banked "margin widens like `√m`" is the
> right law; what was wrong was the baseline it was measured against.

## 5. What W2 did **not** deliver

**The heat-kernel route did not replace Cartwright–Field with a working bound.** Poisson
summation is exact but *self-referential* here — it maps the dual criterion to the primal
one, and the corpus already banks both ("one inequality, both sides of the duality"). No
log-Sobolev / Li–Yau / parabolic-Harnack input was needed or used, and none of them bounds
`λ₁` of a *specific* ideal from below, which is what (DG) actually requires. **W2's premise
— that heat-kernel technology re-techniques the 504-bit shortfall — is not borne out.**
What the heat-kernel *view* bought was the max-vs-sum correction, which is a real defect in
the banked criterion, found by taking the object (a sum) seriously instead of its per-vector
proxy.

## 6. Standing

**Proved [P]:** the Poisson identity `Θ*_dual = Θ*_primal`; the orbit lower bound
`Θ*−1 ≥ 2m e^{−π ratio²}` from shift-stability; the sufficient threshold `√(ln(2m/ε)/π)`.

**Measured [M]:** Poisson agreement to 6 dp, 4/4 cells; `Θ*−1 = 0.29–0.36` at `m = 4`;
the 12-cell re-verdict; `ratio/√m` = 0.307, 0.296 at `m = 32, 64`; prize margin 1.94×.

**CORRECTED — banked:** `ORCH_the_dg_scaling_law.md`'s "27/27 cells clear" and the `m = 8`
crossover. Against the sufficient (sum) threshold the crossover is `m = 32`. The *statement*
in `ORCH_the_diophantine_generic.md` §3 was already correctly hedged as "requires"; what was
wrong is the use of that necessary condition as if it were sufficient.

**NEGATIVE — W2's own premise:** heat-kernel technology did not supply a new lower bound on
`λ₁`, and the 504-bit Cartwright–Field shortfall is untouched.

**Fences.** The `√m` fit rests on two points (`m = 32, 64`); the prize value 3.41 is an
extrapolation. `2m` is a *lower* bound on the kissing number, so the sufficient threshold is
itself conservative — the true `Θ*` could be larger still (more orbits), never smaller.
(DG) remains a hypothesis; nothing here proves it at any `m`.
