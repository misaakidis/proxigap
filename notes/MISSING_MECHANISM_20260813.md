# WHAT IS MISSING — the diagnosis, one instantiation, and why it dies
**2026-08-13.** Answers the question directly, with a computation rather than an essay. Code
`experiments/height_statistical_20260813.py`, data `notes/data_height_statistical.txt`. One
self-caught error recorded (§4). HANDOFF untouched per instruction.

> **The one-line answer.** Every mechanism the program owns is **absolute** — it sees the whole
> solution set at once. But the crystal is a structured population that is *invisible to
> analysis* (measure zero from the annealed viewpoint) and *indistinguishable from its neighbours
> by algebra* (same height, same support, same tower profile). So every absolute statement is
> either **false** (0 solutions — refuted by the crystal) or **vacuous** (the trivial `C(n,j)`).
> What is missing is a **relative** mechanism: *every solution is crystal, or lies in an
> explicitly small exceptional set*. That is a **classification**, not an estimate — and no
> estimate can substitute, because the savings required are essentially the entire entropy.

---

## 1. The gap is one of kind, not precision

At `ρ = 1/2`, mid-strip (`n = 2^20`, `b = 255`, `δ ≈ 0.48`):

| quantity | value | what it is |
|---|---|---|
| `C(n,j)` | `2^{1.05·10^6}` | trivial bound — **true but useless** |
| what we must prove | `≤ 2^{127}` | the budget |
| crystal count `C(n/M, j/M)` | `≈ 2^{29}` | the structured truth — **a lower bound** |
| annealed `C(n,j)/p^h` | `2^{−9·10^6}` | **false**: below the crystal by 9 million bits |

So the truth lies *above* annealed by `~2^{9·10^6}` and *below* trivial by `~2^{10^6}`. A proof
must save **essentially the full entropy** — about `10^6` bits out of `10^6`. Nothing soft does
that. This is why:

- **Pointwise obstructions** (Theorems B, S, U″, V, W, dyadic rigidity) can only ever output
  `0`. Inside the strip `0` is *false* — crystals are there. They are exactly right below `δ_B`
  and exactly wrong above it, with no intermediate regime.
- **Annealed estimates** (Fourier/BGK) output the average, which is `2^{9·10^6}` times too small,
  and carry an additive floor bigger than the answer.

The two mechanisms are not "not strong enough". They compute *different quantities* from the one
we need.

## 2. The bridge, built and measured: height used statistically

The natural repair is to convert a pointwise obstruction into a count. Theorem B says a solution
needs `p^h | Res(P_A, x^n−1)`, hence `|Res| ≥ p^h`; and `|Res| = Π_ζ |P_A(ζ)|` is large only when
the Fourier profile of `A` is atypically **flat**. Flatness is exponentially rare. So:

> `#solutions ≤ #{A : |Res| ≥ p^h} = C(n,j)·P(A is that flat)`.

This is a genuine bridge — pointwise obstruction becomes a count. Two computations:

**(a) A real sharpening of Theorem B [theorem].** Parseval gives `Σ_ζ |P_A(ζ)|² = n·j`, and the
old AM–GM spends that over all `n` characters. But `|P_A(1)|² = j²` is *deterministic* and eats
`j/n ≈ 54%` of the budget; the other `n−1` characters share only `j(n−j)`. Hence

> `|Res| ≤ j·σ^{(n−1)/2}`, `σ := j(n−j)/n` — strictly sharper than `j^{n/2}`.

This moves the height flank from `δ_B` to `δ_B′`, unconditionally.

**(b) The large-deviation count [heuristic].** Modelling the nontrivial profile as
`|P_A(ζ)|² = σ·E_ζ`, `E ~ Exp(1)` conditioned on `mean(E) = 1` (the Dirichlet ensemble — its flat
point reproduces the AM–GM extremal exactly, and its `mean(log E) = −γ` reproduces the typical
resultant), Cramér for the pair `(log E, E)` gives
`I(x) = sup_θ[θx − θ − lnΓ(1+θ) + (1+θ)ln(1+θ)]` and `#solutions ≤ C(n,j)·e^{−n I(x_req)}`.

**Measured reach:**

| `ρ` | `δ_B` | `δ_B′` | `δ_LD` | `δ_typ` | `r_E` | old strip | new strip | closed |
|---|---|---|---|---|---|---|---|---|
| 1/2 | 0.46296 | 0.46472 | 0.46489 | 0.46635 | 0.49608 | 0.03312 | 0.03119 | **5.8%** |
| 1/4 | 0.71433 | 0.71529 | 0.71550 | 0.71693 | 0.74680 | 0.03247 | 0.03130 | 3.6% |
| 1/8 | 0.84099 | 0.84148 | 0.84179 | 0.84314 | 0.87284 | 0.03186 | 0.03105 | 2.5% |
| 1/16 | 0.90494 | 0.90523 | 0.90566 | 0.90691 | 0.93616 | 0.03122 | 0.03049 | 2.3% |

