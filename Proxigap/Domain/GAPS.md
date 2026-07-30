# Gap register — what `Proxigap/Domain/` does *not* establish

*Running register of the limitations of this formalization, and of the
approach it embodies. A green `lake build` proves the theorems; it says
nothing about whether the theorems are the ones that matter. This file is the
list of places where they might not be. Companion log of what was learned:
`INSIGHTS.md`.*

Severity: **S** = seam (breaks the connection to the stated problem),
**M** = missing proof of something believed true and provable,
**L** = limitation of scope, recorded so it is not mistaken for coverage.

---

## `G-NEGATIVE` **[CLOSED]** — ~~the challenge had a proved floor and no proved ceiling~~ **THE NEGATIVE HALF IS PROVED**

`GrandListChallengeAnswer ρ m δ*` is a **conjunction**: `ListBoundHolds ρ m δ* ε*`
*and* `∀ δ > δ*, ¬ ListBoundHolds ρ m δ ε*`.
`ParameterCard.listChallenge_holds_interleaved` proved the positive half below
Johnson. **No `¬ ListBoundHolds` existed anywhere in the repository**, so `δ*`
had a proved floor and no proved ceiling. `Cartography`'s certified tower
witnesses the *shape* of the ceiling but lives at a single fixed field (𝔽₁₉₃)
while `ListBoundHolds` quantifies over arbitrarily large fields, so it cannot
refute the predicate.

**Closed 2026-07-27** by `Proxigap/Domain/Capacity.lean`:

```text
  not_listBoundHolds_of_gt_capacity   δ > 1 − 2^{-s} ⟹ ¬ ListBoundHolds (2^{-s}) m δ ε*
  answer_le_capacity                  any answer satisfies δ* ≤ 1 − ρ
  johnson_le_answer                   any answer satisfies δ* ≥ every Johnson-admissible δ
  listBoundHolds_bracket              both halves in one statement
```

for every interleaving `m ≥ 1` and every prize rate `ρ = 1/2, 1/4, 1/8, 1/16`.
The prize quantity is now **bracketed on both sides by theorems in the
challenge's own predicate**:

```text
        1 − √ρ   ≤   δ*(ρ)   ≤   1 − ρ ,       at ρ = 1/2:  0.293 ≤ δ* ≤ 0.5 .
```

**The witness is one line of Reed–Solomon, not a tower.** Fix `S ⊆ μ_n` with
`|S| = n − d`. The polynomials `λ·∏_{x∈S}(X − x)`, `λ ∈ F`, have degree `n − d`,
so they lie in `RS[F, μ_n, k]` once `n − d < k`; they vanish on `S`, so each is
within relative distance `d/n` of the **zero word**; and they are pairwise
distinct because they differ at any point of `μ_n ∖ S`. The list around `0`
therefore has `≥ |F|` members while the challenge allows `ε*·|F| = 2^{-128}|F|`.
Interleaving `m` copies of one codeword carries the family into `C^{≡m}`
unchanged. The condition `n − d < k` with `d/n ≤ δ` is `ρ + δ > 1` up to the
`1/n` rounding: it is the Singleton obstruction, and the failure is by a factor
`2^{128}`, not marginally.

**Arbitrarily large fields come from the Domain layer's own constructor.** The
domain size `n = 2^v` stays *fixed*; for each `Q₀` take a prime `p > Q₀` with
`p ≡ 1 (mod 2^v)` (`Nat.exists_prime_gt_modEq_one`), the element of order `2^v`
in the cyclic group `(ZMod p)ˣ`, and `Smooth (ZMod p)` — with
`Bridge.isSmoothDomain` discharging 680 Definition 2.12
(`exists_large_prime_smooth`). Without `G-SMOOTH` having been closed first this
step would have had to be redone by hand.

**Sharpened 2026-07-27 — the endpoint, and the proof that that is the end.**
`not_listBoundHolds_at_half_capacity` closes `δ = 1 − ρ` itself at rate `1/2`,
so `δ*(1/2) < 1/2` **strictly** (`answer_lt_capacity`). The mechanism is sharper
than the Singleton family: at the capacity radius the list around `x ↦ x^k` is
`C(n,k)` — for every `k`-subset `T`, `X^k − σ_T` is a codeword agreeing with
`x^k` exactly on `T` — and `listSize_at_capacity_le` (the `WorstCase` packing
bound at `m = k`) matches it, so `C(n,k)` is the true worst case there.

Because `C(n,k)` depends on the **domain** and not the field, the refutation
needs a family with `n` large relative to `log|F|`. Fermat numbers supply one:
every odd prime factor of `F_j = 2^{2^j}+1` is `≡ 1 (mod 2^{j+1})`
(`Nat.pow_pow_add_primeFactors_one_lt`), so `p = minFac F_j` carries a smooth
domain of size `n = 2^{j+1}` while `p ≤ 2^{n/2}+1`; then `C(n, n/2) > p` by
`Nat.four_pow_lt_mul_centralBinom`, and the list beats the *whole field*.

**And the ceiling cannot move below the endpoint.** The obstruction is the
quantifier, and it is decisive. `ListBoundHolds` is `∃ Q₀, ∀ F, Q₀ ≤ |F| → …`,
so `δ*` is one rational valid for arbitrarily large fields, whereas the
corrected conjecture's `H_q^{-1}(1−ρ)` is **field-dependent** and tends to
`1 − ρ` as `q → ∞` (the gap is `Θ(1/log q)`). Both available mechanisms hit the
same wall:

| mechanism | refutes at `δ = 1−ρ−θ` only when |
|---|---|
| counting / covering (average list `≈ q^{n(ρ+H_q(δ)−1)}`) | `θ·log₂ q < H₂(δ)`, i.e. `q` **bounded** |
| near-capacity towers (`Cartography`) | fixed gap `θ` ⟹ depth `n ≈ 1/θ` ⟹ **constant** list, loses to `ε*·\|F\|` |

So a refutation at any fixed `δ < 1 − ρ` needs super-constant lists at a fixed
radius strictly below capacity over unboundedly large fields — the exact
negation of the challenge's positive half. **Sharpening past the endpoint is
not progress toward the prize; it is the prize.**

**Correction, 2026-07-27.** An earlier version of this entry blamed
`Proxigap.Bracket` and `Proxigap.Cartography` for describing the envelope as
`δ* ≤ capacity − Θ(1/log|𝔽|)`. **That was aimed at the wrong target.** The paper
states the challenge *per code* (`δ*_C`, quantified over choices of `F`, `L`,
`k`), so its `δ*` is field-dependent, `Bracket` and `Cartography` are correct
about it, and the envelope bounds the right object. The outlier is
`Challenges.ListBoundHolds`. See `G-TRANSCRIPTION`.

**What it does not do.** It says nothing inside the open window
`(1 − √ρ, 1 − ρ)`, which is the actual prize, and the ceiling is *coarse*: the
corrected conjecture ([Crites–Stewart, ePrint 2025/2046]) puts `δ*` at the
list-decoding capacity `H_q^{-1}(1−ρ)`, strictly below `1 − ρ`. Refuting there
is, by the analysis above, **equivalent to solving the prize negatively** — not
a cheaper intermediate target. The negative side of `δ*` is therefore closed as
far as it can be closed without a resolution of the challenge itself.

Standard axioms throughout; **no `native_decide` in the chain**, unlike the
certified-instance layer.

---

## `G-TRANSCRIPTION` **[CLOSED]** — ~~`Challenges.lean` renders a per-code question as a uniform asymptotic one~~ **FAITHFUL VERSION STATED, RE-DERIVED, AND THE DIVERGENCES ASSESSED**

**Found 2026-07-27, by reading `2026-680.pdf` page 5 instead of the rendering.**

The paper states the grand list-decoding challenge like this:

> We are given a Reed–Solomon code `C` as in the grand MCA challenge. For a
> given `ε*`, say `ε* = 2^{−128}`, and a constant `m`, determine the largest
> `δ*_C ∈ [0,1]` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`, **assuming `|F|` is
> sufficiently large so that such a `δ*_C` exists.**

and, for the MCA challenge it inherits from:

> Ideally we could determine this `δ*_C` for **every** Reed–Solomon code
> `RS[F,L,k]`, namely, for every choice of `F`, `L`, and `k`. However, we are
> mostly interested in determining `δ*_C` when `L ⊆ F` is a smooth domain,
> `k ≤ 2^40`, and **`|F| < 2^256`**.

`Proxigap/Challenges.lean` renders this as

```text
    ListBoundHolds ρ m δ ε  :=  ∃ Q₀, ∀ F, Q₀ ≤ |F| → ∀ L smooth, ∀ k = ρ|L|,
                                  ∀ f, |Λ(C^{≡m}, δ, f)| ≤ ε·|F|
```

Three divergences, in increasing severity:

1. **`δ*_C` is per code; `δ*` here is universal.** The paper's subscript is not
   decoration — it explicitly asks for the value *for every choice of `F, L, k`*.
   The rendering collapses that to one rational valid for all large fields.
2. **The paper's regime is bounded (`|F| < 2^256`, `k ≤ 2^40`); the rendering
   takes `|F| → ∞`.** The interesting phenomenon is `Θ(1/log|F|)` below
   capacity, and a limit in `|F|` erases exactly it.
3. **The rendering's `∀ L` lets the adversary decouple `n` from `|F|`.** Given
   `F`, it may pick any smooth `L`, including `n ≈ |F|`. Nothing in the paper
   suggests that pairing; deployed parameters have `n ≤ 2^30` against
   `|F| ≈ 2^{31}`–`2^{256}`.

**Consequences already visible in this directory.**

* The paper's "assuming `|F|` is sufficiently large so that such a `δ*_C`
  exists" is about the **bottom** end — for `|F| < 2^128` even `δ = 0` fails,
  since `ε*·|F| < 1`. They flagged existence and gave the right reason.
* The **non-attainment** finding (`G-NEGATIVE`, `PRIZE.NO.MAXIMUM`) is an
  artifact of the rendering, not a defect of the paper. For a fixed code the
  list size is a step function with jumps only at multiples of `1/n`, so "the
  largest `δ`" has an obvious grid reading and exists. Taking `|F| → ∞` smears
  the grid away and opens the set at the top.
* Conversely the results **get stronger** per code. The endpoint refutation
  needed the Fermat family only to manufacture unboundedly large fields; per
  code it is immediate: any smooth-domain RS code with `C(n,k) > ε*·|F|` has
  `δ*_C < 1 − ρ`, and at rate `1/2` with `|F| < 2^256` that holds for every
  `n ≳ 135`. No number theory required.

**Done 2026-07-27** in `Proxigap/Domain/PerCode.lean`:

```text
  ListBoundHoldsFor F L k m δ ε          the paper's per-code predicate
  IsDeltaStar F L k m δ*                 the paper's resolution requirement
  listBoundHoldsFor_of_listBoundHolds    the rendering ⟹ per-code (not conversely)
  listSize_eq_of_grid                    the list sees only the grid {i/n}
  no_isDeltaStar                         ← the finding
  IsDeltaStarGrid / exists_isDeltaStarGrid   the repair, and it exists
  not_listBoundHoldsFor_above            above capacity, no number theory
  not_listBoundHoldsFor_at_capacity      at capacity, given C(n,k) > ε*·|F|
  isDeltaStarGrid_lt_capacity            the per-code ceiling
```

### The finding, and a correction to what this entry said yesterday

`no_isDeltaStar`: **for every code and every `δ* ≥ 0`, the paper's resolution
requirement fails.** `relDist` takes values in `{i/n}`, so `listSize` depends on
`δ` only through its grid interval (`listSize_eq_of_grid`, which is where the
`Proxigap.Hamming` bridge earns its keep). The admissible set is a union of
half-open intervals `[j/n, (j+1)/n)` and has no maximum in `ℚ`: whatever `δ*` is
proposed, a slightly larger `δ` in the same interval has the identical list.

So the earlier reading here — that non-attainment is *purely* an artifact of the
rendering — was too strong. The literal `max`-over-`ℚ` statement fails in **both**
readings. What differs is whether a repair is available:

* **Per code** there is one grid, `{j/n}` with `n = |L|` fixed, and restricting
  `δ` to it makes the requirement satisfiable — `IsDeltaStarGrid`, and
  `exists_isDeltaStarGrid` proves an answer exists as soon as `δ = 0` is
  admissible and some radius is not. That side condition is exactly the paper's
  own "assuming `|F|` is sufficiently large so that such a `δ*_C` exists".
* **In the rendering** `δ` must serve every smooth `L` at once, and the grids
  `{j/2^v}` are dense in `[0,1]`. There is no grid to restrict to, so no repair
  of this kind exists.

That is the sharp version of the divergence, and it is now machine-checked.

### What the per-code reading buys

The negative results lose their number theory. `not_listBoundHoldsFor_above` and
`not_listBoundHoldsFor_at_capacity` are direct consequences of the witnesses in
`Capacity.lean`, with no Fermat family: that construction existed only to
manufacture unboundedly large fields, which the rendering demands and the paper
does not. At rate `1/2` in the paper's regime (`|F| < 2^256`) the second applies
to every domain with `n ≳ 135`, since `C(n,n/2) ≥ 2^n/(n+1)` beats `ε*·|F|`.

### Both open items closed 2026-07-27

**The positive side, sharp and per code.** `listBoundHoldsFor_below_johnson`
uses `ParameterCard.listSize_interleave_below_johnson_le` — a *field-independent*
constant `(1−δ)/((1−δ)²−ρ)` — so `δ` is admissible for this code exactly when
`|F| ≥ (1−δ)/(ε·((1−δ)²−ρ))`. The paper's "assuming `|F|` is sufficiently large"
is now a number attached to one code, not an `∃ Q₀`.

**And there is admissibility *above* Johnson.**
`WorstCase.listSize_mul_choose_le_interleave` extends the packing bound to the
interleaved code with **no `m`-th power** — distinct interleaved codewords still
agree on `< k` points, because they differ in some slot and tuple-agreement
implies slot-agreement. At the capacity radius that bound is `C(n,k)`, so:

```text
   capacity_admissible_iff :   δ = (n−k)/n admissible   ⟺   C(n,k) ≤ ε*·|F|
```

an **iff**: the lower bound is `choose_le_listSize_interleave_capacity`, the
upper is the packing bound, and they meet. `isDeltaStarGrid_capacity_iff` turns
it into a statement about the answer itself — `n − k ≤ j*` iff the same
inequality. This is the first admissibility result in the directory that is not
below the Johnson radius.

**Divergence (3), re-examined — and the conclusions do *not* survive.**

* *"Every proved upper bound is field-free while the target is field-scaled, and
  that mismatch is why the bounds are stuck."* **False per code.** The mismatch
  is not an obstruction, it is the *criterion*: `C(n,k)` (field-free) against
  `ε*·|F|` (field-scaled) decides the capacity radius outright, by
  `capacity_admissible_iff`. It only looked like an obstruction because `∀ L`
  lets `n` grow with `|F|`, so no single comparison ever settles.
* *"Sharpening the ceiling past the endpoint is equivalent to solving the
  prize."* **Vacuous per code.** There is no sharpening to do: the endpoint is
  decided by one explicit inequality. The claim was a statement about the
  rendering, and it is now labelled as such wherever it appears.

Both were sound about `ListBoundHolds` and both were artifacts of divergence (3).
`G-NEGATIVE`'s remaining content — the witnesses, the bracket, the tower
identification — is unaffected, because those are per-code statements that were
merely packaged universally.

### And the two halves compose into a complete answer

`isDeltaStarGrid_eq_capacity`: whenever `C(n,k) ≤ ε*·|F|`,

```text
        δ*_C  =  (n − k)/n  =  1 − ρ ,       both halves proved.
```

Admissibility from packing, refutation above from the Singleton family at
`d = n−k+1`. **This is the first complete resolution of a grand challenge in the
repository** — the paper's own requirement ("specify a `δ*_C`, with a proof that
every `δ > δ*_C` fails"), discharged, for a nonempty family of codes.

The family is small and the boundary is explicit. At rate `1/2` with
`|F| < 2^256` the budget is `2^128`, and `C(n,n/2) ≤ 2^128` iff `n ≤ 130` — on a
smooth domain, `n ≤ 128`. It fails from `n = 256` on. So the resolved regime is
*below* deployed parameters (`n ≤ 2^30`), and what it settles is the shape of the
answer rather than the prize: **for small domains the Singleton bound is the
whole story, and `δ*_C` is exactly capacity.** The interesting behaviour — `δ*_C`
strictly inside `(1−√ρ, 1−ρ)` — begins precisely where this argument stops, at
`n = 256`, and that is where `G-WORSTCASE` lives.

---

## `G-MCA` **[M]** — ~~the other grand challenge had no theorem at all~~ **BOTH SIDES OPENED; the ceiling is isolated to one sum–product input**

`Proxigap.Challenges` states **two** grand challenges. Every theorem in this
repository was about the list-decoding one: `MCABoundHolds` and
`GrandMCAChallengeAnswer` were defined in `Challenges.lean` and **never appeared
in another file**. The MCA machinery that does exist (`ListToMCA.lean`'s
`mcaErrorGE_of_rs_append`, `Agreement.mcaError_ge_of_linear`,
`LineDecoding.lean`'s kernel reduction) is stated about `mcaBadFrac` and
`MCAErrorLE`/`GE`, never about admissibility.

**Opened 2026-07-27** by `Proxigap/Domain/MCA.lean`, from both sides.

### The counting cap — the positive side, and it is unconditional

```text
  card_agreeChallenges_le_one     one bad challenge per witness set
  mcaBadFrac_le_card_witnessSets  ε_mca(C,δ) ≤ #{S : |S| ≥ (1−δ)n} / |F|
  mcaErrorLE_of_card_witnessSets  ⟹ MCAErrorLE, from counting alone
  mcaBoundHoldsFor_of_card_witnessSets   the per-code form
