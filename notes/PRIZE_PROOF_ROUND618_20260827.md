# PRIZE ROUND 618 — PREIMAGE RIGIDITY OF THE MERGE: finding an input with a desired output is (a) UNIQUE-OR-EMPTY for full outputs (binding), (b) confined to a thin classified tower at parity, (c) conjecturally empty exactly; and THE FULL-CHILD REDUCTION: when one child is full, the collision pair collapses to `C(m,2)` odd **plus a DEEP-DEFECT equation `e₃(S₀) = m₀ᵉZ_o + m₀ᵒZ_e`** — the classification becomes a FINITE-STATE induction (defect space `span{Z_e, Z_o}`, four states), and the family's congruence `u ≡ v (mod 4)` falls out in one line

**2026-08-27. Symbolic round (experiments stopped, per instruction), formalizing the stated
intuition — "it should be difficult to find an input to a node merge that gives a desired
output" — and advancing the classification with it.** All computations below are two-line chain
ring/group-algebra evaluations (`Z·α = ε(α)Z`, class-sum shifts); each is displayed.

---

## 1. Preimage rigidity, formalized `[P/frame]`

By R607, the merge is `out = 2·in + selector`: **bijective on full data** — the preimage of a
complete record vector is unique or empty (binding; no search is ever "hard", it is trivial or
impossible). The difficulty intuition therefore lives at **partial targets**: prescribe one
output coordinate (the adversary's steer, `c_j = 0`) and ask for pair-free inputs. The results
of the arc arrange themselves as a preimage-rigidity theorem in three grades:

> ### (i) full target: preimage unique-or-empty `[P]`; (ii) parity-level steer to `0`: preimages confined to the co-ball tower — thin (`O(h²)` supports among `2^h`) and fully structured `[classified at h ≤ 16; conjectured in general]`; (iii) exact steer to `0`: **no pair-free preimage at all** — the theorem, with the tower's proved kills as its parametric instances.

## 2. THE FULL-CHILD REDUCTION `[P]`

Let one child be full (the tower's shape — the other cases are the open shape lemma, §4).
Two-line evaluations with `Z·α = ε(α)Z`, `x^s Z_e = Z_{e+s (2)}`, `e₃(\text{full}) = Z` (the
flat count is odd — R583), `e₂(\text{full}) = Z_e`:

- **`S₀` full** (the family's orientation): (I) reads `Z = ε(e₂(S₁))·Z`, i.e. **`C(m₁,2)`
  odd** — for a pair, `C(2,2) = 1` ✓; (II) reads `Z_e·e₁(S₁) = x·e₃(S₁)`, and for a pair
  (`e₃ = 0`) the left side is `m₁ᵉZ_e + m₁ᵒZ_o = 0`, i.e. **both points in one parity class:
  `u ≡ v (mod 4)` at the parent — the family's defining congruence, derived in one line.**
- **`S₁` full** (the deeper scales): (II) reads **`C(m₀,2)` odd**, and (I) becomes

> ### `e₃(S₀) = m₀ᵉ·Z_o + m₀ᵒ·Z_e` — **the DEEP-DEFECT collision equation**: the co-child must solve the collision equation up to a defect in the four-element space `\mathrm{span}_{𝔽₂}\{Z_e, Z_o\}` (elements of depth `≥ H−2` — the two deepest nontrivial strata of the chain ring).

## 3. The classification is a finite-state induction `[P for the frame]`

§2 makes the recursion self-similar **with state**: level `k`'s solutions are (full child) ⊕
(level-`k−1` solutions of the collision equation *with defect state* `d ∈ \{0, Z_e, Z_o, Z\}`),
and the defect transforms through the reduction into the next level's defect — a transition on
a **four-element state space**. This is R589 §5's automaticity conjecture, materialized: the
classification of all ternary collisions is the orbit analysis of a finite automaton whose
states are the deep defects. The co-ball tower is exactly the orbit of the zero state through
"full-child" transitions; completeness (`⊆`) is the statement that the automaton admits no
other accepting runs.

## 4. The remaining shape lemma `[open; attack stated]`

What is not yet proved: a branching collision (any defect state) forces **one child full or
base** (mass `≤ 2`). The attack the frame provides: in the chain ring, (II) forces
`v(e₂(S₀)) + \mathrm{TieMin}(S₁) = v(e₃(S₁))` (or double vanishing), and defects live at depth
`≥ H−2`; a child that is neither full nor base has `TieMin ≤ H−3` and must push its partner's
records into the defect window — bounding both children away from fullness should overdraw the
four-state space. This is a valuation bookkeeping argument in the style of the proved
reductions, and it is the **single open step of the classification**; with it, terminal `j = 3`
rests only on the uniform `[LIN]` kill (R617 §2).

## 5. Fences

§1(i) is R607's binding restated; §1(ii)'s thinness is the census (`h ≤ 16` complete); §2's
evaluations are proved as displayed; §3 is a proved reduction *given* the full-child hypothesis
— the automaton frame is exact, its completeness is §4, which is open. No experiments were run.
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The shape lemma via the defect-window bookkeeping of §4; **(b)** the defect-state
transition table of §3, written out (16 entries; each a §2-style two-line evaluation) — with
(a) it closes the classification; **(c)** the uniform `[LIN]` certificate (unchanged); the
three together are terminal `j = 3`.
