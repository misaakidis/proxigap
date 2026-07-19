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

---

## 7. §2 read — the multi-sheaf gap is CLOSED

*FKM §2 "A general framework", pp. 8–13. It does handle different sheaves, and
it supplies exactly our criterion.*

### 7.1 Definition 2.1 — the multi-sheaf GKR condition ("generous tuple")

> **Definition 2.1** (p. 8). *Let `𝓕 = (𝓕_i)` be a tuple of ℓ-adic
> middle-extension sheaves on `𝔸¹`, all lisse on `U`. `𝓕` is **`U`-generous** if:*
> *(1) the `𝓕_i` are geometrically irreducible and pointwise pure of weight 0 on `U`;*
> *(2) for all `i`, the normalizer of `G_i^0` is contained in `𝐆_m G_i^0 ⊂ GL(V_i)`
> and its Lie algebra is simple;*
> *(3) for all `i ≠ j`, the pairs `(G_i^0, Std_i)` and `(G_j^0, Std_j)` are
> **Goursat-adapted** in the sense of [Katz, p. 24];*
> *(4) for all `i ≠ j` and all 1-dimensional characters `χ` of `G`, there is no
> isomorphism `ϱ̃_i ≃ ϱ̃_j ⊗ χ`, **or** `D(ϱ̃_i) ≃ ϱ̃_j ⊗ χ`.*

> **Remark 2.2.** *The last condition holds in particular if, for `i ≠ j`, there
> is no rank 1 sheaf `𝓛` such that `𝓕_i ≃ 𝓕_j ⊗ 𝓛`, **or** `D(𝓕_i) ≃ 𝓕_j ⊗ 𝓛`,
> and we will usually check it in this form.*

> **This is exactly what §8–§9 measured.** `M₁[j,j'] = |Σ_t T_j conj(T_{j'})|`
> tests the first form; `M₂[j,j'] = |Σ_t T_j T_{j'}|` tests the second
> (`D(𝓕_j) ≃ 𝓕_{j'}⊗𝓛`). Both came out at `2/√p` — no isomorphism in either
> form. **A0(4)/(5) plus §9 verify Definition 2.1(4) via Remark 2.2, in FKM's
> own recommended form.**

### 7.2 "Generous" is much weaker than "bountiful" — §5.2's worry dissolves

§5.2 flagged that our `𝓕_j` may fail Def. 1.2 ("bountiful") because
`det 𝓕_j = Kummer ⊗ L_ψ` is non-trivial, so `G_geom ≠ SL₂` exactly.

**Def. 2.1 does not require that.** Condition (2) asks only that the normalizer
of `G_i^0` sit inside `𝐆_m G_i^0` with simple Lie algebra — satisfied by
`G^0 = SL₂` inside `GL₂` with `𝔰𝔩₂` simple, **regardless of determinant**. FKM
confirm this reading in Example 2.3(3): *"Given `𝓕_0` … with geometric monodromy
group `G_0` **containing** `SL_r` … the tuple `([×a_i]^*𝓕_0)` is
`𝐆_m`-generous."*

> **"Bountiful" is only needed for the §1 corollaries. §2's general theory needs
> only "generous", which our family plausibly satisfies.**

(Also worth noting: Example 2.3(3) requires the `a_i` *"distinct modulo `±1`"* —
FKM's own `±1` identification, the exact analogue of §9's involution finding.)

### 7.3 Theorem 2.10 IS our tensor, and it yields Lemma 5.1

> **Theorem 2.10** (Diagonal classification, 2; p. 13). *Let `𝓕` be `U`-generous
> … Let `m, n` be `k`-tuples of integers with `n_i + m_i ⩾ 1`. Denote*
> `𝓕_{m,n} = ⊗_i (𝓕_i^{⊗m_i} ⊗ D(𝓕_i)^{⊗n_i})`. *We have*
> `H²_c(U × 𝔽̄_p, 𝓕_{m,n} ⊗ D(𝒢)) ≠ 0`
> *only if there exists a geometric isomorphism `π^*𝒢 ≃ ⊗_i Λ_i(π^*𝓕_i)` where
> `Λ_i` is an irreducible representation of `G_i^0` which is also a
> subrepresentation of `Std_i^{⊗m_i} ⊗ D(Std_i)^{⊗n_i}`.*

