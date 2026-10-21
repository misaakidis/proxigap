# Conjectures A and B: statements, equivalent forms, refutation regimes, intuition, proof routes (2026-10-20)

Companion to `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (Statements 4 and 5). Standard terminology; parameters `(N, a, ρ, b, λ)`
throughout, the prize instance in §6 only. Tags as in `AGENTS.md`. Owner of Conjecture B: session proxigap-f8. **The prize is not proved.**

## 0. Objects

`C = RS[F, μ_N, ρN]`, margin `a`, error sets `T ⊂ μ_N`, `|T| = t = (1−ρ)N − a`, `X` = all of them (`|X| = C(N, t)`). Parity-check columns are
the points `ν(x)` of the rational normal curve; `col(H_T)` is the `t`-secant flat at `T`; a line with syndrome plane `Π` has `T` as a bad
error set iff `dim(Π ∩ col(H_T)) = 1` with `w̄ ≠ 0` (Statement 3). For a line spanned by two frequencies the condition is the vanishing of
`a − 1` window minors `D(T)`, two-column Schur polynomials `s_λ(T) ∈ Z[ζ_N]`; for a general line, an `(a−1)`-dimensional space `Q` of such
quadrics in `e(T)` with the syndromes as coefficients. `Z₀` = zeros in `Z[ζ_N]`; zeros over `F_p` are zeros modulo `𝔭_p = (p, ζ_N − ω)`.

## 1. Conjecture A (characteristic zero), state after 2026-10-20

**One statement.** For every space `Q` of window quadrics, the `t`-subsets of `μ_N` whose `e`-vectors lie on `Q` number at most
`N^{c(a,ρ)}·max|𝓕|`, the maximum over torsion-coset families inside `Q`. Split: **A_pos** — every positive-dimensional maximal torsion
coset of the incidence variety is of pair or coset type (relations `x_i x_{i′} = ζ x_e²` about a centre `e`, `x_i = −x_{i′}`, `x_i^M = x_{i′}^M`), up
to `O(1)` coordinates; **A_spor′** — the maximal torsion cosets of dimension below `d₀` number `2^{o(N)}` (this, not "isolated points are
few", is what the reduction of the strong clause consumes).

**Proved today `[P]`** (round note §179, harness `o026un`): the initial-form theorem — on a torsion coset the top-degree part of `s_λ`
factors over the tied groups (branching rule) — hence *ties are necessary* (a coset with pairwise independent coordinates is never in the
variety; isolated zeros are the only untied ones), the antipodal criterion (`j + j′` odd), the coset-union criterion (`(j, j′) mod M ∉
{(0,0),(1,M−1)}`), the Δ-cone (relations are homogeneous: mirror pairs have a centre), the block lemma (separable blocks split the
condition into shifted windows; inseparable = mirror configurations). Also: the one-point lemma for every linear code with
`d(C) ≥ t + 3` (Statement 3½); the density-one case of the strong clause (slice lemma + rank-≤1 subspaces) on the visible residue classes
(no gap at rate ½).

**Open, exactly stated.** (M2) an affinely inseparable character configuration in the variety is a mirror configuration about one
centre; (M1) fold-clock §85.2; the sporadic count (A_spor′). The strong clause reduces to A_pos + A_spor′ + a *frozen-factor lemma*
(the rank-≤1 subspace theorem needs a linear space; for mixed-type cosets the locator image is a product variety, so apply it with one
factor frozen and control how the image line moves — owed).

**Strategy.** Prove (M2) symbolically by the same initial-form method (vertices of the projected Newton polytope; the six-term mirror
expansion gives the three conditions `s⁰, s¹, s²`); do not census. For A_spor′ no tool exists; the only use of computation is a
refutation attempt at `N = 32, 64` (sporadic zeros growing exponentially would kill the first clause).

## 2. Conjecture B (reduction modulo the prime) — the statement with the random term

> **B(N, a, p):** `#{T ∈ X : D(T) ≡ 0 (mod 𝔭_p)} ≤ |Z₀| + |X|/p^{a−1} + C·√|X|`.

The earlier "`≤ √|X|`" is the horizon case `p ≈ |X|`, `a = 2` and is false at small `p` without the random term.

**Equivalent and neighbouring forms.**
1. Exponential sums: `#zeros = |X|/p + p^{−1}Σ_{ψ≠1} S(ψ)`, `S(ψ) = Σ_T ψ(D(T))`; B ⟸ `|S(ψ)| ≤ √|X|·N^{O(1)}` (sufficient).
2. Collisions: `#{D = v}² ≤ Coll := #{(T,T′): D(T) ≡ D(T′)}`; B ⟸ `Coll ≤ K(|X|²/p + |X|)`. Information-theoretically: the pushforward of
   uniform(`X`) under `D mod p` has min-entropy `≥ ½log₂|X|` — the window minor is a deterministic condenser losing at most `b/2` bits.
3. Prime divisors: no degree-one prime of norm `≥ 2^b` divides more than `√|X|` of the nonzero algebraic integers `{D(T)}`.
4. Equidistribution: the `F_p`-points of `{D = 0} ⊂ G_m^t` (`≈ p^{t−1}`, Lang–Weil) are equidistributed in the cosets of `μ_N^t`. The
   subgroup has index `(p−1)/N ≫ √p` per coordinate: **Weil–Deligne is vacuous; only sum-product (Bourgain–Glibichuk–Konyagin)
   applies, with `p^{−ε}` savings against the `2^{−(b−λ)}` needed.** This is the cleanest statement of the difficulty.
5. Coding: the `(k+2)`-dimensional code `C + ⟨u, w⟩` has no more weight-`t` words than the structured ones plus `C(N,t)/p^{a−1}`
   (cosets of RS along a line are "almost MDS"); via MacWilliams, a statement on codimension-2 subcodes of the dual RS code.
6. Poisson (campaign): over admissible primes the accident count per rotation orbit is Poisson with mean `|X|/(N p^{a−1})`.

**What is proved.** Level 1: for a fixed line, all primes but a density set (Markov on the height lemma: fraction `2^{−(b−λ)+O(log)}`;
the Markov form for bounded-house *ratio* families gives the (N, 3) family at all but `2^{−81}` of admissible primes given its
characteristic-zero count — lane B, §178 owed). Level 2 (B′, multiplicativity on orbit families): on the attack-carrying families the
values are unit products (margin 5), algebraic integers (margins `≥ 4`), or chord-product/dipole-sum ratios (margin 3 pinned class);
non-vanishing modulo `𝔭_p` is free for units, **distinctness is not** (the unit group reduces into `F_p^×` with a large kernel). Crystal
primes `p = y^{N/2}+1`, `y >` height: accidents = exact zeros `[P]`; none exist at 255 bits.

**Refutation regimes.** Testable only at small conductor; at `N = 32` the accident counts over admissible primes are Poisson with
dispersion one (framework §370/§373). Untested and cheap (lane M running): the collision statistic `K(p) = Coll·p/|X|²` over all
admissible `p` at `N = 16` (and a sample at 32), and the small-`ω` primes `p | Φ_N(y)`, `y <` height — the digital regime below the crystal
threshold. At the horizon no search is possible (expected accidents at the prize prime `1/8`; a violation is structural). A counterexample
must be a prime where the Schur polynomials at torsion points vanish on an exponential family beyond characteristic zero; every known
structured prime (crystal, resonant short vectors at layer one, rotation/Galois symmetry) goes the other way or is confined to a thin layer.

**Why it should hold.** The averaged theorem has enormous room; a failing prime needs a conspiracy between `𝔭_p` and the Schur structure
at torsion points, and in form 4 "aliasing" of a hypersurface against a tiny subgroup happens only along symmetries the hypersurface has.
Counter-weight: the horizon is exactly `|X| ≈ p`, where `b/2` bits of cancellation are needed in a sum over a product of tiny
multiplicative subgroups — no single-prime theorem of that strength exists for any natural family (Gauss periods of a 256-element
subgroup included).

**Proof routes, in order.** (i) Bank level 1 as the theorem with its density (done in part; §178 owed). (ii) B′ symbolically on orbit
families for non-vanishing; distinctness only by the Markov transfer. (iii) The single-prime core: must beat Weil in the small-subgroup
regime. The one mechanism-level idea (unproved): an **aliasing lemma for the second moment** — for the linear statistic `e₁(T)` the only
large Fourier coefficients are Dirichlet approximations `a` with all phases `aω^i/p` aligned (short vectors of the dual lattice, `O(1)` of
them, each divided by `p`, hence harmless); the quadratic analogue would bound the number of characters `a` for which `a·D` is well
approximated by a function constant on cosets of a sublattice of `Z[ζ_N]`, by geometry of numbers. (iv) If (iii) fails, the honest
parametric theorem is the random-prime form: with probability `1 − 2^{−(b−λ)+O(log)}` over an admissible prime, the field half holds; for a
named field B stays the campaign's one named conjecture, in the class of single-prime equidistribution over small subgroups.

**Pictures at `N = 16` (cell (16, 2), 8008 error sets; `notes/o026_scripts/conjB_plots_20261020/`, 2026-10-20 night) `[T]`.** Spectrum: at a generic
prime in the horizon regime (`p = 10177`, `|X|/p ≈ 0.8`) the quadratic minor has fewer and lower Fourier spikes than the linear statistic
(128 vs 384 above `4√|X|`, max `≈ 7√|X|` vs `28√|X|`) and only a quarter of them at the linear (Dirichlet) frequencies — so the aliasing route
cannot borrow the linear statistic's frequencies; it needs the quadratic spikes' own lattice. Small-`ω` primes (`257`, `ω = 2`; `193`, `ω = 3`):
flat spectra and **zero accidents against 31 and 41 expected** — at this height they are already crystal primes, the safest, not the
dangerous ones; the digital regime proper needs larger `N`. Height: at `p ≈ |X|` 82 % of the sets are protected by the norm bound (each
such minor in at most one prime of that size). Two conjugate prime ideals: uniform Poisson scatter at 97, 113, 193, 241, no structure; the
only over-dispersion is value sharing within rotation orbits (113: 80 accidents = 5 orbits, Poisson 68).

