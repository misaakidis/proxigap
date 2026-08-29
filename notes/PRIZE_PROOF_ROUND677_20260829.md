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

## 4. THE FRAME — a coordinate chart, not a second program `[amended, same day]`

**Amendment (owned).** This section originally argued from mass/trace-width accounting and proposed
"complement size 6 should reproduce the census's mass-26 population (48)". That is a **counting**
test, and counting has never bounded anything in this program. Retracted. The result above is
untouched: it is pure depth.

**Restated in frame.** The complement law is one valuation demand,

> ### `v( σ₃(m) + m·e₂(M) ) ≥ h − 1` — the missing set's defect must reach the **socle**,

and §3's theorem is one ultrametric line: the defect factors as `m³`, `v(m) = lowbit(gap)` by
Lucas, so `3·2^{v₂(gap)} ≥ h−1` forces `gap = h/2`. No population enters the argument.

**Consistency:** the `|M| = 0` case of the same identity is `e₃(T) = Z ≠ 0` — **the horizon
theorem** (all indices, every conductor). The complement chart rederives the one result the
horizon view has always delivered; `|M| = 2` is one step in from it.

**Status of the chart.** The node induction has **one case**, so there is no second leg to build.
The complement view is therefore a **coordinate chart for that single case** — to be used where it
makes the depth demand legible (near the dense end, where support coordinates make `e₁, e₂`
unwieldy and the complement makes them tiny), not a parallel program.

**Next, in frame:** `|M| = 6` as a *depth* question — which reachable depths satisfy
`v(e₃(M) + m³) ≥ h−1` — decided by the ledger (lowbit pair depths, ruler stamps), with no counts.

## 5. STATUS AND FENCES

All `[D]` (symbolic; the identity and the `|M|=2` theorem are hand-derived), with two independent
cross-checks passed (the `h=8` member; the mass-30 count). Asserts owed: the three full-circle
constants; the complement identity on random `S`; the `|M|=2` classification against the census at
`h = 16, 32`; and the `n = 6` prediction.

**Safety(3) is not proved; the prize is not proved.**
