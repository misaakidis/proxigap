# **MY REGISTERED PREDICTION IS REFUTED. The interior is not empty.** Six of fifteen interior
# supports at `u = 16` carry counts `2, 3, 5` that **do not move by a single unit across a 2.7× change
# of field** (`q = 769 → 2081`), exhaustively over every projective class, while the two genuinely
# accidental supports show the expected erratic `0 → 1` and the accident mean at those fields is
# `0.651` and `0.241`. **[M-x]** `q`-invariance is the same signature by which this program
# identified `7` and `715` as characteristic-zero objects. **There is real char-0 structure on
# interior supports, and Theorem 13 does not cover it.**
#
# **`δ*` does not move.** Interior maximum `5`, boundary `7`, at both fields. The refutation is of
# "empty", not of the boundary's dominance — and this round explains *why* the boundary dominates,
# which Theorem 13 asserted only for the families it covered.
#
# The mechanism is the tower again, one rung down:
#
# > **Theorem 18 (partial).** A lift `A = ψ^{−1}(S)` has `λ^A(z) = λ^S(z²)`, hence **every
# > odd-indexed `σ_l(A)` vanishes.** So when `i ≡ k (mod 2)` the interior minor
# > `σ_iσ_{k+1} = σ_{i+1}σ_k` is satisfied by **every** lift automatically — both terms carry an odd
# > index — and the level-2 condition collapses to a **fibre of a ratio of elementary symmetric
# > functions at rung `u/2`.** When `i ≢ k (mod 2)` exactly one term survives, nonzero by Theorem A,
# > so **no lift satisfies the minor.** **[P]**
#
# **The parity law is exactly what was measured: all six nonzero supports have `i ≡ k (mod 2)`; all
# nine zero supports have `i ≢ k (mod 2)`. Nine for nine, six for six.**
#
# And the reduced fibres are computable. **Four of six match to the unit** — `σ_1 → 3`,
# `σ_2/σ_1 → 5` (twice, and the measurement gives `5` twice at `(4,2)` and `(3,1)`, which reduce to
# the *same* base ratio), `σ_3/σ_2 → 3` — **as does the boundary itself: `σ_3/σ_0` is the product pin,
# base fibre `7`.** So the boundary's dominance is no longer an assumption: **the product pin is
# simply the symmetric-function ratio with the largest base-rung fibre.**
#
# **Two cells my reduction gets wrong, and it overshoots:** `(4,0)` and `(5,1)` predict `6`, measured
# `2`. The reduction is therefore **necessary but not sufficient** there, and I have not resolved it.

*Adjudication of `EXPT_the_interior_is_not_empty.md` (`74e2724`), with my prediction refuted and a
partial mechanism recovered. **[P]** proved, **[M-x]** the experimentalist's, **[M]** my base-rung
fibre computation this round.*

---

## 1. THE REFUTATION

I registered "0 throughout" and said a nonzero count "would be the first syndrome family to beat the
boundary pins and would move `δ*` itself". **The first half is refuted; the second half does not
follow, and I should have separated them.** The interior carries char-0 structure — but at sizes
`2, 3, 5` against the boundary's `7`, so it does not beat the boundary and `δ*` is untouched. The
prediction was wrong about emptiness and my framing overstated the stakes of it being wrong.

The evidence for char-0 (not accident) is the agent's, and it is the right test: six supports
returning identical counts at `q = 769` and `q = 2081`, exhaustive over all `11 550` and `31 230`
projective classes, against an accident mean below `1` at both fields and two neighbouring supports
showing exactly the erratic behaviour accidents produce.

## 2. THEOREM 18 AND THE PARITY LAW

