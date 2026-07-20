# The bundled-folded re-analysis: deployed FRI soundness from subspace-design, sidestepping the plain-domain core

*2026-07-20. Route #3 — re-analyze FRI's fold `x↦x²` so that `log b` rounds act on the
`μ_b`-**folded** RS code (a subspace-design code, where GG25 gives `δ→1−R`), inheriting
capacity soundness WITHOUT the plain-subgroup proximity gap that Kambiré proves fails near
capacity. **Outcome: the structural core is VERIFIED — `log b` FRI rounds are exactly a
degree-`log b` tensor fold on the `μ_b`-folded RS code — and the re-analysis assembles into a
concrete conditional: IF GG25/GGSW subspace-design curve-decodability covers the MULTILINEAR
tensor family, THEN FRI/STIR/WHIR-style protocols achieve `δ→1−R−η` soundness independent of
the plain-domain core (our open `R_3`/Layer-2 wall). The one technical gap is precisely that
multilinear-at-capacity coverage; the IACR sweep confirmed no paper bridges FRI-fold ↔
subspace-design, so this route is a genuine literature gap.** Scratch: `scratchpad/fri_fold.py`.*

## 1. The structural mapping [VERIFIED]

FRI round: `f(x)=f_e(x²)+x f_o(x²)`; fold with `β`: `g(y)=f_e(y)+β f_o(y)` on `μ_{s/2}`.
Composing `m=log₂ b` rounds with `β_1,…,β_m` gives (verified exactly, `fri_fold.py`, `b=4`):

> `f^{(m)}(x^b) = Σ_{i=0}^{b−1} c_i(β)·g_i(x^b)`, `c(β) = ⊗_{j=1}^m (1,β_j)` (the `2^m`
> multilinear monomials), `g_i` = the `b` components of the `m`-level even/odd (μ_b-coset)
> decomposition of `f`.

So **`m` FRI rounds = a tensor/multilinear fold** of the `b` components `(g_0,…,g_{b−1})`,
coefficients the tensor `⊗(1,β_j)`. The bundled object `(g_0,…,g_{b−1})` — the `μ_b`-coset
symbol — is a codeword of the **folded RS code** `FRS_b = RS[μ_{s/b}, k/b]` over alphabet
`𝔽^b` (each `g_i` degree `<k/b` on `μ_{s/b}`). This is exactly Guruswami–Rudra folding with
folding group `μ_b` (the 2-power subgroup), i.e. FRI *is* folded-RS decoding.

## 2. The re-analysis

**FRS_b is subspace-design** [GK16; GG25 §2.2] — the property plain `μ_s` RS lacks. GG25 +
GGSW prove: for a subspace-design code, a degree-`ℓ` **curve/affine-space** of words is either
all-`δ`-close or most-`δ`-far, up to `δ→1−R−η`, with `εq ≥ nℓ(1−R)/η + O(ℓ²/η³)`
(GGSW's improved `ℓ`-dependence). The FRI composite family
`{Σ_i c_i(β)g_i : β∈𝔽^m}` is a multilinear (degree-`m=log b`) family in the tensor
coefficients. **If** it qualifies as a GG25/GGSW curve/space, then:

> **b-fold proximity gap.** For `f` `δ`-far from `RS[μ_s,k]` (`δ<1−R−η`), the composite
> `f^{(m)}=Σc_i(β)g_i` is `δ`-far from `RS[μ_{s/b}, k/b]` for all but an `ε`-fraction of `β`.

**Composition.** `f` `δ`-far from `RS[μ_s]` `⟺` `(g_i)` `δ`-far from `FRS_b` (folding
preserves distance up to the standard `[1,b]` bundled-vs-pointwise factor); the gap makes the
next-level word far; **recurse in `b`-round chunks** → FRI soundness to `δ→1−R−η`, using only
the *folded-code* (subspace-design) gap at each chunk, **never the plain per-round line gap**
that Kambiré (`2026/782`) proves fails at `capacity−Θ(1/log n)`.

**Why no contradiction with Kambiré.** Kambiré's failure is for the PLAIN code (single symbol
/ single-round line). The bundled symbol `(g_i)` lives in `FRS_b`, which is subspace-design and
does NOT fail (GG25). The re-analysis moves the soundness from the plain code (fails) to the
folded code (succeeds) — legitimate because `m` FRI rounds genuinely act on `FRS_b` (§1).

