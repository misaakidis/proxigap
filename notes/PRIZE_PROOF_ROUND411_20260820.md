# THE PRIZE — ROUND 411 (analytic; the honest answer, with a correction: **the program did NOT get Johnson security at capacity — capacity is exactly where the second moment goes blind, and that is the theorem**): **pushing round 410 one step further collapses its margin: the expected intersection of two scheduled agreement sets is `\;m/2 + a + a^2/2m\;`, which is *identically* the Johnson threshold `s^2/n` — R410-C plugged in the mean **minus** its own second-order term, so its `f^{\ast2}/2m` "margin" was that dropped term and is **not a margin at all** (410-C survives only as a conditional whose hypothesis is *sub-random*, and 410-D's forced-clustering corollary is **withdrawn**); the correct and much better statement is a clean identification of what Johnson is: for random sets of the given size the expected overlap is exactly `s^2/n`, so the double count is **always critical by itself** and Johnson bites only because the CODE forces overlaps below that baseline (`≤ ρn`), which happens exactly when `ρn < s^2/n`, i.e. exactly below `1-\sqrt ρ` — **the Johnson radius is where the code's own agreement bound crosses the random-overlap baseline**; at capacity the code's bound is far above the baseline, so the second moment is *blind* — it forbids nothing — and therefore **no counting argument, Johnson's or ours, can give security at capacity**; the program's security at capacity is not Johnson-shaped at all and never was: it comes from the algebra — the collapse (one witness certifies one challenge), the two-species theorem (the norm identity), and the fold descent — every step of which is a subtraction, not a count; and this finally explains the campaign's whole shape in one sentence: **below Johnson, distance beats counting; at capacity, only identities do*** — **(411-A, the identity: mean = threshold, exactly, at every grade and rate)**; **(411-B, what Johnson really is: a crossing, not a phenomenon)**; **(411-C, the correction to R410)**; **(411-D, why the program's route is forced, and what it actually used at capacity)**

**2026-08-20.** Analytic; the identity is symbolic and exact. Answers "how did our program give
the Johnson security at capacity?" — by *not* doing so, and the reason is a theorem. Sources:
410, 409-B, 402-A, 408.

---

## 1. 411-A — the identity: the structured mean *is* the threshold [proved]

For the scheduled (pair-free) family at rung `a` on `m` cells, each configuration has `a`
untouched cells (two agreements) and `m-a` signed cells (one agreement), so `|A| = m + a = s`
with `n = 2m`. Cell by cell, for two independent configurations,

> `\;\mathbb E\,\bigl|A_i ∩ A_j\bigr| \;=\; m\Bigl[2q^2 + 2q(1-q) + \tfrac{(1-q)^2}{2}\Bigr] \;=\; \frac m2 + a + \frac{a^2}{2m},\qquad q = \frac am,`

and the Johnson threshold is `\;s^2/n = (m+a)^2/2m = \frac m2 + a + \frac{a^2}{2m}`. **These are
identically equal.**

> ### The scheduled family's agreement sets overlap *exactly* as random sets of the same size do. The cell structure introduces no correlation of its own, at any grade or rate.

## 2. 411-B — what the Johnson bound actually is [proved]

The double count `\;M ≤ (s-λ)/(s^2/n - λ)\;` is non-vacuous only when `λ < s^2/n`. For random
sets of size `s` the expected overlap is exactly `s^2/n`, so **by itself the count is always
critical: it forbids nothing.** Johnson bites for one reason only — the *code* caps overlaps at
its own agreement bound `ρn`, and

> ### `\;ρn < \dfrac{s^2}{n} \iff ρ < α^2 \iff α > \sqrt ρ \iff \text{radius} < 1-\sqrt ρ.`

**The Johnson radius is not a phenomenon; it is a crossing** — the point where the code's
pairwise-agreement bound drops below the random-overlap baseline. Below it, codewords are forced
to overlap *less than chance*, and that sub-randomness is precisely what the count converts into
a list bound. Above it — and capacity is far above it — the code permits overlaps well beyond
chance, and **the second moment is blind**.

