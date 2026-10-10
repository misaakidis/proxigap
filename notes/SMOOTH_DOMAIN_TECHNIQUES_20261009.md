# The smooth-domain toolkit: the techniques, their intuition, and what each gives the certificate

*2026-10-09. A companion to `RADIX2_DFT_FRAMEWORK_20261009.md` (sections 1–20 of that note are cited as §F1–§F20). Written in words:
each technique is stated with the intuition that makes it work, then applied to the problem on the smooth domain, where every
object is classical. No computation was run for this note. Tags: `[P]` a classical theorem or an identity; `[D]` a reading; `[C]` a
conjecture. The nodes are the roots of `T_N`, `x = \cos θ`, the fold is `C = T_2(x) = 2x^2 − 1`, the holes are `±1/\sqrt2`, the code is
degree `≤ H − 2` with `H = N/2`, and `E` is the error set of a close codeword (`|E| = H − 1`), `K` its agreement set (`|K| = H + 1`).
**The prize is not proved.***

---

## 0. The division of labour `[D]`

Two facts already banked fix what the smooth domain can and cannot do (§F17). The certificate vanishes along a wall on the smooth
torus, and the Galois lane's census found admissible shapes whose one-variable certificate has roots on the horizon circle that are not
roots of unity. So no smooth argument can exclude a zero by itself. What the smooth domain can do is everything that is a *magnitude*
or an *inequality*, uniformly in the number of points: equilibrium, quadrature, discrepancy, the locality of potentials, the conditioning
of Vandermonde systems. What torsion adds is one fact, Lam–Leung: an exact equality between integer combinations of `2`-power roots of
unity is an antipodal balance. The programme of this note is to let the smooth domain carry the magnitudes and let torsion carry the
phases, and to state exactly the rigidity statement at which they must meet.

## 1. The dictionary: circle, interval, equilibrium `[P]`

- **Joukowski.** `x = \cos θ = (z + 1/z)/2` folds the unit circle onto the interval. Fourier analysis on the circle is Chebyshev analysis on
  the interval: `T_k(\cos θ) = \cos kθ`, the DFT at the `2N` corners is the discrete Chebyshev transform at the `N` nodes, and the Klein pair
  `\{z, 1/z, −z, −1/z\}` is the pair `\{x, −x\}`.
- **The nodes are Fekete points.** The roots of `T_N` minimise the logarithmic energy of `N` charges on the interval, and their counting
  measure converges to the equilibrium measure `dx/(π\sqrt{1 − x^2})`, which is the uniform measure on the circle pulled back. Every
  statement about a subset of the nodes is a statement about a deviation from equilibrium.
- **The fold is the Chebyshev map.** `T_2(x) = 2x^2 − 1` is angle doubling; `T_{2^s}` is the `s`-fold; the critical point is `0`, its image is
  `−1`, and the holes `±1/\sqrt2` are the first preimages of the critical point. The hole polygon of level `s` is the `s`-th preimage of the
  critical point (§F12, the parametric construction). The semigroup `T_2∘T_{2^s} = T_{2^{s+1}}` is the tower.

## 2. Gauss–Chebyshev quadrature: the full set is a perfect sampler `[P]`

**Intuition.** The `N` Chebyshev nodes integrate every polynomial of degree below `2N` exactly against the equilibrium weight: the
discrete node measure and the continuous equilibrium measure agree on all low moments. A sampler that is exact to twice its size.

**Application.** (i) The full node set has vanishing moments of every order `1 ≤ k < 2N` in the Chebyshev basis: this is the smooth form of
"the full polygon is invisible", the merge law's reason. (ii) For a subset `E` and its complement `K`, the moments of `E` are minus the
moments of `K` for all these orders: complementarity, which is why the descent through the full orbits works and why the certificate can
be written on `E` or on `K` indifferently. (iii) The code has dimension `H − 1` and the agreement set `H + 1` nodes: the two extra agreements
are the first two moments beyond what the code can absorb, and the certificate is the condition that the pencil parameter `γ` absorbs one
of them and the other vanishes. In equilibrium language, a close codeword exists iff the error charge has a specific relation between
its first moments beyond exactness and its potential at the holes (§4).

## 3. Aliasing: undersampling folds the high modes `[P]`

**Intuition (Shannon).** Sampling below twice the bandwidth folds frequency `N + j` onto `N − j` with a sign. Here `T_{N+j} ≡ −T_{N−j}` on the
nodes. A polynomial of degree `N + 3` seen at the `N` nodes is its reduction modulo `T_N`, and only its top four coefficients fold.

**Application (§F10).** Interpolating the sheet-weighted data on `K` is the same as interpolating `\sqrt2\,T_HT_4W_E` on all nodes and
dividing by the error locator `W_E`; the latter has degree `N + 3`; so the certificate is the aliasing of exactly four Chebyshev coefficients
of the locator, `w_{H−4}, …, w_{H−1}`, read at the holes, where `T_2 = 0` silences one of them. **The level enters the problem in no other
place.** Shannon's picture says why there is a finite-horizon effect at all; it says nothing about why the folded sum is nonzero, because
for an arbitrary signal it would vanish for some sample set. The structure that forbids this is arithmetic (§0).

## 4. Potential theory: the locator is a potential, the Pell vector is its value at the holes `[P]` / `[D]`

**Intuition.** `\log|W_E(x)| = Σ_{y∈E}\log|x − y|` is the logarithmic potential of unit charges at the error nodes. It is a smooth function off
`E`, harmonic there, dominated near a point by the charges near that point, and it depends on the far charges only through a smooth kernel.

**Application.** `W_E(±1/\sqrt2) = b ± \sqrt2\,a` is the Pell vector (§F10, §F18): the Pell vector is the potential of the error charge at the two
holes, with a phase. The Pell ratio `P_+/P_−` is the exponential of the potential *difference* between the holes. In the fold picture (§F18)
the hole values are the even and odd parts of the locator at the critical fibre. So the certificate condition
> `w_{H−4}\,(P_+ − P_−) = \sqrt2\,(w_{H−3} − w_{H−1})\,(P_+ + P_−)`

reads: **the asymmetry of the error charge between the two holes, measured locally by its potential there, equals its asymmetry measured
globally by its first few moments** (the aliased coefficients are Newton functions of the first four power sums of the error nodes). A
mirror-symmetric error set has both asymmetries zero: the even codewords. The theorem is that for an error set with no Klein coincidence
the two asymmetries are never in this ratio unless both vanish.

## 5. Discrepancy: a half-density set has a large low moment `[P]`

**Intuition (Erdős–Turán).** The discrepancy of a point set from the equilibrium measure is bounded by a weighted sum of its first `K`
Fourier coefficients, for any `K`: a set cannot be badly distributed and have all its low moments small. Conversely a set of density one half
has discrepancy of order one, so for every fixed `K` some moment of order `≤ K` is large, with a constant independent of `N`.

**Application.** The error set is about half the nodes. Taking `K` the size of the window, the Erdős–Turán inequality gives: one of the
first few moments of `E` is of order `N/K`, uniformly in `N`. This is the smooth statement that **the aliased coefficients cannot all be
small**, and it is uniform in the number of points because it is about density. It is the archimedean shadow of the parity law: the
cheapest committee is the most spread set, and spreading is low-moment mass.

## 6. Prony, Hankel, Kronecker: minors are Schur functions `[P]`

