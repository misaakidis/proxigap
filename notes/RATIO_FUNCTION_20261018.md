# The ratio function: the census as coincidences of two linear-fractional maps on the polygon's split polynomials, and the pull-back factor as the one ensemble that exists at a fixed prime

*2026-10-18. Discussion note, third of the set (`FOLD_CLOCK_FRAMING_20261018.md`, `PER_PRIME_PASCAL_FOLD_20261018.md`). Tags as in
`AGENTS.md`. §§1–4 are reformulations, exact where tagged `[P]`; §5 is the one new handle and is `[C]`. **The prize is not proved.***

## 1. The ratio function and what the census depends on `[P]` (elementary)

Write a line as `(u, w)` with `w ≠ 0` and set `ρ = u/w`, a function `μ_n → F_r ∪ {∞}`. Adding codewords to `u` or to `w`, rescaling
`w`, and rotating the polygon do not change the bad set (up to the trivial reparametrisation of `γ`), so the census is a function of the
pair `(ρ, w)` modulo these moves. Two facts frame everything:

- **Carrier lines are exactly the lines whose ratio is constant on the cosets of `H* = μ_{8192}`**, equivalently whose ratio has spectrum
  supported on the 128 frequencies divisible by 8192: `u = c(X)U(X^{M})`, `w = c(X)W(X^{M})` gives `ρ(x) = U(x^M)/W(x^M)`, and conversely a
  coset-constant ratio is a pull-back of a horizon pencil up to the factor `c = w/W(X^M)`.
- **The witness condition is an isotropy condition.** With `W(x, y) = w(x)w(y)(ρ(x) − ρ(y))`, the antisymmetric Wronskian of the line, a
  set `S` of size `N + a` is a witness iff its indicator `1_S` is isotropic for the `a − 1` independent quadratic forms with kernels
  `W(x, y)(x^j y^k − x^k y^j)`, `(j, k)` running over the window. Each form is bilinear in `(u, w)` and quadratic in `1_S`. For a carrier
  line `W` vanishes on every pair of points in one coset, so on coset unions the forms degenerate to forms on the 128-gon: that is the
  clique layer. A twist is a pair `(x, y)` in `S` with `W(x, y) ≠ 0` that the base cannot absorb.

## 2. The entropy accounting, and where the field enters `[D]`

Each isotropy condition costs `log₂ r = 255` bits at the named prime; a configuration carries about `n` bits; so about `n/(a − 1) ≈ 128`
bits are available per condition. At every level from 512 up accidents are overpaid by a factor two, at the horizon (one condition, 252
bits of configurations against 255) they are paid almost exactly, and at the top level (`a − 1 = 8192` conditions) the random model gives
`2^{−10^6}`. The structured census arises only where conditions vanish identically on a family, which is a characteristic-zero statement.
This is §12.4′'s "same scale" observation as an identity: the structured census at the horizon is about `2^{n/a}` and random lines turn
bad below `|F| ≈ 2^{n/a}`, because both count configurations per condition.

**The subfield counterexample in ratio terms.** Over `F_{q²}` with `q ≡ 1 mod n`, `q ≈ 2^{127.5}`, a ratio with values in `F_q` makes every
condition cost `127.5` bits instead of `255`, and the census is about `q`, above the budget. The prime field has no such ratio. So the
statement to prove is that over `F_r` a ratio whose conditions are cheap on a family of `2^{126}` configurations is coset-constant; and
cheapness that is not identical vanishing is an arithmetic property of the value set of `ρ`, which in `F_{q²}` is a subfield and in `F_r`
cannot be anything. No argument that sees only `|F|` can make this distinction (companion note §0.2).

## 3. The horizon as coincidences on a rank-four quadric `[P]`

At the horizon the rung is two, so there is one window minor, and it has a shape worth naming. Let `Λ_T(z) = Π_{x∈T}(1 + xz)` be the
locator of a configuration, a point of `P^{h}`, and let `L_1, L_2` be the two window syndrome functionals of `u` and `L_3, L_4` those of
`w`, four linear forms in the coefficients of `Λ`. Then

`D(T) = L_1(Λ_T)L_4(Λ_T) − L_2(Λ_T)L_3(Λ_T)`,

a **quadric of rank four** in locator space, the Segre scroll swept by the codimension-two spaces `K_γ = {L_1 + γL_3 = L_2 + γL_4 = 0}`.
Equivalently, with the linear-fractional maps `φ = −L_1/L_3` and `ψ = −L_2/L_4` from `P^h` to `P^1`,

`census = #{γ : ∃ T, φ(Λ_T) = ψ(Λ_T) = γ} ≤ #{T : φ(Λ_T) = ψ(Λ_T)}`,

