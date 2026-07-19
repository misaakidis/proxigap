# Theorem D′: the rank-2 class unconditionally over p ≡ 1 (mod 4)

*2026-07-19. Closes the `[OPEN] p ≡ 1 (mod 8)` row of
`rank2_cone_vanishing.md` §3. Verified in
`experiments/rank2_p1mod8_closure.py` (predictions W0–W5 in-file; all
identities exact to 1e−12).*

## Statement

For every `p ≡ 1 (mod 4)`, `d = 4`, and the non-paired class `J = (0,1,1)`,
`J′ = (0,0,2)`:

  `|\langle C3_J, C3_{J'}\rangle| \le C\,p^6\,(p−1)^{5/2}`,

with an absolute constant (measured class constants ≤ 0.64 across
`p ≡ 1 (mod 8)` up to 449). No residue-class hypothesis: the exact
evaluations of `rank2_cone_vanishing.md` (which need `ρ(−1) = −1`, i.e.
`p ≡ 5 (mod 8)`) are replaced by two classical bounds that hold in both
classes and are all the assembly requires.

## The two lemmas

**Lemma 1 (circle Weil).** `S_{\mathrm{circle}} = \sum_{u^2+v^2=1}ρ(u)ρ(v)
= \sum_{m}ρ\big(f(m)\big)` with `f(m) = 2m(1−m^2)/(1+m^2)^2` (rational
parametrization; `ρ(u)ρ(v) = ρ(uv)`; the uncovered point and excluded `m`
contribute 0 — identity verified exact). The divisor of `f` has orders
`(1,1,1;2,2;1)` at `\{0, ±1; ±i; ∞\}`, none divisible by 4, so `f` is not a
4th power and **Weil for character sums of rational functions** gives

  `|S_{\mathrm{circle}}| \le 5\sqrt p`  (measured `≤ 3.42\sqrt p`).

With the residue-free cone identity `R_∘ = p\,S_{\mathrm{cone}} −
g(ρ)^2g(η)`, `S_{\mathrm{cone}} = −S_{\mathrm{circle}}` [verified at both
residue classes; `S_{\mathrm{cone}} = 0` re-confirmed at `p ≡ 5`]:

  `|R_∘| \le (5+o(1))\,p^{3/2}` for all `p ≡ 1 (mod 4)`.

**Lemma 2 (exact Salié expansion of the weighted sums).** The `t`-sums in
`R_m, R_g` are Salié sums, and Salié's evaluation
`\sum_t η(t)ψ(αt+β/t) = η(α)\,g_η \sum_{(2v)^2 = 4αβ} ψ(2v)` [calibrated W0]
is exact, giving — with no error term —

  `R_m = g_η\,(S_{\mathrm{cone}} + Q)`, `R_g = g_η\,(S_{\mathrm{cone}} + Q')`,

  `Q = \sum_{x≠0}\ \sum_{a^2+b^2 = c^2+x^2} ρ(ab)\,η(c)\,ψ(a+b−c+x)`,
  `Q' = \sum_{x≠0}\ \sum_{a^2+b^2+x^2 = c^2} ρ(ab)\,η(c)\,ψ(a+b−c+x)`

[both identities verified to 1e−12 at both residue classes]. `Q, Q'` are
complete mixed character sums on **fixed** quadric 3-folds in `𝔸^4` with
nondegenerate additive phase off the (measure-zero, phase-nonconstant)
degenerate loci — the same Weil II input as Theorem 1's `W_{\mathrm{off}}`
and Theorem C:

  `|Q|, |Q'| \le C\,p^{3/2}`  (measured `≤ 0.5\,p^{3/2}` and `≤ 2.1\,p^{3/2}`).

Hence `|R_m|, |R_g| \le C\,p^2` — in fact `O(p^2)` with the `√p` from `g_η`,
one full power better than the spectral-C–S `O(p^{5/2})` used before, and
covering the `p^{1.5}`-weighted `R_m` slot in the assembly with room.

## Assembly

In the reconstruction `S = (p−1)^5\,\mathrm{Expr}` (`second_class_and_rank2.py`),
the coefficient–size ledger is now, for all `p ≡ 1 (mod 4)`:

| sum | bound | source | coefficient | contribution |
|---|---|---|---|---|
| `R_m` | `Cp^2` | Lemma 2 | `∼ p^{3/2}` | `Cp^{7/2}` |
| `R_∘` | `Cp^{3/2}` | Lemma 1 | `∼ p` | `Cp^{5/2}` |
| `R_g` | `Cp^2` | Lemma 2 | `∼ p^{1/2}` | `Cp^{5/2}` |
| `R_{gg}` | `Cp^{5/2}` | spectral C–S + Thm C | `∼ p` | `Cp^{7/2}` |

Total `|\mathrm{Expr}| ≤ Cp^{7/2}`, i.e. `|S| ≤ C\,p^6(p−1)^{5/2}`. ∎

Measured class constants (`p ≡ 1 (mod 8)`): 0.40, 0.04, 0.45, 0.64, 0.14,
0.34, 0.12, 0.13 at `p = 17…449` — bounded, no growth. Two registered
prediction bands were slightly exceeded (W1: 3.42 vs 2.5; W5: 0.64 vs 0.5)
— constant-level misses only, recorded honestly; no exponent drift.

## Status after this note

- **Theorem D′**: the rank-2 class `(0,1,1)` vs `(0,0,2)` holds for all
  `p ≡ 1 (mod 4)` — the residue hypothesis is gone.
- The **d = 4, k = 3 proof kit is now four tools**, each classical: rank-one
  collapse (HD duplication + exact Jacobi line-collapse), cone
  identity + circle Weil, exact Salié expansion onto fixed quadrics +
  Weil II, spectral C–S + moment bounds. Every tool is residue-class-free
  except the *exact* evaluations (which remain a bonus at `p ≡ 5 (mod 8)`).
- Remaining at `d = 4`: the finitely many other non-paired classes (same
  kit; the theorem-schema of `first_class_theorem.md`), then the write-up.
- The prize gap is unchanged and unique: **uniformity in `d ∼ √p`**.
