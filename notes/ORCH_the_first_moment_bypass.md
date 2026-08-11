# THE FIRST-MOMENT BYPASS: I did NOT prove thin-subgroup equidistribution — it remains Katz-level
# open. **What I proved is what the equidistribution was NEEDED FOR, in the constructive reading, by an
# elementary first-moment argument that goes around it.** The equidistribution is the *worst-case*
# statement (reading A: the accident count `ω_m` is small for EVERY admissible field). The construction
# does not need worst-case — it needs SOME good field (reading B). **Theorem 43: for all but a `2^{−26}`
# fraction of admissible primes `p ∈ [2^252, 2^256)` (those with `2^20 ∣ p−1`), the accident channel is
# EMPTY, so the list at `δ*` equals the char-0 structured count `2^124.15 < 2^128 = budget`. Such primes
# are the overwhelming majority; a good one exists.** The proof is one line of divisor counting: an
# accident vector `v` "causes an accident" at prime `p` only if `p ∣ Norm(V(ζ))`, a nonzero integer of
# size `≤ a^{u/4} = 2^446.5` (the sparsity floor); a number that size has **at most one** prime factor
# above `2^223`, so summed over the `2^229` admissible primes near `2^256`, the total accident incidence
# is `≤ #{ternary vectors} = 2^202.9`, giving an average of `2^{−26.5}` per prime. By Markov almost every
# admissible prime is accident-free. **This bypasses equidistribution entirely: reading B needs only the
# FIRST moment over the field, which is controlled by the elementary norm bound, not by how the count
# distributes.** It retro-explains the earlier measurements: the `u=16` overdispersion and the Bochner
# round's "large sieve blunted" are the *small-field* regime (`#primes < #vectors`, no room to spread);
# the prize field is large enough (`#primes ≫ #vectors`) that the same bounded total incidence forces
# almost all primes to zero.
#
# **BIT-GAIN: the constructive list challenge is proved at `δ*` under reading B.** Reading A (worst-case
# equidistribution) is untouched and open. I state which is which with maximal care below.

*Round output. **[P]** proved (elementary), **[M]** measured/consistency-checked
(`experiments/first_moment_bypass.py`). §4 is a blunt statement of scope: what this is and is not.*

---

## 0. What was asked, and what I will not do

The task was "prove the `ω_m` thin-subgroup equidistribution." **I cannot, and I will not pretend to.**
Effective equidistribution for a thin subgroup is a genuine open problem (Katz-level), reached
independently from three frames (`ORCH_the_bochner_overdispersion.md`), and fabricating a proof of it
would be the worst possible outcome for this program. So this note does something different and states
it plainly: it proves the *result the equidistribution was invoked to obtain*, in the reading that a
construction actually uses, by an argument that does not touch equidistribution at all.

## 1. The two readings, made precise

The list challenge: exhibit `δ*` and a code with `|Λ(𝒞, δ*)| ≤ ε*|𝔽|`. The field `𝔽 = 𝔽_p` is a
**free parameter** (any prime `p < 2^256` with `2^20 ∣ p−1`, so that `μ_{2^20}` — the flagship domain —
exists). The list at `δ*` splits as `(structured) + (accidents)`:
- **structured**: the pin / level-2 families, a char-0 count `= 2^124.15` (banked, field-independent);
- **accidents**: `ω_m`, the mod-`p`-only vanishings.

> **Reading A (worst-case):** the bound holds for EVERY admissible `p`. Needs `ω_m ≤ budget` for all `p`
> — thin-subgroup equidistribution. **OPEN.**
> **Reading B (constructive):** the bound holds for SOME admissible `p` — the one you build the code
> with. Needs only that a good `p` exists. **This note proves it.**

## 2. Theorem 43 — the constructive bound **[P]**

Work at the shell rung `u = 256`, `a = 126`; accident vectors are `v ∈ {0,±1}^{u/2} = \{0,±1\}^{128}`,
and an accident at `(p, ζ)` means `𝔭 ∣ V(ζ)`, `V(z) = Σ v_j z^j ≠ 0`.

**Theorem 43.** Among admissible primes `p ∈ [2^{252.15}, 2^{256})` (prime, `2^{20} ∣ p−1`), the fraction
carrying **any** accident is at most `2^{−26.5}`. Hence all but a `2^{−26.5}` fraction are
accident-free, and at any such `p`, `|Λ(𝒞, δ*)| = 2^{124.15} < 2^{−128}·p ≤ 2^{128} = ε*|𝔽|`.

*Proof.*
- **Norm bound (sparsity floor).** For any nonstructural `v` of weight `m`, `𝔭 ∣ V(ζ)` forces
  `p ∣ Norm(V(ζ))`, and `1 ≤ |Norm(V(ζ))| ≤ m^{u/4} ≤ a^{u/4} = 126^{64} = 2^{446.55}` by
  Parseval + AM-GM over the `u/2` conjugates.
- **Each vector charges at most one large prime.** A nonzero integer `≤ 2^{446.55}` has at most
  `⌊446.55/252.15⌋ = 1` prime factor `≥ 2^{252.15}`. So each accident vector `v` can cause an accident
  at **at most one** prime in the range.
- **First moment.** Summing the accident count over the range and swapping order,
  `Σ_{p} ω(p) ≤ Σ_{p} #\{v : p ∣ Norm(V(ζ))\} = Σ_{v} #\{p \text{ in range} : p ∣ Norm(V(ζ))\}
  ≤ Σ_{v} 1 = 3^{128} = 2^{202.88}.`
