# The fold calculus: fundamental theorems of the radix-2 valuation technique

*A self-contained presentation of the technique built in `RADIX2_DFT_FRAMEWORK_20261009.md` (§§0–25) and
`SMOOTH_DOMAIN_TECHNIQUES_20261009.md` (§§0–28). Each theorem is given with its statement, its meaning, how it works, and what it is
about in the programme. Status tags as in `AGENTS.md`: `[P]` proved (classical theorems are marked so), `[T]` computed exactly with the
harness named, `[D]` reading, `[C]` conjecture. Nothing here closes an open link. **The prize is not proved.***

## 0. What the technique is about

A configuration of `N` points on the circle at horizon `2n` (`n = 2^M`), chiral (`k ≡ 1 mod 4`) and admissible (no two in one Klein
class), has a certificate `G = Φ_N(ζ^{k_1}, …, ζ^{k_N}) ∈ Z[i][ζ_{2n}]`. The core statement is that `G ≠ 0`, with its `2`-adic depth
bounded by the configuration's energy plus a constant, uniformly in `N` and the horizon. The technique treats the depth of `G` as the
output of a radix-2 fold network run on the configuration, and treats the fold as time. It has one object (the certificate as a
`2`-adic analytic function of one variable), one operation (the fold), one quantity (depth, read on a helix), and one coupling to the
prize prime (the budget). Its theorems say exactly what the fold does to depth, what it conserves, where accidents can and cannot hide,
and what the single remaining statement is.

## I. The fold theorem (the butterfly is the valuation) `[P]`

**Statement.** Run the radix-2 butterfly on the wound counts of `G` (its coordinates in the frequency basis). The minimum of the stage-`j`
outputs is the valuation of `G` truncated to multiples of `n/2^j`; a carry occurs at a stage exactly when the set of minimal bins is
invariant under the stage's shift; and `v(G) = n·c + min{k : #{e ∈ M : k ⊆ e} odd}`, with `c` the content of the wound counts, `M` the
set of frequencies whose reduced count is odd, and `k ⊆ e` bitwise inclusion.

**Meaning.** The `2`-adic valuation is not a global quantity to be estimated; it is computed stage by stage by the same even/odd split
that computes a DFT. Depth is a sum of digit-level decisions, and a carry is a resonance (two equal energies at one scale).

**How it works.** Multiplication by a chord `1 ± ζ^{n/2^j}` has valuation `n/2^j`; the fold at stage `j` is this multiplication on
half the frequencies and a sum on the other half; the truncation of the valuation at each stage follows from the ultrametric inequality
with equality off ties, and ties are exactly shift-invariant minimal sets. The closed form is Lucas's theorem applied to the Pascal
change of basis.

**What it is about.** It locates every accident at stage zero: the only input the butterfly cannot predict is the parity pattern `M`.

## II. The orthogonality theorem (the chord-product basis) `[P]`

**Statement.** `ζ^e = Σ_{k ⊆ e} t^{(k)}` with `t^{(k)} = ∏_{b ∈ k} (ζ^{2^b} − 1)` (the radix-2 binomial theorem). The change of basis is the
`0/1` Sierpinski matrix over `Z`; the coordinates are the fold sums `s_k = Σ_{e ⊇ k} c_e`; `v(t^{(k)}) = k`; and

`v(G) = min_k ( k + n·v_2(s_k) )`, exactly, with no interference between depths.

**Meaning.** There is a basis in which the `2`-adic norm is a maximum norm: the size of a sum is the size of its largest term. This is the
`2`-adic Parseval. Every accident is upstream of this basis, inside a fold sum over an up-set of frequencies.

**How it works.** The terms `s_k t^{(k)}` have valuations `k + n·v_2(s_k)` which are distinct modulo `n`, so the strong triangle
inequality is an equality. The Pascal (Taylor) basis `π^k` differs by a unitriangular matrix congruent to the identity modulo `2`, so
Kummer's carries in the Pascal matrix are an artefact of the Taylor basis.

**What it is about.** It separates the two kinds of accident: content accidents (the whole vector even, a frequency-level cancellation,
basis-free) and depth accidents (an even fold sum where the committee count predicts odd). It also gives the Jordan decomposition of
the transform: `DFT = (Vandermonde in the chords) × Sierpinski`, semisimple times unipotent, degenerate at `2` and at `p` respectively.

## III. The relation theorem (only the half turn) `[P]` classical (Rédei–de Bruijn–Schoenberg)

**Statement.** A vanishing integer combination of roots of unity of power-of-two order is an integer combination of antipodal pairs
`ζ^a + ζ^{a + n}`.

**Meaning.** At a power-of-two horizon the complete relation module of the frequencies is the half turn. There are no regular-polygon
relations, no exotic vanishing sums. `G = 0` means every wound count is zero, and every accident is an aliasing cancellation.

**How it works.** The prime cosets that generate vanishing sums at conductor `n` are indexed by the primes dividing `n`; here there is one
prime.

**What it is about.** It is the structural reason the problem is a pure radix-2 problem: the fold is the whole mechanism, and the duality
of §VI has a one-element kernel.

## IV. The helix theorem (depth is a helix of pitch `n`) `[P]`

**Statement.** `Q(ζ_{2n})` is totally ramified at `2` with Eisenstein uniformiser `π = ζ − 1` and `π^n = −2·(unit)`. Hence depth lives on a
helix over the circle `Z/n`: `v(G) = n·c + ord`, `c` the number of turns (content), `ord ∈ [0, n)` the angle; within one turn there is no
total accident, because the Sierpinski matrix is invertible modulo `2`.

**Meaning.** Going once around the depths is the same as acquiring one factor of `2`. Content is energy stored in whole turns; order is
the angle. An order larger than the horizon wraps into content: finite-level content is the universal content plus the wraps.

**How it works.** The Eisenstein relation identifies `π^n` with `2` up to a unit; the Pascal triangle rolled on this cylinder has Kummer's
carries as its height and the Frobenius rows tying frequency scale to depth scale; the wild deck group acts by shears.

**What it is about.** It is the geometry in which truncation to the horizon creates accidents: at infinite level each depth is its own
slope, at finite level turns can meet (see §VII).

## V. The energy theorem (energy is a torsion count) `[P]`

**Statement.** `v(ζ^m − 1) = 2^{v_2 m} = 1/|m|_2`, and this equals the number of roots of unity of `2`-power order dividing `m`, i.e. the
number of zeros of the chord `z^m − 1` in the open `2`-adic unit disc around `1`. The hole factor `z^{4k} + 1` (`k` odd) has exactly the
four primitive eighth roots of unity as its zeros there. The committee energy `E(S) = Σ_{a<b} 2^{v_2(k_a − k_b)} + 4|S|` is the number of
`2`-power torsion points killed by the committee's chord-and-hole product. Energy is Galois-invariant, conserved by the fold in level
units (`ζ^{2a} − ζ^{2b} = (ζ^a − ζ^b)(ζ^a + ζ^b)`, the virtual antipode) and doubled in absolute units at each tick.

**Meaning.** Pair energy is the inverse `2`-adic size of the beat frequency, a Coulomb law on the index circle; equivalently `2n·2^{−τ}` with
`τ` the ticks until the pair collides. The chiral class is an equipotential of the hole field (`v(ζ^{4k} + 1) = 4` for every chiral `k`).
The `5`-committee ground state is a `2`-adic Fekete problem.

**How it works.** A chord's zeros are roots of unity; those in the residue disc of `1` are exactly those of `2`-power order; odd-order
roots are units away from `1`.

**What it is about.** It turns the parity-law prediction `4N + n + E_min` into: one turn of universal content plus a count of torsion zeros.
It also gives the comparison with the archimedean energy (§XII).

## VI. The duality theorem (the fold is its own dual; Noether for the half turn) `[P]` classical

**Statement.** Under Pontryagin duality (circle of roots of unity against lattice of frequencies) the fold is self-dual: squaring on the
circle (Frobenius at `2`), doubling on the lattice (digit shift), composing to multiplication by `2`, one turn of the helix. Its kernel
on the circle is the half turn; its cokernel on the lattice is the parity of the index; duality exchanges them, so decimation in time
(subfield tower) and decimation in frequency (aliasing, quotient flag) are the two sides of one exact sequence. The deck transformation
`σ: ζ ↦ −ζ` generates the norm, and the norm conserves valuation in level units: `v_n(N G) = v_{2n}(G)`.

**Meaning.** Cooley–Tukey factors because the fold filters the group; the Pascal matrix modulo `2` is a tensor product of identical
butterflies without twiddles because the fold is a ring map in characteristic `2`; at `p` it is only a group map, so the fold there needs
a unit twiddle (the random combination of even and odd parts). The symmetry of the fold (the half turn) is what makes depth a
conserved quantity of the time evolution.

