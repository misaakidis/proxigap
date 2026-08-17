# GEOMETRIC_PRIZE
### The Proximity Prize as geometry: the stage, the shapes, the proved theorems, and the two residues
**2026-08-16.** Companion to `THE_REDUCTION.md` (the analytic chain) and `THE_ANSWERS.md` (the
formal answers). This document is the geometric frame: everything this session proved or
measured, organised as shapes. Round references (R111–R147) point to `notes/`. Conventions:
`𝒞 = RS[𝔽_p, μ_{256}, 128]`, `ρ = 1/2`, `ε* = 2^{−128}`, `p ≡ 1 (mod 256)`, `p ≈ 2^{255}`,
`d = n−k−1 = 127`, agreement written `128 + a` (the rung `a`).

---

## 0. The thesis

> The prize is a single rigidity question about **torsion points on two dual stages** — a torsion
> arc on the rational normal curve (downstairs, char `p`) and an ideal lattice near a Clifford
> torus (upstairs, char 0) — connected by a tower of double covers (the fold). Every attack ever
> found is one of **two geometric mechanisms**: *hiding rank at the boundary of the torus* or
> *pulling families back along the covers*. The prize's `ε*` sits exactly one loop above the
> cover-pulled family, and the two open residues are the two dimensions of torsion rigidity:
> **points** (heights, upstairs) and **varieties** (torsion cosets, downstairs).

---

## 1. The stage: three spaces and the tower connecting them

**(i) `ℙ¹` and the torus.** The domain `μ_{256}` is the 256-torsion of `𝔾_m = ℙ¹ ∖ {0, ∞}`.
The two missing points — **the boundary of the torus** — are where the domain is blind, and
(§4) where the strongest attacks hide.

**(ii) The torsion arc on the rational normal curve (downstairs).** The syndrome space of `𝒞` is
the space of **binary forms of degree 127**; the parity-check columns are the points
`[ℓ_x^{127}]`, `x ∈ μ_{256}` — 256 torsion points on the rational normal curve in `ℙ^{127}`.
**MDS is the classical statement that the RNC is an arc** (any 128 points in general position),
with a 2-adic refinement (§3.6). [R147]

**(iii) The ideal lattice near the Clifford torus (upstairs).** The prime `𝔭 ⊂ ℤ[ζ_{256}]` in
the coefficient embedding is a lattice in `ℝ^{128}` whose near-minimal vectors are **pinned to a
thin shell around the Clifford torus** `(S¹(√m))^{64}` (Parseval `Σ_j|r(x_j)|² = 64m` + the norm
floor `∏_j|r(x_j)|² ≥ p`; total log₂-slack `< 1` across all 64 moduli at the certificate).
Short vectors of `𝔭` are **flat Littlewood polynomials**: ternary, flat on the geometric circle,
vanishing on the arithmetic circle. `𝔭` is literally the kernel of the comparison map between
the two circles. [R137]

