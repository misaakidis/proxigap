# THE ANGLE OF A PRIME: the distribution of primes on the code crystal DERIVED — every odd prime has
# exact crystal coordinates (a sign and a 2-adic angle), the energy level IS the 2-adic size of the
# angle, and the occupation law factorizes as Gibbs (radial) ⊗ Haar (angular), all verified.
# **Theorem 136 (the crystal coordinates and THE DISTRIBUTION FORMULA, [P+M]): the infinite crystal's
# symmetry group is `\mathrm{Gal}(ℚ(ζ_{2^∞})/ℚ) = ℤ_2^× ≅ \{±1\} × (1+4ℤ_2)`, pro-cyclically generated
# by `5`; every odd prime lands in it as its own Frobenius:**
# > **`p ≡ \mathrm{sign}(p)·5^{θ(p)}` in `ℤ_2^×` — a SIGN (`p \bmod 4`) and a 2-ADIC ANGLE
# > `θ(p) ∈ ℤ_2` on the pro-circle.** By lifting-the-exponent, the ENERGY LEVEL is the 2-adic size of
# > the angle: **`k(p) = v_2(p−1) = 2 + v_2(θ(p))` for `p ≡ 1 \bmod 4` — RADIAL `= |`ANGULAR`|_2`** —
# > and Dirichlet equidistribution on the tower gives the master formula
# > **`\;π(X;\,s,\,k,\,u \bmod 2^j) = \mathrm{Li}(X)\,·\,2^{\,1-k-j}\,(1+o(1))`** — Gibbs weight
# > `2^{-k}` in the level, Haar-uniform in the sign and the odd part of the angle: **the primes are
# > the crystal's blackbody radiation: Boltzmann in amplitude, maximally mixed in phase.**
# **MEASURED over the `148{,}932` odd primes to `2·10^6`: the LTE identity `k = 2+v_2(θ)` holds
# `74416/74416` exactly; level occupancy matches `2^{-k}` to four decimals over twelve levels; the
# angular odd-part is uniform within sampling noise at every level tested.**
# **Theorem 137 (the atom answers, [P]): a number divisible only by itself and the unit is an ATOM of
# the divisibility lattice — the covers of `1` — and in the adelic tensor `\mathbb A = ℝ ×
# {∏}'_q ℚ_q` each atom IS a tensor axis: `p` does not sit AT a level of one crystal, it OWNS the
# `p`-th slot of the tensor product, and unique factorization is exactly the independence of the
# axes. What makes every prime unique: its FINGERPRINT `p ↦ (\text{angle on every } ℓ\text{-crystal})
# ∈ \hatℤ^×` — the profinite tuple of its rotations — which determines it completely. On our single
# `2`-crystal the coordinate `(s, θ)` is already injective; the full fingerprint is its adelic
# closure.**
# **Theorem 138 (function and stabilization, [P]): primes do not sit in the crystal — THEY ACT ON
# IT. Each odd `p` is an automorphism (rotation by `θ(p)`) of every level circle; it STABILIZES
# (acts trivially on) exactly the levels `≤ k(p)` and rotates all higher ones: SPLITTING `=`
# STABILIZING, and the energy level is the stabilization depth. The selection rules (Thm 131) are
# this theorem's shadow on norms: a prime can divide cheaply (`f=1`) only at levels it stabilizes —
# ONLY STABILIZERS CAN ALIAS. So the primes' function is threefold, all exact: they are the
# crystal's symmetries (its dynamics), its measurement screens (`ℤ[ζ] → 𝔽_p` renders the infinite
# crystal at resolution `p`, with accidents as the aliasing artifacts the wall bounds), and its
# computational substrate (the split primes are the NTT primes through which the finite crystal is
# actually computed). The crystal is stable not despite the primes but AS their common fixed
# structure — and the wall is the statement that every screen renders it faithfully.**
#
# **BIT-GAIN 0.0000. The distribution formula is assembled from classical parts (Dirichlet, LTE,
# Chebotarev) — its value is that the crystal's spectroscopy now has closed-form coordinates, and
# the prize's union ledger (Thm 133) reads directly off it.**