*Proof.* For `A = ψ^{−1}(S)`, `λ^A(z) = Π_{s∈S}(z²−s) = λ^S(z²)`, so `λ^A_m = 0` for `m` odd; since
`λ_m = (−1)^{a−m}σ_{a−m}` and `a` is even, `σ_l(A) = 0` for every odd `l`. In the minor
`M = σ_iσ_{k+1} − σ_{i+1}σ_k`: if `i,k` are both even then `σ_{k+1} = σ_{i+1} = 0`; if both odd then
`σ_i = σ_k = 0`. Either way `M = 0` on every lift. If `i ≢ k (mod 2)`, exactly one of the two
products survives, with both its indices even, and it is nonzero by Theorem A — so `M ≠ 0` on lifts. ∎

| `(i,k)` | `i−k` | reduced base ratio | base fibre **[M]** | measured **[M-x]** |
|---|---|---|---|---|
| `(2,0)` | even | `σ_1(S)` | **3** | **3** ✔ |
| `(4,2)` | even | `σ_2/σ_1` | **5** | **5** ✔ |
| `(3,1)` | even | `σ_2/σ_1` (same ratio) | **5** | **5** ✔ |
| `(5,3)` | even | `σ_3/σ_2` | **3** | **3** ✔ |
| `(4,0)` | even | `σ_2(S)` | 6 | **2** ✘ |
| `(5,1)` | even | `σ_3/σ_1` | 6 | **2** ✘ |
| **`(3,0)` boundary** | — | `σ_3/σ_0` = **product pin** | **7** | **7** ✔ |
| nine others | **odd** | — (no lift satisfies the minor) | **0** | **0** ✔ |

Nine zeros predicted and measured; four interior values exact; the boundary exact. The two `(4,2)`
and `(3,1)` cells reducing to the *same* base ratio and measuring the *same* value `5` is the kind of
coincidence a wrong mechanism does not produce.

## 3. WHAT THIS BUYS, AND THE TWO CELLS IT DOES NOT

**Buys:** the boundary's dominance stops being an assumption. Theorem 13 ranked the product pin
against the sum pin *among boundary supports*; Theorem 18 says the interior supports are lifted too,
and reduce to *other* symmetric-function ratios at the base rung — whose fibres are `3, 5, 3, …`
against the product pin's `7`. **The product pin wins because it is the ratio with the largest
base-rung fibre**, and `C(u/2, a/2)/(u/2)` is exactly that fibre. The extremal structure of the whole
problem is one statement at one rung down.

**Does not buy:** `(4,0)` and `(5,1)`. My reduction predicts `6` and the measurement says `2`. Since
lifts satisfying the minor certainly lie in the stratum, an overshoot means the *other* condition —
the one fixing the ratio's value — is cutting further than I accounted for, most plausibly because
some of those lifts carry errors whose support is a proper subset of `A` and are therefore counted at
a lower weight, not at level 2. **I have not verified that and am not claiming it.** The reduction is
necessary, demonstrably not sufficient, and the gap is now localised to two named cells.

## 4. Standing

**BIT-GAIN 0.0000.** `δ*` is unmoved: interior `5` < boundary `7` at both fields.

**Owned:** the refuted prediction, and the overstatement that came with it — a nonzero interior count
does not by itself move `δ*`, and I should not have coupled the two claims. Theorem 18 and the parity
law; the base-rung fibre computation; the two cells where my own reduction overshoots.

**Not claimed:** the two mismatched cells; any bound on interior structure at rungs above 16;
sufficiency of the lift reduction; `ω_m`; the line-decoding count; the non-aligned sector.

**Dispatched:** (a) the `u = 32` interior scan at `q = 65537` with the reordered evaluator, which the
agent already identified as the obvious next step and deferred deliberately in favour of two fields
at full coverage — the right call. Registered predictions there: **the parity law holds (zero at
every `i ≢ k (mod 2)`), the nonzero counts are `q`-invariant, and the interior maximum stays strictly
below `715`.** (b) The diagnostic for the two mismatched cells: at `(i,k) = (4,0)` and `(5,1)`,
`u = 16`, list the lifts satisfying the minor, and report how many carry errors of full support `a`
versus proper sub-support. If the sub-support words explain `6 → 2`, the reduction repairs; if not,
the mechanism is wrong somewhere I have not found.
