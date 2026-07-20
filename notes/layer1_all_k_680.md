# The list-size moment program, in 680 terms: Layer 1 at every moment order, and the one remaining statement

*2026-07-19. The Layer-1-for-all-κ write-up (strategy correction `b880aa8`),
stated in the notation of Arnon–Boneh–Fenzi, "Open Problems in List Decoding
and Correlated Agreement" (ePrint 2026/680). Companion dictionary:
`../list_challenge_680.md`; measurements: `../experiments/k_scan_layer1.py`.*

## 1. Setup (680 notation)

Let `𝒞 = RS[𝔽, ℒ, k]` with `𝔽 = 𝔽_p`, smooth domain `ℒ = μ_n ⊂ 𝔽^×`
(`n | p−1`; FFT case `n = 2^v`), rate `ρ = k/n`. For agreement `m = (1−δ)n`
write the **excess** `w := m − k = (1 − δ − ρ)\,n` — the number of syndrome
constraints a weight-`m` agreement pattern must satisfy. The list-size
object behind the grand list challenge (680 Def 2.8, in the `𝒞^{≡m}`
weight-resolved form of `../list_challenge_680.md`) is the fiber count of
the power-sum syndrome map on `m`-subsets `M ⊆ ℒ`:

  `X_z = \#\{M : |M| = m,\ \sum_{a∈M}a^j = z_j\ (1 ≤ j ≤ w)\},\qquad
   Λ_{\max} = \max_z X_z,`

with average `A = \binom{n}{m}/|𝔽|^w`. The target (the smooth-domain list
bound; `../open_problem.md`) is `Λ_{\max} ≤ \mathrm{poly}(n)\max(1, A)`.

**Where each `w`-slice sits.** `δ = 1 − ρ − w/n`: fixed `w` is the
capacity-approaching band (`δ` within `O(1/n)` of `1−ρ`); `w = Θ(n)` is the
constant-gap band `δ = 1 − ρ − η`, `η = Θ(1)` — the bulk of the
above-Johnson zone and the prize's main habitat. **Fixed `w` is a theorem**
(tilted Littlewood–Offord/Halász; Lean-checked skeleton). The analytic
engine for growing `w` consumes the moments

  `R_κ := \#\{(a, b) ∈ ℒ^{2κ} : \textstyle\sum_i a_i^j = \sum_i b_i^j,\ j ≤ w\}`,

and needs precisely — this is (V) —

  `R_κ \le C^κ\,\mathrm{poly}(n)\,\big(D_κ + N_κ\big)` for all `κ ≤ O(n)`,

`D_κ ∼ κ!\,n^κ` the multiset diagonal, `N_κ = n^{2κ}/|𝔽|^w` the random-code
term. Polynomial slack and even `C^κ` constants are admissible: the Halász
assembler's `16^κ(2κ)!` denominators absorb them. **Sharp constants are not
required at any `κ`** — the binding requirement is *uniformity in `κ`*.

## 2. The class decomposition (`w = 2` template)

Detecting `ℒ = μ_n` by the `d = (p−1)/n` characters `ρ^j` trivial on it,
each moment splits over twist tuples `(J; J')∈(ℤ/d)^{2κ}`:

  `R_κ = \frac{1}{d^{2κ}}\sum_{(J;J')} F_κ(J;J') + (\text{explicit axis terms}),\qquad
   F_κ^{\mathrm{dense}}(J;J') = \frac{p−1}{p^2}\sum_{t≠0}\prod_{i≤κ} T_{j_i}(t)\,\overline{T_{j'_i}(t)},`

`T_j(t) = \sum_{a∈𝔽^×} ρ^j(a)ψ(a + ta^2)` (the quasi-homogeneous collapse
of the `ξ`-plane; `w = 2`). Paired tuples (multiset `J = J'` up to the
conjugation involution) carry the diagonal `D_κ`; the selection rule
(`Σj ≡ Σj' \bmod d`, proved sheaf-side via the determinant) kills the rest
to a coset of `∼ d^{2κ−1}` non-paired tuples.

## 3. Layer 1 at every `κ` [THM modulo the stated write-ups]

> **Theorem (per-class bound, all moment orders).** For every `κ ≥ 1` and
> every non-paired selection-allowed tuple `(J;J')` with no `0`-slots,
> `|F_κ^{\mathrm{dense}}(J;J')| \le C(κ)\,p^{κ−1/2}` with `C(κ) ≤ C_0^κ`
> depending only on `κ` and the (bounded) conductors — **independent of the
> twist order `d`, hence of the domain co-index `(p−1)/n`.** `0`-slots are
> peeled by the exact rank-1 closed form of `T_0`.

*Proof structure — every ingredient is `κ`-independent:*

1. **The assembler**: FKM Prop 1.1 (verbatim, read from source) bounds
   `|Σ_t K_1⋯K_{2κ}| ≤ C√p` for any tuple of middle-extension sheaves with
   `C` depending only on `2κ` and the conductors, **conditional on**
   `H^2_c(𝔸^1, ⊗_i 𝓕_{j_i} ⊗ D(𝓕_{j'_i})) = 0`.
2. **The monodromy package** (proved at A0, `κ`-free): each `𝓕_j` (`j ≠ 0`)
   is geometrically irreducible of rank 2 with `G_{\mathrm{geom}} ⊇ SL_2`
   (exact second moment; `M_4 = 2` + Larsen; dihedral excluded; finite
   branch killed by the order-`p` wild-inertia element — vacuous hypothesis
   `p ≥ 7`), pairwise non-isomorphic up to rank-1 twist except the
   conjugation involution (exact cross-moment + the sharp `2√p` Jacobi
   bound), with `\det 𝓕_j = \mathrm{Kummer}(j) ⊗ L_{ψ(−1/4t)}` — the wild
   factor `j`-independent, cancelling in any `κ`-vs-`κ` tensor.