**(iv) The tower.** `x ↦ x²` is simultaneously: a degree-2 **covering of rational normal
curves** `RNC_{127} → RNC_{63}` (downstairs), a **block-spin renormalization step** whose exact
list/class recursions were verified operationally (715/715 lift, R139/R140), and descent on the
2-adic tree whose boundary is the domain. Its exactness downstairs is **Maschke** (2 invertible
mod `p`: the involution's Tate cohomology vanishes); upstairs **2 is the unique ramified prime**,
so every rigidity statement lives at 2 (Vandermonde norms are 2-powers; `disc = 2^{896}`;
forbidden flatness). One line: *the prize lives in the discrepancy between the 2-cohomology of
the tower in char 0 (certificates) and its vanishing in char `p` (free folding for the
adversary).* [R136, R139, R146]

The one ring behind both stages: `RS_k` is an **ideal** of `𝔽_p[ℤ/n]` (spectral intervals are
convolution ideals), `𝔭` an ideal of `ℤ[ζ_n]`; both rings are reductions of `ℤ[x]/(x^n−1)`,
split by the same coincidence `p ≡ 1 (mod n)`. **The prize is one question — how many sparse
elements can an ideal coset contain — asked on both sides of one reduction.** [R145]

---

## 2. The objects as shapes

| object | its shape |
|---|---|
| a word `w` | a point of `ℙ^{127}` — a binary form `F` of degree 127 (its syndrome) |
| a list element at agreement `128+a` | an **essential Waring decomposition** of `F`: length `≤ 128−a`, all nodes on the torsion arc, all coefficients nonzero (essential = divisibility-minimal apolar divisor; R133's "padding" degeneracy = non-essentiality) [R147] |
| R125's interpolation criterion | the **apolarity lemma**: `F^⊥` is a complete intersection `(g_s, g_{129−s})`, and **`deg g₁ + deg g₂ = 129` is the MDS distance**; the product-fiber condition `∏T = const` is apolarity to `xy` [R147] |
| an attack class `N(λ)` | a coset of the ideal lattice, weighted by a Gaussian (Theorem A); its bound is **Gaussian domination** = Banaszczyk = reflection positivity's first tool [R111, R146] |
| the crystal | the **pullback along the RNC double cover** of the complete decomposition family downstairs; equivalently a **Bose condensate**: occupation `2^{124.149}` of one mid-dimensional flat whose induced sub-code is the folded RS [R145–R147] |
| the kissing configuration (512) | one free `μ_{512}`-orbit = a **circulant frame whose Gram spectrum is the modulus profile on the circle** (verified exactly); 512 **symmetry-protected midgap states** in the spectral gap `[16, 126]` [R137, R146] |
| the band `(Johnson, capacity)` | the **critical window of a packing-to-covering transition**; `δ*` is a finite-size crossover, the `1/n` rungs are level spacing [R146] |
| `ε* = 2^{−128}` | one loop above the condensate: `√(πn/4) = 2^{3.83}` is the **one-loop determinant** around the antipodal saddle, and the 2.85-bit margin is what remains of it [R111, R146] |

---

## 3. The proved geometry (the theorem ledger, recast)

**3.1 Semistability of the ideal lattice (Theorem 132-A).** For any fractional ideal `I` of
`ℚ(ζ_N)`, every rank-`j` sublattice of `ι(I)` has `det ≥ det(ι(I))^{j/h}`. *Proof shape:* the
Grayson–Stuhler filtration is canonical, hence invariant under the isometry `ζ·` (a signed
permutation), hence an `O_K`-module, hence full-rank — a corollary of **Bost's Prop. 6.1**
(Coulangeon §6). The rank-1 case is the product-formula certificate `‖r‖² ≥ p^{2/64} = 15.83`.
Sharp *exactly* at the prize's own field: `‖ι(1)‖ = √128 = 11.3137 =` the threshold
`(2^{448})^{1/128}` to five decimals. Consequence: `p^{−1/128}𝔭` is a **stable** covolume-1
lattice, so the RSD conjecture applies verbatim, giving the residual `0.0052` against the needed
`6.2147` — margin 2.85 bits, robust down to `log₂p ≥ 181`. Non-example: every real quadratic
field is unstable (needs `disc ≤ 4`) — the roots of unity do real work. [R132]

**3.2 Torus pinning and forbidden flatness.** Near-minimal vectors are torus-pinned (§1.iii),
and exact flatness is forbidden **twice**: 2-adically (`β\barβ = m` forces `(β)(\barβ) = (m)`,
divisible by the odd `𝔭` — impossible) and by rank (a flat profile makes the 512-orbit an
orthogonal system in dimension 128). Frame corollary, measured: **single orbits cannot be tight
frames — the frame defect *is* the profile variance — while multi-orbit shells approach
tightness** (Welch ratios 1.010–1.024 at `h = 8`). Packing, in this problem, is
**spectral-measure balancing on the circle**. [R137, R146]

**3.3 The rung ladder is the border-rank stratification.** The second apolar generator lives in
degrees `≥ 129 − s`, so an attack at rung `a` (support `≤ 128−a`) requires border rank
`s ≥ a+1` — and extremal words minimize: `s = a+1` exactly. Measured at `n = 16`: random words
have the generic rank; the R125 word is rank-degenerate **with its nodes at the poles** and its
availability begins at exactly its rung. **The best attacks hide their rank at the boundary of
the torus; each unit of hidden rank buys one rung.** The two Grand Challenges differ by exactly
one rung (`δ*_{mca} = 125/256`, `δ*_{list} = 126/256`) because a *list* element at rung 2 must
pin **two** coefficients of the form (`e₁` and `e₂` — the `x^{129}` and `x^{128}` matches) and
the boundary/fiber bonus is **one-shot**: one free condition = one rung. [R125, R142, R147]

**3.4 The fold recursion, exact.** `c(x) = a(x²) + x·b(x²)` agrees with `w` at both `±v` iff
`(a,b)` agrees with `(w_e, w_o)` at `v²`: pair-agreement at level `n` **is** interleaved
(`𝒞^{≡2}`) agreement at level `n/2`, in LANDING Def 2.9's error model, verified 715/715. Its
two-level class form (rung 4) is exact and verified cell-by-cell; the level-2 factor is
**certificate-killed** (`Σ_{m≥250} N_m q^m ≤ 2^{−57.9}` — halving dimension squares the
certificate exponent), giving Theorem 141-A:
`N₄ ≤ 2^{64.0}·ρ_{2^{−1/2}}(𝔭)`, hence `≤ 2^{65.5}` under RSD — the second-last rung closed
conditionally with 61.5 bits of margin, Jo26-free. The nome law `q_t = 2^{−1/(t−2)}` is the
coupling flow along the tower; **one rung back is the unconditional sweet spot** (gap
99.6 → 67.0 bits; two rungs overshoot). [R139–R141]

**3.5 The tower conjecture — refuted, and the refutation is geometric.** The full antipodal
tower (`Σ_{j>64}C(128,j) = 2^{126.895}`, 0.105 bits under `ε*|𝔽|`) does **not** nest in one
list: extremal profiles are **deltas** (`{9: 715}` exactly), and the lift preserves delta-ness
(715/715 at exactly `2×9`). The condensate is sharp: all occupation at one level. [R139]

**3.6 The 2-adic arc refinement.** Every consecutive-column minor of the `μ_{2^m}`-DFT is a
Vandermonde whose entry-differences have 2-power norm — **no such minor vanishes mod any odd
`p`**. The char-`p` accidents cannot live in the Vandermondes; they live in **Schur values**
`e_l(B)` on arc subsets — which is where the apolarity criterion put them. Measured inversion:
antipodal node-sets are the *best*-conditioned minors over `ℂ` (exact powers of 2); the crystal
is archimedean-regular — **the attack is a mod-`p` coincidence on maximally well-conditioned
shapes**. [R136]

**3.7 Flats and code-side semistability.** The dictionary row completing 132-A: the
**generalized Hamming weight hierarchy** `d_j = n−k+j` — MDS = the flattest slope profile =
Harder–Narasimhan-extremality for codes. `r` list elements spanning `j` dimensions share
agreement `≤ k−j` (decaying ceilings). Measured flat occupancy of the extremal 715-list:
`F₁ = 1` (projectively generic), `F₂ = 9` = the Bézout scale — **`μ_n` is flat-generic at low
dimensions; its genericity failure is one mid-dimensional condensate flat**, whose induced code
is the folded RS. [R145]

**3.8 Why pure incidence stops at Johnson (Lemma 144-B).** The full collision-moment hierarchy —
all orders `r` — is void above Johnson, and `r = 2` was always its best case
(`τ > n((n−d)/n)^{1/r}` is weakest at `r = 2`). Its weighted completion (the coset LP =
"Banaszczyk for codes", exactly solved) loses `(4/3)^n`; the involution-refined (pair-profile)
LP adds **nothing** (identical optima at `n=16`). **The ~100 domain bits are not in any
symmetry-refined weight statistic — they are algebraic.** [R135, R144]

**3.9 The almost-all-fields theorem (143-A, unconditional).** For all primes in
`[2^{254}, 2^{256}]`, `≡ 1 (mod 256)`, outside density `≤ 2^{−101.7}`:
`max_λ N₃(λ) ≤ 2^{127}`, hence (with the every-`p` rung-≤2 attacks) **the class-framing answer
`δ*_{mca} = 125/256` is two-sided and unconditional on that set**. Geometric content of the
proof: the divisor bound `#{P : r ∈ 𝔭_P} ≤ ⌊64log₂m/254⌋` is a **degree bound on arc-secant
resultants**, whose `D = 0` band *is* the certificate; then exact `θ₃^{128}` shells + PNT + Markov.
[R143]

**3.10 The char-0 qualitative safety theorem (Laurent).** List membership is polynomial
conditions on torsion points of `𝔾_m^N`; **Laurent's theorem** confines the solutions to
finitely many maximal torsion cosets — the crystal-type families. *"Nothing beats the coset
structures" is a theorem over `ℂ`, uniform in the word.* The gaps: effectivity (ESS-type counts
are `deg^{poly(N³)}`) and the mod-`p` transfer against the `w`-union. [R145]

---

## 4. The two residues, as geometry

**Residue 1 — upstairs (points).** For the *given* field: `ρ_σ(𝔭∖0) ≤ 6.2147`. Geometrically:
`ρ_σ` is a function on the compact abelian group `Pic⁰(O_K)` (class group `2^{63.18}` extended by
a 63-dim log-unit torus); primes **Hecke-equidistribute** on it; every proved statement is an
average, and the prize evaluates at one point. The frozen-REM phase diagram (exact: entropy edge
`m* = 126`, saddle `m_{ann} = 92`, `E[Z] = 2^{−114.07}` reproduced independently) shows the
annealed mass sits entirely in typically-empty shells — **no moment method crosses from density
to pointwise**. Physics form: the certificate opens a spectral gap `[16,126]`; units are the 512
symmetry-protected midgap states; **RSD = "no accidental impurities in the gap" = "among stable
flat tori, the cubic torus is hottest at every time"** (Kac's question in the needed category).
Arithmetic tools cover `m ≤ 31` of the gap; the saddle sits at 92. Routes: RSD (margin 2.85);
Open 140-A′ (`ρ_{0.707} ≤ 2^{63}`, gap 70.8, needing only `N_m ≤ 2^{m/2+66}` on `[20,400]`);
or the explicit non-divisibilities `p ∤ 𝒩_m` (shell resultants). [R111–R143]

**Residue 2 — downstairs (varieties).** The all-words statement: **classify the forms that are
special relative to the torsion arc.** The corpus's complete list of specialness mechanisms:
boundary-hiding (rank at the poles; buys rungs one-per-rank-unit) and cover-pulling (the
crystal). The safety half at rung 3 = *the stratified apolar problem*: for each border rank
`s ∈ [4,64]`, essential torsion decompositions of `(g_s, g_{129−s})`-forms at length `≤ 125`
number `≤ 2^{127}`. **Theorem 151-A settles the strata `r ≤ a` at every rung `a` (list `≤ 1`, unconditional,
verified — the first all-words statement above Johnson for a fixed smooth domain; sharp at the
border-rank ladder, where the C.5 words sit at `r = a+1`).** The needed general input is **effective positive-dimensional torsion
rigidity** — quantitative Laurent / effective Manin–Mumford for interval-spectrum varieties,
uniform in the form — the variety-chirality partner of the point-chirality Bogomolov property
(Amoroso–Dvornicich) that the attack half already uses. [R145, R147]

---

## 5. The endgame, stated in the frame

> **To prove the prize geometrically:**
> 1. *(points)* Show the ideal-lattice point of `Pic⁰` is not an impurity: `ρ_σ(𝔭∖0) ≤ 6.2147`
>    — via RSD (now applicable by semistability), or the shell inequality 140-A′, or the
>    non-divisibility list. Unconditionally proved today for all but `2^{−101.7}` of admissible
>    fields (143-A).
> 2. *(varieties)* Show boundary-hiding and cover-pulling are the **only** specialness mechanisms
>    at quantitative strength: every binary form of degree 127 has `≤ 2^{127}` essential
>    torsion-node decompositions of length `≤ 125`, with the cover-pulled condensate
>    (`2^{124.149}`) extremal — one loop (`2^{2.85}`) to spare.
>
> Both are torsion rigidity; the first is 0-dimensional (heights of arc points), the second
> positive-dimensional (torsion cosets of decomposition varieties). The fold transports each
> statement between levels exactly (Maschke downstairs, ramification-at-2 upstairs), the base of
> the tower is inside Johnson (a theorem), and `ε*` was set at the one-loop value of the fixed
> point — the prize asks whether the semiclassical expansion of the fold instanton is one-loop
> exact.

## 6. FRI, run: the protocol as geometry (three verified laws) [R148]

FRI was executed at prize shape (`μ_16 → μ_8 → μ_4`, full challenge sweeps, exact distances):

1. **Bad challenges lie ON the arc** (exact): a half-agreed pair collapses under folding iff the
   challenge `β` equals the surviving arc point (measured: exactly one `β`, the predicted one).
   Generic words have **zero** bad challenges out of `p`, and folding *increases* their distance
   to capacity-max. FRI is sound because the verifier samples projection centers off a
   measure-`n/p` torsion arc.
2. **The attack is the RG-covariant solution** (exact): `fold_β(x^r − λx^{r−1}) =
   y^{r/2} − (λβ)y^{r/2−1}` identically — the C.5 family is the self-similar family of the FRI
   dynamics, surviving every challenge with the pinned value flowing `λ ↦ λβ`, and dying exactly
   at the blind level the availability law predicts.
3. **MCA is line–tube incidence**: the fold sends a word to a *line* in the downstairs space;
   `ε_mca`-failure = a line carrying `> ε*p` points of the `δ`-tube of the code. The prize's MCA
   challenge is an incidence theorem between affine lines and tubes around arc-secant strata —
   generic lines miss the tube entirely (law 1); covariant lines run along it (law 2).
4. **FRI is an FFT with a randomized twiddle** [R154]: each fold is a butterfly stage with the
   rotation replaced by one random global `β`; **the bad challenges are the honest twiddles**
   (the twiddle alphabet *is* the torsion — Law 1 upgraded). The tower implements bit-reversal
   one stage at a time: the R149 spectral tries and the domain-side crystal tower are
   **bit-reversal duals**. The two attack mechanisms are the two twiddle-invariances: the
   crystal has *zero angular content* (`p_odd ≡ 0` — nothing to destroy), the fiber has
   *torsion-valued angular content* (`e_b ∈ μ_n` — mapped within its own value set,
   `λ ↦ λβ`). Angular = archimedean chirality; radial = 2-adic chirality. One variable unifies
   both halves: `H` (half-pairs) `= k(u)` (Theorem A's Gaussian energy) `=` the angular
   deviation `=` the descent-escape parameter — the classes-side residual and the words-side
   remainder are weighted counts over the same variable. Proposed lever: the **all-words
   Banaszczyk** `Σ_c q^{H(c)} ≤` budget (the `q^H` weight is exactly what R144's unweighted LP
   lacked).

## 7. Sufficient and necessary statements, in the frame [R148]

**Equivalence spine:** `δ*_{mca} = 125/256` ⟺ crystal class + residual under budget — with the
**ternary sub-residual bound necessary** and the full `ρ_σ(𝔭∖0) ≤ 6.2147` sufficient (the gap is
only the Banaszczyk relaxation; both hold under RSD). `δ*_{list} = 126/256` ⟺ two-pinned classes
`≤ 2^{127}` (Theorem 141-A machinery). Protocol-native: the prize = *every affine line either
meets the tube in `≤ ε*p` points or is correlated.*

**Sufficient ladder (downstairs):** S1 list bound ⟸ S2 stratified apolar bound (strata
`s ∈ [4,64]`; `s ≤ 3` by candidate 147-A) ⟸ **S3 the two-mechanism classification** (every
excess-decomposition form is boundary-degenerate or cover-pulled — the geometric endgame) and,
protocol-native, **S4 RG-rigidity — classified at the family level (R149, corrected R150)**: in
the coefficient domain `fold_β(x^e) = β^{e mod 2}x^{⌊e/2⌋}` (bit-drop), so **every** monomial
cluster `F_T` is fold-covariant, `F_T → F_{⌊T/2⌋}` with the R125 fiber recombination; exponents
merge at trie-collision time `msb(e⊕f)+1`; **high clusters are forever-high and trie width is
monotone** (both proved) — the attack space is finite-dimensional and explicit at every level,
with count ceiling `2^{126.895} < 2^{127}`. At the **word** level, a cluster word's fold-orbit is
the explicit affine line `λ′_g(β) = A_g + B_g β`, and survival = incidence of that line with the
good locus: **β-sweep (`B ∦ A`) survivable (C.5: 40/97 measured), β-freeze (`B ∥ A`, e.g.
both-odd pairs) dead (0/96 measured)**. The remaining all-words content is **N4′**: the per-level
incidence bound for these fold-lines — `ε_mca`-shaped one level down, iterating to a
Johnson-provable base; self-similar, exact, in named coordinates. **Upstairs:** U1
RSD (margin 2.85) ⟸ U2 = 140-A′ (rung 4, 122 bits of room) ⟸ U3 = the explicit shell-resultant
non-divisibilities.

**Necessary tests:** N1 condensate subcritical (holds, 2.85 bits); N2 the ternary sub-residual
(genuinely necessary); N3 no mechanism-stacking (supported by the tower refutation); N4
fold-covariance of any surviving attack (law 2's converse — what makes S4 the right target).

## 8. Status ledger

| statement | status |
|---|---|
| attack sides, both challenges (`2^{251.66}` sets at `t=2`; `2^{243.66}` list at `t=1`) | **PROVED**, executable, every `p` |
| `δ*_{mca} = 125/256` (class framing), almost all admissible fields | **PROVED unconditionally** (143-A, density `≤ 2^{−101.7}`) |
| given-field class safety at `125/256` | **RSD** (margin 2.85 bits; RSD applicable by 132-A) |
| rung-4 closure `N₄ ≤ 2^{65.5}` | **RSD**, Jo26-free, margin 61.5 bits (141-A) |
| `δ*_{list}(m=1) = 126/256`, structured side | **RSD** (margin ~66 bits), same almost-all coverage |
| char-0 qualitative all-words safety | **THEOREM** (Laurent), non-effective |
| low-rank strata all-words safety (`r ≤ a` at rung `a`, list ≤ 1) | **PROVED** (Theorem 151-A, Prony form; verified incl. far-from-code empty lists; sharp at the border-rank ladder) |
| fold-covariant attack classification (S4) | **family level SOLVED** (all clusters covariant; tries; monotone width; ceiling `2^{126.9}`); **word level = explicit affine-line incidence** (sweep/freeze dichotomy measured) [R149–R150] |
| full all-words safety (either challenge) | **OPEN** — residue 2 = N4′: the per-level fold-line incidence bound (+ CA↔MCA bridge) |
| unconditional given-field residual | **OPEN** — gap 99.6 bits (67.0 at rung 4) — residue 1 |

## 9. Terminal synthesis [R150–R166]

The campaign's last arc: **Kraft** (155-A: pair-spread elements satisfy `Σ2^{−H} ≤ 1`, the
positivity method's entire yield); positivity **closed on both flanks** (156-A proof + the
limit-cone infeasibility at `n ≥ 48`, whose generators are Pascal's row `(1,−2,1)`); the
**Littlewood–Offord unification** (both terminal statements are max-fiber problems; the crystal
is the Erdős/Sperner extremal = Pascal's middle layer; the certificate is Halász's dispersion
input; fibers are exactly 1 for `m ≤ 3`); the **three-anchor placement** (RSD, effective
Laurent, effective measure rigidity — one shared pointwise-vs-average edge, passing between the
prize's last two rungs, one lattice spacing wide); and the closures with reasons (compression is
categorically impossible in word space; the sharp-constant program is single-tracked to
increment-space inverse-LO stability at `(1+2^{−2.85})`-precision, with rung 4 first via sparse
Halász). Companion documents: `THE_ANSWERS.md`, `THE_REDUCTION.md`, `INTUITIONS.md`; rounds
R111–R166 in `notes/`.

## 10. The self-similar picture and the ℓ¹ correction [R167–R169]

The safety half's geometry, in its final and most elementary form: the fiber landscape
`λ ↦ N_m(λ)` is the counting measure of a **self-similar set with overlaps** — the IFS
`x ↦ (x+ε)/α` with ternary digits, of which the Sierpiński gasket is the `α = 2` member and
balanced ternary (`α = 3`) is the separated member. The fold is the IFS, the relations are the
overlaps, **and the fiber is the multiplicity of the coding map**. Two consequences:

- **The right norm is ℓ¹ (Thm 169-A, proved).** A same-weight collision needs an even number of
  odd coordinates, and a relation `d` first collides at weight `μ(d) = ‖d‖₁/2` — not `‖d‖²/4`.
  Fibers are exactly 1 below `½·min‖d‖₁`. This is the tiling/taxicab bound that gives
  space-filling curves their bounded multiplicity, and it is exact at the threshold where the
  ℓ² criterion is not. At prize scale it moves the fiber-1 range from `m ≤ 35` to `m ≤ 49`, and
  it re-poses the needed certificate as a **sparsity** statement — *no ℤ-relation among the `αⁱ`
  of small support and small entries* — whose downstairs form is the arc/MDS property.
- **The two rungs are two frontiers of the same classical theory.** Rung 4 is Hochman's
  exponential-separation theorem (our certificate *is* its hypothesis) awaiting effectivisation;
  rung 3 is the `L^q, q → ∞` endpoint of Shmerkin's theorem, open even for Bernoulli
  convolutions. A fourth anchor, and the sharpest: the last lattice spacing of the prize is the
  gap between the **entropy dimension** and the **`L^∞` dimension** of a self-similar measure
  with overlaps.

## 11. The dynamical frame [R170]

The fold `f(z) = z²` is a **power map** — one of the three exceptional families whose Julia set
is smooth, not fractal — and `J(f)` is the unit circle. **The FRI domain is `f^{−k}(1)`, the
backward orbit of the fixed point**, which equidistributes to the Brolin–Lyubich measure of
maximal entropy (Haar on the circle); equivalently the domain is the Fekete point set,
`disc(xⁿ−1) = ±nⁿ`. *This is why the fold recursion is exact and lossless:* a power map has no
chaotic set to lose information into. Three consequences:

- **The fold is also a Newton map.** `N_{z²−1}(z) = (z+z^{−1})/2` is conjugate to `f` by the
  Cayley transform, which carries the roots `{1,−1}` to `{0,∞}`. So the two Newton/Fatou basins
  *are* the boundary strata, and the two attack chiralities have one dynamical name:
  **Fatou-escape (boundary-hiding) versus Julia-covering (the crystal).** Degree 2 is the unique
  degree where a Newton map is also a power map (Cayley 1879).
- **The involution quotient is Chebyshev**, `T₂` on `[−1,1]`, and the quotient node set is
  Chebyshev–Lobatto — the classical optimal interpolation nodes. The domain is LO-optimal
  upstairs and Chebyshev-optimal on the quotient.
- **The certificate is AM–GM on a discrete Mahler measure, and its looseness is exactly `e^γ`.**
  Relations are sparse height-≤2 polynomials `D` with `p | Res(D,Φ_{2h}) = ∏_j D(ζ^j)`, and the
  roots of unity are the fold's equilibrium sample, so `log|Res| = h⟨log|D|⟩`. Measured: the
  index term `Res/p` is **1** (the shortest relation generates `𝔭`), so *all* the looseness is
  the AM–GM flatness defect, whose value is the random-polynomial Mahler gap `e^γ = 1.781`.
  **The ℓ² certificate route is thereby priced and closed at 0.83 bits/coordinate** — and the
  standing belief that short vectors of `𝔭` are flat Littlewood polynomials is *not* supported:
  they are flatness-typical.

## 12. The elementary layer and the extremal classification [R171–R177]

The criterion, in three lines: `⟨f,g⟩ = Σ_x f(x)g(x)x` is the dual pairing for `RS[μ_n,k]`, so
the dual codewords supported on `S` are `P_T·h` with `T = μ_n∖S`, and **`w` agrees with a codeword
on `S` iff `Σ_j c_j(T)·W_{j+1+l} = 0`, `l = 0…a−1`** — a *linear condition on the coefficients of
a monic degree-`d` divisor of `X^n − 1`*. Everything below follows.

- **The crystal, built (R172):** at rung 1, `|T|` is odd, so `P_T = (X−y₀)Q(X²)`; imposing the
  `(n−k)/2` conditions `W_{2i+2} = y₀W_{2i+1}` makes every antipodal `T` valid — list
  `C(127,63) ≈ 2^{125}`, hence `δ*_list ≤ 126/256`, with no Johnson bound. **Rung 2 dies by
  parity:** `|T|` even ⟹ fully pairable ⟹ the two conditions force `deg W ≤ k+1` ⟹ the attack
  collapses into the code.
- **Proximity gaps are arc geometry (R171, Thm 171-A):** the syndrome map is linear and sends a
  single error to a point of the moment curve, an **arc** (= MDS = maximal spark); hence if
  `3t ≤ n−k` a line is fully `t`-close or has at most `t+1` `t`-close points — optimal constant.
  The classical arguments are one family indexed by *order*; the prize is the `∞`-order version.
- **The crystal is not unique (R174, classified in R177-B):** there are exactly `1+n` degree-2
  pullback structures — the fold and `n` Joukowski/Chebyshev maps — because the Möbius stabiliser
  of `μ_n` is **dihedral of order `2n`**. All the same size, all pure.
- **Purity is the right functional (R176):** the T-count is maximised by a single spike (5005,
  143× the crystal) whose list is **1**; in the *list* the crystal is isolated by ~6×. So
  stability splits as **151-A/177-C (impure ⟹ list ≤ 1) [proved] + 174-A′ (pure and large ⟹
  pullback) [open]**.
- **Sierpiński, placed exactly:** the *count* is Pascal for all `1+n` crystals; the *invariant* is
  "degree-2 Möbius pullback"; the dyadic/bit-reversal geometry is that invariant's shadow in the
  **fold coordinate only** — the inversion crystals' basis `X^{m−i}(X²+c)^i` puts Pascal in the
  change of basis instead. The hidden structure is the quotient, not the dyadic tree.

## 13. The placement layer: one LP at two scales, on one flag [R178–R186]

The last arc turned outward, and the geometry closed into a single picture.

- **The certificate is rank-1 stability.** After normalising `𝔭̃ = p^{−1/h}𝔭`, the AM–GM
  certificate `‖d‖² ≥ p^{2/h}` *is* `λ₁(𝔭̃) ≥ 1` — the rank-1 case of 132-A's semistability. One
  condition, two ranks. And `ℤⁿ` sits exactly on that stability floor (`λ₁ = 1`), so **RSD says
  the worst stable packer is the hottest torus**; the prize's lattice sits a bounded `e^γ` above
  the floor with the *same kissing number* (`2h`: one free Galois orbit versus the coordinate
  cross), and its heat deficit is **one shell at two radii** — measured, `corr(λ₁², Θ) = −0.946`.
  `e^γ` is thereby one constant with two signs: the cap on the certificate route (§11) and the
  fuel for the RSD route. What the prize needs is **local RSD at one point with factor 7.18**
  (Conjecture 181-A), verified at rank 8 with thin margin.
- **Both open halves are sphere-packing LP.** The discrete side lives on the **Johnson scheme**
  of the slice (Eberlein → Gegenbauer, the sphere), the continuous side in `ℝ^{128}`
  (Hermite/Gaussian, Cohn–Elkies); both assert *the `n`-fold convolution of the 1-D case is the
  maximum* — Sperner's middle layer discretely (the crystal **is** that layer, and `ρ = 1/2` is
  what centres it), `θ₃ⁿ` continuously. The hinge is Vandermonde (`ΣC² = C(2n,n)` = the LO second
  moment = a lattice count), the bridge is Banaszczyk, the joining limit Krawtchouk → Hermite —
  which *is* Johnson's `√ρ`.
- **Generic tools are priced and dead.** Extremal set theory is vacuous by 128 bits; the Li–Wan
  sieve's expansion *is* Theorem A and its dense telescoping is measurably absent sparsely
  (3.4× cancellation, not `√`; assembly 54× incoherent — the extremum is constructive
  interference at `b = 0`); the ℓ⁰/sparse-flatness flank reproduces `e^γ` and closes. The
  crystal meanwhile arrives independently from every formalism — Sperner layer, `b = 0`
  interference (`70 = C(8,4)`, Lam–Leung), level-1 dyadic σ-algebra — the extremal
  classification (177-B) is over-determined.
- **The substrate is one flag.** `𝔽₂[ℤ/2^v] = 𝔽₂[u]/(u^{2^v})` is a local **chain ring** whose
  unique composition series contains the fold kernels at the dyadic positions
  (`x^{2^j}−1 = u^{2^j}`); the Boolean lattice, the additive CA, the Sierpiński gasket and the
  Sierpiński curve are its containment order, regular nilpotent, multiplication table and flag
  traversal. In char `p` the flag **shatters into `2^v` character lines** — the adversary's
  freedom and the certificate's rigidity are the two reductions of one ℤ-algebra. The tower's
  entropy ledger is exact (*emit one, drop the ruler*: `s₂(t+1) = s₂(t)+1−v₂(t+1)`), and the
  `1+n` crystals are `1+n` space-filling curves permuted by the dihedral group — only the fold's
  is the FFT/bit-reversal one.

## 14. The analytic chain and the two completions [R187–R211]

The final arc (analytic-only) proved twenty-six reductions ending at one object seen at its two
places — the cyclotomic unit structure of `ℤ[ζ_{256}]`:

- **Upstairs**: the ideal lattice is a free lattice field on `ℤ/h` (189-A); stability is
  *automatic* (`Q_c ≥ |N|^{1/m} ≥ 1`, 195-C); the principal class is extremal (197-B); the
  moduli of twists is a compact torus (Dirichlet, 196-A); Poisson makes the cold side
  sufficient (191-A); the Gibbs variational principle plus floor localization (193-A/194-B)
  reduce everything to the **floor layer = torsion × units × the `(1−ζ)`-chain** (196-B); the
  budget is a theta of the **log-unit lattice**, convergent by Amoroso–Dvornicich (196-C), with
  the exact defect law linear (`v_min ≈ (R−1)/m`, 211-A). Given field: closes for Hecke-typical
  profiles with `e^{−9}`-grade room, exceptional measure `2^{−125}`-grade (210-B). Uniform:
  saturates at the knife edge `1.93` vs `1.97` (211-B).
- **Downstairs**: the fold transfer is exact and type-preserving (192-A) with the crystal as its
  Vandermonde fixed point (198-A); the transfer reweights Prony nodes (199-A); balance is a
  conserved quantity (200-A); the count is one linear form on subset-products (201-A); the
  assembly reduces to Möbius-twisted subset-product fibers (202-B) with **local rigidity**
  proved (203-B: differences ≤ 64 are antipodal exchanges) and **the crystal's fiber pure,
  unconditionally** (205-B: `1+63 ≤ 2·(s/2)` — the rigidity threshold is the prize's own `d`);
  fibers' skeletons live in a pinned 32-dim space (206-A); cliques cap at 32 modulo one
  **torsion-evaluation determinant** (207-A), whose non-vanishing is a **parity of tropical
  assignments on the dyadic tree** (208-B) — pure `v₂`-combinatorics in the chain ring, to which
  the whole split locus degenerates mod `𝔮` (209-B).

**The knife-edge triad**: the crystal margin (one loop, R111), the rigidity threshold
(`d = 2(s/2)−1`, R205), the unit-shell budget (`1.93/1.97`, R211) — the prize sits exactly one
loop above every structure found, three independent ways. **The two open gates**: the parity
gate at the ramified prime 2; the regulator/covolume at the archimedean places — the two
completions of one unit group, with the product formula between them.

**The prize, for a given field and in full quantifier strength, is not proved.** The geometry
says exactly what remains: two torsion-rigidity statements, one per dimension, on two dual
stages joined by a tower of double covers — now recognisable as the **discrete and continuous
cases of one sphere-packing linear program** (174-A′ on the sphere, 181-A in `ℝ^{128}`), with
R168's alignment/clique bound as the rung-4 combinatorial core.

---

*Sources: rounds R111–R147 in `notes/PRIZE_PROOF_ROUND*.md`; the analytic chain in
`THE_REDUCTION.md`; formal answers in `THE_ANSWERS.md`; experiments in `experiments/`. Fences
and verification scope for every claim are in the respective round notes; candidate/measured
items are marked as such above.*
