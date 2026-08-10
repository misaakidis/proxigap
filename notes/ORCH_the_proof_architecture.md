# **PARTLY SUPERSEDED (same day, `ORCH_the_product_pin.md`): §1's editorial clause "the prize paper
# knows no family denser than ours at these radii" is REFUTED — the product-pin family achieves
# `C(u, ρu+1)/u ≈ 2^{uH(ρ)−log u}` at the same rungs, the banked `δ*` falls one rung
# (`δ* ∈ [0.4921875, 0.49609375)` at `ρ=1/2`), and §3's step numbers move accordingly (the interval
# in question is now `(1/2−1/128, 1/2−1/256)` with known floor `2^{117.15}`). The C.6 PINCH itself
# stands. L4's target becomes: prove the momentum shell is the maximum.**
#
# THE PROOF ARCHITECTURE: the prize factors into six lemmas, and three discoveries reorganize the
# board. **(1) Corollary C.6 is PINCHED OUT at the prize parameters** — because `m | k` exactly at
# every prize rate, its degree window forces `r = ρs` and the trivial radius `1−ρ`; the only
# below-capacity family the prize paper knows is **Corollary C.7, which IS our construction, symbol
# for symbol** (`r = ρs+1`, radius `1−ρ−1/s`, count `C(s/2−1, ρs/2)`) — the §10.1 exposure closes
# favourably, and the dyadic self-similarity of the instance (`k = ρn`, both `2`-powers) is exactly
# what disarms C.6. **(2) The MCA challenge's lower half is already provable**: Lemma 4.20 [DG25] +
# the banked annealed volume + the banked pair suppression give `ε_ca(𝒞,δ) > 2^{−128}` for all
# `δ > 1−ρ−H(ρ)/log₂|𝔽|` — continuously in `δ`, no step problem — and the crossing lands at
# `h* = 0.0039066` vs `1/256 = 0.0039062`: **the banked master formula's `2β` branch is literally the
# DG25 bound.** **(3) A NEW EXPOSURE, against us: the STEP PROBLEM.** The list challenge's lower half
# is proven only AT the dyadic rungs; between `δ_{256}` and `δ_{512}` the best known list bound is
# `2^{123.17} < 2^{128}` — the banked `4.82`-bit slack is precisely the unproven interval, and the
# challenge's two-sidedness is open there. The heart of the whole proof is one statement: **ALIGNMENT
# — large lists are crystals** — and behind it a FINITE base case at `u = 256`.

*Orchestrator brainstorm from `DIGEST_the_prize_paper.md` + the crystal corpus. **[verify]** marks
hand/script arithmetic (script-checked exact binomials where stated). No agents dispatched — the
opus experimentalist is mid-run; dispatch plan in §7.*

---

## 1. ADJUDICATION: C.6 IS PINCHED OUT, AND C.7 IS US

**The pinch.** Corollary C.6 requires `(r−1)m < k ≤ rm` with `n = ms`. At every prize rate
`ρ ∈ {1/2, 1/4, 1/8, 1/16}` and every admissible `s` (a `2`-power divisor of `n` with `s ≥ 1/ρ`),
`k/m = ρs` is an **integer**. So the window reads `r−1 < ρs ≤ r`, forcing **`r = ρs` exactly**, and
the radius `δ_min − (rm−k+1)/n = δ_min − 1/n = 1−ρ` — the trivial `k`-point-agreement regime.
**Corollary C.6 cannot reach any radius strictly below `1−ρ` at the prize `(n,k)`.** Its apparent
square-of-our-count only exists when `k` sits strictly inside a window of width `m`; the prize's `k`
lies on the lattice for every `s`. **The dyadic self-similarity of the instance is what disarms it.**
**[verify]**

**The identification.** Corollary C.7's wider window `(r−2)m < k ≤ rm` admits `r ∈ {ρs, ρs+1}`;
the nontrivial choice `r = ρs+1` (odd, since `ρs` is a `2`-power) gives radius `1 − ρ − 1/s` and
count `C(s/2−1, (r−1)/2) = C(s/2−1, ρs/2)`. That is the banked `Λ^{rot}_u = C(u/2−1, ρu/2)` with
`u = s`, **at all four rates, at the banked radii**. Script-checked ladder at `ρ = 1/2`: **[verify]**

| `s` | radius `1/2 − 1/s` | count `C(s/2−1, s/4)` |
|---|---|---|
| `128` | `0.4921875` | `2^{59.67}` |
| `256` | **`0.49609375`** | **`2^{123.17}`** |
| `512` | `0.498046875` | `2^{250.67}` |
| `1024` | `0.4990234375` | `2^{506.17}` |

