# (B★) via Newton–Girard and μ_N-Gauss sums

*2026-07-24. Script: `experiments/a1_newton_gauss_S.py`.
Parents: `a1_Ac_convolution_K.md`, `a1_pascal_decorrelation.md`. C1 [OPEN].*

---

## 1. Elementary symmetric form  [DERIV]

Fix coset rep `v`, set `ω_s = ψ(v s)` for `s∈Γ=μ_N`. Then

    B(v,j) = e_j(ω) := elementary symmetric function of `{ω_s}`,
    A_v = Σ_{j=0}^m e_j e_{m−j} = [t^m] (∏_{s∈Γ}(1 + t ω_s))².

Power sums `π_k = Σ_s ω_s^k = Σ_s ψ(k v s) = S(k v)`, where

    S(u) := Σ_{s∈μ_N} ψ(u s).

Newton–Girard (exact):

    j e_j = Σ_{k=1}^j (−1)^{k−1} e_{j−k} π_k,     e_0=1.     (N)

Checked: Newton `e_j` matches FFT-`B(v,j)` to `≲1e-12` on ★ and controls.

So the whole `(B★)` pipeline `K(j) → L_max → η → κ₄` is a **deterministic
function of the sequence `(S(v), S(2v), …, S(m v))`.**

---

## 2. Gauss-sum formula for S  [DERIV + checked]

Let `μ = (p−1)/N = n_cos` (index of `μ_N` in `F_p^*`). Characters trivial on
`μ_N` are `χ_{r N}` (`r=0,…,μ−1`). Completing the indicator of `μ_N`:

    S(a) = μ^{-1} ( −1 + Σ_{r=1}^{μ−1} χ̄_{r N}(a) G(χ_{r N}) ),     (G)

    G(χ) = Σ_{x∈F_p^*} χ(x) ψ(x),     |G(χ)|=√p  (χ nontrivial).

Checked on ★: `S_direct = S_gauss` to `1e-13`.

Consequences:

1. `S` is constant on `μ_N`-cosets (already used).
2. The `μ` values `(S_c)_{c∈F_p^*/μ_N}` are the inverse DFT of
   `(−1, G(χ_N), …, G(χ_{(μ−1)N})) / μ`.
3. **(B★) depends on only `μ−1` Gauss sums** (plus the discrete logs of the
   coset reps through `χ̄(a)`).

On ★: `μ=6` — five Gauss sums. Ultra-dense cells have small `μ`
(`p∼N·μ` with `N=n/2` fixed), so the obstruction is low-dimensional.

Crude Weil `|S|≤(1+(μ−1)√p)/μ ≈ √p` is true on all cells and **does not**
separate (B)-fails: `|S|_max/√p` is `0.70` on ★ but `0.53` on FALSE
`(24,12,193)` with larger `L`, and `0.76` on liquid `(20,10,41)` with small
`L`. The disease is Newton **accumulation** along `(π_k)`, not a single `|S|`.

---

## 3. Empirics on the driving sequence

Worst-coset `π_k = S(kv)` (real when `4|n`):

| cell | μ | L_max | π_1 | |π_1|/√p | K-profile |
|---|---|---|---|---|---|
| ★(32,8,97) | 6 | **1.93** | **−6.93** | 0.70 | ↑ to 3.31 |
| (24,12,97) | 8 | 1.33 | +5.31 | 0.54 | ↑ to 2.35 |
| (32,8,193) | 12 | 0.63 | −7.43 | 0.54 | peak↓ |
| (24,12,73) | 6 | 0.26 | −4.04 | 0.47 | ↓ |

★ pairs a **large negative** `π_1` with an `π_k`-pattern that feeds monotone
Newton growth and the alternating lock `e_j=(−1)^j|e_j|`. Same `μ=6` as
`(24,12,73)`, but there `|π_1|` is smaller and later `π_k` break the growth.

---

## 4. Reframes the proof target  [DERIV]

Worst-case Pascal `|cos|≤δ` is already **[REFUTED]**
(`a1_pascal_decorrelation.md`). Replace by:

**(B★-N)** Control the Newton orbit of `(π_1,…,π_m)` coming from (G), enough
that

    L = |Σ_j e_j e_{m−j}| / √(C p)  ≤ 1.22

on dens≥18 (★ budget), equivalently `K_eff≲2.21`.

Concrete attacks:

1. **Small-μ casework.** For `μ≤6` (includes ★), treat (G) as a finite
   character-sum identity and bound the resulting real sequence `π_k` under
   the known constraints on `{G(χ_{rN})}` (unit magnitude √p, Stickelberger /
   root-of-unity angles).
2. **Newton stability.** Show large `|π_1|` alone cannot keep `K(j)` growing
   through weight `m` unless the higher `π_k` align; quantify alignment
   probability / algebraic obstruction for cyclotomic `S(kv)`.
3. **Still available:** break the sign lock in `Σ e_j e_{m−j}` even when
   magnitudes follow `K(j)`.

Do **not** return to peel-wise `|cos(v)|` induction.

---

## 5. Status

| item | status |
|---|---|
| Newton (N) for e_j=B(v,j) | **[DERIV]+checked** |
| Gauss formula (G) for S | **[DERIV]+checked** |
| (B★) = f(μ−1 Gauss sums) | **[DERIV]** |
| \|S\|/√p alone separates fails | **[REFUTED]** |
| bound Newton orbit / small-μ | **[OPEN]** |

C1 [OPEN].
