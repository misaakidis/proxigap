# The sparse-syndrome ideal: a pattern-free root bound for bad challenges

Working note, 2026-11-14 to 2026-11-16. It records a direction: bound the number of bad challenges on a line by the
degree of a polynomial that vanishes on every sparse syndrome, so that no agreement pattern, line family or
nonvanishing statement appears. It is a direction note, not a numbered result of the round note and not a change to
the scoreboard. Harness: `experiments/sparse_syndrome_ideal_audit.py` (numpy, about 40 seconds).

**Status: nothing here proves the conjecture. The prize is not proved.**

Tags as in AGENTS.md. Literature attributions are from memory and must be checked before they are cited.

## 1. Setting and the root bound

`C = RS[F_p, μ_N, k]`, `N = 2^m`, `N | p − 1`, `D = N − k` checks. The syndrome of a word `w` is
`s_j(w) = Σ_{x ∈ μ_N} w(x) x^j`, `j ∈ [k, N)`; it determines `w` modulo `C`. An error of weight at most `e` has a
syndrome in

    V_e = ∪_{|E| = e} W_E,     W_E = span{ h_x : x ∈ E },     h_x = (x^k, …, x^{N−1}),

a union of `C(N, e)` linear spaces of dimension `e` (the `e`-secant spaces of the `N` points `[1 : x : … : x^{D−1}]`,
`x ∈ μ_N`, on the rational normal curve of degree `D − 1`). Let `I_e ⊂ F_p[s_k, …, s_{N−1}]` be the ideal of
polynomials vanishing on `V_e`, and `d_0(N, k, e)` its least nonzero degree.

`[P]` **Root bound.** A line `u_γ = u_0 + γ u_1` has syndromes `s(γ) = s_0 + γ s_1`. If `Φ ∈ I_e` has degree `d` and
`Φ(s_0 + γ s_1)` is not the zero polynomial in `γ`, then at most `d` challenges `γ` make `u_γ` `e`-close to `C`.
*Proof:* every such `γ` is a root of a nonzero polynomial of degree at most `d`. ∎

`[P]` **What a line inside `V_e` means.** `V_e` is a union of linear spaces, so an affine line inside it lies inside one
`W_E`. A challenge `γ` is MCA-bad exactly when `s(γ) ∈ W_{E′}` for some `E′` with `{s_0, s_1} ⊄ W_{E′}`. So the
bad challenges of a line `L` are the points where `L` meets the members of the arrangement `{W_E}` that do not contain
`L`. Let `W` be the intersection of the members containing `L` (the whole space if there are none). A member contains
`L` iff it contains `W`, so the bad challenges are the points where `L` meets the restricted arrangement
`A^W = {W ∩ W_{E′} : W_{E′} ⊉ W}` inside `W`, and `L` lies in no member of `A^W`. For `W` the whole space this is the
root bound with any form of `I_e` nonzero on `L`.

`[P]` **Conditional theorem.** Let `c(N, k, e)` be the least `d` such that for every flat `W` of the arrangement
(the whole space included) the forms of degree at most `d` in the ideal of `∪A^W` cut it out set-theoretically in `W`. Then every line has
at most `c` bad challenges, so `ε_mca ≤ c/p`. The prize at a rung `a` (agreement `k + a`, `e = D − a`) follows from
`c(N, k, D − a) ≤ ε^* p`.

