# THE PRIZE, RIGOROUSLY — ROUND 53: the refinement, done properly — and R52's diagnosis withdrawn
**2026-08-15.** R52 ran the crystallographic protocol, found residual density, and handed back a task:
*re-derive the partial-pullback count, which refines ~50% low*. **Doing the refinement properly
withdraws that task.** Two faults in R52's analysis, both mine, and the corrected picture is cleaner
than either round claimed.

> **Corrected occupancies**, refined only at the cells where each mechanism actually fires:
>
> | site | occupancy | where |
> |---|---|---|
> | **fibre** | **1.00, 1.00, 1.19** | `(193,16,6,3)`, `(257,16,6,3)`, `(97,16,4,3)` |
> | **pullback** | **0.68** | `(257,16,4,2)` |
> | **partial pullback** | **never fires** — no excess above background in 12 cells | — |
> | generic | fully accounted for by the background model | all |
>
> So the fibre term is **exactly right**, the quotient/pullback term **over**-predicts by ~1.5×, and
> the partial-pullback term is **unsupported by this data**. R52's claim that it undercounts by 50%
> is withdrawn.

---

## 1. Two faults in R52, both mine

**Fault 1 — the missing background.** A shape like "one full coset plus two points" occurs in *random*
agreement sets too. R52 compared raw observed counts against model terms with no background
subtraction, so ordinary random coincidences were read as mechanism. Corrected here by measuring the
shape distribution of 4000 random agreement sets per cell and subtracting.

**Fault 2 — assignment by shape rather than by admissibility.** The classifier tested *partial* before
*fibre*, and **at `m = n/2` the two shapes coincide**: "one full `μ_m`-coset plus one singleton" is
simultaneously a partial pullback with `a = 1, e = 1` and a fibre configuration with one exchange
point. That mislabelled the 16 witnesses at `(193,16,6,3)` as partial — where the model predicts
`0.3` — when they are fibre, where it predicts `16`. **The "53× difference-map peak" was that
mislabel and nothing else.**

The fix is the crystallographic habit itself: **assign density only to a site that is admissible
there.** Fibre requires `m ≥ k+σ−1`; partial pullback requires `m ∣ k` and `a ≥ k/m`. At
`(16,6,3)`, `m = 8` satisfies the first and fails the second — `8 ∤ 6` — so the assignment is forced,
and unambiguous.

## 2. The refinement, corrected

Excess over background against model term, per class, twelve cells:

| cell | `B` | generic | partial | pullback | fibre |
|---|---|---|---|---|---|
| (97,16,4,2) | 80 | 4 / 83 | −1 / 56 | −1 / 56 | −3 / 16 |
| (193,16,4,2) | 85 | −1 / 41 | 0 / 56 | 0 / 56 | 1 / 16 |
| **(257,16,4,2)** | 85 | −30 / 31 | −1 / 56 | **38 / 56** | −7 / 16 |
| (113,16,4,2) | 84 | −3 / 71 | 0 / 56 | −1 / 56 | 3 / 16 |
| (97,16,6,2) | 90 | 0 / 98 | 0 / 70 | −1 / 70 | 0 / 16 |
| (97,16,8,2) | 74 | 0 / 83 | 0 / 56 | 0 / 56 | 0 / 0 |
| **(97,16,4,3)** | 22 | −19 / 1 | −1 / 1 | 0 / 0 | **19 / 16** |
| **(193,16,6,3)** | 16 | −16 / 0 | 0 / 0 | 0 / 0 | **16 / 16** |
| **(257,16,6,3)** | 16 | −16 / 0 | 0 / 0 | 0 / 0 | **16 / 16** |
| (193,16,10,3) | 5 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| (97,16,10,3) | 5 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| (97,12,4,2) | 27 | 0 / 10 | 0 / 20 | 0 / 20 | 0 / 0 |

Eight of the twelve cells have **every** class within a few counts of zero excess: the witnesses there
are entirely background, and the model's structured terms describe constructions that the search did
not find. Four cells carry real signal, and it is the four in bold.

**The negative generic excesses** at the signal cells (`−30, −19, −16, −16`) are the background being
over-subtracted where a peak sits — the standard artifact of fitting background and peaks separately,
and a sign the two should be refined together.

## 3. A refinement pathology, named

The global least-squares fit returns `fibre = 0.354`, `pullback = 0.098`, and `R_wp` improving from
`5.58` to `1.24`. **Those numbers are meaningless**, and the reason is worth stating because it has
bitten this programme repeatedly:

> **You cannot refine a site's occupancy using data in which the site is absent.** The model's
> structured terms are *maxima over constructions* — what a designed pair can achieve — not
> predictions for the particular pair a bounded search happens to find. Eight cells contribute a large
> model term against zero excess and drag every occupancy toward zero.

Refined only where each mechanism fires, the occupancies are the ones in the header: fibre `1.00`
(twice exactly) and `1.19`; pullback `0.68`; partial never.

This is the same category error as Round 30's first draft, which measured an adversarial construction
against random pairs. It is the characteristic failure mode of this problem and it has now appeared
three times.

## 4. Verdict

**The difference map is much flatter than R52 reported.** With the background subtracted and the
assignment made by admissibility:

- the **fibre** mechanism is quantitatively correct — `16/16` at two cells, exactly;
- the **quotient/pullback** term over-predicts by about `1.5×` at the one cell where it fires;
- the **partial-pullback** term is not supported by any of these twelve cells — in crystallographic
  terms an unoccupied site, which one would either delete from the model or flag as unrefinable from
  this data;
- the **generic** background accounts for everything else.

R52's actionable task — *"re-derive the partial-pullback count, it is 50% low"* — rested on the
mislabel and is **withdrawn**. The real, much smaller discrepancy is in the other direction and in the
other term.

## 5. What this changes for the prize

Nothing directly, and it is worth being plain about that. It removes a claimed residual, which
slightly *strengthens* the case that the mechanism list is complete at these cells — but only at
`n ≤ 16`, and Round 27's hardness result stands: completeness cannot be settled by measurement at
deployed scale. The attack half remains evaluated (R41 §1) and the safety half remains gated on a
smooth-domain list bound.

## 6. Fences

§2's excesses are exact counts over all witnesses of the argmax pair at each cell, against a
4000-draw random control of matched size per cell; `B` is a bounded adversarial search and hence a
lower bound, so a mechanism that a better search would find could be absent here. The per-site
occupancies in the header are single-cell ratios, not fits — `1.00` twice is exact agreement at two
cells, not a refined parameter with an uncertainty. §3's pathology is an argument about the model's
semantics, not a measurement. The classifier's admissibility rule is stated in §1 and encoded
directly; other admissible assignments are possible where several mechanisms' hypotheses hold at
once, and no cell here had that ambiguity after the fix. **The prize is not proved.**
