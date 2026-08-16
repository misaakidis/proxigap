# THE PRIZE — ROUND 146: the Rosetta stone — what occupancy, capacity, packing, and the fold ARE, in every language the domain provides

**2026-08-16.** A reasoning round translating the four load-bearing concepts across lattice field
theory, energy, orbits, entropy, symmetry, cohomology, torsion, and abelian structure — with one
measurement (frame tightness of ideal shells) anchoring the packing column. Each translation is
kept only if it says something exact.

## 0. The table

| concept | LFT / energy | orbits / symmetry | entropy | cohomology / torsion | abelian |
|---|---|---|---|---|---|
| **fold** | block-spin RG step; nome law `q_t = 2^{−1/(t−2)}` = coupling flow | quotient by the 2-adic filtration `μ₂ ⊂ μ₄ ⊂ ⋯` | trades 1 bit/site of position for one constraint | **Maschke** (2 invertible mod `p`) ⟹ lossless downstairs; upstairs **only 2 ramifies** ⟹ all rigidity at 2 | inflation from the quotient group |
| **occupancy** | occupation number; crystal = **Bose condensate** in one mid-dim flat | isotypic multiplicity; R125's `1/n` = Burnside free-orbit count | shell entropy vs Boltzmann weight (the REM, R138) | occupancy of **maximal torsion cosets** (Laurent) | class occupancy on `Pic⁰` (Hecke) |
| **capacity** | **criticality**; the band = the critical window; `δ*` = a finite-size crossover; `1/n` rungs = level spacing | — | zero free energy: entropy = distance cost | `h⁰/h¹`-balance (trivial on `ℙ¹`: the excess profile is the "cohomology") | packing→covering transition |
| **packing** | ground state + spectral gap; kissing = **midgap states** | orbit frames; kissing `∈ 512ℤ` (orbits are free) | — | — | spectral measures on the circle (R137) |

## 1. The fold is renormalization, and its exactness is Maschke

The fold `x ↦ x²` is a block-spin RG step: pairs → sites, `(a,b)` = block variables, and the
R139/R140 recursions are exact RG recursions for the counting functions. Three exact statements:

1. **The problem sits at an RG fixed point** — the measured self-similarity (relative radius and
   list size preserved under lifting, R139) *is* fixed-point behaviour, and the nome law is the
   flow of the coupling along the tower.
2. **Downstairs the fold is lossless because 2 is invertible mod `p`**: the involution's Tate
   cohomology on any `𝔽_p[ℤ/2]`-module vanishes (Maschke), so the even/odd splitting is exact —
   this is the abstract reason R139's recursion had no correction terms.
3. **Upstairs, 2 is the unique ramified prime of `ℚ(ζ_{2^k})`**, so the tower's entire
   cohomological content sits at 2 — which is why every rigidity statement the corpus has found
   (Vandermonde norms are 2-powers, R136; the discriminant `2^{896}`; forbidden flatness's 2-adic
   proof, R137) is a statement *at* 2. In one line: **the prize lives in the discrepancy between
   the 2-cohomology of the fold tower in characteristic 0 (nontrivial: certificates, rigidity)
   and its vanishing in characteristic `p` (Maschke: free folding for the adversary).**

## 2. Occupancy is condensation, and the crystal is a condensate

The list is a many-body state; flat occupancy is mode occupation. The crystal is a **Bose–Einstein
condensate**: macroscopic occupation (`2^{124.15}`) of a *single* mid-dimensional flat, forced by
symmetry, with condensate fraction `2^{−2.85}` of the budget `ε*|𝔽|`. In this language:

- the modern capacity proofs (BGM/GZ/AGL genericity) are **no-condensation theorems** for random
  domains;
- the prize asks: *for the smooth domain, is the symmetry-forced condensate the only one, and does
  it stay subcritical at `ε*`?* — with R138's frozen phase the same condensation phenomenon in the
  energy variable (the two halves condense in dual variables);
- the delta-profile phenomenon (R139) is the condensate's sharpness: all occupation at one level.

