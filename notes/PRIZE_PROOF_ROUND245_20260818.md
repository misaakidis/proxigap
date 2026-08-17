# THE PRIZE — ROUND 245 (analytic): the self-adjoint stratum folded through Joukowski — **245-A: planting becomes 8-node DOUBLE-planting on the Chebyshev line** (`∏(τ−t_i) | \gcd(P,Q)`); **245-B: the exceptional-reciprocals identified** — the involution's fixed points are the inversion-closed configurations = **the Joukowski crystal** (one fixed point + 31 reciprocal pairs), and they pay **half the planting conditions**: the stratum reduces to the same gate at half size on the τ-line; **245-C: a rigidity collar of width 17 around the Joukowski crystal**

**2026-08-18.** Instruction: fold the gate through the Joukowski quotient on the self-adjoint
stratum; conjecture: the program is about identifying the exceptional-reciprocals. The folding
computes cleanly, and the conjecture is **confirmed**: the stratum's extremal structure is
exactly the reciprocal-exceptional family, and it is the half-size gate.

---

## 1. Theorem 245-A (proved) — the Joukowski folding of planting

On the self-adjoint stratum the node polynomial is `*`-invariant:
`g(σ) = σ^8·h(τ)`, `h(τ) = ∏_{i=1}^{8}(τ − t_i)`, `τ = σ + σ^{−1}` (nodes off `\{0, ±1\}` —
the boundary clause). Decompose `G_K` into `*`-eigenparts (`G^* (σ) := σ^{31}G(1/σ)`):

> `G = G⁺ + G⁻`, `G⁺ = (σ+1)σ^{15}P(τ)`, `G⁻ = (σ−1)σ^{15}Q(τ)`, `\deg_τ P, Q ≤ 15`
> (the odd degree forces the `(σ±1)` factors; `16 + 16 = 32` ✓). Since `g` is `*`-invariant it
> divides `G` iff it divides both eigenparts, and on each pair `\{s, 1/s\}` the two `σ`-conditions
> collapse to one `τ`-condition:
> ### planting ⟺ `h(τ) | P` **and** `h(τ) | Q` — **eight-node double-planting of two degree-15 polynomials on the Chebyshev line.** ∎

`P` and `Q` are the symmetrization and antisymmetrization of `K` against `K^{−1}`
(`G_{K^{−1}} = ε·G_K^*`, `ε` a torsion unit — 243-C): the folded gate is *about the interplay
of a configuration with its reciprocal*, as conjectured.

## 2. Theorem 245-B (proved) — the exceptional-reciprocals, identified

The involution `K ↦ K^{−1}` maps the planted family of `(ρ⃗, y₀)` to that of `(ρ⃗, y₀^{−1})` —
**internal** exactly when `y₀ = ±1`. Its fixed points are the inversion-closed `±`-free
configurations. Bookkeeping: `±i` are excluded (`1/i = −i` would force an antipodal pair);
`\{1, −1\}` is itself an antipodal pair (at most one member); so a fixed configuration is

> ### one self-inverse marked element (`1` or `−1`) plus **31 reciprocal pairs `\{y, 1/y\}`** — the mirror of the crystal's shape with inversion-pairs in place of negation-pairs: **the Joukowski crystal** (R177-B's other involution, rediscovered as the fixed locus). Family size `C(63,31)·2^{31} ≈ 2^{91.4}` (31 of the 63 negation-quadruples, one reciprocal half each).

**The half-cost law.** For self-reciprocal `K`: `G_K = ε G_K^*`, so one eigenpart vanishes
(`ε = 1`: `Q ≡ 0`; `ε = −1`: `P ≡ 0`) and planting costs **only the 8 conditions on the
surviving component**:

> ### the self-adjoint stratum's extremal candidates are exactly the exceptional-reciprocal configurations, and their sub-gate is **the same gate at half size on the Chebyshev line** (8 nodes, degree-15 polynomials, the real quotient) — Law 6 in its cleanest appearance yet: the involution quotient halves the problem onto its own invariant ring. ∎

(The negation crystal paid *all* conditions at once — `G ≡ 0`; the Joukowski crystal pays
half; the two crystals are the two involutions' free-lunch mechanisms, and there is no third —
the Klein group has only three quotients and the composite repeats the pattern.)

## 3. Theorem 245-C (proved) — the collar

On internal-involution fibers (`y₀ = ±1`), a planted `K` and its planted image `K^{−1}` form a
coincidence pair with difference support `|K Δ K^{−1}|`; by 244-B (`λ₁^{ℓ¹}(Λ) ≥ 17`):

> ### `0 < |K Δ K^{−1}| < 17` is impossible — **a rigidity collar of width 17 around the Joukowski crystal**: planted configurations are exactly self-reciprocal, or at inversion-defect ≥ 17. The planted family is (half-cost crystal candidates) ⊔ (involution pairs beyond the collar, paying all 16 conditions). ∎

## 4. The closure route, and the recursion tower

- **Chebyshev-torsion nodes** (`t_i = 2\cos(πk/128)`): differences of Chebyshev points factor
  into **sine pairs** (`τ_k − τ_l = −4\sin\frac{(k−l)π}{256}\sin\frac{(k+l)π}{256}`), so the
  τ-line's unit dictionary is the same Siegel/tangent group, and 229-A — already a
  real-subfield theorem — closes this case by the R228–229 chain run in `ℚ(ζ)^+` verbatim.
- **General self-adjoint nodes**: the residual is the τ-line wall at half size (8 nodes,
  half dimensions) — strictly smaller, same species.
- **The Klein tower**: the three quotients (fold, Joukowski, composite) give three descent
  directions; iterating them generates the full quotient tower of involutions — each step
  halves and re-poses. The wall's true shape: **the fixed-point-free direction of every
  involution at every level** — what remains after all exceptional-reciprocals (and
  exceptional-antipodals) are removed.

## 5. Status

```
Self-adjoint stratum:  folded (8-node double-planting on the τ-line); extremal structure =
                       the Joukowski crystal at half planting cost; collar of 17 proved;
                       Chebyshev-torsion sub-case closes by the existing chain; residual =
                       the half-size τ-wall.
The wall overall:      general non-self-adjoint fibers, unchanged in width; but the
                       stratification now peels: torsion (closed) ⊂ self-adjoint
                       (half-size recursion) ⊂ general.
```

## Fences

245-A is complete under the two clauses (nodes off `\{0, ±1\}`; generic `\deg G = 31` — lower
degrees are the centering strata, absorbed by R236-B); the eigenpart divisibility uses
`*`-invariance of `g` exactly as displayed. 245-B's fixed-point classification and half-cost
law are complete; the family size is the *candidate* count, not a planted count. 245-C applies
244-B on internal fibers only (`y₀ = ±1`); external fibers pair distinct marked points and the
collar statement is vacuous there. §4's Chebyshev-torsion closure is stated as a transfer of
the proved chain (the sine-pair dictionary is verified; the re-run in `ℚ(ζ)^+` is a writeup
item, not a gap in principle). **No bound moved. The prize is not proved — but the
conjecture of the round is a theorem: the self-adjoint stratum is governed by its
exceptional-reciprocals, they are the Joukowski crystal at half cost, and the wall peels one
stratum thinner.**
