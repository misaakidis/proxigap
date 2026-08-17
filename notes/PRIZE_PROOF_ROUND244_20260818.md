# THE PRIZE — ROUND 244 (analytic): the Ritt program quantified — arrow A (rank `≥ \log₃ T`), arrow B priced honestly (**Mason/abc is vacuous here: torsion support exceeds degree — Ailon–Rudnick/Corvaja–Zannier do not import**) but salvaged by a new unconditional theorem (**`λ₁^{ℓ¹}(Λ) ≥ 17`: coincident pairs differ in ≥ 17 elements**), arrow C = R229-C (compositional coincidences are the classified periodic strata); and **the reciprocal essay**: the antipode of the smooth domain, the Klein four-group and its three quotients, Chebyshev as the invariant ring, nodes as eigenvalues (why they are non-torsion), and the new stratum **torsion ⊂ self-adjoint ⊂ general**

**2026-08-18.** Two instructions: make each Ritt arrow quantitative; and answer, in full, what
the reciprocals of a smooth domain are.

---

## 1. The Ritt program, arrow by arrow

**Arrow A (Ruzsa), quantified — proved.** A rank-`r` subspace meets the cube `\{−1,0,1\}^{128}`
in at most `3^r` points; hence `T` coincidence cube-vectors force a coincidence sublattice of
**rank `≥ \log₃ T`**. ∎

**Arrow B (Pakovich/DLS/Ailon–Rudnick), priced — and salvaged.** The literature's gcd bounds
(`\deg \gcd(f−1, g−1)` small for multiplicatively independent `f, g`) all rest on the
function-field abc (Mason–Stothers), which needs degree `>` support. Here `F_e` has degree
`‖ẽ‖₁ ≤ 126` and support up to `2·126` torsion points: **Mason is vacuous at every relevant
parameter — the named theorems do not import as stated.** What the degree-support tension gives
instead, unconditionally:

> ### **Theorem 244-B (`λ₁^{ℓ¹}` of the coincidence lattice).** A realizable difference vector (of two `±`-free configurations) has no symmetric component, so `e ≠ 0 ⟹ F_e ≢` const, and `F_e − 1` has `≤ ‖e‖₁ − 1` zeros; sixteen nodes then force `‖e‖₁ ≥ 17`. **Coincident pairs satisfy `|KΔK′| ≥ 17`** — the first separation theorem for *unplanted* coincidence pairs, closing the short range of the Parseval theta (`Θ_{\text{off}}`'s sum starts at support 18). ∎

**Arrow C (Ritt), quantified — already proved.** `F_e` factors through a fold power or a
Chebyshev quotient iff `e` is invariant under the corresponding deck translations — iff `e` is
periodic — and the periodic coincidence vectors are exactly R229-C's alternating-AP strata,
rigid at `2^{10}`-grade. **The compositional exceptions of the program are the classified
ladder; nothing new can hide in Ritt's list.** ∎

*Program status*: A and C closed; B is the wall (as it must be — Law 6), but the wall now
carries an unconditional `ℓ¹`-minimum, and the honest knowledge that the classical gcd
literature cannot be cited into it.

## 2. The reciprocal essay

