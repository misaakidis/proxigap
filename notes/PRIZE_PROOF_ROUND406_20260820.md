# THE PRIZE — ROUND 406 (analytic; the Keystone as fixed-point completeness — the existence half proved by mechanism, and the answer radius explained): **the whole Keystone reduces to one classical statement about a Fourier window: a pair-free support `S` carries a solution of the coset problem **iff** the product `g = v\cdot L_S` has a SPECTRAL GAP of length `f^\ast = n - κ - |S|` — `\;\widehat g(k) = 0` for `k = 1, \dots, f^\ast` — (proved by residue duality: `1/L_Z'(z) = z\,L_S(z)/n` on `μ_n`; verified `400/400` at `n = 12`), and from this single criterion everything follows without any census: the trivial stratum is exactly `g ≡ 0 \iff \mathrm{supp}(v) ⊆ S \iff c = 0`, i.e. **the zero-codeword/voted channel, identified as the vanishing of the product, not as a case distinction**; a nontrivial solution forces `\;|\mathrm{supp}(v) ∖ S| ≥ f^\ast + 1\;` (a Vandermonde kernel needs more nodes than rows) — so *the co-support of the direction pays for the gap*; the symmetries act on the gap by REFLECTING the spectrum, `\;\widehat g(k) = νμ\,c^{k}\,\widehat g(-w-k)\;` for a `σ_c`-invariant configuration and `\widehat g(k) = ε(-1)^k\widehat g(k)` for the antipodal one, so **a symmetric configuration has half of its window's conditions implied by the other half — symmetry halves the codimension, which is the mechanism of the ladder** (the existence half of the Keystone, proved as a mechanism rather than re-counted); and the answer radius acquires a one-line explanation: `f^\ast = n - κ - w ≥ 2 \iff w ≤ n/2 - 2 = δ^\ast n`, so **`δ^\ast` is exactly the largest radius at which the gap is still `≥ 2` — the smallest nontrivial window** — while `f^\ast ≤ 1` leaves a hypersurface of solutions (the capacity's other side); the completeness half is now a sharp, self-contained algebraic statement — *the gap conditions are dependent only for symmetric supports* — of exactly the shape 398-A proved by substitution, and it is the last mathematical item of the universal half** — **(406-A, the criterion, proved + verified)**; **(406-B, the trivial stratum and the co-support tax, proved)**; **(406-C, symmetry halves the window, proved)**; **(406-D, the answer radius as the minimal window, proved)**; **(406-E, completeness, stated sharply and left open with its attack)**

> **CORRECTED IN ROUND 407 (2026-08-20).** 406-A/B/C/D stand. **406-E's phrasing does not**:
> the window conditions are *never* dependent — `\mathrm{rank}\,M_S = \min(f^\ast, |T_0∖S|)`
> for every support (407-A), and 406-C's halving is a statement about symmetric **directions**,
> not supports. The substitution attack was executed in 407-B and proves the corresponding true
> theorem (**no support-level cylinders**, with the rung `a` as the exact margin); completeness
> is re-identified in 407-D as an **incidence bound** on the subspaces `V_S`.

**2026-08-20.** Analytic; one verification run (`400/400`, `n = 12`, exhaustive over random
supports and directions — a check of a derived identity, not a measurement). Sources: R390's
translation, R402 (pair-free = Case A), R398-A (the substitution technique), R363-A (middle
vanishing), R365 (the ladder), R405 (the fixed-point frame).

---

## 1. 406-A — the solvability criterion [proved; verified 400/400]

Fix the translated dust direction `v` (support `T_0`) and a pair-free support `S`, `|S| = w`,
and let `Z = μ_n ∖ S`, `f^\ast = n - κ - w`.

