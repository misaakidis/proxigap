# THE PROTOCOL — unique decoding on smooth domains via the Merkle fold

**2026-08-30. The S lane's capstone (S001–S026).** Companion to `SAFETY.md` (the safety half,
link-indexed) and `THE_PROOF.md` (the δ\*/budget arithmetic). This document states the unique
decoding protocol that the smooth domain carries natively, with honest statuses:
**[T]** derived + machine-asserted · **[M]** measured, no proof · **[D]** derived symbolically,
assert owed · **[C]** open.

---

> ## **2026-09-05 — status after O026 §§79, 81.**
> **ℤ-safety(3) is proved** (`notes/PRIZE_PROOF_O026_20260902.md` §79: no pair-free `T ⊆ ℤ/2h`, `|T| ≥ 3`, has
> `e₃(T) = 0` over `ℤ`). What the **two-digit** protocol below needs for binding at the ramified place is the stronger
> **mod-4** statement (the triple-sum count never `h`-periodic mod 4, `SAFETY_CHAIN` §0) — `[T-enum]` at `h ≤ 16`, `[M]` at
> `h = 32`, **open above** (O026 §81(a)–(b)). **Closed form:** a record carried to `k = ⌈\log₂(C(h,3)+1)⌉ ≤ 3\log₂ h`
> digits (one machine word per coefficient) binds unconditionally from the proved theorem, because a mod-`2^k` zero of
> coefficients bounded by `C(h,3)` is an exact zero (O026 §81(c); the compiler at depth `k` is the same unit-division
> argument, assert owed). At the deployed prime, binding = ℤ-safety(3) (proved) + TIV, the **count** of `p`-silent records against the budget
> (quantitative — exact avoidance is impossible once `3^h > p`; `THE_GENERAL_CHAIN.md` §6–§7). The footer below is superseded accordingly.

## 1. The picture in one paragraph

A smooth domain is a complete binary fold tower, and a Reed–Solomon word on it is a set of
leaves. Merging is the tower's one operation; **the digit expansion of any object is its Merkle
transcript** through the tower, so *the trace is the digits*: one digit index = one path, and
the co-ANF digit `d_k = Σ_{s⊇k} f_s` is the subtree aggregation along the path `k`. The
transform is invertible level by level — **Pascal mod 2 is the κ-fold tensor power of the
single 2×2 merge `[[1,0],[1,1]]`** — so a verifier holding the root and the trace decodes every
merged cell uniquely, by unit division, all the way to the leaf: **deterministic decoding, with
no sampling anywhere**. All security content is algebraic: the commitment binds exactly when no
configuration can make the record silent — and that is the safety theorem.

## 2. The objects

- **Domain**: `μ_{2h} ≅ ℤ/2h`, `h = 2^κ` (smoothness = the tower exists at every level).
- **Word**: a pair-free configuration = a set `T ⊆ ℤ/2h` with no two elements `h` apart (the
  sign is the top address bit — the elementary form, SAFETY §1½ `[T]`).
- **The tower**: the fold `π` (a ring map) halves the conductor; states at intermediate levels
  are coarse multisets (shadows); the shadow tower of a word is **canonical** (S021).
- **Rings**: `𝔽₂[x]/(x^n−1) = 𝔽₂[w]/(w^n)` per level; `ℤ/4` for the second digit. Two deck
  maps, not to be conflated (S024 `[X→P]`): the **shift** `x^{n/2}·` (module map; twins) and
  the **negation** `σ_{n/2+1}` (ring involution; signs).

## 3. The frame theorems

- **Pascal = (one merge)^{⊗κ}** `[D — Lucas restated]`: triangularity is per-level; the 2-adic
  ultrametric is the induced filtration; the strong antichain mod 2 is the invertibility of a
  tensor product of invertibles.
- **Digits are the transcript** `[D]`: the digit transform computes, at every node, the fold
  value and one child — a parent and a sibling: a Merkle opening's data.
- **The two digits** `[D]`: digit 0 is the tree's **values** — linear, invertible, the complete
  and solvable *phase* theory; digit 1 is the tree's **meets** — the carry of one merge is the
  lattice meet `a ∧ b` of its children, the single nonlinearity, one per node. **The kill class
  is a Merkle sum of meets** (`digit₁(Σ\text{bits}) = Σ_{\text{nodes}}(\text{left}_0 ∧
  \text{right}_0)`, tree-independent), and the root's meet has no node above it to absorb into
  — the one-more-carry principle as tree geometry.

## 4. The protocol