**Intuition.** Samples of `Σ_jc_jx_j^k` fill a Hankel matrix whose rank is the number of distinct sources; Kronecker's theorem says the Hankel
minors of a rational function vanish only in blocks fixed by its degree; a table of minors is *normal* when none vanishes. For sources at
the points of a configuration the Hankel minors of the complete symmetric functions are Schur functions (Jacobi–Trudi), and the Pfaffian
minors of the odd-harmonic series `∏(1 + xz)/(1 − xz)` are Schur `P`-functions (Schur's Pfaffian formula, §F12, §F15).

**Application.** The certificate is a low-order Pfaffian minor of the Prony data of the configuration. Its vanishing is a non-normality of
the Pfaffian table at the staircase. For the full window (`d = N`) the minor is the Weyl denominator and non-normality is exactly a
cancelled zero–pole pair of the rational function, an antipodal pair: lowest terms. For a window smaller than the configuration, the
classical theory says non-normal configurations form a proper algebraic subset; the theorem says the chiral torsion configurations avoid it.

## 7. Super-resolution and Vandermonde conditioning: the Rayleigh limit `[P]` / `[D]`

**Intuition.** A window of `d` low modes resolves point sources on the circle exactly when their minimum separation exceeds a constant over
`d` (the Rayleigh limit); below it the Vandermonde system is ill-conditioned (Moitra's theorem, proved with Beurling–Selberg extremal
functions). Dual certificates in super-resolution are trigonometric polynomials that interpolate signs at the sources: smooth objects.

**Application.** With `d = 5` modes the archimedean theory resolves at most a handful of sources; for `N` comparable to the horizon the
window is hopelessly small, which is why the campaign's hard case is the prize rate. But the certificate is not a recovery problem, it is a
single minor, and in the `2`-adic metric separation is the depth of merging under the fold. **The theorem is a `2`-adic Rayleigh criterion:**
a window of `2^s + 1` modes resolves any number of sources as long as no two are antipodal, because at `2` the window sees chords, not
counts (§F15, §F20). The proof of the archimedean criterion through extremal functions is the kind of proof to imitate, with the
equilibrium measure in the role of the uniform measure and the `2`-adic chord in the role of angular separation.

## 8. Generating functions and the binary identity: the tower inside the subharmonics `[P]`

**Intuition.** `1/(1 − u) = ∏_{s≥0}(1 + u^{2^s})` is the binary expansion. Applied to each point it factors the complete generating function of
a configuration over its folds.

**Application.** With `E_Y(w) = ∏(1 + yw)` and `H_Y(w) = ∏(1 − yw)^{−1}`,
> `H_X(z) = ∏_{s ≥ 0}E_{X^{2^s}}(z^{2^s})`, hence `Π_X(z) := ∏\frac{1 + xz}{1 − xz} = E_X(z)\,H_X(z) = E_X(z)^2\,H_{X^2}(z^2)`.

The odd-harmonic series of `X` (the BKP times, the coefficients `q_k` in which the certificate is a Pfaffian) is the square of the
elementary data of `X` times the complete data of the fold. Since `E_X(z)^2 = E_{X^2}(z^2) + 2C_X(z)` with `C_X` the cross terms,
> `Π_X(z) ≡ Π_{X^2}(z^2) + 2\,C_X(z)\,H_{X^2}(z^2) \pmod 4`:

the first `2`-adic digit of the odd-harmonic data is the data of the fold, the second is a cross term times the fold's complete data. This
is the mod-`4` fold law and the two-digit structure (§F20) derived in one line, and it holds at every generation. The infinite sequence of
subharmonics is the union over the tower of the elementary data of the folds, each generation in its own variable `z^{2^s}`.

## 9. Chebotarev and the uncertainty principle: which accidents a `2`-power horizon permits `[P]`

**Intuition.** At prime order every DFT minor is nonzero and `|\mathrm{supp}f| + |\mathrm{supp}\hat f| ≥ p + 1` (Tao); at `2`-power order both fail,
and the extremal functions of the uncertainty principle (Meshulam) are indicators of subgroup cosets.

**Application.** The wound counts of the certificate are supported on a quarter of the clock; at prime order their transform could not vanish
on half the frequencies and the theorem would be immediate. At `2`-power order the only permitted accidents are subgroup-periodic
functions, and periodicity under the half turn is antipodal balance. The theorem is a *restricted* uncertainty principle: configurations
without Klein coincidences never produce subgroup-periodic wound counts (§F17).

## 10. The bounded-excess theorem, the general statement all of this serves `[C]`

For a window of dimension `d`, the valuation of the committee sum exceeds its ground state (the most spread committee) by at most `C(d)`
carries, uniformly in `N` and in the horizon; hence the certificate is nonzero for every generation `s` (`d = 2^s + 1`), every odd `N`, every
horizon, and every window of bounded dimension including the hole windows. Mechanism (§F20 and the discussion of 2026-10-09): ties are
local, from the sibling symmetry of the tree, costing one chord each and summing to a geometric series over scales with coefficients
bounded by `d`; or accidental, from near-relations among positions, each costing at most one carry by the torsion gap (`v(ζ^m − 1)` is a
power of two at most `n`, or infinite), and counted by `d`. Two lemmas remain: local resolutions descend the tree and number at most `d`
per scale, ending at the unit Wronskian of the window; accidental ties are counted by the window. At odd primes the local source is
switched off and the same statement is the statistical half of the prize.

## 11. The smooth-domain programme, and the rigidity statement at which it meets torsion `[D]` / `[C]`

1. **Equilibrium** (§2). Measure the error set against the equilibrium measure; its moments are minus those of the agreement set.
2. **Discrepancy** (§5). The error set has density one half, so one of its first few moments is of order `N/K`, uniformly in `N`: the
   aliased coefficients are not all small.
3. **Locality of the potential** (§4). The Pell vector is the potential of the error charge at the holes, dominated by the charges near
   the hole polygon; the aliased coefficients are global moments. The certificate equates a local asymmetry to a global one.
4. **Torsion closes the phases** (§0, §9). All quantities are integer combinations of `2`-power roots of unity; an exact equality is an
   antipodal balance; so agreement of the two asymmetries is a symmetry, and admissibility is the absence of the only available one.

The statement at which the four steps meet, and which this note does not prove:

> **Rigidity.** *For a subset `E` of the Chebyshev nodes of density one half with no Klein coincidence, the odd-to-even ratio of its potential at
> the two holes and the odd-to-even ratio of its first three surviving aliased moments are never equal unless both vanish.*

Steps 1, 2 and 4 are theorems. Step 3 is a smooth inequality (how much of the hole potential comes from near the holes) that the smooth
domain can prove but that cannot by itself exclude equality, because the wall exists; the exclusion must come from the phases. The
rigidity statement is the single sentence in which the smooth magnitudes and the arithmetic phases have to be combined, and it is uniform
in `N` because every ingredient is.

## 12. The rigidity statement translated: hole-square potentials, the characters of conductor `8`, and three effective charges `[P]` / `[D]` / `[C]`

*Working directly on the rigidity statement of §11, after the descent through the full orbits (main draft §3, §F10, §F18). `U` is the set of
`n_1` unpaired error nodes, chiral, no two in one Klein class; `z_u = e^{iθ_u}` on the circle, `y_u = 2\cos θ_u`; `p_k(U) = Σ_uz_u^k`; the four holes
are the corners `ζ_8^j`, `j ∈ \{1, 3, 5, 7\}`, of the hole square.*

- **The four hole potentials and the square's characters** `[P]`. Put `ψ_j := Σ_u\log(ζ_8^j − z_u)`, the potential of the unpaired charge at
  corner `j`. Expanding the logarithm, `ψ_j = \text{const} − Σ_{k≥1}ζ_8^{−jk}p_k(U)/k`. Under the rotation group of the square the four
  values `(ψ_1, ψ_3, ψ_5, ψ_7)` split into mass, two dipoles and the `d_{xy}` quadrupole, and these are exactly the four Dirichlet
  characters modulo `8` acting on the index `k`: the mass sees `k ≡ 0 \pmod 4`, the quadrupole `k ≡ 2 \pmod 4`, and the two dipoles the odd `k`
  through the two real primitive characters of conductor `8`,
  > `ψ_1 + ψ_7 − ψ_3 − ψ_5 = −2\sqrt2\;Σ_{k\ \rm odd}χ_8(k)\,p_k(U)/k`, `ψ_5 + ψ_7 − ψ_1 − ψ_3 = −2\sqrt2\;Σ_{k\ \rm odd}χ_{−8}(k)\,p_k(U)/k`,
  
  with `χ_8` the character of `\mathbb Q(\sqrt2)` (`+1` at `±1`, `−1` at `±3` mod `8`) and `χ_{−8}` that of `\mathbb Q(\sqrt{−2})`. **The Pell ratio is the
  exponential of a twisted `L`-series of the configuration:** `λ(U) = F_U(\sqrt2)/F_U(−\sqrt2) = c_1c_7/(c_3c_5) = \exp\big(−2\sqrt2\,L(U, χ_8)\big)` with
  `L(U, χ) := Σ_{k\ \rm odd}χ(k)p_k(U)/k`, and the quarter-turned configuration has `λ(iU) = \exp(−2\sqrt2\,i\,L(U, χ_{−8}))`, because
  `i^k χ_8(k) = i\,χ_{−8}(k)` for odd `k`. The `\sqrt2` of the Pell vector is the Gauss sum of `χ_8`; the holes' pairing by real part reads `χ_8`,
  by imaginary part `χ_{−8}`; the certificate's own `d_{xy}` symmetry is the fourth character.
- **The certificate ratio is a Möbius function of the Pell ratio** `[P]`. With `(a, b)` the Pell vector, `ρ := a/b = (λ − 1)/(\sqrt2(λ + 1))`, and
  `e_1, e_2, e_3` the elementary symmetric functions of the `y_u`,
  > `R(U) = Q_2/Q_1 = (e_2 + e_3ρ)/(1 + e_1ρ)`,
  
  since `Q_1 = b + e_1a` and `Q_2 = e_2b + e_3a` (§F-trace framing, 2026-10-09). So `R` depends on the configuration through its **first
  three moments** and through **one twisted `L`-value**. The certificate condition after the descent is `R(U) + R(iU) = −2(n_1 − 1)`.
- **Reading: three effective charges** `[D]`. The first three moments `e_1, e_2, e_3` determine a unique configuration `V` of three charges
  (Newton). The relation says: the dipole fields of `U` at the hole square, read through `χ_8` and `χ_{−8}`, are those that three charges with
  the same first three moments would produce. **`U` lies on the wall iff, as seen from the four holes in the two dipole channels, it is
  indistinguishable from its own three-charge effective configuration.** This is why the certificate vanishes identically for `n_1 ≤ 3`
  (`G_{≤3} ≡ 0`: three charges are their own effective configuration), why an antipodal pair is invisible (it has no odd moments and no
  dipole potential), and why mirror sets are forced zeros (both sides vanish by symmetry). The rigidity statement becomes:
  > **Non-reducibility.** *No chiral antipode-free torsion configuration of `n_1 ≥ 5` points is hole-square-equivalent to three charges.*
- **What the smooth domain can attack in this form** `[D]`. The difference between `U` and its effective `V` at the hole square is the tail of the
  twisted series: `Σ_{k\ \rm odd,\ k ≥ 5}χ(k)\,(p_k(U) − p_k(V))/k`, for `χ = χ_8` and `χ_{−8}` (the first three moments agree by construction, and
  `k = 4` is invisible to the dipoles). The moments of `V` obey a linear recurrence of order three, so their generating function is a rational
  function of degree three, and the tail is the error of a degree-three Padé-type approximant to the generating function of `U` evaluated at
  the hole corners: Hermite's error formula gives it as a contour integral of `∏_v(w − z_v)/∏_u(w − z_u)` against the kernel of the hole. The
  moments of `U` are sums of `2`-power roots of unity: bounded and, for admissible `U`, never conspiring to an exact relation except an
  antipodal one. The three effective points `z_v` are algebraic over `\mathbb Z[ζ]` of degree at most three and are not torsion in general. So
  the rigidity statement is the assertion that a torsion tail and a cubic-recurrence tail are never equal at the two hole channels. The smooth
  domain supplies the error formula and the growth of both tails; torsion supplies the exactness through antipodal balance; the two meet in
  the valuation of the Padé error at the holes.
- **Status.** The decomposition into the four characters, the `L`-series form of the Pell ratio and the Möbius form of `R` are identities. The
  three-charge reading is exact. Non-reducibility is the rigidity statement itself, now with a classical shape (a Padé error at two points
  never vanishing), and it is not proved. **The prize is not proved.**

## 13. The non-reducibility proof, attempted: the plane of the hole square and the four-corner trace `[P]` identities / `[D]` / `[C]`

*Attempting the rigidity statement of §12 directly. The unpaired configuration is placed in the plane of the hole square, where every
quantity of the certificate is a projection.*

- **The plane** `[P]`. Write each unpaired point as `w_u = 2e^{−iθ_u} = (y_u, y'_u)` with `y_u = 2\cos θ_u`, `y'_u = −2\sin θ_u`: the configuration
  lies on the circle of radius `2`, the four holes are the corners `(±\sqrt2, ±\sqrt2)` of the inscribed square, and the quarter turn is the
  rotation of the plane by a right angle. **Admissibility is the statement that the `n_1` points have pairwise distinct `|y_u|`** (equivalently
  distinct `|y'_u|`): two points with the same `|y|` are related by an axis reflection, i.e. lie in one Klein class. So the `x`-locator
  `F(Y) = ∏(Y − y_u)` has roots of distinct absolute value, and the folded locator `∏(C − y_u^2)` has simple roots: the fold has no collisions.
- **Everything is a projection** `[P]`. The Pell vector of `U` is `(F(\sqrt2), F(−\sqrt2))`, the products of the `x`-distances from the points to the
  two hole *columns*; the Pell vector of `iU` is the same for the `y`-projection and the two hole *rows*. The point matrices of the Pell ladder
  `(a, b) ↦ (b − ya, 2a − yb)` are diagonal in the hole basis with eigenvalues `±\sqrt2 − y` and determinant `y^2 − 2 = 2\cos 2θ`, the hole factor
  `c`: the campaign's `∏c` is the determinant of the product of point matrices. The certificate is the bilinear pairing of the two projected
  Pell vectors through the moment matrix,
  > `G = π(U)^T\,E^T M\,E'\,π(iU)`, `E = \begin{pmatrix}1 & e_1\\ e_2 & e_3\end{pmatrix}`, `M = \begin{pmatrix}2(n_1−1) & 1\\ 1 & 0\end{pmatrix}`,
  
  so `G = 0` says the `y`-projected Pell vector is `B`-orthogonal to the `x`-projected one, `B = E^TME'`.
- **The four-corner expansion** `[P]`. In the hole basis the pairing becomes a sum over the four corners `(s\sqrt2, t\sqrt2)`:
  > `G = \tfrac18 Σ_{s,t=±}\;\tilde L_s(U)\,\tilde L'_t(iU)\;\big[\,2(|p_1|^2 − 1)\; −\; s_{21}(y)/(\sqrt2 s + e_1)\; −\; s_{21}(y')/(\sqrt2 t + e'_1)\,\big]`,
  
  where `\tilde L_s = ∏_{u ∈ U ∪ \{−e_1\}}(s\sqrt2 − y_u)` is the `x`-locator of the configuration *centred* by its virtual point `−e_1` (so that
  `Σy = 0`), `\tilde L'_t` the same for the `y`-projection, `|p_1|^2 − 1 = E_2` the dipole energy of the discussion note §35, and
  `s_{21} = e_1e_2 − e_3 = (p_1^3 − p_3)/3` the cube identity of §19.4 and §29. The product `\tilde L_s\tilde L'_t` is, up to the virtual points, the
  product over the configuration of the areas of the axis-parallel rectangles spanned by each point and the corner `(s\sqrt2, t\sqrt2)`. The four
  corners are the Galois orbit of `\mathbb Q(ζ_8)`, so **the certificate is the trace over the hole square's Galois group of a single corner
  term**: the centred rectangle-area product at one corner, weighted by the dipole energy and the two cube identities.
- **The base `n_1 = 5`** `[P]`. The four-corner trace collapses to the product of the ten antichords times `∏c` (the five-point theorem), the
  one case where a trace of corner terms is a product.
- **Where the attempt stands** `[C]`. All four corner terms have the same valuation to leading order, because every chord from a chiral point to
  a hole has valuation `1`: the four-way tie is forced by the square's symmetry, exactly as the tree's siblings force the committee ties. The
  tie is decided by the coefficients, `E_2` and the two cube identities, which are the first two tie-breaking quantities of the campaign (the
  dipole energy and `s_{21}`), and then by the second digits of the centred locators, which are the jets. So non-reducibility reduces, in
  this form, to: **the trace over the four corners of the centred rectangle-area products, weighted by `2E_2 − s_{21}/(\sqrt2s + e_1) − s'_{21}/(\sqrt2t + e'_1)`,
  never vanishes at a chiral torsion configuration with distinct `|y_u|`.** Real analysis cannot decide it (the wall exists); the
  half-turn and quarter-turn symmetries are already used (half turn automatic, quarter turn is the descent). What is gained is a form in
  which the forced tie is the Galois symmetry of the hole square and the deciding quantities are the dipole energy and the cube identity, both
  of which have closed forms in the power sums. **The prize is not proved.**

## 14. Is there an alternative end-to-end route from the smooth domain? `[D]`

*Answering the question directly: restart from the smooth domain and elementary DFT facts, treat the infinite case, then bound by the prize
parameters. The conclusion is that there is exactly one such route, that it is forced, and that it is the Newton-polygon route of the
discussion note §26 with one layer added. The reasons are structural and are recorded here so they are not rediscovered.*

- **The one smooth object.** For a shape `K` the certificate along the spirograph curve is `T_K(θ) = Φ(e^{ik_1θ}, …, e^{ik_Nθ})`, a
  trigonometric polynomial with frequencies `≡ 2 \pmod 4`. Its Fourier coefficients are the level-free wound counts; sampling it at `θ_c = cπ/n`
  gives the twins (odd `c`) and the lower levels (even `c`); the fold is `T_K(2θ) = T_{2K}(θ)`. **All levels of one shape are the values of one
  smooth function at the dyadic times `2^sπ/n`, the backward orbit of the fixed point under angle doubling**, and the far end `θ = π` is the
  total collision, where `T_K` vanishes to order three.
- **Why the prize point is not a perturbation of the collision archimedeanly.** The Taylor series of `T_K` at `θ = 0` has coefficients
  `μ_j = (k·∇)^jΦ(1)/j!`, the directional derivatives of the fixed polynomial along the winding vector; for fixed `K` and large `n` the cubic term
  dominates at `θ = π/n` and the shape is clear at infinity (the level-free theorem). At the prize rate `|k_j| ∼ n`, so `μ_j(π/n)^j` is of order
  `(8πN)^j/j!` and the series is useless until `j ∼ 25N`: the configuration winds too fast for `π/n` to be small.
- **Why it is a perturbation of the collision `2`-adically.** `ζ − 1` is small whatever the windings, because the `2`-adic metric sees merging
  time, not speed. Sharper: in characteristic `2` the whole clock collapses, `y^{2n} − 1 = (y − 1)^{2n}`, so **wrapping the infinite signal modulo
  `2n` is, modulo `2`, truncating its Taylor series at the collision at order `2n`**, and antipodal balance modulo `2` is vanishing to order `n` there.
  The `2`-adic world treats the prize point as a perturbation of the collapse because, to first order, it *is* the collapse. Higher digits
  (`\mathbb Z/4`, `\mathbb Z/8`) are the deformations of this fat point, which is where the fold law lives (§8 of this note: the mod-`4` identity).
- **What the smooth domain contributes exactly.** Taylor's theorem for the polynomial `Φ` at any centre is exact and finite: `G = Σ_λ J_λ\,m_λ(X − c)`
  with `J_λ` the jet coefficients of `Φ` at the centre `c` by partition type, a finite list, and `m_λ` the monomial symmetric functions of the chords
  from the points to the centre. The choice of centre is everything. At the collision or at the holes every chord has valuation `1` and the sum
  cancels maximally; at the configuration's own cluster centres the chords are the tree's and the expansion is the exterior jet of §F45, where
  the leading term is one committee. The smooth domain supplies the expansion machinery (Taylor, Hasse, the binomial series `(1 + s)^k`); the
  ultrametric supplies the dominance.
- **Why every smooth route lands in the same place.** Any proof must use torsion (§F17: near zeros exist on the horizon circle). Torsion in
  characteristic `2` is the fat point. The fat point's first layer, the `\mathbb F_2` Taylor data, is already balanced for generic shapes at the
  prize rate (the content is `2` or more), so the first layer proves nothing there. The proof must read the second layer, `\mathbb Z/4`, whose
  structure is the fold law `Π_X ≡ Π_{X^2}(z^2) + 2C_XH_{X^2}(z^2)`. Chebotarev's theorem at prime order is this same argument with the first
  layer sufficient because the factorials are units; at `2` they are not, and the second layer is unavoidable. This is not a failure of
  imagination but the shape of the problem.
- **The minimal end-to-end route, then.** (1) Smooth: the finite Taylor data of `Φ` at the cluster centres (the Hasse jets), exact. (2) Infinite
  case: the first-layer leading term is the cheapest committee, with odd multiplicity when it is unique, by Lucas on the unit alphabet (§F8): the
  parity law, proved. (3) Truncation: the `\mathbb Z/4` layer is the fold law, exact and parametric (§8, §F20). (4) The step that remains: the
  leading term of the second layer, uniformly in `N`, i.e. that the committees tied in the first layer are separated in the second by one chord
  and that this does not stack beyond one carry. Everything in (1)–(3) is established; (4) is the crux in its minimal form, and no route that
  uses only smooth properties can replace it, for the reasons above. **The prize is not proved.**

## 15. Truncation by enumeration: what the two places allow `[P]` / `[D]`

- **Archimedean truncation has no dominant term.** The level-`n` value is `T_K(π/n) = Σ_mα_me^{imπ/n}`, a sum of unit-modulus phasors; the
  wrapped counts are `u_e = Σ_ℓα_{e+2nℓ}` (Poisson). Every term has the same size, so no inequality isolates one of them. The uniform
  archimedean inequalities available are Parseval and Erdős–Turán, statements about magnitudes of moments; and the content of a nonzero
  integer vector is at most `\log_2` of its sup norm, which bounds the depth of a *nonzero* certificate (`c ≤ \log_2‖Φ_N‖_1`, of order `N`) but cannot
  exclude the zero vector. Trigonometric enumeration (Parseval on the clock) expresses the binomial moments `B_j = Σ_ec_e\binom ej` of the stage-`0`
  vector as explicit combinations of the twins `T_K(cπ/n)` with square-wave kernels: exact identities, no valuations.
- **`2`-adic truncation is an enumeration in which the largest term wins.** `v(Σt) ≥ \min v(t)`, with equality unless the minimum is attained
  more than once. Enumerating the committees by energy level `ℓ = E(S)`: each level's partial sum has valuation `ℓ` exactly when its count is
  odd, and more when even. So `v(G) ≥ E_{\min}` for free (the lower bound), `v(G) = E_{\min}` when the cheapest level has odd count (the parity
  law), and in general `v(G)` is read from the first odd level corrected by *resonances*: an even level whose excess lands exactly on another
  level cancels with it, by the residue field, and pushes deeper. The digit rule (§F3, Theorem B) is the exact bookkeeping of these resonances.
  The enumeration is therefore exact and algorithmic, not a closed form, and the one inequality it lacks is the upper bound on the excess.
- **The geometric-series inequality, conditional.** Resolving a resonance costs one chord of the scale at which the tied committees differ;
  chords halve along the tree; so if at most `d` resolutions occur at each scale, the total excess is at most `d` times a geometric series,
  `≤ 2d·ν_{\max}`, which is at most `d` carries for admissible sets. This is the inequality asked for, and it rests on the two lemmas of §F20:
  resolutions descend the tree and number at most the window's dimension per scale (the unit Wronskian), and accidental ties are counted by
  the window and cost at most one carry each (the torsion gap). The ultrametric supplies the convergence of the series; it does not supply the
  multiplicities.
- **Is it easier `2`-adically? Yes, in a precise sense.** At `2` the truncation is a maximum, the whole difficulty is concentrated in ties, and ties
  are forced by the residue field, so they are structured and countable. Archimedeanly there are no ties but also no dominance, so there is nothing
  to enumerate. Chebotarev at prime order is the case where the maximum has no ties at all because the factorials are units. **The prize is not
  proved.**

## 16. Adapting the *reasoning* of the classical proofs, not their statements `[D]`

*What the proofs of the FFT, of the vanishing-sum theorems, of Chebotarev's theorem and of two physicists' principles actually do, and the
same moves made in our domain.*

- **The FFT's move: divide along the subgroup chain and keep the phase bookkeeping exact.** Cooley–Tukey is an identity, not an estimate:
  the index is written in mixed radix and the sum factors, with twiddles carrying the cross terms. Our exponents `α·k` written in binary are the
  tree, and the one thing that does not factor is the carry (Kummer). So the certificate is an FFT with carries: the carry-free part factors into
  the committee products, the carries are the ties. Digital arithmetic's answer to carries is carry-lookahead: a carry propagates through a run
  of *propagate* positions and the chain length is the longest such run. Theorem B (§F3) is exactly this: the valuation digits are `1` at the stages
  whose minimal pattern is shift-symmetric (propagate), so `v(G) − D_0 = Σ_{\rm symmetric\ stages}n/2^j < n`, a geometric series over the symmetric
  stages. The lesson is that the digits below one carry are already understood; **the target is the content `c = D_0/n`, the number of full
  carries, i.e. the common `2`-power divisibility of the integer wound counts.** Everything else is bookkeeping.
- **The vanishing-sum proofs' move: descend the tower by linear independence over the subfield.** Conway–Jones and Lam–Leung write a vanishing
  sum of `m`-th roots of unity in the basis of `\mathbb Q(ζ_m)` over `\mathbb Q(ζ_{m/p})` and conclude that each coset partial sum vanishes; the minimal
  relations are the regular `p`-gons, and for `p = 2` the antipodal pairs. In our tower the basis is `\{1, ζ_{2n}\}` over `\mathbb Q(ζ_n)`, so the
  descent is the decimation-in-time split: `G` vanishes at level `2n` iff its even and odd corner sums vanish at level `n`, down to the integers
  at the bottom. The same move for *leading terms* says the module of cancellations among committees is generated by the orbits of the tree's
  `2`-group (allocation ties are bidegrees, §F45): a cancellation is a symmetry, never a sporadic relation. This is the structural reason the
  digit rule is a symmetry test.
- **Chebotarev's move (Frenkel, Tao): reduce to the identity point and use the Weyl dimension formula.** A DFT minor is a Vandermonde times a
  Schur function; at a prime `p` reduce modulo the prime above `p`, so every root of unity becomes `1`; the Schur function becomes the number of
  tableaux, a product of ratios of integers smaller than `p` (the Weyl dimension formula), hence a unit; so the minor is nonzero. Our certificate
  is a Schur `P`-function at `2`-power torsion points, and the same move gives `G ≡ P_λ(1, …, 1) \pmod π`, the shifted dimension formula, **which is
  even**: the factors `λ_i + λ_j`, `2^{\ell}` and the hook products are not units at `2`. So the single-centre reduction says only `v(G) > 0`. The
  campaign's repair is forced by this failure: re-centre not at the identity but at the configuration's own cluster centres, where the Taylor data
  are the Hasse jets and the local "dimension formula" is the Wronskian of the window at distinct Hasse orders, a unit by Lucas (§F48). **Chebotarev
  at `2` is a multi-centre Frenkel argument organised by the FFT tree**, and what Frenkel never needed, because he had one centre, is the rule for
  combining the local units: the merge rule and the sum rule.
- **Kramers' move: a symmetry squaring to `−1` forces degeneracy in pairs, lifted only where the symmetry is broken.** The quarter turn `τ`
  satisfies `τ^2 = −1` on the points (it squares to the half turn). Configurations are not `τ`-invariant (chirality breaks it), but `τ` acts on the
  committee terms, and pairs of committees exchanged by `τ`, the couples, are Kramers pairs: degenerate at leading order by law, lifted at the
  order where the breaking is felt, `v(i − 1) = n/2`, the half-carry of the couple law (§F40, §F45). The exterior pigeonhole, two couples per plane
  of the window, is the count of Kramers pairs a `d`-dimensional window can hold. Reading the couple cost `κ(j)` as Kramers degeneracy says what
  it is: symmetry-protected, hence structured, hence countable.
- **Wigner–von Neumann's move: count the codimension of a degeneracy.** Level crossings of a Hermitian family need codimension three and are
  generically avoided; with time reversal, two. Here `G = 0` has real codimension one on the smooth torus (the wall), so no smooth genericity
  protects it, which is the statement that the wall exists. But at torsion points the accident is **`n/4` integer equations** (the antipodal
  differences of the wound counts on the chiral corners) in **`N ≤ n/4` unknowns** (the positions): overdetermined for every `N` below saturation,
  square at saturation. This matches what the data shows: sparse sets are easy (finiteness theorems), saturation is rigid (a square system
  with no solutions, §F19), and solutions of an overdetermined Diophantine system exist only by structure, the torsion cosets, which admissibility
  excludes. The count does not prove the theorem, but it says precisely why the problem is a Diophantine one and not an analytic one.
- **The synthesis these moves suggest.** A hierarchical Frenkel argument: at every cluster centre of the tree, a local Weyl-type unit (the
  window's Wronskian, by Lucas); along the tree, the FFT's exact combination with the carries as the only non-factorising part; Kramers to count
  the forced degeneracies and the order at which each is lifted; the codimension count to locate the danger in the couple-rich middle; and the
  vanishing-sum descent to guarantee that cancellations are symmetries. The step none of the classical proofs had to make, because each has a
  single centre or a single prime, is the combination rule across centres below one carry. **The prize is not proved.**

## 17. A proof by the triangle inequality: the self-financing precision budget `[P]` pieces / `[C]` the cascade lemma

*An attempt using only the ultrametric triangle inequality and the geometry it implies, at `2` and at the prize prime.*

- **Ultrametric geometry in one breath** `[P]`. In a non-archimedean field every triangle is isosceles with the two longer sides equal, and balls
  are nested or disjoint, so the points of a configuration form a rooted tree whose balls are the clusters. A ball of scale `ν_0` splits into
  children at scale `ν_1 ≥ 2ν_0`: any two points in different children are at distance exactly `ν_0`, any two in the same child at distance at
  least `2ν_0`. The strong triangle inequality `v(Σ) ≥ \min v` is an equality unless the minimum is attained at least twice.
- **The merge, by the triangle inequality alone** `[P]`. For sibling clusters `L, R` at scale `ν_0`, every cross chord has valuation exactly `ν_0`
  and leading digit `1` (Lucas: `\binom{Δ}{ν}` is odd at the lowest set bit). So the committee sum over `L ∪ R` is, to leading order, a sum over
  allocations `i + (j − i)`: `Σ_iπ^{i(j−i)ν_0}E_i(L)E_{j−i}(R)`, the exterior-jet merge (§F45). Its valuation is the least allocation cost
  unless two allocations tie, and tied leading units cancel by the residue field.
- **Ties are congruences, and the swap costs the split scale** `[P]`. The allocation `(i, j − i)` and its mirror `(j − i, i)` have equal cost
  whenever `L` and `R` are congruent as trees. The mirrored terms differ through unit ratios of corresponding chords, and one line of ultrametric
  arithmetic gives `(x_a − x_b)/(x_{a'} − x_{b'}) ≡ 1 \pmod{π^{ν_0}}` with the congruence failing at order exactly `ν_0`: the tie is broken at a
  cost equal to the scale of the split. This is the swap law as pure geometry: a symmetry of the tree costs the scale at which the symmetry fails
  to be a symmetry of the configuration.
- **The precision budget is self-financing** `[P]`, given the cascade lemma below. Say a cluster `L` with parent split scale `ν_0` is *known to
  depth `D·2ν_0`* if the valuation of each `E_j(L)` is known and its leading unit modulo `π^{D·2ν_0}`. At the merge of `L`'s children (scale
  `ν_L ≥ 2ν_0`), each tie resolution consumes `ν_L` digits of the children's precision; if the cascade of successive cancellations at one merge has
  depth at most `D`, the merge consumes at most `D·ν_L`. The children arrive known to depth `D·2ν_L`; after the merge `L` is known to depth at least
  `D·2ν_L − D·ν_L = D·ν_L ≥ D·2ν_0`, exactly what `L`'s own parent requires. **Each level consumes at most half of what its children deliver, because
  scales at least double down the tree.** The induction therefore closes, from the leaves (units known exactly) to the root, and the total excess over
  the ground state along any root path is at most `D·Σ_{\rm scales}ν ≤ 2D·ν_{\max}`, the geometric series.
- **The conditional theorem** `[P]` modulo the lemma. *If at every merge the cascade of cancellations has depth at most `D`, then
  `v(G) ≤ E_{\min} + 2D·ν_{\max} ≤ E_{\min} + D·n`, uniformly in `N` and in the horizon; in particular `G ≠ 0`.* Nothing in the proof but the triangle
  inequality, the isosceles property, Lucas for the leading digit of a chord, and the doubling of scales.
- **The cascade lemma** `[C]`. At one merge the tied allocations form a vector of coefficients annihilating the leading units; the cascade continues
  to order `m` iff the same vector annihilates the children's Hasse jets of orders `< m`. Jets at distinct Hasse orders of a window of dimension `d`
  have a Wronskian that is a unit (hole-free window, §F48) or of bounded valuation (hole window, §F48.3), so a nonzero vector cannot annihilate more
  than `D` consecutive orders with `D ≤ d + 1` plus the Wronskian's valuation in units of the scale. This is the one statement the argument needs
  and does not prove here; it is finite-dimensional linear algebra over the valuation ring, uniform in `N` because the window is.
- **At the prize prime the same geometry is trivial, and that is the statistical half** `[P]`. For `p ≡ 1 \pmod{2n}` every chord is a `p`-adic
  unit (its norm is a power of `2`), so the `p`-adic tree of any configuration is a star: all points at distance `1`, no hierarchy, no isosceles
  structure beyond "all equal". The triangle inequality gives `|G|_p ≤ 1` with every committee term of the same size: every term ties, and the tie is
  decided not by parity in `\mathbb F_2` but by the actual residues in the large field `\mathbb F_p`, where cancellation is unforced and heuristically has
  probability `1/p`. The two primes are the two extremes of ultrametric geometry: maximal hierarchy at `2`, where ties are forced but countable and the
  budget above applies; no hierarchy at `p`, where nothing is forced and the question is a count. **The prize is not proved.**

## 18. The connection between `2` and the prize prime, seen from the smooth circle `[P]` classical / `[D]`

- **One group, three fibres.** The smooth circle is the complex points of the multiplicative group, and the roots of unity are the torsion of the
  group scheme `μ_{2n}` over `\mathbb Z`. Its fibres: over `\mathbb C` the smooth circle; over `\mathbb F_p` with `p ≡ 1 \pmod{2n}` a *discrete circle*, the
  cyclic subgroup `μ_{2n} ⊂ \mathbb F_p^×`, étale, good reduction; over `\mathbb F_2` a *fat point*, `\mathbb F_2[x]/(x − 1)^{2n}`, connected, the collapse of
  §14. The prize prime is where the circle survives as a set; `2` is where it collapses to its own identity with multiplicity. Everything said
  about "hierarchy at `2`, star at `p`" (§17) is this one fact about reduction types.
- **The DFT is Cartier duality.** The pairing `(ζ, c) ↦ ζ^c` between `μ_{2n}` and the constant group `\mathbb Z/2n` is Cartier duality, and the DFT
  matrix is its matrix. At `p` both sides are étale and the pairing is perfect over `\mathbb F_p` (the number-theoretic transform). At `2` one side is
  connected and the pairing degenerates to the all-ones matrix (§F16): the unipotence of the DFT at `2` is the degeneration of Cartier duality at
  the connected prime. This is the algebraic-geometric name for "2-adically every root of unity is `1`".
- **The twins are Frobenii.** By Chebotarev's density theorem, every residue class `c ∈ (\mathbb Z/2n)^×` is the Frobenius of infinitely many
  primes `q ≡ c \pmod{2n}`, and `Frob_q` acts on the configuration as the dilation `x ↦ x^c`, the twin `c`. The prize primes are the primes with
  trivial Frobenius at the level, `p ≡ 1 \pmod{2n}`: `2`-adically they are the units closest to `1`, `v_2(p − 1) ≥ M + 1`, and the horizon is the
  `2`-adic closeness of `p` to `1`. So the Galois statement "an accident at one chiral twin is an accident at all" is the statement that an accident
  is invariant under every Frobenius, and the norm `N(G)`, the resultant of §F0, is the Frobenius-invariant integer that records all twins at once.
- **The product formula is the budget between the three fibres** `[P]`. `\log|N(G)| = \tfrac{v(G)}{2}\log 2 + Σ_{p\ \rm odd}v_p(N(G))\log p`, and the left
  side is at most the archimedean size of the twins, `≤ \tfrac n2\log‖Φ‖_1`. Hence: **the deeper the `2`-adic valuation of a configuration's
  certificate, the smaller the odd part of its norm, the fewer primes at which it can be an accident.** `2`-adic depth protects against `p`-adic
  accidents, and the statistical half of the prize is the distribution of the odd part of `N(G)` over shapes; its equidistribution modulo `p` is a
  Weil–Deligne-type question about one integer-valued Galois-invariant function of the shape.
- **Frameworks that live on exactly this interplay.**
  - *Dieudonné–Fontaine theory and `p`-divisible groups.* Our tower is the `2`-divisible group `μ_{2^∞}` with Tate module `\mathbb Z_2(1)`, the
    cyclotomic character is the turn, and the connected–étale dichotomy at the bad prime is the collapse. The hierarchy of the tree is the
    filtration of the connected group by its torsion levels.
  - *Stickelberger and Gross–Koblitz.* The `p`-adic valuations of Gauss sums, the eigenvalues of the DFT (§F16), are **base-`p` digit sums** of
    the character index. On the `2` side the valuations of chords and binomials are base-`2` digit statements (Lucas, Kummer). The same theorem,
    valuation equals digit sum, governs the Fourier eigenvalues at `p` and the Fourier coefficients at `2`.
  - *Gross–Zagier on singular moduli.* The norm of a difference of special values factors into primes determined by the geometry, with the local
    exponents computed as counts of coincidences modulo `p`. Our norm `N(G)` is the analogue: a product of chords whose odd prime factors are the
    accident primes, and `v_p(N(G))` counts the twins that coincide with the `\mathbb F_p`-structure. The method, compute the archimedean size and the
    local exponents from the same geometric data and compare through the product formula, is the one budget argument available to the prize.
  - *Iwasawa theory.* The `\mathbb Z_2`-tower, the Iwasawa algebra as the ring of the fat point, Weierstrass preparation as the Newton polygon (§F1,
    §26 of the discussion note), and the `μ`- and `λ`-invariants as the content and the number of accident levels of a shape.
  - *Chebotarev density and Weil.* Twins as Frobenii; equidistribution of Frobenius as equidistribution of twins; the Weil bound as the limit on
    `p`-adic cancellation, which is the statistical half.
- **What the connection does and does not give the proof.** For the deterministic half, the theorem at `2`, it gives the clean name of every
  object and the reason the prime `2` is the hard one (connected reduction). For the statistical half it gives the right statement, the odd part of
  the resultant equidistributed modulo `p`, and the trade-off that depth at `2` buys safety at `p`. It does not replace the cascade lemma of §17.
  **The prize is not proved.**

## 19. What the convexity of norms can and cannot prove here `[P]` / `[D]`

- **Archimedean convexity bounds from above, or bounds averages.** Hadamard's inequality bounds the Pfaffian by the product of the norms of
  its rows; Hausdorff–Young and Riesz–Thorin bound the transform of the wound counts from above in `ℓ^q`; Jensen and the plurisubharmonicity of
  `\log|G|` give the Mahler measure, so the *average* of `\log|G|` over the configuration torus is at least `\log 2`. None of these says anything about
  `G` at one point. The twins are a discrete sample of the torus along the rotation curve, and the average of `\log|G|` over the sample is
  `(2/n)\log|N(G)|`; because `\log|G|` has logarithmic singularities along the wall, no smoothness controls the sample average by the continuous one,
  and an accident is exactly a sample landing on the singularity. Combined with the product formula these inequalities bound the `2`-adic depth of
  a *nonzero* certificate (§15), which is the depth bound, not an exclusion.
- **Non-archimedean convexity: the three-circles inequality across the tower** `[P]`. The Gauss norm `V(λ) = \min_j(v(g_j) + jλ)` is concave in the
  radius (Hadamard's three-circles theorem holds for non-archimedean sup norms), and the levels are the radii `λ_s = 2^s/n`. Concavity puts `V` below
  its tangents: with `j_0` the dominant index at the finer level `2n`,
  > `V(1/n) ≤ V(1/2n) + j_0/(2n)`,
  
  the Gauss norm at the prize level is at most the Gauss norm one level closer to infinity plus the dominant index times the radius step. This is
  "truncation from infinity by convexity", and it is sharp off the kinks. But `v(G_n) = V(1/n)` only when the vertex at slope `−1/n` is unique; an
  accident is a kink exactly there, where the value jumps above the Gauss norm. Convexity bounds the generic value and counts the kinks (finitely
  many per shape, at most the number of distinct coefficient valuations), which is finiteness of accident levels per shape and not exclusion.
- **Tropical convexity: why ties are forced** `[P]`. Re-centred at the cluster centres, the committee sum tropicalises to `E_{\min}(\text{tree}) =
  \min_S Σ_{\rm pairs}ν`, a concave piecewise-linear function of the edge lengths of the tree, and `v(G) ≥ E_{\min}` with equality off the corner locus,
  the tropical hypersurface where the minimum is attained twice. For generic real edge lengths the corner locus has codimension one and a
  configuration avoids it, so `v(G) = E_{\min}` generically. Our edge lengths are powers of `2`, and equalities between sums of ten powers of two are
  common, not rare: **the quantisation of `2`-adic distances puts configurations on the tropical hypersurface**, which is the isosceles sibling
  structure in convex language. Convexity thus explains the ties and gives the lower bound; the excess above the hypersurface is outside its reach.
- **Geometry of numbers goes the wrong way.** Minkowski's theorem and Siegel's lemma produce lattice points in convex bodies; the accident lattice
  `\{u : u_e = u_{e+n}\}` is a sublattice and we want to show the wound-count vector avoids it. Existence theorems cannot do that.
- **Summary.** Convexity of norms yields three true statements, each one-directional: an upper bound on the generic value across levels, a lower bound
  `v(G) ≥ E_{\min}` with the ties as the corner locus, and an upper bound on the depth of a nonzero certificate through the product formula. The
  exclusion of the zero is an equality-case statement, and inequalities do not decide their own equality cases; the identity needed is the cascade
  lemma of §17. **The prize is not proved.**

## 20. The cascade lemma: charges, exact copies, and what remains `[P]` identities / `[D]` / `[C]`

*Continuing §17. The exterior-jet language of the framework note (§F45): a point `x` gives `r(x) ∈ V`, the window; the jet of a cluster is
`E(L) = ∧_{x∈L}(1 + r(x)) ∈ Λ(V)`; sibling clusters merge by `E(L ∪ R) = E(L) ∧ E(R)`; an allocation is a bidegree. Hole-free window
`V = \mathrm{span}(x^{−2}, …, x^{2})` unless said otherwise.*

- **The natural group on the window is rotation, and it is diagonal in charges** `[P]`. Translation does not preserve a span of Laurent monomials;
  rotation `x ↦ ux` does: `r(ux) = \mathrm{diag}(u^k)\,r(x)`. On `Λ(V)` the induced operator is diagonal in the monomial basis `e_K`, `K` a set of
  modes, with eigenvalue `u^{Q(K)}`, `Q(K) = Σ_{k∈K}k` the **charge** of the mode set. So `E(uL) = Λ(u)E(L)` exactly, with `Λ(u)e_K = u^{Q(K)}e_K`.
  The charge is the dual of the Hasse order: Hasse orders are digits of positions, charges are sums of mode indices, and the two Lucas phenomena of
  §F46 (cost = chord × lowest zero bit of the Hasse order) and below (cost = chord × lowest set bit of the charge) are the same phenomenon in the two
  dual variables.
- **The merge of a cluster with an exact rotated copy is explicit** `[P]`. Let `R = uL` with `u = ζ^Δ`, `v(u − 1) = ν_0` the split scale. Writing
  `E(L) = Σ_Ka_Ke_K` over all mode sets, the top-degree part of `E(L) ∧ E(uL)` is `Σ_{K ⊔ K' = \text{all}}(−1)^{|K||K'|}a_Ka_{K'}u^{Q(K')}`. Pairing `K`
  with its complement `K^c`, and using `|K||K^c|` even for `|K| + |K^c| = 5` and `Q(K) + Q(K^c) = 0` for the symmetric window,
  > **the pair `(K, K^c)` contributes `a_Ka_{K^c}\,u^{−Q}\,(1 + u^{2Q})`, `Q = Q(K)`, of valuation `v(a_K) + v(a_{K^c}) + \min\big(2^{1 + v_2(Q)}\,ν_0,\ n\big)`,**
  
  by the uniform interference rule `v(1 + ζ^m) = 2^{v_2(m + n)}` of §F1 with `m = 2QΔ`. Pairs of charge `0` contribute `2a_Ka_{K^c}`, a full carry.
  So an allocation tie between a cluster and its rotated copy never cancels to the next digit by parity: it resolves at an order fixed by the charge,
  `2ν_0` for odd charge, `4ν_0` for charge `±2`, `8ν_0` for `±4`, and a carry for charge `0`. For the window of `2^s + 1` modes the charges have at most
  `s + 1` distinct lowest set bits, so **the cascade for exact copies has depth at most `s + 1` before reaching a full carry**: bounded by the window,
  uniformly in the cluster size. This is the swap law and the stacked-twin rule of §F46 in one formula, and it is proved.
- **Hole windows are rotation-covariant only to first order** `[P]`. With `c = x^{−2} + x^2`, `c(ux) − c(x)` has valuation `2ν_0` while `c(x)` has
  valuation `4`, so the hole columns are covariant up to relative corrections of order `2ν_0 − 4`: the holes enter the cascade at the first
  resolution order and not before, which is §F38's "holes never move the leading coin, they enter in deep ties".
- **The general congruent sibling is a fine deformation of a rotated copy** `[D]`. Admissible siblings `L, R` with congruent trees satisfy `R = u·L'`
  with `L'` the same tree as `L` and positions differing from `L` by amounts of valuation at least `2ν_0`. So `E(R) = Λ(u)(E(L) + δ)` with `v(δ)`
  at least `2ν_0` above the baseline, and the merge is the exact-copy expression plus `E(L) ∧ Λ(u)δ`. The deformation enters at order `2ν_0`, the
  same order as the first charge resolution, and `δ` is itself built from the children of `L` and `R` one scale down: this is where the recursion and
  the two-digit hypothesis of §17 enter. **The cascade lemma therefore reduces to:** at each order `2^tν_0`, the explicit charge-class sum
  `Σ_{K : v_2(Q(K)) = t−1}a_Ka_{K^c}` plus the deformation data of that order does not vanish for more than the window's number of charge classes.
  Finitely many classes, each a finite-dimensional statement about the children's jets.
- **Status.** The charge diagonalisation, the exact-copy merge formula and its depth bound are identities and proved. The reduction of the general
  case to charge-class sums plus deformation data is exact. What is not proved is that the deformation data cannot cancel the charge-class sums at
  every order up to the carry; the structural reason to expect this is that the charge-class sums are products of the children's leading units (known
  to the carried precision) while the deformation data are the children's second-order jets, and a cancellation at every charge class would be a
  symmetry of the children's jets under the level turn. **The prize is not proved.**

## 21. Galois theory on the cascade: jets are eigenvectors of the level turn, the merge is a polynomial in the turn `[P]` / `[D]` / `[C]`

*Continuing §20. `L, R` sibling clusters at split scale `ν_0`; `τ` the level turn, the Galois automorphism fixing the field `F` of the coarser
levels and rotating `L`'s class by `u`, `v(u − 1) = ν_0`, `u ∈ F`; `x_0 ∈ L` a base point; `R = u·L'` with `L'` in `L`'s class.*

- **Jets are eigenvectors of the level turn, with the charge as eigenvalue** `[P]`. `τ(a_K(L)) = a_K(τL) = a_K(uL) = u^{Q(K)}a_K(L)`. So the jet
  coefficient of charge `Q` lies in the `u^Q`-eigenspace of `τ` on `\mathbb Q(ζ_{2n})`, which is the line `x_0^Q·F` (Kummer theory for the cyclic
  extension `\mathbb Q(ζ_{2n})/F`, with `x_0^Q` a generator since `τ(x_0^Q) = u^Qx_0^Q`). Hence
  > `a_K(L) = x_0^{Q(K)}\,f_K(L)`, `f_K(L) ∈ F`:
  
  **relative to its base point, every jet of a cluster lives in the field of the coarser levels.** Concretely `f_K(L) = Σ_S\det[y_s^k]` with
  `y_s = x_s/x_0`, roots of unity of lower order. All the Galois action of the fine level sits in the base point.
- **The merge is a Laurent polynomial in the turn, over the coarse field** `[P]`. Since `Q(K) + Q(K^c) = 0`, the base points cancel and
  > `M(L, R) = Σ_K ±\,f_K(L)\,f_{K^c}(L')\,u^{−Q(K)} = P_{L,L'}(u)`, `P_{L,L'}(t) := Σ_K ± f_K(L)f_{K^c}(L')\,t^{−Q(K)} ∈ F[t, t^{−1}]`,
  
  a Laurent polynomial of degree at most `4` (at most `2^{s−1}` for the window of generation `s`), with coefficients the products of the children's
  coarse-field jets. `P_{L,L'}(t) = M(L, tL')` is the merge as a function of the relative rotation; its roots are the **forbidden rotations** of the
  pair, the cluster-level virtual antipodes of §F13. For the exact copy `L' = L` it is palindromic, `P(t) = P(1/t)`, and §20 is its explicit form.
- **The cascade is the Newton polygon of `P` at `t = 1`, plus the closeness of `u` to a forbidden rotation** `[P]`. Expanding at `t = 1`,
  `P(u) = Σ_kP^{(k)}(1)\,(u − 1)^k` with at most `9` Hasse coefficients `P^{(k)}(1) = Σ_K ± \binom{−Q(K)}{k}f_K(L)f_{K^c}(L')`, the charge-weighted
  merges. So `v(M) ≥ \min_k\big(v(P^{(k)}(1)) + kν_0\big)`, with equality unless the minimum is attained twice, and the polygon has at most `9` vertices:
  **the cascade through the polygon has depth at most `8` scales**, uniformly, whatever the clusters. Any excess beyond the polygon means `u − 1` sits
  on an edge, i.e. `u` is `2`-adically close to a root `r` of `P`: the excess equals the closeness `v(u − r) − ν_0` to the nearest forbidden
  rotation, in units of the scale. (With the sum over `k` the depth of the exact-copy case of §20 is recovered: there the polygon's vertices are at
  `k = 2^{1+v_2 Q}` and the charge classes are the only vertices.)
- **Galois pushes a close forbidden rotation onto all its conjugates** `[P]`. The prime above `2` is unique in every `2`-power cyclotomic field, so
  every Galois automorphism preserves the valuation. If `r ∉ F` and `v(u − r) = ν_0 + e` with `u ∈ F`, then `v(u − σr) = ν_0 + e` for every
  `F`-conjugate `σr`, hence `v(r − σr) ≥ ν_0 + e` for all `σ`: the forbidden rotations of the pair cluster together `2`-adically, the discriminant of
  the factor of `P` through `r` is divisible by `π^{d(d−1)(ν_0 + e)}`, and **a cancellation beyond the polygon is a near-degeneracy of `P`, a near
  multiple root of the forbidden-rotation polynomial**, which is a near-symmetry of the children's coarse jets `f_K(L), f_K(L')` under the turn:
  this is the precise sense in which "cancellation in every charge class is a symmetry under the level turn".
- **If the forbidden rotation is torsion, the torsion gap bounds the excess by one carry** `[P]`. If `r ∈ F` is a root of unity, `u − r` is a chord,
  `v(u − r) = 2^{v_2(Δ − Δ_r)} ≤ n` unless `u = r` (which is `P(u) = 0` exactly, the accident), so `e ≤ n/ν_0` scales: at most one carry. This is the
  "accidental ties cost at most one carry" of §F20 with its mechanism exhibited.
- **What remains, now in one sentence** `[C]`. A forbidden rotation `r ∈ F` that is *not* torsion and is `2`-adically closer to the root of unity
  `u` than a bounded number of scales. Since `P_{L,L'}(t) = M(L, tL')` is the merge of the clusters at relative rotation `t`, a non-torsion forbidden
  rotation close to a torsion `u` is a near-accident of the pair `(L, tL')` one level down; so the residual statement is exactly the induction
  hypothesis of §17 strengthened to: *the forbidden rotations of any sibling pair lie at bounded `2`-adic distance from the roots of unity, uniformly
  in `N`.* That is the form of the hypothesis that makes the renormalisation of §F20 and the budget of §17 close, and it is the statement to prove.
  **The prize is not proved.**

## 22. "Closer to": shadowing, the two repulsions, and the certificate as a paired wavefunction `[P]` / `[D]`

- **What `2`-adic closeness is in the smooth domain** `[P]`. Two angles are `2`-adically close when the binary digits of their exponents agree to
  high order, i.e. when their forward orbits under angle doubling coincide for many steps: closeness is **shadowing under the fold**, not spatial
  proximity. Antipodes are maximally close (`v(u − (−u)) = v(2) = n`) and spatially opposite; neighbours on the clock are spatially closest and
  `2`-adically farthest. So "the rotation `u` is close to a forbidden rotation `r`" (§21) means the actual relative rotation of two sibling clusters
  and a zero of their merge polynomial fold together for a long time.
- **There is no smooth tension pulling torsion toward the wall, and no smooth tension keeping it away** `[P]`. The archimedean force that governs
  how close algebraic points can come to a variety is the height (Liouville, Bogomolov–Zhang): a point of height `h` and degree `d` cannot be closer
  to a variety not containing it than `\exp(−C\,d\,h)`. Torsion points have height zero, so the smooth domain exerts no repulsion on them, and by
  Bilu's equidistribution the twins of a configuration spread uniformly along the rotation curve, arbitrarily near the wall in the archimedean sense.
  The only repulsions are `2`-adic: (i) **the torsion hard core**, distinct `2`-power roots of unity are never `2`-adically closer than `|2|`,
  `v(u − r) ≤ n`, a Pauli-like exclusion that is the torsion gap of §21; (ii) **height repulsion against non-torsion algebraic numbers**, a forbidden
  rotation `r` of height `h(r)` (the logarithmic size of the children's jets, polynomial in the cluster size) satisfies `v(u − r) ≤ C\,n\,[F:\mathbb Q]\,h(r)`,
  finite but not uniform in `N`. The electrostatics of the smooth domain, Fekete points and the equilibrium measure (§1–§5), is a field among the points
  and the holes, not between a configuration and the wall.
- **The certificate is a paired wavefunction with quasiholes** `[D]`, literature attributions to verify. The Pfaffian of the Schur kernel bordered by
  the window is, by Wick's theorem, a free-fermion correlator; the kernel `(x − y)/(x + y) = i\tan(½∠)` is the periodic (Ramond) fermion propagator
  between `x` and the antipode of `y`; the generating function `Σ_T\mathrm{Pf}(K_T)e_T = \exp(Σ_{a<b}K_{ab}e_ae_b)` is a Gaussian pairing (BCS) state with
  pairing amplitude the Schur kernel; and the Nimmo identification (§F12) with Schur `P`-functions is the BKP neutral-fermion structure. In the
  language of the fractional quantum Hall effect this is the shape of the **Moore–Read Pfaffian state**, `\mathrm{Pf}[1/(z_i − z_j)]` times a Jastrow
  factor, with the hole polynomial `x^4 + 1 = ∏_h(x − h)` the insertion of **four quasiholes at the corners of the hole square**; Schur `Q`-functions
  and the BKP hierarchy are known to appear in the expansion of Pfaffian states (to verify). The window is a truncation to five edge modes, the gauge is
  the `U(1)` of the mode charge (§20) broken by the quasiholes to the square's `\mathbb Z/4`, and the quarter-turn anti-invariance is the braiding phase
  of the quasiholes. **An accident is a zero of the many-body wavefunction at the configuration**: an off-particle zero of a paired state landing on an
  equally spaced edge lattice. The virtual antipodes of §F13 are the off-particle zeros as a function of one particle; the forbidden rotations of §21
  are the zeros of the wavefunction as a function of the relative rotation of two groups of particles; the cascade is how those zeros move as a group is
  rotated. The pigeonhole "two couples per plane" (§F45) has the numerology of the two-dimensional fusion space of four Ising quasiholes (to verify).
- **Is it easier there?** The physics supplies intuition and a literature: off-particle zeros of paired states are repelled from the particles and bound
  in pairs, their braiding is non-abelian, and their positions are studied numerically. It does not supply a proof of a Diophantine statement, and the
  question "can a vortex of the paired state sit exactly on a torsion lattice point" is as hard in that language as in ours. What it does change is
  the picture of the gauge: the two conserved charges, mode charge and the square's `\mathbb Z/4`, are exactly the two symmetries whose eigenvector
  decompositions (§20, §21) organise the cascade. **The prize is not proved.**

## 23. The `2`-adic objects reduced modulo the prize prime `[P]` / `[D]`

*`p ≡ 1 \pmod{2n}` an odd prime, `𝔭 | p` the prime of `\mathbb Z[ζ]` fixed by the deployed generator, `γ ∈ \mathbb Z` a lift of the `2n`-th root of unity
`ζ \bmod 𝔭` (so `γ^n ≡ −1`). Reduction modulo `𝔭` sends `\mathbb Z[ζ] → \mathbb F_p`, `ζ ↦ γ`.*

- **Every `2`-adic quantity is a unit modulo `p`, so the tree is invisible pointwise.** Chords `ζ^a − ζ^b`, hole factors `x^4 + 1`, the Pell vector,
  the uniformiser `π = ζ − 1`, the content `2^c`: all have norms that are powers of `2`, hence are units in `\mathbb F_p`. Distinct torsion points stay
  distinct (the reduction is étale); the holes are four ordinary points of the discrete circle with no special distance to anything; "closeness"
  has no meaning. `[P]`
- **The tree survives modulo `p` only through norms** `[P]`. `N_{\mathbb Q(ζ_{2n})/\mathbb Q}(1 − ζ^m) = 2^{ν}` with `ν = 2^{v_2(m)}` the chord's `2`-adic
  valuation. So the product of a chord over all its twins is `2^ν`, and reduced modulo `p` it is the element `2^ν ∈ \mathbb F_p`: **the `2`-adic depth of a
  chord becomes the exponent of `2` in a residue class**; a committee's energy `E(S)` becomes `2^{E(S)} \bmod p`. In particular
  `∏_{c\ \rm odd}(1 − γ^c) ≡ 2 \pmod p`: the product of the odd chords from `1` on the discrete circle is `2`.
- **Torsion modulo `p`** `[P]`. The `2`-power roots of unity of `\mathbb F_p` form the Sylow `2`-subgroup of the cyclic group `\mathbb F_p^×`, of order
  `2^{v_2(p−1)}`; the admissible horizons are `n ≤ 2^{v_2(p−1)−1}`. For the Goldilocks prime `2^{64} − 2^{32} + 1`, `v_2(p − 1) = 32`; for BabyBear
  `2^{31} − 2^{27} + 1`, `27`. The odd part of `\mathbb F_p^×` is torsion of odd order, roots of unity that are `2`-adic units and play no role in the code.
- **Twins modulo `p` are not conjugate** `[P]`. The Frobenius of `\mathbb F_p` is trivial on `μ_{2n}`, so the twins `G(ζ^c)` reduce to `n/2` unrelated
  elements of `\mathbb F_p`. An accident at one twin does not force the others, unlike in characteristic `0`. The event `p \mid N(G)` is "some twin vanishes
  modulo `𝔭`", the union of `n/2` events of heuristic probability `1/p` each; the prize's event (statement (p) of the discussion note §1) is the single
  twin at the deployed generator.
- **The quarter turn modulo `p` is a polynomial symmetry, not a field automorphism.** `G(iX) = −G(X)` survives as a polynomial identity, but the
  descent of the main draft §3, which applies `τ` as a Galois automorphism to a certificate equation, has no analogue: modulo `p` the factorisation
  `G = Q_1·τQ_1·(R + τR + 2(n_1 − 1))` can vanish through any factor, so there are more kinds of accident at `p` than in characteristic `0`.
- **The two accidents are the same sentence in two rings** `[P]`. Let `C(z) = Σ_ec_ez^e` be the integer stage-`0` polynomial. The `2`-adic accident is
  `C(ζ) = 0`, i.e. `z^n + 1 \mid C(z)` in `\mathbb Z[z]`, which by Lam–Leung is antipodal balance; the `p`-adic accident is `C(γ) ≡ 0 \pmod p`, i.e. `C`
  vanishes at a root of `z^n + 1` in `\mathbb F_p`. Over `\mathbb F_p` the roots of unity have a minimal polynomial of degree one, so there is no
  "only relation is the antipode": vanishing sums are unconstrained, the uncertainty principle fails completely, and an accident is a single linear
  condition on the integer vector `(c_e)`, a hyperplane coincidence.
- **How the `2`-adic depth appears modulo `p`** `[P]`. Writing `G = π^{v(G)}u` with `u` a `2`-adic unit, `G ≡ (γ − 1)^{v(G)}·\bar u \pmod 𝔭`, and
  `(γ − 1)^{v(G)}` is a unit of `\mathbb F_p`. So the depth does not affect divisibility by `p` directly; the residue is that of the unit `u`. The only
  coupling is the budget: `N(G) = 2^{v(G)/2}·(\text{odd part})`, the odd part is at most `‖Φ_N‖_1^{n/2}/2^{v(G)/2}` in size, and its prime factors are the
  accident primes of the configuration, at most `\big(\tfrac n2\log‖Φ_N‖_1 − \tfrac{v(G)}2\log 2\big)/\log p` of them. Since `v(G) ≥ 4N + n + E_{\min}`
  unconditionally, every configuration has an explicit upper bound on its number of accident primes.
- **Reading.** Modulo `p` the `2`-adic world flattens to units and the only memory of the tree is multiplicative, powers of `2` in `\mathbb F_p`. The
  deterministic half (no accident in characteristic `0`) and the statistical half (few accidents modulo `p`) are coupled by the product formula alone,
  and the statistical half is the question whether the odd part of the resultant is equidistributed modulo `p` over the admissible shapes. **The prize
  is not proved.**

## 24. The fundamental question of the programme `[D]`

*A synthesis, written as the author's considered view after the twenty-three sections above and the framework note.*

Every object in the programme is a feature of one dynamical system, angle doubling on the circle, the quadratic Chebyshev map. The dyadic
grid is the backward orbit of its fixed point. The hole polygon of generation `s` is the `s`-th backward image of its critical point. The chiral
class is a sheet of the iterated covering. The Galois group is the deck group. The certificate is the character of the deck group of the hole
generation, a spin character in Schur's sense, equal to the Weyl denominator when the number of points equals the window and to a genuine
character beyond. The prime `2` is the degree of the map, and that is why the tree is binary, the residue field has one nonzero element, the tower
is quadratic and the only relation among the roots is the antipode. The smooth circle is the generic fibre, where everything is simple because a
covering is a covering; the prize prime is the étale fibre, where the circle survives as a set and nothing is forced; `2` is the connected fibre,
where the circle collapses to its identity and every degeneracy that symmetry can force is forced.

The fundamental question is therefore a question about **intersections between two dynamically defined objects**: the zero set of the character of
the covering, and the backward orbit of the critical point. In the language of arithmetic dynamics it is an unlikely-intersection problem, a
dynamical Manin–Mumford statement for the squaring map in which the subvariety is itself cut out by the dynamics. The forced intersections are
known and are the symmetries of the fold: antipodal pairs, which are the fibres of one fold (the merge law), and mirror configurations, which are
the reflections of the deck group (Curie). The programme conjectures that these are the only intersections, and it needs this **uniformly in the
number of points**, at the critical dimension where the count of integer conditions equals the count of free positions, which is exactly where the
per-variety theorems of Laurent and Zhang stop.

Read from the ramified prime, the same question is this: **can degeneracies that the connected fibre forces locally at every scale accumulate into
an exact zero at a torsion point that the symmetry of the covering does not force?** Every tie in the committee sum is a symmetry of the tree at
some scale; every resolution of a tie costs the chord of that scale and is itself a symmetry statement one scale deeper; admissibility denies the
one symmetry that remains at the last scale, the level turn. The conjecture is that forced local degeneracy never sums to global exact
symmetry. That is Curie's principle made exact for one character of one covering at the torsion points of its own dynamics.

Why this is the right question and not merely a restatement: it says what the proof must use and what it may not. It may not use smooth
properties alone, because the wall exists and torsion points have no height to repel them from it (§22). It may not use the étale prime, where
nothing is forced and the question is a count (§23). It must use the connected prime, where the structure is forced and therefore countable, and it
must use the one fact torsion adds, that vanishing is antipodal balance. The theorems that fit this description already exist for a single centre
(Frenkel's proof of Chebotarev) and for a single scale (the swap law, the charge formula of §20); the question is their composition across scales,
which is the renormalisation of the covering with the cascade lemma as its only open step (§17, §20, §21). If the programme succeeds, the theorem
it proves is a uniform dynamical Manin–Mumford theorem for the simplest chaotic map, and the prize is a corollary. **The prize is not proved.**

## 25. The conjectures that prove the prize, as a dependency list `[D]` (statuses from `PRIZE_GRAPH.md`, `MASTER_PLAN_20260927.md`, this session)

**The prize** (`PRIZE_GRAPH.md` §1): both Grand Challenges of ePrint 2026/680, two-sided, at `ε^* = 2^{−128}`, every menu row. It splits into a
**safety half** (an upper bound on the number of bad lines or on the list size at `δ^*`) and an **attack half** (constructions reaching `δ^*`,
the menu, interleaving). Nothing below touches the attack half except where noted.

**Level 0. Proved ground** `[P]`. The object (a structured line is the pull-back of a horizon pencil; certificates are close codewords); the
symmetry (the deck group `μ_M`, the reflections, the mirror, the affine maps); the fold (error supports are coset unions iff the codeword is a
polynomial in `z^P`, so (Core₂) at every level gives the full structure theorem, under the twist hypothesis); the singular case `n' = 4` at
every level; the orbit principle; `(O1)` safety(3) over `\mathbb Z` (`e_3 ≠ 0` for pair-free sets).

**Level 1. The characteristic-zero core.**
- **(Core₂)** `[C]⟨0⟩`: for `M ≥ 4`, every close codeword is even; equivalently the deck group has no free orbit on any list. Decomposed by the
  stabiliser of the codeword in the dihedral group:
  - **(Refl, M)**: no close codeword with exactly one reflection, for `M ≥ 4`. **(Refl, 4)** is this note's object: the certificate
    `Φ_{n_1}(P_k) ≠ 0` for every admissible chiral `k`, every odd `n_1 ≥ 5`, every horizon. Proved for `n_1 = 5` (the chord product) and
    exhaustively at horizon `32`; open beyond.
  - **(Free)**: no free orbit, by the rung step one moved point at a time. Open.
  - **(HB)**: hole-blind certificates, no close element with a pole at the hole, `M ≥ 4`. Open.
- **(Refl, M) for all `M = 2^s`** is the parametric family `T(s, N, n)` of §F15 and §F20: alphabet `2^s + 1`, level turn `ζ_{2^s}`, holes
  `x^{2^s} = −1`. Diagonal `N = 2^s + 1` and first rung `s = 0` proved; the rest open.

**Level 2. What implies (Refl, 4), from this session** (each line implies the one above it).
- **(R′) bounded excess** `[C]`: `v(G) ≤ 4N + n + E_{\min} + κ(j) + (n − ν'_{\max})`, exact with negative slack at `n = 64, 128`. Any uniform bound
  `v(G) ≤ E_{\min} + C(d)\,n` suffices for nonvanishing (§F20, §17).
- **The cascade lemma** `[C]`: at every merge of sibling clusters the cascade of cancellations has depth bounded by the window; with it the
  self-financing budget of §17 closes and gives bounded excess. Proved for exact rotated copies (§20: depth `≤ s + 1` by the charges); the general
  sibling reduces to charge-class sums against deformation data.
- **The forbidden-rotation hypothesis** `[C]` (§21): the roots of the merge polynomial `P_{L,L'}(t) = M(L, tL')` of any sibling pair lie at bounded
  `2`-adic distance from the roots of unity, uniformly in `N`; torsion roots are handled by the torsion gap (one carry, proved); non-torsion roots
  in the coarse field are the open case. Together with the identification of the fold-covariant family and the prize family on shallow
  configurations up to a unit, and the merge law for deep pairs (§F15), this closes the renormalisation.
- **Equivalent restatements of (Refl, 4)**, useful as targets, not as reductions: the trace condition `R + τR ≠ −2(n_1 − 1)` (trace framing);
  non-reducibility, no chiral antipode-free configuration is hole-square-equivalent to three charges (§12); the four-corner trace (§13); the
  restricted uncertainty principle (§F17); the `2`-adic Rayleigh criterion (§7). The spin-character statement for the ordinary `P_{(4,3,2,1)}` is a
  cousin with the same leading structure and different deep digits (§F12 correction), not a reduction.

**Level 3. From the core to the structure theorem.** (Core₂) at every level of the tower, on twist-stable lines or stated for twists of higher
order, gives `c ∈ F[z^{M/2}]` (step 3, proved under that hypothesis). Open: **step 5**, the base of the tower (the level-2 list over the horizon
and its census in closed form, `[T]` at `n = 32`); **step 6**, all lines (a rich line is a general carrier line, proved above the count
thresholds; the sub-period layer of a general horizon pencil is within budget unless the pencil lies in an eigenspace of its stabiliser, `[C]`).

**Level 4. The statistical half, at the prize prime.** (Core₂) gives `N(G) ≠ 0`, not nonvanishing modulo `p`; Θ89 shows accidents modulo `p`
are expected (`≈ n^{n_1}/p` of them) and the prize needs a **fraction bound**, fed by the budget `v_p(N) ≤ (n\log_2‖Φ‖_1 − v_π)/\log_2 p` (§23).
- **(O2)** the uniform bound in its two parts: **(O2ℤ)** the gap theorem for augmented multisets (an `(a−1)`-gap forces periodicity up to a
  census-free defect; `[C]`, verified at conductor `16`), and **(O2𝔭)** per-line record-window equidistribution modulo `p` (`[C]`, residue `≈ 1`
  per line at the answer rung). In this note's language (O2𝔭) is the equidistribution of the odd part of the resultant modulo `p` (§18, §23).
- **(O3)** cleanness (TIV) at the named prime: no ternary vector of weight `≤ 64` in the prime ideal `(p, ζ_{256} − g)`; weight `≤ 15` certified;
  the rest a `2^{84}`-node enumeration. Finite per prime.
- **(O4)** distinctness ★ at the named prime: instant on Goldilocks, an `N_2`-certificate on BLS12-381 `r`.
- **Step 7** assembly: `\#\mathrm{Bad} ≤ B_0 + B_1`, `B_1` the counted accident budget `[C]⟨r⟩`.

**Level 5. The number.** **(O5)** the menu (`a^*(ρ)` per row, `a^* = 2^{s^*} + 1`, `ρ = 1/16` fix, `ρ = ½` hypothesis) and **(O6)** interleaving
`C^{≡m}`. Bookkeeping plus attack instantiations; open.

**Reading.** The prize is proved iff Levels 1–5 are proved. Level 1 is one mathematical theorem, Curie's principle made exact for one
covering (§24); Levels 2 are its proof plan with one open lemma; Level 3 is structure, mostly proved; Level 4 is a count fed by Level 1 through the
product formula, with one finite computation; Level 5 is bookkeeping. The single statement whose proof would move everything is the
forbidden-rotation hypothesis of §21, because it closes (Refl) at every level at once and Level 3 then follows for the whole tower.
**The prize is not proved.**

## 26. The fundamental problem, and the named conjectures that are exactly this question `[D]`

**The problem in one sentence.** *An arithmetic function built from a dynamical system, evaluated at the special points of that system,
vanishes only for structural reasons: the zeros that symmetry forces, and no others.* Here the function is the certificate, the special points
are the torsion points of the squaring map, the structural zeros are the merge and mirror families, and the demand is uniformity in the number
of points. Every framework of this note touched this one sentence because the sentence is the common form of several of the central conjectures of
mathematics. The same question, in five languages, each exact:

- **Diophantine geometry: Lang's conjecture (Laurent's theorem) for the certificate hypersurface, uniformly in the dimension.** Torsion points on
  `V(G_N) ⊂ \mathbb G_m^N` lie on finitely many torsion cosets contained in `V(G_N)`; the structural cosets are the merge and mirror families; the
  statement that there are no others, *for every `N` at once*, is a uniform Manin–Mumford statement in a family of growing dimension, the
  Zilber–Pink frontier. For fixed `N` this is a theorem (Laurent); the prize lives where the number of points is comparable to the horizon, which is
  the critical dimension where the per-variety theorems stop (§24, §F19).
- **Arithmetic dynamics: dynamical Manin–Mumford (Zhang) for `z ↦ z^2`.** The preperiodic points of the squaring map are the roots of unity; the
  subvariety is cut out by the character of the covering with the critical fibre as holes; the conjecture is that preperiodic points lie on it only
  along the dynamically forced loci. Baker–DeMarco-type unlikely intersections are the proved cases for pairs of maps; ours is one map and a
  subvariety defined by the map itself.
- **Harmonic analysis: Chebotarev at composite order (Tao's problem).** At prime order every minor of the DFT matrix is nonzero and the uncertainty
  principle is sharp; at composite, in particular `2`-power, order the classification of vanishing minors is open. (Core₂) is the nonvanishing of one
  specific linear combination of `5 × 5` minors with chiral rows (§F14, §9), the restricted uncertainty principle of §F17.
- **Polynomials: cyclotomic factors of structured integer polynomials (Schinzel, Filaseta, Mann).** The shape polynomial `g_K(z) = Φ(z^{k_1}, …, z^{k_N})`
  is divisible by `z^n + 1 = Φ_{2n}(z)` exactly at an accident. Mann's and Schinzel's theorems bound cyclotomic factors by the *number of terms*, useless
  here (about `9^N` terms); the lever is the composition structure, and the question "when does a composition `Φ∘(z^{k})` acquire a `2`-power cyclotomic
  factor" is the problem in its most elementary polynomial form (§F1, §14).
- **`L`-functions: a nonvanishing theorem for special values, in the shape of Chowla, the Siegel zero, and Birch–Swinnerton-Dyer.** The odd-harmonic
  generating function of a configuration is the ratio `ζ_X(z)/ζ_X(−z)` of its Artin–Mazur zeta function (§8); the Pell ratios are its values at the
  eighth roots of unity, the exponentials of the twisted series `Σ_{k\ \rm odd}χ_8(k)p_k(X)/k` and its `χ_{−8}` partner (§12), special values at `s = 1`
  of twisted zeta functions of the configuration; and the certificate is a finite Pfaffian in the Taylor coefficients of the same function (§6, §8).
  **The certificate vanishes exactly when a close codeword exists**: a special value vanishing exactly when an arithmetic object exists, which is the
  shape of Birch–Swinnerton-Dyer, and the conjecture that it never vanishes beyond the forced solutions is the shape of Chowla's nonvanishing of
  `L(1, χ)` and of the absence of Siegel zeros. Gross–Zagier, special values against heights of special points, is the shape of the product-formula
  budget that ties the `2`-adic depth to the norm (§18).

**Which of these is "Riemann-hypothesis style".** Two of them, in two senses. (i) *Zero-free region:* the Riemann hypothesis asserts a function has
no zeros off a locus; the **Lee–Yang theorem** is its statistical-mechanics form (zeros of the Ising partition function lie on the unit circle),
**Heilmann–Lieb** its matching form (zeros of the matching polynomial are real), and the certificate is a matching (Pfaffian) partition function of
free fermions (§F12, §22). The exact analogue here is a **`2`-adic half-plane property**: the certificate has no zeros when all points lie in the chiral
`2`-adic ball, as Lee–Yang polynomials have none when all variables lie in a half-plane. Borcea–Brändén's theory of stable polynomials is the
archimedean machinery for such statements; its `2`-adic counterpart is the ultrametric dominance of §17. (ii) *Nonvanishing of a special value:*
the `L`-function form above, with the configuration's zeta function in the role of `L(s, χ)` and the hole corners in the role of the central point.

**The honest comparison.** These conjectures are not analogies but the same statement in different categories, with one difference each: Lang is
proved per variety but not uniformly; dynamical Manin–Mumford is proved for pairs of maps but not for a map against its own character; Chebotarev
is proved at primes but not at `2`-powers; Schinzel bounds by terms, not by composition; BSD and Chowla are about global `L`-functions, ours is a
finite one whose "analytic continuation" is the `2`-adic tower. The programme's theorem, if proved, would be the first case of each of these in its
missing direction, for the simplest possible instance: the squaring map, the multiplicative group, the prime `2`. **The prize is not proved.**

## 27. How the prize prime cuts the `2`-adic structure, geometrically `[P]` classical / `[D]`

*`K = \mathbb Q(ζ_{2n})`, degree `n` over `\mathbb Q`; `Λ = \mathbb Z[ζ]` the lattice of algebraic integers; `G ∈ Λ` the certificate.*

- **The ambient space is `n`-dimensional, and the lattice sits in it diagonally.** The Minkowski embedding sends `Λ` into `K ⊗ \mathbb R ≅ \mathbb R^n`
  with coordinates the `n/2` complex twins `G(ζ^c)`; the certificate is a *short* vector there, of length at most `‖Φ_N‖_1\sqrt n`. The same lattice
  embeds in every completion, and the Chinese remainder theorem is the statement that these embeddings are in general position.
- **The `2`-adic structure is a flag, not a plane.** There is one prime above `2`, so `K ⊗ \mathbb Q_2 = K_2` is a single field, a disc of nested balls
  with no coordinates. In the lattice this is the chain of full-rank sublattices `Λ ⊃ πΛ ⊃ π^2Λ ⊃ …`, each of index `2` in the previous one
  (`Λ/π = \mathbb F_2`), generated by one linear map, multiplication by `π = ζ − 1`, which in twin coordinates is the rotation–dilation
  `\mathrm{diag}_c(ζ^c − 1)` of determinant `N(π) = 2`. The `2`-adic depth of `G` is how deep in this flag it lies. The Galois group preserves every
  member of the flag and acts trivially on every graded piece `π^kΛ/π^{k+1}Λ ≅ \mathbb F_2`: at `2` the Galois group is **unipotent**, the ramification
  filtration, the tree.
- **The `p`-adic structure is `n` hyperplanes, one per twin.** For `p ≡ 1 \pmod{2n}` the prime splits completely, `K ⊗ \mathbb Q_p = ∏_{c}\mathbb Q_p`, a
  product of `n` lines indexed by the Galois group, which is also what indexes the twins: `𝔭_c = σ_c(𝔭_1)`. The condition `G ∈ 𝔭_c` is "the `c`-th
  `p`-adic coordinate is divisible by `p`": a **coordinate hyperplane** of index `p`. The `n` hyperplanes are independent and intersect in `pΛ`. The
  Galois group permutes the coordinates: at `p` it is **semisimple**, diagonalised, the Frobenius-twins.
- **How they cut each other: transversally and uniformly.** `π` and `𝔭_c` are coprime, so `𝔭_c ∩ π^kΛ = 𝔭_cπ^kΛ` has index `p` in `π^kΛ` for every `k`:
  **every ball of the `2`-adic flag is sliced by every `p`-adic hyperplane in the same proportion `1/p`.** Knowing the depth of `G` in the flag says
  nothing about which hyperplanes it lies on, and conversely, except through one global constraint.
- **The constraint is the geometry of numbers.** A vector of Euclidean length `ℓ` lies in a sublattice of covolume `V` only if `V ≲ ℓ^n` (Minkowski,
  Hermite). The flag member `π^vΛ` has covolume `2^v` times that of `Λ`, and each hyperplane multiplies the covolume by `p`. So
  `2^{v(G)}·p^{\#\{\text{hyperplanes containing } G\}} ≲ ‖Φ_N‖_1^n n^{n/2}`: the product-formula budget of §18 and §23 is Minkowski's theorem for the
  certificate vector. Depth in the flag and membership of `p`-hyperplanes draw on one covolume.
- **The same picture in the coefficient lattice of the wound counts** (`\mathbb Z^n` in the basis `ζ^e`). The flag is the sequence of congruences
  `Σ_ec_e\binom ej ≡ 0 \pmod{2^{⌈(k−j)/n⌉}}` on the binomial moments: the rows of the Pascal matrix, triangular, mod powers of `2` (§F3). The `p`-adic
  cut is the single congruence `Σ_ec_eγ^{c'e} ≡ 0 \pmod p`: one Vandermonde row mod `p`. Pascal rows against a Vandermonde row, unipotent against
  semisimple, in the same `\mathbb Z^n`.
- **The structural reason the two primes do not see each other.** In the language of Weil–Deligne representations one would ask how the semisimple
  Frobenius at `p` distributes over the graded pieces of the unipotent monodromy filtration at `2` (the weight–monodromy picture). Here every graded
  piece is `\mathbb F_2`, which has one nonzero element, so Frobenius acts trivially on all of them: the flag carries no eigenvalue information and the
  eigenvalues carry no depth information. That degeneration is the residue field `\mathbb F_2` once more, and it is why the deterministic half (depth in
  the flag) and the statistical half (which hyperplanes) are coupled only by the covolume. **The prize is not proved.**

## 28. The fold as the source of the duality, the snapshot at the prize prime, and where the prize parameters sit `[P]` classical / `[D]`

**How the fold causes the duality** `[P]`. The duality is Pontryagin's (Cartier's for the group scheme): the circle of roots of unity against
the lattice of frequencies. The fold is the one endomorphism that is its own dual. On the circle it is the squaring `ζ ↦ ζ²`, the Frobenius
at `2`; on the frequency lattice it is doubling `e ↦ 2e`, the shift of the binary digits (the Verschiebung side), and the two compose to
multiplication by `2`, one turn of the depth helix (framework §22): a fold followed by a digit shift is one carry. Its kernel on the circle
is the half turn, the antipodal pair, which by Rédei–de Bruijn–Schoenberg is the only relation among `2`-power roots of unity (framework
§24); its cokernel on the frequencies is the parity of the index, the even/odd split. Kernel and cokernel are exchanged by the duality:
the exact sequence "even frequencies inside all frequencies, quotient the parity" is dual to "half turn inside the circle, quotient the
half circle". Decimation in time (keep the even samples, the subfield tower, the tree induction) and decimation in frequency (identify
`e` with `e + n`, the aliasing, the quotient flag) are the two sides of this one sequence, and the Cooley–Tukey factorisation of the
transform exists because the fold filters the group. In characteristic `2` the fold is a ring homomorphism (Frobenius), which is why the
Pascal matrix modulo `2` is a tensor product of identical butterflies with no twiddles; in characteristic `p` it is only a group
homomorphism, which is why the fold at the prize prime needs a unit twiddle, the random combination of the even and odd parts. The two
faces of the shift operator, unipotent at `2` (Pascal) and semisimple at `p` (Vandermonde), are its Jordan decomposition (framework §21).

**How it connects `2` and `p`** `[P]` / `[D]`. The same fold acts at both places: at `2` as a shear whose second output is divided by the
chord (depth is created), at `p` as a rotation with a unit twiddle (nothing is created, Parseval holds). The Frobenius at `2` is the fold
and is time; the Frobenius at `p` is `ζ ↦ ζ^p = ζ`, the identity on the circle: the prize prime is a stationary observer, time frozen, a
snapshot. The prime's own position on the helix is `v_2(p − 1)`: it splits completely exactly that many levels up the tower (framework
§22), so the horizon must satisfy `2n | p − 1`; the sampling budget is bounded by the `2`-adic depth of the quantisation budget, which is
the FFT-friendliness of the field. The only quantitative coupling is the product formula, read as follows: the norm of the certificate is
the product of its snapshots over all `n` sampling phases (the twins), and it equals a power of `2` fixed by the depth times an odd
integer. A snapshot that vanishes modulo `p` at some phase contributes a factor `p` to the odd part, so the number of vanishing phases is
at most the leftover budget, archimedean size to the `n` divided by the depth's power of two, measured in units of `log p`. The deeper the
certificate `2`-adically, the smoother and more degenerate the wave, the fewer phases at which its snapshot can vanish. Depth is spent at
`2`, the remainder is available at `p`, the archimedean size is the total (§27). Chebotarev places the prime's Frobenius class, i.e. the
sampling phase, uniformly; the prize prime is chosen in the trivial class so that every phase is available.

