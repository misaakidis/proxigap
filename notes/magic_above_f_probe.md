# Magic above the `f=1` fence: extension-domain probe

*2026-07-24. Reopened Q↑ from `dimension_above_magic.md`. Required context:
`f_vs_transversal_T_probe.md`, `incomplete_splitting_delineation.md` §§1–4,
`circle_ecfft_domains.md` §§0–1, and
`heterogeneous_holographic_vs_our_crystals.md` §3. Script:
`experiments/magic_above_f_check.py`. Tags: [EXACT], [MEASURED],
[LITERATURE], [FENCE].*

## 0. Verdict — **[NO: `f` / `|Ū|` is not a magic predictor]**

The first non-vacuous extension-domain atoms all satisfy the same monomial
power-sum analogue of Krishna--Tillich triorthogonality:

| atom | field and residue degree | `|Ū({1,…,r})|` | algebraic magic check |
|---|---|---:|---|
| control `(n,p)=(8,17)` | `F_17`, `f=1` | 2 | PASS, `ε=8` |
| delineation `(16,3)` | `F_81`, `f=4` | 12 | PASS, `ε=1` |
| circle `(8,7)` | `F_49`, `f=2` | 4 | PASS, `ε=1` |

Here `r=floor((n-1)/3)`, `H1=[1]`, `H0=[x,…,x^r]`, and `Ū` is the
`×p` closure of the nonconstant monomial degrees.  Thus increasing closure
size is compatible with the property, but the same construction passes at
`f=1,2,4`; it neither tracks nor is selected by `f`.  The reason is exact:
the check is controlled by exponent sums modulo `n`, while Frobenius closure
is an extra operation on a *defining set*.

**Verdicts.**
- **[MEASURED / NO correlation in these atoms]** `f=1,2,4` all pass.
- **[EXACT / defining-set dependence]** Schur/Minkowski criteria depend on
  actual chosen spaces/defining sets, not their orbit-size summary.
- **[FENCE]** this does not establish an `F_p`-rational CSS-T code from
  `F_{p^f}` coordinates, and it does not transfer a list-decoding gain to
  magic availability.

## 1. What the experiment actually proves

For `μ_n⊂F_q^×`, `p∤n`, the root-of-unity identity holds in every extension:

```text
Σ_{x∈μ_n} x^e = 0  if n∤e,     and = n·1_Fq if n|e.
```

Consequently, when `3r<n`, every distinct pair/triple of rows
`1,x,…,x^r` has zero componentwise-product sum, every `H0` row has zero
quadratic norm, and the logical row has cubic coefficient
`ε=Σ_x 1=n mod p`.  This proof contains no `f`: the extension only supplies
the roots.  The new script implements finite-field polynomial arithmetic and
checks all sums directly.

For the required `(16,3,4)` atom it uses
`F_81=F_3[t]/(t^4+t+2)`, and checks `H=[1,x,…,x^5]`.  The corresponding
Frobenius closure of `{1,…,5}` has size 12.  For the circle it uses
`F_49=F_7[t]/(t^2+1)`, where `8|7+1`; this is the `F_{p²}` (extension-qudit,
Frame A) check, not its deployed `F_p`-rational Frame B.

The `f=4` delineation example has a real closure gain for syndrome collisions;
the circle's `p≡-1 (mod n)` closure is degenerate for *rational collision
data* (free conjugation), as `circle_ecfft_domains.md` §1.5 explains.  Neither
fact changes the raw monomial power-sum calculation above.  This contrast is
direct evidence against compressing magic behavior to `|Ū|`.

## 2. Literature scope [LITERATURE]

- **Krishna--Tillich (2019), arXiv:1811.08461.** Their triorthogonal
  construction and transversal cubic `U_{1,3}` are for **prime-dimensional**
  qudits and RS codes over `F_p`; their RS condition is a star-product
  condition.  It is not a theorem for the odd extension field `F_81`.
- **Camps-Moreno et al. (2024), arXiv:2312.17518, Thm. 4.8.** For **binary**
  cyclic CSS-T pairs with cyclotomic-coset defining sets,
  `I2⊆I1` and `0∉I1+I1+I2` characterize CSS-T.  It proves precisely that the
  full Minkowski structure matters; it is not an odd-`p` or `F_81` theorem.
- **Postema--Conca--Ravagnani (2025 preprint), arXiv:2507.17611.** This gives
  a physical CSS-T formulation over **binary extensions** `F_{2^s}` using
  absolute traces, with criterion
  `tr(C1)⋆tr(C1)⊆tr(C2)^⊥`.  It is relevant evidence that extension-field
  CSS-T needs trace-aware conditions, but it does not cover odd `F_{3^4}`.

I found no cited result here that turns an arbitrary odd-prime-power
extension-field monomial check into the Krishna--Tillich gate theorem, nor one
that equates a Frobenius closure-size/list-decoding invariant with magic.
Subfield subcodes and trace codes are standard CSS inputs, but taking them
changes the coordinatewise product and requires a separate, trace-aware gate
analysis.

## 3. Why rationalization is not automatic [FENCE]

Choose an `F_p` basis of `F_{p^f}` and expand each extension symbol into `f`
prime symbols.  This is a linear coordinate expansion, but it does **not**
preserve the coordinatewise multiplication used by the displayed
triorthogonality equations.  Therefore the `F_81` PASS is not a claim of a
ternary CSS code with a transversal prime-qutrit `U_{1,3}`; similarly the
circle PASS is not a Circle-STARK `F_7` CSS-T result.  A concrete trace or
subfield-subcode CSS pair, a physical gate, and its induced trace polynomial
must be specified first.

Also keep the two coset notions separate:

```text
p-Frobenius cosets / Ū: defining-set closure for F_p-rational constraints.
μ_d0 cosets:             root-of-unity block structure in crystal forms.
```

They are not interchangeable, and no result above says a delineation
list-gain is equivalent to a transversal-gate gain.

## 4. Answer to Q↑

At the extension-field **evaluation** level, the simplest RS/monomial
Schur-cubic condition is independent of `f` once `μ_n` exists; `f` merely
allows the domain.  At the cyclic/subfield-subcode level, Frobenius orbits can
enter because defining sets must be closed, but the relevant condition is the
whole Schur/Minkowski/trace structure.  So the correct sequel is not “does
`f` govern magic?” but:

> For a specified trace/subfield CSS family, how does Frobenius closure
> constrain the trace-star-product condition, and can two defining sets with
> the same `f` and `|Ū|` have opposite gate verdicts?

That is open after this probe; it is a construction-dependent question, not a
residue-degree law.

## References

- A. Krishna and J.-P. Tillich, *Towards Low Overhead Magic State
  Distillation*, PRL 123, 070507 (2019), arXiv:1811.08461.
- E. Camps-Moreno et al., *An algebraic characterization of binary CSS-T
  codes and cyclic CSS-T codes*, QIP (2024), arXiv:2312.17518.
- J. J. Postema, F. Conca, and A. Ravagnani, *CSS-T Codes over Binary
  Extension Fields and their Physical Foundations* (2025 preprint),
  arXiv:2507.17611.
