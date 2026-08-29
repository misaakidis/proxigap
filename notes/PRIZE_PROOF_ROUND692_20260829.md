# THE PRIZE — ROUND 692 (2026-08-29): **THE CARRY IS A QUOTIENT AT DOUBLE CONDUCTOR** — §§3–4 REFUTED (R694); §§1–2 stand

> ### CORRECTION (R694, verified). **`F = Ẽ₃/w^h` is FALSE** — it fails on 4/4 census members at
> `h = 8` and 40/40 at `h = 16`. `A = M_s mod 2` is a **first-digit** object; `F_s = (M_s−M_{s+h})/2 mod 2`
> is a **second-digit** one, and equating them needs `N_s ≡ 0 (mod 4)` **pointwise**, which is false
> (R691's cell argument gives it only for **classes**). Consequently §4's slogan *"mod 4 at level κ =
> mod 2 at level κ+1"* is **wrong**: doubling the conductor only unwraps the sums, it does not expose a
> second digit — and it therefore does **not** retire the wrap convention. §§1–2 and the decomposition
> `Ẽ₃ = w^h·A` (with `A = B`, verified) stand. R691 and R693 are unaffected.

**Symbolic round — no computations run.** Continues R691 (the certificate is the carry-out parity).

---

## 1. THE WRAP INDEX IS ONE BINARY DIGIT `[P]`

`a+b+c < 3h` so `q = ⌊(a+b+c)/h⌋ ∈ {0,1,2}`, and `q = 1` ⟺ **bit `κ` of `a+b+c` is set**. The
certificate of R691 therefore reads a single digit of the ternary addition.

## 2. COMPUTE AT DOUBLE CONDUCTOR `[P]`

Let `Ẽ₃ := e₃(S)` **mod 2** in `𝔽₂[y]/(y^{2h}−1)`. For `u ∈ [h, 2h)`, the only triples with
`a+b+c ≡ u (mod 2h)` are those with `a+b+c = u` exactly (the sum is `< 3h`). Hence

> ### the **upper half** of `Ẽ₃` is exactly the `q = 1` count — the carry.

## 3. THE PHASE MAKES IT A QUOTIENT `[P]`

Write `Ẽ₃ = A + y^h·B` with `A, B ∈ R_h` (lower and upper halves). The fold gives
`π(Ẽ₃) = A + B = e₃(S) mod 2 = 0` — **the Boolean phase** — so `A = B` and

> ### `Ẽ₃ = (1+y^h)·B = w^h·B`, hence **`F = Ẽ₃ / w^h`**.

The carry is the quotient of the doubled-conductor Boolean `e₃` by `w^h`. This is R675's tower
decomposition at the top level, with the identification of the quotient made explicit.

## 4. WHAT THIS RETIRES `[P]`

> ### The whole mod-4 structure at conductor `h` is a **mod-2 computation at conductor `2h`**.

No integer arithmetic, no hand-tracked carries, and — decisively — **no wrap-sign convention**.
That convention is `SAFETY.md`'s hazard #1 and has produced three separate errors in this program
(R638's kill test, the R670-session recurrence, R690's void derivation). Computing one conductor up
removes the object that caused them: `x^h = −1` becomes `y^{2h} = 1`, and the sign is carried by
the ring rather than by the bookkeeping.

This is the Witt statement made concrete: **mod 4 at level κ = mod 2 at level κ+1**.

## 5. THE CERTIFICATE, RESTATED `[P]`

`λ_O(F) = λ_O(Ẽ₃ / w^h)` — an orbit-sum of the quotient. Equivalently, by §2, the parity of the
`Ẽ₃`-coefficients over `h + C`. Everything the kill needs is read off one Boolean object.

## 6. WHAT IT DOES **NOT** SAY `[fence]`

`Ẽ₃ ≠ 0` is **not** safety. `Ẽ₃` is computed from the all-positive configuration; the sign word
enters through `d`, and the kill is `F ∉ Ψ(V_S)`, not `F ≠ 0`. The simplification is to the
*computation* of `F`, not to the criterion.

## 7. STATUS

`[P]` §§1–5. Asserts owed: `Ẽ₃ = w^h·B` and `F = B` against the banked `F` at `h = 16, 32` — this
single check validates the whole reformulation and would have caught all three historical
wrap-sign errors at once.

**Safety(3) is not proved; the prize is not proved.**
