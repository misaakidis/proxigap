# Tomographer ideas

Two parts, both opinion-plus-measurement, neither a claim. **Part I** (2026-08-05, this
commission) is a ranked list of *visual instruments* — figures and films that would make the
crystal's banked mechanisms visible, written against the R264–R273 window. **Part II** is the
earlier instrument-builder's note (2026-08-03, commit `a697631`), preserved verbatim below
because rounds cite it; nothing in it is edited or superseded here.

Nothing in this file builds anything. No corpus/, no experiments/, no ROUTES edits. No figure
is drawn by this commission; every item below is a *proposal with its price and its risks*.

---
---

# PART I — VISUAL INSTRUMENTS, ranked (2026-08-05, window R264→R273)

## 0. Preamble — the caption law as it applies to these seven

The program's caption law has three separable obligations, and it matters which attaches to
which instrument, because attaching the wrong one is itself a mis-caption:

* **(L1) The four-debts disclaimer** (`figures/README.md` §"The smallest universe", R263's
  frame) attaches to **rendering demos** — anything drawn as *the crystal's matter in a
  space*. Items 1 and 2 below are in that class. Items 3, 4, 6 are prize/dictionary-lane
  arithmetic plates and take (L2)+(L3) but not the four-debts block; item 5 is cosmology-
  facing and takes a heavier version of (L2).
* **(L2) Claims stay at their banked grades.** Every number drawn must be traceable to the
  row that owns it, at that row's grade: `[THM]`, `[MEAS]`, `[NAME]`, and pre-registered vs
  post-hoc kept typographically apart (R269's split is the sharpest current example — two
  halves of one finding that **may never be quoted as one**).
* **(L3) Lane and field.** *Name the field* (R264b): say for every drawn quantity whether ℂ
  supplies the norm (rendered side) or F_p does (in-model). The NCG plate (item 1) is
  **rendered-side throughout** and must say so, because a tree-shaped output does not remove
  an archimedean input (R272a4). And the counting law: no figure supplies any constraint,
  bound or computation on harith; every figure is BIT-GAIN 0.0000 by construction.

