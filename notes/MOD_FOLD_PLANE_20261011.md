# Mod and the fold plane: a lane note

*Lane: the "mod + fold plane" techniques for the core (Core₂)/(Refl, 4), in collaboration with the parallel sessions on the framework note
`RADIX2_DFT_FRAMEWORK_20261009.md` (§§152–155: Hahn–Banach step, cosine/sine and the fold-plane census, the characteristic-2 binary signal,
all points at once). Sections are numbered M1, M2, …; harnesses `experiments/o026ks` onward. Status tags as in `AGENTS.md`: `[P]` proved
(classical results marked), `[T]` computed exactly with the harness named, `[M]` sampled, `[C]` conjecture, `[D]` reading, `[X]` retracted.
Nothing here closes an open link. **The prize is not proved.***

**Conventions.** Those of the framework note: clock `2n`, chiral points `x = ζ^k`, `k ≡ 1 mod 4`, depth `v` in ticks (`v(ζ − 1) = 1`, `v(2) = n`), `η = x + 1/x`,
`iξ = σ(η)` with `σ = σ_{1+n/2}` the quarter turn, Pell coordinates `q₁, q₂` and `q̃₂ = q₂ + (N − 1)q₁`, certificate `G = q̃₂σ(q₁) + σ(q̃₂)q₁`, floor
`4N + n + E_min`. The fold plane is `L = Q(ζ_n)` over `K = Q(ζ_{n/2})` (§§47–66, 75, 96, 135, §153 addendum); "mod" means reading a quantity
digit by digit (mod `2^j`, §129), modulo squares (`K^×/K^{×2}`, §§49, 57, 65, 66, 71), or at another place (§§106, 128, 136).

**The three fold-plane bounds** (§153 addendum). The excess splits as (tie offset `w − 4N − E_min`, `w = v(q₁) + v(q̃₂)`) plus (excess over the tie,
`excT`). Open: (i) the tie offset, (ii) which configurations reach the square class (`excT ≥ n − 4`, §§65, 66, 71), (iii) root approximation in the
square class.

---

## M1. The fold plane at the hole: the `4N` of the floor is the hole norm, the Pell coordinates are a secant line read at two centres (two hook Schur functions to leading order), and the first is a Cauchy–Schwarz defect; three negatives about the two splits of the excess `[P]` / `[T]` / `[D]` harness `o026ks`

**Intuition.** Draw the polygon's Pell polynomial `ω(Y) = ∏(Y − η_i)`, the cosines as its roots. The certificate never reads `ω` at the cosines.
It reads it at the hole `Y = √2 = 2cos(π/4)` and at its mirror `−√2`, the cosine of the diagonals of the square. The Pell recursion is `ω` taken
modulo `Y² − 2`, which is the straight line through the two hole values: a **secant**. In the 2-adic metric the two holes sit very close to each
other (`2√2` is a turn and a half deep), and both sit far from the cloud of cosines, two ticks away from every one of them. So the secant is
nearly the tangent at the hole, and its root `Y*` is a Newton step from the hole toward the cloud. The two Pell coordinates are this line read at
two "centres": the sum of the cosines `Y₁ = e₁`, and a weighted centre `Y₂` built from `e₁, e₂, e₃`. So **each Pell coordinate is a distance from a
centre to the Newton root, times the hole value**.

The hole value is a product with no accident: each point contributes exactly two ticks on the cosine side and two on the sine side. That is
the `4N` of the floor, and it needs no argument. What remains, `n + E_min + excess`, is the fold-plane inner product of the two
centre-distances with their Galois twins. Expanding the first distance, it is the **Cauchy–Schwarz defect** of the distances to the hole,
`(Σν)(Σ1/ν) − N²` with `ν_i = η_i − √2`, which Lagrange writes as a sum of squared chords. Archimedeanly that is a sum of positive terms and
never vanishes. 2-adically it is a sum over pairs that cancels tier by tier, with carries. `[D]`

