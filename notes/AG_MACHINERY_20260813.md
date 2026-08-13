# THE ALGEBRAIC GEOMETRY OF THE GAP — objects, morphisms, and the statements to prove
**2026-08-13.** Invented mathematics for the count `V^{gap} ∩ H^j` at `h > 1` in the
small-subgroup regime. Not a theorem and not a literature review. The identification
(`AG_KNOTS`, `THINK_ag`) named a missing theorem past curves; this note *writes the theorem
down*, with the schemes it lives on and the degree that actually appears. Dictionary into
existing objects: Theorem A = §3, Theorems V/W = contact with the special fibre (§1.3),
S-B″ = flatness of `𝒯` away from 2 (§10), fold-balance = the residual-jet estimate (§6).

Status tags: **[DEF]** a definition; **[PROVED]** already in the corpus, restated here as
geometry; **[ELEM]** elementary and not yet written into Lean; **[CONJ]** the prize-facing
statement; **[TRY]** a lemma whose proof is the next actual work.

---

## 0. The count, as a scheme-theoretic fibre

Fix `n = 2^b`, integers `1 ≤ h < j ≤ n`, and a prime `p ≡ 1 (mod n)` (so `μ_n ⊂ 𝔽_p^×`).
Write `H := μ_n(𝔽_p)`. For `A ⊂ H` of size `j` let `p_k(A) := Σ_{a∈A} a^k` and
`Φ_h(A) := (p_1(A), …, p_h(A)) ∈ 𝔽_p^h`. The object to bound is

```text
    N(p; n, j, h)  :=  #{ A ⊂ H : |A| = j,  Φ_h(A) = 0 }.
```

The crystal contribution `N_cryst` is known in closed form (Theorem A + the rung count).
The prize is a bound on the residual `N − N_cryst`. Everything below is a geometric
construction of that residual, and a Stepanov machine that can see it without paying
degree `j`.

---

## 1. The arithmetic family, and the configuration scheme  **[DEF]**

### 1.1 The cyclotomic scheme

Let `X_n := Spec ℤ[x]/(x^n − 1) → Spec ℤ`. As in `CLASSIFICATION` §2.2:

- generic fibre = `n` distinct points (`μ_n` over `ℚ̄`);
- fibre over a split prime `p ≡ 1 (mod n)` = `n` distinct `𝔽_p`-points = the evaluation
  domain `H`;
- fibre over 2 = the fat point `(x − 1)^n`, multiplicity `n`.

Let `S := Spec ℤ[1/n]`. Over `S` the morphism `X_n → S` is finite étale of rank `n`.
(We invert `n`, not just 2: at primes dividing `n` the fibre is not étale and Hilbert
schemes of length-`j` subschemes mix nilpotents with reduced points. The prize primes
are split, so they live over `S`.)

### 1.2 Configurations

Let `C_{n,j} → S` be the open of the relative Hilbert scheme `Hilb^j(X_n / S)` consisting
of **étale** length-`j` subschemes — equivalently, the scheme of unordered `j`-tuples of
distinct sections of `X_n`. Over `S` this is finite étale of rank `C(n, j)`: a geometric
point of `C_{n,j}` over a split prime `p` *is* a subset `A ⊂ H` of size `j`.

The `S_j`-quotient `X_n^j / S_j` is the same object on the complement of the big
diagonal; we work with `C_{n,j}` so that the structure sheaf `𝒪_Z` of a point `Z` is
available (needed for the characteristic polynomial in §2).

### 1.3 Contact with the special fibre  **[PROVED, Theorems V/W]**

The fibre of `X_n` over `(2)` is a fat point of multiplicity `n`. For a section `Z` of
`C_{n,j}` defined over `ℤ[ζ_n]`, the intersection multiplicity of `Z` with this fat
point, read in the uniformizer `π = 1 − ζ_n`, is exactly `v_2(d_1(A))`. Theorem V is
the computation of that multiplicity; Theorem W is its price list in support of the
fold. These are statements about the *special* fibre. The rest of this note is about
the *split* fibres. The two talk only through the crystal (§3).

---

## 2. The moment morphism, and the incidence scheme `𝒯`  **[DEF]**

### 2.1 Characteristic polynomial, Newton, logarithm

