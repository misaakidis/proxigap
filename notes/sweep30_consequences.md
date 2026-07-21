# Consequences of lit sweep #30 (external Targets A–E)

*2026-07-21. What the external sweep changes. Three items: the state of the art on Target B is
further along than we knew (and still blocks us); reading **B against A** exposes a duality
neither target states alone; and Target C's answer is encouraging rather than threatening, once
read correctly. Targets A, D, E confirmed genuinely empty — our dependence on missing results is
accurate, not an oversight.*

---

## 1. Target B: the state of the art is KSV, not MV — and it still blocks us

**New to the corpus.** Konyagin–Shparlinski–Vyugin, *Polynomial Equations in Subgroups and
Applications* (Analysis at Large, Springer 2022; arXiv:2005.05315), **Theorem 1.2** already
**drops the `P(0,0)=0` hypothesis** that `PROOF_STRATEGY.md` §3 step 1 proposed removing. It
replaces it with:

> the **lowest-degree homogeneous part** `P^♯` (degree `min{i+j : a_{ij} ≠ 0}`) must consist of
> **at least two monomials**.

Bound still `≪ t^{2/3}`.

**It does not cover our conic.** For `b² + bc + c² + b + c + 1`, the lowest degree is `0` and
`P^♯ ≡ 1` — a *single* monomial. The hypothesis fails. **[VERIFIED, from the hypothesis
statement.]**

> ⚠ **Do not cite KSV Thm 1.2 as removing the constant-term barrier.** It removes a *different*
> hypothesis and leaves ours in place.

**Revision to `PROOF_STRATEGY.md` §3 step 1.** The proposed increment ("extend MV to non-zero
constant term") is *not* the low-hanging fruit it looked like: the natural generalisation has
already been done by the field's own experts, and it stops exactly where we need it to continue.
The remaining ask is sharper and harder than stated — remove the `P^♯ ≥ 2 monomials` condition,
not the `P(0,0)=0` one. No published remark explaining why the constant-term case resists was
located, but the hypothesis lists make the gap explicit.

## 2. The A/B duality — the obstruction is one thing wearing two hats

Reading Targets A and B together gives something neither states.

Our sporadic conditions `p_1 = ⋯ = p_w = 0` on `m` elements of `μ_n` are **homogeneous** (each
`p_j` is homogeneous of degree `j`). The constant term in our model conic appears *only* because
we dehomogenised — normalising `a_1 = 1` to quotient by the `μ_n` scaling action
(`sporadic_variety_m5_m6.md` §1.2: the `+1` is exactly that normalisation).

So there are two presentations of the same object:

| presentation | dimension | obstruction |
|---|---|---|
| **homogeneous** (no normalisation), `m` variables, `w` equations | `m − w` in `𝔸^m`; at `m=4, w=2` this is **dim 2** | **Target A** — no subgroup-grid count exists for `dim ≥ 2` |
| **dehomogenised** (`a_1 = 1`), quotient by scaling | `m − w − 1`; at `m=4, w=2` this is **dim 1**, the conic | **Target B** — `P^♯` is the constant `1`, so MV/KSV do not apply |

> **[DERIV] The `μ_n`-scaling symmetry is precisely what converts the dimension obstruction into
> the constant-term obstruction.** One cannot escape by choosing coordinates: dehomogenising buys
> the drop to a curve (where Stepanov-type counts exist) at the exact cost of a non-zero constant
> term (which those counts exclude).

A sharp instance: **even `m = 4`, attacked homogeneously, needs the missing `dim 2` count.** Our
`m=4` closure works *only* through the dehomogenised curve route — and pays the constant term for
it, which is why the `n^{2/3}` improvement is unavailable and we are stuck at Weil's `n^{3/4}`
(crossover) / `n²` (uniform).

This unifies what looked like two independent external asks into one obstruction, and it explains
why both are open: they are the same wall seen from either side of the scaling quotient.

## 3. Target C: read correctly, the answer is *encouraging*

GUV **Theorem 6.9** shows their *natural* RS condenser is **inherently lossy** — when `p | (q−1)`,
the `p`-th powers of low-degree polynomials form a high-min-entropy source whose output support
is confined to a set of size `w^m`, `w = (q−1)/p + 1`.

**Two readings, and only one is right.**

> ⚠ **Do not cite GUV Thm 6.9 as evidence that `Λ_max` must be large.** It is a defect of *one
> construction*, not a lower bound on RS list sizes. PV codes are themselves RS variants and *do*
> yield lossless condensers.

What is genuinely informative:

- **The mechanism is structurally our condensate.** A subgroup of `𝔽_q^×` (there: index-`p`
  powers; here: `μ_{d₀}`-cosets) creates a large fibre and caps output entropy. Same shape.
- **But the magnitudes differ enormously, in our favour.** GUV's defect costs a *constant
  fraction* `α` of min-entropy. Our condensate costs `B·H(μ) = H(μ)/(2γ)` bits — **`O(1)` at
  constant `γ`**, a vanishing fraction of the `≈ n·H(μ)` input. So our object is *far* better
  behaved than the construction Thm 6.9 rules out. `[DERIV; the two constructions differ —
  successive evaluations vs power sums — so this is a comparison of mechanisms, not of theorems.]`
- **Capalbo–Reingold–Vadhan–Wigderson (STOC 2002) circumvent the spectral `d/2` barrier
  non-spectrally.** So Kahale's ceiling forbids *spectral proofs* of lossless expansion, not
  lossless expansion itself. This is exactly our situation: our ℓ²/operator exclusion says
  spectral methods cannot prove `Λ_max = O(1)`, and CRVW is a precedent that the underlying
  statement can still be true and provable by other (explicit, algebraic) means.

**Net on C:** no impossibility for RS exists. Status remains "not known how", not "provably
impossible" — and the one nearby impossibility (Thm 6.9) has a mechanism we already understand and
a magnitude we are far below.

## 4. Targets A, D, E — confirmed empty, which is itself useful

- **A** — `#(V ∩ H^r)` for `dim V ≥ 2`, uniform in coefficients: **[NOT FOUND]**. The adjacent
  results each miss for a stated reason (Bombieri–Masser–Zannier/Maurin: char 0, heights not
  counts; Scanlon: Zariski closure not counts; Chang–Kerr–Shparlinski–Zannier: *complementary* —
  it says points of `V` avoid small-order subgroups; KSV: still bivariate on `G²`). **Our
  dependence on a missing higher-dimensional bound is accurate, not an oversight.**
- **D** — `B_h[g]` of the moment curve on `μ_n` at `w = Θ(n)`: **[NOT FOUND]**. Also useful: the
  Sidon `m`-subset bound our own agent derived is **folklore/elementary**, with no canonical
  citation — so we should present it as an elementary lemma with proof, not attribute it.
- **E** — split-BCH coset weights at intermediate weight: **[NOT FOUND]**. The
  Charpin–Helleseth–Zinoviev line is binary, primitive, fixed small `t`, and focused near the
  covering radius — wrong on all three axes.

## 5. Actions taken

1. `PROOF_STRATEGY.md` §3 step 1 downgraded: the MV extension is **not** achievable low-hanging
   fruit; KSV already did the natural generalisation and it still excludes us. The real ask is
   removing `P^♯ ≥ 2 monomials`.
2. The A/B duality (§2) recorded as a new structural finding.
3. Two "do not cite" warnings recorded (GUV 6.9; KSV 1.2) — both are misuse traps of exactly the
   kind that has cost this corpus retractions.
4. Sidon `m`-subset bound reclassified as elementary/folklore — present with proof, do not cite.