**The strip shrinks by 2–6% — and 91% of even that comes from the deterministic-character
sharpening (a), not from the large deviations (b).**

## 3. Why the bridge dies — and what that tells us

The mechanism lives only on `(δ_B′, δ_typ)`, where the required flatness is between "impossible"
and "typical". That window is `0.0016` wide against a strip of `0.033`. Worse, inside it the
count is usually still over budget: saving `n·H₂(δ) ≈ 10^6` bits needs `I ≥ ln2·H₂ ≈ 0.69`, and
`I(x)` only reaches `0.69` when `x` is within `≈0.05` of perfect flatness (`I(0) = ∞`,
`I(−γ) = 0`). The whole useful range of the rate function is a sliver next to the impossibility
point.

> **The lesson, and it is general.** Any *statistical* version of a pointwise obstruction inherits
> this: to save the full entropy you need the obstruction to be nearly violated, i.e. you are back
> at the pointwise threshold. **Soft counting cannot cross a full-entropy gap.** This is not a
> defect of this particular bridge — it is why the strip resists every mechanism of type (a) or
> (b), including any future refinement of them.

## 4. Correction recorded

My first run applied the Cramér rate function on the **wrong tail**. `I(x)` is two-sided (zero at
the typical `x = −γ`, growing both ways), but the event we need is *flatter than typical*, so only
`x > −γ` gives a saving. Using the two-sided rate everywhere produced bounds like
`2^{−1.7·10^6}` solutions — nonsense on its face — and a spurious `δ_LD = 0.5 > r_E`, i.e. an
apparent 112% closure of the strip. The absurd sign of the exponent is what caught it. Fixed:
`I = 0` for `x ≤ −γ`, `I = ∞` for `x ≥ 0`. The honest closure is 2–6%.

## 5. So what would actually work

The requirement is now precise: **a relative classification with an effective exceptional count.**
Three things we know about it:

1. **It has a name, and it is open in the literature.** "The only excess intersections are those
   explained by special subvarieties" is exactly **Zilber–Pink**, and our object is
   `V^{gap} ∩ μ_n^j` (`AG_KNOTS…` §1). In char 0 this is Laurent's theorem, and Theorem A *is*
   Laurent for `V^{gap}`, computed exactly — which is precisely why char 0 is closed. In char `p`
   the lit review found: naive Manin–Mumford is **false**, Leitner's char-`p` ZP is a
   **conjecture** proved only for curves in `𝔾_m^3`, and nothing exists past codimension 1. The
   missing mechanism is a known open problem, not an oversight.
2. **The one char-`p` rigidity we possess works by lifting.** Dyadic rigidity solves the cell
   *completely* at `p | 2^{m/2}+1` — because there `μ_n = {±2^k}` has a **small-height ℤ-model**,
   so a mod-`p` relation lifts to ℤ and char-0 rigidity applies verbatim. Theorem S is the same
   idea with a worse model (the resultant), which is why it is range-limited. So the object to
   look for is a **partial ℤ-model of `μ_n` mod a general `p`** — enough lifted multiplicative
   structure to run Theorem A on part of the tower. At a general `p` no such model exists, and
   that single fact is the sharpest statement of what is missing.
3. **The reduction that would make it finite.** Solutions form a monoid under disjoint union (D2)
   and the crystal is a sub-monoid, so counting reduces to **minimal** solutions. Minimals of
   small support die by height, minimals of bounded excess die by D3; the crystal's own minimals
   are the `μ_M`-cosets, of support `M ≈ 2h` and excess `≈ h`. **The entire open problem is:
   minimal solutions of support `≈ M`** — Conjecture MW and its weight-distribution refinement.
   Note that distance-based coding bounds cannot help here: the binary code is tiny (`2^{29}`)
   with relative distance `M/n ≈ 0.03`, so Singleton (`2^{1.006·10^6}`), Hamming (`2^{0.855n}`)
   and LP are all astronomically loose.

**One measurement-limit worth stating.** The graded product formula needs level correlations to
`o(1/h²) ≈ 10^{-9}`; our best measurement bounds them at `10^{-4}` (`FLATWEIGHT` §2). Even
perfect experiments cannot certify that regime — another reason the remaining step must be
proved, not measured.

**Fences.** §2(a) is a theorem (Parseval + AM–GM on `n−1` terms) and the `δ_B′` column is
unconditional. §2(b) is a heuristic LDP: marginals and the Parseval constraint are right, but
independence across characters is not exact, so the rate constant needs proof — the `δ_LD` column
should be read as an estimate of reach, not a bound. The `2–6%` closure is therefore ~91% solid
(from `δ_B′`) and ~9% heuristic. §5 items 1–3 are identifications and reductions already banked
elsewhere, assembled here; none is a new theorem. The strip remains open. HANDOFF untouched.
