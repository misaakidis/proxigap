# THE ENERGY FLOOR: the "surface tension" instinct, named correctly and measured. **The relevant energy
# is NOT surface tension (Plateau / minimal-surface / mean-curvature — a 2-D area functional with no
# home on a 1-D circle of roots). It is the logarithmic / adelic height, and it governs the last rung
# exactly.** Two facts, the second measured:
# (1) **Equidistribution IS energy minimization in the tower's own coordinates.** The log-energy excess
#     of a shell configuration `S` over uniform is `I(μ_S) − I(Haar) = Σ_{k≥1} |p_k(S)|²/(k·N²)`, whose
#     `p_k` are the exact Newton power sums the valuation ladder (Thm 41) runs on (`p_m = τ_m(σ_1)`).
#     "Minimize energy" = "all power sums small" = equidistribution. Not an analogy; the energy *is* that
#     sum.
# (2) **Accidents are the HIGH-energy configurations, with a sharp floor `E(v) ≥ log p`.** Measured at
#     `u = 16` over all `3^8` ternary vectors (exact norms): accident vectors have mean `log|N| = 5.80`
#     vs `3.91` for accident-free; **zero** of 2304 accidents sit below the accident-free mean, and the
#     minimum accident energy is `4.575 = log 97` **exactly** — the log of the smallest large prime it
#     can host. An accident must PAY archimedean energy `≥ log p` (to be divisible by `p`, need
#     `|N| ≥ p`). Low-energy (near-equidistributed) configurations cannot reach a large prime — they are
#     accident-free by necessity. That is the "surface tension": the log-energy resists forming a deep
#     accident, and the resistance is quantitatively `log p`.
#
# **The unification (and the catch).** The floor `E ≥ log p` is exactly Theorem 43's sparsity ceiling
# read as energy. For the prize: `|N| ≤ a^{u/4} = 2^446.5` (budget 446 bits), each large prime costs
# `252` bits, so one budget pays for at most `⌊446/252⌋ = 1` prime — which IS the "each vector charges
# at most one large prime" step of the first-moment bypass. **The surface-tension picture recovers and
# unifies Theorem 43: the first-moment bypass is an energy-budget argument.** It therefore lands where
# Thm 43 lands and no further: energy minimization gives the ground state trivially (Kronecker: roots of
# unity = the antipodal lifts); bounding `ω_m` for reading A is a TAIL / large-deviations statement for
# the log-energy, and archimedean discrepancy methods give polynomial not exponential tail rates. Same
# wall (the one the reading determination just nailed as intended), more physical clothing.
#
# **BIT-GAIN 0.0000.** New and real: the exact accident-energy floor `E(v) ≥ log p` (measured + analytic),
# and the recognition that Theorem 43 is an energy-budget count. Unchanged: the reading-A equidistribution
# wall, now seen as large-deviations for the log-energy rather than minimization.

*Round output. **[P]** proved (elementary/analytic), **[M]** measured (`experiments/surface_tension.py`,
`u=16`, exact). A reframing round prompted by "could surface-tension energy minimization be what happens
on the last rung?" — answered: right instinct, wrong energy name; the correct energy re-derives the
banked bound and does not cross it.*

---

## 1. Which energy — the two candidates

**Rejected: surface tension (Plateau).** Mean-curvature flow and minimal surfaces minimize a 2-D *area*
functional. The tower's objects are the roots `{ζ^i : i ∈ S}` on the unit circle — a 1-D configuration.
There is no surface whose area to minimize; the intuition, taken literally, has no referent here.

**Correct: logarithmic (adelic) energy — potential theory.** For a probability measure `μ` on the unit
circle with Fourier coefficients `c_k = ∫ z^{−k} dμ`, the logarithmic energy relative to Haar is
`Σ_{k≥1} |c_k|²/k`. For the empirical measure `μ_S = (1/N) Σ_{i∈S} δ_{ζ^i}` (`N = u/2`),
`c_k = \overline{p_k(S)}/N`, so

> `I(μ_S) − I(Haar) = Σ_{k≥1} |p_k(S)|² / (k · N²)`.   **[P]**

The equilibrium (energy-minimizing) measure on the circle is Haar, so **minimizing this energy is exactly
equidistribution**, and the minimizer is reached iff every power sum `p_k` is small. These `p_k` are the
very objects the valuation ladder is built from (`p_m = τ_m(σ_1)`, Thm 41). Energy minimization is
equidistribution written in the tower's coordinates.

## 2. The accident-energy floor **[M] + [P]**