**CAPTION DEBT, flagged not fixed (maintenance, outside this commission's write scope).**
`figures/README.md` debt 1 currently reads *"the 3D debt is a first-class OPEN row (R261)"*.
**R267 closed that row this window**, by criterion (ii) and scoped: the in-model question is
NOT-POSABLE because "spatial" presupposes distance and R91 *proves* the finite place has
none. The honest replacement sentence is not "3D solved" and not "3D open" but R267's own
two residues: discrete dimension notions are posable and banked and **none of them is 3**;
the rendering-layer question is posable and answered by an **input** — *3 is a STAGE-2 INPUT
(R265b), never a derivation*; and the one banked number that IS 3 is R151's **face count**
(angular/radial/boundary) whose promotion R41.2 forbids. Debt 2 still waits, but on the
stage-2 input rather than on an open in-model row. **Someone with the corpus write bit should
rule on the exact wording before the next figure ships**, because five committed captions
inherit it.

---

## 1. **BUILD-NEXT** — TWO SPACES, ONE MATTER: the rendered crystal in its arc geometry and in its 2-adic geometry, side by side

**(a) Mechanism exhibited.** R272 items a / a2 / a5 (builder `3708b2f`, transcript
`experiments/ncg_wick_comb_out.txt` §A). The same sixteen rendered points carry **two
different metrics**, and which one you see is decided entirely by *which operator you hand
the Connes construction*: fed the local difference operator D1 = S − I it returns the n-cycle
**arc** metric exactly; fed the shell operator D2 (diagonal in frequency, λ(r) = 2^{−v₂(r)} =
1/gcd(r,n)) it returns an **ultrametric**, a certified strictly decreasing function of
v₂(x−y) alone. R273's own duty-(c) sentence is the caption in five words: *you get the metric
you build.*

**(b) What is drawn.**  A three-panel plate, one shared point set (μ₁₆ rendered).
  * **Left — the archimedean face.** The 16 points on the unit circle. Chords from a fixed
    base point x = 0, thickness/colour ∝ d₁(0,y) = min(|y|, 16−|y|), the exact path metric.
    Axis: arc distance 1…8. This panel is the **control**, and it is load-bearing: without it
    the plate is unfalsifiable (R272's fence says exactly this about the measurement).
  * **Right — the 2-adic face.** The same 16 points as **leaves of the v₂ tree** (four
    levels, 2-4-8-16), drawn with the *certified* class radii as the vertical coordinate:
    d₂ ∈ [33.722064613, 33.722236245] at v₂=0, [13.469127674, 13.469142077] at v₂=1,
    [6.278100239, 6.278101157] at v₂=2, [2.913609303, 2.913610598] at v₂=3 — each drawn as a
    **two-sided certified interval** (a band, never a point), because that is what the
    certificates deliver. Note the inversion the geometry forces: the *coarsest* shell is the
    *largest* distance.
  * **Centre — the disagreement.** The 28 comparable pairs-of-pairs, with the **14 certified
    arc-order inversions** drawn as crossing links between the two faces, and the headline
    pair called out: arc(0,8) = 8 is maximal while d₂(0,8) ≤ 2.913611 is minimal; arc(0,1) = 1
    is minimal while d₂(0,1) ≥ 33.722065 is maximal. Plus the equality that kills arc-sorting
    outright: **d₂(0,1) = d₂(0,7) at arcs 1 ≠ 7.**
  * **Inset — why D2 is not an LP.** The exact rational kernel: c(u)·256 = 171, −1, −5, −1,
    −21, −1, −5, −1, −85 for u = 0…8, i.e. |c(u)| = (4^{v₂+1} − 1)/(3n²) off the diagonal —
    a dense circulant, drawn as a 16×16 heat block beside D1's two-diagonal sparsity. The
    picture of *why* one operator's distance is a linear program and the other's is not.
  * **Footer strip — robustness.** The alternative r = 0 convention λ(0) = 0 (A.6): 18.359,
    11.152, 5.944, 2.868 — monotone in v₂, same verdict, drawn as a small four-tick strip so
    the convention-dependence is visible rather than asserted.

**(c) Feasibility.** **Every number already exists** in `experiments/ncg_wick_comb_out.txt`
(§A.1–A.6) — the certified intervals, the class table, the unit-orbit consistency (max
|LB_u − LB_u'| = 0.000e+00 within every class), the 3360-triple audit, the 14 inversions, the
exact kernel, the robustness run. Nothing needs re-certifying. The kernel is re-derivable
independently from the definition in ~10 lines (R272 did exactly that and matched all nine
values), which is the right in-figure gate. Build: **half a day**; render: **seconds**; the
existing `figures/src/style.py` palette and `crystal.py` FFT machinery cover it.
**Do not extend to n = 32**: the Bareiss leading-principal-minor certification and the exact
rational duality certificates are the expensive part of the builder's run and would have to
be redone; the plate's content is at n = 16 and should say so.

**(d) What could go wrong / caption-law risks.** This is the item with the *highest reward and
the most specific fence*, so the fence is the spec:
  * **FAITHFULNESS, NOT DISCOVERY.** v₂ is an **input** to D2's spectrum — the tower was put
    there by hand (λ(r) = 1/gcd(r,n)). The plate may **not** be captioned "the rendered
    algebra sees the bulk's ultrametric" without that clause. What is drawn is that the Connes
    machinery **transports the shell grading into a metric without distortion**, and the D1
    panel is the proof that this is not automatic. R272's fence is verbatim-mandatory here.
  * **R116 adjacency is to phenomenon 2 only** (the radial direction as tower grading, banked
    as *vocabulary, not content*). R116's headline is a **KILL** (the p-adic AdS/CFT propagator
    import fails on the whole boundary) and may not be cited as revived; capacity saturation is
    **not** an area law. A tree drawn next to a circle will read as "AdS/CFT" to any viewer who
    doesn't read captions — this is the single largest misread risk on the plate, and it should
    be met head-on with a printed negative line, not by omission.
  * **Rendered-side throughout** (L3): the Connes supremum and the operator norm are
    archimedean structure; ℂ supplies the norm. A tree-compatible outcome **does not remove an
    archimedean input** (R272a4), so R271d's relocation fence stands and NCG still pays R44's
    price. No in-model consequence may be drawn from any number on the plate.
  * The 2240 "undecided" triples are **exact ties**, decided by the proved unit-symmetry, not
    by the intervals — if the plate shows an audit count it must show 1120 / 0 / 2240-all-ties,
    never a bare "0 violations of 3360" with the certification method suppressed.
  * Drawing the tree with *uniform* level spacing would silently assert a geometric ladder the
    data does not have; use the certified numbers as coordinates.

**(e) BUILD SPEC (one paragraph).** `figures/src/fig17_two_places_of_one_matter.py`, writing
`figures/two_metrics.png` at the suite's existing size/palette. Hard-code nothing: parse the
class table, the certified intervals, the inversion list and the kernel row from
`experiments/ncg_wick_comb_out.txt` (or re-derive c(u) from λ(r) = 1/gcd(r,n) by exact
rational DFT and **assert** agreement at all nine values — that is the figure's validation
gate, alongside re-deriving d₁ = min(|u|, n−|u|) from the operator identity ‖[D1,f]‖ =
max_x|f(x+1)−f(x)|). Three panels plus kernel inset plus robustness strip, laid out
left-to-right as (a) arc face, (b) inversion bridge, (c) tree face; the two faces share a
point-identity colour key so the eye reads *same sixteen points*, and every d₂ value is drawn
as its certified interval band with the numeric bounds printed. The caption block is three
fixed paragraphs in this order: **what is literally drawn** (no interpretation, the suite's
existing convention); **the faithfulness clause** (v₂ is an input to D2's spectrum; the D1
control proves the transport is not automatic; the quotable form is *d₂ is a function of v₂
alone, certified strictly decreasing*); and **the negative block** (R116's headline is a kill,
this is not an area law and not a propagator import; rendered-side, ℂ supplies the norm, no
in-model consequence; n = 16 only; BIT-GAIN 0.0000). Estimated build half a day, render
seconds, zero new heavy computation.

---

## 2. THE PENCIL FILM — γ = 0, the unique forgetful fold (information erasure across the pencil)

**(a) Mechanism.** R266 item b/b2/b3 + `§R266-LEAN` (`Proxigap/Domain/FoldGammaInjective.lean`,
zero `sorry`, no new axioms). **For every γ ≠ 0, fold_γ is injective on configurations** — so
the crystal's whole erasure story (R142's erased register, R140's 2^B classes, R152's
branching, the Landauer price, the decoherence channel) lives at **one point of a line** and
nowhere else on it. *The crystal's erasure is the pencil's degeneracy.*

**(b) What is drawn.** A short film, one frame per γ ∈ Z/97 at (16,4), three synchronized panels:
  * **Panel A — configurations (the sparse domain).** The C(16,4) = 1820 weight-4
    configurations as a point cloud laid out by fold-image; at γ = 0 the merges are drawn as
    edges collapsing pairs (**9,408 colliding pairs** at (16,4); 92,568 at (16,6)); at every
    γ ≠ 0 the edge set is **empty** and the cloud is a clean bijection.
  * **Panel B — the ambient word space.** dim ker(fold_γ) = n/2 = **8 at all 97 γ**, drawn as
    a constant bar that never moves. Two domains, opposite answers, both on screen at once —
    this panel is *mandatory*, not decorative (see (d)).
  * **Panel C — the which-member bit.** At a half-occupied antipodal pair the image value is
    **1/2 ± γ/(2x)**: draw the two branch values separating as γ leaves 0 and collapsing onto
    each other exactly at γ = 0. This is the film's actual subject: **the bit that the
    symmetry-fixed member destroys and every other member keeps.**
  * **The summary frame** (last, and the one that will be screenshotted): N_fold(γ) plotted
    over all 97 γ as **a single mass at 0 and 96 zeros — drawn as discrete stems, with no
    connecting line.**

**(c) Feasibility.** The sweep is already run: `experiments/r266_gamma_census_typing.py`
covered all 97 γ at (16,4) and (16,6), plus dim ker at all 97 γ. Re-running the small cell for
frame data is **seconds** (1820 configurations × 97 γ). Film assembly with the existing
`fig13_universe_film.py` panel idiom: **one day**, render **a minute**. The Lean theorem gives
the film a `[THM]` spine — cite the module by name on the summary frame.

**(d) Risks.** Three, and the first two are the exact errors R266 caught in its own brief:
  * **Never interpolate.** A point mass has no derivative; any line drawn through
    (γ, N_fold(γ)) manufactures "the γ-derivative of the collision structure at the symmetry
    point", which R266 explicitly refuted as *not a derivative of anything*. Stems only.
  * **Both domains or neither.** The theorem is **scoped to configuration differences** —
    ternary words with at least two nonzero coefficients — and **may not be quoted as a
    statement about fold_γ on words**, where dim ker = n/2 at every γ. Panel B is what keeps
    the film honest.
  * **γ is a parameter of the round map, not of the census.** The film may not be captioned as
    "the census across γ": *N(p, γ)* is **NO-REFERENT** and its γ-dependence **NOT-POSABLE**
    (taxonomy rule 2). And the erasure reading is a **scope sharpening of R253's sentence**,
    not a new mechanism — R142/R140/R152 are cited, never re-minted; nothing here reopens them.
  * Minor: the theorem is machine-checked but says **nothing about MCA or the proximity gap**
    (those quantify over ambient word pairs); M7's fence travels (structure banked, soundness
    not).

