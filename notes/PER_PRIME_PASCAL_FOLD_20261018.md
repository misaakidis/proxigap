# Per-prime structure through Pascal's triangle and the fold calculus: what the traditional calculi see, a conservation law that says why heights fail at every level, and the degree at which the prime lives

*2026-10-18. Discussion note, companion to `notes/FOLD_CLOCK_FRAMING_20261018.md` and to the joint note's §12 end state. No new
theorem about the prize; three small exact statements (§1 conservation law, §3 the degree of the accident count, §4 the intact Pascal
row) and one reframing (§2 arcs and convolutions) that place the per-prime content precisely. Tags as in `AGENTS.md`.
**The prize is not proved.** Two corrections to the companion note are recorded in §0.*

## 0. Two corrections to the companion note `[X]`

1. The "closing statement" `max_{t≠0}|G_ρ(t)| ≤ 2^{126}` for the quadratic Weyl sums over the horizon slice is withdrawn. The census is
   the *average* of `G_ρ(t)` over `t`, which is the zero count itself, so the orthogonality rewriting is a restatement; and the maximum
   version is false in the random model, where the largest of `r` sums of size `2^{126}` exceeds `2^{126}` by `√(2 ln r) ≈ 19`, four bits
   against a margin of 1.74.
2. **Field size is not enough; primality is needed** `[D]`. For a prime `q ≡ 1 mod 2^{20}` with `q ≈ 2^{127.5}` the field `F_{q²}` has
   the size of the BLS12-381 scalar field and contains the polygon. A line with values in the subfield `F_q` has syndromes in `F_q^a`,
   so for `γ ∈ F_q` the mixture is a random `F_q`-word, and a random word is within `N − a` of the code once `log₂ q < 1 048 391/8193 =
   127.96` (ball volume exceeds the space). Its census is about `q > 2^{126.86}`: the proximity gap at `(δ*, 2^{−128})` **fails over
   `F_{q²}`** and is conjectured to hold over `F_r`. The only difference is that `F_r` has no subfield containing the polygon. Hence no
   proof can use `|F|` alone; the safety half is the statement that the prime field has no approximate subfield of size `2^{127}` with
   respect to the polygon's bilinear syndrome conditions, a sum–product statement at exponent two. The subfield lines are rich for
   counting reasons, not because they lie on a geometric component of the rich locus, so no geometric or Galois argument sees them.

## 1. The prime as a fold tower, and the conservation of excess `[P]` (elementary)

The primes above `r` in the cyclotomic tower form a tower under the fold: `𝔭_{2^k} = 𝔭_{2^{k+1}} ∩ Z[ζ_{2^k}]`, with
`𝔭_{2^k} = (r, ζ_{2^k} − ω_k)` and `ω_{k+1}² = ω_k`. Each is a lattice of covolume `r` in `Z^{φ(2^k)}`, so its Gaussian minimum is
`λ_k ≈ r^{1/2^{k−1}}` (certified from below at level 128, §353; BabyBear and Goldilocks resonate there with `√7`). The relative norm
`a ↦ a·σ(a)` from level `2^{k+1}` to `2^k`, with `σ: ζ ↦ −ζ`, is the fold on the prime: it maps `𝔭_{k+1}` into `𝔭_k` and at most
squares heights, and the minima obey the Graeffe law `λ_k ≈ λ_{k+1}²`. Define for a family of obstruction values of height `H` at level
`2^k` the **excess** `X_k = φ(2^k)·(log₂ H − log₂ λ_k)`, the total number of bits by which the family overshoots what the norm bound
can exclude.

**Conservation.** Under one fold the height squares (`log H` doubles), the minimum squares (`log λ` doubles) and the dimension halves,
so `X_{k−1} = X_k`. At the horizon `X = 128·(117 − 2) ≈ 14 700` bits, and at conductor 16 it is `8·(1872 − 32)`, the same number.
Consequences: (i) the height method is scale-invariant along the clock, so no level of the tower is a better place for it; it works
exactly when `X < 0`, which happens for atoms of conductor `≤ 16` and polygon differences and nowhere else (the deafness table of the
companion note is the `X < 0` locus); (ii) the only way to make `X` negative is to reduce the dimension without squaring the height,
that is to restrict to a sublattice of relations of small rank with a small box, which is what (★′) did at rank 84 and what the move
lattices of the companion note would do. There is no third way inside heights.