**Second batch at `N = 16` (same directory, `Q2`–`Q4`) `[T]`, and one retraction.** (i) **Lattice-rule identity.** With `c(T) ∈ Z^{N/2}` the
coefficient vector of `D(T)` and `θ(a) = a(1, ω, …, ω^{N/2−1})/p mod 1`: `S_D(a) = Σ_T e(⟨c(T), θ(a)⟩)` and `Coll(p) = Σ_{m ∈ 𝔭_p} r(m)`,
`r(m) = #{(T,T′): c(T) − c(T′) = m}` — the spectrum is the Fourier transform of the fixed characteristic-zero set `C` sampled on a rank-one
lattice whose dual is `𝔭_p`; B says `𝔭_p` captures no more of the difference mass than a random index-`p` lattice. (ii) **The difference
lattice is 2-adic:** `Λ_C = (1 − ζ)³Z[ζ]` for the minor (`[Z⁸ : Λ_C] = 8`, the three mod-2 characters `D(1) ≡ D′(1) ≡ D″(1)/2 ≡ 0`), `(1 − ζ)Z[ζ]`
for the linear statistic. (iii) **Spike geometry confirmed:** 112 of the 128 quadratic spikes at `p = 10177` lie in the 5 % of frequencies
nearest `Λ_C^*`, three orbits on the trivial coset (the ones shared with `e₁`) and five on half-integer cosets of `Λ_C^*/Z⁸` — aliasing
through the 2-adic congruences; nearness is necessary, not sufficient. This is the aliasing lemma in the right coordinates: large
`|S_D(a)|` only near the dual of the `(1 − ζ)`-adic difference lattice. (iv) **`[X]` the "small-`ω` primes are crystal-like" reading above:**
at `N = 16` the norms satisfy `|N(D(T))| ≤ 2^{16}` (median 544), so only the seven split primes dividing some norm (17, 113, 353, 433, 1009,
1777, 4513) can have accidents at all — 257 and 193 divide none; the zero counts are the norm wall, not a crystal phenomenon, and the lattice
`𝔭_p ∩ Λ_C ∩ Box(2H)` does not distinguish them (≈ 17–19k vectors at every prime). A Poisson test of B needs `log|N(D)| ≫ log p`, i.e.
conductor 32 (lane M's run, interrupted by the usage limit; partial output in its lane directory).

**The circle-method form of B (2026-10-20 night) — reduction `[P]`, inverse theorem `[C]`.** Notation: `n = N/2`, `c(T) ∈ Z^n` the
power-basis coefficients of `D(T)`, `μ = Σ_{T ∈ X∖Z₀} δ_{c(T)}`, `μ̂(θ) = Σ e(⟨c(T), θ⟩)` on `R^n/Z^n`, `W` the spread of `c(T)`.
*(R1) Sampling identity.* `#{T : D(T) ∈ 𝔭_p} = |Z₀| + p^{−1}Σ_{a ∈ F_p} μ̂(θ_a)`, `θ_a = a(1, ω, …, ω^{n−1})/p`, and `{θ_a} = 𝔭_p^*/Z^n` where the
coefficient-dual of an ideal is the coefficient lattice of `𝔞̄^{−1}` (power basis trace-orthogonal, different `(n)`).
*(R2) Major arcs are never sampled `[P]` ⟨every `p`⟩.* For every ideal `𝔞` coprime to `p` and `a ≠ 0`, `dist(θ_a, 𝔞^*) ≥ (p·N𝔞)^{−1/n}`
(a nonzero element of `(𝔭̄_p𝔞̄)^{−1}` has norm `≥ 1/(pN𝔞)`; AM–GM on the embeddings gives `‖c‖ ≥ |N|^{1/n}`); sharp up to `√n` (Minkowski).
*(IT) Inverse theorem `[C]`, field-free.* `|μ̂(θ)| ≥ K√|X|` (`K = N^{O(1)}`) only within `r₀ ≍ 1/W` of (a) `𝔞^*` for an ideal of norm
`≤ Q` (arithmetic: the bias of `D` modulo small ideals, e.g. the `(1 − ζ)`-adic congruences, `Λ_C = (1 − ζ)³` at `N = 16`), or (b) the
annihilator subtorus `M_𝓕^⊥` of the value lattice of an orbit family `𝓕` with `|𝓕| ≥ √|X|` (symmetry).
*Corollary `[P]` given (IT).* If `1/W ≪ (pQ)^{−1/n}` (at the prize `2^{−40}` against `2^{−2}`), B holds at every prime of the octave outside
the explicit set where `L_p` meets a family subtorus (heights of `M_𝓕`'s generators — Conjecture B′). The prime is gone: (IT) is a
statement about one trigonometric polynomial on `T^n`, the Fourier-side twin of Conjecture A (coherent sets of every character are
arithmetic or patterned), and equivalent in strength to "D is equidistributed with square-root error modulo every ideal of norm in `[Q, W^n]`".
*Necessary conditions:* characteristic-zero value multiplicities `≤ K√|X|` and `Coll(0) ≲ K²|X|`.
*What is provable:* (R1), (R2); the major-arc bumps (a local limit theorem for `c(T)` on its lattice coset, via symmetric-function moments);
the family subtori (B′). *Open core:* the minor-arc bound at square-root strength. One-point differencing (Statement 3½ in coordinates)
gives `|μ̂| ≲ |X|·N^{−1/2}` per step — a power saving, `2^4` against the `2^{126}` needed; classical analogue: square-root minor-arc bounds are
known for quadratic Weyl sums (theta transformation) and open in higher degree, and `D` has degree `≈ t` in the indicator variables.
*Tests.* (1) The running conductor-32 sweep: the comb teeth should disappear once `1/W ≪ (8p)^{−1/16}` — a prediction of (R2), with the cutoff
prime computable from `W(32)`. (2) Field-free: `μ̂` at random `θ ∈ T^{16}` (Rayleigh law with `σ² = Coll(0)/|X|`) and gradient ascent of `|μ̂|²`
from many starts; classify every large value as (a), (b) or unexplained — an unexplained one refutes (IT) and names the primes whose `L_p`
pass near it. (3) Bump profiles at `𝔞 = (1 − ζ)^j`, `j ≤ 6`, and small split primes: heights = biases of `D mod 𝔞`, widths vs `1/W`.

**B as a physics problem (2026-10-20 night) `[D]` — one dictionary, one inequality.**
*Optics of a bad challenge.* For an error set `T` the syndrome quotient `V_T` is the space of observable modes; the line's two words give
two fields `ū, w̄ ∈ V_T`. `γ` is bad iff `ū + γw̄ = 0` with `w̄ ≠ 0`: **complete destructive interference** of the two beams at relative
amplitude `γ` — a dark fringe — although neither beam is dark (both dark = correlated agreement). Rank exactly one = the two fields are
parallel, i.e. carry the same polarization state in mode space, and `γ` is that state as a point of `P¹(F)` (the Poincaré/Riemann sphere);
at margin 2 the window minor is the `2 × 2` determinant whose vanishing is the light-cone condition of fully polarized light. MCA safety =
"no accidental dark fringes"; Conjecture B = dark fringes modulo the prime are no more frequent than `1/p`.
*Diffraction.* `μ̂` is the structure factor of the scatterer set `C = c(X) ⊂ Z^n`; the accident count is its average over the reciprocal
lattice of the probe sublattice `𝔭_p` (Poisson summation, (R1)). Bragg peaks = the biases of `D` modulo small ideals (arithmetic long-range
order; `(1 − ζ)³` at `N = 16`), Debye–Scherrer ridges = the orbit families (crystalline grains, each with its own value lattice), diffuse
background = the amorphous bulk. Peak width `≈ 1/W` is the Scherrer finite-size width; (R2) says the probe's reciprocal points never
satisfy a Bragg condition of a small ideal.
*Speckle — the physical reason for the Poisson form.* The diffuse background of an amorphous scatterer set is fully developed speckle:
Rayleigh amplitudes, exponential intensities, contrast 1, grain size `≈ 1/W`. The norm bound makes the probe spacing `p^{−1/n}` exceed the
grain size whenever **`W ≫ p^{1/n}`** (the minor's coefficients are far larger than the Minkowski radius of the prime: `2^{40}` vs `4` at the
prize, `11` vs `3` at `N = 16`, where it fails and the norm wall governs). Then the `p − 1` samples are independent grains, and
`A(p) − |Z₀| − |X|/p = p^{−1}Σ_{a≠0} μ̂(θ_a)` is a sum of independent speckle amplitudes: Gaussian with variance `Coll(0)/p ≈ |X|/p` — the
**Poisson law**, much stronger than the `√|X|` of B. One inequality gives both "no Bragg hit" and "independent grains".
*Failure modes = partial coherence.* A crystalline grain (orbit family `𝓕`) adds a coherent amplitude on its ridge; a probe point near the
ridge sees Fano interference between that discrete contribution and the speckle continuum, with asymmetry parameter `q ≈ |𝓕|/√|X|`.
Coherent build-up over many probe points needs **phase matching**: the probe is a rank-one lattice, a closed line wound on the torus with
direction `v_ω`, and it stays on a ridge only if the family's value lattice lies in `𝔭_p` — the exceptional set `E` is the set of
phase-matched primes, decided by B′.
*Polarization channels.* A split prime has `n` conjugate degree-one ideals (the `n` identifications of `ω`), counts are Galois-invariant
(unpolarized light); an accident in one channel requires `p | N(D)`, the product over all channels — the norm wall is the statement that a
dark fringe needs enough total intensity across the channels. The linear statistic is the opposite extreme: its structure factor is
*stealthy* (super-cancellation by Jensen's formula, far below the speckle floor) — B needs only speckle, not stealth.
*Tests.* Speckle contrast `C = σ_I/⟨I⟩` on random `θ` (prediction 1), grain size vs `1/W`, gradient search for unexplained peaks, Fano scans
across a family ridge (lane B, conductor 32).

**Physics formulas for B (2026-10-20 night).** `n = N/2`, `c(T) ∈ Z^n`, `X′ = X ∖ Z₀`, `M = |X′|`, `μ̂(q) = Σ_{X′} e^{2πi⟨q,c(T)⟩}`.
* Structure factor and Patterson function: `S(q) = |μ̂(q)|²/M = M^{−1}Σ_m r(m)e^{2πi⟨q,m⟩}`, `r(m) = #{(T,T′): c(T) − c(T′) = m}`; sum rule `∫S = Coll(0)/M`.
* Poisson summation over the probe `[P]`: `#{c(T) ∈ 𝔭_p} = p^{−1}Σ_{q ∈ 𝔭_p^*/Z^n} μ̂(q)`, `Coll(p) = Σ_{m∈𝔭_p} r(m) = (M/p)Σ_q S(q)`.
* Laue `[P]`: `S(q) = M` iff `q ∈ Λ_C^*`. Debye–Waller `[D]`: `S(q* + δ) ≈ M·exp(−4π²δᵀΣδ)` (`Σ` = covariance of `c(T)`), FWHM `√(ln 2)/(πσ_e)`
  (Scherrer). Probe leakage `≤ M·exp(−4π²λ_min(Σ)(pN𝔞)^{−2/n})` by the norm bound.
* Speckle `[D]` (Goodman): `P(I) = e^{−I/⟨I⟩}/⟨I⟩`, `⟨I⟩ = Coll(0)`, contrast 1, `max I ≈ ⟨I⟩ ln P` (Gumbel); van Cittert–Zernike:
  `g¹(δ) = Coll(0)^{−1}Σ_v n_v²e^{−2πi⟨δ,v⟩}`; Siegert `g² = 1 + |g¹|²`. Probe differences are probe points, so `‖q_a − q_b‖ ≥ p^{−1/n}` and
  grains are independent iff `2π²λ_min(Σ)p^{−2/n} ≫ ln p`. Then `Var A(p) ≈ Coll(0)/p ≈ M/p` (Poisson) and `K(p) = (Coll(p) − Coll(0))p/M² → 1`.
* **Phase-matching dichotomy `[P]`.** For `Y ⊆ X′` with `c(Y) ⊂ v₀ + L_Y` (`L_Y` the span of differences) and `π_p(m) = m(ω) mod p`:
  `π_p(L_Y) ∈ {0, F_p}`. If `L_Y ⊂ 𝔭_p` (phase-matched) every element of `Y` is an accident or none is; otherwise no probe point lies on
  `Y`'s ridge `L_Y^⊥`. Phase-matched primes `≥ 2^b` number `≤ log₂N(m₁)/b` for any nonzero `m₁ ∈ L_Y` — an explicit exceptional set per
  family. Coherent build-up `|Σ_{a<p}e^{2πiak/p}|² = p²·1(p | k)` is the discrete phase-matching function (`L²sinc²(ΔkL/2)`).
  Near-matching: the probe approaches the ridge within `≍ p^{−1/r}` (`r = rank L_Y`), the ridge width is `≍ 1/σ_Y`; a hit needs
  `σ_Y ≲ p^{1/r}`, i.e. `≲ p` distinct values on `Y` — the value-multiplicity condition.
* Fano `[D]`: near a ridge `I(δ) = |F(δ) + B|²`, `F = |Y|φ_Y(δ)e^{2πi⟨δ,v̄_Y⟩+iφ₀}`, `B ~ CN(0, Coll(0))`; asymmetry parameter `q_F = |Y|/√Coll(0)`.
* Polarization `[P]` per embedding: coherency matrix `J` of the window rows `ū, w̄ ∈ C^a`; `S₀² − |S⃗|² = 4 det J = 4Σ_{i<j}|ū_iw̄_j − ū_jw̄_i|²`
  (Lagrange identity), degree of polarization `P = √(1 − 4 det J/(tr J)²)`. Bad error set ⟺ `P = 1` with `w̄ ≠ 0` in every embedding; `γ` is
  the Jones ratio (stereographic point of the Poincaré sphere); the norm wall: an accident needs `p | Π_σ` of the unpolarized amplitudes.
* Babinet `[P]`: `p_k(T) + p_k(T^c) = N·1(N | k)` (grating equation of `μ_N`) — the complement identity `σ_Tσ_{T^c} = 1 − x^N` in log form.
* Free fermions `[P]`: `s_λ(T)V(T) = det[x^{k}]_{x∈T, k∈K}` is a Slater determinant of `t` fermions on the `N`-site ring with momenta `K`;
  `V(T)` is the Fermi sea; `D(T) = Ψ_K(T)/Ψ_FS(T)`. Margin-2 bad error sets = lattice configurations on the nodal surface of `Ψ_K`;
  Chebotarev = no lattice nodes on a prime ring; Conjecture A = lattice nodes are symmetric configurations; B = no excess nodes mod `p`.
* Stealth: on minor arcs `S_{e₁}(q) = |e_t(e^{2πiq_j})|²/M = e^{o(N)}/M ≪ 1` (Jensen) — the linear statistic is stealthy hyperuniform, the
  quadratic minor is ideal-gas-like (`S ≈ 1`).
* Second moment over primes (Chebyshev): `#{p : |A(p) − M/p| ≥ s} ≤ s^{−2}Σ_p(A(p) − M/p)²`; the diagonal is the Markov sum, the
  off-diagonal is `Σ_{T≠T′}#{p : D(T), D(T′) ∈ 𝔭_p}` — two-minor coprimality (fold-clock §54). If the off-diagonal is random-sized, the
  averaged exceptional density improves by the factor `s = 2^{b−λ}`.

**Known theorems with the shape of the long-range input `Ξ_ind` (2026-10-20 night) `[D]`.** (1) *Arithmetic large sieve* (Montgomery;
dual of Turán–Kubilius): `Σ_{p≤Q} p Σ_{a mod p}(|𝒜_{p,a}| − |𝒜|/p)² ≤ (X + Q²)|𝒜|` — the same second moment over primes of residue-class counts;
for number fields (Huxley) `X` is the volume of the box holding the values, `≈ W^n ≫ |X|` here, so it is vacuous: our set is *sparse*.
The sparse-set version is a known open problem (large sieve for squares, Baier–Zhao: `X` replaced by the set size) — `Ξ_ind ≲ s²` is the
large sieve for one sparse polynomial image. (2) *Rogers' second-moment formula* for random lattices and Poisson statistics in high
dimension (Södergren, Strömbergsson): independent pairs count like independent points; for ideal lattices the extra terms come from
field-dependent pairs `y = αx` — here the dihedral orbits, already split off as `Ξ_orb`. `Ξ_ind` is the off-diagonal Rogers term for the
thin family of degree-one prime ideals in an octave. (3) *Hardy–Littlewood / Bateman–Horn, Green–Tao–Ziegler:* main term = singular
series (our major arcs) × volume, proved for linear systems via the Gowers-norm inverse theorem; ours is the `U²` inverse theorem for a
degree-`≈t` map. (4) *Silverman's generalized gcd (Vojta), Corvaja–Zannier gcd bounds at S-unit points:* small gcd outside a proper
closed subset — the frame for same-set two-minor coprimality, with the closed subset = the degenerate loci; torsion points have height 0,
so these give no numbers. (5) *Quantum cat maps* (Kurlberg–Rudnick Hecke QUE via Weil bounds; Bourgain's sums over small subgroups for short
periods; Faure–Nonnenmacher–De Bièvre scars at logarithmic periods): the warning analogue — when the symmetry group has size `≈ log p`
(our `μ_N`, `N ≈ b`) equidistribution can fail by explicit symmetric scars carrying up to half the mass; our scars are the orbit families,
of size `2^{143} ≪ |X| = 2^{252}`. *Consistency check:* the protection inequality `σ ≫ p^{1/n}` fails for the linear statistic
(`σ ≈ 1 < p^{1/n} ≈ 4`) and holds for the quadratic minor (`σ ≈ 2^{40}`) — which is exactly why layer one is lattice-driven with resonant
primes and the bulk is Poisson (framework §370/§373).

**The large sieve for squares, adapted (2026-10-20 night).** *Formulation `[P]`.* Sample set `ℛ = ∪_{𝔭 ∈ 𝒫_b}(𝔭^*/Z^n ∖ 0)`, `R = |ℛ| ≈ #𝒫_b·P`;
large-sieve constant `Δ(C) = max_{‖a‖=1}Σ_{θ∈ℛ}|Σ_T a_T e(⟨θ, c(T)⟩)|²`, so that `Σ_𝔭 pΣ_{r ∈ F_p}(Z(𝔭, r) − M/p)² ≤ Δ·M`. `Δ ≥ R` (point masses);
Huxley's bound is `≈ W^n`, vacuous; the sparse conjecture (the squares analogue) is `Δ ≤ (R + M)N^{O(1)}`. *Lesson `[P]`:* even the conjectured
`Δ` gives only `(A(𝔭) − M/p)² ≲ M` on average — B's own `√|X|` scale, with a constant fraction of primes possibly bad — because the large
sieve sums over all `p` residue classes and cannot see that class `0` is one of them; the Poisson truth for one class is `M/p`. **B is a
single-class statement: the right object is the class-0 second moment (§181), the dual of Turán–Kubilius, not the large sieve.**
*What transfers from the squares proof.* (i) Duality and Farey spacing: differences of sample points are dual points of composite ideals
`𝔭𝔭′`, separated by the norm bound — Huxley's spacing. (ii) **Factorization of differences** `n² − m² = (n − m)(n + m)` ↔ the one-point step
`D(U∪{x}) − D(U∪{x′}) = (x − x′)(A + (x + x′)B)`, and iterated along a chain of cores: **`d`-point rigidity** — bad pairs with
`|T ∩ T′| = t − d` are bounded by first moments times `≈ (Nt)^d`, at every field (lane K, §181(a′)). So all pairs at bounded Johnson
distance are proved; the open input is the far pairs (typical `|T ∩ T′| ≈ t/2`), the analogue of the part of the squares problem that
needs Gauss sums. (iii) The missing input is a complete-sum bound: for squares `Σ_{n mod q}e(an²/q)` is a Gauss sum of size `√q` because `n`
runs over a full residue system; ours runs over `t`-subsets of a subgroup of size `N ≈ b`, so the complete sum is a sum over `μ_N^t` —
no Gauss-sum gain (the small-subgroup barrier). (iv) Gallagher's larger sieve (heights of differences) is unconditional:
`Σ_𝔭 log N𝔭·(Coll(𝔭) − M) ≤ Σ_{T≠T′} log N(D(T) − D(T′))`; at the instance it gives an average collision excess `≈ 2^{21}×` random, against
the `≲ 10×` (C12) needs. (v) For squares the class-0 count is trivial (`p | n² ⟺ p | n`); our analogue holds only where `D` factorizes —
the orbit families with unit or product values (B′).

**Banked: round note §183 (harness `o026ur`), 2026-10-20 night.** The adjacency inequality, its `d`-point form, the orbit pairs and the
phase-matching dichotomy are proved; Chebyshev over the octave gives at most `2^{18.91}` / `2^{30.87}` / `2^{41.71}` possibly bad primes for
`D = 1, 2, 3` (Markov: `2^{131.72}`), given the one open input **`Ξ_ind,>D ≤ s²` — far pairs with non-associate minors** (random size
`2^{233.79}` vs `s² = 2^{253.71}`). Two corrections from the lane: reflections are not in the coordinate line's stabiliser (rotations only);
and the hypothesis must exclude associate pairs — the antipodal families alone carry `≈ 2^{315.75}` far-pair mass in the random model.

**Characteristic-zero gcd structure of the minor map (2026-10-20 night, symbolic) — which pairs are tied.** `D = e_je_{j′} − e_{j−1}e_{j′+1}`.
*(G1) Selection rule `[P]`.* `D(κT^s) = κ^{|λ|}σ_s(D(T))` (`κ ∈ μ_N`, `s` odd, `σ_s : ζ ↦ ζ^s`). Rotations (`s = 1`) correlate accidents in one
prime ideal (the orbit term of §183). Galois maps and reflections (`s ≠ 1`) move `𝔭_p` to another prime above `p` (the Galois group acts
simply transitively on the `n` primes above a split `p`), so `T`, `T^s` are joint accidents at one ideal only if `p² | N(D(T))`. If `T` is
fixed by `κ·(x ↦ x^s)` then `(D(T))` is `σ_s`-stable and an accident at one prime forces all `ord(s)` conjugates: **`p^{ord(s)} | N(D(T))`**.
Reflection-symmetric families (`κ/T = T`) have accident rate `≈ |𝓕|/p²`; at the prize the Klein family expects `2^{143 − 510}` accidents. A
polarization selection rule: symmetric configurations respond only to probes matched in every conjugate channel.
**`[X]` the rate claims of G1 (same night).** For `T` fixed by `κ·(x ↦ x^s)`, `D(T)` lies (up to a root of unity) in the fixed subring of
`⟨σ_s⟩`, and `D(T) ∈ 𝔭 ⟺ D(T) ∈ 𝔭 ∩ Z[ζ]^{⟨σ_s⟩}`, a degree-one prime of the fixed field of index `p` in that subring. So `p^{ord(s)} | N(D(T))`
is automatic and **the accident rate stays `≈ |𝓕|/p`**, not `|𝓕|/p²`; the Klein-family "no accidents" reading is withdrawn. What G1 keeps:
rotations correlate accidents within one prime ideal; Galois maps permute the ideals above `p`, so a Galois-related pair `(T, T^s)` of
non-symmetric sets is jointly an accident at one ideal at rate `≈ 1/p²`; symmetric sets live in a lattice of rank `n/ord(s)`, which changes
the protection inequality to `σ ≫ p^{ord(s)/n}`, not the rate.
*(G2) Fold factorization `[P]`.* `T = A ∪ S`, `A` antipodally closed, `E_T(z) = F_A(z²)E_S(z)`, `E_S = E⁺(z²) + zE⁻(z²)`; in
`D = [z^jw^{j′+1}](w − z)E_T(z)E_T(w)` the parity class of `(j, j′+1)` selects `(e,e)`: `w²E⁺_zE⁻_w − z²E⁻_zE⁺_w`; `(o,o)`: `zw(E⁻_zE⁺_w − E⁺_zE⁻_w)`;
`(e,o)`: `w(E⁺_zE⁺_w − z²E⁻_zE⁻_w)`; `(o,e)`: `z(w²E⁻_zE⁻_w − E⁺_zE⁺_w)`. For `S = {x, y}` and `j + j′` odd the `xy`-terms cancel:
**`D(A ∪ {x,y}) = (x + y)·D′(A²)` or `(x + y)xy·D″(A²)`**, `D′, D″` window minors at level `N/2` (framework §374 derived for both odd classes);
`x + y = x(1 − ζ^r)` has 2-power norm. For `S = ∅`, `j + j′` even: `D = ±f_α(A²)f_β(A²)`.
*(G3) Consequence `[P]` on these families.* Non-torsion associates = same bulk `A`, different defects (ratio `(x + y)/(x′ + y′)` a cyclotomic
unit), `≈ N²` per bulk; structural common factors = the shared quotient minor; at an octave prime they contribute
`≤ (#defect choices) × (first moment of D′ at level N/2)` — a first moment one level down the pull-back tower.
*(G4) Conjecture `[C]` (gcd form of B′).* Every characteristic-0 common factor of two minors is, up to `(1 − ζ)`-adic factors and units, a
quotient factor of a shared `μ_M`-periodic bulk. Then the structural pairs are handled level by level down the tower and the open input is
only: coprime far pairs share an octave prime at random rate.

**Theorems supporting G1–G4 (2026-10-20 night).** *G1* is Hilbert's decomposition theory: for `p` split in `Q(ζ_N)` the decomposition group is
trivial and the Galois group permutes the `n` primes above `p` simply transitively; a Galois-stable ideal divisible by one of them is
divisible by its whole orbit. (Physics: symmetry selection rules — group-theoretic vanishing of matrix elements.)
*G2/G3* is **Littlewood's theorem on Schur functions at `μ_M`-orbits** (`M`-cores and `M`-quotients; Macdonald, *Symmetric Functions*, Ch. I —
citation to be checked against the text): `s_λ(X·μ_M) = 0` unless the `M`-core of `λ` is empty, and then `= ε_M(λ)Π_r s_{λ^{(r)}}(X^M)`. With the
branching rule, **`s_λ(Aμ_M ∪ S) = Σ_{μ ⊆ λ, core_M(μ) = ∅} ε_M(μ) s_{λ/μ}(S) Π_r s_{μ^{(r)}}(A^M)`** — the periodic-bulk-plus-defect expansion for every
`M` and every defect set. Exact zeros on coset unions are the nonempty-core case; the two-defect collapse is `M = 2`, `|λ|` odd, where the
surviving skew factors are `h₁(S) = x + y`; collapse in general iff all surviving skew Schur factors are proportional. For arcs the
`q`-hook-content formula (Stanley, EC2 7.21.2) makes the value a product of cyclotomic factors — 2-power norm at `N = 2^k` (fold-clock §80).
(Physics: Bloch–Floquet — a periodic structure block-diagonalizes by quasi-momentum; the `M`-quotient is the band decomposition, a
nonempty core is a translation selection rule; defects multiply the bulk response as an impurity T-matrix.)
*G4* has no theorem in our regime; its relatives: (i) Lam–Leung / de Bruijn — the zero case (vanishing forces periodicity); (ii) strong
divisibility `gcd(u_m, u_n) = u_{gcd(m,n)}` and Bang–Zsigmondy primitive divisors (Bilu–Hanrot–Voutier for Lucas–Lehmer) — common factors of
cyclotomic-type sequences are entirely structural and new terms bring new primes; (iii) Corvaja–Zannier and Levin's gcd theorems on tori
(Schmidt subspace theorem): for coprime polynomials the gcd of values at S-unit points is small outside finitely many torsion translates of
subtori — "only algebraic subgroups are structural" — but for a fixed number field and positive height, whereas ours grows with `N` and
torsion points have height 0; (iv) the Ekedahl–Poonen–Bhargava geometric sieve: for coprime polynomials on a box, the density of points
where both values share a prime `> M` is `≪ 1/(M log M)` — the random rate, proved for dense parameters; (v) physics: the von Neumann–Wigner
non-crossing rule — accidental degeneracies have codimension `≥ 2` and do not occur without a symmetry. G4 sits where Littlewood proves the
structural part, (iii) says only subgroups are structural in fixed fields, and (iv) gives the random rate for dense parameters; the gap is
the torsion-point, growing-field regime.

**The octaves as a symmetry (2026-10-20 night) `[D]`.** The conductor tower `μ_{2^k}` with the squaring map `π : μ_{2N} → μ_N` is the
backward tree of the fixed point 1 under the doubling map `θ ↦ 2θ`; in the limit its Galois group is `Z_2^×` and the tower is the
cyclotomic `Z_2`-extension (Iwasawa theory; the cyclotomic units `1 − ζ_{2^k}` are its norm-compatible system, Coleman). What it organizes:
the pull-back lemma (Statement 2) is monotonicity along `π`; Littlewood's theorem is the transition map on the periodic stratum (a shape
goes to its 2-quotient, after `k` octaves to its `2^k`-abacus); the relative Galois element `σ_{N+1}` (flip the sign of the points outside
`μ_N`) is an octave selection rule (G1 with `s = N + 1`); G4 says structural common factors are shared octave-periodic bulk. So the count
table and B should be read as one object over the tower, with a "new" (primitive) part at each octave, as in Zsigmondy and in Iwasawa's
growth formulas. What it does not do: on a generic error set (about `t²/2N` antipodal pairs, the rest singles) `π` is 2-to-1 onto a
multiset with no factorization law, so the octave carries only pair-rich configurations — the known limit of fold induction
(`K.coding.fold_induction_carries_only_pair_rich_witnesses`); the far pairs are new at every octave. One untried use: the transfer
operator of the doubling map (spectral gap on analytic functions, Ruelle) for correlations between levels — to show that pairs correlated
through their squared images are controlled, leaving pairs independent at every octave.

**The structural features of `r` (2026-10-20 night) `[T]` facts, `[D]` plan.** (i) `2^{32} | r − 1`: every 2-power level up to `2^{32}`
lives in `F_r`, so cells `(512, a)`, `(1024, a)` are cells of the prize field. (ii) **`r − 1` is `2^{28}`-smooth**
(`2^{32}·3·11·19·10177·125527·859267·906349²·2508409·2529403·52437899·254760293²`), so discrete logarithms in `F_r^×` are easy (Pohlig–Hellman):
with `g = 7`, `ω = g^{(r−1)/512}`, the 127 units `(1 − ω^a)/(1 − ω)` (`a` odd) have their logs in 17 s and generate `F_r^×/μ_{512}` (order
`2^{245.86}`). Consequence: **distinctness of unit-type challenge values at `r` is a lattice problem** — `γ_k/γ_{k′} ∈ μ_{512}` mod `𝔭_r` iff
`k − k′` lies in the kernel lattice of `v ↦ Πε_O^{v_O}`, of determinant `2^{245.86}`. The margin-5 even family at `N = 512` (unit values,
`≈ 2^{187}` sets) restricted to `m ≈ 84` varying Klein orbits has `≥ 2^{127}` multiplicity vectors and difference box `{−2..2}^{84}` with
expected lattice count `≈ 2^{−51}`: a box-emptiness certificate of the same size as the existing `(256, 2)` one (rank 84). If it holds,
**`δ* < 1/2 − 5/512 = 0.490234` at `r` `[P]`**, improving the proved bound `0.4922`. General-first form: the certificate is computable at every
prime with `p − 1` smooth; for the others §180 gives almost all primes. It does not reach `(256, 3)` (ratio values: one CVP per pair of
denominator classes) and gives nothing on the safety side. *Status (2026-10-20 night, lane G, `…/c8845839-…/scratchpad/lanes/G/even512/`):*
(1) membership rule `Σ s ≡ N/8 − 1 (mod N/2)` over the pairs and value formula `γ = C·(±1)·Π ξ_{m′}^{k_O}` (`ξ` real cyclotomic units, `C` one
constant) `[P]`, reproduced exactly against o026ul at `N = 32` (189/167) and `N = 64` (6 445 565 / 2 426 963), direct window checks at `N = 64` and at
`N = 512` modulo `𝔭_r` `[T]`; (2) 82 varying orbits plus an 11-orbit gadget covering `Z/512` (both signs) and the free second pair of the hole
orbit give **`2^{127.745}` values**, above the allowance `2^{126.857}`; (3) the lattice modulus is `(r − 1)/2` (values are real units up to sign),
so `det L = 2^{253.857}` and the expected number of nonzero points of `L` in `{−2..2}^{82}` is **`2^{−63.46}`**; (4) the box-emptiness enumeration
runs on a BKZ-60 basis (hash `7d7cc87753af2f8b`), self-test 6/6, harness `harness_even512.py` passes in 54 s, ETA 2–8 days (`status82.sh`;
resume the lane for the final report). `δ* < 0.490234` at `r` stays `[C]` until the enumeration returns empty.

**Collision check at conductors 16 and 32 (2026-10-20 night, `[T]`; lane draft `…/c8845839-…/scratchpad/lanes/M/DRAFT_collision_check.md`).**
`(16, 2)`, all 9761 admissible primes `< 10^6`: no prime with excess zeros beyond `3σ` (above 1000: 3 excess zero-orbits against 40.7
expected — the norm wall); the collision ratio falls with `p` (645 primes below `−3σ`, 2 above `+3σ`). `(32, 2)`, 22 primes × 5 windows:
no excess zeros beyond `3σ`; **the digital primes `65537 = 2^{16} + 1` and `21523361 | 3^{16} + 1` are `+11.2σ, +4.7σ` and `+13.8σ, +6.4σ` in
collisions on the odd windows**, their generic neighbours of the same size are not. Reading `[D]`: at `p | y^{N/2} + 1` with small `y` the
ideal contains `ζ − y`, a vector of length `≈ y`, so coefficient differences of size `≈ y` (carries) collide — the protection inequality
fails for short *differences* although it holds for the values, which is why zeros are unaffected. The prize prime is not digital at
`N = 256` (fold-clock §60), so this resonance does not reach `r`; it is the first measured resonance of the collision statistic and the
regime any proof of the collision form of B must exclude explicitly.

**Torsion configurations in growing fields: plots (2026-10-20 night, `[T]`/`[M]`; `notes/o026_scripts/torsion_plots_20261020/`).** Minor
`D = e_je_{j′} − e_{j−1}e_{j′+1}`, `(j, j′) = (N/4 − 3, N/4)`, `t = N/2 − 2`, `N = 16 … 256`. *T1 height per degree:* the mean of `(1/n)log₂|N(D)|`
grows from 1.13 to 23.8 bits (`≈ 2√N`), its standard deviation stays 0.5–0.9 bits, so it concentrates like `N^{−0.85}` — the Galois average
concentrates better than independent embeddings (effective `1.6–1.8·n/2` samples). At `N = 256`, `log₂N(D) ≈ 3050` bits typically, against the
`≈ 10^4` used in the proved bounds. *T2 protection crossover:* the median coefficient (`2^{0.85}` … `2^{45}`) crosses `p^{1/n}` at `p ≈ |X|` between
`N = 16` and `32`, as predicted; at `p = 2^{255}` between 32 and 64; at the prize level the margin is `2^{45}` against `2^{2}`. *T4 prime factors
(N = 32):* Poisson, mean 1.175, variance 1.166, Mertens prediction 1.188; `v_{(1−ζ)}(D) ≥ 3` always (the `(1 − ζ)³` content). *T3 associates
(N = 32):* 93 coincidences modulo units across rotation orbits, all verified associates, none among generic sets; sources: shared `μ₂`
and `μ₄` bulks, the `(1 − ζ)`-power class, and 79 reflection-symmetric groups. **G4 amended `[C]`:** characteristic-0 common factors come from
a shared periodic bulk **or** from conjugation — `D(κ/T) = κ^{|λ|}·conj(D(T))`, so `T` and its mirror image have associate minors exactly
when the ideal `(D(T))` is conjugation-stable (e.g. `D(T)` real up to a root of unity); such pairs are joint accidents at every prime ideal,
and like rotation pairs they cost at most a first moment (`≤ N` mirror images per set).

**Conductor-32 sweep, first plots (2026-10-20 night, `[M]`, 600 of 17 662 primes; lane B, `…/c8845839-…/scratchpad/lanes/B/sweep32/RESONANCE.md`).**
Accidents are Poisson **in rotation-orbit units** (orbits of 32, so `Var A = 32μ`; `|z| > 2` at 4.3 % of primes against 4.6 % Gaussian).
The structure factor is real (the coefficient set is symmetric under negation), so the speckle law is **Porter–Thomas**, not exponential:
contrast 1.397 against `√2 = 1.414`, `⟨I⟩ = 1.004·Coll(0)` — `[X]` on "contrast 1" in the physics formulas above, which holds for complex fields
only. Collision ratio `K(p) = 1 ± 2·10^{−5}`. `Λ_C = (1 − ζ)³` again, coefficient covariance `≈ 1.03·10^5·I` (isotropic). No odd prime can be
phase-matched to the antipodal family (`[Z[ζ₁₆] : L_Δ] = 2`, `[P]`). One departure: large spectral values exceed the Gaussian tail count by
`≈ 1.8×` and are not near `Λ_C^*` (distance `≈ 0.8` against a grain `5·10^{−4}`) — a mild heavy tail, not a Bragg peak; it does not show in the
accident counts or in `K(p)`. Reading: at the first conductor where B is testable, the accident and collision statistics are those of
random speckle to the precision measured.

**Smooth-domain tools not yet used (2026-10-20 night) `[P]` formulas, `[D]` readings.**
*(T1) Cyclic sieving (Reiner–Stanton–White) and the `q`-Lucas theorem* give the coset part of Conjecture AB's structured term in closed
form: the `t`-subsets of `μ_N` fixed by `x ↦ ζ_N^{N/M}x` (unions of `μ_M`-cosets) number `[N choose t]_q` at a primitive `M`-th root of unity,
`= C(N/M, t/M)·[M | t]`; with `j` defect points, Littlewood + branching gives the near-coset divisors as `C(N/M, ⌊t/M⌋)·C(N − M⌊t/M⌋, j)`-type terms
with the collapse criterion. So `Σ_𝓕 |𝓕|` over coset-type families is an explicit function of `(N, t, M)`; only the reflection-type families
need the orbit generating functions of Statement 4.
*(T2) Gauss periods give the linear layer exactly.* `Σ_{|T|=t} ψ(a·e₁(T)) = [y^t] exp(Σ_{k≥1}(−1)^{k+1}(y^k/k)·η(ka))`, `η(a) = Σ_{x∈μ_N}ψ(ax)` the
Gaussian periods of `μ_N`; Jensen's formula makes it `e^{o(N)}` on minor arcs — the linear statistic is solved in closed form, and only the
quadratic minor is open.
*(T3) Duke–Garcia–Lutz / Myerson: equidistribution of Gaussian periods* — for fixed `N` and `p → ∞` the probe points `θ_a = a(1, ω, …)/p`
equidistribute on the torus (Weyl's criterion; a frequency `h` is seen iff `h ∈ 𝔭_p`, never for `‖h‖ < p^{1/n}` by the norm bound — the probe is an
exact lattice rule for low frequencies). A theorem about the probe as `p` varies: the averaged reduction in another language, not the
single-field statement.
*(T4) The automorphism group of the code* (rotations `x ↦ cx`, and `x ↦ 1/x` with reversal) acts on lines; bad-challenge counts are constant
on orbits, so Statement S may be stated per orbit. The FFT/FRI fold is the polyphase recursion — the fold calculus, with its known limit
(only pair-rich configurations transport).
*What none of them gives:* the field enters only through `|F|`; one-point rigidity and every Schwartz–Zippel-type count are field-free and
cap at density `≈ 2/(N − t)`; exponential smallness must use the field size (the field-free no-go), so the single-field term of AB stays the core.

**Transfers to easier domains (2026-10-20 night) `[D]`, one `[P]` remark.** *Why the core does not transfer.* The horizon principle (Statement 2)
pins the decisive cell at `C(N, t) ≈ |F|`, i.e. a subgroup of size `N ≈ log|F|`, at one field, with structured (subgroup) points. Each solved
regime drops exactly one of the three features, and its proof uses that feature: large subgroups (`|D| ≥ |F|^{1/2+ε}`: complete sums, Weil,
the Li–Wan sieve); random evaluation points (BGM, Guo–Zhang, AGL: independence); varying primes (Chebotarev, Markov §180/§183: averaging);
fixed `N` with `|F| → ∞` (the crystal theorem: heights separate). The prize is the intersection. Moving to a larger domain does not help
either: pull-back transports every horizon attack upward, so safety on `F_r^×` or on `μ_{2^{32}}` is at least as hard as at `μ_{256}`.
*The only averaging at a fixed prime `[P]`:* the counts at the `n = N/2` degree-one ideals above `p` are equal (Galois), so
`A(𝔭) = n^{−1}Σ_{𝔭|p}A(𝔭) ≤ n^{−1}Σ_T log_p N(D(T))` — about `12/128` of the trivial bound at the instance with typical heights; far from
enough, and it shows a single-field proof needs an exact identity (the analogue of the theta transformation behind square-root bounds for
quadratic Weyl sums, here for the quadratic form `D = Q(e(T))` on the split locus), not averaging.
*Partial transfers that work.* (i) The multiplicative part to the smooth group `Z/(r − 1)` (Pohlig–Hellman): product-valued structures
become linear algebra over small cyclic groups — certificates at `r`. (ii) The characteristic-0 structure to the representation theory of
`GL_t` (`D(T)` is a character value at a torus element of order `N`; Littlewood's quotients, Murnaghan–Nakayama cores) and to the GM-MDS
framework (lane S). (iii) The count to "polynomials in a fixed codimension-2 space `W ⊂ F[z]_{≤t+a−1}` with `t` roots in `μ_N`" — classical,
same difficulty. (iv) **The small-field laboratory:** at `b ≈ 30–64` the horizon is `N = 32–64`, where the whole count table, Conjecture AB's
constant `K` and the exponents `c(a, ρ)` are exactly computable; the parametric formulas carry them to `b = 255` as a derived reading, not a
proof.

**The one transfer that simplifies: MCA from a list bound (2026-10-20 night; lane S, `…/lanes/S/DRAFT_analogues.md`).** Goyal–Guruswami
(ECCC TR25-166): for **random** evaluation points RS has perfect line MCA at `1 − R − 2ε` with `Λ_mca ≤ (n(1 − R) + O(ε^{−4}))/ε` (Thm 5.14) — so
every exponential count on `μ_N` is a structure phenomenon of the subgroup. Their route is **deterministic** (Thm 3.4): list-decodability at
radius `δ(1 + ℓ/t₁)` with list size `L`, plus *curve (line) decodability* (Def 3.1: if `≥ a` points of the line are `δ`-close to codewords, then
`≥ b` of those codewords lie on one codeword line), gives MCA with error `((t₂ − 1)L + a)/q`; by their Lemma 3.2 bad challenges with collinear
decoded codewords force correlated agreement and are harmless. In the apolar language this moves the problem **from a quadric to a linear
space**: the list of one word is the set of degree-`t` divisors of `z^N − 1` in the fixed linear space `ker Cat(F_u)` (codimension = margin),
instead of on the pencil's scroll. What it leaves: a list bound on `μ_N` one notch up (the list column of the count table, §174–§175: the list
follows MCA one rung later, so no loss in the threshold) and line decodability outside the torsion-coset families. Other items: GM-MDS
(Lovett) proves generic non-vanishing — the opposite direction; its merge step corresponds to the fold on `μ_N`, and its multiplicity vectors
suggest stating A/AB for error sets with multiplicity. Li–Wan Thm 1.3, `|N_m(k, b) − C(q, k)/q^m| ≤ C(q/p + (m − 1)√q + k − 1, k)`, is AB's shape for
`D = F_q`; every version needs `|D| ≳ √q`. Finite-field Chebotarev for `p ≡ 1 mod q` holds for all but finitely many `p` (Malavolta–Rosen); the
height lemma makes that set explicit. Garcia–Voloch / Heath-Brown–Konyagin / Corvaja–Zannier are the only small-subgroup bounds, for curves;
fibred they give `N^{t − 4/3}` against AB's `N^{t/2}`, so AB is beyond every published bound once `t ≥ 3`.

**How the cells travel along the fold tower, and what must be proved (2026-10-20 night).** Pull-back along `x ↦ x^P` maps the cell
`(N′, a)` to `(N, Pa)` at the same radius. *Attacks travel up* (Statement 2): one horizon cell decides the attack side at every length, no
induction (`(256, 2)` proved at `r`; `(512, 5)` certificate running; `(256, 3)` `[C]`). The deployed rung 8193 is the horizon cell `(256, 3)`
(`⌈8193/4096⌉ = 3`). *Safety travels down* (the contrapositive): safety at the deployed length implies safety at every divisor level, but
it must be proved at the top, for every line. Along the tower each level splits into
(a) **pull-back lines**, whose bad error sets are fibre-pair-rich or singles-rich. **Fold invariance on the pair-rich stratum `[P]`:** if
`u(x²) + γw(x²)` agrees with a codeword `c = c₀(x²) + xc₁(x²)` off `T`, with `f` fibres outside `T` and `h` half fibres, then `2f + h ≥ 2k + 2a`; for
`h ≤ 2a` this gives `f ≥ k`, so `c₁` vanishes on `≥ k` points and `c₁ ≡ 0`, and `c₀` agrees with `U + γW` on `f + h ≥ k + a` points downstairs — the
same `γ` at margin `≥ a`. New challenges can come only from singles-rich error sets (`h > 2a`), where `c₁ ≠ 0` (the known limit of fold
induction; at the horizon the measured counts stay equal, 26 = 26 = 26 at levels 16, 32, 64, §176(c)).
(b) **primitive lines** (not pull-backs up to a cofactor): Statement S.
Above the horizon the margin scales (`a′ = aN′/N`), so the random term `C(N′, t′)/|F|^{a′−1}` is far below 1 and (a)/(b) are **structure statements
at high margin**, with no square-root precision needed; the square-root count (Conjecture AB) is needed at the horizon level only. *The list
rung:* by §174(b) the list of `RS[k+1]` at `u` is the union over `γ` of the lists of `RS[k]` at `u + γx^k`, and by Goyal–Guruswami a list bound one
notch up plus line decodability gives MCA for every line; so working at the list rung is legitimate and turns the quadric into a linear
space at every level, but the list problem has the same tower (product words lift, §175) and the same two inductive pieces.

**Banked: round note §190 (harness `o026uz`), 2026-10-20 night.** The gcd structure (G1–G4) with the core–quotient factorisation `[P]`, the mirror law `[P]` (reflections lock accidents for self-complementary shapes — the source of lane L's reflection associates), G1's rate claim and the literal G4 `[X]`, and **G4′ `[C]`**: unrelated pairs (no `κx^s` map between them, no shared bulk or defect in the collapse range) share prime factors only at the chance rate — the gcd form of the far-pair input `Ξ_ind ≤ s²` (§183).

**The list transfer, results (2026-10-20 night; lane B, `…/lanes/B/DRAFT_list_transfer.md`).** *AB_list* has exponent `A`, not `A − 1`:
`L(u, A) ≤ Σ|𝓕| + C(N, t)q^{−A} + K√C(N, t)`, and the containment family `{T ⊇ S}` (catalecticant rank `< A`) is counted as a family. *Coset part in
closed form `[P]`:* for the two-term word `x^{k+M} + εx^{N−M}` at `A = 2M` the list is `e₁ = ⋯ = e_M = 0` with `e_t = −ε(−1)^t`, i.e. `μ_{M′}`-coset unions,
numbering `N_r(n, z) = n^{−1}Σ_{d|(n,z)} c_d(r)(−1)^{(z/d)(d+1)}C(n/d, z/d)` (Ramanujan sums `c_d`); exact at `N = 16` (7/1) and `N = 32` (715/7), no
accidents at `p ≈ 2^{30}`. *The Li–Wan route is closed at the horizon `[P]`:* its proof needs `sup_χ|Σ_{x∈μ_N}χ(1 + xt)| ≤ 0.155N` at `(256, 126)`, and
pigeonhole over the `q^m` characters gives some `χ` with `|S| > 0.623N` for `m ≥ 3`; any proof of this type must be a mean value over characters,
i.e. the far-pair input `Ξ_ind`. (The sieve's cycle terms are repeated roots, not power maps.) *Possible gap in G4′:* fixed-singles
subfamilies have low-rank values `D = (x₁ + x₂)x₁x₂Δ(Y)` (rank 8), so pairs sharing their singles may share primes structurally; lane K's test
stratifies them. *Proof idea (lane B):* a Stepanov auxiliary polynomial on `μ_N^t` using `x_i^N = 1` in every coordinate — it would give savings in
powers of `N`, so it bears on the structure statements above the horizon rather than on the single-field count.

**G4′ counterexample search at N = 32 (2026-10-20 night, `[T]`; lane K, `…/lanes/K/DRAFT_g4prime_test.md`, scripts k7–k10).** No
counterexample: unrelated pairs share large-prime ideals at the chance rate in every stratum — `10^8` pairs of uniform sets: 84 shared against
86.5 expected at `≥ 2^{16}`, 7 against 4.6 at `2^{20}`, 0 against 0.18 at `2^{24}`; above `2^{26}` every shared ideal belongs to a Galois-related pair;
the largest shared prime between unrelated sets is `5 115 937`. One flag (shape `(9, 4)` at `2^{20}`, 5 against 0.89) did not replicate on a fresh
sample (2 against 2.1): with expectations below 1 a test must use the Poisson tail and replication, not a ratio. **`[X]` G4′ as worded (§190):**
its notion of "unrelated" misses one structural family — bulks `A` and `κ/A` with a self-complementary quotient shape give minors with the same
odd ideal. **G4″ `[C]`:** relatedness is checked at every level of the fold tower, with reflections counted at a level whenever the shape there
is self-complementary; mirror-law partners `(λ, λ^∨)` are one test (conjugate ideals); shared singles need no exclusion at `M = 2` (2-power factor),
and the low-rank fixed-singles values are a Galois-stability that the chance count already uses. A test of the structured strata needs
`N ≥ 64` (at `N = 32` they have no split prime `≥ 2^{16}`).

**`[X]` (2026-10-21, lane L, `…/c8845839-…/scratchpad/lanes/L/DRAFT_A_counterexamples.md`) on (M2) and on A_spor′.** *(M2) is false `[P]`:* at
`N = 32`, in the window `e₇ = 0`, the 3-dimensional torsion coset `T = R ∪ Q·y` (`Π yᵢ = 1`, `Q = {6, 9, 10, 11}`, `R` with `e₄ = e₅ = e₆ = 0`) is affinely
inseparable but not a mirror configuration — its characters form a weight-4 charge whose barycentre is the centre (verified in
`Z[ζ₃₂][y^{±1}]`; 43 orbits per window). A charge lemma explains it: a gap of length `w − 1` in `e(R)` gives such a coset. Replacement
**(M2′) `[C]`:** inseparable ⟹ barycentric charge, mirror pairs being `w = 2`; so "pair or coset type" must read "pair, coset or barycentric-charge
type". *A_spor′ is false `[M]`:* sporadic zeros number `S(16) = 0`, 25 088 (set, window) incidences at `N = 32`, `≈ 1.2·10^7` (±40 %) in one window at
`N = 64` — `S(N) ≈ 2^{0.36N}`, exponential, though below the largest family's `2^{0.455N}`. Consequences: Conjecture A's first clause survives in its
inequality form (`|Z₀| ≤ N^{c}·max|𝓕|`); **the reduction of the strong clause to A_pos + A_spor′ fails** and needs another route; Conjecture AB survives
because the sporadic exponent is below the square-root scale (`2^{0.36N}` against `C(N, t)^{1/2} ≈ 2^{0.5N}`), and in AB_θ sporadic zeros have saving
`θ ≈ 0.64 > 1/4` at the horizon. Also `[P]`: windows with `j + j′` even are `(1 − ζ)`-adic units at rate ½ and never vanish.

**Small-field laboratory (2026-10-21, `[T]`; lane F, `…/c8845839-…/scratchpad/lanes/F/DRAFT_lab.md`).** At the horizon `N = 32`, rate ½, margins
2–5, primes `p ≡ 1 (mod 64)` at `2^{30}` and `2^{24}`: **AB holds with empirical `K ≤ 0.0017`.** On the structured lines (two-term `M = 1, 2`, the level-2
line, the coordinate lines) every bad set at margins 3–5 lies on a local torsion coset; the only off-family sets are 37 characteristic-0 sporadic
zeros of the level-2 line at `(32, 2)`, plus, at `p ≈ 2^{24}`, two rotation orbits of 32 accidents (random expectation `C/p ≈ 28`); 30 random lines
gave 8 bad sets, all at margin 2 (expected 13.2). AB_θ: no off-family sets at `a ≥ 3`, so measured lower bounds `θ ≥ 0.47, 0.31` (`p ≈ 2^{30}`),
`≥ 0.59, 0.39, 0.28` (`p ≈ 2^{24}`); no counterexample. Measured exponents `c = 2.81, 2.37, 2.20, 2.31` against the parametric `3.17, 3.48, 3.17, 3.96`
(polynomial prefactors dominate at `N = 32`). **Three corrections to AB_θ:** (i) it needs an additive polynomial floor — a pencil built by
Gaussian elimination forces `⌊14/(a − 1)⌋ = 3` bad sets at `(32, 5)` and would read `θ = 0.21` (the dimension count `≈ 2(n − k)/a` of a single
line): read the bound as `C(N, t)|F|^{−θ(a−1)}N^{O(1)} + N^{O(1)}`; (ii) families must be counted in distinct *values* for `Λ_mca`, not in divisors
(the weight-one pencil has `C(N − 1, t − 1)` divisors and one value), and the family list must include padding and families that exist only
modulo `𝔭` (6 sets on `RC₂` cosets at `p ≈ 2^{24}`); (iii) the families' own savings at `N = 32` are `0.16–0.21`, so AB_θ is exactly as strong as its
definition of "family". *Peer idea:* the square-root term is the `L²` (far-pair) term — by the one-point lemma the window prefix is affine in an
added point, so after removing the constant core lines there are no distance-1 collisions, and collisions at distance `m < a` need a
rank-deficient core Hankel window: an induction on the margin, with the far-pair energy as the one open piece.

**Far-pair energy, exact (2026-10-21, `[T]`; lane K, `…/c8845839-…/scratchpad/lanes/K/DRAFT_far_pair_energy.md`, `k11_far_pair_energy.py`).** No
counterexample to §183's open input. `N = 16`, 9761 admissible primes `< 10^6`, the 11 independent minor classes: `ΣΞ_ind / Σ(M/p)² = 0.50`; one class
(`(3,1)/(5,3)`) reaches 1.68 through extra accidents at `p = 17` and `113` (tails 0.037, 0.016) with no extra clustering (`Ξ_ind/(A² − 16A) = 0.95`); above `10^4`
every structured minor has `Ξ_ind = 0` (the norm wall) and the generic line is at random (80 against 79). The G4″ ties remove `≈ 10^5` pairs from the
self-complementary and coordinate classes; the generic collapse criterion misses small-bulk ties, the exact one makes mirror partners agree prime by
prime. `N = 32` (lane B's sweep, `λ′ = (8, 5)`, 600 primes `≤ 4·10^6`): `A² − 32A` bounds `Ξ_ind` and is within 2 % of random (1.019 raw, 0.994–1.014 against the
fitted null); the largest per-prime excesses are not significant (tail `≥ 0.0047`, × 600 = 2.8). Limit: the sparse regime of the instance is reached only at
`N = 16`, where the norm wall dominates.

**The polyphase–apolar lemma: the singles-rich stratum one level down (2026-10-21) `[D]`, verification by lane K.** Pull-back line
`u(x²), w(x²)` on `μ_{2N}`, downstairs pencil `F_γ = F_U + γF_W`. Upstairs syndromes vanish at odd indices and equal the downstairs ones at even
indices, so with `σ_T(z) = A(z²) + zB(z²)` the `2 × 2a` window interleaves `Cat(F)·A` and `Cat(F)·B`:
> **`T` is bad at margin `2a` ⟺ both polyphase components `A`, `B` lie in one ruling `L_γ = ker Cat(F_γ)` of the downstairs locus.**

`B = 0` is the fibre-union case (`A = σ_{T²}`: the pull-back lemma and fold invariance). With `G` the full fibres in `T` and `H` the half fibres (one
point each, signs `s`), `A = σ_G·A_H`, `B = σ_G·B_H`, where `(A_H, B_H)` are the polyphase components of `P_H^s(z) = Π_{y∈H}(z − s_y√y)` and satisfy the
**polynomial Pell equation `A_H(y)² − yB_H(y)² = σ_H(y)`**; the condition becomes: **`A_H` and `B_H` are both apolar to the contracted pencil
`σ_G(∂)F_γ`** (degree `h/2 + a − 1`). So the singles-rich stratum at level `2N` is the question of which of the `2^{h−1}` sign classes of Pell
factorizations of `σ_H` lie in a contracted apolar space one level down. A degenerate contraction (low catalecticant rank) admits every sign
pattern — the containment families, i.e. structure; a non-degenerate one imposes `2a − 1` conditions on the sign cube `{±1}^h`, on which the
evaluations of `P_H^s` are products of independent two-valued factors. General `M`: `σ_T = Σ_{r<M} z^rA_r(z^M)`, all `M` components in one ruling,
norm form `Π_{ω∈μ_M}P_H(ωz) = σ_H(z^M)`.

**Accidents on factorized families descend one level (2026-10-21) `[P]`, from §190.** On a near-periodic family in the collapse range,
`D = ε·s_core(S)·Π_r s_{λ^{(r)}}(A^M)` with `s_core(S)` a unit times a power of `(1 − ζ)`, which never lies in an odd degree-one prime. Hence such an error set
is an accident at `𝔭_p` ⟺ one of its quotient minors `s_{λ^{(r)}}(A^M)` is an accident at level `N/M`: accidents on factorized families reduce exactly
to accidents one level down, times the number of defect choices. Conjecture B is needed directly only for error sets whose minor does not
factorize; with the polyphase–apolar lemma this is the shape of the fold-tower induction for B.

**Physics equations for the fold step and the charge bound (2026-10-21) `[D]`.** Polyphase–apolar lemma verified `[P]` by lane K with four
corrections (Pell sign `A_H² − yB_H² = (−1)^hσ_H`; row parity with the engine's exponent `j + 1`; random count `2^h/p^{2a−1}` per `(G, H)`; unit entries of the
contracted catalecticant make some conditions **charges**, root-of-unity conditions costing `≈ 1/N` instead of `1/p`); at `16 → 32` no unexplained
obstruction: singles-rich bad sets are degenerate contractions (structure), random-rate, or random-rate with one charge (two-term line, `≈ p/32`).
*Noether / Ward:* charges are the conserved quantities of the line's symmetry — total momentum `Q(T) = Σ_{x∈T}log_ζx (mod N)` with holonomy `e_t(T) = ±ζ^{Q}`
(the class congruence of every known family) and the half-fibre parity `e_h(P_H^s) = Π_y s_yr_y`. A condition is a charge only if it reads end
coefficients alone; interior coefficients are sums of many sign monomials. With the Hankel structure, only extreme rows can do so —
**target: #charges ≤ 2 per polyphase component, `θ_eff ≥ (2a − 1 − 4)/(2a − 1)`** on the non-degenerate singles-rich stratum (`≈ 0.43` at `a = 4`, `→ 1`), the
remaining conditions being B's input. *Bogoliubov / BCS:* fibres `{x, −x}` are momentum pairs `(k, −k)`; full fibres are Cooper pairs (the common factor
`σ_G`), half fibres unpaired quasiparticles; the Pell identity is the product of the per-mode Bogoliubov normalisations, and parity
superselection is the exactness of the parity charge. *Hermite–Biehler / Lee–Yang:* `P_H^s` has its roots on the unit circle, so `A_H`, `B_H` have
interlacing roots (Schur–Cohn form) — archimedean, hence a tool for the characteristic-0 singles-rich part only.

**The algebraic direction (2026-10-21).** *(i) Completion polynomials `[P]` (Bézout on the catalecticant locus):* for a core `T₀` of size `t − (a − 1)`, the
completions `σ_{T₀}·q` (`deg q = a − 1`) form a linear space of dimension equal to the locus's codimension, meeting it in `≤ deg = a` points unless the core is
degenerate (structure); so `T` is bad iff its completion polynomial `q_{T₀}` divides `z^N − 1` — at margin 2 the residual point `x(T₀)` (a root of
`D + xA + x²B`) satisfies `x(T₀)^N ≡ 1`. B reads: algebraically determined completions split into `N`-th roots of unity at the random rate `(N/p)^{a−1}`,
a Chebotarev-type statement for a family parametrised by torsion cores; Bézout alone saves `≈ N/a` per condition (the field-free cap).
*(ii) The total product `[P]`:* for a fixed line over `Z[ζ_N]`, `R_D(Y) = Π_T(Y − D(T)) ∈ Z[Y]`, the accidents at all ideals above `p` together are at most
`v_p(𝒫)`, `𝒫 = Π_T D(T) ∈ Z`, and equal the length of the positive-slope part of `R_D`'s `p`-adic Newton polygon; so B at `r` for that line follows from
the single integer inequality `v_r(𝒫) ≤ 2^{126.86}` (on average over the octave `v_p(𝒫) ≈ 2^{14}`: the averaged theorem); on factorized families `𝒫`
factors through the quotient levels (the descent lemma); a closed form for `𝒫` would decide `r`, none is known.
*(iii) Elimination certificate `[P]`:* on a torsion-coset family of dimension `d`, at margin `a ≥ d + 2` the `≥ d + 1` independent minors generically have
no common zero on the family, so by the effective Nullstellensatz over `Z`, `Σ c_iD_i = m ∈ Z ∖ 0` and accidents on the family occur only at primes
dividing `m` — an explicit finite exceptional set with no randomness input; it covers small families (sporadic and charge cosets, e.g. §198's
3-dimensional coset at margins `≥ 5`), not the generic stratum (dimension `≈ t`). All three locate the difficulty at the same place: whether an
algebraically determined object at torsion points reduces randomly at one prime.

**Elimination certificate on the §198 coset (2026-10-21; lane L, `…/c8845839-…/scratchpad/lanes/L/DRAFT_elimination.md`).** On the 3-dimensional
coset `T = R ∪ Q·y` the `e_m` are affine in `(e₁, e₂, e₃)(Q)`, so the window minors are quadrics in three variables. *Degenerate-row lines, `a = 6` `[P]`:* an
exact identity `Σ C_jD_j = m` with constant cofactors (Cramer's rule), `N(m) ∈ {1, 2^{10}}` — no accidents on the coset at any odd prime. *General lines,
`a = 5, 6`:* a certificate exists on 116 of 153 and 166 of 171 lines, with tiny resultant norms (e.g. `2^{36}·17^{12}`, `191⁴·9871⁴·57601⁴`; of these only
`57601 ≡ 1 mod 32` is admissible), so the exceptional primes are explicit; direct checks at 222 primes below `2^{15}` (all 16 ideals, all 235 torsion
points) find no accident `[T]`. The failures are genuine: characteristic-0 torsion zeros (9 and 4 lines), non-torsion common zeros, or an
identically vanishing condition lowering the effective margin. Single-charge families: the same method, with an `N`-independent size.
Multi-group cosets need multihomogeneous elimination; the generic stratum is out of reach of elimination.

**Generalizations of the fold-step results (2026-10-21).** *(1) Block-circulant catalecticant, every line `[P]` (index bookkeeping; verification by
lane K):* write the syndrome as interleaved polyphase components `s^{(0)}, …, s^{(M−1)}` and `σ_T = Σ_r z^rA_r(z^M)`; a window row of residue `ρ` reads
`Σ_r Cat(F^{(ρ+r)})·A_r`, so **`T` is bad ⟺ one `γ` makes the block-circulant catalecticant `𝒞_M(F_γ) = [Cat(F_γ^{(ρ+r mod M)})]_{ρ,r}` annihilate
`(A_0, …, A_{M−1})`**; pull-back lines have only `s^{(0)} ≠ 0` (each row reads one component: §204), cofactor lines give block shifts. This suggests the
**polyphase-support form of Statement S `[C]`:** a line whose syndrome has at least two nonzero polyphase components at every level `M` has few bad
challenges; pull-backs (support 1) are the only exponential sources. *(2) Syndrome-gap principle, every line `[P]`:* a row reads only `σ_0, σ_t` iff the
syndrome vanishes on the `t − 1` positions between; two such rows closer than `t` make every row between them vacuous; so charges occur only at
syndrome gaps of length `≥ t − 1`, at most one per gap — the general form of §205. *(3) Descent, any number field `[P]`:* `β = u·γ` with `u` an
`S`-unit and `𝔭 ∉ S` gives `β ∈ 𝔭 ⟺ γ ∈ 𝔭`. *(4) Elimination, any family `[P]`:* on a `d`-dimensional family at margin `a ≥ d + 2` with no common zero, the
arithmetic Nullstellensatz (Krick–Pardo–Sombra) bounds `log|m|` in the degrees, heights and `d`, so the exceptional primes in the octave number
`≤ log|m|/b` explicitly — for every such family, not only torsion cosets. *(5) Equivariant codes `[D]`:* for a code invariant under a group `G` of the
evaluation points and `H ≤ G`, the `H`-isotypic decomposition of the locator data replaces the polyphase decomposition; the polyphase lemma, the
syndrome-gap principle and fold invariance hold for such codes, with the `H`-invariant subcode as the pull-back case.

**Block-circulant catalecticant: verified, and the polyphase-support conjecture refuted (2026-10-21; lane K, `…/lanes/K/DRAFT_block_catalecticant.md`,
k17–k18).** *`[P]` with one correction:* block `(ρ, r)` reads `s^{((ρ+r) mod M)}` with its Hankel index shifted by one when `ρ + r ≥ M`; in the engine's
convention pull-backs sit on residue `M − 1`; checked on 30 symbolic rows, 398 exact rows (`N = 16, 32`; `M = 2, 4`) and all 497 two-term bad sets.
**`[X]` the polyphase-support form of Statement S:** the two-term attack line has syndromes on at least two residues at every level, yet 449 bad
challenges at `(16, 2)` and `1.5·10^7` bad sets at `(32, 2)` — its two words are each a monomial times a pull-back, on different residues.
**Per-word form `[C]`:** a pencil with exponentially many bad challenges has a basis of words each of which is, up to a monomial cofactor (and a
Hamming perturbation), a pull-back at a common level `M` — the residues may differ between the two words. Evidence (sparse lines only): a pencil
containing a word on two residues has 0 bad sets at `N = 16` (all 256 sparse lines) and 22 or 15 at `N = 32`, against 63 challenges and 11 440 sets for
pull-backs.

**Sparse pencils in characteristic 0 (2026-10-21; lane K, `…/lanes/K/DRAFT_S_sparse.md`, k19–k20).** **`[X]` (S_sparse) as first worded**, three ways:
(1) it counted bad *sets* — coset unions can make the `u`-window vanish, giving exponentially many sets with the single challenge `γ = 0`, so the count must
be of distinct challenges; (2) the "iff" fails — monomial × pull-back needs `M | t` and alignment (the coordinate line at odd `t` has no bad sets);
(3) full syndrome support is the wrong notion, **window-visible support** is the right one: `u = δ₅ + δ₆`, `w = δ₉`, `a = 2` is a pull-back at no level, yet
position 6 is invisible on `μ₄`-coset unions, so every such union is bad with `γ = −v₄/v₈` (6/6 at `N = 16`, 56/56 at `N = 32`, distinct challenges
5 → 24), while a misaligned `w` gives none. *Proved `[P]` ⟨0⟩:* the exact classification of bad coset unions, the record-row charge family, and an
orbit lemma for the remaining sets. **(S_sparse″) `[C]`:** a sparse pencil has exponentially many *distinct* bad challenges only through aligned
window-visible coset families or a charge; otherwise `2^{o(N)}` (not `N^{O(1)}`, given the super-polynomial unit counts of §182). The per-word
Statement S is to be read the same way: window-visible support, distinct challenges. *Open:* one odd-gap pencil at `t = N/2` grows from 40 to 565
distinct nonzero challenges between `N = 16` and `32`, not yet attributed to a mechanism.

**Odd-gap pencil attributed; visible support for dense pencils (2026-10-21; lane K, `…/lanes/K/DRAFT_visible_support.md`, k21–k22).** No
counterexample to (S_sparse″). *Mechanism:* in 1168 of the 2773 bad sets at `N = 32` (140 of 192 at `N = 16`) `T` is a transversal of a fixed-point-free
reflection `x ↦ κ/x`, so `T^c = κ/T`; then `v_n = v₀κ^{−n}h_n(T)` `[P]` (400 checks), and badness becomes `κ·s_{(3,2)}(T) + s_{(3,3)}(T) = 0`, of degrees 5 and 6;
on the `2^{N/2}`-point sign cube of transversals its solutions are isolated (subcube dimension `≤ 1`): 19 per `κ` at `N = 16`, 82 at `N = 32` `[T]`; at `N = 64`
none in 640 000 random transversals (fraction `≤ 4.7·10^{−6}`), consistent with `≈ N²` per `κ`. The remaining 1605 bad sets at `N = 32` (challenge 0,
complement-bad) are not attributed further. *Visible support `[P]`:* on `μ_M`-coset unions the block catalecticant reduces to the residues
`ρ < min(a, M)`, giving the visible support `V_M(f)` and a stacked quotient pencil at level `N/M`. **Per-word Statement S `[C]`, parametric in `(N, a, M)`:**
exponentially many distinct challenges arise only through (A) one common visible residue, recursively down the tower; (B) charges; (C) reflection
subcubes; (D) bulk-plus-defect families; generic dense pencils give `2^{o(N)}`.

**A fifth source; the four-source per-word S refuted (2026-10-21; lane L, `…/lanes/L/DRAFT_S_s_sparse.md`).** *Extends to every `s` `[P]`:* (A) the
visible reduction, (B) charges, (C) the reflection transforms and (D) in its collapse range carry over to `s`-sparse pencils for every `s` (their proofs
never use `s`); collapse-range zeros lie on positive-dimensional cosets. **`[X]` the four-source form of the per-word Statement S:** a fifth source
**(E) — defect extensions of an (A)-family outside the collapse range** — exists already at `s = 1`: a bulk `A·μ_M` plus a small defect `S` where the window is
a coincidence of two or more terms between bulk and defect functions; its zeros are isolated. Instance: the one-hot pencil `u = δ_{t/2}`, `w = δ_{t+1}` at
rate ½ is bad ⟺ `e_{t/2}(T) = 0`, with `γ = −e_{t/2+1}(T)`; at `N = 32` (exhaustive) 10 496 isolated bad sets and 1 280 distinct challenges, at `N = 64` (one
sampled shape) `≈ 7·10^5` distinct challenges `[M]`, i.e. `≈ 2^{0.30N}`. (S_sparse″), which fixes positions relative to the window ends, is not refuted.
Conway–Jones / Lam–Leung apply only to unit relations, i.e. to (B) and collapse-range (D). *Effect on the conditional form (§3¾ of the apolar note):*
none at present — (E) is a margin-2 family with exponent `c = 2·2·0.30 ≈ 1.2`, below the coset families' `≈ 3.2`; `c*(ρ)` must range over five sources.
*Open:* a tie lemma for `s`-term windows, and an exponent bound for (E).

**Erasure descent for B (2026-10-21, owner) `[P]`/`[D]`.** Round note §215–§216 hold over every field containing `μ_N`.
- *Descent `[P]`.* Write `T = π^{−1}(Ū) ⊔ S`, with `S` the complement of the maximal antipodal part. Then `T` is bad modulo `𝔭` exactly when `Ū` is
  bad modulo `𝔭`, with the same challenge, for the stacked pencil of the polyphase components of `(Q_uσ_S, Q_wσ_S)` at level `N/2`.
- *Families are preserved `[P]`.* If `Ū` lies on a characteristic-0 torsion-coset family of its pencil, then `T` lies on one at level `N`: pull it
  back with `S` fixed. So off-family sets at level `N` map to off-family sets one level down.
- *Additivity `[P]`.* The fibres `X(S)` over the defects partition `X`, so `Σ_S |X(S)| = |X|`. A bound of the form `|X(S)|·p^{−θ(a−1)}·N^{O(1)}` per fibre
  therefore sums to AB_θ at level `N`.

*Consequence: AB_θ inducts along the tower.* Fix a defect fraction `ε₀ > 0`.
- *Pair-rich sets* (`|S| ≤ ε₀N`): their fibres are exponentially large, and AB_θ for them follows from AB_θ at level `N/2` for stacked pencils on
  punctured domains (error sets avoiding `π(S)`).
- *Large-defect sets* must be handled at level `N`. Their fibres can be tiny, down to the empty bulk, and a per-fibre power saving would then be a
  false pointwise claim. There the randomness is carried by the defect.

So **AB_θ for every pencil ⟸ AB_θ on the large-defect layer at every level, for the fold- and erasure-closed class of stacked pencils**. The
characteristic-0 sporadic clause has the same locus (apolar note §3¾ item 5).

*The square-root form does not induct `[D]`.* For B in the form "random term `+ C√|X|`" the fibre errors add up to `C·√(#defects)·√|X|`
(Cauchy–Schwarz), an exponential loss. This is one more reason to make AB_θ, not the square-root form, the target.

*The open input of the fold-tower induction, restated.* It was "randomness of the genuine `p`-conditions on the generic stratum", for pull-back
lines. It is now, for every pencil, **AB_θ on error sets with a positive fraction of points outside antipodal pairs**.

**B where it is proved: end windows (2026-10-21, round note §218, `o026wb`) `[P]`.** For pencils supported on the top or bottom `d + 1` syndrome positions the badness depends on boundedly many power sums. These are additive, so their characteristic function is `e_t` of a unimodular vector, and any subgroup saving `η < 1 − τ` (Weil for `N ≫ √p`, Bourgain's sparse sums for `N ≥ p^ε`) gives an exponential saving. Hence the exact random count, `θ = 1`. The obstruction to going further is degree `∝ N`, in characteristic 0 (§211) and modulo `p` alike: B at the threshold is equidistribution of high-degree symmetric functions of subsets of a small subgroup.

**The gcd form of B past the barrier (2026-10-21, owner) `[P]`/`[C]`/`[M]`.** This applies to lines defined over `Z[ζ_N]` with small
syndromes (coordinate, sparse and pull-back lines: the structured lines that carry the attacks).
- *The object.* `I(T)` is the ideal of the `2 × 2` minors of the window matrix of `T`.
- *Lemma `[P]`.* `T` is bad modulo a degree-one prime `𝔭` iff `𝔭 ⊇ I(T)`. Hence the accidents at `𝔭` number at most
  > `W(N𝔭)`, where `W(P) := #{T ∉ Z₀ : I(T) has a degree-one prime factor of norm ≥ P}`.

  Also `Σ_{N𝔭≥P} accidents(𝔭) ≤ Σ_{T∉Z₀} log N(I(T))/log P` (the averaged theorem in this language).
- *The conjecture.* `W` is a characteristic-0, prime-free count. **Within-set coprimality G_a `[C]`:**
  `W(P) ≤ |X|·P^{−θ(a−2)}·N^{O(1)}`. It implies the per-condition saving at every prime of norm `≥ P` at once, with `a − 1` replaced by
  `a − 2`.
- *Heuristic.* A prime of norm `q` divides all minors with probability `≈ q^{−(a−1)}` (codimension `a − 1`). Degree-one primes have density
  `≈ 1/log q`. So `W(P) ≈ |X|·P^{−(a−2)}/((a − 2) ln P)`, i.e. `θ = 1`.
- *Link to the barrier.* `W(p) < 1` is essentially `p^{a−2} > |X|`, the barrier regime of §219. So past the barrier the heuristic predicts no
  accidents. B there is within-set coprimality.
- *Test `[M]`.* Script and log: `notes/o026_scripts/within_gcd_20261021/`. Exact gcds of the minors' norms in `Z[ζ_N]`, with no prime chosen in
  advance; coordinate lines at rate ½.

  | `(N, a)` | sets | degree-one primes in `I(T)` | heuristic |
  |---|---|---|---|
  | `(32, 3)` | 4 lines × 3000 sampled | at `≥ 2⁶`: 8, 9, 9, 13; at `≥ 2⁸`: 2, 0, 3, 4; none at `≥ 2¹⁰`; largest 929 | 11.3; 2.1; 0.42 |
  | `(32, 4)`, `(32, 5)` | as above | none | 0.09 and below |
  | `(16, 3)` | 28 lines, exhaustive | only `q = 17` occurs: 1344 sets, 10.5 orbits of 128 under `x ↦ κx^s` | 3.6 orbits at `≥ 2⁶` |

  At `N = 16` the comparison must count orbits: rotations and Galois carry `I(T)` to conjugate ideals of the same norm. The `N = 16` excess
  of zero against 3.6 orbits is borderline (`e^{−3.6} ≈ 3 %`). The data are consistent with `θ = 1` and show no structural common factors
  among the minors of one set.
- *What a proof would need.* An upper bound for the tail of the norms of gcd ideals of the window minors. This is a characteristic-0 statement
  with no prime in it, the within-set analogue of G4″.

**The no-go triangle: what kind of statement B is at the threshold (2026-10-21, owner) `[D]`, built on `[P]` pieces.** At the threshold
the bound needed is `#accidents ≤ 2^{b−λ}` against `|X| = 2^{NH(ρ)}`, a relative saving of about `NH` bits. At the threshold margin
`a ≈ c*N/(2(b − λ))` that is `≈ 2H(b − λ)/c*` bits per window condition, about 64 bits for `c* ≈ 4`. The three standard classes of argument
each stop short:
1. **Equidistribution through exponential sums** (Weil, sum-product, multilinear) uses the field, but **caps at `√|X|`**. Past `p^a = |X|`
   some window sum is at least `√(|X|/2)` (round note §219, Parseval), and the threshold is always past that point (`c* > 2H(ρ)`). Below the
   cap it works: end windows have exactly the random count (§218).
2. **Field-free rigidity** (removing points and counting completions, Bézout, Schwartz–Zippel, Stepanov-type subgroup bounds) **caps at
   `≈ log₂(N/a)` bits per condition**, `≈ 2^{0.13N}` in total. A completion fibre with `d ≤ a − 2` free points has at most `c(d, a)`
   solutions, so the saving is `d!·c(d, a)/(N − t)^d`. It cannot be field-free in any case: over small fields random lines have every
   challenge bad (pencil-free note §12.4′, `[P]`). So the bound must use `log|F|`, and this class cannot reach 64 bits per condition.
3. **Heights and norms** use the arithmetic. A nonzero minor `D(T) ∈ Z[ζ_N]` has `|N(D)| ≤ house^{N/2}`, which excludes accidents only when
   `(N/2)·log₂ house < b`, that is at the horizon (`N ≲ 2√b`). The gcd form (above) restates the threshold case as the tail of the norms of
   the minor ideals, a characteristic-0 statement. No method bounds that tail beyond the Markov average, which is the almost-every-prime
   theorem.

*Reading.* At the threshold, B for every prime and every line is **arithmetic transversality at the scale of the field size**: no line over
`F_p` meets more secant planes of the rational normal curve than the structured families allow, for this particular `p`. It is not an
equidistribution statement (class 1 caps out), it is not field-free (class 2 is impossible), and it is not a height statement above the
horizon (class 3 caps out). The analogies are "no conspiracy" statements: GRH against Bombieri–Vinogradov, and Artin's conjecture against
Heath-Brown. In every one of them the averaged form is a theorem and the pointwise form is open.

*What is provable now, parametrically:*
- (i) B outside an explicit exceptional set of primes of density `2^{−(b−λ)}` (the averaged theorem);
- (ii) B for end-supported pencils at every prime with a subgroup saving (§218);
- (iii) B at the horizon by the norm bound;
- (iv) the conditional threshold formula (apolar note §3¾) under AB_θ;
- (v) for structured lines, the reduction of B to the gcd-norm tail `W(P)`, a characteristic-0 count.

*What a proof of the pointwise form would need is a fourth kind of argument.* It must use `log p` without passing through individual
character sums, for example a Chebotarev or large-sieve statement over the family of lines, or an arithmetic Nullstellensatz whose
certificate size does not grow with the configuration space. This is the honest boundary of the programme as of today.

**The black-hole dictionary (2026-10-21, owner) `[D]`.** The dictionary uses standard horizon formulas. All numbers below are parametric
(`b` field bits, `λ` security bits).

| black hole | the problem | formula here |
|---|---|---|
| Bekenstein–Hawking `S = A/4ℓ_P²` (area law) | a coset family lives on the quotient `μ_{N/M}`: the horizon is the quotient, one Planck cell is one coset | `S_𝓕 = (N/M)·H(ρ′)` bits, an area law, not the volume law `N·H(δ)` |
| no-hair `(M, Q, J)` | stationary families carry three labels: the level `M`, the product character `Q = ΣT mod N` (a U(1) charge, `e_t(T) = ζ^{ΣT}`) and a reflection axis | sources (A), (B), (C); §213 is "ties or charges" at every weight |
| Hawking radiation, `T_H = 1/β` | accidents modulo `p` are thermal: Poisson with Porter–Thomas statistics | `n_th = e^{S_vol − βE}`, with `S_vol = ln C(N, t)`, energy `E = a − 1` (the conditions), `β = ln p` |
| event horizon (no escape) | an accident needs a minor of norm `≥ p`, but `|N(D)| ≤ 2^{N²/2}` | escape needs `N ≥ N_h = √(2b)`; inside it B is a theorem |
| generalised entropy `S_gen = A(∂I)/4G + S_matter` (islands) | a set is a coset bulk plus an erasure defect (§216) | `h = max_{M, ε} [H(ρ + ε)/M + H(ε)]`: the area term is the quotient, the matter term is the defect |
| Page curve, `S_rad = min(S_th, S_BH)` | `log #bad(a) = max(thermal, structured)` | the thermal branch `NH(δ) − b(a − 1)` crosses zero at the Page margin `a_P ≈ NH/b`, which is the barrier of §219 |
| replica trick, `Tr ρ^k`; replica wormholes | higher energies `E_k` (k-fold coincidences of the window map); wormholes are tuples inside one structured family | `fibre ≤ E_k^{1/k}`; as `k → ∞` it picks the dominant saddle |

**What the dictionary gives.**
1. *The general case as a saddle formula `[C]`.* Up to `O(log N)`,
   > `log₂ #bad(N, a, ρ, p) = max( N·H(δ) − b(a − 1), max_{Γ, ε} [N·h_Γ(a, ρ + ε) + N·H(ε)] )`,

   where `Γ` runs over the subgroups of the affine group (islands) and `ε` is the defect (matter). Conjectures A and B together say
   that there are **no non-saddle contributions**: semiclassical exactness.
2. *The threshold is late time.* The threshold margin is `a* = c*N/(2(b − λ))` and the Page margin is `a_P ≈ NH/b`. Their ratio is
   `a*/a_P = (c*/2H)·b/(b − λ)`, which is `3.96, 4.01, 4.08, 4.18` at `ρ = ½, ¼, ⅛, 1/16` when `λ = b/2`. There the thermal branch is
   `≈ 2^{−3NH}`. So B at the threshold is the statement that **after the Page point the radiation carries no thermal excess**. The gravity
   analogue holds by the island formula, with corrections of order `e^{−S}`.
3. *A near-"1/4" law `[M]`.* §189's `c*(ρ) = 3.96, 3.25, 2.22, 1.41` equals `4H(ρ)` to within `1 %, 0.2 %, 2 %, 4.5 %` (ratios `0.99, 1.002, 1.021,
   1.045`). So `δ* ≈ 1 − ρ − 2H(ρ)/(b − λ)`: capacity minus twice the rate entropy times the temperature `T = 1/(b − λ)`. This is an
   approximation, not a theorem. The maximiser is the even Klein family (`b_F = 5`), and the ratio drifts at low rate.
4. *The proof route the dictionary suggests.* In gravity the island formula was derived by the replica path integral, a sum over saddles
   with wormholes. The analogue is to compute the energies `E_k` as a sum over coincidence saddles: the diagonal, plus tuples inside one
   family. Then show that no other saddle contributes, and take `k → ∞`. This is the higher-energy route of §219, with a concrete
   organising principle: classify the saddles of `E_k`.

**Replica test of "no other saddles" (2026-10-21, owner) `[M]`.** Scripts: `notes/o026_scripts/replica_20261021/` (seeds in the files).

*Method.* For coordinate-line windows, the characteristic-0 coincidence classes of the window map are the saddles. Equality is exact in
`Z[ζ_16]`; at `N = 32` it is equality modulo two auxiliary primes near `2^{30}`. Modulo a toy prime the classes can only merge. The
prediction is random merging: for ordered off-class pairs `(X² − S₂)/P`, and for ordered distinct triples `(X³ − 3S₂X + 2S₃)/P²`, where
`P = p^{2a}` and `S_k = Σ (class size)^k`.

| case | characteristic-0 classes | pairs, observed / predicted | triples, observed / predicted |
|---|---|---|---|
| `N = 32`, `t = 14`, 2·10⁵ sampled sets, `p = 97 … 577`, margin 1, four lines | at most 3 nontrivial per line | `0.997–1.006`, on `1.2·10⁵ – 4.2·10⁶` pairs, `|z| ≤ 1.7` | `0.990–1.010`, on `5·10⁵ – 9·10⁷` triples (three lines, `p ≤ 353`) |
| `N = 32`, as above, margin 2 | none | Poisson-consistent on every line and prime (`pred 0.4–452`, `|z| ≤ 1.9`) | — |
| `N = 16`, `t = 6`, all 8008 sets, `p = 17` | all classes trivial (the window map is injective in characteristic 0) | **sub-random**: 80–272 against 768 (`z = −13` to `−17`) | — |

The `N = 16` repulsion is special to `μ₁₆ = F₁₇^×`, where the subgroup is the whole group. At `p = 97, 113, 193` that case expects fewer
than one merge.

*Reading `[D]`.* On the thermal branch the replica sum has only the disconnected saddles plus random merging, at `k = 2` and `k = 3`, to
within 1 % on counts up to `10⁸`. No connected coincidence saddle appears that characteristic 0 does not explain. Past the barrier the
expected counts are below 1 at these sizes, so the late-time regime cannot be sampled directly. These lines also have essentially no
characteristic-0 classes, so the wormhole (family) saddles are not exercised here. The next test would use pull-back lines, whose
coincidence classes are large.

**Replica test with family saddles: the naive null model fails, the hierarchy explains it (2026-10-21, owner) `[M]`/`[D]`.** Scripts:
`pullback32.py`, `diagnose.py` and `pairs577.py` in `notes/o026_scripts/replica_20261021/`.

*Sample and window.* `N = 32`, `t = 14`. The sample is all 11 440 antipodal unions plus 2·10⁵ sets of six pairs and two singles. The
window is that of the pull-back line with rows `(e₇, e₈ | e₅, e₆)`.

*Against the naive model (random merging of the characteristic-0 classes).* Off-class pairs exceed it:
- margin 1: 1.002 at `p = 97`, rising to 3.0 at `p = 577`;
- margin 2: 32 at `p = 97`, rising to `≈ 3.6·10³` at `p = 577`.

*Diagnosis.*
- **No collision is at the zero value**, so none of them is an accident of the line.
- **Inside the antipodal family** the image `(e₄(U), e₃(U))` is two-dimensional. Collisions are at or below the uniform two-dimensional rate
  `11440²/p²` (ratio 0.80, 0.69, 0.49 at `p = 97, 353, 577`): repulsion, as at `N = 16`.
- **Pairs sharing a bulk never collide**, since `(e₁(S), e₂(S))` determines the two singles.
- **Pairs of two-singles sets collide across bulks only with large overlaps.** At `p = 577` the shared points number 8–11 of 14 for 407
  of the 522 colliding class pairs, and 85 of the 522 are related by an affine map.
- **The mechanism is the erasure identity.** For `T = I ⊔ A` and `T′ = I ⊔ B`,
  `W(T) − W(T′) = W_I(A) − W_I(B)`, which is linear in `e(A) − e(B)` with a `4 × d` matrix of the core's modified pencil. For `d ≤ 4`,
  collisions require a rank drop of that matrix modulo `p`, and then whole clusters of completions collide.

*Reading `[D]`.* The replica saddles are hierarchical: families (cosets, with their own image dimension) and containment cores (sets
sharing a core inherit its modified window). The naive class-merging model is right only for samples with small overlaps, which is why
the uniform test passed. A proper null model is a hierarchical sum over cores: for each overlap `d`, the rate is set by the rank of the
core's modified window. "No other saddles" is not contradicted. Its quantitative form now needs that hierarchical prediction, which is
the Forney/erasure tower of §215–§216 read on pairs.

*Correction and mechanism (same day, `inspect577.py`) `[P]`+`[M]`.*
- **Correction.** "Large overlap" alone does not produce an excess. If the values are random, every overlap class collides at
  `≈ p^{−4}`, since a rank drop of `H_I` costs what it gains.
- **What the colliding pairs show.** At `p = 577`, every colliding pair with `d ≤ 6` has an antipodally closed core `I` and
  `rank_p H_I = 2`; the differences `δ = e(A) − e(B)` have forced zero coordinates.
- **Fold-doubling lemma `[P]`.** For an antipodally closed core, `e_odd(I) = 0`. So odd window rows meet only odd columns and even rows
  only even ones, and
  > `H_I = K ⊕ K`, with `K = (e_{3−j+…}(U_I))` the quotient's `2 × ⌈d/2⌉` Hankel window on the squared pairs `U_I` at level `N/2`.

  Hence `rank H_I = 2·rank K`: ranks drop in steps of two.
- **The mechanism.** A single level-`N/2` accident, `det K = e₃e₁ − e₂²(U_I) ≡ 0 (mod 𝔭)` (probability `≈ 1/p`), removes two
  conditions at level `N` at once. The forced zeros of `δ` remove more.
- **Reading.** The excess is lower-level accidents amplified by the fold: "attacks travel up" at the level of pairs. It is the pair-rich
  stratum, which the erasure descent already sends to level `N/2`. So it is accounted for by AB_θ one level down, not a new saddle.
- **What a quantitative null model must include.** Ranks of the cores' quotient windows, in pairs, together with the zero pattern of the
  structured differences.

**Defects lend conditions in pairs: the singles dependence on pull-back lines (2026-10-21, owner; joint target with proxigap-fb's Key
Lemma) `[P]`/`[D]`/`[M]`.** Scripts: `notes/o026_scripts/gcd_by_s_20261021/`.

*Setting.* A level-2 pull-back line with row offset 2 (`u = δ_{p₁}`, `w = δ_{p₁+2}`), margin `a`, and `T = S ⊔ pairs(Ū)` with `s = |S|`
singles. Write:
- `X̃(w) = Π_{u∈Ū}(1 − uw)` and `E_S(z) = A(z²) + zB(z²)`, so `deg A = ⌊s/2⌋` and `deg B = ⌈s/2⌉ − 1`.

*Lemma `[P]`.* Badness says that `E_T(z)·(1 − γz²) = (A(z²) + zB(z²))·G(z²)`, with `G(w) = X̃(w)(1 − γw)`, has a gap of length `a`. The even
part requires a gap of `A·G`, the odd part a gap of `B·G`. So **if `G` has a gap of length `L(s) = ⌊(a + s)/2⌋` at the aligned place, then `T` is
bad.** This says the quotient's locator coefficients are `γ`-geometric on `L + 1` consecutive terms, and it does not involve `S` at all.

*The effective number of conditions `[D]`.* It is
> `c(s) = min(a − 1, ⌊(a + s)/2⌋ − 1)`.

It is checked by hand in five cases: `(a, s) = (3, 1), (3, 3), (4, 0), (4, 2), (4, 4)`, giving `1, 2, 1, 2, 3`. Equivalence (bad ⟹ `G`-gap) is the
generic-rank statement for the filters `A, B`. So a pair-rich set with fewer than about `a − 2` singles **loses `≈ (a − s)/2` conditions**, and its
badness depends on the quotient alone. Each pair of singles adds one condition.

*Data `[M]`.* At `(N, t, a) = (32, 13, 3)`, 2000 sets per `s`, the number of sets whose minors share a degree-one prime `≥ 2⁶` (random
margin-3 tail: 7.5):

| line | `s = 1` | `s = 3` | `s = 5, 7, 13` |
|---|---|---|---|
| pull-back `(5, 7)` | **505**: one condition, `I(T)` principal up to units; largest prime 45 697 | 0 | 5–8 |
| pull-back `(6, 8)` | **23**: one condition; the minor `x̃₃² − x̃₂x̃₄` is real up to a unit by the mirror law, hence of smaller norm | 0 | 3–5 |
| generic `(6, 9)` | 0 | 2–3 for `s = 3, 5, 7` | — |

The generic line shows no dependence on `s`. At margin 4 (`t = 12`) every count is 0, consistent with the predictions (≤ 2 expected,
arriving in orbit-sized chunks).

*Reading for B and for the Key Lemma.* On pull-back lines the per-condition saving of pair-rich sets is set by `c(s)`, not by `a − 1`. These are
the structured families' reduced savings (`θ = 1/c`), now with an explicit dependence on the defect size. In descent terms, the two
polyphase blocks `A·Q` and `B·Q` share their conditions when the filters are short. For the character-`p` side of the Key Lemma, the
pair-rich stratum of a pull-back line is the quotient at effective margin `⌊(a + s)/2⌋`. On generic lines the defect costs nothing.

**The mode lemma modulo p (2026-10-21, owner; reply to proxigap-fb's char-0 mode lemma) `[P]`/`[D]`.**
- *The char-0 statement.* proxigap-fb's char-0 mode lemma says that over all bulks, the phase `φ = u/ū` of the middle coefficient is most
  often torsion ("real phase"), up to `N^{O(1)}`.
- *Reduction `[P]`.* At a degree-one `𝔭`, complex conjugation is `σ_{−1}`, which moves `𝔭` to `𝔭̄`. So `ū ≡ u(Ū^{−1}) (mod 𝔭)`, and `φ` reduces to
  `e_j(Ū)·e_q(Ū)/e_{q−j}(Ū)`, a ratio of two elementary symmetric functions. The norm-one torus is split at `𝔭`, and the torsion phases reduce into
  `μ_N ⊂ F_p^×`. So the analogue of "real phase" is `φ mod 𝔭 ∈ μ_N`.
- *What is added modulo p.* The mod-`p` mode lemma is the char-0 one plus accidents, and an accident is the vanishing modulo `𝔭` of one algebraic
  integer. The condition is single, so the gcd form is degenerate and only the norm bound acts.
- *Level 16 `[P]`.* The house is at most `C(8, 4) = 70`, so the norm is at most `(2·70²)⁸ ≈ 2^{106}`. There are no accidents at any prime above
  `2^{106}`, so the joint induction is unconditional there.
- *Level 32 and above.* The norm reaches `≈ 2^{448}`, so this is B for a single condition past the barrier, a statement of the no-go-triangle kind.
- *For the joint count.* Coincidences modulo `𝔭` number at most `#defects × (real-phase class) + #defects·#bulks·N/p`.

**Tunneling in the A_r hierarchy modulo p, and its certificate (2026-10-21, owner; reply to proxigap-fb's §222(g)) `[P]`/`[D]`.**
- *The hierarchy.* proxigap-fb's induction class `A_r` is the set of torsion completions of `r` fixed non-torsion points, and the descent maps
  `A_r(N)` to `A_{r′}(N/2)`.
- *Tunneling `[P]`.* Modulo `𝔭`, a defect root that is non-torsion in characteristic 0 becomes torsion exactly when
  > `𝔭 | ρ_S := Res_w(P_S(w), w^{N/2} − 1) ∈ Z[ζ_N]`,

  where `P_S` is the even or odd part of `E_S` whose roots are `W_S`, and `ρ_S ≠ 0`. At such a prime the configuration passes from `A_r` to `A_{r−1}`.
  Use the resultant, not "`w mod 𝔭`": for odd `s` the leading coefficient `e_{s−1}(S)` need not be a unit.
- *The modulo-p count `[D]`.* It is `Σ_k C(r, k)(N/p)^k·|A_{r−k}|`, plus accidents. Only `A_0` (the all-torsion lift class, of the size of the zero set one
  level down) is large, and full tunneling of `r` roots costs `(N/p)^r`.
- *The dangerous case.* For `r = 1`, the small defects (`s ≤ 3`, about `N³` of them): one tunneling event unlocks a whole lift class modulo `𝔭`.
  - The expected number of such events is `≈ N⁴/p`.
  - Pointwise the condition is `p ∤ Δ_N := Π_{levels} Π_{small S} N(ρ_S)`.
  - Since `log|Δ_N| = O(N⁵ log house)`, at most `O(N⁵/b)` primes of `b` bits are exceptional, and each can be checked.
- *The mod-p form of the joint induction.* Char-0 `A_r`, plus the no-tunneling certificate `p ∤ Δ_N`, plus random terms. The structured
  accidents now sit in one explicit integer per level, in the same shape as the elimination certificate.
- *Closed form and size `[P]`/`[D]`.*
  - *Closed form.* For three singles (the `r = 1` case), `A(w) = 1 + e₂(S)w` and `B(w) = e₁(S) + e₃(S)w`. So `ρ_S = 1 − (−e₂(S))^{N/2}` or
    `±(e₁^{N/2} − (−e₃)^{N/2})`. Tunneling at `𝔭` means `−e₂(S) mod 𝔭 ∈ μ_{N/2}`.
  - *Size.* These are Lucas-type numbers `α^{N/2} − 1` with `α` non-torsion. By primitive-divisor theorems (Zsigmondy, Schinzel) they have
    prime factors of order exactly `N/2`, with `N𝔭 ≡ 1 (mod N/2)`, as large as `|N(α^{N/2} − 1)| ≈ 3^{N²/4}`. So `Δ_N` has large prime factors.
    The certificate is "finitely many explicit exceptional primes", not "all primes above a small bound". proxigap-fb's observation that the
    roots which actually host zeros have anti-real divisors on small primes refines the characteristic-0 count, not `Δ_N`: every tunneled
    root unlocks the lift class over it.
  - *Cost of the check.* For a given `p` the condition is rotation-invariant (`S → κS` multiplies `e₂` by `κ²`), so testing
    `(−e₂(S))^{N/2} ≡ 1 (mod 𝔭)` for `S` modulo rotation takes `O(N² log N)` operations at one `𝔭`. Defects with `r ≥ 2` cost `(N/p)^r`
    and are negligible.

**Induction "modulo all numbers": the phase divisor as a random walk, tested from N = 32 to 64 (2026-10-21, owner; after round note §224)
`[P]`/`[M]`/`[D]`.**
- *The object `[P]`.* The phase `φ = u/ū` lies in the norm-one torus. Its only units are roots of unity (Kronecker), so `φ` modulo roots of
  unity is its anti-real divisor, an element of the free abelian group on the split prime pairs that conjugation swaps. This is the
  "all moduli at once" datum. A characteristic-0 zero of the dominant shape is coordinate-wise equality of these divisors plus one root of
  unity (§224).
- *Why one modulus suffices.* A nonzero element has bounded norm, so being 0 is decided modulo one explicit `M_N`. The Chinese remainder
  theorem over the primes of `M_N` is the induction over moduli.
- *The step along the tower.* proxigap-fb's fold law for phases, `φ_N = x²·φ_{N/2}` for a bulk with one defect point, makes the divisor an
  additive random walk up the tower. The sporadic count is then a collision count, which is a local-limit question.
- *For B.* None of this transfers. A mod-`p` accident is equality in `F_p^×`, the split torus, with the divisors different.
- *Data `[M]`.* Script and log: `notes/o026_scripts/spread_20261021/`. Shape: pairs plus four singles, window `e_{t/2}`. Bulk signatures at
  `N = 64` are on primes `< 4096` only, since the norms reach `≈ 2^{172}`.

  | | `N = 32` | `N = 64` |
  |---|---|---|
  | single-sets with a nonzero signature | 25 984 / 29 120 | 95 062 / 100 000 (sample) |
  | single-set classes, primes involved | 428, 28 | 6 172, 167 |
  | bulks with a nonzero small-prime signature | 2 496 / 4 368 | 10 104 / 20 000 (sample) |
  | bulk classes, primes involved | 46, 7 | 3 640, 56 |
  | zero fraction of all (bulk, single-set) pairs | `4.2·10^{−5}` | `1.1·10^{−7}` |

- *The prediction at `N = 64`.* The sampled small-prime coincidences number 27 043; 216 of them are exact zeros. Scaled to all bulks and
  single-sets this gives **`≈ 2.2·10⁷ ≈ 2^{24.4}` zeros with non-torsion phase**, against lane G's independent `≈ 2^{24.5}` (§212(e)). The zero rate
  among small-prime matches is 0.8 %, not `1/32`. About a quarter of the small-prime matches are full matches; the rest fail on
  large-prime anti-real parts of the bulk.
- *Reading `[D]`.* From 32 to 64 the walk spreads (classes grow by `≈ 14×` and `≈ 80×`), and the per-pair zero fraction falls by `≈ 400`. The
  small-prime coincidence count predicts the sporadic count one level up. What remains to prove: the fold law (proxigap-fb), and a spreading
  estimate for the defects' divisors that turns the collision count into an exponent.

**Wave functions and resonance formulas for the sporadic layer (2026-10-21, owner) `[D]`/`[M]`.** Data:
`notes/o026_scripts/spread_20261021/participation.log`.
- *Wave function.* `Ψ_T(θ) = Π_{x∈T}(1 + x·e^{iθ})` is a product of single-point factors, and its Fourier modes are the `e_m(T)`. A bad set is a
  wave with a gap in its momentum spectrum.
- *Fabry–Perot resonance.* For `T = bulk ⊔ singles`, `Ψ_T = Ψ_bulk·Ψ_singles`, with the bulk at doubled frequency (`1 − x²z²`). The zero condition
  `e₃(U)/e₂(U) = e₃(S)/e₁(S)` is impedance matching of two lossless reflection coefficients (unimodular by the mirror law), i.e. a Fabry–Perot
  resonance `φ_bulk ≡ φ_singles (mod 2π)`, imposed at every Galois embedding. Kronecker turns this into equality of anti-real divisors plus one
  root of unity.
- *Fermi's golden rule.* The anti-real divisor is a conserved charge. Then
  > `#sporadic ≈ #bulks · #singles · ⟨P_U|P_S⟩ · P_excl · 1/|μ|`,

  with `P_U` and `P_S` the charge distributions (the wave functions), `P_excl` a Pauli-type exclusion (the singles avoid the pairs) and `1/|μ|`
  the phase-locking matrix element. At `N = 32` this predicts `≈ 2 690` against 2 176 observed; with the exact count of disjoint matching pairs,
  2 408.
- *Delocalization.* The charge distributions spread out going up the tower:

  | non-torsion charge distribution | `N = 32` | `N = 64` |
  |---|---|---|
  | bulk participation ratio | 21 | 385 |
  | single-set participation ratio (small-prime part at 64, a lower bound) | 273 | 688 |
  | overlap `⟨P_U|P_S⟩` | `1.9·10^{−3}` | `1.3·10^{−4}` |

  By Cauchy–Schwarz the overlap is at most `(IPR_U·IPR_S)^{1/2}`, with no positivity needed. An exponent bound for the sporadic layer is
  therefore a delocalization estimate: the inverse participation ratios must decay exponentially in `N`. They are the self-collision counts
  of each population.
- *Breit–Wigner for B.* In characteristic 0 the charge is conserved: resonances have infinite Q, and only exact coincidences (sporadics)
  occur. Modulo `p` the phase lives in `F_p^×`, the charge is broken to a cyclic group of order `p − 1`, and resonances get width `≈ 1/p`. The
  off-shell transitions at that rate are the accidents, B's random term.

**Kinematics and resonance of primes and prime ideals (2026-10-21, owner) `[P]` (classical facts)/`[M]`/`[D]`.**
- *Kinematics `[P]`.* In the tower `Q(ζ_{2^k})`, the Frobenius of an odd prime `ℓ` is `ℓ ∈ Z₂^×`. The primes above `ℓ` at level `N` are the cosets of
  `⟨ℓ⟩` in `(Z/N)^×`. Galois rotates them and complex conjugation reflects them, so they form a discrete circle.
  - Going up one level, each coset splits in two until the splitting horizon `N_ℓ = 2^{v₂(ℓ−1)}`, and then stops: a binary tree that stops
    branching at depth `v₂(ℓ − 1)`.
  - The anti-real charge is the odd part of a divisor under the reflection, i.e. its odd characters. Its number of directions at `ℓ` is
    `min(φ(N), 2^{v₂(ℓ−1)−1})/2` for `ℓ ≡ 1 (mod 4)`, which saturates at the horizon. For `ℓ ≡ 3 (mod 4)` it is fixed and small, and primes with
    `−1 ∈ ⟨ℓ⟩` carry no charge.
- *Data `[M]`.*
  - At `N = 32` the sporadic charges sit on 17 (frozen since level 16) and 7, and the bulk classes on 17, 97, 113, 3, 7, 673, 23.
  - At `N = 64` the single-sets' charges sit on 193, 257, 449, 577, 641, 769, 1153 and 7937, all with `v₂(ℓ − 1) ≥ 6`, i.e. all split completely
    at level 64.
  - So the charges ride the splitting frontier.
  - The delocalization from 32 to 64 (participation ratios 21 → 385) is the opening of new directions at frontier primes, while the primes
    below their horizon (17, 97, 353, 673) freeze.
- *Resonance of primes `[P]`/`[D]`.*
  - Gauss and Jacobi sums are the canonical unimodular-up-to-`√ℓ` elements with a prescribed anti-real divisor at `ℓ` (Stickelberger): the
    standing waves on the circle of primes above `ℓ`.
  - For `N ≤ 32` the class number is 1, so every anti-real divisor is realized. A sporadic phase at `ℓ` is then, up to a root of unity, a
    product of Jacobi-sum phases at `ℓ`.
  - From `N = 64` on the class number is 17, and the realizable charges form a sublattice cut out by the minus class group, which the
    Stickelberger ideal annihilates. Some charges are forbidden.
- *Test of the Jacobi-sum reading `[T]` (`notes/o026_scripts/jacobi_20261021/jac17.py`): negative.*
  - Every Jacobi sum `J(χ^a, χ^b)` (with `χ` of order 16 on `F₁₇^×`) is charged on all four conjugate pairs above 17: its anti-real vector is
    `±1` in every coordinate. The sums with `a + b ≢ 0` realize all 16 sign patterns.
  - The level-16 bulks `e₂(U)` carry the **minimal** charges instead: `±(𝔩 − 𝔩̄)` on one conjugate pair (8 classes × 176), on two pairs (4 classes
    × 16), and never on three or four.
  - So the sporadic phases at 17 are elementary excitations `ζ^k(π/π̄)^{±1}`, with `π` a prime element of norm 17. Their counts fall
    geometrically with the number of charged pairs (176 → 16 → 0), like a Boltzmann factor per excitation. This agrees with proxigap-fb's
    height-decay table; the resonance modes are single primes, not Stickelberger standing waves.
- *The ideal-gas test `[M]` (data: `notes/o026_scripts/spread_20261021/` and `smallprimes/sigs.pkl` of the §224 run): negative; the
  charges form a height-budgeted gas.*
  - At `N = 32`, every charged bulk (2 496) and every charged single-set (25 984) is charged at **exactly one rational prime**. Independence
    across primes would give 376 and 6 499 multi-prime elements.
  - The exclusion is a height effect. Among random sums of `k` roots of unity, the number of charged rational primes grows with `k` and with
    `N`:

    | elements | 1 prime | 2 | 3 | 4–5 |
    |---|---|---|---|---|
    | `N = 32`, `k = 4` | all | 0 | 0 | 0 |
    | `N = 32`, `k = 8` | 71 % | 28 % | 0 | 0 |
    | `N = 64`, single-sets (sample of `10⁵`) | 58 % | 37 % | 0.4 % | 0 |
    | `N = 64`, bulks (small-prime part) | 70 % | 26 % | 4.5 % | 0.3 % |
    | `N = 64`, `k = 12` | 26 % | 47 % | 22 % | 4.5 % |

  - Three or more charges are far rarer than in a Poisson model. The coefficient's height caps the number of excitations.
  - Class size falls only weakly with the norm `q` of the charged prime, `∝ q^{−β}` with `β ≈ 0.3–0.5` at `N = 32`.
  - *Reading `[D]`.* Collisions need the whole excitation pattern to match. They are dominated by the single-excitation sector, which
    shrinks as `N` grows: 100 % at 32, 58–70 % at 64. Together with the opening of directions at frontier primes, this is the mechanism of
    delocalization. An exponent bound would follow from a law for how fast the single-excitation sector shrinks with the height budget.
- *For B.* The field prime `p` with `μ_N ⊂ F_p` is a frontier prime with horizon `≥ N`. Reduction modulo `𝔭` reads the phase at one point of
  the circle of primes above `p`, a single detector out of `N/2`. An accident is that detector firing without charge conservation.

**proxigap-fb's closing findings, unbanked (2026-10-21; `[M]` as reported by that session, not re-verified here).** The collaboration
closed after §225 (`o026wi`, bdca94bd); the next free item is §226 / letter `wj`.
1. *Energy mode lemma.* `E⁻/N₀²` falls from 0.087 (level 16, exact) to 0.032 (level 32, 200 000 samples). The largest non-real class
   relative to the real class falls from 0.096 to 0.024. At bulk level 64, 20 000 samples gave 19 999 distinct non-real classes and one real
   one.
2. *Collisions are cross-defect.* Of the colliding ordered pairs in the level-32 sample, 99.97 % have different defects (166 same, 494 768
   different). So the energy is not inherited diagonally down the descent, a naive `Σ_S E(W_S)` recursion is the wrong decomposition, and an
   energy induction must control cross-defect coincidences.
3. *Fixed non-torsion point (fold-law case `s = 3`, `x = e₂(S)`, bulks 5-sets of `μ₁₆`).* The largest fibres are exactly `114 = 1 824/16`:
   the real class split by its completion point `ζ′`, since `e₃ + x·e₂ = e₂(x − ζ′)`. So fibres are bounded by the real class at the
   configuration's own level, and symmetric `S` puts everything in the real class.
4. *Not the mechanism.* The top level-32 classes are not "even-middle zero plus a point": `U ∖ a` has `e₆ = 0` for only 1–4 of about 90
   members per class.
5. *Open, as both sessions see it.* The mode lemma (or its energy form) at small signature norms; the shapes `s ≥ 6`; and Conjecture B.

**Intuition and the proof route I would bet on (2026-10-21, owner) `[D]`/`[C]`.**

*Why B should hold.*
1. *A prime sees one embedding.* Reduction modulo `𝔭` is evaluation at one `ω ∈ F_p` of order `N`. A family of zeros forced for every such
   `ω` by a polynomial identity already lies in `Z₀`. A family special to one prime needs `𝔭` to divide many nonzero `D(T)` with no
   identity behind it: a divisibility coincidence.
2. *Coincidences are rare by size.* Each nonzero `D(T)` has bounded height, hence few prime factors of norm `2^b`. Counting pairs
   `(T, 𝔭)` proves B outside a fraction `2^{−(b−λ)}` of the admissible primes (§3¾ of the apolar note, "the random field"). B upgrades
   "almost every prime" to "every prime". Known results with the same shape:
   - Bombieri–Vinogradov, against what GRH predicts;
   - Heath-Brown's theorem that Artin's conjecture fails for at most two primes.
3. *Correlations need shared factors.* If `𝔭` divides `D(T)` and `D(T′)` it divides their gcd. In characteristic zero the gcds are
   structured (G1–G4, with G4′ measured at chance), so a large unramified prime has no channel through which to correlate many `T`.
4. *Analogue: the local REM conjecture (Bauke–Mertens).* In an exponentially large configuration space, the energies seen in a window of
   width `1/p` are locally Poisson.
   - It is proved for number partitioning (Borgs–Chayes–Mertens–Nair) and for `p`-spin models (Bovier–Kurkova), with random disorder.
   - B is the same statement for a deterministic arithmetic disorder, the powers of `ω`.
   - The measured Poisson and Porter–Thomas statistics (K(p) = 1 ± 2e−5) are what the analogy predicts.

*Why it is hard.* `μ_N` has index far above `√p` in `F_p^×`.
- Weil–Deligne counts `F_p`-points of a variety, not points with coordinates in a small subgroup, so it gives nothing here.
- Sum-product methods (Bourgain–Glibichuk–Konyagin, Bourgain's multilinear exponential sums) save only `p^{−ε}`.
- AB_θ needs a constant saving per window condition, `θ ≥ θ*(δ) = H(δ)/((1−ρ−δ)b)`.

The whole gap is `ε` against a constant.

*The route.* The number of variables `t` grows with `N`, and the `a − 1` conditions sit on a `t`-fold product structure. Multilinear sums
gain more as the number of variables grows. A bound whose saving is linear in the number of window conditions is exactly AB_θ, so the
target is a multilinear exponential-sum estimate over subsets of a small subgroup with that saving. The fold tower already isolates the
input: randomness of the genuine `p`-conditions on the generic stratum. That stratum is where no symmetry acts, and where §213's
tie-or-charge structure is absent. `[X]` *(2026-10-21, round note §219)* As worded this route fails. By Parseval, once `p^a > |X|` (always true at the threshold) some window character sum is at least `√(|X|/2)`, so no estimate for individual sums saves more than `√|X|`. At the threshold B is a coprimality statement (no accidents). The saving must come from higher energies `E_k` or from arithmetic rigidity (heights, elimination, the gcd structure); multilinear estimates work only below the barrier (§218).

*One line.* A large prime cannot resonate with `μ_N`: the only resonances are symmetries of the circle, and those exist in
characteristic zero already. A counterexample would be one prime dividing an exponentially large family of values that share no
algebraic identity. The height bound limits how many primes can do this, and B says none does.

## 3. What A without B gives, and what B is worth

Attack side (no conjecture): `δ* ≤ 1 − ρ − 2/N*(b, λ)`, `N* = 2^{⌈log₂(2(b−λ)/log₂3)⌉}` for `ρ ∈ [⅓, ⅔]` — proved via the height lemma
and the lattice certificate at the named prime. A alone pins the characteristic-zero threshold `δ*₀ ≈ 1 − ρ − c/b`, `c ∈ [3.17, 3.96]`
(conditional), but raises no lower bound: every safety statement at a named prime *is* B, because an arbitrary line over `F_p` lifts to
height `≈ p` and the height lemma controls only averages over primes. B is the whole safety half above Johnson/first-order.

## 4. Next actions (owner f8 → next session)

1. Bank §178 (Markov transfer for ratio families, harness `o026um`) when lane B delivers; compare B's closed-form sharing `s(N)` with the
   ended peer session's exact distinct count at `(64, 32, 3)` (`…/f1c64680-…/scratchpad/lanes/X/`).
2. Read lane M's `DRAFT_collision_check.md`; any prime with `K(p)` or dispersion `> 3σ` is the first lead on a mechanism — then look for
   its short-vector/aliasing cause, not for more primes.
3. Prove (M2) by initial forms; then the frozen-factor lemma; A_pos follows, the strong clause reduces to A_spor′.
4. B: attempt the aliasing lemma on the linear statistic first (a theorem there is cheap and new), then on `D`.

## 5. Terminology used

secant flat, syndrome quotient, Schur polynomial / Plücker coordinates, torsion coset, initial form / Newton polytope, height
(house), degree-one prime, Markov bound, min-entropy / condenser, Lang–Weil, sum-product.

## 6. The prize instance (only numbers)

`ρ = ½`, `n = 2^{20}`, `b = 254.857`, `λ = 128`, `N* = 256`: `δ* < 0.4922` `[P]`; `(256, 3)` attacked at all but `2^{−81}` of admissible
primes given the characteristic-zero count `[P | count]`, `[D]` at `r`; expected accidents at `r` on the margin-2 cell `1/8`;
no crystal prime at 255 bits. Safety: `0.2929` (Johnson) `[P]`, `≈ 0.31` (first order, large characteristic) `[D]`. **The prize is not proved.**