## 3. Capacity is criticality

`δ_min = 1−ρ` is the critical point; the band `(Johnson, capacity)` is the critical window; the
list-size blowups near capacity ([KKH26]-era) are critical fluctuations; and the prize —
"determine `δ*` at `ε* = 2^{−128}`" — is the location of a **finite-size crossover** inside the
window, with the `1/n`-rung structure as finite-size level spacing. This is why every number in
the problem is knife-edge: the prize deliberately asks a finite-size-scaling question at
criticality. Equivalently (coding language): the band is the **packing-to-covering transition**,
and `δ*` is the multiplicity-`ε*` covering threshold — the deep-hole literature (T2) is the
covering-side extremal theory of the same transition.

## 4. Packing is spectral-measure balancing — measured

R137 §C made each `μ`-orbit a spectral measure on the circle (its modulus profile = its Gram
spectrum). This round measured the frame structure of whole shells of `𝔭` (`h = 8`):

| | single-orbit shells | multi-orbit shells (`p = 1153`, e.g. `m = 10, 20, 21`) |
|---|---|---|
| Welch/frame ratio | 1.37–1.86 (far from tight) | **1.010, 1.011, 1.024** — nearly tight |

> **Single orbits cannot be tight frames — their frame defect *is* the profile variance, which
> forbidden flatness (R137.B) bounds away from zero. Multiple orbits complement each other's
> profiles toward flatness, and measured shells approach tightness as orbit count grows.** So
> "packing" in this problem = *sum rules on spectral measures*: the shell configurations of the
> ideal are nearly-tight fusion frames, and the orbit-LP of R137 §3 would have near-equality
> structure — it is a real object, now with measured evidence, though its development remains
> open.

And the condensed-matter reading of the attack half: the certificate creates a **spectral gap**
`[16, 126]`; the 512 kissing vectors are **symmetry-protected midgap states** (orbits are free:
`ζβ = ±β ⟹ β = 0`, so kissing `∈ 512ℤ`, and units realise exactly one orbit); **RSD = "no
accidental impurity states in the gap"**. The frozen zone is the gap; the arithmetic tools
(certificate/units/Jensen) are the gap's lower edge; the saddle at 92 is mid-gap.

## 5. Torsion: the two halves are the two halves of one rigidity principle

- Attack half's sharpest input: **Bogomolov property for points** (Amoroso–Dvornicich: abelian
  units have height `≥ (log 5)/12`) — torsion points are *metrically isolated* among points.
- Safety half's missing input (R145): **Manin–Mumford/Laurent for varieties** — torsion points
  are *algebraically confined* to boundedly many torsion cosets.

These are the point-case and variety-case of the same principle ("torsion is rigid"), and the
prize needs the variety case made **effective at polynomial constants for interval-spectrum
varieties** — a precise, unproven, well-formed target that subsumes the all-words residue. The
abelian column closes the loop: both rigidities live on the same compact groups (`μ_∞`, `Pic⁰`),
and every average statement the corpus proved is Hecke equidistribution on them.

## 6. The synthesis sentence

> The four concepts are one mechanism at four scales: **the prize asks for the occupancy of a
> symmetry-forced condensate, at the critical window of a packing-to-covering transition,
> measured against the one-loop entropy of the fold's fixed point** — and its two residues are
> the two chirality components of torsion rigidity (points upstairs, varieties downstairs).

## 7. Fences

§1.2 is a complete argument (Maschke for `|G| = 2`, `p` odd); §1.3 collects proved corpus facts
under one heading. §2–§3 are framings with exact anchors (condensate fraction, level spacing) but
no new bounds. §4's measurement: `h = 8`, two primes, shells to `m = 40`, enumeration cap 20000
(the `p = 1153` shell list is complete within the radius; the ratio statistic is exact given the
vectors); "orbit-LP has near-equality structure" is an inference from ratios, not a theorem.
§5's effectivity target is a formulation, not a result. **No bound on the prize moved. The prize
is not proved.**
