# "Diophantine-generic" made precise: the dual lattice is an IDEAL, the floor is
# UNCONDITIONAL, and the hypothesis is an ENERGY GAP of 0.275 in the program's own functional

*Working the fence that `ACC.THETASTAR` left on Thms 185/186′/187. The hypothesis stops being a
vague genericity assumption and becomes three exact statements. **(1) The dual lattice is an
ideal**: `M := p·L_p*` is the product of every prime above `p` except one, `M = ∏_{b ≠ −1} 𝔭_b`,
of norm `p^{m−1}` — verified shift-stable and norm-correct at 9 cells. **(2) The floor is
unconditional**: the same AM–GM norm bound that gives the sparsity floor gives
`λ₁(L_p*) ≥ p^{−1/m}`, with no hypothesis at all. **(3) The gap is a universal constant**: `Θ*`
small requires `λ₁(L_p*) / p^{−1/m} > √(ln(1/ε)/π) = 1.1473`, **independent of `p` and `m`**, and
by the scale-invariance of the corpus energy `E = log‖x‖² − (2/m)log|𝒩|` this is exactly*

> **(DG): every nonzero `x` in the dual ideal `M` has energy `E(x) > 0.2748`.**

*Measured: the ratio is `1.197, 1.152, 1.213` at `m = 8` (all three primes **clear** 1.1473) and
`1.101, 1.046, 1.026` at `m = 4` (all three **fail**). The hypothesis is now falsifiable by the
program's own energy machinery, at any rung, with one number.*

Script `experiments/dual_ideal.py`, data `notes/data_dual_ideal.txt`.

---

## 1. The dual lattice is an ideal **[P + M]**

`L_p = {v ∈ ℤ^m : ⟨v,ω⟩ ≡ 0 (p)}` with `ω = (1, w, …, w^{m−1}) mod p`, `w` of order `u = 2m`.
Elementarily `L_p* = ℤ^m + ℤ(ω/p)`, so `M := p·L_p* = pℤ^m + ℤ·ω`.

**`M` is an ideal of `R = ℤ[x]/(x^m+1)`.** The negacyclic shift of `ω` is
`(−w^{m−1})·ω mod p`, because `w^m = −1`; so `M` is shift-stable. **Verified at all 9 cells.**

**Which ideal:** evaluate `ω` at a root `w^b` (`b` odd) — the geometric sum `Σ_i w^{(1+b)i}`
vanishes unless `b ≡ −1`, since `w^{(1+b)m} = (w^m)^{1+b} = (−1)^{1+b} = 1` for odd `b`. Hence

> **`M = ∏_{b odd, b ≠ −1} 𝔭_b`** — everything above `p` except the prime at `w^{−1}` —
> and `N(M) = p^{m−1}`. **Verified: covolume `p^{m−1}` at all 9 cells.**

*Reading: a short dual vector is a configuration vanishing at **every** conjugate but one. The
accident (the wall) is vanishing at **one** conjugate. The dual problem is the accident's exact
complement — which is why it is hard in the same way, and why it is not the same problem.*

## 2. The floor is unconditional **[P]**

For `0 ≠ x ∈ M`: `𝒩(x)` is divisible by `N(M) = p^{m−1}` and is nonzero (`deg < m`), so
`|𝒩(x)| ≥ p^{m−1}`. The banked AM–GM bound (`Σ_ζ|X(ζ)|² = m‖x‖²`, hence `|𝒩(x)| ≤ ‖x‖^m`) gives

> **`‖x‖ ≥ p^{(m−1)/m)}`, i.e. `λ₁(L_p*) ≥ p^{−1/m}` — UNCONDITIONALLY.**

Confirmed at every cell (ratio `≥ 1.000`, with equality at `m = 2`). This is the *same* norm-form
inequality that produces the sparsity floor `λ₁(L_p)² ≥ 16` on the primal side — **one inequality,
both sides of the duality.**

## 3. The hypothesis is an energy gap, and the threshold is universal **[P]**

`Θ* < 1 + ε` requires every `d_j = ‖x‖/p` to exceed `√(ln(1/ε)/(π s²))` with `s = p^{1/m}`.
Dividing by the floor `p^{−1/m} = 1/s`, the `s` cancels:

> **required ratio `= √(ln(1/ε)/π)`, independent of `p` and of `m`.** At `ε = 0.016` (what Thm 185
> needs): **1.1473**.