**The snapshot** `[P]` classical. The smooth domain is the continuous circle (all levels at once: the solenoid). The configuration's wave is
a trigonometric polynomial with the points as its frequencies. Sampling it at `2n` equally spaced points restricts it to the `2n`-th roots
of unity, and the sampling theorem (Nyquist–Shannon, Poisson summation) says what this does: frequencies above the horizon fold back onto
frequencies below it, the aliasing, and the sampled coefficients are the Poisson sums along the fibres, here twisted by the half-turn
sign, which are exactly the wound counts of framework §21. The fold is aliasing; the `2`-adic structure arises because the sampling rate is
a power of two, so the aliasing is radix-2 and the dual filtration is the `2`-adic one. The prize prime is the second budget: each sample is
a residue, so the field size is the number of distinguishable amplitudes, the quantisation, and the twins are the choice of sampling
phase. Two budgets, two kinds of accident: aliasing accidents are frequency collisions under the fold (`2`-adic); quantisation accidents
are two distinct smooth values indistinguishable modulo `p`, the hyperplane coincidences of §27 (`p`-adic). Over a finite field this
dictionary is the theory of Reed–Solomon codes: a codeword is a sampled band-limited signal, the rate is the bandwidth fraction (the
oversampling factor is its inverse), interpolation is reconstruction, and the fundamental theorem of algebra (Schwartz–Zippel) is the
statement that a nonzero band-limited signal vanishes on at most degree-many samples; the number-theoretic transform is the DFT over
the `2`-adic subgroup of the field.