**The secant** `[P]` (claim 1). The recursion `(a, b) ↦ (b − ηa, 2a − ηb)` is multiplication by `J − η` with `J² = 2`, so `ω(Y) ≡ b + aY mod (Y² − 2)`.
The remainder `r(Y) = b + aY` is the line through `(√2, W₊)` and `(−√2, W₋)`, where `W_± = ω(±√2)`. The Pell coordinates are `q₁ = b + e₁a = r(e₁)` and
`q₂ = e₃a + e₂b`, so exactly

`2√2·q₁ = W₊(e₁ + √2) − W₋(e₁ − √2)`,   `2√2·q̃₂ = W₊(α₂ + √2β₂) − W₋(α₂ − √2β₂)`,   `α₂ = e₃ + (N − 1)e₁`, `β₂ = e₂ + N − 1`,

that is `q̃₂ = β₂·r(Y₂)` with `Y₂ = α₂/β₂`. With `λ = −ω[√2, −√2]/ω(√2)` (minus the divided difference over the hole value) and the secant root
`Y* = √2 + 1/λ`, one has `r(Y) = W₊λ(Y* − Y)`. Checked exactly for `N = 5` at level `32` and `N = 7, 9` at `64`.

**The hole norm is the `4N`** `[P]` (claim 2). `√2 − η = −x^{−1}(x − ζ₈)(x − ζ₈⁷)` and `√2 − iξ = −ix^{−1}(x − ζ₈⁷)(x − ζ₈⁵)` (§153 claim 1). At a chiral point
every factor `x − ζ₈^j` has depth `1`, so `v(ω(√2)) = 2N` and `v(N_σ ω(√2)) = 4N` exactly. By bilinearity, with the reduced Pell vector `p = q/ω(√2)`,

`G = N_σ(ω(√2))·B(p, σp)`,   `v(G) = 4N + v(B(p, σp))`,   `B(p, p′) = p₁p′₂ + p₂p′₁`.

**The four ticks per point of the floor are the fold-plane norm of the polygon read at the hole.** The spectator weights of the committee
expansion (§58) become units in the reduced form, and the whole problem is the depth `n + E_min + excess` of `B(p, σp)`.

**Constants** `[P]` (claim 5). `λ = Σ_{r ≥ 1}(2√2)^{r−1}e_r(μ)` with `μ_i = 1/ν_i` (expand `W₋/W₊ = ∏(1 + 2√2μ_i)`). `Σμ_i` has `N` terms of depth
`−2` with equal residues, so `v(λ) = −2` for odd `N`. Likewise `v(e₁) = 2`, and `v(e₂ + N − 1) = 4` when `C(N, 2)` is odd (`N = 7`). Checked on every
configuration of the harness. **So all of the depth sits in the two centre distances `Y* − Y₁`, `Y* − Y₂` and in the fold-plane trace.** In these
terms the tie offset is `v(Y* − Y₁) + v(Y* − Y₂) − E_min` (at level `64` the two distances range over `18 … 50` and `26 … 70` on `120` random
two-pair seeds; scratch `hole.py`).

**Hooks** `[P]`/`[T]` (claim 3). §60's series is a hook expansion. Dual Jacobi–Trudi gives `e₁e_{j−1} − e_j = s_{(2,1^{j−2})}`, so exactly

`Q₁ = Σ_{j odd ≥ 3} 2^{(N−j)/2}·s_{(2,1^{j−2})}(η) = s_{(2,1^{N−2})}(η) + 2s_{(2,1^{N−4})}(η) + …`.

