# The first proven non-paired class: J=(0,0,0) vs J′=(0,2,2) at d=4

*2026-07-19. The first case of the assembly conjecture
(`moment_assembly_w2.md` §2b) proved — near-orthogonality `√(p−1)` below
Cauchy–Schwarz for one non-paired class, by classical means only. Every
non-classical step machine-verified (`experiments/first_class_d4.py`,
`first_class_d4_gauss.py`, and the GA6–GA8 block in the commit). Honest
scope at the end.*

## Theorem

Let `p ≡ 1 (mod 4)`, `d = 4`, `η = ρ²` the quadratic character. For the
non-paired sum-resonant class `J = (0,0,0)`, `J′ = (0,2,2)`:

  `|S(J;J′)| = |\langle C3_J, C3_{J'}\rangle| \;\le\; C\,p^6\,(p−1)^{5/2}`,

with an explicit absolute constant (the proof gives `C ≤ 4√2 + o(1)`;
measured values are `0.03–0.30`). Equivalently `|F_3^{\mathrm{dense}}| ≤
C\,p^{5/2}` — **(V) at the first cohomological stratum holds for this class.**

## Proof (five steps; status per step)

**Step 1 — Hasse–Davenport duplication [classical; verified 1e−14].**
`g(χ²) = χ(4)\,g(χ)g(χη)/g(η)` for `χ² ≠ 1`. Hence the `j = 0` kernel
spectrum is **rank one**: with `A(χ) := χ(−4)\,g(χη)`,

  `M_0(χ) = g(χ²)g(\bar χ) = \tfrac{p}{g_η}A(χ)` for `χ ≠ 1`, and
  `M_0 = \tfrac{p}{g_η}A + (1−p)\,δ_{χ=1}` exactly.

**Step 2 — exact Jacobi line-collapse [proved below; verified to machine
zero, the surprise of the computation].** The convolutions of `A` are
*exactly* rank one — no error term:

  `(A * A)(χ) = (p−1)\,χ(−2)\,g(χ)`,
  `(A * A * A)(χ) = (p−1)^2\,η(3)\,χ(−4/3)\,g(χη)`.

*Proof sketch:* `(A*A)(χ) = Σ_λ λ(−4)(χ\barλ)(−4)g(λη)g(χ\barλη)`; writing
`g(a)g(b) = J(a,b)g(ab)` and `J(λη, χ\barλη) = Σ_x (λη)(x)(χ\barλη)(1−x)`,
the `λ`-sum collapses the Jacobi integrand to the single point `x = 1−x =
1/2`, leaving `(p−1)χ(1/2)η(1/4)g(χ)`·(unit bookkeeping); the boundary
characters cancel identically (this is what the machine-zero verification
confirms). Same argument once more for the triple. ∎

**Step 3 — exact closed form of `C3_{(0,0,0)}` [verified 1e−13 relative].**
Expanding `(rank1 + δ)^{*3}`:

  `C3_{000} = \big(\tfrac{p}{g_η}\big)^3 (p−1)^2 η(3)\,χ(−\tfrac43)g(χη)
   + 3\big(\tfrac{p}{g_η}\big)^2(1−p)(p−1)\,χ(−2)g(χ)
   + 3\tfrac{p}{g_η}(1−p)^2\,χ(−4)g(χη) + (1−p)^3 δ_{χ=1}.`

Four explicit rank-one/delta terms; `S` reconstructed from them to 1e−13.

**Step 4 — Plancherel to the t-line and the `T_0` pairing [verified
1e−13].** Each rank-one term pairs against `C3_{022}` as

  `Σ_χ χ(u)\,g(χη)\,\overline{C3_{022}(χ)} = (p−1)^3 Σ_t η(ut)\,ψ\big(\tfrac1{ut}\big)\,\overline{(T_0T_2^2)(t)}`,

and substituting the exact `T_0(1,t) = η(t)g_ηψ(−\tfrac1{4t}) − 1` splits
each into two sums of the shape

  `Σ_t\ η^ε(t)\,ψ(c/t)\ \overline{T_2(1,t)^2}`,  `c ≠ 0`.

**Step 5 — spectral Cauchy–Schwarz + the quartic moment [the analytic
input].** For `w(t) = η^ε(t)ψ(c/t)` the spectrum `ŵ` is **flat of size
`√p`** (Gauss sums), so

  `\Big|Σ_t w\,\overline{T_2^2}\Big| \le \tfrac1{p−1}\,\|\hat w\|_2\,\|\widehat{T_2^2}\|_2
   \le \tfrac1{p−1}\cdot p\cdot\sqrt{(p−1)\,Σ_t|T_2|^4}.`

The fourth moment is diagonal-dominated: `Σ_{t}|T_2(1,t)|^4 = p·W` with

  `W = Σ_{a^2+b^2=c^2+d^2} η(ab)η(cd)ψ(a+b−c−d) = 2(p−1)^2 − (p−1) + W_{\mathrm{off}}`,

where `W_{\mathrm{off}}` is a complete nondegenerate character sum on a
**fixed** smooth affine threefold — Weil II gives `W_{\mathrm{off}} =
O(p^{3/2})` (measured: `|W_{\mathrm{off}}|/p^{3/2} ≤ 0.9`, decreasing). So
`Σ_t|T_2|^4 ≤ (2+o(1))p^3`, each t-sum is `≤ (√2+o(1))\,p^2`, and each of
the four terms of Step 3 is `≤ (√2+o(1))\,p^{6}(p−1)^{5/2}` (prefactor
`p^{3.5}·(p−1)^3·p^2 = p^{8.5}` for the leading term; the others smaller).
Summing the four terms gives the theorem. ∎

