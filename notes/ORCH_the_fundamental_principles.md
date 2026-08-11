# THE FUNDAMENTAL PRINCIPLES: a synthesis round. Strip the whole arc (maximality closure Thms 19–42, the
# first-moment bypass Thm 43, the reading determination, the energy floor `E ≥ log p`) to its organizing
# principles. **The one principle: the list count is an ADELIC HEIGHT, and the prize asks for its
# WORST-CASE value at a GIVEN field. Every closed result is a statement about a MEAN or an ALGEBRAIC
# RIGIDITY; every open result is a statement about a TAIL AT A SINGLE POINT. That fault line —
# mean/algebra vs tail/point — runs through everything.** Two walls, one cause: the prize is `max` not
# `mean`, at a given field not averaged, and the equidistribution wall is exactly where those two "nots"
# meet.
#
# **BIT-GAIN 0.0000. A synthesis/brainstorm round — no new theorem, it organizes the banked ones into an
# architecture and states honestly which principles CLOSE a half and which only LOCALIZE the open wall.**

*Brainstorm/synthesis output. **[P]** = rests on a proved banked theorem; **[C]** = conjectural /
organizing hypothesis; **[M]** = measured. This note is a map, not a proof; it names the principles the
program has surfaced and tags each by status.*

---

## 0. The single principle

**The list `Λ(𝒞, δ*)` is an adelic height; the prize is its worst-case bound at a given field.** The
count splits by *place*, and the difficulty is concentrated at the finite places, at a single point, in
the tail. Everything below is a facet of this.

## Tier I — the architecture (what the object *is*)

**P1. Two-place decomposition — the product-formula duality. [P for the two closed places, C for the
coupling]**
`Λ(𝒞, δ*) = structured + accidents`, a split by place:
- **Place ∞ (archimedean):** angular geometry, log-energy `Σ_k |p_k|²/(kN²)`, equidistribution, mutual
  coherence `μ = 0`, the Kronecker vacuum. Field-independent, **closed**.
- **Place 2 / λ-adic:** valuations, carries, parity, ultrametric separation, the maximality minors.
  **Closed** (Thms 19–42).
- **Coupling:** the product formula `∏_v |x|_v = 1`. Accidents are the finite-place correction; place-`p`
  divisibility is *paid for* in place-∞ energy — the floor `E ≥ log p` (`ORCH_the_surface_tension.md`).
The prize = closing all places at once for one field. We closed place 2 and place ∞ *on average*; the
open wall is the finite places *at a point*.

**P2. The quantifier is the whole game — the mean cannot cross `∀`. [P — reading determined]**
Reading A (intended, `ORCH_the_reading_determined.md`): `∀` fields. Every working tool — first moment,
`μ = 0`, char-0 count — is an **averaging** tool; each disposes of "all but a `2^{−26}` minority" and
none crosses `∀`. The difficulty is not a missing estimate but a quantifier no average reaches. A
solution must be per-field and un-averaged.

**P3. Ground-state rigidity — the Kronecker vacuum. [P]**
Energy-minimizing / height-zero configurations are exactly the antipodal lifts (Kronecker: height 0 ⟺
root of unity). The vacuum is rigid and understood; the worst word is the most symmetric config
(half-subgroup, Thm 37). All difficulty is in the excited states — which is *why* the gap is a
large-deviations problem: the ground state is free, the tail is everything.

## Tier II — the engine (what makes it *compute*)

**P4. `𝔽₂` is the hidden processor. [P]**
Smooth 2-power domain ⟹ residue field `𝔽₂` ⟹ the combinatorial layer is **binary**: parity law (units
`≡ 1 mod λ`), carry principle (Kummer `v₂ = #carries`), submask inversion, Graham–Sloane distance-4, the
mod-4 dichotomy of Thm 41. The 2-power structure is the *reason* the algebra closes: `GF(2)` arithmetic
(XOR butterflies, ANF, Reed–Muller) is exact and finite.

**P5. One master invariant: `σ_1`. [P]**
The Galois handle `p_m = τ_m(σ_1)` makes every power sum a Galois twist of the first; the whole valuation
structure is a function of `v_λ(σ_1)` alone. `σ_1` = barycenter / DC Fourier mode / first moment.
**One degree of freedom, read many ways.**