**`𝓕_{m,n}` is precisely our tensor**, with `m_i` = times index `i` appears
unprimed and `n_i` = times primed. Taking `𝒢 = 𝟙`, `H²_c ≠ 0` requires each
`Λ_i` trivial, i.e. **the trivial representation must be a subrepresentation of
`Std_i^{⊗m_i} ⊗ D(Std_i)^{⊗n_i}`**. For `SL₂` (`Std` self-dual) that is
`Std^{⊗(m_i+n_i)}`, which contains the trivial rep **iff `m_i + n_i` is even**.

> **That is exactly `M1_goursat_2kappa.md` Lemma 5.1 — now *derived from a
> published theorem* rather than reconstructed.** Theorem 2.7's companion also
> supplies the dimension bound
> `dim H²_c ≤ ∏_i mult_{Λ_i}(Std_i^{⊗n_i})`.

### 7.4 Updated status of M1's gaps

| gap | status |
|---|---|
| §6.1 involution bookkeeping | **CLOSED** (§9) — and it is FKM's `±1` identification |
| §6.2 "`H²` criteria are single-sheaf" | **CLOSED** — Def. 2.1 + Thm 2.10 handle different sheaves |
| §5.2 "bountiful" may fail | **DISSOLVED** — §2 needs only "generous", which allows non-trivial `det` |
| Lemma 5.1 parity criterion | **now CITABLE** — FKM Thm 2.10 + Def. 1.3 |
| Def. 2.1(3) "Goursat-adapted [Katz p. 24]" | **[CITED]** — ESDE Example 1.8.1; see §11.1 |
| Def. 2.1(2) normalizer condition for our `𝓕_j` | **[PLAUSIBLE]** — `SL₂ ⊂ GL₂`, `𝔰𝔩₂` simple; not formally checked |

**Net.** M1 is much closer to referee grade than it was. The write-up no longer
needs to *reconstruct* the Goursat argument: it can cite **Def. 2.1 + Remark 2.2
+ Lemma 2.4 + Thm 2.10**, with the corpus's measured cross-moments discharging
Def. 2.1(4) in exactly the form FKM recommend. **One genuine residual**: Def.
2.1(3)'s "Goursat-adapted" is defined in Katz *ESDE* p. 24 and cannot be checked
without that source.

**This also retroactively justifies the corpus's `A0` programme**: the exact
cross-moment identities computed there are not ad hoc — they are precisely the
checks Remark 2.2 prescribes.

---

## 8. The last residual, settled by FKM's own worked example

I tried to obtain Katz *ESDE* p. 24's definition of **Goursat-adapted**
(Def. 2.1(3)) directly. It is not freely available — *ESDE* (AM-124, Princeton
1990) is borrow-only on archive.org, and the recent literature that uses the
criterion (e.g. arXiv:2511.09459, "Bilinear forms with trace functions") cites it
without restating it.

**But FKM answer the question themselves, in Example 2.3(3)** (p. 9):

> *"Indeed, all conditions of the definition are **clearly met**, except maybe
> for the non-existence of isomorphisms `D(ϱ_i) ≃ ϱ_j ⊗ χ` for `i ≠ j`. But such
> an isomorphism would imply that there exists a rank 1 lisse sheaf `𝓛` on `𝐆_m`
> and a geometric isomorphism `[×a_i]^*D(𝓕_0) ≃ [×a_j]^*𝓕_0 ⊗ 𝓛`, and this
> implies that `((a_i a_j^{−1})², 0; 0, 1) ∈ Aut₀(𝓕_0) = 1`, so that
> `a_i = ±a_j`, contradicting our assumption on the tuple `a`."*

That example is stated for `𝓕_0` with `G_0` **containing** `SL_r`. So:

> **In FKM's own practice, conditions (1)–(3) of Definition 2.1 — including
> Goursat-adaptedness — are treated as automatic for a tuple whose factors are of
> the same `SL_r` type, and the *entire* content is condition (4).**

And note once more that their obstruction reduces to `a_i = ±a_j` — the **`±1`
identification**, matching §9's involution finding for the third time.

