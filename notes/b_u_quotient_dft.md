# B(u) on {Σa²=0} — orbit DFT on F_p^*/μ_n

*2026-07-24. Derivation + verification (`experiments/b_u_axis_fourier.py`).
Parent: `axis_multiplet_formulas.md`. C1 [OPEN].*

---

## 1. Recall

    B(u) = Σ_{|S|=m, Σa²≡0} ψ(u Σ a),   Z=B(0),
    G(s₁,0) = Z/p + p^{-1} Σ_{u≠0} B(u) ψ(−u s₁).     (♡)

---

## 2. B is μ_n-orbit constant  [DERIV]

For `λ∈μ_n`, `S↦λS` preserves `{Σa²=0}` and multiplies `Σa` by `λ`, so

    B(u) = Σ ψ(u Σa) = Σ ψ(u λ^{-1} Σ(λS)) = B(u λ^{-1}).

Thus `B(λu)=B(u)` for all `λ∈μ_n`: **B is constant on μ_n-orbits in u**.
For `u≠0` there are `ν:=(p−1)/n` orbits; write `β_{[u]}` for the common value.

Checked: orbit spread `≲1e-11` on ★ and controls.

---

## 3. Subgroup Gauss sums and the quotient formula  [DERIV]

Let `S(w) := Σ_{λ∈μ_n} ψ(w λ)` (`S(0)=n`). Same argument as for `B`:
`S` is constant on μ_n-orbits in `w≠0`. Write `τ_{[w]}:=S(w)`.

**Even n:** `-1=ζ^{n/2}∈μ_n`, so `S(-w)=S(w)` and `τ` is even.

Group the sum in `(♡)` by orbits: for `s₁≠0`,

    Σ_{u≠0} B(u) ψ(−u s₁)
      = Σ_{[u]∈Γ} β_{[u]} Σ_{λ∈μ_n} ψ(−λ u₀ s₁)
      = Σ_{[u]∈Γ} β_{[u]} S(−u₀ s₁)
      = Σ_{[u]∈Γ} β_{[u]} τ_{[u][s₁]},

where `Γ := F_p^*/μ_n` (order `ν`) and `[u][s₁]` is the product of cosets.

Therefore (even `n`, `s₁≠0`):

    G(s₁,0) = Z/p + p^{-1} Σ_{[u]∈Γ} β_{[u]} τ_{[u][s₁]}.   (♡′)

So the axis heights, as a function of the coset `[s₁]∈Γ`, are the
**multiplicative convolution** of `β` with `τ` on the abelian group `Γ`, scaled
by `1/p`. Equivalently, after Fourier transform on `Γ`,

   widehat{g−Z/p}(χ) = p^{-1} hatβ(χ) · hatτ(χ)     (χ ∈ hatΓ).

**Special case ★:** `p=97`, `n=32`, `ν=3`, `Γ≅C_3`. The axis has **three**
independent heights — a 3-point DFT of the three `β`-values against the
three `τ`-values. No asymptotic; a finite abelian Fourier problem.

Checked: `(♡′)` reconstructs `G(·,0)` to `≲1e-11`.

---

## 4. Parseval / size of B  [DERIV + EMPIR]

    Σ_{s₁} (G(s₁,0)−Z/p)² = p^{-1} Σ_{u≠0} |B(u)|²
                           = (n/p) Σ_{[u]∈Γ} |β_{[u]}|².

| cell | ν=(p−1)/n | K_B=max\|B\|/√Z | eps=N̄_axis−λ | m4_axis/m4 | (♯)/λ |
|---|---|---|---|---|---|
| ★(32,8,97) | **3** | **0.59** | 128 | **0.56** | 820 |
| (24,12,73) | 3 | 1.95 | 44 | 0.19 | 32 |
| (24,12,97) | 4 | 1.13 | 46 | 0.40 | 38 |
| (32,8,193) | 6 | 1.18 | 33 | 0.03 | 3 |

On ★, `B` has **better** than square-root cancellation (`K_B<1`); the (B)
failure is not large `|B|`, but large absolute `eps` through `(♯)` under
ultra-dense `λ` and tight Fano. Axis supplies 56% of `m₄` at ★ vs 3% at
`(32,8,193)`.

---

## 5. Exact (B)-axis target  [DERIV]

Let `g_{[s]}` be the common value of `G` on the axis orbit of `s₁≠0`, and
`ε_{[s]} = g_{[s]}−λ`. Multiplet 4th-moment contribution:

    Σ_{s₁≠0} (G(s₁,0)−λ)^4 = n Σ_{[s]∈Γ} ε_{[s]}^4.

With `(♡′)` this is an explicit quartic form in the finitely many `β_{[u]}`
(for each fixed cell, `|Γ|=ν`). For dens≥18 prize cells `ν` is small
(typically `O(1)–O(10)`).

**Analytic goal:** bound `Σ_{[s]} ε_{[s]}^4` using `(♡′)` and bounds on
`β_{[u]} = B(u)` / `τ_{[w]} = S(w)`.

Known input: `|S(w)|≪√p` for `w≠0` (Gauss-sum expression for subgroup
sums). Remains: bound `β`, or the product `hatβ·hatτ` in `L^4(Γ)`.

For cells with `ν≤4` (including ★), this is a **finite Fourier inequality**
on `C_ν`, not a large-`p` limit.

---

## 6. Status

| item | status |
|---|---|
| B orbit-constant | **[DERIV]+checked** |
| (♡′) convolution on Γ=F_p^*/μ_n | **[DERIV]+checked** |
| ★ = C_3 quotient DFT | **[DERIV]** |
| K_B(★)<1; failure is eps via (♯) | **[EMPIR]** |
| bound Σ ε_{[s]}^4 via β,τ | **[OPEN]** |

C1 [OPEN].