**Where the prize parameters sit** `[D]` (named, not valued). The field: the quantisation budget and the number of sampling phases; its
`2`-adic depth caps the horizon. The domain size, a power of two: the sampling budget, the horizon `2n`, the depth of fold time. The
rate: the fraction of the circle's harmonics a codeword may occupy, the band limit. The proximity parameter: the fraction of corrupted
samples, with the classical thresholds (unique decoding, Johnson, capacity) as the regimes. The folding factor two and the number of
rounds: the radix and the length of fold time, the rounds being the logarithm of the domain. The folding challenge: the unit twiddle at
`p`, a random `p`-adic unit combining even and odd parts; the bad challenges are `p`-accidents. The repetitions and the list size:
statistical confidence and the number of codewords a corrupted snapshot can be close to. The programme's division of labour (§25)
follows: the core statement is the smooth-domain fact that the certificate is a nonzero algebraic integer (no accidents at infinity,
framework §22: linear growth of the valuation in the level); its `2`-adic depth is the part of the budget the fold has already spent; the
snapshot at the prize prime can vanish at no more phases than the leftover budget allows, which is the statistical half (O2)–(O4). A
proximity gap, in these words, is the statement that the accidents created by truncation to the two budgets are rare, in proportion to the
leftover budget over the field size. **The prize is not proved.**

