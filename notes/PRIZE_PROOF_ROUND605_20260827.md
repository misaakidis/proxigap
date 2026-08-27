# PRIZE ROUND 605 — THE DEEP DEBT IN CLOSED FORM: the `(1+h)`-lift is the standard lift plus `h` times the ODD-CLASS WORD CHARGE (`⟨(1+h)x⟩ = x + h·ε(x)`, `ε` the word-signed odd indicator); deep extremes are CHARGE-CORRECTED minimizers; and when extremes align across the two directions the debts subtract to a PURE WORD-PARITY PIN on a six-point window — the directional system's first exact sign-phase constraint, in closed form

**2026-08-27. Symbolic round, executing R604 §6(a): the first deep debt.** All formulas verified
by direct computation of the lift map; the coarse-modulus check (§3) confirms the phase
structure exactly (the word is invisible mod `2h` and enters only at the exact integer level —
as the two-phase picture requires).

---

## 1. The deep lift formula `[P]`

For `c* = 1 + h` and the standard lifts `⟨x⟩ ∈ [0, n)`:

> ### `⟨c*x⟩ = x + h·ε(x)`, where `ε(x) = 0` for even `x`, `+1` for odd `x < h`, `−1` for odd `x ≥ h` — **`ε` is the word-signed indicator of the odd class**. Hence for any subset `S`: `Σ_{x∈S}⟨c*x⟩ = Σ_{x∈S} x + h·q(S)`, with `q(S) :=` the **odd-class word charge** of `S` (number of odd-cell points with word bit 0, minus those with bit 1).

The deep direction re-addresses nothing except the last bit-layer, and it prices that layer at
exactly `h` per point — the word enters the debt system **linearly, with weight `h`, through the
charge**.

## 2. The deep debt `[P]`

The `c*`-conjugate of a dying configuration dies (R603 §2), its unique extreme triple is the
**charge-corrected minimizer** `T* = argmin_T (Σ_T x + h·q(T))`, and the column-balance debt
reads, as an exact integer statement:

> ### `∃ S* :  Σ_{S*} x + h·q(S*) = Σ_{T*} x + h·q(T*) + h·(odd)` — the shallow debt with every triple's sum shifted by `h ×` its charge. The even-class analog holds by the odd-translation conjugate (R604 §2), pricing the even-class charge instead.

## 3. The coarse check — the word is deep `[P]`

Mod `2h`, `h·q(S) ≡ h·(o(S) mod 2)` with `o(S)` the **count** of odd-cell points — support
data only. So at the coarse modulus the deep and shallow debts differ by support parity alone,
and **the word is visible only at the exact integer level**: the deep band's new content is
precisely sign-phase content, never Boolean content — the filtration of R604 §3, verified on
the debt formulas themselves.

## 4. THE WORD-PARITY PIN `[P]`

When the extreme is charge-stable (`T* = T₁` — the generic case, since a reordering needs a
charge difference to overcome an address gap of size `h`) and one triple `S` pays both debts:

> ### subtracting the two debts gives `h·(q(S) − q(T₁)) = h·(odd′ − odd)`, i.e. **the odd-class word charge of the paying window `S ∪ T₁` is pinned mod 2 by the two debts' multipliers** — a six-point, purely word-sector parity equation, in closed form. If distinct triples pay the two debts, the pin distributes over the pair of windows (one equation, three triples). The even-class pin is the conjugate statement.

This is the smallest exact sign-phase constraint the directional system produces: everything in
it (`T₁`, the windows, the charges) is explicit given the support, and the word enters through
one integer per window.

## 5. Fences

§1–§3 are proved (direct computation; the lift case-split is the definition of `ε`, not a case
analysis of configurations). §4 is proved as stated, with its two hypotheses (charge-stable
extreme; shared or related payers) explicit — the unconditional form quantifies over the
possible payers and is an exact disjunction, not a gap. Nothing here closes the seam: the pin
is a necessary condition, the first of the deep band; the deeper directions' debts
(`c = 1 + 2^t`, intermediate `t`) are not yet written. No experiments were run. Nothing here
touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The Boolean family's ledger with charges: the family's supports, extreme triples, and
candidate payers are closed-form (R590 §1); its shallow debts are payable at parity — compute
whether the word-parity pin (§4) is satisfiable on the family's windows, per conductor,
symbolically: one unsatisfiable pin closes the residue's habitat; **(b)** the middle band:
`c = 1 + 2^t` prices the depth-`(k−1−t)` bit-layer — write the general band-debt formula
(charge generalizes to the layer-charge) and match it against R588's digit–depth
correspondence; **(c)** two shallow directions plus one deep direction on a shared window —
the smallest over-determined debt triple.
