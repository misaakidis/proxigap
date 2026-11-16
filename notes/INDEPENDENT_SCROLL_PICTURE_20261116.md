# Independent session, 2026-11-17: a pencil as a scroll, and the smooth domain against random evaluation points

Working note, not a numbered round-note result; no scoreboard row changes.
**Status: the prize is not proved.** Harness: `experiments/o026zz_scroll_worst_pencil.py`
(PASS, about 30 seconds). Tags follow `AGENTS.md`. The ingredients (key equation, Hankel pencils,
determinantal scrolls, the Graeffe map) are classical; whether the corpus already states the
problem this way was not checked.

## 1. The picture `[P]`

`RS[k]` on `N` points `X ⊂ F_p`, `w = N − k`, `t` errors, `c = w − t` (the agreement in excess of
the dimension). For a word `u` put `a_j = Σ_x u(x) x^j`, `j = 1, …, w`. For a `t`-set `T` with
locator `Λ_T = Σ λ_i X^i` and a sequence `s` put `(Λ_T ⋆ s)_j = Σ_i λ_i s_{j+i}`, `j < c`.

- A word with syndrome `s` agrees with a codeword off `T` iff `Λ_T ⋆ s = 0`. (The span of the
  parity columns of `T` has dimension `t`, and `{Λ_T · g : deg g < c}` is its annihilator.)
- So for a pencil `u + zv` with syndromes `a, b`: `(T, z)` is bad iff `Λ_T ⋆ a = −z · Λ_T ⋆ b`.
  `[T]` against direct interpolation, harness part 1.

Work in `P^t`, the space of polynomials of degree `t`.

- `𝔏` = the `C(N, t)` split locators. It depends only on the evaluation set.
- `Σ_{a,b}` = `{Λ : rank [Λ⋆a | Λ⋆b] ≤ 1}`, the zero locus of the `2 × 2` minors of a `2 × c`
  matrix of linear forms: generically a rational normal scroll of codimension `c − 1` and degree
  `c`, ruled by the linear spaces `K_z = {Λ : Λ ⋆ (a + zb) = 0}`.
- `z` is a bad challenge iff the ruling `K_z` contains a point of `𝔏`.
- Correlated agreement at the same `T` is a point of `𝔏` in every ruling (the vertex).

**The open problem in this picture.** How many rulings of a Hankel scroll can `𝔏` hit when the
vertex misses it? A scroll of codimension `c − 1` should carry about `λ = C(N, t)/p^{c−1}` points
of `𝔏`; `λ = 1` is the entropy threshold. The claim to prove is that `𝔏` is in general position
with respect to every Hankel scroll.

**A floor that every evaluation set has.** `(T, z)` bad is `c` linear conditions on `(a, b)`, so
any `m_0 = ⌊(2w − 1)/c⌋` pairs can be imposed at once (the solution may be degenerate). The
maximum over pencils is therefore at least of order `2w/c` whatever the points are.

**Where the three ingredients sit.** Reed–Solomon geometry is the scroll (the shift structure of
the linear forms is the key equation; the Johnson-radius argument reasons about the scroll and
uses of `𝔏` only its size). The smooth domain is `𝔏`: the `t`-subsets of a regular `N`-gon, with
its rotations, lying in the backward orbit of `(X − 1)^t` under the root-squaring map of `P^t`.
The split prime makes every point of `𝔏` rational. Rotation of the domain acts on both sides.

## 2. The smooth domain against random evaluation sets `[M]`

`N = 16`, `p = 97`, `k = 8`, `t = 5`: one error beyond the Johnson radius (4.69), `c = 3`,
`λ = 0.46`. For each point set, 1500 pencils built by imposing `m_0 = 5` random bad pairs with
distinct `z`, then counting all distinct bad `z` (harness part 2, each search separately seeded).

| point set | mean bad `z` | pencils with ≥ 8 | pencils with a vertex hit | maximum |
|---|---|---|---|---|
| smooth `μ_16` | 5.575 | 44 | 661 | 10 |
| random set 0 | 5.678 | 53 | 661 | 10 |
| random set 1 | 5.642 | 59 | 638 | 12 |
| random set 2 | 5.677 | 62 | 648 | 13 |

Scratch runs `worst2.py` (6000 pencils at `p = 97, k = 8, t = 5`; 3000 at `p = 193, k = 6, t = 7`,
Johnson 6.20, `λ = 0.31`) give the same reading: means 5.66 against 5.64–5.71 and 6.71 against
6.67–6.73, tails 224 against 192–255 and 171 against 154–170, vertex hits 2685 against 2648–2707
and 653 against 647–688. Maxima 13 against 13–14 and 19 against 14–17; a maximum is a single
sample and the second pair is the only place the smooth domain is on top.

`[D]` Reading. Unforced pencils have mean 0.49 bad `z`, as `λ` predicts. Forced pencils have
more extra bad `z` than a Poisson variable of mean `λ` would give (7–8% with three or more extra
against 1.2%), and the excess is the same for the smooth domain and for random point sets, so it
belongs to the scroll and not to the domain. In mean, tail and vertex-hit rate **the smooth
domain is indistinguishable from random evaluation points** at this size and radius; it shows
no excess, and in the harness sample it is slightly below.

## 3. The direction this points to

`[C]` **Transfer.** For every combinatorial type of a family of bad pairs (which `t`-sets, with
distinct `z`), the pencils realising it on `μ_N` over `F_p` have the dimension they have for a
generic point set, except for types that are degenerate in characteristic 0 (antipodal
structure) and for accidents at the prime.

`[D]` Why this is the right seam. For generic evaluation points the dimension of each type is a
polynomial-identity statement, of the kind proved in the work showing that Reed–Solomon codes on
random points are list-decodable to capacity. Specialising generic points to roots of unity is
where the smooth domain enters: in characteristic 0 a sum of 2-power roots of unity vanishes only
by antipodal balance, so the specialisation can lose rank only on structured types. That part is
a characteristic-0 theorem to aim for, and the 2-adic place is the tool that fits it. The prime
then enters only through accidents, as everywhere else in this session.

`[D]` What this note does not do: it proves no case of the transfer, and the comparison in §2 is
at `N = 16`. Limits: one size, three random sets, searches by forced interpolation only.

**Open, in order.** (1) The same comparison at `N = 32` and at a second radius. (2) Classify the
types of bad-pair families whose conditions are dependent for generic points (the source of the
excess in §2). (3) For one non-degenerate type, write its rank condition as a polynomial in the
points and decide its vanishing on `μ_N` in characteristic 0.
