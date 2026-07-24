# (A1★″) — Q_M3 as variance of subset-sum convolutions on μ_{n/2}

*2026-07-24. Script: `experiments/a1_QM3_variance.py`. Parent:
`a1_pair_bound_attack.md`. C1 [OPEN].*

---

## 1. Exact identity  [DERIV + checked]

`Γ=μ_{n/2}`, `r_k(t)=#{S⊂Γ:|S|=k, ΣS=t}`, `c_k=C(N,k)`, `N=n/2`.
Convolution `ρ_{j,ℓ} := r_j ∗ r_ℓ` on `F_p`. Cauchy majorant from the
B-convolution `A=Σ_j B(j)B(m−j)` satisfies

    Q_M3 = (1/(C p²)) Σ_{v≠0} (m+1) Σ_j |B(v,j)|² |B(v,m−j)|².

Parseval + null cancellation (`Σρ² − (c_j c_{m−j})²/p = p Var(ρ)`):

    Q_M3 = ((m+1)/C) Σ_{j=0}^m Var(ρ_{j, m−j}).              (♡)

Machine-checked: `|Q_M3^{FFT} − Q_M3^{(♡)}| ≲ 1e-15` on all test cells.

Hence **(A1★″)** is exactly:

    Σ_{j=0}^m Var(r_j ∗ r_{m−j})  ≤  C · ((1−δ)−M) / (m+1).

On dens≥10 with empirical room, enough to have `Q_M3≤0.75`, i.e.

    Σ_j Var(ρ_{j,m−j})  ≤  0.75 · C / (m+1).

---

## 2. Measured per-j profile

Variance mass concentrates at **mid `j≈m/2`** (shares ~0.2–0.5 on the top bin):

| cell | Q_M3 | top j shares | (♡) vs 0.75 |
|---|---|---|---|
| LIQUID (24,12,73) | 0.030 | 6:0.30, 5/7:0.22 | OK |
| LIQUID (32,8,193) | 0.062 | 4:0.33, 3/5:0.24 | OK |
| LIQUID (32,8,257) | 0.221 | 4:0.48 | OK |
| LIQ⋆ (32,8,97) | 1.022 | 4:0.35 | FAIL |
| FALSE (24,12,193) | 2.35 | 6:0.36 | FAIL |
| FALSE (32,8,353) | 1.045 | 4:0.38 | FAIL |

Same j-profile shape on FALSE and liquid — again excess scale, not a new
channel. Critical term ≈ `Var(r_{⌊m/2⌋} ∗ r_{⌈m/2⌉})`.

---

## 3. Equivalent Fourier form for the critical term

For `j=ℓ`:

    Var(r_j ∗ r_j) = (1/p²) Σ_{v≠0} |B(v,j)|⁴.

So mid-j control ⇔ **fourth-moment / additive energy of the j-subset sums of
`Γ`**. For `j≠ℓ`, mixed `|B(j)|²|B(ℓ)|²` mean-square.

---

## 4. Proof routes for (♡)

1. **Energy of r_j.** Bound `Σ_{v≠0}|B(v,j)|⁴` for `j≤N/2` on `Γ=μ_N`
   (fixed N≤16 in prize range). Input: additive energy of multiplicative
   subgroups and their restricted sumsets.
2. **Equidistribution of k-subset sums of `μ_N`.** If `r_j` is
   `O(c_j/p + c_j^{1/2} p^{ε})`-flat, convolution stays flat and `Var(ρ)` meets
   (♡) whenever `C/p` is large enough — but dens≥10 is the small-`p` regime, so
   flatness must be proved uniformly down to that floor.
3. **Do not** go back to unweighted δ-norms or bare `E₄(Γ)` — already refuted
   as the discriminator.

---

## 5. Status

| item | status |
|---|---|
| Q_M3 = ((m+1)/C) Σ_j Var(ρ_{j,m−j}) | **[DERIV]+checked** |
| mid-j dominates | **[EMPIR]** |
| mid-j → (♠) \|B\|≤K√c_j | **[DERIV]+EMPIR** → `a1_midj_energy.md` |
| prove (♠) on μ_N | **[OPEN]** |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
