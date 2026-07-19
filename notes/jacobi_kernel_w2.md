# The Jacobi kernel of the w=2 family: Mellin = product of two Gauss sums

*2026-07-19. The symbolic (A2′) layer of `../plan_V.md`, executed at the kernel
level. Three theorems (elementary, verified to machine precision in
`experiments/jacobi_kernel_w2.py`), the Stickelberger corollary that makes the
digit-sum layer explicit, and the large-`p` exponent measurement the collapse
enables. Companion: `../monodromy_w2_problem.md` (the circulation doc),
`lit_sweep14_diagonal_lacunary_Jacobi.md` (the literature gate).*

Throughout: `T_j(ξ_1, ξ_2) = Σ_{a∈𝔽_p^×} ρ^j(a)\,ψ(ξ_1 a + ξ_2 a^2)`, `ρ` of
order `d = (p−1)/s`.

## 1. Quasi-homogeneity [THM, trivial]

For `ξ_1 ≠ 0`: substituting `a ↦ a/ξ_1`,

  `T_j(ξ_1, ξ_2) = ρ^{-j}(ξ_1)\,T_j(1,\ ξ_2/ξ_1^2).`

So on the dense stratum the two-parameter family is one function of
`u = ξ_2/ξ_1^2` times a Kummer factor — **the ξ-plane collapses to a line.**

## 2. The Mellin/Jacobi kernel [THM]

For every multiplicative character `χ`:

  `M_j(χ) := \sum_{u∈𝔽_p^×} T_j(1,u)\,\overline{χ}(u) \;=\; g(ρ^j χ^2)\,\cdot\, g(\overline{χ}).`

*Proof.* `Σ_u χ̄(u) ψ(u a²) = χ(a²)g(χ̄)` for `a ≠ 0`; then
`M_j(χ) = g(χ̄)\,Σ_a ρ^j χ^2(a) ψ(a) = g(χ̄)\,g(ρ^j χ^2)`. ∎

**The Mellin spectrum of the dense kernel is a product of two Gauss sums** —
the kernel-level Jacobi decomposition. Verified exactly (max error 1e−12, all
`χ`, `j ∈ {0..3}`, `p = 41, 61`).

Two immediate consequences:

- **Kernel purity (weight 2, flat).** `|M_j(χ)| = p` whenever both characters
  are nontrivial — i.e. for all but `≤ 3` of the `p−1` characters (verified:
  75/80 and 229/240 at `|M| = p` exactly; the exceptions sit at `√p` and `1`).
  The kernel spectrum is *flat*; all structure of the family is in the
  **phases** of the two Gauss sums. This is the precise sense in which the w=2
  object is "as random as possible at second order".
- **The Salié mechanism, located.** `d = 2` makes `ρχ^2` quadratic-twist-
  related to `χ` and the pair `(g(ρχ^2), g(χ̄))` develops the classical
  Gauss–Salié evaluations — the degeneracy measured throughout
  (`properties_of_V.md` P9) enters exactly here.

## 3. Stickelberger: the digit-sum layer [corollary of §2, classical]

Writing characters in the Teichmüller basis (`χ = ω^{-e}`), Stickelberger /
Gross–Koblitz give `\mathrm{ord}_p\,g(ω^{-e}) = s_p(e)/(p−1)` (`s_p` = base-`p`
digit sum). Hence, per character,

  `\mathrm{ord}_p\,M_j(χ) \;=\; \frac{s_p(e_1) + s_p(e_2)}{p−1},\qquad
   ω^{-e_1} = ρ^j χ^2,\ \ ω^{-e_2} = \overline{χ}` —

**the `p`-adic valuation of the kernel spectrum is an explicit digit sum.**
This is the object-level instance of the Blache–Férard–Zhu Hodge–Stickelberger
layer (sweep #14 §3.2), now attached to our exact kernel rather than to a
generic composed phase.

## 4. The dense collapse of the moments [THM, verified]

For tuples satisfying the selection rule (`Σj ≡ Σj' \bmod d`; otherwise the
stratum vanishes),

  `F_3^{\mathrm{dense}}(J;J') = \frac{p−1}{p^2}\sum_{t≠0}
     \prod_i T_{j_i}(1,t)\ \prod_i \overline{T_{j'_i}(1,t)},`

and `F_3 = F_3^{\mathrm{dense}} + (\text{fold axis}) + (\text{linear axis}) +
(\text{origin})`, each axis in closed form (the linear axis is a pure
Gauss-sum monomial `(p−1)\prod g(ρ^{j_i})\prod\overline{g(ρ^{j'_i})}/p^2`).
Verified against the full `ξ`-grid to 1e−9. **Every k=3 moment is an
`O(p^2)` computation** — the measurement domain extends from `p ≈ 10^2` to
`p ≈ 4·10^3`.

In Mellin space, §2 turns `F_3^{\mathrm{dense}}` into a balanced character-tuple
sum of products of **twelve Gauss sums** — the full Jacobi decomposition of the
moment. The weight statement is then: *this character sum exhibits square-root
cancellation across the free characters*; that is (V) in the Gauss-sum
calculus, and it is where the symbolic route hands back to monodromy (or to a
direct character-sum argument). The kernel layer (§§1–3) is closed; the
assembly layer is the open core, unchanged — but now stated over an explicit
finite alphabet of Gauss-sum monomials with digit-sum valuations.

## 5. Large-`p` exponents (the collapse's payoff) [MEASURED]

Registered prediction J5: non-paired exponents → `2.50 ± 0.15`, paired stay
`4.00/3.00`; drift UP toward 3 refutes weight 5. Measured
(`log_p|F_3|`, full moment):

| p (s, d) | paired | max non-paired | trend |
|---|---|---|---|
| 257 (16, 16) | 4.00 / 3.00 | 2.698 | — |
| 1009 (36, 28) | 4.00 / 3.00 | 2.655 | ↓ |
| 4093 (66, 62) | 4.00 / 3.00 | **2.599** | ↓ |

Monotone **downward** drift, `2.5 + log_p C` with `C ≈ 2–3` — exactly the
signature of **weight 5 with a bounded (2–3) eigenvalue multiplicity**, and
inconsistent with any weight-6 admixture (which would drift up or hold flat).
Together with the Frobenius `r=2` certificate
(`frobenius_weight_test.py`: no hidden weight-6 at the eigenvalue level),
the `p^{5/2}` claim now rests on three independent methods: r=1 regression,
r=2 eigenvalue separation, and the collapsed large-`p` sweep.

## Status

| layer | status |
|---|---|
| kernel: Mellin = `g·g`, purity, quasi-homogeneity, dense collapse | **[THM, verified 1e−12]** |
| digit-sum valuations of the kernel spectrum | **[classical corollary]** (Stickelberger/GK) |
| moment assembly (12-Gauss-sum character sum, √-cancellation) | **[OPEN]** — (V) in the Jacobi calculus |
| weight-5 at `k=3` | [MEASURED, three independent methods; multiplicity 2–3] |