## 29. The modular lattice proof of the budget, and why it stops where it stops `[P]` / `[M]` scratch run / `[D]`

**The modular lattice.** The lattice in question is the lattice of ideals (sublattices) of `Z[ζ]`, which is distributive, hence modular:
for ideals `A ⊆ C`, `A + (B ∩ C) = (A + B) ∩ C`, and the index law `[L : A ∩ B]·[L : A + B] = [L : A]·[L : B]`. Two chains sit in it: the `2`-adic
flag `L ⊃ πL ⊃ π²L ⊃ …`, a chain of index two at each step with all maximal chains between `L` and `2L = π^n L` of the same length `n`
(Jordan–Dedekind), and the `n` prize-prime hyperplanes `𝔭_j`, each of index `p`. The chains are complementary: `π^k L + 𝔭_j = L` (Chinese
remainder), so the index law gives `[L : π^k L ∩ ⋂_{j∈J} 𝔭_j] = 2^k·p^{|J|}`. The chord-product basis of framework §21 is a basis of `L`
adapted to the flag (`t^{(j)} ∈ π^j L`, and `π^k L = {Σ s_j t^{(j)} : j + n·v_2(s_j) ≥ k}`): it diagonalises the `2`-adic chain exactly as the
twins' eigenbasis diagonalises the `p`-adic one; the two bases are incompatible, one over `Z`, the other only over `Z_p`.

**The ambient lattice is orthogonal.** Under the trace form `⟨x, y⟩ = Tr(x ȳ)`, the frequency basis is orthogonal with `⟨ζ^e, ζ^e⟩ = n`
(`Tr(ζ^m) = 0` for `m ≢ 0 mod n`), so `L ≅ √n·Z^n`: this is the unitarity of the DFT as a lattice statement, and `‖G‖² = n·Σ_e c_e²`
for integer wound counts `c_e`.

**The budget theorem** `[P]`. For `G ≠ 0` in `L` with wound counts `c_e`, and `J` the set of twins at which `G` vanishes modulo `p`,

`v(G) + |J|·log_2 p ≤ log_2 |N(G)| ≤ (n/2)·log_2 ( Σ_e c_e² ) ≤ n·log_2 ‖Φ_N‖_1`,

with equality in the middle step iff all Galois conjugates of `G` have the same absolute value (`G` spectrally flat). *Proof.* `N(G)` is a
nonzero integer divisible by `2^{v(G)}` and by `p^{|J|}`; `|N(G)| = ∏_m |σ_m G|` and the arithmetic–geometric mean inequality with
`Σ_m |σ_m G|² = ‖G‖² = n Σ c_e²` (Parseval) gives the middle bound; the aliasing is a signed sum of the coefficients of `Φ_N`, so
`Σ_e |c_e| ≤ ‖Φ_N‖_1`. Exactly, `v(G) = log_2 |N(G)| − log_2 (odd part of N(G))`: the depth is the sum of the log-sizes of `G` over its
Galois orbit minus the odd part of its norm, the product formula written out.

**What it proves** `[P]`. The excess bound with a weak constant: `v(G) ≤ n·log_2 ‖Φ_N‖_1` for every admissible configuration at every
horizon, linear in the horizon with a constant depending on `N` alone (the log of the `ℓ¹` size of the universal polynomial). This is
uniform in the horizon but not in `N`, and the constant is far from the energy: the target `n + 4N + E_min + c` has an `N`-independent
coefficient of `n` (the energy of a five-point committee is at most a few horizons), while `log_2 ‖Φ_N‖_1` grows with `N`. It also proves
the phase count: the number of sampling phases at which the snapshot vanishes is at most `[(n/2) log_2 Σ c_e² − v(G)] / log_2 p`.

**Measured slack** `[M]` (scratch run, levels `32` and `64`, five and seven points, nine configurations). The budget `(n/2) log_2 Σ c_e²`
exceeds `v(G)` by a factor between about two and six. Both slacks are large: the flatness gap (budget minus `log_2 |N(G)|`) ranges from
about forty to several hundred, and the odd part of the norm from zero to about `270` in `log_2`. The wound counts themselves grow with the
configuration (largest entries from tens to tens of thousands), so `Σ c_e²` is not small. One five-point configuration at level `32`
(`17, 25, 33, 45, 53`, reflection-symmetric about its centre) has `N(G) = ±2^{v(G)}` exactly: its certificate is a unit times a power of
the uniformiser, so it vanishes at no phase modulo any odd prime; whether reflection symmetry forces this is not examined.

**Why lattice methods stop here** `[D]`. Theta series refine the count: the number of vectors of `π^k L` in a ball is the coefficient of a
modular form of weight `n/2`, main term volume over covolume, cusp part bounded by Deligne. But the certificates form a thin algebraic
family inside the ball, not an equidistributed set, so counting lattice points can at best reproduce the Minkowski threshold, which is the
budget above. Sharpening to the energy needs the two slacks: the flatness gap is a statement about the archimedean sizes of `G` over the
Galois orbit (the certificate at the rotated configurations), the odd part about the primes dividing the norm. Neither is a `2`-adic
statement, and the `2`-adic depth they bound is the one thing the modular lattice sees only through the covolume. The uniform-in-`N`
bound must come from the `2`-adic side itself (framework §§VII, IX): the lattice proof fixes the shape, linear in the horizon with a
constant, and the missing theorem is the identification of that constant with the energy. **The prize is not proved.**

## 30. The modular-lattice framing: what the fundamental theorem should say in the hard case `[P]` classical / `[D]` / `[C]`

**The lattice is Dedekind's own.** Dedekind introduced modular lattices ("dual groups", 1897) for the ideals and modules of a number
field: the lattice of submodules of a module is modular, `a ∨ (x ∧ b) = (a ∨ x) ∧ b` for `a ≤ b`. Our lattice is the lattice of
sublattices (ideals) of `Z[ζ]`; it is distributive, hence modular, self-dual (the modular law is its own dual), and graded with rank
`ρ(A) = log_2 [L : A]`, which satisfies the modular rank identity `ρ(A) + ρ(B) = ρ(A + B) + ρ(A ∩ B)`. In this lattice depth is a rank: `π^k L`
has rank `k`, and the depth of a vector is the rank of the smallest flag member containing it. Three classical facts become three
properties the user named:
- *dual*: the diamond isomorphism `[A ∩ B, B] ≅ [A, A + B]` via `X ↦ X + A` and `Y ↦ Y ∩ B` is the second isomorphism theorem,
  `(A + B)/A ≅ B/(A ∩ B)`: what `B` contributes beyond its overlap with `A` is exactly what the sum has beyond `A`; the Pontryagin
  self-duality of the fold (§28) is this isomorphism for the pair (even frequencies, half turn);
- *flat*: the rank identity has no correction term, so depth is inclusion–exclusion exact on sublattices; the two chains, the `2`-adic
  flag and the prize-prime hyperplanes, are complements (`π^k L + 𝔭_j = L`), and the index law `[L : π^k L ∩ ⋂𝔭_j] = 2^k p^{|J|}` is the
  budget of §29;
- *normal / continuous*: every maximal chain between `L` and `2L = π^n L` has length `n` (the graded property), each step a copy of `F_2`
  (§27), so the fold network's output does not depend on the order of folds: decimation in time and in frequency agree, which is
  Theorem A read as the Jordan–Dedekind chain condition; Dilworth's theorem (as many join-irreducibles as meet-irreducibles) is the
  symmetry of the flag under reversal, atoms against coatoms.

**Where the pentagon is.** The forbidden sublattice of modularity is the pentagon `N_5`: two chains between the same two elements of
different lengths, a shortcut. The lattice of sublattices has none. The accident lives one level finer, in the lattice of elements: two
shallow vectors `x`, `y` whose rank-two sublattice `Zx + Zy` contains a deep vector `x + y`. Modularity of the sublattice lattice says
exactly how this can happen: the image of `Zx + Zy` in `L / π^k L` has rank one, i.e. `x ≡ u·y` modulo `π^k` for a unit `u`; when `y` is the
image of `x` under a symmetry (`y = τx`), this is `x/τx ≡ 1` modulo `π^k`, approximate invariance. So the hard case is not a failure of
modularity; it is a modular pair in the sublattice lattice hiding a near-dependence of two elements. The torsion gap (no root of unity
within one turn of `1` except the half turn) is the statement that *exact* symmetry is detected within one turn.

**The hard case made exact** `[P]` for single ratios / `[D]` for products. The ratio of two tied committee terms is a product of ratios of
chords of equal valuation, each a cyclotomic unit. A single ratio is at an exact tree distance from `1`:

`v( (ζ^a − 1)/(ζ^b − 1) − 1 ) = v( (ζ^a − ζ^b)/(ζ^b − 1) ) = 2^{v_2(a − b)} − 2^{v_2 a}`  (for `v_2 a = v_2 b`),

smooth and symmetric, read off the tree. The accident is a *product* of such units `u = ∏ u_i^{b_i}` (bounded exponents, boundedly many
factors) lying close to `−1`: `v(u + 1)` large. Since `log(−1) = 0` in the `2`-adic logarithm, this is a linear form `Σ b_i log u_i` in `2`-adic
logarithms of cyclotomic units being small. In the smooth domain (framework §VII) each `u_i` is a unit power series
`((1 + T)^{a_i} − 1)/((1 + T)^{b_i} − 1)` of the Iwasawa algebra, holomorphic and nonvanishing on the open disc (numerator and
denominator share the same torsion zeros), and `u + 1` has a Weierstrass content and degree: the cancellation depth at level `n` is
`μ(u + 1)·n + λ(u + 1)` for large `n`, turns plus angle. Modulo `2` the ratios are Frobenius powers of odd chords,
`(h_{a'}/h_{b'})^{2^j}` with `h_u = (1 + T)^u − 1 = ∏_{d | u} Φ_d(1 + T)`, so `μ(u + 1) ≥ 1` iff the odd parts of the beat lags satisfy a
balanced divisibility coincidence (a condition in the divisor lattice, which is distributive): a content accident of a tie is an
arithmetic coincidence among odd parts, i.e. in the symmetry direction of §23, and `λ(u + 1)` counts the points of the disc where the
unit product takes the value `−1`. This is the forbidden-rotation hypothesis (§21) in the language of cyclotomic units: *products of
boundedly many chord ratios do not approach `−1` beyond one turn plus a constant.* Baker–Yu gives a bound of this shape but with a
dependence on the degree `n` far too weak; the cyclotomic structure (Coleman power series, the Iwasawa main conjecture for cyclotomic
units, Ferrero–Washington for the content) is the smooth-domain tool whose uniform version is needed.

**The fundamental theorem, as the user framed it** `[C]`, with what is proved marked. *In the hard case, a tie between the two channels of
the fold (or between two committees), the smooth domain stays what it is: the pair of channels is a modular pair with respect to the
flag, so depth remains a rank (graded, path-independent), the fold remains self-dual (the diamond isomorphism between the detail channel
beyond the overlap and the sum beyond the approximation), Galois-symmetric (rank is Galois-invariant), continuous in the level (linear
growth of the depth at infinity) and flat (the rank identity without correction).* Proved: modularity, self-duality and the rank identity
for the sublattice lattice (Dedekind); the Jordan–Dedekind form of Theorem A; Galois invariance of depth; linear growth at infinity
(Weierstrass, framework §VII); the exact tree distance of a single chord ratio from `1`. Open: that the pair of channels is modular in the
finer lattice of elements, i.e. that the unit ratio of tied terms is not deep near `−1`, which is the forbidden-rotation hypothesis. The
modular-lattice framing does not prove it, but it says precisely what kind of object violates it (a cyclotomic unit near `−1`, a
pentagon of elements) and precisely which smooth-domain theory governs that object (Coleman–Iwasawa). **The prize is not proved.**

## 31. `e`, `2`, `p`: one accident formula at three places `[P]` classical / `[D]`

**The observation.** At the archimedean place the base is `e`: the exponential `e^{iφ}`, the natural logarithm, Stirling's `(N/e)^N`. At the
`2`-adic place the base is `2`: one turn of the helix, the base of the digits, `log_2` is depth. At the prize prime the base is `p`: one
snapshot, `log_p` counts phases. Each place has an exponential, an Euler identity, a kernel (its periodicity accidents), a truncation
theorem (its finite-budget accidents) and a zero-counting formula, and the three zero-counting formulas are glued into one identity by
the product formula. That identity is the formula asked for.

**The dictionary.**
| | archimedean, base `e` | `2`-adic, base `2` | prize prime, base `p` |
|---|---|---|---|
| exponential | `e^{iφ} = Σ (iφ)^m/m!` | `(1 + π)^k = Σ C(k, m) π^m` (Mahler; Pascal for `1/m!`) | `ω^k` on the twins; Teichmüller lift |
| Euler's identity | `e^{iπ} + 1 = 0` | `(1 + π)^n + 1 = 0` (Eisenstein, the helix pitch) | `ω^n + 1 ≡ 0` (the twins are the roots of `x^n = −1`) |
| the natural series equals | `e = Σ 1/m!` | `−1 = Σ 2^m` (the fold unit; all octaves summed) | `0 = Σ_{a ∈ F_p} a` (all residues summed) |
| kernel of the exponential | `2πZ` | `2nZ` at horizon `2n`; **`0` at infinite level** | `(p − 1)Z` (Fermat): every unit is torsion |
| truncation accidents | zeros of `Σ_{m ≤ N} z^m/m!` on the Szegő curve `|z e^{1−z}| = 1` at radius `~N/e` | zeros of the Iwasawa element on the shell `v = 1/n` (Kapranov: a Newton-polygon slope `−1/n`) | phases at which the snapshot vanishes |
| zero counting | Jensen: `log|f(0)| = Σ_α log(r/|α|) + mean of log|f| on the circle` | Newton polygon / Weierstrass–Strassmann: `v(f(x)) = min_m (v(f_m) + m·v(x))` off the shells, zeros at the corners | Lagrange / Schwartz–Zippel: vanishing phases `≤ v_p(N(G))` |

**The one formula.** For the certificate `G ≠ 0`, Jensen's formula summed over the Galois orbit at the archimedean place, the depth at `2`,
and the vanishing count at `p` are the three local terms of the product formula:

`Σ_{m odd} log |σ_m G| = v(G)·log 2 + #(vanishing phases)·log p + (other primes)`,

i.e. (toolkit §29) `log_2 |N(G)| = v(G) + log_2 (odd part)`. The left side is the archimedean Jensen count (the size of `G` over its Galois
orbit, the base `e`), the first term on the right is the `2`-adic Jensen count (the depth, the base `2`), the second is the `p`-adic Jensen
count (the base `p`). Replacing `e` by `2` and by `p` in "the accident formula" is replacing the natural logarithm by `log_2` and `log_p`
in Jensen's formula; the product formula says the three counts are one count.

**Where the thesis sits in the table** `[D]`. The row "kernel of the exponential" is the thesis "fine at infinity, accidents when
truncated": at infinite level the `2`-adic exponential `k ↦ (1 + T)^k` on `Z_2` has trivial kernel (no periodicity, no aliasing, no
accident), at horizon `2n` its kernel is `2nZ` (aliasing), and at `p` the kernel is forced by Fermat (everything is torsion, the snapshot).
The row "truncation accidents" is the same thesis for a function: `e^z` has no zeros, its truncation at budget `N` has `N` zeros, all near
a curve at the scale set by the budget; the Iwasawa element has its zeros distributed over shells, and only the shell at the scale set by
the horizon can produce an accident at that horizon (framework §27). Szegő's curve is the archimedean shell.

**The exponential-sum reading** `[D]`. `ζ(s) = Σ_n e^{−s·log n}` is an exponential sum over the logarithms of the integers; the certificate
`G = Σ_w a_w ζ^w` is an exponential sum over the windings, with `ζ = 1 + π` in the role of `e^{−s}` and the windings in the role of `log n`
(framework §22). The zeros of the first are the famous accidents of `e`; the accidents of the second are the zeros of `F_k`. The
Riemann hypothesis places the zeros of `ζ` on one line; the `2`-adic counterpart places the zeros of `F_k` on the shells given by the
corners of its Newton polygon, and the uniform core statement says the shell at the horizon carries none at the torsion point. The
Kubota–Leopoldt `2`-adic `L`-function is the literal replacement of `e` by `2` in `ζ`, its Weierstrass degree `λ` is its count of
accidents, and Ferrero–Washington (`μ = 0`) is the statement that it has no content accident; this is the model theorem named in §25.
**The prize is not proved.**

