# PRIZE ROUND 620 — THE FUSED DICTIONARY BANKED (ultrametric collisions = Merkle verification = FRI+AIR), A CORRECTION TO R619 OWNED (the co-equation was missing `m³`; corrected: **`e₃(M) + m³ = m·Z_e + (1+|M|+C(|M|,2))·Z`**, hand-verified on the family), and the FLATNESS LEMMA HALF-PROVED: the exact no-tie depth split `[P]`, the base classification `|M| ≤ 2` = **sibling pairs only** `[P]`, and the two-bit descent step `[P]` — the remaining assembly is the induction's write-out

**2026-08-27. Banked at instruction. Three contents: (A) the dictionary developed in
discussion since R619 — collisions, Merkle verification, FRI+AIR — recorded; (B) a correction
to R619 §1, owned; (C) the symbolic proof of the flatness lemma's components.** No experiments
were run; the two verifications in (B) are displayed hand computations.

---

## A. The fused dictionary `[record of the discussion; exact]`

**Collision (R608 form):** two runs of the three-leaf adder indistinguishable below the last
branching — sums in one bottom cherry. **Dichotomy, metrically:** the walk difference `D` (base
sums) satisfies `D = 0` (aligned — the collision lives in the fold's forgotten twin bit) or
`D ∈ hℤ∖\{0\}` (carry-trade — shallow column differences assembled into depth by exact
scale-by-scale cancellation, the borrow as witness). **Merkle reading:** verification depth *is*
2-adic valuation — `v₂(D)` = rounds survived; the carry is the running digest; full subtrees
are indistinguishability-funding for trades; the collision habitat is "full minus one subtree
plus one cherry." **FRI+AIR equivalence:** FRI is the register side (levels = rounds; the twist
= the challenge, derandomized by Galois — the offset equivalence is challenge-independence);
AIR is the trace side (carry transition, word bits as boundary — "AIR sets the sign" literal);
the two forgery mechanisms are exactly the two kernels — **what FRI forgets, AIR pins; what AIR
permits, FRI prices** — and rigidity is their empty intersection over twin-free leaves. The
campaign's two phases are the FRI phase and the AIR phase of one soundness proof; the seam is
MCA's collinearity at the coefficient level; `v_𝔮(e_j)` is the soundness error.

## B. CORRECTION to R619 §1 (owned)

R619's polar expansion of `γ₂(Z+m)` omitted the square term: correctly
`e₂(S) = Z_e + |M|Z + m² + e₂(M)`. Rerunning the four-line `Z`-calculus:

> ### **`e₃(M) + m³ = m·Z_e + (1 + |M| + C(|M|,2))·Z`** — the collision condition says `e₃` of the missing set agrees with the **cube of its indicator** up to class-sums; equivalently the ternary object `σ₃(m) + m·γ₂(m)` is deep. R619's headline ("one condition on one set") stands; its right-hand side was wrong.

**Hand verifications:** the `h=8` family member (`M = \{3,7\}`: both sides `0` ✓) and the
`h=16` gap-4 member (`M = odds∖\{1,5\}`: both sides reduce to `Z_e` at the child level via
`m₁³ = (Z+(1+x'²))³ = (1+x'²)³ = Z_e` ✓) — the flawed equation failed the second check; the
corrected one passes both.

## C. The flatness lemma — components proved

- **The no-tie depth split** `[P]`: in `𝔽₂[w]/(w^h)` over its even subring, an element
  `u(w²) + w·v(w²)` has `v_h = \min(2v_H(u), 2v_H(v)+1)` **exactly** — the two arms have
  opposite parities, so ties are impossible; the mod-2 chain ring is cleaner than the
  characteristic-zero case.
- **Base classification `|M| ≤ 2`** `[P]`: `M = ∅` is the full-circle stratum; `|M| = 1` is
  impossible (a unit monomial can never be deep); `|M| = 2`: the condition reads
  `(x^a+x^b)³ = m·Z_e + cZ`, and case-by-case in one line each — same-parity non-sibling gives
  a four-term element that no class-sum matches; opposite parity likewise; **sibling pairs
  alone survive** (`(1+x^{h/2})³ = 0` and the constant `c` vanishes): the complement class,
  with its congruence, is the complete `|M| = 2` classification.
- **The descent step** `[P]`: the corrected invariant `Φ(M) = σ₃(m) + mγ₂(m)` splits through
  the `\{1,x\}`-basis with the no-tie lemma: flatness at `h` forces the two bracket components
  of `Φ` into an explicit two-dimensional deep set at `H` — a **two-bit state**, exactly as
  conjectured, now with the correct invariant.

**What remains** `[open]`: the induction's assembly — the state-transition bookkeeping of the
two-bit descent down to the `|M| ≤ 2` base, whose closure is the co-ball law's `⊆` direction.
The base and the step are proved; the write-out of the transitions (finitely many, each a
displayed evaluation) is the remaining work, and it is bounded.

## D. Fences

(A) is a record; its identifications were proved in prior rounds. (B)'s correction is
established by derivation and two hand checks — a numerical sweep should confirm it when
experiments resume, and R619 §1–§3 must be read with the corrected right side (the complement
corollary survives; the "deep-support bound" needs restating against `e₃ + m³`). (C)'s three
items are proved as stated; the assembly is open. **The prize is not proved.**