For `Z ∈ C_{n,j}` let `χ_Z(t) := det(t − x | 𝒪_Z) ∈ 𝒪_S[t]` — monic of degree `j`,
roots the support of `Z`. Write

```text
    χ_Z(t) = t^j − e_1(Z) t^{j−1} + ⋯ + (−1)^j e_j(Z),
```

and let `p_k(Z)` be the power sums of the roots. For `p > h` the truncated logarithm
of `UNIFICATION` §1 is an isomorphism of `S`-groups

```text
    log :  1 + t · 𝒪_S[t]/(t^{h+1})   ≅   𝔾_a,S^h,
```

and `Φ_h(Z) := (p_1(Z), …, p_h(Z))` is the composition of `Z ↦ ∏_{a∈Z}(1 − a t)` with
`log`. In particular `Φ_h = 0` if and only if `e_1(Z) = ⋯ = e_h(Z) = 0` (Newton, `h!`
invertible). Both presentations will be used: power sums for the fold (§5), Vieta for
contact at `∞`.

### 2.2 The incidence scheme

```text
    Φ_h :  C_{n,j}  →  𝔸^h_S,     𝒯_{n,j,h}  :=  Φ_h^{−1}(0).
```

A geometric point of `𝒯` over a split prime `p` is a `j`-subset `A ⊂ H` with
`Φ_h(A) = 0`. Thus `N(p; n, j, h) = # 𝒯(𝔽_p)`.

`𝒯` is a closed subscheme of a finite étale `S`-scheme, hence finite over `S`. It is
cut by `h` equations. Those equations are **not** of degree `j`:

> **Lemma D (defining degrees).**  **[ELEM]**
> On `C_{n,j}` (or on `𝔾_m^j` before quotienting), `p_k` is a regular function of
> weighted degree `k`. So `𝒯` is a complete intersection of type `(1, 2, …, h)` in
> the torus, *before any elimination*. The Bézout number of a generic such complete
> intersection is `h!`, independent of `j`.

This is the correction to `THINK_ag` §2. The degree that explodes with `j` is the
*elimination* degree of a plane-curve model (§4), not the defining degree of `𝒯`.
A Stepanov argument that runs on `𝒯` itself, or on a fold of `𝒯`, pays `h!` (or a
power of `h`), not `j^{O(1)}`. At the prize, `h` is a few thousand and `j ∼ 2^{19}`;
`h!` is still unusable as a point-count, but it is the right *shape* of the degree,
and it drops under the fold (§5–6).

### 2.3 Contact at `∞`  **[DEF, restates CLASSIFICATION §2.3]**

The vanishing `e_1 = ⋯ = e_h = 0` is equivalent to: the rational function
`z_Z(t) := t^{j−s} χ_Z(t)` (up to the usual RS window) has contact of order `h` with
the monomial `t^s` at `∞ ∈ ℙ^1`. Reed–Solomon membership *is* this contact. The
incidence scheme is the locus of configurations with prescribed contact at `∞`.

---

## 3. Crystal = Kummer pullback  **[PROVED, Theorem A, scheme-theoretic form]**

Let `M = 2^ν` divide `n`. The Kummer isogeny `[M] : 𝔾_m → 𝔾_m`, `x ↦ x^M`, restricts
to a finite étale map `X_n → X_{n/M}` over `S`, kernel `μ_M`. Pullback of a length-`r`
étale subscheme `B ⊂ X_{n/M}` is a length-`r M` étale subscheme `A = [M]^{−1}(B) ⊂ X_n`.

> **Proposition A (crystal = pullback).**  **[PROVED]**
> If `h < M` and `A = [M]^{−1}(B)` for some `B ⊂ X_{n/M}`, then `A ∈ 𝒯_{n, |A|, h}`.
> Proof: `∏_{z∈μ_M}(1 − a z t) = 1 − a^M t^M`, so the truncated logarithm to order
> `h < M` vanishes. This is Theorem A.

Conversely, over `ℚ̄`, Theorem A says these are *all* the points of `𝒯`. So:

