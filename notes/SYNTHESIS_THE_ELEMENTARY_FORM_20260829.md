# SYNTHESIS — THE ELEMENTARY FORM (R663–R694): the statement settled, the corpus systematized, six routes closed

**2026-08-29.** Consolidation of the session following `SYNTHESIS_THE_EXCHANGE`. Thirty-two rounds,
one new capstone document (`SAFETY.md`), and an unusually high correction rate — six owned
retractions, four of them of results banked in this same session. Read `SAFETY.md` first; this note
records what moved.

---

## I. THE HEADLINE

The safety statement is now **elementary and verified**:

> ### Since `−1 = ζ^h`, a signed point is `ζ^s` or `ζ^{s+h}` — the sign word is the **top address bit** — so a pair-free ternary configuration is exactly a set `T ⊆ ℤ/2h` with no two elements `h` apart. With `M_u` the number of triples of `T` summing to `u (mod 2h)`,
> ### `e₃(U) = Σ_{s<h}(M_s − M_{s+h})·ζ^s`, hence `e₃(U) ≡ 0 \pmod{2^k} ⟺ M_s ≡ M_{s+h} \pmod{2^k}`.
> ### **Safety(3) ⟺ for every pair-free `T`, the triple-sum count `M` is not `h`-periodic.**
> ### Phase = `h`-periodic mod 2; kill = its failure mod 4; safety(`j`) identical with `j`-subsets.

Verified exhaustively over all `3^8` pair-free configurations at `h = 8` and 4000 random at `h = 16`
(`experiments/r694_verify.py`). No ring, no valuation, no fold, no families appear in the statement —
they are instruments for proving it. **This is the form the session was looking for.**

## II. WHAT ELSE MOVED

**Classification, made parametric.** The anchor law (`[T]`, exhaustive κ = 5–8, count `10·4^{κ−4}−4`)
was derived from a valuation ledger (R664: anchors are exactly the orbits whose Frobenius carry is a
unit; unanimity is what the precision window sees; freedom is what falls below it), then closed at
**every** conductor by a two-line Frobenius induction with a fixed boundary block (R666). The cherry
strata became one master split equation with two branch laws, one confirmed as a blind prediction at
`h = 64` and `128` (R665). One ruler identity `e_j = Σ e_{j−i}f^{2^{v₂(i)}}` and the twist collapse
`⟨3,5⟩ = units` put **every record on one shell lattice** (R667).

**The operator, unified.** The support-lifting operator **is** the mod-4 kill operator (R674);
`Ψ_j = Σ_{l} e_{j−l}σ_l` at every rung, it **contracts** (`v(Ψd) ≥ v(d)+1`, from the mass law), it
**flows** to the ⟨3⟩-coboundary under folding, and safety at the root is a **nonzero class in a
`(2κ−1)`-bit coinvariant space** (R676). Its adjoint `Ψ^*(λ) = σ_{3^{-1}}λ + √(ê₁λ) + ê₂λ` turns the
certificate search into a **support** condition and explains, with R682's visibility lemma, why every
certificate that works reads a **single coefficient** (R683–R684).

**The kernel.** `ker Ψ = \{T : e₃(T) = e₁(T)e₂(S∖T)\}`; the phase **is** `e₁ ∈ ker Ψ` (R685); kernel
depths are quantized, and the branching factor is bounded by the antipodal pairs in the support —
sharply, and **exactly on the Gaussian stratum**, which is where certificates are weakest (R686–R687).

**The corpus.** `SAFETY.md`: seven links, structural facts, a coverage table, the open link, a
verification backlog, a forward-linked corrections ledger, drift and retired routes, and a
second-tier table with load-bearing/superseded verdicts — 89 commits and 88 round notes compressed,
with an alias dictionary for the objects each derived four to six times.

## III. WHAT WAS CLOSED — six routes, honestly

1. **Mersenne pinning** (R673): refuted; and its diagnosis is itself suspect (the deep regime was
   misfiled) — flagged, not resolved.
2. **Containment `ker Ψ ⊆ ker π`** (R688): structurally false off the Gaussian stratum, since
   `e₁ ∈ ker Ψ` always but folds to zero only there.
3. **The descent recursion** `dim ker ≤ p(S) + dim ker Ψ'`: valid, but telescopes to a vacuous bound.
4. **The frozen tower bounds the pole cost** (R680): false — it bounds only weight-1 kernel elements.
5. **`F = Ẽ₃/w^h`, "mod 4 at level κ = mod 2 at level κ+1"** (R692→R694): false on 4/4 and 40/40
   members; first- vs second-digit confusion. The wrap convention is **not** retired.
6. **The family-free class criterion is complete** (R689→R694): refuted — it fails to fire on 6/40
   members at `h = 16`. R670's completeness was for the **rank test**, a stronger instrument.

Plus one framing retraction (R677 §4: mass/trace-width accounting and a counting test, withdrawn)
and one derivation void on the wrap sign (R690) — whose failure nevertheless localised the carry's
content in the wrap.

## IV. THE STATE