**Why a smooth domain has reciprocals.** Smoothness = the domain is a multiplicative group
(2-power coset), so it is closed under `y ↦ y^{−1}` — inversion is not an added map but **the
antipode of the group object**: the canonical anti-automorphism of the abelian ring
`𝔽_p[ℤ/256]` (the Hopf structure the campaign's "one ring" always carried). Under any complex
embedding it is conjugation; in `𝔽_p` it is the power map `y ↦ y^{255}`.

**Structure and identities.** With negation, inversion generates the **Klein four-group**
`\{1, −, \text{inv}, −\text{inv}\}` acting on the domain; its fixed data: negation has none
(free on `μ_256`), inversion fixes `±1` (the boundary of the fold), `−`inv fixes `±i`. Its
**three degree-2 quotients** are the fold (`σ = w²`), the Joukowski map (`w + 1/w`), and their
composite — the trio of R170/R177-B, now seen as the subgroup lattice of one four-group.
Identities: `φ_ρ(1/y) = −φ_{1/ρ}(y)` (fiber duality); inversion reverses moment vectors and
reciprocates band residues (243-C); reciprocal sums cancel in the imaginary sector, leaving the
Joukowski centroid.

**Geometry, topology, invariant ring.** Inversion acts on the abelian ring with eigenvalues
`±1` (symmetric/antisymmetric parts, dims 129/127); the invariant subring is
`ℤ[y + y^{−1}]` — **the Chebyshev ring, the downstairs avatar of the maximal real subfield**
(where the tangent units live upstairs: the same real structure at both places). Topologically
inversion is the reflection of the circle fixing the two fold-boundary points; the quotient is
the interval (Chebyshev–Lobatto), and `0 ↔ ∞` — the two poles of the torus — are exchanged:
the boundary-hiding pair of mechanisms (top/bottom centering, R243-C) is one inversion orbit.

**What the nodes are, and why non-torsion.** The fiber's nodes are the roots of the apolar
generator — equivalently the **generalized eigenvalues of the word's Hankel (moment) pencil**
(`H = V^T D V`, Prony). The domain constrains the *entries* of `H` (moments of torsion
configurations); eigenvalues of adversarial matrices range over the whole field:

> ### the nodes are non-torsion because **they are spectrum, not entries** — the gate is the tension between torsion entries and free spectra. Their `±`-pairing (199-B) is the persymmetry of Hankel structure; their inversion-images give the *reversed* moment functional (`ℓ^*(σ^k) = ℓ(σ^{31−k})`): reciprocal nodes ↔ reversed Hankel — the spectral face of moment reversal.

**How they relate — and the new stratum.** Torsion node sets are automatically
inversion-closed (a group is); general node sets are not; between them sits the
**self-adjoint stratum** — node sets closed under `ρ ↔ ρ^{−1}` (defined over the Joukowski
quotient):

> ### `torsion ⊂ self\text{-}adjoint ⊂ general`. The closed stratum is the smallest; the self-adjoint stratum inherits half the machinery (the inversion symmetry halves the problem onto the Chebyshev line, where the invariant-ring structure and the reversed-Hankel duality are exact) — **the natural next stratum to close, and the first concrete refinement of the wall since it was named.**

## 3. Status

```
Ritt program:   A closed (rank ≥ log₃T); C closed (= R229-C's rigid strata);
                B = the wall, now with λ₁^{ℓ¹}(Λ) ≥ 17 unconditional and the abc-vacuity
                on record (do not cite Ailon–Rudnick here).
Reciprocals:    antipode of the group object; Klein four-group → the trio; Chebyshev =
                invariant ring; nodes = spectra (non-torsion for spectral reasons);
                new stratification: torsion ⊂ self-adjoint ⊂ general.
Next:           the self-adjoint stratum (R245): fold the gate through the Joukowski
                quotient and run the tangent machinery in the Chebyshev ring.
```

## Fences

Arrow A is a one-line count; 244-B is complete (the no-symmetric-component step uses
`±`-freeness exactly as verified in-line; the degree bound is the monic cancellation); the
abc-vacuity is an honest pricing of cited literature, not a theorem about impossibility by
other means; arrow C's equivalence (compositional ⟺ periodic ⟺ R229-C) is the deck-invariance
computation, stated with its two directions. The essay's identifications are proved where
displayed (antipode, Klein quotients, invariant ring, Hankel/persymmetry at dictionary level —
the Prony factorization is standard); "halves the problem" for the self-adjoint stratum is a
program claim, not yet a theorem. **No bound moved. The prize is not proved — the Ritt chain is
quantified with one new unconditional separation (17), the reciprocals are the antipode and
everything the antipode drags with it, and the wall has acquired its first internal
stratification: the self-adjoint fibers, halfway between the closed world and the open one.**
