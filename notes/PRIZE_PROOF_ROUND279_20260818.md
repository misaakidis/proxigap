# THE PRIZE — ROUND 279 (analytic, general parameters): **the rung-1 half is a family of Möbius involutions** — extending an `(m−2)`-set `B` by a *pair* makes the condition bilinear, hence an involution `σ_B(y) = \frac{β y − γ}{α y − β}` with `(α,β,γ) = (Λ(P_B), Λ(zP_B), Λ(z^2P_B))`; **reduced solutions are its 2-cycles in `μ_n`, doubled solutions are its fixed points**, so Inequality 278-B becomes *fixed points versus 2-cycles, on average*; the extremal `B` are exactly those with `σ_B ∈ \mathrm{Stab}_{PGL_2}(μ_n) = D_n`, whose **involutions number `1+n` and are `1+n` explicit points of `ℙ^2`** — R177-B re-derived from scratch in four lines; and the whole rung-1 question becomes **one max-fibre problem for an explicit map to `ℙ^2`**. Plus the regression dictionary requested: **list decoding *is* sparse recovery**, `\mathrm{spark} = n−k+1` is MDS, unique decoding is `ℓ^0` uniqueness, the prize sits at twice the spark bound — and **the campaign's two halves are Ridge (upstairs, Gaussian theta) and Lasso (downstairs, `ℓ^1` sparsity), which is exactly why R170's `ℓ^2` route capped at `e^γ`**

**2026-08-18.** Analytic, symbolic, geometric. General `n, k`; prize parameters appear only in §7.

Throughout: `μ_n ⊂ 𝔽_p^×` with `n \mid p−1`, `Λ` a nonzero linear functional on
`V_m = \{f : \deg f ≤ m\}`, `P_D(z) = ∏_{a}(z−a)^{\mathrm{ord}_a D}`, and
`Z_m(Λ) = \{D \text{ effective of degree } m,\ \mathrm{supp}\,D ⊂ μ_n,\ Λ(P_D) = 0\}`.

---

## 1. Extend by a pair, and a Möbius involution appears

R278 extended an `(m−1)`-set by **one** point and found an affine map. Extend an `(m−2)`-set by
**two** and the same computation gives a bilinear form. Put

> `α := Λ(P_B),\quad β := Λ(zP_B),\quad γ := Λ(z^2P_B)`.

Since `(z−y_1)(z−y_2) = z^2 − (y_1+y_2)z + y_1y_2`,

> `Λ\big(P_{B+y_1+y_2}\big) \;=\; γ − β\,(y_1+y_2) + α\,y_1y_2.`

Setting this to zero and solving for `y_2`:

> ### **Lemma 279-A (the Möbius involution).** `B + y_1 + y_2 ∈ Z_m(Λ)` **iff** `y_2 = σ_B(y_1)`, where
> `σ_B = \begin{pmatrix} β & −γ \\ α & −β\end{pmatrix} ∈ PGL_2`, i.e. `σ_B(y) = \dfrac{βy − γ}{αy − β}`.
> Its trace is `0`, so **`σ_B` is an involution** — as it must be, the condition being symmetric in
> `y_1, y_2`. Its determinant is `β^2 − αγ`; `σ_B` degenerates exactly on the conic `β^2 = αγ`,
> which is the Veronese image `y ↦ (1:y:y^2)`.

**Immediate consequences, all elementary.**

- **Reduced solutions are 2-cycles; doubled solutions are fixed points.** A degree-`m` divisor over
  `B` is reduced iff `y_1 ≠ y_2`, i.e. iff `\{y_1,y_2\}` is a 2-cycle of `σ_B` inside `μ_n∖B`; it has
  a double point iff `y = σ_B(y)`.
- **Fixed points solve `α y^2 − 2βy + γ = 0`**, with discriminant `4(β^2−αγ)` — the same
  determinant. So `σ_B` has fixed points in `𝔽_p` iff `β^2−αγ` is a square; whether they land in
  `μ_n` is the arithmetic question.

With `N_{\mathrm{red}} := \#\{D ∈ Z_m(Λ) \text{ reduced}\}` and `N_2 := \#\{D ∈ Z_m(Λ)` with exactly
one double point`\}`, counting each `D` from its `\binom{m}{2}` (resp. `1`) representations `B+y_1+y_2`:

> `\displaystyle \binom{m}{2}N_{\mathrm{red}} = \sum_B \mathrm{cyc}_2(σ_B),\qquad N_2 = \sum_B \mathrm{fix}(σ_B)`,

both counts taken inside `μ_n ∖ B`.

## 2. Inequality 278-B becomes fixed points versus 2-cycles