**P6. Ultrametric separation closes the algebra. [P]**
A maximality minor vanishes iff two λ-valuations collide; the valuation ladder proves consecutive odd
indices lie in opposite classes mod 4, so they never collide (`v(a+b) = min` when `v(a) ≠ v(b)`). The
algebraic half is a discrete-valuation problem and is finished; the measure half is a
continuous-equidistribution problem and is not.

## Tier III — the tower and the finiteness

**P7. Exact self-similar fold tower. [P]**
Each rung halves (`ζ_u → ζ_{u/2}`); even power sums live in the subring; the fold is `Gm`'s 2-isogeny;
the ambient object is the 2-adic solenoid / Bruhat–Tits tree. Results propagate rung-to-rung for free —
Cor. 42 closes every rung at once. A true flagship statement is a whole-tower statement.

**P8. One hard bound, three readings. [P]**
`|N(v)| ≤ a^{u/4}` is simultaneously the sparsity floor (combinatorics), the energy ceiling (potential
theory), and the budget that pays for at most one large prime (divisor counting). The first-moment
bypass, the energy floor `E ≥ log p`, and the Parseval/AM–GM norm bound are the *same fact* in three
costumes. The accident channel's finiteness has a single source.

**P9. Rank-one duality = the generic/structured gap. [P/C]**
The dual is rank one — the geometric-progression key `(1, x, x², …)`, one degree of freedom where
genericity assumes many. This is *why* three literatures (list-decoding capacity, Steinitz/module
invariants, ideal-lattice regularity) each have a complete generic theory and nothing for ours. The
prize's content **is** the gap between generic RS and the structured 2-power domain.

## Meta-principles — how the proof behaves

- **M1. Measure, then prove.** The valuation ladder was found numerically (mod-4 dichotomy, zero
  failures) and proved by assembling banked lemmas. Structure announces itself before it is provable.
- **M2. Name the reading before the tool.** Three rounds aimed equidistribution/large-sieve at a problem
  the construction solves with a one-paragraph first moment — because the quantifier (A vs B) had not
  been named. The tool is downstream of the reading.
- **M3. The generic/structured gap IS the prize.** Anything that also holds for a random code is not
  touching the difficulty. The load-bearing structure is exactly what makes the domain non-generic:
  2-power smoothness, rank-one dual, `𝔽₂` residue.

## The honest core

**Two walls, one cause.** Everything closed is a *mean* (place-∞ energy minimized at the vacuum; accident
first moment) or an *algebraic rigidity* (place-2 ultrametric separation). Everything open is a *tail at
a fixed point* (`ω_m` for a given `p`). The prize is `max` not `mean`, at a given field not averaged, and
the equidistribution wall is where those two "nots" meet: a large-deviations rate function for the
log-energy that must beat exponential at a single prime. None of P1–P9 crosses it; they **localize** it.
That is the honest standing — the program has reduced a grand challenge to one named, sharp, un-averaged
tail estimate, and correctly refuses to claim the estimate it does not have.

## Standing

**BIT-GAIN 0.0000.** No bound moves; this is a map of the banked results.

**Rests on proved theorems [P]:** P1 (two closed places), P2 (reading A determined), P3 (Kronecker
vacuum / Thm 37), P4 (`𝔽₂` engine / Thms 19,24,38,41), P5 (Galois handle), P6 (ultrametric separation /
Thms 41–42), P7 (fold tower / Cor. 42), P8 (norm bound / Thm 43).

**Organizing / conjectural [C]:** the product-formula *coupling* as the exact controller of accidents
(P1); the strong form of P9 (that rank-one-ness is the complete explanation of the generic/structured
gap). These are framings, not theorems, and are marked so.

**Not claimed:** that any principle here bounds `ω_m` for a given field. They localize the open wall to a
single large-deviations estimate; they do not supply it. Surface tension in the Plateau sense (rejected
in `ORCH_the_surface_tension.md`) is not invoked; the operative energy is the log-height.