## 2. Pascal's triangle at `r`: `q`-Lucas, arcs, and where the prime enters `[D]`/`[P]` for the identities

Lucas and Kummer at `r` are empty: every binomial `C(m, j)` with `m < r` is a unit modulo `r`, so the ordinary Pascal triangle carries
no `r`-adic structure, exactly as the polygon is `r`-adically discrete (§12.4). The Pascal triangle that does carry the polygon is the
**Gaussian** one. For an arc `A = {c, cζ, …, cζ^{m−1}}` of the `N`-gon, `e_j(A) = c^j ζ^{C(j,2)} [m choose j]_ζ`, and the `q`-Lucas theorem
at a primitive `d`-th root of unity gives `[m choose j]_ζ = C(⌊m/d⌋, ⌊j/d⌋)·[m mod d choose j mod d]_ζ`: an ordinary binomial, which is a
unit modulo `r`, times a small Gaussian binomial, which is a ratio of products of polygon differences, also a unit. **Every symmetric
function of an arc is deaf at every odd prime.** The same holds for a coset, which is an arc of the folded polygon.

A configuration is a union of arcs, and its locator is the product of the arcs' locators, so its `e_j` are the **convolution** of the
arcs' Gaussian rows. The fold acts on arcs by halving: an arc of even length folds to an arc of half length with multiplicity two, an
arc of odd length leaves one unpaired end, which is a twist. So the arc count is a complexity parameter on which the clock acts simply,
and the prime enters only through the convolution of at least two rows: a one-arc obstruction is a unit; a two-arc obstruction is a
sum of two products of units and can vanish; the pair-poor bulk is the many-arc regime where the convolution of many Gaussian rows is
random-like. At the horizon the relevant rows are the antipodal pairs, whose locator `(1 + xz)(1 − xz) = 1 − x²z²` is the Gaussian row of
`μ_2`, and a configuration with `t` singles has `e_j(E) = Σ_i e_{(j−i)/2}(fold)·e_i(singles)`. Hence the window minor `D` is a
**quadratic form in the elementary symmetric functions `σ_1, …, σ_t` of the singles**, with coefficients from the folded base:
`D = σᵀCσ + b·σ + c`. The exact zeros are the torsion points of this quadric pulled back by the Vieta map, which Laurent's theorem
classifies; the accidents are its `μ_{256}^t`-points modulo `𝔭` that do not lift. For `t = 1` Lagrange gives at most two over every field.
For `t = 2` a biquadratic curve has at most `4·256` polygon points over every field (Schwartz–Zippel) and at most about `22·16` isolated
torsion points in characteristic zero (Beukers–Smyth) plus its torsion cosets, so the field content of the two-singles layer is a
**bounded factor, about three**, which is why the chord lemma is a factor-two statement and why the linear-type layer could be closed at
`r` with finite checks. For `t ≥ 4` the field-free loss is `256^{t−1}` per base and exceeds the budget; that is where layers three and up
become per-prime, and it is the arc count, not the level, that measures it.

## 3. The degree at which the prime lives `[P]` (Fermat), and what it rules out

Let `X` be the horizon slice and `D` the obstruction. Over `F_r`, `[D(E) = 0] = 1 − D(E)^{r−1}`, so

`#acc + #exact = |X| − Σ_{E∈X} D(E)^{r−1}` in `F_r`, and since the left side is below `r` the congruence determines it exactly.

