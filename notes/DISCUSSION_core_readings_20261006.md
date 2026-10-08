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

---

## H. The holes: geometry, topology, energy, folds, dynamics, trigonometry `[P]` / `[M]` / `[D]` / `[C]` (2026-10-06, parallel thread)

*Lettered `H1`–`H8` so that the numbered sections can continue independently. Notation as in §§5, 11 and Θ17, Θ64, Θ66: holes
`h_r = ζ_8^r` (`r = 1, 3, 5, 7`), `ρ_X(h) = ∏_{σ∈X}(h − σ)/(h + σ)`, `c_j = σ_j^2 + σ_j^{−2}` (the Pell norm = hole content of a point),
`G = −(i^{n_1}/8)∏_jc_j·H`, `H = Σ_hW_hρ(h)` (Θ17); `P_m := Σ_jσ_j^m`, `m := |P_1|^2 − 1` (pair correlation), `δ := (P_1^3 − P_3)/3 = e_1e_2 − e_3`
of the `σ_j` (the complex three-body hook); the characters mod `8` on the holes: `χ_{−4} = (1, −1, 1, −1)`, `χ_8 = (1, −1, −1, 1)`,
`χ_{−8} = (1, 1, −1, −1)` at `r = 1, 3, 5, 7`. `[M]` = scratch `holes/*.py` (not committed): random configurations, `n_1 = 3, …, 13`,
relative errors `≤ 10^{−12}`. The Pell pole is in Θ0's convention, `v_0 = −b/a`, as in §13.*

### H1. The corners are the hole-filled configuration `[P]` / `[M]`

- **Closed form** `[P]` (symbolic expansion of Θ17.2's definitions in power sums), `[M]`. On the hole square the corner weights depend on `P_1` and `P_3`
  only, with no `P_2` and no `n_1`:
  > **`W_h = 4m\,\big(1 + \mathrm{Re}(P_1\bar h)\big) − 4\,\mathrm{Re}\big(δ\,h^2\,\overline{(P_1 + h)}\big)`.**

  In the characters mod `8` `[P]`, `[M]`: **`W_h = B − χ_{−4}(h)Ξ_2 + \sqrt2\,\big(χ_8(h)A − χ_{−8}(h)Ã\big)`**, while
  **`\log ρ(h) = \tfrac12\big(χ_{−8}(h)\,ℓ̃ − χ_8(h)\,ℓ\big)`** (`ℓ = \log(L_−/L_+)`, `ℓ̃` its `z`-twin; Θ64.2). The holonomy lives on
  the primitive characters `χ_{±8}` (it is odd under `×5`, the antipode of the holes); the prefactor puts `B`, `Ξ_2` on the imprimitive
  ones `χ_0`, `χ_{−4}` and `A`, `Ã` on the primitive ones.
- **Hole filling** `[P]`. Put `𝔇(Y) := P_1^2 − \bar P_1δ` for a configuration `Y` with an even number `r` of points. Then
  > **`W_h(X) = 4\,\mathrm{Re}\big(h^2\,𝔇(X ∪ \{h\})\big) = −4\,χ_{−4}(h)\,\mathrm{Im}\,𝔇(X ∪ \{h\})`:**

  the corner weight at `h` is one universal form evaluated at the configuration with a virtual point placed **in** the hole.
- **It is a character** `[P]` (dual Jacobi–Trudi with `λ' = (r − 1, 2, 1)`), `[M]` (`r = 4, …, 10`): `e_r(Y)\,𝔇(Y) = −s_{(3,2,1^{r−3})}(Y)`, so on
  the circle **`𝔇 = −s_μ`, `μ = (2, 1, 0, …, 0, −1)`**, an irreducible `U(r)`-character. `𝔇 ≡ 0` at `r = 2`; at `r = 4`,
  `𝔇 = −∏_{a<b}(σ_a + σ_b)/e_4` (the staircase, Θ18.1's five-point factor).
- **Branching** `[P]`. Restricting `U(n_1 + 1) → U(n_1) × U(1)` (eight interlacing patterns, collected by Pieri):
  > **`s_μ(X ∪ \{h\}) = δ\,\overline{(P_1 + h)} + m\,h\,(P_1 + h)`:**

  the two characters of `X` that enter are the adjoint one, `m = s_{(1,0,…,0,−1)}` (the pair correlation of Θ77.4), and the hook
  `δ = s_{(2,1)}` (the skewness), glued by the hole through `P_1 + h`, the vector sum of the filled configuration. §13's complex skewness is
  `ς = −2(δ + \bar P_1m)` and Θ18.2's receded face is `|δ|^2 − m^2`: the same two characters throughout.
- **The four-hole law in this language** `[P]`, `[M]`:
  > **`H(X) = 4\,Σ_{h}\,χ_{−4}(h)\;\mathrm{Im}\,s_μ\big(X ∪ \{h\}\big)\;ρ_X(h)`.**

  *Fill each hole in turn with a virtual point; read the imaginary part of one character of the filled configuration; weight it by what
  the configuration looks like from that hole; add with the sign of `χ_{−4}` (own-class holes `+`, conjugate-class holes `−`).* `W_h` and
  `ρ` depend only on the odd spectrum, so `H` is a universal function of `(P_1, P_3, P_5, …)`, independent of `n_1`; all of `n_1` sits in
  `i^{n_1}∏c_j`. This is the merge rule in closed form.

*The prize is not proved.*

### H2. Emptying a hole: where the zero wall meets the hole walls `[P]` / `[M]`

- **Deep-hole value** `[P]` (Θ18's surviving corner, with H1), `[M]`. For a point placed at a hole, `X = X' ∪ \{h\}`:
  > **`G(X' ∪ \{h\}) = 4\,i^{n_1}h^2\,\mathrm{Re}\big(h^2𝔇(X')\big)\,∏_{σ∈X'}c_σ\;ρ_{X'}(−h) = 4\,i^{n_1+1}\,\mathrm{Im}\,s_{μ'}(X')\,∏_{σ∈X'}c_σ\;ρ_{X'}(−h)`,**

  `μ' = (2, 1, 0, …, 0, −1)` of length `n_1 − 1`. This is Θ18.4's residue formula `−(Ac + Ca + 2(N − 2)aA)` written as one character; what
  the character form adds is that **the factor is the same at all four holes**. So off the double-hole set (a second point at a hole),
  the zero wall `Z(G)` meets all four hole walls of point `j` along one real hypersurface of the rest, `\{\mathrm{Im}\,s_{μ'}(X ∖ σ_j) = 0\}`.
- **Small cases** `[P]`, `[M]`. `n_1 = 3`: `s_{μ'} ≡ 0`, so `G` vanishes on every hole wall, as `Φ_3 ≡ 0` requires. `n_1 = 5`:
  `∏_{a<b}(σ_a + σ_b) = ∏_{a<b}2\cos\tfrac{θ_a − θ_b}2·e_4^{3/2}`, so the wall crosses the hole wall of `σ_5` exactly where
  **`σ_1σ_2σ_3σ_4 = 1`** (or at a merge), Θ18.4's factor `∏σ_i − 1`. In lattice terms `[D]` this is the charged relation
  `e_1 + e_2 + e_3 + e_4` with value `1`: at five points the zero wall reaches a hole exactly along a relation of Θ77.5's charged class.
- **Corners and deep-hole values are one function** `[D]`. Filling a hole gives a corner weight (`s_μ` at `n_1 + 1` points); emptying a
  configuration into a hole gives a deep-hole value (`s_{μ'}` at `n_1 − 1` points). The four-hole law writes the certificate of `X` through
  its four filled configurations, and the pole descent of Θ18.5 runs through the emptied ones.
- **Hole-wall witness** `[P]`, given Θ63/Θ75 (Parseval on the type's coset: an accident type has `G ≡ 0` on the whole coset). If a
  coordinate `σ_j` moves on the coset `C_T` of an admissible type, then `σ_j^4` sweeps the circle on that component, so `C_T` meets every hole
  wall of `j`. If at some such point no second coordinate sits at a hole and `\mathrm{Im}\,s_{μ'}(X ∖ σ_j) ≠ 0`, the type is not an accident.
  So an accident type needs, for **every** moving coordinate, `\mathrm{Im}\,s_{μ'}` of the rest to vanish identically on its hole slices,
  or a second coordinate locked to a hole there: §6's "lockstep clusters around the hole square", now with the explicit character. This is
  the twin of §14.5's polar witness, with the hole walls (always met) in place of the polar locus (always present); neither case is closed.

*The prize is not proved.*

### H3. The three-point identity is the Pell norm vanishing at the holes `[P]` / `[M]`

- For `n_1 = 3` every filled configuration has four points, `s_μ = ∏_{a<b}(σ_a + σ_b)/e_4`, and with `(h − σ)/(h + σ) = −i\tan\frac{θ − φ_h}{2}`:
  > **`H(X) = 256\,i\,∏_{a<b}\cos\tfrac{θ_a − θ_b}2·S`,  `S := Σ_hχ_{−4}(h)\,∏_{a=1}^{3}\sin\tfrac{θ_a − φ_h}2\;\sin\tfrac{θ_1 + θ_2 + θ_3 + φ_h}2`.**

  Expand the four sines into exponentials: the term with sign pattern `ε` has frequency `(ε_4 − ε_1 − ε_2 − ε_3)/2` in `φ_h`, and
  `Σ_hχ_{−4}(h)h^f ≠ 0` only for `f ≡ 2 \pmod 4`. The surviving patterns are `ε = ±(−1, −1, −1, 1)`, whose `θ`-dependence cancels, and they
  sum to `−\tfrac18\cos 2φ_h`. **`\cos 2φ_h = 0` at every hole**: it is the Pell norm `c = 2\cos 2θ` of the hole itself (§11.1). Hence
  `S ≡ 0` and `Φ_3 ≡ 0` `[P]`.
- **Rotating the square** `[P]`, `[M]`. With the hole square turned by `η`, the same sum is the `θ`-free constant `S = \tfrac12\sin 2η`; the
  three-point hole sum vanishes exactly when the turned square is the hole square (`η ≡ 0 \bmod π/2`). The spectral form is Θ106.2's factor `2 − u = −2\cos 2φ` of `𝒢_3`.
- **Reading.** §5 called the three-point identity "the one known zero without a geometric explanation". It has one: *three points and a
  hole make four half-angle sines; the only part that survives the hole sum is the balanced harmonic, which does not see the points and
  is the Pell norm of the hole, zero by definition of a hole.* §5's coincidence `n_1 − 1 = 2` is that three points and one hole fill a
  four-point configuration, the only size at which `s_μ` is a product (the staircase). At `n_1 ≥ 5` the filled configuration's character
  is not a product and no harmonic is forced.

*The prize is not proved.*

### H4. Topology: the holes carry the forced part of the wall `[P]` / `[M]`

- **The line bundle** `[P]`. `τ: σ ↦ iσ` acts freely on `𝕋^{n_1}`; `\bar X = 𝕋^{n_1}/τ` is a torus with
  `π_1 = ℤ^{n_1} + ℤ·\tfrac14(1, …, 1)` (in full turns). `G` is real and `τ`-odd, so it is a section of the real line bundle `ℒ` with
  `w_1(ℒ)(m + s·\tfrac14\mathbf 1) = s \bmod 2`. Every hole content `c_j` is also a `τ`-odd real section, vanishing transversally exactly on
  the hole wall `Y_j = \{σ_j^4 = −1\}`. Hence
  > **`[Z(G)] = [Y_j] = \mathrm{PD}\,w_1(ℒ)` in `H_{n_1−1}(\bar X; ℤ/2)`, for every `j`:**

  the wall of §8 is homologous to the hole wall of any single point.
- **`H` is a function with poles at the holes** `[P]`. Since `n_1` is odd, `∏_jc_j` is `τ`-odd and `H = G/(−\tfrac{i^{n_1}}8∏c_j)` is
  `τ`-invariant (Θ64.3): a genuine function on `\bar X`, real up to `i^{n_1}`, with simple poles along the hole walls (residues = the
  deep-hole values of H2). So `Z(G) = Z(H)` off the hole walls, and `Z(H) ∪ ⋃_jY_j` bounds `\{i^{n_1}H > 0\}`. A generic path from `C` to
  `τC` in the class `m + \tfrac14\mathbf 1` crosses the hole walls `Σ_j(4m_j + 1) ≡ n_1 ≡ 1 \pmod 2` times, each a sign flip through `∞`, so it
  crosses `Z(H)` an odd number of times. **The forced zeros of the
  certificate are the hole walls, pushed off the holes by the four-hole sum.**
- **The Gray clock** `[P]`, `[M]`. The parity bits `p_h = N_h \bmod 2` of the two diagonals (Θ66) obey `τ: (p_1, p_3) ↦ (1 + p_3, p_1)`, a
  4-cycle: Gray-coded, `(0,0) → (1,0) → (1,1) → (0,1)` is a `ℤ/4` counter which the quarter turn advances by one and each hole-wall crossing
  moves by `±1`. It is the discrete shadow of `w_1`, and it fixes the four signs of `ρ(h) = (−i)^{n_1}(−1)^{N_h}T_h`.
- **The tower of twists** `[P]`. With Θ70's parity components `Φ(σ) = Σ_ρσ^ρΦ_ρ(σ^2)`, `τ`-oddness gives
  `Φ_ρ(−s) = −(−1)^{|ρ|/2}Φ_ρ(s)`: components with `|ρ| ≡ 0 \pmod 4` carry the twist one level down, as sections odd under the parent
  antipode, whose walls are the parent holes `s = ±i` (zeros of `s + s^{−1}`); one more fold and the group is trivial. **Twisting group
  `ℤ/4 → ℤ/2 → 1`, walls `μ_8 ∖ μ_4 → \{±i\} → \{−1\}`**: the fold forgets the twist in two steps.

*The prize is not proved.*

### H5. Dynamics: the rotation pencil, the fold onto the holes, the two ends of the Galois filtration `[P]` / `[M]`

- **Rotation pencil** `[P]`, `[M]`. Along the rigid rotation `X ↦ e^{iφ}X`, `H` is `τ`-invariant, hence a function of `w = e^{4iφ}`, and
  from `Φ(e^{iφ}σ) = Σ_dc_de^{idφ}` (`d ≡ 2 \bmod 4`, `|d| ≤ 2n_1`):
  > **`H(e^{iφ}X) = N(w)\big/∏_j(1 + σ_j^4w)`,  `\deg N ≤ n_1`:**

  a real rational function of degree `≤ n_1` on `|w| = 1` whose poles are the `n_1` hole crossings of one quarter turn (all `n_1` of them
  when no deep-hole value vanishes). Its zeros on the
  circle are odd in number and at most `n_1` (observed `3, 5, 7` for `n_1 = 5, …, 11` `[M]`); they interlace with the poles only when all
  residues have one sign (a Pick-type condition), which fails in general `[M]`. On the admissible grid `w ∈ μ_{n/8}` (the `n/8` rigid
  rotations inside the class, the dimension of `L`), the poles `−σ_j^{−4}` are primitive `n/2`-th roots, never on the grid; Θ77.4's top
  harmonic is the leading coefficient of `N`. **An accident of the rotation family is a zero of `N` on `μ_{n/8}`; the holes are its poles.**
- **The fold lands on the holes** `[P]`. `σ_j^{n/4} = ζ_8^{k_j} ∈ \{ζ_8, −ζ_8\}`: after `\log_2 n − 2` squarings every admissible point sits
  on an **own-class hole**, which one decided by the label `b_j = (k_j − 1)/4 \bmod 2` (two points share a label iff `d_{jl} ≥ 3`). The
  admissible circle is the fibre `\{σ^{n/2} = i\}` over the parent hole `i`; the own-class holes are the same fibre at the base rung
  `n = 4`, `\{σ^2 = i\}`, and the conjugate-class holes `\{σ^2 = −i\}` the fibre of the other class. Conversely the admissible points are
  holes of level `n`, `σ^n = −1`. The four-hole law compares the configuration at the top rung with its own image at the bottom rung.
- **Top bits, bottom bits** `[P]`. In `k ∈ ℤ/2n` the hole-bounded arc containing `σ` (`\mathrm{round}(2k/n) \bmod 4`) is read off the top
  bits (archimedean position), the label off bit `2` (`2`-adic fold target). Filter the class's Galois group by `G_j = \{u ≡ 1 \bmod 2^j\}`:
  `G_j` fixes the lowest `j` bits. The last two steps are `G_{M−1} = \{u ≡ 1 \bmod n/2\} = ⟨τ⟩ ⊃ G_M = ⟨τ^2⟩`, `τ = ×(1 + n/2)`: they move
  only the top two bits (`τ`: arc `+1`; `τ^2`: the antipode, arc `+2`) and fix the label. The first step, `×5` modulo `G_3`, flips every
  label (`ζ_8 ↔ −ζ_8`; on the holes it is the antipode `h ↦ h^5 = −h`) and scrambles the top. **The hole square is seen at both ends of
  the `2`-adic filtration**: by the first step (which hole a point folds onto) and by the last two (which arc between holes it lies in).
  `[D]`: the quarter turn lives at the bottom of the ramification filtration and acts only on the archimedean position; the label is
  purely `2`-adic.

*The prize is not proved.*

### H6. Trigonometry and energy: light speed, rapidities, silver points, a pure power of `2` `[P]` / `[M]`

- **Rapidities** `[P]`. `\mathrm{artanh}(\cos x) = \log|\cot\tfrac x2|`, so Θ66's hole energy is
  > **`E_h = \tfrac12Σ_j\mathrm{artanh}\big(\cos(θ_j − φ_h)\big)`:**

  half the total rapidity of the projections of the points on the hole's diameter, light speed = radius; a point at a hole has infinite
  rapidity (the Cayley coordinate is the tanh of half the rapidity; the Gudermannian). Per point, with `β_1 = \cos(θ − \tfrac π4)`,
  `β_3 = \cos(θ − \tfrac{3π}4)` (`β_1^2 + β_3^2 = 1`) and `(a, b) = (\mathrm{artanh}\,β_1, \mathrm{artanh}\,β_3)`:
  **`a − b = 2\,\mathrm{artanh}(y/\sqrt2)`, `a + b = −2\,\mathrm{artanh}(z/\sqrt2)`** (real parts) `[P]`, `[M]`. The two hole diagonals are the
  light-cone axes of the shadow rapidities; on each shadow light speed is the hole shadow `\sqrt2`. Pell multiplication is velocity
  addition, `y_1 ⊕ y_2 = 2(y_1 + y_2)/(2 + y_1y_2)`, and **the Pell pole is the relativistic sum `v_0 = ⊕_jy_j`** `[P]`, `[M]` (the Lucas lane's
  reading, used in §14.3). The parities `N_h` (Θ64.1) are the imaginary parts: the number of points with positive velocity along the
  neighbouring diagonal, that of `ih`.
- **Silver points** `[P]`. In the centre chart `t = \tan(θ/2)` (the Cayley chart from the `2`-adic centre `1`, at `t = 0`) the mirrors `μ_4` are the rational
  points `\{0, 1, ∞, −1\}` and the holes are **`±(\sqrt2 ± 1)`, the norm-`(−1)` units of `ℤ[\sqrt2]`**: own-class `\{\sqrt2 − 1, −\sqrt2 − 1\}`
  (roots of `t^2 + 2t − 1`), conjugate-class `\{1 ± \sqrt2\}` (roots of `t^2 − 2t − 1`). Antipodal holes are Pell conjugates (`t ↦ −1/t` is
  `\sqrt2 ↦ −\sqrt2`, i.e. `×5`). The doubling `t ↦ 2t/(1 − t^2)` sends the four holes to `±1` (because `(1 + \sqrt2) − (\sqrt2 − 1) = 2`), then
  to `∞`, then to `0`: the fold `hole → ±i → −1 → 1` in silver arithmetic.
- **The hole content is a pure power of `2`** `[P]`, `[M]` (`n = 64`, seven points: `\log_2|N| = 28`). `σ^4` is a primitive `n/2`-th root
  and `N_{ℚ(ζ_{n/2})/ℚ}(1 + ζ_{n/2}) = Φ_{n/2}(−1) = 2`, so `N_{K/ℚ}(c_j) = ±16` and **`N(∏_jc_j) = ±2^{4n_1}`**: an `\{2, ∞\}`-unit. Its archimedean
  energy over the Galois orbit equals its `2`-adic depth `4n_1` (Θ71.5), and it carries no odd prime; the `ρ(h)` are units. In the one budget
  of §1, with `v_π(G) = 4n_1 − 3n + v_π(H)` (Θ71.5), **every odd-prime accident and all the depth not carried by the hole content and the
  normalising `8` live in `H`**, i.e. in the characters of H1 weighted by unit holonomies.
- **Isolation scale.** A Galois conjugate with a point at angle `π/n` from a hole gives that hole a rapidity `≈ \log(2n/π)`: §6's factor
  `2n/π`, now a rapidity.

*The prize is not proved.*

### H7. The hole is the Fresnel phase `[P]` / `[D]`

- **The Gauss sum is a two-hole sum** `[P]`, `[M]` (`N ≤ 12`). With `h = ζ_8`, **`Σ_{j<N}e^{2πij^2/N} = \sqrt{N/2}\,(h + τ^{−N}h)`**. Its
  only accident, `N ≡ 2 \pmod 4`, is the antipodal hole pair: §7's miniature is literally (MR) on two holes.
- **Reciprocity's constant** *(lit., to verify)*. The Landsberg–Schaar constant `e^{iπ/4}`, the theta multiplier `\sqrt{1/i}` and the
  Fresnel integral `∫e^{iπx^2}dx = ζ_8` are holes. In Weil's form of quadratic reciprocity the local indices of `x^2` are `γ_ℝ = ζ_8`,
  `γ_2 = ζ_8^{−1}`, `γ_p = 1` (`p` odd), with product `1` *(Weil 1964)*: the hole is the phase exchanged between the infinite place and the
  place `2`, and the odd places do not see it. This matches §1 (`2` is the prime of the fold) and H6 (the hole content is invisible to odd
  primes).
- **Two Fourier analyses on the hole square** `[P]`. The holes form a torsor for `ℤ/4` (the quarter turn: frequencies `f`, §11.3) and for
  `(ℤ/8)^× ≅ (ℤ/2)^2` (Galois: `χ_0, χ_{−4}, χ_8, χ_{−8}`, the Pell signs of Θ71.1). The change of basis is given by the Gauss sums of
  conductor `8`: `ζ_8^r = \tfrac{\sqrt2}2(χ_8(r) + iχ_{−8}(r))`, `Σ_hχ_8(h)h = 2\sqrt2 = G(χ_8)`, `Σ_hχ_{−8}(h)h = 2\sqrt2\,i = G(χ_{−8})`. Even
  frequencies go to the imprimitive characters and odd ones to the primitive characters. The Pell constants `\sqrt2`, `i\sqrt2` are signed
  sums over the hole square, and the certificate (H1) pairs a `ℤ/4`-graded prefactor with a `(ℤ/2)^2`-graded holonomy.

*The prize is not proved.*

### H8. What the holes are, and what this block adds

| question | answer | where |
|---|---|---|
| geometry | the four filled configurations `X ∪ \{h\}`; the light-cone axes of the shadow rapidities | H1, H6 |
| topology | the forced wall: `[Z(G)] = [Y_j] = \mathrm{PD}\,w_1`; the poles of the `τ`-invariant `H`; a Gray-coded `ℤ/4` clock | H4 |
| energy | an `\{2, ∞\}`-unit of depth `4n_1`; rapidities `\mathrm{artanh}\cos`; every odd prime is in `H` | H6 |
| rungs and folds | admissible points fold onto own-class holes; holes = admissible points of the base rung; twists `ℤ/4 → ℤ/2 → 1` | H4, H5 |
| dynamics | the poles of the rotation pencil; the first and last steps of the Galois filtration | H5 |
| trigonometry | four half-angle sines and `\cos 2φ_h = 0` (`Φ_3 ≡ 0`); silver units; the Fresnel and Weil phase | H3, H6, H7 |

**New here, unbanked:** the `P_1, P_3` closed form of the corners and their independence of `P_2` and `n_1`; corners = `U(n_1 + 1)`-character
`s_{(2,1,0,…,0,−1)}` of the hole-filled configuration, with branching through the pair correlation and the hook; the deep-hole factor as
the same character, equal at the four holes (Θ18.4 in character form) and the hole-wall witness; the geometric proof of `Φ_3 ≡ 0`; the
line-bundle form of the wall; the Gray clock; the tower of twists; the rotation pencil; the two ends of the filtration; the silver points;
the `\{2, ∞\}`-unit; the Gauss sum as a two-hole sum.

**Directions** `[C]`. (i) A Cauchy/Littlewood-type identity for `Σ_hχ_{−4}(h)s_μ(X ∪ \{h\})∏_j(…)` that writes `G` as a single character sum:
the receded face (Θ18.1) and the corners are both characters, the holonomy is a product, and branching is the only gluing used so far.
(ii) The hole-wall witness on the charged types of Θ77.5: show that `\mathrm{Im}\,s_{μ'}` of the rest cannot vanish identically on every
hole slice of every moving coordinate unless a merge or a hole-locked cluster is present (at `n_1 = 5` this is `e_4 = 1`, a charged
relation). (iii) The Pick condition for the rotation pencil, which would locate its zeros between consecutive hole crossings.

**Unchanged:** Θ115's (α), (β), (γ) are the residue; nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 15. Option (iii) of the polar lemma is never enough: the quarter-turn sign argument `[P]`

**15.1 The τ-odd product.** `Q_1∘τ = Q̃_1` and `Q_1∘τ² = −Q_1` give `(Q_1Q̃_1)∘τ = −Q_1Q̃_1`. With `G` and the hole contents `c_j`, the product
`Q_1Q̃_1` is a third real `τ`-odd section of the quarter-turn line bundle `ℒ` on `𝕋^{n_1}/τ` (H4). Its sign-change locus is its `ℤ/2`-cycle,
Poincaré dual to `w_1(ℒ) ≠ 0`, and so homologous to the wall `Z(G)` and to every hole wall. On a quarter-turn-stable component of an
admissible type's coset, `Q_1Q̃_1 ≢ 0` (Θ57). So there are hypersurfaces `Σ` across which it changes sign, i.e. along which the
vanishing orders `o_1 = \mathrm{ord}_ΣQ_1` and `o_2 = \mathrm{ord}_ΣQ̃_1` have odd sum.

**15.2 The order count.** Write `A_1 := α^y a` and `A_2 := α^z ã`. Along `Σ` the terms of `G = (B/2)Q_1Q̃_1 + A_1Q̃_1 + A_2Q_1` have orders
`≥ o_1 + o_2`, `\mathrm{ord}A_1 + o_2` and `\mathrm{ord}A_2 + o_1`. If neither `A_1` nor `A_2` vanished on `Σ`, the last two would have the distinct
orders `o_2 ≠ o_1`, both below `o_1 + o_2`, and the lowest order would be attained once. Hence:

> **For an accident type, every hypersurface across which `Q_1Q̃_1` changes sign lies in the polar locus of one shadow, and on it that
> shadow's skewness vanishes (i) or it sits on the double-hole set `a = b = 0` (ii).** Such hypersurfaces exist by 15.1.

Applying `τ` to a hypersurface where only `Q̃_1` changes sign gives one where `Q_1` changes sign and `Q̃_1 ≠ 0`. So option (iii) can
never cover the polar locus, and every accident needs (i) or (ii). The common zeros of the two pole functions where both change sign
are invisible to `Q_1Q̃_1` and play no role.

**15.3 One statement, two witnesses.** The `τ`-invariant ratios `H = G/(−\tfrac{i^{n_1}}8∏_jc_j)` (H4) and
`s = G/(Q_1Q̃_1) = B/2 + α^ya/Q_1 + α^zã/Q̃_1` (13.3) have poles on the hole walls and on the polar locus respectively. Each denominator is a
section of `ℒ`, so topology forces these poles to exist. An accident type must cancel every forced pole of both. For `H` the residue is the
deep-hole character (H2). For `s`, cancellation is (i) or (ii). The two exceptional sets meet in the double-hole set, a second point
reaching a hole. (Framing from H2 and H4.)

**15.4 Reading** `[C]`. (MR) becomes one statement about a forced divisor. On an admissible coset, the sign-change hypersurfaces of the
`τ`-odd function `Q_1Q̃_1` are never all contained in the zero-skewness or double-hole hypersurfaces of the shadows. In (i) the polar
locus collapses onto the skewness. In (ii) a second point reaches a hole together with the first. *The prize is not proved.*

## 16. The Pell plane: the wrapped picture, the certificate as bilinear interpolation over the hole square, and a sign criterion `[P]` / `[C]`

*Convention Θ0. For each shadow, `t := √2·a/b = \tanh(ℓ/2)`, `ℓ` the log-holonomy (`𝔲 = e^ℓ = L_+/L_−`). A configuration is the point
`p_C = (t_y, t_z)` of `ℝℙ^1 × ℝℙ^1`: each shadow's real line closed by its point at infinity. The identities below were checked
numerically.*

**16.1 The deck group acts linearly** `[P]`. The quarter turn is the rotation `(t_y, t_z) ↦ (t_z, −t_y)` and the inversion the reflection
`(t_y, t_z) ↦ (t_y, −t_z)`. Both follow from: the `z`-shadow of `τC` is minus the `y`-shadow of `C`, and `w(−x) = 1/w(x)`. In holonomy coordinates
the quarter turn is `(𝔲_y, 𝔲_z) ↦ (𝔲_z, 1/𝔲_y)`; in log coordinates it is a rotation by `90°`.

**16.2 The hole square and the arms** `[P]`.
- A point at a hole sends `p_C` to a corner of the square `[−1, 1]²`: `ζ_8 ↦ (−1, 1)`, `ζ_8^3 ↦ (1, 1)`, `ζ_8^5 ↦ (1, −1)`, `ζ_8^7 ↦ (−1, −1)`.
- The two shadows have opposite Pell types (Θ88.3), so exactly one of `|t_y|`, `|t_z|` exceeds `1`. So `p_C` lies in the horizontal arms
  `\{|t_y| > 1 ≥ |t_z|\}` or the vertical arms `\{|t_z| > 1 ≥ |t_y|\}`, and these meet only at the corners.
- Passing from one kind of arm to the other means passing a corner, i.e. a point crossing a hole. The quarter turn exchanges the two
  kinds of arm, so a path from `C` to `τC` passes corners an odd number of times (H4's forced hole crossing, in the plane).
- The origin (`a = ã = 0`, both Pell poles at infinity) lies inside the square; there the accident reduces to `|P_1| = 1`, which is
  excluded (Θ110.4).

**16.3 The certificate is bilinear interpolation over the hole square** `[P]`.
- `Q_1 = (b/√2)(e_1t + √2)` and `F = (b/√2)(αt + √2β)`, hence
  > **`G = \tfrac12\,b\tilde b\;Γ(p_C)`, with `Γ(t_y, t_z) = Ξ_2t_yt_z + √2(At_y + Ãt_z) + B` and `B := 2(β + β̃)`,**

  the corner form in Pell-ratio coordinates. Equivalently `Γ = (αt_y + √2β)(ẽ_1t_z + √2) + (α̃t_z + √2β̃)(e_1t_y + √2)`.
- `Γ` is bilinear, so it is fixed by its four values at the corners. Since `b(1 + st) = L_s`, interpolating over `[−1, 1]²` gives
  `G = \tfrac18Σ_{s_y, s_z = ±1}Γ(s_y, s_z)\,L_{s_y}(y)L_{s_z}(z)`.
- So **the four-hole law is bilinear interpolation over the hole square.** The corner values are the four hole weights, and the Pell
  product form (Θ16) is this identity.
- The corner values are the Fourier transform on the square of `(B, √2A, √2Ã, Ξ_2)`: their sum is `4B`, their `s_y`-, `s_z`- and
  `s_ys_z`-weighted sums are `4√2A`, `4√2Ã` and `4Ξ_2`.

**16.4 The accident hyperbola** `[P]`.
- By 13.3, `Ξ_2Γ = (Ξ_2t_y + √2Ã)(Ξ_2t_z + √2A) − 2α^yα^z`. So the zero set of `Γ` is the rectangular hyperbola
  `(t_y − c_y)(t_z − c_z) = 2α^yα^z/Ξ_2²` with centre `c = −(√2/Ξ_2)(Ã, A)`.
- It degenerates to a cross exactly when a skewness vanishes. It separates the corners of positive weight from those of negative weight.
- It always passes through `P_∞ = (−√2/e_1^y, −√2/e_1^z)`, where both rapidities are infinite (the polar lines of §14), and through
  `P_0 = (−√2β^y/α^y, −√2β^z/α^z)`, where both vanish.
- **An accident is the configuration's Pell point lying on its own hyperbola.** The quarter turn rotates point and hyperbola together
  and flips the sign of the area.

**16.5 Sign criterion** `[P]`.
- In a horizontal arm, `Γ(p_C) = \tfrac12[(1 + t_y)Γ(1, t_z) + (1 − t_y)Γ(−1, t_z)]`. For `|t_z| ≤ 1`, each side value `Γ(±1, t_z)` is a convex
  combination of that side's two corner values.
- If the corner values on the side `t_y = 1` and those on `t_y = −1` have opposite signs, this linear function of `t_y` vanishes inside
  `(−1, 1)`, so `G(C) ≠ 0` for `|t_y| > 1`. The same holds in the vertical arms with the sides `t_z = ±1`.
- An accident therefore needs the two sides facing its arm to carry weights of the same sign. The point then lies beyond the weaker side,
  at `t = (g_+ + g_−)/(g_− − g_+)` with `g_±` the side values.
- In Fourier terms, a configuration in a horizontal arm is safe when the dipole `√2A` dominates, and one in a vertical arm when `√2Ã`
  does. The quarter turn exchanges the two cases.

**16.6 Reading** `[C]`.
- The point is built from the whole odd spectrum, through the holonomies. The hyperbola is built from low moments only: the corner
  weights depend only on `P_1` and `P_3` (H1).
- An accident is the full spectrum landing, along a whole coset, on the curve drawn by two moments. It passes the corners exactly where
  the hyperbola does (the deep-hole condition, H2) and crosses the polar lines only where they are absorbed (§14–15).
- By the witness principle, (Core₂) for a type follows from one configuration of its coset whose Pell point lies in an arm with
  opposite-sign facing sides.
- Conjecture: such a configuration exists on every admissible coset. The quarter turn forces the point through both kinds of arm, and
  the facing dipole is the lever.

The geometry is a square, a rotation and a hyperbola. *The prize is not proved.*

---

## H (continued). Positivity at the archimedean places: the energy plane, the tropical cross and the edge law `[P]` / `[M]` / `[C]` (2026-10-06)

*Continues H1–H8, after §§15–16, and uses §16's Pell plane. Notation as in H: `E_h = \tfrac12Σ_j\mathrm{artanh}\cos(θ_j − φ_h)` (H6),
`T_h = ∏_j|\tan\tfrac{θ_j − φ_h}2| = e^{−2E_h}`, `T_{−h} = 1/T_h`, `𝔇 = P_1^2 − \bar P_1δ` (H1). The mechanism comes first and is general.
`[M]` items are evidence only, from scratch runs that are not committed.*

### H9. Positivity: one corner wins at some embedding `[P]` / `[C]`

**H9.1 Two places, one principle** `[P]`.
- `G(σ) ≠ 0` iff `G` is nonzero at one embedding of `K`, since the conjugates are `G(σ^u)`, `u ∈ (ℤ/2n)^×`.
- At the place `2`, the four-hole sum is nonzero when one term has strictly the least valuation (the tie-free valuation, main draft
  §§96–97, L11).
- At an archimedean place, it is nonzero when one term's modulus exceeds the sum of the other three (triangle inequality).
- The configuration chooses its place among the `n` embeddings, i.e. among its Galois conjugates. Θ88.4's same-sign witness and §16.5's
  sign criterion are witnesses of the same kind, read at one embedding.

**H9.2 The energy plane** `[P]`. The four terms of `H` have moduli `|W_{h_1}|e^{−2E_1}`, `|W_{h_5}|e^{2E_1}`, `|W_{h_3}|e^{−2E_3}`,
`|W_{h_7}|e^{2E_3}`. Their sizes are therefore set by the four moment weights and by one point of the plane,
> **`𝐄(C) := (E_1, E_3) = Σ_j𝐞(θ_j)`,  `𝐞(θ) := \tfrac12\big(\mathrm{artanh}\cos(θ − \tfrac π4),\ \mathrm{artanh}\cos(θ − \tfrac{3π}4)\big)`:**

a sum of one rapidity vector per point.
- `𝐞(θ)` becomes infinite exactly at the holes, along the four half-axes. At `θ = φ_h + ε`, `𝐞 ≈ \tfrac12\log(2/|ε|)` times the unit vector of
  `h`'s half-axis (`h_1 ↦ +e_1`, `h_3 ↦ +e_3`, `h_5 ↦ −e_1`, `h_7 ↦ −e_3`).
- The quarter turn rotates every vector by `90°`: `𝐞(θ + \tfrac π2) = R𝐞(θ)`, so `𝐄(τC) = R𝐄(C)`.
- The energy plane is the logarithm of §16's square. The shadow rapidities are `(\mathrm{Re}\,ℓ_y, \mathrm{Re}\,ℓ_z) = 2(E_3 − E_1,\ E_1 + E_3)`
  (H6), so the half-axes go to the four corners and the diagonals go to the four lines through the sides. The parities `N_h` (H6) select
  the arm.

**H9.3 The tropical cross** `[P]`.
- In logarithms the four terms are the affine functions `2E_1 + \log|W_{h_5}|`, `−2E_1 + \log|W_{h_1}|`, `2E_3 + \log|W_{h_7}|`,
  `−2E_3 + \log|W_{h_3}|`.
- One term exceeds the sum of the others everywhere except on a neighbourhood, of width at most `\log 3`, of the tropical curve where two of
  these four maxima meet. That curve is four rays along the diagonals of the plane, issuing from a small central box placed by the moment
  weights.
- **Off this thickened cross, one corner dominates the four-hole sum and `G ≠ 0`.**
- Far out along `h`'s half-axis the winning corner is the one of `−h`. If a point `σ_j → h`, its weight `W_{−h} → 4\,\mathrm{Re}(h^2𝔇(X ∖ σ_j))`:
  H2's deep-hole character of the other points.
- In §16's square this is the corner limit of the bilinear interpolation (§16.3). As the Pell point approaches a corner, that corner's
  Lagrange weight `(1 + s_yt_y)(1 + s_zt_z)/4` tends to `1`, the adjacent ones are `O(\text{dist})` and the opposite one is `O(\text{dist}^2)`.

**H9.4 At the place `2` every configuration sits at the centre** `[P]` / `[D]`.
- The holonomies `ρ(h)` are `2`-adic units (Θ71.3). So the four holonomy factors have equal `2`-adic size, and `2`-adically the energy
  point is the origin: inside the central box, where all four terms are comparable.
- The place `2` can never break the four-hole tie through the holonomies. It has to go to the digits of the weights, which is Θ71.5's forced
  eight-term cancellation and the source of every `2`-adic tie (Θ115 (β)).
- The archimedean places spread the Galois orbit across the plane, and a single orbit point off the cross decides (Core₂). **This is why
  positivity is the characteristic-`0` input:** over `𝔽_{97}` and `𝔽_{193}` the same group, holes and tower exist but there is no absolute
  value, and the analogue fails (§1).

**H9.5 Galois reaches the half-axes** `[P]`.
- The Galois group acts simply transitively on the primitive roots. So for each point `σ_j` and each hole `h` there is exactly one embedding
  that places `σ_j` at angle `π/n` past `h`. There `𝐞(θ_j)` has length `\tfrac12\log\cot\tfrac π{2n} ≈ \tfrac12\log\tfrac{2n}π` along `h`'s half-axis.
- The other points are then placed by the Galois-invariant ratios `k_l/k_j \pmod{2n}`. A companion `σ_l = cσ_j^q` (`c^4 = 1`, `q ≡ 1 \bmod 4`,
  `|q|` small) lands at angle `qπ/n` past the hole `c(−1)^{(q−1)/4}h`. Its vector, of length `≈ \tfrac12\log\tfrac{2n}{|q|π}`, lies on that hole's
  half-axis:
  - **same half-axis** (`c(−1)^{(q−1)/4} = 1`): the two vectors add and push further into the corner;
  - **opposite half-axis** (`= −1`, e.g. `σ_j^5`, `σ_j^{−3}`): they cancel to `O(\log|q|)`, a dipole;
  - **adjacent half-axis** (`c = ±i`): their sum runs along a diagonal, onto the cross; for a couple (`q = 1`) exactly onto it.
- Points with no small companion contribute bounded vectors.

**H9.6 Witness, reduction, conjecture.**
- *Witness* `[P]`. If at some embedding the energy point lies off the thickened cross (computed with that embedding's weights), then
  `G ≠ 0` and (Core₂) holds for the configuration. By H9.3 and H9.5 this happens at the embedding isolating `σ_j` whenever both hold:
  - `σ_j` has no cancelling or splitting companion;
  - the deep-hole character of the other points at that embedding is not `O(1/n)`-small against the other weights.
- *Reduction* `[P]`, for `n` large compared with the companion exponents. A companion relation with `|q| ≥ 3` is one-way: the reverse exponent
  `q^{−1} \bmod 2n` is of size comparable to `n`. A cycle of companions would need `∏q ≡ 1 \pmod{n/2}`, impossible once `n/2` exceeds the product,
  except along couples. So following companions ends at a *terminal* point with no companion of `|q| ≥ 3`, and isolating it, the only
  possible balancing companion is a couple partner. **By dominance every configuration is safe unless each terminal point lies in a couple
  or a deep-hole character is small at the isolating embedding.** The residue is the couple: H10.
- *Conjecture* (archimedean positivity) `[C]`. Every admissible configuration has an embedding at which its energy point lies off the
  thickened cross. This is stronger than (Core₂), and its only tie set is the one H10 isolates.

**H9.7 Evidence** `[M]`.
- Every configuration at `n = 32` with the first lift fixed (896 with five points, 512 with seven) has a dominant embedding, with worst
  margins `1.41` and `1.47`.
- Random seven-point configurations at `n = 64, 128, 256` have worst margins `1.6`, `18`, `110`.
- Structured families at `n ≤ 256` (`×5` and `×(−3)` chains, couples with a lone point, a half eighth-turn orbit with a couple and a lone
  point, a charged relation, an arithmetic progression) are always dominated, with margins from `12` to `6·10^5`.
- For the chains, the best embedding is not an isolating one: the orbit leaves the cross through many moderate vectors at once. So the
  conjecture is wider than the isolation mechanism.

*The prize is not proved.*

### H10. The edge law: a couple in two adjacent holes leaves a two-hole law on the other `n_1 − 2` points `[P]` / `[M]` / `[C]`

**H10.1 Couples run along the cross** `[P]`. For a couple `σ_b = iσ_a`, `𝐞(θ_b) = R𝐞(θ_a)`, so the couple contributes `(I + R)𝐞(θ_a)`:
`\sqrt2` times `𝐞(θ_a)` turned by `45°`. When `σ_a` approaches a hole, the couple's vector runs along a diagonal, onto the cross, and the Pell
point goes to a line through a side of §16's square instead of to a corner. Couples are the blind direction of archimedean positivity, as
they are of slicing (Θ5) and of the `2`-adic digits (the near-certificates are couples with a lone point).

**H10.2 The edge residue** `[P]` (H2's identity applied to both members), `[M]`. Let `Y` be the other `n_1 − 2` points and put
`σ_a = he^{iδ}`, `σ_b = ihe^{iδ}`. As `δ → 0` only the corners of `−h` and `−ih` grow, and
> **`H = −\dfrac8δ\,E_h(Y) + O(1)`,  `E_h(Y) := \mathrm{Re}\big(h^2𝔇(Y ∪ \{ih\})\big)\,ρ_Y(−h) + \mathrm{Re}\big(h^2𝔇(Y ∪ \{h\})\big)\,ρ_Y(−ih)`.**

*Derivation.*
- `(−h − σ_a)/(−h + σ_a) = i\cot\tfrac δ2` and `(−h − σ_b)/(−h + σ_b) → i`, so `ρ_X(−h) ≈ −\cot\tfrac δ2\,ρ_Y(−h)`; likewise
  `ρ_X(−ih) ≈ \cot\tfrac δ2\,ρ_Y(−ih)`.
- By H2, `W_{−h}(X) → 4\,\mathrm{Re}(h^2𝔇(Y ∪ \{ih\}))` and `W_{−ih}(X) → −4\,\mathrm{Re}(h^2𝔇(Y ∪ \{h\}))`.

*Reading.*
- **Each member of the couple fills its partner's hole, and each filled character is read from the hole opposite its own member.**
- `E_h` is a two-hole law on `n_1 − 2` points, of the same shape as the four-hole law: characters of hole-filled configurations times unit
  holonomies.
- In §16's square, `E_h` is the leading coefficient of the side value: on the edge, `G` is the linear interpolation of that side's two
  corners (§16.5).
- It is Θ18.5's pole shared by two adjacent holes, in closed form.

**H10.3 Small case** `[P]`. For `n_1 = 3`, `Y` is one point, `𝔇` of two points vanishes and `E_h ≡ 0`: `Φ_3 ≡ 0` once more.

**H10.4 The couple witness** `[P]`, given Θ63/Θ75.
- If a type's coset contains a moving couple, it contains the curves `σ_a = he^{iδ}`, `σ_b = iσ_a` approaching the couple's hole slice.
- Near the slice `c_ac_b = O(δ^2)`, so `G = −\tfrac{i^{n_1}}8∏c·H ≈ \mathrm{const}·δ·E_h(Y)∏_{Y}c`.
- If `E_h` of the other points is nonzero at one point of that slice where no other point sits at a hole, then `G ≢ 0` on the coset, and
  the type is not an accident.

This is the twin of H2's hole-wall witness, one level down.

**H10.5 The descent** `[C]`.
- Positivity (H9) reduces every configuration to its terminal points. Terminal points in couples reduce, along the couple's edge, to the
  two-hole law `E_h` on `n_1 − 2` points (H10.2).
- `E_h` is again characters times unit holonomies, so the same isolation applies one level down, with two holes instead of four, and its own
  couples peel off two more points.
- Because `n_1` is odd and admissible configurations are free (§2), the peeling cannot consume every point: a lone point remains at every
  level.
- In this language the residue of (MR) is: **the edge laws never vanish identically along every couple slice of an admissible coset, at
  every level of the peeling.**
- At `n_1 = 3` every corner and edge residue vanishes identically (H3, H10.3), so the induction starts from `n_1 = 5` (main draft §4).
- Not proved: that some level always offers a nonvanishing corner or edge.

**H10.6 Evidence** `[M]`.
- `δ·H/(−8E_h) = 1 − O(δ)` for `n_1 = 5, 7, 9` and for `h = ζ_8, ζ_8^3`. At `δ = 10^{−3}, 10^{−4}, 10^{−5}` the ratio lies in `[0.88, 1.003]`,
  `[0.988, 1.0001]` and `[0.9988, 1.00001]`.
- At an embedding isolating a couple member at `n = 1024` (a couple and five random points, four trials), the two large corners match
  `(8n/π)` times the moduli of the two terms of `E_h` to within `3\%`, and the other two corners are `O(1)`.

*The prize is not proved.*

### H11. The amphitheater: rows of the `2`-adic tree, the seating lattice, the silver staggering, the octave spiral `[P]` / `[M]` / `[C]`

*The picture: observers seated so that each sees its antipode, and the corner, past the heads in front. Every item below is a statement
about the energy point of H9 and the embeddings that move it. `[M]` items are evidence only.*

**H11.1 The rows** `[P]`.
- Seat row `m` with the primitive `2^m`-th roots of unity. Each row sits exactly in the gaps of all lower rows, and one fold removes the top
  row: an octave.
- The admissible observers sit in the top row (primitive `2n`-th roots). An observer's sightline to its antipode is the diameter at angle
  `πk/n`, `k` odd. It passes between all heads of all lower rows, with clearance exactly `π/n` from the row just below.
- The holes are the heads of row `3`. The reading `ρ(h)` records, for each observer–antipode pair, on which side (the parity `N_h`) and how
  closely (the rapidity, H6) its sightline passes the hole's head. An admissible observer never sits exactly behind a hole, since holes are a
  different row (§11.4).
- After `\log_2n − 2` folds every observer lands on an own-class hole (H5): the holes are where the top row is seated, `\log_2n − 2` octaves
  down.

**H11.2 The seating lattice** `[P]`.
- Put `σ_j` at hole-distance `tπ/n` by an embedding (`t` odd, `|t| < n/4`; one embedding per `(j, t, \text{hole})`, by transitivity).
- Every other observer `σ_l` then sits at hole-distance `‖t\,r_{jl}‖\,π/n`, where `r_{jl} := k_lk_j^{−1} \bmod 2n` (Galois-invariant) and `‖x‖` is the
  distance from `x` to `(n/2)ℤ`. Indeed `u k_l ≡ (n/4 + t)\,r_{jl} = (n/4)r_{jl} + t\,r_{jl}`, and `(n/4)r_{jl}` is a hole position.
- So the pair `(j, l)` is described by the lattice
  > **`Λ_{jl} = \{(t, s) ∈ ℤ^2 : s ≡ t\,r_{jl} \pmod{n/2}\}`,  covolume `n/2`,  `(t, s) ∈ Λ_{jl} ⟺ σ_l^{\,t} = c\,σ_j^{\,s}` with `c^4 = 1`**

  (from `s k_j ≡ t k_l \pmod{n/2}`, i.e. `σ_j^{4s} = σ_l^{4t}`).
- **A head blocks `j`'s view only from a short vector**: `l` is as close to a hole as `j` when `|s| ≲ |t|`. That is a root relation
  `σ_l^t = cσ_j^s` with `|s| ≤ |t|`, which is the shape of Θ21's blocking relations. H9.5's companions are the row `t = 1`.
- By Minkowski every `Λ_{jl}` has a nonzero vector with `|t|, |s| ≤ \sqrt{n/2}`. Heads in line always exist at the scale `\sqrt n`; the question
  is only whether one exists at small scale.

**H11.3 The staggering law and the silver ratio** `[P]`, `[P]`/lit.
- The short vectors of `Λ_{jl}` are the continued-fraction convergents of `r_{jl}/(n/2)`, and a small partial quotient is a head in line. If
  all partial quotients are at most `K`, every nonzero vector with `t ≢ 0 \pmod{n/2}` has `|t|·|s| ≥ (n/2)/(K + 2)`: the rows are staggered.
- The best possible staggering constants are the Hurwitz–Markov ones: `\sqrt5` for the golden ratio `[1; 1, 1, …]`, then `\sqrt8` for the silver
  ratio `[2; 2, 2, …]` *(Hurwitz 1891, Markov; lit., to verify)*.
- `\sqrt8 = 2\sqrt2 = |G(χ_8)|` (H7). In the centre chart the holes are the silver units `±(\sqrt2 ± 1)` (H6), and conductor `8` is the hole row.
  **The second-best staggering law of all lives at the holes.**
- The Pell numbers are the silver convergents. The hole aisle in the centre chart has slope `\tan\tfrac π8 = \sqrt2 − 1 = [0; 2, 2, …]`, and the
  lattice seats nearest to it are `(P_{k+1}, P_k)`.
  - Consecutive Pell numbers are coprime, so in Euclid's orchard every one of these seats is visible from the stage.
  - Their distances to the aisle shrink by the factor `δ_S = 1 + \sqrt2` per row, alternating sides.
  - The Pell boost `t ↦ δ_S^2t` of the centre chart fixes the mirrors `±1` and sends hole `ζ_8 ↦ ζ_8^3` and `ζ_8^7 ↦ ζ_8^5`. Its orbit through
    `ζ_8` has Cayley coordinates `(1 + \sqrt2)^{2k+1} = H_{2k+1} + P_{2k+1}\sqrt2`: rows of observers converging to `−1`.

**H11.4 The view is the vector sum, not the head count** `[P]` / `[M]`.
- What decides is the energy point (H9.2), the vector sum of all observers' rapidity vectors.
  - An observer at angular distance `δ ≤ π/4` from its nearest hole contributes `\tfrac12\log\cot\tfrac δ2` along that hole's half-axis, and at
    most `\tfrac12\mathrm{artanh}\tfrac1{\sqrt2} = \tfrac12\log(1 + \sqrt2)` along the other axis (the silver ratio again: an observer midway
    between two holes contributes `\tfrac12\log δ_S` to each axis).
  - Near observers (on short vectors of their lattices) contribute long vectors; far observers contribute bounded ones.
- *Crude sufficient condition* `[P]`. If at the embedding `(j, t)` every other observer is at hole-distance `≥ Dπ/n`, then the margin of the
  winning corner is at least `\tfrac12\log\cot\tfrac{tπ}{2n} − (n_1 − 1)\big(\tfrac12\log^+\cot\tfrac{Dπ}{2n} + \tfrac12\log δ_S\big) − \tfrac12\log(3w)`, with `w` the
  ratio of the largest weight to the winning one. This needs `n ≫ C^{n_1}`, the relation-free threshold.
- The crude bound is honest but weak. It adds the far observers' vectors without their directions, and for seven points at `n ≤ 256` it
  predicts no margin, while the best true log-margins are at least `2.66` (`n = 128`) and `4.98` (`n = 256`). **The far observers point in different directions and largely cancel, so the
  operative quantity is the vector sum itself.** A "crowd lemma" (the far observers' vectors do not conspire along the Galois orbit) is an
  equidistribution statement on the type's coset (Θ61, Θ97) and is not proved.
- *Evidence* `[M]`, with the weights switched off (all `|W_h| = 1`, pure geometry):
  - Across the `n` embeddings, the pure-geometry margin correlates with the true margin: median `0.76` at `n = 128`, `0.83` at `n = 256`
    (forty random seven-point configurations each).
  - **The embedding with the best pure-geometry margin is dominant for the true four-hole sum in every case**: log-margin `≥ 1.82` and
    `≥ 2.90`.
  - In the structured families (`×5` and `×(−3)` chains, three couples with a lone point, a half eighth-turn orbit with a couple and a lone
    point, an arithmetic progression; `n = 128, 256`) the same holds, log-margin `≥ 2.04`. Correlations there range from `0.15` to `0.94`:
    the weights matter more for lockstep chains but never overturn the geometric choice.
  - So the amphitheater's geometry alone picks a winning seat, and the moment weights act as a bounded perturbation.

**H11.5 The octave spiral** `[P]`.
- The golden and silver spirals grow by `φ` and `δ_S` per quarter turn. The octave spiral is `(1 + i)^k`: it grows by `2` per quarter turn
  (`(1 + i)^2 = 2i`), and its first eighth turn is the hole direction, `1 + i = \sqrt2\,ζ_8`.
- `1 + i` is the prime above `2`. Along the spiral `|(1 + i)^k|_∞ = 2^{k/2}` and `|(1 + i)^k|_2 = 2^{−k/2}`, so `|·|_∞|·|_2 = 1`: the product
  formula, drawn as a curve.
- In the amphitheater, one octave (`n ↦ 2n`) lets an observer be seated twice as close to a hole. Its rapidity grows by `\tfrac12\log2`, and the
  winning corner's term doubles, before the crowd. The quarter turn rotates the energy plane by `90°`. A silver row is gained every
  `\log_2(1 + \sqrt2) ≈ 1.27` octaves.

**H11.6 Reading and conjecture** `[C]`.
- *The amphitheater conjecture*: every admissible configuration has a seat (an embedding) from which one corner is seen unobstructed, i.e.
  its energy point lies off the thickened cross (H9).
- Heads can block only along short vectors of the seating lattices, which are root relations `σ_l^t = cσ_j^s` with `|s| ≤ |t|`. Couples
  (H10) are the one arrangement in which two heads share a view.
- In one sentence: **relation-free configurations are well-staggered amphitheaters, structured types are amphitheaters with heads in
  line, and couples are two heads sharing one view.**
- Open: the crowd lemma of H11.4, and the couple descent of H10.5.

*The prize is not proved.*

---

## 17. The octave tree: the smooth domain is the backward orbit of the hole axis `[P]` / `[D]`

**17.1 The octave is a double wrapping** `[P]`. The octave `σ ↦ σ²` wraps the circle twice around itself. On each shadow it is the
Lucas–Lehmer map `y ↦ y² − 2`, which folds `[−2, 2]` in half at `0`: `±y` coincide, both ends go to `2`, the middle to `−2`.

**17.2 The smooth domain is the backward orbit of the holes** `[P]`. Let `σ = ζ_{2n}^k` with `n = 2^M` and `k ≡ 1 (mod 4)`. Then
`σ^{n/4} = ζ_8^k ∈ \{ζ_8, ζ_8^5\}`: after `M − 2` octaves every admissible point sits on the hole axis through `ζ_8` and `ζ_8^5`.
- The admissible positions are the top leaves of the binary tree rooted at that axis: the `16`th roots over the holes, then the `32`nd,
  and so on. The binary digits of `k` are the address.
- The quarter turn maps this tree onto the tree over the other axis `\{ζ_8^3, ζ_8^7\}`.
- At the bottom there are two outcomes. If all points land on one hole, the value is the explicit nonzero integer of Θ62.2 and the Pell
  point is at a corner (§16.2). If the points land on both holes, they merge at the light cone, `G = 0`, and the configuration sits on the
  double-hole set, where holes and poles coincide.

**17.3 The holes climb as the configuration descends** `[P]`. In the coordinates of `C`, the holes of `C^{2^j}` are the primitive
`2^{j+3}`-th roots of unity. So the hole square of each octave is the preimage of the hole square one octave below.

**17.4 Each octave is a norm** `[P]`.
- Graeffe's identity, `P_C(Y)P_C(−Y) = (−1)^{n_1}P_{C²}(Y² − 2)`, gives `L_±(C²) = ±P_C(c)P_C(−c)` with `c² = 2 ± √2`. So the folded
  configuration's Pell coordinates are the original's Pell norms at the two conjugate levels above, `2\cos(π/8)` and `2\cos(3π/8)`. Checked
  numerically.
- In pictures, each octave wraps the two conjugate Pell planes of a level into the single Pell plane one octave down.
- In arithmetic, the octave is the norm map of the quadratic extension `c_{2m}² = 2 + c_m`, whose involution is the eighth turn (§97.2).

**17.5 The certificate unwraps the same way** `[P]`. At each rung `Z = E + c·O` is two-sheeted over the rung below, and it vanishes only if
both sheets vanish there (§97.2). Unwrapping every octave down to the hole level splits `Z` into `n/8` integer leaves (L16–L17): its
coordinates in the nested-radical basis, equivalent to the reduced imbalance vector. An accident is every leaf of the octave tree vanishing.

**17.6 Reading** `[D]`.
- The configuration descends the tree to the hole axis, where its value is either explicitly nonzero or a merge.
- The leaves record that descent. The Pell plane of each octave is the wrapping of the two planes above it.
- The core says that a descent from an admissible top cannot make every leaf cancel. This is the `2`-adic face (β) of Θ115, seen as the
  octave tree.

*The prize is not proved.*

## 18. Parking a point at a hole: the certificate becomes one character with a single leading monomial `[P]` / `[C]`

**18.1 Parking removes the parity kill** `[P]` (H2; checked numerically, the ratio is exactly `4`). On a positive-dimensional coset some
point `σ_j` moves, and it meets every one of its hole walls (H2). With `σ_j = h` and `X'` the remaining points,
> **`G = 4\,i^{n_1+1}\,\mathrm{Im}\,s_{μ'}(X')\,∏_{σ∈X'}c_σ\;ρ_{X'}(−h)`,  `μ' = (2, 1, 0, …, 0, −1)`.**

The four lighthouse terms collapse to one character, the same at all four holes. Expanding the unparked certificate at infinity gives no
clean layer: along motions on which every point escapes, `\log ρ(h) = iπN_+ + hM + \bar hM'` (odd powers of `h` reduce to `±h^{±1}` on the
hole square). So the readings become waves `ρ(h) = ±\exp(hM + \bar hM')`, and the four corner weights enter at the same order.

**18.2 The leading monomial** `[P]`. Move the remaining points inside the hole slice, `x_j = c_jλ^{w_j}`. The terms of `s_{μ'}` are its
weights `ν`, and the largest `⟨ν, w⟩` is attained at an extremal weight, which has multiplicity one (Kostka). With distinct speeds
`w_{(1)} > w_{(2)} > ⋯ > w_{(m)}`:
> **`s_{μ'} ≈ λ^F\,c_{(1)}^2c_{(2)}c_{(m)}^{−1}`,  `F = 2w_{(1)} + w_{(2)} − w_{(m)}`**

(checked numerically at high precision). The conjugate `\bar s_{μ'}` has the mirror leading monomial, at `F' = w_{(1)} − 2w_{(m)} − w_{(m−1)}`.
So `\mathrm{Im}\,s_{μ'}` has a single nonzero leading term unless `F = F'`, i.e. unless the four extreme speeds balance:
`w_{(1)} + w_{(2)} + w_{(m−1)} + w_{(m)} = 0`.

**18.3 Equal speeds** `[P]`. For lockstep blocks the leading coefficient is a product of block characters:
- a fastest block of one point gives `c_{(1)}^2·e_1(\text{next block})`;
- a fastest block of two or more gives `s_{(2,1)}(\text{block})`, which for three points is the product of the three pair sums;
- the slowest block gives `e_1` of its inverse phases;
- with only two speed levels, and the `1` and the `−1` in one block, it gives that block's pair correlation `|e_1|² − 1`.

Each of these except `s_{(2,1)}` of a block of four or more vanishes identically on the slice only when the block carries antipodal pairs
moving at equal speed, i.e. a merge on the slice. This is rigidity at the slice's `2`-power torsion points, which are dense for saturated
lattices; a fixed pairing then holds on an open set and hence identically.

**18.4 Result** `[P]`, given H2's witness. An admissible type is safe as soon as its coset has a moving point whose hole slice carries a
motion of the remaining points that avoids the four-speed balance and has at most three points in its fastest and in its slowest block.
This assumes a saturated lattice and no second point locked to a hole on the slice.

**18.5 What is left** `[C]` / `[D]`.
- **The four-speed balance.** It is forced by a charged relation tying the two fastest and the two slowest points. The two leading monomials
  cancel exactly when the four extreme phases multiply to `1`: H2's `σ_1σ_2σ_3σ_4 = 1` at five points, Θ18's quartic tie in general.
- **Large lockstep blocks.** Four or more points at an extreme speed with `s_{(2,1)}` of their phases vanishing: a vanishing sum of triple
  products of rose phases.
- **Slices with no motion.** These are single rose configurations, to be checked directly.

All three are short vectors of H11's seating lattices, so this is H11's "heads block only along short vectors", with the reason. In the
language of §§16–17: at infinity, along the leading term of a motion, the problem is straightforward, and discreteness returns only through
ties between speeds.

**18.6 Subharmonics** `[P]` / `[D]`.
- The quarter turn is the only rotation that acts uniformly on every admissible configuration: `k ≡ 1 (mod 4)` gives `i^{k_j} = i`.
- The finer turns act as Galois symmetries. `ζ ↦ ζ^{1+n/4}` turns point `j` by `k_j/8` of a turn: `1/8` or `5/8`, by the third binary digit
  of `k_j`. On `L` it is `c_n ↦ −c_n`, the involution of the top octave (§97.2), and it splits the certificate into its two sheets.
- `ζ ↦ ζ^{1+n/8}` has the eighth turn as its square. In general `ζ ↦ ζ^{1+2n/2^r}` (the `1/2^r` turn, by digits) generates
  `\mathrm{Gal}(L_n/L_{n/2^{r−2}})`, cyclic of order `2^{r−2}`: the Galois group of the top `r − 2` octaves. The joint decomposition under
  all of them is the `n/8` leaves of 17.5.
- At higher levels `M`, the `1/M` turn becomes the uniform deck rotation, the holes move to the primitive `2M`-th roots, and the obstruction
  has `M/2 − 1` components (Lucas L13). Level `4` is the first rung of that hierarchy.
- No subharmonic kill occurs in the parked-point character: it is a plain unitary character, and only ties between speeds matter.

*The prize is not proved.*

### H12. What Euclid proves, and where Euclid stops `[P]` / `[M]` / `[C]`

*Euclidean geometry here means inscribed angles, Thales, chords and the regular square, with the ruler and compass as instruments. Every
statement below is proved by those means, or is an explicitly marked check. The prize is not proved.*

**H12.1 Thales' lemma: the hole readings are leg ratios** `[P]`.
- For a hole `h` and an observer `σ` on the circle, the triangle `(h, σ, −h)` stands on the diameter, so it is right-angled at `σ` (Thales).
- Its angle at `−h` is inscribed on the arc `hσ`, hence equal to half the central angle `|θ − φ_h|` (inscribed angle theorem). Therefore
  > **`|σ − h|\,/\,|σ + h| = |\tan\tfrac{θ − φ_h}2|`,  so `T_h = ∏_j|σ_j − h|/|σ_j + h|` is the product of the leg ratios of the right triangles
  > that the observers form with the hole diameter.**
- Exchanging `h` and `−h` swaps the legs, so `T_{−h} = 1/T_h`. On which side of the diameter `σ` lies is the parity `N_h`.
- So the holonomy, the hole energy and the corner sizes of H9 are all products of leg ratios of right triangles: a point near `h` makes a very
  flat triangle with legs in ratio `\cot\tfrac δ2` in favour of `−h`.

**H12.2 The three-point identity from three properties of the square** `[P]`.
- Let `A_1, A_2, A_3` be on the unit circle at angles `θ_1, θ_2, θ_3`, and add `A_4` at `θ_4 := −(θ_1 + θ_2 + θ_3)`, so the four angles sum to `0`.
- For `X` on the circle at angle `φ`, `X − A_a = e^{i(θ_a + φ)/2}·2i\sin\tfrac{φ − θ_a}2`, so
  > **`q(X) := X^{−2}∏_{a=1}^4(X − A_a) = 16∏_{a=1}^4\sin\tfrac{θ_a − φ}2`,  and  `q(X) = X^2 + X^{−2} − e_1X − e_3X^{−1} + e_2`**

  with `e_k` the elementary symmetric functions of the `A_a`, using `e_4 = 1`. `|q(X)|` is the product of the four chords from `X`.
- Three properties of the hole square kill the three parts of `q` in the alternating sum `Σ_hχ_{−4}(h)q(h)`:
  1. every vertex has `h^2 + h^{−2} = 2\cos2φ_h = 0` (its doubled angle is a right angle);
  2. `Σ_hχ_{−4}(h)h = Σ_hχ_{−4}(h)h^{−1} = 0`, because opposite vertices carry the same sign and cancel as vectors (the diagonals bisect each
     other at the centre);
  3. `Σ_hχ_{−4}(h) = 0` (two signs `+`, two `−`).
- Hence `Σ_hχ_{−4}(h)\,q(h) = 0` for every three points.
- By H3, the three-point four-hole sum is `H = 256\,i∏_{a<b}\cos\tfrac{θ_a − θ_b}2·S` with `S = −\tfrac1{16}Σ_hχ_{−4}(h)q(h)` (the factor
  `\sin\tfrac{θ_1 + θ_2 + θ_3 + φ}2` is the fourth chord). So **`Φ_3 ≡ 0` is the statement that the product of four chords to points of zero
  angle sum, summed alternately over a square, vanishes.**
- Turning the square by `η` leaves 2 and 3 intact but breaks 1: the alternating sum becomes `−8\sin2η`, matching H3's `S = \tfrac12\sin2η`.

**H12.3 The seat lemma** `[P]` (inscribed angles), `[M]` (2000 random checks, worst ratio `0.94 ≤ 1`).
- At a given embedding, let `σ_j` be at angular distance `δ_0 < π/4` from a hole `h`, and let every other observer `σ_l` be at angular distance
  `≥ δ_l` from every hole (`δ_l ≤ π/4`). Each observer sees each hole diameter under an inscribed angle in `[δ_l/2, π/2 − δ_l/2]`.
- So by H12.1 each factor `\tan(α/2)` lies in `[\tan\tfrac{δ_l}2, \cot\tfrac{δ_l}2]`, and for every hole `h' ≠ −h`
  > **`\dfrac{|\text{corner}(h')|}{|\text{corner}(−h)|} ≤ \dfrac{|W_{h'}|}{|W_{−h}|}\;\tan\tfrac{δ_0}2\,\tan\big(\tfrac π4 + \tfrac{δ_0}2\big)\;∏_{l≠j}\cot^2\tfrac{δ_l}2`**

  (for `h' = h` the factor `\tan(\tfrac π4 + \tfrac{δ_0}2)` improves to `\tan\tfrac{δ_0}2`).
- If three times the right side is `< 1`, one corner dominates and `G ≠ 0` at that embedding, hence everywhere.
- **Even the farthest observer costs a factor `δ_S^2 = (1 + \sqrt2)^2` in this bound.** The bound `\cot^2\tfrac{δ_l}2` is smallest on an axis
  (a mirror point, `δ_l = π/4`), where the observer sees the two hole diameters under the angles `π/8` and `3π/8`, whose tangents are the
  silver units.
- With `δ_0 = π/n` (placing `σ_j` next to a hole is always possible, H9.5), the lemma proves (Core₂) for the configuration as soon as
  `n > \tfrac{3π}2\,w\,∏_{l≠j}\cot^2\tfrac{δ_l}2·(1 + o(1))`, with `w` the weight ratio.
- For typical seats (`δ_l` uniform on `[0, π/4]`), `\log\cot^2\tfrac{δ_l}2` has mean `3.83`, so the threshold is about `2^{24.4}w`, `2^{35.4}w` and
  `2^{46.5}w` for `n_1 = 5, 7, 9`. For seven points this is above the prize horizon `2^{31}`. **The seat lemma alone is too weak there**: it charges
  every far observer its worst direction, whereas the vector sum of H11.4 lets them cancel.

**H12.4 Why Euclid alone cannot reach the core** `[P]`.
- The quarter turn exchanges the two shadows of the figure with a sign, so `G(τC) = −G(C)`. Turning `C` rigidly to `τC` is a continuous
  motion of the figure, and by the intermediate value theorem `G` vanishes somewhere on the way (the wall, §8, H4).
- So every inequality that holds for all configurations on the circle fails somewhere: **no purely metric statement proves (Core₂).**
- The seat lemma escapes this only because the seat is chosen by Galois (H9), i.e. because the points are bisection points. The extra input
  is where the figure sits in the ruler-and-compass construction, not its shape.

**H12.5 Euclid's two instruments** `[P]`.
- *Ruler.* `G`, the Pell coordinates, the moments and the characters of H1 are ruler expressions (sums, differences, products, quotients) in
  the coordinates `y_j, z_j`.
- *Compass.* Bisecting an angle is `2\cos\tfrac α2 = \sqrt{2 + 2\cos α}`: one octave of §17. The admissible observers are exactly the points
  obtained from the own-class holes `±ζ_8` by `\log_2n − 2` angle bisections (§17.2).
- The `n/2` positions an observer can take under Galois are the `n/2` ways of redoing its bisection choices: which hole to start from, then
  one of the two points where the bisector meets the circle, at each step. Choosing a seat (H9) is choosing a pattern of bisections; the other observers follow through the
  seating lattice (H11.2).
- *The compass is genuinely new at each octave* (degree `2` at every octave; Gauss–Wantzel): the new root `\sqrt{2 + c}` is not a ruler expression of the previous
  level. So a value splits as `a + b\sqrt{2 + c}` and vanishes only if both sheets vanish (§17.5). Down to the square this is the `n/8`
  leaves.
- **The core in Euclid's words: a ruler expression in a figure built by `\log_2n − 2` bisections from the hole square never cancels on every
  sheet of the construction.**

**H12.6 Ledger** `[D]` / `[C]`.
- *Proved by Euclid:*
  - the hole readings as leg ratios (H12.1);
  - `Φ_3 ≡ 0` from the square (H12.2);
  - the seat lemma, with explicit constants and the silver ratio as the worst single obstruction (H12.3);
  - the impossibility of a purely metric proof (H12.4).
- *Not Euclidean, and open:*
  - the crowd lemma (H11.4), an equidistribution statement for the seats along the Galois orbit;
  - a lower bound for the winning weight `|W_{−h}|` at one seat, an arithmetic statement about one value of the character of H1;
  - the couple descent (H10.5);
  - the leaves of the octave tree (§17.5).
- The seat lemma reaches the generic regime only beyond the prize horizon for seven points. What would bring it below is directional
  cancellation in the crowd, not a sharper metric estimate.

*The prize is not proved.*

---

## 19. The speeds across the folds, and the cube identity: every lockstep block's character is nonzero `[P]` / `[C]`

**19.1 Speeds are dual to relations** `[P]`. A motion inside a type turns point `j` at an integer speed `w_j`. It respects every relation
of the type: `σ^γ = \text{const}` forces `γ·w = 0`.
- **Two points.** `σ_l^t = cσ_j^s` forces `t\,w_l = s\,w_j`: the speed ratio is the relation's slope.
- **Many points.** The speed space at a rung is the orthogonal complement of the short relations of `\{γ : γ·k ≡ 0 \bmod n\}`.

**19.2 Folding shrinks the speed space** `[P]`. One fold enlarges the relation lattice by index `2`. The new relations are exactly those
that read `±i` one rung up: quarter relations, which become `−1`. So the speed spaces decrease,
`W_n ⊇ W_{n/2} ⊇ ⋯ ⊇ ℝ(1, …, 1)`, ending with the uniform spin alone at the hole axis (§17.2).
- Speed vectors keep their direction under the fold; only the time doubles.
- For a pair of points, the forced speed ratio at each rung is the slope of the shortest vector of the seating lattice `Λ_{jl}` (H11).
  Across the folds these slopes are the successive `2`-adic rational reconstructions (convergents) of the position ratio `k_l/k_j`. They
  end at `1`, lockstep, at the rung where the two points collide, set by the `2`-adic distance of their positions.

**19.3 Lockstep blocks are merges in waiting** `[P]` / `[D]`.
- A pair with constant `c` of order `2^r` becomes antipodal after `r − 1` folds: couples after one, eighth-turn pairs after two,
  sixteenth-turn pairs after three. With short two-point relations, as in Θ14's block structure, top-rung blocks are rotated antipode-free
  subsets of `μ_{16}`.
- 19.4 makes that restriction unnecessary.

**19.4 The cube identity** `[P]`. Newton gives `s_{(2,1)} = e_1e_2 − e_3 = (P_1^3 − P_3)/3`, with `P_1 = Σx` the resultant and `P_3 = Σx^3` the
resultant of the tripled points. So `s_{(2,1)} = 0` says the resultant, cubed, equals the resultant of the tripled points.
> **Theorem.** If `X` consists of `n ≥ 2` distinct `2`-power roots of unity, no two antipodal, then `(Σ_{x∈X}x)^3 ≠ Σ_{x∈X}x^3`, i.e.
> `s_{(2,1)}(X) ≠ 0`.

*Proof.* Suppose the identity holds. It has rational coefficients, so it holds at every odd dilation `x ↦ x^c` (Galois). There
`|P_3| ≤ n` (triangle inequality), so `|P_1|^2 ≤ n^{2/3}` at every dilation. By the law of cosines, `|P_1|^2 = n + 2Σ_{s<t}\cos(θ_s − θ_t)`. For a
difference that is neither `0` nor antipodal, `Σ_{c\ \mathrm{odd}}ω^c = 0` (`ω` of order `≥ 4`), so the mean of `|P_1|^2` over the dilations is
exactly `n`: flatness, as in THE_GEOMETRIC_PROOF, tool 1. Hence `n ≤ n^{2/3}`, which is impossible for `n ≥ 2`. ∎

In words: the resultant of an antipode-free configuration behaves like a random walk of `n` unit steps, so it is `√n` long on average. An
exact cube identity would keep it shorter than `n^{1/3}` at every dilation.

The same mechanism rules out any identity "`P_1^k` equals a sum of `N` unit vectors" once `N^{2/k} < n`. For `e_3` the extra term
`3P_1P_2` is why Step 1 of THE_GEOMETRIC_PROOF stops at `n ≤ 12`; here the identity is exact and the argument closes at once.

Sanity checks: random antipode-free sets in `μ_8, …, μ_{256}` give `\min|s_{(2,1)}| ≈ 0.033`, and the mean `|P_1|^2` equals `n` to `10^{−12}`. The
parallel thread's exhaustive finite check in `μ_{16}` (sizes `4`–`8`, `\min|s_{(2,1)}| = 0.0476`) agrees and is now superseded.

**19.5 Consequences for §18** `[P]` / `[C]`.
- Every block character in 18.3 is nonzero by a general argument: `e_1` of a block and the pair correlation `|e_1|^2 − 1` by rigidity, and
  `s_{(2,1)}` of any lockstep block, of any size and phase order, by 19.4.
- So **the large-block residue of 18.5 is empty**, with no enumeration and no `μ_{16}` reduction.
- What remains of §18's residue: the four-speed balance, i.e. the charged quartic relation `σ_aσ_bσ_cσ_d = \text{const}` among the two
  fastest and two slowest points, at which the two leading monomials can cancel (H2, Θ18), and slices with no motion.

*The prize is not proved.*

### H13. The 2-power angles: the elementary question, the nested radicals, the two digit trees `[P]` / `[M]` / `[C]`

*`[M]` items are evidence from scratch runs that are not committed.*

**H13.1 The elementary question** `[P]` (§13.3), `[M]`.
- For a list of reals `x_1, …, x_m` put
  > **`ψ(x) := e_2 + m − 1 + \dfrac{e_3 − e_1e_2}{e_1 − (x_1 ⊕ x_2 ⊕ ⋯ ⊕ x_m)}`,  `u ⊕ w := \dfrac{u + w}{1 + uw/2}`**

  the pair term plus the skewness over the gap between the plain sum and the relativistic sum (light speed `\sqrt2`). The relativistic sum
  is the Pell pole (H6).
- Then **`G = Q_1Q̃_1\,[\,ψ(2\cos θ_j) + ψ(−2\sin θ_j)\,]`** (checked at `n_1 = 5, 7, 9` to machine precision). `ψ` is even for odd `m`, so the sign
  of the sine list is immaterial.
- **The elementary question:** for admissible `2`-power angles and `m ≥ 5`, can the real rapidity `ψ(\text{cosines})` and the imaginary
  rapidity `ψ(\text{sines})` be exact opposites? Equivalently, can the complex rapidity `ψ(\cos) + iψ(\sin)` point along the anti-diagonal,
  the direction of the holes `ζ_8^3`, `ζ_8^7`?
  - For three points the answer is always yes, by identity (H3).
  - The polar case is §14–15.
- **Even and odd, real and imaginary** `[P]`, `[M]`. Write `C_m = Σ_j\cos mθ_j` and `S_m = Σ_j\sin mθ_j`. Then
  `\mathrm{Re}\,ℓ_y = −2\sqrt2Σ_{m\,\text{odd}}χ_8(m)C_m/m`, the cosine series with the even character, whose Gauss sum is `2\sqrt2`. And
  `\mathrm{Re}\,ℓ_z = 2\sqrt2Σ_{m\,\text{odd}}χ_{−8}(m)S_m/m`, the sine series with the odd character, whose Gauss sum is `2\sqrt2\,i`.
- The pair terms share evenly: `β(\cos) + β(\sin) = 2(|P_1|^2 − 1)`. Only the skewness corrections can produce a cancellation.
- No sign law `[M]`: `ψ(\cos) + ψ(\sin)` is positive in about `60\%` and negative in `40\%` of samples (random points and admissible points,
  `n = 64, 128`). Neither the real/imaginary majority nor its parity predicts `\mathrm{sign}\,G` (agreement `0.50 ± 0.02` over `3000`
  configurations each at `n = 64, 128, 256`, `n_1 = 5, 7`).

**H13.2 The nested radicals** `[P]`, `[M]` (all admissible `k` at `n = 64`).
- For `θ = πk/2^M`:
  > **`2\cos θ = ε_0\sqrt{2 + ε_1\sqrt{2 + ⋯ + ε_{M−2}\sqrt2}}`,  `ε_i = \mathrm{sign}\cos(2^iθ) = (−1)^{b_{M−i} ⊕ b_{M−i−1}}`**

  the Gray code of the binary digits `b` of `k`.
- The layers:
  - `ε_0` is the left or right half of the circle.
  - **`ε_1 = \mathrm{sign}\cos2θ` says whether the point is nearer the real axis (`+`) or the imaginary axis (`−`).**
  - `ε_{M−2}` is the hole label (H5). The class `k ≡ 1 \pmod 4` is the level below it: `σ^{n/2} = i`.
- With `c = 2\cos2θ`, `2\cos θ = ±\sqrt{2 + c}` and `2\sin θ = ±\sqrt{2 − c}`. **The sine is the same radical with the second sign flipped**, and
  every deeper layer is identical.
  - The holes are where the two branches meet (`c = 0`).
  - The Pell norms of the two sides are `c` and `−c`, which are §16.2's opposite types.
- **The Galois group is the layer structure** `[P]`, `[M]` (all admissible `k`, `M = 7`). The element `1 + 2^{M−i}`, of order `2^{i+1}`, flips
  layer `i` and keeps every deeper layer, at every admissible point at once:
  - the antipode (order `2`) flips the outermost layer;
  - the quarter turn (order `4`) flips the second, i.e. `\cos ↔ \sin`;
  - `×5` flips the innermost `\sqrt2`, i.e. the hole label.
- **One fold down, real and imaginary are antipodes.** The cosine and the sine of `θ` are the two square roots over `c` and over `−c`. The
  quarter turn has become the antipode, so the real/imaginary question at rung `n` is an antipodal question at rung `n/2`.

**H13.3 The question at 2-power angles is a half-period antisymmetry** `[P]`.
- For admissible `σ`, `iσ = σ^{1+n/2}`, so the sine list is the Galois image of the cosine list: **`ψ(\text{sines}) = τ\big(ψ(\text{cosines})\big)`**.
- `ψ` is even, so `x := ψ(\cos)` lies in the fixed field of the antipode. Its Galois group is cyclic of order `n/4`, and `τ` is its unique
  involution.
- **An accident is `τx = −x`.** Equivalently, listing `x`'s conjugates around the `×5` cycle, `x_{j+n/8} = −x_j` for all `j`: a half-period
  antisymmetry, the mechanism of the vanishing Gauss sum at `N ≡ 2 \pmod 4` (§7, H7). That is `n/8` conditions, the leaves of §17.5. `G`'s own
  Galois list is always half-period antisymmetric, since `G` is `τ`-odd.
- `2`-adically every `2`-power angle is infinitesimal: `σ ≡ 1` and `v_π(2\cos θ − 2) = v_π(2\sin θ) = 2`. The real side sits at `2` and the
  imaginary side at `0`: this is the tie at the place `2` (H9.4).

**H13.4 Conjugation is the bit `1` versus `3 = 2^2 − 1` (mod 4)** `[P]`, `[M]`.
- Admissible points have `σ^{n/2} = +i`; the class `k ≡ 3 \pmod 4` has `σ^{n/2} = −i`. The reflection `θ ↦ −θ` swaps the two classes, fixes
  the cosines and negates the sines, so **the sine side carries the class bit.**
- `G(\bar σ) = −G(σ)` and `G(−\bar σ) = −G(σ)` `[M]` (`n_1 = 5, 7, 9`). With the quarter turn, every monomial of `G` in `(y, z)` has odd degree in
  the cosines and odd degree in the sines, with coefficients symmetric under `y ↔ z`. `G` is odd under the reflections through the axes and
  even under those through the holes (§2).
- **At primes `q ≡ −1 \pmod{2n}`** the `2`-power circle sits in `𝔽_q(i)` exactly as the unit circle sits in `ℂ`: cosines and sines lie in `𝔽_q`,
  and Frobenius is complex conjugation.
- **Mersenne primes** `q = 2^p − 1` are the extreme case: the norm-one circle has order `2^p`. In Lucas–Lehmer, `ω = 2 + \sqrt3`
  (`\sqrt3 = \sqrt{2^2 − 1}` is imaginary mod `q`) folds onto the hole level after `p − 2` folds, `ω^{2^{p−2}} = ±i`, exactly when `q` is prime.
  This is the admissibility condition. `[M]`: `q = 7, 31, 127, 8191` land; `2047 = 23·89` does not.
- **The imaginary does not protect** `[M]`. At `n = 32` with seven points (all `1024` configurations):

  | `q` | `q \bmod 64` | accidents | `1024/q` |
  |---|---|---|---|
  | `127` | `−1` | `8` | `8.1` |
  | `383` | `−1` | `4` | `2.7` |
  | `1663` | `−1` | `4` | `0.6` |
  | `193` | `+1` | `4` | `5.3` |
  | `257` | `+1` | `8` | `4.0` |
  | `449` | `+1` | `8` | `2.3` |

  The other tested primes in both classes had none. The reason `[P]`: the certificate lies in `L = ℚ(\cos 4π/n)`, where conjugation and the
  quarter turn are divided out, and both kinds of prime split completely in `L`. What protects in characteristic `0` is the absolute value
  and the antipodal-only vanishing sums, and neither survives mod `p`.
- At the prime `2` itself `i ≡ 1`. There `2^2 − 1 = 3` is the order of `𝔽_4^×`, the unramified direction `ℚ_2(\sqrt{−3})`, which the totally
  ramified tower never uses.

**H13.5 The two digit trees** `[P]`.
- At horizon `n = 2^M`, digit `j` of `k` carries the angle `π2^j/n`:
  - the top digit is the antipode (`π`);
  - the next is the quarter turn (`π/2`);
  - digit `2` is the hole label;
  - digits `1, 0` read `01` (admissibility).
- One octave up halves every angle and adds a free top digit per point. All `2^{n_1}` siblings are admissible, and the certificate is a Walsh
  polynomial in them (Θ94). The fold forgets the top digit.
- **`2`-adic sizes are powers of the first differing digit:** `v_π(σ_a − σ_b) = 2^{d_{ab}}`. Chord and anti-chord are equal except when the strings
  differ only in the top digit (a merge). `v(2) = 2^M = n`: `2 = 1 − (−1)` is a top-digit difference, and the depth `s` of L11 counts them.
- **Two orders on one string:** the real place reads from the top, the `2`-adic place from the bottom.
- **Quotient and torsor.** `v_2(uk_a − uk_b) = v_2(k_a − k_b)`, so the low-digit (collision) tree is Galois-invariant. `G_j = \{u ≡ 1 \bmod 2^j\}`
  fixes the low `j` digits and acts simply transitively on the high-digit completions of each low-digit class. Folding `j` times passes to
  the fixed field of the deepest subgroups.
- In digits:
  - a point is near a hole when its digits below the quarter-turn digit read `10…0` or `01…1`, a carry boundary;
  - H9's seat is a choice of top digits;
  - H11's heads in line are points whose top digits are tied to the chosen one by a short relation;
  - merges differ only in the top digit, couples only in the quarter-turn digit.

**H13.6 The ω-circulant duality between the trees** `[P]`, `[M]`.
- Fix a level `j`: `F_j = ℚ(ζ_{2^j})`, `d = 2n/2^j`, `ω = ζ^d`. In the basis `1, ζ, …, ζ^{d−1}` of `K` over `F_j`, multiplication by `G` is the
  `ω`-circulant `C_j`:
  - **entries ("leaves")** `g_t = Σ_sc_{t+sd}\,ω^s`, indexed by the low digits `t` of the exponent, with the high digits folded into powers of `ω`;
  - **eigenvalues** the conjugates `G(ζ^u)` with `u ≡ 1 \pmod{2^j}`, indexed by the high digits of `u`;
  - **the size-`d` discrete Fourier transform diagonalizes `C_j`.**

  The FFT stages are the octaves: leaves `t` and `t + d/2` are paired through `\sqrt ω`, which gives the two sheets of §17.5. The FFT's
  bit-reversal is the swap of digit order.
- **The fold is a determinant:** `\det C_j = N_{K/F_j}(G)`. At `j = 2` this is the Graeffe iterate at the hole `i` (Θ58.1).
- **Plancherel:**
  > **`Σ_{u ≡ 1 \bmod 2^j}|G(ζ^u)|^2 = d\,Σ_t|g_t|^2`**

  The archimedean sizes along the high tree equal the squared leaves along the low tree. At `j = 2` the leaves are Gaussian integers and
  this is Θ63's Parseval integer.
- `F_j[x]/(x^d − ω)` is a field, so `C_j` is either zero or invertible. At `j = 1` the leaves are §9's integer vector `D`.
- *Checked* `[M]` at `n = 64` with seven points (`k = 1, 5, 13, 29, 37, 45, 61`), levels `j = 2, …, 5`:
  - the eigenvalues equal the conjugates to machine precision;
  - Plancherel gives `1.73·10^9` on both sides;
  - `D` is integral with `16` of its `64` entries nonzero (only `r ≡ 2 \bmod 4` can be, §9).

  The conjugates for `u ≡ 3 \pmod 4` must also send `i ↦ −i`.
- **The leverage.** Integrality lives on the leaf side and positivity on the eigenvalue side. The configuration enters only through the
  leaves: leaf `t` collects the monomials with `α·k ≡ t \pmod d`, weighted by `2^j`-th roots of unity.
  - A leaf holding a single monomial is that monomial's coefficient, nonzero: this is the face lemma.
  - Cancellation inside a leaf needs a relation mod `d`.
  - *Proof shape* `[C]`: go to the level where the relations stop mixing the extremal monomials. Structured configurations stay mixed down to
    the finest level, leaving a short vanishing-sum problem in `ℤ[ζ_{2^j}]`, which is Route A's charged relations (H14).

*The prize is not proved.*

### H14. The simplest equivalent core, and three routes `[P]` / `[C]`

**H14.1 Mechanism rigidity** `[P]` (Θ60; Θ63, Θ75, Θ97).
- (Core₂) holds if and only if **no mechanism through an admissible configuration lies inside the zero wall**. A mechanism is the
  small-relation coset: the points turning at integer speeds while every relation stays true.
- **One witness per mechanism.** The Galois mean of `|G|^2` equals its integral over the mechanism. So one point anywhere on the mechanism,
  torsion or not, where `G ≠ 0` settles the whole type.
- **Finite list.** The statement is horizon-free, and there are finitely many mechanisms for each `n_1`.
- **All `n_1` at once.** `G = −\tfrac{i^{n_1}}8∏c_j·H`, the hole contents never vanish identically on a mechanism, and `H` depends only on the odd
  spectrum (H1). So the core for every `n_1` reads: **`H` is not identically zero on any admissible mechanism, except on reductions to three or
  fewer points** (Lucas L18).

**H14.2 Route A: parking, horizon-free, for mechanisms that move** `[P]` / `[C]`.
1. A moving point reaches all four of its holes. There `G ∝ \mathrm{Im}\,s_{(2,1,0,…,0,−1)}(\text{rest})`, the same at all four holes (H2, §18.1).
2. Moving the rest at distinct speeds gives a single leading monomial (§18.2), except at a four-speed balance. The lockstep-block case is
   empty by §19.4.
3. By branching (H1), every further parking turns the leading coefficient into an explicit expression in only `m = |P_1|^2 − 1` and
   `δ = (P_1^3 − P_3)/3` of the free points, plus the hole positions. So the whole induction lives in the moment space of `P_1`, `P_3` and their
   conjugates.
4. **What is left:** the charged quartic relations `σ_aσ_bσ_cσ_d = \text{const}` whose phase makes the two leading monomials cancel, and slices
   with no motion.
5. **Next computation:** the next-order coefficient at a four-speed balance. The target is to show it is a product of the two characters
   known never to vanish on antipode-free sets, `|P_1|^2 − 1` (Θ77.4) and `P_1^3 − P_3` (§19.4).

**H14.3 Route B: positivity at a chosen embedding, for every configuration** `[P]` / `[C]` (H9–H12).
- **Proved:** the one-embedding witness and the seat lemma.
- **Missing:** a crowd lemma (an equidistribution statement) and a lower bound for the winning weight. The natural template is §19.4: an
  algebraic zero is Galois-invariant, it forces a small bound at every embedding, and flatness makes the mean exactly large.
- **Residue:** couples (the edge law, H10).

**H14.4 Route C: the leaves** `[P]`. Some leaf of the octave tree is nonzero (§17.5, H13.6). This is equivalent to the core, but every leaf
ties at the place `2` (H9.4), so I'd use it only as bookkeeping.

**H14.5 Isolated points** `[D]`.
- Types with a full-rank small-relation lattice cannot move. They are finitely many per `n_1`, with horizon bounded by the lattice index.
- For seven points the crude bound is `2^{30.8}`, below the prize horizon `2^{31}`, but the comparison is fragile. For larger `n_1` the bound
  exceeds `2^{31}`, and Route B or a computation must cover them.
- Recommended order: Route A for moving mechanisms, and a finite computation for the isolated points.

*The prize is not proved.*

## 20. The mirror and the two places: the chiral grid, the parity of mirrors, the square class of the certificate `[P]` / `[M]` / `[C]`

*Convention: `σ = ζ_{2n}^k`, `N := n/2`, `Λ = 1 − ζ_{2n}` (so `v_Λ(2) = n`), `λ = 1 − ζ_N`, `L = ℚ(\cos 4π/n)`, `L' = ℚ(\cos 2π/n) = L(w)` with
`w = 2\cos(2π/n) = \sqrt{2 + 2\cos(4π/n)}`, and `u_0 = 1 + n/2`, the quarter turn as a Galois element on admissible points (H13.3). `[M]` =
exact arithmetic in `ℤ[ζ_{2n}]` at `2n = 64, 128, 256`, or torus sampling (scratch, not committed).*

**20.1 The chiral grid** `[P]`. With `k = 1 + 4κ`, `σ = ζ_{4N}·ζ_N^κ`. So an admissible configuration is an antipode-free set `D ⊂ μ_N`
turned by a quarter of the grid step.
- A reflection of the hole square through the line at angle `β ∈ \tfrac π4ℤ` sends the grid at offset `φ` to the grid at `2β − φ`. It
  preserves the offsets `0` and `\tfrac12` (in grid steps) and swaps `\tfrac14` with `\tfrac34`.
- The quarter turn and the Galois elements `u ≡ 1 \pmod 4` keep the offset. H13.4 reads the same bit on `k`.

> **(Core₂)** For every antipode-free `D ⊂ μ_N` with `|D| = n_1` odd `≥ 5`: `G(ζ_{4N}D) ≠ 0`. A function odd under the quarter turn and under
> the mirror never vanishes on the one grid position that no reflection of the hole square preserves.

**20.2 The parity of mirrors** `[P]`. Let `N = 2^a ≥ 4` and let `x ≠ 0` in `ℚ(ζ_N)` lie on a mirror line of the regular `N`-gon, i.e.
`x/\bar x = ζ_N^e`. Then **`v_λ(x) ≡ e \pmod 2`**: vertex mirrors (`e` even) carry even valuations, edge mirrors (`e` odd) odd ones.

*Proof.* We have `λ/\bar λ = −ζ_N`, so `y = x/λ^v` is a `λ`-unit with `y/\bar y = ζ_N^{e − v(1 + N/2)}`. The residue field is `𝔽_2` and
`\bar λ ≡ λ \pmod{λ^2}`, so `y ≡ \bar y \pmod{λ^2}`. On the other hand `ζ_N^f ≡ 1 − fλ \pmod{λ^2}`. Hence `e − v` is even. ∎
- The real axis, the imaginary axis and both hole diagonals are vertex mirrors (`N ≥ 8`). In the real/imaginary reading of this note,
  cosines and sines are both `2`-adically even.
- `G(C) = ζ_{2N}·Y` with `Y ∈ ℚ(ζ_N)` on the half-step (edge) mirror, so **`v_Λ(G) ≡ 4 \pmod 8` whenever `G ≠ 0`** `[P]`, `[M]`. On that line
  valuations are odd and move in steps of `2`. The line is spanned over the real field `ℚ(\cos 2π/N)` by an element of valuation `1`: this is
  the discreteness mod `2`.

**20.3 The two places swap step and turn** `[P]`.
- At `∞` the quarter *step* (`π/n`) is the smallest move and the quarter *turn* a large one.
- At `2` it is the reverse:
  - `v_Λ(ζ_{4N} − 1) = 1`, the farthest a root of unity gets from `1`, while `v_Λ(i − 1) = n/2`.
  - The mirror `u = −1` is the largest Galois move, while `u_0` generates `\{u ≡ 1 \bmod n/2\}`, the deepest cyclic subgroup of order `4`.
- The chiral grid is one `2`-adic ball around the `n_1`-fold point at `ζ_{4N}` (all of `μ_N` is `≡ 1 \bmod λ`), and the four offsets are four
  balls. This is H13.3's "every `2`-power angle is infinitesimal at `2`" seen from the offsets.

**20.4 The certificate is a Galois difference** `[P]`. Put `X := Q_1F̃ ∈ L'`. Then `G = X − u_0X` and `𝒲 = X + u_0X` (H13.3 seen from `X`).
> **accident ⟺ `X ∈ L` ⟺ `ψ/w ∈ L`,** with `ψ = F/Q_1` the cosine rapidity of H13.1.

In the nested radicals of H13.2, `L' = L(\sqrt{2 + c})`, and an accident is `ψ` purely odd over the top radical.

*Parity criteria* `[P]`.
- `v_Λ(Q_1) + v_Λ(F) ≡ 4 \pmod 8` implies `G ≠ 0`.
- More generally, for any packing `G = \mathrm{Im}\,Z` with `Z` in the `u_0`-eigenvalue `−1` line, `v_Λ(Z) ≡ 0 \pmod 8` implies `G ≠ 0`.
  Examples are `Z = 𝒬ℱ` and `Z = 𝒬(m𝒬 + 𝒜)`, with `𝒬 = Q_1 + iQ̃_1`, `ℱ = F + iF̃`, `𝒜 = α^ya + iα^zã`, `m = |P_1|^2 − 1`.
- `[M]` These criteria almost never fire, for the reason in 20.5.

**20.5 The two places see opposite halves** `[P]` / `[M]`.
- **The certificate against the Wronskian.** At `∞` the certificate dominates: on the torus `⟨G^2⟩/⟨𝒲^2⟩ ≈ 15`–`23` for `n_1 = 5, …, 13` `[M]`.
  At `2` the Wronskian dominates: `v(G) > v(𝒲)` in nearly all exact checks `[M]`.
- **The pair term.** It is large at `∞`, with orbit mean `n_1 − 1` by flatness. It is deep at `2`: `P_1 ≡ n_1` is a unit, so
  `|P_1|^2 ≡ 1` (Θ113.4).
- **The skewness term.** At `2`, `𝒜𝒬` beats `m𝒬^2` in every exact check `[M]`.
- **Reading.** An accident asks the part of `X` that is large at `∞` to vanish, and at `2` that is a deep cancellation. Each place alone sees
  one half.

**20.6 The square class of the certificate** `[P]`. Lagrange (Θ111) gives `Δ := 𝒲^2 − G^2 = −4N_{L'/L}(Q_1F)`, and `Δ = 𝒲^2` if `G = 0`. By
Hilbert 90 (using `N_{L'/L}(w) = −(2 + c)` and `Q_1Q̃_1 ∈ wL`):
> **`Δ ∈ L^{×2}` ⟺ `ψ/w ∈ L^×L'^{×2}`,** while **accident ⟺ `ψ/w ∈ L^×`.**

So the square class of `Δ` is the accident condition read modulo squares of `L'`, and `G ≠ 0` as soon as `Δ` is a local non-square at one
place:
- **at `∞`:** a Galois conjugate where the two rapidities have the same sign, `ψψ̃ > 0`;
- **at `2`:** for `G ≠ 0` this happens exactly when `v(G) < v(𝒲) + v(2)`. Then either `v_L(Δ)` is odd, or `Δ/𝒲^2 = 1 − T` with `v_L(T)` odd
  and `< 2v_L(2)`.

Further facts:
- `[M]` In the exact checks the two certificates were never both silent. The archimedean one is missing mostly at the lowest horizon (few
  conjugates), the `2`-adic one mostly at higher horizons.
- *Sizes* `[P]`. If both are silent and `G ≠ 0`, the odd part of `N_{L/ℚ}(𝒲^2)` exceeds that of `N_{L/ℚ}(G^2)` by a factor of more than
  `2^{n/4}`.
- *Limit* `[P]`. At an accident both are silent, since `Δ = 𝒲^2`. A proof must compute the class of `ψ/w` at one place without passing through
  `G`.

**20.7 The checkerboard** `[P]`. In the Pell plane each rapidity is a Möbius function of one coordinate:
`ψ = (αt_y + \sqrt2β)/(e_1t_y + \sqrt2)`.
- Their zero and pole lines are the vertical and horizontal lines through `P_0` and `P_∞` (16.4). They cut the configuration's own `3 × 3`
  checkerboard, on which `\mathrm{sign}(ψψ̃)` alternates.
- The accident hyperbola runs only through the cells with `ψψ̃ ≤ 0`, and through the grid crossings `P_0` and `P_∞`.
- Since `G^2 ≥ 4Q_1Q̃_1FF̃`, H14.1 makes a type safe as soon as `ψψ̃ > 0` at one point of its mechanism.
- `[M]` The positive cells cover `30`–`44\%` of the torus.

**20.8 Parseval read mod 2** `[P]`. Scale the sine series of `G` to coprime integers `g_α`. Over the `n/8` free coordinates of §9,
`‖D(k)‖^2 ≡ \#\{\text{mirror pairs } \{α, −α\} \text{ with } g_α \text{ odd}\} \pmod 2`, independently of `k`.
- *Reason.* Each pair lands in exactly one class `\{±r, ±(n − r)\}`, and collisions contribute `2g_αg_β`.
- For `n_1 = 5` the count is `960 ≡ 0 \pmod 4` `[M]`, so parity decides nothing.
- One step further, the question becomes whether some class receives an odd number of odd monomials, which is the digit problem of
  §96–97. The archimedean mean, read `2`-adically, lands on the known statement.

**20.9 Reading** `[C]`. The two-place architecture leaves one statement to prove, at one of the two places:
- **at `∞`:** every moving mechanism reaches `ψψ̃ > 0` somewhere (a sign form of Route B, H14.3);
- **at `2`:** on the isolated points of H14.5, the class of `ψ/w` in `L'^×/L^×L'^{×2}` at the prime above `2` is fixed by the binary tree and
  is nontrivial.

Neither is proved. *The prize is not proved.*

## 21. The rigid half: scope, flatness on mechanisms, why no pointwise template certifies `G`, and Galois parking `[P]` / `[M]` / `[C]`

*Joint split (2026-10-06): the parallel lane takes the motion-rigidity descent (H14.2 onward), this section takes the rigid (isolated)
mechanisms. Reviewed by the parallel lane before banking. `[M]` = scratch checks, not committed.*

**21.1 Isolated means many points** `[P]` / `[D]`.
- A type is isolated (H14.5) when its relations of height `≤ H` (the height `G` sees) have full rank. They then generate a sublattice of
  `Λ^{(n)}_k = \{γ : γ·k ≡ 0 \bmod n\}`, whose determinant is `n`.
- By Hadamard, that sublattice has determinant at most `(H\sqrt{n_1})^{n_1}`. So **isolated ⟹ `n ≤ (H\sqrt{n_1})^{n_1}`** `[P]`, which is H14.5's
  horizon bound.
- Conversely, by Minkowski the successive minima of `Λ^{(n)}_k` are about `n^{1/n_1}`. So for `n_1 ≫ \log n/\log H`, configurations are isolated
  generically `[D]`.
- The split is therefore few points (moving) against many points (rigid), not a finite residue.
- The small-relation coset of a rigid type is a finite set that contains the Galois orbit and may be larger. For `G` it is equivalent to
  the orbit by the Parseval property (Θ63, Θ75, Θ97): the Galois mean of any function with frequencies in the box equals its mean over the
  coset. A rigid type has no motion, so its witness must be found among these finitely many torsion points.

**21.2 Flatness on every mechanism** `[P]`. For odd `m` and any admissible mechanism `M`, the `M`-mean of `|P_m|^2` is exactly `n_1`.
- *Reason.* A cross term `σ_j^mσ_l^{−m}` survives only on a relation `σ_j^m = ±σ_l^m`. For odd `m` and `2`-power points this means `σ_j = ±σ_l`,
  which is excluded.
- So §19.4's flatness holds on mechanisms, not only on Galois orbits. Even `m` fails, because couples and merges enter.
- `[M]` The Galois mean of `|P_3|^2` is `n_1` to machine precision at `n = 64, 128, 256`.

**21.3 No pointwise template certifies `G`** `[P]`.
- **Every rotation circle meets the wall.** `G(iC) = −G(C)` (§8), so every circle `\{e^{iφ}C\}` meets `Z(G)`. `[M]` Every tested circle changes
  sign within a quarter turn.
- **Consequence.** For any rotation-invariant `f`, the supremum of `f` over `Z(G)` equals its supremum over the torus, which is at least its
  orbit mean.
- So an argument of the form "`G = 0` on the orbit ⟹ `f ≤ B` there, but `\mathrm{mean}\,f > B`" cannot work with a rotation-invariant `f`. In
  particular it cannot work with the `|P_m|^2`, the quantities 21.2 makes exactly flat.
- **Why §19.4 and the parallel lane's `s_{μ'}` succeed.** They apply to single-charge characters. Such a character grows like `P_1^c` at large
  `|P_1|`, so its zero set avoids large `|P_1|`.
- **Reading** `[D]`.
  - `G` must first become a single-charge character. Parking does this on moving mechanisms: at a hole `G ∝ \mathrm{Im}\,s_{μ'}`, and on a
    rotation-only slice `\mathrm{Im}\,s_{μ'} ≡ 0 ⟺ s_{μ'} = 0`, excluded for `r ≥ 6`.
  - Rigid mechanisms cannot park. There the input must be arithmetic beyond the zero set: the leading `2`-adic digit (§20 shows that the
    valuation parity is not enough), or positivity at one chosen embedding (H14.3).

**21.4 Galois parking** `[P]` / `[C]`.
- **Normalise one point** `[P]`. By Galois (H9), take `k_j = 1`. The eight conjugates `u = ±(1 + rn/4)`, `r` odd, put `σ_j` at angle `π/n` from the
  hole `ζ_8^{±r}`.
- **The expansion** `[P]`. With `σ_j = h e^{iε}` the reading factors at `−h, ih, −ih, h` are `i\cot(ε/2)`, `i + O(ε)`, `−i + O(ε)` and `−i\tan(ε/2)`. So
  `H = i\cot(ε/2)\,W_{−h}ρ_{X'}(−h) + (i + O(ε))\,W_{ih}ρ_{X'}(ih) + (−i + O(ε))\,W_{−ih}ρ_{X'}(−ih) + O(ε)\,W_hρ_{X'}(h)`,
  and `W_{−h}(X) → 4\,\mathrm{Re}(h^2𝔇(X'))` as `ε → 0`, since `𝔇` is merge-invariant.
- **One weight per point** `[P]`. At all eight parking conjugates the deep-hole weight is the same, `−\mathrm{Re}\,𝔇(Y_j)`. Here `Y_j` is the rest
  (normalised to `k_j = 1`) with its class `k ≡ 5 \pmod 8` negated, because the parking conjugates act on the rest as `ζ_8^r` on the class `1` and
  `−ζ_8^r` on the class `5`. This is H2's "same at all four holes" for Galois parking. `[M]` Checked to `10^{−12}`.
- **The crowd condition** `[C]`. The rigid core follows if, for some `j`, the deep-hole term dominates:
  `|W_{±ih}ρ_{X'}(±ih)| < 4\,|\mathrm{Re}\,𝔇(Y_j)|\cot(π/2n)\,|ρ_{X'}(−h)|`, including the remaining terms. The weights `W_{±ih}` are not `O(1)` a priori,
  and with many points other points also sit near holes, so the holonomy ratios can themselves be of order `n`. Not proved.

**21.5 The template on the real part** `[P]` / `[M]`. *Reviewed by the parallel lane.*
- **Link to 21.4.** There the deep-hole weight is `−\mathrm{Re}\,𝔇(Y_j) = \mathrm{Re}\,s_{μ'}(Y_j)`. So the nonvanishing this item gives is exactly the
  one Galois parking needs.
- **The bound** `[P]`. Let `Y` be `r ≥ 6` distinct antipode-free `2`-power points. `\mathrm{Re}\,s_{μ'}(Y) = 0` is Galois-invariant, since complex
  conjugation is `σ_{−1}` and commutes with every `σ_u`. By H15.1 it reads `(|P_1|^2 − 3)\,\mathrm{Re}(P_1^2) = \mathrm{Re}(\bar P_1P_3)` at every odd
  dilation. With `x = |P_1|^2` and `|P_3| ≤ r`, this gives `\mathrm{Re}(P_1^2)^2 ≤ \min\big(x^2,\ xr^2/(x − 3)^2\big) ≤ \max(9, y_0^4)`, where
  `y_0^3 − 3y_0 = r`. The crossover is at `\sqrt x\,(x − 3) = r`, so the bound is about `r^{4/3}`.
- **The mean** `[P]` (Ramanujan sums over odd dilations), `[M]` verified.
  > **`E_4(Y) := ⟨\mathrm{Re}(P_1^2)^2⟩_{\text{Galois}} = r^2 − r/2 + Q_4/2`,**

  where `Q_4` is the signed count of ordered quartic relations: nontrivial `σ_aσ_b = ±σ_cσ_d`, and `σ_aσ_bσ_cσ_d = ±1`, each counted with its sign.
- **Hence** `[P]`: **`\mathrm{Re}\,s_{μ'}(Y) ≠ 0` whenever `E_4(Y) > \max(9, y_0^4)`.** Generically `E_4 ≈ r^2 ≫ r^{4/3}`.
- **The mirror reading** `[P]`, `[M]`. For chiral `Y`, `\mathrm{Re}(P_1^2)` never vanishes: `v(P_1^2 + \bar P_1^2) = 2v(P_1) + 4` exactly (20.2; exact check
  in `ℤ[ζ_{2n}]`). So the residue `E_4 ≲ r^{4/3}` means that `P_1^2` is nearly imaginary across the orbit. The quartic relations would have to
  imitate a hole-diagonal mirror symmetry, which chirality forbids exactly (20.1).
- `[M]` The template fails mainly for few points or low horizons: about half the samples at `r = 6`, rarely by `r = 10`–`12`, and never in the
  samples with `r ≥ 16` (`n = 128, 256`). Many points is exactly the rigid regime, so 21.5 covers it except for quartic-rich `Y_j`.
- **Reading** `[C]`. Both halves' residues now lie in the quartic relation lattice: short uncharged relations on slices (H15) and a
  strongly negative signed quartic count here. The two-place input still missing for the rigid half is a lower bound on `E_4` for chiral
  sets. The `2`-adic exactness of `\mathrm{Re}(P_1^2)` with the product formula gives only `\mathrm{GM}\,|\cos 2\arg P_1| ≥ 1/(2r)`, which is too weak.

**21.6 The quarter arc: the template's residue is real, and the allowed mirrors pin the phase** `[P]` / `[M]` / `[C]`.
- **A parity floor** `[P]`. In `E_4 = ½‖M‖^2` (exact; `M(C) = m(s) + m(−s) − m(n + s) − m(n − s)` over the `n/8` classes `C = \{±s, n ± s\}`, `s ≡ 2 \pmod 4`,
  `m` the ordered pair-sum counts), the off-diagonal pairs count twice. So `M(C)` has the parity of the diagonal hits:
  - the admissible residues in `C` are one couple `\{σ, iσ\}` (up to sign);
  - `M(C)` is odd exactly when one of `σ, iσ` lies in `Y` and the other does not;
  - hence **`E_4 ≥ ½·\#\{\text{single couples}\}`**.
- **The quarter arc attains it** `[P]`, `[M]`.
  - Take `Y = \{ζ_{2n}^{1+4j} : 0 ≤ j < n/8\}`, so `r = n/8`.
  - Every pair sum is `2 + 4t`, `0 ≤ t ≤ 2r − 2`, with count `m(t) = \min(t + 1, 2r − 1 − t)`, all below `n`. The partner of `t` is `2r − 1 − t`.
  - So `M(C) = m(t) − m(2r − 1 − t) = 1` on each of the `r` classes, and **`E_4 = r/2` exactly**.
  - `[M]`: `4, 8, 16` at `n = 64, 128, 256`, against 21.5's threshold `\max(9, y_0^4) ≈ r^{4/3}` (`38.6, 72.1, 148`).
  - So the template fails on the arc, and no bound `E_4 ≥ c\,r^2` holds for chiral sets. Parity alone gives at most `r/2`.
- **Why: an allowed mirror** `[P]`, `[M]`.
  - The reflections `R_e: σ ↦ ζ_{2n}^e\bar σ` (`k ↦ e − k`) with `e ≡ 2 \pmod 4` preserve chirality. The reflections of the hole square have
    `e ≡ 0 \pmod 4` and swap the offsets (20.1). The axis of `R_e` passes through `ζ_{2n}^{e/2}`.
  - `s_{μ'}` and `P_1^2` have charge `2` and real coefficients, so `R_eY = Y` forces `s(Y), P_1(Y)^2 ∈ ζ_{2n}^eℝ`.
  - Every conjugate `Y^u` is `R_{eu}`-symmetric.
  - The quarter arc is `R_{n/2−2}`-symmetric, with axis at angle `π/4 − π/n`, one step of the `2n`-gon from a hole diagonal. So at the
    conjugate `u`, **`|\mathrm{Re}\,s(Y^u)| = |s(Y^u)|\,|\sin(2πu/n)|`**, and likewise for `P_1^2` (`[M]` to `10^{−11}`).
  - The arc's `P_1` is a Dirichlet kernel, large only where `\sin(2πu/n)` is small, hence `E_4 = O(r)`.
- **Effect on parking** `[P]`.
  - At `u = 1`, `|\mathrm{Re}\,s(Y)| = |s(Y)|\sin(2π/n)`. This is nonzero (H15.6) but `O(|s|/n)`.
  - It cancels the factor `\cot(π/2n) ≈ 2n/π` by which 21.4's deep-hole term leads.
  - So a rest `Y_j` symmetric under `R_{n/2 ± 2}` takes away the leading term of the crowd condition.
- **The counting form of the residue** `[P]` (the parallel lane's identity).
  - Write `s = Σ_νK_νx^ν` over its weights (H15.1). Product to sum gives `(\mathrm{Re}\,s)^2 = ½|s|^2 + ½\mathrm{Re}(s^2)`.
  - Over the odd Galois orbit, the mean of `x^γ` is `ε(γ) = 1, −1, 0` as `x^γ = 1`, `x^γ = −1`, or `x^γ` is a root of unity of order `≥ 4`
    (the kill rule of 19.4). Hence
    > **`\mathrm{mean}(\mathrm{Re}\,s)^2 = ½(D + U + C)`,  `\mathrm{mean}(\mathrm{Im}\,s)^2 = ½(D + U − C)`**,

    with three signed integer counts:
    - `D = Σ_νK_ν^2`, the diagonal;
    - `U = Σ_{ν≠ν'}K_νK_{ν'}ε(ν − ν')`, over uncharged relations;
    - `C = Σ_{ν,ν'}K_νK_{ν'}ε(ν + ν')`, over charge-`4` relations.
  - On a coset the same identity holds with cosine-weighted sums over the frozen angles.
  - `[M]` exact in both lanes (`n = 64, 128`, `r = 6, 7, 8`).
- **The target** `[C]`: **`D + U ± C > 0` for chiral antipode-free sets.**
  - Both halves' residues are `D + U ± C = 0`.
  - This is an exact reformulation: the mean vanishes if and only if `\mathrm{Re}\,s`, respectively `\mathrm{Im}\,s`, vanishes on the whole orbit.
    So it restates the residue rather than reducing it.
  - Even proved, it gives `\mathrm{Re}\,s ≠ 0`, not the size the crowd condition needs: on the arc `|\mathrm{Re}\,s| = O(|s|/n)`.
- **One mechanism** `[D]`: the phase of `s` is pinned by whichever mirror the configuration nearly has.
  - Axis reflections (wrong chirality) can zero `\mathrm{Re}\,s` or `\mathrm{Im}\,s`, but they act only on slices (H15).
  - The allowed `R_e` make it `O(1/n)`, never zero.

*The prize is not proved.*

### H15. When can the deep-hole character be real? Flat cosets never; only short uncharged relations allow it `[P]` / `[M]` / `[C]`

*Joint split (2026-10-06): this lane takes the moving half (slices of moving mechanisms), the other lane the rigid half (§21). Setting: `r`
points `x_1, …, x_r` on the unit circle and `s := s_{(2,1,0^{r−3},−1)}`, the deep-hole character of H1–H2. By H2, an accident type has
`\mathrm{Im}\,s(\text{rest}) ≡ 0` on every hole slice of every moving point. The question is when `s` can be real-valued on a coset.*

**H15.1 Two formulas** `[P]`, `[M]`.
- On the circle, **`s = \tfrac13\big[(|P_1|^2 − 3)P_1^2 − \bar P_1P_3\big]`** (from `𝔇 = P_1^2 − \bar P_1δ`, H1). The other lane checked it by bialternants for
  `r = 4, …, 10`.
- Its weights and multiplicities:
  > **`s = Σ_{i,j,l\ \mathrm{distinct}}x_i^2x_j\bar x_l + 2Σ_{i<j<k,\ l ∉ \{i,j,k\}}x_ix_jx_k\bar x_l + (r − 2)Σ_ix_i^2 + 2(r − 2)Σ_{i<j}x_ix_j`.**

  Four weight types: `(2,1,0,…,0,−1)` (multiplicity `1`), `(1,1,1,0,…,0,−1)` (`2`), `(2,0,…,0)` (`r − 2`), `(1,1,0,…,0)` (`2(r − 2)`).
  For `r ≥ 5` the four multiplicities are distinct. At `r = 4` the second and third coincide (`2 = r − 2`). Every weight has charge `2`.

**H15.2 Folding and Hermitian symmetry** `[P]`. Let `S = c·T` be a connected coset (`T` a subtorus) with relation lattice
`Λ = \{γ ∈ ℤ^r : t^γ = 1 \text{ on } T\}`, saturated because `T` is connected. Write `π: ℤ^r → X^*(T) = ℤ^r/Λ`. Then
`s(ct) = Σ_χS_χt^χ` with folded coefficients `S_χ = Σ_{π(ν) = χ}K_νc^ν`. Since characters of `T` are linearly independent,
> **`s` is real on `S` ⟺ `S_{−χ} = \overline{S_χ}` for every `χ`.**

**H15.3 Theorem (flat cosets are never real)** `[P]`. Call `S` *flat* if `Λ` contains no difference `ν − ν'` of two distinct weights of `s`.
**If `r ≥ 5` and `S` is flat, then `s` is not real-valued on `S`.**

*Proof.*
1. Flatness means folding is injective on weights, so `S_{π(ν)} = K_νc^ν ≠ 0` for every weight `ν`. Hermitian symmetry gives a unique weight
   `ν'` with `π(ν') = −π(ν)`, i.e. `ν + ν' ∈ Λ`, and `K_{ν'}c^{ν'} = K_ν\bar c^{ν}`. The multiplicities are positive integers and `|c^ν| = 1`, so
   `K_{ν'} = K_ν` and `c^{ν+ν'} = 1`. (A self-paired weight, `π(ν) = 0`, has `ν' = ν` and `2ν ∈ Λ`.)
2. For `r ≥ 5` only the type `(2,0,…,0)` has multiplicity `r − 2`. So the partner of `2e_i` is some `2e_{p(i)}`, and `2(e_i + e_{p(i)}) ∈ Λ`.
   Saturation gives `e_i + e_{p(i)} ∈ Λ`. When `p(i) = i` the condition reads `4e_i ∈ Λ`, so `e_i ∈ Λ` by saturation and `2e_i ∈ Λ`.
3. The map `p` is an involution, and its orbits have size at most `2`. With `r ≥ 3`, pick `i, j` in different orbits. Put `w_i := e_i + e_{p(i)}`,
   which is the weight `2e_i` when `p(i) = i`, and likewise `w_j`. They are distinct weights and both lie in `Λ`, so their difference is a
   difference of two distinct weights lying in `Λ`. This contradicts flatness. ∎

**H15.4 Consequences** `[P]` / `[D]`.
- **Only uncharged relations can make the deep-hole character real.** Differences of weights have charge `0`, with entries in `[−4, 4]`:
  `e_a − e_b`, `2e_a − e_b − e_c`, `e_a + e_b − e_c − e_d`, `2e_a + e_b − e_c − e_d − e_f`, and so on. A slice whose relation lattice contains no short
  uncharged vector is flat. In particular, a slice whose only short relation is one four-speed quartic `e_a + e_b + e_c + e_d` (§18.5, H14.2) is
  flat, so that quartic can never make `s` real. (Several charged relations together can generate an uncharged one, for example
  `(e_1 + e_2 + e_3 + e_4) − (e_1 + e_2 + e_5 + e_6)`, so flatness is a property of the whole lattice.) **This closes the four-speed-balance residue on every
  flat slice.**
- **`r = 4` is exactly the multiplicity collision.** With `2 = r − 2`, step 2 may pair `2e_i` with `e_j + e_k + e_l − e_i`. The relation becomes
  `e_1 + e_2 + e_3 + e_4 ∈ Λ` with value `1`, which is the flat family `x_1x_2x_3x_4 = 1` (H2, H15.6). It is real, as H2 found.
- **Route A, sharpened.** An admissible type is safe as soon as some moving point has a positive-dimensional hole slice whose relations among
  the remaining points contain no short uncharged relation. Here the slice's relations are the mechanism's relations `γ' + q e_j`, with `γ'`
  read on the rest.
- **What remains of Route A** is mechanisms in which every moving point's hole slices carry a short uncharged relation among the remaining
  points (or are rigid rotations, H15.6). Θ77.4 is the opposite extreme: types whose short relations are all uncharged are safe by the
  uniform spin. So the residue needs charged relations, to block the spin, together with uncharged ones on every slice.

**H15.5 One-motion slices: the first layer** `[P]`, `[M]`.
- A slice with a single motion `x_i = c_iλ^{w_i}` has a relation lattice of rank `r − 1`. With small speeds it always contains short
  uncharged vectors, so H15.3 does not apply, and the motion is analysed directly.
- *Hypothesis:* the lockstep blocks `B_k` (speeds `v_1 > ⋯ > v_s`) consist of distinct `2`-power roots of unity with no antipodal pair. Write
  `a_k = e_1(B_k)` and `δ_k = s_{(2,1)}(B_k)`.
- Extreme coefficients of the Laurent polynomial `s(λ)`:

  | fastest block | top frequency | top coefficient |
  |---|---|---|
  | `\|B_1\| ≥ 2` | `3v_1 − v_s` | `δ_1\bar a_s` |
  | `\|B_1\| = 1`, `s ≥ 3` | `2v_1 + v_2 − v_s` | `a_1^2a_2\bar a_s` |
  | `\|B_1\| = 1`, `s = 2` | `2v_1` | `a_1^2(\|a_2\|^2 − 1)` |

  The bottom coefficient is the mirror image. In the last row `|B_2| = r − 1 ≥ 2`. `|e_1(B)|^2 ≠ 1` (Θ77.4) holds for every block of at least two
  distinct antipode-free `2`-power points: the coefficient of `1` in `|e_1|^2 − 1` is `|B| − 1 ≥ 1`, and nothing can balance it.
- `[M]` checked on `300` random motions with `2`-power phases. The only `4` mismatches had an antipodal pair inside a block, outside the
  hypothesis.
- All the coefficients are products of the three rigidity characters `e_1(B)` (vanishing sums), `|e_1(B)|^2 − 1` (Θ77.4) and `s_{(2,1)}(B)` (§19.4).
  These are nonzero under the hypothesis. **Hence `\mathrm{Im}\,s ≡ 0` along the motion forces a speed balance of the extreme blocks and one phase
  identity**: for example `v_1 + v_2 + v_{s−1} + v_s = 0` with `c_1c_2c_{s−1}c_s = 1` for singleton extremes, or `v_1 + v_s = 0` with
  `δ_1\bar a_s = a_1\bar δ_s` for larger extreme blocks.

**H15.6 The deep-hole character never vanishes for `r ≥ 6`** `[P]`, `[M]`.
- **Claim:** for `r ≥ 6` distinct `2`-power roots of unity with no antipodal pair, `s ≠ 0`. For `r = 4`, `s = ∏_{a<b}(x_a + x_b)/e_4 ≠ 0`.
- *Proof*, by the §19.4 template:
  1. A zero is an identity with rational coefficients, so it holds at every Galois dilation.
  2. At each dilation, `|P_1|·\big||P_1|^2 − 3\big| = |P_3| ≤ r`, so `|P_1|^2 ≤ \max(3, y_0^2)` with `y_0^3 − 3y_0 = r`.
  3. Flatness makes the mean of `|P_1|^2` exactly `r`.
  4. `\max(3, y_0^2) < r` once `r ≥ 6` (`y_0^2 ≈ 5.55` at `r = 6`). ∎
- *Scope.* This proves `s ≠ 0`, not `\mathrm{Im}\,s ≠ 0`. It settles rotation-only slices, because `s(e^{iφ}X) = e^{2iφ}s(X)` (charge `2`): `\mathrm{Im}\,s`
  vanishing along the rotation forces `s = 0`.

**H15.7 Evidence** `[M]`, one line. Vanishing one-motion slices found numerically at `r = 6` are axis-symmetric, merge-reduced, or have a
degenerate block character. On `19` flat `2`–`3`-dimensional cosets no real-valued coset was found, while a mirror-symmetric control finds them
at every start.

**H15.8 Status** `[C]`.
- **Proved:** the flat-coset theorem, the first layer for one-motion slices, and the nonvanishing of `s` for `r ≥ 6`.
- **Open on the moving side:** mechanisms whose every hole slice carries a short uncharged relation among the remaining points. This is a
  finite list of relation shapes with entries in `[−4, 4]`.
- **Global step.** Axis-symmetric slices do occur for one moving point. Example at `n = 64`: `\{1, 5, 29, 9, 25, 13, 21\}`, with the relations
  `σ_aσ_b = iσ_1^2` for the pairs `(5, 29)`, `(9, 25)`, `(13, 21)`, puts the rest on the imaginary axis when `σ_1 = ζ_8`. So some moving point must
  have a slice outside the list above.
- The rigid half is §21's.

*The prize is not proved.*

## 22. The two ends of the digit tree: Viète's product, the eighth turn, the rotation-plus-twist ladder `[P]` / `[M]` / `[D]`

*Convention as §20: `σ = ζ_{2n}^k`, `n = 2^M`, `θ = πk/n`, `b_t` the binary digits of `k`, `χ_{−4}(k) = ±1` for `k ≡ ±1 \pmod 4`, and `v` normalised by
`v(2) = 1` unless `Λ`-units are said. `[M]` = scratch checks, not committed. The identities of 22.2 are classical (Viète 1593; the
factorisation of `x^n − 1`). What is new is their use as the link between the mirror and the quarter turn.*

**22.1 Each end as a move on a point** `[P]`, `[M]`.
- A Galois element `u = 1 + 2^a` moves a point by its own image `a` doublings down: `σ^u = σ·σ^{2^a}`.
- **The quarter turn** `u_0 = 1 + n/2` multiplies by the bottom of the tower: `σ^{u_0} = σ·σ^{n/2} = i^kσ`.
  - So the top move reads the bottom digit: `+i` on right-handed points, `−i` on left-handed ones.
  - The Galois group is abelian, while the `D_4` of §2 is dihedral. The difference is this digit.
- **The mirror** is `−1 ≡ 1 + 2 + 4 + ⋯ + n \pmod{2n}`, which in `2`-adic digits is `…1111`.
  - So `\bar σ = σ·σ^2·σ^4⋯σ^n`: the mirror uses every level at once.
- **Only the two ends are rigid.** `u` moves the admissible grid rigidly if and only if `u ≡ ±1 \pmod{n/2}`.
  - *Proof.* Comparing `k = 1` and `k = 5` in `uk ≡ εk + c` gives `4(u − ε) ≡ 0 \pmod{2n}`.
  - These eight elements, `⟨−1, u_0⟩ ≅ ℤ/2 × ℤ/4` as Galois elements, act on the grid as the `D_4` of §2, under which `G` is odd.
  - Every other Galois element stretches angles. `[M]` brute force at `n = 32, 64, 128`.

**22.2 Viète's product links the two ends** `[P]`, `[M]`.
> **`2\sin θ·∏_{m=2}^{M}2\cos(πk/2^m) = 2χ_{−4}(k)`** for every odd `k`.

- *Proof.* Apply `\sin 2x = 2\sin x\cos x` a total of `M − 1` times. The chain ends at `\sin(πk/2) = χ_{−4}(k)`.
- *Equivalently,* `x^n − 1 = (x − 1)(x + 1)(x^2 + 1)⋯(x^{n/2} + 1)` evaluated at `x = σ`, where the left side is `−2`. The top point's values at
  every lower level multiply to `−2`.
- For `k = 1` and `n → ∞` this is Viète's `2/π = ∏_{m≥2}\cos(π/2^m)`.
- **Signs.** `\mathrm{sign}\,2\cos(πk/2^m) = (−1)^{b_{m−1}⊕b_m}` (H13.2's Gray code). The XORs telescope from the top digit to `b_1`.
- **The quarter turn as a tower product.** For every odd `k` the handedness cancels (`χ_{−4}^2 = 1`):
  > **`2\cos(u_0θ)·∏_{m=2}^{M}2\cos(πk/2^m) = −2`.**

  - Squared, this is Pythagoras: Viète is its signed square root.
  - `u_0` permutes the factors. It sends `2\sin θ ↦ 2χ_{−4}(k)\cos θ` and `2\cos θ ↦ −2χ_{−4}(k)\sin θ`, negates `2\cos 2θ`, and fixes the deeper factors.
- **Odd = bottom character × even.** With `f(x) = x^2 − 2` and `Π(c) = c·f(c)⋯f^{M−2}(c)`,
  > `2\sin θ = χ_{−4}(k)·2/Π(2\cos θ)`.

  The sine is a rational function of the cosine through the doubling tower, and all of its oddness is the bottom character.
- `[M]` all three identities for all odd `k`, `n ≤ 1024`.

**22.3 The two places read the factorisation of `2` in opposite directions** `[P]`, `[M]`.
- **At `2`** (exact in `ℤ[ζ_{2n}]`, `[M]` at `n = 16, 32, 64`):
  - `v(2\cos 2^jθ) = 2^{j+1}/n` for `j ≤ M − 2`, and `v(2\sin θ) = 2/n`;
  - the valuations form the geometric series `½ + ¼ + ⋯ + 2/n`, and the top sine supplies the exact remainder: the total is `v(2) = 1`;
  - the weight sits at the bottom (`\sqrt2` carries half).
- **At `∞`** (`k = 1`): the top cosines are about `2` each and `2\sin θ ≈ 2π/n`, so the smallness sits at the top. This is 20.3's swap of
  step and turn, read as the order of the factors.
- **The valuation's own digits swap the same way.**
  - `u_0` generates `\mathrm{Gal}(ℚ(ζ_{2n})/ℚ(ζ_{n/2}))`, which is totally ramified of degree `4`.
  - So any `u_0`-eigenvector has `v_Λ ≡ 0 \pmod 4`: the top layer sets the lowest two digits of the valuation.
  - The mirror sets the next digit (20.2). Together they give `v_Λ(G) ≡ 4 \pmod 8`.

**22.4 The split by the Viète sign is the eighth-turn eigensplit** `[P]`, `[M]`.
- **The split.** Each monomial `ζ^K` of `G` has `K ≡ 2 \pmod 4`. Viète one level down gives
  `\sin(πK/n) = χ_{−4}(K/2)/Π'(2\cos(πK/n))`, where `Π'` is the tower product of `ℚ(ζ_n)`.
  - The sign `χ_{−4}(K/2)` is constant along the Galois orbit.
  - The tower product moves with the orbit: up to that fixed sign, it is the reciprocal of the sine of the conjugate angle.
- **The sign is an eigenvalue.** It is the eigenvalue of `v = 1 + n/4`, the Galois square root of the quarter turn (`v^2 = u_0`):
  `v(ζ^K) = i\,χ_{−4}(K/2)\,ζ^K`.
- **The two halves.** Put `E_+ := (G − iG^v)/2`. Then **`G = 2\,\mathrm{Re}\,E_+`, `G^v = −2\,\mathrm{Im}\,E_+`**, and an accident is `E_+ = 0`.
- **What `v` does geometrically.** `σ^v = ζ_8·σ·(−1)^{[k ≡ 5 \bmod 8]}`, so
  > **`G^v(C) = G(ζ_8·(A ∪ −B))`**,

  with `A, B` the points with `k ≡ 1, 5 \pmod 8`. `[M]` `80` configurations, `n = 32`–`128`, `n_1 = 5, 7`, error about `10^{−8}`.
- **Dictionary.** These are one object under five names:
  - the Viète sign, i.e. the handedness one level down;
  - the eigenvalue of `v`;
  - the two sheets `Z = E + c·O` of the top octave (17.5);
  - the class-`5` negation in Galois parking (21.4), whose conjugates `±(1 + rn/4)` are, up to sign, the powers of `v`;
  - the per-point turn by `k_j/8` (18.6).
- **No certificate** `[P]`.
  - `G` and `G^v` are Galois conjugates, so an accident kills both halves at once: `E_+ = 0` is the same statement as `G = 0`.
  - In the coordinates `D` of §9 the split is linear and injective.
  - Sign and magnitude move together along the orbit, so nothing in the split can cancel.

**22.5 The ladder** `[P]`. Put `b = M + 1 − a`. The Galois element `1 + 2^a` is a rotation by `ζ_{2^b}` followed by a digit twist:
> **`σ^{1+2^a} = ζ_{2^b}·σ·ζ_{2^{b−2}}^{(k−1)/4}`**.

The twist multiplies each point by the `2^{b−2}`-th root of unity read off its digits `2, …, b − 1`.
- `b = 2` is the quarter turn, with no twist, so it is rigid.
- `b = 3` is the eighth turn `v`, and the twist is the class-`5` sign (22.4).
- Each rung down adds one digit to the twist, until `u = 5` (`a = 2`) reads digits `2` to `M − 2`.
- So the two ends of 22.1 are joined by a ladder of rotation-plus-twist moves.
- The subgroup `\{u ≡ 1 \bmod 2^a\}` rotates each class of `k \bmod 2^b` rigidly by its own angle. These classes are the leaves of H13.6 and 17.5.

**22.6 Leaves never cancel `2`-adically** `[P]`.
- **The basis.** Put `c_m = 2\cos(π/2^m)`, so `c_m^2 = 2 + c_{m−1}`. The products `c_S = ∏_{m∈S}c_m` over `S ⊆ \{2, …, M − 2\}` form a `ℤ`-basis of
  `ℤ[c_{M−2}]`, the ring of integers of `L`. This is the nested-radical basis.
- **Its valuations.** `L/ℚ_2` is totally ramified of degree `n/8`, so `v_L(c_m) = 2^{M−2−m}` and `v_L(c_S) = Σ_{m∈S}2^{M−2−m}`. This is the binary number
  whose digits mark the levels `S` uses. The `c_S` take the values `0, 1, …, n/8 − 1`, each once.
- **No cancellation.** For integer leaves `z_S`,
  > `v_L(Z) = \min_S\big((n/8)\,v_2(z_S) + v_L(c_S)\big)`,

  with no cancellation between leaves. This is §96–97's `v_L(Z) = (n/8)s + ω`, read through Viète: `ω` is the binary number of the minimising `S`.
- **The top element.** The basis element that uses every level is Viète's product: `∏_{m=2}^{M−2}c_m = 1/\sin(4π/n)`.

**22.7 Reading** `[D]`.
- **The bridge exists and is explicit.** The link between the mirror and the quarter turn is Viète's product, i.e. the factorisation of `2`
  along the doubling tree.
  - Its sign is the handedness.
  - The quarter turn permutes its top factors.
  - The two places weigh its factors from opposite ends.
  - The eighth turn below the quarter turn is the class-`5` twist of parking.
- **It is linear in the leaves.** It reorganises the certificate (sheets, parking twist, subharmonics, leaf valuations) but adds no
  inequality.
- **What is still missing** is unchanged:
  - something non-linear on the leaves, i.e. the digit problem (face (β) of Θ115);
  - on the rigid side, the target `D + U ± C > 0` of 21.6, together with a size bound for the crowd condition.

*The prize is not proved.*

## 23. The joint proof, part 1: the smooth domain (I), the Pfaffian form and the five-point theorem (III) `[P]` / `[M]` / `[C]`

*Joint with the parallel lane. The outline was agreed on 2026-10-07: (I) and (III) are here, (II) and (IV) are in the parallel lane's §24,
and (V) is open. `[M]` = scratch checks, not committed; the scripts are named. Conventions: `σ = ζ_{2n}^k`, `k ≡ 1 \pmod 4`, `n = 2^M ≥ 32`,
`c(x) = x^2 + x^{−2}`, `v = v_Λ` with `v(2) = n`, and `ν_{ab} = v(σ_a + σ_b) = 2^{v_2(k_a − k_b)}`.*

**23.1 (I) The smooth domain and its fold** `[P]`.
- **The five facts used.**
  - (S1) The fold `x ↦ x^2` is `2`-to-`1`, and its fibres are the antipodal pairs.
  - (S2) In characteristic `0`, an integer combination of `2`-power roots of unity vanishes if and only if it is antipodally balanced.
  - (S3) There is one prime above `2`. It is totally ramified, with residue field `𝔽_2`.
  - (S4) Modulo `2` the fold is Frobenius.
  - (S5) Chirality (20.1).
- **The share law.** Let a pair of points first meet after `f` folds. Then `v(σ_a + σ_b)/v(2) = 2^{1−f}`.
  - Viète's product `2\sin θ·∏_m2\cos(πk/2^m) = 2χ_{−4}(k)` factors `2` along the fold tree, with shares `½, ¼, …` (22.2–22.3).
  - A merge, i.e. an antipodal pair, is the one infinite share.
- **The fold squeeze.** `F(S) := ∏_{a<b∈S}(σ_a + σ_b) = V(S^2)/V(S)`: the Vandermonde after one fold, divided by the Vandermonde before it.

**23.2 The certificate as a Pfaffian** (`[P]` for `N = 5` by 23.3; `[M]` for `N = 7, 9, 11`; `[C]` in general. One statement for every
`N`; the five-point reduction below is its corollary).
> **`G(X) = −2\,i^N∏_jc(σ_j)·\dfrac{\mathrm{Pf}(M)}{∏_{a<b}K_{ab}}`**,  `M = \begin{pmatrix}K & B\\ −B^T & 0\end{pmatrix}`,  `K_{ab} = \dfrac{σ_a − σ_b}{σ_a + σ_b}`,  `B_{a·} = g(σ_a) = \big(c,\ σ^{−1},\ 1,\ σ,\ 1/c\big)(σ_a)`.

- **The metric.** `K_{ab} = i\tan\frac{θ_a − θ_b}2` is the Cayley 2-form on the points: the chord divided by the chord to the antipode.
- **The border.** It is the alphabet of five functions: the first harmonics, and the folded shadow `c` with its reciprocal (whose poles are
  the holes).
- **Laplace expansion** (the five-point reduction). With `H := −8i^{−N}G/∏_jc(σ_j)`:
  > `H(X) = Σ_{|S|=5}H(S)\,∏_{b∉S}ρ_S(σ_b)^{−1}`,  `ρ_S(t) = ∏_{a∈S}\frac{t − a}{t + a}`.

  Each `5`-point committee is read by the other points through its holonomy, as in the four-hole law. `[M]`: exact to machine precision
  at `N = 7, 9, 11`, at random complex points and on the circle (`hsubset.py`, `pfaff_form.py`).
- **Readings.**
  - Fewer points than functions give an empty Laplace sum. That is the three-point identity `Φ_3 ≡ 0`, and `Φ_1 ≡ 0`.
  - An antipodal pair has view `K = ∞`. It pairs with itself and divides out: the merge law (§24, II.1).
- **The same interpolation for Schur `P`-functions** `[M]`. `P_{(4,3,2,1)}(X) = Σ_SF(S)∏_{b∉S}ρ_S(σ_b)^{−1}` holds exactly for odd `|X|`. The
  operator multiplies `Q_λ` by `\binom{(N − ℓ')/2}{(5 − ℓ')/2}`, where `ℓ'` is the least odd number `≥ ℓ(λ)`. So `H` lies in the four- and five-part sector.
- **The reduction is a corollary** `[P]`, given the Pfaffian form. Combine two standard identities:
  - the minor-summation (Laplace) expansion of a bordered Pfaffian, `\mathrm{Pf}\begin{pmatrix}K & B\\ −B^T & 0\end{pmatrix} = Σ_{|S|=5}(\text{sign})\det B_S\,\mathrm{Pf}(K_{S^c})`;
  - Schur's Pfaffian, `\mathrm{Pf}\big[\frac{x_a − x_b}{x_a + x_b}\big] = ∏_{a<b}\frac{x_a − x_b}{x_a + x_b}`.

  Then use `−K_{ab}^{−1} = (σ_b + a)/(σ_b − a)`. So the cross product is `ρ_S(σ_b)^{−1}`, with the sign `(−1)^5` per outside point.
- **Proof route for the Pfaffian form** `[C]`. Fix `σ_1, …, σ_{N−1}` and regard both sides as functions of `σ_N`.
  1. *Degree.* `c(σ_N)·H` is a Laurent polynomial of degree `≤ 4` in `σ_N`, since `G` is quadratic in each of the two shadows of `σ_N`. (`H` itself
     has poles at the holes, because `G` does not vanish there; this is the deep-hole formula.)
  2. *Poles on the right side.* The factors `ρ_S(σ_N)^{−1}` (for `N ∉ S`) and `ρ_S(σ_b)^{−1}` (for `N ∈ S`) have poles at the coincidences
     `σ_N = σ_b`, not at antipodes. These cancel between the two committees exchanged by `b ↔ N`.
  3. *Growth.* Every `ρ` tends to `1` at `0` and at `∞`.
  4. *Interpolation.* At the `N − 1` antipodal values `σ_N = −σ_b`, both sides reduce by the merge law to `N − 2` points (induction). Nine
     values determine a polynomial of degree `≤ 4`, so this closes for `N ≥ 11`. `N = 7, 9` remain single finite identities.
  - *Remark.* The four hole values `σ_N^4 = −1` give four more points, since `c(σ_N) = 0` kills every term with `N ∉ S`. Matching the
    surviving terms needs a deep-hole interpolation for `\mathrm{Im}\,s`.

**23.3 (III) The five-point theorem** `[P]`.
> **Theorem.** Take five points `σ_j = ζ_{2n}^{k_j}` with `k_j ≡ 1 \pmod 4` and `n ≥ 32`. Coincident points are allowed, with
> `ν_{aa} := v(2σ_a) = n`. Then
> **`v(G) = v(2) + 20 + Σ_{a<b}ν_{ab}`**. In particular `G_5 ≠ 0` unless two of the points are antipodal.

*Proof.*
1. **Exact identity:**
   > `G·e_5^4 = 2i·∏_{a<b}(σ_a + σ_b)·\hat P`.

   Here `\hat P` is the integer polynomial
   `−s_∅ + s_{1111} − s_{211} + s_{31} − s_{2222} + s_{3221} − s_{332} − s_{41111} + s_{3333} + s_{42222} − s_{43221} + s_{44211} − s_{43333} + s_{44332} − s_{44431} + s_{44444}`,
   a sum of `16` Schur functions in the five points. All degrees are `≡ 0 \pmod 4`, and it is odd under the mirror. The identity was checked by full
   expansion as Laurent polynomials: `8602` monomials, zero difference (`det_identity.py`).
2. **Alternant form:**
   > `\hat P·V = −\det\big[1 + x^8,\ x(1 + x^4),\ x^2(1 + x^4),\ x^3(1 + x^4),\ x^4\big]`.

   This is the decomposability of its 5-form. Equivalently, the five-point cofactor is
   `\hat P/(e_5^2∏(σ_j^4 + 1)) = −\det[c, σ^{−1}, 1, σ, 1/c]/V`. Exact over `𝔽_p` with `p ≈ 2^{61}` (`alt_exact.py`, `decomp.py`).
3. **Characteristic 2.**
   - Reduce the alternant modulo `2` by residue calculus: the divided difference of `ψ(y) = (1 + Ey^3)/(1 + y)^4` is `−\mathrm{Res}_{y=1}`.
   - With `e_i = 1 + x_i`, `e_k` their elementary symmetric functions and `E = x_1⋯x_5`, this gives
     > `\hat P ≡ Φ := (1 + E)(e_4^3 + e_2e_5^2) + E\,e_5\,(e_4^2 + e_3e_5 + e_4e_5 + e_5^2) \pmod 2`.
   - Checked exactly over `GF(2)`: `392` monomials on each side (`phi_vs_phat.py`).
4. **Order 20.**
   - At admissible points, in `𝔽_2[[s]]` with `x_i = (1 + s)^{k_i}`, we have `e_i = s + (1 + s)f_i`, where `f_i = (1 + s^4)^{κ_i} + 1 ∈ s^4𝔽_2[[s^4]]` and
     `κ_i = (k_i − 1)/4`. Expanding,
     > `Φ = s^{20} + s^{12}h_4(f) + s^8(m_{41} + m_{32} + m_{2111})(f) + O(\text{order} ≥ 32)`,

     so `Φ ≡ s^{20} \pmod{s^{28}}` for every choice of digits.
   - This was checked by a truncated `GF(2)` expansion and an independent full sympy expansion (`5375` monomials mod `2`) (`phi_gf2.py`,
     `phi_sym.py`).
   - The correspondence `ζ ↦ 1 + s`, `ℤ[ζ]/2 ≅ 𝔽_2[s]/(s^n)`, is valid for orders `< n`, and `20 < n`.
5. **Conclusion.**
   - `v(\hat P) = 20`, `v(e_5) = 0` and `v(∏(σ_a + σ_b)) = Σν_{ab}`, so `v(G) = n + 20 + Σν_{ab}`.
   - At a merge one factor `σ_a + σ_b` vanishes. ∎

*Reading.* The five-point certificate is `2` × (fold squeeze) × (an odd unit). The unit's first correction sits at relative depth `8`, with
coefficient `[h_4 + m_{41} + m_{32} + m_{2111}](κ \bmod 2)`, a symmetric function of the class-`5`-mod-`8` bits. Committee phases agree modulo `λ^8`.
This is the level-`8` lattice behind every tie excess (§24, IV.4).

**23.4 The characteristic-2 Gram model** `[P]` identity, `[D]` validity, `[M]` data.
- **Definition.** `σ(X) := Σ_{|S|=5}\det(g\ \text{on}\ S)` in `𝔽_2((s))`, with `x_i = (1 + s)^{k_i}`.
- **Gram identity** `[P]`. Cauchy–Binet together with Frobenius gives
  > **`σ(X)^2 = \det\Big(Σ_{x∈X}g(x)\,g(x)^T\Big)`**,

  the Gram matrix, i.e. metric tensor, of the alphabet over the configuration. Its entries are moments: harmonics and their folded
  versions. The fold acts as `s ↦ s^2`, so `σ(X^2) = σ(X)^2`.
- **The model reproduces the size of `G`.** `v(G) = n + 4N + \mathrm{ord}\,σ(X)` whenever the excess `\mathrm{ord}\,σ − m` (with `m` = least
  committee squeeze) stays below `n − \max(ν_{\max}, 20)`.
  - *Reason* `[D]`: the views `W_S`, the chord/anti-chord exchange and the lift of `\hat P` modulo `2` all err at relative depth
    `≥ n − \max(ν_{\max}, 20)`.
  - `[M]`: `70/70` exact (`char2_model.py`, `n = 128`), and `48/48` in the parallel lane's independent build.
- **Nondegeneracy.** `σ ≠ 0` in every test: `N = 5, 7, 9`, random and couple-rich sets, including non-chiral odd sets (parallel lane),
  `gram2.py`. Couples (`ν = n/2`) are exactly where the validity range runs out.

**23.4' The one-body form: every point parked at the hole** `[P]` derivation, `[M]` exact checks.
- **Statement.** In characteristic `2`, the hole-alphabet committee sum is a sum over points:
  > **`σ(X) = Σ_i\dfrac{x_i^2\,𝔇(X∖i) + x_i^{−2}\,𝔇^{ι}(X∖i)}{(1 + x_i)^4}`**,

  where `𝔇 = P_1^2 − \bar P_1δ` is H1's deep-hole character (`𝔇 = −s_{μ'}`) and `𝔇^ι` is its mirror (`x ↦ x^{−1}`).
- **Derivation.**
  - By 23.3(3), each committee determinant is a divided difference, `\det B_S = V(S)\,E_S^{−2}\,ψ_{E_S}[x_S]`.
  - Expanding the divided difference over its points and regrouping by the point `i` gives
    `σ = Σ_i(1 + x_i)^{−4}\,[x_i^{−2}Θ_2(X∖i) + x_i^2Θ_1(X∖i)]`, with `Θ_r(Y) = Σ_{|T|=4}V(T)\,E_T^{−r}`.
  - Cauchy–Binet with Frobenius gives `Θ_r^2 = \det[P_{i+j−2r}(Y)]_{i,j=0..3}`. Here `|Y|` is even, so `P_0 = 0`, and
    `Θ_1 = P_1^2 + P_{−1}(P_1^3 + P_3)`, `Θ_2 = P_{−1}^2 + P_1(P_{−1}^3 + P_{−3})`.
  - Modulo `2`, `P_1^3 + P_3 = 3δ`, so `Θ_1 = 𝔇`.
- `[M]` The one-body form matches the direct computation `9/9` (`N = 5, 7, 9`), and the closed forms match `9/9` (`onebody.py`, `theta_check.py`).
- **Reading.** In characteristic `2` the four holes collapse to `x = 1`, so every point is parked at the hole at once. Each point reads the
  deep-hole character of the other points, i.e. H2's `\mathrm{Re}(h^2𝔇)`, weighted by its own hole distance. So the characteristic-`2`
  certificate is the sum of 21.4's Galois-parking weights over all points.
- **The moment-curve version** `[P]`, `[M]` (parallel lane). Replacing the alphabet by `(1, x, …, x^4)` gives
  `σ_0 = Σ_SV(S) = Ψ(P_1, P_3, P_5, P_7) = Σ_{a<b}(y_ay_b)^3(x_a + x_b)^4`, with `y = x + P_1` (the centred two-body form). It is also the principal
  subresultant of the two FRI sheets of `∏(T + x)`.
  - `σ = u·σ_0 + (\text{relative order} ≥ 8)` for a common unit `u` (Theorem A's unit together with the committee phases).
  - So the two sums have the same order whenever `σ_0` cancels by less than `8` below its least committee.

**23.5 The exact edge law** (couples, the deepest cherries) `[P]` algebra, `[M]` checks.
- **Setting.** For a couple `\{σ, iσ\}` the view is constant: `K(σ, iσ) = −i`. A Schur complement on its block gives
  > `\mathrm{Pf}(M) = −i·\mathrm{Pf}\begin{pmatrix}K' & B'\\ −B'^T & Ω\end{pmatrix}`.
- **The metric is regauged:**
  > **`K'(x,y) = K(x,y)\,ρ_c(x)\,ρ_c(y)`**,  `ρ_c(x) = K(x,σ)\,K(x,iσ)`.

  *Proof.* Put `u = x/σ`, `w = y/σ`. The correction term equals
  `(u − w)\big[(u − 1)(w − 1)(u − i)(w − i)/((u + w)Q(u)Q(w)) − 1/(u + w)\big]`, where `Q(u) = (u + 1)(u + i)`. ∎
- **The border.** `B'(x) = g(x) + i[K(iσ,x)g(σ) − K(σ,x)g(iσ)]`. Up to the factor `ρ_c(x)` and lower columns, the columns `1, x, 1/x, c` are
  unchanged. The hole column `x^2/(x^4 + 1)` rotates inside `\mathrm{span}\{x^j/(x^4 + 1)\}`. This is H10's two-hole law, now exact.
- **The couple's 2-form.** `Ω = i[g(iσ)g(σ)^T − g(σ)g(iσ)^T]`, with `g(iσ) = \mathrm{diag}(−1, −i, 1, i, −1)\,g(σ)`.
- **Checks** `[M]`.
  - `\mathrm{Pf}(M)/(K_{ab}\mathrm{Pf}(M'))` is `1` to `10^{−15}` at `3, 5, 7` other points (`couple_schur_check.py`).
  - For `m` couples plus one lone point, `v(G) = n + 4N + \min` over the committees made of the lone point and two whole couples, whenever
    their number is odd: `46/46` (`couple_sat.py`).
- **Reading.** `ρ_c` is a `2`-adic unit, so couples enter only as whole units. Their deep share is common to all competing committees and
  cancels, and the ties that remain sit at ordinary depth.

**23.6 What remains** `[C]`. This is (V) of §24, in the parallel lane's split form.
- **(G2)** Gram nondegeneracy in characteristic `2` on every odd ultrametric subset of the `2`-adic circle. It involves no horizon and no
  chirality. By 23.4' it reads: `Σ_i\mathrm{Re}(x_i^2𝔇(X∖i))/(1 + x_i^4) ≠ 0`.
- **(P)** The precision bound `\mathrm{ord}\,σ − m < n − \max(ν_{\max}, 20)` for admissible configurations, with couples handled by 23.5. This is
  where the horizon and chirality enter.

*The prize is not proved.*


## 24. The joint proof, part 2: odd harmonics and the merge law (II), reduction to fives and the parity sieve (IV) `[P]` / `[M]` / `[C]`

### (II) Odd harmonics and the merge law `[P]`

*Joint proof, smooth-domain line, with the parallel lane. (I), (III), the Pfaffian form, the char-2 Gram model and the edge law are in §23; (V) is open (§23.6). Points `σ_j = ζ_{2n}^{k_j}`,
`k_j ≡ 1 (mod 4)`, `c(x) = x^2 + x^{−2}`, four-hole law `G = −(i^N/8)∏_jc(σ_j)·Σ_hW_hρ(h)` (H1–H3), `ρ(h) = ∏_j(h − σ_j)/(h + σ_j)`.*

**(II.1) Merge law.** For any configuration `X` and any point `a`:
> **`G(X ∪ \{a, −a\}) = −c(a)^2·G(X)`**, independently of `X`.

*Proof.*
- The moments `P_1, P_3` are unchanged, because `a + (−a) = 0` and `a^3 + (−a)^3 = 0`. So every `W_h` is unchanged.
- `ρ(h)` gains `\frac{(h − a)(h + a)}{(h + a)(h − a)} = 1`.
- `∏c` gains `c(a)c(−a) = c(a)^2`.
- `i^{N+2} = −i^N`. ∎

In the Pell variables this is the theorems lane's `Φ(…, y, −y) = −(y^2 − 2)^2Φ_{N−2}`. An antipodal pair is invisible to every odd harmonic of the
configuration and leaves only its chord factor behind.

**(II.2) The bottom: fewer points than functions** `[P]`.
- `Φ_3 ≡ 0` (H12.2: the three-point identity, from three properties of the square).
- *Alphabet reading* (joint with the parallel lane). The certificate is a Pfaffian, `G = −2i^N∏c(σ_j)·\mathrm{Pf}\begin{pmatrix}K & B\\ −B^{\mathsf T} & 0\end{pmatrix}/∏_{a<b}K_{ab}`, where:
  - `K_{ab} = (σ_a − σ_b)/(σ_a + σ_b)`;
  - the border `B` reads five functions of each point, `(c, 1/x, 1, x, 1/c)`.
- Its Laplace expansion runs over the `5`-point committees. With fewer than five points the sum is empty, so `Φ_1 = Φ_3 = 0`.
- An antipodal pair has view `K = ∞`. It pairs with itself and divides out, which is the merge law (II.1) seen from the Pfaffian.
- Hence `G_N` vanishes on every configuration with `(N − 3)/2` antipodal pairs, and for `N = 5` every pair factor `σ_a + σ_b` divides `G_5`.

**(II.3) Peeling identity.** Take a pair `a, b = aw` near antipodal, with `t := 1 + w`. Exactly:
- *hole factors:* `\frac{(h − a)(h − b)}{(h + a)(h + b)} − 1 = \dfrac{−2aht}{(h + a)(h − a + at)}`, which carries an explicit `2`;
- *chord factor:* `c(b) − c(a) = (w^2 − 1)(a^2 − a^{−2}w^{−2})`, with `w^2 − 1 = t(t − 2)`, so the change is second order;
- *moments:* `δP_1 = at` and `δP_3 = a^3t(1 − w + w^2)`, first order and not suppressed.

Hence
> **`G(X ∪ \{a, b\}) = −c(a)^2\,[\,G(X) + t\,D_a(X) + O(2t, t^2)\,]`**,

where `D_a` is the *moment-derivative certificate*: the four-hole sum of `X` with each `W_h` replaced by its derivative along the
first-order direction of the moments. `W_h` involves `\mathrm{Re}(·)`, so the conjugate moments move too. On the circle `\bar t = t/w = −t + O(t^2)`, and
the direction in `(P_1, P_3, \bar P_1, \bar P_3)` is **`t·(a, 3a^3, −a^{−1}, −3a^{−3})`**. `D_a` obeys the merge law (II.1), because its moments are unchanged by antipodal pairs. For a couple,
`w = i`, `t = 1 + i` and `t^2 = 2i`, so the expansion truncates at `O(2)`. That the parallel lane's exact couple law (Schur complement) is its completion is `[C]`, pending the
match.

### (IV) Reduction to fives and the parity sieve `[P]` / `[M]` / `[C]`

**(IV.1) Unit lemma** `[P]`. For distinct, non-antipodal `2`-power points `x, a`, **`v(x − a) = v(x + a)`**.
- *Proof.* `a/x = ζ^δ` with `v_2(δ) < M`. Then `1 − ζ^δ` and `1 + ζ^δ = 1 − ζ^{δ+n}` are chords of roots of unity of the same order,
  because `v_2(δ) = v_2(δ + n)`. ∎
- So every `K_{ab} = (σ_a − σ_b)/(σ_a + σ_b)` and every `ρ_S(x) = ∏_{a∈S}(x − a)/(x + a)` is a `2`-adic unit.
- The residue field is `𝔽_2`, so every such unit is `≡ 1` modulo the chord `π = 1 − ζ`.
- `v(σ_a + σ_b) = ν_{ab} = 2^{v_2(k_a − k_b)}` in chord units (`v(2) = n`).

**(IV.2) Five-point reduction** (the parallel lane's identity, §23.2: `[P]` at `N = 5`, `[M]` at `N = 7, 9, 11`, `[C]` in general). With `H := −8i^{−N}G/∏_jc(σ_j)`:
> `H(X) = Σ_{|S| = 5}H(S)\,∏_{b ∉ S}ρ_S(σ_b)^{−1}`.

`[M]` re-checked here at `N = 7, 9` on random complex points (relative error `≤ 10^{−12}`).

**(IV.3) Sieve theorem** `[P]` **given (III) and (IV.2)** (the five-point law `v(G_5) = v(2) + 20 + Σ_{\text{pairs}}ν`, §23.3, and the reduction).
- *Setting.* Put `ps(S) = Σ_{a<b∈S}ν_{ab}`, `m = \min_{|S|=5}ps(S)`, and let `𝓜` be the set of minimal `S`.
- *Statement.*
  > **If `|𝓜|` is odd, then `v(G) = n + 4N + m`, and in particular `G ≠ 0`.**
- *Proof.*
  1. By (III), `v(H(S)) = 4n + ps(S)`.
  2. By (IV.1), every cofactor in (IV.2) is a unit.
  3. So `H(X) = π^{4n+m}\,Σ_{S∈𝓜}w_S + (\text{higher})`, where the `w_S` are units.
  4. The bracket is `≡ |𝓜| \pmod π`.
  5. Then use `v(H) = 3n + v(G) − 4N`. ∎
- **Ultrametric symmetry** `[P]` (the parallel lane's observation).
  - The shares are ultrametric. For a cherry `\{a, b\}`, `ν_{ax} = ν_{bx}` for every `x` outside it, so swapping `a` with `b` preserves `ps`.
  - More generally, every automorphism of the depth-labelled digit tree (swapping isomorphic subtrees at a node) preserves `ps`.
  - These automorphisms form a `2`-group `\mathrm{Aut}` that acts on each squeeze level. Hence **`\#\{S : ps(S) = ℓ\} ≡ \#\{\mathrm{Aut}\text{-fixed } S : ps(S) = ℓ\} \pmod 2`**.
- **Odd spine** `[P]`. For odd `N`, `\mathrm{Aut}` fixes a leaf.
  - At a node with an odd number of leaves below it, the children have sizes odd and even. They are not isomorphic, so `\mathrm{Aut}` cannot swap them.
  - Descending along the odd child reaches a single leaf fixed by `\mathrm{Aut}`.
  - So `\mathrm{Aut}`-fixed committees exist at every odd `N`. An all-even fixed profile is a finite condition on the orbit sizes off the spine.
- *Corollary (peeling).*
  - A unique minimiser is `\mathrm{Aut}`-fixed. It contains both or neither point of every cherry, and neither point of the deepest one.
  - Each removal costs `v(c(a)c(b)) = 8`.
  - This is the tropical law of the theorems lane's Θ103 in its untied form.
- `[M]` Every configuration with odd `|𝓜|` obeys the law exactly:

  | `n` | `N` | configurations with odd `\|𝓜\|` |
  |---|---|---|
  | 64 | 7 | 33/33 |
  | 128 | 7 | 25/25 |
  | 64 | 9 | 11/11 |
  | 128 | 9 | 7/7 |
  | 256 | 7 | 8/8 |

**(IV.4) The even case is the generic one** `[M]` / `[C]`.
- **Frequency.** `|𝓜|` is even for about `60%` of admissible configurations at `N = 7, 9`. This is not a rare tie: a minimal committee
  that must take one point of a cherry comes in two copies.
- **Swaps** `[P]`. By the ultrametric symmetry, the non-fixed minimisers come in `\mathrm{Aut}`-orbits of size `2^j ≥ 2`. A swap pair
  `S, S' = S − a + b` (with `\{a, b\}` a cherry) is the case `j = 1`.
- **The excess** `v(G) − (n + 4N + m)`:
  - is always positive (from `8` to `80`). The residue field `𝔽_2` gives only "at least one digit". The multiples of `8` come from the
    *level-`8` lattice* (parallel lane): the weights of different committees agree mod `π^8`, because the five-point unit is
    `\hat Φ = s^{20} \pmod{s^{28}}`, the phases agree mod `λ^8`, and the hole factors agree to order `≥ 12`;
  - was never infinite;
  - is not determined by the swap depth alone.
- **(V) at infinite precision is now settled** by the beat argument of §25: the char-2 certificate never cancels completely. The ties
  only cancel lower beats. What remains of (V) is the horizon, i.e. the size bound (P) of §25.5.

**(IV.5) Elementary forms of the char-2 certificate, moment-curve version** `[P]` / `[M]`. Char 2, points `x = (1+s)^k`. Here `Ω_I(T)`
denotes the sum over `|I|`-subsets `S ⊆ T` of `\det[x^i]_{x∈S, i∈I}`.
- **Constant-column lemma** `[P]` (found by both lanes). If `0 ∈ I`, then `Ω_I(T) = (|T| − |I| + 1)\,Ω_{I∖\{0\}}(T)`.
  - *Proof.* Expand along the column of ones; each `(|I| − 1)`-subset is counted `|T| − |I| + 1` times.
  - Every identically vanishing column sum is of this form (`[M]` all 32 column sets, `|T| ≤ 7`).
  - For odd `N` the constant contributes only the point count.
- **Four power sums** `[P]`, `[M]` (`24/24`). `σ_0 := Σ_{|S|=5}V(S) = Ψ(P_1,P_3,P_5,P_7)`, with
  > `Ψ = P_1^{10} + P_1^7P_3 + P_1^5P_5 + P_1^3P_7 + P_1^2P_3P_5 + P_1P_3^3 + P_3P_7 + P_5^2`,

  the square root of the `5×5` Hankel determinant of the power sums. `P_m` is the point sum of the configuration dilated by `m`.
  - This is the staircase Schur `P`-function `P_{(4,3,2,1)}` mod 2.
  - By (III), `σ` and `σ_0` agree to relative order `8` (§23).
- **Centred two-body form** `[P]`, `[M]` (`18/18`). Translate by the centroid `P_1`; then `y_a = Σ_{b≠a}x_b` and
  > `σ_0 = Q_3Q_7 + Q_5^2 = Σ_{a<b}(y_ay_b)^3(x_a + x_b)^4`.

  - Equivalently, `σ_0 = \mathrm{Pf}` of the alternating Gram form of the centred functions: `⟨1, 1⟩ = N = 1`.
- **FRI-sheet form** `[P]` structure, `[M]` exact `30/30`. `∏(T + x) = A(T^2) + T\,B(T^2)`, and `σ_0 = \mathrm{psc}_{(N−5)/2}(B, A)`.
  - So Euclid's algorithm on the two FRI halves of the vanishing polynomial passes through degree `(N − 5)/2`.
  - Under folding the sheets go to their Frobenius twists, so `σ_0(X^2) = σ_0(X)^2`.
- **Spine decomposition and the tower** `[P]` identity, `[M]` (`175/175` exact).
  - Take `x_0` to be the odd-spine leaf. Then `σ_0 = Ω_{1234}(X − x_0) = Σ_{J_0⊔J_1⊔⋯ = \{1,2,3,4\}}∏_iΩ_{J_i}(E_i − x_0)`, over the even
    branches `E_i` hanging off the spine at strictly increasing depths.
  - The leading assignment is unique in `171/175` and gives the true order in `173/175`.
  - Rings take blocks in pairs: `[3][4]` on the far ring, `[1][2]` on the next, `[1][2][3][4]` on a single big ring.
  - Translation acts by Pascal's triangle mod 2 (Lucas). It keeps the even blocks `2, 4` rigid (Frobenius) and spreads the odd blocks `1, 3`.
  - Among two-column blocks, the only coincidence of column weights is `1 + 4 = 2 + 3`, a shared beat `\cos 5α` (`\sin α\sin4α` and `\sin2α\sin3α`).
    (Other subset sums of `\{1,2,3,4\}` coincide too, e.g. `3 = 1 + 2` and `6 = 2 + 4 = 1 + 2 + 3`, but between blocks of different sizes.)
  - `[M]` In the samples it was the only source of ties (`171/175`, `173/175`). §25 makes ties harmless at infinite precision.

*The prize is not proved.*


## 25. The joint proof, part 3: infinity by beats, horizon by wrap-around `[P]` / `[M]` / `[C]`

*Joint with the parallel lane, 2026-10-08. Char 2 throughout; a point is `x = (1+s)^k ∈ 𝔽_2[[s]]` (§23.4). The certificate `σ` is §23.4's char-2
model of `G`, with `v(G) = n + 4N + \mathrm{ord}\,σ` inside its validity window. `σ_0` is its moment-curve version (§24, IV.5). `[M]` = scratch
checks, not committed: `beats.py`, `beats_hole_check.py` (this lane), `beats_hole.py` (parallel lane).*

**25.1 Beats** `[P]`.
- Each chord `x_a + x_b` is a sum of two *pure tones* `(1+s)^k`.
- A product of chords expands by picking one end of every chord, and the frequencies add. Each pick gives a *beat* `(1+s)^E`, where `E` is the
  sum of the picked frequencies.
- *Pure tones are independent over `𝔽_2`.*
  - For distinct integers `E`, the series `(1+s)^E` are linearly independent.
  - Proof: shift to non-negative exponents; then the coefficient of `s^{E_{\max}}` is carried by the top tone alone.
  - So a finite sum of beats is nonzero as soon as one frequency occurs an odd number of times.

**25.2 Theorem (infinity, moment curve)** `[P]`.
> Let `N ≥ 5` be odd and let `k_1 > ⋯ > k_N` be distinct integers. Then `σ_0 = Σ_{|S|=5}∏_{a<b∈S}(x_a + x_b) ≠ 0` in `𝔽_2[[s]]`.

*Proof.*
- In a committee `S`, the loudest pick takes the higher end of every chord, giving the beat `4k_{s_1} + 3k_{s_2} + 2k_{s_3} + k_{s_4}`. Every other
  pick is strictly quieter.
- Across committees, the maximum needs the four highest frequencies. The fifth member is silent, being the low end of all its chords.
- So the top beat `4k_1 + 3k_2 + 2k_3 + k_4` occurs exactly `N − 4` times, which is odd (§24's constant-column lemma). ∎

`[M]` Top beat and multiplicity `N − 4` confirmed at `N = 5, 7, 9`. No chirality is used.

**25.3 Theorem (infinity, the true alphabet)** `[P]` (parallel lane; checked independently here).
> For `N ≥ 5` odd and any lifts `k_j > 0` (a free choice of representatives mod `2n`; see the remarks), the char-2 certificate `σ ≠ 0`.

*Remarks on the lifts.*
- (a) At infinite precision the statement concerns the series of the chosen lift. At the horizon only `k_j \bmod n` matters (25.5), so the
  choice costs nothing.
- (b) `σ` is invariant under the global inversion `x ↦ 1/x`. In char 2 the column `x` becomes `x^{−1} = u + x`, and the `u` column absorbs the
  `u`. So all-positive and all-negative lifts are equivalent.
- `σ` is not homogeneous, because the alphabet uses `u = x + 1/x`.
- (c) No point sits at the collapsed hole: `k_j ≠ 0` is automatic at admissible points (`k_j ≡ 1 \bmod 4`).

*Proof.*
1. By the constant-column lemma, `σ = Σ_{|S'|=4}\det[u^2, u, x, u^{−2}]` with `u = x + 1/x`.
2. Expanding along `u^{−2} = x^2/(1+x)^4` and multiplying by `∏_j(1 + x_j^4) = ∏_j(1+x_j)^4` gives a finite sum of beats:
   > `σ' = σ∏_j(1 + x_j^4) = Σ_ix_i^2\,T_i\,∏_{j≠i}(1 + x_j^4)`,  with `T_i = Σ_{|R|=3,\ R⊆X∖i}\det_R[x^2 + x^{−2},\ x^{−1},\ x]`.
3. The top beat is `4Σ_jk_j − 2k_N + 2k_1 + k_2 − k_{N−1}`, with multiplicity `1`. It forces `i` = the lowest point, `N`. The other `i` lose
   by margins that need only distinctness:
   - `i = 1` loses by `4k_1 − k_2 − k_3 − k_{N−1} − k_N`;
   - `i = 2` loses by `3k_2 − k_3 − k_{N−1} − k_N`;
   - every other `i ≠ N` loses by `2k_i − k_{N−1} − k_N ≥ k_{N−1} − k_N > 0`.

   Positivity enters only in two picks inside `i = N`: `x_j^4` over `1`, and `x^2` over `x^{−2}`. ∎

`[M]` checks:
- The identity holds exactly in `𝔽_2((s))`.
- The top beat has multiplicity `1` in every brute-force expansion (both lanes).
- The value formula holds for positive exponents; with negative exponents the top beat takes `x_j^4` only for `k_j > 0`.

**25.4 The whole staircase family** `[P]` (parallel lane).
- For odd `k`, the top beat of `Σ_{|S|=k}V(S)` has multiplicity `N − k + 1`, which is odd. For even `k` the sum vanishes identically.
- `[M]` `120/120` nonzero, `96/96` zero.
- The nonvanishing stands as stated.
- The identifications are checked only at `k = 5`: the staircase `P`-function `P_{δ_k}` mod 2 (`[M]` `24/24`), and Euclid normality on the FRI
  sheets via `\mathrm{psc}` (`[M]` `30/30`, §24 IV.5). For `k ≠ 5` they are `[C]`.

**25.5 What remains: the horizon, as wrap-around** `[P]` reduction, `[C]` the bound.
- *Wrap-around.* At level `n`, `(1+s)^n ≡ 1 \pmod{s^n}`, so a beat's frequency matters only mod `n`.
- *Two bases.* The tones `(1+s)^r` (`r < n`) and the monomials `s^j` (`j < n`) are two bases of `𝔽_2[s]/(s^n)`, related by Pascal's triangle mod 2.
  So "some beat class mod `n` has odd multiplicity" is a restatement of `σ ≢ 0 \pmod{s^n}`, not a shortcut.
- *The order of a beat sum.* With representatives `E ≥ 0` (for instance `E ∈ [0, n)`; Lucas fails for negative `E`):
  > `\mathrm{ord}\,Σ_Ec_E(1+s)^E = \min\{j : Σ_Ec_E[\,j ⊆ E\text{ bitwise}\,] \text{ odd}\}`,

  the lowest Lucas digit at which the beat multiset has odd weight.
- *The bound needed* (§23.4, §23.6 (P)). The excess `\mathrm{ord}\,σ − m` must stay below `n − \max(ν_{\max}, 20)`.
  - In beat language: the beat multiset of `σ'` must have an odd Lucas count at a digit inside the horizon window.
- *The subset-sum factor carries no horizon content* `[P]` (parallel lane).
  - The factor `∏(1 + x_j^4)` contributes `4` × (subset sums of the exponents). Mod 2 their generating function is `(1+z)^{4Σ_j2^{v_2k_j}}` times a unit.
  - At admissible points this is `s^{4N}·\text{unit}`, because `1 + (1+s)^{4k} = (1 + (1+s)^k)^4` and `\mathrm{ord}(1 + (1+s)^k) = 2^{v_2k}`.
  - Hence `\mathrm{ord}\,σ' = \mathrm{ord}\,σ + 4N = v(G) − n` exactly.
  - So all of (P) lives in the one-body sum `Σ_ix_i^2T_i/(1 + x_i)^4`.
- *Division of labour.*
  - This lane: the internal Lucas count of each `T_i`, where chirality and the horizon can enter (25.2–25.4 use neither).
  - Parallel lane: the cancellation between different `i` (the `s^{−4}` poles at the collapsed hole, the deep-hole reading of §23.4′), and a
    fold-descent induction from horizon `n/2` to `n`.
  - Template for the descent: the circulant-Hadamard argument in the openai/math collection (#179) (lit., to verify): divisibility at the
    primitive character forces antipodal congruences, then one folds and divides by `2`.

**25.6 Status** `[D]`.
- **Proved.** At infinite precision, in char 2, both the moment-curve certificate and the true certificate (with positive lifts, 25.3) are
  nonzero for every odd configuration of distinct points. The proof is three lines: beats, independence of tones, an odd top beat.
- **Open.** The horizon: the size bound (P) of 25.5, under which the char-2 model computes `v(G)`, and with it (Core₂).
- Beyond (Core₂), the items listed in §0 remain: (Free), the other levels, the hole-blind certificates and the transfer to the prize prime.

*The prize is not proved.*

## 26. The horizon as a Newton polygon: one series, all levels `[P]` / `[T]` / `[C]`

*Joint with the parallel lane, 2026-10-08. Supersedes the window form of the precision bound (§23.4, §25.5) as the statement of what remains.
`[T]` = exact scratch computations, not committed: `newton.py` (the series and its polygon, coefficients mod `2^{20}`), `newton_batch.py`,
`newton_couples.py`, `efat.py`, `np_detail.py`; exact values at roots of unity from `gexact.py`. Normalisation in this section: `v(2) = 1`.*

**26.1 One series** `[P]`.
- Fix integer exponents `k_1, …, k_N` and put
  > **`𝒢(s) := G\big((1+s)^{k_1}, …, (1+s)^{k_N}\big)`**,

  with `i` a constant. Up to a power of `z = 1 + s`, which is a unit, this is a polynomial in `s` over `ℤ[i]`.
- At level `n` the configuration is `x_j = ζ_{2n}^{k_j}`, so
  > **`G_n(X) = 𝒢(π_n)`**,  `π_n = ζ_{2n} − 1`,  `v(π_n) = 1/n`.

  The constant `i = ζ_{2n}^{n/2}` is the same element at every level.
- So all levels of one exponent set are evaluations of one series at the uniformizers of the tower. Admissibility is `n ≥ n_0`.
- *The level is a radius.* `n ↦ 1/n` is the radius at which the series is read.

**26.2 Gauss norm, Newton polygon, ties** `[P]` (standard non-archimedean analysis).
- *Gauss norm.* `V(λ) := \min_j\big(v(g_j) + jλ\big)`, where `𝒢 = Σ_jg_js^j`.
  - `V` is multiplicative and ultrametric, i.e. a valuation on the series converging on the circle `v(s) = λ`.
  - `V` is concave and piecewise linear, and it is the Legendre dual of the Newton polygon `NP(𝒢)` (the lower hull of the points `(j, v(g_j))`).
- *Evaluation.* `v(𝒢(α)) ≥ V(v(α))`. Equality holds when the minimum defining `V(v(α))` is attained at a single vertex.
- *Roots are edges.* The roots of `𝒢` of valuation `λ` correspond to the edge of slope `−λ`, and their number is its horizontal length.
- **Consequence.** `G_n(X)` can vanish only at a level `n` such that `NP(𝒢)` has an edge of slope exactly `−1/n`.
  - At every other level, `v_n(G) = n·V(1/n)` (back in the units `v(2) = n`), read off one vertex.
  - (EXACT) at level `n` means that this vertex is `(j_0, 1)`, with `j_0 = 4N + \mathrm{ord}\,σ` (`σ` = the char-2 model of §23.4).
  - Indeed, mod `2` the series is `2σ'` with `\mathrm{ord}\,σ' = j_0` (§25.5), and every coefficient is even.
- *The generic point.* Let `z` be a principal unit with `v(z − 1) = λ`.
  - Then `v(z^{k_a} − z^{k_b}) = ν_{ab}λ` as long as `ν_{ab}λ < 2`, by `v(w^2 − 1) = 2v(w − 1)` for `v(w − 1) < 1`, and `v(w^t − 1) = v(w − 1)` for odd `t`.
  - So `z^K` has the same ultrametric shape as level `1/λ`.
  - "No edge of slope `−λ`" says that `G(z^K) ≠ 0` at every such `z`. Roots of unity are not special there; they matter only on an edge.
- *Chiral sets* (§27.1, parallel lane). Every beat is `≡ 2 \pmod 4`, so `𝒢(s) = (1+s)^2h([4](s))` with `[4](s) = (1+s)^4 − 1`. For `λ < 1/4`
  the reduction of `[4](s)` on the circle is `s^4`, so `V_𝒢(λ) = V_h(4λ)`: the polygon of `𝒢` is that of `h` stretched by `4`, and every
  vertex below has `j ≡ 0 \pmod 4`.

**26.3 The five-point theorem as a Minkowski sum** `[P]`.
- By §23.3, `G_5 = 2i∏_{a<b}(x_a + x_b)\hat P/e_5^4`. So `NP(𝒢_5)` is the Minkowski sum of the following pieces:
  - the shift by `1` (from the factor `2`);
  - for each pair, the segment `(0,1)–(ν_{ab}, 0)`;
  - `NP(\hat P)`, which lies in `[0, 20]`;
  - `e_5`, a unit.
- *Why each pair is one segment.* `1 + (1+s)^{ν t} = 0` with `t` odd and `1+s` principal forces `(1+s)^ν = −1`, so all `ν` roots have valuation `1/ν`.
- *Why `\hat P` fits.* `\hat P ≡ s^{20} \pmod{2, s^{28}}`, so its polygon lies in `[0, 20]`.
- `[T]` `[1,5,13,21,29]`: the edges have inverse slopes `1, 2, 4, 8, 16`. These are the pair edges at `ν ∈ \{4, 8, 16\}` plus `\hat P`.
- **Reading.** The window `n > \max(ν_{\max}, 20)` of §23 is the largest inverse slope of this polygon.

**26.4 The sieve at every radius** `[P]`, given the five-point reduction (§23.2).
- **The terms.** By §23.2, `G(X) = i^{N−5}Σ_{|S|=5}T_S`, with
  > `T_S = G(S)\,∏_{b∉S}c(x_b)\,ρ_S(x_b)^{−1}`.

  Every factor is clean on `0 < λ < λ_* := 1/\max(ν_{\max}, 20)`:
  - the pair factors (26.3);
  - `\hat P`;
  - `c(x) = x^{−2}(1 + x^4)`, with roots of valuation `1/4`;
  - `ρ_S^{−1}`, whose zeros have valuation `1/ν` and whose poles have valuation `≥ 2/ν` or sit at `s = 0`.
- **One term.** Hence `V_{T_S}(λ) = 1 + (4N + m_S)λ` on `(0, λ_*)`, and the leading form of `T_S` there is `s^{4N + m_S}` modulo `(1 + i)`.
- **The sum.** Leading forms of equal Gauss value add in the graded reduction. So the leading form of `𝒢` is `|M_{\min}|·s^{4N+m}`.
- **Theorem.**
  > If the most-squeezed committees are odd in number, then `V_𝒢(λ) = 1 + (4N + m)λ` on all of `(0, λ_*)`. So `𝒢` has no root of valuation
  > `< λ_*`, and `v_n(G) = n + 4N + m` at every admissible level, `n_0 = 2ν_{\max}` included.
- `[T]` On `78` random chiral sets (`N = 5, 7, 9`), every edge has inverse slope `≤ ν_{\max} = n_0/2`. The same holds on `62` of `64` couple-rich
  sets (`n_0 = 32, 64`). The two exceptions have the shape of 26.5, with inverse slopes `40` and `96`.

**26.5 Ties: two digit rows** `[T]` data, `[C]` general.
- **The shape.** The parallel lane's coarsest anomalies have three couples and a lone point `x_0`.
  - `A`, `C` are sibling couples: `v_2(A − C) = d − 1`, with couples at depth `d`.
  - `x_0` sits at depth `d − 2` from them, and `B` sits at depth `2`.
  - The two minimal fat committees `\{x_0\} ∪ A ∪ B` and `\{x_0\} ∪ C ∪ B` are exchanged by the tree automorphism `A ↔ C`.
- **Survey.** `65` sets, every digit randomised, at `n_0 = 64` (`40`) and `n_0 = 128` (`25`). In every case:
  - `𝒢 = 2\tilde σ + 4\tilde τ + ⋯`;
  - the row `v = 1` starts at `j_0`;
  - **the row `v = 2` starts exactly at `j_2 = 4N + m_{\rm fat}`**: twice the tied minimal fat term, with equal `2`-adic phases;
  - in the three sets inspected point by point, no coefficient of valuation `3/2` occurs in `[100, j_0]`;
  - in all `65`, the exact values at `n_0` and `2n_0` are the ones this two-row picture predicts.
- So the last edge is `(j_2, 2)–(j_0, 1)`, and its inverse slope is the fat excess `e := j_0 − j_2`.

| `e` vs `n_0` | level `n_0` | count |
|---|---|---|
| `e < n_0` | the formal vertex wins: `v = n_0 + j_0` (exact) | `n_0 = 64`: `35`; `n_0 = 128`: `25` |
| `e = n_0` | **resonance**: a genuine tie | `1` (nonzero, excess `32`); also the parallel lane's chiral anomalies `[69,101,89,121,53,85,13]` and `[53,85,5,37,57,89,45]` at `64` (nonzero, excess `24` and `16`) |
| `n_0 < e < 2n_0` | the row-2 vertex wins: `v = 2n_0 + j_2 ≠ 0`, no tie | `4` (`e = 80, 88, 96`) |

- At `2n_0` all `65` are exact.
- `e` takes the values `\{32, 40, 56, 64, 80, 88, 96\}` at `n_0 = 64` and `\{64, 72, 88, 96\}` at `n_0 = 128`. So `e = ν_{\max} + r` with
  `r ∈ \{0, 8, 24, 32, 48, 56, 64\}`, and the range of `r` does not grow with `n_0`.
- **Consequences.**
  - The window `\mathrm{ord}\,σ − m < n − \max(ν_{\max}, 20)` is far from necessary. `[21,53,105,137,5,37,125]` has formal excess
    `\mathrm{ord}\,σ − m = 112 = 3.5ν_{\max}`, yet it is exact at `2n_0`. Its true constraint is `e = 96 < 128`.
  - That set is not a failure of (C0) either: at `n_0` the row-2 vertex gives `v = 260`, which `gexact` confirms.
  - Two more witnesses at `n_0 = 64`, where the old window allows an excess of only `32` (parallel lane): `[253,241,57,13,157,197,173]`
    has excess `64` and is exact at `64` and `128` (`v = 220, 284`); `[221,129,225,233,5,201,173]` has excess `48` and is exact (`204, 268`).
- **Mechanism** `[C]` (heuristic, char 2).
  - A couple `\{a, a(1 + s^ν)^t\}` contributes the 2-form `δ\,g∧D^{(1)}g + δ^2g∧D^{(2)}g + ⋯`, with Hasse derivatives
    `D^{(1)}g = (0, a^{−2}, 0, 1, 0)` (the columns `c`, `1/c` have no first derivative in char 2) and `D^{(2)}c = (1 + a)^4/a^4`.
  - The swap `A ↔ C` moves a couple by `ε` of order `ν/2`. The data say that the first order in `ε` always cancels (`e ≥ ν_{\max}`).
  - Caution `[T]` (`fatchar2.py`). In char 2 the fat committees through `x_0` do not add up to `σ`: for `[69,101,89,121,53,85,13]` their sum has
    order `176` against `\mathrm{ord}\,σ = 168`. The regauging cross terms `g(x_0)∧g(b)∧δ_A∧δ_B∧δ_C` (with `δ_P` the sum of the pair's two
    alphabet vectors) contribute. So `e` belongs to the whole sum, not to the tied pair alone.

**26.6 What remains, restated** `[C]`.
- In place of the window (P), the horizon is three level-free statements about the first two `2`-adic digit rows of `𝒢`:
  - **(R2)** The second row starts at `4N + m_{\rm fat}`.
  - **(E)** `e < 2n_0`. Equivalently, `𝒢` has no root of valuation `≤ 1/(2n_0)`; this is (P-a), exactness at every `n ≥ 2n_0`.
  - **(U)** At a resonance `e = n_0`, the tie does not cancel to all orders: `w ≢ u·ε_{n_0}`, where `ε_{n_0} := π^{n_0}/(−2) = 1 + π^{n_0/2} + ⋯`
    is the Eisenstein unit of the level.
    - At `n_0`, `2uπ^{j_0} + 4wπ^{j_2} = 4π^{j_2}\big(w − u·ε_{n_0}\big)`, with `u` the formal unit of row 1 and `w` that of row 2.
    - A coincidence of `u` and `w` alone does not decide it: in the resonance with excess `32 = n_0/2`, `u ≡ w \pmod{s^{n_0/2}}`, and the
      Eisenstein term `π^{n_0/2}` breaks the tie (parallel lane).
    - The chiral excesses `16`, `24`, `32` are the depths of the first disagreement. In the parallel lane's two mixed failures there is none,
      and `G_{n_0} = 0`.
- (R2) and (E) are statements in characteristic `2` and its second digit, and involve no root of unity. (U) is the only place where the
  coarsest level enters.

*The prize is not proved.*

## 27. The pair law, chirality as one beat class, and the Cauchy–Gram form `[P]` / `[M]` / `[D]`

*This lane, with the parallel lane's contributions marked. Points `σ_j = ζ_{2n}^{k_j}`, `K_ab = (σ_a − σ_b)/(σ_a + σ_b)`, border
`g = (1, c, σ^{−1}, σ, 1/c)` with `c = σ^2 + σ^{−2}`, and `G = −2i^N∏c·\mathrm{Pf}(M)/∏_{a<b}K_ab` with `M = [[K, B], [−B^T, 0]]` (§23.2).
`[M]` = scratch checks, not committed: `fold_descent2.py`, `newton_annulus.py`, `tree_matching.py`, `fixed_sieve.py`, `conj_couples.py`.*

This is the companion to §26, the parallel lane's Newton-polygon form of the horizon. It gives the exact algebra underneath: what a pair
contributes, where chirality enters, and the certificate as a Gram matrix in the Cauchy kernel. All of it holds at infinity, i.e. as
identities in the points. The bound enters only through the divisibility of 27.4.

**27.1 Chirality is one beat class** `[P]`.
- *Identity.* For every odd `N` and all points, **`G(iX) = −G(X)`**.
  - Rotation by `i` multiplies the border columns by `(1, −1, −i, i, −1)`, whose product is `1`.
  - `K` is homogeneous of degree `0`.
  - `∏c ↦ (−1)^N∏c = −∏c`.
- Hence every monomial `∏σ_j^{e_j}` of `G` has total degree `Σe_j ≡ 2 \pmod 4`.
- *Chiral sets* (`k_j ≡ 1 \pmod 4`): every beat `E = Σe_jk_j` is `≡ 2 \pmod 4`. So
  > **`G_n(X) = ζ_n·H(ζ_{n/2})`**, an element of `ζ_n·\mathbb Q(ζ_{n/2})`.

  - The certificate at level `n` is a number two levels down, twisted by `ζ_n`.
  - As a power series, `f(s) = (1+s)^2·h([4](s))` with `[4](s) = (1+s)^4 − 1`, i.e. `f` factors through the isogeny `[4]`.
- *Mixed sets*: the beats fall into the two classes `0` and `2 \pmod 4`. Then `G = H_0 + ζ_nH_2` with `H_0, H_2 ∈ \mathbb Q(ζ_{n/2})`.
  - `\{1, ζ_n\}` is a basis of `\mathbb Q(ζ_n)` over `\mathbb Q(ζ_{n/2})`, so `G = 0 ⟺ H_0 = H_2 = 0`.
  - `[M]` Mixed configurations with `G = 0` exist at their coarsest level, e.g. `[277, 463, 223, 497, 289]` (`n = 32`) and
    `[37, 69, 123, 155, 89, 121, 71]` (`n = 64`).
  - No chiral vanishing was found.
- *The two axis projections* `[P]`. Write `y_j = σ_j + σ_j^{−1} = 2\cos θ_j` and `w_j = i(σ_j − σ_j^{−1}) = −2\sin θ_j`. `G` is a polynomial
  in these (the two sides of §23).
  - Rotation by `i` acts as `(y, w) ↦ (w, −y)`.
  - For a chiral set, the `2N` numbers `±y_j, ±w_j` are pairwise distinct, except that a couple `\{σ, ±iσ\}` swaps `y` and `±w`.
    - `y_a = ±y_b` forces `k_a ≡ −k_b` or `n − k_b` (both class `3`), or an antipode.
    - `w_a = ±w_b` has the same four solutions, so it forces the same (completed by the parallel lane).
    - `y_a = ±w_b` forces `k_a ≡ k_b ± n/2` (a couple) or a class-`3` partner.
  - A mixed set can repeat a projection: a conjugate pair `σ, \bar σ` shares its cosine.
- *The conjugate-couple identity* `[P]`: a symbolic identity in `x` and `y`, verified with sympy from the two-sided formula of §23. It also holds at generic
  complex points to relative size `10^{−14}`.
  > `G(x, ix, 1/x, −i/x, y) = G(x, ix, −1/x, i/x, y) = 0` for all `x, y`.

  - A couple together with its conjugate couple, or with the conjugate's antipode, kills the five-point certificate. A single
    reciprocal pair `x, 1/x` does not.
  - This is the `N = 5` mixed vanishing above: `X = \{15, 31\} ∪ \{49, 33\} ∪ \{21\}` mod `64`, with `\{49, 33\} = \overline{\{15, 31\}}` (`k ↦ −k`).
  - In the `N = 7` mixed vanishing the couple `\{123, 27\}` is `−\overline{\{37, 69\}}`, so by the five-point reduction every committee
    containing both couples vanishes. The remaining terms cancel at a resonance of §26.5 `[M]`.
  - A chiral set never contains a couple and its conjugate, since conjugation changes the class mod 4. This is the first concrete place
    where chirality removes a mechanism of vanishing.

**27.2 The pair law: Schur's four-point identity** `[P]`.
- Eliminate any pair `\{a, b\}`, not only a couple, by the Schur complement of its `2×2` block, with `κ = K_ab`:
  > `\mathrm{Pf}(M) = K_ab·∏_pρ_p·\mathrm{Pf}\begin{pmatrix}K_{X∖ab} & \tilde B\\ −\tilde B^T & Ω_{ab}\end{pmatrix}`, where
  > - `ρ_p = K_apK_bp`;
  > - `\tilde B(p) = [g(p) + (K_bpg(a) − K_apg(b))/κ]/ρ_p`;
  > - `Ω_{ab} = g(b)∧g(a)/κ`.
- *Proof.* The Schur complement of the `K`-block is `K_pq + (K_bpK_aq − K_apK_bq)/K_ab`. Schur's Pfaffian on the four points `\{a, b, p, q\}`
  reads
  > `K_abK_pq − K_apK_bq + K_aqK_bp = K_abK_apK_aqK_bpK_bqK_pq`.

  Dividing by `K_ab` turns the complement into **`K_pqρ_pρ_q`**: a gauge transformation of the same kernel. The diagonal gauge is pulled out
  of the Pfaffian. ∎
- §23.5's edge law is the case `b = ia`, where `κ = −i`.
- In words: eliminating a pair leaves the Cauchy kernel unchanged up to gauge. The pair survives only as a rank-2 form on the five
  border functions and as first-order shifts of the other rows.

**27.3 The matching expansion and the Cauchy–Gram form** `[P]`.
- *Matching expansion.* Iterate 27.2 along a perfect matching `\mathcal P` of `X ∖ x_0`. What remains is a `6×6` Pfaffian, so
  > `G ∝ \tilde b(x_0) ∧ Ω ∧ Ω`, with `Ω = Σ_{P∈\mathcal P}\hatΩ_P` and each `\hatΩ_P` of rank 2.

  So `G` is a sum over **fat committees** `\{x_0\} ∪ P ∪ P′`: one point and two matched pairs.
- *Cauchy–Gram form.* With `\tilde K = [[K, 1], [−1^T, 0]]` (the border `1` is the point `x = 0`, since `K(x, 0) = 1`):
  > **`G = ±2i^N∏_jc(σ_j)·\mathrm{Pf}_4(W)`**, with `W(f, g) = Σ_{a,b}f(σ_a)\,\dfrac{K_{ab}}{κ_aκ_b}\,g(σ_b)` and `κ_a = ∏_{c≠a}K_{ac}`.

  Here `\mathrm{Pf}_4(W) = W(c,σ^{−1})W(σ,c^{−1}) − W(c,σ)W(σ^{−1},c^{−1}) + W(c,c^{−1})W(σ^{−1},σ)`.
  - *Proof.*
    - `\mathrm{Pf}\begin{pmatrix}\tilde K & B′\\ −B′^T & 0\end{pmatrix} = \mathrm{Pf}(\tilde K)\,\mathrm{Pf}(B′^T\tilde K^{−1}B′)` for an invertible `\tilde K`.
    - `\mathrm{Pf}(\tilde K) = ±∏K` by Schur.
    - The entries of `\tilde K^{−1}` are Pfaffian cofactor ratios, and both Pfaffians are Schur products, which gives
      `(\tilde K^{−1})_{ab} = ±K_{ab}/(κ_aκ_b)` (the parallel lane's closed form).
    - `[M]` Checked at `N = 5, 7, 9, 11` on random complex points. ∎
  - *Residue reading.* `κ_a = 2σ_aρ_X′(σ_a)`, with `ρ_X(t) = ∏_j(t − σ_j)/(t + σ_j)`. So `W` is a double residue sum of
    `f(t)g(u)/(ρ_X(t)ρ_X(u))·(t − u)/(t + u)` at the points. Moving the residues to the poles of `f` and `g` (the holes, `0` and `∞`) returns
    the four-hole law.
- *Literature* `[D]`.
  - `G/∏c` is Okada's generalized Schur `P`-function with the Laurent border `(1, c, σ^{−1}, σ, 1/c)`
    (arXiv 1904.03386, Def. 1.2, a Nimmo-type Pfaffian). The Cauchy–Gram form is its Schur-type Pfaffian formula, and the matching expansion
    is a Józefiak–Pragacz–Nimmo-type expansion.
  - Littlewood's core–quotient theorem (a Schur function on an alphabet closed under `μ_t` vanishes unless the `t`-core is empty, and
    otherwise factors in the variables `x^t`) is the symmetric-function form of the fold. The merge law is its `t = 2` case.

**27.4 The bound is divisibility; the tree-matching sieve** `[P]` / `[M]`.
- §26 reads every level from one series `𝒢(s)`. In this language, the bound adds only one relation.
  - `ℤ_2[ζ_{2n}] = ℤ_2[s]/((1+s)^n + 1)`, and `(1+s)^n + 1 = s^n + Σ_{0<j<n}\binom nj s^j + 2`, with `v_2\binom nj = \log_2 n − v_2(j)`.
  - So the level-`n` value differs from infinity only through **`s^n ≈ −2`**: Kummer's carries in the binomials of `n`.
  - `𝒢` has `μ = 1` and `λ = 4N + \mathrm{ord}\,σ`. The fold is the isogeny `[2](s) = (1+s)^2 − 1`, so `𝒢_{X^2} = 𝒢_X∘[2]`.
- *The edge.* The coarsest admissible level `n_0` of a configuration is where its closest pairs are couples. One fold makes them antipodal
  (the merge law); two folds make them coincide. So `n_0` is the configuration's own horizon. It is the only admissible level at which the closest pairs carry half of `v(2)`: a couple's
  chord is `1 − i` up to a unit, with `v(1 − i) = v(2)/2` (correction by the parallel lane).
- *Tree-matching sieve* `[M]`.
  - Use 27.3 with the digit-tree matching: siblings paired deepest first, `x_0` the odd-spine leaf.
  - Whenever the cheapest fat committee is attained an odd number of times, `v(G) = n + 4N + \min_{\rm fat}` exactly: 270/270 at `N = 7, 9` and `n = 64, 128`.
  - The count is odd in 67–89% of configurations, against about 27% for the plain committee sieve. The rest are swaps of two sibling pairs, the same structure one level up.
- `[M]` The number of cheapest Aut-fixed 5-sets (unions of tree-automorphism orbits) was odd in 330/330 cases. This is not a valuation law: it held with equality in 300/330.

**27.5 Status** `[D]`.
- **Proved.**
  - Chirality confines `G` to one beat class (27.1).
  - Eliminating any pair is a gauge transformation of the Cauchy kernel (27.2).
  - `G` is the Pfaffian of a `4×4` Gram matrix in that kernel (27.3).
  - The bound adds only the divisibility `s^n ≈ −2` (27.4). With §26's single series, its Iwasawa invariants are `μ = 1` and `λ = 4N + \mathrm{ord}\,σ`.
- **Open.** As in §26.6: (R2), (E) and (U).
  - This lane takes (U), the resonance at the edge.
  - 27.1 is where chirality must enter: mixed sets vanish at resonance only when both of their beat classes vanish.

*The prize is not proved.*

## 28. Mechanisms at the horizon: the unit Wronskian, the Frobenius tangent and the cancellation cascade `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08, with the parallel lane's contributions marked. Char 2 unless stated. `[T]` = exact scratch computations, not
committed: `tiepieces.py`, `tie5.py`, `escan.py`, `escan2.py`, `escan3.py`, `esample.py`, `ecensus.py`, `rsplit.py`, `gmod.py`, `sqsearch.py`.
Notation of §26: `e = j_0 − j_2` is the inverse slope of the last Newton-polygon edge; (E) is `e < 2n_0`.*

**28.1 The unit Wronskian** `[P]` (both lanes: the parallel lane found the reduced minor `x_0^{−10}` for `\{u^2, u, x, u^{−2}\}`).
- Let `J_j = D^{(j)}g` be the Hasse derivatives in `x` of the alphabet `g = (c, x^{−1}, 1, x, 1/c)`, with `c = (x + 1/x)^2` and `1/c = x^2/(1+x)^4`. Then:
  - `J_1 = (0,\ x^{−2},\ 0,\ 1,\ 0)`;
  - `J_2 = \big((1+x)^4/x^4,\ x^{−3},\ 0,\ 0,\ (1+x)^{−4}\big)`;
  - `J_3 = (0,\ x^{−4},\ 0,\ 0,\ 0)`;
  - `J_4 = \big(x^{−6},\ x^{−5},\ 0,\ 0,\ x^2(1+x)^{−8}\big)`.
- **`\det[J_0, J_1, J_2, J_3, J_4] = x^{−10}`, a unit.**
  - Proof: expand along the constant column, then along the column `x`. What remains is `x^{−4}` times a `2×2` minor equal to `x^{−6}`.
- *Reading.* In char 2 the alphabet curve is classical: its osculating flag is full at every point and it has no inflection. In jet coordinates at any
  point, a committee is a Vandermonde of displacements times this unit, plus higher generalized Vandermondes:
  > `σ(X) = x_a^{−10}\big[Ψ(X) + Σ_{J ≠ \{0,…,4\}}c_J(a)\,S_J(X − a)\big]`.

  This is the structural form of `σ = u·σ_0 + (\text{higher})` (§23.4′).

**28.2 A couple is a tangent, and the tangent is a function of `x^2`** `[P]`.
- A couple `\{a, a'\}` with `h = a' − a` contributes the 2-form `ω = g(a)∧g(a') = h\,g∧J_1 + h^2\,g∧J_2 + ⋯`.
- The six coordinates of `Θ := g∧J_1` are `c\,x^{−2}`, `c`, `x^{−2}`, `1`, `x^{−2}/c` and `1/c`. The `e_2∧e_4` coordinate is `x^{−1} + x^{−1} = 0`.
- **All six are functions of `y = x^2`**: `c = y + 1/y` and `1/c = y/(1+y)^2`. So the osculating line of the curve is Frobenius-invariant.
- *Consequence.* Moving a couple's base point by `ε` changes `Θ` only through `ε^2`:
  > `Θ\big((a+ε)^2\big) − Θ(a^2) = Σ_{k≥1}ε^{2k}D_y^{(k)}Θ(a^2)`.

  There are no odd powers. A swap of sibling couples, with `\mathrm{ord}\,ε = ν'`, therefore cancels at least to relative order `2ν'` at the level of the
  tangent terms. For sibling couples of depth `d`, `ν' = ν_{\max}/2`, which explains the floor `e ≥ ν_{\max}` observed in the three-couple shape (28.3).
- *Frequencies in char 0.* `1/c(aw) − 1/c(a) = a^2(w^2 − 1)(1 − a^4w^2)/\big((1+a^4)(1+a^4w^4)\big)`. The numerator moves with `w^2 − 1`, and `w^4`
  enters only through the hole distance `1 + b^4`, i.e. `Φ_8(b/a)`. In char 2, `1 + x^4 = (1 + x^2)^2` and the alphabet has frequencies `1` and `2` only.

**28.3 The cancellation cascade** `[P]` decomposition, `[T]` cascade.
- **Shape.** Three couples `A, B, C` (with `A, C` siblings) and a lone point `x_0`. Write `Q = A ∪ C`, `δ_P = g(p) + g(p')` and `ω_P = g(p)∧g(p')`.
- **Decomposition** `[P]`. `σ = [Ω(x_0)Ω(B)Ω(Q)]_5 = T_1 + T_2 + T_3 + T_4 + T_5`, where:
  - `T_1 = [x_0, B, A]` and `T_2 = [x_0, B, C]` are the tied fat committees;
  - `T_3 = [x_0, A, C]`;
  - `T_4 = g(x_0)∧ω_B∧δ_A∧δ_C`;
  - `T_5 = (g(x_0) + g(b) + g(a))∧δ_B∧δ_A∧(g(c) + g(a))∧δ_C`.

  Proof: the cluster formula `Ω(Q) = ∏(1 + d_x)(1 + g_0∧D)`, with `e_2(Q) = ω_A + ω_C + δ_A∧δ_C`. Exact to precision on every set tested.
- **The orders are fixed by the tree** `[T]`. Relative to `m_{\rm fat}`, for every digit choice:

  | `d` (`n_0 = 2^{d+1}`) | `T_3` | `T_4` | `T_5` |
  |---|---|---|---|
  | `5` (`64`) | `+56` | **`+64 = n_0`** | `+104` |
  | `6` (`128`) | `+136` | **`+128 = n_0`** | `+216` |
  | `7` (`256`) | `+296` | **`+256 = n_0`** | `+440` |

- **The cascade** `[T]`. Scans at `d = 5`:
  - every chiral `a \bmod 32` with every sign pattern (`128` sets);
  - the deepest branch, with `a \bmod 64` and couple widths up to `63` (`1024` sets).
  - The bare tie `T_1 + T_2` cancels to about `2ν' = ν_{\max}`, plus multiples of `8`.
  - If the digits allow, the partial sum then locks onto the next piece at exactly that piece's order and cancels it.
  - Observed chains: `T_1 + T_2 → 160 (= T_3) → 168 (= T_4) → 200`, or `→ 208 (= T_5) → 216`.
  - Each further step happens for exactly half of the remaining digit choices. On the deepest branch the counts of `e = 32, 64, 88, 96, 112` are
    `512, 256, 128, 64, 64` of `1024`.
  - The chain cannot run past the last piece by more than its remainder. Maximum `e = 112 = 3.5ν_{\max} < 2n_0 = 128`.
- **Resonance is the lock on `T_4`.**
  - `T_4`, the two sibling couples' difference vectors wedged together, sits at relative order exactly `n_0` at every `d`.
  - So `e = n_0` is the cascade stopping on `T_4`. This is the parallel lane's virtual couple at `n_0`, now an explicit 5-form.
- At `d ≥ 6` the bare tie (`ν_{\max} + 8k`) stops the chain before `T_3, T_4`. Observed: `e ∈ \{64, 72, 88, 96\}` at `d = 6` and `e = 128 = ν_{\max}` at `d = 7`.
- `[T]` Census, for scale. About `3000` configurations (random, couple-rich, `N = 5`–`11`, `n_0 = 32`–`128`).
  - The fat sieve is exact in char 2 whenever the count is odd.
  - The worst `e/ν_{\max}` is `3.5`, in the cascade above. The worst outside it is `3.0`.
  - Every `e` is a multiple of `8` and below `4ν_{\max}`.
  - In `41` of `42` inspected cases, the binary digits of `e/4` sit at levels `ν` present in the tree, or at `2` (the depth-`8` unit correction of `\hat P`).

**28.4 Why the ladder stops** `[C]`, with a `[P]` step.
- Read 28.2 at `k = 1, 2, 3`: `e = 2kν' + r_k`, where `r_k` is the relative order of `D_y^{(k)}W(a^2)` and `W` is the linear functional of `Θ` that the tie sees.
- *Degree step* `[P]`. `W(y)` is rational, with numerator of degree `≤ 4` over the denominator `y^2(1+y)^2`. If `D^{(1)}W`, `D^{(2)}W` and `D^{(3)}W` all vanish,
  then `W ∈ \mathbb F(y^4)`, and with this denominator that forces `W` constant.
  - Over the perfect closure, `\mathrm{div}(W) ∈ 4\,\mathrm{Div}`. The pole orders `2 − \mathrm{ord}_0N` and `2 − \mathrm{ord}_1N` must then be `≡ 0 \pmod 4`,
    so `N = \text{const}·y^2(1+y)^2` and `W` is constant (parallel lane's phrasing).
- So some `k ≤ 3` survives, and `e ≤ 6ν' + r_k = 3ν_{\max} + r_k`. Then (E) follows from `r_k < ν_{\max}`.
- *Open.*
  - That the tie is captured by one such `W`.
  - The bound `r_k < ν_{\max}`. `r_k` measures how close `a^2` is to a zero of `D^{(k)}W`. Chirality should keep it bounded if those zeros are at
    anti-chiral (mirror) positions, as in 28.5.

**28.5 The zeros of the certificate: square mirrors, axis symmetry, and the split** `[P]` / `[T]` / `[C]`.
- **(SQ)** (the parallel lane's conjecture). If `G_n(X) = 0`, then some pair satisfies `x_ax_b ∈ μ_4`, i.e. `k_a + k_b ≡ 0 \pmod{n/2}`.
  - Chiral sets have no such pair, since `k_a + k_b ≡ 2 \pmod 4`. So (SQ) at every level implies (Core₂) without any exactness statement.
- *Falsification search* `[T]`.
  - Setup: mixed configurations (both classes mod 4), admissible, tested at `n_0`, `2n_0` and `4n_0` up to `n = 256`; `N = 5, 7, 9`; random and
    couple-rich trees.
  - Exact zero test: `G` in `\mathbb F_p[x]/(x^n + 1)` for two primes near `2^{20}`, validated against exact arithmetic (`30/30`).
  - **`236` zeros, every one with a mirror pair**; `67` of them at non-coarsest levels.
  - **About `12,200` mirror-free level evaluations, no zero.**
- The parallel lane's independent search: `3800` mixed mirror-free sets (`N = 5, 7`, `n = 32, 64`, random and couple-rich), no zero.
- **The sharper form (Z)** `[C]` (this lane), with every zero found as evidence (`432` in all, at `N = 5, 7, 9`):
  > `G_n(X) = 0` if and only if `X` minus one point splits into `(N−1)/2` pairs mirrored in the **real axis** (`x_ax_b = 1`), or all into
  > pairs mirrored in the **imaginary axis** (`x_ax_b = −1`).

  Diagonal mirrors (`x_ax_b = ±i`) occur in zeros only on top of a full axis pairing.
- **The "if" direction** `[P]`. Write `q(Y) = (Q_1(Y), Q_2(Y))`, so that `G = q(Y)^TMq(W)` with `M = \begin{pmatrix}2(N−1) & 1\\ 1 & 0\end{pmatrix}`.
  - *The ± pair law.* Adding a pair `\{t, −t\}` to a multiset acts by
    > `q(Y ∪ \{t, −t\}) = (2 − t^2)\begin{pmatrix}1 & 0\\ −t^2 & 1\end{pmatrix}q(Y)`.

    Proof: `P_Y` gains the factor `T^2 − t^2 ≡ 2 − t^2 \pmod{T^2 − 2}`; `e_1` is unchanged, `e_2 ↦ e_2 − t^2` and `e_3 ↦ e_3 − t^2e_1`.
  - *A single point.* `q(\{w\}) = (e_1 − e_1,\ e_3 − e_2e_1) = (0, 0)`.
  - A real-axis pair `(x, 1/x)` gives `w`-values `±w`, so `q(W) = 0`. An imaginary-axis pair `(x, −1/x)` gives `y`-values `±y`, so `q(Y) = 0`.
    Either way `G = 0`.
  - The conjugate-couple identity of §27 is the case `N = 5`: `\{x, 1/x\}` and `\{ix, −i/x\}` are two real-axis pairs.
- **The split** `[T]` (`15,600` level evaluations, `N = 5, 7, 9`, no exception).
  - (Z1) If `G = 0`, then `q(Y) = 0` (`133` cases) or `q(W) = 0` (`63` cases).
  - (Z2) A vanishing `q` comes only from a full axis pairing.
  - Over `\mathbb C` both statements fail for dimension reasons: `\{q = 0\}` has codimension `2`, while the paired locus has codimension
    `(N−1)/2`. So both must use the arithmetic of `2`-power roots of unity.
- **(Z2) is a cube identity** `[P]`.
  - Put `α = P_Y(\sqrt2)` and `β = P_Y(−\sqrt2)`, the four-hole products, nonzero since no point sits on a hole. Then
    `2\sqrt2\,Q_1 = \sqrt2(α + β) + e_1(α − β)` and `2\sqrt2\,Q_2 = \sqrt2\,e_2(α + β) + e_3(α − β)`.
  - So `q(Y) = 0` forces `e_1e_2 − e_3 = s_{21}(Y) = 0`, i.e. the trigonometric cube identity
    > `\big(Σ_j2\cos θ_j\big)^3 − 3Σ_j2\cos θ_j = Σ_j2\cos 3θ_j`,

    and for `W` its sine version `S_1^3 − 3S_1 + S_3 = 0`.
  - `[T]` `s_{21}(Y)` and `s_{21}(W)` never vanished on `1148` chiral sets, nor on axis-pair-free mixed sets.
  - `s_{21} = P_{(2,1)}` has a three-committee reduction with clean product terms, since `y_a ± y_b = (x_a ± x_b)(1 ± 1/(x_ax_b))`.
    `[T]` An odd count gives `v(s_{21}) = m_3 + 6` exactly (`95/95`). Even counts give ties, the same phenomenon one size down.
- **What the split does and does not do** `[D]`.
  - It explains the zeros of mixed sets completely: axis symmetry up to one point.
  - For chiral sets, `G = Q_1(Y)Q_1(W)\,\big(R(Y) + R(W) + 2(N−1)\big)` with `R = Q_2/Q_1`. So (Core₂) is exactly (Z1) on chiral sets.
  - `[T]` `R(Y)` and `R(W)` are small but cancel by exactly `v(2)` at leading order (`W ≡ Y \bmod (1 − i)`), and the `2(N−1)` term is deeper still.
  - The content is the char-2 model of the quarter-turn trace `R(Y) + R(W)`.
- **The Galois form of what remains** `[P]` (parallel lane).
  - For chiral `X`, the Galois element `τ_0: ζ ↦ ζ^{1+n/2}` fixes `i` and multiplies every point by `i^{k} = i`. So it is the rotation:
    `Y^{τ_0} = W`, `W^{τ_0} = −Y`, `q(W) = q(Y)^{τ_0}` and `q^{τ_0^2} = −q`.
  - Hence `G = q^TMq^{τ_0}`, a form pairing the hole vector with its own Galois twist.
  - With `T = Q_1Q_2^{τ_0}` and `S = Q_1Q_1^{τ_0}` (so `τ_0S = −S`):
    > **`G = (1 − τ_0)T + 2(N−1)S`**.
  - **(Core₂) is equivalent to this twisted form being anisotropic on the hole vectors of chiral cosine multisets.**
  - `τ_0` has ramification break `n/2`, since `v(ζ^{τ_0} − ζ) = v(i − 1) = v(2)/2`. The cancellation of `R(Y) + R(W)` by `v(2)` noted above is the
    `1 − τ_0` cancellation of `T`, because `W ≡ Y \bmod (1 − i)`.

**28.6 Status** `[D]`.
- **Proved.**
  - The unit Wronskian.
  - The Frobenius-invariant tangent: sibling swaps act through even powers only.
  - The five-piece decomposition of the three-couple tie, and the degree step.
  - The ± pair law and the "if" direction of (Z).
  - The cube-identity form of (Z2).
- **Measured.** The cascade and its cap `e ≤ 3.5ν_{\max}`. (SQ) and (Z) at every level tested.
- **Open.**
  - (E) through the bound on `r_k`.
  - (Z1) and (Z2) as theorems. (Z1) on chiral sets is (Core₂) itself; that proof attempt is the parallel lane's.

*The prize is not proved.*

## 29. The cube identity as a model case: peeling, the tree formula and sibling ties `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08. The model for (Z2) of §28.5: for chiral `X`, `q(Y) ≠ 0` follows from `s_{21}(Y) = e_1e_2 − e_3 ≠ 0` (the cube identity fails).
`s_{21} = P_{(2,1)}` is the three-point staircase, the smallest relative of the certificate, and it has the same anatomy. `[T]` = exact scratch
computations, not committed: `thin.py`, `thinrec.py`, `quadtie.py`, `spine21.py`, `rg21.py`, `vtri.py`, `s21test.py`, `s21val.py`. Valuations in units `v(2) = n`.*

**29.1 The peeling identity** `[P]`.
- For any multiset `Y'` and any `t, t'`, over any commutative ring:
  > **`s_{21}(Y' ∪ \{t, t'\}) = s_{21}(Y') + (t + t')\,(e_1(Y') + t)\,(e_1(Y') + t')`**.

  Proof: `e_1 ↦ e_1 + σ`, `e_2 ↦ e_2 + σe_1 + tt'` and `e_3 ↦ e_3 + σe_2 + tt'e_1`, with `σ = t + t'`. Expand.
- *Corollaries.*
  - The cancellation property `s_{21}(Y ∪ \{t, −t\}) = s_{21}(Y)`.
  - `s_{21}` vanishes on `\{y_0\}` together with `±` pairs: the "if" half of (Z2′).
  - For three points, `s_{21} = (y_0 + t)(y_0 + t')(t + t')`.

**29.2 Thin committees and a sieve valid at every level** `[P]`.
- Iterate 29.1 along a perfect matching `P_1, …, P_m` of `Y ∖ \{y_0\}`:
  > `s_{21}(Y) = Σ_iT_i`,  `T_i = (y_{a_i} + y_{b_i})(S_i − y_{a_i})(S_i − y_{b_i})`,  `S_i = y_0 + Σ_{j≥i}(y_{a_j} + y_{b_j})`.
- *Exact valuations* (chiral `X`, admissible level `n`).
  - `y_a ± y_b = (x_a ± x_b)(1 ± 1/(x_ax_b))`, and `v(1 ± ζ^{−(k_a+k_b)}) = 2` because `k_a + k_b ≡ 2 \pmod 4`. So `v(y_a ± y_b) = ν_{ab} + 2`.
  - If the order satisfies `\max(ν(x_0, a_i), ν(x_0, b_i)) < ν_{P_j}` for all `j > i`, then `v(S_i − y_{a_i}) = ν(x_0, b_i) + 2`. Hence:
    > `v(T_i) = ν_{P_i} + ν(x_0, a_i) + ν(x_0, b_i) + 6`, the squeeze of the thin committee `\{x_0\} ∪ P_i`, plus `6`.
- **Thin sieve theorem.**
  > If the least thin value is attained by an odd number of the `T_i`, then `v_n(s_{21}(Y)) = 6 + \min_i\mathrm{thin}(P_i)` at **every** admissible `n`.

  - The residue field is `\mathbb F_2`, so every leading unit is `1`.
  - The terms are exact products in characteristic `0`, so there is no precision window.
  - *Which order.* `P_1` is peeled first, from the full set, so `S_i` contains the pairs `j ≥ i`. The tree matching (siblings deepest-first, `x_0` the
    odd-spine leaf), peeled **farthest from `x_0` first** (increasing `ν(x_0, P)`), satisfies the order condition.
    - Proof: `x_0` lies outside the node of every matched pair (the nodes on its path keep a leftover and form no pair), so
      `ν(x_0, a) = ν(x_0, b) = ν(x_0, P) < ν_P`.
    - Then for `j > i`: `ν(x_0, P_i) ≤ ν(x_0, P_j) < ν_{P_j}`.
    - `[T]` `1736/1736` random chiral sets, `N = 5`–`13`.
- `[T]` Choosing `x_0`, the matching and the order freely, an odd certificate exists in about `90%` of chiral sets (`85%` of those where the plain
  three-committee sieve is even). The recursive version also certifies about `90%`: some pair has a term whose valuation differs from that of
  `s_{21}(Y ∖ \text{pair})`.

**29.3 The tree formula in characteristic 2** `[P]`.
- In char 2, for `N` odd, `s_{21} = P_1^3 + P_3` is translation invariant, and over the digit tree
  > **`s_{21}(Y) = Σ_{\text{nodes }v}P_1(L_v)\,P_1(R_v)\,P_1(L_v ∪ R_v) = Σ_vV\big(\{0,\ P_1(L_v),\ P_1(R_v)\}\big)`**.

  Here `L_v, R_v` are the child clusters of `v` and `P_1` is a cluster sum. Each node contributes the Vandermonde of the triangle
  `\{0, P_1(L), P_1(R)\}`.
  - Proof: `s_{21}(A ⊔ B) = s_{21}(A) + s_{21}(B) + P_1(A)P_1(B)P_1(A ⊔ B)`, and `s_{21}` vanishes on a single point.
  - `[T]` Exact on every set tested.
- *Centred form.* With `c = P_1(Y)`: `s_{21}(Y) = Σ_j(y_j + c)^3 = e_3(Z)` for the zero-sum multiset `z_j = y_j + c`.
- `[T]` With origin at the odd-spine leaf, the least node contribution is unique, or odd in number, in `327/365` cases.
  - Every tie is a pair of sibling nodes, with excess `8, 12` or `16` (once `28`).
  - The spine nodes never carry the minimum, so "carried by the spine" is false.

**29.4 Sibling ties are virtual triangles** `[P]` rigid part, `[T]` full.
- Let `P` and `P'` be sibling clusters with `P' = P + ε` rigidly. In char 2, odd clusters shift by `ε` and even clusters are unchanged. Then:
  - if `P` splits as (odd, odd), `N_P + N_{P'} = P_1(P)\,ε\,(P_1(P) + ε) = V(\{0, ε, P_1(P)\})`;
  - if `P` splits as (odd, even), `N_P + N_{P'} = V(\{0, ε, P_1(R)\})`, with `R` the even child.

  Each is a product of nonzero factors: a **virtual triangle** whose vertices are a displacement and a cluster sum.
- The non-rigid part has the same size. With `η` the difference of the two children's displacements, the tie of a lone point and a symmetric quad
  is, after translating the origin to the lone point,
  > `s_{21} = V(\{0, ε, σ\}) + V(\{0, a' + ε, η\}) + V(\{0, σ, η\})`,

  a sum of three virtual triangles.
- `[T]` Validation of 29.2 in characteristic `0`: whenever an odd certificate exists, `v_n(s_{21}) = 6 + \min\mathrm{thin}` at `n_0` and at `2n_0`,
  in `208/208` cases.
- `[T]` In real ties the rigid triangle and the non-rigid correction meet at the same order and partly cancel. The resulting excess is `12` or `16`.
  In the quad ties of `N = 5` in characteristic `0`, the bracket `s_{21}(u,a,b) + s_{21}(u,c,d)` strictly dominates, at `+12`.

**29.5 The hole vector under a general pair** `[P]`.
- Adding `\{t, t'\}` (`σ = t + t'`, `π_2 = tt'`) to the cosine multiset, with hole data `(a, b) = (B(2), A(2))`:
  - `Q_1' = (2 + π_2)Q_1 + σ(π_2a − e_1b) − σ^2b`;
  - `Q_2' = (2 + π_2)(Q_2 + π_2Q_1) + σ(π_2e_2a + 2e_1b − e_3b − 2π_2a) − σ^2(e_2b + 2e_1a)`.
- *The merge law is the case `σ_Y = σ_W = 0`.*
  - `y^2 + w^2 = 4` gives `\begin{pmatrix}1 & −y^2\\ 0 & 1\end{pmatrix}M_{N+2}\begin{pmatrix}1 & 0\\ −w^2 & 1\end{pmatrix} = M_N`.
  - The prefactor is `(2 − y^2)(2 − w^2) = −c^2`.
  - So `G(X ∪ \{a, −a\}) = −c(a)^2G(X)` falls out of the hole-vector calculus.
- For a general pair the main term is `(2 + y_ay_b)(2 + w_aw_b)\big[G(X') + \tfrac{2(x_a + x_b)^2}{x_ax_b}Q_1(Y')Q_1(W')\big]`, plus terms linear and quadratic in `σ_Y, σ_W`.

**29.6 Reading** `[D]`.
- The three-point model has the full anatomy of the certificate:
  - an exact expansion into product terms, valid at every level (29.1–29.2);
  - a sieve that is a theorem;
  - a tree formula in characteristic 2 (29.3);
  - ties only between sibling clusters, which resolve into virtual configurations built from displacements and cluster sums (29.4).
- What closes the model is a **sibling-tie lemma**: the virtual triangles produced by a tie never cancel completely, and their excess stays below
  `n`. `[T]` In the data the excess is at most `28`, far below `n ≥ 32`, so no resonance occurred.
- The same lemma, with virtual five-point committees, is what (Z1) and (E) need for the certificate itself.
- `[T]` `s_{21}(Y)` and `s_{21}(W)` were nonzero on all `1148` chiral sets tested, and `v(s_{21}(Y)) = v(s_{21}(W))` throughout (`τ_0`-conjugate).

*The prize is not proved.*

## 30. The zeros as block-isotropy of the Cauchy–Gram matrix `[P]` / `[M]` / `[C]`

*This lane, 2026-10-08, with the parallel lane's contributions marked. The Cauchy–Gram form of §27.3:
`G = ±2i^N∏c·\mathrm{Pf}_4(W)` with `W(f, g) = Σ_{a,b}f(σ_a)\,K_{ab}\,g(σ_b)/(κ_aκ_b)` and `κ_a = ∏_{c≠a}K_{ac}`. The closed form of the metric is the
parallel lane's. `[M]` = scratch checks, not committed: `radical.py` (inline) and the sympy check below.*

The section reads the zero set (Z) of §28.5 as one geometric statement about this `4×4` Gram matrix.

**30.0 The two halves of the border space.**
- Write the four non-constant border functions in the basis `\{c, 1/c, y, w\}`, with `y = σ + σ^{−1} = 2\cos θ` and `w = i(σ − σ^{−1}) = −2\sin θ`.
  This is a linear change from `\{σ^{−1}, σ\}`.
- The two halves are:
  - the **cosine functions** `E_y = \mathrm{span}\{c, 1/c, y\}`, all functions of `y`, since `c = y^2 − 2`;
  - the **sine functions** `E_w = \mathrm{span}\{c, 1/c, w\}`, all functions of `w`, since `c = 2 − w^2`.
- They share the even part `\{c, 1/c\}`. The reflections `x ↦ 1/x` and `x ↦ −1/x` of the square fix `E_y` and `E_w` respectively, pointwise.

**30.1 The certificate passes through one block** `[P]`.
- In the basis `(c, 1/c, y, w)`:
  > `\mathrm{Pf}_4(W) = W(c, 1/c)\,W(y, w) − W(c, y)\,W(1/c, w) + W(c, w)\,W(1/c, y)`.
- Every term contains exactly one entry of the `3×3` block `W|_{E_y}`. So
  > `G ∝ ⟨★W|_{E_y},\ W(·, w)|_{E_y}⟩`,

  a dot product of two `3`-vectors. The same holds with the roles of `y` and `w` exchanged.
- **Consequence.** If `W|_{E_y} ≡ 0` or `W|_{E_w} ≡ 0`, i.e. one block is isotropic, then `G = 0`.

**30.2 Mirror pairing makes a block isotropic** `[P]` at `N = 5`, `[M]` at `N = 7, 9`.
- If all points but one form pairs `\{x, 1/x\}` (mirrored in the real axis), then `W|_{E_y} ≡ 0`.
- If they form pairs `\{x, −1/x\}` (mirrored in the imaginary axis), then `W|_{E_w} ≡ 0`.
- *Evidence.*
  - `N = 5`: symbolic, sympy. All three entries of the relevant block simplify to `0` for `\{x_0, p, 1/p, r, 1/r\}`, and likewise for `\{x_0, p, −1/p, r, −1/r\}`.
  - `N = 7, 9`: generic complex points, relative size `10^{−15}`. A generic configuration has neither block isotropic.
- *Reading.*
  - A cosine function cannot tell the two points of a real-axis pair apart, since they share their cosine, and the kernel is antisymmetric.
  - This is the Gram form of the hole-vector pair law (§28.5). The cosine block is governed by the sine side's hole vector, and vice versa: real-axis
    pairing gives `q(W) = 0` and `W|_{E_y} = 0` together.

**30.3 At the actual zeros the radical is reflection-even** `[M]`.
- At the two mixed zeros of §27.1 (exact roots of unity), `W` has rank `2`, and its `2`-dimensional radical is exactly invariant under one reflection
  of the square, with eigenvalues `(1, 1)`:
  - `[277, 463, 223, 497, 289]` (`n = 32`, real-axis pairs): invariant under `x ↦ 1/x`, so the radical lies in `E_y`;
  - `[37, 69, 123, 155, 89, 121, 71]` (`n = 64`, imaginary-axis pairs): invariant under `x ↦ −1/x`, so the radical lies in `E_w`.
- At the nonzero chiral anomaly `[69, 101, 89, 121, 53, 85, 13]`, `W` has rank `4`, and neither reflection preserves any `2`-plane of small singular
  values.
- So the zeros found are exactly block-isotropy.

**30.4 For chiral sets the two blocks are Galois twins** `[P]`.
- For chiral `X` the quarter turn `τ_0: ζ ↦ ζ^{1+n/2}` acts as `σ_j ↦ iσ_j` (§27.1). It sends:
  - `c ↦ −c`, `1/c ↦ −1/c`, `y ↦ w`, `w ↦ −y`;
  - and it fixes `K` and `κ`.
- Hence `τ_0(W(f, g)) = W(τ_0f, τ_0g)`. In particular `τ_0(W(c, y)) = −W(c, w)`, `τ_0(W(1/c, y)) = −W(1/c, w)`, and `W(c, 1/c)` is fixed.
- **The sine block is the Galois image of the cosine block.** Their entries have equal valuations, and one vanishes if and only if the other does.
- For mixed sets `τ_0` is not a rotation of the configuration, and the two blocks are independent. That is why one of them can vanish alone.

**30.5 Reading and what remains** `[C]`.
- **Isotropic block ⟺ radical in the block** `[P]`.
  - If the radical `R` (two-dimensional when `G = 0`) lies in `E_y`, then `E_y = R + ⟨v⟩` and `W(v, v) = 0`, so `W|_{E_y} = 0`.
  - Conversely, if `E_y` is isotropic, then `\dim E_y^{⊥} = 1 + \dim(E_y ∩ R) ≥ 3`, since a three-dimensional isotropic subspace caps the
    rank at `2`, and this forces `R ⊂ E_y` (completed by the parallel lane).
- **(Z) in Gram form.** `G = 0` if and only if one projection block of the Cauchy–Gram matrix is isotropic.
- The two halves of the conjecture become:
  - **(Z2) Isotropy only by pairing.** `W|_{E_y} ≡ 0` forces all points but one to pair off in the real axis, and likewise for `E_w`.
  - **(Z1) No straddling.** If `W` is singular, its radical lies in `E_y` or in `E_w`. It never mixes the cosine and sine halves.
- For chiral sets there are no mirror pairs, and by 30.4 the two blocks are twins. Then (Z2) means `W|_{E_y} ≠ 0`, and (Z1) is exactly (Core₂).
- In this language a zero is a **selection rule**: a reflection of the square that fixes the radical. Chirality removes every such reflection.

*The prize is not proved.*

## 31. Ties resolve on q-integers: the tone calculus and the exact quad tie `[P]` / `[T]` / `[C]`

*Both lanes, 2026-10-08: (A) and (B) are the parallel lane's, the depth lemma and the quad tie are this lane's. Char 2, `q = 1 + s`,
`t_m := 1 + q^m` (a tone difference) and `[m]_q := (q^m − 1)/s = 1 + q + ⋯ + q^{m−1}`. `[T]` = exact scratch checks, not committed: `qdepth.py`,
`tonetest.py`, `rgstep.py`, `virt.py`.*

**31.1 The tone calculus** `[P]`.
- **Factorisation.**
  - `t_m = s\,[m]_q` for odd `m`.
  - `t_{2^vm'} = t_{m'}^{2^v}` (Frobenius).
  - `[m]_q` is a `1`-unit with `[m]_q ≡ 1 + \binom m2 s \pmod{s^2}`.
- **(A) Independence** (parallel lane). `1 + q^{m'} = ∏_{d∣m'}Φ_d(q)`, and for odd `d` the `Φ_d` are pairwise coprime mod `2` (`q^{\rm odd} − 1` is separable).
  - So a product `∏(1 + q^{m_i})^{e_i}` equals `1` if and only if, for every odd `m'`, `Σ_{m_i' = m'}e_i2^{v_2m_i} = 0`.
  - There are no hidden multiplicative relations among tone differences.
- **(B) Coordinates** (parallel lane). The `1`-units of `\mathbb F_2[[s]]` form a free `\mathbb Z_2`-module on `\{1 + s^j : j \text{ odd}\}`. So `\mathrm{ord}(u − 1)` is read
  off the summed coordinates of a product.
- **The depth lemma** (this lane). For odd `m ≠ m'`:
  > **`\mathrm{ord}\big([m']_q/[m]_q − 1\big) = 2^{v_2(m' − m)} − 1`**.

  - Proof: `[m'] − [m] = q^m[m' − m]_q`, and `\mathrm{ord}[M]_q = \mathrm{ord}\,t_M − 1 = 2^{v_2M} − 1`.
  - `[T]` `299/299`.
  - Note: `[m]_q` is a geometric series, and so is the depth `2^v − 1 = 1 + 2 + ⋯ + 2^{v−1}`.

**31.2 Pair sums of cosines are products of a difference tone and a sum tone** `[P]`.
- In char 2: `y_a + y_b = (x_a + x_b)(1 + x_ax_b)/(x_ax_b) = t_{k_b − k_a}\,t_{k_a + k_b}/x_b`, since `x_a + x_b = x_at_{k_b − k_a}` (parallel lane's correction).
- For chiral `X`, `k_a + k_b ≡ 2 \pmod 4`, so the sum tone is `t_{k_a+k_b} = s^2[(k_a + k_b)/2]_q^2` with `(k_a + k_b)/2` odd.
- In char 0 the same factorisation gives `v(y_a ± y_b) = ν_{ab} + 2` (§29.2).
- *Where mirrors enter.* The cosine sum `y_a + y_b` vanishes exactly at an antipode or an imaginary-axis mirror pair (`x_ax_b = −1`); the difference
  `y_a − y_b` vanishes exactly at a real-axis mirror pair (`x_ax_b = 1`). These are the zeros of (Z) (§28.5). Chirality keeps every sum tone a
  `1`-unit square, at order `2`.

**31.3 The quad tie, solved** `[P]` derivation, `[T]` `120/120`.
- **Setting.** The total ties of the cube identity at `N = 5` (§29.2) are a lone point `u` together with a symmetric quad: sibling pairs `\{a, b\}`, `\{c, d\}`
  at level `2^p`, joined at level `2^l`, with `ν(u, \text{quad}) = 2^{ν_0}`.
  - If `l > ν_0 + 1`, the virtual configuration below has distinct thin values. One step then resolves the tie, and its odd certificate gives
    `\mathrm{ord}\,s_{21}` (`[T]` `18/18`).
  - The remaining case is the consecutive one, `l = ν_0 + 1` (`[T]` `42/42` have no odd certificate after one step). It is treated next.
- **One renormalisation step** `[T]` (`60/60`, `rgstep.py`).
  - Put the origin at `u`, and let `α = y_a + y_u`, `ε = y_c + y_a`, `σ = y_a + y_b` and `η` the quad sum. Then
    > `s_{21} = s_{21}(V_5) + V(0, σ, σ + η)`,  with the **virtual configuration** `V_5 = \{0,\ α,\ α + η,\ ε + η,\ ε + σ\}`.
  - The tail is deeper.
  - At the level of orders the step is a fixed point: `V_5` has the same tie relation. So the tie must be resolved by unit digits.
- **The resolution.**
  - The tie in `V_5` is the bracket `α^2η + ε^2σ`. Every other term lies at least `2^l` deeper.
  - So the excess is `\mathrm{ord}(R − 1)`, with `R = (α/ε)^2(η/σ)`, a `1`-unit (`[T]` `80/80`).
- **The factors of `R`**, by 31.1 and 31.2:
  - powers of `[U']_q`, `[D']_q` and of `q`, each `≡ 1 \pmod{s^{2^l}}`;
  - the unit part of `η/σ = (1 + σ'/σ)/s^{2^l}`, of depth `≥ 2^l − 2`;
  - **the sum-tone factor** `\big([(k_a + k_u)/2]_q/[k_a + (k_c − k_a)/2]_q\big)^4`. By the depth lemma its depth is `4(2^{v_2((U − D)/2)} − 1) = 4(2^{ν_0 − 1} − 1)`, where
    `U = k_u − k_a` and `D = k_c − k_a`.
- The sum-tone factor is the unique shallowest, so:
  > **excess `= 2\,ν(u, \text{quad}) − 4`**.

  `[T]` `120/120` at `ν(u, \text{quad}) = 4, 8, 16`, giving excesses `4, 12, 28`: every quad-tie excess in §29.
- **Consequences** for the cube identity at `N = 5`.
  - The tie never cancels completely: by (A), the sum-tone ratio is not `1`.
  - Its excess stays below the level:
    > `\text{excess} < 2ν(u, \text{quad}) = 2^l < 2^p = ν_{\{a,b\}} ≤ ν_{\max} = n_0/2 < n_0 ≤ n`.

    Here `u` lies outside the quad's node: the quad is the subtree joined at level `2^l`, and `u` attaches to it at the shallower level
    `2^{ν_0} = 2^{l−1}`. So `ν(u, \text{quad}) = 2^{l−1}`. The quad's pairs sit at `2^p > 2^l`.
  - So no resonance occurs at any admissible level, and `s_{21}(Y) ≠ 0` for every chiral five-point set of this shape. Together with the thin sieve
    (§29.2) and its odd certificates, this covers every chiral five-point set in the data.

**31.4 What this says in general** `[C]`.
- A tie resolves at the first digit where a ratio of tone products differs from `1`.
- By (A) such a ratio is never `1` unless trivially balanced. By the depth lemma and (B), its depth is a finite sum of terms `2^v − 1` set by the
  `2`-adic valuations of differences of half-sums `(k_a + k_b)/2` and of differences `k_a − k_b`, i.e. by the tree.
- Chirality makes every half-sum odd, so every sum tone is a `1`-unit square. A mirror pair would instead put a sum tone at the level.
  So (E), (U) and (Z) meet at the sum tones.
- `[T]` At `N = 7` the total ties are about `15%` of sets, and `44` of `58` contain a symmetric quad with the rest attached shallower. Their excess is
  `8` or `12` (and `16, 24, 28` occasionally). This is not the five-point value `2ν − 4`, because the rest is a cluster, not a point.
- **Open.**
  - The general renormalisation step for `s_{21}`, then for the certificate. The pair factors `x_a + x_b = x_at_{k_b − k_a}` and the hole factors
    `c(x) = x^{−2}t_{4k}` of `G` are tone products too.
  - Bounding the depth of the decisive ratio below `n` in general. Every case computed has it below `2ν_{\max}`.

*The prize is not proved.*

**31.3′ Correction** `[X]` / `[T]` (this lane, 2026-10-08; supersedes the baseline of 31.3).
- `[X]` The formula "excess `= 2ν(u, \text{quad}) − 4`" of 31.3 measures the excess from the **virtual** thin value `\mathrm{ord}(α^2η)` of `V_5`. It does not
  measure it from the least thin committee `N_P = s_{21}(u, a, b)` of the original configuration. Both baselines were called "excess", and the
  claim that `4, 12, 28` are "every quad-tie excess in §29" rests on a coincidence of numbers between them.
- **Corrected statement.** In the consecutive case, `\mathrm{ord}(α^2η) − \mathrm{ord}\,N_P = 2^l`. So, measured from the least thin committee,
  > **excess `= 2^l + (2^l − 4) = 4ν(u, \text{quad}) − 4`**.

  `[T]` `120/120` at `ν(u, \text{quad}) = 4, 8, 16, 32`, giving `12, 28, 60, 124`. The §29 values `12` and `28` are of this form.
- **Unchanged.** The tie never cancels, and the excess stays below the level:
  > `4ν(u, \text{quad}) − 4 < 2^{l+1} ≤ 2^p = ν_{\{a,b\}} ≤ ν_{\max} < n_0`.
- **The seven-point ties** `[T]`. In the shape `2(3(x_0, 4(e, f)),\ 3(4(a, b), 4(c, d)))` (`67/67`), the quad tie `N_{ab} + N_{cd}` resolves at `+12 = 4·4 − 4`.
  - The pair node `N_{ef}` of the remaining triple sits at `+8` and is unique, so `s_{21}` takes its order.
  - So the seven-point excesses `8` and `12` of 31.4 are "next node" and "quad law" respectively.

*The prize is not proved.*

## 32. The Pfaffian form for every odd N, by residue calculus `[P]`

*Both lanes, 2026-10-08 (co-signed): the residue proof is this lane's, the linear algebra of §27.3 the parallel lane's. Harness: `experiments/o026gc_pfaffian_form.py` (sympy, about 20 seconds),
which asserts the symbolic identity below for both residues of `N \bmod 4`. This closes the gap left open in §23.2 (proved there only at `N = 5`,
`[M]` at `N = 7, 9, 11`), so the five-point reduction and every sieve that rests on it are now unconditional.*

**32.1 Statement.** For odd `N` and points `x_1, …, x_N`, write `y = x + 1/x`, `w = i(x − 1/x)` and `c = x^2 + x^{−2}`, and let
`G = Q_2(Y)Q_1(W) + Q_1(Y)Q_2(W) + 2(N−1)Q_1(Y)Q_1(W)` be the Pell-ladder certificate. With `K_{ab} = (x_a − x_b)/(x_a + x_b)`,
`κ_a = ∏_{c≠a}K_{ac}` and the Cauchy–Gram form `W(f, g) = Σ_{a≠b}f(x_a)K_{ab}g(x_b)/(κ_aκ_b)` (§27.3):
> **`G = i^{N+1}\,∏_jc(x_j)\,\mathrm{Pf}_4(W)`**,  `\mathrm{Pf}_4` in the basis `(c, 1/c, y, w)`.

With §27.3 this is the bordered form of §23.2, **`G = −2i^N∏c\,\mathrm{Pf}(M)/∏_{a<b}K_{ab}`, for every odd `N`**.

**32.2 Step 1: the Gram entries by residues** `[P]`.
- Put `ρ(t) = ∏_j(t − x_j)/(t + x_j)`. Then `1/κ_a = \mathrm{Res}_{t=x_a}\,1/(2tρ(t))`, since `ρ'(x_a) = κ_a/(2x_a)`.
- The residue theorem in `t`: the extra pole at `t = −u` contributes `f(−u)ρ(u)`, which has no residue at the points. Applying it once more in `u` gives
  > `W(f, g) = Σ_{p∈\{0,\,∞,\,\text{poles of }g\}}\mathrm{Res}_{u=p}\,\dfrac{g(u)R_f(u)}{2uρ(u)}`,  `R_f(u) = (\mathrm{Res}_{t=0} + \mathrm{Res}_{t=∞})\,\dfrac{f(t)(t − u)}{(t + u)\,2t\,ρ(t)}`.

  (Put `1/c` as the second argument; then only `f ∈ \{c, y, w\}` occurs in `R_f`.)
- *The inputs.* `1/ρ = \exp\big(2Σ_{m\text{ odd}}P_m/(mt^m)\big)` at `∞`, and `1/ρ = −\exp\big(2Σ_{m\text{ odd}}P_{−m}t^m/m\big)` at `0` (`N` odd). At the four holes `h^4 = −1`
  only the values `ρ(h)` enter.
- `[T]` Agrees with the direct double sum to `10^{−10}` at `N = 5, 7`.
- **Closed forms.**
  - `W(y, w) = −2i(P_1P_{−1} − 1)`.
  - **`W(c, y) = −i\,s_{21}(W)`** and **`W(c, w) = −i\,s_{21}(Y)`**: the cube identities of §28.5 and §29 are Gram entries, each block read by the
    other side.
  - `W(c, 1/c)`, `W(y, 1/c)` and `W(w, 1/c)` are linear in the hole values `ρ(h)^{±1}`.

**32.3 Step 2: one identity in independent generators** `[P]`.
- *The generators.* `P_{±1}, P_{±3}`, `X = ∏x_j`, and the four hole products `H_h = ∏_j(h − x_j)`. In these:
  - `ρ(h) = −H_h/H_{−h}`;
  - `∏c = ∏_hH_h/X^2`;
  - `P_Y(\sqrt2) = −H_ζH_{\bar ζ}/X` and `P_Y(−\sqrt2) = −H_{−ζ}H_{−\bar ζ}/X`;
  - `P_W(\sqrt2) = (−i)^NH_{\bar ζ}H_{−ζ}/X` and `P_W(−\sqrt2) = (−i)^NH_ζH_{−\bar ζ}/X`;
  - `e_k(Y)` and `e_k(W)` come from the power sums by Newton's identities.
- The difference `G − i^{N+1}∏c\,\mathrm{Pf}_4(W)` expands to `0`, once the eighth roots of unity are written in `\mathbb Q(i, \sqrt2)`. This holds separately for
  `N ≡ 1` and `N ≡ 3 \pmod 4`. The even power sums `P_{±2}` and `N`, which the Pell side carries, cancel.
- **Why two cases cover every odd `N`.** Both sides are polynomials in one fixed finite set of free symbols: `P_{±1}`, `P_{±3}`, `X` and the four `H_h`.
  Once `P_{±2}` and `N` cancel, `N` enters only through `i^N` and `(−1)^N`. A polynomial identity in free symbols survives every specialisation, so the
  two symbolic cases `N ≡ 1` and `N ≡ 3 \pmod 4` cover all odd `N`. The substitution of the true symmetric functions of the points then gives the
  identity for every configuration (generic first, then all by continuity).
- `[T]` The constant `i^{N+1}` is confirmed at `N = 5, …, 13`, and the bordered normalisation at `N = 5, 7, 9`. At `N = 3` both sides vanish (`Φ_3 ≡ 0`).

**32.3′ The bordered constant, derived** `[P]` (parallel lane's linear algebra, §27.3).
- Moving the constant border column next to `K` is two adjacent swaps, so the sign is `+1`. This gives `M' = \begin{pmatrix}\tilde K & \tilde B\\ −\tilde B^T & 0\end{pmatrix}`,
  where `\tilde K` is the Schur matrix of `X ∪ \{0\}` (`K(x, 0) = 1`).
- Schur complement: `\mathrm{Pf}(M) = \mathrm{Pf}(\tilde K)\,\mathrm{Pf}(\tilde B^T\tilde K^{−1}\tilde B)`, with `\mathrm{Pf}(\tilde K) = ∏_{a<b}K_{ab}` (Schur; the point `0` last).
- `\tilde K^{−1} = DKD` on the points, with `D = \mathrm{diag}(1/κ_a)` (Pfaffian cofactors; a uniform sign would cancel in a `4×4` Pfaffian, and the
  harness checks that the sign is `+1`). So `\tilde B^T\tilde K^{−1}\tilde B` is `W` in the basis `(c, 1/σ, σ, 1/c)`.
- The change of basis to `(c, 1/c, y, w)` has determinant `2i`.
- Hence `G = i^{N+1}∏c·2i·\mathrm{Pf}(M)/∏K = −2i^N∏c\,\mathrm{Pf}(M)/∏K`. The checks at `N = 5, 7, 9` are now confirmations.

**32.4 Consequences** `[P]`.
- **The five-point reduction holds for every odd `N`**: `H(X) = Σ_{|S|=5}H(S)∏_{b∉S}ρ_S(σ_b)^{−1}`. This is the Laplace expansion of the bordered Pfaffian
  together with Schur's Pfaffian (§23.2).
- The results previously stated "given the five-point reduction" become unconditional:
  - the parity sieve of §24 (IV);
  - the sieve at every radius of §26.4;
  - the fat and thin expansions built on the Pfaffian (§27.2–27.3), whose linear algebra was already `[P]`.
- The cube-identity entries make the split of §28.5 explicit. `W(c, y) = −i\,s_{21}(W)` and `W(c, w) = −i\,s_{21}(Y)` are exactly the determinants
  `\det Λ ∝ s_{21}` of the hole-to-`q` transfer.

**32.5 Status** `[D]`. The certificate is now an explicit `4 × 4` Pfaffian, whose entries are power-sum polynomials and four hole values, at every `N`.
What remains of (Core₂) is unchanged: (Z1) on chiral sets, i.e. that this Pfaffian has no radical straddling the cosine and sine halves (§30).
The tie mechanism of §31 is the tool in hand.

*The prize is not proved.*

## 33. The quarter turn: the depth lemma at every level, the four holes as one Galois orbit, the rotation polynomial `[P]` / `[M]` / `[C]`

*This lane, 2026-10-08, with the parallel lane's contributions marked. Chiral `X`, `σ_j = ζ^{k_j}` with `ζ = ζ_{2n}` and `k_j ≡ 1 \pmod 4`. The Pell form
`G = q(Y)^TMq(W)` (§28.5) and the q-integers `[m]_ζ = (ζ^m − 1)/(ζ − 1)` (§31). `[M]` = scratch checks, not committed: `fourhole.py`, `rot_spec.py`,
`rot_newton.py`, `twist_split.py`. Valuations in chord units, `v(2) = n`.*

**33.1 The depth lemma holds exactly at every level** `[P]`.
- For odd `m ≠ m′ \pmod{2n}`:
  > `v\big([m′]_ζ/[m]_ζ − 1\big) = v(ζ^{m′} − ζ^m) − 1 = 2^{v_2(m′ − m)} − 1`,

  the same formula as §31.1 in characteristic `2`.
  - Proof: `[m]_ζ` is a unit for odd `m`, `[m′] − [m] = ζ^m[m′ − m]`, and `ζ^{M}` is a primitive `2n/2^{v_2M}`-th root.
- It holds until `2^{v_2(m′ − m)}` reaches `2n` (aliasing). `[M]` `119/119` at `n = 32, 64, 128`.
- **Consequence.** A tie whose two terms differ by a single q-integer ratio resolves at depth `≤ n − 1 < v(2)`, at every level. A resonance (§26.5)
  therefore needs a product of several ratios, or a non-tone factor.

**33.2 The four holes are one orbit of the quarter turn** `[P]`.
- *The four-hole expansion.* Write `P_Y(t) = ∏_j(t − y_j)` and `P_W(t) = ∏_j(t − w_j)`. Then `G = \frac18Σ_{α,β=±}T_{αβ}` with
  > `T_{αβ} = C_{αβ}\,P_Y(α\sqrt2)\,P_W(β\sqrt2)`,

  where `C_{αβ} = 2(N−1)(\sqrt2 + αe_1)(\sqrt2 + βe′_1) + (\sqrt2 + αe_1)(\sqrt2e′_2 + βe′_3) + (\sqrt2e_2 + αe_3)(\sqrt2 + βe′_1)`. Here `e = e(Y)` and
  `e′ = e(W)`.
  - Each `P(±\sqrt2)` is a product of hole chords. `P_Y(\sqrt2)P_Y(−\sqrt2) = ±∏c`, so each hole product is a square root of the `∏c` prefactor.
- *The orbit.* For chiral `X` and `n ≥ 16`, the quarter turn `τ_0: ζ ↦ ζ^{1+n/2}` sends `σ_j ↦ iσ_j` and fixes `i` and `\sqrt2 = ζ_8 + ζ_8^{−1}`. Hence `Y ↦ W` and `W ↦ −Y`.
  - Since `M` is symmetric, `C_{αβ}(W, −Y) = C_{−β, α}(Y, W)`.
  - For odd `N`, `P_{−Y}(β\sqrt2) = −P_Y(−β\sqrt2)`.
  - Therefore **`τ_0(T_{αβ}) = −T_{−β, α}`**, and with `T := T_{++}`:
  > **`8G = (1 − τ_0)(1 + τ_0^2)\,T`**.

  `[M]` Exact on `6/6` chiral sets, anomalies included.
- **Reading.**
  - `G` is half the `χ`-isotypic part (`χ(τ_0) = −1`) of the single hole term `T`. Equivalently it is the `ζ^2`-coordinate of `T` in
    `\mathbb Q(ζ) = ⊕_{j<4}\mathbb Q(ζ_{n/2})ζ^j`, which recovers `G ∈ ζ_n\mathbb Q(ζ_{n/2})` (§27.1).
  - Put `S(X) := T(X) + T(−X)`. Then **`(\mathrm{Core}_2) ⟺ S(iX) ≠ S(X)`**: the antipodally symmetrised one-hole term is not invariant under the
    quarter turn of the configuration.
- `[M]` Sizes:
  - the four `T`'s have equal valuation, and `1 + τ_0^2` cancels by exactly `v(2)`;
  - `1 − τ_0` then cancels by `172`–`188` in normal sets and `252`–`276` in the anomalies, at `n = 64`, far beyond the ramification break `n/2`;
  - in q-terms the quarter turn moves hole chords at depth `n/2 − 1`, sum tones (`1 + ζ^m ↦ 1 − ζ^m`) at depth `n − 2`, and moments at depth `n/2`.
- `[M]` *A negative.* The naive split `G ≈ 2Q_1[Q_2 + (N−1)Q_1]`, i.e. the quarter turn acting trivially on `q`, fails. The main term and the twist
  correction tie in `25/28` sets, with `v(τ_0Q − Q) = v(Q) + n/2` exactly.

**33.3 The rotation polynomial** `[P]` degree bound, `[M]` exact spectrum.
- *The degree bound* `[P]` (parallel lane's proof). For any configuration `Ω`, write `G(λΩ) = Σ_dλ^dG_d(Ω)`.
  - With `P_Y(T) = A(T^2) + TB(T^2)`, the hole data `A(2)` and `B(2)` have total degree `≤ N` and `≤ N − 1` in the `y`'s.
  - So `\deg Q_1 ≤ N` and `\deg Q_2 ≤ N + 2`, likewise in the `w`'s, and `|d| ≤ 2N + 2`.
  - Every monomial has degree `≡ 2 \pmod 4` (§27.1). This excludes `2N + 2 ≡ 0 \pmod 4` for odd `N`.
  - Hence `d ∈ \{±2, ±6, …, ±2N\}` and
  > `G(λΩ) = λ^{−2N}p_Ω(λ^4)`, with `\deg p_Ω ≤ N`.
- `[M]` All `N + 1` frequencies actually occur (FFT over the global rotation, `N = 5, 7, 9`).
- **Chirality is one evaluation.** A chiral `X` is `ζ·Ω` with `Ω ⊂ μ_{n/2}` (`κ_j = (k_j − 1)/4`; `Ω` is distinct and non-antipodal, couples stay couples). So
  > `(\mathrm{Core}_2) ⟺ p_Ω(ζ_{n/2}) ≠ 0`.
- *At most `N` zeros per chiral rotation orbit* `[P]` (parallel lane), whenever `p_Ω ≢ 0`. Rotating `X` by `ζ^{4m}` keeps it chiral and moves `t` over
  primitive roots, and `p_Ω` has at most `N` roots.
- `[M]` *Shape.*
  - All `N + 1` coefficients have equal valuation.
  - In normal sets `v(G) = v(\text{coeff}) + 4N`: the leading shape is `g(1 + t)^N`, the `∏c` factor (parallel lane), with `v(1 + ζ_{n/2}) = 4`.
  - *Newton polygon of `p_Ω(1 + u)`* at the slope of `u = ζ_{n/2} − 1`.
    - Normal sets: one dominant term, the top coefficient (`4/4`).
    - The three anomalies: an edge of length `2` at exactly the critical slope, a tie between the `u^5` and `u^7` terms. So `p_Ω` has two roots on the
      chiral circle, and `G = 0` would need one of them to equal `ζ_{n/2} − 1`.

**33.4 The two-term form** `[P]` structure, `[M]` data.
- By §32, `\mathrm{Pf}_4 = S_A + S_B + S_C`, where:
  - `S_A = −2i(P_1P_{−1} − 1)W(c, 1/c)`;
  - `S_B = −i\,s_{21}(W)W(w, 1/c)`;
  - `S_C = i\,s_{21}(Y)W(y, 1/c)`.
- For chiral `X`, `τ_0(S_C) = S_B` and `τ_0(S_A) = S_A`. So
  > **`\mathrm{Pf}_4 = S_A + (1 + τ_0)S_C`**,

  an invariant term plus the quarter-turn trace of one product.
- `[M]` (`n = 64`, `N = 7`, `7` chiral sets).
  - The twins `S_B, S_C` always have equal valuation, and their sum cancels by `76`–`100`.
  - The three anomalies are exactly a tie `v(S_A) = v((1 + τ_0)S_C) = 184`; two normal sets tie the same way.
  - In the rest the trace is shallower and dominates.

**33.5 What remains** `[C]`.
- (Core₂) is now `S_A ≠ −(1 + τ_0)S_C`, a two-term non-cancellation between an invariant term and the trace of one product. Equivalent forms:
  `S(iX) ≠ S(X)` (33.2) and `p_Ω(ζ_{n/2}) ≠ 0` (33.3).
- In both forms the leading digits cancel across several factors at once: hole chords, sum tones and moments.
- What closes it is identifying the surviving q-integer combination. By 33.1, if that combination is a single ratio of chiral half-sums, the
  cancellation stops before `v(2)`, and the tie theory of §31 applies.

*The prize is not proved.*

## 34. Forced zeros and accidental zeros: the dimension count, and what is left for chiral sets `[P]` / `[M]` / `[C]`

*This lane, 2026-10-08, with the parallel lane's contributions marked. The bordered Cauchy matrix `M = [[K, B], [−B^T, 0]]` of §23.2. `N` points;
the border has `5` functions spanning a space `V`. The Gram form `W` and its blocks `E_y = \{c, 1/c, y\}` and `E_w = \{c, 1/c, w\}` are those of §30.
`[M]` = scratch checks, not committed: `alphabets.py` and `alphabets_if.py` (exact zero tests modulo two primes `p ≡ 1 \pmod{2n}`, `ζ` an
element of order `2n`), and `three_summands.py`.*

The zeros of the certificate split into two kinds:
- **forced**, by a reflection symmetry, which is linear algebra valid at all complex points;
- **accidental**, which is arithmetic and would need the points to be special.

The first kind is now proved in general. The second is the content of (Core₂).

**34.1 Forced zeros: a dimension count** `[P]`.
- Let `ι` be a reflection of the circle, `x ↦ ε/x` with `ε ∈ μ_4`. For all four of them the Cauchy kernel is odd: `K(ιa, ιb) = −K(a, b)`.
- Suppose `ι` maps the span `V` to itself, and split `V = V_+ ⊕ V_−` into even and odd parts.
- **Theorem.** If all points but one form `ι`-pairs `\{a, ιa\}` and `\dim V_+ − \dim V_− − 1 > 0`, then `M` is singular with corank `≥ 2`, so
  `\mathrm{Pf}(M) = 0`. With `5` border functions this means `\dim V_− ≤ 1`.
- *Proof.* Look for kernel vectors `(u, β)` with:
  - `u` odd across each pair (`u_{ιa} = −u_a`) and `0` at the lone point, giving `(N−1)/2` unknowns;
  - `β` a border combination with `φ = Bβ ∈ V_+`, giving `\dim V_+` unknowns.

  The equations are:
  - `Σ_au_af(a) = 0` for `f ∈ V`. It is automatic for even `f`, so it gives `\dim V_−` equations.
  - `(Ku)_x + φ(x) = 0` at every point. Since `K` is odd and `u` is odd, `(Ku)_{ιa} = (Ku)_a`, and `φ` is even. So the two equations of each pair
    coincide, which gives `(N−1)/2` equations, plus one at the lone point.

  The excess of unknowns over equations is `\dim V_+ − \dim V_− − 1`. A nonzero solution is a kernel vector of `M` (if `u = 0` then `Bβ = 0` on `X`,
  so `β = 0` for `N ≥ 5`). An antisymmetric matrix of even size has even corank. ∎
- **For our alphabet** `(c, 1/x, 1, x, 1/c)`:
  - the real-axis reflection `x ↦ 1/x` has `V_− = ⟨w⟩` and the imaginary-axis reflection `x ↦ −1/x` has `V_− = ⟨y⟩`, both of dimension `1`. So these
    pairings force `G = 0`: this is the "if" half of (Z), §28.5, now a counting statement;
  - the diagonal reflections `x ↦ ±i/x` have `V_− = \{c, 1/c, x ∓ i/x\}`, of dimension `3`. So they never force anything, which explains why `±i`
    mirrors never sufficed (§28.5).
- `[M]` *Generalisation across alphabets* (`n = 32`, `N = 5`, `30` paired sets each, exact mod two primes).
  - Vanish `30/30` on both pairings: `(c, 1/x, 1, x, 1/c)`, `(c, 1/x, 1, x, c^2)` and `(1/c, 1/x, 1, x, 1/c^2)`, all with `\dim V_− = 1`.
  - Never vanish: `(x^2, 1/x, 1, x, x^{−2})` and `(x^3 + x^{−3}, 1/x, 1, x, x^3 − x^{−3})`, both with `\dim V_− = 2` and so excess `0`, and a control
    without the dihedral symmetry.
- The kernel this produces has an even border part, which is the reflection-invariant radical observed at the actual zeros (§30.3).

**34.2 Accidental zeros: the arithmetic statement** `[D]`.
- Over `\mathbb C` the zero set of `G` is a hypersurface, and most of its points have no symmetry. So "only mirror pairings give zeros" cannot be
  linear algebra. It must use that the points are `2`-power roots of unity (§2's barrier).
- This is the shape of Chebotarev's theorem. For prime-order DFT matrices there are no forced zeros and no accidental ones (Frenkel's descent mod
  `1 − ω`). At `2`-powers forced zeros exist (cosets, mirrors), and (Core₂) is **"no accidental zeros"**.
- Frenkel's derivative lemma fails in characteristic `2` exactly on the binomials `1 + x^{2^j} = (1 + x)^{2^j}` (the fold). The Lucas order formula and
  the depth lemma (§25.5, §31.1, §33.1) are its replacements.

**34.3 For chiral sets a block zero forces the cube identity** `[P]`.
- Let `X` be chiral, and suppose `W` is singular with radical `R` (a `2`-plane in the span of `\{c, 1/c, y, w\}`).
- Apply the quarter turn `τ_0` to the radical equations, using `W_{iX}(g, h) = W_X(g∘i, h∘i)`. Then `R` is stable under the `τ_0`-semilinear map
  > `Θ: αc + β/c + γy + δw ↦ −τ_0(α)c − τ_0(β)/c − τ_0(δ)y + τ_0(γ)w`,

  and `Θ` maps `E_y` into `E_w`.
- So **if `R ⊂ E_y`, then `R = Θ(R) ⊂ E_y ∩ E_w = \mathrm{span}\{c, 1/c\}`**, and `R` is that plane.
  - Then `W(c, ·) = 0`, and in particular `W(c, w) = −i\,s_{21}(Y) = 0` (§32): the cube identity holds.
  - The same follows if `R ⊂ E_w`.
- The parallel lane's (Z2′), `s_{21}(Y) ≠ 0` for chiral sets, is proved where the thin sieve is odd and in the solved tie classes (§29, §31), and
  `[C]` in general.
- Hence, for chiral sets, a zero of `G` must have a **straddling radical**: one that is neither in `E_y` nor in `E_w`. By Galois descent along `Θ` (Speiser's lemma, i.e. Hilbert 90 for the
  `τ_0`-semilinear action of the cyclic group `⟨τ_0⟩` on `\mathbb Q(ζ)^4`) it is spanned by vectors `αc + β/c + γy + τ_0(γ)w` with `τ_0(α) = −α`, `τ_0(β) = −β`, `τ_0^2(γ) = −γ` and `γ ≠ 0`.

**34.4 The two summands at leading order** `[M]` (`n = 64`, `N = 7`, `7` chiral sets).
- With `\mathrm{Pf}_4 = S_A + (1 + τ_0)S_C` (§33.4):
  - the parallel lane finds `S_A = 2iE_2^3(1 + O(π^8))` with `E_2 = |P_1|^2 − 1`, so `v(S_A) = n + 3v(E_2)`;
  - in non-anomalous sets `v((1 + τ_0)S_C) = n + 4 + 2v(s_{21})` (`4/4`). The `4` is `v(c) = v(1 − ζ_{n/2})`.
- At leading order both summands come from the hole-free Pfaffian `2i[s_{21}(X)s_{21}(X^{−1}) − E_2^2]` (the parallel lane, §35). `S_A` is its
  `E_2` part, and the trace is the tone-perturbed version of its cross terms.
- So the tie condition is **`3v(E_2) = 2v(s_{21}) + 4`**. It predicts exactly which sets tie: two non-anomalous sets (`16·3 = 22·2 + 4`) and the
  three anomalies, where the trace sits `24` deeper.

**34.5 Status** `[C]`.
- **Proved.** Forced zeros come from a reflection with a one-dimensional odd part (34.1). For chiral sets, a block-isotropic zero would force the cube
  identity (34.3).
- **Open.** (Core₂) for chiral sets is:
  - `s_{21}(Y) ≠ 0`, the parallel lane's (Z2′): proved where the thin sieve is odd and in the solved tie classes, `[C]` in general;
  - **no straddling radical**, i.e. no accidental zero.
- The natural tool for the second is a Frenkel-type descent mod `1 − ζ`, with the depth lemma in place of the derivative lemma, applied to the kernel
  written as a rational function: the Cauchy transform of a charge on `X` plus a border function, vanishing on `X`.

*The prize is not proved.*

## 35. The geometry of the certificate: holes at infinity, the hole-free Pfaffian, and exact hole-free expansions `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08. Uses §32 (`G = i^{N+1}∏c\,\mathrm{Pf}_4(W)`). `[T]` = exact scratch computations in `\mathbb Z[ζ]`, not committed: `qgram.py`,
`series.py`, `newton_nodes.py`, `orders.py`, `pairlevels.py`, `mono.py`, `sa*.py`. Valuations in units `v(2) = n`.*

**35.1 The geometric picture** `[P]`.
- On the `2`-adic circle the roots of unity form a binary tree by the digits of their exponents.
- Chiral points (`k ≡ 1 \pmod 4`) share their two lowest digits: one cluster, with `v(x_a − x_b) = ν_{ab} ≥ 4`.
- The four holes `h^4 = −1` have even exponents and sit across the root: `v(x − h) = 1` for every point and every hole.
- So the hole factor `T(x) = x^4 + 1 = ∏_h(x − h)` has the same size at every chiral point and varies only through `x^4`. By the depth lemma (§31, §33),
  `T(x_a)/T(x_b)` is a tone ratio with `v(T(x_a)/T(x_b) − 1) = 4ν_{ab} − 4`.
- **Gauge.** `c = x^{−2}T` and `1/c = x^2/T`. Each term of `\mathrm{Pf}_4` holds exactly one `c` and one `1/c`, so `\mathrm{Pf}_4` is invariant under `T ↦ λT`.
  A constant hole factor drops out.

**35.2 The hole-free Gram pairing** `[P]`.
- Let `q_k(X)` be Schur's `q`-functions, defined by `∏_j(1 + x_jz)/(1 − x_jz) = Σ_kq_kz^k`, and `\tilde q_k = q_k(X^{−1})`.
- Then `1/ρ = Σ_kq_kt^{−k}` at `∞` and `1/ρ = −Σ_k\tilde q_kt^k` at `0`. For monomials, with `R_a(u) = Σ_ir_iu^i`:
  - `a ≥ 1`: `r_0 = −q_a/2` and `r_j = −(−1)^jq_{a−j}` for `j = 1, …, a`;
  - `a = −A ≤ −1`: `r_0 = \tilde q_A/2` and `r_{−j} = (−1)^j\tilde q_{A−j}`;
  > `W(x^a, x^b) = −\tfrac12\big[Σ_ir_i\tilde q_{−b−i} + Σ_ir_iq_{i+b}\big]`

  (omitting negative indices). This is the residue formula of §32 with no hole terms. `[T]` Checked exactly.
- **Closed forms.** With `E_2 := P_1P_{−1} − 1 = |P_1|^2 − 1`:
  - `W(x^{−2}, x^2) = −E_2^2`;
  - `W(x^{−1}, x) = −E_2`, `W(x^{−2}, x) = −P_{−1}E_2` and `W(x^{−1}, x^2) = −P_1E_2`;
  - `W(c, x^2) = −E_2^2`.

**35.3 The hole-free Pfaffian** `[P]`.
> **`\mathfrak P := \mathrm{Pf}_4(x^{−2}, x^2, y, w) = 2i\big[s_{21}(X)\,s_{21}(X^{−1}) − (P_1P_{−1} − 1)^2\big]`**,  with `s_{21}(X) = (P_1^3 − P_3)/3`.

- On the unit circle, `\mathfrak P = 2i\big(|s_{21}(X)|^2 − (|P_1|^2 − 1)^2\big)`: the squared cube defect of the points against the squared centroid excess.
- **The three-point law.** For three points on the circle, `e_2 = e_3\bar e_1`, so `s_{21} = e_1e_2 − e_3 = e_3(|e_1|^2 − 1)` and `\mathfrak P ≡ 0`.
  This is `Φ_3 ≡ 0` in hole-free form.
- Adding an antipodal pair leaves `P_{±1}, P_{±3}` unchanged. So `\mathfrak P` vanishes on "three points plus antipodal pairs" (the hole-free merge law),
  and measures the distance from that shape.
- `[T]` `\mathfrak P ≠ 0` on generic sets. It is also nonzero on the axis-mirror configurations of §28.5 (parallel lane's independent check:
  `|\mathfrak P| ∼ 10^3` there, while `\mathrm{Pf}_4 ∼ 10^{−13}`). So the zeros (Z) of mixed sets are hole phenomena. By the dimension count of §34.1, the hole-free
  alphabet has a `2`-dimensional odd part under `x ↦ 1/x`; it is the `c ↔ 1/c` structure of the holes that makes the odd part `1`-dimensional.

**35.4 The leading law and the anomalies** `[T]`.
- On normal chiral sets (`8/8`):
  > **`G = i^{N+1}\,∏c\,\mathfrak P\,(1 + O(π^8))`**.

  The invariant summand of §34 is `S_A = W(y,w)W(c,1/c) = 2iE_2^3(1 + O(π^8))`, with `W(c, 1/c) = −E_2^2(1 + O(π^8))`.
- **The anomalies** (`3/3`): `v(∏c\,\mathfrak P) = 228`, while `v(G) = 284, 276, 260`. The hole correction cancels `\mathfrak P` at leading order.

**35.5 Two exact hole-free expansions of `G`** `[P]`.
- **Multipole series** (holes at infinity). Fix a cluster point `x_0` and put `T_0 = x_0^4 + 1` and `D = x^4 − x_0^4`. Then
  `1/c = (x^2/T_0)Σ_m(−D/T_0)^m`, which converges `2`-adically since `v(D/T_0) = 4ν − 4 > 0`. With `c = x^{−2}(T_0 + D)`:
  > `\mathrm{Pf} = \mathfrak P + Σ_{m≥1}(−1)^mT_0^{−m}(A_m − B_{m−1})`,  `A_m = \mathrm{Pf}(x^{−2}, x^2D^m)`, `B_m = \mathrm{Pf}(x^{−2}D, x^2D^m)`,

  every term hole-free. `[T]` The partial sums converge to `G` (valuation of the remainder `180 → 204` on a normal set, `228 → 244` on the anomalies).
  The terms decay slowly: in the anomalies `\mathfrak P` and the `m = 2` term tie.
- **Newton-node formula** (finite, exact).
  - The Gram form uses only the values at the points, and `1/T` is interpolated exactly through the distinct fourth powers `X_j = x_j^4`. The divided
    differences are `f[X_1, …, X_k] = (−1)^{k−1}/∏_{j≤k}T_j`. Hence:
  > **`G = i^{N+1}∏_{x∈X}x^{−2}·Σ_k(−1)^{k−1}\dfrac{∏_{x∈X}T(x)}{∏_{j≤k}T_j}\,\mathrm{Pf}\big(c,\ x^2N_k(x^4),\ y,\ w\big)`**,  `N_k = ∏_{j<k}(x^4 − X_j)`.

  - Here `∏c = ∏_{x∈X}x^{−2}T(x)` runs over points, with couples counted twice. `T_1, …, T_k` are the hole factors of the first `k` distinct nodes.

  - There are no denominators and no hole values; every Pfaffian is a hole-free power-sum polynomial.
  - At the coarsest level the two points of a couple share their fourth power (`i^4 = 1`): **couples are fibres of the fourth-power map**, and they merge
    into one node.
  - `[T]` Equal to `G` exactly in `\mathbb Z[ζ]` (`6/6` sets, anomalies included).
- **The pair form** `[P]` (deformed holes).
  - Replace `T` by `T_λ = x^4 + λ`. By gauge invariance, `\mathrm{Pf} = Σ_{a,b}C_{ab}T_a/T_b` with the hole-free kernel
    `C_{ab} = x_a^{−2}x_b^2\big[M_{ab}W(y, w) − (My)_a(Mw)_b + (Mw)_a(My)_b\big]`, where `M = DKD`. As a function of `λ` it has simple poles at `λ = −x_b^4`.
  - Hence
    > **`\mathrm{Pf}(c, 1/c, y, w) = \mathfrak P + Σ_{a,b}C_{ab}\,\dfrac{x_a^4 − x_b^4}{T_b}`**.

    `[T]` Exact to `10^{−16}` at generic points.
  - The hole correction is a pair sum, weighted by the fourth-power chord `x_a^4 − x_b^4` (`v = 4ν_{ab}`) over the hole distance `T_b` (`v = 4`).
  - **Couples drop out exactly** at the coarsest level, since `x^4` is constant on a couple.
- **Which pairs carry the correction** `[T]` (exact, denominators cleared by `\prod_a\prod_{c\ne a}(x_a − x_c)·\prod_{a<b}(x_a + x_b)` and `∏T`; relative valuations):

  | set | `\mathfrak P` | root pairs (`ν = 4`) | `ν = 8` | `ν = 16` | couples | `\mathfrak P` + correction |
  |---|---|---|---|---|---|---|
  | anomaly `[69,…,13]` | `200` | **`200`** | `208` | `280` | `0` exactly | `256` |
  | anomaly `[21,…,125]` | `200` | **`200`** | `208` | `280` | `0` exactly | `232` |
  | normal `[25,61,77,101,121]` | `152` | `160` | `176` | `224` | `0` | `152` |
  | normal `[13,57,69,73,93]` | `104` | `112` | `128` | — | — | `104` |

  - The correction is carried by the **root-level pairs**, the shallowest ones, which have the largest fourth-power chords.
  - In normal sets it sits `8` below `\mathfrak P`. In the anomalies `\mathfrak P` is unusually small and meets it exactly, and the two cancel.
  - At leading order, the root correction is `π^{12}`-scaled times the antisymmetric cross part `C(A, B) − C(B, A)` of the kernel between the two root
    clusters. Here `C(A, B) = Σ_{a∈A, b∈B}C_{ab}`, and `\mathfrak P = Σ_{\text{all}}C_{ab}`.
  - So an anomaly is the near-equality `\mathfrak P ≈ −π^{12}(C(A, B) − C(B, A))` at leading order.
  - `[T]` **The first two node terms tie in every node order** (all orders, three sets). The reason is that all chiral fourth powers equal `−1` at leading
    order, so the first hole correction always meets the hole-free term. The effective leading term is their sum.

**35.6 Reading and status** `[D]`.
- **Geometrically.** Chirality makes the configuration one `2`-adic cluster, and the holes see it as a lump. Up to the tone variation the certificate is
  the hole-free `\mathfrak P`, the defect from the three-point law. The anomalies are where that defect is small and the holes' first-order
  influence decides.
- The hole influence enters only through `x^4`, i.e. through the fourth-power image of the cluster, in which couples are double points. This matches the
  parallel lane's fold law (§36): hole tones fold twice, and pass the horizon only at couple level.
- **Proved.**
  - The hole-free Gram table and `\mathfrak P`'s closed form.
  - The three-point law and antipodal invariance.
  - Gauge invariance.
  - The two exact hole-free expansions.
- **Measured.** The leading law on normal sets, and the anomaly cancellation.
- **Open.** (Z1) on chiral sets is now `\mathfrak P + Σ_{a,b}C_{ab}(x_a^4 − x_b^4)/T_b ≠ 0`, with every ingredient hole-free apart from the tone weights.
  What remains is to show that the root-level cross part never cancels `\mathfrak P` completely: in the anomalies the cancellation stops `24` to `56` deeper.

*The prize is not proved.*

## 36. How the bound enters: the fold law, carries, and the Eisenstein unit as the quarter turn `[P]` / `[M]` / `[C]`

*This lane, 2026-10-08. Level `n = 2^M`, `ζ = ζ_{2n}`, `π = 1 − ζ`, chord units with `v(2) = n`. Tones `t_m = 1 − ζ^m` and q-integers `[m] = (ζ^m − 1)/(ζ − 1)`
(§31, §33.1). `[M]` = exact scratch checks, not committed (inline, using `parity2.py`).*

The bound (the prize parameter `n`) enters the certificate only through binomial divisibility. This section states that precisely and uses it to
locate the resonance of §26.5.

**36.0 The certificate is a quadrupole of the square** `[P]` / `[M]`.
- `G` transforms under the symmetry group `D_4` of the square (the holes are its vertices) by a one-dimensional character:

  | operation | `G ↦` |
  |---|---|
  | quarter turn `x ↦ ix` | `−G` |
  | half turn `x ↦ −x` | `+G` |
  | real-axis mirror `x ↦ 1/x` | `−G` |
  | imaginary-axis mirror `x ↦ −1/x` | `−G` |
  | diagonal mirrors `x ↦ ±i/x` | `+G` |

  - *Proof* `[P]` (the parallel lane's). By §28.5, `G = Q_2(Y)Q_1(W) + Q_1(Y)Q_2(W) + 2(N−1)Q_1(Y)Q_1(W)`, with `Q_1, Q_2` odd and `G` symmetric
    under `Y ↔ W`. The operations act on the two projections as follows:
    - `x ↦ 1/x` sends `(Y, W) ↦ (Y, −W)`, so `G ↦ −G`;
    - `x ↦ −1/x` sends `(Y, W) ↦ (−Y, W)`, so `G ↦ −G`;
    - `x ↦ ±i/x` sends `(Y, W) ↦ (∓W, ∓Y)`, so `G ↦ +G`;
    - `x ↦ ix` sends `(Y, W) ↦ (W, −Y)`, so `G ↦ −G` (§27.1); hence `x ↦ −x` gives `+G`.
  - `[M]` Also exact at generic complex points, `N = 5, 7, 9`.
- This is the symmetry type of `xy` (a `d_{xy}` quadrupole, the representation `B_2` with the axes as `σ_v`).
- **Curie's principle as a selection rule.** A quantity that is odd under a symmetry vanishes on configurations that the symmetry preserves.
  - `G` is odd under the axis mirrors. That is why axis-mirror pairings force zeros, which is the dimension count of §34.1, the version for "symmetric up
    to one point", needed because `N` is odd.
  - `G` is even under the diagonal mirrors and the half turn, which therefore force nothing. That is why `±i` mirrors and antipodal pairs (the merge law)
    never kill it.
- **Chirality** means that no point's axis-mirror image is in the set, since mirroring changes the class mod `4`. So no mirror under which `G` is odd fits
  the configuration.
- The quarter turn, under which `G` is also odd, can never preserve an admissible odd set: invariant sets are unions of the `4`-point orbits
  `\{x, ix, −x, −ix\}`, which contain antipodes.
- **Couples** `\{a, ia\}` are half-orbits of the quarter turn: local, approximate `C_4`-symmetry. Sets rich in couples are nearly quarter-turn symmetric, and
  `G`'s oddness then forces deep cancellation of leading digits. These are the anomalies of §26.5, and the resonance condition of 36.4 ("carry = first row
  turned by `i`") is the same selection rule read at the level of digits.

**36.1 The fold law** `[P]`.
- Let `r` be a ratio of q-integers with `\mathrm{ord}(r − 1) = d`; by §33.1, `d = 2^{v_2(m′ − m)} − 1`. Then `\mathrm{ord}(r^{2^f} − 1)` is obtained by iterating
  > **`d ↦ \min(2d,\ d + n)`**, `f` times.
- *Proof.* `(1 + x)^{2^f} − 1 = Σ_{j≥1}\binom{2^f}{j}x^j`, and `v_2\binom{2^f}{2^i} = f − i` (Kummer), so the depth is `\min_i((f − i)n + 2^id)`. Terms with `j` not a
  power of `2` are strictly worse. A tie `(f−i)n + 2^id = (f−i′)n + 2^{i′}d` needs `(i′ − i)n = 2^i(2^{i′−i} − 1)d`. For odd `d` the right side has `v_2 = i` and
  the left side `v_2 ≥ \log_2n`, so ties occur only at or past the horizon (the parallel lane's sharpening). ∎
- `[M]` `344/344` exact at `n = 16, 32, 64`, `f ≤ 4`.
- **Reading.** Folding doubles the `2`-adic closeness to `1` until it reaches the horizon `v(2) = n`. Past that, every fold adds exactly one factor of `2`,
  a carry. This is the only way the level `n` enters.

**36.2 The three tones of a chiral certificate** `[P]`.
- Every chord in the certificate factors into the following tones, which differ only in their fold count:

  | tone | geometry | folds | depth of a ratio (displacement level `v`) |
  |---|---|---|---|
  | difference `t_{k_a − k_b}` | direct distance (the digit tree) | `0` | `2^v − 1 ≤ n − 1` |
  | sum `t_{k_a + k_b} = t_{(k_a+k_b)/2}^2` | mirror distance (half-sum) | `1` | `2^{v+1} − 2 ≤ n − 2` |
  | hole `t_{4k} = t_k^4` | distance to the square's vertices | `2` | `4(2^v − 1) ≤ n − 4` for `v ≤ M − 2`; for `v = M − 1` (a couple) the ratio is exactly `1`, since `x^4` is constant on a couple |

  In the sum-tone row, `v` is the level of the half-sum displacement.
- **Consequences.**
  - A tie broken by a mirror (sum-tone) factor always resolves strictly before one factor of `2`, at every level.
  - A **couple** displacement (`v = M − 1`) never breaks a tie through its hole factors. They are exactly equal (the fourth powers coincide), and
    couple terms vanish identically in the parallel lane's pair form of the hole correction (§35).
  - The hole correction is therefore carried by the SHALLOWEST pairs. `[M]` (§35): the root-level pairs (`ν = 4`) carry it, at depth `4·4 − 4 = 12`,
    in agreement with the fold law.
  - Couples act elsewhere. They make the hole-free part `P_{\rm mono} = 2i[|s_{21}|^2 − E_2^2]` unusually small, through a deep cancellation of `|s_{21}|^2`
    against `E_2^2`. A resonance (§26.5) is then `P_{\rm mono}` meeting the root-level hole term.
- **Past the horizon a tie is a carry.** If two tied terms `T, T′` have `\mathrm{ord}(T′/T − 1) > n`, then `T + T′ = 2T(1 + O(π^{\mathrm{ord} − n}))`. The pair does not
  cancel: it doubles into the next `2`-adic digit row. This is consistent with the parallel lane's observation that the second row starts at exactly
  twice the tied minimal fat term (§26.5). Whether that doubling is such a carry or comes from the couples' own chord factors `(1 + i)^2 = 2i` is
  decided by the fat-term ratio, which §35 factorises.

**36.3 The Eisenstein unit is the quarter turn** `[P]`.
- **`(ζ_{2n} − 1)^n = −2i\,(1 + O(π^{n/2}))`**. Equivalently, `ε := π^n/(−2) = i(1 + O(π^{n/2}))`.
- *Proof.* `(1 + s)^n + 1 = s^n + Σ_{0<j<n}\binom njs^j + 2`, and `\binom nj/2` is odd only for `j = n/2`. So `ε ≡ 1 + s^{n/2} ≡ (1 + s)^{n/2} = ζ^{n/2} = i` modulo `2`.
  Sharper: `[M]` `v((ζ − 1)^n + 2i) = 5n/2` exactly for `n = 8, …, 128`.
- **Reading.** In the `s`-expansion, one factor of `2` is the `n`-th power of the chord turned by a quarter turn.

**36.4 The resonance comparison** `[P]` derivation, `[C]` criterion.
- At a configuration's coarsest level `n_0`, take a resonance between the first digit row (leading unit `u`, at `s`-order `j_0`) and the carry row (unit
  `w`, at `j_2 = j_0 − n_0`). By 36.3:
  > **`G ∝ 4π^{j_2}\,\big[\,w − i\,u\,(1 + O(π^{n_0/2}))\,\big]`**.
- So **a resonance cancels completely only if the carry equals the first row turned by a quarter turn**, through relative order `n_0/2`.
  - The two mixed zeros of §27.1 satisfy this to all orders (mirror-paired, hole-driven).
  - `[M]` In the chiral anomalies `w/(iu)` deviates from `1` at depth `24` and `16`, exactly the observed excesses, below `n_0/2 = 32`. The one case with excess
    `32` sits exactly at the Eisenstein correction.
- **What is compared** `[M]` (§35). In the anomalies the two tied objects are:
  - the hole-free part `P_{\rm mono}`;
  - the root-level hole term `−π^{12}\,(C(A,B) − C(B,A))`, the antisymmetric cross-kernel between the two root clusters `A, B`.

  So (U) asks that the leading unit of `P_{\rm mono}`, made small by the couples, never matches the root cross-kernel through relative order `n_0/2`.
- **Criterion** `[C]`. If the first deviation between the two is a mirror (sum-tone) factor at displacement level `v ≤ M − 2`, then by 36.1–36.2 it lies at
  depth `≤ n_0/2 − 2`, before the Eisenstein correction, and `G ≠ 0`. `P_{\rm mono}` is a power-sum quantity rather than a tone product, so this needs its
  leading unit in tone form, which is the next step.

**36.5 Status** `[D]`.
- **Proved.** The fold law and its carry (36.1). The fold count of each tone (36.2). The Eisenstein unit equals the quarter turn (36.3). The resonance
  comparison in this form (36.4).
- **Open.** The criterion of 36.4 for chiral sets. It needs the leading unit of `P_{\rm mono}` in tone form, compared with the root cross-kernel (§35).

*The prize is not proved.*

## 37. The two-point reduction: the certificate as a pair sum, and the holes as one coordinate `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08, reviewed by the parallel lane (proof of 37.1 in Cauchy–Binet form, zero row sums, the `D_4` table, the wall caveat and the twin
step are theirs). Uses §32 (`G = i^{N+1}∏c\,\mathrm{Pf}_4(W)`, `W(y, w) = −2iE_2`) and §35.*

*Notation.*
- `E_2(Y) := P_1(Y)P_{−1}(Y) − 1 = |Σ_{y∈Y}y|^2 − 1` is the centroid excess.
- `R = DKD` is the alternating matrix of §30, with entries `R_{ab} = K_{ab}/(κ_aκ_b)`, so that `W(f, g) = f^TRg`.
- `X_a := x_a^4` and `T_a = 1 + X_a`.

*Checks.*
- Harness: `experiments/o026gd_two_point.py`, about `30` s. It asserts the identities numerically at `N = 5, 7, 9` and exactly in `\mathbb Z[ζ_{64}]`, and
  re-runs one slice of the census of 37.5.
- `[T]` = exact scratch computations in `\mathbb Z[ζ]`, not committed: `forces.py`, `levels2.py`, `nodes.py`, `nodepairs.py`, `famscan.py` (`11` min).

**37.1 The two-point reduction** `[P]`.
> **`G = 2i^N\sum_{a<b}R_{ab}\,E_2(X∖\{a,b\})\,\big(c_4(x_a) − c_4(x_b)\big)\prod_{j≠a,b}c(x_j)`**,  `c_4 = x^4 + x^{−4}`.

- *Proof* (the Cauchy–Binet form is the parallel lane's).
  - `\mathrm{Pf}_4` is bilinear in its `c` and `1/c` borders. So `\mathrm{Pf}_4(c, 1/c, y, w) = Σ_{a,b}c_a(1/c)_b\,\mathrm{Pf}_4(δ_a, δ_b, y, w)`.
  - By the Pfaffian Cauchy–Binet formula, `\mathrm{Pf}_4(V^TRV) = Σ_{|S|=4}\det(V_S)\,\mathrm{Pf}(R_S)`. With `V = (δ_a, δ_b, y, w)` only `S = \{a, b, c, d\}`
    survives, and `\det V_S = y_cw_d − y_dw_c`.
  - Schur's Pfaffian gives `\mathrm{Pf}(K_S) = ∏_{S}K`. Splitting `κ_c = κ'_cK_{ca}K_{cb}`, with `κ'` taken in `X∖\{a,b\}`, gives
    `\mathrm{Pf}(R_S) = R_{ab}\,R'_{cd}`. The sign is `+1`: `K_{ac}/K_{ca} = −1` occurs twice.
  - Hence `\mathrm{Pf}_4(δ_a, δ_b, y, w) = R_{ab}\,W_{X∖ab}(y, w)`.
  - `X∖\{a,b\}` has an odd number of points, so §32 gives `W_{X∖ab}(y, w) = −2iE_2(X∖ab)`.
  - Finally `c_a/c_b − c_b/c_a = (c_a^2 − c_b^2)/(c_ac_b)` and `c^2 − 2 = c_4`. ∎
- `[T]` Checks.
  - The ratio to the Pell-ladder `G` is `1` to `10^{−13}` at `N = 5, 7, 9`.
  - The parallel lane's independent check: `≤ 5·10^{−11}` at `N = 5, …, 11`, with generic points off the circle.
  - The reduction reproduces `v(\mathrm{Pf}_4)` exactly in `\mathbb Z[ζ]` on four sets.
- **Zero row sums** `[P]` (parallel lane). For odd `N`, `Σ_{b≠a}R_{ab} = 0` for every `a`.
  - *Proof.* `Σ_{b≠a}K_{ab}/κ_b` is the sum of the residues at the `x_b` of `f(t) = (x_a − t)/\big((x_a + t)\,2t\,ρ(t)\big)`.
  - At `t = −x_a` the pole is cancelled by the zero of `1/ρ`, and at `t = x_a` there is no residue.
  - At the ends, `ρ(0) = −1` and `ρ(∞) = 1`, so `\mathrm{Res}_0f = −\frac12` and `\mathrm{Res}_∞f = +\frac12`.
  - So the sum is `−(\mathrm{Res}_0 + \mathrm{Res}_∞) = 0`. ∎
  - Consequently a pair function of gradient form `g_a − g_b` is invisible, and the pair sum is a difference operator.
  - This is why the pair terms (valuation about `100`) cancel down to `\mathrm{Pf}_4` (about `200`): the `2`-adic leading term is a higher difference, not
    a single pair.
- **Trigonometric form.** For `x = e^{iθ}`, each pair contributes three factors, and the remaining `\prod_{j≠a,b}2\cos2θ_j` are the hole factors of the
  other points:
  - its Cauchy weight `R_{ab}`, built from `K_{ab} = i\tan\frac{θ_a − θ_b}2` and the same tangents to the other points;
  - the centroid excess `|Σ_{j≠a,b}e^{iθ_j}|^2 − 1` of the other points;
  - `2(\cos4θ_a − \cos4θ_b)`.
- This is the first step of the Laplace expansion behind the five-point reduction (§32.4), taken along the hole borders instead of all four.

**37.2 Which pairs count: the dihedral chord** `[P]`.
- `c_4(x_a) − c_4(x_b) = (X_a − X_b)(1 − 1/(X_aX_b))`. It vanishes exactly when `x_b` lies in the `D_4`-orbit of `x_a`.
  - `X_a = X_b` is a rotation partner. For chiral sets this is a **couple** `\{x, ±ix\}`.
  - `X_aX_b = 1` is a **mirror pair** `x_b = ε/x_a` with `ε ∈ μ_4`: the real and imaginary axes and both diagonals.
- So the certificate is a sum over pairs of points in **different** `D_4`-orbits. `\cos4θ` is the basic invariant of the square, and it weights each pair by
  its chord.
- *The `D_4` character, factor by factor* (parallel lane).
  - `R_{ab}` is `A_2`: invariant under the quarter turn and odd under every reflection.
  - `E_2` and `c_4(x_a) − c_4(x_b)` are `A_1`.
  - `∏_{j≠a,b}c(x_j)` is a product of `N − 2` copies of the `B_1` function `2\cos2θ`, an odd number, so it is `B_1`.
  - So every pair term carries `B_1 ⊗ A_2 = B_2`, the character of §36.0, and the selection rule holds pair by pair.
- For chiral sets there are no mirror pairs, and couples are the only pairs that drop out.
  - The sum tone `t_{k_a+k_b}` has valuation `2`.
  - `1 − X_aX_b` is its fourth power, folded twice (`2 → 8`, the hole row of §36.2), so it has valuation exactly `8` for every pair.

**37.3 The holes enter through one coordinate** `[P]`.
- Set `𝔓_{ab} := 2iR_{ab}E_2(X∖ab)\,(x_a^2/x_b^2 − x_b^2/x_a^2)`. It is symmetric in `a, b`, and is the `λ → ∞` limit of the pair term.
  - **The hole-free Pfaffian of §35.3 is a pair sum: `𝔓 = Σ_{a<b}𝔓_{ab}`**, each pair carrying the centroid excess of the other `N − 2` points.
- Let `u := (1 − x^4)/(1 + x^4) = −i\tan2θ`, the Cayley coordinate of the fourth power. Then the hole factor of a pair is
  `(1 − X_aX_b)/(T_aT_b) = (u_a + u_b)/2`, and
  > **`\mathrm{Pf}_4 = Σ_{a<b}𝔓_{ab}\,\dfrac{u_a + u_b}2 = \tfrac12Σ_au_aσ_a`**,  `σ_a := Σ_{b≠a}𝔓_{ab}`,  while  `𝔓 = \tfrac12Σ_aσ_a`.

  The hole-free part is the total of the pair "forces" `σ_a`. The certificate is their moment in the coordinate `u`.
  - Seen from the hole `X = −1`, `u` is the shadow of the point `X` cast on a fixed line. So `\mathrm{Pf}_4 = 0` exactly when the force-weighted mean
    shadow sits at the foot `u = 0` (when `𝔓 ≠ 0`).
- *Symmetry.* `u` is invariant under the quarter turn and odd under every reflection `x ↦ ε/x`. This is the sign character of `D_4`, and it is why mirror pairs drop out.
- *Equivalent forms.*
  - `\mathrm{Pf}_4 = Σ_aσ_a/T_a − 𝔓`.
  - Since `1/T(x) = −\frac14Σ_hh/(x − h)`, this is `\mathrm{Pf}_4 = −\frac14Σ_hh\,Φ(h) − 𝔓`, where `Φ(z) = Σ_aσ_a/(x_a − z)`. The four holes read the
    Cauchy potential of the forces.
  - `[T]` All checked to `10^{−13}`.
- **The rotation polynomial, explicitly.**
  - `𝔓_{ab}` and `σ_a` are rotation invariant, and `u_a(μX) = (λ − X_a)/(λ + X_a)` with `λ = μ^{−4}`. So `\mathrm{Pf}_4(μX) = F_X(μ^{−4})` with
    > `F_X(λ) = 𝔓 − Σ_aσ_a\,\dfrac{X_a}{λ + X_a}`,

    which equals the certificate with the holes moved to `x^4 = −λ` (`[T]` `10^{−15}`). With `∏c` restored, this is §33.3's `p_Ω`.
  - Couples share `X`, so `F` has one pole per **fourth-power node**. Grouping by nodes, `\mathrm{Pf}_4 = \frac12Σ_Ju_Js_J`, where `s_J` is the force on node
    `J`. Pairs inside a node contribute nothing (`𝔓_{ab} = 0` for a couple).
  - For `m` couples and a lone point, `N = 2m + 1` points give only `m + 1` nodes, the fewest possible. These maximally coupled sets are where the anomalies
    of §26.5 live.

**37.4 The anomaly in node form** `[T]` (`nodes.py`, `nodepairs.py`; the two anomalies of §35.5, `n = 64`).
- **Shape.** Siblings `A, C`, the lone point `x_0`, and the root couple `B` give four nodes.
- **Node-pair interactions** `𝔓_{JL} = Σ_{a∈J,b∈L}𝔓_{ab}` (relative valuations, the same in both sets):
  - `𝔓_{AB} = 𝔓_{CB}` at `152` (each the sum of four pair terms at `96`);
  - `𝔓_{A0} = 𝔓_{C0} = 𝔓_{B0}` at `168`;
  - `𝔓_{AC}` at `224`.
- **The cascade.** Write `\mathrm{Pf}_4 + 𝔓 = Σ_{J<L}w_{JL}𝔓_{JL}`, with `w_{JL} = 1/T_J + 1/T_L` of valuation `4ν_{JL} − 8`.
  - The two root terms `w_{AB}𝔓_{AB}` and `w_{CB}𝔓_{CB}` tie at `160` and cancel.
  - What is left meets `w_{0B}𝔓_{0B}` at `176`, then the sibling terms `w_{A0}𝔓_{A0}` and `w_{C0}𝔓_{C0}` at `192`, then `𝔓` at `200`.
  - The whole sum cancels to `\mathrm{Pf}_4` at `256` and `232`.
  - Every tie is between two terms exchanged by the sibling swap `A ↔ C`, or is a step where a weight becomes uniform. This is §26.5's pair of fat committees
    `\{x_0\} ∪ A ∪ B` and `\{x_0\} ∪ C ∪ B`, now as edges of a four-node graph.

**37.5 Where the accidents come from: overlap with the `×5` image** `[P]` structure, `[T]` census, `[C]` the general claim.
- **The coarsest anomaly family has two dials.**
  - In §26.5's shape at level `n`, the sibling couples sit inside `αμ_8` and the lone point inside `αμ_{16}`, because their offsets are `n/4` and `n/8` in the
    exponent. The root couple is `αβ\{1, ±i\}` with `β` a primitive `n/2`-th root.
  - So `X = α(Ω_0 ∪ β\{1, ±i\})`, where `Ω_0` comes from a finite list that does not depend on `n`.
  - By the degree bound of §33.3 (degree `≤ N` in `α^4`) and the exponent range `[−4, 4]` of every `x_j` in `G`,
    > `G = α^{−2N}\,Φ_{Ω_0}(β, α^4)`, with `Φ_{Ω_0}` a fixed Laurent polynomial over `\mathbb Q(ζ_{16})`.
- `[T]` **Exhaustive census at `n = 64`** (`16384` sets of this shape, `famscan.py`).
  - Every deep tie (excess `≥ 24` over the leading law of §35.4) has `B = ±J^5` for a sibling couple `J`, up to the couple's quarter turn: the root couple is
    the `×5` Galois image of a sibling couple.
  - That coset carries all `4096` deep ties, with excess `24, 32, 48, 56, 64` in proportions `8 : 4 : 2 : 1 : 1`. No deep tie lies off it.
  - `×5` fixes `i`, so it fixes the coefficients of `G`, and it sends each hole to its antipode. An anomaly is a configuration that overlaps its own
    hole-swapped twin.
- **On the overlap coset there is one dial**, and the collision argument closes it `[P]`.
  - The coset is `β ∈ εα^4`, with `ε ∈ μ_8` fixed by `Ω_0` and the couple's orientation. So `G = α^{−2N}ψ(t)` with `t = α^4` and `ψ(t) = Φ_{Ω_0}(εt, t)`.
  - `ψ ≢ 0`, since the valuations are finite.
  - Its exponents span at most `N + 16`: `t` enters with degree `≤ N`, and `β` enters only through the two root-couple points, each with exponents in `[−4, 4]`.
  - If `ψ(t) = 0` at a primitive `m`-th root, every conjugate `t^c` with `c ≡ 1 \pmod{16}` is a root too, since these fix `Ω_0` and `ε`. That gives `m/16`
    distinct roots, so `m ≤ 16(N + 16)`.
  - So for `N = 7` the coset is zero-free at every level `n ≥ 1024`. The levels `64, …, 512` are a finite check (`64` is done).
  - In words: a fixed polynomial cannot vanish on a whole Galois orbit of twins once the orbit outnumbers its degree.
- **The whole two-dial family** `[C]`, a route (parallel lane): the Tate / Beukers–Smyth step.
  - Take `c = 1 + m/2`. It is `≡ 1 \pmod{16}` once `n ≥ 64`, and `σ_c(β, t) = (−β, −t)`.
  - So the `m/16` twins lie on both `Φ(β, t) = 0` and `Φ(−β, −t) = 0`.
  - If the two curves share no component, Bernstein–Kushnirenko bounds their intersection by `2\,\mathrm{Area}(\mathrm{Newt}\,Φ) ≤ 32N`. Hence `m ≤ 512N`,
    and the rest is a finite check.
  - If they do share a component, repeat with `c = 1 + m/4`, which acts as `(±iβ, ±it)`.
  - In words: a curve and its half-turned copy meet in few points, while Galois produces too many twins.
- **Reading** `[C]`.
  - *The circle alone cannot finish* (parallel lane, §38). On the circle `G` is real up to a fixed phase and odd under `x ↦ 1/x`, so it vanishes on a whole
    real hypersurface, and chiral grid points approach it as `n` grows.
  - The mirror shapes are only the zeros forced by symmetry. Excluding every other zero is arithmetic.
  - The prize level folds the waves of `G` onto `n` directions, so an accidental zero needs a whole Galois orbit of twins to fold together. With few dials
    that cannot happen at large `n`.
  - **What remains** is to show that deep collisions occur only on low-dimensional overlap cosets, i.e. that off them the char-`2` leading term of the
    family does not degenerate.

*The prize is not proved.*

## 38. Coins and chords: the five-point chord product, the five-point lemma and the parity law `[P]` / `[T]`

*This lane, 2026-10-08, gated by the parallel lane. Chiral `X`, `n = 2^M ≥ 32`, `ζ = ζ_{2n}`, `π = 1 − ζ`, `v(π) = 1`, `v(2) = n`. For chiral points
`ν_{st} := v(x_s − x_t) = v(x_s + x_t) = 2^{v_2(k_s − k_t)}`, and the **tree energy** of a set is `E(S) := Σ_{s<t∈S}ν_{st}`. Harness:
`experiments/o026ge_committee_parity.py` (about `5` s). `[T]` = exact scratch runs in `\mathbb Z[ζ_{128}]`, not committed: `committee_parity.py`,
`committee_G.py`. The organising skeleton (smooth layer, then grid layer) is `notes/CORE2_SHAPE_PROOF_20261008.md`; this section supplies its steps
1.3, 1.6 and 2.1–2.4.*

**38.1 The circle alone cannot finish** `[P]`.
- On `|x| = 1`, `G` is real: the projections `y = 2\cos θ` and `w = −2\sin θ` are real, and the Pell form has integer coefficients.
- `G(1/X) = −G(X)` (§36.0). So every path on the torus from `X` to its mirror image `\bar X` crosses `G = 0`. The real zero set is a wall that separates
  every configuration from its mirror image.
- As `n → ∞` the chiral admissible grid points become dense in the torus, so they come arbitrarily close to the wall. Hence:
  - no bound `|G| ≥ c > 0` holds uniformly in `n`;
  - no argument that survives small changes of the angles can prove (Core₂).
- The mirror shapes are exactly the zeros forced by symmetry (§34.1). Every other point of the wall is excluded only on the grid, which means by
  divisibility.

**38.2 The `2`-adic ruler** `[P]`.
- **One prime.** `π` is the only prime above `2`, totally ramified: `(2) = (π)^n`. Every chord is a unit times a power of `π`: `x_s − x_t = \text{unit}·π^{ν_{st}}`.
- **The balls are the inscribed regular polygons.** `\{y ∈ μ_{2n} : v(x − y) ≥ 2^j\} = x·μ_{2n/2^j}`, the regular `2n/2^j`-gon through `x`, nested from
  the deepest outwards:
  - the diameter `\{x, −x\}` at `v(2) = n` (the longest chord in the plane is the shortest one `2`-adically);
  - the inscribed square through `x`, at `n/2` (couples);
  - the octagon, at `n/4`.
- **Where things sit.** A chiral set lies in one ball, `ζμ_{n/2}`, at mutual distance `≥ 4`. Its mirror images lie in another ball. The holes, the
  square's corners `ζ_8^{\rm odd}`, sit at distance `1` from every chiral point.
- **The bridge to the plane** (product formula). The Euclidean lengths of a chord's Galois conjugates multiply to its `2`-adic size. For example,
  `∏_{u\ \mathrm{odd} \bmod 2^j}|1 − ζ_{2^j}^u| = Φ_{2^j}(1) = 2`.
- **Coins.** The residue field is `\mathbb F_2`, so every unit is `≡ 1 \pmod π`. Terms of equal valuation look alike at the leading digit, so an odd
  number of them cannot cancel.

**38.3 The five-point chord product** `[P]` (sympy, as an identity in five free variables).
> **`s_{21}(X)\,s_{21}(1/X) − (P_1P_{−1} − 1)^2 = \dfrac{∏_{i<j}(x_i + x_j)}{∏_ix_i^2}`**  for five points.

- Equivalently, in Schur functions of five variables: `s_{21}\,s_{22210} − s_{2111}^2 = s_{4321}`.
- So the hole-free Pfaffian of five points (§35.3) is
  > `P_{\rm mono}(S) = 2i\,∏_{s<t}(x_s + x_t)/∏x_s^2 = 2i\,∏_{s<t}2\cos\tfrac{θ_s − θ_t}2`.
- Four readings of one formula:
  - *trigonometric*: a product of half-angle cosines;
  - *geometric*: the ten chords from each point to the point opposite another, so it is `0` only at an antipodal pair, which admissibility excludes;
  - *cyclotomic*: it generates exactly the ideal `π^{n + E(S)}`;
  - *`2`-adic*: `v = n + E(S)`.

**38.4 The committee form** `[P]`.
> **`G(X) = i^{N−5}\sum_{|S|=5}G(S)\prod_{t∉S}c(x_t)\prod_{s∈S,\,t∉S}\dfrac{x_s + x_t}{x_s − x_t}`**,
> and the same with `P_{\rm mono}` in place of `G` and the factors `c(x_t)` and `i^{N−5}` dropped.

- *Proof.* Laplace-expand the bordered Pfaffian (§23.2) along its five border columns: `\mathrm{Pf}(M) = Σ_{|S|=5}±\det(B_S)\,\mathrm{Pf}(K_{X∖S})`.
  Schur's Pfaffian applies to the even complement, and dividing by `∏K` leaves `∏_{S×S^c}1/K`.
- This is §32's five-point reduction, with its sign now fixed. `[T]` Checked numerically at `N = 7, 9`.
- The weights `(x_s + x_t)/(x_s − x_t) = −i\cot\frac{θ_s − θ_t}2` are cyclotomic units, `≡ 1 \pmod{π^{n − ν_{st}}}`. The outsiders' factors `c(x_t)` have
  valuation `4`.
- **§35's vanishing facts, explained.**
  - Three points have no five-point committee, so the sum is empty.
  - An antipodal pair `\{a, −a\}` is invisible to `P_{\rm mono}`:
    - a committee containing both has the chord factor `a + (−a) = 0`;
    - a committee containing one of them has the weight `(a + (−a))/(a − (−a)) = 0`;
    - for a committee containing neither, the two outsiders' weights cancel, since `\frac{x_s − a}{x_s + a}·\frac{x_s + a}{x_s − a} = 1`.

    So `P_{\rm mono}(X ∪ \{a, −a\}) = P_{\rm mono}(X)`, which is the merge law.

**38.5 The five-point lemma: the huddle does not see the corners** `[P]`.
- **Statement.** For every chiral five-point `S` at every level `n ≥ 32`:
  > **`v(G(S)) = 20 + n + E(S)`**.

  That is, the holes do not change the leading coin of a committee.
- **Reduction.**
  - `G(S)/∏c = ±R(S)\,P_{\rm mono}(S)`, where `R(S) := \det[c, 1/x, 1, x, 1/c]_S / \det[x^{−2}, …, x^2]_S`.
  - Scaling rows, `R(S) = N(S)/∏_s(1 + x_s^4)`, with
    `N(S) := \det[(1+x^4)^2,\ x(1+x^4),\ x^2(1+x^4),\ x^3(1+x^4),\ x^4]_S / V(S)`.
    This is a symmetric polynomial with integer coefficients, of degree `20`.
  - The lemma is equivalent to `v(N(S)) = 20 = v(∏(1 + x_s^4))`.
- **Expansion around the huddle.** Put `x_s = x_0(1 + z_s)` with `x_0` a point of `S`. Expanding the sixteen nonzero monomial terms of the alternant gives
  > `N = Σ_μ C_μ(x_0)\,s_μ(z)`,  `C_μ = Σ_λ ε_λ\,x_0^{|λ|}\det\big[\binom{λ_i + 5 − i}{μ_j + 5 − j}\big]`
  
  (the binomial expansion of `s_λ(1 + z)`). `[T]` Checked against the direct ratio, over all `μ`, to `10^{−13}`.
- **Sizes.**
  - The points huddle: `v(z_s) ≥ 4`, so `v(s_μ(z)) ≥ 4|μ|`.
  - Each `C_μ` is a polynomial in `X = x_0^4`, because every `λ` in the sum has `|λ| = Σe − 10 ≡ 0 + 1 + 2 + 3 + 4 − 10 ≡ 0 \pmod 4`, as the exponents
    are `e ∈ \{0, 8\} × \{1, 5\} × \{2, 6\} × \{3, 7\} × \{4\}`. For `g ∈ \mathbb Z[X]` at a chiral point,
    `v(g) = 4·(\text{multiplicity of } X = 1 \text{ in } g \bmod 2)` when this is below `n`, and `v(g) ≥ n·v_2(\mathrm{content})` otherwise. Both
    `X − 1` and `X + 1` have valuation exactly `4`.
  - The diagonal term is `C_0 = −(X − 1)^3(X^2 − 62X + 1) ≡ (X + 1)^5 \pmod 2`, so `v(C_0) = 20`.
  - Every `1 ≤ |μ| ≤ 5` has `v(C_μ) > 20 − 4|μ|`:
    - the lower bounds for `|μ| = 4` are `12, 16, 16, 16`, and one coefficient has content `4`;
    - for `|μ| = 5`, `C_{(5)} = 0`, `C_{(4,1)}` gives `8`, and the rest have even content;
    - for `|μ| ≤ 3` the content is even, so `v ≥ n`.
  - For `|μ| ≥ 6` the bound `v ≥ 24` is automatic. ∎
- **Smooth reading.** `C_0/(1 + X)^5 = u^3(16u^2 − 15)`, with `u = (1 − X)/(1 + X) = −i\tan 2θ` the Cayley coordinate of §37.3. This is the hole factor
  of five points merged at angle `θ`:
  - it has a cubic zero on the mirror axes (`x^4 = 1`), which is Curie's principle at the level of jets;
  - it has a pole at the square's corners;
  - `2`-adically it is a unit `≡ 1 \pmod{π^{n−4}}`, since `u ≡ 1` there (`u = 1 − 2X/(1+X)`) and `16u^2 − 15 ≡ 1`. This holds because the
    huddle is far from the corners and the corners look the same from every point.
- `[T]` Agrees with the exact valuations: `12/12` chiral five-point sets at `n = 64`.

**38.6 The parity law** `[P]`.
> **For every chiral admissible `X` at every level `n ≥ 32`: `v(G) ≥ 4N + n + E_{\min}`, with equality, and so `G ≠ 0`, whenever the number of
> minimum-energy five-point committees is odd.**

- *Proof.*
  - By 38.4, 38.5 and the unit weights, the committee term of `S` is `π^{4N + n + E(S)}·u_S` with `u_S` a unit.
  - By 38.2 every `u_S ≡ 1 \pmod π`. So the cheapest terms sum to `π^{4N + n + E_{\min}}·(\#\text{cheapest} + O(π))`, and every other term is deeper. ∎
- The same law, without the `4N`, holds for `P_{\rm mono}`. That case uses 38.3 and not 38.5.
- The number of cheapest committees counts choices of points inside subtrees of the digit tree, so its parity is read from the subtree sizes.
- `[T]` Exact checks at `n = 64`: `30/30` for `P_{\rm mono}` and `12/12` for `G` (`N = 5, 7, 9`), plus three sets in the harness. Where the count is even,
  the excess is `8` to `56`.

**38.7 Even counts, and what remains** `[D]` / `[C]`.
- With an even count the cheapest coins cancel in pairs. The next digit comes from swapping one committee member for its sibling in the tree. The
  committee term changes by `∏_{t∈S∖s}(x_{s′} + x_t)/(x_s + x_t)`, each factor being `1 + (x_{s′} − x_s)/(x_s + x_t)`, of depth `ν_{ss′} − ν_{st}`. This is the
  depth lemma's geometric series again. The parallel lane's swap law (§39) says when this step already breaks the tie: when an odd number of the other
  members sit at the level nearest to `s`.
- The level `n` enters only when this cascade passes `n − ν_{\max}`, where the weights stop being `≡ 1`. That threshold is `n/2` when the set contains a
  couple. The anomalies of §35–§37 are exactly such cascades; §37.5 places them on `×5` overlaps.
- **Open** (skeleton items 1 and 2):
  - the even-count cascade in general, especially with couples (the parallel lane);
  - the many-dial version of the twin argument (§37.5).

*The prize is not proved.*

## 39. Twins and seats: the merge law for `G`, and the swap law for tied committees `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08. The merge law is credited to both lanes, and the parallel lane's moment reading and couple weights are marked. Uses the committee form
and the five-point lemma of §38. Harness: `experiments/o026gf_swap_law.py`, about `2` s. It asserts (1) numerically at `N = 1, …, 9`, and (2) and (3)
exactly in `\mathbb Z[ζ_{128}]` on four sets at `n = 64`. `[T]` = exact scratch runs, not committed: `swap/swaplaw.py`, `pull2.py`, `chordlaw.py`. This
section supplies skeleton step 2.5.*

**39.1 The merge law for `G`: an antipodal pair spins freely** `[P]` (both lanes).
> **`G(X ∪ \{a, −a\}) = −(a^2 + a^{−2})^2\,G(X)`** for every `N`.

- *Proof.*
  - For an antipodal pair, `y_{−a} = −y_a` and `w_{−a} = −w_a`.
  - The `±` pair law of the Pell ladder (§28) gives `q(Y ∪ \{±a\}) = (2 − y^2)L(y^2)q(Y)` with `L(t) = \begin{pmatrix}1&0\\−t&1\end{pmatrix}`, and the same with `w`.
  - The middle matrix moves from `M_N` to `M_{N+2}`: `M_N = \begin{pmatrix}2(N−1)&1\\1&0\end{pmatrix}`, and
    `L(y^2)^TM_{N+2}L(w^2) = \begin{pmatrix}2(N+1) − y^2 − w^2&1\\1&0\end{pmatrix} = M_N`, because **`y^2 + w^2 = 4`**.
  - Hence `G' = (2 − y^2)(2 − w^2)G = (y^2w^2 − 4)G = −(a^2 + a^{−2})^2G`. ∎
- *Reading.*
  - `y^2 + w^2 = 4` is Pythagoras for the pair's two projections (`2\cos θ`, `−2\sin θ`).
  - The pair can be turned to any angle and `G` changes only by the factor `−(2\cos2θ_a)^2`.
  - At `N = 3`, `G ≡ 0`, so every five-point set containing an antipodal pair is a zero. This is one reason admissibility excludes antipodes.
- The committee form of §38 does not see this law for `G`: a committee containing both `a` and `−a` has `G(S) ≠ 0`, and the vanishing is collective. The Pell form
  sees it at once.

**39.2 The swap law: twin committees differ by one member's distance polynomial** `[P]` / `[T]`.
- **Setting.** Take `S = S_0 ∪ \{s\}` and `S′ = S_0 ∪ \{s′\}`, two cheapest committees, where `s′` is the **twin seat** of `s`: `ν_{ss′} > ν_{st}` for every
  `t ∈ S_0`. Then `E(S) = E(S′)`. Let
  > `f(z) := ∏_{t∈S_0}(z − x_t)`, the distance polynomial of the other four members, and `e := v\big(f(x_{s′}) − f(x_s)\big) − v\big(f(x_s)\big)`.
- **Statement.** If `e < \min(ν_{ss′},\ n − ν_{\max})`, then the pair's leading coins cancel and leave exactly `e`:
  > **`v(T_S ± T_{S′}) = v(T_S) + e`** for either sign.
- *Proof.*
  - In the committee term of §38.4, write `G(S) = ±R(S)P_{\rm mono}(S)∏_Sc` with `P_{\rm mono}(S) = 2i∏_{S}(x + x)/∏_Sx^2`.
  - Collect the chords. The `+`-chords touching `S` change only through the outsiders, and the `−`-chords of `S × S^c` give `f`. Hence
    > `T_{S′}/T_S = ±\dfrac{f(x_{s′})}{f(x_s)}·\dfrac{R(S′)}{R(S)}·\Big(\dfrac{x_s}{x_{s′}}\Big)^2·∏_{u∉S∪S′}\dfrac{K(s, u)}{K(s′, u)}`.
  - Then bound each factor:
    - `K(s,u)/K(s′,u) − 1 = 2x_u(x_s − x_{s′})/\big((x_s + x_u)(x_{s′} − x_u)\big)` has valuation `n + ν_{ss′} − ν_{su} − ν_{s′u} ≥ n − ν_{\max}`;
      the bound holds in all three ultrametric cases, including an outsider `u` closer to `s` than `s′` is;
    - `(x_s/x_{s′})^2 − 1` has valuation `≥ 2ν_{ss′}`;
    - for `R = N/∏(1 + x^4)`, the hole factor moves by `π^{4ν_{ss′} − 4}`. Expanding `N` around a member of `S_0` (§38.5),
      `s_μ(z′) − s_μ(z)` has valuation `≥ ν_{ss′} + 4(|μ| − 1)`, and `v(C_μ) ≥ 24 − 4|μ|`. So `R` moves by at least `π^{ν_{ss′}}`.
  - So `T_{S′}/T_S = ±(1 + δ)(1 + O(π^{\min(ν_{ss′}, n − ν_{\max})}))` with `v(δ) = e`. Since `e < n`, both `1 − (1 + δ)` and `1 + (1 + δ)` have valuation `e`. ∎
- **The first-order case** `[P]`.
  - If an odd number of the other members sit at the nearest level `ν_{\rm near}(s)` from `s`, then `e = ν_{ss′} − ν_{\rm near}(s)`.
  - *Proof.* `f(x_{s′})/f(x_s) = ∏_t(1 + ε/(x_s − x_t))` with `ε = x_{s′} − x_s`. The nearest terms are `π^{ν_{ss′} − ν_{\rm near}}` times units `≡ 1`, and there is an odd number of them.
  - Since `ν_{ss′} − ν_{\rm near} ≤ ν_{\max} − 4 < n − ν_{\max}`, the condition of the statement holds.
- **Picture.** Slide one committee member to its twin seat. The tie breaks by how much that member's product of distances to the other four
  changes, and at first order this is its displacement times the pull `Σ_t1/(x_s − x_t)` of the nearest members.
- `[T]` Beyond the proved range the same formula holds exactly on every non-couple twin swap (`116/116` at `n = 64`) and every twin swap at `n = 32`
  (`420/420`). On couple swaps at `n = 64` it holds `142/152`; the `10` misses predict `48`–`64`, past the weights' horizon `n − ν`.
- **Moments** (parallel lane). `\deg f = 4`, so a member's alternative seats in a subtree `L` are seen only through the first four moments of `L` about its centre:
  `Σ_{ℓ∈L}f(x_ℓ) = Σ_{m≤4}D^{(m)}f(x_c)\,p_m(L − x_c)`. An even count kills `m = 0`. If the moments `p_1, …, p_4` of `L` all cancel deeply, only the `m = 0` term `|L|·f(x_c)` remains: a carry of valuation `n·v_2|L| + v(f)`.
- **Couples at the horizon** (parallel lane). For a couple, `K(a, ia) = −i` exactly. So the twin committees `S ∋ a` and `S′ ∋ ia` carry the couple weights
  `+i` and `−i`, and their ratio is exactly `−1`.
  - A couple swap is therefore a quarter-turn difference `T(a) − T(ia)`.
  - Two of them give `(1 − i)^2 = −2i`, one carry: the Eisenstein identity of §36.3, met committee by committee.

**39.3 The cascade, and what remains** `[D]` / `[C]`.
- An even number of cheapest committees comes from independent seat choices, one member among the leaves of a subtree. Summing over one choice is
  a finite difference of that member's `f`, and the swap law gives its excess.
- Two competitions remain:
  - stacked choices across several members, where the excesses add while they stay below the horizon;
  - the next-cheapest committees, which enter at `E_{\rm next} − E_{\min}`.
- **Corollary** `[P]`. If the cheapest committees are a single twin pair in the first-order case, and every other committee costs more than `E_{\min} + e`,
  then `v(G) = 4N + n + E_{\min} + e`. In particular `G ≠ 0`.
- **Open** (skeleton item 1).
  - Bound the stacked excess below `n − ν_{\max}`, or else locate it on a twin overlap.
  - The couple calculus at the horizon is the parallel lane's next step. The twin count of §37.5 is the layer at infinity for each fixed coarse shape
    (parallel lane's reframing).
  - The prize level must be carried by the cascade itself.

*The prize is not proved.*

## 40. The couple calculus: a couple is a quarter-turn difference `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08, gated by the parallel lane. Chiral `X`, `n = 2^M ≥ 32`. A **couple** is `\{a, ia\}`, two points a quarter turn apart. Its
separation `v(a − ia) = v(1 − i) = n/2` is the deepest one admissibility allows. The border alphabet is `r(x) = (c, 1/x, 1, x, 1/c)` with `c = x^2 + x^{−2}`, and
`T_S` is the committee term of §38.4. A **product family** is a set of committees `S_0 ∪ \{\text{one choice per slot}\}`. Harness:
`experiments/o026gg_couple_calculus.py` (about `2` s). `[T]` = exact scratch runs in `\mathbb Z[ζ_{128}]`, not committed: `couple_val.py`. This section
supplies the couple part of skeleton step 2.5.*

**40.1 Bookkeeping: a couple slot enters as a difference** `[P]`.
- For a couple swap `S = S_0 ∪ \{a\} → S′ = S_0 ∪ \{ia\}`:
  > `T_{S′}/T_S = −\dfrac{\det B_{S′}}{\det B_S}\prod_{u∉S∪S′}\dfrac{K(a,u)}{K(ia,u)}`.
  
  `[T]` Checked to `10^{−14}`.
  - The factors `K` between `S_0` and the couple cancel exactly, because `K(ia,t)/K(t,ia)·K(t,a)/K(a,t) = (−1)(−1)`.
  - The twin's own weight gives the sign, since `K(a, ia) = −i` and `K(ia, a) = i`.
  - The outsider ratios are `1 + O(π^{n + n/2 − ν_{au} − ν_{ia,u}})`, and this exponent is at least `n` because `ν_{au} ≤ n/4`. So they matter only at the carry level.
- Hence, by multilinearity, **the family sum over a couple slot is the determinant with the row `r(a) − r(ia)` in that slot**, up to corrections at the carry level
  relative to the single committee terms.
- *Picture.* A couple is half an orbit of the quarter turn `τ: x ↦ ix`, and it acts on its row as the difference `1 − τ`.

**40.2 The couple row law** `[P]` (exact).
> **`r(a) − r(ia) = \big(2c,\ (1+i)/a,\ 0,\ (1−i)a,\ 2/c\big) = (1 − i)\,o_a + (1 − i)^2\,e_a`**,
> with `o_a = (0,\ i/a,\ 0,\ a,\ 0)` and `e_a = i\,(c,\ 0,\ 0,\ 0,\ 1/c)`.

- Read column by column through the quarter turn, `1 − τ` multiplies each column by `1 −` (its quarter-turn eigenvalue):
  - the **constant** (mode `0`) is killed exactly;
  - the **dipole** columns `1/x, x` (modes `∓1`) come in at a half-carry, `1 ± i`, of valuation `n/2`;
  - the **quadrupole** columns `c, 1/c` (the `B_1` harmonic, which flips under the quarter turn) come in at a full carry, `2`, of valuation `n`.
- *Jet reading.* `r(a) − r(ia) = −Σ_kε^ka^kD^{(k)}r(a)`, with `ε = i − 1` and `ε^2 = −2i`. At first order this is the swap law (§39.2), with excess
  `n/2 − ν_{\rm near}`. The jet basis gives valuations, and the mode basis above gives exact vanishing and factorisations.

**40.3 The pigeonhole** `[P]`.
- Expand the family determinant multilinearly in the couple rows. A term with `#o` rows of type `o` and `#e` rows of type `e` carries `(1 − i)^{\#o + 2\#e}`.
- Its reduced determinant vanishes unless three conditions hold:
  - `#o ≤ 2`, because the `o`'s span only `\{1/x, x\}`;
  - `#e ≤ 2`, because the `e`'s span only `\{c, 1/c\}`;
  - the constant column is covered by a slot that is not a couple.
- **Consequences.**
  - A family whose five slots are all couples vanishes identically, up to the carry-level corrections of 40.1.
  - For `j = 1, 2, 3, 4` couple slots the cost is at least `\tfrac n2·\{1, 2, 4, 6\}`. This is a valuation bound once the rows are made integral by
    scaling `r` with `x^2(1 + x^4)`.
  - Stacking couples is superadditive past two: the third couple costs a full carry, because the dipole modes are used up.
  - Two couple slots land exactly on the carry level `n`, so **every even family with two couple slots is a horizon event** (parallel lane's
    observation).
  - `[T]`/`[C]` In every known case the resonance of §36.4 occurs in a family with two couple rows: couple slots, or whole couples by 40.5.

**40.4 Two couples decouple** `[P]` (exact; `[T]` numeric check to `10^{−15}`).
- *Picture first.* Two couples talk to each other through one kind of mode and hear the other members through the complementary kind:
  - couple dipole ↔ quadrupole of the others;
  - couple quadrupole ↔ positions of the others.
- For couple slots `a_1, a_2` and any further members `x_3, x_4, x_5`:
  > `\det[r(a_1) − r(ia_1),\ r(a_2) − r(ia_2),\ r(x_3),\ r(x_4),\ r(x_5)] = (1−i)^2\,Δ_{oo} + (1−i)^3\,Δ_{oe} + (1−i)^4\,Δ_{ee}`, with
  > - `Δ_{oo} = i\,\big(a_2/a_1 − a_1/a_2\big)\,\dfrac{V(c_3, c_4, c_5)}{c_3c_4c_5}`,
  > - `Δ_{ee} = \dfrac{c_4(a_1) − c_4(a_2)}{c(a_1)\,c(a_2)}·\dfrac{V(x_3, x_4, x_5)}{x_3x_4x_5}`,
  > - and `Δ_{oe}` the mixed term (computed, no closed form yet),
>
> where `V(t_3, t_4, t_5) = (t_4 − t_3)(t_5 − t_3)(t_5 − t_4)`.
- **A duality.** The terms pair modes across the two groups:
  - in `Δ_{oo}`, the couples talk through their **dipoles**, `a_2/a_1 − a_1/a_2 = (a_2^2 − a_1^2)/(a_1a_2)` of valuation `2ν_{12}`, while the others are heard only
    through their **quadrupole** values `c = 2\cos 2θ`;
  - in `Δ_{ee}`, the couples talk through their **quadrupoles**, `c_4(a_1) − c_4(a_2)`, the dihedral chord of §37.2 of valuation `4ν_{12} + 8`, while the
    others are heard through their plain positions.
- **The forced zeros reappear.** `c_s − c_t = −4\sin(θ_s + θ_t)\sin(θ_s − θ_t)` vanishes exactly on axis mirror pairs. So `V(c_3, c_4, c_5)` is the
  forced-zero mechanism of (Z) (§28.5, §34.1). Chirality keeps each factor at valuation `2ν_{st} + 4`, so the forced zeros sit in the part of `X` without
  couples.
- **Valuations.** `v((1−i)^2Δ_{oo}) = n + 2ν_{12} + 2Σ_{345}`, with `Σ_{345} = ν_{34} + ν_{35} + ν_{45}`. And `v((1−i)^4Δ_{ee}) = 2n + 4ν_{12} + Σ_{345}`.
- `[T]` Exact, `n = 64`, `12` random two-couple families:
  - the `(o,o)` law gives the valuation exactly in `7`;
  - it is deeper in `3` (the `(o,o)` term ties with the `(1−i)^3` term);
  - it is shallower in `2`. Both of those have a couple among `x_3, x_4, x_5`, which makes `Σ_{345} ≥ 40`.

**40.5 Whole couples are double points with a couple row** `[P]`.
- A committee containing the whole couple has `\det[…, r(a), r(ia), …] = −\det[…, r(a),\ (1−i)o_a + (1−i)^2e_a, …]`. So the whole couple behaves as
  `a` together with its couple row.
- All of 40.2–40.4 applies. The two kinds of `(1 − i)` must be kept apart:
  - for a **whole couple**, the factor `(1 − i)` is the couple's own chord, already counted in the tree energy `E(S)` (`ν = n/2`);
  - for a **couple slot**, the factor `(1 − i)` is a genuine excess of the family sum over the single committees.
- **The anomalies** (§35, §37.4) are families of this kind (parallel lane's note). Their two cheapest committees `\{x_0\} ∪ A ∪ B` and `\{x_0\} ∪ C ∪ B`
  differ by swapping the whole couple `A` for its sibling whole couple `C`.
  - `[D]` The `A ↔ C` tie is the difference of two determinants of the form of 40.4: couple rows `(a, b)` with plain rows `x_0, a, b`, against couple rows
    `(c, b)` with plain rows `x_0, c, b`.
  - The sibling couples are an eighth turn apart, `c = ζ_8^ma` with `m` odd. So `c(ζ_8^ma) = ±i\,s(a)`, with `s = x^2 − x^{−2}`: the swap trades the couple's
    plus-shape quadrupole `2\cos 2θ` for its cross-shape one `2\sin 2θ`.
  - So the anomaly compares `V(c(x_0), c(a), c(b))` with `V(c(x_0), ±i\,s(a), c(b))`. This is two-couple type, and §36.4's comparison "carry against the first
    row turned by `i`" takes place inside 40.4's window.

**40.6 What remains** `[C]`.
- The two-couple window has to be decided. That means the order of `(1−i)^2Δ_{oo}`, `(1−i)^3Δ_{oe}` and `(1−i)^4Δ_{ee}` against the outsider ratios
  of 40.1, which sit at `≥ n` relative to the single terms, and against the whole-couple families of 40.5.
- The aim is to show that the two-couple sum never cancels completely below the depth where the swap of `A` for `C` is resolved. The plus-shape against
  cross-shape comparison of 40.5 looks like the cleanest handle.
- Couple-free even families belong to the parallel lane (skeleton item 1).

*The prize is not proved.*

## 41. The Galois tower: the square's symmetries as automorphisms, the real field, quantisation, ramification and twins `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08, gated by the parallel lane, whose corrections and data are marked. `L = \mathbb Q(ζ)`, `ζ = ζ_{2n}`, `n = 2^M ≥ 32`,
`\mathrm{Gal}(L/\mathbb Q) = (\mathbb Z/2n)^*` with `σ_u(ζ) = ζ^u`. `X` is chiral, `x_j = ζ^{k_j}` with `k_j ≡ 1 \pmod 4`. Harness: `experiments/o026gh_galois_tower.py`
(about `3` s, exact in `\mathbb Z[ζ]` plus numerical checks of the term-by-term statements).*

**41.1 The square's eight symmetries are the eight automorphisms over `\mathbb Q(\cos 4π/n)`** `[P]`.
- Let `H = \{u ≡ ±1 \pmod{n/2}\} = \mathrm{Gal}(L/K)`, with `K = \mathbb Q(\cos(4π/n))`. On a chiral configuration its eight elements act as the eight
  symmetries of the square:
  - quarter, half and three-quarter turns: `u = 1 + n/2`, `1 + n`, `1 + 3n/2`, giving `x ↦ ix`, `−x`, `−ix`;
  - axis mirrors: `u = −1` (`x ↦ 1/x`) and `u = n − 1` (`x ↦ −1/x`);
  - diagonal mirrors: `u = n/2 − 1` (`x ↦ i/x`) and `u = 3n/2 − 1` (`x ↦ −i/x`).
- As a group, `H ≅ C_2 × C_4` is abelian, not `D_4`.
  - The reason: `σ_{1+n/2}` multiplies `ζ^k` by `i^k`. That is `+i` on chiral points but `−i` on anti-chiral ones, so after a mirror the "same" Galois element turns the other way.
  - So the eight maps agree with the square's symmetries on the orbit of each chiral set, but they compose differently.
- So **the orbit of `X` under the square's symmetries is exactly its set of Galois conjugates over `K`**. Curie's principle (§36.0) is the
  statement that an `H`-character kills `H`-invariant data.

**41.2 The certificate lives in the real field `K`** `[P]`.
- For `u ∈ H`, `σ_u(G(X)) = χ(u)\,G(X)`, where `χ` is the character of `c(ζ) = ζ^2 + ζ^{−2}`:
  - `−1` on the quarter turns and the diagonal mirrors;
  - `+1` on the half turn and the axis mirrors.

  This is the `\cos 2θ` (`B_1`) pattern, not the geometric `d_{xy}` (`B_2`) of §36.0, because the mirrors also conjugate the coefficient `i`. `[T]` Exact
  at `n = 32` and `64`.
- Hence **`g(X) := G(X)/c(ζ) ∈ K`**:
  - `K` is a totally real field of degree `n/8` in which `2` is totally ramified;
  - its uniformiser `ϖ = 2 − 2\cos(4π/n) = 4\sin^2(2π/n)` is the squared chord of the chiral grid;
  - (Core₂) is a statement about one real number in `\mathbb Q(\cos 4π/n)`, the field of the earlier target `P_k(2\cos 4π/n)`.
- **Every term descends** `[P]` (`[T]` numerically, `10^{−12}`). Each committee term of §38.4 and each pair term of §37.1 is `χ`-isotypic on its own;
  couple pair terms are exactly `0`. So the parity law, the swap law and the couple calculus all run inside `c(ζ)·K`.

**41.3 Quantisation: sizes come in steps of `8`** `[P]`.
- `e(L/K) = |H| = 8`, and `v(c(ζ)) = 4`. So **`v(G(X)) ≡ 4 \pmod 8` whenever `G(X) ≠ 0`**. `[T]` Exact on six sets at `n = 32, 64`.
- So every cancellation beyond the parity law costs a multiple of `8`, one quantum for the eight symmetries.
- This accounts for every excess table so far (§37–§40 and 41.7). It also accounts for `E_{\min} ≡ 0 \pmod 8` in §38: a five-point committee splits
  `p + (5 − p)` at the root, and `p(5 − p) ∈ \{0, 4, 6\}` is even.

**41.4 Ramification is the depth lemma** `[P]`.
- The ramification number of `σ_u` is `i(σ_u) := v(σ_u(π) − π) = 2^{v_2(u−1)}`. This is the depth lemma of §33.1 with `m = 1` and `m′ = u`, and the
  lower jumps are at `2^j − 1`.
- Hilbert's formula (valid because `O_L = O_K[1 − ζ]` is monogenic over `O_K`) gives the different of `L/K`:
  > `d(L/K) = \sum_{h ≠ 1}i(σ_h) = \big(\tfrac n2 + n + \tfrac n2\big) + 4·2 = 2n + 8`.
- *Reading.* These numbers are the cancellations that the symmetry forces:
  - the half turn has `i = n`, and this is exactly the "`1 + τ_0^2` cancels by exactly `v(2)`" of §33.2;
  - each quarter turn forces `n/2`;
  - each mirror forces `2`.

  The quarter-turn cancellation measured in §33.2 (`172`–`188` at `n = 64`) far exceeds its forced `n/2`. That excess is structural, not Galois.
- **The fold ladder** relates successive rungs, with `ε_j := ζ_{2^j} − 1`:
  > `ε_{j+1}^2 = ε_j − 2ε_{j+1}`.
  
  - Two eighth turns make a quarter turn, up to a carry.
  - This is the fold law of §36.1 written on the roots themselves, and §36.3's `(ζ − 1)^n = −2i(1 + …)` is the whole ladder.

**41.5 Twins: Galois over the cyclotomic subfields** `[P]`.
- For `u ≡ 1 \pmod{2^j}`, i.e. over `\mathbb Q(ζ_{2^j})`, `σ_u(ζ^k) = ζ^k·ζ^{(u−1)k}`. The angle depends only on `k \bmod 2^{M+1−j}`, so each inscribed
  regular `2^j`-gon `x·μ_{2^j}`, which is a `2`-adic ball (§38.2), turns rigidly by its own angle.
- Galois preserves `v` and the `2`-adic tree. So `v(G)` is constant on Galois orbits, and zeros come in whole orbits of up to `n/8` configurations
  (up to the square's symmetries).
- The one-dial twin count of §37.5 is this action restricted to one family.

**41.6 The rung expansion, stated correctly** `[P]` / `[D]`.
- Over a subfield `F = \mathbb Q(ζ_{2^j})`, `L` is totally ramified of degree `e = n/2^{j−1}`. For `γ_r ∈ F` and an Eisenstein uniformiser `π`:
  > `v_L\big(\sum_{r<e}γ_rπ^r\big) = \min_r\big(e\,v_F(γ_r) + r\big)` exactly,
  
  because the values are distinct mod `e`.
- The coefficients must lie in `F`. If they lie in `L`, as with coefficients that are functions of the points `a, b`, the powers are not independent and
  terms can tie (parallel lane's correction of the rung picture).
- `[D]` The `γ_r` are coordinates in the basis `π^r`, so `γ_r = \mathrm{Tr}_{L/F}(G·θ_r)` against the dual basis `θ_r`: twisted averages of `G` over the twins of 41.5. So the expansion pushes a tie in `L` down to the valuation of a twin
  average in the smaller field `F`.

**41.7 The anomaly selectors are Galois data** `[T]` (parallel lane) / `[P]`.
- `[T]` In the coarsest anomaly shape (siblings `A, C`, lone point `x_0`, root couple `B`), at `n = 64` and `128`, the excess over the parity baseline
  `4N + n + E_{\min}` is decided by two level-free binary conditions:
  - **H1**: `k_B − k_0 ≡ 12 \pmod{16}`;
  - **H2**: `x_0^4 = a·(ia)·c·(ic)`, with `a, c` canonical bases of the sibling couples.

  | | not H2 | H2 |
  |---|---|---|
  | not H1 | `3n/4` | `3n/4 + 8` |
  | H1 | `3n/4` | `3n/4 +` a bounded tail (`24`–`64` at `n = 64`, `24`–`32` at `n = 128`) |

  All entries are multiples of `8` (41.3). The `n = 64` census of §37.5 (all deep ties on the `×5` coset) is the case `k_0 − k_A ≡ 8 \pmod{16}` of H1. The
  `×5` reading is `[X]` (organising note, 2.6).
- `[P]` *Galois readings.*
  - **H1 is the direction of a twist.** For `Δ = k_B − k_0 ≡ 4 \pmod 8`, `σ_{1+n/8}(b/x_0) = ζ_{16}^{Δ}·(b/x_0)`, i.e. `+i` when `Δ ≡ 4` and `−i` when
    `Δ ≡ 12 \pmod{16}`. So the sixteenth-level Galois twin turns the chord from the root couple to the lone point by `−i` exactly when H1 holds. Equivalently,
    `\binom{Δ/4}2` is odd.
  - **H2 is a torsion coset:** a multiplicative relation among five of the points.

**41.8 What Galois theory does and does not do** `[D]` / `[C]`.
- It supplies:
  - the symmetry, the square's orbit as conjugates over `K` (41.1);
  - the field, `g ∈ \mathbb Q(\cos 4π/n)` (41.2);
  - the quantum `8` (41.3);
  - the forced cancellations, i.e. the different (41.4);
  - the twins, i.e. differential rotations (41.5);
  - the language of the selectors (41.7).
- It does not by itself exclude accidental zeros: they would come in whole Galois orbits, and Galois preserves every `2`-adic size.
- `[C]` The open step is the cascade at the horizon, run in `K`. The deep tail (H1 ∧ H2 and its analogues in other shapes) must be shown to stay bounded,
  i.e. the leading coefficient over the relevant subfield approaches its torsion cosets only to bounded depth.

*The prize is not proved.*

## 42. The coset law of the anomalies: the cascade stops at one carry `[T]` / `[P]` / `[C]`

*This lane, 2026-10-08, gated by the parallel lane, whose H1/H2 table of §41.7 this section explains. Coarsest anomaly shape:
- sibling couples `A = \{a, ia\}` and `C = \{c, ic\}` with `c = ζ_8^ma`;
- lone point `x_0 = ζ_{16}^qa` (`q, m` odd);
- root couple `B = \{b, ib\}`;
- `N = 7`.

*Excess* means `v(G) − (4N + n + E_{\min})`. Harness: `experiments/o026gi_coset_law.py` (about `5` s). `[T]` = exact scratch runs in `\mathbb Z[ζ_{2n}]`, not committed:
`coset/coset_tail.py`, `tie_only.py`, `tie_parts.py`, `oo_symbolic.py`.*

**42.1 H1 is a torsion coset** `[P]`.
- `k_B − k_0 ≡ 12 \pmod{16}` ⇔ `k_B + 3k_0 ≡ 0 \pmod{16}`, since `4k_0 ≡ 4`. Equivalently, `b·x_0^3 ∈ μ_{n/8}`.
- For this shape `v := v_2(k_B + 3k_0) ≥ 3` always. So `ℓ := v(b x_0^3 − 1) = 2^v` measures how close the root couple is to the coset `b = x_0^{−3}`,
  and H1 is the statement `ℓ ≥ 16`.
- This removes the "moving multiplier" of §41.7. Measured against `a` instead of `x_0`, the same coset looks like `×5` at `n = 64` (where
  `k_0 ≡ k_A + 8 \pmod{16}`) and like `×13 ≡ ×(−3)` at `n = 128` (where `k_0 ≡ k_A`).

**42.2 The coset law** `[T]`. Exact on `50` configurations: `n = 128, 256, 512`, the three H2 shapes `(q, m) = (9, 7), (3, 1), (5, 3)` and the non-H2
control `(9, 1)`, with `v` from `3` to the exact coset. The excess is
> **`3n/4 + [\mathrm{H2}]·\min(2ℓ − 8,\ n/4)`**.

- At `v = 3` (H2 without H1) this gives `+8`, the parallel lane's middle entry.
- The tie then deepens by twice the closeness to the coset, minus `8`, until the total excess reaches `n`, one carry. There it stops.
- On the exact coset the excess is exactly `n` and `G ≠ 0`. That coset is one dial with `ψ ≢ 0`, so §37.5's twin count also closes it for every large
  `n`. The two routes are consistent.
- The law fails at `n = 64`, where the rungs (`n/8 = 8`) are too short to separate the terms; §41.7's table covers `n = 64`.

**42.3 Anatomy** `[T]`.
1. **The `A ↔ C` tie alone carries the excess.** For `N = 7` it is exactly `\det B_{S_A} + \det B_{S_C}` (§40.5). Its excess equals that of `G` in every case
   tested.
   - Every five-point committee contains at least one whole couple (checked by hand, parallel lane).
   - The cheapest committees, with `E = n + 24`, are the whole couple `B`, one point of `A`, one point of `C` and `x_0`. They form the family with two
     couple slots.
   - The tied committees `\{x_0\} ∪ A ∪ B` and `\{x_0\} ∪ C ∪ B` cost `n + n/4 + 24`, that is `n/4` more.
   - **So the anomaly is a next-cheapest family competing with a cheapest family that is pinned at the carry.**
2. **Two of the parts of §40.4 meet.**
   - The `(1−i)^2Δ_{oo}` and `(1−i)^3Δ_{oe}` parts of the tie each sit at `3n/4`.
   - Under H2 they meet and cancel down to `2ℓ − 8`.
   - Without H2, the `oo` part carries `2ℓ − 8` on its own, but the `oe` part sits alone at `3n/4`, so the total stays `3n/4`.
3. **The saturation at `n` is the two-slot family.** The family that takes one point from each of `A` and `C`, with two couple slots, sits exactly at the
   carry level, as the pigeonhole of §40.3 predicts. It takes over when `2ℓ − 8` reaches `n/4`.
4. **The coset is not an exact zero.** Symbolically, the `oo` tie has no factor `y − 1`, with `y = b x_0^3`. The `2ℓ − 8` is a `2`-adic near-double root: the
   constant and linear Taylor terms at `y = 1` are `2`-adically deep, and only the quadratic one is shallow.

**42.4 Reading** `[D]` / `[C]`.
- At infinity (the char-`2` limit) the torsion coset `b x_0^3 = 1` behaves as a double zero of the leading form, so there the tail would grow without
  bound, like `2ℓ`.
- At the bound, two things stop it: the rung corrections (the eighth-turn rung `n/4`) and the two-slot family at one carry.
- `[T]` So in this family (`n = 128`–`512`, three shapes) the cascade never passes one carry. This is §36.4's resonance seen exactly: the carry row never equals the first row turned by `i`.
- `[C]` The general claim one would want: **the cascade stops at the carry**, with the excess at most `n`.

**42.5 Open** `[C]`.
- A proof of the law: the Taylor coefficients of the tie at `y = 1`, as elements of `\mathbb Q(ζ_{16})[a]`, together with their valuations.
- The general statement: in every shape the tie is bounded by one carry, the depth at which a family with two couple slots enters.

*The prize is not proved.*

## 43. The anomaly as a split double root: two zeros between the rungs `[T]` / `[P]` / `[C]`

*This lane, 2026-10-08, gated by the parallel lane. The shape is that of §42. `X` lies on the exact coset `b·x_0^3 = 1`. The rotation polynomial (§33.3)
is `G(λX) = λ^{−2N}p_X(λ^4)`, with `N = 7` and `\deg p_X ≤ 7`. Its coefficients are extracted exactly by rotating `X` by `ζ_{32}^j`; these sample rotations
serve only to extract the coefficients. `c_j` are the Taylor
coefficients of `p_X` at `t = 1`, the coset point. Harness: `experiments/o026gj_split_root.py` (about `2` s).*

**43.1 Spinning the shape** `[P]`.
- Rotating `X` by `λ` multiplies `b x_0^3` by `t = λ^4`. So along a rotation orbit the closeness `ℓ` of §42 is the closeness of the spin `t` to the
  coset point `t^* = (b x_0^3)^{−1}`.
- The coset law is therefore a statement about the one-variable polynomial `p_X(t)` near `t^*`.
- **The essential input is the profile below, in particular `c_0 = p_X(1) = G(X) ≠ 0` at the exact coset.** Divisibility then extends non-vanishing to the
  whole rotation family.

**43.2 The Newton profile** `[T]`. Exact at `n = 128` and `256`, for `(q, m) = (9, 7)` and `(3, 1)`.
- The valuations `v(c_j) − v(c_2)`, for `j = 0, …, 7`, are
  > **`[\,n/4 + 8,\ n/4 + 4,\ 0,\ −4,\ 8,\ 4,\ −16,\ −20\,]`**.
- So the Newton polygon of `p_X(1 + u)` has two edges:
  - one of length `2` and slope `n/8 + 4`: **two zeros at `2`-adic depth `n/8 + 4` from the coset point**;
  - one of length `5` and slope `4`: five zeros at root level.
- This is the "edge of length `2` at the critical slope" seen in §33.3, now located.
- Control `(9, 1)` (without H2): `[4, 0, 0, 8, −12, −16, −16, \ast]`, with no deep pair.
- At `n = 64` the profile starts `[56 \text{ or } 64,\ 40,\ 0, …]`: the pair sits at depth `28` or `32`, and the law of §42 fails there. The exhaustive
  `n = 64` census of §37.5 covers that level.

**43.3 Why the grid misses them** `[P]`, given 43.2.
- The admissible spins are dyadic. Every `ω ∈ μ_{2n}` has `v(1 − ω) = 2n/\mathrm{ord}(ω)`, a power of `2`. So `v(t − t^*)` is dyadic for any spins
  `t, t^*` of `2`-power order, chiral or not (parallel lane).
  - For configurations with odd exponents the rotations are `λ = ζ^{2j}`, so `v(t − t^*) ≥ 8`.
  - The rotations that keep chirality are `λ = ζ^{4j}`, with `t ∈ μ_{n/8}`.
- The pair is not. Its depth `n/8 + 4` is not a power of `2` for `n ≥ 64`. At `n = 32` it is `8`, but the shape needs `n ≥ 64`, since the lone point's
  offset `n/8` must lie below the root level; and the profile is claimed only for `n ≥ 128`.
- Hence, by the ultrametric inequality, `v(t − t_i) = \min(v(t − t^*), n/8 + 4)` for both zeros of the pair.
- The five root-level zeros give `v(t − t_i) = 4`, because in this family `v(t − t^*) ≥ 8`.
- So `v(p_X(t)) = v(c_2) + 2\min(ℓ, n/8 + 4) + \text{const}`, which is finite. This is exactly the coset law of §42:
  `2\min(ℓ, n/8 + 4) − 8 = \min(2ℓ − 8, n/4)`.
- **Conclusion.** A configuration of the shape is not a zero whenever the coset configuration on its rotation orbit has the profile 43.2.
  - Every configuration of the shape has such an orbit.
  - When `v = 3`, the coset point corresponds to the mirror image, an anti-chiral configuration. The profile there is the same by the mirror symmetry
    of §36.0.
  - The profile itself is `[T]` on the sampled coset configurations.

**43.3′ Galois reduction and the complete check at `n = 128`** `[P]` / `[T]`.
- `σ_c` with `c ≡ 1 \pmod{16}` fixes `ζ_{16}`. It therefore maps coset configurations of a shape to coset configurations of the same shape
  (`k_A ↦ ck_A`), and it preserves every valuation.
  - So the coset configurations of a shape form `4` Galois classes, `k_A \bmod 16`.
  - This is also why H1 and H2 read only residues mod `16`.
- Mirror images (the anti-chiral coset points of `v = 3` orbits) are the coset configurations of the mirrored shape `(−q, −m)`, with the same root
  depths, since `p_{1/X}(t) = −t^Np_X(1/t)`.
- `[T]` **Complete at `n = 128`** (harness, claim 4):
  - checked over all `32` shapes (`q \bmod 16`, `m \bmod 8`), the `4` classes and both bases of `B`, `256` checks in all;
  - `c_0 ≠ 0` in every check;
  - every root depth near the coset point is `≤ 4` or non-dyadic;
  - the deepest depth is `4` without H2 and `n/8 + 4 = 20` with H2.
- Since odd-exponent spins sit at dyadic depths `≥ 8`, **no configuration of the coarsest anomaly family is a zero at `n = 128`.** The same complete check at
  `n = 256` (scratch `coset/all_classes.py`, not committed) gives `256/256`, with deepest depths `4` and `n/8 + 4 = 36`: **zero-free at `n = 256` too.**

**43.4 Reading** `[D]`.
- At infinity the pair is a double zero exactly at the torsion point `t^*`. A grid point would land on it: that is the accident.
- At the bound the pair is split apart by one sixteenth-rung `n/8` plus one root step `4`, to a depth that falls between two rungs of the dyadic
  ladder. The grid only lives on the rungs, so it can come arbitrarily close to the pair but never land on it.
- This is the divisibility mechanism in its plainest form. A collision would need the bound's split to be a power of `2`.
- *For a school kid:* spin the shape, and the certificate becomes a polynomial in the spin. Two of its zeros sit right beside the special spin, at a
  distance that is not a power of two. The allowed spins only sit at power-of-two distances, so they come close but never land on a zero.

**43.5 Open** `[C]`.
- A proof of the profile 43.2 for every level: the valuations of `c_0`, `c_1` and `c_2` as elements of `\mathbb Q(ζ_{16})[a]`. At each level the check is
  finite (43.3′).
- `n = 64` is exactly the level where the split is dyadic: the pair sits at depth `32` in some classes. The exhaustive census there (§37.5) shows no
  zero.
- *Suggestion* (parallel lane): the deep pair is the split of a char-`2` double root, so the discriminant `c_1^2 − 4c_0c_2` of the local quadratic should
  have valuation `2(n/8 + 4) + 2v(c_2)`. That may be easier to prove than `c_0` and `c_1` separately.
- **The general principle.**
  - Grid spins sit only at dyadic depths `2^e` from any grid point.
  - A zero would need a root of the rotation polynomial at a dyadic depth from the configuration's own spin, with a matching leading digit.
  - Claim: the level splits each double root that exists at infinity by a non-dyadic amount (here one sixteenth-rung plus one root step), so the grid
    cannot hit it; the only alternative is landing on a forced (mirror) zero.
  - If this holds for every anomaly family, the cascade closes as "non-dyadic splitting of the limit roots".

*The prize is not proved.*

## 44. Clear at infinity: level-free valuations, and the first family closed at every level `[P]` / `[T]` / `[C]`

*This lane, 2026-10-08, with the parallel lane's asymptotic framing, couple-free data, rigor check and census marked. Shape and notation as in §42–§43.
Harness: `experiments/o026gk_level_free.py` (about `30` s). Scratch run, not committed: `profile/run_all.sh` and `analyze.py`, for all `16` classes.*

**44.1 On the coset family the certificate is one fixed polynomial** `[P]`.
- Rotate a coset configuration by `λ` and put `U = λa` and `W = λa^{−3}`. The five points of `x_0, A, C` are fixed `ζ_{16}`-multiples of `U`, and the two
  points of `B` are fixed `ζ_{16}`-multiples of `W`. So
  > **`G = Ψ(U, W)`, one Laurent polynomial over `\mathbb Z[ζ_{16}]`, the same at every level `n`**.
- The level enters only through the embedding `ζ_{16} = ζ_{2n}^{n/8}`.
- The spin is `t = λ^4 = U^3W`, with coset point `t = 1`. So `p(t) = Σ_kt^kP_{4k−14}(a)`, and the Taylor coefficients `c_j(a)` of `p` at `t = 1` are fixed
  Laurent polynomials in `a` over `\mathbb Z[ζ_{16}]`.
- `[T]` Computed exactly: exponents `U ∈ [−13, 13]` and `W ∈ [−7, 7]`, coefficients below `2^{15}`. It agrees with the exact certificate at `n = 128`.

**44.2 The level-free valuation lemma** `[P]`.
- Write `c_j(a) = a^e\sum_{r ≤ D}δ_r(a − 1)^r` with `δ_r ∈ \mathbb Z[ζ_{16}]`. This is a finite and exact expansion, because `a^{−e}c_j` is a polynomial;
  `D ≤ 60` here.
- For a primitive `2n`-th root `a`, `v_n(a − 1) = 1`, and `v_n = \tfrac n8v_{16}` on `\mathbb Q(ζ_{16})`. Hence
  > **`v_n(c_j(a)) = \min_r\big(\tfrac n8\,v_{16}(δ_r) + r\big)`** whenever the minimum is attained once,
  
  the same for every `a`.
- Every term is a line in `n`, and the list of lines is complete. Pairs of lines cross only at `n^* = 8Δr/Δw`, and here `n^* ≤ 400` (parallel lane's rigor
  check, met because the expansion is finite). So the lower envelope is fixed for `n ≥ 512`.

**44.3 The coarsest anomaly family is zero-free at every level** `[P]` (exact computer algebra) with `[T]` at `n = 64`.
- **The classes.** `σ_c` with `c ≡ 1 \pmod 4` maps shape `(q, m)` to `(cq, cm)` and preserves valuations. That leaves `8` classes, each with `2`
  orientations of `B`, so `16` polynomials `Ψ`.
- **Root depths at the coset point**, verified for `n = 2^8, …, 2^{16}` and fixed beyond `n^*`:
  - **with H2** (`(1,3), (1,7), (3,1), (3,5)`): one pair at depth `n/8 + 4`, which is non-dyadic for `n ≥ 64`; all other depths are `≤ 4`;
  - **without H2** (`(1,1), (1,5), (3,3), (3,7)`): all depths `≤ 4`.
- Admissible spins sit at dyadic depths `≥ 8` from the coset point (§43.3). So **no configuration is a zero at any level `n ≥ 256`**.
- The remaining levels:
  - `n = 128`: the exact complete check of §43.3′ (`256/256`; the level-free minima tie there for the classes without H2);
  - `n = 64`: the parallel lane's exhaustive census (`16384` sets, §37.5), with no zero;
  - `n = 32`: the shape does not exist, since the lone point's offset `n/8 = 4` would sit at root level.
- **This is the first family of configurations closed at every level.**

**44.4 Clear at infinity, then the bound: bounded families in general** `[D]`, with the lemma `[P]` (parallel lane's framing).
- **The family's polynomial.** In any family with a bounded description, the certificate is one fixed Laurent polynomial over `\mathbb Z[ζ_{2^J}]`. A bounded
  description means:
  - fixed `2`-adic digits of a base exponent;
  - fixed small offsets;
  - rung offsets `q·n/2^j` with `j ≤ J`.
- **Its valuation is a lower envelope.** Each term of its expansion at the bin is a line `\tfrac n{2^{J−1}}w + t`, where `w` is the content measured by the rung field's
  uniformiser and `t` is the tree weight. `v_n(G)` is the lower envelope wherever the minimum is unique.
  - So `v_n(G)` is eventually affine in `n`: **clear at infinity**.
  - Within the family, `G = 0` at large `n` only on loci where the whole leading layer vanishes.
- **Collisions are crossings.** Two lines can tie only at a crossing level `n^*`. Since `n` is a power of `2`, a crossing matters only if `n^*` is one. That is the
  "accident by divisibility", and it is necessary but not sufficient: the units must also match.
  - For the anomaly family the crossings sit at `n = 64`, and none cancels.
- **A crude version for a fixed pattern** (parallel lane). `g_K(z) = G(z^{k_1}, …, z^{k_N})` is a Laurent polynomial over `\mathbb Z[i]`, and `ζ_{2n}` has degree
  `n/2` over `\mathbb Q(i)` (minimal polynomial `z^{n/2} − i`). So if `n/2` exceeds the degree span of `g_K`, then `G_n = 0` forces `g_K ≡ 0`, i.e. a
  forced family. The envelope is the sharp form of this degree bound.
- **Couple-free families** are the case `J = 2`, with coefficients in `\mathbb Z[i]`. `[T]` (parallel lane): for fixed exponent patterns at `n = 128, …, 1024`,
  `v_n(G) = n + \mathrm{const}`. The excess is a shape invariant `e_∞(K)`: `96`, `64`, `72` and `0` on four patterns, from `n = 128` on.

**44.5 What remains: unbounded families** `[C]`.
- The prize regime is not a bounded family. At `N \sim n/4` the number of dials and offset types grows with the level.
- Both lanes' results reduce to one statement (parallel lane):
  > **(R)** For every chiral admissible pattern `K` at its level `n`, the excess satisfies `e_n(K) ≤ n − ν_{\max}(K)`, and at equality the carry row does not cancel.
- Here `e_n(K) = e_∞(K)` from the last crossing on. The deepest couple-free tie found sits exactly at equality (`e = 96 = 128 − 32`). The anomaly family
  reaches it exactly on the coset (§42: excess `n`, one carry), and does not cancel.
- (R) says that a shape's cascade never outruns the resolution budget of its own level.

*The prize is not proved.*

## 45. Exterior jets: the couple law, the pigeonhole, and the Lucas stacking rule `[P]` / `[T]` / `[X]`

*This lane, 2026-10-08, with the parallel lane's (R′) data, stacked-twin observation and gate. This section supplies the top-octave pieces of the
induction of the organising note, "The induction". Harness: `experiments/o026gl_exterior_jets.py` (about `1` s).*

**45.0 Correction to §44.5** `[X]`.
- As stated, (R) (`e_n(K) ≤ n − ν_{\max}`) fails for configurations with two or more couples. In exact scans at `n = 64` and `128` the excess passes
  `n − ν_{\max}` by up to `72`, and passes `n` by up to `16`:
  - `[41, 69, 73, 85, 101, 117, 125]` at `n = 64` has excess `n + 16`;
  - `[41, 53, 57, 65, 69, 105, 121, 133, 245]` at `n = 128` has excess `n + 8`;
  - `G ≠ 0` in every case.
- With at most one couple, (R) holds in every case and equality is attained.
- The corrected target (parallel lane, `[T]` with negative slack in every exact case at `n = 64` and `128`, including couple-rich sets) is
  > **(R′)** `v(G) ≤ 4N + n + E_{\min} + κ(j) + (n − ν′_{\max})`.
  - `κ(j) = \tfrac n2·\{0, 1, 2, 4, 6\}[j]` is the pigeonhole cost of the couple slots (§40.3, and 45.2 below). Here `j` is the minimum, over the cheapest
    committees, of the number of couples a committee splits (one member in, its partner out).
  - `ν′_{\max}` is the deepest pair that is not a couple.
  - (R′) implies `G ≠ 0`.

**45.1 The exterior jet** `[P]`.
- For a cluster `L` put `E(L) := \bigwedge_{x∈L}(1 + r(x)) ∈ Λ(\mathbb C^5)`, with `r = (c, 1/x, 1, x, 1/c)`.
- Its degree-`5` part is the committee sum with every weight set to `1`: `Λ^5E(X) = Σ_{|S|=5}\det(B_S)·\mathrm{vol}`.
- **Merging is a wedge:** `E(L ∪ R) = E(L) ∧ E(R)`, with `L` ordered before `R`. The allocations of committee members between the children are the bidegrees, so
  allocation ties need no separate treatment.
- At a cluster centre `c`, with Hasse rows `ρ_m = D^{(m)}r(c)`, the `Λ^j` coefficients of `E(L)` are subset sums of alternants. Their leading digits are the counts of
  minimal-energy `j`-subsets mod `2` (for `j = 1`, the mass `|L|`), products of binomial coefficients over the subtree (Lucas).
  - For example, the coefficient of `ρ_0 ∧ ρ_1` is `Σ_{s<t}(z_t − z_s)`, and different subsets sit at different depths.
- This is the exterior version of `∏(1 + tx) = Σe_jt^j` (parallel lane).

**45.2 The couple law and the pigeonhole** `[P]`.
- With `ε = 1 − i` (a half-carry), `o_a = (0, i/a, 0, a, 0)` and `e_a = i(c, 0, 0, 0, 1/c)`:
  > **`(1 + r(a)) ∧ (1 + r(ia)) = 1 − ε\,(1 + r(a)) ∧ o_a − ε^2\big[(1 + r(a)) ∧ e_a − i\,r(a)\big]`**.
- A couple costs one half-carry, and carries its dipole `o_a`, whether it supplies one member (`Λ^1`) or both (`Λ^2`). At a full carry `ε^2 = −2i` it
  carries its quadrupole `e_a` and the term `i r(a) = 2r(a)/ε^2`.
- **Pairs.** `o_a ∧ o_c = i(c/a − a/c)\,e_{1/x} ∧ e_x`, of valuation `2ν(a, c)`. This is §40.4's `Δ_{oo}`.
- **Triples.** Any three dipoles wedge to `0`, and so do any three quadrupoles, since each spans a `2`-plane. So the third couple pays `ε^2` and the fifth
  pays the carry term. That gives `κ(j)`.
- *Kid version.* A couple is "one, minus half a carry times its dipole, minus a whole carry times its quadrupole and itself". Only two dipoles fit in the plane.

**45.3 Eighth-turn siblings** `[P]` identity, `[D]` reading.
- For `c = ζ_8^ma` (`m` odd), `c/a − a/c = ζ_8^m − ζ_8^{−m}` has valuation `n/2`. So the dipoles of sibling couples are parallel to order `ε`, and wedging them costs
  one more half-carry.
- *Reading* of §42's `3n/4`: the whole-couple committees cost `n/4` more than the cheapest, and the siblings' parallel dipoles add `n/2`. The window H1/H2 sits on top of that.

**45.4 The Lucas stacking rule** `[P]`.
- **Hasse translation:** `ρ_m(c_2) = Σ_k\binom{m+k}k h^kρ_{m+k}(c_1)`, with `h = c_2 − c_1`. Hence
  > `ρ_m(c_1) ∧ ρ_m(c_2) = Σ_{k≥1}\binom{m+k}k\,h^k\,ρ_m ∧ ρ_{m+k}`.
- By Lucas, `\binom{m+k}k` is odd iff `k \,\&\, m = 0`, so the first odd term is at **`k = 2^{v_2(m+1)}`**, the lowest zero bit of `m`. The even terms before it carry a
  factor `2` and sit at `n + kν` or deeper.
- So **two twins stacked at Hasse order `m` cost `2^{v_2(m+1)}·ν`**, while `2^{v_2(m+1)}ν < n + ν`:
  - `m = 0` costs `ν` (the swap law, §39.2);
  - `m = 1` costs `2ν` (the parallel lane's mutual-pull cancellation, `−1/d^2 + 1/d^2 = 0`);
  - `m = 2` costs `ν`, and `m = 3` costs `4ν`.
- This is the candidate one-line form of the local merge lemma (L): **the cost of a merge is the chord times the lowest zero bit of the Hasse order.**

**45.5 Status** `[C]`.
- **Proved.**
  - The exterior jet and its wedge merge (45.1).
  - The couple law and the pigeonhole (45.2).
  - The siblings' parallel dipoles (45.3).
  - The Lucas stacking rule (45.4).
- **Open.**
  - (R′) as a theorem: that the merge costs, summed over the tree with `κ(j)` for the couples, stay below `n − ν′_{\max}`, and that at equality the carry does
    not cancel.
  - The window at the top octaves, for families beyond the coarsest anomaly shape (§44).

*The prize is not proved.*

## 46. The fold inside the merge: the Lucas rule for `r` stacked twins `[P]` / `[D]` / `[C]`

*This lane, 2026-10-08, gated by the parallel lane, whose two-twin rule (§45.4) this extends and whose caveat on the leading term is built in. It supplies
the equal-order case of (L) at a general octave (organising note, "The induction"). Harness: `experiments/o026gm_lucas_stack.py` (about `2` s).*

**46.1 The identity** `[P]`.
- With Hasse rows `ρ_m`, re-centring at `c` (§45.4), and `h_a = c_a − c`:
  > **`\bigwedge_{a=1}^rρ_m(c_a) = \sum_{k_1<\dots<k_r}\Big[\prod_j\binom{m+k_j}{m}\Big]\det\big[h_a^{k_j}\big]\;ρ_{m+k_1}∧\dots∧ρ_{m+k_r}`**.
- *Proof.* Expand each `ρ_m(c_a) = Σ_k\binom{m+k}{k}h_a^kρ_{m+k}(c)` and use multilinearity. In each column the binomial depends only on the column's
  exponent, so it factors out of the determinant. ∎
- `[T]` Checked for `r = 2, 3, 4`, `m = 0, …, 7` and every exponent set up to `7`.

**46.2 Which exponents survive: the zero bits of `m`** `[P]`.
- By Lucas, `\binom{m+k}{m}` is odd iff `k \,\&\, m = 0`. So the terms with a unit coefficient have every `k_j` in
  > `K_m := \{k : k \,\&\, m = 0\}`, the numbers whose binary digits avoid those of `m`.
- Every other term carries a factor `2` and sits at the carry level.
- Examples:
  - `m = 0`: `K = 0, 1, 2, 3, …`, the ordinary Vandermonde of points.
  - `m = 1`: `K = 0, 2, 4, …`, a Vandermonde in `h^2`.
  - `m = 3`: `K = 0, 4, 8, …`, a Vandermonde in `h^4`.
  - `m = 2`: `K = 0, 1, 4, 5, 8, 9, …`, lacunary.
  - In general `m = 2^t − 1` gives `K_m = 2^t\mathbb N`, and the first `r` exponents give `\det[h_a^{2^t(j−1)}] = ∏_{a<b}(h_b^{2^t} − h_a^{2^t})`. That is a Vandermonde in
    the `t`-fold folded offsets, a product with no cancellation `[P]`.

**46.3 The leading term** `[P]`, with the parallel lane's caveat.
- The leading term of the `r`-twin wedge is the minimum, over `r`-subsets `\{k_j\} ⊂ K_m`, of `v(\det[h_a^{k_j}])`. Its unit digit is the parity of the number of
  subsets that attain it.
- **Typically** the first `r` elements of `K_m` win, since they have the least total degree. This holds when the offsets `h_a` have comparable valuations
  and the lacunary Vandermonde `\det = V(h)\,s_λ(h)` does not cancel.
- In a deep cluster, with offsets at very different depths, a later subset can tie with them or win, and then the Schur factor `s_λ(h)` decides.
- For `m = 2^t − 1` the first-`r` claim always holds, strictly (parallel lane). Every `K_m`-subset is `\{2^tk′_j\}`, so its determinant is `V(H)\,s_λ(H)` in
  `H = h^{2^t}`. Inside a cluster the offsets have positive valuation, so `v(s_λ(H)) ≥ |λ|\min v(H) > 0` for `λ ≠ 0`.
- Two twins (`r = 2`, `K_m = \{0, 2^{v_2(m+1)}\}`) give back §45.4: cost `2^{v_2(m+1)}·ν`.

**46.4 Mixed orders** `[P]` formula, `[P]` pattern, `[C]` leading term.
- The coefficient of `ρ_{p_1}∧\dots∧ρ_{p_r}` in `\bigwedge_aρ_{m_a}(c_a)` is `\det\big[\binom{p_j}{m_a}h_a^{p_j−m_a}\big]`.
- Modulo `2` each binomial is the Lucas indicator `[m_a ⊆ p_j]` (bitwise). So the leading term is a `0/1`-patterned Vandermonde. The formula and the pattern
  are `[P]` by the same multilinearity, and the harness checks both numerically.
- Its general leading term is open. It is the next step of (L) at a general octave.

**46.5 Reading** `[D]`.
- **The fold appears inside the merge.** A twin seen at Hasse order `m` hears the other twins only through the binary octaves that `m` leaves free. At order
  `1` that is squared distances; at order `3`, fourth powers; at order `2^t − 1`, the `t`-fold folded configuration.
- So the octaves of the tree and the orders of the jets are the same binary digits, matched by Lucas.
- *For a school kid:* twins seen at a higher order only hear each other's squares, or fourth powers; each extra `1` in the order's binary digits folds the
  picture once more.

**46.6 Status** `[C]`.
- (L) at a general octave:
  - the equal-order case is proved: the identity and its Lucas exponent sets;
  - the leading term is the minimal `K_m`-subset;
  - the mixed-order leading term is open.
- The sum rule (both lanes) is still open: the costs add along the tree, with no conspiracy across octaves below one carry.

*The prize is not proved.*

## 47. The top-octave table: the costs of rung-scale clusters `[P]` / `[T]`

*This lane, 2026-10-08, gated by the parallel lane. It supplies the rung-scale input to the induction (organising note, "The induction", item 2); below
the rung scale the parallel lane's `K_m` rule (§46) takes over. Harness: `experiments/o026gn_top_octave.py` (about `4` s).*

**47.1 Rung-scale clusters are fixed patterns** `[P]`.
- A rung-scale cluster is a set `P` of points of one `16`-gon `x·μ_{16}` with no antipodal pair: at most one point from each of its `8` antipodal pairs.
- In Hasse rows at `x`, its exterior jet (§45.1) is `\bigwedge_{e∈P}\big(1 + Σ_mw_e^mf_m\big)`, with `w_e = ζ_{16}^e − 1`.
- The coefficient of `f_{m_1}∧…∧f_{m_j}` is `x^{Σm}·Σ_{S⊂P,\,|S|=j}\det[w_s^{m_i}]`, an element of `\mathbb Z[ζ_{16}]`.
- **So the cost of the cluster in degree `j` is `\tfrac n8` times the least `v_{16}` of its `Λ^j` coefficients**, independent of `x` and of the level `n` (§44.2). The
  top of the tree is a finite, level-free lookup.

**47.2 The table** `[T]` (exact; `69` classes up to rotation by `μ_{16}` and Galois `(\mathbb Z/16)^*`; Hasse orders `m ≤ 8`, degrees `j ≤ 5`).

The least `v_{16}` per degree `j = 1, 2, …`; multiply by `n/8` for level units. The harness also prints the Hasse orders `J` that attain each minimum, per
class and degree. The sum rule needs them: components of equal cost but different `J` pick up different binomials `\binom{m+k}k` and offset powers when
re-centred one level up (§46).

| `\|P\|` | cost profiles |
|---|---|
| `1` | `(0)` |
| `2` | `(1,1)`, `(2,2)`, `(4,4)` |
| `3` | `(0,4,4)`, `(0,6,6)`, `(0,8,8)` |
| `4` | `(1,1,11,11)`, `(2,2,10,10)`, `(3,3,8,8)`, `(5,5,12,12)`, `(6,6,16,16)` |
| `5` | `(0,4,4,16,16)`, `(0,6,6,18,18)`, `(0,9,10,19,20)`, `(0,10,10,20,20)` |
| `6` | `(1,1,12,12,25)`, `(2,2,12,12,24)`, `(4,4,14,14,26)`, `(4,4,14,14,28)` |
| `7` | `(0,8,8,20,20)` |
| `8` | `(7,7,16,16,29)`, `(7,7,16,16,31)` |

**47.3 What the table says** `[D]`.
- **It contains the earlier laws.**
  - A single point costs `0`.
  - A pair at `e = 1, 2, 4` costs `1, 2, 4`, i.e. `n/8`, `n/4`, `n/2`. This is the swap law, ending in the couple's half-carry (§45.2).
  - An odd crowd costs `0` in degree `1`, which is the parity law.
- **Costs come in pairs of degrees.**
  - An odd crowd has its mass row as a unit. So `Λ^{2t+1}` costs what `Λ^{2t}` costs whenever the cheapest `Λ^{2t}` component avoids the mass row.
  - An even crowd's mass row is a carry, so its pairs are `(Λ^{2t−1}, Λ^{2t})`.
  - The exceptions (`(0, 9, 10, …)`, for `P = \{0, 1, 2, 4, 6\}` and its class) are exactly the patterns whose cheapest `Λ^2` component uses the mass row.
- **Every cost is finite** `[P]`.
  - For `|P| ≤ 9` the vectors `(w_s^m)_{m ≤ 8}` are linearly independent: they form a Vandermonde in the distinct `w_s`.
  - So the wedges over different `j`-subsets are independent, and their sum cannot cancel.
- **The fullest patterns are the most expensive.** Eight points with one from each antipodal pair cost `7n/8` already in degree `1`; for example
  `Σ_{e<8}ζ_{16}^e = 2/(1 − ζ_{16})` has `v_{16} = 7`.

**47.4 Role in the induction** `[C]`.
- The sum rule combines these level-free top costs with the `K_m` costs below the rung scale (§46) and the read-out at the root (the parity and five-point
  lemmas of §38). The target is (R′) (§45.0).
- What remains is the sum rule itself.

*The prize is not proved.*

## 48. The root read-out: the root needs mass, dipole, quadrupole and two overtones `[P]` / `[T]`

*This lane, 2026-10-08, gated by the parallel lane. It supplies the root read-out of the sum rule (organising note, "The induction"; the edge transfer is the
parallel lane's `T_{J→P} = \det[[m_i ⊆ p_l]]`). Harness: `experiments/o026go_root_readout.py` (about `20` s). Full tables (Hasse orders `≤ 12`) are in scratch
`topoct/readout_*.json`, not committed.*

**48.1 Routes end at the root** `[P]`.
- In the jet recursion each route delivers five Hasse rows `ρ_{m_1}, …, ρ_{m_5}` at the root.
- The committee sum then reads them through the Hasse–Wronskian `W_J = \det[D^{(m_j)}r_i(x)]` of the alphabet, with `J = \{m_1 < … < m_5\}`.
- So the route cost is the sum of three things: the merge costs along the tree, `n·v_2(\text{binomial})` for each binomial used (a binomial divisible
  by `4` costs `2n`), and `v(W_J)`.

**48.2 Hole-free alphabet: the acceptance rule** `[P]`.
- For `r_0 = (x^{−2}, x^{−1}, 1, x, x^2)`: `W_J = x^{Σe − ΣJ}\det[\binom{e_i}{m_j}]`, with `e ∈ \{−2, …, 2\}`. So `W_J` is either a unit or carries at least one factor `2`.
- By Lucas on the `2`-adic integers `e` (with `−2 = …110` and `−1 = …111`), `\binom em \bmod 2 = [m ⊆ e]`. The column of `m` therefore depends only on its type:
  - `m = 0` gives `(1,1,1,1,1)`;
  - `m = 1` gives `(0,1,0,1,0)`;
  - `m = 2` gives `(1,1,0,0,1)`;
  - `m` odd `≥ 3` gives `(0,1,0,0,0)`;
  - `m` even `≥ 4` gives `(1,1,0,0,0)`.
- The five types are independent mod `2` (row reduction; checked by the parallel lane by hand). Hence
  > **`W_J` is a unit iff `J = \{0, 1, 2, a, b\}` with `a` odd `≥ 3` and `b` even `≥ 4`.**
  
  Every other `J` costs at least one carry. `[T]` Checked exhaustively for `J ⊂ \{0, …, 15\}`: `42` such `J`.
- *Reading* (parallel lane). The root needs the mass, the dipole, the quadrupole, and one odd and one even overtone.
- *Consequence.* An order-`1` row, such as a twin slot, yields only odd orders at unit cost, because `K_1` consists of even `k` (§46). So at most two order-`1`
  rows can be read out without an extra raise: the dipole `1` and the odd overtone. Further twins must enter whole, or through carries.
  - `[T]` Check (parallel lane's tree-organised jet computation, scratch `dp/jets.py`). In the extremal couple-free set
    `[49, 77, 133, 145, 157, 173, 253]` (`n = 128`, excess `96 = 3ν_{\max}`), the root merge's bidegree `(2, 3)` is exactly "whole pair + lone point + two
    slots". It ties at `188` with `(0, 5)`, two whole pairs and the lone point, and the tie breaks `24` deeper. So that excess comes partly from an allocation
    tie at the root merge, not from the slots alone.

**48.3 The hole alphabet** `[T]`.
- For `r = (c, 1/x, 1, x, 1/c)`, unnormalised as in the committee form, the rows of `1/c` have Hasse derivatives carrying `(1 + x^4)^{−(m+1)}`. So high orders are
  cheaper at the root.
- Relative to `W_{01234}`, `60` sets `J ⊂ \{0, …, 10\}` lie within one carry. The cheapest sit at `−12`, for example `J = (0, 1, 2, 4, 8)`.
- The routes have to deliver those orders and pay for them. Only the total along the route is meaningful.

**48.4 Normalisation** `[P]`.
- The read-out depends on how the rows are normalised. Scaling a point's row by `f(x)` mixes the Hasse rows triangularly. For example, with
  `(1, x, …, x^4) = x^2r_0` only `J = \{0, …, 4\}` is nonzero.
- The committee sum's valuation does not depend on this choice, but its split into routes does. So the route expansion and the read-out table must use the
  same rows; the committee form's unnormalised `r` is the natural choice.

**48.5 Status** `[C]`.
- Proved:
  - the root acceptance rule for the hole-free alphabet;
  - the edge transfer (parallel lane);
  - the merge rules of §45–§47.
- Tabled: the hole read-out.
- Open: the sum rule, i.e. the route DP and the tone comparison of tied routes, toward (R′).

*The prize is not proved.*