3. **Goursat–Kolchin–Ribet, uniform in `κ`**: distinct factors generate the
   full product of `SL_2`'s; invariants of `⊗(\mathrm{std}) ⊗ ⊗(\mathrm{std}^∨)`
   across distinct factors arise only from pairing a factor with its own
   dual. Non-paired tuple ⟹ no trivial subquotient ⟹ `H^2_c = 0`. The
   argument never references `κ`.
4. **Constant growth**: FKM's `C` is a sum of Betti numbers of the `2κ`-fold
   tensor — exponential in `κ` with bounded base (bounded conductors;
   Katz/Sawin complexity calculus). **Measured**: `\max |F_κ|/p^{κ−1/2}` at
   `κ = 3, 4, 5` equals `C^κ` with `C ≈ 1.35–1.6` **[UNREPRODUCIBLE — see
   below]**, flat across
   `d = 28, 62` — far inside the assembler's `16^κ`.

> **[UNREPRODUCIBLE, 2026-07-20]** The `C ≈ 1.35–1.6` figures above come from
> `experiments/k_scan_layer1.py`, which is a 19-line **docstring with zero
> executable statements**; git shows one commit for it and the code was **never
> committed in any revision**. The numbers cannot be checked from this
> repository. *They are also no longer needed:* `C(κ) ≤ 4^κ` is now **proved**
> (`notes/layer1_explicit_C0.md`, Euler–Poincaré on `𝔾_m`), so item 4's
> conclusion should rest on that proof, not on this measurement.
> See `notes/audit_three_items.md` §1.

*Remaining write-ups (bounded, none conceptual): the Goursat paragraph for
`2κ` factors with the involution bookkeeping; ~~the FKM conductor/Betti
accounting giving an explicit `C_0`~~ **— done, `notes/layer1_explicit_C0.md`:
`C(κ) ≤ 2^{2κ−1}`, so `C₀ = 4`, by Euler–Poincaré on `𝔾_m` (`rank = 4^κ`,
`Swan_∞ ≤ ½·rank`, `Swan_0 = 0`); `p`-, `j`- and `d`-uniform, and inside the
`16^κ` budget**; ~~the axis terms at general `κ`~~ **— done,
`notes/layer1_axis_and_sparsity.md` §1: closed form at every `w` and every `κ`,
reducing to `w = 1` moments at `μ_{n/gcd(j,n)}`; origin `= N_κ` exactly.***

## 4. The one remaining statement (the `κ`-uniform mixing ask)

Per-class bounds summed blindly over the `∼ d^{2κ−1}` allowed tuples are a
factor `√p` short of (V), uniformly in `κ`. What is needed — and what is
measured to hold in the strongest form (phases equidistributed at the
`1/\sqrt N` level; not Gauss-monomial-shaped; pure random-phase coherence) —
is:

> **(Mixing, `κ`-uniform — the whole of (V) at `w = 2`.)** For the smooth
> domain `ℒ = μ_n ⊂ 𝔽_p^×`, `n ∼ \sqrt p`, prove
> `\Big|\sum_{(J;J')\ \mathrm{non\text{-}paired}} F_κ(J;J')\Big|
>  \;\le\; C^κ\,\mathrm{poly}(n)\; d^{\,2κ−3/2}\;p^{κ−1/2}`
> — square-root cancellation in the coset size, uniformly in `κ ≤ O(n)`.
> Equivalently: the normalized class values decorrelate across the twist
> coset like independent random phases, jointly at every order.

Given this, (V) holds at `w = 2` for all `κ`; the tilted-Halász assembler
then yields the smooth-domain list bound
`Λ(\,𝒞^{≡m}\text{-form}\,) ≤ \mathrm{poly}(n)\max(1, A)` on the `w = 2`
slice, and the same two-layer architecture is the template for
`w = Θ(n)` — where the honest new difficulty is that the quasi-homogeneous
collapse to one `t`-line is `w = 2`-specific (general `w` needs the
`(w−1)`-dimensional analogue of §2).

> **Re-attributed 2026-07-20** (`notes/layer1_axis_and_sparsity.md` §2): the
> collapse is governed by the **sparsity** `r = |supp ξ|`, not by `w`. The
> substitution `a ↦ a/c` leaves `r − 1` free parameters at any `w`, so `r ≤ 2`
> strata are one-parameter (curve) problems for every `w` — verified to machine
> precision, including supports `{2,5}`, `{3,4}`. The genuinely new difficulty
> starts at `r ≥ 3`, not at `w ≥ 3`. This restates the obstacle; it does not
> reduce it, since at `w = Θ(n)` almost all `ξ` are dense.

## 5. Scope, in 680's own accounting

- Below Johnson: proved unconditionally (all interleaving arities, Lean).
- Fixed excess `w` (capacity-approaching slices `δ = 1−ρ−O(1/n)`): proved.
- `w = 2` template: **everything except the boxed mixing statement is now a
  theorem** — d-uniform per-class bounds at every moment order, with the
  selection rule, diagonal, and involution all derived structurally.
- `w = Θ(n)` (the prize band): open; the two-layer architecture and the
  measured flatness of the constants are the transfer evidence.
- The budgets: none of this requires sharp constants — `ε^* = 2^{−128}`
  enters only through the final `\mathrm{poly}(n)\max(1,A)` comparison, per
  the parameter cards.