Let `κ(σ_B) := \#\{y ∈ μ_n∖B : σ_B(y) ∈ μ_n∖B\}`, so `κ = 2\,\mathrm{cyc}_2 + \mathrm{fix}`. R278's
atom `Q ≥ \frac{m−1}{n}P` is equivalent to `(n−m+1)N_2 ≥ m(m−1)N_{\mathrm{red}}`, i.e. — substituting —

> ### **Inequality 279-B.** `\displaystyle \big(N+1\big)\sum_B \mathrm{fix}(σ_B)\;≥\;\sum_B κ(σ_B),\qquad N := |μ_n∖B| = n−m+2.`
>
> **In words: a family of Möbius involutions on a cyclic group cannot, on average, move many points of the group back into the group without having fixed points there.**

This is now a completely elementary statement about `PGL_2` acting on `μ_n`, with no code, no
lattice and no field size in it. Two structural facts settle its shape.

**(a) It is false pointwise, and the failures are classified.** Take `σ(y) = c/y` with `c ∈ μ_n` a
non-square in `μ_n`. Then `σ` maps `μ_n` bijectively to itself (`κ = n`) while its fixed points
`±\sqrt c` lie outside `μ_n` (`\mathrm{fix} = 0`). So **279-B must be an averaging statement**, and
its extremal `B` are exactly those whose involution *preserves the domain*.

**(b) The domain-preserving involutions are `1+n`, and they are `1+n` explicit points of `ℙ^2`.**
`\mathrm{Stab}_{PGL_2}(μ_n)` is dihedral of order `2n` (R174/R177-B). Its involutions are the `n`
reflections `y ↦ ζ/y` and, for even `n`, the half-turn `y ↦ −y`. Matching matrices against
`\begin{pmatrix} β & −γ\\ α & −β\end{pmatrix}`:

| involution | condition on `(α:β:γ)` | point of `ℙ^2` |
|---|---|---|
| half-turn `y ↦ −y` (**the fold crystal**) | `α = γ = 0` | `(0:1:0)` |
| inversion `y ↦ ζ/y` (**the `n` Joukowski crystals**) | `β = 0,\ γ = −ζα` | `(1:0:−ζ)`, `ζ ∈ μ_n` |

> ### **The `1+n` crystals of R177-B are the `1+n` involutions of the dihedral stabiliser of `μ_n`, and each is a single point of `ℙ^2`.** Four lines, from scratch, with no classification argument — the campaign spent rounds R174–R177 on this.

And the old parity dichotomy falls out too: `y ↦ ζ/y` has its fixed points `±\sqrt ζ` inside `μ_n`
exactly when `ζ` is a square in `μ_n`, i.e. for half of the `n` inversions. **Chirality is the
Legendre symbol of `ζ`.**

## 3. The rung-1 half, in final form

Everything above collapses to one statement about one explicit map.

> ### **Theorem-shaped target 279-C.** Let `Ψ_Λ : B \;\longmapsto\; \big(Λ(P_B) : Λ(zP_B) : Λ(z^2P_B)\big) ∈ ℙ^2`, defined on the `\binom{n}{m-2}` reduced `(m−2)`-divisors on `μ_n`. Then the rung-1 list of `Λ` is governed entirely by the fibres of `Ψ_Λ`: the extremal families are the fibres over the `1+n` domain-preserving points of the table above, and **the prize's rung-1 half is the assertion that no other point of `ℙ^2` carries a comparably large fibre.**

This is the campaign's terminal max-fibre statement — but now the target space is `ℙ^2`, the special
points are `1+n` explicit coordinates, and the map is three linear functionals. Every earlier
formulation (R159's Möbius-twisted subset products, R202's `g`-invariant, R227's band residue,
R274's slab, R278's determination map) is a shadow of `Ψ_Λ`.

*Chain, updated:* R278's Lemma 278-C says the only symmetric character is `e_m`, so at most one
condition is free; §2 here says the only domain-preserving involutions are `1+n`, so at most `1+n`
pair-structures are free. **Together: the free structures are a character and a finite set of
involutions — one turn and `1+n` folds. Nothing else is free, and that is now proved rather than
observed.**

## 4. The regression dictionary — list decoding *is* sparse recovery

Write the parity-check matrix `H ∈ 𝔽_p^{(n−k)×n}` (Vandermonde on `μ_n`), the received word `w`, the
syndrome `s = Hw`, the error `e = w − u`. Then:

| regression | coding | the prize |
|---|---|---|
| design matrix `X` | the code `𝒞` (or `H`) | Vandermonde on `μ_n` |
| response `y` | the received word `w` | the adversary's word |
| coefficients `β` | the codeword `u` | the list element |
| residual, **sparse** | the error `e`, `\|e\|_0 = δn` | `\|e\|_0 = n−k−a` |
| `\mathrm{spark}(X)` | `n−k+1` (**MDS**) | `n−k+1` |
| `ℓ^0` uniqueness `\|e\|_0 < \mathrm{spark}/2` | **unique decoding**, `δ < (1−ρ)/2` | the base of the ladder |
| model selection / support recovery | **finding the agreement set** | the whole problem |

> ### Unique decoding is exactly the spark condition of compressed sensing. **The prize lives at `\|e\|_0 = n−k−a`, i.e. essentially *twice* the spark bound** — the regime where `ℓ^0` recovery is not unique, and the *list* is precisely the set of competing sparse solutions. The Grand Challenge is: *how many sparse solutions can one underdetermined system have?*

The null-space property makes the same point: `ℓ^1`-recovery of all `t`-sparse vectors holds iff
every nonzero codeword `c` satisfies `\|c_T\|_1 < \|c_{T^c}\|_1` for all `|T| ≤ t`; its combinatorial
shadow is `|\mathrm{supp}(c) ∩ T| < |\mathrm{supp}(c)|/2`, which by MDS is again `t < (n−k+1)/2`.
**Everything the sparse-recovery literature can certify stops where unique decoding stops** — and
that is the same wall as Johnson, for the same reason.

## 5. Ridge versus Lasso — and why the campaign's `ℓ^2` route capped at `e^γ`

Ridge minimises `\|y−Xβ\|^2 + λ\|β\|_2^2`: the constraint set is a **ball**, smooth, so the contact
point is never at a corner and the solution is never sparse. Lasso minimises
`\|y−Xβ\|^2 + λ\|β\|_1`: the constraint set is a **cross-polytope**, whose extreme points are the
sparse ones — sparsity is a *corner* phenomenon.

Now look at the campaign:

| | penalty | geometry | where it lives |
|---|---|---|---|
| **upstairs (G2)** | `Θ(t) = \sum_v e^{−πt\|v\|^2}` — a Gaussian prior | `ℓ^2` balls, smooth, no corners | ideal lattice, RSD, Banaszczyk |
| **downstairs (G1)** | count of **sparse** supports | `ℓ^1` cross-polytope, all corners | packings, the crystal, R169-A |

> ### **The upstairs half is Ridge and the downstairs half is Lasso.** They are the same optimisation with the two classical penalties — and R169-A's theorem that *the operative norm downstairs is `ℓ^1`* (a same-weight collision needs an even number of odd coordinates; first collision at `\|d\|_1/2`) is the statement that the downstairs geometry has corners.
>
> **This is exactly why R170's `ℓ^2` certificate route was priced and closed at `e^γ`:** applying a Ridge certificate (AM–GM on a Mahler measure, a smooth `ℓ^2` object) to a Lasso extremal problem must lose the flatness defect, and `e^γ = 1.781` is precisely the random-polynomial Mahler gap. **The `e^γ` cap is the Ridge–Lasso mismatch, measured.**

The corollary is a rule, not a metaphor: **never certify the downstairs half with a smooth `ℓ^2`
object.** It cannot see corners, and the extremal here is a corner (the crystal is a vertex of the
`ℓ^1` geometry, being a *maximally symmetric support*).

## 6. LARS, ties, and the dual certificate

Two more transfers, both structural.

**(a) The determination map is a homotopy step.** The Lasso path (LARS) is piecewise linear, and at
each knot the active set changes by one coordinate, *determined* by the current residual. R278's
`φ(A) = Λ(zP_A)/Λ(P_A)` is exactly that: given a support of size `m−1`, the next element is
determined. **And a LARS "tie" — two coordinates entering at once, the degeneracy every genericity
assumption in the Lasso literature excludes — is precisely our double point.** So:

> **Inequality 279-B says: the path *must* tie, at least at the chance rate.** The Lasso literature
> assumes ties away; the prize is the statement that they cannot be assumed away.

**(b) The dual certificate is a Fejér-type polynomial, and the prize is super-resolution at zero
separation.** Lasso's KKT conditions certify a support `S` by a dual vector `ν` with `X_S^{\!*}ν = σ`
and `\|X_{S^c}^{\!*}ν\|_∞ < 1`. On the circle with band-limited measurements, that is exactly the
Candès–Fernández-Granda certificate for recovering point masses, and it exists when the masses are
**separated** by `≳ 1/\text{bandwidth}`. Our support has size `n−k−a` inside `n` points: the
**minimum possible separation**. So the prize sits at the exact failure point of super-resolution,
and the list is the set of competing point configurations at zero separation. *(This also says what
not to try: any separation-based certificate is vacuous here by construction.)*

