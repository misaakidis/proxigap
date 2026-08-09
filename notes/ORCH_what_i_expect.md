# The fundamental problem, what is left to prove, and a registered prediction for δ*

*My own synthesis. The prediction in §4 is registered so it can be scored later.*

## 1. The fundamental problem: three difficulties, each solved, and their intersection

Each of these, alone, is routine. The prize is where all three hold at once.

**(a) The two structures do not share an operation.** The configuration set is a group under
symmetric difference — exponent 2. The syndrome map is a homomorphism for addition mod `p` —
exponent `p` odd. `Hom((Z/2)^n, F_p^q) = 0`. **There is no structure-preserving map at all**, so
every technique must break one side, and breaking either costs *per coordinate*.

**(b) The bound must be worst-case, not average.** If the domain were a group the fibres would be
cosets, hence all equal, and the annealed count would be the answer. It is not a group, and this
is not a gap in imagination: a compatible group law would force flatness, and flatness is measured
false (`Λ_max = 160` against a mean of `96.3` at `(32,6,97)`).

**(c) The parameters sit exactly at critical density.** `q·log₂|F| = 4096 × 256 = 1,048,576 = n`,
identically — that equation *defines* `q`. Measured this session: below that line the lattice is
indistinguishable from random to 4%; above it, arithmetic dominates, up to 150×. The prize is
sited on the boundary, so there is no slack to be lossy with.

> **(a) makes the problem structural, (b) makes it worst-case, (c) removes the room to be
> approximate. Any two of the three are manageable. The prize is the intersection.**

And the budget makes this quantitative: 138.3 bits total, `1.3 × 10⁻⁴` bits per coordinate.
Reconciling (a) always costs per coordinate; (c) forbids paying per coordinate. That is the whole
obstruction in two lines.

## 2. What is left to prove — one direction of one equality

`δ* = max{δ : |Λ(C^{=m}, δ)| ≤ ε*|F| = 2^128}`.