the number of coincidences of two linear-fractional functions on the finite set `V` of polygon-split polynomials, the image of
`Sym^h(μ_{256})` under Vieta. In characteristic zero the coincidence locus pulled back to `G_m^h` is a hypersurface and its torsion points
lie on finitely many torsion cosets (Laurent): the structured census. Modulo `𝔭` the extra coincidences are the accidents. For the
one-class line `φ` and `ψ` are ratios of consecutive power sums, `−p_j/p_{j+d}` and `−p_{j+1}/p_{j+d+1}`, and a coincidence says the local
ratio is stationary across the window. The rank-four shape is the reason the general rung-`a` condition is a rank-one condition on a
`2 × a` matrix: all its minors are rank-four quadrics sharing the same four-dimensional row space.

What this buys and does not buy: it shows the whole horizon census is the point count of one finite set on one quadric, so every bound
is a bound on `|V ∩ Q|`; the dimension of `Q` is `h − 1`, so dimension counting gives nothing, and only the rank-four structure, which is the
pencil structure of §360, carries information. It does not supply a per-prime count.

## 4. Two things the ratio makes exact

- **Descendants.** Folding splits `ρ` into the polyphase ratios `ρ_e = u_e/w_e`, `ρ_o = u_o/w_o`; a paired certificate is a common dial
  position of the two descendant lines on the same folded set; after `k` ticks, of `2^k` lines. A carrier line's descendants are one
  horizon ratio with different factors `c_i`; coherence of descendants is the mechanism of G3_Ω, and (L1) asks the same of twisted
  certificates, where the twist couples `ρ_e` and `ρ_o` through the ratio `c_i(y)/c_k(y)` at the twist's fibre.
- **Degree.** By Fermat, `#acc + #exact = |V| − Σ_T D(T)^{r−1}` in `F_r`, determined exactly since the count is below `r`; the accident
  count is the moment of degree `r − 1` of the quadric on `V`, and no identity of lower degree sees it (companion note §3).

## 5. The pull-back factor is an ensemble at the fixed prime `[C]`, the one new handle

Fix a horizon pencil `(U, W)`. Its carrier lines `u = c(X)U(X^M)`, `w = c(X)W(X^M)` form a family indexed by `c`, with `deg c < M = 8192`,
all with the same ratio `ρ = U/W ∘ π`. Their clique layers coincide (pull-backs of horizon certificates, `c` cancels). Their **twisted
layers depend on `c`**: a twist at a fibre `y` couples the descendants `(c_iU, c_iW)` and `(c_kU, c_kW)` through `c_i(y)/c_k(y)`
(§267's link `x_0P_q = Q_q`, Lane G's junk-on-the-unseen-clique example with `c(x_0) = 0`). So for each twisted configuration `E` the
witness condition is `P_E(c) = 0` for an explicit polynomial `P_E` in finitely many values of the polyphase components of `c`, with
coefficients in `Z[ζ]` determined by `(U, W)` and `E`. Hence:

`census(c) = clique + #{E : P_E(c) = 0 identically on the stratum of c} + #{E : P_E(c) ≡ 0 mod 𝔭 accidentally}`.

- **Averaging over `c` is legitimate at the fixed prime.** The coefficients of `c` range over all of `F_r`, so by orthogonality
  `E_c[#accidental] = Σ_E Pr_c[P_E(c) = 0] ≤ Σ_E deg P_E / r`, which is below `2^{−100}` for every count of candidate configurations the
  repository has. So **for all but a `2^{−100}` fraction of the carrier lines of any fixed horizon pencil, the census is the
  characteristic-zero census of their `c`-stratum**, provably, at the named prime. This is the first statement at `r` that covers a
  positive-dimensional family of lines with no heuristic.
- **The maximum over `c` is a depth problem in the arrangement `{P_E = 0}`.** A line beats the average only if its `c` lies on
  `2^{126}` of the hypersurfaces `P_E(c) = 0` modulo `𝔭` without lying on them in characteristic zero. The characteristic-zero depth is
  the stratification of `c`-space by exact twisted census, a field-free object: the strata are where polyphase components coincide or
  vanish at fibres (`c` constant, `c(x_0) = 0`, ...), and the extremal lines of the repository (`c = 1`, the π-pencil) are the deepest
  stratum. The accidental depth at a point `c_0 ∈ F_r^{M}` is a conspiracy of `2^{126}` values `P_E(c_0)` all in `𝔭`, which, since the
  `P_E` are polynomials in a few shared coordinates of `c`, requires the family `{P_E}` to acquire a common factor modulo `𝔭` that it
  lacks over `Z[ζ]`. That is a single elimination statement for the family, of the kind §12.3 reached for the one-class line: one
  integer, astronomical height, whose residue modulo `r` decides it.