```

The mechanism is one line: for a fixed `S`, `γ ↦ f₁|_S + γ·f₂|_S` is affine, so
the agreeing challenges are an affine subspace of the line — empty, a point, or
all of it — and "all of it" forces `PairAgreesOn`, which disqualifies `S`. So
each witness set carries **at most one** bad challenge.

It needs only that the code is a subspace: no minimum distance, no Johnson
radius, no list bound, no restriction on `δ`.

**But it is weak, and the re-reading of [ABF26] on 2026-07-27 says how weak.**
`#{S : |S| ≥ (1−δ)n} ≈ 2^{H(δ)n}`, so the bound is non-vacuous only when
`H(δ)·n < log₂|F| ≤ 256` — tiny `δ` or tiny `n`. Table 1 of the paper already
gives `O(n)/|F|` below `δ_min/2` [ACFY25; BCIKS20] and `n·poly(1/η)/|F|` near
Johnson [BCHKS25; Hab25; BCGM25], both far better wherever they apply, and the
cap's only tight point is `δ = 0`. Calling it "the MCA analogue of the packing
bound" was an over-claim. What it genuinely supplies is a *cap on any attack*:
no line can produce more bad challenges than there are witness sets.

Paired with `Agreement.mcaError_ge_of_linear` it sandwiches every linear code:

```text
        ⌊δn⌋ / |F|   ≤   ε_mca(C, δ)   ≤   #{S : |S| ≥ (1−δ)n} / |F| .
```

### The spike attack — the ceiling

`f₁ = (x ↦ x^k)`, `f₂ = 1_{x₀}`. For each `k`-subset `T ⊆ L ∖ {x₀}` the codeword
`X^k − σ_T` meets the line on `T ∪ {x₀}` at the single challenge `−σ_T(x₀)`, and
the pair can never explain that set — a codeword equal to a spike on `S` would
vanish on `S ∖ {x₀}`, at least `k` points, while being nonzero
(`not_agreesOn_spike`; no computation in it).

```text
  mcaErrorGE_of_spikeChallenges   ε_mca ≥ |spikeChallenges L k x₀| / |F|
  card_spikeChallenges_ge         |spikeChallenges| ≥ n − k       (free)
  not_mcaBoundHoldsFor_spike      ε*·|F| < n − k ⟹ δ inadmissible
  not_mcaBoundHoldsFor_small_field   |F| < 2^128 ⟹ inadmissible outright
```

at every `δ ≥ 1 − (k+1)/n` — one grid step below the Singleton radius.

**This is dominated by [ABF26] Lemma 4.16, which the repository already had.**
`Agreement.mcaError_ge_of_linear` *is* Lemma 4.16, and its proof is the same
idea done better: a **multi-point** spike `f₂ = 1_D` on a set `D` disjoint from
an information set, paired with `f₁(x) = −γ_x` for **freely chosen** distinct
`γ_x`. Every `γ_x` is bad, so `ε_mca ≥ min(⌊δn⌋/|F|, 1)` at *every* `δ < δ_min`
— against `n − k` at the single radius `1 − (k+1)/n` here.
`not_mcaBoundHoldsFor_of_minDist` states the ceiling that follows from the
paper's bound; it dominates `not_mcaBoundHoldsFor_spike`, and
`no_mca_admissible_of_field_lt` was derivable from it in a few lines without any
of the spike machinery.

What survives as genuinely different is the *shape*. Lemma 4.16 gets one bad
challenge per point of `D`, so it caps at `n/|F|`;
`mcaErrorGE_of_spikeChallenges` is limited instead by the subset-**product**
image `{∏_{x∈T}(x₀−x)}`, which can in principle reach `C(n,k)`. It buys nothing
until that image is bounded below — and here the re-reading gives a second
correction: the **additive** analogue is the tractable side. [ABF26] Lemma C.1
(the KKH template, `Proxigap/KKH.lean`) uses subset *sums* of a multiplicative
subgroup, and `r`-subset sums have a classical lower bound
(Erdős–Heilbronn / Dias da Silva–Hamidoune, `≥ min(p, r(s−r)+1)`), whereas
subset products are genuine sum–product territory. **The construction here picked
the hard side of a choice the paper had already made correctly.**

### What it settles and what it does not

`not_mcaBoundHoldsFor_small_field` is the sharp practical statement: for
`|F| < 2^128` the budget `ε*·|F|` is below `1`, so one bad challenge is one too
many, and **every deployed STARK field is broken at this radius outright**. That
is not a weakness of the attack — it is the paper's own observation that `|F|`
must be large for `δ*_C` to exist, made into a theorem on the MCA side.

The general form covers `|F| < 2^128·(n−k)`: at `n = 2^30, ρ = 1/2` every field
up to `2^157`, inside the paper's `|F| < 2^256`. Above that it says nothing, and
**the reason is isolated to a single quantity**: `n − k` is only the
*one-element orbit* of `T ↦ ∏_{x∈T}(x₀ − x)` (fix `k−1` points, vary the last).
The attack is stated at full strength against the whole image, so the missing
input is exactly

```text
        |{ ∏_{x∈T}(x₀ − x)  :  T ⊆ L ∖ {x₀}, |T| = k }|  ≥  ?
```

a multiplicative subset-product bound for `{x₀ − y : y ∈ μ_n}` — sum–product
territory, not coding theory, and not available in mathlib. The counting cap of
§1 says no attack of any kind can exceed `#{S : |S| ≥ (1−δ)n}`, so the true
answer is bracketed and the gap between the brackets is that one number.

### The quantifier fix, applied here too — and the bottom end is *exact*

`MCABoundHolds` carries the same `∃ Q₀, ∀ F, Q₀ ≤ |F|` prefix `G-TRANSCRIPTION`
found on the list side. It is the **only other occurrence in the repository** —
a grep for the pattern returns exactly two hits, both in `Challenges.lean`, and
`PerCode.lean` fixed the first. Fixing this one turns the bottom of the radius
range from a bound into a computation:

```text
  witnessSets_zero            at δ = 0 the only witness set is the whole domain
  mcaBadFrac_zero_le          ⟹ ε_mca(C,0) ≤ 1/|F|                (counting cap)
  mcaBadFrac_zero_ge          the line (0, w) for any non-codeword w is bad at γ = 0
  mcaError_zero_eq            ε_mca(C, 0) = 1/|F|   EXACTLY, every proper linear code
                              ↑ this value is [ABF26] Table 1 row 1, marked "trivial"
  mcaBoundHoldsFor_zero_iff   δ = 0 admissible ⟺ 1 ≤ ε·|F| ⟺ |F| ≥ 2^128 at ε*
  mcaBadFrac_mono             the bad fraction is monotone in δ
  no_mca_admissible_of_field_lt   |F| < 2^128 ⟹ NO radius is admissible
```

The lower half is trivial once looked at: at `γ = 0` the line *is* the zero
codeword, so it agrees with `C` on everything, while the pair `(0, w)` cannot be
explained because `w ∉ C`. One bad challenge, always, for every proper linear
code. The counting cap says there is never a second one at `δ = 0`.

**`no_mca_admissible_of_field_lt` is the sharp statement of the paper's own
caveat**: "assuming `|F|` is sufficiently large so that such a `δ*_C` exists" is,
on the MCA side, exactly `|F| ≥ 2^128`, and below that the challenge has no
answer at any radius. It subsumes `not_mcaBoundHoldsFor_small_field` above.

**But the `δ = 0` value is not a find.** It is the first row of [ABF26] Table 1,
where the paper writes `ε_mca(C,δ) = 1/|F|` and labels the reference "trivial".
An earlier version of this entry called it "the MCA counterpart of
`PerCode.capacity_admissible_iff`, at a fraction of the cost". The *Lean* is new
— `mcaError_zero_eq` and the admissibility iff did not exist here — but the
mathematics is the paper's own trivial row, and the `|F| < 2^128` corollary also
follows from Lemma 4.16.

**Severity [M], not [CLOSED].** The MCA challenge above `2^157` is untouched,
and nothing here is stated against the *rendering* `MCABoundHolds` — refuting
that needs primes `p` with `p − 1 = 2^v·c` and `c` bounded, which is a
Sierpiński-type question with no proof. Per code the ceiling is real; uniformly
it is not available, and that is the same divergence `G-TRANSCRIPTION` records
on the list side.

---

## `G-INTERLEAVE` **[CLOSED]** — the `m` in the grand list challenge is free

[ABF26] Theorem 4.7 ([Jo26]) says MCA does not see interleaving at all:
`ε_mca(C^{≡t}, δ) = ε_mca(C, δ)`.

**Correction (2026-07-28, literature sweep).** The claim that "the paper gives no
such theorem" on the list side was **false**. [ABF26] **Lemma 2.10** ([GGR11])
states it, four lines after Definition 2.9, and `Proxigap/Interleaving.lean:21`
already cited it. The `m` could have been discharged from day one — at the cost
of [GGR11]'s factor `binom(b+r,r)·ℓ^{r−1}`, which diverges as `δ → δ_min`. What
this directory adds is the **loss-free** version for F-linear codes, answering in
the small-list regime the tightness question [ABF26] poses in "The effect of
interleaving". Read `[CLOSED]` below as "closed in the literature since 2011;
sharpened and formalized here".

**Closed 2026-07-27** by `Proxigap/Domain/Interleave.lean`:

```text
  combine                        ⟨γ,c⟩ = Σ_j γ_j c_j, the slot combination
  combine_mem                    it lands in C, because C is a subspace
  card_filter_combine_eq_le      a pair's bad γ form a hyperplane: ≤ |F|^{m−1}
  exists_injOn_combine           N(N−1) < |F| ⟹ some γ separates N codewords
  exists_base_of_le_listSize_interleave   the interleaved list collapses
  listSize_le_interleave         the free direction (repeat the base word)
  listBoundHoldsFor_iff_base     the two challenges COINCIDE
```

The mechanism is a **random linear combination of the slots**. `⟨γ,·⟩` maps
`C^{≡m}` into `C` and preserves agreement, because agreement of the *tuples* at
a point is agreement of every slot. So the only thing to arrange is injectivity
on the `N` codewords of the list, and for a fixed pair the bad `γ` are those
killing one fixed nonzero vector — a hyperplane. Fewer than `N(N−1)` ordered
pairs, each ruling out `|F|^{m−1}` of the `|F|^m` combinations.

### The side condition is the prize's regime, exactly

Breaking the challenge needs `N > ε*·|F|`, so it suffices to run at
`N = ⌊ε*·|F|⌋ + 1`, and `N(N−1) < |F|` becomes `ε*²·|F| < 1`. Measured
(`experiments/interleave_regime.py`) the largest admissible `|F|` is
**`2^256 − 1`** — not approximately, exactly [ABF26]'s stated `|F| < 2^256`.

That is not a coincidence: `ε²|F| < 1 ⟺ ε·|F| < √|F|`. "The budget sits below
the square root of the field" and "a pairwise union bound closes" are the *same
inequality*. The paper's regime is precisely the regime in which interleaving is
invisible to the list challenge.

### What it buys

Every positive result in the directory may now be proved for the base code and
transported: `listBoundHoldsFor_interleave_of_base` upgrades any base list bound
to `C^{≡m}` for free. And the negative side already went the other way
(`listSize_le_interleave`). So `m` can be **deleted from the statement of the
grand list-decoding challenge** throughout the prize's regime — which is what
the paper's "and a constant `m`" was always doing informally, and it explains
why no bound anywhere in [ABF26] depends on `m`.

Standard axioms; zero `sorry`; no `native_decide`.

---

## `G-CAPREACH` **[M]** — how far below capacity the packing route reaches

**The question.** `isDeltaStarGrid_eq_capacity` settles `δ*_C` at the capacity
radius exactly when `C(n,k) ≤ ε*·|F|`. What about the codes where it does not?

**Answered 2026-07-28** by `Proxigap/Domain/PerCode.lean` §8 and
`experiments/capacity_reach.py`:

```text
  listBoundHoldsFor_of_packing            C(n,k) ≤ ε|F|·C(a,k) ⟹ (n−a)/n ok
  listBoundHoldsFor_capacity_sub          the same, as capacity − t/n
  isDeltaStarGrid_ge_packing              so δ*_C is at least the packing reach
  not_listBoundHoldsFor_at_capacity_of_budget_lt   and at most, at the top
  isDeltaStarGrid_lt_capacity_of_budget_lt         δ*_C < capacity, strictly
```

At `ρ = 1/2`, `|F| = 2^256`: **at** capacity for `n ≤ 128`; gap `0.0076` at
`n = 132`, `0.038` at `n = 160`, `0.148` at `n = 256`; the route stops beating
Johnson at `n = 332`; at `n = 2^20` it certifies `δ = 0.0001` against capacity
`0.5`. `|F| = 2^192` holds capacity only to `n = 64`, `|F| = 2^160` only to
`n = 32`.

**Not merely unproven above the threshold.** `capacity_admissible_iff` is an iff,
so `C(n,k) > ε*·|F|` *refutes* the capacity radius — the obstruction is the single
word `x ↦ x^k` with exactly `C(n,k)` codewords around it.

**What stays open.** Neither side of the sandwich uses the domain geometry: the
packing bound needs only minimum distance, and the refuting word is the same on
every evaluation set. The window between the packing reach and Tower.lean's KKH
ceiling `(1−ρ) − (c−1)/n` is wide for `n ≥ 256` and nothing occupies it. If
smoothness is ever going to help the *prover* — it has not yet, anywhere in this
directory — that window is where it must show up.

### The first attempt at occupying it, and what it settled

`Proxigap/Domain/BlockPacking.lean` fed the coset decomposition
`μ_n = ⨆_{j<B} g^j·μ_d` — the geometric object every other argument here runs
on — to the prover, and the answer is **no, not by localisation**:

```text
  listSize_mul_choose_le_on   packing inside any T ⊆ μ_n:  |Λ|·C(b,k) ≤ C(|T|,k)
  choose_mul_choose_le        C(B·N,k)·C(M,k) ≤ C(N,k)·C(B·M,k),  k ≤ M ≤ N
  global_le_shrunk          C(s+b+e,k)·C(b,k) ≤ C(b+e,k)·C(s+b,k)
  global_le_block_of_proportional           so the block bound is never better than global
  block_rate_bound            and needs ρ ≤ 1/B even to be non-vacuous
  concentration_necessary     localisation wins only if a < B·b, strictly
  listSize_le_of_concentration ... and this is what it would then give
```

The packing bound never needed the ambient domain — run it inside any `T` and it
counts `k`-subsets there. But **shrinking the arena always costs more than it
saves**, by two termwise inequalities: the `i`-th factors differ by
`i·(B−1)·(N−M) ≥ 0` for a block, and by `s·e ≥ 0` for a deletion. At `ρ = 1/2`
the block route is not even weaker — it is *vacuous* for every `B ≥ 2`, since a
block would need agreement `a ≥ 2k = n`. Measured
(`experiments/localisation_never_helps.py`; 53 298 brute-force cases, 0
failures): vacuous at `ρ = 1/2`, and `8.9×`–`10^16×` weaker at `ρ = 1/8`.

So the window survives, and the obligation is now explicit: a geometric
prover-side bound must prove **concentration** — some block where *every* list
element agrees on more than its proportional share. That is precisely what the
KKH families deny by construction: their agreement sets are unions of *whole*
blocks, so the density is exactly `a/n` in every block and `global_le_block_of_proportional`
applies with equality. The adversary's optimum is the configuration that defeats
the geometric bound.

### The window, reframed as a ladder — and its first rung, in Lean

`ST20.LADDER.L2.UNTESTABLE` recast the open window `[Johnson, first moment]` as
the [ST20] ladder: at `ρ = 1/2` the rungs `L/(L+1)·(1−ρ)` run `0.3333` (`L = 2`)
to `0.4961` (`L ≈ 127`), each a higher-order MDS property of `μ_n`.  The rung
`L = 2` was *measured* to fail, and the measurement was recorded as unable to
decide the rung — the field must be large for the rung to be plausible and small
for the search to terminate.

`Proxigap/Domain/Ladder.lean` turns both halves into theorems:

```text
  IsRung                      every received word has ≤ Lst codewords within δ
  st20Radius                  L/(L+1)·(n−k+1)/n, the rung
  not_isRung_of_firstMoment   Lst·|F|^n < |F|^k·C(n,r)(|F|−1)^r  ⟹  ¬IsRung
  card_le_of_isRung           contrapositive: a rung FORCES a large field
  three_sixteenths_in_window  1 − √(11/16) < 3/16 < st20Radius 2 16 12 = 5/24
  F17_not_isRung_two          ¬IsRung (ZMod 17) μ₁₆ 12 2 (3/16)
```

`F17_not_isRung_two` is the brute-force run's own parameters (`n = 16`, `k = 12`,
`q = 17`, `δ = 3/16`, measured max `35`), now settled by arithmetic:
`2·17^16 = 167042·17^12` against `17^12·C(16,3)·16^3 = 2293760·17^12`.  No search,
no adversarial word, no `native_decide` — the average list already exceeds `2` by
a factor `13.7`, and the maximum is at least the average.

`card_le_of_isRung` is the same statement as the feasibility obstruction: a rung
can hold only if `C(n,r)·(|F|−1)^r ≤ Lst·|F|^{n−k}`.  So the regime where a rung
is testable is exactly the regime where counting already refutes it.  **What this
does not touch** is the large-field regime the prize lives in, where the average
list is far below `1` and the first moment is silent; the rung is open there, and
the refutation is uniform in `Lst`, so the lemma retires every rung at small `q`
at once and none at large `q`.

Standard axioms; zero `sorry`; no `native_decide`.

---

## `G-TERWILLIGER` **[OPEN]** — the base point every bound throws away

**The observation.** `Delsarte.lean` bounds through `autocorr h u = Σ_x h(x)h(x+u)`
— a function of the *difference* only. That is the Bose–Mesner algebra of the
Hamming scheme: translation invariant, commutative, blind to any distinguished
word. But the grand list challenge asks for `max_f |Λ(C, δ, f)|`, which **has a
base point**, and every bound in this directory discards it before it starts.

The algebra that keeps it is the **Terwilliger (subconstituent) algebra**: the
adjacency relations together with the projections onto the spheres `S_i(f)`. For
the hypercube it is a homomorphic image of `U(sl₂)` — the sphere projections are
the weight spaces, the raising/lowering operators the `sl₂` triple (Go, *European
J. Combin.* 23 (2002) 399–429). That decomposition block-diagonalizes Schrijver's
semidefinite program (IEEE-IT 51(8), 2005), which **strictly improves** the
Delsarte LP bound for `A(n,d)`.