- **Commit**: the root record (the folded aggregates; per level, the phase hands down a solved
  first-order equation `A′·b^* = Q′` — the member's own top bits are the witness, `[T]` S004/S006).
- **Open/Decode**: the trace = sibling data along the path (= the digits); each merge inverts
  by unit division (`1`-units in a truncated ring); **completeness: root + trace identifies the
  word, uniquely and deterministically** `[P — two lines; verified end-to-end at the measured
  merges]`.
- **Verify**: recompute the fold chain upward; build and verify are the two evaluation orders
  of one recursion.
- **No sampling**: FRI-style spot checks are replaced by the algebraic emptiness of the
  vs-zero branch (§6).

## 5. Rigidity, measured

- **Fiber law** `[T at the measured merges]`: member lifts over a coarse state form ∅ or a
  coset (Frobenius: the system is affine in the revealed bits).
- **The alphabet is thin**: at `16→32`, of 43,046,721 coarse states, 133,639 are collisions and
  **344 are fertile**, reconstructing the census exactly (`656 = 240·2⁰ + 104·2²`); at `8→16`,
  `40 = 24·2⁰ + 4·2²`. Three letters: the spine (unique lifts; base equation `σ₃(f) = f³`
  `[T]`), the A-letter (full cubes), the C-letter (the first proper cosets).
- **Sterility of injectivity** `[M, exhaustive at the measured merges]`: injective collision
  states are never fertile — every member's shadow has a doubled cell (a twin); *only twins
  absorb carries* (the transfer, S011).
- **Coherence** `[T]`: collisions project to collisions; failure never descends.

## 6. Binding

A fake opening forces, at the deepest agreeing node, a silent nontrivial branch — so **position
binding ⟺ the vs-zero branch is empty at every node and both digits ⟸ the safety theorem**,
and only it (the classification of the honest alphabet is *not* needed for soundness). The open
statement, in the protocol's own vocabulary `[C]`:

> **the per-node meets of a pair-free cloud cannot be gauge-summed to zero at every class** —
> equivalently `F ∉ im(A)` for every phase member (`F = fold` of the count-excess digit;
> `A` = the carry's gauge-derivative; the gauge = the per-point lift choice = the sign word).

## 7. The two-digit decode

Mod 2 decodes supports (the values layer — the phase, support-only `[T]`); mod 4 decodes signs
(the meets layer — the kill). Two digits suffice `[T]`, with the one-symbol reason
`β∘β = 0` `[D]`. The certificates are the gauge-invariant observables; the certificate tower is
the ultrametric filtration of the dual; the fold-depth spectrum of the system equals the banked
pushdown spectrum verbatim (`{1:16, 2:64, 4:576}` at `h = 32`) `[T]`.

## 8. The mod-p face

Everything above is over ℤ (2-adically). The deployed protocol reduces mod `p`; the structural
half is characteristic-free (a cyclic 2-group extension never splits; the antichain determinant
is nonzero mod every odd `p`), so **the only remaining freedom is `p` dividing the integer
invariant — TIV**, quarantined exactly as `THE_PROOF.md` holds it, with the census-vs-budget
arithmetic (`δ*`) unchanged on the attack side.

## 9. Status — what is pending for the safety proof

1. **The one open statement `[C]`** (five equivalent costumes, one content): the meet statement
   of §6 = `F ∉ im(A)` on phase members = the folded carry law = the twin law at both digit
   layers ("injectivity is sterile") = the exit. Reduced instances: the **spine case**
   `R ∉ (σ₃+f²)W` (`[T]`-reduction, statement open); the induction architecture (minimal
   criminal → the surviving branch is the twinned case, on friendly terrain) stands ring-internal.
2. **The assert stack `[D→T]`** for the symbolic arc (SAFETY §8.12–16 + S023–S026): the
   meet-sum form of `F` vs the R700 expansion; the meet-norm commutator; the Tate-form
   equivalences; the `rank(A)`/collapse-ladder `L_j` measurements and their Lucas derivations;
   the gauge anomaly package. All cheap, none blocking the statement, each falsifying one line
   if wrong.
3. **The write-up**: the chain (three atoms → one defect `D(f) = σ₃(f) − f(e₂+f²) ≢ 0 mod 4` →
   the frame → the open exit), this document, and eventually the Lean formalization (the
   repository's product).
4. **Theorem B (TIV)**: finite, per named prime, outside the ℤ-safety chain — no new
   mathematics pending, only the computation at the named primes.

Everything else — censuses, merge maps, spectra, the Arf structure theory, the collapse ladder
— is scaffolding: verified instruments that located the theorem and will be absent from its
final text.

## 10. Sources

`notes/PRIZE_PROOF_S001..S026` (the lane), `notes/SYNTHESIS_THE_CARRY_CLASS_20260830.md`
(S001–S015 consolidated), `SAFETY.md` (the canonical safety ledger; §1½ carries the S-lane
blocks and §9 the owned corrections — S020's splice, S024's two decks, S025's Hadamard cascade),
`experiments/s00*` (all machine asserts, zero failures where run).

**Superseded 2026-09-05 (banner above): ℤ-safety(3) is proved, the two-digit binding statement (mod 4) is not, and the `3\log₂ h`-digit binding is a theorem. Original footer:** Safety(3) is not proved; the prize is not proved. The protocol is complete and deterministic;
its binding is exactly the one open statement above.**
