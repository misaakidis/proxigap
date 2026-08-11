# THE NEWTON POLYGON: the τ-twist round, derived analytically before the machine runs. **At defect 4
# the cell equation collapses to a QUADRATIC in the single paired variable `β = ζ^{2b}`, with defect-
# symmetric-function coefficients — and all three coefficients are provably nonzero at every rung,
# by this program's own prior theorems recursing (Lemma 7.1 for `e₁` and `e₃`, Theorem 25 for the
# constant term). The clean-locus question at `d = 4` therefore becomes: can a quadratic with
# cyclotomic coefficients of KNOWN λ-adic valuations have a root of unity as a root? Roots of unity
# live at valuation 0 — on the slope-0 face of the λ-adic Newton polygon. So the obstruction is
# two-staged and completely elementary: (i) the POLYGON — if the lower hull of the coefficient
# valuations has no flat face, no root of unity exists, full stop; (ii) the FACE EQUATION — if a flat
# face exists, its residue must vanish, and the residues are computable layer by layer. The first
# face residue is computed here by hand: `W_{3,1} ≡ −λ·T(Q) (mod λ²)`, so the face kills every
# defect set with odd element-sum — 2048 of the 4480 defect-4 subsets at `u = 16`, in one line.
# Underneath sits an exact identity that makes every valuation computable from binary digits:
# `σ_j = Σ_m (−1)^m E_{j,m} λ^m` with `E_{j,m} = Σ_{|S|=j} C(s(S), m)` — the λ-adic expansion of a
# symmetric function is its BINOMIAL MOMENT sequence, and `C(N, 2^j) mod 2 = digit_j(N)`: the
# filtration literally reads the defect set's base-2 digits, one layer at a time.**
#
# **BIT-GAIN 0.0000.** No bound moves. The `d = 4` cell problem changes category: from "control
# cancellation among three bilinear terms" to "decide a Newton polygon from digit combinatorics."

*Round output. **[P]** proved (hand derivation, machine-verified where stated), **[M]** measured.
The standing experimentalist has been resumed with the decision-tree sweep: the polygon-vs-face kill
mechanism over the defect-4 and defect-6 subsets, the digit-statistic hypothesis at `d = 6`, orbit
invariance, and the `u = 32, a = 6` termination depth. **Its results are NOT reflected here** — this
note is what is proved before the machine reports, and nothing below depends on the sweep.
§6 lists what is not claimed.*

---

## 1. Theorem 30 — the quadratic reduction at defect 4 **[P] [M]**

Let `u = 16`, `a = 6`, and let `A` have defect 4: one antipodal pair `{b, b+8}` and an
antipodal-free `Q = {q₁,…,q₄}`. Set `β = ζ^{2b}` and `e_j = σ_j(Q)`. Expanding
`∏_{α∈A}(1+αt) = (1 − βt²)·∏_q(1 + ζ^q t)` and reading off the two cells of the surviving dual pair:

> `W_{3,1}(A) = e₁·β² − e₃·β + (e₂e₃ − e₁e₄)`
> `W_{4,2}(A) = (e₁e₂ − e₃)·β² − e₁e₄·β + e₃e₄`

Verified on all 4480 defect-4 subsets, both identities exactly **[M]**
(`experiments/quadratic_reduction.py`). The two are exchanged by the duality `A ↦ A^{−1}`
(coefficients reverse, up to the unit `e₄`), so one cell suffices.

**The general shape.** At general `a` with `d = 4` the paired part contributes `p = (a−4)/2`
variables `Π_j`; the cell equation is the bilinear form of the descent round. `a = 6` is the `p = 1`
case, where the form is a genuine quadratic in one root of unity — the smallest nontrivial instance,
and the one where the geometry is naked.

## 2. Theorem 31 — all three coefficients are nonzero, at every rung **[P]**

