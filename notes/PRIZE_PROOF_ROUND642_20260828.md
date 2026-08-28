# THE PRIZE — ROUND 642 (2026-08-28, symbolic + sweep): THE EIGENSET TOWER — the λ-frame (truncated unit group) as the general calculus; the sporadic δ-odd family is TWO 12-point objects at conductor 16 plus pure parity-lifting; safety killed through conductor 128

**Scripts:** `experiments/r642_ysweep.rs` (the full defect-eigenset locus at m = 32, all
twists, ~3 s), `experiments/r642_eigentower.py` (every claim asserted). The step-back round:
one algebraic frame subsuming R638–R641's calculus, then its first full classification.

---

## 1. THE FRAME: the truncated unit group Λ₃ [P]

Work in `Λ₃ := (1 + T·Ā[T])/T⁴` (record `j = 3` ⟺ truncation at `T⁴`; `j = 5, 7` are longer
truncations). `F_S(T) = Π_{s∈S}(1 + x̄^sT)` is multiplicative; complements divide `F_full`;
and the ENTIRE descent calculus is one law:

> ### `F_X(T) = σF_P(T) · σF_Q(x̄T)` (σ = coefficient Frobenius)

— its `T`-coefficients are R639's sibling system and R640's cousin system; iterating it is
the level-`k` digest formula; B183(iii)'s char-0 identity `F(t) = F_A(t)F_B(ζt)` is its
level-1 seed. In the group's canonical filtration coordinates `(e₁, e₂, e₃+e₁e₂)`, Girard
becomes: **the `T³`-coordinate is the defect `D(f) = σ̄₃(f) + f³` of the `T`-coordinate**
[verified 500/500]. Mod 2 the realization variety is a graph over `f` alone; the Boolean
phase is the single equation `f·e₂(f) = D(f)`.

## 2. THE LOCUS: defect-eigensets = twisted Verschiebung units

R641's δ-odd recursion base (`e₂(Y) = 0`, `e₃(Y) = x̄^c f_Y`, i.e. `D(f) = x̄^c f`) is, in the
frame:

> ### `F_Y = (1 + fT) · V₃([x̄^c](1 + fT))`

— an elementary unit times its own **twisted 3-Verschiebung**. One-line consequences:
`|Y|` odd is impossible (`v(D) ≥ 4` on units, R641 §2, vs `v(x̄^cf) = 0`), and translation
shifts the twist by 2, so the locus is graded by `c ∈ 2ℤ`.

## 3. THE CLASSIFICATION AT m ≤ 32 [exhaustive]

| m | eigensets | structure |
|---|---|---|
| 8 | 0 | — |
| 16 | 16 = **ONE translation orbit** | size 12; complement `{0, 8} ∪ {±2}` (its translate by 8 shares each twist) |
| 32 | 32 = **ONE translation orbit** | size 12, `v(f) = 8`; **every solution a pure parity lift** `2Z` / `2Z+1` of a conductor-16 solution (twist halving `c ↦ c/2`, `(c−2)/2`) |

**CORRECTION (2026-08-28, same day):** the first commit of this note said "2 translation-
classes × 8/16 translations" — false: the fixed-twist pair are mutual translates by `m/2`
(translation by `t` shifts the twist by `2t`, so the orbit covers each even twist twice).
There is **one orbit**. Moreover the orbit is **`σ₃`-invariant** (`D∘σ₃ = σ₃∘D` sends twist
`c ↦ 3c`; verified: the class is fixed), and the complement `{0,8}∪{±2}` is an
**almost-difference set**: every nonzero difference occurs exactly twice except `±4` (once)
— autocorrelation deficiency concentrated at 2-adic scale 2.

**Constant size 12.** The sporadic family never grows with the conductor: **one 12-point
object at conductor 16** generates the entire δ-odd pair-sibling family at every conductor
by iterated parity-lifting (`|S| = 14` forever). This is the strongest form of "sporadic": a
single object, not a family per conductor — and it explains mechanically why every
matched-depth argument kept finding bounded "cherry slack".

## 4. THE SPLIT THEOREM AND PURE-LIFT RIGIDITY [P + verified]

`e₂(Y) = 0` splits componentwise into **`e₂(P) = ȳ·e₂(Q)` and `p·q = 0`**, and under these
the eigen-property descends EXACTLY (the `e₂`-terms cancel against the tied carry):

> ### `D(p) = ȳ^{c/2}·p` and `D(q) = ȳ^{c/2−1}·q`

— both children are defect-eigenvectors; the eigen-locus is closed under the parity split
(tree-automaton-recognizable). Conversely pure lifts of eigensets are eigensets [P, both
parities, = R641 §4 generalized]. Verified on all 32 solutions. **Open:** the converse
exclusion (no mixed eigensets) is measured at m = 32; with `p·q = 0` forcing
`v(p)+v(q) ≥ m/2`, the mixed case is a thin-children configuration of the same genre as the
both-proper problem — one more turn of the same crank should close it, giving the δ-odd
family as a THEOREM at every conductor.

## 5. SAFETY THROUGH CONDUCTOR 128 [verified]

The 32 tower members lift to **32 sporadic both-proper collisions at h = 128** (`|S| = 14`),
all genuine, **all killed mod 4** (with R641's six at h = 64: the complete known sporadic
δ-odd family is kill-verified at conductors 64 and 128). The kill layer has now held on
every collision the classification machinery has ever produced, at four conductors, two of
them beyond exhaustive reach.

## 6. Open, in order

1. **Mixed-eigenset exclusion** (m ≥ 32) — closes the δ-odd family at all conductors.
2. The `|B| > 2` thin classes (cube/cherry-web strata) in the λ-frame — the analogous
   `V₃`-form with non-elementary first factor; completes the m = 16 five-orbit theorem.
3. δ ≡ 2 (4), δ = 4 emptiness (R641 §7.1) — likely a corollary of the frame's digit ladder
   one block deeper than cocycle rigidity.
4. The kill on the tower as a THEOREM (currently verified per conductor): the lift structure
   should transport one kill certificate up the whole tower.
