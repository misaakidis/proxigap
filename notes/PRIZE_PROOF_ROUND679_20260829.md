# THE PRIZE — ROUND 679 (2026-08-29): **THE COMPLEMENT AT SIZE 6** — ball-union plus an alignment condition, the mirror of anchor-plus-unanimity

**Symbolic round — no computations run.** Continues R678 in the complement chart, depth only.

---

## 0. CORRECTION, OWNED (same turn)

An attempted one-line replacement for R677's `|M| = 2` proof used `m(1+e₂(M)) = 0`. **The law is
`m(1+e₂(M)) = c(m) + π·Z`**, not `= 0`; the "improvement" is void and is withdrawn. R677's
factoring proof (`e₃(M)+m³ = πZ` with `e₃ = 0`, so `m³ = πZ`, so `3·lowbit(gap) ≥ h`) stands.

## 1. MASS-LEGALITY FIXES THE BALL SHAPE `[P]`

`|S| ≡ 2 (mod 4)` forces `n = |M| ≡ 2 (mod 4)`: the binary expansion of `n` has bit 1 set and bit 0
clear. So if the complement is a union of balls (R678's conjecture), it contains

> ### **exactly one 2-ball** — the complement-side **cherry**, mirroring the support side's single anchor.

In particular a complement is never a single ball of size ≥ 4 (those sizes are mass-illegal), and
`n = 2` is the unique case where the whole complement *is* one ball.

## 2. SIZE 6, IN CLOSED FORM `[P]`

Let `M = A ⊔ B`, `A` = the 4-element coset of step `h/4` with base `c_A`, `B = {c, c+h/2}`. Ledger:
`e₁(A) = x^{c_A}w^{3h/4}`, `e₂(A) = x^{2c_A}w^{h/2}`, `e₃(A) = x^{3c_A}w^{3h/4}`,
`e₁(B) = x^{c}w^{h/2}`, `e₂(B) = x^{2c+h/2}`. Then

- `v(m) = min(3h/4, h/2) = h/2` ⟹ `v(m³) = 3h/2 ≥ h` ⟹ **`m³ = 0`**;
- `e₂(A)e₁(B)` has depth `h/2 + h/2 = h` ⟹ **vanishes**;
- so `e₃(M) = e₃(A) + e₁(A)e₂(B) = w^{3h/4}·x^{c_A}·( x^{2c_A} + x^{2c+h/2} )`.

All six points share one parity, so `π = 0` and the law reads `e₃(M) = 0`:

> ### `M = (4\text{-ball}) ⊔ (\text{antipodal pair})` is a valid complement ⟺ `c ≡ c_A \pmod{h/8}`.

*(`3h/4 + \mathrm{lowbit}(2(c_A−c) − h/2) ≥ h` ⟺ `\mathrm{lowbit}(2(c_A−c)) ≥ h/4`.)*
At `h = 32`, `c_A = 0`: `M = \{0,8,16,24\} ∪ \{4,20\}` or `∪ \{12,28\}`. The first is
`\{0,4,8,16,20,24\}` — R661's family member, appearing here on the **other side of the mirror**.

## 3. THE MIRROR `[C — the pattern]`

| | support chart | complement chart |
|---|---|---|
| skeleton | union of ⟨3⟩-orbits (ball unions) | union of balls |
| distinguished piece | **one anchor** (unit Frobenius carry) | **one 2-ball** (forced by `n ≡ 2 mod 4`) |
| local condition | levels below the anchor **unanimous** | the 2-ball **aligned** to the ball's lattice (`mod h/8` at size 6) |
| free part | shallower levels free | (to be determined at `n = 10, 14`) |

Both are "skeleton + one distinguished piece + a local matching condition". That the two charts
produce the same shape is the strongest evidence so far that R678's depth-extremality conjecture is
the right complement-side statement.

## 4. NEXT, IN FRAME

`n = 10 = 8 + 2`: `A` an 8-element coset (step `h/8`) with the same 2-ball. The same three-line
ledger computation applies (`m³ = 0` again, since `v(m) = h/2`; one cross term survives), and should
give an alignment condition `mod h/16`. If the pattern is `c ≡ c_A (mod h/2^{i+1})` for an
`2^i`-ball, the complement side is closed in one parametric statement.

## 5. STATUS

`[P]` §§1, 2 (hand-derived from the banked coset ledger); `[C]` §3. Asserts owed: the size-6
alignment law at `h = 32, 64`; the `n = 10` prediction; and the mirror table as a depth statement.

**Safety(3) is not proved; the prize is not proved.**