## 32. The prize parameters on the framework `[P]` / `[D]` readings / `[C]`

**What is clear at infinity, and what is not.** Proved at infinite level (framework §§22–42): for a fixed solenoid configuration the
certificate's depth grows linearly in the level with slope the universal content (Weierstrass); the exponential `k ↦ (1 + T)^k` has
trivial kernel, so there is no aliasing and no accident at infinite level; the energy is a count of torsion zeros; the certificate is the
fold-trace of the Pell product, the difference of the two diagonals of the hole square, quarter-turn odd and vanishing on quarter-turn
symmetric configurations; the digit-fold identity reads its depth from the first broken digit pair; the only relation among power-of-two
roots of unity is the antipodal one. Not proved: the uniform bound on the order (the first broken pair against the energy), equivalently
the mirror relation's leading cancellation and the forbidden-rotation hypothesis. That is the single statement the parameters below are
truncating.

**The Grand Challenge constants** (PRIZE_GRAPH §1): two-sided MCA and List at `ε* = 2^{−128}`, degree `k ≤ 2^{40}`, `|𝔽| < 2^{256}`, rate
`ρ ∈ {1/2, 1/4, 1/8, 1/16}`; answer point `δ* = 1 − ρ − a*/n`, `a* = 2^{s*} + 1`, `s* = ⌈log_2(c·n/A)⌉`, `c = log_2 3 / 2`, `A = log_2(ε*|𝔽|)`.
Fields (`linter/stark_lint.py`): KoalaBear `2^{31} − 2^{24} + 1` (`v_2(p−1) = 24`, line field `p^6`), BabyBear `2^{31} − 2^{27} + 1` (`27`, `p^6`),
Goldilocks `2^{64} − 2^{32} + 1` (`32`, `p^2`), Mersenne-31 `2^{31} − 1` (`v_2(p−1) = 1`, `p^4`); the admissible 255-bit prime of (O3) has
`256 | p − 1` (BLS12-381 `r`, `v_2(r−1) = 32`).

**The dictionary, with the values.**
| prize parameter | framework object | value and reading |
|---|---|---|
| `A = log_2(ε*|𝔽|)` | the leftover budget of §§28–29: `log_2` of the number of phases a snapshot may vanish at | at `|𝔽| = 2^{256}`: `A = 128` bits |
| conductor of (O3), (IB) | the horizon of the core, `2n = 256`, `n = 128`, `M = 7` | **the horizon in digits equals the budget in bits**, `n = A`; the depth helix of the core has pitch `128`; our level-`128` harnesses run at the prize's conductor |
| `v_2(p − 1)` | the prime's own depth on the helix (§22): the number of ticks it splits completely | KoalaBear `24`, BabyBear `27`, Goldilocks and BLS `r` `32`: all `≥ 8`, so the conductor-`256` twins exist in `𝔽_p`; Mersenne-31: `1`, no twins in `𝔽_p` |
| Mersenne-31's circle | the fold plane's unit circle `A² − dB² = 1` with `d = −1` (framework §41), the norm-one group of `𝔽_{p²}/𝔽_p` of order `p + 1 = 2^{31}` | the circle STARK *is* the fold plane; its fold `(x, y) ↦ (x² − y², 2xy)` is the double-angle map of framework §38 |
| `log_2 p`, line field `p^{ext}` | quantisation per sample; the unit twiddle at `p` is drawn from the line field | `p^6 ≈ 2^{186}` (KoalaBear), `p^2 = 2^{128}` (Goldilocks), `p^4 ≈ 2^{124}` (M31) |
| `ε* = 2^{−128}` | accident probability: `#vanishing phases / |𝔽| ≤ ε*` ⟺ `log_2 #phases ≤ A` | the snapshot may waste at most `A` bits on accidents |
| (O3) floor "weight `≤ 15` certified by Minkowski" | the budget theorem of §29 on the `p`-adic hyperplane: a ternary vector of weight `w` in the prime ideal of conductor `256` has `128·w = ‖x‖² ≥ 128·|N(x)|^{1/64} ≥ 128·p^{1/64}` | `p^{1/64} ≈ 2^{255/64} ≈ 15.8`, so `w ≥ 16`: **the (O3) floor is the budget theorem**; the gap to weight `64` (Gaussian `λ_1² ≈ 118`) is the SVP computation of cost `2^{84}`, exactly where §29 said lattice methods stop |
| `ρ`, `1 − ρ`, `(1 − ρ)/3`, `1 − √ρ` | band limit, capacity, the Lean-proved deep regime, the Lean-proved Johnson regime | the amber band `[Johnson, capacity)` is the open kernel |
| `a* = 2^{s*} + 1` | the excess over capacity at the answer point: a power of two plus one | **one carry plus one digit**: the statistical half's answer has the shape of the excess bound (one carry) in the number of agreements; `s* = ⌈log_2(cn/A)⌉` ties it to the budget |
| `log_2 n ∈ [21, 24]` (FRI domain) | the length of fold time; the core's `M + 1 = 8` ticks are the last eight | the first `13`–`16` folds are far above the budget; the certificate's digits are counted against the `128`-bit budget in the last `8` ticks, conductor `256` |
| `k ≤ 2^{40}` | the degree, the number of frequencies a codeword may occupy | the band-limited signal of §28 |
| (IB) at conductor `256`: `2^{128} − C(128, 62)` hyperplanes, twisted `124`-subsets | the census objects of the statistical half at the core's horizon: subsets of the `128` odd residues modulo `256` (both chiralities), their even/odd planes (the fold channels), hyperplanes = `p`-adic accidents | `128 = 2n/2` odd residues, `124 = 128 − 4` (one Klein class removed), `62 ≈ 128/2 − 2` |

**How the core enters** `[D]` (toolkit §25, levels 2–4). The core `(Refl, 4)` is the characteristic-zero statement at the conductor the budget
selects: every admissible chiral configuration at `n = 128` has a nonzero certificate of bounded depth. It feeds the statistical half only
through the product formula: `v(G) + #phases·log_2 p ≤ log_2 |N(G)|`. At `n = 128` the archimedean term is a few thousand bits
(`(n/2) log_2 Σ c_e²` with `log_2 Σ c_e² ≈ 20`–`35`, toolkit §29), so the depth is not needed for the *phase count* of a single certificate; it
is needed for the *census*: how many admissible configurations have a vanishing snapshot at the deployed twin, which is the hyperplane
count of (IB) and the ternary-vector question of (O3). There the `2`-adic side contributes the structure of the configurations (Klein
classes, chiral classes, the fold channels = the even/odd planes of (IB)), and the archimedean side the Minkowski floor.

**What the parameters make finite** `[D]`. At the prize's conductor the core is a finite statement: `64` chiral residues modulo `256`, two
lifts each, `N ≤ 32` points, depth computable per configuration in milliseconds by the digit-fold formula (framework §30, `o026gt` at level
`128` in seconds). The five-point census at conductor `256` is `C(64, 5) ≈ 7.6·10^6` class sets times lifts, a background job of days at the
current speed, and lift-independence on couple-free sets (`o026gr`) cuts the lifts. This is the natural next computation: the census
rigidity of framework §19 (`140` at level `32`, saturation `268` at level `64`) carried to the prize's own horizon, where it becomes the
exact statement the statistical half consumes. It is a computation, not a proof; the proof is the uniform bound, which the parameters
do not change. **The prize is not proved.**

## 33. Johnson, Elias, Singleton and capacity: the classical bounds as the places of the product formula `[P]` classical / `[D]` dictionary

**The thresholds, as the linter states them** (`linter/stark_lint.py`): the deep regime `δ < (1 − ρ)/3` (Lean, error `(n + 1)/|𝔽|`), the Johnson
radius `1 − √ρ` with the Lean list bound `K = (1 − δ)/((1 − δ)² − ρ)`, capacity `1 − ρ`, and the amber band `[1 − √ρ, 1 − ρ)` as the open kernel,
inside which the answer point `δ* = 1 − ρ − a*/n` sits. Unique decoding is `(1 − ρ)/2`, the Singleton distance of the code is `1 − ρ + 1/n`.

**Johnson is the archimedean place** `[P]` classical / `[D]`. The Johnson bound is a Euclidean argument: codewords in a ball of radius `δ`,
embedded as unit vectors, are pairwise at angle fixed by the distance `1 − ρ`, and Cauchy–Schwarz (equivalently Rankin's sphere packing)
bounds how many such vectors fit; the square root in `1 − √ρ` is the geometric mean of the arithmetic–geometric mean step. This is the same
inequality as the Minkowski budget of §29 (`|N(G)| ≤ (Σ|σG|²/n)^{n/2}`): the Johnson radius is where the archimedean budget alone is exhausted.
The Lean theorem `listChallenge_holds_interleaved` is this place's statement.

**Capacity is the counting place** `[P]` classical / `[D]`. A codeword agreeing with the received word on `m = (1 − δ)n` positions is fixed by `k`
of them, so the remaining `w = m − k = (1 − ρ − δ)n` agreements are independent conditions, each of probability `1/|𝔽|`: the expected number
of accidental codewords is `C(n, m)·|𝔽|^{−w}`, and the linter's "average fibre" `log_2 C(n, m) − w·log_2 p` is its logarithm. Capacity `1 − ρ`
is where `w = 0`; the unsafe floor `δ_x` is where the fibre is `1`; the answer point is where it is `2^{−128}`. Each excess agreement costs
`log_2 p` bits, the snapshot's quantisation (§28): capacity-type bounds are the entropy of the sampling budget against the quantisation
budget, the `p`-adic place. The list-decoding capacity theorem (random codes decodable to `1 − ρ − ε` with list `O(1/ε)`) is this count with
list size `n/w`; the prize allows lists up to `ε*|𝔽|`, so its answer is a counting statement with a `128`-bit margin.

**Elias is the product** `[P]` classical / `[D]`. The Elias–Bassalygo argument multiplies the two: Johnson inside one ball (archimedean),
counting of balls (entropy). That is the product formula's two factors standing side by side, `Π_v |·|_v = 1` with the `2`-adic factor
absent. Every classical bound on the amber band uses these two places and no third.

**Singleton is the uncertainty principle, exact at prime length, leaky at power-of-two length** `[P]` classical / `[D]`. The code itself is MDS
at every length (Vandermonde minors with consecutive frequency rows never vanish). The uncertainty principle for *arbitrary* frequency
subsets is Chebotarev's theorem: at prime length every minor of the DFT matrix is nonzero (Tao's `|supp x| + |supp x̂| ≥ p + 1`), and at
composite length minors can vanish, the indicator of a subgroup being the standard example (support `n/d`, transform support `d`). The
prize's domain is a power of two by design (FFT-friendliness), so the uncertainty principle is leaky, and §24 (de Bruijn) says through what:
at a power-of-two conductor the only vanishing sums are antipodal, so the leaks are the fold-symmetric, Klein-class configurations, which
are exactly those admissibility excludes. The core statement `(Refl, 4)` is Chebotarev at composite order for the certificate's minors
(toolkit §26): the leak of the information-theoretic bound at power-of-two length is confined to the excluded symmetric configurations.
The FFT-friendliness that makes the protocol fast is what makes the bound leaky, and the core theorem is the statement that the leak is
only the symmetric one.

**What decides the band: the third place** `[D]`. Between Johnson and capacity neither classical place decides, and the answer point is set
by the `2`-adic structure: the excess over capacity is `a* = 2^{s*} + 1`, a power of two plus one, one carry plus a digit (§32); and the
census that meets the budget at the answer point is the count of *balanced* configurations, the extremal families at conductor `256`
(`≥ 1.35·C(128, 62) ≈ 2^{124.5}` against the budget `2^{126.86}`, PRIZE_GRAPH §§146, 162–164): the balanced states are the isotropic lines of the
fold plane (framework §43), the tie condition of the digit-fold identity, half the odd residues in each channel. So at the answer point the
carries fill the `128`-bit budget to within about two bits. The deep regime `(1 − ρ)/3` is where one snapshot (one line) suffices and no
census is needed; the band is where the census of ties is needed; capacity is where the census would have to be empty.

**In one line.** Johnson is the archimedean place, capacity the `p`-adic place, Elias their product, Singleton the uncertainty principle
that power-of-two length makes leaky through fold-symmetric configurations, and the prize's answer point is the `2`-adic place's
contribution: the count of ties against the budget, with the excess over capacity having the shape of one carry. **The prize is not proved.**

## 34. How one proves a symmetry is not broken, and what the symmetry of the smooth domain is `[P]` classical / `[D]` dictionary

**The symmetry of the smooth domain** `[P]`. The configuration space at all horizons is the set of chiral points of the dyadic solenoid; its
symmetry group is the Galois group of the whole tower, `Z_2^× = {±1} × Γ`, `Γ = 1 + 4Z_2`: the reflection (the sign, exchanging the two
chiralities) and the translations `s ↦ s + t` of the Galois logarithm (framework §29), with the Klein four-group as its finite shadow (§37)
and the fold plane's rotation and reflection as its action on one rung (§41). Time, the fold, is not in the group; it commutes with it (§23).
The duality of the fold (§28) is a second symmetry, of the framework rather than of the configuration space: the exchange of frequency and
depth. Every invariant of a configuration, energy and depth, is a function on Galois orbits, and the certificate is equivariant,
`G(σK) = σ(G(K))` for `σ ∈ Γ` (which fixes `i`). **Admissibility is the statement that the symmetry acts freely**: a configuration fixed by a
nontrivial element of `Γ` is a union of orbits of a cyclic subgroup, every nontrivial cyclic subgroup of `Γ` contains the element of order
two (the half turn `1 + n`), so a fixed configuration contains an antipodal pair, which is exactly what admissibility forbids. The quarter
turn is `5^{n/8} ∈ Γ`. So the admissible configurations are the free points of the action, the "symmetry is broken" condition of framework
§43, and the forbidden-rotation hypothesis is its quantitative form: no element of `Γ` moves an admissible configuration by less than one
carry in the certificate's metric, the orbits are uniformly discrete.

**How mathematicians prove a symmetry is unbroken, and where each method sits here.**
1. *A conserved charge (Noether).* Exhibit the invariant and show the evolution preserves it. Here: depth is conserved by the norm down the
   tower (framework §23), energy by the fold in level units. These prove the symmetry of the *field element* under time; they do not
   decide the certificate's depth.
2. *Isotypic decomposition (Schur).* Decompose under the group and show the non-invariant components vanish. Here: the trace is the
   projector onto the even channel, an element is even iff its odd part vanishes, and the certificate *is* the projection of the Pell
   product (§25, §30). The method computes the order parameter; it does not bound it.
3. *Descent and cohomology (Galois descent, Hilbert 90).* The obstruction to a symmetry is a cohomology class; prove it vanishes. Here:
   `H^1(⟨σ⟩, K^×)` is trivial by Hilbert 90, which is why every rotation of the fold plane is a ratio `x/σx` (framework §41) and why the
   Pell ratios have the shape they have. The method classifies twisted forms; the question is quantitative, not a classification.
