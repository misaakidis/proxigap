# (A1★) pair completing-sum attack

*2026-07-24. Scripts: `a1_occupancy_collisions.py`, `a1_cyclotomic_delta.py`,
`a1_B_convolution.py`. Follows `a1_bound_strategy.md`. C1 [OPEN].*

---

## 1. What to bound

Exact:

    Off − C²/p = C (Q p − 1),
    Q = (κp − 1)(C/p²) + 1/p.

(A1★): `Q ≤ (1−δ)−M`. Density amplifies `(κp−1)` — kill the bias, not hope dens
washes it out.

---

## 2. Occupancy split  [DERIV + EMPIR]

Even `n`: `ν: μ_{n/2}→{0,1,2}`, `Σν=m`, `w=∏ binom(2,ν)`, `L=Σν_s s`.

    Off = within + cross,
    within = Σ_ν w(w−1),   # ≤4% of Off, ≪ C²/p  → negligible
    cross  = Σ_{ν≠μ, L equal} w(ν)w(μ).

**(A1★) = bound weighted additive energy of `𝒲` on `Γ=μ_{n/2}`.**
Bare `E₄(Γ)` does **not** track Q — keep the weighted lift.

---

## 3. Cyclotomic δ-vanishing  [EMPIR REFUTED as discriminator]

Collision ⟺ `Σ δ_j ζ^j = 0` in `F_p`, `δ=ν−μ`. Unweighted census of canonical
`δ` with `supp≤6`, `L1≤8`:

| cell | boost = (#vanish)/(#δ/p) | Q |
|---|---|---|
| FALSE (24,12,193) | **1.01** | 0.99 |
| FALSE (32,8,353) | 1.11 | 0.59 |
| LIQ⋆ (32,8,97) | 1.04 | 0.62 |
| LIQUID (32,8,257) | **1.25** | 0.10 |
| LIQUID (24,12,73) | 1.09 | 0.02 |

Boost ~1 on FALSE; highest boost is a **liquid**. Quadruple `|Norm(α_δ)|` among
cell primes only hits `{17,41,61}` — **not** `{97,193,353}`.

**Refuted:** “FALSE/⋆ = primes dividing low-supp cyclotomic norms.” Structure is in
the **weights** `w(ν)w(μ)`, not in extra unweighted vanishing of simple `δ`.

---

## 4. B-convolution reduction  [DERIV + EMPIR]

`Γ=μ_{n/2}`, `B(v,k)=Σ_{|S|=k⊂Γ} ψ(v ΣS)`. Then

    A(0,v) = [t^m] ∏_{s∈Γ}(1+ψ(vs)t)²
           = Σ_{j=0}^m B(v,j) B(v,m−j).                    (◆)

Checked: `max_v |A − Σ B(j)B(m−j)| ≲ 1e-10`.

Cauchy in `j`:

    |A(v)|² ≤ (m+1) Σ_j |B(v,j)|² |B(v,m−j)|².

Averaged majorant

    Q_M3 := (1/(C p²)) Σ_{v≠0} (m+1) Σ_j |B(j)|²|B(m−j)|²

satisfies **cau/A ∈ [1.6, 2.4]** on all tested cells (only ~2× loose):

| cell | Q | Q_M3 | Q_M3≤0.75? |
|---|---|---|---|
| LIQUID dens≥10 (non-⋆) | ≤0.10 | **≤0.22** | YES |
| LIQ⋆ (32,8,97) | 0.62 | 1.02 | NO |
| FALSE | ≥0.59 | ≥1.04 | NO |

So on the true dens≥10 liquid set, **proving `Q_M3 ≤ 1−δ−M` proves (A1★)** with
room. The bound target is now mean-square control of **subset-sum energies on
`Γ`**, not pointwise Weil on `A` and not unweighted δ-norms.

---

## 5. Next proof step  (A1★″)

Exact (checked): `Q_M3 = ((m+1)/C) Σ_j Var(r_j ∗ r_{m−j})` on `Γ=μ_{n/2}`
→ `a1_QM3_variance.md`. Mid-j dominates. Prove

    Σ_j Var(r_j ∗ r_{m−j}) ≤ C((1−δ)−M)/(m+1),

esp. fourth-moment bound on `B(v, ⌊m/2⌋)` (subset-sum energy of `μ_N`).


---

## 6. Status

| item | status |
|---|---|
| Off=within+cross; within negligible | **[DONE]** |
| bare E₄(Γ) tracks Q? | **[NO]** |
| low-supp δ-norms explain FALSE/⋆? | **[NO]** |
| A=Σ B(j)B(m−j) | **[DERIV]+checked** |
| Q_M3 ~2×Q; closes on true liquids | **[EMPIR]** |
| Q_M3=((m+1)/C)Σ Var(ρ_{j,m−j}) | **[DERIV]+checked** → `a1_QM3_variance.md` |
| prove variance bound (A1★″) | **[OPEN]** |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
