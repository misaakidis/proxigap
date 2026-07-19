# Axis terms at all `(w, κ)`, and the `w > 2` obstruction is really about sparsity

*2026-07-20. Two results. (1) The axis terms of `R_κ` are in closed form at
**every** `w` and **every** `κ`, reducing to `w = 1` moments — closing the last
"remaining write-up" of `layer1_all_k_680.md` §3 besides the Goursat paragraph.
(2) The "quasi-homogeneous collapse is `w = 2`-specific" obstruction is
mis-attributed: the collapse is governed by the **sparsity** `r = |supp ξ|`, not
by `w`. `r ≤ 2` is a one-parameter (curve) problem at every `w`; the genuinely
new difficulty begins at `r = 3`.*

Follows `notes/layer1_explicit_C0.md`. Both results verified numerically; scripts
named at the end.

---

## 0. Setup

    R_κ = #{(a,b) ∈ μ_n^{2κ} : ∑ a_i^j = ∑ b_i^j, j ≤ w}
        = p^{−w} ∑_{ξ ∈ 𝔽_p^w} |P(ξ)|^{2κ},   P(ξ) = ∑_{a∈μ_n} e_p(ξ·(a,…,a^w)).

Stratify `ξ` by its **support** `S = supp(ξ) ⊆ {1,…,w}`, `r = |S|`. The `κ = 3`,
`w = 2` case of this is `jacobi_kernel_w2.md` §4's
`F_3 = F_3^dense + (fold axis) + (linear axis) + (origin)`; the three non-dense
pieces are the `r ≤ 1` strata.

## 1. The `r ≤ 1` strata, closed form, all `w` and all `κ`

**`r = 0` (origin).** `P(0) = n`, so the contribution is exactly

    n^{2κ}/p^w  =  N_κ,

the random-code term itself — not merely bounded by it.

**`r = 1`, `S = {j}`.** Here `P(ξ) = ∑_{a∈μ_n} e_p(ξ_j a^j)`. The map `a ↦ a^j` is
`g_j`-to-one from `μ_n` onto `μ_{n/g_j}`, `g_j = gcd(j,n)`, so
`P(ξ) = g_j·∑_{b∈μ_{n/g_j}} e_p(ξ_j b)` and, by orthogonality,

    ∑_{ξ_j ≠ 0} |P(ξ)|^{2κ}  =  g_j^{2κ}·( p·R⁽¹⁾_κ(n/g_j) − (n/g_j)^{2κ} ),

where `R⁽¹⁾_κ(m) = #{(a,b) ∈ μ_m^{2κ} : ∑a_i = ∑b_i}` is the **`w = 1` moment**.
Hence

> **Axis terms (all `w`, all `κ`).**
>
>     R_κ  =  N_κ  +  p^{−w} ∑_{j=1}^{w} g_j^{2κ}( p·R⁽¹⁾_κ(n/g_j) − (n/g_j)^{2κ} )
>                  +  p^{−w} ∑_{|S| ≥ 2} ∑_{supp ξ = S} |P(ξ)|^{2κ}.

The axis block is **explicit**: it is a `w`-term sum of `w = 1` moments, which are
governed by the fixed-`w` theorem, at the *smaller* subgroups `μ_{n/g_j}`.

**Verified** (`experiments/axis_terms_general.py`): the Fourier identity, the
support stratification summing back to `R_κ`, the `r = 1` closed form per axis,
and `r = 0` `= N_κ` exactly — all to `< 1e−8`, at
`(p,n,w,κ) ∈ {(41,8,2,2), (41,8,2,3), (73,8,2,2), (73,8,3,2), (41,4,2,3),
(73,4,3,3), (41,8,3,2), (73,8,2,3)}`. Note `w = 3` rows: the closed form is not
`w = 2`-specific.

### Budget

Feeding `R⁽¹⁾_κ(m) ≤ C^κ poly(m)(κ! m^κ + m^{2κ}/p)` into the axis block gives

    axis_j  ≤  C^κ poly(n)·( g_j^κ · D_κ/p^{w−1}  +  N_κ ).

- **`w = 2`** (the template): `g_1 = gcd(1,n) = 1`, `g_2 = gcd(2,n) = 2`. So
  `g^κ ≤ 2^κ`, absorbed by the `C^κ` slack, and the `1/p` is pure gain. The axis
  terms are **strictly inside** (V)'s budget, with room.
