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
squared chords over hole factors, each term of depth [X] `2^{v₂(k_i − k_j) + 1}` → `2^{v₂(k_i − k_j) + 1} + 2N` (review, M20: the hole factors
add a common `2N`), twice the pair energy.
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
  square class occurs only with exactly two pairs (`12` of `144`). [X] (review, M20: a sample statement; M2's exhaustive census has `4`
  three-pair square-class sets at lift `0`, the §110 orbit.) At `128` this breaks: without a quarter-turn pair `excT` reaches `68` and the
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

---

## M2. The certificate as an imaginary part, and the square class at level 64: the harmonic halves are complex conjugates, the square class is "their product is real to one turn", and exhaustively it is three families at the minimal tie offset, decided by one further eighth-turn relation `[P]` / `[T]` / `[D]` harness `o026kv`

**Intuition.** A Pell coordinate is a real signal on the circle of configurations, a polynomial in the cosines. Split it into its two
halves by rotation weight modulo `4`, the way a real signal splits into positive and negative frequencies. The two halves are complex
conjugates of each other. Each half is the "analytic" combination `(Q − iP)/2` of the cosine-side and sine-side Pell coordinates, the
discrete `e^{−iθ} = cos θ − i sin θ`. The certificate is then the imaginary part of the product of the two analytic halves: it vanishes
exactly when that product is real, and the excess over the tie measures how close to real it is. In this picture the fold plane's square
class has a plain meaning: **the product is real to at least one full turn.** Which configurations get there? Exhaustively at level `64`,
exactly those with two quarter-turn pairs, sitting at the shallowest Pell tie their family allows, plus **one more relation one octave
finer**: an eighth-turn interlacing, either between the two pairs or between a free point and an octagon, on the correct side of the
pair's orientation. `[D]`

**The identity** `[P]` (claim 1). Let `Q^{(r)}` be the part of `Q` with exponents `≡ r mod 4`. `Q` is real, and complex conjugation `κ` sends
exponents `≡ 1` to `≡ 3 (mod 4)`, so `Q^{(3)} = κQ^{(1)}`. The quarter turn `σ` acts by `i` on `Q^{(1)}` and by `−i` on `Q^{(3)}`, so
`Q^{(1)} = (Q − iσQ)/2`, the rotation-weight-`1` projection of `Q` along the rotation pencil (§147). With `Π = Q₁^{(1)}Q̃₂^{(1)}`, exactly:

`G = 2i(Π − κΠ) = −4·Im Π`,   `G⁻ = Q̃₂σQ₁ − σQ̃₂Q₁ = 2i(Q̃₂^{(3)}Q₁^{(1)} − Q̃₂^{(1)}Q₁^{(3)})`.

The certificate is an imaginary part and the anti-certificate a cross term. Checked exactly at levels `64` and `128`. (This is the
two-channel split of §85 and the tangent addition of §48, now written through `κ` instead of `σ`.)

**Depths, and the square class as reality** `[P]`/`[T]` (claim 2). The two halves of a Pell coordinate tie and cancel by one fold-plane digit,
so `v(Q^{(1)}) = v(Q) − 2` and `v(Π) = w − 4` (tag corrected to [T] for this depth relation, asserted on `13` named rows in `o026kv`;
review M20). Hence

`excT = v(Π − κΠ) − v(Π) − 4`,   square class `⟺ v(Π − κΠ) ≥ v(Π) + n`.

This is the same split as §§65, 66 and 71 (it is an identity), read through `κ` instead of `σ`. The `4·odd` law appears as
`v(1 − κΠ/Π) ∈ {4} ∪ 8Z`. And `κΠ/Π` is a unit of the norm-one torus of `K/K⁺`, so **the excess over the tie is the distance of a unimodular
number from `1`**.

