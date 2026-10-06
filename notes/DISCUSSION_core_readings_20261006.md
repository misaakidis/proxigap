# Readings of the open core in characteristic 0: the orbifold, SO(3) characters, the Euler spiral, the electromagnetic dictionary and the hole square

*2026-10-06. A discussion note. It collects readings and small observations made while asking where the open core sits in known
mathematics, and what the standard techniques do with it. Nothing here is banked in the round note, no harness is committed, and no
open link changes. Tags: `[P]` proved (by the identity cited, or by hand where said), `[M]` checked numerically in a scratch run
(`note_checks.py`, not committed), `[D]` derived reading, `[C]` conjecture. Attributions marked *(lit., to verify)* are quoted from
memory and must be checked before anything here is cited. The prize is not proved.*

---

## 0. The object

The open core is the reflection case at level 4 (theorems note Θ0): for odd `n_1 ≥ 5`, horizon `n = 2^M ≥ 32`, and every admissible
configuration `k` (`k_i ≡ 1 mod 4`, `k_i ≢ k_l mod n`),

> **(Core₂)** `Φ_{n_1}(P_k) ≠ 0`, `P_k = (ζ^{k_i})`, `ζ = ζ_{2n}`.

Equivalent forms in use: `Z = P_k(2cos 4π/n) ≠ 0` in `L = ℚ(cos 4π/n)` (main draft §97.1); the reduced imbalance vector `D(k) ≠ 0`
(Lucas lane L11); the corner form `Ψ(v_0^y, v_0^z) ≠ 0` at the two Pell poles (Θ113). It is the first case of the first step of the
2026-09-27 core "(Core2): every close codeword is even". Proving it would not prove the prize: (Free), the other levels, the
hole-blind certificates and the transfer to the prize prime (Θ89) remain. Θ115 reduces the residue to one statement with three faces,
(α) faces, (β) digits, (γ) the square condition. *The prize is not proved.*

## 1. The prize as two statements `[D]`

- **(0) Characteristic 0.** On the smooth domain, a cancellation on a line comes only from folding (antipodal pairing). (Core₂) is one
  instance.
- **(p) The prize prime.** An accident at `p` is divisibility: the `𝔽_p` value of a certificate is `Z mod 𝔭` for the prime `𝔭 | p` fixed
  by the generator `g` of the domain, so an accident is `𝔭 | Z`. The statement is that such accidents fit the `2^{−128}` budget.
- **Why 0 and 2.** Among `2^m`-th roots of unity the only relation is `ζ^{n/2} = −1`, so in characteristic 0 a vanishing sum is
  antipodally balanced. Over `𝔽_97`, `𝔽_193` this fails (the barrier of 2026-09-27), so any proof of (0) uses a characteristic-0 input.
  `2` is the prime of the fold: it is the only ramified prime of `ℚ(ζ_{2^m})`, squaring is Frobenius modulo `2`, and the odd primes see
  no structure (all lanes, 2026-10-04).
- **Smallest accident.** `1 + 4i ≠ 0` over `ℂ`, but `17 = (1 + 4i)(1 − 4i)` and `4² ≡ −1 (mod 17)`, so `1 + 4i ≡ 0` in `𝔽_17` with `i ↦ 4`.
- **One budget** (Θ89.1, `[P]`): `log|N(Z)| = (2-adic depth)·log 2 + Σ_{ℓ odd}v_ℓ(N)log ℓ ≤ n log‖Φ‖_1`. Statement (0) makes `N(Z)` a
  nonzero integer and controls its `2`-part; statement (p) asks about its `p`-part.

*Status: framing only. The prize is not proved.*

## 2. The orbifold reading `[P]` identities, `[D]` reading

