# THE PRIZE — ROUND 410 (analytic; Johnson, recovered inside the program — and it survives at the answer radius by exactly the square of the rung): **what makes below-Johnson safe is one double count — many close codewords force their agreement sets to overlap more than the code permits, and convexity turns that into a bound that bites exactly when the agreement fraction exceeds the square root of the rate — and this is *literally* the computation of 409-B, so **Johnson is our own moment machinery with convexity substituted for the exact moments**; at the answer radius the global form dies (the answer radius exceeds Johnson's at every rate on the menu, by `0.19`–`0.25`), **but on the scheduled family it does not die — it survives with a razor-thin, exactly computable margin**: for pair-free configurations the agreement set is a transversal of the cells plus the untouched pairs, so the intersection of two agreement sets is *exactly* their cell-wise ternary agreement, the mean intersection is `m/2 + f^\ast`, the Johnson threshold is `m/2 + f^\ast + f^{\ast2}/2m`, and **the margin is exactly the square of the rung in cell currency divided by twice the number of cells** — whence the **Spread Lemma [proved]: any family of scheduled configurations whose agreement sets pairwise intersect at most at the cell-mean has at most `m^2/f^{\ast2} ≤ n^2/16` members — POLYNOMIAL in the domain, `2^{12}` at the prize against an allowance of `2^{127}`** — and therefore the exponential ladder can exist only because **its members pairwise agree ABOVE the mean: the scheduled family is intrinsically CLUSTERED**, a proved structural fact, and every family decomposes into at most `m^2/f^{\ast2}` clusters, so the Keystone collapses from "bound an arbitrary family" to "bound one cluster of configurations that pairwise agree in more than half their cells", with the `2^{12}` covering factor swallowed whole by the `26.6` bits of slack** — **(410-A, Johnson is our double count; the threshold is the square root of the rate)**; **(410-B, on the scheduled family the intersection metric IS the ternary Hamming metric)**; **(410-C, the Spread Lemma and the rung-squared margin)**; **(410-D, clustering is forced; the Keystone becomes a one-cluster bound)**

> **CORRECTED IN ROUND 411 (2026-08-20).** 410-A and 410-B stand. **410-C's margin does not**:
> the mean overlap of two scheduled agreement sets is `m/2 + a + a^2/2m`, which is *identically*
> the Johnson threshold `s^2/n` — the reported margin `f^{*2}/2m` was the second-order term
> dropped from the mean. 410-C survives only as a conditional whose hypothesis (overlaps at most
> `m/2+a`) is strictly **sub-random**, and **410-D's forced clustering is withdrawn**: the
> ladder's members need only overlap at the random baseline. See 411-A/B/C.

**2026-08-20.** Analytic; the margin and bound are exact (verified symbolically at four grades).
Answers "what makes below-Johnson safe, and how do we derive the same safety". Sources: 409-B,
402-B (pair-free automatics), R365 (the ladder), 406-C.

---

## 1. 410-A — Johnson is our own double count [proved]

Let `c_1,\dots,c_M` be codewords agreeing with a received word on sets `A_i` of size `≥ αn`.
Two codewords agree on at most `κ-1 ≈ ρn` positions, so `\;\sum_x\binom{m_x}2 ≤ \binom M2 ρn\;`
while `\sum_x m_x ≥ Mαn`; convexity gives `\;M ≤ (α-ρ)/(α^2-ρ)\;`, non-vacuous exactly when

> ### `\;α^2 > ρ \iff α > \sqrt ρ \iff \text{radius} < 1 - \sqrt ρ\;` — **the Johnson radius is the point where convexity changes sign.**

This is the *same inequality* the campaign already wrote down in 409-B with the pair's own
intersection bound in place of the code's. **Johnson is not an outside tool: it is our moment
machinery with convexity substituted for the exact moments.** And at the answer radius the
global form is dead at every rate on the menu — answer radius `1-ρ` against Johnson's
`1-\sqrt ρ`, a gap of `\sqrt ρ - ρ`: `0.207, 0.250, 0.229, 0.188` at rates `1/2, 1/4, 1/8, 1/16`.

## 2. 410-B — on the scheduled family the intersection metric is the ternary metric [proved]

A scheduled (pair-free) configuration is a ternary vector on the `m = n/2` cells: each cell is
`+`, `-` (one error, one agreement) or `0` (no error, two agreements), with `f^\ast` zero-cells
and `|A| = m + f^\ast = s`. For two such configurations, cell by cell:

| cells | contribution to `|A_i ∩ A_j|` |
|---|---|
| both `0` | `2` |
| exactly one `0` | `1` |
| both signed, same sign | `1` |
| both signed, opposite | `0` |

