# The fold kernel at the horizon: GRH transfer, cut-out degree, multiplicity, smooth vs random

Working note, 2026-11-23. Not a numbered round-note result, not banked, no scoreboard change.
Scripts and logs: `notes/o026_scripts/foldkernel_20261123/` (scratch quality, no asserts; `lines.c` is an
exhaustive line census, `cutout.py` computes `(I_U)_d`, `(I_U^{(2)})_d` and the base locus). Tags follow `AGENTS.md`.

**Status: nothing here proves the conjecture. The prize is not proved.**

---

## 1. The 2026-11-20 Lean proof of RH / GRH, and what transfers `[D]`

A Lean formalization claiming RH and GRH for Dirichlet `L`-functions was released 2026-11-20 (announcement
`alpo.ge/remark.pdf`; community repository `leanprover-community/riemann-hypothesis`, Lean v4.36, about 44 000
files). Its `Main.lean` proves the five statements of a Mathlib-only `Challenge.lean`, checked by Comparator with
the three standard axioms. **Not built or checked here.** The announcement describes the method only in outline:
Stepanov's method with multiplicity supplied over `Z` by a chain of about `√X` iterated theta lifts, determinants
of Bessel/GGP periods for positivity, Guinand–Weil, the Bost slope inequality, an Iwasawa tower.

- **The theorem as a black box.** `notes/lit_sweep27_conjectures_imply_R3.md` found no deduction from GRH to our
  kernel, and STATE (2026-10-24) lists GRH routes to one prime as do-not-repeat. A Dirichlet-only GRH changes
  neither. GRH for Dedekind zeta functions of abelian fields follows, since they factor into Dirichlet
  `L`-functions; so Miller's GRH-conditional `h(Q(ζ_512)^+) = 1` (`notes/lit_sweep25_Sinnott_Weber_BakerYu.md`)
  becomes unconditional **if** his argument uses only GRH for `ζ_K` (not checked). Chebotarev in the Hilbert class
  field is non-abelian and is not covered. No open item O2–O6 moves.
- **`notes/ORCH_the_three_critical_lines.md` Theorem 142** (crystal RH = GRH for 2-power-conductor Dirichlet
  `L`-functions) becomes a theorem conditional on the Lean proof being accepted. Theorem 143 already says the shape
  transfers and the techniques do not: GRH is an average over primes; the prize fixes one prime.
- **"The functional equation explains capacity" is refuted in the repository's own terms.** RS codes are MDS, so
  their Duursma zeta polynomial is `P ≡ 1` (Theorem 140); no invariant at Hamming-weight resolution distinguishes
  domains or primes. The shortfall below capacity (`a* = 8193 = 2^{13} + 1`) is produced by binomials on rational
  cosets, which the split smooth domain supplies.

## 2. Folds and their algebraic groups `[D]`

A 2-power fold tower is a quotient by an order-2 group acting through a degree-2 map: split torus (`x ↦ x²`,
`2^n | p − 1`), non-split torus (circle, `x ↦ 2x² − 1`, `2^n | p + 1`), additive group in characteristic 2
(`x ↦ x² + x`), elliptic curves (2-isogenies, ECFFT). A Möbius change of coordinates sends RS to GRS with column
multipliers and preserves `ε_mca`, so inside genus 0 every fold is one of the three toric/additive codes. Circle =
our crystal at residue degree `f = 2`, Frobenius = inversion, char-0-free (`notes/circle_ecfft_domains.md`); expected
answer point identical `[C]`. ECFFT has no torus grading; whether it avoids the product-word bracket and sits at the
counting floor (rung `≈ 4114`) is `[C]`, untested.

## 3. Forms bound both cases, and at the horizon there is no prime-dependent base locus `[T]`

Setting: `RS[F_p, μ_N, k]`, `D = N − k = 4`, `e = 2` (excess `a = 2`). `U` is the union of the `C(N, 2)` secant
lines of the parity-check columns, which lie on a rational normal cubic `C ⊂ P^3` (every GRS code). `cutout.py`:

| `(N, k)` | `p` | first `d` with `(I_U)_d ≠ 0` | `dim (I_U)_d`, `d = d_0, d_0+1, d_0+2` | `Bs_{d}(F_p) ∖ U(F_p)` |
|---|---|---|---|---|
| `(8, 4)` | 41 | 7 | 2, 16, 40 | 34 points, `d = 7, 8, 9` |
| `(8, 4)` | 10177 | 7 | 2, 16, 40 (then 75, 124, 187, 264, 356, 464, 589) | — |
| `(16, 12)` | 17 | 15 | 2, 8 | 2 points, `d = 15, 16` |
| `(16, 12)` | 10177 | 15 | 2, 8 | — |

- `d_0 = k + 3` with 2 forms, as banked in `SPARSE_SYNDROME_IDEAL` / `SPLIT_BIALGEBRA` §4 (`D = 2e`, `e ≤ k + 1`).
- The extra base points are exactly the points of `C` off the domain: `42 − 8 = 34` at `p = 41`, `18 − 16 = 2` at
  `p = 17`. They are characteristic-0 (the forms contain the whole curve), not a modular accident, and `Bs_{d_0}`
  contains no line outside `U`. Hilbert functions agree between the small prime and `10177`.
- **Consequence:** by the base-locus lemma (`POLYNOMIAL_METHOD_SECANT_BASE_LOCUS` §1), every line without
  correlated agreement has at most `d_0 = k + 3` bad challenges, at every prime tested, with structured and
  accidental challenges bounded together (`SPLIT_BIALGEBRA` §6.1). At `(8, 4, 2)` the census maximum is 7 (random
  domains) and 6 (smooth), so the bound is attained.
- `[C]` For `D = 4`, `e = 2` and every `N`: `Bs_{k+3}(I_U) = U ∪ C` over every field with `N | p − 1`.

## 4. Multiplicity from symbolic powers: ratio exactly 2 at `N = 8` `[T]`

At `(8, 4, 2)`, `p = 10177`: `(I_U^{(2)})_d = 0` for `d ≤ 13`; at `d = 14 = 2 d_0` its dimension is `3`, which is
`dim Sym^2 (I_U)_7`, i.e. `I^{(2)}_{14} = (I_7)^2`; then `40` at `d = 15`, `100` at `d = 16`. So `α(I^{(2)}) = 2 α(I)`:
doubling the multiplicity costs exactly double the degree, and the Stepanov bound `d/m` gains nothing at `m = 2`.
A fold kernel that supplies multiplicity must beat degree-to-multiplicity ratio `2` per step; at the horizon the
symbolic square does not. (`N = 16` at `m = 2` needs `d ≈ 30`, `5456` monomials — beyond this script.)

## 5. Smooth versus random domains, `N = 8`, rate ½ (exhaustive over all lines) `[T]`

`lines.c`: every projective line of `P^3(F_p)` not contained in one `Π_E`, count of its `F_p`-points in `U_e`.

| `p` | `e = 2` (`a = 2`) max: smooth / random (5 or 3 seeds) | `e = 3` (`a = 1`) lines with `≥ p − 1` bad points: smooth / random |
|---|---|---|
| 17 | 7 / 7 | saturated (max `18 = p + 1` for all) |
| 41 | **6 / 7** (smooth: 280 lines at 6; random: 6–9 lines at 7) | 2162 / ≈ 840 (`≥ 40`) |
| 73 | **6 / 7** | see log (max 54 for all) |
| 89 | **6 / 7** | see log (max 56 for all) |

`N = 16`, `k = 12`, `e = 2`, smooth, `p = 97`, exhaustive (`89 460 870` lines): **max `10`** (`80` lines; `192` with `9`), against `d_0 = 15` and round note §249's bound `N − 1 = 15`. So at `N = 16` the smooth `α̂ ∈ [10, 15]` is not pinned: multiplicity has room (symbolic powers give `α = 15m` for `m = 1, 2, 3`; `m = 4` queued).

NOT RECORDED: `p = 97` at `N = 8` and `p = 97, 113` at `N = 16`, `k = 12` were still running when the note was closed (see §12).

At excess 2 the smooth domain is *better* than random domains by one bad challenge at `p = 41, 73`; at excess 1 its
tail is heavier. Its histograms come in multiples of the dihedral stabilizer (8, 16). The line census is a single
code at small `N`; it is not the answer-point regime (`a ≈ 8193`, `a ≪ e`), where the bracket attributed to binomials
lives.

## 6. Where this leaves the fold-kernel program `[D]`

1. The kernel exists and is proved: the polyphase transfer matrix `M_U = [[A, yB], [B, A]]`, `det M_U` = folded
   locator, telescoping down the tower (`THE_BEAUTIFUL_CHAIN.md` §4); the fold recursion is exact
   (`GEOMETRIC_PRIZE.md` §3.4); pull-back monotonicity carries attacks up (§176). The induction is open at `R_n`
   (mode lemma `A₁` and B; round note §222).
2. Handling structured and prime cases together is achieved by integral forms in `I_e(Z)`; at the horizon this
   is exact (§3 above). Heights do not enter the vanishing on `V_e`; they would enter only through a
   prime-dependent base locus, which §3 does not see at `D = 4`.
3. What is missing is degree, not height or prime: cutting out `U_e` in degree `≲ 2^{128}` at the prize, where the
   expected scale `C(N, e)^{1/a}` is `2^{log₂C(2^{20}, 2^{19})/8193} ≈ 2^{128.0}` at the answer point. Multiplicity via symbolic powers did
   not lower the degree per vanishing order at `N = 8` (§4).
4. Next: the `d`-slot polarization of STATE's 2026-11-18 next step, measured by the same two numbers — degree of
   the forms and whether their base locus has lines outside `V_e ∪ Sec_a(C)` — at `(16, 4, 6)` and `(32, 8, 12)`.

The prize is not proved.

---

## 7. A Euclidean proof at `D = 4`, `e = 2`: the ring theorem and the fold quadric

Setting: `RS[F, μ_N, N − 4]`, `N` even, `char F ≠ 2, 3`, `μ_N ⊂ F` (split). Syndromes live in `P^3`; the parity-check
columns are `ν(x) = (1, x, x², x³)` on the twisted cubic `C`; `U` is the union of the `C(N, 2)` chords
`[ν(α), ν(β)]`, `α ≠ β ∈ μ_N`. Bad challenges of a line `ℓ` are the points of `ℓ ∩ U`.

**Euclidean picture `[D]`.** Over `ℂ` with `μ_N` on the unit circle, the tangents at `α, β` meet at the pole
`2αβ/(α + β)`, of modulus `1/|cos(πj/N)|` when `β/α = ω^{±j}`. The `C(N, 2)` chords therefore sit on `N/2`
concentric rings: `N` poles on each ring `1 ≤ j < N/2`, and the `N/2` antipodal chords (`j = N/2`) at infinity. A
line `ℓ` of `P^3` becomes a conic in the plane of chords, and counting bad challenges becomes counting incidences
between one conic and concentric circles.

**Algebraic form, valid over `F` `[P]`.**
1. *Chord map.* Every point of `P^3 ∖ C` lies on exactly one chord or tangent of `C` (classical; the chord is the
   root pair of the Hessian of the binary cubic, a quadratic covariant). So `s ↦ H(s) ∈ P(Sym² F²)` is given by
   quadrics, and on a line `ℓ` missing `C`, `z ↦ H(s_u + z s_v)` is a map of degree `≤ 2` onto a conic or a line `Γ_ℓ`.
2. *Ring invariant.* For a chord `{α, β}` put `c = σ_1²/σ_2 = 2 + β/α + α/β` (`σ_1 = α + β`, `σ_2 = αβ`). For
   `β/α = ω^{±j}`, `c_j = 2 + ω^j + ω^{−j}`, and `c_j = c_{j′}` forces `(ω^j − ω^{j′})(1 − ω^{−j−j′}) = 0`, so the
   values `c_0, …, c_{N/2}` are distinct in every field where `ω` has order `N`. The rings are the members
   `K_j : σ_1² = c_j σ_0 σ_2` of one pencil of conics (the concentric circles), with `K_{N/2} : σ_1² = 0`.
3. *Counting.* On `ℓ`, `c(z) = σ_1(z)²/(σ_0(z) σ_2(z))` has degree `≤ 4`. Hence ring `j < N/2` carries at most `4`
   bad challenges unless `c ≡ c_j` on `ℓ`, and the antipodal ring at most `2` (roots of the quadratic `σ_1(z)`)
   unless `σ_1 ≡ 0` on `ℓ`. A point of `ℓ ∩ C` is a base point; it lowers the degree to `2` per ring, and `ℓ`
   contains at most one point of `ν(μ_N)` (two would make `ℓ` a chord).
4. *The fold quadric.* `σ_1 ≡ 0` on `ℓ` means every point of `ℓ` lies on an antipodal chord. Points
   `aν(α) + bν(−α) = (a+b, α(a−b), α²(a+b), α³(a−b))` satisfy `X_0X_3 = X_1X_2`, so the antipodal chords sweep the
   smooth quadric `Q = {X_0X_3 = X_1X_2} ≅ P^1 × P^1 ⊃ C`, of which they form one ruling (indexed by `α²`). The lines
   with `σ_1 ≡ 0` are the lines of the **other ruling**; each meets every antipodal chord once, at distinct points,
   so it carries **exactly `N/2` bad challenges**, one per `α² ∈ μ_{N/2}`. This is the fold `x ↦ x²` as a ruling;
   `X_0 = X_2 = 0` is one of these lines.

**Ring theorem `[P]`.** Let `ℓ` be a line contained in no chord. Then:
- each ring `1 ≤ j < N/2` carries at most `4` bad challenges of `ℓ`, unless `Γ_ℓ = K_j` (every chord point of `ℓ` has
  ratio `ω^{±j}`), in which case `ℓ` has at most `N + 1` bad challenges, all on ring `j` apart from one point of `C`;
- the antipodal ring carries at most `2`, unless `ℓ` is a transverse line of the fold quadric `Q`, which carries
  exactly `N/2`;
- in total `ℓ` has at most `4(N/2 − 1) + 2 + 1 = 2N − 1` bad challenges.

The first two items are **rich ⇒ symmetric** at this size: more than `4` challenges from one rotation class, or
more than `2` antipodal ones, force `ℓ` into a torus-invariant surface: the ring surface `S_j`, or the fold quadric.

`[T]` (`rings.py`, about 4 minutes): exhaustive over all `654 342` lines with at least two bad points for
`RS[F_41, μ_8, 4]`, zero violations of the corrected statement; the worst line has `6`; transverse lines of `Q`
occur and carry `4 = N/2`. An earlier version of the claim, with the antipodal ring bounded by `2` unconditionally,
was false (`[X]`): the transverse lines of `Q` carry `4`. That failure is what located the fold quadric.

**Superseded `[X]` on the bound.** Round note §249 (`o026zzb`, banked 2026-11-17) already proves the sharper `B_N = N − 1` (dyadic `N`) for every domain, by projecting the cubic from the line: the chord-incidence graph on the domain is a disjoint union of cliques (fibres of the projection). The ring theorem's `2N − 1` is dominated; its structural content (rings, fold quadric) is what remains.

**What it does not do.** The bound `2N − 1` is about twice the truth: the degree-`(k+3)` forms of §3 give `N − 1`,
and the census reaches `7` (random) and `6` (smooth). Per ring the bound is `4`, and on average a line uses about
`2`. It is also only the case `D = 4`. For larger `D = 2e`, Sylvester's theorem gives a unique `e`-secant through a
general point; the chord map becomes the Hankel-kernel map of degree `e` into `Sym^e P^1 = P^e`, the rings become
`G_m`-orbit closures (monomial curves), and the fold quadric becomes the pullback locus of `x ↦ x²`. That
generalization, with the per-orbit count, is the next step. The prize is not proved.

---

## 8. The exact equations of the prize, and two corrections `[P]`/`[D]`/`[X]`

Notation: `RS[F, μ_N, k]`, `D = N − k`, error weight `e`, excess `a = D − e`, `q = |F|`, `Q = log₂ q`,
`A = log₂(ε* q)` (`126.86` at the prize), `h` the binary entropy, `δ = e/N`.

1. *Syndromes and locators* `[P]`. `S_j(w) = Σ_{x∈μ_N} w(x) x^j`, `j = 1..D`. For `Λ_E = Σ c_i X^i = ∏_{α∈E}(X − α)`,
   `Σ_i c_i S_{j+i} = 0` for `j = 1..a`, i.e. `H(s) c = 0` with `H(s)` the `a × (e+1)` Hankel matrix.
2. *The scroll of a line* `[P]`. On `s(z) = s_u + z s_v`, a locator `c` gives a bad challenge iff
   `H_u c ∥ H_v c`. Put `W_ℓ = {c ∈ P^e : rank[H_u c; H_v c] ≤ 1} = ∪_z P(ker H(s(z)))`: a scroll of dimension
   `e − a + 1`, codimension `a − 1`, degree `a` (Eagon–Northcott).
3. *Vertices* `[P]`. The split locators are the `C(N, e)` vertices `V_{N,e}` of the arrangement of the `N`
   hyperplanes `H_α = {c : Σ c_i α^i = 0}`.
4. *The prize equation* `[P]`. `Bad(ℓ) = z(W_ℓ ∩ V_{N,e} ∖ V_CA(ℓ))`, one challenge per vertex (§67–70), and the
   safety half is `(★) max_ℓ |Bad(ℓ)| ≤ ε* q` at `a = 8193`.
5. *Orbit lemma* `[P]`. For a vertex `Λ_E` and the rotation `c_i ↦ λ^i c_i`, every `2 × 2` minor of
   `[H_u D_λ c; H_v D_λ c]` has degree `≤ 2e` in `λ`, so `|{λ ∈ μ_N : D_λ Λ_E ∈ W_ℓ}| ≤ 2e` unless the whole torus
   orbit closure of `Λ_E` lies in `W_ℓ`. At `e = 2` this is the ring bound `4` of §7. **At rate ½, `2e = N − 2a ≈ N`,
   so the full `μ_N` symmetry gives nothing**; only the fold tower (`μ_2` iterated) can carry a proof.
6. *Counting floor* `[D]`. A random line has `≈ C(N, e) q^{−(a−1)}` vertices on `W_ℓ`; this exceeds `2^A` iff
   `a − 1 < (N h(δ) − A)/Q`, i.e. `a ≤ 4113` at the prize, matching the banked counting attacks (domain-free).
7. `[X]` (chat-only guess, recorded so it is not repeated): "a fold-equivariant Siegel count gains one bit per fold
   level". A bigraded count changes Hilbert functions only by a factor `≈ √D`; the `e^a` loss is not a fold effect.
8. `[X]` (chat-only identification): "the expected cut-out scale `C(N, e)^{1/a}` equals the budget at the answer
   point". At `a = 8193` it is `2^{127.96}` against `2^{126.86}`; the perfect-count rung is `≈ 8264`, not `8193`.

## 9. The polynomial method with multiplicity, parametrically `[D]`

Vanishing to order `m` along `Π_E ≅ P^{e−1}` (normal dimension `a`) costs
`Σ_{j<m} C(j+a−1, a−1) C(d−j+e−1, e−1) ≈ (m^a/a!) d^{e−1}/(e−1)!` conditions for `d ≫ m ≫ a`. Against
`d^{D−1}/(D−1)!` a form exists once

    (d/m)^a > C(N, e) · C(D − 1, a),

and lines outside its base locus have at most `d/m` bad challenges (Hasse derivatives; needs `d < p`). Without
multiplicity the factor is `(D−1)!/(e−1)! ≈ e^a`. With `η = a/N`:

- **(L1) floor:** `η ≈ h(δ)/Q`.
- **(L2) multiplicity count:** `η A ≈ h(δ) + (1−ρ) h(η/(1−ρ))`; the normalization loss is `≈ log₂(e_E (1−ρ) N/a)`
  bits, i.e. `log₂ A + O(1)` since `a ≈ cN/A` — independent of `N`. Without multiplicity the loss is
  `log₂((1−ρ)N)`. **Multiplicity converts an `N`-dependent loss into an `A`-dependent one**, the role it plays in
  Stepanov's method and in the 2026-11-20 announcement.
- **(L3) structured truth (banked):** `a* = 1 + 2^{⌈log₂(cN/A)⌉}`, `c = ½ log₂ 3`. **`c` is the profile entropy
  per point at `δ = ½`:** a fold fibre `{x, −x}` has `1 + 2 + 1 = 4` error patterns (2 bits per pair, `h = 1` per
  point) but `3` profiles (`0, 1, 2` errors; `log₂ 3` per pair); the difference is the sign layer.
- **Gap at the answer point.** With `a* − 1 = θ cN/A`, `θ ∈ [1, 2)` the dyadic phase,

      G(ρ, θ, A) ≈ A (h(1−ρ)/(θc) − 1) + log₂(e_E (1−ρ) A/(θc))   bits.

  Rate ½ is the hardest (`h(1−ρ) = 1 > c`); at `ρ = ¼`, `h(¾) ≈ 0.811 ≈ c`. At the prize `θ = 8192/6548 ≈ 1.25`
  and `G ≈ 1.1 + 7.4 ≈ 8.5` bits. Rung table at rate ½, `N = 2^{20}`: dimension count `≈ 9718`; with multiplicity
  `≈ 8772`; perfect `d/m = C(N, e)^{1/a}`: `≈ 8264`; answer `8193`.
- The arithmetic window exists at the prize: `m ∈ (2^{13}, 2^{127})`, `d ≈ m · 2^{127} < p ≈ 2^{255}`.
- §4's `I^{(2)} = I²` at `(8, 4, 2)` does not test this: the gain needs `m ≫ a`.

## 10. Pole–polar geometry: Brocard's theorem and the fold `[P]`/`[D]`/`[C]`

**Dictionary at `e = 2`** (`P²` = binary quadratics, `ω = Δ` = squares, polarity = apolarity
`⟨f, (X−γ)²⟩ ∝ f(γ)`): the pole of the chord `αβ` is the locator `(X−α)(X−β)` (Euclidean pole `2αβ/(α+β)`); the
circular points are the torus fixed points `0, ∞`; similarities fixing `O` are the torus; circles concentric with
`ω` are the rings `σ₁² = c_j σ₀σ₂`; the center `O` is the quadratic `X`, fixed pair of the fold `x ↦ −x`; its
polar (the line at infinity) is the even quadratics `σ₁ = 0`, the antipodal ring.

**Brocard as apolarity `[P]` (classical).** For four points on `ω`, each pairing defines an involution of `P^1`;
the diagonal point is its fixed-point quadratic `J(Λ_AC, Λ_BD)`, apolar to both locators; the three are mutually
apolar (self-polar triangle), and "`O` is the orthocenter" is conjugacy relative to `I, J`. On `μ_N`: the
reflections `x ↦ ζ/x` have fixed quadratics `X² − ζ`, all on the polar of `O`; for an antipodal quadrangle the
diagonal triangle is `(O, X² − αβ, X² + αβ)`, the fold center and the pullbacks of the folded points `±αβ`.

**General `e`, `D` `[P]`.** A syndrome is the binary form `F_s` of degree `D − 1`; by the apolarity lemma
(contraction, valid over `F_p`), `s ∈ Π_E` iff `Λ_E` annihilates `F_s`: **RS decoding is Waring decomposition with
nodes restricted to `μ_N`.** In `P^e = Sym^e P^1` the apolarity form `Ω_e` pairs `X^i` with `X^{e−i}` (symmetric
for even `e`, alternating for odd); the powers `(X−α)^e` lie on `Ω_e`; the polar of `Λ_E` is the secant
hyperplane `span{(X−α)^e : α ∈ E}`, and `H_α` is the polar of `(X−α)^e`. Torus orbit closures run from `1` to `X^e`
(generalized concentric circles). The fold acts by `c_i ↦ (−1)^i c_i` with fixed spaces `E_±`, polar complements
for even `e`, and

    E₊ ∩ V_{N,e} = π*(V_{N/2, e/2}),   Λ(X) = Λ'(X²).

On the syndrome side the dual object is the Segre variety `Σ_N = {rank[s_odd; s_even] ≤ 1} ≅ P^1 × P^{D/2−1}`,
ruled by `L_τ = {s_even = τ s_odd}`; `C ⊂ Σ_N` (`ν(x) ∈ L_x`) and `U_{N,e} ∩ L_τ ⊇ ι_τ(U_{N/2, e/2})`: pull-back
monotonicity (§176) as a linear embedding, for every `τ`. At `D = 4`, `Σ_N` is the fold quadric of §7.

**Halving law `[D]`.** For a pullback line, `W_ℓ ∩ E₊` has codimension `a/2 − 1` in `E₊` instead of `a − 1`:
symmetric lines are scrolls meeting a polar fixed space with excess intersection. Each fold halves the residual
codimension, which vanishes at depth `j = ⌈log₂ a⌉`, where the census is `|V^{(j)}| ≈ C(N/2^j, e/2^j)`. Hence
`log₂ Bad_max(a) ≈ N h(δ)/2^{⌈log₂ a⌉}` near capacity and `a* − 1 = 2^{⌈log₂(cN/A)⌉}`, `c ∈ [½ log₂ 3, 1]` fixed by the
exact families; the staircase is dyadic because each pole–polar halving is a factor `2`.

**The missing statement, pole–polar form `[C]`.** For every line without correlated agreement, all excess
intersection of `W_ℓ` with `V_{N,e}` is carried by the polar fixed spaces `E₊(ι)` of dihedral involutions and their
fold iterates `Λ(X) = Λ'(X^{2^j})`; off them `W_ℓ` meets `V` in the expected codimension `a − 1`. With a
multiplicity-`m` integral form for the generic part (deficit `G ≈ 8.5` bits at the prize, which must come from
group-ring forms in symbolic powers, i.e. Theorem 2 lifted to `I^{(m)}`), this is the safety half. The natural tool
is excess intersection on `P^e` with the dihedral group acting. Not proved.

## 11. Three dualities: polyhedra, graphs, matroids `[P]`/`[D]`

1. **Dual polyhedron = polar reciprocation.** The dual of a polytope by reciprocation in its circumsphere is the
   construction of §10. The dual of the regular `N`-gon inscribed in `ω` has vertices the poles of the edges (ring
   `j = 1`, radius `1/cos(π/N)`); the duals of the star polygons `{N/j}` give ring `j`. In general the real form of
   `ν` on `μ_N` is the trigonometric moment curve, whose convex hull is the cyclic polytope with `D_N` symmetry; the
   vertices of its polar dual are the locators of the facet sets (Gale's evenness condition). `V_{N,e}` is the
   full arrangement, not only the facets, and convexity is an archimedean statement with no direct consequence at
   `𝔭`. Syndrome space `P^{D−1}` and locator space `P^e` are themselves exchanged by apolarity, the way a
   polytope's vertices and facets are exchanged by its dual.
2. **Dual matroid = dual code.** The matroid of `RS[F, L, k]` is the uniform matroid `U_{k,N}` for every domain
   (MDS), and its dual `U_{N−k,N}` is the matroid of the dual code. By Greene's theorem the weight enumerator is
   a Tutte-polynomial specialization, fixed by the matroid: this is Theorem 140 (Duursma vacuity) in matroid
   language. **The proximity-gap quantity is not a matroid invariant**; it depends on the representation. The
   matroid's automorphism group is `S_N`; the realization's projective symmetry is `D_N` on the smooth domain and
   trivial on a random one, and that gap is where all domain information lives. A bad challenge is a
   single-element extension of `U_{D,N}` (the column matroid) by `s(z)` lying on a rank-`e` flat; the line is a
   pencil of extensions, and which modular cuts are realized is the domain-specific content.
3. **Dual graph.** `U_{k,N}` is graphic only for `k ∈ {1, N − 1}` (`N ≥ 4`): `RS[μ_N, N − 1]` (the single parity
   check, the screen kernel code of `ORCH_the_three_critical_lines.md`) is the cycle matroid of the `N`-gon `C_N`,
   and its dual `RS[μ_N, 1]` (repetition) is the cycle matroid of the planar dual graph (`2` vertices, `N` parallel
   edges). Planar duality of the polygon is code duality at the two extreme rates; every prize rate is
   non-graphic (contains `U_{2,4}`).

Reading: all three dualities are the same polar reciprocation seen at different resolutions. The matroid and
graph levels are blind to the domain; the polyhedral (realization) level carries the dihedral symmetry, and the
fold lives there as the half-turn about `O`.

## 12. Session record

- **The 2026-11-20 RH/GRH Lean proof:** no transfer to O2–O6; abelian-field consequences and Theorem 142 status in §1.
- **Smooth vs random census (§5):** smooth `6` vs random `7` at excess `2` for `p = 41, 73, 89` (`p = 97` and the
  `N = 16` runs were still running when this was written; their rows are not recorded).
- **Proved this session:** ring theorem and fold quadric (§7, exhaustive `[T]` at `p = 41`), orbit lemma (§8.5),
  pole–polar dictionary and `E₊ ∩ V = π*V` (§10), Segre embedding `ι_τ` (§10).
- **Retracted this session:** the unconditional antipodal bound `2` (§7), the one-bit-per-level guess (§8.7), the
  "exactly at the answer point" identification (§8.8), and the earlier claim (in chat) that the lattice-slope
  diagnostic was the right next step: heights do not enter the vanishing of integral forms (§3).
- **Open, and the next action:** (A) group-ring forms in symbolic powers worth `≈ 8.5` bits at the prize;
  (B) the pole–polar excess-intersection statement of §10. The prize is not proved.

---

## 13. The prize in matroid theory `[P]`/`[D]`

Sources read: Wikipedia *Dual matroid*, *Uniform matroid*, *Matroid representation*; Greene's theorem (1976) cited
from the literature. Notation as in §8.

**Setting.** `C = RS[F, L, k] ⊂ F^N`. Its matroid `M = M[G]` (columns of a generator matrix) is the uniform matroid
`U^k_N`; the dual matroid `M* = M[H]` (columns `h_1, …, h_N` of a parity-check matrix in `V = F^D = F^N/C`) is
`U^{D}_N`, as duality sends `U^r_n` to `U^{n−r}_n`. Flats of `M` are complements of cyclic sets of `M*`;
`r*(S) = r(E∖S) + |S| − r(E)`. For `e < D` the rank-`e` flats of `M*` are exactly the `e`-subsets.

**Distance is a closure statement.** For a word `w` with syndrome `x = Hw ∈ V`, add `x` as a new element: the
single-element extension `M* + x` is determined by its modular cut `𝓜(x) = {flats S of M* : x ∈ ⟨h_S⟩}` (Crapo).
Then `dist(w, C) = min{r*(S) : S ∈ 𝓜(x)}`, i.e. one less than the smallest circuit of `M* + x` through `x`.

**A pencil is a line of an extension.** For words `u, v`, the points `Hu + zHv` (`z ∈ F ∪ {∞}`) form a rank-2 flat
`ℓ ≅ U^2_{q+1}` of the represented extension `M*_ℓ` on `E ⊔ ℓ`.

**The prize.** With `𝒰_e = ∪_{|S| = e} ⟨h_S⟩` (the represented rank-`e` flat arrangement of `M*`):

- *Bad challenges:* `Bad_e(ℓ) = ℓ ∩ 𝒰_e`, the points of the line lying in the closure of some rank-`e` flat.
- *Correlated agreement:* `ℓ ⊆ ⟨h_S⟩` for one `|S| = e` (the whole line is in one flat closure); MCA discards a point
  whose witnessing `S` also captures `ℓ`.
- *Statement:* `ε_mca(e) = max_ℓ |Bad_e(ℓ) ∖ CA| / q` over lines `ℓ ⊂ V` lying in no single rank-`e` flat closure;
  the prize asks for the largest `δ* = e*/N` with `ε_mca ≤ ε*`, and the proof that it fails above.

In words: **how many points of a line can lie on rank-`e` flats of a represented uniform matroid `U^D_N` without
the line lying in one of them?** It is an incidence problem (Sylvester–Gallai / Szemerédi–Trotter type) for the
rank-`e` flat arrangement of a representation. The same statement on the primal side uses coextensions of `U^k_N`,
since `(M* + x)* ` is a coextension of `M` and agreement sets are complements of the witnessing flats.

**What matroid theory sees and does not see.**

1. *The matroid is fixed; only the representation varies.* Every RS code of length `N` and dimension `k`, on any
   domain, has matroid `U^k_N`. By Greene's theorem the weight enumerator is a Tutte-polynomial specialization, so
   it is the same for all of them (this is Theorem 140, Duursma vacuity). **`ε_mca` is not a matroid invariant**:
   at `(N, k, e) = (8, 4, 2)` over `F_41`, `F_73`, `F_89`, the smooth and random domains both represent `U^4_8`
   (as `M*`) and have worst lines `6` and `7` (§5). The prize is a function on the realization space of `U^D_N`
   evaluated at one point.
2. *RS is a locus in that realization space.* Configurations of `N` points of `P^{D−1}` in general position modulo
   `PGL_D` realize `U^D_N`; RS (GRS) codes are the configurations on a rational normal curve; the smooth domain is a
   `μ_N`-orbit on it. The matroid automorphism group is `S_N`; the projective symmetry of the smooth configuration
   is the dihedral group `D_N` (via `PGL_2` acting on the curve); a random configuration on the curve has none. All
   the domain information is in that gap.
3. *The prime is a characteristic-set question.* The configuration is defined over `Q(ζ_N)` and reduced at a prime
   `𝔭 | r`. Wikipedia's characteristic-set facts: a matroid representable in characteristic `0` is representable in
   all but finitely many characteristics, and matroids whose characteristic set is a single prime exist. For the
   extended matroids `M*_ℓ`, the prize's prime part (O3, B) asks whether reduction at `𝔭` creates new circuits
   through line points: either an exceptional prime of a characteristic-0 configuration (a norm divisible by `r`),
   or an extended matroid representable only in characteristic `r`. Integral forms (§3) bound both at once.
4. *The line itself is the uniform matroid `U^2_{q+1}`*, the largest line `F_q` realizes (`U^2_{q+2}` is not
   `F_q`-representable, the Rota-conjecture obstruction). `ε_mca` is the fraction of this `(q+1)`-point line that
   lies in `𝒰_e`.
5. *Duality and folds.* Matroid duality is code duality (`ρ ↔ 1 − ρ`) and does not preserve `ε_mca` (§1, §11). The
   fold's pull-back embedding `ι_τ : V_{N/2} → V_N` (§10) maps the represented `U^{D/2}_{N/2}` (elements identified
   with antipodal pairs) into a ruling `L_τ` of the Segre fold variety, so pull-back monotonicity is a statement about
   a map of represented uniform matroids that identifies elements in pairs `[D]`.

**Reading.** In matroid language the prize is a Sylvester–Gallai-type incidence bound for the rank-`e` flat
arrangement of one specific representation of a uniform matroid. Every matroid invariant is blind to it; the
answer depends on the representation's symmetry (the dihedral group, i.e. the fold) and on its characteristic set.

## 14. More matroid readings: one matroid over `Q(ζ_N)`, three places `[P]`/`[D]`/`[C]`

1. *Matroids over hyperfields (Baker–Bowler).* Treat the configuration `h_α = (α, …, α^D)`, `α ∈ μ_N`, as one matroid
   over `Q(ζ_N)` and push it forward to each place. Plücker coordinates: `p_S = ∏_{α∈S} α · ∏_{i<j}(α_j − α_i)`.
   - **Ramified place `π = 1 − ζ` `[P]`:** `v_π(ζ^i − ζ^j) = 2^{v₂(i−j)}`, so `v_π(p_S) = Σ_{pairs ⊂ S} 2^{v₂(i−j)}`. The
     valuated matroid's tropical Plücker vector is a sum of ultrametric distances on the binary coset tree: **the
     fold tower is the tropicalization at 2**. It induces a regular subdivision of the hypersimplex `Δ(D, N)` (the
     base polytope of `U^D_N`) organized by coset unions; a random domain has no tree.
   - **Archimedean place `[D]`:** phased matroid (Anderson–Delucchi); `|p_S|` maximal (Fekete); the real form is the
     trigonometric moment curve, oriented matroid of the cyclic polytope (Gale evenness).
   - **Place `𝔭 | r`:** the reduction; bad challenges and CA are statements about the extended matroid over `F_r`.
   - **Product formula `[P]`:** `∏_v |p|_v = 1` for every nonzero Plücker coordinate of the extended configuration; an
     accident at `𝔭` is paid for at `∞` or at `2`, where the tree fixes the valuation. Applies to lines with integral
     lifts of bounded height; general lines are handled by integral forms (§3).
2. *Bad challenge as a `T`-independent Plücker ratio `[P]`.* `x(z) ∈ ⟨h_S⟩` iff `det[h_{S∪T}, x(z)] = 0` for all
   `(a−1)`-sets `T ⊂ E∖S`; so `z_S = −det[h_{S∪T}, x_u]/det[h_{S∪T}, x_v]` must not depend on `T`. This is the scroll
   condition of §8 in Plücker coordinates.
3. *Minors `[P]`.* `u + zv` agrees with a codeword off `S` iff `x(z) ↦ 0` in `V/⟨h_S⟩`, the representation of
   `M*/S = (M∖S)*` (primal: restriction to the agreement set). MCA: if many `e`-contractions each kill a point of `ℓ`,
   one of them kills all of `ℓ`. Folds are sequences of shortenings and puncturings, i.e. a tower of minors.
4. *Modular cuts `[P]`.* The line is a pencil `{𝓜(x) : x ∈ ℓ}` of modular cuts of the represented `U^D_N`; the prize
   bounds how many members contain a rank-`e` flat when no rank-`e` flat contains the pencil.
5. *Critical problem `[D]`.* Good points of `ℓ` are a Möbius count over the intersection lattice of the restricted
   `e`-flat arrangement; intersections with `|S ∪ S'| ≤ D` are matroidal, those with `|S ∪ S'| > D` depend on the
   representation, and the domain enters only there.
6. *q-matroids `[D]`.* By Theorem 1, at fold depth `M` the code is an `M`-fold interleaving under the sum-rank metric,
   whose matroid analogue is a q-(poly)matroid; the depths give a family of invariants of one code, blind at depth 0,
   not blind at a non-split prime.

**Sharpened conjecture `[C]`.** The bad `e`-sets `S` of a rich line are (nearly) unions of cells of the tree
subdivision induced by `v_π`, i.e. their 2-adic Plücker valuation is extremal. Testable on the horizon census by
collecting the bad `S` of the worst lines.

## 15. Grothendieck groups, and the symbolic-power test at `N = 8` `[T]`/`[P]`/`[C]`

Test: `scratchpad/symb/` (`symb.py`, `driver.py`, `PREDICTIONS.md` written before the run), copied below with the
scripts. `dim (I^(m))_d` for the secant-line arrangement (`e = 2`), exact mod `p = 2 097 097`, forms split by
weight `Σ j β_j mod N`. Validation P0 reproduced exactly.

**Results, smooth `(N, D, e) = (8, 4, 2)`:** `α(I^(m)) = 7m` for `m = 1..5` (each `d = 7m − 1` checked empty).
Dimensions at `d = 7m`: `2, 3, 6, 28, 86`; products of the two degree-7 forms give `m + 1`, so genuinely new
symbolic forms appear from `m = 3` on. P3 (no new forms) is refuted; P1 (a degree drop below `7m` by `m = 6`) has
not occurred through `m = 5`.

**Why the ratio is pinned `[P]`.** If a line `ℓ` outside the base locus meets `U` in `t` points, `F|_ℓ` has degree `d`
and vanishes to order `m` at each, so `α(I^(m)) ≥ t m`. Random domains have lines with `7` bad points at
`(8, 4, 2)` (§5) and `d_0 = 7`, so `α̂ = 7` is forced **for random domains**. `[X]` for the smooth domain: by round note §249, a `7`-point line on `μ_8` exists only at primes dividing a listed set of algebraic norms (e.g. `17 | 18496`); at other split primes the smooth maximum is `6`, so in characteristic `0` the smooth `α̂ ∈ [6, 7]` is not forced, and `m = 6, 7` at `d = 7m − 1` is the decisive horizon test. In general **`α̂(I_U) ≥ max_{ℓ ∉ Bs} |Bad(ℓ)|`: multiplicity can
only bring the polynomial bound down to the true maximum**, and is informative only where `d_0` exceeds it. At the
prize this is the statement that a sharp method must have `α̂` between the binding census (`2^{124.2}`) and the
budget (`2^{126.86}`). Next configuration: `(16, 4, 2)`, `d_0 = 15`, with a line census at `p = 97` for the true
maximum.

**Grothendieck-group reading.** `K_0(Rep μ_N) = R(μ_N) ≅ Z[X]/(X^N − 1)` is the ring of the co-syndrome calculus, and
its Adams operations `ψ^q : X ↦ X^q` are that calculus's twists `S(X^q)`, `S(−X)`. The per-weight dimensions are
classes in it (`Reg = 1 + X + ⋯ + X^7`):

| `m` | `[(I^(m))_{7m}]` | `Sym^m [I_7]` |
|---|---|---|
| 1 | `X^5 + X^6` | — |
| 2 | `X^2 + X^3 + X^4` | equal |
| 3 | `Reg − X^3 − X^6` | `X^7 + 1 + X + X^2`; excess `X^4 + X^5 = X^{−1}[I_7]` |
| 4 | `3 Reg + (1 + X^2 + X^4 + X^6)` | `1 + X^4 + X^5 + X^6 + X^7` |
| 5 | `11 Reg − X^3 − X^4` | `X + X^2 + ⋯ + X^6` |

At `m = 4` the class is free plus `[Z[μ_8/μ_2]]`, the forms invariant under `x ↦ −x` inflated from the folded group.
`[C]`: for large `m` the classes lie in the image of the Burnside ring (combinations of `Z[μ_N/μ_{2^j}]`, coefficients
depending only on the 2-adic valuation of the weight), so the fold tower is visible in `K_0` directly; supported at
`m = 4` only.

Other readings: `K_0(F_p[μ_N]) ≅ Z^N` iff `p` splits (otherwise one generator per Frobenius orbit, Brauer characters),
and the decomposition map `K_0(Q(ζ)[μ_N]) → K_0(F_p[μ_N])` carries the incomplete-splitting phenomena; the incidence
variety `{(ℓ, z) : ℓ(z) ∈ 𝒰_e}` has a class in `K_0(Var_{Z[ζ, 1/2N]})` whose point counts give every prime at once
(the motivic form of §3); valuative matroid invariants (Derksen–Fink) see the 2-adic tree subdivision of `Δ(D, N)` as
relations `[Δ(D, N)] = Σ ± [cells]`.

## 16. Framework: an inverse theorem proved by increments along the fold tree `[C]`

**The problem.** A bad challenge is a member of the pencil `s_u + z s_v` that is the window of an `N`-periodic signal
with spectrum (error support) of size `≤ e` in `μ_N`; the prize bounds how many members can be sparse with different
supports unless one support serves the whole pencil.

**Mechanisms (established).** (1) one challenge per support `[P]`; (2) entropy against codimension gives the generic
floor (rung 4113) `[D]`; (3) polyphase: at every scale `M = 2^j` the code is an `M`-fold interleaving of independent
quotient codes, so coset-union supports hit all components in the same places and their residual codimension is
`a/M − 1`, which gives the staircase `[P]`/`[D]`. Since `a* = 2^s + 1` is odd, `e` is odd at the answer point and no
support is a union of `μ_2`-cosets; the binding configurations are one point short of `μ_{8192}`-coset unions
(census `C(128, 62) ≈ 2^{124.2}`).

**Increment step (uniform).** For a line `ℓ` at level `N` with bad supports `{E_z}`: either the supports are spread over
the fold fibres, and each pays its full codimension (polynomial method with multiplicity, sharp down to the true
maximum, §15; integral forms for the prime), or they are concentrated, and the pull-back embedding `ι_τ` (§10, proved)
turns `ℓ` into a level-`N/2` line with excess `a/2` and higher bad density. The density is at most `1` and the tree has
`log₂ N` levels, so the process ends at a spread configuration (generic bound) or a coset union (exact census); the
maximum over the stopping scale is the staircase.

**Evidence.** Extremizers of the uncertainty principle on `Z/N` are cosets; the increment map exists (`ι_τ`); the
`K_0` class of `I^(4)_{28}` at `N = 8` is free plus a part inflated from `μ_8/μ_2` (§15); the structure parallels the
theta-lift chain of the 2026-11-20 announcement (one unit gained per step, exact bookkeeping at the end).

**Fragility.** At the answer point everything is near-symmetric, so each step must tolerate a defect, and the total loss
over about 13 levels must stay inside the `2.6`-bit window between the binding census (`2^{124.2}`) and the budget
(`2^{126.86}`): about `0.2` bits per level.

**Direct test.** On the `N = 16, 32` census, record the bad supports of the richest lines; compute their fibre
histograms and coset correlation per scale; check that spread lines are at the generic level, that rich lines
correlate with cosets at some scale, and that restriction to `L_τ` raises the bad density; measure the per-level defect
loss on near-symmetric lines. The prize is not proved.

## 17. Polynomials, ranks, inequalities across languages `[P]`/`[D]`/`[C]`

**(R1) Kernel bundle `[P]` (Kronecker / Grothendieck).** The Hankel pencil `H_u + z H_v` (`a × (e+1)`) has kernel bundle
`K_ℓ` on `P^1_z` of rank `e + 1 − a`, degree `−a`, splitting as `⊕ O(−ε_i)` (Kronecker minimal indices). For a generic
line in the list regime (`e + 1 ≥ 2a`): `K_ℓ ≅ O^{e+1−2a} ⊕ O(−1)^a`. The trivial summand is the common kernel
`ker H_u ∩ ker H_v` (the scroll vertex; §68's "vertex"); CA = a split locator in it. Projecting from it,
`Λ ↦ M_ℓ(Λ) = [H_u Λ; H_v Λ] ∈ Mat_{2×a}` sends `W_ℓ` to the Segre `P^1 × P^{a−1}`: **bad challenges are the `E` with
`rank M_ℓ(Λ_E) = 1`**, `z` the row ratio. At `D = 4, e = 2`: `K_ℓ = O(−2)`, the scroll is the conic `Γ_ℓ` of §7.
`[C]` rich lines have unbalanced splitting types; testable by Kronecker indices of the census's richest lines.

**(R2) Moments `[P]`.** `(M_ℓ(E))_{1,r} = Σ_{x∉E} u(x) Λ_E(x) x^r` (`r = 1..a`), likewise for `v`: bad iff
`(u + zv)Λ_E ∈ RS[N − a]` (Berlekamp–Welch). Over `C`, Lagrange's identity
`‖A‖²‖B‖² − |⟨A, B̄⟩|² = Σ_{r<t} |A_r B_t − A_t B_r|²` makes badness a Cauchy–Schwarz equality; at the prize prime
(`r ≡ 1 mod 4`) isotropic vectors exist and positivity is lost: positivity is archimedean, its transfer to `𝔭` is the
product-formula step.

**Dictionary.** Code: band-limited polynomials / full-rank Vandermonde / `U^k_N` / Fekete points / cycle and Johnson
graphs / `R(μ_N)`, `K_0(F_p[μ_N]) = Z^N` iff split. Error set: locator / Hankel kernel / rank-`e` flat / pole of a
secant hyperplane / vertex of `J(N, e)` / idempotent sum. Line: `u + Zv` / Hankel pencil, `K_ℓ` / pencil of modular cuts
/ conic in the chord plane / `[K_ℓ] ∈ K_0(P^1)`. Fold: Graeffe / polyphase block Hankel / element pairing and 2-adic
tropical tree / half-turn and Segre quadric / 2-fold cover `C_N → C_{N/2}` / inflation `Z[μ_N/μ_2]`. Prime: integral
forms / reductions / characteristic set / product formula / decomposition map.

**Bounds.** Singleton (Vandermonde, uniform matroid, general position); Johnson (Cauchy–Schwarz, Guruswami–Sudan,
spherical codes, Delsarte LP, Riemann–Roch for sections of `K_ℓ` as in BCIKS); generic floor (entropy, Siegel);
Bezout (ring theorem); Waldschmidt (`α̂ ≥` richest line); incidence (Szemerédi–Trotter, Guth–Katz; in `F_p` for small
sets, Rudnev, sum–product, applicable since `N ≪ √p`); expander mixing / Hoffman (the spread case of §16); product
formula (transfer to `𝔭`); duality (Delsarte, MacWilliams, matroid, pole–polar, planar).

**The missing inequality, per language `[C]`.** Polynomials: `α̂ ≤` budget with fold base locus. Ranks: few vertices
on the rank-one locus unless `K_ℓ` is unbalanced. Matroids: Sylvester–Gallai bound for rank-`e` flats of the
represented `U^D_N`. Euclidean: few Cauchy–Schwarz equalities among the moment pairs. Graphs: spectral dichotomy on
the `μ_N`-equivariant Johnson scheme. K-theory: rich lines have splitting types and form classes inflated from fold
quotients.

## 18. R1 tested; contraction form of the threshold; fundamental theorems and the fold `[T]`/`[X]`/`[P]`/`[C]`

**R1 test** (`o026_scripts/foldkernel_20261123/r1/`, predictions written first). `n0 = dim(ker H_u ∩ ker H_v)` (number
of `O` summands of `K_ℓ`) versus bad count, at `(N, D, e) = (8, 5, 3)`, `a = 2`, generic `n0 = 0`, `4·10^5` lines through
two bad points plus `10^5` random lines per run. `p = 41` smooth and random, `p = 73` smooth: the unbalanced fraction is
`≈ 1/p` at every bad count up to `7`; **every line with `9` or `10` bad challenges is balanced** (`415`, `507`, `94`
lines), and unbalanced lines never exceed `8`. `[X]` "rich ⇒ unbalanced". Reversed, `[C]`: unbalanced splitting caps
richness. At `e = 3` the scroll is a quadric surface in `P^3`: balanced is `P^1 × P^1`, unbalanced is a quadric cone
(one ruling, fewer independent positions). `N = 16`, `(D, e) = (6, 4)`, `p = 97`, smooth (`10^5` pair lines, `3·10^4` random): generic `n0 = 1` on every line up to the maximum `40`; `n0 = 2` occurs at rate `≈ 10^{−4}` (`≈ 1/p²`, codimension two) with no excess at any bad count. At this prime the `1820` supports saturate a line (random lines already carry `≈ 18`), so this configuration is counting-dominated and weakly informative.

**Threshold as a matroid splitting `[P]`/`[D]`.** `E` is bad on `ℓ` iff `E` is dependent in the contraction
`(M* + ℓ)/ℓ` (projection of the curve from `ℓ`). Generic lines: the contraction is uniform `U^{D−2}_N`. `e = 2`:
dependent pairs are parallel classes, the incidence graph is a disjoint union of cliques (round note §249); on the
fold-quadric lines the cliques are the `μ_2`-cosets. Rich lines: the contraction splits along coset structure (a
parallel extension of the folded matroid). The radius is the condensation threshold of that splitting: the clique
stratum's entropy balance `n′H_X ≈ log₂ q − λ` (round note, "crystals are pulled-back hyperplanes"), `a* = 8193`.

**Fundamental theorems and their fold versions `[D]`.** Root counting ↔ Graeffe (Theorem 3); finite abelian groups /
duality ↔ inflation–restriction and the tomography Theorem 1, cosets as uncertainty extremizers; symmetric polynomials
↔ `p_j(E²) = p_{2j}(E)` (fold = index doubling on power sums); invariant theory ↔ `C[x]^{μ_m} = C[x^m]`
(Chevalley–Shephard–Todd: the fold is the quotient), polar fixed spaces `E_±`; Galois theory ↔ the Galois cover
`C_N → C_{N/2}`, one chain of subgroups; arithmetic ↔ `(1 − ζ)` totally ramified, the 2-adic valuation tree;
linear algebra ↔ polyphase block Hankel; Nullstellensatz ↔ heights along the tower. **Not descending:** entropy/defect
(§16's window) and multiplicity (`d/dx f(x²) = 2x f'(x²)`). `[C]` The torus derivation `θ = x d/dx` satisfies
`θ(f(x²)) = 2(θf)(x²)`, so `θ`-multiplicity is the fold-compatible notion of multiplicity for the smooth domain; its
moment form is §17 (R2). This is the concrete lead for the missing calculus step.

## 19. θ-multiplicity explored `[P]`/`[D]`/`[X]`/`[C]`

**Intertwining `[P]`.** `Θ = Σ_j j s_j ∂/∂s_j` (torus generator on syndrome space, tangent to `C`). On a fold ruling,
`λ · ι_τ(s') = ι_{λτ}(λ^{−1} · λ² · s')`, so `Θ_N ↔ 2Θ_{N/2} + (τ∂_τ − 1)`.

**θ-multiplicity is an aliasing filtration `[P]`.** For `F` of weight `w_0 mod N`, split by actual weight
`F = Σ_t F_{w_0+tN}` (`t = 0..T`, `T ≈ dD/N`). Then `Θ^i F ∈ I_U` (`i < m`) iff for every `s ∈ U` the polynomial
`g_s(Λ) = Σ_t Λ^t F_{w_0+tN}(s)` has an order-`m` zero at `Λ = 1`. `m = 1` is `I_U`; `m > T` forces each alias into
`I_U`, hence (torus-homogeneous) onto the sweep `T·U` = secant planes through `e` points of one coset `λμ_N`. So
`I_U ⊇ I_U^{θ,(2)} ⊇ ⋯ ⊇ I_{T·U}`; on a line, bad challenges are common zeros of `h_i(z) = Σ_t C(t,i) F_{w_0+tN}(s(z))`,
still `|Bad| ≤ d`: `[D]` θ-multiplicity gives no `d/m` saving.

**Correction to §18 `[X]`.** The chain-rule obstruction `d/dx f(x²) = 2x f'(x²)` concerns multiplicity in the domain
variable (Stepanov in `x`). Syndrome-space (normal) multiplicity is restriction-compatible: `ι_τ` is linear, so
`ι_τ^*(I_N^{(m)}) ⊆ I_{N/2,e/2}^{(m)}`. What fails is constructing level-`N` forms from level-`N/2` forms for
non-coset supports (the Graeffe overflow of the list regime): the missing step is a construction problem.

**θ-jet basis of the bad conditions `[P]`/`[C]`.** The `a` conditions `c_r = Σ_{x∉E}(u+zv)(x) Λ_E(x) x^r = 0`
(`r = 1..a`) are equivalent to `J_i = Σ_r r^i c_r = Σ_{x∉E}(u+zv)(x) Λ_E(x) (θ^i K)(x) = 0`, `i < a`, with
`K = Σ_{r=1}^{a} x^r`. The basis is graded by θ-degree and the fold respects it: for pullback data
`J_i^{(N)} = M^i J_i^{(N/M)}`. Candidate order parameter `[C]`: the θ-defect (least failing `i`) of a support on a line;
spread supports fail early, coset-correlated supports pass low jets automatically. Graded by fold level with an exact
transfer factor, it is a candidate for the level-by-level overlap of `PARISI_FRAMEWORK_FOR_STARK_SAFETY.md`. Test: on
the `N = 16`, `p = 97` census, compare θ-defect distributions of all supports on the richest versus generic lines.

## 20. The tuning-fork reading `[P]`/`[D]`/`[C]`

Dictionary: a syndrome is `D` time samples of a sound with frequencies in `μ_N` (an `N`-tone equal-tempered scale);
an `e`-error is a chord of `≤ e` notes; a codeword is silent in the window; a bad challenge is a mixing ratio `z` at
which `u + zv` sounds like such a chord; CA is sympathetic resonance; the window `D` is the time–frequency resolution
(unique decoding for `e ≤ D/2`, list ambiguity beyond, Johnson where Cauchy–Schwarz stops separating chords).

**Exact parts `[P]`.** The fold is octave decimation: `s_{2i} = Σ_β (w_α + w_{−α}) β^i`, `β = α²`; `α, −α` alias, and
cosets are alias classes (Theorem 1 is polyphase decimation). The tines are the even and odd sectors, the stem node is
the fold centre `O`, and the FRI challenge is the coupling ratio. A tuned fork is a ruling `L_τ = {s_even = τ s_odd}`,
which carries the half-level problem intact: "rich ⇒ symmetric" = only tuned forks ring often. A 2-power domain has
only octave overtones (one chain); composite `N` adds other ratios and coincidences (the `Z/20` counterexample). At
`a = 2^s` symmetric chords ring fully (`2^{194.9}` at 8192); at `a* = 2^s + 1`, `e` is odd, no chord is symmetric, and
forks detuned by one note beat at `2^{124.2}` under the budget `2^{126.86}`.

**Suggested tools `[D]`/`[C]`.** (1) A two-parameter eigenvalue problem: the frequency (shift) pencil of the matrix
pencil method (Prony, Hua–Sarkar), diagonal over the torus and quantized to `μ_N`, against the challenge pencil
`H_u + zH_v`; bad challenges are joint eigenvalues; multiparameter spectral theory (Atkinson) counts them by
determinantal operators, and the fold halves the frequency pencil per octave. (2) Resonance width = the
Cauchy–Schwarz defect of R2 (archimedean only). (3) "Nearly tuned" should mean proximity to a ruling `L_τ` (a locked
tine ratio), not set overlap, consistent with `PARISI_FRAMEWORK_FOR_STARK_SAFETY.md`.

## 21. Trivial and non-trivial bad challenges: the GRH dictionary and an explicit formula `[P]`/`[D]`/`[C]`

**Dictionary.** Completed `Λ = Γ · L` ↔ bad set = local part × global part. Trivial zeros (local factor, exact) ↔
symmetric bad challenges (the local structure at the ramified place 2: fold tree, tropical matroid §14; plus curve
points, at most one per line), exact census and dyadic staircase. Functional equation ↔ the fold involution, the
pole–polar pair `(O, line at infinity)`, `E₊ ↔ E₋` (§10). Critical line ↔ polar fixed spaces `E₊(ι)` and rulings `L_τ`.
RH ↔ (B) of §10 ("rich ⇒ symmetric"). Siegel zeros ↔ accidental coincidences at `𝔭` (O3/B; round note §249's small
primes such as `17 | 18496`).

**Conflicts sit on the symmetric side `[P]`/`[D]`.** One challenge per support; the fibre (supports per challenge) is large
on symmetric lines, where the challenge absorbs the sign layer (§9, §20): symmetric bad challenges carry decoding
conflicts, compressed by the fold. Non-trivial ones are fibre one in the binding regime (general pencils at 8193, round
note §123 / framework §351; the near-symmetric census `C(128, 62)`). Safety is a bound on conflict-free challenges.

**Explicit formula `[P]`.** For any line, with additive characters `ψ` of `F`:
`#{(E, z) : s(z) ∈ Π_E} = C(N, e) q^{−(a−1)} + q^{−(a−1)} Σ_{t ∈ F^a ∖ 0} S_ℓ(t)`,
`S_ℓ(t) = Σ_E 1[⟨H_v^T t, Λ_E⟩ = 0] ψ(⟨H_u^T t, Λ_E⟩)`, where `⟨H_u^T t, Λ_E⟩ = Σ_{x∉E} u(x) Λ_E(x) T(x)`,
`T(x) = Σ_r t_r x^r`. Main term = glass count (floor 4113). Coherent frequencies (phase constant on fold structure, `T`
coset-aligned) are the trivial zeros. `[C]` The safety half is a zero-density statement: few frequencies with large
`S_ℓ(t)` beyond the fold-aligned ones. Pointwise square-root cancellation summed over `q^a` frequencies is far too weak
(the `√q` wall). Positivity (Guinand–Weil in the RH announcement; the Lagrange defect R2 here) is archimedean; its
transfer to `𝔭` is the open step.

## 22. Challenge side and coset structure of the richest horizon lines `[T]`/`[X]`/`[D]`

Coverage check first: torsion cosets / Laurent / Manin–Mumford (GRAPH_PRIZE, THE_UNIFICATION; obstruction "no
Manin–Mumford over `F̄_q`"), the Frobenius lift at 2 / Buium `δ₂` (withdrawn, framework §278), and the folded-RS
contrast (dossier 2026-10-23) are already in the corpus. The challenge side (structure of `Bad(ℓ) ⊂ F`) had little
coverage.

**Test** (`richdump.c`, `rich_analyze.py`; `N = 16`, `k = 12`, `e = 2`, smooth, `p = 97`; `192` lines with `9–10` bad
challenges against `377` sampled lines with `3–5`; rerun on the complete dump, `272` rich lines (`192` with 9, `80` with 10) against `522` sampled: stabilizers `{1: 224, 2: 48}` (18%) on both the `D_16` and the `PGL_2` side, ratio orders `7.6 / 13.3 / 25.9 / 53.2%` against background `6.7 / 13.3 / 26.7 / 53.3%`, sampled lines `7%` reflection-stabilized; conclusions unchanged).
- `[X]` "the bad set of a rich line is a Möbius image of a subgroup coset": `157/192` rich bad sets have trivial
  stabilizer in `PGL_2(F_97)`; `35` have exactly one involution (random `10`-sets: `1/200`). The `35` are the lines whose
  bad pairs are stabilized by a reflection `x ↦ ζ^t/x` in `D_16` (18% of rich lines vs 7% of sampled lines):
  equivariance, not a new mechanism.
- Ratio orders of bad pairs on rich lines match the background (antipodal `8.2%` vs `6.7%`; orders `4, 8, 16` equal):
  no coset concentration.
- Rich lines are built from 3-cliques (e.g. `{1, 7, 11}`, `{6, 9, 12}`): fibres of the degree-3 projection of the cubic
  (round note §249).

**Methodological consequence `[D]`.** At `D = 4`, richness is governed by the cubic's geometry (degree-3 fibres), and
coset-union supports cannot have zero residual codimension; every `D = 4` horizon test (rings, R1, symbolic powers,
this one) is therefore domain-indifferent by construction. The fold can dominate only where `a ≲ M` admits coset-union
supports, which requires larger `D` at a prime large enough to avoid saturation (e.g. `N = 16`, `D = 6–8`, `p ≥ 193`,
sampled lines).

## 23. Coset-union and near-symmetric supports: the defect filter and the parametric census `[P]`/`[D]`/`[C]`

Notation: `M = 2^m | k`, `N' = N/M`, `D' = D/M`, `π(x) = x^M`, `w = u + zv`, `Φ_J(f) = Σ_{y∉J} Λ'_J(y) f(y)` on `μ_{N'}`,
polyphase components `W_c(y) = Σ_{x^M=y} w(x) x^c` (`W_{c+M} = y W_c`). Badness: `c_r = Σ_{x∉E} w Λ_E x^r = 0`, `r = 1..a`.

**Exact coset unions `[P]`.** `E = π^{−1}(I)`: `M | e`, `a = M a'`, and `c_{Mρ+c} = Φ_I(y^ρ W_c)` (`c = 1..M`, `ρ < a'`): bad iff
all `M` polyphase lines `ℓ_c = (U_c, V_c)` are bad at the same `z` with common support `I` (fold recursion for any `M`).
Each `I` imposes `a − 1` conditions; carrier lines (one nonzero component) leave `a' − 1`.

**Defects `[P]`.** `E = π^{−1}(I) ∖ R` (at most one point per fibre), `I' = I ∖ π(R)`:
`Λ_E(x) = Λ'_{I'}(x^M) K_R(x)`, `K_R(x) = ∏_{x_0∈R} (x^M − x_0^M)/(x − x_0)` (a polynomial of degree `d(M−1)`, product of
Dirichlet kernels), and `c_r = Φ_{I'}(W^R_r)`, `W^R_r(y) = Σ_{x^M=y} w(x) K_R(x) x^r`: a defect is a filter applied before the
fold. On carrier lines the filter contributes only `x_0^{t_r}`, so the condition depends on `I'` alone: all
`M (N' − |I'|)` choices of the removed point share one challenge (conflicts on the symmetric side, §21); certificates
`I'` map to challenges injectively. At `a = M + 1`: `|I'| = D' − 2`, residual excess 2.

**Parametric census `[D]`** (assuming lines absorb at most one residual condition, as the two-term / free-certificate
families do): `log₂ Bad_max(a) ≈ max_M [log₂ C(N/M, D/M − ⌈a/M⌉) − max(0, ⌈a/M⌉ − 2) log₂ q]`, hence
`a* = 1 + 2 max{M : log₂ C(N/M, D/M − 2) > A}`. At `N = 2^{20}`, `A = 126.86`: rates `½, ¼, ⅛, 1/16` give last attacked
rungs `8192, 8192, 8192, 4096` (censuses at the binding scale `2^{251.6}, 2^{206.7}, 2^{140.9}, 2^{176.6}`; next scale
`2^{124.08}, 2^{103.2}, 2^{71.7}, 2^{90.6}`), matching NS1003 §31's rotation census at all four rates. Margin
`A − log₂ C(N/M*, D/M* − 2) ≈ 2.8` bits at rate ½.

**The missing statement as two inequalities `[C]`.** (1) Absorption bound: for every line, scale `M` and `(I', R)`, the
filtered polyphase system `{Φ_{I'}(y^ρ W^R_c)}` imposes at least `⌈a/M⌉ − 2` independent conditions on `z` (no line hides
more than one residual rank); equality cases: carrier and two-term lines. (2) Spread bound: supports with large defect
at every scale contribute at most the generic count (the filter `K_R` of degree `d(M−1)` exceeds the window, making the
filtered words generic). The prize is not proved.

## 24. The absorption bound: rank hiding is excluded, torsion-coset excess is what remains `[P]`/`[D]`/`[C]`

**Codimension = generic rank `[P]`.** For the stacked, defect-filtered polyphase pencil `𝓟_ℓ(z) = 𝓗_u + z𝓗_v`
(`a × (|I'| + 1)`, rows `Φ_{I'}(y^ρ W^R_c)`) of generic rank `r(ℓ)` over `F(z)`, bad locators lie on a scroll of codimension
`r − 1` (finitely many eigenvalue fibres excepted, one challenge each). Absorbed conditions `h = a − r` = dimension of
the left kernel, spanned by polynomial row vectors with Kronecker row minimal indices `ν_1 ≤ ν_2 ≤ ⋯`.

**Left-kernel vectors are recurrences `[P]`.** `λ^T H(s) = 0` iff the window sequence satisfies the recurrence `λ(X)`,
iff `s ∈ Π_B` for `B = div λ` on the extended curve (including `ν(0) = e_1`, `ν(∞) = e_D` — the torus-fixed points — and
osculating points). Any divisor of degree `≤ D` on the rational normal curve spans an independent space.

**Lemma B `[P]`.** If the left kernel contains `h ≥ 1` constant vectors, both `s_u, s_v` lie in `Π_B`, `B = div gcd`,
`deg B ≤ a − h`; independence gives `Π_E ∩ Π_B = Π_{E∧B}`, so every bad point lies in the fixed `Π_{B ∩ μ_N}`: the line has
CA (common support of size `≤ a − h ≤ e`) or at most one bad challenge.

**Lemma C `[P]`/`[D]`.** Row index 1, `λ(z) = λ_0 + zλ_1`: `s(z) ∈ Π_{div λ(z)}`; `z` is bad iff the coefficients at
non-domain points of `div λ(z)` vanish; every `z` whose fibre of `φ = −λ_0/λ_1` lies in `μ_N` is bad (at most `N/deg φ`);
for `φ = x^M` the bad set is `−μ_{N/M}` (the challenge line carries the folded domain; round note §§62–64 derived).
Higher row indices: a correspondence of bidegree `(ν, a − 1)`, polynomially many `[D]`.

**Consequence `[P]`/`[D]`.** Hidden rank of the level-`N` pencil yields only polynomially many bad challenges.
Exponential families absorb codimension through (1) zero polyphase blocks (carrier lines, `(M − 1)a'` trivial rows) and
(2) one residual equation with many torsion solutions: for delta-like components `Φ_{I'}(y^ρ W)` is an elementary
symmetric function of `I'`, and the residual condition becomes a torsion-point equation (e.g. `e_t(T) = ζ^{ΣT}`) whose
solutions fill torsion cosets. One-shot absorption is a codimension-one equation with positive-dimensional torsion
solution families, not a rank drop.

**Absorption bound, precise form `[C]`.** After removing zero blocks, the residual conditions define
`X_ℓ ⊂ Sym^{|I'|}(G_m)` of codimension `c = ⌈a/M⌉ − 1` (equations in elementary symmetric functions of `I'`); bad
certificates are its torsion points. Required: no doubly anomalous torsion intersections — every torsion coset `T`
meets `X_ℓ` with excess `dim(T ∩ X_ℓ) − (dim T − c) ≤ 1`, except for CA lines. This yields the census of §23 with
`⌈a/M⌉ − 2`. It is a Bombieri–Masser–Zannier / Zilber–Pink-type statement on a symmetric torus; the derivation identifies
it as the single inequality needed and excludes rank-based absorption. Caveats: characteristic 0 (transfer to `F_r` is
the O3/B step); effective bounds needed.

## 25. The abstract framework: a Harder–Narasimhan / slope formalism on the fold filtration `[D]`/`[C]`

**Object.** The bad certificates of a line, filtered by the fold tower `μ_N ⊃ μ_{N/2} ⊃ ⋯`. Stratum `𝒮_M` = coset
skeletons at scale `M` (with defect). Degree `deg 𝒮_M = log₂ C(N/M, D/M − ⌈a/M⌉) ≈ (N/M) h(1−ρ)` (free combinatorial
bits from the smooth domain); cost `(⌈a/M⌉ − 2)₊ log₂ q` (each unabsorbed residual condition is an evaluation at `𝔭`;
the product formula makes the cost real); slope `μ_M = deg − cost`.

**HN statement `[C]`.** `log₂ max_ℓ |Bad(ℓ)| = max_M μ_M + O(log N)`, the generic part semistable. Answer point:
`a* − 1 = 2M*`, `M* = max{M : (N/M) h(1−ρ) ≳ A}`, hence
`δ* = (1 − ρ) − θ · h(1−ρ)/log₂(ε* q)`, `θ` the dyadic phase, in `(1, 2]` up to the `O(log N)` Stirling correction (`θ ≈ 0.99` at the prize: `a* = 8193`
against `N/A ≈ 8266`): capacity minus entropy over the log of the field size. The glass floor has `log₂ q` in place of `log₂(ε* q)`; the ratio `log₂ q / log₂(ε* q) ≈ 2.009` is the round note's
"ratio to REM". §23's four-rate table is this polygon evaluated.

**Why this abstraction.** Canonical (HN filtrations are unique; the strata are the subgroups, not chosen families);
uniform in the parameters; the prime enters only as `log q` per condition; the smooth domain is what makes
destabilizing strata exist (a random domain has only the semistable glass part). Readings: GRH (§21: main term =
semistable part, coherent frequencies = destabilizers); Parisi (free energy `max(entropy − β·energy)`, `β = log q`,
condensation onto the top stratum); matroids (§13–14: splittings of the contracted matroid along the coset tree);
K-theory (§15: inflation classes `Z[μ_N/μ_M]`). The 2026-11-20 RH announcement uses the Bost slope inequality.

**The one inequality `[C]`.** Slope inequality: for every line `ℓ` and sub-configuration `𝒯` of its bad certificates,
`log₂|𝒯| ≤ max_M μ_M + O(log N)`. Within a stratum it is §24's absorption bound (no doubly anomalous torsion
intersections); across strata it is the spread bound (semistability of configurations away from every stratum).
Arithmetic form: a Bost-type slope inequality for the hermitian lattice of certificate locators over `Z[ζ_N]`, with
the smooth domain's explicit heights (Fekete at `∞`, the 2-adic tree at `(1 − ζ)`) against `log N𝔭 = log q` per
condition. The prize is not proved.

## 26. Corrections before banking (design review) `[X]`/`[D]`

- **Lemma C as stated in §24 is corrected `[X]`/`[P]`.** A left-kernel vector of the `a`-row pencil has degree
  `≤ a − 1`; the `−μ_{N/M}` example uses the recurrence `X^M + z` of degree `M` with `D = 2M`, so it is not an instance.
  In the list regime `2a − 2 ≤ e + 1`, a row-index-1 vector `λ_0 + zλ_1` forces (Vandermonde on the cross term
  `λ_0 ⋆ s_v + λ_1 ⋆ s_u = 0` over `e + 1` positions) `s_u, s_v ∈ Π_B` for the common roots `B`, so Lemma B applies.
  The Möbius-image bad sets of round note §§62–64 live outside the list regime: at `N = 16`, `D = 8`, `e = 5`, `a = 3`
  the moving-recurrence pencil has bad set exactly `−μ_4` (`o026zzze`).
- **F1.** The HN statement's `O(log N)` is ~20 bits; the margins are `2.78, 23.61, 55.17, 36.25` bits (exact, `o026zzze`;
  §16's 2.6 and §23's rounded values superseded). Any proof must be an explicit count.
- **F2.** `Proxigap/TowerInduction.lean` already records that `E(v+1) ≤ C·E(v)` fails for every `C`: no tower assembly;
  polyphase reaches the binding scale in one step.
- **F3.** Strata `π^{−1}(I) ∖ R` miss hybrid supports (full cosets plus a partial set elsewhere); the spread bound must
  peel them.
- **F4/F5.** "Generic count" must be a proved count. Over `F_r` every point of `F̄_r^*` is torsion and lines do not lift,
  so §24's BMZ / torsion-coset framing is characteristic-0 only.
- **F6.** At `a = 8193`, `M = 8192` has `⌈a/M⌉ = 2`, cost `0`: the binding stratum is purely combinatorial
  (`C(128, 62)` certificates). Multiplicative losses above `2^{2.78}` break rate ½.
- **Already banked.** Round note §253 proves the base locus of §3 (two degree-`(N−1)` equations cut out exactly the
  domain chords plus the cubic) for even `N`, `3 ∤ N`.

## 27. The Goldbach / circle-method dictionary `[D]`

Partly in the corpus already (STATE_wozniak: sieve parity problem ↔ the mod-2 fold layer's blindness to signs).
- Major arcs (small-denominator rationals, coherent sums, main term) ↔ fold-aligned frequencies of §21's explicit
  formula (2-power denominators, constant on cosets): the exact symmetric census.
- Minor arcs (cancellation needed) ↔ non-aligned frequencies: the spread bound.
- Singular series with its factor at 2 ↔ the census law as a product of local fold factors; the ramified place 2 sets the
  staircase.
- Binary Goldbach's local condition at 2 (n even) ↔ parity at the answer point (`a* = 2^s + 1` forces `e` odd: no exactly
  symmetric support; binding configurations are one point short of a coset union).
- Parity problem ↔ the sign layer, invisible to the fold, absorbed only by the challenge.
- Ternary Goldbach proved with explicit constants (Vinogradov; Helfgott), binary open ↔ rates `⅛` (55.17-bit margin)
  and `1/16` (36.25) have room; rate `½` (2.78) is binary-tight. Methodological transfer only (binary Goldbach is open):
  exact major-arc main terms (coset strata), explicit minor-arc constants (spread bound), parity handled by the local
  factor at 2; close the roomy rates first with a Helfgott-style explicit budget table.

## 28. The mechanism of 2: unique involution, 2-rigidity, halving; the Schubert frame `[P]`/`[C]`

**Facts `[P]`.** (1) Unique involution: every nontrivial subgroup of `μ_{2^n}` contains `−1`; the lattice is a chain, so
the fold tree / HN filtration is canonical (class-equation form already in THE_BEAUTIFUL_CHAIN item 2). (2) 2-rigidity:
`ζ^i − ζ^j` is a unit times a power of `(1 − ζ)`, so every per-support quantity — `Λ_E(x)` (`x ∉ E`, any `E`),
`Λ'_{I'}(y)`, the defect filter `K_R(x)` (a ratio of cyclotomic differences, `M x_0^{M−1}` at `x_0`, `0` on fibre-mates) —
is `0` or a 2-unit, invertible at every odd prime: each support's condition and its rank are the same at every odd
prime (extends GEOMETRIC_PRIZE §3.6 from Vandermonde minors to all per-support data). The prime enters only through
cross-support minors/resultants (Schur-type sums). (3) Halving: one bit per fibre at the critical scale;
`N/M* ≈ log₂(ε* q)`.

**Schubert frame `[P]`.** A line is a point of `G(2, D)`; "ℓ meets `Π_E`" is the special Schubert condition
`σ_{a−1}(Π_E)` (codimension `a − 1`). `|Bad(ℓ)|` = number of the `C(N, e)` varieties `σ_{a−1}(Π_E)` through `ℓ` (CA
excluded). Generic bound: supports in general position give `T ≤ 2(D − 2)/(a − 1)` (`≈ 128` at the prize); everything
beyond is excess intersection. At `D = 4` (`(8,4,2)`, `(16,12,2)`) the bound is `4` and the maxima `7`, `10` are excess
from the cubic's 3-fibres (§22), not from 2.

**(E2) `[C]`.** In characteristic 0, every excess component of `⋂ σ_{a−1}(Π_E)` beyond the dimension count comes from
fold (coset) nesting and contributes at most its binomial census; at an odd prime, further components need a
cross-support resultant divisible by `𝔭`, bounded by height over `log r`. Only the configuration of planes (defined
over `Z[ζ, 1/2]`) must lift to characteristic 0, not the line (answers F5). Tools: excess intersection
(Fulton–MacPherson) on `G(2, D)`, Laurent / torsion cosets for the characteristic-0 half, the product formula for the
prime half.

## 29. Correction to the margin; fold quotients, the φ-closure lemma, and fold multiplicity `[X]`/`[P]`/`[C]`

**Correction `[X]`.** `notes/CLOSING_PROOF_ASSEMBLY_20261018.md` §3: the extremal known line at 8193 is the π-pencil,
census `3.97·C_1 = 2^{125.09}` (clique `2.03·C_1` + twisted `1.94·C_1`), margin ≈ 1.74 bits. The census law of §23 /
round note §260 counts only the clique (rotation) layer; its "margin 2.78 bits" is the value of the formula, not the
margin at the answer point. Open statement there: (RB), split into L1 (rich ⇒ carrier; proved for clique
certificates, missing for twisted), L2 (Step B, characteristic 0), L3 (field lemma at `r`).

**Fold quotients `[P]`.** A fold of `L` is a degree-`M` rational map whose fibres partition `L`. For `μ_N`: cyclic folds
`x ↦ x^M` (quotient by `μ_M`) and dihedral folds `x ↦ x^{M/2} + η x^{−M/2}` (quotient by a dihedral subgroup of order
`M`; `2N/M` per scale). Over `F̄` every involution of `PGL_2` is conjugate to `x ↦ −x` (Möbius `g` sending the fixed pair
`{±√η}` to `{0, ∞}`); MCA is Möbius-invariant (round note §227), so the twisted layer of `μ_N` is the clique layer of
`g(μ_N)` (negation-closed, not a subgroup).

**φ-closure lemma `[P]`.** For a fold `φ` and support `E`, `cl_φ(E) = φ^{−1}(φ(E))`; `Π_E ⊂ Π_{cl_φ(E)}`, so all bad
supports with the same closure `K` of positive excess share one challenge unless `ℓ ⊂ Π_K` (then at most `|K|`): the
φ-certificates of a line number at most the number of φ-closures (G1.2 for any fold); the sign layer is absorbed
because every support inside one closure collapses to one `z`.

**Fold Multiplicity `[C]`.** A non-CA line is a carrier for at most two folds at a given scale (the rotation and at most
one reflection; commuting involutions of `P^1` form at most a Klein four-group). With L1 for every fold:
`|Bad_{8193}(ℓ)| ≤ 2·C(128, 63) + rest = 2^{125.15} + rest` against `2^{126.86}`; the π-pencil (clique + twisted ≈ two
folds) is the equality case. (RB) then needs: L1 on the non-subgroup domains `g(μ_N)`, (FM), and the spread rest.
Direct test: the 48 reflection-symmetric rich lines of §22 against the rotation and reflection quadrics.

**(FM) horizon check `[T]`** (`fm_test.py`; `N = 16`, `k = 12`, `e = 2`, `p = 97`, lines converted to window
coordinates; chord-surface membership by a gcd test, validated on `X_0 = X_2 = 0 ⊂ S_rot` and a random line): none of
the `272` rich lines lies on any of the `17` fold surfaces (rotation, `16` reflections); `1` of `522` sampled lines lies on
one reflection surface. At `D = 4` richness does not come from folds (§22), and fold lines carry at most `N/2 = 8 < 10`:
the test is vacuous here; (FM) must be tested in the fold-active regime (`D ≥ 6`).

## 30. Enumerative geometry: Schubert counts, the secant conjecture, and A¹-counts `[P]`/`[D]`/`[C]`

**Enumerative form `[P]`.** `|Bad(ℓ)|` = number of the `C(N, e)` special Schubert varieties `σ_{a−1}(Π_E)` through `ℓ ∈ G(2, D)`.
For `T` planes in general position with `T(a−1) = 2(D−2)` the number of common lines is the Schubert number
`∫_{G(2,D)} σ_{a−1}^T` (`D = 4`, `a = 2`: 2 lines meet 4 general lines); beyond that no line meets them all. Rich lines are
excess intersection (Fulton–MacPherson), with the fold strata as distinguished components (§25).

**Secant flags `[D]`/`[C]`.** LANE_G §4 reduced (Loc)/(MC-sharp) to osculating-flag Schubert calculus (literature request:
Eremenko–Gabrielov, Mukhin–Tarasov–Varchenko, unverified). Our `Π_E` are secant planes of the rational normal curve; the
relevant literature is the Secant Conjecture of real Schubert calculus (Sottile et al.; García-Puente, Hein, Hillar, Martín
del Campo, Ruffo, Teitler — from memory, to verify at source): flags secant along pairwise disjoint intervals of `RP^1` give
real, transversal solutions. `μ_N` is a real configuration (Cayley transform; MCA is Möbius-invariant). Cosets of `μ_M`
interlace maximally. (E3): `⋂ σ_{a−1}(Π_{E_t})` has excess only if the supports interlace in a fold-structured way;
arc-separated families are transversal. Characteristic-0, configuration over `Z[ζ, 1/2]`; transfers to odd primes by
2-rigidity (§28) except at cross-support resultants.

**A¹-enumerative geometry `[C]`.** Counts over arbitrary fields lie in `GW(k)` (Kass–Wickelgren); `GW(F_q) ≅ Z ⊕ F_q^*/(F_q^*)²`
(rank plus a `Z/2` discriminant); over `R` a signature: a canonical mod-2 invariant of the bad count, a second K-theory home
for the role of 2 (cf. §15).

**Next.** Verify the secant-conjecture literature at source; test (E3) at `D = 4` (lines meeting 4 chords of `μ_16`:
arc-separated vs interlaced choices, generic count 2) — meaningful at the horizon, unlike the fold tests.

**(E3) at `D = 4` is classical `[P]`.** Four pairwise skew lines of `P^3` have 2 or infinitely many common transversals,
infinitely many iff they lie in one ruling of a smooth quadric. A quadric through the twisted cubic `C` has one ruling of
chords of `C`, the pairs `{α, ι(α)}` of one involution `ι` of `P^1` (the `g^1_2` cut by the ruling). Hence four disjoint chords
have excess intersection iff they are orbit-pairs of one involution; for `μ_N` the relevant involutions are the dihedral
ones (rotation: the fold quadric, §7; reflections: `Q_η`, §29), and the excess lines (other ruling) meet `N/2` chords each.
Arc-separated chords cannot all be orbits of one `μ_N`-preserving involution: transversal (the secant-conjecture picture).
At `D = 4` rich lines have two sources: involution reguli (fold-type, `N/2` bad points) and degree-3 projection fibres
(round note §249's triangles; the maximum `10` at `N = 16`). Target: the higher-`D` analogue (excess transversals of `T`
secant `(e−1)`-planes of the rational normal curve).

## 31. The number 2: one group acting in six places `[D]`/`[C]`

`Z/2 = {±1}` acts (1) on the domain: the unique involution `x ↦ −x`, chain lattice, fold tree (binary trees, dyadic
intervals, Haar/Walsh, 2-adics); (2) on vector spaces: ±1 eigenspaces = polyphase sectors, sign layer = −1 part, the
challenge mixes the tines (super/bigraded objects); (3) on the field: square roots, Legendre symbol, split/inert, char-2
collapse where the fold is Frobenius (double covers, Kummer theory); (4) via pairings: code duality, apolarity,
pole–polar, deletion/contraction, kernel/cokernel (Lemma B is a cokernel statement), quadrics, Cauchy–Schwarz/Johnson
(co-themes: cohomology, co-syndromes; positivity only archimedean); (5) on counts: `|X| ≡ |X^{Z/2}|` mod 2 (class
equation), odd `a*`, Lucas/Kummer carries, binomials ≈ `2^{Nh}` (one bit per fibre), the `GW(F_q)` discriminant, the
parity problem, non-binary matroids (`U_{2,4}`); (6) on the pencil: `G(2, D)`, PGL_2 and cross-ratios on the challenge
line, the bilinear term `z s_v` (one challenge per support). The prize is their competition: symmetry (1–2) makes rich
lines, parity (5) forbids exact symmetry at the answer point, the field (3) decides rationality, the pairing (4) moves
between syndromes and locators, dimension 2 (6) makes it a count.

Unused tools `[C]`: Smith theory (`dim H^*(X^σ; F_2) ≤ dim H^*(X; F_2)`) bounding fold strata (fixed loci of dihedral
involutions, §10) by their ambient level by level; cross-ratio rigidity on the challenge line (bad challenges of fold
lines are Möbius images of domain points, so their cross-ratios are 2-rigid cyclotomic numbers; generic cross-ratios on
a rich line would certify a non-fold line) — testable on the §22 dump.

**Smith theory `[D]`/`[X]`.** Smith's inequality bounds the fixed locus by the whole (`Σ dim H^*(X^σ;F_2) ≤ Σ dim H^*(X;F_2)`);
safety needs the reverse. For σ-stable lines the class equation gives the exact split
`|Bad(ℓ)| = |Bad^σ(ℓ)| + 2|Bad_free(ℓ)/σ|` (free orbits map 2-to-1 to the folded problem) — an attack/census tool;
non-symmetric lines carry no σ-action; symmetrizing `ℓ + σℓ` doubles the support (`E ∪ σE`, size up to `2e > D` in the list
regime) and is vacuous. Do not use Smith-type Z/2 tools for the safety half. (The `D_8`-stability of the degree-48 symbolic
forms of Stage 0 is automatic: `U` is dihedral-invariant and reflections send weight `w` to `5d − w ≡ 0 mod 8`.)

## 32. Challenge-side transport: the safety statement in "whole ≤ stratum × degree" form `[P]`/`[T]`/`[C]`

**Cross-ratio / transport test `[T]`** (`xratio_test.py`; `N = 16`, `k = 12`, `e = 2`, `p = 97`; `m(Z) = max_g |g(Z) ∩ (μ_16 ∪ {0,∞})|`
over Möbius `g`). Control fold line `X_0 = X_2 = 0`: `Z = μ_8`, `m = 8/8`. Rich lines: 9-point bad sets `m = 9` for `96/192`
(else 7), 10-point sets `m = 9` for `64/80` (else 8). Random sets of the same sizes: `m = 9` for `1/73` 9-sets, none for
10-sets (typically 7). Rich bad sets are (nearly) Möbius images of domain points — although these lines are not fold
lines (§29). Generalizes round note §63 (Möbius bad sets at error weight 1).

**Local lemma (corrected) `[P]`/`[X]`.** For `|K| ≤ D` and `K' ⊆ K` where the line's `K`-coefficients are not identically
zero, the bad challenges with support inside `K` number at most `⌊|K'|/(|K'| − e)⌋` (up to `e + 1`); the first version
(`|K|/(|K| − e)`) failed on the dump (3 inside a 4-window, from a coordinate vanishing identically). Double counting it
gives only the packing bound.

**Reformulation `[P]`.** Bad challenges = projective directions of `W/C`, `W = C + ⟨u, v⟩`; bad supports = dependent
`e`-sets of `M(W^⊥)` (codimension-2 subcode of the MDS dual); `z(E) = −A_r(E)/B_r(E)`, moment forms linear in the line and
polynomial in `E`'s elementary symmetric functions.

**(T1) `[C]`.** For every non-CA line and the binding scale `M` there is a rational map `ψ_ℓ` of degree `≤ d` (independent of
`N`) with `Bad(ℓ) ⊆ ψ_ℓ(certificate set at scale M) ∪ (≤ P(N) exceptions)`; then
`|Bad(ℓ)| ≤ d·C(N/M, D/M − 2) + P(N)` — the safety direction ("whole ≤ stratum × degree"). `d = 2` is §29's
`2·C(128, 63)` (clique + twisted); (FM) ⟺ `d ≤ 2`. Route: show the moment ratio factors through the fold quotient up to a
bounded-degree map (polyphase §260), exceptions by Lemma B. Next: recover `ψ_ℓ` on the 96 fully aligned lines (which
domain point maps to each bad challenge); repeat in the fold-active regime (`D ≥ 6`).

## 33. Smooth-domain higher-order MDS, first case: MDS(3) defects are concurrent diagonals `[T]`/`[P]`/`[C]`

Template: Brakensiek–Gopi–Makam (generic RS reach list-decoding capacity: bad events force intersection/zero-pattern
determinants that are nonzero polynomials in generic evaluation points). Our column spans are the secant planes `Π_E`.
RS is MDS, so pairwise intersections are generic for every domain; the first possible defect is `ℓ = 3`.

**Census `[T]`** (`hmds/hmds3.py`, exhaustive, `N = 8`, `p = 2013265921`, generic value from random domains index-wise):
`(D, e) = (4, 3)`: 80 defect triples of 27 720 (all defect 1); `(5, 4)`: 40 of 54 740; `(6, 4)`, `(6, 5)`: none.
**Classification `[T]`** (`hmds/classify3.py`): every defect triple has a common core of size `e − 2` and residual pairs in
one involution of `P^1` (the three residual quadratic locators are linearly dependent); 120/120, no exceptions.
**Why `[P]`:** projecting the rational normal curve from the `e − 2` core points gives a conic; the planes become three
secants, and excess intersection means they are concurrent; by Frégier, secants of a conic are concurrent iff their pairs
lie in one involution (centre = the concurrency point; rotation `x ↦ −x`: centre `O`, diameters; reflections: centre at
infinity, parallel chords). So the MDS(3) defects at this level are the triples of concurrent (extended) diagonals of the
regular `N`-gon — the Poonen–Rubinstein problem (already cited in the corpus), here including exterior concurrencies.
Most defects use involutions outside `D_N` ("sporadic" for `D_N`).

**Dictionary to block rigidity `[D]`.** An MDS(ℓ) defect = a common core plus residual locators spanning less than generic:
the data of `THE_BLOCK_RIGIDITY_THEOREM.md` (disjoint blocks with locators in a pencil). With `r = 3` blocks of size 2,
below block rigidity's hypotheses (`r ≥ 26`), non-coset pencils exist (the sporadic concurrencies); with many blocks
the affine branch forces cosets (the fold). The smooth-domain higher-order MDS theorem is block rigidity read as an
intersection statement; open: the first (equal-products) branch and the passage from plane intersections to lines
(Schubert transversals, §28). Next: `ℓ = 3` at larger excess (`D − e ≥ 2`) and `N = 16`; `ℓ = 4` (where the
transversal-line condition first differs from plane intersections).

## 34. Higher-order MDS for secant planes and lines: the μ-basis equations `[P]`/`[D]`/`[C]`

**Intersections `[P]`.** `Π_E^⊥ = A_E = X Λ_E F[X]_{<a}` (`a = D − e`). Hence
`dim ⋂_{i≤ℓ} Π_{E_i} = D − ℓa + dim Syz_{<a}(Λ_{E_1}, …, Λ_{E_ℓ})`. With core `C = ⋂ E_i`, `Λ_{E_i} = Λ_C R_i` (binary forms of degree
`r = e − |C|`, no common root), the syzygy module is free of rank `ℓ − 1` with μ-basis degrees `μ_1 ≤ … ≤ μ_{ℓ−1}`, `Σ μ_j = r`
(Hilbert–Burch / Grothendieck splitting of `ker(O(−r)^ℓ → O)`), so
`dim ⋂ Π_{E_i} = D − ℓa + Σ_j (a − μ_j)_+`. Generic = balanced μ-basis; **MDS(ℓ) defect = Σ_j (a − μ_j)_+ − Σ_j (a − μ_j^{bal})_+ ≥ 0**
(Schur-convex, Karamata). Defect only if some syzygy has degree `< a`. One invariant with R1 (Kronecker indices) and §24
(left kernel).

**Lines `[P]`.** `L` meets `Π_{E_t}` iff `dim(L^⊥ ∩ A_t) ≥ a − 1`; so `T` supports are bad on one line iff there are hyperplanes
`B_t ⊂ A_t` with `dim Σ_t B_t ≤ D − 2`. With `B_t = {f ∈ A_t : f(s_v) = 0}`: exact criterion `rank(ev_v) ≤ T − 2 + (D − δ)`,
`ev_v : Syz_{<a}(Λ_{E_t}) → F^T`, `(g_t) ↦ (ψ_v(X Λ_{E_t} g_t))_t`, `δ = dim Σ_t A_t`. Necessary:
`Σ_{j≤T−1} (a − μ_j)_+ ≥ T(a − 1) − (D − 2)` (informative only for `T ≲ e`: beyond `e + 1` constant syzygies are automatic; the
content is then the rank of `ev_v`).

**Smooth domain `[P]`.** `ev_v(g)_t = Σ_{x∉E_t} v(x) x Λ_{E_t}(x) g_t(x)`, weights 2-units (§28); the identity `Σ_t g_t Λ_{E_t} ≡ 0`
gives the automatic dependency `Σ_t ev_v(g)_t = 0` (rank `≤ T − 1`); badness on one line needs exactly one more (rank
`≤ T − 2` when `δ = D`): the one-shot absorption of §§23–24 as an equation. Sources: constant syzygies (block rigidity ⇒
cosets), the direction `v` (carrier/pull-back lines, `ev_v` factors through the fold), low-degree non-constant syzygies
(moving pencils — open).

**Target `[C]`: moving block rigidity.** Subsets of `μ_{2^n}` whose locators carry low-degree syzygy mass `Σ_j (a − μ_j)_+`
beyond the balanced value, in proportion to their number, are fold-structured (coset unions up to bounded defect, or the
equal-products branch); equivalently `ev_v` drops rank by more than one only on fold-structured families. Block rigidity
(affine branch, proved) is the `μ_j = 0` case; technique to extend: the Galois dilation `σ_a` acts on syzygies preserving
degrees (μ-basis descent along the fold via polyphase/Graeffe).

## 35. Affine symmetry, co-bad tuples, and the Schubert resultant `[P]`/`[D]`/`[C]`

**Symmetry `[P]`.** Over `Q(ζ)`, `σ_a` (odd `a`) on coefficients with the coordinate permutation `i ↦ ai` preserves RS
semilinearly (`(f(ζ^i)) ↦ (f^σ(ζ^{ai}))`): the characteristic-0 problem has the affine group `Aff(Z/N)` (rotations linear,
dilations Galois). Over `F_r` only the linear part survives (no field automorphisms; `x ↦ x^a` is not Möbius,
`deg f(X^a) = a(k−1) ≥ k`); the semilinear part relates the reductions at `𝔭` and `σ_a(𝔭)`.

**Co-bad tuples `[P]`.** A `T`-tuple of supports is co-bad if some line is bad at all of them, iff
`⋂_t σ_{a−1}(Π_{E_t}) ≠ ∅` in `G(2, D)`: an integral condition in the Plücker coordinates of the `Π_{E_t}` (products of
Vandermonde factors, 2-units, §28), defined over `Z[ζ, 1/2]`, `Aff(Z/N)`-stable in characteristic 0 (Galois dilation acts on
co-badness although lines over `F_r` do not lift). At `T(a−1) = 2(D−2) + 1` it is one Schubert resultant `R_𝒯 ∈ Z[ζ]`
(Chow form of the incidence): co-bad in characteristic 0 iff `R_𝒯 = 0`; accidental at `𝔭` iff `𝔭 | R_𝒯 ≠ 0`.

**Where block rigidity's mechanism applies `[P]`/`[D]`.** It needs a block function with values in `μ_N` (`ρ_a(x^a) = ρ(x)^a`).
The challenge function `z(E) = −A_r(E)/B_r(E)` is a block function on fold strata (φ-closure lemma, §29), and
`z_{σ_a ℓ}(E^a) = σ_a(z_ℓ(E))` in characteristic 0; the loop closes only for lines fixed by `σ_a` (values are arbitrary
algebraic numbers otherwise). Galois dilation constrains lines with structured coefficients, not general lines over `F_r`
(the corpus's "the safety half must be field-free", derived).

**Split `[C]`.** (MBR₀) every characteristic-0 co-bad family beyond the generic count (`R_𝒯 = 0`) is fold-structured — a
statement about support configurations only, `Aff(Z/N)`-invariant; tools: Galois dilation on the μ-basis (§34), Laurent on
the torsion points of `{R = 0}`; block rigidity is its constant-syzygy case. (MBR_𝔭) the challenges from tuples with
`𝔭 | R_𝒯 ≠ 0` number at most the budget minus the census; per tuple decided by the product formula (archimedean:
Hadamard on Vandermonde Plücker coordinates; 2-adic: the tree), but the count over tuples is the generic count, whose
deterministic form is the polynomial-method step (§9's deficit). Next: degree and Newton polytope of `R_𝒯` in the
Plücker coordinates of secant planes (explicit for the rational normal curve), for an Ehrhart / mixed-volume generic
count replacing the heuristic `q^{−(a−1)}`.

## 36. Plücker–Schur form of badness, the clique reformulation, and why point counts cannot see `q` `[P]`/`[D]`/`[C]`

**Plücker–Schur `[P]`.** Bialternant: the `e × e` minors of `[h_x]_{x∈E}` (rows `J ⊂ [1, D]`) are
`∏_E x · V(E) · s_{λ(J)}(E)`; the first two factors are 2-units common to all `J`, so the Plücker point of `Π_E` is the Schur
vector `(s_λ(E))_{λ ⊂ e×a}` (dually: `a × a` minors of the `a`-row Toeplitz matrix of `c(E)`, degree `a` in the elementary
symmetric functions, Jacobi–Trudi). With `ℓ_{ij} = u_i v_j − u_j v_i`: `E` is bad on `ℓ` iff for every `(e+2)`-subset `K ⊂ [D]`,
`Σ_{J⊂K,|J|=e} ε(J,K) s_{λ(J)}(E) ℓ_{K∖J} = 0` (bilinear: Schur values of the support against Plücker coordinates of the line).

**Schubert resultant `[P]`.** For `T_0 = 2(D−2)/(a−1)`: `R_𝒯 = Φ(s(E_1), …, s(E_{T_0+1}))`, `Φ` a fixed integer polynomial,
homogeneous of degree `n_{D,a} = ∫_{G(2,D)} σ_{a−1}^{T_0}` in each Schur block; coset-structured supports have plethystic
Schur vectors (`p_M ∘ ·`, the λ-ring of §15), where `R` vanishes identically.

**Vertex set `[P]`.** `Λ_c | X^N − 1` iff `X^N mod Λ_c = 1`: `e` equations in the `e` free coefficients, `C(N, e)` solutions;
bad supports add the `a − 1` conditions of the scroll `W_ℓ` (overdetermined).

**No `q` from point counts `[P]`.** In root coordinates every moment minor has degree `≤ 2` per variable; Schwartz–Zippel on
`μ_N^e` removes at most `2e/N` per condition (≈ 1 at the prize); degree, Bezout or mixed-volume bounds over the grid are
measured against `N`, not `q`. The factor `q^{−(a−1)}` enters only through the line (a `2(D−2)`-dimensional family, `a − 1`
per support): its deterministic form is a dimension (excess-intersection) statement, not a point count.

**Clique reformulation `[P]`/`[D]`/`[C]`.** `|Bad(ℓ)| > T_0` ⇒ every `(T_0+1)`-subset of the bad supports is co-bad (common
line `ℓ`): the bad family is a clique of the `(T_0+1)`-uniform co-badness hypergraph `𝓗` on `C(μ_N, e)` `[P]`; conversely a
clique beyond `T_0` is the bad family of one of at most `n_{D,a}` lines `[D]`. So `max_ℓ |Bad(ℓ)| ≈ ω(𝓗)`,
`𝓗 = 𝓗_0 ∪ 𝓗_𝔭` (`R = 0` in characteristic 0; `𝔭 | R ≠ 0`). Safety ⟺ `ω(𝓗) ≤ 2^{126.86}`: (MBR₀) cliques of `𝓗_0` are fold
strata; clique rigidity mod `𝔭` `[C]`: accidental edges enlarge the maximum clique by at most the margin — every
`(T_0+1)`-subset of an accidental clique must have `𝔭 | R`. Tools: algebraic regularity / Erdős–Hajnal for definable
hypergraphs over finite fields (Tao; Fox–Pach–Suk in the semi-algebraic case), whose constants grow with `D, e`; a usable
version must use that `𝓗` is one polynomial `Φ` at cyclotomic Schur vectors.

## 37. A moment method over lines: the deterministic glass count and the excess requirement `[P]`/`[D]`/`[C]`

**Identity `[P]`.** With `𝓛` the non-CA lines over `F_r` and `S_𝒯 = ⋂_{E∈𝒯} σ_{a−1}(Π_E)`: for every `k ≥ 1`,
`max_ℓ |Bad(ℓ)|^k ≤ Σ_ℓ |BadSupp(ℓ)|^k = Σ_{𝒯 ∈ C(μ_N,e)^k} #(S_𝒯 ∩ 𝓛)(F_r)` (one challenge per support).

**Where `q` enters `[P]`.** Lachaud–Rolland: `#X(F_q) ≤ deg X · π_{dim X}(q)`. With `dim S_𝒯 = d_0(k) + j(𝒯)`,
`d_0(k) = 2(D−2) − k(a−1)`, excess `j ≥ 0`, `N_k(j)` = number of `k`-tuples of excess `j`, `deg_k ≤ (deg σ_{a−1})^k`:
`max_ℓ |Bad(ℓ)| ≤ [Σ_j N_k(j) deg_k π_{d_0(k)+j}(r)]^{1/k}`.

**Generic part `[P]`.** `j = 0` tuples give at most `C(N,e)^k deg_k r^{d_0(k)}` (nothing for `k > T_0`):
`max_gen ≤ C(N, e) r^{−(a−1)} (deg_k r^{2(D−2)})^{1/k}` — the glass count as a theorem for general-position tuples; the
`1/q` per condition comes from `F_r`-points of Schubert intersections (§36).

**Excess requirement `[D]`.** Safety at `B = 2^{126.86}` follows if `Σ_{j≥1} N_k(j) r^j ≲ B^k r^{−d_0(k)}/deg_k` for some `k`.
Structured excess (`R ≡ 0`, fold strata) reproduces the census through the same inequality (a family of size `C_1` gives
`k`-th root `C_1`); accidental excess (`𝔭 | R ≠ 0`) needs excess equidistribution over tuples (each unit `r` times rarer,
up to `K^k`) — an averaged statement about `V_{N,e}` at `𝔭` (the corpus's B/O3 type), not a max over lines. Slack: at the
answer point the glass is `2^{−1.04·10^6}`, so up to `j/k ≈ 4100` the equidistribution may lose `≈ 2^{10^6}` per element;
near full excess (`j/k → a − 1`) the requirement becomes "few large co-bad families" (§36's clique question).

**Reduction `[C]`.** Safety ⟸ (MBR₀: structured excess = fold census) + (accidental excess equidistribution over tuples,
lenient except near cliques) + (clique rigidity mod `𝔭` at the top). Next: the middle piece from the integer polynomial
`Φ` of §36 (excess at `𝔭` rare, one factor `r` per unit, with the `2^{10^6}` slack).

## 38. The moment hierarchy: §37's generic count retracted, pairs are prime-free, and Galois averaging is only logarithmic `[X]`/`[P]`/`[D]`

**(a) `[X]` on §37's "generic part".** For `k ≤ T_0 = 2(D−2)/(a−1)` (so `d_0(k) ≥ 0`),
`(C^k r^{d_0(k)})^{1/k} = C·r^{2(D−2)/k − (a−1)} ≥ C(N, e)`: the factor `(r^{2(D−2)})^{1/k}` is at least `r^{a−1}` exactly
where the generic term is nonzero, so it cancels the glass factor. The generic part gives only the trivial bound.
For `k > T_0` it is **zero**: general-position tuples of that size share no line. The correct content of §37 is
therefore: for `k > T_0`, `Σ_ℓ |BadSupp(ℓ)|^k = Σ_{𝒯 : S_𝒯(F_r) ≠ ∅} #S_𝒯(F_r)`, and **every** contributing tuple has
excess `j ≥ −d_0(k) > 0` over `F̄_r`. The requirement is that k-tuples with a common rational line number at most `B^k`
out of `C(N,e)^k`, i.e. density `2^{−(log₂C(N,e) − A)} ≈ 2^{−1.05·10^6}` per element, against the heuristic
`r^{−(a−1)} ≈ 2^{−2.09·10^6}` (§37's slack, unchanged). Nothing in it is unconditional.

**(b) `[P]` Orders 1 and 2 are prime-free.** Badness of `ℓ` for `E` means that `ℓ` meets `P(Π_E)`, and
`S_{E,E'} = σ_{a−1}(Π_E) ∩ σ_{a−1}(Π_{E'})` depends only on the pair of subspaces up to `GL_D`. Pairs of subspaces are
classified by `(dim Π_E, dim Π_{E'}, dim Π_E ∩ Π_{E'})`. Over `F_r` with `N | r − 1`, the points `h_x` (`x ∈ μ_N(F_r)`,
distinct) are Vandermonde-independent for any `≤ D` of them, so `dim(Π_E ∩ Π_{E'}) = |E ∩ E'|` if `|E ∪ E'| ≤ D`, and
`Π_E + Π_{E'} = F^D` otherwise, **at every prime**. So the first two moments `Σ_ℓ |BadSupp(ℓ)|^{1,2}` are fixed by the
intersection numbers `|E ∩ E'|` and the Schubert calculus of two subspaces. They are identical over `Q(ζ_N)` and at every
`𝔭 | r`, and they do not depend on the smooth domain beyond the MDS property. The prime and the domain first enter at
**order 3**, through the triple-intersection rank `dim Π_1 ∩ (Π_2 + Π_3)`, i.e. the higher-order MDS defects (§§33–34).
Consequently, every excess tuple of §38(a) contains a sub-tuple of size `≥ 3` whose secant planes are in special
position. Order 3 is the lowest order at which this can happen. A tuple can also be defective at order 4 or higher
while all its triples are general (§34's μ-basis formula counts each order separately), so "generated by order-3
defects" is a conjecture, not a consequence `[C]`.

**(c) `[P]` Galois averaging lemma.** Let `𝔉_𝒯 ⊂ Z[ζ_N]` be any ideal attached to an index tuple `𝒯` (exponents in
`Z/N`) that is multiplier-equivariant, `σ_t(𝔉_𝒯) = 𝔉_{t𝒯}` for `t ∈ (Z/N)^*`, and nonzero (no excess in characteristic 0).
Because `r ≡ 1 mod N` splits completely, the `φ(N)` primes `𝔭_t = σ_t(𝔭)` above `r` are Galois-conjugate, and
`t: 𝒯 ↦ t𝒯` permutes the tuples, so `#{𝒯 : 𝔉_𝒯 ⊂ 𝔭}` is the same for every `𝔭_t`. Averaging, and using that the distinct
`𝔭_t ⊇ 𝔉_𝒯` have product norm `r^{#} ≤ N(𝔉_𝒯)`:
`#{𝒯 : 𝔉_𝒯 ⊂ 𝔭} ≤ Σ_𝒯 h(𝒯)/log r`, with `h(𝒯) = log N(𝔉_𝒯)/φ(N)` the mean log-size of a conjugate.
Applied to the Fitting ideals of the order-3 rank conditions, this bounds the **density of accidental triples by
`h̄/log r`**. Here `h̄ ≤ log(Hadamard bound)` of a `2D`-sized cyclotomic determinant, and it is fixed-prime-uniform.

**(d) `[D]` What this rules out.** The lemma is linear in `1/log r`. Arithmetic of a fixed split prime (Galois
transitivity, norms, heights) can make accidents *rare by a factor `log r`*, never by `r` per unit of excess. A rank
drop by `j` at `𝔭` needs only one prime containing the size-`(ρ−j+1)` minors, and minor ideals give no decay in `j`.
The factor `r^{−1}` per condition that §37's requirement needs can therefore only come from **Lang–Weil over a
positive-dimensional parameter**. The supports form a zero-dimensional set, so that parameter must be the line (or the
received word). This is why every route so far has come back to one statement about lines with large k-th moments.
The moment hierarchy reads: orders 1–2 exact and prime-free (b); order 3 is the first place where the domain and the
prime appear, with accidental density `≤ h̄/log r` (c); orders `> T_0` must be controlled by order-3 defect geometry
amplified to `k` elements. That is the clique question of §36, now with a defined generator: **the order-3 defect
hypergraph `𝓗_3 = {(E_1, E_2, E_3) : rank defect}`** and its higher cliques.

**Next derivation.** Bound the size of a family of supports in which every triple is defective, using the classification
shape from §33 (common involution / concurrency): a family whose triples are all concurrent-type has a common fixed
structure (a Helly-type step from triples to the whole family), which would put it inside a fold stratum (MBR₀).

## 39. Template from established proofs: the Guth–Katz pipeline on the secant arrangement `[D]`/`[C]`

The wall of §38(d) is a worst-case bound for one line at one fixed prime, with no averaging. Established proofs that get
worst-case bounds without averaging share one pipeline (Stepanov → Dvir → Guth–Katz):
(1) an auxiliary polynomial vanishing to high order on the configuration; (2) rich objects lie in its zero set;
(3) a structure theorem for what can lie in that zero set (Cayley–Salmon–Monge: a degree-`d` surface with more than
`d(11d−24)` lines is ruled); (4) a combinatorial count inside the structure (reguli → Elekes–Sharir).

Transplanted (steps 1–2 exist in `notes/POLYNOMIAL_METHOD_SECANT_BASE_LOCUS_20261118.md` §1; multiplicity form here):
1. **Multiplicity base-locus lemma `[P]`.** If `F ∈ I_U^{(m)}` has degree `d < p` and `F|_ℓ ≢ 0`, then
   `m·|Bad(ℓ)| ≤ d`. So lines outside `Bs(I^{(m)}_d)` have at most `d/m` bad challenges, giving `α̂(I_U)` as the bound off the
   base locus. At `μ_8` (§261): `α̂ ≤ 48/7 ≈ 6.86` against the true maximum `6`. The method is nearly tight there, and the
   drop below `d_0 = 7` is exactly what step 1 needs. At the prize `d < p` costs nothing (`p ≈ 2^255`).
2. **Rich ⇒ base locus.** A line with more than `d/m` bad challenges lies in `V(F)` for every such `F`.
3. **Base-locus structure theorem (the missing step) `[C]`.** *Every `F_p`-line in `Bs(I_U^{(m)})_d` at the Waldschmidt
   degree is a fold line: its syndromes are constant on the fibres of some `x ↦ x^M`, with a bounded defect filter `K_R`.*
   This is the analogue of Cayley–Salmon. It is a statement about one variety in characteristic `p > d`, with no
   averaging and no adversary, and it is §38's rigidity/Helly step restated in polynomial language.
4. **Count in the structure `[P]`** (§260): polyphase reduction and the census law.

This pipeline handles the 1/r-per-condition problem by turning it into a degree count; no point counting is involved.
The real question is whether `α̂(I_U) ≈ C(N,e)^{1/a}`, the size predicted in the 11-18 note §2 (first safe `a ≈ 8265`
without multiplicities). §261's drop says multiplicities help on the smooth domain. Two complementary established
templates:
- **EKR / Hilton–Milner stability** for the combinatorial side of step 3: a large co-bad family is close to a star
  (here: a fold stratum), and the second-largest non-star family is much smaller.
- **Guruswami–Rudra / subspace designs** for step 4's shape: list in a low-dimensional structure, then pruning.

GM-MDS / higher-order MDS genericity (Brakensiek–Gopi–Makam) is **not** a template: it needs generic domains (ledger).

## 40. Step 1 of the pipeline: the auxiliary forms, a proved off-base-locus bound, and where rate ½ falls short `[P]`/`[D]`

Notation: `H: F^N → F^D`, `w ↦ y = (Σ_x x^j w_x)_{j=1..D}`, `ker H = RS[k]`, `U = ∪_E P(Π_E)`,
`L_{d,m} = (I_U^{(m)})_d`, `B = 2^{126.857}`, and `d < p` throughout.

**(a) Pullback characterization `[P]`.** `H^{-1}(Π_E) = (coordinate plane on E) + ker H`. `F∘H` is constant along `ker H`,
so its order along the coordinate plane equals its order along `Π_E`. Hence
`I_U^{(m)} = F[y_1, …, y_D] ∩ I_Δ^{(m)}`, where `I_Δ^{(m)} = ∩_{|E|=e} (w_x : x ∉ E)^m` is the (monomial) symbolic power of the
Stanley–Reisner ideal of the `(e−1)`-skeleton on `μ_N`. Explicitly: **`F ∈ I_U^{(m)}` iff every monomial `w^β` of `F∘H`
has the sum of its `N − e` smallest exponents `≥ m`**. Membership in `F[y]` is `∂_c(F∘H) = 0` for all `c ∈ RS[k]`. So the
symbolic powers of the secant arrangement are the code-invariant part of a monomial ideal. The smooth domain enters only
through which invariant forms are balanced.

**(b) Off-base-locus theorem `[P]`.** In coordinates adapted to `Π_E` (`e` tangent, `a` normal), order `m` along
`Π_E` imposes `c_m = Σ_{i<m} C(a+i−1, i) C(e+d−i−1, d−i)` conditions. If `C(N, e)·c_m < C(D+d−1, d)`, then `L_{d,m} ≠ 0`. If
`ℓ ⊄ Bs(L_{d,m})`, some `F` restricts to a nonzero binary form of degree `d` vanishing to order `m` at each bad point, so
**`|Bad(ℓ)| ≤ d/m`**. With `d = δm`, `m → ∞`: `c_m/C(D+d−1,d) → P(Beta(a, e) < 1/δ) ≤ C(D−1, a) δ^{−a}` (the `a`-th order
statistic of `D − 1` uniforms). Taking `δ = B`: **every line outside the base locus is safe once**
`log₂C(N, e) + log₂C(D−1, a) < a·log₂B` (`notes/o026_scripts/foldkernel_20261123/adc.py`):

| rate | `a_dc` | `a*` | `a_dc / a*` |
|---|---|---|---|
| ½ | 8771 | 8193 | 1.071 |
| ¼ | 7265 | 8193 | 0.887 |
| ⅛ | 4952 | 8193 | 0.604 |
| 1/16 | 3123 | 4097 | 0.762 |

(Without the normal-direction factor `C(D−1,a)`: 8265 / 6790 / 4594 / 2876, which is the 11-18 note's row 1.)

**(c) Reading `[D]`.** At rates ¼, ⅛, 1/16, step 1 is already strong enough below the answer point. The attack lines at
`a ∈ [a_dc, a*)` (fold lines with `> B` bad challenges) **must** lie in `Bs(L_{d,m})`, and at those rates the prize is
exactly equivalent to:

> **Base-locus structure (BLS) `[C]`.** For some admissible `(d, m)` with `d/m ≤ B`, every non-CA `F_r`-line in
> `Bs(L_{d,m})` at `a ≥ a*` has at most `B` bad challenges.

At rate ½ the dimension count falls short. At `a = a*` the union bound exceeds the space by
`log₂C(N,e) + log₂C(D−1,a) − a log₂B = 69 918` bits. So `U^{(m)}` would have to impose `2^{69918}` times fewer independent
conditions than `C(N,e)` independent planes would. Overlaps between planes (pairs: prime-free, §38b; triples and higher:
the MDS(ℓ) defects of §§33–34; §261's drop) are the only source of such dependence. **The smooth domain therefore has to act
twice, in opposite directions.** Its defects make conditions dependent, which creates more forms and helps step 1. Its
fold lines enter the base locus, and step 3 must control them. Both are the same higher-order MDS structure.

**(d) Rich-line absorption `[P]`.** Let `ℓ` have `b` bad challenges and `F ∈ L_{d,m}`. Each order-`i` directional derivative
of `F` lies in `I_U^{(m−i)}` and has degree `d − i`. Restricted to `ℓ` it vanishes to order `m − i` at `b` points, so it is zero
on `ℓ` whenever `b(m−i) > d − i`. Hence
**`mult_ℓ F ≥ ⌈(bm − d)/(b − 1)⌉`**, and in particular `≥ m/2` once `b ≥ 2d/m`.
So `L_{d,m} ⊂ I^{(m/2)}_{U ∪ R}`, where `R` is the set of lines with at least `2d/m` bad challenges. Rich lines are
half-multiplicity members of the arrangement, and the base locus contains the iterated closure of `U` under "meets the
current set in more than `δ'` points, counted with the current multiplicities". BLS is a statement about this closure.
It is the Sylvester–Gallai/Cayley–Salmon-type step, and it no longer mentions polynomials.

**(e) The tool that bounds the closure `[D]`.** In Guth–Katz, the rich lines are bounded because they would impose more
conditions than the degree allows. Here that needs a lower bound on the conditions a family of lines imposes at order
`m/2`. For generic lines that bound is Hartshorne–Hirschowitz (generic lines impose independent conditions). Rich lines
are not generic, so the needed input is a Hartshorne–Hirschowitz-type bound for lines that meet `U` in many points.
Rate ½ additionally needs an upper bound on the conditions `U^{(m)}` imposes (c). The two are dual Hilbert-function
estimates for the same arrangement.

## 41. Which frameworks can work: the pairwise barrier `[D]`

By §38(b), every pairwise quantity (`dim Π_E ∩ Π_{E'}`, the second moment over lines, pair correlations of
supports) is fixed by `|E ∩ E'|` and the MDS property. It is the same for every MDS code of the same parameters, every
evaluation set and every prime. A framework that uses only pairwise data therefore sees only the minimum distance:
Johnson/second moment, Delsarte LP, `L²`-Fourier, spectral graph bounds, and EKR-type pairwise intersection bounds.
Distance-only list bounds stop at the Johnson radius `1 − √ρ`, and Johnson is tight for general codes of a given
distance. The prize radius is `≈ 1 − ρ − 2^{−7}`, far beyond Johnson at every rate (½: `0.29` vs `≈ 0.49`). **So no
pairwise framework can prove the prize, and none can see the smooth domain.** A proof must use order `≥ 3` data, which
means the algebra of `μ_N`: interpolation/polynomial method (§§39–40), folding/subspace structure (Guruswami–Rudra,
Guruswami–Wang), or the higher-order MDS rank conditions. Order-3 SDP hierarchies (Schrijver) see triples but only
numerically and per instance. Known state of the art: plain RS beyond Johnson is proved only for random evaluation points
(genericity) or after folding. The prize asks for plain RS on an explicit smooth domain close to capacity, which is beyond
both.

## 42. What would prove Goldbach and GRH, and what transfers: the prize is a Brun–Titchmarsh problem, not a Goldbach problem `[P]`/`[D]`/`[C]`

Badness as a subspace count: `E` is bad at `z` iff `λ_E ∈ K_z = ker H(s_0 + z s_1)` (Hankel `a × (e+1)`, codim `a` in
`F^{e+1}`). Fourier: `#{E : λ_E ∈ K} = q^{−a} Σ_{t ∈ K^⊥} S(t)`, `S(t) = Σ_E ψ(⟨t, λ_E⟩)`, `S(0) = C(N, e)`.

**(a) Why the circle method cannot do it (the binary barrier) `[P]`/`[D]`.** Binary Goldbach is open because the minor-arc
`L²` norm (Parseval) is as large as the main term. Ternary Goldbach closes because `∫|S|³ ≤ sup|S| · ∫|S|²` gives one extra
saving. Here: Parseval over all `t ∈ F^{e+1}` gives `Σ_t |S(t)|² = q^{e+1} C(N, e)` (locators are distinct), so the rms
size of `S` is `√C(N,e) = 2^{524190}`. Bounding the count by `B` through pointwise frequency bounds needs `|S(t)| ≤ B = 2^{127}`.
That is far below square-root size. The expected count per challenge is `C(N,e) q^{−a} = 2^{−1.04·10^6} ≪ 1`, so the
problem is an upper bound for a rare event, the regime where the circle method says nothing (it proves existence when the
main term dominates). This is §21's `√q` wall, stated sharply.

**(b) Vinogradov's Type II structure exists `[P]`, but it saves too little `[D]`.** Locators are multiplicative,
`Λ_{E_1 ⊔ E_2} = Λ_{E_1} Λ_{E_2}`, so `⟨t, λ_E⟩ = λ_{E_1}^T Hank(t) λ_{E_2}`: a Hankel bilinear form. This is the analogue of
the bilinear decomposition from Vaughan's identity. Cauchy–Schwarz over `E_1` and completion give
`|S_II(t)|² ≤ |X| · q^{e_1+1} · #{(E_2, E_2') : λ_{E_2} − λ_{E_2'} ∈ ker Hank(t)}`. That is a collision count of
locator differences, which is again a count of the same kind, one level down. If those collisions are equidistributed, the
saving is `√C(N, e_1)` with `e_1 + 1 < log C(N,e)/log q ≈ 4111`, so at most `2^{19389}` per frequency against the needed
`2^{5·10^5}`. Type II recursion does not cross the barrier.

**(c) What is provable in analytic number theory is upper bounds with a constant loss `[D]`.** Asymptotics for binary
problems (Goldbach, twin primes) are open. **Upper bounds of the right order are theorems.** Selberg's `Λ²` sieve gives
Brun–Titchmarsh, `π(x+y) − π(x) ≤ (2 + o(1)) y / log y`, and the factor `2` is exactly the parity barrier. The prize is a
safety statement, i.e. an **upper bound**. Its tolerance is a multiplicative constant: at rate ½ the true margin is
`2^{1.77} ≈ 3.41` (§261b), at the others `2^{23}`–`2^{55}`. So **the prize needs Brun–Titchmarsh quality, not Goldbach
quality**:

> **(BT) `[C]`.** `max_{ℓ non-CA} |Bad(ℓ)| ≤ c_ρ · (fold census)` with `c_{1/2} < 3.41`.

A parity-limited constant `2` would fit at rate ½ with about 0.77 bits to spare.

**(d) The auxiliary-function methods are one family `[D]`.** Selberg's sieve majorizes an indicator by a square of a
short linear combination. Bombieri–Stepanov proves RH for curves over `F_q` (the GRH that **is** a theorem, at a fixed
`q`, worst-case, no averaging) with an auxiliary polynomial vanishing to high order at the rational points, and the
constant `2g√q` comes from optimizing degree against multiplicity. §40's forms are exactly this: degree `d`, order `m`,
bound `d/m` off the base locus. The number-field GRH proofs go through positivity (Weil explicit formula, Guinand–Weil).
That positivity is archimedean and averaged over primes, so it does not transfer to a fixed prime (§1, §21). **The
transferable proof of "GRH" is Bombieri–Stepanov, and its analogue is §§39–40.**

**(e) The resulting target.** Combine (c) and (d): an auxiliary-form inequality whose loss is a constant factor, applied
**on** the fold lines rather than off the base locus. Bombieri–Stepanov handles all rational points at once because
the Frobenius graph is a curve. The analogue is to take the forms from the quotient arrangement `U' ⊂ P^{D/M−1}` (where
fold lines are generic) and pull them back through the polyphase map. Then fold lines are counted by §40(b) **on the
quotient**, and a constant-loss count there gives (BT) with `c` equal to the quotient's `d/m` divided by the quotient
census. Next derivation: the off-base-locus bound for the quotient arrangement at the binding scale `M = 8192`
(`N' = 128`, `D' = 64`, `e' = 62`, census `C(128, 62)`), where the quotient count is small enough to compute exactly.

## 43. Linear sections of the vertex set: the section matroid, a tight recursion, and Ritt rigidity `[P]`/`[D]`/`[C]`

Correction to §42(c): by `notes/CLOSING_PROOF_ASSEMBLY_20261018.md` §3 the clique layer is counted for every line (`[P]`,
`C(128,63) = 2^{124.15}`). The open part (RB) allows `2^{126.62}` non-clique parameters, against a known extremal of
`2^{124.1}` (twisted layer of the π-pencil). So the constant (BT) must reach on the non-clique layer is `≈ 5.7`; the whole
answer point has `2^{1.77} ≈ 3.41`.

Setting (§2 items 1–4 of this note): `V = V_{N,e} ⊂ P^e` is the set of split locators. It is the set of vertices of the
arrangement of the `N` hyperplanes `H_α = {Λ : Λ(α) = 0}`, `α ∈ μ_N`. Bad challenges come from `V ∩ W_ℓ`.

**(a) Section matroid `[P]`.** For a linear subspace `S ⊂ P^e` of dimension `s`, let `M_S` be the matroid on `μ_N` of the
evaluation functionals `ev_α|_S` (rank `≤ s + 1`). A member `Λ ∈ S` vanishes exactly on a hyperplane (rank-`s` flat) of
`M_S`. Every member has at most `e` roots, so every hyperplane has at most `e` elements, and
**`V ∩ S` = the hyperplanes of `M_S` with exactly `e` elements.** Base points of `S` are the loops of `M_S`. The forcing
closure "`Λ ∈ S`, `Λ(x) = 0` ⇒ `Λ(y) = 0`" is the matroid closure.

**(b) Section recursion `[P]` (any field).** Double-count pairs (vertex, root): `e·|V ∩ S| = Σ_x |V ∩ S ∩ H_x|`, and
`S ∩ H_x` is an `(s−1)`-section of the arrangement with `t_x ≥ 1` more base points. Hence
`|V ∩ S| ≤ max over base-point sequences ∏_{i<s} (N − T_i)/(e − T_i)`, with `T_i` the cumulative base degree.
Without forced base points (`T_i = i`) this is `C(N, s)/C(e, s)`, a Steiner-system bound. Tightness:
- flats `Λ_T · P^{e−t}` (`s = e − t`): `C(N − t, e − t)`, **equal**;
- fold sections `Fix(μ_M) = span{x^{jM}}` (`s = e/M`, each cut forces a full coset, `T_i = iM`):
  `∏ (N/M − i)/(e/M − i) = C(N/M, e/M)`, **equal**.

So the recursion is exact on both kinds of known rich section. **Richness of a section is the size of its forcing
closures**: one root forcing `M` roots is precisely the fold.

**(c) Pencil lemma `[P]` (any field).** For a line `S = ⟨f, g⟩` with `gcd = h`, `deg h = t`, the vertices of `S` are
`h·(fibres of φ = f/g)`. Distinct fibres are disjoint subsets of `μ_N ∖ Z(h)` of size `e − t`, so
**`|V ∩ S| ≤ (N − t)/(e − t)`, with equality iff `μ_N ∖ Z(h)` is a union of full fibres of a rational map of degree
`e − t`.**

**(d) The equality cases are a Ritt-theory question `[D]`/`[C]`.** In characteristic 0, the rational maps `φ` with
`φ^{−1}(Z) = μ_N` for a finite set `Z` include `x^M`, Möbius conjugates by the stabilizer of `μ_N`, and the dihedral
invariants `x^M + ζ x^{−M}`. Degree 2 gives exactly the involutions of `D_N` (rotation by `−1`, reflections
`x ↦ ζ/x`), which matches the order-3 defect classification ("common involution", §33) and the transport conjecture
(rich bad sets are Möbius images of domain points, §32). `[C]` **Ritt rigidity:** every such `φ` factors through a
finite subgroup of `PGL_2` stabilizing `μ_N` (cyclic or dihedral), composed with `x^M`. This is the classification of
rational maps with a prescribed full preimage. The relevant tools are Ritt's decomposition theory and its modern
versions on shared preimages; over `F_r`, additional maps are the accidental part. The bound in (c) itself is
field-independent; the prime only decides which pencils attain it.

**(e) The same recursion on challenges `[P]`, and its loss `[D]`.** For `x ∈ μ_N`, the supports through `x` give the
shortened problem `(N−1, D−1, e−1, a)` on the line `ℓ_x` (`s'_j = s_{j+1} − x s_j`). Every bad challenge has a support with
`e` points, so `Σ_x |Bad(ℓ_x)| ≥ e·|Bad(ℓ)|`, and
**`|Bad(ℓ)| ≤ (N/e) · max_x |Bad(ℓ_x)|`**, iterated: `|Bad(ℓ)| ≤ [C(N, j)/C(e, j)] · max |Bad(ℓ_{x_1…x_j})|`.
On a fold line, shortening at `x` forces the whole coset, so the factors are `(N/M − i)/(e/M − i)` and the recursion is
exact (it reproduces the census, as in (b)). On a generic line nothing is forced, and each step loses
`N/e ≈ 2` at rate ½. **So the recursion is tight exactly when forcing closures are large. Proving (BT) means showing that
lines without large forcing closures lose at most a constant factor overall.** That is a stability statement: lines
whose recursion is nearly tight are nearly fold lines. It is the Hilton–Milner-type step of §39, now with an explicit
potential function.

**Next.** Define the forcing profile of a line, `(t_1, t_2, …)` = the base points created by successive shortenings
along a bad support. Derive the exact identity `|Bad(ℓ)| = Σ_{supports} 1/(fibre)`, weighted along the recursion tree,
then bound the contribution of low-forcing branches.

## 44. Graphs, posets, Delaunay, uncrossing, metric geometries, entropy: what each contributes `[P]`/`[D]`/`[C]`

**(a) Bipartite incidence and strong antichains `[P]`: the pairwise lemma, and why it is Johnson.** The support–challenge
incidence graph of a line is a disjoint union of stars (one challenge per support). Take supports `E, E'` with
distinct challenges `z ≠ z'`. If `|E ∪ E'| ≤ D`, then `ℓ = ⟨s(z), s(z')⟩ ⊂ Π_E + Π_{E'} = Π_{E∪E'}` (MDS), so the line is
`F`-local (`F = E ∪ E'`, words supported on `F`, syndromes injective). Each coordinate of `u_F + z v_F` vanishes for at most
one `z`, so `|Bad| ≤ ⌊f/(f−e)⌋ ≤ e + 1` (the local window lemma; `f > e` since otherwise CA). Hence, **on any line
with more than `e + 1` bad challenges (`e + 1 ≈ 2^{19} ≪ B`), supports of distinct challenges satisfy
`|E ∩ E'| ≤ e − a − 1`**: one support per challenge is a constant-weight code
of distance `2(a+1)`. Its Johnson/packing bound is `C(N, e−a)/C(e, a)`, the same as the recursion of §43(e) and trivial
at the prize (`≈ 2^{10^6}`). This is §41's pairwise barrier again. Antichain, Sperner/LYM, König and intersecting-family
methods see only this layer.

**(b) Delaunay `[D]`: μ_N is the maximally degenerate configuration, and the Delaunay lemma is the local-to-global
template.**
- Delaunay is unique iff no 4 points are cocircular. `μ_N` lies on one circle, so every triangulation of the `N`-gon is
  Delaunay (Catalan many) and the Delaunay subdivision is the single `N`-gon cell. A random domain has a unique
  triangulation. This is the same dichotomy as smooth versus random domain for MDS(ℓ) defects. The InCircle test is a
  determinant on 4 points that vanishes identically on `μ_N`; the order-3 defect test (§33, concurrent diagonals) is a
  determinant on 6 points that vanishes on special triples.
- The transferable theorem is the **Delaunay lemma**: a triangulation that is locally Delaunay on every edge (a 4-point
  condition) is globally Delaunay. The proof lifts to the paraboloid and uses local convexity ⇒ global convexity, and
  Lawson's flips converge to it by a monotone potential. This is exactly the shape of the missing step: *a family whose
  triples are all fold-defective is globally fold-structured* (§38 next, §43 stability). The tool there is convexity,
  which exists only at the archimedean place. So the Delaunay route can prove the characteristic-0 structure (MBR₀, μ_N
  on the unit circle of `C`). It cannot by itself handle `𝔭`.
- The combinatorial version of flips is **shifting/compression** (EKR, Kruskal–Katona): moves that never decrease the
  objective and terminate at a canonical, here fold, family. `[C]` A compression on lines that does not decrease `|Bad|`
  and ends at a fold line would prove (BT) with constant `1`. No candidate compression is known; the natural averaging
  over `μ_M` does not obviously preserve badness.

**(c) Dijoins, uncrossing, laminar families `[C]`.** Lucchesi–Younger (min dijoin = max disjoint dicuts) and
Edmonds–Giles are proved by **uncrossing**: tight sets closed under `∩, ∪` can be replaced by a laminar family. The fold
has exactly this shape. The cosets `x·μ_{2^j}` form a laminar family (the dyadic tree), and the rich flats of §43's
section matroids on fold sections are unions of its blocks. `[C]` **Laminarity conjecture:** the forcing closures of rich
sections of `V_{N,e}` are closed under uncrossing. Matroid rank is submodular, which is the input uncrossing needs, so
they then form a laminar family. Every laminar family of `μ_N` invariant under rotation by a subgroup is a coset tree.
That would be the rigidity step in polyhedral-combinatorics form, and it does not depend on the field. Woodall's
conjecture (the dual min-max) is open, so this is a template, not a black box.

**(d) Euclidean / Hilbert / Riemannian / Crofton `[D]`.** These are archimedean. Crofton's formula (average intersections
of a random line with a variety = degree) is the average-case statement; over `F_r` its analogue is Lang–Weil, which
§38(d) showed is the only source of the `1/r` per condition. Hilbert-metric contraction (Birkhoff, Perron–Frobenius) and
Fubini–Study geometry need positivity, and positivity at `𝔭` is lost (`r ≡ 1 mod 4`, §R2). All of them can serve MBR₀;
none sees the fixed prime.

**(e) Self-duality `[D]`.** Rate ½ is the isodual point (`RS^⊥` is a twist of `RS`, the corpus's isoduality notes). It is
also the rate with the thinnest margin (`1.77` bits) and the only rate where the dimension count of §40 fails. Projective
duality sends secant planes `Π_E` to flats `Λ_E·P^{a−1}` of the dual hyperplane arrangement (Gale duality, the dual
matroid of the earlier sections). At rate ½ the primal and dual pictures have the same dimensions, so neither side has
spare room. A coincidence of numbers, recorded `[D]`.

**(f) Information theory: Shearer's lemma `[C]`.** Entropy inequalities over coverings (Shearer) are **not** pairwise. They
use all orders through projections, and they are tight on product families, which is the shape of the fold census
(`C(N/M, e/M)` = entropy of coset choices). Candidate: with `Z` uniform on `Bad(ℓ)` and `E(Z)` a chosen support,
`log|Bad| = H(Z) ≤ Σ_c` (projections of `E` to the polyphase components), with equality on fold lines. This would be an
order-unrestricted inequality that is tight at the census. Shearer and projection inequalities are the information-theory
tools that cross the pairwise barrier.

**Summary of the map.** Pairwise frameworks (antichains, König, Johnson, LP, `L²`) stop at Johnson. Archimedean
geometries (Euclidean, Delaunay, Hilbert, Riemannian) can prove the characteristic-0 structure. The tools with a
field-free chance at the rigidity step are uncrossing/laminarity (c), compression (b), Shearer (f) and Ritt rigidity
(§43d), together with the polynomial method (§§39–40) for the counting.

## 45. Direct test of the unlocking assumption at its smallest instance: pencil rigidity, structured and prime parts `[T]`/`[D]`/`[C]`

Banked as round note §262, harness `experiments/o026zzzf_pencil_rigidity.py` (8 s). Scratch:
`notes/o026_scripts/foldkernel_20261123/pencil/` (`pencils.py`, `glass.py`, `involutions.py`, `glass16.log`, `involutions.log`).

**Assumption tested.** (i) Structured part: sections of `V_{N,e}` with many vertices come only from cyclic/dihedral
structure. (ii) Prime part: accidents at a split prime are rare. The smallest instance is pencils (§43c), tested
exhaustively.

**Findings `[T]`.**
- *Structured.* At the characteristic-0 references (two primes near `2^{30}`, identical profiles), the extremal pencils
  are the dihedral involutions. For `N = 16`, `e = 2`: 9 pencils with `V = 8` (`x ↦ −x` and 8 fixed-point-free reflections)
  and 8 with `V = 7`. The next level is Frégier-concurrent chord triples (`V = 3`: 544), i.e. §33's order-3 defects. For
  `N = 32, 64, 128`, the largest non-dihedral involution meets `μ_N` in 6 points: no four diagonals of the regular
  `2^k`-gon are concurrent away from the centre (Poonen–Rubinstein). The pencil lemma bound is attained (`e = 4`: `V = 4`
  at `t = 0`, `V = 7` at `t = 2`). The involutions stabilizing `μ_N` are exactly the dihedral ones at every tested prime.
- *Prime part, by fibre size `L`.* For `L = 2`, accidents occur only at `p = 97, 193`. At all 12 split primes from 257 to
  65537 there are none, while glass predicts about `10^4` incidences (56–112 orbit events). Accidents are far rarer than
  `1/p` per condition. For `L = 3`, accidents occur at exactly 353 and 449 (one orbit each), against about 3.6 predicted
  orbit events: consistent with glass. Involutions at small primes (`p = 7681`): the accidental maximum is 6/10/18 for
  `N = 32/64/128`, below `N^{2/3}` (10.1/16/25.4) and far below the structured `N`.

**Reading `[D]`.** Accidents at `p` are governed by `p` dividing the norm of the defining cyclotomic integer.
Low-height conditions (`L = 2`: short sums of roots of unity) have few bad primes. Higher-height conditions (`L = 3`)
look glass-like. Neither regime produces accidental structure near the structured maximum. The mechanism that handles
both parts at once is the **fibre-incidence curve** `C_φ = {φ(x) = φ(y)} ⊂ P^1 × P^1`:
- its torsion-coset components (`y = ζx`, `xy = ζ`) are exactly the rotations/reflections fixing `φ` (structured part,
  `N` points each);
- every other component has at most `c(deg)·N^{2/3}` points on `μ_N × μ_N`, by Stepanov's method (Garcia–Voloch,
  Heath-Brown–Konyagin, Corvaja–Zannier JEMS 2013, Konyagin–Shparlinski–Vyugin), at **any fixed prime** with
  `N < p^{3/4}` (prize: `2^{20} < 2^{191}`).
This is a characteristic-`p` Manin–Mumford dichotomy made effective by Stepanov for small subgroups: torsion cosets give
structure, everything else is bounded polynomially. For pencils of bounded degree it gives
`V − 2 ≤ [N(|Γ_φ| − 1) + c_L N^{2/3}]/(L(L−1))`, `Γ_φ` = the symmetry group of `φ` in the torus-coset sense. Equality
(`V − 2 ≈ N/L`) forces `|Γ_φ| = L`, i.e. `φ` is a quotient map by a cyclic or dihedral group (Lüroth): **Ritt rigidity
(§43d) up to an `N^{2/3}` error**, with the constant of the cited bound (hypotheses not re-verified here).

**Limit `[D]`.** The Stepanov/Corvaja–Zannier constants grow at least like `deg²`. The prize's rich sections have degree
`e ≈ N/2` and dimension `s ≈ 62`. For an `s`-section `S` the analogue is the forcing correspondence
`Z_S = {(x, y) : ev_x ∥ ev_y on S}` (§43a; parallel classes of `M_S`). Its torsion-coset components are exactly the fold
symmetries of `S` (`S ⊂ x^c · span{x^{jM}}`), the structured part again. **The unlocking assumption is a degree-uniform
version** `[C]`: the non-coset part of `Z_S` has `o(N)` points per `x` uniformly in the degree. Then the section
recursion of §43(b) is tight only through fold/dihedral forcing, and the shortening recursion (§43e) has a stability
theorem.

## 46. Measure theory: the census as an outer measure, and the dyadic covering lemma `[P]`/`[D]`/`[C]`

**(a) Carathéodory `[D]`.** The fold strata (supports `π_M^{−1}(I) ∖ R` at every dyadic scale `M`, with the defect filter)
form a semiring-like generating family with premeasure "census of the stratum on a line". The induced outer measure is
`μ*(Bad(ℓ)) = inf { Σ census(S_i) : Bad(ℓ) ⊂ ∪ z(S_i) }`. The census law is the value of this outer measure on the
generators. (BT) says the counting measure of `Bad(ℓ)` is at most a constant times its fold outer measure. Carathéodory
measurability (`μ*(T) = μ*(T ∩ A) + μ*(T ∖ A)`) fails exactly for bad sets that cut strata in non-fold ways, which are the
accidental and twisted parts.

**(b) Dyadic covering lemma `[P]`.** The cosets `x·μ_{2^j}` are nested or disjoint (laminar), like dyadic cubes. Hence
any family of fold strata indexed by cosets has a disjoint maximal subfamily with the same union (Calderón–Zygmund
selection), and covering costs **no constant**: the coset-indexed part of `μ*` is additive. For balls in `R^n`, Vitali
loses `5^n` and Besicovitch a dimensional constant. Here the **reflections** `x ↦ ζ/x` (the dihedral, non-laminar
part) are the only generators that cross the coset tree.
`[C]` **Reading:** the constant in (BT) is the Besicovitch-type overlap constant of the reflection strata against the
coset tree. That matches where the corpus places the open part: the twisted layer of the π-pencil (`1.94·C_1`, a
reflection twist), with allowance `≈ 5.7`. A Besicovitch-type lemma for dihedral strata on `μ_N` with constant `< 5.7`
would turn (BT)'s structural content into a covering statement.

**(c) Geometric measure theory `[D]`.** The finite-field analogue of GMT is the polynomial method (Dvir's Kakeya), which
is §§39–40. The coarea/slicing formula `Σ_z |fibre(z)| = #incidences` is the moment identity of §37 at `k = 1`.
Rectifiability (structure of sets with large density) is the analogue of rigidity: rich sets are "rectifiable", i.e. lie
on fold strata. Lebesgue covering dimension (order of covers) becomes the overlap order of strata, which is 1 on the
laminar part.

**(d) Wiener process information rate `[D]`.** Rate-distortion (`R(D)` of Brownian motion) is a covering-number
statement. The coding-theory dual is list decoding: `log|Bad|` is the entropy budget of the bad set (`126.86` bits), and
the census is a product entropy (Shearer, §44f). No direct transfer from the Wiener rate beyond this dictionary.

## 47. Ruling compression: the fold kernels as an exact, lossless recursion on bad challenges `[P]`/`[D]`/`[C]`

**(a) Two fold kernels, one decomposition `[P]`.**
- *Rotation fold* `π(x) = x²`: `w_e(y) = (w(x) + w(−x))/2`, `w_o(y) = (w(x) − w(−x))/(2x)`, `y = x²`. Then
  `RS_k(μ_N) ≅ RS_{k/2}(μ_{N/2})²` (`k` even), and an error supported on `E` has both components supported on `π(E)`.
- *Reflection fold* `t = x + ζ/x`: the centred code `x^{−(k−1)/2}·RS_k` (a coordinate scaling, so the same Hamming
  geometry and the same MCA) is invariant under `x ↦ ζ/x`. It splits into symmetric `g(t)` (degree `≤ (k−1)/2`) and
  antisymmetric `(x − ζ/x)h(t)` parts on the Dickson domain `T_ζ = {x + ζ/x}`. Further folds are Chebyshev doublings
  `t ↦ t² − 2ζ` (the Circle-STARK tower). Errors again project to supports `π(E)`.
Both kernels are "a code that is a direct sum of two half-length codes on the quotient, with errors projecting to the
image support". Everything below uses only that, so it holds verbatim for both.

**(b) Single and double fibres.** For a support `E` at level `N`, `n_2` = fibres `{x, σx}` inside `E`, `n_1` = fibres
meeting `E` once. `e = n_1 + 2n_2`, `e' := |π(E)| = n_1 + n_2 = (e + n_1)/2`, and the folded excess
`a' = D/2 − e' = (a − n_1)/2`. **Each single fibre costs half a unit of folded excess.**

**(c) Ruling compression lemma `[P]`.** Let `ℓ = {u + zv}` be non-CA, `z` bad with support `E(z)`, `F(z) = π(E(z))`, and
let `m_z = span{syn w_e(z), syn w_o(z)}` (level-`N/2` syndromes). Then `m_z ⊂ Π'_{F(z)}`. If two bad `z ≠ z'` have the
same `F`, then `syn u_e, syn v_e, syn u_o, syn v_o ∈ Π'_F`, so `u, v` have errors on `T = π^{−1}(F)` with
`|T| = e + n_1 ≤ D`. All supports `E(z) ⊂ T`, and by uniqueness of `T`-supported representations each bad `z` needs `n_1`
zeros of `ε_u + zε_v` on `T`. Hence such a "full" `F` carries at most `⌊(e+n_1)/n_1⌋` challenges, and `n_1 = 0` would be
CA. So **`z ↦ F(z)` is injective on `Bad_{n_1}(ℓ)` except on full `F`, each of which carries at most `(e+n_1)/n_1`.**
In particular, the `M·66` removed-point choices of the binding family share one challenge (closing assembly F6): this is
injectivity, not a coincidence.

**(d) Rank dichotomy at one level `[P]`.** Either
- **rank 1** (carrier or twisted carrier): `syn w_o(z) = c·syn w_e(z)` for all `z`, with `c` constant (a pencil identity
  forces `c` constant). Then `e_o − c e_e ∈ RS_{k/2}` has support `≤ e' ≤ D/2 <` distance, so `e_o = c e_e` on every fibre.
  A single error at `x` has `e_o/e_e = ±1/x`, so **all singles lie in the one fibre `y = c^{−2}`: `n_1 ≤ 1`**
  (`n_1 = 0` if `c ∈ {0, ∞}`); or
- **rank 2** for all but at most 2 challenges (the `2×2` minors are quadratic in `z`). Then each bad `z` needs **two**
  syndrome vectors in `Π'_{F(z)}`: the level-`N/2` problem for the 2-interleaved line `(ℓ_e, ℓ_o)`, at excess
  `(a − n_1)/2`.

**(e) The recursion and its fixed point `[P]`/`[D]`.** Iterating (c)–(d) along rotation folds gives a profile
`(n_1^{(1)}, n_1^{(2)}, …)` with `a_{j+1} = (a_j − n_1^{(j)})/2`, `e_{j+1} = (e_j + n_1^{(j)})/2`. On rank-1 levels
`n_1 ≤ 1`, and singles cost nothing beyond the excess they consume. At `a* = 8193` the profile `(1, 0, 0, …)` gives
`8193 → 4096 → … → 1` after 13 folds: level `N/8192 = 128`, `D' = 64`, `e' = 63`, excess 1, so zero conditions per support
and the count is `C(128, 63) = 2^{124.15}`. **This is the proved clique layer (closing assembly 3.2), produced by the
recursion with no `q` and no union-bound loss.** Any profile with `n_1 ≥ 2` at some level must be rank 2 there (d), which
costs a second full syndrome condition at that level.

**(f) What this technique proves and what is left.**
- Proved: the census structure (rotation strata, the defect point, challenge sharing) is forced level by level: rank-1
  levels admit at most one single, located at `c^{−2}`, and supports compress injectively.
- Left `[C]`: **interleaved richness**. At a rank-2 level, bound the number of `F` with
  `span{syn w_e(z), syn w_o(z)} ⊂ Π'_F` for a 2-interleaved line. That is the same problem with two simultaneous
  conditions per support, and correlated-agreement results for interleaved RS suggest it is no richer than one
  condition at the same excess. If interleaved richness `≤` rank-1 richness at excess `(a − n_1)/2 + (a − n_1)/2`, the
  recursion closes. The reflection kernel gives a second family of paths. Its crossing with the rotation tree is the
  non-laminar overlap of §46, which is where the (BT) constant (the twisted layer, `1.94·C_1`) should come from.

**(g) Test and correction `[T]`/`[X]`** (`notes/o026_scripts/foldkernel_20261123/ruling/dichotomy.py`; singles counted on
the true error support, since supersets of a small support also pass the rank-one test).
- Twisted carriers, `N = 16`, `(k, e, p) = (8, 5, 17), (8, 6, 17), (6, 7, 97), (8, 5, 97)`: every bad support with
  `n_1 ≤ a` has `n_1 ∈ {0, 1}`, with the single in the fibre `y = c^{−2}`, in 1 168 bad pairs with zero exceptions.
  Generic lines show `n_1 = 2, 3, …` freely.
- `[X]` (c)–(d) as written assumed `n_1 ≤ a`. They hold **exactly for foldable supports**, `n_1 ≤ a`
  (equivalently `e' ≤ D/2`, so `e' <` the distance `D/2 + 1` of the folded code, and `|T| = e + n_1 ≤ D`). Every exception
  in the test has `n_1 > a`: supports made mostly of single fibres, whose folded radius `e' > D/2` is beyond the folded
  code's distance. There `a' = (a − n_1)/2 < 0`, and the fold carries no information.
- **So the technique splits the bad set cleanly**: foldable supports (`n_1 ≤ a`), handled by ruling compression and the
  rank dichotomy, which reproduce the census; and **spread supports** (`n_1 > a` at the first fold: at most one error in
  all but `(e − n_1)/2 < (e − a)/2` fibres), on which the fold is blind. The spread part is where a second tool must act.
  Spread errors are the regime where `x ↦ −x` gives no help, and §40's off-base-locus count or the glass count would
  apply if spread supports cannot be rich. `[C]` *Spread supports contribute at most `poly(N)` bad challenges on any
  line*: the natural statement to test next, at the horizon, by counting bad pairs with `n_1 > a` on the richest lines.

## 48. Geometric analysis (Monge–Ampère, Calabi–Yau): what transfers is the proof architecture `[D]`/`[C]`

**(a) Yau's architecture.** The continuity method proves existence at `t = 1` by connecting it to a known solution at
`t = 0`. *Openness* (the linearized operator is invertible, so solutions persist under perturbation) plus *closedness*
(a priori `C^0, C^2, C^{2,α}` estimates uniform in `t`) gives existence. The hard step is the `C^0` estimate.
Transfer to §47, where the fold recursion is a discrete continuity method in the scale `N → N/2 → … → N/M`:
- *start*: the bottom level `N/M = 128`, excess 1, where the count is the exact binomial `C(128, 63)`;
- *openness* `[P]`: the rank dichotomy (§47d) and ruling compression (§47c) carry foldable bad sets injectively from one
  level to the next, with no loss;
- *closedness* `[C]`: **the a priori estimate is the uniform bound on spread supports** (`n_1 > a`, §47g), at every level
  and uniform in `N`. This is the analogue of Yau's `C^0` estimate, and it is the step that is open.

**(b) Stability ↔ canonical objects (Hitchin–Kobayashi, Donaldson–Uhlenbeck–Yau, Kempf–Ness).** The algebraic side here
is the Kronecker splitting of the kernel bundle `K_ℓ` of the Hankel pencil (§R1). The analogy fails in its naive form.
§18 tested it: unbalanced (Harder–Narasimhan-unstable) lines are **capped** (never above 8 at the horizon), so rich lines
are **balanced** (semistable). Richness is not instability. It lives on the semistable locus, where it is decided by the
discrete structure (fold forcing), not the slope filtration. A Kempf–Ness/Hilbert–Mumford criterion would need a reductive
group preserving `U`. Only the finite group `μ_N ⋊ (Z/N)^*` (with the dihedral reflections) does, and for finite groups
the criterion reduces to fixed points (fold lines are `μ_M`-fixed in `G(2, D)`), which is the census already.

**(c) Monge–Ampère / optimal transport.** Discrete Monge–Ampère measures are mixed volumes (Bernstein–Kushnirenko), and
Bernstein's bound on isolated roots holds for every coefficient choice, so it is a worst-case tool. The square
subsystem of the bad condition (`e+1` power-sum equations, `e` equations `x_i^N = 1`, unknowns `c_i, x_i, z`) has mixed
volume `≳ N^e·e!`, which is the trivial count. The `a − 1` surplus equations, where all the content is, are invisible to
mixed volume. Kantorovich duality is LP duality: pairwise, and so behind the barrier of §41 unless multi-marginal
(`k`-tuples), which is the moment hierarchy of §§37–38.

**(d) Maximum principle.** `|BadSupp(ℓ)|` is the Radon transform of `1_U` over lines. Mean-value and spectral arguments
on the Grassmann graph control it only in `L²` (Parseval): pairwise again.

**Net.** No analytic estimate transfers to a fixed prime. The **architecture** transfers and sharpens the target: §47's
recursion is the continuity method with openness proved, and the missing a priori estimate is one explicit statement
about spread supports.

## 49. Eliminate the adversary: the prize as torsion points on a universal variety (Manin–Mumford / Tate–Voloch) `[P]`/`[D]`/`[C]`

**The guiding idea.** Every difficulty so far comes from one source: the line is adversarial and lives over `F_r`, where
no positivity, averaging or lifting is available (§§1, 21, 38). The classical remedy for "∃ an object" is to eliminate
it. The domain points are then left as the only variables, and they are **torsion points**. Their arithmetic is what
Manin–Mumford theory is about.

**(a) Elimination `[P]`.** For supports `𝓕 = (E_1, …, E_B)`, let `Z_B ⊂ G_m^{eB}` be the set of configurations of points
`(x_{i,j})` for which the planes `Π_{E_i} = span{h_x : x ∈ E_i}` have a common transversal line. It is the image of the
incidence correspondence under a proper map (`G(2, D)` is projective), so it is closed, and it is **defined over `Z`**:
the `h_x` are monomial vectors, independent of the line, the code and the prime. Then
`max_ℓ |Bad(ℓ)| ≥ B` (with distinct challenges and no CA, open conditions)
`⟹ ∃ 𝓕 ⊂ C(μ_N, e)^B` with `config(𝓕) ∈ Z_B(F_r)` and an `F_r`-rational transversal.
The adversary is gone. What remains is **`μ_N`-points (torsion points) of one universal integral variety, reduced mod 𝔭**,
plus a rationality condition (the transversal locus `S_𝓕` is an `F_r`-scheme; Frobenius can only remove points).

**(b) Characteristic 0 is Manin–Mumford for tori `[P]`/`[C]`.** Laurent's theorem: the torsion points of a subvariety of
`G_m^n` lie in finitely many torsion cosets contained in it. A torsion coset is a system of multiplicative relations
`∏ x^{m} = ζ`, and on `μ_N` the relations that matter are `x' = ζx` (rotation), `x'x = ζ` (reflection) and
`x^M = x'^M` (fold). **So in characteristic 0, every rich family lies on a torsion coset of `Z_B`, i.e. it is
multiplicatively structured.** This is the conceptual proof route for MBR₀: the census counts `μ_N`-points on the maximal
torsion cosets of `Z_B`. `[C]`: those maximal cosets are the fold/dihedral families of §§23, 43, 47. Laurent's finiteness
is ineffective in `n = eB`; MBR₀ needs the coset list, not just finiteness.

**(c) The prime part is 𝔭-adic proximity of torsion points `[D]`.** `μ_N(F_r)` lifts uniquely (Teichmüller) to
`μ_N ⊂ Z_r`. An accidental configuration is a torsion point `P ∉ Z_B(C)` whose defining integers `Φ(P) ∈ Z[ζ_N]` lie
in `𝔭`, i.e. `P` is `𝔭`-adically within `r^{−1}` of `Z_B`. This is the setting of the **Tate–Voloch conjecture**
(torsion points off `X` stay `p`-adically bounded away from `X`), proved by Tate–Voloch for **tori** with fixed linear
forms (*Linear forms in p-adic roots of unity*, 1996) and by Scanlon for ordinary abelian varieties. At a fixed prime and
growing `N`, the right quantitative invariant is the **sparsity of the ideal 𝔭**:
`s(𝔭) = min{#terms of α ∈ 𝔭 ⊂ Z[ζ_N] : α ≠ 0, small coefficients}`.
A relation with fewer than `s(𝔭)` terms vanishes mod `𝔭` only if it vanishes in characteristic 0. Gaussian heuristic
(`C(φ(N), s)·(2A+1)^s ≈ r`): **`s(𝔭) ≈ 14–15` at the prize** (`φ(N) = 2^{19}`, `r = 2^{254.86}`, `A ≤ 4`); about 3 at
`p = 257, 7681` for `φ(N) = 8, 32`; all 8 terms at `p = 65537`, `φ(N) = 8`.

**(d) This explains the pencil census `[D]`.** Fibre-size-2 coincidences (one Möbius involution meeting `μ_N` in three
pairs) are short relations; above the tiny primes they never vanish accidentally, far below glass (§45). Fibre-size-3
coincidences are longer relations and look glass-like. The (★′) certificate run (closing assembly 2.4) was exactly a
proof that a specific lattice of relations (rank 84) has no short vectors in `𝔭`. **The prime part is the geometry of
numbers of `𝔭` restricted to the relations the structure produces.**

**(e) The proof this points to (Pila–Zannier shape) `[C]`.**
1. *Structure* (char 0, (b)): rich families lie on torsion cosets of `Z_B`. Count `μ_N`-points on them; this gives the census.
2. *Arithmetic* ((c)): a rich family off the torsion cosets needs its defining relation `Φ(P)` in `𝔭`. Reduce `Φ` along
   the forcing/section structure of §43 to its **shortest form**, the relation in the fewest roots of unity. Relations
   shorter than `s(𝔭) ≈ 14` cannot be accidental. Longer ones are rare by Galois averaging (§38c), because their
   conjugates `σ_t(P)` give accidents at every `𝔭_t` with the same count.
3. *Counting*: the number of configurations whose shortest relation has length `≥ s(𝔭)`, weighted by the Galois bound.
The single quantitative question is then: **how short are the relations that a non-coset rich family forces?**
Pairs force none (MDS, §38b). Concurrent triples force a few-term relation. The Helly/forcing step (§43) should show
that large non-coset families force many independent short relations, and these are excluded below `s(𝔭)`. This is the
precise sense in which "structured part" and "prime part" are one problem: both are about the multiplicative relations
among roots of unity that a configuration forces. In characteristic 0 these are classified (Lam–Leung / Conway–Jones
vanishing sums, Laurent). At `𝔭`, the only new relations are long (`≥ s(𝔭)` terms).

## 50. The "normal" proof: shape, the dihedral-index conjecture, and the one estimate `[P]`/`[T]`/`[C]`

**What a normal proof must look like `[D]`.** The constraints established in §§38–49 are:
(i) it must use order `≥ 3` data, since pairwise frameworks stop at Johnson (§41);
(ii) it must be sharp to within a factor `2^{1.77}` at rate ½, so it has to produce the census, not bound it loosely;
(iii) it must use the fold, since every extremal family is a fold family;
(iv) the prime may enter only through "`q` is huge", since accidents are long relations (§49).
The proof template in coding theory that meets (i)–(iv) is the **fold induction of FRI soundness, made exact**. Each fold
step is an identity on foldable supports (ruling compression, §47, proved), the base case is a binomial, and one estimate
controls what the fold cannot see.

**The extremal constant is the dihedral index `[T]`.** At rate ½, `a* = 8193`:
`C(128, 63) = 2.0317·C_1 = 2^{124.149}` (the clique layer, proved for every line), and
`2·C(128, 63) = 2^{125.149}`. The π-pencil (the known extremal line) has `3.97·C_1 = 2^{125.115}`, which is
**`0.977 × 2·C(128,63)`**. Its structure (free base layer `≈ 2.03 C_1` plus a twisted layer `≈ 1.94 C_1` from one
reflection) is one rotation-coset layer plus one reflection-twisted copy. The factor 2 is `[D_N : μ_N]`.

> **Dihedral-index conjecture (DI) `[C]`.** For every non-CA line over `F_r` at the answer point,
> `|Bad(ℓ)| ≤ [D_N : μ_N] · C(N/M*, D/M* − 1)·(1 + o(1)) = 2·C(128, 63)`.
> Margin against `ε* q = 2^{126.857}`: **1.71 bits**.

**Why DI is the natural theorem `[D]`.** Under ruling compression (§47c), a foldable bad challenge injects into one
support of the bottom quotient (`μ_128`, `e' = 63`, excess 1, so cost 0). The fold kernels come in exactly two kinds
(§47a): rotation folds (cosets of `μ_M`) and reflection folds (Dickson `x + ζ/x`). A challenge reaches the bottom along a
rotation path or along a path with a reflection twist. Each kind injects into `C(128, 63)` quotient supports, so the
union has at most two copies: a Burnside count over `D_N/μ_N`. The π-pencil saturates both up to `2.3%` (overlaps and
fixed points of the reflection).

**The proof skeleton.**
1. `[P]` Ruling compression and the rank dichotomy on foldable supports (§47c–d), for both kernels.
2. `[P]` Base case: at excess 1 every quotient support is bad at most once: `≤ C(128, 63)` per kernel type.
3. `[C]` *Twist injectivity*: the rotation path and the reflection path cannot both be used more than once per quotient
   support (two copies, not more). This is a statement about two kernels at one level, where §46's laminar/non-laminar
   picture predicts exactly one crossing.
4. `[C]` *The a priori estimate*: spread supports (`n_1 > a` at the first fold, for every fold kernel) contribute
   `o(C(128, 63))` on any line. By §49 this is where the prime enters, through relations of length `≥ s(𝔭) ≈ 14`.
Steps 1–2 are proved. Steps 3–4 are open, each a single statement, and both are testable at the horizon. Step 3 is finite
geometry on `μ_N`. Step 4 is the analytic heart.

## 51. The projective census: the extremal count is `C(N/M + 1, D/M − 1)`, the extended RS code on the fold quotient `[T]`/`[D]`/`[C]`

**(a) Pascal's rule identifies the π-pencil `[T]`.** The closing assembly's extremal line (π-pencil) has census
`C_0(1 + λ_2 + …) = 3.97·C_1` with free base layer `C_0 = 2.03·C_1` and twisted layer `1.94·C_1` (`C_1 = C(127, 62)`).
Exactly:
`C(128, 63) = 2.0317·C_1` (clique layer: 63 full cosets of `μ_8192` with the hole inside),
`C(128, 62) = 1.9394·C_1` (twisted layer: 62 full cosets plus one coset minus a point, the hole outside; the `66·M`
choices of the hole share one challenge),
and **`C(128, 63) + C(128, 62) = C(129, 63) = 3.9711·C_1 = 2^{125.116}`**: the π-pencil's census to the printed
precision, and `126.857 − 125.116 = 1.741` bits is the corpus's "≈ 1.74-bit margin". (This supersedes §50's
dihedral-index form `2·C(128,63) = 2^{125.149}`, which is `0.03` bits too large; `[X]` on DI as the exact constant.)

**(b) Reading: the bottom code is the extended RS code on the projective quotient line `[D]`.** The fold
`x ↦ x^M` on `P^1` is totally ramified at `0` and `∞`. Its quotient is not just `μ_{N/M}` but `μ_{N/M} ∪ {ramified point}`:
129 points at the prize. A support at the bottom (excess 1, cost 0) is a `(D/M − 1)`-subset of these 129 points.
- Subsets avoiding `∞`: `C(128, 63)`, the clique layer.
- Subsets containing `∞`: `C(128, 62)`, the twisted layer. The hole (one missing point in a coset outside the 62) is the
  ramified point: all `66·M` positions of the hole give the same challenge, which is exactly what one extra coordinate
  does.
So the extremal count is **the number of excess-1 supports of the extended RS code `RS[μ_{N/M} ∪ {∞}]`**. This matches
the GRH dictionary of §21: the extra term is the ramified place (the "trivial zero"). It also matches Lemma B, whose
exceptional points are domain points and the curve points `0, ∞`.

**(c) Parametric form at every rate `[T]`/`[C]`.** With `M = a* − 1`:

| rate | `a*` | `N/M` | `D/M` | clique `C(N/M, D/M−1)` | twisted `C(N/M, D/M−2)` | projective `C(N/M+1, D/M−1)` | margin |
|---|---|---|---|---|---|---|---|
| ½ | 8193 | 128 | 64 | `2^{124.15}` | `2^{124.08}` | `2^{125.12}` | 1.74 bits |
| ¼ | 8193 | 128 | 96 | `2^{101.76}` | `2^{103.24}` | `2^{103.69}` | 23.17 |
| ⅛ | 8193 | 128 | 112 | `2^{69.06}` | `2^{71.68}` | `2^{71.90}` | 54.96 |
| 1/16 | 4097 | 256 | 240 | `2^{86.88}` | `2^{90.61}` | `2^{90.71}` | 36.14 |

(§260's census-law margins `2.78 / 23.61 / 55.17 / 36.25` used the twisted layer only. The projective census is their
sum, which is why rate ½ loses a full bit: there the two layers are almost equal.)

> **Projective census conjecture (PC) `[C]`.** For `a = M + 1`, `M` a power of 2, and every non-CA line over a field
> with `N | q − 1` and `q > C(N/M + 1, D/M − 1)·poly(N)`:
> `|Bad(ℓ)| ≤ C(N/M + 1, D/M − 1)·(1 + o(1))`,
> with equality approached by the π-pencil. Then `a*` is the least `M + 1` whose projective census is `≤ ε* q`.

**(d) The mechanism this points to.** Ruling compression (§47) sends foldable challenges injectively to bottom supports.
The bottom is the extended code at excess 1, where the count is a pure binomial. The ramified point absorbs the single
defect, so "one hole anywhere" counts once. The parametric mechanism is therefore:
**fold tower (unramified fibres: rotation cosets) + one ramified point (the hole) = the extended RS code on `P^1/μ_M`.**
Remaining to prove: (i) at the defect level the hole's `66·M` choices map to one coordinate (`∞`) of the bottom code,
an identity in the defect filter `K_R` (§23), checkable symbolically; (ii) spread supports contribute `o(·)` (§47g).

## 52. The hole identity and the single-hole criterion; §51(b)'s mechanism retracted `[P]`/`[T]`/`[X]`

**(a) Hole identity `[P]`/`[T]`.** Let `E = π^{−1}(I) ∖ {x_0}` (`π(x) = x^M`, `|I| = D/M − 1`, `y_1 = x_0^M ∈ I`,
`I' = I ∖ {y_1}`), so `|E| = e` at `a = M + 1`. On fibres `y ≠ y_1`,
`Λ_E(x) = Λ'_I(y)(y − y_1)/(x − x_0) = Λ'_{I'}(y)·K_{x_0}(x)` with `K_{x_0}(x) = Σ_t x^{M−1−t} x_0^t`. Since `K_{x_0}`
vanishes on the coset of `x_0` except at `x_0`, summing gives
**`c_r(w) = Σ_{t=0}^{M−1} x_0^t · Φ_{I'}(W_{r+M−1−t}(w))`, `r = 1, …, M + 1`**,
with `W_c(y) = Σ_{x^M=y} w(x) x^c` and `Φ_{I'}(f) = Σ_{y∉I'} Λ'_{I'}(y) f(y)`. The coset `y_1` enters only through
`x_0^M`. Checked exactly at `(N, M) = (32, 4), (64, 8), (64, 4)`, `p = 2013265921`
(`notes/o026_scripts/foldkernel_20261123/ruling/hole.py`).

**(b) Single-hole criterion `[P]`.** Put `φ_s = Φ_{I'}(W_s)`, `S_r = x_0^{−(r+M−1)} c_r = Σ_{s=r}^{r+M−1} x_0^{−s} φ_s`.
Using `W_{s+M} = y W_s` and `Λ'_I = Λ'_{I'}·(y − y_1)`:
`S_{r+1} − S_r = x_0^{−r} y_1^{−1} Φ_I(W_r)`.
Hence, with `w = u + zv`,
**`E` is bad at `z` ⟺ (i) `Φ_I(W_j(w)) = 0` for `j = 1..M`, and (ii) `Σ_{s=1}^{M} x_0^{−s} Φ_{I'}(W_s(w)) = 0`.**
Condition (i) is the excess-1 quotient condition for the full union `π^{−1}(I)` and depends only on `I`. Condition (ii)
is one scalar equation in the hole.

**(c) Consequences `[P]`.**
- If `I` is non-degenerate (the `M`-vectors `Φ_I(W(u)), Φ_I(W(v))` are not both zero), (i) has at most one root
  `z_I`. **Every single-hole support with hole in `I` has challenge `z_I` or none.** So single-hole supports over
  non-degenerate `I` contribute at most `C(N/M, D/M − 1) = C(128, 63)` distinct challenges, which is the clique layer,
  and the "twisted" event (the `2M`-vector `Φ_{I'}(W_s(w))` vanishes, so every hole outside `I'` works) only makes
  66 different `I ⊃ I'` share one challenge.
- New challenges beyond `C(128, 63)` on single-hole supports need **degenerate** `I` (`Φ_I(W_j(u)) = Φ_I(W_j(v)) = 0`
  for all `j`: the union `π^{−1}(I)` is a common quotient support of the whole line, "pierced"). There (i) holds for all
  `z`, and (ii) gives one challenge per hole, `z(x_0) = −S^u_1(x_0)/S^v_1(x_0)`: up to `|I|·M` per degenerate `I`.

**(d) `[X]` on §51(b).** The supports "62 full cosets plus one coset minus a point" are the same sets as "63 cosets
with the hole inside" (both are `π^{−1}(I) ∖ {x_0}`). The ramified-point reading of the twisted layer as a hole outside
`I'` is therefore wrong: by (c), single-hole supports over non-degenerate `I` never exceed `C(128, 63)`. **The Pascal
identity `π-pencil = C(128,63) + C(128,62) = C(129,63)` stands as a numerical fact `[T]`, and (PC) stands as a numerical
conjecture.** But the extra `C(128, 62)` must come from degenerate (pierced) `I` or from support shapes that are not single
holes. That matches the closing assembly's description of the twisted layer: "a pair part pierced at layer 1 with rank
two, plus a reflection twist" (reflection, so not a rotation coset structure).

**(e) What (b) gives for the proof.** The single-hole family is now fully parametrized:
`|Bad_{single hole}(ℓ)| ≤ #{non-degenerate I with a root z_I} + Σ_{I degenerate} #{distinct z(x_0)}`. The first term is
`≤ C(N/M, D/M − 1)`, proved. The second term is controlled by the number of degenerate `I`: each is a 63-coset union that
is a common support of both quotient components, i.e. a correlated-agreement event at the quotient. Correlated
agreement at the quotient line is rare unless the quotient line is itself structured. Next: count degenerate `I`. The
conditions `Φ_I(W_j(u)) = Φ_I(W_j(v)) = 0` (`j = 1..M`) are **linear in the coefficients of `Λ'_I`**. So the degenerate `I`
are exactly the split locators of `μ_{N/M}` lying in one linear subspace `L_ℓ ⊂ P^{D/M − 1}`: a linear section of the
quotient vertex set. §43's section recursion and pencil rigidity then bound them: many split locators in one linear
section require large forcing closures (cosets or, per §45, dihedral pairs). The reflection twist is the expected way
to have many.

## 53. The general mechanism in one sentence: hyperplanes of the uniform matroid on the projective fold quotient `[P]`/`[C]`

**(a) Excess 1 is pure matroid counting `[P]`.** On a quotient line at excess 1 (`|F| = D' − 1`, `Π_F` a hyperplane of
`F^{D'}`), every independent `F` meets the line in exactly one point unless the line lies in `Π_F`. Let `f_0(P)` be the
minimal support size of a point `P ∈ ℓ ∩ U`. Then `#supports = Σ_{P} C(N' − f_0(P), D' − 1 − f_0(P))`, so **the number of
distinct challenges is at most the number of `(D'−1)`-element hyperplanes of the column matroid**, with equality iff
every bad point has full minimal support. For the RS (uniform) matroid `U_{D', N'}` this is `C(N', D' − 1)`, the clique
layer.

**(b) Single-element extensions `[P]`.** If the column matroid is a single-element extension `U_{D',N'} + p`, its
`(D'−1)`-element independent hyperplanes are those avoiding `p` (`≤ C(N', D'−1)`) and those containing `p`
(`≤ C(N', D'−2)`). The total is `≤ C(N'+1, D'−1)`, **with equality iff the extension is free**: the uniform matroid
`U_{D', N'+1}`, i.e. the extended RS code on `μ_{N'} ∪ {∞}`. At the prize this is `C(129, 63)`, the π-pencil (§51(a)).
Pascal's rule is the deletion–contraction of the extra element.

**(c) The mechanism `[C]`.** For `a = M + Σ_j b_j 2^j` (`M` the leading power of 2), ruling compression (§47) carries
the foldable bad challenges injectively to the bottom scale `M`, where the quotient is at excess 1. Each binary digit
`b_j = 1` is one defect (a single fibre at level `j`: §47(d), §52). **Conjecture: each defect contributes at most one
element to the quotient column matroid.** The degenerate (pierced) unions of §52(c) are where the element appears. So the
line's effective bottom matroid is an extension of `U_{D/M, N/M}` by at most `f = popcount(a − M)` elements, and
`|Bad_{foldable}(ℓ)| ≤ #{(D/M − 1)-hyperplanes of an f-element extension} ≤ C(N/M + f, D/M − 1)`, with equality for
free extensions. At the prize, `a* = 8193 = 2^{13} + 1`, `f = 1`: `C(129, 63)`.

**(d) What is proved and what is not.** Proved: (a), (b), ruling compression and the rank dichotomy on foldable
supports (§47), and the single-hole criterion (§52). Not proved: (1) *one defect ⇒ at most one new matroid element* (§52(c)
reduces it to the degenerate unions, which are split locators in one linear section `L_ℓ`); (2) the a priori estimate on
spread supports (§47g). (1) is a finite-geometry statement about one level of the fold, where the extra element should be
identified with the reflection twist. (2) is where the prime enters (§49).

## 54. Dyadic absorption: absorb the cosets, and what remains is unique decoding `[P]`/`[D]`/`[C]`

**(a) Absorption lemma `[P]` (any field).** For `K ⊂ E` with `|K| ≤ D`, the Hankel action of the locator,
`s ↦ Λ_K ⋆ s = (Σ_i λ_i s_{r+i})_{r = 1..D−|K|}`, has kernel exactly `Π_K` and sends `h_x ↦ Λ_K(x)·(x, …, x^{D−|K|})`. So
`s(z) ∈ Π_E ⟺ Λ_K ⋆ s(z) ∈ span{Λ_K(x)·ν_{D−|K|}(x) : x ∈ E ∖ K}`. **The residual is a GRS syndrome problem on
`μ_N ∖ K` with column multipliers `Λ_K(x)`, `D − |K|` checks, `|E ∖ K|` errors, and the same excess `a`.** (§52 is the
case `K = π^{−1}(I')`, `M` rows per residue class.)

**(b) Calderón–Zygmund decomposition of a support `[P]`.** Dyadic cosets `x·μ_{2^j}` are laminar, so every `E` has a
unique decomposition into maximal dyadic cosets contained in it. Its singletons are exactly the single fibres of the
first fold (`x ∈ E`, `−x ∉ E`): `n_1` of them. Let `K(E)` be the union of the non-singleton blocks, `|K(E)| = e − n_1`.

**(c) Foldable ⟺ the residual is within unique decoding `[P]`.** After absorbing `K(E)`, the residual has `D'' = n_1 + a`
checks and `n_1` errors. It is within the unique-decoding radius iff `n_1 ≤ (D'' − 1)/2`, i.e. **`n_1 ≤ a − 1`**.
This is §47's foldable/spread boundary (`n_1 ≤ a`) up to the boundary case, now with a meaning: **foldable supports are
those whose dyadic residual is uniquely decodable; spread supports are those whose residual is not.** At `a = M + 1`
the near-coset supports (62 full cosets of `μ_M` plus `M − 1` further points) sit exactly at the unique-decoding radius:
`e'' = M − 1 = D''/2 − 1`, `D'' = 2M`.

**(d) Consequences `[P]`/`[D]`.**
- A non-CA line stays non-CA after absorption: a common residual support `X*` for all `z` would make `K ∪ X*` a common
  support of `ℓ`. So each residual line `ℓ_K` is non-CA at the unique-decoding radius, where proximity gaps are theorems
  (BCIKS unique-decoding gap; repository §§244–246 for the exact challenge counts on one line). Each fixed `K` therefore
  contributes at most `b_K ≤ poly(N)` challenges, proved.
- `|Bad_{foldable}(ℓ)| ≤ Σ_{K} b_K(ℓ)`, summed over dyadic-block unions `K`. The sum is over a family of size up to
  `C(N/2, e/2 − ·)`, so the theorem is in the **count of `K` with `b_K ≥ 1`**. For a generic `K` that needs `a − 1`
  residual conditions (glass). It is free only when the residual conditions collapse: polyphase rank 1 (carriers, §47d),
  which forces the blocks of `K` to be cosets of one large `μ_M`, so `#K ≤ C(N/M, ·)`. That is the census.

**(e) The mechanism, stated smoothly `[C]`.** *MCA on the smooth domain beyond Johnson is unique-decoding MCA after
dyadic absorption.* The fold supplies a canonical, laminar (Calderón–Zygmund) decomposition of every support. The
absorbed part is counted combinatorially, and it is a free choice only for large cosets of a single subgroup (census
`C(N/M + f, D/M − 1)`, §53). The residual is controlled by the proved unique-decoding proximity gap. What remains:
(1) *collapse ⇒ coset* (residual conditions are free only for single-scale coset blocks: a rank statement about the
polyphase pencil restricted to block unions, which the rank dichotomy proves at one level); (2) spread supports, whose
residual exceeds unique decoding. By (c) these need `n_1 ≥ a` single fibres, i.e. supports that are far from every
coset union. They are the true glass, and §49's arithmetic is where they must be bounded.

## 55. Rigidity matroids, Laman counts and gain graphs: the structured part as symmetric rigidity `[D]`/`[C]`

**(a) The dictionary.** Each support `E` imposes a Schubert condition (codimension `a − 1`) on lines `ℓ ∈ G(2, D)`, just as
each bar of a framework imposes one condition on the configuration. Put the **Schubert matroid** on supports: a family
`𝓕` is independent iff its conditions are independent at the common lines, i.e. `codim S_𝓕 = (a − 1)|𝓕|`. Excess
(`§37`) is exactly rank deficiency in this matroid. A rich line is a large circuit-dense family with a common rational
point, the analogue of an over-braced framework.

**(b) A Laman-type count `[D]`/`[C]`.** Special position arises first from containment. If all `E ∈ 𝓖` lie in `U` with
`u = |U| ≤ D`, lines inside `Π_U` form `G(2, u)` (dimension `2(u − 2)`), and each `E ∈ 𝓖` costs only `u − e − 1` there.
So `dim S_𝓕 ≥ max_U [2(u − 2) − Σ_{E ⊂ U}(u − e − 1) − (conditions from E ⊄ U)]`, the analogue of Laman's
`|E(G')| ≤ 2|V(G')| − 3` on every subgraph. `[C]` **Schubert–Laman:** for a generic evaluation set this max is exact
(no excess beyond containment). Lines inside a small `Π_U` are the local lines, with at most `u/(u − e)` bad challenges
(local window lemma). So on a generic domain a non-local line has no excess at all: **generic-domain safety in
characteristic 0 is a Laman theorem.**

**(c) The smooth domain is a symmetric framework, and the census is the gain-graph correction `[D]`.** `μ_N` is a single
orbit of the cyclic group, which is exactly the generic `C_N`-symmetric configuration with one vertex orbit. In symmetric
rigidity (Fowler–Guest, Schulze; Ross; Malestein–Theran; Kaszanitzky–Schulze–Tanigawa for phase-symmetric frameworks),
the rigidity matrix block-diagonalizes over the irreducible characters of the symmetry group, and each block is an
**orbit rigidity matrix** on the quotient gain graph with its own Laman-type count. For `μ_M ⊂ μ_N` the character
blocks are exactly **the polyphase components** (residues `c mod M`). The quotient gain graph lives on `μ_{N/M}`, and
balanced/unbalanced subfamilies are coset-aligned versus non-aligned supports. Symmetry-forced dependencies (over-counts
in one character block) are precisely the **collapse** of §§47, 54: the carrier/twisted-carrier lines are those whose
conditions live in one block. The census is the dimension count of the dominant block on the quotient
(`C(N/M + f, D/M − 1)`).

**(d) Matroid union / partitioning `[D]`.** Laman graphs are characterized through matroid union (doubling an edge gives
two spanning trees, Nash-Williams/Tutte; Lovász–Yemini), with a min-max rank formula
`r(M_1 ∨ … ∨ M_k)(S) = min_{A ⊆ S}(|S ∖ A| + Σ r_i(A))`. The block decomposition (c) writes the Schubert matroid on
coset-aligned families as a union over character blocks. Its min-max formula would compute the maximal excess exactly
as `min` over block-aligned subfamilies: **the census law as a matroid-union rank formula**. `[C]` This is the clean form
of "collapse ⇒ coset": by matroid union, deficiency is attained on a single block-aligned subfamily, i.e. a family of
cosets of one subgroup.

**(e) What it buys.** Characteristic 0, generic domain: a Laman-type theorem (excess only from containment). Smooth
domain: symmetric (gain-graph) Laman counts, with the census as the single-block correction; that is MBR₀ in rigidity
language. The prime enters as non-generic position of the one orbit. That is the accidental part of §49, now as
"special positions of a symmetric framework", and in rigidity theory these are exactly the zero set of the pure
condition (the bracket polynomial of White–Whiteley), an integral polynomial, which is §36's `Φ`.

**§51 PC at a horizon `[T]`** (`notes/o026_scripts/foldkernel_20261123/pc/pc_search.py`). `N = 16`, `D = 8`, `a = 3`
(`M = 2`), `p = 2013265921`. 7 080 structured lines: monomial pencils times a point factor `(1 + c x^m)` for
`m ∈ {1, 2, 4}`, `c ∈ {0} ∪ μ_8`, all exponent pairs, plus 600 random 1–3-term sparse pencils. Maximum distinct bad
challenges: **19** (`u = x^8(1+x)`, `v = x^{10}(1+x)`), against PC's `C(9, 3) = 84` and the clique layer `C(8, 3) = 56`.
No violation, but these families do not realize the census either: reaching the clique layer at a horizon needs the
corpus's specific construction (the free-row / π-pencil branch), so this run does **not** test tightness. Next run:
build the horizon analogue of the π-pencil from `notes/FOLD_CLOCK_FRAMING_20261018.md` §10.2 and FRAMEWORK §356, then
measure whether its census equals `C(N/M + 1, D/M − 1)`.

## 56. The extra element is the adversary's fixed defect, and a word's syndrome has room to tune only one `[P]`/`[D]`/`[C]`

**(a) The twisted layer as read from the corpus (framework §351.1, O026 §123(b)).** Supports `T = P ⊎ D`: `P` a
`μ_M`-periodic set (62 full cosets, base set `Y ⊂ μ_{128}`) and `D` **one fixed defect** of `d = M − 1` points, the same
for every `T`. The word `C` is tuned so that `G = C·Λ_D` (cyclic product) vanishes at every window-relevant position
`m ∈ R = [t − Mr, t + a − 1]` with `m ≢ r_0 (mod M)`. Then the window of `C·Λ_T = G·W(x^M)` is a single tooth, whose
value is an arbitrary linear functional of the base locator `W`. So every `Y` gives one challenge
`γ_Y = −ℓ_1(W)/ℓ_2(W)`, and all `C(128, 62)` are distinct for all but a `2^{−4}` fraction of the pencils (framework §351).

**(b) Matroid reading `[D]`.** Absorb `D` first (§54a): it is one block common to every support of the layer. In the
quotient this is **one extra element `p`**, and the layer is the set of hyperplanes `{p} ∪ Y`, `|Y| = D/M − 2`:
`C(128, 62)`. The clique layer (63 cosets with a moving hole, §52) is the set of hyperplanes avoiding `p`: `C(128, 63)`.
The π-pencil realizes both: `C(129, 63)` (§51). So §51(b)'s intuition (the defect is the extra point) was right. What §52
corrected is that the extra point is a **fixed** defect chosen with the line, not a moving hole.

**(c) Why only one extra element: the tuning budget `[P]` (count) / `[C]` (rank).** A word enters the window only
through its `D` syndromes, `D = 64M` degrees of freedom at rate ½. Tuning one defect imposes
`|R| − #(positions ≡ r_0 in R) = (Mr + a) − ⌈(Mr + a)/M⌉ = (63M + 1) − 64 = 63M − 63` linear conditions on `G|_R`.
`G|_R` ranges over all of `F^R`, since `|R| ≤ N − d` and a `d`-sparse exponential sum cannot vanish on `N − |R| ≥ d`
consecutive points (Vandermonde). The slack is `64M − (63M − 63) = M + 63 = d + 64`: the corpus's "slack ≈ d + (t+a−d)/M".
A second defect `D_2` imposes another `63M − 63` conditions on the same word. **Unless its system has rank `≤ M + 63` on the
slack space of the first, it cannot be tuned: for `M > 2` a generic second defect is infeasible.** So a word can carry
one tuned defect, the quotient matroid gains one element, and the census is `C(N/M + 1, D/M − 1)` instead of
`C(N/M, D/M − 1) + f·C(N/M, D/M − 2)`.

**(d) Why this matters numerically.** With `f` simultaneously tuned defects the count would be
`C(128,63) + f·C(128,62) = (2.03 + 1.94 f)·C_1` against the budget `13.28·C_1`. **Safety at `8193` within this family is
exactly `f ≤ 5`.** The tuning budget gives `f ≤ 1` generically. Rank-deficient pairs `(D_1, D_2)` are the only way to
more, and they are a finite linear-algebra question: the rank of the stacked tuning system `[T_{D_1}; T_{D_2}]` restricted
to window-relevant coordinates. `[C]` Rank deficiency forces `D_2` to be a rotation/reflection image of `D_1` compatible
with the residue `r_0`, i.e. the dihedral structure once more. That is testable exactly at a horizon (`N = 32`, `M = 4`):
enumerate defect pairs, compute the stacked rank, and find the maximum number of simultaneously tunable defects.

**(e) The mechanism, now complete in outline.** Fold tower (absorb cosets, §54), with residual unique decoding; the bottom
is the uniform matroid on the quotient; the adversary's word can buy **one** extra element (a tuned defect) because a
syndrome of length `D` has slack `≈ M` after one tuning, and a second costs `≈ 63M`. The census is
`C(N/M + 1, D/M − 1)`. The counting is parametric. The open points are now finite rank statements (the second-defect
rank, collapse ⇒ coset) plus the spread estimate.

## 57. One word tunes one defect: an exact proof, and the only escape (twisted shifts) `[P]`/`[C]`

Setting of §56(a): a word `C`, defects `D_i ⊂ μ_N` (`|D_i| = M − 1`, locators `Λ_i = Σ_{ρ<M} λ^{(i)}_ρ x^ρ`, monic),
window `R` (length `Mr + a`), `G_i = C·Λ_i` (cyclic). `C` is **tuned** to `D_i` at residue `r_i` if `G_i|_R` is
supported on positions `≡ r_i (mod M)`: `G_i|_R = comb(h^{(i)})`, tooth `h^{(i)}_j` at position `r_i + Mj`.

**(a) Same residue ⇒ same defect `[P]`.** `Λ_2 G_1 = C Λ_1 Λ_2 = Λ_1 G_2` exactly. On the inner window
`R° = {m : m − [0, M−1] ⊂ R}` (length `|R| − M + 1 = 62M + 2` at the prize) both sides use only `G_i|_R`. Since each
`Λ_i` has degree `M − 1`, the position `m = r_0 + Mj + ρ` (`0 ≤ ρ < M`) meets exactly one tooth:
`(Λ_2 * comb h^{(1)})_m = λ^{(2)}_ρ h^{(1)}_j` and `(Λ_1 * comb h^{(2)})_m = λ^{(1)}_ρ h^{(2)}_j`. So for every block `j`
inside `R°` (about 62 of them) and every `ρ`: `λ^{(2)}_ρ h^{(1)}_j = λ^{(1)}_ρ h^{(2)}_j`. At `ρ = M − 1` (both monic)
`h^{(1)}_j = h^{(2)}_j`. If some inner tooth is nonzero, then `λ^{(2)} = λ^{(1)}` and **`D_2 = D_1`**. If all inner teeth
vanish, the window functional `ℓ(W)` sees at most the two boundary coefficients of the base locator
(`w_r = 1`, `w_0 = ±ζ^{ΣP}`), and the layer has at most `N` distinct challenges (degenerate). ∎
So with a common silencing residue, a word carries **exactly one** nondegenerate tuned defect. This is the `+1` of
`C(N/M + 1, D/M − 1)`, now a theorem in this family (not only a dimension count).

**(b) Different residues ⇒ geometric teeth and twisted shifts `[P]`.** If `D_1, D_2` are tuned at residues
`r_1 ≠ r_2` (`s = r_2 − r_1`), the same comparison gives `λ^{(2)}_ρ h^{(1)}_j = λ^{(1)}_{ρ−s} h^{(2)}_{j'}`, where `j' = j`
or `j − 1` according as `ρ ≥ s` or `ρ < s`. Over the ~62 inner blocks this forces
`h^{(2)}_{j}/h^{(1)}_j = κ` and `h^{(1)}_{j}/h^{(1)}_{j−1} = β` (constant): **the teeth are geometric** (the window
functional becomes an evaluation, `ℓ(W) ∝ W(β)`), and
`Λ_2 ∝ x^s Λ_1 mod (x^M − β)`: **`D_2` is a twisted cyclic shift of `D_1`.** A word tuned to several defects at several
residues has one common `β`, and all its defects are among the split members of
`{P_s = x^s Λ_1 mod (x^M − β) : s = 0, …, M − 1}`.

**(c) The remaining count `[C]`.** With `f` tuned defects the line's census in this family is
`C(128,63) + f·C(128,62)`, which is safe iff `f ≤ 5` (§56d). By (a)–(b), `f − 1` is at most the number of
`s ∈ [1, M−1]` for which `P_s = x^sΛ_1 mod (x^M − β)` splits into distinct points of `μ_N`, for some `β`. In the algebra
`F[x]/(x^M − β)`, multiplication by `x` acts on `P_s` (`P_{s+1} = x P_s`), so this is the orbit of `Λ_1` under the
companion operator of `x^M − β`, asking how many orbit points are split locators. `[C]` *Split twisted shifts:* for
`Λ_1` the locator of an `(M−1)`-subset of `μ_N`, at most a bounded number of `x^sΛ_1 mod (x^M − β)` (`1 ≤ s < M`) split
in `μ_N` (expected: only `D_1` inside a single coset, where `xΛ_1 ≡ x_0Λ_1` and the orbit is trivial). This is a
finite question at each `M`: exhaustive at `M = 4, 8` over `(M−1)`-subsets of `μ_N` and `β ∈ F`. It is also the
geometric-teeth subcase of §350's subset-sum maps.

**(d) Where this leaves the mechanism.** In the free-row family (the one that realizes the twisted layer) the extra
element is unique by (a), apart from the twisted-shift escape (b), which is a single explicit algebraic condition.
Together with ruling compression, the single-hole criterion and dyadic absorption, the structured census
`C(N/M + 1, D/M − 1)` is reduced to: (i) the split-twisted-shift count (c); (ii) *family completeness* (the tooth
mechanism and the moving hole are the only zero-cost ways to use a defect); (iii) the spread estimate.

**(e) Test of (c), and the line-level count `[T]`/`[P]`** (`notes/o026_scripts/foldkernel_20261123/pc/twisted_shift.py`,
`p = 998244353`, every `(M−1)`-subset `D_1` of `μ_N` up to rotation, every shift `s` and every `β`).
- *One word* (`f_1`): up to `3` tunable defects at `M = 4` (`N = 16, 32, 64`: the defects `{1, ω, −1}`, `β = 1`, odd
  shifts) and up to `5` at `M = 8` (`N = 16`). That is `M/2 + 1`, which would be fatal at `M = 8192` if it were the line
  count.
- *But a line needs both words.* With geometric teeth each word's window functional is an evaluation `W(β_u)`, `W(β_v)`.
  If `β_u = β_v`, every base set gets the same ratio and the layer collapses to one challenge. So every extra defect must
  be a twisted shift of `D_1` for **two distinct** `β`. Line-level count `f_line`: **`1` for every `D_1`** at
  `(N, M) = (16,4), (32,4), (64,4), (16,8)`; the `(32, 8)` run hit its 3000 s timeout without output (not run).
- `[P]` *Same shift, two `β`'s is impossible:* `x^sΛ_1 = A_s + x^M B_s` with `A_s` supported on degrees `[s, M−1]` and
  `B_s` on `[0, s−1]`. From `c(A_s + βB_s) = c'(A_s + β'B_s)` and the disjoint supports, `c = c'` and `β = β'` (`A_s`, `B_s`
  are nonzero because `λ_0 ≠ 0` and `λ_{M−1} = 1`). For different shifts `s < s'` the same coefficient comparison makes
  `Λ_1` an eigenvector of a twisted shift by `δ = s' − s` on three ranges, with factors `κ` and `κβ'/β`. `[C]`
  Consistency at the wrap forces `β = β'`, which would make `f_line = 1` a theorem. The data agree.

**(f) Matroid literature (MathWorld *Matroid* and its links, read via a fetch).** Relevant here:
- a Helly-type theorem for flats (Jafari–Kaveh, arXiv 2026, the authors report AI assistance): a family of flats has a
  common adapted basis iff every `r + 1` of them do, sharp for `r ≥ 2`. It is a genuine local-to-global statement, but
  its Helly number is the rank `r + 1`, huge here, so it does not give the triple-to-family step of §38/§43 by itself;
- the Kajitani–Ueno–Miyano conjecture on cyclic orderings whose consecutive windows are bases. RS on `μ_N` in cyclic
  order is the extreme case (every window of `D` points is a basis);
- uniform matroids `U(r, n)` with `C(n, r)` bases, matching §53's count of hyperplanes;
- Merino–Welsh and Tutte evaluations: no direct use.
Nothing on hyperplane counts beyond the uniform case. The extension bound of §53(b) stays our own (elementary) lemma.

## 58. Polyphase rank one: the census is the count of "kernel × fold-invariant" factorizations of the key equation `[P]`/`[D]`/`[C]`

**(a) Residue decomposition of the key equation `[P]`.** `E` is bad at `z` iff the window (length `a`) of
`C(z)·Λ_E` vanishes, with `C(z) = C_u + zC_v` the word polynomials (Berlekamp–Welch / §2). Take `E = D ⊔ π^{−1}(Y)`
with `D` fixed: `Λ_E = Λ_D(x)·W(x^M)`, `W` the base locator (`r + 1` coefficients `w`). With `G(z) = C(z)·Λ_D`,
`(G·W(x^M))_m = Σ_j w_j G_{m − Mj}` involves only positions `≡ m (mod M)`. So the window conditions are `M + 1` linear
functionals `g^{(m)}(z) = (G_{m−Mj}(z))_{j=0..r}` of `w`, each linear in `z`. Stack them as `A(z) = A_u + zA_v`
(`(M+1) × (r+1)`). **`Y` is bad at `z` ⟺ `A(z)·w_Y = 0`.**

**(b) Free layers are exactly rank one over `F(z)` with a constant weight `[P]`.** A layer costs nothing per `Y` iff
`rank_{F(z)} A(z) ≤ 1`. A rank-one matrix with entries of degree `≤ 1` in `z` factors as `a(z)φ(z)^T` with
`deg a + deg φ ≤ 1`.
- `a` linear, `φ` constant: `Y` is bad iff `φ(w_Y) = 0` (every `z`: CA) or `a(z) = 0` (one `z` for the whole layer).
- **`a` constant, `φ = φ_1 + zφ_2`: `Y` is bad at the single `z = −φ_1(w_Y)/φ_2(w_Y)`: one challenge per `Y`, all
  `C(N/M, r)` of them.** ∎
Framework §351's free-row tuning is the case `a = e_{r_0}` (one residue). The general free layer allows any constant
weight vector `a ∈ F^{M+1}`.

**(c) What rank one means: the product is "kernel × fold-invariant" `[P]`.** `A(z) = a·φ(z)^T` says that on the window
the **polyphase matrix** of `G(z) = C(z)Λ_D` (rows = residues mod `M`, columns = blocks) has rank one:
`G(z)|_R = K_a(x)·Φ_z(x^M)` with a short kernel `K_a(x) = Σ_ρ a_ρ x^ρ` (degree `< M`) and a fold-invariant factor. This
is a rank-one decomposition in `F[x]/(x^N − 1) ≅ F[x]_{<M} ⊗ F[y]/(y^{N/M} − 1)`, `y = x^M`: the polyphase transform.

**(d) Both layers are the same phenomenon `[D]`.**
- *Clique layer* (§52): `E = π^{−1}(I) ∖ {x_0}` has `Λ_E = K_{x_0}(x)·Λ'_{I'}(x^M)` with the **Dirichlet kernel**
  `K_{x_0}(x) = Σ_t x^{M−1−t} x_0^t`. The kernel comes from the support (the hole), and the hole identity says that all
  its positions act as one element.
- *Twisted layer* (§§56–57): `C·Λ_D|_R = K_a(x)·Φ(x^M)`. The kernel comes from the word and the defect (tuning).
In both cases the key-equation product is locally "kernel × fold-invariant". The fold-invariant factor carries the base
locator (census over `μ_{N/M}`), and **the kernel is the single extra element of the quotient matroid** (§53). At
`a = M + 1` the support supplies at most one kernel (one hole: `C(N/M, D/M − 1)`), and the word supplies at most one
(the slack of §56(c), exact for single residues by §57(a)). Pascal adds them: `C(N/M + 1, D/M − 1)`.

**(e) The parametric statement this suggests `[C]`.** For any line and scale `M`, the bad challenges from supports
whose key-equation product has polyphase rank `ρ` on the window cost `ρ − 1` field conditions each. Only `ρ = 1` is
free, and polyphase rank one means one kernel. Therefore
`|Bad(ℓ)| ≤ Σ_{M} #{rank-one polyphase factorizations at scale M} + (cost ≥ 1 terms)`,
and the rank-one count is `C(N/M + k, D/M − ⌈a/M⌉ + 1)` with `k` the number of independent kernels available (one from
the support, one from each word-defect tuning; the slack allows one per line). The census law, the projective census
and the binary-digit picture are all readings of this one statement.

**(f) Progress on `f_line = 1` `[P]` (partial).** For different shifts `s < s'` (`δ = s' − s`), the coefficient
relations of §57(e) say that stepping `i ↦ i + δ (mod M)` multiplies `λ_i` by `κ`, by `κβ'/β` on a range of length
`s`, and by `κβ'` across the wrap. Every step factor is nonzero, so `λ` vanishes on a whole `δ`-orbit or nowhere on
it. The orbits through `0` and `M − 1` are nonzero, and around each orbit the product of the factors is 1. When
`gcd(δ, M) = 1` this is one equation in `κ`, which is always solvable. **So `f_line = 1` is not forced by the
coefficient relations alone; it needs the split condition** (`Λ_1` with `M − 1` distinct roots in `μ_N` cannot be a
twisted-geometric polynomial for two `β`). The exhaustive data say it never is.

## 59. Correction of §51's "exact" Pascal identity, and the kernel picture of the corpus's Step B `[X]`/`[P]`/`[D]`/`[C]`

**(a) `[X]` on exactness.** The corpus's census formula (orthocentre note §225.10) is `census(P) = C_0(1 + Σ_j λ_j(P))`
with **base layer `C_0 = C(n', k'+1) = C(128, 63)` free for every line** (a rank-one family present on every line, one
linear condition on `γ`). For the π-pencil `λ_2(π) = 0.953`, so `census(π) = 1.953·C_0 = 3.968·C_1`. Pascal would need
`λ_2 = C(128,62)/C(128,63) = 63/66 = 0.9545`. **So `C(129, 63)` exceeds the π-pencil by `0.08%` (`0.001` bits): §51(a)
holds to the printed `3.97`, not exactly.** The corpus's §229.5 reconciliation uses the same `63/66` as a unit
conversion. (PC) stands as an upper-bound conjecture with the known extremal `0.08%` below it, and every margin
(`1.74` bits) is unchanged.

**(b) Kernel reading of the corpus's census.**
- *Base layer = support-supplied kernels.* The rank-one family free on every line is the Dirichlet-kernel family of §52
  (holes inside coset unions; the hole identity makes all hole positions one element). That is why it is universal: the
  kernel comes from the support, not from the word.
- *Layers `λ_j` = word-supplied kernels.* Each further layer is a tuned defect `D_j` (§§56–58): the word makes `C·Λ_{D_j}`
  polyphase-rank-one on the window. A layer contributes at most `C(n', k')/C_0 = 63/66 ≈ 0.954` of `C_0`.
- *The corpus's critical path* (orthocentre §225.10: "Step B is where the conjectured answer can fail, and the question
  becomes which mechanisms one pencil can carry at once") is therefore exactly **how many tuned kernels one line can
  carry**. Safety at the answer point needs `Σ_j λ_j ≤ B/C_0 − 1 = 5.54`. With `λ_j ≤ 0.954` that holds if a line carries
  **at most 5** tuned layers.

**(c) The tuning budget, parametric `[P]` (count) / `[C]` (independence).** At scale `M`, base size `r = D/M − 2`. A line
has `2D = 2(r+2)M` syndrome coordinates, minus 4 for `GL_2` on `(u, v)`. A tuned layer requires the pair
`(A_u, A_v)` (entries: `G_{u,v}` on the window block `R`, `|R| = (r+1)M + 1`) to lie on
`{(a φ_1^T, a φ_2^T)}`. Counting on the `2|R|` free window coordinates, that is
`2|R| − (M + 1) − 2(r + 1) + 1 + O(1) = 2rM + M − 2r + O(1)` conditions (the two rows of the doubled residue force
`a_m a_{m+M} = 0` or geometric `φ`, which only adds conditions). The slack after one layer is about `3M`. A second layer
costs about `2rM`. **So a generic line carries one tuned layer, and `k` layers need the tuning conditions of
`D_1, …, D_k` to have rank deficiency about `(k − 1)·2rM`.** At the prize (`r = 62`) that is 124 M per extra layer
against a slack of 3M. Step B then reduces to one finite linear-algebra question: *for distinct defects, are the
tuning systems independent modulo `O(M)`?* §57(a) proves full independence for a common residue. §57(e) finds line-level
count 1 at every horizon tested. Only the geometric (evaluation) subcase of §57(b) is not yet a proof.

## 60. The mechanism in its simplest form: the fold is the only arithmetic relation of the smooth domain `[P]`/`[D]`/`[C]`

**(a) The fact (classical; framework note ~l. 1118 states the relation module).** For `N = 2^n` the minimal polynomial
of `ζ_N` is `x^{N/2} + 1`. So `Σ_i a_i ζ^i = 0` (`a_i ∈ Z`) **iff `a_i = a_{i + N/2}` for all `i`**: every linear relation
among `2`-power roots of unity is generated by `ζ + (−ζ) = 0`. The **only** cancellation the smooth domain has is
`x + (−x)`, which is the fold. For `N` with an odd prime factor there are others (`1 + ω + ω² = 0`). This is what makes the
`2`-power domain special.

**(b) The tower form `[P]`.** `Q(ζ_{2^n}) = Q(ζ_{2^{n−1}})(ζ_{2^n})` is a quadratic extension with basis `{1, ζ}`. Every
`α ∈ Z[ζ_{2^n}]` is uniquely `α = A(ζ²) + ζ·B(ζ²)`, `A, B ∈ Z[ζ_{2^{n−1}}]`, and
**`α = 0 ⟺ A = 0 and B = 0`.**
This is exactly the RS fold `f(x) = f_e(x²) + x f_o(x²)` read on the numbers. The FFT butterfly is the coordinate
change of the quadratic tower. Iterating: **an integer expression in `2`-power roots of unity vanishes iff it vanishes
after every fold, all the way down.** In characteristic 0, every coincidence is a fold coincidence.

**(c) What this does to the prize (characteristic 0) `[D]`.** By §49(a) every excess, i.e. every way a line can be bad
for more supports than its `2(D−2)` degrees of freedom allow, is the vanishing of a universal integer polynomial `Φ` at a
`μ_N`-configuration. That is an integer expression in `2`-power roots of unity. By (b) it vanishes iff its even and odd
parts vanish at every level. **So characteristic-0 richness is exactly configurations whose determinants cancel
fold-by-fold: coset unions, holes (Dirichlet kernels) and tuned defects (kernel × fold-invariant).** The census is the
count of such configurations at the deepest level where cancellation is free, `C(N/M + 1, D/M − 1)`. This is MBR₀ with
its reason stated in one line: *nothing in `Z[ζ_{2^n}]` cancels except by folding.*

**(d) The prime: the accident level `[P]`.** Over `F_r` (`r ≡ 1 mod N`, `ζ ↦ ω` mod a prime `𝔭 | r`) the tower collapses
and (b) can fail: `A(ω²) + ω B(ω²) ≡ 0` with `(A, B) ≢ (0, 0)`. Define the **accident level** of a mod-`𝔭` vanishing as the
first level of the tower at which the decomposition fails. Above that level the vanishing is fold-structured; at that
level it is **one ratio equation** `A_j/B_j ≡ −ω_{2^j} (mod 𝔭)` between expressions of the field of degree `2^{j−2}`.
Since `r` splits completely, `𝔭 ∩ Z[ζ_{2^j}]` has norm `r`, so an accident at level `j` needs `r | N(A_j + ζ_j B_j)`, and
in particular `|N_{Q(ζ_{2^j})/Q}(A_j + ζ_j B_j)| ≥ r`. If the level-`j` pieces have `L` terms with coefficients at most
`H`, then `(LH)^{2^{j−1}} ≥ r`. **No accident can occur below level `j_0 = 1 + log_2(log r / log(LH))`.** At the prize
(`log_2 r = 255`): `j_0 ≈ 5` for `LH ≈ 2^{20}`. So the prime cannot see the bottom of the tower, and every accident is one
ratio equation at a definite level. (This is the tower form of §49's sparsity `s(𝔭)`, and of §45's finding that short
relations never become accidental.)

**(e) The proof, in this language `[C]`.** *A line is a point with `2(D−2)` degrees of freedom. Free bad families are the
configurations that cancel fold-by-fold, counted by the quotient binomial. Any other bad support costs a degree of
freedom unless some determinant cancels. On `μ_{2^n}` cancellation means folding (char 0), or a ratio accident at a level
`j ≥ j_0` (mod `𝔭`), which costs a norm `≥ r`.* What has to be proved is the last clause **quantitatively**: the number of
configurations with an accident at level `j` is at most (number of level-`j` ratio values) `× r^{−1} × (fold census below
`j`)`. The `r^{−1}` is the norm condition at one level, made counting by Galois transitivity on the `2^{j−1}` primes above
`r` in `Q(ζ_{2^j})` (§38c, now applied **one level at a time**, where the Galois group is small and the averaging is
honest, instead of once on the whole field).

## 61. Counting accidents level by level: Galois averaging gives only `log`, and the right tool is a lattice certificate at the level where the expressions live `[P]`/`[D]`

**(a) Galois at level `j` `[P]`.** An accident at level `j` (§60d) is `α_P := A_P + ζ_j B_P ∈ 𝔭_j`, where
`𝔭_j = 𝔭 ∩ Z[ζ_{2^j}]` is one of `2^{j−1}` conjugate primes and the multipliers `t ∈ (Z/2^j)^*` permute both the primes
and the configurations `P`. Averaging as in §38(c), but in `Q(ζ_{2^j})`:
`#{P : α_P ∈ 𝔭_j} ≤ Σ_P log|N(α_P)|/(2^{j−1} log r) ≤ #P · log(LH)/log r`.
For `j < j_0` the right side is below one per orbit and there are no accidents (§60d). For `j ≥ j_0` it is a **constant
fraction** (`≈ 20/255` at the prize), never `r^{−1}`. **Galois averaging, at any level, cannot supply the `1/r`.** This is
§38(d) again, now located precisely: one level at a time does not help.

**(b) What does: the geometry of numbers of `𝔭_j` `[D]`.** Two configurations `P, P'` of one family collide (same ratio,
or a shared accident) iff a difference vector lies in `𝔭_j`, i.e. iff `𝔭_j` has a nonzero vector in the difference set of
the family. That is a **short-vector question in a lattice of rank `2^{j−1}`** (covolume `r`). It is exactly the corpus's
(★′) (rank 84, certified) and framework §350–351 (`𝔭_{128}`, rank 64, `λ_1` computed for named fields).
- *Fold-structured families* live at the quotient level `N/M = 128`, i.e. `j = 7`, rank 64. Their accident question is
  **certifiable by one SVP computation per field**, and the corpus has done it for the attack side.
- *Spread families* have expressions at the top level, `j = 20`, rank `2^{19}`. No certificate is possible there. This is
  the spread estimate (§47g, §54e) once more, now as the statement that **only the fold makes the prime's lattice small
  enough to certify**.

**(c) The resulting proof architecture `[D]`.** (i) Characteristic 0: fold-by-fold cancellation (§60b) gives the free
families, counted by the quotient binomial. (ii) The prime on fold-structured families: no accident below level
`j_0 ≈ 5` (norm bound), and at the quotient level a rank-64 lattice certificate (the (★′) method, run for the safety
families: one SVP per field). (iii) Spread families: the remaining open estimate. **Smooth-domain safety is "fold
arithmetic + one small lattice certificate + the spread estimate"**, and only the last is not a finite computation.

## 62. Convergence with the corpus's open problem, and the inverse theorem in this note's language `[D]`/`[T]`/`[C]`

**(a) Same core `[D]`.** STATE's proof plan (2026-10-15, step 4) names the open problem: *"the worst case needs an inverse
theorem: a pencil with `≥ 2^{127}` pair-free witnesses has a large spectral component on one frequency class (is nearly
sparse)"*, with sparse pencils handled by (EQ), Bourgain-type equidistribution on `μ_{2^K}` (step 3). This note's spread
supports (§47g, §54e: `n_1 > a` at the first fold) are those pair-free witnesses. §§47–61 arrive independently at the same
single open statement. What this note adds on the way: the structured side as fold-by-fold cancellation (§60), the
one-kernel bound (§§57–59), and the observation that the prime's lattice is certifiable only on fold-structured families
(§61).

**(b) The inverse theorem, stated here `[C]`.** *If a non-CA line has more than `B_0` bad challenges carried by spread
supports, then at some scale `M` the polyphase matrix of its syndrome pair has rank one up to `O(1)` entries (it is a
carrier or a twisted carrier, §47d, plus a bounded perturbation).* With (EQ) for carriers and the census for structured
families, this closes safety. Quantitative requirement at rate ½: `B_0 ≤ 2^{126.86} − C(129,63) ≈ 2^{126.0}`.

**(c) A first perturbation test, and why it does not test (b) `[T]`** (`pc/inverse_test.py`, `N = 16`, `D = 8`, `a = 3`,
15 lines per class). Lines with syndromes on one residue class mod 2 (carriers) with random coefficients, then with
1, 2, 4 off-class perturbations, and random lines. At `p = 2013265921` every class has **0** bad challenges. At `p = 97`
all classes have at most 3 bad and at most 2 from pair-free witnesses. Random carriers are not rich: richness needs the
specific tuned coefficients (free-row tuning, §§56–58), not just single-class support. So sparsity is necessary but far
from sufficient, and a test of the inverse direction must start from **rich** lines (constructed tuned pencils, or the
richest lines of an exhaustive census) and perturb those. That is the next experiment: exhaustive census at
`(N, D, e) = (16, 6, 3)` over a small split prime, then the polyphase rank of the richest lines' syndrome pairs.

## 63. The abstract form: an uncertainty principle for pencils, and Chebotarev's minor theorem for `C_{2^n}` modulo `𝔭` `[P]`/`[D]`/`[C]`

**(a) Every condition is a DFT minor `[P]`.** Let `F_N = (ω^{ij})` be the DFT matrix of `C_N` (rows: frequencies/syndrome
indices, columns: domain points). `s ∈ Π_E` iff `rank[F_{W,E} | s] ≤ e`. For a line, "bad for `E`" is the vanishing of
`2 × 2` minors of `[H_u Λ_E, H_v Λ_E]`. Excess of a family (§37) is rank deficiency of stacked blocks
`[F_{W,E_1}, −F_{W,E_2}, 0; …]`. By Laplace expansion, **every condition in the prize is a polynomial in minors of `F_N`
with row sets built from windows (consecutive frequencies) and their shifts.** Minors with a single consecutive row
window and distinct columns never vanish in any field containing `μ_N` (Vandermonde: the MDS property). Everything
interesting is a minor whose row set is **not** an interval.

**(b) Chebotarev, Tao, Meshulam `[D]` (classical).** For `N = p` prime, **every** minor of `F_p` is nonzero in
characteristic 0 (Chebotarev, 1926). Tao's one-page consequence is the sharp uncertainty principle
`|supp f| + |supp f̂| ≥ p + 1`. For general cyclic `N`, minors vanish, and the extremal functions in the uncertainty
principle are **subgroup-periodic** (Meshulam's inequality for finite abelian groups: a staircase over the divisors of
`N`). For `N = 2^n` the divisors form a chain, and the vanishing in characteristic 0 is exactly antipodal cancellation
(§60a). **The census law is the Meshulam staircase read on pencils**: the extremal bad families are subgroup-periodic,
counted at the deepest periodic level where they are free.

**(c) The prize as an uncertainty principle for pencils `[D]`.** In the group algebra `F[C_N]` the code is the ideal of
functions whose spectrum lies in the interval `[0, k)`. A bad challenge is a member of the pencil `u + zv + C` with support
`≤ e` (time-sparse) while its spectrum is pinned on the complementary interval. **Bad(ℓ) is the set of time-sparse members
of a pencil of spectrally constrained functions.** For a single function this is BCH (sharp for every `N`, no subgroup
effect). For a pencil the subgroups appear, exactly as in Meshulam's passage from `Z/p` to general cyclic groups.

**(d) The proof template this suggests (Tao's argument, lifted) `[C]`.** Tao proves uncertainty for `Z/p` in one step: a
violating `f` would produce a vanishing minor, which Chebotarev forbids. Lifted to pencils:
1. *Witness minor.* If `|Bad(ℓ)| > T_0 + (census)`, the bad configuration produces a vanishing minor of `F_N` (with
   non-interval row set) that does **not** vanish by fold structure. This is the excess of §37: more than `T_0` supports
   on one line force a rank drop, and the census accounts for all fold-forced drops.
2. *Chebotarev for `2`-groups, characteristic 0:* minors of `F_{2^n}` vanish only by antipodal cancellation (§60; the
   relation module). So no such witness exists over `Q(ζ_N)`: **characteristic-0 safety (MBR₀) is "Tao's argument +
   cyclotomic rigidity".**
3. *Modulo `𝔭`:* Chebotarev can fail (minors divisible by `𝔭`). The prize needs a **quantitative Chebotarev for `C_{2^n}`
   modulo `𝔭`**: among the witness minors that a single line can produce, at most `B − census` vanish mod `𝔭` beyond the
   fold-forced ones. By §60(d) no accident sits below level `j_0 ≈ 5`. By §61 the fold-structured part is a rank-64
   lattice certificate. The rest is the spread estimate, now stated as **non-vanishing of long DFT minors modulo one
   prime**.

**(e) Why this is the right abstraction `[D]`.** One object (the Fourier matrix of the cyclic `2`-group) and one property
(which of its minors vanish, in characteristic 0 and mod `𝔭`). The census, the fold, the defect kernels, the extended code
and the prime's accidents are then all readings of the vanishing pattern of `F_{2^n}`'s minors. Prime-order domains
would have no structured part (Chebotarev). Smooth domains have exactly the subgroup chain. The literature on
uncertainty principles and Chebotarev's lemma in positive characteristic (to be checked: Goldstein–Guralnick–Isaacs and
successors) is the place to look for the mod-`𝔭` step.

## 64. Chebotarev in positive characteristic: the literature, and a 2-adic Chebotarev lemma for `F_{2^m}` `[P]`/`[T]`/`[D]`

**(a) Literature, as read (2026-11-23; agent reports, abstracts and partial HTML, not every proof checked).**
- *Evans–Isaacs (Proc. AMS 58, 1976), Frenkel (arXiv math/0312398), Tao (Math. Res. Lett. 12, 2005):* every minor of
  `F_p` is nonzero; Tao's uncertainty `|supp f| + |supp f̂| ≥ p + 1`. Proof: minor `= Vandermonde × s_λ(ω^{b})`; if it
  vanished then `Φ_p | s_λ(X^{b_1}, …, X^{b_k})`, and at `X = 1`, `p = Φ_p(1) | s_λ(1, …, 1) = ∏(a_j − a_i)/∏(j − i)`,
  which is impossible since all differences are `< p`.
- *Finite fields:* Zhang (Finite Fields Appl. 56, 2019) and Emmrich–Kunis (arXiv 2506.02947): all minors of `F_p` stay
  nonzero over `F_q` when `ord_p(q) = p − 1` (`q` **inert**) and `q > Γ` (a Schur/Weyl-dimension bound; sharper:
  Corollary 17). They use divisibility of an integer built from Galois conjugates (trace), which needs all conjugates.
  The split case `q ≡ 1 (mod p)` (ours: `r ≡ 1 (mod N)`) is attributed to Caragea–Lee–Malikiosis–Pfander as personal
  communication, unpublished.
- *Composite order:* `F_n` has all minors nonzero iff `n` is prime. Principal minors are conjecturally nonzero iff `n` is
  square-free (Caragea–Lee; arXiv 2505.24326 proves `N = 2p, 3p, 5p, 6p, 7p`; 2608.17746 does orders 70, 143). For
  `p² | n` principal minors vanish. Criterion: `D_{K,L} = 0 ⟺ Φ_N | det(X^{ij})_{K×L}`, Galois-invariant under `j ↦ sj`.
- *Symmetry:* Garcia–Karaali–Katz (J. Algebra 586, 2021; arXiv 1807.07648): for `χ`-symmetric `f`
  (`f(hx) = χ(h)f(x)`, `H ≤ F_p^×`), `|supp f| + |supp f̂| ≥ p + |H| − 1` (nontrivial `χ`; sharper for trivial `χ`). The
  compressed Fourier matrix on orbit representatives has nonvanishing minors over prime fields. Problem 5.13 (open): a
  criterion for nonvanishing minors in general. This is the **quotient (fold) picture in Chebotarev form**: symmetry
  raises the uncertainty bound by the orbit size, exactly as fold structure changes the census.
- Nothing found on prime-power order `2^m`, nor on split primes with proofs, nor on Lam–Leung in this context.

**(b) 2-adic Chebotarev lemma `[P]`.** *Let `N = 2^m`, `A, B ⊂ Z/N` with `|A| = |B| = k`. If the Weyl dimension
`d_A = ∏_{i<j}(a_j − a_i)/∏_{i<j}(j − i)` (`a_1 < … < a_k`) is **odd**, then `det(ζ^{a_i b_j}) ≠ 0` in `Q(ζ_N)` for every
`B`.* Proof: the Evans–Isaacs argument with `Φ_N(X) = X^{N/2} + 1` and `Φ_N(1) = 2`. If the minor vanished, then
`Φ_N | P(X) := s_λ(X^{b_1}, …, X^{b_k})` (the Vandermonde factor is nonzero since the `ζ^{b_j}` are distinct), so
`2 | P(1) = s_λ(1^k) = d_A`. ∎ Also `P(ζ) ≡ d_A (mod 1 − ζ)` (the prime above 2 is totally ramified), so **the Schur
factor `P(ζ)` is a `2`-adic unit iff `d_A` is odd**. The Vandermonde factor is never a 2-adic unit for `k ≥ 2`.
**Test `[T]`** (`notes/o026_scripts/foldkernel_20261123/cheb/parity.py`, exact in `Z[x]/(x^{N/2} + 1)`): `N = 8`,
`k ≤ 4`, and `N = 16`, `k ≤ 4`: **0 of 34 812** odd-Weyl minors vanish. Among even-Weyl row sets, 10–16% of minors
vanish (5/21, 45/189, 149/945; 17/105, 945/5985, 18977/177905). Mod split primes: accidental zeros of **both** parities
at `p = 17, 97, 193` (e.g. `(odd, even) = (1216, 3264)` at `p = 17`, `k = 4`) and none at `p = 257`. The parity shield
is characteristic 0 only, as the proof says.

**(c) Why this is the fold, in representation-theoretic form `[D]`.** `d_A = s_λ(1^k)` is the dimension of the
`GL_k`-irreducible with highest weight `λ = (a_k − k + 1, …, a_1)`. Its `2`-adic valuation should be computable on the **2-runner
abacus** of `A` (even and odd beads: the first fold of the row set), recursively (2-cores and 2-quotients, i.e. the fold
tower), as for symmetric-group degrees (Macdonald). Not checked for `s_λ(1^k)` here `[C]`. Windows (consecutive `A`) have `d_A = 1`: MDS. Row sets that split evenly between the two runners, and recursively
down the tower, are the ones with even `d_A`. **So the characteristic-0 vanishing pattern of `F_{2^m}` is controlled by
the 2-abacus (fold tower) of the row set**: §60's "only the fold cancels" with an explicit invariant attached.

**(d) What it gives and what it does not.** In characteristic 0, a determinant can vanish only if its row set has
nontrivial fold structure (even `d_A`), with an explicit parity test. Mod a **split** prime, the `X = 1` argument has no
analogue (one conjugate vanishing says nothing about `P(1)`), and the literature's finite-field results all need `q`
inert. The prize's prime is split (`r ≡ 1 mod 2^{20}`, chosen for the FFT), the case nobody has proved. The data show
accidents for small split primes and none above `p ≈ N²` at these sizes. A split-prime Chebotarev with an explicit
threshold for the structured row sets of §§56–58 is the precise external result to look for, or to prove: the unpublished
Caragea–Lee–Malikiosis–Pfander statement is the first thing to obtain.

## 65. The intuition in one line: every coincidence is visible at 2 or paid for at `r` `[D]`

The prize involves two primes of `Q(ζ_{2^n})`, and they play opposite roles.
- **The ramified place `2`** (`(1 − ζ)` totally ramified, residue field `F_2`, all of `μ_N` collapses to the point `1`).
  Reducing there turns every Fourier minor into a representation dimension (Evans–Isaacs, §64b). The fold lives here: an
  exact characteristic-0 coincidence is an antipodal cancellation (§60), and it shows up at `2` as an even dimension.
  Structured families are the ones whose determinants are **visible at 2**, and they are counted by binomials (the
  census), which are themselves dimensions of exterior powers of the quotient spaces.
- **The split place `r`** (`r ≡ 1 mod 2^{20}`, `μ_N ⊂ F_r`, residue degree 1). It sees nothing of the fold except that the
  domain exists there. An extra coincidence mod `r` is a nonzero algebraic integer in `𝔭`, so its norm is at least `r`:
  it is **paid for at `r`**. A short or low-level expression cannot pay (`j_0`, §60d), a fold-structured family pays in a
  rank-64 lattice that can be certified (§61), and a spread family pays in a lattice of rank `2^{19}`.

**The mechanism.** A line can afford `2(D−2)` free conditions. Every bad challenge beyond those needs a coincidence. A
coincidence is either visible at `2` (a fold: counted exactly by the quotient binomial `C(N/M + 1, D/M − 1)`) or paid for
at `r` (an accident, which costs a norm `≥ r`). Safety is the statement that accidents cannot be bought in bulk: one line
cannot make exponentially many unstructured determinants divisible by the same split prime. That is a
**transport/independence-of-places** statement between `2` and `r`. Its rigorous forms are the norm floor (proved), the
small-lattice certificate (finite) and, for spread families, an equidistribution theorem for multiplicative subgroups of
size `r^{0.078}` (the open estimate). Chebotarev's own proof is the archetype of the first half: reduce at the ramified
place, read a dimension. The prize needs its second half, which no paper has: what a split prime can and cannot do to
the determinants of the smooth domain.

## 66. A split-place Chebotarev lemma at level `j`: "visible at 2 or paid for at `r`" as a theorem for periodic row sets `[P]`/`[T]`/`[D]`

**Lemma `[P]`.** Let `N = 2^n`, `r ≡ 1 (mod N)` prime, `ω ∈ F_r` of order `N`, `𝔭 = ker(ζ ↦ ω)`. Let the row set be periodic
at level `j`: `A = (N/2^j)·A'` with `A' ⊂ Z/2^j`, `|A'| = k`, and let `B` be any column set of `k` distinct points. Then the
minor `det(ω^{a b})` is the reduction of `V(ζ^{B})·P(ζ_{2^j})`, with `P(ζ_{2^j}) = s_λ(ζ_{2^j}^{b_1}, …) ∈ Z[ζ_{2^j}]`
(degree `2^{j−1}`). Every conjugate of `P` has absolute value at most `d_{A'}` (a sum of `d_{A'}` roots of unity). The
Vandermonde factor is nonzero mod `r` when the `b`'s are distinct mod `2^j` (and the minor is zero in every field when two
coincide mod `2^j`: the fold). So **if `d_{A'}^{2^{j−1}} < r`, the minor vanishes mod `𝔭` iff it vanishes in
characteristic 0.** If moreover `d_{A'}` is odd, it never vanishes (§64b). ∎ (The prime `𝔭 ∩ Z[ζ_{2^j}]` has norm `r`
because `r` splits completely, so a nonzero `P ∈ 𝔭` has `r ≤ |N(P)| ≤ d_{A'}^{2^{j−1}}`.)

**Test `[T]`** (`notes/o026_scripts/foldkernel_20261123/cheb/split_level.py`, exact): `N = 16, 32`, levels `j = 3, 4`,
`k ≤ 4`, all `A'`, all `B`, at `p = 17, 97, 193, 257, 65537`. **Zero accidents wherever the bound holds** (more than
600 000 minors). Accidents occur only where it fails (`j = 4`, `k = 4`: 640 at `p = 97`, 512 at `p = 193`; none at 257
or 65537).

**What it covers at the prize, honestly `[D]`.** The lemma is the first theorem of the shape "visible at 2 or paid for
at r": the ramified place decides characteristic-0 vanishing (parity, fold), and the split place cannot add zeros below
the norm threshold. Its reach: at the binding quotient level (`N/M = 128`, `j = 7`, degree 64) it protects row sets with
`d_{A'} ≤ 15`; at level `j = 4` (degree 8), `d_{A'} < 2^{31.9}`. The determinants of the prize's free families involve
row sets of size about 63 at level 7 with huge Weyl dimension, so they are **outside** its reach. That matches §61: a
fold-structured family is protected not by a norm bound but by a lattice certificate at the quotient level. The lemma does
certify that all **low-complexity** minors (small row sets, any level up to the threshold) behave as in characteristic 0
at the prize prime. This is the regime in which §45 saw fibre-size-2 coincidences never become accidental.

## 67. The global framework: torsion Waring geometry of the rational normal curve, and localization of richness at fixed points `[P]`/`[D]`/`[C]`

No subfamilies. One variety, one group, one question.

**(a) The object `[P]`.** Let `C_D ⊂ P^{D−1}` be the moment curve `x ↦ (x, x², …, x^D)`, let `T = μ_N ⊂ G_m` be the
`2`-power torsion, and let
`U = U_e(T) = ⋃_{E ⊂ T, |E| = e} ⟨C_D(E)⟩`, the **torsion secant arrangement**: all `e`-secant planes of the rational
normal curve through torsion points. The prize is one invariant of `U`:
**`λ(U) = max { #(ℓ ∩ U) : ℓ ⊂ P^{D−1} a line, ℓ ⊄ any ⟨C_D(E)⟩ }` must be `≤ ε* q` at `a = a*`.**
A rational line meets a rational linear space in a rational point, and every component of `U` is rational
(`μ_N ⊂ F_r`). So every intersection point is automatically rational: **the prize is a statement in pure projective
geometry over the field `F_r`.** The prime enters only as the coefficient field in which the torsion points sit, i.e.
through their special position mod `r`.

**(b) Apolarity: the prize as Waring decompositions with torsion nodes `[P]`.** A point `s` of `P^{D−1}` is a binary form
`F_s` in divided powers. `s ∈ ⟨C_D(E)⟩` iff `F_s` has a Waring decomposition with nodes `E`, iff (Sylvester) the locator
`Λ_E ∈ Ann(F_s)_e`. Sylvester's theorem: `Ann(F_s) = (g_1, g_2)` is a complete intersection with
`deg g_1 + deg g_2 = D + 1` (the μ-basis, §34). For a line, `F_z = F_u + zF_v`, and the generators become a **moving apolar
module** over `F[z]`, i.e. the Kronecker structure of §R1. Globally: **`Bad(ℓ)` is the set of `z` at which the moving apolar
linear system `Ann(F_z)_e` contains a subdivisor of the torsion divisor `div(x^N − 1)`.** A line has one global invariant
(the splitting type of its apolar module), and the torsion divisor is one global object.

**(c) The symmetry and its fixed loci `[P]`.** `Γ = μ_N ⋊ ⟨x ↦ 1/x⟩` (dihedral, inside `PGL_2`) acts on `P^1`, on
`C_D`, on `U` and on the Grassmannian `G(2, D)`, preserving `λ`. On syndromes `μ_M` acts by the characters
`s_j ↦ ζ_M^j s_j`. Its fixed points in `G(2, D)` are the lines inside one isotypic block (residue class mod `M`):
**the carriers.** The polyphase reduction (§§23, 47, 54) is restriction to these fixed loci: on `Fix(μ_M)`, `U` restricts to
the torsion secant arrangement of the quotient curve `C_{D/M}` at `μ_{N/M}` (descent). The census
`C(N/M + 1, D/M − 1)` is `λ` of the quotient arrangement at excess 1, including the ramified point.

**(d) The global principle `[C]`: richness localizes at fixed points.** In the topological setting, equivariant
localization (Atiyah–Bott, Bott residues, symmetric criticality) puts the extremal values of an invariant functional on
the fixed loci of subgroups. The corresponding statement here:
> `λ(U_e(μ_{2^n})) ≤ max_{M} λ(U_{e_M}(μ_{N/M}) on Fix(μ_M)) + (free count `2(D−2)/(a−1)`) + (accidents at `r`)`,
that is, **every rich line is near a fixed point of a subgroup of the torsion, and its richness is that of the descended
arrangement.** All the proved pieces of this note are pieces of this one statement:
- descent to fixed loci is exact (polyphase reduction, ruling compression, dyadic absorption);
- near fixed points the defect is one kernel (the hole or the tuned defect = the ramified point, §§52–59);
- away from fixed loci, cancellation is impossible in characteristic 0 (the only relation is the fold, §60; 2-adic
  Chebotarev, §64), and costs a norm `≥ r` at the prime (§§61, 66).
What a global proof needs is a **finite-field localization theorem**: a lower bound on the "distance" from `[ℓ]` to the
fixed loci (polyphase rank, §58) that forces `#(ℓ ∩ U)` down. The prototype is the inequality
`#(ℓ ∩ U) ≤ (number of components of U through the nearest fixed configuration) + (rank-deficit penalty)`. For the
classical torus action on the Grassmannian, localization is exact (Białynicki-Birula cells); here `Γ` is finite and the
statement must be combinatorial-geometric. That is the abstract heart of the prize.

## 68. Toward the localization theorem: the Segre picture, a proved localization inequality, and the exact residue `[P]`/`[T]`/`[C]`

**(a) The moment curve is the graph of the fold inside a Segre product `[P]`.** For `M | D`, the polyphase transform
`F^D ≅ F^M ⊗ F^{D/M}` (`s_{c + Mj'} ↦ S[c, j']`, `c = 1..M`, `j' = 0..D/M−1`) sends
`h_x ↦ v_M(x) ⊗ ν(x^M)`, `v_M(x) = (x, …, x^M)`, `ν(y) = (1, y, …, y^{D/M−1})`.
So `C_D` lies on the Segre variety `P^{M−1} × P^{D/M−1}` as the graph of `x ↦ x^M` (a moment curve of degree `M` in the
first factor over the quotient moment curve in the second). A point of `U` with support `E` is
`S = Σ_{y∈π(E)} w_y ν(y)^T`, `w_y = Σ_{x∈E, x^M=y} c_x v_M(x)`. Hence **`rank S ≤ min(M, |π_M(E)|)` and the row space of `S`
lies in the quotient secant plane `Π'_{π_M(E)}`** (checked exactly: 0 violations in 200 random points, `N = 32`,
`M = 4`, `D = 16`, `e = 7`). The fixed loci of `μ_M` are the tensors of rank one along `F^M`, i.e. the carriers. The
**distance to the fixed locus is the tensor rank in the polyphase factorization**.

**(b) Localization inequality `[P]`.** For a line, `S(z) = S_u + zS_v` is an `M × (D/M)` matrix pencil. Let
`ρ_M(ℓ) = rank_{F(z)} S(z)` (generic polyphase rank). The rank drops below `ρ_M` only at the finite eigenvalues of the
pencil's regular part, at most `ρ_M` values of `z`. By (a), a bad `z` with support `E` has `ρ_M(z) ≤ |π_M(E)|`. Therefore,
for every `M`:
**`|Bad(ℓ)| ≤ ρ_M(ℓ) + #{z : z is bad with a support E such that |π_M(E)| ≥ ρ_M(ℓ)}`.**
A line far from the fixed loci (large `ρ_M` at every scale) can only use supports that are spread in proportion to its
rank at every scale. A line that uses concentrated supports must be close to a fixed locus. For concentrated supports
the bad points then satisfy "row space of `S(z)` in `Π'_{π(E)}`", which costs `ρ_M(z)·(D/M − |π_M(E)|)` conditions, so
they are counted by ruling compression on the quotient (§47), and only rank one is free (§58). **This is the
finite-field localization inequality for concentrated supports, proved.**

**(c) The exact residue.** What (b) does not touch are supports that are spread at the scale where they would be
counted, `|π_M(E)| ≥ D/M`, so that the quotient condition is vacuous. At `M = 2` this is `n_1 ≥ a`. These are the pair-free
witnesses of STATE step 4 and the spread supports of §47g. The missing theorem is exactly:
> **(S) Spread bound.** For every non-CA line over `F_r`, the number of bad challenges carried by supports with
> `|π_M(E)| ≥ D/M` at every scale `M ≥ 2` is at most `B − C(N/M*+1, D/M*−1)` (`≈ 2^{126.0}` at rate ½).

Its characteristic-0 form **(S₀)**: over `Q(ζ_N)` a line has at most `2(D−2)/(a−1) + O(1)` such challenges, i.e. spread
supports have no excess. By §60(b) excess means fold-by-fold cancellation of the defining determinants. For spread
supports the cancellation cannot come from the supports themselves, only from family-level symmetry (pairs `E, −E` or
dihedral images). By (b), a line of polyphase rank `ρ` can place at most `ρ` challenges at rank drops. So `(S₀)` reduces
to: **family-level dihedral symmetry among spread supports forces low polyphase rank.** That is a finite statement about
the dihedral group acting on supports and on the pencil. `(S) = (S₀) +` accidents at `r` for spread configurations,
whose defining integers live at the top level (rank `2^{19}`): the one place where no certificate and no norm floor
applies. This is the irreducible core.

## 69. The most fundamental view: RS on `μ_{2^n}` is a polar code, FRI is successive cancellation, proximity is polarization `[P]`/`[D]`/`[C]`

**(a) The structure `[P]`.** The DFT on `Z/2^n` factors into `n` layers of `2 × 2` butterflies
`(a, b) ↦ (a + b, (a − b)·ω^t)` (Cooley–Tukey, with twiddles). RS on `μ_{2^n}` of rate `k/N` is the set of words whose
transform vanishes on the frequency window `[k, N)`. In bit-reversed order that is a **frozen set of a polar-type code with
the `2 × 2` Fourier kernel `[[1, 1], [1, −1]]` and twiddles** (a Kronecker power up to the diagonal twiddles). The
coordinates are leaves of the binary tree, and the fold `x ↦ x²` is one layer. **FRI is the successive-cancellation
decoder of this code:** fold, decide, recurse. Polar codes over `F_q` with Fourier/RS kernels are classical (Mori–Tanaka,
source and channel polarization over finite fields; to be checked against our twiddled form). Only the smooth domain
has this structure: it is the only evaluation set on which the transform is a product of binary kernels.

**(b) Conservation and monotonicity at one layer `[P]`.** For an error `ε` with `n_1` single and `n_2` double fibres, the
two children have weight `n_1 + n_2` each. So
`δ_child = 2(n_1 + n_2)/N = δ + n_1/N ≥ δ` (relative distance never decreases: the corpus's "fold polarization"), with
equality iff `n_1 = 0` (coset-aligned). The excess transforms as `a ↦ (a − n_1)/2` (§47b). **Single fibres are exactly the
non-conserved quantity**, the analogue of the mutual-information gap `I(W^+) − I(W^−)` in Arıkan's transform.

**(c) Polarization statement `[D]`/`[C]`.** Along the fold tree, relative distance is a bounded submartingale (for any
choice of branches), so it converges, and its increments `n_1^{(j)}/N_j` are summable. **Paths polarize: either the error
becomes far (`δ → 1`, beyond any decoding, so not bad) or it reaches a fixed point, where the errors are coset-aligned at
every remaining layer** (the census structure). For one line and its bad challenges, ruling compression (§47c) says the
challenge is determined by the image support. So **the entropy `log|Bad(ℓ)|` is transported down the tree without loss
on the paths that do not polarize to far, and the census `log C(N/M + 1, D/M − 1)` is the entropy that survives to the
boundary.** The answer point `a*` is where the surviving entropy crosses `log(ε* q)`.

**(d) Why this is the right frame for a proof `[C]`.** Arıkan's proof needs only (i) a conservation law at one layer and
(ii) the fact that the only fixed points of the layer map are extremal. Both have analogues here:
(i) the chain rule `H(Z) ≤ H(π(E)) + H(local states | π(E)) − H(E | Z)` with the local states (single `x`, single `−x`,
double) per fibre, plus ruling compression (`H(Z | π(E)) = 0` on foldable paths); (ii) §60, the only exact cancellation is
the fold. Polar-code theory has quantitative rates of polarization (Arıkan–Telatar: `2^{−N^{β}}` for `β < 1/2`). The prize
needs a worst-case-over-lines version: the line is adversarial, but the fold challenges `α` are the prover's (verifier's)
choice, and `Bad_N(ℓ) ⊂ Bad_{N/2}(Fold_α ℓ)` holds for **every** `α` on foldable supports. So the relevant process is
"worst line, best path". The spread supports (§68c) are the paths that polarize to far in distance but might still be
bad: errors that are far after folding yet close before. That is the non-polarizing residue, and (S) is exactly the
statement that it carries little entropy.

## 70. The polarization proof: what it proves, a no-go on spread supports, and the quadratic object that replaces the fold there `[P]`/`[D]`/`[C]`

**(a) What polarization proves (entropy transport) `[P]`, given §47.** Along one fold layer, a bad challenge with a
foldable support (`n_1 ≤ a − 1`) is determined by its image support (ruling compression), and the image support is a bad
support of the 2-interleaved folded line at excess `(a − n_1)/2`. With `Z` uniform on these challenges,
`H(Z) = H(π(E(Z)))`. The entropy is transported down the tree without loss, and the single fibres consume excess,
exactly as information is conserved through Arıkan's layer while the mutual-information gap is spent. Iterated, it
gives §47(e)'s fixed point: the entropy that reaches the bottom at zero cost is `log C(N/M + 1, D/M − 1)` (with one kernel,
§§57–59). This is the polarization proof of the census for foldable supports. Its only external input is interleaved
richness at rank-2 layers (§47d, f), where the transported entropy can only go down.

**(b) No-go: polarization is blind to spread supports `[P]`.** Let `n_1 ≥ a`. The folded error has weight
`e' = n_1 + n_2 = (e + n_1)/2 ≥ (e + a)/2 = D/2`. The folded code `RS[N/2, k/2]` is MDS with covering radius
`N/2 − k/2 = D/2`. So **every word of the folded level is within `e'` of the folded code**, and the folded condition is
satisfied by every line at every challenge. The same holds for every later layer (excess only decreases) and for every
fold kernel (rotation or reflection). **No argument that only folds can bound the bad challenges carried by spread
supports.** In Arıkan's language these are the paths that polarize to "far" in relative distance while the word was close
before the layer. The fold forgets them. Polar-code theory has no residue here because its channels are averaged, not
adversarial.

**(c) What the fold does see of a spread error: the fibre product `[P]`.** On a fibre `{x, −x}` with `y = x²`:
`e_e(y)² − y·e_o(y)² = ε(x)·ε(−x)` (checked exactly at 1000 random points). So **`ε ⊙ (ε ∘ σ)` (Schur product of the error with
its reflection) has weight `2n_2`**: spread errors are those nearly disjoint from their own reflection, and the fold sees
them only through this **quadratic** quantity. For a line, `ε_z ⊙ ε_z^σ = (w_z − c)(w_z^σ − c^σ)`, which lies in
`w_z w_z^σ + (w_z·RS_k^σ + w_z^σ·RS_k + RS_{2k−1})`, an affine space of dimension `≤ 4k − 1`, and `z ↦ w_z w_z^σ` is a
**conic** in the word space. So spread badness becomes a weight condition on a degree-2 curve in a product (Schur-square)
code.

**(d) Why rate ½ is where this fails, and what it explains `[D]`.** The Schur-square of `RS_k` is `RS_{2k−1}`. It is a
proper code only when `2k − 1 < N`, and the affine space of (c) is proper only when `4k − 1 < N` (rate `< ¼`). At rate ½ the
quadratic object fills the space, so neither the fold nor its square constrains spread errors. At rates `⅛`, `1/16` the
square has room, but the weight `2n_2` of the fibre product can still be as large as `e − a`, above that code's distance.
So the quadratic layer alone does not close either. **The structure of the difficulty matches the margins:** rate ½ has
`1.74` bits, and it is exactly the rate at which both the linear (fold) and the quadratic (Schur-square) views of a spread
error are vacuous. `[C]` The natural next object is the full tower of fibre products: `ε ⊙ (ε∘g)` for every `g` in the dihedral
group, i.e. the correlation profile of the error with all its symmetries. Spread at every scale means this profile is
small for every `g`. An inverse theorem in that language (small autocorrelation under every symmetry ⇒ the line cannot
make many such errors close) is the precise form the missing theorem (S) takes.

## 71. The framework, stated once (general `N = 2^n`, any rate, any field with `μ_N ⊂ F`) `[P]`/`[C]`

**Setting.** `X = Z/N` (time, the domain `μ_N` by exponents), `X̂ = Z/N` (frequency), the window `W = [k, N)`, `D = |W|`.
The code `C = {f : f̂|_W = 0}` (RS on `μ_N`). A line `ℓ = (u, v)`, with
`Bad(ℓ) = {z : ∃ ε, |supp ε| ≤ e, (u + zv − ε)^|_W = 0}`, `a = D − e`.
**Bad challenges are the sparse time-realizations of a pencil of window spectra.**

**Pillar I: descent (the binary Fourier tower) `[P]`.** `F_N` factors into `n` layers of `2 × 2` butterflies. One layer
is the fold `x ↦ x²`, with `C ≅ C_{N/2}^{⊕2}`, supports projecting to images, and excess `a ↦ (a − n_1)/2`. Along the tower:
- ruling compression: a foldable bad challenge is determined by its image support (§47c);
- dyadic absorption: foldable means the residual after absorbing cosets is uniquely decodable (§54);
- entropy transport: the challenge entropy passes down the tree without loss on foldable paths (§70a).

**Pillar II: rigidity (the arithmetic of `Z[ζ_{2^n}]`) `[P]`.** The only relation is `ζ + (−ζ) = 0` (§60). Fourier
minors with odd Weyl dimension never vanish (2-adic Chebotarev, §64). Free bad families are exactly the polyphase
rank-one ones, "kernel × fold-invariant" (§58). A support contributes one kernel (the hole, Dirichlet), and a line one
more (a tuned defect) at a common residue (§57). The fixed loci of the torsion are the carriers, and descent is
restriction to them (§§67–68).

**Pillar III: the prime (a split place) `[P]` + certificates.** An extra coincidence mod `𝔭 | r` costs a norm `≥ r`. None
occur below level `j_0 = 1 + log_2(log r / log(LH))` (§60d). Minors that are periodic at level `j` with
`d^{2^{j−1}} < r` behave as in characteristic 0 (§66). Quotient-level families reduce to a lattice of rank
`N/(2M)` (§61), certifiable by SVP, as in (★′).

**Census theorem (conditional) `[C]`.** For `a = M + 1` with `M` the largest power of two below `a`:
`|Bad(ℓ)| ≤ C(N/M + 1, D/M − 1)·(1 + o(1)) + |Bad_{spread}(ℓ)|`.
The binomial counts excess-1 hyperplanes of the uniform matroid on the extended quotient line `μ_{N/M} ∪ {∞}` (§53);
the known extremal line reaches it to 0.08% (§59a). Proved inputs: Pillars I–III. Conditional inputs: interleaved
richness at rank-2 layers, and one tuned kernel per line in the geometric subcase (§57c).

**The one open theorem `[C]`.** *(S) Spread inverse theorem: if a non-CA line has many bad challenges whose supports are
spread at every scale (`|π_M(E)| ≥ D/M` for all `M`, equivalently small fibre product `ε ⊙ (ε∘g)` for every symmetry `g`),
then the line is close to a fixed locus of the torsion (low polyphase rank).* By §70(b) no descent argument can prove it,
and by §68(b) its conclusion forces the localization inequality. It is the additive-combinatorial inverse theorem on
`Z/2^n` (whose only approximate subgroups are near the subgroup chain), applied to sparse realizations of a pencil.
Proving it, with constant `≤ 2^{126.0}` at rate ½, proves the prize. Everything else in the framework is proved or is a
finite certificate.

**One sentence.** *RS on `μ_{2^n}` is the polar code of the binary Fourier tower; bad challenges are sparse
time-realizations of a pencil of frozen spectra; the tower transports their entropy to the quotient, where it is a
binomial, except for realizations spread at every scale, which the tower cannot see and an inverse theorem on `Z/2^n`
must control.*

## 72. The most fundamental view: codes on fibres of a 2-isogeny tower of a one-dimensional algebraic group `[P]`/`[D]`/`[C]`

**(a) The object.** `μ_N = ker(G_m → G_m, x ↦ x^N)` is a fibre of the cyclic Galois cover `P^1 → P^1`, `x ↦ x^N`.
That cover factors as a tower of `n` double covers `x ↦ x²`, each an isogeny of `G_m` with kernel `μ_2`, extended to `P^1`
with total ramification at the two cusps `0, ∞`. RS on `μ_N` is the AG code `H^0(P^1, O(k−1))` evaluated on this fibre.

**(b) Every structure found so far is the geometry of the tower `[P]`/`[D]`.**
- *Fold / polyphase.* For `π_M : x ↦ x^M`, `π_{M*} O(k−1) = ⊕_{c mod M} O(⌊(k−1−c)/M⌋)` splits into eigensheaves for the
  characters of `ker π_M = μ_M`. The polyphase components (§23), the character blocks (§55), the fixed loci (§67) and the
  Segre factorization (§68a) are this splitting.
- *Laminarity.* Fibres of the tower are cosets of the subgroup chain `μ_2 ⊂ μ_4 ⊂ …` (Calderón–Zygmund, §54).
- *The only relation.* Torsion points of `G_m` satisfy only the relations of the group (`ζ + (−ζ) = 0`, §60;
  Laurent/Manin–Mumford for `G_m`, §49).
- *The `+1` of the census.* The quotient line is `μ_{N/M} ∪ {cusp}`, and the extra element of the extended code (§§51–53)
  is a **ramification point of the cover**, a cusp of `G_m`. The hole and kernel structure (§§52–58) is the local
  monodromy there.
- *The prime.* `r ≡ 1 (mod N)` says that the fibre is split over `F_r`. The 2-adic place is where the cover is wildly
  ramified (§65).

**(c) The general class `[D]`.** FFT-friendly domains are exactly fibres of 2-power isogeny towers of one-dimensional
algebraic groups:
- `G_m`: the multiplicative subgroups (this prize);
- the norm-one torus / circle `x² + y² = 1` with doubling `(x, y) ↦ (x² − y², 2xy)` (Circle STARKs);
- elliptic curves with 2-isogeny chains (ecFFT).
The proximity question has the same shape for all of them: descent along the tower plus the torsion arithmetic of the
group. Only the boundary differs. `G_m` and the circle have cusps (ramified points of the compactified tower). An
elliptic curve is complete, and its isogenies are étale.

**(d) A prediction `[C]`.** If the `+1` in `C(N/M + 1, D/M − 1)` is the cusp, then on an **elliptic** 2-isogeny tower (no
ramification) the extremal census at the same parameters should be the clique layer `C(N/M, D/M − 1)` with **no twisted
layer from a ramified point**. The answer point on such domains would move by roughly the 1-bit Pascal gain. For the circle: over a field where `−1`
is a square the circle group is a split torus, isomorphic to `G_m`, with the same two rational cusps. Over a field where
the torus is non-split (Circle STARKs over Mersenne-type primes `≡ 3 mod 4`) the two cusps are conjugate and not rational,
so there is no rational ramified point to supply the extra coordinate, and the prediction is as for elliptic curves. This
is a clean test of whether the mechanism really is the geometry of the cover: a small census on an ecFFT domain or a
non-split circle domain against the multiplicative domain at equal `(N, k, a)`.

**(e) What a proof looks like in this language `[C]`.** Isogeny descent (the fold) transports bad challenges to the
quotient, where the count is the number of excess-1 divisors on the quotient curve including cusps. Torsion rigidity of the
group says nothing else cancels in characteristic 0. The split prime pays a norm `≥ r` for each extra coincidence. The
spread theorem (S) is then a statement about sections of `O(k−1)` on the total space of the cover that do not descend
along any isogeny: a **non-descent inverse theorem** for the tower. In this form it is a question about one algebraic
group and its torsion, which is where Manin–Mumford, Tate–Voloch and their effective versions live.

## 73. The Laplacian and the maximum principle: codewords are the low-energy eigenfunctions, and the census is a boundary value on the fold tree `[P]`/`[D]`/`[C]`

**(a) RS codewords are the low modes of the cycle Laplacian `[P]` (characteristic 0).** On the cycle graph `Z/N`, the
Laplacian `(Δf)(i) = 2f(i) − f(i+1) − f(i−1)` is diagonalized by the characters `χ_j`, with eigenvalue `2 − 2cos(2πj/N)`.
The centred code `x^{−(k−1)/2}·RS_k` (Hamming-equivalent to RS, §47a) is spanned by `χ_j` with
`|j| ≤ (k−1)/2`: **exactly the `k` lowest-energy eigenfunctions.** So codewords are the smoothest functions on the
domain, errors are sparse, and proximity asks how close a two-parameter family of words can come to the smooth subspace
under a sparsity budget. The real analogue of the MDS distance is the zero count of trigonometric polynomials (a real
trigonometric polynomial of degree `m` has at most `2m` zeros, a Sturm/Courant-type nodal bound). Over `F_r` there is no
order, so energy and nodal arguments are replaced by degree counts. The low-mode picture survives as the spectral window.

**(b) The maximum principle on the fold tree `[P]` where it holds.** Put a function on the nodes of the binary fold tree:
at a node of depth `j` (folded line `ℓ_j`, excess `a_j`), `β_j = |Bad(ℓ_j)|` restricted to foldable supports. Ruling
compression (§47c) gives `β_j ≤ β_{j+1}` on the foldable part, for **every** choice of fold challenge. So `β` is
**subharmonic toward the boundary**: its maximum is attained at the bottom of the tree, where the count is the quotient
binomial `C(N/M + 1, D/M − 1)`. Equality holds along paths where the errors stay coset-aligned (the fixed points). This
is the discrete maximum principle, and it is precisely the census bound for foldable supports, now in one line: **the
interior value is bounded by the boundary value.**

**(c) Where the maximum principle fails, and why `[P]`.** Subharmonicity fails exactly on spread supports: §70(b) shows that
their folded conditions are vacuous (covering radius `D/2`), so they leave the tree without a boundary value. In PDE
terms they are mass that escapes through the side of the domain rather than reaching the boundary where the maximum
principle is evaluated. A maximum principle for the whole of `Bad(ℓ)` needs a **barrier** for spread supports: a function
on the tree (or on the Grassmann graph of lines) that dominates their contribution and is itself subharmonic. In
characteristic 0, positivity supplies barriers (§R2, the Lagrange identity: badness is a Cauchy–Schwarz equality). At the
split prime there is no positivity. `[C]` The spread theorem (S) is equivalent to the existence of such a barrier.

**(d) The Laplacian on lines `[D]`.** On the Grassmann graph of lines (adjacent when meeting), `|BadSupp(ℓ)|` is the Radon
transform of `1_U`, and its spectral decomposition gives only `L²` control (§48d): the mean-value property bounds averages,
not maxima. The productive Laplacian is the tree's (b), not the Grassmannian's.

## 74. Spherical harmonics: the circle case is exactly this problem, and what does and does not transfer `[P]`/`[D]`

**(a) `[P]`.** On `S^1` the spherical harmonics of degree `ℓ` are `e^{±iℓθ}`. In characteristic 0, `μ_N` is the regular
`N`-gon on `S^1`, and the centred RS code (§73a) is the space of harmonics of degree `≤ (k−1)/2`, the low modes of the
Laplace–Beltrami operator. The regular `N`-gon is a **tight spherical design**: `Σ_{x∈μ_N} f(x) = N·∫f` for every
trigonometric polynomial of degree `< N`. That cubature identity is exactly RS duality: the parity checks
`Σ_x c(x)x^j = 0` (`j ∈ W`) say that codewords integrate the window harmonics to zero on the design. The zonal functions
on `S^1`, projected to the `x`-axis, are the Chebyshev polynomials. Their doubling `T_2(x) = 2x² − 1` is the circle (Circle
STARK) fold, and `x ↦ x²` on `μ_N` is the angle doubling `θ ↦ 2θ`. **So the fold tower is the tower of angle doublings, and
the polar/Fourier tower of §69 is the harmonic analysis of the regular polygon.**

**(b) What transfers `[D]`.**
- *Designs and cubature.* Exact moment identities on `μ_N` are the design property; every syndrome identity in this note
  is one.
- *Delsarte–Goethals–Seidel LP bounds.* Spherical codes and designs are bounded by linear programming on zonal
  (Gegenbauer/Chebyshev) polynomials. These are pairwise (distance-distribution) bounds, so they stop at Johnson (§41).
- *Funk–Hecke and the addition theorem.* These give exact averages over the rotation group (here: over `μ_N`), i.e. the
  mean-value side, not maxima (§73d).
- *Higher spheres.* `S^2` has no tower of covering maps of the circle's kind, so there is no fold. The smooth domain's
  special feature is precisely that `S^1 = U(1)` is a group with the doubling isogeny (§72). The higher-sphere theory
  does not have it.

**(c) The one useful refinement `[C]`.** Tight designs are extremal for the LP. The regular polygon is the unique tight
design on `S^1`, and its LP extremality is the characteristic-0 shadow of the census. A **second-order** (three-point,
Schrijver-type) LP on `S^1` sees triples, the order at which §38 says the domain first matters. A three-point SDP bound for
pencils (pairs of words), evaluated on the `N`-gon, is the spherical-harmonics form of the moment hierarchy. It could
certify the characteristic-0 census (MBR₀) numerically for small `N`. It cannot see the split prime.

## 75. The smooth-domain property that takes an established proof past Johnson: Frobenius is a rotation `[P]`/`[D]`/`[C]`

**(a) The established proof.** Folded RS codes have proximity gaps, and mutual correlated agreement, up to list-decoding
capacity: Goyal–Guruswami (ePrint 2025/2054, ECCC 2025/166; listed as STOC 2026) and Jeronimo–Liu–Rajpal (arXiv
2601.10047), via subspace designs. The engine is Guruswami–Rudra's identity: for an irreducible `E(X) = X^{q−1} − γ`,
`f(γX) ≡ f(X)^q (mod E)`, so the folded symbols `(f(x), f(γx), …, f(γ^{m−1}x))` satisfy an algebraic relation that a
Parvaresh–Vardy / Guruswami–Wang interpolation exploits. For plain RS the problem stays open (Crites–Stewart, ePrint
2025/2046, and STATE).

**(b) The smooth-domain lemma `[P]`.** Let `v = v_2(r − 1)` (`v = 32` for BLS12-381) and `ζ` a generator of the 2-Sylow
subgroup of `F_r^×`, so `ζ` is a non-square. For every `j ≤ v`, `X^{2^j} − ζ` is irreducible over `F_r` (Capelli; `r ≡ 1 mod 4`),
and in `F_r[X]/(X^{2^j} − ζ)` one has `X^r = X·ζ^{(r−1)/2^j} = ω_j X` with `ω_j` of order exactly `2^j`. Hence
**`f(X)^r ≡ f(ω_j X) (mod X^{2^j} − ζ)`: on the 2-power tower, Frobenius is multiplication of the variable by a 2-power
root of unity, a rotation of the smooth domain.** (Checked for all `j ≤ v` at `p = 257, 7681, 12289, 40961, 65537`.) Taking
`2^j ≥ k`, this is exactly the Guruswami–Rudra relation with `γ = ω_j ∈ μ_{2^v}`. A plain RS codeword on `μ_N` is therefore
a folded RS codeword for every grouping of the domain into **arcs** `{x, γx, …, γ^{m−1}x}` with `γ` a rotation of order
`≥ k`. That means steps `t` with `N/gcd(t, N) ≥ k` in the exponent: odd `t`, or `t = 2·odd` at rate ½.

**(c) What it gives `[P]`, given (a).** A plain bad challenge with support `E` is folded-bad with folded support "arcs hit
by `E`", at relative folded radius `m·|arcs(E)|/N ≥ e/N`. Equality holds iff the agreement set is a union of arcs. So
**every plain bad challenge whose agreement set is (nearly) a union of `γ`-arcs, for some admissible `γ` and `m`, is
controlled by the capacity theorem for folded RS** (union over the polynomially many `(γ, m)`). This holds at the true
radius `1 − ρ − η` with `η ≈ a/N`, with no structure assumed about `r` beyond `v_2(r − 1) ≥ log_2 k`.

**(d) How it fits the rest `[D]`.** The arcs of (b) are arithmetic progressions in the exponent with **odd** (or `2·odd`)
step. The census structures (§§51–58) are cosets of `μ_M`: progressions with step `N/M`, a large power of 2, whose rotation
has order `N/M < k`. These are exactly the foldings the Guruswami–Rudra relation does not allow. **Consistency check:** if
(c) covered coset unions it would contradict the attack side, and it does not. So the bad set of any line splits three
ways:
1. arc-aligned agreement sets (odd-step folding): **bounded by the folded-RS capacity theorem**;
2. coset-aligned (even-step, the fold tower): the census `C(N/M + 1, D/M − 1)` (§§47–59), which is the attack;
3. agreement sets aligned with neither: the spread residue (S).
`[C]` Residue (3) is the common obstruction of every known capacity argument: folding (Guruswami–Rudra or the fold tower)
cannot see plain errors whose agreement set is far from every union of blocks. The smooth domain offers, at once,
**every** odd-step folding (via Frobenius = rotation) **and** every even-step folding (via the subgroup tower). Case 3 asks
for an agreement set of size `≈ ρN` that is far from a union of blocks for every arithmetic-progression folding of `Z/N`,
and that still makes a line bad at many challenges. A proof that such sets cannot carry many challenges, for instance by
choosing the folding adaptively per challenge and applying the folded-RS theorem in a "multi-folding" union, would
finish the prize. This is the sharpest form of (S) so far: **(S) is the statement that capacity-level proximity transfers
from the family of all AP-foldings of `μ_{2^n}` to plain errors.**

## 76. Audit against the corpus: what §§64, 75 rediscovered, and the one new reading (subspace-design defect = census) `[X]`/`[D]`

**(a) Rediscoveries, recorded `[X]` as "not new".**
- §64(b)'s 2-adic Chebotarev lemma is in the corpus in a sharper form: NS1003 §§77–79 / round note §195(a)
  (`M = ±V(ζ^T)·s_{λ(R)}(ζ^T)`, `s_λ ≡ dim λ_R (mod π)`, `v_π(M) ≥ max(ν(R), ν(T))` with equality criteria via balance at
  every 2-adic scale, Alexeev–Cahill–Mixon). Round note §195 already concludes that **the 2-adic leading-term filter is
  a dead end for the sporadic count**, so §64(d)'s hope for it should be read in that light. §66's split-place lemma (norm
  bound for periodic minors) stands as a small addition.
- §75(b)'s identity `f(X)^r ≡ f(ω_j X) (mod X^{2^j} − ζ)` is Guruswami–Rudra's lemma (`X^{q−1} − γ` irreducible,
  Frobenius `= X ↦ γX`) specialized to the 2-Sylow subgroup. It is standard. The corpus had already assessed Goyal–Guruswami
  (`notes/audit_refs_recent.md`: "COVERED … not smooth plain RS above Johnson", with Def. 3.1 and Thm 3.5 verified in
  `cluster_count_Nt.md` §91) and Goyal–Guruswami–Sun–Wootters (arXiv 2607.08516). §75(c)–(d)'s "arc-aligned errors are
  covered" is the folded-versus-plain metric gap restated, not a transfer.
- Jeronimo's arXiv 2609.05870 (plain RS, arbitrary evaluation sets, curve MCA `|Bad| ≤ n^{C(γ)}` for **fixed** slack `γ`,
  via hidden-derivative interpolation after Brakensiek–Chen–Putterman–Zhang–Zheng) is read in the round note (§§53, 205;
  e.g. "The hidden-derivative mechanism … must improve the agreement threshold"). The corpus notes that its asymptotic
  claims and constants are not a certificate for the finite prize parameters. Its own §8.4 says it does not address
  `n`-dependent slack and that `γ` cannot be replaced by `γ(n)`.

**(b) The new reading: the census is the subspace-design defect of the coset folding `[D]`.** Goyal–Guruswami's engine is
the τ-subspace-design property (their Def. 2.17): for every subspace `A` of the code of dimension `≤ r`,
`(1/n)Σ_i dim A_i ≤ τ(r)·dim A`, `A_i = {a ∈ A : a_i = 0}`, with `τ ≈ R`. Plain RS (scalar coordinates) has
`dim A_i ≥ dim A − 1` at every point, so `τ(r) ≥ 1 − 1/r`: no subspace design, and that is why folding is needed. Fold
plain RS on `μ_N` by **cosets of `μ_s`** (the polyphase view: symbols `(f(x))_{x^s = y}`). For the fold-invariant subspace
`A = {g(x^s)}` (dimension `k/s`), `A_i` = those `g` vanishing at `y_i`, so `dim A_i = dim A − 1` for every `i`. The average
is about `dim A`, so `τ` is about 1 on exactly these subspaces. **The subspace-design property of the coset-folded code
fails precisely on fold-invariant (polyphase rank-one) subspaces, the free families of §58 whose count is the census.**
So the census is the "defect" that keeps the Goyal–Guruswami theorem from applying to the coset folding. (Made exact,
with a three-dimensional example, in §77.)
`[C]` A defect-aware version of their argument (`τ ≈ R` except on a small, explicit family of structured subspaces,
whose contribution is counted separately) would give `|Bad| ≤ (census of the defect family) + (GG bound)`, but only in the
**folded** metric. The plain-metric gap (§70b, spread errors) remains. The fixed-slack plain-RS result of Jeronimo, if
correct, says the plain-metric gap closes asymptotically for fixed `γ`. The prize asks for it at `γ = a/N ≈ 2^{−7}` with an
`n`-independent constant: the census predicts `max|Bad| ≈ C(1/γ + 1, (1 − ρ)/γ − 1)`, i.e. `2^{Θ(1/γ)}`, independent of `n`,
where general methods give `n^{C(γ)}`.

## 77. Coset-folded RS is not a subspace-design code: a correction to `fri_folded_subspace_design.md` (route #3) `[P]`/`[T]`/`[X]`

**Claim in the corpus.** `notes/fri_folded_subspace_design.md` §§1–2 (2026-07-20): "`FRS_b = RS[μ_{s/b}, k/b]` over `F^b` …
is exactly Guruswami–Rudra folding with folding group `μ_b` … **FRS_b is subspace-design** [GK16; GG25 §2.2]", and hence
route #3 conditions FRI soundness at capacity on GG25/GGSW covering the multilinear tensor family.

**Counterexample `[P]`.** GK16's theorem (folded RS of order `s` is `τ`-subspace-design with `τ(r) = sR/(s − r + 1)`) is for
Guruswami–Rudra folding, where the folding element has multiplicative order `≥ k` and `X^{q−1} − γ` is irreducible. Coset
folding by `μ_b` uses `γ = ζ_b` of order `b < k`. Take `A = span{1, x^b, x^{2b}} ⊂ RS[μ_N, k]` (`2b < k`). Each member
`g(x^b)` is constant on every `μ_b`-coset, so `A_i = {a ∈ A : a vanishes on coset i}` has dimension 2 for every `i`. The
average is `2 = (2/3)·dim A`, while subspace design needs `≤ 3τ(3) = 3bR/(b − 2)`, i.e. `b ≤ 8` at `R = ½`. **For `b ≥ 9` and
`k > 2b` the coset-folded RS code violates the GK16 bound.** Checked exactly at `N = 512`, `k = 256`: average `2.000`
against `3τ(3) = 1.714` (`b = 16`) and `1.548` (`b = 64`). Violated; `b = 4, 8` are not.

**Consistency with the attack `[D]`.** If the coset-folded code had the τ ≈ R design property needed by GG25 (`s ≳ 1/η²`,
i.e. `b ≈ 2^{14}` at `η = 2^{−7}`), its capacity-level proximity gap would apply to coset-aligned errors at the plain radius
(for those errors the folded and plain weights agree). That contradicts the attack side at rung 8192 (`3^{82}` bad
parameters, closing assembly 2.3). The failure of the design property on fold-invariant subspaces is exactly what the
attack exploits, as §76(b) says.

**Consequence for route #3 `[X]`.** Its premise "FRS_b is subspace-design" is false in the regime it needs, so the
conditional "IF GG25/GGSW covers the multilinear tensor family THEN FRI achieves `1 − R − η`" cannot be fed by GK16 for
coset folding. The FRI fold is a coset folding, not a Guruswami–Rudra folding. What remains true: FRI's `m` rounds are a
multilinear fold of the `μ_b`-coset components (their §1, verified), and the obstruction to capacity is precisely the
fold-invariant subspaces, which are the census of this note.

## 78. The elementary framing: one ring `Z/2^n`, two binary trees, intervals versus balls `[P]`/`[D]`/`[C]`

**(a) The exponent ring is a chain ring `[P]`.** Index the domain by exponents, `x = ζ^i`, `i ∈ Z/2^n`. Then:
- the ideals of `Z/2^n` are `2^v Z/2^n`, **totally ordered** (a chain ring). The subgroups `μ_M` are the ideals, and their
  cosets are the sets `{i ≡ c mod 2^{n−m}}`: strings with a fixed **suffix** (low bits). They are the balls of the 2-adic
  ultrametric `d(i, j) = 2^{−v_2(i − j)}`, i.e. subtrees of the **suffix tree** (leaves read from the least significant bit);
- the fold `x ↦ x²` is `i ↦ 2i`: multiplication by the non-unit `2`, which forgets the top bit (moves up the suffix tree);
- the units `(Z/2^n)^×` (odd multipliers, the relative primes) act by `i ↦ ti`. They preserve `v_2`, so they are **isometries
  of the suffix tree**, and they are the Galois group of `Q(ζ_{2^n})`: Galois averaging (§38c) is averaging over tree
  isometries;
- every element is `2^v·unit`: the multiplicative monoid of `Z/2^n` is the units stratified by depth in the tree.

**(b) The code is an interval in the other tree `[P]`.** The window `W = [k, N)` is an **interval** of integers. For
`k = N/2` it is the set of frequencies with top bit 1, a subtree of the **prefix tree** (most significant bit first). For
`k = N/4` it is a union of two prefix subtrees, and so on. The FFT's bit reversal swaps the two trees. RS distance (MDS,
BCH) comes from the window being an **interval** (archimedean order). If the window were a 2-adic ball instead (say the
odd frequencies), the code would be the `N/2`-periodic functions, with distance 2. **So the distance lives in the
archimedean order, and the fold lives in the 2-adic order.** The smooth domain is exactly where both orders exist on
one set and the DFT couples them.

**(c) The whole prize in this language `[D]`.**
- A bad challenge is a set `E` of `e` leaves (time) such that the line's frequency data on the interval `W` is supported
  on `E`.
- Cheap (zero-cost) bad families are **unions of suffix balls**: the census `C(N/M + 1, D/M − 1)` counts unions of
  depth-`m` balls with one defect. The `+1` is the **root/cusp**, the point where the suffix tree is totally ramified
  (§72).
- The defect kernel (Dirichlet kernel `K_{x_0}`) is one ball minus one leaf.
- Spread supports are sets containing **no pair of siblings** at the first level (pair-free), and far from every union of
  balls at every level.
- The 2-adic valuation of a Vandermonde on `E` is the tree energy `ν(E) = Σ_{pairs} 2^{v_2(i − j)}` (corpus NS1003 §77),
  and its Schur factor's parity is decided by balance at every 2-adic scale. **Ball unions are the extremal configurations
  of the ultrametric energy, which is why they are the extremal bad families.**

**(d) The elementary question that is the prize `[C]`.** *Interval–ball incidence.* For a family of time-sets `E ⊂ Z/2^n`
of size `e`, consider the `|E| × |W|` matrices `(ζ^{ij})_{i∈E, j∈W}` (each of full rank, since an interval gives MDS).
A line is rich when many of the column spaces `Π_E` meet one 2-plane. Excess (the rank deficiency of stacked blocks) is
forced by **ball structure** of the `E`'s in the suffix tree, because the interval `W` is a ball in the prefix tree and
bit reversal maps suffix balls of size `2^m` to arithmetic progressions with step `2^{n−m}`, which interact with an
interval in a controlled way (every interval of length `D` meets each such progression in about `D/2^{n−m}`
consecutive terms). The conjecture in elementary form: **the only way a frequency interval and a family of time-sets can
be in excess is through suffix balls (unions of cosets), counted by the binomial over balls, plus one ramified point.**
The smooth domain makes this an incidence problem between **two trees on one set of `2^n` leaves**, coupled only by the
bilinear pairing `(i, j) ↦ ij mod 2^n`, whose carries are the sole source of non-tree behaviour. The "2" is the branching
of both trees, and "smooth" is that both trees are complete.

## 79. Dynamics, physics, derivatives, volume: one line each, with the corpus's verdicts `[D]`

- **Dynamics (doubling map).** `μ_{2^n} = T^{−n}(1)` for `T(z) = z²`: the smooth domain is the `n`-th preimage tree of a fixed
  point of the doubling map. The fold is the **transfer operator** `(Lf)(y) = ½Σ_{z²=y} f(z)` (the even part), the Koopman
  operator is `f ↦ f∘T`, and RS is `L`-invariant (degree halves). The fixed sets of the folding dynamics on the finite tree
  are the preimage-closed sets, i.e. **unions of fibres = coset unions = the census structures**. Spread supports are the
  ones that mix (their image fills the quotient), which is §70b's covering-radius no-go in ergodic language (mixing errors
  stop being visible). Corpus: "Shape III" (Ruelle transfer operator of the doubling map, 2026-08-14), 37 notes on the
  doubling map. Verdict there: correlations, i.e. averages, not worst case.
- **Statistical physics.** `log|Bad|` is a zero-temperature entropy, and the census is the entropy of the condensed
  (structured) phase. The answer point is the condensation transition where `log C(N/M + 1, D/M − 1)` crosses
  `log(ε* q)`, a random-energy-model picture (glass = paramagnetic phase, `C(N,e)q^{−(a−1)}`). Corpus:
  `RSB_SIMPLE_GLASSES_STARK_20261026.md` and the REM notes. Verdict: they explain the threshold, not the worst-case bound.
- **Derivatives.** The Euler operator `θ = x·d/dx` is diagonal on monomials (`θx^j = jx^j`), so it is the frequency operator.
  RS and the window are `θ`-invariant. Hasse derivatives give multiplicity codes, which are subspace designs
  (Goyal–Guruswami), but a plain received word carries no derivative data. Jeronimo's "hidden derivatives" interpolate
  them symbolically (fixed slack, non-explicit constants; §76a).
- **Volume.** Mixed volumes (Bernstein–Kushnirenko) give only the trivial count (§48c). The additive-combinatorial volume
  inequalities with **exact** subgroup corrections are Kneser's theorem and its restricted-sumset relatives
  (Dias da Silva–Hamidoune). On the smooth domain the elementary symmetric functions `e_j(E) = Σ_{|S|=j} ζ^{ΣS}` live on the
  **restricted sumsets `j^∧I`** of the exponent set `I ⊂ Z/2^n`. So cancellations are statements about restricted sumsets
  of `I`, whose only periods are the subgroups (`2^v Z/2^n`). Corpus (`DYADIC_QUADRATURE_RIGIDITY_20261113.md` §23):
  the **linear** fold is a change of coordinates and cannot compress (no stabiliser can appear on the codeword side,
  since an interval beats any subgroup). **Stabilisers must live on the error side.** A Kneser/Dyson-type compression of
  the supports was "identified but not constructed".

**The combination worth constructing `[C]`.** Kneser's theorem is the one classical inequality in this list with
**exact** constants and a subgroup correction, and the prize needs exact constants (1.74 bits). Its proof is a
compression (Dyson's e-transform), i.e. a dynamical step that never increases the quantity and terminates at a periodic
(subgroup) configuration. That is the "compression on lines" asked for in §44(b), and the corpus's missing construction.
The elementary form to aim at: a **Dyson transform on pencils of window spectra**, acting on the restricted sumsets of
the error supports' exponents, that does not decrease `|Bad|` and terminates at coset-union supports. Its fixed points
would be the census configurations, and its existence would prove (S).

## 80. The same code in the Euclidean and in the binary world: what changes, and why the cyclic 2-group is optimal `[P]`/`[T]`/`[D]`

**(a) Binary (carry-free) world `[T]`.** Replace `Z/2^n` by `(Z/2)^n`: domains that are additive subgroups of a binary field
(additive FFT, FRI-Binius), and characters `(−1)^{⟨i,j⟩}` (no carries). The fold structure is then a **lattice** of
subgroups (every `F_2`-subspace), not a chain. The number of subgroups of order `2^m` is the Gaussian binomial
`[n, m]_2` (`2^{92.8}` for `n = 20`, `m = 13`), against exactly **1** in the cyclic group. Every structured family of the
census comes with that multiplicity. Census law (§260) with the multiplicity, `N = 2^{20}`, budget `2^{126.857}`:

| rate | `a*` cyclic `μ_{2^{20}}` | `a*` binary `(Z/2)^{20}` |
|---|---|---|
| ½ | 8193 | 32769 |
| ¼ | 8193 | 32769 |
| ⅛ | 8193 | 16385 |
| 1/16 | 4097 | 16385 |

(The cyclic column reproduces the repository's answer points.) In the binary world the structured attacks alone push the
answer point 2 to 3 rungs further from capacity. This matches the known failure of RS on additive subspaces beyond Johnson
(Ben-Sasson–Kopparty–Radhakrishnan, subspace polynomials, i.e. linearized polynomials vanishing on `F_2`-subspaces).
**Among abelian groups of order `2^n`, the cyclic one has the fewest subgroups (one per order). The multiplicative smooth
domain is therefore the least symmetric 2-power FFT domain, and that is why its answer point is closest to capacity.**
This is the sense in which "2" and "smooth" shine: the carries of `Z/2^n` (§78) are exactly what kills the extra
subgroups of `(Z/2)^n`.

**(b) Euclidean world `[D]`.** Over `C` the domain is the regular `N`-gon on the unit circle and the code is the
band-limited trigonometric polynomials (§§73–74). Two things become available:
- *Positivity:* badness of a support is a Cauchy–Schwarz equality (Lagrange identity, §R2): `‖A‖²‖B‖² − |⟨A, B̄⟩|² = 0` for
  the moment vectors. This turns exact coincidences into vanishing of a **sum of squares**, which is rigid (each term
  vanishes);
- *Exact characteristic-0 structure:* the only relation among `2`-power roots of unity is antipodal (§60), and Laurent's
  theorem holds.
So the Euclidean version of the prize (count bad `z ∈ C`) is the characteristic-0 structured statement MBR₀. It should be
provable with real and positive tools (sums of squares, convexity, compressed-sensing-type uniqueness for Fourier on the
`N`-gon), and its answer is the census. What the Euclidean world cannot see is the split prime: positivity has no
analogue at `𝔭`, since `r ≡ 1 mod 4` makes `−1` a square, so isotropic vectors exist (§R2).

**(c) Reading.** The three worlds isolate the three ingredients: binary shows the role of the **subgroup lattice** (chain is
optimal), Euclidean shows the **structured count** (positivity plus cyclotomic rigidity give the census in characteristic
0), and `F_r` adds only the **accidents at a split prime**. The prize is the cyclic-chain census (Euclidean) plus the
statement that the split prime adds nothing exponential (the spread/accident theorem).

## 81. Mass and frequency: the discrete uncertainty principle, its quanta, and the census as Dirac combs `[P]`/`[T]`/`[D]`

**(a) The equivalence `[P]` (classical).** On `Z/N`, `|supp f|·|supp f̂| ≥ N` (Donoho–Stark), with equality exactly for
modulated translates of subgroup indicators, the Dirac combs. Mass (time support) `M` corresponds to frequency
`N/M`, and `N` plays the role of Planck's constant. On `Z/2^n` the subgroups form a chain, so the allowed equality
"states" are quantized at the dyadic scales `M = 2^m`. Check: all indicator sets of sizes 1, 2, 4, 8 in `Z/16`
(14 826 sets): no violation, 30 equality cases, **all 30 cosets of subgroups**.

**(b) The window is quantized into channels `[P]`.** A polyphase component `x^c g(x^M)` has spectrum on the frequency coset
`c + M·Z/N`. The window `W` (an interval of length `D`) meets each such frequency coset in `D/M` consecutive points. So at
scale `M` the frequency budget `D` splits into `M` **channels** of `D/M` quanta each, and the time mass splits into `N/M`
fibres. A bad configuration that lives in **one channel** (polyphase rank one, §58) is an RS problem on the quotient with
`D/M` quanta and `N/M` cells. Its count is a binomial: choose which `D/M − 1` cells carry mass. That is the census
`C(N/M (+1), D/M − 1)`. The `+1` is the ramified cell (§72).

**(c) The answer point as a quantum condition `[D]`.** The excess `a` is the frequency slack. A zero-cost configuration at
scale `M` needs the slack per channel `⌈a/M⌉ ≤ 2` (§260), i.e. `a ≤ 2M`. So only the dyadic levels matter, and the answer
point sits one quantum above a level: `a* − 1 = 2M*` with `M*` the largest scale whose channel entropy
`log C(N/M*, D/M* − 2)` exceeds the budget. Below that point the adversary places the error's mass as a Dirac comb at a
coarse scale (few cells, cheap in frequency). Above it, every comb is too fine to carry enough entropy. **The census law
is the statement that the adversary's best strategy saturates the uncertainty principle at one dyadic scale.**

**(d) What the analogy predicts for the open part `[C]`.** Spread errors are far from every Dirac comb at every scale: their
mass-times-frequency product is far above `N`, like "thermal" states as opposed to quantized eigenstates. The spread
theorem (S) becomes: **states far from saturating the uncertainty principle at every scale cannot be bad on many
challenges of one line.** That is the stability version of the discrete uncertainty principle on `Z/2^n` (near-equality
implies near-coset), applied to pencils. Stability results for the discrete uncertainty principle on cyclic groups
(near-extremizers are near Dirac combs) are the precise literature to bring in. On `Z/2^n` the chain of subgroups makes
the near-extremizers unique up to scale and translation, which is the setting where such stability should be strongest.

## 82. One object for the whole prize: the integral incidence scheme, its generic fibre and its bad primes `[P]`/`[D]`/`[C]`

**(a) The object `[P]`.** Over `Z[ζ_N]` let `U ⊂ P^{D−1}` be the torsion secant arrangement. The Galois group permutes the
points of `μ_N`, and hence the planes `Π_E`, so `U` is Galois-stable and descends to `Q`. Let `𝒰` be its closure over
`Spec Z`. Let
`𝒵 = {(ℓ, z) ∈ G(2, D) × P^1 : ℓ(z) ∈ 𝒰} → G(2, D)`,
over `Spec Z`, and let `𝒢 ⊂ G(2, D)` be the open complement of the closed CA locus (lines lying in a component of `𝒰`). For a
line `ℓ` over any field `K`, `|Bad(ℓ)| = #(𝒵_ℓ)(K)`, the number of `K`-points of a finite fibre. **The whole prize is one
statement about one integral scheme:**
`max_{ℓ ∈ 𝒢(F_r)} #𝒵_ℓ(F_r) ≤ ε* r`.

**(b) Generic flatness ties every prime to characteristic 0 `[P]`.** The number of geometric points in the fibres of a
quasi-finite morphism of finite type is a constructible function on the base. Stratify `𝒢` into locally closed pieces over
which `𝒵 → 𝒢` is finite flat. By generic flatness over `Spec Z` (noetherian base) there is a nonzero integer `Δ_N` such
that over `Spec Z[1/Δ_N]` the stratification and the fibre degrees commute with base change. Hence, for every prime
`p ∤ Δ_N` with `N | p − 1`,
**`max_{ℓ ∈ 𝒢(F̄_p)} #𝒵_ℓ(F̄_p) = max_{ℓ ∈ 𝒢(Q̄)} #𝒵_ℓ(Q̄) =: λ_0(N, k, e)`,**
the characteristic-0 maximum. Rational lines give at most this.

**(c) The prize as two properties of one scheme `[D]`.**
> **Prize ⟸ (i) `λ_0(N, k, e) ≤ ε* r` and (ii) `r ∤ Δ_N`.**
(i) is the generic fibre: the characteristic-0 maximum. By §§47–60 it is the census `C(N/M + 1, D/M − 1)` (MBR₀: the only
relation is the fold, ramification gives the `+1`). (ii) is the reduction: `r` is a prime of good reduction for the
flattening stratification. These are not a split into "symmetry" and "prime" with different tools. They are the generic
and special fibres of the same `𝒵`. Every accident found in this note (the small-prime accidents of §§45, 64, 66) is a
prime divisor of `Δ_N` (or of its analogue at smaller `N`). Every structured family is a stratum of the generic fibre.

**(d) What makes (ii) checkable in principle, and the role of the fold `[C]`.** `Δ_N` is ineffective as given. Arithmetic
Bézout (Philippon; Bost–Gillet–Soulé) bounds the height of elimination ideals, hence `log|Δ_N|`, by degree times height of
the defining equations. For `𝒰` this is astronomically large (degrees `~ C(N, e)`), so "every prime above `exp(h)` is
good" is useless directly. The fold changes this: polyphase descent (§§23, 47, 67) decomposes `𝒵` along the tower, and the
flattening of the structured strata happens at the **quotient** levels, where the relevant integers live in
`Z[ζ_{N/M}]` of degree `N/(2M) = 64` at the binding scale (§61). So `Δ_N` should factor as a product over the tower of
discriminants of much smaller schemes: **`Δ_N = Π_{levels} Δ^{(j)}`**, with the binding factor certifiable by a lattice
(SVP) computation of the (★′) kind. The non-descending (spread) part of `𝒵` has no such factorization; its discriminant is
the one top-level integer the prize must show `r` does not divide.

**(e) Why this is the right unification.** It needs no assumption about which configurations are "symmetric". Generic
flatness is a theorem for any scheme. The census is the generic degree, and the prime enters only as "good reduction". The
prize is then: **the BLS12-381 prime is a prime of good reduction for the incidence scheme of the torsion secant
arrangement, whose generic fibre degree is the census.** The question is no longer how to bound coincidences at a split
prime by hand. It is to bound the bad-reduction locus of one explicit integral scheme, using its fold-tower decomposition.
That is the standard shape of arithmetic-geometry arguments (effective good reduction via heights and decomposition),
and the smooth domain is what makes the decomposition exist.

## 83. Ideals and coprimality: the prize as good reduction of one ideal, and the Galois group as a 2-group `[P]`/`[D]`/`[C]`

**(a) The ideal `[P]`.** `I_U = ∩_E I(Π_E) ⊂ Z[s_1, …, s_D]` (after Galois descent, §82a): a radical ideal whose associated primes are
the linear primes `I(Π_E)`, with symbolic powers `I_U^{(m)} = ∩_E I(Π_E)^m` (§§40, 261). Its Hilbert functions over `Q` and over
`F_p` agree for all `p` outside a finite set (the primes where the reduction of a Gröbner basis changes). Call these the
**bad primes of `I_U`**. They divide the `Δ_N` of §82 (a Hilbert-function jump changes the base locus, hence the fibre
counts). In ideal language:
> **Prize ⟸ (i) the characteristic-0 base locus of `I_U^{(m)}` in degree `d` contains no non-CA line with more than
> `ε* r` points, and (ii) `gcd(r, Δ_N) = 1`.**
Statement (ii) is a coprimality statement: one 255-bit prime against one integer.

**(b) The Galois group is a 2-group, and the bad primes come in tower-shaped orbits `[P]`.**
`Gal(Q(ζ_{2^n})/Q) ≅ (Z/2^n)^× ≅ Z/2 × Z/2^{n−2}` (generated by `−1` and `5`). Its subgroups correspond to the subfields of the
tower: `Q(ζ_{2^j})`, the real subfields `Q(ζ_{2^j} + ζ_{2^j}^{−1})`, and `Q(ζ_{2^j} − ζ_{2^j}^{−1})`. A split prime `r`
(`r ≡ 1 mod 2^n`) has `2^{n−1}` conjugate primes above it, permuted simply transitively. An accidental vanishing
`α ∈ 𝔭` whose defining integer lies in a subfield `K` constrains only `𝔭 ∩ K`. So the accident set of a configuration is
a union of cosets of `Gal(Q(ζ_N)/K)`, of 2-power size. **The coprimality question decomposes along the same tower as
the fold:** `Δ_N = Π_j Δ^{(j)}` with `Δ^{(j)}` built from integers of `Q(ζ_{2^j})` (§82d), and `gcd(r, Δ^{(j)}) = 1` is a
statement in a field of degree `2^{j−1}`.

**(c) Near-primes and coprimes `[D]`.**
- *Coprime multipliers* (odd `t`) are the Galois group and the isometries of the 2-adic tree (§78a). Averaging over them
  gives only `log r` (§38c, §61a), because the conjugates of one split prime are as good as each other.
- *"Near" primes.* A prime `p` divides `Δ^{(j)}` only if `p | N_{Q(ζ_{2^j})/Q}(α)` for some configuration integer `α`. For
  `p` of residue degree `f` in `Q(ζ_{2^j})` (`f` = order of `p mod 2^j`), `p^f` divides the norm. So **primes with small
  residue degree at level `j` (`p ≡ ±1 mod 2^j`) are the only cheap ones.** The prize prime has `r ≡ 1 (mod 2^{32})`, so it is
  "split at every level". This is necessary for the FFT, and it is also the most permissive case for accidents (degree 1 at
  every level). A prime inert at the top levels (as in Circle STARKs over `p ≡ 3 mod 4`) would pay `p^f` per accident.
  That is the precise sense in which the split prime is the hard case (§§64, 76).
- *Observed accidental primes* at small `N` (§§45, 64, 66): `17, 97, 193, 353, 449` (and none at `257, 577, 641, 769, 1153,
  7681, 12289, 40961, 65537` for the tested shapes). `v_2(p − 1)` does not separate them. They behave as divisors of
  specific norms, as (a) predicts.

**(d) The test this suggests `[C]`.** At `N = 16`, compute the bad primes of `I_U` (or of `𝒵`) directly: a Gröbner basis
over `Q`, and the primes dividing leading coefficients or the denominators of the reduction. Check that (1) the accidental
primes of the censuses are exactly its prime divisors, and (2) they factor through the subfields of the tower, i.e. each
accident integer lives in `Q(ζ_{2^j})` for the level `j` at which the fold sees it. Confirming (2) at small `N` is the
evidence that `Δ_N` factors along the fold, which is what makes the coprimality statement checkable at the prize.

## 84. Test of §83(d): bad primes are norm divisors, and a prediction confirmed `[T]` (round note §263, `o026zzzg`)

For fibre-size-2 pencils on `μ_16` the defining integers are the Frégier concurrency determinants `α ∈ Z[ζ_16]`. The split
primes dividing some `N(α)` are exactly `{17, 97, 113, 193}`. The census has accidents exactly at `97, 113, 193` among 15
split primes up to 65537, and `113`, absent from §45's list, was **predicted and then confirmed**. So at this stratum the
`Δ` of §82 is, up to small primes, the product of these norms. That shows directly the mechanism of §§82–83: the prime
enters only through good reduction of explicit cyclotomic integers attached to the structure. The next step of the same
kind is `L = 3` (accidents at 353, 449): the defining integers are `2 × 2` minors of the fibre-incidence curve, whose norms
should have exactly those split divisors, plus the small primes.

## 85. Spread configurations: where they live in the tower, the glass law for their accidents, and the limit of additive genericity `[P]`/`[T]`/`[D]`

**(a) Accident integers live at the top of the tower `[T]`** (`badprimes/involution_levels.py`). For fibre-size-2 pencils on
`μ_16`, the Frégier integers `α` whose norms carry the split primes 97, 113, 193 all lie in `Q(ζ_16)` itself (not in
`ζ^s·Q(ζ_8)`): 576, 384 and 48 configurations respectively. Their configurations have no antipodal pair, except 48 at
`p = 97` with one. Only the tiny prime 17 picks up level-3 integers (24 of 10 872). **Accidents are carried by spread
configurations whose defining integers live at the top level. They do not factor down the fold.** This corrects the hope in
§82(d) and agrees with §61: fold-structured integers sit at the quotient level, accidents do not.

**(b) The glass law for higher-order-MDS accidents `[P]` + `[T]`.** For a triple of `e`-supports with `D < 3e ≤ 2D`, an MDS(3)
defect is `rank M < 3e` for the `2D × 3e` matrix `M = [[B_1, −B_2, 0], [B_1, 0, −B_3]]`. The locus of `2D × 3e` matrices of rank
`≤ 3e − 1` has codimension `2D − 3e + 1`. So a configuration with no characteristic-0 defect becomes defective mod `p`
with "probability" `≈ c·p^{−(2D − 3e + 1)}`, and at `D = 5`, `e = 3` that is **`p^{−2}`**. Exhaustive at `N = 16` (all 1.8M
rotation-representative triples; every triple contains an antipodal pair, so all are "fold"): 36 characteristic-0 defects,
and 54, 90, 36 accidental defects at `p = 97, 113, 193`. Sampled at `N = 32` (400 000 triples, 241 708 pair-free and
reflection-free, i.e. "other"): **no characteristic-0 defect in either class**, and accidental defects
`35, 11, 6` at `p = 97, 193, 257` (fold/other: `10/25, 5/6, 4/2`). With `c = 35·97²/4·10^5 = 0.82`, the `p^{−2}` law predicts
`8.8` and `5.0` at 193 and 257 (observed 11 and 6). **Accidents fall on both classes at the glass rate with exponent
equal to the codimension. The split prime acts on additively generic configurations exactly as on random ones.** Later
primes at `N = 32`: `p = 353: 2`, `449: 3`, `577: 1`, `641: 1`, `769: 0` (predicted `2.6, 1.6, 1.0, 0.8, 0.55`).

**Exhaustive `N = 16`, all primes:** accidental defects `54, 90, 36, 0, 18, 18` at `p = 97, 113, 193, 257, 353, 449`. This is
**not monotone in `p`**: zero at 257, then 18 at 353 and 449. These are exactly the accidental primes of the pencil
censuses (§263: 97, 113, 193; §45 L = 3: 353, 449). With a finite, exhaustive set of configurations the accidental primes
are the divisors of a finite set of norms (the §263 mechanism): lumpy, prime-specific, and absent at primes that divide
none of them. The `p^{−2}` law at `N = 32` is the same mechanism averaged over a much larger, sampled family. **Both
readings agree: accidents occur exactly at divisors of the defining norms. On average over primes those divisors occur at
the glass rate `p^{−codim}`.**

**(c) The limit of "additive genericity" at the prize scale `[P]`.** For a support `E` with `|E| = e ≈ N/2`, the twofold sumset
`E + E` is all of `Z/N` when `e > N/2` (pigeonhole: `E` and `g − E` meet for every `g`). For `e` slightly below `N/2`, Kneser's
theorem gives `|E + E| ≥ 2|E| − |H|` with `H` the stabiliser of `E + E`, so `E + E` is nearly everything unless `E` is close to a
union of cosets of a subgroup, which is the structured case. So every determinant built from prize-sized supports has an enormously coincident multiset of
exponent sums. **No prize-sized support is additively generic in the naive sense.** Additive genericity is meaningful only
for bounded-size subconfigurations (as in (b)), where it predicts glass behaviour exactly. For the prize, the right notion
cannot be "no coincidences". It must be "**no cancelling pattern**", i.e. the determinant itself is nonzero, which is
circular as a definition. So the higher-order-MDS bridge (§84 reply: "spread ⟹ generic ⟹ BGM-type capacity") works
**locally** (bounded `ℓ`, bounded configurations) and gives the glass law, but it does not by itself reach prize-sized
supports.

**(d) What the derivations together say `[D]`.** At every testable level the prime behaves in one of two ways:
- *low-height structure* (short relations, fibre size 2, small periodic minors): no accidents above a small threshold (norms
  are small; §§45, 66, 263);
- *higher-height or spread structure* (fibre size 3, MDS(3) on generic triples): glass accidents at rate
  `p^{−codim}` (§45 L = 3, (b) here).
Neither produces anything exponential. The prize at its true scale needs the line-level version: the number of supports
that one adversarial line can make simultaneously accidental is controlled by the same codimension count, uniformly. That
is the (S)/(BLS) statement once more, now with its local behaviour (glass at rate `p^{−codim}`) confirmed.

## 86. The norm-divisor framework at the line level: the exact counting identity, and the saving it needs `[P]`/`[D]`/`[C]`

The framework that fits every computation so far (§§45, 64, 66, 84, 85): **an accident at `𝔭` is `α_c ∈ 𝔭` for an explicit
integer `α_c ∈ Z[ζ_N]` attached to a configuration `c`. Over a fixed finite family the bad primes are the divisors of
`Π N(α_c)` (lumpy). Over large families, at a fixed prime, the accident count is `≈ |family|·r^{−codim}` (glass).** Here
is that framework at the line level.

**(a) Counting identity `[P]`.** By elimination (§49), a non-CA line `ℓ` over `F_r` with `|Bad(ℓ)| = B` yields a family
`𝓕 = (E_1, …, E_B)` of supports with a common rational line, and `𝓕` has Schubert excess `j(𝓕) ≥ B(a − 1) − 2(D − 2)`.
Excess in characteristic 0 is structure (the census strata). The rest is excess at `𝔭` only, i.e. every maximal minor of
the stacked excess matrix lies in `𝔭`: `α_{𝓕, i} ∈ 𝔭` for all `i`. Writing `Acc_B(r)` for the number of families of size `B`
whose excess is accidental at `𝔭`, the moment identity (§37) gives, for `k > T_0`,
`Σ_ℓ |BadSupp(ℓ)|^k ≤ (structured families) + Acc_k(r)·r^{O(1)}`.
So the prize at the line level is exactly **`Acc_k(r) ≲ B^k` for some `k > T_0`**: few accidental excess families.

**(b) Acc as an exponential sum `[P]`.** For one condition, `#{c : α_c ≡ 0 (𝔭)} = (1/r) Σ_c Σ_{λ ∈ F_r} ψ(λ·α_c(ω))`
`= |𝓒|/r + (1/r) Σ_{λ ≠ 0} S(λ)`, with `S(λ) = Σ_{c ∈ 𝓒} ψ(λ α_c(ω))`. With `j` independent conditions (codimension `j`):
`Acc = |𝓒|·r^{−j} + (error from sums over λ ∈ F_r^j ∖ 0)`. The configurations `c` range over tuples of points of the subgroup
`μ_N`, and `α_c(ω)` is a polynomial in those points. So the error terms are **multivariable exponential sums over a
multiplicative subgroup of size `N = r^{δ}`** (`δ = 20/255 ≈ 0.078` at the prize).

**(c) The saving required, and what is known `[D]`.** For the main term to dominate one needs, for every `λ ≠ 0`,
`|S(λ)| ≤ |𝓒|·r^{−j}·(budget slack)`, i.e. a saving of about `r^{j}` in a sum of `|𝓒|` terms. Known bounds over small
subgroups (Bourgain–Glibichuk–Konyagin; Bourgain's multilinear sum-product estimates; the corpus's (EQ) for sparse odd
polynomials on `μ_{2^K}`) give a saving `r^{−ε(δ)}` with **a fixed small `ε`**, not growing with the number of variables. At
the line level `|𝓒| ≈ C(N, e)^k` and `j ≈ k(a − 1)`, so the needed saving `r^{k(a−1)}` exceeds any `r^{−ε}`. This is the
`√q` wall (§21) seen in the norm-divisor language. **The framework explains all local data, and it shows precisely why
the line level is out of reach of current exponential-sum technology: the saving must be per condition, while known
saving is per sum.**

**(d) What would suffice, stated in this framework `[C]`.** *Independence of accidents:* for families built from the bad
supports of one line, the `j` conditions `α_{𝓕,i} ∈ 𝔭` behave as independent (each saves `r`) except on structured
subfamilies. The local evidence for this is §85(b) (codim-2 conditions saving `p^2` on generic triples at the exact
rate). The prize needs it for `j ≈ k(a−1)` conditions at once. In exponential-sum language that is **square-root-type
cancellation per variable in multivariable sums over a `2`-power subgroup**, an "independence of the points of `μ_N` at a
split prime" statement. It is plausible and consistent with every test, but it is beyond current theorems for subgroups of
size `r^{0.078}`.

## 87. Do the session's frameworks supply per-variable cancellation over `μ_{2^n}`? A survey, one exact mechanism, and the inverse form `[P]`/`[D]`/`[C]`

The analytic statement needed (§86d): for families built from one line's bad supports, the `j` accident conditions save `r`
each, except on structured subfamilies. That is square-root-type cancellation **per variable** in multivariable sums over
the subgroup `G = μ_N` (`N = r^{0.078}`) at a split prime.

**(a) What each framework gives `[D]`.**
- *Weil–Deligne.* Square-root cancellation per variable, but for variables ranging over **all of** `F_r` (or a variety).
  Restricting to `G` through the power map `y ↦ y^{(r−1)/N}` raises the degree to `(r − 1)/N ≫ √r`, so the bound is void.
  This is why small subgroups need sum-product methods.
- *Bourgain–Glibichuk–Konyagin / multilinear sum-product.* Saving `r^{−ε(δ)}` per sum for `|G| ≥ r^δ`, with `ε` not growing
  with the number of variables.
- *Stepanov / Corvaja–Zannier (§45).* Point counts on curves in `G × G`: `≤ c·N^{2/3}`, a saving of `N^{1/3}`, not `r`, per
  equation, and only at bounded degree.
- *Lang–Weil over lines (§38d).* Exactly `r^{−1}` per condition, but for the average over lines, not the worst line.
- *Lattices / norms (§§61, 263).* Exact for finite families, by certificate. Not uniform.
- *2-adic Chebotarev, Galois averaging (§§64, 38c).* Characteristic 0 only, or `log r`.

**(b) One exact mechanism for per-variable saving `[P]`.** Per-variable saving holds whenever the phase **separates**:
`Σ_{x_1, …, x_m ∈ G} ψ(Σ_i f_i(x_i)) = Π_i Σ_{x ∈ G} ψ(f_i(x))`, so each factor's `r^{−ε}` multiplies, giving `r^{−εm}`. The
locator gives a multiplicative separation: `Λ_E(β) = Π_{x∈E}(β − x)`, so **multiplicative** characters of locator values
factor over the points of `E`:
`Σ_{E ⊂ G, |E| = e} χ(Λ_E(β_1)/Λ_E(β_2)) = e_e(t_x : x ∈ G)`, with `t_x = χ((β_1 − x)/(β_2 − x))`,
an elementary symmetric function of **per-point** character values. In the geometric-teeth case (§57b: window
functionals are evaluations `W ↦ W(β)`) the challenge of a base set is a ratio of two locator values, so its collision
statistics are exactly such multiplicative sums, and they inherit per-point cancellation from the single-variable sums
`Σ_{x∈G} χ((β_1 − x)/(β_2 − x))`.

**(c) Why the general case does not separate, and the inverse form `[C]`.** A general window functional is a linear
combination of evaluations (Lagrange): `L(Λ_E) = Σ_i c_i Λ_E(β_i) = Σ_i c_i Π_{x∈E}(β_i − x)`, a **sum of products**. Its
additive character is neither separable additively nor multiplicatively. That is the sum-product situation, where per-variable
cancellation is not a theorem. It also cannot hold uniformly: the fold families (the census) are exactly where it fails.
So the needed statement is an **inverse theorem**:
> *For `Φ(E) = Σ_i c_i Π_{x∈E}(β_i − x)` over subsets `E` of `μ_{2^n}`: either the multivariable sum `Σ_E ψ(λΦ(E))`
> cancels per variable, or the family of `E` carrying the mass is near a union of cosets of a subgroup (a fold).*
This is the Bourgain–Katz–Tao inverse sum-product principle (additive coincidences among products force multiplicative
structure), specialised to the 2-power chain, where "multiplicative structure" can only mean the subgroups `μ_{2^m}`. It is
(S) in analytic form. None of the session's frameworks proves it. (a) shows which part each supplies: Weil gives the
per-variable shape without the subgroup, Bourgain gives the subgroup without per-variable growth, and (b) gives both only
when the phase separates.

## 88. Fibre size 3: the second confirmed prediction (round note §264, `o026zzzh`) `[T]`

Norm side (all 1.8M triples): confirmed bad split primes `{17, 97, 113, 193, 337, 353, 449}`, accident integers at the top
level for `p ≥ 97`. Census side: accidents exactly at `97, 113, 193, 337, 353, 449`, none at 241, 401, 433 and the larger
tested primes. **113 and 337 predicted, then confirmed.** Together with §84 (fibre size 2, prime 113 predicted) the
norm-divisor framework has now made three correct out-of-sample predictions. Its structural content is that accidents
sit at the top of the tower in spread configurations (§85a), which is exactly the place (S) concerns.

## 89. The missing statement in four languages, and the intuition for the technique `[D]`/`[C]`

The missing statement (S), in its sharpest form (§§68, 86–87): *one line over `F_r` cannot carry exponentially many bad
supports beyond the free dimension count, except through fold (coset) structure.*

**(a) Algebraic: effective Manin–Mumford mod `p` for 2-power torsion, with counting.** Let `X_𝓕 ⊂ G_m^{eB}` be the excess
locus of a family (all excess minors vanish, §49). Its `μ_N`-points over `C` lie on torsion cosets (Laurent): the census.
Over `F_r` the statement is
`#(X ∩ μ_N^{eB})(F_r) ≤ #(torsion-coset part) + (small)`:
torsion points of a fixed integral variety, reduced at a split prime, gain few new points off the torsion cosets. This is
Corvaja–Zannier's theorem (§45), needed in high dimension and degree, with a count instead of finiteness.

**(b) Geometric: localization.** In `P^{D−1}`, a line meeting the torsion secant arrangement in more than
`T_0 + C(N/M + 1, D/M − 1)` points lies close to a fixed locus of a subgroup `μ_M`. Equivalently, its polyphase tensor has
low rank (§68). Richness can only be inherited from the descended arrangement.

**(c) Graph / rigidity: stresses come from gains.** View a family of supports sharing a line as a framework whose bars are
the Schubert conditions. Excess is a **self-stress** (§55). Over `C`, every self-stress on `μ_{2^n}` is induced by a
balanced cycle of the quotient **gain graph** (gains in `Z/2^n`, balanced meaning trivial net gain: a coset relation). The
missing statement: **over `F_r` the self-stress space of any one line's framework is spanned by gain-balanced cycles plus
at most a small number of extra (accidental) stresses.**

**(d) Matroid: reduction is nearly an isomorphism.** Let `M_0` be the Schubert matroid of the supports over `Q(ζ_N)` and
`M_r` its reduction mod `𝔭`. Reduction is a **weak map** (`M_r` has every dependency of `M_0`, and possibly more). The
missing statement: **restricted to the supports of any one line, `M_0 → M_r` creates few new circuits**, polynomially many
against `C(N, e)` candidates. The norm-divisor data (§§84–88) say each new circuit costs a prime divisor of an explicit
norm. The question is whether one line can buy many at the same prime.

**(e) The intuition for the technique: density increment along the subgroup chain.** The standard way to prove "either
pseudorandom or structured" with sharp constants is an **increment argument** (Roth / Meshulam / Green–Tao):
1. *Pseudorandom case:* if the bad supports of the line do not correlate with any coset structure, the per-variable
   cancellation of §87 holds and the count is glass (below `T_0` plus `poly`).
2. *Structured case:* otherwise they correlate with cosets of some `μ_M`. Pass to the quotient (fold, polyphase descent,
   which is lossless on foldable supports, §47) and repeat.
3. *Termination:* `Z/2^n` has a **chain** of subgroups, so there is exactly one candidate structure per scale, and the
   iteration stops after at most `n = 20` steps. The losses are additive over at most 20 steps, not multiplicative over
   an unbounded number of choices. That is why the smooth domain is where such an argument can have sharp constants: in
   `(Z/2)^n` every step would choose among `[n, m]_2` subgroups (§80).
The one missing ingredient is the step "no cancellation ⇒ correlation with a coset" at a fixed split prime: a
Balog–Szemerédi–Gowers / Bourgain–Katz–Tao inverse theorem for sums of products over subsets of `μ_{2^n}`, with the
2-power chain as its only possible structure. Everything else in the increment loop (descent, base case, counting) is
already proved in this note.

## 90. The missing ingredient, and what the smooth domain supplies: the fold turns spread supports into a sign cube, and the moment curve is Halász's non-degenerate configuration `[P]`/`[D]`/`[C]`

**(a) The fold produces a Boolean cube `[P]`.** Fold once (`y = x²`). A support `E` is its image `π(E)` (the doubles and the
fibres of the singles) together with a **sign** per single fibre (which of `x, −x` carries the error):
`E = E_ε`, `ε ∈ {±1}^{n_1}`. With `h_x = h^+_x + h^−_x` split into even and odd syndrome coordinates, `h_{−x} = h^+_x − h^−_x`,
so the syndrome contributed by a single is `h^+_x + ε·h^−_x`, **linear in the sign**. The fold sees `π(E)` (§§47, 54). What it
cannot see (§70b) is exactly the sign vector. **Spread supports are the ones whose information is almost entirely in
the sign cube `{±1}^{n_1}`, `n_1 ≥ a`.** The missing ingredient is an anti-concentration theorem on this cube.

**(b) Halász over `F_p` is the shape of the tool `[D]`** (corpus `lit_sweep10_Littlewood_Offord_signlayer.md`:
Ferber–Jain–Luh–Samotij, J. LMS 103 (2021), Thm 1.4). For `Σ_i ε_i v_i` with `v_i ∈ F_p^d`, the concentration is bounded by
`p^{−d}` plus an error controlled by `R_k`, the number of signed relations `±v_{i_1} ± … ± v_{i_{2k}} = 0`. Non-degeneracy (no
hyperplane contains many `v_i`, and few nontrivial short relations) is what makes the error small. In dimension 1 with
roots of unity as coefficients (the corpus's case), nontrivial short relations exist from length about `s(𝔭) ≈ 15`
(§49c), so the error stops near `1/p`.

**(c) What the smooth domain supplies `[P]`.** In our cube the coefficient vectors are **moment-curve vectors** (the odd parts
`h^−_x ∈ F^{⌈D/2⌉}`, together with the even parts). Two facts:
- *Halász's hyperplane condition holds as strongly as possible.* Any hyperplane contains at most `d − 1` moment-curve
  points (MDS). The moment curve is the extremally non-degenerate configuration for Halász's theorem.
- *Short relations are excluded over every field, not only in characteristic 0.* A signed relation `Σ ±h_{x_i} = 0` with at
  most `d` terms is impossible because any `d` moment-curve points are independent. So `R_k` is trivial for `2k ≤ d`,
  **exactly and at every prime**, with no accident and no sparsity assumption. For scalar coefficients this length was
  `s(𝔭) ≈ 15`. For vector coefficients it is `d ≈ a`, about 8192 at the prize.
`[C]` Assuming a `d`-dimensional `F_p` version of Halász's bound (Ferber–Jain–Luh–Samotij prove the scalar case), the smooth
domain plus RS would then give, for linear sign forms, concentration at most `p^{−d} + O((k/n_1)^{k})` with `k ≈ d/2`, i.e.
about `2^{−7·4096}` at the prize scale (`n_1 ≈ 2^{19}`), uniformly in the prime.

**(d) Why this is not yet the theorem `[C]`.**
- The bad condition is not a linear form in the signs. It is a rank condition (`s(z) ∈ span{h_{ε_i x_i}}` with free error
  values), i.e. **singularity of a matrix whose columns are sign-perturbed moment-curve vectors**. The right tool is a
  Littlewood–Offord theory for determinants: singularity probabilities of random-sign structured matrices over `F_p`.
  Over `F_p` that literature (Maples; Nguyen–Wood on cokernels of random integral matrices) is for independent entries,
  not for the structured "random signs on a Vandermonde" ensemble. It is closest to random partial Fourier matrices in
  compressed sensing, but over a finite field.
- Quantitatively, the requirement is concentration about `2^{−(log₂C(N,e) − 127)} ≈ 2^{−1.05·10^6}` per sign fibre. The
  Halász error with relation-freeness up to length `d` gives about `2^{−2.9·10^4}`. Beyond length `d`, signed relations
  among moment-curve points are not excluded by MDS. They are excluded only heuristically, up to a length of about `32d`,
  where the count of `±1` combinations reaches `p^d`. That gives about `2^{−2.6·10^5}`, still short of the requirement by a
  factor of 4 in the exponent.

**(e) The precise form of the missing ingredient.** *A Halász-type bound for the singularity of sign-perturbed moment-curve
matrices over `F_p`, whose error is governed by signed relations among moment-curve points, which MDS excludes up to
length `d` at every prime.* The smooth domain supplies three of its four inputs: the sign cube (from the fold), the extremal
non-degeneracy (the moment curve), and the exact absence of short relations at every prime (MDS). What remains is the
determinantal Halász theorem itself, at a strength reaching `2^{−10^6}`.

## 91. Toward the determinantal Halász theorem: three exact reductions, and the conclusion that it *is* the spread problem `[P]`/`[D]`

Notation of §90: image data fixed (doubles `D_2`, single fibres `S`, `|S| = n_1`), signs `ε ∈ {±1}^{S}`,
`E_ε = (doubles) ∪ {ε_y x_y}`.

**(a) Walsh–Hankel reduction `[P]`.** With `m_t = Σ_x w(x) Λ_{D_2}(x) x^t` (moments of the word against the doubles' locator),
`c_r(ε) = Σ_{j=0}^{n_1} (−1)^j m_{r + n_1 − j}·e_j(ε ⊙ x_S)`, `r = 1, …, a`,
where `e_j(ε ⊙ x_S)` are the elementary symmetric functions of the **signed points**, i.e. the coefficients of
`P_ε(t) = Π_{y∈S}(t − ε_y x_y)`. (Checked exactly at `N = 32`, 5 random cases, `r = 1..3`.) So **`E_ε` is bad iff the signed
locator `P_ε` lies in the kernel of the line's Hankel pencil built from the moments `m(z)`.** The problem reproduces itself
on the sign cube: points `P_ε` (`2^{n_1}` of them, the images of `{±x_y}^S` under the multiplication map `(P^1)^{n_1} → P^{n_1}`)
against a scroll of codimension `a − 1`. Each `e_j` is a homogeneous multilinear form of degree `j` in `ε`, so the conditions
are multilinear of degree up to `n_1`, not linear. That is why linear Littlewood–Offord/Halász does not apply directly.

**(b) Grid bound, and its limit `[P]`.** Pull the scroll back along the finite multiplication map. The sign cube is the grid
`Π_y {x_y, −x_y} ⊂ (P^1)^{n_1}`, two points per factor. The Schwartz–Zippel bound for grids on a subvariety of codimension
`c` gives `#bad ε ≤ (degree factor)·2^{n_1 − c}`. **Each condition saves the grid size, 2, not `p`.** More generally, folding
at scale `M` makes the per-fibre grid the choices inside a coset, at most `M` (or `C(M, ·)`) options, so **any argument that
uses only the product (grid) structure of support choices saves at most the fibre size per condition (at most `N`), never
the field size.** Saving `p` per condition must use the field arithmetic, i.e. Fourier/anti-concentration over `F_p`.

**(c) The Fourier (Halász) linearization, and what it returns `[P]`.** Make the error values free: `E_ε` is bad at `s` iff some
`c = (c^+, c^−) ∈ F^{2n_1}` with `c^−_y = ε_y c^+_y` solves `Hc = s` (`H` = even/odd syndrome columns). The union over `ε` of
these coordinate subspaces is the **sign quadric** `Q = ∩_y {(c^−_y)² = (c^+_y)²}`. Its Fourier transform factorizes exactly.
For the dual variable `η ∈ F^{D'}`, read as a polynomial `η(t)`,
`#{c ∈ Q : Hc = s} = p^{−D'} Σ_η ψ(−⟨η, s⟩) Π_{y∈S}(p·ν_y(η) − 1)`, where `ν_y(η) = #{zeros of η among x_y, −x_y}`.
So "Halász relations" are **dual polynomials vanishing at one point of many single fibres**, and MDS caps their number at
`deg η ≤ D'` (any `D'` moment points independent). Expanding the product, the identity becomes the inclusion–exclusion
`#{c ∈ Q : Hc = s} = Σ_{A} (−1)^{n_1 − |A|}·[s ∈ span{h_x : x ∈ A}]`
over partial choices `A` (at most one point per single fibre, `|A| ≤ n_1 < D' = n_1 + a`). That is the Möbius function of
the face lattice of the cube, applied to the **same** incidence question for smaller supports. The trivial bound on the
`η ≠ 0` part is `5^{n_1}` against a main term of `2^{n_1}p^{−a}`, which is too weak by exactly the cancellation that would
have to be proved.

**(d) Conclusion `[D]`.** The determinantal Halász theorem for this ensemble is not a separate ingredient. Through (a)–(c) it
is **equivalent to the spread problem itself, transported to the sign cube one level down**. Equivalently, it is
2-list-recovery badness for the folded (2-interleaved) code: each fibre offers two candidate agreements, and the codeword
must use one per single fibre. What the smooth domain contributes is genuine but partial:
- the cube structure (fold);
- non-degeneracy (moment curve);
- the exact cap on relations (MDS caps the number of fibres any dual polynomial can hit).
Halász's linear theorem closes the layers where the condition is **linear** in the signs: one-tooth windows, the corpus's
subset-sum law, with the `F_p` bound of Ferber–Jain–Luh–Samotij. For the general multilinear (rank) condition, the needed
cancellation in `Σ_{η≠0}` is the original difficulty. The honest status: **the missing ingredient is now stated in
its most concrete form (the `η`-sum of (c)), and no known theorem supplies its cancellation.**

## 92. Smooth is the key: the tower is quadratic, quadratic sums are exactly evaluable, and the split prime makes every step a Kloosterman sum `[P]`/`[T]`/`[C]`

**(a) Where the smooth structure sits in the dual sum `[P]`.** In §91(c) the fibre weight `p·ν_y(η) − 1` depends on the dual
polynomial `η` only through the pair `(η(x_y), η(−x_y))`, i.e. through the fold coordinates `(η_e(y), η_o(y))`, and in
particular through the **norm (Graeffe) image**
`η̃(y) = η(x)·η(−x) = η_e(y)² − y·η_o(y)²`
(the norm from `F[t]` to `F[t²]`; checked at 100 random points). So the dual sum can be pushed through the norm map:
`Σ_η ψ(−⟨η, s⟩)·W(η) = Σ_{ν} W(ν)·K(ν, s)`, `K(ν, s) = Σ_{η : N(η) = ν} ψ(−⟨η, s⟩)`,
where `W` depends only on the norm image `ν = η̃` and `K` is the Fourier transform of a **norm fibre**.

**(b) Why "smooth" makes `K` exactly evaluable `[P]`/`[T]`.** Each fold step is a **quadratic** extension, so `N` is a
quadratic form in the coefficients of `η`. Exponential sums of linear characters over the level sets of quadratic forms
are evaluated exactly by Gauss sums (Weil representation / oscillator representation of the dual pair
`(O(N), SL_2)`). At a split prime, `y = x²` is a square at every fibre, so every quadratic step is **split**: the norm fibre
over `ν ≠ 0` is a hyperbola (split torus), and its linear-character sums are **Kloosterman sums** with Weil's bound
`|K| ≤ 2√p`. (Checked: 30 random split hyperbolas over `F_10007`, `max |S|/√p = 1.54 ≤ 2`.) This is square-root cancellation
**per coordinate, exactly**, not a power-saving bound. For an odd prime power tower (cubic steps) the norm forms are cubic,
no exact evaluation exists, and only Weil/Deligne bounds remain, which die on small subgroups (§87a). **Only the 2-power
tower offers exact square-root cancellation at every step.**

**(c) What this could give `[C]`.** In dimension `m`, the Fourier transform of a nondegenerate quadric's level set has size
`p^{m/2}` (product of `m` Gauss sums). The norm map `η ↦ η(t)η(−t)` is quadratic in all `D'` coefficients of `η`, so its fibres
are intersections of quadrics in `D'` variables. If the system is nondegenerate on the relevant fibres, `K(ν, s)` has size
about `p^{(dim fibre)/2}`, i.e. **square-root cancellation in every one of the `D'` dual variables at once**. That is the
per-variable saving that §§86–87 identified as missing. Degeneracy (where `K` does not cancel) occurs exactly on the
singular loci of the norm system: dual polynomials vanishing at fibre points (`ν = 0` components, the ramified/cusp part)
and on **sub-towers** (`η` that are themselves fold-invariant, `η ∈ F[t^{2^j}]`). Those should be exactly the structured
(census) families.
So the proposed mechanism for (S): **Fourier transform the sign cube through the tower of split quadratic norms; at each
level the nondegenerate part cancels like a Kloosterman sum (exactly, by Weil), and the degenerate part is the fold
structure, which descends and is counted by the census.**

**(d) The concrete next computation.** At `N = 16, 32`, for the dual sum of §91(c) with real line data, evaluate
`K(ν, s)` per norm fibre and check two predictions: (i) `|K| ≈ p^{(dim)/2}` on fibres whose `ν` has no zeros at the single
points and is not fold-invariant; (ii) all non-cancelling fibres are fold-structured (`ν ∈ F[y^{2^j}]` or vanishing at
fibre points). If both hold, the cancellation needed in §91 comes from the split quadratic tower.

## 93. Kloosterman, Hasse, Sato–Tate: an exact product law, a correction to §92, and an exact Poisson duality for the spread count `[P]`/`[X]`/`[C]`

**(a) The arithmetic facts `[P]` (classical).** Weil's bound `|K(a, b; p)| ≤ 2√p` for Kloosterman sums and Hasse's
`|#E(F_p) − p − 1| ≤ 2√p` are both the Riemann hypothesis for curves over `F_p`: a Frobenius trace is `2√p·cos θ`. Katz's
vertical Sato–Tate theorem: for fixed `p → ∞`, the Kloosterman angles `θ_{a}` (`a ∈ F_p^×`) equidistribute with density
`(2/π) sin²θ`. For products of normalized traces the relevant constant is
`E_{ST}[log|2 cos θ|] = −1/2` **exactly** (numerically `−0.499999` nats `= −0.721` bits; variance `1.072`), against `0` for
uniform angles (Jensen). So a product of `n` independent Sato–Tate traces is about `p^{n/2}·e^{−n/2}`: square-root
cancellation per factor, plus an extra exponential decay of `e^{−1/2}` per factor.

**(b) `[X]` on §92(b).** §92 claimed that the per-fibre sums in the dual of §91(c) are Kloosterman sums. They are not. The
spread count tests **zeros** (`ν_y(η)` counts zeros of `η` at `±x_y`). Those are degenerate level sets (the `ν = 0` fibre of
the norm, a pair of lines), and their Fourier transforms are δ-type, supported on the coordinate axes, with no
cancellation. Kloosterman sums arise only for **nondegenerate** constraints (`ν ≠ 0`). The norm identity
`η(x)η(−x) = η_e² − yη_o²` and the Weil bound check stand, but the mechanism of §92(c) does not apply to the support count
as it stands.

**(c) What the dual sum actually is: an exact Poisson duality `[P]`.** For `deg η < D' = n_1 + a`, the values
`(η(x_y), η(−x_y))_{y∈S}` range over the RS code `C' ⊂ F^{2n_1}` of dimension `D'` on the `2n_1` signed points. The weight
`Π_y (p·[η(x_y) = 0] + p·[η(−x_y) = 0] − 1)` is a product of per-fibre functions whose 2-dimensional Fourier transforms are
supported on `{α = 0} ∪ {β = 0}`. Poisson summation over `C'` therefore gives, exactly,
**`#{spread solutions at s} = c·#±{ w ∈ C'^⊥ + σ_s : w has at most one nonzero coordinate in each fibre }`**,
with `C'^⊥` the dual GRS code of **dimension `2n_1 − D' = n_1 − a`** and minimum distance `D' + 1 = n_1 + a + 1`, and `σ_s` a
coset shift determined by the syndrome. So:
- the spread problem (`n_1` singles, excess `a`) is dual to counting **pair-free words in a coset of a GRS code of dimension
  `n_1 − a`** on the same signed points;
- the dual code is nontrivial exactly when `n_1 > a`, so **the foldable/spread boundary `n_1 = a` (§54c) is where the dual
  code appears**. For foldable supports it is zero and the count is the main term alone;
- the expected count in the dual picture is again `2^{n_1}p^{−a}`, so the transform is an involution of the problem (a
  MacWilliams identity), not a reduction.

**(d) Where Kloosterman and Hasse can genuinely enter `[C]`.** The prize counts distinct **challenges**, not supports. A
challenge is a ratio `z = −A(E)/B(E)`. Counting distinct ratios, or coincidences `A/B = A'/B'`, uses multiplicative
characters, and sums of multiplicative characters of polynomial values over the sign cube are Jacobi/Kloosterman-type sums
with Hasse–Weil bounds. On the free-row layer the ratio is a quotient of base-locator values (§§57b, 87b), so per-point
multiplicative characters factor, and each factor is a character sum over a coset of `μ_{N/M}`. Whether the Sato–Tate
product law (a) then gives the exponential per-fibre decay `e^{−1/2}` (about `0.72` bits per fibre, against the roughly 2
bits per fibre that the spread budget needs at `n_1 ≈ 2^{19}`) is the concrete question this framework poses. It requires
equidistribution of the relevant angles over the small subgroup `μ_{N/M}`, not over all of `F_p^×`, which is Katz's
theorem restricted to a subgroup and is not known in that form.

## 94. Map of transfers: which have been ruled out, and the two still alive `[D]`

The question "is there a structure, symmetry, rotation, combination or transfer in which the smooth domain unlocks the
prize" has now been asked of essentially every standard framework. Combining this note with the corpus's own no-go list
(`notes/HANDOFF_20260812_the_accident_program.md` §§70–80):

**Ruled out, each with a reason.**
- *Pairwise / spectral / LP / design* (Johnson, Delsarte = MacWilliams, Fisher, Frankl–Wilson / Ray-Chaudhuri–Wilson,
  second moment, Laplacian on lines): they see only the distance (§41). The corpus: "Frankl–Wilson inapplicable",
  "Gram/rank short by a provably tight factor 5.7" (the same `5.7` as the non-clique allowance of §56).
- *Averaging transfers* (Galois averaging, Lang–Weil over lines, polarization martingales, ergodic/transfer operators,
  two-place equidistribution): they control means, not the worst line (§§38, 61, 69, 79; corpus P2: "averages cannot
  cross a ∀").
- *Folding alone* (polyphase descent, Guruswami–Rudra folding, subspace designs, Chebotarev at the ramified place): blind to
  spread supports by covering radius (§70b), and coset folding is not a subspace design (§77).
- *Positivity / archimedean* (Lagrange identity, sums of squares, Hilbert metric, convexity): lost at a split prime with
  `r ≡ 1 (mod 4)` (§§48, 80b).
- *Fourier linearization of the sign cube*: exact, but a MacWilliams involution of the same problem (§§91c, 93c).

**Still alive.**
1. *Multiplicative characters on challenge ratios over the split quadratic tower* (§§87b, 93d). Counting distinct challenges
   (ratios `A/B`) uses multiplicative characters, which factor over the points of a support (`Λ_E(β) = Π(β − x)`). On the
   free-row layer this gives products of per-point character sums over cosets of `μ_{N/M}`. With Sato–Tate-type
   equidistribution of the angles, the product decays by `e^{−1/2}` per point beyond square-root cancellation. Missing:
   equidistribution over a **subgroup** of size `r^{0.078}` (a subgroup version of Katz's theorem), and extending the
   factorization beyond evaluation (geometric-teeth) functionals.
2. *An increment argument along the subgroup chain with a sign-cube inverse theorem* (§§89e, 90–91). It terminates in at
   most `n = 20` steps because the chain is unique. Its missing step is the inverse theorem (no cancellation ⇒ correlation
   with a coset) for sums of products over subsets of `μ_{2^n}`. §91 shows that step is equivalent to 2-list recovery for
   the folded code.

Both live routes use the smooth domain decisively: (1) through the split quadratic tower (exact quadratic structure at
every level), and (2) through the uniqueness of the subgroup chain. Both have the same missing input, an
equidistribution/inverse statement **on a small multiplicative subgroup at a fixed split prime**. That statement is where
the prize now sits.

## 95. What connects the smooth domain and the split prime: cyclotomic reciprocity, Gauss's period tower, and the torus model `[P]`/`[D]`/`[C]`

**(a) Two cyclotomic fields, one condition `[P]`.** `N = 2^n | r − 1` means three equivalent things:
- `r` **splits completely** in `Q(ζ_N)`: the domain `μ_N` reduces injectively into `F_r` (Teichmüller lift `μ_N ⊂ Z_r`);
- `μ_N` is a subgroup of `F_r^× ≅ Gal(Q(ζ_r)/Q)`, i.e. a **Galois group**;
- `Q(ζ_r)` contains the cyclic subfield `K_N` of degree `N`, in which `r` is **totally ramified**.
So the domain on the code side is a Galois group on the `r`-side, and the projection that connects them is the **trace**
from `Q(ζ_r)` to the fixed field of `μ_N`. Every additive-character sum over a coset of `μ_M ⊂ μ_N` is a **Gauss period**
`η_M(a) = Σ_{x∈μ_M} ψ(ax)`, an algebraic integer of `Q(ζ_r)^{μ_M}` (supercharacters of the action of `μ_M` on `F_r`).

**(b) Smooth means Gauss's quadratic period tower `[P]`.** Because the index steps are 2, the periods satisfy, at every level,
`η_M(a) = η_{M/2}(a) + η_{M/2}(aζ_M)`, and `η_{M/2}(a)·η_{M/2}(aζ_M)` lies in the lower field. Each step is a **quadratic**
equation over the previous level. That is exactly Gauss's construction of the 17-gon (`17 − 1 = 2^4`), and it is the
fold read on the `r`-side: the fold of the domain is one quadratic step of Gauss's period tower. The coefficients of these
quadratics are **cyclotomic numbers** (counts of `x + 1 = y` within cosets), given by Jacobi sums, which are Frobenius
eigenvalues of Fermat curves (`|J| = √r`, Weil). For an odd prime-power index the steps are of degree `ℓ`, with no closed
form. Only the 2-power tower is quadratic throughout.

**(c) The torus model: what "independence of the points" means precisely `[P]` (Myerson; Duke–Garcia–Lutz; corpus T3).**
Map `a ∈ F_r` to `θ(a) = (a·ω^j / r mod 1)_{j < N/2} ∈ T^{N/2}` (one coordinate per antipodal pair, since `ω^{j+N/2} = −ω^j`).
For **2-power** `N` the only integer relations among the `ω^j` in characteristic 0 are the antipodal ones (§60), so the
natural model is the **full torus `T^{φ(N)} = T^{N/2}` with independent uniform coordinates**. For fixed `N` and `r → ∞` the
points `θ(a)` equidistribute there (Weyl criterion). The obstruction to equidistribution at a fixed `r` is precisely an
integer vector `h ≠ 0` with `Σ h_j ω^j ≡ 0 (mod 𝔭)`, i.e. **a short vector of the prime ideal `𝔭 ⊂ Z[ζ_N]`**, the same lattice
as in (★′) and §49c. Sums over the smooth domain are then sums of the torus model plus an error controlled by the short
vectors of `𝔭` in the frequency range the test function uses (Erdős–Turán–Koksma).

**(d) Why this is exactly the missing statement, and where it stops `[D]`/`[C]`.** In the torus model the points of `μ_N`
**are** independent uniform phases, and every per-variable cancellation of §§86–87 holds: products factor, Sato–Tate-type
laws are exact for the model. The missing statement is that the prize's test functions (indicators of bad supports:
products over `e ≈ N/2` points, frequency vectors with up to `e` nonzero entries) see the torus model faithfully at the
fixed prime `r`. That requires `𝔭` to have **no nonzero vector in the frequency set of the test function**. Short
vectors with small coefficients exist from length about `s(𝔭) ≈ 15` (§49c), while the test functions use frequencies of
length up to `e`. So the condition is not "no relations" but **"relations of length `L` are as rare as the Gaussian
heuristic says (about `C(N/2, L)·2^L / r`), and they do not concentrate on the frequency sets that one line's bad supports
produce."** That is a quantitative short-vector statement about one explicit ideal lattice of rank `2^{19}`. It is
plausible, and consistent with every computation in this note (§§263–264: accidents exactly at norm divisors, glass-rate on
average), but it is not a theorem.

**(e) In one sentence.** The smooth domain at a split prime is a Galois subgroup of `Q(ζ_r)` whose periods form Gauss's
quadratic tower. Its points behave as independent phases on the torus `T^{N/2}`, the antipodal relations being the only
characteristic-0 ones, up to the short vectors of the prime ideal `𝔭`. **The prize is the statement that `𝔭` has no short
vectors on the frequency sets an adversarial line can produce**, a lattice statement that couples the fold tower to the
geometry of numbers of one ideal.

## 96. What the core statement means; the identity it must be; the Waldschmidt and polynomial-count tests `[D]`/`[T]`

**(a) The core statement in one sentence `[D]`.** On the smooth domain at the split prime, the only way a line of
received words is close to the code many times is through the fold; apart from that the domain behaves like a random
domain. Four exact readings of the same statement:
1. *Coding.* Ben-Sasson–Kopparty–Radhakrishnan: RS codes on an additively structured domain (a subspace) have list sizes
   that blow up just past Johnson, through subspace polynomials. `μ_N` is the multiplicative analogue (`x^M − c` vanishes on
   whole cosets), and the census `C(N/M + 1, D/M − 1)` counts exactly that blow-up. The statement: there is no other one.
2. *Geometry.* A line meets a fixed `e`-secant plane with probability `r^{-(a−1)}` (the glass law). The statement is an
   incidence bound: the secant planes over `μ_N` are spread, and no line meets more than its share except through the
   sub-curves `x ↦ x^M` (the fold endomorphism of `G_m`, which preserves `μ_N`).
3. *Arithmetic.* Beyond-Johnson results for random domains (Brakensiek–Gopi–Makam; GM-MDS) are first-moment arguments
   over the evaluation points. The statement is a derandomization: `μ_N mod 𝔭` is pseudorandom for that first moment, up to
   its symmetry (§§263–264 are the local checks: accidents only at norm divisors, at the glass rate).
4. *Harmonic.* On `Z/2^n` the minimisers of `|supp f|·|supp f̂| ≥ N` are coset indicators; the census counts
   near-minimisers; the statement is a **stable uncertainty principle at a fixed prime**.

**(b) Why archimedean methods stop at Johnson `[D]`.** Johnson is Gram positivity, blind to the field and the domain;
since the BKR blow-up sits just past Johnson on a structured domain, no domain-blind argument crosses it. Height/product
formula arguments see `|N(x)| ≥ r` for `x ∈ 𝔭`, but in degree `2^{19}` this excludes only archimedean size below
`2^{255/2^{19}} ≈ 1.0003`. An extension of an archimedean method must add `x^N = 1` and its fold tower. The natural
candidate is Guruswami–Sudan (multiplicities, reaches Johnson) combined with Stepanov's method (multiplicities plus
`x^N = 1`, beats trivial bounds on small subgroups at a fixed prime). The symbolic-power drop of round note §261 is a
smooth-domain gain of exactly this kind; the question is whether it scales with `N` (test in (e)).

**(c) The proof must be an identity `[D]`.** The rate-½ margin is 1.74 bits; every small-subgroup bound
(Bourgain–Glibichuk–Konyagin, Heath-Brown–Konyagin, Corvaja–Zannier) loses polynomial factors. So the proof must have an
exact main term equal to the census and a remainder that cancels. Round note 432 §2 already asked for a
"Burnside-complete identity". Three frameworks in which such an identity is a theorem:
1. **Twisted Grothendieck–Lefschetz.** `#X(F_q) = Σ_i (−1)^i Tr(Frob | H^i_c)`, refined by characters of a group acting by
   `F_q`-automorphisms: `Σ (−1)^i Tr(g·Frob | H^i_c)`. **The split prime is exactly the condition that `μ_N` acts
   rationally**, so it commutes with Frobenius (the cohomological form of §95). Atiyah–Bott: `g ≠ 1` terms live on
   `g`-fixed loci, and the fixed loci of `μ_M` are the coset-union supports the census counts. The sign operator is the
   antipodal involution acting as a `Z/2`-grading (supertraces). Obstruction: Betti numbers `≈ C(N, e) ≈ 2^N ≫ √r`, so the
   fold must block-diagonalize cohomology into small blocks that still have weight cancellation.
2. **Polynomial count (Katz, appendix to Hausel–Rodriguez-Villegas).** Counts over `F_q` with `q ≡ 1 mod n` (the split
   condition) that are polynomials in `q` are E-polynomials, valid at every good prime; finitely many bad primes are
   allowed. Here: if the moments of the rich-line counts have polynomial count over split `q`, the value at `q = r` is
   exact, with leading coefficient the characteristic-0 census, and the max follows by Markov with no analytic loss. The
   accidents at 97, 113, … are then bad-reduction primes (they are norm divisors, §263). The prize splits into
   (i) polynomial count of the moments, (ii) `r` is good — and (ii) is §95's short-vector statement.
3. **Free fermions.** Supports ↔ occupation states, locators ↔ Slater determinants of plane waves on `μ_N`,
   syndromes ↔ power sums, meeting `Π_E` ↔ Plücker conditions, sign cube ↔ one Clifford generator per antipodal pair.
   Cauchy–Binet is the determinantal Halász reduction of §91. Its role is to supply the grading in (1).

**(d) The forcing adversary `[T]`** (`notes/o026_scripts/foldkernel_20261123/adv/adv.py`). Fixing challenges `λ_j` and
targets `E_j`, the condition `s_u + λ_j s_v ∈ Π_{E_j}` is linear in `(s_u, s_v)`: `a·k` equations in `2D` unknowns, so
`k = ⌊(2D − 1)/a⌋` targets are met for free. Measured: amplification (bad challenges not forced) and the line's own
radius `f` (least `|F|` with the line inside `Π_F`). `D = 8`, `a = 3`, `e = 5`, `k = 5`, `p = 998 244 353` (glass per
line `≈ 10^{-15}`):

| targets | `N = 16` amplification (radius) | `N = 32` |
|---|---|---|
| random spread | 0 (f = 7, 8); 4 only at f = 6 | 0 (27 of 27 lines) |
| fold orbits, no common residual | 0 (f = 7, 8); 1–4 only at f ≤ 7 rarely | 0 (29 of 29) |
| fold orbits + common residual | **16** (94 of 94 lines, f = 7) | **100** (29 of 29) |
| reflection orbits + common residual | **10 or 16** | **86 or 100** |
| the same with one point moved | 16 | 100 |
| split pencil (challenges = pencil parameter) | 0–1 | 8–9 (`(N − t)/L` pencil bound) |
| hill-climb on the line's own hits | best total 9 (f = 6) | best total 5 |

At `p = 257` (glass `0.066` per line) accidents add 1–2, at the glass rate. **Amplification occurs only with a common
anchor (orbit structure + shared residual) or within one point of correlated agreement (`f = e + 1`)**; spread targets
are never amplified at either `N`. One moved point rides along (four structured targets fix the line).

**(e) Gauge charge `[T]`** (`adv/charge.py`). Lead 1: `[2]_* O = O ⊕ L_{χ_2}` on `G_m` (even fold = trivial part, odd
fold = Kummer part); on a singleton fibre the odd value is `±√y` times the even value, so the signs are a `Z/2` gauge
field with charge `q_rot(E) = #{x ∈ E : −x ∉ E}`; for a reflection `x ↦ c/x` the charge is `q_dih`. At `N = 16`
(`D = 10, 12`) and `N = 32` (`D = 8`): on fold-anchored lines every bad support, forced or amplified (3 734 extras at
`N = 32`), has `q_rot = 1`; on reflection-anchored lines every extra has `q_dih ≤ 1`; random lines have no extras at
`N = 32`. **Every amplified support is neutral (charge `≤ a − 1`) for some involution of `D_N`** `[C]` — the gauge form of
the spread theorem. Its dihedral half is weakly tested (most small supports have `q_dih ≤ 2` at these `N`).

**(f) Polynomial count `[T]`** (`lines.c`, `N = 8`, `e = 2`, all lines of `P^3(F_p)`). Lines with 6 and 5 bad points:
`280` and `600` at each of `p = 41, 73, 89, 97` (degree 0, the characteristic-0 count; at the bad prime 17 there are 24
lines with 7). Lines with 4, 3, 2 bad points fit degree 1, 2, 2 in `p` up to residuals of size `≤ 612` (`−56, +4`;
`−408`; `+612`), not explained by one Legendre symbol `(3|p)` or `(5|p)`. The rigid strata are exactly polynomial; the
strata with moduli are polynomial up to bounded corrections (quasi-polynomial or Frobenius twists, undecided).

**(g) Kurasov–Sarnak / Lee–Yang `[T]`+`[X]`** (`adv/kslee.py`, over `C`, `N = 16`, `D = 6`, `a = 2`, `e = 4`). At
`a = 2` support `z` is bad iff `F_ℓ(z) = A_0B_1 − A_1B_0 = 0`, a symmetric polynomial of degree `≤ 2` in each `z_j`. Lee–Yang
fails generically: for random, self-inversive, forced-random and forced-fold lines, 60–80% of sampled `(z_2, …, z_e)` in
the polydisc (and in its exterior) give a root `z_1` on the same side. The apparent stability of fold-anchored lines is
degeneracy: **`F_ℓ` vanishes identically on the whole antipodal-pair coset** (all `C(8, 2) = 28` pair supports bad; two
lines with all 1 820 supports bad). On the pair coset, 16 of 150 self-inversive lines (0 of 150 random) pass the sampled
Lee–Yang test, all with no bad supports. **So the conjecture of §96(c) that bad-support hypersurfaces are Lee–Yang after
the fold is false `[X]`.** What the test shows instead is the Manin–Mumford/Laurent picture: amplification ⟺ the
incidence hypersurface contains a torsion coset (the fold or a reflection sector), and the census counts the torsion
points of that coset. In characteristic 0 the isolated torsion points of a hypersurface are bounded by its degree
(Beukers–Smyth, Aliev–Smyth), independently of `N`; at `r` this is the mod-`p` Manin–Mumford problem for a small subgroup
(Corvaja–Zannier), which is open in the needed uniformity.

**(h) The missing trick, restated `[D]`.** Every available tool is either sharp on cosets but blind to the field
(positivity, Johnson, multiplicities) or sees the field but loses `poly(N)` (Weil, BGK, Stepanov). The proof needs one
statement with both properties: in gauge form, *charged supports are never amplified*; in compression form, *every
dependency among incidence conditions is a vanishing sum of roots of unity mod `𝔭` of length depending on `(D, a)` and
not on `N`*; in identity form, *count = Σ over involution-fixed cosets (the census) + charged terms each `≤ r^{−1/2}`*.
Literal transfers: Ideal-SVP for split primes of `Z[ζ_{2^{20}}]` (the NTT setting of lattice cryptography), mod-`p`
Manin–Mumford for small subgroups, vanishing of DFT minors mod `p`, higher-order MDS for structured points, Kakeya with
multiplicities on `μ_N`. Lead 2 (coboundary expansion): a pair of bad challenges determines a global pair only when
`|A_{λ1} ∩ A_{λ2}| ≥ k`, which holds in the worst case only for `e ≤ D/2`; gluing handles the anchored sector, and
spread lines have to be counted. arXiv 2609.28028 (cubical sheaf qLTCs) uses norm-one sets in characteristic 2, where
Frobenius is inversion `z^q = z^{−1}`; at a split prime Frobenius is trivial on `μ_N`, so its mechanism does not transfer.

**Status.** Pending: the Waldschmidt runs (`α(I^{(7)})` at `d = 47`, `α(I^{(8)})`, `N = 16` at `m = 4, 5`; blind predictions
in the scratch log) and `p = 113` of (f). No O1–O6 status changes. The prize is not proved.

**(i) Calderón–Zygmund stopping on the fold tree `[T]`** (`adv/cz.py`; `N = 16`, `D = 12`, `a = 3`, `e = 9`, `p = 998 244 353`,
thresholds `θ = 0.75, 0.9`; close = far part `≤ a − 1` after removing the maximal dyadic cells of density `> θ`, rotation or
reflection tree). On lines of radius `f ≥ e + 2` every amplified support is CZ-close (498 of 498 on anchored lines; random
and unanchored lines have no extras at that radius); every CZ-far extra lies on a line of radius `f = e + 1` (one point
from correlated agreement). At `e > N/2`, `θ = ½` is below the global density and stops everything at the top scale.

**(j) Rays between the antipodes `[T]`** (`adv/ray.py`). Targets made of twisted pairs `{x, ζ_{2^{t+1}} x}` plus a common
residual are charged at level 0 and become antipodal pairs after `t` folds (x² and (ix)² = −x²), with a `χ_{2^{t+1}}` phase in
the odd-fold coupling. `D = 8`, `a = 3`, `e = 5`, `p = 998 244 353`:

| targets | forced `k = 5` | `k = 4` | `k = 3` | `N = 32`, `k = 5` |
|---|---|---|---|---|
| antipodal pairs (`t = 0`) | amplification 16 (all lines) | 17 or 3 | 0–3 | 100 (all lines) |
| `{x, ix}` (`t = 1`) | **every line CA** | 0 (2 extras on 31 lines) | 0 | **every line CA** |
| `{x, ζ_8 x}` (`t = 2`) | **every line CA** | 0 (2 extras on 26 lines) | 0 | **every line CA** |
| `t = 1, 2` without common residual | 0 at `f ≥ e + 2` | | | 0 at `f ≥ e + 2` |

Light that becomes neutral only after a reflection does not activate challenges: forced through enough twisted targets
the line collapses into one secant plane (correlated agreement), and with fewer targets it gains nothing. **Twisted rays are
either fully reflected (close: CA) or absorbed (far: no amplification)** — the proximity gap in miniature. Only
phase-coherent light (neutral at level 0: antipodal pairs, hence full cosets) resonates. (This does not test the census's
twisted layer, which comes from a different construction.)

**(k) The pinhole law `[T]`** (`adv/pinhole.py`; `p = 998 244 353`, 15 lines per cell). Targets: a common residual `R`
(the pinhole, `|R| = ρ`, no antipodal pair inside) plus `(e − ρ)/2` antipodal pairs avoiding `R`; the line is forced through
`⌊(2D − 1)/a⌋` of them at random challenges. At `a = 3`:

| `N`, `D`, `e` | `ρ ≤ a − 1 = 2` (open) | `ρ ≥ a` (closed) |
|---|---|---|
| 16, 8, 5 | `ρ = 1`: 13 lines with exactly `C(7,2) = 21`, 2 CA | `ρ = 3`: 15 of 15 CA |
| 16, 9, 6 | `ρ = 0`: `C(8,3) = 56` (9 lines) or 22; `ρ = 2`: `C(6,2) = 15` (14 lines) | `ρ = 4`: too few configurations |
| 32, 8, 5 | `ρ = 1`: `C(15,2) = 105` (15 of 15) | `ρ = 3`: 15 of 15 CA |
| 32, 9, 6 | `ρ = 0`: `C(16,3) = 560` (14 lines) or 106; `ρ = 2`: `C(14,2) = 91` (14 lines) | `ρ = 4`: 15 of 15 CA |
| 16, 10, 7 | `ρ = 1`: `C(7,3) = 35` (8 lines) or 16 | `ρ = 3`: 15 of 15 CA |

Every bad support on every non-CA line is a pinhole configuration (`R` plus antipodal pairs); the full line carries **exactly
`C(N/2 − ρ, (e − ρ)/2)`** bad challenges (the partial values 22, 106, 16 are sub-families). **At `ρ ≥ a` the line collapses to
correlated agreement.** So the pinhole radius `a − 1` (the dyadic-absorption threshold `n_1 ≤ a − 1`) separates the two
regimes: open pinhole ⟹ the MCA count is the binomial of the cosets visible through the hole; closed pinhole ⟹ CA. The CA
and MCA regimes are one unit of pinhole radius apart. At `a = 4` (`D = 10`, `e = 6`) random challenges give CA for
`ρ = 2, 4` and only 4–5 bad challenges at `ρ = 0`: for `a ≥ 4` the challenges of pinhole configurations are fixed by a
rational map (§260(e), Lemma C), so forcing at random challenges does not focus the image; the `a ≥ 4` law needs
challenge-aligned forcing (open).

**(l) The challenge law, the direct construction, and the aliasing cutoff `[P]`+`[T]`+`[X]`** (`adv/aligned.py`,
`adv/construct.py`). Write a pinhole locator at scale `M` as `R(X)·Q_P(X^M)` (`deg R = ρ`, `deg Q_P = q`, `e = Mq + ρ`) and
`t_m = Σ_l R_l s_{m+l}` (`m ≤ D − 1 − ρ`). The `a` Hankel conditions read `M(λ)_{j,k} = t_{j+Mk}(λ)` (`j < a`, `k ≤ q`), applied
to the coefficient vector of `Q_P`. `[P]` A binomial family with varying challenges needs `M(λ)` of rank 1 with constant row
direction; the shared-index structure (`t_{j+Mk}` depends only on `j + Mk`) then forces every row but one, `j_0`, to vanish,
which is possible iff some residue mod `M` occurs exactly once among `0, …, a − 1`, **iff `a ≤ 2M − 1`**. Then
`λ(P) = −ℓ_u·Q_P / ℓ_v·Q_P` with `ℓ = (t_{j_0 + Mk})_k`. `[T]` On every forced `a = 3` pinhole line (21, 15, 105
configurations) the challenges obey exactly this law (unique fit).

`[T]` Building the line from the law (`t = 0` off residue `j_0`, random on it, `s` solved back, plus a random point of
`Π_R`), with `p = 998 244 353`, three lines per case: `(N, M, a, q, ρ)` = (16,2,3,2,1): 21, 21, 21; (16,2,3,1,3): 6, 5, 5;
(16,2,3,2,3): 15, 10, 15; (16,4,4,1,1): 3, 3, 3; (16,4,4,1,3): 3, 1, 2; (16,4,4,2,0): 6, 6, 6; (16,4,5,1,2): 3, 2, 2;
(16,4,5,2,1): 3, 3, 3; (16,4,6,1,1): 3; (16,4,7,1,1): 3; (32,4,4,1,2): 6, 6, 7 — each equal to the predicted
`C(N/M − #cosets(R), q)`, every bad support a pinhole configuration, no line CA. `(16,2,4,·)` and `(16,4,8,·)`: no residue
occurs once, no family.

`[X]` **Retraction of (k)'s "closed pinhole ⟹ CA".** The CA outcomes at `ρ ≥ a` were a forcing artefact: forcing
`⌊(2D − 1)/a⌋` targets needs `2q + 1` free law parameters, and every "closed" case of (k) had `2q + 1` below that. Lines built
from the law at `ρ ≥ a` carry the full predicted family and are not CA. The pinhole does not close in `ρ`.

**The pinhole closes in scale.** At scale `M` the `a` Hankel rows fall into residue classes mod `M`; a coherent family needs
a class hit once; for `a ≥ 2M` every class is hit at least twice (aliasing; a Nyquist condition). So coherent (Bragg)
structure exists only at dyadic scales `M ≥ (a + 1)/2`: a minimal resolvable scale set by the excess `a`. At the answer point
`a* = 8193` this is `M ≥ 4097`, i.e. `M = 8192`, the census's binding scale. Open: at `a = 2M` the census law of round note
§260(f) assigns cost 0 while this construction gives no family (an off-by-one, possibly the hole at the ramified point);
and the cutoff is proved only for the rank-1, constant-row families.

**(m) One family per line, and the aliasing adversary to `N = 64` `[T]`** (`adv/twofam.py`, `adv/spread64.py`;
`p = 998 244 353`). *Lemma 2 test:* imposing the vanishing patterns of two pinhole families on one syndrome space: two
families at the same scale with different residuals leave **nullspace 0** (`N = 16`, `a = 3`); families with different
`(q, ρ)` or two `μ_4` families leave a 1-dimensional space, i.e. `s_u ∝ s_v`, a single point carrying every support at one
challenge (4 342 at `N = 16`, 906 180 at `N = 32`), not a line. With the same residual the two families coincide. **No
genuine line carries two pinhole families.** *Aliasing adversary* (`a = 5`, `D = 9`, `e = 4`, cutoff `M ≥ 3`, forced
`k = 3`):

| targets | `N = 32` (40 lines) | `N = 64` (30 lines) |
|---|---|---|
| random spread | 0 (37), 3 CA | 0 (30) |
| antipodal pairs (sub-Planck, `M = 2`) | **0** (35), 5 CA | **0** (29), 1 CA |
| `μ_4` cosets (super-Planck) | **+5 on all**, total `8 = C(8,1)` | **+13 on all**, total `16 = C(16,1)` |
| hill climb | best total 3 (forced) | |

Pair structure, which amplified by 16 and 100 at `a = 3`, is dead at `a = 5` (aliased), and coset structure above the
cutoff resonates with exactly the binomial count — the aliasing cutoff confirmed as an adversarial prediction at
`N = 32, 64`. The prize is not proved.

**(n) Lemma 3 (the hole), all-or-nothing coherence, and a parallel-tempering adversary `[D]`+`[T]`.**

*The hole `[D]`.* The census `C(N/M + 1, D/M − 1)` at `a = M + 1` has two layers (§51): the clique layer, `D/M − 1` full cosets
with the hole inside (residual radius `ρ = −1`, a missing point), and the twisted layer, `D/M − 2` cosets plus one coset
minus a point (our `ρ = M − 1` construction with the hole free to move; with the hole frozen it gives `C(N/M − 1, D/M − 2)
= C_1`). The π-pencil's functional `φ_1 = [Y^0] + a[Y^{m+1}]` is evaluation at the fold's two ramified points `0, ∞`. In the
row picture, rows `0` and `M` are an aliased pair (residue 0 hit twice); §96(l) required aliased rows to vanish, but an
aliased pair may survive when its entries are geometric, `t_{Mk} = c·g^k`, i.e. an evaluation functional `ev_g` on the
quotient line: `g` a quotient point gives a capture (every member contains that coset; `φ_2 = ev_{y3} + b ev_{y4}`), `g` a
ramified point lets a configuration drop a degree (`q − 1` cosets plus the point at infinity). Counting with and without `∞`
is Pascal's rule `C(n, q) + C(n, q − 1) = C(n + 1, q)`: **the census is the pinhole count on the projective quotient line,
with the hole at the ramified point.** So the cutoff `a ≤ 2M − 1` is for families without a hole; one aliased pair carried by
the ramified point allows `a ≤ 2M`, the census's cost-0 condition `⌈a/M⌉ ≤ 2`. Not yet built in the t-law (test:
`ℓ_u = e_0 + α e_q`, `ℓ_v = ev_{y3} + b ev_{y4}`, geometric residue-0 rows; prediction `C(n + 1, q)` plus captures).

*All-or-nothing `[T]`* (`N = 32`, `M = 2`, `a = 3`, `q = 2`, `ρ = 1`, `p = 998 244 353`). A law line carries exactly
`105 = C(15, 2)` bad challenges. Perturbing one coordinate of `s_v` off the law (16 perturbations, every coordinate) leaves
**0** bad challenges; moving along the law (new `ℓ_u, ℓ_v`, or a linear mix of two law lines with the same residual) keeps
exactly 105. A family is an exact linear subspace of line-space: on it the full binomial count, off it nothing. In `a`, the
count at scale `M` is flat for `a ∈ (M, 2M]` and the whole family vanishes at `a = 2M + 1`; at the prize the `M = 4096`
family (`≈ 2^{252}`) vanishes at `a* = 8193`, leaving `M = 8192` (`2^{125.12}`): the answer point is a first-order step.

*Parallel tempering `[T]`* (`adv/pt.py`; 6 replicas; moves: take a hit support, random charged target, copy another target
and redraw 1–2 points, point swaps; score = bad challenges with rotation-charged supports, near-CA challenges dropped;
`p = 16 776 961`, glass over a run `< 2·10^{−6}`). `D = 6`, `a = 3`, `e = 3`: `N = 16`: best 6 charged (excess 3), a
reflection family (all charged supports have `q_dih ≤ 1`); `N = 32` and `N = 64`: best 3 = forced (≈ 12 000 lines each).
**Control:** scoring all supports, the optimizer recovers the pinhole family `C(7,1) = 7` at `N = 16` but not `C(15,1)` at
`N = 32` or `C(31,1)` at `N = 64`. Coherence is all-or-nothing, so partial alignment carries no signal (no extra challenges,
no rank deficiency at random challenges) and local search has no gradient towards structure. The zero spread excess at
`N ≥ 32` is therefore weak evidence; the strong adversaries remain the algebraic constructions. (`N = 128` and `D = 7`
pending.)

*Readings `[D]`.* Syndromes are D Fourier samples (the structure factor of a ring crystal), the Hankel conditions are
Prony's annihilating filter, the fold is the FFT butterfly and a quadrature-mirror filter bank (perfect reconstruction:
lossless), the residue/aliasing condition is Nyquist and Brillouin-zone folding, coset unions are Dirac combs
(Donoho–Stark), the odd fold is antiperiodic boundary conditions (Aharonov–Bohm flux ½, the Kummer twist), reflection
families are particle-in-a-box modes (Dirichlet/Neumann at the mirror's fixed points), supports are fermion configurations
with the locator as Slater determinant, and the census is a Fermi filling count. The open spread side reads as a
no-quasicrystal statement: no partially coherent (singular-continuous) family of bad challenges. Interactive figures:
https://claude.ai/artifact/2atqQqFstidsTrQxc1cJCs (private). The prize is not proved.

**(o) The hole built in the t-law: the aliased channel is the piercing determinant `[T]`+`[X]`** (`adv/hole.py`,
`p = 998 244 353`). Active residue `r_0` hit by two rows (`r_0`, `r_0 + M`), carrying `φ(λ) = φ_1 + λφ_2` on `F[Y]_{≤ q+1}`
(`t_{r_0 + Mk} = φ(Y^k)`, all other residues zero). A configuration `V` is bad iff `φ(λ)(V) = φ(λ)(YV) = 0` for some `λ`, iff
`det[φ_1(V) φ_2(V); φ_1(YV) φ_2(YV)] = 0` (framework §397's piercing test). For the π-pencil
`φ_1 = [Y^0] + α[Y^{q+1}]`, `φ_2 = ev_{y3} + b ev_{y4}`: `det = V(0)(y_3V(y_3) + b y_4V(y_4)) − α(V(y_3) + bV(y_4))`, so the
captures (`y_3, y_4 ∈ V`, all at `λ = ∞`) always pass, and with `α = y_4(−1)^q π_0` the configurations through one of
`y_3, y_4` with product of quotient points `π_0` pass (the product layer, density `≈ 1/n`). Measured, the full line's bad
challenges equal the quotient prediction exactly in every case: `(N, M, a, q, ρ) = (16,2,3,2,1)`: random 0, π 1, π-tied 3;
`(16,2,4,2,0)`: 0, 1, 1; `(32,2,3,2,1)`: 0, 1, 3; `(32,2,4,2,0)`: 0, 1, 1; `(32,2,4,3,0)`: 0, 1 (14 captures), 11 (14 + 5 + 5
configurations); `M = 4` at `N = 16`: 0 (too few quotient points). So the edge `a = 2M` carries families, but only through
the determinant: aliasing costs one condition per configuration, and the hole is the configurations that satisfy it
for free (captures, and a fixed-product class). `[X]` §96(n)'s "the census is Pascal's rule on the projective quotient
line" is not what this mechanism produces: it gives captures plus a `1/n`-density product layer, far below `C(n + 1, q)`.
The framework's twisted-layer weight (§397: product cosets of density `1/128`, weight `3.871·C_1`) has not been reconciled
with a single line's single product class. The prize is not proved.

**(p) Torsion points on the incidence hypersurface `[T]`** (`adv/torsion.py`, log `adv/torsion.log`; `a = 2`, `D = 6`, `e = 4`,
three lines per class). For a fixed line, support `z` is bad iff `F_ℓ(z) = A_0B_1 − A_1B_0 = 0` (degree `≤ 2` in each
variable): the bad supports are the `μ_N`-torsion points of the hypersurface. Each is classified as lying on a contained
1-dimensional torsion coset (fold `{x, −x} → {y, −y}`, reflection `{x, c/x} → {y, c/y}`, coordinate `x → y`; contained when it
carries more torsion points than the restricted degree, 4 or 2), on a near-CA simplex (sharing `e − 1` points with another bad
support: the line lies in one `(e + 1)`-plane, all `e`-subsets of it bad), or isolated.

| line | char 0 (`N = 16`; `N = 32`) | `p ≈ 10^9` (`16`; `32`) | `p = 7681` (glass 0.24; 4.68) | `p = 97, 193` |
|---|---|---|---|---|
| random | 0; 0 | 0; 0 | 0–1; 2–10 isolated | ≈ glass isolated (12–19, 6–11 at `N = 16`; 157–272 at `N = 32`) |
| forced (5 targets) | 5 isolated (or a 5-point simplex when two targets share 3 points); 5 | same as char 0 | forced + glass | forced + glass |
| fold-anchored, law | **28 = C(8,2); 120 = C(16,2), all on the fold coset, 0 isolated** | same | the coset + glass | the coset + glass, and at `p = 97, 193` some lines gain whole reflection/coordinate cosets (91 points at `N = 16`, 435 at `N = 32`) |

In characteristic 0 and at the large prime the torsion points of the incidence hypersurface are exactly: the torsion cosets
it contains (the census family), the forced points, and the near-CA simplex. No isolated torsion point beyond the forced
ones occurs on any line class at `N = 16, 32`. At small primes the isolated points follow the glass rate `C(N, e)/p`, and
whole extra cosets appear at `p = 97, 193`, which are bad primes of `μ_16` (§263: `{17, 97, 113, 193}`); none at the good prime
7681. This is the Manin–Mumford picture measured: structure = contained torsion cosets; the prime adds isolated points at
the glass rate and whole cosets only at norm-divisor primes. The prize is not proved.

**(q) The law subspace is the quotient code's syndrome space; sub-families are Schubert cells `[P]`+`[T]`** (`adv/subspace.py`,
`p = 998 244 353`). Let `W(R, M, j_0) = {s : t_m(s) = 0 for m ≢ j_0 (mod M)}`, `t = R ∗ s`, with `j_0` a residue occurring once
among `0, …, a − 1`.

`[P]` *Claim 1.* For `ρ = 0`, the twisted coset vectors `ψ_c = Σ_{u ∈ μ_M} u^{−(j_0+1)} m(x_c u)` (one per coset) have syndrome
entries only at indices `j_0 + Mk`, equal to `M x_c^{j_0+1} y_c^k` (`y_c = x_c^M`): so `W = span{ψ_c}` is the rational normal curve
of the quotient `μ_{N/M}` in `F^{q+1}`, `dim W = q + 1`; with a residual, `dim W = ρ + q + 1` (`Π_R` plus an `R`-twisted copy).
*Claim 2.* For `s_u, s_v ∈ W` the conditions of a configuration `P` (`q` cosets avoiding `R`'s) reduce to `ℓ(λ)·v(P) = 0` with
`ℓ(λ) = ℓ_u + λℓ_v ∈ F^{q+1}` (the residue-`j_0` entries) and `v(P)` the coefficients of `Q_P`: a line of the quotient's
`(q + 1)`-dimensional syndrome space meets every quotient hyperplane (excess 1, cost 0), so every one of the `C(n, q)`
configurations is bad, at `λ(P) = −ℓ_u·v(P)/ℓ_v·v(P)`. This is why coherence is all-or-nothing: on `W` the line is a line of
the quotient code at excess 1. *Claim 3.* If `s_u ∈ W` and `s_v` also carries one more residue `r` with geometric pattern
`t_{r+Mk} = c·g^k` (an evaluation functional), row `r` reads `λ·c·Q_P(g) = 0`: for `g = y_{c_0}` a quotient point exactly the
configurations through `c_0` survive (`C(n − 1, q − 1)`); otherwise none. Each extra evaluation functional is one more
point the configuration must pass through: the families form a Schubert-type lattice of subspaces.

`[T]` Measured exactly: `(N, M, a, q, ρ)` = (16,2,3,2,0): `dim W = 3`, the 8 twisted coset vectors span it, line in `W`: 28,
through-`c_0`: 7, non-quotient `g` or random: 0; (32,2,3,2,1): 4, 105, 14, 0; (32,2,3,3,0): 4 (16 vectors span), 560, 105, 0;
(16,4,4,1,1): 3, 3, 1, 0; (32,4,4,1,2): 4, 6, 1, 0; (32,4,5,1,0): 2 (8 vectors span), 8, 1, 0.

*Open (the converse) `[C]`.* A line carrying more than a threshold of `R`-pinhole configurations lies in some `W(R, M, j_0)` or in
one of its Schubert refinements. Proof route: each nonvanishing row `r` gives `v(P) ∈ H_r(λ(P))`, a pencil of hyperplanes;
two non-proportional pencils put every family `v(P)` on a hypersurface of degree `≤ 2` in the coefficients, i.e. a symmetric
polynomial of degree `≤ 2` in each root vanishing on many `q`-subsets of the `n` quotient points, which the Combinatorial
Nullstellensatz forbids beyond a count of order `C(n − 1, q − 1)`; proportional pencils force geometric rows (§96(l)), i.e.
evaluation functionals. The prize is not proved.

**(r) Readings of the law subspace `[P]`/`[D]`.** Rotation by `ω` multiplies `s_j` by `ω^j` (`s_j = Σ w(x) x^j`), so for `ζ` a
generator of `μ_M`, `W(∅, M, j_0) = {s : R_ζ s = ζ^{j_0 + 1} s}` is the isotypic component of rotation by `μ_M` `[P]` (by inspection:
residue-`j_0` syndromes are that eigenspace), and `W(R) = Π_R ⊕ {s : R ∗ s` in that eigenspace`}`. The coherent families are the
symmetry sectors (definite crystal angular momentum mod `M`). In the Grassmannian of lines `Gr(2, D)` (dimension `2(D − 2)`),
the family lines form the finitely many sub-Grassmannians `Gr(2, W)` (dimension `2(ρ + q − 1)`), indexed by `(M, j_0, R)`, with
the capture sub-families as Schubert-type cells inside them. The prize becomes a stratification statement `[C]`: the strata of
`Gr(2, D)` by bad count above the free count plus glass lie in these symmetry-eigenspace sub-Grassmannians, the largest being
`C(129, 63)` at `M = 8192`. The all-or-nothing jump of (n) is the first-order statement that every normal direction to
`Gr(2, W)` kills the family; the converse of (q) can be attacked through the normal bundle (next item). The prize is not proved.

**(s) The equations, the normal bundle, and the global converse for one family `[P]`+`[T]`+`[X]`** (`adv/normal.py`,
`adv/converse.py`).

*Factorisation `[P]`.* For a pinhole locator `R(X)Q(X^M)` (coefficients `v` of `Q`), `Σ_i c_i s_{r+i} = Σ_k v_k t_{r+Mk}`, `t = R ⋆ s`.
Split `t` into channels `τ^{(ρ')}_k = t_{ρ'+Mk}`; row `r` reads channel `r mod M` shifted by `⌊r/M⌋`.

*Correction to §96(l) `[X]`.* A family needs `M(λ)` of rank `≤ 1` with constant row space for all `λ`. Rows of **different**
channels share no entries and may be proportional with constant ratios; rows of the **same** channel (aliasing) are
proportional only if the channel is geometric (an evaluation functional), else they vanish. So the family subspaces are
`W_α(R, M) = {s : τ^{(r)} = α_r τ^{(j_0)}` on single-row channels, `τ^{(r)} = 0` on aliased channels`}`, a family of subspaces of
dimension `ρ + q + 1`, all carrying the same configurations at the same challenges `λ(P) = −⟨ℓ_u, v⟩/⟨ℓ_v, v⟩`. The cutoff
`a ≤ 2M − 1` is unchanged.

*Normal bundle `[P]`+`[T]`.* Linearising `A_P(s_u + λ s_v) = 0`: a deformation keeps `P` bad to first order iff
`A_P(du + λ_P dv) ∈ span{A_P s_v}` (`a − 1` conditions). In channel coordinates the condition for row `r` is the quadratic form
`Q_r(v) = ⟨δ_u^{(r)}, v⟩⟨ℓ_v, v⟩ − ⟨ℓ_u, v⟩⟨δ_v^{(r)}, v⟩` vanishing at `v(P)`; it vanishes identically iff
`δ^{(r)} = α_r ℓ`. Surviving deformations: `W × W` plus one direction per single-row channel `≠ j_0`; aliased channels none.
Measured (`p = 998 244 353`): `(N, M, a, q, ρ)` = (16,2,3,2,1): nullity `14, 12, 10, 9, 8, 8, …` (`k_0 = 5`); (32,2,3,2,1):
`14, 12, 10, 8, …` (`k_0 = 4`); (32,2,3,3,0): `16, 14, 12, 10, 8, …` (`k_0 = 5`); in each case the surviving space is exactly
`W × W` (`M = 2`, `a = 3`: the only other channel is aliased, as predicted), the threshold `k_0 ≈ (2D − 2 dim W)/(a − 1)` does not
grow with `N`, and a forced spread line gives the generic nullity `2D − (a − 1)K`. (`M = 4` cases, where the prediction is
`2 dim W + 3` at `a = 4` and `+2` at `a = 5`, pending.)

*Global converse for one family `[P]`.* For any line, configuration `P` is bad iff all `2 × 2` minors
`G_{ij}(v) = (M_u v)_i (M_v v)_j − (M_u v)_j (M_v v)_i` vanish at `v(P)`. Each `G_{ij}` has degree `≤ 2` in each quotient root, so if it
is nonzero it vanishes on at most `2q n^{q−1}` ordered tuples (Schwartz–Zippel with per-variable degree); if the line carries more
than `B = 2q n^{q−1}/q! ≈ (2q/n) C(n, q)` family configurations, every `G_{ij}` vanishes on `Y^q`, hence identically (degree `2 < n`;
Vieta is onto over the closure), so `span{M_u, M_v}` is locally linearly dependent: `M_u ∝ M_v` (one challenge or CA) or a
rank-one pencil with fixed column, i.e. `s_u, s_v ∈ W_α(R, M)` or a Schubert refinement. The bound is tight: `ev_g · ev_{g'}` vanishes
on the configurations through `g` or `g'`, a fraction `≈ 2q/n` (the capture cells).

*Measured `[T]`* (quotient level, 400 lines per case from random channel types: zero, proportional, evaluation at a quotient
point, evaluation elsewhere, random): `(n, q, M, a)` = (8,2,2,3): counts `{0, 1, 7, 28}`; (16,2,2,3): `{0, 1, 15, 120}`;
(16,3,2,3): `{0, 14, 105, 560}`; (16,2,4,4): `{0, 1, 15, 120}`; (16,3,4,5): `{0, 1, 14, 105, 560}`; (12,3,4,4):
`{0, 1, 10, 55, 220}`. **Every count is a Schubert value** `C(n − i, q − i)` (full family, captures through `i` points) or 0; the
full value occurs only for lines in `W_α`; the richest line not in any `W_α` is a single capture `C(n − 1, q − 1)`; no line outside
`W` exceeds `B`.

*Where it stops `[D]`.* At the prize `2q/n ≈ 0.97`, so the converse adds structure, not count. A support `E` is itself a family
with `R = E`, `q = 0`, so a line collecting many supports each from its own family is outside every per-family converse: that is
the spread side, now isolated as "many `q = 0` families on one line". The prize is not proved.

**(t) The census as thermodynamics, and the prize vacuum `[D]`.** For each dyadic scale `M` the census law of round note §260
reads as exact bit bookkeeping: entropy `S(M) = log₂ C(N/M + 1, D/M − ⌈a/M⌉ + 1)` (coherent configurations), energy
`E(M) = (⌈a/M⌉ − 2)₊ · log₂ r` (unabsorbed conditions, `log₂ r ≈ 254.86` bits each), free energy `F(M) = E(M) − S(M)`, count
`2^{−F(M)}`. Safety is `min_M F(M) ≥ −126.857` together with "no other states"; at `a* = 8193`, `F(8192) = −125.12` (1.74 bits above
the floor) and `M = 4096` is frozen out (`E ≈ 255`, `S ≈ 252`). The prime is an inverse temperature: each coincidence costs
`log₂ r` bits; at small `p` glass accidents are frequent (the temperature scan of (p)). As a function of scale the energy is a
staircase potential: zero for `M ≥ (a + 1)/2`, one step of `log₂ r` per halving below. Fold orbits (`x ↦ x²`) form the binary
tree of depth 20; cosets of `μ_M` are its shells; law subspaces are the eigenspaces of rotation by `μ_M` (crystal angular
momentum); `N | r − 1` is the closure (Bohr) condition and `v_2(r − 1) = 32` the ionisation depth.

*The Planck unit at `a* = 8193`:* length `M_P = 8192` (smallest coherent coset; `(a + 1)/2 = 4097` rounded up to a power of 2);
time 13 folds (to the 128-point quotient line); energy `log₂ r` per condition below it; entropy `log₂ C(129, 63) = 125.12` bits;
the `+1` is the hole at the ramified point. The excess `a` plays the role of `ħ`: lowering `a` to 8192 admits the `M = 4096`
layer at zero energy (the cliff).

*The prize vacuum:* the generic line (no bad challenges beyond the free count; glass fluctuations `≈ C(N, e)/r^{a−1} ≈ 0`).
Massless modes are the coherent families above the Planck scale (zero energy, appearing all at once on a law line);
massive modes are sub-Planck structure (`log₂ r` each, frozen out); correlated agreement is the trivial ordered phase; bad
primes (norm divisors) are vacuum instabilities where whole extra torsion cosets switch on. **The prize as vacuum stability:**
the massless modes one line can carry number at most the Planck-scale census `2^{125.12} < 2^{126.86}`, and there are no other
massless modes (no partially coherent, quasicrystalline states). Proved for the second clause: the massless modes that exist
are the law subspaces `W_α` and their Schubert cells, a line rich in one family lies in one, and one line carries one family;
open: many single-support families aligned on one line without symmetry (the spread side). The prize is not proved.

**(u) How the smooth domain samples additively `[P]`+`[T]`+`[D]`** (`adv/sidon.py`, the BLS12-381 scalar field `r`, generator 7).
*Multiplicatively* `μ_N` samples perfectly in every field: `Σ_{x ∈ μ_N} x^j = N·[N | j]` is character orthogonality, so it holds in
`F_r`; it gives the exact Fourier syndromes, the lossless fold and the sharp aliasing (the structured side). *Additively*, in
characteristic 0 the `ω^j` (`j < N/2`) are a basis of `Q(ζ_N)`, so the only `Z`-relations are antipodal `[P]`: `μ_N` is Sidon up to `±`
and its points are independent phases (the torus model, §95). Over `F_r`, reduction adds the relations `Σ h_j ω^j ∈ 𝔭`, the short
vectors of `𝔭`; the Gaussian count places the first at length `L ≈ 14–15` (`C(N/2, L)·2^L ≈ r`, §49c). `[T]` On the actual prime:
nontrivial solutions of `x + y = z + w` in `μ_N ⊂ F_r`: 0 at `N = 2^9, 2^{11}, 2^{12}` (distinct sums `N²/2` = 131 072,
2 097 152, 8 388 608, the maximum); of `x + y + z = u + v + w`: 0 at `N = 2^7, 2^8` (349 568, 2 796 288 distinct sums). `μ_N` is
`B_2` and `B_3` up to `±` there, with minimal additive energy. This is consistent with both freeness and randomness (random
predicts `≈ N^4/r` collisions), and it is not provable by norms (`L^{N/2} ≥ r` excludes nothing once `N/2` is large). `[D]` So:
short relations are absent (characteristic-0 freeness persists), long relations (`≥ 15` terms) must exist and should be random;
the incidence conditions sum over `e ≈ N/2` points, deep in the long regime, so the prize needs the long relations not to align
with any line. All structure an attacker can use is multiplicative (cosets, folds); additive coincidences are absent at short
range and random by every test at long range. The prize is not proved.

**(v) Normal bundle at `M = 4`: the moduli of `W_α` confirmed `[T]`.** Prediction of (s): surviving first-order deformations
`= 2·dim W + #(single-row channels ≠ j_0)`; aliased channels contribute none. Measured (`p = 998 244 353`): `(N, M, a, q, ρ)` =
(16,4,4,1,1): nullity 9 = 6 + 3 (family of 3, exhausted); (32,4,4,1,2): 11 = 8 + 3, stable over configurations 3–6;
(32,4,5,1,0): 6 = 4 + 2 (channel 0 aliased), stable over 3–8; (32,4,4,2,0): 9 = 6 + 3, stable over 5–28. Together with the
`M = 2`, `a = 3` cases (only other channel aliased: exactly `W × W`), every case matches: the surviving directions are the tangent
space of `Gr(2, W)` plus the moduli `α` of single-row channel ratios. (This run used the script before the `λ = ∞` fix; two
controls are off by one, the family nullities are unaffected.) The prize is not proved.

**(w) The Duursma zeta function of the line `[P]`+`[T]`+`[D]`** (`adv/duursma.py`). For a line `(u, v)` let `C' = C ⊕ ⟨u, v⟩`
(`[n, k + 2]`). A word `c + αu + βv` of weight `w ≤ D` is a projective challenge `λ` and a support `E`, `|E| = w`, with `s(λ) ∈ Π_E` and
all coefficients nonzero (unique by MDS), so `A_w(C') = (q − 1)·#{exact incidences}`: the low-weight distribution of `C'` is the
line's bad profile at every excess. Duursma: `W_{C'} = Σ_i p_i M_{n, d'+i}` (MDS enumerators), `P(T) = Σ p_i T^i`, `P(1) = 1`,
`deg P = n − d' − d'^⊥ + 2`, `Z(T) = P(T)/((1 − T)(1 − qT))`. `[T]` Validated by brute force at `n = 8`, `q = 17` (all `17^6` words of
`C'`): the incidence counts equal `A_w/(q − 1)` at every `w ≤ D`, the decomposition has zero residual at every weight. `[P]` Dual
distance: `d'^⊥ = k + 3` for a bad-free line, `k + 2` as soon as a bad support of size `≤ D − 2` exists (dual words vanishing on it
are orthogonal to `u + λ_E v` automatically), `k + 1` if the line lies in some `Π_E` with `|E| = D − 1` (law lines at `a = 3`). So
**a line is bad-free iff `C'` is MDS iff `P = 1`**, and the bad count is the constant term: `#{(λ, E) at weight d'} = p_0 C(n, d')`.

`[T]` Zeros (`N = 16`, `p = 998 244 353`, `D = 6, 7, 8, 9`, `a = 3`), in units `t = T√q`: every bad line has an **exceptional pair**
at `T ≈ 1/q` and `T ≈ 1` (`|t| ≈ 3.2·10^{−5}`, `3.2·10^4`), the `C' ↔ C'^⊥` partners, so Duursma's Riemann hypothesis fails for
these extended codes; the pair is the same for 5 forced challenges and 21 family challenges. Inner zeros separate the classes:
law lines (pinhole families: 21/35, 7/21, 28, 56 low-weight incidences) have one conjugate pair at `|t| = 1.13–1.61`, near the
critical circle; forced lines inside a near-CA plane a pair at `2.8–4.8`; forced spread lines a single real zero at `≈ 6·10^3`.
(The small brute-force case with two weight-2 incidences had both zeros exactly on `|t| = 1`.)

`[D]` Reading: the Duursma zeta packages the bad profile exactly (trivial on clean lines, count = constant term), and its
functional equation is the MacWilliams duality with the codimension-2 subcode of the dual GRS code (§93). RH for codes does not
bound the prize's counts (the exceptional pair is universal on bad lines), but zero positions classify lines: coherent families
sit near the critical circle, spread lines far from it. The budget `εq = 2^{126.86}` is essentially `√q = 2^{127.4}`: the prize's
bound sits at the square-root scale. (Sources: Duursma's definitions via W. Joyner's blog, which also attaches the cycle code
of a graph; local class field theory is Duursma's stated motivation; neither page gives `Q_2`-tower specifics.) The prize is
not proved.

**(x) Architecture `[C]`.** The plan is written in `notes/PINHOLE_DIRECTION_20261124.md` §5: four strata of lines with their Duursma
signatures (clean `P = 1`; coherent, inner zeros near the circle; near-CA; spread, inner zero far off), the exact coherent count
at the Planck scale where the margin is spent, and one analytic step for the spread stratum (needs only `≤ 2^{126}`, so it may
lose `poly(N)` and GRH constants), which requires a descent lemma to the 129-point quotient over `Z[ζ_256]`, then GRH for its Hecke
L-functions (all split `r` outside an exceptional set `𝓔`) and a finite certificate `r ∉ 𝓔`. The prize is not proved.

**(y) Descent, first results `[P]`+`[T]`+`[D]`** (`adv/descent.py`; `p = 998 244 353` and the hot prime 193).

`[P]` *Identity.* At scale `M` every support splits uniquely as `E = R ⊔ (full fibres Q)`, `Λ_E = R(X)Q(X^M)`, and with `t = R ⋆ s`
the bad condition is the quotient test `rank[M_u v(Q), M_v v(Q)] ≤ 1` (rows `j < a` of `t_{j+Mk}`); so
`Bad(ℓ) = ⊔_R {Q : v(Q) ∈ K_R(ℓ)}`. `[T]` E1: exhaustive check over all supports of every tested line (`N = 16`; `a = 3`,
`M = 2`; `a = 5`, `M = 4`): zero mismatches.

`[T]` *Where bad supports go* (E2–E4). Law lines: all bad supports in one residual class, one partial fibre (the hole), carrying
the full family (`21 = C(7, 2)` at `a = 3`; `3 = C(3, 1)` at `a = 5`). Forced, spread-over-2/3-fibre and hot-prime glass lines:
every bad support has **no full fibre** (`q = 0`, residual = the whole support, over 2–5 partial fibres), and every residual
class carries exactly one configuration. No amplification at the large prime except near-CA simplices (two lines with 7
challenges: six of the supports are all 5-subsets of one 6-point set). Families with a residual over several fibres do exist
(law lines with `ρ = 3` at `M = 2`, §96(l)) but are smaller, `C(n − #cos(R), q)`, maximal for the hole.

`[D]` *Consequence for the architecture (§96(x)).* Clustering of bad supports happens only through one residual's family
(per-family converse and one family per line, §96(s)); this side descends exactly to the quotient. The spread side does
**not**: its supports have no full fibre at the Planck scale, so it has no quotient structure and does not drop to degree `2^7`.
Refined descent target `[C]`: a sub-Planck support folds to a multiset on the quotient line (fibre occupancies `m_y`) plus an
intra-fibre pattern (which `m_y` of the `M` points of each fibre), i.e. the gauge/phase data of §96(e), characters of `μ_M`. The
incidence condition should factor as (quotient-multiset condition) × (character sums over `μ_M` cosets), the latter Gauss-type
sums of length `M = 8192`, which are Hecke Grössencharacter values at `𝔭` (Weil). That is where a GRH input would act: on
sums of length `M` attached to the quotient, not on a degree-`2^7` lattice. Next: derive this factorisation and test it. The
prize is not proved.

**(z) The zero test `[T]`+`[X]`** (`adv/zerotest.py`; `N = 16`, `D = 8`, `a = 3`). Zeros of `P_{C'}` in units `t = T√q`, the pole pair
(nearest `T = 1/q` and `T = 1`, universal on bad lines: the bad words cancelling the trivial poles of `Z(T)`) removed; fraction of
the remaining zeros within a factor 2 of the circle `|t| = 1`: law lines 100% at `p = 998 244 353, 97, 193, 257` (`|t| ≈ 1.24–1.26`);
capture cells 100% (`|t| = 1.02`); glass (random lines at the hot primes 97, 193, 257) 75%, 100%, 100% (`|t| ≈ 0.56–2.2`); clean
lines at the large prime `P = 1`; forced spread lines 3–9% (`|t|` from 1.8 to about 12 at small `p`, `≈ 4·10^3–2·10^4` at the large
prime); near-CA lines 0% (`0` and `≈ 4.5·10^3`). Coherent and random lines both sit on the critical circle; off-circle zeros mark
lines forced through chosen targets or lying in an `(e + 1)`-plane, even when their bad count is tiny (5 at the large prime).
`[X]` So "all zeros of `P_{C'}` on the circle" is false for safe lines and is not the safety criterion: the Duursma zeros classify
a line's geometry (coherent / random / forced / degenerate); the count is the constant term. The prize is not proved.

**(aa) Construction A theta series `[T]`+`[X]`** (`adv/theta.py`; `p = 17`, `n = 8`, `D = 4`, all `17^6` codewords of `C'`). For
`L = {x ∈ Z^n : x mod p ∈ C'}` and norms `m < 81`, `a(m)` counts codewords by the squared norm of their centred lift; the
Eisenstein (Siegel–Weil) average is `#{x ∈ Z^n : |x|² = m, x ≢ 0, |x_i| < p/2}·p^{(k+2)−n}`. The cusp part `a(m) − E a(m)` has
relative `L²` size 0.0080–0.0113 on every line, with no difference between bad lines (weight-2 words) and clean ones. `[X]` The
Construction-A theta series does not see the bad profile: over `F_p`, `p` odd, it depends on the symmetrised (Lee-type)
enumerator, i.e. on the size of lifted entries, and bad words have random-sized entries (norm `≈ e p²/12`). A theta series is a
function of the Hamming enumerator only when all nonzero symbols lift to units of one norm, i.e. `q ∈ {2, 3, 4}` (Gleason,
Broué–Enguehard); for the prize field no archimedean lattice carries the Hamming weights. The modular (π, e, i) bridge therefore
does not reach the count; the object that carries it is the non-modular Duursma polynomial (§96(w)). The prize is not proved.

**(bb) The refined descent: derivation `[P]`+`[D]`+`[C]`.** Scale `M`, quotient points `y = x^M` (`n = N/M`), fibres
`F_y = {x : x^M = y} = x_y μ_M`. A line's word at challenge `λ` is `U_λ = u + λv` (values on `μ_N`); syndromes `s_j = Σ_x U_λ(x) x^j`.

*(I1) Polyphase `[P]`.* `s_{ρ+Mk} = Σ_y y^k Ŵ_y(ρ)`, `Ŵ_y(ρ) = Σ_{x ∈ F_y} U_λ(x) x^ρ`: each residue channel `ρ` is the syndrome,
on the quotient line, of the quotient word `y ↦ Ŵ_y(ρ)`, and `Ŵ_y(·)` is the intra-fibre Fourier transform of `U_λ|_{F_y}`
(`x = x_y ζ^t`: `Ŵ_y(ρ) = x_y^ρ Σ_t U_λ(x_y ζ^t) ζ^{ρt}`).

*(I2) Supports as occupied fibres minus holes `[P]`.* For a support `E` let `Y` be its occupied fibres and `H = (∪_{y∈Y} F_y) ∖ E` its
holes (`|H| = |Y| M − e`). Since `∏_{x ∈ F_y}(X − x) = X^M − y`, `Λ_E(X) · Λ_H(X) = Q_Y(X^M)`, `Q_Y(Y') = ∏_{y ∈ Y}(Y' − y)`. A support is
"near-structured" when `H` is small (few holes: the pinhole/clique picture) and "sparse in fibres" when `H` is large.

*(I3) Badness in dual form, split by the quotient `[P]`.* `E` is bad at `λ` iff `Σ_x U_λ(x) x^{r+1} Λ_E(x) = 0` for `r = 0, …, a − 1`
(the Hankel rows written through the word). With (I2): `Λ_E(x) = 0` on `E`, `= Q_Y(x^M)/Λ_H(x)` off the occupied fibres, and
`= M x^{M−1} Q_Y'(x^M)/Λ_H'(x)` on the holes, so

  `Σ_{y ∉ Y} Q_Y(y) · Σ_{x ∈ F_y} U_λ(x) x^{r+1} / Λ_H(x)  +  M Σ_{h ∈ H} U_λ(h) h^{r+M} Q_Y'(h^M) / Λ_H'(h)  =  0.`

The first term is a quotient-weighted sum (weights `Q_Y(y)`, a quotient-line object) of fibre Cauchy transforms of the word
against the hole kernel `1/Λ_H`; the second is a sum of hole residues. With no holes (`H = ∅`, full fibres) it reduces to
`Σ_{y ∉ Y} Q_Y(y) Ŵ_y(r + 1) = 0`, the law-subspace (quotient) condition of §96(q). The holes are exactly the sub-Planck data.

*(I4) Multiplicative factorisation `[P]`.* For `x ∉ E ∪ H` and any multiplicative character `χ` of `F_r^×`:
`χ(Λ_E(x)) = χ(Q_Y(x^M)) · χ̄(Λ_H(x))` — a quotient factor times a hole factor. Counting bad supports by additive characters,
`#{(λ, E) bad} = Σ_λ q^{−a} Σ_{φ ∈ F^a} Σ_E ∏_x ψ(c_x Λ_E(x))`, `c_x = U_λ(x) Σ_r φ_r x^{r+1}`, and expanding each `ψ` through Gauss
sums, `ψ(z) = (q − 1)^{−1} Σ_χ G(χ̄) χ(z)` (`z ≠ 0`), turns the count into a sum over character assignments `{χ_x}` of
Gauss-sum weights `∏ G(χ̄_x)χ_x(c_x)/(q−1)` times sums over supports of `∏_x χ_x(Λ_E(x))`. **Fibre-invariant assignments**
(`χ_x = χ_y` on `F_y`) descend exactly: `∏_{x ∈ F_y} χ_y(x − e) = χ_y(±(e^M − y))` depends only on the quotient point of `e`, so these
terms are Jacobi-type sums on the quotient line. **Fibre-varying assignments** carry the intra-fibre phases; they produce sums
over `μ_M`-cosets of products `∏ χ_x(x − h)` over hole points, i.e. cyclotomic (Jacobi) sums of order `M` at the prime `r`.

*What this shows `[D]`.* The factorisation "quotient × intra-fibre character sums" is exact: (I1) on the word side, (I2)–(I3) on
the support side, (I4) at the level of characters. Two limits are visible. (i) The word `U_λ` is adversarial and enters every
point's coefficient `c_x`, so cancellation cannot come from the word; it must come from summing over hole patterns inside
cosets and over character assignments. (ii) The cosets have size `M = 8192 ≪ √r`, where Weil's bound on a single coset sum is
trivial, and the needed saving is exponential in the number of occupied fibres.

*Where the analytic input would act `[C]`.* Jacobi sums of order `M` at `𝔭` have absolute value exactly `√r` (Grössencharacter
values, Weil): they cancel only through their **phases**. The natural source of cancellation is equidistribution of those
phases as the characters vary — Deligne–Katz monodromy (unconditional, as for Gauss and Kloosterman angles) — applied to the
fibre-varying terms, with the fibre-invariant terms giving the quotient (structured) contribution. In that form the closing
step is a Sato–Tate/Katz statement for Jacobi sums of order `M` attached to `𝔭`, not GRH, and it would be unconditional if the
needed uniformity holds. Next: test (I3) numerically (it is an identity) and measure, at small `N` and `q`, the fibre-invariant
versus fibre-varying parts of the character expansion on structured, glass and forced lines. The prize is not proved.

**(cc) One forced target at a time `[T]`+`[X]`** (`adv/zero1.py`; `N = 16`, `D = 8`, `a = 3`, `p = 998 244 353`). Forced targets
(rotation-charged supports at random challenges, imposed linearly) added to a clean line or to a law line kept inside `W`.
Clean: 0 forced `P = 1`; 1, 2, 3 forced (profile `{5: 1}`, `{5: 2}`, `{5: 3}`): `deg P = 3`, exactly one inner zero off the circle at
`|t| = 5265.837, 5265.836, 5265.835`; with weight-6 extras (`{5: 3, 6: 3}`, `{5: 4, 6: 6}`): a conjugate pair at `|t| = 2.80`, `2.29`;
5 forced: the line falls into a tiny plane (degenerate), zeros far off. Law line: `{5: 21, 6: 35}`, pair at `|t| = 1.254`; plus one
forced target inside `W`: the family collapses (`{2: 1, 5: 15, 6: 20}` or `{1: 1, 6: 35}`) with low-weight degenerate words and
zeros far off (`|t| ≈ 600–1700`). `[X]` Off-circle zeros do not count forced incidences: the first forced target moves one zero
off the circle and further ones leave it in place (the count sits in the constant term). Forcing and coherence do not coexist:
one forced target destroys a family. The zeros classify (coherent/random on the circle; forced/degenerate off it); they do
not count. The prize is not proved.

**(dd) Jacobi phases and coset sums `[T]`; completeness as good reduction `[D]`** (`adv/jacobi.py`; primes `p ≡ 1 (mod M)` near
`2·10^4`, `M = 16, 32, 64`). *T1.* Jacobi sums `J(χ^a, χ^b)` of order `M` have `|J| = √p` to `10^{−14}`; their phases at a fixed prime
are **not** equidistributed: `|E e^{ikθ}|` for `k = 1..4` is `0.022, 0.21, 0.049, 0.25` at `M = 16` (random size 0.035) and `0.039` at
`k = 3`, `M = 64` (random 0.008). At one prime all `J(χ^a, χ^b)` come from one prime ideal of `Q(ζ_M)` (Stickelberger), so their phases
are Galois conjugates of one number; equidistribution in the Katz sense needs the prime or family to vary. *T2.* The objects of
the refined descent, coset sums `S = Σ_{t ∈ μ_M} χ(x − ct)` for a high-order `χ`, match independent phases: `E|S|²/M = 1.00–1.03`,
`E|S|⁴/M² = 1.92–2.16` (prediction `1`, `2 − 1/M`), uniform argument, indistinguishable from a random-`M`-set control (on average
over `(c, x)`; at `M ≈ p^{0.3–0.4}`, whereas the prize has `M = r^{0.05}`).

*Completeness `[D]`.* In characteristic 0 the torsion points of an incidence hypersurface lie on torsion cosets (Laurent;
effective bounds of Aliev–Smyth type): the structured zeros are complete there. At `r` an accident is a nonzero minor
`𝓡 ∈ Z[ζ_N]` with `𝔭 | (𝓡)`, i.e. `r | N(𝓡)` (`r` split): a divisibility condition, confirmed by §§263–264 (bad primes = norm
divisors). The only ramified prime is 2 (`Q_2(ζ_{2^n})` totally ramified), and every structured object — fold tower, cosets, the
hole at the ramified points `0, ∞` of `x ↦ x^M` — is 2-adic; accidents live at split primes dividing norms. On the moduli of lines
the components of the universal incidence scheme over `Z` are the law subspaces and their Schubert cells, and completeness at
`r` is good reduction: `gcd(r, Δ_N) = 1`, `Δ_N` the product of the norms of the reachable nonvanishing minors. `Δ_N` is out of reach
(degree `2^{19}`); a proof needs either a factorisation of the norms down the fold tower into certifiable pieces (works for the
structured side, which descends; the spread side does not) or a uniform `1/r` distribution of `r | N(𝓡)` (§95). The prize is
not proved.

**(ee) A Basel-like route `[P]`+`[T]`+`[C]`** (`adv/basel.py`). The dyadic Basel proof: the double-angle identity
`csc²x + sec²x = 4 csc²(2x)` (the fold) gives exact finite sums over the `2^n`-th roots of unity,
`Σ_{ζ ∈ μ_N, ζ ≠ 1} 1/((1 − ζ)(1 − ζ^{−1})) = (N² − 1)/12`, and a Euclidean squeeze (`sin x < x < tan x`) passes to `π²/6`. `[P]`/`[T]` The
finite identities are polynomial identities with denominator 12, so they hold in every field containing `μ_N` with 12
invertible: verified in the BLS12-381 scalar field for `N = 2^4, 2^8, 2^{12}, 2^{16}, 2^{20}` (also `Σ 1/(1 − ζ)² = −(N − 1)(N − 5)/12`).
`[C]` A Basel-like proof of the prize would write the line's bad count (or a generating function for it) as a symmetric rational
expression summed over `μ_N` with denominators independent of `N`: its value in `F_r` would equal the characteristic-0 value (the
structured count) for every prime not dividing those small denominators, so accidents could occur only at tiny primes and
the good-reduction condition `gcd(r, Δ_N) = 1` (§96(dd)) would hold automatically. The obstruction is that the bad count is an
existence count, not a free sum; the exact identities so far (MacWilliams, Duursma, the census) convert existence into sums
only on the structured side. Candidate tools for the conversion: the Fermat delta `δ(z) = 1 − z^{r−1}` with orthogonality over
`μ_N` (Chevalley–Warning / Ax–Katz type identities on subgroup grids), and the Combinatorial Nullstellensatz. The prize is not
proved.

**(ff) The Fermat delta with orthogonality `[P]`+`[T]`+`[X]`** (`adv/fermat.py`). With `δ(z) = 1 − z^{r−1}` and
`Σ_{λ ∈ F_r} λ^m = −[(r − 1) | m, m > 0]`, the challenge is eliminated exactly: `I(ℓ) = Σ_E Σ_λ ∏_j δ(A_j + λB_j) = Σ_E ∏_{i<j} δ(G_{ij}(E))`
(`G_{ij} = A_iB_j − A_jB_i`; at `a = 1` the inner sum is `B^{r−1}`), up to CA corrections. The support sum then uses `μ_N`:
`Σ_{|E|=e} ∏_k Λ_E(X_k) = [t^e] ∏_{x ∈ μ_N}(1 + t ∏_k (X_k − x))`, a resultant with `X^N − 1`, evaluated exactly by iterating the Graeffe
fold `∏_{x ∈ μ_N} g(x) = ∏_{y ∈ μ_{N/2}} g(√y) g(−√y)` (e.g. `Σ_E Λ_E(X) = [t^e]((1 + tX)^N − t^N)`): the Basel mechanism. `[T]` Exact at
`N = 16`, `D = 6`, `a = 2`: at `p = 97` the formula returns the true counts 15, 22, 21, 14; at `p = 17` it returns 4, 0, 0 for true
counts 106, 136, 136. `[X]` as a bound: the identity has degree `≈ 2(r − 1)` in the locator coefficients (evaluation as hard as the
count), and it determines the count only mod `r` (Chevalley–Warning / Ax–Katz give congruences, not sizes). It would fix the
count if `I(ℓ) < r` were known, which is the statement to be proved; Chevalley–Warning's vanishing needs more variables than
the total degree, which fails here (`e` points, degree up to `2e`). The prize is not proved.

**(gg) Euclidean geometry, the squeeze, and the compression test `[P]`+`[T]`+`[D]`** (`adv/euclid.py`, `adv/compress.py`).
`[P]`/`[T]` *Smooth norms.* `ζ^a − ζ^b = ζ^a(1 − ζ^{b−a})` and `N(1 − ζ^k)` is a power of 2 (checked for all `k` at `N = 16, 32`): every
Vandermonde minor on `μ_N` is a `{2}`-unit, so MDS holds at every odd prime. Accidents need sums of `{2}`-units.
`[T]` *Accidents versus glass* (`N = 16`, all 7444 nonzero concurrency integers `α = det[[1, a+b, ab], …]` up to rotation): split
primes dividing some `N(α)`: 17 (1812), 97 (96), 113 (64), 193 (8); every split prime from 241 to 2000 divides none, against a
glass prediction `#α·φ/p` of 30–250 each (total observed 1980, predicted 7487). `[P]` *The squeeze:* `𝔭 | α ≠ 0` forces
`p ≤ |N(α)| = ∏|σ(α)|`; here `|N(α)| ≈ 2^{10}`, so large primes cannot divide. With `|σ(α)| ≈ √L` (`L` the coefficient length) an
accident at `r` in a subfield of degree `d` needs `(d/2) log₂ L ≥ log₂ r = 255`: at degree 128 (the Planck quotient `Q(ζ_256)`) this
excludes relations shorter than `≈ 16` terms (matching `s(𝔭) ≈ 15`), and at degree `2^{19}` it excludes nothing. Cyclotomic units
`(1 − ζ^t)/(1 − ζ)` have a near-orthogonal log basis (Gram condition number 9.2 at `N = 16`, as in Cramer–Ducas–Peikert–Regev);
unit-reduced accident and non-accident minors look alike (spread 0.49 versus 0.43).

`[T]` *Compression test* (relative norms down the tower, `α ↦ α(x)α(−x) = β(x²)`, the fold; `N = 16`: 300 + 300 minors; `N = 32`:
150 + 150). The norm is invariant; what increases under each fold is the **per-conjugate height** `log₂|N|/d`, which doubles
exactly (accident minors at `N = 16`: `1.63 → 3.25 → 6.51 → 13.01`; at `N = 32`: `1.37 → 2.74 → 5.47 → 10.94 → 21.88`), together
with the coefficient length (Graeffe root-squaring). Accident minors have larger norms (`log₂|N| = 13.0` versus `8.6` at `N = 16`;
`21.9` versus `15.6` at `N = 32`) and live in the full field (conductor `N` for 299/300 and 150/150), while ~10% of non-accident
minors lie in proper subfields (conductor 2–16); no subfield minor had an accident. `[X]` Folding by relative norms does not
compress: it concentrates the same total height into fewer conjugates. `[D]` The two increasing quantities and their critical
rungs: the coset size `M = 2^j` (structure), critical where the `a` rows stop aliasing (`a ≤ 2M − 1`, the Planck rung 13 at the
prize), and the per-conjugate height (arithmetic), where an accident at `p` is possible only once the total height reaches
`log₂ p` (255 bits at the prize). Minors that become structured (low conductor) at the Planck rung live in small degree, so
their height stays below 255 bits unless they are long; full-field (spread) minors carry heights far above 255 bits, where the
squeeze is silent. The prize is not proved.

**(hh) In-fibre cancellation `[T]`** (`adv/infibre.py`, `N = 16`). Quotient pattern of a support = occupied fibres and occupancies
`m_y`; intra-fibre choice = which `m_y` points of each fibre (at `M = 2`, the `Z/2` gauge sign of each singleton). Independence of
badness from the intra-fibre choice predicts Poisson statistics over patterns. Glass lines (`a = 2`, `M = 2`; 10 lines each):
`χ²/dof = 0.95, 0.99, 1.24` at `p = 97, 193, 257` (454, 224, 182 bad supports), patterns holding `≥ 2` bad supports `32 / 7 / 10`
against Poisson `34.9 / 9.4 / 6.7`. Forced spread lines (`a = 3, M = 2` and `a = 5, M = 4`, all primes): `χ²/dof = 0.62–0.84`, multi-hit
patterns at the Poisson level at the large prime. Law lines: strong concentration on particular patterns (`χ²/dof = 4.3–4.6` at
`M = 2`, `20.9` at `M = 4`) but **exactly one** bad support per pattern (0 multi-hit patterns against Poisson 6.5 at the large prime).
`[D]` Spread structure is an independent gauge: given the quotient pattern, the intra-fibre choice carries no coherence (the
in-fibre cancellation hypothesis of (bb), on average). A coherent family is a deterministic gauge selection: one intra-fibre
choice per quotient configuration, fixed by the challenge law. This is average-case evidence at small `N`; the prize needs the
worst case over lines. The prize is not proved.

**(ii) Gauge correlation: what is proved and what it reduces to `[P]`+`[D]`+`[C]`.** At `M = 2` a support in a fixed quotient pattern
with `s` singleton fibres is a sign vector `ε ∈ {±1}^s`, and `Λ_ε(X) = Σ_{S ⊆ Y} (−1)^{|S|} ε_S (∏_{y ∈ S} x_y) X^{e−|S|}` is multilinear in the
signs, so the bad conditions are multilinear polynomials on the sign cube; "many correlated bad `ε` without coherence" is the
multilinear inverse Littlewood–Offord problem over `F_r`, equivalent to the spread problem (§91, determinantal Halász).

`[P]` *Gauge-flip lemma.* If `E, E'` are bad at `λ ≠ λ'` with `|E ∖ E'| ≤ a`, then `|E ∪ E'| ≤ D`, the moment vectors of `E ∪ E'` are
independent (MDS), `Π_E, Π_{E'} ⊂ Π_{E ∪ E'}`, and the line (through two points of that subspace) lies in `Π_{E ∪ E'}`: correlated
agreement at radius `e + |E ∖ E'| ≤ D`. If `λ = λ'`, uniqueness of the representation gives `s(λ) ∈ Π_{E ∩ E'}`, a lower-weight
incidence. *Corollary:* on a line that is not near-CA at any radius `≤ e + a`, bad sign vectors within a pattern form a code of
Hamming distance `≥ a + 1`, and bad supports across patterns are pairwise far (`|E ∖ E'| ≥ a + 1`). This is a pairwise constraint
and yields only Johnson-type (constant-weight code) counts, the barrier of §41.

`[C]` *What remains:* no line has many pairwise-far bad sign vectors satisfying the multilinear conditions without coherence.
Degree-1 inverse Littlewood–Offord (Tao–Vu, Nguyen–Vu) would give generalized arithmetic progressions among the coefficients,
and among 2-power roots of unity the only additive relations are antipodal (coset structure = coherence); but the conditions
have sign degree up to `e`, where only weak polynomial Littlewood–Offord results exist (Meka–Nguyen–Vu; Razborov–Viola for low
degree). Proposed route: linearise by the fold (polyphase lowers the sign degree level by level) and apply the degree-1
inverse theorem at each level; the obstacle is that each fold doubles coefficient heights (§96(gg)) and inverse theorems lose
polynomially per level. The prize is not proved.

**(jj) Fold linearisation of the gauge `[P]`+`[C]`.** At `M = 2`, a support with full pairs and `s` singletons (signs `ε_y`, point
`ε_y x_y`, `y = x_y²`) has, by polyphase, even channel `s^{(0)}_k = Σ_{y ∈ Y} a_y y^k` and odd channel
`s^{(1)}_k = Σ_{pairs} b_y y^k + Σ_{singles} ε_y x_y a_y y^k` (`a_y = w(x) + w(−x)`, `b_y = x(w(x) − w(−x))`): the signs enter linearly, in the odd
channel only. Unknowns `(a, c = εa, b)`: `2|Y|`; equations `D`; the solution space at fixed `λ` has dimension `s − a`.

`[P]` *Absorbed regime `s ≤ a`.* `|Y| ≤ D/2`, so the even channel determines `a` (MDS on the quotient line); the odd channel is then
the linear system `Σ_{singles} ε_y κ_y ≡ t` modulo the pair vectors, `κ_y = x_y a_y (y^k)_{k < D/2}`, and the projected `κ_y` are linearly
independent (`s + #pairs ≤ D/2`, MDS). **At most one bad sign vector per challenge and quotient pattern.** This proves the
deterministic gauge selection measured on law lines in (hh) (one bad support per pattern).

`[C]` *Spread regime `s > a`.* The even channel leaves an `(s − a)`-dimensional affine space `A_λ` of `(a, c)`, and badness asks `A_λ`
to meet the cross variety `{c_y = ±a_y}` (a product of line pairs, one per fibre plane): a bilinear condition, not a degree-1
Littlewood–Offord problem. Each sign pattern is a codimension-`s` subspace, generically costing `a` conditions on the line (the
glass law); correlated sign patterns would be an affine space meeting many of the `2^s` sign subspaces. A second fold does not
help directly (the even channel at level `N/2` has negative excess `(a − s)/2`). The open core as an incidence question: how many
of the subspaces `{c = εa}` can one affine `(s − a)`-space meet, uniformly over lines; candidate tools are polynomial-method
incidence bounds over `F_r` for small configurations (Rudnev's point–plane theorem, Guth–Katz). The prize is not proved.

**(kk) Rudnev's point–plane bound against the spread incidence `[D]`+`[X]`.** Rudnev: `m` points and `n` planes in `F_p^3`, `m ≤ n`,
`m = O(p²)`: `I ≪ m√n + km` (`k` the maximal number of collinear points), the real bound transported to small configurations over
`F_p`. Our incidence (from (jj)): parametrise `A_λ` by `(z, λ) ∈ F^d`, `d = s − a + 1`; `c_y = ε_y a_y` is "the point lies on `H_y^{ε_y}`", so
bad sign vectors are the `s`-rich points of an arrangement of `2s` paired hyperplanes in dimension `s − a + 1` (one hyperplane from
each pair), and the gauge-flip lemma says two rich points share at most `d − 2` hyperplanes. `[X]` as a route: (i) dimension and
regime are wrong (few hyperplanes in high dimension, points of extreme richness; projecting to `F^3` destroys the concurrences);
(ii) the bound is field-blind in its range of validity, and over `R` or `C` paired arrangements with an involution symmetry have
exponentially many `s`-rich points (at `a = 1` all `2^s` choices are concurrent, the excess-1 quotient), so it cannot fall below
the structured counts; (iii) it cannot produce the arithmetic factor `r^{−(a−1)}` per sign pattern, and polynomial bounds summed
over `≈ 2^N` patterns are useless. `[D]` What the incidence form gives: the remaining statement is a symmetry-or-genericity
dichotomy for arrangements — at the prime `r`, a line's paired arrangement has no `s`-rich points beyond those forced by an
involution symmetry, except at rate `r^{−(a−1)}` each — the Manin–Mumford dichotomy on the arrangement side; the arithmetic input
must come from the prime (§95 or the in-fibre phases of (bb)), not from incidence combinatorics. The prize is not proved.

**(ll) Low-rank Elitzur via monodromy `[P]`+`[T]`+`[C]`.** `[P]` *Obstruction:* at a split prime every bad `(λ, E)` is `F_r`-rational
(supports are sets of points of `μ_N ⊂ F_r`), so Frobenius acts trivially on the fibre of the incidence cover over the Grassmannian;
Chebotarev-type monodromy carries no information there. The relevant monodromy is geometric, in the support torus: for the
family `X = {(ℓ, z) : ℓ ∈ σ_z}` with fibres the incidence hypersurfaces `V_ℓ ⊂ T^e`, bad supports are torsion points of `V_ℓ`, and the
dichotomy is an unlikely-intersections statement in a family (Zilber–Pink, Bombieri–Masser–Zannier): parameters `ℓ` where `V_ℓ` has
many torsion points off its torsion cosets (the symmetries the line respects) are rare. `[D]` *Chebotarev-extremal heuristic:* if
the spread part behaves like fixed points of random elements of a large group (Poisson per line) over `≈ r^{2D−4}` lines, the
best line has `k` with `k! ≈ r^{2D−4}`, i.e. `k ≈ (2D − 4) log r / log k`, the order of the free count. Rigour would need an effective
Chebotarev / Lang–Weil bound over the Grassmannian whose error term carries Betti numbers `≈ C(N, e)`: the recurring obstruction.

`[T]` *Exhaustive check* (the `μ_8` census of (f): all lines of `P^3(F_p)`, `D = 4`, `a = 2`, `p = 41, 73, 89, 97, 113`). Observed versus
Poisson(mean)×#lines: `k = 5`: `600` at every prime versus `1670 → 969`; `k = 6`: `280` at every prime versus `187 → 39.8`; `k = 3, 4` grow
with `p` (one-parameter structured families, lines in the planes through three domain points) above Poisson. The Poisson tail
scales like `p^{4−k}` (line space of dimension `2D − 4 = 4`, mean `∝ 1/p`) and vanishes for `k ≥ 5`; the tail beyond the free count
`2(D − 2)/(a − 1) = 4` consists only of the `p`-independent rigid strata. This is the low-rank Elitzur dichotomy over every line: a
4-parameter family of lines pins about 4 points by chance, and more only through a symmetry it respects. Exhaustive at `μ_8`,
not proved. The prize is not proved.

**(mm) Information reading, and "only" below the squeeze `[P]`+`[D]`+`[C]`.** *Reading `[D]`:* challenge = 255-bit message; security
`= 255 − log₂|Bad|` bits; census = entropy `log₂ C(129, 63) = 125.12` bits of the coherent configurations; one field condition costs
`log₂ r ≈ 254.86` bits; a line carries `(2D − 4) log₂ r` bits of freedom, an independent incidence costs `(a − 1) log₂ r`, so a line buys
at most the free count `(2D − 4)/(a − 1)` incidences by its own freedom (the exhaustive `μ_8` tail of (ll)); glass is negative
information (`≈ 2^{20}` bits of support entropy against `≈ 2·10^6` bits of cost at the prize); coherence is compression
(rigidity: `≈ D/(a − 1)` members determine a whole family; fixed gauge `H(choice | pattern, bad) = 0`, spread gauge `I ≈ 0`). The
open core as a conservation law: shared information between incidences exists only through algebraic dependence of their
conditions, and on `μ_N` only dyadic dependences are free.

`[P]` *Theorem A.* For `k` incidences with `(a − 1)k > 2(D − 2)`, a common transversal line exists iff a finite system of transversal
resultants `𝓡_i(E_1, …, E_k)` vanishes; the `𝓡_i` have integer coefficients in the domain points, so lie in `Z[ζ_N]` and do not
depend on the line. If the supports have no common transversal in characteristic 0 and some nonzero `𝓡_i` lies in a subfield of
degree `d` with house `H` and `H^d < r`, then no line over `F_r` meets all `k` planes: an `F_r`-transversal forces `𝓡_i ∈ 𝔭`, and
`r ≤ |N(𝓡_i)| ≤ H^d < r`. So a shared bit is either free (a characteristic-0 dependence: structure, counted by the census) or costs
`log₂ r` bits through `𝔭 | 𝓡_i ≠ 0`, impossible when `𝓡_i` is small. Together with the gauge-flip lemma (ii), the per-family converse
(s), the absorbed-regime gauge selection (jj) and the `{2}`-unit Vandermonde minors (gg), "only" is proved for every dependence
witnessed by a small integer. `[C]` Unproved: spread tuples, whose resultants live in degree `2^{19}` with `H^d ≫ r`; closing needs a
descent of resultants to a sub-configuration with small norm (not available from norms, (gg)) or a uniform `1/r` distribution of
`𝔭 | 𝓡` (§95, (dd)). The prize is not proved.

**(nn) Sector resultants and the squeeze at the prize prime `[P]`+`[T]`** (`adv/sector.py`). *Naturalness, sector form.* Within one
channel of the fold the incidence minors are quotient Vandermondes, `{2}`-units, never divisible by an odd prime: each sector is
MDS at every odd prime. Odd primes enter through transversal resultants of several incidences on the quotient line, which at
the prize's Planck quotient `μ_{N/M} = μ_{128}` live in `Q(ζ_{128})`, of degree 64 (not `2^{19}`).

`[P]` *Certificate.* A pencil-concurrency integer `α = det[[1, a+b, ab], [1, c+d, cd], [1, e+f, ef]]` (fibre size 2, quotient points)
has at most 12 monomials, so `|σ(α)| ≤ 12` and `|N(α)| ≤ 12^{64} ≈ 2^{229.4} < r ≈ 2^{254.86}`; by the product formula `𝔭 ∤ α` unless `α = 0`.
**Every fibre-size-2 concurrency that holds over `F_r` on the Planck quotient `μ_{128}` holds in characteristic 0** (structure). This
is Theorem A (mm) applied in one sector at the actual BLS12-381 prime. `[T]` Sample of 20 000 such `α` on `μ_{128}`: max `|σ| = 10.3`,
`log₂|N|` median 55.6, max 122.4; one vanished in characteristic 0. On `μ_{256}` (degree 128) the house threshold is `3.98`, so the
crude bound does not certify (sample max `log₂|N| = 186.9 < 254.86`).

*Limits.* Monomial bounds for fibre-size-`t` pencil resultants (3×3 minors of the `3 × (t + 1)` locator matrix): `L = 12, 54, 576, 3000`
for `t = 2, 3, 4, 5`; the squeeze on `μ_{128}` needs `L < 15.8`, so only `t = 2` is certified; larger sector resultants need sharper
house bounds than monomial counts. The spread side involves resultants coupling channels (the gauge), not single-sector ones.
The prize is not proved.

**(oo) The mechanism: arithmetic naturalness on the orthogonal 2-adic tower `[P]`+`[T]`+`[C]`** (`adv/energy.py`). `[P]` In
`Z[ζ_{2^k}]` the power basis is orthogonal under the canonical embedding, so `Σ_σ |σ(α)|² = φ ‖c‖₂²` (Parseval; `c` the coefficient
vector), and by AM–GM `|N(α)| ≤ ‖c‖₂^{φ}`: an accident (`𝔭 | α ≠ 0`, `|N(α)| ≥ r`) needs energy `‖c‖₂² ≥ r^{2/φ}`. This squeeze is quadratically
stronger than the house bound: at the Planck quotient `μ_{128}` (`φ = 64`) the threshold is `‖c‖₂² < 249.7`. `[T]` Parseval holds to
`10^{−12}` on all sampled minors. Sector resultants on `μ_{128}` (3×3 minors of fibre-size-`t` locator matrices): `t = 2`:
`‖c‖₂² ≤ ‖c‖₁² ≤ 144 < 249.7` for every configuration `[P]` (certified, with room); `t = 3`: sample max 124 (certified on the sample;
the worst case needs a collision bound on 54 monomials, crude bound 2916); `t = 4`: sample max 1916, not certified by energy
(sampled `log₂|N| ≤ 204.2 < 254.86`, AM–GM loses).

`[D]` *The mechanism.* Structure is characteristic-0 dependence (dyadic, free). An accident needs a nonzero cyclotomic witness of
norm `≥ r`, i.e. energy `≥ r^{2/degree}` on the orthogonal tower. The fold localises witnesses into sectors of degree
`N/(2M) = 64`, where the cost is unaffordable for small witnesses, so coherent structure at the Planck scale is exactly the
characteristic-0 structure and the census is exact. `[C]` *Open:* spread witnesses couple channels through the in-fibre data and
live in degree `2^{19}`, where the threshold `r^{2/2^{19}} ≈ 1.0007` is met by every nonzero witness; closing needs energy
localisation — a spread accident's witness splits by the fold into sector witnesses of bounded energy. The prize is not proved.

**(pp) Energy localisation for spread witnesses: equivalent to the core `[X]`+`[P]`+`[D]`.** Statement sought: every spread accident
at `r` (tuple of supports with no full fibre at the Planck scale, transversal resultant `𝔭 | 𝓡 ≠ 0`, degree `2^{19}`) is witnessed in a
sector (degree `≤ 64`, energy `< r^{2/64}`). `[X]` Strong form (the witness lies in a sector subfield up to a unit): false at small
primes — accident minors at `μ_16`, `μ_32` have full conductor (gg) and divide 17, 97, 113, 193, …; at `r` it restates "no spread
accidents". Via norms: false (gg; relative norms keep the norm and double the height). Via sectors: vacuous for spread supports
(they occupy almost every fibre, `|Y| > D/M`, so single-channel quotient conditions are underdetermined; the content is in the
coupling). So localisation for spread witnesses is equivalent to "no spread accidents at `r` beyond glass", the open core.
`[P]` Galois averaging: `𝓡` is an integer polynomial in the support points, so `σ_t(𝓡(E)) = 𝓡(E^t)` and Galois permutes configurations;
hence for any configuration type `#{E : 𝔭 | 𝓡(E)} ≤ Σ_{orbits} log|N(𝓡)|/log r`, i.e. the accident fraction is `≤ log₂‖c‖₂ / log₂ r` — the
squeeze for small energy, and only a `1/log r` saving in full degree (as in §38), on average over configurations, not over lines.
`[D]` Heuristically spread accidents at the prize have expectation `≈ 2^{−10^6}`, but `r` is fixed: averaging tools (glass, Galois,
Chebotarev) do not give a worst case at one prime, and worst-case tools (squeeze, incidence bounds, inverse theorems) do not reach
full degree. The prize is not proved.

**(qq) The framework that sees the open core: good reduction of a constructible stratification `[P]`+`[D]`+`[C]`.** Let `𝒳 → Gr(2, D)`
be the universal incidence scheme over `Spec Z[ζ_N]` (points: line, challenge, support with the syndrome in the support's plane), and
stratify the Grassmannian of lines by the number of bad challenges. The generic fibre (characteristic 0) is the structured
world: law subspaces and Schubert cells as strata, torsion cosets as point counts. `[P]` By constructibility and generic flatness
(EGA IV) the stratification is constructible over `Z`: outside a finite set `S` of primes the `F_p`-stratification is the reduction
of the characteristic-0 one. The prize is `𝔭 ∉ S` (good reduction at the BLS prime). Lines need not lift: every `F_r`-point of the
Grassmannian lies in the reduction of some stratum. *Primes:* 2 (totally ramified) is where `μ_N` collapses (`ζ ≡ 1 mod (1 − ζ)`) and
is the source of all structure (fold = Frobenius lift at 2, the 2-adic tree, cosets, the hole at the ramified points, Lubin–Tate,
`{2}`-unit Vandermonde minors); split primes `p ≡ 1 (mod N)` are where `μ_N` reduces faithfully (étale), and the only question is the
incidence (bad split primes divide norms of transversal resultants, §§263–264); non-split primes are irrelevant; `r` is split
with `v_2(r − 1) = 32`. *Equivalent forms:* matroid good reduction of the transversal matroid of the moment vectors of `μ_N` on
everything a line can reach; non-degeneration of the discriminant (dual variety) of the secant arrangement at `𝔭`; local
constancy of `R^i f_*` of the incidence family at `𝔭` (smooth and proper base change); `𝔭` not dividing the leading coefficients of a
Gröbner basis over `Z[ζ_N]` (`Δ_N`). `[C]` *Why it does not close:* arithmetic Bézout (Philippon; Krick–Pardo–Sombra) bounds the
product of the bad primes by `exp(degree × height)`, with degree `≈ C(N, e)`, so `S` may contain astronomically large primes and
nothing excludes `r`. Proved good-reduction pieces: structured strata (exact census; pencil sector resultants below `r` on `μ_{128}`)
and the pairwise and single-family parts (MDS, gauge-flip lemma, per-family converse). Open: good reduction of the spread
strata, whose defining integers live in degree `2^{19}`. The prize is not proved.

**(rr) Qubit reading `[P]`+`[T]`+`[C]`** (`adv/qubits.py`). `μ_N` with `N = 2^{20}` is a 20-qubit register (index in binary); a word is a
20-qubit vector; syndromes are band amplitudes of the QFT over `Z/2^{20}`; a coset of `μ_M` (a fibre) fixes the low `log₂(N/M)` qubits
and frees the high `log₂ M` qubits (a subcube); the Planck cut at `M = 8192` is 7 low qubits (the 128 quotient points) | 13 high qubits;
a support is `|E⟩ = Σ_{k ∈ E} |k⟩`; one fold is one QFT layer (Hadamard plus controlled-phase twiddles); residue channels are the
operator-Schmidt components of the band-limited QFT across the Planck cut (`ω^{(N/M) j u}` depends on `j mod M`). `[P]` Full-fibre unions
have Schmidt rank 1 across the cut, pinhole families (full fibres plus a residual in one fibre) rank `≤ 2`. `[T]` Bad supports on law
lines: all rank 2 (`N = 16`, `M = 4`), all rank 1 (`N = 32`, `M = 4` and `M = 8`), against base rates of ranks 2–4 (e.g. 69% rank 3 at
`N = 16`); bad supports on forced lines follow the base rate (ranks 2–4). Coherence is low entanglement across the Planck cut;
spread is entangled. `[D]` The cyclic group forces the QFT twiddles (the carries of `Z/2^{20}`, the Gauss-period phases); over
`(Z/2)^{20}` with the Walsh–Hadamard transform (additive / binary domains, BKR) the transform is a tensor product without twiddles,
every incidence factorises and lists blow up past Johnson. `[C]` Open core in this language: a line is a rank-2 pencil and cannot
align with many supports entangled across the Planck cut; candidate tool: slice rank / the polynomial method on qubit tensors
(Croot–Lev–Pach, Ellenberg–Gijswijt, Tao's slice rank, native to `(Z/4)^n`, `(Z/2)^n` registers). The prize is not proved.

**(ss) Planck units, the black hole, and the prize as a Bekenstein bound `[D]`.** At `a* = 8193`, rate ½: length `M_P = 8192` points
(13 high qubits); time 13 folds; energy `log₂ r ≈ 254.86` bits per unabsorbed condition; temperature `∝ 1/log r` (small primes hot);
entropy `log₂ C(129, 63) = 125.12` bits; `ħ ↔ a` (`M_P ≈ a/2`; `a = 8192` unlocks `≈ 127` bits); speed of light = the Nyquist line `a = 2M`
(coherent families inside the cone `a ≤ 2M − 1`, aliasing outside); propagation one qubit per fold (the 2-adic tree). *Black hole:*
forcing more incidences than a line's freedom (the free count) collapses the line into one secant plane — correlated agreement,
every challenge bad (entropy `≈ 255` bits, the maximum), allowed by the definition and hiding the sub-Planck structure (the forcing
outcomes "closed pinhole ⇒ CA", "twisted rays ⇒ CA", degenerate lines). Horizon radius = agreement radius (a line inside `Π_F`,
`|F| = e + 1, e + 2, …`, is near-horizon); Hawking radiation = the near-CA simplex (at most `C(|F|, e)` extra incidences, nothing
coherent). *Bekenstein form of the prize:* a line that has not collapsed into correlated agreement carries at most the census
`2^{125.12}` bad challenges; exceeding it forces collapse — the MCA proximity gap. Proved: collapse under pairwise packing
(gauge-flip lemma) and the structured matter at the census; open: incoherent sub-Planck matter. The prize is not proved.

**(tt) The polynomial method with multiplicities: Waldschmidt results and the base locus `[T]`+`[C]`** (`adv/baselocus.py`; scratch
runs `wald/`). Waldschmidt runs (blind predictions W1–W3 written before): `N = 8`, `m = 7`, `d = 47`: nullity 0, so `α(I^{(7)}) = 48` (W1);
`m = 8`, `d = 55`: nullity 114, so `α(I^{(8)}) ≤ 55` (W2; `d = 54` unfinished); `N = 16`, `m = 4`, `d = 58, 59`: nullity 0, so
`α(I^{(4)}) = 60 = 15·4`, no drop (W3). Base locus of the two degree-48 forms in `I^{(7)}` at `N = 8` (`p = 2 097 097`): random, forced
(2–3 targets), law and near-CA lines lie outside it and meet `≤ 4` secant lines (`≤ ⌊48/7⌋ = 6`, the exhaustive census maximum at every
good prime); the one line found inside it is degenerate (through a moment point `h_x`, meeting 13 secant lines, 7 of them at `h_x`). At
`N = 8` the multiplicity method proves the right maximum off the base locus. `[C]` The prize reduces (§40 off-base-locus theorem) to
the base-locus structure theorem: every `F_r`-line in `Bs(I_U^{(m)})_d` is structured; this session's candidate is the law
sub-Grassmannians `Gr(2, W_α)`, their Schubert cells and the near-CA/degenerate lines. With `m = 1` the statement is circular (base-locus
lines are those with more than `d` bad points); the content is the multiplicity gain (`α(I^{(m)})/m` below generic), observed at
`N = 8` (`48/7`) and absent at `N = 16` up to `m = 4`. The prize is not proved.

**(uu) The base-locus structure theorem: equivalent to the spread bound; the literature that studies it `[D]`+`[C]`.** Statement: for
some `m`, `d` with `d/m ≤ 2^{126}`, every `F_r`-line in `Bs(I_U^{(m)})_d` is structured (law, Schubert, near-CA). (1) It is equivalent to the
spread bound: a spread line with more than `d/m` incidences lies in the base locus (§40 read backwards). (2) Explicit forms have
the wrong degree: covering-design products `∏ H_{E'}` (`|E'| = D − 1`) have base locus only lines inside some `Π_{E'}` (near-CA at radius
`D − 1`) but degree `≈ C(N, e)/C(D − 1, e)`. (3) Forms of the right degree exist only by dimension count (§40), with no control of
the base locus. (4) At `m = 1` the statement is circular; its content is the multiplicity gain (`α(I^{(m)})/m` below generic), seen at
`N = 8` (`48/7`), absent at `N = 16` through `m = 4`. Not proved. *Literature:* the secant arrangement on `μ_N` is a Fermat-type
(roots-of-unity) configuration; such configurations give the classic containment failures `I^{(3)} ⊄ I²` (Dumnicki–Szemberg–Tutaj-Gasińska)
and unexpected curves/hypersurfaces (Cook–Harbourne–Migliore–Nagel; Harbourne–Migliore–Nagel–Teitler; Di Marca–Malara–Oneto), whose
existence is governed by splitting types of derivation (syzygy) bundles. The measured `dim (I^{(7)})_{48} = 2` at `N = 8` is an unexpected
hypersurface of this kind. `[C]` Conjecture in that language: the unexpected hypersurfaces of the secant arrangement of `μ_N` come only
from the dihedral symmetry and their base loci are the law sub-Grassmannians. Next: the splitting type of the derivation bundle
of the `μ_8` and `μ_16` secant arrangements against the unexpectedness criteria. The prize is not proved.

**(vv) Derivation-bundle splitting types (planar analogue) `[T]`+`[D]`** (`adv/splitting.py`; `p = 2 013 265 921`). The CHMN
unexpectedness criterion is for hyperplane arrangements / point sets (via the dual arrangement); our `P^3` object is a union of secant
lines, so the faithful computable versions are planar (`D = 3`, conic `(1, x, x²)`): `A_Z` (lines dual to the moment points) and `A_sec`
(the `C(N, 2)` secant lines). `mdr` = minimal degree of a Jacobian syzygy `a Q_x + b Q_y + c Q_z = 0`. Controls: a pencil of 4 lines `mdr = 0`;
the Fermat arrangement `(x^n − y^n)(y^n − z^n)(z^n − x^n)` (free, exponents `(n + 1, 2n − 2)`): `mdr = 5` at `n = 4`, `9` at `n = 8` — correct. `A_Z`
for `μ_8` on the conic: `mdr = 6 = d − 2` (generic), identical for random points on the conic: no unexpected curves. `A_sec` for `μ_8`: `mdr = 15`
against 20 for random points — the regular polygon's chords have extra concurrences (the dihedral / Frégier concurrences of §262),
giving extra Jacobian syzygies; but `15 > (d − 1)/2 = 13.5`, so not free and the generic splitting stays balanced: no unexpected curve.
`[D]` In the planar analogue the dihedral symmetry lowers the syzygy degree without producing unexpected objects; the unexpected
hypersurface at `N = 8` (degree 48, order 7 on secant lines in `P^3`) is a line-arrangement phenomenon in `P^3`, beyond the CHMN
hyperplane / point theory, which would need its analogue for line arrangements in `P^3`. The prize is not proved.

**(ww) Planck-scale phase sums at the prize prime, and the budget of a trace formula `[M]`+`[P]`+`[X]`+`[D]`** (`adv/phases_r.py 20 13
3,11,19,2^4,2^8`, BLS12-381 scalar field `r`, generator 7; scratch log `phases_planck.log`, ~18 min). *Phases `[M]`.* Coset sums
`T(u) = Σ_{t ∈ μ_M} χ(1 − ut)`, `N = 2^{20}`, `M = M_P = 2^{13}`, all 127 nontrivial cosets `u ∈ μ_N/μ_M`: `max |T|/√M = 2.55, 2.52, 2.13,
2.64, 1.79` and `mean |T|²/M = 1.00, 0.91, 0.93, 1.18, 0.86` for `χ` of order `3, 11, 19, 16, 256` (independent phases: max `≈ √(2 ln 127) = 3.11`,
mean 1); trivial coset `|T|/√M = 0.23–1.32`. These are short subgroup sums (`M ≈ r^{0.05}`, far below Burgess `r^{1/4}`; Weil trivial), and at
the prize prime they show square-root cancellation with no hidden coherence: in the optical picture, speckle and no Bragg peak.
This extends §96(dd) T2 (averages at `M ≈ p^{0.3}`) to the worst coset at the actual `(r, N, M_P)`.

*The fold trace formula `[D]`.* Count bad `(λ, E)` with additive characters, `#bad = Σ_λ r^{−a} Σ_{φ ∈ F_r^a} Σ_E ψ(⟨φ, m_E(λ)⟩)`, and expand
fibre by fibre ((I4) of (bb)): fibre-invariant character assignments give the coherent main term (law subspaces, Schubert
values, the census `C(129, 63)`); fibre-varying ones give products of coset sums `T_χ(u_y)`, one per partial fibre.

`[P]`+`[X]` *Budget: square-root cancellation cannot close.* At the prize (`D = 2^{19}`, `a = 8193`, `e = D − a`): `log₂ C(N, e) = 1 048 381`,
`log₂ r^{a−1} = 2 087 789`, so the equidistribution main term `C(N, e) r^{1−a}` is `2^{−1 039 408}`: the spread count is **all error
term**. The error is a sum of `r^{a}` terms (`φ`) of character sums over `C(N, e)` supports; square-root cancellation leaves
`≥ C(N, e)^{1/2} = 2^{524 190}` against the target `2^{126}`. Per-fibre savings `(|T|/M)^k = 2^{−6.5k}` with `k ≤ 2^7` occupied fibres
give at most `2^{−832}`. Any argument whose error term is an equidistribution error (GRH, Katz monodromy, large sieve) is off
by a factor `2^{5·10^5}` in the extremal regime, where the expected count is 0 and the question is the worst line. `[X]` the
closing step "GRH-strength cancellation of the coset sums bounds the spread stratum" (also the "analytic input" of (bb) read
as an error bound): the coset sums are random, but randomness of phases bounds averages, not the worst line. What the phases
can certify is the *absence of coherence* (no `T` of size `≫ √M`), i.e. that a support's intra-fibre choice carries no
structure — an input to a structure theorem, not a counting bound.

`[D]` *What the target actually is.* `2^{126} = N^{6.30}`: on the spread stratum the prize asks for a **polynomial** bound on the
number of bad challenges of a line, far below its exponential ambient. The random model (union bound over `B`-tuples of
incidences, each of codimension `a − 1` in `Gr(2, D)`, `dim = 1 048 572`, forced `K = 127`) gives `E #{lines with ≥ B bad} < 1` first at
`B = 258 ≈ 2K`: random lines are amplified at most twofold, `2^{118}` below the budget. So the spread side has an enormous margin,
and what it needs is a statement of list-decoding type (polynomial list size beyond Johnson for non-coherent lines), whose
known proofs for generic/random domains (Brakensiek–Gopi–Makam, Guo–Zhang, Alrabiah–Guruswami–Li) are algebraic — nonvanishing of
intersection-matrix determinants on the evaluation points — not analytic. On `μ_N` that is the good-reduction statement of
(qq): the determinants are nonzero in characteristic 0 except on the coherent (law/Schubert) loci, and `r` divides none of the
reachable nonzero ones. The analytic content compatible with the budget is a *distribution of prime divisors* of these norms
(the uniform-`1/r` heuristic of §95), not cancellation of character sums. The prize is not proved.

**(xx) The proof in abstract algebra; Galois averaging over the primes above `r`; Mahler measure `[P]`+`[D]`+`[C]`.** *Dictionary
`[P]`* (consolidating §34, §49(a)–(d)). `A = Z[ζ_N]`: 2 totally ramified (uniformizer `π = 1 − ζ`), `r` split into `φ(N) = 2^{19}` primes
`𝔭`, `A/𝔭 = F_r`. Syndrome space `= (F[X]_{<D})^∨` (Macaulay inverse system), `h_x = ev_x`, `Π_E = span{ev_x : x ∈ E} = (Λ_E)^⊥`; the
Boolean set `𝔅_e` = monic degree-`e` divisors of `X^N − 1` (the torsion divisor). Bad `λ` ⇔ `κ(s_λ) = ker H_a(s_λ) ∋ Λ_E ∈ 𝔅_e` ⇔
(Sylvester) `F_λ = F_u + λF_v` has a Waring decomposition of length `e` with all nodes in `μ_N` ⇔ `Ann(F_λ)_e` (apolar complete
intersection `(g_1, g_2)`, `deg g_1 + deg g_2 = D + 1`, a moving module over `F[λ]`) contains a subdivisor of `div(X^N − 1)`. The fold is
the invariant subring `F[X]^{μ_M} = F[X^M]` (over any domain containing `ζ_M`: `c_a(ζ^a − 1) = 0`, no `1/M` needed, so valid at the
ramified prime); **coherence = `κ(s_λ)` contains a free `F[X^M]`-module slice `R·F[X^M]_{≤q}`** (law subspaces, Schubert cells), whose
Boolean points are `R·Q(X^M)`, `Q | Y^{N/M} − 1`: the census is the quotient's divisor count. Coset power sums are the Reynolds
operator. Correlated agreement = simultaneous decomposition.

*Proof architecture.* (1) Elimination `[P]` (§49a): a line with `B` bad challenges ⇔ a configuration `c ∈ C(μ_N, e)^B` on an integral
scheme `Z_B` (determinants `Δ_i(c)` in the points) with an `F_r`-rational transversal. (2) Characteristic-0 classification `[P]` per
family / `[C]` in general: torsion points of `Z_B` off CA lie on the coherent locus or in the free range `B ≤ 2K`. (3) Reduction at `𝔭`
`[C]`. (4) Accounting `[P]`: `2^{125.12} + 2^{126}` within the margin.

*Tools proposed `[C]`.* For (2): **2-adic leading terms on the fold tree** — `v_π(ζ^i − ζ^j) = 2^{v_2(i − j)}`, so the `π`-adic leading term of
any `Δ(c)` is combinatorial on the tree; Chebotarev's proof for prime-order DFT minors is this argument, and for `2^n` the
leading term can cancel only by antipodal pairing (Lam–Leung: minimal vanishing sums of `2^n`-th roots are `ζ + (−ζ)`), i.e.
by one fold of coherence — an effective induction down the tree where Laurent is ineffective. For (3): **Galois averaging**, below.

`[P]` *Galois averaging (unconditional).* `Gal ≅ (Z/N)^×` permutes the configurations (`x ↦ x^t` maps supports to supports), the
determinants are Galois-equivariant (`Δ(σc) = σΔ(c)`, integer formulas in the points), and acts simply transitively on the primes
above `r` (decomposition group trivial). Hence `#{c : 𝔭 | Δ(c)}` does not depend on `𝔭`, and
  `#{c : 𝔭 | Δ(c)} = (1/φ) Σ_c #{𝔭' | r : 𝔭' | Δ(c)} ≤ Σ_c log|N(Δ(c))| / (φ log r)`   (nonzero `Δ(c)`).
The fixed-prime question becomes a question about **per-conjugate heights** `h(c) = (1/φ) log|NΔ(c)|`; no GRH. As a raw sum over
all `≈ 2^{10^6}` configurations it is useless; it bites after (1)–(2) reduce each line to a polynomial-size candidate family, where
a total height `B·poly(D)` bits against 255 bits gives a bound far inside `N^{6.3}`.

`[D]` *Mahler measure* (Wikipedia scan: Mahler measure, Lehmer's conjecture, uncertainty principle, splitting of primes,
Reynolds operator, Manin–Mumford/Bogomolov). `h(c)` is a Galois-orbit average of `log|Δ|` over a torsion point, so its average over
configurations should approach the multivariable Mahler measure `m(Δ)` of the determinant as a polynomial in the point
variables (Boyd–Lawton-type limits; Baker/Gelfond needed near the zero set; a Galois orbit is half of `μ_{2^k}`, so the
`μ_n`-resultant identity on the Lehmer page does not apply verbatim). Kronecker in Boyd's form: `m(F) = 0` iff `F` is a product of
monomials and extended cyclotomics `z^b Φ_m(z^v)`; for `2`-power order `Φ_{2^k}(z^v) = z^{v 2^{k−1}} + 1` is an antipodal relation on a
torsion coset — **the height-zero class is the coherent class** (Lam–Leung + Laurent in height language). Lehmer's problem
(`M ≥ 1.176` outside that class, Smyth `1.3247` for non-reciprocal) reads as a height gap between structured and generic
configurations. Prediction: accident density at a split prime `≲ m(Δ)/log p` per configuration (an upper bound; glass is `≈ 1/p`
per prime ideal). Also from the scan: Tao's `‖x‖_0 + ‖x̂‖_0 ≥ N + 1` holds for prime `N` and fails exactly at cosets for composite `N`;
characteristic-`p` Manin–Mumford needs Frobenius hypotheses (Hrushovski, Pink–Rössler), while ours is reduction of
characteristic-0 torsion at a split prime (Tate–Voloch setting, not on Wikipedia). Test: `adv/transversal.py` (five chords at
`D = 4`, `a = 2`, `μ_16`, census running) and `adv/mahler.py`. The prize is not proved.

**(yy) Mahler measure of the five-chord determinant and the Galois-averaging test `[T]`+`[X]`+`[C]`** (`adv/mahler.py`; `D = 4`, `a = 2`,
`Δ = Klein(m, m)` of five chords of the twisted cubic, an integer polynomial in 10 point variables; ~1 min at `N = 16`).
`[T]` `m(Δ) = 3.43 ± 0.01` (`M(Δ) ≈ 30.8`; Monte Carlo on the torus, three seeds agree). Per-conjugate heights over random 5-sets of
disjoint chords of `μ_N`, `h(c) = (1/φ) log|NΔ(c)|`: mean `5.69` (`N = 16`), `4.71` (`32`), `4.12` (`64`), converging to `m(Δ)` with the gap
`2.27, 1.28, 0.69` roughly halving per doubling (Boyd–Lawton behaviour; disjoint torsion points avoid the near-collisions that
lower the torus average). Characteristic-0 zeros: `61/20 000` (`N = 16`), `2/8 000` (`32`), `0/3 000` (`64`). Accidents per configuration
per prime ideal: `0.0346, 0.0087, 0.0072, 0.0049, 0.0036, 0.0036` at `p = 17, 97, 113, 193, 241, 257` (`N = 16`) against glass `1/p` =
`0.0588, 0.0103, 0.0088, 0.0052, 0.0042, 0.0039`; at `N = 32, 64` ratios to `1/p` are `0.83–1.06`. **Accidents are glass: rate `1/p` per
prime ideal, independent across ideals.**

`[X]` *Galois averaging as a bound.* Its value `h/log p` is `1.0–2.0` here (trivial), and at the prize `m(Δ)/log r ≈ 0.019` per ideal per
configuration against the true `≈ 2^{−255}`: it saves `log r`, not `r`. It is the product formula averaged over the orbit (the
squeeze of (gg)/(nn) again), useful only for determinants of per-conjugate height `< log r`, i.e. descended ones; the prize-scale
determinants have height growing with `D`. The `1/p` law the data show is equidistribution of `Δ(c) mod 𝔭` over the torsion grid.

`[C]` *The tool this points to: Stepanov's method on multiplicative subgroups.* The question "how many points of the subgroup
grid `μ_N^k ⊂ (F_r^×)^k` lie on `{Δ = 0}`" with `|μ_N| = N ≪ √r` is exactly the setting of Stepanov's auxiliary-polynomial method for
subgroups (Heath-Brown–Konyagin: `#{x ∈ G : x + 1 ∈ G} ≪ |G|^{2/3}`; Garcia–Voloch for Fermat curves; Corvaja–Zannier for points of curves
on subgroups in positive characteristic — from memory, to verify at source). It is unconditional, works only below `√p` (our
regime: `N = r^{0.08}`), is a polynomial method with multiplicities (Waldschmidt side, (tt)), and uses the subgroup identity
`x^N = 1` to keep auxiliary degrees low — the smooth domain as an algebraic input, not an analytic one. Next: verify the
literature and test whether a Stepanov bound for `Δ` on `μ_N^{10}` mod `p` holds and scales. The prize is not proved.

**(zz) Stepanov's method verified at source, and the saving each condition must deliver `[P]`+`[D]`+`[X]`.** *Literature* (search,
abstracts only): Corvaja–Zannier, *Greatest common divisors of u − 1, v − 1 in positive characteristic and rational points on curves
over finite fields*, JEMS 15 (2013) 1927–1942: the characteristic-0 gcd bound `≪ (deg u deg v χ)^{1/3}` survives in characteristic `p`
as `max(that, 12 deg u deg v / p)`, nontrivial for degrees `< p/12`. Garcia–Voloch: `|G ∩ (G + μ)| ≤ 4|G|^{2/3}` for subgroups up to about
`p^{3/4}`; Heath-Brown–Konyagin (Quart. J. Math. 51, 2000) reprove and extend it by Stepanov's method; for `P(x, y) = 0` with `x, y` in cosets of
`G`, `#Ω < 12 m n² (m + n) |G|^{2/3}` (bidegree `(m, n)`); Konyagin–Shparlinski–Vyugin (arXiv 2005.05315) and arXiv 1711.05335: polynomial
equations in several subgroup variables. All save a power of `|G|` over the trivial count, i.e. `O(log N)` bits per equation.

`[P]` *The saving each Hankel condition must deliver.* A spread line has at most `2^{126}` bad supports out of `C(N, e) = 2^{1 048 381}`,
and badness is `a − 1 = 8192` conditions (codimension of `V_ℓ = {E : Λ_E ∈ κ(s_λ) for some λ}`), so **uniformly over non-coherent lines each
condition must cut the support grid by `2^{127.96}`** on average. Benchmarks per condition: Schwartz–Zippel on the grid (a nonzero
polynomial of degree `d` has `≤ d|S|^{n−1}` zeros on `S^n`; for varieties `≤ deg·|S|^{dim}`): `log₂ N = 20` bits; Stepanov on subgroups:
`≈ (4/3)·20 ≈ 27` bits; glass (equidistribution mod `𝔭`): `log₂ r = 254.9` bits. The requirement `127.96` is `0.502·log₂ r`: **half the field
per condition, slightly more than square-root strength** (crossover `log₂ C(N, e) − (a − 1)·log₂√r` changes sign near `a = 8228`).
`[D]` The `128` is the prize's security level (`2^{1 048 381}/2^{1 048 381 − 128·8192}` ≈ `C(N, e)` against `2^{128}` per condition, since
`C(N, e) ≈ 2^N` and `N/a* = 128`); that it lands at `log₂√r` is the coincidence of a 128-bit target with a 255-bit field. Either way the
consequence is structural: `[X]` **no grid method** (Schwartz–Zippel, Combinatorial Nullstellensatz, Stepanov, polynomial method
with multiplicities on `μ_N`) can close the spread side, since each saves `O(log N)` bits per condition against `128` needed; the
needed saving is a positive fraction of `log r`, so the proof must use the arithmetic of `r` per condition, at Weil (square-root)
strength or better: a Lang–Weil-type count for the subgroup-supported points of `V_ℓ` with error `r^{dim − c/2}`, uniform in `ℓ`
off the coherent locus. That is where a square-root (GRH/Weil-type) input has a natural place — per condition, not on the
total count ((ww) showed the latter is hopeless). The prize is not proved.

**(aaa) Rank-greedy split of a line's incidences `[P]`+`[T]`+`[X]`** (`adv/greedy.py`; `N = 16`, `D = 8`, `a = 3`). Each bad `(λ, E)` is the block
`A_{λ,E} = [H_E | λH_E]` with `A_{λ,E}(s_u, s_v) = 0`; adding blocks greedily, an incidence is independent if it raises the rank. `[P]` At most
`2D − 1` independent incidences (all blocks lie in `(s_u, s_v)^⊥`). `[T]` New challenges carried only by dependent incidences: `p = 998 244 353`:
forced lines `≤ 1` (near-CA), law lines 16 (one residual family); `p = 193`: forced `≤ 2` (near-CA), law `≤ 17` (one residual); `p = 97`: forced
`≤ 4` (near-CA on 10 lines, unstructured glass on 4), law `≤ 17` (one residual); random lines none. Independent challenges `≤ 8`. Generic
control for the five-chord census (`transversal.py`, `GENERIC=7`, all 7 567 560 tuples at `N = 16`): no characteristic-0 zeros, no rank
deficiency. `[X]` as a technique: at the prize the forced incidences already fill `(s_u, s_v)^⊥` (`K·a = 127·8193 ≈ 2D`), so beyond them every
bad incidence is dependent by definition; the split is the tautology "`≤ 2D − 1` plus extras". It shows the extras at this horizon are coherent
or near-CA (glass only at hot primes) but does not bound them. The prize is not proved.

**(bbb) What hidden derivatives point to, tested directly: witness families are affine on `μ_N` `[D]`+`[T]`+`[P]`+`[C]`** (`adv/witness.py`,
`adv/circuits.py`). *Mapping `[D]`.* Hidden-derivative interpolation (RSB note §53; Jeronimo 2026, Thm 5.5) proves that all witness
codewords `c_z` of a line satisfy one algebraic ODE `Q(z, X, f, f^{[1]}, …, f^{[d]}) = 0`, hence lie in few algebraic families of dimension
`≤ d`, and counts bad challenges as (families) × (chains `R^d`, `R = (n − k + 1)/(A − k + 1)`). At the prize `R ≈ 64` and `d ≈ 1/γ`, so `R^d` alone
exceeds the budget: the method is right in shape, wrong in the chain charge. It points at the **families of witnesses**.

`[T]` *Direct test* (witness `c = u + λv − ε_E`, `u, v` preimages of the syndromes): affine rank of a line's witnesses against their number.
`p = 998 244 353`: law lines `N = 16, a = 3`: 21 challenges in an affine space of dimension **5** (12/12 lines); `a = 2`: 28 challenges in
dimension **6** (10/10); forced lines: general position (4 witnesses, rank 3), and the one amplified forced line (7 challenges) has
rank 3 (a near-CA simplex). The witness is **not** a low-degree polynomial in `z` inside a family (fitted curve degree = #witnesses − 1):
families are linear in codeword space and the challenge is a linear-fractional function of the family parameter — the challenge
law `λ = −⟨ℓ_u, v⟩/⟨ℓ_v, v⟩`. Hot primes (`p = 17, 97`, `a = 2`): glass fills the whole `k`-dimensional space (rank 9–10), uninformative.

`[P]` *Circuit lemma.* If witnesses satisfy `Σ a_i c_i = 0`, `Σ a_i = 0`, then `(Σ a_i λ_i) v = Σ a_i ε_i` exactly. Hence, with `U = ∪ E_i`: either
`Σ a_i λ_i ≠ 0` and `s_v, s_u ∈ Π_U` (the line lies in `Π_U`: correlated agreement at radius `|U|`, near-CA when `|U| ≤ D`), or `Σ a_i λ_i = 0` and
`Σ a_i ε_i = 0` (a linear relation among the error words, a gauge relation). `[T]` Circuits: law lines `a = 3`: 105 of size 3 with
`|U| = 7 ≤ D` and 315 of size 4 with `|U| > D`; `a = 2`: 336 of size 3 with `|U| = 6 ≤ D`; the amplified forced line: 14 of size 3 with `|U| = 5`.

`[C]` *The extension: an affine dichotomy in codeword space.* Greedily, at most `k + 1` witnesses are affinely independent — exact linear
algebra over `F_r`, `n`-exponent one, and **not** tautological at the prize (the forced witnesses use 127 of `k = 2^{19}` dimensions, unlike
the syndrome-space split of (aaa)). Conjecture: every witness that is affinely dependent on others lies in a near-CA simplex, a gauge
relation, or a coherent (law) family. Then `Bad(ℓ) ≤ (k + 1) + 2^{125.12} + (near-CA terms)`, inside the budget. This replaces the chain
charge `R^d` by linear algebra and the algebraic families by affine ones, which on `μ_N` are the law subspaces (rotation = Frobenius,
RSB §61: kernels of linear shift operators are isotypic affine spaces). The open step is the classification of circuits with `|U| > D`.
The prize is not proved.

**(ccc) Derivations: the witness code, the projection matroid, the cost of a word, and one mechanism behind every amplification
`[P]`+`[D]`+`[C]`** (paper work only; no experiments). Notation: `C = RS[μ_N, k]`, `D = N − k`, `σ(w)_j = Σ_x w(x) x^j` (`j = 1..D`), `ker σ = C`,
`h_x = σ(1_x) = (x^j)_j`, `Π_E = σ(F^E)`, line `ℓ̂ = ⟨s_u, s_v⟩` (2-dimensional), `e = D − a`, `a ≥ 2`.

*(1) The witness code `[P]`.* `C' = C ⊕ ⟨u, v⟩` (`u, v` any preimages; independent mod `C` unless the line is degenerate). A word `x = αu + βv − c`
is supported in `E` iff `αs_u + βs_v ∈ Π_E`. Words of `C` have weight `≥ D + 1 > e`. Hence **bad incidences = words of `C'` of weight `≤ e`
(up to scalar), with slope `λ = β/α`**; CA on `E` iff `dim C'(E) = 2`. The intrinsic witness of an incidence is `(1, λ, x) ∈ F² × C'`; affine
relations among witnesses are linear relations `Σ a_i x_i = 0` (which force `Σ a_i α_i = Σ a_i β_i = 0`, since `u, v` are independent mod `C`).

*(2) The projection matroid `[P]`.* Let `h̄_x` be the image of `h_x` in `F^D/ℓ̂` (rank `D − 2`). For `|E| = e ≤ D`, `h_E` is independent, so
`dim(Π_E + ℓ̂) = e + 2 − dim(Π_E ∩ ℓ̂)` and `rank h̄_E = e − dim(Π_E ∩ ℓ̂)`. **`E` is bad iff the projected points `h̄_E` have nullity exactly 1; CA iff
nullity 2.** In the uniform matroid `U_{D−2, N}` every `e`-set (`e ≤ D − 2`) is independent: the prize counts the small circuits of the
rank-2 quotient `M_ℓ = U_{D,N}/ℓ̂` realised by the moment points of `μ_N` (projection of the rational normal curve from `ℓ`), by slope.

*(3) Local dimension and the small-union lemma `[P]`.* For `U ⊆ μ_N`: `dim C'(U) = max(0, |U| − D) + δ_U`, with `δ_U = 2` if `|U| ≥ D` and
`δ_U = dim(ℓ̂ ∩ Π_U)` if `|U| < D` (the kernel of `C'(U) → (α, β)` is the shortened RS code `C(U)`, MDS). **Lemma A:** low-weight words whose
supports have union `U` with `|U| ≤ D` span `≤ δ_U ≤ 2` dimensions; two distinct slopes force `ℓ̂ ⊂ Π_U` (CA at radius `|U|`). This is the
gauge-flip lemma ((ii)) for any number of words. *Corrigendum to (bbb):* the size-3 "circuits" with `|U| ≤ D` measured there were
dependencies among `c_i` alone; intrinsically (with the `λ` coordinate) they are either same-slope or near-CA by Lemma A.

*(4) Circuits `[P]`.* A minimal dependent set of `B + 1` low-weight words with union `U` (non-CA line, distinct slopes): `|U| ≥ D + 1` (Lemma A),
every point of `U` lies in at least two supports (else its coefficient vanishes), and `B ≤ dim C'(U) = |U| − D + 2`.

*(5) The cost of a word `[P]`.* For a subspace `V` (dim `m`) and a zero set `Z`: a nonzero word of `V` vanishes on `Z` iff `rank(V|_Z) ≤ m − 1`. For
`V = C'`, `Z = μ_N ∖ E` (`|Z| = k + a`): `rank(C|_Z) = k` (MDS), and `F^Z/C|_Z ≅ F^a` is the punctured code's syndrome space, where `u|_Z, v|_Z`
map to the two columns `H_E s_u, H_E s_v`. So `rank(C'|_Z) = k + rank[H_E s_u | H_E s_v]`, and a word exists iff that `a × 2` matrix has
rank `≤ 1`: **`a − 1` conditions per word** (the Hankel test). Every bad word of `C'` costs `a − 1` unless a sub-structure makes it cheaper.

*(6) Blocks and the folded Singleton bound `[P]`.* Let `P` be a partition of `μ_N` into blocks and choose on each block `B` a vector `g_B ∈ F^B`
(nonzero). Words that are proportional to `g_B` on every block: `V(P, g) = {Σ_B t_B g_B 1_B ∈ C'}`. Put `p_B := σ(g_B 1_B) = Σ_{x∈B} g_B(x) h_x ∈ Π_B`
(the **block point**; every point of `Π_B` is one, uniquely, as `|B| ≤ D`). Then
  `Σ_B t_B g_B 1_B ∈ C'`  ⇔  `Σ_B t_B p_B ∈ ℓ̂`,   so  `dim V(P, g) ∩ C = n − rank{p_B}`  and  `dim V(P, g) = n + 2 − rank{p_B, s_u, s_v}`.
In `V(P, g)` vanishing on a whole block is **one** condition (`t_B = 0`), not `|B|`: costs are counted in blocks.

**W-amplification lemma `[P]`.** Let `W ⊆ F^D` (dim `w`) contain `ℓ̂` and the block points `p_B` of `n'` pairwise disjoint blocks of size `b` with
`(w − 1)b ≤ e`. For every set `S` of `w − 1` of these blocks whose points span a hyperplane `H_S` of `W` not containing `ℓ̂`, `H_S ∩ ℓ̂` is one
point `αs_u + βs_v ≠ 0`, and `ε_S = Σ_{B∈S} t_B g_B 1_B` (with `Σ t_B p_B = αs_u + βs_v`) is a bad word of weight `≤ (w − 1)b ≤ e`, slope `β/α`.
So the line has up to `C(n', w − 1)` bad challenges, **at zero cost per word beyond `ℓ̂ ⊂ W`**. In block terms the zero pattern has
`n' − (w − 1)` blocks and the words live in a space of dimension `n' − w + 2` (restricted to these blocks): the folded code is at its
Singleton bound (folded excess 1).

*Every known amplification is an instance `[P]`.*
- **Near-CA simplices** (blocks = singletons, `b = 1`): `p_x = h_x`; any `D` moment points are independent, so a `w`-dimensional `W` (`w < D`)
  contains at most `w` of them, `n' ≤ w`, and the lemma gives at most `C(w, w − 1) = w` challenges: the simplex of all `(w − 1)`-subsets of
  a `w`-set (§96(y): six supports = all 5-subsets of one 6-set; the amplified forced line of (bbb)).
- **Coherent families** (blocks = cosets of `μ_M`, `g_B` a character `χ_j` of `μ_M` on each coset): `p_B ∈ W_α`, the isotypic component
  (syndromes supported on one residue class of indices mod `M`: rotation by `ζ ∈ μ_M` multiplies `s_m` by `ζ^m`), `w = dim W_α ≈ D/M`, and **all** `n' = N/M` coset planes meet `W_α`.
  The lemma gives `C(N/M, D/M − 1)`, the census `C(129, 63)` with the hole as the extra point; the weight condition
  `(w − 1)M ≤ e` is `D − M ≤ D − a`, i.e. `a ≤ M` with no residual; a residual `R` (`ρ = |R|`) and the hole at the ramified point extend this to the single-row-channel
  range `a ≤ 2M − 1`, the aliasing cutoff of (l). Dimension check against
  (bbb) `[T]`: the family words span `k/M + 2` dimensions (`4 + 2` at `a = 3`, `5 + 2` at `a = 2`, `N = 16`, `M = 2`), affine rank `5` and `6`
  as measured.
- **Generic (spread, glass) words:** no `W ≠ F^D`; each word costs `a − 1` and words are independent up to `k + 2`.

*(7) The dual formula for block structures `[P]`.* For blocks of size `b` the number of blocks whose plane meets a `w`-dimensional `W`
generically is governed by: meeting `Π_B` (dim `b`) costs `D − w − b + 1` conditions on `W ∈ Gr(w, D)` (dim `w(D − w)`). With `(w − 1)b ≤ e < D`
this is positive, so a generic `W` meets **no** block plane and a chosen `W` meets at most about `w(D − w)/(D − w − b + 1)` of them. The
isotypic `W_α` meets all `N/M`: excess `(M − 1)D/M` in the rank-one subcode dimension `n − rank{p_B}` against the expected `n − D`.

*(8) The core, restated `[C]` — meeting rigidity.* **A `w`-dimensional subspace `W ⊆ F_r^D` meets the secant planes of at most `w + c` pairwise
disjoint `b`-subsets of `μ_N` with `2 ≤ b` and `(w − 1)b ≤ e`, unless the blocks are cosets of some `μ_M` and `W` contains the corresponding
isotypic structure** (with `c` an absolute constant; `b = 1` is MDS, `n' ≤ w`, proved). Budget: a non-isotypic configuration then gives at most
`C(w + c, w − 1) ≤ (w + c)^{c+1}` challenges; with `w ≤ D/b ≤ 2^{18}` this is `≤ 2^{126}` for `c ≤ 6`. Relation to the proved block rigidity
theorem (`THE_BLOCK_RIGIDITY_THEOREM.md`, affine branch, char 0, `r ≥ 26`): there the locators of the blocks lie in a pencil, i.e. the planes
`Π_{B_j}` all **contain** a common subspace of dimension `M − 1`; meeting rigidity asks the same conclusion from **meeting** a common `w`-space,
a weaker hypothesis, so it needs the Galois-dilation argument for points `p_B` instead of locators. Over `F_r` it is a rank statement for
explicit matrices `[p_{B_1} … p_{B_n'}]` (`D × n'`, entries `Σ_{x∈B} g_B(x)x^j`), i.e. good reduction of a determinantal variety at `𝔭`, with the
per-condition half-field requirement of (zz) appearing as the cost `D − w − b + 1` per block.

*(9) What would close `[C]`.* (i) **Structure extraction:** every set of bad words of a non-CA line with more than `poly(N)` distinct slopes
contains a W-amplified sub-family (some `W ⊋ ℓ̂`, blocks `b ≥ 1`); the remaining words cost `a − 1` each and are bounded by the linear algebra
of (5) (at most `k + 2` independent). (ii) **Meeting rigidity** (8). (iii) One family per line (proved, §96(m)) and the census. Then
`Bad(ℓ) ≤ (k + 2) + 2^{125.12} + poly(N)`. The two open items are an inverse theorem in codeword space ((i)) and an incidence theorem for
subspaces against block secant planes ((ii)); (ii) is the natural extension of block rigidity, (i) is where the half-field arithmetic of
`r` must enter. The prize is not proved.

**(ddd) Meeting rigidity as algebraic geometry of a glued curve: Riemann–Roch, Clifford, Lüroth, torsion pairs `[P]`+`[D]`+`[C]`**
(paper work only). Setting of (ccc)(6): disjoint blocks `B_1, …, B_{n'}` of size `b`, nowhere-zero `g_i ∈ F^{B_i}`, block points
`p_i = Σ_{x∈B_i} g_i(x) h_x`, `W = span{p_i}`, `w = dim W`, `U = ⊔ B_i` (`|U| = n'b ≤ N`), `δ := |U| − D`.

*(1) Relations are codewords `[P]`.* `Σ t_i p_i = 0` iff `f = Σ t_i g_i 1_{B_i} ∈ C`. So `V := {f ∈ C : supp f ⊆ U, f|_{B_i} ∈ F g_i}` has
`m := dim V = n' − w`. Every `f ∈ V` vanishes on `μ_N ∖ U`, so `f = Λ_{μ_N∖U}·φ` with `deg φ < k − (N − |U|) = δ`; put `g̃_i = g_i/Λ_{μ_N∖U}|_{B_i}`.
Thus `V ≅ Φ := {φ ∈ F[X]_{<δ} : φ|_{B_i} ∈ F g̃_i ∀ i}`.

*(2) The glued curve `[P]`.* Let `X'` be `P¹` with each block `B_i` glued to one point (seminormal; an ordinary node when `b = 2`), an integral
curve of arithmetic genus `g = n'(b − 1)`. The scalars `g̃_i` are gluing data for `O_{P¹}(δ − 1)`, defining a line bundle `L` on `X'` of degree
`δ − 1` with `H⁰(X', L) = Φ`. Riemann–Roch: `m = h⁰(L) = (δ − 1) + 1 − g + h¹(L) = n' − D + h¹(L)`. Hence
  **`h¹(X', L) = D − w`: the excess of a meeting configuration is the speciality index of a line bundle on the glued curve.**
(Generic expectation `w = D` is non-speciality; the isotypic coset configuration has `h¹ = D − D/M`.)

*(3) Clifford ⇒ the aliasing cutoff at `M = 2`, in every characteristic `[P]`, modulo Clifford's inequality for line bundles on
integral nodal curves (from memory, to verify at source; it holds over any algebraically closed field).* Take `b = 2`. If `w < D`,
`L` is special and effective, so `2(h⁰(L) − 1) ≤ deg L`: `2(n' − w − 1) ≤ 2n' − D − 1`, i.e.
  **`w ≥ (D − 1)/2`  for every pair configuration with `w < D`.**
W-amplification needs `(w − 1)·2 ≤ e = D − a`, i.e. `w ≤ (D − a)/2 + 1`. Both hold only if **`a ≤ 3`** — exactly the aliasing cutoff
`a ≤ 2M − 1` at `M = 2`. So for `a ≥ 4` no family of bad words can be built from 2-point blocks, over `F_r` as over `C`: no arithmetic of `r`
enters. For `a ≤ 3`, `w ∈ [(D − 1)/2, (D − a)/2 + 1]` is Clifford-extremal, hence (Clifford's equality case / Mumford's refinement) `X'` is
hyperelliptic with `L` a multiple of the `g¹_2`: **the pairs are the orbits of one involution `ι` of `P¹`** (Frégier), i.e. the `μ_2`-fold
(`x ↦ −x`) or a reflection `x ↦ c/x`, or a non-dihedral involution with all `n'` pairs in `μ_N`.

*(4) Larger blocks: what Clifford gives `[P]`.* For `b ≥ 3` (Clifford on `X'`, or on the nodal curve gluing `⌊b/2⌋` disjoint pairs per block;
`L` is special because `n'b ≤ N` and `k ≤ N/2`): `n' − w − 1 ≤ (n'b − D − 1)/2`, i.e. `w ≥ (D − 1)/2 − n'(b − 2)/2`. With `(w − 1)b ≤ e` this
forces `n' ≳ D(1 − 2/b)/(b − 2) ≈ D/b`: **amplifying `b`-block configurations must cover at least about `D` points.** Satisfied by the
isotypic cosets (`n' = N/M = 2D/M`); not a contradiction for `b ≥ 3`. Clifford alone does not close `b ≥ 3`.

*(5) Lüroth and the symmetry group `[P]`.* Every ratio `ρ = φ/φ'` (`φ, φ' ∈ Φ`, `deg ρ ≤ δ − 1`) is constant on each block. The field
`F(Φ) := F(φ_2/φ_1, …, φ_m/φ_1)` is `F(π)` for some `π` (Lüroth), so `(φ_1 : … : φ_m) = Ψ ∘ π` with `Ψ` birational onto its image. Blocks lie in
fibres of `π` (structured) or map to singular points of the rational curve `Ψ(P¹)` (sporadic).

*(6) Torsion pairs `[P]` in characteristic 0 (Laurent; effective by Beukers–Smyth).* For `ρ` of degree `d`, `C_ρ = {(x, y) : ρ(x) = ρ(y)} ∖ Δ`
has bidegree `(d − 1, d − 1)`. A 1-dimensional torsion coset `{x^α y^β = ζ}` (`gcd(α, β) = 1`) parametrised as `x = ζ_1 t^β`, `y = ζ_2 t^{−α}` lies in
`C_ρ` only if `ρ(ζ_1 t^β) = ρ(ζ_2 t^{−α})` identically; comparing degrees in `t`, `|α| = |β| = 1`. So the only torsion-coset components are
`y = ζx` (then `ρ(ζX) = ρ(X)`, `ρ ∈ F(X^M)`, `M = ord ζ`: **the fold**) and `xy = ζ` (then `ρ(ζ/X) = ρ(X)`, `ρ ∈ F(X + ζ/X)`: **a reflection**).
All other pairs `(x, y) ∈ μ_N²` with `ρ(x) = ρ(y)` are isolated torsion points of `C_ρ`, at most `22·Vol(Newton polygon) ≤ 44(d − 1)²`
(Beukers–Smyth, from memory). Applied to the stabiliser `G_Φ ⊆ D_N` of `Φ`: **in characteristic 0 every block is a union of `G_Φ`-orbits
(cosets of `μ_M`, or dihedral orbits `xμ_M ∪ cx^{−1}μ_M`), apart from at most `44(deg Φ − 1)²` sporadic pairs.** For a non-dihedral
involution in (3) (`d = 2`): at most 44 pairs.

*(7) At the prize prime `[D]`.* Steps (1)–(5) are algebra over `F̄_r` (Riemann–Roch, Clifford, Lüroth are characteristic-free; `p > deg`).
Only (6) changes: isolated torsion points of `C_ρ` over `F_r` are bounded not by Beukers–Smyth but by the positive-characteristic
curve-on-subgroups bounds (Garcia–Voloch, Heath-Brown–Konyagin, Corvaja–Zannier: `≪_d N^{2/3}` for `N < r^{3/4}`, degree `< r/12`).
**This is the place where Stepanov's method legitimately enters:** on one curve `C_ρ`, not per Hankel condition ((zz)).

*(8) Status of the core after (ddd).*
- `[P]` (mod Clifford for integral nodal curves): no W-amplification from 2-point blocks when `a ≥ 4`; for `a ≤ 3` only involution orbits.
  This re-derives the `M = 2` aliasing cutoff from Clifford's theorem, in every characteristic.
- `[P]` char 0: any amplifying block system is `G_Φ`-structured (fold or reflection) up to `44(deg Φ − 1)²` sporadic pairs.
- Open `[C]`: (a) `b ≥ 3` without the symmetry: a Clifford-type bound for line bundles on curves with ordinary `b`-fold points that is
  stronger than (4) (each such point imposes `b − 1` conditions, but Clifford sees only the degree); the natural route is induction down
  the fold: a `2^j`-block contains antipodal pairs, and (3) applied to those pairs should force the `μ_2`-structure, then pass to the
  quotient (`X ↦ X²`, `D ↦ D/2`, `a` fixed) — the aliasing cutoff `a ≤ 2M − 1` would then follow rung by rung; (b) degree control in (6)
  (`deg Φ ≤ δ − 1` can be large; amplification with `m = n' − w` small keeps `δ ≲ (m + 1)b − a`); (c) structure extraction ((ccc)(9)(i)).
The prize is not proved.

**(eee) The block Singleton lemma: the aliasing cutoff for every block size, the large-block bound, and the link to block rigidity
`[P]`+`[C]`** (paper work only). Setting of (ddd): disjoint blocks `B_1, …, B_{n'}` of sizes `b_1 ≥ b_2 ≥ … ≥ b_{n'}` (first equal sizes `b`), rank-one
space `Φ ⊆ F[X]_{<δ}` of dimension `m = n' − w`, `δ = |U| − D`, `t_i(φ)` the scalar with `φ|_{B_i} = t_i(φ) g̃_i`.

*(1) Block Singleton lemma `[P]` (any field).* For any `m − 1` blocks there is a nonzero `φ ∈ Φ` with `t_i(φ) = 0` on all of them (`m − 1` linear
conditions on an `m`-dimensional space); it vanishes on all their points and has degree `≤ δ − 1`. Hence
  **`b_1 + … + b_{m−1} ≤ δ − 1`;  for equal blocks  `m ≤ 1 + (δ − 1)/b`,  i.e.  `w ≥ (D + 1)/b − 1`.**
(For `b = 2` this is the bound `w ≥ (D − 1)/2` obtained from Clifford in (ddd)(3), without Clifford.)

*(2) The aliasing cutoff for every block size `[P]`.* W-amplification needs `(w − 1)b ≤ e = D − a`, i.e. `w ≤ (D − a)/b + 1`. With (1):
`(D + 1)/b − 1 ≤ (D − a)/b + 1`, i.e.
  **`a ≤ 2b − 1`:  every family of bad words built from equal blocks has block size `b ≥ (a + 1)/2`.**
At `b = M` this is the aliasing cutoff `a ≤ 2M − 1` of (l), now derived for arbitrary (not necessarily coset) blocks, in every
characteristic, with no arithmetic of `r`. At the prize: `b ≥ 4097`, hence `n' ≤ ⌊2^{20}/4097⌋ = 255` blocks.

*(3) The large-block regime is inside the budget `[P]`.* If `b ≥ a + 1 = 8194` then `n' ≤ ⌊2^{20}/8194⌋ = 127` and the lemma of (ccc) gives at most
`C(127, w − 1) ≤ C(127, 63) ≈ 2^{123.2}` challenges per family, whatever the blocks are. (Margin: the budget `2^{126.86}` admits about ten such
families on one line; one family per line is proved only for the coherent ones, §96(m).)

*(4) The equality case is block rigidity `[P]`.* Write `m − 1 = (δ − 1 − s)/b` with slack `s ≥ 0`. Combining with the weight condition as in (2):
`s ≤ 2b − a − 1`. For a set `S` of `m − 1` blocks whose conditions are independent, the unique (up to scalar) `φ_S` vanishing on them is
`φ_S = Λ_{B_S}·ψ_S` with `deg ψ_S ≤ s`. If `s = 0`: for blocks `i, j ∉ S'` (`|S'| = m − 2`) the ratio `φ_{S'∪i}/φ_{S'∪j} = Λ_{B_i}/Λ_{B_j}·const` lies in `F(Φ)` and is
constant on every other block `B_l`, so `Λ_{B_i} − c_l Λ_{B_j}` vanishes on `B_l`; comparing degrees and leading coefficients (`c_l ≠ 1`),
`Λ_{B_i} − c_l Λ_{B_j} = (1 − c_l) Λ_{B_l}`. **All block locators lie in one pencil** — exactly the hypothesis of the block rigidity theorem
(`THE_BLOCK_RIGIDITY_THEOREM.md`, proved in characteristic 0 in the affine branch: with `r ≥ 26` blocks of size `M ≤ 15015` and distinct
block products, the blocks are cosets of `μ_M`; the equal-products branch is conjecture FB3, dihedral orbits). So the extremal
configurations of the block Singleton lemma are the coset (and conjecturally dihedral) configurations.

*(5) What remains: the intermediate band `[C]`.* At the prize, `(a + 1)/2 ≤ b ≤ a` (i.e. `4097 ≤ b ≤ 8193`) with slack `s ≤ 2b − a − 1 < b`. Then every
`φ_S = Λ_{B_S}ψ_S` with `deg ψ_S < b`, and the ratio argument gives `Λ_{B_i}ψ_{S'∪i} ≡ c_l Λ_{B_j}ψ_{S'∪j} (mod Λ_{B_l})`: **near-pencil**
relations with correction factors of degree `≤ s`. Conjecture (near-pencil rigidity): with `n' > w + O(1)` blocks this forces `b` to be a
power of two, the blocks cosets of `μ_b` (plus at most `s` residual points, the residual `R` and the hole of the coherent families).
Since the only power of two in `[4097, 8193]` is `8192 = M_P`, the band is exactly the Planck scale, where the census `C(129, 63)` lives.
Mixed block sizes: (1) gives `Σ_{i<m} b_i ≤ δ − 1` with the largest blocks; the same split applies with `b` replaced by the size of the
`(m − 1)`-st largest block.

*(6) The reduction, summarised.* Every amplification of bad challenges beyond linear algebra is a W-amplified block family ((ccc)); its
blocks have size `≥ (a + 1)/2` ((2), proved); families with blocks `≥ a + 1` carry at most `C(127, 63) ≈ 2^{123.2}` challenges ((3), proved);
the remaining band is the Planck scale, where the extremal case is block rigidity ((4), proved in char 0 for `s = 0`) and the general
case is near-pencil rigidity ((5), open). Still open beside (5): structure extraction ((ccc)(9)(i)), the number of families per line,
and the transfer of (4)–(5) from characteristic 0 to `r` (block rigidity's Galois-dilation step is a char-0 argument; at `r` it is the
good-reduction question for the pencil condition). The prize is not proved.

**(fff) Working on the core: divided differences, automatic structure extraction, the flat bound, and self-similarity `[P]`+`[C]`**
(paper work only). Notation of (ccc): bad slopes `λ_i`, decoded codewords `p_i ∈ C`, bad words `x_i = u + λ_i v − p_i` with supports `E_i`
(`|E_i| ≤ e = D − a`).

*(1) Divided differences are codewords `[P]`.* For three bad slopes put `γ_i = λ_j − λ_k`, `γ_j = λ_k − λ_i`, `γ_k = λ_i − λ_j` (so `Σγ = 0`, `Σγλ = 0`). Then
  `Δ_{ijk} := γ_i x_i + γ_j x_j + γ_k x_k = −(γ_i p_i + γ_j p_j + γ_k p_k) ∈ C`,
which is `(λ_i − λ_j)(λ_j − λ_k)(λ_k − λ_i)` times the second divided difference of `λ ↦ p_λ`. It is supported in `U_3 = E_i ∪ E_j ∪ E_k`. Hence either
`Δ_{ijk} = 0` (the three words are dependent: by Lemma A of (ccc) a small-union CA, or a pencil `x_k ∈ ⟨x_i, x_j⟩`, which forces `x_i/x_j` to be
constant on `E_i ∩ E_j ∖ E_k`) or `|U_3| ≥ D + 1` and `Δ_{ijk}` has at most `|U_3| − D − 1` zeros in `U_3`; a zero at `y ∈ E_i ∩ E_j ∖ E_k` means
`x_i(y)/x_j(y) = −γ_j/γ_i`. CA (`p_λ` affine in `λ`) is exactly the vanishing of all second divided differences. **Non-CA lines are measured by
their second divided differences, which are RS codewords living on unions of error supports.**

*(2) Structure extraction is automatic `[P]`.* Let `X` be any set of bad words, `V = span X` (dim `m`), `U = ∪ supp`. Each `y ∈ U` gives the functional
`ℓ_y = ev_y|_V ∈ V^*`. Group the points of `U` by the projective class `[ℓ_y] ∈ P(V^*)`: these classes are **blocks** (sizes = multiplicities `w_c`), and
`V` is rank-one on every block (all `f ∈ V` are proportional on it to one vector `g_c`): exactly the block systems of (ccc)–(eee), now canonical.
A word `x ∈ V` vanishes on the classes in a hyperplane `H_x = x^⊥ ⊂ V^*`; **bad words in `V` are the heavy hyperplanes**, `w(H) ≥ |U| − e = δ + a`
(`δ = |U| − D`). So (ccc)(9)(i) holds by construction: every set of bad words is a W-amplified block family, with `W` = span of block points.
The singleton-block case is the general one; the coherent families are the case of a few heavy classes.

*(3) The flat bound `[P]`.* `V ∩ C` has dimension `m − 2` (the projection `V → F²`, `x ↦ (α, β)`, is onto if `X` has two slopes). For any linear
subspace `S ⊆ V^*` with `dim S ≤ m − 3` there is a nonzero codeword of `V ∩ C` vanishing on `S`, hence on all classes in `S` and on `μ_N ∖ U`; a nonzero
RS codeword has at most `k − 1` zeros, so
  **every subspace of `V^*` of dimension `≤ m − 3` carries weight `≤ δ − 1`, while every heavy hyperplane carries weight `≥ δ + a`.**
For equal blocks this is the block Singleton lemma of (eee); in general it says: removing from a heavy hyperplane `H` any subspace of codimension
`≥ 2` in `V^*` leaves weight `≥ a + 1` in `H`. Equivalently `V ∩ C`, restricted to `U`, is a code of length `|U|`, dimension `m − 2` and minimum distance
`≥ D + 1`, and the bad words are words of `V` at weight `≤ D − a`, i.e. `a + 1` below that distance.

*(4) Self-similarity `[P]`.* Bad words supported in a fixed `U` (`|U| ≥ D`) are the low-weight words of `C'(U) = C(U) ⊕ ⟨x, y⟩` with `C(U)` the shortened
code, `C(U) ≅ Λ_{μ_N∖U}·F[X]_{<δ}` on `U`: a generalized RS code `GRS(U, δ)` of length `D + δ`, dimension `δ`, distance `D + 1`. Bad `λ` ⇔ `x + λy` lies within
distance `e` of `GRS(U, δ)` (`x, y` the slope-0 and slope-∞ words of `C'(U)`). **The problem on `U` is the same problem for an RS code on the
evaluation set `U`, with the same excess `a`** (agreement `δ + a = dim + a`). Consequence via the Johnson-radius proximity gap for RS on
arbitrary evaluation sets (BCIKS): agreement `δ + a` exceeds the Johnson threshold `√((D + δ)δ)` iff `δ(D − 2a − 1) ≤ a² + D`, i.e. at the prize
**`|U| ≤ D + 133`**; such a localised family has `poly(N)` slopes or is CA on `U` (BCIKS bound and constants not checked here).

*(5) The core as one extremal problem `[C]`.* By (2)–(3), with `T = |U| = D + δ`: **a weighted point configuration in `P^{m−1}` (weights = block
sizes, total `T`), arising as the projection of the points `(1, y, …, y^{k−1}, u(y), v(y))`, `y ∈ U`, in which every subspace of dimension `≤ m − 3`
weighs `≤ δ − 1`; count the hyperplanes of weight `≥ δ + a`, by slope.** The coherent family: `m − 2 = k/M`, classes = the `N/M` cosets of weight `M`
plus residual, heavy hyperplanes = `(D/M − 1)`-sets of cosets: `C(N/M + 1, D/M − 1)`. Points in general position (any `m` classes span) carry no heavy hyperplane at all (a hyperplane
holds `≤ m − 1` singleton classes, and `m − 2 ≤ δ` by Singleton for `V ∩ C`, so weight `≤ δ + 1 < δ + a`): every bad word is a forced
degeneracy of the configuration (`H_x` holds `≥ δ + a` points), the forced lines realise `K` of them by choice of `(u, v)`, and the question is
how many heavy hyperplanes a configuration can have beyond those it was forced to have. The extremal question is
how much weight concentration (heavy classes, or many classes on low-dimensional flats) the flat bound and the moment-curve origin
allow. Heavy classes are blocks of size `≥ (a + 1)/2` ((eee)(2)); classes concentrated on flats are near-CA ((ccc) Lemma A, (6) of (ccc));
the remaining case is the near-pencil band of (eee)(5). The prize is not proved.

**(ggg) Zero-set combinatorics cannot see the spread core; the forcing numerology `[P]`+`[X]`+`[D]`** (paper work only).
*(1) Intersection bounds from divided differences `[P]`.* Zero sets `Z_i = U ∖ E_i` (`|Z_i| ≥ δ + a`). Pairs: the plane `⟨x_i, x_j⟩` is transverse to
`A = V ∩ C`, so `|Z_i ∩ Z_j| ≤ δ + a − 1` unless the line is CA on `U ∖ (Z_i ∩ Z_j)` (no gain). Triples: `Δ_{ijk} ∈ A ∖ 0` vanishes on `Z_i ∩ Z_j ∩ Z_k`, so
`|Z_i ∩ Z_j ∩ Z_k| ≤ δ − 1`. `j`-tuples of independent words: `span ∩ A` has dimension `j − 2`, so the common zeros satisfy `|∩ Z| ≤ δ − j + 2`.
*(2) Moment bound `[P]`.* With `d(y) = #{i : y ∈ Z_i}`, `Σ_y C(d(y), j) ≤ C(B, j)(δ − j + 2)` and `Σ_y d(y) ≥ B(δ + a)`; convexity gives, for large `B`,
`(δ + a)^j ≤ (δ − j + 2)·T^{j−1}` (`T = D + δ`). The best `j` bounds `B` only when `δ ≲ a³/D² ≈ 2` (`j = 3`); for `δ = D` (full union) no `j` works.
`[X]` as a route: random sets of size `k + a ≈ N/2` have triple intersections `≈ N/8 ≪ δ`, so every necessary condition from (1) is met by spread
families; **the spread core is invisible to set-system combinatorics** (the Johnson barrier again). Spread words are constrained only by
linear algebra in the line parameters: each costs `a − 1` conditions, and amplification is a rank drop (excess intersection of the
Schubert conditions `σ_{a−1}(Π_E)` on `Gr(2, D)`).
*(3) Forcing numerology `[P]`.* `B` incidences with free challenges impose `Ba` linear conditions on `(s_u, s_v) ∈ F^{2D}` with `B` free parameters `λ_i`,
and the solution set is invariant under `GL_2` (dimension 4: `(s_u, s_v) ↦` invertible combinations, `λ` moving by Möbius maps). A line exists
generically iff `B(a − 1) ≤ 2D − 4 = dim Gr(2, D)`. At the prize `a − 1 = 8192 = M_P`, so `B(a − 1) = 2^{13}B` and **`K = 127 = N/M_P − 1`, while `B = 128 = N/M_P`
needs excess exactly 4 = dim GL_2**: the adversary's free count is one less than the number of Planck quotient points, and the first
unforced incidence costs exactly the Möbius freedom of the challenge. Beyond 128 each incidence costs `8192` more.
*(4) What the closing step must be `[D]`.* By (2) and (fff), every combinatorial or averaging argument stops at Johnson-type radii;
by (ww) and (zz), analytic cancellation cannot supply `128` bits per condition. What remains is algebraic: **classify the excess
components of the incidence locus `{(ℓ, E_1, …, E_B) : ℓ meets every Π_{E_i}}` for `B ≥ 128` over `Z[ζ_N]`** (in characteristic 0 these should be
exactly the block families of (ccc)–(eee): cosets/dihedral blocks via block rigidity, and flats via Lemma A), **and show `r` is a prime of good
reduction for that classification** (no new excess components mod `𝔭`). The block Singleton lemma already confines block components to
the Planck band; the open pieces are near-pencil rigidity there and the good-reduction transfer. The prize is not proved.

**(hhh) Near-pencil rigidity in characteristic 0 via Lüroth and Beukers–Smyth; the band count; the transfer to `r` stated
`[P]`+`[T]`+`[C]`** (paper work; one closed-form evaluation). Setting of (eee)(4)–(5): equal blocks of size `b` in the band
`(a + 1)/2 ≤ b ≤ a`, slack `s ≤ 2b − a − 1 < b`, rank-one space `Φ` of dimension `m ≥ 2`.
*(1) All blocks are fibres of one rational function `[P]` (any field).* Every ratio of two elements of `Φ` is constant on every block, so the
Lüroth generator `π_0` of `F(Φ) = F(π_0)` (a rational expression in those ratios) is constant on every block. Its degree is at most the degree
of any non-constant ratio; the ratio `φ_{S'∪i}/φ_{S'∪j} = Λ_{B_i}ψ_{S'∪i}/(Λ_{B_j}ψ_{S'∪j})` of (eee)(4) has degree `≤ b + s`. So `b ≤ d_0 := deg π_0 ≤ b + s < 2b`:
**each block lies in one fibre of `π_0`, and each fibre holds at most one block plus at most `s` other points.**
*(2) Characteristic 0 `[P]` (Laurent; Beukers–Smyth, *Cyclotomic points on curves*: at most `22·V(f)` torsion points off torsion-coset factors,
`V` the area of the Newton polygon, confirmed at source by search).* The curve `C_{π_0} = {π_0(x) = π_0(y)} ∖ Δ` has Newton polygon inside the
`(d_0 − 1)`-square, and each block gives `b(b − 1)` ordered torsion points on it. By (ddd)(6) its torsion-coset components are `y = ζx` or `xy = ζ`.
Either `π_0` is invariant under a rotation or a reflection — then `π_0 = π_1 ∘ X^M` (or `π_1 ∘ (X + c/X)`), blocks map into fibres of `π_1` on the
quotient line, and the argument repeats with all degrees divided by `M` (the bound below is scale-invariant); it ends either with `π_k` a Möbius
map (**every block is a coset of `μ_M` minus at most `s` points**: the coherent structure) or with a non-symmetric `π_k`. If `π_0` (or the
last `π_k`, at its own scale) has no rotation or reflection symmetry, then
  **`n'·b(b − 1) ≤ 22 (d_0 − 1)² ≤ 22 (b + s − 1)²`.**
*(3) The band is inside the budget in characteristic 0 `[T]`* (closed-form evaluation of `max_j C(n', j)`, `j ≤ (D − a)/b`,
`n' ≤ min(⌊N/b⌋, 22(b + s − 1)²/(b(b − 1)))`, `s = 2b − a − 1`, `b = 4097..8193`): **at most `2^{83.4}` challenges per non-symmetric family**
(worst `b = 8102`, `n' = 87`). The budget `2^{126.86}` is met for any Beukers–Smyth-type constant `c ≤ 16.8` (in `c(d_0 − 1)²·2` ordered pairs; the true
constant is `11` in that normalisation). Together with (eee): in characteristic 0, every equal-block family of bad words is either coherent
(cosets of `μ_M` up to `s` points, at the Planck scale, counted by the census) or carries at most `2^{123.2}` (large blocks) or `2^{83.4}` (band)
challenges. Gaps in this char-0 statement `[C]`: the descent bookkeeping when a block meets several cosets, mixed block sizes in one
configuration ((fff)(2) produces arbitrary weights), and the number of families per line.
*(4) The transfer to `r` `[D]`+`[C]`.* Over `F_r` the line, hence `π_0`, is `F_r`-rational and adversarial; Beukers–Smyth does not apply. The
statement needed: **over `F_r`, a rational function of degree `d_0 < 2b` (`b ≥ 4097`) has at most `≈ 16.8·2(d_0 − 1)²/(b(b − 1))` fibres containing `b` points
of `μ_N`, unless it is a Möbius transform of `X^M` or of `X^M + c/X^M`.** Positive-characteristic subgroup bounds do not reach it: Heath-Brown–
Konyagin's `12mn²(m + n)|G|^{2/3}` with `m = n ≈ 2^{13}` gives `2^{70}` points against the `≈ 2^{31}` allowed, because here the degree (`2^{13}`) is
comparable to `|G|^{2/3}` (`2^{13.3}`). Generically the count is tiny: `π_0` has `2d_0 + 2` coefficients and each block in a fibre imposes `b − 1`
conditions, so at most `2(b + s)/(b − 1) ≤ 4` blocks are free; every further block is a rank drop of an explicit matrix over `Z[ζ_N]` (CRT/rational
reconstruction `P ≡ t_i Q (mod Λ_{B_i})`) modulo `𝔭`. **The prize's arithmetic core is now this one statement: good reduction at `𝔭` of "many
`μ_N`-blocks in the fibres of one low-degree rational function".** The prize is not proved.

**(iii) The transfer to `r` as one uniform statement: at most 130 blocks `[T]`+`[P]`+`[C]`** (closed-form evaluation; paper work).
*(1) The target is uniform `[T]`.* For each `b` in the band, the largest `n'` with `max_{j ≤ (D − a)/b} C(n', j) ≤ 2^{126.86}`: `n_max = 130` for every
`b ≤ 8064` (`N/b` = 255, 209, 174, 149, 131 at `b` = 4097, 5000, 6000, 7000, 8000), and `n_max = ⌊N/b⌋` (trivial) for `b ≥ 8102`. So the needed statement is:
  **(T130) Over `F_r`, for `4097 ≤ b ≤ 8193`, no rational function of degree `d_0 < 2b` has more than 130 fibres each containing at least `b` points of
  `μ_{2^{20}}`.**
No exception is needed: the structured functions stay below it (`X^M` with `M = 8192`: 128 fibres of 8192 points; `X^M + c/X^M` with `M = 4096`,
`c ∈ μ_{N/M}`: 128 fibres of 8192 points; smaller `M` have fibres `< b`). (T130) asks for a factor `≤ 2` over the trivial bound `n' ≤ N/b`, and only
for `b < 8102`.
*(2) Heuristic `[D]`.* `π_0 = P/Q` has `2d_0 + 1 < 4b` free coefficients; a block in a fibre costs `b − 1` conditions (each `255` bits) and offers
`log₂ C(N, b) ≈ 2^{15.3}` bits of choice: at most about 4 blocks are free, and 131 would need a coincidence of size `≈ 2^{27}` bits.
*(3) Reformulations `[P]`.* (a) **Rational reconstruction:** with `τ` the block-constant interpolant (`τ = t_i` on `B_i`, `deg τ < n'b`),
`P ≡ τQ (mod Λ_{∪B_i})` with `deg P, Q ≤ d_0 < 2b ≪ n'b/2`; generically this needs `n'b ≤ 2d_0 + 1`, i.e. `n' ≤ 3`. (b) **Graeffe fold:** with
`A_T = P − TQ`, the `N`-th Graeffe transform `𝒢_T(Y) = Res_X(A_T(X), X^N − Y)` (degree `d_0` in `Y`, computed by 20 squarings
`A(X)A(−X) = E(Y)² − Y·O(Y)²` along the tower) has a root of order `≥ b` at `Y = 1` for each block value `t_i`: (T130) bounds the number of `T` at
which a 20-fold iterated norm of a pencil acquires a `b`-fold root at 1. (c) **Value set:** (T130) says `π_0|_{μ_N}` cannot be `≥ b`-to-1 on more
than `130·b` points, a value-set statement for low-degree rational functions on a multiplicative subgroup of a prime field (Wan-type
value-set bounds are for `π_0` on all of `F_q`; the subgroup version is what is needed).
*(4) Assessment `[D]`.* The chain (ccc)–(iii) reduces the safety half, in characteristic 0 and modulo the bookkeeping gaps of (hhh)(3), to
the census plus (T130) at the prize prime. (T130) has the same shape as the prize — a low-degree object agreeing with block-constant
data on many points — but in a regime where the degree (`< 2^{14}`) is far below the domain (`2^{20}`), where the random model has a margin of
`≈ 2^{27}` bits, and where no structured counterexample exists. The prize is not proved.

**(jjj) Smooth-domain tricks against (T130) `[P]`+`[D]`+`[C]`+`[X]`** (paper work only). `π_0 = P/Q` over `F_r`, `deg = d_0 < 2b`, blocks `B_i` (`|B_i| ≥ b`) in
fibres; `K(x, y) = (P(x)Q(y) − P(y)Q(x))/(x − y)` (bidegree `≤ (d_0 − 1, d_0 − 1)`); collision count `Σ_fibres f(f − 1) ≥ n'b(b − 1)`.
*(1) Rotation collisions `[P]`.* For `ω ∈ μ_N ∖ 1`, `K_ω(x) = P(x)Q(ωx) − P(ωx)Q(x)` has degree `≤ 2d_0 − 2` (top and bottom coefficients cancel); it vanishes
identically iff `π_0(ωX) = π_0(X)`. So a `π_0` with no rotation symmetry has at most `2d_0 − 2` collisions `(x, ωx)` per `ω`, and
`n' ≤ (N − 1)(2d_0 − 2)/(b(b − 1)) < 4N/b`. Reflections `(x, c/x)` likewise. **Every rotation that carries more than `2d_0 − 2` collisions is a
symmetry of `π_0`**, and a symmetry descends the problem to the quotient (hhh)(2). Short of (T130) by a factor `4N/b ÷ 130 ≈ 8` at `b = 4097`.
Second moments of the ratio functions `r_{B_i}(ω) = |B_i ∩ ω^{−1}B_i|` (positive definite, pointwise `Σ_i r_{B_i}(ω) ≤ 2d_0 − 2`) give nothing more; higher
collision moments (triples via common roots of `K_ω, K_{ω'}`) are weaker. `[X]` as a closing route on its own.
*(2) Lift or accident `[P]`.* Teichmüller embeds `μ_N` in `Z_r`. A configuration (blocks, `π_0`) that lifts to characteristic 0 is bounded by Beukers–
Smyth ((hhh), `≤ 2^{83.4}`). Non-liftable ones are rank drops mod `𝔭` of the CRT system `P ≡ t_i Q (mod Λ_{B_i})`. Hensel does not help: the system is
overdetermined for `n' > 4` (no smooth points of expected dimension). If `π_0` has a rotation or reflection symmetry, (hhh)(2) descends to `π_k` on `μ_{N/M}`. When the descent reaches
the Planck quotient (`M ≥ 4096`: degree `≤ 3`, blocks of size `≤ 2` on `μ_{256}` or `μ_{128}`), the obstruction integers live in `Q(ζ_{256})` and are short,
and the squeeze of (nn) should apply (`|N| ≤ H^{φ} < r` needs house `H < 2^{1.99}` at `φ = 128`, `H < 2^{3.98}` at `φ = 64`; to check case by case).
Otherwise the descent stops at a non-symmetric `π_k` on a larger quotient, which is the same problem with `N` replaced by `N/M`. So
**the hard case of (T130) at `r` is a non-symmetric rational function** (at whatever level of the tower it first appears).
*(3) The tool that would close it: a degree-linear Stepanov bound `[C]`.* For a non-symmetric `π_0` everything reduces to counting
`#{(x, y) ∈ μ_N² : x ≠ y, π_0(x) = π_0(y)}` — points of a separated-variables curve on the subgroup grid. Trivial: `≤ N(d_0 − 1)` (gives `n' ≤ 2N/b`). Rotation
collisions: same order. Heath-Brown–Konyagin / Corvaja–Zannier: `≪ d^4 |G|^{2/3}` (too weak at `d ≈ 2^{13}`, `|G|^{2/3} ≈ 2^{13.3}`). **If Stepanov's method gives
`≤ C·d_0·N^{2/3}` for separated-variable curves `π_0(x) = π_0(y)` on a subgroup (`N < r^{3/4}`, `d_0 < r/12`), then `n' ≤ 2C·N^{2/3}/b ≈ 5C`, and (T130) holds for
`C ≤ 26`;** with `d_0^{4/3}N^{2/3}` it holds for `C ≲ 1.3`. Stepanov's auxiliary polynomial uses `x^N = 1` on `μ_N` to keep the degree of `Ψ(X) = Σ c_{ij}(X)·(X^N)^j`
low while its derivatives stay low-degree (`(X^N)' = N X^{N−1} = N/X` on `μ_N`) — the smooth domain as an algebraic input. For separated variables
the natural auxiliary is `Ψ(X) = Σ_{i,j} c_{ij} X^i π_0(X)^j` (low degree in `π_0`, high multiplicity on the `n'` block values), with the subgroup entering
through the collapse `X^{N+i} = X^i`. This is the precise smooth-domain lemma (T130) needs; it is a statement about one family of curves, at
`|G| = r^{0.08}`, far inside Stepanov's range. The prize is not proved.

**(kkk) Attempt at the degree-linear Stepanov lemma: the `d^{4/3}` version is a theorem, the linear one is not reachable this way
`[P]`+`[X]`+`[T]`+`[C]`** (paper work; one closed-form evaluation). `S(π) = #{(x, y) ∈ μ_N², x ≠ y, π(x) = π(y)}`, `deg π = d`, `π` with no rotation
`x ↦ ωx` and no reflection `x ↦ c/x` (`ω, c ∈ μ_N`) as a symmetry.
*(0) Correction of the statement `[X]`.* `S ≤ C·d·N^{2/3}` is false as stated: a single fibre can be any `d` points of `μ_N` (`P − tQ = Λ_B`), giving
`S ≥ d(d − 1)`, which exceeds `C d N^{2/3}` once `d > C N^{2/3}` (our band has `d` up to `2^{14} > N^{2/3} = 2^{13.3}`). The corrected target is
`S ≤ C(d N^{2/3} + d²)`; it still gives `n' ≤ C(2N^{2/3}/b + 4) ≲ 9C` blocks, so (T130) for `C ≲ 14`.
*(1) What is provable: `S ≪ N^{2/3} d^{4/3}` `[P]`, modulo the exact statement of Corvaja–Zannier, JEMS 15 (2013), Thm 2 (abstract level:
for `u, v` multiplicatively independent on a curve over `F̄_p`, `Σ_ν min{ν(1 − u), ν(1 − v)} ≤ max{3·∛2·(deg u·deg v·χ)^{1/3}, 12 deg u deg v/p}`,
`χ = |S| + 2g − 2`; constant to be checked).* Apply it on each component of `C_π` (bidegree `(d − 1, d − 1)`, arithmetic genus `≤ (d − 2)²`) with `u = x^N`,
`v = y^N` (`deg u = deg v ≤ N(d − 1)`): `μ_N²`-points are common zeros of `1 − u, 1 − v`. `u, v` are multiplicatively independent on every
component carrying `μ_N²`-points: a dependence `x^α y^β = const` is a coset component, which by the degree argument of (ddd)(6) is `y = cx`
or `xy = c`, i.e. a symmetry with `c ∈ μ_N` (excluded) or a component without `μ_N²`-points. The characteristic-`p` term `12N²d²/r` is negligible.
Summing over components (superadditivity of `e^{4/3}`): **`S ≤ c·N^{2/3} d^{4/3}`, `c ≈ 4.8`.**
*(2) It does not reach (T130) `[T]`.* Against the trivial `S ≤ N(d − 1)`, the ratio is `c(d/N)^{1/3} = 0.75, 0.89, 1.0, 1.1, 1.18` at `b = 4097, 5000, 6000, 7000, 8000`
(`d_0 ≤ 3b − a − 1`): the bound gives `n' ≤ 192` at `b = 4097` (need 130) and is weaker than trivial above `b ≈ 6000`. At the prize degrees
(`d ≈ N^{0.6–0.7}`), Stepanov on the curve saves nothing.
*(3) Why the method stops at `d^{4/3}` `[D]`.* Stepanov's auxiliary function on `C_π` must exist by Riemann–Roch, which costs the genus
`g ≈ d²`; balancing against vanishing order gives `(deg u · deg v · g)^{1/3} ≈ (N d · N d · d²)^{1/3} = N^{2/3}d^{4/3}`. A degree-linear bound needs an
auxiliary that does not pay for the genus of the collision curve, i.e. working on the base line `P¹_x` rather than on `C_π`. There the
natural auxiliary `Ψ(X) = Σ c_{ijk} X^i X^{kN} π(X)^j Q(X)^J` fails: the block condition `π(x) = t_l` has unknown constants, and the derivatives of `π^j`
are not constant on blocks, so the vanishing conditions do not collapse to low degree the way `(f^N)' = N f'/f · f^N` does for `f(x) ∈ G`.
*(4) Status `[C]`.* The degree-linear (corrected) lemma is not proved; curve-Stepanov provably cannot give it at these degrees. Routes
left for (T130): (a) a base-line Stepanov using a second subgroup condition (e.g. that the block **values** `t_l` or the block **products**
`e_b(B_l)` lie in a structured set — for fibres inside `μ_N` the products `Π_{x∈B} x ∈ μ_N`, which is a usable `G`-membership); (b) exploiting `s`
(near `b = 4097`, `s ≈ 0` and blocks are whole fibres, so `Π_{t∈T}(P − tQ)` divides `X^N − 1`: a composition-divisibility problem for `X^N − 1`);
(c) the arithmetic route (lift or accident) of (jjj)(2). The prize is not proved.

**(lll) Route (a): block products `[P]`+`[X]`+`[C]`** (paper work only). Pencil `A_t = P − tQ`, `deg = d`, leading coefficients `p, q`, constant terms
`P_0, Q_0`; block value `t_l`, block `B_l ⊆ π^{−1}(t_l)`, `A_{t_l} = Λ_{B_l} R_l`, `deg R_l ≤ s`.
*(1) Every symmetric function of a fibre is Möbius in its value `[P]`.* The monic fibre polynomial is `A_t/(p − tq)`, whose coefficients are
`(P_j − tQ_j)/(p − tq)`: all elementary symmetric functions of `π^{−1}(t)` are linear-fractional in `t` with one common denominator. In particular
the product of the fibre is `e(t) = ±(P_0 − tQ_0)/(p − tq) =: ±μ(t)`, and the block product is `e(B_l) = ±μ(t_l)/e(R_l)`.
*(2) One subgroup condition `[P]`.* If `s = 0` (blocks are whole fibres; at the prize this is the bottom of the band, `b ≈ 4097`), `e(B_l) ∈ μ_N`, so
**`μ(t_l) ∈ ±μ_N` for every block value: the block values lie in the preimage of the subgroup under one Möbius map.** For `s > 0` the same holds up to the
`s` residual roots (`μ(t_l) ∈ ±μ_N·e(R_l)`).
*(3) Why it does not close `[X]`.* Stepanov's method needs two subgroup conditions on one variable (classically `x ∈ G` and `x + 1 ∈ G`); with
one, `|μ^{−1}(±μ_N)| = 2N` is the trivial bound. The candidate second conditions all collapse: (i) the reversed pencil `π^*(x) = π(1/x)` has the
same block values and fibre product `1/μ(t)` (the same condition); (ii) reciprocity `e_j(B^{−1}) = e_{d−j}(B)/e_d(B)` is a tautology for pencils;
(iii) fold traces `Tr_{π^{−1}(t)}(x^{N/2^j})` take values in sums of `2^j`-th roots of unity (for `j = 1`, integers in `[−d, d]`), but they are rational
functions of `t` of degree `≈ N/2^j`, so preimage counting gives nothing; (iv) products of two blocks add nothing. The coherent case has two
conditions (`π = X^M`: `t_l ∈ μ_{N/M}` and `μ(t_l) = ±t_l`); a general `π` has only the product condition.
*(4) What would close route (a) `[C]`.* A second, independent subgroup condition on the block values — for instance that `T` lies in a coset of a
subgroup, or that a second Möbius image of `T` lies in `μ_N`. Then the base-line Stepanov with `u = μ(t)^N`-type functions on `P¹_t` (genus 0, degree 1)
would give `|T| ≪ N^{2/3}`, i.e. `n' ≤ 2^{13.3}` — still far above 130. **Even a successful two-condition Stepanov on the `t`-line is too weak for
(T130)** (it bounds the number of block values by `N^{2/3}`, while (T130) needs 130 with blocks of size `≈ 2^{12}–2^{13}`); the block size must enter
the count, which a one-point-per-block Stepanov does not see. So route (a) is closed as a route to (T130). The prize is not proved.

**(mmm) Route (b): composition divisibility is block rigidity at `r`, and what its proof needs there `[P]`+`[X]`+`[C]`** (paper work only).
Case `s = 0` (bottom of the band, `b = d ≈ 4097`): every block is a whole fibre, `Z := π^{−1}(T) ⊂ μ_N`, `Λ_Z = c·Q^{n'}h(π)` with `h(t) = Π_{t_l∈T}(t − t_l)`, and
`Λ_Z·Λ_{μ_N∖Z} = X^N − 1`.
*(1) Derivative identity `[P]`.* Differentiating at `x ∈ π^{−1}(t_l)` and using `Λ_Z'(x)Λ_{Z^c}(x) = N x^{N−1} = N/x` on `μ_N`:
`Ω(X) := X·Λ_{Z^c}(X)·Q(X)^{n'−2}·W(X)` (`W = P'Q − PQ'`, `deg Ω ≤ N − 1`) is **constant on every fibre over `T`**, `Ω|_{π^{−1}(t_l)} = N/(c h'(t_l))`, and vanishes on
`Z^c`. (No contradiction by degree: a function on `μ_N` is any polynomial of degree `< N`.)
*(2) The pencil `[P]`.* The block locators `Λ_{B_l} = (P − t_l Q)/(p − t_l q)` all lie in the pencil `⟨P, Q⟩`. In the polynomial case (`Q` constant)
they differ only in the constant term, so all blocks share `e_1, …, e_{d−1}` (equivalently the first `d − 1` power sums, i.e. the Fourier
coefficients of `1_{B_l}` at frequencies `1..d − 1` agree), and by Kozen–Landau the right factor `P` is the polynomial part of `Λ_Z^{1/n'}`, a function of
`Z` alone: **in the polynomial case the adversary disappears and (T130) becomes a property of subsets `Z ⊂ μ_N`.** In general: (T130) at `s = 0`
**is the block rigidity statement (`THE_BLOCK_RIGIDITY_THEOREM.md`) over `F_r`**: disjoint `μ_N`-blocks of size `M = d` with locators in one pencil.
*(3) Why the char-0 proof does not transfer `[X]`.* It uses two operations that `F_r` lacks: (i) **complex conjugation** for the normal form
(`V^* = (−1)^M ω̄ V` for roots on the unit circle, giving `Ê = (−1)^M F̂^*`); over `F_r`, reversal without conjugation gives
`V_B^* = (−1)^M e(B) V_{B^{−1}}`, which relates the pencil to the pencil of the **inverse** blocks, not to itself; (ii) **Galois dilation**
`σ_a(V_B) = V_{B^a}`, which maps the pencil to the pencil of the dilated blocks; over the prime field `F_r` there is no field automorphism,
and `V_{B^a}(X^a) = ±Π_{η∈μ_a} V_B(ηX)` (for `a | r − 1`, e.g. `a = 3, 11, 19`) is of degree `a` in the pencil parameter, so the dilated blocks
need not lie in a pencil.
*(4) What transfers `[P]`.* The proof of §§2–4 of the block rigidity theorem goes through over `F̄_r` verbatim **for any block system whose
pencil is closed under inversion `B ↦ B^{−1}` and under the dilations `B ↦ B^a`, `a ∈ {3, 5, 7, 11, 13}`** (the polynomial `R` of degree `≤ 2ad` vanishing
on `rM` points, and `G(ξX)^a = G(X)^a` with `ξ ∈ μ_a(F̄_r)`, are characteristic-free for `p > 2ad`). In characteristic 0 this closure is automatic
(Galois and conjugation act on the pencil); over `F_r` **it is exactly the condition that the configuration lifts**: a pencil of `μ_N`-blocks
defined over `Q(ζ_N)` is Galois-stable. So route (b) identifies the arithmetic core precisely: **(T130) at `s = 0` follows if every pencil of more than 130
disjoint `μ_N`-blocks of size `≈ 2^{12}` over `F_r` is closed under inversion and dilation** (it is then a coset pencil, with at most 128 blocks). The case `s > 0` needs the
near-pencil version. The prize is not proved.

**(nnn) Route (c): lift or accident — the accident is a relation among reduced cyclotomic `{2}`-units `[P]`+`[X]`+`[D]`+`[C]`** (paper work only).
Case `s = 0`: blocks `B_1, …, B_{n'} ⊂ μ_N`, locators in one pencil over `F_r`. Teichmüller: `μ_N ⊂ Z_r` and `Z[ζ_N] → Z[ζ_N]/𝔭 = F_r` is a bijection on `μ_N`.
*(1) The pencil is defined in characteristic 0 `[P]`.* `Λ̃_{B_1}, Λ̃_{B_2} ∈ Z[ζ_N][X]` span a char-0 pencil `L̃`, with ratio function `ρ̃ = Λ̃_{B_1}/Λ̃_{B_2}` (degree `M`) defined
over `Q(ζ_N)`. Mod `𝔭` every other block satisfies `Λ_{B_k} ≡ Λ_{B_2} + α_k(Λ_{B_1} − Λ_{B_2})` with `α_k = (ω_k − ω_2)/(ω_1 − ω_2)` (affine branch, block products
`ω_k ∈ μ_N`), so **the pencil, and the value of each block, are determined by `B_1, B_2` and the block product.** The configuration lifts iff each
`B_k` is a fibre of `ρ̃` in characteristic 0; otherwise `B_k` is an accident of the char-0 function `ρ̃`.
*(2) The accident condition is multiplicative `[P]`.* For `x ∉ B`, `Λ̃_B(x) = Π_{z∈B}(x − z) = x^{|B|} Π_z (1 − z/x)`, and `N(1 − ζ^j)` is a power of 2: **`Λ̃_B(x)` is a
`{2}`-unit** (the smooth-norm fact of (gg)). Hence `ρ̃(x) = Λ̃_{B_1}(x)/Λ̃_{B_2}(x)` is a `{2}`-unit for `x ∉ B_1 ∪ B_2`, with exponent vector
`c(x) = 1_{x^{−1}B_1} − 1_{x^{−1}B_2}` on the generators `1 − ζ^j` (plus a root of unity). Two points `x, y` of one accidental block satisfy `ρ(x) = ρ(y)` mod `𝔭`
with `ρ̃(x) ≠ ρ̃(y)`: **`c(x) − c(y)` lies in the lattice `L_r` of multiplicative relations among the reduced cyclotomic numbers `1 − ω^j ∈ F_r^×` but not
in the char-0 relation lattice `L_0`** (generated by `1 − ζ^{−j} = −ζ^{−j}(1 − ζ^j)` and the distribution relations; Bass–Ennola).
*(3) Why the standard tools fail `[X]`.* (i) Squeeze: `ρ̃(x) − ρ̃(y)` is a difference of two `{2}`-units (an `S`-unit equation shape) with house up to
`2^{2M}`; its norm is far above `r`. (ii) Galois averaging ((yy)): saves `log r`, not `r`. (iii) Tate–Voloch (torsion points stay `𝔭`-adically far
from a fixed subvariety; Tate–Voloch for linear forms, Scanlon in general): the constant depends on the subvariety and is not effective, while
here the curve `C_{ρ̃}` varies with `(B_1, B_2)` and the prime is fixed. (iv) Short relations: `L_r ⊃ L_0` has index `≤ r − 1` in rank `≈ φ(N)/2 = 2^{18}`, so
`L_r ∖ L_0` contains very short vectors (the `s(𝔭) ≈ 15`-term relations of §49(c)); a single accident is cheap. **What (T130) forbids is not one
accident but a coherent family: `≈ n'M(M − 1) ≈ 2^{31}` relations `c(x) − c(y) ∈ L_r` all generated by one pair `(B_1, B_2)`, organised into `n' > 130` fibres.**
*(4) Where the analytic and arithmetic inputs would act `[D]`+`[C]`.* The object is the reduction map `O_S^× → F_r^×` on the `{2}`-units of `Z[ζ_N]` (rank `2^{18}`,
target cyclic of order `r − 1 = 2^{32}·(odd)`). Its image and kernel are computable data of the single prime `r` (the subgroup of `F_r^×` generated by the
`1 − ω^j`, and the relation lattice `L_r`). Artin/Hooley-type statements (GRH-conditional) concern this image for most primes; for the fixed `r`
it is a finite computation. **Route (c) reduces (T130) at `s = 0` to: the kernel lattice `L_r` contains no "block-coherent" family — `2^{31}` differences
`c(x) − c(y)` of exponent vectors of one ratio function, organised into more than 130 fibres.** The random model puts this at `≈ 2^{−2^{27}}`; no
proof. With routes (a), (b), (c) all reduced to statements about the single prime `r`, the remaining core is arithmetic of the reduction of
cyclotomic `{2}`-units modulo `𝔭`. The prize is not proved.

**(ooo) Special properties of the prize prime from the BLS construction `[T]`+`[X]`+`[D]`** (one short computation in `F_r`; sympy for the control
primes). *`[T]` Facts.* `r = Φ_12(u) = u⁴ − u² + 1` with `u = −0xd201000000010000 = −2^{16}w`, `w ≡ −1 (mod 2^{32})`; hence `r − 1 = u²(u² − 1)` and `v_2(r − 1) = 32` comes
entirely from `u²`. `r = (u² − 1)² + u²`: the Gaussian prime above `r` is `π_i = (u² − 1) + iu` with `u² − 1 ≡ −1 (mod 2^{32})` and `v_2(u) = 16`, i.e. **`π_i ≡ −1
(mod 2^{16})`: the split prime is glued to the ramified prime `1 + i` to depth `(1 + i)^{32}`**. Control: for random primes with `v_2(p − 1) = 12, 16, 20`
the even Gaussian coordinate has mean 2-adic valuation `2.98` (max 7–10 in ~100 primes each), independent of `v_2(p − 1)`; `r` has 16 — exceptional
(heuristically a `≈ 2^{−13}` event among primes `≡ 1 mod 2^{32}`). In `F_r`: `u` is a primitive 12th root of unity, `i ≡ ±u³ = ∓2^{48}w³`, and `μ_{2^{32}} ⊂ F_r`
(12 levels of the 2-tower beyond the domain `μ_{2^{20}}`; the Frobenius of `F_{r²}` acts on `μ_{2^{33}}` as the antipode `x ↦ −x`).
*`[X]` The natural test of whether this depth reaches the accident lattice.* If the depth made the reduced cyclotomic numbers `1 − ω^j` high
`2`-power residues, the 2-part of every relation in `L_r` ((nnn)) would be automatic. It does not: for `ω` a primitive `2^{20}`-th root, the 2-part
of `1 − ω^j` has order `2^{25}`–`2^{32}` (`j = 1..19`), and none of `j = 1..199` lies in the odd-order subgroup. The 2-components are generic.
*`[D]` Where the special structure could still act.* (i) Explicit reciprocity (Artin–Hasse type laws at the ramified prime) computes `2`-power
residue symbols of cyclotomic numbers from the 2-adic expansion of a primary generator of `𝔭`; `r`'s generator in `Q(i)` is exceptionally deep, so
the symbols of order `≤ 2^{16}` attached to `Q(i)`-rational data are constrained — but characters of order `≤ 2^{12}` are trivial on `μ_N` (`μ_N ⊂ (F_r^×)^{2^{12}}`),
and the test above shows no degeneracy at the level that matters. (ii) Relations in `F_r` mixing the domain with small integers:
`Π_{j odd}(1 − ω^j) = Φ_N(1) = 2`, so `2^{16} = u/w` gives `(Π_{j odd}(1 − ω^j))^{16} ≡ ζ_{12}^{±1}·w^{−1}`, a relation between cyclotomic numbers, a 12th root
of unity and the odd integer `w` — not a relation inside `L_r` (`w` is not a cyclotomic number). So the BLS form makes `r` 2-adically special in
`Q(i)` and `Q(ζ_{12})`, but no consequence for the reduction of `{2}`-units of `Z[ζ_{2^{20}}]` has been found. The prize is not proved.

**(ppp) Explicit reciprocity with the deep Gaussian prime: the 2-part of the accident lattice is pseudo-random `[T]`+`[X]`+`[D]`** (scratch
`recip.py`, BLS12-381 `r`, generator 7; ~1 min). *Setup.* `F_r^× = μ_{2^{32}} × H` (`|H|` odd); explicit reciprocity (Artin–Hasse-type laws at the ramified prime)
can only compute the **2-part** `D(j) := dlog_{μ_{2^{32}}}(1 − ω^j)` of reduced cyclotomic numbers; a relation `c ∈ L_r` must have `Σ c_j D(j) ≡ 0 (mod 2^{32})`.
*`[T]` Data* (`j = 1..2048` plus checks): the char-0 distribution relation `D(j) + D(j + N/2) = D(2j)` holds exactly; beyond `L_0`, `D` shows no structure:
`D(j) − jD(1)` is spread over `Z/2^{32}`; `v_2(D(j))` is geometric (`1034, 506, 266, 121, 57, …` for `v = 0, 1, 2, 3, 4`, the random law `2^{−v−1}`); `D(j) mod 2^t` (`t ≤ 4`) is not
a function of `j mod 64`; `D(j)` is odd for `50.5%` of `j` (the Legendre symbol of `1 − ω^j` is unbiased). *`[X]`* The deep Gaussian prime constrains
residue symbols of `Q(i)`-rational quantities (e.g. `1 + i` is a quartic residue: with the primary generator `−π_i = (1 − u²) − iu`, the supplement
`((1 + i)/π)_4 = i^{(a − b − b² − 1)/4} = i^{(u − 2u²)/4} = 1`), but the cyclotomic numbers `1 − ω^j` of `Q(ζ_{2^{20}})` are not `Q(i)`-rational, and their 2-parts are
pseudo-random: reciprocity yields formulas (through a generator of a power of `𝔭` in `Q(ζ_{2^{20}})`, e.g. Gauss sums via Stickelberger), not structure.
*`[D]` What the 2-part still gives.* A rigorous **necessary condition** on accident families of (nnn): with `s = 1_{B_1} − 1_{B_2}` in exponent coordinates,
`F = s ⋆ D (mod 2^{32})` must be constant on every other block. Mod 2 this lives in the group ring `F_2[Z/2^{20}] = F_2[X]/(X − 1)^{2^{20}}`, a chain ring (the
ramified world), where `s ↦ s·δ` (`δ` = Legendre pattern of `1 − ω^j`) is multiplication by `(X − 1)^{v}·unit`. It is a computable property of `r`, costing
`≈ 32` bits per relation in the random model; turning it into a proof needs a statement that convolutions of the pseudo-random `D` cannot be
block-constant on 130 blocks of size `≈ 2^{12}`, i.e. a mixing property of `D` — a finite but large computation, not a structural theorem.
The prize is not proved.

**(qqq) The antipode-Frobenius gives nothing; status ledger of (ww)–(ppp) `[X]`+`[D]`.** *`[X]`* In `F_{r²}`, `v_2(r² − 1) = 33` and Frobenius acts on `μ_{2^{33}}` as
`x ↦ −x` (`x^{r−1} = (x^{2^{32}})^{(r−1)/2^{32}} = −1`), and trivially on `μ_{2^{32}} ⊂ F_r`. Every object of the problem (blocks in `μ_{2^{20}}`, the pencil, `π_0`) is `F_r`-rational, so
Frobenius fixes it; substituting `X ↦ Y^{2^{13}}` gives `φ`-stable polynomials whose root sets the antipode permutes within themselves. No automorphism of
the 2-tower acts nontrivially on `F_r`-rational data: the dilation step of block rigidity cannot be recovered from extension fields.
*Ledger.*
- `[P]` (characteristic-free): witness code `C'`; projection-matroid form; small-union Lemma A; circuit bounds; cost `a − 1` per word; divided
  differences are RS codewords; structure extraction (blocks = proportionality classes); flat bound; self-similarity on `U`; **block Singleton
  lemma ⇒ aliasing cutoff `a ≤ 2b − 1` for arbitrary blocks**; large blocks (`b ≥ a + 1`) carry `≤ C(127, 63) ≈ 2^{123.2}`; equality case = block-rigidity
  hypothesis; Lüroth: all blocks are fibres of one `π_0`, `b ≤ deg π_0 ≤ b + s`; glued-curve speciality `h¹ = D − w`; forced count `K = 127 = N/M_P − 1`, the
  128th incidence costs `dim GL_2 = 4`.
- `[P]` (characteristic 0): torsion-pair lemma (only rotation/reflection cosets); Beukers–Smyth ⇒ non-symmetric band families `≤ 2^{83.4}`.
- `[T]`/`[M]`: Planck-scale coset sums random at `r`; five-chord census controls; Mahler measure `m(Δ) = 3.43` with glass accidents `≈ 1/p`;
  witness families affine; `(T130)` threshold 130 uniform; BLS prime: Gaussian prime `≡ −1 mod 2^{16}` (exceptional), 2-parts of reduced cyclotomic
  numbers pseudo-random.
- `[X]`: square-root cancellation as a bound; Galois averaging as a bound; grid/Stepanov per condition; zero-set combinatorics; rank-greedy
  split; curve-Stepanov at prize degrees (`d^{4/3}`, no gain); block products (one subgroup condition); explicit reciprocity (2-part pseudo-random);
  antipode-Frobenius.
- `[C]` open: **(T130) at `r`** — equivalently block rigidity over `F_r` for pencils of `μ_N`-blocks (`s = 0`), its near-pencil version (`s > 0`), and
  the absence of block-coherent families in the reduction lattice of cyclotomic `{2}`-units; plus the char-0 bookkeeping (mixed block sizes,
  descent across cosets, families per line).
The prize is not proved.

**(rrr) A new technique: the derivative–Bezout method on the smooth domain (minimal-value-set theory for subgroups) `[P]`+`[C]`**
(paper work only). Model: the classical theory of minimal value set polynomials over `F_q` (Carlitz–Lewis–Mills–Straus; Mills 1964) starts
from `Π_{t∈V}(f − t) = (X^q − X)·L` and uses that `(X^q − X)' = −1` is trivial. On `μ_N` the analogue is `(X^N − 1)' = N X^{N−1} = N/X` on `μ_N`: the derivative of
the domain polynomial is a monomial. (T130) asks exactly for a minimal-value-set statement on the subgroup: a degree-`d` map that is `b`-to-1 on
more than half of `μ_N`.

**Theorem (polynomial case, full fibres) `[P]`.** Let `F` be a field with `char F ∤ N d`, `P ∈ F[X]` of degree `d`, and `t_1, …, t_{n'}` distinct values whose fibres
`P^{−1}(t_l)` consist of `d` distinct points of `μ_N` (so `Z = ⊔ P^{−1}(t_l) ⊂ μ_N`, `|Z| = n'd`). Then **either `n' ≤ (N + d)/(2d)`, or `d | N`** (and then `n' ≤ N/d`).
*Proof.* Put `h(t) = Π(t − t_l)` and `W = Λ_{μ_N∖Z}` (degree `e_0 = N − n'd`), so `c·h(P)·W = X^N − 1` (`c` a constant, absorbed below). Differentiate and multiply by `X`;
use `X^N = h(P)W + 1`:
  `h(P)·(XW' − NW) + h'(P)·(XP'W) = N.`    (★)
Since `gcd(h, h') = 1`, there are `u, v ∈ F[t]` (`deg v ≤ n' − 1`) with `uh + vh' = 1`, hence `u(P)h(P) + v(P)h'(P) = 1` and every solution of (★) is
`(A, B) = (N u(P) + G h'(P), N v(P) − G h(P))`, `G ∈ F[X]`. Here `B = XP'W` has degree exactly `e_0 + d` (`char ∤ d`). If `e_0 + d < n'd`, i.e. `n' > (N + d)/(2d)`, then
`G h(P) = N v(P) − B` has degree `< n'd = deg h(P)`, so `G = 0` and **`X P' W = N v(P)`**: a composition with `P`. Comparing degrees, `e_0 + d = d·deg v`, so `d | e_0 = N − n'd`,
i.e. `d | N`. ∎
*Further structure in the second case.* `XP' | v(P)` with `deg v = N/d − n' + 1`: `v` vanishes at `P(0)` and at every critical value of `P`, so `P` has at most
`N/d − n' + 1` distinct finite critical values (a generic `P` has `d − 1`): `P` is close to a power map (Shabat-type rigidity), and `W = N v(P)/(XP')`, `XW' − NW = N u(P)` are
explicit.

**Consequence for (T130) `[P]` (polynomial case, `s = 0`).** With `N = 2^{20}`, `d = b ≥ 4097`: in the first case `n' ≤ N/(2d) + 1/2 ≤ 128.47`; in the second `d` is a power of 2,
`d ≥ 4097` forces `d ≥ 8192`, and `n' ≤ N/d ≤ 128`. **So `n' ≤ 128 < 130` in every case, in every characteristic not dividing `2d`** — no arithmetic of `r`, no
accidents, no lifting. The threshold of (T130) (`130 ≈ N/(2b)`, "more than half of `μ_N` covered") is exactly the threshold where (★) becomes rigid,
and the smooth domain enters twice: `(X^N)' = N X^{N−1}` (the domain polynomial has a monomial derivative) and `N = 2^{20}` (a degree dividing `N` is a
power of two, so it skips the band `4097 ≤ d ≤ 8191`).

**What remains `[C]`.** (i) **Rational `π = P/Q`.** The same differentiation gives `H·A + H_P·B = N Q` with `H = Π(P − t_lQ)` (degree `n'd`), `H_P = ∂H/∂P`, `B = XW(P'Q − PQ')`
(degree `≤ e_0 + 2d − 1`), `A = Q(XW' − NW) + n'XWQ'`; `gcd(H, H_P) = 1`, so `B` is the unique solution of degree `< n'd` once `e_0 + 2d − 1 < n'd` (again "more than half
covered"), and on the fibre over `t_l`, `B·Q^{n'−2} = N/h'(t_l)`. The polynomial-case conclusion `B ∈ F[P]` must be replaced by a statement in the graded ring
`F[P, Q]`; the degree bookkeeping does not yet force `d | N`. (ii) **Partial fibres (`s > 0`).** With `P − t_l = Λ_{B_l}R_l`, `R = ΠR_l`, the identity becomes
`h(P)·[R(XW' − NW) − WXR'] + h'(P)·[RXP'W] = N R²`; uniqueness still holds when more than half of `μ_N` is covered, but the particular solution is
`N R² v(P) mod h(P)`, not a composition, so the degree argument needs `R`'s contribution controlled (`deg R ≤ n's`). (iii) Then (T130) in full, and with
it — modulo the char-0 bookkeeping of (hhh)(3) — the reduction of (ccc)–(iii) would close characteristic-free. The prize is not proved.

**(sss) The reference framework behind (rrr): the invariant differential of `G_m` `[P]`+`[D]`+`[C]`** (paper work; (rrr) checked exhaustively at
`p = 97`, `N = 16`, `d = 2, 3, 4` (scratch `mvs.py`): `d = 3 ∤ 16` gives at most 2 full fibres (bound 3.17), `d = 2, 4` reach `N/d` with power maps; `d ≥ 5` running).
*(1) Restatement `[P]`.* `θ = X d/dX` is dual to the invariant differential `dX/X` of `G_m`; `μ_N = ker[N]` and `[N]^*(dX/X) = N·dX/X` — this is the content of
"`(X^N − 1)'` is a monomial": `θ(X^N − 1) = N(X^N − 1) + N`. In this language the conclusion `XP'W = N v(P)` of (rrr) reads
  **`W·dP = N·v(P)·dX/X`**, i.e. **`θP · Λ_{μ_N∖Z} = N·v(P)`**:
the Euler derivative of `P`, times the locator of the uncovered torsion points, is a function of `P`. The torsion subgroup enters only through the
invariant differential and its eigenvalue `N` under `[N]`; the field enters only through `char ∤ 2d`. This is the subgroup analogue of the minimal-
value-set method over `F_q` (where Frobenius makes `d(X^q) = 0`), and of the differential methods for torsion points (Raynaud/Coleman-type
arguments, where Frobenius or `[p]` acts on invariant differentials); here `[N]` plays that role.
*(2) The rational case in this frame `[P]`+`[C]`.* With `Λ_Z = c Q^{n'} h(π)`, the logarithmic `θ`-derivative gives
`h(π)·(N − n'θQ/Q − θW/W) + h'(π)·θπ = N/(cQ^{n'}W)`, and with `uh + vh' = 1`: `θπ = N v(π)/(cQ^{n'}W) − G h(π)`, `G ∈ F(X)`. Evaluating on the heavy fibres shows `G` is
regular on `Z`; its remaining poles are simple poles at the uncovered torsion points (where `v(π) ≠ 0`) and poles of order `≤ deg v` at the poles of `π`;
it vanishes at `∞`. The polynomial case is `Q = 1`, where no poles remain except at `∞` and degree forces `G = 0`. **Target lemma:** `G = 0` also in the
rational case when more than half of `μ_N` is covered, i.e. `θπ · cQ^{n'}W = N v(π)` — a descent statement for the differential `θπ·(dX/X)` along `π`. A
natural route: put one heavy value at `∞` (so `Q = Λ_{B_0}` is itself a torsion locator) and use that `div(dX/X) = −[0] − [∞]` is supported off the torsion,
so every pole of `G` must be paid by a pole of `π` or an uncovered torsion point; count with Riemann–Hurwitz for `π`.
*(3) A consistency constraint on any full proof `[D]`.* (rrr) holds for every prime not dividing `2d`, including the hot primes (`97, 193`) where glass
lines exist. So the char-free part cannot be where small primes fail: wherever the remaining cases ((2) and partial fibres) are proved, the
argument must use a hypothesis that fails at small primes (e.g. `p > N`, `p > d²`, or the size of blocks relative to `p`), or the glass must enter
through a different branch of the reduction (singleton blocks, mixed sizes). This locates where the prime must enter in the final proof.
The prize is not proved.

**(ttt) The rational case: the naive descent is false; the real statement is ramification at `0` and `∞` `[P]`+`[X]`+`[C]`** (paper work only).
*(1) `[X]` the target lemma of (sss)(2).* If `π = P/Q` has a finite pole `x_0` and `n' ≥ 4`, then `G ≠ 0`: at a simple pole, `θπ` has a pole of order 2 while
`R̃ v(π) = N h(π)v(π)/(X^N − 1)` has a pole of order `n' + deg v` (`x_0 ∉ μ_N`) or `n' − 1 + deg v` (`x_0` an uncovered torsion point), so `θπ = R̃v(π)` is impossible.
The descent `W·dπ = N v(π) dX/X` holds only for polynomials (all poles at `∞`). The mechanism of (rrr) is that the fibre-constant function `B = XP'W`
has degree `< n'd`, so it equals its interpolant `N v(P)`; for rational `π` the fibre-constant function is `B·Q^{n'−2}` (`B = XW(P'Q − PQ')`), of degree
`e_0 + n'd − 1 ≥ n'd`, and its interpolant `f(P, Q)/Q^{n'−1}` is not a polynomial: no degree forcing.
*(2) What the polynomial case really used `[P]`.* `π` polynomial ⇔ `∞` is totally ramified (`e_∞(π) = d`) ⇔ the locator pencil `⟨P, Q⟩` contains a constant.
In the block-rigidity normal form `V_ω = X^sG + ωG^*` the coset conclusion is exactly `G = 1`, i.e. the pencil `⟨X^M, 1⟩`. So **the rational case of (T130)
is: show the locator pencil contains a constant**, or else that `π` is a dihedral map. The structured maps are `X^M` (`e_0 = e_∞ = M = d`) and `X^M + c/X^M`
(`e_0 = e_∞ = M = d/2`): in both, **all the ramification over `π(0), π(∞)` sits at the two points `0, ∞` — the fixed points of the rotation group, the
ramified points of `[N] : G_m → G_m`** (the "hole at the ramified point" of §96(o), now as ramification of `π`).
*(3) An exact trace identity `[P]`.* The trace of the invariant differential under `π` has poles only at `π(0), π(∞)`, with residues `+1, −1`:
  `π_*(dX/X) = d log((t − π(0))/(t − π(∞)))`  (exact, any field, `π(0) ≠ π(∞)`).
Likewise `π_* d log(1 − X^{−N}) = Σ_l d·dt/(t − t_l) + Σ_{x ∈ μ_N∖Z} dt/(t − π(x)) − N dt/(t − π(0))`. These hold for every `π`; the monomial derivative of `X^N`
must be used beyond them.
*(4) The conjecture that would finish (T130) `[C]`.* **If more than half of `μ_N` lies in full fibres of a rational `π` of degree `d` (with `char ∤ 2Nd`), then
`e_0(π) + e_∞(π) ≥ d`** (ramification concentrated at the fixed points of `[N]`). The hoped-for consequence (not derived: `e_0 + e_∞ ≥ d` alone does not classify `π`)
is that, together with the heavy fibres, `π` is a Möbius transform of `X^d` (`e_0 = e_∞ = d`) or of `X^{d/2} + c/X^{d/2}` (`e_0 = e_∞ = d/2`), so `d | N` or `d/2 | N`,
and in the band `n' ≤ 128`; the precise form of the conjecture should be whatever makes the derivative–Bezout degree argument go through. The polynomial theorem of (rrr) is the
case `e_∞ = d` assumed. The prize is not proved.

**(uuu) Rational maps with full fibres in `μ_N`: exhaustive data `[T]`+`[X]`+`[C]`** (scratch `ratmvs.py`: every `π = Λ_{B_1}/Λ_{B_2}` with disjoint `d`-blocks,
rotation-normalised — up to Möbius this is every rational map with at least two full fibres in `μ_N`; `n'` = number of full fibres in `μ_N`).
`N = 16`. `p = 97, 113, 193` (`d = 2..6`): **every map with `n' > (N + d)/(2d)` has `d | N`** — `d = 3`: max `n' = 3 ≤ 3.17`; `d = 5`: max `2 ≤ 2.1`; `d = 2`: up to `n' = 8 = N/d`; `d = 4`: up to
`n' = 4 = N/d`. `p = 17 = N + 1` (`μ_N = F_p^×`): violations, `d = 3` with `n' = 5`, `d = 5` with `n' = 3` — the field is exhausted by the domain and the minimal-value-
set phenomena of `F_17` itself appear. `[X]` the ramification conjecture of (ttt)(4): at `p = 97`, `d = 4`, 96 maps with `n' = 3 > 2.5` have `e_0 + e_∞ = 2 < d`; even
among `n' = N/d = 4` maps (12 of 15) `e_0 + e_∞ = 4 = d` while 3 have `8 = 2d`. So concentration of ramification at `0, ∞` is not the mechanism; the robust
conclusion is divisibility.
**Rational derivative–Bezout conjecture `[C]`** (supported at `N = 16`, `p ∈ {97, 113, 193}`; larger `p`, `N = 32` running): for `p` large compared with `N` (at
least `p > N + 1`; the precise condition to be found), a rational map of degree `d` with more than `(N + d)/(2d)` full fibres inside `μ_N` has `d | N`.
Together with (rrr) this would give (T130) at `s = 0` for rational maps, characteristic-free except for a mild lower bound on `p` — exactly the
"light" entry of the prime anticipated in (sss)(3). The prize is not proved.
*(uuu) continued `[T]`.* `N = 16`, `p = 257, 337`: same as `97, 113, 193` (`d = 3`: max 3; `d = 5`: max 2; `d | N` beyond the bound). `N = 32` (`d = 2, 3`): `p = 193, 257`: `d = 3` max
`n' = 5 ≤ 5.83`; **`p = 97 = 3N + 1`: violation, `d = 3` with `n' = 6`** (270 maps). Violations so far: `(N, p) = (16, 17)` (index `(p − 1)/N = 1`) and `(32, 97)` (index 3), both
with `d = 3` (and `d = 5` at index 1); none at index `≥ 6`. Reading `[D]`: when the index `(p − 1)/N` is small, `μ_N` is a large piece of the ambient cyclic group
`F_p^×` and maps of degree comparable to the index (the index-3 cube structure `μ_{3N} → μ_N`) produce extra full fibres. **Refined conjecture `[C]`: the rational
statement "`n' > (N + d)/(2d)` ⇒ `d | N`" holds whenever the index `(p − 1)/N` exceeds a small function of `d`** (data: index `≥ 6` suffices for `d ≤ 6` at `N = 16`, `d ≤ 3` at
`N = 32`). At the prize the index is `(r − 1)/2^{20} = 2^{12}·m`, astronomically larger than any `d`: the prime enters only through this index, the way
anticipated in (sss)(3). The prize is not proved.

**(vvv) The rational threshold is not the polynomial one; the exceptions are Rédei functions `[P]`+`[T]`+`[M]`+`[X]`+`[C]`**
(harness `experiments/o026zzzk_redei_threshold.py`, under a second). Two corrections to (uuu), and the shape of the maps that witness them.

*(1) `[X]` the threshold `(N + d)/(2d)` for rational maps.* It is the point where `deg(XP'W) < deg h(P)` in the polynomial proof (rrr). For `π = P/Q` the same differentiation produces `B = XW(P'Q − PQ')` of degree `≤ e_0 + 2d − 1`, and `B` is the unique solution of degree `< n'd` only once `e_0 + 2d − 1 < n'd`, i.e.
  `n' > (N + 2d − 1)/(2d) = N/(2d) + 1 − 1/(2d)`.
Below that line a ratio of two block locators is already a counterexample to the polynomial threshold. `[T]` Over `F_97`, `N = 16`, `z = 8` a primitive 16th root, the locators of `{z^0,…,z^5}` and `{z^6,…,z^{11}}` give a degree-6 map with exactly two full fibres in `μ_16`. Here `2 > (16 + 6)/12 = 1.833` and `6 ∤ 16`, while `2 ≤ (16 + 12 − 1)/12 = 2.25`. The census of (uuu) builds every map with at least two full fibres, so for `d > N/3` the polynomial threshold is crossed by the enumeration itself.

*(2) Cofactor degree `[P]`.* Let `H = Π(P − t_l Q) = γ Λ_Z`, `V = Q^{n'−1} v(P/Q)` the homogenisation of the Bézout cofactor of `h` (`deg v ≤ n' − 1`), and `m = 2n' − 3`. Fibre constancy says `H` divides `B Q^m − γ N V`. Write `B Q^m − γ N V = H K`. If `deg P = deg Q = d` and `deg(P'Q − PQ') = 2d − 2` (the coefficient of `X^{2d−2}` is `p_d q_{d−1} − p_{d−1} q_d`, the first non-cancelling jet at infinity), then
  `deg(B Q^m) = e_0 + 2d − 1 + (2n' − 3)d = N − 1 + n'd − d`,
which exceeds `deg V ≤ (n' − 1)d` by `N − 1`. Hence there is no cancellation against `V`, and
  `deg K = N − d − 1`.
`[T]` On `X + X^{−1}` over `F_97` (`n' = 7`, `deg Q = 1 < 2`) the same division is exact and the cofactor is `X^2 − 3`. On a degree-4 map with three finite full fibres and poles off `μ_16`, `deg Wr = 6`, `deg B = 11 < deg H = 12`, and `deg K = 11 = 16 − 4 − 1`.

*(3) What sits above the uniqueness line when `d ∤ N` `[T]`.* It is a Rédei function: a rational function `F_p`-equivalent to `X^d` acting on the torus `μ_{p+1} ⊂ F_{p^2}`, via `ν(x) = (x − β^p)/(x − β)` for `β ∉ F_p`. Equivalently, for `α` a nonsquare,
  `R_d(x, α) = (Σ_i C(d, 2i) α^i x^{d−2i}) / (Σ_i C(d, 2i+1) α^i x^{d−2i−1})`,
the conjugate `ν^{−1} ∘ x^d ∘ ν`. When `d | (p + 1)` this map is `d`-to-1 on all of `P^1(F_p)`, with `(p + 1)/d` fibres. The two points of `P^1 \ F_p^×` spoil two fibres, and the remaining `(p + 1)/d − 2` fibres lie in `μ_{p−1}`.
- `[T]` `p = 17`, `d = 3`, `3 | 18`. The map `P = X^3 + 9X^2 + 7`, `Q = X^3 + 13X^2 + 12X + 7` has value-set size 6 on `P^1(F_17)`, every fibre of size 3, and `n' = 5` fibres inside `μ_16`. Uniqueness threshold `(16 + 6 − 1)/6 = 3.5`, so `5` lies above it, and `3 ∤ 16`.
- `[T]` Standard `R_7(x, 5)` over `F_97` (`7 | 98`, `7 ∤ 96`): `n' = 12` inside `μ_96`, and `12 > (96 + 14 − 1)/14`. The same function has `n' = 0` inside `μ_16`, `μ_32` and `μ_48`.
The index-3 violation of (uuu) (`N = 32`, `p = 97`, `d = 3`, `n' = 6`) does not cross the uniqueness line: `(32 + 6 − 1)/6 = 37/6`.

*(4) Source conjugates `[M]`.* A source Möbius map moves the Rédei partition. In 5000 random elements of `PGL_2(F_97)` (seed 0), the number of standard degree-7 fibres contained in the image of `μ_32` is 0 or 1, and 1 occurs. One fibre sits below every uniqueness threshold in the band; the sample does not produce two.

*(5) Corrected conjecture `[C]`.* If `n' > (N + 2d − 1)/(2d)` and the index `(p − 1)/N > 1`, then `d | N`. At index 1 the Rédei maps are counterexamples whenever `d | (p + 1)` and `d ∤ (p − 1)`. The polynomial theorem (rrr) is the case `Q` constant, where the cofactor `K` vanishes and degree comparison gives `d | e_0` with no index hypothesis.

*(6) What this would give for (T130) `[D]`.* `N = 2^{20}`. For `4097 ≤ d ≤ 8193` the uniqueness threshold is `< 129` (harness: integer comparison, every such `d`). The only such `d` dividing `N` is `8192`, with `N/d = 128`. So if (5) holds, a map with `n' ≥ 129` full fibres would need `d | N`, hence `n' ≤ 128`, a contradiction, and `n' ≤ 128 < 130` throughout the band. At the prize prime the index is `(r − 1)/2^{20} = 2^{12}·(odd) > 1`, the light entry of the prime anticipated in (sss)(3). Rédei degrees are not excluded by `d | (r + 1)` alone (`v_2(r + 1) = 1`, so a large odd factor of `r + 1` could divide a band degree); the index is what has to kill them. Partial fibres `s > 0` are untouched. The prize is not proved.

**(www) The index-1 count is exact, and two fibres fit in a proper 2-power subgroup `[P]`+`[T]`**
(harness `experiments/o026zzzl_redei_index.py`, about four minutes). The sample in (vvv)(4) did not produce two fibres. The exhaustive count does, and the index-1 maximum is a closed count.

*(1) Index 1 `[P]`.* Let `d | (p + 1)` with `d ≥ 2`, and assume `char` does not divide `d`. A Rédei function of degree `d` is `d`-to-1 on `P^1(F_p)`, with `(p + 1)/d` fibres of size `d`. The numerator has degree `d` and the denominator degree `d − 1`, so the value at infinity is infinity and one fibre is the set of poles. For `σ ∈ PGL_2(F_p)`, the image `σ(μ_{p − 1})` is `P^1` with the two points `σ(0)` and `σ(∞)` removed. The stabilizer of the ordered pair `(0, ∞)` is the diagonal torus, of order `p − 1`, and `|PGL_2(F_p)|/(p − 1) = p(p + 1)` is the number of ordered pairs of distinct points, so the omitted pair runs through every pair. A fibre lies in the image exactly when it contains neither omitted point. The two points lie in one fibre or in two, and every fibre has at least two points, so the maximum of `n'` is `(p + 1)/d − 1`, achieved by omitting two points of a single fibre. Omitting `0` and `∞` themselves loses two fibres whenever those points lie in different fibres, which is the count `(p + 1)/d − 2` of the standard model in (vvv)(3); the maximum over the group is one larger. The integer `(p + 1)/d − 1` lies strictly above the uniqueness line `(p + 2d − 2)/(2d)` if and only if `d < (p + 4)/4`. At `p = 113` and `d = 38`, one has `38 > (113 + 4)/4`, the maximum is `2`, and `2 ≤ 187/76`.

*(2) Exhaustive source conjugates `[T]`.* The harness enumerates every class in `PGL_2(F_p)` and counts fibres of the standard Rédei function, pole fibre included, inside the image of `μ_N`. The index-1 rows reproduce `(p + 1)/d − 1` and the crossing criterion of (1), on `p = 17` (`d = 3, 6, 9`), `p = 41` (`d = 3, 6, 7`), `p = 97` (`d = 7, 14`) and `p = 113` (`d = 3, 6, 19, 38`). Every row with index greater than 1 satisfies `2 d n' ≤ N + 2d − 1`. On a power of `2` the value `1` occurs at `(p, N, d) = (17, 8, 3)`, `(41, 8, 3)`, `(97, 32, 7)` and `(113, 8, 3)`, and the value `0` occurs at every even degree in the census and at `(41, 8, 7)`, `(97, 8, 7)`, `(97, 16, 7)`. It is not always `1`: over `F_113`, the normalized matrix `(0, 1, 1, 13)` carries two fibres of `R_3` inside one image of `μ_16`. The index is `(113 − 1)/16 = 7`, and `2 ≤ (16 + 6 − 1)/6 = 21/6`. An odd factor of `N` does the same: `n' = 3` at `(41, 20, 3)`, with `3 ≤ 25/6`, and `n' = 2` at `(97, 48, 7)`, with `2 ≤ 61/14`.

*(3) Reading `[T]`.* The extrapolation of the sample in (vvv)(4), a proper 2-power subgroup meeting a Rédei partition in at most one fibre, is false. The witness is the matrix of (2). What survives on every computed row is the Rédei case of the conjecture in (vvv)(5): index greater than 1 keeps `n'` on or below the uniqueness line. The index-1 theorem shows the hypothesis is necessary, since the same maps cross the line whenever `d < (p + 4)/4`.

*(4) What this gives for (T130) `[D]`.* At the prize, `N = 2^{20}` and the index `(r − 1)/N` is greater than 1, so the index-1 family is excluded and the false bound `n' ≤ 1` is not a substitute. The statement the census supports is that a Rédei function of index greater than 1 stays on or below the uniqueness line. On the band `4097 ≤ d ≤ 8193` that line is already `< 129`, so the supported bound would be `n' ≤ 128` for Rédei maps alone. A map that is not Rédei is untouched by the count, and so are partial fibres. The prize is not proved.

**(xxx) The reflection cofactor is `M(X^{2M} − 3)`, independent of `N` `[P]`+`[T]`**
(harness `experiments/o026zzzm_reflection_cofactor.py`, under a second). The residual divisor on the two graphs already classified is now an explicit polynomial. On a power map it is zero, by (rrr). On `X^M + X^{−M}` it is computed here.

*(1) Statement `[P]`.* Let `M ≥ 1` and let `N ≥ 6M` be a multiple of `2M`. Let `F` be a field whose characteristic does not divide `2N`, with `μ_N ⊂ F`. Set `P = X^{2M} + 1`, `Q = X^M` and `π = P/Q = X^M + X^{−M}`. Write `r = N/(2M)` and `n' = r − 1`. The full fibres of `π` in `μ_N` are the free orbits of the group generated by `x ↦ ωx` (`ω^M = 1`) and `x ↦ x^{−1}`: if `Y = x^M`, then `π(x) = π(x')` if and only if `x'^M = Y` or `x'^M = Y^{−1}`. An orbit has size `2M` precisely off `μ_{2M}`, so there are `n'` full fibres and the uncovered locator is `W = X^{2M} − 1`. The fibre polynomial is `H = (X^N − 1)/W`, the Wronskian is `Wr = M X^{M−1} W`, and `B = X W Wr = M X^M W^2`. The Bézout cofactor of `B Q^{2n'−3} − N V` by `H` is
  `K = M(X^{2M} − 3)`.
It does not depend on `N`.

*(2) The division `[P]`.* Let `U = X^{2M}`, so `X^N = U^r` and `X^{N−4M} = U^{r−2}`. Then `B Q^m = M U^{r−2} (U − 1)^2` with `m = 2n' − 3 = N/M − 5`, and
  `B Q^m − M(U − 3) H = M/(U − 1) · [U^{r−2}(U − 1)^3 − (U − 3)(U^r − 1)]`.
The bracket equals `3U^{r−1} − U^{r−2} + U − 3`. The terms of degree `r + 1` and `r` cancel, and the surviving `3` is the binomial coefficient in `(U − 1)^3`. The bracket factors as `(U − 1) J` with
  `J = 3U^{r−2} + 2(U^{r−3} + ⋯ + U) + 3`,
so `B Q^m − H · M(X^{2M} − 3) = M J(X^{2M})`. This is an identity in `ℤ[X]`.

*(3) `M J = N V` `[P]`.* Let `Y + Y^{−1}` be the coordinate on the quotient by inversion, and let `Ψ_r(Z) = (Y^r − Y^{−r})/(Y − Y^{−1})`, a monic polynomial of degree `r − 1`. Its roots are the fibre values `t = x^M + x^{−M}`, so the value polynomial `h` is `Ψ_r`. At a root one has `Y^r = (−1)^j` and `t^2 − 4 = (Y^2 − 1)^2/Y^2`, and differentiating the quotient gives `h'(t) = 2r Y^{r+2}/(Y^2 − 1)^2`. On the same points `Y^{2r} = 1` collapses `J` to `(Y^2 − 1)^2/Y^4`. Since `M/N = 1/(2r)` and `Q^{n'−1} = Y^{r−2}`,
  `(M/N) J(x) = Y^{r−2}/h'(t) = Q(x)^{n'−1}/h'(t)`.
The degree of `J` is `N − 4M`, strictly less than `deg H = N − 2M`, so this is the unique polynomial of degree less than `deg H` taking those fibre values. It is the Bézout homogenization `V`. Therefore `N V = M J` and the cofactor is `M(X^{2M} − 3)`.

*(4) Where this sits `[D]`.* The same calculation on a power map `X^d` with `d | N` and `n' > 1` gives cofactor `0`, which is (rrr) read on the residual: every pole is at infinity and the free polynomial in the differentiated norm identity is zero. A target Möbius change preserves the fibres and, once `deg P = deg Q`, replaces this cofactor by a polynomial of degree `N − d − 1`. Vanishing of `K` sees the polynomial normal form. The value of `K` is not an invariant of the partition, and a map that is neither a power nor a reflection is not touched by the formula. The nonsplit circle is not this calculation.

*(5) On the band `[D]`.* A reflection of degree `d = 2M` has full fibres of size `d` in `μ_N` only when `d | N`. In `4097 ≤ d ≤ 8193` the only such degree is `8192`, with `n' = 2^{20}/8192 − 1 = 127`. The cofactor there is `4096(X^{8192} − 3)`. This removes nothing that `d | N` had not already removed. The prize is not proved.

**(yyy) Full fibres in characteristic 0 are orbits, or at most 43 `[P]`+`[T]`**
(harness `experiments/o026zzzn_char0_full_fibres.py`, under a second). The descent bookkeeping of (hhh)(3), for a fibre that lies entirely in `μ_N`. The rotation subgroup acts freely, so every orbit has one size, and the pairs that survive after those orbits are removed are an isolated-point count.

*(1) The symmetry group `[P]`.* Let `π` be a rational function of degree `d` over `ℂ`, and let `n'` be the number of fibres that consist of `d` distinct points of `μ_N`, with `N = 2^α`. Let `H` be the group of `ζ ∈ μ_N` such that `π(ζX) = π(X)`, and let `R` be the set of `c ∈ μ_N` such that `π(c/X) = π(X)`. Then `H` is a subgroup of `μ_N`, so `|H| = M = 2^s`. Multiplication by `H` is free on `μ_N`: `ζx = x` forces `ζ = 1`, and every orbit has size `M`. If `R` is nonempty it is a coset of `H`, because the composite of two such reflections is a rotation. The group `G` generated by `H` and one element of `R` then has order `2M`; if `R` is empty, `G = H`. In either case `G` is a group of automorphisms of `P^1` preserving `π` and preserving `μ_N`, and `|G|` is a power of two.

*(2) The degree is a multiple of `|G|` `[P]`.* Artin's lemma gives `[ℂ(X) : ℂ(X)^G] = |G|`. Since `π` is fixed by `G`, the field `ℂ(π)` sits inside the fixed field, so `d = |G| · d_1` with `d_1 ≥ 1` the degree of `π` on the quotient. By (ddd)(6) the fixed field is `ℂ(X^M)` or `ℂ(X^M + c X^{−M})`. When `d_1 = 1`, `π` is a Möbius transform of that generator, and its full fibres are the free orbits of `G`.

*(3) One orbit, or at most 43 `[P]`.* The curve `C_π = {π(x) = π(y)} ∖ Δ` has an equation of bidegree at most `(d − 1, d − 1)`, so its Newton polygon lies in a square of area `(d − 1)^2`. By (ddd)(6) its torsion-coset factors are the graphs of `G`. Divide them out. A vertex coefficient of a product is a product of vertex coefficients, so the Newton polygon of a product is the Minkowski sum of the polygons, and Brunn–Minkowski keeps the area of the quotient at most `(d − 1)^2`. The quotient has no factor `x^i y^j − ω`. Beukers–Smyth, as recorded in (hhh)(2), gives it at most `22(d − 1)^2` cyclotomic points. The figure `44(d − 1)^2` in (ddd)(6) is the same theorem applied to the triangle of total degree `2(d − 1)`, whose area is `2(d − 1)^2`.

A pair of distinct points of one full fibre lies on a graph of `G` exactly when the two points lie in the same `G`-orbit. Every other such pair is a cyclotomic point of the quotient. Each orbit has size at most `|G|`, and a full fibre is a union of orbits of total size `d`, so the sum of the squares of the orbit sizes is at most `|G| · d`. The number of ordered pairs that meet two orbits is therefore at least `d(d − |G|)`.

When `d_1 = 1`, one has `d = |G|` and this count is zero. Each full fibre is one orbit of size `d`, and `μ_N` contains at most `N/d` orbits of that size, so `n' ≤ N/d`. The same bound is the packing of disjoint `d`-sets. The fibres of `X^d`, for `d | N`, and the free orbits of `X^M + X^{−M}` meet it: the second family has `N/(2M) − 1` full fibres.

When `d_1 ≥ 2`, one has `d = d_1 |G|` and at least `d_1(d_1 − 1)|G|^2` ordered cross pairs in every full fibre. Hence
  `n' · d_1(d_1 − 1)|G|^2 ≤ 22(d − 1)^2`.
For integers `k ≥ 2` and `m ≥ 1`,
  `2k(k − 1)m^2 − (km − 1)^2 = km((k − 2)m + 2) − 1`,
which equals `4m − 1 ≥ 3` at `k = 2` and is at least `8` for `k ≥ 3`. The ratio is therefore strictly less than `44`, and `n' ≤ 43`. The same comparison with `44(d − 1)^2` in place of `22(d − 1)^2` gives `n' ≤ 87`. A fibre whose orbits are shorter than `|G|` has more cross pairs, and the upper bound on `n'` only gets smaller. The minimum is the partition into orbits of size exactly `|G|`.

*(4) The octave `[P]`.* Let `2^{β − 1} < d ≤ 2^β` and `ν = α − β`. If `d_1 = 1`, then `d = |G|` is a power of two, so `d = 2^β` and `n' ≤ N/d = 2^ν`. If `d_1 ≥ 2`, then `n' ≤ min(43, ⌊N/d⌋)`. For `ν ≥ 6` one has `43 ≤ 2^ν`, so `n' ≤ 2^ν` at every degree in the octave. The endpoint `d = 2^{β − 1}` is a power of two with `N/d = 2^{ν + 1}`, and it stays outside the octave.

*(5) The prize band `[P]`+`[T]`.* Here `α = 20`, `β = 13`, `ν = 7`, and the band is `4097 ≤ d ≤ 8193`. The only power of two in the band is `8192`, with `N/d = 128`. The degree `8193` is odd, so `|G| = 1` and `n' ≤ 43`. Every other degree is either that power of two, with `n' ≤ 128`, or not a power of two, with `n' ≤ 43`. Thus `n' ≤ 128`. The looser integer `87` is still at most `128`.

One family of `n'` disjoint blocks of size `b` contributes at most `max_{j ≤ (D − a)/b} C(n', j)` challenges, with `D = 2^{19}` and `a = 8193`. For `n' = 128` the maximum of this quantity on the band is `C(128, 64)`, attained for every `b` with `(D − a)/b ≥ 64`, and `C(128, 64) · 2^{128}` is at most the BLS12-381 scalar prime `r`. The same comparison holds for `130` fibres and fails for `C(131, 65)`. The count proved here is `128`.

*(6) The equal-product branch for `r ≥ 44` `[P]`.* In the first branch of NS1002 §22 the fibre function `σ` has degree `M` and the blocks are its full fibres. If there are at least `44` of them, then `d_1 = 1`, so `σ` is a Möbius transform of `X^M` or of `X^{M/2} + c X^{−M/2}`. The fibres of a Möbius transform of `X^M` are the cosets of `μ_M`. The product of the roots of `X^M − t` is `(−1)^{M + 1} t`, so those cosets have distinct products, and the branch hypothesis excludes them. The remaining map is the reflection, whose blocks are dihedral orbits, and §22(d) gives `deg Ẽ = 0`. Conjecture (FB3) asks for the same conclusion at `r ≥ 3`. The range this count leaves open is `3 ≤ r ≤ 43`.

*(7) What remains `[D]`.* The argument uses Beukers–Smyth, so it is a characteristic-0 statement. A block that occupies `b < d` points of a fibre is not a union of orbits of `G`, and the subtraction above does not start; the partial-fibre bookkeeping of (hhh)(3) stays open. Over `F_r` the same curve meets `μ_N` in a subgroup fixed pointwise by Frobenius, and the cyclotomic bound does not apply. The prize is not proved.

**(zzz) The stabilizer of `μ_N` is the dihedral group `[P]`+`[T]`**
(harness `experiments/o026zzzo_dihedral_stabilizer.py`, under a second). The split symmetries that (yyy) quotients by, written so that the same sentences hold over any field whose characteristic exceeds `N`. The nonsplit image, which characteristic 0 does not see, is the zero set of one Hermitian binomial.

*(1) Only monomials and inversions preserve `μ_N` `[P]`.* Let `N ≥ 3`, and let `F` be a field of characteristic `0` or of characteristic greater than `N`, containing a cyclic subgroup `μ_N` of order `N`. Let `φ(x) = (ax + b)/(cx + d)` lie in `PGL_2(F)` and satisfy `φ(μ_N) = μ_N`. A pole on `μ_N` would send a torsion point to infinity, so `cζ + d ≠ 0` for every `ζ ∈ μ_N`, and `(aζ + b)^N = (cζ + d)^N`. The polynomial `(aX + b)^N − (cX + d)^N` therefore vanishes on the `N` roots of `X^N − 1`.

If `a^N = c^N`, the degree drops below `N`. A polynomial of degree less than `N` with `N` roots is identically zero, so `(aX + b)/(cX + d)` is an `N`th root of `1` in the function field, hence a constant in `F`. That contradicts `ad − bc ≠ 0`.

If `a^N ≠ c^N`, the degree is `N` and `(aX + b)^N − (cX + d)^N = μ(X^N − 1)` with `μ = a^N − c^N`. For `0 < k < N` the coefficient of `X^k` is `C(N, k)(a^k b^{N − k} − c^k d^{N − k})`. Here `C(N, k) = N!/(k!(N − k)!)` and every factor of `N!` is invertible, so `a^k b^{N − k} = c^k d^{N − k}`.

If `b = 0`, the relations give `c = 0`. Then `d ≠ 0`, since `b = d = 0` makes the constant term read `0 = −μ`. Hence `(a/d)^N = 1` and `φ(x) = ζx`. If `d = 0`, the same constant-term check gives `b ≠ 0` and the relations give `a = 0`, so `(b/c)^N = 1` and `φ(x) = ζ/x`. If `b` and `d` are both nonzero, then `c ≠ 0` and `(a/c)^k = (d/b)^{N − k}` for every `0 < k < N`. The cases `k = 1` and `k = 2` give `(d/b)^N = 1` and `a/c = b/d`, hence `ad = bc`. So every preserving map is `x ↦ ζx` or `x ↦ ζ/x` with `ζ^N = 1`. These `2N` maps are distinct for `N ≥ 3`.

In particular, `μ_N` admits no automorphism of order `d > 2` in `PGL_2` unless `d` divides `N`, and every such automorphism is a monomial `x ↦ ζx`.

*(2) The same count, read on small fields `[T]`.* For every pair `(p, N)` among `(13, 3)`, `(13, 4)`, `(13, 6)`, `(13, 12)`, `(17, 4)`, `(17, 8)`, `(17, 16)`, `(19, 3)`, `(19, 6)`, `(19, 9)`, `(19, 18)`, the normalized elements of `PGL_2(F_p)` that preserve `μ_N` number exactly `2N`, and each of them is a monomial or an inversion. On the same fields, every matrix whose middle coefficients satisfy `a^k b^{N − k} = c^k d^{N − k}` for all `0 < k < N` is singular, or a monomial, or an inversion.

*(3) The nonsplit image is Hermitian `[P]`.* Let `q` be odd, let `β^2 = α` be a nonsquare in `F_q`, and let `ν(x) = (x + β)/(x − β)`, so `ν^{−1}(z) = β(z + 1)/(z − 1)`. For `σ(x) = (Ax + B)/(Cx + E)` in `PGL_2(F_q)`, the inverse is `σ^{−1}(y) = (Ey − B)/(−Cy + A)`. Substituting `y = ν^{−1}(z)` and clearing `z − 1` gives linear forms
  `P(z) = (Eβ − B)z + (Eβ + B)`, `Q(z) = (A − Cβ)z + (−A − Cβ)`
over `F_{q^2}`. The roots of `f = P^N − Q^N` are the points of `ν(σ(μ_N))`, off the pole of `ν^{−1}`. Conjugation `β ↦ −β` fixes `F_q` and sends `z \overline{P}(1/z)` to `−P(z)`, and the same for `Q`. Therefore `z^N \overline{f}(1/z) = (−1)^N f(z)`. When `N` is even, the coefficient of `z^{N − k}` is the conjugate of the coefficient of `z^k`.

*(4) The identity on the census witnesses `[T]`.* The coefficient relation holds, with degree exactly `N`, for the identity and for `(0, 1, 1, 13)` over `F_113` at `N = 16`, for `(0, 1, 1, 6)` over `F_41` at `N = 20`, and for the identity and `(0, 1, 1, 3)` over `F_17` at `N = 4`. At odd order the sign is the one in (3): over `F_13` at `N = 3` the reverse coefficients are the negatives of the conjugates, and at `N = 6` they are the conjugates.

*(5) A factor of two below the uniqueness line is false `[T]`.* Exhaustive search over `PGL_2(F_17)` gives one full fibre of `R_3` inside some image of `μ_4`. The index is `(17 − 1)/4 = 4`. Here `2 · 3 · 1 = 6 > 4`, so `n' ≤ N/(2d)` fails, while `6 ≤ 4 + 2 · 3 − 1`, so the row still satisfies the uniqueness inequality `2 d n' ≤ N + 2d − 1` of §266. The threshold `(N + 2d − 1)/(2d)` equals `3/2`, and `n' = 1` is the greatest integer that does not exceed it. On the same prime the index-`1` maximum on `μ_16` is `(17 + 1)/3 − 1 = 5`, and `2 · 3 · 5 = 30` exceeds both `16` and `16 + 2 · 3 − 1`.

*(6) Where this sits `[D]`.* The split symmetries of `μ_N` are the dihedral group of order `2N`, in every characteristic larger than `N`. A nonsplit image is the zero set of one Hermitian binomial of degree `N`, and a Rédei fibre is a coset of `μ_d` on that zero set. Section (yyy) already forces a split quotient above the uniqueness line in characteristic `0`, because the threshold there exceeds `43` on the prize band. Over `F_r` the same forcing is open. Row (5) says that the forcing, if it holds, cannot be replaced by `2 d n' ≤ N` at every index greater than `1`. A block of size `b < d` is still outside this count. The prize is not proved.

**(aaaa) One locator matrix, read in the smooth domain and at the prime `[P]`+`[T]`**
(harness `experiments/o026zzzp_fitting_valuation.py`, about a second). The minors that §264 used to name the accidental primes are the same integers that vanish on a dihedral pencil. The order of vanishing is what separates the two.

*(1) The Wronskian is the splitting polynomial `[P]`.* Let `(x + β)^d = P + β Q` with `β^2 = α`, in characteristic not dividing `2d`. Then `P'Q − PQ' = d (x^2 − α)^{d − 1}`. The critical points are `±β`. With `u = (x − β)/(x + β)` one has `u^d = (P/Q − β)/(P/Q + β)`, so `P/Q = β (1 + u^d)/(1 − u^d)`. The map is conjugate to `X^d` over exactly the fields that contain the critical points. When they lie outside the ground field the Wronskian has degree `2d − 2` and no root on the projective line, which is the cofactor hypothesis of (vvv). The identity holds in `Z[α][x]` for every degree from `1` through `12`.

*(2) Inversion swaps the two embeddings `[P]`.* The automorphism `ζ ↦ ζ^{−1}` sends the locator of a set of exponents to the locator of the inverted set. Checked on the four standard degree-`3` fibres in `μ_16`. If those sets reduce at `ζ ↦ ω` to the fibres of a rational map `π`, the inverted sets reduce to the fibres of `x ↦ π(1/x)`. Every `3 × 3` minor `α` therefore lies in `𝔭_ω` and in `𝔭_{ω^{−1}}`. For `N > 2` and `p` not dividing `N` the two prime ideals are distinct and unramified, so `p^2` divides the norm of every minor. A dependence among the rows over `Z/p^2Z` that is nonzero modulo `p` would kill every minor modulo `p^2`. Valuation exactly `1` forbids that dependence: the pencil exists over the residue field and not over the length-`2` Witt vectors.

*(3) Integral pencils are the zero ideal `[P]`+`[T]`.* A coset of the subgroup of order `d` has locator `X^d − ζ^{da}`, in the span of `X^d` and `1`. A free fibre of `X^M + X^{−M}` has locator `X^{2M} − t X^M + 1`, in the span of `X^{2M} + 1` and `X^M`. Every `3 × 3` minor is the zero element of `Z[ζ_N]`. Both hold for the order-`4` cosets in `μ_16` and for the three fibres of `X^2 + X^{−2}` through `ζ`, `ζ^2` and `ζ^3`.

*(4) Modular pencils have valuation `1` at one conjugate pair `[T]`.* Standard `R_3` over `F_17` has four fibres in `μ_16`. The sixteen minors are nonzero, the gcd of the absolute norms is `2^{10} · 17^2`, and each minor has valuation `1` at `ζ ↦ z` and at `ζ ↦ z^{−1}` and valuation `0` at the other six embeddings, modulo `17^3`. The rank over `F_17` is `2`. Since `(16 + 6 − 1)/6 = 21/6`, the row `n' = 4` lies above the uniqueness line. The normalized matrix `(0, 1, 1, 7)` realises the maximum `n' = 5`, also above the line. All five exponent sums equal `11` modulo `16`, so twenty minors vanish by a column dependence, and the other twenty have gcd `2^6 · 17^2` with valuation exactly `1` at the same pair. Over `F_41` the matrix `(0, 1, 1, 6)` realises the maximum `n' = 3` on images of `μ_20`, index `2`, and `3 ≤ 25/6`. The four norms have gcd `41^2`. At each conjugate embedding the valuations are `1, 1, 1, 2`, so the ideal has valuation `1`, and the other embeddings divide nothing.

*(5) A split conjugate does the same thing `[T]`.* The degree-`4` map with `α = 1` is conjugate over `F_17` to `X^4`, by (1). Three of its fibres lie in `μ_16`. The nonzero minors have gcd of norms `2^{14} · 17^2` and valuation exactly `1` at the conjugate pair only. The cosets of `X^4` itself are the integral pencil of (3). Transport by a matrix over the prime field is enough to turn an identical vanishing into a simple zero. The nonsplit rows of (4) are the same kind of zero, reached because the critical points lie in `F_{p^2}` rather than in `F_p`.

*(6) What the order does not decide `[D]`.* The four-fibre and five-fibre rows lie above the uniqueness line, and the triple over `F_41` lies under it. All three are simple zeros at a conjugate pair, and none of them lifts to length `2`. The order sees that a modular pencil is not an integral one. It does not see which side of the line the pencil is on, and a block of size `b < d` is not a row of this matrix. The prize is not proved.

**(bbbb) The circle binomial is an equality `[P]`+`[T]`**
(harness `experiments/o026zzzq_circle_binomial.py`, under a second). The obvious bridge from the split torus to the nonsplit circle is a polynomial identity. Its factor of two is the pair of points the index-1 count already removes, and the same identity does not halve a thinner subgroup.

*(1) The identity `[P]`.* Let `p` be an odd prime. In `F_p[Y]`,
`(Y + 1)^{p − 1} + (Y − 1)^{p − 1} = 2 (Y^{p + 1} − 1)/(Y^2 − 1)`.
Clear the denominator and apply `(Y ± 1)^p = Y^p ± 1`. The two cross terms `−Y^p` and `+Y^p` cancel, and the constant terms contribute `−2`, so both sides agree. The roots on the right are `μ_{p + 1}` without `{1, −1}`. The coordinate `ι(u) = β(u + 1)/(u − 1)` sends those two points to `∞` and `0`. This is why a standard index-1 pullback of `F_p^×` is the circle with two points deleted, which is the set whose coset packing §267 counts by omitting one fibre or two.

*(2) The scalar has power `−1` `[P]`.* Let `α` be a nonsquare and `N` an even divisor of `p − 1`, with index `idx = (p − 1)/N`. Frobenius sends `β` to `−β`, so `γ = β^N = α^{N/2}` is fixed and lies in `F_p`. Then `γ^{idx} = β^{p − 1} = −1`. The order of `γ` divides `2 · idx` and does not divide `idx`. It equals `2 · idx` for `(41, 20)`, `(97, 32)` and `(113, 16)`, with orders `4`, `6` and `14`. At `(41, 8)` the index is `5` and `γ = −1`, so the order is `2`, properly dividing `10`.

*(3) Every term has the same degree `[P]`.* Write `U = (Y + 1)^N` and `Φ = γ U − (Y − 1)^N`, and suppose `T` divides `Φ`. Substitute `p − 1 = N · idx` into (1). The degree-zero term in `T` of `U^{idx} + (γ U − T K)^{idx}` is `U^{idx}(1 + γ^{idx}) = 0`. Each later summand, `C(idx, j) γ^{idx − j} (−T K)^j` times the remaining power of `U`, has degree `(p − 1) − deg T`. The leading coefficients sum to `1 − γ^{idx} = 2`, which is the leading coefficient of `2 (Y^{p + 1} − 1)/((Y^2 − 1) T)`. The same cancellation is visible one derivative lower: `(Y + 1) Φ' + 2 N (Y − 1)^{N − 1} = N Φ`, an identity of polynomials, so imposing it on the roots of a coset divisor does not cut the degree. The expansion is an equality for every `T`. It does not force `deg T` under `(N + 2d − 1)/2`, and it never asks whether `T` is a polynomial in `Y^d`.

*(4) Even degree meets the index-1 maximum `[P]`+`[T]`.* Assume the characteristic does not divide `d`. The standard Rédei numerator has degree `d` and the denominator degree `d − 1`, with leading denominator coefficient `d`, so infinity is a pole. The constant term of the denominator vanishes if and only if `d` is even, and then `0` is a pole of the same fibre. Exactly one fibre meets `{0, ∞}`, and the number of fibres inside `μ_{p − 1}` is `(p + 1)/d − 1`, the maximum of §267. If `d` is odd the numerator vanishes at `0` and the denominator does not, so the value at `0` is `0`, a second lost fibre, and the standard count is `(p + 1)/d − 2`. The counts are `2` at `(17, 6)`, `4` at `(17, 3)`, `0` at `(17, 9)`, `6` at `(41, 6)`, `4` at `(41, 7)`, `6` at `(97, 14)`, `12` at `(97, 7)`, `2` at `(113, 38)` and `36` at `(113, 3)`.

*(5) What the factor two is `[D]`.* It is the pair `{1, −1}`, already spent by the index-1 theorem. At a larger index the same bookkeeping has a term of degree `(p − 1) − deg T` for every divisor, so it cannot be the missing half of Bézout's `N/d`. The expansion is special to the standard pullback `γ(Y + 1)^N − (Y − 1)^N`; a source Möbius image replaces it by another Hermitian binomial, which §267 controls only at index 1. A block of size `b < d` is still outside this count. The prize is not proved.


**(cccc) Frequency equals mass on two shells `[P]`+`[T]`**
(harness `experiments/o026zzzr_mass_shell.py`, under a second). With `ℏ = c = 1`, the Planck relation and the Einstein relation identify frequency with mass. On `G_m` the frequency operator is `θ = X d/dX`. The shell `E² = p² + m²` becomes either the Klein–Gordon equation `θ² φ = m² φ` or the statement that pullback of the invariant differential of a quadratic shell multiplies it by the degree.

*(1) The Euler shell `[P]`.* Let `φ` have degree `d` and let `m ≠ 0`. If the characteristic is `0` or greater than `d + |m|`, the rational solutions of `θ² φ = m² φ` are exactly `φ = A X^m + B X^{−m}`. A pole of order `q ≤ d` away from `0` and infinity would be sent by `θ²` to a pole of order `q + 2`. Thus `φ` is Laurent. Each exponent `k` satisfies `k² ≡ m²` in the field, and the degree bound leaves only `k = ±m`. The first-order equation `θ φ = m φ` kills the second term, because that term picks up a minus sign and `2m` stays invertible. Powers are eigenfunctions of `θ`. Reflections are eigenfunctions only of `θ²`.

*(2) Fibres on that shell `[P]`.* The degree is `|m|` or `2|m|`. A full fibre of a pure power inside `μ_N` requires the degree to divide `N`, and then `n' ≤ N/d`. A reflection of degree `d` is §268: `n' = N/d − 1` once `d | N` and `N ≥ 3d`. The only divisor of `2^{20}` in `4097 ≤ d ≤ 8193` is `8192`, so `n' ≤ 128` for a power and `n' = 127` for the reflection. The difference `256 d − 2^{20} + 1` is at least `257` on this band, so `129` full fibres lie strictly above the uniqueness line. Degree `2` meets both shells: `(X² + α)/(2X)` has Euler eigenvalue `1` and rapidity multiplier `2`.

*(3) The rapidity shell `[P]`.* For `Γ` squarefree of degree `2` and `Λ` a quadratic form of nonzero discriminant, in characteristic `0` or characteristic greater than the degree,
`dφ / Λ(φ, 1) = d · dX / Γ`
if and only if `φ` is fractional-linear in `((X − r_1)/(X − r_2))^d`. The power equation `d(X^d)/X^d = d dX/X` transports along any Möbius change that moves the poles of `dX/X`, because the logarithmic derivative of `(X − r_1)/(X − r_2)` is `(r_1 − r_2) dX/Γ`. In the other direction the substituted ratio `ψ = (φ − s_1)/(φ − s_2)` has logarithmic derivative supported on the two roots of `Γ`, with opposite residues `κ, −κ`. The residues are the vanishing orders. A Möbius transformation multiplies degrees, so `ψ` has degree `d`, the orders are `±d`, and `ψ` is a constant times that ratio to the power `±d`. The centered case is Rédei: `P² − α Q² = (X² − α)^d`, and with the Wronskian of §271 this is `(X² − α) φ' = d (φ² − α)`.

*(4) The two sides of the line, and the characteristic `[T]`.* For every degree from `1` through `16` the centered norm and the Wronskian are the zero element of `Z[α][X]`. The degree-`3` map over `F_17` with five fibres in `μ_16` has shell `X² + 3X + 9`, Wronskian `4 Γ²`, and norm `3P² + 11PQ + 4Q² = Γ³`. The scalar `7 = 4 · 3^{−1}` makes the multiplier `3`. This row lies above the uniqueness line, and it lies on the rapidity shell. The ratio of two disjoint `6`-block locators over `F_97` has a separable Wronskian of degree `10`, is not a `θ²`-eigenfunction, and has exactly two full fibres in `μ_16`, below the uniqueness line. Over `F_5` the monomial `X^{−4}` and the sum `X + X^{−4}` both satisfy `θ² φ = φ`. The sum has exponents `1` and `−4`, degree `5`, and is neither a power nor a reflection. The degree hypothesis is the line where that sum appears.

*(5) What the identification does not cut `[D]`.* The Euler shell stops at `128` full fibres on the band. The rapidity shell is the list of separable maps with two critical points, and the index is invisible to it, so index `1` still crosses the uniqueness line. Three or more critical points lie on neither shell. A block of size `b < d` does not have mass equal to the degree. The prize is not proved.

**(dddd) The observable mass is the gcd with the flux-shifted circumference `[P]`+`[T]`**
(harness `experiments/o026zzzs_observable_mass.py`, under a second). Bohr–Sommerfeld counts how much of a degree-`d` wave closes on a circle of order `m`: the count is `gcd(d, m)`, and `d − gcd(d, m)` lies off the circle. The Aharonov–Bohm holonomy of the quadratic extension is `β^{p − 1} = −1`, so the rational circle has order `p − 1` or `p + 1` according as the critical points lie in the field. That gcd is the observable mass. The degree stays the inertial mass of (cccc).

*(1) The nonsplit circle `[P]`.* Let `ψ(1) = ∞` and `ψ(u) = β (u + 1)/(u − 1)`. This is a bijection from `μ_{p + 1}` onto `P^1(F_p)`, and the standard Rédei function satisfies `R_d(ψ(u)) = ψ(u^d)`. Every rational fibre therefore has size `gcd(d, p + 1)`. Sections 271 and 273 put a rapidity-shell map with non-rational critical points in the `PGL_2(F_p)`-orbit of this model, and the orbit does not change fibre sizes.

*(2) The split circle `[P]`.* Rational critical points reduce the map to `X^d` over `F_p`. The values `0` and `∞` have one preimage each, and every other value in the image has `gcd(d, p − 1)` preimages. A block of `μ_N` has size at most this gcd. On the standard power the intersection of one fibre with `μ_N` has size `0` or `gcd(d, N)`.

*(3) Composition `[P]`.* `R_m ∘ R_n = R_{mn}`. If `m_χ` is the circumference, `gcd(mn, m_χ) = gcd(m, m_χ) · gcd(n, m_χ / gcd(m, m_χ))`.

*(4) The index does not divide the mass `[T]`.* Over `F_17`, `R_3` has mass `3` and meets `μ_8` in at most `2` points, at index `2`. Over `F_257` the same map has ten fibres inside `μ_128`, again at index `2`. A proper subgroup can hold a whole rational fibre. Over `F_97`, `X^6` meets `μ_16` in `0` or `2` points per fibre.

*(5) The prize prime `[T]`.* For the BLS12-381 scalar, `r + 1 = 2 · 2437 · C_+` and `r − 1 = 2^{32} · 3 · 11 · 19 · 10177 · C_−`, with `2437` and `10177` prime and neither cofactor divisible by a prime at most `16385`. Up to degree `16385` the nonsplit mass reaches `4097` only at `4874`, `9748` and `14622`, where it equals `4874`. The split mass reaches `4097` only at nineteen degrees, and it is strictly smaller than the degree only at `12672` (mass `4224`) and `15048` (mass `5016`). Of those nineteen, `gcd(d, 2^{20}) ≥ 4097` only for `8192` and `16384`.

*(6) What a band block can sit on `[D]`.* A block of size at least `4097` has degree at most `16385`. On this shell the degree is one of the degrees in (5), and the nonsplit block has size at most `4874`. The standard power meets the band only at `8192` and `16384`, with at most `128` and `64` fibres. A conjugate over `F_r` is not ruled out by the gcd, and the index is not a factor of either circumference. Three or more critical points do not lie on these circles. The prize is not proved.

**(eeee) The light bath sits at the pole of the invariant differential `[P]`+`[T]`**
(harness `experiments/o026zzzt_light_bath.py`, about a second). Section (rrr) differentiated the norm for a polynomial with full fibres. The same operator applies when each fibre keeps a bath of multiplicity `s` off `μ_N`. The bath is light when `2 n' s ≤ d − 1`. Above the half-coverage line a light bath has nowhere to sit except the pole of `dX/X`, and that pole serves one value only.

*(1) The differentiated norm `[P]`.* Let the characteristic exceed `d` and not divide `N`. For monic `P` and `n'` values whose preimages meet `μ_N` in `b` distinct simple points, with the remaining multiplicity `s = d − b` off `μ_N`, write `P − t_l = R_l Λ_l`, `R = ∏ R_l`, `Λ = ∏ Λ_l` and `W = (X^N − 1)/Λ`. If `v` is the Bézout cofactor of `h(u) = ∏(u − t_l)`, of degree at most `n' − 1`, then `X P' W − N R v(P) = Λ G` for some polynomial `G`. The identity is `θ` applied to `h(P) W = R(X^N − 1)`, followed by cancelling `R` against the Bézout decomposition of `N R^2`.

*(2) A light bath above the line is empty `[P]`.* If also `2 n' s ≤ d − 1` and `2 n' b ≥ N + d + 1`, both terms on the left have degree less than `deg Λ`, so `G = 0`. Degrees then force `d | N`. A nonzero root of `R` would be a critical point whose multiplicity in `P'` is one less than its multiplicity in `R`, because that multiplicity is smaller than the characteristic. The only remaining point is `0`. It is the value of only one fibre, while clearing the line needs at least two. Hence `s = 0` and `n' ≤ N/d`. One fibre never clears the line, since that would need a block larger than `μ_N`.

*(3) The band `[P]`.* For `N = 2^{20}` and `4097 ≤ b ≤ 8193`, with `b ≤ d < 2b`, a light count is at most `128`. Below the line this is the inequality `N + 2b − 1 < 129 · 2b`. Above the line the degree equals the block size and divides `N`, so the degree is `8192` and `n' ≤ 128`. The power of that degree has `128` fibres and lies above the line.

*(4) The heavy bath does not vanish `[T]`.* Over `F_97`, `X^4` has `G = 0` on its four full fibres in `μ_16`. `X^6 − X^2` has three fibres of size `4`. The slack is `2`, so `2 · 3 · 2 > 5`, and the count is above the line. Here `G` has degree `6`. The slack factor over `0` is `X^2`; the other two factors have no root in the field. `X^5 − X` has slack factor `X` on its one fibre of size `4`, which is light and below the line, and `G` is not zero. Over `F_17` the census finds `51` light-and-above pairs on `μ_8` in degrees at most `4`, and `306` on `μ_16` in degrees at most `3`. Each pair has empty slack, with `d` dividing `N` and `n' ≤ N/d`.

*(5) Where the pole stops `[D]`.* The cancellation uses a single polynomial `P − t`. A rational value is a root of `P − t Q`, and §266 does not make that cofactor zero. A heavy bath can clear the line without sitting at `0`. The rational case and the heavy polynomial bath stay open. The prize is not proved.

**(ffff) A proper logarithmic interval is a fibre only once `[P]`+`[T]`**
(harness `experiments/o026zzzu_log_intervals.py`, under a second). On `μ_N` the logarithmic coordinate is the exponent. A logarithmic interval is a geometric progression. The music of the primes is the same duality, with the zeros as frequencies and the logarithm as time. Here the dual is discrete.

*(1) The shift `[P]`.* For a progression `α, αq, …, αq^{b−1}` the reversed polynomial `Π(Z) = ∏ (1 − α q^i Z)` satisfies `Π(qZ)(1 − α Z) = Π(Z)(1 − α q^b Z)`. If a second polynomial `Ψ` of degree `b` agrees with `Π` below degree `b`, and the coefficients of `Z^b` differ by `γ`, then `Ψ(qZ)(1 − α Z) − Ψ(Z)(1 − α q^b Z) = γ(1 − q^b) Z^b`.

*(2) A proper progression does not repeat `[P]`.* Suppose `Ψ` is itself a geometric progression of length `b ≥ 4`, the two root sets are distinct, and the first ratio does not satisfy `q^b = 1`. Evaluating the shift at the reciprocals of the second roots produces a degree-`2` polynomial with `b − 1 ≥ 3` roots, unless the second ratio closes (`s^b = 1`). A proper second ratio is therefore impossible. For `b = 3` the ratio of the first two elementary symmetric values is `q/(1+q+q^2)`, which determines `q` up to inversion, and inversion is the same triple read backwards. A full period has locator `X^b − c`. Its lower coefficients vanish, so it does not share a polynomial with a proper progression. Two full periods are fibres of the monomial `X^b`. On `μ_N` they occur when `b` divides `N`, and there are `N/b` of them.

*(3) The band `[P]`.* For `4097 ≤ b ≤ 8193` the only divisor of `2^{20}` is `8192`, and `2^{20}/8192 = 128`. Every other block size admits at most one geometric-progression fibre of a polynomial of degree `b`.

*(4) The census and the witness `[T]`.* On `μ_16` and `μ_32`, no proper pair of progressions has locators differing by a constant, for lengths from `3` up to `8` and, on `μ_32`, up to `12`. Full periods contribute `N/b` distinct constant terms. Over `F_17` the sets `{0, 8, 9, 13}` and `{1, 2, 3, 12}` are the two fibres of size `4` of `X^4 + 8 X^3 + 14 X^2 + 9 X + 2`. Neither set is a progression, so the equal step is essential. The count `2` lies below the half-coverage line.

*(5) The height gap `[P]`/`[D]`.* The Leibniz series gives `π/4 < 1`, and `1/n! ≤ 1/2^{n−1}` for `n ≥ 2` gives `e < 3`. Hence `2π e^{2π} < 52488`, which is smaller than the BLS12-381 scalar. The Riemann–von Mangoldt mean gap at that height is shorter than one step of the exponent lattice. A window of that length does not separate a new frequency. The bins that do are the dyadic octaves, already summed by the fold's explicit formula. The fibres that repeat are full periods, one frequency spread around the circle. A heavy bath, a rational map, and a map with three or more critical points stay open. The prize is not proved.

**(gggg) The window past 130 fibres is a heavy bath, and that is not the core problem `[P]`+`[T]`**
(harness `experiments/o026zzzv_heavy_window.py`, under a second). The quantity that decides the prize is `N_a(ℓ)`, the number of bad challenges of one line. Section 109 of the round note records the necessary and sufficient pair: the maximum is at most `2^A` at rung `a^*` and larger at rung `a^* − 1`. The second half is the coordinate attack. The first half, for a high part that is not a monomial, folds to a quadratic in the line parameter (§110).

*(1) The degree of the cofactor `[P]`.* With the notation of (eeee), assume the characteristic exceeds `d` and does not divide `N`, and assume `2 n' b ≥ N + d + 1`. Then `deg(X P' W) ≤ n' b − 1`. Since `deg v ≤ n' − 1`, one has `deg(R v(P)) ≤ n' s + d(n' − 1)`, and the first summand of the differentiated norm lies strictly below `deg Λ`. Therefore `deg G ≤ 2 n' s − d`.

*(2) Two proper fibres have nonzero cofactor `[P]`.* If `s ≥ 1` and `n' ≥ 2`, then `G ≠ 0`. Vanishing of `G` would give a slack root off `0` two different multiplicities, or else force every fibre value to equal `P(0)`. Above the line the degree bound is an integer at least `0`, so `2 n' s ≥ d`. Above the line a light bath makes the upper bound negative and forces `G = 0`, which this paragraph excludes.

*(3) The derivative defect `[P]`.* At a slack root `c ≠ 0` of multiplicity `m`, with the characteristic not dividing `m`, the two summands have multiplicities `m − 1` and `m`. The cofactor `G` has multiplicity `m − 1`.

*(4) The band `[P]`.* For `N = 2^{20}`, `n' ≥ 131`, `4097 ≤ b ≤ 8193` and slack `s < b`, the excess `2 n' b − d − N` is at least `2 · 4097 · 130 + 1 − 2^{20} = 16645`. Packing into `μ_N` stops at `255` blocks. The point `(131, 4097, 16)` is heavy, lies above the line, and uses `536707` roots.

*(5) The witnesses `[T]`.* At the BLS12-381 scalar, `C(130, 65) · 2^{128}` does not exceed `r`, and `C(131, 65) · 2^{128}` does. Over `F_{17}`, `X^4 + X^3 + 9X` has six square-free fibres of size `2` in `μ_{16}` and cofactor degree `20`. The polynomial `X^5 + X^3 + 3X` has four fibres of size `3`; the slack roots `7` and `10` have multiplicity `2`, and each occurs once in the cofactor, whose degree is `11`. The fold of `X^2 + γ` is `(Y + γ)^2`. The fold of `1 + γ X + γ X^2` is `1 + (2γ − γ^2) Y + γ^2 Y^2`.

*(6) What remains `[D]`.* The heavy range `131 ≤ n' ≤ 255` is within the degree bound and is not removed by it. Rational fibres, unequal blocks, and the maximum of `N_{a^*}(ℓ)` are the same open objects as before this reduction. The prize is not proved.

**(hhhh) Squared residues fix the cofactor degree, and the moment gap meets the packing bound `[P]`+`[T]`**
(harness `experiments/o026zzzw_spectral_energy.py`, under a second). Read one polynomial as multiplication on the group algebra of `μ_N`. The pushforward of counting measure has an atom at each value. The sum of the squares of the residues of `1/h` at the heavy atoms is the leading coefficient of the Bézout cofactor.

*(1) The degree is the squared residue `[P]`.* Above the half-coverage line, with the characteristic exceeding `d` and not dividing `N`, a nonzero sum `E = Σ_l 1/h'(t_l)^2` is the leading coefficient of `v`. Then `deg G = 2 n' s − d` and the leading coefficient of `G` is `−N E`. The two degrees in the differentiated norm differ by `(2 n' b − d − N) + (2 n' s − d)`, which is at least `1` when the configuration is heavy and clears the line.

*(2) A light heavy slack has nonzero squared residue `[P]`.* If `s(n' − 1) < b`, vanishing of `E` drops `deg(R v(P))` by at least `d` and puts both summands strictly below `deg Λ`, so `G = 0`, which (gggg)(2) excludes. At `(131, 4097, 16)` one has `16 · 130 < 4097`, and the cofactor of any such polynomial has degree `79`.

*(3) The moments `[P]`.* In characteristic greater than `N`, the polynomial `Q = P − P(0)` has vanishing moments on `μ_N` for every positive order up to `m = ⌊(N − 1)/d⌋`, because each exponent in `Q^k` lies strictly between `0` and `N`. Newton–Girard clears the top `m` elementary symmetric coefficients of the spectral polynomial. If `n'` distinct values are each attained at least `b` times, the operator `t d/dt − N` produces a factor `h^{b − 1}` of a polynomial of degree at most `N − m − 1`. Hence `(b − 1) n' ≤ N − m − 1`.

*(4) Sharpness and the band `[T]`.* Over `F_17` the degree-`4` witness has remainder of degree `12 = N − m − 1`, and `h` divides the operated remainder while `h^2` does not. Over `F_7` the nodes `0, 1, 5` have squared-residue sum `0`. For every packing-feasible pair `(n', b)` in the band, at the least heavy slack, the moment inequality holds. The difference equals `1` at `(155, 6765)`, `(165, 6355)` and `(205, 5115)`.

*(5) What remains `[D]`.* Degree `79` is a real cofactor, not an empty identity. The moment gap meets the packing bound on this rectangle. A rational fibre, an unequal block, and the maximum of `N_{a^*}(ℓ)` stay open. The prize is not proved.

**(iiii) A second beta is a torque, and a short twist cannot pay it `[P]`+`[T]`**
(harness `experiments/o026zzzx_angular_torque.py`, about ten seconds). Round note §279. The coefficient relations of §58(f) do not force one beta. The split condition does, up to one point, by counting roots in the sectors of `x ↦ x^M`.

*(1) The torque `[P]`.* For shifts `s < s'` and betas `β ≠ β'`, the polynomial `Φ = (x^M − β') W + (β − β') x^δ Q_s` vanishes on the common target and has degree `M + δ − 1`. On the fibre `x^M = η` it specialises to a polynomial of degree `s' − 1`. Each of the `N/M` fibres therefore holds at most `s' − 1` points of the target.

*(2) The prize `[P]`.* At `M = 8192` one has `128 · 63 = 8064 < 8191` and `128 · 64 = 8192 = 8191 + 1`. Every larger shift `s' ≤ 64` is impossible, in every characteristic. Shift `65` has room for one point.

*(3) Holes, and step one over `C` `[P]`.* A hole has ratio `β/σ` at every shift, so it has one beta. Over `C`, a step-`1` ratio break has no equal-modulus roots when `M` is a power of `2`. Equal modulus does not descend to `F_r`.

*(4) The census `[T]`.* Over `F_257`, `(16, 4)` and `(16, 8)` have `0` two-beta targets. The source `{0, 1, 8}` shares `{0, 7, 8}` at `β = 1` for shifts `1` and `3`, and the torque does not vanish at `β' = 2`.

*(5) What remains `[D]`.* Shifts `s' ≥ 65` stay open at the prize prime. So do interleaved rank `2`, family completeness, and the spread side. The prize is not proved.

**(jjjj) The step-1 boundary fails the polynomial abc test `[P]`+`[T]`**
(harness `experiments/o026zzzy_mason_boundary.py`, under a second). Round note §280. Section 279 left shifts `64` and `65` open for every step. For step `1` the norm of a single polynomial closes them at the prime.

*(1) One polynomial `[P]`.* A step of `1` moves only the constant term of the remainder. Every target root satisfies `γ^M = Y(γ)` for one `Y` of degree `s`. At `s = 64` one has `128 · 64 = 8192 = M`, so `Y^{128} − 1` has degree `M` and shares the target with `x^M − Y`.

*(2) The radical `[P]`.* The identity is an abc sum of degree `M + 1`. Its radical has degree at most `132`. Mason–Stothers needs the characteristic to exceed the degree, and the BLS12-381 scalar does. The two degenerate ratios, `ρ = ρ_2` and `ρ = 0`, fail because `64 < 128`.

*(3) The model `[T]`.* At `(N, M, s) = (32, 8, 2)` the same degree relation holds, and over `F_29` the identity has no solution. Over `F_17` a step-1 source can lie on `μ_16`. None of those sixteen sources has a second beta.

*(4) What remains `[D]`.* Step `1` at shifts `s' ≥ 66`, every step `δ ≠ 1` at shifts `s' ≥ 65`, interleaved rank `2`, family completeness, and the spread side. A Fresnel integral is a Gauss sum, and §219 already stops square-root cancellation. The prize is not proved.

**(kkkk) The Euler tail closes every step of 1 whose larger shift is at most 127 `[P]`+`[T]`**
(harness `experiments/o026zzzz_euler_tail.py`, about forty seconds). Round note §281. The boundary identity of (jjjj) is the case `deg S = 1` of an Euler product that exists at every step-1 shift.

*(1) The product `[P]`.* `Y^q − 1 = ∏ (Y − η)` over the `q` fibre values. The target divides it and leaves a tail `S` of degree `q s − M + 1`. The constant term of `Y` is the second beta, so the extra root of `x^M − Y` is not `0`.

*(2) The budget `[P]`.* The abc sum has degree `q s + 1`. The two large terms have gcd of degree at most `1`, and the radical is at most `U(s) = s(2q + 2) − 2M + 4`. At the prize, `q s ≥ U(s)` for `s ≤ 126`, with equality `16128` at `s = 126`. The characteristic exceeds `16129`. Larger shifts `66` through `127` are impossible.

*(3) The census `[T]`.* Outside the budget, `F_17` at `(16, 4)` has `16` sources and no second beta. Inside it, `F_257` at `(128, 32)` has no source at shifts `8`, `9`, `10`. Shift `11` is empty too, and the inequality does not cover it.

*(4) What remains `[D]`.* Step `1` at shifts `127` and `128`, where the gap is `130 = q + 2`. Every step `δ ≠ 1` at larger shift `65` and above, interleaved rank `2`, family completeness, and the spread side. The prize is not proved.

**(llll) The mirror of a step of 1 is a fold `[P]`+`[T]`**
(harness `experiments/o026zzzzb_mirror_fold.py`, about forty seconds). Round note §282. The antipode is the deck transformation of the fold, and it cuts the step-1 polynomial into even and odd parts.

*(1) The overlap `[P]`.* The odd part vanishes on every antipodal pair in the target, and at `0`. A target that is not symmetric meets its mirror in at most `s − 1` points. A symmetric polynomial is the pullback of a graph at half the conductor.

*(2) The fold `[P]`.* `w^{M/2} − H(w) = (w − π²) L(w)` with `deg H ≤ ⌊s/2⌋` and `deg L = M/2 − 1`. At smaller shift `127` the half-size budget is `8066` against `8064`.

*(3) The census `[T]`.* Over `F_{97}`, thirty-two `7`-subsets of `μ_{32}` are holes and thirty-two are degree-`3` graphs. The degree-`3` graphs have empty overlap, and the auxiliary factor has no root in the field.

*(4) What remains `[D]`.* Step `1` at shifts `127` and `128`. The deficit of `2` is not a Mason contradiction. Every step `δ ≠ 1` at larger shift `65` and above, and the spread side. The prize is not proved.

**(mmmm) The fold squares agreement `[P]`+`[T]`**
(harness `experiments/o026zzzzc_johnson_square.py`, under a second). Round note §283. A pair-free error set folds by squaring its agreement.

*(1) The square `[P]`.* The child agreement is the square of the parent agreement. Johnson is the agreement `√ρ`, and its square is the rate, so the child sits at capacity.

*(2) The threshold `[P]`.* At length `2^{20}` and dimension `2^{19}` the list is bounded from agreement `741455`, which is `307121` errors. Shortening by `207` coordinates reaches `13` further errors under the budget `2^{126}` and does not reach `14`.

*(3) What remains `[D]`.* The thirteen coordinates are not a constant fraction of the gap to capacity. A generic fold has no radius in between. The prize is not proved.

**(nnnn) One window, for every rate `[P]`+`[T]`**
(harness `experiments/o026zzzzd_fold_window.py`, under a second). Round note §284.

*(1) The defect `[X]`+`[P]`.* The child agreement is `α − σ`. A pair-free set meets `max(2α − 1, 0)`. The square is the independent mean, and §283(a) is retracted on that identification.

*(2) The window `[P]`.* `ω(ρ) = √ρ − ρ` is the gap from Johnson to capacity, the defect that drops a Johnson agreement to the rate, and the mean defect of an independent error set at Johnson. No nonnegative defect carries an agreement of at most `√ρ` up into the Cauchy–Schwarz region. The shortened gap `tD − G` is positive from the dimension up to the Johnson threshold and for no smaller agreement. A block fraction `θ` moves the distance along `δ(θ, ρ)` from `1 − √ρ` to `1 − ρ`, if such a fraction is present.

*(3) What remains `[D]`.* The branch `σ ≤ ω(ρ)` is not ruled out, and no positive block fraction is proved. The budgeted reach equals `13` at the prize parameters, `1` at `(40, 10, 2^{10})`, and the dimension at `(32, 16, 2^{40})`. The prize is not proved.

**(oooo) Unfolding the circle `[P]`+`[T]`**
(harness `experiments/o026zzzze_unfold_circle.py`, under a second). Round note §285.

*(1) The segment `[P]`.* Translation by half the length folds the developed circle onto the child. The rate meets the diagonal at `ρ`, the parabola at `√ρ`, and the section line at `(1+ρ)/2`. The opening at the parabola is `ω(ρ)`.

*(2) The scroll `[P]`.* Antipodal chords sweep a scroll cut out by quadrics, so a line off the scroll meets at most two of them. A straight directrix exists only for codimensions `4` and `5`. From codimension `6` on, the prize codimension included, the only lines on the scroll are the ruling chords. Over `F_{17}` the two small directrices meet all four chords of `μ_8`, and codimensions `6` and `7` have no triple transversal.

*(3) What remains `[D]`.* The other rings are not this scroll. The branch `σ ≤ ω(ρ)` is untouched. The prize is not proved.

**(pppp) The half-factorial `[P]`+`[T]`**
(harness `experiments/o026zzzzf_half_factorial.py`, under a second). Round note §286.

*(1) The constant `[P]`.* `(-1/2)! = √π`, by the Gaussian integral in polar coordinates. Wallis reads it as `4^n/√(π(n+1/2)) < C(2n, n) < 4^n/√(π n)`.

*(2) The margin `[P]`.* The quarter disk gives `8/3 < π < 4`. At `n = 65` those bounds place `C(130, 65)·2^{128}` under the BLS12-381 scalar and `C(131, 65)·2^{128}` over it. The pure power `2^{258}` lies over the scalar.

*(3) What remains `[D]`.* The comparison is archimedean and binomial. It does not touch the heavy bath or `max N_{a^*}(ℓ)`. The prize is not proved.

**(qqqq) Four to eight clique layers `[P]`+`[T]`**
(harness `experiments/o026zzzzg_classical_margin.py`, under a second). Round note §287.

*(1) The series `[P]`.* `∏_{j=1}^{n-1} 2|sin(π j/n)| = n`, the Abel sum of `−Σ e^{2π i k x}/k`.

*(2) The window `[P]`.* Stirling's bounds leave one factor `√(2π)` in `C(128, 63)`, the powers of `e` having cancelled. With `8/3 < π < 4` the allowance lies strictly between `4` and `8` times the clique binomial, and `3^{82}·2^{128}` lies over the scalar.

*(3) What remains `[D]`.* The factor between `4` and `8` is the room above the clique layer. It is not a count of non-clique challenges. The prize is not proved.

**(rrrr) The pole tree `[P]`+`[T]`**
(harness `experiments/o026zzzzh_pole_tree.py`, about three seconds). Round note §288.

*(1) The ray `[P]`.* The poles of two adjacent equal chords have midpoint equal to the shared vertex. The pole of the doubled chord lies on the ray through that vertex, and the ray ends at infinity exactly when the doubled chord is a diameter. The angle `2π/3` stays at radius `2`.

*(2) The line `[P]`.* The signed sums of the same path are collinear in every codimension, meeting the parent ring twice and the child ring once. From codimension `6` there is no third chord of the same ratio unless the ratio has order `3`. On `μ_{2^n}` every ring is capped at two chords. Over `F_{17}` the `μ_8` maxima are `4, 3, 2` at codimensions `4, 5, 6` off the antipode.

*(3) What remains `[D]`.* The cap is the weight-`2` geometry. Supports of size greater than `2`, and the branch `σ ≤ ω(ρ)`, stay open. The prize is not proved.

**(ssss) The pole continues by tanh `[P]`+`[T]`**
(harness `experiments/o026zzzzi_pole_continuation.py`, under a second). Round note §289.

*(1) The continuation `[P]`.* The pole on the tangent line is `1 + i tan(φ/2)`. On the unfolded plane it is `1 + tanh(w/2)`, with residue `2` at each antipode. The fold acts by `T(p) = p²/(p² − 2p + 2)`, the double-angle map.

*(2) The plane `[P]`.* Three exponentials span a plane of transversals in every codimension, `(q − 1)²` of them off the vertices. Three chords of one ratio arise only for order `3`, and every point of such a line is a syndrome of that one 3-point support.

*(3) What remains `[D]`.* Supports of size greater than `3`, and the branch `σ ≤ ω(ρ)`, stay open. The prize is not proved.

**(tttt) The series at the critical rung terminates `[P]`+`[T]`**
(harness `experiments/o026zzzzj_rung_jump.py`, under a second). Round note §290.

*(1) The termination `[P]`.* A clique minus one point has locator `(1 − z^M)/(1 − z)`. The remainder `z^M/(1 − z)` is a second copy of the same series and keeps the pole. Off-multiple power sums jump from `0` to one root of unity.

*(2) The minor `[P]`.* Inside a block the common ratio is constant, and the first Hankel minor that sees degree `M` is the unit `−α^{2M−2}`. Rung `8192` is `63` cliques; rung `8193` is one hole. The agreement binomial changes by `516096/532481`.

*(3) What remains `[D]`.* Hull-free disagreement sets, and the branch `σ ≤ ω(ρ)`, stay open. The prize is not proved.

**(uuuu) A Fibonacci billiard misses the circle `[P]`+`[T]`**
(harness `experiments/o026zzzzk_fibonacci_billiard.py`, under a second). Round note §291.

*(1) The line `[P]`.* The straight path to `(F_{n+1}, F_n)` meets no earlier lattice point. Cassini's minor is `(−1)^n` at every step. The diagonal hits the corner at once.

*(2) The pole `[P]`.* The series `z/(1 − z − z^2)` poles inside the unit disk. Doubling `π/5` never meets a pole of the tangent, and `μ_{2^{20}}` has no element of order `5`. Modulo `2` the matrix has order `3`.

*(3) What remains `[D]`.* Hull-free disagreement sets, and the branch `σ ≤ ω(ρ)`, stay open. The prize is not proved.

**(vvvv) The degree-2 cut stops where a support can spread `[P]`+`[T]`**
(harness `experiments/o026zzzzl_line_census.py`, about two minutes). Round note §292.

*(1) The cut `[P]`.* The first Hankel minor of a syndrome line has degree at most `2`. The sum of two geometrics of distinct ratios has minor `−(a−b)^2`, so a line is not made of geometrics. A line therefore has at most two weight-`1` bad parameters.

*(2) The census `[T]`.* On `μ_8` in codimension `4`, over `F_17`, weight `1` has no correlated line and at most `2` bad parameters; weight `2` has exactly the `28` pair lines, and every other line has at most `7`; weight `3` has a non-correlated line bad at all `18` parameters. Over `F_41` the line `(34, 38, 6, 7)`, `(34, 29, 6, 28)` is bad at all `42` parameters, `22` of them only by spread supports.

*(3) What remains `[D]`.* The cap is weight `1`. The first spread weight already fills a line. The prize weight is on that side of the cut. The prize is not proved.

**(wwww) Differentiation multiplies, and the arc keeps its rank `[P]`+`[T]`**
(harness `experiments/o026zzzzm_fourier_rules.py`, under a second). Round note §293.

*(1) The rule `[P]`.* The forward difference of a word has Fourier transform `(1 − γ^m) s_m`. Translation, modulation, reversal, convolution and the even-odd butterfly are the same rules, checked on `μ_16`.

*(2) The arc and the chirp `[P]`.* An arc of length `L` clears to two endpoints. Its syndrome keeps Hankel rank `L`, the square of a Vandermonde product. A half-arc is the discrete sinc, zero on even frequencies and largest at frequency `1`. The Gauss sum on `2^n` equals `(1 + i^a) 2^{n/2}` for even `n` and odd `a`, because a shift by `2^{n−3}` cancels the odd samples and `2` is not a unit.

*(3) What remains `[D]`.* The syndrome window is the low-frequency half, where the sinc is largest, and the chirp is flat. Neither cuts a locator. The prize is not proved.

**(xxxx) The geodesic equation is an arc on the circle and the fold on the disk `[P]`+`[T]`**
(harness `experiments/o026zzzzn_geodesic.py`, under a second). Round note §294.

*(1) The circle `[P]`.* In arc length the Christoffel symbol vanishes, so `θ'' = 0`. The solutions are constant-speed arcs. Their syndromes keep Hankel rank equal to their length.

*(2) The disk `[P]`.* The radial Christoffel symbol is `2ρ/(1−ρ²)`. The unit-speed solution is `tanh(t/2)`, the coordinate inside the pole `1 + tanh(w/2)`. Its time-2 map is the fold `T`. The curvature is `−1`, and the Jacobi field `sinh` has no later zero.

*(3) What remains `[D]`.* Both solutions are configurations already accounted for. A set far from every coset union solves neither equation. The prize is not proved.

**(yyyy) The sixteen transversal spans lie on five sextics `[P]`+`[T]`**
(harness `experiments/o026zzzzo_spread_sextic.py`, about half a minute). Round note §295.

*(1) The sextics `[T]`.* At codimension `6` and weight `4` on `μ_8` the excess is `2`, so the only spread supports are the `16` full transversals. They lie on five integer sextics, of term counts `40, 39, 32, 39, 40`, and on no form of degree at most `5`. The pullback to each span vanishes on a grid of side `7`, which forces the pullback to be identically zero. In five coordinates no form of degree at most `6` contains the spans.

*(2) The line `[P]`+`[T]`.* A sextic that is not identically zero on a projective line has at most six roots, and the union sits among those roots. Over `F_73` and over `F_257` an explicit line lies in no span, meets the union in five projective points, and contributes four affine parameters. The common zeros of the five sextics on each line are exactly those meetings. Pairs of spans meet in dimension `2` or `3`, so a line in an intersection is contained in a span and is bad at every parameter. At codimension `7` the first forms are a `3`-dimensional space of cubics.

*(3) What remains `[D]`.* The cap is the excess-`2` geometry, and only off the base locus. It does not bound a line at excess `8193`. The prize is not proved.

**(zzzz) The fold writes two of the five sextics `[P]`+`[T]`**
(harness `experiments/o026zzzzp_smooth_sextic.py`, under a second). Round note §296.

*(1) The grading `[P]`.* Rotation by `ζ` permutes the sixteen transversals and grades the ideal by `Σ j e_j` modulo `8`. The five sextics are one line in each of the weights `0, 1, 5, 6, 7`. Inversion is the reversal `s_j ↦ s_{5−j}` and pairs those weights.

*(2) The two relations `[P]`+`[T]`.* Even moments ignore the fibre sign and odd moments keep it, so the fibre coefficients satisfy `a_k^2 = b_k^2`. The two Cramer relations of that Veronese condition are the weight-`0` and weight-`6` sextics, built from the Hankel brackets `Δ(i, j)`. At codimension `7` the same grading leaves one cubic in each weight `3, 5, 7`.

*(3) What remains `[D]`.* Weights `1, 5, 7` are three further lines, and the two relations can vanish off the union where the minor `m_4` is zero. The prize is not proved.

**(aaaaa) The Gibbs defect is conjugate to the code `[P]`+`[T]`**
(harness `experiments/o026zzzzq_gibbs_hessian.py`, under a second). Round note §297.

*(1) The Hessian `[P]`.* The tail energy of an arc of length `M` is `NM/2 − ⌊M²/2⌋`. Arc length is geodesic, so the Riemannian Hessian is the second difference: `0` at even length and `−2` at odd length. That number is the Dirichlet kernel of the discarded band, summed by the pair identity. The half-arc is a critical point, and `N²/8` is constant on the three lengths around `N/2`.

*(2) The defect `[P]`.* For even length the Nyquist coefficient vanishes, and the rate-`1/2` projection has symmetric part `(word + mean)/2`. A half-arc has real part `3/4` on its support and `1/4` off it. The conjugate defect at an endpoint equals `C(N)/N`, at least `1/4`, and the integral of the cotangent sends it to infinity. The first symmetric harmonic exceeds `1`.

*(3) What remains `[D]`.* The real defect is flat, and the conjugate growth is archimedean. The Hessian vanishes on even arcs. The prize is not proved.

**(bbbbb) The odd flag has determinant a power of two `[P]`+`[T]`**
(harness `experiments/o026zzzzr_flag_determinant.py`, under a second). Round note §298.

*(1) The flag `[P]`.* The half-turn acts by `(−1)^m` on frequency `m`. Its minus space is the odd frequencies. The rate-`1/2` window meets that space in dimension `N/4`. The resulting partial flag carries the half-arc diagonally in the character frame.

*(2) The determinant `[P]`.* The odd entries multiply to `2^{N−2}`, and the entries inside the window multiply to `2^{N/2−1}`. The Gaussian integral of that precision is `(2π)^{N/4} · 2^{1−N/2}`. The complementary algebraic cotangents are reciprocals, so their product is `1`.

*(3) What remains `[D]`.* The determinant is one number on the eigenflag of the half-arc. It does not count the meetings of a line with a coset union. The prize is not proved.

**(ccccc) The fold spends one window on the whole tower `[P]`+`[T]`**
(harness `experiments/o026zzzzs_one_window_tower.py`, under a second). Round note §299.

*(1) The telescope `[P]`.* The agreement splits as `A_0 = 2^t A_t + Σ_{i<t} 2^i s_i`. Each summand is a layer of clean blocks of length `2^i` whose partner is dirty, and the remainder is a union of cosets of the subgroup of order `2^t`.

*(2) The window `[P]`.* The distance to that union is the broken mass. If the agreement is at most `√(k n)` and the folded count is still at least `k`, then `(S + k)² ≤ k n`. The allowance is one copy of `ω(ρ)`, for every depth.

*(3) What remains `[D]`.* An agreement farther than that window from every dyadic coset union is dismissed. The count of codewords that meet a set inside the window is still (RB) at rung `8193`. The prize is not proved.

**(ddddd) The rate-`1/2` code crosses the circle with phase `−i` `[P]`+`[T]`**
(harness `experiments/o026zzzzt_hemisphere_phase.py`, under a second). Round note §300.

*(1) The kernel `[P]`.* On a coset of size `k` the Lagrange weight is the Dirichlet kernel `(1/k) Σ_{s<k} (β/α)^s`. A codeword is an arbitrary function on that coset, reproduced everywhere else by the kernel.

*(2) The phase `[P]`.* The monomials diagonalize the coupling of two such cosets. The determinant is `(η/ζ)^{k(k−1)/2}`. At rate `1/2` and order at least `8` it equals `−i`.

*(3) What remains `[D]`.* One filled coset determines the codeword. An agreement that fills none is still (RB) at rung `8193`. The prize is not proved.

**(eeeee) The exact-order shells are gratings `[P]`+`[T]`**
(harness `experiments/o026zzzzu_shell_waves.py`, under a second). Round note §301.

*(1) The grating `[P]`.* The elements of order exactly `2^m` are the odd coset of the subgroup of order `2^{m−1}`. A wave sums to zero around that coset unless its frequency is a multiple of the spacing.

*(2) The comb `[P]`.* The surviving teeth carry signs `(−1)^t`, and the shell is the inverse Fourier transform of that alternating comb. A codeword hears the overlap of its degree window with the comb. At rate `1/2` the generators overlap the code in the constant wave alone.

*(3) What remains `[D]`.* The cancellation is exact because the layer is a grating. The overlap is not a count of bad challenges. The prize is not proved.

**(fffff) The logarithm of a shell is the harmonic comb `[P]`+`[T]`**
(harness `experiments/o026zzzzv_shell_logarithm.py`, under a second). Round note §302.

*(1) The product `[P]`.* The elements of order exactly `2^m` multiply to `1 + X^{2^{m−1}}`.

*(2) The series `[P]`.* The formal logarithm is `Σ_{k≥1} (−1)^{k−1} X^{k·2^{m−1}}/k`. The frequencies are the positive teeth of the comb in (eeeee), the amplitudes are `1/k`, and the constant term is `0`.

*(3) The two coordinates `[T]`.* At the BLS12-381 scalar, `log₂ r − 128` lies in `[126, 127)` and `C(128, 62)` lies between `2` and `3` bits under that allowance. The reciprocal of `8193/2^{20}` lies in `(127, 128)`.

*(4) What remains `[D]`.* The logarithm of the prime is the threshold in the bit count. The distance below capacity is the reciprocal of the block count. The prize is not proved.

**(ggggg) The coordinate line meets the triple arrangement in five orbits `[P]`+`[T]`**
(harness `experiments/o026zzzzw_witness_orbits.py`, under a second). Round note §303.

*(1) The structured component `[P]`.* Three eighth roots sum to a group element exactly as that element plus an antipodal pair. There are three such subsets, and none sums to `0`.

*(2) The witness set `[P]`.* The other thirty-two sums are four scaled copies of `μ_8`. The coordinate line reads the reciprocal of each sum, so the intersection is five orbits. Each orbit sums to `0`.

*(3) The collision `[T]`.* Pairwise norms of the forty sums are supported on the primes `2, 3, 5, 7, 17`. Every larger split prime through `641` keeps multiplicity `3` on the group. In `F_17` the multiplicity on `μ_8` rises to `4`.

*(4) What remains `[D]`.* The trace test separates the antipodal orbit from the four exotic orbits on this one line. It does not count the non-clique parameters at rung `8193`. The prize is not proved.

**(hhhhh) The one-hole minor `[P]`+`[T]`+`[X]`**
(harness `experiments/o026zzzzx_hole_minor.py`, about a second). Round note §304.

*(1) The degree `[P]`.* A locator of a `μ_M`-union minus one point lies in a space of dimension `d = (t+1)/M`. The window is an `a × d` pencil with affine entries. A maximal minor has degree at most `d`, and a non-zero minor leaves at most `d` parameters on that hole.

*(2) The tall scales `[P]`.* At the prize the inequality `a ≥ d` holds for every `M = 2^e` with `e ≥ 6`. The union over the domain is at most `63 · 2^{33−e}`, and `63 · 2^{27}` lies under the room above the clique binomial.

*(3) The singular case `[T]`+`[X]`.* A carrier on `μ_{64}` at excess `9` has the zero minor. Eight envelopes realize all `21` coarse supports and, past those, `15, 5, 9, 9, 6, 11, 12, 12` further supports. The parameter counts are `26, 24, 28, 26, 27, 30, 28, 31`. The pullback inclusion fails on these supports.

*(4) What remains `[D]`.* Singular one-hole pencils at scales `M ≤ 4096` are the structured remainder. The prize is not proved.

**(iiiii) A grating is one wave, and a break is two `[P]`+`[T]`**
(harness `experiments/o026zzzzy_two_wave.py`, about a second). Round note §305.

*(1) The kernel `[P]`.* `(X^M - x_0^M)/(X - x_0) · (X^M + x_0^M)` is the Dirichlet kernel of length `2M`. The twenty-one locators `(Y + 1)(Y^2 - s_1)(Y^2 - s_2)` are that kernel times an even polynomial.

*(2) The split `[T]`.* On `μ_{64}` those twenty-one induce one wave, supported on `{4, 5, 6, 7}`. The other `2982` five-subsets induce two waves, and `2832` of the second waves are supported on `{5, 6, 7}`.

*(3) One envelope `[T]`.* All twenty-one one-wave locators certify, and fifteen two-wave locators certify.

*(4) What remains `[D]`.* The second wave is the oscillatory term. Its count at rung `8193` is open. The prize is not proved.

**(jjjjj) The break is one quantum at the octave above the hole `[P]`+`[T]`**
(harness `experiments/o026zzzzz_octave_energy.py`, under a second). Round note §306.

*(1) The low octaves `[P]`.* A union of cosets of `μ_4`, with one point removed, has `E_0 = E_1 = 1`.

*(2) The price of a break `[P]`.* `E_2 = (3 − 4ε)^2 + 16β`. It equals `1` exactly for the `21` gratings, and every break has `E_2 ≥ 25`.

*(3) The carrier `[T]`.* On the eight envelopes the further certificates have energies `25, 57, 65, 89`, with counts `15, 5, 9, 9, 6, 11, 12, 12`.

*(4) What remains `[D]`.* A locked side lobe carries a positive quantum at octave `2`. The number of its slopes is open. The prize is not proved.

**(kkkkk) The star of a grating reuses one slope `[P]`+`[T]`**
(harness `experiments/o026zzzzza_fresh_slopes.py`, under a second). Round note §307.

*(1) The pencil `[P]`.* `(Y − a) Q = (Y + 1) Q − (1 + a) Q`. A slope is a linear condition, so the star inherits it when the even pullback lies on the grating slope. Every mask of energy `25` is one such star.

*(2) One star `[T]`.* On the eight envelopes the pullback shares the slope for one grating, at slope `172`, and all ten neighbors inherit it. The gratings occupy `21, 21, 21, 20, 21, 21, 20, 21` slopes.

*(3) Fresh slopes `[T]`.* Outside those slopes, the loud masks occupy `5, 3, 7, 6, 6, 9, 8, 10` slopes. Four of these exceed the locator dimension `6`.

*(4) What remains `[D]`.* The fresh directions are the slopes a positive quantum opens. The prize is not proved.

**(lllll) The hole locks the two sidebands `[P]`+`[T]`**
(harness `experiments/o026zzzzzb_sideband_lock.py`, under a second). Round note §308.

*(1) The copy `[P]`.* `ŝ(q s) = −c ŝ(q s + 1)` for `(x − c) f(x^q)`, and every other frequency vanishes. One coarse transform determines both sidebands.

*(2) The kernel `[P]`.* For the hole at `1` the weights agree, so `1+X+X^2+X^3` cancels every complete pair. The `μ_{64}` window keeps rows `1` and `5`.

*(3) The tone `[P]`.* A delta at a coarse label `χ` has characteristic polynomial `X^2 − χ`.

*(4) What remains `[D]`.* A mask selects a ratio of a sum of these tones. The product of the Euler factors does not bound the number of ratios. The prize is not proved.

**(mmmmm) Peeling one root is one quadratic `[P]`+`[T]`**
(harness `experiments/o026zzzzzc_peel_quadratic.py`, under a second). Round note §309.

*(1) The jet `[P]`.* `(Y − a) Q` reads `S_1 − a S_0` and `S_0 − a S_{−1}`. The certificate condition is the quadratic whose coefficients are the three minors of the two jets.

*(2) The star `[P]`.* Vanishing minors mean the jets are proportional, and every peel has the slope `−λ`.

*(3) The model `[T]`.* On `μ_{64}` one grating base is that jet, slope `172`. The other grating bases have one root.

*(4) What remains `[D]`.* The union over bases is the chord lemma. The prize is not proved.

**(nnnnn) The odd shell is empty for a shallow tangent `[P]`+`[T]`**
(harness `experiments/o026zzzzzd_odd_shell.py`, under a second). Round note §310.

*(1) The depth `[P]`.* `v(ζ^a − 1) = 2^{v_2(a)}`. The shell of depth `2^k` has `2^{n−1−k}` points.

*(2) The miss `[P]`.* If `v(A) = 1` and `v(B) ≥ 1`, the constant term is strictly shallower than the other two, so the quadratic has no root on the circle.

*(3) The model `[P]`.* `x^2 + 1` meets the circle at the two primitive fourth roots, depth `2^{n−2}`.

*(4) What remains `[D]`.* The chord lemma walks on from depth `2`. The prize is not proved.

**(ooooo) Past the odd shell, depth at most 2 is empty `[P]`+`[T]`**
(harness `experiments/o026zzzzze_depth_two.py`, under a second). Round note §311.

*(1) The inequality `[P]`.* If `v(A) ≤ 2` and `v(B) ≥ 1`, then at depth `v(z) ≥ 2` the constant term is strictly shallower than `B z` and `C z^2`.

*(2) The model `[T]`.* On orders `8` through `64`, the value at each of those points has depth exactly `2`.

*(3) What remains `[D]`.* A deeper root asks for `v(A) ≥ 3`. The prize is not proved.

**(ppppp) The core of a near-CA family `[P]`+`[T]`**
(harness `experiments/o026zzzzzp_near_ca_core.py`, under a second). Round note §322.

*(1) The fibres `[P]`.* On an affine line `f + t g`, labels outside the core lie on one slope. The core has size at most `d − 3`, and the number of members is at most `⌊(n − d + 3) / 3⌋`.

*(2) The full annihilator `[P]`.* If the members span a non-degenerate annihilator of dimension `d − 1`, the core has size at most `1`. One label at which the direction does not vanish drops both the degree and the affine dimension by one.

*(3) The model `[T]`.* Five disjoint cubics on `F_{17}` meet the fibre count and pass `m + 2`. Four quartics span an affine plane with empty core; the three through one label are an affine line.

*(4) What remains `[D]`.* The double share of an affine line at the prize is below `10^{−30}`. A family of affine dimension at least `2` is the remaining structure. The prize is not proved.

**(qqqqq) A locked spectrum is one dipole `[P]`+`[T]`**
(harness `experiments/o026zzzzzq_fourier_uniqueness.py`, under a second). Round note §323.

*(1) The converse `[P]`.* If the transform lives on the classes `0` and `1` modulo `q` and the two classes are in the ratio `−c`, the word is `(x − c)` times a function of `x^q`.

*(2) The gain `[P]`.* The mode `x + x^{−1}` is multiplied by `ζ^{−1}(ζ − 1)^2` under the second difference. The reciprocal exceeds `2^{34}` at order `2^{20}`.

*(3) What remains `[D]`.* Uniqueness recovers a word that is already locked. A second difference of size `ε` still leaves a first harmonic larger than `ε · 2^{34}`. The prize is not proved.

**(rrrrr) The nearest neighbours meet the link bound `[P]`+`[T]`**
(harness `experiments/o026zzzzzr_johnson_link.py`, about a second). Round note §324.

*(1) The triangle `[P]`.* Two sets at Johnson distance `a` from a third are at distance at most `2a`. The Eberlein transform is built from that vanishing.

*(2) The cap `[T]`.* On `J(128, 61)` the optimizing marginal is positive at every distance `3` through `61`, and the distance-`3` coordinate equals the link bound `449570`.

*(3) The sizes `[T]`.* Five `6`-subsets of a `16`-set, in an affine flat of dimension `4`, use every intersection size `0, 1, 2, 3`.

*(4) What remains `[D]`.* The link bound is saturated, so the `0.9%` is in the joint distribution of two neighbours. The prize is not proved.