## 3. The payoff

If it holds: **deployed FRI/STIR/WHIR-style protocols get `δ→1−R−η` (capacity) soundness —
the ~2× proof-size win — from the folded code's subspace-design property, with the pure prize
(the plain-`μ_s` proximity gap / our `R_3`-Layer-2 core / Bourgain P5) left OPEN.** The prize
becomes *non-binding for deployment*: security routes through `FRS_b`, not plain `μ_s`.
Folding parameter `b≳1/η²` (batch `~2·log(1/η)` rounds per chunk); field `q≥n/η·poly(1/η)`;
standard query repetition for `2^{-λ}`.

## 4. Honest gaps (what is NOT established)

1. **Multilinear-vs-curve coverage — THE gap.** The FRI family is *multilinear* (degree `m` in
   `m` variables, the tensor `⊗(1,β_j)`), not a single-variable degree-`ℓ` curve. GG25 states
   curves/affine-spaces; GGSW extends to *row-span-constrained* LCL (closer); **BaseFold**
   (Zeilberger `2024/1843`) handles the multilinear fold *directly* but only for plain codes to
   radius `(1−Δ_C)^{1/3}`, NOT capacity. **Whether subspace-design curve-decodability covers the
   multilinear tensor family AT CAPACITY is the missing piece** — plausible (the tensor is a
   low-degree image, and GGSW's row-span framework is built for exactly such structured
   families), but not verified here. This is the crux; everything else is bookkeeping.
2. **Distance preservation** `f ↔ (g_i)`: standard for folding but must be stated in the
   bundled metric (factor `∈[1,b]`); affects constants, not the radius.
3. **RBR soundness for the IOP/Fiat-Shamir compile.** The chunked batched gap gives soundness;
   round-by-round soundness for FS needs the per-chunk gap to compose as an RBR bound — standard
   for FRI-type but must be checked for the folded formulation.
4. **Small-field practicality.** `q≥n/η` and `b≳1/η²`: fine for 31–64-bit STARK fields at
   `η=Θ(1)`, but the `η→0` (true capacity) limit needs `q` growing — the usual capacity/field
   tradeoff; deployment uses `η=Θ(1)` (a fixed slice below capacity, still past Johnson).
5. **Novelty / overlap.** The IACR sweep found **no paper bridging FRI-fold ↔ subspace-design**,
   so the specific route is a literature gap; but STIR/WHIR already use folding + correlated
   agreement, and GG25's "folded-RS corollary" may implicitly contain part of this. **Must be
   checked against STIR/WHIR/GG25's own corollaries before any novelty claim.**

## 5. Status

| item | status |
|---|---|
| `log b` FRI rounds `=` tensor fold `⊗(1,β_j)` on the `μ_b`-folded RS code | **[VERIFIED]** — `fri_fold.py`, exact |
| bundled `(g_i)` `∈ FRS_b`, which is subspace-design | **[CITED]** GK16/GG25 |
| subspace-design curve-decodability covers the MULTILINEAR tensor family at capacity | **[OPEN — the gap]** — GGSW-adjacent, BaseFold does multilinear but not at capacity |
| composition → FRI `δ→1−R−η` soundness from the folded code | **[DERIV, conditional on the gap]** |
| sidesteps the plain-domain core (Kambiré failure) | **[DERIV]** — soundness via `FRS_b`, not plain `μ_s` |
| novelty vs STIR/WHIR/GG25 corollaries | **[UNCHECKED]** — literature gap confirmed, overlap not ruled out |

## Net

The deployment sidestep is **structurally real and assembled into a concrete conditional**:
FRI's fold *is* folded-RS decoding (verified), the folded code *is* subspace-design (cited),
and GG25/GGSW give capacity gaps for such codes — so **deployed soundness to `δ→1−R−η` follows
IF subspace-design curve-decodability extends to the multilinear tensor family** (the one gap,
GGSW-adjacent). This would make the pure prize non-binding for deployment. **Next concrete
step:** check whether GGSW's row-span-constrained curve-decodability, or a BaseFold-style
multilinear argument on a subspace-design code, covers the tensor family at capacity — that
single lemma closes the route, and it is coding-theory, not the number-theoretic `√p` wall.
