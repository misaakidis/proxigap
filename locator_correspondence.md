# The locator correspondence: max-fiber = RS list size, with equality

*2026-07-19. Supplies the theorem behind `properties_of_V.md` property 6, which was
tagged [PROVED] on measurement evidence only (`6=6, 15=15, 22=22`,
`experiments/fiber_word_visibility.py`) with its load-bearing ingredient — the
locator correspondence `f = −S_z` — unstated. It is a short interpolation argument;
here it is, in full. This is the bridge that transfers (V)'s ℓ∞ consequence to the
list grand challenge, so it should not rest on three data points.*

## Setup

Let `D ⊆ 𝔽_p` be any evaluation domain with `|D| = s` (for the prize, `D = μ_s`).
Fix `m ≤ s` and `w ≥ 1`, and set `k := m − w`, assumed `≥ 1`. Write
`P_{<k}` for polynomials of degree `< k`, and

```
RS[𝔽_p, D, k] = { (R(a))_{a∈D} : R ∈ P_{<k} },
σ_M(x) := ∏_{a∈M} (x − a)   (M ⊆ D),
E_w(M) := (e_1(M), …, e_w(M)).
```

For `z ∈ 𝔽_p^w` define the **locator prefix** — the canonical degree-`m` monic
polynomial carrying `z` in its top `w` coefficients and nothing below:

```
T_z(x) := x^m + Σ_{j=1}^{w} (−1)^j z_j x^{m−j},
```

and the **received word**

```
f_z : D → 𝔽_p,     f_z(a) := −T_z(a).
```

Let `agr(c, f) := #{a ∈ D : c(a) = f(a)}`.

## Theorem (locator correspondence)

> The map `M ↦ R_M := σ_M − T_z` is a **bijection**
> ```
> { M ⊆ D : |M| = m, E_w(M) = z }  ⟷  { R ∈ P_{<k} : agr(R, f_z) ≥ m },
> ```
> and every `R` in the right-hand set satisfies `agr(R, f_z) = m` exactly.
> Consequently, with `δ` defined by `(1−δ)s = m`,
> ```
> X_z = | L(f_z, δ) |     — the fiber count IS a list size, with equality.
> ```

### Proof

**Well-defined.** Let `|M| = m` and `E_w(M) = z`. By Vieta, `σ_M` is monic of degree
`m` with coefficient `(−1)^j e_j(M) = (−1)^j z_j` at `x^{m−j}` for `1 ≤ j ≤ w` —
exactly the coefficients of `T_z`. Hence `R_M := σ_M − T_z` has all coefficients at
`x^m, x^{m−1}, …, x^{m−w}` equal to zero, so
`deg R_M ≤ m − w − 1 = k − 1`, i.e. `R_M ∈ P_{<k}`: a codeword. For `a ∈ D`,
```
R_M(a) = σ_M(a) − T_z(a) = σ_M(a) + f_z(a),
```
so `R_M(a) = f_z(a) ⟺ σ_M(a) = 0 ⟺ a ∈ M`. Therefore `agr(R_M, f_z) = |M| = m`.

**Injective.** `R_M` determines `σ_M = T_z + R_M`, whose root set in `D` is `M`.

**Surjective, and the agreement is exactly `m`.** Let `R ∈ P_{<k}` with agreement set
`S := {a ∈ D : R(a) = f_z(a)}`, `|S| ≥ m`. Put `Q := T_z + R`. Since
`deg R ≤ k − 1 = m − w − 1 < m` and `T_z` is monic of degree `m`, `Q` is monic of
degree `m`. For `a ∈ D`,
```
Q(a) = T_z(a) + R(a) = R(a) − f_z(a),
```
so `Q(a) = 0 ⟺ a ∈ S`. Thus `Q` has at least `|S| ≥ m` roots; being monic of degree
`m` it has at most `m`, so `|S| = m` and `Q = ∏_{a∈S}(x − a) = σ_S`. Since
`deg R < m − w`, `Q` and `T_z` agree in the coefficients at `x^{m−1}, …, x^{m−w}`,
whence `E_w(S) = z`. So `S` lies in the fiber and `R = σ_S − T_z = R_S`. ∎

## Remarks

1. **Equality, both directions, no slack.** Every fiber member yields a codeword at
   agreement exactly `m`, and every codeword at agreement `≥ m` yields a fiber
   member. So an ℓ∞ bound on fibers transfers to a worst-case RS list bound verbatim,
   and conversely a list lower bound is a fiber lower bound. This is what makes (V)'s
   ℓ∞ face hit the list grand challenge with no loss.

2. **Domain-agnostic.** The proof uses only that `D` is a set of `s` distinct points
   of `𝔽_p`; the subgroup structure of `μ_s` is irrelevant *here*. Smoothness enters
   in the *arithmetic* of `E_w` on `μ_s` (the condensate, the energies), not in the
   correspondence.

3. **Dictionary.** `k = m − w`, consistent with the settled convention
   (`w = m − k`, not `n − k`). Nondegeneracy needs `k ≥ 1`, i.e. `m > w`; the
   evaluation map `P_{<k} → 𝔽_p^D` is injective since `k ≤ m ≤ s`.

4. **The hard `z` are the hard words.** The correspondence is uniform in `z`, so the
   condensate fibers (large `X_z`) are exactly the received words `f_z = −T_z` with
   large lists. "Which `z` is extremal" (`properties_of_V.md` property 12: not always
   `z = 0`) is therefore also the statement of which received word is worst-case.

## Status

`properties_of_V.md` property 6 may now stand as **[PROVED]**, citing this note
rather than the three measured coincidences (which remain a valid check of it:
`6=6, 15=15, 22=22` at `s/√p = 1.00`).

A natural Lean target: the repo already has `RSCode`, `listSize`, and
`RSCode_agreement_le` (`Proxigap/Bracket.lean`) plus the `E_w` side
(`Proxigap/Rigidity.lean`), so this bijection is formalizable with existing
machinery — the degree bookkeeping above is the whole content.
