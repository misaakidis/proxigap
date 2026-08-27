# PRIZE ROUND 591 — THE SEAM FORM: the low-rung program compresses into THREE level-1 objects (`T`, `t`, `σ`) and TWO identities; all odd syndromes are the Galois orbit of the binding readout (nonzero, free); rung 3 is ONE equation `6e₃ = T³ + 2σ₃(T) − 3T·t` with NO subcases; its split IS the pair, the cross terms are the siblings' FROBENIUS CARRIES; corollary, proved in one line: THE FAILURE NEVER DESCENDS; and the divisibility consequence `T | 2σ₃(T)` — the residue forces the readout's prime support to be `⟨3⟩`-orbit-closed

**2026-08-27. Symbolic round, answering "it's getting complicated — there must be a more
generalized, elegant, elementary way".** Correct, and here it is. R588–R590's digits, classes,
families and carries are the **certificate route** — necessary conditions extracted layer by
layer, and layers have cases. The **proof-shaped route** has no cases: the entire low-rung
program is three objects and two identities, rung 3 is a single equation, and its Merkle descent
is a single computation whose cross terms turn out to be *named* objects (the children's
Frobenius carries). Every identity below is checked against the previously derived bracket form —
they agree exactly. No experiments, by request; none are needed (everything is an identity).

---

## 1. The three objects and the two identities `[P]`

Per configuration (equivalently per Merkle node):

- **`T := e₁(U)`** — the binding readout (rung 1: nonzero, injective — R587 §1);
- **`t := Σ_{x∈supp U} ζ'^x ∈ ℤ[ζ_{n/2}]`** — the **fold readout**: the squaring map kills signs,
  so the fold of the word is the support, and `t` is the support's own readout **one level down**;
- **`σ_b`** (`b` odd) — the odd twists (L3), acting on readouts semilinearly.

The two identities:

> ### **(Frobenius carry)** `T² = t + 2e₂` — the only relation between a node's readout and its fold's, and the carry **is rung 2's object**.
> ### **(Syndrome orbit)** `p_b = σ_b(T)` for every odd `b` — **all odd syndromes are the Galois orbit of the single binding readout.**

**Corollary (the odd-trace theorem).** Odd powers are affine automorphisms of the domain
preserving pair-freeness, so by rung 1: **`p_b(U) ≠ 0` for every odd `b` and every nonempty
pair-free `U`.** One line, every mass, every conductor. Via Newton, every odd rung then reduces
to a single polynomial equation in `{T, its conjugates, fold readouts, lower e's}`.

## 2. THE SEAM EQUATION — rung 3 with no subcases `[P]`

Newton at `j = 3` (`6e₃ = p₁³ − 3p₁p₂ + 2p₃`) with `p₁ = T`, `p₂ = t`, `p₃ = σ₃(T)`:

> ### `6·e₃(U) = T³ + 2σ₃(T) − 3T·t.`   Rung 3 says this **never vanishes** (pair-free, residue masses). Equivalently, using the carry identity: `σ₃(T) = T·(t − e₂)`.

The second form re-derives B171's Ψ-ratio theorem in one line — the "one shared `R`" *is*
`t − e₂`, the fold minus the carry — and B157's ×2/×3 mechanism is now literal: the equation's
only actors are the fold (`t`, the ×2 side), the twist (`σ₃`, the ×3 side), and the readout. B170's
two-equation terminal system is this single equation's shadow (§3).

## 3. The Merkle descent of the seam — the cross terms are the siblings' carries `[P]`

