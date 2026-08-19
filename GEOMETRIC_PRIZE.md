# GEOMETRIC_PRIZE
### The Proximity Prize as geometry: the stage, the shapes, the proved theorems, and the two residues
**2026-08-16, expanded 2026-08-18 (§§15–21).** Companion to `THE_REDUCTION.md` (the analytic chain) and `THE_ANSWERS.md` (the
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

> **UPDATED BY ROUND 357 (2026-08-19).** Read `notes/PRIZE_PROOF_ROUND357_20260819.md` with
> this section. In the current language an FRI round **is** the MCA pencil (so 331-A1 gives *one
> bad `β` per witness set*, generalizing law 1); **all conditionality lives in round 1** — after
> one fold the relation lattice is provably ternary-free (337-B) and the antipodal family has
> dropped `66` bits below the allowance; law 2's covariant attack keeps its torsion discount only
> with probability `≈ n/2p = 2^{-248}`; T4 is the **line-decoding** object in counting
> coordinates; and [ABF26] Table 5's `δ^* = 0.492` belongs to the *deployed* instance, not to ours.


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


## 15. The sphere-packing frame: the rung, the ruler, and the cliff [R274–R275]

**15.1 The coordinate.** Stop measuring distance and measure **agreement minus dimension**:
`a := (n − δn) − k = (1−ρ)n − δn`. This is not a new object — it is the literature's gap-to-capacity
`η = 1−ρ−δ` in integer units, `a = ηn`, quantised because [ABF26] Rem. 4.2 says distances are
multiples of `1/n`. In this coordinate the whole prize is four integers wide: capacity `= 0`,
Elias `= 1`, `δ*_list = 2`, `δ*_mca = 3`, **Johnson `= 53`**. Everything the community has proved
sits at rung `≥ 53`.

**15.2 The list is a packing.** Two codewords agree in `≤ k−1` places, so the agreement sets of one
word are `(k+a)`-subsets pairwise meeting in `≤ k−1` points:

> the rung-`a` list **is** a binary constant-weight code `A(n,\,2a+2,\,k+a)`; at `a = 1` it is an
> **independent set in the Johnson graph** `J(n,k+1)`.

Three classical bounds coincide here to within `0.02` bits — Hoffman's ratio bound on `J(n,w)`
(`C(n,w)/(n−w+1)`), the clique–coclique bound, and the shadow count `C(n,w−1)/w` are the *same
number*. The packing picture is exact and its bound is essentially tight.

**15.3 The combinatorial floor — why packing is the wrong problem.** Label the ground set by `𝔽_q`,
`q` the least prime `≥ n`, and pin the first `a` power sums; Newton's identities make every fibre a
code of distance `2a+2`. Hence `A(n,2a+2,k+a) ≥ C(n,k+a)/q^a` — at the prize, `2^{235.62}` at rung 2,
within `3` bits of the packing bound and **`108.62` bits above the allowance `2^{127}`**.

> ### The packing bound is not weak; the packing **problem** is the wrong problem. Of the `116.66`-bit cliff between rung 1 and rung 2, **at least `108.62` bits are invisible to every combinatorial method** — LP, SDP at any level, exact clique — because a family that large genuinely exists. It just is not anyone's list. **The 108 bits are the price of the word.**

**15.4 The cliff, drawn.** In the coefficient coordinates `(e_1,…,e_m)` the divisor cloud is flat in
exactly one direction — `e_m = ∏T` takes `n` values, not `p` — so it is a stack of `n` **pancakes**.
Rung 1 lays a hyperplane parallel to a pancake and takes all of it (`2^{243.66}`). Rung 2 must cut
across, at a full field element — except along the **ridge** inside each pancake, the
antipodally-symmetric divisors, where `e_1` is also `μ_n`-valued: the crystal, `2^{123.17}`.

> ### **The cliff is pancake → ridge: a `120.49`-bit face, with the prize's allowance sitting `3.83` bits up it.** The whole open question is whether that face is empty.

---

## 16. The branch divisor: the moduli of an attack [R279–R280]

**16.1 What a branch divisor is.** A degree-`d` map of curves is `d`-to-1 over almost every point;
over finitely many it folds. Those images are the **branch points**, and the **branch divisor** is
their formal sum with multiplicities. Riemann–Hurwitz for `ℙ^1 → ℙ^1` of degree 2 reads
`−2 = 2(−2) + Σ(e_i−1)`, so `Σ(e_i−1) = 2`: **exactly two branch points**, and for a quotient by an
involution they are its two fixed points. Concretely `z ↦ z^2` branches over `\{0,∞\}`, and the
Joukowski map `z ↦ z + ζ/z` — the quotient by `z ↦ ζ/z` — branches over `\{\pm\sqrt ζ\}`. *Fold a
sphere onto itself and the crease has two endpoints; where you put them is the entire freedom of the
fold.*

**16.2 Where it comes from here.** Extend an `(m−2)`-set `B` by a **pair**. The membership condition
becomes bilinear,

> `Λ(P_{B+y_1+y_2}) = γ − β(y_1+y_2) + α\,y_1y_2`, `(α,β,γ) := (Λ P_B,\;Λ zP_B,\;Λ z^2P_B)`,

so `y_2 = σ_B(y_1)` with `σ_B = \begin{pmatrix}β&−γ\\ α&−β\end{pmatrix}` — **trace zero, hence an
involution** (as it must be: the condition is symmetric). Its fixed points solve
`αy^2 − 2βy + γ = 0`, so

> `(α:β:γ) = \big(1 : \tfrac12(y_++y_-) : y_+y_-\big)` — **the point of `ℙ^2` *is* the fixed pair**,
> and `ℙ^2 = \mathrm{Sym}^2(ℙ^1)` is the moduli space of degree-2 covers of the line.

Hence `Ψ_Λ : B ↦ \{y_+,y_-\}` is the **branch-divisor map**, and R278's determination map
`φ(B) = Λ(zP_B)/Λ(P_B)` is that pair's **centre of gravity**. First order gives the mean; second
order gives the pair.

**16.3 The classification, as a statement about where a crease may lie.**

> ### **Theorem (280-A).** `σ_B` preserves `μ_n` — i.e. `B` is one of the free structures — **iff its branch divisor is either an antipodal pair (`y_+ + y_- = 0`, i.e. `β = 0`) or the polar pair `\{0,∞\}` (`α = γ = 0`).**
>
> | branch divisor | mechanism | the crystals |
> |---|---|---|
> | antipodal, **centre of gravity `0`** | **cover-pulling** | the `n` Joukowski/inversion crystals |
> | `\{0,∞\}`, **at the removed poles** | **boundary-hiding** | the fold crystal |

This is §4's two-mechanism classification, derived in six lines from a sum of reciprocals. The two
mechanisms are not two ideas: they are **the two ways a pair of points can have a degenerate centre
of gravity** — vanishing, or escaping to the boundary. And `1+n` is not a coincidence: it is the
number of involutions in the dihedral stabiliser of `μ_n` (R177-B), each a single explicit point of
`ℙ^2` — `(0:1:0)` and `(1:0:−ζ)`.

**16.4 One object, three old names.** The `g`-invariant `P(ρ)/P(−ρ)` (R202/R226-A), the Joukowski
crystals (R174) and the Chebyshev quotient (R170) are the involution, its branch divisor, and its
quotient map. Summing `y` with its reciprocal *is* the quotient; the branch points are where that
sum is stationary; on the circle the quotient lands on Chebyshev–Lobatto nodes.

---

## 17. The vanishing sum: the crystal classified, and the two gates made one [R281]

**17.1 The complex form.** On the circle `\bar t = t^{-1}`, so `\overline{e_1} = e_{m−1}/e_m` and
`|e_m| = 1`. The crystal's reciprocal identity `e_1e_{m−1} = e_m` therefore reads

> ### `|e_1(T)| = 1` — **the crystal is the locus where the centre of gravity lies *on* the unit circle.** Generic `T` has `|e_1| ≍ \sqrt m` (a random walk); the crystal cancels every vector but one.

**17.2 The classification, unconditional and two lines.**

> **Theorem 281-A.** For `n = 2^v` and `a : ℤ/n → ℤ_{≥0}`: `\sum_i a_iζ^i = 0` **iff**
> `a_i = a_{i+n/2}` for all `i`. *Proof:* `[ℚ(ζ):ℚ] = φ(2^v) = n/2` makes `\{1,…,ζ^{n/2−1}\}` a
> `ℤ`-basis, and `ζ^{n/2} = −1`; group terms and read off coefficients. ∎
>
> **Corollary 281-B.** `T ⊆ μ_{2^v}` has `\sum_{t∈T}t ∈ μ_n ∪ \{0\}` **iff `T` is a crystal.**

*(The `p = 2` case of Conway–Jones/Lam–Leung; the general theorem is not needed.)* This settles
**Open 174-A′ at the archimedean place** — the statement the campaign carried for a hundred rounds —
with no averaging, no moment, no theta. And it explains why every moment method failed: **the true
statement is a vanishing-sum classification, and vanishing sums are invisible to any bound that sees
only magnitudes.**

**17.3 The transfer, named.**

> **Corollary 281-C.** In `𝔽_p`, `e_1(T) ∈ μ_n` holds **either** because `T` is a crystal (the char-`0`
> reason) **or** because `𝔭` divides a nonzero height-one element of `ℤ[ζ]` of support `≤ |T|+1`.

> ### **The two gates were never two.** The downstairs all-words gate reduces to the upstairs certificate: the classification is a theorem of characteristic zero, and the adversary's only escape is a sparse `𝔭`-divisibility — precisely what the certificate forbids. Prove the sparse-relation statement and **both halves close together**.

---

## 18. The exceptional point: where angular meets radial [R281]

With `n−k` even, `|T| = n−k−a` has the parity of the rung: **odd rungs carry an exceptional point,
even rungs do not.** That is the alternation the campaign kept meeting — crystal at rung 1, parity
death at rung 2, crystal again at rung 3.

For an odd crystal `T = \{y_0\} ⊔ \{\text{pairs}\}`, with `P_T = (z−y_0)\,Q(z^2)`:

| | the pairs | the exceptional `y_0` |
|---|---|---|
| angular (archimedean) | cancel exactly; contribute `0` to `e_1` | carries the **whole** phase, `e_1 = y_0` |
| radial (2-adic) | contribute `∏(−t^2)`, a **square** — the fold's image | one unpaired factor |
| ultrametric (the tree) | matched sibling pairs at level 1 | **the unique unmatched leaf** |

> ### The odd point is the **defect of a perfect matching** on the dyadic tree and, at the same time, the **unit-modulus centre of gravity** on the circle. The two topologies meet at exactly one point of `T`.

And the one-loop split falls out of that meeting: **`\log_2 n` bits of angular freedom** (which leaf
is unmatched, i.e. which phase) against a **Gaussian `\sqrt{πn/4}` of radial freedom** (which pairs).
The prize's margin is one angular degree of freedom weighed against a Gaussian of radial ones.

---

## 19. Pascal: the arithmetic of the radial face

Every constant in this problem is a binomial coefficient evaluated somewhere on Pascal's triangle,
and each of Pascal's classical identities plays one structural role.

| identity | where it acts |
|---|---|
| **Pascal's rule** `C(n,k) = C(n−1,k−1)+C(n−1,k)` | the **point** recursion: include or exclude one domain point — additive, within-level. *(**Corrected R346**: this is NOT the fold. The fold is the level recursion `θ_h = θ_{h/2}²+ξ_h` — quadratic, between-level, the `2^j`-th power of the CA generator `1+σ`. Pascal adds; the fold squares.)* |
| **Vandermonde flag identity** `C(n,k{+}a)C(k{+}a,k) = C(n,k)C(n{-}k,a)` | R274's shadow bound and the `C(n{-}k,a)/n` legality criterion — *the attacker's free ride is legal iff `C(n{-}k,a) ≤ n`, i.e. only at `a = 1`* |
| **Vandermonde convolution** `\sum_k C(a,k)C(b,r{-}k) = C(a{+}b,r)` | the assembly mass (R264's two-pool sum; R192's `35 = \sum C(4,k)C(3,3{-}k)`) |
| **Sperner's middle layer** | the crystal itself — and `ρ = 1/2` is exactly what centres it |
| **central binomial** `C(2m,m) = 4^m/\sqrt{πm}` | **the one loop**: `2^{127}/C(127,63) = \sqrt{πn/4} = 2^{3.83}` — the entire margin |
| **`\sum_k C(n,k)^2 = C(2n,n)`** | the hinge between the discrete and continuous LPs; the Littlewood–Offord second moment; a lattice point count |
| **Lucas/Kummer, Pascal mod 2** | the Sierpiński gasket = a picture of the Boolean containment order; fixes the 2-adic valuations (`v_2C(128,64) = 1`, so the margin is odd) |

> ### Pascal's triangle is the **radial** face's arithmetic in the same way the circle is the angular face's geometry. The crystal is its middle layer, the margin is its central-binomial fluctuation, the fold is its recursion rule, and its mod-2 shadow is the tree.

---

## 20. One object, eight domains

The same problem, told once in each language it has turned out to speak. In every row the object is
identical; only the vocabulary changes.

**Coding theory.** `𝒞` is MDS, so two codewords agree in `< k` places; the rung-`a` list is a
constant-weight code `A(n,2a+2,k+a)` — a packing of the Johnson scheme by the shadows of
`(k+a)`-sets. Unique decoding is the packing radius; Johnson is where the provable region stops;
Elias is where the balls stop being a packing. *The prize: the maximum overlap multiplicity of an
almost-empty ball packing, at the last radius before the covering transition.*

**Complex analysis.** The domain is the unit circle; `P_T` is **self-inversive with phase `∏T ∈ μ_n`**;
the list is the set of divisors of `z^n−1` **orthogonal to one signed measure** `dν_w` and to `a−1` of
its rotations. That is OPUC (Szegő/Verblunsky), and the rung is the **quadrature order**: `T` is
admissible iff it is the node set of an `m`-point rule exact to degree `a`. The free condition is a
*phase*, not a coefficient — `n` values rather than `p`.

**Arithmetic geometry.** `\mathrm{Sym}^m(𝔾_m)`, coordinates `e_1,…,e_m`; the list is a
codimension-`a` flat's torsion points. The only `S_m`-invariant character is `e_m` (Lemma 278-C), so
exactly one condition is free — **that single fact is why the two Grand Challenges differ by one
rung**. Positive-dimensional excess means a torsion coset, and the cosets are classified: character
fibres and degree-2 isogeny pullbacks. What remains is effective Manin–Mumford on an explicit,
low-degree variety.

**Lattice theory.** `𝔭 ⊂ ℤ[ζ_{2^v}]` in the Minkowski embedding; the certificate is
`λ_1(\tilde{𝔭}) ≥ 1`, i.e. rank-1 semistability; the gate is a theta value at one point. Every shell
has multiplicity divisible by `2h`, and `N_1(\tilde{𝔭}) = N_1(ℤ^h) = 2h` **exactly**, so the kissing
numbers cancel and the gate is a **shells-`≥2` statement with a first-shell credit**
`Δ_1(t) = 2he^{−πt}(1−e^{−πt(λ_1^2−1)})`. On the Hermite axis, `ℤ^h = 1 < \tilde{𝔭} ≈ e^γ ≪ BW_h = 8`:
**the prize's lattice is `ℤ^h`, not a Leech.**

**Quantum / stabilizer.** `ℂ[μ_{2^v}]` is `v` qubits; the code is a band projector (Fourier-diagonal)
and the error support a position projector (computation-diagonal), so a list element is a
**two-projector** condition — Grover's own structure, with MDS restating as "no principal angle is
zero". The free operations are **turn** (a diagonal phase) and **fold** (a butterfly): a Clifford
group. `τ(BW_{2^m}) = ∏_{i=1}^m(2^i+2)` is exactly the number of **real stabilizer states** on `m`
qubits, so the fold's lattice side is the stabilizer polytope. Gottesman–Knill explains why every
attack ever found is enumerable in closed form; the open half asks whether **the adversary has
magic**.

**Statistics / regression.** List decoding *is* sparse recovery: design `= H`, response `= w`,
residual `= e` sparse, `\mathrm{spark}(H) = n−k+1` is **exactly MDS**, and `ℓ^0` uniqueness is exactly
unique decoding — the prize sits at **twice** the spark bound. The determination map is a **LARS
step** and a double point is a **tie**, the degeneracy the Lasso literature assumes away. And the two
halves are the two penalties: **upstairs is Ridge** (Gaussian theta, smooth, no corners),
**downstairs is Lasso** (`ℓ^1`, all corners) — which is exactly why an `ℓ^2` certificate applied to
the downstairs problem loses the flatness defect and caps at `e^γ` (R170). *Rule: never certify the
downstairs half with a smooth `ℓ^2` object.*

**Combinatorics.** Boolean lattice on the `n/2` antipodal pairs; the crystal is its **middle layer**
(Sperner), the count is Pascal, the margin is the central-binomial fluctuation, and the extremal
question is **Littlewood–Offord**. For `n = 2^v` the *inverse* LO theorem is not existential but
**explicit**: by 281-A the only additive structure in `μ_{2^v}` is the antipodal pairing, so the only
"GAP" is the pairing, of rank one — strictly stronger than the general theorems, and available only
because `n` is a prime power.

**Dynamics and computation.** `z ↦ z^2` is a power map, so its Julia set is the circle and the fold
loses nothing; the domain is the backward orbit of the fixed point, the Fekete/equilibrium sample.
In char 2 the same fold is a **nilpotent additive cellular automaton** on the chain ring
`𝔽_2[u]/(u^{2^v})`, which is *why* the recursion terminates exactly, and Pascal mod 2 draws the
Sierpiński gasket — the containment order of the Boolean lattice. **These explain the radial face
completely and the open problem not at all**: char `0` is settled by 281-A, char `2` by the automaton,
and the residue is char `p` — the third fibre of one `ℤ`-algebra.

---

## 21. The endgame, restated after this session

> **What is proved.** The attack sides of both challenges. The rung-1 classification, exhaustively at
> every scale that can be decided, with the maximum equal to `C(n,n{-}k{-}1)/n` and every maximiser a
> product class. The one-free-condition law (Lemma 278-C). The two-mechanism classification as a
> statement about branch divisors (280-A). **The crystal, classified unconditionally in characteristic
> zero (281-B).** The first-shell reduction of the upstairs gate (277-H).
>
> **What is priced and closed.** Every combinatorial certificate, by `108.62` bits (R274). Magic
> functions and Leech-grade extremality, by the wrong end of the Hermite axis (R273). The `ℓ^2`
> certificate route, at `e^γ` — the Ridge–Lasso mismatch (R170/R279). Separation-based
> super-resolution certificates, vacuously (R279). Principal angles, by the subgroup flag (R276).
>
> **What remains.** One arithmetic question, now stated twice in the same words from both sides:
> **can `𝔭` divide a nonzero sparse element of `ℤ[ζ_{2^v}]` of height one?** Downstairs it is the
> escape route of Corollary 281-C; upstairs it is the certificate that has been the campaign's object
> since round 111. Everything else — the ledger's `+3.32` bits, the design half's `≤0.65`, the
> landing half's `≥1.22` — sits on top of that one question.


---

*Sources: rounds R111–R281 in `notes/PRIZE_PROOF_ROUND*.md`; the analytic chain in
`THE_REDUCTION.md`; formal answers in `THE_ANSWERS.md`; experiments in `experiments/`. Fences
and verification scope for every claim are in the respective round notes; candidate/measured
items are marked as such above.*
