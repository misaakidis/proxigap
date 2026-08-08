# BRIEF — R305: item (4)'s criterion — quantitative shortfall or structural impossibility? And run item (7).

Committed BEFORE the round. Sixth brief under R298's remedy.

## Why this round

R302 closed route S (false at the prize, unrepairable — the estimate is already exact).
R304 closed route D (clause (b) is a non-collision witness; the hypothesis is the conclusion
restated). R304 then registered item (4) of `GALOIS.BAND.ORBIT.UNGATED` as **the only genuine
sufficient condition left in either route**, and flagged that its usual "factor 10" framing
may be wrong in a way that matters. This round settles it.

## THE ROW CONTRADICTS ITSELF, AND I HAVE CHECKED THE ARITHMETIC

The criterion (THM, `form` field verbatim):

    (q/2)*log2|F| >= phi(n)*(1 + 0.5*log2 t)  ==>  RigidPair at p

The same row says all three of these:

- **(a)** "leaving a factor of 10 — ... the largest single quantitative advance on this
  obstruction in the program" and, in `WHY_CLOSED`, "failure is quantitative, factor 10 in
  log2|F|"; and "**This is the first route in the program whose failure is a QUANTITATIVE
  SHORTFALL rather than a structural impossibility.**"
- **(b)** "the knife-edge identity q*log2|F| = n turns the criterion into 1 >= 1 + 0.5 log2 t,
  **IMPOSSIBLE FOR ANY t >= 1** BY EXACTLY THE ENTROPY OF THE DEFECT"
- **(c)** "**The 10x is not slack**"

I have re-derived the arithmetic and it favours (b)/(c):

    q*log2|F| = 4096*256 = 1,048,576 = n            EXACT at the prize
    deficit factor = 1 + 0.5*log2 t  at EVERY t:
        t=2      1.5000        t=2049   6.5004
        t=8192   7.5000        t=262128 10.0000     t=520192 10.4943

**The deficit factor is not approximately the entropy term — it IS the entropy term,
identically.** So "factor 10" and "impossible for any t >= 1" are the same number, and the
row's headline (a) appears to be false.

## THE NUANCE I EXPECT TO BE THE ACTUAL ANSWER, PRE-REGISTERED SO IT IS NOT DISCOVERED

The criterion is NOT structurally impossible in general — item (7) names five cells where it
FIRES (n=32 t=4 q=5 p=12289 at 40.8 >= 32.0, etc.), and solving for the field gives
log2|F| >= 2560 while the prize caps at 256. So the honest verdict may be neither (a) nor (b)
but a third thing:

> the criterion is a real theorem that fires at small cells; **at the prize it fails
> structurally because the prize's own parameters sit exactly on the knife edge
> q*log2|F| = n**, and no improvement in technique moves it, only a field the prize forbids.

If that is the answer, say it in those terms and CORRECT THE ROW — `WHY_CLOSED` and the
"first route whose failure is quantitative" sentence both need repair, and a THM whose own
`WHY_CLOSED` misstates its failure mode is a defect worth recording as such.

## PART TWO, AND I THINK IT IS THE MORE VALUABLE HALF: RUN ITEM (7)

Item (7) is a **registered forward prediction inside a THM row that I can find no evidence was
ever tested**:

> "the criterion first fires at n=32 t=4 q=5 p=12289 (40.8 >= 32.0), n=32 t=8 q=5 p=12289
> (40.8 >= 40.0), n=32 t=16 q=7 p=12289 (54.3 >= 48.0), n=64 t=8 q=11 p=12289 (81.5 >= 80.0),
> n=64 t=16 q=15 p=12289 (108.7 >= 96.0). In these cells non-block pairs are PROVABLY
> impossible — zero sporadics as a theorem, not as a count — and **a nonzero sporadic count
> there refutes the criterion outright.**"

These are small cells. Run them. Two outcomes, both valuable:

- **Zero sporadics at all five** — the program's only sufficient condition is confirmed where
  it fires, which is the strongest positive evidence available for the one surviving mechanism.
- **Any nonzero count** — a THM is refuted, and that is the most important single fact the
  program could learn today.

Re-derive the five firing values (40.8, 40.0, 54.3, ...) rather than trusting the row's
table; R285's arithmetic was wrong by 26x while its verdict survived, so a printed table is
not evidence. And check `q*log2|F| >= 32*(...)` etc. against the criterion as written in
`form`, not as narrated in the statement.

## Three smaller things, only if cheap

1. **Verify "the third appearance of q*log2|F| = n"** — the row claims this identity has
   killed a route at exactly the grid point three times. Name the other two or report the
   claim unsupported (R289: a carried count is a quantity).
2. **Item (6)'s falsifier "survives WITHOUT FIRING"** — 105 testable, zero violations, at
   cells where the criterion is far from satisfied. R304 has just banked that an empty check
   is not a check. Is item (6) a vacuous pass of the same kind? Say so if it is.
3. **The `NULL` field says the criterion "explains none of the 89 witnesses."** Consistent
   with the above; confirm rather than assume.

## Binding rules

R289 re-derivation (nothing in this brief's arithmetic crosses without re-derivation, INCLUDING
mine) · R296 separator · R294 widened span · R298 say-whether-you-looked · R269 absence
discipline — **an empty check is not a check**, and item (7)'s cells must be shown to CONTAIN
candidate pairs before "zero sporadics" is read as confirmation · counting law · rendering-map
law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## Failure condition

Reporting "zero sporadics found" at a cell whose candidate population was empty. That is the
exact error R304 caught in itself one round ago, and this brief hands you five chances to
repeat it.