- **The quotient.** `c = t^4 + t^{−4}` is the quotient map of the circle (and of `ℂ^×`) by `D_4 = ⟨τ: t ↦ it, ι: t ↦ t^{−1}⟩`. The quotient
  is `ℙ^1` with cone points of order 2 at `c = ±2` and a cusp at `∞`; on the circle, the interval `[−2, 2]` with two mirror ends
  (`ORCH_the_orbifold.md`'s `Y`, one level up).
- **Φ is a twisted section.** `χ(τ) = χ(ι) = −1`, `χ(τ²) = +1` (Θ0: every exponent `≡ 2 mod 4`; Θ79.1: `Φ(σ^{−1}) = −Φ(σ)`).
- **Forced zeros are divided out.** In `G''(t) = i(t² − t^{−2})·P_k(t^4 + t^{−4})` (§97.1) the prefactor is the basic `χ`-anti-invariant.
  It vanishes exactly on `t^4 = 1`, the mirror points of the reflections with `χ = −1` (`ι`, `τ²ι`), and not on `t^4 = −1`, the mirrors of
  `τι`, `τ³ι` (the hole square, §11). This is the one-variable case of "relative invariant = basic anti-invariant × invariant"
  *(Steinberg 1960, Stanley 1977; lit., to verify)*. `P_k` is a function on the quotient.
- **`k_i ≡ 1 (mod 4)` is equivariance.** It is exactly the condition that the configuration curve `t ↦ (t^{k_i})` commutes with `τ`, so
  that the curve descends to the quotient.
- **Admissible means free.** A `τ`-stable multiset needs `4 | n_1` and antipodal pairs; every reflection sends `k ≡ 1` to `k ≡ 3 (mod 4)`.
  So no admissible configuration has a stabiliser and no zero is forced. (Core₂): the invariant part has no zero at a free special point.
- **The fold is the Chebyshev orbifold map.** Squaring descends to `T(c) = c² − 2` (§97.2). Postcritical set `\{−2, 2, ∞\}`, signature
  `(2, 2, ∞)`, `χ^{orb} = 2 − (½ + ½ + 1) = 0`: Euclidean. Maps with Euclidean orbifolds are power maps, Chebyshev maps and Lattès
  maps *(Thurston; Milnor, "On Lattès maps", 2006; lit., to verify)*. Universal orbifold cover `w ↦ 2cos w`, `π_1^{orb} = D_∞`; the fold
  lifts to `w ↦ 2w`, the Galois generator to `w ↦ 5w`; the horizon tower is the backward orbit of the cone point.
- **8 twice.** `|D_4| = 8 = [K : L]`, `K/L` totally ramified at `2`; the deck orbit of `ζ_{2n}` is its Galois orbit over `L`. Θ73.1's
  "anomaly of the `ℤ/4` orbifold" is the different of this extension.
- **Root relations are special curves.** Torsion cosets `σ_l^q = cσ_i^p` are the special curves of the split Chebyshev map
  *(the classification of invariant varieties of split polynomial maps, Medvedev–Scanlon 2014; lit., to verify)*: the theorems lane's
  root relations (Θ21, Θ24), with the antipodal merge as the simplest.
- **Barrier.** The `D_4` action, the Chebyshev quotient and the factorisation exist verbatim over `𝔽_97`, `𝔽_193`, where the analogue of
  (Core₂) fails. No argument using only orbifold structure proves the core: the missing input is the arithmetic of the special point.

*Status: a reading; it removes the forced zeros and explains admissibility, it supplies no nonvanishing. The prize is not proved.*

## 3. The SO(3)-character reading `[P]` identity, `[D]` consequences

- In §97.1 the basis `U_{2j}(cos θ) = sin((2j+1)θ)/sin θ`, `θ = 2π/n`, is the character of spin `j`. Hence **`Z = χ_V(R)`**, the value of
  the virtual `SO(3)`-representation `V = Σ_j D_{2+4j}·[\text{spin } j]` at the rotation `R` by `4π/n` (order `n/2`).
- `G''(ζ)` is the Weyl numerator and `−2 sin(2π/n)` the Weyl denominator; the Atiyah–Bott fixed-point formula on `ℙ^1 = SU(2)/T` gives
  the Weyl character formula. The forced zeros of §2 are the Weyl denominator.
- The Chebyshev orbifold is the space of `SO(3)` conjugacy classes; its cone points are the identity (`c = 2`) and the half-turns
  (`c = −2`). The fold is the Adams operation `ψ²` (squaring a rotation), the Galois generator is `ψ⁵`, and `x_L = c_n − 2` generates the
  augmentation ideal.
- What it gives, checked against the corpus: induction from the index-2 subgroup of a cyclic `2`-group re-derives the antipodal
  matching (L10), circular; `ψ²(x) ≡ x² (mod 2)` is the shadow law, banked; the parity of the dimension is the all-even leaf, dead.
  Adams' Hopf-invariant-one method (mod-2 Frobenius congruence plus commuting `ψ², ψ³` giving a `2`-adic divisibility clash) is the one
  nonexistence technique this frame imports; it needs a finite-rank `ψ`-stable lattice attached to an accident, with `ψ^k` acting by
  weights `k^{2m}`, and none was found. The product formula already plays the integrality role and is equivalent to (Core₂) (§97.5).

*Status: new dictionary, no new bound. The prize is not proved.*

## 4. What the standard techniques do `[D]`

Two scans of 2026-10-06 (the Wikipedia manifold family; the general forms in number theory). No technique found proves either statement.

| family | examples | on the core |
|---|---|---|
| counting / localization | Lefschetz, Atiyah–Bott, Duistermaat–Heckman, Poincaré–Hopf, Riemann–Hurwitz, index theorems, Bernstein–Kushnirenko | counts cannot isolate one point; reproduce `Q(T)` (L2) and Θ73's index; BKK's genericity condition is the face lemma, link (α) |
| forcing zeros | Borsuk–Ulam, Smith theory, Lefschetz `Λ ≠ 0` | wrong direction; their parity forms give zero (Θ73) |
| positivity | Hodge index, Hodge–Riemann, Lee–Yang, stable polynomials | the only family that proves nonvanishing; fits Θ88.4 (a same-sign point on each rigid charged coset); naive Hodge index is blocked by Θ88.3 (the raw Pell vectors always lie in opposite cones), the moment-twisted form (`E_y S E_z^T`, Θ114) is untried |
| valuations | Newton polygon, tropical, amoebas, Skolem–Mahler–Lech | restate link (β); finitely many zeros per disc, never none (§45, Θ50–51) |
| torsion points | Manin–Mumford / Laurent, Pila–Zannier, Bogomolov | structure (cosets), never the list (L4) |
| exact valuations | Kummer, Legendre, lifting-the-exponent, Lucas, Stickelberger / Gross–Koblitz | all compute valuations of **products**; ties only occur in sums |

**The principle.** Valuations of products add; ties live in sums. The certificate is a product times one four-term sum,
`G = a(y)a(z)Ψ` (Θ113), so the whole tie problem lives in `Ψ`. The Gross–Koblitz move (rewrite a sum of roots of unity as a product)
is the template; `Ψ = (B/2)(XY − κ)` with `X = v_0^y + 2A/B`, `Y = v_0^z + 2Ã/B` is already a product minus a constant.

**Statement (p).** Schwartz–Zippel gives a fraction `≈ 4n_1/n`; Weil-type bounds have error `√p ≫ n`; Stepanov / Corvaja–Zannier /
sum–product is the only family built for subgroups below `√p` (the corpus's CZ ladder fails at one clause, `SCAN_technique_sweep.md`);
Chebotarev gives densities; the lattice form is a shortest-vector question in a prime ideal of a power-of-two cyclotomic ring (O3), the
object whose hardness Ring-LWE assumes. The norm (Liouville) argument is a recorded dead end at the prize's levels (STATE.md). So (p) is
either a Stepanov-type count or a computation certifying one field.

*Status: map of techniques. The prize is not proved.*

## 5. The corner form `Ψ`, geometrically `[P]` (Θ110–Θ114), `[D]` reading

- **Two shadows.** `y_j = 2cos θ_j` (x-shadow) and `z_j = −2sin θ_j` (y-shadow); the quarter turn sends `(y, z) ↦ (z, −y)`.
- **The hole square** `\{σ^4 = −1\}` and its readings `ρ(h) = ∏_j (h − σ_j)/(h + σ_j)`: each lighthouse compares every point with its
  antipode; opposite lighthouses read reciprocals (`ρ(−h) = 1/ρ(h)`). Each shadow's holonomy is a product of hole ratios; its Pell pole is
  `v_0 = −√2·coth(ℓ/2)`, `𝔲 = e^ℓ`, carrying all odd power sums; two virtual points carry the low moments; the rapidity `ψ = F/Q_1` is a
  ratio of the pole's distances to them.
- **The form.** `G = a(y)a(z)·Ψ(v_0^y, v_0^z)`, `Ψ(v, v') = Ξ_2 + Ãv + Av' + (B/2)vv'`, `a(y), a(z) ≠ 0` at admissible points (Θ94.3).
  Accident: the pair of Pell poles lies on the hyperbola `(v + 2A/B)(v' + 2Ã/B) = κ`. The four coefficients are the four Fourier modes of
  the hole weights (§11.3).
- **In one sentence.** `Ψ = 0` says the two shadows, each compared with its half-turn from the hole square, balance against each other
  with weights given by the configuration's low moments.

**The zeros and near-zeros we can explain.**

| phenomenon | explanation | status |
|---|---|---|
| antipodal pair | invisible to every lighthouse (ratio `±1`), zero contribution to the moments; spins freely | `[P]` merge law |
| three points | `F ≡ 0`: in Θ0's convention (`∏(Y − y_i) = Ya(Y²) + b(Y²)`) one has `a = 2 + e_2 = β`, `b = −(2e_1 + e_3) = −α` for `n_1 = 3`, so `F = αa + βb = 0`. The moment pair equals the Pell pair because `n_1 − 1 = 2 = (√2)²` | `[P]` by hand, `[M]` |
| quarter-turn symmetric | forced (`χ(τ) = −1`), but every `τ`-orbit contains antipodal pairs, so it reduces to the first row | `[P]` |
| near-certificates (couples + one lone point) | a couple `\{σ, iσ\}` squares to an antipodal pair; odd `n_1` forces the lone point | `[T]` census at 64 (Galois lane) |

> **(MR), geometric form** `[C]`: every zero at a torsion point is explained by invisible antipodal pairs, down to the three-point
> identity.

The three-point identity is the one known zero without a geometric explanation; it is an arithmetic coincidence of `n_1 − 1` with the
level `2`. *The prize is not proved.*

## 6. Accidents are mechanisms `[P]` / `[D]` / `[C]`

- **Families.** Above the threshold horizon `2C(n_1)`, an accident lies on a positive-dimensional torsion coset in `Z(Φ)` (L4, Laurent),
  and one accident of a type makes the whole type an accident (Θ90.1). A coset is a motion of the points at fixed integer angular speeds
  preserving their relations: **an accident is a mechanism**. The known one is a diameter (antipodal pair) spinning.
- **Fastest points balance alone.** Run the motion in imaginary time: the points spiral outward at their speeds; the leading term must
  vanish and involves only the rest, under `𝔉_1` (one escaped) or `𝔉_∞` (two or more) (face lemma, Θ11, Θ76; closed family, Θ79.1).
  The open case is a tie: several points escaping at the same speed (link (α)).
- **A slice done this way.** Both Pell poles at infinity: the accident becomes `|Σσ_j| = 1`; Kronecker makes `Σσ_j` a root of unity, a
  vanishing sum, hence antipodal pairs, hence a merge (Θ77.4, Θ110.4). Shape: zero ⟹ vanishing sum ⟹ antipodes ⟹ symmetry.
- **One-variable degree bound** `[P]`. On a lockstep family `σ_j = c_jσ^{q_j}`, `Φ` is a Laurent polynomial `f(σ)` of degree `≤ D = 4Σ|q_j|`;
  `f(ζ_{2n}) = 0` forces `σ^{n/2} − i | σ^Df`, impossible for `n > 4D` unless `f ≡ 0`.
- **Isolation near a hole** `[D]`, unchecked. A Galois conjugate bringing one point within `π/n` of a hole gives one hole term a factor
  `≈ 2n/π`, which dominates. This fails exactly when other points are dragged to holes simultaneously, i.e. for points tied by
  `σ_j = c·σ_i^q`, `q` odd, `c ∈ \{±1, ±i\}` (odd powers send holes to holes): couples (`q = 1`, `c = ±i`) and root relations. The archimedean
  obstruction is **lockstep clusters around the hole square**.
- **What remains, in one sentence** `[C]`: no admissible lockstep family makes the four-hole balance `Σ_hW_hρ(h)` vanish identically. Tool:
  pole matching. `ρ(h)` has a pole exactly when a point passes `−h`; an identically vanishing family must cancel every pole, which pins a
  point at a hole and peels it off (deep-hole lemma, Θ18); open items in Θ20 (edge polynomials, quartic ties, thin branch).

*The prize is not proved.*

## 7. The Euler spiral, a solved miniature `[P]` / `[M]`

- `G(N) = Σ_{j<N}e^{2πij²/N} = √N·(1+i)/2·(1 + i^{−N}) = √N·\{1, 0, i, 1+i\}` for `N ≡ 1, 2, 3, 0 (mod 4)`. The only accident is
  `N ≡ 2 (mod 4)`: with `N = 2M`, `M` odd, `(j + M)² ≡ j² + M (mod 2M)`, so term `j + M` is minus term `j` (half-period pairing). The value
  is a nonzero product times the two-term sum `1 + i^{−N}`, and reciprocity (Landsberg–Schaar) is what shortens `N` terms to two.
- **Three spirals** `[P]` stationary phase, `[M]` at `N ≈ 10^6`. At scale `√N` the walk is a Fresnel half-spiral `0 → (1+i)/4`, a full
  spiral turned by `c = i^{−N}` through the midpoint `(1+i)/4 + c(1+i)/4`, and a half-spiral to `(1+i)(1+c)/2`. The two outer spirals come
  from `j ≡ 0`, the middle one from `j = N/2`: the two terms of the dual sum. Measured positions at `N/4, N/2, 3N/4` agree with
  `(1+i)/4`, the midpoint and `E_2 = (1+i)/4 + c(1+i)/2` to `10^{−3}` for all four residues.
- **At the prize prime** `r` (BLS12-381 scalar field, `r ≡ 1 mod 4`, `r − 1` divisible by `2^{32}`): `c = −i`, endpoint `√r`, no accident.
  The shape depends only on `N mod 4`; the size of `r` sets the scale `√r ≈ 2^{127.4}` and detail about `1/√r` of the frame. `r + 1` and
  `2r` (`≡ 2 mod 4`) close up. Interactive page: https://claude.ai/artifact/WEShSxpaBEEZKTGjwpg6fp (with a big-integer microscope on 400
  real steps of the `r`-step walk; steps turn by `(2j_0 + 1)/r` of a full turn and line up only near `0`, `r/2`, `r`).
- **Fractional Talbot effect** `[P]`, `[M]`. The image amplitudes are `g(p, m; q) = Σ_j e^{2πi(pj² + mj)/q}` (Berry–Klein,
  `experimental_contact_scan.md`). Shifting `j` by `q/2` multiplies every term by `i^{pq}(−1)^m`, so for `q ≡ 0 (mod 4)` the copies with `m`
  odd vanish and for `q ≡ 2 (mod 4)` those with `m` even: half the images are missing, by the half-period pairing.
- **The parallel.** Long sum ↔ `Φ(P_k)`; reciprocity to a two-term sum ↔ the four-hole law to `Ψ`; value = product × `(1 + i^{−N})` ↔
  `G = a(y)a(z)Ψ`; zero ⟺ the two terms are antipodal ↔ (MR); decided by `N mod 4` ↔ decided `2`-adically. The miniature's short sum
  has two terms; ours has four, weighted by moments.

*The prize is not proved.*

## 8. The electromagnetic dictionary `[P]` identities, `[D]` reading

- **Points are phasors.** `σ = (y − iz)/2`, the shadows being the in-phase and quadrature components (the Riemann–Silberstein packing
  `E + iB`, up to convention). The quarter turn `(y, z) ↦ (z, −y)` is the duality rotation `(E, B) ↦ (B, −E)`.
- **Invariants.** Under the 90° duality rotation `E² − B²` and `E·B` flip sign, `E × B` does not. The certificate `G` is `τ`-odd, the
  Wronskian `𝒲` (Θ111) is `τ`-invariant, and Θ111's `G² − 𝒲² = 4Q_1Q̃_1FF̃` is Lagrange's `(E·B)² + |E×B|² = |E|²|B|²` with hyperbolic
  signs. An accident is hyperbolic orthogonality of the two sides' vectors (Θ110.3), "E ⊥ B".
- **The wall** `[P]`, `[M]`. `G` is real on the circle (Θ88.1) and `G(τC) = −G(C)`. Rotating a configuration rigidly from `0` to `90°`,
  `G` changes sign, so it vanishes somewhere on the way (a random seven-point configuration shows three sign changes). Zeros are
  unavoidable in the continuum; the core is that `2`-power grid points never sit exactly on the wall.
- **Per point** `[P]`: the Pell norm `c = y² − 2 = 2cos 2θ = (y² − z²)/2` is "`E² − B²`"; squaring a point,
  `σ² = (y² − z²)/4 − i·yz/2`, forms the two invariants and doubles the angle; the holes are the null points `|E| = |B|` (§11).
- **Limits.** Electromagnetic duality is a continuous `U(1)`; here it is broken to `ℤ/4` by the hole square (a fixed polarizer), and
  `E ⊥ B` is generic in the continuum, so the prohibition must come from the arithmetic of the lattice points.

*The prize is not proved.*

## 9. The coefficient space: vanishing sums as linear algebra `[P]`

- `c(k) ∈ ℤ^{2n}`, `c_r = Σ_{α·k ≡ r}Φ_α`, `Φ(P_k) = Σ_r c_rζ^r`. The kernel of `c ↦ Σ c_rζ^r` is the antipodal subspace `\{c_r = c_{r+n}\}`
  (dimension `n`): the vanishing-sum theorem as linear algebra. The quotient coordinates `D_r = c_r − c_{r+n}`, `r < n`, give
  `Φ(P_k) = Σ_{r<n}D_rζ^r`, so `Φ(P_k) = 0 ⟺ D(k) = 0`. The symmetries force `D_r = 0` unless `r ≡ 2 (mod 4)` and `D_{n−r} = D_r`
  (§96.3, §97.1): `n/8 = n/|D_4|` free coordinates, the coordinates of `Z` in `L`.

| statement | in coordinates | status |
|---|---|---|
| characteristic 0 | `D(k) ≠ 0` | open, (Core₂) |
| archimedean | mean of `\|conjugate\|²` over the Galois orbit `= ‖D(k)‖²` (Parseval on the rung) | `[P]` Θ63 |
| `2`-adic | `D = 2^sD'`, `D'` not all even; `v_L(Z) = (n/8)s + ω`, `ω < n/8` | `[P]` §96–§97 |
| characteristic `p` | `⟨D(k), (1, g, …, g^{n−1})⟩ ≢ 0 (mod p)`, `g ∈ 𝔽_p` of order `2n` | open |

- **0 against p.** Over `ℂ` the entries of `(1, ζ, …, ζ^{n−1})` are linearly independent, so only `D = 0` is orthogonal: `n` conditions.
  Modulo `p` orthogonality is one congruence; its integer solutions form a sublattice `Λ_g ⊂ ℤ^n` of index `p` (the prime ideal above `p` in
  coordinates). An accident at `p` is `D(k) ∈ Λ_g ∖ 0`: by size at small horizons, by counting at large ones.
- **Duality with the relation lattice.** `α ↦ α·k` maps `ℤ^{n_1}` onto `ℤ/n` with kernel `Λ_k`; `c(k)` is `Φ`'s coefficient vector pushed
  forward along `ℤ^{n_1} → ℤ^{n_1}/Λ_k ≅ ℤ/n`. Relations among the points are collisions of monomials, and conversely.

> (Core₂): pushing `Φ`'s coefficients forward to `ℤ^{n_1}/Λ_k` never gives an antipodally balanced vector.

*The prize is not proved.*

## 10. Six pictures of the core `[D]`

1. **Coins on a clock.** Each monomial is a walker with a fixed recipe of the points' angles; it drops its coefficient at the hour where
   it ends. Accident: every hour's pile equals the opposite hour's. Antipodal pairs balance whole families of walkers.
2. **Two shadows and a wall.** One recipe turns a shadow into a rapidity; accident: `ψ(x\text{-shadow}) = −ψ(y\text{-shadow})`. The quarter
   turn flips the certificate, so a wall separates every configuration from its rotation.
3. **Four lighthouses.** Two independent readings (a dart) and a target hyperbola drawn by the moments; both are built from the same
   points.
4. **A linkage.** An accident is a motion keeping the balance; the spinning diameter is the only one known; test by letting the fastest
   points escape.
5. **Folding the clock.** Squaring folds the clock in half; points agreeing in their last `j` binary digits become antipodal after `j`
   folds and merge; the `2`-adic depth counts the folds survived; an exact accident is balance at every fold.
6. **A bead and its reflection.** The squared shadows on one line are mirror images about `2` (`y² + z² = 4`); the Pell pole and two ghost
   beads on each side; an accident is the reflection showing exactly the opposite distance ratio.

Each compares two things built from the same points; antipodal symmetry makes them match; the hard spot is a tie decided one level
deeper.

## 11. The hole square `[P]` / `[D]`

### 11.1 Geometry
- The holes `\{σ^4 = −1\}` (45°, 135°, 225°, 315°) are where `|cos θ| = |sin θ|`: the two shadows have equal size, `y² = z² = 2`.
- Per point, `c = σ² + σ^{−2} = σ^{−2}(σ^4 + 1)`, so `|c| = ∏_h|σ − h|`: the Pell norm is the product of the distances to the four holes
  (Θ103.4's hole content), and it vanishes exactly at a hole.
- `√2 − y = −σ^{−1}(σ − ζ_8)(σ − ζ_8^{−1})` and `−√2 − y = −σ^{−1}(σ − ζ_8^3)(σ − ζ_8^{−3})`: the Pell coordinates `b ± √2a = ∏_j(±√2 − y_j)`
  measure the configuration against the right pair of holes versus the left pair; the `z`-side uses the bottom and top pairs; the
  holonomy is the ratio.
- Each reading is a Cayley chart: `(h − σ)/(h + σ) = i·tan((φ_h − θ)/2)`, flattening the circle with the hole at `0` and its opposite at `∞`.

### 11.2 Folding
- Squaring: hole `→ ±i → −1 → 1`, three folds from home. Shadows: `√2 → 0 → −2 → 2` (`y ↦ y² − 2`, Lucas–Lehmer). The horizon tower
  begins at the hole: `L_{16} = ℚ(√2) ⊂ ℚ(√(2 + √2)) ⊂ ⋯`; the Pell ring `ℤ[√2]` is the hole's arithmetic.
- The square collapses `4 → 2 → 1 → 1` points; the frequencies `ℤ/4 → ℤ/2 → 0`.
- `2`-adic distances (deeper roots of unity are `2`-adically closer to `1`):

| pair | `2`-adic size |
|---|---|
| hole to `1` | `2^{−1/4}` |
| `i` to `1`, adjacent holes | `2^{−1/2}` |
| `−1` to `1`, opposite holes | `2^{−1}` |

  The `2`-adically nearest neighbour of a point is its antipode, then its quarter-turn partner, then its eighth-turn partner: the pairs
  that merge after one, two and three folds.

### 11.3 Frequencies
- The quarter turn permutes the holes cyclically (`ζ_8 → ζ_8^3 → ζ_8^5 → ζ_8^7`): four frequencies `f = 0, 1, 2, 3` with `τ`-eigenvalues
  `1, i, −1, −i`.
- The weights `W_h = B + Ωh + Ω'h^{−1} + (i/2)Ξ_2(h² − h^{−2})` (Θ17) have exactly these four modes: `B = 4(|Σσ_j|² − 1)` (`f = 0`),
  `Ω, Ω' = A ± iÃ` (`f = ±1`), `Ξ_2` (`f = 2`, since `h² − h^{−2} = 2h²` on the square).
- Selection rule (Θ17, Θ20): a layer with `k` hole substitutions pairs only with frequency `−k mod 4`. Per point the hole-choice
  polynomial is `(1+x)²(1+x²)` (Θ23), whose roots `−1` (double) and `±i` are the merge and the couple.

### 11.4 Points at a hole
- A point exactly at `h`: Pell norm `0`, singular Pell step (projection onto the light cone), reading `0` at `h` and `∞` at `−h`; three of
  the four terms die (deep-hole lemma, Θ18).
- All points at `ζ_8`: `G = −\tfrac43·8^{n_1−1}(n_1 − 1)²(n_1 + 1)(n_1 − 3)` (Θ62.2, `[M]` rechecked at `n_1 = 5, 7, 9`), nonzero for odd
  `n_1 ≥ 5`; the three-point identity appears as the factor `(n_1 − 3)`. This value drives the concentration theorem (Θ62.3).
- A couple at the hole, `(ζ_8, iζ_8)`, kills both light-cone directions and `Φ = 0` there (Θ62.4).
- Admissible points never sit at a hole (odd exponents against even multiples of `n/4`); the nearest is `π/n`, reachable by Galois
  conjugation.

### 11.5 The constants at the hole

| identity | meaning |
|---|---|
| `ζ_8 = e^{iπ/4} = (1+i)/√2` | Euler meets the diagonal of the unit square |
| `ζ_8 + ζ_8^{−1} = √2`, `ζ_8 − ζ_8^{−1} = i√2` | the hole's shadows |
| `ζ_8² = i`, `ζ_8^4 = −1`, `ζ_8^8 = 1` | one, two, three folds; `e^{iπ} = −1` is the hole folded twice |
| `2 = (√2)² = −i(1+i)² = ∏_h(1 − h) = Φ_8(1)` | `2` is the product of the chords from `1` to the four holes |
| `(1 − ζ_8)^4 = 2 × \text{unit}` | `2`-adically the chord from `1` to a hole is a fourth root of `2` |
| `tan(π/8) = √2 − 1`, `cot(π/8) = √2 + 1` | the silver ratio, the fundamental Pell unit, is how a hole sees the point `1`: `(ζ_8 − 1)/(ζ_8 + 1) = i(√2 − 1)` |
| `∫_0^∞e^{iπu²/2}du = ζ_8/√2`, `Σ_{j<8}e^{2πij²/8} = 4ζ_8` | the Euler spiral's eye and the basic Gauss sum sit at the hole |
| `v_0 = −√2·coth(ℓ/2)`, holonomy `e^ℓ` | half-angle tangents at the holes become hyperbolic cotangents of the log-holonomy (`coth x = i·cot(ix)`) |

*The prize is not proved.*

## 12. What this note adds, and what it does not

**New readings, unbanked:** the twisted-section / forced-zero reading of the §97.1 prefactor; `k ≡ 1 (mod 4)` as equivariance;
admissible = free stratum; the Thurston `(2, 2, ∞)` identification of the fold; the `SO(3)`-character form of `Z` with fold `ψ²` and Galois
`ψ⁵`; the products-versus-sums principle locating every tie in `Ψ`; the electromagnetic dictionary and the wall; the coefficient-space
form of statements (0) and (p), with (p) as an index-`p` lattice; the hole-square geometry (Pell norm = hole content, Pell coordinates =
right-versus-left hole chords); the three-point identity as `(α, β) = (−b, a)` at `n_1 = 3`; the Euler-spiral three-spiral decomposition and
the Talbot missing images as solved miniatures.

**Directions this suggests, none carried out:** a Gross–Koblitz-type product formula for `Ψ`; the moment-twisted Lorentzian sign witness
of Θ88.4; the isolation-near-a-hole argument for points not in a lockstep cluster; the pole-matching induction on lockstep families.

**Unchanged:** the residue is Θ115's (α), (β), (γ); the transfer to the prize prime is untouched; no bound moves. **The prize is not proved.**

---

## 13. The Gross–Koblitz attempt on `Ψ`: no product formula, but an exact three-term form `[P]` / `[M]` / `[D]` (2026-10-06, later)

*Convention: Θ0's, `∏(Y − y_i) = Y\,a(Y²) + b(Y²)`, `v_0 = −b/a`; Θ110–Θ113 write the Pell pole with the opposite sign of `b`. All identities
below hold for every configuration on the circle; `[M]` = checked on 200 random configurations, `n_1 ∈ \{5, 7, 9, 11\}`, error `≤ 4·10^{−11}`
(scratch `gk_checks.py`, not committed).*

**13.1 What Gross–Koblitz does.** A Gauss sum (a sum over a group) equals `π^{s(a)}` times a product of `p`-adic Gamma values along a
Frobenius orbit, so its valuation is a digit sum (Stickelberger) and nothing can tie. The archimedean twin is Gauss's product of sines
that fixed the sign of the quadratic Gauss sum *(lit., to verify)*.

**13.2 What already is a product** `[P]`, `[M]`. The hole readings, `ρ(h) = P_C(h)²/P_{C²}(h²) = ∏_j(1 − 2σ_j/(σ_j + h))`, a Dwork-type
splitting (each reading is a `1`-unit); the holonomies, `𝔲_y = ρ(ζ_8)/ρ(ζ_8^3)` and `𝔲_z = 1/(ρ(ζ_8)ρ(ζ_8^3))` `[M]`; the Pell norms (hole
content); the chords. The four hole Gauss sums `Σ_h h^fρ(h)`: frequencies `0, 2` factor, `(ρ_1 + ρ_3)(1 + 1/(ρ_1ρ_3))` and
`(ρ_1 − ρ_3)(1 − 1/(ρ_1ρ_3))` (the Pell products `bb̃`, `aã`); frequencies `±1` do not. Equivalently `G` is a `2 × 2` bilinear form in the two
Pell vectors, a product iff of rank one, with determinant `−α^yα^z`, `α_1 := e_3 − e_1e_2`.

**13.3 The exact decomposition** `[P]` (algebra), `[M]`.
- `F − βQ_1 = α_1a`, hence **`ψ = F/Q_1 = β + α_1\,a/Q_1`**.
- **`G = (B/2)\,Q_1Q̃_1 + α^y\,a\,Q̃_1 + α^z\,ã\,Q_1`**, `B/2 = β + β̃ = 2(|P_1|² − 1)`, `P_m := Σ_jσ_j^m`.
- **Accident ⟺ `2(|P_1|² − 1) + α^y/(e_1^y − v_0^y) + α^z/(e_1^z − v_0^z) = 0`**: the pair correlation plus, on each side, the skewness over the
  centroid-to-Pell-pole distance.
- Product minus product: `(B/2)·G = (F + β̃Q_1)(F̃ + βQ̃_1) − α^yα^z·aã`.
- Corner discriminant: `AÃ − (B/2)Ξ_2 = α^yα^z`, so Θ113's area is `κ = α^yα^z/(B/2)²`.
- The skewnesses: `α_1 = [Σ_jV_3(y_j) − V_3(Σ_jy_j)]/3` (the defect of additivity of the Chebyshev cube `V_3(x) = x³ − 3x`), and
  **`α^y + iα^z = \tfrac23[P_3 − P_1^3 − 3\bar P_1(|P_1|² − 1)] =: ς`**, one complex skewness; the corner discriminant is `\tfrac12\mathrm{Im}(ς²)`.

**13.4 Consequences** `[P]` / `[D]`.
- *Slice.* If `ς = 0` then `G = (B/2)Q_1Q̃_1`, nonzero at admissible points (`Q_1 ≠ 0` by Θ57, `|P_1| ≠ 1` by Θ77.4): configurations with zero
  complex skewness are never accidents. Whether this slice meets admissible torsion points is not checked.
- If one skewness vanishes, the accident is a one-sided condition `e_1 − v_0 = −α/(B/2)` on the other side.
- The non-product content is exactly three things: the pair correlation (exact valuation `n + 2d_{\min}`, Θ113.4), the complex skewness `ς`,
  and the centroid-to-pole distances (Möbius in the holonomy, whose logarithm is a linear form in `2`-adic logarithms of cyclotomic units).

**13.5 Why it cannot finish** `[D]`. The two skewness terms tie at first order for every configuration (the universal reversal, Θ112), so exact
valuations of the pieces do not decide; the question is whether their reversal defect has valuation exactly `n + 2d_{\min}` with the matching
unit, a Gauss-sign-type question (size known, phase hard). *The prize is not proved.*

## 14. The Gauss-style twin: the polar-divisor lemma `[P]` / `[M]` / `[C]`

**14.1 Every coset is quarter-turn stable** `[P]`. Admissible positions have `k_i ≡ 1 (mod 4)` and `4 | n`, so every relation `γ ∈ Λ_k` has
`|γ| ≡ 0 (mod 4)` and `τ`, `τ²` map each type's coset to itself. If the relation lattice is saturated, `−C` and `τC` lie in the component of
`C`: solve `γ·m = −|γ|/2` (resp. `−|γ|/4`) for `m ∈ ℤ^{n_1}` and rotate along `w = π(\mathbf 1 + 2m)` (resp. `\tfrac π2(\mathbf 1 + 4m)`), a motion at
integer speeds inside the coset.

**14.2 Parities under the half-turn** `[P]`, `[M]`. `Q_1, b, α_1, F` are odd; `a, β, B, G` are even.

**14.3 The polar locus exists** `[P]`. On every positive-dimensional saturated coset `Q_1` changes sign (it is half-turn odd), so its zero set
`Z_1` is a hypersurface of the coset: there the `x`-shadow's rapidity `ψ^y` is infinite, its Pell pole meeting its centroid (the Lucas lane's
"relativistic sum of the velocities equals the plain sum"). The `z`-side's polar locus is `τ^{−1}Z_1`.

**14.4 Product formula at the poles** `[P]`, `[M]`. From 13.3: **on `Z_1`, `G = α^y·a·Q̃_1`; on `τ^{−1}Z_1`, `G = α^z·ã·Q_1`.**

**14.5 Witness lemma** `[P]`. If some sign-change component of `Z_1` is not contained in `\{α^y = 0\} ∪ \{a = 0\} ∪ τ^{−1}Z_1`, then `G ≢ 0` on the
coset and the type is not an accident: (Core₂) holds for every configuration of that type (Θ90.1). Near such a component `ψ^y` runs
through `±∞` while `ψ^z` stays finite, so there are points where the two rapidities have the same sign: Θ88.4's sign witness, constructed.

**14.6 What an accident needs** `[P]`. Every sign-change component of the `x`-shadow's polar hypersurface lies in (i) the zero-skewness set
`α^y = 0` (one-sided); (ii) `a = 0`, which on `Z_1` means `a = b = 0`, a point at a right hole and a point at a left hole at the same moment
(a hypersurface only for lockstep clusters); or (iii) the quarter-turned polar locus (simultaneity of the two shadows' polar events), with
the residue identity `α^y a\,∂Q̃_1 + α^z ã\,∂Q_1 = 0` on the common component.

**14.7 Consistency** `[M]`. Merge families `\{σ_1, −σ_1, σ_2, −σ_2, \text{three others}\}`: the skewness is merge-invariant and
`Q_1 = −(2 − y_1²)(2 − y_2²)·α_1`, so the polar locus is the zero-skewness set, option (i), the three-point identity at work (`Q_1 = −α_1` for
three points); `G = 0`. A generic one-parameter mechanism (seven points, random integer speeds): `Q_1` changes sign 32 times per period
and at every zero tested `G = α^y a Q̃_1 ≠ 0` (scratch `polar_checks.py`).

**14.8 Reading and limits** `[D]` / `[C]`. (MR) in this language: for admissible types the `x`-shadow's polar hypersurface is never swallowed by
the zero-skewness set, the double-hole set or its own quarter turn. New relative to Θ18: the divisor is the rapidity's own pole (always
present, by the sign argument), on which `G` is a product of three one-sided factors. Limits: saturated lattices (otherwise per component,
where `Q_1` may keep one sign); positive-dimensional cosets (above the threshold horizon, L4); nothing excludes (i)–(iii) yet. Next step:
(i) is one-sided; since `a` and `b` are coprime, it essentially asks whether `Q_1` can divide `α_1` on a coset, impossible on the full torus
(degrees `n_1` against `3`), so it needs a degree collapse as on merge families: prove that on an admissible coset `Q_1` never collapses onto
the skewness. *The prize is not proved.*
