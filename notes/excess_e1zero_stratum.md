# The `e1 = 0` stratum of the R_3 excess is exactly the zero-sum triples

Status: **one sub-stratum classified (proved + verified on 8 informative rows).
Two earlier candidate laws refuted, one of them as a tautology.  The bulk of the
excess remains unclassified.**

Script: `experiments/excess_negation_law.py` (harnessed, PASS on 8 informative
rows, all five `n`-strata informative).

## What was being attempted

`notes/targetE_excess_classes.md` records that the R_3 excess -- the degenerate
fibres `(e1,e2)` of the cubic pencil carrying >= 2 fully-split triples from
`mu_n` -- collapses to very few symmetry classes (1-12 across `n = 16..512`),
growing like `n^{0.6}`: sublinear, not `O(1)`.  The plan was to classify the
classes explicitly, on the model of `Condensate.lean` + `Converse.lean`: not to
list them, but to produce a formula.

A first pass at `n = 16, p = 257` produced two candidate laws.  Both are dead.

## L1 was a tautology

> `lam := e3'/e3` lies in `mu_n`.

Observed in 448/448 degenerate fibres, across every `n` tested.  It is true
because `e3` is a product of three elements of `mu_n`, hence lies in `mu_n`; so
does `e3'`; so does the ratio.  **A test of L1 cannot fail.**  This is precisely
the failure mode `experiments/vacuity.py` exists to catch, and it went uncaught
for a full round because the quantity was *computed* rather than *asserted* --
the harness sees rows, not the reason a row is guaranteed.  L1 is now an
`assert` in the script and contributes no informative row.

What is *not* tautological is which element of `mu_n` the ratio is.  That turns
out to be `p`-dependent, not `n`-dependent: at `n = 64`, `ord(lam) = 32` for
`p = 4481` but `16` for `p = 4673` and `8` for `p = 4801`.  So `ord(lam)` is not
an invariant of `n` and cannot carry a classification on its own.  (Finding this
needed several primes per `n`; one prime per `n` cannot separate an `n`-law from
a `p`-accident, and the first pass used one.)

## L2 was an `n = 16` artifact

> Every degenerate fibre has `e1 = 0`, with the two triples related by multiset
> negation, `B = -A`.

True for all 8 fibres at `n = 16, p = 257`.  **False at `n = 32` and at
`n = 64`**, where *no* degenerate fibre has `e1 = 0` for most primes.  It is
carried as a known-negative control (`H.expect(..., ok=False)`) so the
refutation stays on the record.

## What survives: Theorem T

Restricting L2 to the `e1 = 0` locus and reading it as a biconditional gives a
statement that is half trivial, half true, and fully accounted for:

> **T.**  `#{degenerate fibres with e1 = 0}  =  #{zero-sum triples from mu_n} / 2`,
> and each such fibre is exactly a pair `{A, -A}`.

*Proof of `<=`.*  If `e1(A) = 0` then `e1(-A) = -e1(A) = 0` and
`e2(-A) = e2(A)`, so `A` and `-A` share a fibre; and `-A != A`, because negation
is a fixed-point-free involution on `mu_n` and a 3-element multiset cannot be
permuted by it (3 is odd, so some element would need `-a = a`).  So every
zero-sum triple lies in a degenerate fibre, in pairs.  **`=>` -- that nothing
else appears in the `e1 = 0` locus -- is the measured half**, and holds exactly
(not merely in aggregate counts: negation-closure is checked per fibre) in all
19 rows, including fibres of size > 2.

## The consequence, and why it is only a sub-stratum

`e1 = 0` means three `n`-th roots of unity sum to zero.  **In characteristic 0
there are none**: that forces `{z, wz, w^2 z}` with `w` a primitive cube root,
needing `3 | n`, and here `n` is a power of 2.  So the entire `e1 = 0` stratum
is a char-`p` accident -- the same phenomenon `Converse.lean` handles at the
level of vanishing sums, one degree up.

Counting them needs no triple enumeration: dividing by the first entry, a
zero-sum triple is a `mu_n`-scaling of `(1, x, y)` with `1 + x + y = 0`, so it
suffices to count `x in mu_n` with `-(1+x) in mu_n`.  Heuristically there are
`~ n^2/p = O(1)` such `x` in the regime `n ~ sqrt p`, which is exactly the
observed behaviour: about half the primes admit a full orbit and the rest admit
none at all.  Measured (`x`-count -> zero-sum triples -> `e1=0` fibres):

| `n` | `p` | `x`-count | zero-sum triples | `e1=0` fibres | all degenerate fibres |
|---|---|---|---|---|---|
| 16 | 257 | 3 | 16 | 8 | 8 |
| 16 | 241, 337, 353 | 0 | 0 | 0 | 0, 16, 0 |
| 32 | 929, 1153, 1217, 1249 | 0 | 0 | 0 | 0, 0, 64, 32 |
| 64 | 7937 | 12 | 128 | 64 | 1088 |
| 64 | 14657 | 6 | 64 | 32 | 160 |
| 64 | 15809 | 6 | 64 | 32 | 224 |
| 128 | 15233 | 6 | 128 | 64 | 704 |
| 128 | 16001 | 6 | 128 | 64 | 320 |
| 256 | 65537 | 9 | 512 | 256 | 7680 |

**The classified stratum is a small minority of the excess** -- 3% at
`n = 256, p = 65537`, 6% at `n = 64, p = 7937`, 20% at `n = 128, p = 16001`, and
0% at `n = 32` entirely.  So T does not classify the excess; it removes a
char-`p` contaminant from it, and identifies that contaminant as an object we
already have theory for.

## Where this leaves the classification

The bulk of the excess is `e1 != 0`, and it is untouched.  Note that the
sublinear class growth reported in `targetE_excess_classes.md` lives there:
`n = 32` has 2 classes with *zero* `e1 = 0` fibres, so the growth is not driven
by the stratum classified here.

The one transferable lesson is negative and worth keeping: at `n = 16` the
excess consists *only* of the char-`p` contaminant, which is why the `n = 16`
structure was so clean and why it generalised to nothing.  `n = 16` is not a
base case for this problem.

## Harness bug found and fixed

`Harness.report` counted a row declared via `expect(ok=False)` among the genuine
failures, so any run carrying a known-negative control verdicted FAIL regardless
of its real rows -- i.e. the calibration documented as the strongest available
was unusable.  Fixed in `vacuity.py`; two self-test paths added
(`known-negative-does-not-sink`, `known-negative-stopped-detecting`), 12/12.
