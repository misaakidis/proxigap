# PRIZE ROUND 624 — **THE COMPLEMENT-CLASS VALUE THEOREM** (the certificate over the ternary shadow `3c` certifies with value 1 at every conductor: tent piece `= 8−4h ≡ 8 (mod 16)` proved, linear piece `= 0` proved, interval piece `≡ 0` with `δ₀(e₃(I)) = −(h−2)/2` proved and `δ_{h/2} = −(h²−4)/12` verified-and-machinery-flagged); **THE SOURCE PRINCIPLE proved for this class** (the value is paid entirely by the defect's second record — the flat bulk pays nothing); and **THE UNIFIED BASE RULE** — `CERT base ≡ p + 2β (mod gap)`, defect position plus twice the ball position, covering both proved instances

**2026-08-27. Experimental verification + symbolic completion
(`experiments/r623_{complement,closedform}.py`).** Measurements first (all confirming), then the
parametric proofs.

---

## 1. Measurements `[M; scales h = 16, 32, 64 (kill law), 8–32 (closed form)]`

The kernel classes are exactly `ρ ≡ 3c (mod h/4)` for every `(h, c)` tested (R621's law,
confirmed); the second-digit formula (R622 §1) matches the directly computed value in every
case; the closed form `e₃(S) = 2E` holds exactly; and **the certifying class is always
`ρ ≡ 3c (mod h/2)` — the ternary shadow on the nose — with value 1**; the companion class
`3c + h/4` always reads 0.

## 2. THE VALUE THEOREM `[P as marked]`

Via the division-free form `8E = (1+ζ)(1+ζ²)L₁L₂L₃ − 2(1+i)L₁² + 4iL₁` (R622 §4), the value is
the pair-coefficient at `\{3c, 3c+h/2\}` read mod 16, and the three pieces resolve:

- **Tent** `2(1+i)L₁²` `[P]`: the folded tent has coefficients `2r+2−h`; the `(1+i)`-pair reads
  `(−h) + (4−h)`, so the piece contributes `8 − 4h ≡ 8 (mod 16)` for all `h ≡ 0 (mod 4)`.
- **Linear** `4iL₁` `[P]`: folded coefficients `∓1`, pair-sum `0`.
- **Interval** `= 4·e₃(I)` `[P modulo one flagged count]`: `δ₀(e₃(I)) = −N_h + N_{2h}` with
  `N_h = (h²−4)/12` and `N_{2h} = (h−2)(h−4)/12` (distinct-partition round-formulas, R612's
  machinery), giving **`δ₀ = −(h−2)/2`** — proved; `δ_{h/2} = −(h²−4)/12` — verified at three
  scales, same machinery, derivation flagged (truncation via one reflection). Then
  `4(δ₀ + δ_{h/2}) ≡ 4 − 4 ≡ 0 (mod 16)` by two lines of 2-adic arithmetic.

> ### Total: `0 − 8 + 0 ≡ 8 (mod 16)`, i.e. **`V = 1`: the complement class is `[LIN]`-insoluble at every conductor** — kernel (R621) + value (here), with the one flagged partition count as the sole remaining formality.

## 3. THE SOURCE PRINCIPLE, now a theorem for this class `[P]`

The certificate's value is paid **entirely by the tent — the missing cherry's second record**
(`e₂`-correction); the flat bulk (the interval, whose own record sits at the maximal depth
`h−1`) contributes `0 (mod 16)`, and the first-record correction cancels by symmetry. R622 §3's
"corrections own the shallow digits" is witnessed in the arithmetic: **the defect pays for its
own kill certificate, at its ternary shadow.**

## 4. THE UNIFIED BASE RULE `[conjecture; two instances proved]`

> ### `CERT base ≡ p + 2β (mod \text{the defect's gap})` — the defect-pair position `p` (defaulting to the ball position when the pair is absent) plus twice the ball position `β`.

Instances: scale 1 (family): ball = the parity class at position `ε`, pair at `u`: base
`u + 2ε` — R614's proved certificate ✓. Bottom scale (complement): ball at `c`, pair absent
(`p → c`): base `3c` — this round ✓. The middle scales are the test (one run when convenient),
and a proof should come from the folding homomorphism applied to the ternary collision
equation — the `×3` in both instances is the equation's own signature.

## 5. Fences

§1 is measurement at the stated scales. §2 is proved except the flagged `δ_{h/2}` derivation
(bounded; same round-formula machinery as the proved `δ₀`). §3 is proved for the complement
class. §4 is a conjecture with two proved instances; middle scales untested. Layer 4 now
stands: present-pair scales closed (R614), bottom scale closed (here, modulo the flag), middle
scales conjectured under the unified rule. Nothing here touches the per-prime side or the
assembly.

**The prize is not proved.**