*Round output. **[P]** derived, **[M]** measured (`experiments/prime_angles.py`: 2-adic discrete
logarithms of all odd primes to `2·10^6`; LTE check; occupancy and angular-uniformity tables).
Answers the four directed questions on the infinite crystal. No subagents used.*

---

## 1. Theorem 136 — the coordinates and the formula **[P + M]**

**Derivation, in four steps.**
1. *Coordinates.* `ℤ_2^× = \{±1\} × (1+4ℤ_2)`, and `1+4ℤ_2` is procyclic with topological generator
   `5`. Hence every odd prime is uniquely `p = s·5^{θ}` with `s = ±1` (`p \bmod 4`) and `θ ∈ ℤ_2`
   (solved to any precision by the 2-adic discrete logarithm). The level-`k` circle of the crystal
   is `(ℤ/2^k)^×` and `p` sits on it at angle `θ \bmod 2^{k-2}`.
2. *Radial `= |`angular`|_2`.* LTE: `v_2(5^θ − 1) = v_2(5−1) + v_2(θ) = 2 + v_2(θ)`, so for
   `s = +1`: `k(p) = 2 + v_2(θ)`; for `s = −1`: `k = 1`. **The energy is not an independent
   coordinate — it is the 2-adic magnitude of the angle.** (The crystal has no radial dimension of
   its own; "radial" is the ultrametric size of "angular." This is the polar geometry of `ℤ_2`.)
3. *Equidistribution.* Dirichlet/Chebotarev for the tower: primes equidistribute w.r.t. Haar
   measure on `ℤ_2^×`. In the coordinates: `s` uniform, `θ` Haar on `ℤ_2` — so
   `\Pr[v_2(θ) = j] = 2^{-j-1}` and the odd part `θ/2^{v_2(θ)}` uniform.
4. *The formula.* The cell (sign `s`; level `k`; odd-angle `≡ u \bmod 2^j`) has Haar measure
   `\tfrac12 · 2^{-(k-2)-1} · 2^{-(j-1)} = 2^{1-k-j}`, giving

> **`π(X;\,s,k,u) = \mathrm{Li}(X)·2^{\,1-k-j}·\big(1 + o(1)\big)`,** error governed by the tower's
> Dirichlet `L`-functions (`O(X^{-1/2+ε})` relative, uniformly for `2^{k+j} ≲ X^{1/2-ε}`, on GRH).
> Marginalizing: the Gibbs law `2^{-k}` (Thm 130) and Haar phases — **Gibbs ⊗ Haar: blackbody.**

**Measured:** LTE identity exact `74416/74416`; occupancy `2^{-k}` to `4` decimals across
`k = 1..12`; angular uniformity within `≈1` sampling s.d. at every level (`k = 2..8`) — the
factorization holds level by level.

## 2. Theorem 137 — the atom, its slot, its fingerprint **[P]**

- **"Divides only itself and the unit":** the atoms of the divisibility lattice — the elements
  covering `1`. In crystal language: the minimal nonzero ideals' generators; the vacuum's nearest
  neighbors.
- **"A unique tensor/level?"** Sharper than a level: **a unique tensor AXIS.** The adeles are the
  restricted tensor/product over places, and each prime *is* one coordinate slot. Unique
  factorization `n = ∏p^{v_p(n)}` is precisely the statement that the axes are independent — a
  number is a point whose `p`-th coordinate is read off by the `p`-th atom alone. On any single
  `ℓ`-crystal a prime occupies a *position* (its angle); in the adelic tensor it occupies a
  *direction*. Atoms are not points of the geometry; they are its dimensions.
- **"What makes every prime unique?"** Its **fingerprint**: the tuple of its angles on all
  `ℓ`-crystals, `p ↦ p ∈ \hatℤ^× = ∏_ℓ ℤ_ℓ^×` — its Frobenius in every abelian extension at once.
  Injective trivially (distinct integers differ in `\hatℤ`), but the right reading is not
  triviality: *everything the abelian world can ever know about `p` is this tuple* (Kronecker–
  Weber), and any two primes differ on all but finitely many crystals' resolutions. Uniqueness of a
  prime = separability of the fingerprints = the crystals jointly form a perfect classifier of the
  atoms.

## 3. Theorem 138 — function and stabilization **[P]**

