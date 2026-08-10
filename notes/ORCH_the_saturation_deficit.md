# **RETRACTED IN PART (2026-08-10, `EXPT_the_deficit_is_not_realised.md`, commit 08463bc; adjudicated
# in `ORCH_the_deficit_dissolves.md`): the deficit is NOT realised at `ρ = 1/4` — the bracket table is
# safe on this ground — and §3's saturation claim at `ρ = 1/2` is FALSE by measurement (sector max 9
# vs construction 3, exhaustive at q=97). The measured excess is q-shrinking and rate-independent —
# the pigeonhole term, not the rate structure. §1's cocycle stands as algebra, but the disjointness
# mechanism is the support involution, which is scalar-free — so disjointness SURVIVES
# projectivisation: 23 live classes, not 62.**
#
# THE SATURATION DEFICIT: why `ρ = 1/2` is safe and the other three rates are not. **The rotation and
# reflection are NOT independent on syndrome space** — `R\,T_ζ\,R^{−1} = ζ^{\,n+k−1}\,T_{ζ^{−1}}`, a
# central extension of `D_n` by scalars whose cocycle `ζ^{n+k−1}` is exactly the obstruction behind the
# measured disjointness. **Projectively the scalar vanishes and the action is honestly `D_n`** — so the
# disjointness may be a linear artefact, and the right configuration space is projective. In the
# radial/angular split: **rotation-invariance is a SUPPORT condition, free in the values; reflection is
# a VALUE relation on a palindromic support.** And the consequence that matters:
# **the rotation-invariant sector has dimension `(1−ρ)u` while the coset construction yields exponent
# `(u/2)H(ρ)`. These are EQUAL at `ρ = 1/2` — one bit per dimension, saturated — and the deficit grows
# as `ρ` falls: `0.34u` at `1/4`, `0.60u` at `1/8`, `0.77u` at `1/16`.** That is precisely where the
# external family lives, and it is where to hunt.

*Attacking the `ρ ≠ 1/2` brackets. **[verify]** marks hand arithmetic. §5 is the brief now dispatched.*

---

## 1. THE NON-INDEPENDENCE, EXACTLY

On syndrome coordinates `a = (a_k,…,a_{n−1})`, with `c := n+k−1`:

  `(T_ζ a)_j = ζ^{\,j}a_j`,  `(R\,a)_j = a_{\,c−j}`.

Then `(R T_ζ a)_j = ζ^{\,c−j}a_{c−j}` while `(T_{ζ^{−1}}R\,a)_j = ζ^{−j}a_{c−j}`, so

> **`R\,T_ζ\,R^{−1} = ζ^{\,n+k−1}·T_{ζ^{−1}}`.**

The dihedral relation **times a scalar**. So the linear action of `⟨T,R⟩` on `𝔽_q^{\,n−k}` is **not
`D_n` but a central extension of it by `μ_n`**, with cocycle `ζ^{\,n+k−1}`. Two consequences.

- **This is the mechanism behind the measured disjointness.** Requiring a syndrome to be fixed by both
  a rotation of order `m` and a reflection forces `2r ≡ n+k−1 \pmod m`; with `n` and `k` both powers of
  `2`, `n+k` is even, so **`c = n+k−1` is odd at all four prize rates** while `2r` and `m` are even.
  Unsolvable. **[verify]** *(Rate-independent — the `ρ=1/2` argument generalises.)*
- **Projectively the scalar disappears.** On `P(𝔽_q^{\,n−k})` the action is honestly `D_n`, and the
  experimentalist established independently that the projective syndrome point is the right
  configuration space (the incidence count is scalar-invariant). **So the disjointness may be an
  artefact of the linear action.** Whether projectively-fixed-by-both syndromes exist is **open and
  cheap to decide**, and it decides whether the dihedral conjecture has `23` or `62` live classes.

## 2. THE RADIAL / ANGULAR SPLIT

`𝔽_q^* ≅ μ_n × (𝔽_q^*/μ_n)` since `n ∣ q−1` — every nonzero syndrome coordinate has an **angular part**
in `μ_n` and a **radial part** in the quotient. Against that decomposition:

| | acts by | constrains | leaves free |
|---|---|---|---|
| **rotation `T_ζ`** | multiplication by `ζ^{\,j} ∈ μ_n` — **purely angular** | the **SUPPORT**: `T_ζ a = c·a` forces `ζ^{\,j}` constant on `\mathrm{supp}(a)`, i.e. `\mathrm{supp} ⊆ j_0 + h·ℤ` | **all values** |
| **reflection `R`** | permutation `j ↦ c−j` | a **VALUE relation** `a_j = λ a_{c−j}` on a palindromic support | half the values |

> **Rotation-invariance is a radial/support condition that is free in the angular data. Reflection is
> an angular relation tied across a palindromic support.** They constrain orthogonal data, which is
> why they compose so badly — and the scalar cocycle of §1 is the precise price of trying to have both.

## 3. THE SATURATION DEFICIT — the actual attack

