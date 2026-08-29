# THE PRIZE — ROUND 701 (2026-08-29): **R700 VERIFIED AND HALF-REFUTED** — the one-equation identity is exact; the norm criterion is vacuous

**Verification round.** `experiments/r701_mod4.py`.

## CONFIRMED `[T]`

Over `ℤ[x]/(x^h+1)`, on **all 6432** signed pair-free configurations at `h = 8` (exhaustive), 2000
random at `h = 16`, 300 at `h = 32` — zero failures:

- the integral identity `3e₃ = 3e₁e₂ − e₁³ + σ₃(e₁)`;
- its mod-4 form `e₃ ≡ e₁e₂ + e₁³ − σ₃(e₁) \pmod 4`;
- **the equivalence `e₃(U) ≡ 0 \pmod 4 ⟺ σ₃(f) ≡ f·(e₂+f²) \pmod 4`.**

> ### R700 §1 stands: **the kill is the phase's own equation mod 4** — one equation, two moduli.

## REFUTED `[X]`

R700 §3 proposed `safety(3) ⟺ f·(N(H)−1) ≢ 0 \pmod 4`. Measured over all 4 phase supports at
`h = 8` and **all 256** (support, sign-word) pairs:

- `f·(N(H)−1) ≡ 0 \pmod 2` on 256/256 — the phase's norm condition ✓;
- `f·(N(H)−1) ≡ 0 \pmod 4` on **256/256** — the kill is **never** detected.

> ### The norm condition is **necessary but vacuous**: it is satisfied mod 4 by every configuration, while `e₃ ≢ 0 \pmod 4` for all of them. It cannot certify.

**Why**: Hilbert 90's converse fails here, and the obstruction lives in `H¹`, not in the norm. The
norm is the *coarsest* invariant of the multiplicative class and it simply does not see the second
digit. R700 §4's claim that the additive apparatus (`Ψ`, its kernel, the rank test) was "an
artifact" is therefore **wrong**: that apparatus is what actually distinguishes the digits, and the
multiplicative route discards exactly the information the kill needs.

## STATUS

`[T]` the identity and the equivalence; `[X]` the norm criterion. The kill's certificate remains
the open object, and the orbit-sum / class criteria remain provably partial (R694, R699).

**Safety(3) is not proved; the prize is not proved.**
