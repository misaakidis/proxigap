# A subgroup-points-on-a-conic problem (for a Stepanov / additive-combinatorics expert)

*A self-contained problem whose resolution closes the `w=2` slice of the
Reed–Solomon list-decoding challenge of Arnon–Boneh–Fenzi (ePrint 2026/680) on a
smooth (FFT) evaluation domain. It is a single, classical statement about
multiplicative-subgroup points on one fixed conic. 2026-07-20. Full derivation
and code: `notes/targetE_*`, `experiments/targetE_conic_stepanov.py`.*

## The problem

Let `p` be a prime, `s ∣ p−1`, `d = (p−1)/s`, and `μ_s ⊂ 𝔽_p^×` the subgroup of
order `s`. For `(u,v) ∈ 𝔽_p²` consider the conic

  `C_{u,v}: \quad r² + r r' + r'² − u(r + r') + v = 0`

and its number of subgroup points `N(u,v) := \#\big(μ_s×μ_s \,\cap\, C_{u,v}\big).`

> **Problem.** Show that, in the range `s ≍ \sqrt p` (equivalently `d ≍ \sqrt p`),
> `\displaystyle \max_{(u,v)\in𝔽_p^2} N(u,v) = O(1),` an absolute constant.

The leading form `r²+rr'+r'²` (discriminant `−3`) is **fixed**; only the linear
part varies with `(u,v)`. The conic is smooth and absolutely irreducible for
`(u,v)` outside an explicit `1`-dimensional degenerate locus.

## Why it is not automatic, and what is proved

- **Density heuristic.** `C_{u,v}` has `p ± O(\sqrt p)` points over `𝔽_p`; a random
  set of that many points would meet `μ_s×μ_s` in `≈ p\cdot(s/p)^2 = s^2/p ≍ 1`
  points at `s≍\sqrt p`. So `O(1)` is the expected truth. **Measured:**
  `\max_{u,v}N(u,v) ≤ 18` (i.e. `≤ 3` "triple" fibres) for every FFT size
  `s = 2^v`, `v = 4,\dots,9` (`s = 16` through `512`), over the whole prize window
  `p∈[\tfrac12 s^2, 4s^2]` — a `32\times` range in `s` with **no growth**, tracking
  the density `\approx 6 s^2/p`.
- **Never adapted.** A conic can carry `∼ s` subgroup points only if it is a
  multiplicative translate of a subtorus, i.e. (in degree `2`) the hyperbola
  `rr' = c`. Since `C_{u,v}` always has the `r^2, r'^2` terms, it is **never** of
  that form: the `∼ s`-point mechanism is structurally absent. (Consistently, the
  only regime where `N` is large is `d = 2`, `μ_s` = the quadratic residues, where
  `s^2/p ≍ s` is large by **density**, not adaptedness — excluded here.)
- **Weil gives only `\sqrt p`.** Parametrising `C_{u,v}` rationally and expanding
  `1_{μ_s}` into the `d` characters trivial on `μ_s`,
  `N(u,v) = \tfrac{s^2}{p} + O(\sqrt p)` — the density main term plus a Weil error
  that, at `s≍\sqrt p`, **dominates** it (`\sqrt p` vs `1`). So Weil proves only
  `N(u,v) = O(\sqrt p)`, i.e. `O(s)`. Beating `\sqrt p \to s^2/p` on this fixed
  conic is exactly the crux.

**This is a Stepanov-shaped statement:** `N(u,v) = \#\{t∈ℙ^1 : r(t),r'(t)∈μ_s\}`
for two degree-`2` rational functions `r,r'` (a rational parametrisation of the
conic) — two simultaneous `d`-th-power conditions along `ℙ^1`. Stepanov's
auxiliary-polynomial method is built to beat Weil for such counts.

## What each level of result buys

| bound on `\max_{u,v}N(u,v)` | consequence for the list-decoding moment `R_3` |
|---|---|
| `O(\sqrt p) = O(s)` (Weil, **known**) | `R_3 ≤ C s^4` — one factor `\sqrt p` above the truth |
| `O(s^{2/3})` (Stepanov/HBK-shape) | `R_3 ≤ C s^{11/3}` — **first bound past the wall** |
| `O(1)` (**the target**) | `R_3 ≤ C s^3`, i.e. `R_3 ≍ D_3` — closes `w=2` |

Here `R_3 = \#\{(a,b)∈μ_s^{6} : \sum a_i=\sum b_i,\ \sum a_i^2=\sum b_i^2\}` is the
third additive-energy count of `μ_s` lifted to the moment curve `\{(r,r^2)\}`, and
`D_3 = 6s^3+O(s^2)` is its diagonal. The reduction is exact:
`R_3 ≤ 6(\max_{u,v}N(u,v))\,s^3` (each `N(u,v)/6` bounds the number of size-`3`
multisets in `μ_s` with elementary symmetric data `(u,v)`; over `ℂ` there is at
most one, so the count is a purely mod-`p` phenomenon). `R_3 ≤ C s^3` is the
`O(1)`-constant form of the list-size bound the prize needs — the tilted-Halász
assembler tolerates the constant.

## Reductions in the other direction (why this is the right object)

- `R_3 = D_3 + \mathrm{excess}`, and `\mathrm{excess}` counts pairs of size-`3`
  subsets of `μ_s` with equal power sums `p_1, p_2` — the mod-`p` failure of the
  unit-circle rigidity `\bar a = a^{-1}` (which forces uniqueness over `ℂ`). No
  subgroup descent (the collisions generate all of `μ_s`) and no archimedean
  height gap (the relevant cyclotomic differences have norm `≤ 6^{s/2} ≫ s^2`),
  so the difficulty is genuinely at the full-group, prime-specific scale.
- Two independent methods — this elementary/Weil bound and an `ℓ`-adic monodromy
  route — both stop exactly one factor `\sqrt p` short, which is why the sharp
  cross-term cancellation (equivalently `N(u,v)=O(1)`) is the load-bearing open
  statement.

## Concrete asks

1. **Prove `N(u,v) = O(s^{2/3})`** (or any `o(s)` at `s≍\sqrt p`) for the
   non-degenerate `C_{u,v}` — the first pass beyond Weil; already implies the
   first list bound past the Johnson-to-capacity wall on smooth domains.
2. **Prove `N(u,v) = O(1)`**, using the specific structure of the fixed
   discriminant-`−3` symmetric conic if a generic Stepanov bound stalls.
3. **Or** exhibit a family `(u,v)`, `s ≍ \sqrt p`, with `N(u,v) → ∞` — which would
   refute the `O(1)` form and force the weaker exceptional-set formulation.

## Pointers

- S. Stepanov; W. Schmidt, *Equations over Finite Fields* (character sums via
  Stepanov). D. Heath-Brown, S. Konyagin (subgroup additive energy).
- Cochrane–Pinner; García–Voloch (points of curves in multiplicative subgroups).
- Bourgain–Glibichuk–Konyagin, Shkredov (sum–product / higher-energy for
  subgroups). Corvaja–Zannier (subgroups and curves, the `O(1)` philosophy).
- Context: `notes/targetE_conic_stepanov.md` (the exact wall), `open_problem.md`
  and `cover_note.md` (how this sits inside 680).
