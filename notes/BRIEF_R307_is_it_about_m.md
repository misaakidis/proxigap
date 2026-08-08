# BRIEF — R307: is the outlier about m at all? The band swept at m = 4 and m = 8.

Committed BEFORE the round. Eighth brief under R298's remedy.

## The one thing R306 left open, in its own words

> "**'absent at m=4' is untested here** — I swept at m=6 only, so it stays carried, not
> re-derived, and it is the clause carrying the whole m-dependence reading. Span is one cell:
> a real multiplicity-corrected anomaly at one prime, with no prime class explaining it, and
> **no evidence yet that it is about m at all.**"

That is the measurement. Everything else in this brief is subordinate to it.

## What is established, and must be carried correctly

- `N_sp(64, 6, 7937) = 3`, re-derived twice by routes sharing no code path.
- Complete band swept at m=6: 65 primes `≡ 1 mod 64` in `[64, 16384]`. Poisson tail
  `1.057e−6`; **Bonferroni over 65 = 6.87e−5**. Erasing it needs 47,306 primes, 728× the band.
- **The 161× is retired.** Ratio `= N_sp/μ` with `μ ∝ p^−2`, so any nonzero `N_sp` at large `p`
  gives a large ratio. Two untested primes beat it — p=15809 at 213×, p=14657 at 183× — both
  ordinary (tails ~5e−3). **CITE THE TAIL, NEVER THE RATIO.** This binds this round too.
- `v₂(p−1)` does NOT explain it: band max is `v₂=12` at p=12289 with `N_sp=0`; nine large-p
  primes have `v₂≥8` with `N_sp=0`; both new outliers sit at `v₂=6`, the minimum. Neither
  necessary nor sufficient. Do not re-run this; it is settled.

## THE MEASUREMENT

Sweep the **same complete band** — same n=64, same 65 primes, same w — at **m = 4** and
**m = 8**, mandatory. Add m = 5 and m = 7 if affordable. Report per m: the exact `N_sp` at every
prime, the Poisson null, the per-prime tail, and the **Bonferroni-corrected** tail over the band.

**Cost is the risk and it is yours to manage.** `C(64,4) = 635k` is trivial; `C(64,6) = 7.4e7`
is done; `C(64,8) = 4.4e9` is not brute-forceable 65 times. You solved (32,16) with
meet-in-the-middle — choose the method, **state it, and prove exhaustiveness rather than
asserting it**. If m=8 is genuinely infeasible at full band, sweep a stated sub-band and say
exactly what was dropped (no silent caps).

## THE HYPOTHESIS I AM PRE-REGISTERING, AS A FORWARD PREDICTION AND NOT A FIT

`n = 2^v`. The cell that shows the anomaly is **m = 6**, which is the only one of {4,6,8} with an
**odd factor**. So:

> **H: the anomaly tracks the odd part of m, not m itself. Pure powers of two (m = 4, 8) are
> clean; m with an odd factor (6, and by extension 10, 12) is not.**

That is falsifiable in this round: **H predicts m=4 and m=8 show nothing above the corrected
threshold.** If either does, H is dead. I am stating it in advance precisely so it cannot be
fitted afterwards, and R297's over-merging control applies — if enlarging the class improves the
fit, the class was fitting.

Related banked fact the round should consult rather than rediscover: `THE_RESIDUE` §6 records
`ε` (off-multiple mass) `= 0 when d₀ | m, else 1.25–7.71`. Divisibility of m by the block size
already has measured consequences. Check whether H is that fact in a costume — if it is, say so;
that is the merge I keep making.

## THE THREE OUTCOMES, ALL COMPLETE ROUNDS

- **(a) Absent at m=4, present at m=8** — the m-dependence reading is earned and monotone-ish;
  H is REFUTED (8 is a pure power of two). Say which of the two readings survives.
- **(b) Present at m=4 as well** — it is a property of the cell or the prime, not of m. **The
  m-dependence reading retires**, and with it THE_RESIDUE's "the m-dependence showing teeth
  precisely where the residue lives." The prime anomaly itself survives and stays open.
- **(c) Present at m=6 only** — H survives its first test. Then it needs a second cell before it
  is anything: state what would falsify it next (m=10 or m=12 at the same band).

## Binding rules

R289 — every number above is carried and must be re-derived, including the 65-prime band and the
Bonferroni denominator · R294 WIDENED SPAN — one m is not a span, which is the entire reason for
this round · R297 over-merging control on H · R269 absence discipline — a clean m=4 must be shown
to have a NON-EMPTY candidate population before the zero is read as evidence · R298
say-whether-you-looked · counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED ·
BIT-GAIN.

## Failure condition

Quoting a ratio. Reporting m=8 as clean from a silently truncated sweep. And confirming H
without noting that {4,6,8} gives it exactly one discriminating data point.
