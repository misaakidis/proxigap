# (♠) square-root cancellation for j-subset sums on μ_N

*2026-07-24. Script: `experiments/a1_subset_cancellation.py`. Parent:
`a1_midj_energy.md`. C1 [OPEN].*

---

## 1. Claim (refined)

`Γ=μ_N⊂F_p`, `B(v,j)=Σ_{|S|=j⊂Γ} ψ(v ΣS)`, `c_j=C(N,j)`,
`K(j):=max_{v≠0}|B(v,j)|/√c_j`.

**(♠′) needed for (A1★″).** Not “`K(j)≤3` for all `j`” (too strong — see §2),
but control at the mid weight used in Q_M3:

    K(⌊m/2⌋) ≤ K_*     (K_* ≈ 3–4 suffices in-range),

for dens≥10 primes outside a classified exceptional set. Empirically `K_* = 3.2`
separates true liquids from FALSE; ⋆ sits on the boundary.

Pascal recurrence (any finite `Γ={g}∪Γ₀`):

    B_Γ(v,j) = B_{Γ₀}(v,j) + ψ(v g) B_{Γ₀}(v,j−1).

If the two summands behave like uncorrelated random vectors of lengths
`√C(N−1,j)` and `√C(N−1,j−1)`, then `|B_Γ|² ≈ c_j` ⇒ `K≈1`. Alignment of the
two terms is exactly what pushes `K` up; the proof of (♠′) is a quantitative
de-correlation along this recurrence (or an equivalent exponential-sum argument).

---

## 2. Census  [EMPIR]

| cell | K(1) | K(⌊m/2⌋) | Kmax | F_r(mid) | notes |
|---|---|---|---|---|---|
| LIQUID (24,12,73) | 1.32 | **0.92** | 1.32 | 0.3 | K **decreases** in j |
| LIQUID (32,8,193) | 1.86 | **1.95** | 2.31 | 0.5 | mild peak at j=2 |
| LIQUID (20,10,41) | 1.54 | **1.07** | 1.68 | 0.3 | OK |
| LIQUID (32,8,257) | 2.31 | **3.03** | **3.81** | 1.2 | Kmax>3 but mid OK for budget |
| LIQ⋆ (32,8,97) | 1.73 | **2.94** | 3.31 | 1.5 | boundary |
| FALSE (24,12,193) | 2.12 | **4.95** | 4.95 | 2.0 | K **increases** in j |
| FALSE (32,8,353) | 2.18 | **5.70** | 6.94 | 1.9 | K increases hard |

**Profiles (signature):**

    LIQUID p=73:   K(j)= 1.32, 1.11, 0.98, 0.95, 0.93, 0.92   ↓
    FALSE  p=193:  K(j)= 2.12, 3.19, 4.01, 4.54, 4.85, 4.95   ↑
    FALSE  p=353:  K(j)= 2.18, 3.50, 4.72, 5.70, 6.36, … 6.94 ↑
    LIQUID p=193:  K(j)= 1.86, 2.31, 2.26, 1.95, … 1.50      peak then ↓

So FALSE = **coherent j-buildup** of subset-sum phases; liquids = flat or
improving cancellation. This is sharper than Fano/`κp` as a structural
diagnosis of (A1) failure.

**Do not claim `K(j)≤3` ∀j:** `(32,8,257)` is liquid with `Kmax=3.81`. The
budget only needs mid-j (`K(4)=3.03` there, still inside `L_need·√p≈4.8`).

---

## 3. What this means for the proof

1. **Induct on `N` along Pascal.** Bound the correlation
   `Re⟨ B_{Γ₀}(j), ψ(vg) B_{Γ₀}(j−1) ⟩` relative to the product of norms.
   Random/orthogonal ⇒ `K≈1`; need `|corr|≤ε` uniform in `v≠0` off Exc.
2. **Exceptional set for (♠′).** Primes where `K(⌊m/2⌋)` grows with `j`
   (monotone increasing profile) — includes known FALSE; check whether it
   matches dens∈[6,8) false liquids exactly and whether ⋆ is the unique
   dens≥10 soft fail.
3. **Base j=1.** `K(1)=|S(v)|/√N` with `|S|≪√p` ⇒ `K(1)≪√(p/N)`, friendly
   and already true on FALSE (`K(1)≈2`). The disease starts at `j≥2` and
   compounds — agree with `|S|/√p` always being fine.

Crude Newton from `|S(kv)|≪√p` still gives `|e_j|≪ p^{j/2}` — useless for (♠′).
Pascal/correlation is the live route.

---

## 4. Status

| item | status |
|---|---|
| (♠′) mid-j `K(⌊m/2⌋)≤K_*≈3–4` | **[EMPIR]** on dens≥10 liquids; FALSE exceeds |
| `K≤3` for all j | **[REFUTED]** by liquid (32,8,257) |
| FALSE = increasing `K(j)` profile | **[EMPIR]** signature |
| worst-case Pascal \|cos\| induction | **[REFUTED]** → `a1_pascal_decorrelation.md` |
| L² / global-subgroup proof | **[OPEN]** |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
