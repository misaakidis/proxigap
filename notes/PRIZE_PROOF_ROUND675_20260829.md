# THE PRIZE — ROUND 675 (2026-08-29): **THE MEMBERSHIP QUESTION, AND THE PROTOCOL TEMPLATE** — the tower decomposition is the quotient trick, the image has a splitting normal form, the carry is the wrap-discrepancy, and the missing lemma should be written as round-by-round soundness

**Symbolic round — no computations run.** Continues R674 (the lifting operator is the kill
operator). §6 lists the asserts owed, including one falsifiable prediction.

---

## 1. THE TOWER DECOMPOSITION IS EXACT `[P]`

Write a fine point `a = a' + g·α`. In `𝔽₂[Y]/(Y^{2g}−1)`, `Y^g = 1 + w^g` with `(w^g)² = 0`, so
`Y^{gt} = 1 + (t mod 2)w^g`, and the coarse phase kills the leading sum:

> ### `e₃(S) = w^g · ( C + Ψ(d) )`

`w^g = 1+Y^g` is the imaginary hyperplane (R659), `d` the new-bit vector, `C` the middle-band
carry. **The fine phase = the coarse phase + exactly one equation in the ideal** — the levels are
independent conditions, which is what the induction needs. This is the **AIR quotient trick**:
divide the constraint by its vanishing element and require the quotient to be a polynomial;
iterating it is the digit expansion of `e₃` along the tree.

## 2. THE IMAGE IN SPLITTING FORM `[P]`

For `d = e₁(T)`, `T ⊆ S'`, `U = S'∖T`:

> ### `Ψ(e₁(T)) = e₃(T) + e₁(T)·e₂(U) = e₃(U) + e₂(T)·e₁(U)`

(the two forms differ by the coarse phase). Hence **the lift exists ⟺ some partition
`S' = T ⊔ U` gives `e₃(T) + e₁(T)e₂(U) = C`** — the same bracket as the cross-carry/sibling
system, since both arise from splitting a set and counting triples. Special cases check out:
`T = S'` gives `Ψ(e₁) = e₃ = 0`; `T = {p}` gives the column `y^p e₂(S'∖p)`.

## 3. WHAT THE CARRY IS `[P]`

> ### `C = (e₃^{+} − e₃^{−})/2 (mod 2)` — the halved discrepancy between the two wrap conventions (`X^g = +1` vs `X^g = −1`).

This is why every wrap-sign bug in the program has landed exactly here; the convention is the
first thing to verify.

## 4. WHY `ε` IS BLIND ON THE SYMMETRIC STRATUM `[P — derived, not observed]`

If the coarse data is negation-closed, `a ↦ g−a` swaps the outer bands and fixes the middle, so
`T₀ = T₂` and **`ε(C) = C(m,3) mod 2`**, odd only for `m ≡ 3 (mod 4)` — a mass the phase law
forbids. So the `ε`-obstruction is *identically inactive* on symmetric configurations, and active
exactly on asymmetric ones. The long-measured blindness of `ε` to the Gaussian/invariant stratum
is now a two-line derivation.

## 5. THE PROTOCOL TEMPLATE (FRI/AIR), AND WHAT IT PRESCRIBES

- **Round-by-round soundness is the missing template.** The banked slack law
  (`σ′ = σ/2 − u`) is round-by-round soundness for the rung layer. The defect layer needs its
  analogue, and the framing supplies a free half: the coboundary commutes with the fold
  (`c(πf) = π(c f)`), so the defect only *shrinks* going coarse and is **zero at the root** — a
  builder must grow it while descending, and each increment must be paid at its level. **Restate
  the borrow bound as a defect-growth law.**
- **Trace-width accounting.** Builder freedom is constant (`m` bits/level, one address bit per
  point); constraints double (`2^k` bits/level). The crossover is where **cells outnumber points**
  (`2^k ≈ m`): under-constrained above it (fat coarse censuses), surplus doubling below it. At the
  leaves the deficit is `≈ h − m`, small exactly for dense configurations — the horizon, where the
  banked all-indices rigidity theorem already sits. Two accountings agree on where the boundary is;
  remaining classification work belongs at **high mass**.
- **Why a classification and not a probabilistic argument.** In FRI the challenge is random and
  post-commitment. Here the "challenge" `C` is a **deterministic function of the committed coarse
  data** — the prover chooses their own challenge — so soundness cannot be amplified and must be
  enumerated. This is the banked batching impossibility, now with a one-line reason.
- **Presentation.** Write the safety half as a **verifier algorithm plus a completeness theorem**:
  fold the carry to the root, read one orbit-sum parity; then prove it always rejects. The
  admissible-prime certificate *is* that final read.

**Caution (overclaim to avoid):** node injectivity says the fold determines the children; it does
**not** make the certificate map injective. The certificate's non-injectivity is the census
collapse. The protocol analogy supplies templates, not theorems.

## 6. FENCES — asserts owed

(i) **The `g = 8` prediction**: `S' = {1,2,3,5,6,7}` is a coarse collision (counts 2,2,4,2,2,2,4,2)
with 17 of 20 triples in the middle band, so `ε(C) = 1` — therefore **no set at conductor 16
projects injectively onto it** (all 64 lifts must fail). One cheap check that tests §1, §3 and §4
at once. (ii) `Ψ(e₁(T))` splitting form on random splits. (iii) the middle-band convention.
(iv) the census growth factorization of R674 §4. (v) `ε(C) = C(m,3)` on negation-closed data.

**Safety(3) is not proved; the prize is not proved.**