The sum on the right is the **Pascal functional** `L(f) = Σ_{E∈X} f(e(E))` applied to `D^{r−1}`. The functional is exact and
combinatorial on monomials: expanding `Π e_j^{α_j}` into monomials `x^b` on the polygon, `L(x^b) = C(N − |supp b|, h − |supp b|)·Z(b)`
where `Z(b) = Σ_π μ(π) N^{|π|}` runs over set partitions of the support into blocks whose exponents sum to `0 mod N`. So binomials
(Pascal) times vanishing-sum combinatorics (Lam–Leung) compute every moment of every symmetric function over the slice in characteristic
zero and modulo `r`, and in particular every low moment of `D`. **But the accident count is the moment of degree `r − 1`.** Moments of
degree below `r − 1` do not determine the number of zeros of a function on a finite set with values in `F_r`. This is the exact reason
the moment route is dead (§394.5, the retired `K.coding.moment_method_closed_with_an_exact_criterion`): every tool that works through
identities of degree `< r − 1` in the symmetric functions, which includes the Pascal functional, lattice norms, Galois averages and
all fold identities, is blind to the top coefficient. The two ways to reach degree `r − 1` are enumeration, and a factorisation of low
degree that forces `D^{r−1} ≡ 1` identically on a stratum, that is `D` a unit on the stratum. Deafness (§1, §2) is precisely the second
way. So the per-prime program, stated once: **exhibit on each stratum a factorisation `D = (unit) × (residual)` with the residual of
controlled zero set; the unit part is where Pascal and the fold act, the residual is the only thing the prime sees.** On arcs the
residual is 1. On the two-singles layer it is the biquadratic. On layers with four and more singles it is a quadric in the `σ`'s whose
torsion points modulo `𝔭` nobody can count without the field.

The same identity in integral form: for a Galois-stable family with equivariant `D`, `P = Π_{E non-exact} D(E)` is a rational integer
and `#acc = v_r(P)` when all accidents are simple. The field half is the `r`-adic valuation of one explicit integer with about `2^{259}`
bits. There is no product formula for it of the resultant kind, because `X` is a slice and not a variety, and this is the obstruction
to a certificate in the style of the project's `native_decide` proofs.

## 4. Distinctness is the intact Pascal row `[P]` from §353, `[D]` reading

At conductor 128 the certified `λ₁(𝔭_{128}) > 11.31` exceeds `√127`, so `𝔭_{128}` contains no nonzero vector with entries in `{−1, 0, 1}`.
Hence the `2^{64}` subset sums of the half-polygon basis `{ω^0, …, ω^{63}}` are pairwise distinct modulo `r`, and collisions among subset
sums of the full 128-gon need a difference vector with at least 32 entries equal to `±2`. This is "Pascal's triangle at `r`" in the only
sense in which it is non-trivial: the rows of distinct subset sums are intact. It is what the attack half needs, and (★′) is its
level-256 instance for the ternary family. The safety half needs the opposite kind of statement, that no *new* zeros appear, and a new
zero is a collision of `D(E)` with the exact zero set, whose difference vector is `D(E)` itself and never ternary. Pascal certifies the
attack side and is silent on the safety side, as §3 predicts.

## 5. What this leaves, honestly

- The structural half is exact and finite: arcs and cosets are deaf, the pairing lemma classifies the exact zeros at a 2-power
  conductor, Laurent classifies them on every stratum, the fold halves arcs and conserves excess.
- The per-prime half is the degree-`(r − 1)` coefficient on each stratum with at least four singles, and on the pair-poor bulk. It is
  not reachable by heights at any level (§1), by any moment or Pascal identity (§3), or by any argument that uses the field only
  through its size (§0.2). It is reachable by enumeration only where the lattice is thin (move lattices, local statements).
- Of the open items of the joint note's §12.5, this note changes nothing. It explains, in three short exact statements, why each of the
  retired routes had to fail and at what degree the prime is hiding.
- Tests worth minutes: the Pascal functional against brute force at conductor 16 (exactness of `L`); the two-singles biquadratic per base
  at conductor 32 against Beukers–Smyth and Schwartz–Zippel (the factor three); `λ₁(𝔭_{256})` for the BLS12-381 scalar by BKZ (the next
  rung of the deafness table).

**The prize is not proved.**