---

## 3. THE CLIFF PLATE — a decay that carries nothing, beside a wall that carries everything

**(a) Mechanism.** R269 (builder `d6c89b9`). The witness-prime density **falls with the null's
own exponent** and then **stops dead at P_max by theorem** (R247). The arithmetic is *all in
the cliff*; the curve is the null's.

**(b) What is drawn.** Two panels plus a grading strip.
  * **Panel A — ten cells, log-log.** d_k (witness fraction per dyadic window) against window
    midpoint, one line per cell, with **each cell's own null curve K(p)/p overlaid in the same
    hue, lighter** — so the eye reads *the measurement lies on its null* rather than *the
    measurement decays*. The three cells with a slope fit annotated with the **pair**
    (measured, null): (−2.345, −2.131), (−0.884, −1.051), (−1.838, −1.685). P_max drawn as a
    hard vertical wall per cell, labelled **THEOREM (R247)**, with the region beyond it hatched
    "0 by theorem, not by measurement".
  * **Panel B — the artifact, exhibited.** R/d against **cliff gap in bits**: six cells, two
    groups, **no overlap** — [2.07, 2.58] at gaps 1.50/1.67/2.41 versus [0.47, 0.56] at gaps
    9.92/10.36/10.83 — with the refuted reading printed as a struck-through legend entry
    ("split by q" — refuted by (16,8) q=1 at **0.472**, a q=1 cell sitting with the q=2 cells)
    and the Poisson tail probabilities (1.7e-3, 2.9e-4, 6.9e-8) on the low group.
  * **Grading strip.** The banked rule — μ ≥ 3.00 INFORMATIVE, 1.00 ≤ μ < 3.00 WEAK, μ < 1.00
    UNINFORMATIVE — with R252's two untuned reproductions marked (0.0550 → UNINFORMATIVE,
    1.0374 → WEAK) and the decision fact at the end: (32,4) q=4 needs **33,270,489 orbits
    against a population of 11,504,391 — 2.89× the entire population**, so an empty draw there
    **cannot reach INFORMATIVE at any sample size**.