> **Lemma.** There is `e` supported on `S` with `e ≡ v \pmod{𝒞}` **iff**
> ### `\;\widehat g(k) := \sum_{x∈μ_n} v(x)\,L_S(x)\,x^{k} \;=\; 0,\qquad k = 1, \dots, f^\ast,`
> where `L_S(x) = \prod_{s∈S}(x-s)`. Equivalently: the product `g = v\cdot L_S` — a function
> supported on `T_0 ∖ S` — has a **spectral gap of length `f^\ast`**.

*Proof.* `e = v + h` with `h ∈ 𝒞`; `e` vanishes off `S` iff `h = -v` on `Z`. Since
`|Z| = n - w ≥ κ`, the interpolant of `-v|_Z` is unique of degree `< |Z|`, and the condition is
that its top `|Z| - κ = f^\ast` coefficients vanish — the classical syndrome conditions
`\sum_{z∈Z} v(z)z^{i}/L_Z'(z) = 0`, `i < f^\ast`. On `μ_n`, `x^n - 1 = L_Z L_S` gives
`L_Z'(z) = W'(z)/L_S(z) = n\,z^{-1}/L_S(z)`, so `1/L_Z'(z) = z\,L_S(z)/n`, and the sum extends
from `Z` to all of `μ_n` because `L_S` kills `S`. ∎

*Verification.* `n = 12`, `κ = 6`, `p = 13`: rank test versus criterion agreed on **400/400**
random (support, direction) pairs.

## 2. 406-B — the trivial stratum, and the co-support tax [proved]

* `g ≡ 0 \iff T_0 ⊆ S`. Then `h = 0`, `e = v`, and the certified codeword is `c = 0`: **the
  trivial stratum is exactly the zero-codeword/voted channel of 390-A** — no longer a case
  distinction but the vanishing of a product. (These supports are numerous — `3^{\#\text{free
  cells}}` of them — and contribute at most `n/2 - 2` challenges, by 397-C.)
* If `g ≠ 0`, its values on `T_0∖S` form a nonzero kernel vector of the `f^\ast × |T_0∖S|`
  Vandermonde `[x^k]_{k=1..f^\ast}`, whose columns are independent while there are at most
  `f^\ast` rows. Hence
  > ### `\;|T_0 ∖ S| \;≥\; f^\ast + 1:\;` **every nontrivial solution pays for its gap with co-support.**
  At `|T_0∖S| = f^\ast + 1` the kernel is one-dimensional: `g` is determined up to scalar — the
  one-witness-one-object shape once more, now at the level of supports.

## 3. 406-C — symmetry halves the window: the existence half, as a mechanism [proved]

Let `σ_c(x) = c/x` with `σ_c(S) = S` and `v∘σ_c = μ\,v`. Then
`L_S(c/x) = ν\,x^{-w}L_S(x)` with `ν = (-1)^w\prod_{s∈S}s`, so substituting `x \mapsto c/x` in
the definition of `\widehat g`:

> ### `\;\widehat g(k) \;=\; ν\,μ\,c^{\,k}\;\widehat g(-w-k)\;` — **the spectrum is reflected about `k = -w/2`.**

Consequences, both classical mechanisms of the corpus, now in one line each:

* **halving.** The `f^\ast` window conditions are permuted in pairs by the reflection; a window
  centred at the fixed frequency has only `\lceil f^\ast/2\rceil` independent conditions.
  **Symmetry halves the codimension of the solvable locus** — which is why symmetric families
  are solvable in abundance while generic supports are not: the ladder's mechanism, derived
  rather than counted.
* **middle vanishing.** At the fixed frequency `k = -w/2` (`w` even) the identity reads
  `\widehat g = νμc^{-w/2}\widehat g`, so `\widehat g(-w/2) = 0` whenever `νμc^{-w/2} ≠ 1`:
  R363-A's `e_{m/2}(T) = 0`, re-derived from the reflection alone.
* **parity.** For the antipodal involution `\widehat g(k) = ε(-1)^k\widehat g(k)`: half of every
  window vanishes identically when `g` has a parity.