The bilinear coefficients at `d = 4` are `κ_{0,1} = e₃ − e₁e₂ = −W_{2,0}(Q)`, `κ_{0,2} = −e₁e₄`,
`κ_{1,2} = −e₃e₄`. All three are nonzero for every antipodal-free `Q` of size 4, at every rung
`u = 2^κ ≥ 8`:

- `e₄ = ∏_q ζ^q` is a root of unity — nonzero;
- `e₁ = σ₁(Q) ≠ 0`: by Lemma 7.1, `σ₁(Q) = 0` forces the indicator of `Q` to be antipodally
  symmetric, i.e. `Q` antipodally closed — contradicting antipodal-freeness;
- `e₃ = e₄·σ₁(Q^{−1}) ≠ 0`: negation preserves antipodal pairs, so `Q^{−1}` is antipodal-free and
  Lemma 7.1 applies again;
- `e₃ − e₁e₂ = −W_{2,0}(Q) ≠ 0`: by Theorem 25, `W_{2,0}(Q) = 0` iff `σ₁(Q) = 0` (excluded above)
  or `σ₁(Q) ∈ μ_u` — excluded by parity, since `φ(σ₁(Q)) = |Q| = 4 ≡ 0 (mod 2)` while every root of
  unity maps to 1. □

**This is the program recursing into itself.** The nonvanishing of the `d = 4` form's coefficients
is proved by the antipodal rigidity lemma and the Galois-cell theorem *applied to the defect set*.
The tower of results is becoming its own toolkit — which is what a correct theory does.

## 3. The geometry: roots of unity live on the slope-0 face **[P]**

Here is the geometric content of the whole `d = 4` question, in one picture. The unknown `β` is a
root of unity, hence `v_λ(β) = 0`. For a quadratic `A₂β² + A₁β + A₀`, the valuations of its roots
are the negatives of the slopes of the lower Newton hull of the three points
`(0, v_λ(A₀)), (1, v_λ(A₁)), (2, v_λ(A₂))`. Therefore:

> **(i) Polygon stage.** If the lower hull has no segment of slope 0, the equation has no root of
> valuation 0 — no root of unity, hence `W ≠ 0` — regardless of which `β ∈ μ_{u/2}` and regardless
> of everything else about `Q`. A kill by valuations alone.
>
> **(ii) Face stage.** If a flat face exists, divide by `λ^{min}` and reduce mod `λ`: since every
> root of unity is `≡ 1 (mod λ)`, the face equation evaluates to the SUM of the reduced face
> coefficients in `𝔽₂`. If that sum is 1, no root of unity satisfies the equation — a kill at the
> first face layer. If 0, peel one more `λ` and repeat: the decision tree descends the layers.

Both stages are decidable from the coefficient valuations and residues, and §4 makes those
computable in closed form. The measured termination depth of the λ-filtration (`D = 2, 6, 12` at
`u = 8, 16, 32`) is, in this language, the depth of the deepest leaf of this decision tree — the
conjecture `D = (κ−1)(κ−2)` is a conjecture about how fast the tree closes.

**Worked by hand — the first face layer. [P] [M]** Mod `λ²`: `β ≡ 1` (since `2b` is even and
`λ² | 2`), and by the layer expansion `e₁ ≡ e₂ ≡ e₃ ≡ λT`, `e₄ ≡ 1 + λT`, where `T = T(Q) = Σ_{q∈Q} q`.
Substituting into Theorem 30:

> `W_{3,1} ≡ λT − λT + (0 − λT) = −λ·T(Q) (mod λ²)`.

So the polygon is flat at the first layer whenever it can be, and the face residue is `T(Q) mod 2`:
**every defect set with odd element-sum is killed at depth 1.** Verified on all 4480: the identity
holds on every one, and 2048 of 4480 have `T(Q)` odd **[M]**. The remaining 2432 descend to deeper
layers — the dispatched sweep maps that tree.

## 4. Lemma 33 — the exact digit expansion **[P] [M]**

For any `S ⊆ ℤ/u` and any `j`:

> `σ_j(S) = Σ_{m≥0} (−1)^m E_{j,m} λ^m`, `E_{j,m} = Σ_{S'⊆S, |S'|=j} C(s(S'), m)`,

where `s(S')` is the integer sum of `S'`. *Proof:* `ζ^N = (1−λ)^N = Σ_m (−1)^m C(N,m) λ^m`, summed
over the `j`-subsets. □ (Exact finite sum; verified termwise at `u = 16` **[M]**.) Hence

> `v_λ(σ_j) = min_m ( m + (u/2)·v₂(E_{j,m}) )`,

since `(2) = (λ)^{u/2}`. Two consequences worth naming:

**(a) The valuations are binomial-moment combinatorics.** The `E_{j,m}` are binomial moments of
subset sums — integers computable without any ring arithmetic. The entire Newton polygon of §3 is
determined by the 2-adic valuations of these integers.

**(b) The filtration reads binary digits.** By Lucas, `C(N, 2^j) mod 2 = digit_j(N)`. So the layer
functionals at depths `1, 2, 4, 8, …` of `σ₁` are the digit sums `Σ_q digit_j(q) mod 2` of the
defect set — layer by layer, the λ-adic expansion reads out the base-2 expansion of `Q`. This is
Theorem 24's dictionary (`λ`-depth `2^j` ↔ shell `j`) made mechanical: **the radial coordinate of
the ring reads the radial coordinate of the index group, digit by digit.** The termination
conjecture now has a mechanism to aim at: a defect set all of whose digit functionals vanish
through every layer should be forced antipodally closed (the top digit is the antipode), which
contradicts antipodal-freeness — closing the tree. That final step is NOT proved; it is the
sharpest available formulation of the remaining gap, and the dispatched `d = 6` sweep tests exactly
whether the layer residues are digit statistics.

## 5. What the τ-twist actually is, corrected

The note that commissioned this round proposed twisting the single relation by `τ_3` to get a
linear system "in the same unknowns." Deriving it properly shows that is not quite what happens:
`τ_3(W(A)) = W(3A)` — the twist moves the relation to a *different subset*, so the orbit gives a
system relating the loci of `A, 3A, 9A, 27A`, not four equations on one `A`. What survives of the
idea, and is proved here: the locus is stable under the group generated by `A ↦ 3A`, `A ↦ A^{−1}`,
and (to be verified empirically for the valuation data) translations — so **kill-depth is an orbit
invariant**, and the decision tree of §3 only needs to be decided once per orbit. The dispatched
sweep computes the orbit decomposition; the honest statement is that the τ-structure compresses the
verification, rather than supplying new equations. I am recording this as a correction to my own
proposal before the machine could be misled by it.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves; maximality remains open at `d ≥ 4` for the mid-family cells.

**Proved [P]:** Theorem 30 (both quadratics; machine-verified on all 4480); Theorem 31 (three
nonzero coefficients, every rung — via Lemma 7.1 and Theorem 25 applied to `Q` and `Q^{−1}`);
the two-stage polygon/face obstruction of §3 (elementary Newton polygon theory over the λ-adic
valuation); the first face layer `W_{3,1} ≡ −λT(Q) (mod λ²)` and the 2048-subset kill; Lemma 33
and its digit corollary.

**Measured [M]:** all identity verifications named above (`experiments/quadratic_reduction.py`).

**Not claimed:**
- that the decision tree terminates at every leaf — that is what the dispatched sweep maps and the
  digit-termination mechanism must eventually prove;
- the `d = 6` (fully antipodal-free) case, where there is no `β` and no quadratic — the irreducible
  core, attacked in the sweep via the digit-statistic hypothesis only;
- `D(u) = (κ−1)(κ−2)`, still a fit;
- any consequence for the counts in the ledger.

**Dispatched, results pending:** the full polygon-vs-face kill histogram at `d = 4`; the `d = 6`
layer-functional identification; orbit invariance and orbit count; the `u = 32, a = 6` termination
depth. Nothing from that sweep is assumed anywhere above.