- **Why this is better shaped than the horizon statement.** At the horizon the accident count is a zero-density statement on a slice
  at density `2^{−124}` with no ensemble. Here the ensemble is `F_r^{M}`, the density statement is replaced by "the maximum depth of the
  mod-`𝔭` arrangement equals its characteristic-zero maximum", and the gap between them is a common-factor question about explicit
  polynomials in `c`, which is algebra in the coefficients, not counting on a slice. It also explains the no-steering result of §400
  from the other side: steering is the choice of `c`, and the per-base cap says the characteristic-zero depth is bounded for every `c`.
- **What it does not do.** It covers carrier lines only, so (L1) is untouched; the one-class pair-poor strata of levels `≥ 2048` have no
  `c` to average over; and the common-factor statement modulo `𝔭` is still a per-prime statement, with the single advantage that it is
  one algebraic object per horizon pencil rather than `2^{124}` accidents.

## 6. Tests `[T]` to run (minutes, conductor-32 model)

1. **Exact `c`-dependence.** For the π-pencil at the conductor-32 model, the polynomials `P_E(c)` for the twisted configurations of
   the first two layers, their factorisation over `Z[ζ]`, and the common factors across `E`: this is the characteristic-zero depth
   stratification. Expected: the deepest stratum is `c` constant, next the strata with one vanishing polyphase component.
2. **Averaging.** At a few hundred primes `p ≡ 1 mod 32`, the census of carrier lines with random `c` against the census at `c = 1`:
   the first should be the clique layer plus the generic-stratum exact census, with Poisson accidents of mean `≪ 1`.
3. **Depth.** The maximal accidental depth over all `c ∈ F_p^{M}` at small primes, by direct enumeration where `p^M` is small, to see
   whether the mod-`p` maximum ever exceeds the characteristic-zero maximum, and at which primes.

**The prize is not proved.**

## 7. `[X]` §5 as an independent ensemble, and the form that survives: subset sums of rank-one matrices on the determinantal cone

**Retraction of §5's "new handle" `[X]`.** With `deg c < M` the polyphase components of `c` are the scalars `c_i`, and after folding to
level 256 the descendants of the carrier line are `((c_i + c_{i+4096}Z)·U(Z²), (c_i + c_{i+4096}Z)·W(Z²))`, carrier lines of the horizon-256
pencil with a *linear* factor of slope `τ_i = c_{i+4096}/c_i`. A rung-`8193` configuration is `π^{−1}(S'') ∪ {x_0}` with `S''` a 130-set of
`μ_{256}` (63 antipodal pairs and four singles, pair-poor at rung two), and it is a certificate for the top line only if **all 4096
descendants** accept `(S'', γ)`, which for distinct slopes `τ_i` is 4096 conditions on one configuration. So lines whose slopes differ
have no twisted layer at all (an exact, field-free statement: a pull-back from level 128 that is not a pull-back from level 256 carries
the clique layer only), and lines with a common slope `τ` are pull-backs of the level-256 pencil `((1 + τZ)U(Z²), (1 + τZ)W(Z²))`.
The ensemble over `c` therefore collapses to the ensemble over horizon-256 pencils `(U, W) ∈ F_r^{256}`, where the average census is
trivially the random model and the maximum is the problem itself. §5's averaging claim is true but empty, and its depth problem is the
original problem in pencil space. What stands from §5 is the coherence requirement, and the reading that steering is the choice of the
horizon pencil, not of `c`.

**The form that survives `[P]`.** For a pencil `(U, W)` on the `N'`-gon with window positions `t, t+1`, put
`g(x) = (U(x), W(x))ᵀ ⊗ (x^t, x^{t+1}) ∈ F_r^{2×2}`, one rank-one matrix per polygon point. The window minor of a configuration is

`D(E) = det Σ_{x∈E} g(x)`,

so **the horizon census is the number of `h`-subsets of the polygon whose sum of the rank-one matrices `g(x)` is singular**: subset sums
of `N'` vectors of `F_r^4` landing on the quadric cone `{ad = bc}`. For the one-class pencil `g(x) = (x^a, x^{a+1}, x^{a+d}, x^{a+d+1})`, four
characters, and `D = p_a p_{a+d+1} − p_{a+1} p_{a+d}`. Three exact consequences:

- *Elementary form.* `det Σ_E g = 0` iff some `λ ∈ P^1` has `Σ_{x∈E} f_λ(x) x^t = Σ_{x∈E} f_λ(x) x^{t+1} = 0` with `f_λ = λ_1U + λ_2W`, so
  `census = Σ_{λ∈P^1(F_r)} #{E : both window sums of f_λ vanish on E} − r·#{E : Σ_E g = 0}`: the list-size sum `Σ_γ L(γ)` written on
  the polygon, with the pencil's members `f_λ = u + γw` as the summation variable.
