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

## 7. The adversary: imposed challenges, a Poisson remainder, and correlated agreement one error out

Harness `experiments/o026zp_adversarial_pencils.py` (PASS, about 10 seconds).

`[X]` Correction to §2. The search there counted every pencil without a vertex hit at `t`. Two
kinds of pencil it kept are not counterexamples to anything: degenerate pencils (the two
syndromes proportional, which is one word), and pencils with correlated agreement at `t + 1`
errors, for which each of the `t + 1` common error points is removed by one challenge. The
maxima of 10 to 19 reported in §2 came from the second kind. The comparison between domains in
§2 stands; its reading of the tail does not.

`[M]` **Experiment.** `N = 16`, `k = 8`, `t = 5`, `c = 3`, `λ = C(16, 5)/p²`, Schubert count
`2(w − 2)/(c − 1) = 6`. A pencil is built by imposing five random bad pairs with distinct
challenges and is then classified. Scratch run `adv2.py`: 3000 pencils per domain at each of
`p = 97, 193, 449, 1009, 4001`; the harness repeats 1200 at `p = 193, 1009`.

| class | smooth, `p = 97 … 4001` | random set, `p = 97 … 4001` |
|---|---|---|
| imposed system of rank below 15 | 390, 383, 377, 377, 376 | 387, 380, 380, 378, 376 |
| degenerate (one word) | 986, 994, 999, 999, 1000 | 990, 996, 996, 998, 1000 |
| correlated agreement at `t` | 54, 51, 51, 51, 51 | 53, 54, 51, 51, 52 |
| correlated agreement at `t + 1` | 161, 147, 124, 117, 117 | 152, 129, 121, 116, 113 |
| none up to `t + 1` | 1409, 1425, 1449, 1456, 1456 | 1418, 1441, 1452, 1457, 1459 |

For pencils with no correlated agreement up to `t + 1`, bad challenges beyond the five imposed:

| `p` | `λ` | mean extra, smooth | mean extra, random | totals, smooth |
|---|---|---|---|---|
| 97 | 0.464 | 0.413 | 0.414 | 5: 927, 6: 397, 7: 72, 8: 11, 9: 2 |
| 193 | 0.117 | 0.120 | 0.117 | 5: 1265, 6: 149, 7: 11 |
| 449 | 0.022 | 0.023 | 0.024 | 5: 1418, 6: 29, 7: 2 |
| 1009 | 0.004 | 0.006 | 0.004 | 5: 1447, 6: 9 |
| 4001 | 0.0003 | 0.003 | 0.004 | 5: 1451, 6: 5 |

Pencils with correlated agreement at `t + 1` have 6, 8 or 9 bad challenges in almost every case
(one has 13), with the same counts on both domains and at every prime.

`[D]` **Reading.**
1. The classes are combinatorial: they do not depend on the prime beyond `p = 193`, and they are
   the same on the smooth domain and on a random point set to within sampling error.
2. Without correlated agreement, the bad challenges beyond those imposed follow a Poisson law of
   mean `λ` (at `p = 97`: 0.658, 0.282, 0.051, 0.008 observed against 0.662, 0.273, 0.056, 0.008),
   on both domains. They are accidents at random density.
3. At large `p` no pencil without correlated agreement up to `t + 1` has more than 6 bad
   challenges, the Schubert count; a few reach it at every prime (5 of 1456 at `p = 4001`).
4. Many bad challenges with no accident means correlated agreement one error out.

`[C]` **The shape of the statement.** For a pencil with no correlated agreement at `t + 1` errors,

    #bad challenges  ≤  ⌊2(w − 2)/(c − 1)⌋ + (accidents),

and the number of pencils with `j` accidents is governed by the first moment: over the
`p^{2(w−2)}` pencils, `j` accidents cost `λ^j`. The largest count over all pencils is then about
`2(w − 2) / ((c − 1) − log_p C(N, t))`, finite below the entropy threshold `λ = 1` and unbounded
at it.

`[D]` **What a proof needs, and what it does not.** In characteristic 0 there are no accidents,
so the statement is: a pencil with more than `2(w − 2)/(c − 1)` bad challenges has correlated
agreement one error out. A pencil violating it contains a family of `⌊2(w − 2)/(c − 1)⌋ + 1`
challenges whose bipartite system (§6) is over-determined, so the characteristic-0 half is a
statement about families of *bounded* size, about `2(1 − ρ)/η + 1` challenges at rate `ρ` and gap
`η`, not about all orders. The half at the prime is the first-moment count of accidents among
over-determined families; that is where a named prime enters and where this note has no proof.

Limits: one size, one radius, five imposed challenges chosen at random (an adversary may choose
them better), and "one error out" is 6% of the length at `N = 16`.

## 8. The 2-adic fibre on the bipartite determinant: a parity criterion, and what it measures

Harness `experiments/o026zo_tropical_determinant.py` (PASS, about 10 seconds).

`[D]` **Where the prime 2 may be used.** The characteristic-0 half of §7 concerns the determinant
of a bipartite system (§6) with entries in `O = Z[ζ]`. There the place above 2 is legitimate, and
it has one feature no other place has: `O/π = F_2`, so every unit of `O` is `1` modulo `π`.

`[P]` **Parity criterion.** Let `S` be a square matrix over `O` with entry valuations `w_{ij}`,
and `trop(S)` the minimum weight of a perfect matching of the bipartite graph of its non-zero
entries. Then `v_π(det S) ≥ trop(S)`, with equality iff the number of minimum-weight perfect
matchings is odd. *Proof.* Each term of the Leibniz expansion of minimal valuation is
`π^{trop}` times a unit, units are `1` modulo `π`, and signs are invisible modulo 2. ∎
So over this ring the leading 2-adic term of a determinant is a permanent modulo 2, and an odd
count certifies `det S ≠ 0`.

`[T]`/`[M]` **Test.** `N = 16`, `k = 4`, `a = 8`, six challenges at distinct 16th roots of unity,
the `16 × 16` system with `P_1 = P_2 = 0` in the Newton basis `∏_{l<e}(X − ζ^l)`, whose values
`∏_{l<e}(ζ^a − ζ^l)` have the digital valuations `Σ_{l<e} 2^{v_2(a−l)}`. In every non-singular
case the criterion holds exactly as stated. Over 25 seeded families of each kind:

| families | non-singular | gap `v(det) − trop`: min, mean, max | gap 0 |
|---|---|---|---|
| random sets | 22 | 1, 13.5, 40 | 0 |
| antipodally symmetric sets | 19 | 20, 49.0, 79 | 0 |

Scratch run `trop.py` (40 families, three choices of challenge values) gives the same picture:
gap 0 in 1 or 2 of 40 random families, means near 13 against near 48.

`[D]` **Reading.**
1. The first-order criterion is true and almost never applies: the digital weights tie, the
   minimum-weight matchings come in even numbers, and the determinant is deeper than its
   tropical bound. Certifying non-vanishing this way needs the next orders, which is the carry
   calculus the corpus already has for single symmetric functions.
2. One cause of the ties is structural and removable: `F_2` has three points on its projective
   line, so four or more challenges cannot be distinct modulo `π`. Over an unramified extension
   with residue field `F_{2^m}`, `2^m ≥ M`, the challenges can be taken distinct in the residue
   field; the leading term is then an honest determinant over `F_{2^m}` of the tight entries,
   not a permanent modulo 2. That is the form in which the criterion should be tested next.
3. The depth is a signal. The 2-adic valuation of the family determinant beyond its tropical
   bound is about 13 for random families and about 49 for antipodally symmetric ones, with
   overlapping ranges. Structure shows up as extra 2-adic depth of one determinant, which is the
   quantitative form of "the structured part lives at 2".

Limits: one size, six challenges, one basis; the gap depends on the basis and on the challenge
values, and no formula for it is proposed.

## 9. Elementary divisors at 2: a universal content and a defect that measures structure

Harness `experiments/o026zn_smith_layers.py` (PASS, about 10 seconds).

`[M]` **First order over a larger residue field still fails.** Over the unramified extension
`O' = W(F_8)[ζ]` the six challenges can be taken with distinct residues, so every difference of
challenges is a unit and the leading term of §8 is a determinant over `F_8`. The gap
`v(det) − trop` is still positive in every case (scratch run `trop8.py`: mean 9.0 over 16 random
families, 47.2 over antipodal ones). The ties come from the points, which all coincide modulo
`π`, not from the challenges. The tropical bound depends on the basis; the quantity to study is
`v(det)` itself.

`[P]` **Content.** With `W(e) = Σ_{j≤e} 2^{v_2(j)}` (`0, 1, 3, 4, 8, 9, …`), for every family
whose system is square,

    v_π(det)  ≥  (M − 2) · Σ_{e<k} W(e).

*Proof.* Expand the determinant along the `M − 2` column blocks (one per free polynomial). A
block minor uses `k` rows; if two of them sit at the same point they are proportional and the
minor is 0, otherwise it is a product of challenge differences (units in `O'`) and the
Vandermonde determinant of `k` distinct points of `μ_N`, of valuation `Σ_{pairs} 2^{v_2(a−b)}`.
Among `k`-subsets of `Z/N` this sum is least for an initial segment, where it is `Σ_{e<k} W(e)`. ∎

Call `v_π(det) − (M − 2)Σ_{e<k} W(e) ≥ 0` the **defect** of the family. Defect 0 means the
determinant is the content times a 2-adic unit.

`[M]` **Elementary divisors** (elimination with pivots of least valuation; `M = 6`, `k = 4`,
`a = 8`, content 32).

| families | typical divisors | defect |
|---|---|---|
| random sets | `0⁴, 1⁴, 3⁴`, then four between 4 and 20 | 2, 9, 11, 15, 15, 21, 24 |
| antipodal sets | `0⁴`, `1, 1, 1, 2`, then eight between 8 and 14 | 48, 52, 52, 52, 52, 56, 60 |

Scratch run `smith2.py`, other parameters (defects, random families): `M = 4, k = 4, a = 10`:
3 to 24; `M = 5, k = 6, a = 10`: 0 to 22, with divisors `0³, 1³, 3³, 4³, 8³, 9, 16, 23` in one
case; `M = 8, k = 4, a = 7`: 13 to 24. Antipodal families: `M = 4`: 24 (five times), 28, 36, 48.

`[D]` **Reading.**
1. For unstructured families the low layers are universal: the divisors are the digital values
   `W(e)`, each repeated once per free polynomial, exactly in a good share of cases and nearly so
   in the rest. All of the family's own 2-adic depth sits in the last `M − 2` divisors, the top
   degree, which is where a square system is tight.
2. For antipodally symmetric families half of the divisors are shifted by a whole binary digit
   (`v(2) = N/2 = 8`): the fold splits the system into two copies and one of them is divisible
   by 2. The defect is then a multiple of 4 and at least 48 at `M = 6`, against at most 24 for
   the random families sampled.
3. So the defect is a 2-adic invariant of a family that is 0 for a family in general position
   in the strongest sense, small for unstructured families, and large and quantised for
   structured ones. It is finite in every non-singular case, and its finiteness is exactly the
   characteristic-0 statement that the family is not realisable.

`[C]` For every family that passes the sub-family count of §6 and has no symmetry, the defect is
finite, and it is carried by the Schur complement of the layers of degree below `k − 1`, an
`(M − 2) × (M − 2)` matrix.

Limits: `N = 16` only, seven to eight families per row, one gauge (`P_1 = P_2 = 0`); the
universal-layer statement fails in a minority of cases and is not proved.

## 10. The fold as a Hadamard step, and as a transfer operator

Harness `experiments/o026zm_hadamard_law.py` (PASS, about 2 seconds).

`[P]` **Hadamard law.** Let every `A_i` be antipodally symmetric and the system `S` of §6 be
square, and let `E` be the same system one level down (points `x²`, the squared sets, polynomials
of degree below `k/2`). Then

    v_π(det S)  =  (M − 2)k · v_π(√2)  +  2 · v_π(det E),        v_π(√2) = N/4.

*Proof.* The rows at `x` and `−x` have the same incidence. Replace them by their sum and
difference: the sum is twice the row of the even parts `P_i^e(x²)`, the difference is `2x` times
the row of the odd parts `P_i^o(x²)`. This row operation has determinant `±2` per pair, there are
`(M − 2)k/2` pairs, and the result is block diagonal with both blocks equal to `E` up to units.
So `2^{(M−2)k/2} · det S = ± 2^{(M−2)k} · unit · (det E)²`. ∎ `[T]`: 9 of 9 families.

`[D]` So a symmetric family pays exactly one factor `√2` per row for each level it descends, the
price of the fold being a Hadamard matrix that is unitary only after division by `√2`. With the
content of §9 this gives, at `N = 16`, `M = 6`, `k = 4`: defect `= 48 + 2·(defect of E)`, and a
defect one level down is even, which is the observed "multiple of 4, at least 48".
Structure is therefore measured by an integer: the number of rows times the depth of descent.

`[P]` **Transfer operator.** Folding with challenge `z` is
`(ℒ_z f)(y) = Σ_{x² = y} ½(1 + z/x) f(x)`, the transfer operator of the squaring map with weight
`½(1 + z/x)`. It sends `x^j` to `z^{j mod 2} y^{⌊j/2⌋}`, so `n` folds send `x^j` to
`∏_i z_i^{b_i(j)}` (`b_i` the binary digits of `j`): the multilinear monomial of the digits.
Equivalently the full fold pairs `f` with the Riesz product `∏_i (1 + z_i x^{−2^{i−1}})`.

`[P]` **The tensor of a word.** Put `F[j] = Σ_x f(x) x^{−j}` and read `j` as an `n`-bit string, so
`F ∈ (F_p²)^{⊗n}`. The point `x` contributes the rank-one tensor
`(1, x^{−1}) ⊗ (1, x^{−2}) ⊗ (1, x^{−4}) ⊗ ⋯`. A codeword of degree below `k = 2^m` is supported on
strings whose top `n − m` digits are 0. The challenge of a pencil contracts the first factor
with `(1, z)`. The last `n − r` factors of the tensor of `x` depend only on `x^{2^r}`, hence:
for a word supported on `T`, the flattening (first `r` digits | the rest) has rank at most
`min(|T^{2^r}|, 2^r)`, with equality for general values. `[T]`: 30 of 30 cases at `N = 64`.

`[D]` **Reading.** The rank profile of an error across the fold cuts is the profile of its
support in the coset tree: a union of cosets has small ranks at deep cuts, a spread set
saturates them. In this language the three cases of §4–§5 are: low rank across the cuts (coset
structure, handled by descent, with the `√2` law as its 2-adic count), low rank after reversing
the order of the digits (arcs, handled by the rotation), and full rank both ways, which is the
open case and is the meaning to give to "normal". A proximity gap says that contracting one
factor with a general `(1, z)` does not lower the distance to the code; for the transfer operator
that is an inequality of Lasota–Yorke type, and nothing here proves it.

## 11. One mechanism behind the three cases: views through a window, and the sumset `T + G`

Harness `experiments/o026zl_sumset_criterion.py` (PASS, about 20 seconds).

`[D]` **The mechanism.** The rotations of the domain preserve the code. Choose a window
`G ⊂ Z/N` and look at a word through it: at each point `x` record the `|G|` values
`u(ζ^g x)`, `g ∈ G`. This turns one word into `|G|` *views* and one error set `T` into the
polluted set `T − G`: a point is clean iff none of its views is in error. Decoding from the
views is one multivariate interpolation `Q(X, Y_g : g ∈ G)`. Two things decide what it gives.

1. *How the views are tied.* If `G` is a progression with a step of order at least `k`, the views
   are `P(γ^i X)` and the operator `P ↦ P(γX)` has distinct eigenvalues on the code: the
   solutions form an affine space of dimension below `|G|` (§4). This is winding. If `G` is a
   subgroup of order `m`, the operator has `m` eigenvalues, each repeated `k/m` times: the views
   are the `m` coset components, tied to nothing, and one gets `m` interleaved words at level
   `N/m` (§6, §10). This is interleaving; its degenerate cases are where coset attacks live.
   A pencil is the same object with two views that are two independent words.
2. *How many clean points there are.* `N − |T − G|`.

`[D]` **Why there are three cases.** `|T − G|` is a sumset in the cyclic group `Z/N`. It is at
least about `|T| + |G|`, and the classical structure theorems say when it can be that small:
Kneser's theorem (a sumset below `|T| + |G| − 1` is a union of cosets of a non-trivial subgroup),
Vosper's and Kemperman's (equality is reached by arithmetic progressions with a common
difference, and by recursive combinations of these with cosets), and Freiman's theorem in
abelian groups (a set with small sumset sits efficiently inside a subgroup plus a progression,
a *coset progression*). So an error set is economical to look at through some window exactly
when it is built from cosets and progressions; these are the two structured cases, and their
mixtures. A set for which every window is nearly fully polluted is the third case. In `Z/2^n`
the subgroups form a chain, which is why the coset case is a tower.

`[T]` **Test** (`N = 64`, `k = 4`, `p = 193`, windows of 6 with an odd step chosen to minimise
`|T − G|`, `D = 11`, 12 trials per case). The planted codeword is recovered exactly when
`N − |T − G| > D`, in every trial:

| error set | size | least `|T − G|` | recovered |
|---|---|---|---|
| an arc | 40 | 45 | 12 of 12 |
| `μ_4` + an arc of 8 (coset progression) | 32 | 52 | 12 of 12 |
| two step-5 progressions | 36 | 38 | 12 of 12 |
| random | 12, 8 | 31–42, 24–31 | 12 of 12 |
| `μ_8` + an arc of 4 | 32 | 64 | 0 of 12 |
| eight random cosets of `μ_4` | 32 | 60–64 | 0 of 12 |
| random | 32 | 57–62 | 0 of 12 |

The two coset-heavy rows fail with progression windows, as they should: their small sumset is
with a subgroup window, which is the interleaving branch.

