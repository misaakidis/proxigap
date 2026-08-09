# The falsifier search: exhaustive, every family NON-COSET, and the result is
# NULL because the test has no power at any scale that can be exhausted

*My own work, completing the search begun in `ORCH_falsifier_hunt.md`.
Script: `experiments/orch_noncoset_family_search.py`. Exhaustive over every
received word at three cells.*

## 1. What the search returned

Exhaustive over all `p^n` received words, maximising the list at each radius and
classifying the extremal family as coset-derived (every agreement set a union of cosets of one
nontrivial subgroup of `μ_n`) or not:

| cell | j | δ | max list | classification |
|---|---|---|---|---|
| (6,7,k=3) | 2 | 0.3333 | 3 | NON-COSET |
| (6,7,k=3) | 3 | 0.5000 | 20 | NON-COSET |
| (6,7,k=3) | 4 | 0.6667 | 91 | NON-COSET |
| (6,7,k=3) | 5 | 0.8333 | 209 | NON-COSET |
| (6,7,k=2) | 3–5 | — | 4, 15, 37 | NON-COSET |
| (4,5,k=2) | 2–3 | — | 6, 17 | NON-COSET |

Read naively this says **"non-coset families exist at every radius"** — which would be the
registered falsifier. **It is not, and reporting it as one would be wrong.**

## 2. Why it is null: the test has no power

Against the generic expectation `E = p^k · Vol(j) / p^n`:

| cell | j | `E[list]` | max | **max/E** |
|---|---|---|---|---|
| (6,7,3) | 2 | 1.68 | 3 | **1.78** |
| (6,7,3) | 3 | 14.28 | 20 | **1.40** |
| (6,7,3) | 4 | 70.95 | 91 | **1.28** |
| (6,7,3) | 5 | 206.98 | 209 | **1.01** |
| (6,7,2) | 3 | 2.04 | 4 | 1.96 |
| (4,5,2) | 2 | 4.52 | 6 | 1.33 |

> **Every "extremal" family is within a factor of 2 of the mean.** These are generic
> fluctuations, not structured obstructions. Of course they are not coset-derived — a random
> handful of codewords never is. The classifier is reading noise.

For contrast: **at the prize the coset family beats the mean by `2^123.17 / 2^{−10.3} = 2^133.5`**,
i.e. more than `10^40`. Nothing at these scales is remotely in that regime.

## 3. And brute force cannot reach the regime, at any scale

Exhaustive search needs `p^n` received words enumerable. With `p ≡ 1 mod n` required, the options
are essentially `n ≤ 6` — `n = 8` already needs `p = 17` and `17^8 = 7×10^9` words. But a coset
family built from `m` cosets has size on the order of `C(m, m/2)`, and at `n ≤ 6` there are at most
6 cosets, giving `C(6,3) = 20` — **the same order as the generic list of 14.**

> **At every cell that can be exhausted, the largest possible coset family and the generic
> fluctuation are the same size. There is no separation to detect.** The obstruction the prize
> turns on is invisible below the scale at which enumeration dies, so **the falsifier question
> cannot be settled by brute force at any feasible size.**

That is the round's real content, and it is a statement about method: this particular hunt must be
analytic or constructive, never computational.

## 4. Standing

**BIT-GAIN 0.0000.** No falsifier found and none excluded.

**The result is recorded as NULL, not as a falsifier**, and the reason is stated: the classifier
works, the regime is wrong. This extends the program's `R269` discipline — *"an empty check is not
a check"* — in the other direction: **a positive result with no power is not a result either.** The
raw output of this search would read as a discovery to anyone who did not compute `max/E` first.

**What would give the test power:** a cell where a structured family provably dominates the generic
count. From §3 that requires more cosets than a searchable `n` provides, so the next honest step is
not a bigger search but an attempt to *construct* a family beating `C(127,64)` by the 28× the
margin allows — which is exactly the analytic problem `ORCH_falsifier_hunt.md` §1 identified.
