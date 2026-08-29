# THE PRIZE — ROUND 677 (2026-08-29): **THE COMPLEMENT DUAL** — the phase restated on the missing set, and the dense corner classified in four lines

**Symbolic round — no computations run.** Executes lead #1 of `SAFETY.md` §10½ ("proved but
unexploited"): the flatness/complement view, never aimed at completeness.

---

## 1. THE FULL-CIRCLE CONSTANTS `[P]`

For `T = ℤ/h`, `h = 2^κ ≥ 8`, in `R_h`: translation acts transitively on positions (3 is a unit),
so every coefficient of `e_k(T)` is equal, and counting gives
`e₁(T) = Z`, `e₂(T) = Z_e`, `e₃(T) = Z` — the coefficients `(h−2)/2` and `(h−1)(h−2)/6` being odd.
Here `Z = w^{h−1}` (socle), `Z_e = w^{h−2}`, `Z_o = Z + Z_e`, and `Z·g = ε(g)·Z`.

## 2. THE COMPLEMENT IDENTITY `[P]`

Splitting `T = S ⊔ M` at `e₂` and `e₃`, the `e₂(M)` terms cancel and:

> ### `e₃(S) = e₃(M) + e₁(M)³ + α·Z_e + β·Z_o`,  `α = 1 + n̄_o + C(n,2)`,  `β = 1 + n̄_e + C(n,2)`

(`n = |M|`; `n̄_e, n̄_o` the parities of `M`'s even- and odd-position counts). On the mass-legal
range `n ≡ 2 (mod 4)` — forced by `|S| ≡ 2 (mod 4)` — this collapses to

> ### **`S` is a phase member ⟺ `e₃(M) = e₁(M)³ + π·Z`**, `π = n̄_e`.

Equivalently, by Newton, **`σ₃(m) + m·e₂(M) = π·Z`**: the missing set's own defect must sit at the
**socle**. That is an extremely rigid target — the right-hand side has only two possible values.

## 3. THE DENSE CORNER, CLOSED `[P]`

`|M| = 2`: `e₃(M) = 0` and `σ₃(m) + m e₂(M) = (x^a+x^b)³ = m³`, so the condition is `m³ = 0`, i.e.
`3·2^{v₂(gap)} ≥ h`, i.e. `2^{v₂(gap)} ≥ h/2`:

> ### The phase members with `|M| = 2` are **exactly** `S = ℤ/h ∖ {a, a+h/2}` — the complement is an antipodal pair — `h/2` per conductor, every conductor.

*Cross-checks:* at `h = 8` this is `{1,2,3,5,6,7}`; the count `h/2 = 16` matches the banked census's
mass-30 population at `h = 32` exactly. (`|M| = 0` gives `e₃(T) = Z ≠ 0`; `|M| = 1` is
mass-illegal and dies anyway since a monomial is never `Z_e` or `Z_o`.)

## 4. WHY THIS MATTERS — the dual inverts the difficulty

The trace-width accounting (`SAFETY.md` §5½, R675) places the hard corner at **high mass**, where
the builder's constraint deficit `h − m` is smallest, and that is also where the classification
work was expected to be hardest. In the complement view **high mass = tiny `M`**, and tiny objects
are enumerable in a few lines — §3 is the first instance.

> ### The support view is easy at low mass and hard at high mass; the complement view is exactly the reverse. Together they are the **two ends of one squeeze**, which is the architecture the older syntheses called for and never had a second end for.

Next complement sizes are `n = 6, 10, …` (only `n ≡ 2 mod 4` is mass-legal). At `h = 32`, `n = 6`
should reproduce the census's mass-26 population (48); that is the first real test of the dual as a
classification instrument, and it is a small symbolic computation rather than a sweep.

## 5. STATUS AND FENCES

All `[D]` (symbolic; the identity and the `|M|=2` theorem are hand-derived), with two independent
cross-checks passed (the `h=8` member; the mass-30 count). Asserts owed: the three full-circle
constants; the complement identity on random `S`; the `|M|=2` classification against the census at
`h = 16, 32`; and the `n = 6` prediction.

**Safety(3) is not proved; the prize is not proved.**