**Dimension of the rotation-invariant sector.** The syndrome window `[k,n−1]` has `n−k` positions;
`μ_h`-invariance keeps those in one residue class mod `h = n/u`, leaving

  **`\dim = (n−k)/h = (1−ρ)\,u`** free coordinates. **[verify]** *(At `ρ=1/2`: `u/2` ✓.)*

**Count the coset construction extracts.** By the descent, the zero set is `ρu+1` cosets out of `u`
with a prescribed subset sum; Lam–Leung forces `S∖\{α_0\}` to be a union of antipodal pairs, so

  **`Λ^{\rm rot}_u = C(u/2−1,\ ρu/2)`, `\log_2 Λ^{\rm rot}_u ≈ (u/2)H(ρ)`.** **[verify]**
  *(At `ρ=1/2`: `C(u/2−1,u/4)` ✓ the banked form, and this re-derives the bracket table's curve at all
  four rates rather than assuming it.)*

Now compare, in units of `u`:

| `ρ` | sector dimension `(1−ρ)u` | construction exponent `(u/2)H(ρ)` | **deficit** |
|---|---|---|---|
| **`1/2`** | `0.500\,u` | `0.500\,u` | **`0` — SATURATED** |
| `1/4` | `0.750\,u` | `0.406\,u` | **`0.344\,u`** |
| `1/8` | `0.875\,u` | `0.272\,u` | **`0.603\,u`** |
| `1/16` | `0.938\,u` | `0.169\,u` | **`0.769\,u`** |

**[verify]**

> **At `ρ = 1/2` the coset construction saturates its own symmetry sector — one bit of list per
> dimension of invariant syndrome space. At every other rate it leaves a deficit, and the deficit grows
> as the rate falls.**
>
> **That is a structural reason to expect the bracket table to be wrong at `ρ ≠ 1/2` and right at
> `ρ = 1/2`** — and it independently predicts the external family's behaviour, which is strong away
> from rate `1/2` and collapses at it. Two accounts, one shape.

## 4. WHAT IT WOULD COST, IF THE EXTERNAL COUNT IS A LIST COUNT

The scanner reports their count as `C(u, 2ρu+2)`, i.e. exponent `u·H(2ρ)`, **with the caveats that it
counts good `z` values on a line (an MCA quantity, not `Λ`) and that the paper has an unresolved
internal `C(s,r)`-vs-`C(s/2,r)` step.** Taking it at face value *as if* it were a list count, the
budget crossing moves from `u_c = 2β/H(ρ)` to `u_c' = β/H(2ρ)`: **[verify]**

| `ρ` | banked `u^*` → `δ^*` | hypothetical `u^{*\prime}` → `δ^{*\prime}` | change |
|---|---|---|---|
| `1/2` | `256` → `0.49609375` | `H(1)=0` ⟹ **no constraint** | **none — collapses ✓** |
| `1/4` | `256` → `0.74609375` | `128` → `0.74218750` | **down one rung** |
| `1/8` | `256` → `0.87109375` | `128` → `0.86718750` | **down one rung** |
| `1/16` | `512` → `0.935546875` | `128` → `0.92968750` | **down two rungs** |

That the `ρ=1/2` row collapses on its own is a **consistency check on my reading of their formula**, not
a result. **Nothing here is banked. It is the size of the exposure, computed so the measurement knows
what it is looking for.**

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. The `ρ ≠ 1/2` exposure acquires a mechanism, a number, and a
place to look.

Owned this round: the **exact non-independence** `R T_ζ R^{−1} = ζ^{n+k−1}T_{ζ^{−1}}`, identifying the
linear action as a central extension of `D_n` whose cocycle is the obstruction behind the measured
disjointness, **with `c = n+k−1` odd at all four rates** (so the `ρ=1/2` argument generalises) and the
observation that **projectively the scalar vanishes**, making the disjointness possibly a linear
artefact and the `23`-vs-`62` class count decidable; the **radial/angular reading** — rotation
constrains the support and is free in the values, reflection is a value relation on a palindromic
support; the **re-derivation of `Λ^{\rm rot}_u = C(u/2−1,ρu/2)` at all four rates** from Lam–Leung,
grounding the bracket table's curve rather than assuming it; and the **saturation deficit** — the
rotation sector has dimension `(1−ρ)u` against a construction exponent `(u/2)H(ρ)`, **equal at
`ρ=1/2`, deficient by `0.34u`, `0.60u`, `0.77u` at the other three** — which is both a reason to doubt
those brackets and a place to hunt.

**Not claimed:** any change to the brackets; that the external count is a list count (§4 is an exposure
calculation under an explicitly unverified reading); that the deficit is *achievable* — a gap between
dimension and count is an opportunity, not a construction; the `[verify]` arithmetic.

**Dispatched to the opus experimentalist:** §5's brief — the projective-disjointness decision, and an
exhaustive hunt at `ρ = 1/4` for rotation-sector words beating `C(u/2−1,ρu/2)`. **The deficit says
where; the measurement says whether.**