**Measured a posteriori:** per-term magnitudes `≤ 0.16\,p^{8.5}` and total
`|S|/p^{8.5} ∈ [0.03, 0.28]` at `p ∈ {29, 53, 101, 229}` — an order inside
the proven constant.

## What made it work, and honest scope

- The class is provable because **half its kernels are rank one** (Step 1)
  and the rank-one algebra closes *exactly* under convolution (Step 2 — the
  measured machine-zeros were the discovery; the Jacobi-line proof followed).
  The only analytic input is a fixed-dimension Weil II bound; **no
  growing-parameter monodromy is consumed.**
- **Failed route recorded**: the pointwise Salié evaluation of `T_2(1,t)`
  (predicted FC2) is FALSE — `T_2` is not angle-quantized in `t`; the
  spectrum-level route succeeded where the pointwise route failed.
- **Scope**: fixed `d = 4` (so `s = (p−1)/4 = Θ(p)`, not the boundary shape);
  one class. Classes with twists `j ∈ \{1,3\}` have `M_j` of rank ≥ 2 (three
  Gauss factors after duplication at `ρχ`) and the line-collapse no longer
  closes — the **rank obstruction** is now the precise frontier: the general
  assembly conjecture is exactly the statement that higher-rank convolution
  spectra still decorrelate. This theorem is the base case and the template.
- For the circulation doc: this gives the expert reader a fully worked
  non-trivial instance — statement, mechanism (rank-one collapse), and the
  measured constants it must generalize.

## Extensions (same day, `experiments/second_class_and_rank2.py`)

**Theorem 2 — the other `j ∈ \{0,2\}` class.** `J = (0,0,2)` vs
`J′ = (2,2,2)` (the only remaining non-paired class over `\{0,2\}` at
`d = 4`): the exact `T_0^2 = g_η^2ψ(−\tfrac1{2t}) − 2η(t)g_ηψ(−\tfrac1{4t})
+ 1` reduces `S` to three signed sixth-moment sums
`R_w = Σ_t w(t)\,T_2\overline{T_2}^3`; each is `p·`(mixed character sum on
the **fixed** 3-dim quadric `\{a^2 = b^2+c^2+d^2\}`) plus Kloosterman
corrections, whose constant-weight subvarieties (`a = ±b`, `c = ±\sqrt{-1}d`)
carry nonconstant `ψ`-phases — generic Deligne scale `O(p^{3/2})` applies,
giving `|R_w| ≤ Cp^{5/2}` and the class bound. Measured: `|R_w|/p^{5/2} ≤
2.9`, reconstruction exact 1e−13, class constant `≤ 0.37`. **The rank-one
sector of `d = 4` is now fully proved** (same classical inputs as Theorem 1).

**The rank-2 probe softens the obstruction.** For `J = (0,1,1)` vs
`J′ = (0,0,2)` — one genuinely rank-2 kernel pair `T_1^2` — the
`T_0\overline{T_0}^2` expansion (six explicit terms) reduces `S` to sums
`Σ_t w(t)\,T_1^2\overline{T_2}`. The dominant one needs `≤ Cp^2` and
**measures `≤ 0.19\,p^2`, decreasing in `p`**; all others `≤ 0.4\,p^{5/2}`;
reconstruction exact; class constant `≤ 0.21`. So the reduced moment sums of
rank-2 kernels also sit at generic Deligne scale — the per-class obstacle is
the finite classification of constant-weight subvarieties, not a new
cancellation phenomenon.

**Consequence (the fixed-`d` program).** Summing over `t` first turns *any*
class at fixed `d` into `p·`(mixed character sum on a fixed quadric
(2k−1)-fold) — so "(V) at `k = 3`, fixed `d`" is plausibly a
**theorem-schema**: finitely many classes, each a fixed-dimension Weil II
application plus a finite constant-weight-subvariety check (which is exactly
where the paired/resonant content lives). The genuinely open mathematics is
**uniformity in `d`** — the prize shape `d ∼ √p` — matching the problem
docs' original assessment, but with the fixed-`d` floor now constructive.

## Evans–Greene linearization [REFUTED] and cone vanishing [THM]

See `rank2_cone_vanishing.md`. Quadratic `{}_2F_1` does **not** reduce odd-`j`
`M_j` to rank one. Instead, for `p ≡ 5 (mod 8)`,
`Sum_t T_1^2 conj(T_2) = -g(ρ)^2 g(η)` exactly (`|·|=p^{3/2}`), by vanishing
of the projective circle sum `Sum_{u^2+v^2=1} ρ(u)ρ(v)` under 90° rotation
and `ρ(-1)=-1`. Same size for the weight `η(t)ψ(1/(4t))`.

**Other-agent template (Thm 1 Steps 4–5) on this class:** Plancherel + `T_0`
pairing is already the reduction to `R_m,R_∘,R_g,R_gg`. Spectral C–S uses the
mixed sixth moment `Σ|T_1|^4|T_2|^2 = (2+o(1))p^4 + O(p^{7/2})` (Thm C),
giving `|R_g|,|R_gg|=O(p^{5/2})`. Cone vanishing supplies `|R_m|,|R_∘|=p^{3/2}`.
**Theorem D:** class `(0,1,1)` vs `(0,0,2)` proved for all `p ≡ 5 (mod 8)`.
Open: `p ≡ 1 (mod 8)`, and uniformity in `d`.
