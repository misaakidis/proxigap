# (A1★″) mid-j energy — reduces to √c_j cancellation for B(v,j)

*2026-07-24. Script: `experiments/a1_midj_energy.py`. Parent:
`a1_QM3_variance.md`. C1 [OPEN].*

---

## 1. Setup

Critical term `j=⌊m/2⌋`, `ℓ=m−j`, `Γ=μ_N`, `N=n/2`,
`B(v,j)=Σ_{|S|=j⊂Γ} ψ(v ΣS)`, `c_j=C(N,j)`.

    Var(r_j ∗ r_ℓ) = (1/p²) Σ_{v≠0} |B(v,j)|² |B(v,ℓ)|².

For `j=ℓ`: `= (1/p²) Σ_{v≠0} |B(v,j)|⁴`.

---

## 2. H1 majorant is tight  [EMPIR]

    E4_nt ≤ (max|B|²) · Σ_{v≠0}|B|²
    ⇒  Var_H1 = (max|B_j|² · Σ|B_j|²) / p².

| cell | Var | H1/Var | L=max\|B\|/√(c_j p) | L needed (H1→mid budget) | F_r(r_j) |
|---|---|---|---|---|---|
| LIQUID (24,12,73) | 1.9e3 | **1.4** | 0.11 | 0.53 | 0.3 |
| LIQUID (32,8,193) | 2.4e4 | 1.4 | 0.14 | 0.45 | 0.5 |
| LIQUID (32,8,257) | 1.2e5 | 1.1 | 0.19 | 0.30 | 1.2 |
| LIQ⋆ (32,8,97) | 4.2e5 | 1.0 | **0.30** | 0.27 | **1.5** |
| FALSE (24,12,193) | 1.7e5 | 1.3 | **0.36** | 0.19 | **2.0** |
| FALSE (32,8,353) | 4.7e5 | 1.2 | **0.30** | 0.23 | **1.9** |

H1 is only ~20–40% loose. **Pointwise control of `max|B(v,j)|` at the true
scale proves the mid-j variance** (hence, with the measured j-profile, (A1★″)).

`|S(w)|/√p = max|Σ_{s∈Γ}ψ(ws)|/√p ∈[0.46,0.76]` on all cells — base
character sum over `Γ` is Weil-friendly; the obstruction is **not** `j=1`.

---

## 3. Correct cancellation scale

`B(v,j)` is a sum of `c_j` unit complex numbers (fixed `N`, fixed `j`).
Random-phase scale: `|B|∼√c_j`, i.e.

    L = |B|/√(c_j p) ∼ 1/√p,
    K := |B|/√c_j ∼ O(1).

Measured `K = L √p`:

| class | K |
|---|---|
| true liquids | **≈0.9–3** |
| FALSE / ⋆ | **≈5** |

On FALSE, `max|B| ≫ √p` (e.g. (24,12,193): max|B|~150 vs `√p~14`), so a
naive Deligne `|B|≪√p` **does not hold** for mid-j subset sums of `μ_N` (wrong
geometric setup / wrong saving). The natural target is

    |B(v,j)| ≤ K_N √C(N,j)     (v≠0, j≤N/2),          (♠)

with `K_N = O(1)` (or `O(√log N)`). Under (♠) and Parseval-flat `Σ_{v≠0}|B|²≍p c_j`,

    Var_H1 ≪ (K_N² c_j · p c_j)/p² = K_N² c_j² / p
           ≤ K_N² C(n,m) / p,

and the (A1★″) budget is `≍ C/(m)`. So (♠) with bounded `K_N` yields (A1★″)
whenever `p ≫ m K_N²` — true in the prize range if `K_N` is a small absolute
constant. Dens≥10 still needed as the census floor for the ambient Fano / M
budget; the mid-j step itself wants **cancellation in j**, not large `p`.

---

## 4. Reduced theorem target (A1★″′)

**Claim.** For even `n≤32`, `N=n/2`, `1≤j≤N/2`, and all primes `p` with
`N|(p−1)` outside a classified exceptional set (to include at least the FALSE
cells / ⋆),

    max_{v≠0} |Σ_{S⊂μ_N, |S|=j} ψ(v Σ_{s∈S} s)|  ≤  K √C(N,j)

with an absolute (or `n`-only) `K` small enough for §3 (empirically `K≤3`
suffices for true liquids; `K≤5` fails on FALSE).

Equivalent: the `j`-subset sum map on `μ_N` is an `L²`-flat exponential sum
(square-root cancellation in the number of subsets, not in `p`).

Newton bridge (analytic input, not yet a bound): `B(v,j)=e_j(ψ(vΓ))` with
power sums `P_k=Σ_{s∈Γ}ψ(k v s)=S(k v)` and `|S(w)|≪√p`. Crude Newton
recursion gives `|e_j|≪_N p^{j/2}` — useless. Need a mean-square/Newton
argument that outputs `√c_j`, not `p^{j/2}`.

---

## 5. Status

| item | status |
|---|---|
| Var ↔ `|B|⁴` mean | **[DERIV]** |
| H1 ~1.2× tight | **[EMPIR]** |
| base `|S|/√p` friendly always | **[EMPIR]** |
| need (♠) \|B\|≤K√c_j | **[DERIV]** from H1+budget |
| (♠′) mid-j only; FALSE=↑K(j) | **[EMPIR]** → `a1_subset_cancellation.md` |
| prove Pascal de-correlation | **[OPEN]** |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
