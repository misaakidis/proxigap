# Core₂ as a shape proof: the skeleton `[D]`

*Organising document for both lanes, 2026-10-08. Each step is tagged and points to the section that holds it. Intuition first: the smooth circle for
all `n` at once, then the prize grid, where the level `n` enters only through collisions (divisibility by `2`). Computation is used only as a check.*

**The statement.**
- `N` odd, at least `5`, points `x_j = ζ^{k_j}` on the circle, with `ζ = e^{iπ/n}` and `n = 2^M ≥ 32`.
- All points are in one chiral class, `k_j ≡ 1 \pmod 4`, and no two are opposite.
- Claim: the certificate `G` is not `0`.

## Preface: the big picture `[D]` (with the `[P]` facts it rests on marked)

*Both lanes, 2026-10-08. Answering the user's questions: "see the bigger image" and "extend, in the same way that a wave has infinite DFT waves". Every claim
points to the section that holds it.*

**One object, three views.**
- **The smooth circle** (layer 1). `G` is the square's `d_{xy}` quadrupole. The mirror shapes are its forced zeros (Curie). On the circle it also
  vanishes along a wall (1.6), so the circle alone cannot finish.
- **The Galois twins** (§41).
  - The conjugates of `X` are its twins: the same shape with each `2`-adic ball, an inscribed regular polygon, turned by its own fixed angle (§41.5).
  - `g = G/c(ζ)` is a single real number in `\mathbb Q(\cos 4π/n)` (§41.2), the field of the earlier target `P_k(2\cos 4π/n)`.
  - A zero would be shared by all of its up to `n/8` twins at once.
  - For a fixed number of points, Lang's theorem puts such shared zeros on torsion cosets inside the wall. At the prize size this is `[C]`.
- **The `2`-adic tree** (layer 2). It measures the twins collectively. `v_K(g)` is the exponent of `2` in `N_{K/\mathbb Q}(g)`, while the norm itself is the
  product of the twins' Euclidean sizes (§38.2).

**The infinite spectrum: a wave has infinitely many Fourier waves.**
- **A point is already an infinite wave** `[P]`.
  - `ζ^k = (1 + π)^k = Σ_jC(k, j)π^j`, and modulo `2` the wave `π^{2^s}` carries the `s`-th binary digit of `k` (Lucas). So the tree is just where the
    points' binary digits first differ.
  - The level is aliasing. Since `π^n = −2i(1 + O(π^{n/2}))` (§36.3), the waves of order `≥ n` return as carries.
- **The DFT of a configuration, sorted by band** `[P]`.
  - The power sums `P_m = Σx^m` are its Fourier coefficients. Band `s = v_2(m)` is the `s`-th fold, seen through the Galois twins of its centroid:
    `P_{2^sr} = σ_r\big(P_1(X^{2^s})\big)` for odd `r`.
  - Every frequency in a band has the same `2`-adic size: a staircase, one step per fold.
  - The top bands are the coarse shape and are level-free: `P_n = −N`; `P_{n/2} = iN` (chirality); `P_{n/4} = ζ_8(|A| − |B|)` (the root split); and so on
    down the tree.
  - The odd band is full resolution: that is the level.
- **The certificate listens only to the odd band, the square waves** `[P]` (§32).
  - `\mathrm{Pf}_4` is a function of `P_{±1}`, `P_{±3}` and the hole ratios `ρ(h)`, and `\log ρ(h) = −2Σ_{m\ \rm odd}P_mh^{−m}/m` is the square-wave series.
  - The even bands enter only through `∏c`, the cosines of the first fold (valuation `4N`).
  - Consequences:
    - **An antipodal pair** has no odd harmonics. So `\mathrm{Pf}_4` is unchanged and `G` picks up `i^2c(a)^2 = −c(a)^2`: a second proof of the merge
      law (1.7, §39.1). Every full regular polygon is invisible in the same way.
    - **A couple** has odd harmonics `a^m(1 + i^m)`, the half-carry of §40.
    - **A cluster built from pairs at several rungs** has odd harmonics `x^m∏_s(1 + ω_s^m)`, the Dirichlet kernel of a box wave. Its `2`-adic weight is
      the sum of its rung weights: a geometric series over rungs.