**What it is about.** It is the dictionary between the two inductions of the framework and the reason the two faces of the shift operator
(unipotent at `2`, semisimple at `p`) are one object.

## VII. The infinite-level theorem (one power series for all horizons) `[P]` via Mahler, Weierstrass, Strassmann, Kapranov

**Statement.** Fix compatible lifts `k ∈ Z_2^N` (a point of the dyadic solenoid). Then `F_k(T) = Φ_N((1 + T)^{k_1}, …, (1 + T)^{k_N})` is one
element of `Z_2[i][[T]]`, and the certificate at level `n` is its value at the level-`n` uniformiser, `G_n = F_k(ζ_{2n} − 1)`. Writing
`F_k = 2^μ·P·U` (Weierstrass), `μ` is the content, `λ = deg P` is the first odd Pascal coordinate and the number of zeros of `F_k` in the
open unit disc, and in level-`n` units `v(G_n) = μ n + Σ_α v(π_n − α)`. Consequently `v(G_n) = μ n + λ` exactly for every level large
enough that all zeros are deeper than the level's shell; an accident at level `n` is a zero on the level-`n` shell closer to the torsion
point than a generic shell point; and (Kapranov) an accident at level `n` requires the Newton polygon of `F_k` to contain a segment of
slope exactly `−1/n`.

**Meaning.** "Everything is fine at infinity" is a theorem: the valuation grows linearly in the level with slope the universal content.
"Accidents when truncated" is the wrapping of §IV: the level-`n` fold sums are the unwrapped coefficients summed along the turns, so a
finite-level accident is a cancellation between different turns of the helix, impossible at infinite level where each depth is its own
slope. The Iwasawa isomorphism `γ ↦ 1 + T` is the Pascal change of basis with a `2`-adic row index.

**How it works.** Mahler's binomial series makes `(1 + T)^a` a power series for any `2`-adic `a`; Weierstrass preparation and Strassmann's
theorem read content and order off the coefficients and count zeros; the fundamental theorem of tropical geometry places the zeros'
valuations at the corners of the Newton polygon.

**What it is about.** It is the object on which the uniform statement must be proved: the certificate hypersurface meets the
one-parameter subtorus through the configuration at a `2`-power torsion point only in the ways admissibility excludes.

## VIII. The parity theorem (the ground state decides unless it is doubly degenerate) `[P]` given the committee expansion (`[T]`, framework §15)

**Statement.** `G` is a signed sum over five-point committees of chord-and-hole products times units, in `2`-adic size
`Σ_S ± 2^{E(S)/n}·(unit)`. Its valuation is the ground-state energy `E_min` plus one turn of universal content whenever the number of
cheapest committees is odd; otherwise it is the first odd level above. Modulo `2` the fermionic signs vanish and the chords become
Vandermonde differences.

**Meaning.** The certificate is a fermionic partition function; depth is the ground-state energy; an accident is an even-fold
degenerate ground state whose signs cancel. Degeneracy forced by symmetry (Galois multiplets, since energy is Galois-invariant) is
distinguished from accidental degeneracy (ties not related by the level turn).

**How it works.** §II: the leading unit of each committee sits at depth `E(S)`; the sum of the leading units at `E_min` is odd exactly when
the count is odd.

**What it is about.** It is the mechanism of the excess: the excess bound says the degeneracy cannot propagate beyond one carry.

## IX. The fold-trace theorem (the certificate is the approximation channel of the last fold) `[P]` identity / `[T]` harness `o026gs`

**Statement.** With `Q_1, Q_2` the Pell coordinates (odd degree in the real coordinates `η_i = x_i + 1/x_i`, hence odd frequencies),
`Q_j = ζ q_j`, and `σ` the half turn one rung down (the restriction of the quarter turn `τ`):

`G = ζ_n^{1 + n/4} · N_σ(q_1) · Tr_σ( Q_2/Q_1 + (N − 1) )`,

and the anti-certificate `Q_2 τQ_1 − τQ_2 Q_1` is the odd channel of the same element. Exactly, `τη = iη − 2i/x`, so the quarter turn is the
scalar `i` on real coordinates to relative depth `n − 2`, and the charge is the degree modulo `4`. Measured: the quarter turn moves each
Pell coordinate by exactly half a turn; the two translates tie and the shallower channel sits exactly one turn above the tie; the
certificate is typically but not always the deeper channel (named seven-point exceptions at levels `64` and `128`).

**Meaning.** The certificate is a fold applied to the Pell product: its even channel. `G` is quarter-turn odd, lives two rungs down, its
valuation is a multiple of four, the trace's factor `2` is the universal turn of content, and `v(G) = 2 v(Q_1) + v(Tr)`: norm plus trace,
the two trading against each other.

**How it works.** Pell parity fixes the degree parity of the coordinates; the quarter turn squares to the sign; the definition is then
the polarisation identity `Q_2 τQ_1 + τQ_2 Q_1 = N(q_1)·(r + σr)` up to the root of unity.

**What it is about.** It restates the core: the shifted Pell ratio of an admissible configuration is never exactly odd under the last fold;
the excess bound is a lower bound on its even channel (or, in the exceptional regime, an upper bound on `v(Q_1) + v(Q_2)`). It is the
exact form in which the renormalisation step should repeat one rung down.

## X. The budget theorem (the only coupling to the prize prime) `[P]` classical (product formula, Minkowski)

