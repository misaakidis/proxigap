# Automata formulas — definitions and census empirics

*2026-07-24. Implements `c1_automata_lens.md` (A1)–(A4). Script:
`experiments/c1_automata_formulas.py`. C1 [OPEN].*

---

## 1. Transfer / WFA  [DERIV]

Alphabet = roots `a ∈ Γ` (`Γ = μ_n` full plane, or `μ_{n/2}` for axis
even-`n`). Phase `ω_a = ψ(u a + v a²)`. State = coefficient vector
`e ∈ ℂ^{m+1}`:

    e'_j = e_j + ω_a e_{j−1}     (e_{−1}:=0)

= left action of the bidiagonal transfer

    T(ω)_{j,j} = 1,   T(ω)_{j,j−1} = ω.

After reading `Γ`, `e_j = B(u,v;j) = [t^j] ∏_a (1 + t ω_a)`.

| dual object | formula |
|---|---|
| plane dual | `A(u,v) = B(u,v; m)` |
| axis even-`n` | `A(0,v) = Σ_j B(v,j) B(v,m−j)` on `Γ=μ_{n/2}` (`A=B∗B`) |
| fibre `G` | DP automaton, state `(j,s₁,s₂)∈{0..m}×F_p²`, cost `O(n m p²)` |

---

## 2. Coherence statistics  [DEF]

    Coh₁(u,v)  = |π₁|/|Γ| = |Σ_a ω_a| / |Γ|
    Coh_T(u,v) = ‖∏_a T(ω_a)‖_{op} / ‖∏_a T(1)‖_{op}
    Coh_K(u,v) = max_j |B(j)| / √C(|Γ|,j)
    Coh★(v)    = |A(0,v)| / Σ_j √(c_j c_{m−j})  ≡ L / L_∅   (identity)

`Coh★` is not an independent predictor — it is Cauchy sharpness of the
convolution. Useful independent signals: **Coh_T**, **Coh_K**, **Coh₁**.

Newton cycle DFA: on axis, `π_k = Σ_{s∈μ_N} ψ(k v s)` is a walk on
`C_μ` with `μ=(p−1)/N`. State = coset of `k v` in `F_p^*/μ_N`.

---

## 3. Empirics (key cells)

| cell | class | N̄/pois | plane max L | (u,v) | plane Coh_K | axis L | axis Coh_T | Newton |
|---|---|---|---|---|---|---|---|---|
| `(32,8,97)` ★ | SOFT_B max OK | 0.988 | 0.196 | `(0,78)` axis | 19.0 | 1.93 | 0.036 | `C_6`, max\|π\|=6.93 |
| `(24,7,73)` | Exc_max F<1 | 1.048 | 0.058 | `(24,14)` **off** | 4.3 | 0.27 | 0.038 | `C_6`, max\|π\|=4.58 |
| `(24,8,73)` | liquid | 0.884 | 0.057 | off | 4.3 | 0.27 | 0.038 | same DFA |
| `(24,12,73)` | liquid | 0.917 | 0.054 | off | 4.3 | 0.26 | 0.040 | same |
| `(32,8,193)` | liquid | 0.901 | ~0.06* | — | — | 0.63 | 0.018 | `C_12` |
| `(24,12,193)` | FALSE | 1.146 | 0.28* | axis-ish | 54 | 3.89 | 0.191 | `C_16` |
| `(32,8,353)` | FALSE | 1.117 | —* | — | — | 3.51 | 0.074 | `C_22` |

\*sampled dual plane (`p>100`).

**Across cosets (axis):** `corr(Coh_T, L) ∈ [0.95, 0.997]`,
`corr(Coh_K, L)` similarly high on condensates. (A2) holds empirically:
transfer coherence tracks `L` / `K_eff`.

---

## 4. What the formulas separate

1. **FALSE vs liquid (axis):** `Coh_T ≳ 0.07`, `Coh★ ≳ 20`, `axis L ≳ 3`
   vs liquids `Coh_T ~ 0.02–0.04`, `L ≲ 0.6`. ★ is the soft middle
   (`L≈1.93`, `Coh★≈7.7`) — max still OK.

2. **SOFT_B `(24,7,73)` vs axis toolkit:** axis Coh liquid-like; plane max
   at **off-axis** `(24,14)`. Automata reproduces the M-heavy diagnosis:
   condensation is a dual-plane orbit, not an axis transfer lock.

3. **Coh alone ≠ Exc_max predicate:** `(24,7,73)` and liquid `(24,*,73)`
   share nearly identical plane `Coh_K≈4.3` (phases independent of `m`).
   Need fibre `N̄` / orbit height, not just transfer Coh.

4. **Newton DFA:** ★ locks on `C_6` with `max|π_k|=6.93 = P` (banked
   majorant input). Same μ=6 architecture at `(24,*,73)` with weaker
   `P≈4.58`.

---

## 5. Status vs automata lens checklist

| id | claim | status |
|---|---|---|
| (A1) DP / transfer = G | **implemented**; kills enum `C≤1.2e7` for scanned cells |
| (A2) Coh ↔ L / condensation | **[EMP]** Coh_T, Coh_K; FALSE separated; SOFT_B needs plane |
| (A3) Nerode liquid predicate | still **[OPEN]** |
| (A4) Newton = cycle DFA | **implemented**; ★/`C_6` matches banked `P` |
| (A5) quotient-Fano | still **[OPEN]** (= directions D4) |

Proof target suggested by (A2): spectral gap of `∏ T(ω_a)` away from
Exc / FALSE — same as discrepancy of `{ω_a}` (directions D2), now with an
explicit operator.

C1 [OPEN].