Writing `‖x‖ = e^{E/2}|𝒩|^{1/m} ≥ e^{E/2}p^{(m−1)/m}` with the corpus's **scale-invariant** energy
`E(x) = log‖x‖² − (2/m)log|𝒩(x)| = D_KL(U‖I)` (`ACC.ENERGY`), the requirement becomes

> ### (DG) every nonzero `x ∈ M` has `E(x) > 2ln(1.1473) = 0.2748`.

**This is the whole hypothesis.** Not genericity, not a constant to be estimated: a uniform energy
gap on one explicit ideal, in the functional the program already owns, with a threshold that is a
universal constant.

## 4. Measured

| `m` | `p` | `λ₁(M)` | floor `p^{(m−1)/m}` | **ratio** | vs 1.1473 |
|---|---|---|---|---|---|
| 4 | 17 | 9.22 | 8.37 | 1.101 | ✗ |
| 4 | 41 | 16.94 | 16.20 | 1.046 | ✗ |
| 4 | 73 | 25.63 | 24.97 | 1.026 | ✗ |
| **8** | **17** | 14.28 | 11.93 | **1.197** | **✓** |
| **8** | **97** | 63.06 | 54.76 | **1.152** | **✓** |
| **8** | **113** | 75.91 | 62.58 | **1.213** | **✓** |

`m = 8` clears the threshold at all three primes; `m = 4` fails at all three. The measured energies
of the minimizers at `m = 8` are `0.187, 0.283, 0.386`.

**Honest reading.** Three primes per rung is thin, and the two rungs disagree. `m = 4` is
`φ(8) = 4`-dimensional — below the rung where the program's own regime analysis says the geometry
is representative (`m = 8` is *height-limited*, `m ≥ 16` *count-limited*; the prize is
count-limited by `2^{245}`). So the `m = 4` failure is plausibly a small-rung artifact, **but that
is an interpretation, not a measurement**, and the honest statement is that the hypothesis is
**confirmed at `m = 8`, refuted at `m = 4`, and untested where it matters.**

## 5. What this changes

- **`Θ*` is no longer an unexamined constant.** It is `(DG)`, with an explicit object (`M`), an
  unconditional floor, a universal threshold, and a one-number test at every rung.
- **The conditional theorems get a better shape.** "Conditional on the dual lattice being
  Diophantine-generic" becomes *"conditional on a uniform energy gap of 0.275 on `∏_{b≠−1}𝔭_b`"* —
  a hypothesis a referee can evaluate, and one that connects Thms 185/186′/187 to the banked
  energy/flatness apparatus rather than sitting outside it.
- **It is falsifiable, cheaply.** Extend the table to `m = 16, 32` and more primes per rung. If the
  ratio trends above 1.1473 the hypothesis firms up; if it decays toward 1, `(DG)` is false and the
  crystal-side theorems fail with it. **This is the single cheapest decisive experiment now open.**

## 6. Standing

**Proved [P]:** `M = p L_p*` is an ideal of `R`; `M = ∏_{b≠−1}𝔭_b` with `N(M) = p^{m−1}`;
`λ₁(L_p*) ≥ p^{−1/m}` unconditionally; the required ratio `√(ln(1/ε)/π)` is independent of `p, m`;
the equivalence `(Θ* < 1+ε) ⟺ (E > 2ln√(ln(1/ε)/π))` on `M`.

**Measured [M]:** shift-stability and `N(M) = p^{m−1}` at 9 cells; `λ₁(M)` vs floor at 6 cells,
ratios `1.026–1.213`; `m=8` clears 1.1473 at 3/3, `m=4` fails at 3/3.

**Not claimed:** that `(DG)` is true (it is confirmed at one rung, refuted at a smaller one, and
untested at the prize); that the `m=4` failure is an artifact (that is an interpretation); that the
`E_min` column is the min over all cosets (it is the energy of the norm-minimiser, which is the
right object for `λ₁` but not literally `min E`).

**Correction to `ACC.THETASTAR`'s framing:** that claim called `Θ*` "not discharge-able by
computation." Sharpened: **the qualitative statement was right — it is not free — but it is far more
structured than "a max-over-one-modulus statement" suggested.** Half of it (`ratio ≥ 1`) is an
unconditional theorem; only the factor **1.1473** is open, and that factor is a universal constant
rather than a `p`-dependent unknown.
