# (A1★) pair completing-sum attack

*2026-07-24. Follows `a1_bound_strategy.md`. C1 [OPEN].*

---

## 1. What to bound

Exact:

    Off − C²/p = C (Q p − 1),
    Q = (κp − 1)(C/p²) + 1/p.

(A1★) on a cell with mixed mass M (U≈0) and gap δ:

    Q ≤ (1 − δ) − M
      ⟺  Off − C²/p  ≤  C p · ((1−δ)−M) − C.

**Caveat (from (☆), measured on ⋆):** density *amplifies* residual collision bias.
`C/p² ≈ 2 dens log p` multiplies `(κp−1)`. Ultra-dense ⋆`(32,8,97)` has tiny
`κp−1` but large `C/p²` ⇒ `Q=0.62`. So dens≥10 does **not** force small Q; it
only empirically keeps full `F₀≤0.76` in-range. Proof must kill `(κp−1)`, not hope
density washes it out.

---

## 2. Completing sums  [DERIV]

    Off = Σ_{S≠T} 1_{q(S)=q(T)}
        = (C(C−1)/p) + (1/p) Σ_{v≠0} (|A(0,v)|² − C),

with `A(0,v)=Σ_{|S|=m} ψ(v q(S))`. Equivalent and preferred for estimates:

    Σ_{v≠0} |A(0,v)|² = p · Off + C(p − C)     [from Parseval + Off def]

or use (☆) directly once `Off−C²/p` is bounded.

---

## 3. Multiplicity-2 reduction  [DERIV + checked]

For even `n` (all prize cells): `{a²:a∈μ_n}=μ_{n/2}` with mult. 2, and

    ∏_{a∈μ_n}(1 + t ψ(v a²)) = ∏_{s∈μ_{n/2}}(1 + t ψ(v s))².

Checked numerically (`a1_headroom_budget.py`, n≤24): coeff `[t^m]` matches FFT
`A(0,v)` to `≲1e-10`. So

    A(0,v) = [t^m] ∏_{s∈μ_{n/2}} (1 + 2 t ψ(v s) + t² ψ(v s)²).

This is the generating function for **weighted** m-subsets of the half-circle
(each site contributes 0, 1, or 2 with weights 1, 2ψ, ψ²) — not plain subsets.
Still cleaner than the full 2D syndrome.

---

## 4. Attack routes (ordered)

1. **Pair difference.** Bound
       Σ_{S≠T} Σ_{v≠0} ψ(v(q(S)−q(T))) = p(Off − C(C−1)/p)
   by factoring the phase over the symmetric difference of S,T and applying a
   Weil bound on the resulting Artin–Schreier / Kloosterman-type sum, *averaged*
   in v (mean-square, not pointwise).

2. **Half-circle GF moments.** Expand `|[t^m]∏(1+2w_s t+w_s² t²)|²` via Cauchy
   or orthogonality in the character `w_s=ψ(v s)`; reduce to counting solutions of
   linear forms in elements of `μ_{n/2}`.

3. **Crude pointwise (insufficient).** Deligne on the m-subset exponential sum
   gives `|A|≪√(Cp)·n^{O(1)}` ⇒ `Q≤L²` with L too large — keep only as majorant.

---

## 5. Status

| item | status |
|---|---|
| Off−C²/p = C(Qp−1) | **[DERIV]** |
| dens amplifies bias (⋆) | **[EMPIR]** — do not use dens as a Q-killer |
| mult-2 GF identity | **[DERIV]** + checked |
| mean-square pair bound | **[OPEN]** — next proof step |
| (A2) mixed M, (B) κ₄ | still separate debts |

C1 [OPEN].