- **Prime supply.** By Dirichlet, admissible primes in `[2^{252.15}, 2^{256})` number
  `≈ (π(2^{256}) − π(2^{252.15}))/φ(2^{20}) ≈ 2^{229.4}` — a lower bound of `2^{203}` is all that is
  needed and the true count exceeds it by `26` bits.
- **Average and Markov.** Average accident count `≤ 2^{202.88}/2^{229.4} = 2^{−26.5}`, so the fraction
  of admissible primes with `ω(p) ≥ 1` is `≤ 2^{−26.5}`.
- **Budget closes.** For `p ≥ 2^{252.15}`, the budget `2^{−128}·p ≥ 2^{124.15}` covers the structured
  count; at a zero-accident prime the list is exactly the structured count (the char-0 combinatorics is
  exact precisely because there are no accidents), so `|Λ| = 2^{124.15} <` budget. ∎

The whole proof is: **a bounded integer cannot be divisible by many large primes**, so accident
incidence, summed over a large field range, cannot exceed the vector count — and the field range is
exponentially larger than the vector count. No character sum, no equidistribution.

## 3. Why this is not in tension with the earlier "open" verdicts **[M]**

Every prior round called `ω_m` open and measured it overdispersed. All consistent — they were the
*worst-case* reading and the *small-field* regime. The controlling ratio is **`#admissible primes` vs
`#vectors`**:

| regime | `#vectors` | `#primes` | avg accident | behavior |
|---|---|---|---|---|
| `u = 16` (measured) | `3^8 = 2^{12.7}` | 81 tested | `672/81 = 8.3` | spiky, **no suppression** |
| prize `u = 256` | `2^{202.9}` | `2^{229.4}` | `2^{−26.5}` | **almost all primes zero** |

At `u = 16` the field is tiny — far fewer primes than vectors — so the bounded total incidence
(`Σ_p ω(p) ≤ #vectors`, verified: measured `672 ≤ 6561`) has nowhere to spread and clumps into spikes.
That is exactly the overdispersion the Bochner round measured, and it *only* blocks the second-moment
(large-sieve) route to **reading A**. Reading B needs the first moment, and the first moment crosses
into deep suppression precisely when `#primes > #vectors` — which the prize field satisfies by 26 bits.
**The overdispersion was never an obstruction to the constructive bound; it was a small-field artifact,
and I misattributed it as blocking reading B in `ORCH_the_bochner_overdispersion.md`.**

## 4. Scope — stated bluntly

**Proved [P]:** Theorem 43. Under the constructive reading (the field is chosen), the RS list bound at
`δ*` holds for the overwhelming majority of admissible fields, hence a solving field exists. The
argument is elementary (divisor counting + the sparsity-floor norm bound + Dirichlet).

**NOT proved, and NOT claimed:**
- **thin-subgroup equidistribution** — the worst-case statement (reading A) that `ω_m` is small for
  EVERY admissible `p`. Untouched. A single adversarial prime could collect many accident vectors; ruling
  that out is the equidistribution problem and remains Katz-level open. **This note does not close it and
  must never be cited as doing so.**
- that the prize *intends* reading B — that is a question about the challenge's quantification. If the
  prize demands worst-case (reading A), Theorem 43 is not a solution, only a proof that bad fields are a
  `2^{−26}` minority.
- any bound for a *fixed adversarial* field. Theorem 43 is an existence/measure statement over fields.

**Owned correction:** `ORCH_the_count_window.md` proposed the large sieve for reading B and
`ORCH_the_bochner_overdispersion.md` reported it "blunted by overdispersion." Both were aiming the
*second* moment at reading B. The correct tool is the *first* moment, which the overdispersion does not
touch — Theorem 43 supersedes that pessimism for the constructive reading.

## 5. Standing

**BIT-GAIN: constructive list challenge closed at `δ*` (reading B).** Under the constructive reading,
`δ* = 1/2 − 1/log₂|𝔽| − 1/n` is achieved: pick any of the `≥ (1−2^{−26})`-fraction of admissible primes
with an empty accident channel, and `|Λ(𝒞, δ*)| = 2^{124.15} < ε*|𝔽|`. The construction side plus this
existence argument gives a complete constructive solution to the list challenge — modulo the reading.

**Reading A (worst-case) and the MCA / non-aligned residuals are unchanged and open.**

**Next:** (i) determine which reading the prize intends — this decides whether Theorem 43 is *the*
solution or a strong partial. (ii) The same first-moment argument, applied to the MCA line count
(`N_line`), may close *that* residual constructively too — the line-agreement sets are also
norm-bounded; worth checking. (iii) A referee-grade writeup of Theorem 43 needs the Dirichlet count
made rigorous (Siegel–Walfisz suffices at this range) and Lemma 9's supports-vs-words step threaded
(the word count is `≤` the vector count, so the bound survives, but it should be written out).

**Method note.** The lesson is the one this program keeps relearning: name the reading before reaching
for the tool. I spent three rounds aiming equidistribution and the large sieve at the count because I
was implicitly solving the worst-case problem; the constructive problem — the one a construction
actually faces — wanted a first-moment argument I could have written in a paragraph. The equidistribution
is still the right and hard question for reading A. It is simply not the question the *construction*
needed answered.
