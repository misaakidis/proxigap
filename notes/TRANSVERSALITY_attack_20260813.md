# THE TRANSVERSALITY ATTACK — the provability phase map, the two-mechanism no-go, and the hybrid target
**2026-08-13.** Attacks the arithmetic transversality principle
(`CLASSIFICATION_and_geometry` §3): *away from the common ramification at 2, the multiplicative
and additive structures of `𝔽_p` meet generically — pointwise, at every split place.*
Code `experiments/transversality_regimes.py`, data `notes/data_transversality_regimes.txt`.

> **Result of the round.** The principle is now **provable on both flanks** and the open region
> is an explicitly computed **strip of width ≈ 0.033 in `δ` at every rate** (≈ 34 000 grid
> steps). On the strip there is a **computed no-go for both known mechanisms** — Fourier carries
> an additive floor `exp(n^{1−o(1)})` against a budget of `exp(88)` (the floor *measured
> emerging* at `n = 32`), and the height bite is scale-invariant under the fold — so any proof
> on the strip must be a genuine hybrid, and the round names its one open ingredient: the
> **fold-balance lemma**. One pre-registered guess was corrected by the data (§3).

---

## 1. The two mechanisms and their exact ranges

Every pointwise bound the program (or the literature) has on split-place coincidences comes from
one of two mechanisms:

**HEIGHT (Theorems B/B′).** `p^h | Res(P_A, x^n−1)` and `|Res| ≤ s^{n/2}` — multiplicative,
exact, *range-limited*: it bites iff `h·b > (n/2)·log₂ min(j, n−j)`, i.e. for
> `δ ≤ δ_B = 1 − ρ − log₂(n·min(δ,1−δ))/(2b)` — the **deep-crystal flank** (large `h`).

**FOURIER (BGK-type).** `N(j,v) = C(n,j)/p^h + p^{−h}Σ_{t≠0} S_j(t)`,
`S_j(t) = [x^j]∏_{a∈μ_n}(1 + x·e_p(f_t(a)))` — additive, *range-complete but floored*: with the
best imaginable subgroup cancellation (`|Σ_a e_p(f_t(a))| ≤ n^{1−d}` off crystal directions —
the Bourgain–Mordell/BGK regime, applicable since `n = p^{ε}` with `ε ≈ 0.078`), the
saddle/Erdős–Turán route bounds each `t ≠ 0` term by `exp(O(n^{1−d}·polylog))`. The mechanism
proves the count wherever the **main term exceeds that floor** — i.e. for
> `δ ≥ r_E + Θ̃(n^{−d})` — the **gas flank** (small `h`), where solutions are plentiful and the
> statement is equidistribution rather than large deviation.

## 2. The strip and the no-go (computed)

| `ρ` | `δ_B` (height) | `r_E` (Fourier) | width | grid steps | `h` at `δ_B` | `h` at `r_E` |
|---|---|---|---|---|---|---|
| 1/2 | 0.46296 | 0.49608 | 0.03312 | 34 724 | 38 836 | 4112 |
| 1/4 | 0.71433 | 0.74680 | 0.03247 | 34 047 | 37 404 | 3357 |
| 1/8 | 0.84099 | 0.87284 | 0.03186 | 33 407 | 35 666 | 2260 |
| 1/16 | 0.90494 | 0.93616 | 0.03122 | 32 732 | 34 140 | 1408 |

**The no-go, in two lines of bookkeeping:**
- **Fourier cannot enter the strip.** The budget is `2^{b−128} = exp(88)` (in nats). The floor is
  `exp(c·n^{1−d})`: even at a hypothetical `d = 0.9`, `n^{0.1} ≈ 4` — but no subgroup bound gives
  `d` near 1, and at realistic `d ≤ 0.1`, `n^{0.9} ≈ 2^{18}` nats. **Four-plus orders of
  magnitude in the exponent.** Below `r_E` the statement is a large-deviation event and additive
  error can never certify it.
- **Height cannot enter the strip either, even with descent.** The bite `h·b > (n/2)log₂s` is
  **scale-invariant under the fold**: one descent level halves `h`, `n`, and (for balanced
  vectors) `s` — the inequality is unmoved. Worse, for *unbalanced* vectors the fold **doubles
  entry sizes** (`‖ε^{(ℓ)}‖² ≤ 4^ℓ s`), moving the bite the wrong way.

**Hence: a proof on the strip must use both mechanisms at once.** That is not a slogan; it is
the *only* remaining shape, and its missing ingredient is precise:

> ### THE FOLD-BALANCE LEMMA (the named open ingredient)
> For all but an annealed-small fraction of solutions, the iterated folds stay balanced:
> `‖ε^{(ℓ)}‖² ≤ poly(n)·s/2^ℓ` for `ℓ ≤ log₂(δn) − 2H₂(δ)`.
>
> **Given it,** Theorem B′ applied at depth `ℓ` has `log₂ s_ℓ = log₂ s − ℓ`, and the bite
> `h_ℓ·b > (n_ℓ/2)log₂ s_ℓ` becomes `h·b > (n/2)(log₂(δn) − ℓ)` — each level of certified
> balance moves `δ_B` toward `r_E` by `n/(2b)` per level; `≈ 17` levels close the strip
> entirely. The lemma itself is an equidistribution statement *above* its own threshold (the
> balanced majority is the typical case), which is exactly where the Fourier mechanism works —
> the two mechanisms interlock instead of failing separately.

## 3. The measured Fourier decomposition (`n = 32, h = 1, j = 8`) — and a corrected guess

Exact census vs the full Fourier decomposition, all `t`:

| `p` | `N` exact | main `C(n,j)/p` | true excess | bound `(1/p)Σ_{t≠0}\|S\|` | `max_{t≠0}\|S\|` | floor ratio |
|---|---|---|---|---|---|---|
| 97 | 108 508 | 108 436 | 72 | 79 | 200 | 0.000019 |
| 193 | 54 876 | 54 499 | 377 | 382 | 964 | 0.000092 |
| 353 | 31 484 | 29 797 | 1687 | 1701 | 17 181 | 0.00163 |
| 641 | 19 420 | 16 409 | 3011 | 3023 | 59 197 | 0.00563 |
| 1153 | 11 548 | 9123 | 2425 | 2450 | 50 112 | 0.00476 |
| 12 289 | 2652 | 856 | 1796 | 1840 | 189 670 | 0.0180 |

Three findings — the first a **correction of my pre-registered reading** (the script's printed
prose guessed the triangle-inequality bound would be loose; the data refutes that and the script
text is amended):

1. **The Fourier bound is nearly tight at every `p`** — within a few percent of the true excess.
   Nothing is lost to the triangle inequality here; the error is as large as the bound says.
2. **The floor is genuine and grows as the mechanism dies:** `max_{t≠0}|S|` climbs from 200 to
   189 670 (1.8% of `C(n,j)`) as `p` grows, while the main term collapses; by `p = 12 289` the
   "error" *exceeds* the main term. The dominant `t`'s are the crystal directions — the floor is
   the crystal arriving through Fourier, plus concentrated-phase directions that no cancellation
   removes in the small-subgroup regime.
3. **This is the no-go of §2 made visible at `n = 32`:** the mechanism is an exact identity and
   a sharp bound, and it still cannot see below the crystal-direction mass. Only the *height*
   mechanism (integrality) distinguishes "small main term" from "zero accidentals" — which is
   why both are needed.

## 4. Verdict, and what would count as progress

- **Proved this round (bookkeeping level):** the provability phase map — transversality holds on
  `δ ≤ δ_B` (height, unconditional in the model case) and, in proof-shape with named inputs
  (BGK constants, the saddle extraction), on `δ ≥ r_E`; the strip `(δ_B, r_E)` of width ≈ 0.033
  is the entire remaining problem, at every rate.
- **The no-go is quantitative,** not a feeling: `exp(88)` budget vs `exp(n^{1−o(1)})` floor;
  scale-invariant height bite. Any claimed proof on the strip that is purely Fourier or purely
  height should be disbelieved on arrival.
- **Progress = the fold-balance lemma** (or any certified balance-then-descend scheme), or a
  third mechanism (the priced candidates — slice rank over ℤ, Ax–Katz, switching — are recorded
  with their obstructions in `PFREE` §3 and `BRAINSTORM` §7).

**Fences.** §1's Fourier flank is a proof-*shape*: the saddle/Erdős–Turán extraction and
dilate-uniform BGK inputs are named but not written as a theorem with effective constants; the
height flank is a theorem in the model case (`deg f₁ = |A|`) only. §2's ledger uses the worst-case
entry-growth bound `4^ℓ`; the fold-balance lemma is precisely the statement that it is atypical.
§3 is `n = 32, h = 1`: small scale, one condition — it validates mechanism and floor, not
prize-scale magnitudes. The strip's boundaries carry the caveats of their theorems (model case;
almost-all fields at `N ≥ 256` rungs).