> **Definition (crystal subscheme).**  **[DEF]**
> `𝒯^{cryst}_{n,j,h} ⊂ 𝒯_{n,j,h}` is the union, over all `M | n` with `M > h` and
> `M | j`, of the images of the pullback maps
> `C_{n/M,\, j/M} → C_{n,j}`. It is a closed subscheme (finite union of images of
> finite maps). Write `ℛ_{n,j,h} := 𝒯_{n,j,h} \ 𝒯^{cryst}` for the **residual
> incidence scheme** (open in `𝒯`; we work with its closure when a closed object is
> needed, and flag this).

Over `ℚ`, `ℛ` is empty (Theorem A). Over a split prime, `ℛ(𝔽_p)` is the set of
accidentals. The geometric form of S-B″ is that `ℛ` has no section over any split
prime in the open strip, up to annealed noise (§10).

Each crystal component is a torsion translate of a block-diagonal subtorus of `𝔾_m^j`
(the coordinates in each `μ_M`-coset are tied by the Kummer). The “not a subtorus
translate” hypothesis of Corvaja–Zannier / Leitner is, for this `V`, the complement
of a *computed* closed set.

---

## 4. Defining degree versus elimination degree

Two different numbers have been called “the degree of `V^{gap}`.” They must be kept
apart.

| model | ambient | equations | degree paid by Bézout / Stepanov |
|---|---|---|---|
| **defining** (`𝒯 ⊂ C_{n,j}` or `𝔾_m^j`) | dim `j`, codim `h` | `p_k` of degree `k = 1,…,h` | `h!` (complete-intersection) |
| **plane slice** | `𝔾_m^2` | eliminate `j−2` variables | `≍ (h!)^{O(1)} · j^{O(1)}` in the worst case |
| **fold-residual** (§6) | `𝔾_m^{s_ℓ}` with `s_ℓ = \|supp ε^{(ℓ)}\|` | folded power sums, degrees `≤ h` | `(h)^{O(s_ℓ)}` or Stepanov `s_ℓ`-variable |

The plane-slice degree is why a generic CZ reduction dies (`THINK_ag` §4.2): after
eliminating, one has a curve of degree growing with `j`. The defining degree does
*not* grow with `j`. The obstruction to running Stepanov on `𝒯` directly is not
degree of equations — it is **number of variables** `j = Θ(n)`. Classical Stepanov
is a 1- or 2-variable construction; a `j`-variable auxiliary polynomial with `j ∼ 2^{19}`
produces a Bézout bound exponential in `j`.

So the geometry that has to be invented is not “a low-degree model of `𝒯`.” It is a
**morphism that drops the number of variables** while multiplying the equation degrees
by a controlled factor. That morphism is the fold.

---

## 5. The fold correspondence  **[DEF + ELEM]**

### 5.1 Squaring, as a map of cyclotomic schemes

The Kummer `[2] : X_n → X_{n/2}`, `x ↦ x^2`, is finite étale of rank 2 over `S`. It
induces a *correspondence*, not a morphism, on configurations: a length-`j` subscheme
`Z ⊂ X_n` pushes forward to a length-`j` *cycle* on `X_{n/2}`, which may fail to be
étale (a pair `{ζ, −ζ}` collapses to a double point at `ζ^2`).

Write `F(Z)` for this cycle. Let `U(Z) ⊂ Z` be the **unpaired locus** (points whose
antipode is not in `Z`) and `P(Z)` the **paired locus** (union of antipodal pairs).
Then `F` is étale of length `|U| + |P|/2` on the image of `U`, and ramified (multiplicity
2) on the image of `P`. The paired locus is exactly the `M = 2` crystal contribution
inside `Z`.

### 5.2 Newton identities for the fold

> **Lemma N (fold of power sums).**  **[ELEM]**
> Let `A ⊂ H`, `A^2 := \{a^2 : a ∈ A\}` as a *multiset* on `μ_{n/2}`. Then
> `p_k(A^2) = p_{2k}(A)`. In particular, if `Φ_h(A) = 0` and `h ≥ 2m`, the even
> moments `p_2, p_4, …, p_{2m}` vanish, hence `Φ_m(A^2) = 0` as a multiset.
>
> For the signed fold `ε_β = 1_A(ζ^β) − 1_A(−ζ^β)`: the *odd* power sums of `A`
> depend only on the unpaired set `U(A)`,
> ```text
>     p_{2k+1}(A) = p_{2k+1}(U(A)),
> ```
> because each antipodal pair contributes `ζ^{2k+1} + (−ζ)^{2k+1} = 0`. The even
> power sums mix `U` and `P`: `p_{2k}(A) = p_{2k}(U) + 2 p_{2k}(P_+)`.