- **Collisions are aliasing.** In the anomaly family the deep tie is one torsion coset at every level, `b·x_0^3 = 1` (§42). Seen from `a` instead of
  `x_0`, it looks like `×5` at `n = 64` and `×13` at `n = 128`.
  - The cascade deepens by `2ℓ − 8` with the closeness `ℓ` to that coset, and stops at one carry, where the cheapest family (two couple slots) is pinned.

**Quantisation and forced cancellations** `[P]` (§41).
- `v(G) ≡ 4 \pmod 8`: one quantum per symmetry of the square.
- The different of `L/K` is `2n + 8`: the half turn forces `n`, each quarter turn `n/2`, each mirror `2`. This is the depth lemma read as ramification.

**(Core₂) in this language** `[D]`.
- It is a Chebotarev-type statement for `2`-power order: minors of the DFT matrix do not vanish except for exact obstructions.
  - Frenkel's proof at a prime `p` reads the leading Taylor term, a Vandermonde of exponents over factorials that are units below `p`.
  - At `p = 2` the factorials carry `2`'s (Hasse derivatives, Lucas digits), so the leading term has to be read rung by rung. That is the huddle expansion
    of §38.5 and the depth lemma.
- The exact obstructions are full polygons (Lam–Leung: a vanishing sum of `2`-power roots of unity is a union of antipodal pairs) and mirrors (Curie).
  An admissible chiral set contains neither, so this is (Core₂) restated, not a reduction.
- The quantitative form to prove: **a nonzero digit within one carry**, i.e. an excess `≤ n` above the parity baseline. §42 exhibits this exactly in the
  anomaly family.