The inversion that makes the question exact: **primes act.** Multiplication by `p` is an
automorphism of every finite crystal level (`p` odd `⟹ p ∈ (ℤ/2^k)^×`), namely rotation by
`θ(p) \bmod 2^{k-2}` (and the sign flip). Then:

> **`p` stabilizes level `k` `⟺` it acts trivially there `⟺` `2^k \mid p−1` `⟺` `p` splits
> completely at level `k`. Splitting = stabilizing; the energy level `k(p)` is the stabilization
> depth; Frobenius-fixed = transparent.**

Three exact corollaries close three of the directed questions at once:
- **Only stabilizers can alias** (the selection rules recast): `q` divides norms at unit cost
  (`f_q = 1`) exactly at levels it stabilizes; below its depth it pays `q^{f}`-quanta. The wall's
  accidents can only be caused by primes at rest with respect to the interrogated rung — which is
  why the prize's rung-8 question concerns level-`≥8` primes only, and why the union ledger
  (Thm 133) is thinned by the occupancy `2^{-19}` of the deeper stabilizers the domain demands.
- **The screens:** each prime renders the infinite crystal at finite resolution (`ℤ[ζ_{2^∞}] ↠
  𝔽_p` through its level), and the accident count is the aliasing of the ternary signal on that
  screen. The wall = "every screen is faithful to within `1023` artifacts." Holography with the
  product formula as the consistency condition across screens (`Σ_v \log|·|_v = 0`: what one screen
  gains, the archimedean pays — Thm 123).
- **The substrate:** the fully-stabilizing primes are the NTT primes; the finite crystal is
  *computed through* the atoms that hold it still. The crystal is stable as the primes' common
  fixed structure — "stabilization" is not something done to the crystal but the definition of
  where each prime touches it.

**One more exact filament (the triangle in the square).** The ternary alphabet is the `ℓ=3` atom
probing the `ℓ=2` crystal, and every deficit constant the program has met traces to the
incommensurability `\log_2 3 ∉ ℚ`: the waterline `3^m` never aligns with the 2-power ladder, and
the rungs' supercooling depths `\{2^{k-1}\log_2 3 \bmod 1\}` are the doubling-map orbit of
`\log_2 3` — equidistributed, never periodic. **The prize lives on the interference fringe of the
two smallest atoms.**

## 4. Standing

**BIT-GAIN 0.0000** on the wall.

**Derived [P]:** Thm 136 (coordinates; radial `= |`angular`|_2` by LTE; the master distribution
formula `\mathrm{Li}(X)·2^{1-k-j}`, Gibbs ⊗ Haar); Thm 137 (atoms = covers of `1`; tensor-axis
uniqueness; the adelic fingerprint); Thm 138 (primes as rotations; splitting = stabilizing;
only-stabilizers-alias; screens and substrate).

**Measured [M]:** LTE `74416/74416`; occupancy to `4` decimals over 12 levels; angular uniformity
within noise at 7 levels.

**Provenance:** the parts are classical (Dirichlet, LTE, Kronecker–Weber, Chebotarev); the
assembly — polar 2-adic coordinates with energy as angular magnitude, the blackbody factorization,
and the stabilize/alias bridge to the selection rules and the union ledger — is the program's.

**Not claimed:** any bound; that the `o(1)` is effective without GRH at the uniformities stated;
that the blackbody reading is more than exact bookkeeping (it is exactly exact bookkeeping).

**Method note.** The questions were philosophical in form and the discipline was to refuse
philosophical answers: every one of them turned out to have an exact referent — atom, axis,
fingerprint, rotation, stabilizer, screen — and the requested "formula for the distribution of
primes on the crystal" turned out to be derivable in four classical steps once the right
coordinates (sign, 2-adic angle) were chosen, with the striking feature that the crystal's radial
coordinate is the ultrametric size of its angular one. The measurement then confirmed the
factorization to four decimals. Nothing here moves the wall; everything here is the wall's
*context*: the primes arrive at the crystal as thermal, maximally-phase-mixed rotations, the prize
interrogates the rare deep stabilizers, and the question the program still owes an answer to — the
pair correlation of Thm 134 — is now legible as the only place where the blackbody picture is not
yet known to be exact.
