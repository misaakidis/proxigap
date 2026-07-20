# The `R_3` excess is a handful of symmetry classes

*2026-07-20. Following the idea that the excess should be counted **modulo its own
symmetry**. It is: thousands of solution tuples collapse to **1–6 classes**. That
reformulates Target E as a statement about a small, possibly classifiable set —
with the honest caveat that the collapse itself is automatic and only the *count*
is content.*

---

## The reformulation

The excess `R_3(2,μ_n) − D_3(n)` carries a symmetry group: `μ_n` scaling
`(a,b) ↦ (ca,cb)`, `S_3 × S_3` on the labels, and the swap `(A,B) ↦ (B,A)` —
order `72n`. Two of these are already theorems here: the free-orbit divisibility
`n ∣ (free part)` is `Proxigap/FreeOrbit.lean`, and the stabiliser stratification
is `notes/zero_fiber_recursion.md`.

Counting orbits on multiset pairs (`experiments/targetE_excess_orbit_count.py`):

| `n` | `p` | excess (tuples) | multiset pairs | **classes** | tuples/class |
|---|---|---|---|---|---|
| 16 | 257 | 144 | 16 | **1** | 144 |
| 32 | 1217 | 4 608 | 128 | **2** | 2 304 |
| 32 | 929 | 0 | 0 | 0 | — |
| 64 | 4481 | 4 608 | 128 | **1** | 4 608 |
| 64 | 4673 | 4 608 | 128 | **1** | 4 608 |
| 128 | 16001 | 23 040 | 640 | **3** | 7 680 |
| 128 | 15233 | 50 688 | 1 408 | **6** | 8 448 |

Class sizes are `≈ 72n` (the full group), except `n = 16`'s `144`, whose
representative has repeated entries and so a large stabiliser.

Since `excess ≈ 72n · #classes` and Target E needs `excess = O(n²)`:

> **Target E ⟸ `#classes = O(n)`.** Measured: **1–6** for `n ≤ 128`.

## What a class looks like

At `n = 16, p = 257`, `ζ = 2` is a valid generator (`ord(2) = 16`), and the single
class is

    A = (0,0,9) ↦ 1 + 1 + 2⁹ = 1 + 1 − 2 = 0
    B = (1,8,8) ↦ 2 + 2⁸ + 2⁸ = 2 − 1 − 1 = 0

so `e_1(A) = e_1(B) = 0`, with `e_2 = 6` on both, and `A ≠ B` as multisets. In
`ℤ[ζ]` terms `A = 2 − ζ` and `B = −(2 − ζ)`: the pair is **antipodal at the level
of the sum**, which is why it survives — precisely the structure
`Proxigap/ConverseBase.lean` characterises, appearing now in the *excess* rather
than in the condensate.

## Honest caveat — what is and is not content

**Not content:** that the excess decomposes into orbits. It is symmetric by
construction, so this is automatic, and "excess `= 72n ×` something" is
bookkeeping.

**Content:** that the *number* of classes is `1–6` rather than `Θ(n)`. That is
what makes the reformulation useful, and it is what could fail at larger `n`.

**Also honest:** the count varies with `p` at fixed `n` (`0` and `2` at `n = 32`;
`3` and `6` at `n = 128`), so it is not a function of `n` alone; six informative
points is thin; and none of this bounds anything — it relocates Target E from
"bound `10⁴` tuples" to "bound a handful of classes".

## Why it may be worth pursuing

If the class count really is `O(1)`–`O(n^ε)`, the classes are few enough to be
**classified explicitly**, exactly as the condensate was: identify the structured
families, prove they are the only ones, count them. That is the same shape of
argument as `Condensate.lean` + `Converse.lean`, applied one level up — to the
*excess* rather than to the fiber over `0`.

The `n = 16` class already shows a recognisable mechanism (antipodal sums), which
is the kind of thing such a classification would be made of.

## The decisive test, run `[MEASURED]`

`experiments/targetE_excess_classes_large.py`, sort-based bucketing
(`C(514,3) = 22.5·10⁶` triples), several primes near `n²` per `n`, `p = 65537`
excluded as Fermat:

| `n` | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|
| classes | 1 | 0, 2 | 1, 1 | 3, 3, 6 | 3, 4 | **6, 7, 12** |
| median | 1 | 2 | 1 | 3 | 4 | **7** |

*(`n = 128` reproduced the independent small-`n` implementation exactly — 3 classes
at `p = 16001` — so the two codepaths agree.)*

**The answer is in between, and both halves matter.**

**It is not `O(1)`.** The count *grows*: fitted exponent `0.61` over `n ≥ 128`,
`0.56` over the full range — roughly `√n`. So **"a fixed handful of classes" is
wrong**, and the version of this note above overstated it.

**It is far below `Θ(n)`.** Target E needs `#classes = O(n)`; measured `≈ n^{0.6}`
leaves margin `n^{0.4}`. At `n = 512`, linear scaling from `n = 16` would predict
`32`; observed median is `7`.

**Reliability.** Small integers with real `p`-variance (`6` to `12` at `n = 512`,
a factor 2), two or three primes per `n`, six values of `n`. The exponent should
be read as "sublinear, around `√n`", not as `0.6 ± 0.05`. Given that my previous
extrapolation (`n^{1/3}`) looked clean over `16…128` and collapsed at `256…512`,
the honest claim is the *inequality* — sublinear — not the exponent.

## What survives

A **growing but sublinear** family does not kill the classification idea; it
changes what a classification must produce. The condensate itself grows —
`C(s/d₀, j/d₀)` — and is still explicitly classified, because the classification
yields a **formula**, not a list. The target here is the same shape: find the
structured families generating the excess classes and count them by formula.

What is now excluded is the easier hope: that there are finitely many classes to
enumerate once and for all.

## Follow-up: one sub-stratum classified, and `n = 16` discredited as a base case

See `notes/excess_e1zero_stratum.md`. Attempting the classification produced two
candidate laws off `n = 16`; **both are dead** — one was a tautology (`e3'/e3 ∈
μ_n` holds because `e3` is a product of three elements of `μ_n`), the other an
`n = 16` artifact.

What replaced them is a proved-and-verified statement about the `e1 = 0` locus
only: it is exactly the zero-sum triples of `μ_n`, paired by negation
`{A, −A}`. That locus is a characteristic-`p` accident (three `2^v`-th roots of
unity never sum to zero in char 0, since `3 ∤ n`), it has size `~n` when it is
nonempty at all, and it is a **small minority** of the excess — 3% at
`n = 256`, and **0% at `n = 32`**, where 2 classes exist with no `e1 = 0` fibre
at all.

So the sublinear class growth measured above lives entirely in the `e1 ≠ 0`
bulk, which is untouched. And `n = 16`, where the excess is *only* the char-`p`
contaminant, is not a valid base case for this problem — which is why the
structure read off it generalised to nothing.
