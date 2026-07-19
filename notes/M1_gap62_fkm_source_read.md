# M1 §6.2: reading the actual FKM source

*2026-07-20. Closing (partly) the second M1 gap by reading Fouvry–Kowalski–Michel,
**A study in sums of products** (dated Feb 23 2017), rather than the corpus
paraphrase. Retrieved via `people.math.ethz.ch/~kowalski/sums-of-products.pdf`;
the corpus's own WebFetch gotcha applies (tool can't parse the PDF but saves it —
`Read` with `pages=`).*

## 1. Proposition 1.1 — the corpus quote is VERBATIM correct

> **Proposition 1.1** (p. 3). *Let `k ⩾ 1` and let `𝓕 = (𝓕_i)` be any `k`-tuple
> of ℓ-adic middle-extension sheaves on `𝔸¹_{𝔽_p}` such that the `𝓕_i` are of
> weight 0, and let `𝒢` be an ℓ-adic middle-extension sheaf of weight 0. Let
> `K_i` be the trace function of `𝓕_i` and `M` that of `𝒢`. If*
> `H²_c(𝔸¹ × 𝔽̄_p, ⊗_i 𝓕_i ⊗ D(𝒢)) = 0`
> *then we have* `|Σ_{x∈𝔽_p} K_1(x)⋯K_k(x)·conj(M(x))| ⩽ C√p`, *where `C ⩾ 0`
> depends only on `k` and on the conductors of the `𝓕_i` and of `𝒢`.*

**`lit_sweep16_validation_fkm_fit.md`'s quotation is exact.** That citation
stands, and so does "Prop 1.1 takes an arbitrary `k`-tuple of *different*
sheaves."

## 2. My §6.2 citation was wrong