**The universal equation** `[P]` identities, `[D]` reading (both lanes, answering the user's "trigonometry + power series over all mod powers").
- **One trigonometric polynomial per shape.** For a pattern `K = (k_1, …, k_N)` put `g_K(z) := G(z^{k_1}, …, z^{k_N}) = Σ_mα_mz^m`, with `α_m ∈ \mathbb Z[i]` the
  same at every level. On the circle, `T_K(θ) = g_K(e^{iθ})` is the certificate along the curve that carries all Galois twins of the configuration.
- **Each level is a fold with a quarter-turn twist.** At level `n`, `ζ_{2n}^{n/2} = i`, so
  > `G_n(K) = Σ_{e \bmod n/2}A_eζ^e`, with `A_e = Σ_ji^j\,α_{e + jn/2}`.
  
  The comb that does the folding is the geometric series `1/(1 − iz^{n/2})`.
- **All accidents.** `z^{n/2} − i` is the minimal polynomial of `ζ_{2n}` over `\mathbb Q(i)`. So
  > **`G_n(K) = 0 \iff (z^{n/2} − i) \mid g_K(z) \iff \mathrm{Res}_z\big(g_K(z),\ z^{n/2} − i\big) = 0`**.
  
  Equivalently, some root `ρ` of `g_K` satisfies `ρ^{n/2} = i`. For a fixed shape this lists every accident level at once: one level per `2`-power root of
  unity among the roots of `g_K`, finitely many. With the symmetric lift (a mirror pair written `k_b = −k_a`, or `n − k_a` for the imaginary axis), the forced (mirror) zeros are the shapes with `g_K ≡ 0`.
- **The same equation measures sizes.** `\mathrm{Res}_z(g_K, z^{n/2} − i) = c^{n/2}∏_ρ(ρ^{n/2} − i)` (with `c` the leading coefficient) is, up to a unit, the
  product of `G` over the twins, i.e. the norm to `\mathbb Q(i)`.
  - *Trigonometric side.* `(2/n)\log|\mathrm{Res}|` is a Riemann sum of `\log|T_K|` at the clock angles. It tends to the Mahler measure `∫\log|T_K|\,dθ/2π`,
    the smooth value at infinity, and the corrections at level `n` are aliased Fourier coefficients of `\log|T_K|` (Poisson), geometric series in the
    roots off the unit circle. Roots on the circle make `\log|T_K|` singular: the limit still holds (Jensen), but those corrections are not geometric.
  - *`2`-adic side.* `v(\mathrm{Res}) = Σ_ρv(ρ^{n/2} − i)`. Each root contributes its own fold ladder (repeated squaring, `\min(2d, d + n)`). Since `L/\mathbb Q(i)` is
    totally ramified of degree `n/2` with `f = 1`, `v_{(1+i)}(\mathrm{Res}) = v_n(G)` exactly, leading-coefficient factors aside: every section has been computing the
    `(1+i)`-adic size of this one resultant.
- **Reading.**
  - The Galois twins are the clock positions on the curve, and the DFT buckets are the twisted folds `A_e` (Parseval: the twins' energy is `Σ|A_e|^2`).
  - The spin polynomial of §43 is the same equation along the rotation curve.
  - Bounded families are clear at infinity because the folds stop wrapping once `n/2` exceeds the degree span of `g_K` (crude, §44.4). The `2`-adic envelope is the sharp form.
- **What remains.** At the prize each shape sits at its own smallest level. Every monomial of `G` has exponent in `[−4, 4]` per point, so the degree span of `g_K` is
  `≤ 8Σ_j|k_j| ≈ 8Nn`, and the folds wrap about `16N` times per bucket, which is `≈ 4n` at `N \sim n/4`. (Core₂) reads `\mathrm{Res}_z(g_K, z^{n/2} − i) ≠ 0` for every chiral admissible `K`, which is (R) of §44.5 in resultant form.
- Across all shapes of a fixed size `N`, Laurent's theorem (Manin–Mumford for tori) puts the torsion points of `V(G)` on finitely many torsion cosets,
  among them the forced mirror families. The prize needs every `N`, which is why the cascade is still needed.

*The prize is not proved.*

## Layer 1: the smooth circle (every `n` at once)

| step | picture | status |
|---|---|---|
| 1.1 The square | The four holes are the corners `x^4 = −1` of a square. Each point carries three harmonics of that square: `cos 2θ` (flips under the quarter turn), `cos 4θ` (fixed by every symmetry of the square) and, for a pair, `tan` of half the angle between them (flips under every mirror). | `[P]` §36.0, §37.2 |
| 1.2 Pairs | `G` is a sum over pairs `\{a, b\}` of: a Cauchy weight `K_{ab}/(κ_aκ_b)` built from `tan(½∠)` to the other points × (centroid excess of the other points) × `(cos 4θ_a − cos 4θ_b)` × (`cos 2θ` of each other point). A pair related by a symmetry of the square contributes nothing. | `[P]` §37.1 |
| 1.3 Five points: a chord product | The hole-free certificate of five points is `2i ∏_{s<t} 2cos(½∠st)`: the product of the ten chords from each point to the point opposite the other. It is `0` only if two points are opposite. | `[P]` §38 (sympy, free variables) |
| 1.4 Committees | `G(X)` is a sum over five-point committees `S` of `G(S)`, times weights: `cot(½∠st)` for each member–outsider pair and `2cos 2θ` for each outsider. | `[P]` §32, §38 |
| 1.5 Symmetry | `G` has the pattern of `xy` on the square (`d_{xy}`): it flips under the quarter turn and the two axis mirrors. A mirror shape (all points but one paired by an axis mirror) is therefore a forced zero (Curie). A chiral set fits no mirror. | `[P]` §34.1, §36.0 |
| 1.6 The circle alone cannot finish | `G` is real on the circle and flips under the mirror, so it vanishes on a whole wall through the configuration space, and chiral grid points come arbitrarily close to that wall as `n` grows. The mirror shapes are exactly the symmetry-forced zeros; the rest of the wall is excluded only on the grid, by divisibility. | `[P]` §38 |
| 1.7 Opposite pairs spin freely | Adding an opposite pair `\{a, −a\}` multiplies `G` by the fixed number `−(2\cos 2θ_a)^2`, whatever the pair's angle. The reason is Pythagoras for the pair's two projections, `y^2 + w^2 = 4`. | `[P]` §39.1 (both lanes) |

## Layer 2: the prize grid (collisions)

| step | picture | status |
|---|---|---|
| 2.1 The `2`-adic ruler | `2` has one prime `π = 1 − ζ`. A chord is `π^ν` × unit, with `ν = 2^{v_2(k_s − k_t)}`. The `2`-adic balls are the inscribed regular polygons. The diameter is `2 = π^n` (the deepest), couples (neighbouring corners of an inscribed square) sit at `n/2`, octagon neighbours at `n/4`. A chiral set lies in one ball, and its mirror images lie in another. | `[P]` §31, §36 |
| 2.2 Coins | The residue field at `2` is `\mathbb F_2`, so every unit is `≡ 1`. A sum whose smallest terms are an odd number of equal coins cannot vanish. | `[P]` |
| 2.3 Five-point lemma | For chiral five-point `S`, the holes do not change the leading coin: `v(G(S)) = 20 + n + E(S)`, with `E(S) = Σ_{pairs}ν` the tree energy. The five points huddle (mutual distance `≥ π^4`) far from the corners (distance `π`), so the corners look the same from every point: around the huddle the hole factor is `u^3(16u^2 − 15)`, `u = −i\tan 2θ`, which is `≡ 1`. | `[P]` §38 |
| 2.4 Parity law | `v(G) ≥ 4N + n + E_{\min}`, with equality, and so `G ≠ 0` at every level, whenever the number of cheapest committees is odd. That number counts choices of points inside subtrees, so its parity is read from the subtree sizes. | `[P]` §38 |
| 2.5 Even counts | The coins cancel in pairs. Twin committees differ by sliding one member `s` to its twin seat `s′`, and the tie breaks at `e = v(f(x_{s′}) − f(x_s)) − v(f(x_s))`, where `f` is that member's product of distances to the other four. At first order (an odd number of nearest members) this is `e = ν_{ss′} − ν_{\rm near}`. The level `n` enters only past `n − ν_{\max}`. That threshold is `n/2` with couples, whose weights are exactly `±i`, so that a couple swap is a quarter-turn difference. | `[P]` swap law §39.2 (when `e < \min(ν_{ss′}, n − ν_{\max})`); **open** stacked excess |
| 2.6 Twins: the layer at infinity | A Galois twin is the same shape with each `2`-adic cluster turned by its own fixed angle (an eighth, a sixteenth, … turn). For each fixed coarse shape, a fixed polynomial cannot vanish on more twins than its degree, so zeros are excluded beyond an effective `n` (§37.5, Tate/Laurent). In the coarsest anomaly shape at `n = 64` (exhaustive, `16384` sets), the deep cancellations sit exactly on `×5` twin overlaps. `[X]` (2026-10-08, the parallel lane's slices at `n = 128`) The reading "accidents are `×5` twins" is level-specific. At `n = 128` the exact `×5` coset is shallow, and the deep ties sit on `k_B/k_A ≡ 13 \pmod{16}`. The `n = 64` census itself stands. The level-free form (§42): the deep ties sit near the torsion coset `b·x_0^3 = 1`, the same at every level; the cascade deepens by `2ℓ − 8` with the closeness `ℓ` and stops at one carry. At the prize rate `N \sim n/4` the number of dials grows with `n`, so the prize level must be carried by the cascade (2.5). | `[P]` one dial (§37.5); `[T]` census at `n = 64`; `[X]` the `×5` reading; `[D]` the reframing |

**Open.** The cascade (2.5), which carries the prize level:
1. the stacked excess across several members' seat choices;
2. the competition with the next-cheapest committees (explained for the anomaly family by §42: there the next-cheapest family's tie competes with a cheapest family pinned at the carry);
3. the couple calculus at the horizon: each couple acts as a quarter-turn difference, two of them make one carry `(1 − i)^2 = −2i`, and the comparison must never match exactly.

**For a school kid.**
- Points on a clock face and the four corners of a square.
- Opposite points make a zero; mirror-symmetric shapes cancel themselves; an opposite pair can be spun to any angle (Pythagoras).
- Each five-point piece, without the holes, is a product of distances to opposite points, so it is never zero. The holes are the square's corners, far from the huddled points, so they do not change it.
- Sizes are measured with a "`2`-ruler": an odd number of equal smallest coins cannot add up to zero.
- When the smallest coins come in pairs, slide one point to its twin seat: the gap is how much its distances to the others change.
- Far out (a fixed shape at a very fine level), a coincidence would need every Galois twin of the shape to be a zero as well, and a fixed polynomial does not have that many zeros.

*The prize is not proved.*