4. *Transport by the group plus a counting bound (Ihara–Serre–Tate, the proofs of Lang's conjecture for curves).* If an accident happens at
   one point of an orbit it happens on the whole orbit, by equivariance; the orbit is large; an object of bounded degree cannot vanish on
   a large orbit unless it vanishes on the symmetric closure. Here: a zero of the Iwasawa element at `ζ_{2n} − 1` is a zero at every
   `ζ_{2n}^m − 1`, `m ∈ Γ`, so an accident at level `n` costs `n/2` zeros on the shell at once. `[D]` The census excess of exactly `n/2` at
   level `32` for every seven-point configuration (framework §19) has this size: a tie resolved costs one chiral orbit. The counting side
   needs a bound on the total number of zeros better than the degree bound (framework §24, toolkit §29), which is the open statement.
5. *Positivity and uniqueness of the ground state (Perron–Frobenius, Lee–Yang).* A positive operator has a unique, hence symmetric, ground
   state; a symmetry can only "break" through degeneracy. Here: the parity law is exactly this, a non-degenerate ground state (an odd number
   of cheapest committees) gives the energy and no accident; all accidents are degeneracies (ties). The method proves the unbroken case; the
   degenerate case is the whole difficulty.
6. *Elitzur's theorem: a gauge symmetry cannot break.* Here the lift is a gauge (framework §23); the depth is gauge-invariant on couple-free
   configurations (`o026gr`) and gauge-dependent exactly at merges. The gauge is unbroken away from collisions, and the collisions are
   where the merge law (toolkit §20) does the bookkeeping.
7. *Non-resonance: KAM, Siegel, Brjuno, Yoccoz.* A symmetry (an invariant torus, a linearisation) survives a perturbation iff the frequency
   avoids resonances quantitatively, a Diophantine condition on the rotation number; resonance is where symmetry breaks. In the
   non-archimedean setting (Herman–Yoccoz) small divisors are controlled, `|λ^k − 1|_p ≥ |k|_p·|λ − 1|_p` for `λ` a principal unit, so the
   only true resonances are the roots of unity. Here this is exact: the resonances are the torsion configurations (Klein classes), the
   non-archimedean small-divisor bound is the torsion gap and the exact-copy formula (toolkit §§20–21), and **the forbidden-rotation
   hypothesis is the Diophantine condition**: products of boundedly many chord ratios (toolkit §30) stay at least one carry away from `−1`.
   The smooth domain is where small divisors are tame; the finite horizon is where the wrapped turns can resonate (framework §27).
8. *Local-to-global (Hasse, Chebotarev).* Symmetry at almost every place implies symmetry everywhere. Here the needed direction is the
   reverse: from the smooth domain to every prize prime, through the budget (§§28–29).

**In one sentence.** The symmetry of the smooth domain is the Galois group of the tower acting on the solenoid; admissibility says it acts
freely; the certificate is the order parameter of that freeness (framework §43); and the method that fits the open statement is the
non-resonance method, in the form the non-archimedean world makes elementary except at torsion, where the finite horizon reintroduces
the resonance through wrapping. **The prize is not proved.**

## 35. The Riemann hypothesis transferred to the fold calculus: the half line as half-divisibility, flatness, and the product formula `[P]` classical / `[D]`

**What "on the half line" means for an algebraic number.** A zero `ρ = 1/2 + it` of `ζ(s)` corresponds, in the function-field and
Weil-number setting, to an algebraic integer `α = q^{1/2}·e^{iφ}`: its *scale* (§34 of the framework: the log of the size) is exactly half the
conductor `q`, and its *phase* `φ`, the imaginary part, is free. So "the zeros fall on the half line in the real and the imaginary" says:
no freedom in scale, all the information in phase. In the fold calculus the shell of elements of depth exactly half a turn is the
half-unit shell, `(1 + i)·(units)`, `√2·(units)` (framework §26): the half line is the half-unit shell, the real part `1/2` is the depth, the
imaginary part is the position on the shell (the Galois conjugate's angle).

**Why the half: divisibility, coprimality, flatness, product formula** `[P]`. Three conditions put an algebraic integer `α` on the half line.
1. *Divisibility at the fold's prime*: `α` is divisible by exactly half of the conductor at the ramified prime, `v_2(α) = ½ v_2(q)`: `α` is a
   power of the half-unit times a unit. This is the user's "totally ramified huge prime": at the bottom rung `2 = −i(1 + i)²`, and the
   half-unit `1 + i` is the uniformiser of the ramified quadratic extension `Q(i)`; in the supersingular case of Weil's theorem the Frobenius
   is `√−p`, a totally ramified prime, of depth exactly `1/2` at `p`.
2. *Coprimality everywhere else*: `α` is a unit at every prime not dividing `q`; in particular at the prize prime: the snapshot never sees it
   vanish.
3. *Flatness*: every Galois conjugate of `α` has the same archimedean size. This is the equality case of the arithmetic–geometric mean step
   in the Minkowski budget (§29): spectral flatness.
Given 1–3, the product formula forces `|α|_∞ = q^{1/2}`: the archimedean half line is the `2`-adic half-divisibility read through `Π_v |α|_v = 1`.
So **the Riemann hypothesis, for the numbers to which it applies, is: flat, half-divisible at the ramified prime, coprime to everything
else.** The hard part, in every proof that exists, is flatness (purity of weight); divisibility and coprimality are integrality.

**Where it holds in the fold calculus, and why.**
- *The eigenvalues of the fold's transform.* `F·F̄ = n`, so the DFT is `√n` times a unitary and its eigenvalues are `√n·i^k = (1 + i)^M·(root of
  unity)`: powers of the half-unit. Flat (all of size `√n`), half-divisible at `2` (depth `M/2` turns of a conductor of depth `M`), units at every
  odd prime: on the half line at every place. This is the Riemann hypothesis for the DFT, true by Parseval twice (framework §23): an
  energy-conserving transform has eigenvalues of fixed modulus, which is the Hilbert–Pólya mechanism realised.
- *Gauss sums.* `g(χ)g(χ̄) = ±(conductor)`, so `|g(χ)| = √q` (Weil: the Riemann hypothesis for Fermat curves and Hecke characters is literally
  this), and `2`-adically (Stickelberger, Gross–Koblitz) the depths of `g(χ)` and `g(χ̄)` are `λ` and `1 − λ` in units of the conductor: the
  functional equation as depth symmetry `λ ↔ 1 − λ`, with the self-dual (quadratic) characters at exactly `λ = 1/2`. The three chiralities
  `χ_{−4}, χ_8, χ_{−8}` (framework §37) have Gauss sums `2i, 2√2, 2√−2`, half-unit powers of orders `2, 3, 3`.
- *Weil's theorem for curves*: Frobenius eigenvalues on `H¹` are `√q·(unitary)` by the Weil pairing and positivity (Castelnuovo–Severi, the
  Hodge index theorem); `p`-adically the slopes of the Newton polygon of the zeta function lie in `[0, 1]` symmetric about `1/2` and above
  the Hodge polygon (Katz, Mazur), with the supersingular case all slopes `1/2`: the `p`-adic Riemann hypothesis is the Newton polygon
  sitting on its own half line.

**What is the analogue for the certificate, and what is open** `[D]`. The certificate's own "zeta" is its Iwasawa element (framework §46), and
the Riemann-hypothesis-shaped statements about it are of two kinds. The first is a line statement and is false as stated: the torsion zeros
of the chords sit at depths `1/2^{i−1}`, on every shell, not on one. The second is a zero-free region and is the open statement: the zeros
of the certificate function avoid the torsion point on the horizon's shell by at least one carry (the Lee–Yang form of §26), and the
square-class dichotomy (framework §49) is a weight statement of exactly this type: when the norm product is not a square, the excess is
bounded by Hensel; when it is a square, the question is the closeness of the odd channel to a root. The positivity that proves Weil's
theorem has no ultrametric counterpart (no positive inner product), which is why the `2`-adic side offers Newton-above-Hodge and Hensel
rather than Castelnuovo; the fold calculus's substitute for positivity is the parity law (a non-degenerate ground state, §34 item 5).

**Divisibility to the prime and its coprime, for the prize** `[D]`. On the half line means: divisible by the half-unit power of the conductor
at the fold's prime and coprime to every other prime. For the prize the second clause is (O3) in PRIZE_GRAPH: the certificates must be
coprime to the prize prime, no short vector in the prime ideal at the twin; the first clause is the content and order of §22, the depth at
`2`. The budget theorem (§29) is the product formula that ties the two: what is not spent at `2` is available at `p`, and flatness is the
equality case in which nothing is wasted. **The prize is not proved.**

## 36. Conservation and smoothness at infinity, proved; and the Euclidean geometry of the discrete modulus a power of two `[P]` / `[D]`

**Setting.** A configuration at infinity is a point `k = (k_1, …, k_N)` of the solenoid `Z_2^N` with `k_i ≡ 1 mod 4`, admissible at some horizon
(then at every finer one). Its certificate function is `F_k(T) = Φ_N((1 + T)^{k_1}, …, (1 + T)^{k_N}) ∈ Z_2[i][[T]]` and its certificate at horizon
`2n` is `G_n = F_k(π_n)`, `π_n = ζ_{2n} − 1` (framework §22).

**Theorem 1 (smoothness: the invariants are locally constant)** `[P]`. The map `k ↦ F_k` is continuous from `Z_2^N` to `Z_2[i][[T]]` with the
coefficientwise topology: each coefficient of `(1 + T)^{k}` is a binomial coefficient `C(k, m)`, a continuous (indeed polynomial) function of
`k ∈ Z_2`, and `Φ_N` is a finite combination. Hence every coefficient of `F_k` is a continuous function of `k`, so its `2`-adic valuation is
locally constant where finite. Consequently the content `μ(k)` and the order `λ(k)` (the first unit coefficient of `F_k/2^μ`), being
determined by finitely many coefficients, are locally constant on the open set where `F_k ≠ 0`; and for each fixed horizon the depth
`v(G_n(k))` depends only on `k mod 2n` and is locally constant. In the `2`-adic world locally constant is the meaning of smooth: **at infinity
the content and the order are smooth functions of the configuration.**

**Theorem 2 (no accidents at infinity; conservation of the order)** `[P]`. Let `F_k ≠ 0` (true as soon as `G_n ≠ 0` at a single horizon).
Weierstrass preparation gives `F_k = 2^μ·P·U` with `P` a distinguished polynomial of degree `λ` and `U` a unit; `P` has exactly `λ` zeros in the
open disc, all of positive depth. The uniformiser `π_n` has depth `1/n`, which is smaller than the depth of every zero once `n` is large, so
for `n ≥ n_0(k)`: `G_n ≠ 0` and `v(G_n) = μ·n + λ` (level units). So **for each configuration there are no accidents beyond a finite horizon,
and the quantity `v(G_n) − μn` is conserved along the tower from that horizon on: the order is the conserved charge of the fold at
infinity**, and the depth grows by exactly the content per tick. The accidents of a configuration, if any, are confined to finitely many
small horizons: the `λ` zeros, each on one shell (framework §27).

**Theorem 3 (the other conservation laws at infinity)** `[P]` (framework §23, restated). The norm down one rung conserves depth in level units;
the energy of a surviving pair is conserved by the fold in level units (the virtual-antipode factorisation); the `2`-adic sup norm of the
wound counts (the content) is conserved by every butterfly stage (unimodularity); energy and depth are Galois-invariant, functions on
orbits of `Z_2^×`; the first fold sum is conserved by all intra-level stages. Each is a Noether law for a symmetry of the fold: the half turn,
the virtual antipode, the lattice automorphisms, the Galois group, the translation.

**Where uniformity fails, exactly** `[D]`, precise. The excess `λ(k) − E_min(k) − 4N` is locally constant on the admissible set (both terms are).
On the compact subsets where the finest chord level is bounded (`v_2(k_a − k_b) ≤ L` for all pairs) a locally constant function takes finitely
many values, so **the excess is bounded on every such compact piece**; the admissible set is their increasing union and is not compact only
in one direction, two points approaching each other `2`-adically (a chord level going to infinity, the energy with it). So the uniform
excess bound (R′) is a statement about the collision direction alone: along a sequence of configurations in which one pair merges, the
excess stays bounded. That is the merge law and the exact-copy cascade of §20, and the forbidden-rotation hypothesis of §21 is its
quantitative core. Smoothness and conservation are theorems at infinity; what is missing is the behaviour at the boundary of the
admissible set, where a pair collides.

**The Euclidean geometry of the discrete modulus `2^M`** `[P]` classical. The ring `Z[ζ_{2n}]` under the trace form is the cubic lattice `√n·Z^n`
(§29): the Euclidean geometry of the discrete modulus is the cube. Its frequency points are the vertices of the regular `2n`-gon, whose
discriminant `∏_{a<b} |ζ^a − ζ^b|² = n^n = 2^{nM}` is a pure power of the fold's prime: all of the polygon's Euclidean energy sits at `2`,
reciprocally to its `2`-adic tree energy (framework §21, `v(det) = nM/2` turns), with nothing at any other prime: the regular power-of-two
polygon is the flattest configuration there is (§35). Projected onto a diameter the vertices are the Chebyshev nodes `2cos(πk/n)`, the
Gauss–Chebyshev quadrature points, distributed by the arcsine law, which is the equilibrium measure of the interval for the logarithmic
potential: the Euclidean Fekete configuration, every node at the same potential, the Euclidean counterpart of the `2`-adic Fekete problem
of the cheapest committee (framework §23). The `2`-adic flag inside the cube is a chain of checkerboards: `πL = {c : Σ c_e even}` is the root
lattice `D_n`, and `π^kL` imposes the first `k` Sierpinski fold sums even, each step a further parity condition of index two. The two
distances on the polygon are opposed: the Euclidean chord `2 sin(πm/2n)` is small when the lag `m` is small, the `2`-adic depth `2^{v_2 m}` is
large when `m` is divisible by a high power of two; the antipodal pair (`m = n`) is the Euclidean-farthest and the `2`-adically closest, the
fold's kernel sitting where the two geometries are most opposed. The Euclidean geometry is the circle and the cube; the `2`-adic geometry is
the tree and the flag; the polygon of power-of-two order is the one object on which both are regular. **The prize is not proved.**

## 37. Lagrangian mechanics applied: action, least action, Euler–Lagrange, Noether, Hamilton–Jacobi, one loop, localisation, and the Lagrangian Grassmannian `[P]` classical / `[D]` dictionary

**Action and least action** `[P]` for the mechanism, `[D]` for the names. The certificate is a sum over committees (five-point histories) of
terms of `2`-adic size `2^{−E(S)/n}` with fermionic signs (framework §§15, 23): a path integral `Σ_paths e^{−S/ℏ}` with the **energy as the
action** and the horizon as `ℏ`. Hamilton's principle holds *exactly*: by the ultrametric inequality the sum has the valuation of its
least-action term whenever the minimum is attained an odd number of times. The classical path is the cheapest committee, the `2`-adic
Laplace method has no corrections, and the parity law is the statement that stationary phase is exact. Degenerate minima, several
classical paths of equal action, interfere through the fermionic signs: that is an accident.

**Euler–Lagrange** `[P]`. Stationarity of the action under a variation of the path is exchange stability of the committee: for every member
`i ∈ S` and non-member `j`, `E(S − i + j) ≥ E(S)`, i.e. `Σ_{l ∈ S∖i} (ν_{jl} − ν_{il}) ≥ 0`: the `2`-adic Coulomb forces on each member balance.
The cheapest committee is a critical point of the energy functional on five-subsets, the discrete Euler–Lagrange equation.

**Noether's table** `[P]` (framework §23 organised by symmetry).
| symmetry of the action | conserved charge |
|---|---|
| time translation (the fold) | energy, in level units; depth under the norm |
| translation of the circle (`k_i ↦ k_i + c`; the energy depends on differences only) | total momentum `Q = Σ k_i`, the charge of the exact-copy formula (§20) |
| dilation by the Galois group (`k ↦ mk`, `m` odd; the energy depends on `v_2` of differences only) | the Galois character, the root number, the charge class (framework §§16, 48) |
| reflection (`k ↦ −k`) | chirality (framework §29) |
| half turn (`k ↦ k + n`) | fermion parity (framework §43) |
| the lift gauge | no observable charge (Elitzur, §34 item 6) |

**Legendre transform and Hamilton–Jacobi** `[D]`. Position is frequency and momentum is depth; the Pascal–Sierpinski transform between the
frequency basis and the depth basis is the position–momentum transform, the Fourier transform of §35 (framework). The Hamilton–Jacobi
principal function `S(q, t)` is the depth `v(G_n(k))` as a function of configuration and horizon; at infinity `∂S/∂t = μ`, the content, and
`S − μt = λ`, the order, is the conserved Hamilton–Jacobi constant of §36 (Theorem 2). The phase space is the torus of frequency angle and
depth angle (framework §26); the fold doubles both coordinates, so in absolute units it is expanding (entropy one bit per cell per tick),
and in level units it is conservative: the renormalisation-group clock.

**One loop and the missing theorem** `[D]`. Beyond the classical term, Laplace's method brings the fluctuation determinant, the Hessian of
the action at the critical point. In the fold calculus this is the second layer: the staircase of framework §32, whose coefficients are
universal Pascal injections independent of the configuration, exactly as a one-loop determinant is a universal factor. The excess bound is
the statement that the Hessian is non-degenerate: no flat direction of the action at the ground state beyond one carry. A flat direction is
a continuous symmetry (Goldstone), and the only symmetries available are the Klein and Galois rotations, excluded by admissibility: so the
forbidden-rotation hypothesis (§21) is, in these words, "the action has no flat directions on the admissible set", the non-degeneracy of
the Hessian, a Morse-theoretic gap.

**Localisation** `[D]`, classical in its models. Duistermaat–Heckman and Atiyah–Bott: for a torus action the stationary-phase approximation
is exact, the integral localising to the fixed points with the inverse product of weights as denominators. Schur functions are such
localisation sums (the Weyl character formula is Atiyah–Bott for the flag variety), and the committee expansion of the certificate, a
Schur `P`-function with chords as weights (framework §12), has this shape: the committees are the fixed-point contributions and the chords
the equivariant weights. The ultrametric exactness of Hamilton's principle above is the `2`-adic shadow of this exactness.

**The Lagrangian Grassmannian and the Maslov index** `[P]` classical / `[D]`. The Schur `P` and `Q` functions are the Schubert classes of the
Lagrangian Grassmannian `LG(n, 2n)` (Pragacz), the space of Lagrangian subspaces of a symplectic space, the space of generating functions
of canonical transformations: the certificate is built from the cohomology of the space of Lagrangian submanifolds. The Maslov index of a
path of Lagrangians counts its caustics (degenerations of the projection to position space), and the Maslov–Wall–Kashiwara index of a
triple of Lagrangians, the cocycle of the Weil (metaplectic) representation, takes values in the eighth roots of unity through the Weil
index `γ(q) = e^{2πi·sig(q)/8}`, a normalised Gauss sum. The finite Fourier transform is the Weil representation's image of the symplectic
quarter turn `[[0, 1], [−1, 0]]` (framework §48), its square the reflection, and its projective ambiguity is an eighth root of unity: **the
holes `x⁴ = −1`, the primitive eighth roots, are the possible values of the Maslov–Weil anomaly of the quantised fold.** The hole
`ζ_8 = (1 + i)/√2` relating the two half-units (framework §26) is the Weil index of the one-dimensional quadratic form, and the Gauss sums of
the three chiralities (framework §37) are its three nontrivial values. In this dictionary the certificate's hole structure is the Maslov
cocycle of the Fourier transform, the accidents are caustics, and the excess bound is the statement that the caustics of the admissible
family are simple. **The prize is not proved.**

## 38. Geometrical and Hamiltonian optics applied: rays, the eikonal, caustics, transfer matrices, Fourier optics `[P]` classical / `[D]` dictionary

**Transfer matrices: the configuration is a layered medium** `[P]` classical / `[D]`. A layer of phase thickness `θ` propagates a ray by the
`SL_2` matrix `diag(e^{iθ}, e^{−iθ})`, whose trace is `2cos θ = η`: **the real coordinate of a point is the trace of its ray-transfer matrix.**
For any unimodular matrix `tr(M²) = tr(M)² − 2`, so squaring the layer (doubling its thickness) sends `η ↦ η² − 2`: the Chebyshev fold of
framework §44 and the Pell norm identity of §38 are the trace identity of `SL_2`. The Pell recursion `M(η) = J − ηI`, `J = [[0, 1], [2, 0]]`,
`J² = 2`, is the transfer-matrix method of a stack of layers coupled through the `√2` medium; its determinant `η² − 2` is the folded
coordinate, so the Pell matrices are the unimodular transfer matrices up to the scalar `√(η² − 2)`, and the Pell vector `(a, b)` is the
pair of output amplitudes of the stack. For a periodic stack Bloch's condition is `cos(K·period) = tr/2`: band edges at `|tr| = 2`, i.e. at
the fold's fixed points `x = ±1`; the quarter-wave condition `tr = 0` at the quarter points `±i`, the design point of the perfect Bragg
mirror; and the holes `η = ±√2` are the eighth-wave layers whose doubled layer is quarter-wave, `tr(M²) = η² − 2 = 0`. The folded hole chords
`A, B` of framework §40 are the configuration's response at the two quarter-wave points, and the certificate `A𝒜 − Bℬ` is a Bragg-type
interference condition: an accident is a resonance of the stack at the design frequency of the mirror.

**Fermat, Huygens, the eikonal** `[D]`. Committees are ray paths, the energy is the optical length, and Fermat's principle selects the
cheapest committee as the actual ray (toolkit §37: exact, by the ultrametric inequality). Wavefronts are the level sets of the depth function;
Huygens' construction, each point of a wavefront emitting a wavelet whose envelope is the next wavefront, is the branching rule of the
committee expansion (framework §13). The eikonal equation `∂S/∂t = n` (optical length accumulated per unit time equals the refractive index)
is `v(G_t) − v(G_{t−1}) = μ` at infinity (toolkit §36): **the content is the refractive index of the smooth domain**, the medium is homogeneous
and the rays are straight; the horizon is where the medium ends.

**Caustics are ties, and the simplest caustic is the fold** `[P]` classical / `[D]`. A caustic is where neighbouring rays cross, the envelope of
the ray family, where the ray map to position space degenerates and the geometrical amplitude diverges. In Arnold's classification the
simplest caustic, two rays merging and then becoming complex, is the **fold** `A_2`; the next, three rays, is the cusp `A_3`. Here a caustic
is a tie, two committees of equal optical length, and the merge of two points (framework §52) is literally the fold caustic. At a caustic
geometrical optics fails and the wave correction, Airy's function, gives the finite amplitude with its universal scaling; in the fold
calculus the corresponding correction is the second layer, the universal staircase injections (framework §32), and the excess is the
caustic's Airy exponent. Crossing a fold caustic shifts the WKB phase by `π/2`, the Maslov index increments by one: **the quarter turn is the
Maslov phase of the fold caustic**, and the certificate's quarter-turn oddness (`τG = −G`, Maslov index two modulo four) says it has crossed
two fold caustics, the two translates of §25. The Maslov–Weil cocycle's eighth roots (toolkit §37) are the holes.

**Aliasing is a mirror with a hard reflection** `[D]`. Frequencies above the Nyquist limit fold back as if reflected at the horizon, and the
aliasing sign `ζ^{e+n} = −ζ^e` is the `π` phase shift of a wave reflected from a fixed end: the antiperiodic, fermionic boundary condition of
framework §23. The horizon is the cavity, the twins at the prize prime are its modes, and the snapshot's field is the detector's quantisation.

**Fourier optics and nonlinear optics** `[P]` classical / `[D]`. A lens performs the Fourier transform at its focal plane; propagation through a
graded-index medium performs the fractional Fourier transform, a rotation of phase space by the propagation angle, with the full transform at
a quarter period: **the quarter turn is the focal plane**, which is framework §48's "the Fourier transform is the quarter turn" realised in
glass. The fold itself, `θ ↦ 2θ`, is second-harmonic generation, the `χ^{(2)}` nonlinearity doubling the frequency; the tower of folds is cascaded
harmonic generation, the octaves of §23; and the odd overtones that the fold cannot produce are the symmetry direction.

**Hamiltonian optics: phase space and étendue** `[D]`. A ray is a point `(q, p)` of phase space, position on the circle and direction, here
frequency angle and depth angle (framework §26); Hamilton's equations are the fold on both coordinates; the Lagrange invariant (étendue,
Liouville's conserved phase-space volume) is the number of modes, the Gabor cells. Going down, the fold halves the modes (an aperture stop,
one bit lost per cell, the lift); in level units the étendue is conserved, and its logarithm, the number of ticks, is time. The symplectic
`2 × 2` ABCD matrices of paraxial optics are the unimodular transfer matrices above; the DFT butterfly is the beam splitter (a `50:50`
splitter is the Hadamard matrix), and the Pascal butterfly is the same splitter with its difference port attenuated by the chord.

**The missing theorem in optical words** `[C]`. The field of the admissible family at any caustic is bounded by the Airy scaling of a simple
fold: no caustic of higher degeneracy than the catastrophe hierarchy allows at one carry. A perfect focus, all rays meeting at a point, is a
continuous symmetry of the ray family, and the only such symmetries are the Klein and Galois rotations, which admissibility excludes
(toolkit §34): the forbidden-rotation hypothesis is "the admissible stack has no perfect focus other than the excluded ones". **The prize is
not proved.**

## 39. Derivatives and integrals of the fold calculus `[P]` classical / `[D]` dictionary

**The derivative is the finite difference, which is multiplication by the uniformiser** `[P]`. On the frequency side, multiplying `Σ c_e ζ^e` by
`π = ζ − 1` gives `Σ (c_{e−1} − c_e) ζ^e`, the backward difference of the wound-count sequence; on the depth side it is the shift of the digit
string by one place. So `π` is the derivative `Δ`, division by `π` is the integral (summation), and depth is the order of differentiability
in reverse: an element of depth `k` is a `k`-fold sum, its wound counts have `k` vanishing moments (`Σ_e c_e e^j = 0` for `j < k`), the
Strang–Fix condition of wavelet theory. Stokes' theorem on the circle is "a derivative has no constant term": `Σ_e (πf)_e = 0`, i.e.
differentiating raises depth by one, which is the first digit of Theorem C.

**The digits are the derivatives at the collapse point** `[P]`. The Pascal transform `f_m = Σ_e C(e, m) c_e` is Newton's forward-difference
formula: `f_m = (Δ^m f)(0)` up to sign, the `m`-th iterated difference of the frequency function at the collapse point; equivalently the
`m`-th Hasse derivative of `Σ c_e z^e` at `z = 1` (framework §21). The fold calculus is Taylor's theorem with the uniformiser as the increment,
and Leibniz's rule for Hasse derivatives, `D^{(m)}(fg) = Σ_i D^{(i)}f·D^{(m−i)}g`, is the convolution of digit strings with the carries of
framework §21 (`t_b² = t_{b+1} − 2t_b`).

**The Euler operator is the frequency operator** `[P]`. `ϑ = (1 + T)·d/dT` has `ϑ(1 + T)^k = k(1 + T)^k`: the points are its eigenvectors and the
frequencies its eigenvalues. A configuration is chiral iff `ϑ` is a unit on it (odd eigenvalues), the Galois group acts on the spectrum of
`ϑ` by dilation `k ↦ mk`, and the fold squares the eigenvectors while doubling nothing in `ϑ`: time and symmetry act on the spectrum of
the derivative. The gradient of the certificate with respect to a point's position, moving `k_i` by one step, multiplies that coordinate by
`ζ`; the resulting force balance is the exchange stability of toolkit §37.

**The logarithmic derivative, the argument principle, and the fundamental theorem** `[P]` classical (Robert, Koblitz). For the Iwasawa element
`F = 2^μ P U`, `dF/F = P'/P + U'/U`, and `P'/P = Σ_α 1/(T − α)` has a simple pole at every accident. The `2`-adic argument principle says the
number of zeros inside a shell is read from the Newton polygon (Kapranov, framework §24): the "contour integral" of `dF/F` is the slope
count. Jensen's formula is the fundamental theorem of the fold calculus: **depth is the integral of the zero count over scale, and the
zero count is the derivative of depth.** In level units, `v(G_n) = μ n + Σ_α v_n(π_n − α)` (framework §27): the slope of depth against the
level is the content plus the number of deep zeros, each shell with zeros is a corner of the Newton polygon where the slope jumps, and the
second derivative of depth is the zero density, a sum of deltas on the shells. The content is the derivative at infinity, the refractive
index of toolkit §38.

**The integral over the fold's fibre is the trace; the multiplicative integral is the norm** `[P]`. The fold is a two-to-one cover and its fibre
is the pair of lifts; the pushforward of a function along the fibre is `Tr_σ = Σ_{fibre}`, and the multiplicative pushforward is `N_σ = ∏_{fibre}`.
The certificate is the fibre integral of the Pell product (framework §25, `G ∝ Tr_σ(q_2 σq_1)`), the Pell norm identity is the fibre product,
and the digit-fold identity (framework §30) is the fibre integral written on digits.

**The integral over the whole solenoid is the Volkenborn integral, and its values are the zeta values** `[P]` classical. On `Z_2` the
translation-invariant integral is Volkenborn's, `∫ f = lim 2^{−N} Σ_{k < 2^N} f(k)`, and `∫ x^m = B_m`, the Bernoulli numbers, so the Kubota–Leopoldt
`2`-adic zeta function is the Mellin transform of the fold calculus's integral: `ζ_2(1 − m) = −(1 − 2^{m−1}) B_m/m`, with the Euler factor at `2`,
the fold's own zeta (framework §46), in front. **The integrals of the frequency powers over the solenoid are the zeta values.** Summation of
a frequency power up to a bound is Faulhaber's formula, `Σ_{j<x} j^m = (B_{m+1}(x) − B_{m+1})/(m + 1)`: the Bernoulli polynomials are the
antiderivatives and the Bernoulli numbers the integration constants. This closes the loop of framework §§46, 48: the certificate series
and the `2`-adic zeta function live in the same algebra because both are integrals over the same solenoid, one of the committee weights and
one of the frequency powers.

**The time derivative** `[D]`. Under the fold a point's angle doubles per tick, `θ̇ = θ·log 2` in continuous time: exponential separation, the
Lyapunov exponent `log 2`, the entropy of toolkit §38's aperture stop. The derivative of the certificate's depth with respect to time is the
content plus the deep zero count (above); its derivative with respect to a point's position is the force; its derivative with respect to the
Galois angle `s` (framework §29) is the Galois charge. The three derivatives of the fold calculus are time, position and symmetry, the three
directions of the whole framework. **The prize is not proved.**

## 40. The entropy formula at the horizon: the size of the admissible family, the tail of the excess, and the extreme excess `[P]` / `[M]` interim census at conductor `256` / `[X]` correction

**The count of configurations** `[P]`. At horizon `2n` there are `n/4` chiral classes modulo `n`, and each is in one of three states, absent or
one of its two lifts. So the admissible family has `3^{n/4}` members (less the empty one): `log_2 3` bits per class, a ternary alphabet. At the
prize's conductor `256`: `3^{32} ≈ 2^{50.7}`. The family with exactly `N` points has `C(n/4, N)·2^N ≈ 2^{(n/4)H_2(4N/n) + N}` members by the entropy
formula `log_2 C(a, b) ≈ a·H_2(b/a)`: at conductor `256`, seven points `≈ 2^{28.7}`, five points `≈ 2^{22.6}`. The constant `c = log_2 3 / 2` of the
prize's answer point (§32) is this ternary entropy per pair of classes, and the "ternary vectors" of (O3) are the same alphabet. Since
`3^{32} ≈ 2^{50.7} ≪ 2^{128}`, even if every admissible chiral configuration at the core's conductor had an accident at the deployed twin,
the accidents would cost `51` of the `128` budget bits: the core's own family is small; the scoreboard's tight census (`C(128, 62) ≈ 2^{124.4}`)
is the two-sided family of all odd residues, not this one.

**The tail of the excess** `[M]` (interim: `950,000` of the `3,365,856` seven-point class sets at conductor `256`, one lift each; no zero
certificate). The excess over the energy prediction `4N + n + E_min` is a multiple of `8` with the following tail:
| excess ≥ | `0` | `8` | `16` | `24` | `32` | `48` | `64` | `80` | `96` | `112` | `128` | `136` | `144` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fraction | `1` | `.66` | `.56` | `.34` | `.23` | `.097` | `.032` | `.011` | `.0043` | `.00078` | `.00026` | `.00015` | `.00004` |
Between `16` and `64` the tail is geometric with about `11.6` units of excess per bit (`P(excess ≥ x) ≈ 2^{−x/11.6}`, each block of `8` costing
about `0.7` bits), then it steepens: from `104` on, each block of `8` costs about a bit or more. The largest excess observed is `144 = n + 16`
(`40` class sets), with `107` at `136` and `97` at `128`.

**The extreme by the entropy formula, and what the data says** `[M]`/`[D]`. If the geometric tail continued, the extreme excess of a
population of size `P` would be where `P·2^{−x/11.6} = 1`, i.e. `x ≈ 11.6·log_2 P`: `231` for the sample so far, `333` for the full seven-point
family at conductor `256`, far above one turn. The data cut the tail: the observed extreme is `144`, below the geometric prediction by
nearly a turn, and the steepening begins near one turn. This is the entropy-formula count of accidents in the horizon: a geometric bulk
with a cutoff, the cutoff being the content of the excess bound.

**Correction** `[X]` to the phrasing of the missing theorem in `FOLD_CALCULUS_20261009.md` §XIII-bis and framework §§31–32 ("the excess never
reaches a full turn", "the carry chain stops within one turn"). At conductor `256` the excess over the energy prediction reaches `144 = n + 16`
for seven points, so the bound must carry a constant: *excess ≤ n + c* with `c ≥ 16`, and the census, when complete (and with all lifts),
will give the interim value of `c` at this conductor. The Hensel bound of framework §49 is unaffected: it bounds the excess over the *tie*
`w + n` by one turn in the non-square case, and the two excesses differ by `w − 4N − E_min`. The one-turn statement that remains conjectural
is the one over the tie in the square case; the one over the energy has at least `16` of slack at the prize's conductor. **The prize is not
proved.**

## 41. Which geometry can prove it: Euclid and Minkowski at the two holes, the product formula, and the tree `[D]` / `[P]` classical

**Identities transfer, inequalities do not.** Flat geometry over an arbitrary field is a system of identities, and every one of them holds in the
2-adic fold plane: Pythagoras as Lagrange's identity (framework §47), Hilbert 90 as "norm one is a rotation" (§57), the certificate as an inner
product (§47) and as a determinant of Pell vectors (§60). Every geometric *inequality*, Cauchy–Schwarz, the triangle inequality, the reversed
Cauchy–Schwarz of Minkowski space, rests on an ordered field, on squares being positive, and `Q_2(ζ)` has no order. So Euclidean and Minkowski
geometry describe the certificate exactly and bound nothing 2-adically.

**Two signatures, one per hole.** The hole `Y² = 2` is the real quadratic field `Q(√2)`, whose Pell form `b² − 2a²` has signature `(1, 1)`: the real
alphabet `η` lives in a Minkowski plane, the certificate is a Lorentzian inner product, and the points at angle `45°`, `135°`, … (`η = ±√2`) are the
light cone, which chiral points approach and never reach (`k` odd, `n/4` even). The hole `Y² = −2` is `Q(√−2)`, a Euclidean plane, where the
imaginary alphabet `ξ` lives. The quarter turn exchanges alphabet and hole (§60), hence Minkowski and Euclid; `Q(i)` is the third field of §37.
In Minkowski space two timelike vectors are never orthogonal (reversed Cauchy–Schwarz, equality iff parallel): that is the archimedean shadow of
the non-vanishing of the certificate, "the two Pell vectors are never parallel", valid at a real place where both are timelike, and silent
2-adically.

**The one archimedean input: the product formula.** The only bridge from archimedean positivity to 2-adic depth is `v(G) = v_2(Norm G) ≤ log_2|Norm G|`:
Minkowski's geometry of numbers, a lattice point of depth `v` has norm at least `2^v`, so small archimedean size caps the depth. This is the budget
theorem (§29) and the Minkowski floor of the prize (§32). It proves non-vanishing with a bound of order `n·log(coefficient size)`, far above
`4N + n + E_min + c`, and the flat picture does not see which committee is cheap. A purely Euclidean or Minkowski proof of the prize bound would
have to sharpen the product formula with information it does not carry.

**The geometry that carries inequalities 2-adically is the tree.** The ultrametric inequality (every triangle isosceles, framework §55) is the
geometry of the Bruhat–Tits tree of `Q_2`, negatively curved, hyperbolic at its boundary. The objects are already there: the energy is
`Σ_{pairs} 2^{(k_i|k_j)}` with the Gromov product `(k_i|k_j) = v_2(k_i − k_j)`, the depth of a chord is the height of the branching node, a committee
is a five-leaf subtree, the family size `3^{n/4}` and the geometric tail of the excess (§40) are volume growth. The committee parity law
(framework §§58–59) is a maximum principle in the residue field, and the even-tier descent is a *collision in the tree of units*: two committee
units agreeing to many digits. The Riemannian proof, in this sense, is the statement that the committee-to-unit map has bounded collision depth
beyond one turn, with a configuration-independent (Pascal) operator after the first turn (framework §32). That is the geometric form of the missing
theorem (technique note §§XIII, XVI (D)).

**Summary.** Flat identities at the two holes, the product formula as the single archimedean input, the tree for every inequality.

The prize is not proved.

## 42. Fold time in classical formulas: the excess does not depend on the level; Newton and Herbrand clocks `[P]` / `[T]` harness `o026hh` / `[D]` / `[C]`

**The question.** One tick is one fold, one rung. Wherever a classical formula has an iteration count, a layer index, a round count or a scale,
the tick can be put in its place. Three such formulas make predictions about our objects, and they are tested here.

**Iwasawa growth: no transient** `[T]` (claims 1–2). Fix the configuration as `2`-adic integers (a point of the solenoid) and refine it rung by
rung. Weierstrass preparation (fold calculus §VII) predicts `v(G_n) = μn + λ` "for every level large enough". Measured: it holds *exactly from the
first level at which the configuration is admissible*, with `μ = 1`, so the excess over the energy floor `4N + n + E_min` (§40) is the same at
every level. Scratch run: `600/600` configurations (`400` resolved at level `32` and followed to `1024`; `200` born at level `128`, a pair separating
only there, followed to `1024`); harness: `120`. Named: `(377, 1173, 2233, 2313, 3017, 3213, 3537)` is born at level `128` with excess `136`, more
than the turn there, and keeps `136` at `256`, `512` and `1024`. In the early-resolved sample every five-point excess is `0` and every seven-point
excess is `16`; born at `128`, the seven-point excess ranges over `0, 8, …, 72` and `136`.

*Reading* `[D]`. In §VII each zero `α` of the Iwasawa element `F_k` contributes `min(1, n·v_2(α))` to `v(G_n) − μn`. Constancy from the birth level
`n_0` on means every zero has `v_2(α) ≥ 1/n_0`: no zero of `F_k` lies on a shell at or above the birth level, so refining never moves a zero across
a shell. The excess is `λ − 4N − E_min`, the number of zeros of `F_k` beyond the torsion zeros of the cheapest committee (fold calculus §XIII,
first bullet): a property of the `2`-adic configuration alone, present at infinite level, neither created nor removed by truncation. So the
picture "fine at infinity, accidents when truncated" is not what refinement does with the lifts held fixed: the census of §40 at conductor
`256` is inherited unchanged by every finer level, and what grows with the horizon is only the family (configurations born later). §40's extreme
`n + 16` then reads as a statement about *birth time*: the largest excess of a configuration born at level `n_0` is about one turn of `n_0`
plus a constant `[C]`, to be tested. The missing theorem moves entirely to infinite level: a bound on `λ(F_k) − 4N − E_min` by the birth level.

**The Newton clock** `[P]`/`[T]` (claim 3). In the root-approximation question of framework §§49, 64 one Newton step is one fold:
`x′ = (x + M̃/x)/2` gives `M̃ − x′² = −(M̃ − x²)²/(4x²)`, so the relative depth goes `r ↦ 2r − 2e`, i.e. the tie excess goes to
`2·excess − n`, with fixed point one turn. Above one turn the clock runs forward (the local square theorem); below it runs backward. Started at
`D` it converges only above one turn, so it misses the boundary squares at `n − 4` (all `1024` squares at level `32`) and, trivially, every
ramified configuration; the fold-plane step `D + T̃` of framework §64 decides the class in one move in every case checked. Newton time is
Hensel again; the useful first tick is the fold-plane step.

**Herbrand time** `[T]`, negative (claim 4). The upper ramification breaks of the cyclotomic tower are at the integers, so upper numbering is
rung time, and Herbrand's `φ` converts `K`'s lower numbering into it (lower depth `2^v − 1` is rung `v`). The excess of framework §64 is a
lower break of `K(√M̃)/K`; to read it as a rung over `Q_2` the square class of `M̃` must be Galois-stable. It is stable under `σ_{−1}` (framework
§66) but not under `σ_5` in `1280` of the `2816` level-`32` configurations (`161/180` at `64`, `119/120` at `128` in the scratch run), so in general
`K(√M̃)/Q_2` is not Galois; the converted times are fractional (`2.5, 3.75, 4.125, …`), integral only in the no-tie case, at the top rung. No
canonical rung time.

**Not tested** `[D]`. FRI's round-by-round soundness (the commit-phase error is a sum over rounds of per-fold errors, corpus
`L.hab22_fri_chain`), which is where per-rung statements become the prize statement; the fold-trace as the transfer operator of the doubling
map; the per-tick product formula, a tautology.

**Correction** `[X]` (2026-10-10, harness `o026hh_level_independence` claim 5; counterexample from `o026hg` claim 3). Retracted as general
statements: "it holds *exactly from the first level at which the configuration is admissible*", "no zero of `F_k` lies on a shell at or above the
birth level", "neither created nor removed by truncation", and "the census of §40 at conductor `256` is inherited unchanged by every finer
level". Reason: `(13, 17, 37, 61, 93, 237, 241)` is first admissible at level `64` (distinct mod `64`, not mod `32`, `E_min = 88`) with excess `96`
there, and has excess `80` at levels `128`, `256` and `512`: `v(G_n) − n` is `212` at `64` and `196` from `128` on. So the birth level can carry a
transient, a zero of `F_k` on the birth shell (the accident of fold calculus §VII, Kapranov), and truncation *can* add depth there. What
survives `[T]`/`[M]`: the excess is constant from the first admissible level in all `600` random configurations of the scratch run and the `120`
of the harness; when a transient occurs it is confined to the birth level in every case checked, and it is rare (`o026hg` claim 3: about `130`
random couple-free pairs and a targeted scan of `3000` level-`64` sets give five failures, all with excess `96` at birth dropping to `80`;
everything with excess `≤ 72` at birth is unchanged). In the language of framework §67 the drop is the cap of the `4R` term in
`G_n(x)² = 2c·G_{n/2}(x²) + 4R` when the fold is deeper than its excess. The extreme tail of §40 (excess near one turn at birth) is exactly where
such drops can occur, so "inherited unchanged" holds for the bulk but not for that tail. Side by side with the Galois fold: under the circle
fold `x ↦ x²` (refinement read downward) the excess is invariant except for this cap; under the Galois fold `k ↦ k²` (one rung later, energies
doubled) it doubles plus a frozen offset in `{0, 8}` from the second step on `[M]` (scratch run, `450` configurations through level `1024`, not
banked).

The prize is not proved.

## 42. Is `2` the `e` of the smooth domain? The Artin–Hasse exponential, Dwork's lemma, and the certificate tower as a Witt vector `[P]` classical / `[T]` harness `o026hi` / `[D]`

**The short answer.** As a *number*, no: `e = exp(1)` has no 2-adic value, because `v_2(1/n!) = −(n − s_2(n))` makes `exp(x)` converge only for
`v_2(x) ≥ 2`, two folds in. As the *base of time*, yes, with a precise meaning: archimedean growth by `e` per unit of time is 2-adic shrinking by
`|2|_2 = 1/2` per rung; **one fold is one e-folding**, the turn (`v(2) = n`) is the unit of time, and `e^{−t}` becomes `2^j` read 2-adically (framework §§53, 62:
each term of the fold series one turn deeper). In the Galois direction (the angle, not time) the natural base is not `2` but `5 = 1 + 4`, the
topological generator of `1 + 4Z_2`, and the log coordinate `k = 5^s` of framework §29 is the exponential of that direction.

**Replacing `e^x` correctly: the Artin–Hasse exponential** `[P]` classical / `[T]` (claim 1). The 2-adic exponential in which time is the fold is

`E(x) = exp( Σ_{j≥0} x^{2^j}/2^j ) = exp(x + x²/2 + x⁴/4 + x⁸/8 + ⋯)`,

**exp of the fold series with one factor `1/2` per rung**, and it has 2-integral coefficients (`1, 1, 1, 2/3, 2/3, 7/15, 16/45, 67/315, …`, checked to
degree `48`) where `exp(x)` has none. So the rule "replace `e` by `2` and time by the fold" is exactly: put the folds of the argument in the
exponent, weighted by `2^{−j}`. The same fold sum `F(x) = Σ x^{2^j}` is what the tangent is modulo `2` (framework §68); the Artin–Hasse exponential
is the generating function of Witt vectors, so every "replace `e` by `2`" statement is a statement about Witt vectors.

**The fold criterion: Dwork's lemma** `[P]` classical / `[T]` (claim 2). A series `f ∈ 1 + xQ_2[[x]]` has 2-integral coefficients iff
`f(x²)/f(x)² ∈ 1 + 2xZ_2[[x]]`: **the fold of `f` against its square is `1` modulo `2`.** This holds for `E` and fails for `exp` at the first coefficient. The
fold `x ↦ x²` is the Frobenius lift, and Dwork's lemma is the statement that 2-integral analysis is Frobenius-compatible analysis: this is the
reason the fold calculus works at all, and the content of "Fourier is the gauge, the fold is the mechanism" (framework §§23, 45).

**The certificate tower is Dwork-compatible** `[T]` (claim 3). Framework §67's identity `G_n(x)² = 2c·G_{n/2}(x²) + 4R` reads, for `H_n = G_n/2`,

`H_n(x)² = c·H_{n/2}(x²) + R`, `c` a fourth root of unity,

the fold of `H` against its square a root of unity to a relative depth of at least `n/2` (observed `48` at level `64`, `80` to `112` at `128`;
correction `[X]` to §67 and `o026hg`, which said `3n/4`: that was a sample artefact, the agreement is `2(e_R − e_n)` of the minimum rule and can be as
low as `80` at level `128`). So **the certificates along the rungs behave like the ghost components of a Witt vector**: `w_j ≡ w_{j−1}∘Frobenius`
modulo the appropriate power of `2`. The excess over the floor is the quantity the ghost congruence preserves, and the minimum rule (§67) is where
the congruence's error term `R` takes over. The natural conjecture is that the tower `(H_{2^j})_j` *is* a Witt vector of the configuration, with `R`
the next ghost correction; identifying `R` from the Pell series would make the fold invariance of the excess a theorem of Witt-vector arithmetic.

**What transfers, what does not** `[D]`. Series in `e^{−t}` transfer as series in `2^j` (geometric, convergent, `Σ2^j = −1`): the fold series of §62 is
the model. Derivatives transfer as the finite difference by the uniformiser (§39); `e^{iφ}` transfers as `E` in the fold plane with its own `−1`;
`e^x` with a finite radius transfers only inside two folds. Inequalities do not transfer (§41). And `e` the number is replaced not by the number `2`
but by the *operation* "one more fold costs one more factor of `2`", which is Kummer's carry count (framework §68) and the staircase (§32).

The prize is not proved.

## 43. Log and exp base 2 count and bound the accidents: what replacing `e` by `2` buys, exactly `[P]` classical / `[T]` harness `o026ia` / `[D]`

**The valuation is the base-2 logarithm.** `|x|_2 = 2^{−v(x)}`, so `v = −log_2|·|_2` counts the factors of `2` with no approximation: **the accidents are
counted by `log_2` exactly**, the depth of the certificate being the number of binary digits it loses. Every "`e`" of archimedean analysis that
measures growth becomes a count of digits:
- *Stirling* `n! ≈ (n/e)^n` becomes Legendre, `v_2(n!) = n − s_2(n)` `[P]`/`[T]`: the factorial loses one digit per unit of `n` minus one per binary
  digit of `n`, which is the carry chain of framework §81; archimedean `log_2(128!) ≈ 716`, 2-adic depth `127`.
- *Euler's identity* `e^{iπ} = −1` becomes `(1 + i)² = 2i` `[P]`: a click squared is a turn times `i` (framework §72), and `u^n = −2·unit` (§81).
- *Continuous compounding* `(1 + 1/n)^n → e` becomes `3^{2^k} = 1 + 2^{k+2} + ⋯ → 1` `[T]`: **2-adically `e = 1`**; the fold contracts every
  compounding to the identity, and the only exponential with a base is the Artin–Hasse exponential (§42), base "one fold per factor of `2`".
- *The Euler factor at `2`* of the zeta function, `(1 − 2^{−s})^{−1} = Σ_k 2^{−ks}`, is the geometric fold series; the 2-adic `L`-function is the zeta
  function with the fold series removed (framework §35).
- *Growth*: `e^{x}` is linear depth, `v(2^x) = x` turns; exponential size archimedean is linear depth 2-adically, which is why the budget is a
  depth (framework §72) and why the prize's `128` bits are `128` ticks.

**Counting the accidents** `[T]` (claim 1). Over all `11440` seven-point class sets at level `64`, `log_2 N(excess ≥ k)` decreases by about one bit
per `8` ticks from `k = 32` on: **the tail of the excess is a fair coin per digit pair**, each further pair of agreeing digits halving the count, which
is the "`11.6` units per bit" of §40 at conductor `256` in the same units (one bit per `8` to `12` ticks). So `log_2` *counts* the accidents: the number
of configurations with excess `≥ k` is about `2^{H − k/8}` with `H` the entropy of the family (`log_2 3^{n/4}` bits, §40).

**Bounding them: where counting stops** `[T]`. The counting bound is where that number reaches `1`: at level `64` the extrapolation gives a maximum
excess of `120` (one lift per class set) or `136` (four lifts), against the observed `112 = n + 48`; at conductor `256` it gives about `300` against the
observed `144 = n + 16`. **The counting bound overshoots the truth, by a digit pair at level `64` and by more than a turn at the prize's horizon**:
the tail is geometric until it hits a wall, and the wall is not entropy, it is the structure of §§79–82 (the minimum over tiers, the second
crossing of the octave boundary costing the deepest step of the ruler). So replacing `e` by `2` gives the right *shape* of the tail, a coin per
digit pair, and an honest but weak bound; the constant of the prize is set by the wall, which counting cannot see. This is the base-2 form of the
budget theorem (§29): the product formula bounds the depth by size, the entropy bounds it by the number of configurations, and at the prize's
horizon both are more than a turn above the actual maximum.

**Implications** `[D]`. (i) The family has `(n/4)·log_2 3 ≈ 51` bits at conductor `256`, fewer than the `128`-bit budget: there are far fewer
configurations than values the certificate could take within the budget, so an accident deeper than the budget would be a coincidence of
`128 − 51 = 77` bits beyond the family's entropy; the wall at `n + 16` says the structure forbids even that. (ii) The one-bit-per-digit-pair decay
is the parity law repeated: each digit pair is a coin because the residue field has two elements (framework §58), and the carries of §80 cost
one turn per step, so the tail's slope is the ruler's first step. (iii) The two numbers that enter every bound of this programme, `n` and the
constant, are the two places where `log_2` stops: `n` is the digit octave (one turn), the constant is the order excess inside the second turn
(framework §82); counting sees the first and not the second.

The prize is not proved.

*Status: toolkit and programme. Nothing here changes an open link. **The prize is not proved.***
