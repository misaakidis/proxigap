# The `{𝓕_j}` family IS Katz–Tiep's `F(2,1,ρ^j)` — A0(2) becomes a citation

*2026-07-20. From `refs/kt18_141.pdf` = Katz & Tiep, **Exponential sums,
hypergeometric sheaves, and monodromy groups** (book). This identifies the
corpus's twist family with a family Katz and Tiep study in full, and converts
A0(2)'s monodromy determination from a measured Diophantine argument into a
citation.*

## 1. The identification

Katz–Tiep study (their (0.0.0.1), Definition 7.3.1) the one-parameter families

    F(A, B, χ) :  t ↦ − Σ_x ψ(x^A + t x^B)·χ(x),     A > B > 0, gcd(A,B)=1, p ∤ AB.

The corpus's `T_j(t) = Σ_a ρ^j(a)ψ(a + t a²)` is this family at **`(A,B) = (2,1)`**,
after the rescaling `a = b/s` with `s² = t`:

> **`T_j(t) = − ρ^{−j}(s) · F(2,1,ρ^j)(1/s)`, where `s² = t`.**

**Verified to `1.1·10⁻¹⁴` over 1200 checks** at `(p,d) = (41,8), (73,8), (97,16),
(193,8)`, all `j = 1..3`, all `s`.

The `√t` is exactly a **`[2]`-Kummer pullback** — so `𝓕_j` is a twist of the
`[2]`-pullback of `F(2,1,ρ^j)`, and in particular `G°_geom` is **the same** for
both (pullback along `[2]` restricts to an index-2 subgroup of `π₁`, which does
not change the identity component).

## 2. What this gives: A0(2) as a theorem with a citation

> **Katz–Tiep, Theorem 10.1.5.** *"Suppose `A − B = 1` and `F(A,B,θ)` has infinite
> `G_geom`. Then `G°_geom = SL_D` (for `D :=` the rank of `F(A,B,θ)`), and
> `F(A,B,θ)` has `G_geom = {γ ∈ GL_D | det(γ)^p = 1}`."*

**Our case is exactly `A − B = 2 − 1 = 1`, with `D = 2`.** So, conditional on
`G_geom` being infinite:

- **`G°_geom = SL₂`** — this is A0(2), now cited rather than measured;
- **`G_geom = {γ ∈ GL₂ : det(γ)^p = 1}`** — *sharper* than the corpus's
  `G_geom ⊇ SL₂`, and it independently confirms my §6.7.2 derivation that
  `det 𝓕_j` has **finite** geometric monodromy (there: Kummer image `μ_d`,
  Artin–Schreier image `⊆ ℤ/p`; here: `det^p = 1` exactly).

### Excluding the finite case

> **Katz–Tiep, Theorem 2.4.4** (from the introduction): *"if such a sheaf `H` in
> characteristic `p` has wild part of dimension `1 ≤ w < (p−1)/2`, then its
> geometric monodromy group `G_geom` is either **infinite**, or **finite but
> imprimitive** (unless `H` has rank 2 and `p = 5`)."*

Our sheaf has **wild part of dimension `w = 1`** (Addendum 4 of
`E4_derivation_route.md`: breaks `(0,1)` at `∞`). So for `p > 3` — and, since we
are rank 2, **`p ≠ 5`** — the dichotomy is: infinite, or finite **imprimitive**.
Finite imprimitive is the dihedral/induced case, which the corpus already
excludes by its exact cross-moment test.

> **Citation chain replacing A0(2)'s measured argument:**
> Thm 2.4.4 (`w=1`, `p > 3`, `p ≠ 5`) ⟹ infinite **or** finite imprimitive;
> corpus's dihedral exclusion kills imprimitive;
> Thm 10.1.5 (`A−B=1`) ⟹ **`G°_geom = SL₂`, `G_geom = {det^p = 1}`**. ∎

**Note the hypothesis change**: the corpus's `p ≥ 7` (excluding `A₄/S₄/A₅`) is
replaced by `p > 3, p ≠ 5` — *weaker*, and with the rank-2/`p=5` exception now
named explicitly rather than absorbed.

## 3. It also confirms Addendum 6's hypergeometric identification