### 8.1 Honest scope of this closure

Example 2.3(3) is about **translates `[×a_i]^*𝓕_0` of a single sheaf**, whereas
our `𝓕_j` are **different twists**, not translates. So this is an *inference from
FKM's practice*, not a verification of our case:

- what transfers cleanly: `(G_i^0, Std_i) = (SL₂, std)` for **every** `i`, so all
  the pairs in Def. 2.1(3) are pairs of *identical* `(group, representation)`
  data — the case Goursat's lemma is built for, and the one FKM call "clearly
  met";
- what does not transfer automatically: the reduction of condition (4) to
  `a_i = ±a_j` used their translate structure. **We do not have that shortcut** —
  which is exactly why the corpus computes A0's cross-moments and why §9's
  measurements were needed.

> **Status: [PLAUSIBLE, on FKM's own practice] rather than [OPEN].** Not a
> verification. But the residual is now "condition (3) for identical
> `(SL₂, std)` pairs", which FKM twice declare clearly met, rather than an
> unexamined hypothesis.

## 9. M1 final status

| obligation | status |
|---|---|
| Prop. 1.1 statement | **CONFIRMED verbatim**; corpus quote exact |
| assembler applies to different sheaves | **CONFIRMED** — Prop. 1.1 is general |
| multi-sheaf `H²` criterion exists | **CONFIRMED** — Def. 2.1 + Lemma 2.4 + Thm 2.10 |
| our tensor is FKM's `𝓕_{m,n}` | **CONFIRMED** — Thm 2.10 verbatim shape |
| parity criterion (Lemma 5.1) | **CITABLE** — derived from Thm 2.10 |
| "paired" = FKM non-normal | **CONFIRMED** — Def. 1.3 / Ex. 1.4(1) |
| involution = FKM special involution | **CONFIRMED** — Def. 1.2, example `x ↦ −x` |
| Def. 2.1(4) for our family | **MEASURED** — A0(4)/(5) + §9, in Remark 2.2's form |
| Def. 2.1(2) normalizer/simple Lie algebra | **[PLAUSIBLE]** — `SL₂ ⊂ GL₂`, `𝔰𝔩₂` simple |
| Def. 2.1(3) Goursat-adapted | **[PLAUSIBLE]** — §8, on FKM's own practice |
| "bountiful" needed | **NO** — §2 needs only "generous" |
| my "ESDE 8.11.5" citation | **WRONG** — §1.8 |

**M1 verdict.** The Goursat argument no longer needs to be *written*; it needs to
be **cited**. Every structural step has a published home (Def. 2.1, Lemma 2.4,
Thm 2.10), the corpus's A0 cross-moments are exactly the checks Remark 2.2
prescribes, and the two residuals are hypotheses FKM themselves treat as routine
for same-type `SL₂` factors. What remains genuinely unproved is not the Goursat
step at all — it is A0(5)'s twist-distinctness being **measured rather than
proved**, which was already known.

---

## 10. The last dependency CLOSED — Goursat, derived for our case

*Def. 2.1(3) ("the pairs `(G_i^0, Std_i)` are **Goursat-adapted** in the sense of
[Katz, p. 24]") was the one hypothesis I could not source, ESDE being
borrow-only. **For our family it is not needed**: the general notion packages an
argument for arbitrary `(G_i, V_i)`, and when every factor is the same pair
`(SL₂, std)` the classical argument applies directly.*

### 10.1 What Lemma 2.4 needs, and why we can get it directly

FKM Lemma 2.4 (Katz) concludes `G^0 = ∏_i G_i^0`. For our tuple:

**Inputs, all now established:**
- `G_i^0 = SL₂` for every `i` — **cited** (Katz–Tiep Rem. 10.2.5, `p > 5`;
  `A0_is_katz_tiep_family.md` §6);
- `𝔰𝔩₂` is **simple** — classical;
- **pairwise non-isomorphism up to rank-1 twist, both forms** — derived
  (`A0_is_katz_tiep_family.md` §7.3 for `𝓕_i ≅ 𝓕_j ⊗ 𝓛`; and since rank 2 gives
  `D(𝓕_j) ≅ 𝓕_j ⊗ δ_j^{−1}`, the dual form `D(𝓕_i) ≅ 𝓕_j ⊗ 𝓛` reduces to the
  same statement with `𝓛·δ_i`, hence also forces `i = j`).

**The argument.** `G^0` is connected, sits in `∏_i SL₂`, and surjects onto each
factor. Its Lie algebra `𝔤 ⊆ ⊕_i 𝔰𝔩₂` surjects onto each summand. Since each
`𝔰𝔩₂` is simple, Goursat's lemma for Lie algebras gives that `𝔤` is a direct sum
of **diagonal** copies of `𝔰𝔩₂`, glued along an equivalence relation on the index
set: `i ~ j` exactly when the projections to factors `i` and `j` differ by a Lie
algebra isomorphism `𝔰𝔩₂ → 𝔰𝔩₂`.

For `SL₂` every automorphism is inner, so a gluing `i ~ j` makes `V_i ≅ V_j` as
`G^0`-representations; the sheaves then differ by a character of the component
group, i.e. by a **rank-1 twist**. That is exactly what Def. 2.1(4) excludes for
`i ≠ j`. Hence the equivalence relation is trivial and

    𝔤 = ⊕_i 𝔰𝔩₂,   so   G^0 = ∏_i SL₂.  ∎

> **This is the conclusion Lemma 2.4 supplies, obtained without ESDE p. 24.**
> "Goursat-adapted" is the general-purpose hypothesis that makes this work for
> arbitrary `(G_i, V_i)`; for identical `(SL₂, std)` factors the classical
> Goursat argument gives it outright — which is why FKM's Example 2.3(3) calls
> such conditions "clearly met".

### 10.2 Honest scope

- This is **my derivation of a standard argument**, not a quotation. The step
  needing most care: "gluing ⟹ `V_i ≅ V_j` ⟹ rank-1 twist" — the passage from
  identity-component representations to sheaves-up-to-twist involves the
  component group, and I have stated it rather than proved it in detail.
- It does **not** verify FKM's Def. 2.1(3) as stated; it **bypasses** it by
  re-deriving Lemma 2.4's conclusion for our special case. A referee may prefer
  the citation — in which case ESDE p. 24 is still wanted, but as a convenience,
  **not as a gap**.
- `Def. 2.1(2)` (normalizer of `G_i^0` inside `𝐆_m G_i^0`, simple Lie algebra) is
  satisfied: `G^0 = SL₂ ⊂ GL₂`, `𝔰𝔩₂` simple.

### 10.3 Layer 1's dependency list — final

| dependency | status |
|---|---|
| Prop. 1.1 statement | **quoted**, verbatim correct |
| multi-sheaf `H²` criterion (Def. 2.1, Lemma 2.4, Thm 2.10) | **quoted** |
| Def. 2.1(1) irreducible, pure weight 0 | **derived** (A0(1)) |
| Def. 2.1(2) normalizer / simple Lie algebra | **derived** (`SL₂ ⊂ GL₂`) |
| Def. 2.1(3) Goursat-adapted | **bypassed** — §10.1, classical argument |
| Def. 2.1(4) pairwise distinctness, both forms | **derived** (§7.3 + rank-2 duality) |
| `G_i^0 = SL₂` | **cited** — Katz–Tiep Rem. 10.2.5 (`p > 5`) |
| parity criterion (Lemma 5.1) | **derived from Thm 2.10** |
| E4 / `det 𝓕_j` | **derived** 3 ways; sources in `refs/` |

> **Nothing on this list is now unobtainable, and nothing rests on measurement
> alone.** What remains between here and "Layer 1 is a theorem" is the write-up
> — plus the Layer-2 mixing statement, which was always the open core and is
> untouched by any of this.

---

## 11. §10 UPGRADED: "bypassed" → "cited" (ESDE located, 2026-07-19)

*The user supplied ESDE as `refs/c646596e9a2f991ea01a1249a0a28b33.pdf` (scanned,
435 pp., offset: book p. N = PDF p. N+5). §1.8 is at PDF pp. 30–31.*
**§10's derivation was correct, and it is now unnecessary — Katz states exactly
this case.**

### 11.1 "Goursat-adapted" — the definition's worked case, verbatim

> **Example 1.8.1** (ESDE book p. 25) If both `(G_i, V_i)` are isomorphic to
> `(G, std_n)` where `G` is one of the classical simple groups `SL(n ≥ 2)`,
> `SO(odd n ≥ 3)`, `Sp(even n ≥ 2)`, `SO(even n ≥ 6)` and `std_n` is its standard
> `n`-dimensional representation `ω₁`, then only for `(SO(8), std_8)` does
> Goursat-adapted fail.

> **This closes FKM Def. 2.1(3) by citation for our tuple.** Every factor is
> `(SL₂, std₂)`; `SL(n ≥ 2)` is on the list; `(SO(8), std₈)` is the sole
> exception and is not us. **`[OPEN]` in §7's table → `[CITED]`.**

### 11.2 The Goursat–Kolchin–Ribet proposition, verbatim

> **Proposition 1.8.2** (Goursat–Kolchin–Ribet, [Kol], [Ri]; ESDE book p. 26)
> Suppose:
> 1. each `G_i^{0,der}` operates irreducibly on `V_i` and `Lie(G_i^{0,der})` is
>    simple;
> 2. for `i ≠ j`, `(G_i^{0,der}, V_i)` and `(G_j^{0,der}, V_j)` are
>    Goursat-adapted;
> 3. for `i ≠ j` and any character `χ`, `ρ_i` and `χ ⊗ ρ_j` are **not**
>    isomorphic;
> 4. for `i ≠ j` and any `χ`, `(ρ_i)^*` and `χ ⊗ ρ_j` are **not** isomorphic.
>
> Then `G^{0,der}` is the subgroup `∏_i G_i^{0,der}` of `∏_i GL(V_i)`.

**Our inputs, matched hypothesis by hypothesis:**

| Prop. 1.8.2 | our tuple | status |
|---|---|---|
| (1) `G_i^{0,der} = SL₂` irred. on `V_i`, `𝔰𝔩₂` simple | Katz–Tiep Rem. 10.2.5 (`p > 5`) + classical | **cited** |
| (2) Goursat-adapted | Example 1.8.1, `(SL₂,std₂)` | **cited** (§11.1) |
| (3) `𝓕_i ≇ 𝓕_j ⊗ 𝓛` | `A0_is_katz_tiep_family.md` §7.3, now on quoted Cor. 8.5.3.1 | **derived** |
| (4) `D(𝓕_i) ≇ 𝓕_j ⊗ 𝓛` | rank-2 self-duality `D(𝓕_j) ≅ 𝓕_j ⊗ δ_j^{−1}` reduces (4) to (3) | **derived** |

Note the correction this forces on my §10 write-up: Prop. 1.8.2 concludes about
`G^{0,der}`, not `G^0`. For `SL₂` factors `G^{0,der} = G^0` since `SL₂` is its
own derived group, so the conclusion `G^0 = ∏ SL₂` is unaffected — but the
statement should be quoted as Katz writes it.

### 11.3 What §10.2's honest-scope caveats become

- ~~"my derivation of a standard argument, not a quotation"~~ — **superseded**;
  Prop. 1.8.2 is the quotation, and the delicate step I flagged (identity
  component ⟹ sheaves-up-to-twist) is subsumed in Katz's hypotheses (3)/(4),
  which are stated at the level of representations, exactly where we verify them.
- ~~"does not verify Def. 2.1(3); it bypasses it"~~ — **now verified**, §11.1.
- §10's derivation is retained below as an independent check, not as the route.

### 11.4 Also corrected

`M1_goursat_2kappa.md` and this note's §1 carry my citation "Katz *ESDE* 8.11.5"
for GKR, already flagged wrong. **The correct locator is ESDE Prop. 1.8.2
(book p. 26), with Def. of Goursat-adapted on book p. 24 and Example 1.8.1 on
book p. 25.** Chapter 8's `8.4.2` — which I separately cited from memory for the
*hypergeometric isomorphism criterion* — is **also wrong**: 8.4.2 is the
basic-properties theorem (simple perverse; rank; local monodromy). The
isomorphism/uniqueness criterion is **Cor. 8.5.3.1** (book p. 277). See
`A0_is_katz_tiep_family.md` §7.4bis.
