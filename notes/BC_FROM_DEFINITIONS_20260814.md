# FROM THE PRIZE'S DEFINITION TO BC: three steps, and the budget identity falls out
**2026-08-14.** Derived in parallel with the verification run: the geometric picture of BC
starting from nothing but `LANDING.md`'s statement of the prize — [ABF26] Def 4.3 — with no
imported machinery. Three elementary steps take the definition to an exact incidence criterion;
the criterion's first moment **is** the season's budget identity `s·b ≥ n·H₂(δ) + 128`, derived
rather than assumed; and BC turns out to be exactly the statement *"the maximum behaves like the
mean."* This also explains, geometrically, what my refuted constant got wrong. HANDOFF untouched.

---

## Step 1 — the definition is about a line and a family of flats

[ABF26] Def 4.3, verbatim from `LANDING.md` §2.4: `γ` is **bad** for `(f₁,f₂)` iff there is
`S`, `|S| ≥ (1−δ)n`, with `Δ_S(f₁+γf₂, 𝒞) = 0` but `Δ_S((f₁,f₂), 𝒞^{≡2}) > 0`.

Write `T = S^c`, `|T| ≤ δn`, and `V_T := 𝒞 + Coord_T` — a **linear subspace** of dimension
`k + |T|` (MDS gives exactly this dimension for `|T| ≤ n−k`). Then, immediately:

- `Δ_S(g,𝒞) = 0` ⟺ `g` agrees with a codeword off `T` ⟺ **`g ∈ V_T`**;
- `Δ_S((f₁,f₂),𝒞^{≡2}) > 0` ⟺ **not both** `f₁ ∈ V_T` and `f₂ ∈ V_T`.

> **`γ` is bad ⟺ ∃T, |T| ≤ δn, with `f₁+γf₂ ∈ V_T` but not (`f₁ ∈ V_T` and `f₂ ∈ V_T`).**

The `δ`-neighbourhood is the arrangement `⋃_T V_T`, and badness is a line meeting it.

## Step 2 — the two-point principle: each flat contributes at most one bad slope

> **Lemma.** Fix `T` and let `G_T = {γ : f₁+γf₂ ∈ V_T}`. If `|G_T| ≥ 2` then `G_T = 𝔽` and **no**
> `γ` is bad via `T`. Hence every `T` contributes **at most one** bad slope, and it does so
> exactly when the line meets `V_T` in a single point.
>
> *Proof.* If `γ ≠ γ'` lie in `G_T`, subtracting gives `(γ−γ')f₂ ∈ V_T`, so `f₂ ∈ V_T` (a
> subspace), and then `f₁ = (f₁+γf₂) − γf₂ ∈ V_T`. But `f₁, f₂ ∈ V_T` is precisely the failure of
> the second condition — the pair *is* jointly explained on `S`. ∎

This is the whole content of "mutual": **MCA-badness is transversality.** A flat that the line
meets twice, it lies inside, and lying inside is exactly correlation. So

> **`B(f₁,f₂,δ) = #{distinct transversal crossing points of the line with the arrangement}`,
> and `B ≤ #{T : the line crosses V_T transversally}`.**

## Step 3 — the exact criterion: a rank-one condition on the quotient

Project to `U_T := 𝔽^n/V_T ≅ 𝔽^s`, `s = n − k − |T|` — **the surplus**. The condition
`f₁+γf₂ ∈ V_T` reads `π_T(f₁) + γ·π_T(f₂) = 0` in `𝔽^s`. So:

> **`T` contributes ⟺ `π_T(f₂) ≠ 0` and `π_T(f₁) ∈ span(π_T(f₂))`**, i.e. the `2×s` matrix
> `M_T = [π_T(f₁); π_T(f₂)]` has **rank exactly 1** — and then the bad slope is the ratio.

Dually (RS): `V_T^⊥` is the space of dual codewords vanishing on `T`, i.e. `Z_T·𝔽^{<s}[X]` with
`Z_T = ∏_{i∈T}(X−x_i)`. So the criterion is: for some `γ`, the weighted punctured word
`(λ_i Z_T(x_i)(f₁+γf₂)_i)_{i∉T}` has its **first `s` moments vanishing**. On a smooth domain
moments are characters, so *these are `s` consecutive Fourier coefficients* — the bridge between
this arrangement picture and the season's Fourier machinery, derived rather than posited.