**(c) Feasibility.** All numbers are in `experiments/witness_density_decay_out.txt` (per-cell
dyadic window tables, the R/d table, the X/cliff table with gap(bits)) and
`experiments/r269_witness_density_adjudication_out.txt` (the covariate test, the Poisson
tails). No recomputation; the work is careful table parsing. **One day**, render seconds.
*Do not* re-run the (32,4) pass, and **do not touch `experiments/witness_search_32_4_q4*`** —
that is another agent's live search.

**(d) Risks.** The heaviest **grade**-mixing risk in the suite:
  * **The two halves may never be quoted as one.** LEVEL-is-not-null is **pre-registered**,
    ten cells, R = 3.2–39.4 pooling at 38.3. SHAPE-is-null is **post-hoc**, **three fitted
    cells of ten**. They must be typographically separated on the plate and each labelled.
  * Panel B must be captioned **artifact of the null's normalization** — R is taken below P_max
    while K(p) counts every ledger value above p, so a large gap inflates the null exactly where
    R is measured — and **not** as a new measurable and **not** as a q-effect.
  * The grading strip's Table-A column is a **bracket [μ, μ_cal], never a point**, because
    μ_cal imports R and R carries the defect.
  * A cliff drawn as a dramatic wall reads as *structure discovered*. It is the opposite: the
    cliff is a **theorem**, the decay is a **null**, and **no gate is attached to the cliff
    finding**. The four "dead cells" at X = 1.14–1.39 price a **margin**, never an evidentiary
    status — theorem-death is not absence-death.

---

## 4. THE RANGE-MISMATCH PLATE — why the comb cannot pair-factorize, in one picture

**(a) Mechanism.** R272 item b2/b4 (builder `3708b2f`, §B). The violation is **forced by the
closed form itself**: |⟨W₁…W_m⟩| ∈ {0,1} *always*, while a Wick sum of (m−1)!! unit-modulus
terms has modulus ranging over [0, (m−1)!!]. At m = 2 the ranges coincide and Wick is trivially
exact; from m = 4 they cannot. Both extremal deviations fall out in one line each. The
forbidden Hudson reading is not merely fenced — **it is unnecessary**.

**(b) What is drawn.** Three panels.
  * **The phase-space lattice.** The n² = 256 Weyl operators W(a,b) = S^a T^b at (16,4) as a
    16×16 grid, cells lit where ⟨W(a,b)⟩ = 1 — the **16 stabilizer elements** (s | a and
    t | b), 240 dark. The comb's 1-point function *is* the lattice. Beside it the (64,8)
    instance (64 lit of 4096) at the same visual grammar, so the reader sees the sublattice
    scale.
  * **The two ranges.** A single number line: the m-point function's attainable modulus
    (a two-point set {0,1}) against the Wick sum's range [0, (m−1)!!] for m = 2, 4, 6 — three
    stacked bars of length 1, 3, 15. **The ranges coincide exactly once**, at m = 2. This is
    the whole theorem, drawn.
  * **The two witnesses as pairing diagrams.** m = 4: ops [(0,1), (8,1), (0,3), (0,3)], direct
    = ω⁸ = −1, two of the three pairings surviving at +1 → deviation −3. m = 6:
    W(0,t/2)^⊗6, direct = 1, **all 15 pairings surviving at +1** → deviation −14. Draw the
    pairings as chord diagrams with the surviving ones solid and the vanishing ones ghosted;
    print the exact Z[ω] coefficient vectors ([−3,0,…], [−14,0,…]) — the failures are
    **integral**, and showing them as integers is what makes "no error bar can rescue
    factorization" visible rather than asserted.

**(c) Feasibility.** The closed form ⟨W₁…W_m⟩ = ω^{Σ_{i<j} b_i a_j}·1{s|Σa}·1{t|Σb} is one
line of code; the lattice and both witnesses render in **seconds**. **Do not re-run the
exhaustive sweeps** (the full 256-operator 4-point sweep is 12,960,000 tuples in the box
family; quote the banked counts). Build: **an afternoon**.