**Proved and verified:** the reduction; the node system and its determinant; the anchor law at every
conductor; the cherry branch laws; the ruler identity and shell collapse; the operator's closed form,
contraction and flow; the visibility lemma and adjoint; the kernel characterization and its depth
quantization; the branching bound on the Gaussian stratum; the elementary form.

**Open, and now the only mathematics:** *why can no pair-free configuration make its triple-sum count
`h`-periodic mod 4?* The orbit-sum certificate is a genuine but **partial** instrument (§III.6), so
the kill layer still needs either the rank test or a strictly stronger family-free certificate.
Completeness of the classification remains open and — per this session's own argument — cannot be
reached by enumeration.

**Quarantined:** TIV, the per-prime question, provably invisible to everything above.

**Safety(3) is not proved. The prize is not proved.**

## V. METHOD NOTES FROM A HIGH-CORRECTION SESSION

Four of six retractions were of results banked the same day, and every one was caught by a cheap
check or by writing the step out. Three specific lessons: **the wrap sign is the recurring hazard**
(three errors, now three); **name-matching an old theorem to a new question fails** (the frozen
tower); and **a symbolic arc without asserts accumulates debt fast** — the R689–R692 chain looked
strongest just before two of its four claims fell. The status vocabulary now in `SAFETY.md`
(`[T]` proved *and* asserted vs `[D]` derived) exists because of this session.

---

# ADDENDUM — R695–R701: the completeness push, and what the multiplicative route cost

**Same day, later.** Seven further rounds after the synthesis above. One durable theorem, four
refutations, and a clear verdict on a whole line of attack.

## The durable result `[T, verified]`

> ### `3e₃ = 3e₁e₂ − e₁³ + σ₃(e₁)` over `ℤ`, and since `3·3 ≡ 1 (mod 4)`: **`e₃(U) ≡ 0 (mod 4) ⟺ σ₃(f) ≡ f·(e₂+f²) (mod 4)`.**
> ### The kill is the phase's **own equation, one modulus up** — one equation, two moduli, no new object at the second digit.

Verified exhaustively on all 6432 signed pair-free configurations at `h = 8`, plus random samples at
`h = 16, 32`. Together with R693's elementary form this fixes the whole two-digit architecture in
two lines.

## The structural results that survived

- **Pullback is a depth condition**: `S` is a union of `nℤ`-cosets ⟺ `v(e₁) ≥ h−n`; so `α` measures
  pullback-ness, and `α ≥ h/2` is exactly the Gaussian stratum (R695).
- **Defect is an arc count**: `|S Δ 3S| = 2r`, `r` = the number of maximal ⟨3⟩-runs = the
  **edge-boundary in the ⟨3⟩-cycle graph**. Completeness is *isoperimetric*, not cardinal — and an
  arc may be long, correcting a reading carried since R672 (R695).
- **`wt(c(f)) = 2r`**, so bounding arcs is bounding the weight of `f·G`; completeness is a
  **sparsity** statement about one product (R696).
- **The phase is Hilbert 90**: `σ₃(f) = f·H` forces `N(H) ≡ 1`, whose first order is `Tr(G) ≡ 0`;
  and `(Tr\,g)_t = (N/|O|)λ_O(g)`, so this constrains the **free** orbits (= shell 0 for `κ ≥ 4`),
  with `H¹ = ⊕_{short}𝔽₂` by Shapiro. **Verified: free-orbit sums of `G` vanish on all 40 members at
  `h = 16` and all 656 at `h = 32`** (R697–R699).

## Four refutations, in order

1. **Depth cannot bound the arc count** (R696): the depth–weight bound runs deep⟹heavy only, and
   `f·G` is shallow. A genuine no-go — the bound must come from positions.
2. **Phase/kill complementarity** (R698 §3 → R699): "the kill fires in the short-orbit `H¹`
   directions" is false — firing orbits are predominantly **free** (480/304 at `h = 32`).
3. **The class criterion's incompleteness extends** (R699): no firing orbit on **62/656** at
   `h = 32`, against 6/40 at `h = 16` — the gap **grows** with conductor.
4. **The norm criterion is vacuous** (R700 §3 → R701): `f·(N(H)−1) ≡ 0 (mod 4)` on **all 256**
   (support, word) pairs at `h = 8`, while `e₃ ≢ 0 (mod 4)` on all of them. Hilbert 90's converse
   fails; the obstruction lives in `H¹`, which the norm discards.

## The verdict on the multiplicative route

R700 §4 claimed the additive apparatus (`Ψ`, its kernel, the rank test) was "an artifact of writing
the second digit additively". **That is wrong**, and R701 says so: the norm is the coarsest
invariant of the multiplicative class and cannot see the second digit at all. The multiplicative
side gave a beautiful *reformulation of the phase* and **nothing** for the kill.

> ### Net: the phase is now understood three ways (elementary count, additive coboundary, multiplicative norm); the **kill has resisted every family-free certificate tried** — orbit sums, classes, and now norms are each provably partial or vacuous. That is the sharpest localisation the session produced, and it is where the next work belongs.