> **CORRECTION (2026-08-09, by me, on running `experiments/orch_coset_staircase.py`).** What this
> section said was wrong, and the error was 2048 grid points wide. I wrote: *"The upper side is
> settled. At `j = 520193` the corpus exhibits `2^250.67` codewords in one ball, so
> `δ* ≤ 520192/2^20`."* **`2^250.67` at `j = 520193` is a class CEILING, not an exhibited family.**
> The attaining witness — the `u = 512` coset family, `C(255,128)` codewords — sits at
> **`j = 522240`**, as `Proxigap/Domain/GDCeiling.lean` and the ATLAS row both say in terms
> (*"the two families were conflated"*; ROUTES.md §3420: *"Sharpness strictly between 520193 and
> 522240 is not established"*). I re-conflated them.
>
> **The correct bracket is `δ* ∈ [0.29289…, 0.498046875)`**, and the interval
> `(520192/2^20, 522240/2^20]` — **2048 grid points** — contains no exhibited family and no proof.
> The conjecture `δ* = 520192/2^20` is a claim about where in that window the answer sits, not a
> claim about one grid step.

**The upper side is settled only at `u = 512`:** `δ ≥ 522240/2^20 = 0.498046875` is refuted, by
`C(255,128) = 2^250.67` codewords — over budget by 122.67 bits.

**The lower side is the entire remaining prize:** show that at `j = 520192` the list stays at most
`2^128`. **And the middle 2047 grid points are untouched by either side.**

Note what `520192/2^20` is: `½ − 0.49609375 = 1/256 = 1/log₂|F|` **exactly**. So the conjecture
δ* = 520192/2^20 is precisely the statement that **the `Θ(1/log|F|)` phenomenon the paper calls
"interesting" is entirely the q-ary capacity gap and nothing further.**

## 3. A numerical coincidence that is not one

My char-0 dimension law from `ORCH_property_audit.md` — a vector constant on cosets of `μ_{2^v}`
kills `p_k` for all `k` not divisible by `2^v`, giving kernel dimension `n / 2^⌈log₂(q+1)⌉` —
evaluated at the prize:

  **`2^20 / 2^13 = 128`.**

Against the banked ladder: the refuting family sits at `j = n − q·129 = 1,048,576 − 4096×129 =
520,192` — **exactly the prize grid point**; and there are exactly 128 cosets of `μ_{8192}`, which
is the char-0 span, while the killer uses 129 of the 256 cosets of `μ_{4096}`.

> **CORRECTION 2026-08-09.** This paragraph said *"the genericity ceiling is `gd(V) ≤ 127 = 128 − 1`,
> machine-checked"* and drew the reading *"the `−1` is the normalisation"*. **The banked ceiling is
> 126, not 127.** `GDCeiling.lean` machine-checks `not_isRung_128` **and** `not_isRung_127`,
> the latter precisely because this family puts `C(127,64) > 127` codewords inside rung 127's
> radius. The `128 − 1` reading rested on the wrong number and is **withdrawn**.

> **What survives, and it is the part that mattered:** the `128` of the char-0 kernel dimension and
> the `128` of the coset span are the same `128`, and the ladder caps *because of* this family. The
> identification is intact; the off-by-one gloss on top of it is not.

## 4. What I expect — REGISTERED

> **I expect `δ* = 520192/2^20 = 0.49609375` exactly, the q-ary capacity grid point, with the list
> size there of order `10²`, not `2^128`.**

Grounds, in order of weight:

1. ~~**The upper bound is proven and the conjecture is the adjacent grid point.**~~
   **WITHDRAWN 2026-08-09** by the correction in §2: the proved ceiling is at `j = 522240`, which is
   **2048 grid points away**, not adjacent. The answer may sit anywhere in that window. This was the
   heaviest ground and it is gone; what replaces it is only that the window's *lower* end is where
   the dyadic coset staircase last falls under budget (`experiments/orch_coset_staircase.py`).
2. ~~**It is not a marginal call** — generous by `2^121`.~~
   **WITHDRAWN** (earlier this session, restated here because the text still carried it): that
   conflated the rung's guarantee `|Λ| ≤ 127` with the family's actual size `C(127,64) = 2^123.17`.
   **The true margin is 4.83 bits.** This is a marginal call — it is the *most* marginal ground I
   have, and it points the other way.
3. **Every obstruction ever found is a coset family** — coset families, antipodal tails, the
   rung-128 refutation — and the coset sector's dimension is exactly 128. The obstruction class
   looks closed. *(Weakened 2026-08-09: the clause "which is exactly where the ladder caps" is
   withdrawn with the `gd ≤ 127` error above — the ladder caps at 126, and it caps because of this
   family rather than in agreement with it. What remains is the closure of the obstruction class,
   which is an observation about the search history, not a theorem.)*
4. **The measured phase diagram supports it**: below criticality the object is generic; above it,
   what survives is precisely the char-0 coset floor, which is small and structured.

**What would falsify it:** any family at `j ≤ 520192` with more than `2^128` codewords that is
*not* derived from cosets. That is the single thing to look for, and finding it would move `δ*`
strictly below capacity.

**Confidence: LOWERED AGAIN, 2026-08-09.** With grounds (1) and (2) both withdrawn, two of the four
supports are gone and the two survivors are observations about search history rather than
arguments. I would now say only: **more likely than not, and I would not be surprised to be wrong.**
I would not bet on a proof appearing, and I want the distinction on the record: **I believe the
answer and I have no route to it.**

**FORK RESOLVED (2026-08-09, latest — the evidence event).** The L2 census
(`notes/L2_attainment_census.md`, exhaustive over all received words at 28 small cells, verified
against 360 brute-force checks) found `Λ_max` **never below the class ceiling and strictly above it
at every informative broken radius**, attained by non-class words. The conditional re-prediction
`δ* = 522239/2^20` from `ORCH_the_L2_bound.md` §4 is therefore **withdrawn** — it lived in the
branch where broken radii go unattained, and they are attained everywhere the census can see.
**The registered value stands at `δ* = 520192/2^20`**, now on better grounds than ground (1) ever
was: the upper half's needed ingredient (attainment of broken-radius ceilings by *some* word) is
the measured norm at small scale, not a hope. Caveats that survive: the census cells are small
(`n ≤ 32`, `q ≤ 4`, `p ≤ 97`); the `q = 1` exceeding mechanism (the multiplicative family
`Λ = C(n,j)/n`) has **no prize analogue**; and the almost-all quantifier below is unchanged.

**CAVEAT CORRECTED (2026-08-09, latest — the λ normalization audit,
`ORCH_exceptional_primes_analysis.md` §1).** The caveat below was computed with the SUBSET-level
Poisson mean `λ = 2^{256}/p ≈ 1`. The doubling mechanism acts at CLASS level, where the mean is
`λ_rel = 3^{128}/p ≈ 2^{−52.6}` — the subset count overweights each relation by its mean
multiplicity `≈ 2^{53}`. Under the corrected mean the expected number of exceptional primes across
the entire card is `≈ 2^{−41}` — heuristically zero — and **the for-all-fields reading of the
prediction is restored (heuristically)**. The paragraph below is retained as the record of the
superseded model; its `2^{221}` and "most primes fail below 254.5" figures should not be cited.

**QUANTIFIER CAVEAT (2026-08-09, later the same day — see `ORCH_the_road_to_publication.md` §3;
SUPERSEDED by the correction above).**
Under the banked annealed model, this prediction as a for-all-fields statement is heuristically
**false**: an expected `2^{221}` admissible primes near the card top are exceptional (enough
sporadics to break the budget), and below `log₂ p ≈ 254.5` *most* primes are. The prediction I
actually hold is the **almost-all** form: `δ*_C = 520192/2^20` for all but a vanishing fraction of
admissible fields in the top ~1.5 bits of the card. The for-all form was never what the evidence
supported, and the two should not be conflated when this note is scored. The route that would deliver it — the ST20 genericity ladder — is banked
as refuted at rung 2 by explicit construction.

## 5. Standing

**BIT-GAIN 0.0000.** §1 and §2 are restatements of banked results; §3 is a derived identification
with nothing fitted; §4 is a prediction, not a theorem. Nothing here proves anything about `Λ_max`
and `δ*` is not moved.
