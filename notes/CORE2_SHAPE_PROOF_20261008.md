# Core₂ as a shape proof: the skeleton `[D]`

*Organising document for both lanes, 2026-10-08. Each step is tagged and points to the section that holds it. Intuition first: the smooth circle for
all `n` at once, then the prize grid, where the level `n` enters only through collisions (divisibility by `2`). Computation is used only as a check.*

**The statement.**
- `N` odd, at least `5`, points `x_j = ζ^{k_j}` on the circle, with `ζ = e^{iπ/n}` and `n = 2^M ≥ 32`.
- All points are in one chiral class, `k_j ≡ 1 \pmod 4`, and no two are opposite.
- Claim: the certificate `G` is not `0`.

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
| 2.6 Twins: the layer at infinity | A Galois twin is the same shape with each `2`-adic cluster turned by its own fixed angle (an eighth, a sixteenth, … turn). For each fixed coarse shape, a fixed polynomial cannot vanish on more twins than its degree, so zeros are excluded beyond an effective `n` (§37.5, Tate/Laurent). In the coarsest anomaly shape at `n = 64` (exhaustive, `16384` sets), the deep cancellations sit exactly on `×5` twin overlaps. `[X]` (2026-10-08, the parallel lane's slices at `n = 128`) The reading "accidents are `×5` twins" is level-specific. At `n = 128` the exact `×5` coset is shallow, and the deep ties sit on `k_B/k_A ≡ 13 \pmod{16}`. The `n = 64` census itself stands. At the prize rate `N \sim n/4` the number of dials grows with `n`, so the prize level must be carried by the cascade (2.5). | `[P]` one dial (§37.5); `[T]` census at `n = 64`; `[X]` the `×5` reading; `[D]` the reframing |

**Open.** The cascade (2.5), which carries the prize level:
1. the stacked excess across several members' seat choices;
2. the competition with the next-cheapest committees;
3. the couple calculus at the horizon: each couple acts as a quarter-turn difference, two of them make one carry `(1 − i)^2 = −2i`, and the comparison must never match exactly.

**For a school kid.**
- Points on a clock face and the four corners of a square.
- Opposite points make a zero; mirror-symmetric shapes cancel themselves; an opposite pair can be spun to any angle (Pythagoras).
- Each five-point piece, without the holes, is a product of distances to opposite points, so it is never zero. The holes are the square's corners, far from the huddled points, so they do not change it.
- Sizes are measured with a "`2`-ruler": an odd number of equal smallest coins cannot add up to zero.
- When the smallest coins come in pairs, slide one point to its twin seat: the gap is how much its distances to the others change.
- Far out (a fixed shape at a very fine level), a coincidence would need every Galois twin of the shape to be a zero as well, and a fixed polynomial does not have that many zeros.

*The prize is not proved.*