Split `T = T_e + ζT_o` and `t = τ_e + ζ'τ_o` (the children's own fold readouts). Computing the
`{1, ζ}` components of `Φ := T³ + 2σ₃(T) − 3T·t` and subtracting the children's seams
`Φ(W_e), Φ(W_o)` — every cross term collapses via the **children's carry identities**
`T_o² − τ_o = 2e₂(W_o)`, `T_e² − τ_e = 2e₂(W_e)`:

> ### `comp₁ = Φ(W_e) + 6ζ'·e₁(W_e)·e₂(W_o)`,  `comp₂ = ζ'·Φ(W_o) + 6·e₁(W_o)·e₂(W_e)`.

Dividing by 6: `e₃(U) = 0` ⟺ `e₃(W_e) = −ζ'e₁(W_e)e₂(W_o)` **and**
`e₃(W_o) = −ζ'⁻¹e₂(W_e)e₁(W_o)` — **exactly the coupled pair** (R581 §3 = B172), re-derived with
its cross terms *identified*: they are the sibling's rung-2 carry times the child's rung-1
readout. One computation, zero case analysis, and it reconciles the Newton form with the bracket
form on the nose.

## 4. Corollary: THE FAILURE NEVER DESCENDS — proved `[P]`

The descent *pins* the children: if `e₃(U) = 0` with both children of mass ≥ 2, then

> ### `e₃(child) = −(unit)·e₁(child)·e₂(sibling) ≠ 0` — by rungs 1 and 2 and the domain property. **A vanishing parent has non-vanishing children, with their `e₃`-values pinned to explicit products of solved-rung objects.**

This turns R585 §4's measurement ("the failure never descends — 0% in all five cells") into a
one-line theorem for `j = 3`, and gives the core reduction (both masses ≥ 3, R587 §3(b)) as the
degenerate case: mass ≤ 2 makes the left side `0`, forcing a child empty or a sibling of mass
≤ 1. The failure is created **at** the seam — never inherited — which is the exact sense of the
Merkle intuition: each level's rigidity is a property of one merge, and the induction's only
enemy is the seam equation itself.

## 5. The divisibility consequence — the ⟨3⟩-orbit wall `[P]`

From `2σ₃(T) = T(3t − T²)`:

> ### **`T` divides `2σ₃(T)`** in `ℤ[ζ]`. Since `(2)` is purely `𝔮`-adic and `σ₃` preserves `v_𝔮`, every prime `𝔭 ∤ 2` in `T`'s support gives `σ₃⁻¹𝔭` in `T`'s support: **away from 2, the prime support of the binding readout is closed under the `⟨3⟩`-orbit** — and `3` has order `2^{k−2}` in `(ℤ/2^k)^×`, so orbits are half the group.

A ternary readout (coefficients `0, ±1`, support size `m`) whose prime support carries full
`⟨3⟩`-orbits is exactly the object B159 bounds (minimum ternary weights of cyclotomic codes): the
residue forces `T` into a small cyclotomic code, and the code's minimum weight pushes back
against the mass. This is the elementary, non-archimedean form of the size obstruction — the
elegant continuation, in place of R590's carry bookkeeping.

## 6. THE SKELETON — the Merkle induction, minimal form `[the round's answer]`

- **Leaves bind** (rung 1: coordinates are the word).
- **Merges preserve rung 1** (basis split — lossless) **and rung 2** (the carry is a product of
  readouts plus descent; two lines).
- **Rung 3 is the seam equation** — one identity in `(T, t, σ₃)`, self-similar under the split
  with inhomogeneity `= 6·(unit)·readout·carry` of the siblings — nonzero, which is why failures
  never descend and why the only battlefield is one seam at a time.
- **Higher odd rungs**: Newton + the syndrome orbit (§1) reduce them to seam-type equations; the
  banked machines (B155) route them into rung 3.
- **The single remaining brick, in its minimal form**: *no pair-free word solves
  `σ₃(T) = T·(t − e₂)`.* Its structural handles: the pinned descent (§3–§4), the ⟨3⟩-orbit wall
  (§5, → B159), and the mod-3 shadow (B172).

R588–R590 stand as the certificate layer (their digit and family statements remain true and
useful for finite conductors), but the **proof program should attack the seam equation, where
there are no subcases at all.**

## 7. Fences

Everything here is identity-level algebra: §1–§5 are proved as stated, and §3 was verified
against the independently derived bracket form (exact agreement, including twists). Scope of §4:
`j = 3`; R585 §4's measurements at other indices remain measurements. §5's final sentence (the
B159 connection closing masses) is a route, not a theorem — the min-weight wall must still be
quantified against `m`. §6 is architecture. The seam equation itself remains open — it is the
theorem. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 8. Next

**(a)** Attack the seam directly with §5: make the ⟨3⟩-orbit wall quantitative — a lower bound on
`|N(T)|` from orbit-closure versus the ternary-word upper bound through B159/B162's banked norms
(no archimedean estimates: norms and degrees only); **(b)** iterate §3's pinning down two levels
in the SEAM variables (not brackets) and look for the invariant the pinned values must violate;
**(c)** the same three-object compression for `j = 5, 7` (the syndrome orbit makes it mechanical) —
if the seam form is uniform in `j`, the odd program is one parametric equation.
