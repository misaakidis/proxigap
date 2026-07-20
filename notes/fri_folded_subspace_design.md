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

## 4b. CORRECTION after deep-read of GGSW Def 2.7 — the type mismatch (route weakened)

Reading GGSW's actual **Definition 2.7** (curve-decodability of a code `C`): given
`u_0,…,u_ℓ`, if `Σu_jα^j` is `δ`-close to codewords `f(α)∈C` for `≥a` values of `α`, then a
*codeword*-curve `Σc_jα^j` (`c_j∈C`) agrees on `≥b`. Their capacity result (Cor 4.5/4.6,
Thm 5.2: `δ→1−τ(d)−η`) needs **`C` subspace-design**.

**Trace FRI through it (the fix).** The moment-curve fold `Σβ^i g_i` produces a **plain**
word on `μ_{s/b}`, and the `g_i` are plain `RS[μ_{s/b},k/b]` words. So FRI's fold soundness is
curve-decodability with **`C = RS[μ_{s/b}]` — the PLAIN code**, whose curve-decodability at
capacity is exactly Kambiré-vulnerable. **The subspace-design code `FRS_b` (alphabet `𝔽^b`,
bundled words) is a DIFFERENT ambient object; GGSW's capacity curve-decodability is for
curves of *bundled* words in `FRS_b`, which FRI's plain fold is not.** My §2 conflated
"FRI folds via the `μ_b` structure" with "FRI's soundness uses `FRS_b`'s subspace-design" —
**it does not.** Route #3, as a re-analysis of *plain* FRI, **reduces to the plain-code
problem at capacity and does NOT sidestep it.**

**What actually reaches capacity, and what it costs.** GG25's capacity holds for a protocol
that *tests the folded (bundled) code `FRS_b` directly* — i.e. commits to and low-degree-tests
`FRS_b` / a multiplicity code (query bundled symbols). That is a **different construction**
(a folded-RS / multiplicity-code IOPP), capacity-sound by GG25, but **not plain FRI**, and
essentially already the known "use a subspace-design code" route — a protocol *change*, not a
free re-analysis.

**The one genuinely-open remnant.** FRI needs curve-decodability of `RS[μ_{s/b}]` only for
`u_j` that are *structured* — the components of a folded-RS word `(g_i)∈FRS_b` — not arbitrary
`u_j`. Whether this **restricted (structured-`u_j`) plain-code curve-decodability** reaches
capacity (i.e. whether Kambiré's specific counterexample line is excluded by the
folded-component constraint) is **unresolved** — and is the only place `FRS_b`'s structure
could still help. It is a genuine, precise open question, but NOT something GG25/GGSW deliver
off the shelf.

## 5. Status

| item | status |
|---|---|
| `log b` FRI rounds `=` tensor fold `⊗(1,β_j)`; correlated `β` `=` degree-`(b-1)` moment curve `Σβ^i g_i` | **[VERIFIED]** — `fri_fold.py`, exact |
| bundled `(g_i)` `∈ FRS_b`, which is subspace-design | **[CITED]** GK16/GG25 — but see below |
| FRI's plain fold soundness `=` `FRS_b` (bundled) curve-decodability at capacity | **[FALSE — type mismatch]** — it is PLAIN-code `RS[μ_{s/b}]` curve-decodability (GGSW Def 2.7) |
| route #3 sidesteps the plain-domain core via `FRS_b` | **[REFUTED, this note §4b]** — reduces to plain-code at capacity (Kambiré-vulnerable) |
| capacity via *testing* `FRS_b`/multiplicity code directly | **[CITED, GG25]** — but a DIFFERENT construction (folded-RS IOPP), not plain FRI; largely known |
| restricted (structured-`u_j`) plain-code curve-decodability reaches capacity | **[OPEN]** — the only genuine remnant; does the folded-component constraint exclude Kambiré's line? |

## Net (corrected)

**Route #3 does NOT work as a re-analysis of plain FRI.** The structural mapping is real and
verified (FRI = tensor/moment-curve fold on the `μ_b` components), but reading GGSW's own
curve-decodability definition shows FRI's fold soundness is curve-decodability of the **plain**
code `RS[μ_{s/b}]` — the subspace-design code `FRS_b` is a *different* (bundled) ambient object,
and its capacity result does not transfer to plain FRI. My earlier claim conflated the two;
**corrected.** Capacity IS reachable by *switching to* a folded-RS / multiplicity-code IOPP
(test the bundled code directly — GG25-sound, but a protocol change, and essentially the known
"use a subspace-design code" route), NOT by re-analyzing FRI. **The only genuine open remnant:**
FRI needs plain-code curve-decodability only for *structured* `u_j` (folded-RS components); does
that restriction escape Kambiré at capacity? Unresolved, precise, and the sole place `FRS_b`'s
structure could still matter — but not delivered off the shelf. **Honest downgrade: the
deployment "sidestep" is really "switch codes," and the pure prize remains the plain-code wall.**