Consequences:

1. Odd gap equations live on the unpaired configuration — strictly fewer variables.
2. If `A` is fully paired (`U = ∅`), then all odd `p_k` vanish identically, and the
   even ones are twice the power sums of a configuration on `μ_{n/2}` of size `j/2`.
   This is one step of Theorem A.
3. A residual (non-crystal) point of `𝒯` has `U ≠ ∅` at every Kummer level that would
   make it a pullback. The unpaired set is the **support of the signed fold**.

### 5.3 Iteration

Iterating `[2]` gives a tower `X_n → X_{n/2} → ⋯ → X_{n/2^ℓ}`. Write `ε^{(ℓ)}` for
the level-`ℓ` signed fold of `A` (as in `V2_iterated_fold_law`). Let
`s_ℓ(A) := |supp ε^{(ℓ)}|`. Then `s_0 = j` and `s_ℓ` is the number of unpaired
cosets of `μ_{2^ℓ}` in `A`. Theorem W prices how small `s_ℓ` can be if one also
demands high contact with the special fibre; here we do not. For residual points,
`s_ℓ ≥ 1` for all `ℓ` with `2^ℓ ≤ h` (else `A` is crystal of period `> h`).

---

## 6. The residual jet space — the Stepanov ambient  **[DEF]**

Classical Stepanov needs an affine space of *few* coordinates, with the subgroup
action visible as a monomial condition `x^{|G|} = 1`. After `ℓ` folds, a configuration
`A` is determined by:

- a support `Σ ⊂ μ_{n/2^ℓ}` of size `s_ℓ`,
- a multiplicity / sign pattern on `Σ` (values in a bounded set: the possible
  fibre-occupancies of `[2^ℓ]`, a finite scheme of length `2^ℓ`).

> **Definition (residual jet space).**  **[DEF]**
> Let `G_ℓ := μ_{n/2^ℓ}`. Let `J_{ℓ,s}` be the scheme of maps `Σ : |s| → G_ℓ` with
> distinct values (i.e. `C_{n/2^ℓ,\, s}`), together with a section of the finite
> occupancy scheme of the fibre `[2^ℓ]^{−1}`. A point of `J_{ℓ,s}` determines a
> unique `A ⊂ X_n` of size `j` (sum of occupancies). The gap equations `Φ_h(A) = 0`
> pull back to `h` equations on `J_{ℓ,s}`, of degrees `≤ 2^ℓ · h` in the coordinates
> of `G_ℓ` (because `p_k(A)` is a linear combination of `g^{k · 2^{r}}` over
> `g ∈ Σ` and fibre exponents `r < ℓ`).

The number of variables is `s = s_ℓ(A)`, not `j`. The equation degrees grow like
`2^ℓ h`, which is the price of folding. Stepanov can win if `s_ℓ` drops faster than
this degree grows.

> **Conjecture FB (fold-balance, geometric form).**  **[CONJ]**
> There is `C = n^{O(1)}` such that for every residual `A ∈ ℛ(𝔽_p)` and every
> `ℓ` with `2^ℓ ≤ h`,
> ```text
>     s_ℓ(A)  ≤  C · j / 2^ℓ.
> ```
> Equivalently (the `TRANSVERSALITY_attack` formulation):
> `‖ε^{(ℓ)}‖_2^2 ≤ poly(n) · j / 2^ℓ`.

This is the same named lemma as in the Fourier/height hybrid. Geometrically it says
that a residual point of `𝒯`, pushed down the Kummer tower, remains a configuration
of *density comparable to the original* on the smaller group — it does not
concentrate on a few fibres. Crystal points concentrate completely (occupancy
constant on fibres); residual points, if they exist, should look like noise and
therefore *spread*. Balance is the residuality of the crystal stratification,
quantified.

If FB fails, some residual `A` is almost a crystal — concentrated on few fibres,
with a small defect. That is a different geometric object (a thickening of
`𝒯^{cryst}`), and should be classified by a deformation of Proposition A rather
than by Stepanov. **[TRY]** write that deformation: an `A` with `s_ℓ ≪ j/2^ℓ` is
a union of almost-full Kummer fibres plus a small defect set; the gap equations
on the defect are a lower-`j` instance.

