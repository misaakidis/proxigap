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
