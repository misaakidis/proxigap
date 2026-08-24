# PRIZE ROUND 479 — the log-linearisation executed: the power-sum tower, and why the additive picture cannot carry the census

**2026-08-24. Proof + validation + one negative.** Executing the lever flagged last round: take
logarithms, turn the tower's product into a sum. It works completely and gives an exact identity.
It also, on inspection, **closes itself off** — the dictionary back to the conditions is separated
from the phenomenon by a precision barrier larger than the whole census. Recording both.

---

## 1. The power-sum tower `[P + M 4,752/4,752]`

`\log F_T(z) = Σ_{α∈T}\log(1+αz) = Σ_{r≥1}(−1)^{r−1}p_r(T)z^r/r`, so the entire tower moves to the
power sums — where the fold acts **diagonally**: a full sibling pair contributes `c^r + (−c)^r`,
which **vanishes for odd `r`** and equals `2(c²)^{r/2}` for even `r`. Iterating down the levels:

> ### `p_r(T) = Σ_{b=0}^{v_2(r)} 2^b·p_{r/2^b}(U_b)`

— exact, with only `v_2(r)+1` terms. `[M]` verified exactly on 4,752 `(T,r)` pairs at `n = 16, 32`.
The tower's **product** `∏_bD_{U_b}(X^{2^b})` has become a **weighted sum over levels**, the weights
being the same `2^b` as in the mass numeral `m = Σ_b2^b|U_b|` (B71). Corollaries:

- **`r` odd ⟹ `p_r(T) = p_r(U_0)`.** The odd Fourier coefficients of the error support see *only*
  the level-0 half-used set — the additive form of B62's parity separation.
- **`p_r(T) ≡ |U_0| (mod 𝔮)` for every `r`.** `[M]` Every Fourier coefficient has the *same* first
  digit, namely the parity of the half-used count — the additive form of "the first digit is blind"
  (B71), and about as blind as a statement can be.
- **Valuation.** `v(p_r(T)) = \min_b[\,b·h + v(p_{r/2^b}(U_b))\,]` when the minimum is unique. Since
  `|U_0|` is even, the `b = 0` term has `v ≥ 1` and the `b = 1` term has `v ≥ h`: **to depth `< h`,
  every Fourier coefficient is controlled by `U_0` alone.**

This is the cheapest and most linear description of the tower the program has: one weighted sum, no
coupling between levels, the fold diagonal, and (per the harmonic bound) a total price of
`⌊\log_2 m⌋` powers of 2 to enter it.

## 2. Why it cannot carry the census `[P — a negative]`

The conditions and the certificate live in the **elementary** symmetric functions, so the additive
picture is only useful through the `e ↔ p` dictionary. That dictionary is asymmetric:

- `e → p` (Newton) is integral — free;
- `p → e` costs `v_2(r!) = r − s_2(r)` **powers of 2**, i.e. `(r − s_2(r))·h` units of `v_𝔮`.

Now compare with the scale of the objects being described. The certificate is a **`𝔮`-unit** (`v = 0`,
the fifth vacuity theorem), and the census's entire margin is a few bits. But at the prize band's
middle pencil, `r = 63` gives `v_2(63!) = 57` powers of 2 — **`57h = 7296` units of `v_𝔮`**, against
an object of valuation `0`.

> ### The dictionary's denominators exceed the phenomenon by four orders of magnitude in valuation. Expressing a `𝔮`-unit through the power sums requires cancellation of `≈7300` digits, so the additive picture — though exact, linear and cheap to enter — **cannot bound anything the census cares about.**

This is a sixth result of vacuity type, and it is a *precision* obstruction rather than a counting
one: Fourier/additive methods are blind here not because they measure a growth rate (§4 of the RD
note) but because the transform's 2-adic denominators dwarf the quantities being transformed.

**So last round's "most promising untried lever" is closed.** Better to know: the caveat recorded
there ("a price, not a licence") turns out to be decisive, and the multiplicative picture is not a
habit of this program but a necessity.

## 3. What survives

§1's identity is worth keeping for what it *does* settle:

1. It gives the **exact** additive form of the carry tree, matching `m = Σ_b2^b|U_b|` term for term —
   two numerals with the same digits, one for the mass and one for each Fourier coefficient.
2. It proves the parity separation additively, with no polyphase algebra.
3. It makes the blindness of the first digit vivid: *every* Fourier coefficient has the same leading
   digit, for every `r`. There is no `r` at which the first digit distinguishes anything.

## Fences

§1 is a proof, validated exactly on 4,752 pairs at two lengths. §2 is a proof (Legendre's formula
plus the `𝔮`-unit property of the certificate), and it is a negative result: it rules out a route,
it does not advance the census. **The prize is not proved.**
