# R309 — yes, and it was already banked: the pre-registered kill fires

Brief: `notes/BRIEF_R309_has_condensation_been_observed.md`, committed at edf8012 **before** the round.
Experiment: `experiments/r309_condensation_audit.py` (+ `_out.txt`).

## Answer: outcome (a), decisively. This round is a RETRIEVAL.

**The brief pre-registers "this may already be answered and I may be about to make my seventh
premise error." It fires.** The question is answered in **three** rows whose IDs literally begin
`CONDENSATION.CONFIRMED`, and the check the brief names first — R149 — is one of them.

| row | what it measured |
|---|---|
| `SECOND.MOMENT.ROUTE.IS.CIRCULAR` (R85) | *"actual sporadic count N = 0 while the annealed E[N] = 327.2, 73.3, 43.4 at (n,q,t,p) = (16,1,4,2753), (32,2,4,3169), (32,3,4,257)"* |
| `CONDENSATION.CONFIRMED.COUNT.CRASHES.TO.EXACTLY.ZERO...` (R112) | crash to exactly 0 at E = 9.86, 4200, 866 across (16,8), (32,8), (64,4) |
| `CONDENSATION.CONFIRMED.AT.FOUR.N...` (R149) | **four** n — 16, 32, 64, 128 — *"THE TRUE COUNT REACHES ZERO WHILE THE ANNEALED PREDICTION IS STILL FOUR TO FIVE FIGURES"*, last nonzero at log₂E = 4.47, 13.17, 10.90, 14.31 |

**On the brief's second retrieval item:** R293's "condensation is FORCED by the cutoff theorem"
means **logically implied**, not empirically observed — R293's own words are that the zero-fraction
*"is EXACTLY 1 − (ledger primes in W)/(admissible in W), reproducing the measured column to the
digit from the ledger alone"*. But that does **not** make the observation vacuous, because R149/R112
measured N = 0 at primes **below** the cutoff too (§3 below). Both readings are needed and the
brief was right that the distinction is the whole round.

## 1. Objects fixed first (three prior conflations)

This is the **collision** thread (n,t,q) = (16,4,1), not the (n,m,w) fibre thread.
**N(p)** = ordered disjoint pairs whose q=1 ledger value is divisible by p — not Λ_max, not N_sp.
**Two candidate E's:** E_ann = M/p^q (R85/R13 annealed, the one harith's second clause is stated
in) and E_val = V/p^q (R284's corrected union-bound count).

Reproduced from scratch: **900,900 ordered disjoint pairs, 420 block, M = 900,480, V = 283,
M/V = 3,182× = 11.64 bits, P_max = 15,761.** All four match R284/R292/R301's banked values.

## 2. The instance, verified from scratch

**p = 2753** (prime, ≡ 1 mod 16): **N = 0** and **E_ann = 900480/2753 = 327.09**, reproducing R85's
327.2. **VERIFIED: N = 0 AND E[N] > 1.**

## 3. The definitional disagreement — and it lands on the headline instance

The brief asks for one cell where two candidate definitions disagree. **It is the headline instance
itself, and they disagree across 1:**

> E_ann(2753) = 900480/2753 = **327.09 > 1** → non-trivial
> E_val(2753) = 283/2753 = **0.1028 < 1** → trivial

Both numbers are R284's own, reproduced exactly. **Whether the corpus's headline condensation
instance counts as non-trivial depends entirely on which first moment is meant.** harith's second
clause is the **annealed** one, so the answer to the question *as posed* is YES.

## 4. The four quadrants at this cell

| quadrant | count |
|---|---|
| E_ann > 1, **N = 0** — non-trivial instances | **8,783** |
| E_ann > 1, N > 0 — heuristic working normally | 101 |

**Smallest non-trivial instance: p = 2,753 — exactly R85's named one.** And the split that answers
the brief's deeper worry:

- **8,658** sit **above** P_max = 15,761 — these *are* finiteness (R247's cutoff forces N = 0).
- **125** sit **below** P_max — inside the populated range, where **the cutoff gives nothing.**
  R85's p = 2753 is one of them.

**So the phenomenon has been observed in the form that is not reducible to finiteness.** The
brief's worry is real for 8,658 of the instances and false for 125 of them.

**Power (the brief's named failure mode):** moot, since (a) fired — but recorded anyway. The swept
population is 8,884 admissible primes with E_ann > 1, of which **101 have N > 0**, so the design
discriminates and would have shown (b) had (b) been true. This is *not* the m=4 error.

## 5. The correction that matters more than the answer

**The instances exist AND the corpus has already explained them.**

> required at p = 2753: **8.35 bits** of suppression. Supplied by pair-to-value multiplicity:
> **11.64 bits.** The multiplicity alone accounts for the whole observed condensation, with 3.28
> bits to spare.

That is R284(d) verbatim. **What has been observed is OVERCOUNTING** — the annealed model counts
*pairs* where the arithmetic event is a *value*, at 3,182× here. And the corpus has already priced
that mechanism at the prize twice: **R287** (V ~ M^0.578, a constant fraction of the bits, does not
grow into the gap) and **R288** (belongs to the weaker framing — **0 of 60,906 bits owned**).

## Verdict

- **(a) fires.** Non-trivial instances exist: 8,783 at this cell alone, 125 of them not explained by
  the cutoff, smallest p = 2,753, at four values of n across the corpus.
- **The posture does NOT invert** toward hunting a counterexample.
- **But neither is there an unexplained mechanism to point at.** Condensation has been observed
  exactly where overcounting suffices to explain it, and overcounting has been priced at zero for
  the prize. The brief's instinct was pointed at the right gap; the gap is not "never observed", it
  is **"observed and already accounted for by a mechanism that does not scale."**
- **Smallest cell where harith is a real claim:** (16,4) q=1 at p = 2753 — and it is a real claim
  there only under the annealed E, which R284 has already graded the overcounting one.

## Register

- I did **not** re-run R112's or R149's cells (16,8), (32,8), (64,4), (128,·). Their headline is
  taken from the ledger as retrieval, with R149's own audit note that it re-derived every figure
  from raw per-prime data. Only (16,4) q=1 was re-verified here from scratch.
- R149's caveat travels: **the zero is not absorbing at n = 16** (N = 688, 128, 0, 32, 0, …), so
  there is no measured threshold p*, only a transition region.
- **Dependence on R310: none.** Different object (R308's third species).