- *Fourier form on `F_r^4`.* The indicator of the cone has transform `|T|` at `0`, `εr(r − 1)` on the dual cone `{ξ = λ ⊗ μ}` (rank-one
  `ξ`), and `−εr` elsewhere (`ε = ±1` the sign of the Gauss sum). Hence
  `census = C(N', h)/r + (ε/r²)(1 + 1/r)·Σ_{ξ = λ⊗μ ≠ 0} S(ξ) + O(C/r³) − ε r Z_0`,
  where `S(ξ) = Σ_E e(⟨ξ, Σ_E g⟩/r) = [z^h] Π_x (1 + z·e(f_λ(x)x^t(μ_1 + μ_2 x)/r))` is the **linear subset-sum Weyl sum** of the function
  `f_λ·x^t·(μ_1 + μ_2x)` on the polygon and `Z_0` counts configurations with all four sums zero. The per-prime content is exactly the
  square-root cancellation of the signed sum of `S(ξ)` over the `r³` rank-one `ξ`; Cauchy–Schwarz alone loses a factor `r`, because
  Parseval puts mass `r³·C` on the cone.
- *Why the linear sums are not the obstacle.* For a generic function `φ` on the polygon, `|Π_x(1 + e(φ(x)/r))| = Π_x 2|cos(πφ(x)/r)|`
  has log-mean zero and log-variance `π²N'/12`, so a typical `|S(ξ)|` is `2^{±21}` at `N' = 256` while the mean square is `2^{N'}`: the
  Parseval mass sits on the rare `ξ` for which `φ_ξ` maps the polygon into a short interval of `F_r`. The cancellation needed is
  therefore not in the individual sums, which are tiny, but in the signs of the rare large ones along the dual cone, that is, in the
  archimedean concentration pattern of the pencil's values `f_λ(x)·x^t(μ_1 + μ_2x)` as `(λ, μ)` ranges over `P^1 × P^1`. This is the
  cleanest place I can point to where "the prime field has no small subfield" would have to be used: a subfield-valued pencil over
  `F_{q²}` makes every `φ_ξ` concentrated for `ξ` in the subfield, which is where its census comes from.

This section reformulates; it does not close. **The prize is not proved.**

## 8. `[X]` Correction of §1 and §7: the syndromes carry Lagrange weights, so the minor is quadratic in the locator, not in the indicator

*2026-10-19.* The annihilator of `Eval_S(Poly_{<k})` in `F^S` is spanned by `g ↦ Σ_{x∈S} g(x) w_S(x) x^m`, `m < a`, with the Lagrange weights
`w_S(x) = 1/Π_{y∈S, y≠x}(x − y) = x·Λ_T(x)/n`, `T = S^c`; the plain sums `Σ_{x∈S} g(x)x^m` are not in it. Consequently:

- §1's isotropy statement is correct only for the **weighted indicator** `v_S = w_S·1_S`, which depends on `S` through `Λ_T`; it is false
  for `1_S`. The witness condition is a quadratic form in the **e-vector of the holes** (the coefficients of `Λ_T`), as §3 states, and that is
  the form the repository uses (hole calculus §345, Schur-type minors); the scripts of the fold-clock note compute exactly this object.
- §7's "subset sums of rank-one matrices" and the Fourier identity on `F_r^4` built on it are **withdrawn**: `Σ_{x∈S} w_S(x) g(x)` is a
  weighted sum with `S`-dependent weights, not a subset sum, and the four window functionals are linear in `e(T)`, not additive over the
  points of `S`. What stands in §7 is the elementary form `census = Σ_{λ∈P^1} #{E : both window conditions for f_λ} − r·Z_0`, the coherence
  requirement, and the correct form of the obstruction: with `Û, Ŵ` the DFT polynomials of the words, `D(T)` is the `2×2` minor of
  consecutive coefficients of the two products `Λ_T·Û` and `Λ_T·Ŵ` at the window position, which for a monomial line is the Schur-type
  minor `e_{A}e_{B+1} − e_{A+1}e_{B}`.
- The "archimedean concentration" reading of §7 falls with the identity; the `F_{q²}` no-go of the per-prime note (§0.2) does not depend on
  it and stands.

The multiplicative structure that replaces the lost additive one: `e(T ∪ {y}) = (I + yS)·e(T)` with `S` the coefficient shift, so
`e(T) = Π_{y∈T}(I + yS)·e_0` is a product of commuting operators, and `D(T) = Q(e(T))` with `Q` the rank-four form `L_1L_4 − L_2L_3`. There is
no cube to difference over; a Weyl-type treatment would have to be a transfer-matrix statement for a quadratic functional of a product of
matrices, and I do not have one. **The prize is not proved.**