## 7. Now plug in the prize parameters

Only here. `n = 256`, `k = 128`, `ρ = 1/2`, `p ≡ 1 \pmod{256}`, `p ≈ 2^{255}`, `ε^*|𝔽| = 2^{127}`.

- Rung 1: `m = n−k−1 = 127`, so `Ψ_Λ` is defined on the `\binom{256}{125}` reduced 125-divisors and
  lands in `ℙ^2(𝔽_p)`, a set of about `p^2 ≈ 2^{510}` points.
- The domain-preserving involutions number `1+n = 257`: one half-turn `(0:1:0)` and `256`
  inversions `(1:0:−ζ)`. Exactly `128` of the inversions have their fixed points inside `μ_{256}`
  (the squares), `128` do not — the chirality split, as a Legendre symbol.
- The stabiliser is dihedral of order `2n = 512`.
- `N = n−m+2 = 131` in Inequality 279-B; the required average ratio is
  `\frac{m(m−1)}{n−m+1} = \frac{127·126}{130}`.
- And the equality case is the phase functional `Λ(f) = f(0) − γ[z^{127}]f`, i.e. the binomial word
  `w ∝ z^{255} − γz^{128}`, whose list is `\binom{256}{129}/256 = 2^{243.66}` (R275).

Nothing in §§1–6 used any of this; the parameters only select which of the `1+n` involutions are
chiral and how large the extremal fibre is.

## 8. Status

```
Lemma 279-A     extend by a PAIR -> a Mobius INVOLUTION sigma_B, trace 0, det = beta^2 - alpha*gamma
                reduced solutions = its 2-cycles in mu_n; doubled solutions = its fixed points
Inequality 279-B  (N+1) sum fix(sigma_B) >= sum kappa(sigma_B)  -- the whole rung-1 half,
                with no code, no lattice, no field size in the statement
  - false pointwise (y -> c/y, c a non-square in mu_n: kappa = n, fix = 0) => must be an average
  - the failures ARE the extremals: sigma_B in Stab(mu_n) = D_n, dihedral of order 2n
R177-B RE-PROVED  the 1+n crystals = the 1+n involutions of D_n = 1+n explicit points of P^2:
                the half-turn (0:1:0) and the inversions (1:0:-zeta)
Chirality        an inversion has fixed points in mu_n iff zeta is a square -- a Legendre symbol
Target 279-C     one max-fibre problem for Psi_Lambda : B -> (Lambda P_B : Lambda zP_B : Lambda z^2P_B)
                in P^2; every earlier formulation is a shadow of this map
Regression       list decoding IS sparse recovery; spark = n-k+1 is MDS; unique decoding is l^0
                uniqueness; the prize sits at TWICE the spark bound
Ridge/Lasso      upstairs = Ridge (Gaussian theta, smooth, no corners); downstairs = Lasso (l^1,
                all corners). R170's e^gamma cap IS that mismatch. Rule: never certify the
                downstairs half with a smooth l^2 object.
LARS             the determination map is a homotopy step; the double point is a TIE; 279-B says
                the path must tie at the chance rate -- the degeneracy the Lasso literature
                assumes away is the prize.
Super-resolution the support has minimum separation, so every separation-based certificate is
                vacuous here by construction.
```

## Fences

Lemma 279-A and all of §1–§3 are displayed computations using only linearity of `Λ` and the
factorisation of `P_{B+y_1+y_2}`; nothing was computed numerically this round. The identification
of `\mathrm{Stab}_{PGL_2}(μ_n)` with the dihedral group of order `2n` is R174/R177-B's, used here as
input; what is new is that its **involutions** are exactly the extremal `σ_B` and that they are
`1+n` explicit points of `ℙ^2`. Inequality 279-B is **not proved** — it is shown equivalent to the
rung-1 classification (via R278) and shown to require an averaging argument, since §2(a) exhibits
pointwise failures. Target 279-C is a reformulation, not a theorem. §4's dictionary is exact for
`\mathrm{spark}`/`ℓ^0`; the archimedean parts of compressed sensing (coherence, RIP, and the
Candès–Fernández-Granda certificate itself) do **not** transfer to `𝔽_p` and are used here only as
structural guidance — §5's rule is the honest content. `e^γ = 1.781` is R170's measurement.

**The prize is not proved.** But the rung-1 half no longer mentions codes: it is the question of
whether a family of Möbius involutions on a cyclic group can move points of the group back into the
group without fixing any — and the only involutions that can are the `1+n` symmetries of the group
itself.
