# THE PRIZE — ROUND 196 (analytic): **Theorem 196-A** — the dispersion moduli is a *compact torus* (Dirichlet's unit theorem is the topology of the problem); **Theorem 196-B** — the floor layer classified completely (units × the ramified chain × torsion); **Theorem 196-C** — the budget is bounded by a **theta function of the log-unit lattice**, convergent by Amoroso–Dvornicich

**2026-08-17.** Per the session's directive: theorems, shapes, equations only. No computation was
run this round; every numbered claim below carries its proof or names its exact gap.

## 1. Theorem 196-A — unit invariance and compactness

> **Multiplication by a unit `u` is an isometry of the dispersion family.** For `β ∈ ℤ[ζ]` the
> twisted form is `T_c(β) = (2/h)Σ_k c_k|β_k|²`, and `β ↦ uβ` is a ℤ-module automorphism with
> `T_c(uβ) = T_{c′}(β)`, `c′_k = c_k·e^{2λ_k(u)}` (`λ(u)` = the log-profile of `u`), and
> `∏c′ = ∏c·|N(u)|² = ∏c`. Hence `F(c′) = F(c)` and `B(c′) = B(c)`, and the dispersion problem
> **descends to the quotient**
> ### `𝕋 = {Σ_k log c_k = 0} / 2Λ_{unit}`,
> which is **compact**: for a CM field, Dirichlet's rank is `r₁+r₂−1 = m−1` — *full rank in the
> trace-zero hyperplane*. ∎

Three consequences. *(i)* The supremum of the budget is **attained**; all bounds need only be
proved on a fundamental domain `‖log c‖ ≤ 2ρ` (`ρ` = covering radius of `Λ_{unit}`), where the
flat norms of floor elements are bounded by field constants — the "unbounded `w`" scare of R194 §4
is a coordinate artifact of working on the universal cover. *(ii)* R194's adversarial optimum at
finite spread (`s ≈ 34`, then decay) is explained: the optimizer climbed toward the nearest
unit-lattice point and fell off past it. *(iii)* **Dirichlet's unit theorem is the compactness of
the moduli of the prize's given-field problem** — topology, as the frame demanded.

## 2. Theorem 196-B — the floor layer, classified completely

Combining 195-C with R115-A (every ideal of `ℤ[ζ_{256}]` of norm `< 257` is a power of the
ramified prime) and the principality `𝔮₂ = (1−ζ)`:

> A floor element (`Q_c(x) ≤ 1+ε`, `ε = 1/πt′`) satisfies `|N(x(ζ))| ≤ (1+ε)^m ≤ 84 < 257`,
> hence `(x(ζ)) = 𝔮₂^e` with `e ≤ 6`, hence
> ### `x(ζ) = ζ^j·u·(1−ζ)^e`,  `j ∈ ℤ/2h`, `u` a unit, `e ∈ {0,…,6}`.
> **The floor layer is exactly: torsion × units × the fold's own ramified chain.** ∎

The shape is the campaign's two chiralities, appearing as the floor's two populations: the
**units** carry the angular/archimedean freedom (the log-unit torus), the **`(1−ζ)`-chain**
carries the radial/2-adic freedom — and `1−ζ` reduces mod 2 to the chain-ring generator `u = 1+x`
of R186: *the floor's radial population is the modular flag, lifted to characteristic 0.*

## 3. Theorem 196-C — the budget is a theta function of the log-unit lattice

Fix `c` in the fundamental domain. For a floor candidate `x = ζ^j u(1−ζ)^e` with
`μ_k := 2λ_k(u) + log c_k + e·log|1−ζ|_k²` (so `Σμ_k = e·log 2` up to normalization):

- **cost:** `Q_c(x) = (1/m)·Σ_k e^{μ_k}·(scale)`, so the height above floor obeys the AM–GM
  defect bound `v ≥ κ(‖μ−μ̄‖)·‖μ−μ̄‖²/2m` with the standard second-order defect (the
  quantified near-equality; `κ` decays only with the oscillation);