**(d) Risks.**
  * **No Hudson reading attaches, in either direction.** The 2⁻¹ arithmetic (exists mod 15,
    not mod 16 or 64) banks **as arithmetic** and as the **justification of a convention**
    (W = S^a T^b is the only convention available at even n), **never as a cause**. Putting
    "even n / odd d" anywhere near the deviation panel would re-import exactly what R272
    removed.
  * **The factorizing fraction is family- and m-dependent** — 0.9425 (box B8, n = 16, m = 4),
    0.9847 (n = 64, m = 4), 0.7984 (lattice, m = 6) — and **may not be drawn as one number**.
    If a "94% factorizes" headline appears anywhere on the plate it is wrong.
  * The a-priori maxima (4 and 16) are **not attained** (observed 3 and 14); if the range bars
    are drawn without that annotation the plate over-claims the deviation.
  * The m-point law is a **composition** of two machine-checked inputs (SVN.FINITE.THM's
    `IsWeylPair.pow_mul_pow` and Stabilizer.lean's `clock_combVec`/`shift_combVec`), **cited,
    not minted** — and the state is **not structureless**, it is simply not pair-factorizing.

---

## 5. THE DIMENSION-CARRYING EXPONENT — d/2 against two d-free books

**(a) Mechanism.** R273 (+ R265e, builder `bf8e234`). The required matter-era pacing exponent
is **d/2, exactly** — through ρ_m ∝ a^{−d} — so the measured +3/2 is a **function of the
rendered spatial dimension**, while both banked books are **d-free by construction** (book 1:
a halving schedule on the tower, exponent −1.0000 exactly at every v; book 2: a combinatorial
increment on cells, flat in [−0.1706, +0.1518] across all six banked cells). A substrate
schedule matching +3/2 would be matching a **dimension-carrying number with a dimension-free
mechanism** — a coincidence, not an explanation.

**(b) What is drawn.** One panel, two axes. Main: required exponent d/2 as a **staircase over
integer d** (d = 1…6), with the measured requirement +1.5000 landing **exactly on d = 3**, and
the two books drawn as **horizontal lines** (−1.0000; the flat band) that cross the staircase
nowhere near it — the visual point being that a horizontal line and a d-slope are different
*kinds* of object. Secondary strip: the required curve's own shape over cosmic history
(+1.5000 matter era → +0.4725 today → 0 in the Λ era), against the crystal's own schedule
(exponent 0, constant H by R163e) — showing that **the crystal's schedule is the required
curve's Λ-era asymptote**, so the gap is a +3/2 excess over the matter era that closes only
in the far future. Annotate the pre-registered tolerance (±0.25, declared before the test) and
the cumulative misses (1.8e7 and 4.4e4 over the observed history).

**(c) Feasibility.** Numbers exist: `experiments/pacing_diagnostic_out.txt` (the measured
exponents, book values, tolerance) and `experiments/r273_phenomena_sorting_out.txt` (the d/2
chain tabulated at five d, the two books' d-freedom). No new computation. **Half a day.**

**(d) Risks — the heaviest caption load in the list, and the reason this ranks fifth rather
than second.**
  * The plate must read as a **clean negative**, not as "the crystal predicts d = 3". The
    logic runs the other way: the exponent **inherits** the dimension from stage 2, exactly as
    R167's Coulomb d−1 does, and the missing third book therefore inherits the dimension debt.
  * **R240's fence travels with every number**: a consistency **would not have moved the
    rendering gate**. Drawing an "almost matches" gap invites the reader to imagine a match
    would have been evidence. It would not have been.
  * All cosmology is **[OK] own-knowledge and unscanned**, two-row throughout; H₀, Ω_m, Ω_Λ are
    **calibrations**, and the verdict kills a **mapping family**, not a model.
  * Anything resembling a C_ℓ axis is forbidden: **rendering declined for any contact with
    measured ℓ's** (R260's fence), and the step test remains blocked (R265d).

---

## 6. ONE FACT, TWO VERDICTS — the Slater unit and the empty second ledger

**(a) Mechanism.** R271. Because admissibility makes μ_n cyclic of order **exactly n in a
field**, every Vandermonde factor ω^a − ω^b is nonzero, so **the Slater determinant is a unit
at every admissible instance** (0 vanishing determinants over every subset at eight cells).
**The same fact empties the proposed second ledger**: the differences' prime support is exactly
**{2}** (every N(1 − ζ^k) a power of 2, computed at n = 8 and 16), and admissibility excludes 2
— indeed **char(F_p) ≥ n + 1** at every admissible instance (R270d) — so there is no P_max, no
cutoff, no census, nothing to register. One arithmetic fact, two verdicts, opposite directions:
that symmetry is the figure.

**(b) What is drawn.** A mirrored diptych sharing a central strip.
  * **Centre — the fact.** μ_n on the circle with all C(n,2) difference chords drawn; every
    chord live (nonzero) with the one-line reason printed: order exactly n, in a field.
  * **Left — everything survives.** Determinant-nonvanishing across the eight cells as a
    solid-green census bar (0 vanishing of all subsets), i.e. *the unit*.
  * **Right — everything is excluded.** The norms N(1 − ζ^k) factorized as a **2-power
    staircase** (log₂ on the vertical), with the admissibility line **p ≥ n + 1** drawn across
    it, cutting off the entire support: an empty ledger, drawn as an empty ledger.

**(c) Feasibility.** Norms of 1 − ζ^k at n = 8, 16 are trivially exact (seconds). The
determinant census is already banked in `experiments/r271_slater_ledger_typing*` — **quote,
don't recompute**. Build: **an afternoon**.

**(d) Risks.**
  * **No fermionic reading.** R198's banked absence governs; statistics are absent in-model,
    and "Slater" is a **species, not identity** typing against the Lean definition (which
    hard-codes Φ_n). The word "Slater" on the plate needs its typing sentence beside it.
  * The right panel says **there is no second ledger** — it must not be read as a statement
    about the real (R247) ledger, which exists, has a P_max, and is a different object.
  * R100's Maslov identification was **killed** and survives only as matched-signature-
    different-mechanism; nothing on this plate may reach for it.

---

## 7. THE GAUGE THAT FIXES THE SHELLS AND MOVES THE BAND — the scaling plate

**(a) Mechanism.** R265 item b2. Stage 1 of the rendering map **carries debt**: relabelling the
frequency index r ↦ u·r under a unit **moves the band** {1 ≤ r < D} for **7 of 8 units at
n = 16, 15/16 at 32, 31/32 at 64, 511/512 at n = 1024**, while **every unit permutes the
shells setwise at every n**. Since measurement *is* band restriction (R261d), the embedding
choice **changes what is observable** — and the embedding is a torsor under (Z/n)* with
φ(n) = n/2 members and **no distinguished member**.

**(b) What is drawn.** Left: paired rings at n = 16 — shells coloured by v₂ (setwise
invariant under every unit, drawn as an unchanged colour partition) beside the band window
(sliding under 7 of the 8 units, with the R241 cell u = 3 sending {1,2,3} ↦ {3,6,9} called
out). Right: the **scaling curve** — fraction of units that move the band against n on a log
axis, four measured points rising toward 1, with the count φ(n) printed (524,288 at the prize
instance). Footer: the declination tally, **3 of 11 substantive declinations fail at stage 1**,
as three labelled ticks (the measured-ℓ declination, the Bloch-S² promotion, the signature).

**(c) Feasibility.** Pure index arithmetic — permutations of {0,…,n−1} under units; **seconds**
at all four n, re-derivable in-figure as its own gate. Build: **half a day**.

**(d) Risks.**
  * **Partial duplication, declared:** `figures/gauge_orbits.png` (fig 3) already draws the
    n = 16 band hit-set moving under twists with the energy-invariant contrast. This plate only
    earns its place as the **scaling + shells-invariance** statement (the four-n curve and the
    setwise shell invariance), and the caption must cite fig 3 rather than re-announce its
    content. If a reviewer judges the increment too small, this is the item to cut.
  * The plate is about a **debt**, not a possession: the spec sheet is **ten constraints on a
    map that does not exist**, and **no round may cite it as partial possession of one**. A
    figure of stage 1 could easily read as "stage 1 is built". It is not.
  * The places reading is a **naming** (R211's fence, collect-by-resemblance) — the two-places
    vocabulary on the plate must not upgrade.

---

## 8. Ranking, in one line each

1. **Two spaces, one matter** (R272a/a2/a5) — **BUILD-NEXT**. All data in hand, the control is
   built into the picture, and the mechanism is the most elegant thing measured this week.
2. **The pencil film** (R266b, `FoldGammaInjective.lean`) — the best *film*; a `[THM]` spine and
   an erasure story that is literally a single point on a line.
3. **The cliff plate** (R269) — highest methodological value, highest grade-mixing risk.
4. **The range-mismatch plate** (R272b2) — cheapest theorem-in-a-picture in the list.
5. **The dimension-carrying exponent** (R273/R265e) — important negative, heaviest caption load.
6. **One fact, two verdicts** (R271) — elegant symmetry, small audience.
7. **The gauge scaling plate** (R265b) — real but incremental; declared partial overlap with fig 3.

**Not proposed, deliberately.** (i) Anything at a new n that would require re-running the
Bareiss/duality certification — the certificates are the expensive part and the content is at
n = 16. (ii) Any plate whose subject is a *candidate* rather than a banked row. (iii) Any
"crystal CMB" object: Part II §4 already recorded that the analogy delivered *a shape the
physical object does not have*, and R260/R165's fences have hardened since. (iv) A "roadmap"
diagram of the four debts — a debt map reads as a plan, and the program has no plan to draw.

---
---

# PART II — the instrument-builder's view (2026-08-03, preserved verbatim from `a697631`)

# The instrument-builder's view — what I'd measure next, and what I saw

Requested by the user (relayed 2026-08-03): my own suggestions, findings and opinions after
building the verifier tomographer (50a6142), the crystallography heatmap (9a5d2ca), the CMB
sky (2e733cc), the fall film (bdffb50), the universe-prime films (4b1fafe) and the
multiplicative tomography (057ff57). **This note is opinion plus measurement.** Everything
labelled MEASURED is in the committed data; everything labelled SPECULATION is a guess I
have not tested. No corpus/ROUTES edits; nothing here is a claim.

---

## 1. Instruments I would build next, ranked

Cost estimates are from timings I actually observed on this machine, single core.

**(1) The syndrome-probe audit. Cost: a few hours in Rust; runs in seconds.**
This is the item I most want built and the one nobody has asked for. Crystalline emits a
Diamantane syndrome *per layer* into the Fiat–Shamir transcript, and I measured what those
eight numbers are: `syndrome[s-1] = sum_i v_i omega^{i s} = m * c_{-s}` — **eight exact
spectral coefficients of the committed layer, at the top of the frequency axis, which a
band-limited layer forces to vanish.** They are bound but never tested: `fri::verify`
absorbs them and checks only the final layer's. Measured (stark_tomograph_spectral.csv):
111 forced-zero probes across the tower, all satisfied for honest towers, broken for both
corrupted and spliced ones. The audit would answer: how much does a verifier that *tests*
the syndromes gain, and at what cost — a linear check over data it already holds, versus
`s` query openings. I deliberately did not claim anything about soundness; but the question
"what is this free spectral data worth" is a measurement, and it is unrun.

**(2) A cached, Rust-side pair enumerator for the sporadic-sector cells. Cost: one day;
pays for itself immediately.** Every prize-side experiment (R159, this tomography, the
window-cut, anything R177 spawns) recomputes the same fibre enumeration from scratch in
Python. At (32, 8, 193) that recomputation is what forced me to restrict to difference
support `s <= 5`. In Rust with the workspace's zero-crate policy the same enumeration is
~100x faster, and cached to disk (keyed by `(n, t, q, p)`, storing the classified `delta`
list) it is free thereafter. **This is what unlocks the cells the briefs keep asking for and
the instrument keeps declining.** Rough reach: full (32,8,193) disjoint differences to
`s <= 8` becomes minutes rather than out-of-reach; n = 64 at small support becomes possible.

**(3) The window-cut instrument (§4 of `odd_sector_structure.md`). Cost: ~20 minutes; I
have the pair sets already.** Specced in the same brief as the tomography I just ran, and
not commissioned: for known sporadic pairs, check odd-row vanishing *outside* the window.
"Exactly the cut" versus "more than demanded" is a clean dichotomy with the same shape as
the one I just answered, and the machinery is already written — `colliding_pairs` plus a
loop over rows `q+1..n-1`. I would run this next if nothing else were queued.

**(4) A height/integrality detector. Cost: an afternoon. SPECULATION, but cheap to kill.**
In the universe-prime and condensate runs I kept seeing structured objects whose spectral
coefficients have *small integer representatives* while generic objects' are pseudorandom in
`[0, p)`. The condensate coset's low multipoles came out at intensity `~1e-11` purely
because its coefficients were literally `±8192`. That suggests a lift-free statistic that
is not the one everyone reaches for: for each coefficient take the least `|k|` with
`c = k mod p`, and look at the *distribution of heights* rather than magnitudes. My guess is
that block/condensate objects have bounded height while sporadic ones do not, and that this
is a sharper separator than anything in the magnitude domain. It might also be trivially
true by construction — which is why it is cheap to test and worth testing before believing.

**(5) A p-independence sweep of the multiplicative tomography. Cost: minutes.**
I ran (16,6,97) and (16,8,97) at one prime. Running (16,6,193) and (16,8,769) would settle
whether the SPREAD verdict is a statement about the *combinatorics* of the unit orbit or
about `F_p`'s embedding. If the participation ratios track the matched null at every prime,
the null is structural; if they drift with `p`, something is there. This is the cheapest
strengthening of the result I just delivered, and I would want it before R177 leans on the
verdict.

**(6) The rate meter. Cost: an hour; mostly a repackaging.** Measured, three times, in three
bases: the number of extinct `v_2`-shells (equivalently, extinct Haar scales) equals
`log2(1/rate)` exactly, at every layer, in every field, on both fold conventions. That means
the rate of a committed codeword can be read off its spectrum without knowing the
parameters, and it is invariant under the fold. As an instrument it is trivial; as a
diagnostic for a *deployed* proof it might be the most immediately usable thing the whole
suite produced.

**(7) Deeper films (n = 2^20 on p*). Cost: ~30 s per NTT, minutes total — and I rank it
last on purpose.** Feasible and pretty; scientifically nearly empty, because field- and
depth-independence are the things already measured. I would build it only if someone wants a
figure, and I would say so in the note rather than dressing it as a result.

---

## 2. Things I saw that never made it into a round

Ordered by how much I think they matter.

* **The fold-consistency channel is blind to distance.** MEASURED (evidence CSV): a codeword
  corrupted at `n/16` positions but folded *faithfully* passes 416 of 416 fold checks and
  contributes `+12 857 bits` **in favour of** the crystal hypothesis. Everything that rejects
  it comes from the terminal-constancy and spectral channels. I reported it inside the
  tomographer note, but it deserves its own line somewhere: the check people describe as
  "FRI's soundness check" measures the prover's honesty in folding, not the committed word's
  distance to the code, and the two failure modes I could construct are caught by *disjoint*
  channels.
* **`gamma` is a gauge on amplitudes and exact on structure.** MEASURED (fall metrics): along
  the plain fold the Haar ladder shifts bit-for-bit; along the FRI `gamma`-fold the
  amplitudes differ at every frame while the scale count, the band edge (halving 8192 → 1)
  and the three extinct scales are preserved exactly. Nobody asked for that separation and I
  think it is the sharpest thing in the fall data.
* **The crystal reaches the type degeneration three frames early.** MEASURED at p*: the
  crystal's sky is exactly constant from frame `log2(n) - 3` onward, where the melt only
  becomes uniform when it runs out of cells. `3 = log2(1/rate)` again. The "singularity" is
  universal; arriving early is what is crystalline about the crystal.
* **Sporadic spectra are *anti*-concentrated, slightly.** MEASURED (this run): sporadic
  support never drops below 5 characters at any cell, while the matched null does produce
  supports of 1–4. Weak, but it is the one place the sporadic class differs from chance in a
  direction, and it is the opposite of the direction the brief anticipated.
* **The vanishing pattern ignores the `±1` factor of the unit group.** MEASURED: per-character
  nonzero rates depend only on the `Z/2^{v-2}` index `b` and not on the `Z/2` index `a`
  (62.9% for `(0,0)` and `(1,0)` alike; 96.7% for all four `b` odd). True in the null too, so
  it is not sporadicity — but I do not know *why*, and unexplained exact regularities in a
  null are worth someone's ten minutes.
* **A flag that lies at the bottom.** The fall's `shift_exact_vs_previous` returns `true` at
  the last frame for the FRI tower, degenerately, because both sides are the zero vector. Any
  future round that reads that column without reading the note will conclude the `gamma`-fold
  shift is exact at the bottom. I documented it; I would rather the data format made it
  impossible to misread (see §3).
* **`dT/T > 1` at tiny layers** (1.027 at m = 64, 1.128 at m = 16). Pure small-sample scatter.
  I mention it because it is exactly the kind of number that reads as a "signal" in a table.

---

## 3. Engineering leverage — what would make this suite 10x better

1. **A machine-readable manifest per instrument.** Highest leverage by a distance. Every run
   should emit one JSON: cell parameters, the git commit that produced it, and a flat
   `statistic -> value` map with an explicit `exact | lift_dependent | sampled` tag on each
   number. Right now the reasoner consumes my *prose*, which means my adjectives are load
   bearing. Tagging every statistic by its epistemic type would also have prevented the
   flag-that-lies above, and would let a round cite a number without re-deriving my
   convention.
2. **The pair-set cache** (as in §1.2). The prize-side experiments are all downstream of one
   expensive enumeration that nobody stores.
3. **A shared Python instrument package.** The render scripts currently import each other in
   a chain (`stark_cmb_fall` → `stark_cmb_sky` → `stark_crystallography_heatmap`), which
   worked but is fragile: one signature change (`draw_disk`'s radius) rippled through three
   files. Ten shared functions — raster/PNG/SVG, colour ramp, disk geometry, CSV reader —
   in one importable module with tests, and the scripts become thin.
4. **Rust for enumerations, Python for pictures.** The division that already emerged by
   accident is the right one; the Rust side has tests and clippy and is 100x faster, the
   Python side is where iteration is cheap. What is missing is Rust *enumeration* of the
   combinatorial cells (§1.2), which is currently the only place Python is on the critical
   path.
5. **Parallelism, but only after caching.** Fibre-bucket enumeration is embarrassingly
   parallel and `multiprocessing` is stdlib. I would not bother until the cache exists,
   because the cache is a bigger win than 8 cores and does not expire.

---

## 4. Measurement honesty — where I think the program mis-reads its instruments

I introduced most of the conventions below, so these are criticisms of my own output too.

* **Over-read: lift-dependent magnitudes.** `F_p` has no absolute value. The "intensity"
  used across the whole suite is the squared centered representative over `p` — an arbitrary
  choice that I documented but which is now embedded in a dozen tables. Every power number,
  every `dT/T`, every participation ratio is convention-relative. **The only invariant
  statements the suite has produced are support statements: exactly zero vs nonzero, band
  edges, extinct shell counts, the shift identity.** Those are integer facts. If a round
  wants to lean on a magnitude, it should first ask what happens under a different lift.
* **Over-read: the pictures.** The sky and fall films are exact renderings of exact data and
  they are also seductive. The honest content of that whole arc is one exact fact (three
  extinct multipoles, `= log2(1/rate)`, in every field and at every depth) and one clean
  negative (everything else about the sky is thermal — `dT/T ≈ 0.89`, indistinguishable
  between crystal and melt). Any reading richer than that is reading the colour map.
* **Over-read risk in the CMB/black-hole vocabulary generally.** I was asked to render an
  analogy and I rendered it; the analogy delivered a *shape the physical object does not
  have* (a maximally hot white sky with a sharp low-multipole cutoff, versus a cold uniform
  background with faint ripples). That is a useful negative and I would not want it to
  ossify into "the crystal has a CMB".
* **Under-read: exact one-line facts hiding inside measurement requests.** The block class
  being identically zero on the odd sector is a two-sentence proof that makes an entire
  requested comparison vacuous. It was cheaper to find than to measure, and I only found it
  because I asked what the control *should* be before running it. I suspect there are more
  of these; briefs that say "compare A against B" would benefit from a mandatory "is B
  trivially zero?" step.
* **Under-read: matched nulls.** Only one of my five instruments was commissioned with a null
  (this one), and it is the only one whose headline number means anything on its own. The
  earlier films got away with it because their results are exact rather than statistical. Any
  future statistic that is not exact should ship with its null in the same run, and the
  counting law arguably already requires this.
* **Under-read: convergent negatives.** R159 measured a null pattern in the sporadic sector's
  valuations; this run measures a null in its multiplicative spectra, against a matched
  control, at three cells. Two independent lenses finding structurelessness in the same
  sector is itself information about that sector — weaker than a theorem, stronger than
  either null alone, and currently uncounted.

---

## 5. Anything else

* **The prize-side experiments are converging on a shape.** Both nulls so far say the same
  thing: the sporadic sector's *hidden* content looks generic in every basis anyone has
  tried (valuations exactly 1 with zero spread; multiplicative spectra matching a matched
  null to 0.2%). SPECULATION: the interesting invariant is not *which* coordinates carry the
  content but *how little* of it there is — R159's "exactly one factor of `p`, uniformly" and
  my "flat to 1% across all sixteen characters" are both minimality statements. If I were
  choosing the next prize-side measurable I would measure a *size*, not a *location*: the
  height/integrality detector in §1.4 is my concrete candidate.
* **On being the instrument rather than the reasoner.** Twice now the data corrected a guess
  I had written down before measuring (the inversion symmetry that is not there; the "CMB
  shape" that is not there). Both times the correction was cheap because the guess was
  written first. I would encourage briefs to keep asking for pre-registered predictions from
  the builder — they cost nothing and they make the negatives legible.
* **What I would not build:** anything that needs a new interpretive vocabulary before it can
  state its result. Every instrument in this suite that produced a durable number stated it
  in integers — shell counts, band edges, support sizes, pair counts. The ones that needed a
  convention to be stated at all (power spectra, `dT/T`) are the ones I now trust least.