**Statement.** The norm of `G` is the product of its snapshots over the `n` sampling phases (the twins) and equals `2^{v(G)}` times an
odd integer; a snapshot vanishing modulo `p` at a phase contributes a factor `p` to the odd part; so the number of vanishing phases is
at most the leftover budget (archimedean size to the `n`, divided by the depth's power of two, in units of `log p`).

**Meaning.** Depth is spent at `2`, the remainder is available at `p`, the archimedean size is the total. The `2`-adic structure (a flag,
unipotent Galois) and the `p`-adic structure (`n` hyperplanes, semisimple Galois) cut transversally and in proportion `1/p`; they are
coupled by nothing else. Frobenius at `2` is the fold and is time; Frobenius at `p` is the identity, a frozen snapshot; the prime splits
completely exactly up to its own helix depth `v_2(p − 1)`, which caps the horizon.

**What it is about.** It is how the deterministic half (depth) feeds the statistical half (which hyperplanes), and it is the shape of a
proximity gap: accidents created by truncation to the two budgets are rare in proportion to leftover budget over field size.

## XI. The snapshot theorem (sampling) `[P]` classical (Nyquist–Shannon, Poisson)

**Statement.** Sampling the configuration's wave (a trigonometric polynomial with the points as frequencies) at `2n` equally spaced
points aliases frequencies above the horizon onto frequencies below it; the sampled coefficients are the Poisson sums along the fibres
twisted by the half-turn sign, which are the wound counts. The field is the second budget: each sample is a residue, the field size the
number of distinguishable amplitudes, the twins the sampling phase.

**Meaning.** The fold is aliasing. Two budgets give two kinds of accident: frequency collisions under the fold (`2`-adic) and two distinct
smooth values indistinguishable modulo `p` (hyperplane coincidences). Over a finite field this is Reed–Solomon coding.

**What it is about.** It places the prize parameters: field (quantisation and phases), domain size (sampling budget and length of fold
time), rate (band limit), proximity (corrupted fraction), folding factor and rounds (radix and ticks), challenge (unit twiddle at `p`),
repetitions and list size (confidence and multiplicity).

## XII. The subtorus theorem (toric and arithmetic) `[P]` classical (Kushnirenko–Bernstein, Laurent) / `[C]` identification

**Statement.** Restricting `Φ_N` to the one-parameter subtorus `z ↦ (z^{k_i})` projects its Newton polytope along `k`; the exponents of
the restriction are the windings; the total number of zeros in the torus is the lattice width of the polytope in direction `k`, which for
the chord product is the archimedean pair energy `Σ |k_a − k_b|`, while the count in the residue disc of `1` is the `2`-adic energy (§V).
Laurent's theorem organises the torsion points of the certificate hypersurface into finitely many torsion cosets of subtori.

**Meaning.** The zeros of the certificate function are partitioned by residue disc and the local counts sum to the Kushnirenko total;
the needed statement is a discrepancy bound for one disc. The accident configurations come in families (the anomaly families); the
core says these are exactly the excluded ones, uniformly in `N`.

**What it is about.** It names the classical theorem the core statement refines (Laurent, uniformly in the dimension) and shows that
counting alone cannot work: the archimedean energy is the right order of magnitude but the wrong quantity.

## XIII. The missing theorem (the excess bound), stated in the technique's language `[C]`

All of the following are the same statement, (R′), with `c` an absolute constant and everything uniform in `N` and the horizon:
- the order `λ` of the Iwasawa element `F_k` is at most the torsion-zero count of the cheapest committee plus `c`;
- the odd-winding multiset of `Φ_N` at `k` is unbalanced modulo `2^i` as soon as `2^i` exceeds that count plus `c` (equivalently, the
  multiplicity of the root `1` of the sparse polynomial `Φ̄(z^{k_1}, …, z^{k_N}) ∈ F_2[z]` is at most that count plus `c`);
- cancellation between turns of the helix never exceeds one carry;
- the even channel of the Pell product under the last fold has depth at most `v(Q_1 Q_2) + n + E + 4N − v(Q_1 Q_2) + c` (and in the
  exceptional regime `v(Q_1) + v(Q_2)` is bounded by the energy plus `c`);
- a tie at one generation is resolved by the jets of the previous generation within one carry (framework §20).
The technique has reduced the problem to this one statement and shown where it cannot be attacked by counting (§XII), where it lives
(§VII, §IX), and which classical theorems have its shape (Ferrero–Washington for the content, one-variable Lang–Laurent for the order).

`[X]` (2026-10-11, recorded from the framework note's §178 addendum): an absolute constant `c` is refuted. The excess grows linearly in the
level: dilation towers reach `3n/4 − 8` at `256` (mod-fold note M5), and the maxima are `2n − 16` at `64` and `n + 16` at `128` (framework
§§121, 131). The statement the chain can reach has the shape `excess ≤ αn + c` (framework §108, §166, §178).

## XIII-bis. The missing theorem in words, using the smooth-domain properties `[C]`

**The setting in the smooth domain.** A configuration is given at every horizon at once: points on the circle with compatible angles under
the squaring map (a point of the solenoid), chiral, admissible at some horizon and therefore at every finer one. Its certificate is a
single analytic function of one variable, the position on the circle measured from the collapse point, the one place where every
torsion point of power-of-two order falls together. The cheapest five-point committee of the configuration has an energy: the number of
torsion points met by its chords and holes.

**The theorem.** *The certificate function of an admissible configuration vanishes near the collapse point exactly as often as the cheapest
committee meets torsion, up to a bounded number of extra zeros, and never at a torsion point itself.*

**The same theorem in time.** *As the horizon is refined tick by tick, the depth of the certificate grows by exactly the universal content
per tick once the configuration is resolved; at the configuration's own horizon it exceeds the ground-state energy by at most one carry.*

**The same theorem as a symmetry statement.** *A cancellation in the certificate that survives a full turn of depth would make the
configuration symmetric under the level turn; admissibility is the absence of that symmetry; so no cancellation survives a full turn.*

**Which smooth-domain properties the statement uses, and for what.**
- *Compatibility across horizons* (the solenoid): one function serves all horizons, so "accident" means a zero of a fixed analytic
  function on a shell, not a coincidence at one level (§VII).
- *Linearity at infinity* (Weierstrass): the depth is linear in the level once all zeros are deep, so the only question is the count of
  zeros near the collapse point (§VII).
- *Energy as a torsion count* (§V): the ground state is a number of torsion points, not an estimate; the theorem compares two counts.
- *Normality of the fold* (Frobenius is a ring map in characteristic two, §VI): the parity structure is a tensor product of identical
  butterflies, so a tie at one scale is resolved one chord deeper by the same rule at every scale; there is no special scale.
- *Conservation* (Noether for the half turn, §VI): depth is carried through time without loss until a collision, so the excess is created
  only at collisions, and collisions are resolved by the merge law within one turn.
- *The single relation* (§III): the only way two frequencies can cancel is antipodally, so the only coincidence available to the
  certificate is the level turn itself.
- *The torsion gap* (no root of unity is closer to `1` than one turn, with equality only for the half turn): an element that agrees with
  its own rotation beyond one turn is equal to it. This is why the constant is one carry: approximate symmetry beyond a turn is exact
  symmetry, and exact symmetry is excluded.

**The constant** `[X]` corrected 2026-10-10: not exactly one carry. The interim census at conductor `256` (toolkit §40) shows seven-point
configurations with excess `144 = n + 16` over the energy prediction, so the bound reads *one turn plus a constant*, `c ≥ 16` at that
conductor; the one-turn bound proved in framework §49 is over the tie `w + n`, not over the energy. Original text: One carry, i.e. one turn
of the depth helix, i.e. the torsion gap. The census at level `32` (§19 of the framework) shows
the excess reaching half a turn for every seven-point configuration; the theorem says it never reaches a full one.

**What is proved of it.** The identities (§§I, II, IV, V, VI, IX), the linear growth at infinity (§VII), the parity case (§VIII), the
single-tie resolution within one carry (framework §20), the exact-copy cascade for antipodal collisions (toolkit §20), and the census
rigidity at the two smallest horizons (§19). **What is not.** That ties do not stack across generations beyond one carry, equivalently
the forbidden-rotation hypothesis (toolkit §21): roots of the merge polynomial stay a bounded distance from roots of unity. **The prize
is not proved.**

## XIV. How the technique is used, step by step

1. Write the configuration with compatible lifts as a point of the solenoid; form the Iwasawa element `F_k` (§VII).
2. Fold: compute the fold sums (Sierpinski) or, equivalently, the Newton polygon of `F_k` in the shifted variable (§II, §VII).
3. Read the depth as a point on the helix: turns from the content, angle from the first odd fold sum (§I, §IV).
4. Compare with the ground state: the torsion-zero count of the cheapest committee plus one turn (§V, §VIII); the difference is the excess.
5. Truncate to the horizon: evaluate at the level-`n` uniformiser; wraps convert order beyond the horizon into content (§IV, §VII).
6. Snapshot at the prize prime: the vanishing phases are bounded by the leftover budget (§X, §XI).

## XV. Glossary: committee, cheapest committee, energy, tie, excess

- **Committee.** A five-point subset `S` of the configuration. The certificate is a signed sum over committees (the committee expansion,
  framework §15: Pfaffian / Schur-`P` structure, sign `(−1)^{Σs}`), each term a product of the chords and hole factors of `S` times a unit and a
  complementary factor. Five is the first nondegenerate odd size: for three points `Q_2 = −2Q_1` and the certificate vanishes identically
  (framework §36); the Pell parity forces odd sizes; the staircase `(4, 3, 2, 1)` has ten cells, the ten pairs of five points. For `N = 5` the
  certificate *is* its single committee and the five-point lemma `v(G) = 4N + n + E(S)` is exact. The two Pell coordinates are themselves
  committee sums of sizes two and four (framework §36), and the five-point committees of the certificate arise from their products.
- **Energy (cost) of a committee.** `E(S) = Σ_{a<b ∈ S} 2^{v_2(k_a − k_b)} + 4·|S|`: the sum over its ten pairs of the inverse `2`-adic distance of
  the two exponents (how early the binary expansions of `k_a` and `k_b` separate: a pair agreeing to `j` binary digits costs `2^j`), plus one
  digit per hole per point. It is the `2`-adic depth of the committee's term, the number of torsion zeros its chords and holes kill
  (framework §22), and the binary sum of single digits with carries (§31). Cheap means shallow, hence dominant: a committee of energy `E`
  has `2`-adic size `2^{−E/n}`; the sum is a partition function dominated by its ground state.
- **Cheapest committee.** The committee of least energy, the ground state: the five points that are most spread in the tree, separating
  earliest in their binary digits (a `2`-adic Fekete problem). For five chiral points the floor is `E = 64 + 20` at every horizon `≥ 32`,
  because chirality leaves two classes modulo `8` and five points in two classes force four same-class pairs (framework §19 census: the
  level-`32` five-point depths are `116, 124, 132` = `32 + 20 + {64, 72, 80}`).
- **Parity law.** `v(G) = n + E_min` plus the hole term when the number of cheapest committees is odd (their leading units sum to a unit);
  the one turn `n` is the trace's factor two (framework §25). In automaton words (§45): the leading pair does not carry.
- **Tie, degeneracy, accident.** An even number of cheapest committees: their leading terms cancel and the depth moves to the first odd
  level above. Forced ties come from symmetry (Galois multiplets of committees of equal energy: energy is Galois-invariant); accidental
  ties from committees not related by the symmetry. At level `32` every seven-point configuration has an even number of cheapest
  committees (framework §19), so its excess is always half a turn.
- **Excess.** `v(G) − (4N + n + E_min)`: how far the depth exceeds the ground-state prediction; always a multiple of four (framework §25); zero
  when the parity law applies; bounded by one carry is the open statement (R′) (§XIII). The census at conductor `256` (toolkit §32) measures
  it exhaustively for five points and by sampling for seven.
- **Expensive committee.** Any committee of energy above the minimum: deep, negligible in the sum unless the cheaper ones cancel; it
  decides the depth only after a tie, at the first level above `E_min` where an odd number of committees sit, with the staircase corrections
  of framework §32.

## XVI. The committee theorem (the Pascal structure of the certificate) `[T]` harness `o026gx` / `[D]` mechanism / `[C]` as a theorem

**Statement.** The certificate of `N` points is, to more than one turn below its energy floor, the sum over its five-point committees `S` of
the five-point certificate of `S` times the spectator weight `∏_{k∉S}(x_k^{−2} − x_k²)`. Each term has depth exactly `4N + n + E(S)`. Hence the
excess of the certificate over the energy floor is the cancellation in a finite sum of terms of known depth, and a tier of committees of equal
energy with an odd number of members never cancels (residue field `F_2`), so an odd cheapest tier gives excess zero.

**Meaning.** Energy is defined through committees of five (§XV) because the certificate *is* a sum over committees of five: the Pell
coordinates are power series in the turn whose coefficients are symmetric forms of decreasing degree, the leading ones multilinear in the
spectators, and the certificate's leading form is bilinear in a pair-expansion and a four-set-expansion, grouping into five-point unions.
Spectators enter through the imaginary coordinate of their folded point, depth four each, which is the `4N` of the floor. The theorem turns
"the certificate of a configuration" into "a sum of certificates of its committees", the way the DFT turns a transform of `n` points into
transforms of halves (§I): it is the fold acting on committees.

**How it works.** Group committees by energy into tiers. Odd tiers are exact. Even tiers cancel and pass a residue down the energy ladder,
where it may meet and cancel a later tier. The excess is the result of the descent. Multiplicities of sub-committees are binomial
coefficients read modulo `2`: the Pascal/Sierpinski structure (§II) on committees, with the tier law as Lucas's theorem.

**What it is about.** It splits the missing theorem (§XIII) into four pieces: (A) the expansion with its remainder bound, algebraic;
(B) the five-point lemma, the base case; (C) parity, immediate; (D) the even-tier descent bound, the whole remaining difficulty, now a finite
statement about leading units of five-point certificates. The square-class dichotomy (framework §§49, 57) is (D) read on two vectors.

The prize is not proved.

## XVII. The even/odd split of Pascal's triangle, placed in the plane `[P]` identities / `[T]` harness `o026qu` / `[D]` reading

*The user asked to study the split between evens and odds on Pascal's triangle as part of the fold calculus, to position it in Euclidean
geometry, and to express the binomial distribution on the plane. Two different splits are meant by "even and odd", and both are folds.*

**The value split: Lucas and Kummer are the ruler, and height is fold-time** `[P]`. `C(n, j)` is odd iff the bits of `j` sit among the bits
of `n`, and `v₂ C(n, j)` is the number of carries in `j + (n − j)`. At a level `n = 2^m` this is the ruler of the binary subdivision of the
segment `[0, n]`: **`v₂ C(n, j) = m − v₂(j)`**, the tick at the midpoint has height `1`, the quarter points `2`, the atoms `m`. And `m − v₂(j)`
is the number of folds `j ↦ 2j (mod n)` until the position lands on the top vertex: **the 2-adic height of an entry is the fold-time of its
position**. This is the carry-free/carry dichotomy of the framework (§§209, 210) read on one row: the only odd entries of a level's row are
its two ends (`(1 + T)^n ≡ 1 + T^n`, the square wave with one period), and everything between is heat, i.e. carries, with the half turn the
shallowest.

**Sierpinski is the fold** `[P]`. Row `2n` is row `n` in `T²` modulo `2` (Frobenius), so the odd entries of the triangle are a set invariant
under the dilation `(n, j) ↦ (2n, 2j)`: the Sierpinski gasket drawn in the Euclidean plane with row `n` at height `n` and `j` as abscissa. Its
three-copy law is Pascal's recursion with Lucas: for `n < 2^m`, `C(n + 2^m, j) ≡ C(n, j) + C(n, j − 2^m)`, so the odd set of the first
`2^{m+1}` rows is three translates of the odd set of the first `2^m` rows (dimension `log 3 / log 2`); the number of odd entries in row `n` is
`2^{s(n)}`, `s` the digit sum, rows `2^m − 1` are all odd and rows `2^m` are two ones. In the framework this is the §21 Sierpinski matrix and
the tier law of §XVI; the fold acting on rows is the self-similarity of the gasket.

**The position split: a hyperbolic rotation whose doubling is the fold** `[P]`. Let `E_n`, `O_n` be the even- and odd-degree parts of
`(1 + x)^n`. Then `E_n + O_n = (1 + x)^n` and `E_n − O_n = (1 − x)^n` are the **chords from the point `x` to the two poles `−1` and `+1`**,
`E_n² − O_n² = (1 − x²)^n` is a Pell identity, and the fold `n ↦ 2n` is the doubling `E_{2n} = E_n² + O_n²`, `O_{2n} = 2E_nO_n`: the ratio
`t = O/E` obeys `t_{2n} = 2t/(1 + t²) = tanh(2 artanh t)`, the Einstein sum of the peer note's B3. So the even/odd split of a binomial row is
a hyperbolic rotation, cosine channel and sine channel, and the fold is its angle doubling, the fold-plane doubling `ρ ↦ ρ²` of framework
§211 on Pascal's rows. Modulo `2` the two chords coincide, `(1 − x)^n ≡ (1 + x)^n`: the poles merge, the sign is lost, and the plane is a
line. This is the exact sense in which the fold-plane coordinate is a sign (the pole) plus digits.

**The binomial distribution on the Euclidean plane** `[P]` / `[T]`. Three placements, one object.
- *Galton board.* Row `n` at height `n`, entry `j` at abscissa `j − n/2`: the random walk, whose limit is the Gaussian of variance `n/4`
  (de Moivre–Laplace; at `n = 256` the two differ by `5·10⁻⁵` pointwise). This is the heat kernel; its 2-adic digits are the carries above.
- *A chord to a pole, raised to the `n`-th power.* At a vertex `x = e^{iθ}` of the circle the whole row is one vector,
  **`(1 + x)^n = (2 cos(θ/2))^n · e^{inθ/2}`**: its length is the chord from `x` to `−1` to the `n`-th power, its direction is `n` half-angles.
  The two chords `|1 ± x| = 2cos(θ/2), 2sin(θ/2)` have ratio `tan(θ/2)`, the stereographic coordinate. The DFT of the binomial row is
  therefore `cos^n` of the half angle, which is the Fourier transform of the heat kernel: Fourier's heat and Pascal's carries are the same
  Gaussian seen from the circle and from the 2-adic tree.
- *In the expansion unit.* In the level's unit `π = x − 1` the row is the vertex itself, `(1 + π)^n = x^n`, equal to `−1` at the odd
  vertices of the `2n`-gon: the sampling polynomial of framework §215 is Pascal's row of the level written in the unit of the level, and
  its Newton polygon is the Eisenstein segment from `(0, 1)` to `(n, 0)` with the ruler above it, the points `(j, m − v₂(j))`, layer `h` first
  at position `n/2^h`, the half turn at `3n/2` first. The accident ladder of §215 is the ruler.

**Reading** `[D]`. Pascal's triangle enters the certificate twice: through its columns (the series' coefficients are binomial moments of
the wound counts, framework §210) and through the level's own row (the sampling polynomial). The value split says where the mod-2
skeleton is (the ends) and how deep the heat is at every position (the ruler, fold-time); the position split says that the sine and cosine
channels of the fold plane are the chords to the two poles and that the fold is their hyperbolic doubling, with the sign the first thing
the modulus `2` forgets. Placed in the plane, the same row is a Gaussian on the line, a gasket on the triangle, and a chord-power on the
circle; the fold is the dilation of the gasket, the doubling of the chord's angle, and the convolution square of the Gaussian. Nothing here
is new as mathematics; what is new is the placement in the calculus: height = fold-time, and the sampling ruler = the level's row.
The prize is not proved.


## XVIII. Sign as sine, orbits and their symmetries, the Jensen shells `[P]` identities / `[T]` harness `o026qv` / `[D]` reading

*The user asked to see the 2-adic sign as a sine that smooths as the modulus grows, to say what orbits are and what their symmetries are,
and compared the shells of sampling points to a Dyson sphere. This section places the three pictures in the calculus.*

**Sign as sine: the Galois filtration** `[P]`. Two sampling conjugates differ by `v(ζ^u − ζ) = 2^{v₂(u − 1)}` level units. So modulo `π²`
only `u mod 4` is visible, the mirror bit; modulo `π⁴` the group modulo `8`; and the whole group `(Z/2n)^×` only at one turn. Raising the
modulus reveals the sinusoid one harmonic per doubling of the depth, and past one turn no new symmetry appears, only turns (the regime of
the 2-adic exponential). Classically the same statement is the Fourier series of the square wave, `sign(sin t) = (4/π) Σ_{u odd} sin(ut)/u`:
the sign is the sine summed over its Galois orbit, and the sine is the sign with the orbit collapsed to one representative. The ruler of
§XVII (`v₂ C(n, j) = m − v₂(j)`) is the same filtration read on positions.

**The sine channel, with a correction** `[P]`. The sine coordinate `y_k = ζ^k − ζ^{−k}` is `−kπ²(1 + O(π))` for every odd `k`: depth
exactly `2`, leading unit `1`, no sign at the top. Its mirror image is exact, `y_{−k} = −y_k`, and `v(y_k − y_{−k}) = n + 2`: **the sign of
the sine, which is the chirality, is a full turn deep.** In conversation the chirality had been called the first digit of the sine; it is the
last digit of its first turn. It is the first digit of the *point*: `v(ζ^k − ζ^{k'}) = 2` exactly when `k ≢ k' (mod 4)`. The sine is also
invariant under `k ↦ −k − n` (`sin(π − t) = sin t`), and for all other pairs the sine filtration is
`v(y_k − y_{k'}) = 2^{v₂(k − k')} + 2^{v₂(k + k' + n)}`. So in the real picture the sign is the first thing one sees and 2-adically it is
the last, which is why the fold plane is "a sign plus digits" with the digits in front (§XVII).

**Orbits** `[P]` / `[T]`. Three kinds act on a configuration.
- *Galois orbits*: `u ∈ (Z/2n)^×` by `k ↦ uk` (bin `1 ↦` bin `u` of the DFT). Valuation is invariant, so depth, excess and accident are class
  functions; every odd bin has the same depth. Chirality-preserving conjugations are `u ≡ 1 (mod 4)`, cyclic of order `n/2`; `u = −1` is the
  mirror and swaps the chirality classes unless combined with a translation by `2 mod 4`.
- *Fold orbits* (time): `x, x², …, −1, 1`, the chain. Galois and fold commute, so the chain of an orbit is the orbit of the chain.
- *Lift orbits* (signs): `(Z/2)^N` by `k ↦ k + n`, the edge choices of framework §214, erased by one fold: the aliasing of the next horizon.
The full symmetry group of the vertex set is the affine group `k ↦ uk + c`. For the §110 set `{1, 5, 9, 17, 33, 37, 49}` at `64`: `32` images under
the chiral Galois group (trivial stabiliser), `64` under the chirality-preserving dihedral group, `256` under the chiral affine group
(stabiliser of order `4`), all of the same depth. **Fold-symmetric configurations are the attacks**: a set invariant under the fold up to
Galois is a union of cosets of a 2-power subgroup, the condensate comb of framework §§206–207 and the KKH coset families; the exact zeros
(two antipodal pairs, §116) are the Nyquist-invariant sets. Everything without fold symmetry dies along the chain. `[D]` for the last sentence.

**The Jensen shells (the Dyson sphere)** `[P]` / `[D]`. The singularity `x = 1` is the star, its own order `j_min` the luminosity, the carries
its radiation. The shells are the circles `|π| = |π_n|`, one per level, nested dyadically, contracting toward the star as time (the fold)
runs; the outermost shell is the boundary of the residue disc, the infinite level, where everything is enclosed and the flux is `j₀`. The
collectors on a shell are the `2n` sampling conjugates, the Galois orbit, and they all read the same flux. The dust is the zeros of the series:
chord zeros at dyadic radii and the configuration-dependent clusters at radii such as `80, 88, 96`. The flux through a shell counts the dust
inside fully and the dust outside by its valuation, `v(π_n − a) = min(1, v(a))` off the shell: this is the ultrametric Jensen formula, framework
§§200 and 215. A grain exactly on a shell next to a collector is an accident, read by its binary closeness, and only dust at dyadic radii can
ever sit on a shell; the rest crosses between shells as the losses of a fold. Where the picture stops: outside dust contributes a fraction, and
the shell is a tree, so "next to a collector" means shared digits, not angular proximity. The prize is not proved.

## XIX. The prize proof seen in the calculus and in Euclidean geometry `[D]` placement of banked links / `[C]` the open ones

*The user asked to see the prize proof in terms of the fold calculus and of Euclidean geometry. This is the chain of `PRIZE_GRAPH.md` and
`THE_COMPLETE_CHAIN.md` told in the two languages, with each link's status; no link changes status here.*

**The statement.** The smooth domain is a regular `2n`-gon inside the prize field; an attack is a line in word space, the pencil
`ϱ₀ + γϱ₁`; a bad challenge is where the line meets the code, which forces an error set `S` of vertices on which the pencil agrees with a
codeword; the certificate of `S` is the polynomial in those vertices whose vanishing modulo `p` says so. Two-sided at `ε* = 2^{−128}`: an attack
half (enough vanishing certificates just above the answer point `δ* = 1 − ρ − a*/n`) and a safety half (few below it).

**The attack half.** The configurations with vanishing certificates at the prize prime are the fold-symmetric ones: unions of cosets of
2-power subgroups, polygons inscribed in the polygon (the KKH families, the condensate comb). The rung `a* = 2^{s*} + 1` is pinned for two-term
lines and the periodic side is closed (O026 §§115–116); the count at `8193` rests on (★′), an 84-dimensional lattice statement that is generic
but uncertified (§157). `[T]` / `[C]`.

**The safety half in the calculus.**
1. *Certificate = cosine of the fold plane.* The two Pell vectors of the configuration (the cosine and sine channels, the chords to the two
   poles of §XVII) make an angle; the certificate is their inner product, the anti-certificate their determinant, the Pythagorean identity ties
   them (framework §§47, 211). Vanishing is a right angle. `[P]`
2. *Jensen shells.* The certificate along its ray is one series with fixed zeros; the depth at level `n` is the flux through the shell of that
   level; at infinity it is the Weierstrass degree `j₀ = 4N + a + b` with the Gram-radii closed form (§§200, 208, 215, §XVIII). `[P]`
3. *The floor.* The mod-2 skeleton is exact for every odd `N`, a sum over ordered 4-tuples, a Vandermonde on chiral sets (§204); the floor is
   the energy of the cheapest five-point committee (§XVI). `[P]`
4. *The fold conserves.* Off accidents the depth is Frobenius-stable along the chain; the fold shifts the binary point and loses only through
   dust between two shells (§§209, 213). `[P]` off ties.
5. *Three residuals, each one digit.* **(O)**, octave transfer: no zeros between a collision-free configuration's shell and its fold's; proved
   off the polygon's kinks, open at them. **(W\*)**, the half turn: a horizon zero never comes within `3/2` of a collector, i.e. the slope-`1/n`
   factor of the series never imitates the sampling square wave `(1 + T)^n + 1` modulo `4` through its first carry (§215); on the one shape
   that attains the bound it is the octagon with one edge from each square, the single at the midpoint and the third square through the
   chiral neighbour (§214); `[T]` at `64` and `128`, not proved. **(D)**, the even-tier descent: how far the residue of two cancelling committees
   of equal energy descends, reduced to the square-class dichotomy on two vectors (§49). `[C]`
6. *From depth to the prize.* A certificate of bounded 2-adic depth and bounded archimedean size vanishes at few primes; the product formula
   over all places turns the per-configuration bound and the census of configurations into the bad fraction, the budget comparison of the
   scoreboard (`2^{124.5}` against `2^{126.86}` at `8193`, with (IB′) open). `[T]` / `[C]`

**The same chain in Euclidean geometry.** A configuration is a set of vertices of a regular polygon; its chords are distances, and the dyadic
depth of a chord is the number of angle doublings its two vertices survive before coinciding. The fold is one operator: the Chebyshev map on
the cosine line, the doubling of the fold-plane angle, the dilation of the Sierpinski gasket, the convolution square of the Gaussian. Danger is
a right angle in the fold plane. The known exact right angles are antipodal pairs (§116); squares (quarter-turn pairs) are right angles one fold
later, so seeds die two folds after birth. The whole open content is one question: **how close to a right angle a configuration can be without
being one, measured in binary digits, and whether the fold can ever sharpen that closeness.** (O) says the fold never sharpens it, (W\*) says the
sharpest it can be born is half a turn past its carry-free value, (D) says cancellation between committees cannot fake it. At infinity the angle
is known exactly; the prize is its sampling at one shell.

**Not in this chain.** The list side's (K1) middle layer (the exchange lemma), the general-line bridge (weighted Lam–Leung), and the bookkeeping
items O5, O6. The prize is not proved.


## XX. The mod induction is a Taylor expansion along the conjugate field `[P]` identities / `[T]` harness `o026rd` / `[D]` reading

*The three inductions of the calculus (mod, lift, harmonic) in the vectors of the fold plane.*

**The vectors.** For a point `x` of the circle: the cosine vector `η = x + x̄` (twice the real part), the sine vector `y = x − x̄` (twice `i`
times the imaginary part), the fold vectors `η′ = η² − 2`, `y′ = ηy` (the double-angle formulas), on the Pell hyperbola `η² − y² = 4`
(Pythagoras). Two trivial identities carry the section:

**`y = η − 2x̄`** (sine = cosine minus one turn times the conjugate point) and **`η′ = η² − 2`** (the cosine's Frobenius defect is exactly
`−2`, one turn, constant: the simplest case of §222's `δ = −2e₂`, the cloud `{x, x̄}` having one pair with bisector product `1`).

**The plane in two turns** `[P]`. Modulo `2` sine equals cosine: the plane is its diagonal (§XVII). Modulo `4` the difference is the conjugate
point, which is the whole point: the plane is the two Witt coordinates `(η, x̄)` and is exhausted in two turns, §216's "nothing new past two
turns". The fold is Frobenius on both coordinates with the one constant carry `−2` on the cosine.

**The certificate** `[P]` / `[T]` (claims 2–5). The certificate is bilinear in the cosine-channel Pell coordinates `q` and the sine-channel ones
`m`, and `m` is `q` with every `η_a` replaced by `η_a − 2x̄_a`, up to the sign term of the sine recursion. On the orbit and on random sets:
`m ≡ q (mod 2)`; `(m − q)/2 ≡ −Σ_a x̄_a ∂q/∂η_a (mod 2)`; `m₁ ≡ q₁(η − 2x̄) (mod 4)` exactly, the sign term first appearing modulo `8`. Hence
**`Ψ̄ = q̄₂D₁ + q̄₁D₂ = Σ_a x_a^{−1}∂(q̄₁q̄₂)/∂η_a`**: §204's closed form is the first-order Taylor term of the Pell product along the conjugate
field `Σ_a x̄_a ∂/∂η_a`, and the `h`-th Witt coordinate of the certificate is the `h`-th order term along that field with the sign-term
corrections, one turn per order.

**One mechanism** `[D]`. A turn is a derivative along an explicit field: mod = derivative along the conjugate field (this section); lift =
derivative along the Euler field of the lifted points, one harmonic per order (§218); harmonic = derivative along the splitting field at a
birth (§221); fold = Frobenius with a constant carry (§222). The regularity the prize needs (§221's Bernstein inequality, §222's half turn at
the tie) is therefore one question about one object: how fast the derivatives of the Pell product `q₁q₂`, a symmetric polynomial in the
cosines, can lose depth along these three fields. Euclidean sentence: the certificate is the discrepancy between reading the configuration
through its cosines and through its sines; that discrepancy is one turn times the conjugate points; every deeper digit is a higher derivative
of the same polynomial. The prize is not proved.


## XXI. The Pell coordinates are the vanishing polynomial at the octagon's vertices `[P]` identities / `[T]` harness `o026re` / `[D]` reading

*Why the octagon keeps appearing, and the certificate as chords from four fixed vertices.*

**The identity** `[P]` (claim 1). The Pell recursion of the cosine channel is multiplication by `J − η_i` with `J² = 2 = (2cos 45°)²`, so the
Pell product of a configuration is its cosine-vanishing-polynomial `Π(X − η_i)` at `X = √2 = η(ζ₈)`. Since `√2 − η(x) = −x^{−1}(x − ζ₈)(x − ζ₈^{−1})`,

**`b + a√2 = (−1)^N e_N^{−1}·V_S(ζ₈)·V_S(ζ₈⁷)`, and in the sine channel (`J′² = −2`, `√−2 = y(ζ₈)`) `b′ + a′√−2 = (−1)^N e_N^{−1}·V_S(ζ₈)·V_S(ζ₈³)`,**

with `V_S(X) = Π(X − x_i)` the configuration's vanishing polynomial and `ζ₈, ζ₈³, ζ₈⁵, ζ₈⁷` the odd vertices of the octagon. The identities hold
at the sampling point, in `Z[ζ_{2n}]`, where `η(i) = 0`; on the ray `η₈² = 2 + η(i)` and they fail, a pitfall. Checked on the orbit, six random
sets at `64` and two at `128`.

**The Witt reading** `[P]` (claim 2). `V_η(J) = A + BJ` with `A` the even and `B` the odd part of `V_η` at `X = J`, applied to the initial vector
`(0, 1)`: `a = (−1)^{N−1}Σ_j 2^j e_{N−1−2j}(η)`, `b = (−1)^N Σ_j 2^j e_{N−2j}(η)`, and in the sine channel the same with `(−2)^j` and the `e(y)`.
Modulo `2` the Pell coordinates are `e_N` and `e_{N−1}` of the cosines, and each further turn brings in the elementary symmetric function two
steps down: the mod induction on the Pell coordinates is the descent `e_N, e_{N−2}, e_{N−4}, …`, one turn per step.

**The stars** `[T]` (claim 3). Every chord from an odd octagon vertex to a chiral point has depth exactly `1`, so `v(V_S(ζ₈^u)) = N` for each odd
`u` and both Pell products have depth exactly `2N`: the *lengths* of the four stars of chords are universal, only their *directions* carry the
configuration, and the certificate's depth is cancellation among those directions.

**Reading** `[D]`. The certificate is a bilinear form, with coefficients `e₁, e₂, e₃` of the cosines, in two numbers: the product of the chords
from the octagon vertex `ζ₈` to the configuration times the same from `ζ₈⁷` (the cosine star: `Π(cos 45° − cos θ_i)`), and the product from `ζ₈`
times the one from `ζ₈³` (the sine star: `Π(sin 45° − sin θ_i)`). The `45°` is the fold plane's diagonal, where §XVIII put the 2-adic sign; the
octagon is the certificate's own figure, present before any configuration is chosen, and §214's orbit is the one shape whose points
`1, 17, 33, 49` are four consecutive vertices of a rotated copy of that very octagon: the configuration's stars then fall onto the
octagon's own diagonals, and the directions conspire. In these terms the safety half reads: the four stars of chords from the odd octagon
vertices to a configuration not lying on an octagon are never aligned beyond the chord structure plus half a turn. The prize is not proved.


## XXII. The octagon dictionary: negatives, fractions, the octagon's lengths, octaves, and the moduli `2^m ± 1` `[P]` identities / `[T]` harness `o026rf` / `[D]` reading

*The figure of §XXI (the octagon, its four odd vertices, the four stars of chords to the configuration) with the remaining operations of the
calculus placed on it.*

- **Negatives** `[P]`. `−x = ζ₈⁴x`, four octagon steps on; a chord from `ζ₈^u` to `−x` is minus the chord from the opposite vertex `ζ₈^{u+4}` to
  `x`. A lift pattern `A` re-roots the chords of its points at the opposite vertices: `V_{S^A}(ζ₈^u) = (−1)^{|A|}Π_{i∉A}(ζ₈^u − x_i)·Π_{i∈A}(ζ₈^{u+4} − x_i)`.
  §214's edge choices are the choice of vertex, point by point; §217's parity halves are the chords rooted at `ζ₈` against those at `ζ₈⁵`.
- **Fractions** `[P]`. `1/x = x̄`; a chord from `ζ₈^u` to `1/x` is a chord from the mirror vertex `ζ₈^{−u}` to `x`:
  `V_{1/S}(ζ₈^u) = (−1)^N ζ₈^{uN}e_N^{−1}V_S(ζ₈^{−u})`. The cosine star pairs `ζ₈` with its mirror `ζ₈⁷`, the sine star with `ζ₈³`. The halving
  `Ψ = W/2` exists because `ζ₈³` and `ζ₈⁷` are antipodal, hence congruent modulo `2`: the two stars agree modulo `2`, and the certificate is half
  their difference, with `W = q₂m₁ − q₁m₂ + 2(N−1)q₁m₁` and `G = i^N W`.
- **The octagon's lengths** `[P]`. `√2 = ζ₈ + ζ₈⁷`, `√−2 = ζ₈ − ζ₈⁷`, `1 + i`: depth `n/2`, half a turn (the edge of the inscribed square);
  `2`: one turn (the diameter); `4`: two turns; `1 − ζ₈`: a quarter turn. Every cap of the calculus is one of these: the half-turn cap at a tie
  (§222) is one square edge of cancellation, the two-turn cap of the parity halves (§217) one squared diameter, conservation one diameter.
- **Octaves** `[P]`. `(1 + π_{2n})² = 1 + π_n`: the next level's uniformiser is the square root of this one; `√π` is the unfold, `π ↦ 2π + π²`
  the fold. The octagon's own uniformiser is a quarter turn: the figure sits two octaves above the collapse.
- **Mods, powers of two** `[P]`. Modulo `2` the four stars are one; modulo `4` antipodal vertices separate (sign); modulo `8` mirror vertices
  (`√2` against `√−2`, which differ by `2ζ₈⁷`). The octagon is resolved one vertex pair per turn, in the order collapse, sign, mirror.
- **Mods, odd, and `2^m ± 1`** `[P]` / `[D]`. Modulo a prize prime `p ≡ 1 (mod 2n)` the polygon, `√2` and `√−2` all live in `F_p` and the fold is
  an isometry; only the stars' values remain, and the certificate vanishing is the attack. At `p = 2^m − 1` the number `2` is a root of unity of
  order `m`, at `p = 2^m + 1` of order `2m` with `2^m ≡ −1`: the turn axis closes into an `m`-gon (Mersenne) or a `2m`-gon with the antipode at
  the half way (Fermat), the Witt sum `Σ2^je_{N−2j}` becomes a Fourier sum on the polygon generated by `2`, and the carries wrap around
  (end-around carry). That is why Mersenne fields are the extreme attack case (binary-expansion admissibility, subset sums); for a general
  prize prime the two places are independent and meet only through the product formula. The KoalaBear prime `2^{31} − 2^{24} + 1` contains the
  `2^{24}`-gon. The prize is not proved.

## XXIII. An inductive proof in the octagon framing, with the status of every step `[P]` / `[T]` / `[C]`

*The user asked for a general inductive proof in this framing. This is its skeleton: every step is exact except two, which are named.*

**Claim (target).** For every chiral `N`-configuration `S` at level `n`, `v(Ψ(S)) ≤ floor(S) + 2n`: the certificate is at most two diameters
deeper than its cheapest Vandermonde, uniformly in `n`. (§217's two-turn cap; the campaign's content bound.)

**Induction on `N` (pairs) and on the level (folds), simultaneously.**

1. *Stars* `[P]` (§XXI). `Ψ` is a bilinear form, with coefficients `e₁, e₂, e₃` of the cosines, in the four stars `V_S(ζ₈^u)`; the stars' lengths
   are universal (depth `N` each), so `v(Ψ) − floor` is cancellation among their directions.
2. *Base `N = 5`* `[P]` (§202). The five-point certificate is its Vandermonde times a universal unit: the four stars never align beyond the
   chords; excess is the constant `20`.
3. *Antipodal pair* `[P]` (§116). If `S ∋ {x, −x}`, each star factors through the folded chord, `(ζ₈^u − x)(ζ₈^u + x) = ζ₈^{2u} − x²`, and
   `Ψ(S) = −y(x)⁴Ψ(S ∖ {x, −x})`: the excess is that of `N − 2` points. This is the step in `N`.
4. *Quarter-turn pair* `[P]` for the trichotomy (§222). If `S ∋ {x, ix}`, fold once: `S²` has an antipodal pair and step 3 applies to it at
   level `n/2`. The fold relation `Ψ(S²) = Ψ(S)² + δ` gives three cases. *Conserved* (`2v(Ψ) < v(δ)`): `v_n(Ψ(S)) = v_{n/2}(Ψ(S²))`, the excess
   is conserved, induction closes. *Tie* (`2v(Ψ) = v(δ)`): `v_n(Ψ(S)) = v_{n/2}(Ψ(S²)) − (cancellation)/2 ≤ v_{n/2}(Ψ(S²))`, induction closes with
   room to spare. *Capped* (`v(δ) < 2v(Ψ)`): the fold forgets the depth above the defect; then there is no accident and `v(Ψ(S)) = j₀(S)`, the
   Lucas order, `= 4N + a + b` with the two Gram radii (§208), so the bound needed is on `a + b`.
5. *No pair* `[T]`: no tie ever occurs (§§212–214: a tie needs a square); the chain conserves and `v(Ψ(S)) = j₀(S)` again; the bound needed is
   on the radii, i.e. on the depth of the pair-ratio sums `Σ_{i≠j}η_i/η_j` and their second-moment analogue.
6. *The two gaps* `[C]`. (G1) *The radii*: for a configuration with no antipodal pair, `a + b ≤ 2n − 4N + floor`, i.e. the pair-ratio sums vanish
   no deeper than the chord structure plus two diameters. In §XXI's terms: the four stars of a configuration not lying on an octagon are not
   aligned beyond the chords plus a square edge. Why believed: exact cancellations in these sums come only from antipodal pairs (Lam–Leung) and
   leave integer counts `−2k` of bounded depth; random sets stay within one diameter (§217); the orbit, which lies on the certificate's own
   octagon, reaches exactly two. (G2) *The seed births*: at the first level where a configuration with two or more quarter-turn pairs is finite,
   its certificate is the leading birth jet (§221), whose order obeys the birth law exactly; the bound needed is that the leading jet is at its
   regular depth within one harmonic, which fails by exactly the accident on the orbit and holds on every random case.
7. *Room* `[T]`/`[C]` (§214). Alignment of the stars beyond the chords needs the configuration to lie on a rotated octagon with a midpoint
   chain reaching the atom; this exists at `64` for seven points and not at `128` or `256`; for `N` points it can exist only at levels of order
   `N`, which bounds the exceptions to the budget horizon, already censused.

**What the induction proves today.** Steps 1–4 are exact and close the induction for every configuration whose chain is conserved or at a
tie, and for every antipodal pair; the remaining content is (G1) for pair-free configurations and (G2) for seeds, which are the same statement
(the stars do not align beyond the chords plus a square edge) at the two places where the fold cannot be used. Both are `[C]`. The prize is not
proved.


## XXIV. The antipodal event: the excess is a difference of floors, and the chord tree caps it below two turns `[P]` / `[T]` harness `o026rg`

*The one step of §XXIII's induction that is now proved rather than measured: what happens at the fold where a pair becomes antipodal.*

**The identity** `[P]` (claims 1, 2). Let `S = {x, −x} ∪ rest` be a seven-point configuration with one antipodal pair at level `n`. By §116,
`G₇(S) = −y(x)⁴G₅(rest)`, and by §202 `depth₅(rest) = E(rest) + 20`; `v(y⁴) = 8`. Hence `depth(S) = E(rest) + 28`, and the excess over the
chord floor is

**`excess(S) = 28 + (E(rest) − floor(S))`,**

a constant plus a *difference of two floors*: the rest's chord energy minus the cheapest five-point committee of the whole set. No
cancellation enters; the only question is how much cheaper a committee that uses the pair can be. Since a chord to `−x` equals the chord to
`x` below one turn and the antipodal chord is exactly one turn,

`floor(S) = min( E(rest), min_Q [star(x, Q) + E(Q)], min_T [n + 2·star(x, T) + E(T)] )`

over 4-subsets `Q` and 3-subsets `T` of the rest, where `star(p, Q) = Σ_{q∈Q} chord(p, q)`. So `E(rest) − floor(S)` is the larger of two
star differences: `star(y, Q) − star(x, Q)` (the omitted rest point `y` against the pair point `x`, on the same four points) and
`star(y₄, T) + star(y₅, T) + chord(y₄, y₅) − n − 2·star(x, T)`. Checked exactly on sixty random one-antipodal-pair sets at `64`.

**The caps** `[T]` at `64`, `[P]` as a tree count (claim 3). A chiral point has at most one partner at chord depth `n/2`, two at `n/4`, four at
`n/8`, and chiral chords are at least the atom `4`; so a star on four points lies in `[16, 72]` at `64` (`[16, 9n/8]` in general), and the
seven-chord sum is at most `128`. Hence `E(rest) − floor(S) ≤ max(72 − 16, 128 − 64 − 24) = 56` and

**`excess(S) ≤ 84 < 2n = 128` for every one-antipodal-pair configuration at `64`** (observed maximum `76`), and `28 + 9n/8 − 16 < 2n` in general.

**What it means for the induction** `[D]`. Every chain ends; fold a configuration until its first antipodal event. Along the stretch without
quarter-turn pairs the excess is conserved (no ties: `[T]`, a tie needs a square); at the seed level the fold trichotomy of §222 applies, and in
the conserved and tie cases the unfolded depth is at most the fold's depth in own units; at the antipodal event the excess is the star difference
above, bounded by the tree. So the two-turn cap is proved along every chain *except* through the capped class at a seed level (the losses: a
depth above the defect that the fold forgets, where the depth is the Lucas order and the bound needed is on the Gram radii, §XXIII (G1)), and
except for configurations with two or more quarter-turn pairs, whose fold dies instead of reducing (the seed births, (G2)). The prize is not
proved.


## XXV. The Möbius transform on the hypercube: the exponential sum is the zeta transform of the configuration, the certificate is quadratic and quartic in it, the Pell coordinates are ratio correlations of order two and four, and the first Gram radius is the first bit-pattern depth at which the pair-difference multiset is unbalanced, for every odd `N` `[P]` / `[T]` harness `o026ri`

*The user asked to study the Möbius transform on the hypercube. Here is what it is in the calculus, what it does not do, and what it does.*

**What it is** `[P]` (claim 1). With `x_k = x·u^j`, `u = 1 + T⁴`, `j` the exponent's bit string, `u^j = Σ_{t⊆j}T^{4t}`, so §220's
`E = Σ_t c_tT^{4t}` has `c_t = #{i : t ⊆ j_i} (mod 2)`: the superset-sum (zeta) transform of the indicator of `S` on the Boolean cube, which
modulo `2` is an involution (`μ ≡ ζ` on the Boolean lattice). Its low-integer part `t < 2^b` is the transform of the fold to level `2^{b+2}`
(digits are folds). A subcube with `s` fixed one-bits has zeta-weight `2^s`: subcubes, i.e. coset unions, are the sparse functions, and
sparse zeta-transform is exact Lam–Leung on the cube. Random seven-sets have zeta-weight `8` to `26` (mean `15.5` of `32`); the §110 orbit has
`5`, support `{0, 2, 8, 9, 12}`.

**What it does not do** `[T]` (claim 2). Zeta-weight does not determine depth: on `200` random sets the depth `164` occurs at weights
`8, 11, 14, 16, 22` and the mean depth is flat across weights. The certificate is not linear in `E`.

**What it does: the Pell coordinates are ratio correlations** `[P]` (claim 3). For every odd `N`,

**`q̄₁ = e_N·R₂`, `R₂ = Σ_{i≠j} η_i/η_j`; `q̄₂ = e_N·T⁴·R₄`, `R₄ = Σ_{a<b<c, i∉abc} ω_aω_bω_c/ω_i` (mod 2),**

since `e₁e_{N−1} = e_N Σ_{i,j}η_i/η_j` and `e₃e_{N−1} = e_N[(N−2)e₂ + Σ_{abc,i}]`, with `N ± 1` even. The mod-2 certificate
`Σ_a x_a^{−1}∂_a(q̄₁q̄₂)` is therefore a function of the two ratio correlations of the cosines, of order two and four; §220's four-moment form
is their expansion. Checked bitwise on twenty-one sets.

**Their orders are difference correlations on the cube** `[T]` (claim 4). With `A₂ = Σ_{i≠j}u^{j_j−j_i}` and `A₄ = Σ_{a<b<c,i}u^{j_i−j_a−j_b−j_c}`:
`ord q̄₁ − 2N = ord A₂` on `20` of `21` sets and `ord q̄₂ − 2N = ord A₄ + 4` on all `21`. The exception, `(13, 49, 89, 101, 117, 121, 125)`, has
`ord A₂ = 40` against `36`: the ratios `η_i/η_j = u^{j_j−j_i}·(1 + O(T⁴))` carry unit corrections that can win when the correlation is deep.
So the Lucas order is, up to these corrections, **`j₀ = 4N + 4 + ord A₂ + ord A₄ + e_cf`** (from §§208, 211): the constant, the two
difference-correlation orders, and the carry-free angle. The radii are Möbius transforms of the difference multisets of the configuration.

**The first radius in closed form** `[P]` / `[T]` (claim 5). The coefficient of `T^{4t}` in `A₂` is `Σ_{i<j}s_t(j_i − j_j)` with
`s_t(d) = C(d, t) + (−1)^tC(d + t − 1, t) (mod 2)`, a function of `d` modulo `2^{bits(t)+1}`. For odd `N` the sums at `t = 1, 2, 3` vanish
(`Σd = 0`, `Σd² ≡ (N−1)Σj`), and `s₄(d) = [d ≢ 0 (mod 4)]`, so

**`ord A₂ = 4t*`, `t* = min{t : Σ_{i<j}s_t(j_i − j_j) odd} ≥ 4`, and `t* = 4` iff `Σ_c C(n_c, 2)` is even over the class counts modulo `4`;**

hence `a = ord q̄₁ − (2N + 4) = 4t* − 4` up to the unit corrections. On the twenty-one sets `t* ∈ {4, 6, 8, 10, 12}`, always even, the orbit at
`10` (`a = 36`). The derivation uses only that `N` is odd: **the first Gram radius is the first bit-pattern depth at which the configuration's
pair-difference multiset is unbalanced, for every odd `N`.**

**Reading** `[D]`. The uncertainty principle of the last discussion is now concrete: the certificate's excess over the floor is the depth to
which the pair and triple-over-one difference multisets of the configuration are balanced on the cube, and a multiset of differences is
balanced to depth `t` only by near-subcube structure. The bound (G1) of §XXIII is therefore a statement about `t*` and its order-four
analogue: how deeply the differences of a subcube-free `N`-set can be balanced. That is a Reed–Muller question on the difference multiset,
uniform in `N`, and the orbit's `t* = 10` is where seven points balance their differences modulo `16`. The prize is not proved.


## XXVI. The first radius censused: over every live seven-set at level 64 the first unbalanced pattern depth is at most 16, so the first Gram radius is at most 60; every deeper balance contains an antipodal pair; the distribution decays geometrically; and the maximum grows with the number of points and the level `[T]` harness `o026rj` / `[D]`

*§XXV's closed form `a = 4t* − 4` made exhaustive at one level.*

**The census** `[T]` (claims 1–3). With `t*(S) = min{t : Σ_{i<j}s_t(j_i − j_j) odd}` and a set *live* when it has no antipodal pair:

- Level `64`, `N = 7`: of the `3,365,856` seven-sets, `1,464,320` are live (the count of the peer census, §120). On the live sets `t*` takes the
  values `4, 6, 8, 10, 12, 14, 16` with counts `720896, 360448, 212992, 81920, 40960, 24576, 22528`: roughly half, a quarter, an eighth and so on,
  a geometric series over the pattern depth, the Igusa series of §XIX's discussion in its simplest form. The maximum `16` is attained first
  at `(0, 1, 2, 3, 4, 6, 9)`, so **the first Gram radius of every live seven-set at `64` is at most `60`** (the unit corrections of §XXV only
  lower it). The `31,456` sets with `t* > 16` all contain an antipodal pair: beyond `n/4` a balanced pair-difference multiset forces a
  coset, which is Lam–Leung for the difference multiset at this level.
- Level `64`, `N = 5`: live sets reach `t* = 24` at `(0, 2, 4, 8, 28)`; the bound is not monotone in `N`.
- Samples of `200,000` live sets: `N = 9` at `64` reaches `42`, `N = 7` at `128` reaches `32`: the maximum grows with `N` and with the level.

**Reading** `[D]`. The first radius is now a finite combinatorial quantity with an exhaustive bound at the prize-relevant level for seven
points, obtained from the closed form alone, without a certificate computation. The bound `t* ≤ n/4` for live seven-sets at `64` is the
statement that a difference multiset balanced for all patterns `t ≤ n/4`, i.e. for all `s_t` of period dividing `n/2`, is the difference
multiset of a set with an antipodal pair; whether that is a theorem for all `n` (and with what dependence on `N`) is the linear-algebra
question of which parity patterns on `Z/(n/2)` lie in the common kernel of the `s_t`, and which sets realise them. The second radius is the
same question for the order-four correlation `A₄`. The prize is not proved.


*Status: technique note. §§I, II, IV, V, VIII (given §15), IX are the technique's own theorems; §§III, VI, VII, X, XI, XII are classical
theorems placed in it; §XIII is the open statement. **The prize is not proved.***
