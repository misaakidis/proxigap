# PRIZE ROUND 595 — THE TRANSFER DETERMINANT AND THE COLLINEARITY VERDICT: the merge acts on FRI half-vectors by the sibling's transfer matrix whose DETERMINANT is the folded locator (the fold IS a determinant; its nonvanishing = the pair divisor = AIR nondegeneracy) — so FRI+AIR give rigidity of the MAP, while record-death is a COLLINEARITY of the children's 1-jets (the literature's "collinearity of proximates", at the coefficient level); and THE MONOMIAL-SHADOW LEMMA: `e₂` of a pair-free mass-3 configuration is NEVER a signed monomial — the first proved boundary of the one-bracket conjecture

**2026-08-27. Symbolic round, on R594 §4's conjecture: individual bracket death on the core
(`α, β ≥ 3`) never happens — every measured death has a mass-2 (monomial) partner.** This round
answers the two mechanism questions posed ("determinant? do FRI+AIR give rigidity?") exactly,
and proves the first piece of the conjecture's boundary. Derivations checked against the bracket
forms throughout (exact agreement).

---

## 1. THE TRANSFER DETERMINANT — the fold is a determinant `[P]`

Write each child's locator in FRI halves, `F_V(t) = A_V(t²) + t·B_V(t²)`. The merge acts on the
half-vector of `A` by a matrix built from `B`:

> ### `(A_U, B_U)ᵀ = M_B · (A_A, B_A)ᵀ`, `M_B(u) = [[A_B(ζ'u), ζu·B_B(ζ'u)], [ζ·B_B(ζ'u), A_B(ζ'u)]]`, and `det M_B = A_B(ζ'u)² − ζ'u·B_B(ζ'u)² = G_B(ζ'u)` — **the sibling's FOLDED locator, twisted. The fold is the determinant of the merge.**

Its nonvanishing is automatic (a product), and its *coefficient* nondegeneracy is the pair
divisor `Res(A_B, B_B) ≠ 0` — the AIR consistency of the two halves. **Answer to "do FRI+AIR
give rigidity?": they give rigidity of the MAP** — the merge is invertible on half-vectors,
which is binding, re-derived — **but not of the RECORDS**: a record can die without the map
degenerating, because record-death is a collinearity, not a singularity:

> ### `X₃ = [u]\big(B_A(u)·A_B(ζ'u)\big) = 0 ⟺ (e₃(A), e₁(A)) ∥ (−ζ'e₂(B), 1)`, and `Y₃ = [u]\big(A_A(u)·B_B(ζ'u)\big) = 0` likewise — **the seam is the anti-alignment of the children's 1-jets at the fold's base point `u = 0`**: `(\log B_A)'(0) = −(\log A_B^{tw})'(0)`, i.e. `e₃(A)/e₁(A) = −ζ'e₂(B)`. Joint death anti-aligns both the sum and difference invariants `λ = e₂ + e₃/e₁`, `μ = e₂ − e₃/e₁`: `λ(A) = −ζ'λ(B)` and `μ(A) = −ζ'μ(B)`.

B171's Ψ-ratio is hereby identified: it is the log-derivative of the odd FRI half at the fold's
base point. And the seam is recognized as the coefficient-level core of the literature's own
obstruction — [Hab24]'s *collinearity of proximates* / [GG25]'s line-decodability: **proving the
seam lemma is proving the collinearity exclusion that MCA needs, in the exact-arithmetic
regime.** The prize focus is unchanged by this round; it is sharpened.

## 2. THE MONOMIAL-SHADOW LEMMA `[P as marked]`

Every measured bracket death has the form `e₃(A) = −ζ'e₁(A)·(signed monomial)` — the partner
`e₂(B)` degenerate (`β = 2`), so the product is a **translate** of `e₁(A)`. The conjecture says
translates are the only shadows. Its boundary, proved:

> ### **(β = 3, full)** For pair-free `B` of mass 3, `e₂(B)` is never a signed monomial. *Proof.* `e₂(B) ∓ ζ^s = 0` is a vanishing 4-term sum of signed domain points, which must decompose into antipodal pairs (the basis statement). Any decomposition either cancels two `e₂`-terms — but every two of the three terms share an index, so their cancellation reads `y_k ≡ y_l + h'`, an antipodal pair in `B`, forbidden — or cancels one term against the monomial and leaves two `e₂`-terms to cancel each other: forbidden again. ∎
> ### **(β ≡ 0, 1 mod 4)** `e₂(B) ≡ C(β,2)` and a signed monomial `≡ 1` in the residue field, so `C(β,2)` must be odd: masses `β ≡ 0, 1 (mod 4)` are excluded by parity.

Open: `β ≡ 2, 3 (mod 4)`, `β ≥ 6` — there the parity passes and the 4-term structure argument
must be replaced by the general one (a signed monomial forces the lifted 2-sums to wrap, by the
wrap lemma, and the wrapped column structure is not yet closed).

## 3. The mechanism verdict `[assessment]`

Rung 2's immortality was **multiplicative** (a product in a domain). The seam is not a product
but a collinearity, and the measured deaths occur exactly when one factor collapses to a
monomial — a **translate**, the unique lattice-preserving convolution. The conjecture's
mechanism is therefore a **translate-vs-convolution dichotomy**:

> ### convolving `e₁(A)` with a genuinely spread factor (`e₂(B)`, `β ≥ 3`) produces an element that `e₃(A)` can never match; only translates can shadow. The open kernel of the one-bracket conjecture is a width statement: convolution by a spread pair-free `e₂` strictly increases a width invariant that the passage `e₁(A) → e₃(A)` cannot absorb.

The candidate width invariant must be counting-free; the frame's own candidates are the column
occupancy pattern (wrap lemma, R594 §1) and the jet-polygon shape (R594 §3). Identifying the
right one is the next round's single task.

## 4. Fences

§1 is identity-level and checked against the bracket forms (exact agreement, including the
twists); the collinearity identification is algebra, and the literature parallel is a frame, not
a theorem. §2's `β = 3` case and the parity case are proved; `β ≡ 2, 3 (mod 4), β ≥ 6` is open;
and the monomial-shadow lemma is a **boundary** of the one-bracket conjecture, not the
conjecture (death with `β ≥ 3` requires `e₂(B)` to equal a specific ratio, not a monomial —
excluding monomials excludes only the observed mechanism, it does not yet exclude others). The
one-bracket conjecture itself remains open, as does the seam lemma. No experiments were run.
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The width invariant of §3: for pair-free `B` with `β ≥ 3`, prove a counting-free lower
bound on the column occupancy of `e₁(A)·e₂(B)` exceeding what `e₃(A)`'s columns can present —
the wrap lemma applied to the *quotient* relation; **(b)** finish the monomial-shadow lemma
(`β ≡ 2, 3 mod 4`): the wrapped-column structure of a would-be monomial `e₂`; **(c)** when
experiments resume: the `n = 32` exhaustive residue-cell census deciding the one-bracket
conjecture empirically — still the cheapest decisive measurement.
