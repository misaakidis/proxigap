# THE PRIZE — ROUND 243 (analytic): **243-A: orbit rarity** (the 128-orbit refinement is exactly `0` — one rotation orbit overwhelms the degree bound — and the usable remnant is: *every nonzero coincidence vector lives in at most 7 of the 128 conjugate fibers*); **243-C: reciprocal sums cancel exactly in the imaginary sector**, and the reciprocal centroid completes R199-B's mechanism dictionary (top-centering → ∞, reciprocal-centering → 0, pairing → the crystal: the three factors are the three symmetry-degenerations); **243-D: the literature of non-ideal gaps** — Ritt/Pakovich shared-preimage rigidity is the exact species of (E1), and **Ritt's trio is the campaign's trio**

**2026-08-18.** Four instructions: the averaging lever, the symmetries, reciprocal sums vs the
center of gravity, and literature techniques for non-ideal gaps. All four answered; the last
one hands R244 a named classical machine.

---

## 1. Theorem 243-A (proved) — orbit rarity, and total non-ideality

Let `Λ_t := Λ(ζ^{2t}ρ⃗)`, `t ∈ ℤ/128`, be the rotation-conjugate coincidence lattices
(nodes in 16 distinct rotation orbits; orbit-sharing nodes are a lower stratum, flagged).

- **The common refinement is trivial**: `e ∈ ⋂_t Λ_t` forces `F_e = 1` at `128·16` distinct
  points, but `F_e − 1` has `≤ 126` zeros (231-A): `⋂ Λ_t = 0`. One full orbit already
  overwhelms the degree — the ideal-ization of the lattice kills everything, which is the
  torsion-stratum theorem re-proved in one line.
- **The rarity remnant**: for `e ≠ 0`, each valid translate consumes 16 distinct zeros of
  `F_e − 1`, so
> ### `\#\{t : e ∈ Λ_t\} ≤ ⌊126/16⌋ = 7` — **every nonzero coincidence vector is present in at most 7 of the 128 conjugate fibers.** Coincidences cannot be rotation-persistent; the adversary's tuning is orbit-local (fraction `≤ 2^{−4.2}`). ∎
- **The ideal sandwich is total**: `0 = ⋂Λ_t ⊆ Λ(ρ⃗) ⊆ Σ_t Λ_t ≈` everything — the
  non-ideality admits no useful closure from either side; the rarity bound is the entire
  usable content of the averaging lever, recorded so it is not re-sought.

## 2. 243-B — the symmetry inventory (equivariance laws)

The gate's symmetry group: **rotation** (`K ↦ ζ²K`, `(ρ⃗, y₀) ↦ (ζ²ρ⃗, ζ²y₀)`; `φ` strictly
invariant — counts equal along orbits), **inversion** (`K ↦ K^{−1}`, `(ρ⃗, y₀) ↦ (ρ⃗^{−1},
y₀^{−1})`; `φ_ρ(1/y) = −φ_{1/ρ}(y)`, signs closing over odd products), together generating a
dihedral action on fiber space; plus the **power correspondences** `y ↦ y^u` acting as
Hecke-type correspondences (not bijections) between fiber families. Every structure theorem
need only be proved per dihedral-orbit representative; no bits, but a systematic halving of
case analyses — and inversion-fixed ("self-adjoint") fibers form the distinguished stratum
where reciprocal cancellations (§3) are exact constraints.

## 3. Theorem 243-C (proved) — reciprocal sums, the center of gravity, and the completed dictionary

**(a) Cancellation.** On the torsion set, `1/y = ȳ`: reciprocal sums are conjugate sums, so
`Σ_K (y + 1/y) = 2\,\mathrm{Re}\,p₁(K)` — **the imaginary parts cancel identically**, and the
surviving real part is the centroid of the Joukowski projection (the Chebyshev-interval
configuration `2\cos`). Negation kills the odd sector (240-A); inversion kills the imaginary
sector: the two involutions' two cancellation laws pin everything into the sign-decorated
Chebyshev quotient — R170's picture, derived from symmetry alone.

**(b) Moment reversal.** Inversion acts on the odd-moment vector by conjugated *reversal*
(`e_{2m+1} ↦ ē_{64}·ē_{63−2m}`), on the band residue by polynomial reciprocation, on fibers by
node inversion — planting at `σ⃗` for `K` ⟺ planting at `σ⃗^{−1}` for `K^{−1}`.

**(c) The completed mechanism dictionary.** `e_{63} = e_{64}·Σ_r 1/r`: the *bottom* odd moment
is the **reciprocal centroid**. So the centering cascade (R236-B) has a reciprocal twin —
bottom-centering makes `σ | G`: slots escape to `σ = 0` — and R199-B's three-factor
classification `(ρ − y₀)·ρ·H(ρ²)` is now fully centroid-read:

> ### marked point ↔ the anti-member; pole (`ρ = 0`) ↔ **reciprocal centering**; `±`-pairs ↔ **negation centering**. The three excess mechanisms are the three symmetry-degenerations of the center of gravity — top (∞), bottom (0), and odd (the crystal). ∎

## 4. 243-D — non-ideal gaps in the literature: the techniques, matched

| technique | source | match to this problem |
|---|---|---|
| **shared-preimage rigidity** | Pakovich (polynomials sharing preimages of compact sets); Nevanlinna unicity analogs | **(E1) verbatim**: two rational functions (`F_e, F_{e′}`) sharing 16 level-1 points must be compositionally related |
| **Ritt decomposition** | Ritt 1922 | the possible common compositional factors are classified: **power maps, Chebyshev, exceptional — exactly the campaign's fold/Joukowski trio (R170, R177-B's `1+n` crystals)**: the structured exceptions of (E1) *are* Ritt's list |
| `f(x) = g(y)` reducibility | Davenport–Lewis–Schinzel; Bilu–Tichy | the cross-gcd/shared-root conditions are `f − g`-factorization questions; the DLS machinery decides when deep common factors can exist |
| unlikely intersections | Bombieri–Masser–Zannier | multiplicative conditions meeting in excess dimension on `𝔾_m`-curves: the frame for coincidence-vector *pairs* |
| approximate subgroups / Ruzsa calculus | Freiman, Sanders, BGT | many cube vectors in `Λ` ⟹ additive structure ⟹ a rank-`r` small-support sublattice ⟹ the Ritt/Pakovich hypothesis is triggered |

> ### The import, assembled: **many coincidences ⟹ (Ruzsa) a small-support sublattice ⟹ (Pakovich/DLS) shared compositional structure ⟹ (Ritt) fold/Chebyshev powers ⟹ the known crystal ladder.** Every arrow has a named classical home; making each quantitative is R244's program — the first time the non-torsion wall has a literature-backed chain pointed at it.

## Fences

243-A is complete (degree count; distinctness needs the 16 nodes in distinct rotation orbits —
the shared-orbit stratum is lower-dimensional and recursible, flagged). 243-B's equivariance
identities are verified in-line; the Hecke correspondences are named, not developed. 243-C is
elementary and complete; (c) re-reads a proved classification, adding no new claim beyond the
identifications. 243-D is a literature map at statement level — no theorem is imported *as
proved for this setting*; each requires adaptation (finite field vs `ℂ`, level sets vs
preimages of points, quantitative vs qualitative), and that adaptation is exactly R244's task.
**No bound moved. The prize is not proved — the averaging lever yields exactly one theorem
(7 of 128), the reciprocal sums cancel where symmetry says they must, the three mechanisms are
three centroids, and the wall now faces a chain of named classical theorems ending, as
everything here ends, at the fold.**
