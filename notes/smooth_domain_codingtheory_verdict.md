# Is the answer in our formulas + smooth domain + code theory? The rigorous verdict

*2026-07-20. Testing the intuition that the open core (plain-`μ_s` proximity gap / `R_3≤Cs³`)
is reachable by combining our exact smooth-domain formulas with coding theory. **Rigorous
answer, from GG25's exact theorems: coding theory DOES contain the capacity result — but for
the FOLDED (bundled) code, PROVEN (GK16 Thm 2.19 + CZ25 Thm 2.21). It provably does NOT reach
the PLAIN smooth-domain code, for a precise reason: a `b`-factor Hamming-metric loss in
un-bundling, which is exactly Kambiré's plain-code failure. So the intuition is RIGHT for the
folded smooth domain (capacity, proven) and the plain-domain core (our `R_3`/Layer-2) is a
genuinely separate open object, now pinned as separate by the metric loss.** No over-claim; the
plain wall stands.*

## The exact coding theory

- **Def 2.15 (subspace-design).** `C⊆(𝔽^s)^n` is `τ`-subspace-design if for every dim-`≤r`
  subspace `A⊆C`: `(Σ_i dim A_i)/n ≤ dim(A)·τ(r)`, `A_i={a∈A:a_i=0}`. Small `τ`(→`R`) = good.
- **Lemma 2.16.** `τ(r) ≥ R − 1/n` always; the PLAIN code (order 1) meets it only at `r=1`.
- **GK16 Thm 2.19.** Folded RS of **order `s`** is `τ`-subspace-design, `τ(r)=sR/(s−r+1)` for
  `r≤s` — needs folding `s>1` to be nontrivial for `r≥2`.
- **CZ25 Thm 2.21.** A `τ`-subspace-design code has list `≤(1−τ(1/ε))/ε` at radius
  `1−τ(1/ε)−ε` — **capacity list-decoding, PROVEN.**

**So capacity IS in coding theory — for the folded code.** And GK16 Thm 2.19 is a *general*
folded-RS theorem (any distinct `α_iγ^t`), so the smooth domain gains nothing special from it:
the folded code is subspace-design regardless of the base domain.

## Why it does NOT reach the plain smooth-domain code (the precise obstruction)

One might hope: a plain-code list element (low-degree `p`, `δ`-close to `f`) gives a folded-code
list element (its `μ_b`-bundle), so `|plain-list(δ)| ≤ |folded-list(?)| ≤ O(1/ε)` (CZ25). The
metric kills it:

> **A bundle of `b` points is correct iff ALL `b` agree.** `p` agreeing with `f` on `(1−δ)n`
> plain points ⟹ the bundle agrees on only `≥(1−bδ)(n/b)` bundles — **folded distance `≤ bδ`**.
> So `plain-list(δ) ⊆ folded-list(bδ)`, and CZ25 bounds the latter only for `bδ < 1−τ−ε`, i.e.
> `δ < (1−τ)/b ≤ (1−R)/b`.

The `b`-factor loss means the plain list is bounded by folding only up to radius `(1−R)/b` —
**far below capacity** (and below Johnson for large `b`). At capacity `δ→1−R`, folding gives
nothing, and Kambiré's plain-code failure stands. **This `b`-factor un-bundling loss is the
exact coding-theory statement of why plain `μ_s ≠` folded `FRS_b`** — the same gap route #3
hit (`fri_folded_subspace_design.md §4b`), now quantified.

## The honest resolution of the intuition

| object | capacity result | status |
|---|---|---|
| **folded** smooth domain `FRS_b` (bundle `b`) | list `≤O(1/ε)` to `1−R−ε` | **[PROVEN]** — GK16 Thm 2.19 + CZ25 Thm 2.21 |
| **plain** smooth domain `μ_s` (our `R_3`/Λ_max core) | `R_3≤Cs³` / list to capacity | **[OPEN]** — Kambiré fails at boundary; `b`-loss blocks transfer |

**The intuition is correct for the folded object and only there.** Code theory *has* the
capacity answer — via subspace-design, for the bundled code — and our fold descent
(`a↦a²`, diagonal-loss-free) is the number-theoretic shadow of exactly that folding. But the
plain smooth-domain prize is a genuinely separate object: the un-bundling metric loss (`b`-factor)
is a real, quantified wall between them, matching Kambiré.

**What our exact formulas give, honestly.** `R_2=2s²−s`, `D_3`, `E_ℂ` (Lean-exact) are the
*plain*-code moments; they are the smooth domain's special structure (the folded-RS
subspace-design theorem is domain-agnostic and does not see them). If the plain core is
provable, it must come from **plain-code structure a general folded-RS argument does NOT use** —
i.e. exactly the exact-moment / fold / antipodal formulas we have — not from importing
subspace-design (which is folded-only). So the intuition "it's in our formulas + smooth domain"
points to the *right* place (plain-code exact structure), but coding theory's **subspace-design
lever is folded-only and cannot be the bridge** — that lever is spent (proven, elsewhere).

## Status

| item | status |
|---|---|
| capacity via subspace-design, folded code | **[PROVEN, CITED]** GK16+CZ25 |
| plain-code list bounded by folded (subspace-design) | **[REFUTED]** — `b`-factor un-bundling loss, only reaches `δ<(1−R)/b` |
| plain smooth-domain prize `=` folded capacity | **[FALSE]** — separate objects, quantified metric wall |
| the plain core is provable from smooth-domain exact formulas (not subspace-design) | **[OPEN]** — the only place left; subspace-design is folded-only, spent |
