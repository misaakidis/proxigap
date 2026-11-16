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

## 4. The one rigidity the smooth domain provably has: rotation, not folding

Harness `experiments/o026zq_rotation_window.py` (PASS, about 20 seconds).

`[X]` Correction to §3. The transfer conjecture there named antipodal structure as the only
characteristic-0 degeneracy. The corpus records pair-free sets on which Toeplitz minors vanish
(`M.toe`, refuted), so the exceptions in characteristic 0 are a finite set that is not only
antipodal. The conjecture stands only with "degenerate in characteristic 0" left unspecified.

`[D]` **Two maps act on the domain, and they do opposite things.** The squaring map `x ↦ x²`
(the fold) has fibres of size 2; on polynomials it is `P ↦ (P_e, P_o)` and it has a kernel in
every degree, which is where the coset attacks live. The rotation `x ↦ γx`, `γ` of order at
least `k`, acts on `1, X, …, X^{k−1}` with `k` distinct eigenvalues `γ^i`. That distinctness is
exactly the hypothesis under which folded Reed–Solomon codes are decodable by linear algebra,
and `RS[k]` on `μ_N` with its points grouped into arcs is such a code.

`[P]` **Rotation-window decoding.** Let `γ = ζ^g` have order at least `k`, `s ≥ 1`,
`D = ⌊(N − 1 + s(k − 2))/(s + 1)⌋ + 1`. For any word `u` there is a nonzero
`Q = A_0(X) + Σ_{i<s} A_{i+1}(X) Y_i` with `deg A_0 ≤ D`, `deg A_i ≤ D − k + 1`, vanishing at
`(x, u(x), u(γx), …, u(γ^{s−1}x))` for all `x ∈ μ_N` (more unknowns than conditions). If `P` has
degree below `k` and error set `E`, then `A_0(X) + Σ A_{i+1}(X) P(γ^i X)` has degree at most `D`
and vanishes at every `x` outside `E ∪ γ^{−1}E ∪ … ∪ γ^{−(s−1)}E`. So if

    N − |E ∪ γ^{−1}E ∪ … ∪ γ^{−(s−1)}E|  >  D,

`P` solves an affine system in its `k` coefficients whose homogeneous part is
`P ↦ Σ A_{i+1}(X) P(γ^i X)`; because the `γ^i`-eigenvalues are distinct on degrees below `k`, its
solutions form an affine space of dimension at most `s − 1`. ∎ (The argument is the
linear-algebraic folded Reed–Solomon decoder, run on all `N` cyclic windows.)

`[T]` `N = 64`, `k = 4`, `p = 193`, `s = 6`, `D = 11` (unique radius 30, Johnson radius 48),
20 seeded trials each: error sets made of two arcs of 20, one arc of 46, or two step-5
progressions of 20 are decoded to a single codeword every time. Random error sets of 32 or 40
leave at most 3 good windows and nothing is recovered; random sets of 9 are recovered.

`[D]` **What this is and is not.** `|E ∪ γ^{−1}E ∪ …|` is `|E|` plus `s − 1` times the number of
runs of `E` along the step `g`, and the number of runs is `|E|` minus the autocorrelation of `E`
at `g`. So the rotation gives rigidity beyond the unique-decoding radius exactly for error sets
with large autocorrelation at a rotation of large order, and for an unstructured set the union
has size about `s·|E|` and the bound is worse than unique decoding. An adversary's bad sets
therefore cannot be additively clustered, and by descent they are constrained when they are
invariant under a rotation of small order; the case that carries the prize is the set with
neither structure, which §2 found to behave like a random point set and for which this note
has no argument.

## 5. Torus orbits: the structured pencils are the ones with rotational symmetry

Harness `experiments/o026zr_torus_orbits.py` (PASS, about 1 minute).

`[P]` **Orbit curves.** The torus `X ↦ X/y` acts on `P^t`; the orbit of a split locator `Λ_A` is
`y ↦ (λ_i(A) y^{t−i})_i`, a rational normal curve of degree `t` when no `λ_i(A)` vanishes, and
its points with `y ∈ μ_N` are the `N` rotations of `A`. So `𝔏` is the union, over rotation
classes of `t`-sets, of the `μ_N`-points of these curves.

`[P]` **Bad rotations are coincidence points.** For a pencil `(a, b)` put
`a'_j(y) = Σ_i λ_i(A) a_{j+i} y^{t−i}` and `b'_j` likewise, `j < c`: polynomials of degree at most
`t` in `y`. The set `yA` is bad iff the `c` points `(a'_j(y) : b'_j(y))` of the projective line
coincide (and then `z` is their common value up to sign). `[T]` on 3840 triples. Hence, for one
rotation class, the bad `y` are the common coincidence points of `c` rational functions of degree
at most `t`: at most `2t` of them, over the whole field and not only in `μ_N`, unless every minor
vanishes identically in `y`.