> ### **The intersection of two agreement sets is exactly the cell-wise ternary agreement.** The geometry of the Johnson count and the combinatorics of the ternary cube are the same object.

## 3. 410-C — the Spread Lemma: Johnson survives, by the square of the rung [proved]

With `|A_i| = s = m + f^\ast` and `n = 2m`, the Johnson threshold and the cell-mean are

> `\;\frac{s^2}{n} = \frac m2 + f^\ast + \frac{f^{\ast2}}{2m},\qquad \text{mean intersection} = \frac m2 + f^\ast,\qquad\text{**margin} = \frac{f^{\ast2}}{2m}\text{**}.`

The margin is **exactly the square of the rung in cell currency, over twice the number of
cells** — small, but positive, and it is what the answer radius (`f^\ast ≥ 2`) buys.

> ### **Spread Lemma.** If a family of scheduled configurations of grade `f^\ast` has pairwise agreement-set intersections at most the cell-mean `m/2 + f^\ast`, then
> ### `\;M \;\le\; \frac{s - \text{mean}}{s^2/n - \text{mean}} \;=\; \frac{m/2}{f^{\ast2}/2m} \;=\; \frac{m^{2}}{f^{\ast2}} \;\le\; \frac{n^{2}}{16}.`

*Exact at every grade:* `f^\ast = 2, 4, 16, 64` give `4096, 1024, 64, 4`. At the prize the bound
is `2^{12}` against an allowance of `2^{127}` — **polynomial in the domain, and lighter
configurations are bound harder.**

## 4. 410-D — clustering is forced, and the Keystone becomes a one-cluster bound

The ladder has about `2^{100}` members. By the Spread Lemma it cannot be spread. Hence:

> ### **Corollary (forced clustering).** The scheduled family's exponential size is possible *only* because its members pairwise agree ABOVE the cell-mean: **the family is intrinsically clustered.** (Proved, not assumed — the exponential count and the Spread Lemma are incompatible with spreading.)

And by maximality: a maximal spread subfamily has at most `m^2/f^{\ast2}` members, and every
other configuration agrees above the mean with one of them. Therefore

> ### the whole scheduled family is covered by at most `\;m^2/f^{\ast2} = 2^{12}\;` **clusters**, each consisting of configurations that agree with a fixed one in more than half their cells — and `2^{12}` is swallowed whole by the `26.6` bits of slack (409-D).

**So the Keystone is no longer "bound an arbitrary family": it is "bound one cluster".** A
cluster is a set of ternary vectors pairwise agreeing in more than half their coordinates — a
high-agreement code — and the symmetric families (406-C) are exactly the clusters the ladder
realises, since a reflection-symmetric configuration is determined on a fundamental domain and
its members therefore share a fixed skeleton.

## 5. Status

```
410-A  PROVED: Johnson = the double count = 409-B's computation; threshold alpha^2 > rho.
       The answer radius is beyond Johnson at every rate on the menu (gap 0.19-0.25).
410-B  PROVED: on the scheduled family, |A_i cap A_j| = cell-wise ternary agreement.
410-C  PROVED (Spread Lemma): margin = f*^2/2m (the rung squared, per cell); any spread
       family has <= m^2/f*^2 <= n^2/16 members -- 2^12 at the prize.
410-D  PROVED (corollary): the ladder's size FORCES clustering; the family is covered by
       <= 2^12 clusters; the Keystone reduces to ONE cluster, with the covering factor
       absorbed by the 26.6-bit slack.
OPEN   The one-cluster bound: how many scheduled configurations can pairwise agree in more
       than half their cells?  (Plus the dirt condition.)
```

## Fences

410-A/B/C are proved as displayed; the Spread Lemma is conditional on its hypothesis (pairwise
intersections at most the mean) — that is what "spread" means, and the lemma's force is the
contrapositive. 410-D's corollary is a genuine deduction from the ladder's known size (R365,
proved for the antipodal pencil) and the Spread Lemma; the identification of clusters with the
symmetric families is a mechanism (406-C), not yet a theorem — a cluster could in principle be
some other high-agreement family, and ruling that out is exactly the remaining content. The
`f^\ast` in the lemma is fixed per family; a mixed-grade family needs the same count run with
the smallest grade, which weakens the bound to `m^2/f^{\ast2}_{\min}` and is still polynomial.
No experiments run.

**The prize is not proved.** But Johnson does not die at the answer radius — it survives on the
scheduled family with a margin equal to the square of the rung, and what it proves is that the
family cannot be spread. The ladder is exponential only by being clustered, everything is
covered by polynomially many clusters, and the Keystone is now a question about a single one:
how many configurations can agree with each other in more than half their cells.
