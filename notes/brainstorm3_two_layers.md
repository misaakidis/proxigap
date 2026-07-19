# Brainstorm round 3: the two-layer structure, d-uniformity of the kit, and the C&E polarity flip

*2026-07-19. After Theorems 1, 2, D, D′ (the d=4, k=3 stratum). Question
posed: is the context cleaner now — is there a more elegant formulation or a
more promising direction? Answer: yes to both, and it changes the plan.
Checks in `experiments/brainstorm3_duniform.py` (X1–X4 registered).*

## 1. What the proven stratum revealed (the cleanup)

Writing out the four proofs exposes a fact none of them stated: **the tools
never used `d = 4`.** The t-line collapse, the `T_0`/`T_0²` closed forms, the
cone identity, the circle parametrization, the Salié expansion, and every
Weil II input live on **fixed varieties** (quadrics in ≤ 6 variables, one
rational curve); the twist order `d` enters only through the *order of the
characters in the weights* — and Weil/Deligne bounds are **uniform in
character order** (they see degrees and divisors, not `d`). The `d = 4`
restriction was organizational (small class list), not mathematical.

**Confirmed (X3):** sampling 300 random allowed non-paired generic-twist
tuples at `d = 28` (p=1009) and `d = 62` (p=4093): `max |F_3|/p^{5/2} =
3.46, 3.60`, mean `0.74–0.81` — the *same* O(1) constants as the small-`d`
classes. Per-class near-orthogonality is d-uniform in practice, as the kit
predicts.

**Confirmed (X1):** the conjugation relation `T_{d−j}(t) = ρ^j(−1)\,
\overline{T_j(−t)}` (exact, verified at d=4 and d=8) closes the one
structural hole in the kit — the all-odd classes reduce to mixed moments of
`T_j` at `±t`, still fixed-variety objects. Measured (X2): the all-odd class
`(1,1,3)` vs `(3,3,3)` sits at `|F_3|/p^{5/2} ∈ [0.3, 1.6]` — bounded.
**Every class type is now within the kit's reach.**

## 2. So what does "uniformity in d" — the prize gap — actually still need?

Here the accounting gets interesting, and honest. Per-class bounds with
absolute constants give, summed over the `∼ d^5` selection-allowed non-paired
tuples: `R_3^{\mathrm{np}} ≤ d^5·Cp^{5/2}/d^6 = Cp^{5/2}/d ∼ p^2` at
`d ∼ √p`. The truth is `R_3 ≈ D_3 ∼ p^{3/2}`. **Per-class bounds alone are
`√p` short — (V) has a second layer.**

**Layer 2 = cancellation across classes.** If the class values `F_3(J;J′)`
had independent random phases, the ensemble would contribute
`∼ p^{5/2}·d^{5/2}/d^6 = p^{5/2}/d^{7/2} ∼ p^{3/4} ≪ D_3` — square-root
cancellation across the twist coset *more than suffices*. Measured (X4):
sample coherence `|Σ F_3|/Σ|F_3| = 0.065, 0.098` at n = 300, 200 samples —
**consistent with pure random phase** (`1/\sqrt n ≈ 0.06, 0.07`). And in the
full ensemble the suppression is even stronger: `R_3` lands *below*
`6s^3 + N_3` (the leading diagonal overcounts by `O(s^2)`), so the entire
non-paired ensemble nets out inside the diagonal's subleading corrections.
(The script's printed "suppression factor" is floored by this and should be
read only as "≥ enormous"; the honest statement is: non-paired total ≤
`O(s^2)` against a no-cancellation budget of `∼ p^2`.)

## 3. The elegant reformulation (the polarity flip)

So (V) at the first stratum decomposes as:

> **(V, k=3) = [Layer 1: per-class near-orthogonality — d-uniform,
> fixed-variety Weil II, four classical tools, several classes PROVED]
> × [Layer 2: square-root equidistribution of the class phases over the
> twist coset].**

Layer 2 is precisely a **Katz Convolution-and-Equidistribution statement**:
the class value is the twisted sum of a *fixed* object (the matching variety
with its additive phase), and the twist ranges over the coset of characters
trivial on `μ_s`; the claim is that the resulting Weil *error-angles*
equidistribute enough for square-root cancellation over the coset. This is
exactly the shape of Katz's Mellin-equidistribution theorems ("angles of
twisted sums equidistribute as the character varies"), whose natural
asymptotic is `d → ∞`.

**The polarity flip.** In the ξ-family monodromy picture, growing `d` was
the enemy (rank and Swan conductor grow; sweep #13's [NOT FOUND]). In the
two-layer picture, the geometry is `d`-free and `d` appears only as the
**size of the averaging set — bigger `d` means more equidistribution, not
less.** The prize shape `d ∼ √p` is on the *favorable* side of a C&E-type
theorem. This is, I believe, the first formulation of the gap in which the
growing parameter helps.

It also makes sweep #15's verdict actionable rather than disappointing:
"Katz C&E = Tannakian home, cross-orthogonality predicted but not packaged"
— the unpackaged statement is now named: *quantitative equidistribution of
twisted-matching-variety angles over a coset of size `d`, jointly in the six
twist slots*. That is the single sentence to hand the Katz school.

## 4. Honest risks

- C&E as published is qualitative (fixed object, all characters, `d → ∞`);
  we need **rates** (square-root in the coset size) and **jointness** (six
  twist slots linked by the selection rule). Both are new work — but of
  equidistribution type, not rigidity type.
- Layer 1's d-uniformity is *proved* only for the class shapes worked at
  d=4; the generic-twist classes are measured-uniform (X3) with the kit
  giving the mechanism — turning that into a uniform theorem-schema is
  writing, plus one new moment bound per structure type.
- The `k`-growth wall (dim `V_k` grows; Betti constants `C(k)`) is untouched.
  The C&E route's answer would be the Gaussian *law* (all fixed `k` at
  once); `k ∼ s` uniformity remains the deepest open layer, as always.

## 5. Plan deltas

1. **Deprioritize** the remaining d=4 class grind as a goal in itself
   (it no longer attacks the gap; X1's conjugation shows the structure).
   Keep it only as material for the write-up.
2. **New A-track head: the Layer-2 problem statement** — one page, C&E
   language, with the X4 coherence measurement as evidence — appended to
   the circulation doc. This becomes the outreach centerpiece together
   with the proven stratum.
3. **Cheap decisive experiment next**: the class-phase equidistribution
   test — histogram the *angles* of `F_3(J;J′)` over the full coset at
   moderate d (not just coherence), test against uniformity, and check the
   selection-rule-linked joint statistics. If angles are provably-shaped
   (e.g. Gauss-sum-angle sums), Layer 2 may partially reduce to known
   Gauss-angle equidistribution.
4. **Sweep #16** (when wanted): quantitative/effective versions of Katz
   C&E and Mellin equidistribution — rates over subsets/cosets of the
   character group; joint equidistribution of several Mellin transforms.
