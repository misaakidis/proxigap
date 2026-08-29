# THE PRIZE — ROUND 690 (2026-08-29): **THE CELL DECOMPOSITION — AND A FAILED DERIVATION THAT LOCALISES THE CONTENT IN THE WRAP**

**Symbolic round — no computations run.** Attempts a family-free closed form for the folded carry
by decomposing triples over cells. Two solid results, one contradiction with measurement, and the
cause identified. Reported in that order.

---

## 1. WHAT IS SOLID `[P]`

Group leaves into the cells of the fold. For a cell with `n` points and signed sum `μ`,
`e₂ = (μ²−n)/2` and `e₃ = μ(μ²−3n+2)/6`. Writing `A_t = e₃(\text{cell }t)/2`, `c_t = μ_t/2`,
`B_t = e₂(\text{cell }t)` (all mod 2):

- **`n_t ≡ 2 (mod 4)` ⟹ `A_t = 0`.** (`μ = 2ν`, and `4ν² − 3n + 2 ≡ 0 (mod 4)`, so `4 ∣ e₃`.)
- **`n_t ≡ 0 (mod 4)` ⟹ `A_t = c_t`.** (Same computation with `4ν²−3n+2 ≡ 2 (mod 4)`.)
- `π^k(e₂) = Σ_t B_t x^{2t}` is a unit monomial, and `B_t ≡ n_t/2`, so

> ### exactly **one** cell has `n_t ≡ 2 (mod 4)` — **the anchor** — and all others have `n_t ≡ 0 (mod 4)`.

That is R672's Lemma 2 re-derived with **no family input**: the anchor is forced by the fold
conditions alone.

## 2. THE CONTRADICTION `[X — derivation void]`

Assembling the three triple-types gives `F̄ = σ₃(γ) + x^{2t₀}·γ` with `γ = c` minus its anchor
entry. But `F` is built from the **all-positive** configuration (signs enter through `d`, not `F`),
so `c_t ≡ n_t/2`, which is `0` off the anchor and `1` at it — hence `γ = 0` and `F̄ = 0`
identically. This contradicts R670/R671, which measured **odd orbit-sums on every family**.

## 3. THE CAUSE `[P]` — the wrap sign, again

The exponent arithmetic above was done mod `h` with no sign. The ring is `ℤ[x]/(x^h+1)`: a triple
with `a+b+c = σ + q·h` contributes `(−1)^q x^σ`. This is **convention hazard #1** of `SAFETY.md`,
the one that has bitten this program twice before, and it is precisely what R675 identified as the
carry's content: `C = (e₃⁺ − e₃⁻)/2`, the halved discrepancy between the two wrap conventions.

## 4. WHAT THE FAILURE LOCALISES `[P — the useful part]`

The cell computation above is not merely wrong; it is **exactly zero**. So:

> ### The cell arithmetic contributes **nothing** to the folded carry. Its entire content is the **wrap term**.

That is a sharper statement than the round set out to prove. Every candidate certificate must be a
functional of the wrap parities — how often triple-sums cross the top of the circle — and not of
the within-cell or between-cell counts, which cancel identically.

## 5. NEXT, IN FRAME

Redo §2 with the wrap sign carried: a triple contributes `(−1)^q` where `q = ⌊(a+b+c)/h⌋`, so the
cell decomposition acquires a wrap-parity weight per triple-type. The two solid identities of §1
survive unchanged (they are within-cell and sign-free); what changes is the assembly.

## 6. STATUS

`[P]` §§1, 3, 4; `[X]` §2. Asserts owed: the two per-cell identities; the anchor uniqueness; and —
first — the wrap-corrected assembly against R670's measured folded carries.

**Safety(3) is not proved; the prize is not proved.**
