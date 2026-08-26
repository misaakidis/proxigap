# PRIZE ROUND 551 — the odd-`j` machine: **ambiguity propagates to the sheets**, the norm-difference identity kills all odd masses, and the whole machine has good reduction — a **TIV-free prime exhibits nothing**

**2026-08-27. Horizon route, symbolic; the general odd-`j` machine targeted directly.** The move
that makes it a machine: apply the sheet split **to the Newton equation itself**, not to raw
`e_j`. Both components factor; the cofactors land in the `(2)`-support family (the same family as
B150's good reduction); and an exact norm-difference identity between the sheet units kills every
odd mass. The user's intuition is formalized at the end: the machine's only obstructions are
char-0 TIVs, and its mod-`p` shadow has good reduction — so a TIV-free prime cannot exhibit dirty
odd-`j` windows. Checks: scratchpad `r551_checks.py` — all three identities exact, 300/300 each.

---

## 1. The component factorization: ambiguity propagates to the sheets `[P]`

Write `s = e_1(U) = x + ζ_n y` (`x = e_1(A)`, `y = e_1(B)` — the sheet encodings), and
`p_2 = e_1(πU) = P_A + ζ_hP_B ∈ ℤ[ζ_h]`. The `j = 3` Newton identity `2σ_3(s) = s(3p_2 − s²) + 6e_3`
splits **exactly** (300/300):

> **even:** `2σ_3(x) = x·C_A + 6E_3`, `C_A = 3p_2 − x² − 3ζ_hy²`
> **odd:** `2ζ_hσ_3(y) = y·C_B + 6O_3`, `C_B = 3p_2 − 3x² − ζ_hy²`

With `e_3(U) = 0` (so `E_3 = O_3 = 0`) and both sheets nonempty: `N(C_A) = N(2σ_3(x)/x) = ±2^{φ(h)}`,
and the only ideal of that norm is `(2)` (all its primes lie over 2), so `C_A = 2u_A`,
`C_B = 2ζ_hu_B` with `u_A, u_B ∈ ℤ[ζ_h]^×`:

> ### `σ_3(x) = u_A·x` and `σ_3(y) = u_B·y` — **both sheet encodings are σ₃-ambiguous.** The vanishing does not merely descend: its *ambiguity structure* descends, with unit cofactors supported at 2.

## 2. The norm-difference identity, and the parity kill `[P]`

Subtracting the cofactors: `C_A − C_B = 2(x² − ζ_hy²) = 2·s·σ(s)` (the odd-sheet flip `σ` is the
relative Galois — R549), so:

> ### `u_A − ζ_h u_B = N_{n/h}(e_1(U))` — the two sheet units differ by exactly the **relative norm of the configuration's encoding.**

Mod `𝔮_h` every unit is `≡ 1` and `ζ_h ≡ 1`, so the left side is `≡ 0`: `v_h(N(s)) ≥ 1`, i.e.
`v_n(e_1(U)) ≥ 1`, i.e. **`m` is even**. (Pure-lift branches descend with `m` conserved, and the
descent must eventually mix or die on capacity, so the kill is unconditional.) Combined with
R550's sieve (`m ≡ 1, 2 (4)`):

> ### `e_3(U) = 0` forces **`m ≡ 2 (mod 4)`** — all odd masses die, `(9,3)` and every `m ≡ 1 (4)` cell closes. With B148 (`m ≤ 7`) the `j = 3` residue is `m ≡ 2 (mod 4)`, `m ≥ 10`.

And R550 §3 applied at conductor `h` to each sheet: a **monomial** `u_A` forces `|A| ≤ 3`; both
monomial ⟹ `m ≤ 6` — dead. So in the residue, **some sheet is non-monomially ambiguous**: the
obstruction recurses onto a sheet as a pure ambiguity statement.

## 3. The general odd-`j` machine, and the char-0 TIV frame

The schema, now explicit: for odd `j`, Newton expresses `σ_j(e_1)` — a **ternary vector** — in
lower `e`'s and folded/twisted readouts; the sheet split of that identity factors (proved at
`j = 3`; the general-`j` factoring is the program's next verification) and converts vanishing
into **σ-ambiguity of encodings with 2-unit cofactors**. Define:

> **char-0 TIV** := a pair-free encoding `x = e_1(V)`, weight ≥ 4, with `(x)` σ₃-ambiguous and
> **non-monomial** twist — equivalently (R550: `h(ℚ(\sqrt{−2})) = 1`, `𝔮` principal)
> `x = g·w^e·μ`, `g ∈ ℤ[\sqrt{−2}]`, `μ` a unit, with `x` not an affine-torsion encoding.

Weight ≤ 2 examples exist and are exactly the **cyclotomic units** (`1−ζ ↦ 1−ζ³ = (1+ζ+ζ²)(1−ζ)`)
— so the right statement is a **weight floor**, the char-0 mirror of R404's mod-`p` TIV floor:

> ### **Conjecture (char-0 weight floor).** Every σ₃-ambiguous ternary encoding of weight ≥ 4 is torsion (monomial twist; hence conductor-8, mass ≤ 3 — R550 §3). Given the machine, this closes all of `j = 3`; the `σ_j`-analogues close every odd `j`.

## 4. Good reduction of the machine — "a TIV-free prime exhibits nothing" `[P as marked]`

Every cofactor the machine produces (`C_A, C_B` up to units, the `2` in `2σ_3(x) = xC_A`) is
supported at 2 — **the same `(1+ζ^c)`/2-power-norm family as B150's good reduction**. So the
entire factorization reduces faithfully mod every odd `𝔭`: at a split prime, a *dirty* odd-`j`
window (vanishing mod `𝔭` only) runs the same machine mod `𝔭` and lands on the same objects with
`ℤ[ζ]`-equalities replaced by congruences mod `𝔭` — a collision of encodings at the prime, i.e. a
**TIV**. Contrapositive, the user's intuition as a theorem-shape:

> ### A TIV-free prime exhibits no odd-`j` windows — dirty ones by good reduction of the machine (this round + B150), clean ones by the char-0 weight floor (whose own violations are char-0 TIVs). **One hypothesis — TIV-freeness — covers the residue and the terminals; char 0 is the "generic prime", and B135's exact base injectivity is its weight-1 TIV-freeness, already a theorem.**

## 5. Fences

§1–§2 are proved (identities machine-checked 300/300; the norm/ideal steps are one-line
standard). §2's parity kill is unconditional via the pure/mixed dichotomy. §3's general-`j`
factoring beyond `j = 3` is stated as program, not theorem; the weight-floor conjecture is open —
it is the entire remaining content of odd-`j` rigidity. §4's mod-`p` statement is proved at the
level of the `j = 3` machine's reductions; the full "dirty ⟹ TIV" cascade cites B150/R547 and is
subject to the same value-layer bookkeeping fences. **The prize is not proved.**

## 6. Next

**(a)** The weight floor: `x = gw^eμ` ternary weight ≥ 4 ⟹ torsion — attack via the `w`-digit
stream of `gw^eμ` (the unit `μ`'s digits vs the ternary support; Ennola relations), or via the
σ₃-orbit {`e_1(3^iV)`} being pairwise associates (weight-preserving) against the ambiguous-ideal
classification; **(b)** verify the `j = 5, 7` factorizations (the `σ_5, σ_7` sheet splits of
Newton); **(c)** the even-`j` cells via `O_j`-factoring + these odd results; **(d)** fold the
machine into the dichotomy's statement: TIV-freeness (weight-floored, char 0 and mod `p`) as the
single hypothesis of the safety half.