`[D]` Calibration. The ideal of a union of `n` linear subspaces has Castelnuovo–Mumford regularity at most `n`
(Derksen–Sidman, from memory), so `c ≤ C(N, e)`: the theorem above contains the trivial union bound ("one `E`, one
`γ`") as its worst case. **The prize is a regularity statement for one specific subspace arrangement**: the secant
spaces of the points `μ_N` on a rational normal curve, over a field where those points are rational.

## 2. What the forms are

`[P]` Polynomials in the word's values `w(x)` that are unchanged by adding any codeword are exactly the polynomials in
the syndromes (the syndrome map is a surjective linear map with kernel `C`). A polynomial vanishes on all words of
weight at most `e` iff every monomial in the values involves at least `e + 1` distinct positions (restrict to each
coordinate subspace; distinct monomials of degree `< p` are distinct functions). So `I_e` is the space of
`C`-translation-invariant polynomials in `w` all of whose monomials have support larger than `e`. Equivalently, the
degree-`d` part is the set of symmetric tensors in `(C^⊥)^{⊗ d}` that vanish on every `d`-tuple of positions with at
most `e` distinct entries: interleaving in a third direction, the degree.

`[P]` **`I_e` is defined over `Z`.** Over `Q`, `I_e` is the kernel of `s_j ↦ Σ_{i ≤ e} t_i ξ_i^j` into
`Q[t, ξ]/(ξ_i^N − 1)`, a reduced ring whose points are the evaluations at `μ_N`. Clearing denominators gives integral
generators. Their reductions lie in `I_e` over `F_p` for every split `p`, so
`d_0(F_p) ≤ d_0(Q)` and the characteristic-0 forms bound the bad count at every split prime at once. The prime enters
only through the budget `ε^* p`, and a special prime can only have *more* forms. (At `N = 8`, `p = 17`, a line has 7
bad challenges against 6 at large primes, §8; that is consistent, `d_0 = 7`.)

`[P]` **Rotation grading.** `x ↦ ζx` acts by `s_j ↦ ζ^j s_j` and preserves `V_e`, so `I_e` is graded by the weight
`Σ j m_j mod N` of its monomials, and each weight space is computed separately.

## 3. Existence by counting, and the threshold it gives

`[P]` A nonzero form of degree `d` exists as soon as
`C(D + d − 1, d) > C(N, e) · C(e + d − 1, d)` (number of monomials against conditions, `C(e + d − 1, d)` per member).
Since `C(D + d − 1, d)/C(e + d − 1, d) = ∏_{j < a} (e + d + j)/(e + j) ≥ (1 + d/D)^a` with `a = D − e`, it suffices that
`d ≥ D (2^{N/a} − 1)`.

`[D]` With `d ≤ ε^* p` this gives `a ≥ N / (log_2(ε^* p) − log_2 D)`; at `N = 2^{20}`, rate ½,
`log_2(ε^* p) ≈ 126.9`, that is `a ≳ 9720`. This is only the *existence* degree for a generic arrangement with the same
numbers, not a cut-out degree, so it is not a bound. It has the shape of the campaign's answer point
(`a^* − 1 = N/2^7` at `8193`), obtained without any family; the constant is worse by about 19 %, and §7 shows the
smooth domain does much better than the generic count.

## 4. The projective picture

`[P]` Projectively, `V_1` is the `N` points `ν(x) = [1 : x : … : x^{D−1}]`, `x ∈ μ_N`, of the rational normal curve
`ν(P^1) ⊂ P^{D−1}`, and `V_e` is the union of the `C(N, e)` secant `(e−1)`-planes they span. For `D = 2` (`e = 1`) it
is `N` points of `P^1`, `I_1 = (s_{N−1}^N − s_{N−2}^N)`, `d_0 = N = k + 2`. For `D = 4`, `e = 2` it is the
`C(N, 2)` chords of `N` points on a twisted cubic.

`[P]` **The chord map.** For `D = 4` the `2 × 2` minors of the Hankel matrix `[s_1 s_2 s_3; s_2 s_3 s_4]` (indices
relative to the window) give the locator `σ_s(z) = c_0 + c_1 z + c_2 z^2` of the unique chord through a point off the
curve, a rational map `P^3 ⇢ P^2 = Sym^2 P^1` whose fibres are the chords. `s` is on a chord of `μ_N` iff both roots of
`σ_s` lie in `μ_N`. The curve `{x^N = y^N}` in `Sym^2 P^1` has degree `N − 1`: one line (`y = −x`) and `(N − 2)/2`
conics (`y = ζ^{±j} x`). Its pull-back is a surface of degree `2N − 2` containing every chord. The computed
`d_0 = N − 1` (§7) is half that, so the lowest form is not a pull-back from locator space.

`[D]` **Plane-section heuristic.** A general plane meets the chords in `C(N, 2)` points, and a surface of degree `d`
containing the chords cuts the plane in a curve through all of them. Plane curves of degree `N − 2` have `C(N, 2)` coefficients, as many as there are points. If the points impose
independent conditions in that degree, no form of degree `N − 2` exists, so
`d_0 ≥ N − 1`. This matches the computed `d_0 = N − 1` for `N ∈ {8, 16}` (exact) and `{4, 5, 7, 10, 32}`
(sampled). For `3 | N` the computation gives `N − 2` (`N = 6, 9, 12`): the triangles of chords of the cosets of `μ_3`
are the evident source of dependent conditions. 2-power domains have no such drop.

## 5. The fold is a cost rule

`[P]` Write `w(x) = W_e(x^2) + x W_o(x^2)` on `μ_N`, so each `y ∈ μ_{N/2}` carries the column
`(W_e(y), W_o(y)) = ((w(x) + w(−x))/2, (w(x) − w(−x))/(2x))`. The syndromes of `w` at level `N` are the syndromes of the
2-interleaved word `(W_e, W_o)` for `RS[μ_{N/2}, k/2]` (even and odd frequencies). An error with support `T ⊂ μ_N`
becomes a column error on `T^2`:

- a **pair** `{x, −x} ⊂ T` gives an arbitrary column in `F_p^2`;
- a **single** `x ∈ T`, `−x ∉ T`, gives a column on the line `W_o = W_e/x`, one of the two lines of the conic
  `y W_o^2 = W_e^2`.

So `V_e(N, k)` is identified with the arrangement of 2-interleaved errors at level `N/2` whose cost is
`Σ_{columns} (1 if the column is on one of its two square-root lines, 2 otherwise) ≤ e`. Under this identification
`I_e(N, k)` is the ideal of that cost-`≤ e` arrangement at level `N/2`. This is an exact rewriting, not a bound; it is
the precise form of "interleaving with the point metric" and the split prime is what makes the two lines
`W_o = ±W_e/√y` rational over `F_p` for every `y ∈ μ_{N/2}`.

`[D]` It is also why the induction cannot run on a bad-challenge count alone (§8): at level `N/2` the problem is an
interleaved problem with a non-Hamming cost, and its extremal configurations need not be pull-backs.

## 6. Two no-go observations that fix the form of a proof

`[D]` **Pattern-free.** An argument that spends one condition per agreement pattern spends about
`C(N, e) ≈ 2^{N H(e/N)}` of them, which at the prize is the union bound itself (§1, calibration). A proof at
`N = 2^{20}` has to act on all patterns at once, as a form of `I_e` does. This is the reason the family-by-family
censuses of the campaign cannot close by themselves.

`[T]` **No certificate independent of `p`.** At `N = 8`, `k = 4`, `e = 2` the maximum over all lines is 7 at `p = 17`
and 6 at every larger split prime tested (§8). A bound that holds at every split prime must allow the worst prime; in
the ideal formulation this is automatic (§2), and the prime enters only through `ε^* p`.

## 7. Computed first degrees and the observed law

All dimensions are exact linear algebra modulo a split prime near 60 000. "Exact" means every `e`-subset was sampled
with enough amplitude vectors to pin a degree-`d` form on its span (harness, claims 1–2). "Sampled" means
`len(monomials) + 12` random points of `V_e` (`/tmp` scratch scripts `secant_ideal.py`, `d0scan.py`): a zero
dimension is then rigorous, a positive one an upper bound. Characteristic 0 is not certified separately; the two
explicit forms are checked at two primes.

| `N` | `D` | `e` | `k` | `d_0` | forms at `d_0` (weights) | method |
|---|---|---|---|---|---|---|
| 8 | 4 | 2 | 4 | 7 | 2 (2, 3) | exact |
| 16 | 4 | 2 | 12 | 15 | 2 (2, 3) | exact |
| 32 | 4 | 2 | 28 | 31 | 2 | sampled |
| 4 | 4 | 2 | 0 | 3 | 4 | sampled |
| 5, 7, 10 | 4 | 2 | `N − 4` | `N − 1` | 5, 2, 2 | sampled |
| 6, 9, 12 | 4 | 2 | `N − 4` | `N − 2` | 1 (weight 5) | exact for 6, 9 |
| 8 | 6 | 3 | 2 | 5 | 2 (2, 3) | exact |
| 16 | 6 | 3 | 10 | 13 | 2 | sampled |
| 7 | 6 | 3 | 1 | 5 | 21 | sampled |
| 9 | 6 | 3 | 3 | 5 | 1 | sampled |
| 10 | 6 | 3 | 4 | 8 | 3 | sampled |
| 6, 7, 8 | 5 | 3 | `N − 5` | 6, 9, 12 | 5, 7, 2 | 8: exact |
| 9 | 5 | 3 | 4 | 18 (≥ rigorous) | 59 | sampled |
| 16 | 8 | 4 | 8 | 11 | 2 (6, 7) | sampled (rate ½) |

`[T]` The Hilbert function of the 28 chords of `μ_8` (`D = 4`, `e = 2`) is `84, 118, 149, 180, 211, 240, 268` for
`d = 6, …, 12`, equal to `28 d − 68` at `d = 11, 12`.

`[T]` Explicit integer forms (harness claims 3, 3b). For `N = 5`, `D = 4`, `e = 2`, in `s_1, …, s_4`:

    s1^3 s2 + 2 s1^2 s4^2 − 8 s1 s2 s3 s4 + s1 s3^3 + s2^3 s4 + 2 s2^2 s3^2 + s3 s4^3,
    2 s1^3 s3 − s1^2 s2^2 − s1 s2 s4^2 − 3 s1 s3^2 s4 + s2^2 s3 s4 + s2 s3^3 + s4^4.

For `N = 8`, `D = 4`, `e = 2`, in `s_4, …, s_7` (weight 2):

    − s4^5 s7^2 + 6 s4^4 s5 s6 s7 − s4^4 s6^3 − 4 s4^3 s5^3 s7 − 6 s4^3 s5^2 s6^2 + 9 s4^2 s5^4 s6
    + s4^2 s6 s7^4 − 3 s4 s5^6 − s4 s5^2 s7^4 − 4 s4 s5 s6^2 s7^3 + 3 s4 s6^4 s7^2 + 4 s5^3 s6 s7^3
    − 2 s5^2 s6^3 s7^2 − 2 s5 s6^5 s7 + s6^7.

`[C]` **First-degree law on 2-power domains, unique-locator case.** For `N = 2^m`, `D = 2e`, `e ≥ 2`:
`d_0 = k + 3`, and for `N ≥ 8` there are exactly two forms, in weights 2 and 3. Evidence: `(N, e) = (4, 2), (8, 2), (16, 2), (32, 2),
(8, 3), (16, 3), (16, 4)`. The rate-½ point `(16, 8, 4)` agrees: no form through degree 10 (rigorous) and two forms at degree 11 (sampled). It fails off 2-powers: `(7, 6, 3)` and `(10, 6, 3)` have `d_0 = 5, 8` against `k + 3 = 4, 7`, and
`3 | N` lowers `d_0` at `D = 4`. For `e = 1` the value is `k + 2` (§4).

`[D]` Reading. At `D = 2e` there are no Hankel minors (they need `2e + 1` consecutive syndromes), so every form uses
the relation `x^N = 1`. The law says that the smooth domain pays one degree per unknown syndrome plus a constant —
far below the generic count of §3 (the exact monomial-against-condition count predicts 11 at `(8, 4, 2)` against 7) and below any pull-back from locator
space (§4). That gap between `d_0` and the generic count is the quantity a proof would exploit.

## 8. Exact fold monotonicity is false at the horizon

`[T]` For `RS[μ_8, 4]` at agreement 6 (`e = 2`) the number of bad challenges, maximised over all lines by intersecting
the 28 Plücker hyperplanes `K_T` four at a time with the Klein quadric (6725 degenerate quadruples skipped, so the
values are lower bounds on the maximum), is 7 at `p = 17` (as in `o026yg`) and 6 at `p = 97, 257, 65537, 114689,
2013265921`. The folded code `RS[μ_4, 2]` at agreement 3 has at most 4 bad challenges per line (one per error
position). So "bad count at `(N, a)` ≤ bad count at `(N/2, a/2)`" is false.

`[P]` The witness at every large prime is the 2-plane `W_{0,1,2} ∩ W_{3,4,5}` (two 3-dimensional secant spaces in
`F^4` meet in a plane): both words have three errors on `{0, 1, 2}` and also on `{3, 4, 5}`, and each of the six 2-subsets
kills one challenge. It is an excess-one list phenomenon, not a pull-back. The degree-7 forms do not vanish on this
line (harness claim 4), so the root bound gives 7 for it.

## 9. The low-degree forms see the whole curve, and why that is harmless

`[T]` (harness claims 6–7) At `(N, D, e) = (8, 4, 2)` the ideal is generated in degrees 7, 8 and 11 (2, 8 and 2 new
generators). The ideal generated in degrees `≤ 8` misses `3d − 31` dimensions at `d = 11, 12, 13`, so its Hilbert
function there is `31 d − 99`: the chords (`28 d − 68`) plus a curve of degree 3. That curve is the twisted cubic `C`
itself: every form of degree `≤ 10` vanishes on all of `C`, not only on its 8 domain points, and the septic of §7
vanishes to order 2 along `C`. In general:

| `(N, D, e)`, degree | vanishes on `j`-sparse syndromes with support anywhere on the curve |
|---|---|
| `(8, 4, 2)`, 7 and 8; `(16, 4, 2)`, 15 | `j = 1` yes, `j = 2` no |
| `(8, 6, 3)`, 5 | `j = 1, 2` yes, `j = 3` no |
| `(8, 5, 3)`, 12 | `j = 1` yes, `j = 2` no |

So at `D = 2e` the lowest forms vanish on the whole `(e−1)`-secant variety `Sec_{e−1}(C)`, whose ideal is generated by
the maximal minors of the `e × (e+1)` Hankel matrix (classical, from memory), i.e. by the coefficients `c_0, …, c_e` of
the error locator. The cheapest forms do not tell the domain from the rest of the curve until the last error point.

`[P]` **Lemma (the whole curve is MDS).** Any subscheme of length at most `D` of the rational normal curve spans a space
of that dimension (confluent Vandermonde). Let `Z` be a subscheme of length `j` and `E ⊂ μ_N` with `j + e ≤ D`. Then
`span(Z) ∩ W_E = span(Z ∩ E)`. Every point of `Sec_j(C)` lies in the span of a length-`j` subscheme, so if a line lies
in `Sec_j(C)` with `j ≤ a = D − e`, each of its `e`-close challenges is in fact `j`-close (error support `Z_γ ∩ E`).
Such a line is a problem at radius `j ≤ a` — higher agreement — and it costs nothing at radius `e`.

`[P]` **Refined conditional theorem.** Let `c_line(N, k, e)` be the least `d` such that every line contained in the
common zero set of the forms of degree `≤ d` (over `F̄_p`) lies in a member `W_E` or in `Sec_a(C)`, and the same holds
for the restricted arrangements of §1. Then every line has at most `max(c_line, B_a)` bad challenges, where `B_a` is
the bound at radius `a`. This replaces the cut-out degree `c` of §1: extra components are allowed if they contain no
lines, or only lines that the MDS lemma makes harmless.

`[T]+[C]` **At the horizon.** At `(8, 4, 2)` the zero set of the forms of degree `≤ 8` contains the 28 chords and `C`,
and its Hilbert function is `31 d − 99` at `d = 11, 12, 13`. If that is its Hilbert polynomial (not certified; Gotzmann
persistence would certify it), the zero set is the chords, `C` and finitely many points; it contains no line other than
the chords, and every line of `RS[μ_8, 4]` at agreement 6 has at most 8 bad challenges at the prime of the computation (at most 2 on
the chords themselves, §11.3). Other split primes need the same computation there, since reduction can add components.
The observed maximum is 7 at `p = 17` and 6 at large primes.

`[D]` **Reading.** The RS property is used twice: the MDS property of the whole curve makes the extra component harmless,
and the smooth domain decides what the last error point costs. A proof of `d_0 = k + 3` should build
`F = Σ_a G_a(s) c_a(s)` with `deg G_a = k + 3 − e` and `G(s)` annihilating the locator whenever its roots lie in `μ_N`.
In the list-decoding regime `a = D − e` is small, so the open question becomes whether the extra components of the
lowest forms stay inside `Sec_a(C)`. At `(8, 5, 3)` (`a = 2`) they are `C ⊂ Sec_2(C)`, as required.

## 10. The line cut-out test: the cheap forms cut out the arrangement

`[P]` **Polarization form of `I_e`.** Write a degree-`d` form as `f(v) = F(v, …, v)` with `F` symmetric multilinear, and
put `G(z_1, …, z_d) = ∏ z_i^{−k} F(ν(z_1), …, ν(z_d))`. Then `f ∈ I_e` iff **`G` is a symmetric polynomial of degree at
most `D − 1` in each variable that vanishes at every point of `μ_N^d` with at most `e` distinct coordinates.** (`f`
vanishes on the linear space `W_E` iff its polarization vanishes on `W_E^d`, iff `F(h_{x_1}, …, h_{x_d}) = 0` for all
`x_i ∈ E`.) So `d_0` is the first `d` in which interpolation on the "fat diagonal of order `e`" of the group `μ_N^d`
has a nonzero symmetric solution in the box `[0, D−1]^d`. The box never wraps around modulo `N`. The smooth domain enters
only through the group `μ_N^d` and its characters. One consequence: every `f ∈ I_e`, `e ≥ 2`, is singular at the `N`
domain points (the `β^1` coefficient of `f(αν(x) + βν(y))` is `⟨∇f(ν(x)), ν(y)⟩`, and the `ν(y)`, `y ∈ μ_N`, span).

`[T]` **The test.** By §9 the root bound needs only that the common zero set of the forms of degree `≤ d` contain no
lines outside the members `W_E` and `Sec_a(C)`. Let `J_{≤d}` be the ideal they generate. Compare it in high degree with
`K_1 = I_e ∩ I(C)` and `K_2 = I_e ∩ I(C)^{(2)}` (forms vanishing on `C`, or to order 2 along it). Both are exact linear
conditions per true weight `Σ j m_j`. Equality `J_{≤d} = K_s` in all high degrees means the zero set is
`V_e ∪ C`, and `C` contains no line. Results at a split prime near 60 000:

| `(N, D, e)` | regime | `d_0` | cut-out by degrees `≤` | what they cut out | degrees checked | baseline |
|---|---|---|---|---|---|---|
| `(8, 4, 2)` | unique-decoding edge | 7 | 8 | chords `∪ C` (`J = K_1`) | 8–14 | 10 |
| `(16, 4, 2)` | unique-decoding edge | 15 | 20 | chords `∪ C`, `C` doubled (`J = K_2`) | 24–28 | 24 |
| `(8, 5, 3)` | list decoding (`a = 2 < e = 3`) | 12 | 14 | the arrangement plus 32 points (`I − J = 32`) | 18–20 | 20 |

At `(16, 4, 2)` the forms of degree `≤ 18` fall short of `K_2` by `70, 82, 94, 106` at `d = 25…28` (an extra curve of
degree 12), and the degrees 19–20 remove it. At `(8, 5, 3)` the ideal is generated in degrees 12–15: the forms of degree
`≤ 15` span all of `I_d` at `d = 18, 19, 20`. From degree 14 on there are forms that do not vanish on `C`, so the zero
set of `I` is the arrangement alone. The forms of degree `≤ 14` fall short by `42, 32, 32` at `d = 18, 19, 20`. A
constant deficit is a zero-dimensional excess, so they cut out the arrangement plus finitely many points, and finitely
many points contain no line. Harness claim 8 asserts the `(8, 4, 2)` row. The other two rows come from the scratch
script `heart2.py` (`/tmp` scratchpad; about 15 minutes for `(16, 4, 2)` and an hour for `(8, 5, 3)`).

`[T]+[C]` **Consequence at these points.** If the equalities persist in all higher degrees, every line not inside a
member `W_E` has at most 8, 20 and 14 bad challenges respectively, at the prime of the computation. Persistence is checked
on 5–7 consecutive degrees, not certified; Gotzmann persistence would certify it. The exact monomial count of §3 gives
11, 25 and 23. So the special arrangement is cut out *below the degree in which a generic arrangement with the same
numbers has its first form*. The baseline here is the least `d` with
`C(D + d − 1, d) > Σ_{j ≤ e} C(N, j) C(d − 1, j − 1)`. That compares the box monomials of the polarization form with the
multisets of size `d` having at most `e` distinct values, i.e. points in general position with the same incidence
structure. It is sharper than §3's count, which counts the shared points once per member.

`[D]` **Reading.** This is the mechanism working end to end at three points, one of them in the list-decoding regime:
- forms exist early (`d_0`, the smooth domain);
- they cut out the arrangement up to components that contain no harmful line (the MDS property of the whole curve);
- the root bound then counts at most the cut-out degree, at any split prime where the computation holds (the field).

What is not shown is the scaling. The measured savings against the baseline are small constant factors:
`10/8, 24/20, 20/14`, i.e. 0.32, 0.26 and 0.51 bits.

`[T]` **What the baseline gives at the prize** (`N = 2^{20}`, rate ½, `ε^* p = 2^{126.86}`, log-binomial arithmetic):
the baseline degree is `2^{146.95}` at `a = 8193`, `2^{135.47}` at 9000, `2^{127.06}` at 9700 and `2^{125.96}` at 9800.

`[D]` So the route has two targets of different difficulty.
1. **A proved safety rung near `a ≈ 9750`, i.e. `δ ≈ 0.4907` at rate ½.** This needs one regularity theorem: the line
   cut-out degree of the secant arrangement of `μ_N` on the rational normal curve is at most the baseline, i.e. no worse
   than points in general position. All three measured points satisfy it with room to spare. Reduction at special
   primes is a separate check, because the forms are integral but the cut-out can change modulo `p`.
2. **The conjectured answer rung `8193`.** This needs about 20 more bits of saving from the smooth domain at the prize
   scale. The small cases show 0.3–0.5 bits and no growth from `N = 8` to `N = 16`, so the data does not support it.

## 11. What is open, stated without families

1. **(Line cut-out degree.)** Bound `c_line(N, k, e)` of §9 for `N = 2^m` by a quantity whose logarithm is `o(N)` per
   unit of `a`; the prize needs `c_line ≤ ε^* p` at the answer rung. Measured (§10): 8, 20, 14 at `(8,4,2)`,
   `(16,4,2)`, `(8,5,3)`, against baselines 10, 24, 20. Target 1 of §10: prove `c_line ≤` baseline (a rung near
   9750 at the prize). Target 2: find about 20 bits of extra saving at the prize scale (the rung 8193).
2. **(First-degree law.)** Prove `d_0 = k + 3` for `N = 2^m`, `D = 2e`, through the form of §9, and find the formula off
   `D = 2e` (the `D = 5`, `e = 3` row grows by about 3 per unit of `N`). The fold of §5 maps `I_e(N)` onto the ideal of a
   cost arrangement at level `N/2`; an induction on `m` would have to show that the two square-root lines of each column
   cost one degree, not a factor.
3. **(Restrictions.)** Lines inside one secant space restart the problem on a flat (§1). In the unique-decoding range
   they have at most `e` bad challenges (`[P]`: when `2e ≤ D` two codewords within `2e` of each other coincide, so a bad
   `γ` only zeroes coordinates of the fixed error vector `e_0 + γ e_1` on `E`, one `γ` per coordinate); beyond it the
   restricted arrangements must be bounded too.

**The root bound, the identification of `I_e`, its integrality, the polarization form, the counting bound, the fold
rewriting and the MDS lemma are proved. The line cut-out degrees of §10 are computed at one prime, with persistence
checked on finitely many degrees. The first-degree law and the horizon bound of §9 are conjectures on computed data. The line cut-out
degree, WUP and the prize remain open. The prize is not proved.**

## 12. Target 1 worked symbolically: closed forms, the locator duality, and the slice

Continuation, 2026-11-16. Harness claims 9–10. *Precision for §1:* the window `[k, N)` gives the syndromes of
`RS[μ_N, k]` after the coordinate permutation `x ↦ x^{−1}` of `μ_N` (the true checks are the frequencies `[1, N − k]`).
Supports, weights and all counts are invariant under that permutation, so nothing above changes.

### 12.1 The baseline in closed form

`[P]` For `d ≫ D`, `C(D + d − 1, d) ≈ d^{D−1}/(D−1)!` and `C(d − 1, e − 1) ≈ d^{e−1}/(e−1)!`. So the baseline inequality of
§10 reads `d^a (e−1)!/(D−1)! > C(N, e)`, i.e. `d ≈ (C(N, e) · (D−1)!/(e−1)!)^{1/a} ≈ D · C(N, e)^{1/a}`.
`[T]` (claim 10) At `N = 2^{20}`, rate ½, `log_2(baseline) − log_2 C(N, e)/a = log_2 D` to within 0.03 bits at
`a = 4097, 8193, 9750, 16385`.

`[D]` `C(N, e)^{1/a} = 2^{N H(e/N)/a}` is the pattern count at the scale of the `a`-fold quotient of the domain, which is
the scale of the periodic attacks. At `a = 8193` it is `2^{127.96}`, against the attack census `C(127, 62) = 2^{123.13}` and
`ε^* p = 2^{126.86}`. **So the global-ideal method at its baseline is "attack scale times `D`".** The factor `D = 2^{19}`
comes from the `D` syndrome coordinates each polarized slot carries (§10). The pattern-count scale itself exceeds the
budget at 8193 by 1.1 bits, so no bound at that scale reaches the rung 8193; only the census is below it.

### 12.2 No free lunch

`[P]` `c_line ≥ max(M_max, d_0)`, where `M_max` is the largest number of close challenges on a line not inside a member.
If a line `P` has `M ≥ d + 1` close challenges, the `d`-th powers of those points span `Sym^d(P)`, so every form of degree
`d` in `I_e` vanishes on `P`. Hence proving `c_line ≤ X` is at least as strong as proving `M_max ≤ X`. General regularity
bounds cannot do it: the bound "regularity `≤` number of members" (Derksen–Sidman, from memory) is attained by ruled
configurations, lines all meeting one transversal family, and those are exactly the attack lines. Target 1 is the safety
half at the baseline rung, stated in another form; the reformulation gains certificates and tools, not an easier
statement.

### 12.3 The locator duality

`[P]` For `s` in the syndrome space let `H(s)` be the `a × (e + 1)` Hankel matrix `H(s)_{r,c} = s_{k+r+c}`. Then
**`s ∈ W_E` iff `H(s) σ_E = 0`**, where `σ_E = ∏_{x ∈ E}(z − x)`. Proof: for `s = Σ_{x ∈ E} w_x h_x`,
`(H(s) σ_E)_r = Σ_x w_x x^{k+r} σ_E(x) = 0`. Conversely, `s ↦ H(s) σ_E` has rank `a`: its rows are `a` shifted copies of the
coefficient vector of `σ_E`. So its kernel has dimension `D − a = e` and equals `W_E`. Consequently the close challenges of the
line `s_0 + γ s_1` are the `γ` with `(H(s_0) + γ H(s_1)) σ = 0` for some split divisor `σ | z^N − 1` of degree `e`. These are
the split divisors on the **scroll** `X_P = {σ : rank [H(s_0)σ | H(s_1)σ] ≤ 1} ⊂ P^e = Sym^e(P^1)`, the `2 × 2` minors of
an `a × 2` matrix of linear forms (codimension `a − 1`, degree `a` when of expected dimension). The syndrome-side
question (a line meeting members) and the locator-side question (split divisors on a scroll) are the same count.

### 12.4 The Plücker coordinates of the members are the degree-`a` Veronese of `Sym^e(P^1)`

`[P]` The `e × e` minors of the `D × e` matrix `(x^j)_{j ∈ [k,N), x ∈ E}` are `∏ x^k · V(E) · s_λ(E)`, `λ` running over the
`C(D, a) = C(e + a, a)` partitions in the `e × a` box (rows `J^c` of the minor give `λ_i = j_{e+1−i} − (e − i)`). The Schur
polynomials in the `e × a` box are a basis of the symmetric polynomials of degree `≤ a` in each variable. Those are the forms
of degree `a` on `P^e = Sym^e(P^1)` written in the roots. So **`E ↦ W_E` is the Veronese embedding `ν_a` of `P^e`, restricted to
the split divisors `Σ_e(μ_N)`.**

### 12.5 The slice

`[P]` Let `U ⊃ P` be an `(a + 1)`-dimensional subspace, `U = P ⊕ U′` with `U′` generic. Each member meets `U` in exactly one
line through 0. The dimension is at least `e + a + 1 − D = 1`, and it equals `W_E ∩ P` when that is non-zero. Two members
give the same point only through `W_E ∩ W_{E′}`, which has codimension `min(a + 1, 2a) ≥ a + 1`; so distinct points of `P(U)`
off `P` are distinct members, and coincidences on `P` are list events (several `E` for one `γ`). The point of `W_E` is
`t_i(E) = det[h_E | U_{−i}]`, linear in the Plücker coordinates of `W_E`. So

    Z_U = π_U ( ν_a ( Σ_e(μ_N) ) ) ⊂ P(U) ≅ P^a,    |Z_U| ≤ C(N, e),

a linear projection of the Veronese image of the split divisors. For each `(e − 1)`-subset `F` the points with `E ⊃ F`
lie on a rational normal curve of degree `a`. That curve is the projection of the curve `C` from `span ν(F)`, since `U`
maps isomorphically onto `F^D / W_F`.

`[P]` **Slice bound.** If `Z_U` imposes independent conditions on forms of degree `d` on `P(U)`, then every line of
`P(U)` contains at most `d + 1` of its points. A set of `d + 2` collinear points imposes at most `d + 1` conditions. In
particular `P` has at most `d + 1` close challenges. The least possible `d` is
`d_U = min{d : C(a + d, a) ≥ |Z_U|}`. `[T]` (claim 10) With `|Z_U| = C(N, e)`, `d_U = (a/𝑒) · C(N, e)^{1/a}`
(`𝑒` Euler's number) to within 0.03 bits. This is `log_2(D 𝑒/a) ≈ 7.4` bits below the global baseline at the prize. The slice
degree fits under `ε^* p` from a rung in `(9100, 9150]`, against about 9750 for the baseline. At the toy points
`d_U = 6, 14, 10, 32` for `(8,4,2), (16,4,2), (8,5,3), (16,5,3)`.

`[T]` **Tests** (claim 9; scratch `slice.py` for the rest). Every slice computed imposes independent conditions in degree
`d_U`. That includes the extremal lines of `RS[μ_8, 4]` at agreement 6: 7 collinear slice points at `p = 17`, 6 at `p = 97`
and `p = 257`, each with rank 28 = `|Z_U|` in degree 6. So the slice bound `d_U + 1 = 7` is attained at `N = 8`, `p = 17`:
the method is sharp there. Random lines at `(8,4,2), (16,4,2), (8,5,3), (16,5,3)` give 28, 120, 56, 560 points, all
independent in degree `d_U` (these lines have no close challenges, so they test the configuration, not the bound).

### 12.6 Conjecture S and what it would give

`[C]` **Conjecture S (slice independence).** For every line `P` of the syndrome space not inside a member, some
`(a + 1)`-space `U ⊃ P` has a slice `Z_U` that imposes independent conditions on forms of degree `d_U` on `P(U)`.

`[P]` **Conditional theorem.** Conjecture S implies
`ε_mca(RS[F_p, μ_N, k], 1 − k/N − a/N) ≤ (d_U + 1)/p ≈ (a/𝑒) · C(N, N − k − a)^{1/a} / p` at every split prime. At
`N = 2^{20}`, rate ½, `|F| ≈ 2^{255}`, this gives safety from `a ≈ 9150`, i.e. `δ ≈ 0.4913`. It does not reach the rung
8193.

`[D]` **Why Conjecture S is a uniform-distribution statement.** A finite set fails to impose independent conditions in
degree `d` when it has more points on some subvariety than that subvariety's Hilbert function allows, or through a
Cayley–Bacharach coincidence. The structures built into `Z_U` are harmless at the scale of `d_U`. The points sharing an
`(e − j)`-core number `C(N − e + j, j) ≤ N^j`, and they lie on a `j`-dimensional slice of a secant variety (for `j = 1`,
the rational normal curves of degree `a` above) whose Hilbert function at `d_U ≈ 2^{127}` is far above `N^j = 2^{20j}`. An
obstruction therefore needs a low-degree subvariety carrying *exponentially* many points of `Z_U`. Its line case is a
line with more than `d_U + 1` close challenges, which is what is to be excluded. So Conjecture S is an incidence theorem
for one explicit point set (the projected Veronese image of the split divisors of `z^N − 1`) at one scale. The field
enters only through `d_U ≤ ε^* p`.

**12.1–12.5 are proved, apart from the tagged computations. Conjecture S, Target 1 and the prize remain open. The prize is
not proved.**

## 13. Co-syndrome gap separation, and the correction to the `D = 2e` first-degree law

Continuation, 2026-11-18. Full derivations in
`notes/SPLIT_BIALGEBRA_COSYNDROME_CALCULUS_20261118.md`; harness
`experiments/o026zzab_split_bialgebra_cosyndrome.py` (PASS, about 2 minutes).

`[P]` **Universal binomial gap identity.** In `Z[μ_N][X]/(X^N − 1)` the Fourier elements
`e_α(X) = Σ_{j=0}^{N−1} (α X)^j` (`α ∈ μ_N`) satisfy `e_α e_β ≡ N δ_{α, β} e_α (mod X^N − 1)`.
For any error word `w` supported on `E ⊆ μ_N` (`|E| ≤ e`), any locator
`Λ(Z) = Σ_{i=0}^e c_i Z^i` vanishing on `E` (`Λ̃(X) = Σ_{i=0}^e c_i X^{−i}`), any frequency
partition `Z/NZ = W ⊔ G`, and every `r ≥ 1`,

    Λ̃(X) · S_W(X)^r ≡ (−1)^r Λ̃(X) · S_G(X)^r   (mod X^N − 1).

With `W = [k, N − 1]` and `G = [0, k − 1]`, the right-hand side is supported in
`[−e, r(k − 1)] mod N`, so `[X^J](Λ̃(X) S_W(X)^r mod (X^N − 1)) = 0` for every
`r(k − 1) + 1 ≤ J ≤ N − 1 − e`. Stacking `r = 1, 2, …` builds an `R × (e + 1)` matrix `M(s)`
whose `(e + 1) × (e + 1)` minors lie in `I_e(Z)` whenever `R ≥ e + 1` (`[T]` claim 3: explicit
integral invariants past unique decoding of degrees `8, 14, 17` at `(16, 4, 6)` and
`(32, 8, 12..13)`).

`[X]` **Section 7's unrestricted `d_0 = k + 3` conjecture at `D = 2e` fails when `e ≥ k + 2`.**
All six 2-power cases in §7 had `e ≤ k + 1` (`e + 2 ≤ k + 3`). When `3e ≥ N`, substituting the
`e × e` Hankel minors `c_i(s)` (`deg_s c_i = e`) into the `r = 2` clean zone produces
`N − 2k − e + 1 = 3e − N + 1` quadratic co-syndrome forms
`Φ_J^{(2)}(s) = [X^J](Λ̃(s; X) S_W(X)^2 mod (X^N − 1))` of degree `e + 2` (`[P]`). At
`(N, D, e, k) = (16, 12, 6, 4)` (`k + 3 = 7 < e + 2 = 8`), `(I_6)_d = 0` across all `16`
weights for `d ≤ 7`, and `d_0 = 8 = e + 2` with `3e − N + 1 = 3` forms in weights `3, 4, 5`
(`[T]` claim 4). Likewise `(8, 6, 3)`, `(16, 14, 7)`, and `(32, 24, 12)` yield
`2, 6, 5 = 3e − N + 1` independent forms in degree `e + 2`; at `(8, 6, 3)`, `Φ_3^{(2)}(s)` is
identically the `28`-term primitive integer quintic of `(I_3)_5`. `[C]` On `2`-power domains
with `D = 2e`, `e ≥ 2`: `d_0 = max(k + 3, e + 2)` with `max(2, 3e − N + 1)` forms. **The prize
is not proved.**
