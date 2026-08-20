# PRIZE ROUND 449 — verification has a formula: the polyphase matrix, det = the carry locator, and the exception list = the poles of the inverse chain

**2026-08-20. Analytical** (user: what are the digital formulas of verifying — FRI/FIR — and do
they supply rigidity). They do. This round derives the explicit self-similar transfer matrix
owed since R446–447.

---

## 1. One verification level, as a formula `[P]`

FRI's step: `f(x) = f_e(x²) + x·f_o(x²)`, check `f₁ = f_e + βf_o`. Chain side: the locator's
first tree factor in `x`-coordinates is `V_T(x) = V_{P̄}(x²)·D_U(x)`; split the carry word
`D_U(x) = A(x²) + x·B(x²)`. Through the locator dictionary (A9), with `y = x²` and the modulus
folding (`x^n − 1 = y^h − 1`):

> `V_T·f̂ = V_{P̄}(y)·[(Af_e + yBf_o)(y) + x·(Bf_e + Af_o)(y)]` — the syndrome's even/odd
> coordinates are **level-down syndromes of two derived words against the folded locator**.

So one verification level is the **polyphase matrix** `M_U = [[A, yB], [B, A]]` acting on
`(f_e, f_o)`, and full verification is `∏_b M_{U_b}` down the tower — **the self-similar
transfer matrix of B58/B59, explicit**, entries = the carry words' polyphase components. The
rung-halving schedule falls out word-side (the `a`-window splits `⌈a/2⌉ + ⌊a/2⌋` by parity).

## 2. The determinant is the rigidity `[P]`

`D_U(x)D_U(−x) = ∏_{τ∈U}(x² − τ²)` gives, for even `|U|`:

> ### `det M_U = A² − yB² = V_{Ū}(y)` — the folded carry word's own locator.

Each level is invertible **exactly away from the carry support**; the inverse is
`adj(M_U)/V_{Ū}`, so peeling a level divides by the carry locator:

> **The exception list (dual numerals, multiplicities) = the poles of the inverse verification
> chain, located at the carry supports.** M4/binding = the pole-residue analysis of one explicit
> rational matrix product — the poles generate only the listed units. E1's Newton polygon = the
> valuation profile of `det = ∏_b V_{Ū_b}` — B21's valley in matrix clothing.

## 3. The identities connected

FRI's `f₁ = f_e + βf_o` is the `(1, β)`-line specialization of `M_U`; the pencils are such lines
with monomial data — protocol soundness and the chain's census are cokernel statements about the
same product. And read as **FIR**: `M_U` is the polyphase matrix of a two-channel filter bank
(the carry words are the filters); classical perfect reconstruction = unimodular determinant —
here `det = V_{Ū}`: **the fold tower is a filter bank, and binding = perfect reconstruction up
to the listed poles.** The elementary engineering home of the structure.

## 4. Owed

(i) The residue calculus at one pole (one carry point) — the first exception-unit derived from
the matrix; (ii) the product's cokernel written for one full tower at small `n`; (iii) the
standing machine queue (all prior tests double as pole tests).

## Fences

§1–§2 are proved (polyphase algebra; three lines each). §3 is identification. **The prize is
not proved.**