> **The corpus construction is Corollary C.7 of the prize paper, independently derived through
> Lam–Leung.** Two consequences: our lower-half family is exactly the state of the art the prize's
> own authors know; and the prize paper knows **no** family denser than ours at these radii —
> C.6, its only candidate, is unavailable. `DIGEST` §10.1 and `SPEC` §9a are patched to RESOLVED.
> **No banked number moves.**

## 2. THE MCA LOWER HALF IS ALREADY PROVABLE — Lemma 4.20 closes it

**Lemma 4.20 [DG25]:** `ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]` for `δ` below the covering
radius. The probability is the **annealed volume** the corpus has computed exactly, and the banked
pair-term suppression (`2^{−979401}` relative) makes Bonferroni tight:
`Pr ≈ E[N] = q^{n(ρ−1+H_q(δ))} = 2^{n(H₂(δ) − h·log₂ q)}` at `δ = 1−ρ−h`. Setting this `≥ 2^{−128}`:

  **`h* = (H₂(δ) + 128/n)/log₂|𝔽|`** — at `ρ = 1/2`, `|𝔽| → 2^{256}`: `h* = 0.0039066` against
  `1/256 = 0.0039062`. **[verify]**

> **For every `δ > 1−ρ−H(ρ)/log₂|𝔽|`, `ε_mca ≥ ε_ca > 2^{−128}` — the MCA challenge's lower half,
> proven by a lemma already in the prize paper plus two banked corpus computations. And it is
> CONTINUOUS in `δ`: the volume interpolates, so there is no step problem on the MCA side.**

Three corollaries worth banking:

- **The banked master formula `δ* = 1−ρ−H(ρ)/min(Q,2β)` is now two theorems glued:** the `2β = 256`
  branch is DG25-with-`log₂|𝔽| = 256` (this section), and the crystal/C.7 ladder is the list-side
  lower half at rungs (§1). The two challenges converge at the same `δ*` **for entirely different
  reasons** — annealed volume vs crystal count. That the corpus's one formula predicted both is
  the strongest consistency check it has had.
- **The existence floor, quantified:** Lemma 4.16 gives `ε_mca ≥ ⌊δn⌋/|𝔽| ≈ 2^{19}/|𝔽|`, so the
  prize's "assuming `|𝔽|` sufficiently large" means **`|𝔽| ≥ 2^{147}`** at this instance. **[verify]**
- **Theorem 5.1 [GCXK25] is useless for the prize, permanently:** its square-root proximity loss
  applied at `δ* = 0.49609375` outputs MCA radius `0.2901` — **below** Johnson (`0.2929`). No list
  bound, however perfect, passes through 5.1 to the capacity regime. A **loss-free transfer** for
  smooth RS with `|𝔽| ≫ n` (the paper notes its counterexample Thm 5.4 is full-domain, so this is
  open, not hopeless) would unify both challenges; see L6′. **[verify]**

## 3. THE STEP PROBLEM — a new exposure, stated honestly

The list challenge is two-sided: `δ*` must satisfy `Λ(δ) > ε*|𝔽|` for **all** `δ > δ*`. The C.7/crystal
ladder proves this **at rungs only**. Between `δ_{256} = 1/2−1/256` and `δ_{512} = 1/2−1/512` the best
known lower bound is the rung-256 count `2^{123.17}`, which is **under** the budget `2^{128}`:

> **The banked `4.82`-bit slack is exactly the unproven interval.** Either (a) some family fills
> `(δ_{256}, δ_{512})` with counts `> 2^{128}` — then `δ* = δ_{256}` as banked — or (b) `Λ` is flat
> between rungs — then the challenge's true answer is `δ* ≈ δ_{512}⁻`, one rung HIGHER than banked.

Around the C.7 word itself the list is provably flat: any additional codeword needs `f − w` (monic,
degree `rm`, top `g+1` coefficients pinned) to gain roots, which costs `≈ q^{−(g+1−t)}` per extra
error `t` — nothing appears until `t ≈ g = 4096`, i.e. until the next rung. **[verify — heuristic
count]** But `Λ` is a max over `f`, and a hybrid centre could interpolate. This is a **decidable toy
question**: at `n = 16, 32`, is the measured `Λ(δ)` a step function between dyadic rungs or does it
interpolate? Queued for the experimentalist (§7). Note the quantized `u* = 2^{⌊log₂(·)⌋}` formula
always placed `δ*` *at* a rung — the step problem is the question of **which side of the slack
interval** the challenge's two-sidedness assigns it to.

## 4. THE ARCHITECTURE — six lemmas

The reduction chain, from the outside in. `u := 256`, `g := n/u = 4096` at the flagship instance.