An accident is a mod-`p`-only vanishing `𝔭 ∣ V(ζ)`, `V(z) = Σ_j v_j z^j`, `v ∈ {0,±1}^{N}`. The
archimedean size is the norm `N(v) = ∏_{prim ζ} V(ζ) = Res(V, Φ_u) ∈ ℤ`, and its log is the
archimedean log-energy `Σ_{prim ζ} log|V(ζ)|`.

**Floor (analytic).** If `p ∣ N(v)` then `|N(v)| ≥ p`, so `energy(v) = log|N(v)| ≥ log p`. An accident at
a large prime *costs* at least `log p` of archimedean energy. **[P]**

**Measured at `u = 16`** (all `3^8 = 6561` ternary vectors, exact resultants against `Φ_16 = x^8+1`;
"large prime" = `p ≡ 1 mod 16`, `p ≥ 97`):

| class | count | ⟨log\|N\|⟩ | min | max |
|---|---|---|---|---|
| accident (hosts a large prime) | 2304 | **5.797** | 4.575 | 7.41 |
| accident-free | 4256 | **3.908** | 0.00 | 7.78 |

- **Zero** of the 2304 accidents lie below the accident-free *mean* energy `3.908`.
- The minimum accident energy `4.575 = log 97` **exactly** — the floor is achieved, not merely respected.
- Global max `log|N| = 7.784` is the sparsity ceiling `= (u/4)·log a`-type bound in nats.

So accidents populate the *high-energy tail*; the near-equidistributed (low-energy) bulk is
accident-free because it cannot pay the `log p` toll. **[M]**

## 3. The tension is the adelic product formula

Why must `p`-adic depth cost archimedean energy? The product formula `∏_v |x|_v = 1` for a nonzero
algebraic number: making `|V(ζ)|_p` small (deep divisibility) forces `|V(ζ)|_∞` large somewhere. Kronecker
(equality only at roots of unity) and its quantitative form Lehmer's problem measure the strength of this
incompressibility. Bounding accidents through it is **Bilu–Zhang arithmetic equidistribution** — a
distinct toolkit (archimedean potential theory, Mahler measure, effective Bilu à la Petsche) from the
ℓ-adic Katz/Deligne route the program named for reading A. The "surface tension" is real; it is the height
pairing, and the product formula is its incompressibility constraint.

## 4. Unification with Theorem 43 — and where it stops

The floor `E ≥ log p` is Theorem 43's sparsity ceiling in energy units. At the prize rung:
`|N(v)| ≤ a^{u/4} = 126^{64} = 2^{446.55}` (energy budget `446.55` bits); each admissible large prime
`p ≈ 2^{252}` costs `252` bits. One budget pays for at most `⌊446.55/252⌋ = 1` prime — **exactly** the
"each accident vector charges at most one large prime" step of `ORCH_the_first_moment_bypass.md`. The
first-moment bypass *is* an energy-budget count: total energy across all vectors bounds total accident
incidence, and the field range dwarfs it.

**Where it stops.** This lands where Theorem 43 lands (reading B / abundance), and — per
`ORCH_the_reading_determined.md` — that is not the reading the prize intends. Energy minimization gives
the ground state for free (Kronecker: the roots of unity are the antipodal lifts, the structural
solutions). Bounding `ω_m` for a *given* field (reading A) is a **large-deviations** statement for the
log-energy — how many high-energy excited states clear the floor at that specific `p` — and archimedean
discrepancy/energy methods deliver polynomial, not exponential, tail rates. That is the same wall §4(A2)
named, now dressed as a rate-function problem.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

**New [P]/[M]:** the accident-energy floor `E(v) ≥ log p` (analytic, and measured tight at `u=16`, min
`= log 97`); the closed form `I(μ_S)−I(Haar) = Σ|p_k|²/(kN²)` tying equidistribution to the tower's power
sums; the recognition that Theorem 43's first-moment bypass is an energy-budget count.

**Not claimed:** that energy methods move the reading-A bound (they reproduce Thm 43 and inherit its
scope); any effective (polynomial-beating) equidistribution rate; that the last rung is special *beyond*
having the tightest discrepancy (most points ⇒ smallest energy excess ⇒ accident-free bulk largest, but
the tail rate is what matters and is unchanged). Surface tension in the Plateau/minimal-surface sense is
explicitly the wrong model and is not invoked.

**Method note.** A physical instinct ("surface tension minimizes energy") was worth taking seriously: it
named the right *shape* of argument (variational, a configuration relaxing) and, once the energy was
identified as the log-height rather than an area, it recovered a banked theorem exactly and located the
remaining wall as a large-deviations problem. The value was diagnostic, not bit-moving — but the exact
floor `E ≥ log p`, and the reading of Thm 43 as an energy budget, are clean structural facts worth
banking.