**Done 2026-07-28** by `Proxigap/Domain/Terwilliger.lean` — the frame, not the
`sl₂` action:

```text
  sum_choose_agreement_le          Σ_c C(|agree(f,c)|,k) ≤ C(n,k)      (F1)
  sphereCount / sum_sphereCount    the profile a_i, and Σ a_i = |Λ|
  sum_sphereCount_mul_choose_le    Σ_i a_i·C(n−i,k) ≤ C(n,k)           (F1)
  sphereCount_mul_choose_le        …and every single term separately
  card_close_le_one                Σ_{2i ≤ n−k} a_i ≤ 1                (F2)
  listSize_mul_choose_le_of_graded the collapse recovers WorstCase exactly
```

`WorstCase`'s disjointness argument never needed the worst case: the `k`-subsets
of each agreement set are disjoint families of size **exactly** `C(|agree|, k)`.
(F2) is unique decoding, restated as a constraint on the profile — invisible to
any bound that collapses the grading, because the collapsed bound never knows
which sphere a codeword came from.

**No numerical improvement, and that is proved rather than hoped.** `C(n−i,k)` is
decreasing in `i`, so the LP `max Σ a_i` subject to (F1) puts all mass at the
largest admissible `i` and returns exactly `C(n,k)/C(m,k)` — what `WorstCase`
already had. (F2) constrains only small `i`, where the optimum puts nothing.

**What stays open — and it is now a sharp question.** "Beat Johnson" becomes
**find a facet of this polytope that couples different spheres**: a joint
constraint on `a_i` and `a_j` that no sum of single-sphere constraints can
express. That is exactly the shape of the Terwilliger constraints — PSD
conditions on the *triple* counts `(d(f,c), d(f,c'), d(c,c'))` — and it is why
the SDP beats the LP. Two obstacles are known in advance and should not be
rediscovered: Schrijver's SDP is numerical and binary, so at `n = 2^20`,
`q = 2^256` it cannot be run; and a triple constraint is **metric**, so by
`JOHNSON.THREE.CONSTRAINTS` this frame is itself capped at Johnson unless the
arithmetic of `μ_n` enters through the coefficients.

### The coupling facet, found — and why it does not move the answer

**Answered 2026-07-28** by `Proxigap/Domain/Coupling.lean`. The coupling comes
from the **covering multiplicity** `N(x) = #{c ∈ Λ : c(x) = f(x)}`, because
`Σ_x N(x) = Σ_i a_i·(n−i) = S` weights each sphere by its own radius where
`L = Σ_i a_i` does not:

```text
  sum_covMult_sq        Σ_x N(x)² = Σ_{c,c'} |A_c ∩ A_{c'}|
  sum_covMult_sq_le     … ≤ S + L(L−1)(k−1)
  sum_sq_add_le         Σ_x N(x)² ≥ (2q+1)·S − n·q(q+1),  every q : ℕ
  coupling_facet        the resulting constraint, coupling S and L
  coupling_facet_profile … written on the sphere profile
```

`sum_sq_add_le` is the termwise fact that `(N − q)(N − q − 1) ≥ 0` **for
integers**, summed. At `q = ⌊S/n⌋` it beats Cauchy–Schwarz by `r(1 − r/n)` with
`r = S − qn` — the Johnson–Schönheim floor, arithmetic and not metric, which is
what `JOHNSON.THREE.CONSTRAINTS` demands.

**It is worth one codeword and zero grid steps.** Measured with exact integers
(`experiments/coupling_facet_gain.py`; the effect is `O(1)` against `L ≈ 2^128`
and floats cannot see it): at `ρ = 1/2`, `ε*|F| = 2^128`, the gain in radius is
**zero at every `n` from `2^4` to `2^20`**, and the gain in `L` is at most one.

`no_additive_gain_moves_johnson` proves why, structurally. The constraint is

```text
        L²·m²  +  n·G   ≤   n·L·m  +  n·L(L−1)·κ ,     m = n−e,  κ = k−1,
```

and the gain `G` enters the **constant** term, while the radius at which the
method dies is where the coefficient of `L²` changes sign, `m² = n·κ`. Once
`m² ≤ n·κ` the constraint holds for arbitrarily large `L` — **for every `G`**.
An additive correction cannot move a sign change.

That also explains `LOWER.JOHNSON.SATURATED` from a second direction: the
certified list size does not creep up to the budget and cross it, it **jumps**,
from `302 930` to unbounded in one grid step at `n = 2^20`. A budget is an
additive change too, which is why it was measured to be worth exactly zero.

**The surviving target, now named.** Moving the lower end requires improving the
**coefficient of `L²`** — the pairwise bound `|A_c ∩ A_{c'}| ≤ k−1` itself, not
the moment inequality wrapped around it. That bound is exact for *arbitrary*
point sets, so an improvement must use the arithmetic of `μ_n`: that
`A_c ∩ A_{c'}` is the zero set of a low-degree polynomial **on a multiplicative
subgroup**, which `Vanishing.lean` knows things about and `Coupling.lean` does
not use. That is what is left of `G-TERWILLIGER`.

### The cocycle, walked — and it is vacuous where the bound lives

**Answered 2026-07-28** by `Proxigap/Domain/Cocycle.lean`. The structure is real:
`Z_{cc'} ∩ Z_{c'c''} ⊆ Z_{cc''}`, and sharper, all three pairwise intersections of
a triple are the *same* set (`agreementSet_trans`, `agreementSet_inter_eq`). It is
transitivity of equality and it is not formal.

**But the coefficient multiplies `|A_c ∩ A_{c'}|`, and those share a base point.**
`cocycle_of_basePoint` proves `(B₁ ∩ B₂) ∩ (B₂ ∩ B₃) = B₁ ∩ B₂ ∩ B₃` for an
**arbitrary** family of finite sets — no code, no field, no transitivity in the
proof. So every consequence the cocycle has for the `A`'s it has for any three
sets whatever. The reason is structural: at each `x`, "takes the same value at
`x`" is an equivalence relation on the code, and the `A_c` are all subsets of the
**single class** containing `f(x)`. Transitivity inside one class is free. The
cocycle bites only *between* classes — codewords not all near a common word —
which is exactly what a base-pointed bound never looks at.

The axiom check corroborates it: `cocycle_of_basePoint` needs only
`[propext, Quot.sound]`, **no `Classical.choice`**, while every code-theoretic
statement in the module needs all three.

And `sum_covMult_sq_eq` shows there was no slack to look for — the off-diagonal
sum is an **identity**, `Σ_{c≠c'}|A_c ∩ A_{c'}| + Σ_c |A_c| = Σ_x N(x)²`, so any
constraint expressible in the `A`'s is a constraint on the `N`-distribution.

**What replaces it.** `offdiag_le_of_pairwise_le` restates the bound with `κ` as
an explicit parameter, and `offdiag_le_of_slack` prices one unit: a **single**
pair falling short improves the sum by `2`, a uniform improvement to `κ − 1` by
`L(L−1)`. So the residual question is now exact —

> can `L` codewords of `RS[F, μ_n, k]` have **every** pair agreeing on exactly
> `k − 1` points of `μ_n`?

That is a higher-order MDS question about `μ_n` — the same one `Ladder.lean`
reaches from the [ST20] side. **The counting is finished.**

Standard axioms; zero `sorry`; no `native_decide`.

### The geometry, and the first positive result at the lower end

**Answered 2026-07-28** by `Proxigap/Domain/Extremal.lean`. Read spherically, put
`f` at the centre and normalise: `μ = (n−e)/n` is the cosine of the angle to `f`,
`κ/n = (k−1)/n` the cosine between codewords. The list is a spherical code inside
a **cone** of half-angle `arccos μ`. Then:

* `Coupling.lean`'s `Σ_x N(x)² ≥ S²/n` **is** Rankin's `‖Σ vᵢ‖² ≥ 0` — the Gram
  matrix being positive semidefinite;
* `no_additive_gain_moves_johnson`'s sign change `m² = n·κ` **is** the cone-angle
  condition `μ² = κ/n`, i.e. Rankin's `1 + 1/ε` blowing up as `ε → 0`.

Rankin is attained by a **regular simplex**, and here the balance condition is
visible with no inner-product space at all, because `sum_sq_add_le` was proved
termwise from `(N − q)(N − q − 1) ≥ 0` for *integers*:

```text
  sum_sq_add_eq_iff       (2q+1)S = Σ N² + n·q(q+1)  ⟺  ∀x, N(x) ∈ {q, q+1}
  card_covMult_succ       exactly r = S − qn points at q+1, the rest at q
  covMult_constant_iff    N constant  ⟺  n ∣ S
  covMult_of_saturating   … on the domain
```

**A saturating list covers `μ_n` as evenly as the integers allow.** The simplex,
over the roots of unity.

**This explains the measurement.** The integral facet was worth one codeword and
zero grid steps because its gain over Cauchy–Schwarz is `r(1 − r/n)`, which
**vanishes exactly at `r = 0`** — the perfectly balanced configuration. The
sharpening is worth something everywhere except at the extremum. The adversary
sits at the one point the floor cannot see.

**And it is the first positive structural result at the lower end** — everything
else in this gap is a no-go. To beat Johnson it now suffices to rule out balanced
configurations, and balance is *arithmetic*: `n ∣ S`, covering multiplicity
constant. That is also the shape of the known adversary — KKH's whole-coset
agreement sets cover `μ_n` uniformly, so the family that defeats the geometric
bound with equality is exactly the family this theorem predicts.

Whether `RS[F, μ_n, k]` admits balanced configurations *beyond* those is the
higher-order MDS question `Cocycle.lean` and `Ladder.lean` both arrive at.

Standard axioms; zero `sorry`; no `native_decide`.

### The embedding, built — and the family it reveals

**Answered 2026-07-28** by `Proxigap/Domain/Embedding.lean`. `Extremal.lean`
wrote the story in Gram-matrix language but never built the embedding. Classical
(Torgerson) multidimensional scaling is that construction — double-centre `D⁽²⁾`,
embed iff the result is PSD (Schoenberg) — and here the answer is *yes, always*:

```text
  sq_dist_emb            Σ_p (emb x p − emb y p)² = 2·d_H(x,y)
  inner_centered         ⟨v_c, v_{c'}⟩ = d(f,c) + d(f,c') − d(c,c')
  inner_centered_nonneg  … and it is ≥ 0 (the triangle inequality)
  gram_psd               0 ≤ Σ_{c,c'} u_c u_{c'} ⟨v_c,v_{c'}⟩ for EVERY u
  gram_psd_ones          the instance u ≡ 1 — which is Coupling.lean's step
```

`√d_H` is Euclidean with an explicit embedding, over `ℚ`, no square roots.

**The point: PSD is one inequality per test vector, and we used one.** Everything
proved at the lower end here is `u ≡ 1`. A `u` weighting codewords by distance to
`f` couples different spheres — what `G-TERWILLIGER` asked for.

**The nonnegative half still collapses** (worked on paper, *not* formalized,
recorded so it is not re-attempted): for `u ≥ 0`, `gram_psd` with only
`d(c,c') ≥ d_min` gives `U·Σ u_c d(f,c) ≥ d_min(U² − Σ u_c²)/2`. A subset
indicator gives `2·Σ_{c∈T} d(f,c) ≥ (|T|−1)·d_min` — a real coupling family — but
at radius `≤ e` it becomes `U²(d_min − 2e) ≤ d_min·Σ u_c²`, and Cauchy–Schwarz
makes `U²/Σ u_c²` maximal at **constant `u`**. All-ones is already optimal.
`Extremal.lean` put the adversary at the balanced configuration, which is exactly
where every member agrees.

**What survives is not PSD.** The entries are *also* nonnegative, so the true
constraint set is **doubly nonnegative** — PSD and entrywise nonnegative — which
is strictly smaller and is not a spectral condition. That is where Schrijver's
SDP lives and where no sum of Rankin-type inequalities reaches. This module
supplies the cone; it does not optimise over it.

Standard axioms; zero `sorry`; no `native_decide`.

### Past the Johnson radius, by dropping the metric hypothesis

**Answered 2026-07-28** by `Proxigap/Domain/Occupancy.lean`. Four modules had
confirmed that metric arguments stop at `1 − √((k−1)/n)`. This one is not metric.

The list's differences span a subspace. With `u_c = c − c₀` and `W = span{u_c}`,
the condition `c(x) = f(x)` reads `u_c(x) = f(x) − c₀(x)` — which says `u_c` lies
in a **coset of the hyperplane `ker(ev_x)`**. That is a *linear* condition, and no
distance appears in it. So `N(x)` is controlled by hyperplane-coset occupancy, an
anticoncentration quantity:

```text
  SeparatedOff Λ f Z h       N(x) ≤ h off an exceptional set Z
  card_le_of_separated       L·(n − e − z) ≤ (n − z)·h,   z = |Z|
  line_separated             a line has h = 1, off its direction's zeros
  card_le_of_line            L·(n − e − z) ≤ n − z
  card_le_of_line_rs         L·(n − e − (k−1)) ≤ n, for RS
```

**No square root, no Johnson radius.** The bound is finite whenever `e + z < n`;
with `z ≤ k−1` that is `e < d_min`. Measured
(`experiments/occupancy_line_bound.py`): **11 662 brute-force cases** over
`F₁₇, μ₁₆, k = 12` — every line through two codewords, every received word on the
line, every radius — **zero violations**; and at `ρ = 1/2` from `n = 2^4` to
`2^20`, Johnson certifies nothing above `δ = 0.2929` while the line bound is
finite to `δ_min = 0.5000`, at every `n`. At `δ = 0.4` it reads `L ≤ 10`.

**And the received word drops out.** `ClassBounded Λ x h` — every agreement class
at `x` has size `≤ h`, over all values — does not mention `f`, and
`covMult_le_of_classBounded` turns it into `N_f(x) ≤ h` for *every* `f`, since
the codewords agreeing with `f` at `x` all take the single value `f(x)`. So
`card_le_of_classBounded` holds for every received word at once: the open
question is about the **codeword configuration alone**, with the `∀ f` of the
grand challenge discharged by a second, independent route.

**The honest scope.** `h ≤ L − 1` always — the configuration contains `0` and
spans `W`, so it cannot sit inside one hyperplane coset — and at `h = L − 1` the
bound degenerates to `L·e ≥ n − z`, a *lower* bound saying nothing. So this is
**not** a bound on the grand challenge: the adversary may choose a
high-dimensional configuration where `h` grows with `L`.

What it is: the first result here that says anything above Johnson, and a
reduction of the whole remaining difficulty to one quantity `h` that is **linear
rather than metric** — precisely what `JOHNSON.THREE.CONSTRAINTS` demands of any
real improvement. Bounding `h` for `RS[F, μ_n, k]` is a Littlewood–Offord
question about the differences, and it is open.

Standard axioms; zero `sorry`; no `native_decide`.

### `h` is not boundable — and the witness is the simplest ghost

**Answered 2026-07-28** by `Proxigap/Domain/Concentration.lean`, negatively. Fix
any `Q` of degree `< k` and take

```text
        c_λ  =  λ + (β − λ)·Q ,        λ ∈ F .
```

Every member is a codeword, distinct `λ` give distinct codewords — and wherever
`Q(x) = 1` the family **collapses**: `c_λ(x) = β` for every `λ`. So the agreement
class there is the whole family, and `not_classBounded_spread` refutes
`ClassBounded Λ x h` for every `h` below the family size, which is free up to
`|F|`.

**The domain supplies the collapse points.** Take `Q = X^j`, `j` a power of two
dividing `n` with `j < k`. Then `Q(x) = 1 ⟺ x ∈ μ_j`, so the collapse covers an
**entire block** of `μ_n = ⨆ g^i·μ_j`. Pairwise differences are
`(λ−λ')(1 − X^j)`, vanishing exactly on `μ_j`.

So substituting `h = L` into `card_le_of_classBounded` gives `e ≥ 0` — vacuous,
as it must be. `OCCUPANCY.PAST.JOHNSON` is a bound on *anticoncentrated*
configurations and cannot be promoted.

**The obstruction is the block, for the fifth time**, and now the witness has a
name: `1 − X^j` is the simplest **ghost** in the sense of
`notes/THREE_NAMES_FOR_ONE_OBJECT.md` — a `{−1,0,1}` element of `F[X]/(X^n−1)`
supported on two points. That note's claim *"the blocks are the known ghosts"* is
confirmed here from the `δ*` side, by an independent construction.

### Using the block positively — and what "tensor" really means here

Two clarifications, both proved in `Concentration.lean` §4.

**The line bound already covers the witness.** The spread family's differences are
all proportional to `1 − X^j`, so it is a *line*, and `Occupancy.card_le_of_line`
applies with `Z = μ_j`: `L·(n − e − j) ≤ n − j`, which at `ρ = 1/2`, `j ≈ k−1`,
`δ = 0.3` forces `L ≤ 2`. So the construction refutes **uniform** control of `h`
without defeating the occupancy route on lines — there the block is absorbed into
the exceptional set.

**The block constrains the adversary too.** `blockGhost_block_lt`: `X^j` must have
degree `< k`, so `j < k` — a block ghost can only collapse a block of size
`< ρ·n`. And `eq_of_agree_on_block`: a block of size `≥ k` is a **uniqueness set**,
on which no two distinct codewords agree at all. The degree budget bounds how big
a block the adversary can hide in.

**On tensors.** `μ_n` is cyclic of 2-power order, hence **indecomposable** as a
group — there is no genuine tensor splitting. What the FFT factorises is the
*coset decomposition with twiddle factors*: `P(X) = Σ_a X^a·Q_a(X^B)`, so
evaluation on `μ_n` is `B` evaluations on `μ_d` twisted by `x^a`. That twist is
precisely why the block structure resists being used as a product, and why the
folding recursion loses a factor of two in the radius rather than being exact.

### Beating the ghost: the occupancy recurses on dimension