## 3. 411-C — correction to round 410 [owned]

R410-C computed the mean as `m/2 + f^\ast`, dropping the term `a^2/2m`, and then reported that
same dropped term as the "margin". With the identity of 411-A:

* **410-C stands only as a conditional**: *if* a family's pairwise overlaps are at most
  `m/2 + a` — that is, strictly **below** the random baseline — then it has at most `m^2/a^2`
  members. True, and still worth stating; but its hypothesis is a *sub-randomness* assumption,
  not something the structure supplies.
* **410-D is withdrawn.** "The ladder cannot be spread, hence the family is clustered" was
  deduced from a margin that does not exist; the ladder's members need only overlap at the
  random baseline, which is automatic. There is no forced clustering, and no covering by `2^{12}`
  clusters. *(Notice added to R410.)*
* 410-A and 410-B stand: Johnson *is* our double count, and on the scheduled family the overlap
  *is* the cell-wise ternary agreement — the latter is what made 411-A computable.

## 4. 411-D — so what did the program use at capacity?

Nothing that counts. Every step of the safety chain that survives at capacity is an identity or a
subtraction:

| step | mechanism | counting used? |
|---|---|---|
| collapse | one witness certifies one challenge (subtraction) | no |
| voted channel, vote cap | a codeword cannot have more zeros than its degree | no |
| cylinders are votes | two substitutions in a determinant | no |
| two species | the norm identity `word × antipodal twist` | no |
| squared alphabet, window currency | subtraction over a bigger alphabet | no |
| rung halving, descent | the fold, a linear isomorphism | no |
| moments | the group turns sums over windows into resultants | closed forms, not densities |

> ### **Below the Johnson radius, distance beats counting. At capacity, only identities do.** That is why the campaign's chain is a sequence of subtractions and identities with no combinatorial estimate anywhere — not a stylistic choice but the only available route, now proved twice over: intersection counting is vacuous at every rate (409-B), and the second moment is exactly blind at capacity (411-A/B).

The remaining Keystone must therefore be an algebraic statement about the scheduled family — a
property of the ternary configurations that no counting will supply — and the two candidate
mechanisms the program owns are exactly the two it has used everywhere else: the subtraction
lemma applied to configurations (which forbids near-identical ones), and the norm identity
(which characterises the family in the first place).

## 5. Status

```
411-A  PROVED (symbolic, exact): scheduled mean overlap = m/2 + a + a^2/2m = s^2/n, identically.
       The structure is exactly uncorrelated; no margin exists.
411-B  PROVED: the Johnson radius is the crossing of the code's agreement bound with the
       random baseline; above it the second moment forbids nothing.
411-C  CORRECTION: 410-C survives as a conditional (sub-random hypothesis); 410-D WITHDRAWN.
411-D  CONSEQUENCE: no counting argument can give capacity security; the program's chain is
       identities and subtractions throughout, which is now a forced conclusion.
OPEN   The Keystone (an algebraic statement about the scheduled family) and the dirt.
```

## Fences

411-A is an exact symbolic identity under the uniform model on the scheduled family (independent
uniform choice of untouched cells and signs); it says the *expected* overlap equals the
threshold, hence that no margin is available on average — it does not preclude a *particular*
family having sub-random overlaps, which is exactly 410-C's conditional. 411-B's statement about
Johnson is standard once written this way; the novelty is only the framing. 411-D is an argument
about what the surviving steps use, not a proof that no counting argument of any other shape
could exist — but combined with 409-B it is as close to that as the ledger can honestly get.
No experiments run.

**The prize is not proved.** And the answer to the question is a correction: the program never
obtained Johnson-type security at capacity, because at capacity the second moment is exactly
blind — that is what capacity *means* in this language. What the program obtained instead is
security from identities: one witness certifies one challenge, a word times its antipodal twist
splits the world in two, and the fold carries everything down a tower. Counting was never going
to work, and now we know precisely why.