`[D]` **What the open case is, in these terms.** A set with large sumset against every window
(additively expanding, the reverse of Freiman's hypothesis). For such a set no choice of views
leaves enough clean points, so rigidity cannot come from a window. The experiments of §2, §6 and
§7 say these sets behave like generic point sets; a proof would have to turn expansion itself
into independence of the conditions of the bipartite system, the way expansion gives Hall's
condition with room to spare. That step is not done here.

## 12. Rigidity percolates: the arithmetic is confined to a core of bounded size

Harness `experiments/o026zk_percolation.py` (PASS, about 1 second).

In the system of §6 call a set `I` of challenges *trivial* (for a given solution) if
`P_i = P_0 + z_i V` for all `i ∈ I`, and call a family *rigid* if all its solutions are trivial.

`[P]` **Percolation lemma** (any evaluation set, any field). If `I` is trivial and `A_j` has at
least `k` points each lying in at least two of the `A_i`, `i ∈ I`, then `I ∪ {j}` is trivial.
*Proof.* At such a point `x`, two trivial challenges put `(z_i, P_i(x))` on the line
`y = P_0(x) + zV(x)`, and collinearity puts `(z_j, P_j(x))` on it. So `P_j − P_0 − z_jV`, of
degree below `k`, has `k` roots. ∎

`[P]` **Agreement lemma.** If `M'` challenges are trivial, the pencil has correlated agreement on
at least `a − t/(M' − 1)` points (`t = N − a`). *Proof.* Put `u' = u − P_0`, `v' = v − V` and
`Z = {u' = v' = 0}`. Off `Z` a point determines `z = −u'/v'`, so it lies in at most one `A_i`;
hence `M'(a − |Z|) ≤ N − |Z|`. ∎ In particular `M' ≥ t + 2` gives agreement `a`.

`[P]` **Consequence.** If a family of bad challenges contains a rigid sub-family (a *core*) whose
closure under the percolation rule has `M'` members, the pencil has correlated agreement on at
least `a − t/(M' − 1)` points. Nothing about the domain, the field or the prime is used outside
the core.

`[T]` The rule on `μ_16` at `p = 97` (`k = 4`, `a = 9`, ten challenges, 100 families): a rigid
initial core exists (4 challenges on average in the scratch run `perc.py`) and the full solution
space restricted to its closure is exactly the `2k`-dimensional trivial space, in every case.

`[M]` How small a core percolates (`N = 256`, rate ¼, random families of 60 sets of density `α`;
combinatorics only; Johnson agreement 0.5). Smallest initial core whose closure reaches 90% of
the family, against the Schubert count `2(1 − ρ)/(α − ρ)` that a core needs in order to be rigid:

| `α` | 0.60 | 0.50 | 0.45 | 0.40 | 0.35 | 0.30 |
|---|---|---|---|---|---|---|
| core that percolates | 2–3 | 3 | 3–4 | 4–5 | 6 | 8–10 |
| Schubert count | 4.3 | 6.0 | 7.5 | 10.0 | 15.0 | 30.0 |

So for sets that overlap like random ones the binding requirement is the rigidity of the core,
not the percolation, and a core has about `2(1 − ρ)/η` challenges, independent of `N`.

`[D]` **What this does to the problem.** The statement to prove splits into a combinatorial part
and an arithmetic part of bounded size.

- *Arithmetic.* Every family of at most `m_0 ≈ 2(1 − ρ)/η + O(1)` challenges that has enough rows
  in every sub-family is rigid. For generic points this is the generic-rank statement; on `μ_N`
  in characteristic 0 it is the finiteness of the defect of §9 for families of bounded size; at
  the prime it is the absence of accidents among families of bounded size.
- *Combinatorial.* Every large family of bad challenges contains such a core whose closure is
  most of the family. `[D]` sketch: a random sub-family of `m` sets double-covers a point of
  degree `d` in the family with probability about `1 − (1 + md/M)e^{−md/M}`, the total degree is
  `Ma`, and all but a small share of the sets have at least `k` points of high degree once
  `m ≳ η^{−1} log η^{−1}`. Not proved here, and an adversary can try to choose sets whose
  overlaps avoid every small core; the sets of §2–§7 did not.

`[C]` With both parts, a pencil with more than about `t/s` bad challenges beyond a core has
correlated agreement at `t + s` errors, on any domain where bounded-size families are rigid.

Limits: the combinatorial part is a sketch; "rigid core" is assumed, not produced, in test 2;
the arithmetic part at a named prime is the same open statement as before, now for families of
bounded size.

## 13. The right angle, archimedean and 2-adic

Harness `experiments/o026zj_ultrametric_right_angle.py` (PASS, about 20 seconds).

`[D]` **Archimedean.** The characters of `Z/N` are orthogonal, the code is the span of the first
`k`, and a word's distance to it in the Euclidean sense is the energy of its syndrome
(Pythagoras). Every norm argument of this session is this right angle plus the product formula,
and it is saturated: it bounds sizes, and an accident needs only one prime.

`[D]` **2-adic.** In an ultrametric the right angle is the absence of cancellation:
`‖a + b‖ = max(‖a‖, ‖b‖)`. For a word `u = P + e` with `P` a codeword and `e` an error, codeword
and error are orthogonal in this sense when interpolating `P` from the agreement set does not
increase the 2-adic sup norm.

`[T]` **When that holds.** For `k = 2^m` and a `k`-set `Y` of exponents, every Lagrange basis
polynomial of `Y` is 2-adically integral at every point of `μ_N` exactly when `Y` is a
transversal of the residue classes modulo `k`, i.e. `Y` has one point in each coset of the
subgroup of order `N/k`. Exhaustive at `(N, k) = (16, 2), (16, 4), (16, 8), (32, 4)`.

`[P]` given the above: if the agreement set of a word meets every coset of `μ_{N/k}`, then
`‖P‖ ≤ ‖u‖` and `‖e‖ ≤ ‖u‖`, so `‖u‖ = max(‖P‖, ‖e‖)`. For an integral pencil and a bad
challenge with such an agreement set, the whole decomposition reduces modulo `π`: the challenge
is bad for the reduced pencil and the reduced code, which is the code of functions constant on
the cosets of `μ_{N/k}` (§9), where being bad is a statement about plurality values on each
coset.

`[D]` **Does it give the missing inequality?** It gives an exact one on a part of the problem and
not on the rest.

- It is the right kind of inequality: an equality of valuations, no loss, and it fails exactly
  when the error set contains a whole small coset. Structure is, once more, where the right
  angle fails.
- It applies to pencils defined over `Z[ζ]` only, so to the characteristic-0 half.
- Beyond the Johnson radius it is usually not available: at `N = 32`, `k = 8`, a random agreement
  set of 12 points meets every class in 24% of cases, of 24 points in 98%. In general an
  agreement set of density `α` misses about `k(1 − α)^{N/k}` of the `k` cosets. The failure is
  measured by a condition number, the excess of the least Vandermonde valuation over
  `Σ_{e<k} W(e)` among `k`-subsets of the agreement set, which is the defect of §9 for one set.

So ultrametricity turns the characteristic-0 half into a digit-by-digit problem with an exact
first step whenever the condition number is 0, and with a loss equal to the condition number
otherwise. A bound on how the bad challenges branch from one digit to the next is what would
make it an inequality on the count; that is not derived here.

## 14. A rank formula over partitions, and the decomposition into rigid blocks

Harness `experiments/o026zi_partition_rank.py` (PASS, about 2 seconds).

For a partition `𝒫` of the challenges put `σ` = number of singleton blocks, `r` = number of
blocks of size at least 2, `cross(𝒫)` = number of rows of the system of §6 not internal to one
block, and

    def(𝒫) = (σ + 2r − 2)k − cross(𝒫).

`[P]` **Lower bound.** The non-trivial solutions have dimension at least `max(0, max_𝒫 def(𝒫))`:
the rows internal to a block `B` have rank at most `(|B| − 2)k`, since the block has its own
`2k`-dimensional trivial solutions.

`[M]` **Equality for challenges in general position.** `N = 16`, `k = 4`, families of four kinds
(uniform, mixed sizes, two clusters, sunflower), `M = 4, …, 7`, challenges drawn at random,
prime `2 147 483 489` as a stand-in for characteristic 0. Scratch run `partformula.py`: equality in
400 of 400 families on random 16-point sets and in 400 of 400 on `μ_16`; at `p = 97` on `μ_16` in
397 of 400, the other three having a larger solution space. (The one-block version of the formula
fails on a two-cluster family: two blocks rigid separately, joined by fewer than `2k` rows.)

`[P]` **Decomposition** (for a family at which equality holds). Take a maximising partition.
1. Every block is rigid. (Refining a block `B` by a partition `𝒬` of `B` adds `def_B(𝒬)` to the
   deficiency, so a deficient block would contradict maximality.)
2. If the family is not rigid, `(σ + 2r)·c < 2w`, with `c = a − k`, `w = N − k`. (A point in two
   sets of a block counts twice and every block contains two sets, so
   `cross ≥ (σ + 2r)a − 2N`; compare with `cross < (σ + 2r − 2)k`.) `[T]` in every deficient
   equal-size family of the runs above.
3. Hence some rigid block has more than `Mc/w − 2` members, and by the agreement lemma of §12
   the pencil has correlated agreement on at least `a − t/(Mc/w − 3)` points.

So, where equality holds, `M` bad challenges without correlated agreement at `t + s` errors
force `M < (w/c)(t/s + 3)`: of order `N/η` for `s = 1`, bounded for `s` proportional to `N`, up
to capacity.

`[D]` **The gap, stated exactly.** Equality is measured for challenges in general position. The
challenges of an actual pencil are not: a pencil without correlated agreement *is* a non-trivial
solution, so its challenge values lie on the locus where the rank drops. Treating the challenge
values as unknowns adds `M` parameters and a 4-dimensional reparametrisation, and the count in
step 2 becomes `(σ + 2r)·c ≤ 2w + M − 4`; the block-size conclusion then weakens from `Mc/w` to
about `2cM/(2w + M)`, which tends to `2c`, giving correlated agreement at about `t/(2c)` extra
errors. That count is a dimension count for a bilinear system and is not proved, on any
evaluation set. What is proved is the percolation and agreement lemmas (§12), which hold at the
actual challenges; what is measured is that `μ_16` has the generic rank at general challenges.

`[D]` **Where the three ingredients now sit.** Reed–Solomon geometry gives the system and both
lemmas. The smooth domain enters only in whether the rank formula holds at the points `μ_N`
(measured: yes at general challenges, structured families included). The prime enters only in
whether it holds modulo `𝔭` (measured: three accidents in 400 at `p = 97`).

## 15. Euclid and Pythagoras, for the problem and at 2

Harness `experiments/o026zh_tight_triples.py` (PASS, about 2 seconds).

`[D]` **Euclid for the problem.** A pencil is `N` lines in the plane: for each domain point `x`,
the line `y = u(x) + z·v(x)`. A bad challenge `z_i` with codeword `P_i` is a vertical line on
which `a` of the `N` lines pass through the points `(z_i, P_i(x))`. Two points determine a line.

`[P]` **Tight triples** (any evaluation set, any field, any challenges). If three distinct bad
challenges have `|A_1 ∩ A_2 ∩ A_3| ≥ k`, then
`(z_2 − z_3)P_1 + (z_3 − z_1)P_2 + (z_1 − z_2)P_3 = 0`: it has degree below `k` and vanishes on
the triple intersection, because `Σ (z_2 − z_3)(u + z_1 v) = 0` identically. So the third
codeword lies on the line through the first two. `[T]` by brute force on two domains.

`[P]` **What this alone proves.** With `M` bad challenges at agreement `a = αN` and `k = ρN`:
the triple intersections sum to `Σ_x C(d(x), 3) ≥ N·C(αM, 3)`, each is at most `αN`, so a share
`θ ≥ (α³ − ρ)/(α − ρ) − O(1/M)` of the triples are tight; some pair lies in `θ(M − 2)` tight
triples, all those challenges are collinear with it, and by the agreement lemma (§12) the pencil
has correlated agreement on at least `a − t/(θM − 1)` points. This is a proximity gap for every
evaluation set, valid when `α³ > ρ`, i.e. up to radius `1 − ρ^{1/3}`. That radius is known and
is *below* the Johnson radius `1 − ρ^{1/2}`; the argument is recorded because it is complete and
uses nothing but the axiom.

`[D]` **Where the known barrier sits, and what goes past it.** The triple argument is local: one
polynomial, `k` roots. Pairs give the Johnson radius only with algebra. The rank formula of §14
is the global version of the same axiom, all rows at once, and it needs only
`Σ_x (d(x) − 2)^+ ≥ (M − 2)k` in total, not `k` common points for any triple: that is how the
count reaches capacity. So the barrier is passed for challenges in general position, on `μ_N` as
on generic points (measured), and what remains is the same statement at the challenges of an
actual pencil (§14).

`[D]` **Pythagoras for the problem.** The pencil is a word of a product: exact lines in the
challenge direction, near-codewords in the domain direction. The two directions are the right
angle, and the fold is a quarter turn of it: the folded word at challenge `z` is the value at `z`
of the line through the values at `±√y`.

`[D]` **At 2.** Euclid's algorithm over a discrete valuation ring is division by the entry of
least valuation; it never fails and it is the elimination of §9. Pythagoras is the absence of
ties: in the basis `(1, π_n)` of one level over the next, `v(a + bπ_n) = min(2v(a), 2v(b) + 1)`,
and the two terms have different parity, so they never cancel (the corpus's one-tick law). The
ties that defeated the first-order criterion of §8 come from using a basis in which the points
coincide modulo `π`, not from the tower.

`[D]` **On bypassing an established obstruction.** Nothing in this section goes beyond a known
radius. The elementary route stops at `1 − ρ^{1/3}`, as it does on every code; the global rank
route reaches capacity for general challenges on the smooth domain, and its extension to
adversarial challenges is not proved.

## 16. Adversarial challenges: the count with the challenge values as unknowns

Section 14 proves and measures the rank formula for challenges in general position. For the
challenges of an actual pencil the values `z_i` are chosen by the adversary, so they are unknowns
of the system, not parameters.

`[D]` **The count.** Take a pencil with `M` bad challenges, codewords `P_i`, agreement sets `A_i`.
Group the codewords into blocks, a block being a maximal class of at least three collinear
codewords `P_i = P_0 + z_i V`; the rest are singletons. With `σ` singletons and `r` blocks, put
`δ(x) = Σ_B min(d_B(x), 2) + #{singletons containing x}` and `cross = Σ_x (δ(x) − 2)^+`. A
singleton carries `k` parameters and a block `2k`; the trivial solutions take `2k`; the challenge
values add `M` and the affine changes of `z` together with the scalings of the pencil remove `4`.
The slack is

    slack = (σ + 2r − 2)·k + M − 4 − cross .

A non-negative slack is what a dimension count allows; each unit of negative slack is one
condition met with no parameter left to meet it.

`[P]` **Block-free pencils.** Every `A_i` has at least `a` points, so `cross ≥ M·a − 2N` and
`slack ≤ 2w − 4 − M(c − 1)`. For block-free pencils `slack ≥ 0` is therefore the Schubert bound
`M ≤ 2(w − 2)/(c − 1)` of section 7, now read off the bipartite system.

`[D]` **With blocks.** If each block also has at least `a` points lying in two of its members, the
same step gives `(σ + 2r)·c ≤ 2w + M − 4`. With every block of size at most `b`, this is
`σ(c − 1) + r(2c − b) ≤ 2w − 4`, hence `M ≤ (2w − 4)·max(1/(c − 1), b/(2c − b))` when `b < 2c`.
For `b ≥ 2c` the count gives no bound: such blocks cost nothing. Their size is bounded by the
agreement lemma of section 12 instead: `m` collinear codewords give correlated agreement on at
least `a − t/(m − 1)` points.

`[T]` **Measured** (`experiments/o026zg_bilinear_count.py`; `N = 16`, `k = 8`, `t = 5`; 1500
forced-5 pencils per row, non-degenerate ones kept). Pencils with negative slack:

| p | smooth domain | 16 random points |
|---|---|---|
| 97 | 90 of 811 | 81 of 810 |
| 193 | 15 of 810 | 8 of 811 |
| 1009 | 0 of 811 | 0 of 811 |
| 4001 | 0 of 811 | 1 of 811 |

At `p = 1009` and `4001` on the smooth domain every block-free pencil has `M ≤ 6`, and `M` from 7
to 13 occurs only with a block (slack 0 to 2 throughout). The single exception on random points at
`p = 4001` is a pencil with `M = 6`, one block, slack `−2`.

`[D]` **Reading.** The count holds for adversarial challenges at large primes and fails at small
primes at a rate that falls faster than `1/p`, on both domains alike. It is not a theorem: the
exception at `p = 4001` shows that a pencil with a block can violate it without a small prime. The
smooth domain shows no advantage over random points here. What remains open is the same two
statements as before, now in one inequality: that the slack is non-negative for block-free
configurations at the named prime, and a bound for configurations with blocks of size at least
`2c`. The prize is not proved.

## 17. The bilinear transform: two projective lines and one reflection

`[P]` **Domain side.** For `y = φ(x) = (αx + β)/(γx + δ)` and `deg P < k`, the function
`(γx + δ)^{k−1}·P(φ(x))` is a polynomial of degree below `k`. So `RS[k]` on `X` is
`diag((γx + δ)^{k−1})·RS[k]` on `φ(X)`, and since agreement sets are unchanged by column scalings,
every statement about bad challenges depends only on the class of `X` under `PGL_2`. Distances,
progressions and cosets are not invariants; cross-ratios are.

`[P]` **Challenge side.** Replacing `(u, v)` by `(αu + βv, γu + δv)` moves the bad challenges by a
Möbius map of `P^1_z`, the point at infinity (the word `v`) included. This is the `GL_2` whose
dimension 4 is subtracted in the count of section 16.

`[T]` Both checked at `N = 8`, `k = 3`, `t = 2`, `p = 17` and `97`: the bad set of 200 of 200
pencils is carried to itself by a random Möbius map of the domain and by one of the challenge line
(`experiments/o026zf_bilinear_transform.py`).

`[D]` **What the smooth domain is, projectively.** `μ_N` is an orbit of a cyclic subgroup of order
`N` of `PGL_2(F_p)`, and its stabiliser is dihedral of order `2N`: the rotations `x → ζx` and the
reflection `x → 1/x`. The Cayley transform `s = (x − 1)/(x + 1)` carries it to the tangent points
`i·tan(πj/N)`; there `x → −x` is `s → 1/s`, `x → 1/x` is `s → −s`, and the fold `x → x²` is the
duplication `s → 2s/(1 + s²)`. Cyclic orbits of order `N` exist in `P^1(F_p)` for `p ≡ 1` and for
`p ≡ −1 mod N`; the split prime is the case where the two fixed points of the rotation are
rational, which is what makes the code a polynomial code with monomial syndromes. All cross-ratios
of points of `μ_N` are real cyclotomic units (ratios of products of sines).

`[P]` **The reflection is complex conjugation.** On the unit circle `x̄ = 1/x`. A row of the
gauge-fixed bipartite matrix of section 10 at the point `x` is a multiple of `(1, x, …, x^{k−1})`
in each block, and its conjugate is `x^{−(k−1)}` times the same row with the columns of each block
reversed. Hence, for real challenge values,

    conj(D) = ε · ∏_{rows} x^{−(k−1)} · D ,   ε = ±1 .

On `μ_N` the product is an `N`-th root of unity, so `D` is a real number times a `4N`-th root of
unity, and `D` and `conj(D)` generate the same ideal of `Z[ζ]`. A prime `𝔭` above `p` divides `D`
exactly when `𝔭̄` does: **accidents come in conjugate pairs**, and `p | D` at one prime forces
`p² | N(D)`. The same holds for every quantity whose vanishing is a `PGL_2`-invariant condition on
the configuration, because the reflected configuration is projectively the same one.

`[T]` At `N = 16`, `k = 4`, `M = 4`, the phase of `D` is a multiple of `2π/4N` in 200 of 200
configurations on `μ_16` and in 0 of 200 on 16 random points of the unit circle (there the
identity holds but the product is not a root of unity). Over `F_p`, `p = 97, 193, 257`, the
determinant of a configuration vanishes exactly when that of the inverted configuration does, 3000
of 3000 per prime.

`[D]` **Reading.** The conjugate-pair law doubles the price of an accident in the norm budget, from
`p` to `p²` per condition: the accident lives in the real subfield, of degree `N/4`. This is a
factor two in the exponent and does not close the squeeze, which is short by more than a constant.
What the transform does settle is the right category: the problem is a problem about `N` points on
a conic with a dihedral symmetry and a pencil on a second projective line, and only cross-ratios
of the two can enter a proof. The prize is not proved.

## 18. A line of codewords counts as two points

Section 16 left blocks of size at least `2c` unbounded. They are bounded, and the count absorbs them.

`[P]` **A block is a function.** Let the codewords `P_i = P_0 + z_i V`, `i ∈ B`, be collinear, and
put `u' = u − P_0`, `v' = v − V`. Agreement of `u + z_i v` with `P_i` at `x` reads
`u'(x) + z_i v'(x) = 0`. On the common zero set `Z = {u' = v' = 0}` this holds for every `z`; off
`Z` it holds for the single value `z(x) = −u'(x)/v'(x)`. So the agreement sets of a block are
disjoint outside `Z`, the fibres of one function `z : X∖Z → P^1`. With `s = a − |Z| ≥ 1`
(correlated agreement on `a − s` points and no more) a block has `m ≤ t/s + 1` members: this is
the agreement lemma of section 12 with its reason.

`[P]` **The count with blocks.** A block contributes `Σ_x min(d_B(x), 2) = 2|Z| + Σ_i |A_i∖Z| ≥
2a + (m − 2)s`, so

    slack ≤ 2w − 4 − σ(c − 1) − Σ_B [ 2(c − 1) + (m_B − 2)(s_B − 1) ] .

A block with `s = 1` costs `2(c − 1)` whatever its size: exactly two singletons. Non-negative
slack therefore reads

    σ + 2r ≤ 2(w − 2)/(c − 1)      (blocks with s = 1),

a bound on the number of *lines* through the configuration, with at most `t + 1` challenges on
each. Blocks with `s ≥ 2` are dearer by `(m − 2)(s − 1)` and smaller, `m ≤ t/s + 1`. The largest
`M` the count allows is `(w − 2)(t + 1)/(c − 1)`, from `(w − 2)/(c − 1)` blocks with `s = 1`.

`[T]` **Measured** (`experiments/o026zg_bilinear_count.py`, same pencils as section 16). The
disjointness, `m ≤ t/s + 1` and the displayed inequality hold on every pencil at every prime. At
`p = 1009` and `4001` on the smooth domain `σ + 2r ≤ 6 = 2(w − 2)/(c − 1)` on every pencil
(histogram at 4001: 3, 25, 766 pencils at `σ + 2r = 3, 4, 5`); the largest configuration is one
singleton and two blocks of six, `M = 13`, where the count allows 18.

`[D]` **Reading.** The structure of a bad pencil is a set of points and lines in the space of
codewords, each line a rational function on the domain with at most `t + 1` fibres, and the
dimension count bounds points plus twice lines by the Schubert number. The large blocks are the
known `(t + 1)/p` soundness loss of correlated agreement at one error more, not a new obstruction.
What is still unproved is the single statement `slack ≥ 0` at the named prime. The prize is not
proved.

## 19. What can and cannot be proved about the slack

`[X]` **"Slack ≥ 0 at the named prime" is not a true statement as it stands** (closing line of
section 18). Section 16 already has counterexamples on the smooth domain at split primes: 90 of
811 pencils at `p = 97` and 15 of 810 at `p = 193`, both `≡ 1 mod 16`. Splitness does not protect
the count. What decides it is `λ = C(N, t)/p^{c−1}`, the expected number of bad challenges of a
random pencil: negative slack is the Poisson tail of section 7, and it is present whenever `λ` is
not small.

`[P]` **Exact first and second moments, any domain.** For `z ≠ z'` the map
`(a, b) → (a + zb, a + z'b)` is a bijection of `F^{2w}`. So for a uniformly random pencil the
events "`a + zb` is the syndrome of a word of weight at most `t`" are pairwise independent, each
of probability `β = B/p^w ≤ λ/p`, and the number `M` of bad finite challenges has

    E M = pβ ≤ λ ,      Var M = pβ(1 − β) ,      P(M ≥ m) ≤ λ/(m − λ)² .

`[P]` **Third moment.** For three challenges the count of error triples on supports `T_1, T_2, T_3`
is `p^{3t − min(|U|, w)}`, `U = T_1 ∪ T_2 ∪ T_3`, because an MDS code has exactly `p^{max(0,|U|−w)}`
codewords supported in `U`. Up to three challenges the dimension count is a theorem on every
domain; the domain first enters at four.

`[T]` `experiments/o026yf_pairwise_moments.py`, `N = 16`, `k = 8`, `t = 5`, 6000 uniform pencils
per row: `E M = 0.457` and `0.448` at `p = 97` (smooth, random; `λ = 0.464`), `0.105` and `0.112`
at `p = 193` (`λ = 0.117`); `Var M/E M` between 0.990 and 1.004 against `1 − E M/p ≥ 0.995`. A
uniform pencil at `p = 97` on the smooth domain reaches `M = 6` with no planted challenge.

`[C]` **The statement that can be true.** Counting pairs (pencil, block-free configuration of `M`
challenges) by dimension gives `p^{2w−4}·λ^M` up to constants, so configurations should exist
exactly while this is at least 1. With `h = log_p C(N, t)`:

    M·(c − 1 − h) ≤ 2w − 4 ,     equivalently     slack ≥ −M·h .

This is the Schubert bound with the excess `c − 1` reduced by the entropy `h` of the supports. It
is empty when `h ≥ c − 1` (`λ ≥ 1`), where proximity gaps do fail, and tends to section 16 as
`p → ∞`. A proof needs the rank of the stacked system `[Λ_{T_i} | z_i Λ_{T_i}]` for four or more
supports at every choice of challenge values, not only general ones; Schwartz–Zippel on the
determinant of section 10 gives one factor `1/p` where the count needs `p^{−|slack|}`.

`[D]` **Reading.** Proved: the first three moments, on any MDS code. Not proved: anything about a
worst pencil beyond three challenges. The smooth domain and the split prime do not enter any
proved step of this section, and the measured counts are the same on random points. The prize is
not proved.

## 20. Direction: the fold puts the challenge line on the domain line

`[P]` **Fold = interleaving = pencil.** Write `U(x) = u(x²) + x·v(x²)`. A word on `μ_N` for `RS[k]`
is a pencil `(u, v)` on `μ_{N/2}` for `RS[k/2]`, and `Fold_z U = u + z v` is the value at `z` of the
line through the two points `(±x, U(±x))` of a fibre. On the diagonal `z = x` it returns `U(x)`. So
the two projective lines of section 17 are one line: the domain `μ_N` sits inside the challenge
line, and the pencil is the word (`experiments/o026yg_fold_diagonal.py`).

`[P]` **Multilinear dictionary.** With the binary digits of the exponent, `U(x) = Û(x, x², x⁴, …)`
for a unique multilinear `Û(z_1, …, z_n)`. `RS[2^m]` is the set of `Û` free of `z_{m+1}, …, z_n`,
the syndromes are the coefficients that contain a high variable, and a fold is the evaluation of the
lowest variable. The smooth domain is the curve `Γ = {(x, x², x⁴, …)}` in the box
`μ_N × μ_{N/2} × … × μ_2`.

`[P]` **Rows differ by one function.** `Fold_z U − Fold_{z'} U = (z − z')·v`. If `Q_z, Q_{z'}` are
the codewords at two bad challenges, `(Q_z − Q_{z'})/(z − z')` agrees with `v` on `A_z ∩ A_{z'}`,
and for a block-free configuration these divided differences are distinct for fixed `z`.

`[C]` **The lemma that would close.** Proofs that proceed one variable at a time (degree 1 in each
variable, two points per fibre) have no Johnson barrier on a product set. The missing statement is
their transfer from the box to the curve `Γ`: *a multilinear function on the box that is degree 1
on every fibre line and close to low degree on many rows `z_1 = const` is close to low degree on
`Γ`, with the loss counted in fibres.* The smooth domain enters as `Γ`, the number 2 as degree 1
per variable, the split prime as the rationality of the whole box. This is a direction, not a
result. The prize is not proved.

## 21. The transfer lemma of section 20 does not exist in the form stated

`[X]` **The conjecture of section 20 is retracted.** Made precise, it is one of two things, and
neither is a lemma.

`[P]` **(a) Measured on the box it is empty.** Let `Û` be the multilinear extension of a word `U`
and `P̂` that of a codeword. `Û − P̂` is a multilinear polynomial; if it is not zero it is non-zero
on at least a fraction `∏_j (1 − 2^{j−1}/N)` of the box, a bound independent of `U`, by
Schwartz–Zippel on a product of sets of size at least 2 (the last factor, `μ_2`, contributes `1/2`). So every
non-codeword is far from the code on the box, including `U = P +` one error, which is at distance
`1/N` on `Γ`. Box distance carries no information about distance on the curve, and no inequality
can transfer closeness from the box to `Γ`: the product-set arguments are strong because the box
has no words that are close and not equal, which is the whole content of the problem on `Γ`.

`[P]` **(b) Measured on the curve it is the problem.** The rows `z_1 = const` of `Û` restricted to
the next curve `Γ' = {(y, y², …)}` are the folds `u + z v`. "Close to low degree on many rows, hence
close on `Γ` with the loss counted in fibres" is mutual correlated agreement for the pencil
`(u, v)`, word for word. The multilinear dictionary renames the statement and adds no hypothesis.

`[D]` **What survives from section 20.** The three identities (fold = pencil, the diagonal `z = x`,
rows differing by the single function `v`) are true and are a change of coordinates. They do not
shorten the proof. The obstruction is unchanged from section 19: a rank statement for four or more
supports at arbitrary challenge values, which no step proved in this note supplies, and where the
measurements show the smooth domain behaving like random points. The prize is not proved.

## 22. The rank statement is the higher-order MDS property, and `μ_N` is generic for it

`[D]` **Identification.** The rank of the stacked system for four or more supports (sections 14,
19) is the statement that the column spans of the code meet in the generic dimension: the
higher-order MDS property, whose generic value is the partition formula of section 14 and which is
what gives list-decoding capacity for generic Reed–Solomon codes. The question for the smooth
domain is how far `μ_N` at a split prime is from it.

`[T]` **Order 4, `k = 4`** (`experiments/o026yf_mds4_census.py`, 400000 sampled quadruples of
3-subsets). In characteristic 0 every generic singularity occurs on `μ_N`, and `μ_N` has a few
more: 1306 at `N = 16` (0.33%), 83 at `N = 32` (0.02%). Accidents mod `p`, as a ratio to density
`1/p`:

| N | p = 97 | 193 | 257 | 1009 / 1153 | 4001 | random points |
|---|---|---|---|---|---|---|
| 16 | 0.575 | 0.448 | 0.351 | 0.188 | 0.052 | 0.71 – 0.86 |
| 32 | 0.971 | 0.937 | 0.932 | 0.880 | 0.844 | 0.89 – 1.04 |

`[D]` **Reading.** At `N = 16` the smooth domain has fewer accidents than random points and the
deficit grows with `p`: the determinants have bounded norm, so large primes cannot divide them
(the squeeze of the census note). At `N = 32` the deficit is gone at the same primes, and the
structural excess has shrunk by a factor of 16. So for the rank statement `μ_N` is a generic point
set up to a vanishing structured part, and its only advantage, the norm bound, is exhausted once
`N` grows at fixed `p`. A closing proof along this line is a proof of higher-order MDS at density
`1/p` for an explicit point set, with the smooth domain supplying the explicit structured
exceptions; it is not a proof that exploits a suppression special to `μ_N`. The prize is not
proved.

## 23. The quantum reading: the spin of an error, and the fold tree as a holographic code

`[P]` **The spin is the sign.** An error `(e, e')` on the fibre `{x, −x}` folds to
`(e + e')/2 + z(e − e')/(2x)`, which vanishes at exactly one challenge, its *spin*
`z = −x(e + e')/(e − e') ∈ P^1`. A fibre is a two-level system, the challenge is the axis along
which it is measured, and an error is invisible exactly along its spin. A single error at `x` has
spin `−x`, a single error at `−x` has spin `+x`: single errors have their spin on the domain
(the diagonal of section 20) and are seen by every challenge off `μ_N`. Only fibres with both
points corrupted carry a free spin. This is the adversary's degree of freedom, one point of `P^1`
per doubly corrupted fibre, and it is the function `z(x)` of section 18: a block is a set of
fibres with aligned spins (`experiments/o026yg_fold_diagonal.py`).

`[D]` **Carry.** At the next fold the surviving errors are again paired, and a spin at level `j`
is free only if both of its parents survived: the freedom halves at every level, as a carry does.
An error set of weight `T` on `μ_N` has at most `T/2^j` free spins at level `j`, and exactly that
many only if it is a union of cosets of `μ_{2^j}`. This is the torus-stabiliser amplification of
section 5 counted in spins.

`[D]` **Holographic dictionary.** The fold tower is a binary tree with boundary `μ_N` (the
Bruhat–Tits tree at 2), and an MDS code at each node is a perfect tensor. In that language:
- the rank across a cut of the tree, `min(|T^{2^r}|, 2^r)` in section 10, is a Ryu–Takayanagi
  formula: entropy equals the minimal cut;
- the percolation lemma of section 12 is the greedy reconstruction of the bulk from a boundary
  region;
- the partition rank formula of section 14 is the min-cut value of the network, and "rank equals
  min-cut" is what is known for generic tensors.
So the holographic statement of the open problem is: *the fold network of `μ_N` at a split prime
attains its min-cut ranks outside the aligned-spin configurations.* For generic tensors this is a
theorem; for this explicit network it is the higher-order MDS statement of section 22, and the
physics supplies the formula and the picture, not the proof.

`[D]` **What the spin picture adds.** A count of adversarial freedom that is intrinsic: free spins,
at most half the errors per level, all of it concentrated on coset-shaped error sets. A proof
would bound the bad challenges by the free spins (structured part, proved in sections 5 and 18 for
one line) plus a density-`1/p` term for spins that align by accident (not proved). The prize is not
proved.

## 24. A MacWilliams identity for pencils: the problem is the fibres of `c/c'` on the domain

`[P]` **Identity.** The Fourier transform of the set of syndromes of words of weight at most `t`,
at a character `ψ`, is the Krawtchouk sum `K̂(wt c_ψ) = Σ_{l ≤ t} K_l(wt c_ψ)` of the weight of
the dual codeword `c_ψ(x) = Σ_j ψ_j x^j`. Poisson summation over the `2w`-dimensional space of
pencils gives, for any challenges `z_1, …, z_M` (multiplicities counted beyond the unique radius),

    #{(a, b) : a + z_i b bad for all i} = p^{−(M−2)w} · Σ ∏_i K̂(wt c_i) ,

the sum over `M`-tuples of dual codewords with `Σ c_i = 0` and `Σ z_i c_i = 0`. The term with all
`c_i = 0` is the independent prediction `p^{2w}(B/p^w)^M`; everything else is the deviation.

`[P]` **What the deviation is.** The tuples are the combinations `c_i = α_i c^{(1)} + … ` of `M − 2`
free dual codewords with coefficients fixed by the `z_i`. For `M = 3` all `c_i` are multiples of
one codeword, so only the weight enumerator of an MDS code enters: the count is the same on every
domain (section 19). For `M = 4` the `c_i` are four fixed combinations of a pair `(c, c')`, and
`wt(c_i) = N − #{x ∈ X : (c/c')(x) = ζ_i}` up to common zeros. So the fourth moment is a
Krawtchouk-weighted census of **the fibres over four points of rational functions `c/c'` of degree
below `w` restricted to the domain**, and the `M`-th moment of the fibres of maps to `P^{M−3}`.

`[T]` `experiments/o026xr_macwilliams_pencils.py`, `N = 8`, `p = 17`, `t = 1`: both sides agree
exactly for `w = 2, 3` and `M = 3, 4`, on `μ_8` and on 8 random points. The values at `M = 3` are
equal on the two domains (7681 and 2305); at `M = 4`, `w = 2` they differ (3841 on `μ_8`, 4097 on
random points): the domain enters at four.

`[D]` **Reading.** This is the dual of the spin picture of section 23: there an error has a spin
`z ∈ P^1`, here a pair of parity checks has a ratio `c/c'`, and a large deviation needs a ratio
with large fibres inside the domain. On `μ_N` the functions with large fibres are known in
characteristic 0: the monomials `x^m`, whose fibres are cosets, and their Möbius images (the
torsion-coset theorem). That is the structured part, now as a statement about one rational
function. The accidental part is the statement that mod `p` no other `c/c'` of degree below `w` has
fibres on `μ_N` larger than chance allows, a value-distribution statement for rational functions on
a subgroup. Each ingredient has one place: RS duality gives the identity, the pencil gives `P^1`,
the smooth domain makes the fibres cosets, the split prime makes the domain rational. The prize is
not proved.

## 25. The dual pencil: coprime members, and the dihedral quotients

`[P]` **Dual pencil.** A ratio `c/c'` of parity checks (section 24) is the pencil of polynomials
`F_ζ = c − ζc'`, and its fibre over `ζ` is the root set of `F_ζ` in `μ_N`, so
`F_ζ = Λ_{S_ζ}·G_ζ` exactly (degree below `N`). For `ζ ≠ ζ'` the members are coprime once
`gcd(c, c')` is removed, so the fibres are disjoint. Four members satisfy two linear relations, a
bipartite system of the same shape as section 6 on the dual side, and its dimension count allows
`Σ_{i ≤ 4} n_i ≤ 2d + 1` for degree `d`: each point of excess is one condition on the cross-ratio
of the four challenges.

`[D]` **Where excess comes from.** A map `f` of degree `d` whose fibres lie in `μ_N` beyond the
count is, in the cases that occur, a quotient of `P^1` by a subgroup of the stabiliser of `μ_N` in
`PGL_2`, which is dihedral (section 17): the monomials `x^m` (cyclic subgroups, fibres are
cosets) and the Chebyshev-type maps `x^m + ζ x^{−m}` (dihedral subgroups, fibres are cosets
together with their reflections). The second family is structured and is not a coset family.

`[T]` **Degree 2** (`experiments/o026ue_dual_pencil_involutions.py`): an involution through two pairs of `μ_N`. In characteristic 0 the
dihedral involutions pair `N/2` or `N/2 − 1` pairs; every other involution pairs 2 (generic) or 3
and never 4 (3408 and 1632 at `N = 16`, 84000 and 20160 at `N = 32`). Mod `p`, extra pairs on
non-dihedral involutions: at `N = 16`, 1008 at `p = 97`, 96 at `p = 193`, none at `p = 257` and
`4001`; at `N = 32`, present at `p = 97, 193, 257` at about the chance rate and none at
`p = 4001`, where chance predicts several thousand.

`[D]` **Reading.** At degree 2 the dichotomy is exact in characteristic 0 (dihedral or at most one
point of excess), and mod `p` the accidents stop at a threshold that grows with `N`: the
condition is a 3 × 3 determinant of sums of two roots of unity, real up to a unit, so its norm is
bounded by a constant to the power `N/4`. The same bound at degree `d` is a constant to the power
`dN/4`, far above any prime of interest, so this is the squeeze again and not a proof. What is
new is the shape of the structured part: quotients by subgroups of a dihedral group, with the
reflection family alongside the cosets. The prize is not proved.

## 26. The technique: one tensor code on the grid domain × challenges

`[P]` **Identification.** The dual tuples of section 24, `{(c_i) : Σ c_i = 0, Σ z_i c_i = 0}`, are
the tensor product `𝒜_z = RS^⊥(X) ⊗ GRS_{M−2}(z)`: evaluations on the grid `X × {z_1, …, z_M}` of
polynomials `A(x, z)` of degree at most `w` in `x` (divisible by `x`) and below `M − 2` in `z`, with
column multipliers `1/∏_{j≠i}(z_i − z_j)`. So

    #{pencils bad at z_1, …, z_M} = p^{−(M−2)w} · Σ_{A ∈ 𝒜_z} ∏_{rows i} K̂(wt A(·, z_i)) :

the row-weight enumerator of a product of two Reed–Solomon codes, one on the domain and one on
the challenges. A row of `A` vanishes on a fibre; a zero pattern is the trace on the grid of a
curve of bidegree `(w, M − 3)` in `P^1 × P^1`
(`experiments/o026xr_macwilliams_pencils.py`).

`[D]` **What the technique does in each setting.**
- *Three challenges:* the second factor has dimension 1, rows are proportional, the count is the
  MDS weight enumerator: exact on every domain (section 19).
- *Low moments:* any statement that involves the values of `(c, c')` on at most `w` points of the
  domain is domain-independent, because evaluation of the dual code at `w` points is onto. This is
  the `w`-wise independence behind sections 19 and 24, and it is where the product structure is
  fully tractable.
- *Challenges in general position:* the second factor is a generic MDS code and the count is the
  partition formula (section 14).
- *Challenges in a subgroup `μ_{M}`:* both factors are cyclic, `𝒜_z` is an abelian code on the
  torus `μ_N × μ_M` with a rectangle of frequencies, and the two-dimensional transform
  diagonalises it. Then an error pattern `E(x, z)` with all rows bad has its `z`-frequencies
  `m ∉ {0, 1}` equal to codewords supported on the union `T` of the supports, that is
  `Ê_m = Λ_{T^c}·G_m` with `deg G_m < |T| − w`. For `|T| ≤ w` this forces `E` affine in `z` and
  gives correlated agreement at once; for `|T| > w` the parameter count is `2w − Mc`, independent
  of `|T|`, the Schubert count again.
- *Structured part:* zero patterns invariant under a subgroup of the dihedral stabiliser of `μ_N`
  (section 25) are curves pulled back from the quotient.

`[D]` **Attempt, and where it stops.** Averaging the identity over the challenges turns the product
of Krawtchouk sums into collision counts of `c/c'` on the domain, `#{x_1, …, x_j : f(x_1) = … =
f(x_j)}`. For `j ≤ w` these are fixed by the MDS property. The Krawtchouk sums have degree `t` in
the fibre size, so `M` challenges need collisions among up to `Mt` points, and `Mt > 2w` in the
regime of interest: the count leaves the range where the product code is tractable exactly where
the dimension count turns negative. No step proved here controls that range. The technique
organises every earlier result of this note as a statement about one code on one grid; it does
not bound the worst pencil. The prize is not proved.

## 27. The structured part: symmetric configurations live on the quotient line

`[P]` **Sectors.** Let `G` be a subgroup of the dihedral stabiliser of `μ_N` in `PGL_2`
(section 17). `G` acts on the words and, through the twist `P ↦ (γx + δ)^{k−1}·P(φx)`, on `RS[k]`.
The quotient `P^1/G` is again a projective line (Lüroth), and the code is the direct sum of its
sectors, each a (generalised) Reed–Solomon code on the quotient domain `μ_N/G`. For rotations
`G = μ_m` this is the fold: `RS[k] = ⊕_{j<m} x^j·RS[k_j](x^m)` on `μ_{N/m}`. For a reflection
`x → ζ/x` the sectors are the palindromic and antipalindromic polynomials, which are polynomials
in the Chebyshev variable `x + ζ/x`, on the points `x + ζ/x`.

`[P]` **Quotient theorem (rotations).** An error support invariant under `G = μ_m` is the pull-back
`π^{−1}(T')` of a set on the quotient, and its locator is a polynomial in `x^m`. So the conditions
`Λ_T ⋆ (a + zb) = 0` decouple by sector: *`z` is bad for the pencil with the invariant support
`π^{−1}(T')` if and only if `z` is bad for every sector pencil on the quotient domain with the
common support `T'`.* A symmetric configuration at level `N` is an interleaved configuration at
level `N/m`: the sectors are the rows, and the same challenge and the same support act on all.
`[D]` The same statement for subgroups containing a reflection follows from the sector
decomposition above; it is not checked here.

`[T]` `experiments/o026zza_quotient_sectors.py`: `N = 16`, `k = 8`, `p = 97`, `G = {±1}`; 40
pencils, every `z` and every invariant support of two fibres: the two sides agree in every case.

`[P]` **Consequences.**
- *No amplification in challenges.* The bad set of a symmetric configuration is the intersection
  of the bad sets of its sectors, so it is no larger than that of one sector: a pencil for a
  Reed–Solomon code of the same rate on `N/m` points with `t/m` errors. What symmetry multiplies is
  the number of supports serving one challenge (section 5), not the number of challenges.
- *Induction.* The structured part at level `N` is contained in the full problem at the levels
  `N/m`, interleaved. A bound proved for all levels below `N` holds for every symmetric
  configuration at level `N`, with the same constants.
- *Spins.* For `G = {±1}` the two sectors are the two components of the spin of section 23; a
  free spin is a fibre where both sectors carry an error, and aligned spins are a common support.

`[D]` **Reading.** This closes the structured part as a *reduction*: exactly symmetric
configurations are never worse than unsymmetric ones one level down, by an identity that uses the
smooth domain (the stabiliser), the split prime (the quotient map is rational) and the code
(sectors are again Reed–Solomon). It does not bound the base of the induction, which is the
unsymmetric part, and supports that are invariant only up to a few points are not treated. The
prize is not proved.

## 28. The base of the induction: what it is, and why nothing here closes it

`[D]` **Statement of the base.** After section 27 what remains is: for configurations with trivial
stabiliser in the dihedral group, the stacked system of section 19 has the rank given by the
partition formula, up to an excess whose cost is a factor `1/p` per unit. Three facts already in
this note constrain how it can be stated.

`[T]` **"Unsymmetric implies generic" is false already in characteristic 0.** Section 25: of the
involutions through two pairs of `μ_N` that are not dihedral, 32% at `N = 16` and 19% at `N = 32`
carry a third pair. These are coincidences of cross-ratios of roots of unity, not symmetries. So
the base must allow a bounded excess for unsymmetric configurations, and the torsion-coset theorem
describes the exceptional set only up to such sporadic points.

`[T]` **The domain is generic for the rank statement once `N` grows.** Section 22: accident ratios
0.84 to 0.97 at `N = 32` against 0.89 to 1.04 on random points.

`[P]` **The exactly tractable range ends before the base begins.** Sections 19, 24, 26: the count
is determined by the MDS property for three challenges and for statements on at most `w` points;
the regime of interest has `Mt > 2w`.

`[D]` **Why each tool of this note stops.**
- Norm and conjugate-pair bounds (sections 17, 25): a constant to the power `dN/4` against `p`.
- Schwartz–Zippel on the determinant (section 19): one factor `1/p` where `p^{−|slack|}` is needed,
  and it needs the determinant non-zero mod `p`, which is the statement itself.
- Moments (section 19): average over pencils, no worst case beyond three challenges.
- The quotient theorem (section 27): moves symmetric configurations down a level and does nothing
  to a configuration with trivial stabiliser.
- The tensor identity (sections 24, 26): exact, with alternating Krawtchouk signs and no positivity
  argument.

`[D]` **Assessment.** The base is the statement that an explicit Reed–Solomon code is higher-order
MDS at density `1/p` outside a described exceptional set. No argument in this note proves it for
any order above three, and the measurements give no sign of a mechanism special to `μ_N` that
would. The prize is not proved.

## 29. Higher-order MDS on `μ_32`: one and two conditions occur at the chance rate

`[D]` **Context.** The base of section 28 for an explicit code is the explicit form of a known
theorem for generic and for random evaluation points (generic Reed–Solomon codes are higher-order
MDS; random ones reach list-decoding capacity over fields of size linear in the length). For an
explicit point set it is open, and for some structured domains it is false. The assumption every
count in this note rests on is that accidents are independent: `e` conditions cost `p^{−e}`.

`[T]` **Test at two conditions** (`experiments/o026zzb_mds_two_conditions.py`; `k = 4`, five
pairwise disjoint 3-subsets of `μ_32`, 3000000 samples). One condition holds at 0.99 to 1.02 of
`1/p`. Both hold in 629, 161, 88 samples at `p = 97, 193, 257`, that is 1.97, 2.00, 1.94 of
`1/p²`, where chance is exactly `2/p²` (two independent conditions, plus the rank drop of the
first three rows). Random points give 629, 148, 60.

`[T]` **With overlapping supports** (scratch run, same sizes, supports not disjoint) the double
rate is 2.6 to 6.0 of `1/p²` on `μ_32` and 2.8 to 7.6 on random points, growing linearly in `p`:
a fraction of about 1.5% of overlap patterns makes the two conditions dependent for every point
set. This is the partition formula, not an accident, and the smooth domain shows less of it than
random points.

`[D]` **Reading.** At the first order where independence could fail, it holds on `μ_32` to the
precision of the sample, and the smooth domain is indistinguishable from random points. This
supports the entropy-corrected count of section 19 as the true law and gives no handle for a
proof: the techniques that prove the random case use the randomness of the points, and nothing
measured here distinguishes `μ_N` from them in either direction. The prize is not proved.

## 30. The generic-matrix and reduced-intersection-matrix arguments on `μ_N`: where each stops

Symbolic attempt only; no new computation. Statements about the published arguments are from
memory and should be checked against the sources before being relied on.

`[D]` **Generic-matrix argument.** It proves that a determinant `D(x_1, …, x_N)` attached to a
pattern of supports is a non-zero polynomial in the evaluation points. On `μ_N` this gives exactly
two things: (i) `D(ζ^{i_1}, …)` is an element of `Z[ζ]` that is either zero (a characteristic-0
exception, section 28) or of bounded norm (the squeeze); (ii) by Schwartz–Zippel on the grid
`μ_N^m`, a pattern is singular for at most a fraction `(Σ_i deg_{x_i} D)/N` of its placements on
the domain. The individual degrees are of order `Lk`, and `k = ρN`, so the fraction bound exceeds
1. The argument needs a domain much larger than the degree; an explicit domain of size `N` with a
code of constant rate is outside it.

`[D]` **Reduced-intersection-matrix argument.** It shows full column rank with high probability
over random points by exposing the points one at a time: at a faulty index the determinant is a
non-zero univariate polynomial in the new point, which is uniform and independent of the earlier
ones, so the index costs `Lk/q`; a short certificate of faulty indices keeps the union bound small.
On `μ_N` there is no fresh point: the only random variable of the protocol is the challenge. The
transposed argument exposes challenges one at a time: for fixed supports and fixed earlier
challenges the system is singular for at most `deg_{z_M} D ≤ c` values of the new challenge,
*provided the determinant is not identically zero in `z_M`*. That proviso is the rank statement at
the earlier challenges, and the union bound over supports is `C(N, t)` per challenge with no
certificate to shrink it: the supports are chosen by the adversary after the points are fixed, the
opposite order from the random-points proof. What would transfer is a certificate lemma: *a
singular configuration contains a sub-configuration of bounded size that is already singular*.
Sections 12 and 18 (percolation, lines) are certificates of this kind for the structured part;
none is known here for the unstructured part.

`[D]` **Quantum.** Two separate things. (a) As an attack model: a prover with quantum access to
the random oracle finds a bad challenge with `Q` queries with probability of order `Q²ε` where the
classical bound is `Qε`; this changes the target for `ε`, not the mathematics of bounding it.
(b) As a proof tool: the symmetric part is a hidden-subgroup structure in the dihedral group
(section 27), for which the cyclic subgroups are found by Fourier sampling and the reflections are
the hard dihedral case; this identifies the stabiliser of a configuration and does nothing for a
configuration with trivial stabiliser. No quantum argument here bounds the base.

`[D]` **Assessment.** Both classical arguments use an order of quantifiers (points random, supports
adversarial afterwards, domain large against the degree) that the smooth domain at constant rate
reverses. The one transferable idea is the certificate lemma above. The prize is not proved.

## 31. Hidden variables, and the certificate lemma

Symbolic; the only data used are those of sections 7, 16 and 19.

`[D]` **The hidden variables of a bad pencil.** Three, each already in this note: the *stabiliser*
of its supports in the dihedral group (section 27; found sector by sector, the rotation part by a
transform over `μ_m`); the *spin field* `z(x)` on doubly corrupted fibres (sections 18, 23), whose
level sets are the lines; and the *core*, the challenges that determine the pencil. In FRI terms
the stabiliser is the depth to which the configuration survives folding intact, and the spin field
is what a fold erases.

`[X]` **The certificate lemma of section 30 is false in its small-core form.** A pencil has
`2w − 4` parameters and each (challenge, support) pair imposes `c` conditions, so
`M_0 = ⌈(2w − 4)/c⌉` pairs determine it; the forced-5 pencils of section 16 are built this way
(`w = 8`, `c = 3`, rank 15 of 16). Every further bad challenge is one more accident for a pencil
already fixed, and sections 7 and 19 show these arriving independently, Poisson with mean `λ`. A
configuration of slack `−j` is `j` independent events on top of its core and contains no singular
sub-configuration smaller than itself: at `p = 97` the block-free pencils with `M = 7` and `8`
have every 6-subset at slack `≥ 0`.

`[D]` **The form that is true, and what it reduces the problem to.** *Every bad pencil is determined
by a core of at most `M_0 + 1` of its pairs.* For fixed supports the configurations form a variety
`V_T` in the unknowns (pencil, challenges), cut out by `Mc` equations in `2w − 4 + M` unknowns
over `F_p`, with expected dimension equal to the slack. Negative slack means `V_T` is expected
empty over the algebraic closure, and it is non-empty exactly on a locus of supports of
codimension `|slack|`. So the open statement is: *the supports drawn from `μ_N` meet that locus no
more often than `p^{−|slack|}`*. This is the same count as section 19 stated on the parameter
space of supports, where the points of `μ_N^t` are torsion points of a torus and the locus is a
subvariety; the characteristic-0 form of that statement is the torsion-coset theorem and the
mod-`p` form is not known at this ratio of `N` to `p`.

`[D]` **Assessment.** The hidden structure is fully described for the structured part. For the
unstructured part there is no small certificate: the accidents are independent, which is why they
are rare and also why no local argument sees them. The prize is not proved.

`[X]` **Correction to section 31.** The sentence "at `p = 97` the block-free pencils with `M = 7`
and `8` have every 6-subset at slack `≥ 0`" was not computed and is withdrawn. Section 16 records
block-free configurations with `M = 6` at slack `−1` and `−2` at `p = 97`, so a 6-subset of a
larger configuration can have negative slack. The retraction of the small-core lemma therefore
rests on the argument only (a core of `M_0` pairs determines the pencil, and further challenges
arrive at the Poisson rate of sections 7 and 19); it has status `[D]`, not `[T]`, and no test of
sub-configurations has been run.

## 32. The owed test: cores of the negative-slack pencils

`[T]` `experiments/o026zzc_subconfiguration_cores.py`, the negative-slack pencils of section 16 on
the smooth domain (`N = 16`, `k = 8`, `t = 5`). For each, the smallest sub-configuration of at
least three challenges with negative slack (single lines excluded, where the gauge count does not
apply):

| p | pencils | core = whole configuration | proper core | core size 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 97 | 90 | 48 | 42 | 5 | 11 | 51 | 23 |
| 193 | 15 | 9 | 6 | 2 | 3 | 7 | 3 |

No core has size 3, as the MDS argument of section 19 requires.

`[D]` **Reading.** The small-core lemma fails for the majority: in 48 of 90 and 9 of 15 pencils
no proper sub-configuration is singular, and most cores have six or seven challenges, the number
that determines the pencil plus one or two. This is the independent-accident picture of
section 31, now measured, so its status there moves from `[D]` to `[T]` for this parameter set.
A minority (16 of 90, 5 of 15) do have a core of four or five challenges: the first order at which
the domain enters (sections 19, 24) is also the first at which accidents occur. The prize is not
proved.

## 33. The cross-ratio spectrum: sparse only when `p` is far above `N³`

`[D]` **The idea.** A four-challenge core whose ratio `c/c'` is a Möbius map carries four points of
the domain to the four fibre values, so the cross-ratio of those values must be a cross-ratio of
four points of `μ_N`. Call the set of such values the spectrum `Ξ`. If `Ξ` is a small part of
`F_p`, few challenge quadruples can host such a core.

`[T]` **Size of the spectrum** (`experiments/o026zzd_cross_ratio_spectrum.py`). In characteristic 0,
`|Ξ| = 267, 2859, 27243` at `N = 16, 32, 64`, about `N³/10`. Mod `p` it is all of `F_p∖{0, 1}` at
`p = 97` for `N = 16, 32` and at `p = 193, 257` for `N = 32, 64`; it is 267 of 3999 values at
`N = 16`, `p = 4001`, 2847 of 65535 at `N = 32`, `p = 65537`, and 22203 of 65535 at `N = 64`,
`p = 65537`.

`[D]` **Reading.** The constraint is real only when `p` is well above `N³/10`. At the primes of
section 32 (`p = 97, 193` with `N = 16`) the spectrum is everything and the test is vacuous, so
the four-cores found there are not explained or excluded by it. For a ratio of degree `d` the
corresponding spectrum is the set of quadruples of fibre values with excess, whose size grows
like a power of `N` that increases with `d`, so it fills `F_p` unless `d` is below a small
multiple of `log p / log N`. The technique bounds cores of bounded degree at large primes: a
fraction of order `N³/p` of challenge quadruples for degree 1. It does not reach the degrees
`d ≈ w` of the problem. The prize is not proved.

## 34. The shortcut for the structured part: self-similarity down to a level where the prime is large

`[D]` **The property.** FRI already contains the mechanism. A fold sends a fibre `{x, −x}` to the
point `x²`, and an error set `T` to its image `T'`:
- a fibre with both points corrupted (a free spin, section 23) gives one error at the next level
  unless the challenge hits its spin: the relative density of errors is *preserved*;
- a fibre with one point corrupted gives one error at the next level for every challenge off the
  domain: the relative density *doubles*.
So the only error sets that are not made worse for the prover by a fold are the symmetric ones,
and for those the quotient theorem of section 27 says the configuration at level `N` *is* an
interleaved configuration at level `N/2`, with the same rate, the same relative density and the
same challenge. A configuration with stabiliser `μ_m` is the same problem at level `N/m`.

`[D]` **Why this is a shortcut.** Follow a structured configuration down the tower until its
stabiliser is exhausted. Two things can happen.
1. It reaches a level `N_0` so small that `p` exceeds the norm bound there. Then there are no
   accidents at all: every singular configuration at level `N_0` is one in characteristic 0, the
   characteristic-0 ones are described by the dihedral quotients (sections 25, 27) and the lines
   (section 18), and the bad challenges can be computed exactly. This is the regime measured in
   sections 7, 16 and 25: at `N = 16` no negative slack at `p = 1009, 4001`, no extra pairs from
   `p = 257`. For a field of 64 bits or more the squeeze covers these bottom levels with a wide
   margin; the exact value of `N_0` for a given `p` has not been computed.
2. It becomes unsymmetric at a level `N/m` still above `N_0`. Then it is an unsymmetric
   configuration there, interleaved, and its bad set is the intersection over the sectors.

`[C]` **Conjecture E (equidistribution), the only unproved input.** At every level `N' = N/2^j`
above `N_0`, configurations with trivial dihedral stabiliser are singular mod `p` with excess `e`
no more often than a constant times `p^{−e}`, outside the sporadic characteristic-0 coincidences
of bounded excess (section 28). Evidence: sections 19, 22, 29, 32.

`[D]` **Conditional statement.** Assume E at the levels above `N_0`. Then for a pencil on `μ_N`
without correlated agreement the bad challenges are: at most `t/s + 1` on each line (section 18,
proved), with `σ + 2r` bounded by the entropy-corrected Schubert count of section 19 at the level
where the configuration becomes unsymmetric (from E), and nothing beyond the characteristic-0
count at the levels below `N_0` (squeeze). Symmetry never adds challenges (section 27, proved).
The pieces are proved or measured separately; their assembly into one inequality with explicit
constants has not been written out, and step 1 needs the norm bound made explicit for the
determinants of the stacked system, not only for the degree-2 case of section 25.

`[D]` **What uses what.** The smooth domain gives the tower and the stabiliser; the split prime
makes every quotient map rational and puts the bottom of the tower inside the squeeze; the code
gives sectors that are again Reed–Solomon; FRI gives the dichotomy preserved/doubled. The prize is
not proved: it is reduced, conditionally and without explicit constants, to conjecture E.

## 35. Assembly: the statement, and the two inputs it needs

Notation: `RS[k]` on `μ_N`, `w = N − k`, `t` errors, `c = w − t`, `a = N − t`,
`h = log_p C(N, t)`. A pencil has *no correlated agreement* if no pair of codewords agrees with
`(u, v)` jointly on `a` points.

`[P]` **Step 1, lines.** The bad challenges of a pencil split into `σ` singletons and `r` lines
(maximal classes of at least three collinear codewords). On a line the agreement sets are disjoint
outside the common set `Z`, and without correlated agreement `|Z| ≤ a − 1`, so a line has at most
`t + 1` challenges (section 18). Hence `M ≤ σ + r(t + 1)`.

`[P]` **Step 2, count.** `slack ≤ 2w − 4 − (σ + 2r)(c − 1)` (sections 16, 18).

`[P]` **Step 3, symmetry.** If every support of the configuration is invariant under `μ_m`, the
configuration is an interleaved one at level `N/m` with the same challenges, `m` sectors, a common
support of `t/m` points, and the same total number `c` of conditions per challenge (section 27).
Its supports are drawn from `C(N/m, t/m)` sets, so its entropy is `h/m` up to lower order.

`[D]` **Conditional statement.** Assume
- **S** (characteristic 0): over `Q(ζ_N)`, every pencil on `μ_N` without correlated agreement has
  `slack ≥ 0`, that is `σ + 2r ≤ 2(w − 2)/(c − 1)`;
- **E** (equidistribution): a configuration that is not singular in characteristic 0 is singular
  mod `p` with slack `−j` for at most a `p^{−j}` proportion of its placements, uniformly over the
  levels `N/2^i`.
Then by a first-moment count over configurations (section 19) every pencil without correlated
agreement has `(σ + 2r)(c − 1 − h) ≤ 2w − 4`, and so

    M ≤ (t + 1)·(w − 2)/(c − 1 − h)       whenever  h < c − 1 .

`[X]` **Section 34 said one unproved input; the assembly needs two.** Writing the steps out shows
what section 34 passed over.
1. *S is not proved.* The quotient theorem moves configurations whose supports share a rotation
   stabiliser. The characteristic-0 exceptional configurations are not only those: section 28
   records unsymmetric coincidences of bounded excess at degree 2, and nothing here bounds the
   excess of unsymmetric characteristic-0 exceptions at higher degree. The evidence for S is the
   sampled forced-5 pencils at `N = 16` at large primes (section 16: no negative slack in 811 at
   `p = 1009` and `4001`); torus-fixed pencils (section 5) were not in that sample.
2. *The bottom of the tower is not explicit.* The level below which `p` exceeds the norm bound is
   known only for the degree-2 determinant of section 25.
3. *E is a conjecture*, with the evidence of sections 19, 22, 29, 32, all at `N ≤ 32`, `k = 4` or
   `8`.
4. *The passage from E to a bound for every pencil* is a first-moment count: it bounds the number
   of singular configurations by its expectation being below 1. That is valid as stated only if E
   holds with a constant uniform over all configurations, which is a stronger form than what was
   measured.

`[D]` **Status.** The proved parts are Steps 1 to 3. The bound follows from S and the uniform form
of E; neither is proved. The proof is not closed. The prize is not proved.

## 36. Statement S on the torus-fixed pencils

`[T]` `experiments/o026zze_torus_fixed_slack.py`, `N = 16`, `k = 8`, `t = 5`, `p = 4001` and
`65537` as a stand-in for characteristic 0. The 28 pencils of two monomial syndromes, the family
missing from the sample of section 16: none has correlated agreement at `t` errors; 24 have no bad
finite challenge; 4 have exactly four, all singletons, slack 0. The two primes agree. So
`σ + 2r ≤ 4`, below the Schubert number 6, on the family where symmetry is largest. (The value
`−20` printed for the 24 empty configurations is the formula at `M = 0` and carries no meaning.)

`[D]` **Status of S.** Supported on uniform forced pencils (section 16) and on the torus-fixed
pencils (here), at one parameter set. Not proved: no argument in this note bounds the slack of an
arbitrary pencil over `Q(ζ_N)`, and pencils with a smaller stabiliser (fixed by `μ_m` only, or by
a reflection) have not been sampled. The structured part is not closed. The prize is not proved.

## 37. The quotient theorem for every support: spin-labelled recursion

`[P]` **Statement.** Let `T ⊂ μ_N` be any error support, with `d` fibres `{x, −x}` contained in `T`
(double) and `t − 2d` fibres meeting `T` in one point (single). Split the word into its two
sectors on `μ_{N/2}` (section 27). Then an error supported on `T` is the same thing as a pair of
sector errors with common support `T' = π(T)`, `|T'| = t − d`, in which
- on a double fibre the pair `(e_0, e_1)` is free (a free spin, section 23), and
- on a single fibre it is pinned to the line `e_0 = ±x·e_1`, the sign being the point of the
  fibre that is corrupted.
The count is exact: each sector has excess `c' = w/2 − (t − d)`, the two sectors give
`2c' = c − (t − 2d)` conditions, and the `t − 2d` pinned spins give the rest, total `c`.
Sections 23 and 27 are the two extreme cases (`d = 0` and `d = t/2`).

`[D]` **What it gives.** Every configuration at level `N`, symmetric or not, is an interleaved
configuration at level `N/2` with a label in `{free, +, −}` on each error point, and the recursion
continues down the tower; nothing is lost and nothing is assumed. "Structured" has an intrinsic
meaning: the free labels. For a challenge off the domain a pinned point always remains an error
after the fold, so only free spins can align with the challenge, and the number of free spins at
depth `j` is at most `t/2^j`.

`[D]` **What it does not give.** A bound on the slack. The recursion is an exact change of
description, like section 20; statement S (section 35) is unchanged by it. No technique found in
this note closes the structured part. The prize is not proved.

## 38. Statement S is false: sector pencils

`[X]` **S (section 35) is retracted.** `experiments/o026zzf_sector_pencils.py`, `N = 16`, `k = 8`,
`t = 5`, Schubert number 6, pencils without correlated agreement at `t` errors, identical results
at `p = 4001` and `p = 65537` (so the configurations are characteristic-0 ones):

| family | pencils | min slack | max `M` | max `σ + 2r` |
|---|---|---|---|---|
| fixed by `μ_2`, classes (0, 1) | 101 | 2 | 12 | 4 |
| fixed by `μ_4`, classes (0, 1) | 90 | −8 | 16 | 10 |
| reflection, both palindromic | 47 | −30 | 23 | 18 |
| reflection, palindromic and antipalindromic | 92 | 2 | 8 | 4 |

In the scratch run over all classes the violations are in `μ_4` classes (0, 1) and (1, 0), in both
reflection families with equal signs (up to `M = 24`, slack `−31`), and once in `μ_2` classes
(1, 1).

`[D]` **Why.** When `a` and `b` lie in the same sector of a symmetry (both palindromic), or in
sectors whose errors share supports, the pencil is a pencil for the *quotient* code alone. There
the parameters are those of the quotient: for the reflection the palindromic syndromes have
dimension `w' = 4` and a symmetric error of weight 5 is two pairs and a fixed point, `t' = 3`, so
the excess is `c' = 1`. With `c' − 1 = 0` a support imposes no condition beyond fixing its
challenge: every symmetric support gives a bad challenge for every pencil of the sector. The
count is governed by the quotient parameters `(w', t', c')`, not by `(w, t, c)`.

`[X]` **Correction to section 27, "no amplification in challenges".** The bad set of a symmetric
configuration is the intersection over sectors, but a sector in which the pencil vanishes imposes
nothing, and the remaining sector has excess about `c/|G|`. The statement "no larger than a pencil
of the same rate with `t/m` errors" is true and is not reassuring: that pencil has a smaller
excess, and its Schubert number `2(w' − 2)/(c' − 1)` is larger and unbounded when `c' ≤ 1`.
Symmetry does add challenges, through the loss of excess under the quotient.

`[D]` **What replaces S.** The characteristic-0 statement must be taken over all quotients:
`σ + 2r` is bounded by the largest Schubert number `2(w_G − 2)/(c_G − 1)` over the subgroups `G` of
the dihedral stabiliser and their sectors, and is unbounded in terms of `(w, c)` alone when some
quotient has `c_G ≤ 1`. In that case the number of bad challenges is of the order of the number of
`G`-invariant supports. This is a measured phenomenon at one parameter set with a derived
explanation; whether it yields many bad challenges relative to `p` at parameters of interest
depends on the number of invariant supports against `p`, and has not been computed. The prize is
not proved.

## 39. The structured law: count the invariant supports of the quotient

`[C]` **Mechanism.** A pencil lying in one sector of a subgroup `G` of the dihedral stabiliser is a
pencil for the quotient code, with parameters `(w_G, t_G, c_G)`. Its bad challenges obey the count
of sections 16 and 19 *at the quotient parameters and with the invariant supports*: about
`#{G-invariant supports} / p^{c_G − 1}` of them. When `c_G = 1` every invariant support gives a bad
challenge for every pencil of the sector.

`[T]` **Test of the prediction** (`experiments/o026zzg_invariant_support_count.py`, palindromic
pencils, `w = 8`, `t = 5`, `p = 4001`; quotient `t' = 3`, `c' = 1`; invariant supports are two
pairs `{x, 1/x}` and the fixed point, `C(N/2 − 1, 2)` of them):

| N | predicted | bad challenges measured |
|---|---|---|
| 16 | 21 | 16 to 23 |
| 32 | 105 | 90 to 106 |

With `t = 3` (quotient excess 2) no pencil with three or more points and lines appears at either
size, as the factor `1/p` predicts.

`[D]` **Reading.** The number of bad challenges of the worst structured pencil is a count of
invariant supports, independent of `p` when the quotient excess is 1, and it grows with `N` as the
binomial predicts. For a dihedral subgroup of order `2m` the quotient excess is about `c/(2m)` and
the invariant supports number about `C(N/2m, t/2m)`; at `2m ≈ c` this is `C(N/c, t/c)`, which
reaches `p` when `c` is about `N·H(t/N)/log_2 p`. That is the same threshold as the
entropy-corrected count of section 19 for unstructured pencils. If the extrapolation holds, the
structured pencils attain in characteristic 0 the threshold that the random ones attain by
accident, and the two parts of the problem have one answer. The extrapolation beyond the
reflection at `c = 3` is not tested. The prize is not proved.

## 40. Gluing: the obstruction to the count is a shortened tensor code

`[P]` **Gluing system.** Take the agreement sets `A_i` as charts with the codeword `P_i` on each,
and a line `(α_x, β_x)` at every point, with one equation `P_i(x) = α_x + z_i β_x` per incidence
`x ∈ A_i`. Let `h⁰` be the dimension of its solutions and `h¹` that of its cokernel. Then
`h⁰ − h¹ = Mk + 2N − #incidences`, and removing the trivial solutions and the free lines at points
covered at most once,

    non-trivial dimension = (M − 2)k − cross + h¹ .

The first two terms are the all-singletons count of section 14; everything the partition formula
adds is `h¹`.

`[P]` **The obstruction.** By transposition, `h¹` is the dimension of the space of arrays `λ` on
the incidences whose rows are dual codewords of `RS[k]` and whose columns lie in `GRS_{M−2}(z)`:
the tensor code of section 26 *shortened to the agreement pattern*. Equivalently, the error cells
`{(i, x) : x ∉ A_i}` form an erasure pattern for the sum code `RS[k] ⊗ F^M + F^N ⊗ RS_2(z)`
(codeword rows plus pencil columns), and `h¹` measures its failure to be correctable
(`experiments/o026zzh_obstruction_tensor_code.py`: the identities hold on 300 of 300 random
configurations on `μ_16`).

`[D]` **The technique this names.** Mutual correlated agreement is an erasure-correction question
for a product of two Reed–Solomon codes, the second of codimension 2: *which erasure patterns
with at most `t` cells per row are correctable.* For generic row codes this is the theory of
maximally recoverable tensor codes, where correctability is governed by a combinatorial
regularity condition on sub-rectangles and the case of one column parity is the higher-order MDS
theorem (stated from memory; to be checked against the sources). The pencil is the case of two
column parities. The partition formula of section 14 is the regularity condition for that case;
the sector pencils of section 38 are patterns whose rows and columns are both invariant, where the
row code restricted to the pattern is far from generic. The rank statement, the structured law and
the accidents are one question about one code: the dimension of `RS^⊥(μ_N) ⊗ GRS_{M−2}(z)`
shortened to a pattern. The prize is not proved.

## 41. One formula for both parts: the `p`-ary entropy

`[C]` **Formula.** Write `h_G = log_p #{G-invariant supports}` and `c_G` for the excess of the
quotient by a subgroup `G` of the dihedral stabiliser (`G` trivial: `h = log_p C(N, t)`, `c`).
Sections 19 and 39 say the same thing at every level of the tower:

    log_p (number of bad challenges) ≈ max over G of [ h_G − (c_G − 1) ] .

With `h_G ≈ h/|G|` and `c_G ≈ c/|G|` the bracket is `(h − c)/|G| + 1`. In the regime `h < c` it
increases with `|G|` and is largest at the deepest non-degenerate quotient, `|G| ≈ c`, where it is
`h/c`. So the worst pencil without correlated agreement has about

    M ≈ C(N, t)^{1/c} ≈ C(N/c, t/c)

bad challenges, independently of `p`, and the gap holds with error `ε` exactly when this is below
`εp`:

    c/N  ≳  H_2(t/N) / log_2 p .

`[D]` **What the formula is.** `1 − t/N − H_2(t/N)/log_2 p` is, to first order, `1 − H_p(t/N)`,
the list-decoding capacity over an alphabet of size `p`. The statement is that mutual correlated
agreement on the smooth domain holds up to the `p`-ary capacity and not beyond: unstructured
pencils reach the bound by counting (section 19), sector pencils reach it in characteristic 0
(sections 38, 39), and the two thresholds are the same number.

`[T]` **Consistency with the two measurements** (section 39; `w = 8`, `t = 5`, `c = 3`). The
formula's `C(N, t)^{1/c}` is 16 at `N = 16` and 59 at `N = 32`; measured 16 to 23 and 90 to 106;
the exact invariant-support count is 21 and 105. The cube-root form is right to within a factor
of two and the invariant-support form to within the spread.

`[D]` **Scope.** The formula is an extrapolation from one symmetry (the reflection) at one excess
(`c = 3`) and two sizes, combined with the unstructured count, which is itself a conjecture
(section 35, E). It has not been tested at any quotient with `|G| > 2`. The smooth domain enters
through the tower of quotients, the split prime through their rationality, and the code only
through `(w, t, c)`. The prize is not proved.

## 42. Sector pencils: the lower bound is a theorem

`[P]` **Theorem.** Let `m` divide `N`, let `a, b` be syndromes supported on the indices
`j ≡ r mod m` of the window `1..w`, `w_r` of them, and let `T = π^{−1}(T')` be a union of `t'`
cosets of `μ_m`, `t = m·t'`. Then `Λ_T(x) = Λ_{T'}(x^m)`, and of the `c` conditions
`Λ_T ⋆ (a + zb) = 0` only those at positions `≡ r mod m` are non-trivial: they are the
`c_r = w_r − t'` conditions `Λ_{T'} ⋆ (a' + z b') = 0` of the quotient. If `c_r = 1` this is one
equation, and `T` is bad at the single challenge

    z_{T'} = − ⟨Λ_{T'}, a'⟩ / ⟨Λ_{T'}, b'⟩ ,

a ratio of two linear forms in the elementary symmetric functions of `T'`. Hence the pencil has at
least as many bad challenges as this function takes values on the `C(N/m, t')` invariant supports.
For `t' = 1` it is a Möbius function of the coset, so the values are distinct: at least `N/m`.
When `m` divides `w` and `t`, `c_r = 1` means `c = m`.

`[T]` **Test at order 4** (`experiments/o026zzi_rotation_sector_pencils.py`; `w = 8`, `t = 4`,
`c = 4`, `p = 65537`, classes 0 and 1, five random pencils each): at `N = 16, 32, 64` every
pencil has no correlated agreement at `t` errors and exactly `4, 8, 16` bad challenges, all
singletons, 30 of 30. The count equals the number of invariant supports exactly; no other support
contributes.

`[D]` **What is proved and what is not.** Proved: the lower bound, for every `m`, class and `t'`
with `c_r = 1`, as a count of values of an explicit rational function; it uses the smooth domain
(cosets), the split prime (the cosets are rational) and the window structure of the code. Not
proved: that these pencils have no correlated agreement (measured), that no further supports
contribute (measured, `t' = 1`), and how many distinct values `z_{T'}` takes for `t' ≥ 2`
(the formula of section 41 assumes about `min(p, C(N/m, t'))`). The upper bound, that no pencil
does worse, is the open half. Whether this family is in the literature has not been checked. The
prize is not proved.

## 43. The conditional theorem, with every hypothesis named

For a subgroup `G` of the dihedral stabiliser and a sector, write `w_G` for the dimension of the
sector's syndromes, `c_G` for its excess, `C_G` for the number of `G`-invariant supports and
`h_G = log_p C_G`. `G` trivial gives `(w, c, C(N, t), h)`.

`[D]` **Hypotheses.**
- **H1 (equidistribution, uniform).** For every `G`, sector and family of `M` invariant supports
  not singular in characteristic 0, the pencils of the sector that are bad at `M` given challenges
  with those supports number at most `K·p^{2w_G − M c_G}`, with `K` independent of the family.
- **H2 (classification in characteristic 0).** Every configuration singular in characteristic 0
  is a sector configuration for some `G`, apart from configurations of excess at most a constant
  `e_0`.
- **H3 (values).** For a sector with `c_G = 1` the function `z_{T'}` of section 42 takes at least
  `κ·min(p, C_G)` values.

`[D]` **Statement.** Under H1 and H2, a pencil on `μ_N` without correlated agreement has at most

    max over G of  min( (t + 1)·(w_G − 2)/(c_G − 1 − h_G) ,  (t + 1)·C_G )  + O(e_0)

bad challenges, the first term read as infinite when `c_G − 1 ≤ h_G`. Under H3 the sector pencils
of section 42 attain `κ·min(p, C_G)` when `c_G = 1`. Hence, under H1 to H3, the gap holds with
error `ε` when `max_G C_G^{(c_G = 1)} ≤ εp/(t + 1)` and fails when it exceeds `εp/κ`; with
`C_G ≈ C(N/c, t/c)` this is the threshold `c/N ≈ H_2(t/N)/log_2 p` of section 41.

`[D]` **Proof under the hypotheses.** Lines carry at most `t + 1` challenges and count twice
(section 18, proved). For a fixed `G` and sector, the number of triples (pencil, `M` challenges,
`M` invariant supports) is at most `K·p^{2w_G + M − M c_G}·C_G^M` by H1; a pencil with `M` such
challenges exists only if this is at least 1, which gives the first term. When `c_G = 1` each
invariant support fixes at most one challenge (section 42, proved), which gives the second. H2
says every other characteristic-0 configuration costs at most `e_0`, and H1 with `G` trivial
covers the rest.

`[X]` **What the request asked for and what this is.** Equidistribution for the prime part (H1 with
`G` trivial) does not by itself give the upper bound. The smooth domain and the split prime supply
the quotient theorem, the sector lower bound and the tower of parameters `(w_G, c_G, C_G)`, all
proved. They do not supply H2: the note has no proof that the characteristic-0 exceptions are
exhausted by sectors, and section 28 records unsymmetric ones at degree 2. H1 is needed in every
sector, not only for `G` trivial, and uniformly. H3 is tested only for `t' = 1`. The first-moment
step bounds existence by an expected count and is valid only with the uniform constant `K`. The
theorem is conditional on H1, H2 and H3; none is proved. The prize is not proved.

## 44. H2 is false as stated: characteristic-0 exceptions are mostly unsymmetric, and rare

`[X]` **H2 (section 43) is retracted in the form "singular in characteristic 0 implies sector, up
to bounded excess".** `experiments/o026zzj_char0_excess_symmetry.py`, the higher-order MDS setting
of section 29 (`k = 4`, five pairwise disjoint 3-subsets of `μ_N`, 3000000 samples), with
"symmetric" taken in the weak sense that some non-trivial dihedral element permutes the supports:

| N | excess 1 | of which symmetric | excess 2 | of which symmetric |
|---|---|---|---|---|
| 16 | 1664 | 27 | 121 | 24 |
| 32 | 115 | 0 | 2 | 0 |

Unsymmetric configurations of excess 2 exist in characteristic 0 (97 at `N = 16`, 2 at `N = 32`).

`[D]` **What the numbers do show.** Symmetry is enriched among the exceptions (0.07% of all
five-support configurations at `N = 16`, 1.6% at excess 1, 20% at excess 2), but most exceptions
are sporadic coincidences among roots of unity. Their density falls quickly with `N`: excess 1
from `5.5·10^{−4}` to `3.8·10^{−5}`, a factor 14; excess 2 from `4.0·10^{−5}` to `6.7·10^{−7}`, a
factor 60, when `N` doubles. Two sizes do not fix a law, but the factors are close to `2^4` and
`2^6`: each further unit of excess costs about a further factor `N^{−2}`.

`[C]` **Replacement for H2.** In characteristic 0 the unsymmetric singular configurations of
excess `e` have density at most a constant times `N^{−2e}` among placements: the cyclotomic
integers behave, for these coincidences, like a residue field of size about `N²`. If so, the
characteristic-0 part is not a classification problem but a second equidistribution statement,
with `N²` in the role of `p`, and the sectors are where it fails. This is read off two sizes at
one small parameter set and is not tested in the pencil setting. The prize is not proved.

## 45. The group-ring lift

`[P]` **Lift.** Replace every root of unity `ζ^a` by a formal `X^a` and compute in
`Z[C_N] = Z[X]/(X^N − 1)`. A determinant `D` becomes `D̃ = Σ_a d_a X^a` with integer `d_a`, and
`D̃(ζ^j)` is the same determinant for the configuration with all exponents multiplied by `j`: the
evaluations at characters of order `N, N/2, …` are the configuration at every level of the fold
tower. Because `N` is a power of 2, the only relation is `ζ^{N/2} = −1`, so

    D = 0 in characteristic 0   ⟺   d_a = d_{a+N/2} for all a   ⟺   (1 + X^{N/2}) divides D̃ .

Singularity in characteristic 0 is a statement about integers: the signed multiset of exponents is
antipodally balanced. Modulo 2 the group ring is `F_2[Y]/Y^N` with `Y = X − 1`, a local ring, and
`1 + X^{N/2} = Y^{N/2}`; so a singular configuration has `ν(D̃) ≥ N/2`, where `ν` is the `Y`-adic
valuation of `D̃ mod 2`, computed from the parities `d_a` by Lucas' rule.

`[T]` **Test** (`experiments/o026zzk_group_ring_lift.py`; `k = 4`, four disjoint 3-subsets,
400000 samples). The balance criterion finds 217 singular configurations at `N = 16` and 16 at
`N = 32`, the rates of section 44, with no prime involved. Every one has `ν ≥ N/2`; in fact 211
of 217 and 14 of 16 have `D̃ ≡ 0 mod 2` outright. Among non-singular configurations `ν` ranges
from 6 to `N`, and `D̃ ≡ 0 mod 2` occurs in 5.8% at `N = 16` and 0.045% at `N = 32`. A singular
`D̃` has few non-zero coefficients (mean 7.0 and 3.1, against 14.4 and 27.3): the determinant
collapses in the group ring to a small multiple of `1 + X^{N/2}`.

`[D]` **Reading.** The characteristic-0 exceptions of section 44 are not coincidences of
cross-ratios in any deep sense: they are configurations whose exponent multiset cancels down to
an antipodal pair, and almost all of them are already visible modulo 2. The technique gives an
exact integer test, a binary necessary condition, and one object carrying all levels of the
tower. It does not yet give a count of balanced configurations in terms of `N`, which is what the
`N^{−2e}` conjecture of section 44 needs, and it has not been applied to the pencil system. The
prize is not proved.

## 46. Handoff: how to think about the problem, what is established, where to push

**Picture.** A pencil `(u, v)` on `μ_N` and its bad challenges are one object on a grid
domain × challenges. Each bad challenge is a codeword on an agreement set; the question is when
these local pieces glue into one line `P_0 + zV`. Everything in this note is a way of counting the
obstruction to gluing.

**Established** (`[P]` unless marked).
- Lines: collinear codewords are the fibres of one function `z(x)`; at most `t + 1` per line; a
  line counts as two points (section 18).
- Count: `slack ≤ 2w − 4 − (σ + 2r)(c − 1)`; three challenges are exact by the MDS property;
  first and second moments exact on any domain (sections 16, 19).
- Identity: the number of pencils bad at given challenges is a Krawtchouk-weighted sum over the
  tensor code `RS^⊥(X) ⊗ GRS_{M−2}(z)`; the obstruction `h¹` is that code shortened to the
  agreement pattern (sections 24, 26, 40).
- Symmetry: a `μ_m`-invariant configuration is a configuration of the quotient code; every support
  is a spin-labelled interleaved support one level down (sections 27, 37).
- Lower bound: sector pencils with quotient excess 1 have one bad challenge per invariant support
  (section 42); measured exactly `N/4` at order 4 `[T]`.
- Group ring: a determinant lifted to `Z[X]/(X^N − 1)` vanishes in characteristic 0 iff
  `d_a = d_{a+N/2}`; then it is divisible by `Y^{N/2}` modulo 2 (section 45).

**Refuted** (`[X]`, with the section that did it): the reflection conjecture; the box-to-curve
transfer (21); "slack ≥ 0 at the named prime" (19); the small-core certificate lemma for the
majority (31, 32); statement S and "symmetry adds no challenges" (38); H2, "characteristic-0
exceptions are sectors" (44).

**Conjectured law** `[C]` (sections 41, 43). With `h_G` the entropy of `G`-invariant supports and
`c_G` the quotient excess, `log_p #bad ≈ max_G [h_G − (c_G − 1)]`. The threshold is
`c/N ≈ H_2(t/N)/log_2 p`, the `p`-ary list-decoding capacity. Random pencils reach it by counting,
sector pencils reach it in characteristic 0.

**What a proof needs, in order of how much the smooth domain helps.**
1. *Characteristic 0* (no prime): the density of unsymmetric balanced configurations. Section 44
   suggests about `N^{−2}` per unit of excess. The group-ring lift makes this a count of
   antipodally balanced exponent multisets, with an inductive shape: `Z[C_N]` is the pair
   (`Z[C_{N/2}]`, `Z[ζ_N]`) glued modulo 2, so singular at level `N` forces the fold to be even.
   Partial measurement `[M]` (scratch, `k = 4`, four disjoint 3-subsets): the fold is even in 74%
   of configurations at `N = 16` and 8.3% at `N = 32`; balanced given an even fold is `8·10^{−4}`
   and `5·10^{−4}`. The run at `N = 64` was not completed. This is the most promising open avenue
   and the only one where 2, the sign relation and the tower all do work.
2. *Sectors*: an upper bound matching the lower bound of section 42, and the number of values of
   `z_{T'}` for more than one coset (H3).
3. *The prime* (H1): equidistribution of accidents, uniformly and in every sector. Every
   measurement (sections 22, 29, 32) shows `μ_N` behaving like random points once `N` grows at
   fixed `p`; no technique here touches it, and it should be carried as a stated conjecture.

**Working assumptions about the mechanism.**
- The elegant part is the structured part, and it is self-similar: quotient, spin, sector, group
  ring are four descriptions of one recursion down the 2-power tower.
- The number 2 enters as the single relation `ζ^{N/2} = −1` and as the local ring `F_2[Y]/Y^N`;
  the split prime enters only by making every quotient and every lift rational.
- There is no smooth-domain shortcut for the accidental part; the norm bound helps only where
  `p` exceeds a constant to the power `dN/4`.
- Reformulations are cheap and bounds are not: of some thirty directions in this note, each exact
  statement was a change of description, and each bound was either an average over pencils or the
  dimension count.

**Do not repeat.** Classification of sub-cases; norm squeezes at large `N`; Schwartz–Zippel on the
determinant; small-core certificates; the cross-ratio spectrum beyond degree 1; any argument that
needs the domain large against the degree.

**Next actions.** Finish the two-factor measurement at `N = 64`; lift the pencil's stacked system
to the group ring and check that sector pencils are the configurations balanced at every level;
check the sector lower bound against the literature; write H1 to H3 with explicit constants.
The prize is not proved.

## 47. The quadratic step: discriminant, trace, norm, and an induction on excess

Symbolic only; nothing in this section has been run.

`[D]` **Each level is one quadratic equation.** A fibre `{x, −x}` is the pair of roots of
`T² − y`, `y = x²`. Its discriminant is `4y`: the fibre is rational exactly when `y` is a square.
A split prime is one for which every discriminant in the tower is a square; the factor 4 is why
each step is ramified only at 2.

`[P]` **Trace, norm, Pythagoras.** Write a quantity at level `N` as `D = A(y) + x·B(y)`. Then
`D(x) + D(−x) = 2A` and `D(x)·D(−x) = A² − y·B²`, so `A² = y·B² + D(x)D(−x)`. For an error on a
fibre with sector parts `(e_0, e_1)` the norm `e_0² − y·e_1²` is `e(x)·e(−x)`, which vanishes
exactly when one point of the fibre is uncorrupted: the pinned spins of section 37 are the points
of the conic `e_0² = y·e_1²`, the free spins are the points off it.

`[D]` **Even/odd criterion** (believed exact, not checked against the harness). The roots `±ζ` are
Galois conjugate, so `D(ζ) = 0` if and only if `D(−ζ) = 0`, hence `A + ζB = 0` and `A − ζB = 0`:
*a determinant is singular at level `N` exactly when its even part and its odd part are both
singular at level `N/2`.* One condition at level `N` is two at level `N/2` and `N/2` integer
conditions at the bottom, the balance equations of section 45 obtained one quadratic step at a
time.

`[D]` **Consequences for an induction.** The hypothesis at level `N/2` is about two quantities
vanishing together, so the induction runs on excess and doubles it at each step down. The norm
`A² − y·B²` lives one level down and is multiplicative, a candidate for the quantity an induction
carries. If one condition at level `N/2` has density about `(N/2)^{−2}`, two give about `16/N⁴`,
against the measured factor 14 per doubling for excess 1 (section 44); for excess 2 the same
reasoning predicts a steeper fall than the measured factor 60, so the heuristic is not right as it
stands.

`[D]` **First check for a later session.** Verify the even/odd criterion on the singular
configurations found by `experiments/o026zzk_group_ring_lift.py`. The prize is not proved.

## 48. The even/odd criterion is exact, and the two-factor count at `N = 64`

`[P]` **Even and odd parts.** Let `N = 2^n` and `D̃ = Σ_a d_a X^a` in `Z[X]/(X^N − 1)`. Write
`D̃ = A(X^2) + X B(X^2)`, so the coefficient of `Y^j` in `A` is `d_{2j}` and in `B` is `d_{2j+1}`.
Over `Q(ζ_{N/2})` the extension `Q(ζ_N)` has basis `1, ζ_N`, and
`Φ_N(X) = X^{N/2} + 1 = Φ_{N/2}(X^2)`. So `D̃` is zero in `Z[ζ_N]` if and only if `A` and `B` are
both zero in `Z[ζ_{N/2}]`. On coefficients, `d_a = d_{a+N/2}` for every `a` if and only if the
even coefficients and the odd coefficients each satisfy the balance relation one level down.
This is the criterion of section 47.

`[P]` **An even fold is the valuation.** In characteristic 2, `X^{N/2} + 1 = (X + 1)^{N/2}`. So
`d_a ≡ d_{a+N/2} (mod 2)` for every `a` if and only if the `(X+1)`-adic valuation of `D̃ mod 2`
is at least `N/2`. Characteristic-0 singularity implies an even fold, and the even fold is exactly
`ν ≥ N/2`. The density factors as an identity of events,

    P(D̃ = 0 in Z[ζ_N]) = P(ν ≥ N/2) · P(balanced | ν ≥ N/2).

`[T]` `experiments/o026zzl_two_factor_sector.py`, exact integer arithmetic, the determinant of
section 45. Both equalities hold with no mismatch on every sample. `N = 16` and `32` are the
seed and the `400000` samples of section 45; `N = 64` is `4000000` samples from the same seed.

| N | even fold `ν ≥ N/2` | balanced | balanced given an even fold |
|---|---|---|---|
| 16 | 296493 / 400000 = 0.7412 | 217 | 217/296493 = 7.32·10^{−4} |
| 32 | 33435 / 400000 = 0.08359 | 16 | 16/33435 = 4.79·10^{−4} |
| 64 | 4982 / 4000000 = 0.001246 | 20 | 20/4982 = 4.01·10^{−3} |

The scratch quoted in section 46 (74%, 8.3%, `8·10^{−4}`, `5·10^{−4}`) is this count, and the
`N = 64` run is the one that note left unfinished. A constant factor per doubling is already
false. The even-fold rate falls by 8.87 and then by 67. The conditional rate falls by 1.53 and
then rises by 8.39. The product falls by 13.6 and then by exactly 8:
`5.425·10^{−4}`, `4·10^{−5}`, `5·10^{−6}`.

`[T]` **The two parts are not exchangeable.** Samples in which only the even part is singular,
and only the odd part: 3649 and 4333 at `N = 16`, 155 and 328 at `N = 32`, 20 and 1191 at
`N = 64`. The joint divided by the product of the two rates is 4.93, 109, 1650. Section 47's
`16/N^4` lies below the measured density by 2.2, then 2.6, then 5.2. The independent-product
heuristic falls faster than the determinant, and the dependence of the two parts strengthens at
each doubling.

`[D]` **Reading.** The factor the prime 2 contributes is `P(ν ≥ N/2)`, and it is not geometric in
`N`. The conditional factor is not monotone, so an induction that multiplies two falling
densities of shape `N^{−2}` does not fit the third point. The prize is not proved.

## 49. Full balance is the zero polynomial, and the configuration is unsymmetric

`[T]` Depth of the singular determinants of section 48. Depth `log_2 N` means every coefficient
is equal. All coefficients equal to the same non-zero constant would still be zero in `Z[ζ_N]`;
no such determinant occurs. Every full-depth determinant in the census is the zero element.

| N | zero polynomial | depth 1 | depth 2 | symmetry |
|---|---|---|---|---|
| 16 | 107 | 107, of nnz 16, 8, 12, 4 in counts 77, 21, 4, 5 | 3, all of nnz 16 | 216 with none, one reflection, no rotation |
| 32 | 14 | 2, of nnz 22 and 28 | 0 | none of the 16 |
| 64 | 19 | 1, of nnz 52 | 0 | none of the 20 |

`[X]` **The sparsity sentence of section 45, as a reading.** The means 7.0 and 3.1 were measured
on these samples and are right. They are means against the zero polynomial. The 110 non-zero
singular determinants at `N = 16` have mean 13.8 non-zero coefficients, against 14.4 for a
non-singular one. At `N = 32` the two non-zero singular determinants have 22 and 28 coefficients.
A singular determinant is the zero element, or it is as dense as a generic element.

`[D]` **The rate that is still visible.** The zero polynomial occurs at
`2.68·10^{−4}`, `3.5·10^{−5}`, `4.75·10^{−6}`, and the product with `N^3` is 1.10, 1.15, 1.25.
The proper balance is 110, 2 and 1 samples. At `N = 64`, 19 of the 20 characteristic-0
singularities are the determinant vanishing at every character. None of the 20, and none of the
16 at `N = 32`, is moved to itself by a non-trivial rotation or reflection. The rotation orbits
are a different set, counted in section 50. The prize is not proved.

## 50. The sector challenge polynomial is balanced at every level, and it is the only one

`[P]` **Lift of the labels.** Let `H = ⟨X^m⟩` in `C_N`, `M = N/m`, `Y = X^m`. For `t' = 1` each
invariant support is one coset, and the label of the coset is an element of `H`. The monic
polynomial on the labels, `Q(Z) = Π_{j < M} (Z − Y^j)` in `Z[C_N][Z]`, satisfies `Q(YZ) = Q(Z)`,
because `YZ − Y^j = Y (Z − Y^{j−1})` and `Y^M = 1`. Each coefficient therefore obeys
`c_k (Y^k − 1) = 0`. The linear coefficient is `−Σ_{h ∈ H} h`, the norm of `H`, which `Y − 1`
annihilates, so it is invariant under every translation in `H`. The image of `H` in `Z[ζ_N]` is
`μ_M`, each element once, so `Q ≡ Z^M − 1` modulo `1 + X^{N/2}`. A sector pencil evaluates a
Möbius function of the label (section 42). A non-constant Möbius map is injective, so the pencil
whose challenge equals the label — and every non-degenerate sector pencil — has exactly
`M = N/m` distinct challenges in characteristic 0. That is `κ = 1` for H3 at `t' = 1`. For the
pencil with challenge equal to the label, the challenge polynomial is `Q` itself.

`[P]` **Uniqueness.** An element of `Z[H]` with coefficients in `{0, 1}`, annihilated by `Y − 1`,
has all coefficients equal, so it is `0` or the norm of `H`. Among sets of distinct labels, the full
set of cosets is the unique nonempty set whose linear coefficient is balanced at every level. The sum over the index-2 subgroup is annihilated by `Y^2 − 1` and
not by `Y − 1`.

`[T]` Both statements, for `m ∈ {2, 4, 8}` and `N ∈ {16, 32, 64}`: `Q − (Z^M − 1)` is divisible
by `1 + X^{N/2}`, the linear coefficient is the norm, and the index-2 sum is not fixed by
translation by `Y`. Every `μ_4`-orbit of a 3-subset has balance depth 0, 64 orbits at `N = 16`
and 896 at `N = 32`, and the symmetry test sees the rotation. The locator determinant of a
rotation orbit is not a balanced configuration. The balanced object is the challenge polynomial
of the full set of cosets.

`[D]` **Literature, read in KKH 2026/782 §2.1.** The vanishing polynomial of a quotient set `S`
is `X^{r m} + c_1 X^{(r−1)m} + ⋯` with `c_1 = −Σ_{x ∈ S} x`. The two words are the leading
monomials `u_0 = x^{r m}` and `u_1 = x^{(r−1)m}`, and the bad challenge is `c_1`. That is
section 42's ratio, specialised to the two leading locator coefficients. For `|S| = 1` the
challenge is one value per coset, the count `N/m` above, and it needs no hypothesis on `p`. For
`1 ≤ r ≤ s/2` and `p > s^{s/2}`, KKH's Lemma 1 is the distinct-value lower bound for this one
pencil: at least `2^r · C(s/2, r)` distinct sums. KKH attributes the shape of the construction
to BCH⁺25 §7. KKH's Appendix A counts values of a list at one point after quotienting, which is
a different count from the number of values of one rational function on the invariant supports.
Section 42's bound for an arbitrary pencil of quotient excess 1 is the excess-1 case of the same
construction, and the `t' = 1` distinctness is the part that does not need a large prime. H3 at
`t' ≥ 2`, for a general sector pencil, is the distinct-sum question, and the explicit bound on
the page is Lemma 1's, for the sum, under `p > s^{s/2}`. The prize is not proved.

## 51. H1, H2, H3 with the constants the measurements support

`[D]` **H1, for the family that was measured.** The constant `K` of section 43 is not known
uniformly in the pattern. For four disjoint 3-subsets and one condition, the accident ratios of
section 22 at `N = 32` are at most 0.971, so on those five primes the accidental singularities
number at most `n/p`. For two conditions, section 29, the count is at most `2n/p^2`: the ratios
against the model `2/p^2` are 1.94 to 2.00. Write `K_1 = 1` and `K_2 = 2` for these two
patterns at these sizes. No measurement here sets `K` for a general family, a general sector, or
a general number of challenges.

`[D]` **H2, density, three sizes.** The classification form is retracted (section 44). The
density of a characteristic-0 singularity of the 4-triple determinant is the product in section
48. Multiplied by `N^2` it is 0.139, 0.041, 0.020, so `C = 0.14` remains an upper bound on this
range while the ratio leaves it. The zero-polynomial part, multiplied by `N^3`, is 1.10, 1.15,
1.25. The form the third size supports is a zero polynomial at about `N^{−3}`, together with a
proper balance that is one sample in four million at `N = 64`. A constant in front of `N^{−4}`
does not fit: `16/N^4` is the heuristic of section 47, and section 48 records how far below the
measurement it sits.

`[P]` **H3 at `t' = 1`.** `κ = 1`. Exactly `N/m` distinct values (section 42), and the lift of
section 50 reduces the monic polynomial to `Z^{N/m} − 1`.

`[D]` **H3 at `t' ≥ 2`.** For the two-monomial pencil, KKH's Lemma 1 gives at least
`2^{t'} C(s/2, t')` distinct values when `p > s^{s/2}` and `t' ≤ s/2`. A single `κ` for every
sector pencil and every `t'` is not available.

`[D]` **Where to push.** The characteristic-0 count has separated. The object still visible at
`N = 64` is the zero element of the group ring: four locator vectors dependent at every
character, the configuration unsymmetric, the rate tracking `N^{−3}` on three sizes. A
description of those configurations, or a proof of the rate, is the characteristic-0 half of
section 46. The mod-2 factor `P(ν ≥ N/2)` is the other half. It fell by 67 on the last
doubling, past any `N^{−2}`, and it has no formula yet. The prize is not proved.

## 52. The norm identity fails at the first product

Harness `experiments/o026zzm_norm_descent.py` (PASS, a few seconds). The four-triple
matrix is `det_coeffs` from `experiments/o026zzl_two_factor_sector.py`.

The identity proposed for the induction was

    D_N(T) = u · Norm(D_{N/2}(T_0), D_{N/2}(T_1)),

with `u` a monomial built from the spins and `(T_0, T_1)` the parity halves: even
exponents halved, odd exponents shifted by one and halved. `Norm` is the field norm of
section 48, the form `A^2 − X^2 B^2` on that pair of lower minors. The same sentence was
checked with `Norm(D_0, D_1)` read instead as the element `D_0 + X D_1`. The determinant
is the one of sections 45–51: one row for each support, columns the elementary symmetric
sums `e_j` in `Z[ζ_N] = Z[X]/(X^{N/2} + 1)`.

`[P]` **One support factors.** Let `E` be the even part of a support `T` and `O` the odd
part, `E' = E/2`, `O' = (O − 1)/2`, and `Y = X^2`. In `Z[X, Z]/(X^N − 1)`,

    ∏_{a ∈ T} (1 + Z X^a) = P_{E'}(Z) · P_{O'}(X Z),

because an even point contributes `1 + Z Y^b` and an odd point contributes `1 + Z X Y^c`.
This is the interleaved-image identity, for one locator, before any minor is formed.
`[T]` every subset of `Z/8Z`, and every subset of size at most 6 in `Z/16Z`.

`[P]` **Two points.** For the singletons `{a}` and `{b}`,

    D_N({a},{b}) = X^b − X^a.

Write `X^{2α} = Y^α` and `X^{2α+1} = X Y^α`. Let `u_0(x)` be `Y^{x/2}` when `x` is even and
`0` when `x` is odd, and let `u_1` carry the other coset, so `X^x = u_0(x) + X u_1(x)`. The
determinant is linear in that column, hence

    D_N({a},{b}) = (u_0(b) − u_0(a)) + X (u_1(b) − u_1(a))
                 = ι(D_{N/2}(T_0)) + X ι(D_{N/2}(T_1)).

A missing half contributes the column entry `0`, so the two differences are the
half-determinants. The field norm has no extra monomial:

    N(D_N({a},{b})) = D_{N/2}(T_0)^2 − Y D_{N/2}(T_1)^2.

`[T]` every pair at `N = 4, 8, 16, 32`, no mismatch.

`[X]` **The stated identity, at `N = 4`.** Supports `{0}` and `{1}`. Then `D = X − 1`, even
part `−1`, odd part `1`. The half-determinants are `D_0 = −1` and `D_1 = 1` in
`Z[ζ_2] = Z`, and the field norm is `2`. A monomial times an element of `Z` is a single term
`± n X^k`. The element `X − 1` is not of that form:

    D_4({0},{1}) ≠ u · (D_2(T_0)^2 − Y D_2(T_1)^2)

for every monomial `u`. This is the smallest power of `2` at which the quadratic step
exists. The additive reading holds for these two points, with `u = 1`, by the theorem above.

`[X]` **The additive reading fails at the next order.** `N = 8`, supports `{0,1}`, `{2,6}`,
`{3,4}`, pairwise disjoint. The group-ring determinant is

    D̃ = 2X − 2X^3 + 2X^5 − 2X^7 = 2X(1 − X^2)(1 + X^4).

So `D̃` is balanced, `D = 0` in `Z[ζ_8]`, and `D̃` is not the zero polynomial. The even halves
are `{0}`, `{1,3}`, `{2}` and the odd halves are `{0}`, `∅`, `{1}`. Their determinants in
`Z[ζ_4]` are `D_0 = 2` and `D_1 = 0`. In particular `ι(D_0) + X ι(D_1) = 2`, and the norm
form is `4`. A characteristic-0 vanishing of the minor is not the vanishing of the two
half-minors.

`[X]` **On a minor that does not vanish, the norm is not a monomial times the lower norm
form.** `N = 8`, supports `{0,1}`, `{2,3}`, `{4,6}`. The cyclotomic determinant is
`−4X − 2X^2 − 4X^3`, its field norm is `28`, and `D_0^2 − Y D_1^2 = 2Y`. The ratio is
`−14 Y`.

`[P]` **Supports in one coset still descend.** If every point of every support is even and
`T'_i = T_i/2`, every subset sum stays even, so `e_j(T_i) = ι(e_j(T'_i))` and
`D_N(T) = ι(D_{N/2}(T'))`. If every point is odd and `T'_i = (T_i − 1)/2`, each of the `j`
factors in `e_j` contributes one `X`, so column `j` is `X^j` times the embedded lower column
and

    D_N(T) = X^{m(m−1)/2} ι(D_{N/2}(T')).

The field norm is then a monomial times the square of the lower determinant. `[T]` every
unordered triple of disjoint pairs in the even coset of `Z/16Z`, and every such triple in
the odd coset, 420 each: the identities hold, and the odd exponent is `3`. This is the
descent for a support that meets only one coset of the index-2 subgroup of squares. It is
the situation of section 42 when the quotient is taken by that subgroup. A product of an
even entry with an odd entry is outside it.

`[T]` **The same obstruction in the matrix of sections 45–51.** `N = 16`, four disjoint
triples `{0,1,2}`, `{3,4,5}`, `{6,7,8}`, `{9,10,11}`. The cyclotomic image has even part
`(−14, −14, −12, 12)` and odd part `(−14, −18, 0, 18)`. Both are nonzero, so the determinant
is not a monomial times an element of `Z[ζ_8]`.

`[D]` **Where the product breaks.** The two-point identity uses linearity in a single
column. For `m ≥ 3` the determinant is a sum of products of several entries. The even part
of `(A + X B)(A' + X B')` contains `Y BB'`, the product of the odd parts, which lies in
neither half-determinant. Already inside one support of size 2, the product of two odd
points is an even elementary symmetric sum, so the even part of the row is not the row of
the even half. Both failures are present in the examples at `N = 8`. Multilinearity still
writes the minor as a sum of `2^m` determinants with columns chosen from the two parts. That
sum rewrites the same minor. It is not a descent to one minor one level down.

The prize is not proved.

## 53. The structured claim does not follow, and the 2-adic picture is the same split

`[X]` **The structured claim, by this route.** In characteristic 0, the bad challenges of a
pencil with no vertex were to be the preimages, along `x ↦ x^{2^j}`, of the values of one
rational function on the invariant supports of a sector quotient: at most the maximum, over
levels of the tower, of the number of invariant supports of quotient excess 1, and at most
the Schubert count when every quotient has excess greater than 1. The induction carrying
that claim was the norm identity of section 52, applied to the ideal of minors. The identity
is false at `N = 4` for two points, and the additive form that survives two points is false
at `N = 8` for three pairs. Sector pencils of quotient excess 1 remain the pencils of
section 42 and section 50: one rational value per invariant support, and for one coset
exactly `N/m` values. Lines remain the lines of section 18: at most `t + 1` challenges,
counted twice. A minor that uses both parities is not bounded by either statement.

`[D]` **The zero element.** The zero polynomial of section 49 is the case in which every
coefficient vanishes, so both the even part and the odd part of the element vanish. Section
48 says that this is both parts zero at every level. Those parts are the even and odd
coefficients of the element. They are not the half-determinants `D_{N/2}(T_0)` and
`D_{N/2}(T_1)`. The balanced element `2X(1 − X^2)(1 + X^4)` at `N = 8` is already zero in
`Z[ζ_8]` while its even-half determinant is `2`. Full vanishing of every coefficient is a
cancellation among the cross terms of section 52. It does not come out of the failed
identity as a line of degree at most `t + 1`. Section 18 bounds lines that have been shown
to be lines. This cancellation has not been shown to be one of them, and the identity does
not supply a different bound with no split into subcases.

`[D]` **The 2-adic picture is this descent, one prime down.** The group ring modulo 2 is
`F_2[Y]/Y^N` with `Y = X + 1`, and `1 + X^{N/2} = Y^{N/2}`. An even fold is the valuation
statement of section 48. A count of antichains, or a Hilbert-function bound, in that local
ring estimates `P(ν ≥ N/2)`. Section 48 already factors that event out of characteristic-0
vanishing, and the table there shows it is not a geometric sequence in `N`. The estimate
does not bound the characteristic-0 bad set of a pencil. Over `C`, the degree of a minor
counts zeros only after the minor is known to be a nonzero polynomial, and the identity that
would have supplied that polynomial one level down is the identity section 52 retracts.

`[D]` **What remains open.** Equidistribution of accidents modulo `p` was not used. The
counterexamples are equalities in `Z[ζ_N]`. The characteristic-0 upper bound for a pencil
with no vertex is still the open half of section 42. The next step is the cross term at the
example already in hand: the minor `2X(1 − X^2)(1 + X^4)` on the supports `{0,1}`, `{2,6}`,
`{3,4}` vanishes in characteristic 0, while both pure half-minors do not, so the
cancellation sits in the mixed columns. A proof of the structured claim has to name that
cancellation and bound it for the pencil minor. The prize is not proved.

## 54. The cross term is `Y` times a sum of mixed columns

Harness `experiments/o026zzn_cross_term.py` (PASS, about fifteen seconds). The four-triple
matrix is `det_coeffs` from `experiments/o026zzl_two_factor_sector.py`.

`[P]` **The multiplication rule.** In `Z[C_N] = Z[X]/(X^N − 1)`, put `Y = X^2`. Even and odd
powers are a basis, so every element is uniquely `A(Y) + X B(Y)`. Then

    (A + X B)(A' + X B') = (AA' + Y BB') + X (AB' + A'B).

The summand `Y BB'` is the cross term: the product of the two odd parts, and an even element.
`[T]` every pair of basis elements at `N = 8`.

`[P]` **Size 2.** For a `2 × 2` matrix with entries `A_{ij} + X B_{ij}`,

    det(A + X B) = det(A) + Y det(B) + X π(A, B),

where `π(A, B)` is the sum of the two determinants that take one column from `A` and the other
from `B`. The cross term is `Y det(B)`, the determinant of the odd-part matrix, one minor.
`[T]` every pair of supports of size at most 2 in `Z/8Z`, 1369 pairs.

`[P]` **The same rule, with the challenge in place of the fold.** Let `Λ = Λ_e + z Λ_o` and let
the word be `u + z v`, with `z` an indeterminate commuting with the group ring. Then

    (Λ_e + z Λ_o)(u + z v)
        = (Λ_e u + Y Λ_o v) + z (Λ_e v + Λ_o u) + (z^2 − Y) Λ_o v.

The first two groups are the block key equation: the matrix `|Λ_e , Y Λ_o ; Λ_o , Λ_e|` applied
to `(u, v)`, then read as an even part plus `z` times an odd part. The last summand is the cross
term. It has degree 2 in `z`, and

    z^2 − Y = (z − X)(z + X),

the locator of the single fibre `{X, −X}`. `[T]` every choice of basis elements for the four
factors at `N = 8`.

`[P]` **From size 3 on, the cross term is a sum of minors, not one minor.** Multilinearity gives

    det(A + X B) = Σ_k X^k σ_k ,

where `σ_k` is the sum of the determinants with `k` columns taken from `B` and the rest from `A`.
The cross term is `X^2 σ_2 = Y σ_2`. For three rows there are three masks. The identity rewrites
the one determinant. It does not replace `σ_2` by a single minor one level down. `[T]` the eight
masks rebuild the group-ring determinant on all 420 unordered triples of disjoint pairs in
`Z/8Z`, and on the four triples of sections 45–51.

`[T]` **The cancellation named in section 53.** Supports `{0,1}`, `{2,6}`, `{3,4}` at `N = 8`.
The even-column determinant is `1 − X^4` and the weight-2 mask sum is `X^4 − 1`. They cancel.
The determinant that remains is the odd element `2X(1 − X^2)(1 + X^4)`, divisible by `1 + X^4`.
The cross term `X^4 − 1` is not divisible by `1 + X^4`. In this one matrix the cross term happens
to be minus the even-column determinant. That is not the general identity.

`[X]` **The cross term is not a minor one level down.** The smallest counterexample is `N = 4`,
supports `{0,1}`, `{0,3}`, `{1,2}`. The weight-2 mask sum is

    2(X^2 − 1).

The minor of the singletons `{0}` and `{1}` at level 2 is `X^2 − 1`. The coefficient `2` is not
a monomial of `Z[C_4]`. Each of the three supports meets both cosets, so each half is three
singletons, column `e_2` is identically zero, and both half-determinants are `0`. The cross term
is not divisible by `1 + X^2`: the coefficients of `1` and of `X^2` are opposite, while
`(1 + X^2) Q` makes them equal. Of the 20 triples of pairs in `Z/4Z`, the four whose cross term
is not a unit times a lower minor are exactly the elements `±2(X^2 − 1)`, and each of those four
is twice a two-point minor. An integer coefficient still matches at `N = 4`.

The integer fails at the next power of 2. At `N = 8` the first triple of disjoint pairs, in
lexicographic order, whose weight-2 sum is not an integer times a monomial times any
elementary-symmetric minor of at most four supports in `Z[C_4]` is `{0,1}`, `{2,3}`, `{4,7}`:

    1 − 3X^4 + 2X^6.

There are 69904 such minors. The content is 1, so the failure is not a missing constant. The
same element is not divisible by `1 + X^4`.

`[X]` **Divisibility by `1 + X^{N/2}` is not the vanishing of a half-minor.** The `N = 4`
example has both half-determinants zero and a cross term not divisible by `1 + X^2`. In the
other direction, the supports `{0,2}`, `{0,4}`, `{2,4}` at `N = 8` lie in the even coset, so
every odd part is zero and the weight-2 sum is `0`, which is divisible by `1 + X^4`. The
half-determinant is `−2 + 2Y^2`, which is not zero, and the full determinant is the image of
that half-determinant under `Y ↦ X^2`, as section 52 requires for one coset. Both directions of
the biconditional fail. These are two equalities. They are not a division of the argument into
pure columns and mixed columns.

`[T]` **The same sum in the matrix of sections 45–51.** The weight-2 mask sum of the four
triples `{0,1,2}`, `{3,4,5}`, `{6,7,8}`, `{9,10,11}` is

    −2 − X^2 − 8X^4 − X^6 + 8X^8 + 11X^{10} + 2X^{12} − 9X^{14}.

The content is 1, eight coefficients are nonzero, the element is not a monomial times the
even-column determinant, and it is not divisible by `1 + X^8`.

## 55. Degree 2 is a fibre, and the structured claim does not follow

`[X]` **The cross term is not a line of section 18.** The polynomial `(z^2 − Y) Λ_o v` has
degree 2 in the challenge. A line of section 18 is a block of collinear codewords
`P_0 + z V`, at most `t + 1` fibres of one function `z(x) = −u'(x)/v'(x)`. The factor
`z^2 − Y` does not depend on the word. Its roots are the fibre `{X, −X}` of section 54. The
sector pencils of section 42, with `w = 8`, `t = 4`, `c = 4`, are bad at exactly 4, 8 and 16
challenges and have no correlated agreement. Sixteen exceeds 2, and it exceeds `t + 1 = 5`. A
nonzero polynomial of degree at most `t + 1` cannot cut those challenges out, so the minor that
vanishes on them is the zero polynomial. Section 53 already separated that polynomial from the
two half-determinants. The degree does not put the cross term under section 18, and it does not
put the bad set under the Schubert count.

`[D]` **One object, already named.** The summand `Y Λ_o v` is the product of the odd part of
the locator with the odd part of the word. Section 40 writes the obstruction to the count as
the tensor code `RS^⊥ ⊗ GRS_{M−2}` shortened to the agreement pattern; this product is a column
of that code, and it is not given a second name. The spin recursion of section 37 labels the
two cosets and produces the parts `A` and `B`. It does not cancel `σ_2`. A word at level `N` is
a pencil at level `N/2`, and the column of the key equation is the column already written in
section 54. The error in reading that column as the block key equation is `(z^2 − Y) Λ_o v`.

`[D]` **Over `C`, and at the prime 2, the degree is the same term.** The archimedean degree of
the cross term is 2, so on the scroll over `C` it cuts out one fibre. The pencils of section 42
are larger than one fibre. The 2-adic extension is the valuation `ν_{X+1}` on `F_2[Y]/Y^N` with
`Y = X + 1`, and `1 + X^{N/2} = Y^{N/2}`. That is the even-fold statement of section 48. A count
of antichains, or a Hilbert bound, in this local ring estimates the same valuation. It does not
bound the characteristic-0 bad set of every pencil. Nothing further is built on it.

`[X]` **The structured claim, by the cross term.** In characteristic 0 the bad challenges of a
pencil with no vertex were to be the preimages, along `x ↦ x^{2^j}`, of one rational function
on the invariant supports of a sector quotient: at most the maximum, over levels, of the number
of invariant supports of quotient excess 1, and at most the Schubert count when every quotient
has excess greater than 1. Carrying that bound down the tower required the cross term `Y σ_2`
to be a minor one level down, or to be divisible by `1 + X^{N/2}` exactly when a sector minor
vanishes, or to have its roots in `z` among the sector values, or, if its degree in `z` were at
most `t + 1`, to be a line of section 18. Section 54 gives the degree, which is 2, and gives a
counterexample to each of the other three readings. The smallest is `2(X^2 − 1)` at `N = 4` on
`{0,1}`, `{0,3}`, `{1,2}`; the term that is not an integer times any lower minor is
`1 − 3X^4 + 2X^6` at `N = 8` on `{0,1}`, `{2,3}`, `{4,7}`. Sector pencils of quotient excess 1
remain section 42 and section 50, and lines remain section 18. A minor that uses both parities
is not bounded by either statement.

`[D]` **What remains open.** Equidistribution of accidents modulo `p` was not used. The
counterexamples are equalities in the group ring. The characteristic-0 upper bound for a pencil
with no vertex is still the open half of section 42. The prize is not proved.

## 56. The ideal of minors does not descend

Harness `experiments/o026zzr_minor_ideal.py` (PASS, under a second). `det_coeffs` supplies the
four-support check.

Let `I_N` be the ideal in `Z[C_N][z]` generated by the maximal minors of every stack
`[K_{T_i} | z_i K_{T_i}]`, the `T_i` running through the `t`-subsets of `μ_N` and `K_T` the
key-equation matrix of the monic locator. `ι` embeds `Z[C_{N/2}][z]` by `Y ↦ X^2`.

`[X]` **`I_N · (1 + X^{N/2}) ⊂ ι(I_{N/2})` is false.** The smallest parameters are `N = 4`,
`t = 1`, `w = 2`, `c = 1`, supports `{0}` and `{1}`. Each key-equation row is `1 × 2`, and the
stack is `2 × 4`. The maximal minor on the two locator columns is `X − 1`. The same two supports
one level down give `Y − 1`, and `ι(Y − 1) = X^2 − 1`. The upstairs minor multiplied by the
kernel element is

    (X − 1)(1 + X^2) = −1 + X − X^2 + X^3.

The coefficients of `X` and of `X^3` are nonzero, so the product is not in the image of `ι`. It
lies in `I_4 · (1 + X^2)` and outside `ι(I_2)`.

`[T]` At `N = 16`, `t = 3`, `w = 4`, `c = 1`, the maximal minor on the locator columns of
`{0,1,2}`, `{3,4,5}`, `{6,7,8}`, `{9,10,11}` equals the `det_coeffs` determinant up to sign, and
its product with `1 + X^8` likewise has a nonzero odd part.

`[X]` **The structured claim does not follow.** The induction on the fold needed the inclusion.
Equidistribution modulo `p` was not used. The prize is not proved.

## 57. The bad divisor is not a pullback

Harness `experiments/o026zzs_bad_divisor.py` (PASS, under a second).

`[X]` **Smallest pencil.** `N = 4`, `t = 1`, domain `μ_4 = {1, −1, i, −i}` in that order, code the
polynomials of degree less than 2. The words are `u = (0, 0, 0, 1)` and `v = (0, 0, 1, 1)`. No
error point works for every challenge. The bad challenges are

    0, −1, (−1 + i)/2, (−1 − i)/2,

the simple roots of

    Z(Z + 1)(2Z^2 + 2Z + 1) = 2Z^4 + 4Z^3 + 3Z^2 + Z.

The degree is 4, and `t + 1 = 2`. The support is not stable under `z ↦ −z`: the negative of `−1`
is `1`, which is not a root. A pullback under an iterate of `z ↦ z^2` is stable under that
involution. This divisor is not such a pullback, and it is not a divisor of degree at most
`t + 1`.

`[X]` **The structured claim does not follow.** The induction on the tower needed the pullback.
Equidistribution modulo `p` was not used. The prize is not proved.

## 58. The four roots are the excess-1 values

Harness `experiments/o026zzu_four_root.py` (PASS, under a second).

`[D]` **Not a counterexample.** Over `Q(i)`, each of `0`, `−1`, `(−1 + i)/2`, `(−1 − i)/2` is at
distance 1 from a polynomial of degree less than 2, and no error point works for every challenge.
These four numbers are the values of the one function `z(α) = (iα − 1)/2` on `μ_4`. For the
quotient by the trivial subgroup that is the section 42 ratio on the singletons: the excess is
`c_r = 1`, each support contributes one challenge, and the count is `N/m = 4`. Both pairs are
among those values. The quadratic pair is a conjugate pair, and it is not the orbit of one
challenge of the degree-2 quotient: no singleton is invariant under `{±1}`, and the only
monochrome syndrome equation is `z = −1/2`, which is not a bad root. The pullback formulation of
section 57 asked for stability under `z ↦ −z`, which this image does not have. The structured
claim is not refuted. The prize is not proved.

## 59. At error weight one the Möbius list is not every pencil

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second).

`[X]` **The statement, at `N = 2`.** Codewords of degree less than `k`, with `k` unrestricted.
Take `N = 2`, points `{1, −1}`, `k = 1`, so the codewords are the constants, and take `u(1) = 0`,
`u(−1) = 1`, `v = 0`. Then `u + zv` equals `u` at every challenge. The constant `0` agrees at `1`
and not at `−1`; the constant `1` agrees at `−1` and not at `1`. Every challenge is bad, and both
points are error points for every challenge. The bad set is the whole challenge line. It is not a
set of `N = 2` values of one Möbius function, constant or not. Two polynomials of degree less
than `1` that agree at one point are equal, and a constant matching the remaining point always
exists, so the same pencil arises for any values with `v = 0` and `u` not constant. The prize is
not proved.

## 60. A nonzero v is not enough

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[X]` **The statement, at `N = 2`, with `v` not zero.** The only polynomial of degree less than `0`
is `0`. On `{1, −1}` take `u = (1, 1)` and `v = (1, 0)`. Then `u + zv` has values `(1 + z, 1)`.
This is `0` at `1` exactly when `z = −1`, and the value at `−1` is then `1`, so `z = −1` agrees
with the zero polynomial off `−1`. The value at `−1` is `1` for every challenge, so no challenge
agrees with `0` off `1`. Neither point is a vertex: the value off that point is not the zero
function of `z`. The bad set is `{−1}`. It is not a set of two values of one Möbius function, and
the constant function with that value is not a vertex. The prize is not proved.

## 61. The support of v is not the domain

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[X]` **The statement, at `N = 4`, `k = 2`.** This is `RS[2]`, and `v` is not zero. On
`μ_4 = {1, −1, i, −i}` take `u = (0, 0, 0, 1)` and `v = (0, 0, 1, 1)`. The challenges
`z(α) = (iα − 1)/2` are `0`, `−1`, `(−1 + i)/2`, `(−1 − i)/2`. Each agrees with a polynomial of
degree less than 2 off the corresponding point, and `z = 1` agrees off no point, so there is no
vertex. These four challenges are distinct. `v` is nonzero only at `{i, −i}`, and the two values
of the same function there are `−1` and `0`. The bad set is not the set of values of one function
on `{α : v(α) ≠ 0}`. At `N = 2`, for the constants, the remaining point agrees with the constant
equal to its value for every challenge, so every pencil has a vertex. The prize is not proved.

## 62. Three bad challenges are not a Möbius image

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[X]` **The statement, at `N = 4`, `k = 2`.** This is `RS[2]`, and `v` is not zero. On
`μ_4 = {1, −1, i, −i}` take `u = (0, 1, 0, 0)` and `v = (1, 0, 0, 0)`. For each omitted point the
three values lie on a polynomial of degree less than 2 for at most one challenge. No omitted point
satisfies the condition for every challenge, so there is no vertex. The bad challenges are exactly
`0` (error at `−1`), `−i` (error at `i`), and `i` (error at `−i`). Omitting `1` contributes none.
A Möbius transformation is injective, so on four points its image has four values, or one value if
it is constant. The bad set has three values. At `N = 2`, for the constants, every pencil has a
vertex, so this is the smallest. The prize is not proved.

## 63. The bad challenges lie under one Möbius transformation

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **Containment.** Let `1 ≤ k < N`, let `v` be not identically zero, and let no point of `μ_N` be a vertex. Write `S_m(f) = Σ_{x ∈ μ_N} f(x) x^m`,
`ν(α) = α S_1(u) − S_2(u)` and `δ(α) = S_2(v) − α S_1(v)`. For `k = N − 1` every function on `N − 1` points is a polynomial of degree less than `N − 1`, so every point is a vertex and the hypothesis is empty. For `k ≤ N − 2`, agreement with a polynomial of degree less than `k` off `α` implies agreement with a polynomial of degree at most `N − 3` off `α`. The values of `y = u + zv` on `μ_N \ {α}` lie on a unique polynomial of degree at most `N − 2`, whose leading coefficient is `(1/N) Σ_{β ≠ α} y(β) β(β − α) = (1/N)(S_2(y) − α S_1(y))`. The identity `S_2(y) = α S_1(y)` is therefore necessary, and it is the linear equation `z δ(α) = ν(α)`.

If `ν` and `δ` are not proportional, `z(α) = ν(α)/δ(α)` is a Möbius transformation. A bad challenge meets the equation, so it equals `z(α)` at every witness with `δ(α) ≠ 0`. A root of `δ` on `μ_N` would force the same root of `ν`, and two linear forms with a common root are proportional. The bad set is contained in the image, and there are at most `N` bad challenges.

If `ν = λ δ` with `δ` not identically zero, the ratio equals the constant `λ` wherever `δ ≠ 0`. For `k = N − 2` the moment identity is also sufficient, so a root of `δ` on `μ_N` would be a vertex. The hypothesis leaves `δ` without a root on `μ_N`, and the bad set is contained in `{λ}`. For `k ≤ N − 3`, a root `α_0 ∈ μ_N` makes the moment identity true for every challenge. Each remaining condition `S_{N−j}(y) = α_0^{N−1−j} S_1(y)`, `k ≤ j ≤ N − 3`, is linear in the challenge. If every one of them is the zero form, `α_0` is a vertex. Otherwise let `L` be one non-zero form. If `L` has no root, no challenge survives at `α_0` and the bad set is contained in `{λ}`. If `L(z_*) = 0`, every other witness still contributes only `λ`, so the bad set is contained in `{λ, z_*}`. The constant `λ`, or, when `z_* ≠ λ`, the affine map
`z(α) = z_* (α − β)/(α_0 − β) + λ (α − α_0)/(β − α_0)`
for any `β ∈ μ_N \ {α_0}`, is a Möbius transformation whose image contains that set.

If `ν` and `δ` are both zero, then `S_1` and `S_2` vanish on the whole pencil, so a challenge at distance 1 would have a non-zero coefficient of `x^{N−1}`. Every bad challenge is therefore a codeword. Two distinct codeword challenges would make every challenge a codeword and every point a vertex. The hypothesis leaves at most one, the common root of the non-trivial forms `S_m(u) + z S_m(v) = 0` for `1 ≤ m ≤ N − k`, and the constant function with that value contains the bad set. If those forms have no common root the bad set is empty.

`[T]` **The two model pencils, and the constant ratio.** For the section 58 pencil the ratio is `(iα − 1)/2` at every point of `μ_4`. For the section 62 pencil it is `(α + 1)/(α − 1)`, with a pole at `1` and finite values `{0, i, −i}`. For `u = (0, (1 − i)/2, 0, 1)` and `v = (0, (1 + i)/2, 1, 0)`, the code of constants, and no vertex, the ratio is indeterminate at `1` and equals `−i` elsewhere, while the only bad challenge is `1`. The affine map through `1` at `α = 1` and `−i` at `α = −1` contains that challenge. The prize is not proved.

## 64. A pullback depends only on the quotient

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **Quotient.** Let `m > 1` divide `N`, and let `u(x) = ũ(x^m)`, `v(x) = ṽ(x^m)`. The inner sum over a coset is `Σ_{ζ^m = 1} ζ^j`, which equals `m` when `m` divides `j` and equals `0` otherwise. Hence `S_j(u) = S_j(v) = 0` unless `m` divides `j`, and in that case `S_j(u) = m S_{j/m}(ũ)`. Since `m > 1`, the sums `S_1` vanish, and the section 63 ratio collapses to the constant

    z = −S_2(u)/S_2(v) = −S_{2/m}(ũ)/S_{2/m}(ṽ)

when `m` divides `2`. When `m` does not divide `2`, `S_2` vanishes as well and both forms are zero, which section 63 bounds by one bad challenge. Either way `z(α) = z(βα)` for every `β` with `β^m = 1`, and the image has size at most `1`, hence at most `N/m`. This is the weight-1 case of the sector saving, and weight `t > 1` is still open.

`[T]` **At `N = 4`, `m = 2`.** On `{1, −1, i, −i}` the words `u = (0, 0, 1, 1)` and `v = (1, 1, 0, 0)` are constant on the cosets of `{±1}`. Both first power sums vanish, and the ratio equals `1` at every point. The quotient words are `ũ = (0, 1)` and `ṽ = (1, 0)` on `{1, −1}`, and `−S_1(ũ)/S_1(ṽ) = 1`. Equidistribution was not used. The prize is not proved.

## 65. A pulled-back locator is the quotient ratio

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **The quotient equation.** Write `⟨Λ, S(f)⟩ = Σ_i λ_i S_i(f)` for `Λ = Σ_i λ_i X^i`. Let `Λ(X) = Λ'(X^m) = Σ_r λ'_r X^{mr}` and let `u(x) = ũ(x^m)`, `v(x) = ṽ(x^m)`. Section 64 gives `S_{mr}(u) = m S_r(ũ)` and the same for `v`, so

    ⟨Λ, S(u)⟩ + z ⟨Λ, S(v)⟩ = m (⟨Λ', S(ũ)⟩ + z ⟨Λ', S(ṽ)⟩).

The two linear equations have the same root. When the quotient denominator is not zero,

    z = − ⟨Λ', S(ũ)⟩ / ⟨Λ', S(ṽ)⟩,

which is the section 42 ratio of the image locator. Each image locator contributes at most one challenge, so these challenges number at most the number of image locators. The same factor `m` carries every convolution shift: `(Λ ⋆ S(u + zv))_j` vanishes unless `m` divides `j`, and then equals `m` times the quotient convolution at `j/m`. Pencils that are not pullbacks remain open. Equidistribution was not used. The prize is not proved.

`[T]` **At `N = 4`, `m = 2`, `t = 2`.** `Λ(X) = X^2 − 3`, the pullback of `Y − 3`. The words `u = (0, 0, 1, 1)` and `v = (1, 1, 2, 2)` are constant on the cosets of `{±1}`. Both pairings upstairs are twice the quotient pairings, and both ratios equal `−2/5`.

## 66. The moment splits into two sectors

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **Moment splitting.** On `μ_N` with `N` even, section 20 writes `u(x) = u_e(x^2) + x u_o(x^2)`, and likewise `Λ(X) = Λ_e(X^2) + X Λ_o(X^2)`, with `Λ_e = Σ_r a_r Y^r` and `Λ_o = Σ_r b_r Y^r`. The two square roots of a point of `μ_{N/2}` contribute the same even power and opposite odd powers, so the crossed sums vanish and

    S_{2r}(u) = 2 S_r(u_e),    S_{2r+1}(u) = 2 S_{r+1}(u_o).

Define the sector pairings by those evaluations: `⟨Λ_e, S(u_e)⟩ = Σ_r a_r · 2 S_r(u_e)` and `⟨Λ_o, S(u_o)⟩ = Σ_r b_r · 2 S_{r+1}(u_o)`. Then

    ⟨Λ, S(u)⟩ = ⟨Λ_e, S(u_e)⟩ + ⟨Λ_o, S(u_o)⟩.

There is no cross term. If `Λ_o = 0` and `u_o = 0`, the odd pairing is absent and the even pairing is the factor `m = 2` of section 65. The key equation of a general pencil is the sum of the two sector pairings. A bad challenge is a root of that sum, which may cancel, and that cancellation is the remaining structured gap.

`[T]` **At `N = 4`.** For `u(x) = x^2 + x` and `Λ = 2 + 3X + 5X^2 + 7X^3`, the even pairing is `20`, the odd pairing is `28`, and the upstairs pairing is `48`. Equidistribution was not used. The prize is not proved.

## 67. The split key equation stays linear

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **One root, unless both coefficients vanish.** The sector pairings of section 66 do not depend on the challenge. For a locator and a pencil they are four scalars `A_e`, `A_o`, `B_e`, `B_o`, and the key equation is

    (A_e + A_o) + z (B_e + B_o) = 0.

The left side is affine in `z`. If `B_e + B_o` is not zero there is one root, `z = −(A_e + A_o)/(B_e + B_o)`. Cancellation between `A_e` and `A_o`, or between `B_e` and `B_o`, changes that ratio; it does not raise the degree. Two roots force the coefficient of `z` and the constant term to vanish, hence `A_e + A_o = B_e + B_o = 0`, in which case every challenge is a root. That common vanishing is a vertex or a dependency between the sectors, not an extra challenge.

`[T]` **The section 66 integers.** For `u(x) = x^2 + x` the two sector pairings are the integers `20` and `28`, and their sum is `48`. Against `v(x) = x` and the same locator the coefficient of `z` is `28`. The equation `48 + 28z = 0` has the one root `−12/7`, and the second difference of the left side is zero. Equidistribution was not used. The prize is not proved.

## 68. Common vanishing is one locator

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[P]` **The combined locator.** The four scalars of section 67 belong to one locator, `Λ = Λ_e(X^2) + X Λ_o(X^2)`. Section 66 identifies the sums of its sector pairings with its own pairings,

    A_e + A_o = ⟨Λ, S(u)⟩,    B_e + B_o = ⟨Λ, S(v)⟩.

Both sums zero means `⟨Λ, S(u)⟩ = ⟨Λ, S(v)⟩ = 0`, that is `Λ ⋆ a = 0` and `Λ ⋆ b = 0`. Every challenge is a root for this locator, so the common vanishing is a vertex. A cancellation `A_e = −A_o`, with both pairings nonzero, is still the pairing of this same locator.

`[P]` **One challenge, or none.** On a pencil with no vertex the two sums are not both zero. A locator with `B_e + B_o ≠ 0` contributes the one challenge `−(A_e + A_o)/(B_e + B_o)`, and a locator with `B_e + B_o = 0` contributes none. The sector saving is the repetition of that one challenge across many locators, which section 65 gives for pullbacks. Equidistribution was not used. The prize is not proved.

## 69. The key equation is the whole window

Harness `experiments/o026zzy_mobius_t1.py` (PASS, under a second), extended.

`[X]` Section 68 reads `⟨Λ, S(u)⟩ = 0` as `Λ ⋆ a = 0`. The pairing `⟨Λ, S(u)⟩ = Σ_i λ_i S_i(u)` is the single row `(Λ ⋆ a)_0`. The same reading is the sentence in section 66 that calls the sum of the two sector pairings the key equation, and the sentence in section 67 that a double root of that one affine equation makes every challenge bad. Section 1 does not.

`[P]` **The window.** A word agrees with a codeword off the error set `T` if and only if `Λ ⋆ s = 0` on every row of the key-equation window, `(Λ ⋆ s)_j = Σ_i λ_i s_{j+i}` for all `j < c`. A challenge `z` is bad for this locator when `(Λ ⋆ (a + zb))_j = 0` for every such row. The one challenge of a locator is a common root of that full window. The sector sums `A_e + A_o` and `B_e + B_o` at one shift are one row. Both sums zero at every shift is `Λ ⋆ a = Λ ⋆ b = 0`, and that is the vertex.

`[T]` At `N = 4`, `Λ = x − 1`, `a = (1, 1, 0, 0)` and `b = (1, 1, 1, 0)`. On each syndrome the zero-shift pairings are `−1` and `1`, so both zero-shifts cancel, while `Λ ⋆ a = (0, −1, 0, 1)` and `Λ ⋆ b = (0, 0, −1, 1)`. The cancellation is only the zero shift. It is not a counterexample to the vertex condition on the full window. Equidistribution was not used. The prize is not proved.

## 70. The trace theorem, and where it stops

The pieces are sections 42, 65, 67, and 68. None of them is reopened here.

`[P]` **One challenge per split locator.** A vertex-free pencil on `μ_N` has at most one bad challenge per split locator. The key equation of section 67 is `(A_e + A_o) + z(B_e + B_o) = 0`, and section 68 says the two sums vanish together only at a vertex. The coefficients do not depend on `z`, so the equation is linear in `z` in characteristic 0 and in every field. A locator with `B_e + B_o ≠ 0` contributes the one root `−(A_e + A_o)/(B_e + B_o)`, and a locator with `B_e + B_o = 0` contributes none.

`[P]` **Pullbacks, one per image locator.** On a sector quotient, a locator that is a pullback along `x ↦ x^m` has the key equation of its image locator, by section 65. Those locators contribute at most one challenge per image locator, and the distinct challenges among them number at most the number of image locators. For quotient excess 1 the section 42 ratio takes that many values, so the count matches the section 42 lower bound.

`[D]` **What would finish the structured half.** The structured half of the prize would follow if every locator that gives a nonzero challenge were a pullback of a quotient of positive excess, or if the repetition of the one challenge across locators obeyed the same count in general. Whether that repetition holds for locators that are not pullbacks is open. The `N = 2` cancellation, `Λ = 1 + X` against `a = (1, 0)` and `b = (0, −1)`, has the one root `z = 1`, at which the two classes contribute `1` and `−1`. A root can come from a sum of two classes that each give none, so the repetition is not automatic.

`[D]` **Equidistribution is not a step of this argument.** The equation is linear in `z` in every field, so equidistribution is not a separate step. The prime part is the same linearity after reduction. This does not settle the prize: the repetition for non-pullback locators, and the bound on the number of such locators, are still open. The prize is not proved.

## 71. From single-locator linearity to the split-bialgebra co-syndrome calculus

Harness `experiments/o026zzab_split_bialgebra_cosyndrome.py` (PASS, about 2 minutes); full
derivations in `notes/SPLIT_BIALGEBRA_COSYNDROME_CALCULUS_20261118.md`.

`[P]` **Scope of §70.** Linearity of `(Λ ⋆ (a + z b))_r = 0` bounds roots *per fixed split
locator `Λ`* by `1`, giving only the union bound `C(N, t)` when summed over locators. For
excess `c = w − t ≥ 2`, a locator carries a bad challenge at all only when the two vectors
`Λ ⋆ a, Λ ⋆ b ∈ F_p^c` are collinear (`c − 1` conditions across the window).

`[P]` **Split-bialgebra tomography and co-syndrome descent.** Along `1 → μ_M → μ_N → μ_s → 1`
(`M = 2^r, s = N / M`), `F_p^{μ_N} ≅ ∏_{y ∈ μ_s} F_p[T]/(T^M − y)` expresses Hamming weight as
`wt(w) = Σ_{y ∈ μ_s} rank_{F_p} C_{M, y}(w(y))` if and only if `N | p − 1`, and at `M = k = N/2`
rewrites distance to `RS[μ_N, N/2]` as `min_{a − b = 2 s(w)} (rank C_+(a) + rank C_−(b))`. On
the Fourier dual `Z[μ_N][X]/(X^N − 1)`, orthogonal idempotency of `{e_α}` gives:
- `Λ̃(X) S_W(X)^r ≡ (−1)^r Λ̃(X) S_G(X)^r (mod X^N − 1)` for every frequency split `W ⊔ G` and
  `r ≥ 1`, producing clean-zone equations `[X^J](Λ̃ S_W^r mod (X^N − 1)) = 0` on
  `[r(k − 1) + 1, N − 1 − e]` and integral sparse-syndrome invariants past unique decoding;
- `S(X) S(−X) mod (X^N − 1)`, which kills every singleton error identically and extracts only
  antipodal double-error pairs on `μ_{N/2}` without doubling relative distance;
- in `Z[μ_N][X]`, `Λ_rev(X) S_W(X) = X^k P_L(X) − X^N P_R(X)`, whose forward congruence
  `A_L(Z) ≡ Z^k A_R(Z) (mod Λ_0(Z))` halves even `k ↦ k / 2` under multiplication by `Λ_0(−Z)`
  with no case split between singletons and antipodal pairs, terminating at `(U − 1)^e`.

`[D]` Any integral invariant `Φ ∈ I_e(Z)` from this algebra bounds structured and accidental
bad challenges together by `deg Φ` on every line outside `{Φ = 0}`, without a separate
equidistribution step. Reaching the capacity scale `~ C(N, e)^{1/c}` requires lifting the
1-slot quotient `Z[X]/(X^N − 1)` to the `d`-slot symmetric tensor torus. The prize is not
proved.