I wrote "Katz *ESDE* 8.11.5". FKM locate the Goursat–Kolchin–Ribet criterion in
**Katz *ESDE* §1.8** (their introduction, p. 3: *"the so-called
Goursat-Kolchin-Ribet criterion, as developed by Katz"*, cited as `[17, §1.8]`).
**I invented the section number.** Corrected.

## 3. The big find: my parity criterion IS FKM's "normal"

> **Definition 1.3** (Normal tuples, p. 4). *(1) We say that `γ` is **normal** if
> there exists some `γ ∈ PGL₂(𝔽̄_p)` such that `|{1 ⩽ i ⩽ k : γ_i = γ}|` is
> **odd**.*

That is **exactly** `M1_goursat_2kappa.md` Lemma 5.1 — "if some class has odd
multiplicity, there are no invariants". Independently rediscovered, and FKM's
`Example 1.4(1)` confirms the complement:

> *The basic example of a pair `(γ,σ)` which is not `r`-normal arises when `k` is
> even and it is of the form `((γ_1,γ_1,…,γ_{k/2},γ_{k/2}), (1,c,…,1,c))`* — p. 5.

i.e. **pairs of equal indices with one member conjugated**. That is precisely the
corpus's notion of a **paired** tuple. So the parity criterion and the
paired/non-paired dichotomy are FKM's own, under different names.

Their `r`-normality (Def. 1.3(2)) refines this to a **mod-`r` condition on the
difference between slots with `σ_i = 1` (identity) and `σ_i = c` (dual)** — the
finer bookkeeping that our determinant/selection rule plays the role of.

## 4. The involution is a *named* object with a dedicated criterion

> **Definition 1.2** (p. 4) defines `Aut₀^d(𝓕) = {γ ∈ PGL₂(𝔽̄_p) : γ^*𝓕 ≃ D(𝓕) ⊗ 𝓛`
> for some rank 1 `𝓛}`, and: *"for a sheaf with `Aut₀(𝓕) = 1` … either
> `Aut₀^d(𝓕)` is empty, or it contains a single element, and the latter is an
> involution `ξ_𝓕² = 1`. If this second case holds, we say that `ξ_𝓕` is the
> **special involution** of `𝓕`. (For instance … for hyper-Kloosterman sums
> `𝒦ℓ_r` with `r` odd, there is a special involution which is `x ↦ −x`.)"*

**This is structurally our situation**, and the worked example is literally
`x ↦ −x`. Theorem 1.5(2) then has a dedicated clause: `H²_c = 0` provided
*"`𝓕` has a special involution `ξ`, `p > r`, and `(γ,σ)` is `r`-normal **with
respect to `ξ`**"*.

> **So the "involution bookkeeping" M1 asked for is a known, named phenomenon
> with a matching criterion in the literature.** §9's finding — that for `j ≠ d/2`
> the conjugate index does *not* pair — is the statement that `Aut₀^d(𝓕_j)` is
> **empty** for those `j`, i.e. **no special involution**, which puts us in
> Thm 1.5(2)'s *first* clause (plain `r`-normality), the simpler one.

## 5. Two hypotheses the corpus has NOT checked

### 5.1 FKM's `H²`-criteria are stated for ONE sheaf

Proposition 1.1 is general in the `𝓕_i` — but it is **conditional**. The tools
FKM give for *verifying* the hypothesis (Thm 1.5, Cor 1.6, Cor 1.7) are all
stated for **one bountiful sheaf `𝓕` with `PGL₂` translates `γ_i` and Galois
twists `σ_i`**, not for a tuple of genuinely different sheaves.

Our Layer-1 tensor `⊗𝓕_{j_i} ⊗ D(𝓕_{j'_i})` has **different** sheaves. FKM do say
(p. 2) *"or indeed with factors `K_i(x)` which are not directly related. Such
cases will be also handled in this paper"* — so §2's general framework presumably
covers it, **but §2 has not been read**, and the intro-level criteria do not
apply as-is.

> **Caveat for the corpus**: "FKM Prop 1.1 *is* Layer 1" is right about the
> **assembler**. It does **not** follow that FKM also supplies the `H²`-vanishing
> check in our multi-sheaf setting. That is still the open obligation.

### 5.2 Our sheaves may not be "bountiful"

Definition 1.2 requires the geometric monodromy group to be **equal to** `SL_r`
or `Sp_r`, and `Aut₀(𝓕)` trivial. A0(2) gives `G_geom ⊇ SL₂`; A0(3) gives
`det 𝓕_j = Kummer(j) ⊗ L_{ψ(−1/4t)}`, which is **non-trivial**, so
`G_geom ≠ SL₂` on the nose. Presumably fixable by a rank-1 twist (FKM's
definitions allow `⊗𝓛` throughout), **but that normalisation has not been done**,
and "bountiful" is the hypothesis of every criterion in §1.

## 6. Status of §6.2

| item | status |
|---|---|
| Prop. 1.1 verbatim; corpus quote exact | **CONFIRMED** |
| my "ESDE 8.11.5" citation | **WRONG** — it is ESDE §1.8 |
| parity criterion = FKM "normal" (Def. 1.3(1)) | **CONFIRMED** — independent rediscovery |
| "paired" = FKM's non-normal Example 1.4(1) | **CONFIRMED** |
| involution = FKM "special involution" (Def. 1.2) | **CONFIRMED**, example is `x ↦ −x` |
| §9's result ⟹ `Aut₀^d(𝓕_j)` empty for `j ≠ d/2` | **[DERIV]** — puts us in the simpler clause |
| FKM's `H²` criteria cover our multi-sheaf tensor | **[OPEN]** — §2 unread |
| our `𝓕_j` are "bountiful" (`G_geom = SL₂`, `Aut₀ = 1`) | **[OPEN]** — determinant not normalised |

**Net.** §6.2 is *substantially advanced*, not closed. The good news is
structural: the criterion the corpus (and my M1 note) arrived at independently —
parity of multiplicities, refined by a duality/involution count — **is FKM's own
`normality` framework**, so the write-up can cite Def. 1.3 rather than
reconstruct it. The remaining obligations are now precise: read §2 for the
multi-sheaf framework, and normalise the determinant so "bountiful" applies.

**Next**: read `sums-of-products.pdf` §2 ("A general framework", pp. 8–16) for
the different-sheaves case. That is the section that decides whether Layer 1 can
cite FKM for the hypothesis as well as the conclusion.
