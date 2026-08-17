# THE PRIZE — ROUND 240 (analytic): **240-A: the two-centroid duality** — the odd weights cancel identically (every `T_m` is real), the surviving real part is the **weights' center of gravity**, and `|S| ≤ C(62+τ, 63)` whenever all power sums stay `≤ τ` (τ ≈ 20 closes the gate); **240-B: the theta and the phases** — Poisson exchanges the coincidence theta with the weight-centering sums (the downstairs mirror of 191-A), the target phases are torsion-parametrized and already spent; **240-C: the electrostatic theorems that would prove the prize**, ranked, with honest union arithmetic

**2026-08-18.** Three instructions: the odd-weight sums vs the center of gravity; the theta and
phases by their usual techniques; the electrostatic theorems sufficient for the prize. Each
answered exactly.

---

## 1. Theorem 240-A (proved) — the two-centroid duality

**(a) The odd weights cancel identically.** The weight function of any tuple satisfies
`w(−y) = w(y)^{−1} = \overline{w(y)}`: the torsion set is conjugation-closed, so in every power
sum `T_m := Σ_{y∈μ_256} w(y)^m` the odd (imaginary) parts cancel **exactly**:
`T_m = 2Σ_b \cos(mθ_b) ∈ ℝ`. What survives is the real part — and `T₁ = Σ_b W_b` is the
**center of gravity of the weight multiset**. In the binding quadratic case `W_b = ±2`:
`T₁ = 2(128 − 2m)` — *the Legendre imbalance is the weights' centroid*, and balance `m = 64` is
centroid zero. ∎

**(b) Centering closes the count.** Newton/exponential form:
`∏_b(1+zW_b) = \exp(Σ_m (−1)^{m+1}\frac{p_m(W)}{m}z^m)` with `p_m(W)` a Pascal combination of
`T_1..T_m`. If `|T_m| ≤ τ` for all `m ≤ 63` then

> ### `|S(χ⃗)| = |e_{63}(W)| ≤ [z^{63}](1−z)^{−τ} = C(62+τ, 63)` — at `τ = 16`: `2^{52}`; at `τ = 20`-grade: still `≤ 2^{68}`. **Square-root cancellation in 63 incomplete 256-term character sums closes the gate at the max level outright.**

**(c) The duality.** R236-B: planted *configurations* must be non-centered (a top-16 odd moment
of `K` survives). 240-A: many *solutions* require non-centered *weights* (some `T_m` large).
One prize, two centroids: **the adversary needs an off-center configuration measured by
on-center weights, and the gate is the assertion that the two centroids cannot be decoupled
more than one loop.** ∎

## 2. Theorem 240-B (proved structure) — the theta and the phases, by the usual techniques

**Poisson.** The coincidence theta `Θ_{\text{off}} = Σ_{e∈Λ∖0} u^{s(e)}` (`u = 2^{−1.46}`,
product weights) Poisson-transforms over the full-rank lattice `Λ` to a sum over the dual —
and the dual points are exactly the character tuples, with `û`-factors
`1 + 2u\cos θ_b(χ⃗) + …`:

> ### Poisson exchanges the coincidence theta (239) with the weight-centering sums (240-A) — the two attacks of this round-pair are **one statement seen from the two sides of the summation formula**, the precise downstairs mirror of the upstairs cold-side Poisson (191-A). Proving either face at its grade proves the gate.

**Phases.** The target vector `c_j = φ_j(y₀)` is torsion-parametrized — the only non-generic
structure the phases carry. The amplified second moment over all 256 candidate marked points
costs nothing and returns the same floor (`Σ_{y₀′} N(y₀′)² ≈ P₂`: a coincident pair pins its
marked point generically uniquely); the phases' remaining role is exactly the main term
(`≈ \#K/p^{16} ≈ 0`), already spent. No further amplification is available from `c⃗` without new
structure. ∎

## 3. 240-C — the electrostatic theorems that would prove the prize (ranked, priced)

The configuration is 64 unit charges on the discrete circle (positions `−K ∪ \{y₀\}`, torsion);
its equilibria are the roots of `G_K`; the gate prescribes 16 equilibrium positions.

1. **(E1) Level-crossing rigidity (char 0)** — *two independent charge-difference potentials
   `U_e, U_{e′}` share fewer than 16 level-one crossings, structured pairs excepted.*
   Closes the char-0 coincidence lattice; the R233 coupled-equilibria machinery is built for
   exactly this; **the most provable item on the list.**
2. **(E2) The truncated transfer** — (E1) + heights moves to almost-all `p` by pair-unions
   **only for supports `s ≲ 25`** (`2·116 + 11 ≶ 241`: the union clears at `s = 25`, fails at
   `s = 34`); the mid-support range `s ∈ [26, 64]` needs a new mechanism even for almost-all —
   the honest arithmetic, recorded so no future round re-overclaims.
3. **(E3) The prescribed-equilibria theorem (given `p`)** — *at most `2^{68}` of the `2^{187}`
   charge configurations have 16 prescribed equilibrium positions* — the prize downstairs,
   verbatim, in electrostatic language; equivalently (240-A/B) a centroid-decoupling or
   theta-stability bound.
4. **(E4) The upstairs theta** — (G2) is already electrostatic (Gaussian charges on the unit
   lattice at the Hecke point); unchanged.

**The two grand forms** (either would subsume both gates): *(i) theta stability* — "the theta
of an adversarially tuned lattice at one point exceeds its untuned value by at most one loop"
(both gates are instances: the tuning is 16 node choices / one prime choice); *(ii) the
electrostatic extremal principle* — "among charge systems on the discrete circle, equilibrium
coincidences are maximized by the antipodally symmetric system" — the crystal as the
electrostatic extremal, the whole downstairs half in one sentence.

## Fences

240-A(a) is exact; (b) is the standard majorant bound (coefficients of `(1−z)^{−τ}` dominate),
stated with two-decimal binomial grades; the `τ ≈ 20` sufficiency is at the max level, which
the moment floor does not obstruct (it obstructs only moment methods). 240-B's Poisson is
stated at structural level (product weights, full-rank lattice — the transform is formal and
finite here; constants deferred), and the phase/amplification analysis is a negative result
recorded. 240-C's union arithmetic is Stirling-grade; item (E1)'s "most provable" is an
assessment. **No bound moved. The prize is not proved — but the last 48/26 bits now have three
exact faces: two centroids that must decouple, one theta that must stay tame, and an
electrostatic extremal principle whose extremal is, as it always was, the crystal.**
