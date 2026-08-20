# PRIZE ROUND 440 — CORRECTION: the complement inversion holds at half precision, and the universal product law

**2026-08-20. Analytical; a correction round.** Writing out the mod-4 sign computation at
`|B| = 2` exposed an error in R438–R439: a field identity was used in the local ring. Per R2/R5,
recorded immediately, with the exact salvage — which is sharp and comes with a new theorem.

---

## 1. The error `[retraction in part]`

B49's complement inversion used `P(z) := ∏_{c∈ℤ/h}(1+x^cz) ≡ 1 + z^h (mod 2)`. **False in
`A = 𝔽₂[u]/(u^h)`**: the `x^a` are not distinct roots of a separable polynomial there.
Counterexample, `h = 2`: `(1+z)(1+xz) = 1 + uz + (1+u)z² ≠ 1 + z²`. Consequently:

- B49's `e_i(A) ≡ h_i(B) (mod 2)` — **not valid at full mod-2 precision**;
- B50's membership criterion `G_j(d) = 0 ⟺ 2H_v | j+1` *as a full-precision membership
  statement*, and the address-readout monomial *at full precision* — **rescoped** (see §3);
- R439's "generator support law" sketch (in-chat) — rescoped likewise.

**Audited independent and safe:** B47 (collision dichotomy — subtraction only), B48 (horizon
reversal — exact characteristic-0 identities), B51 (twisted kernel — deletion identity only),
B45–B46, and all of B27–B44. The G-calculus itself (`G_i(d) = 0 ⟺ 2H_v | i+1` as a statement
about AP sums in `A`) is **correct** — the error was only in equating `e_i(A)` with `h_i(B)`.

## 2. The universal product law `[P]` — the salvage's engine

Fold the full-level product pairwise: `(1+x^cz)(1+x^{c+h/2}z) = 1 + εx^cz + (1+ε)x^{2c}z²` with
`ε := u^{h/2} = 1 + x^{h/2}` (Frobenius: `(1+u)^{h/2} = 1 + u^{h/2}`), and `ε² = u^h = 0` —
**dual numbers**. Hence `P(z) = P₁(z²)·(1 + ε·D(z))` recursively down the tree, and every
level's correction has `u`-order `≥ 2^b·(h/2^{b+1}) = h/2`:

> ### `P(z) = (1 + z^h) + O(u^{h/2})`, corrections explicitly tree-recursive.

Hand-verified at `h = 2` (correction order `1 = h/2`) and `h = 4`
(`u³z + u²z² + u³·unit·z³ + u²z⁴`, minimal order `2 = h/2`). Mechanism: Frobenius + nilpotency —
mechanism-named per R6. The corrections all landing exactly at the halfway digit is the level
structure itself: the universal object of the level is `1 + z^h` to half precision, and its
second half *is* the Merkle tree of the full domain.

## 3. The rescoped laws `[P at half precision]`

- **Complement inversion:** `e_i(A) ≡ h_i(B) (mod 2, u^{h/2})` — valid through the top half of
  the mod-2 digits (`h/2 = 64` digits at the instance). Exact inversion:
  `e_i(A) = Σ_r e_r(F)·h_{i−r}(B) (mod 2)` with `e_r(F)` read off §2's recursion.
- **Membership:** `2H_v | j+1` is **necessary at half precision** (`e_j(A) ≡ 0` requires
  `G_j(d) ≡ 0 mod u^{h/2}`); exact membership couples `h_j(B)` to `P`'s corrections —
  computable, no longer claimed for free.
- **Address readout:** `cert ≡ x^{(j+1)b₂} (mod 2, u^{h/2})`, which by Lucas still determines
  `(j+1)b₂ mod h/2` — half the address bits, still massively overdetermined for
  injectivity-mod-rotation. The Merkle-path readout survives at half resolution per level; the
  second half of each level's digits carries `P`'s tree corrections — i.e. **the readout's fine
  digits are the universal tree's own data**, which is what a Merkle path should be.

## 4. Method note

This is R5 working as designed ("claims die from being written in full") and R2's scar
re-earned: *a claim about a digit must be proved digitally* — a field identity is a shape
argument in a local ring. The half-precision structure was invisible until the mod-4
computation forced `P`'s exact value. Machine checks owed when experiments resume: `P` mod 2 at
`h = 8, 16` against §2's recursion; the half-precision inversion at `n = 32`; the exact
membership list for `|B| = 2` at `n = 32` against the measured empty `t = 7`.

## Fences

§2 is proved (two-line mechanism + two hand checks). §3's rescopes are proved consequences.
R438's B49 base cases: `|B| = 1` emptiness survives at half precision (a monomial is nonzero mod
`u^{h/2}`); the `|B| = 2` collision-classification route stands but must run at half precision
with §2's corrections available for the exact statements. **The prize is not proved.**
