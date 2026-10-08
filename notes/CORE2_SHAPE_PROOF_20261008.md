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

## Layer 2: the prize grid (collisions)

| step | picture | status |
|---|---|---|
| 2.1 The `2`-adic ruler | `2` has one prime `π = 1 − ζ`. A chord is `π^ν` × unit, with `ν = 2^{v_2(k_s − k_t)}`. The `2`-adic balls are the inscribed regular polygons. The diameter is `2 = π^n` (the deepest), couples (neighbouring corners of an inscribed square) sit at `n/2`, octagon neighbours at `n/4`. A chiral set lies in one ball, and its mirror images lie in another. | `[P]` §31, §36 |
| 2.2 Coins | The residue field at `2` is `\mathbb F_2`, so every unit is `≡ 1`. A sum whose smallest terms are an odd number of equal coins cannot vanish. | `[P]` |
| 2.3 Five-point lemma | For chiral five-point `S`, the holes do not change the leading coin: `v(G(S)) = 20 + n + E(S)`, with `E(S) = Σ_{pairs}ν` the tree energy. The five points huddle (mutual distance `≥ π^4`) far from the corners (distance `π`), so the corners look the same from every point: around the huddle the hole factor is `u^3(16u^2 − 15)`, `u = −i\tan 2θ`, which is `≡ 1`. | `[P]` §38 |
| 2.4 Parity law | `v(G) ≥ 4N + n + E_{\min}`, with equality, and so `G ≠ 0` at every level, whenever the number of cheapest committees is odd. That number counts choices of points inside subtrees, so its parity is read from the subtree sizes. | `[P]` §38 |
| 2.5 Even counts | The coins cancel in pairs. The next digit comes from swapping one point for its sibling in the tree, a chord ratio of depth `2^v − 1` (depth lemma). The level `n` enters only past `n − ν_{\max}`, which is `n/2` when there are couples. | `[P]` mechanism, **open** bound |
| 2.6 Accidents are twins | In the coarsest anomaly shape at `n = 64` (exhaustive, `16384` sets), the deep cancellations sit exactly where the configuration overlaps its own `×5` Galois twin (which fixes `i` and swaps each hole with its antipode). On a one-dial family a fixed polynomial cannot vanish on more Galois twins than its degree, so it is zero-free at large `n`, and small `n` is a finite check. | `[T]` census; `[P]` one dial (§37.5); `[C]` two dials: the Tate step and Bézout (§37.5) |

**Open, in order.**
1. The even-count cascade (2.5) in general, especially with couples. It must end before `n − ν_{\max}`, or else land on a twin overlap.
2. The many-dial version of 2.6.

**For a school kid.**
- Points on a clock face and the four corners of a square.
- Opposite points make a zero; mirror-symmetric shapes cancel themselves.
- Each five-point piece, without the holes, is a product of distances to opposite points, so it is never zero. The holes are the square's corners, far from the huddled points, so they do not change it.
- Sizes are measured with a "`2`-ruler": an odd number of equal smallest coins cannot add up to zero.
- A coincidence would need every Galois twin of the shape to be a zero as well, and a fixed polynomial does not have that many zeros.

*The prize is not proved.*
