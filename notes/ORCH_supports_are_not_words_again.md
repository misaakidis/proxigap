# SUPPORTS ARE NOT WORDS — **again, and this time I walked into it after proving the lemma that
# forbids it.** The experimentalist's diagnostic eliminated my guess cleanly: at both failing cells
# every consistent subset is a genuine word and **nothing hides at lower weight** (`B₅ = B₄ = 0`), so
# the overshoot was not a level-accounting artefact of *their* argmax class. **[M-x]** That left
# theory against measurement, so I resolved it directly rather than dispatching again.
#
# I reproduced the `(4,0)` cell in exact arithmetic over all `8008` six-subsets and found the
# predicted `6`, at both fields, with an explicit witness: syndrome `c = (0,0,1,0,0,0,1,0)`, and the
# six subsets `μ₄ ∪ {x, x+8}` — the fourth roots together with one free antipodal pair. Then I solved
# for the error values:
#
# > **All six carry the SAME weight-4 error, supported on `μ₄ = {0,4,8,12}`, values
# > `(577, 192, 577, 192)` at `p = 769`. Not one of them is a level-2 word.** My `6` counted
# > *supports*; the measurement counts *words*; and Lemma 9 — which I proved myself and wrote up as
# > "every level count in this program must be a word count" — says exactly that these separate.
#
# **So the mismatch is mine, the measurement was right at both cells, and Theorem 18 survives as a
# statement about supports while my extraction of word counts from base-rung fibres does not.** The
# four cells that matched did so because there the two counts happen to coincide; the two that failed
# are precisely where a lower-weight word sits inside the stratum.
#
# One consolation that is not a coincidence: the hidden word is supported on `μ₄`, weight `4`, which
# is **level 4 at rung 16** — and the dyadic level law predicts exactly `C(4,1)/4 = 1` word there.
# **One word, found padded six ways.** The object that broke my prediction is the tower's own next
# rung, showing up where the bookkeeping was loose.

*Adjudication of `EXPT_the_two_cell_diagnostic.md` (`f2f463a`) plus my own resolution. **[M]** mine
this round, exact arithmetic; **[M-x]** theirs.*

---

## 1. WHAT THE DIAGNOSTIC ESTABLISHED

For the agent's argmax classes at `{2,6}` and `{1,5}`, at `q = 769` and `q = 2081`: every consistent
subset is a full-support level-2 word, `0` proper subsets, and the coset carries no words of weight
`5` or `4` at all. **My guess — that the missing four were misattributed to lower weight in their
count — is cleanly eliminated, not left ambiguous.** That is the outcome I said would be the more
interesting one, and it was: it forced the disagreement into the open instead of letting a plausible
story close it.

## 2. WHAT I THEN FOUND

Reproducing `(i,k) = (4,0)` independently, in `ℤ[ζ₁₆]` and then mod `p`:

- max lifts sharing a `σ₄` value: **6** (the value is `−1`, attained by `S = {j, j+4, x}` for every
  `x`, since `σ₂` of such an `S` is `−ζ^{2j}` independent of `x`);
- count over all `8008` subsets satisfying **both** level-2 conditions: **6**, in char 0 and at both
  primes;
- **error weights of those six: `4, 4, 4, 4, 4, 4`.**

The six supports are `μ₄ ∪ {x, x+8}`, all containing the same weight-4 error on `μ₄`. They are one
word, padded six ways — which is the exact shape of Lemma 9's separation
(`N = Σ_e C(u−w_e, a−w_e)`, here a single `e` with `w_e = 4`).

## 3. THE ERROR, OWNED

Three rounds ago I proved Lemma 9 (supports and words separate: `N = C(u−1,a−1) = 3003` against
`Λ = 1` for an evaluation syndrome), listed as consequence (iii) "**every level count in this program
must be a word count**", and wrote it down specifically "so that no future round quietly substitutes
an incidence count". Two rounds later I predicted word counts from base-rung *fibre sizes*, which are
support counts. **The failure mode I had named is the one I then committed.** Both mismatched cells
are exactly the cells where a lower-weight word sits inside the stratum, which is the only place the
substitution is visible.

**What survives:** Theorem 18's parity law (nine zeros for nine, and it is a statement about whether
lifts satisfy the minor — support-level, unaffected); the identification of interior strata as lifted
structure, which is what explains `q`-invariance; and the reading that the product pin is the ratio
with the largest base fibre. **What does not survive:** any claim that base-rung fibre sizes predict
measured level-2 counts. Where they agreed, they agreed because no sub-weight word intervened.

## 4. Standing

**BIT-GAIN 0.0000.** No banked bound moves; `δ*` is untouched (the interior maximum is unchanged and
still below the boundary `7`).

**Owned:** the mismatch, in full — it is mine, not the measurement's; the repeat of a failure mode I
had myself documented; the correction that Theorem 18 predicts support counts and not word counts.

**Not claimed:** a corrected formula for interior *word* counts — converting supports to words needs
the weight spectrum of each stratum, which I have not derived; the two cells now have an explanation
but not a prediction.

**Dispatched:** the `u = 32` interior parity scan, unchanged and still the right next measurement,
with one amendment to its registered predictions in light of this round: **the parity law (zero at
`i ≢ k (mod 2)`) stands as stated, but I am registering no numeric prediction for the nonzero
counts** — only that they be `q`-invariant and strictly below `715`. Their reusable lesson from this
round is adopted too: locate the argmax with the scanner first, then do the per-subset work once, and
please report the **error-weight split** alongside every nonzero count from now on, so that supports
and words are never again conflated in this program's data.