**Answered 2026-07-28** by `Proxigap/Domain/Thin.lean`. One ghost was already
beaten — the spread family is a line, and `card_le_of_line` handles lines to
`δ_min`. What was open is configurations built from *several* ghosts.

The recursion: at a point `x` outside the common zero set, an agreement class
consists of codewords all taking the same value at `x`, so **all their differences
vanish at `x`** — the class's difference space sits inside a hyperplane of the
original. A class is a configuration of *one lower dimension*, and the occupancy
at `x` is bounded by the maximum list size one dimension down.

```text
  Thin Λ Z 0        =  |Λ| ≤ 1
  Thin Λ Z (d+1)    =  every class off Z is Thin … d
  thin_one_of_line     a line is Thin … 1
  card_le_of_thin      |Λ|·(n − e − z)^d ≤ (n − z)^d
  card_le_of_thin_line d = 1 recovers the line bound
```

Purely combinatorial — no linear algebra in the definition — and **no Johnson
radius**: finite whenever `e + z < n`, i.e. with `z ≤ k−1` for every `e < d_min`.

**What it buys.** At `ρ = 1/2`, `δ = 0.4`, `z = k−1` the ratio is `5`, so `L ≤ 5^d`
and the challenge budget `2^128` is met for every configuration of **dimension
`d ≤ 55`** — at a radius where Johnson is vacuous. This is the first bound here
that is both past Johnson *and* applies to configurations that are not lines.

**What it costs.** `d ≤ min(|Λ|−1, k)` is unbounded in general, so the recursion
is self-referential at large `L` and does not close on its own. The bound is
conditional on dimension.

**And the conditional is the higher-order MDS question.** `Ladder.lean` and
`Cocycle.lean` both arrive at "can `L` codewords be in general position for
Schubert-type intersections"; the same parameter reappears here as the dimension
of the difference space. Bounding `d` closes the lower end — the same open
problem, now with a stated exchange rate: **one factor of `(n−z)/(n−e−z)` per
dimension.**

Standard axioms; zero `sorry`; no `native_decide`.

### Bounding the dimension: `d + z ≤ k`, sharp — and it gives back packing

**Answered 2026-07-28** by `Proxigap/Domain/Depth.lean`. Every element of the
difference space `W` vanishes on `Z(W)`, so `W` lies in the degree-`<k`
polynomials divisible by `∏_{x∈Z(W)}(X−x)` — dimension `k − z`. Hence

```text
        d + z  ≤  k .
```

Dimension and exceptional set trade off exactly, and their sum is the code's
dimension.

**Combinatorially**, with no `finrank`: peel, but let the peeled point **join**
the exceptional set — otherwise the recursion stalls, since every survivor of a
peel at `x` already agrees at `x`.

```text
  ThinI Λ Z d          Thin, with the peeled point retained
  thinI_of_agree       codewords agreeing on Z are ThinI Λ Z (k − |Z|)
  thinI_of_rsCode      every list of codewords is ThinI Λ ∅ k
```

**And feeding it back gives exactly what we already had.** At depth `k − z` with
the exceptional set growing by one per level,

```text
        |Λ| ≤ ∏_{i=0}^{k−z−1} (n − z − i)/(n − e − z − i) ,
```

which at `z = 0` telescopes to `|Λ| ≤ C(n,k)/C(n−e,k)` — **exactly**
`WorstCase.listSize_mul_choose_le`. Numerically at `ρ = 1/2`, `δ = 0.4` both read
`2^{0.61n}`.

So the occupancy recursion and the packing bound are **the same bound**, reached
from two sides: one peels coordinates, the other counts `k`-subsets. The
unconditional dimension bound is exactly strong enough to return what we had and
no more.

**What survives.** `Thin.lean`'s conditional `L ≤ 5^d` at `δ = 0.4` is genuinely
past Johnson and applies to configurations that are not lines. Gaining
*unconditionally* needs `d ≪ k` for the specific configurations that arise —
the higher-order MDS question again, now with a fully explicit exchange rate:
**one factor of `(n−z)/(n−e−z)` per dimension, and `k − z` dimensions available.**

Standard axioms; zero `sorry`; no `native_decide`.

### Thermodynamics: this is ice, not diamond (`THERMO.FRUSTRATION.NOT.CRYSTAL`)

Write `S(δ) = log_{|F|} max_f |Λ(C,δ,f)|` — a genuine residual entropy, the log of
a ground-state count. Four **proved** theorems line up with crystallography
exactly:

| crystallography | our theorem |
|---|---|
| third law: non-degenerate ground state at `T = 0` | `Terwilliger.card_close_le_one` — at most one codeword within half `d_min`, so `S = 0` below `δ_min/2` |
| commensuration | `Extremal.covMult_constant_iff` — `N(x)` constant **iff** `n ∣ S` |
| forced defect population | `Extremal.card_covMult_succ` — when `n ∤ S`, exactly `r = S − qn` sites carry `q+1` |
| defect energy | `Coupling`'s integral gain over Cauchy–Schwarz is exactly `r(1 − r/n)` — zero at `r = 0`, maximal at `r = n/2` |

**The arithmetic gain of `COUPLING.FACET.NOGO` *is* the defect energy.**

**And the third law is inverted here, which is the point.** In physics a perfect
crystal has zero residual entropy; `EXTREMAL.BALANCED` proves the perfectly
ordered configuration — uniform covering multiplicity — is precisely the one that
**saturates** the bound, where the list is *largest*. The symmetric configuration
carries the entropy. That is **frustration**, not crystallisation: the right
comparison is Pauling's spin ice, where the symmetric ground-state manifold is
extensively degenerate *because* of the symmetry — not diamond, where symmetry
gives uniqueness.

**The machinery provably does not transfer**, established independently:
`lit_sweep33` searched for exact ground-state counting methods and found every one
(ice rules, dimers, Pauling) needs **local** constraints, while ours is global and
Fourier — `[NOT FOUND]`. So the vocabulary is exact and the tools are unavailable,
which is why this is a reading and not a route.

Fenced as an analogy. The repository has retracted three physics puns already
(`CORRECTION_only_math_certifies.md`, `time_crystal_direction.md`,
`exceptional_primes_residual_entropy.md`) and carries `FENCE.ENTROPY`; nothing
above is claimed beyond the four cited theorems.

### Breaking the frustration: the third moment, and where the manifold splits

**Answered 2026-07-28** by `Proxigap/Domain/Triple.lean`. Everything in the
description of the frustrated adversary — commensurate, uniform covering, `N(x) ∈
{q,q+1}` — is a function of the **sphere profile**, and so is every bound that
stalls at Johnson. Order-by-disorder means finding a constraint the profile does
not determine. Pairs are spent; **triples are new**.

```text
  sum_covMult_cube   Σ_x N(x)³ = Σ_{c,c',c''} |A_c ∩ A_{c'} ∩ A_{c''}|
  nested_triple_le   the pairwise-distinct part ≤ L(L−1)(L−2)·t
```

Running the `j`-th moment with `τ_j` the normalised `j`-wise intersection bound,
the constraint bites when `μ^j > τ_j`, i.e. `δ < 1 − τ_j^{1/j}`. At `ρ = 1/2`:

| `j` | `τ` | certified `δ <` | |
|---|---|---|---|
| 2 | `K` | **0.2929** | the Johnson bound |
| 3 | `K` | 0.2063 | worse — the line-like regime |
| 3 | `K^{3/2}` | 0.2929 | the crossover, exactly Johnson |
| 3 | `K²` | **0.3700** | generic triples — **past Johnson** |

**The manifold splits at `t = K^{3/2}·n`**, and the two sides are complementary:

* `t` **small** (triples like independent pairs): the third moment reaches
  `δ < 0.370`, well past Johnson.
* `t` **large**: by `Cocycle.agreementSet_inter_eq` the three pairwise zero sets
  of a triple coincide — the **line** configuration, handled to `δ_min` by
  `Occupancy.card_le_of_line` and `Thin.card_le_of_thin`.

**The crossover was checked, and it is REFUTED.** `spread_triple_ge`: take the
received word to be a member of `Concentration.spread` itself; then every other
member's agreement set contains the whole collapse locus `{x : Q(x) = 1}`, so
every triple intersection does. With `Q = X^j` that is `μ_j`, size `j`, and `j`
may be taken up to `k−1` — so **`t/n` reaches `K`, well above the crossover
`K^{3/2} = 0.354`.** The `δ < 0.370` row is unreachable without an extra
hypothesis, and the third moment does not improve on Johnson in general.

`inter3_le_codeword_agree` says why in one line: `t` is bounded by a pairwise
agreement of two **codewords** — exactly the `κ` this directory cannot move.

The witness is, again, a **line**. So the dichotomy survives only in its
defensible form: `t` large means line-like, and lines are handled to `δ_min` by
`Occupancy` and `Thin`. What is refuted is the hope that `t` is *generically*
small enough to assume.

(Still not proved: that `Σ_x N(N−1)(N−2)` equals the pairwise-distinct triple sum
— routine inclusion–exclusion. Moot now that the crossover is gone.)

Standard axioms; zero `sorry`; no `native_decide`.

### Variance: the two contractions of one tensor

**Answered 2026-07-28** by `Proxigap/Domain/Variance.lean`. Every bound here is a
contraction of a single object — the incidence matrix of the list,
`M[x,c] = [c(x) = f(x)]` — which carries **two index types**: the *position*
`x ∈ μ_n` (codeword space, pushes forward) and the *codeword* `c ∈ Λ` (message
space, pulls back). `M` is mixed, one of each.

```text
  Coupling.sum_covMult_sq   Σ_x N(x)² = Σ_{c,c'} |A_c ∩ A_{c'}|          (MᵀM)
  Variance.sum_agreement_sq Σ_c |A_c|² = Σ_{x,x'} #{c : agrees at x, x'}  (MMᵀ)
```

Same tensor, two traces. What differs is what can then be bounded:

* contract over **positions** → pairs of *codewords*, bounded by
  `|A_c ∩ A_{c'}| ≤ k−1` — the **Johnson** route;
* contract over **codewords** → `k`-subsets of *positions*, bounded by "`k` points
  determine a codeword" — the **packing** route.

**Neither dominates, and now we know why.** At `ρ = 1/2`, `δ = 0.2` Johnson gives
a constant and packing is exponential; at `δ = 0.4` Johnson is vacuous and packing
gives `2^{0.61n}`. They contract different indices — refining one will never
subsume the other.

**And one side is finished.** `DEPTH.DIMENSION.SHARP` proved the peeling recursion
telescopes to `C(n,k)/C(n−e,k)` exactly, so the position side has one answer and
we have it. The codeword side is the open one, which is where `Triple.lean` sits.

**The metric.** Variance becomes index-raising only with a metric, and here the
map between the index types is the evaluation map `P_{<k} → F^{μ_n}` — the
Vandermonde on `μ_n`, i.e. the **DFT**. Raising an index *is* the Fourier
transform, and `Weyl.lean`'s Plancherel identity says the metric is an isometry.
That is why `FirstMoment` and `Delsarte` sit on the position side, `Coupling` on
the codeword side, and they still talk to each other.

**Rank — the other half of the tensor structure.** The order-`j` intersection
tensor decomposes into rank-one terms, and it is the *same* family at every order:

```text
  inter_eq_sum    |A_c ∩ A_{c'}|            = Σ_x u_x(c)·u_x(c')        = Σ_x u_x^{⊗2}
  inter3_eq_sum   |A_c ∩ A_{c'} ∩ A_{c''}|  = Σ_x u_x(c)u_x(c')u_x(c'') = Σ_x u_x^{⊗3}
```

with `u_x(c) = [c(x) = f(x)]`. These are **symmetric nonnegative CP decompositions
of length `n`**, so every moment tensor here has CP-rank `≤ n`, and the moment
identities are these entrywise statements *contracted* — the entrywise form is
strictly stronger. In one line: **the evaluation points are the rank-one terms**,
there are `n` of them, and every contraction-derived bound spends against that one
decomposition. It is also why `Depth` found the position side closed at `k` rather
than `n`: the code cuts the effective rank, which is exactly `d + z ≤ k`.

**Caution.** `Duality.lean`'s `Λ_max(m,w) = Λ_max(n−m,w)` is a *third* pairing —
code against dual code — **not** the covariant/contravariant duality here. The two
must not be run together.

### Riemannian geometry: we are the model space (`RIEMANN.WE.ARE.THE.MODEL`)

**No-bridge for the machinery, one exact correspondence.**

Every global theorem of the subject — Bonnet–Myers, Cartan–Hadamard,
Bishop–Gromov, the sphere theorem — has *complete Riemannian manifold* in its
hypothesis. Our spaces are finite: `μ_n` has `n` points, Hamming space `|F|^n`.
No smooth structure, no tangent bundle, no sectional curvature.

But the geometry is not absent — `Embedding.sq_dist_emb` puts the list on a
genuine round sphere (`√d_H` **is** Euclidean, explicitly and rationally), and
`Extremal` reads it as a spherical code in a cone. **That sphere has constant
curvature**, and that is exactly why comparison gives nothing: every one of those
theorems *compares* a variable-curvature manifold to a constant-curvature model.
We are the model. Comparison degenerates to equality.

Discrete curvature (Ollivier–Ricci, Bakry–Émery) does apply — the Hamming graph
has positive Ricci — but Bonnet–Myers there returns diameter `≤ n`, the exact
diameter, and the concentration it implies is the concentration already in use.

**The one exact correspondence, and it explains a theorem we have.** A *conjugate
point* is where the index form — the second variation of arc length — stops being
positive definite; beyond the first one, geodesics stop minimising and comparison
arguments fail. Our bound comes from the Gram matrix being PSD
(`Embedding.gram_psd`), and `no_additive_gain_moves_johnson` proves the radius is
set by the **sign change** of the coefficient of `L²` — `m² = nκ`, which in the
spherical reading is `cos²θ_f = cos θ_pair`. That is a quadratic form losing
definiteness.

**So the Johnson radius is the first conjugate point of the configuration**, and
the theorem that no additive correction of any size can move it is the discrete
counterpart of "beyond the first conjugate point, comparison gives nothing." That
is an explanation of the obstruction, not a route past it — and it says the known
cure is to leave the comparison framework, which is exactly what
`Occupancy.lean` did by replacing the metric hypothesis with a linear one.

Fenced. Consistent with `notes/prime_thermo_zeta_fence.md` and
`notes/information_gravity_in_crystals.md`, which already record "almost
everything NO-BRIDGE" for Riemann–Cartan readings.

### Portrait of the object in the frustration zone

The zone is `δ ∈ [0.2929, 0.4961)` at `ρ = 1/2`, `n = 2^20`, `|F| = 2^256` — from
the Johnson radius to where the first moment refutes. Everything below is a
consequence of proved theorems in this directory.

| `δ` | ghost zero sets | packing `log₂ L ≤` | `Thin` needs `d >` | if a line, `L ≤` |
|---|---|---|---|---|
| 0.30 | `[0.40n, 0.50n]` | 415 043 | 97 | 2 |
| 0.35 | `[0.30n, 0.50n]` | 517 391 | 74 | 3 |
| 0.40 | `[0.20n, 0.50n]` | 639 617 | 56 | 4 |
| 0.45 | `[0.10n, 0.50n]` | 795 111 | 39 | 9 |
| 0.49 | `[0.02n, 0.50n]` | 974 118 | 23 | 49 |

**The list is finite everywhere in the zone.** This is not a region where we lack
a bound — `WorstCase`/`Depth` give one at every `δ < δ_min`. It is a region where
the bound we have exceeds the budget `2^128` by a factor of about `2^{639000}`.

**What a violating list must therefore be** — all forced:

* **high-dimensional**: `d ≥ 56` at `δ = 0.40`, else `Thin.card_le_of_thin`
  gives `L ≤ 5^d ≤ 2^128`;
* **not a line**, and not close to one: `Occupancy.card_le_of_line` gives `L ≤ 4`;
* **built from ghosts in a narrow band**: `Φ = c − c'` has
  `n(1−2δ) ≤ |Z(Φ)| ≤ k−1`, i.e. `[0.20n, 0.50n]` at `δ = 0.40`;
* **shallow in common agreement**: `d + z ≤ k` (`Depth`), so `d ≥ 56` forces
  `z ≤ k − 56`;
* **a perfect crystal, if it saturates**: `N(x) ∈ {q, q+1}` with exactly
  `r = S − qn` defect sites, and `r = 0` iff `n ∣ S` (`Extremal`).

**And it is frustrated in the exact sense**: the maximally ordered configuration
is the one carrying the largest list. Symmetry creates degeneracy rather than
removing it — ice, not diamond (`THERMO.FRUSTRATION.NOT.CRYSTAL`).

**Why every bound stops at the boundary**: the Johnson radius is the first
conjugate point — the Gram matrix loses definiteness at `μ² = K`
(`RIEMANN.WE.ARE.THE.MODEL`), and `no_additive_gain_moves_johnson` proves nothing
entering additively can move a sign change.

**What is still live**: the position-side contraction is closed (`Depth`), so all
freedom is codeword-side (`Variance`). The third moment was the candidate there
and its crossover is now **refuted** (`spread_triple_ge`): `t/n` reaches `K`,
above the `K^{3/2}` the third moment needs. So the zone is unchanged at
`[0.2929, 0.4961)`, and the surviving target is the one it has been since
`Coupling`: the coefficient `κ`, which `inter3_le_codeword_agree` now shows also
caps the triple parameter.

### Nilmanifolds: we are the 1-step case (`NILMANIFOLD.WE.ARE.ONE.STEP`)

**No-bridge, and the article supplies the reason itself.** Its abelian example:
"the group of real numbers under addition, and the discrete cocompact subgroup the
integers — the resulting **1-step** nilmanifold is the familiar circle `ℝ/ℤ`."
Our `μ_n` is a finite subgroup of exactly that circle. Everything in this
directory is abelian Fourier: `μ_n` is cyclic, its dual is cyclic, `Weyl.lean`'s
Plancherel is the abelian one. Heisenberg, bracket polynomials, higher
central-series steps all need a **non-abelian** `N`, and there is nothing
non-abelian anywhere in this object.