> **Katz–Tiep, Theorem 10.1.1** (`[KT6, 3.10]`): *"`[A]^* H_{big,A,B,χ} ≅
> [t ↦ −At/B]^* F(ψ_{−B}, A, B, χ^A)`"* for `χ^A ≠ 1`, with
> `H_{big,A,B,χ} := Hyp(Char(A); Char(B,χ))`.

So `F(2,1,ρ^j)` **is** a Kummer pullback of an explicit hypergeometric sheaf —
independently confirming `E4_derivation_route.md` Addendum 6, which reached the
same conclusion from the Mellin transform being a Gauss×Jacobi product. **Two
independent derivations, one elementary and one cited.**

And their §§10.2–10.3 *"completely determine their monodromy groups"*, so the
finite cases are classified there too.

## 4. Status and scope

| claim | status |
|---|---|
| `T_j(t) = −ρ^{−j}(s)F(2,1,ρ^j)(1/s)`, `s²=t` | **[THEOREM]**, elementary; verified `1.1·10⁻¹⁴`, 1200 checks |
| `𝓕_j` = twist of `[2]^*F(2,1,ρ^j)`; same `G°_geom` | **[DERIV]** |
| `G°_geom = SL₂`, `G_geom = {det^p=1}` | **[FACT-L]** — Katz–Tiep Thm 10.1.5, *given* infinite |
| infinite-or-imprimitive dichotomy | **[FACT-L]** — Thm 2.4.4, needs `w=1`, `p>3`, `p≠5` |
| imprimitive excluded | **[MEASURED]** — corpus's cross-moment test (unchanged) |
| `F(2,1,χ)` is a Kummer pullback of a hypergeometric | **[FACT-L]** — Thm 10.1.1; = Addendum 6 |

**What I have not done**: read §§10.2–10.3 to check whether the finite cases they
classify include anything that could occur for `(A,B,χ) = (2,1,ρ^j)` at our
parameters — i.e. whether the corpus's dihedral exclusion is even needed, or
whether Katz–Tiep already settle it. **That is the obvious next read**, and it
could remove the last measured step from A0(2).

**Caveat.** The transfer of `G_geom` (as opposed to `G°_geom`) across the
`[2]`-pullback and the `ρ^{−j}(s)` twist needs care — pullback can change
`G_geom` by an index-2 subgroup. The **identity component** claim is safe; any
statement about the full `G_geom` of `𝓕_j` should be re-derived rather than
quoted.

## 5. Why this matters for the reviewers' concerns

Both external reviewers flagged that Layer 1 rests on measured monodromy inputs.
**A0(2) — the biggest of those — now has a published theorem behind it.** The
corpus's Diophantine-monodromy work is not wasted: it independently corroborates
a result Katz and Tiep prove, and it supplies the imprimitive exclusion in a form
their Thm 2.4.4 leaves open. But "measured, not proved" no longer applies to the
`G°_geom = SL₂` step.

---

## 6. §§10.2–10.3 read — A0(2) is CLOSED, and the dihedral exclusion is unnecessary

*§10.2 is "The `(A,1)`-case" — exactly ours. Theorem 10.2.4 assumes `D ≥ 3`, but
**Remark 10.2.5 treats `D = 2` explicitly**, which is our rank.*

### Remark 10.2.5, verbatim (our case)

> *"For `H := H_{big,2,1,θ}`, we have `p` odd, and its determinant is
> `L_ψ ⊗ L_{χ₂}`, so when its `G_geom` is infinite, it must be
> `{γ ∈ GL₂ | det(γ)^{2p} = 1}`. Thus **`F(2,1,θ)` will have
> `G_geom = {γ ∈ GL₂ | det(γ)^p = 1}`**. Again by Theorem 2.4.4, **`G_geom` for
> `F(2,1,χ)` will be infinite for `p > 5`**. In fact for `p = 3`, `G_geom` is
> finite precisely when `χ = χ₂`, and for `p = 5` `G_geom` is infinite for all
> nontrivial `χ`."*

### What this settles

> **For `p > 5`: `G_geom(F(2,1,χ)) = {γ ∈ GL₂ : det(γ)^p = 1}`,
> unconditionally — hence `G°_geom = SL₂`.**

**The corpus's dihedral/imprimitive exclusion is NOT NEEDED.** Katz–Tiep settle
the infinite-vs-finite dichotomy outright at `p > 5`; there is no residual case
to kill by measurement. §2's citation chain simplifies to a single step.

**The finite cases are completely classified** (Theorem 10.2.6): `G` is finite
iff one of (i)–(v). For `A = 2` with `χ` nontrivial, only (i) can hold
(`p > 2`, `A = (q+1)/2` forces `q = 3`, i.e. `p = 3`, with `χ = 1` or `χ₂`) —
matching Remark 10.2.5's "for `p = 3`, finite precisely when `χ = χ₂`".

### This also locates my specialist §5 concern exactly

`χ = ρ^j` is the quadratic character `χ₂` **precisely when `j = d/2`** — the index
`specialist_review_layer1.md` §5 singled out as carrying FKM's special involution,
and the same index the corpus's "`d = 2` is degenerate" observation points at.

> **Katz–Tiep confirm `j = d/2` is the exceptional index — but only at `p = 3`.**
> For `p > 5` it is as good as any other `j`. So the concern was correctly
> *located* and is *empty at every prime that matters*.

### The determinant, independently corroborated

Remark 10.2.5 states `det H_{big,2,1,θ} = L_ψ ⊗ L_{χ₂}` — an Artin–Schreier times
a Kummer. That is **the same shape as A0(3)/E4's
`det 𝓕_j = c_j·L_{χ_(j)} ⊗ L_{ψ(−1/4t)}`**, now from the published side. It also
re-confirms the finite-order determinant used in `specialist_review_layer1.md`
§6.7.2 (`det^{2p} = 1` upstairs, `det^p = 1` after the `[A]`-pullback).

### Revised status of A0

| A0 item | before | now |
|---|---|---|
| (1) rank 2, irreducible | measured + Diophantine | **derived** (GOS + FT of `[2]_*`), §2–3 of specialist review |
| (2) `G_geom ⊇ SL₂` | measured (2nd moment, Larsen, dihedral exclusion) | **CITED** — Katz–Tiep Rem. 10.2.5, `p > 5`, unconditional |
| (3) `det = Kummer ⊗ L_ψ` | `[MEASURED exact]`, E4 unwritten | **derived** (E4 Add. 4/6) **+ corroborated** (Rem. 10.2.5) |
| (4)/(5) twist-distinctness | measured | unchanged — still the corpus's own |

**Two of A0's four inputs are now published theorems, and a third is derived
three ways.** What remains genuinely the corpus's own is the twist-distinctness
(4)/(5) — which is exactly what FKM's Def. 2.1(4)/Remark 2.2 needs, and which no
external source covers because the *family* `{𝓕_j}_j` across `j` is the corpus's
own construction.

### Caveats

- The `p > 5` threshold is Katz–Tiep's; the corpus's `p ≥ 7` was *stricter*, so
  nothing breaks — but the write-up should quote `p > 5` and cite, not `p ≥ 7`
  and argue.
- `G_geom` vs `G°_geom` across the `[2]`-pullback and the `ρ^{−j}(s)` twist still
  needs care (§4 caveat stands). Rem. 10.2.5 already accounts for the `[A]`-pullback
  on *their* side (`det^{2p} → det^p`); our extra twist is not covered by it.
- I have **not** read §10.3 (the `(A,B)`-case, `B ≥ 2`) in detail — it is not
  needed for `(2,1)`, but would matter if the programme ever moves to `w > 2`,
  where the analogous family may have `B ≥ 2`.

---

## 7. A0(4) twist-distinctness — a wrong prediction that yields a proof

### 7.1 The prediction, and its refutation

`H_{big,2,1,χ} = Hyp(Char(2); Char(1,χ)) = Hyp(1, χ₂; χ)`, and twisting shifts all
characters: `Hyp(1,χ₂;χ) ⊗ L_ν = Hyp(ν, νχ₂; νχ)`. Matching the upstairs multiset
`{1,χ₂} = {ν,νχ₂}` forces `ν ∈ {1, χ₂}`, giving twist-class `{χ, χ₂χ}`. Since
`χ₂ = ρ^{d/2}`, I predicted **`𝓕_j ≅ 𝓕_{j+d/2} ⊗ (rank 1)`**, hence
`|T_j(t)| = |T_{j+d/2}(t)|`.

**REFUTED.** `max‖T_j|−|T_{j+d/2}‖` is `10.2, 15.4, 17.5, 25.1` at
`(p,d) = (41,8), (73,8), (97,16), (193,8)` — the **same order as unrelated
control pairs** (`10.3, 14.4, 17.4, 24.5`). No isomorphism.

### 7.2 The error, and what it reveals

Theorem 10.1.1 reads `[A]^*H_{big,A,B,χ} ≅ [t↦−At/B]^*F(ψ_{−B},A,B,**χ^A**)`.
The `F`-parameter is **`χ^A`**, not `χ`. So `F(2,1,ρ^j)` corresponds to
`H_{big,2,1,β}` with **`β² = ρ^j`** — `β` is a *square root* of our parameter.

**I applied the twist-class relation at the wrong level.** The class `{β, χ₂β}`
is exactly the pair of square roots of a single `ρ^j`; both pull back to the
*same* `F(2,1,ρ^j)`. The `[2]`-pullback **quotients out precisely that
ambiguity** — it does not identify different `j`.

### 7.3 …which gives a derivation of A0(4)

Running it correctly:

    𝓕_j ≅ 𝓕_{j'} ⊗ (rank 1)
      ⟺ Hyp(1,χ₂;β_j) ≅ Hyp(1,χ₂;β_{j'}) ⊗ L_ν        (β_i² = ρ^i)
      ⟺ ν ∈ {1, χ₂}  and  β_j = ν·β_{j'}
      ⟺ β_j ∈ {β_{j'}, χ₂β_{j'}}
      ⟺ β_j² = β_{j'}²        (since (χ₂β)² = β²)
      ⟺ ρ^j = ρ^{j'}  ⟺  j = j'.

> **A0(4) — pairwise twist-distinctness of `{𝓕_j}` — follows from the
> hypergeometric isomorphism classification.** The twist-ambiguity is *exactly*
> the square-root ambiguity in `β`, and squaring kills it.

This is the input FKM Def. 2.1(4) / Remark 2.2 needs, and it was **the last
genuinely corpus-owned, measured step** in the monodromy package.

### 7.4 Honest scope

- ~~The hypergeometric isomorphism criterion is standard `[Ka-ESDE, ch. 8]`;
  I have **not** quoted the precise statement.~~ **CLOSED 2026-07-19** — located
  and quoted; see §7.4bis. My working citation "Th. 8.4.2" was **wrong**: 8.4.2
  is the basic-properties theorem. The criterion is **Cor. 8.5.3.1**.
- ~~Hypergeometrics are classified up to **multiplicative translation**~~ — the
  concern is void: Cor. 8.5.3.1 asserts uniqueness of `λ` *together with* the
  character sets, so translation is **tracked, not quotiented**. Isomorphism on
  the same base is exactly what the corollary classifies.

### 7.4bis The criterion, quoted (ESDE, book p. 277 = PDF p. 282)

> **Corollary 8.5.3.1** Let `𝓕` be an irreducible middle extension sheaf on
> `𝔾_m` whose Euler characteristic `χ(𝔾_m, 𝓕) = −1`. Then there exists a
> **unique** `λ ∈ k^×` and **unique disjoint** sets of `χ`'s and `ρ`'s such that
> `K ≅ 𝓗_λ(!, ψ; χ's; ρ's)`.
>
> *proof.* The existence is given by the theorem [8.5.3]. The `χ`'s (resp. the
> `ρ`'s) with their multiplicities are precisely the tame characters which occur
> in the `I(0)`-semisimplification of `𝓕` as `I(0)`-representation (resp. in the
> `I(∞)`-semisimplification). The uniqueness of `λ` results from the following
> general lemma.

**Disjointness is defined at book p. 262 (PDF 267), in (8.4.1):**

> We say that the `χ`'s and the `ρ`'s are **disjoint** if `(n,m) ≠ (0,0)` and if
> we have `χ_i ≠ ρ_j` for any `i = 1,…,n` and any `j = 1,…,m`. [Thus if either
> `n = 0` or if `m = 0`, but `n+m ≠ 0`, then disjointness holds automatically.]

**Our disjointness check.** `𝓜_j` is type `(2,1)` with upstairs `{1, χ₂}` and
downstairs `{β_j}`, `β_j² = ρ^j`. Disjointness `⟺ β_j ∉ {1, χ₂} ⟺ β_j² ≠ 1 ⟺
ρ^j ≠ 1 ⟺ j ≢ 0 (mod d)`. **So the criterion applies for every `j ≠ 0`** —
and `j = 0` is the degenerate coset (`T_0` is the full sum, not a twist class),
already excluded everywhere in the assembly. `χ(𝔾_m,·) = −1` holds since
`𝓗` is hypergeometric (Thm. 8.4.2(1) gives `χ = −1` for `Hyp`).

**Consequence for §7.3**: the argument at lines 218–223 is now run against a
quoted statement with its hypotheses verified, not against memory.
- The transfer across the `[2]`-pullback and our `ρ^{−j}(s)` twist carries the
  same caveat as §4.
- **This does not replace the corpus's measurement** — it explains it. The
  cross-moments (`2/√p`, constant saturated at 2) remain the empirical check,
  and now have a structural reason.

### 7.5 A0 status, final

| input | status |
|---|---|
| (1) rank 2, irreducible | **derived** (GOS; `FT([2]_*)`) |
| (2) `G_geom ⊇ SL₂` | **cited** — Katz–Tiep Rem. 10.2.5, `p > 5`, unconditional |
| (3) `det = Kummer ⊗ L_ψ` | **derived** 3 ways **+ corroborated** (Rem. 10.2.5) |
| (4)/(5) twist-distinctness | **derived** — §7.3, from the hypergeometric classification |

**All four A0 inputs now have derivations or citations.** None rests on
measurement alone. The measurements remain as independent corroboration — which,
given that three of my inferences this session were wrong and the measurements
were always right, is the correct division of trust.

### 7.6 Tally

This is the **eleventh** instance of the session pattern — my structural
prediction was wrong, the computation refuting it was right — but the first where
diagnosing the error *produced the proof of the thing the prediction threatened*.
Worth noting as the useful failure mode: a wrong prediction sharp enough to test
is worth more than a vague correct one.