To leading order `q̃₂ = s_{(2,2,2,1^{N−4})} + (N − 1)·s_{(2,1^{N−2})}`, since `e₃e_{N−1} − e₂e_N = s_{(2,2,2,1^{N−4})}`. Since `ω(√2) = −e_N(ν)`, the same leading terms
hold in the hole alphabet `ν`. On the named level-`64` seeds the leading hook leads by at least `62` ticks (`q₁`) and `28` ticks (`q̃₂`), in
either alphabet. So the two Pell coordinates are, to leading order, two Schur functions of the cosines: a hook of arm one and a three-row
hook-plus-domino. The skeleton (the peer's characteristic-`2` lane, §154) is the staircase `s_{(4,3,2,1)}`.

**The Cauchy–Schwarz defect** `[P]` (claim 4). Lagrange's identity, `(Σν)(Σ1/ν) − N² = Σ_{i<j}(ν_i − ν_j)²/(ν_iν_j)`, reads

`s_{(2,1^{N−2})}(ν) = e₁e_{N−1} − e_N = (N² − 1)e_N + Σ_{i<j}(η_i − η_j)²·∏_{k≠i,j}ν_k`,

since `ν_i − ν_j = η_i − η_j`. Checked as a polynomial identity for `N = 5, 7, 9`. For `N = 7` the constant `N² − 1 = 48` is four turns deep. To
leading order, then, **the first Pell coordinate is the 2-adic Cauchy–Schwarz defect of the distances to the hole**: a sum over pairs of
squared chords over hole factors, each term of depth `2^{v₂(k_i − k_j) + 1}`, twice the pair energy.
- *The tier law is not enough* `[T]` (scratch `pairtier.py`, `300` random seven-point configurations at `64`). The first odd pair tier predicts
  the depth on `187` of them. On the other `113` the actual depth is shallower by `8` to `40`: the even tiers do not cancel cleanly and leave a
  carry, e.g. `[53, 45, 57, 5, 41, 77, 21]` at `24 < 32` and `[21, 65, 93, 89, 45, 49, 117]` at `24 < 64`.
- So the Cauchy–Schwarz defect has its own skeleton, a committee-of-two copy of lemma (S). It is the smallest model of the carry problem.

**Three negatives** `[T]` (claim 6; scratch `seeds.py`: `120` random two-pair seeds at level `64`, pencil by a DFT over `s ∈ μ_{n/2}`; scratch
`fp_census.py`: `400` random sets at `64`, `150` at `128`).
- (a) *The fold-plane split is not the pencil split.* The pairs (tie offset, `excT`) and (`κ`, `ρ`) of §147 are unrelated. Named rows:
  `[1, 5, 9, 25, 33, 49, 57]` has `(−28, 76)` against `(40, 8)`, and `[1, 5, 17, 25, 33, 49, 61]` has `(4, 44)` against `(56, −8)`. The Pell tie can
  sit `28` below the floor while the excess over the tie passes one turn, so neither half of either split bounds the other.
- (b) *A rotation zero can approach in the ramified class, and the square class can lose one.* `[125, 73, 105, 13, 121, 89, 33]` is ramified
  (`excT = 52`) with `ρ = 16`. `[113, 97, 81, 9, 25, 57, 53]` is square-class (`excT = 68`) with `ρ = −8`, the escaped residue `s(s + 1)⁵`. So the
  Hensel bound of the ramified class does not transfer to `ρ` (lemma (U)), and the square class is not where rotation zeros live.
- (c) *Small-level rigidity.* At level `64` every sampled set without a quarter-turn pair (`36` of `400`) has (tie offset, `excT`) = `(12, 4)`, and the
  square class occurs only with exactly two pairs (`12` of `144`). At `128` this breaks: without a quarter-turn pair `excT` reaches `68` and the
  tie offset ranges over `[−28, 32]`, and no square class appears in `150` samples (`excT ≤ 92 < n − 4`).

**Reading** `[D]`.
- *What is structural.* The `4N` is the hole norm (a product, no accident). The Pell coordinates are fixed Schur functions of the cosines.
  The certificate is their fold-plane inner product. Nothing configurational has entered yet.
- *Where the open bounds now sit.* Bound (i), the tie offset, is the depth of two Schur functions of the cosine alphabet against the five-point
  energy. Its first half is a 2-adic Cauchy–Schwarz inequality: *how deep can `Σ_{i<j}(η_i − η_j)²/(ν_iν_j)` be, compared with its cheapest
  pair?* This is the committee-of-two form of the carry in lemma (S), with an archimedean shadow that is a sum of squares.
- *The fold plane gives no transfer.* By (a) and (b), bounds (ii)–(iii) and the pencil's (S)/(U) are separate coordinates on the same excess. A
  proof needs either one coordinate system carried all the way, or an identity linking them. Neither exists yet.

The prize is not proved.