**The genuine connection, and why it fails.** Nilmanifolds enter arithmetic
combinatorics through higher-order Fourier analysis, whose subject is *polynomial
phases* — and RS codewords **are** polynomial phases, `x ↦ P(x)` with `deg P < k`.
So "how many degree-`<k` phases correlate with a fixed `f`" is formally a
Bessel/inverse question for the Gowers norms. But **higher-order Fourier is a
bounded-degree theory** and our degree is `k = ρn`, growing with the domain.
Inverse theorems degrade with degree and are vacuous at `n/2`. The regime is the
opposite of the one the theory serves.

**And the repository already has the sharp form of this wall**, from the other
track: `notes/V_DERIVATION_AND_ITS_WALL.md` records that Deligne/Katz carries
error `(conductor)/√p`, the object is a sum of `d = (p−1)/n` channels, so
error/main `~ √p/n` — and at `n ≈ √p`, *our regime and only ours*, it is `≈ 1` and
the statement is vacuous; equivalently Weil's `√p` equals `n` and is exactly
trivial. **Higher-order Fourier sits above Weil and inherits that wall a
fortiori.** `G-BOUNDS` already lists Weil and Deligne as absent inputs; this would
be a further input of the same kind, needed where the cheaper one is already dead.
`notes/c1_gowers_wick.md` also already tried a Gowers/Wick attack on the parallel
track — status OPEN, verdict "phases are the obstruction."

**False friend, named.** The article notes the floor function in the Heisenberg
fundamental domain is "a clue to the relevance of nilmanifolds to additive
combinatorics." `Extremal.lean` is full of floors — `q = ⌊S/n⌋`, the defect count
`r = S − qn`, the gain `r(1 − r/n)`. **That is not a bracket polynomial.** It is
integrality of a counting quantity — a fractional part of a *scalar*, not a
generalised polynomial on a nilmanifold orbit. Four such puns have been retracted
here already; this is the fifth candidate and it is refused.

### Homotopy theory: foreign, and definitionally so (`HOMOTOPY.FORGETS.CARDINALITY`)

Our spaces are finite and discrete — `μ_n` is `n` points, `Λ` a finite set of
words — so every classical homotopy invariant is trivial. The standard bridges
from combinatorics (nerve of a cover, order complex, neighbourhood complex)
*construct* a space rather than finding one, so they are a method to justify, not
an identification.

**And the justification fails definitionally.** Homotopy invariants are invariant
under homotopy equivalence, which does not preserve cardinality — and the quantity
the challenge asks us to bound, `|Λ|`, **is** a cardinality. Homotopy theory is
precisely the theory that forgets it.

**The one candidate, computed.** Euler characteristic is the only homotopy
invariant with cardinality flavour, and its combinatorial shadow for the cover
`{A_c}` is inclusion–exclusion, truncated to Bonferroni:

```text
        n ≥ |⋃ A_c| ≥ Σ_c |A_c| − Σ_{pairs} |A_c ∩ A_{c'}| ≥ L(n−e) − C(L,2)(k−1)
```

Measured at `ρ = 1/2` across the whole zone (`δ = 0.30, 0.35, 0.40, 0.45`):
**no value of `L` is excluded at any of them.** The second-order term is negative
and quadratic, so it swamps the first for every `L` past a small constant and the
union lower bound goes negative. Dead — not because the sums are hard to estimate
but because the alternating structure has the wrong sign at the order where our
pairwise bound lives.

**The taxonomy of the three, now on record.** *Degenerate* (Riemannian — we are the
constant-curvature model, comparison collapses to equality). *Degenerate plus
wrong regime* (nilmanifolds — we are the 1-step abelian case, and the higher theory
needs bounded degree). *Foreign* (homotopy — the invariants forget the quantity).

### The J-homomorphism: foreign a fortiori, and five traps (`JHOM.FIVE.FALSE.FRIENDS`)

`J : π_i(SO) → π_i^s` is stable homotopy theory, already ruled **foreign** by
`HOMOTOPY.FORGETS.CARDINALITY` for a definitional reason. Going deeper into the
same subject inherits the verdict, and a literature search found no bridge to
coding theory. The entry exists for the traps, each individually plausible:

| trap | why it is not a bridge |
|---|---|
| **cyclic** — `im J` in `π_{4k−1}^s` is cyclic, `μ_n` is cyclic | coincidence of the word |
| **`ψ^k`** — Adams operations vs the `k`-th power map on `μ_n` | coincidence of notation |
| **2-adic** — Bott's 8-fold 2-primary periodicity vs our `μ_{2^s}` tower | shared *filtration type*, not mechanism |
| **`e`-invariant** lands in `ℚ/ℤ` vs our `⌊S/n⌋`, defect fraction `r/n` | same pun class refused for nilmanifolds one turn earlier |
| **Bernoulli denominators** order `im J`; Bernoulli controls power sums | ours vanish by *character orthogonality* (`Vanishing.lean`), a different mechanism |

**The cheap test that has caught all of them**: name the *mechanism* on each side
and check whether it is the same operation, not whether it is the same symbol.
Cyclic groups arise here from `μ_n ⊆ F^×` and there from Bott periodicity of the
orthogonal group. Different mechanisms, no transfer.

Running total: four puns retracted in this repository, one refused for
nilmanifolds, one refused here — against `crystal`, `MDS`, `Weyl`, `Johnson`,
`duality`, `floor`, `cyclic`, `ψ^k`, `2-adic`.

### Attacking `κ` directly (`KAPPA.TRIPLEFREE.COLLAPSE`)

**`κ` is not attackable as a maximum.** It is exactly `k−1`: take
`P = ∏(X − ζ)` over any `k−1` points of `μ_n` — a nonzero polynomial of degree
`k−1` with `k−1` roots in the domain. Every attempt to lower `κ` itself is dead
on arrival.

**But the bounds use `κ` on all `C(L,2)` pairs at once**, and that is a different
quantity. `TripleFree`: no three list elements agree with `f` at a common point.
Then for fixed `c` the sets `A_c ∩ A_{c'}` are **pairwise disjoint** — their
pairwise intersections are exactly the triple sets — and all sit inside the
domain:

```text
  row_le_n_of_tripleFree      Σ_{c'≠c} |A_c ∩ A_{c'}|  ≤  n
  offdiag_le_of_tripleFree    Σ_{c≠c'} |A_c ∩ A_{c'}|  ≤  L·n
```

against `L(L−1)·κ` in general — a saving that **grows with `L`**.

**And it gives a constant at every radius.** With `Σ_x N² ≤ S + Ln`,
`S² ≤ n·Σ_x N²` and `S ≥ L·μ·n`: `L·μ² ≤ 2`, i.e.

| `δ` | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 |
|---|---|---|---|---|---|
| `L ≤ 2/(1−δ)²` | 4 | 4 | 5 | 6 | 8 |

**at and beyond capacity**, where Johnson has been vacuous since `0.2929`. (Only
the combinatorial collapse is formalized; the closing chain is arithmetic on the
two-sided count and is stated, not proved.)

**Correction (same day).** `tripleFree_iff_covMult_le_two` proves `TripleFree` is
*exactly* `N(x) ≤ 2`. So the hypothesis is a bound on the covering multiplicity,
and the bound it gives is `Occupancy.card_le_of_separated` at `h = 2`, `Z = ∅` —
the **same inequality by a different route**, not a new mechanism. The framing
"the coefficient `κ` collapses" was wrong. What survives is the reading, and the
honest general bound is `L ≤ h/μ`, which at `h = 2` gives `L ≤ 2/(1−δ)` —
*better* than the `2/(1−δ)²` recorded before (`L ≤ 3` at `δ = 0.40`, not 5).

**And neither hypothesis can be removed — both obstructions are proved.**
`Concentration.not_classBounded_spread` exhibits the spread family with `h = L`,
so the covering multiplicity is unbounded and `h ≤ 2` cannot be dropped.
`Depth.thinI_of_agree` proved `d + z ≤ k` sharp, and feeding it back reproduces
the packing bound exactly, so the dimension hypothesis cannot be dropped either.

**K-theory does not help, and is degenerate twice over.** `K₀` of a field is `ℤ`
via dimension — so the K-theory class of the difference space `W` **is** `d`, and
using K-theory to bound `d` is circular. `K₁` of a field is its multiplicative
group, which is exactly where `μ_n` already lives, so `μ_n ⊆ K₁(F)` is
definitional. **The dual code is already exploited**: `Duality.lean` carries
`Λ_max(m,w) = Λ_max(n−m,w)` and `WorstCase.lambdaMax_mul_choose_le_compl` already
runs packing at `n−m`, better by 828 bits at the Johnson edge.

**Both extremes of the triple structure are now controlled.** `spread_triple_ge`
gives the triple-*saturated* witness and it is a line, handled to `δ_min` by
`Occupancy` and `Thin`; this handles the triple-*free* extreme with a constant.
What remains is the **interior** — triples neither empty nor maximal — which is
strictly smaller than the target `G-TERWILLIGER` started with.

### The upper end IS capacity, and part (i) reframes everything

**Verified numerically.** Solving `1 − H_q(δ) = ρ` at `ρ = 1/2`, `q = 2^256`
gives `δ = 0.496094`, against the `0.4961` this directory has recorded as the
first-moment/KKH upper end since `LOWER.JOHNSON.SATURATED` — six decimal places.
The number was never independent of the capacity theorem; **it is** the capacity
theorem at our parameters, and the `H_2(δ)/log₂q = 1/256` correction is exactly
the gap between `0.4961` and the large-alphabet limit `1 − ρ = 0.5`.

**Part (ii) is `FirstMoment.lean`.** The textbook proof is
`E[|C ∩ B(y,pn)|] = Σ_c Pr[X_c = 1] = |C|·Vol/q^n`; `sum_listSize` proves
`Σ_f |Λ(C,δ,f)| = Σ_c ballVol(δ,c)`, the same identity, and
`exists_listSize_gt_of_firstMoment` extracts the bad received word. The negative
half of the capacity theorem is machine-checked here.

**Part (i) reframes the problem.** It gives a `(p, O(1/ε))`-list-decodable code
whenever `R ≤ 1 − H_q(p) − ε`. Our budget is `L ≤ ε*·|F| = 2^128` — enormous —
permitting `ε ≈ 2^{-128}`. So **a random code reaches within `2^{-128}` of
capacity under our budget.**

The whole 98.1% window exists for exactly one reason: **RS on `μ_n` is not
random.** The prize is not asking for a better bound on a hard quantity; it asks
whether one specific structured code behaves like a random one — the
higher-order MDS question that `Ladder`, `Cocycle` and `Thin` all reach
independently. BGM proved *generic* RS achieves capacity; `μ_n` is the opposite of
generic, carrying the `ℤ/n` symmetry `Concentration` shows the adversary using.

### Folding is not interleaving (`FOLDING.NOT.INTERLEAVING`)

**Capacity is already achieved on essentially our domain.** Guruswami–Rudra's
*folded* Reed–Solomon codes list-decode to `1 − R − ε` with polynomial lists,
using evaluation points `1, γ, γ², …` — a multiplicative subgroup, our `μ_n`. So
the barrier here is not a barrier for algebraic codes in general; it is specific
to the code the prize fixes.

**The two operations differ**, and `Proxigap/Code.lean` settles it:

```text
  interleave C m = {u : ι → Fin m → α | ∀ j, the j-th column is in C}
```

— `m` **independent** codewords, one per column, length still `n`. Folding bundles
`m` **consecutive evaluations of one** codeword, dropping length to `n/m` over
alphabet `F^m`. Interleaving keeps the metric; folding **coarsens** it — only
`n/m` blocks, a block wrong if any of its `m` evaluations is — amplifying relative
distance by up to `m`, which is exactly what buys the capacity result.

**And the prize's operation is provably inert**: `Interleave.lean`, following
[GGR11] Thm 2.5 / [ABF26] Lemma 2.10, shows interleaving does not change
list-decodability at all.

So the difficulty is not that capacity is unreachable algebraically. It is that
the prize fixes the *unfolded* code and then offers a parameter `m` that changes
nothing — worth knowing before designing any attack that hopes to use `m`.

**Singleton ties the ends together.** RS is MDS, `d_min = n−k+1`, so
`δ_min → 1−ρ` — which is why capacity is `1−ρ` at large alphabet, the same
identification `CAPACITY.IS.OUR.UPPER.END` made numerically at `0.4961`. It also
places the conditional bounds proved here: `Occupancy.card_le_of_line` and
`Thin.card_le_of_thin` are finite for every `e < d_min`, i.e. **they run to the
Singleton bound**, which for large alphabet is capacity. The conditional results
already reach the end of the window; what is missing is removing their
hypotheses, not extending their range.

### The ghost dictionary (`GHOST.IS.THE.COEFFICIENT`)

* **Shape.** A ghost is a signed pair of equal-size disjoint subsets `A, B ⊆ ℤ/n`,
  `Φ = Σ_A X^i − Σ_B X^i`, band-limited — invisible to a diffractometer reading
  only low frequencies.
* **How it folds on the field.** `Φ` is evaluated on `μ_n`; its **zero set** is
  where the two subsets cancel. The block ghost `1 − X^j` folds onto the subgroup
  `μ_{gcd(j,n)}` exactly.
* **Relation to `δ`.** For codewords `c, c'`, `Φ = c − c'` has
  `|supp Φ| = d(c,c') = n − |Z(Φ)|`. Two codewords in a `δ`-ball are at distance
  `≤ 2δn`, so **the list is a set of codewords whose pairwise differences are
  low-weight ghosts**, with `|Z(Φ)| ≥ n(1−2δ)`.
* **Relation to `κ`.** The coefficient `κ` — the one live target at the lower end
  — is the **maximum zero-set size of a ghost of degree `< k`**. So "improve `κ`"
  and "how far can a low-degree ghost fold onto `μ_n`" are one question, and
  `Concentration.lean` gives the extremal answer for block ghosts.

`G-DICT` proved the two tracks' central objects differ (`Λ_max` is a *strict*
lower bound on `max_f |Λ|`), so no numbers transfer. What transfers is the
**obstruction**, and that is what this dictionary records. Status `DERIV`.

Standard axioms; zero `sorry`; no `native_decide`.

**Two further bridges recorded but not walked** (`LIE.THREE.BRIDGES`): the ST20
ladder is the list-decoding form of *higher-order MDS*, which is generic Schubert
intersection in `Gr(k,n)` — and `μ_n`, being `ℤ/n`-symmetric, sits at a **fixed
locus**, which is where equivariant intersection theory predicts degeneracy, and
which is exactly where KKH's whole-block families live. And the founding example
of the *cyclic sieving phenomenon* is `k`-subsets of `[n]` under `ℤ/n` rotation
with the `q`-binomial as sieving polynomial — closed-form orbit structure for the
packing bound's own index set, under the group `Coset.Smooth.listSize_comp_rotate`
already uses. That is the unwalked integrality lead.

Standard axioms; zero `sorry`; no `native_decide`.

---

## `G-HYGIENE` **[CLOSED]** — five review findings, all fixed 2026-07-28

Found by a third statement-level review pass and **all fixed the same day**.
Listed in descending severity; each entry records what was done.

**1. A ledger pointer broken by my own dedup.**  `SMOOTH.COSET.TRANSFER`'s
`lean:` field lists `mem_RSCode_comp` under `Proxigap/Domain/Rescale.lean`.  It
moved to `Coset.lean`; `Rescale` only uses it now.  The ledger is the artifact
that maps claims to proofs, and this entry names a file that no longer contains
the theorem.  **Fixed**: `SMOOTH.COSET.TRANSFER` and `LIST.COSET.QUANTIFIER` now name the correct file for each moved lemma.

**2. The duplication had a twin, left in place.**  `Coset.relDist_comp_perm`
(`σ : Equiv.Perm ι`) is the special case `ι' = ι` of
`Rescale.relDist_comp_equiv` (`e : ι ≃ ι'`).  The `RSCode_comp_dilate` /
`mem_RSCode_comp` duplication was deduplicated across exactly these two files
while this one, two declarations away, was missed.  **Fixed**: `relDist_comp_equiv` moved into `Coset.lean`;
`relDist_comp_perm` is a one-line corollary of it — the same treatment the dilation lemma got.

**3. `delsarte_le` documents an improvement instead of containing it.**  Its
docstring states that `hnn : ∀ x, 0 ≤ h x` is strictly stronger than the proof
needs (which is `∀ u, 0 ≤ autocorr h u`), and that this — not the absence of
Krawtchouk machinery — is what confines the module to the ball-indicator test
function.  The hypothesis is still there.  Weakening it is the difference between
a demonstration and a usable tool.  **Fixed**: both `delsarte_le` and `average_le_sum_autocorr` now assume only `∀ u, 0 ≤ autocorr h u`, so signed test functions are admissible with no character theory; what is still missing is a construction of one.

**4. A broken experiment committed as if it worked.**
`experiments/past_johnson_exact.py` timed out (exit 124), produced no data above
the Johnson radius — at `n = 8` the Johnson-to-capacity window is narrower than
one grid step, so `j = 3` is still below Johnson and `j = 4` is capacity — and
cites `FirstMoment.card_weight`, which does not exist (`card_weight_eq`).  The
smallest informative point is `n = 12, j = 5`.  **Fixed**: it now runs to completion on the cases it can finish, says up front why `n = 8` is inconclusive, cites `card_weight_eq` by its real name, and no longer prints `1−√ρ` as the Johnson radius when the bound uses `(k−1)/n` (0.2929 against 0.3876 at `n = 8` — the discrepancy that made the original output look informative).

**5. Two theorem names assert a false principle.**  `global_le_block_of_proportional` and
`global_le_shrunk` state true binomial inequalities but are named for an
interpretation the literature sweep refuted: the Johnson–Schönheim recursions are
exactly those two moves and they *do* improve the counting bound, via
integrality.  The docstrings were scoped; the names were not, and the ledger and
aggregator index by name.  **Fixed**: renamed to `global_le_block_of_proportional` and `global_le_shrunk`, for the inequalities they state.