---

## 7. Stepanov degree  **[DEF]**

> **Definition (Stepanov degree).**  **[DEF]**
> Let `G` be a finite subgroup of `𝔾_m(k)`, `k` a field, and let `W ⊂ 𝔾_m^s` be a
> closed subscheme. The **Stepanov degree** `σ(W, G)` is the infimum of `d` such
> that there exists a nonzero polynomial `Ψ ∈ k[x_1,…,x_s]` of degree `≤ d` with
> the property that `Ψ` vanishes at every point of `W(k) ∩ G^s`, and such that
> `Ψ` is constructed from the vanishing of a auxiliary polynomial on a
> `G`-invariant linear space of controlled dimension in the usual Stepanov way
> (so that `Ψ|_G ≢ 0` is arranged by a degree count, not by knowing the points).

This is a working definition, not a derived functor. Its value is that the
published bounds become evaluations of `σ`:

> **Proposition S1 (Garcia–Voloch / Heath-Brown–Konyagin, restated).**  **[PROVED in the literature]**
> For the curve `W : x + y = μ` in `𝔾_m^2`, `μ ≠ 0`, and `G = H` with
> `|H| ≤ p^{3/4}`, one has `σ(W, H) ≪ |H|^{1/3}` and therefore
> `# (W ∩ H^2) ≪ |H|^{2/3}`. (The `|H|^{2/3}` is Bézout / vanishing-order against
> this `σ`.)

> **Proposition S2 (trivial bound).**  **[ELEM]**
> `σ(W, G) ≤ |G|` always (the polynomial `x^{|G|} − 1`), and
> `#(W ∩ G^s) ≤ deg(W) · |G|^{s−c}` or `|G|^s` according to the model. This is
> the bound that does not save.

The degree wall in `THINK_ag` §2 is the statement that a naive embedding of `𝒯`
as a hypersurface in two variables has `σ ≫ j^{Ω(1)} |H|^{1/3}`, wiping the
saving. On the residual jet space the analogous evaluation is:

> **Conjecture S3 (folded Stepanov degree).**  **[CONJ]**
> Assume FB. Let `W_ℓ ⊂ 𝔾_m^{s}` be the pullback of `𝒯` to `J_{ℓ,s}` with
> `s ≤ C j / 2^ℓ`. Then
> ```text
>     σ(W_ℓ, G_ℓ)  ≪  (2^ℓ h)^{O(1)}  |G_ℓ|^{1/3}.
> ```
> In particular, choosing `ℓ` so that `|G_ℓ| = n/2^ℓ` is still `≥ (2^ℓ h)^{O(1)}`
> and `s` is small enough that an `s`-variable Stepanov (or an iterated
> 2-variable slice of controlled elimination degree) applies, one gets
> ```text
>     N(p; n, j, h) − N_cryst  ≪  n^{O(1)}  (n/2^ℓ)^{2/3}.
> ```

The right-hand side is the GV/HBK saving, evaluated on the *folded* group. At
`ℓ = 0` this is useless (`n^{2/3}` versus annealed `C(n,j)/p^h`). At large `ℓ`
the group is small and `n/2^ℓ ^{2/3}` drops; the obstruction is that `h` and the
occupancy-degree `2^ℓ` grow. The arithmetic of choosing `ℓ` is §8.

---

## 8. The folded Stepanov statement, with range  **[CONJ]**

Let `n = 2^b`, `|H| = n = p^ε` with `ε ≈ 0.078` (prize: `n = 2^{20}`,
`p < 2^{256}`). Let `h` be in the open-strip window (`h ∼ 4 · 10^3` at `r_E` for
`ρ = 1/2`; `h ∼ 4 · 10^4` at the height flank — the numbers in
`TRANSVERSALITY_attack` §1).

Pick the fold depth `ℓ` by the balance

```text
    (2^ℓ h)^C · (n / 2^ℓ)^{2/3}   ≍   C(n, j) / p^h    or, more usefully,
    2^ℓ  ≍  h,     |G_ℓ| = n / h.
```