- **General `w`**: `g_j = gcd(j,n) ≤ min(j,n)`, so the block stays in budget as
  long as `g_j^κ ≤ C^κ p^{w−1}`. For `n = 2^v` (our domain) `g_j = 2^{v₂(j)}`, so
  this is `2^{κ v₂(j)} ≤ C^κ p^{w−1}` — comfortable for the small `j` that
  dominate, but **I have not checked it across the whole `(κ, w)` range**, and it
  is stated as a condition rather than asserted. This is the one loose end here.

## 2. The `w > 2` obstruction, correctly attributed

`layer1_all_k_680.md:115-117` records the difficulty as: *"the quasi-homogeneous
collapse to one `t`-line is `w = 2`-specific (general `w` needs the
`(w−1)`-dimensional analogue of §2)."* That is true as stated but **mis-locates
the difficulty**.

The collapse comes from the substitution `a ↦ a/c` in
`T_j(ξ) = ∑_{a∈𝔽_p^×} ρ^j(a) ψ(∑_k ξ_k a^k)` — available because `T_j` sums over
all of `𝔽_p^×` (the subgroup `μ_n` is detected by `ρ^j`, not by the range):

    T_j(ξ_1,…,ξ_w) = ρ^{−j}(c)·T_j(ξ_1/c, ξ_2/c², …, ξ_w/c^w).

On a stratum of support `S`, normalising one coordinate consumes the one-parameter
group and leaves **`r − 1` free parameters — independent of `w`**:

| `r = |supp ξ|` | free parameters | status |
|---|---|---|
| 1 | 0 | explicit closed form (§1), **any `w`** |
| 2 | 1 | a **`t`-line** — a curve; FKM Prop. 1.1 applies, **any `w`** |
| ≥ 3 | ≥ 2 | genuinely higher-dimensional base — **the real obstruction** |

**Verified** (`experiments/layer1_sparsity_collapse.py`): on a support-`{i,k}`
stratum, `|T_j(ξ)|` depends only on the invariant `ξ_k^i/ξ_i^k` — max spread
`≤ 7.1e−15` (machine precision) over the full `ξ`-grid, at `(p,d,i,k,j)` including
`{2,5}` and `{3,4}`, i.e. supports that only exist for `w ≥ 5` and `w ≥ 4`.

> **Consequence.** `w = 2` is not the boundary of the curve method. The Layer-1
> machinery — FKM Prop. 1.1, the `𝓕_j` monodromy package, GKR, the explicit
> `C₀ = 4` — is a statement about **`r ≤ 2` strata**, and applies at every `w`.
> What `w > 2` adds is not a new kind of `t`-line but the **existence of strata
> with `r ≥ 3`**.

This matches, from the sheaf side, sweep #13's reading of Bombieri–Katz–Weil
(`lit_sweep13_growing_w_monodromy_V.md:114`): *"the saving depends on SPARSITY,
not degree."* Two independent routes now say the parameter is `r`.

### What this does *not* do

It does **not** bound the `r ≥ 3` strata, and those carry the bulk of the mass:
at `w = Θ(n)` the overwhelming majority of `ξ` are dense. Restating the obstacle
more accurately is not progress against it. The honest position:

- `r ≤ 1`: closed form, all `w`, all `κ`. **Done** (§1).
- `r = 2`: reduces to the `w = 2` curve problem. **Still a reduction, not a
  theorem** — the monodromy package for `t ↦ ∑_a ρ^j(a)ψ(a^i + t a^k)` is not
  done. Attempted in `notes/layer1_ik_sheaf_invariants.md`: the rank is derived
  (`= k` for `i < k`) and confirmed at `k = 2, 3`, but **`Swan_∞` is not
  determined at all**, so there is no `C₀` for these sheaves, and irreducibility /
  `G_geom` / distinctness / determinant are untouched.
  *(Updated: `Swan` now derived — `C₀ = k²`, and it is harmless because
  `k ≤ w < κ` wherever (V) has content and `16^κ(2κ)!` absorbs `k^{2κ}`. The
  blocker is now only `H²_c = 0`.)*
- `r ≥ 3`: open. Needs either a fibration of the `(r−1)`-dimensional base into
  curves with uniformity in the fibration parameter, or higher-dimensional
  machinery (Katz *Sommes exponentielles*, Fouvry–Katz stratification), or the
  sparsity-pricing route of sweep #13 §V.

And Layer 2 — the `κ`-uniform mixing box, a factor `√p` short uniformly in `κ` —
is untouched by any of this, as always.

---

*Reproduction:* `experiments/axis_terms_general.py` (§1, four claims, each able to
fail) · `experiments/layer1_sparsity_collapse.py` (§2, the `r = 2` collapse).