Findings 1 and 2 are regressions introduced *by* the cleanup round, both of the
form "fixed one instance of a pattern, missed the adjacent one".  The remedy is
mechanical rather than attentional: after any move or rename, grep the ledger;
after deduplicating a lemma, read its neighbours in both files.

---

## `G-QUANT` **[CLOSED]** — the `∀ f` in the grand list challenge is a `∀ f mod C`

**The gap.** `ListBoundHoldsFor` quantifies over every received word. At the
prize parameters that is `|F|^{nm}` words — a quantifier nothing *in this
directory* could induct on, search, or reduce, and `G-DICT` already refuted the
obvious guess that a single structured `f` (a locator word) attains the maximum
(measured 4 vs 7 at `n = 16`).

**Correction (2026-07-28, literature sweep).** The reduction below is
**textbook**, not new: it is the coset weight distribution (Huffman–Pless §7.5;
MacWilliams–Sloane Ch. 1 §4), `listSize_smul` is Huffman–Pless Lemma 7.5.1(i)
verbatim, and the information-set transversal is Huffman–Pless Theorem 2.4.3.
What is new is only that [ABF26] never invokes it, and the machine-checked `iff`
against the paper's own predicate. One live lead the sweep surfaced: `Aut(RS)` on
a smooth domain is much larger than the rotation subgroup used here (Dür 1987),
so the factor `n` is a floor, not a ceiling.

**Closed 2026-07-27** by `Proxigap/Domain/Coset.lean`:

```text
  listSize_add_right            |Λ(C,δ,f+c₀)| = |Λ(C,δ,f)| for c₀ ∈ C
  listSize_smul                 and under scaling by a ≠ 0
  listSize_comp_perm            and under any permutation stabilising C
  Smooth.listSize_comp_rotate   — e.g. every rotation x ↦ g·x of μ_n
  interpWord / interpWord_mem   Lagrange through f|_I IS a codeword when |I| ≤ k
  exists_vanishing_repr         every f ≡ (a word vanishing on I)  mod C
  listBoundHoldsFor_iff_vanishing        the challenge only needs those words
  listBoundHoldsFor_iff_base_vanishing   composed with G-INTERLEAVE's iff
  card_vanishing                there are |F|^{(n−|I|)·m} of them
```

**The mechanism.** `Λ(C, δ, f)` is a set of codewords near `f`; translating both
`f` and the codeword by a fixed `c₀ ∈ C` is a distance-preserving bijection of
the code. So the list size is a function of the **coset** `f + C`, i.e. of the
syndrome of `f` — a fact the challenge statement never uses. An information set
gives an explicit transversal of those cosets: for `RS[F,L,k]` and any `I ⊆ L`
with `|I| ≤ k`, Lagrange interpolation through `f|_I` has degree `< |I| ≤ k`, so
it *is* a codeword, and subtracting it kills `f` on `I`.

**What it buys.** Composed with `G-INTERLEAVE`'s `listBoundHoldsFor_iff_base`
(valid in the same regime `|F| < 2^256`), the grand list-decoding challenge

```text
        ∀ f : L → F^m,   |Λ(RS_k^{≡m}, δ, f)| ≤ ε*·|F|
```

is **equivalent** to

```text
        ∀ f₀ : L → F  vanishing on a fixed k-subset,  |Λ(RS_k, δ, f₀)| ≤ ε*·|F| ,
```

`|F|^{n−k}` words instead of `|F|^{nm}` — at `n = 128, ρ = 1/2` that is `|F|^{64}`
rather than `|F|^{128m}`. Still astronomical, but the statement is now about a
single coset representative, which is the form Johnson, Guruswami–Sudan and KKH's
own families all take. `G-DICT`'s refutation is no obstacle: we never needed a
single worst `f`, only a small transversal, and linear algebra supplies one.

**What it does not buy.** It is a reduction of the quantifier, not of the
radius: it says nothing about `δ*_C` on its own. The remaining `|F|^{n−k}` is
still out of reach of any search, and the third symmetry (rotation) only divides
by `n`. The open problem `G-WORSTCASE` — a `poly(n)` bound on `max_f |Λ|` above
Johnson — is untouched.

Standard axioms; zero `sorry`; no `native_decide`.

---

## `G-DICT` **[S]** — ~~the list-decoding dictionary is asserted, not proved~~ **RESOLVED, AND THE CORPUS'S CLAIM IS FALSE**

**The gap.** Everything in this directory is about

```text
    Λ_max(m, w) = max_z #{ M ⊆ μ_n : |M| = m, E_w(M) = z } ,
```

and the 680 grand challenge is about `|Λ(C, δ, f)|`, the number of codewords
within distance `δ` of a received word. `objects.md` line 18 calls `Λ_max` a
"reparameterization of the list face **[exact]**"; `notes/core_object.md`
attributes the identification to "the interpolation/Prony bijection". **No
proof of that bijection exists in the corpus, and none exists here.**

**What is proved.** `Locator.lean` establishes the step the corpus's
`notes/THE_MECHANISM.md` actually argues:

```text
    E_w(M) = E_w(M')   ⟺   deg(σ_M − σ_{M'}) < k ,        k = m − w ,
```

so a syndrome fibre is exactly a coset of `RS_k` inside the monic degree-`m`
polynomials, intersected with the completely-split-over-`μ_n` locus. This is a
real Reed–Solomon statement, and it makes the "linear family meets the
totally-split locus" picture precise.

**What is not proved.** The step from that to a list of codewords near a
*received word*. These are different combinatorial objects: the fibre is about
**splitting of locators**, the list is about **agreement of values**. The
natural route is coset weight distribution — `|Λ(C,δ,f)|` counts low-weight
vectors in the coset `f + C`, and for a `0/1` vector supported on `M` the RS
syndrome is exactly `(p_j(M))_j` — but that route delivers the *`0/1`-support
sub-count* of the coset weight distribution, not the full list size, and the
gap between them is not addressed anywhere.

**Why it matters.** This is the single load-bearing seam of the programme. If
it is exact, everything here is about the prize. If it is exact only up to a
factor, every constant in the corpus moves. If it is not exact, `Λ_max` is a
well-studied proxy and the corpus should say so. It is the highest-value thing
to settle and it is cheap to settle *negatively* (one counterexample).

**Resolved 2026-07-27**, in both directions, and the answer is not the one
`objects.md` assumes.