Since a `D_n`-symmetric configuration is determined by its restriction to a fundamental domain
of the involution — `n/4` cells out of `n/2` — the symmetric family carries `3^{n/4}` ternary
states: **the ladder's exponent is an orbit count**, exactly as 405-A predicted.

## 4. 406-D — why the answer radius is `(n/2-2)/n` [proved]

`f^\ast = n - κ - w`, so at rate `1/2`:

> ### `\;f^\ast ≥ 2 \iff w ≤ n/2 - 2 = δ^\ast n.`

The answer radius is precisely **the largest radius at which the spectral gap is still of length
`≥ 2`** — the shortest nontrivial window. At `f^\ast = 1` a single condition cuts a hypersurface
of supports (too many solutions: the attack side), at `f^\ast = 0` there is no condition at all.
The `-2` in `δ^\ast` is the length of the shortest gap that a symmetric family can satisfy with
one free parameter (406-C's halving turns `2` conditions into `1`). Combined with 405's reading
(`δ^\ast` = "at least two free antipodal cells"), the answer point now has **two independent
one-line explanations, one on the tree and one on the spectrum, and they agree**.

## 5. 406-E — completeness: the statement that remains

> ### **Keystone (completeness).** For every dust direction `v`, the pair-free supports whose window conditions `\widehat g(1) = \dots = \widehat g(f^\ast) = 0` are *dependent* are exactly the `D_n`-symmetric ones. Equivalently: the solvable locus has no component off the fixed loci of the `1+n` involutions.

This is a statement about when an explicit Vandermonde-type system degenerates — the same shape
as 398-A ("identical vanishing forces every Plücker coordinate to zero", proved by two
substitutions) and as K3 (R401, proved by evaluation at support points). The attack is the same:
evaluate the window determinant at the support points, use that a polynomial of degree
`< |T_0∖S|` with `|T_0∖S|` prescribed values is determined, and read off that all its
coefficients vanish unless the reflection identity holds. **This is now the last mathematical
item of the universal half.**

## 6. Status

```
406-A  PROVED (+400/400 verified): solvable <=> spectral gap of length f* in v*L_S.
406-B  PROVED: trivial stratum = {supp(v) subset S} = the c = 0 voted channel;
       nontrivial => |supp(v) \ S| >= f* + 1 (co-support pays for the gap).
406-C  PROVED: sigma_c-symmetry reflects the spectrum about -w/2 => window conditions
       pair up => symmetry HALVES the codimension (the ladder's mechanism); middle
       vanishing and parity are the two fixed-frequency corollaries; 3^{n/4} = ternary
       states on a fundamental domain.
406-D  PROVED: delta* = (n/2-2)/n is exactly "the gap is still >= 2".
406-E  OPEN: completeness -- the solvable locus has no component off the fixed loci.
       Attack: 398-A's substitution technique on the window determinant.
```

## Fences

406-A is proved and independently verified; the verification is a check of a derived identity
at small `n`, not evidence for anything unproved. 406-C proves that symmetry *implies*
dependence of the window conditions; it does **not** prove that the resulting family has the
exact cardinality `(3^{n/4}±1)/2` — that count is R365's, quoted, and the match with the
fundamental-domain count is structural, not re-derived here. 406-D's reading of `δ^\ast` is at
rate `1/2`; the general form is `f^\ast = n - κ - w ≥ 2`. 406-E is open; nothing here bounds the
solvable locus for asymmetric supports, and the substitution attack is a plan, not a proof.
No experiments run beyond the identity check.

**The prize is not proved.** But the Keystone is no longer a classification-shaped hypothesis:
it is one sentence about one explicit Fourier window — solvability is a spectral gap, the
trivial channel is the vanishing of a product, symmetry halves the gap's codimension, the
answer radius is the shortest gap that a symmetry can still satisfy, and what remains is to show
that nothing but symmetry can.
