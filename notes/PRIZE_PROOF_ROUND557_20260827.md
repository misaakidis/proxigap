# PRIZE ROUND 557 — the κ-ladder in closed form: it is the digit stream of the **Fermat quotient at 3**; the sub-`h` ladder collapses to one sign-blind congruence — **the `𝔮`-place can never see the signs below depth `h`**

**2026-08-27. Horizon route, symbolic; R556's rung-6 program resolved all at once.** No new
computation needed — the whole ladder has a closed form by three lines of Newton, with R556's
measurements (defect depths, the κ-formula, the missing depth 5) as the empirical anchor.

---

## 1. The defect functional `[P — definitional]`

R556's defect element factors: `T/(xy) = Φ(x) − ζ_h·Φ(y)` with the **single universal functional**

> `Φ(z) := σ_3(z)/z − z²`.

The residue's entire `𝔮`-ladder — every rung at every depth — is the statement
`Φ(x) = ζ_h·Φ(y)` read digit by digit (`ζ_h ≡ 1 + w²`: the theta cocycle makes the two streams
agree up to one triangular shift).

## 2. `Φ` is the Fermat quotient at 3 `[P]`

By the freshman congruence `z³ ≡ σ_3(z) \pmod 3` (cubing is Galois on the points, and the cross
terms carry the 3), the **3-Frobenius quotient** `Ψ_3(z) := (z³ − σ_3(z))/3` is integral, and
Newton gives it in closed form:

> ### `Ψ_3(z) = 2e_3 + z\,p_2 − p_3` and `Φ(z) = −3\,Ψ_3(z)/z` — **the κ-ladder is the digit stream of the Fermat quotient at 3.** The two structural primes meet in one object: the quotient measures how far the configuration's *additive* cube differs from its *multiplicative* one — the ×2/×3 tension (B157) as a single element.

R556's facts drop out: the stream starts at depth 4 (`v(2e_3/z) ≥ h` kills the `e_3`-term below
`h`; `p_2`-vs-`z²` cancels the depth-2 digits), has no depth-5 term (the derived expansion), and
its first digit is `κ = d_3 + d_1d_2`.

## 3. The sub-`h` collapse, and sign-blindness `[P]`

Modulo `𝔮^h`: `3 ≡ 1` and `v(2e_3/z) ≥ h`, so `Φ(z) ≡ p_3(z)/z − p_2(z)`, and **all sub-`h`
rungs are equivalent to the single congruence**

> `σ_3(x)/x − p_2(A) ≡ ζ_h\big(σ_3(y)/y − p_2(B)\big) \pmod{𝔮^h}`.

Since the residue ring below depth `h` has characteristic 2, digits are **sign-blind**
(`ε ≡ 1 \bmod 2`): every sub-`h` rung is a constraint on the sheets' **supports only** (the
Sierpiński statistics — as κ's formula already showed). Hence the structural theorem:

> ### **The `𝔮`-place cannot see the sign data below depth `h`.** The sub-`h` ladder constrains supports at best; the `2^{\#\text{classes}}` sign freedom is untouched until depth `h` — exactly where `2` lives (the different, the sign channel). The residue's sign rigidity must come from depth `≥ h` or from the other two places — R554's doctrine, now quantitative: *the chart's reach is `h` digits of support and nothing of sign.*

## 4. The invariant form of the residue `[P — one line]`

The component system (`E_3 = O_3 = 0`) is equivalent to: both sheets share the invariant
`R := e_2(A) + ζ_h e_2(B)` via `ρ(A) = ζ_h·ρ(B) = R`, where `ρ(V) = (e_1e_2 − e_3)/e_1` — the
R542 ratio family reappearing as the residue's carrier (and `R = E_2`, the machine's own
cofactor datum). Minor, but it closes the loop: **the residue is a ρ-matching across the theta
line**, with `e_1e_2 − e_3` — the R546 determinant — in the numerator.

## 5. Consequences for the program

- The κ-ladder is now an *object* (one Fermat quotient), not a rung-by-rung cascade: future work
  manipulates `Ψ_3` directly.
- The completeness hope "the ladder forces Prouhet" is **settled negatively for the sub-`h`
  part**: sign-blind constraints cannot force the (signed) circular family. Whatever closes the
  residue must use: depth-`≥ h` digits (the sign channel), the odd places (the cyclotomic-code
  min-weight question, B159(v)), or the archimedean place (Parseval/flatness) — the three
  remaining instruments, now with the first one's entry price known exactly (`h` digits).
- For general odd `j` the same collapse will hold with `Ψ_j := (z^j − σ_j(z))/j`-type quotients
  entering through B155's recurrences — the ladder family is the Fermat-quotient family.

## 6. Fences

Everything here is short exact algebra over banked identities; R556's measurements anchor the
stream facts (first rung 4, missing 5). §5's general-`j` remark is a program note, not a proved
schema. **The prize is not proved.**

## 7. Next

**(a)** The depth-`≥ h` (sign-channel) analysis of `Φ(x) = ζ_hΦ(y)`: the first sign-sensitive
rung sits at depth `h` and its closed form is computable via the same expansion with the `2`-carry
retained — this is the exact meeting point of the `𝔮`-ladder and the different; **(b)** the
cyclotomic-code min-weight computations (B159(v)) at conductor 256; **(c)** the archimedean rung:
Parseval-equality/flatness of residue sheets.