**Direction 1 — proved.** `Proxigap/Domain/Dictionary.lean`. Take as received
word `f = −σ_{M₀}|_{μ_n}`, minus the locator of any `m`-subset `M₀`. Then the
`m`-subsets of `μ_n` in the fibre over `E_w(M₀)` are **exactly** the agreement
sets of `f` with the codewords of `RS[F, μ_n, k]`
(`mem_fibre_iff_agreement`), and the fibre injects into the 680 list
(`card_fibre_le_listSize`, stated against `Proxigap.listSize` and
`Proxigap.RSCode` — the repo's own definitions, not a re-encoding). So

```text
        Λ_max(m, m−k)  ≤  max_f |Λ(RS_k, δ, f)| ,      δ = (n−m)/n .
```

**Direction 2 — REFUTED.** The inequality is *strict*, already at `n = 16`
(`experiments/dictionary_lambda_max_vs_list.py`):

```text
    p = 97, n = 16, k = 2, w = 2, m = 4
        Λ_max                      = 4
        max over ALL locator words = 4      ← Direction 1, confirmed numerically
        one explicit received word = 7      ← strictly more
```

with the witness word printed in the script and its seven codewords listed.
**Those seven agreement sets carry seven distinct `E_w` syndromes**, so no
fibre contains them. The mechanism: for a locator word the prefix is monic of
degree exactly `m`, the cofactor in `f + R = σ_M·Q` is `Q = 1`, and the
agreement set determines the syndrome; for a general word `Q` varies and the
condition becomes `w` **`f`-dependent** linear functionals of the locator
coefficients. `Λ_max` is the case where those functionals are "the top `w`".

### What this changes

* **Lower bounds on `Λ_max` transfer.** `CAP.FALSE`
  (`Condensate.lambdaMax_exp_lower`) and the capacity deficit
  (`Energy.choose_le_lambdaMax_mul`) really are statements about the grand
  challenge. The corpus's *negative* results are strengthened by this.
* **Upper bounds on `Λ_max` do not.** `IT.INJECTIVITY`, block elimination, and
  the `B = 4` milestone measurement `Λ_max = Λ₀^gen` bound `Λ_max`, and
  `Λ_max` is not the challenge quantity. **`JOHNSON.MILESTONE` as stated —
  "prove `Λ_max ≤ poly(n)` at one `γ` below `√ρ − ρ`" — is not the grand
  challenge**, it is a weaker statement. It remains a hard and meaningful
  target; it is not the prize.
* `objects.md` line 18 (`reparameterization of the list face **[exact]**`) and
  `notes/core_object.md`'s "interpolation/Prony bijection" should be corrected
  to *one-directional*.

The gap that replaces it is `G-WORSTCASE` below.

---

## `G-WORSTCASE` **[S]** — ~~the worst-case list size has no formalized handle~~ **HANDLE ADDED; the target is unchanged**

`G-DICT` leaves the actual challenge quantity, `max_f |Λ(RS_k, δ, f)|`,
untouched: nothing in this directory bounds it above, and the natural
combinatorial handle (`Λ_max`) is now known to be too small.

What the refutation also gives is the *right shape* of the general problem, and
it is not much worse than the special case: for a received word with
interpolant `F`, the agreement sets are the `m`-subsets `M` on which `w`
explicit `F`-dependent linear functionals of the locator coefficients vanish.
`Λ_max` is the sub-family where those functionals are the top `w`
coefficients. So the honest target is

> `max` over `w`-codimensional linear conditions on locators of degree-`m`
> divisors of `X^n − 1`, of the number of solutions —

which is the same *type* of problem this directory already handles, over a
larger family of conditions. None of it is formalized, and the measurements in
the corpus (`experiments/milestone_B4_lambda_max.py` and everything descended
from it) sweep only the `E_w` sub-family.

**First handle, 2026-07-27.** `Proxigap/Domain/WorstCase.lean`:

```text
        |Λ(RS[F,μ_n,k], δ, f)| · C(m,k)  ≤  C(n,k) ,     δ = (n−m)/n
```

**for every received word `f`** (`listSize_mul_choose_le`) — no characteristic
hypothesis, no primality, and *no restriction to radii below Johnson*. The
only input is that two distinct degree-`<k` polynomials agree on `< k` points,
so the `k`-subsets inside distinct agreement sets are disjoint families.
Chained with `Dictionary.card_fibre_le_listSize` this brackets the challenge
(`lambdaMax_mul_choose_le`):

```text
        Λ_max(m, m−k)   ≤   max_f |Λ(RS_k, δ, f)|   ≤   C(n,k)/C(m,k) .
```

**What it is not.** It is a *packing* bound — classical (constant-weight /
Fisher-type), not new mathematics — and it uses only the metric structure,
which `JOHNSON.THREE.CONSTRAINTS` says is capped at `√ρ − ρ`. It is therefore
exponential, `≈ 2^{n(H(ρ) − μH(ρ/μ))}` with `μ = m/n`: at `ρ = 1/2, μ = 21/32`
the exponent is `0.48n`. It happens to read `29538 < 32^3` at `n = 32`, which
is a coincidence of small `n` and should not be quoted as a poly bound.

Measured slack: at `p=97, n=16, k=2, m=4` the bound is `20`, the true worst
case is `7`, and `Λ_max` is `4`.

So the gap is downgraded, not closed: there is now something to improve rather
than nothing, and it is on the right object. **A `poly(n)` bound on
`max_f |Λ|` above Johnson remains completely open**, and by
`JOHNSON.THREE.CONSTRAINTS` no metric argument can supply one.

### The ceiling side, 2026-07-27: [ABF26] Lemma C.5 formalized in general

`Proxigap/Domain/Tower.lean`. `Cartography.lean` had Corollary C.7 as four
`native_decide` instances over 𝔽₁₉₃; this is the general theorem, with no
`native_decide` anywhere in the chain:

```text
  headCodeword_mem          deg(P − σ_S) ≤ e, e·m < k ⟹ P(x^m) − σ_S(x^m) ∈ C
  card_le_listSize_head     Lemma C.5: |Λ(C, (n−mr)/n, P(x^m))| ≥ |𝓕|
  choose_le_listSize_kkh    Corollary C.6 (q = 0, 𝓕 = all r-subsets, list C(s,r))
  not_listBoundHoldsFor_head / isDeltaStarGrid_lt_head    the per-code ceiling
  Smooth.filter_pow_eq_block  the fibres of x ↦ x^m on μ_n ARE the blocks
  isDeltaStarGrid_lt_kkh_smooth   the ceiling for RS[F, μ_n, k]
```

The `(G,r,q)`-useful condition of Definition C.3 is stated where it bites — as
`deg(P − σ_S) ≤ e` — rather than as `q` common elementary symmetric functions,
which is the same content and avoids Newton/Vieta bookkeeping entirely. The two
moving parts separate cleanly: `e` decides whether `u_S` is a codeword, `r`
decides the radius.

**And the discharged instance gains nothing at the prize rates.** Measured
(`experiments/kkh_ceiling_gain.py`), not guessed. The gain over
`PerCode.isDeltaStarGrid_lt_capacity` is `m·r − k` grid steps; with `q = 0` the
constraint `(r−1)·m < k` caps `r` at `⌈k/m⌉`; and at a prize rate with `n = 2^v`
both `k = ρn` and `m` are powers of two, so `m ∣ k`, `r = k/m`, and

```text
        m·r − k  =  0 .
```

So **Corollary C.6 is exactly as strong as the Singleton bound on the prize's own
parameters** — a fact the paper does not state and which is easy to miss, since
C.6 looks like a strict improvement.

**And it is specific to the prize rates, for a reason visible in [ABF26]'s own
proof.** Theorem 3.15 (their restatement of [KKH26]'s list bound) *uses* C.6
productively: it takes `m := 2^{⌊s/C − log₂ s⌋}`, `r := ⌈k/m⌉`, and gets radius
loss `(rm − k + 1)/n ≤ 1/s + 1/n = O(1/log n)`. The gain there is `rm − k`, which
is nonzero precisely because `m ∤ k` at a general rate. The prize's rates are the
degenerate case: `ρ = 2^{−i}` with `n = 2^v` makes `k = ρn` a power of two, so
every 2-power `m ≤ k` divides it and the gain collapses to `0`. It is
power-of-two arithmetic, not a weakness of C.6.

**The gain lives entirely in `q = 1`, and in its odd branch.** With `e = r−2`,
`r = k/m + 1` becomes usable and the gain is exactly `m`. At `ρ = 1/2` that `r`
is `s/2 + 1`, which is **odd**, so it is C.7's odd family (`{α₀}` plus `t`
antipodal pairs, common sum `α₀`, head `X^r − α₀X^{r−1}`) — *not* the even
family, which this module gets for free by reindexing `(m,s,r) ↦ (2m, s/2, r/2)`
and which lands back on `m·r = k`. Measured optimum, independent of `n` and `ρ`:

```text
   |F| = 2^256, ε* = 2^{−128}  ⟹  s ≈ 512,  gain = m = n/512,
                                   δ*_C  <  (1 − ρ) − 1/512 .
```

At `ρ = 1/2` that is `δ*_C < 0.498`, inside the window `(0.293, 0.5)`.

**The odd family is discharged** (`Tower.lean` §9, same day). Everything is
indexed by exponents, which removes the need to choose coset representatives:
on `μ_n` the antipodal partner of `g^{jm}` is `g^{(j+B/2)m}`, because
`g^{n/2} = −1` (`Smooth.g_pow_half`) and `(B/2)·m = n/2`. Taking `α₀ = 1`,

```text
  Smooth.locator_antiSet        σ_S = (X − 1)·∏_{j∈T}(X² − (g^{jm})²)
  Smooth.prod_eq_locator_comp   that product IS σ_Γ(X²),  Γ = {(g^{jm})²}
  Smooth.natDegree_head_sub_locator
        deg( (X^{2t+1} − X^{2t}) − σ_S ) ≤ 2t − 1 = r − 2
  Smooth.card_antiFamily        |𝓕| = C(B/2 − 1, t)
  isDeltaStarGrid_lt_antipodal        j < n − m(2t+1)
  isDeltaStarGrid_lt_antipodal_of_eq  k = 2tm  ⟹  j < n − k − m
```

The degree bound is the whole content and it factors: `σ_S − head` is
`(X−1)·(X^t − σ_Γ)(X²)`, whose degree is `≤ 1 + 2(t−1) = 2t−1` because the
monic difference `X^t − σ_Γ` drops one degree *before* the substitution `Y = X²`
doubles it. That is the same "cancel before composing" move as in Lemma C.5
itself, applied one level down.

**So the ceiling now moves.** `isDeltaStarGrid_lt_antipodal_of_eq` is the clean
form: whenever `k = 2tm` — which every prize rate is, by choosing `m` — the
answer sits `m` grid steps below `PerCode.isDeltaStarGrid_lt_capacity`:

```text
        j  <  n − k − m .
```

The only real constraint is that the list beat the budget,
`C(n/(2m) − 1, t) > ε*·|F|`, which at `ε* = 2^{−128}` and `|F| < 2^256` forces
`n/(2m) ≳ 136`. Best choice `n/(2m) = 256`, i.e. `m = n/512`:

```text
        δ*_C  <  (1 − ρ) − 1/512 ,      independently of n and of ρ.
```

At `ρ = 1/2`: `δ*_C < 0.498`, **strictly inside the Johnson–capacity window
`(0.293, 0.5)`** — which is what this gap asks for on the ceiling side. No
analytic input anywhere in the chain: the family is explicit, the count is a
binomial coefficient, and there is no `native_decide`.

### The stronger family: cosets of `μ_c` (`Tower.lean` §10), and the optimum

The antipodal family is the `c = 2` case of a general construction. Pairing `α`
with `−α` makes `σ_S` a polynomial in `Y²`; grouping the domain into **cosets of
`μ_c`** makes it a polynomial in `Y^c`. A full block `g^j·μ_c` has locator
`X^c − (g^j)^c` (`Smooth.locator_block`, via mathlib's `X_pow_sub_C_eq_prod`), so
`t` blocks contribute `σ_Γ(X^c)`, and a fixed **tail** of `c−1` points — here
`μ_c ∖ {1}` — lifts `r` to `tc + c − 1` without changing `e`:

```text
        r = tc + (c−1) ,    e = tc − 1 ,    q = r − e − 1 = c − 1 .
```

```text
  Smooth.locator_block          σ(g^j·μ_c) = X^c − (g^j)^c
  Smooth.locator_cosetSet       σ_S = σ_tail · σ_Γ(X^c)
  Smooth.natDegree_coset_head_sub   deg(σ_tail·X^{tc} − σ_S) ≤ tc − 1
  Smooth.card_cosetFamily       |𝓕| = C(n/c − 1, t)
  isDeltaStarGrid_lt_coset_of_eq    k = t·c  ⟹  j < n − k − (c−1)
```

**This is exactly twice as strong, and it is the optimum of the family type.**
Writing the two knobs together, the gain is `q·m` grid steps and the list is
`C(u − 1, u/2)` with `u = n/(mc)` the number of free blocks. Beating
`ε*·|F| = 2^128` needs `u ≥ 256` (`C(127,64) ≈ 2^123` is just short), so
`mc = n/256` and

```text
        gain = (c−1)·m = mc − m = n/256 − m ,     maximised at  m = 1 .
```

So the antipodal family (`q = 1`, all the leverage in `m`) gives `n/512`, the
coset family at `m = 1` (`q = c−1`, all the leverage in `q`) gives `n/256 − 1`,
and nothing in between does better. Measured
(`experiments/kkh_ceiling_gain.py`): best `c = n/256`, `u = 256`, list `≈ 2^251`,

```text
        δ*_C  <  (1 − ρ) − 1/256 + 1/n ,     independently of n and of ρ.
```

At `ρ = 1/2`: `δ*_C < 0.4961`.

### Calibration against [KKH26] itself (2026-07-27)

[KKH26] is Krachun–Kazanin–Haböck, *Failure of proximity gaps close to
capacity*, ePrint 2026/782 — **which I could not read** (Cloudflare). Its
abstract, and Kambiré's write-up of the same sketch (arXiv 2604.09724, read in
full), pin down the regime, and the comparison matters:

* **Their target is the proximity-gaps *conjecture*, not the prize.** They
  refute `ε_ca ≤ poly(n)/|F|` by exhibiting `n^C` bad challenges at
  `δ = (1−ρ) − Θ(1/log n)`. `n^C` beats `poly(n)` — it does not come close to a
  *constant* `ε* = 2^{−128}`.
* **Their bottleneck is number-theoretic and additive.** The bad challenges are
  subset **sums** `Σ_{α∈S} α`, and the construction needs them *distinct* in
  `F_p`; Kambiré supplies that with a quantitative Linnik theorem producing
  `p ≡ 1 (mod n)` with `p ≤ n^A`. [ABF26]'s restatement of the distinctness
  input (Lemma C.2) needs `q > s^{s/2}`.
* **And the scaling runs against them.** With `|F| ≥ s^{s/2} = 2^{(s/2)log₂ s}`
  and about `2^s` sums, the bad *fraction* is `≈ 2^{s − (s/2)log₂ s} → 0`. That
  is why [ABF26] say the stronger versions "do not apply to the Reed–Solomon
  codes in Section 6.4", and it is the structural reason `G-MCA` has **no**
  ceiling in the prize regime.

**The list side has no such obstruction, which is why the ceiling moved here.**
Distinct subsets give distinct locators give distinct codewords — no
distinctness-of-sums, no field condition — so the count is `|𝓕|` outright.

**So the honest reading of the `1/256`.** It is a factor two over [ABF26]'s
Corollary C.7 read at prize parameters, and the useful part is the
*re-accounting*: KKH's `Θ(1/log n)` ties the gap to `n` because their field is
`poly(n)` and grows with it, while the prize fixes the budget at `ε*·|F| ≥ 2^128`,
so the gap ties to `1/log₂(budget)` instead. Same phenomenon, different
denominator. Whether the coset family or better appears in [KKH26] itself is
**unverified** — the paper is unread, and its objective differs enough that a
constant-factor comparison would not be meaningful anyway.

**What this does not do.** It moves the ceiling by `Θ(1/256)`, a constant fixed
by `ε*` and `|F|`, not by `n` — the `Θ(1/log(list))` shape of [ABF26] Table 1,
with the log pinned at the budget `128`. The window `(1−√ρ, 1−ρ)` has width
`≈ 0.207` at `ρ = 1/2`, so `1/256` closes about **2%** of it. Going further needs
a family with `q` large *relative to* `log₂|𝓕|`, and for every construction here
`q ≈ log₂|𝓕| · (c−1)/(c·u) ≈ 1/u`: the two are locked together. The remaining
`G-WORSTCASE` content — a `poly(n)` upper bound on `max_f |Λ|` above Johnson —
is untouched.

---

## `G-SANDWICH` **[L, was M]** — ~~only the lower half of the seed sandwich is proved~~ **CLOSED — and the reduction needs two hypotheses the prose omits**

`MILE.SEED.SANDWICH` claims `Λ₀^gen ≤ Λ_max ≤ 2^B · Ψ`. Only
`Λ₀ ≤ Λ_max` was formalized (`Condensate.choose_le_lambdaMax`). The upper half
was recorded as needing "uniqueness of the seed decomposition … believed
routine".

**Closed 2026-07-27** by `Proxigap/Domain/Sandwich.lean`. Uniqueness turned out
not to be a lemma at all: `J(M) = {j < B : block j ⊆ M}` and
`S(M) = M ∖ ⋃_{j∈J(M)} block j` are *functions of `M`*, and
`M = ⋃_{j∈J(M)} block j ⊔ S(M)` recovers `M`, so `M ↦ (J(M), S(M))` is
injective on the nose. With `Vanishing.Ew_blockUnion` (`E_w(S(M)) = E_w(M)` for
`w < d`) and `seed_blockFree`:

```text
  card_fibre_le_sum       #fibre(m,w,z) ≤ Σ_{J ⊆ range B, |J|d ≤ m} Ψ(d, m−|J|d, w)
  lambdaMax_le_seedMaxOn  Λ_max(m,w) ≤ 2^B · Ψ(d,w; · ≡ m mod d)
  lambdaMax_le_seedMax    Λ_max(m,w) ≤ 2^B · Ψ_max(d,w)
  polyLambdaMax_of_polySeedMax   PolySeedMax → PolyLambdaMax
```

**Two hypotheses the prose statement hides, both load-bearing.**

*(1) `Ψ` ranges over a residue class of seed sizes, not one size.* The sum runs
over every `J` with `|J|·d ≤ m`, so seeds of every size `m − t·d` occur; they
are all `≡ m (mod d)` (`sub_mod_eq`), and nothing narrower is true. The corpus
writes `Ψ = max_z #{block-free S : syn(S)=z, |S| = m mod d₀}`. Read as
`|S| ≡ m (mod d₀)` that is exactly `seedMaxOn` and the claim is **correct**;
read literally as the single size `m mod d₀` it is not what the sum ranges over
and does not follow. `Targets.PolySeedMultiplicity` took the literal reading
and therefore does **not** imply `PolyLambdaMax`; the new `PolySeedMax` does.
The single-size bound is not refuted — `experiments/seed_sandwich_slack.py`
finds no violation at `n = 16` — it simply is not what the argument gives. The
literal-reading definition stays in `Targets.lean`, now documented as the wrong
one; that is a residual gap in *that* `Prop`, not in the sandwich.

*(1a) The corpus's exact formula checks out.* `MILE.SEED.SANDWICH` also states
`Λ_max(m) = max_z Σ_{block-free S, syn(S)=z} C(B − t(S), (m−|S|)/d₀)` with
`t(S)` the number of blocks `S` meets. The same script verifies it as an
**equality at every `m` and every prime tested** (`n = 16`, `w ∈ {2,4}`,
`p ∈ {97,113,193}`). It is not formalized — the `C(B − t(S), ·)` bookkeeping
needs the "addable blocks are those `S` misses" argument — but it is the sharp
statement, and the `2^B · Ψ` form is what you get by discarding it.

*(2) `2^B` is a constant only if `B` is.* `polyLambdaMax_of_polySeedMax`
carries `∀ v, blockCount = B` for a single `B`. At fixed `d` and growing `n`,
`B = n/d → ∞` and `2^B` is not `poly(n)` — which is precisely the regime
`Condensate.lambdaMax_exp_lower` shows `Λ_max` genuinely *is* exponential in.
The sandwich and `CAP.FALSE` are consistent **because of** this hypothesis, and
the corpus's `B = 4` framing is the only one in which the reduction reduces.

**Measured slack** (`experiments/seed_sandwich_slack.py`, exhaustive over all
`2^16` subsets). At `n = 16, w = 2, d₀ = 4, B = 4`:

| p | `Ψ_max` | peak `Λ_max` (at `m=8`) | sharp bound | crude `2^B·Ψ_max` |
|---|---|---|---|---|
| 97 | 5 | 8 | 23 (×2.9) | 80 (×10.0) |
| 113 | 5 | 7 | 19 (×2.7) | 80 (×11.4) |
| 193 | 4 | 6 | 18 (×3.0) | 64 (×10.7) |

So the **sharp** form is a real bound — within a factor 3 at the peak — while
the crude `2^B·Ψ` form, which is the one the target statement uses, loses an
order of magnitude already at `B = 4`.

**And the reduction strips less than advertised.** At the peak the condensate
is `C(4,2) = 6` and `Λ_max` is `8`, but `Ψ(8) = 5`: passing to block-free sets
divides by ≈ 1.6, not by ≈ 6. The blocks are not a separable bulk of the fibre
at these parameters — the gas is already comparable. Whether that survives to
large `n` is unmeasured, but "reduce to the block-free problem" buys a small
constant here, not a structural simplification. Severity drops to [L]: what
remains is scope (one `Prop` in `Targets.lean` unreduced, and no asymptotic
reading of the slack), not a missing proof.

---

## `G-AVERAGING` **[CLOSED]** — ~~general-`t` block elimination is conditional~~ **PROVED, WITH ITS CEILING**

`card_fibre_le_of_selector` proved `Λ_max ≤ C(B,t)·2^{(B−t)d}` **given** a rule
picking, for each `M`, a set of `t` blocks meeting `M` in `≤ w` points.
`exists_light_block` discharged that for `t = 1` only, so `MILE.TBLOCK` was an
implication.

**Closed 2026-07-27** by `Proxigap/Domain/Averaging.lean`. The missing step was
exactly the one recorded — *among `B` numbers summing to `m`, some `t` of them
sum to `≤ tm/B`* — and it is the double count, division-free:

```text
  sum_sum_powersetCard      Σ_{T ∈ powersetCard (t+1) s} Σ_{j∈T} f j
                              = C(|s|−1, t) · Σ_{j∈s} f j
  exists_powersetCard_sum_le  ∃ T, |T| = t ∧ |s|·Σ_{j∈T} f j ≤ t·Σ_{j∈s} f j
  exists_light_blocks         the same, for block occupancies
  lambdaMax_le_tblock         t·m < (w+1)·B ⟹ Λ_max ≤ C(B,t)·2^{(B−t)d}
  lambdaMax_le_tblock_compl   the same via duality, at min(m, n−m)
  tblock_step_le              raising t pays exactly while B−t ≤ (t+1)·2^d
```

Both counting lemmas are about an arbitrary `Finset` with an arbitrary
`ℕ`-valued weight; neither knows what a block is.

### The ceiling, also proved

**`tblock_le_one_of_balanced`.** If `2m ≥ n` then `t·m < (w+1)·B ≤ d·B = n`
forces `t ≤ 1`. At half agreement or above — the extremal point under
`Duality.lambdaMax_compl`, and where the milestone lives — the `t`-family *is*
`IT.INJECTIVITY`. **General `t` adds nothing exactly where strength was
wanted.** Measured: at `m = n/2` the best admissible `t` is `1` or `0` at every
`n` and `w` tested, and the `t`-block column equals the `IT.INJECTIVITY` column
to the digit.

**`two_pow_le_tblock`.** For any `m > w` and any admissible `t`,
`C(B,t)·2^{(B−t)d} ≥ 2^{d₀(w)}` — one block always survives elimination
(`tblock_lt_blockCount`) and contributes its full `2^d`. Since `d₀(w) > w`, no
`t` proves better than `2^w` above the injectivity threshold. `poly(n)` would
need `w = O(log n)`; the open window has `w = 2γn`.

### Where the route *is* real — the corpus's gains are not refuted

When `w` is comparable to `n/B` (the `B = 4` framing) the bound sits essentially
*on* the `2^{d₀}` floor and beats both standing baselines
(`experiments/tblock_optimal_t.py`, best admissible `t`, duality applied,
`min(m,n−m) > w` enforced so no row is injectivity in disguise):

| n | B | d₀ | w | best `m` | `t` | `t`-block | `C(n,m)` | `IT.INJECTIVITY` |
|---|---|---|---|---|---|---|---|---|
| 4096 | 4 | 1024 | 1023 | 1024 | 3 | `2^1026` | `2^3317` | `2^3074` |
| 4096 | 8 | 512 | 511 | 585 | 7 | `2^515` | `2^2417` | `2^3587` |
| 1024 | 4 | 256 | 255 | 256 | 3 | `2^258` | `2^826` | `2^770` |

`t = 3 > 1` is genuinely used and the gain is genuinely there. The floor theorem
explains why the value is `2^{d₀}`-shaped, and says that is as good as it gets.

At fixed milestone-shaped agreement `m = n/2` the picture inverts: `t` collapses
to `≤ 1`, and for small `w` the bound is worse than `Λ_max ≤ C(n,m)`
(`lambdaMax_le_choose`) — e.g. `n = 4096, w = 7`: `2^4096` against `2^4090`.

So `MILE.TBLOCK` is a theorem for every `t`, its measured gains stand, and its
ceiling is `2^{d₀(w)}`. Recorded as closed rather than deleted: the entry read
as an unfinished promising route, and the useful record is "done, and here is
exactly how far it goes".

---

## `G-ASYMPTOTIC` **[L]** — `CAP.FALSE` is proved as an inequality, not a separation

`lambdaMax_exp_lower` proves `4^t < t · Λ_max(t·d, w)` when `B = 2t`. Reading
that as "`Λ_max` is not `poly(n)` near capacity" needs `2^{n/d} > C·n^k`
eventually, which is not formalized. The theorem is exactly as strong as
stated and no stronger; the asymptotic reading is a human step.

---

## `G-MULTISET` **[L]** — `Exc` and `Conj:SA` are about multisets, this is about sets

`Energy.lean` proves the census identity, the moment barrier and the tail
split for the fibres of `E_w` on **`m`-subsets**. The corpus's `Exc`, `T`,
`h_max` and `Conj:SA` live on **3-multisets of `μ_n`** with syndrome
`(e_1, p_2)`. The statements transfer — nothing in the proofs uses
distinctness — but the transfer is not written, so `SA.TAILSPLIT` and
`REFRAME.NOMAX` are formalized *for the subset census*, which is not literally
the object those claims are about.

**The barrier itself is now formalized (2026-07-27), on subsets.**
`Proxigap/Domain/SABarrier.lean` turns `GAP.SA.TO.C1`'s first clause from a
paragraph into a theorem:

```text
  eval_zero_locator         σ_M(0) = (−1)^{|M|}·∏_{x∈M} x
  Smooth.prod_mem_pts       μ_n is a group, so that product lands back in μ_n
  eq_of_Ew_eq_of_prod_eq    equal syndrome + equal product ⟹ equal set  (w = m−1)
  Smooth.lambdaMax_le_card  Λ_max(m, m−1) ≤ n                     FREE
  Smooth.moment_route_redundant   n² ≤ B ⟹ Λ_max(m,m−1)² ≤ B
  Smooth.sa_route_redundant       Λ_max(m,m−1)² ≤ C·n³, no hypothesis
```

The mechanism is one line. At `w = m−1` the syndrome pins every locator
coefficient but the constant one (`Locator.Ew_eq_iff_degree_sub_lt` at `k = 1`),
the constant one *is* the product `∏_{x∈M} x`, and on a multiplicative domain
that product lies back in `μ_n`. So `M ↦ ∏_{x∈M} x` injects each fibre into the
domain, giving `Λ_max(m, m−1) ≤ n` with **no analytic input and no hypothesis on
`p`** beyond Newton invertibility.

Then `sa_route_redundant` is the point: `Conj:SA`'s ℓ² budget `C·n³` fed through
Cauchy–Schwarz yields `Λ_max ≤ √(C·n³)`, and the free bound already yields that
conclusion **with no hypothesis at all**. At `Conj:SA`'s own parameters the ℓ²
route is not a weaker version of the target — it is weaker than what is free.

Two honest notes. The corpus quotes the free bound as `⌊n/3⌋`; what is proved
here is `n`, weaker by a factor 3 and more than enough for the comparison. And
`Λ_max(m, m−1) ≤ n` is a **`k = 1` phenomenon**: at general `k = m − w` the same
injection only reaches `F^{k−1} × μ_n`, vacuous for `k ≥ 2`, while the prize has
`k = ρ·n`. That is `CAP.DICHOTOMY` from the other side — `Conj:SA` sits at the
one place where the target is free — and it is *not* formalized, because it is a
statement about where a bound fails to exist rather than a bound.

---

## `G-CHAR` **[L]** — ~~the characteristic hypothesis is never discharged~~ **CLOSED**

Every upper bound carries `∀ k, 1 ≤ k → k ≤ w → (k : F) ≠ 0`. For the prize
parameters (`p ≈ 2^{200}`, `w ≤ n ≤ 2^{30}`) it is free, but no instance in
`Instances.lean` discharges it, so no *concrete* upper bound is derived
end-to-end. A `Fact (p.Prime)` + `w < p` instance would close this in a few
lines and is worth doing before any headline claim cites a numeric bound.

**Closed 2026-07-27.** `Bridge.charCond_of_charZero` and `Bridge.charCond_zmod`
discharge it in the two cases that occur, and `Instances.F97_bracket` is the
first fully closed numeric statement in the directory:
`6 ≤ Λ_max(16,4) ≤ 4·2^{24}` over `F₉₇`, no hypotheses. The bracket also makes
the slack visible: the condensate lower bound is tight (the measured value at
aligned `B = 4` points is exactly `Λ₀`), and the block-elimination upper bound
is off by ~10⁷ at `n = 32` — **all the slack is in the upper bound**, and it is
exponential by construction, so tightening its constants cannot help.

---

## `G-SMOOTH` **[M]** — ~~`Smooth` is not connected to `IsSmoothDomain`~~ **CLOSED**

`Proxigap.Code.IsSmoothDomain` is 680 Definition 2.12 (a multiplicative coset
of a 2-power subgroup). `Proxigap.Domain.Smooth` is the same object with a
named generator. There is no theorem `Smooth F → IsSmoothDomain F D.pts`, so
the Domain layer and the 680 definitions layer are formally unrelated even
where they agree.

**Closed 2026-07-27.** `Bridge.Smooth.isSmoothDomain`, with
`Instances.F17_isSmoothDomain` / `F97_isSmoothDomain` as concrete witnesses.

---

## `G-FOURIER` **[L]** — the PTE Fourier form is in moment coordinates only

`MILE.PTE.FOURIER` describes `Φ = 1_A − 1_B` as a balanced `{−1,0,1}` codeword
of the cyclic code over `Z/n` with roots `h^0…h^w`. What is proved
(`eq_zero_of_moments_vanish`) is the equivalent *moment* statement over `F`.
The literal cyclic-code picture — `F[X]/(X^n − 1)`, exponent coordinates,
`Φ_{j,j'}(X) = (X^j − X^{j'})(1 + X^B + …)` — is not formalized, so the
"balanced constraint doubles the BCH bound" theorem is about the moment form.
Equivalent, but a reader wanting the coding-theoretic statement will not find
it.

### The Fourier route to the *challenge*, opened 2026-07-28

Separate from the PTE form above, the Fourier picture of the grand list
challenge is the **coset weight enumerator**: `|Λ(C,δ,f)|` counts the words of
weight `≤ δn` in `f + C`, and Poisson summation splits it as

```text
        |Λ(C, δ, f)|  =  V(δ)/|F|^{n−k}   +   (1/|F|^{n−k}) Σ_{w ∈ C^⊥∖0} χ(−⟨w,f⟩)·K_δ(w) .
```

`Proxigap/Domain/FirstMoment.lean` computes the `w = 0` term exactly — no
characters needed, it is double counting — and turns it into a refutation:

```text
  sum_listSize                         Σ_f |Λ(C,δ,f)| = Σ_{c∈C} vol(δ,c)
  card_weight_eq                       W_r = C(n,r)·(|F|−1)^r, exactly
  pow_le_card_RSCode                   |F|^k ≤ |RS|, via an information set
  not_listBoundHoldsFor_of_firstMoment ε|F|·|F|^n < |F|^k·C(n,r)·(|F|−1)^r ⟹ r/n dead
```

Because the average is a lower bound on the maximum, **this refutes radii with
no adversarial construction at all**. Two things it turns out to decide:

* **It subsumes the capacity refutation.** At `t = 0` (writing `r = n−k−t`) the
  condition is `C(n,k) > ε*·|F|` — exactly the failing half of
  `capacity_admissible_iff`, which is proved there from the explicit word
  `x ↦ x^k`. Counting reproduces it and keeps going for `t ≥ 1`.
* **It ties the best construction in the repository, and sometimes beats it.**
  `Tower.isDeltaStarGrid_lt_coset_of_eq` needs a block count `u = n/c` with
  `C(u−1,u/2) > ε*|F|`, i.e. `u ≥ 133` at `|F| = 2^256` — but on a smooth domain
  `u` is a **power of two**, so `u ≥ 256`, which is exactly Tower's quoted
  constant. The first moment has no such quantization. Measured
  (`experiments/first_moment_vs_kkh.py`):

```text
        |F| = 2^192     KKH better          ratio 0.67
        |F| = 2^256     IDENTICAL           ratio 1.00   (every n from 2^9 to 2^20)
        |F| = 2^384     first moment wins   ratio 1.33
        |F| = 2^512     identical           ratio 1.00
```

At `ρ = 1/2`, `|F| = 2^256` the bound reads `δ*_C < 0.496095` at `n = 2^20`, and
refutes nothing at `n = 128` — where capacity genuinely is admissible.

**What stays open** is everything past `w = 0`. The character sum
`Σ_{w ∈ C^⊥∖0} χ(−⟨w,f⟩)K_δ(w)` cannot be averaged away, because `f` is
adversarial and chooses the phases. Bounding it needs either a Delsarte-style
test function or Weil-type cancellation over `μ_n`; `G-BOUNDS` is where the
second would live, and the first is now settled — see below.

### The test-function route, and why it stops where the first moment does

`Proxigap/Domain/Delsarte.lean` runs the LP method **without characters**. The
positivity condition `ĝ ≥ 0` is automatic for an autocorrelation
`g(u) = Σ_x h(x)h(x+u)`, since `ĝ = |ĥ|²`, and for that class Poisson summation
is replaced by two elementary steps on the periodization
`H(x) = Σ_{c∈C} h(x+c)`:

```text
   (Fubini)          Σ_x H(x)·H(x+f)  =  |C| · Σ_{e ∈ C} g(f + e)
   (Cauchy–Schwarz)  Σ_x H(x)·H(x+f)  ≤  Σ_x H(x)²  =  |C| · Σ_{e ∈ C} g(e)
```

giving `max_f |Λ(C,δ,f)| ≤ Σ_{e∈C} g(e)` (`delsarte_le`) — no `AddChar`, no
Krawtchouk polynomials, all finite sums of rationals.

**Correction (2026-07-28, literature sweep).** The "floor" below is the **trivial
direction** — any sound upper bound on `max_f |Λ|` exceeds the max, which exceeds
the average — so it holds for every valid bound and does **not** bound what the LP
route can achieve. The claim that "the LP route's best conceivable outcome" is the
first moment, and that it settles "what the route is worth: nothing beyond
`FirstMoment.lean`", was **wrong**. The real theorem of this type is Samorodnitsky
(JCTA 96(2):261–287, 2001). Separately, `FirstMoment` itself is [ABF26] Lemma 3.7
= [Eli57], with [ABF26] Corollary 3.8 strictly stronger.

**The floor.** Summing the constraint over the ball gives
`(Σ_x h)² = Σ_u g(u) ≥ V(δ)`; Chebyshev gives `Σ_x H² ≥ (Σ_x H)²/|F|^n`. Hence

```text
        Σ_{e ∈ C} g(e)   ≥   |C|·V(δ)/|F|^n   =   the average list size
```

(`average_le_sum_autocorr`). So **no test function of this class can certify
below the average** — exactly where the first moment already refutes, and (at
`|F| = 2^256`) exactly where the KKH coset family refutes. The LP route's best
conceivable outcome is `δ*_C = (1−ρ) − 1/log₂|F|`, matching both. The floor is
forced rather than a defect (the max always exceeds the average), but it settles
what the route is worth: **nothing beyond `FirstMoment.lean`.**

**And in practice, far less.** The only test function available without
Krawtchouk machinery is a scaled ball indicator of radius `r/2`; its `e = 0` term
alone is `V_s/C(2s,s)`. Measured (`experiments/delsarte_ball.py`) at `ρ = 1/2`,
`|F| = 2^256`, at the radius the first moment certifies:

```text
        n        floor        ball bound ≥      overshoot
     1024      2^250.6         2^65343.3        2^65092.6
     2^16      2^244.8       2^4181987.8      2^4181743.0
     2^20      2^199.5      2^66911809.1     2^66911609.5
```

against a budget of `2^128`. The overshoot is of order `|F|^{(n−k)/2}`. Useful
test functions are the Levenshtein/MRRW ones built from Christoffel–Darboux
kernels of Krawtchouk polynomials — and those *do* need the character theory this
module avoids. That, plus Weil cancellation over `μ_n`, is what is left of
`G-FOURIER`.

---

## `G-MEASURED` **[L]** — nothing `MEASURED` became a theorem, and that is not an accident

`CondensateExact` (`Λ_max = Λ₀^gen` throughout the strip) and
`OnlyBlocksBelow` (no non-block PTE pair below the block size) are
**definitions** in `Targets.lean`. The evidence for them is
`experiments/pte_on_mu_n.py` and `experiments/milestone_B4_lambda_max.py` at
`n ∈ {16, 32}` — and `notes/MILESTONE_B4_FIRST_MEASUREMENT.md` states plainly
that the measurement **cannot be extended by brute force** (`n = 64` needs
`C(64,9) ≈ 2.7×10^{10}` at the cheapest strip point).

Recorded here because a formalization directory is exactly the kind of artifact
that gets read as "so this is all proved now". It is not. The open problem is
open, at the same place it was, and this directory has changed nothing about
its difficulty — it has changed what is available to build on and what is
known to be a dead end.

---

## `G-STRIP` **[L]** — `CondensateExact` needs conditions the notes leave implicit

`Λ_max = Λ₀^gen` is reported as holding "throughout the strip" at `n ∈ {16,32}`
with a single `+1` exception. Measured here
(`experiments/aligned_condensate_sweep.py`) at the **aligned** points `d₀ | m`,
which the published sweep does not contain: at `n = 16, w = 2` the excess is
`+2` at `p = 97` and `+3` at `m = 7`, decreasing to `0` for `p ≥ 193`.

So the statement is not unconditional in `p`, and the `Targets.CondensateExact`
`Prop` must carry the strip and large-`p` conditions — which its family
parameterization allows but which no note states. The effect vanishes at
`w = 4` (`n = 32`, aligned `m = 8`, all four primes), so it is a `w = 2`
artifact, but it is a reminder that "measured throughout the strip" is a claim
about a sample, and the sample was not chosen to include the extremal points.

---

## `G-WEYL` **[L]** — ~~the Fourier side of the census is not formalized~~ **CLOSED**

`notes/THE_PTE_NULL_WAS_WRONG.md` `(1)`/`(2)` give the exact orthogonality
identity `R_a = p^{−w} Σ_{ξ} |E_a(ξ)|²`, and `§1.1b` shows `E_a(ξ)` is a
polynomial in the Weyl sums `P(ξ), P(2ξ), …, P(aξ)` — so the PTE excess *is* a
measurement of the large values of `P`, the object `Λ_max`, `R₃` and `Conj:SA`
are all about. **This directory has none of that.** Everything here is
`Finset`-combinatorial over an abstract field; nothing touches additive
characters, `e_p(·)`, or `ℂ`-valued sums.

Consequence: the two halves of the corpus — the combinatorial half formalized
here and the analytic half where every actual bound lives — are not connected
in Lean, and the identity that connects them on paper is the natural bridge.
Building it needs the `p^{−w} Σ_ξ` orthogonality over `ZMod p` characters,
which mathlib supports but which nothing here sets up.

**Closed 2026-07-27** by `Proxigap/Domain/Weyl.lean`. The chain is:

```text
  char_Ew_eq_prod          χ(E_w M) = ∏_{x∈M} ε_χ(x)         additivity ⇒ multiplicativity
  sum_fibreCard_mul_char   Σ_z h_z·χ(z) = E_a(χ)             census = Fourier object
  newton_Ea                a·E_a = Σ (−1)^{i} E_i · P_χ(j)   E_a is a polynomial in Weyl sums
  norm_Ea_newton_le        a‖E_a‖ ≤ Σ ‖E_i‖·‖P_χ(j)‖         the transfer inequality
  census_plancherel        Σ_χ E_a·E_a⁻ = |F|^w · Σ_z h_z²   the note's identity (1)
```

and it composes with `Energy.lambdaMax_pow_le_moment` (`Λ_max² ≤ Σ_z h_z²`) to
give the full statement the corpus always argued informally: **a bound on the
Weyl sums bounds `Λ_max`, losing exactly one square root and nothing else.**

**What remains open is not the bridge but the input.** No Weyl-sum bound is
formalized — not Weil, not Deligne, not the tilted-Halász route. `newton_Ea`
and `norm_Ea_newton_le` are the sockets those plug into; nothing is plugged in.
That is now `G-BOUNDS` below, and it is a different kind of gap: the bridge was
missing infrastructure, this is missing mathematics.

---

## `G-BOUNDS` **[M, was L]** — the moment input is in; Weil and Deligne are not

`Weyl.lean` said exactly what a Weyl-sum bound buys and supplied none. The
corpus's analytic inputs are of two distinct kinds, and lumping them together
is what made this look like one gap:

| input | kind | status |
|---|---|---|
| exact second/fourth moment (Lemma M4, `R_2 = 2n²−n`) | **Newton rigidity** | **formalized** `Moment.lean` |
| Weil `\|T_j(ξ)\| ≤ 2√p` (`SA.WEIL.LEMMAS`) | algebraic geometry | absent |
| Deligne generic saving (`V.FIXED.D`) | algebraic geometry | absent |

**Downgraded 2026-07-27** by `Proxigap/Domain/Moment.lean`. The moment input is
not an estimate at all — the corpus itself calls it "the twist-level
`R_2 = 2n²−n`", i.e. a consequence of `E_w` being injective below the
threshold, which `Elimination.Ew_inj_of_card_le` already had. So it costs
nothing beyond bookkeeping and it is now exact:

```text
  census_norm_sq            Σ_χ ‖E_a(χ)‖² = |F|^w · Σ_z h_z²      Plancherel, in norms
  lambdaMax_sq_mul_le       Λ_max(a,w)²·|F|^w ≤ Σ_χ ‖E_a(χ)‖²      the socket, end to end
  card_large_values_...     N(λ)·λ² ≤ |F|^w · Σ_z h_z²             Chebyshev
  norm_Ea_le                ‖E_a(χ)‖ ≤ C(n,a)                      the trivial bound
  sum_fibreCard_sq_of_le    Σ_z h_z² = C(n,a)          for a ≤ w
  Ea_second_moment_of_le    Σ_χ ‖E_a(χ)‖² = |F|^w·C(n,a)  for a ≤ w
  card_large_values_of_le   N(λ)·λ² ≤ |F|^w·C(n,a)        for a ≤ w   [CZ.LADDER k=2]
```

**And the exact value settles what the second moment can do — negatively.**
Feed `Ea_second_moment_of_le` into `lambdaMax_sq_mul_le` and it returns
`Λ_max(a,w)² ≤ C(n,a)`, i.e. `Λ_max ≤ √C(n,a)`: exponential. The moment is
*sharp* in the range where we can compute it and it still cannot see a
polynomial bound. `T3.MOMENT.BAR` now has a witness rather than a heuristic,
and the case for a bounded-order-moment programme is closed from the inside.

**What remains** is only the genuinely geometric half. Weil and Deligne need
étale cohomology / curve-point counts that mathlib does not have in usable
form; formalizing either is a project on the scale of this whole directory.
`newton_Ea` and `norm_Ea_newton_le` remain the sockets, and remain empty. The
severity drops from [L] to [M] because the gap is no longer "no analytic input
at all" — it is "the input that would beat the trivial bound".

---

## `G-ARKLIB` **[L]** — no connection to ArkLib

[Verified-zkEVM/ArkLib](https://github.com/Verified-zkEVM/ArkLib) formalizes
the protocol side (IOPs, oracle reductions, FRI/STIR soundness) on the same
mathlib base, and consumes list-size bounds of exactly the shape
`Proxigap.Challenges` states. Nothing here imports it, and no compatibility of
the two `ReedSolomon` definitions has been checked. Until that is done, "this
plugs into ArkLib" is an aspiration.

---

# Program-level gaps and tensions (orchestrator, 2026-07-30 — complementing the formal seam register above; on the user's consolidation question)

Status after ~70 rounds: NO KNOWN INTERNAL CONTRADICTION — the audit
arcs (R50–R68) existed to keep it that way, at the price of ~25 applied
corrections. What remains is IOUs, typed:

**Mathematical.** harith (route space = one: exact evaluation; estimate
branch capped at 0.2180 bits, extremizer exhibited). The missing
archimedean datum (type proven, suppliers eliminated three times — it
exists nowhere we have looked, and the looking was proof-grade). The
central TENSION-not-contradiction, stated plainly: the census says
harith-like behavior IS true; R68 proved our instruments cannot see
why. Something true is invisible to every tool in hand — the live edge.
Mod 24 (open above the semion's mod 8). The KMS-at-1/log p bridge.
Formalizer bank: the symplectic-reduction statement (#112).

**Physics-reading.** The token bridge (all claims type-level; R64
audited token support to zero) — the biggest single IOU. A0's evidence
(zero, after R66's withdrawal; one unexecuted test, B6). The Born rule
(named since R48). Fermions/SM: the substrate has none; the Layer-1
dressing interface is unbuilt, and the G7 no-go question is unexplored
— the one place a future CONTRADICTION could enter (if this substrate
provably cannot host emergent fermions, the layer architecture fails).
Time-unit calibration. The Lorentz question (formulated; discriminator
conditional on R62's final form).

**Experimental.** The k = 3 rung (H1′'s whole remaining exposure;
untestable on existing platforms — needs P8 or M1). Unrun registered
tests: overlap-ultrametricity (cheap), B6, the ε-biased census (#62),
clean-prime auditor (#64), generating function (#79). Operational: the
adversarial search (#56) has run for days without verdict — needs a
health check; the laptop census v7 tail unreported.

**Tensions held in resolution (watch-list).** "No fermions" vs the
fermionic world (held by layer assignment; falls to G7 only).
Wall-tight vs harith-true (falls only to exact evaluation or a
counterexample). Deployment-convergence citation strength (cite
per R64's post-audit ranking only). π-placement (RESOLVED — kept as
the template for how the others should eventually read).

**Closed-and-stay-closed** (so nobody reopens): the estimate routes;
the height family; the symplectic frame as a harith route; the ζ₈ arc
as a harith route; p-adic-Hodge transfer; all killed numerology; the
quasicrystal phase; RSB (measured: concentration).
