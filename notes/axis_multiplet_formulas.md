# Axis multiplet — exact μ_n-symmetry formulas

*2026-07-24. Derivation (not just numerics). Explains ★ / (24,12) multiplets.
Parent: `star_kappa4_axis_multiplet.md`. C1 [OPEN].*

---

## 1. Setup

Let `μ_n ⊂ F_p^*` be cyclic of order `n` (`n | (p−1)`), `C = C(n,m)`,

    G(s₁,s₂) = #{ S⊂μ_n : |S|=m,  Σ_{a∈S} a ≡ s₁,  Σ_{a∈S} a² ≡ s₂ }.

Fibre mean `λ = C/(p²−1)` (approx `C/p²`). Axis of interest: `s₂=0`.

---

## 2. Scaling symmetry  [DERIV]

For `λ ∈ μ_n` the map `a ↦ λa` permutes `μ_n`, hence induces a bijection on
m-subsets `S ↦ λS` with

    Σ_{a∈λS} a = λ Σ_{a∈S} a,
    Σ_{a∈λS} a² = λ² Σ_{a∈S} a².

Therefore, for all `λ ∈ μ_n` and all `(s₁,s₂)`,

    G(λ s₁, λ² s₂) = G(s₁, s₂).                         (∗)

---

## 3. Restriction to the axis s₂=0  [DERIV]

Set `s₂=0`. Then `(∗)` gives

    G(λ s₁, 0) = G(s₁, 0)     ∀ λ ∈ μ_n.

For `s₁ ≠ 0`, the stabilizer of `s₁` under multiplication by `μ_n` is trivial
(`λ s₁ = s₁ ⇒ λ=1`), so the orbit

    O(s₁) := { λ s₁ : λ ∈ μ_n }

has **size exactly n**. The nonzero axis `{1,…,p−1}` partitions into
`(p−1)/n` such orbits (cosets of `μ_n` in `F_p^*`).

**Corollary.** On `s₂=0`, `s₁≠0`, the function `s₁ ↦ G(s₁,0)` is constant on
each μ_n-orbit. Hence every attained value appears with multiplicity a multiple
of `n`. In particular, if the fibre maximum `N̄` is attained on this axis, it is
attained on a **full orbit of size n** — the observed multiplet.

Checked: `(32,8,97)` has `(p−1)/n=3` orbits, sizes 32; exactly **one** orbit at
height `N̄=1246`. Same for `(24,12,73)` (3 orbits) and `(24,12,97)` (4 orbits):
one orbit at `N̄`. Values constant on every orbit (`all_const=True`).

---

## 4. Mass formulas on the axis  [DERIV]

Let

    Z := #{S : Σ a² ≡ 0} = Σ_{s₁} G(s₁, 0),
    Z_* := Z − G(0,0) = Σ_{s₁≠0} G(s₁, 0).

Character formula (standard completing sums):

    Z = p^{-1} Σ_v A(0,v),
    A(0,v) = Σ_{|S|=m} ψ(v Σ a²) = [t^m] ∏_{a∈μ_n}(1 + t ψ(v a²)).

For even `n`, `{a² : a∈μ_n}=μ_{n/2}` with multiplicity 2, so

    A(0,v) = [t^m] ∏_{s∈μ_{n/2}} (1 + t ψ(v s))²,

as banked earlier. In particular `A(0,0)=C`, and

    Z = C/p + p^{-1} Σ_{v≠0} A(0,v).

Orbit totals: for each orbit `O`, write `g_O` for the common value `G(s₁,0)` on
`O`. Then

    Z_* = Σ_O n · g_O = n Σ_O g_O,
    mean_{s₁≠0} G(s₁,0) = Z_*/(p−1) = (Σ_O g_O) / ((p−1)/n).

The fibre max on the axis is `N̄_axis = max_O g_O`. The multiplet contribution to
the 4th central moment (leading spike model, `ε = N̄_axis − λ`) is

    Δ₄ ≳ n · ε⁴ / (p² − 1),
    Δ₄ / λ  ≳  n ε⁴ / (λ (p² − 1)) ≈ n ε⁴ / (C / p² · p²) · (p²/p²)
              ≈ n ε⁴ / C · p⁰…   more cleanly:

    (contribution to κ₄/λ) ∼ n ε⁴ / (λ² · #sites) × … 

Using population moments over `p²−1` sites, `n` sites at excess `ε` contribute

    δm₄ = n ε⁴ / (p² − 1),
    δκ₄ ≈ δm₄   (if cross/mean shifts are lower order),
    δκ₄/λ ≈ n ε⁴ / ((p²−1) λ).                         (♯)

This is the formula that matched ★ (`ε≈128 ⇒ ∼800`) and `(24,12,73)`
(`ε≈44 ⇒ ∼30`) numerically.

---

## 5. Exact Fourier formula on the axis  [DERIV]

Define the quadratic-zero exponential sums (`u ∈ F_p`)

    B(u) := Σ_{|S|=m,\, Σa²≡0} ψ(u Σ a),
    Z := B(0) = #{S : Σa²≡0}.

Completing the `s₁`-sum yields the exact inversion

    G(s₁, 0) = Z/p + p^{-1} Σ_{u≠0} B(u) ψ(−u s₁).     (♡)

(Equivalently: `Σ_v A(u,v) = p B(u)`, then invert `A` in the `u`-slot.)

Hence the orbit values `g_O` are the restrictions of this 1D trigonometric
polynomial to μ_n-orbits. Identity (♡) is the correct analytic starting point
for bounding `ε = max_{s₁≠0} G(s₁,0)−λ` or the multiplet 4th-moment
`n Σ_O (g_O−λ)^4`.

**Mean-square on the axis** (Parseval):

    Σ_{s₁} (G(s₁,0) − Z/p)² = p^{-1} Σ_{u≠0} |B(u)|².

So controlling `Σ_{u≠0}|B(u)|²` controls axis variance; κ₄ needs a 4th-moment
analogue (or an `L^∞` bound on `B` strong enough to feed `(♯)`).

Trivial `|B(u)|≤Z` is useless. The natural target is square-root cancellation
on the quadratic-zero fibre:

    |B(u)| ≤ K √Z     (u≠0),

with small `K` (random scale `√Z`). Even then, crude `L¹` inversion only gives
`|G−Z/p|≤K√Z`, too large for `(♯)`; one needs either better inversion
(orbit-wise / `L⁴`) or to feed `Σ|B|^4` directly into `Σ_O (g_O−λ)^4`.

---

## 6. What to prove for (B) at ★  [target]

Taylor-(B) needs `|κ₄|/λ ≤ 12(1−F)/θ*²`. Split axis vs off-axis. Empirically
the μ_n-orbit multiplet dominates ★. Sufficient routes:

1. **(B-axis-L∞)** Bound `ε = max_O g_O − λ` enough for `(♯)`.
2. **(B-axis-L⁴)** Bound `Σ_O (g_O−λ)^4` via `(♡)` / moments of `B(u)`.
3. Both reduce to exponential sums `B(u)` on `{S⊂μ_n : Σa²=0}`.

---

## 7. Status

| item | status |
|---|---|
| G(λs₁,λ²s₂)=G(s₁,s₂) | **[DERIV]** |
| axis values constant on μ_n-orbits of size n | **[DERIV]+checked** |
| multiplet at N̄ = one full orbit | **[DERIV]+checked** |
| κ₄ multiplet scale (♯) | **[DERIV] + matched** |
| G=Z/p + p^{-1}Σ B(u)ψ (♡) | **[DERIV]** |
| bound B(u) / axis L⁴ | **[OPEN]** |

C1 [OPEN].
