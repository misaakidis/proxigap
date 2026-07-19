# The vacuity harness: mechanising the failure that kept recurring

*2026-07-20. Across two days and both tracks the same measurement failure
occurred at least seven times. Writing "check informativeness" in a note did not
prevent it — the rule was violated within hours of being written, repeatedly. So
it is now enforced by `experiments/vacuity.py`.*

## The failure, and its instances

Every one is the same shape: **a check that could not have failed.**

| # | instance | what happened |
|---|---|---|
| 1 | `w ≥ 4` converse rows | both sides empty; `if A or B` printed nothing; "MISMATCHES: none" read as validating the second induction step, which had never been tested |
| 2 | `s = 24` rows | the vanishing test is only *sufficient* off 2-powers, so the comparison was against a stronger statement |
| 3 | P1 stabiliser census | the dangerous stratum `1 < e ≤ w` was unpopulated at those parameters; "no counterexample" carried no information. Falsified later with 80,736 counterexamples |
| 4 | `i = 1` rows | guard `p % i == 0` is *always true* for `i = 1`; every `i=1` row vanished, **including the calibration case**, and the run reported a prediction had failed — untested |
| 5 | `p = 64753` | composite (`13·17·293`), passed a `(p−1) % 4` filter, produced garbage |
| 6 | `δ_N = −1` points | no off-diagonal solution admits *any* sign completion, so `δ_N ≤ 0` holds vacuously — 2 of 4 accessible points |
| 7 | `fold_moment_recursion.md` §20.1 | *"Round 6 is VACUOUS — a fourth tautology class"* — the other track, independently |

Instances 1–5 are mine; 6 is in the corpus's evidence base; 7 the other track
found in its own. This is **endemic to the problem**, not a discipline lapse:
the accessible parameter ranges are mostly trivial corners (`§12.3`'s barrier
says so structurally), so an under-designed check lands in one by default.

## What the harness enforces

1. **A calibration case is mandatory.** No `H.expect(...)` → `INVALID`.
2. **A calibration that is *absent from the output* is fatal** — that is
   instance 4, where a filter removed the control and nobody noticed.
3. **Every row declares informative/vacuous** via a predicate the author writes.
   Zero informative rows → `VACUOUS`, which is **not** pass.
4. **Stratum-level vacuity is fatal by default.** This was added *because the
   retrofit below caught the harness itself missing instance 1*: the run passes
   globally (15 informative rows) while the `w=4`, `w=5` slices are empty — and
   the claim lived in those slices. Opt out only deliberately.
5. **Dropped configurations are logged**, never silently skipped
   (`C(64,8) ≈ 4.4·10⁹`, `C(32,16) ≈ 6·10⁸` both bit earlier).
6. **Nonzero exit status** on INVALID/VACUOUS, so `python3 run.py && git commit`
   cannot commit a vacuous result. *(This one is not hypothetical: `c23bace`'s
   message described note edits that never applied, because a failing heredoc
   was followed by an unchained `git commit`.)*

## Validation

`experiments/vacuity_selftest.py` — each historical failure mode, reduced, must
be **caught**; and the suite asserts every distinct failure path was exercised,
so the self-test cannot itself be vacuous. **10/10 paths exercised and caught.**

`experiments/vacuity_retrofit_converse.py` — replays instance 1's *exact*
original configuration. Result:

    VERDICT: VACUOUS STRATA -- ['w=4', 'w=5'] have zero informative rows.
      w=1: 9/18 informative
      w=2: 3/18 informative
      w=3: 3/18 informative
      w=4: 0/18 informative   <-- ENTIRE w SLICE VACUOUS
      w=5: 0/18 informative   <-- ENTIRE w SLICE VACUOUS
    exit code 4

The original run printed "MISMATCHES: none" for this. The per-`w` informative
counts are the line that was missing.

## Scope

This catches *vacuity*, not *wrongness*. It would not have caught today's other
recurring error — computing something correct about object `X` and reporting it
as a fact about object `Y` (`N_j` vs `𝓕_j`; char-0 vs 𝔽_p; Sol-total vs
Sol-non-diagonal). That failure mode needs a different discipline: **name the
object at the point of computation, not at the point of write-up.** Not
mechanised here, and I do not currently see how to mechanise it.

---

## Appendix: mechanical scan of the 250 existing scripts

Delegated to a Haiku subagent with a strictly mechanical brief (five patterns,
each requiring `file:line` + concrete evidence; no mathematical judgment; no file
modification). **Every claim was then verified independently.** The verification
mattered:

| pattern | agent | verified truth |
|---|---|---|
| A composite in a prime list | 0 | **0 ✓** (checked every `PRIMES`-named list with `isprime`) |
| B always-true guard | 0 | **0 ✓** (the 3 greps are *documentation of* the bug, not instances) |
| C suppressed empty rows | 0 | **✗ WRONG — 6 real hits** |
| D infeasible enumeration | 0 | **0 ✓** for literal arguments (variable-argument cases uncovered by either scan) |
| E conclusion that cannot fail | 7 | real, but ≥1 misfiled path (`notes/` for a file in `experiments/`) |

### The pattern-C hits the scan missed

    experiments/converse_condensate_verify.py:37   if A or B:
    experiments/zero_fiber_recursion.py:54         if o or pr:
    experiments/fold_moment_recursion6.py:238      if rows:
    experiments/fold_moment_recursion7.py:242      if rows:
    experiments/fold_moment_recursion15.py:209     if rows:
    experiments/delta_N_exact.py:142               if rows:

The first is the canonical instance, **quoted verbatim in the agent's own brief**,
and it was still missed.

**The four `if rows:` hits are in the `δ_N` line** (`d808fdd`, rounds 15–16 and
the exact enumeration). That is the same row-suppression shape, in the evidence
base whose §20.1 already records a tautology class, and whose `δ_N` points I
separately found to be 2-of-4 vacuous (`delta_N_char_attempt.md` §4). Worth the
other track's attention: a suppressed row there is invisible in exactly the
regime where `δ_N` carries no information.

### On the delegation

Net roughly break-even, and only positive *because* it was verified. The agent
confirmed three zeros correctly — genuine value, since those were 250-file
arithmetic checks I'd otherwise have run myself — but missed the pattern with the
most instances, including its own worked example. Verification cost four tool
calls, comparable to doing the scan directly.

**Lesson for future delegation here:** a subagent reporting *zero hits* is itself
a check that cannot fail, and must be treated exactly like a vacuous measurement
— independently reproduced, not accepted. The brief's "a false positive costs
more than a miss" instruction plausibly encouraged the under-reporting; for
recall-critical scans the incentive should be reversed.