**The square class at level `64`, exhaustively** `[T]` (claim 3; scratch `census64.py`, all `11,440` seven-class sets at lift `0`).
- *Range.* The tie offset lies in `[−28, 32]` and `excT ≤ 84 = n + 20` (in agreement with the peer's census, §153 addendum).
- *Who.* The square class has `388` members, and all of them have at least two quarter-turn pairs. Each family reaches the square class
  only at its *minimal* tie offset, and in each family exactly one third of the minimal-offset sets are square.
- *(a) Two pairs, no octagon* (`3840` sets). Square `⟺` tie offset `−28 = −(n/2 − 4)` and the two pairs offset by `v₂ = 3` (`256` sets, `excT` `68` or
  `76`). At the same offset with `v₂ = 2`, all `512` sets sit at `excT = 52 = n − 12` exactly, the top of the ramified range.
- *(b) An octagon* `{c₀, c₀ + 16, c₀ + 32, c₀ + 48}` (two pairs, `640` sets). Square `⟺` all three of:
  - tie offset `4`;
  - the other three points occupy the three other residues `c₀ + 4, c₀ + 8, c₀ + 12 mod 16`;
  - the point at `c₀ + 8 + 16b` has `b` even, i.e. it sits eight clicks after the quarter-turn pair whose orientation bit (top bit of
    `k + k′ + 2`, §125) is `0`.

  That is `128` sets. Within them `excT` is `60` or `68`, by the parity of the `c₀ + 12` point and the octagon's class mod `8`. With `b` odd,
  `excT = 44`. A repeated residue gives `28`.
- *(c) Three pairs with an octagon.* The four orbit sets at offset `28` (`excT` `68, 68, 76, 84`), the §110 orbit.

**Level `128`** `[T]` (claim 4; scratch `oct128.py`, `300` octagon sets and `300` two-pair sets without an octagon, random lifts).
- The square class is rare: `4` and `2` of `300`.
- The no-octagon square rows have tie offset `−60 = −(n/2 − 4)`, as at `64`. At that offset, pairs offset by `v₂ = 2` sit exactly at
  `excT = n − 12 = 116` (`7` of `7`), as at `64`. With `v₂ ≥ 3` the class can be square (`124`, `132`) but need not be (`108`).
- The largest `excT` seen is `140 = n + 12` (an octagon, floor excess `144 = n + 16`). [X] (review, M20: superseded by M3 claim 4, `148 = n + 20`
  at `128`.)

**A negative** `[T]` (claim 5). *The square class is not torsion approximation.* One might expect each Pell coordinate's harmonic ratio
`Q^{(3)}/Q^{(1)}` (a unimodular number) to sit near a root of unity, with the two roots multiplying to `1`. For `[1, 5, 9, 17, 25, 49, 57]` (square,
`excT = 68`) each ratio is only `24` ticks from the nearest root of unity of its coset, while the product is `72` ticks from `1`. The
cancellation is between two non-torsion units, so Tate–Voloch-type statements about torsion points do not see it. The same holds across the
`120` seeds of M1 (scratch `torsion64.py`: square-class rows with torsion depths [X] `(24, 24)` → `(24, 24)`, `(40, 40)`, `(48, 48)`, `(56, 56)`, each below its row's `excT` (`60`–`76`), so the negative holds; review M20).

**Reading** `[D]`.
- *(ii) has a combinatorial answer at `64`.* The square class needs:
  - two quarter-turn pairs, a partial quarter-turn symmetry of the configuration, which is the fold plane's own involution;
  - a Pell tie as shallow as the family allows, `−(n/2 − 4)` without an octagon (the quarter-turn chord `n/2` minus the four ticks of a point);
  - one more relation an octave finer, an eighth-turn interlacing (`v₂ = 3`) on the right side of the orientation bit.

  So the square class is the place where the configuration is closest to being invariant under the fold plane's involution, two octaves
  deep. The orientation bit is the half-turn bit of the sum tree, so the rule reads both of §125's trees.
- *(iii) is small in the data.* Beyond the square threshold `n − 4` the excess over the tie climbs by at most `24` at `64` (`84 = n + 20`) and by
  `16` in the `128` samples (`140 = n + 12`). The root approximation of §§49, 77 is a short tail, not a second turn. [X] (review, M20:
  superseded by M3 claim 4, `148 = n + 20` at `128`, and by M5, `excT = 308 = n + 52` at `256` on a dilation tower, growing with the level.)
- *What a proof of (ii) would say.* "`κΠ/Π ≡ 1 mod 2` forces two quarter-turn pairs" is a statement about `Π` modulo one turn. That is the
  length-`2` Witt vector of the Pell coordinates: one turn above the characteristic-`2` model of the peer lane (§154), where `η = ξ` and the
  certificate model vanishes. The natural next step is to compute `Π mod 2Π` from the hook Schur functions of M1 and show that the reality
  condition is the two-pair condition.

The prize is not proved.

---

## M3. An antipodal pair is a perpendicular shear, a quarter-turn pair a near-shear; the square class is a seed's second-order regime at the shallowest Pell tie, and at level `128` it follows the same rule one octave up `[P]` / `[T]` / `[D]` harness `o026la`

**Intuition.** Put two antipodal points into a configuration. Their factor in the Pell algebra is `Y² − η² ≡ 2 − η² = h`, a plain scalar: the
hole factor of the point. Multiplying both Pell vectors by a scalar changes nothing about the angle between them. What the pair also does is
shift the elementary symmetric functions, and that adds a multiple of the first Pell vector to the second: a *shear*. The shear goes along
`h·q₁`, and because the quarter turn flips the sign of `h`, that direction is exactly perpendicular to `q₁` in the fold plane. So the inner
product, the certificate, does not feel it (§116's factorisation), while the cross product, the anti-certificate, is pushed by the hole norm.
Two antipodal pairs make the certificate vanish: in the fold plane the exact zero is a vector lying on the odd axis.

Now turn one point of each pair by a quarter turn. The pair's factor stops being a pure scalar: it picks up a `Y`-term half a turn smaller
(relatively). A seed is therefore an exact zero pushed off the odd axis by two half-turn-small perturbations. Its certificate is a
two-variable expansion whose zeroth order vanishes. The two first-order terms always tie (residue field `F₂`), and the square class is the
case where they cancel completely, so that the certificate sits at the second-order depth, **and** the Pell tie is at its shallowest. `[D]`

**The shear** `[P]` (claim 1). Adding `(x, −x)` changes `e₁, e₂, e₃` by `0, −η², −η²e₁`, and the Pell factor is the scalar `h = 2 − η²`. So, exactly,

`q₁(x, −x, r) = h·q₁(r)`,  `q̃₂(x, −x, r) = h·(q̃₂(r) + h·q₁(r))`,  `σh = −h`,

`G(x, −x, r) = −h²·G(r)`,  `G⁻(x, −x, r) = −h²·(G⁻(r) + 2h·N(q₁(r)))`.

Since `σh = −h`, `⟨q₁, hq₁⟩ = 0`: the shear is perpendicular to `q₁`. With two antipodal pairs on three points `G = 0` while `G⁻ ≠ 0`. Checked
exactly at level `64`.

**The near-shear** `[P]` (claim 2). For a quarter-turn pair `(x, ±ix)`,
`(Y − η)(Y − η(±ix)) ≡ (2 ± iηξ) − (η ± iξ)Y mod (Y² − 2)`, with `η ± iξ = (1 ± i)(x ∓ i/x)` of depth `n/2 + 2` and a scalar part of depth `4`, like `h`.
So a quarter-turn pair is an antipodal-type scalar plus a `Y`-term of relative depth `n/2 − 2`. Checked for every chiral `x` at levels `64` and `128`,
both orientations.

**The seed regime** `[T]` (claim 3; scratch `seedexp.py`). Method: the 2-D Laurent expansion of `G(a, −au, b, −bw, r)` in the two partners'
rotations (DFT over `u, w ∈ μ₁₆`), then the Hasse expansion at the exact zero `u = w = 1`, on `40` seeds at level `64`.
- The zeroth order vanishes.
- *The square class.* The two first-order terms tie and cancel down to the second-order depth: `[113, 97, 81, 9, 25, 57, 53]` has first-order
  depths `(196, 196)`, second order `212`, and `v(G) = 212`.
- *The same regime off the square class.* `[53, 5, 13, 121, 33, 25, 1]` has `(180, 180)`, second order `204`, `v(G) = 204`, but `excT = 28`.
- *What separates them* is the Pell tie `w = v(G) − n − excT`: `80` for the square row against `112`. The square class is the second-order
  regime *at the shallowest Pell tie*. A seed whose first order leads (`[41, 73, 25, 61, 1, 5, 97]`, `v(G) = 172`) is not square-class anywhere in the sample.

So the fold-plane accident is not a certificate that is unusually deep for its order. It is a certificate at its natural second-order depth
measured against Pell coordinates that stay shallow.

**The rule one octave up** `[T]` (claim 4; scratch `two128v.py`, `500` two-pair sets without an octagon at level `128`, pair offsets of
`v₂ = 3, 4`). At the minimal tie offset `−60 = −(n/2 − 4)`:
- pairs offset by `v₂ = 4 = log₂(n/8)` are square in `9` of `9` (`excT` `124, 140, 148`);
- `v₂ = 3` splits between `108 = n − 20` (`7`) and the square class (`132, 140`; `4`);
- `v₂ = 2` sits at `n − 12` (M2).

So the level-`64` rule "`v₂ = 3`" is "`v₂ = log₂(n/8)`": an interlacing of the two pairs at an eighth of the half-clock. [X] (review, M20:
overgeneralised; at `128`, rows with `v₂ = 3` also reach the square class (`132`, `140`; `4` of `11`), and M10 claim 3 states the `128` rule
as split digit `s ≥ 3`; `v₂ = log₂(n/8)` was square on `9` of `9` sampled rows only.) The largest `excT`
seen is `148 = n + 20`, equal to the level-`64` maximum `84 = n + 20`.

**Family maxima live in the square class** `[T]` (claim 5; scratch `census64.py`). At level `64` (lift `0`) the largest floor excess of each family
is attained in the square class: `48` (two pairs, no octagon; tied by one ramified row), `72` (octagon), `112` (the three-pair orbit). Hence
floor excess `≤` (family's minimal tie offset) `+` (largest `excT`), with equality on the orbit (`28 + 84`). Bounds (i) and (iii) of the
§153 addendum are one bound read in two coordinates.

**Reading** `[D]`.
- *A mechanism for (ii).* An antipodal pair is invisible to the certificate because it shears along the perpendicular. A quarter-turn pair
  is the same up to a half-turn-small `Y`-term, so the certificate of a two-pair seed starts at first order in the two `Y`-terms. Only if
  that order cancels completely does it start at second order, about a turn below the exact zero. That cancellation together with a
  shallow Pell tie is the square class.
- *Why the interlacing.* An interlacing at `v₂ = log₂(n/8)` is plausibly what makes the two first-order terms cancel completely. They are
  the gradients along the two pairs (§123), and when the pairs sit at an eighth of the half-clock the two gradients are related by an
  eighth-turn rotation of the configuration, the sibling map of §151. `[C]`
- *(iii) as a second-order statement.* Beyond the square threshold the excess is decided by the second-order terms `(Y_a², Y_aY_b, Y_b²)` and
  the next. The observed ceiling `n + 20` at both levels says the second-order form never cancels by more than `24` ticks. Bounding that is
  bounding the cancellation of a binary quadratic form in the two pairs' `Y`-terms: a finite question at each level, and the natural next
  step. `[C]` `[X]` (M5): the ceiling is not a constant. On the dilation tower of `[1, 5, 9, 17, 25, 49, 57]` the excess over the tie is
  `5n/4 − 12` (`n + 52` at level `256`), so the second-order cancellation grows with the level.

The prize is not proved.

---

## M4. The fold plane under dilation: the hypotenuse dilates rigidly, the angle doubles except on octagons and the square class, and the deepest accidents of a level do not propagate `[T]` / `[D]` harness `o026lb`

**Intuition.** The dilation `k ↦ 2k − 1` (the unfold of §107, the fractional row `1/2` of §129) takes a configuration one level up. Concretely it
is the same configuration turned by a primitive `4n`-th root of unity. Under it each Pell coordinate behaves like a polynomial along its
rotation pencil with all of its zeros in generic position: the depth doubles and loses two ticks per zero. The hypotenuse of the fold-plane
triangle is the product of the two Pell coordinates, so it inherits an exact law. The angle is the certificate against the hypotenuse, and it
inherits the certificate's dilation law, which has exceptions. So in the fold plane the dilation is rigid on the hypotenuse, and every
exception sits in the angle. `[D]`

**The Pell coordinates dilate by their full degree** `[T]` (claim 1; scratch `dilpell.py`, `250` random lift-`0` class sets, `64 → 128`; review M20: the sample's random seed was not recorded, and seed `1` gives the same laws with `24` `q₁` exceptions and the certificate law on `234` of `250`).
- `v(q̃₂) ↦ 2v(q̃₂) − (2N + 4)` on all `250`.
- `v(q₁) ↦ 2v(q₁) − 2N` on all `220` tie cases. The exceptions, `2v(q₁) − (2N − 4)` (two escaped zeros), occur only without a tie (`excT = 0`,
  `19` of `30`).

So in the tie case the Pell tie dilates exactly, `w ↦ 2w − 4N − 4`, and

`tie offset ↦ 2·(tie offset) − 4`.

**The tie offset is therefore not bounded by a constant across levels:** `−28` at `64` maps to `−60` at `128` (the minimum observed there,
M2–M3), and `+32` maps to `+60`. Bound (i) of the §153 addendum can only hold at birth, like lemma (S), with the induction over digits carrying
it up.

**The certificate's law fails exactly on octagons and the square class** `[T]` (claim 2). The dilation law `v(G) ↦ 2v(G) − 4N` (§107) holds on
`229` of the `250` sets. It fails on `21`, every one of them with an octagon or in the square class: `13` at `−4N + 8`, `5` at `−4N − 16`, `1` at `−4N − 32`
and `2` at `−4N − 48`. Off those, `excT ↦ 2·excT + 4`.

The square class does not double. Named rows (level `64 → 128`, (tie offset, `excT`)):
- *The octagon square rows leave the square class:* `(4, 68)` and `(4, 60)` both go to `(4, 92)`, and `92 < 128 − 4`.
- *The three-pair orbit collapses:* `(28, 84) → (52, 44)`, certificate law `−156` (that is `−4N − 128` in claim 2's notation; review M20), floor excess `112 → 96` instead of `224`.
- *The no-octagon square class carries over:* `(−28, 68) → (−60, 148)`, with `148 = n + 20` the largest `excT` seen at `128`, and
  `(−28, 76) → (−60, 140)`.
- *The ramified maximum moves down a step:* `(−28, 52) → (−60, 108)`, the `n − 20` of M3's `v₂ = 3` rows.

**Reading** `[D]`.
- *The induction over digits, in the fold plane.* The hypotenuse is a product, and products dilate by their degree. So everything rigid in
  the problem (the floor, the Pell tie, the generic angle) doubles under the unfold. A bound must then be proved where new structure is born:
  at the seed's birth level, where the newborn two-pair configurations of `n − 12` (M2) and the no-octagon square class of `n + 4`, `n + 12`
  appear.
- *The deepest accidents are level-local.* The octagon's square class and the §110 orbit do not survive dilation. What survives is the
  no-octagon square class, whose `excT` grows by at most `2·excT + 12` and stays at [X] `n + 20` at both levels → `n + 12` at `64` (`76`; `84 = n + 20` is the
  three-pair orbit) and `n + 20` at `128` (review, M20).

  So a uniform statement plausibly needs only the newborn seeds at each level plus the one dilating square family. The census pattern says
  that family's `excT − n` is `+4, +12` at birth and `+20` after one dilation. Whether it keeps growing along a dilation tower is the decisive
  question for (iii) and the next computation (level `256` on the tower of `[1, 5, 9, 17, 25, 49, 57]`). `[C]` (Answered in M5: it keeps growing,
  `excT = 5n/4 − 12`; review M20.)

The prize is not proved.

---

## M5. Dilation towers at `64`, `128`, `256`: the no-octagon square class grows as `5n/4 − 12` over the tie, the octagon and the orbit heal once and then double, and every seed tower reaches about `3n/4` over the floor `[T]` / `[C]` / `[X]` harness `o026lc`

**The question of M4, answered** `[T]` (claim 1). Does the no-octagon square class keep its excess over the tie at `n + 20`? No. Along the
tower of `[1, 5, 9, 17, 25, 49, 57]` (`k ↦ 2k − 1` per level), (tie offset, `excT`) runs

`(−28, 68) → (−60, 148) → (−124, 308)`   at `n = 64, 128, 256`,

that is, tie offset `−(n/2 − 4)`, `excT = 5n/4 − 12`, floor excess `3n/4 − 8`. At each step the certificate gains `8` ticks over its dilation
law (`excT ↦ 2·excT + 12`), so the excess over the tie is linear with slope `5/4`. **Bound (iii) is not "one turn plus a constant"; it is linear
in the level, like every other piece.** (tag corrected to [T] for the refutation of `excT ≤ n + 20` at `256` and [C] for the
linear law beyond `256`, one tower at three levels; review M20) `[X]` on M3's reading that the second-order form never cancels by more than `24` ticks. The floor
excess `3n/4 − 8` is the framework's `3n/4` seven-point family (§§103, 146) seen in the fold plane.
- The other no-octagon square row, `[1, 5, 13, 21, 29, 37, 45]`: `(−28, 76) → (−60, 140) → (−124, 284)`, generic doubling after birth.
- The ramified-maximum row, `[1, 5, 9, 17, 33, 37, 53]`: `(−28, 52) → (−60, 108) → (−124, 220)`.

**Octagons and the orbit heal once** `[T]` (claim 2).
- `[1, 5, 9, 17, 29, 33, 49]`: `(4, 68) → (4, 92) → (4, 188)`.
- The orbit `[5, 9, 21, 29, 37, 41, 53]`: `(28, 84) → (52, 44) → (100, 92)`.

Floor excess `72 → 96 → 192` and `112 → 96 → 192`. The octagon's extra depth is a native-level effect (§104's "the cap is a native-level
effect"). After one dilation the tower is generic and doubles. A generic tower doubles throughout: `[1, 13, 41, 57, 85, 101, 117]`
`(−20, 20) → (−44, 44) → (−92, 92)`, floor excess `0`.

**What the towers say in the fold plane** `[D]`.
- *Every seed tower reaches about `3n/4` over the floor at `256`* (`184`, `192`, `192`), whatever its birth. [X] (review, M20: false by
  claim 1's own towers: `[1, 5, 13, 21, 29, 37, 45]` reaches `160 = 5n/8` and `[1, 5, 9, 17, 33, 37, 53]` reaches `96 = 3n/8` at `256`; only the
  three deepest towers reach about `3n/4`. The same holds for the section title.)
- *The square class survives only on the no-octagon tower*, where the Pell tie stays at its minimum `−(n/2 − 4)` and the angle grows as
  `5n/4 − 12`. The two coordinates of the fold-plane split diverge linearly in opposite directions while their sum stays `3n/4 − 8`. So
  neither half can be bounded separately by anything better than a multiple of `n`. The right fold-plane statement of the core is a bound on
  the sum, the floor excess, and its natural size along towers is `3n/4`.
- *The Pell dilation laws of M4 as a pencil statement* `[C]`. Along its rotation pencil a Pell coordinate of formal degree `D` (`N` for `q₁`,
  `N + 2` for `q̃₂`) is `t^{−D}R(t²)`. The dilation evaluates `R` one level up, at a point one tick from `s = 1`. So
  `v(q(dil)) = 2v(q) − 2D` holds exactly when all `D` zeros of `R` sit at the generic closeness `2` from `s = 1`, the top coefficient being a
  Schur function of the points themselves. The `q₁` exceptions (`−2N + 4`, only without a tie) would be two escaped zeros, as for the certificate's
  residue `s(s + 1)⁵` in §147. A proof would be the Pell analogue of the peer's `λ = 4N` (§§147, 148).

The prize is not proved.

---

## M6. Binary trigonometry in the fold plane: every pair is a half-angle split of its centre, a quarter-turn pair is the hole split, the orientation bit is a digit of the centre, fold and dilation are the two binary shifts, and the towers are half-angle depths `[P]` / `[T]` / `[D]` harness `o026ld`

*Binary trigonometry here means the trigonometry of the `2`-power angles: nested radicals `2cos θ = ε₀√(2 + ε₁√(2 + ⋯ + ε_{M−2}√2))` with
Gray-code signs, Viète's product, the half- and double-angle formulas, and the nested-radical basis (discussion note H13.2, §22). This
section uses it on the objects of M1–M5.*

**Intuition.** In binary trigonometry a configuration is a binary tree of angles. Two points are a centre split by a half-angle. The
half-angle's cosine carries how early they separate in binary (the pair energy), and the centre's cosine carries their sum. The fold
doubles every angle, which strips the outermost radical. The dilation inserts the same innermost radical under every point. The hole `√2` is
the innermost radical itself, so the Pell coordinates, which read the polygon at `±√2`, read it at the bottom of every point's tower. A
quarter-turn pair is the special split whose half-angle *is* the hole angle `π/4`. Its two hole values are the centre's cosine times two
half-angle squares, so modulo squares the pair is invisible one level up. `[D]`

**Every pair is a split** `[P]` (claim 1). For chiral `k_a, k_b` put `c = (k_a + k_b)/2` and `a = (k_b − k_a)/2` (both integers), with centre cosine
`C = 2cos φ` and half-angle cosine `2cos α`. Then

`e₁ = C·2cos α`,  `e₂ = C² − 2 + 2cos 2α`,  `(Y − η_a)(Y − η_b) ≡ (C² + 2cos 2α) − C·2cos α·Y mod (Y² − 2)`.

These are prosthaphaeresis and its product companion. `v(2cos α) = 2^{v₂(k_b − k_a)}` is the pair energy (the difference tree of §125) and
`v(C) = 2` (the sum tree's base). Antipodal pairs (`α = π/2`, `2cos α = 0`) are pure scalars, M3's perpendicular shear.

**A quarter-turn pair is the hole split** `[P]` (claim 2). With `C` the cosine of its centre (the short-arc midpoint, `α = π/4`):

`e₁ = √2·C`,  `e₂ = C² − 2`,  Pell factor `C(C − √2Y)`.

Two quarter-turn pairs give the closed form `C_aC_b·[(C_aC_b + 4) − √2(C_a + C_b)Y] = 2C_aC_b·(Y − C_a/√2)(Y − C_b/√2) mod (Y² − 2)`.
- *In the Pell algebra* each pair acts as one virtual point of cosine `C/√2 = √2 cos φ`.
- *Its elementary symmetric data* are twice that: `e₁ = √2C = 2·(C/√2)`.

So a seed is not a five-point object in disguise; the two descriptions differ by the factor `2`, one turn.
- *The hole values* are `W_± = C(C ∓ 2)`. By the half-angle formulas, `C − 2 = (y − 1/y)²` and `C + 2 = (y + 1/y)²` with `y = ζ_{4n}^{centre}`
  the half-angle point. So **a quarter-turn pair's hole ratio `W₋/W₊` is a perfect square one level up**, `−cot²(φ/2)`: the mod-squares shadow
  of a pair is trivial in the half-angle field.

Checked on `100` random clusters at level `64`, both orientations of each pair, and the half-angle squares in `Z[ζ₂₅₆]`.

**The orientation bit is a digit of the centre** `[P]` (claim 3). §125's orientation of a quarter-turn pair (top bit of `k + k′ + 2 mod 2n`) is bit
`M − 1` of `(centre + 1) mod n`: whether the centre, one click on, lies in the second quarter modulo `π`, i.e. `sin 2(θ_c + π/n) < 0`. Lifting one
point of the pair moves the centre to the other bisector and flips the bit. M2's octagon rule therefore reads in centres:
- in an octagon each pair's centre is a point of the other pair (`c₀ + 16` and `c₀ + 32`);
- the square class needs the free point at an edge midpoint of the octagon, on the side of the pair whose doubled centre has positive sine.

**Fold and dilation are the two binary shifts** `[P]` (claim 4).
- *The fold* `2cos 2θ = (2cos θ)² − 2` strips the outermost radical, the top Gray layer.
- *The dilation* `k ↦ 2k − 1` inserts a `0` at bit `2`: bits `≥ 2` move up one and bits `0, 1` stay `1, 0`. In radicals, every dilated point gets
  the same innermost layer (the hole label of class `1 mod 8`) and the old layers move one level out.

So a dilated configuration is bottom-aligned, and a newborn is a configuration that uses both hole labels, both classes mod `8` (the seeds of
§108). [X] (review, M20: conflates definitions; a newborn, a configuration with a quarter-turn pair (§108), needs both hole labels, but using
both is not sufficient, since lifts do too, and seeds are a proper subclass of newborns.) This is why M4's dilation laws are rigid: dilation adds no new information at the bottom, where the hole reads the polygon.

**The towers are half-angle depths** `[T]` (claim 5; data of M5). `v(2cos(π/2^j)) = n/2^{j−1}` for `j ≥ 2`. Along the no-octagon square tower:
- tie offset `= −v(2cos π/4) + 4`;
- `excT = 2v(2cos π/4) + 2v(2cos π/16) − 12`;
- floor excess `= v(2cos π/4) + 2v(2cos π/16) − 8`.

After healing, the octagon and orbit towers have floor excess `v(2cos π/4) + v(2cos π/8) = 3n/4`. Every quantity that scales is the depth of
one of the special half-angle cosines of the configuration: the quarter-turn split `π/4`, the octagon `π/8`, the interlacing `π/16` (tag
corrected to [D] for this identification, review M20: the formulas are linear fits through three levels, and any linear function of `n` is a
combination of `n/2, n/4, n/8`; the fits stay [T]). The constants `−12, −8, 0` are the only data that do not scale. Checked at `64, 128, 256`.

**The binary ladder** `[T]` (scratch `ladder.py`, level `128`). Split one centre `y` by `π/4, π/8, π/16` at a fixed five-point rest. In most rows
`v(G₇) = v(G₅(rest)) + 8`, the value of `−h²G₅(rest)` (§116). Every binary split acts on the certificate like an antipodal pair to leading
order, and the deviations (`−8, +16, +24` in `6` rows) are the rows where the split's half-angle term reaches the leading digit. `[X]` (imprecise count): in `11` of the `17` splits computed (`6` centres, `j = 2 … 5`) `v(G₇) = v(G₅(rest)) + 8`; the
other six differ from that value by `−16, −8, −8, +8, +16, +16`, five of them at the finest split `π/32`.

**Reading** `[D]`.
- *What binary trigonometry adds.* The configuration is a binary tree. Every node is a centre with a half-angle split, and every 2-adic
  quantity seen in M1–M5 is a sum of half-angle depths plus a constant: the pair energies (`2cos α`), the sum tree (`C`), the floor, the tie
  offset, the excess over the tie along towers. The hole is the bottom radical. A quarter-turn pair is the split whose half-angle equals
  the hole angle, and that coincidence is what lets it pass through the Pell algebra as a single virtual point.
- *For (ii).* A quarter-turn pair's hole ratio is a square one level up. Two pairs therefore leave the configuration's hole data unchanged
  modulo squares, and the square class (M2: exactly two pairs plus one finer interlacing) is the case where the remaining hole data also
  close up. Making "close up" precise, as a statement about the virtual points `C_a/√2, C_b/√2` and the rest at the level of the half-angle
  field, is the binary-trigonometric form of (ii). `[C]`
- *For the towers.* The constants `−12, −8` are where a proof would have to land. Everything else is a half-angle depth, fixed by the
  configuration's binary tree and doubled by every dilation.

The prize is not proved.

---

## M7. The square class sits inside the square-wave equality set: every square-class set has a top quad with skeleton `W − 4`, and inside that set the minimal tie offset decides `[T]` / `[D]` harness `o026lf`

*A cross-check proposed by the peer lane of §§152–158: §156's square-wave law bounds the skeleton by `W − 4`, where `W` is the largest order of a
pair or a quad of the class set (`W_tree` of `o026kt`). Its equality case, a top quad (two quarter-turn pairs at cross distance `≥ 3`, `W = 40` or
`48` at level `64`), is where §158's dilation `+4` and `skeleton ≡ 4 mod 8` live. The peer predicted the square class to be inside it.*

**The test** `[T]` (claim 1; scratch `census64.py` + `topquad.py`, all `11,440` class sets at level `64`, lift `0`).
- *Every square-class set is a top quad at equality.* All `388` square-class sets have `W ∈ {40, 48}` and skeleton `= W − 4` (`36` or `44`,
  `≡ 4 mod 8`).
- *The inclusion is proper.* The equality set has `960` members (`512` at `W = 40`, `448` at `W = 48`). Inside it the tie offset decides:

| `W`, skeleton | square class (tie offset, `excT`) | ramified (tie offset, `excT`) |
|---|---|---|
| `40`, `36` (no octagon) | `(−28, 68)`, `(−28, 76)`: `256` | `(20, 20)`, `(20, 28)`: `256` |
| `48`, `44` (octagon) | `(4, 60)`, `(4, 68)`: `128`; orbit `(28, 68 … 84)`: `4` | `(4, 44)`: `128`; `(12, 36 … 52)`: `128`; three pairs `(28, 20 … 52)`: `60` |

- *Off equality.* Top-quad sets below equality (skeleton `16, 24, 32`) have `excT ≤ 28`. The no-octagon rows of M2 at `excT = n − 12` have `W = 36`:
  they are not top quads.

**Reading** `[D]` (claim 2). The fold-plane square class (the Hensel regime of §§49, 65, 71) is the square-wave equality set cut by the
minimal tie offset of its family. The two lanes see the two halves of one condition:
- the skeleton side (characteristic `2`, square waves) sees the top quad, i.e. the cheapest committees cancel as far as the quad allows;
- the Pell side sees whether the Pell tie sits at its floor, `−(n/2 − 4)` without an octagon, `4` with one.

When both happen, the certificate is at its second-order depth against Pell coordinates at their shallowest (M3), and the excess over the
tie passes one turn. In binary trigonometry (M6): a top quad is two hole splits whose centres are an eighth turn (`W = 48`, the octagon) or a
sixteenth turn (`W = 40`) apart, and the tie offset decides on which side of the hole the remaining points pull the Pell coordinates.

The prize is not proved.

---

## M8. The rectangle in the rotating rectangle: the Klein rectangle and its quarter turn, the Tusi couple, the quarter-turn Lagrange resolvents of `Q(ζ_{2n})/Q(ζ_{n/2})`, and why the circle of the illusion is the fold `[P]` / `[D]` harness `o026lg`

*The user's picture: a rectangle drawn inside a rectangle that turns by quarter turns; moving each rectangle up and down with a phase gives
the visual impression of a circle. Is it a subfield / cyclotomic structure? Yes, exactly, and the circle is the fold.*

**Intuition.** Draw a point `x` of the configuration together with its mirror `1/x` and their antipodes: four vertices of a rectangle centred
at `0`, half-width the cosine `η`, half-height the sine `ξ`. That is the point's Klein class (§96). The quarter turn of the problem moves it to
the rectangle rotated by `90°`, the sine rectangle, and together they are the eight-point orbit of the square's symmetry group. Now let
each vertex move up and down along its own line with its own phase. One line motion is two counter-rotating circles added together (the
Tusi couple), so the eye sees a circle rolling inside the big one. The points seen on that rolling circle are the configuration folded once,
`x ↦ x²`. Quarter-turned rectangles weighted by phases `1, i, −1, −i` are the Lagrange resolvents of the cyclic quartic extension cut out by
the quarter turn: they turn the up-and-down motion back into pure circles. The certificate is the up-and-down mode of the product of two
such circles, and the anti-certificate is the still mode. `[D]`

**The Klein rectangle and its quarter turn** `[P]` (claim 1). For a chiral `x` the Klein class is the rectangle `{±x, ±1/x}`. The quarter turn
`σ = σ_{1+n/2}` sends `x ↦ ix` but `1/x ↦ −i/x`: the two families of vertices counter-rotate, and the rectangle as a set turns by `90°`.
- On the coordinates: `σ(η) = iξ` and `σ(iξ) = −η`, so the width becomes the height. This is §153's "the sines are the Galois image of the cosines".
- The rectangle and its quarter turn are the `D₄`-orbit of §96.

**The Tusi couple and the resolvents** `[P]` (claim 2). Under the rigid rotation `x ↦ xt`, `η(xt) = xt + (xt)^{−1}`: the line motion of a vertex
is the sum of two counter-rotating circles. Put `R_r(f) = ¼Σ_j i^{−rj}σ^j(f)` (four quarter-turned copies, each with phase `i^{−rj}`). Then
`R₁(η) = x`, `R₃(η) = 1/x` and `R₀(η) = R₂(η) = 0`: the phased quarter turns recover the circles. Since `σ(ζ^e) = i^eζ^e`, in general
`R_r(f) = f^{(r)}`, the exponents `≡ r mod 4`, and

`Q(ζ_{2n}) = K ⊕ ζK ⊕ ζ²K ⊕ ζ³K`,  `K = Q(ζ_{n/2})` the field fixed by the quarter turn, `σ` acting by `1, i, −1, −i`.

This is the Kummer decomposition of the cyclic quartic extension `Q(ζ_{2n})/K` ("two rungs down", §§25, 47). Under `σ`:
- the weights `1, 3` move on circles (multiplied by `±i`);
- the weight `2` moves up and down (multiplied by `−1`);
- the weight `0` stands still.

The fold plane `L = Q(ζ_n) = K ⊕ ζ²K` is the even part. M2's harmonic halves are `R₁` and `R₃`.

**Certificate and anti-certificate as the two even modes of one product** `[P]` (claim 3). The Pell coordinates are pure circles (weights `1`
and `3` only). The product `A = Q̃₂·σ(Q₁)`, the fold-plane vector up to a root of unity, has weights `0` and `2` only, and exactly

`G = A − σA = 2R₂(A)`  (up and down),   `G⁻ = A + σA = 2R₀(A) ∈ K`  (still).

**The certificate is the up-and-down mode of the product of two circles, and the anti-certificate is its still mode.** Under the rotation pencil
(§147) a weight-`r` object has windings `≡ r mod 4`, which is why the certificate's pencil has degrees `≡ 2 mod 4`. Checked at levels `64` and `128`.

**The circle of the illusion is the fold** `[P]` (claim 4). A point oscillating along the line of `x` with phase `θ` sits at
`x·cos(t − θ) = (s + x²/s)/2` (`s = e^{it}`). Exactly in the cyclotomic ring:

`x·η(s/x) = s + x²·s^{−1}`.

So every oscillating point lies on the circle of half radius around `s/2` (Tusi), at the position of its folded point `x²`, carried backwards
by `s^{−1}`.
- *Antipodal points* (one line, phases `π` apart) give the same moving point: the kernel of the fold.
- *A quarter-turn pair* (perpendicular lines, phases `π/2` apart) lands at opposite ends of a diameter: an antipodal pair one fold down. This is
  exactly how seeds die under the fold (§132).
- *The rectangle and its quarter turn* (eight points) fold to the four points `{±x², ±x^{−2}}`, the Klein rectangle one rung down.

Checked exactly at level `64` for every chiral `x` and every clock position `s`.

**Reading** `[D]`.
- *The tower in the picture.* The picture is the three rungs of the problem: `Q(ζ_{2n})` (the points), `L = Q(ζ_n)` (the fold plane, the
  half-turn quotient) and `K = Q(ζ_{n/2})` (fixed by the quarter turn). The rotating rectangles are the `σ`-orbit, and the phases are the
  characters of `Gal(Q(ζ_{2n})/K) ≅ Z/4`.
- *The circle you see is the next rung down.* The illusion folds the configuration, so the accident of a level (a quarter-turn pair, an
  octagon) is visible in it as a diametral pair (an octagon as a square) on the rolling circle. This is the same statement as "seeds are
  square roots of exact zeros" (§§116, 132) and as M6's "a quarter-turn pair is the hole split".
- *Which subfield.* The rectangle is fixed by the reflection `κ` and the half turn: its invariants live in the real subfield of the fold
  plane. The quarter turn generates the cyclic quartic over `K`. The certificate lives in `ζ²K`, the up-and-down eigenline, and the
  anti-certificate in `K` itself.

The prize is not proved.

---

## M9. The figure in the centre: the quarter turns of a point's rectangle cut out a square set by the hole factor, and the quarter turn of the configuration polygon is its mirror in the hole diagonal `[P]` / `[T]` / `[D]` harness `o026lh`

*The user's question after M8: what is the rectangle or polygon created in the centre by the quarter turns of the configuration's rectangle or
polygon?*

**One point** `[P]` (claim 1). The Klein rectangle of `x = e^{iθ}` has corners `(±cos θ, ±sin θ)` and its quarter turn has `(±sin θ, ±cos θ)`.
- *Inside:* they overlap in a square of half-side `m = min(|cos θ|, |sin θ|)`, its corners on the diagonals, the hole directions `ζ₈^{odd}`.
- *Outside:* they span a square of half-side `M = max(|cos θ|, |sin θ|)`.

With the hole factor `h = 2 − η² = −2cos 2θ`:

`(2m)² = 2 − |h|`,  `(2M)² = 2 + |h|`,  `(2 − |h|)(2 + |h|) = (2 sin 2θ)² = (area of the rectangle)²`.

Exactly in the cyclotomic ring, `η² = 2 + η(x²)` and `ξ² = η(x²) − 2`. The constant `2` is the still mode (weight `0` in M8's resolvents: the
circle, `cos² + sin² = 1`) and `η(x²) = −h` is the up-and-down mode (weight `2`: the folded cosine). **The central square is the still part
minus the size of the up-and-down part**, and the outer square is their sum.
- `h = 0` means `x` sits at a hole: the rectangle is a square and equals its own quarter turn. This is the collapsed diagonal of §126, where
  the certificate is archimedeanly largest.
- `|h| = 2` means `x` sits on an axis: the central square shrinks to a point.
- `h` is exactly the scalar an antipodal pair contributes (M3, §116).

**The configuration** `[P]` (claim 2). Take the Klein hull `P = conv{±x_i^{±1}}`, the polygon of all the points' rectangles. It is symmetric
under conjugation and the half turn, so its quarter turn equals its mirror image across the hole diagonal `y = x` (`iz̄` for `z ∈ P`). So
**the central figure `P ∩ iP` is the largest sub-polygon of the configuration symmetric under the diagonal flip `tan ↔ cot`**. That is the
element of the square's symmetry group (§96) that the fold plane refuses as an isometry and realises only as a similarity through `κ`.
- *Its vertices* are crossings of an edge `pq` of `P` with a quarter-turned edge `(ic)(id)`:

  `z = (i·pq(c + d) + cd(p + q))/(pq + cd)`.
- *How nearly parallel the two edges are* is read 2-adically on the sum tree: `v(pq + cd) = 2^{v₂(k_c + k_d − k_p − k_q + n)}`.

**Examples** `[T]` (claim 3; level `64`, floating point; tag corrected to [M], floating point, review M20). The central figure of the `28`-vertex Klein hull is:
- a `36`-gon for a generic set;
- a `16`-gon for the square-class seed `[1, 5, 9, 17, 25, 49, 57]`;
- a `24`-gon for the octagon set.

In each case it covers `98`–`99%` of the hull's area, and its reach along the axes is the hull's `min(width, height)`. For one point it is the
square of claim 1. Its reach along the diagonals is *not* the hull's in general (`0.982` against `0.989` for the generic set).

**Reading** `[D]`.
- *What the central figure is.* Archimedeanly a configuration is almost symmetric under the diagonal flip: the central figure is nearly the
  whole hull. The asymmetry sits in thin slivers whose vertices are edge crossings governed by the sum tree.
- *Where it meets the certificate.* For one point, the central square is fixed by the hole factor `h`, the folded cosine. That is the same
  quantity that factors out of the certificate when the point's antipode is added (§116) and that M8 calls the up-and-down mode. So the
  figure in the centre is the visible, archimedean shadow of the hole factor. The 2-adic question of the core, how deep the certificate can
  be, lives in that same factor (two hole factors kill the certificate: two antipodal pairs).

The prize is not proved.

---

## M10. The tiling in binary: a tile is the exponent with its top two digits forgotten, the tiles form a binary tree, and the square class is a rule on the tile word, with one carry for the octagon `[P]` / `[T]` / `[D]` harness `o026lj`

*The user's request after M9 ("so it tiles the disk?") and its follow-up: study the tiling in binary.*

**Intuition.** Write a point's exponent `k` in binary.
- Forgetting the top digit (the antipode) gives its class, the Klein rectangle.
- Forgetting the top two digits gives its tile: the rectangle together with its quarter turn.

So the clock is tiled by the tiles exactly, and the tiles are the leaves of a binary tree on the remaining digits. In nested radicals a tile
forgets the two outermost signs: it is one value of `2cos 4θ`, the point folded twice. The two classes inside a tile are the deepest siblings
of the tree, 2-adically as close as two classes can be, while archimedeanly a quarter turn apart. A configuration is a word over the tiles:
each tile empty, half or full. The deep accidents are rules on that word. `[D]`

**The dictionary** `[P]` (claim 1). With `t = k mod n/2` (digits `2 … M − 2`):
- *Tiles.* All eight points of a tile (quarter turns and mirror) share `η(x⁴) = 2cos 4θ`, and different tiles have different values: `n/8`
  tiles.
- *Distances.* The two classes of a tile differ in digit `M − 1` only (pair energy `n/2`). Tiles first differing at digit `s` carry pair
  energy `2^s`.
- *The fold* `k ↦ 2k` shifts the digits up. A full tile (a quarter-turn pair) becomes an antipodal pair, §116's factor, and two full tiles
  become an exact zero.
- *The disk.* The tiles' central squares (M9) are nested frames ordered by the distance `d = |t − n/4|` in clicks to the hole: half-side
  `sin(π/4 − πd/n)`, one odd `d` per tile. These archimedean frames are invisible 2-adically, where every tile has the same hole factor.

Checked at levels `32, 64, 128`.

**Level `64`: the square class as a rule on the tile word** `[T]` (claim 2; scratch `census64.py` + `tilebin.py`, `tilebin2.py`, exhaustive at
lift `0`). With two full tiles splitting at digit `s`, and the three half tiles recorded by their split digits from the full tiles, the tie
offset is a function of the word in most cells (for `s = 2` the offsets `−4, −12, −20, −28` are read off directly). The square class:
- *No octagon (`s = 3`).* Square `⟺` both sibling tiles (digit-`4` partners) of the full tiles are half, and the last point lies in the other
  half of the tree (split digit `2`). That is `256` of the `3840` two-pair sets, no exception; their tie offset is `−28`. The same full tiles with
  all three points in the other half have offset `+20` and are ramified. This is M7's split of the equality set, now in binary.
  **It is a pure tree statement: only XOR of digits enters.**
- *Octagon (`s = 4`, sibling full tiles).* Square `⟺` the two points in the other half differ in digit `3`, and the point in the cousin subtree
  sits at `+n/8` clicks (not `−n/8`) from the orientation-`0` tile, i.e. its digit `4` equals digit `3` of that tile. That is `128` of `128`;
  the other orientation is ramified at offset `4`. **This one needs a carry from digit `3` into digit `4`**: it is the §129 window of two
  adjacent digits, and the orientation bit of M6 is what makes `+n/8` and `−n/8` differ.

**Level `128`** `[T]` (claim 3; scratch samples `two128v.py`, `oct128.py`).
- *The no-octagon rule generalises* to "full tiles split at digit `s ≥ 3`, both digit-`5` siblings half, last point outside the split
  subtree". All `15` sampled sets of that shape are square (offset `−(n/2 − 4)`), covering `15` of the `16` sampled no-octagon square rows (tag corrected
  to [M], a sample, review M20).
- *The exception* is `[113, 177, 129, 193, 105, 77, 197]` (split digit `4`, offset `+4`, `excT = 132`). It carries the level-`64` octagon family's
  tile pattern without an octagon.
- *The octagon carry rule* is claimed at level `64`, lift `0` only. With random lifts at `128` it is not even necessary, and the lift-dependent
  part is the §131 handedness cascade (peer: handedness bit plus an eighth-turn digit of the free points).

**Reading** `[D]`.
- *The tiling, in one sentence.* In binary the tiling is "forget the top two digits". Its tree is the 2-adic geometry of the problem. The
  disk's nested frames are the archimedean shadow, ordered by distance to the hole.
- *Accidents in binary.*
  - Full tiles are the only source of deep accidents: they are the deepest siblings, and they fold onto antipodal pairs.
  - The square class needs two full tiles plus a prescribed occupancy of the neighbouring tiles. Without an octagon that is a pure XOR (tree)
    condition. With an octagon it needs one carry, the orientation.
  - So the accidents are a digit-window phenomenon: one or two adjacent digits above the full tiles decide.

The prize is not proved.

---

## M11. The tile tree as a 2-adic adder: building the tree bottom-up, sibling energies are added (the cross term is the carry of the counts) and leading digits are XOR'ed; the parity law is the root bit, and every cancellation is born at the bottom two digits `[P]` / `[T]` / `[D]` harness `o026lk`

*The user's question: in the induction/recursion of the tiling as a binary tree, are sibling digits added or XOR'ed into the next level as we
build the tree? Answer: both, and the two are exactly the two halves of binary addition. Depths add; leading bits XOR; when two leading bits
cancel (`1 ⊕ 1 = 0`) a carry is born and climbs the tree. The excess of a certificate is how far it climbs.*

**The recursion** `[P]` (claim 1). Order the chiral classes by a binary tree: the root splits at digit `2` (class mod `8`), and the deepest split,
digit `M − 1`, separates the two classes of a tile (M10). A pair of points separates at exactly one node, its first different digit `s`, and pays
`2^s`. So for a node `v` with children `l, r` and committee size `m`:

`E(v, m) = min_j [E(l, j) + E(r, m − j) + 2^s·j(m − j)]`,  `N(v, m) = Σ_{minimising j} N(l, j)·N(r, m − j)`,

and `E(root, 5) = E_min`, `N(root, 5)` is the number of cheapest committees.
- *Energies combine by min-plus:* sibling depths are **added**.
- *Counts combine by convolution, and modulo `2` by XOR of ANDs:* sibling leading bits are **XOR'ed**. This is Lucas's rule, restricted to the
  cheapest splits.

Checked against brute force on all `11,440` seven-point sets at level `64` (scratch `treeadd.py`; `200` in the harness).

**The cross term is a carry** `[P]` (claim 2). `j_l·j_r = ((j_l + j_r)² − j_l² − j_r²)/2`, and `j_l j_r mod 2` is the AND of the two counts' lowest
bits: the carry bit of adding the children's counts. So **the energy is the sum over the tree of the carries of the counts, each placed at its
split digit `2^s`**. [X] (review, M20: false; `j_l·j_r` is the number of cross pairs, not a carry count: `j = 1`, `m − j = 4` gives `4` with no
carry in `1 + 4`. Only `j_l j_r mod 2 =` AND of the low bits holds; the next sentence and the title's "the cross term is the carry of the
counts" fall with it.) The floor is a carry count, which is why it is called the energy and why it is additive over the tree (the laminar form
of §152).

**The parity law is the root bit** `[T]` (claim 3). On all `11,440` sets at level `64` (lift `0`), floor excess `0 ⟺ N(root, 5)` odd: `3,584` odd, all
at excess `0`; `7,856` even, all at excess `> 0`. The leading bit computed by XOR up the tree decides whether there is an accident at all.

**Where the cancellation is born** `[T]` (claim 4; scratch `treebirth.py`). Descend from the root along the cheapest splits to the first node where
two or more tied odd options XOR to `0`. It is always one of the bottom two digits:
- **digit `M − 1` (inside a full tile):** the tile's two classes are interchangeable for the cheapest committees, `1 ⊕ 1 = 0`. This holds for
  every set with two or three full tiles;
- **digit `M − 2` (between two half sibling tiles):** the two siblings are interchangeable. This holds for every set without a full tile (all at
  floor excess `16`);
- either, for one full tile (excess `8` or `16`).

The excess (`8 … 112`, always in bytes) is then how far the carry born there climbs before an odd contribution absorbs it.

**Reading** `[D]`.
- *Added or XOR'ed: both, as in binary addition.* Going up the tree, the depth of the parent is the sum of the children's depths plus the
  carry of their counts at the split digit. The leading bit of the parent is the XOR of the children's leading bits. A cancellation is a
  `1 ⊕ 1 = 0` of two interchangeable siblings; its carry is pushed up into the next digits.

  The same pair of operations appears in the nested radicals: the signs are XORs of adjacent digits (the Gray code, discussion note H13.2),
  while the angle is their sum with carries.
- *Accidents are carries born at the leaves.* Every cancellation starts at the two deepest digits, where siblings are 2-adically closest.
  That is either inside a full tile (a quarter-turn pair) or between sibling tiles (an eighth-turn pair of points). It then travels upward.
  The square class (M10) is the case where the carry is not absorbed by the neighbouring tiles' occupancy for a turn or more.
- *What the open lemmas say in these terms.* Lemmas (S) and (U), and bound (iii) of the fold plane, are all bounds on the length of a carry
  chain that starts at the bottom of the tile tree. The carry's size at each step is set by the next digit of the cross units, a window of
  one or two digits above the split, M10's carry from digit `3` into digit `4`. A proof would bound the chain by the number of tree levels the
  carry can cross with every neighbouring subtree full. `[C]`

The prize is not proved.

---

## M12. The accidents identified: tree accidents climb by the tree's own arithmetic, digit accidents are exactly the top quads `[T]` / `[D]` harness `o026ln`

*The user's request: identify the accidents using the tree-adder framing of M11.*

**The census** `[T]` (claim 1; scratch `accidents.py`, all `11,440` seven-class sets at level `64`, lift `0`). There are `7,856` accidents (floor excess
`> 0`), exactly the sets whose root count of cheapest committees is even (M11). Every one is born at the bottom two digits of the tile tree. For
each, compare three numbers:
- the *first odd tier*: the least committee energy, above the floor, at which the tree's generating function
  `F(v, m) = Σ_j F(l, j)·F(r, m − j)·q^{2^s j(m − j)}` has an odd count. This is what the tree's integer arithmetic predicts if every committee's
  unit were `1`;
- the *skeleton*: the class set's actual cancellation;
- the *floor excess* itself (skeleton plus the lift part `u`).

**Two kinds of accident** `[T]` (claims 2, 3).

| kind | sets | what climbs | excess | lift part | where |
|---|---|---|---|---|---|
| **tree accident** | `6,480` (`82%`) | the tree's integer arithmetic: skeleton `=` first odd tier `=` excess | `8, 16, 24, 32` | `0` | every accident with `W ≤ 36`; `W = 40` below equality; `16` octagon sets |
| **digit accident** | `1,376` (`18%`) | counts stay even up to a deep tier (`32` to `96`), but the skeleton is `32, 36` or `44` | `32 … 112` | `0 … 68` | exactly the top quads: all `512` `W = 40` equality sets and `864` of the `880` octagon sets |

`[X]` (M13): the phrase "cut short by the second digit of the cross units" below is a misreading. Per §164 the top-quad skeleton is fixed by an exact
characteristic-`2` parallelogram identity of boxcar widths, with no carry; the variable part of a digit accident is the lift part `u`, a bitmask (M13).

- *Tree accidents.* A cancellation born at the leaves (two interchangeable siblings, `1 ⊕ 1 = 0`) climbs to the first tier where the number of
  cheapest committees is odd, and stops there. It is computed by counting on the tile tree, needs no digit of any certificate, and does not
  depend on the lifts. Examples: the pair-free sets (born between sibling tiles, excess `16`); one-pair sets (`8` or `16`); two-pair sets
  without a top quad (`8, 16, 24`).
- *Digit accidents.* With a top quad, two full tiles whose common ancestor is the cousin level (`W = 40`) or the sibling level (`W = 48`,
  the octagon), the committee counts stay even for a long way: the tree alone would let the carry climb `32`–`96`. The actual carry is
  stopped early by the *second digit of the cross units*, the quarter-turn chord's unit, which is M10's carry from digit `3` into digit `4`.
  At `W = 40` it instead lands on the first odd tier and shifts it by `+4`. Only here does the lift part appear, the orientation of the
  quarter-turn pairs (§§110, 131).
- *The deep end is all digit accidents.* Every accident deeper than `32` at level `64` is a digit accident. So are the `388` square-class sets
  (M7), the excess-`112` maximum of the §110 orbit, and all lift dependence.

**Reading** `[D]`.
- *What an accident is.* In the tree-adder picture an accident is a carry. It is born at the bottom of the tile tree, where two siblings
  (the two classes of a full tile, or two sibling tiles) are interchangeable for the cheapest committees. It climbs while the counts above
  stay even.
  - When the climb is decided by the counts alone, the accident is a *tree accident*: shallow (`≤ 32` at level `64`), lift-free, and
    computable.
  - When two full tiles sit in a top quad, the counts stay even too long and the next digit of the units takes over. [X] (review, M20:
    see M13; the skeleton of a digit accident is a carry-free parallelogram identity, §164, and only the lift part `u` is a second-layer
    quantity.) That is a *digit accident*: the deep ones, the square class, the lift dependence.
- *What a proof needs.* The tree accidents are a finite combinatorial statement about counts on a binary tree; their bound is the bound
  on the first odd tier. The digit accidents need one more digit: the units of the cross chords between two full tiles of a top quad. That is
  a two-digit window above the split, M10's carry, and lemmas (S) and (U) concentrate entirely there at level `64`. `[C]` [X] (review, M20: same reason; at the top quads (S) is
  carry-free, §§164, 175.)

The prize is not proved.

---

## M13. The digit accidents in binary: read in the top quad's frame, the depth is a bitmask, a base plus power-of-two steps switched by XORs of relative digits, and it is the lift part `u` that the bits set `[T]` / `[X]` / `[D]` harness `o026lo`

*The user's request: study the digit accidents in binary, building the tree level by level, with the guess that accidents share a common
bitmask whose digits give the depth. The guess holds, in the right coordinates.*

**The coordinates** `[P]`. Raw digits of the exponents are not Galois-invariant, and their column parities decide nothing (checked: every
parity cell of the raw digits `2…5` mixes depths). The digits of a *difference* `k − c` above its 2-adic valuation are invariant under `k ↦ ak`
(`a ≡ 1 mod 4`). [X] (review, M20: false as stated; `a = 1 + 4t` adds `4t(k − c)`, of valuation `≥ v + 2`, so only the digits at positions
`≤ v + 1` are invariant, and the digit pattern above `v` changes in `256` of `480` (difference, multiplier) pairs at `64`. The rules below are
invariant in combination: digit `3`; `P₄` over two free points at residue `4` (both flip); `d₄(8)`; `d₄(12) ⊕ digit 2 of c₀` (both flip).) So the bits are read in the frame of the top quad: relative digits `j` of `k − c`, `c` a canonical point of the quad.

**The rules** `[T]` (claims 1, 2; level `64`, lift `0`, all `896` two-pair digit accidents, no exception; scratch `colpar*.py`). Write `P_j` for the
XOR over a set of points of relative digit `j`, and `d₄(r)` for relative digit `4` of the free point at relative residue `r mod 16`.
- **Cousin top quads** (`W = 40`, skeleton `36`, `512` sets; frame `c` = the full tile from which the other sits at `+8 mod 32`):
  `fe = 48 − 8·P₃`, `P₃` over all seven points. One column parity, digit `3`, switching a step of `2³`.
- **Octagon top quads** (two pairs, skeleton `44`, `384` sets; frame `c₀` = the octagon point below `16`, the orientation-`0` pair at lift `0`), by
  the residues of the three free points:

| free residues mod `16` | depth `fe` |
|---|---|
| `(4, 4, 8)` | `64 − 16·P₄` (free points) |
| `(8, 12, 12)` | `56 − 8·P₄` |
| `(4, 8, 12)` | `48` if `d₄(8) = 1`, else `64 + 8·(d₄(12) ⊕ digit 2 of c₀)` |

- Octagon sets with skeleton `32` have `fe = 32`; no bit enters. The three-pair orbit sets (`32`, `fe` up to `112`) depend on the lifts
  (§§110, 131) and are not covered. [X] (review, M20: these `32` are the three-pair octagon sets with skeleton `44` and `fe ≥ 56` at lift `0`;
  only `8` of them belong to the §110 orbit of `16` class sets, the rest to three other Galois families, M19.)

**The bits set the lift part** `[T]`. Within each family the skeleton is constant (`36`, `44`), so the rules are rules for `u = fe − skeleton`, the
lift part of lemma (U):
- cousins: `u = 12 − 8P₃`;
- octagons: `u = 20 − 16P₄`, `u = 12 − 8P₄`, or `u = 4` / `20 + 8(d₄(12) ⊕ c₀₂)`.

Every value is `4 + 8·(bitmask)`, the alignment law (`u ≡ 4 mod 8` on skeletons `≡ 4 mod 8`, §113). **Lemma (U) at level `64`, lift `0`, for two
pairs, is a bitmask law.** The bound `u ≤ 4 + n` is far from tight there: `u ≤ 28`.

**Correction to M12** `[X]`. M12's reading said the top-quad skeleton is "cut short by the second digit of the cross units". The characteristic-`2`
lane (§164, `31a4c010`) shows no carry is involved at the skeleton: the cut is an exact parallelogram identity among the boxcar widths, with
skeleton `∈ {2Q, 3Q − 1, 3Q − 2d₁}` ([X] `32, 44, 36` at `64` → `32, 44` at `64`, the row `3Q − 2d₁` being empty there; `36` is the cousin
skeleton of §172's two-pair formula, `base + 2S − 1` with `S = Q/2`; review M20). The `C(n/2, n/4)` carry sits one digit further and, by §165, the committee sum never
reaches it. So the digit accidents split into two parts:
- a skeleton fixed by that identity, constant within a family;
- a lift part `u` fixed by the bitmasks above.

**Reading** `[D]`.
- *Your guess, made precise.* Build the tree level by level from the top quad. The depth of a digit accident is a base plus power-of-two
  steps, each step switched by the XOR of one or two relative digits: a common bitmask in the quad's frame.
- *Digits as depths.* In three of the five rules the switching digit `j` carries exactly `2^j` of depth (digit `3` → `8`; digit `4` → `16` twice).
  In the other two a digit-`4` bit switches a step of `8`. So "digits as the depth" holds up to one octave.
- *Which digits.*
  - For cousins it is the column parity of the digit just above the quad's split (digit `3`, the split of the two full tiles): every point
    votes.
  - For octagons it is digit `4`, the octagon's own split. There the vote is either a column parity (shapes `(4, 4, 8)`, `(8, 12, 12)`) or the
    digit of a single free point, XOR'ed with the octagon's class mod `8` (shape `(4, 8, 12)`, M2's orientation rule in bits).

The prize is not proved.

---

## M14. The configuration as a cellular automaton: the tree adder is a radix-2 butterfly on the row of classes, its parity layer computes the parity law, and the depth bits of the digit accidents are the second layer of the Walsh–Hadamard butterfly `[P]` / `[T]` / `[D]` harness `o026lr`

*The user's request: explore as a cellular automaton. §45 read the fold as an automaton on the certificate's digit row (rule `60` the shift,
rule `90` the real coordinate, the fold a decimated rule `60`, carries as layers, "an accident is a row that looks already folded"). This
section runs the automaton on the configuration itself, the tile tree of M10–M13.*

**Intuition.** Lay the chiral classes in a row in their natural order, one cell per class, and mark the occupied cells. The tile tree of M10
combines a class with its quarter-turn partner, half a row away; then cells a quarter row apart; and so on down to neighbours. That is the
wiring of a radix-2 FFT (decimation in frequency). So the tree adder of M11 is a cellular automaton with a butterfly neighbourhood: at each
stage the row halves, two cells merge into one, depths add and parities XOR. The same wiring with plain `±1` arithmetic is the
Walsh–Hadamard transform. Its first layer (the parity of each coefficient) is always the parity of the number of points. Its second layer
(the coefficient mod `4`) is exactly the bit that M13 found switching the depth of a digit accident. `[D]`

**The butterfly is the tree** `[P]` (claim 1). Cell `i` holds class `1 + 4i`, `i < L = n/4`. Stage `t` pairs cells `i` and `i + L/2^t` inside blocks of size
`L/2^{t−1}`; these differ exactly in digit `M − t` of the class.
- So stage `1` merges a tile's two classes (digit `M − 1`), and the last stage reaches the root (digit `2`, the class mod `8`).
- The cell state is `(E(v, m), N(v, m))` for committee sizes `m = 0 … 5`, combined by M11's rule (min-plus with cross term `2^{digit}·j(m − j)`, count
  convolution).

The root's parity bit is the parity law. Checked against the tree recursion on `300` random sets and the parity law on `400` census rows.

**Space-time diagrams of the parity layer** `[T]` (claim 2; state `= N(v, m) mod 2` for `m = 0 … 5`, level `64`). At stage `1`:
- a full tile is `101000`, the `0` at `m = 1` being its two interchangeable classes, M11's XOR cancellation born at the leaves;
- a half tile is `110000`;
- an empty one is `100000`.

```
[1, 5, 9, 17, 25, 49, 57]  (square seed, floor excess 40)      [1, 13, 41, 57, 85, 101, 117]  (excess 0)
 digit 5: 110000 110000 110000 100000 101000 100000 101000 100000    110000 110000 110000 110000 100000 101000 110000 100000
 digit 4: 110100 110000 110100 100000                                 110000 110100 101000 110000
 digit 3: 101000 110000                                               110100 101010
 digit 2: 110100   (root: count 4, even -> accident)                  110101   (root: count 7, odd -> excess 0)
```

**The second layer is Walsh** `[P]`/`[T]` (claim 3). For a frame point `c` and a digit `j`, put `W_j(c) = Σ_k (−1)^{digit j of (k − c)}`, a Walsh–Hadamard
(square-wave) coefficient of the occupancy row. [X] (review, M20: digit `j` of `k − c` carries borrows from the lower digits, so `W_j(c)` is the
correlation with a square wave of phase `c`, a Walsh–Hadamard output only of the row translated by `c`; `W₈` below means `W₃`, not the
square-wave order `W`.)
- *First layer.* With seven points `W_j(c)` is odd: its first binary digit is the parity of `|S|`, the same for every configuration.
- *Second layer.* M13's bit is its second digit, `P_j(c) = ((7 − W_j(c))/2) mod 2`. The cousin top quads' law `fe = 48 − 8P₃` reads:
  `W₈(c) ≡ 3 mod 4 ⟹ fe = 48`, `W₈(c) ≡ 1 mod 4 ⟹ fe = 40` (`512` of `512`).

The Walsh–Hadamard transform is the integer XOR-butterfly on the same row, so **the depth bit of a digit accident is a second-layer output of the
second automaton**. [X] (review, M20: of the butterfly on the row translated by the frame point `c`, which depends on the configuration.) This is §45's "one layer sees only pairing, the automaton needs two layers to see a rotation", now on the configuration:
the lift part `u` is the rotation, and it lives in the second layer.

**Reading** `[D]`.
- *Two automata on one row, both FFTs.* The configuration's occupancy row is fed to two radix-2 butterfly automata with the same wiring:
  - *the adder:* min-plus on depths, XOR of ANDs on parities. It computes the floor and decides whether there is an accident (its root bit)
    and where the cancellation is born (stage `1` or `2`).
  - *the Walsh butterfly:* `±1` sums. Its second layer carries the bits that set the lift part of a digit accident.

  The tree accidents of M12 are outputs of the first automaton alone; the digit accidents need the second.
- *Why an FFT.* The tile tree is the dyadic tree of the clock, so its natural evaluation order is the radix-2 decimation: the same reason
  the certificate's own depth is computed by a butterfly (fold calculus I, §45). The configuration and the certificate are processed by the
  same network, one on the points and one on the digits of the result.
- *What a proof would look like here.* Bounding the depth of every accident means bounding how far a zero born at stage `1` or `2` of the
  adder can propagate before an odd count stops it, and how many second-layer Walsh bits can switch on together. Both are statements
  about a fixed finite network per level. The adder's stage count and the Walsh layer count grow with the level, and their interaction
  across levels (the dilations of M4–M5) is the uniformity question. `[C]`

The prize is not proved.

---

## M15. All accidents at level 64 computed in binary, and whose they are: the 2-adic accidents belong to the configuration's digits, read relative to the 2-power level; the prize prime contributes only fair darts `[T]` / `[D]` harness `o026lu`

*The user's questions: can all accidents be computed this way? Are they characteristic of the prime (the field size) rather than of the
configuration?*

**All of them, at level `64`** `[T]` (claim 1; scratch `predictor.py`, exhaustive over the `11,440` lift-`0` class sets; the harness re-checks `300`
random sets against the certificate). The floor excess of every configuration is produced without computing a certificate, a Pell
coordinate or a skeleton: only the tile tree, its counts, and a handful of relative digits. [X] (review, M20: every lift-`0` class set,
`11,440` of them, not every configuration; the other lifts are in M18, M19.)
1. **Is there an accident?** The tree adder's root bit (M11): `fe = 0` iff the number of cheapest committees is odd.
2. **Tree accidents:** `fe` = the first odd tier of the tree's generating function (M12).
3. **Cousin top quads:** `fe = 48 − 8P₃` (M13).
4. **Octagon top quads with two pairs:** M13's bitmasks on the three free-residue shapes; otherwise `fe = 32`.
5. **Octagon top quads with three pairs (the §110 orbit family).** [X] (review, M20: not one orbit; the §110 orbit is `16` class sets, beside three
   other skeleton-`44` families and eleven skeleton-`32` families, M19.) The skeleton is `44` iff the free point sits at relative residue `8 mod 16` and
   the third pair at `4` or `12 mod 16`; otherwise `fe = 32`. On skeleton `44` a cascade reads one bit per step and stops at the first `0`:

| step | condition (relative digits in the octagon's frame, base `c₀`) | `fe` | sets |
|---|---|---|---|
| 1 | free point's digit `4 = 0` | `48` | `32` |
| 2 | third pair at `12 mod 16` | `56` | `16` |
| 3 | digit `2` of `c₀` = third pair's digit `4` | `72` | `8` |
| 4 | free point's digit `5 = 1` | `80` | `4` |
| 5 | digit `2` of `c₀ = 0` | `96` | `2` |
| 6 | one more bit (digit `3` of `c₀` fits; one example each) | `104 / 112` | `1, 1` |

Each step halves the population: **the deepest accidents at level `64` are a carry running through a string of ones in the configuration's
relative digits**, the excess climbing by a byte or two per digit. `11,438` of `11,440` follow from the rules; the last two use the fitted bit
(tag corrected to [C] for step 6, fitted on its own two examples, review M20).

**Whose are they?** `[D]`/`[T]`
- *The 2-adic accidents belong to the configuration.* Everything above is read off the configuration's binary digits: its tile word, its
  counts, and digits of differences inside its top quad. There is no field size in it. Two configurations with the same tile word and the same
  relative digits have the same accident.
- *They are relative to the level, not to one level.* The digits are read relative to the clock `2n`: the top digits, the quad's frame. The
  same patterns recur one octave up, scaled:
  - the square-class tree rule at `128` (M3, M10);
  - the tower depths as half-angle depths `n/2^j` (M5, M6).

  So the *catalogue* of accident shapes is a property of the `2`-power tower, and *which* configurations realise them is configurational. In
  that sense the accidents are characteristic of the prime `2` (the clock), not of the field.
- *The prize prime `p` (the field size) adds a different kind.* At `p` the certificate is a residue in `F_p`. Its vanishing there is a fair dart:
  uniform residues, rate `1/p`, in dihedral orbits of eight, with no configurational structure (§§128, 136). Those accidents are
  characteristic of the field size and essentially independent of the configuration's shape. The only coupling between the two kinds is the
  budget (§100, product formula): the `2`-adic depth computed here is spent before the odd primes take their share.
- *So the answer is: both, at two different primes.* Deterministic, digit-level accidents at `2`, computable as above. Random, field-level
  accidents at `p`, counted by `1/p`.

**Reading** `[D]`. At level `64` the accident problem is solved as a finite binary computation: an adder's root bit, a tree count, and bitmask
or carry-cascade rules in the top quad's frame. The prize needs the same uniformly in the level. That means the cascade's length must stay
bounded relative to `n` as the tree grows; M5's towers show it grows linearly, `3n/4` at `256`. And the rule set must be the same finite
list at every level, which M10 and M3 support for the square class at `128`. `[C]`

The prize is not proved.

---

## M16. The general binary rule: divisibility times angle, expanded by Lucas, gives the skeleton of every accident at every level tested; the lift part is the same rule one binary digit up `[T]` / `[P]` / `[D]` harness `o026lw`

*The user's request: find the (binary?) divisibility and angle rule that gives the general rule for all accidents.*

**The rule** `[T]`. Every chord of the committee sum factors into a *divisibility* part and an *angle* part (prosthaphaeresis, §125, M6):

`η_a − η_b = (x_a − x_b)(1 − 1/(x_ax_b)) = ± x_b·(x^{k_a − k_b} − 1)·(x^{−(k_a + k_b)} − 1)`,

- *divisibility:* the difference `k_a − k_b`, how many low digits the two points share (depth `2^{v₂(k_a − k_b)}`, the pair energy);
- *angle:* the sum `k_a + k_b`, twice the pair's centre angle.

Modulo `2`, `x = 1 + π` and Lucas's theorem expand every factor over binary digits: `(1 + π)^m = Σ_{j ⊆ m} π^j`, the sum over the sub-bitmasks `j` of `m`.

*The rule:* write each committee `S` as `π^{E(S)}` times the product of its ten chord units, each unit being the Lucas expansion above with its
lowest term divided out, and add over the committees. Then **the skeleton is the first power of `π` above the floor that is hit an odd number
of times**: the least `m` for which the number of ways to choose, across a committee's ten pairs, one sub-bitmask of each pair's difference,
one of its sum, and one of each point's exponent, adding up to `m`, is odd. It is computed with integers and carry-less products only, with no
cyclotomic arithmetic.

**Checks** `[T]` (claim 1; scratch `lucasrule.py`, `lucas128.py`).
- Level `64`: the rule gives the skeleton of all `11,440` seven-class sets.
- Level `128`: `100` of `100` sets (random sets, interlaced two-pair seeds and octagon sets), including skeleton `92 = 3n/4 − 4` on the dilated
  octagon rows, the deepest seven-point family.

This is the characteristic-`2` model of the peer lane (§§154, 164) written as a digit rule. Its window of validity is the one stated there,
`3n/4` above the floor, which contains every skeleton observed.

**Everything earlier is a special case** `[P]` (claim 2) (tag corrected to [D] for the second and third bullets, which describe rather than
prove; the first bullet stays [P]; review M20).
- *Is there an accident?* At `π⁰` every cheapest committee contributes `1` (all units are `1 mod π`). So the leading coefficient is the number
  of cheapest committees mod `2`, the root bit of M11 (the parity law).
- *Tree accidents* (M12) are the cases where the first odd coefficient sits at an energy tier and only the lowest bit of every difference and
  sum is used: pure divisibility.
- *Top-quad skeletons* (`32, 36, 44` at level `64`) are the cases where higher sub-bitmasks of a difference or a sum supply the first odd
  coefficient between tiers: divisibility plus angle. The peer's parallelogram identity (§164) is the bookkeeping of those sub-bitmasks for
  the four chords of a top quad.

**The rest of the excess** `[D]` (claim 3). The excess is skeleton plus the lift part `u`. In binary, `u` is the same construction one digit up:
- binomials mod `4` (Granville, Davis–Webb: the second digit of `C(m, j)` reads two adjacent binary digits of `m`, §129) instead of mod `2`;
- equivalently, the second digit of the Walsh coefficients (M14).

At level `64` its instances are the bitmask and cascade rules of M13 and M15. A general mod-`4` digit rule for `u` is not derived here.

**Reading** `[D]`.
- *The general rule, in one sentence.* An accident's depth is the first binary position where the parity of a count of binary representations
  fails to cancel. The representations are built from the sub-bitmasks of every pair's difference (divisibility) and every pair's sum (angle).
  The second binary digit of the same counts sets the lift part.
- *Why the depth is configurational and level-relative.* The rule uses only the binary digits of differences and sums of the exponents,
  written relative to the clock `2n` (M15).
- *What a proof of the core would need here.* A bound on the first odd coefficient of this binary convolution, uniform in `n` and `N`, together
  with the same for its mod-`4` layer. The tree's count already bounds where the leading coefficient can vanish (M11). The unit digits move the
  first odd coefficient by at most the depth of the highest sub-bitmask that can pair up, the `3n/4 − 4` of the octagon family (tag
  corrected to [C], review M20).

The prize is not proved.

---

## M17. Where the lift part lives: the committee expansion carries the whole depth, the five-point units are not phases, and lifts are invisible in characteristic 2 `[T]` / `[P]` / `[D]` harness `o026ma`

*Continuing M16 toward a general rule for the lift part `u`.*

**The committee expansion carries everything** `[T]` (claim 1; scratch `committee_u.py`). With `X = Σ_S G₅(S)·w_S`, `w_S = ∏_{k∉S}(x_k^{−2} − x_k²)` (§58), `v(X) = v(G)` on all `240`
tested certificates at level `64`: `60` class sets, half of them with floor excess `≥ 40`, each at lift `0` and three random lift patterns. The
remainder `G − X` lies `96` to `208` ticks above the floor. So the whole excess (skeleton and lift part) is decided by the `21` committee terms
(review M20: on the data; the spectator-weight form has a remainder only `≥ floor + n + 32`, which cannot carry an excess above `96`, and the
orbit has `112`; the exact Pfaffian committee form, DISCUSSION §38.4, makes the statement an identity; the harness asserts `4` named rows).

**The five-point units are not phases** `[T]` (claim 2; scratch `fivepoint_phase.py`). Each committee term is `G₅(S) = Vand(η_S)·2U_S` with `U_S` a unit (the
five-point lemma). If `U_S` were a root of unity to within one turn, every committee would carry just an angle, and `u` would be a phase
count. It is not: the best agreement of `G₅(S)` with `±2ζ^a·Vand(η_S)` over all `a` is `6` ticks beyond the leading term on `47` of `60` random
five-point sets (`12, 14` or `28` on the rest).

**Lifts are invisible in characteristic `2`** `[P]` (claim 3). A lift `x ↦ −x` multiplies by `(1 + π)^n = −1 ≡ 1 mod 2`. So M16's binary rule cannot see lifts
at all: it computes the skeleton, which is lift-independent (a class-set invariant, §118). Lifts act only through the five-point units' digits
below one turn: a lift moves `G₅` at relative depth `n − e*`, `e*` the point's deepest chord of odd multiplicity (§114). That is why `u` is a
second-layer quantity:
- `u ≡ 4 mod 8` on skeletons `≡ 4 mod 8` (§113);
- `u ≤` [X] `n` → `n + 4` in all data (attained, `68`, on the §110 orbit, §162, M19; review M20);
- it is visible only when a quarter- or eighth-turn chord makes `e*` large.

**Where the general rule for `u` will come from** `[D]`. It needs the units' digits below one turn: the Witt-length-`2` normalisation of
`H = G/2`. Equivalently, it needs the first-order Hilbert defect (§153 claim 4, `H` as a derivative of a cosine-only object along `x̄_j`). These are
the peer lanes of §§158, 165 and 172. The latter reports a full two-pair seed formula, exact on all `76,440` seeds at level `128`, which should
give M13's bitmasks their general frame. [X] (review, M20: §172's formula is for the skeleton only and leaves the lift part `u` open, M18.) Until then the lift part has exact rules only at level `64` (M13, M15) and the handedness cascade of
§131.

The prize is not proved.

---

## M18. The lift law of the two-pair top quads at every lift: cousins carry a fixed padding, octagons switch on a size `b ∈ {1, 2, 3}` with one handedness bit, `b` an XOR of three relative digits `[T]` / `[D]` harness `o026mb`

*Continuing M17. The peer lane's closed skeleton formula for every two-pair seed (§172) left the lift part `u` open. Here it is closed at level
`64`, for every lift, for the two-pair top quads, the only two-pair seeds whose excess depends on more than counting.*

**The law** `[T]` (claims 1, 2). Relative digits are read in the frames of M13. `h` is the handedness, the XOR of the two quarter-turn pairs'
orientation bits on the lifted exponents (§§125, 131); `u` is the floor excess minus the skeleton.
- **Cousins** (`W = 40`, skeleton `36`): `u = 12 − 8P₃` at every lift. It is lift-independent: the alignment padding of §147, set by one column parity.
- **Octagons** with two pairs (skeleton `44`): `u = 4 + 8·b(S)·[h = h*(S)]`:

| free residues mod `16` from `c₀` | size `b` | active handedness `h*` |
|---|---|---|
| `(8, 12, 12)` | `1` | `¬P₄` |
| `(4, 4, 8)` | `2` | `¬P₄` |
| `(4, 8, 12)` | `2 + (d₄(8) ⊕ d₄(12) ⊕ digit 2 of c₀)` | `¬d₄(8)` |

One handedness leaves the minimal padding `4`; the other adds `b` bytes. This is the peer's §131 cascade made explicit: the handedness bit
switches the dependence on, and the size is an XOR of three relative digits. Moving to the active handedness from the other one shifts the
octagon's orientation-`0` pair by an eighth turn, which flips relative digit `4`. That is why `d₄(8)` enters the size.

Exact on all `128` lifts of each of the `56` Galois representatives (`7,168` certificates; scratch `u_lifts.py`) and on `400` random class sets
with random lifts (scratch `u_law.py`). The harness re-checks seven representatives at all lifts.

**Every two-pair seed at level `64`, at every lift** `[D]` (claim 3). Two-pair seeds without a top quad are lift-free with `u = 0` (§147: lift
dependence needs an octagon at `64`; M12: tree accidents have no lift part). [X] (review, M20: incomplete; every two-pair seed off equality
in the square-wave law has `u = 0` at every lift, §162 claim 2, which also covers the top quads below equality, the `256` two-pair octagons
off skeleton `44` and the `W = 40` sets below equality; §147 does not give `u = 0`, since cousins have `u ≠ 0`.) So, with the closed skeleton formula of §172 (`skT` in its units, or
M16's Lucas rule), the full floor excess of every two-pair seed at level `64` is a binary formula:

`excess = 4·skT + u`,  `u = 0` ([X] no top quad → off equality, §162 claim 2; review M20), `12 − 8P₃` (cousins), `4 + 8b[h = h*]` (octagons).

**Reading** `[D]`.
- *What the lift does.* Of all seven-point accidents with two quarter-turn pairs, only the octagon's depends on the lifts. It does so through a
  single bit, whether the two pairs turn the same way relative to the octagon's own orientation. The rest is fixed by the class set's digits.
- *What remains.* The three-pair seeds (the §110 orbit family: M15's cascade at lift `0`; all lifts open), and the same laws at level `128` and
  beyond, where §172 has the skeleton and the lift part is still measured only by samples.

The prize is not proved.

---

## M19. The three-pair octagons at every lift: skeleton-32 sets are lift-free, the other skeleton-44 families obey the handedness law, and the §110 orbit is a cascade of lift bits `[T]` / `[D]` harness `o026md`

*Continuing M18 to the last family of seven-point accidents at level `64`.*

**The law** `[T]`. Notation as in M18: `h` is the handedness of the octagon's two quarter-turn pairs, and `u` the excess minus the skeleton.
- **Skeleton `32`** (`176` class sets, `11` Galois families): `u = 0` at every lift. Checked on all `11` representatives at all `128` lifts; scratch `u_three.py`.
- **Skeleton `44` outside the orbit** (`48` class sets, `3` Galois families): the two-pair handedness law of M18, `u = 4 + 8b[h = h*]`, with `b = 3, 1, 1` per
  family and `h*` read off lift `0` (review M20: `b` and `h*` are fitted per family, not predicted by a digit rule as in M18;
  `o026md` reads `h*` off lift `0`). Exact on all `6,144` certificates; scratch `u_three_all.py`.
- **The §110 orbit** (`16` class sets, `[1, 13, 29, 33, 45, 53, 61]`). On the representative `u` is a cascade of lift bits, at all `128` lifts:

| condition | `u` |
|---|---|
| `h ≠ h*` | `4` |
| `h = h*`, `g = 0` (`g` = relative sign of the octagon's two pairs, lift(13) ⊕ lift(29)) | `36` |
| `h = h*`, `g = 1`, octagon orientation `0` | `52` |
| `h = h*`, `g = 1`, octagon orientation `1`, third pair orientation `0` / `1` | `68` / `60` |

On the other `15` class sets of the orbit the cascade has the same shape, but no simple frame for `g` found so far transfers. The best, a
choice of two octagon points and one orientation, reaches `1,408` of `2,048`; scratch `orbit_frame.py`. The orbit's frame is open.

**Where this leaves the level-`64` lift part** `[D]`. With M13, M15 and M18, every seven-point accident at level `64` has its lift part written as a
binary law, at every lift, except the frame of the orbit's cascade. [X] (review, M20: for the three non-orbit skeleton-`44` families the law has
fitted per-family `b` and `h*`, and the orbit's cascade is established on one of its `16` class sets: binary laws with fitted constants.) The law is always one of:
- `0` (tree accidents, three-pair skeleton-`32` sets);
- a fixed padding (cousins);
- a handedness bit switching on a size (octagons);
- a cascade of lift bits (the orbit).

The orbit is a single Galois orbit at its native level, and it heals under dilation (M5). It is the one place where a carry runs through
several lift bits in a row, which is why it holds the excess-`112` maximum.

The prize is not proved.

---

## M20. The audit of M1–M19, and where a lift acts: the fold law is the depth frame, a lift moves the certificate inside its content layer, the shallower lift of a point is its odd part one turn up, and the handedness law of the octagons is a lift-blind fiber norm `[P]` / `[T]` / `[X]` / `[D]` harness `o026mk`

*A review lane re-read M1–M19 against the framework note and re-ran all `19` harnesses (all pass, about `73 s` in total). Its issues are
applied inline above, marked "(review, M20)"; this section records what changed and adds the facts about lifts that the review turned up.*

**The audit.** `28` issues, `8` of them false statements or missing retractions, each now marked `[X]` where it stands:
- M11 claim 2: the cross term `2^s·j_l·j_r` counts cross pairs; it is not a carry (`1 + 4` has none, `j_l j_r = 4`). Only its parity is a bit operation.
- M13: relative digits are Galois-invariant only at positions `≤ v + 1` (claim 4 below); the rules of M13 and M18 survive because they use
  invariant combinations.
- M13: the skeleton `36` is the cousins' value from §172's two-pair formula, not from §164's octagon formula (whose third row is empty at `64`).
- M17: the lift part reaches `u = 68 = n + 4` on the §110 orbit, so "`u ≤ n` in all data" was wrong.
- M5: only the three deepest seed towers reach about `3n/4` at `256`; the others reach `160 = 5n/8` and `96 = 3n/8` (claim 5).
- M2: its reading "(iii) is small" is superseded by M3 claim 4 and M5.
- M12: its `[X]` now covers the Reading and the `o026ln` docstring too. Only `u` is a second-layer quantity; the skeleton is carry-free (§164).
- M19: for the three non-orbit families `b` and `h*` are fitted per family, unlike M18's digit formulas.

Tags were corrected where a claim was sampled, fitted or read rather than proved (M1–M6, M9, M10, M14–M18), and
docstring runtimes were remeasured. The scratch scripts behind the exhaustive claims are now archived in `notes/o026_scripts/mod_fold_20261011/`
(`34` files and a README naming each claim, runtime and output file; data files are named with their regeneration commands). The archive adds
`predictor_full_check.py`, which reruns M15's predictor on all `11,440` lift-`0` sets.

**The fold law is the depth frame** `[P]` (claim 1; this is fold calculus §II and framework §105 claim 1, restated). With `π_i = 1 − ζ^{2^i}` and
`B_k = ∏_{i ∈ bits(k)} π_i`, `v(B_k) = k`, so `B_0, …, B_{n−1}` is an integral basis. Every `X = Σ c_e ζ^e` is `Σ_k (−1)^{|k|} s_k B_k` with the
exact fold sums `s_k = Σ_{e ⊇ k} c_e`, and `v(X) = min_k (k + n·v₂(s_k)) = n·m + j*` (content `m`, position `j*`). Multiplication in this basis is
binary addition with the carry `π_i² = 2π_i − π_{i+1}`, i.e. `π_{i+1} = π_i(2 − π_i)`, the fold `(1 − y)(1 + y) = 1 − y²`.

**Two readings of it, retracted** `[X]`. Both were stated in this lane's messages and never banked; they are recorded so they are not repeated.
- *"The skeleton is the first `k` with `s_k(G)` odd, so M16 is exact."* `G` has content `3` or `4` on the orbit and `S₁` has content `2`; the
  skeleton is a content event plus a carry (§118). M16 computes the characteristic-`2` model, which is exact below `3n/4` (§154 claim 1).
- *"A lift changes every `s_k` by an even amount, so the skeleton is lift-invariant and `u` lives one 2-adic digit up."* The evenness is true,
  but at content `3` an even change sits in the same layer (claim 2). Lift-invariance of the skeleton holds below `3n/4`, by characteristic-`2`
  lift-blindness and the carry lemma; `u` is set inside the first turn above the floor, at relative depth `n − e*(a)` (§114).

**Lifts act inside the content layer** `[T]` (claim 2). On the orbit's class set `(1, 5, 9, 17, 33, 37, 49)` at `64`, `v(G) = 228 = 3n + 36`
and every fold sum is divisible by `8`. Lifting an octagon point (`1`, `17`, `33`, `49`) moves `G` at margin `0` (`v(G′ − G) = 228`) and
deepens it to `260`, `260`, `292`, `276`. Lifting `5`, `9` or `37` moves it at `260`, `308`, `260` and leaves the depth at `228`. The maximal floor
excess, `112 = 44 + 68`, is at the lift of `33`.

**The odd-part lemma** `[P]` (claim 3). Split `G = E_a + O_a` into its parts even and odd in `x_a`. The lift of `a` gives `E_a − O_a`, so

`G(L) − G(L ⊕ a) = 2O_a`,   `v(G(L)) + v(G(L ⊕ a)) = v(G(x_a)·G(−x_a))`.

If the two lifts of `a` differ in depth, the shallower sits exactly at `n + v(O_a)`; the deeper is a further cancellation of `E_a` against `O_a`.
The sum of the two depths is the depth of the *one-point fiber norm* `G(x_a)G(−x_a)`, a function of `x_a²`, i.e. of the folded point.

**The handedness law is a lift-blind fiber norm** `[T]` (claim 3). On two-pair octagons at `64`:
- for each pair point the fiber norm has the same depth for all `64` lifts of the other points (`u(L) + u(L ⊕ a) = 8 + 8b`);
- each free point is inert (`u(L ⊕ a) = u(L)`).

So M18's law says that flipping a pair point toggles between the two members of a fixed fiber, with `u = 4` at the shallow member. On the
orbit only the lone point `9` is inert. No pair point has a lift-blind fiber norm: depth sums minus twice the minimum are `{32, 48, 56, 64}` on
the octagon and `{0, 64, 96, 120}` on the third pair. So the orbit's cascade is the dependence of the pair points' fiber norms on the other
lifts.

**Two review facts, checked** `[P]` / `[T]` (claims 4–5).
- For `a ≡ 1 mod 4` and `v = v₂(d)`, `a·d` agrees with `d` in the digits `≤ v + 1`; above, the pattern changes on `256` of `480` pairs at `64`.
- The M5 towers at `256` have floor excess `184, 160, 96` (no octagon), `192, 192` (octagon, orbit) and `0` (generic).

**Where (U) stands** `[D]`.
- The proof chain, written link by link with statuses by the review lane, is folded into framework §178 (its assembly). There (U) is the one
  link of this lane, `[T]` at `64` and `128` only.
- At a seven-point birth, (S) and (U) give `excess ≤ (3n/4 − 4) + (n + 4) = 7n/4`, attained at `64` (`112` on the orbit).
- The lemma above recasts (U). Since `u ≥ 0` at every lift (that is `[T]`, not proved; review, M23), `u(L) ≤ [v(G(x_a)G(−x_a)) − 2(floor + skeleton)] − u(L ⊕ a)` for every point `a`.
  So `u ≤ n + 4` follows from `v(G(x_a)G(−x_a)) − 2(floor + skeleton) ≤ n + 8` for one pair point `a`, with the shallow member at
  `u ≥ 4`. The orbit attains it (`72 − 4 = 68`) `[C]`.
- The fiber norm is a function of the folded point, which is where the octave rule (§§177, 179) lives.

The prize is not proved.

---

## M21. The lift part at a seed's birth: the committee expansion in the byte field, the alignment law, the lift-change lemma, the frame of the orbit, and the handedness law as a parity count at second order around the exact zero `[P]` / `[T]` / `[C]` harness `o026mn`

*Three lanes worked on (U) in parallel (frame of the orbit; handedness through the expansion at the exact zero; the lift part in fold
coordinates and in the exact committee form). This section banks what survived the review. Notation as in M18–M20: `u = fe − sk`, `h` the
handedness of two quarter-turn pairs, `ρ = σ_{1+n/2}` the quarter turn, `τ = σ_{1+n}` the lift of every point, `C = ∏_t c(x_t)`.*

**The committee expansion lives in the byte field** `[P]` (claim 1). Take the exact Pfaffian committee form (DISCUSSION 38.4),
`G = Σ_S T_S`, `T_S = i^{N−5} G(S) ∏_{t∉S} c(x_t) ∏_{s∈S, t∉S} K(s, t)`. Every `T_S` is real, `τ`-invariant and `ρ`-odd:
- `G(S)(ix) = −G(S)(x)` and `c(ix) = −c(x)`, with two outsiders;
- `K(is, it) = K(s, t)` and `σK = −K` over `|S × S^c| = 10` cross pairs.

So `T_S ∈ (ζ_n + ζ_n^{−1})·Q₂(ζ_{n/2})⁺`, and

`G = C·Γ`,  `Γ = Σ_S Γ_S`,  `Γ_S = T_S/C ∈ Q₂(ζ_{n/2})⁺`,  `v(Γ_S) = n + E(S)`.

The real subfield of `Q₂(ζ_{n/2})` has ramification index `n/8`, so its valuations lie in `8Z`; this is the **byte field** of §113. `C` is
lift-invariant with `v(C) = 4N`. So at every lift the certificate is a fixed factor of depth `4N` times a committee sum in the byte field. The
congruence `v(G) ≡ 4 mod 8` is §66's `4·odd` law, proved there by complex conjugation; what is new is that it holds term by term. Since the
cross pairs between classes `1` and `5 mod 8` in a committee number `a(5 − a) ∈ {0, 4, 6}`, `E(S) ≡ 0 mod 8`, and **`fe ∈ 8Z` at every lift**.

**The alignment law** `[P]` (claim 2). `S₁ ∈ Q₂(ζ_n)⁺` splits as `S₁⁺ + S₁⁻` into `ρ`-eigenparts, with `v(S₁⁺) ∈ 8Z` and `v(S₁⁻) ∈ 4 + 8Z`
(`ρS₁ = Σ_S Vand(ξ_S)`, the same sum in the sine alphabet). Since `sk = v(S₁) − 20 − E_min` and `fe ∈ 8Z`:

`u ≡ −sk mod 8`,  and  `u ≡ 4 mod 8 ⟺ sk ≡ 4 mod 8 ⟺ S₁ is led by S₁⁺`.

`G` is `ρ`-odd. When the skeleton is carried by the `ρ`-even part it cannot reproduce it and sits at least half a byte away: §113's half-byte
marker as an eigenspace statement. `[T]` stronger: `u = 0` at every lift whenever `sk ≡ 0 mod 8` (census below).

**How a lift moves the depth** `[P]` (claim 3). Write `G′ = G − 2O_D` for a lift of the set `D` (M20).
- *Trichotomy.* Either `v(2O_D) > v(G)` (nothing moves), or `<` (the depth drops to `v(2O_D)`), or `=`, a tie in `F₂` that deepens `G`. From a
  lift of minimal depth over the lift cube the second case cannot occur.
- *The lift-change lemma* (given §114; review M23: §114's step 2 applies a mod-`2` argument to `U = G₅/Vand`, which §59 shows is not a
  polynomial, so that step is `[T]` and the lemma is `[P]` only given it). For every lift `L` and point `a`,

  `v(G^L − G^{L⊕a}) ≥ 4N + 2n + min(E_min, min_{S∋a}(E(S) − ν_max(a; S)))`,  `ν_max(a; S) = max_{b∈S} 2^{v₂(k_a − k_b)}`.

  Lifting `a` inverts the cross weights at `a` (`K^{−2} − 1` has valuation `2n − 2ν ≥ n`) and moves `G(S)` for `S ∋ a` by relative depth
  `≥ n − ν_max(a; S)` (§114).
- *Corollary.* No lift changes `fe` while `fe < n/2`, and lifting a point without a quarter-turn partner changes nothing while `fe < 3n/4`.

`[T]`: no violation on `320,320` single-lift differences at `64` (equality on `76,800`) and on `4,480` at `128`. At `64` every increase under a single
lift is a tie. Increases of `8`, `16`, `24` keep the turn count; increases of `32`–`64` raise it by one, all on the orbit. The turn count
never changes by more than one.

**The frame of the orbit** `[T]`, and `[P]` across the orbit (claim 4). Every class set of the §110 orbit is `c·S₀ mod 64` with
`S₀ = (1, 5, 9, 17, 33, 37, 49)` and a unique `c ≡ 1 mod 4`. Intrinsically, `c ≡ 2t − L` is the mirror of the lone point `L` through the third
pair. Roles:
- the octagon is `c, 17c, 33c, 49c`, with pairs `A = {x_c, x_{33c}}` and `B = {x_{17c}, x_{49c}}`;
- the third pair is `T = {x_{5c}, x_{37c}}`;
- the lone point is `x_{9c}`.

The Galois element `σ_{k_c^{−1}}` sends `x_c` to `ζ` and the configuration to `S₀` with six lift bits `λ_j`, which are Galois invariants.
Then:

| normal form | `u` |
|---|---|
| `λ₃₃ = λ₁₇ ⊕ λ₄₉` | `4` |
| otherwise, `λ₁₇ = 1` | `36` |
| otherwise, `λ₁₇ = 0`, `λ₃₃ = 0` | `52` |
| otherwise, `λ₁₇ = 0`, `λ₃₃ = 1`, `λ₅ = λ₃₇` / `λ₅ ≠ λ₃₇` | `68` / `60` |

- Exact on all `16 × 128 = 2,048` certificates, computed directly; the frame M19 tried reaches `1,376`.
- Since `v` is Galois-invariant and the normal form is a Galois image, the law on one class set gives it on the orbit.
- In leader words: `u = 4` iff `(x_{lead B}/x_{lead A})² = i`, i.e. the active handedness has the leaders an eighth turn apart in the negative
  sense. The cascade then reads `γ = [x_{17c} = x_c^{17}]`, the leader of `A` and the leader of `T`. The lone point never enters.
- *In M20's fiber frame.* An octagon point has `v(O_a) = v(E_a) = floor − 16` on every lift, so the shallow member of each flip is pinned at
  `fe = 48` and the deep member's gap is `32`, `48`, `64` or `56` by the cascade.

**The handedness law of the two-pair octagons, from the exact zero** (claim 5). Octagon pairs `A`, `B` with leaders `ℓ_B = θℓ_A`, `θ⁸ = 1`
primitive; `ψ(ℓ) = G₅(ℓ, iℓ, r)` with the three singles `r`; `h_y = 2 − η_y²`.
- **Hole identity** `[P]`. `h_A² + h_B² = 4`, because `2θ_B = 2θ_A ± π/2`. So the one-pair values `P_A = −h_B²ψ(ℓ_A)` and `P_B = −h_A²ψ(ℓ_B)` sum to
  `Σ = −h_B²(ψ(ℓ_A) − ψ(ℓ_B)) − 4ψ(ℓ_B)`. Their cancellation is the **rotation tie** `ρ_θ = v(ψ(ℓ_A) − ψ(θℓ_A)) − v(ψ)` of the five-point
  certificate under an eighth turn of its pair.
- **The quarter turn is a lift** `[P]` (§114). Turning the pair by `i` is the lift of its leader, at `e* = n/2`, so `v(ψ(ℓ) − ψ(iℓ)) = v(ψ) + n/2`
  exactly (`6,144/6,144` at `64`, `40/40` at `128`).
- **Dichotomy** `[P]`. If the rotation tie is below `n/2` it is the same for both handednesses: the seed is lift-free with `fe = n/4 + ρ_θ`.
  Otherwise, reading the residues at depth `v(ψ) + n/2` in `F₂`, exactly one handedness has `ρ_θ = n/2`. Its fe is `n/4 + n/2 = 3n/4`, so
  `u = 4` on the skeleton `3n/4 − 4` (review M23: that the skeleton is then exactly `3n/4 − 4` is `[M]`, `40/40`). The other has `ρ_θ > n/2`. Always `min ρ_θ ≤ n/2`. This holds modulo `(R)`: the mixed term stays
  deeper, `[T]` at `64` (`3,072`) and on `40` samples at `128`.
- **The ceiling of (S) is where the handedness switches on** `[M]`. At `128` the shallow rotation tie matches §164's octagon formula on `40/40`:
  `ρ_θ = n/4`, `n/2 − 8d₁` or `n/2`. So `n/4 + ρ_θ` is §164's skeleton, and its ceiling `3n/4 − 4` is the point where the rotation tie reaches
  the lift depth `n/2`.
- **Second order** `[P]` given `[T]` inputs. Expand `F(u, w) = G(a, −au, b, −bw, r) = Σ (u − 1)^j (w − 1)^l H_{jl}` around the exact zero
  `u = w = 1` (§116), with `π = 1 − i` (`v(π) = n/2`). For `u ∈ {±i}`, `u − 1 = −π + s_u π²` with `s_u = [u = −i]`. Then exactly
  `G = π²Ω + R₃`, `Ω = −(H₁₀ + H₀₁)/π + (H₂₀ + H₀₂) + H₁₁ + s_uH₁₀ + s_wH₀₁`. Assume four facts, each `[T]` on all `24` representatives
  at `64`:
  - (T1) `v(H₁₀) = v(H₀₁) = η₁`;
  - (T2) the first-order tie cancels at least `n/2`;
  - (T3) `v(H₂₀ + H₀₂) = η₁`, with `H₁₁` deeper;
  - (T4) the third order is a wall, `v(R₃) = η₁ + 3n/2`.

  Then at depth `η₁` the bracket has at most three terms in `F₂`, and `v(Ω) = η₁` iff
  `[s_u ≠ s_w] = [the first-order tie cancels exactly n/2]`. One handedness is shallow, with `u = 4`. The other cancels at second order, and
  **`b` is the byte depth of that second-order cancellation**, `b = min(v(Λ), v(H₁₁))/8` plus one byte at the tie `16 = 16`, with `Λ` the line
  part (`[T]`, M18's three shapes). The handedness bit is "does the first-order tie stop at exactly half a turn". The third-order wall (T4) caps
  the deep member at half a turn above the shallow one: **`u ≤ n/2 + 4` for two-pair octagons, given (T1)–(T4)**. [X] (review, M23: if
  `v(Ω) = η₁ + n/2`, then `π²Ω` and `R₃` tie and can cancel, so the cap needs a fifth input, no tie at the wall; and (T1)–(T4) are `[T]` at
  `64` only.)
- **Bridge to M20.** `O_{a′} = iH₁₀ + i(w − 1)H₁₁ + π²H₂₀ + …`: the odd part in an octagon point is `i` times the one-pair gradient, at depth
  `η₁ = floor − n/4` on every lift. So the shallow member of every flip sits at `n + v(O_a) = floor + 3n/4`.

**The census** `[T]` (claim 6; scratch `census_lifts64.py` with all `715` seven-point Galois representatives × `128` lifts at `64`, and
`census_lifts128.py` with `8,276` class sets × `128` lifts at `128`). Across them, `0 ≤ u ≤ n + 4`. The maximum `68` is reached at `64` only on the
orbit; the `128` sample reaches `60`, and the exhaustive two-pair census of M22 reaches `68 = n/2 + 4`. The spread of `v` over the lifts of a class
set is at most `n`. `u = 0` whenever `sk ≡ 0 mod 8`. Sorted by the number `p` of quarter-turn pairs:

| level | `p = 0` | `p = 1` | `p = 2` | `p = 3` |
|---|---|---|---|---|
| `64`: sets, max `u` | `64`, `0` | `336`, `0` | `280`, `28` | `35`, `68` |
| `128`: sets, max `u` | `1,085`, `28` | `1,136`, `0` | `5,679`, `60` (`68` exhaustive, M22) | `376`, `36` |

At `128` the sets without a pair carry a lift-independent padding, `u ∈ {4, 12, 20, 28}` on skeletons `36`, `44`. [X] (review, M23: a sample
statement; the §131 zero-pair transients `(1, 5, 17, 41, 49, 97, 101)` and `(1, 5, 9, 33, 37, 49, 81)` have skeleton `44` and `u = 68 / 92`, `68 / 84`
by the lift, `o026mt` claim 4.) It is `≡ 4 mod 8` as the alignment law forces, like the cousins' padding at `64`. These sets are not seeds; the
induction covers them.

**The law this suggests** `[C]` [X] (review, M23: extrapolated from two maxima; at `N = 9` the four-pair seeds have `u = 0`, and a bound growing
with `p` is not uniform in `N`; replaced by M23's `u ≤ e·n/2 + 4`, `e = (5 − s)/2`). On seeds (`p ≥ 2` for `N = 7`),

`u ≤ (p − 1)·n/2 + 4`.

Each quarter-turn pair beyond the first buys at most one more order of the expansion around the exact zero, and every order is worth
`v(π) = n/2`. The bound is attained at `128` with `p = 2` (`68`) and at `64` with `p = 3` (`68`, the orbit). For seven points `p ≤ 3`, so it gives
lemma (U), `u ≤ n + 4`. Its proof is the order-`(p + 1)` wall at every level: for two pairs that is (T4), `v(R₃) = η₁ + 3n/2`. With (S), the
bound at a seven-point birth would be `excess ≤ (3n/4 − 4) + (p − 1)n/2 + 4`.

The prize is not proved.

---

## M22. The lift law of the two-pair seeds at level `128`, every lift: the handedness switch persists, the sizes become cascades, and the largest lift part is `n/2 + 4` `[T]` / `[D]` / `[C]` harness `o026mo`

*Continuing M18 one octave up. M18 closed the lift part `u` of the two-pair top quads at level `64`: cousins carry a fixed padding
`12 − 8P₃`, octagons switch on a size `b ∈ {1, 2, 3}` (an XOR of three relative digits) with one handedness bit. Here every two-pair seed at
level `128` is computed at every lift and the lift part is written as a closed rule.*

**The census** `[T]` (scratch `census2p.py`: all `10,920` two-pair Galois representatives × `128` lifts = `1,397,760` certificates, an
exact numpy port of `Cyc.G`, checked against `Cyc` on random rows and on the M18 data at `64`, which it reproduces on all `7,168`
certificates).
- The lifts act only through the handedness `h` (§131's one bit), on every representative.
- **Off equality, no lift part.** Every seed whose skeleton is not `W − 4` has `u = 0` at every lift (`9,536` representatives, every `W`).
- **The equality bands** (skeleton `W − 4`):

| band | representatives | lift-free | handedness-switched |
|---|---|---|---|
| `W = 72` (`a = 3`, skeleton `68`) | `768` | `764`, `u ∈ {4, 12, 20, 28, 36, 44}` | `4`, `u = 52 + 8b[h = h*]`, `b ∈ {1, 2}` |
| `W = 80` (`a = 4`, skeleton `76`) | `480` | `448`, `u ∈ {4, 12, 20, 28}` | `32`, `u = 36 + 8b[h = h*]`, `b ∈ {1, 3}` |
| `W = 96` (octagon, skeleton `92`) | `136` | none | `136`, `u = 4 + 8b[h = h*]`, `b ∈ {1, …, 6}` |

- **The bound.** `max u = 68 = n/2 + 4` (on `W = 72`, e.g. `(1, 5, 9, 37, 53, 65, 73)`, excess `120 / 136`); at `64` it was
  `28 = n/2 − 4`. The largest excess is `144 = n + 16` (octagon, `92 + 52`). On equality `u ≡ 4 mod 8`, elsewhere `u = 0`.
- **The `W = 80` band** (scratch `w80_cancel.py`, `1,456` representatives × `3` lifts, §173's one-pair test). Dominated seeds are exactly
  skeleton `32`; the cancelling non-equality seeds are exactly skeleton `64 = n/2`, all with `u = 0`; every equality seed cancels. So the
  cancelling band carries a lift part only at equality.

**Coordinates** `[P]`. Write every class as `c = 5^e mod n`, `e ∈ Z/32`. The Galois group (`a ≡ 1 mod 4`) acts by translation of `e`,
multiplication by `i` (a quarter turn, exponent `+ n/2`) is translation by `16`, and `v₂(c − c′) = 2 + v₂(e − e′)`. A quarter-turn pair is
`{e, e + 16}`; two pairs at class offset `v₂ = a` sit at `e`-offset `v₂ = a − 2`. Since translation by `16` flips both orientation bits, `h` is
well defined in any frame fixed up to a quarter turn. Dictionary (class mod `64` of `e`): `0→1, 1→5, 2→25, 3→61, 4→49, 5→53, 6→9,
7→45, 8→33, 9→37, 10→57, 11→29, 12→17, 13→21, 14→41, 15→13`.

**The law** `[T]` (claims 1, 2; scratch `law128.py`, `verify128.py`). Below, singles are read **modulo a quarter turn** (`e mod 16`); the
one exception is marked.

*Octagons* (`W = 96`). Frame: `e(m) = 4`, `m` the edge-midpoint single (class offset `16 mod 32` from the octagon); the octagon sits at
`e = 0, 8, 16, 24`; `e₁, e₂` the other two singles. Then `u = 4 + 8b·[h̃ = h̃*]` with the intrinsic handedness
`h̃ = h ⊕ digit 5 of (m − c₀)`, `c₀` the octagon class below `32`.
- singles at class distance `8` (`e ≡ 2 mod 4`): `b = 1`, `h̃* = [v₂(s₁ − s₂) = 5]`;
- singles at class distance `4` (`e` odd): `h̃* = [v₂(s₁ − s₂) = 3]` (i.e. `e₁ ≢ e₂ mod 4`), and

| `e₁, e₂ mod 4` | size `b` |
|---|---|
| both `1` | `1` |
| both `3` | `2 + [{e₁, e₂} = {3, 11}] + 2·[{e₁, e₂} = {7, 15}]` |
| `o₁ ≡ 1`, `o₃ ≡ 3` | `2` if `o₁ ≡ 5 mod 8`; else `4 + 2·[o₃ = 11] + [o₃ = 7]·(1 + [o₁ = 1])` |

The handedness rule holds in the same intrinsic form at `64` (all `49,152` octagon certificates there) and `128` (all `557,056` class sets × lifts; scratch `oct_hand_check.py`, certificates computed once per Galois representative and carried along its orbit with the lifts).

*Cousins one offset below the octagon* (`W = 80`). Frame: pair `P` at `e = 0`, `Q` at `e = 4 mod 16`; midpoints `μ ≡ 2 mod 4`.
- three midpoints: `u = 20` if `{6, 14}` are among them, else `4`;
- one midpoint and the swapped pair `{8, 12}`: `u = 12` if `μ ≡ 2 mod 8`, else `4`;
- one midpoint and two odd singles `o₁, o₂`:
  - `μ ≡ 2 mod 8`: `4` if `o₁ ≢ o₂ mod 4`; `12` if both `≡ 3 mod 4`; both `≡ 1 mod 4`: `28` if `o₁ − o₂ ≡ 4 mod 8`, else `20`;
  - `μ ≡ 6 mod 8`: `4` if `o₁ ≡ o₂ mod 4`; otherwise, with `p₁ ≡ 1`, `p₃ ≡ 3 mod 4`: `20` if `p₃ ≡ 3 mod 8`, `28` if `p₁ ≡ 5 mod 8`, and
    else **handedness-switched**, `u = 36 + 8b·[h = h*]`, `b = 1 + 2·[p₃ − μ ≡ 1 mod 16]`, `h* = [p₁ ≡ 9 mod 16]` (`h` read after
    multiplying by `5^{−e(P)}`).

*Cousins at the same offset* (`W = 72`). Frame: `P` at `e = 0`, `Q` at `t ∈ {2, 6} mod 16` (two Galois types at `128`, one at `64`);
midpoints are the odd `e`.
- one midpoint `o` (the other two singles cancelling): `u = 12` if `o ≡ t/2 mod 4`, else `4` (M13's bit, unchanged in size);
- three midpoints, `n₁ = #{o ≡ 1 mod 4}`:
  - `t = 2`: `4` if `n₁` odd; `n₁ = 0`: `20` if the missing class of `{3, 7, 11, 15}` is `≡ 7 mod 8`, else `28`; `n₁ = 2`: with `o₃ ≡ 3 mod 4`,
    `20` if `o₃ ≡ 3 mod 8`, else `28 + 8·[the other two = {5, 13}]`;
  - `t = 6`: `4` if `n₁` even; `n₁ = 1`: with `o₁ ≡ 1 mod 4`, `20` if `o₁ ≡ 5 mod 8`, else `28 + 8·[the other two = {7, 15}]`; `n₁ = 3`: `20`
    if the missing class of `{1, 5, 9, 13}` is `≡ 1 mod 8`; else the singles at `1, 9 mod 16` form an eighth-turn pair and **its sign
    decides** (the one exception to quarter-turn periodicity): `u = 44` if `e(9) − e(1) ≡ 8 mod 32`, and `u = 52 + 8b·[h = h*]` if
    `≡ 24`, `(b, h*) = (2, 1)` / `(1, 0)` for the third single at `5` / `13 mod 16`.
- Measured from the quad's centre `t/2` with `Q` placed at `+2 mod 8`, the two types obey the same rule on `70` of the `72` shared shapes;
  they differ exactly on the eighth-turn-pair case (`28` against `44` / `52 + 8b`).

Exact on all `1,397,760` census certificates, on `20,000` random Galois images (class set and lifts moved together), and on `2,400` fresh
certificates of `600` random class sets with random lifts (none mismatched). The harness `o026mo` re-checks `22` named representatives, one per
`(W, skeleton, u-values)` class, at all `128` lifts with the reference `Cyc` (`2,816` certificates, about `35 s`).

**What persists from level `64`** `[T]` / `[D]` (claim 5).
- *The handedness switch persists.* Lifts still act through one bit. The deep handedness is still one XOR. In a Galois-invariant form, valid at both levels for singles at class distance
  `4`, it reads `h ⊕ d_{M−2}(m − c₀) = [v₂(s₁ − s₂) = 3]`.
- *The sizes do not stay XORs.* At `128`, `b` (octagons) and the paddings (cousins) are **cascades**: a base plus byte steps, each switched by
  an AND of digit conditions on one single. They are not affine, and not quadratic, in the relative digits. An `F₂`-rank test fails in
  class and in log coordinates (scratch `bitmask_test.py`, `bitmask_cls.py`); the same test recovers M13's bitmask at `64`. This is §131's
  "cascade of bits", now closed at `128`.
- *Cousins are not all lift-free at `128`.* `4` of the `768` equality orbits at `W = 72` switch with the handedness, all on the quad type
  `t = 6` (the two types `t = 2, 6` merge into one at `64`) with an eighth-turn pair among the singles (`(1, 5, 9, 37, 53, 65, 73)`: `52 / 68`; `(1, 5, 9, 21, 37, 65, 73)`: `52 / 60`).
  The bit that switches the padding on (the parity of the midpoint singles' `e`-digit `1`, M13's `P₃`) is unchanged. On the one-midpoint
  shapes the size is unchanged too, while three midpoints grow from one byte to two to four.
- *Under the octave dilation* `e ↦ 2e` [X] (review, M23: `e ↦ 2e` squares the classes in log coordinates; it is not M4's dilation `k ↦ 2k − 1`), the level-`64` octagons become the level-`128` octagons with singles at class distance `8`. All of
  them have `b = 1` and the opposite deep handedness. The large sizes (`b` up to `6`) are carried by singles at class distance `4`, which
  only exist from `128` on. The level-`64` cousins dilate into the `W = 80` band. On `(μ, 8, 12)` the value is unchanged (`12 / 4`); on
  three midpoints deep and shallow swap and the deep value grows (`12 → 20`).
- *Quarter-turn invariance.* Moving a single by a quarter turn never changes `u`, except in the `W = 72` eighth-turn case. The lift part
  is a function of the singles' classes mod `n/2`, i.e. of the folded singles.

**Reading** `[D]`. At `128` the two-pair seeds behave as follows:
- every lift dependence is the handedness bit;
- every equality seed carries a padding `4 + 8β`;
- β is a short cascade read off the folded singles in log coordinates.

The bound `u ≤ n/2 + 4` is attained, and it is exactly M21's conjectured `(p − 1)·n/2 + 4` for `p = 2` pairs, with room against lemma (U)'s `n + 4`; M21's second-order expansion explains it for octagons as the third-order wall, given (T1)–(T4) (review M23: the `128` maximum is on a `W = 72`
cousin, not an octagon, and the wall argument is `[C]`, M21). Whether the cascades have a closed generating rule at every level
(the octave map does not preserve them) is open. So is a proof of the switch bit `[C]`. The prize is not proved.

---

## M23. The common mechanism: a seed is a small opening of an exact zero. Closing its quarter-turn pairs into diameters kills the certificate, each pair opens by a right angle worth half a turn, the right angle's orientation is the lift, and the lift part measures how closely the opened seed stays to the zero `[P]` / `[D]` / `[C]` / `[X]` harness `o026mt`

*At the user's request the four lanes stopped computing and each wrote its intuition: the mechanism as a picture, the law it believes, the one
lemma, and what is guesswork. The four pictures are one picture. This section states it, with the pieces that are derived, and applies the
second review's corrections to M20–M22 (marked inline "review, M23").*

**The picture** `[D]`. A seed has more than `(N − 5)/2` quarter-turn pairs and `s ≤ 3` singles (§§176, 182). Swing the second point of each
pair back by a quarter turn and it lands on the antipode of the first, so the pair becomes a diameter. The certificate cannot see a diameter
except through its hole factor `h = 2 − η² = −η(x²)` (§116). Once enough pairs are diameters, the certificate is exactly zero. **The seed is
that exact zero with each pair opened from a straight angle to a right angle.**

**The order of the zero** `[P]` (claim 1).
- By §116, `G_N(x, −x, rest) = −h²G_{N−2}(rest)`, and `G_m = 0` for odd `m < 5`, since there are no committees. So closing `m` pairs leaves
  `G_{N−2m}`, and `G` vanishes iff at most `e − 1` pairs stay open, where
  `e = (5 − s)/2`: `e = 1` with three singles, `e = 2` with one single, for every `N` and `p`.
- In the opening variables `t_j = u_j − 1`, a polynomial that vanishes whenever at most `e − 1` of the `t_j` are nonzero has only monomials in
  at least `e` distinct `t_j`. So `G` vanishes to order `≥ e`.
- Its order-`e` part is the signed sum over the `C(p, e)` minimal openings (§176). Each term is the five-point certificate of the singles and
  `e` opened pairs, weighted by the quarter-turn factors `η(x⁴)` of the closed pairs. A peer measured that the remainder is deeper than this
  sum on `131` of `135` random seeds (§182 claim 7, `[M]`). (Review 3: exactly, a closed pair contributes `−η(x²)²`, which agrees with `η(x⁴)`
  only mod `2`, and the true `G₅` of an opening adds order-`e + 1` terms; the identification holds modulo order `e + 1`.)
- The skeleton is this order. [X] (review 3: an order is not a depth, which is order × `n/2` plus the coefficient's valuation, and a higher
  order with a cheaper coefficient can lead; that the order-`e` part leads is (D), proved for two and three pairs, so this is `[P]` given (D).)
  The parity law of openings is its `F₂` count.

**A right angle is half a turn, and its orientation is the lift** `[P]` (claim 2).
- At `u = −i` or `u = i` the opening is `t = −π + s_uπ²`, with `π = 1 − i` and `v(π) = n/2`.
- Lifting one point of the pair turns the right angle over (§114: `{x, ix} ↦ {−x, ix}`), and that flips `s_u`.
- The two orientations differ by `2i`, which has depth `n`, so they agree to first order in `π`. Hence the orientation enters one order
  above the leading part. This is why the lift part sits on top of the skeleton, and why lifts act only through the relative orientation of
  the pairs (the handedness, §131, M18). (Review 3: proved only in the weak form, the orientation-dependent part lies `n/2` below the
  order-`e` lower bound, not below `v(G)`; on odd ties that bound is attained, which is §187's `u = 0`; on even ties the strong reading is
  (W) itself. And "only through the handedness" also needs the singles to be inert, which is `[T]` once `fe ≥ 3n/4`.)
- It also explains the alignment (M21): the shallow orientation lands one order up, plus the half-byte.

**The octagon: Pythagoras and the folded eighth turn** `[P]` / `[D]` (claim 3).
- Pairs an eighth turn apart have `b⁴ = −a⁴`. So `η(a⁴) + η(b⁴) = 0`, i.e. `h_A² + h_B² = 4`: the hole factors are the two legs of one right
  triangle. The two minimal openings tie, and their difference is the rotation tie of M21: the five-point certificate compared with itself
  after an eighth turn of its pair.
- At the diameter the five-point certificate sees the pair `{y, −y}` only through the folded point `Y = y²`, apart from a weight `y⁻⁷`. So an
  eighth turn of the pair is a quarter turn of `Y`. (Review 3: stated by lane L2, not proved here; `[D]`.)
- Lane L2 derives the rotation tie as a parity count by levels `[D]`. It is a derivation in the first two cases for `n ≥ 64`, confirmed
  `60/60` at `64` and `30/30` at `128`, but not yet written out here:
  - at depth `n/4` the count is `1 + (number of singles at edge midpoints)`. If it is odd, the tie stops there: skeleton `8Q`;
  - if exactly one single is a midpoint, the count moves to `n/2 − 2e_max`: skeleton `12Q − 8d₁`;
  - if the remaining two singles are equal, it reaches `n/2`. That is the depth of the quarter turn, i.e. of the lift, and exactly one
    handedness stops there.

  So §164's octagon formula and the handedness switch are one count. The ceiling `3n/4 − 4` of (S) is where the rotation tie meets the lift
  depth.

**The lift part as contact with the zero** `[D]` (lane L1). Draw the two openings `(u, w)` around the double zero `(1, 1)`.
- `v(G)` at a corner `(±i, ±i)` is the corner's 2-adic distance from the zero curve of the opened family `F(u, w)`.
- *The skeleton* is how far the diagonal (the swap of the two openings) is tangent to that curve.
- *The handedness* decides which corner sits on the curve's side at second order.
- *The size `b`* is the number of further bytes for which the curve keeps following the corner. The corner's coordinates `−π + sπ²` have no
  digits past `π²`, so any further contact must come from the curve itself. A first disagreement is a valuation, so `b` is a **cascade**
  (a base plus byte steps, each switched by an AND of digit conditions). The XOR formulas of M13 and M18 are its first one or two steps,
  which is all that fits at `64`.
- Moving a single by a quarter turn perturbs the curve beyond the cascade's reach, so `b` depends on the folded singles. The eighth-turn
  exception of M22 is a pair among the folded singles, i.e. the lift-change lemma one level down.

**What in this lane is fitting, not mechanism** `[D]` (all four lanes agree):
- the XOR formulas of M13 and M18 (truncated cascades);
- M19's per-family constants;
- the values of the orbit's cascade (M21's frame is proved, its table is read off data);
- every residue list of M22 (valuation tables written as conditions in a chosen frame);
- the octagon `h*` rule (it flips under the squaring of classes);
- the inputs (T1)–(T4) and (R) of M21;
- M21's `(p − 1)n/2 + 4` `[X]`.

**The law, by derivation** `[C]` (review 3: the count also assumes that whenever `u > 0` the shallow orientation sits at the order-`e + 1` level,
which is M21's `[M]` observation; without it `u` could reach about `(e + 1)n/2`; and it concerns even ties only, since `u > 0` only on even ties
of the minimal openings, §187). The orientation enters at order `e + 1`, and the deep orientation can cancel only as far as the opened family
can follow the zero. If that room is `e` orders, the wall is at order `2e + 1`.
- For two pairs the wall sits at order `3` (M21, at `64`).
- On the orbit lane L3's three-variable expansion has the `u = 68` lifts cancelling through Hasse order `5` (lane L3's phrase; with a wall at order `5` its meaning is unclear until the grading is fixed). Its remainders are not graded by
  `n/2` per Hasse order, though, so the right grading (`π`-adic in `t = −π + sπ²`) is still open.

The count of orders gives

`u ≤ e·n/2 + 4`  at a seed's birth,  with `e = (5 − s)/2 ∈ {1, 2}`.

Since `e ≤ 2` for every seed of every `N`, this is lemma (U), `u ≤ n + 4`, **uniformly in `N`**. It is not a bound that grows with the number of
pairs: the order of the zero depends only on how many singles are left.

| `e` | `N = 7` at `64` | `N = 7` at `128` | `N = 9` at `64` |
|---|---|---|---|
| `1` (`s = 3`) | max `u = 28` | max `u = 68 = n/2 + 4` (M22, a `W = 72` cousin) | max `u = 12` |
| `2` (`s = 1`) | max `u = 68 = n + 4` (the orbit) | max `u = 36` (§131, exhaustive) | max `u = 0` |

The `N = 9` column is a peer's exhaustive census (§§173, 187; [X] §182). (In §187 the letter `e` names the opening's energy, not this order.) The zero-pair transients of claim 4 (`u` up to `92` at `128`) are not seeds; the
induction carries them.

**The one lemma** `[C]`. **(W) The wall at the exact zero.** In the expansion of a seed around its exact zero, the terms that depend on the
orientations cannot cancel past order `2e + 1`.
- For two pairs (`e = 1`) this is (R) (the mixed second derivative `∂_u∂_wG` at the zero is deeper than `floor + 3n/4`), together with the
  absence of a tie at order `3`.
- Why (R) should hold (lane L2). In characteristic `2`, `∂_u∂_wG` at the exact zero is a Frobenius square `δ²X²` with `X` a five-point Pell
  coordinate (§§175, 184, 186), and a square cannot be shallow. (R) is the transfer of that identity to precision `3n/4 + 1`, just past the
  carry-free range of §154.
- Lane L3 proposes the same statement in another form: a fold-norm lemma. The product of a pair point's two lifts sees that point only
  folded. There the pair is antipodal, and §116 factorises the certificate exactly.

**The proof, in five steps** `[D]` (lane L4).
1. The depth frame: the fold law and the exact committee expansion.
2. The zeroth order: the five-point lemma and the parity law.
3. The exact zero and its openings. The certificate is a Taylor series in the openings, read in `F₂`: order `e` is the skeleton, the orders
   above it are the lift part.
4. The octave rule, which carries everything across levels (§§177, 179).
5. The bounded-order lemma (W) at the exact zero, uniformly in `N` and `n`. This is the true obstacle; (S) past `3n/4` and (U) are both this
   one statement. [X] (review 3: (W) bounds only the orientation-dependent terms; (S) past `3n/4` is the orientation-free part of an even tie,
   (E′) and (C) of §178, about which (W) says nothing. The minimal common form is the even-tie bound in depth, (ET): for every seed and lift,
   `v(G) − (4N + n + e_lead) ≤ κn + c` with `κ`, `c` independent of `N`, `p` and the lift (`e_lead` the energy of the leading opening, §187). (ET)
   gives the bound `B(n)` and hence nonvanishing; (S) past `3n/4` is its orientation-free part and (W)/(U) its orientation-dependent part. The
   data give `κn + c ≤ 2n − 16` for seven points and `72` for nine points at `64`.)

The prize is not proved.

---

## M24. The seed between two octaves: the exact decomposition over open pairs, the rotation tie proved by levels up to one mixed wall, the octave dilation and the shallow base as a series over the rungs, and where the fold cannot reach `[P]` / `[T]` / `[D]` / `[C]` / `[X]` harness `o026my`

*The user asked that the proof follow the fold (inductive, recursive, periodic), with the lanes reused and every result derived first. This section
banks the lanes' third and fourth rounds. Notation as in M23: a seed has `p` quarter-turn pairs, `s` singles and order `e = (5 − s)/2`, and
`u = fe − sk`.*

**The decomposition over open pairs** `[P]` (claim 1; lane L3). For a set `J` of pairs let `G_J` be the certificate with the pairs outside `J` closed
into diameters, and let `Δ_J = Σ_{K ⊆ J} (−1)^{|J∖K|} G_K`. Then:
- `G = Σ_J Δ_J` exactly (inclusion–exclusion);
- `Δ_J = 0` when `|J| < e` (M23);
- `Δ_J` vanishes whenever a pair of `J` is closed, so it carries one opening, of depth `n/2`, for each open pair;
- for `|J| = e`, `Δ_J = G_J` is the product of the closed pairs' `−h²` and one five-point certificate, at its exact depth `28 + n + E` at every
  lift (the five-point lemma).

Flipping the orientation of an open pair moves a minimal `Δ_J` by exactly `n/2`; flipping a closed pair does not move it (`384/384` on the orbit).
**The right grading of the expansion around the exact zero is the number of open pairs, each worth half a turn**, not the Taylor degree.

**The rotation tie, proved by levels** `[P]` given (R) (lane L2; scratch `finite_checks.py`, `confirm_theta.py`). For a two-pair octagon seed,
- the first-order coefficient sits exactly `n/2` above the five-point certificate at every level;
- the huddle ratio moves by `≥ n/2 + 20` under the eighth turn (from 38.5's coefficients, recomputed exactly);
- a single at an edge midpoint cancels the weight to depth `n/2` (a finite check in `Q(ζ₁₆)`, so valid at every level);
- two singles at equal distance cancel to `n/2`;
- the quarter turn of a pair moves it by exactly `n/2`, read off 38.5 without §114's unproved step.

Hence `ρ = n/4` when the number of midpoint singles is even, `ρ = n/2 − 2e_max` with one midpoint and the other two singles different, and
`ρ ≥ n/2` otherwise. In the last case exactly one handedness stops at `n/2`.

Given (R), the excess is `n/4 + ρ`. That is §164's octagon formula in the true model, together with the handedness switch. So the two-pair
octagon seeds have skeleton `≤ 3n/4 − 4` at every level, given (R) and `u ≥ 0` (`[T]`): `n/4` from the cheapest committees plus `n/2` from the
lift depth.
- **(R)**, the mixed wall: `v(M) > floor + 3n/4`. In the committee form the four cheapest terms sit at `floor − n` in `K` and must cancel by
  `3n/4 + 1`. Its characteristic-2 version is `2d > E_min + n/4` (`d` the depth of the folded five-point Pell coordinate), which is open. The
  termwise transfer holds to `floor + min(7n/8, n − 16)`, which is enough for `n ≥ 128` and one tick short at `64`. A peer measures
  `v(M) = 2n + 28 + 2d_l + 2d` on every seed with `d < n/2` (§189).
- **The deep side of (W) for `e = 1`** `[C]`. The exact class sums show that the leading terms of `π²Ω` and `R₃` always cancel in `F₂`, so the
  no-tie input cannot come from leading terms. It reduces to two statements:
  - NT₁: the two same-handed values do not split at the cap;
  - NT₂: the second-order bracket never stops at exactly half a turn while the third order sits at `η₁`.

**The zero curve and the shallow base** (lanes L1, L3).
- *Slope equation* `[P]`. Dividing `G = 0` by `t_A` gives `t_B/t_A = −h_B²Q_A(u)/(h_A²Q_B(w) + t_A K)`. At the double zero the slope depends on the
  folded points only.
- *The shallow base* `[P]`, given that orientation corrections inside `Q` and `K` lie deeper than `n/2`:
  `u_shallow = n/2 + 4 − 2^{a+1}`, with `W = n/2 + 2^a`. This derives M22's `52`, `36`, `4` and level 64's `4`.
- *The same base from the open-pair layers* `[D]`. The minimal openings sit at `mo = n − W` (an energy count, `[P]`). The shallow member sits at
  `mo + n/2` (observed). And `sk = W − 4`.
- *The base as a sum over rungs* `[P]` (claim 3):

  `u_shallow = 4 + Σ_{j=1}^{d} n/2^{j+1}`,  `d = M − 2 − a`,

  one term for each octave between the pairs' own scale and the quarter turn, a geometric series bounded by `n/2 + 4`.
- *Why sizes are cascades* `[D]`. The contact is a product of chord units, whose binary digits are Lucas ANDs. Sums at one depth are XORs, and the
  first nonzero digit is the size.
- *Lemma (R) fails on cousins* `[T]`. There `v(K) − η₁` is `−8` at `64` and down to `−40` at `128`, so the mixed term enters at leading order.

**The octave dilation** `[P]` / `[T]` (claim 2; lane L1). Let `D` send `k` at level `n` to `k² mod 4n` at level `2n` (classes `c ↦ c²`).
- `D` doubles every chord valuation (`v₂(k² − k′²) = v₂(k − k′) + 1` for odd `k`, `k′`) and maps quarter-turn pairs to quarter-turn pairs with their
  orientations.
- On equality seeds `sk(DX) = 2sk(X) + 4` (`56/56` at `64`). The shallow base is homogeneous: `base(2n, a + 1) − 4 = 2(base(n, a) − 4)`. The
  alignment half-byte is not scaled (M21), and the octagon base `4` is the fixed point.
- Individual lift parts do not simply double; each octave brings a new sum-angle digit. The octagon `(9, 13, 29, 37, 45, 49, 61)` goes from
  `{4, 28}` to `{4, 12}`; the cousins `(1, 5, 9, 29, 37, 57, 61)` and `(1, 9, 33, 37, 41, 45, 53)` go `12 → 4` and `4 → 20`. On all `24` level-`64`
  octagons `D` swaps the deep and shallow handedness at every lift and gives `b = 1`.
- Up to Galois, `D`'s image is exactly the configurations whose class differences are all divisible by `8` `[P]`. So the level-`128` maxima, which
  have class distance `4`, are new at their level: **each octave has its own new seeds.**

**Where the fold cannot reach a seed** (claim 4).
- `[X]` The shortcut "a seed is the tie `A = I·B` of §179" is false. The model has no level relation (`xⁿ = 1 + πⁿ`). Measured: `ord(A + IB) − ord B`
  is `n/2` on the octagons and the `W = 72` cousin, `22` on the orbit and `30` on a cousin.
- `[P]` (lane L2, model). `ord(A + IB) − ord B = n/2 + ½[ord(T_Y + B_Y) − ord B_Y]`, where `T_Y` is the folded seed's first-order opening term. The
  doubled-letter factorisation `A + B = σ_p²·Φ(singles)` (checked `1200/1200`) is §116 in characteristic `2`. It vanishes for one or three
  singles, which re-derives `e`.
- `[P]` In the true ring the fold of a seed is an exact zero, so the octave law gives no recursion at a seed. Over `Z₂`, `G(X)² = G(X²) −
  (1 + i)G₁(X²) + 2Δ(X)`; at a seed both `G₀(X²)` and `G₁(X²)` vanish, and the identity is empty (lane L3). The obstruction is that `±i` is not a
  Teichmüller point (`v(i² − i) = n/2`): no Frobenius lift fixes the right angle, so a seed's excess has to come from the expansion at its birth
  level.

**The induction along the fold** `[D]` (lane L4).

`P(n)`: every admissible `X` at level `n` has `G(X) ≠ 0` and

`ex(X) ≤ [E_min(T(X)) − E_min(X)] + H_n(X) + B(n_T)`,

where:
- `T(X)` is the end of the fold chain: the first seed, at its birth level `n_T`, or five points;
- the energy bracket telescopes to at most `5n/4 − 64` (§182);
- `H_n < n` is the excess hidden by the folds, half a turn per level (§179, carry-free); [X] (§194: the half turn per fold is an artifact of the
  twisted model; with the twist-free transfer `v(G) = n + ord D(q₁q₂)` the fold conserves the excess exactly wherever the transfer holds, so
  `H_n = 0` there, `[T]` off three-pair configurations);
- `B` is the seed birth bound, the only place `N` enters.

The dilation gives `B(n) ≤ max(2B(n/2) + 4, B_new(n))`, so **only the seeds new at their level need a direct bound**. The lane recommends running
the induction in `Z[ζ_{2n}]/4`:
- lifts are visible there;
- seeds fold to honest zeros;
- the octave law gains a single carry term;
- a binomial count suggests the length-`2` model is exact below `13n/8` `[D]`. The orbit at `64` (`112 > 104`) is covered by the exhaustive census.

The single open statement is the even-tie bound at seeds new at their level, together with the model–truth transfer there: (ET) + (TS).
Peer §190 gives the tie's combinatorics: an even tie of openings is resolved by the `(1 + z)`-adic order of its generating polynomial over `F₂`,
whose Lucas digits are the cube moves.

**Status.** Proved at every level:
- the open-pair grading;
- the order of the zero;
- the rotation tie up to (R);
- the octave dilation's action;
- the periodicity of the shallow base.

Open:
- (R) (model inequality `2d > E_min + n/4`);
- NT₁ and NT₂ (deep side);
- the three-pair lead;
- (ET) + (TS) at seeds new at their level.

The prize is not proved.

---

## M25. The lift part as a carry of the fold, the seeds new at each level, and one remaining lemma: a seed's certificate is at most half a turn deeper than its fully open piece `[P]` / `[T]` / `[D]` / `[C]` / `[X]` harness `o026mz`

*Rounds 5–7 of the four lanes, continuing the fold induction of M24.*

**The fold is a Frobenius lift** `[P]` (claim 1). On Laurent polynomials in the points, `φ(x) = x²` is a Frobenius lift, `φ(P) = P² + 2δ(P)`. Its
2-derivation `δ` is explicit on every letter:
- `δη = −1`, because `η(x²) = η² − 2`. The fold's carry is the `−2` of the double-angle formula `2cos 2θ = (2cos θ)² − 2`.
- `δx̄ = 0`, `δξ = ξx̄`, and a chord has `δ(x_s ± x_t) = ∓x_s x_t`, an exact unit.
- Mod `2`, `δ(e_k) = Σ_{j≥1} e_{k−j}e_{k+j} + (N − k + 1)e_{k−1}²` for the elementary symmetric functions of the letters.

**The octave law with one carry** `[P]` (claim 2; lane L4). With `H = G/2 = i(Π − κΠ)` (M2),

`H(X²) = H·(Π + κΠ)(X) + 2i(δΠ − δκΠ)(X)`  exactly in `Z[ζ_{2n}]`.

Mod `2` this is §179's carry-free law. At a seed `H(X²) = 0`, so `Π(X²) = κΠ(X²)` and `H·(Π + κΠ) = −2i(δΠ − δκΠ)`; this carry identity replaces the
false tie `A = I·B` of M24. The floor excess is read off the carry, `excT = max((c + n)/2, c) − 4` with `c = v(δΠ − δκΠ) − 2v(Π)` (`[T]`, `12` seed
rows), and the whole lift part sits inside `δΠ − δκΠ`.

But at a seed `δP = (P(X²) − P²)/2 = −P²/2`, so the second Witt component carries nothing beyond the first. [X] The route "(Z4) as a
characteristic-`2` statement about `δP₁`" fails for this reason: the second component's first digit sits at `2·ex`, beyond one turn at every seed
tested. **The information sits in the committee units read to two binary digits** (lane L4):
- the first layer is §154's square-wave sum, which gives the skeleton;
- the second layer is the units' second digits, which give `u`.

The lift-sensitive ones come from the cross weights `K = 1 + 2x_t/(x_s − x_t)`. Their second digit sits at relative depth `n − ν`, which is
`n/2` for a quarter-turn partner, and flips sign when `x_t` is lifted. Both layers are committee sums over the same five-point sets, and both
fold by squaring (`[C]` as a complete description, (ET₂)).

**Two-pair seeds in committee terms** `[P]` / `[T]` (claim 3; lane L4; §189's split `G = O_a + O_b + M`).
- Of the `21` committees, the four cheapest take one point of each pair and cancel as an even count. There is one opening per pair, six
  committees with one whole pair, and three with both.
- `O_a` is exactly the opening committee of pair `A` with pair `B` closed: closing `B` kills every committee that meets it.
- `M` does not feel the lift up to `v(M) + n/2`, since every one of its monomials holds both openings. Flipping an opening moves it by exactly
  `v(O) + n/2` (§114). So the shallow member sits at `v(O) + n/2`.
- **Every deep lift is an O–M tie** `[T]`. The openings' tie remainder meets the lift-independent mixed term, and `G` cancels past it.
  [X] (lane L1, all two-pair equality representatives at every lift: at `64` the deep lifts split `512` led by `M`, `512` led by the openings,
  `512` O–M ties; at `128`, `1,024` / `7,680` / `2,304`, plus `256` shallow and `5,632` lift-free ties. The rows below are ties; the statement holds
  on them, not on every deep lift.)
  - On the octagon `(9, 13, 29, 37, 45, 49, 61)` at `64` the tie is at floor `+ 64` and `G` is `8` past it.
  - On M22's maximum row `(1, 5, 9, 37, 53, 65, 73)` at `128` every lift ties at floor `+ 80`, and `G` is `40` or `56` past it.
  - So §189's cap `μ − skeleton` bounds only the shallow member (corrected in §190's addendum).
- [X] "The two deep corners agree up to a unit to depth `n/2 + v(M)`" (stated in lane messages, never banked) fails. On
  `(1, 5, 9, 17, 29, 33, 49)` they agree only to floor `+ 80` (`84` at another lift of the singles), against `96`.

**Three pairs: every value is a piece or a layer** `[P]` / `[T]` (lane L3, the orbit at `64`). The open-pair pieces sit at:
- `Δ_AT` and `Δ_BT` at `16 = mo` (an opening trades the octagon's cross chord for a pair chord);
- `Δ_AB` at `72`;
- `Δ_ABT` at `80`.

Flipping one open pair moves `Δ_AT` and `Δ_BT` by `n/2`, `Δ_AB` by `n/2`, and `Δ_ABT` by `n/4` (pairs `A`, `B`) or `n/2` (pair `T`). That gives
orientation layers at `48`, `104`, `96` and `112`. **Every floor excess of the orbit, `48, 80, 96, 104, 112`, is one of these depths or layers**, and
the wall `112` is the `T`-layer of the fully open piece. [X] "Each closing step costs exactly half a turn" fails: the pieces' depths beyond `|J| = e`
are not pinned (`v(Δ_full) − mo` ranges over `16`–`64` for two pairs and `56`–`104` for three at `64`).

**The seeds new at each level** `[P]` (lane L1).
- Up to Galois, the octave dilation `D` (M24) reaches exactly the configurations whose class differences are all `≡ 0 mod 8`.
- Folded down to the `8`-clock, an old seed lands on one of `ζ₈`, `−ζ₈`, while a new seed uses both and so contains a chord of `4` ticks.
- Among two-pair seeds there is one new family per pair scale, `log₂ n − 4` in all.
- Under pure dilation `fe(DX) = 2fe(X)` exactly: the half-byte `+4` of the skeleton and `−4` of the lift part cancel.
- Given two caps that hold on all two-pair representatives at `64` and `128` but are not derived `[C]`, the new two-pair seeds have
  `fe ≤ 9n/8` (`72` at `64`, `144` at `128`, attained by octagons). The octagons have `b ≤ 3n/64` (`3` at `64`, `6` at `128`, attained). The
  caps are:
  - `u ≤ n/2 + 4`;
  - `contact ≤ n − ν_max`.

  With `ε_D ≤ 0` (dilated seeds never exceed doubling, observed), the recurrence of M24 then gives `B(n) ≤ 9n/8` for two-pair seeds at every level
  `[D]`. [X] (lane L1: per seed `ε_D ≤ 0` fails, `fe(DX) − 2fe(X) = +8` or `+16` on `2,560` of `35,840` dilations, exactly the classes with
  `u = 4`; the max form holds, the largest dilated excess at `128` is `104 < 2B(64) = 144`, so the recurrence `B(n) ≤ max(2B(n/2), B_new(n))`
  survives; per seed the data fit `fe(DX) ≤ 2fe(X) + 16·[u(X) = 4]` `[C]`.) Three-pair seeds go beyond it (the orbit's `112 = 7n/4` at `64`).

**The remaining lemma** `[C]` (claim 4; lanes L3, L4). **(W*) A seed's certificate is at most half a turn deeper than its fully open piece:**

`v(G) ≤ v(Δ_full) + n/2`,

where `Δ_full` is `M` for two pairs and `Δ_ABT` for three. In words, the smaller pieces (certificates of the smaller seeds, one pair closed, §116)
can cancel the fully open piece by at most half a turn.
- `[T]` On all `315` seed representatives at `64` (`4,095` certificates, including each seed's deepest lift) and on `7,500` certificates of `1,500`
  sampled seeds at `128`. For two pairs it holds exhaustively: on all `56 × 128 = 7,168` lifted equality seeds at `64` and all
  `1,384 × 128 = 177,152` at `128` (lane L1), with `v(M) = 2n + 28 + 2d_l + 2d` exact on every representative and slack at least `24` (`64`) and
  `8` (`128`) on the deep lifts. The cancellation past `M` at O–M ties is at most `56` (`W = 72`), `8` (`W = n/2 + 16`) and `16` (octagons) at `128`. It is tight on the orbit (`80 + 32 = 112`) and re-checked here on the orbit at all `128` lifts.
- For two pairs the gap is one residue in `F₂` at depth `v(M) + n/2`: the openings' orientation-free third-order coefficient plus the
  orientation digit at `n/2`. The lemma holds iff that residue is nonzero (lane L4). The deep cancellation past `M` is `8`, `8` and `56` on three
  rows, against `n/2 = 32`, `32`, `64`.
- With (W*) the seed's excess is the fully open piece plus at most half a turn. For two pairs the fully open piece is `M`, of depth
  `2n + 28 + 2d_l + 2d` (§189): a five-point quantity of the **folded** set, read one level down. **That is the fold recursion for the lift
  part: half a turn at the seed's own level, on top of a square of the folded configuration's five-point Pell depth.**

**Status.** Proved:
- the δ-ring structure of the fold, and the exact octave law with one carry;
- the committee anatomy of two-pair seeds;
- the classification of the seeds new at each level;
- the exact doubling of the excess under dilation.

Open:
- (W*), at two pairs a single `F₂` residue;
- the depth of the fully open piece at every level (§§184, 185, 189: proved in characteristic `2`, transfer measured);
- the two caps for new seeds;
- (ET) for ties of three or more openings.

The prize is not proved.

---

## M26. The mixed term is a five-point square of the folded set: the folded Pell law by folding the pair into a doubled letter, the depth law of the mixed term, the floor as the folded set's energy, and what (W*) gives and does not give `[P]` / `[T]` / `[D]` / `[C]` harness `o026nd`

*Rounds 5–7 of lanes L1–L3, continuing M25. The fold recursion now reaches its first base case: for seven points every depth in a two-pair seed is
a quantity of one five-point set, the folded one.*

**The folded Pell law, proved by folding** `[P]` in the carry-free model (claim 1; lane L2). Take the folded five-point set
`F = {x_a, x_b} + r` (each quarter-turn pair collapsed to its leader). Folding `F` another `log₂(n/dl)` times brings `x_b = θx_a` onto `x_a`, so the
pair becomes a doubled letter opened by `π^{dl}`. The doubled-letter factorisation (§116 in characteristic `2`, M24) and Frobenius then give

`q₁(F) = η_a² q₁′(r) + π^{dl} η_a Σ η_jη_k(η_a + η_l)² + O(π^{2dl})`,

so **`d ≥ min(E(r), dl + 2e_min, 2dl)`**, with equality `d = E(r)` when `E(r)` is the unique minimum. For octagons (`dl = n/4`) this proves M24's
mixed wall (R) in the model, with margin `n/2 + 2d − 2S − E(r) ≥ 16`. In the true certificate (R) then rests only on §189's transfer identity
(see the next paragraph). Lane L2 also corrects its own round-3 target by one turn: with `v(M) = 2n + 28 + 2d_l + 2d`, (R♭) is
`2d_l + 2d > E_min − n/4`.

**The depth of the mixed term** (claim 2; lane L1). **(M5):** on every seven-point two-pair seed at skeleton `W − 4`, at every lift,

`v(M) = 2n + 28 + 2d_l(F) + 2d(F)`.

- `[T]` Exact on all lifted equality seeds at `64` and `128`. §189's deviations `−8`, `+8`, `+24` come from non-equality seeds (where `u = 0`).
  The only folded top quad that can occur at equality (`d_l = n/8`) has deviation `0`.
- `[P]` The reduction:
  - `M = −2(O_a + O_b) − O_a(κ_A − 1) − O_b(κ_B − 1) + Σ₁₉`, and in characteristic `2` the square `δ²X²` is carried by the mixed difference of the
    four committees that take one point of each pair;
  - these four have the same chord-level profile (`x_a′ = ±ix_a` has the same closeness to every other point), so §154's chord carries
    multiply their mixed difference by one common factor and do not move its valuation.
- Open: the same statement for the second digits of the cross weights `K(s, t)` (the worst is the lift digit `K(x_a, x_a′)` at `n/2`), of
  `c(x)` and of `N(S)`.

**The floor is the folded set's energy** `[P]` (claim 3; lane L3). A single has the same chord to `x_a` and to `ix_a`, so `E_min = E(F)`. Every
depth in §189's split is then a five-point quantity of `F`, and (W*) reads

`fe ≤ 3n/2 + 2d_l + 2d − E(F)`.

**For seven points the fold recursion ends after one fold**, at a five-point set, where the five-point lemma leaves no accidents.

**What (W*) gives, and what it does not** (claim 4; lane L3).
- `[D]` The right side is maximal on a folded top quad: `9n/4 − 24 + c_n`, with `c_n` the top-quad carry of §189. At `64` this is `112`
  (`c₆₄ = −8`), attained on `(13, 21, 29, 33, 37, 45, 61)`, whose own floor excess is only `32` (lift-free). So the closed form is about twice the
  attained `72` (`64`) and `144` (`128`): (W*) is true but not sharp, because its maximisers are led by the openings.
- `[D]` A sharp bound needs §189's three cases (opening-led, M-led, O–M tie) and M25's two caps.
- `[P]` For three pairs, inclusion–exclusion gives `Δ_XYZ = M_XY(Z open) − M_XY(Z closed)`. In characteristic `2`, `M_XY` is a square, so the third
  opening costs a full turn, which is §185's `C₁₁₁ = 0`. In the true ring the carry brings a linear term back. The orbit's `80` fits, but no
  slope law is known.

**The exact corner identity and the cousins** `[P]` (lane L2).
- *Corner identity.* `G(s_a, s_b) = Σ₀ + s_aΛ_a + s_bΛ_b + π²i^{s_a+s_b}K`. The lift digits `Λ` sit exactly half a turn below the openings: a lift
  multiplies the pair factor by `i`, a relative change `1 − i`, the chiral half of the fibre of `2`. So (W*) can fail only at an O–M tie
  followed by cancellation past `v(M) + n/2`.
- *The model cannot stop the carry.* In the carry-free model every component of the certificate is a square, so the stop must come from the true
  field's half-fibre, where `1 − i` and `1 + i` differ (peer §191's reading).
- *Cousins.* `O_a + O_b = −h_b²(φ_a − φ_b) − (h_a² + h_b²)φ_b`. The hole mismatch `h_a² + h_b²` sits at relative depth `4d_l` when `d_l ≤ n/8`;
  Pythagoras is the octagon case `d_l = n/4`. Away from an O–M tie, `v(G) = V_P + min(ρ′, μ)`, so cousins have no wall to prove. Handedness can
  enter only when `4d_l` reaches the lift depth `n/2`, i.e. at `d_l = n/8`, the `W = 72` and `W = 80` bands of M22.

**What uniformity in `N` needs** `[D]` (lane L3). The folded set of a seed has `(N + s)/2` points, so it is five-point only for `(N, s) = (7, 3)`
and `(9, 1)`. In general the recursion runs about `log₂ N` folds, and each extra opening of a square costs a full turn, so (W*) weakens with `N`.
A uniform proof needs:
- the minimal-opening tie bound `τ < n − 8` uniformly in `N` (§§188, 190, given the cube law);
- **a tie lemma**: whenever two layers of the open-pair decomposition tie, the cancellation goes at most half a turn past the deeper one,
  uniformly in `N` and `p`;
- a bound on the number of tie steps.

**Status.** Proved:
- the folded Pell law (model);
- the floor as the folded energy;
- the corner identity;
- the reduction of (M5) to the second digits of `K`, `c`, `N`.

`[T]`: (M5) and (W*) for two pairs, exhaustively at `64` and `128`.

Open:
- the second digits (making (M5) a theorem);
- the `F₂` residue of (W*) at two pairs (lane L2, in progress);
- the tie lemma uniform in `N`.

The prize is not proved.

---

## M27. The corners of a seven-point seed: half of two-pair (W*) proved, the lift digit invisible to the mixed term's main part, an exact identity between complementary corners, and the naive tie lemma refuted `[P]` / `[T]` / `[C]` / `[X]` harness `o026nh` (first pushed as `o026ng`, a letter a peer had just taken)

*Lanes L1–L3, rounds 6–8, with the peer's twist-free transfer (§194). The two-pair lemma (W*) is now half proved; the other half and the
three-pair case are isolated.*

**The setting changed (§194).** The true depth is `v(G) = n + ord D(q₁q₂)`, the carry-free derivative of the cosine Pell product computed in
`F₂[[π]]` with the true exponents and lifts and with no quarter-turn twist (`[T]`). It is exact on every two-pair class set at `64` and on all `1000`
two-pair seeds. Its only misses off antipodal pairs are `8` class sets of the §110 orbit, at the lifts where `u` reaches `n + 4`. So:
- the fold conserves the excess exactly wherever the transfer holds; M24's "half a turn per fold" carries an `[X]`;
- the two-pair lift part is a characteristic-`2` computation in which a lift is `x ↦ x(1 + πⁿ)`. A new lane (L5) is working on the open half
  below in that language.

**Two-pair (W*): the same-handed half** `[P]` given (K) and the observed handedness law (lane L2).
- *The difference identity.* From the exact corner identity (M26), the two deep corners differ by the lift digits' rotation tie:
  - same-handed deep: `G₀₀ − G₁₁ = −(Λ_a + Λ_b) + π²(K(i,i) + K(−i,−i))`;
  - opposite-handed deep: `G₀₁ − G₁₀ = (Λ_b − Λ_a) + π²i(K(i,−i) − K(−i,i))`.

  In both, the `Λ`-part sits at `V_P + n/2 + τ_Λ`, where `τ_Λ` is the eighth-turn rotation tie of the lift digits `λ_y = iQ_y(−i) − Q_y(i)`.
- *The count by levels* `[P]`. Exactly, `λ_b/λ_a = R(i)·ℓ(θy)/ℓ(y)` with `ℓ(y) = −π + iE(y)`. At relative depth `n/2` its residue gets:
  - `1` from `R(i)` exactly when the same-handed class is shallow;
  - `+1` from the edge-midpoint single;
  - `0` from the other singles (`≥ 5n/8`);
  - `0` from the huddle factor (`≥ n`).

  So **`τ_Λ = n/2` exactly iff the deep class is same-handed**. The count that picks the shallow handedness (M24) also decides whether the deep
  corners separate at half a turn.
- *Conclusion.* On the same-handed-deep half the deep depth is at most `V_P + n`. At an O–M tie that is at most `n/2 − m_R` past `M`, below
  half a turn by the margin `m_R ≥ 16` of (R) (M26). Input (K) is that `M`'s corner variation sits below that level; it is observed, and at least
  `v(M) + 56` at `64`.
- *The opposite-handed half is open* `[C]`. There `τ_Λ > n/2`, so the deep corners agree past `V_P + n`. The decisive object is the ratio
  `R′ = iQ_b(−i)/Q_a(i)`: (W*) holds iff the digits of `h_b²(1 − R′)` and of `M` disagree within `n/2` after `v(M)`. Exactly,
  `R′ − 1` splits into four pieces:
  - `W′ − 1`, an explicit unit of `Q(ζ₁₆)` (the weight times the midpoint factor);
  - the two equal singles;
  - the huddle factor;
  - a term at `7n/8`.

  Its levels come in steps of `n/8`, the observed steps of `8` at `64`. The count there is finite and the same at every level, but not done.
- *Cousins* (`d_l = n/8`) `[C]`. The cancellation past `M` is conjectured to be at most `n/2 − n/16`, where the weight's sixteenth-root phase
  has its last digit (observed `56 = 64 − 8` at `128`).

**The lift digit never reaches the mixed term's main part** `[P]` (claim 1; lane L1). The four committees taking one point of each pair carry
`M` at leading order on octagons. In them the lift digit `K(x_a, x_a′)` (at `ν = n/2`) and the outsider's hole factor enter only as the product
`c(y_ᾱ)K(y_α, y_ᾱ)`. Since `u² = −1`, `c(y₁) = −c(y₀)` and `K(y₁, y₀) = −K(y₀, y₁)`, so the product does not depend on which point of the pair
the committee holds. It is one common factor, and **`M`'s main part is lift-blind to every depth.**
- *Octagons.* (M5), `v(M) = 2n + 28 + 2d_l + 2d`, is `[P]` modulo one smoothness input (E2): the units' carries vary with orientation no faster
  than the units. That needs `μ < n`, which holds on equality seeds with margin `≥ 8` `[T]`. Every other piece is deeper:
  - the committees holding both pairs whole by `16`–`72`;
  - those holding one whole pair by `≥ 56`;
  - the carry pieces by `≥ 40`.
- *Cousins.* The committees holding both pairs whole enter at leading order, sometimes carrying `M`, sometimes cancelling against the main part.
  Their transfer is the missing input. No failure of (M5) is seen at `64` or `128`.

**Complementary corners** (claim 2; lane L3).
- `[P]` Every opening has `t(−i) = i·t(i)`, and every piece of a seven-point seed has `|J| ∈ {p − 1, p}`. Hence for a corner `F` and its
  complement `F^c` (every orientation flipped),

  `i^{p−1}·G(F) − G(F^c) = i^{p−1}(1 − i)·Δ_full + R_F`,

  in which all minimal openings cancel exactly (`R_F` holds the cofactors' orientation changes). This is §191's mirror half made exact.
- For two pairs, (W*) follows from two inputs:
  - (H): complementary corners have equal depth, which is the handedness law, `[T]` on all `2,240` pairs at `64`;
  - (C): the combination lies at most `v(Δ_full) + n/2 + 4`, `[T]`.

  Neither is derived.
- [X] For three pairs (H) fails. The lane checked `8` lift patterns per seed, but on the orbit the complementary corners differ on `32` of the
  `128` lifts (`292` against `276` at the lift of `33`).
- For general `N` the route gives only `v(G) ≤ v(Δ_full) + (p − e)·n/2`, which is not uniform.

**The naive tie lemma is false** [X] (claim 3; lane L3). "Two tied partial sums of the open-pair decomposition cancel at most `n/2` past the tie"
fails on `684` of `3,850` two-pair and `228` of `2,428` three-pair ties at `64`. On the orbit at the lift of `33`, `Δ_AT + Δ_BT` and `Δ_AB + Δ_ABT`
tie at floor `+ 72` and `G` lands at `112`, `40` past the tie. What holds `[T]` is (W*) itself, `v(G) ≤ v(Δ_full) + n/2`, with `Δ_full` the
deepest piece, on all `4,095` certificates at `64`.

**The seven-point seed bound, given (W*)** (lane L3).
- `[P]` With `T` the minimal openings' sum, `G = T + Δ_full` exactly. The three cases (T leads, `Δ_full` leads, they tie) give `fe ≤ τ_T + n/2`,
  where `τ_T` is the depth of the openings' even tie at that lift.
- `[C]` With the cube law's `τ_free < n − 8` (§§190–193) and an assumed bound on the tie's orientation part, `B(n) ≤ 2n − 12`. That is consistent
  with the attained `9n/8` (two pairs) and `7n/4` (orbit), but not sharp.
- For `N ≥ 9` there are `p − e` layer steps, and nothing bounds them yet.

**Status.** Proved:
- the same-handed half of two-pair (W*), given (K) and the handedness law;
- the lift-blindness of `M`'s main part;
- the complementary-corner identity;
- (M5) for octagons, modulo (E2).

Open:
- the opposite-handed half (a finite count in steps of `n/8`, lane L5 working in §194's characteristic-`2` form);
- the cousins' committees holding both pairs whole;
- (W*) for three pairs, where (H) fails;
- uniformity in `N`.

The prize is not proved.

---

## M28. One configuration through the fold, and the certificate's whole binary as a Pascal row: the tree never changes and only the waterline drops; the depth is one binary number the fold re-wraps; every accident is a row skip or a column doubling `[P]` / `[T]` / `[D]` / `[C]` harness `o026nm`

*At the user's request: follow a realistic configuration as it folds and watch its bitstrings, its tree and its certificate's bits; then read
the whole binary of the certificate, which looks like Pascal's triangle, and identify the accidents in it. Also the lanes' rounds 8–9.*

**The configuration.** Seven points at level `256` whose second fold is the §110 orbit at its deepest lift:
`(129, 389, 265, 145, 353, 37, 49)`, folded `256 → 128 → 64 → 32` (`k ↦ k mod n`, i.e. **the fold drops the top bit**). A generic random seven-point
set behaves the same way.

**The tree never changes; the fold lowers a waterline** `[P]` (claim 1).
- The branching depth of two points, `v₂(k_i − k_j)`, is the depth of their last common ancestor in the binary tree of the low bits. The fold
  removes only the top bit, so it never changes, except when two points merge.
- **The branching matrix of a configuration is the same at every level.** What changes is the waterline `M` (`n = 2^M`) it is read against. A
  branching at depth `M − 2` is an eighth-turn chord, `M − 1` a quarter turn, `M` a diameter.
- In the chain, three branchings at depth `5` are ordinary chords at `256`, eighth turns at `128`, quarter turns at `64` (the orbit, a seed) and
  diameters at `32` (an exact zero).
- **A seed is the moment the waterline reaches the deepest branchings of the tree.** The next fold closes them.

**The certificate is one binary number the fold re-wraps** `[T]` (claim 2). Write the depth as `v(G) = n·row + column`, the bit matrix of M20.
Then `D = v(G) − n = 4N + E_min + excess`. `E_min` is a tree quantity and does not change, so where the excess is conserved `D` is the same number
at every level, and the fold only halves the row length: each fold moves the top column bit into the turn count.

| level | orbit chain: excess, `D` | generic chain: excess, `D` |
|---|---|---|
| `256` | `80`, `196 = 11000100₂` | `16`, `108 = 1101100₂` |
| `128` | `80`, `196` | `16`, `108` |
| `64` | **`112`, `228 = 11100100₂`** (birth of the orbit) | `16`, `108` (a lift-free seed) |
| `32` | exact zero | exact zero |

**At its birth level the orbit's accident sets exactly bit `5 = 32 = n/2`, the half-turn bit.** Unfolding seeds one level up (random square roots),
two-pair seeds keep their excess at every lift and unfold, so for them the excess is decided at birth and frozen above. The orbit does not keep
it: lifts with `80` at `64` show `96`–`136` one level up and vice versa. These are the eight exceptions of §194.

**The whole binary is a Pascal row** `[P]` (claim 3). Let `m` be the content (the first nonzero row) and let `f(x) = Σ x^e` over the exponents where
`G/2^m` is odd, a polynomial over `F₂`. Then

`f(x) = x^a·(x + 1)^c·h(x)`,  `h(1) = 1`,  and  `v(G) = n·m + c`  whenever `c < n`

(`h(ζ)` is a unit, and the next 2-adic digits are a turn deeper). Mod `2`, `(x + 1)^c` is **row `c` of Pascal's triangle**. By Lucas it is the cube
`∏_{2^j ∈ bits(c)} (1 + x^{2^j})`, and its subset transform is the Sierpiński pattern seen in the fold coordinates (M20). **The bit matrix's column
is a Pascal row index, and its binary digits are the doublings**: one rotation symmetry `x ↦ x·ζ^{2^j}` of the leading pattern per bit.

**The accidents, read off** `[T]` (claim 4). The floor predicts a cell `(m₀, c₀)`; an accident is anything that moves the first `1` past it.

| configuration | floor cell | first 1 | excess | leading pattern |
|---|---|---|---|---|
| generic `(1, 13, 41, 57, 85, 101, 117)` | `2.28` | `2.28` | `0` | `x²(x + 1)^28·h` |
| cluster `(1, 5, …, 25)` | `2.28` | `2.44` | `16` | `x^10(1 + x⁴)(1 + x⁸)(1 + x^32)`: doubling `16` replaced by `32 = n/2` |
| octagon `(9, 13, 29, …)` | `2.28` | `3.12` | `48` | one row skip, then column `12` |
| orbit, lift `0` | `2.52` | `3.36` | `48` | one row skip, column `36 = 100100₂` |
| orbit, deepest lift | `2.52` | `4.36` | `112` | `x^10(1 + x^12)(1 + x^32) = {10, 22, 42, 54}`: two row skips |
| `W = 72` cousin at `128`, two lifts | `1.124` | `2.116` / `3.4` | `120` / `136` | one or two row skips |

Only two kinds of accident occur:
1. **Row skip.** The whole leading Pascal pattern cancels mod `2` (an even number of equal patterns, i.e. the parity law fails). Each skip costs
   one turn.
2. **Column doubling.** The pattern acquires an extra factor `1 + x^{2^j}`, so it becomes symmetric under the rotation by `2^j` clicks. The top
   doubling `1 + x^{n/2} = 1 + i` is the quarter turn, worth half a turn of depth.

On the orbit's deepest lift the pattern is invariant under multiplication by `i`. Every Pascal column without the top bit cancels in pairs
(`10 ↔ 42`, `22 ↔ 54`), which is why the column is `36 = 32 + 4`. **Between lift `0` and the deepest lift the column is the same and one more
whole row cancels**: the lift part `u` is a row skip, the second 2-adic layer of M17 and M25 seen literally. In this language the parity law is
the first row skip and M16's Lucas rule is the column within a row. (W*) says that past the fully open piece's row at most the `n/2` doubling can
be added; the orbit's `112` is that case.

**The mixed term through the twist-free model** (lane L1, round 9).
- `[P]` §194's congruence `G ≡ −2i^N(q₂Dq₁ − q₁Dq₂) mod 4` holds for every configuration. So the mixed term of a two-pair seed, an integer
  combination of four certificates, satisfies `M/2 ≡ i^N·M♭ mod 2`, where `M♭` is the carry-free second difference of `D(q₁q₂)` over the four
  open/closed corners. All committee types are inside `M♭` at once, so the cousins' committees holding both pairs whole need no separate
  transfer.
- `[T]` `v(M) = n + ord M♭` and `ord M♭ = n + 28 + 2d_l + 2d` hold on all `112` rows at `64` and all `2,768` at `128` (cousins and octagons).
- (M5) now rests on one statement `[C]`: **(T194²) half the mixed term is carry-free**, §194's open transfer applied to `M`. The δ-ring calculus
  gives each chord's carry exactly (`δ(x_s + x_t) = −x_s x_t`, varying with orientation no faster than the chord) but does not close (E2) for
  octagons at `128`.

**The orbit's deepest lift as the mirror half** (lane L3, round 8).
- `[T]` No pairing of corners keeps depth on the orbit. M21's cascade explains it `[P]`: the lift part reads `λ₃₃ ⊕ λ₁₇ ⊕ λ₄₉`, `λ₁₇`, `λ₃₃` and
  `λ₅ ⊕ λ₃₇`, and no orientation flip preserves all of these.
- `[P]` In the frame where the deepest corner has every orientation `u = i`, `G(F) + G(F^c) = (1 − i)·Δ_ABT + R_F` exactly.
- `[T]` On all `8` deepest lifts, `G(F) − (1 − i)Δ_ABT` lies at `120`, past `G` at `112`. **The deepest certificate is the mirror half of the
  fully open piece**, which is why its excess is exactly `v(Δ_ABT) + n/2`.
- The `40`-tick cancellation between the complement and `R_F` is not derived. It is the three-pair form of the single residue of M25.

**Status.** Proved:
- the fold-invariance of the tree;
- the waterline classification;
- the depth as a Pascal row index, `v(G) = n·m + c`.

Measured:
- the binary number `D` conserved across levels;
- the accidents as row skips and column doublings;
- (T194²) at `64` and `128`.

Open:
- why a row skip happens (the even tie of minimal openings, the cube law of §§190–196);
- (W*): at most the `n/2` doubling past the fully open piece;
- (T194²).

The prize is not proved.

---

## M29. The binary state of a FRI, which error patterns fold away, and two-pair (W*) down to one cell `[P]` / `[T]` / `[D]` / `[C]` harness `o026np`

*At the user's request: explore the binary state of building a FRI, in the language of M28. Also lane L5's first round on the open half of
two-pair (W*), in the twist-free characteristic-`2` model of §194.*

**A FRI in bits** `[P]` (claims 1–2). The repository's prover (`rust/crystalline/src/fri.rs`) folds a layer of length `m` by pairing `i` with
`i + m/2` (the points `x`, `−x`) and setting `f′(x²) = f_e(x²) + γf_o(x²)`.
- *Domain side.* The new index is `i mod m/2`: **the fold drops the top bit of every domain index**, which is exactly the fold of
  configurations in M28. In bit-reversed order the fold partners are Merkle siblings, so the Merkle tree of a layer is its folding tree.
- *Coefficient side.* `a′_j = a_{2j} + γa_{2j+1}`: **the fold consumes the low bit of every coefficient index.** After `r` folds the coefficients
  are the multilinear extension `Σ_t a_t ∏_{i ∈ bits(t)} γ_i`, a bitmask product over the cube of coefficient bits. It has the same shape as the
  fold basis `B_k = ∏_{i∈k}(1 − ζ^{2^i})` of M20. The two sides are the two halves of a radix-`2` FFT.
- *Errors.* An error set has a fixed branching tree `v₂(i − j)`; each fold lowers the waterline and merges the pairs at the top depth. The error
  fraction can only stay or grow, except at bad challenges. A merged class `{x, −x}` is erased by exactly one challenge,
  `γ = −x(e(x) + e(−x))/(e(x) − e(−x))`, and a lone error at `x` only by `γ = −x`. A toy run over `F₂₅₇` (`32` points, degree `8`, five planted
  errors) met one such accident: the second challenge equalled the bad challenge of a merged class, which vanished.

**Which error patterns fold away** `[P]` / `[T]` (claim 3). This is the framework §14 view: the certificate asks whether a line of words
`ρ₀ + γρ₁` (the FRI fold is one) can meet "codewords plus errors on a given point set".
- *Two folds.* The error left in a class is `(1/4)Σ e(x)(1 + γ₁/x)(1 + γ₂/x²)`, one factor per fold level. A class with at least two positions
  can be zeroed by tuning one value; a lone position `x` only on the lines `γ₁ = −x` or `γ₂ = −x²`.
- *Hence* an error set can be erased completely by two folds, with tuned values, iff after merging **at most two lone positions** remain (and
  they lie on one horizontal and one vertical line).
- *The orbit's positions* `(1, 5, 9, 17, 97, 37, 49)` merge into three pairs and one lone point. Exactly `257 + 257 − 1 = 513` of the `66,049`
  challenge pairs erase all seven errors, and an explicit seven-error word folds twice to `0`.
- *A two-pair seed* `(9, 13, 29, 37, 45, 49, 61)` keeps three lone points, and no challenge pair erases it; a generic set likewise none.
- With random error values nothing special happens: at most two or three classes are erased by one challenge pair, for every set tried.

`[D]` In FRI language, then, the lane's accident configurations are error patterns whose positions merge pairwise under the folds until almost
nothing is left alone: exactly the patterns a prover could hide behind a bad challenge. The tree and the waterline of M28 decide which patterns
these are. How the certificate's nonvanishing enters the prize's proximity statement is the framework's (§14 and the main draft), not
re-derived here.

**Two-pair (W*), the opposite-handed half, down to one cell** (lane L5, in §194's twist-free model `F = D(q₁q₂)` over `F₂[[π]]`).
- `[P]` Every model certificate is a square series (a chiral point is `(1 + π)` times a square, and `F` has even degree), so all depths are even.
- `[P]` Doubled letters are invisible to `D`, so the double-closed corner is exactly `0` and the opening is `O_a = η_b⁴·F₅` exactly: §116 in
  characteristic `2`.
- `[P]` *Centred frame.* A pair `{mκ⁻¹, mκ}` with `κ = (1 + π)^{n/4}` enters only through `(Mw, M² + w², m̄w, w²)`, where `M = m + 1/m` and
  `w = κ + κ⁻¹`. The mixed coefficient is exactly `M_a²M_b²(m_a + m_b)²/(m_a m_b)·q₁⁽⁵⁾(M_a, M_b, r)²`: §184's square with no approximation.
- `[P]` *The four corners are a Galois grid.* The orientation is the choice `z ∈ {κ, κ⁻¹}`, the two roots of `z² + wz + 1`, and at the corners
  `F = A + z_aB_a + z_bB_b + z_az_bC` exactly:
  - the four corners XOR to `w²C`, which is purely mixed;
  - the two deep corners sum to `w(B_a + B_b)`;
  - condition (H) (equal depth of complementary corners) holds iff the zero of one line `α + zβ` stays farther from `κ` than `κ̄` does. This
    is §200's Newton polygon in its smallest form.
- `[P]` given (G2): a parity count at an opposite-handed O–M tie leaves two outcomes. Either the deep corners' sum sits at `ord M + n/2` or
  shallower, which gives (W*). Or the intercept `Θ` ties `M` with the lift-digit term deeper.
- **The gap is one cell**: column `ord M` of `Θ`, equivalently `M`'s own cell in the bit matrix. On the octagon `(9, 13, 29, 37, 45, 49, 61)` at
  `64`, `M` sits at row `3`, column `28`, and `Θ`'s first `1` at row `3`, column `36`. So that bit is `0`, and the deep corner lands at column
  `36`, the carry `011100 + 001000 = 100100` of M28. The bit is `[T]` `0` at every tie computed. (G2), `ord C = ord M` and (H) are `[T]`, not derived.
- `[T]` The model equals the truth on all `7,168` lifted equality seeds at `64` and on `5,760` corners at `128`. Every opposite-handed O–M tie is in
  the good case, going past `M` by `8` (octagons at `64`), `16` (octagons at `128`) or `56` (the `W = 72` cousins, against `n/2 = 64`).
- Correction: `(9, 17, 41, 57, 73, 81, 105)` at `128`, used as an "octagon" row in lane checks, has three quarter-turn pairs and is not a
  two-pair seed.

**Status.** Proved:
- the FRI fold's two binary sides;
- the bad challenge of a merged class;
- the classification of the error sets two folds can erase;
- the characteristic-`2` structure of the two-pair corners.

Open:
- the one cell (`Θ`'s bit in `M`'s column) and the three `[T]` inputs, for the opposite-handed half of two-pair (W*);
- three-pair (W*);
- uniformity in `N`.

The prize is not proved.