At `h ∼ 2^{12}` one has `|G_ℓ| ∼ 2^{20}/2^{12} = 2^8 = 256`. Stepanov on a group
of size 256 is a finite check, not an asymptotic. The asymptotic content is for
the family `(n, h) → ∞` with `h = n^α`, `α ∈ (0,1)`:

> **Conjecture FS (folded Stepanov).**  **[CONJ]**
> Assume FB. There exist absolute `C, κ > 0` such that if `h ≤ n^{1−κ}` and
> `p > n^{1/ε_0}` for a fixed `ε_0 < 3/4` (so that GV/HBK applies to every
> folded group `G_ℓ` with `ℓ ≤ log_2 h`), then
> ```text
>     N(p; n, j, h) ≤ N_cryst + n^C · min_ℓ  (  (2^ℓ h)^C · |G_ℓ|^{s_ℓ · (1 − 1/3)}  )
> ```
> with `s_ℓ ≤ n^C · j / 2^ℓ`, the min taken over `0 ≤ ℓ ≤ log_2 h`.

This is not yet the prize bound (the prize wants `poly(n)` above crystal, or
annealed, depending on the side). It is the *shape* of a bound that uses the
third mechanism at every fold depth. Closing the strip is a separate arithmetic
check: plug in prize `(n, h, j, p)` and see whether the min drops below budget.
If FB is true and the `s_ℓ`-variable exponent can be replaced by a 2-variable
slice (next section), the min becomes `poly(n) · |G_ℓ|^{2/3} = poly(n) · (n/h)^{2/3}`,
which at `h ∼ 2^{12}`, `n = 2^{20}` is `poly(n) · 2^{16/3} ≈ poly(n) · 40` — *well
inside* the prize budget. That is why FS, with a 2-variable slice, would actually
finish the count. The slice is the remaining geometric construction.

---

## 9. Slicing `𝒯` to a curve, without paying `j`  **[TRY]**

A generic linear slice of `𝒯 ⊂ 𝔾_m^j` to two coordinates produces a plane curve of
elimination degree growing with `j` (§4). A *fold-equivariant* slice need not.

### 9.1 The two-odd-unpaired slice

By Lemma N, the first odd gap equation `p_1(A) = 0` is `Σ_{u ∈ U} u = 0`. If
`|U| = 2`, this is `u_1 + u_2 = 0`, hence `u_2 = −u_1`, hence `U` is an antipodal
pair, hence `U` can be absorbed into `P` and `A` is more paired than we thought —
a step toward crystal. So a residual `A` with `h ≥ 1` has `|U| ≥ 3` or a
non-antipodal 2-set summing to 0, impossible in characteristic not 2.

Thus residual points have `|U| ≥ 3`. The *minimal* residual odd-unpaired
configuration is a 3-set `{u, v, w} ⊂ H` with `u + v + w = 0` and no antipodes.
This is the curve `u + v + w = 0` in `H^3`, or after eliminating `w = −u−v`, the
condition `−u−v ∈ H`, i.e.

```text
    (u + v)^{n} = (−1)^n = 1,    u^n = v^n = 1,    u + v ≠ 0,
```

a curve in `𝔾_m^2` of **degree `n`**. Degree `n` is the wall again.

The fold is supposed to replace `n` by `|G_ℓ|`. On `J_{ℓ,s}` the same 3-set lives
in `G_ℓ`, and the curve is `(u+v)^{|G_ℓ|} = 1`, degree `|G_ℓ|`. At `|G_ℓ| = 256`
this is a degree-256 curve, and CZ / GV apply with `D = 256`, `|G| = 256`, giving
`D^{O(1)} |G|^{2/3} = 256^{O(1)}` points — a constant. **The 3-unpaired residual
at fold depth `ℓ` with `|G_ℓ|` small is a finite, checkable, CZ-range curve.**

### 9.2 Higher unpaired size

If `s_ℓ` is large, a 3-slice does not capture all residual points: one must bound
`s_ℓ`-tuples in `G_ℓ` with vanishing folded moments. The construction:

> **Construction (iterated odd slice).**  **[TRY]**
> On `J_{ℓ,s}`, impose the odd gap equations (functions of the unpaired `s`-set
> only). Fix `s−2` coordinates in `G_ℓ`. The remaining two variables lie on a
> complete intersection in `𝔾_m^2` whose bidegree is bounded by a function of
> `(h, 2^ℓ)` **and of the occupancy scheme**, not of `n` or `j`. If that bidegree
> is `D_ℓ = (2^ℓ h)^{O(1)}`, Corvaja–Zannier gives
> `# ≤ max( C (n_ℓ^2 D_ℓ^2)^{1/3}, C' n_ℓ^2 D_ℓ^2 / p )` per slice, and there
> are `|G_ℓ|^{s−2}` slices.

The second term is the Weil-type term, vacuous at `ε = 0.078`. The first term
times the number of slices is `|G_ℓ|^{s−2} · |G_ℓ|^{2/3} D_ℓ^{O(1)}`. This beats
trivial iff `s − 4/3` is small, i.e. iff **FB has already made `s` small**.
Slicing does not replace FB; it converts a small-`s` residual jet into a CZ
input of degree independent of `n`.

### 9.3 Fitting ideals, for when the slice is not a curve  **[DEF]**

Corvaja–Zannier is a theorem about two units `u, v` and the hyper-Wronskian of
`(u, v, 1)`. For a complete intersection of codimension `c > 1` in `𝔾_m^s`, the
analogous object is the **Fitting ideal of the module of relations** among
`\{1\} ∪ \{ x^α : α ∈ A \}` for a finite difference set `A` of exponents (the
Stepanov linear space), restricted to `W`. Write `Fitt_0(W, A)` for this ideal.
A nonzero element of small degree in `Fitt_0` *is* a Stepanov auxiliary
polynomial. Construction of such an element with degree `|G|^{1/3} D^{O(1)}` for
`W = W_ℓ` is the content of Conjecture S3. For `s = 2` it specialises to CZ’s
hyper-Wronskian. For `s > 2` it is the thing that is not in the literature and
that FB + slicing is designed to avoid having to invent in full generality.

---

## 10. Flatness of `𝒯` away from 2  **[CONJ, geometric S-B″]**

`𝒯_{n,j,h} → S` is finite. Over the generic point of `S`, Theorem A says
`𝒯_ℚ = 𝒯^{cryst}_ℚ`. Hence the generic fibre of `ℛ` is empty, so the closure
of `ℛ` is supported on finitely many primes of `S` (plus the prime 2, which was
inverted). Those primes are exactly the `p` for which accidentals exist.

> **Conjecture FL (flatness / geometric S-B″).**  **[CONJ]**
> For `(j, h)` in the open strip (below the annealed threshold
> `C(n,j) < p^h · n^{O(1)}`), every irreducible component of `𝒯` that meets a
> split fibre is a component of `𝒯^{cryst}`. Equivalently: `ℛ` has empty special
> fibre at every such `p`, up to a subscheme whose `𝔽_p`-points are bounded by
> the annealed count `C(n,j)/p^h`.

This is a qualitative Laurent theorem for this specific complete intersection,
effective enough to be a count. It is *not* Leitner’s conjecture (which is about
curves in `𝔾_m^N` over `𝔽̄_p`, all torsion, no small-subgroup restriction). It
is also not implied by Theorem A (which is the generic fibre). The folded
Stepanov conjecture FS is a quantitative strengthening: it bounds `#ℛ(𝔽_p)`
rather than asserting emptiness.

The universal discriminant `Δ_{n,j,h}` of `PFREE` is `Norm_{𝒯/S}(ℱ)` for a
natural Fitting / resultant sheaf `ℱ` on `𝒯` (the product of `d_i(A)`).
Flatness of `𝒯^{cryst}` and emptiness of `ℛ` at `p` is `p ∤ Δ` outside the
annealed set of primes. Theorem B′ is an archimedean bound on `Δ`; Theorem C is
a horizontal bound. Conjecture FL is the missing *splitting* law of `Δ`.

---

## 11. Contact pairing  **[TRY]**

The two ends of `ℙ^1` from `CLASSIFICATION` §2.3 can be made into a pairing.

Let `Z ∈ C_{n,j}(ℤ[ζ_n])`. Write

- `κ_∞(Z) := max \{ h : e_1(Z) = ⋯ = e_h(Z) = 0 \}`  (contact at `∞` — the gap);
- `κ_2(Z) := v_2(d_1(Z))`  (contact with the fat point — Theorems V/W).