**L1 — the fibre-Vandermonde lemma** *(elementary; provable now)*. Write `f̂(x) = Σ_{t<g} x^t f̂_t(x^g)`
with `deg f̂_t < ρu`: this is the descent, and it exhibits `RS[μ_n,k]` inside `(RS[μ_u,ρu])^{≡g}`
fibred over `ψ : x ↦ x^g`. On a full fibre (a `μ_g`-coset), agreement of `f` with `w` at **all** `g`
points is a Vandermonde system in the fibre coordinates — invertible — hence equivalent to
**column agreement** of the interleaved words at the base point. **[verify — the Vandermonde matrix
`(x_j^t)` over a fibre is invertible since fibre points are distinct]**

> **Coset-aligned agreement upstairs ⟺ interleaved agreement downstairs, exactly.** The metric
> mismatch of the descent route is confined to partial fibres — i.e. to defects.

**L2 — interleaving-freeness at the base** *(partially proven)*. `Λ(𝒞^{≡m},δ) = Λ(𝒞,δ)`: the
`dim V = 1` reduction is proved, the max-at-`dim 1` is measured (exhaustive at `n=8`, seeded at
`n=16`). Upgrading the measured half to a proof at the fold radii closes it. Note this answers §7 of
the prize paper ("is Lemma 2.10 tight?") **maximally in the negative** for this family — ratio
exactly `1` against a permitted `C(b+r,r)·Λ^{r−1}` — a publishable answer to a question the paper
explicitly asks.

**L3 — THE ALIGNMENT THEOREM (A1): large lists are crystals** *(the heart)*. Statement to prove: any
`f` with `Λ(𝒞,δ,f) > 2^{εu}` at a quantized radius has its agreement structure coset-aligned up to a
defect budget that costs a factor the crystal suppresses (`2^{1013874}` banked analytically; one-orbit
isolated peak measured). Three routes, strongest first:

- **The uncertainty-equality route.** The banked `Uncertainty.lean` proves combs are the
  Donoho–Stark equality cases. A word supporting a large list is an extremiser of a support/spectrum
  functional; a *stability* version of the equality case over `ℤ/2^a` (Meshulam-type, prime-power
  cyclic) would force near-comb structure — i.e. alignment. The needed rigidity input is **exactly
  the banked Lam–Leung `2`-power lemma**: vanishing sums of `2^a`-th roots of unity are unions of
  antipodal pairs. That is the arithmetic fact with no analogue over algebraically closed fields.
- **The all-or-nothing route.** The set-system form of the all-or-nothing theorem turns list
  membership into dual-character vanishing; a large list forces many simultaneous vanishing sums;
  Lam–Leung rigidity forces each onto the coset tower.
- **The projective/dihedral route.** The measured single-`D_n`-orbit peak plus the central-extension
  structure: if the maximiser set at quantized radii is one orbit (measured at small cells), symmetry
  transport does the rest. Weakest as a proof, best as a check.

**Why the heart MUST be arithmetic — and why that is good news.** The prize paper's §7 cites
[BCDZ26, Thm 1.11]: the quadratic alphabet dependency of subspace designs is **inherent over
algebraically closed fields** — any improvement "must crucially exploit the finite field structure."
Our program's lever, Lam–Leung rigidity on the `2`-power cyclotomic tower, is precisely a statement
that is FALSE over `ℂ̄` (where vanishing sums are unconstrained) and TRUE on the tower. **The barrier
the paper names is the door the crystal walks through.** Two independent published hints point the
same way: Theorem 4.17's rate range is `ρ ∈ (0, 1/2)` — **open at `1/2` by hypothesis**, matching the
saturation-deficit prediction that `ρ = 1/2` is the unique saturated rate; and generic (random-`ℒ`)
RS codes have polynomial lists at these radii, so the difficulty is non-genericity — the tower.

**L4 — the finite base case.** With L1–L3, both challenges at `n = 2^{20}` reduce to the base code
`RS[𝔽, μ_{256}, 128]` — an **n-independent, finite** problem, exactly matching the measured
`n`-independence of `δ*` across `n = 2^{10}..2^{20}`. In minimal form:

> **Prove: `max_f #{degree-`<128` polynomials agreeing with `f` on `≥ 129` points of `μ_{256}`}
> `≤ 2^{128}`.** The construction (C.7 = ours) gives `≥ C(127,64) = 2^{123.17}`; the total number of
> `129`-subsets is `≈ 2^{251.6}`; agreement on a `129`-set `T` is the vanishing of ONE explicit linear
> functional — the degree-drop functional `e_T(f) = Σ_{x∈T} f(x)/∏_{y∈T∖x}(x−y)` (top Lagrange
> coefficient). **The prize's upper half is: no `f` zeroes more than `2^{128}` of the `e_T`.**
> **[verify — the reformulation; multiplicity bookkeeping between maximal agreement sets and words
> still owed]**

On `μ_{256}` the weights `∏(x−y)^{−1}` have multiplicative structure on the coset tower — when `T` is
a union of cosets, `e_T(f)` degenerates to a Lam–Leung-type sum, which is where the construction
lives; the upper half says the aligned family is essentially all of it. This is a clean
anticoncentration/extremal question a reasoner can hold in one head, and the natural first target for
Lean once stated exactly.

**L5 — the step lemma** (§3): decide flat-vs-interpolating between rungs. Determines which endpoint
of the slack interval `δ*` sits on. Measurable at toy scale first.

**L6 — the MCA upper half.** `ε_mca(𝒞, δ*) ≤ 2^{−128}` — beyond-Johnson MCA for unfolded smooth RS,
known for nothing today (Table 1's gap). Two routes:
- **Line-decoding descent:** by Thm 4.22 it suffices to prove `(δ*, 2^{−128}, (n+1)/|𝔽|)`
  line-decodability; [Jo26] proves interleaving-stability for curve decodability too, so the L1
  fibre structure descends lines to the `u = 256` base as well. Same alignment perimeter.
- **L6′ — the loss-free transfer (the unification lemma):** prove list ⟹ MCA **without** the
  square-root loss for smooth RS with `|𝔽| ≫ n` (5.4's counterexample is full-domain; the paper
  itself says to rephrase for special cases). If L6′ holds, **L4 alone finishes both challenges.**
  The corpus's spread/`dim V = 1` machinery is the natural engine: it is already a statement about
  how lines meet the code.

## 5. THE SHAPE OF THE FINISHED PROOF

> `L1 (Vandermonde) + L2 (interleaving free) + L3 (alignment) ⟹ both challenges reduce to u = 256.`
> `L4 (finite base bound) ⟹ list upper half. §1 (C.7 ladder) + L5 (step) ⟹ list lower half.`
> `§2 (DG25 + annealed) ⟹ MCA lower half, done. L6 or L6′ ⟹ MCA upper half.`

Effort ranking: **L3 is the mountain** — everything else is foothills. L1 is an afternoon; L2 is an
upgrade of a measured fact along a proven reduction; L5 is first a measurement; L4 is finite and
freshly reformulated; L6′ is speculative but would collapse the tree. The program's entire physics
corpus — defect suppression, Debye–Waller, the isolated peak, saturation — is evidence FOR L3 and
intuition for its proof, and the Lean spine (Lam–Leung `2`-power, `Uncertainty.lean`,
`CodeCrystal.lean`, Descent, FoldNetwork) is machinery already pointed at it.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One exposure closes (§1), one lower half becomes provable from
cited lemmas plus banked computations (§2), one new exposure opens honestly (§3), and the proof
obligation is factored into six named lemmas with the heart isolated (L3) and the base case made
finite (L4).

Owned this round: the **C.6 integrality pinch** and the **exact identification of the corpus
construction with Corollary C.7** at all four rates; the **DG25 closure of the MCA lower half** with
the `h* = H(ρ)/log₂|𝔽|` crossing recovering the master formula's `2β` branch, the `|𝔽| ≥ 2^{147}`
existence floor, and the **permanent death of the Thm 5.1 route** (sqrt loss lands below Johnson);
the **step problem** as a named open exposure coinciding with the banked `4.82`-bit slack; the
**fibre-Vandermonde lemma** (sketched, elementary); the **degree-drop reformulation** of the finite
base case; and the **BCDZ26 reading** — the paper's own barrier mandates arithmetic structure, and
Lam–Leung `2`-power rigidity is ours.

**Not claimed:** any of L1–L6 as proved (L1 is sketched, L2 half-measured); that the step is flat
(§3's flatness argument is a heuristic count around one centre); the multiplicity bookkeeping in
L4's reformulation; L6′ at all. All `[verify]` arithmetic is script-checked where stated, hand
otherwise.

**Dispatch plan (no new agents; on report-back of the running opus experimentalist):** append to its
queue (1) the toy-scale step measurement — `Λ(δ)` at every `δ` between dyadic rungs at `n = 16, 32`:
flat or interpolating; (2) the fibre-Vandermonde lemma written out and checked at a small cell. The
opus reasoner, when next idle, gets L4's exact statement (with multiplicity bookkeeping) and the
L6′ feasibility question. The sonnet scanner, next wake, gets one question: any literature on
maximal simultaneous vanishing of degree-drop / top-Lagrange functionals (secant varieties of
coordinate subspaces meeting RS, matroid formulations).