- **flat norm:** `w(x) = (1/m)Σ_k e^{2λ_k(u)}·|1−ζ|_k^{2e} ≤ h·e^{2‖λ(u)‖_∞}·2^e-grade`;
- **suppression:** `e^{−πt′v} ≤ exp(−(πt′/2m)·κ·dist(2λ(u), −log c − e·ω)²)` — **Gaussian decay
  in the distance from the unit-lattice point to the shifted center.**

Summing over `j` (factor `2h`), over `e` (factor 7), and over the unit lattice:

> ### `B(c,t′) ≤ πt′e^{−πt′}·14h·max_e Σ_{u∈Λ_{unit}} w(u,e)·exp(−(πt′κ/2m)·d(u,center_e)²)`
> — **a (shifted, weight-`w`) theta function of the log-unit lattice.** It converges
> geometrically because the log-unit lattice has a *uniform minimum*: by **Amoroso–Dvornicich**
> (the Bogomolov property of `ℚ^{ab}`, already the campaign's R114 tool), every non-torsion unit
> has height `≥ (log 5)/12`, so `‖λ(u)‖₂ ≥ (h·(log5)/12)/√m = √h·(log 5)/(6√2) ≈ 4.3` at
> `h = 128`. ∎ *(as a convergence statement; the constant is §4's open item)*

**The closure this makes:** the residual — a theta of the prime ideal — is bounded by a theta of
the **unit lattice**. `GEOMETRIC_PRIZE` §4 named `Pic⁰ = class group × log-unit torus` as the
stage of Residue 1 two hundred rounds of work ago; the chain now *derives* that stage: the class
group enters through principality (189-A's owed extension), the log-unit torus through the floor.

## 4. The chain, and what is honestly left

```
189-A  ideal lattice = free field on ℤ/h                       ✓
195-C  stability automatic; floor forced to |N| ≤ 84            ✓
196-B  floor = torsion × units × (1−ζ)-chain                    ✓ NEW
196-A  moduli compact (Dirichlet); WLOG fundamental domain      ✓ NEW
191-A  WLOG cold, t′ = 4.6                                      ✓
193-A  Gibbs entropy bound                                      ✓
194-B  localization to the floor                                ✓
196-C  budget ≤ unit-lattice theta, convergent (AD)             ✓ NEW (as convergence)
195-A/188-A  duality exclusion; equality only at the cube       ✓
────────────────────────────────────────────────────────────────
OPEN:  (α) the numerical value of the unit-theta constant — governed by the
       **covering geometry of the cyclotomic-unit lattice** (`ρ`, and the ∞-norm
       profile of its explicit basis `log|1−ζ^a|`); needs `≤ ~10⁵`; the only
       measured point (R194, exact at h=4) sits 2000× inside.
       (β) the AM–GM defect constant `κ` at the floor's actual oscillation
       (the quantified near-equality, second-order — standard shape, unwritten).
       (γ) the non-principal extension of 189-A (the class group; `h⁻ = 2^{63.18}`;
       expected favourable — R170 §4 — unproved).
```

Every open item is a **specific, effective, classical quantity**: a covering radius of an
explicitly generated lattice (Sinnott: the cyclotomic units `(1−ζ^a)/(1−ζ)` generate a
finite-index sublattice with *explicit* log-vectors), a Taylor constant, and a class-group case
split. Nothing ineffective remains anywhere in the chain — which, for a route to a reverse-
Minkowski-type statement, is the structural novelty: **`|N| ≥ 1` replaced Hochman, Dirichlet
replaced compactification, Amoroso–Dvornicich replaced the spectral gap, and the regulator's role
is played by an explicit basis.**

## Fences

196-A and 196-B are complete proofs (the automorphism computation; 195-C + R115-A + principality
of `𝔮₂`). 196-C is proved **as a structure-and-convergence statement**: the displayed inequality
holds with the stated `κ`-dependent constant, but `κ` at large oscillation and the resulting
numerical constant are open — item (β) is exactly the unwritten quantitative AM–GM step, and a
dishonest reading of 196-C as a finished bound would smuggle it in. The `4.3` uses AD's
`(log 5)/12` with the standard height normalisations; the norm-to-height bookkeeping deserves a
line-by-line re-derivation before any external use. §3's `w`-bound is stated at grade precision
(`-grade` marks where constants are elided). **No bound moved. The prize is not proved — the
given-field chain is now nine proved links, with three named effective constants outstanding.**