## The payoff: the budget identity is the first moment, not an assumption

For random `(f₁,f₂)` and fixed `T`, `Pr[rank M_T = 1] ≈ q^{1−s}` (`π(f₁)` must land on the line
through `π(f₂)`: `q` choices out of `q^s`). Summing over the `C(n,t)` flats:

> **`E[B] ≈ C(n,t)·q^{1−s}`**, `t = ⌊δn⌋`, `s = n−k−t`.

Two consequences, both exact:

1. **The prize's own threshold.** `ε_mca = B/q ≤ 2^{−128}` at the first moment demands
   `C(n,t)·q^{−s} ≤ 2^{−128}`, i.e. **`s·log₂q ≥ log₂C(n,t) + 128 ≈ n·H₂(δ) + 128`** — the
   season's budget identity `s·b ≥ nH₂(δ) + 128`, *derived from [ABF26] Def 4.3 in one page*
   rather than assumed. Its crossover is the formula `δ* = 1−ρ−H₂(ρ)/log₂p`.
2. **It reproduces the census law.** With `a = n−t` and `s = a−k`, `E[B] = C(n,a)q^{1−(a−k)}` —
   exactly the law that matched `notes/data_bc_followup.txt` to the digit (`C(8,3) = 56`
   saturation; `1820/q` decay). The same formula from two directions.

> **So BC says exactly one thing: `max ≈ mean`.** The first moment already gives the prize's
> threshold; BC is the statement that no line beats the average by more than `poly(n)`.

## Why torsion lines are the extremizers, and what my refuted constant missed

**Extremality.** For a monomial pencil, `f₁+γf₂ = x^a + γx^b` is a *binomial*, and the rank-one
criterion becomes a vanishing-sum condition whose solution sets are level sets of a binomial —
**cosets**. Mann's classification then bounds the non-degenerate remainder. That is why sparse
torsion lines are extremal and why the count is the cardinality of the coset-plus-a-point
configurations — now verified structurally at `n = 8, 16, 32` (commit `5953c33`).

**The refutation, geometrically.** `{T : rank M_T = 1}` is a **determinantal locus** — the
vanishing of all `2×2` minors, `C(s,2)` equations. Determinantal loci are typically *reducible*,
with several strata of different dimensions. My refuted law `B_max = (n+1) + (n−a)` named exactly
two strata (coset-type and tangent-type) and priced the second with a theorem valid only below
half the distance. The measured `58 > 57` says, in this language, that **the rank-one locus of a
dressed torsion line has more strata than the two I named** — which is unsurprising once the
object is seen as a determinantal variety rather than a two-mechanism sum. The honest surviving
statement is the linear one: all measured maxima (`12, 28, 58`) sit under `2n`, and BC needs only
*some* polynomial.

## What a proof of BC must now do

In this language the target is sharp and free of imported machinery:

> Show that for every line, the number of `T` with `|T| ≤ δn` and `rank[π_T(f₁); π_T(f₂)] = 1`
> that yield **distinct** ratios is `poly(n)`, for `δ` below the budget crossover.

Two structural facts are already in hand and are the natural ingredients: the two-point principle
(each flat gives ≤1 slope, so the count is over flats, not over pairs), and the Mann/Laurent
classification of the sparse strata (which handles the extremizers). The gap is a bound on the
*whole* determinantal locus rather than its named components — an incidence-geometry statement
about `2×s` matrices of syndrome projections, which is where the next attack should aim.

## Fences

Steps 1–3 are complete elementary proofs from [ABF26] Def 4.3 as transcribed in `LANDING.md`;
the two-point principle is proved above in full. The first-moment computation is a heuristic
expectation over random pairs (exact as an expectation, not a bound on the max — that is
precisely BC). The extremality discussion is explanatory, resting on measurements banked
elsewhere. Nothing here proves BC or the prize; it derives the framing and the budget identity
from the prize's own definition, and states what remains as one incidence bound. HANDOFF
untouched per instruction.
