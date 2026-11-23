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