Crystal points have `κ_∞ ≥ M − 1` forced by Kummer level `M`, and `κ_2` priced
by Theorem W. Residual points, over `ℚ`, do not exist. Over `𝔽_p`, a residual
point has some `κ_∞ ≥ h` and some (typically small) `κ_2`.

> **Conjecture CP (contact pairing).**  **[CONJ]**
> There is a lower bound `κ_∞(Z) + c · κ_2(Z) ≤ C(n, j)` with equality on the
> crystal, and a *strict* inequality on any residual `𝔽_p`-point, with the
> defect controlled by `v_p(Δ)`. In particular a residual point cannot achieve
> prize-scale `κ_∞` without paying either a crystal-scale `κ_2` (impossible:
> residual) or a `p`-adic valuation that the height bound forbids.

This is a slogan until the constant `c` is computed. It is the product formula
for the two-ended divisor `Z ∪ \{∞\}` on the arithmetic surface, and it may be
nothing but Theorems B′ + A rewritten. It is recorded because a Stepanov
auxiliary polynomial that uses *both* the monomial `x^n − 1` (the split fibre)
*and* the jet of `x − 1` (the special fibre) is the hybrid the literature does
not have, and CP is the numerical prediction that hybrid would prove.

---

## 12. What to prove first

An order that does not require the whole of FS at once.

1. **Lemma N in Lean** — fold of power sums, odd moments live on `U`. Elementary,
   load-bearing, currently only in notes.
2. **The `M = 2` residual** — classify `A` with `Φ_h(A) = 0`, `h = 1`, `U ≠ ∅`.
   This is zero-sum subsets of `H` with no antipodal pair. For `|U| = 3`, the
   curve `(u+v)^n = 1` in `H^2`; run CZ / GV at small `n` and record whether
   accidentals exist below annealed. A *negative* experimental result at small
   `n` is not a proof; a *positive* one (extra points) kills FL in that cell
   and is novelty (a) of the literature brief.
3. **FB at small `ℓ`** — compute `s_ℓ(A)` for all residual `A` in the exhaustive
   cells already tabulated (`SBpp_minimal_count`). If residual points violate
   `s_ℓ ≤ C j / 2^ℓ`, FB is false and the deformation of Proposition A is the
   object. If they satisfy it, FS has a measured hypothesis.
4. **Degree of the two-odd-unpaired curve after `ℓ` folds** — compute, not
   estimate, the bidegree of `(u+v)^{n/2^ℓ} = 1` restricted to `Φ_h = 0`. If it
   is `O((2^ℓ h)^C)` as claimed in §9.1, CZ applies at prize `ℓ` with
   `|G_ℓ| ∼ n/h ∼ 256`.
5. **Construction of one nonzero Fitting element** on `J_{ℓ,3}` (three unpaired
   folded coordinates, `h` small). This is Stepanov in 3 variables, which is
   past the literature but small enough to be a single auxiliary polynomial.
   If this works, the `s = 3` case of FS is a theorem and the prize-scale
   arithmetic of §8 can be run.

Items 1–3 are corpus work (Lean + existing experiments). Items 4–5 are the
invented geometry, in the smallest cell where it is not already Garcia–Voloch.

---

## 13. What this file is not

It is not a proximity-gap theorem, not a citation of Corvaja–Zannier past curves,
and not a proof of S-B″. It is the list of schemes (`X_n`, `C_{n,j}`, `𝒯`,
`𝒯^{cryst}`, `ℛ`, `J_{ℓ,s}`), the one correspondence that drops variables
(`[2]`), the one estimate that makes the correspondence useful (FB), and the
one classical machine that then applies (Stepanov / CZ on `J_{ℓ,s}`). The
degree wall was a confusion between defining degree `h!` and elimination degree
in `j`; the remaining wall is the number of variables, and the fold is the
only map in the problem that reduces it.

---

## 14. Continuation

The proof *chain* — occupancy entropy of this morphism, energy as the rank of
the fibre product, the two-case split Low/High, and fold-balance as “no
intermediate entropy” — is `notes/CHAIN_entropy_energy_geometry_20260813.md`.
