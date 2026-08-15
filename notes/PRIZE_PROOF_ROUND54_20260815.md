# THE PRIZE, RIGOROUSLY — ROUND 54: the timeline's method entries, and why the refinement question was ill-posed
**2026-08-15.** Source re-read: *Timeline of crystallography*, this time for its **method and
instrument** entries rather than its discoveries. Four map onto open items; one names the pathology
of R53; and applying that one honestly shows the question R53 and I were asking was **not well
posed**.

---

## 1. Four method entries, mapped

| entry | what it does | here |
|---|---|---|
| **1916 Debye & Scherrer** — powder diffraction | measure a randomly oriented ensemble; each reflection appears as a ring, and reflections at equal `d`-spacing **overlap and cannot be separated** | **R-A is peak overlap.** Rows at the same fold level are Galois conjugates `x_u = σ_u(x_1)`, so they impose *one* characteristic-zero condition between them — they are unresolvable, exactly as overlapping reflections are |
| **1922 Wyckoff** — positions permitted by symmetry | classify sites by their site symmetry: special positions versus the general position | **R-X's strata.** A configuration on a "special position" is a pullback from some tower level; the general position is the primitive stratum |
| **1922 Darwin** — mosaicity, imperfect crystals | a real crystal is a mosaic of misoriented blocks; perfect crystals suffer **extinction**, mosaic ones do not | **no analogue, and that is worth stating.** Our scattering is exactly the character sum — no multiple scattering, no extinction, no absorption. The structure factor is exact and none of the usual intensity corrections exist |
| **1963 Waser** — restrained least squares | when the data do not determine a parameter, restrain it toward its expected value rather than let the fit run away | **names R53's pathology exactly** — see §2 |

**The peak-overlap identification is the useful one.** It explains R45's law in a sentence: a band's
characteristic-zero strength is the number of **resolvable** peaks it contains, not the number of
reflections. The contiguous band `[1,w]` wins because it contains `2^ℓ` for every `ℓ ≤ log₂w` and so
hits every resolvable line, while a set of `w` odd rows is `w` reflections that all overlap into one.

## 2. Waser names the pathology — but is not the fix

R53 found: *"you cannot refine a site's occupancy using data in which the site is absent"*, with the
free fit running away to `0.098` and `0.354`. That is precisely the failure Waser's restrained least
squares was introduced for in 1963.

**I applied it, and applying it honestly shows it does not fit this case.** A restraint stabilises a
parameter *within one refinement* against one specimen. Our problem is different: we were **pooling
across specimens in which the phase is absent**. Adding a restraint only trades a meaningless zero
for a meaningless prior — my first attempt chose the restraint weight so as to produce a preset data
weight, which is circular, and no principled choice rescues the pooled fit.

> **The correct treatment is multi-phase refinement.** Each cell is a **specimen**; each mechanism is
> a **phase**; phase fractions are **per specimen**. A phase absent from a specimen says nothing
> about that phase's intrinsic scale — only that its fraction there is zero. **There is no single
> global occupancy to refine**, and both R53's free fit and this round's restrained fit answer a
> question that is not well posed.

What *is* well posed, and what R53 got right by hand:

| phase | specimens where present | scale where present |
|---|---|---|
| **fibre** | 4 of 10 | **1.00, 1.00, 1.19** |
| **pullback** | 1 of 10 | **0.68** |
| **partial pullback** | **0 of 10** | not determined by this data |
| generic | 1 of 10 (as a peak; elsewhere it is the background) | — |

That is the whole content, and it should be reported as phase fractions with presence counts, never
as four global occupancies.

## 3. The self-correction, recorded

This is the fourth in a chain, and the chain is the point:

1. **R52** read raw counts with no background and called the residual a difference-map peak.
2. **R53** added the background, found the peak was a classifier mislabel (partial versus fibre at
   `m = n/2`), and withdrew R52's task — but then ran a pooled global fit.
3. **This round** applied Waser's restraint to rescue the pooled fit, and found that the pooled fit
   is the error, not its regularisation.
4. **Correct**: per-specimen phase fractions, no global occupancy.

Each step was caught by the next, and every catch came from taking the crystallographic practice
literally rather than approximately — background before peaks, admissibility before shape, phases
before parameters. The discipline's procedure is doing real work here; my shortcuts through it are
what keep failing.

## 4. Status

Unchanged for the prize. §1's peak-overlap identification is a genuine explanatory gain for R45 and
costs nothing; §2 and §3 are corrections that leave R53's hand-computed numbers standing and remove
its framing. The mechanism list remains: fibre exactly modelled where it fires, pullback over-modelled
by about `1.5×` at its one cell, partial pullback unobserved in these cells, generic explained by the
background.

## 5. Fences

§1's four mappings are analogies of method, and only the peak-overlap one carries a result — and that
result (R-A) was already proved in R31 §8b; the mapping explains it rather than establishing it.
Darwin's row is a statement that a correction *does not exist* here, which follows from the model
being an exact character sum and is not a measurement. §2's phase-fraction table restates R53's
numbers with corrected framing and adds no new data; the presence threshold (excess > 2) is arbitrary
and no cell sits near it. **The prize is not proved.**
