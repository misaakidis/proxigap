# Signed bias Σ A(0,v) reduces to a sum over μ_{n/2}-cosets

*2026-07-24. Script: `experiments/a1_signed_bias_cosets.py`.
Parent: `axis_eta_quadratic_bias.md`. C1 [OPEN].*

---

## 1. Coset constancy  [DERIV]

Even `n`, `N=n/2`, `Γ=μ_N ⊂ F_p^*`. The quadratic-axis sum

    A(0,v) = [t^m] ∏_{s∈Γ} (1 + t ψ(v s))²

depends on `v` only through the coset `vΓ` in `F_p^*/Γ`: if `v'=vλ` with
`λ∈Γ` then `{v's : s∈Γ}={vs}`, so `A(0,v')=A(0,v)`.

Hence `A` takes only

    n_cos := (p−1)/N = 2(p−1)/n

distinct values `(A_c)_{c∈F_p^*/Γ}` on `F_p^*`, each with multiplicity `N`.

Checked: max intra-coset spread `≲1e-9` on ★ and controls.

---

## 2. Exact finite sum for the bias  [DERIV]

    Σ_{v≠0} A(0,v) = N Σ_{c∈F_p^*/Γ} A_c,
    r(0) − C/p = p^{-1} N Σ_c A_c,
    Z/p − C/p² = (N/p²) Σ_c A_c.                         (♣)

And `η = Z/p − λ` with `λ=C/(p²−1)` differs from (♣) by
`C/p²−C/(p²−1)=O(λ/p²)`.

So the (B)-relevant shift is a **sum of `n_cos` complex numbers** `A_c`, not a
sum of `p−1` free phases. Cauchy-via-`Q` ignored this collapse.

---

## 3. Reality  [DERIV]

If `−1∈Γ` (automatic when `N` is even, i.e. `4|n`), negation permutes `Γ`, so
`A(0,−v)=A(0,v)`. Combined with `A(0,−v)=conj A(0,v)` (real occupancy `r`),
every `A_c` is **real**. Checked on ★ / `(24,12,*)` / `(32,8,193)`.

Then (♣) is a signed sum of `n_cos` reals.

---

## 4. Empirics: no inter-coset cancellation

| cell | n_cos | coh `\|ΣA_c\|/Σ\|A_c\|` | L_max=`max\|A_c\|/√(Cp)` | η | η_max for η-term≤need |
|---|---|---|---|---|---|
| ★(32,8,97) | 6 | **0.996** | **1.93** | **110** | **66** |
| (24,12,97) | 8 | 1.000 | 1.33 | 33 | 43 |
| (32,8,193) | 12 | 1.000 | 0.63 | 21 | 45 |
| (24,12,73) | 6 | 1.000 | 0.26 | 16 | 54 |

Coherence ≈1: the signed sum does **not** cancel across cosets. On ★ a **single**
coset dominates (`|A|≈6.2·10⁴`, others `≲3·10³`), with `arg∈{0,π}` and net
positive. Hence

    η ≈ (N/p²) A_{c★} ≈ (N/p²) L_max √(C p).              (♦)

★: RHS≈105 matches `η≈110`. The Taylor-(B) budget `η≤66` is exactly

    L_max  ≤  η_max · p² / (N √(C p))  ≈ 1.22,

while measured `L_max≈1.93`.

---

## 5. Sharpened (B) target  [DERIV]

Under single-coset dominance (empirically the failure mode),

    n ν η⁴ / ((p²−1)λ)  ≲  n ν (N L √(Cp) / p²)⁴ / ((p²−1)λ).

Equivalent elementary ask on dens≥18 liquids:

**(B★)**  `max_{c} |A_c| / √(C p)  ≤ L_*`

with `L_*≈1.2` sufficient for ★'s headroom, and weaker `L_*` OK when Fano
room is larger / dens smaller.

Each `A_c` is the length-`N` cyclotomic product

    A_c = [t^m] ∏_{s∈μ_N} (1 + t ψ(c s))²
        = [t^m] ∏_{x∈c·μ_N} (1 + t ψ(x))²,

i.e. a pure additive character sum on **one coset** of `μ_N` (multiplicity-2
subset GF). Bound this at Weil strength `L_*≲1.2` — or bound the real sum
`Σ_c A_c` directly — and Taylor-(B) closes at ★.

Pointwise Deligne on the full `A(0,v)` already gives `L=O(1)` of the wrong
constant; the new gain is that only `n_cos=O((p)/n)` values matter and ★'s
obstruction is literally one of them.

---

## 6. Status

| item | status |
|---|---|
| coset constancy + (♣) | **[DERIV]+checked** |
| A_c real when 4\|n | **[DERIV]+checked** |
| ★ = one coset, coh≈1, L≈1.93>1.22 | **[EMPIR]** |
| bound max_c \|A_c\| or Σ A_c at L_*≲1.2 | **[OPEN]** |

C1 [OPEN].
