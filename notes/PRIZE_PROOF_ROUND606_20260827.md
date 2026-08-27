# PRIZE ROUND 606 — THE CHARGED LEDGER ON THE BOOLEAN FAMILY, with a CORRECTION OWNED: the word-parity pin of R605 §4 is IDENTICALLY VACUOUS (charge parity = column parity, always); the deep debt's true content is exact-integer and appears only where the deep re-ordering MOVES the extreme; on the family the back-branch collapses (alternating sums are shift-invariant) and the directional sweep is what saves the ledger — directions `c = u^{-1}·(small)` place an odd point at the front, and there the debt is an EXPLICIT EXACT WORD-WINDOW DEMAND; the family again sits in the kernel of the tool's first layer — by construction

**2026-08-27. Symbolic round: the requested run of the charged ledger on R590's family
(`S = P ⊔ \{u,v\}`, full even class + 4-congruent odd pair, mass `H+2`).** The run produced one
proved order-structure lemma, one correction to the previous round (owned below, prominently),
and the family's surviving exact demands in closed form. The correction was, in retrospect,
predicted by the consistency filter — parity-level consequences of the death keep collapsing —
and it sharpens the ledger rather than weakening it.

---

## 1. The order structure of the family `[P]`

Addresses with word bit `0` lie in `[0, h)` and bit `1` in `[h, 2h)`: **all bit-0 points precede
all bit-1 points**, each block sorted by cell. The deep direction `c^* = 1+h` twin-swaps exactly
the odd-class points (R605 §1), i.e. replaces the ordering by that of the word-flipped
configuration `(w_u, w_v) ↦ (1−w_u, 1−w_v)`; death is invariant under this flip (R604 §2). So
**WLOG `w_u = 0`** (an odd point in the front block), at the cost of using both directions — the
two branches are exchanged, and any ledger argument may fix one.

## 2. CORRECTION (owned): the parity pin is identically vacuous `[P]`

R605 §4 presented the subtracted debts as a "word-parity pin" `q(S) ≡ q(T) (mod 2)`. This is
**always true**: the charge parity equals the odd-point count parity, which equals the parity of
the sum, which is constant on a column — payer and extreme share their column, hence their
charge parity, unconditionally. **The pin has no mod-2 content anywhere, not just on the
family.** What survives of R605 is real but different:

> ### the deep debt is a **new** necessary condition exactly when the deep re-ordering **moves the extreme triple**; its content is the exact-integer demand (the multiplier difference equals the exact charge difference), never a parity. Where extremes coincide, the deep debt collapses into the shallow one — indeed the alternating column sums are invariant under even floor-shifts, so the deep and shallow balance conditions are *identical* whenever the strata only shift by even floors.

(Predicted by the consistency theorem: formal parity shadows of the one death keep evaporating;
the death is one condition, and every direction extracts a necessary condition whose novelty
lives only in the moved extreme.)

## 3. The ledger `[P as marked]`

- **Back-branch (`w_u = w_v = 1` after normalization: odd points behind):** the deep and
  shallow extremes coincide (`T^* = T₁`, all-even, charge 0), the `(e,u,v)`-stratum shifts by an
  even number of floors, and by §2 the deep debt adds **nothing**. `[P]`
- **The sweep rescues the ledger:** every odd cell is a unit, so the direction `c = u^{-1}`
  (and its small multiples) sends the `u`-point to address `1` — the front of the order —
  regardless of the word (R603 §2). In such directions the extreme window **contains the odd
  point**, the bottom column is an odd cell-column, and its payers are exactly the
  `(even, even, odd)`-triples. The debt is then an **explicit exact demand**: two even-cell
  addresses and an odd-point address summing to the extreme's sum plus an odd multiple of `h`,
  in the `c`-lift — a closed-form Diophantine condition on the family's word at a 6-point
  window pinned to the moved extreme. `[P]`
- **The family's signature, again:** as with every previous tool (R588's silent classes, R590's
  vacuous digits, this round's §2), the family passes the tool's first layer *by construction* —
  its two-flat-layer structure keeps every parity shadow balanced. The surviving attack surface
  is the **joint exact unsatisfiability of the odd-front directions' demands**, which is the
  residue's sign phase in directional coordinates; B166/B167 certify it holds at conductors
  `≤ 64`. `[assessment]`

## 4. Fences

§1 and §3's first two items are proved; §2 is a correction of R605 §4 and is proved (two lines);
the vacuity claim was checked both abstractly (column parity) and on the family (both strata).
The joint exact demands of §3 are necessary conditions, displayed but not resolved — resolving
them parametrically **is** the family's closure and remains open. No experiments were run.
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The odd-front demand, fully explicit: in direction `c = u^{-1}`, write the extreme
window and the `(e,e,o)` payer equation with the family's parameters (`u, v, u ≡ v (4)`, the
word) — the equation set is small and its joint structure over the two odd-front directions
(`u^{-1}` and `v^{-1}`) is the natural over-determination to test; **(b)** middle-band
directions on the family (`c = u^{-1}(1+2^t)`): each moves the extreme differently — the
family's ledger over a whole 2-adic disk of directions around `u^{-1}`; **(c)** when
experiments resume: verify §2's collapse and §3's demands numerically at `h = 16` before
investing further.