`[P]` **The degenerate case is symmetry.** The rotation acts on syndromes by `a_j ↦ y^j a_j`,
with distinct characters on the `w` coordinates. A pencil is carried to itself by every rotation
iff it is spanned by two coordinate vectors, i.e. it is a pencil of two monomial syndromes; then
the minors are monomials in `y` and a class is bad at all rotations or at none. More generally a
pencil carried to itself by the rotations of order `m` is spanned by syndromes supported on two
residue classes of frequencies modulo `m`, which is a pair of words of the form `x^α U(x^m)`,
`x^β V(x^m)`: it lives at level `N/m` of the tower, and each of its bad sets comes with its
`m` rotations.

`[T]` `N = 16`, `p = 97`, `k = 8`, `t = 5`: for the 28 pencils of two unit syndromes, every
rotation class with a bad member has all 16 rotations bad (12 such classes, none partial); for
60 random pencils, every class with a bad member has exactly one (23 classes).

`[D]` **What this settles and what it leaves.** The amplification of a single bad set into many
bad challenges is exactly the order of the stabiliser of the pencil in the rotation group, and
the pencils with a stabiliser are the ones that descend the 2-power tower. That accounts for
the structured part by symmetry, with no case analysis. What is left is a pencil with trivial
stabiliser: each of its bad sets is isolated in its rotation class, and the number of classes it
meets is the pseudo-random count of §2. No projective argument found here bounds that number
for every such pencil.

## 6. The bipartite system: every order of transversality in one linear system

Harness `experiments/o026zs_bipartite_rank.py` (PASS, about 2 seconds).

`[P]` **The system.** Take challenges `z_1, …, z_M` with agreement sets `A_1, …, A_M` of size `a`,
and the bipartite graph joining `i` to `x` when `x ∈ A_i`; write `S_x` for the neighbours of `x`.
A pencil `u + zv` for which every `z_i` is bad with agreement set `A_i` exists iff there are
polynomials `P_i` of degree below `k` such that, for every point `x`, the points
`(z_i, P_i(x))`, `i ∈ S_x`, are collinear (the line is `y = u(x) + z·v(x)`). This is linear in
`(P_i)`: `|S_x| − 2` rows at each `x` of degree at least 3, `Mk` unknowns, and a `2k`-dimensional
space of trivial solutions `P_i = P_0 + z_i V`, which are correlated agreement.

`[D]` **Orders.** A point of degree 2 imposes nothing; this is why pairs give only the Johnson
bound (two agreement sets share at most `k` points, a `K_{2,k+1}`-free bipartite graph, and the
Kővári–Sós–Turán count is the Johnson radius). Everything past Johnson is carried by the points of
degree at least 3. The expected dimension of the non-trivial solutions is
`max(0, (M − 2)k − Σ_x (|S_x| − 2)^+)`, subject to the same count on every sub-family (a
Hall-type condition, as for generic zero patterns). With all degrees equal this gives
`M ≤ 2(w − 2)/(c − 1)` after allowing the challenges to move, the Schubert count of §1.

`[D]` **A definition.** Call the secant arrangement of an evaluation set a *strong antichain of
order `m` at a prime* if every such system with at most `m` challenges has, at that prime, the
rank it has for generic points. Order 2 holds for `μ_N` at every odd prime, because the only
determinants involved are products of differences of roots of unity. The prize is a statement
about all orders at one prime.

`[P]` **Folding.** If every `A_i` is a union of cosets of `μ_m` and `m` divides `k`, write
`P_i = Σ_{j<m} X^j P_{i,j}(X^m)`; the row at `x` splits by the characters of `μ_m` into `m` copies
of the system at level `N/m` with parameters `(k/m, a/m)`. The counts above are unchanged by this
except for their additive constants, so a symmetric family is no more over-determined than its
image one level down, and at the depth where `a/m = k/m + 1` no challenge imposes any condition.
`[D]` That depth is where the structured census of the corpus lives.

`[M]` **Test** (`N = 16`, `k = 4`, `a = 8`, prime `2 147 483 489` as a stand-in for characteristic
0, challenges drawn at random). For 200 random families and 200 families of antipodally symmetric
sets, `M ∈ {5, 6, 7}`, the non-trivial dimension on `μ_16` equals the dimension for the same
family and challenges on a random 16-point set, in all 400 cases. For `M = 7, 8` it is 0 in all
200 cases. Scratch runs `bip.py`, `bip2.py`: the cases where the dimension exceeds the simple
count (about 10% at `M = 5, 6` for antipodal families) are the same on both domains, so they are
failures of the sub-family condition, not of the domain; the same holds at `p = 97`.

`[D]` **Reading.** With challenges in general position, `μ_16` is a strong antichain of every
order tested, for structured and unstructured families alike. Whatever the smooth domain loses
against generic points it loses only on special challenge values: the determinant of the system
is a polynomial in the `z_i` with coefficients in `Z[ζ]`, it is not identically zero in the cases
tested, and a pencil with too many bad challenges is a zero of it. The statement to prove next is
that this polynomial is non-zero for every family that passes the sub-family count; the
statement at the prime is that it stays non-zero modulo `𝔭`.
