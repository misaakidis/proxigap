# The certificate as a radix-2 DFT: a framework note `[D]` with `[P]` theorems and a `[T]` harness

*2026-10-09. A framework note, written to think in signal-processing terms about (Core₂) rather than to bank a step of the
proof. Intuition first, the exact statements and proofs after. Harness: `experiments/o026gp_radix2_butterfly.py` (about 5 s).
Tags as in the campaign: `[P]` proved here, `[T]` computed exactly by the harness, `[D]` reading, `[C]` conjecture.
The object is the one of `CORE2_SHAPE_PROOF_20261008.md`: `N` odd points `x_j = ζ^{k_j}` on the `2n`-gon, `ζ = ζ_{2n}`, `n = 2^M`,
`k_j ≡ 1 \pmod 4`, no two in the same Klein class; the certificate `G = Φ_N(x_1, …, x_N)` with `Φ_N` the universal polynomial of
the theorems note Θ0. **The prize is not proved.***

---

## 0. The picture in one paragraph `[D]`

The universal certificate `Φ_N` is a fixed filter: a few hundred thousand monomials with fixed Gaussian-integer weights, every
monomial winding each point at most four times forward or backward. A configuration is a set of `N` phasors on a clock with `2n`
corners. Applying the filter means winding every monomial onto the clock: the monomial `α` lands on corner `α·k` with weight `Φ_α`.
The result is an integer signal on the clock, the **wound counts**. The certificate is the **fundamental Fourier coefficient** of
that signal, and an **accident** is the statement that the wound signal has no fundamental: it is symmetric under the half turn,
every weight landing on a corner is matched by the same weight on the opposite corner. At infinite level nothing wraps, the wound
counts are the filter's own coefficients, and there is no accident; the level `n` is the finite clock, and every accident is a
wrapping coincidence, a small linear relation among the positions. The `2`-adic size of the certificate is the depth to which
the wound signal is *nearly* symmetric, and the radix-2 butterfly reads that depth one binary digit per turn.

## 1. The dictionary `[D]`, with the `[P]` identities it rests on

**Time domain.** The exponents. A corner `e ∈ \mathbb Z/2n` of the clock is a time sample. The signal is the wound count
`u_e = Σ_{α·k ≡ e} Φ_α`, after the Gaussian unit `i` is itself written as a quarter-turn delay `z^{n/2}`. Multiplying
points is adding exponents, so a monomial is a convolution of the point indicators (a point raised to a negative power is the
time-reversed indicator). The whole certificate polynomial `g_K(z) = Φ_N(z^{k_1}, …, z^{k_N}) = Σ_mα_mz^m` is the level-free
time signal of the shape `K`; the wound counts are its fold modulo `2n`. `[P]` the harness builds `g_K` exactly over `\mathbb Z[i]`.

**Frequency domain.** The bins. Bin `c` of the length-`2n` DFT is `g_K(ζ^c)`. Bin `1` is the certificate at level `n`. The odd
bins `c ≡ 1 \pmod 4` are the Galois twins, the same shape with each `2`-adic cluster turned by its own angle; the odd bins
`c ≡ 3 \pmod 4` are the mirror images, where the certificate changes sign (the hole square's character); the even bins are
the **lower levels**: bin `2c′` at length `2n` is bin `c′` at length `n`, the certificate of the squared configuration `X^2`
at level `n/2`. `[P]` (harness claim 7). So one DFT of one level-free signal contains every level up to `n` and every twin.

**The fundamental frequency** is one turn per `2n` samples, `ζ_{2n} = e^{iπ/n}`. The certificate listens at the fundamental.
The configuration itself, as a signal (its indicator on the clock), has DFT the power sums `P_c = Σ_jx_j^c`, and its
fundamental is the centroid `P_1`. The certificate is a nonlinear functional of the configuration but a *linear* reading, one
Fourier coefficient, of the wound signal. That is the whole point of the time domain: the nonlinearity (products of points) has
become convolution, and the certificate's value is one bin.

**Points, coefficients, phases, magnitudes.** A point is a pure phase, a phasor at angle `k_jπ/n`; its binary digits are its
address in the dyadic tree (the low digits are the coarse address, the `2^s`-gon it sits on; the high digits are the fine
position). The filter's weights `Φ_α` are the magnitudes. The certificate's value is the superposition of all the wound
phasors, `G = Σ_αΦ_αζ^{α·k}`, and an accident is this superposition vanishing exactly.

**The `2`-adic lens.** In the `2`-adic metric every `2`-power root of unity is close to `1`: `ζ = 1 + π` with `π` small. So all
the wound phasors point in the same direction to first order, and the superposition is, to first order, the sum of the
weights. Cancellation is not a matter of angles but of *how many binary digits deep the weights agree*. The valuation
`v(G)` is the alignment depth. `[P]` `G = Σ_ec_eζ^e` with integer `c_e`, and the coefficient of `π^j` in the expansion is
the binomial moment `Σ_ec_e\binom ej`; `v(G) = \min_j\big(j + n\,v_2(Σ_ec_e\binom ej)\big)`. Lucas says `\binom ej` is odd iff the
binary digits of `j` sit inside those of `e`, so the digits of `G` are subset-parities of the wound pattern.

**Unitarity.** The DFT matrix `F_{ce} = ζ^{ce}` satisfies `FF^* = 2n·I`: Parseval. In our problem it says
> `Σ_{c\ \rm odd}|g_K(ζ^c)|^2 = n·Σ_{e<n}|u_e − u_{e+n}|^2`,

the total Euclidean energy of the certificate over all twins and mirrors equals `n` times the squared norm of the
**antisymmetric part** of the wound counts (odd harmonics see only the antisymmetric part; even harmonics see the symmetric
part, which is the lower levels). So a chiral accident, which by Galois and the mirror kills every odd bin, means the wound
signal is `n`-periodic: the whole energy of the wound counts moved into the lower levels. Unitarity also says the inverse
DFT divides by `2n`: `u_e = (2n)^{−1}Σ_cg_K(ζ^c)ζ^{−ce}`. Reading the signal back from its spectrum costs `M + 1` halvings,
one per butterfly stage. `[P]` (harness claim 7, exact in `\mathbb Z[ζ]`).

**Why `2` is the prime of accidents, read off the DFT matrix.** Modulo the prime `π` of `\mathbb Z[ζ]` every entry of `F` is `1`:
the DFT matrix at `2`-power length is the all-ones matrix to first order, rank one. The characters are all trivial to first
order and the information unfolds digit by digit, the `j`-th digit matrix being `[\binom{ce}{j} \bmod 2]`, a Lucas pattern in the
product `ce`. The inverse having denominator `2^{M+1}` is the same fact seen from the other side. At an odd prime the DFT
matrix is invertible modulo the prime and this structure does not exist. This is the DFT-side statement of "`2` is the only
ramified prime" in the organising note.

**Aliasing.** The exponents `α·k` range over about `8Σ_j|k_j| ≈ 8Nn` integers; the clock has `2n` corners. The time signal
wraps about `4N` times. Monomials whose exponents differ by a multiple of `2n` land on the same corner and are indistinguishable
to every harmonic. Monomials differing by `n` land on antipodes and cancel in every odd bin. Monomials differing by `2n/2^j`
land on bins a `1/2^j` turn apart and interfere through the stage-`j` twiddle. The level is the wrap; no wrap, no accident
(the beats theorem, discussion note §25: distinct exponents are independent).

**Interference.** Two wound phasors interfere according to their angular separation. The uniform rule is `[P]` (harness claim 6):
> `v(1 + ζ^m) = 2^{v_2(m + n)}`, infinite exactly when `m ≡ n \pmod{2n}`.

Opposite phasors (`m = n`) cancel exactly; a quarter turn apart (`m = n/2`) they combine to `1 + i`, a half-carry of
valuation `n/2`; an eighth turn apart, valuation `n/4`; in general the valuation is the chord from `ζ^m` to the antipode. The
half turn, quarter turn, eighth turn and all finer turns obey this one formula; the quarter turn is special only because the
filter itself has the symmetry of the hole square (invariant under the half turn, sign under the quarter turn), which forces
the first two butterfly stages.

**The group ring and convolution.** Multiplying points adds exponents, so the wound signal is `Φ_N` evaluated in the group ring
`\mathbb Z[\mathbb Z/2n]`, the convolution algebra of the clock, with `x_j` the delta at `k_j` and `x_j^{−1}` its time reversal. The
certificate at level `n` is the image of that element under the character `z ↦ ζ`, whose kernel is the ideal `(z^n + 1)`. So an
accident is divisibility by `z^n + 1` in the group ring, which is half-turn periodicity. For five points the certificate is a
product of ten chord elements `1 + z^Δ` times a unit, and the content of a product is the sum of the contents: that is why five
points are clean. For seven or more points it is a sum of such products, and the content of a sum is the problem.

**Decimation in time and decimation in frequency: the two inductions.** The radix-2 split can be made on the time index or on
the bin index.
- *Time.* Split the corners by their lowest bit, then recursively. The bit of a wound exponent `α·k` at scale `s` is a linear
  function of the positions' bits at that scale plus the Kummer carries from below. So decimation in time reads the
  configuration's dyadic tree from the root class down. For admissible shapes the first two splits are trivial: every exponent
  sum of `Φ_N` is `≡ 2 \pmod 4` and every position is `≡ 1 \pmod 4`, so every wound exponent is `≡ 2 \pmod 4` (the hole square's
  symmetry, `[T]` claim 5). The third split sees the positions modulo `8`, the root split `|A| − |B|` of the tree. This is the
  campaign's tree induction (`CORE2_SHAPE_PROOF`, "The induction").
- *Frequency.* Split the bins by parity. The even bins are the lower levels (bin `2c′` is the level-`n/2` certificate of `X^2`,
  claim 7). This is the fold induction on the level.
The FFT is fast because one butterfly is reused at every scale; the gain for a proof is the same, one local rule at every turn
instead of a table per octave, and the sum rule becomes the statement that the two factorisations of one transform agree.

**Bit reversal.** The FFT's data movement is the bit-reversal permutation, which sends the clock index to the dyadic tree
address, low bits first. The shuffle network of the FFT is the `2`-adic tree of the campaign; the intermediate stage data are
the Hasse rows at the cluster centres (§45–§46). Time's low bits are frequency's high bits: a pair at tree depth `r` interferes
through the turn of order `n/2^r`, which is the swap factor of §3 below.

**Diffusion and harmonics.** The change of basis from clock corners `ζ^e` to powers of `π = ζ − 1` is the Pascal matrix, and
Pascal's triangle is the heat kernel of discrete diffusion on the line; modulo `2` it is the Sierpiński gasket, which is Lucas.
So `v(G)` is the first time at which the diffused wound signal has odd total mass, equivalently the number of vanishing binomial
moments of the wound signal at DC. In wavelet language the certificate is a detail coefficient, and a signal with many vanishing
moments is `2`-adically small at the fundamental; the tree energy counts the vanishing moments that the chord product forces.

## 2. The butterfly as the induction over turns `[P]`

**The stages.** Stage `0` folds the wound counts by the half turn, `c_e = u_e − u_{e+n}` for `e < n`: integers. Stage `j + 1`
folds by the next turn with the twiddle `ω_{j+1} = ζ^{n/2^{j+1}}`, a root of unity of order `2^{j+2}`:
> `A^{(j+1)}_e = A^{(j)}_e + ω_{j+1}A^{(j)}_{e + n/2^{j+1}}`, `e < n/2^{j+1}`.

After `M + 1` stages one bin remains, and it is `G`. Each stage is one step of the Galois tower
`\mathbb Q(i) ⊂ \mathbb Q(ζ_8) ⊂ … ⊂ \mathbb Q(ζ_{2n})`, and the bins of stage `j` are the coordinates of `G` in the basis `ζ^e`
over the subring `\mathbb Z[ω_j]`. `[P]` (harness claim 1: the butterfly equals the certificate computed directly).

**Theorem A (truncation): turns measure, they do not decide.** Let `D_j` be the least valuation among the bins of stage `j`.
Then `D_j` is `v(G)` rounded down to a multiple of `n/2^j`. In particular `G = 0` iff the stage-`0` integer vector is zero, i.e.
iff the wound counts are antipodally balanced; no later stage can create or destroy a zero.

*Proof.* The bins of stage `j` are the coordinates `A_e` of `G = Σ_{e<d}A_eζ^e`, `d = n/2^j`, over `R_j = \mathbb Z[ω_j]`, whose
prime has valuation `d`. Change to the basis `π^e`: `ζ^e = Σ_k\binom ek\pi^k` and `π^k = Σ_e(−1)^{k−e}\binom ke\zeta^e`, both
integral, so the coordinate vectors `(A_e)` and `(B_k)` in the two bases have the same minimum valuation. In the `π`-basis,
`v(B_k) ≡ 0 \pmod d` and `0 ≤ k < d`, so the values `v(B_k) + k` are pairwise distinct and `v(G) = \min_k(v(B_k) + k)` exactly. Hence
`\min_eA_e = \min_kv(B_k) ≤ v(G) < \min_kv(B_k) + d`. ∎ `[T]` checked on every stage of 12 sets at `n = 64`.

**Theorem B (the digit rule): a carry is a symmetry of the leading pattern.** Call a bin *minimal* if its valuation is `D_j`.
The carry digit at stage `j + 1` is `1` iff the set of minimal bins at stage `j` is invariant under the half shift
`e ↦ e + n/2^{j+1}`. After a carry the minimal set is the set of pairs (it halves); after a non-carry it is the set of
unpaired bins. Non-minimal bins never become minimal.

*Proof.* Write `h = n/2^{j+1}`, `D = D_j`, `ω = ω_{j+1}`, `v(ω − 1) = h`. The residue field is `\mathbb F_2`, so two elements of the
same valuation have equal leading digits and their sum is deeper. Invariant: at stage `j` all valuations are multiples of
`2h`, so the non-minimal bins have valuation `≥ D + 2h`. A butterfly `A + ωB = (A + B) + (ω − 1)B` with both `A, B` minimal has
`v(A + B) ≥ D + 2h` and `v((ω − 1)B) = D + h` exactly, so the result has valuation exactly `D + h`; with exactly one of them
minimal the result has valuation exactly `D`; with neither, at least `D + 2h`. If the minimal set is shift-invariant every
minimal bin is in a minimal pair, the new minimum is `D + h`, attained exactly at the pairs, and the invariant holds again
(non-minimal `≥ D + 2h = (D + h) + h`). Otherwise some minimal bin has a non-minimal partner, the new minimum is `D`, attained
exactly at the unpaired bins, and the invariant holds. ∎ `[T]` checked at every stage, including the identity of the new
minimal set.

**Theorem C (content plus order).** Let `c = v_2(\gcd_ec_e)` be the content of the stage-`0` vector and
`M = \{e < n : c_e/2^c \text{ odd}\}` its odd pattern. Then
> **`v(G) = n·c + \min\{k : \#\{e ∈ M : \text{digits}(k) ⊆ \text{digits}(e)\} \text{ is odd}\}`,**

and the second term is `< n`: it is the order of vanishing at `y = 1` of the `\mathbb F_2`-polynomial `Σ_{e∈M}y^e`.

*Proof.* `B_k = Σ_ec_e\binom ek = 2^cΣ_ec′_e\binom ek` with `Σ_ec′_e\binom ek ≡ \#\{e ∈ M : k ⊆ e\} \pmod 2` by Lucas. The terms of
`\min_k(k + n\,v_2B_k)` with the count odd are `k + nc`, the others at least `k + n(c + 1)`. The count is odd for some `k < n`
because `Σ_{e∈M}(1 + π)^e` is a nonzero element of `\mathbb F_2[π]/π^n` (distinct `e < n`). ∎ `[T]` 12 of 12 sets at `n = 64`.

**What the three theorems say together.** The accident question is entirely at stage `0`, in the time domain: are the wound
counts half-turn symmetric. Everything finer, the quarter, eighth, sixteenth turns, reads the size of a nonzero certificate,
and it does so by one rule: a carry at a turn is a symmetry of the leading pattern under that turn. The theorems lane's content
law Θ26 (`v = (n/2)s_ε + m^*`) is Theorem A at stage `1`, and the parity law of §38 is Theorem C with `|M|` odd.

## 3. The mechanism of the costs, in the time domain `[D]` with `[P]` identities

**Symmetry of the filter.** `Φ_N` is symmetric under permuting the points. `[T]` `Φ_5` has `8602` monomials, exponents in
`[−4, 4]`, content exactly `2` (every coefficient in `2\mathbb Z[i]`, not all in `(1 + i)^3`), every exponent sum `≡ 2 \pmod 4`, and it
is invariant under every transposition (harness claim 5). So the monomials come in orbits of the symmetric group, and
`g_K = Σ_αΦ_α\,m_α(z^{k_1}, …, z^{k_N})` is a fixed combination of monomial symmetric functions of the points.

**The swap factor.** Take two points `s, t` with `Δ = k_s − k_t` and a monomial `α` with `α_s − α_t = d ≠ 0`. The monomial and its
transposed partner land `dΔ` apart on the clock and carry the same weight, so together they contribute
`Φ_αζ^{α·k}(1 + ζ^{dΔ})`, of valuation `2^{v_2(dΔ + n)}` by the interference rule. Read this at every depth of the tree at once:
- `Δ = n` (an antipodal pair): `1 + (−1)^d`, zero for odd `d`, a full carry `2` for even `d`. The surviving terms are the merge
  law's `−c(a)^2`.
- `Δ = n/2` (a couple): `1 + i^d`, a half-carry for odd `d`, zero for `d ≡ 2`, a full carry for `d ≡ 0 \pmod 4`. This is why a
  couple is a quarter-turn difference (§40) and why its cost is `n/2` whatever else happens.
- `Δ = n/4` (eighth-turn siblings): `1 + ζ_8^d`, valuation `n/4` for odd `d`, `n/2` for `d ≡ 2 \pmod 4` (the second half-carry of
  §42's `3n/4`), `n` for `d ≡ 4 \pmod 8`.
- `Δ = 2^r·\text{odd}` with `r < M − 1` (a pair at tree depth `r`): valuation `2^r·2^{v_2d}` as long as this is below `n`. For odd `d`
  it is the chord `ν_{st}`. This is the tree energy at the level of monomials: the committee product of ten chords to the
  antipodes (`2\cos½∠` is `|1 + ζ^Δ|`) is the swap factor for the alternating pairs of a five-point determinant.

The one formula covers every turn; the top turns are special only because `2^r·2^{v_2d}` reaches `n` there, the carry. This is
the uniform "induction over turns" the campaign has been building octave by octave in §45–§47.

**Content is collision depth.** At infinite level the wound counts are the filter's own coefficients, content exactly `2`. The
content rises only when wound monomials collide and their weights cancel to depth. `[T]` at `n = 64` the content is `2` for
every generic set tested and `2` or `3` for sets with couples; the couple's half-carry is not a fixed content shift but a
rearrangement of the pair `(c, M)`. The parity law says the cheapest committee's collisions set the content and the odd pattern
exactly when the number of cheapest committees is odd.

## 4. What the two framings give, and the tricks they suggest `[D]`

**Time gives exactness.** Accidents are an integer statement (antipodal balance, the Lam–Leung criterion for `2`-powers). The
valuation is a statement about binomial moments of an integer vector, computed by the digit rule. Nothing is approximate.

**Frequency gives structure.** The twins are bins; the lower levels are the even bins; Parseval ties all of them to one
norm; Galois acts by permuting bins. The induction on the level that the campaign kept reaching for is literally bin `2`: the
level-`n/2` certificate of `X^2` sits inside the level-`n` DFT of the same signal.

**Tricks.**
1. **Symmetry test instead of tie-breaking.** By Theorem B a carry is a symmetry of the leading pattern under a turn. The
   leading pattern at stage `0` is the odd pattern `M` of the cheapest committees. Instead of breaking ties committee by
   committee, ask which turns `M` can be symmetric under. Admissibility is exactly the absence of Klein-class coincidences, so
   `M` cannot be invariant under the quarter turn by a symmetry of the configuration; the couple pigeonhole of §45 is the
   statement that at most a bounded part of `M` can be symmetric by accident. Target form: **the number of carries beyond the
   parity baseline is bounded by the number of turn-symmetries the leading pattern can have, and admissibility caps that at one.**
2. **Fold the accident into the lower level.** If the wound signal is `n`-periodic (an accident at level `n`), its fold to
   level `n/2` is twice the restriction, so the level-`n/2` reading of `X^2` is `2` times a sum over the first half. An accident at
   `n` is an excess of content at `n/2`. If an upper bound on content ((R′) of the organising note, content `≤` baseline plus
   one carry) is known at level `n/2` for `X^2`, the accident at `n` is excluded. `X^2` is admissible when `X` has no couples;
   couples are exactly the pairs that become antipodal after one fold, which is why they carry a separate cost `κ`.
3. **Energy across twins.** Parseval with integer counts of content `2`: the chiral twins' Euclidean energies sum to at least
   `4n`. This cannot exclude an exact zero (the energy may sit in the lower levels), but it bounds how many twins can be
   deep at once, which is the archimedean side of the sum rule.
4. **Monomial symmetric functions as the alphabet.** `g_K = Σ_αΦ_αm_α(X)`, and `m_α(X)` at level `n` is a sum of roots of unity with
   `0/1` weights whose own content and odd pattern are read by Theorem C. The certificate's `(c, M)` is a fixed `\mathbb Z[i]`
   combination of the `(c, M)` of a few hundred monomial symmetric functions, each of which is a plain combinatorial object
   (arrangements of exponents on positions). This is where a uniform-in-`N` statement should be sought.

**Laplace.** The classical Laplace transform is the DFT at a complex frequency, i.e. `g_K(z)` off the unit circle. Its
archimedean form is the Mahler measure and Jensen's formula; it measures a nonzero certificate but cannot exclude a zero on
the circle, because `G` genuinely vanishes along the wall (organising note 1.6). Its **`2`-adic form is the one that matters**:
`g_K(1 + T)` as a power series in the open `2`-adic disc, read at the radius `|T| = 2^{−1/n}`. The Newton polygon of §26 is the
`2`-adic Bode plot: log-magnitude against log-radius, piecewise linear, and an accident level is a corner. Poles and zeros in
the `s`-plane become roots of `g_K` in the disc, and "a root on the circle of radius `2^{−1/n}` on the chiral coset" is exactly
"accident at level `n`". So the Laplace picture is already in the campaign under the name Newton polygon; what the DFT adds is
the clock, where the counts are integers and the butterfly is exact.

## 5. The core problem, restated, and what will give the proof `[D]`

**Core.** A fixed symmetric filter with content `2`, wound by `N` free positions onto a clock of `2n` corners, never produces a
half-turn-symmetric signal, for every odd `N ≤ n/4` and every `n`. Equivalently the chiral fundamental of the wound signal never
vanishes.

**Hard part.** The filter has about `9^N` monomials and the clock `2n ≈ 8N` corners, so every corner receives an astronomical
number of weights, and cancellation is the norm. What keeps the content at `2` generically is that the leading `2`-adic digit is
*local*: it is decided by five-point committees (the chord product) and their count mod `2`. The second digit is where
committees interfere, and the interference is organised by the turns: Theorem B says each carry is a symmetry of the leading
pattern. Uniformity in `N` is the hard part because the number of committees grows, while the clock, the turns and the
symmetries available do not.

**What will give the proof.** A bound on the content, proved by induction over the levels through the even bins (trick 2),
with each carry controlled by the symmetry test (trick 1). Concretely: show that the leading pattern of the cheapest committees
can be symmetric under at most one turn beyond the tree's own symmetries, which admissibility and the couple pigeonhole
already make plausible, and that a symmetry forced at stage `j` cannot be inherited at stage `j + 1` without a Klein-class
coincidence. That is the sum rule in the language of this note.

## 6. The heart, without digits `[D]`

*A reading in pictures, written on request; every sentence corresponds to a tagged statement above or in the organising note.*

- **The fold is the whole physics.** Doubling the angle folds the circle in half, and every dyadic corner falls under repeated
  folding onto the fixed point `1`. The `2`-adic tree is the merging history of the configuration under this fold: points are
  `2`-adically close when they merge after few folds. Admissibility says no two points merge at the first fold; a couple
  merges at the second, eighth-turn siblings at the third. The number `2` is one full fold; the quarter turn is the square root
  of the half turn, so a couple is half a fold from an antipodal pair, which is the half-carry.
- **The certificate is the wobble the fold destroys.** It is the quadrupole tilt of the configuration against the hole
  square, and it hears only the odd harmonics, the part of a signal the first fold annihilates. Antipodal pairs pass through
  it as a fixed factor; mirror shapes cannot tilt the square and are forced zeros; on the smooth circle the tilt changes sign
  across a wall. The theorem is that the wall never passes through a corner of the dyadic clock.
- **Winding makes a loaded wheel.** The universal certificate is a gear train: planets driven from the point shafts through
  integer gear ratios in `[−4, 4]`, each with a fixed weight. A configuration places every planet on a corner; the certificate is
  the fundamental wobble; an accident is a wheel balanced under the half turn. At infinite resolution nothing wraps and the
  wheel cannot balance; the level is the finite wheel, and every accident is a wrapping coincidence.
- **Interference is counted in folds until antipodality.** Two planets exchanged by swapping two points sit a fixed angle
  apart with the same weight; their `2`-adic interference is the number of folds before they become antipodal. One rule for the
  half, quarter, eighth and deepest turns. Five points are a product of ten such interferences; more points are a sum over
  committees, and sums are where cancellation lives.
- **The `2`-adic world is fermionic.** All planets point the same way to first order, and the residue field has one nonzero
  element, so two contributions of equal size cancel at leading order by law, not by chance. The committee sum is a partition
  function whose ground state is the most spread five points; an even degeneracy annihilates the ground state exactly and
  pushes the value to the swaps. At an odd prime ground states cancel only by chance; at `2` every tie is forced and every tie
  breaking is a definite gap set by the tree.
- **The carry is the loss of identity.** Below one full fold a chord remembers its angular class and chords of different classes
  cannot cancel. At one full fold every chord is `2` times something that looks like `1`, histories blur, unrelated pairs can
  interfere, and only parity is left. The sum rule is identity preserved up to the blur; the second digit is the blurred regime.
- **Degeneracy comes from symmetry; admissibility removes it.** A forced tie is a fixed point of a turn on the leading pattern.
  The tree supplies level-free symmetries, which are the local rules of §45–§48. At the fold the only symmetry on offer is the
  quarter turn, and admissibility is the absence of quarter-turn coincidences. Accidental symmetry is bounded by the square:
  two dipole axes and two quadrupole axes, so at most two couples act independently (the pigeonhole of §45).
- **What would prove it.** A conservation law for content along the fold tower: the universal weights have content `2`, content is
  created only when planets merge, by the interference rule, and admissible configurations have no merge at the top fold. An
  accident at level `n` doubles the content at level `n/2` without a merge. The proof is a bound on content creation: merges
  create their merge time, degeneracy lifting creates at most one blur, nothing else creates anything; the induction runs over
  folds, the even bins, with the symmetry test deciding each blur.

## 7. Norms and convexity `[D]`

- **Three norms, one budget.** The `2`-adic norm is the depth, read along the fold tower. The Euclidean norm over the twins is
  Parseval (§1), the imbalance of the wound wheel as a vector. The field norm is the product of the twins, the resultant
  `\mathrm{Res}_z(g_K, z^{n/2} − i)` of the organising note. The product formula ties them: `\log|N|` is the depth times `\log 2` plus
  the odd-prime parts, bounded by the twins' Euclidean sizes (Θ89.1's one budget). It is an uncertainty principle across places:
  deep `2`-adic cancellation forces Euclidean-large twins, and the odd primes get what the `2`-part leaves. Norms cannot prove
  nonvanishing (every such inequality assumes `N ≠ 0`; the Liouville route is on the do-not-repeat list); Jensen gives the right
  limit, Mahler measure `≥ \log 2` from the content, but the twins are a Riemann sum with too few points and its error is the
  aliasing.
- **Three convex objects.** (i) The exponent polytope of `Φ_N`: the extreme monomial in the direction of the sorted positions is
  the vertex `(4, 3, 2, 1, 0, …)`, the Weyl vector of five points; the five-point chord product is a Vandermonde in antipodal form,
  a Weyl denominator, and the committee sum is its alternating extension through `Λ^5` (§45). The beats theorem (§25) is the
  statement that the top vertex is simple. This convexity is archimedean and dies on the clock: a cycle has no extreme point,
  which is exactly what the level does; products survive the wrap because they do not care about order, sums do not. (ii) The
  Newton polygon in depth (§26): products are Minkowski sums, a committee's polygon is a zonotope whose vertices are the fold
  stages, a sum's polygon is the lower hull of the union, and the hull loses a vertex only where two summands share one with
  equal valuation. Convexity localises all cancellation to shared vertices; the sum rule says the hull keeps its vertex at the
  prize slope up to one carry. (iii) The tree, the tree of discs of the `2`-adic unit disc: committee energy is additive over
  pairs, the ground state is a dispersion problem (five points in distinct deepest subtrees) and its degeneracy is a product of
  subtree choices, which is where the binomials and Lucas come from.
- **The chamber.** The chiral class is the interior of a chamber for the hole square's group, the mirrors are its walls, and the
  certificate is an anti-invariant. A pure denominator vanishes exactly on the walls (five points). For more points the
  certificate is denominator times a character-like sum, and (Core₂) says that sum has no zero at an interior lattice point.
- **For the proof.** Look only at shared vertices; away from a tie convexity decides. Treat the committee sum as a Plücker
  volume of five harmonic columns sampled at the configuration (the Cauchy–Gram form of §27, §30): an accident is a dependence
  among the harmonics in the Pfaffian sense, and volume bounds are the kind of statement norms give without assuming
  nonvanishing. Use the budget for the prize prime, not for the zero.

## 8. The unit alphabet: the shadow is a sum of hole-shifted Weyl vectors `[T]` / `[P]` / `[X]`

*Harness claim 8 (`n = 128`, 20 random admissible 5-sets with `E < n`). Scratch: `orbits.py`, `weyl.py`, not committed.*

- **Orbits.** `Φ_5` has `178` orbits of exponent patterns under the symmetric group; `g_K = Σ_{[α]}Φ_{[α]}m_{[α]}(X)` with `m_{[α]}` the
  monomial symmetric functions. Exactly `16` orbits have unit content (coefficient `2 × ` unit of `\mathbb Z[i]`), and they are
  > **the hole shifts `ρ − 4·1_T` of the Weyl vector `ρ = (4, 3, 2, 1, 0)` with `t_1 = t_5`** (the entries `4` and `0` move together),
  
  with coefficients `2i × (±1, ±5, ±25)`. So `G ≡ 2i·Σ_Tm_T(X) \pmod 4`: the theorems lane's shadow `S` (Θ33) is the sum of the
  sixteen hole-shifted Weyl monomial symmetric functions. The other `32 − 16` hole shifts (`t_1 ≠ t_5`) do not occur.
- **Each unit orbit is a Vandermonde mod 2.** `m_T(S) ≡ \det(x_s^{ρ_j − 4t_j}) \pmod 2` (permanent and determinant agree mod `2`), so
  `v(m_T(S)) = E(S)` for every `T` as long as `E(S) < n`; `[T]` all `16 × 20` cases. Then `v(G) = n + E(S) + 20`: the hole energy `20`
  is the **forced cancellation among the sixteen unit orbits**, the expansion of `∏_j(1 + x_j^{−4})` into monomials.
- **Above one fold the orbit basis fails** `[X]` as a basis for the leading term. When `E(S) ≥ n` the permanent's odd half,
  `m_T = \det + 2·(\text{odd permutations})`, enters and `v(m_T) ≠ E` (`15` of `25` sets at `n = 64`); the leading orbits then mix unit
  and non-unit patterns and the cancellation among them is no longer `20`. **Lesson:** in any additive basis (clock bins, monomial
  orbits) a product factor appears as a forced cancellation; the `2`-adic size of the certificate is a product phenomenon, the
  accident question is an additive one, and the committee sum is the single additive layer over a multiplicative core. Nothing
  more additive than that should be introduced.
- **`N = 7`** `[T]` (scratch `orbits7.py`, about 10 min, not committed): `Φ_7` has `624` orbits and exactly `32` with unit content,
  every one of them a hole-shifted Weyl five-pattern (`t_1 = t_5`) plus **two outsider entries from `\{+2, −2\}`**, the outsider
  weight `2\cos 2θ = x^2 + x^{−2}` of the committee form (§32). Coefficients `2i × ` odd. So the unit alphabet is uniform in `N` `[C]`:
  Weyl on a committee, `±2` on every outsider, which is the committee sum read mod `4`.

## 9. A proof attempt from the smooth domain, with its gap marked `[D]` / `[C]`

*Written on request: the straightforward proof, and why it is believed; the one unproved step is named.*

**The picture.** On the smooth torus the certificate is a polynomial of degree at most four in each point, built from five
harmonics, the alphabet `(c, 1/x, 1, x, 1/c)`. Everything about it is smooth and symmetric: it is the `d_{xy}` tilt of the hole
square, it factors into chords for five points, and for more points it is the Laplace expansion of a five-form over committees.
The dyadic grid is where this smooth object is sampled, and sampling a bounded-degree polynomial at a tree of clusters is
Taylor expansion at the cluster centres: the Hasse jets of §45–§48. Accidents are conspiracies among Taylor coefficients, and a
bounded-degree polynomial can only conspire boundedly deep.

**The proof in five steps.**
1. *Locality* `[P]`. `G = Σ_{|S|=5}(\text{five-point chord product of } S) × (\text{outsider weights})`, exactly (§32, §38).
2. *Each term's size is exact* `[P]`. The term of `S` has valuation `4N + n + E(S)`, the baseline plus the tree energy, the sum of
   the pairwise merge times of `S` (the five-point lemma, §38).
3. *Equal terms cancel by law* `[P]`. The residue field is `\mathbb F_2`: an odd number of cheapest committees gives
   `v(G) = 4N + n + E_{\min}` and `G ≠ 0` (parity law); an even number cancels the leading coin exactly.
4. *A tie is a finite difference, and finite differences of a bounded-degree polynomial terminate* `[P]` in pieces, `[C]` in general.
   Cheapest committees come in families that differ by sliding one member to a twin seat. Their difference is the divided difference
   of the committee term along the tree, costing the chord between the seats (swap law, §39.2; stacked twins, §46). Iterating, the
   `k`-th difference is the `k`-th Hasse derivative of the term in the sliding member. The alphabet is five-dimensional, so after
   at most five differences one reaches the Wronskian of the five harmonics at distinct Hasse orders, which is a unit for the
   hole-free alphabet exactly when the orders are `0, 1, 2`, one odd and one even (§48). The regress of ties ends there, at a
   definite nonzero quantity. Nothing is left to cancel.
5. *The costs add and stay below one carry* `[C]`. The total excess over the baseline is the sum of the chord costs of the
   differences taken, at most five chords at distinct tree depths, plus the couple half-carries, which the exterior pigeonhole
   caps at `κ(j)`. Below one full fold chords retain their angular identity and costs from different depths cannot cancel against
   one another, so the sum is honest. This gives (R′): `v(G) ≤ 4N + n + E_{\min} + κ(j) + (n − ν′_{\max})`, hence `G ≠ 0`.

**Why it is believed.** Steps 1–3 are theorems. Step 4 is the mechanism of every tie-break found so far, each proved as a
Lucas rule, and its endpoint, the unit Wronskian at the root, is proved for the hole-free alphabet. Step 5 is exact with
negative slack in every case checked at `n = 64` and `128`, including couple-rich sets, and its mechanism, identity preserved
below the carry, is the uniform interference rule of §1. The smooth reason behind the whole thing is the one in the picture:
bounded degree bounds the depth of any conspiracy, and the configuration has no symmetry that could force one at the carry.

**Where it is not a proof.** Two places. (a) Step 4 for mixed Hasse orders and three or more twins is a reading, not a theorem;
and for the hole alphabet the root Wronskian is not a unit (§48.3), so the regress may end one carry deeper than the hole-free
count. (b) Step 5 assumes the costs of successive differences add without a tie *between routes*: two different ways of sliding
to the same Hasse order with equal total cost tie again, and that second-level degeneracy is exactly the open route comparison
of §48.5. If such route ties can stack to a full carry, (R′) could fail by one carry and the argument would need the next digit.
The exact data say they do not stack, and the symmetry test of Theorem B says a stacked tie would need the leading pattern to be
invariant under a turn that admissibility forbids. That is the one statement to prove. **The prize is not proved.**

## 10. The classical form: the certificate is the aliasing of four Chebyshev coefficients `[P]` identities, `[M]` check

*Setting as in the main draft §2 and §10.1 (`DRAFT_refl4_20261002.md`): nodes `x_k = \cos θ_k`, `θ_k = (2k+1)π/2N`, the roots of
`T_N`, `16 \mid N`, `H = N/2`; agreement set `K` of `H + 1` nodes, error set `E` its complement, `|E| = H − 1`; the sheet
`σ = \operatorname{sign}T_H` on the nodes; `J_K` the interpolant of `σT_4` on `K`, degree `≤ H`; `K` is a certificate iff
`J_K(c_0) = J_K(−c_0)`, `c_0 = \cos π/4` (§10.1). Scratch check `aliasing.py`; harness claim 9.*

- **The sheet is a polynomial on the nodes.** `T_H(x_k) = \cos((2k+1)π/4) = ±1/\sqrt2`, so `σ = \sqrt2\,T_H` exactly on the nodes.
- **Interpolating on `K` is interpolating on everything.** With `W_E` the error locator, `ℓ^K_x = ℓ^{\rm all}_x·W_E(x)/W_E(X)`, and
  `σT_4W_E` vanishes on `E`, so `J_K = I[\sqrt2\,T_HT_4W_E]/W_E` with `I` the full-set interpolant of degree `≤ N − 1`.
- **The full-set interpolant is reduction modulo `T_N`.** `F := \sqrt2\,T_HT_4W_E` has degree `N + 3`, so `I[F] = F − T_N·q` with `q`
  a cubic. By `T_{N+j} = 2T_jT_N − T_{N−j}` and `T_HT_4 = (T_{H+4} + T_{H−4})/2`, only the four top Chebyshev coefficients
  `w_{H−4}, …, w_{H−1}` of `W_E` overflow:
  > `q = \tfrac{\sqrt2}{4}\big[w_{H−4} + 2w_{H−3}T_1 + 2w_{H−2}T_2 + 2w_{H−1}T_3\big]`.
- **At the holes** `T_N = T_H = 1`, `T_4 = −1`, `T_2 = 0`, so `J_K(±c_0) = −\sqrt2 − q(±c_0)/W_E(±c_0)`, and with `P_± := W_E(±c_0)`:
  > **certificate `⟺` `q(c_0)/P_+ = q(−c_0)/P_−` `⟺` `w_{H−4}\,(P_+ − P_−) = \sqrt2\,(w_{H−3} − w_{H−1})\,(P_+ + P_−)`.**
  
  Writing `P_± = b ± \sqrt2\,a` (the Pell vector of the error locator at the holes): **`w_{H−4}\,a = (w_{H−3} − w_{H−1})\,b`.**
  `[M]` `200` random error sets at `N = 32`, relative error `< 10^{−6}` against the direct interpolant.
- **Reading.** The level enters only as Chebyshev aliasing: four modes of degrees `N, …, N + 3` fold back onto degrees `N − 3, …, N`,
  and `T_2(c_0) = 0` silences one of them, leaving three, the alphabet's trio. The products `P_±` are the chords from the error
  nodes to the two deep holes, and the full polygon's product is `W_{\rm all}(±c_0) = T_N(c_0)/2^{N−1} = 2^{1−N}`, a pure power of
  `2`: `P_±(E)·P_±(K) = 2^{1−N}`. That is the origin of the whole `2`-adic rigidity in one line. The main draft's descent (§3)
  removes the full orbits from this relation and leaves the unpaired pairs, where `Q_1 = e_1a + b` and `Q_2 = e_3a + e_2b` are
  the images of the two sides.
- **Status.** The identities are `[P]`; the exact property needed is that the relation never holds for a non-even `K`, and this
  note does not prove it. **The prize is not proved.**

## 11. Norm spaces, the Newton polygon as the tower, zonotopes `[D]` with `[P]` facts

- **Two norm spaces.** (i) Archimedean: the clock signal in `ℓ^p`. `p = 1` is the budget (`|G| ≤ ‖Φ‖_1`), `p = 2` is Parseval,
  Hausdorff–Young sits between. Over the twins the power means form a convex family in `p`, and the `2`-adic depth is the
  `p → 0` member: `2^{v(G)/n}` is the geometric mean of the twins' sizes when no odd prime divides the norm. Jensen's chain
  geometric `≤` quadratic `≤` max is the product formula; it bounds the depth of a nonzero certificate and never excludes zero.
  (ii) Non-archimedean: the Gauss norm `V_λ(f) = \min_j(v(f_j) + jλ)` on series is a valuation (Gauss's lemma): products are
  exact Minkowski sums of polygons, sums obey the ultrametric triangle inequality `V(f+g) ≥ \min` with equality off ties. Every
  inequality in the problem is sharp except at ties, and because the residue field is `\mathbb F_2` equal-size terms always tie.
  **The problem lives in the equality case of the ultrametric inequality**, which no inequality decides; an identity must.
- **The polygon is the tower.** For one shape `K` the series `𝒢(s) = g_K(1+s)` is fixed and the level is the slope: level `n` is
  slope `−1/n`, the collapse is `λ → ∞`, infinity is `λ → 0`. `[P]` An edge of slope `−1/n` joins `(j, v)` to `(j + kn, v − k)`:
  an accident is two coefficients `n` apart in index and one carry apart in valuation, aliasing as a carry. Admissible `K` at
  level `n` is admissible at every level `≥ n`, so (Core₂) for `K` is one of a chain of statements at slopes `−1/n, −1/2n, …`,
  true at `λ → 0` (bottom edge at height `1`, the beats theorem) and for all small `λ` (level-free). Truncating to the prize is
  walking the polygon from the bottom edge back to slope `−1/n`.
- **Committees are zonotopes, and admissibility makes them flat at the prize.** `[P]` A chord series `1 + (1+s)^Δ` has one edge, of
  slope `−1/ν`, `ν = 2^{v_2Δ}`; a committee's polygon is the Minkowski sum of ten chord segments, five hole segments of slope
  `−1/4`, and the content; all its edges are at dyadic slopes, and admissibility (`ν ≤ n/2` for every pair) makes them all
  steeper than `−1/n`. So the lower hull of the union of committee polygons has **no edge at any slope in `[−2/n, 0)`**: every
  committee, and their hull, is clean at every level `≥ n`. The certificate's polygon is the polygon of the **sum**, which lies
  above that hull wherever leading coefficients cancel. (Core₂) says the sum's polygon acquires no edge of slope `−1/n`; (R′) says
  it stays within one carry above the hull there.
- **The swap law is one line of convex geometry.** Two committees that differ by one seat swap have zonotopes that differ in one
  segment; their leading coefficients are equal mod `π`, so the sum follows the shared vertices and rises by exactly the length of
  the differing segment, the chord between the twin seats (§39.2). For `k` independent swaps the `2^k` committees sum to the
  hull shifted by the Minkowski sum of the `k` difference segments: excess `= Σ` of the `k` chords, which is the sum rule for
  independent swaps. Products never tie; the remaining case is dependent swaps, where the difference segments themselves have
  equal length and the second-order differences tie, which is the Lucas rule of §46 and the open mixed-order case.
- **Induction.** Over the tree, by Minkowski sums (exact). Over `N`, by Laplace expansion along a new pair (three families:
  zero, one or two new members in the committee), which is the slicing induction of the theorems lane. The one statement left
  in this language: at slope `−1/n` the sum's polygon rises above the hull by less than one carry plus the couple cost, i.e. the
  parity at the hull's vertex becomes odd before the index has moved by `n`.

## 12. The fundamental object: a spin character of a fixed staircase, in any odd number of variables `[D]` with `[P]` identities

*Literature attributions marked (lit., to verify) are quoted from memory, as the discussion note's convention requires. §27.3 of the
discussion note already identifies `G/∏c` as Okada's generalised Schur `P`-function with the border `(1, c, σ^{−1}, σ, 1/c)`; this section
takes the hole-free case to its classical name and reads "`5` is just odd" from it.*

- **Nimmo's Pfaffian formula** (lit., to verify; Macdonald III.8, Nimmo 1990). For a strict partition `λ` padded with zeros to `ℓ ≡ N \pmod 2`,
  > `\mathrm{Pf}\begin{pmatrix}\big(\tfrac{x_i − x_j}{x_i + x_j}\big) & (x_i^{λ_k})\\ −(x_i^{λ_k})^T & 0\end{pmatrix} = ∏_{i<j}\tfrac{x_i − x_j}{x_i + x_j}\;P_λ(x_1, …, x_N)`,
  
  `P_λ` the Schur `P`-function. The hole-free alphabet is the symmetric window `(x^{−2}, x^{−1}, 1, x, x^2)`.
  `[X]` (2026-10-09, later the same day) The first version of this section claimed that the gauge `x^2` turns this into the border
  `(x^4, …, 1)` and hence that the hole-free certificate is `P_{(4,3,2,1)}` up to a monomial. That is true only for `N = 5`, where the
  border is square and the Pfaffian is a determinant; for `N = 7` the ratio of the two bordered Pfaffians is not constant (scratch
  `laurent.py`: `0.027 + 0.002i` at a random point). Scaling rows of a non-square border is not a factor of a Pfaffian. The correct
  statement is:
  > **the hole-free certificate is, up to the Schur Pfaffian product, Okada's generalised Schur `P`-function with the Laurent
  > staircase border `(x^{−2}, x^{−1}, 1, x, x^2)`**, written `P^L_δ` below (§27.3 of the discussion note has the hole-ful version),
  
  one fixed symmetric Laurent polynomial in which `N` is only the number of variables. `[T]` At chiral configurations the ordinary
  cousin `P_{(4,3,2,1)}` and `P^L_δ` have equal valuations in `32` of `33` sets computed (`N = 5, 7, 9`, `n = 64`), and differ on the
  two-couple set `(73, 61, 113, 57, 105, 89, 53)`: `v(P^L_δ) = 144`, `v(P_{(4,3,2,1)}) = 160`, both with `E_{\min} = 64` and four cheapest
  committees. So the cousin shares the leading structure (parity law) but not the deep tie-breaking; the valuation facts of §13 are
  about the cousin until recomputed for `P^L_δ`. The branching rule does transfer (§15).
- **Why `5`, why odd.** `[P]` A bordered skew matrix `\begin{pmatrix}K & V\\ −V^T & 0\end{pmatrix}` with `V` square has Pfaffian `±\det V`
  whatever `K` is. With `N = 5` points the border is square, so `P_{δ_5}(x_1..x_5) = ±\det(x_i^{4−j})/∏\tfrac{x_i−x_j}{x_i+x_j} = ∏_{i<j}(x_i + x_j)`:
  the five-point chord-to-antipode product is the staircase Schur `P`-function in exactly as many variables as rows. The `5` is
  the number of rows of the staircase, which is the number of modes `−2, …, 2` of the quadrupole, and the border must have the
  parity of `N` for the skew matrix to have a Pfaffian at all. So "`5` is just odd" is exact: `N` is any odd number of variables,
  `5` is the fixed height of the staircase.
- **Free fermions.** A Pfaffian is a sum over perfect matchings. Here: choose five points to pair with the five letters (the
  committee) and match the remaining `N − 5` points among themselves with the propagator `(x_a − x_b)/(x_a + x_b) = i\tan(½∠_{ab})`.
  Wick's theorem is the committee expansion `\mathrm{Pf} = Σ_S ± \det(B_S)\,\mathrm{Pf}(K_{S^c})`, and Schur's Pfaffian evaluates the
  outsider matching as `∏_{a<b∉S}(x_a − x_b)/(x_a + x_b)`. The certificate is a five-point correlation function of free fermions on
  the configuration. Modulo `2` the propagator is `1` and `\mathrm{Pf}` of the all-ones skew matrix is `1`, so the shadow is
  `Σ_{|S|=5}\det(B_S)`: the exterior jet of §45, now from first principles.
- **Hall–Littlewood at `t = −1`.** `P_λ(x) = P_λ(x; −1)` (lit., to verify). The antipode is the parameter: the Schur kernel is
  `∏(x_i + x_j)/(x_i − x_j)`, the Hall–Littlewood kernel at `t = −1`. Schur `P`- and `Q`-functions are the spin characters of
  Schur's 1911 theory of the projective representations of `S_N`, which live on the double cover; the quarter turn, a square root of
  the half turn, is the spin structure, and chirality is the choice of lift.
- **Tableaux.** `P_{δ_5}(x_1..x_N)` is the generating function of shifted semistandard tableaux of shape `(4, 3, 2, 1)` with entries in
  `[N]`: a polynomial of degree `10`, every exponent in `[0, 4]`, positive integer coefficients. These are the hole-free universal
  monomials with their weights, which explains the exponent box `[−4, 4]` of §1 and makes the wound counts of §1 the clock
  histogram of tableau weights. An accident is an antipodally balanced histogram of shifted tableaux.
- **Branching is the induction on `N`.** `P_λ(x_1..x_N) = Σ_μ 2^{a(λ/μ)}\,…\,P_μ(x_1..x_{N−1})x_N^{|λ/μ|}` over shifted horizontal strips
  (lit., to verify): adding a point is the branching rule, and **the powers of `2` in the branching coefficients are the carries**.
  The slicing induction of the theorems lane (Θ5.2) is this rule applied twice.
- **(Core₂), hole-free, in one sentence** `[C]`:
  > **the staircase spin character `P_{(4,3,2,1)}` does not vanish at any chiral, antipode-free configuration of `2`-power roots of unity.**
  
  For `N = 5` it is the antipodal Weyl denominator and the statement is admissibility itself. For larger `N` it is a character,
  not a denominator, and characters do vanish at some elements of finite order; the claim is that this one does not at chiral
  ones. The holes deform two columns of the border (`c = x^{−2}(x^4 + 1)` and `1/c`), which is Okada's generalisation (§27.3), and
  §38 shows the deformation does not move the leading coin.
- **Why this is the fundamental framing.** Nothing in it mentions a level, a digit, a family or a census. The level enters only as
  the field the variables live in; the `2`-adic structure enters only through the branching coefficients and the antipode
  parameter `t = −1`; and the whole committee machinery is Wick's theorem for one Pfaffian. The question becomes a question
  about one classical symmetric function at torsion points, with the Weyl-denominator case (`N = 5`) as its base and the
  branching rule as its induction. **The prize is not proved.**

## 13. The branching recursion: every even configuration is four virtual antipodes `[T]` / `[D]`

*Computed for the ordinary staircase `P_{(4,3,2,1)}` (see the correction in §12). The branching identity below holds verbatim for the
Laurent certificate `P^L_δ` with all coefficients `+1` (§15, `[T]` to `10^{−15}`), and the valuations of the two agree in every case
computed, so the structural reading applies to the certificate itself.*

*Harness `experiments/o026gq_schur_p_branching.py` (a few seconds): Schur `Q`-functions from Schur's Pfaffian in two-row `Q`'s, `P = Q/2^ℓ`;
the sixteen shapes are the strict partitions inside `δ = (4,3,2,1)`, the subsets of `\{1,2,3,4\}`, which are the sixteen unit orbits of §8.*

- **The staircase branches with unit coefficients** `[T]` (polynomial identity to `10^{−12}`):
  > **`P_δ(X ∪ y) = P_δ(X) + y\,P_{432}(X) + y^2P_{431}(X) + y^3P_{421}(X) + y^4P_{321}(X)`,**
  
  the sum over the staircase with one part removed. (The general one-variable branching coefficients inside the staircase are `1, 2, 4`,
  recovered numerically; only the staircase itself has all coefficients `1`.) Also `[T]` **`P_{421} = e_1·P_{321}`** exactly, in any
  number of variables.
- **The new point is heard only through ties** `[P]` from the identity. `y^j` is a unit, so the five candidate valuations for
  `P_δ(X ∪ y)` are those of the five sub-staircase functions of `X` and do not depend on `y`. If the minimum were attained an odd
  number of times, `v(P_δ(X ∪ y))` would be independent of where the new point sits. It is not (the tree energy depends on every
  chord), so the minimum is always attained an even number of times, and the entire dependence on the new point enters through
  the second digit of an even tie. `[T]` In every case computed the tie is even: at even `|X|`, `v(P_δ(X)) = v(P_{321}(X))` (12 of 12
  sets at `n = 64`, `|X| = 4, 6, 8`); at odd `|X|`, the four removed-part shapes tie (35 of 36 scratch cases).
- **Virtual antipodes.** Dividing by `P_{321}(X)` at even `|X|`:
  > `P_δ(X ∪ y) = P_{321}(X)\,\big(y^4 + e_1(X)\,y^3 + b_2\,y^2 + b_1\,y + a_0\big)`, `a_0 = P_δ/P_{321}` a unit, `b_1 = P_{432}/P_{321}`, `b_2 = P_{431}/P_{321}` of positive valuation.
  
  The quartic is monic with unit constant term, so its four roots `−z_1, …, −z_4` are the **virtual antipodes** of `X`: the next point
  is forbidden exactly when it is antipodal to a virtual point. The virtual quadruple `Z(X)` has `e_1(Z) = e_1(X)`, `e_4(Z) = a_0`,
  `e_2(Z) = b_2`, `e_3(Z) = b_1`. For `|X| = 4` it is `X` itself (`P_δ(X∪y) = ∏_{a<b}(x_a + x_b)∏_a(y + x_a)`), which is the five-point
  theorem; for `|X| ≥ 6` the virtual points are algebraic over `\mathbb Q(ζ)` with denominators dividing `P_{321}(X)`.
  > **(Core₂), hole-free, in this language:** *no admissible chiral point is the antipode of a virtual point of an admissible even
  > configuration.*
- **Why this is the fundamental form of the one-point reduction** (§37). The certificate has degree four in each point because the
  staircase has four removable parts; the quartic's coefficients are the four sub-staircase characters; and the induction on `N` is
  literally the branching rule. The whole configuration `X` is summarised, for the purpose of placing one more point, by four
  numbers, and admissibility of the new point is a statement about those four numbers against the clock.
- **The gap.** Locating `Z(X)`: for `|X| = 4` the virtual points are the points; for `|X| ≥ 6` one needs that `Z(X)` never contains a
  chiral admissible antipode, which is (Core₂) itself one size down plus the second digit of the tie. What the recursion contributes
  is uniformity: the same quartic, the same four characters, at every `N`. **The prize is not proved.**

## 14. The problem in linear algebra `[D]`

- **Three subspaces of `\mathbb C^N`** (the code picture, main draft §2, §10.1). The code `C` (polynomials of degree `≤ H − 2` on the `N`
  Chebyshev nodes, dimension `H − 1`), the error coordinate space `C_E` (functions supported on the `H − 1` error nodes), and the
  target line `Π = \{ϱ_0 + γϱ_1\}` (the family `ϱ_γ`). `C ∩ C_E = 0` (degree `≤ H − 2` cannot vanish on `H + 1` nodes), so `C ⊕ C_E` has
  codimension `2`; a close codeword exists iff `Π` meets `C ⊕ C_E`, two conditions against one parameter: one determinant, the
  certificate. Dually, `(C ⊕ C_E)^⊥` is the two-dimensional space of dual codewords vanishing on `E`, `\{W_E·s\}` with the low Chebyshev
  modes removed, and the certificate is the `2 × 2` Gram determinant of `ϱ_0, ϱ_1` against it. Dimension counting says a `2`-plane and a
  codimension-`2` subspace meet trivially in general position; the whole content is that the Klein-structured node sets never put them
  in special position. That is why the problem is Diophantine and not linear.
- **A bordered skew form** (§27, §30, §45). On `\mathbb C^N` take the Cauchy skew form `K_{ab} = (x_a − x_b)/(x_a + x_b)`. Because `N` is
  odd the form is degenerate with a kernel line `κ`, `κ_a = ∏_{b≠a}(x_a + x_b)/(x_a − x_b)` (Schur). Border it by the five harmonic
  vectors `(c, 1/x, 1, x, 1/c)` sampled at the points. The certificate is the Pfaffian of the bordered form on `\mathbb C^{N+5}`, and it
  vanishes exactly when the five harmonics, together with the kernel line, span a subspace that is **isotropic** for the form
  (block-isotropy, §30). Wick's theorem is the Laplace expansion into `5 × 5` minors `\det(V_S)` weighted by the Schur Pfaffians of the
  complements. In the fermion reading, isotropy is screening.
- **DFT minors.** With `x_s = ζ^{k_s}` the alternant `[x_s^m]` is the submatrix of the `2n`-point DFT matrix with rows the chiral
  exponents and columns five consecutive modes. Chebotarev's theorem (every minor of a prime-order DFT matrix is nonzero) fails at
  `2`-power order because antipodal rows agree on even columns; our minors are Vandermondes in consecutive modes and never vanish;
  the issue is their weighted sum. (Core₂) is a Chebotarev-type statement for one specific linear combination of minors.
- **Over the valuation ring: lattices and Smith form.** Over `\mathbb Z_2[ζ]` a determinant is a lattice index, `v(\det) = Σ` of the
  elementary divisors. The dyadic tree is a sequence of **unipotent column operations**: Taylor expansion at a cluster centre replaces
  point columns by Hasse-derivative columns without changing the determinant (§45), and makes the alternant block-triangular, cluster by
  cluster, with diagonal blocks the Wronskians of the five harmonics at the cluster's Hasse orders (§48). Lucas decides which blocks are
  units. For a single committee (a `5 × 5` alternant) this gives `v = Σ_{s<t}ν_{st}` exactly: the Smith normal form of a Vandermonde over
  a DVR is read off the chord valuations. For the Pfaffian, a sum of such determinants, the question is the Smith form of the
  **compressed** object, the `5 × 5` Gram–Pfaffian of the harmonics against `K` on `κ^⊥`, and (R′) is the statement that its elementary
  divisors exceed the committee prediction by at most one carry.
- **What "the hard case" is, in these terms.** The matrix is tall and thin: `N` rows, five effective columns after the kernel. Many
  points means many clusters competing for the same five Hasse-order columns (the pigeonhole of §45, §48). A tie is two clusters
  whose leading Hasse columns have equal valuation, a rank deficiency modulo `π^k` that is resolved only at the next Hasse order.
  Linear algebra over a field says the matrix is nonsingular in general position; linear algebra over the valuation ring says it is
  *nearly* singular, with elementary divisors summing to the tree energy, and asks exactly how nearly. An accident is exact
  singularity; (R′) is the bound on the near-singularity, uniform in the number of rows.

## 15. The ladder of odd alphabets: `5` is one rung `[T]` / `[P]` identities / `[C]`

*For odd `m = 2r + 1` let `G_m(X) := \mathrm{Pf}\begin{pmatrix}K & V_m\\ −V_m^T & 0\end{pmatrix}` with `K` the Schur kernel and `V_m = (x^j)_{j=−r..r}`
the symmetric window of `m` modes, and `P_m(X) := G_m(X)/∏_{a<b}\tfrac{x_a − x_b}{x_a + x_b}`, a symmetric Laurent polynomial. `m = 5` is the
hole-free certificate; `m = 2^s + 1` is the natural alphabet of the reflection problem at level `2^s`. Scratch `ladder.py`,
`laurent.py`, `laurent_exact.py`; harness `o026gq` claims 5–8.*

- **The diagonal is the Weyl denominator.** For `m = N` the border is square and `P_N(X) = ∏_{a<b}(x_a + x_b)·∏x_a^{−r}`: nonzero iff no
  antipodes. Every odd `N` has this base; `5` is not special here either.
- **The first rung is the constant `1`** `[T]`, `[P]` by a classical identity: `P_1(X) = Σ_a∏_{b≠a}(x_a + x_b)/(x_a − x_b) = 1` for `N` odd
  (the signs of the Pfaffian expansion cancel against the ordering signs of the kernel product). So the ladder starts at a function
  that never vanishes, for every `N`.
- **The pair recursion** `[T]` (relative error `10^{−15}`, `N = 7`, `m = 1 → 3 → 5`), by Laplace expansion of the Pfaffian along the two
  outermost border columns:
  > **`G_{m+2}(X) = Σ_{a<b}(−1)^{a+b}\,\big(x_a^{r+1}x_b^{−(r+1)} − x_b^{r+1}x_a^{−(r+1)}\big)\,G_m(X ∖ \{a, b\})`,**
  
  equivalently `P_{m+2}(X) = Σ_{a<b}u_{ab}\,w^{(r+1)}_{ab}\,P_m(X ∖ \{a,b\})` with `u_{ab}` unit cross-ratios and
  `w^{(r+1)}_{ab} = (x_a^{2(r+1)} − x_b^{2(r+1)})/(x_ax_b)^{r+1}` the chord at the `2(r+1)`-th harmonic, of valuation
  `2^{1 + v_2(r+1)}·ν_{ab}` (capped at the carry). Climbing the ladder `1 → 3 → 5 → 7 → 9` uses harmonics `2, 4, 6, 8` with `2`-adic
  weights `2ν, 4ν, 2ν, 8ν`: the Kummer pattern of the lowest set bit is built into the ladder, not imposed on it. Unrolled, `P_{2r+1}`
  is a sum over partial matchings of `r` pairs labelled by the harmonics `1..r`, each term a product of harmonic chords times a unit;
  like the symmetrisation formula of §13 this is an additive basis in which the ultrametric sibling symmetry forces cancellations, so
  it is a mechanism, not a leading-term basis.
- **The branching in `N` holds for the Laurent certificate with all coefficients `+1`** `[T]`:
  `P^L_δ(X ∪ y) = Σ_{j=−2}^{2}y^j\,P^L_{δ∖j}(X)` (relative error `10^{−15}`), where `P^L_{δ∖j}` is the generalised `P` with the window
  missing mode `j`. So everything in §13 (candidate valuations independent of the new point, information carried by even ties, four
  virtual antipodes) is a statement about the certificate.
- **Committee expansion sign** `[T]`: `\mathrm{Pf} = Σ_{|S|=m}(−1)^{Σ_{s∈S}s}\det(V_S)\,\mathrm{Pf}(K_{S^c})` with `0`-indexed positions, which
  gives the exact hole-free certificate in `\mathbb Z[ζ]` after clearing the denominators `∏(x_a + x_b)`.
- **The statement for all odds** `[C]`:
  > **`T(m, N)`: for odd `m ≤ N` and every chiral antipode-free configuration `X` of `N` points of `2`-power order, `P_m(X) ≠ 0`.**
  
  `T(N, N)` is admissibility, `T(1, N)` is the identity `P_1 = 1`, `T(5, N)` is hole-free (Core₂). The two recursions move in the
  plane: branching changes `N` by one, the pair recursion changes `(m, N)` by `(2, 2)` along lines of constant `N − m`. The proof the
  user is asking for would be an induction in which the base is a whole line (`m = 1`) or the diagonal (`m = N`), both trivial, and
  the step is one of these two recursions with the parity law as the only arithmetic input. **The prize is not proved.**

## 16. Eigenvectors and eigenvalues: `2`-adic against the prize prime `[P]` classical / `[T]` / `[D]`

*Scratch `gauss.py` (`n = 64`): the DFT restricted to functions on the odd residues of `\mathbb Z/n` is diagonal in the Dirichlet characters,
`F\chi = g(\chi)\,\bar\chi` with `|g(\chi)|^2 = n` for the `16` primitive characters, and `F\chi = 0` for the `16` imprimitive ones.*

- **The operators.** On functions on the clock: the shift `T` (rotate the configuration), the modulation `M` (multiply by `ζ^e`), the
  DFT `F` (with `FTF^{−1} = M`), the Galois dilations `D_c: e ↦ ce` for units `c`, and the fold `Φ: e ↦ 2e` (squaring). `F` and `D_c`
  commute up to `c ↦ c^{−1}`; the fold commutes with the dilations. The certificate's wound counts live on the corners `≡ 2 \pmod 4`
  of the `2n`-clock, i.e. after halving on the **units** of `\mathbb Z/n`, and the twins are the values of their DFT at unit frequencies.
- **Eigenvectors of the DFT on units: Dirichlet characters.** For `\chi` modulo `n = 2^M`: `F\chi = g(\chi)\bar\chi` if `\chi` is
  primitive, with `g(\chi)^2 = \chi(−1)\,n`; and `F\chi = 0` if `\chi` is imprimitive, because the inner sum over a coset of `1 + 2^j\mathbb Z`
  is a full sum of `2^{M−j}`-th roots of unity. So the unit-DFT has rank `n/4`, its image is spanned by the primitive characters, and
  > **its kernel is the span of the imprimitive characters, which is exactly the space of functions invariant under `m ↦ m + n/2`: the
  > accident space.** An accident is the wound counts having no primitive component.
  
  Equivalently, the twin-function `c ↦ G(ζ^c)` is `Σ_{\chi\ \rm prim}\hat u(\chi)g(\chi)\bar\chi(c)`, a Lagrange resolvent expansion: the
  resolvents `\hat u(\chi)` are the Galois eigencoordinates of the certificate, and `G` vanishes at one chiral twin iff all of them vanish.
- **Eigenvalues of the full DFT.** `F^2 = 2n·R` (`R` the reversal) and `F^4 = (2n)^2`, so the eigenvalues of `F/\sqrt{2n}` are the four
  quarter turns `±1, ±i`, with the classical multiplicities. The Fourier transform *is* a quarter turn of the time–frequency plane;
  the quarter turn of the configuration (`x ↦ ix`, a shift by `n/2` on the clock) is conjugate under `F` to the modulation by `i^c`.
- **The fold is nilpotent.** On frequencies `c ↦ 2c` sends every odd bin down its band `c, 2c, 4c, …, 0`: one Jordan chain of length
  `M + 1` per odd bin, eigenvalue `0`. The odd bins are the generators of the chains, the even bins their images, the levels are the
  rungs. The certificate reads the generators, the detail coefficients of §1.
- **Changing the prime.** The wound counts are one integer vector; the three places read it through three different matrices.
  - *Over `\mathbb C`:* `F/\sqrt{2n}` is unitary, Parseval holds, and the accident space is the kernel above.
  - *Over `\mathbb F_p`, `p ≡ 1 \pmod{2n}` (the prize prime):* `ζ ∈ \mathbb F_p`, the matrix is the number-theoretic transform, the same
    identities hold (`F F^* = 2n`, Gauss sums `g(\chi)^2 = ±n ≠ 0`), so `F` is **semisimple and nonsingular on the primitive part**. An
    accident at `p` for a fixed configuration is one linear condition modulo `p` on the primitive part of an integer vector that is not
    identically zero: a hyperplane coincidence in a large field, of heuristic probability `1/p`. That is the statistical half of the
    prize, statement (p) of the discussion note §1, and the one-budget inequality says how many such coincidences the `2`-part leaves room for.
  - *Over `\mathbb Z_2[ζ]`:* every root of unity is `≡ 1 \pmod π`, so `F ≡ J` (all ones), rank one, **unipotent**; `\det F` has valuation
    `n^2(M+1)` with a symmetric Smith form (`d_i + d_{2n+1−i} = n(M+1)`), and all eigenvalues `±\sqrt{2n}, ±i\sqrt{2n}` have the *same*
    valuation `n(M+1)/2`. Nothing is visible in the eigenvalues; everything is in the digits, i.e. the Smith form and the Lucas pattern
    of the digit matrices `[\binom{ce}{j} \bmod 2]`. The Gauss sums too all have valuation `nM/2`, so the character basis is as degenerate
    `2`-adically as the clock basis (every character is `≡ 1 \pmod π`). Accidents at `2` are **structural**, decided by the ultrametric,
    not statistical.
- **Inverse.** `F^{−1} = F^*/2n`. Over `\mathbb F_p` it is harmless; over `\mathbb Z_2` it costs one halving per butterfly stage, and the
  integrality of the counts becomes a system of congruences modulo `2n` on the twins (trace conditions). That is the content of
  unitarity at `2`.
- **Reading.** The prize has two halves because one matrix has two natures: generic at `p`, unipotent at `2`. The `2`-adic half is the
  theorem; the `p`-adic half is a count. In the eigenbasis the theorem says: the wound counts of an admissible configuration always
  have a primitive component. In the clock basis it says: they are never half-turn symmetric. These are the same sentence.

## 17. Constraints on a simple proof `[D]`, from two facts already banked

- **Any proof must use that `ζ` is a root of unity.** The Galois lane's exhaustive census at horizon `64` (`REFL4_WHAT_TO_PROVE`,
  correction of 2026-10-04; Lucas note L9) found admissible configurations whose one-variable certificate `g_K(t)` has roots **on the
  horizon circle** `v(t − 1) = 1/n`, not at roots of unity, and none of them is a certificate. So the smooth statement "no zero of `g_K`
  on the prize circle" is false, and every argument that treats `ζ_{2n}` as a generic point of its `2`-adic circle (Newton polygon
  alone, Gauss norm alone, the ultrametric inequality alone, Mahler measure, level-free valuations) cannot finish. The proof must use
  the one extra fact torsion provides: a vanishing sum of `2`-power roots of unity with integer weights is antipodally balanced
  (Lam–Leung). In the language of §1, the proof is about the integer vector of wound counts on the clock, and the `2`-adic machinery is
  only the instrument that measures its near-symmetry.
- **The elegant prime-order proof exists and fails at `2` for exactly our reason.** At prime order Tao's uncertainty principle,
  `|\mathrm{supp} f| + |\mathrm{supp}\hat f| ≥ p + 1`, is equivalent to Chebotarev's theorem that every DFT minor is nonzero, and it is proved
  in a few lines. A function supported on the corners `≡ 2 \pmod 4`, as the wound counts are, has support at most a quarter of the clock, so
  at prime order its transform could not vanish on half the frequencies and the analogue of (Core₂) would be immediate. At `2`-power order
  the uncertainty principle (Meshulam's form) has extremal functions that are indicators of subgroup cosets, i.e. functions periodic under
  a subgroup, and periodicity under the half turn is antipodal balance. So (Core₂) is a **restricted uncertainty principle**: the wound
  counts of an admissible configuration never belong to the extremal class. Any simple proof is a proof that configurations without Klein
  coincidences cannot produce subgroup-periodic wound counts, which is a statement about the map from configurations to counts, not about
  Fourier analysis in general.
- **The simplest exact form of what is left.** By §13 and §15 the certificate for `N` points is `P_{321}(X')` times a monic quartic in the
  last point whose constant term is a unit and whose other coefficients are small; by §3 Theorem C the valuation of any such object is
  content plus the Lucas order of its odd pattern; by the parity law the content and the pattern are those of the cheapest committees
  whenever their number is odd. The single statement that no simple argument has yet produced is that **when the number of cheapest
  committees is even, the regress of ties ends before the wound counts become half-turn symmetric**, uniformly in `N`. Every framing of this
  note (butterfly, zonotopes, branching, virtual antipodes, eigenbasis) restates it; none removes it.
- **What to try that is cheap and in the spirit of a simple proof.** Search the exhaustive censuses (`n = 32`, all `2816` admissible sets
  with `N = 5, 7`; the `N = 5` slice at `n = 64`) for a *single integer statistic* of the wound counts that is never antipodally balanced: a
  corner, a coset sum, a binomial moment of fixed small order, a Dirichlet-character moment of fixed conductor. If one exists at every
  level with a level-free description, it is the candidate for the one-line proof; if none exists below the carry, that is the proof that
  the second digit is unavoidable. **The prize is not proved.**

## 18. The fold as an elementary linear transformation in the smooth domain `[P]` elementary / `[D]`

*Setting of the main draft §2: nodes `x = \cos θ`, the roots of `T_N`; the half turn `x ↦ −x`; the fold `C = T_2(x) = 2x^2 − 1`, which is
angle doubling and sends the `N` nodes two-to-one onto the `N/2` roots of `T_{N/2}`; `H = N/2`; the code is `\{p : \deg p ≤ H − 2\}`; a close
codeword agrees with `ϱ_γ = T_H(x)/T_2(x) + 2γT_{H+2}(x)` on `H + 1` nodes `K`; the holes are the roots `±1/\sqrt2` of `T_2`.*

- **The fold is a Haar butterfly per Klein pair.** On functions of the nodes, `f ↦ (f_e, f_o)` with `f(x) = f_e(C) + x\,f_o(C)`,
  `f_e(C) = (f(x) + f(−x))/2`, `f_o(C) = (f(x) − f(−x))/(2x)`. This is the first decimation-in-time stage of the FFT, written on the smooth
  circle: one `2 × 2` butterfly for each pair `\{x, −x\}`, with the half turn as the twiddle. It is multiplicative in the norm-form way,
  `(fg)_e = f_eg_e + \tfrac{1+C}{2}f_og_o`, `(fg)_o = f_eg_o + f_og_e`, because `x^2 = (1 + C)/2`: the unfolded circle is the quadratic
  extension of the folded one by `x = \sqrt{(1+C)/2}`, and the **Pell vector** of the campaign is this even/odd split evaluated at the hole,
  where `x = ±1/\sqrt2` (so `W(1/\sqrt2) = W_e(0) + W_o(0)/\sqrt2 = b + \sqrt2\,a` up to normalisation).
- **The code splits, the target does not.** `T_H(x) = T_{H/2}(C)` and `T_{H+2}(x) = T_{H/2+1}(C)`, so the target `ϱ_γ` is a pullback from the
  folded circle: purely even. The code splits as `\{p_e : \deg ≤ H/2 − 1\} ⊕ x·\{p_o : \deg ≤ H/2 − 2\}`, two folded codes. **A codeword is even
  iff its odd part vanishes**; the certificate is the condition that a non-even codeword can be close.
- **What the agreement set does, pair by pair.** A Klein pair with both members in `K` gives two equations whose butterfly is
  `p_e(C) = ϱ_γ(C)` and `p_o(C) = 0`: complete butterflies decouple, and force the odd part to vanish at the paired folded points `P`. A pair
  with one member in `K` (an unpaired pair, sheet `s_u = ±1`) gives the single equation `p_e(C_u) + s_ux_u\,p_o(C_u) = ϱ_γ(C_u)`: an incomplete
  butterfly, in which the sheet couples the even and odd parts. **The unpaired pairs are exactly the incomplete butterflies of the first FFT
  stage**, and the campaign's descent through the full orbits is the elimination of the complete ones.
- **An elementary count** `[P]`. The odd part of a non-even close codeword is a nonzero polynomial of degree `≤ H/2 − 2` in `C` vanishing on the
  `e` paired folded points, so it has at most `H/2 − 2 − e = (n_1 − 5)/2` further zeros (using `2e + n_1 = H + 1`). Hence the odd part is
  active, `p_o(C_u) ≠ 0`, at **at least `(n_1 + 5)/2` of the `n_1` unpaired points**, and at each of them the even function `ϱ_γ − p_e` must equal
  `−s_ux_up_o(C_u)` with the configuration's own sheet. For `n_1 = 5` all five are active and `p_o = λW_P`, the main draft's §4.
- **The certificate is a sum over even/odd assignments** `[P]` (Laplace expansion). After eliminating `P` and dividing each row by `W_P(C_u)`
  the system on the unpaired points is the `n_1 × n_1` alternant
  > `\big[\;C_u^j\ (j < \tfrac{n_1−1}{2})\ \big|\ s_ux_uC_u^j\ (j < \tfrac{n_1−3}{2})\ \big|\ Q(C_u)\ \big|\ R(C_u)\;\big]_{u ∈ U}`,
  
  with `Q` the quotient of `T_{H/2+1}` by `W_P` (the `γ` column) and `R` the data. Expanding along the even columns,
  > **`G = Σ_{A ⊔ B = U,\ |A| = (n_1−1)/2} ±\ \mathrm{Vand}_C(A)\ ·\ \det\big[s_ux_uC_u^j\ |\ Q\ |\ R\big]_{u∈B}`:**
  
  the unpaired points are assigned even or odd roles; an even committee `A` contributes the Vandermonde of its **folded** coordinates,
  `∏_{a<a'∈A}(C_a − C_{a'}) = 2^{\binom{|A|}2}∏(x_a − x_{a'})(x_a + x_{a'})`, chord times antichord, i.e. the chords of the next octave; an odd
  committee `B` contributes the sheet-weighted block. This is the committee structure of §1 with the fold made explicit: decimation in time
  assigns each point to the even or the odd half of the alphabet.
- **What this does and does not give.** It gives the even/odd mechanism of every tie in elementary terms, the origin of the Pell vector,
  the lower bound `(n_1 + 5)/2` on active sheets, and the folded Vandermonde as the weight of the next octave, with `v(C_a − C_{a'}) = 2ν_{aa'} + n`
  (the fold doubles the chord and adds the carry). It does **not** close a recursion down the tower: the odd block `[s x C^j | Q | R]_B` is not
  the folded problem for `B` (its two data columns are not the folded target and parameter), so "a non-even close codeword at one level
  yields one at the level below" is not a consequence of this expansion. Closing that is the structural version of the sum rule.
  **The prize is not proved.**

## 19. Rigidity: the valuation mostly sees only the fold, and saturation is completely rigid `[T]` / `[D]`

*Harness `experiments/o026gr_lift_rigidity.py` (about a minute). `G` exact in `\mathbb Z[ζ_{2n}]`; `v(G) = n·c + \mathrm{ord}` by Theorem C.
Scratch: `census_fast.py`, `dense.py`, `lifts.py`, `lifts2.py`.*

- **The level-32 census is rigid for seven points.** All `1024` admissible `7`-sets at `n = 32` have `v(G) = 140`: content `4`, Lucas order
  `12`, odd pattern of size `4`, `E_{\min} = 64`, an even number of cheapest committees, excess exactly `16 = n/2`. At `n = 32` seven points
  occupy seven of the eight chiral classes, the prize rate in miniature, and the certificate's size is a constant. (The `1792` five-point
  sets obey the five-point lemma with `v ∈ \{116, 124, 132\}`, as they must.)
- **Saturation at level 64 is rigid.** With `N = 15` of the `16` chiral classes occupied, `v(G) = 268` for every missing class and every
  choice of lifts (`16 × 12` samples): excess `80 = n + 16` over the baseline `4N + n + E_{\min} = 188`, the maximal excess seen in the
  organising note's data, now as a constant. Galois conjugation permutes the missing classes transitively, which explains the
  class-independence; the lift-independence is the content.
- **The valuation depends only on the classes mod `n`, i.e. on the fold `X^2`, for every couple-free set tested, and for most others.**
  `[X]` The first version of this bullet claimed lift-independence for all sparse sets; the harness caught a two-couple `7`-set at `n = 64`,
  `(5, 21, 25, 33, 37, 53, 61)`, with values `204` and `228`. Corrected statement: for `N = 5, 7, 9` at `n = 64`, every couple-free class set
  tested gives one value of `v(G)` over all `2^N` lifts; sets with couples are lift-independent in most samples (`N = 5`: all `40`; `N = 7`:
  `39` of `40`; `N = 9`: all `40`) and lift-dependent in a few couple-rich ones.
  Reading: flipping a lift sends `x_a ↦ −x_a` and changes `G` by `2G_o(x_a)` (twice the odd part in that point), so `v(G)` is lift-independent
  exactly when `v(G) < n + v(G_o)`: the odd part in each point sits at least one carry minus the depth below the whole. All of the tree
  energy, the parity count and (R′)'s right-hand side are functions of the classes alone, so this is the statement that the second digit
  usually is too.
- **The exceptions are couple-rich.** At `n = 64`, `N = 13`, the class set `(1, 5, 9, 13, 21, 25, 29, 33, 37, 41, 45, 53, 61)` (six couples,
  ten eighth-turn pairs) takes the values `252, 268, 276` over the lifts; other six-couple sets range up to `308`; at `N = 11` the lift-dependent
  sets all have four couples and eight eighth-turn pairs. Lifts enter only through the deepest ties, the couple slots, consistent with the
  couple cost `κ(j)` of (R′) being the only lift-sensitive term. Saturation, with seven couples, is rigid again because every couple slot is full.
- **Why this matters for a simple proof.** The hard case was supposed to be the prize rate, `N ∼ n/4`. At the two ends tested, `N = 7` of `8`
  at `n = 32` and `N = 15` of `16` at `n = 64`, the certificate's valuation is a single number, independent of everything but `n` and `N`. The
  difficulty is in the middle, in couple-rich sets that are neither sparse nor saturated. A structural proof should therefore aim at the
  statement "`v(G)` is a function of the fold `X^2` up to the couple cost", which is an induction down the tower by the even/odd butterfly of
  §18 with the couples as the only carried data; the saturated case is its base, and it is a constant. **The prize is not proved.**

## 20. The renormalisation proof, attempted in words, parametric in the generation `[D]` / `[P]` pieces / `[C]` the closure

*Objects as in §15 and the parametric construction: generation `s`, horizon `n = 2^M`, hole polynomial `T_s = x^{2^s} + 1` with `T_{s+1} = T_s∘φ`,
`φ(x) = x^2`, kernel `K_s = K_0∘φ^s` (Schur kernel of the `s`-fold), window `W_s` of `2^s + 1` modes, `G̃_s = \mathrm{Pf}[K_s | W_s]`. The level turn
`ζ_{2^s}` is the deck transformation of generation `s`. Every statement below is made for all `s`, `N`, `n` at once.*

- **The renormalisation step** `[P]`. `G̃_{s+1}(X) = Σ_{|S| = 2^s}ε(S)\,A_S(X)\,G̃_s((X ∖ S)^2)`: the odd modes choose a committee at the current
  generation, the even modes are the whole problem one generation down on the folded complement, and `A_S` is a Vandermonde of the
  folded committee, a product of chords. This is exact, and it is the only operation the proof uses.
- **The fixed point** `[P]`. `G̃_0` is the Schur Pfaffian bordered by the single mode `1`, which is the kernel product times the constant `1`.
  It is a product of unit ratios, nonzero on every configuration without antipodes, and its unit is known to all orders.
- **The renormalised hypothesis** `H(s)`. For every configuration `Y` in the domain of generation `s` (no pair deeper than its horizon over
  `2^s`): the valuation of `G̃_s(Y)` is the least chord energy of a nested committee, the leading unit is known modulo one carry, and the
  same two facts hold for the Hasse jets of `G̃_s` along the tree of `Y` up to order `2^s + 1`, the dimension of the window. In words: the
  certificate and its derivatives along the tree are known to two digits, size and leading unit modulo one carry.
- **The step from `H(s)` to `H(s+1)`.** Each term of the renormalisation step has valuation the chord energy of `S` plus the valuation of the
  folded complement, both known; the least is attained by the cheapest committees. *Odd count:* the leading units add to a unit (the residue
  field has one nonzero element), so `H(s+1)` holds with the unit read off. *Even count:* the leading units cancel. The cheapest committees
  then come in sibling families, differing by points of one deep cluster, and the difference of two sibling terms is a divided difference
  along the tree: of `A_S`, which is explicit, and of `G̃_s` on the folded complement, which is a Hasse jet covered by `H(s)`. So the first
  surviving digit after an even tie is the leading digit of a jet one order higher, at a cost equal to the chord between the siblings, and
  the recursion closes at this order provided the jets of order up to `2^s + 1` suffice, which is the pigeonhole on the window: a function
  of the window's dimension has no independent jets beyond that order, and the Wronskian of the window at distinct Hasse orders is a unit
  by Lucas (§48 for `s = 2`). Each tie resolution costs one chord of the current generation, each chord of the current generation is below
  one carry of the folded horizon, and `H(s)` carries exactly one carry of precision. So **one tie is resolved inside the hypothesis**.
- **The closure, which is the crux** `[C]`. The step closes if the ties of generation `s + 1` are resolved by the jets of generation `s` within the
  one carry that `H(s)` carries; i.e. if the total cost of resolving all ties at one generation stays below one carry. A single tie costs one
  chord; the question is whether ties can stack across generations so that the resolution of a tie at generation `s + 1` needs a digit of
  generation `s` that `H(s)` does not carry. This is the locality of the renormalisation step: no interaction between generations below one
  carry. The structural reason to expect it: a tie is a symmetry of the leading pattern (Theorem B), the symmetries available at generation
  `s + 1` are those of the tree at that generation, each is broken one chord deeper, and a cancellation that survives a full carry would need
  a symmetry of the configuration under the level turn `ζ_{2^{s+1}}`, which admissibility at generation `s + 1` is precisely the absence of.
  The couple pigeonhole (§45) is the one quantitative instance in hand: the pairs that fold to antipodes at the next generation are the
  only ones that cost a half carry, and the window has room for two of them per plane.
- **Deep pairs** `[C]`. A pair deeper than the horizon over `2^s` becomes antipodal within `s` folds, where `K_s` is singular. In the prize's
  own family (kernel `K_0`, holes in the border) such a pair is removed exactly by the merge law at the generation where it becomes antipodal,
  a product factor; the identification of the prize family with the fold-covariant family on shallow configurations, up to a unit, is the
  remaining structural conjecture (§15, last bullet).
- **What is proved.** The step and the fixed point are identities; the parity case of the induction is a theorem at every generation; the
  single-tie resolution is a theorem at every generation given the jet hypothesis. **What is not.** That ties do not stack across generations
  beyond one carry, and the identification with the prize family across deep pairs. Both are single statements with `s` free.
  **The prize is not proved.**

## 21. The Pascal matrix: what an accident is on it, its `2`-adic and `p`-adic faces, and how it folds `[P]` identities / `[D]` readings

**The matrix and the two bases.** Write `ζ = ζ_{2n}`, `π = ζ − 1`, and a certificate in the frequency basis, `G = Σ_e c_e ζ^e` with `e < n`
(the wound counts, stage 0 of the butterfly). The binomial theorem `ζ^e = (1 + π)^e = Σ_k C(e, k) π^k` rewrites `G` in the depth basis
`π^k`, with coordinates `g_k = Σ_e C(e, k) c_e`: the Pascal matrix is the change of basis from frequencies to depths, and `g_k` is the
`k`-th Hasse derivative of the Laurent polynomial `Σ c_e z^e` at `z = 1`. This is the whole `2`-adic representation of an element: modulo
`π` every `2`-power root of unity is `1`, the fibre over `2` is a single totally ramified point, so the frequencies collapse to one point
and the information that was spread over `n` values is spread instead over `n` orders of contact at that one point. Depth is order of
vanishing at `z = 1`. The `p`-adic representation is the other interpolation: at the prize prime `p ≡ 1 mod 2n` the frequencies are `n`
distinct points `ω_j` of `F_p` (the twins), and `G mod 𝔭_j = Σ_e c_e ω_j^e` is one row of the Vandermonde (DFT) matrix. Taylor at one
node against Lagrange at `n` nodes: the Pascal matrix is the fully confluent Vandermonde, the limit of the DFT matrix when all its nodes
coalesce, with divided differences becoming derivatives.

**The exact form that has no cancellation: the chord-product basis.** `[P]` The radix-2 binomial theorem,
`x^e = ∏_{b ∈ e} x^{2^b} = ∏_{b ∈ e} (1 + (x^{2^b} − 1)) = Σ_{k ⊆ e} ∏_{b ∈ k} (x^{2^b} − 1)` (bits of `e`, subsets `k` of those bits),
expands every frequency in the basis `t^{(k)} = ∏_{b ∈ k} (ζ^{2^b} − 1)`, the product of the radix-2 chords over the bits of `k`.
The change of basis is the `0/1` Sierpinski matrix `S_{ek} = [k ⊆ e]` over `Z`, not merely modulo `2`, and the coordinates are the fold
sums `s_k = Σ_{e ⊇ k} c_e` (the number of wound counts, with sign, whose frequency contains the bit pattern `k`). Each basis element has
exact valuation `v(t^{(k)}) = Σ_{b ∈ k} 2^b = k` (chord valuations, §1), so the `n` terms `s_k t^{(k)}` have valuations `k + n·v_2(s_k)`
that are pairwise distinct (they are distinct modulo `n`). Hence the strong triangle inequality is an equality:

`v(G) = min_k ( k + n·v_2(s_k) )`, exactly, with no interference between depths.

This is Theorem C in its intrinsic form (`v(G) = n·c + min{k : s_k / 2^c odd}` follows at once: the content `c = min v_2(c_e) = min v_2(s_k)`
because `S` is unimodular). The chord-product basis is an orthogonal basis in the non-archimedean sense: the `2`-adic size of a sum is
the largest size of a term, the ultrametric Parseval. The Taylor basis `π^k` differs from it by a unitriangular matrix congruent to the
identity modulo `2` (`t^{(k)} = π^k + 2·(lower terms)`, since the inner binomial coefficients of `(1 + π)^{2^b}` are even), which is why
the Pascal matrix and the Sierpinski matrix agree modulo `2` (Lucas) and why the higher `2`-adic digits of the Pascal matrix, Kummer's
carries `v_2 C(e, k) = #carries in k + (e − k)`, play no role in the valuation: they are an artefact of the Taylor basis that the chord
basis removes. `[D]` Granville's theorem says `C(e, k) mod 2^j` is determined by sliding windows of `j` binary digits: the Pascal matrix
is a transducer on digits with `j − 1` bits of carry memory, whose memoryless fixed point is the Sierpinski matrix. The renormalised
two-digit hypothesis of §20 is the statement that one bit of memory suffices for the certificate's jets.

**What an accident is on the Pascal matrix.** `[D]` Since `v(G)` is the first depth `k` at which the fold sum `s_k` is odd (after the
content), and the chord basis has no cancellation, every accident is upstream, inside a fold sum: an accident at depth `k` is
`Σ_{e ⊇ k} c_e ≡ 0 mod 2` where the committee count predicts odd. The parity law (§6) is the statement that at the energy depth the fold
sum is the number of cheapest committees; an accident is an even number of them (the level-32 seven-point census of §19, where every set
has excess `n/2`, is this accident uniformly: two cheapest committees). The fold sum at depth `k` runs over the up-set of `k` in the
Boolean cube, `2^{M − popcount(k)}` frequencies, so deep sums are sparse and the deepest, `s_{n−1} = c_{n−1}`, is a single wound count.
Two structural consequences, both `[P]`: (i) there is no total accident within a content level, because `S` is invertible modulo `2`, so
some `s_k` is odd and `v(G) < n(c + 1)`; an accident moves the depth within one carry, never across it, and `G = 0` would need infinite
content, i.e. every wound count zero; (ii) the content is basis-free (preserved by the unimodular `S`), so the two kinds of accident are
different in nature: a content accident is a cancellation at the frequency level (all aliased wound counts `c_e = Σ_{α ↦ e} ±Φ_α` even
together), a depth accident is a cancellation in a fold sum of odd wound counts. The excess bound (R′) is a bound on the first kind plus
at most one carry of the second.

**The `p`-adic face of the same matrix.** `[P]` classical. Lucas at `p` says `C(e, k) mod p` is a product over base-`p` digits; below the
horizon every index `e, k < n < p` is a single digit, so the Pascal matrix modulo `p` has no self-similarity and no zero: it is a generic
unipotent matrix, invisible to `p`. Conversely the DFT matrix modulo `π` is the all-ones matrix of rank one. The two faces are glued by
one factorisation: `V = T·Sᵀ`, the DFT matrix `V_{ek} = ζ^{ek}` equals the generalised Vandermonde in the nested chords
`T_{em} = ∏_{b ∈ m} (ζ^{e·2^b} − 1)` times the Sierpinski matrix. All the `2`-adic weight of the DFT is in `T` (its determinant is the
product of the chords, the tree energy of the full frequency set), none in `S` (determinant one): this is the Jordan decomposition of the
transform into a semisimple factor that degenerates at `2` and a unipotent factor that is the `2`-adic skeleton. Reduced at a twin,
`G mod 𝔭_j = Σ_k s_k ∏_{b ∈ k} (ω_j^{2^b} − 1)`: the same fold coordinates `s_k`, evaluated on chords that are now units. At `2` the
chord basis is orthogonal and no two terms can collide; at `p` it is in general position and a `p`-accident (a hyperplane coincidence,
§27 of the toolkit) is a genuine linear coincidence among `n` unit-sized terms with no term dominating. The two kinds of zero of a
polynomial: order of vanishing at one node (`2`), value at a distinct node (`p`).

**How it folds.** `[P]` `S_n = [[1, 1], [0, 1]]^{⊗ M}` over `Z`: the Sierpinski matrix is an `M`-stage radix-2 network with no
twiddles, one butterfly per bit, `(x_0, x_1) ↦ (x_0 + x_1, x_1)`: fold the frequencies with bit `b` set onto those without and keep the
upper half. Over the field this is `G = A + ζ^{2^b} B = (A + B) + (ζ^{2^b} − 1) B`: the sum output is the fold, the second output is the
difference divided by the chord, and the chord carries the valuation `2^b`. Compare the Hadamard butterfly `(x_0 + w x_1, x_0 − w x_1)`
of the FFT, which at `w ≡ 1` degenerates to rank one; the Pascal butterfly is its unipotent regularisation, the difference recovered by
dividing by the chord. Since every bit is the same butterfly and only its weight `2^b` differs, no bit is special: the quarter turn and
the five-point window enter only through the Galois action `e ↦ me`, which mixes bits by carries and is the one thing the fold does not
see. Three readings of the self-similarity, all the same tensor structure:
- top bit (decimation in frequency, the quotient flag): the depths `k < n` of a level-`2n` element are the depths of the aliased vector
  `c_low + c_high` at level `n`, i.e. of `G` modulo the deepest chord `ζ^n − 1`, and the depths `k ≥ n` are those of `c_high`, the
  quotient by that chord; in signal terms, reduction modulo `π^{2^j}` identifies frequencies modulo `2^j`, so the depth filtration is
  the aliasing filtration, `ζ^{2^j} ≡ 1 mod π^{2^j}`;
- bottom bit (decimation in time, the subfield tower): `C(2e, 2k) ≡ C(e, k)`, the even-even subgrid of the Sierpinski triangle is the
  triangle itself; in the field, `ζ² − 1 = 2π + π²`, depth doubles when frequency halves, and the relative norm `G·σG` down one rung
  with `σζ = −ζ` is the even/odd split `A(ζ²)² − ζ² B(ζ²)²`, which is the Pell form of the certificate;
- the one-parameter group: the Pascal matrix is the translation `z ↦ z + 1`, `Pᵗ` has entries `C(e, k) tᵉ⁻ᵏ`, and `P^{2^j} ≡ I mod 2^j`;
  the DFT is a rotation of order four, the Pascal a shear of infinite order. Rotation against shear is the Galois group acting
  semisimply at `p` (permuting twins) and unipotently at `2` (`σ_m` acts on the `k`-th graded piece by `m^k ≡ 1 mod 2`).

**What this gives and does not give.** It gives the valuation as a visible position with no interference, and places every accident in a
fold sum `s_k` over an up-set of frequencies. It does not bound the accidents: the fold sums are sums of the universal coefficients of
`Φ_N` over the monomials whose winding contains a bit pattern, and whether they can be even at the energy depth beyond one carry is the
excess bound (R′), untouched. **The prize is not proved.**

## 22. The Pascal triangle as a helix: the depth helix at one level, the solenoid over all levels, and the Iwasawa element `[P]` / `[D]`

**The depth helix at one level** `[P]`. The field `Q(ζ_{2n})` is totally ramified at `2`: the minimal polynomial of `π = ζ − 1` is
`(1 + π)^n + 1`, an Eisenstein polynomial, so `π^n = −2·(unit)`. The depth basis `π^k` therefore has only `n` elements and depth `n` is
not a new depth but one more factor of `2`: the depth axis is a helix over the circle `Z/n` with pitch `n`, and the `2`-adic valuation
`v(G) = n·c + ord` of Theorem C is a point on it, `c` the number of turns (content), `ord ∈ [0, n)` the angle. The Pascal triangle, whose
row `e` is `ζ^e` written in depths, is rolled onto this cylinder: rows are periodic (`ζ^{e + 2n} = ζ^e`) and a column `k ≥ n` wraps to
`k mod n` one turn up, `C(e, k) π^k = C(e, k) (−2u)^{⌊k/n⌋} π^{k mod n}`. Kummer's carries are the triangle's own height on the helix:
`C(e, k) = 2^{carries}·odd`. Row `2^j − 1` is flat (all odd); the Frobenius row `2^j` has `C(2^j, 2^i)` at height `j − i`, which is the
statement `ζ^{2^j} − 1 = π^{2^j} + (terms at least one turn higher)`: the chord of lag `2^j` is depth `2^j`, frequency scale and depth
scale are the same number. The wild ramification is the helix's deck group acting by shears, not rotations: `σ_m π = (1 + π)^m − 1 ≡ π`
modulo `π²` for odd `m`, trivial on the first graded piece, unlike the tame helix `w = z^{1/n}` whose deck group rotates the sheets.

**The frequency helix** `[P]`. The monomials of `Φ_N` have integer windings `w = Σ α_i k_i ∈ Z`; evaluation at `ζ` wraps them onto the
circle `Z/2n` with the half-turn sign `ζ^{e + n} = −ζ^e`, so the wound counts are twisted fold sums along the fibre,
`c_e = Σ_t (−1)^t a_{e + tn}`. Content accidents live here (a whole fibre cancelling); depth accidents live on the depth helix. The two
helices are related by the Pascal (Sierpinski) shear of §21.

**The two circles at `p`** `[P]` classical. At the prize prime the depth helix is flat: `π ↦ ω_j − 1` is a unit, depth has no height,
and the ring is `n` disjoint sheets `Z_p`, one per twin. The frequency circle is realised as the subgroup of order `2n` of the cyclic
group `F_p^×`. The Pascal triangle modulo `p` is flat below the horizon (Lucas at `p` has period `p > n`, its first fold is the Frobenius
row `p`, and `ζ^p = ζ` since `p ≡ 1 mod 2n`: the Frobenius row returns to row one). Going up the tower, the prize prime splits completely
in `Q(ζ_{2^j})` exactly while `2^j` divides `p − 1`: the `p`-cut has its own depth in the tower, `v_2(p − 1) ≥ M + 1`, and is frozen
beyond it.

**All levels at once: the solenoid** `[P]` classical. The frequency circles `Z/2^{j+1}` of all levels form a tower of double covers,
`ζ_{4n} ↦ ζ_{4n}² = ζ_{2n}`, whose inverse limit is `Z_2`: a configuration at all levels (a compatible choice of lifts `k_i ∈ Z_2`) is a
point of the dyadic solenoid, the natural extension of the squaring map (the Smale–Williams attractor: a solid torus wound twice into
itself at each step). The Galois group of the tower, `Z_2^×`, acts as the odometer. The subfield tower (decimation in time, §18) is the
squaring map; the quotient flag (decimation in frequency) is the depth filtration. The user's "all powers of two, both up and down" is
this object: up is the double cover, down is the squaring.

**The Iwasawa element** `[P]`. Fix a solenoid configuration `k = (k_1, …, k_N) ∈ Z_2^N`, admissible at some level (distinct modulo `2n`,
`≡ 1 mod 4`); it stays admissible at every higher level. Mahler's binomial series `(1 + T)^a = Σ_j C(a, j) T^j` lies in `Z_2[[T]]` for every
`a ∈ Z_2` (negative `a` included), so

`F_k(T) = Φ_N((1 + T)^{k_1}, …, (1 + T)^{k_N}) ∈ Z_2[i][[T]]`

is one power series, and the certificate at level `n` is its value at the level-`n` uniformiser: `G_n = F_k(ζ_{2n} − 1)`. The Pascal
triangle at infinite level is Mahler's basis; the Iwasawa isomorphism `Z_2[[Γ]] ≅ Z_2[[T]]`, `γ ↦ 1 + T`, is the Pascal change of basis
with `e ∈ Z_2`. The certificate over all generations is one element of the Iwasawa algebra of the cyclotomic `Z_2`-extension.

**Theorem C at infinite level is Weierstrass preparation** `[P]`. Write `F_k = 2^μ·P(T)·U(T)` with `P` distinguished of degree `λ` and
`U` a unit. Then `μ` is the content and `λ` is the first index with a unit coefficient of `F_k / 2^μ`, i.e. the first odd Pascal
coordinate; `λ` also equals the number of zeros of `F_k` in the open unit disc `|T| < 1` of `C_2` (Strassmann). In level-`n` units
(`v(π_n) = 1`, `v(2) = n`),

`v(G_n) = μ·n + Σ_α v(π_n − α)`, sum over the zeros `α` of `P`,

and `v(π_n − α) = 1` for every zero deeper than the level-`n` shell (`v_2(α) > 1/n`), `= n·v_2(α) < 1` for shallow zeros, and `≥ 1`
for zeros on the shell `v_2(α) = 1/n`, with equality unless `α` is closer to `π_n` than a generic point of the shell. Consequences:
- for a fixed solenoid configuration, `v(G_{n'}) = μ n' + λ` exactly for every level `n'` large enough that all zeros are deep: the
  valuation grows linearly in the level with slope the universal content and intercept the number of `2`-adic zeros of the certificate
  function. This is the "everything is fine at infinity" statement, a theorem;
- an accident at level `n` is a zero of `F_k` on the level-`n` shell closer to `ζ_{2n} − 1` than a generic shell point; `G_n = 0` is a
  zero exactly at `ζ_{2n} − 1`, i.e. a point of the one-dimensional subtorus `z ↦ (z^{k_i})` on the certificate hypersurface `Φ_N = 0`
  at a `2`-power torsion point of the residue disc of `1`. This is the fundamental question of the toolkit (§§24–26) stated inside
  `Z_2[[T]]`: the zeros of `F_k` in the open disc, and their distance from torsion;
- the generic value on the shell is the Newton polygon of `F_k` at slope `1/n`, `min_k (k + n·v_2(F_{k}))`, which is Theorem C with the
  unwrapped coefficients; the level-`n` fold sums are the wrapped ones, `s_{k'} = Σ_t F_{k' + tn} (−2u)^t`, so **a finite-level accident is a
  cancellation between different turns of the helix**: a coefficient at depth `k` and one at depth `k + n` one turn later with a factor
  `2`, interfering. At infinite level each depth is its own slope and nothing can interfere; truncation to the horizon rolls the depth
  axis into a cylinder and lets turns meet. This is the exact content of the sentence "fine at infinity, accidents when truncated".

**The energy is a count of torsion zeros** `[P]`. A chord `z^m − 1`, `m = 2^v·odd`, has `μ = 0` and its zeros in the open disc around `1`
are the roots of unity of `2`-power order dividing `m`: exactly `2^v = 2^{v_2 m}` of them, each at depth `> 1/n` for `v ≤ M`. So the
chord valuation is the number of `2`-power torsion points the chord kills, and the tree energy of a committee is the number of torsion
zeros of its chord product. A hole factor `z^{4k} + 1` (`k` odd) has exactly the four primitive eighth roots of unity as its zeros in the
disc: the `4N` of the energy formula is the conductor-`8` characters of toolkit §12, four torsion zeros per point. The parity-law
prediction `4N + n + E_min` is therefore: one turn of universal content plus the torsion-zero count of the cheapest committee. The
certificate is a *sum* over committees, not a product, so its own zeros are not the committee zeros; the parity law is the statement that
the Newton polygon of the sum is that of its cheapest term when the cheapest terms are odd in number, and the "even number of cheapest
committees" accident is already an accident of `F_k` at infinite level (extra zeros in the disc), not a wrap.

**Reading of the censuses** `[D]`. In the level-`32` seven-point census (§19, harness `o026gr`) the constant decomposes as one turn of
universal content plus an order larger than the horizon, `140 = 32 + 108` with `108 = 3·32 + 12`; the finite level reads the three extra
wraps as content `4` and the residue as angle `12`. The saturation constant at level `64` decomposes the same way, `268 = 64 + 204`,
`204 = 3·64 + 12`. So the finite-level content of §21 is the universal content plus the wraps of an order beyond the horizon, and the
dichotomy of §21 is refined: content accidents at finite level are either frequency-level cancellations in `Φ_N` (the universal `μ`) or
order wrapping; depth accidents are the residual angle. Which of the two the excess is, and whether the order of `F_k` is bounded by the
torsion-zero count of the cheapest committee plus a constant uniformly in the solenoid configuration, is the open statement (R′). Two
model theorems for the shape of such a bound: Ferrero–Washington (`μ = 0` for abelian fields, proved by a non-vanishing of `p`-adic digits)
and Sinnott's algebraic-independence proof of it; the content bound here is of that type, the order bound is a zero-count of a
one-variable `2`-adic analytic function restricted to a subtorus (Lang–Laurent in one variable, where it is elementary, but uniformly in
the exponents). **The prize is not proved.**

## 23. The fold as time: frequency, harmonics, energy, switching, conservation laws `[P]` elementary / `[D]` readings

**Time.** One tick of time is one fold: the squaring map `ζ_{2n} ↦ ζ_{2n}² = ζ_n`, the configuration `k mod 2n ↦ k mod n`, the level
`M + 1 ↦ M`. Time runs from the horizon (the finest circle, where the prize lives) toward the trivial level, and is the renormalisation
time of §20: one tick is one octave. The inverse tick is multivalued (two lifts per point), so the fold is irreversible with entropy one
bit per particle per tick (the doubling map has entropy `log 2`); the lifts are the gauge of the next paragraph.

**Frequency and harmonics** `[P]`. The points are the frequencies, the fundamental is one step of the finest circle, and the Nyquist
frequency halves at each tick: frequencies `k` and `k + n` alias, which is a collision of a couple. The overtone series factorises along
`m = 2^{v_2 m}·u`, `u` odd: the even part is `v_2 m` octaves, i.e. time; the odd part is a Galois rotation `ζ ↦ ζ^u`, i.e. symmetry. The
fold is the time part of the multiplicative structure of the frequency circle and the Galois group is its symmetry part; the two commute
and together they are the whole multiplicative monoid of `Z/2n`. A character of conductor `2^f` (equivalently a point of order `2^f`)
lives exactly `f` ticks before it folds to the trivial character. The holes `x⁴ = −1` have conductor `8` and live three ticks; the quarter
turn is the last nontrivial tick; chirality `k ≡ 1 mod 4` means every point has the same conductor-`4` phase, so an admissible
configuration collapses to a single point two ticks before the end of time. This is the structural reason the quarter turn and the
five-point window kept appearing: they are the end of time, not a special mechanism. Every tick is the same fold.

**Energy** `[P]`. The pair energy is the chord valuation `ν_{ab} = 2^{v_2(k_a − k_b)} = 1 / |k_a − k_b|_2`: the inverse `2`-adic distance of
the two frequencies, a Coulomb law on the index circle; equivalently `2n·2^{−τ}` with `τ` the number of ticks until the pair collides, so
the logarithm of the energy is the collision time (energy is `2^{scale}`, time is the scale, as in every renormalisation group). The
pair's beat frequency is `k_a − k_b` and its energy is the inverse `2`-adic size of the beat. Energy depends only on the octave part of the
beat, hence is Galois-invariant: `v(G(σK)) = v(G(K))`, the valuation is a function on Galois orbits of configurations. The external field
is the hole potential: `v(ζ^{4k} + 1) = 4` for every chiral `k` (the four primitive eighth roots of unity are the sources), so the chiral
class is one equipotential of the hole field and the `4N` of the energy formula is `N` particles on that equipotential. Admissibility is
therefore: particles on one equipotential, with a hard core at the top energy (no antipodes). The committee energy is
`E(S) = Σ_{a<b ∈ S} ν_{ab} + 4|S|`, the ground state `E_min` over five-point committees is a `2`-adic Fekete problem (spread the five
points over the tree), and, by §22, `E(S)` is the number of `2`-power torsion points killed by the committee's chord-and-hole product.

**Energy through time** `[P]`. The folded chord factorises through the virtual antipode (§13), `ζ^{2a} − ζ^{2b} = (ζ^a − ζ^b)(ζ^a + ζ^b)`,
so in level-adapted units (`v(π_level) = 1`) the energy of a surviving pair is conserved by the fold, and in absolute units (`v(2) = 1`) it
doubles at every tick: the self-financing budget of §20. A pair that collides leaves the system at its collision time, releasing its
energy into the content (the merge law below). Content is the energy stored in whole turns of the depth helix (§22).

**Switching energies and fields** `[P]` identities / `[D]` reading. The gauge is the choice of lift `k` or `k + n` at each point, a `Z/2`
sign gauge: the lift multiplies the particle's amplitude by `−1` because `ζ^n = −1`. The relation `ζ^n = −1` itself is antiperiodicity
under the half turn, a `π`-flux through the circle; the chiral points `k` odd are the half-integer modes, the fermionic sector, and the
Pfaffian form of the certificate (§12) is its free-fermion expression. The valuation is gauge-invariant on couple-free configurations
(`o026gr`, claim 3) and gauge-dependent exactly when couples are present (claim 4): the switching events are the merges. The switching
energy of a merge is the valuation of the factor `(1 + u^{2Q})` in the exact-copy formula of toolkit §20, `min(2^{1 + v_2 Q}·ν_0, n)`,
set by the total momentum `Q` of the merging committee and capped at one turn. The switching field is the level turn: it maps a committee
to another of the same energy (energy is Galois-invariant), so Galois orbits of committees are degenerate multiplets, a forced
degeneracy; a tie between committees not related by the symmetry is an accidental degeneracy in the physicist's sense. The hole field
has two channels, the characters of conductor `8` (toolkit §12), and the quarter turn exchanges them: it is the dipole flip. In fold time
the switching field itself decays: the quarter turn becomes the half turn after one tick and the identity after two.

**Statistical mechanics of the certificate** `[D]`. The certificate is a signed sum over committees of chord-and-hole products times
units, `G = Σ_S ±2^{E(S)/n}·(unit)` in `2`-adic size: a fermionic partition function in which the committees are five-fermion states and
the sign is the fermionic sign `(−1)^{Σ s}` (§15). The valuation is the ground-state energy plus one turn of universal content whenever
the ground state is odd-fold degenerate: that is the parity law. An accident is an even-fold degenerate ground state whose signs cancel,
a fermionic sign cancellation, after which the valuation moves to the first odd level above. The excess bound (R′) says the cancellation
cannot propagate beyond one carry: the energy gap to the next odd level is at most one turn.

**Conservation laws.**
- *Noether for the half turn* `[P]`: the deck transformation `σ: ζ ↦ −ζ` of the double cover generates the norm `N(G) = G·σ(G)`, and
  the norm conserves the valuation in level-adapted units, `v_n(N G) = v_{2n}(G)`. Energy is conserved by the time evolution of the field
  element; what is not conserved is the configuration, which coarsens.
- *Parseval twice* `[P]`: at the archimedean and prize places the butterfly is unitary and conserves `Σ|c_e|²`; at `2` the Pascal
  butterfly is unimodular and conserves the `2`-adic sup norm of the wound counts, i.e. the content, at every stage.
- *The product formula* `[P]`: the global conservation law across all places, `Π_v |G|_v = 1`; it says the `2`-adic ground-state energy is
  paid for by archimedean size and `p`-adic residues, and its quantitative form is the Minkowski budget of toolkit §27. It is the only
  law that couples the places.
- *Momentum* `[P]`: the charge `Q(K)` of toolkit §20 is the total momentum of a committee under the level turn; the certificate
  decomposes into momentum sectors, the Galois eigenspaces of §16 (Gauss sums), and the cascade lemma's reduction is the selection rule
  that a cancellation in every sector would make the level turn a symmetry of the configuration.
- *Fermion-number parity and particle–hole symmetry* `[P]`: the parity law is conservation of fermion-number parity; the exact-copy
  formula pairs a committee with its complement.
- *Gauss's law* `[P]`: the first fold sum `s_0 = Σ_e c_e` is preserved by every intra-level fold stage, and modulo `2` it is `G mod π`,
  the universal number `Φ_N(1, …, 1) mod 2`, independent of the configuration.
- *Gauge invariance below the first collision* `[T]`: the valuation is a function of the folded configuration until a couple forms.
- *The ultrametric law* `[P]`: `v(x + y) ≥ min(v(x), v(y))` with equality off resonance, and the geometric series `Σ_{j<J} 2^j = 2^J − 1 < 2^J`:
  all lower harmonics together cannot reach the next harmonic, so there is no interference across scales, only at resonance, i.e. at a
  tie. Two equal energies at one scale make the next scale (`2^j + 2^j = 2^{j+1}`): a carry is a resonance, a merge is a carry.

**Lee–Yang picture in fold time** `[P]` via §22. The level-`n` uniformiser squares, to leading order, into the level-`n/2` one, so the fold
moves the evaluation point of the Iwasawa element radially inward in the `2`-adic disc, one octave per tick. The valuation at a level is
the counting function of the zeros of the certificate function inside the current shell (Jensen's formula is the Newton polygon). Each
zero is a switching event: it counts fractionally while shallow and fully once the shell passes it; a torsion zero of order `2^i`
switches on exactly at level `2^{i−1}`, which is the collision time of the pair that forced it. Shell zeros, those on the current circle
near the torsion point, are the accidents; the uniform statement is that none sits on the torsion point.

**The formulas at the heart**, in the order the mechanism uses them: the ultrametric inequality with its resonance clause; the Coulomb
law `v(ζ^m − 1) = 1/|m|_2` and its torsion-zero reading; the Eisenstein relation `π^n = −2·unit` (helix pitch, content as stored turns);
the half-turn Noether law `v_n(N G) = v_{2n}(G)` and the virtual-antipode factorisation; the radix-2 binomial theorem (Sierpinski =
lifting wavelet packets, §21); Weierstrass preparation and Jensen (§22); the exact-copy formula (switching energy); the Galois
eigen-decomposition (momentum sectors) with Kummer theory for the jets; the Pfaffian (fermionic signs, parity law); the product formula
(the budget). None of them bounds the resonances beyond one carry. **The prize is not proved.**

## 24. Shifted monomials and the toric dictionary for the monomial torus `[P]` classical / `[D]` readings / `[C]` the identification

**Shifted monomials.** The depth basis `π^k = (ζ − 1)^k` of §21 is the basis of centred monomials with centre `c = 1`, the point where all
`2`-power roots of unity collapse; the Pascal matrix is the recentering, and depth is the order of the centred monomial. The chord-product
basis `∏_{b ∈ k}(ζ^{2^b} − 1)` is a product of centred monomials of degree one, each in its own octave variable `ζ^{2^b}` with the same
centre `1`: the radix-2 version of a Taylor expansion, one centring per octave. In `N` variables the natural centre is the collapsed
configuration `(1, …, 1)`, the end of fold time (§23): `Φ_N(1 + y_1, …, 1 + y_N)` is the Taylor expansion there, and since every chiral
point has `v(ζ^{k_i} − 1) = 1`, all admissible configurations sit on the same sphere around the centre with the same tangent direction
modulo `2` (all coordinates odd). A single centring therefore sees only parity; the differences `y_a − y_b` have the larger valuations
`2^{v_2(k_a − k_b)}`, so the configuration is a tree of clusters around `1` and the `N`-variable picture would need iterated recentering
along the tree (a tower of toric blow-ups at the cluster centres). The one-parameter subtorus `z ↦ (z^{k_1}, …, z^{k_N})` through the
configuration removes this: on it everything is one variable `T = z − 1`, the single Newton polygon of the Iwasawa element `F_k(T)` of §22
carries every depth at once, and the cluster tree is encoded in the slopes. This is why the helix picture is one-dimensional.

**The toric dictionary** `[P]` classical. The monomial torus is `G_m^N` with the configuration as a torsion point and the universal
polynomial as a Laurent polynomial on it; its character lattice is the exponent lattice of `Φ_N`, and the Newton polytope `P` of `Φ_N`
(§11; for the chord-product part a zonotope generated by the segments `[e_a, e_b]`) defines the toric compactification. The fundamental
correspondence (faces of `P` ↔ torus orbits of the compactification ↔ initial forms of `Φ_N`) governs degenerations where coordinates go
to `0` or `∞`. Our configurations never degenerate that way: all coordinates are units, every configuration sits at the tropical origin,
and the toric structure in the `x`-coordinates sees nothing. The content it does provide is through the subtorus: restricting `Φ_N` to
`z ↦ (z^{k_i})` is the lattice projection `α ↦ ⟨α, k⟩`, the exponents of `F_k(z)` are the windings `Σ α_i k_i` (the frequency helix of
§22), and the Newton polytope of the restriction is the projection of `P` along `k`. Kushnirenko–Bernstein (the numerical shadow of the
dictionary) then says: the number of zeros of `F_k` in the whole torus is the lattice width of `P` in direction `k`. For the chord product
this width is `Σ_{a<b} |k_a − k_b|`, the archimedean pair energy (the factor `z^{k_a} + z^{k_b}` has `|k_a − k_b|` zeros), and the hole
factors add `4|k_i|` each. So: **the total zero count of the certificate function is the archimedean energy of the configuration, and the
count inside the residue disc of `1` is the `2`-adic energy** (§22, torsion zeros `2^{v_2(k_a − k_b)}` and four per hole). The zeros of
`F_k` are partitioned by residue disc of `C_2^×`; the sum of the local counts is the Kushnirenko total. The uniform statement needed is
a discrepancy bound for one disc, the one at `1`: at most the `2`-adic energy plus a constant of the zeros land there. That is a
quantitative non-archimedean equidistribution statement for the zeros of a lacunary polynomial (Bilu-type on the Berkovich line: most
zeros of a lacunary polynomial sit at the Gauss point, none in any particular residue disc beyond the forced ones), and it is the same
comparison as the Minkowski budget of toolkit §27.

**The fundamental theorem of tropical geometry** `[P]` classical (Kapranov). For one variable it says the valuations of the zeros of
`F_k(T)` are exactly the corners of the tropical polynomial `w ↦ min_k (v(F_{k}) + k·w)`, i.e. the slopes of the Newton polygon, with as
many zeros on a shell as the lattice length of the segment of that slope; and for generic `x` on a shell, `v(F_k(x))` is the tropical
value at `v(x)`. Theorem C is this statement at `w = v(π_n) = 1/n` with the wrapped coefficients. Consequence: **an accident at level `n`
requires the Newton polygon of the Iwasawa element to contain a segment of slope exactly `−1/n`**, whose length is the number of shell
zeros; otherwise `v(G_n)` equals the tropical value and no cancellation between turns of the helix is possible. The horizon chooses the
slope; the configuration chooses the polygon.

**Torsion points on the certificate hypersurface** `[P]` classical / `[C]` identification. The arithmetic theorem of the torus is Laurent's
(Lang's conjecture for `G_m^N`): the torsion points of a subvariety lie on finitely many torsion cosets of subtori contained in it. For the
hypersurface `H = {Φ_N = 0}` this says the accident configurations are organised into finitely many families, each a translated subtorus
inside `H`, i.e. a family defined by linear relations among the exponents `k_i` modulo the level; these are the anomaly families of the
core note. The core statement is that the torsion cosets inside `H` are exactly those excluded by admissibility (coincidences, couples,
Klein classes, symmetry under the level turn) and that there are no isolated torsion points beyond them, uniformly in `N`; Laurent gives
finiteness for each `N` with no uniformity, and the quantitative forms (Evertse–Schlickewei–Schmidt bounds on non-degenerate solutions in
roots of unity) depend on the number of terms of `Φ_N`, which grows with `N`.

**Vanishing sums at a power-of-two conductor** `[P]` classical (Rédei–de Bruijn–Schoenberg). A vanishing integer combination of `n`-th
roots of unity is an integer combination of the prime cosets `Σ_j ζ^{a + jn/p}` for primes `p | n`. For `n` a power of two the only prime
is `2` and the only coset is the antipodal pair `ζ^a + ζ^{a + n/2}`. So at a power-of-two level the complete relation module of the
frequencies is the half turn: there are no exotic vanishing sums (no regular-polygon relations as at composite conductors), the aliasing
fold is the whole mechanism, and `G = 0` is exactly "every wound count is zero", as §21 stated. Every accident is an aliasing cancellation
of wound counts, nothing else. This is the structural reason the problem is a pure radix-2 problem. **The prize is not proved.**

## 25. The certificate is the fold-trace of the Pell product `[P]` identities / `[T]` harness `o026gs` / `[D]` readings

**The definition, read in the fold language.** The harness `o026gi` defines `G = Q_2·τQ_1 + τQ_2·Q_1 + 2(N − 1)·Q_1·τQ_1`, where `Q_1`,
`Q_2` are the Pell coordinates built from the real coordinates `η_i = x_i + 1/x_i` (`Q_1 = b + e_1 a`, `Q_2 = e_2 b + e_3 a`, `(a, b)` the
Pell vector of `∏(Y − η_i)` at `Y² = 2`, `e_j` the elementary symmetric functions of the `η_i`) and `τ` is the quarter turn `x ↦ ix`, which
sends `η` to `i(x − 1/x)`, i.e. shifts every point by a quarter turn.
- `[P]` `Q_1, Q_2` have odd degree in the `η_i` (Pell parity: the rational part of `∏(√2 − η_i)` has degree `≡ N`, the `√2`-part degree
  `≡ N + 1`, and `N` is odd), hence only odd frequencies; write `Q_j = ζ·q_j` with `q_j ∈ Z[ζ_n]`, one rung down.
- `[P]` On `Q(ζ_n)` the quarter turn restricts to the half turn `σ: ζ_n ↦ −ζ_n`, the deck transformation of the fold
  `Q(ζ_n)/Q(ζ_{n/2})` (§23, Noether). Also `τ²Q_j = −Q_j`.
- `[P]` **Identity.** With `z = q_2·σq_1` and `r = Q_2/Q_1 = q_2/q_1`,

  `G = ζ_n^{1 + n/4} · ( Tr_σ z + 2(N − 1)·N_σ q_1 ) = ζ_n^{1 + n/4} · N_σ(q_1) · Tr_σ( r + (N − 1) )`,

  `Tr_σ` and `N_σ` the trace and norm of the one-rung fold. The anti-certificate `Q_2 τQ_1 − τQ_2 Q_1 = ζ_n^{1 + n/4}(z − σz)` is the
  odd channel of the same element. So the certificate is, up to a root of unity, the fold-norm of one Pell coordinate times the
  fold-trace of the shifted Pell ratio: **the approximation channel of the last fold applied to the Pell product**, the anti-certificate
  being the detail channel. (This is the Pell ratio and the four-corner trace of toolkit §§12–13 in fold language.)
- `[P]` Consequences: `G` is `τ`-odd, its frequencies are `≡ 2 mod 4`, `G ∈ ζ_n^{1+n/4}·Z[ζ_{n/2}]` lives two rungs down, so `v(G)` is a
  multiple of four; the factor `2` of the trace is the one turn of universal content (`μ = 1`, §22); and
  `v(G) = 2·v(Q_1) + v(Tr_σ(r + N − 1))`: all configuration dependence beyond the norm sits in the depth of the trace of the shifted
  Pell ratio.

**The quarter turn on the real coordinates** `[P]`. Exactly, `η' = i(x − 1/x) = i·η − 2i/x`. So to relative depth `n − 2` the quarter
turn multiplies every real coordinate by `i`; on a polynomial in the `η_i` it acts by `i^{degree}` to that depth: the charge of toolkit
§20 (the rotation diagonal) is the degree modulo `4`, and chirality is what makes exponent class and degree class coincide. On the
product the fold-trace therefore kills the charge-off-diagonal pairs and keeps the diagonal ones with the factor `2`:
`G ≈ 2i(Q_2^{(1)}Q_1^{(1)} − Q_2^{(3)}Q_1^{(3)}) + 2(N − 1)(…)`, superscripts the degree class modulo `4`, plus the corrections from
the displacement `−2i/x`, which carry their own factor `2` and so compete with the leading term at the same depth. The certificate's
depth beyond `v(Q_1 Q_2) + n` is the cancellation between the charge-diagonal product and these displacement jets (the Hasse jets along
the tree of the earlier notes). `[D]` The Euler reading of the measured half turn below: `τQ − Q = (i − 1)·Σ_j j·Q^{(j)} + …` with every
`j` odd, so `v(τQ − Q) = v(Q) + n/2` exactly unless the two charge sectors of `Q` cancel at leading order.

**Measured** `[T]` (`o026gs`; levels `32`, `64`, `N = 5, 7`, sampled; named cases at `64` and `128`):
- `v(τQ_j − Q_j) = v(Q_j) + n/2` exactly, for both coordinates and every sample: the quarter turn moves each Pell coordinate by exactly
  half a turn, i.e. the two charge sectors of `Q_j` never cancel at leading order in the sample.
- The two translates tie, `v(Q_2 τQ_1) = v(τQ_2 Q_1) = v(Q_1) + v(Q_2) =: w`; and `min(v(trace channel), v(odd channel)) = w + n`
  exactly (`[P]`: if `x`, `y` have valuation `w` and `x + y` is deeper than `w + n`, then `x − y = 2x − (x + y)` has valuation exactly
  `w + n`, and symmetrically). The constant term `2(N − 1)Q_1τQ_1` is deeper still.
- Which channel is the deeper one depends on the configuration. In every five-point sample and most seven-point samples the certificate
  is deeper than the anti-certificate, by `4` to `84` beyond `w + n`; but the seven-point configurations `(25, 77, 81, 97, 101, 105, 109)`
  at level `64` and `(9, 13, 53, 89, 197, 201, 221)` at level `128` have `v(G) = w + n` exactly and the anti-certificate deeper. So the
  Pell product is *typically*, not always, nearly fold-odd; when it is not, the certificate sits exactly one turn above the tie and
  the energy excess is carried by `w = v(Q_1) + v(Q_2)` itself.

**What this changes** `[D]`. The core statement is: the shifted Pell ratio `r + (N − 1)` of an admissible configuration is never exactly
odd under the last fold (its trace is nonzero). The excess bound (R′) is a lower bound on the even channel of that one element, or, in
the exceptional regime, an upper bound on `w`. The valuation splits as norm plus trace, `v(G) = 2v(Q_1) + v(Tr)`, and the two pieces
trade: when the trace is shallow the norm is deep. The renormalisation question of §20 now has an exact form: is the even channel `A`
of `z = q_2 σq_1` (an element of `Z[ζ_{n/2}]`) itself a fold-norm times a fold-trace one rung further down? If so the step repeats and the
fixed point is the collapsed configuration two ticks before the end (§23). Not shown. **The prize is not proved.**

## 26. The axis of the fold: depth as a binary decimal modulo one turn, and the (frequency, depth) torus `[P]` elementary / `[D]`

**The axis.** Normalise the valuation so that `v(2) = 1`. Then the depth of an element of the tower is `c + θ` with `c ∈ Z` the number of
turns (content) and `θ ∈ [0, 1)` the angle on the helix of §22: `θ = ord/n` at horizon `2n`. The angle is a binary decimal with `M` digits;
going up one level adds one digit, going down (one fold, one tick) removes one. Over the whole tower the angles are exactly the dyadic
rationals, dense in `[0, 1)`: the valuation group of `Q_2(ζ_{2^∞})` is `Z[1/2]`. Odd denominators do not occur: roots of unity of odd order
are unramified at `2`, so they carry symmetry (Galois) and no depth. "Mod 1" is "modulo one turn", i.e. modulo one factor of `2`; the
integer part is content, the fractional part is the angle. The radix-2 of the fold is the binary expansion of depth.

**The half-unit, and why `i` and `√2` look alike.** The elements `i − 1` and `√2 = ζ_8 + ζ_8^{−1}` both have depth `1/2`: `(i − 1)² = −2i`,
`(√2)² = 2`. They are two bases of the same half-turn, and their ratio is the unit `ζ_8 = (1 + i)/√2`, a hole. So the holes `x⁴ = −1` are
precisely the units that relate the quarter-turn realisation of the half-unit (the chord from `1` to the quarter-turn point) to the Pell
realisation (the real one). Down the axis: `ζ_8 − 1` has depth `1/4`, `ζ_{16} − 1` depth `1/8`, …, and the uniformiser `π = ζ_{2n} − 1` has
depth `1/n`, the least significant digit at the horizon. The Pell decomposition `a + b√2` is the fold decomposition of the last rung
`Q(√2)/Q`: `a` is the whole-turn channel (depth an integer), `b√2` the half-turn channel (depth an integer plus one half); they never tie,
which is the orthogonality of §21 at the bottom of the tower. That is why the certificate is built from Pell coordinates: they are the
two channels of the last fold.

**Where everything falls on the axis** `[P]`.
- *Coefficients* (integers, or `Z[i]`): depth an integer, angle `0`. Coefficients contribute whole turns only, never angles: they are
  the content.
- *The configuration*: its points are units, depth `0`. Its pairs are the chords, and a chord is a single binary digit of depth: the pair
  with lag `m` sits at angle `2^{v_2 m}/n = 1/(n·|m|_2)`, one digit in position `M − v_2 m`. A committee's energy is the binary sum of its
  chords' digits, with carries: two equal chords make the next digit (`2^j + 2^j = 2^{j+1}`), which is the merge of a couple. The hole field
  puts every chiral point at angle `4/n`, two fixed low digits.
- *The certificate*: depth `c + θ`, `θ` the angle of the first odd fold sum. The parity-law value is one turn (the trace's `2`) plus the
  binary sum of the cheapest committee's digits.
- *Accidents*: carries. A tie is two terms at the same angle; their cancellation moves the certificate to the next odd digit; an
  angle sum that passes `1` becomes a turn (order wrapping into content, §22). A content accident is a carry out of the top digit;
  a depth accident is a carry among the decimals. The missing theorem (technique note §XIII) says the carries never run more than one
  turn.

**The torus** `[D]`. Frequency is also a binary decimal modulo one: the archimedean angle `e/2n` on the circle. So the problem lives on a
torus with two circle coordinates, frequency angle and depth angle, both dyadic, and the fold is the doubling map on both at once: each
tick removes the last binary digit of each. The Sierpinski pairing of §21 (`k ⊆ e`) says which depth digits a frequency digit pattern can
feed: the fold sum at depth `k` is over the frequencies whose digit pattern contains that of `k`. The two coordinates are Pontryagin dual
(§28) and are the two absolute values of one integer lag, `|m|_∞` on the frequency circle and `|m|_2` on the depth circle; the lags that
are pure powers of two are the self-dual ones, one digit in each coordinate. The prize prime sees the frequency circle whole (all its
points are twins) and the depth circle flat (every chord is a unit modulo `p`): the snapshot keeps one coordinate and discards the other.
**The prize is not proved.**

## 27. Fractions in the `2`-adic: depth as turns plus digits, and which zeros a level can see `[P]` elementary / `[D]`

**Two kinds of fraction, two directions.** With `v(2) = 1`, depths are dyadic rationals: terminating binary expansions, power-of-two
denominators, the time direction (§26). The symmetry direction has the other fractions: an odd ratio `a'/b' ∈ Z_2^×` has a *periodic*
binary expansion, with period the order of `2` modulo `b'`, which is also the degree of the irreducible factors of the odd chord
`(1 + T)^{b'} − 1` over `F_2` (toolkit §30). Terminating expansions are time, periodic expansions are symmetry; the overtone factorisation
`m = 2^{v_2 m}·u` of §23 is the split of a `2`-adic number into its terminating and periodic parts. The ratio of two chords of equal
depth is the binomial series with a `2`-adic fractional exponent: `((1 + S)^{a'/b'} − 1)/S` with `S = (1 + T)^{b} − 1`, whose coefficients
`C(a'/b', j)` are `2`-adic integers (Mahler). Division by odd numbers is free in `Z_2`; division by `2` is a turn.

**The energy without a horizon** `[P]`. Give the points as dyadic angles `θ_i ∈ Z[1/2]/Z`. Then the depth of a pair is

`depth(θ_a, θ_b) = 2 / |θ_a − θ_b|_2 = 2^{1 − s}`, where `2^s` is the reduced denominator of `θ_a − θ_b`,

with no horizon in the formula (at horizon `2n`, `θ = k/2n`, this is `2^{v_2(k_a − k_b)}/n`). The committee energy is the binary sum of these
digits, with carries. The hole term is `N` points at depth `4/n` from the four odd eighths `1/8, 3/8, 5/8, 7/8` (the holes are the odd
eighths), and chirality is the condition that the two least significant digits of `θ` are `0, 1`: both are statements about the finest
digits at the horizon, the end of time (§23), and both vanish in the smooth domain. The parity-law value in mixed numbers is

`depth(G) = 1 + Σ_{cheapest committee} 2^{1 − s_ab} + 4N/n`:  one turn, the chord digits, the hole digits.

The census constants read as mixed numbers (harnesses `o026gr`, `o026gs`): at horizon `32` every seven-point configuration has depth
`4 + 3/8`; the five-point values are `3 + 5/8`, `3 + 7/8`, `4 + 1/8`; at horizon `64` the saturation constant is `4 + 3/16`. The turns above
the universal one are wrapped digits (§22).

**Which zeros a level can see** `[P]` from §22. Put the Weierstrass formula in level units (`v(π_n) = 1`): `v(G_n) = μ n + Σ_α v(π_n − α)`
over the zeros `α` of the certificate function in the open disc. Three kinds of zero, by their depth relative to the level-`n` shell:
- *deep* (`v(α) > 1`, closer to the centre than the shell): each contributes exactly `1`, one finest digit, *however deep it is*; the
  torsion zeros of the chords are of this kind, and this is why a chord's depth is its torsion count;
- *on the shell* (`v(α) = 1`): contributes `v(π_n − α) ≥ 1`, more than one digit exactly when `α` is closer to the torsion point `π_n`
  than a generic shell point; these are the accidents of level `n`, and a shell zero belongs to one level only (at level `2n` it is
  shallow, at level `n/2` it is deep);
- *shallow* (`v(α) < 1`): contributes `v(α)`, a fraction of a digit; shallow zeros come in Galois-conjugate groups whose contributions
  sum to whole digits.
So depth is: turns, plus one digit per deep zero, plus the shell excess, plus the shallow fractions. The energy is the deep count; the
accident is the shell excess; the missing theorem (technique note §XIII) is that the shell excess at any level is less than one turn.

**Consequence: deep coincidences are harmless** `[P]`. A tie between two committees has ratio a unit power series `u(T)`, and its constant
term `u(0)` is a rational number built from odd parts of lags, of height at most about `(2n)^{10}`. It can be `2`-adically very close to
`−1` (a congruence among products of odd parts modulo a high power of two, up to a few dozen turns by Liouville). One might fear that
such a coincidence produces a deep accident. It does not: a deep value `u(0) + 1` means `u + 1` has a zero near the centre, and a zero
near the centre contributes exactly one digit at level `n` (the evaluation point is on the shell, far from the centre in the ultrametric
sense). Only zeros of `u + 1` *on the shell*, near the torsion point itself, produce the extra digits; and the Newton polygon of `u + 1`
puts zeros on the shell only along a segment of slope exactly `−1/n` (Kapranov, §24). The forbidden-rotation hypothesis is therefore not a
statement about rational coincidences among odd parts, which are allowed and cost one digit each; it is a statement about the slopes of
one Newton polygon at one level.

**In one sentence.** Depth is a mixed number: whole turns, plus a binary fraction whose digits are the deep zeros of the certificate
function, one digit each; the finite horizon adds a shell, and only what sits on that shell near the torsion point can be an accident.
**The prize is not proved.**

## 28. The fold unit `−1`: sign against bit, its place on the Pascal triangle, and its own matrix `[P]` elementary / `[D]`

**The fold unit.** The kernel of the fold is `{1, −1}`: the half turn `ζ^n = −1`, the aliasing sign of the wound counts, the deck
transformation of §23, the only relation of §24. As a `2`-adic number, `−1 = …1111 = Σ_{j ≥ 0} 2^j`: the geometric series of all octaves summed
to infinity *is* the sign. Truncated at the horizon it is `1 + 2 + … + 2^M = 2n − 1 ≡ −1 mod 2n`, which is why aliasing at the horizon
carries the sign. Negation is two's complement, complement every digit then add one: a carry chain. And `1 + (−1) = 0`: the series to
infinity plus one is zero, truncated it is `2n`, one carry out of the top. This is the geometric-series thesis in one line.

**`−1` and `1` against `0` and `1`** `[P]`. They are dual, not equal. The bits `{0, 1}` are the additive group `F_2`, the digit, depth; the
signs `{1, −1}` are the multiplicative group `μ_2`, the half turn, frequency. The map `x ↦ (−1)^x` is Pontryagin duality of `Z/2` with
itself, the smallest instance of the frequency–depth duality of §28 (toolkit). Modulo `2` they coincide: `−1 ≡ 1`, the sign is invisible,
because `v(−1 − 1) = v(−2) = n`: the sign is one turn. In the unit group `Z_2^× = {±1} × (1 + 4Z_2)` the sign is the torsion part, the one
piece the `2`-adic logarithm kills (`log(−1) = 0`), the obstruction between additive digits and multiplicative units. On the helix, `1`
sits at the centre (`π = 0`) and `−1` at depth exactly one turn (`π = −2`); the chord between them is `−2`.

**On the Pascal triangle** `[P]`. Row `e` evaluated at the two ends of the turn: at `π = 0` (the point `1`) it is the trivial character,
`Σ_k C(e, k) = 2^e`; at `π = −2` (the point `−1`) it is the sign character, `Σ_k C(e, k)(−2)^k = (−1)^e`. The sign is the inverse: `P^{−1} = DPD`
with `D = diag((−1)^k)`, the signed Pascal triangle, Möbius inversion of the subset sum. Modulo `2`, `P^{−1} ≡ P`: inversion equals
application, the sign is the bit. Over `Z` the sign splits the triangle into its even and odd depth columns, `(P ± DPD)/2`: the fold
applied to the depth axis itself, at its lowest digit.

**Its own matrix** `[P]`. The two-point DFT `H = [[1, 1], [1, −1]]`: `H² = 2` (the fold squared is one turn), eigenvalues `±√2` (the
half-unit of §26), determinant `−2` (the sign times a turn). It factors as `H = [[1, 0], [1, 1]] · [[1, 1], [0, −2]]`: the Pascal butterfly
followed by multiplication of the detail channel by the chord `−2`, which is §21's "the Hadamard butterfly with its difference divided by
the chord" in two-by-two form. Its triangle is the Kronecker power `H^{⊗M}`, the Sylvester–Walsh–Hadamard matrix `(−1)^{|e ∧ k|}`: the
character table of the elementary abelian group `(Z/2)^M`, the Boolean cube. Walsh relates to Sierpinski by
`H^{⊗M} = S · (triangular with diagonal (−2)^{popcount k})`: the Walsh coefficients are the fold sums reweighted by one turn per bit.

**Two worlds** `[D]`. Walsh is the carry-free world: `(Z/2)^M`, where every fold costs one full turn, all scales have equal weight, depth is
the popcount, and addition has no carries; modulo `2` the whole matrix is the all-ones matrix of rank one, the sign world has no shadow.
Sierpinski–Pascal is the cyclic ramified world: `Z/2^M`, where the fold at scale `b` costs `2^b`, depth is the weighted sum `Σ_{b∈k} 2^b`,
addition carries, and the matrix survives modulo `2` as the gasket. The two worlds share exactly one object, the Sierpinski gasket, and
differ by the weights of the folds: the helix of §22 is what the cyclic group adds to the Boolean cube. In the certificate the fold unit
appears three times: as the aliasing sign of the wound counts (frequency), as the quarter turn acting on `G` by `−1` (§25, `G` is `τ`-odd:
the certificate is a sign-eigenvector of the switching field), and as the factor `2` of the trace (one turn of content: the sign made
visible). **The prize is not proved.**

## 29. What the fold unit is: chirality, spin, inside-out, wrap, XOR, swap, the second axis, the gauge; and the DFT as its square root `[P]` elementary / `[D]`

**Chirality is the sign component of the exponent** `[P]`. The `2`-adic units split as `Z_2^× = {±1} × (1 + 4Z_2)`, and the sign
component of a unit `k` is `k mod 4 ∈ {±1}`. So "`k ≡ 1 mod 4`" says: the point's exponent has sign `+1`. The two chiralities are the two
signs; the reflection `k ↦ −k` (complex conjugation, `x ↦ 1/x`, inversion in the circle: inside-out) exchanges them; the half turn
`k ↦ k + n` preserves them. A chiral configuration is one whose exponents all lie in `Γ = 1 + 4Z_2`, the principal units, which is exactly
the domain where the `2`-adic logarithm and exponential are mutually inverse: chirality removes the one obstruction (the torsion `±1`) to
passing between multiplicative and additive. `Γ` is the Galois group of the cyclotomic `Z_2`-extension; it is topologically generated by
`5`, and the chiral classes at horizon `2n` are `k = 5^s`, `s ∈ Z/(n/2)`.

**The logarithmic coordinate** `[P]`. Write each chiral point as `k_i = 5^{s_i}` with `s_i ∈ Z_2`. Then:
- the Galois action (multiplication by a chiral unit) is translation of all `s_i` by the same amount; energy depends only on
  differences `s_a − s_b`, which is its Galois invariance;
- the fold (one level down) is dropping the top digit of `s` (`5^s mod 2^{M+1}` depends on `s mod 2^{M−1}`): time is digit truncation;
- the chord valuation is `2^{v_2(k_a − k_b)} = 2^{2 + v_2(s_a − s_b)} = 4 / |s_a − s_b|_2`, Coulomb in the log coordinate, the factor `4`
  being the conductor of chirality (the index of `Γ` in the units is `2`, and `v_2(5^s − 1) = 2 + v_2(s)`);
- the cross-chirality chord `k_a + k_b = 5^{s_a} + 5^{s_b}` has `v_2 = 1` always: a point and the reflection of another differ at the sign
  digit and nowhere deeper, so every such chord costs exactly `2`. This is the "`2` per pair" of the real coordinates `η = x + 1/x`, which
  pair each point with its reflection and are chirality-blind, and it is the `4N` of the energy formula for five points (ten pairs).

**The list** `[P]` / `[D]`. The fold unit `−1` is each of the following, in the stated sense:
- *chirality*: the sign component of the exponent, as above; `i` against `−i` is the same choice one level up (the two square roots of
  the sign are the two orientations);
- *spin*: the chiral points have odd exponent, so a full turn of the half circle (`k ↦ k + n`) multiplies their amplitude by `(−1)^k = −1`:
  they are spinors, double-valued on the folded circle, the antiperiodic (fermionic) sector of §23;
- *inside-out*: the reflection `x ↦ 1/x` is `F²/n` for the DFT matrix `F` (below), the operator form of the sign;
- *wrap*: `ζ^{e + n} = −ζ^e`, a frequency wrapping past the horizon costs the sign; two's complement is the same wrap on digits;
- *XOR*: `(−1)^x (−1)^y = (−1)^{x ⊕ y}`, multiplication of signs is addition of bits, the duality of §28;
- *swap*: exchanging two points negates the chord product, the Pfaffian antisymmetry, fermionic statistics; the swap law of the
  earlier notes is this sign tracked through the certificate;
- *the second rotation axis*: the depth helix; the fold unit is where the two axes mesh, a half turn on the frequency circle
  (`ζ^n = −1`) being one full turn on the depth helix (`−1 = 1 + (−2)`, `v(−2) = n`): the gear ratio of the two axes is the radix `2`;
- *the degree of freedom*: the lift `k` or `k + n` of each point is one bit, and changing it multiplies the amplitude by the sign: the
  gauge of §23, one bit per point per tick.

**The DFT and its inverse are the two square roots of the sign** `[P]` classical. With `F_{ek} = ω^{ek}`, `F² = n·R` where `R` is the
reflection `e ↦ −e`, and `F⁴ = n²`: the DFT is a quarter turn in operator space, with eigenvalues `1, i, −1, −i` (McClellan–Parks). The
inverse DFT is `F̄/n = RF/n`, the DFT with `ω^{−1}`: the same transform with the opposite orientation of the circle. So the fold unit's
"operations" are its two square roots, DFT and inverse DFT, clockwise and counterclockwise; their product is the identity, and either one
twice is the reflection, the sign itself. The eigenspaces of `F` are the four charge classes (the `Z/4` grading of §25, where the quarter
turn acts on the real coordinates by `i^{degree}`), and the Gauss sums of §16 are the eigenvectors; the certificate, being quarter-turn
odd, sits in the class of eigenvalue `−1`. Chirality enters once more here: the certificate's definition uses the quarter turn, not the
half turn, because the sign has two square roots and the certificate distinguishes them. **The prize is not proved.**

## 30. The digit-fold theorem: `(−1)^e` transposed to depth, and the certificate's depth from the digits of the Pell product `[P]` / `[T]` harness `o026gt` / `[D]`

**The sign character on depth.** On the level-`n` field the half turn is `σ: ζ_n ↦ −ζ_n`, i.e. the sign character `(−1)^{e'}` on the
frequencies `ζ_n^{e'}`; in the level-`2n` coordinate this is the quarter turn `ζ ↦ iζ` (the mistake to avoid: it is not `ζ ↦ −ζ`). In the
level-`n` depth variable `u = ζ_n − 1` (depth `2` in level-`2n` units) it is the involution `u ↦ −2 − u` of the disc, exchanging the centre
with the point one turn deep. On a `u`-expansion `f = Σ_j f_j u^j` with coefficients in `Z[i]`,

`(σf)_m = Σ_{j ≥ m} (−1)^j C(j, m) 2^{j − m} f_j`,

so to first order `σ` acts on the depth index by the sign `(−1)^m`: the frequency sign character becomes the depth parity, with Pascal
corrections one turn deeper per step. This is the self-duality of the fold unit (§28) made operational, and it is what `(−1)^e` does at
infinite level: the trace `1 + σ` projects onto even depths and the first correction brings in the neighbouring digit.

**The digit-fold identity** `[P]`. Dividing the trace by `2`,

`(Tr f)_m / 2 = [m even]·f_m − (−1)^{m+1}(m + 1) f_{m+1} + 2(…)`, hence `(Tr f)_m / 2 ≡ [m even]·(f_m + f_{m+1}) mod (1 + i)`.

Modulo the half-unit, the trace channel at even depth `m` is the sum of the two consecutive digits `m, m + 1` of the input, and at odd
depth it vanishes: the trace is the radix-2 fold of the depth digits in adjacent pairs. (Proof: the `j = m` term gives `(1 + (−1)^m) f_m`,
the `j = m + 1` term gives `2(m + 1) f_{m+1}` up to sign, and all further terms carry `2^{j−m} ≡ 0 mod 2`; `(m + 1)` is odd for `m` even.)

**The depth formula** `[P]` given §25 and Theorem C over `Z_2[i]`. Let `z = q_2·σq_1` be the Pell product, `z' = z / (2^t (1 + i)^h)` its
normalisation with `v(z') < n/2`, `g_j` the `u`-digits of `z'` and `A' = Tr(z')/2`. The terms `a_j u^j` of `A'` have valuations `2j + v(a_j)`
with `v(a_j) ∈ (n/2)Z`, pairwise distinct for `j < n/4`, so `v(A')` is read off its first unit digit. Therefore, with `j*` the first even
position at which the digits `g_{j*}, g_{j*+1}` differ in unit status:

`v(A') = 2 j*`,   and   `v(G) = [v(z) − v(z')] + n + v(A')`:

**the depth of the certificate is the content of the Pell product, plus one turn (the trace's factor two), plus twice the position of the
first broken digit pair of the normalised Pell product.** When no pair is broken below `n/4`, `A'` has half-turn content, `v(A') ≥ n/2`,
and the depth is decided one half-turn layer deeper by the same mechanism applied to the next digit layer.

**Measured** `[T]` (`o026gt`; levels `32`, `64`, `128`; five and seven points). Claims (1)–(3) hold in every sample, with the constant term
`2(N − 1)N(q_1)` always deeper. The unit digits of `z'` come in adjacent pairs at even positions (patterns such as `00001100`,
`0000110000110000`, `00001100110011000011001111000010`): **the Pell product is fold-odd to first order**, `z' ≡ ζ_n·(an element two rungs
down) mod (1 + i)`, which is the pairing `z̄' = (1 + u)·S(u²)`. The certificate measures the first broken pair. At level `32` every
five-point sample is fully paired through the first quarter horizon (so its depth is decided one layer deeper), and every seven-point
sample has the pattern `00001110`, broken at position `6`, giving `v(A') = 12` and the census constant `140 = (104 − 8) + 32 + 12` digit by
digit. At level `64` and `128` both regimes occur.

**Why the digits pair** `[D]`. Each real coordinate is `η_i = ζ^{−k_i}(ζ_n^{k_i} + 1) ≡ ζ^{−1}·ζ_{n/2}^{−(k_i − 1)/4}·((1 + u)^{k_i} − 1) mod 2`,
the exponent `(k_i − 1)/4` being an integer *because of chirality*; and for `k ≡ 1 mod 4`, `(1 + u)^k − 1 ≡ u·P(u⁴) + u⁴·R(u⁴) mod 2` with
`P(0) = 1`, so the odd chord's digits sit at positions `≡ 0, 1 mod 4` only. The Pell coordinates are odd-degree polynomials in the `η_i`
with Pell weights, so `q_j = Q_j/ζ` is, modulo `2`, a combination of products of such chords with level-`n/2` unit prefactors; the pairing
of the product's digits is the statement that these combinations lie in `ζ_n` times the level-`n/2` ring to first order. Making this a
theorem (the pairing holds for every admissible configuration) and bounding the first break by the energy is the missing theorem in its
sharpest form yet: **the first broken digit pair of the normalised Pell product occurs at position at most `(E_min + 4N − [v(z) − v(z')])/2`
plus a bounded amount, uniformly.** Everything else in `v(G)` is now an identity. **The prize is not proved.**

## 31. The class tower `1 mod 4, 8, 16, …` as the energy digits, accidents as carries, orientation, and the `2`-adic Euler formulas `[P]` elementary / `[D]`

**`5` and the class tower.** `5 = 1 + 4` generates the principal units `Γ = 1 + 4Z_2` (§29). Its `2`-adic logarithm has depth two:
`log 5 = 4 − 8 + 64/3 − … `, `v_2(log 5) = 2`. So `1 mod 4` is the fundamental angle of the Galois circle, and `1 mod 8, 16, 32, …` are its
octaves: `k ≡ 1 mod 2^{j+2}` iff `k = 5^s` with `2^j | s`. The classes are nested like the subgroups of a cyclic group, a chain, and a pair of
chiral points separates at exactly one level of the chain: the level `j` of the finest class `1 mod 2^{j+2}` containing both. Its energy is
`2^{v_2(k_a − k_b)} = 2^{j+2}`, a single binary digit at position `j + 2`. **The class tower is the set of energy digits**: a pair at the class
`1 mod 4` level has energy `4`, at the `1 mod 8` level `8`, and so on. The committee energy is the binary sum of these digits.

**Accidents are carries, in a precise sense** `[P]` via §30. Two kinds of carry occur.
- *Carries among positions* (the energy sum): two pairs separating at the same class level give `2^{j} + 2^{j} = 2^{j+1}`, one digit at the
  next level, the elementary coincidence in the tree (two chords of equal length); the couple merge is this carry at the top.
- *Carries between layers* (the trace): the digit-fold identity `(Tr)_j / 2 ≡ g_j + g_{j+1}` adds two adjacent digits of the Pell product;
  when both are `1` the sum is `2`, zero in the first half-turn layer with a carry into the next. An intact pair `11` is exactly a carry.
  The depth of the certificate is the position of the first pair that does *not* carry; a first layer that carries throughout pushes
  the question to the next half-turn layer, where the carried digits are added to that layer's own digits, a carry chain across layers.
So the accidents, in the sense of a certificate deeper than the energy predicts, are runs of carries in the trace's addition of adjacent
digit pairs, and the missing theorem (§30) is that the carry chain across layers stops within one turn, i.e. within two half-turn layers.
The digit array has two axes: positions (`u`-digits, the energy levels, the class tower) and layers (half-turn digits of the `Z[i]`
coefficients, the turns of the helix). The trace folds positions in pairs and carries upward in layers.

**Clockwise and counterclockwise** `[P]`. The two orientations appear once on each axis and once in the symmetry group, always as a sign
that depth cannot see and chirality can:
- on the circle: `ζ` against `ζ^{−1}`, the DFT with `e^{−iφ}` against the inverse with `e^{+iφ}`; the uniformisers `ζ − 1` and `ζ^{−1} − 1`
  differ by the unit `−ζ^{−1}`, so energy is orientation-blind;
- in the symmetry group: `5` against `5^{−1}`, translation `s ↦ s + 1` against `s ↦ s − 1` in the logarithmic coordinate;
- for the configuration: the class `1 mod 4` against its mirror `3 mod 4 = −1 mod 4`; complex conjugation `k ↦ −k` maps the admissible world
  to its mirror image, whose certificate is the complex conjugate with the same depth. The problem is posed in one orientation; `i`
  against `−i` is the same choice one level up (§29), and the certificate's quarter-turn oddness is its handedness.
- on the depth axis: the sign `(−1)^m` on the depth index, which is the inverse Pascal transform (`P^{−1} = DPD`, §28) and the first-order
  action of the half turn (§30). Inverse equals orientation reversal on both axes: archimedean `F^{−1} = F̄/n = RF/n` (reflection of the
  frequency index), `2`-adic `P^{−1} = DPD` (sign of the depth index).

**The `2`-adic Euler formulas** `[P]`. Archimedean: `e^{iφ} = cos φ + i sin φ`, `e^{iπ} + 1 = 0`, the DFT `X_k = Σ_e x_e e^{−iπek/n}` with inverse
`x_e = (1/2n) Σ_k X_k e^{+iπek/n}`, and the radix-2 step `X_k = E_k + e^{−iπk/n} O_k`, `X_{k+n} = E_k − e^{−iπk/n} O_k`, whose sign is
`e^{−iπ} = −1`: Euler's identity *is* the fold unit, the half turn of the twiddle. The `2`-adic counterparts, one for each exponential:
- *the fundamental angle*: `ζ = e^{iπ/n} = 1 + π`, so `π = ζ − 1 ≈ iπ_{arch}/n`: the uniformiser is the fundamental angle, to first order;
- *Euler's identity*: `(1 + π)^n + 1 = 0`, the Eisenstein relation, the pitch of the helix (§22); expanding it, `π^n = −2 − Σ_{0<m<n} C(n, m) π^m`,
  one turn is `−2` plus lower terms;
- *Euler's formula*: `ζ^k = (1 + π)^k = Σ_m C(k, m) π^m`, Mahler's binomial series in place of the exponential series, the Pascal
  triangle in place of `1/m!`; its real and imaginary parts are the real coordinate and its quarter turn, `x = (η − i·τη)/2` with
  `η = x + 1/x = 2 cos φ` and `τη = i(x − 1/x) = −2 sin φ`: cosine is the real coordinate, sine is its quarter-turn translate, and the quarter
  turn `τ` is the shift `φ ↦ φ + π/2` that turns one into the other;
- *the Galois circle*: `k = 5^s = (1 + 4)^s = Σ_m C(s, m) 4^m`, the exponential of the `2`-adic angle `s`; chirality is the condition that `k`
  lies in the image of this exponential; the Iwasawa isomorphism `5 ↦ 1 + T` is the Euler formula of the character variable, so the Galois
  DFT (Dirichlet characters, Gauss sums, §16) is the Mellin transform of Iwasawa theory;
- *the configuration point*: `ζ^{5^s}`, an exponential of an exponential: angle `s` (symmetry) to exponent `k` (frequency) to position
  (the circle). Two transforms live on it, the circle DFT in `k` and the Galois DFT in `s`; the fold (squaring) acts on both at once, and
  the digit-fold identity of §30 is the circle DFT's radix-2 step written in the depth variable with the sign on the depth index as its
  twiddle. **The prize is not proved.**

## 32. The staircase theorem: what the fold algebra proves about the carry chain, and a correction to §31 `[P]` / `[X]` partial / `[C]`

**Correction** `[X]` to the sentence in §31 "the missing theorem is that the carry chain across layers stops within one turn". The trace
depth `v(A')` is not the excess: `v(G) = c_z + n + v(A')` with `c_z + v(A') = 4N + E_min + excess` (§30), so part of the chain's length is
energy. At level `32` with five points, `c_z = 48` and `v(A') = 36 > n` with excess zero: the chain ran one full turn and that turn was
energy. The missing theorem bounds the chain *relative to the committee prediction*, i.e. the digits of the Pell product against the
energy, not the chain's length by itself. What follows is what the fold algebra proves about the chain unconditionally.

**The staircase** `[P]`. Write `z' = Σ_j g_j u^j` (`j < n/4`, `g_j ∈ Z[i]`) and `A' = Tr(z')/2 = Σ_m a_m u^m`. From `σu = −2 − u`,

`a_m = [m even]·g_m − (−1)^{m+1}(m + 1)·g_{m+1} + Σ_{j ≥ m+2} (−1)^j C(j, m) 2^{j−m−1} g_j`.

A digit at position `j` reaches position `m < j` with the coefficient `2^{j−m−1} C(j, m)`, whose `2`-adic valuation is `(j − m − 1)` turns plus
the Kummer carries of `C(j, m)` (the carries in adding `m` and `j − m` in binary). So carries move strictly downward in position and
upward in layers, at a cost of one turn per position step beyond the first, plus the Pascal triangle's own carries. The carry chain
across layers is governed by the carries across positions of the Pascal matrix: the two carry structures are one object.

**Three consequences** `[P]`.
1. *Odd leading position: no chain.* If the first unit digit of `z'` is at an odd position `j_0`, then `a_{j_0 − 1} = ±j_0·g_{j_0} + 2(…)` is a
   unit and `v(A') = 2(j_0 − 1)` exactly: the trace channel is one position shallower than the Pell product and there is no accident. (In
   every sample of `o026gt` the leading position is even, as the pairing `z' ≡ ζ_n·(two rungs down)` forces; so this case does not occur
   for admissible configurations, which is itself a statement about the Pell product.)
2. *The first turn is pure matching.* For `j_0` even with the pair `(j_0, j_0 + 1)` intact, the leading coefficient is
   `a_{j_0} = [g_{j_0} − g_{j_0+1}] − j_0·g_{j_0+1} + (j_0 + 1)(j_0 + 2)·g_{j_0+2} − …`. The bracket is the difference of the adjacent pair; the
   next two terms have valuation at least two layers (`j_0` even, `j_0 + 2` even). So **through the first two half-turn layers, one turn,
   the trace channel at the leading position is exactly the two-layer difference of the adjacent digit pair**: the chain continues
   through the first turn iff the pair matches in both layers, `g_{j_0} ≡ g_{j_0+1} mod 2`. No Pascal coefficient enters.
3. *Beyond one turn the injections are universal.* From the third layer on, the terms `j_0·g_{j_0+1}` and `(j_0 + 1)(j_0 + 2)·g_{j_0+2}` enter,
   with coefficients that depend only on the position, not on the configuration, and with valuations `2v_2(j_0)` and `2 + 2v_2(j_0 + 2)`
   layers. A chain longer than one turn therefore requires the deeper digits of the Pell product to cancel these universal injections
   exactly: `g_{j_0} − g_{j_0+1} ≡ j_0·g_{j_0+1} − (j_0 + 1)(j_0 + 2)·g_{j_0+2} + … mod (1 + i)^{ℓ}` for the chain to reach layer `ℓ`.

**What this does and does not prove.** It proves that the first turn of the chain is matching and nothing else, that the chain's
continuation beyond one turn is a cancellation of the Pell product's deeper digits against a universal Pascal operator, and that the
cost of resurfacing at lower positions is Kummer's carry count. It does not bound the chain: the digits of the Pell product are
configuration-dependent and the fold algebra does not compute them. The missing theorem in this language `[C]`: *the deeper digits of the
normalised Pell product of an admissible configuration do not reproduce the universal Pascal injections beyond the layer the energy
accounts for.* This is the forbidden-rotation hypothesis in digits: a configuration whose Pell product cancels a universal,
configuration-independent operator to high order is one with a hidden symmetry, and admissibility is meant to exclude it. The fold
algebra has reduced the hypothesis to a non-degeneracy of one element against one universal operator; it has not proved it.

**On the two intuitions.** The fold is the mechanism of octaves and orbits in this exact sense: the fold generates the time direction
(octaves, the powers of two in an overtone) and the Galois group generates the orbits (the odd part of the overtone), and the two
commute (§23). The Fourier transform is the operation of the gauge in this exact sense: the gauge acts on amplitudes by local signs,
multiplication by `(−1)^e` in frequency, and the transform conjugates it to the half turn in position, `F·(sign)·F^{−1} = shift by n`; under
the transform the gauge becomes geometry. **The prize is not proved.**

## 33. Why the digits pair: the two Pell coordinates are mirror images about `ζ_n` `[T]` harness `o026gt` claim 5 / `[P]` reductions / `[C]`

**Fold channels of a level-`n` element modulo the half-unit.** In `F_2[u]/(u^{n/4})` (the level-`n` ring modulo `1 + i`), every element is
`A(w) + (1 + u)·B(w)` with `w = u²` and `A, B ∈ F_2[w]`: `A` is the even channel (a function of `w ≡ ζ_{n/2} − 1`, two rungs down), `(1 + u)B`
the odd channel (`1 + u ≡ ζ_n`). In digits: the odd positions carry `B`, the even positions carry `A + B`. "Paired digits" (§30) means
`A = 0`: the element is `ζ_n` times something two rungs down.

**The pairing of the product reduced to one relation** `[P]`. For the normalised Pell coordinates `q_j' = A_j + (1 + u)B_j`,

`q_1' q_2' = [A_1A_2 + (1 + w)B_1B_2] + (1 + u)[A_1B_2 + A_2B_1]`  (char `2`, `(1 + u)² = 1 + w`),

so the product's digits pair iff `A_1 A_2 = (1 + w) B_1 B_2`.

**Measured** `[T]` (`o026gt` claim 5; levels `32`, `64`, `128`, five and seven points, every sample): `A_1 A_2 = (1 + w) B_1 B_2` holds, with
the two coordinates individually *not* paired and not squares (patterns such as `01101011`, `0001010000111011`). Where in addition
`A_1B_2 + A_2B_1 = 0` the first-layer product vanishes and the pairing question moves one half-turn layer deeper.

**Reading: mirror images about `ζ_n`** `[P]` given the relation. Write `r_j = A_j / B_j` (an element of `F_2((w))`, two rungs down). Then
`q_j' = B_j·(r_j + ζ_n)` and the relation says `r_1 r_2 = (1 + w) = ζ_n²`. So the two effective points `r_1, r_2` are exchanged by the
inversion `X ↦ ζ_n²/X`, the reflection of the circle through the point `ζ_n`: **modulo the half-unit, the second Pell coordinate is, up to
a unit two rungs down, the mirror image of the first about `ζ_n`**. Consequently

`q_1' q_2' = B_1 B_2 (ζ_n + r_1)(ζ_n + ζ_n²/r_1) = ζ_n · (B_1 B_2 / r_1) · (ζ_n + r_1)²`,

`ζ_n` times a unit two rungs down times a perfect square: that is the pairing, and it is the same mechanism as the virtual-antipode
factorisation `ζ^{2a} − ζ^{2b} = (ζ^a − ζ^b)(ζ^a + ζ^b)` (§13, §23): a chord times its mirror chord is a unit times a square. The effective
points `r_j` are the "effective charges" of toolkit §12 (there `R = (e_2 + e_3 ρ)/(1 + e_1 ρ)` in terms of the Pell ratio `ρ = a/b`) seen in
digits, and the mirror relation is the first-order form of the non-reducibility structure.

**What this gives.** The pairing, and hence the §30 depth formula's first-layer input, is explained by one relation between the two Pell
coordinates, which has a geometric meaning (mirror images about the generator of the last fold) and a plausible algebraic source: the
Pell norm identity `a² − 2b² = ∏_i (η_i² − 2)` together with chirality, which fixes the `ζ`-degree of every symmetric function of the real
coordinates (`e_j` has degree `−j` in `ζ`, `b` degree `−N`, `a` degree `−(N − 1)`, so `ρ = a/b` is `ζ` times a level-`n` element). Proving
`r_1 r_2 = ζ_n²` from these is the next step and would make the first layer of the digit-fold formula a theorem for every admissible
configuration `[C]`. The missing theorem is then entirely about the deeper layers: the first broken pair against the energy (§30), i.e.
the deeper digits against the universal Pascal injections (§32). **The prize is not proved.**

## 34. Phase and scale: "mod `π`" and "mod `e`", and how the fold wraps one into the other `[P]` elementary / `[D]`

**The two coordinates.** Archimedean polar form `z = e^{s}·e^{iφ}`: a scale `s = log|z|` (measured in `e`-folds, "mod `e`" is `s mod 1`) and a
phase `φ` ("mod `π`": angles modulo the half turn, the resolution at which the sign is invisible). They are independent: the plane is a
cylinder `R × S¹`, the phase wraps and the scale does not. The `2`-adic form `x = π^{v}·u`: a depth `v` (scale: turns are factors of `2`,
"mod `2`" is depth modulo one turn) and a unit `u` (phase: the digits after the first; "mod `π`" is reduction modulo the uniformiser, the
first digit, the residue field `F_2` where every point of the circle is `1`). They are *not* independent: `π^n = −2·unit` (the helix) says
that `n` steps of phase-depth are one factor of scale together with the sign. The `2`-adic world has one coordinate, the digit string;
scale is the position of its first `1`, phase is everything after.

**Where they meet.** In both worlds the two coordinates meet at `−1`: archimedean, `e^{iπ} = −1`, the half turn of phase is the sign of the
scale; `2`-adic, `(1 + π)^n = −1`, `n` phase steps are one turn with the sign. The fold unit is the junction of phase and scale (§28), and
the gear ratio of the junction is the radix.

**How the fold transforms them** `[P]`. Squaring:
- archimedean: `(s, φ) ↦ (2s, 2φ mod 2π)`: scale doubles without wrapping, phase doubles and wraps, forgetting the half turn (`φ` and
  `φ + π` have the same double): the sign is the kernel;
- `2`-adic: `(v, u) ↦ (2v, u²)`: depth doubles in absolute units (conserved in level units, §23), and the unit squares,
  `u = ±(1 + πa) ↦ 1 + 2πa + π²a²`: the sign is forgotten (the same kernel), the first phase digit `a` moves to depth two (Frobenius: digit
  positions double), and the cross term `2πa` is a *carry into the next turn*. That carry is the wrap of the scale coordinate, which the
  archimedean world does not have: because `2 = π^n·unit`, phase digits that overflow become a scale digit. In level units, the depth of
  a chord is conserved and its digit pattern is Frobenius-shifted; in absolute units every digit moves one octave down the helix.

**The exact law of the wrap: the trace** `[P]` (§30). The half-turn trace `1 + σ` is the fold's projection. Archimedean: `f(φ) + f(φ + π) = 2·(even
harmonics of f)`, the trace folds the frequency index modulo two and produces the factor `2`. `2`-adic, in the depth variable `u` of the
level-`n` field: `(Tr f)_m / 2 ≡ f_m + f_{m+1} mod (1 + i)` at even `m`, zero at odd `m`: the trace folds the *depth digits in adjacent pairs*
and produces the factor `2`. The two are Pontryagin dual (the sign character on frequency is depth parity to first order, §30). Reading the
`2`-adic law as the wrap: two adjacent "mod `π`" digits are added; if both are `1` their sum is `2`, one "mod `e`" unit, a carry into the next
half-turn layer; if one is `1` the sum is a unit digit at that depth and the carry chain stops. So **"mod `π`" wraps into "mod `2`" exactly
through the digit-fold identity: pairs of phase digits become scale carries**, and the depth of the certificate (§30) is the position of the
first pair that does not wrap.

**In the problem.** Modulo `π` the configuration collapses to the point `1` (the end of time, §23); modulo `π²` the real coordinates vanish
(`v(η) = 2`); the hole field sits at depth `4`; the Pell coordinates have depth in the tens; the trace channel of the Pell product is where
the adjacent-digit wraps are read, and the certificate is one turn (the factor `2` of the trace: "mod `e`" made visible) plus the position
of the first non-wrapping pair ("mod `π`" read to the first failure). The content of the Pell product is its accumulated scale, its digit
pattern its phase; the fold carries phase into scale one pair at a time. **The prize is not proved.**

## 35. Fourier as multiplication, and the two ends of the tower: mod `0` and mod `1` `[P]` classical / `[D]`

**Fourier is the exponential: additive made multiplicative.** Complex multiplication adds logarithms and phases: `e^{s_1 + iφ_1}·e^{s_2 + iφ_2}
= e^{(s_1 + s_2) + i(φ_1 + φ_2)}`. The Fourier transform does the same for functions: convolution (addition of positions) becomes
pointwise multiplication, translation by `a` becomes multiplication by the phase `e^{−iωa}`, and the characters `e^{iωt}` are exactly the
functions that turn addition into multiplication. The DFT matrix `ω^{ek}` is the exponential map `Z/2n → μ_{2n} ⊂ C^×` written out: the
transform is polynomial evaluation at the circle, `X(ω^k) = Σ_e x_e ω^{ek}`. In the ring `Z[ζ]` the two structures are both present and the
transform is the bridge: multiplying two elements is the (negacyclic) convolution of their wound-count vectors, and at the twins or the
Galois embeddings it is pointwise multiplication; the norm is the product of the transform's values. The chord product `∏(ζ^a − ζ^b)` is a
convolution of two-tap filters, which is why the fold network computes it (§21). The `2`-adic form of the same statement is Mahler's
`ζ^k = (1 + π)^k = Σ C(k, m) π^m`: the Pascal matrix is the exponential written out, and in the chord basis multiplication adds depth
indices with carries (`t_b² = t_{b+1} − 2t_b`: the square of a chord is the next chord, minus one turn times the chord), the `2`-adic
"addition of logarithms". So the intuition is exact: Fourier is to translation and convolution what the exponential is to addition; it is
the operation that makes the group law of the circle, complex multiplication of units, into the pointwise product.

**Mod `0` and mod `1`** `[P]` classical. They are the two ends of the tower of moduli and they are Pontryagin dual.
- Mod `0` is no reduction: `Z` (or `Z_2`, or the field of characteristic zero): the smooth domain, where the exponential `k ↦ (1 + T)^k` has
  trivial kernel, nothing aliases, no accident exists, and the depth is the exact Weierstrass count (§22). For the configuration it is the
  description by digit strings: compatible lifts `k ∈ Z_2`, the solenoid coordinate, time-like.
- Mod `1` for a real quantity is the fractional part: `R/Z`, the circle. For the configuration it is the description by angles
  `θ ∈ Z[1/2]/Z`, the dyadic fractions modulo one (§26); for depth it is the helix angle, depth modulo one turn, with the integer part
  ("div `1`") the content. (Mod `1` for an integer is total collapse, the zero ring: the end of time, every point at `1`, the universal values
  `Φ_N(1, …, 1)`; this is the other reading and it is the terminal object of the tower.)
- The duality: `Ẑ = R/Z` and, `2`-adically, `(Z_2)^ = Q_2/Z_2 = Z[1/2]/Z`. The pairing is `(k, θ) ↦ e^{2πikθ} = ζ^k`, well defined for a `2`-adic
  integer `k` and a dyadic angle `θ` because `2^j θ ∈ Z` for large `j` and `k mod 2^j` decides the value. **The two descriptions of the
  configuration, digit strings (mod `0`) and dyadic angles (mod `1`), are Fourier dual, and the pairing between them is the complex
  exponential `ζ^k`, whose `2`-adic expansion is Mahler's series.** This is the precise content of "Fourier is multiplication": the
  character that pairs the two coordinates is a product of a `2`-adic integer and a dyadic fraction in the exponent.
- Every actual modulus sits between the two ends: mod `π` (one digit, the residue field), mod `2` (one turn), mod `2^j` (the horizon, the
  self-dual finite circle `Z/2^j`), mod `p` (the snapshot). The tower `Z/2^j` has dual the Prüfer group of dyadic angles, and the limits
  are the two ends.

**The certificate in these terms.** With windings `w ∈ Z` (mod `0`) and coefficients `a_w` of `Φ_N` grouped by winding, `G = Σ_w a_w ζ^w` is the
Fourier transform of the integer sequence `a` evaluated at the fundamental angle `θ = 1/2n` (mod `1`); the wound counts are its aliasing to
the finite circle (mod `2n`), and the snapshots its values at the twins (mod `p`). An accident is a zero of a Fourier series with integer
coefficients at a dyadic angle, i.e. a cyclotomic factor of power-of-two conductor in the Laurent polynomial `Σ a_w z^w`; by de Bruijn
(§24) such factors come only from the antipodal relation, so every accident is an aliasing cancellation. The thesis "fine at mod `0`,
accidents at mod `2n`" is the statement that the Fourier transform of `a` is a nonzero function whose zeros at dyadic angles are the ones
the finite circle forces. **The prize is not proved.**

## 36. Toward the mirror relation: what the Pell norm identity gives, the leading forms of the Pell coordinates, and what is still missing `[P]` / `[T]` harness `o026gu` / `[C]`

**Why the norm identity alone cannot do it.** The mirror relation (§33) is a statement about the *leading digits* of `Q_1` and `Q_2`, and
each coordinate is a deep cancellation of its own terms: `Q_1 = b + e_1 a` has `v(e_N) = 2N` for both terms and `v(Q_1)` in the tens, so
the leading form is not read off `b` and `a` separately; the identity `b² − 2a² = ∏(η_i² − 2)` constrains `(a, b)` but not the direction of
the cancellation. The proof has to pass through the cancellation. Here is what does come out exactly.

**The Pell coordinates as `√2`-parts** `[P]`. With `P = b + a√2 = ∏(√2 − η_i)` and the truncated Pell values `P_1 = √2 − e_1`,
`P_3 = 2√2 − 2e_1 + e_2√2 − e_3` (the degree-one and degree-three truncations of the characteristic polynomial, at `Y = √2`),

`Q_1 = −[P·P̄_1]_{√2}`,  `Q_2 + 2Q_1 = −[P·P̄_3]_{√2}`,

the `√2`-parts of `P` against the conjugates of its truncations (`[·]_{√2}` the coefficient of `√2`, bar the conjugate `√2 ↦ −√2`, which is the
restriction of the Galois generator `σ_5`). The constant can be absorbed: `G = Q̃_2·τQ_1 + τQ̃_2·Q_1` with `Q̃_2 = Q_2 + (N − 1)Q_1`, no
constant term, and `r̃ = Q̃_2 / Q_1` is the shifted Pell ratio of §25. For `N = 3`, `Q_2 = −2Q_1` identically, so `G ≡ 0`: the certificate
needs five points because three give the degenerate ratio `−2`, which is a square (`−2 = i(1 + i)²`) and sits in the even channel.

**Hole potentials.** `√2 − η_i = −x_i^{−1}(x_i − ζ_8)(x_i − ζ_8^{7})` and `−√2 − η_i = −x_i^{−1}(x_i − ζ_8^3)(x_i − ζ_8^5)`, so `P` and `P̄` are the
chord products from the configuration to the two pairs of holes, and `η_i = x_i^{−1}(x_i − ζ_8²)(x_i − ζ_8⁶)` the chords to the quarter
points. With `H_m = ∏_i (x_i − ζ_8^m)`: `P ∝ H_1H_7`, `P̄ ∝ H_3H_5`, `e_N ∝ H_2H_6`; the quarter turn shifts the hole index by two. The Pell
vector is the hole potential (toolkit §12) in this exact form.

**The leading forms are committee sums** `[P]` algebra / `[T]` `o026gu` (levels `32`, `64`, five and seven points, sixteen samples).
`Q_1 = e_N(N − 1 + Σ_{i≠j} η_i/η_j) + 2(…)` and `Σ_{i≠j} η_i/η_j = Σ_{i<j}(η_i + η_j)²/(η_iη_j) − N(N − 1)`, with `N − 1` and `N(N − 1)` even, give

`Q_1 = Σ_{|S|=2} e_1(S)²·η_{S^c} + (deeper)`,   and likewise   `Q_2 = Σ_{|S|=4} e_3(S)²·η_{S^c} + (deeper)`

(`η_{S^c}` the product over the complement). Measured: the remainders are deeper than `v(Q_j)` by about a turn, and `v(pair sum) = v(Q_1)`
exactly. So the first Pell coordinate is a sum over two-point committees of the squared real chord times the complementary product, the
second a sum over four-point committees; the certificate's five-point committees arise from their products. The real chord has depth
`v(η_i + η_j) = v(η_i − η_j) = 2 + ν_{ij}` (one cross-chirality digit plus the chord level, §29), so the pair term has depth `2N + 2ν_{ij}`.

**The parity law one level down** `[T]`/`[M]`. `v(Q_1) = 2N + 2ν*`, with `ν*` the smallest chord level occurring an odd number of times
among the pairs, in eleven of the sixteen harness samples; at level `32` with five points the number of level-`4` pairs is `p(5 − p)` for the split `(p, 5 − p)`
of the points between the two classes modulo `8`, always even, so the level-`4` terms always tie and cancel. The two exceptions are tie
resolutions: the even count of equal-level terms cancels only to a finite depth (`34` instead of `42`, `62` instead of `78` at level `64`),
exactly the mechanism of §20 inside one Pell coordinate.

**The chirality form of the real coordinate** `[P]`. Exactly, `η_i = ζ^{−1}(c_i + ζ_n c_i^{−1})` with `c_i = ζ_{n/2}^{−(k_i − 1)/4}`, a root of
unity two rungs down; the exponent is an integer because `k_i ≡ 1 mod 4`. So each real coordinate is a unit times `(ζ_n + c_i²)`: a chord
from `ζ_n` to the effective point `c_i² = ζ_n^{1 − k_i}`, and the mirror of that effective point about `ζ_n` is the effective point of the
reflected exponent `−k_i`. Complex conjugation acts on `q_j = Q_j/ζ` by `c(q_j) = ζ_n q_j`, which mirrors effective points, so every Pell
coordinate's effective point is unitary: `c(r_j) = 1/r_j`.

**What remains** `[C]`. In the fold channels (§33) the mirror relation reads `r(q_2) = ζ_n² / r(q_1)`, equivalently that the leading forms of
`Σ_{|S|=4} e_3(S)²η_{S^c}` and `Σ_{|S|=2} e_1(S)²η_{S^c}` have the same effective point modulo `2`, with every `η_l = B_l(ζ_n + c_l²)` explicit.
Reality gives one relation (`c(r_j) = 1/r_j`); the mirror relation is a second, between the two coordinates, and it has not been derived. It
is now an identity in the group ring of the roots of unity two rungs down, modulo `2`, in the explicit variables `c_l`: finite, concrete,
and open. **The prize is not proved.**

## 37. Cosine, sine and the third chirality: the Klein four-group, `a + bi + cj`, and its reading in mod and log `[P]` classical / `[D]`

**Cosine transform, sine transform.** `e^{−iωt} = cos ωt − i sin ωt`: the DFT splits into the discrete cosine transform on reflection-even
signals and the discrete sine transform on reflection-odd ones. Reflection is `c: ζ ↦ ζ^{−1}` (`k ↦ −k`, complex conjugation, the
orientation reversal of §29). The fold's own split, even against odd frequencies, is the other involution `σ: ζ ↦ −ζ` (`k ↦ k + n`, the half
turn). The two commute and generate the Klein four-group `V = {1, σ, c, σc}`, whose third nontrivial element `σc: k ↦ n − k` is the antipodal
reflection. Admissibility's "no two points in one Klein class" is exactly: no two exponents in one orbit of `V`. So the third chirality the
user senses is real: a signal has a parity under each of three involutions, frequency parity (`σ`), reflection parity (`c`), and their
product, and the DCT/DST split is the `c`-parity while the radix-2 split is the `σ`-parity.

**The three quadratic subfields** `[P]` classical. Over the fixed field of `V`, the real subfield `F = Q(ζ_n)^+` one rung down, the field
`Q(ζ_{2n})` is biquadratic with three intermediate fields: `K_1 = Q(ζ_n)` (even frequencies, fixed by `σ`), `K_2 = Q(ζ_{2n})^+ = F(η)` (the real
coordinates, cosine, fixed by `c`), and `K_3 = F(ζ − ζ^{−1})` (sine, fixed by `σc`). With `η_n = ζ_n + ζ_n^{−1} ∈ F`: `K_1 = F(√(η_n² − 4))`, `K_2 =
F(√(η_n + 2))`, `K_3 = F(√(η_n − 2))`, the half-angle formulas for sine and cosine, and `ζ_n − ζ_n^{−1} = (ζ + ζ^{−1})(ζ − ζ^{−1})`: **cosine
times sine at level `2n` is sine at level `n`**, the double-angle formula. That is the multiplication rule of the three chiralities, and
it is the fold: going down one rung multiplies the two half-angle chiralities into the lower one. The algebra is commutative (biquadratic),
not quaternionic: `i² , j², k² ∈ F` and `ij ∝ k`.

**`a + bi + cj (+ dk)`.** Decomposing an element over `F` into its four `V`-isotypic parts is the Fourier transform on the Klein group, the
Walsh matrix of order four, `H ⊗ H` (§28). At the bottom of the tower (`n = 4`, `Q(ζ_8)` over `Q`) the three nontrivial components are
literally `i`, `√2`, `√−2`: the three quadratic subfields `Q(i)`, `Q(√2)`, `Q(√−2)` of the eighth cyclotomic field, with characters `χ_{−4}`,
`χ_8`, `χ_{−8}`, and the hole `ζ_8 = (1 + i)/√2` relates them. The certificate uses exactly these: the quarter turn `τ` (`i`), the Pell vector
(`√2`), and their product (`√−2`, the second dipole channel of toolkit §12). In the construction, `Q_j(η)` lives in the cosine world, `τQ_j`
in the sine world (`τ` turns cosine into sine, §31), and their product lands in the even world `K_1 = Q(ζ_n)`: `G ∈ Q(ζ_n)` (§25). The
certificate is cosine times sine, the double-angle fold applied to the Pell coordinates.

**Mod and log** `[P]`. The Klein group is the subgroup `{±1} × {1, 1 + n}` of the units modulo `2n`: `c` is the sign (the torsion component
of `Z_2^× = {±1} × Γ`, the chirality digit at `4`), `σ` is multiplication by `1 + n`, the element of order two in `Γ`, the *top digit* of the
Galois logarithm (`s ↦ s + n/4` in the coordinate `k = 5^s`), and `σc` is both. The logarithm kills `c` (`log(−1) = 0`) and reads `σ` as its
last place. In "mod" terms, `c` is reduction modulo the sign (orientation), `σ` is reduction modulo `n` (aliasing), `σc` modulo both. At the
bottom rung the three characters are read off `k mod 8`: `χ_{−4}` is the digit at `4` (chirality), `χ_8` distinguishes `k ≡ ±1` from `±3 mod 8`,
the digit at `8`, which is the *first* digit of the Galois logarithm (`s mod 2`, since `5 ≡ 5 mod 8` and `log 5` has depth two, §31), and
`χ_{−8}` is their product. So in `a + bi + cj`: `b` reads the torsion the logarithm cannot see, `c` reads the first digit of the logarithm,
and the Pell direction `√2` is tied to the Galois generator `5` for this reason (`σ_5` conjugates `√2`, §36). Beyond `8` the characters of
`(Z/2^j)^×` are no longer quadratic, so the chiralities stop at three: the class tower `1 mod 4, 8, 16, …` (§31) continues as digits but only
its first two digits are signs. **The prize is not proved.**

## 38. The fold between sine and cosine; mod `i`, `2i`, `−1`; mod `3`, `5`, `7` `[P]` elementary / classical / `[D]`

**The fold connects sine and cosine by the double angle, which is complex squaring** `[P]`. `(cos θ + i sin θ)² = (cos²θ − sin²θ) + i(2 sin θ cos θ)`:
the approximation channel of the fold is `cos 2θ = cos²θ − sin²θ`, a difference of squares, and the detail channel is `sin 2θ = 2 sin θ cos θ`,
the cross term carrying the factor `2`, one turn. In the problem's variables, `η = x + 1/x = 2cos θ` and `τη = i(x − 1/x) = −2 sin θ`:

`η² = η_n + 2`,  `(τη)² = 2 − η_n`,  `η² + (τη)² = 4`,  `η·τη = −2·(τ_nη_n)/…` (the cross term is one turn deep),

with `η_n = ζ_n^k + ζ_n^{−k}` the real coordinate one rung down. The half-angle formulas `cos²θ = (1 + cos 2θ)/2`, `sin²θ = (1 − cos 2θ)/2` are
these identities, and the constant `2` is the carry: the square of a coordinate at one rung is the coordinate at the next rung plus one
turn. `2`-adically, cosine and sine are nearly equal (`i ≡ 1` modulo the half-unit): `v(η − τη) = n/2 + 2`, so the two coordinates agree to
half a turn and their squares to a full turn, which is why the difference of squares `η² − (τη)² = 2η_n` is one turn deeper than either square.
The fold squares the symmetry too: `τ² = σ`, so the quarter turn that exchanges cosine and sine at one rung becomes the sign at the next:
the cosine/sine chirality of §37 is what the fold turns into the fold unit. Cosine is the trace of `x` under reflection and `i`·sine the
anti-trace, so cosine and sine are the two channels of the *reflection* fold, while even and odd frequency are the channels of the
*half-turn* fold; the identity `(x + 1/x)² = (x² + 1/x²) + 2` is how the two folds compose, with the `2` as the carry.

**The Pell norm identity is the fold** `[P]`. Since `η² − 2 = x² + 1/x²` exactly, the Pell norm is

`b² − 2a² = ∏_i (η_i² − 2) = ∏_i η_i^{(n)} = e_N(folded configuration)`,

the top symmetric function of the configuration one rung down, of depth `4N` (each folded coordinate has depth `4`): the hole term of the
energy formula is the depth of the Pell norm. The Pell value `P = ∏(√2 − η_i)` is thus a square root of the folded `e_N` in `Q(√2)`, a half
step down the helix, exactly as `√2` is the half step from `1` to `2`. (This sharpens §36, where the identity was used only as a constraint
on `(a, b)`.)

**Mod `i`, `2i`, `−1`** `[P]`. Two readings, both exact.
- *As ideals*: `(i) = (−1) = (1)`, units, no reduction; `(1 + i)` is the half-unit, half a turn, residue field `F_2`; `(2i) = (2)`, one turn,
  `Z[ζ]/2 = F_2[T]/(T^n)`, the fat point of §22 where all parity structure (Sierpinski, pairing, digit-fold) lives.
- *As symmetries*: "mod `−1`" identifies `x` with `−x`, the half turn, one rung down (`Q(ζ_n)`, frequencies modulo `n`, the fold); "mod `i`"
  identifies `x` with `ix`, the quarter turn, two rungs down (`Q(ζ_{n/2})`, the `τ`-fixed field in which the certificate's non-unit part lives,
  §25); "mod `2i`": `2i = (1 + i)²` is the square of the half-unit, so it is one turn, and the sign in it is invisible.

**Mod `3`, `5`, `7`** `[P]` classical. An odd prime `q` is unramified in the tower; its Frobenius is the Galois rotation `ζ ↦ ζ^q`, so "mod `q`"
is a snapshot in which the twins are grouped into Frobenius orbits of size the order of `q` modulo `2n`, and the configuration is seen
modulo the rotation by `q`. The first three odd primes represent the three nontrivial classes modulo `8`, i.e. the three nontrivial elements
of the Klein group of §37, and each keeps exactly one of the three chiralities `i`, `√2`, `√−2`:
| `q` | `q mod 8` | `χ_{−4}` (`i`) | `χ_8` (`√2`) | `χ_{−8}` (`√−2`) | what survives |
|---|---|---|---|---|---|
| `3` | `3` | `−` | `−` | `+` | `√−2 ≡ 1`; `i` and `√2` need `F_9` |
| `5` | `5` | `+` | `−` | `−` | `i ≡ 2`; Frobenius is the Galois generator, each chiral class one orbit |
| `7` | `7` | `−` | `+` | `−` | `√2 ≡ 3`; Frobenius is conjugation-like, the real direction survives |
| `p ≡ 1 mod 2n` | `1` | `+` | `+` | `+` | everything: the full snapshot of §28 |
Mod `5` is the Galois circle itself: the Frobenius at `5` is the clockwise step `s ↦ s + 1` of §31, the chiral points form a single orbit, and
the quarter turn exists as the residue `2`. Mod `7` the Pell direction survives and the quarter turn does not. Mod `3` only the product
chirality survives. Odd moduli also mark where the radix-2 smoothness would end: a conductor divisible by `3` admits the triangle relation
`1 + ω + ω² = 0`, the first vanishing sum beyond the antipodal one (§24), and tame ramification with depths in thirds (§27); the prize's
tower has none of this, so odd primes enter only as snapshots with a Galois rotation for Frobenius, never as depth. **The prize is not
proved.**

## 39. Linear algebra for the product, and whether the field is the fourth dimension `[P]` elementary / `[D]`

**Multiplication is a matrix: the circulant.** Multiplication by an element `G` of `Z[ζ]` on the frequency basis is the negacyclic circulant
of its wound counts (`ζ^n = −1` supplies the sign at the wrap). Its eigenvalues are the DFT values of `G` at the conjugates, its
determinant is the norm, its trace is the field trace; the Cooley–Tukey permutation writes it in `2 × 2` blocks, which is the fold as block
linear algebra (§18). Multiplication by `ζ` itself is Weyl's shift, the clock–shift pair being diagonalised by the DFT. In the chord basis
(§21) the same matrices are triangular with respect to the depth filtration, and multiplication by `π` is the shift with carries.

**The Pell recursion is a product of `2 × 2` matrices** `[P]`. In the basis (`√2`-part, rational part) of `Q(√2)`, multiplication by `√2 − η` is
`M(η) = [[−η, 1], [2, −η]]`, the companion matrix of `Y² − 2` shifted by `η`, and the harness recursion `(a, b) ↦ (b − ηa, 2a − ηb)` is exactly this
matrix. So the Pell vector is a matrix product applied to the unit vector,

`(a, b)ᵀ = M(η_N) ⋯ M(η_1) (0, 1)ᵀ`,   with   `det M(η_i) = η_i² − 2 = η_i^{(n)}`,

the folded coordinate: the Pell norm identity of §38, `b² − 2a² = ∏ η_i^{(n)}`, is `det` of the product. The Pell coordinates are linear forms
in this vector, `Q_1 = ℓ_1·(a, b)` with `ℓ_1 = (e_1, 1)` and `Q_2 = ℓ_2·(a, b)` with `ℓ_2 = (e_3, e_2)`.

**The certificate is a bilinear form between the two chiralities** `[P]`. With `v = (a, b)` the Pell vector of the cosine world and `τv` its
quarter-turn image (the Pell vector of the sine world, §37),

`G = vᵀ · [ ℓ_2 (τℓ_1)ᵀ + ℓ_1 (τℓ_2)ᵀ + 2(N − 1)·ℓ_1 (τℓ_1)ᵀ ] · τv`,

a `2 × 2` bilinear form pairing cosine-world against sine-world data, whose value lands in the even world (`G ∈ Q(ζ_n)`, §25). To half a turn
`τ` is the identity (`i ≡ 1`), the form is symmetric and `τv ≡ v`, so `G ≡ 2·vᵀ ℓ_1 ℓ_2ᵀ v = 2 Q_1 Q_2`: the monopole channel and its factor `2`
(§25) are the symmetrisation of the bilinear form. The dipole channel is the antisymmetric remainder.

**The four-dimensional block is diagonalised by the Klein transform** `[P]`. Over the real subfield `F` one rung down, the field is the
commutative algebra `F ⊕ F√d_1 ⊕ F√d_2 ⊕ F√d_3` with `√d_2 √d_3 = √d_1`, `√d_1 √d_2 = d_2 √d_3`, `√d_1 √d_3 = d_3 √d_2` (§37). Multiplication by an
element is a `4 × 4` matrix over `F`, and the Walsh matrix of order four (the characters of the Klein group) diagonalises it: the four
components become the four Galois conjugates and the product becomes componentwise. This is "Fourier is multiplication" (§35) at the scale
of two ticks.

**Is the field the fourth dimension, time?** `[D]` No axis of it is; time is its logarithm. Each tick (one fold, one squaring) is one quadratic
extension, so the dimension of the field over `Q` is `2^{ticks}`: `n = 2^M` for `M` ticks from the horizon to the quarter-turn point. The
four-dimensional block over `F` is two ticks. Inside it, two of the four directions, `1` and `√d_1 = ζ_n − ζ_n^{−1}`, span the next tick's field
`Q(ζ_n)` (its real and imaginary parts), and the other two, cosine and sine at the current tick, span the current half-angle data. The fold
maps the current plane onto the next plane by squaring (the double angle, §38): time is the map between the two planes, not a coordinate
in either. The real embedding gives the squares of the four directions the signs `+, −, +, −` (`1` and `√d_2` real, `√d_1` and `√d_3` imaginary),
signature `(2, 2)`, not `(3, 1)`: the field is a stack of planes, one per tick, and the Minkowski space of toolkit §27 is the `n`-dimensional
real picture of that stack. What the fold preserves across all ticks, the base direction `1` of the deepest block, is the fully folded
datum: the configuration collapsed to a point (§23). **The prize is not proved.**

## 40. The certificate as a combination of the two folded hole chords: what the `2 × 2` product gives exactly, and what it leaves `[P]` / `[T]` harness `o026gu` claim 6 / `[C]`

*(Bookkeeping: commits 93cd4b75 and 52469951 carry this section's title in their messages but contain only the harness; a broken gate let
the first of them through with a sign error in claim 6, corrected in the second. The section itself lands here.)*

**Splitting the Pell algebra.** The companion matrix `J = [[0, 1], [2, 0]]` has `J² = 2`, and `√2 ∈ Q(ζ)` for `n ≥ 8`, so the formal algebra
`Q(ζ)[J]` splits: `J ↦ ±√2`. The Pell vector `(a, b)` is the pair of coordinates of the two values `P_± = ∏_i (±√2 − η_i) = b ± a√2`, and the
coordinates are `Q_j = (P_+ L_j^+ − P_− L_j^−)/(2√2)` with `L_1^± = e_1 ± √2`, `L_2^± = e_3 ± e_2√2`. The `2 × 2` product of §39 is this
splitting; it turns the Pell structure into two chord products.

**Hole chords** `[P]` (verified exactly, `o026gu` claim 6, levels `32` and `64`). With `H_m = ∏_i (x_i − ζ_8^m)` the potential at the hole `ζ_8^m`
and `X = ∏ x_i`:

`P_+ = (−1)^N X^{−1} H_1 H_7`,  `P_− = (−1)^N X^{−1} H_3 H_5`.

The quarter turn fixes `√2` (for `n ≥ 16`, since `τζ_8 = i^{n/4}ζ_8 = ζ_8`) and shifts the hole index by two, `τH_m = i^N H_{m−2}`, so
`τP_+ = τ(X^{−1}) H_5H_7` and `τP_− = τ(X^{−1}) H_1H_3`. The four Pell factors are the four non-antipodal pairings of the four holes; the two
antipodal pairings are the *folded* hole chords

`A = H_1H_5 = ∏ (x_i² − i)`,  `B = H_3H_7 = ∏ (x_i² + i)`,  `AB = ∏ (x_i⁴ + 1)` of depth `4N`,

the chords from the configuration one rung down (`y_i = x_i²`) to the quarter points `±i`, whose product is the hole term of the energy.
Then, with the unit `u = (−1)^N X^{−1}·τ(X^{−1})`,

`P_+·τP_+ = u·H_7²·A`,  `P_+·τP_− = u·H_1²·B`,  `P_−·τP_+ = u·H_5²·B`,  `P_−·τP_− = u·H_3²·A`:

**every product of a Pell factor with a quarter-turned Pell factor is a folded hole chord times a perfect square**, up to the unit `u`.
This is the mirror-times-square structure of §33 at the level of the Pell factors, exact, the "two rungs down" element being the folded
chord and the square a hole potential squared.

**The certificate as `A𝒜 − Bℬ`** `[P]` (verified exactly). Multiplying out `Q_2·τQ_1 + τQ_2·Q_1 + 2(N − 1)Q_1·τQ_1`:

`8G = u·[ A·(H_7² S_7 + H_3² S_3) − B·(H_1² S_1 + H_5² S_5) ]`,

with the bilinear forms `S_7 = L_2^+τL_1^+ + τL_2^+L_1^+ + 2(N − 1)L_1^+τL_1^+`, `S_3` the same with the minus values, and `S_1`, `S_5` the mixed
ones (listed in the harness docstring). So the certificate is a combination of the two folded hole chords with coefficients that are hole
potentials squared times bilinear forms in the truncated Pell values: `G = A𝒜 − Bℬ`. The quarter turn exchanges `A ↔ (−1)^N B`, which is the
`τ`-oddness of §25 seen termwise, and `A`, `B` are the two effective charges at the quarter points of the folded configuration: the dipole of
toolkit §12 in exact form.

**What this proves and what it leaves** `[C]`. It proves that the mirror structure is present *termwise*: each of the four terms of `8G` is
(level-`n` chord product) × (level-`2n` square) × (bilinear form). The mirror relation of §33 is the statement that the *leading form* of the
Pell product `Q_2·τQ_1` keeps this shape after the cancellations among its four terms, i.e. that the leading forms of `H_7²A·L_2^+τL_1^+`,
`H_1²B·L_2^+τL_1^−`, `H_5²B·L_2^−τL_1^+`, `H_3²A·L_2^−τL_1^−` combine without an even-channel residue. The four terms have equal depth
(`v(H_m) = N`, `v(A) = v(B) = 2N`, and `L_j^± ≡ e_{2j−1}` to leading order), so this is a cancellation statement, and the `2 × 2` product does not
decide it: the proof still has to pass through the leading cancellation (§36), now with the terms explicit. In one line: proving the
mirror relation is proving that `𝒜/ℬ` is, to leading order, `B/A` times a square times an even-channel unit. **The prize is not proved.**

## 41. Trigonometry of the fold plane: its cosine and sine, its circle, its rotation, and the mirror relation as a right angle `[P]` classical / `[D]`

**The fold plane.** One rung of the tower, `Q(ζ_n)` over `Q(ζ_{n/2})`, is a plane over the lower field with basis `{1, ζ_n}`: every element is
`A + ζ_n B` with `A, B` two rungs down (§33, the even and odd channels). The two axes are the even channel and the odd channel. The
plane's **quarter turn** is multiplication by `ζ_n`: `(A, B) ↦ (ζ_{n/2}B, A)`, since `ζ_n(A + ζ_nB) = ζ_{n/2}B + ζ_n A`; its square is multiplication
by `ζ_{n/2}`, which is therefore the plane's `−1` (modulo `2`, `ζ_{n/2} ≡ 1 + w`, so at the deepest digit the plane's `−1` is `1`: §28 again).
The plane's **reflection** is the half turn `σ`: `(A, B) ↦ (A, −B)`, conjugation in the plane. The plane's **metric** is the relative norm
`N(A + ζ_nB) = A² − ζ_{n/2}B²`, a Pell form with `ζ_{n/2}` in place of `2`; at the bottom rung (`Q(√2)/Q`) it is the Pell form `X² − 2Y²` itself.
So the Pell structure of the certificate is the metric of the bottom fold plane.

**Cosine, sine, angle.** In the frequency plane the unit vector is `x = cos θ + i sin θ`. In the fold plane the "unit vector" is an element of
norm one, `A² − ζ_{n/2}B² = 1`; its cosine is the even channel `A`, its sine the odd channel `B`, its angle the ratio `B/A`, equivalently the
effective point `r = A/B` of §33 is the cotangent. Hilbert 90 parametrises the circle: every norm-one element is `x/σ(x)`, so the rotations
of the fold plane are the ratios of an element to its half-turn conjugate, which is exactly the shape of the Pell ratios of §25
(`r + σr`, `q/σq`). The rational points of the conic are given by the tangent half-angle, `(A, B) = ((1 + dt²)/(1 − dt²), 2t/(1 − dt²))` with
`d = ζ_{n/2}`; at the bottom rung (`d = 2`) the integer points are the Pell numbers, `(1 + √2)^m = X_m + Y_m√2`, the hyperbolic cosine and sine in
the base `1 + √2`: the Pell numbers are the integer-angle rotations of the bottom fold plane, and `1 + √2` is its fundamental angle.

**Mod `2`: the axis is parity** `[P]`. At the first digit the fold plane's angle is a single bit: even channel or odd channel, i.e. frequency
parity under `σ`; dually (§30) depth-digit parity, the pairing of positions `m, m + 1`. The quarter turn `ζ_n` advances the parity by one,
`even → odd → even·ζ_{n/2}`. So yes: the axis of the fold plane modulo `2` is the even/odd split, and the full angle (the effective point, an
element two rungs down with many digits) refines that single bit.

**The mirror relation is a right angle** `[D]`, exact rephrasing of §33/§36. Multiplication by an even-channel element (a function of `w`) is a
scalar of the fold plane and does not rotate; multiplication by `ζ_n` rotates by a quarter. The relation `R = Q_2/Q_1 ≡ ζ_n·(square)·(even
unit)` therefore says: **to leading order, the second Pell coordinate is the first rotated by a quarter turn of the fold plane**,
`Q_2 ⊥ Q_1`. The two Pell coordinates are the cosine and sine of the fold plane. The effective points `r_1 r_2 = ζ_n²` are cotangents differing
by a quarter turn (`cot(θ + 90°) = −tan θ`, with the plane's `−1 = ζ_{n/2} = ζ_n²`). And the certificate, `G ∝ N(q_1)·Tr(Q_2/Q_1 + N − 1)`, is the
trace of the tangent of the angle between the two coordinates: the trace of an odd-channel element is two turns deep
(`Tr(ζ_nS²) = ζ_n(S − σS)(S + σS) = 4ζ_n S_odd S_even`), which is the first-order pairing of §30, and the certificate's depth measures how far
the two Pell coordinates are from exactly perpendicular. An accident is exact orthogonality to high order.

**"Co-"** `[D]`. Every notion has its co-notion by the fold's self-duality (§28, §35), which exchanges the two axes of the fold plane and the two
circles of §26: cosine ↔ sine, even ↔ odd, `Q_1 ↔ Q_2`, frequency parity ↔ depth parity, aliasing ↔ wrapping, decimation in time ↔ in
frequency, sign ↔ bit, mod `0` ↔ mod `1`. Coefficient ↔ co-efficient: the wound counts (frequency coefficients) and the depth digits (Hasse
derivatives) are exchanged by the Pascal/Sierpinski transform, which is its own inverse modulo `2`. Co-prime: the `2`-adic flag and the
prize-prime hyperplanes are complements in the modular lattice (toolkit §29), coprimality as transversality; in the fold plane, an element
with channels `A, B` having no common factor two rungs down is primitive, and the effective point `A/B` is then in lowest terms, which is
the condition for the digit-fold formula of §30 to read the depth from the first broken pair. **The prize is not proved.**

## 42. The hole square: edges are the Pell factors, diagonals are the folded hole chords, and the certificate is the difference of the diagonals `[P]` from §40 / `[D]`

**Two quarter turns, not one** `[P]`. The quarter turn of the fold plane (§41) is multiplication by `ζ_n`, which alternates the even and odd
channels: the fundamental frequency shift of the lower rung. The quarter turn `τ` of the circle (`ζ ↦ iζ`) restricts to the level-`n` field as
the half turn `σ`, which in the fold plane is the *reflection* `(A, B) ↦ (A, −B)`, not the rotation. So "a quarter rotation alternates the real
and the imaginary" is right for the fold plane's own rotation `ζ_n`; the configuration's quarter turn is the fold plane's conjugation.

**The hole square** `[P]`. The four holes `ζ_8^{1,3,5,7}` are the vertices of a square (the eighth roots at odd positions, the square rotated by
`45°` against the quarter points `±1, ±i`). The quarter turn of the configuration fixes the square as a set and relabels its vertices
(`τH_m = i^N H_{m−2}`, §40): rotating the configuration by a quarter is rotating the holes back by a quarter. That is the sense in which "the
holes are the symmetry of the holes": the hole set is the orbit of one hole under the quarter turn, and because it is invariant, the
quarter turn of the configuration is a relabelling of holes. (The Galois group of `Q(ζ_8)`, the Klein group, acts on the square by its
reflections and half turn; the quarter turn is a rotation of the configuration relative to the holes, not a Galois automorphism of `Q(ζ_8)`.)

**Edges and diagonals** `[P]` (the identities of §40 read on the square). The six pairings of the four vertices split as four edges and two
diagonals:
- the four *edges* `{1,7}, {3,5}, {5,7}, {1,3}` are the four Pell factors `P_+ ∝ H_1H_7`, `P_− ∝ H_3H_5`, `τP_+ ∝ H_5H_7`, `τP_− ∝ H_1H_3`; the quarter
  turn rotates the edges into one another;
- the two *diagonals* `{1,5}, {3,7}` are the folded hole chords `A = ∏(x² − i)`, `B = ∏(x² + i)`: a diagonal joins two antipodal holes, and the
  fold (`x ↦ x²`) merges its two endpoints into one folded hole, `ζ_8, ζ_8^5 ↦ i` and `ζ_8^3, ζ_8^7 ↦ −i`. This is "two antipodal leaves merge":
  the hole tree is `4 → 2 → 1 → 1` (`ζ_8^{odd} → ±i → −1 → 1`), three ticks, the conductor-`8` lifetime of §23.
- *adjacent edges share a vertex, and their product is the diagonal through the other two vertices times the shared vertex squared*:
  `P_+·τP_+ = u·H_7²·A` is `{1,7}·{5,7} = {1,5}·{7}²`. All four identities of §40 are this one sentence.
- *opposite edges multiply to the whole square*: `P_+P_− = b² − 2a² ∝ H_1H_3H_5H_7 = AB = ∏(x⁴ + 1)`, the Pell norm identity (§38): the product of
  opposite edges equals the product of the diagonals, both being the product of all four vertex potentials.

**The certificate is the difference of the two diagonals** `[P]` from §40 / `[D]`. `8G = u[A·𝒜 − B·ℬ]`: the configuration's potential at the
folded hole `i` weighted by `𝒜` minus its potential at `−i` weighted by `ℬ`. The quarter turn exchanges the diagonals (`A ↔ (−1)^N B`), so `G`
is `τ`-odd: it vanishes identically on a configuration symmetric under the quarter turn, and such configurations are excluded by
admissibility (they contain whole Klein classes). The certificate is therefore the dipole moment of the configuration with respect to the
two folded holes, and its depth measures how close the configuration comes to quarter-turn symmetry as seen from the holes: the
forbidden-rotation hypothesis (toolkit §21) is the statement that an admissible configuration is never nearly symmetric in this sense
beyond one carry. In the smooth domain the two diagonals are equivalent, the difference is zero at leading order by symmetry, and the
certificate lives in the next digits: this is why its content is one turn and its order is read at the second layer (§30). **The prize is
not proved.**

## 43. Holes on the fold plane, how they resolve the duality, and the broken symmetry the certificate measures `[P]` elementary / `[D]` analogy marked

**Where the holes sit on the fold plane** `[P]`. At the bottom rung, the plane `Q(ζ_8)` over `Q(i)` with basis `{1, ζ_8}`, the holes `ζ_8^{odd}` and the
Pell direction `√2 = ζ_8(1 − i)` all lie on the *odd axis* (`A = 0`), and the quarter points `±1, ±i` on the *even axis*. One rung up and
beyond, `ζ_8 ∈ Q(ζ_{n/2})` for `n ≥ 16`, so the holes are scalars of every higher fold plane: the fold moves the holes from the detail channel to
the approximation channel in one tick, and the folded holes `±i` are even-axis points thereafter. The odd axis is the `−1`-eigenline of the
reflection `σ` (the fold unit's eigenline, §28) and the kernel of the trace: `Tr(A + ζ_nB) = 2A`. So the holes are, at their own rung, exactly
the direction the fold kills.

**The fold plane's own holes** `[P]`. The metric `N(A + ζ_nB) = A² − ζ_{n/2}B² = (A − ζ_nB)(A + ζ_nB)` is anisotropic over the base: no nonzero
element of one rung has norm zero. Its isotropic lines `A = ±ζ_nB` exist only after adjoining `ζ_n`, i.e. at the next rung; they are the
eigenlines of the two-point transform (the Hadamard eigenvectors), the balanced states with equal weight in both channels, and the tie
condition of §30 (`g_m = g_{m+1}`) is the first-digit shadow of lying on them. In one sentence: a rung has no holes over its own base field;
its holes appear when the next uniformiser is adjoined. This is "no accident at infinite level, accidents at truncation" at the scale of one
rung.

**How the holes resolve the duality** `[P]`. The frequency half-unit `i − 1` (the chord to the quarter point) and the depth half-unit `√2` (the
Pell direction) differ by the hole, `ζ_8 = (1 + i)/√2` (§26): the hole is the unit that converts the two realisations of half a turn. The
hole square is invariant under both sides of the duality, the quarter turn of the configuration (frequency side, §42) and the Pell
conjugation `√2 ↦ −√2` (`σ_5`, depth side, which permutes the square's vertices). And the hole potentials are the transform between the two
sides: the Pell factors are chord products to the holes (frequency data) and the Pell coordinates are their `√2`-parts (depth data), so
`G = A𝒜 − Bℬ` writes the depth object in frequency chords. Any structure invariant under both sides must be built from the holes, and the
certificate is.

**Which symmetry is broken** `[P]` for the dictionary, `[D]` for the names. Grade the field by frequency modulo two: even frequencies
(`Q(ζ_n)`, periodic, "bosonic") and odd (`ζ·Q(ζ_n)`, antiperiodic, "fermionic", §23). The half turn `σ = (−1)^{frequency}` is the fermion parity
`(−1)^F`; the quarter turn `τ = i^{frequency}` is its square root. The Pell coordinates `Q_1, Q_2` have odd frequency (§25): fermionic. The
certificate `G = Q_2·τQ_1 + τQ_2·Q_1 + …` is a bilinear in two fermionic objects, bosonic, with `τG = −G`: it carries charge two under the
quarter turn, a fermion pair, the paired wavefunction of toolkit §22. A configuration invariant under the quarter turn has `G = 0`
identically (§42); admissibility, no whole Klein class, is the statement that the configuration *breaks* the quarter-turn symmetry; and the
certificate is the order parameter of that breaking, nonzero exactly when the symmetry is broken, with its depth measuring how nearly the
symmetry is restored. In these words the forbidden-rotation hypothesis (toolkit §21) is a **gap**: an admissible configuration never
restores the quarter-turn symmetry to within more than one carry, so the order parameter never becomes smaller than the energy allows.
The right physical name is chiral-symmetry breaking by a fermion-bilinear condensate, with `τ` the chiral rotation, not supersymmetry.

**Where a supercharge does appear** `[D]`. Multiplication by `ζ` exchanges the two gradings (odd ↔ even frequency) and squares to `ζ_n`, the
fundamental translation one rung down, the fold plane's quarter turn (§41): `Q = ζ`, `Q² = P`. That is the algebraic shape of a supercharge,
with the fold plane's rotation as the "momentum". The chiral configuration is a state in the fermionic grading; the fold is the map `Q²`
applied to the field. But there is no fermionic Hilbert space and no vacuum here, so "supersymmetry breaking" is a borrowed phrase: what the
forbidden relation breaks, and keeps broken by a uniform gap, is the quarter-turn (chiral) symmetry, as above. **The prize is not proved.**

## 44. The trigonometric fold calculus: the radius of the holes, running the configuration through the fold, the forbidden symmetries of cosines and sines `[P]` classical / `[D]`

**The radius of a hole, in the three coordinates** `[P]`. On the frequency circle a hole sits at angle `1/8` (an odd eighth); on the depth
helix it sits at a quarter turn from `1`, `v(ζ_8 − 1) = n/4` (the gear ratio two of §29: half the angle, double the depth); and from every
chiral point it is at distance exactly one digit, `v(ζ^k − ζ_8^m) = 2^{v_2(k − mn/4)} = 1` because `k` is odd and `mn/4` is even. So the chiral class is
the sphere of radius one digit around each hole, no admissible point is nearer, and that is why the hole term of the energy is the constant
`4` per point (one digit per hole, four holes): the equipotential of §23. On the helix the holes are deep zeros of the hole factor (§22),
each worth one digit at every level. The link to the prize is through this constancy and through level `4`: chirality is the digit at `4`,
the holes are the digit at `8`, and the certificate is built from the two (§37).

**The trigonometric fold is the Chebyshev map** `[P]`. In the real coordinate `η = 2cos θ` the fold `θ ↦ 2θ` is `T_2(η) = η² − 2`, and the whole
multiplicative structure of the frequency circle is the composition semigroup of Chebyshev polynomials, `T_a ∘ T_b = T_{ab}`: `T_{2^j}` is
`j` ticks of time, `T_m` for odd `m` is the Galois symmetry `σ_m`, and the two commute because `ab = ba`. This is the time–symmetry split of §23
as an identity of polynomials. The Pell polynomial `Y² − 2` *is* `T_2(Y)`, so the Pell norm identity `b² − 2a² = ∏ T_2(η_i)` (§38) is the
resultant of the characteristic polynomial with the fold, and the hole `√2` is the preimage of the quarter point `0 = η(±i)` under one
fold: `T_2(√2) = 0`.

**Running the configuration** `[P]`. Iterating `T_2` on the real coordinates: `2cos(πk/n) ↦ 2cos(2πk/n) ↦ … ↦ 2cos(πk) = −2` after `M` ticks (all
chiral points reach `−1` together), then `2` forever (the fixed point `T_2(2) = 2`). The holes run `√2 → 0 → −2 → 2`: three ticks, the
conductor-`8` lifetime. The Pell data of one tick is the quarter-point data of the next: `∏(√2 − η_i)` at tick `t` has norm `∏ η_i^{(n)}`, the
potential at `0` at tick `t + 1`, and that in turn is `AB = ∏(x⁴ + 1)`, so the certificate `G = A𝒜 − Bℬ` (§40) is built from ticks `t` (the edges
of the hole square) and `t + 1` (its diagonals). Backwards in time, the nested radical `2cos(πk/2^M) = ±√(2 ± √(2 ± … ± √2))` is the
configuration point written as its own fold history, one radical per tick, the signs being the Gray code of the binary digits of `k`:
**time is peeling radicals, and the digits are the signs.** The fold strips the outermost radical; the uniformiser is the innermost
difference.

**Sum to product is the virtual antipode** `[P]`. `η_a − η_b = −4 sin((α + β)/2) sin((α − β)/2)`: the difference of two cosines is the product
of the sines of the half-sum and the half-difference. The half-difference carries the chord level `ν_{ab}`; the half-sum has `k_a + k_b ≡ 2
mod 4` and always carries depth `2`, the cross-chirality digit of §29. So `v(η_a − η_b) = 2 + ν_{ab}` is the sum-to-product formula read
`2`-adically, and the virtual-antipode factorisation of §13 and §23 is the same formula on the circle.

**The forbidden symmetries of cosines and sines** `[P]`. A configuration symmetric under `σ_m` has its cosine set invariant under `T_m`. Since
cosine is even, every cosine set is invariant under `T_{−1} = T_1`, so the real form is blind to the reflection (hence the `2` per pair). For
`m ∈ Γ` with `m ≠ 1`, the cyclic group `⟨m⟩` contains the half turn `1 + n`, so a `T_m`-invariant cosine set contains an antipodal pair:
**an admissible cosine set is invariant under no Chebyshev map other than `T_{±1}`.** This is the free action of toolkit §34 in
trigonometric form. The quarter turn in particular is `cos θ ↦ −sin θ`: the forbidden symmetry the certificate tests is *the cosine set
equalling the sine set*, and `G` vanishes identically exactly then (§42). The forbidden-rotation hypothesis in these words: an admissible
set of cosines is never nearly mapped to itself by a Chebyshev map, beyond one carry; and the dynamics in which this lives is the
Chebyshev map on `[−2, 2]`, whose Julia set is the whole interval and whose periodic points are the torsion configurations, exactly the
excluded ones.

**Other things the form gives** `[P]`/`[D]`. The hole factor `x⁴ + 1 = T_4`-related: `∏(x_i⁴ + 1)` is the potential at `η = 0` two ticks down;
the holes of conductor `2^j` are the backward orbit `T_2^{−(j−2)}(0)`, the nested radicals `√(2 ± √(2 ± …))`, and a configuration's hole terms
at all conductors are its values along this backward orbit. The Chebyshev expansion of the error locator (framework §10, the aliasing
form of the certificate in the top four Chebyshev coefficients against the Pell vector at `±1/√2`) is the same object: `±1/√2 = cos(π/4),
cos(3π/4)` are the holes in the Chebyshev variable, and the "four" is the conductor. **The prize is not proved.**

## 45. The fold as a cellular automaton: rule 60 is the shift, rule 90 is the real coordinate, the fold is the decimated step, carries are the layers `[P]` / `[D]`

**Cells and states.** A cell row is the digit string of an element of one rung modulo the half-unit: `g = Σ_m g_m u^m ∈ F_2[u]/(u^{n/4})`, cell `m`
holding the digit at depth `m`. A second coordinate, the layer `ℓ`, holds the `(1 + i)`-adic digit of the coefficient: the full state is the
two-dimensional array `g_{m,ℓ}` of §32, positions across, layers up; one turn is two layers.

**The rules** `[P]`.
- *Shift (rule 60).* Multiplication by `ζ_n = 1 + u` is `g ↦ (1 + u)g`, i.e. `cell_m ← cell_m ⊕ cell_{m−1}`: Wolfram's rule 60 (XOR with the left
  neighbour). Its orbit from the seed `1` is Pascal's triangle modulo `2`, the Sierpinski gasket: the digit rows of `ζ_n^e`. It is reversible
  (its own inverse modulo `2`: `(1 + u)² = 1 + u²`, and `(1 + u)^{n/4} ≡ 1`), self-similar (`2^j` steps are rule 60 at scale `2^j`: XOR with the cell
  `2^j` to the left), and periodic with period the horizon. The sign is invisible to it.
- *Real coordinate (rule 90).* Multiplication by `η = ζ + ζ^{−1}` is, up to a unit, `g ↦ (T^{−1} + T)g`: `cell ← left ⊕ right`, rule 90, whose
  space-time diagram from a seed is the Sierpinski gasket. The committee products `e_N = ∏η_i` are iterates of it.
- *Galois (substitution).* `σ_m: ζ ↦ ζ^m` acts on rows by `u ↦ (1 + u)^m − 1`, a nonlinear relabelling of positions with carries: the automaton's
  symmetry group. Its fixed rows are the symmetric elements.
- *Fold (decimated rule 60 with carries).* By the digit-fold identity (§30), the row of `Tr(g)/2` modulo the half-unit is
  `a_{2i} = g_{2i} ⊕ g_{2i+1}`, `a_{odd} = 0`: **one step of rule 60, then keep the odd cells and re-index** (`((1 + u)g)_{2i+1} = g_{2i} + g_{2i+1}`). The fold is
  the radix-2 decimation of the Pascal automaton. Over the integers the XOR is binary addition: a pair `(1, 1)` gives `0` and a carry into the
  next layer; carries move up in layers and, by the staircase (§32), down in positions at one turn per step.
- *Half turn.* `σ: u ↦ −2 − u` is the identity on the first layer and acts from the second layer on: Hilbert 90's rotations `x/σx` are all `≡ 1`
  at the first digit, and at the second layer `(A + ζ_nB)/(A − ζ_nB) ≡ 1 + 2ζ_nB/A`: the fold plane's angle (§41) is a second-layer quantity. The
  automaton needs two layers to see a rotation; one layer sees only pairing.

**The mechanism, proved at the automaton level** `[P]` (restating §§30, 32 in these words).
1. *Carry theorem.* The depth of the trace channel is `2 j*`, `j*` the first even position whose pair `(g_{j*}, g_{j*+1})` does not carry (has
   odd sum). Proof: the fold is the decimated rule-60 step, so the first unit cell of the output is the first non-carrying pair; by
   orthogonality (§30) the first unit cell gives the depth.
2. *Accident theorem.* The first-layer output is empty iff every pair carries iff `g = (1 + u)·h(u²)` for some row `h`, i.e. **iff the row is
   itself the output of a shift applied to a dilated row**: an accident at the first layer is a row that looks already folded once. Proof:
   all odd cells of `(1 + u)g` vanish iff `(1 + u)g` is a function of `u²` iff `g = (1 + u)^{−1}·k(u²) = (1 + u)·k(u²)/(1 + u²)`, and `1/(1 + u²) = 1/(1 + u)²`
   is a function of `u²`.
3. *First turn is matching.* Through two layers the output at the leading position is the two-layer difference of the leading pair and no
   staircase coefficient enters (§32); from the third layer the universal Pascal injections appear. So the automaton computing the depth
   within one turn is the two-layer pair-matching automaton: a `2 × 2` block rule.
4. *Reversibility and entropy.* The shift is reversible; the fold halves the cells and is not: it loses one bit per cell per tick, the lift
   bit of §23. The smooth domain's automaton is reversible; the only irreversible step is the fold.
5. *Light cone.* Information moves down in position and up in layers (the staircase), never up in position: a digit at position `j`
   influences positions `m < j` at layer `≥ 2(j − m − 1) + 2·(carries of C(j, m))`. The accident's propagation is confined to this cone.

**The configuration in the automaton** `[D]`. The chiral point `ζ^k` is the row of `(1 + T)^k`: the `k`-th row of Pascal's triangle, i.e. `k` steps
of rule 60 from the seed; its Gray-code nested-radical form (§44) is the same row read as signs. The Pell product's row is the input of
the fold; the certificate's depth is the automaton's output; the parity law is the carry theorem applied to the leading pair (odd number
of cheapest committees = non-carrying pair); the mirror relation (§33) is the statement that the leading row of the Pell product is
`(1 + u)·(dilated row)`, i.e. is fold-shaped, so that the first layer always carries and the depth is decided at the second layer. The
forbidden-rotation hypothesis in automaton words: **the Pell row of an admissible configuration cannot look already folded more than the
energy allows** — the number of times it can be inverse-folded (written as a shift of a dilated row, layer by layer) is bounded by the
cheapest committee's digits plus one turn. That bound is what remains unproved; the automaton makes the statement finite and local, and
the census at conductor `256` (toolkit §32) is its exhaustive check at the prize's horizon for five points. **The prize is not proved.**

## 46. The series of accidents and committees and its number-theoretic counterpart; leaves and root; the fold plane as the diagonal product `[P]` classical / `[D]`

**The two series.** There are two power series in the fold plane, and both have classical names.
- *The committee series by depth* is the Iwasawa element `F_k(T) = Φ_N((1 + T)^{k_i})` (§22): its coefficients collect the committee terms by
  depth, its zeros in the disc are the accidents, its Weierstrass content and degree are the content and order of the certificate. The
  number-theoretic counterpart is the **characteristic power series of a Galois module** in Iwasawa theory, the `p`-adic `L`-function
  (Kubota–Leopoldt, toolkit §31), the characteristic series of the symmetry group `Γ = 1 + 4Z_2` acting on the tower. In Mazur's dictionary
  of primes and knots the cyclotomic `Z_2`-tower is the infinite cyclic cover of a knot complement and this series is the **Alexander
  polynomial**: the characteristic polynomial of the deck transformation, i.e. of the symmetry, on the cover's homology. Zeros at roots of
  unity are torsion in the finite covers; here, accidents at finite levels. The series of accidents is the characteristic series of the
  symmetry.
- *The series of torsion sites* is the **Artin–Mazur (Lefschetz) zeta function of the fold.** The doubling map has `2^m − 1` fixed points of
  `f^m`, so `ζ_f(t) = exp Σ (2^m − 1) t^m/m = (1 − t)/(1 − 2t)`: rational, with the geometric series `1/(1 − 2t) = Σ 2^m t^m` as its only pole.
  Its periodic points are the roots of unity of *odd* order (`z^{2^m − 1} = 1`): the symmetry direction, the odd overtones (§23). Its
  preperiodic points, the roots of unity of `2`-power order, are the backward orbit of the fixed point `1`: the sites of all accidents, the
  hole tree (§42), the nested radicals (§44), counted level by level by `Σ 2^j t^j = 1/(1 − 2t)`, the **Euler factor at the prime `2`**
  (`(1 − 2^{−s})^{−1}` with `t = 2^{−s}`). Summed `2`-adically to infinity (`t = 1`), it is `Σ 2^j = −1`: the fold unit (§28), the Euler factor
  `(1 − 2)^{−1}` at `s = −1`. The geometric-series thesis is this line: the whole backward tree of the fold weighs minus one, and the
  truncation at the horizon weighs `2n − 1 ≡ −1`, the aliasing sign.

**Leaves and root: the two decimations are the two ends of the digit string** `[P]` classical / `[D]`. Decimation in time splits on the *least*
significant bit of the index (even and odd samples: the leaves of the binary tree, combined first) and outputs in bit-reversed order;
decimation in frequency splits on the *most* significant bit (first half against second half: the root). In the framework these are the
tree induction (subfield tower, squaring, §18) and the fold induction (quotient flag, aliasing). Pontryagin duality exchanges them: time's
LSB is frequency's MSB, which is exactly why the FFT's natural output is bit-reversed, and why the forward transform in one decimation
composed with the inverse in the other needs no reordering. The inverse transform is the forward one with the index negated, and `−e` in
binary is two's complement, every bit flipped plus a carry started at the LSB and run to the MSB (§28): so the intuition is exact in this
form, the forward transform reads the digits, the inverse rebuilds them from the leaf by a carry chain to the root. On the depth axis the
same two ends are the finest digit (position one, the horizon) and the turn (content); the Sierpinski matrix (§21) treats all bits alike,
so no reversal appears there.

**The fold plane is the product of the other two planes** `[P]`. The three quadratic subfields of §37 over the real field one rung down have
discriminants `d_1 = η_n² − 4` (the even plane, `ζ_n`), `d_2 = η_n + 2` (cosine), `d_3 = η_n − 2` (sine), with `d_1 = d_2 d_3`: the fold plane's
direction is the product of the cosine direction and the sine direction, `ζ_n − ζ_n^{−1} = (ζ + ζ^{−1})(ζ − ζ^{−1})`, the double-angle formula
`sin 2θ = 2 sin θ cos θ` (§38). The same relation holds for the characters (`χ_{−8} = χ_{−4}·χ_8` at the bottom rung) and in the Klein group
(`σ = c·(σc)`: the half turn is the reflection times the antipodal reflection): each of the three planes is the product of the other two.
And "diagonal" is the right word: the fold is the diagonal of multiplication, `z² = z·z`, so the fold plane is the symmetric square of the
frequency plane: in the coordinates `(cos θ, sin θ)` its two channels are the quadratic monomials `cos² − sin²` and `2 cos·sin`, the
diagonal and the off-diagonal of the product `(cos + i sin)(cos + i sin)`. One rung down, the even channel is what survives the fold and the
odd channel is the cross term carrying the factor two, the carry (§38). The Galois plane (the logarithmic coordinate `s`) is not one of the
three; it is the symmetry that acts on all of them, by translation. **The prize is not proved.**

## 47. The certificate as the fold-plane inner product, the Pythagorean identity, and the excess as the depth of a cosine `[P]` / `[T]` harness `o026gv` / `[C]`

**Setting.** The fold plane of §41: `Q(ζ_n)` over `Q(ζ_{n/2})`, `x = A + ζ_nB`, norm `N(x) = x·σx = A² − dB²` with `d = ζ_{n/2}`, polar form
`⟨x, y⟩ = (x·σy + y·σx)/2 = A_xA_y − dB_xB_y`. The Pell coordinates one rung down, `q_j = Q_j/ζ`, have channels `(A_j, B_j)`.

**Inner-product form** `[P]` (§25 rewritten). `Tr(q_2·σq_1) = 2⟨q_1, q_2⟩`, hence

`G = 2u·⟨q_1, q̃_2⟩`,  `q̃_2 = q_2 + (N − 1)q_1`,  `u = ζ_n^{1 + n/4}`:

**the certificate is twice the fold-plane inner product of the two Pell coordinates**, and it vanishes iff they are orthogonal in the
fold plane's metric, the Pell form `X² − ζ_{n/2}Y²`. The right angle of §41 is this statement made exact.

**Pythagorean (Lagrange) identity** `[P]`, exact. With `det = A_1B_2 − A_2B_1` (the odd channel of `q_2·σq_1`, the anti-certificate up to `2ζ_n`):

`⟨q_1, q_2⟩² = N(q_1)·N(q_2) + ζ_{n/2}·det²`.

This is Lagrange's identity for the binary form, `⟨x, y⟩² − N(x)N(y) = d·det(x, y)²`, i.e. `cos²φ − 1 = −sin²φ` in the fold plane. It is the
"certificate as the Pythagorean relation of the two axis projections" of the earlier real-form notes, with the exact objects named.

**The depth law** `[P]`/`[T]` (`o026gv`, levels `32`, `64`, five and seven points, with two named level-`64` cases). Always `v(N(q_1)N(q_2)) = 2w`,
`w = v(q_1) + v(q_2)`, and always `v(ζ_{n/2}det²) ≥ 2w`: **the odd channel is never shallower than the norms** (this is §25's "the shallower
channel sits exactly one turn above the tie" in the new coordinates). Two cases:
- *tie*, `v(ζ_{n/2}det²) = 2w`: put `U = −ζ_{n/2}det²/(N(q_1)N(q_2))`, a unit; then `⟨q_1, q_2⟩² = N(q_1)N(q_2)(1 − U)` and in the regular regime
  (constant term deeper than the trace) `v(G) = n + w + ½·v(1 − U)`;
- *no tie*, `v(ζ_{n/2}det²) > 2w`: then `v(⟨q_1, q_2⟩) = w` and `v(G) = n + w`, zero excess over the tie (the odd channel is deep, the two Pell
  coordinates are far from orthogonal); e.g. `(25, 33, 53, 65, 85, 113, 121)` at level `64`.
In the fold plane `U = sin²φ`, `1 − U = cos²φ`: **the excess of the certificate over the tie is the depth of the cosine of the angle between
the two Pell coordinates**, zero when the cosine is a unit. The exceptional regime (§25 claim 4), e.g. `(5, 29, 77, 81, 85, 109, 125)` at level
`64`, is where the constant term `2(N − 1)N(q_1)` is shallower than the trace and sets `v(G)` instead.

**The unit** `[P]`. `−ζ_{n/2}det² = N(ζ_n·det)` (`det` is two rungs down, `σζ_n = −ζ_n`), so `U = N(ρ)` for the explicit unit (in the tie case)

`ρ = ζ_n·det(q_1, q_2) / (q_1 q_2)`,

the sine of the fold-plane angle up to a norm-one factor. An accident is `N(ρ) ≡ 1` to high depth: `ρ` nearly of norm one, nearly a
rotation `x/σx` of the fold plane (Hilbert 90, §41); equivalently `N(q_1q_2)` nearly the square of the odd-channel element `ζ_n·det`. The
missing theorem in this form `[C]`: *for an admissible configuration in the tie case, `v(N(ρ) − 1) ≤ 2(E_min + 4N − w) + 2c` uniformly*; the
sine of the angle between the two Pell coordinates is never a norm-one unit to within more than the energy allows. One unit, one torus,
one depth: the sharpest single form of the forbidden-rotation hypothesis so far. **The prize is not proved.**

## 48. The quarter turn as tangent and cotangent, its eigenvectors, and how it meets the zeta function `[P]` classical / `[D]`

**Tangent and cotangent** `[P]`. On the real coordinate `η = 2cos θ` the quarter turn gives `τη = −2 sin θ`, so `τη/η = −tan θ`, and `τ² η = −η`.
On the plane spanned by `η` and `τη` the quarter turn is the rotation `[[0, −1], [1, 0]]`; its eigenvectors are `η − i·τη = 2x` and
`η + i·τη = 2/x`, with eigenvalues `i` and `−i`: **the eigenvectors of the quarter turn are the point and its reflection, the two
chiralities**, and cosine and sine are their even and odd combinations under reflection. The tangent is the fold composed with the Cayley
transform: `tan θ = −i·(x² − 1)/(x² + 1) = −i·(y − 1)/(y + 1)` with `y = x²` the folded point, the chord to the fixed point over the chord to
the fold unit, a `2`-adic unit for every chiral point (both chords have depth two). The quarter turn exchanges tangent and cotangent
(`tan(θ + π/2) = −cot θ`), and the certificate `Q_2(cos)Q_1(sin) + Q_2(sin)Q_1(cos) + …` is odd under that exchange (§25): it is the odd part
under tangent–cotangent. In the fold plane (§41) the cotangent of the angle between the channels is the effective point `A/B`, and the
mirror relation `r_1 r_2 = ζ_n²` is "the two Pell coordinates have cotangents a quarter turn apart".

**Splitting evens and odds** `[P]`. On frequencies `τ = i^{e}`: even `e` get real eigenvalues `±1` (the level-`n` field, split by the half turn
into the two channels of the fold plane, `A ↦ +`, `ζ_nB ↦ −`), odd `e` get imaginary eigenvalues `±i` (the two chiralities `k ≡ ±1 mod 4`). So
the quarter turn splits the frequency lattice into even and odd by the reality of its eigenvalue, and each half by sign: the `Z/4` grading,
the charge of §25, the four eigenspaces of the DFT (§29).

**Where the zeta function enters** `[P]` classical. Three exact meeting points.
- *The Fourier transform is the quarter turn of the time–frequency plane* (`F² = reflection`, `F⁴ = 1`), and Tate's proof of the functional
  equation of `ζ(s)` is Poisson summation, i.e. `F²`: the reflection `s ↦ 1 − s` is the square of the quarter turn. The eigenvalues of the
  Fourier transform on a Dirichlet character's Gauss sum are its root number, the sign in the functional equation of `L(s, χ)`: **the
  quarter-turn charge of a character is its root number**; for the chirality character `χ_{−4}` the Gauss sum is `2i`, the quarter turn
  itself.
- *The Dedekind zeta function of the tower factors along the Galois DFT*: `ζ_{Q(ζ_{2n})}(s) = ∏_{χ mod 2n} L(s, χ)`, one `L`-function per character
  of the symmetry group, the Fourier decomposition of the field along its Galois circle (§31); for the bottom rung, `ζ_{Q(i)} = ζ(s)·L(s, χ_{−4})`:
  the quarter-turn field's zeta is the Riemann zeta twisted by chirality. The Euler factor of the Riemann zeta function at `2`,
  `(1 − 2^{−s})^{−1}`, is the series of torsion sites of the fold (§46), and `2` is totally ramified in the tower (one prime, residue field
  `F_2`), while the prize prime splits into `n` Euler factors, the snapshots.
- *The values at `s = 1` are the Galois transforms of the chord logarithms*: `L(1, χ) = −τ(χ)^{−1} Σ_a χ̄(a) log|1 − ζ_{2n}^a|` (Dirichlet's class
  number formula): the logarithms of the chord lengths, our energies in archimedean form, are the Galois-Fourier coefficients of the
  `L`-values; `2`-adically (Leopoldt), the `2`-adic logarithms of the cyclotomic units are the Galois-Fourier coefficients of the
  Kubota–Leopoldt `L_2(1, χ)`. This is why the forbidden-rotation hypothesis, a linear form in `2`-adic logarithms of chord ratios (toolkit
  §30), is a statement about `2`-adic `L`-values, and why Ferrero–Washington (`μ = 0` for `L_2`) is the model for the content bound.

**What the two zetas are.** `ζ_n` is a point: the primitive `n`-th root of unity `e^{2πi/n}`, a step of the frequency circle, the generator of
the fold plane's rotation at rung `n`. `ζ(s) = Σ n^{−s} = ∏_p (1 − p^{−s})^{−1}` is a function: the Euler product over all primes, the exponential
sum over the logarithms of the integers (§35). They share a letter by tradition, and one bridge: the Kubota–Leopoldt `2`-adic zeta function
is an element of the Iwasawa algebra `Z_2[[Γ]]` (§31), a power series on the Galois circle, while `ζ_n` is a point of the frequency circle;
the configuration point `ζ^{5^s}` carries both circles (§31), and the certificate series (§46) lives in the same algebra as the `2`-adic zeta
function. **The prize is not proved.**

## 49. Using the Pythagorean identity: the square-class dichotomy, a one-turn bound in the non-square case `[P]` / `[T]` harness `o026gv` claim 4 / `[C]`

**The identity rearranged.** With `T = ⟨q_1, q_2⟩`, `D = det(q_1, q_2)` and `M := −N(q_1)N(q_2)/ζ_{n/2} ∈ Q(ζ_{n/2})`, §47's identity is

`T² = −ζ_{n/2}·(M − D²)`,

so in the tie case (`v(D²) = v(M) = 2w`) the excess of the certificate over the tie is half the relative depth of `M − D²`:
`v(G) − n − w = ½·[v(M − D²) − v(M)]`. The certificate measures how close `M` is to the particular square `D²`. (Multiplicativity of the norm
makes the identity tautological, `N(q_2σq_1) = N(q_1)N(q_2)`; its use is that it names the three quantities.)

**Hensel's bound** `[P]`. Let `K = Q_2(ζ_{n/2})`, totally ramified of degree `e = n/4`, so `v_K(2) = e` and one level-`2n` unit of depth is a quarter of a
`K`-unit. For `p = 2`, `1 + x` is a square whenever `v_K(x) > 2e` (Newton's iteration for `y² + 2y = x` converges), so `U^{(2e+1)} ⊂ K^{×2}`. Hence a
unit `u` that is not a square satisfies `v_K(u − s²) ≤ 2e` for every square `s²` (otherwise `u/s² ∈ U^{(2e+1)}` would be a square): **a non-square
unit lies within two turns of every square, and no closer.** Applied to the unit part of `M` (its depth `2w` is a multiple of eight in every
sample, so it is an even power of the `K`-uniformiser times a unit):

*Theorem.* If the unit part of `M = −N(q_1)N(q_2)/ζ_{n/2}` is not a square in `Q_2(ζ_{n/2})`, then in the tie case `v(G) − n − w ≤ n`: the excess
over the tie is at most one turn, uniformly in `N` and the horizon.

This is the first uniform bound of the right shape obtained from the structure rather than from the archimedean budget (toolkit §29),
and it is the statement "the carry chain stops within one turn" (§§31–32) in the case it applies: the carries stop because a non-square
cannot be approximated by squares beyond the Hensel threshold.

**The dichotomy, and the data** `[T]` (`o026gv` claim 4). The converse of Hensel's bound is that an excess above one turn forces `M` to be a
square. The five-point configurations `(5, 21, 25, 93, 117)` and `(13, 25, 65, 105, 121)` at level `64` have excess `68 > 64` over the tie,
so for them `M` is a `2`-adic square; at level `32` all sampled excesses are below one turn. So **both cases occur**, and for five points the
square case is common. In the square case write `M = m²` with `m ∈ K` (a `2`-adic root, not necessarily in the number field); then

`T² = −ζ_{n/2}·(m − D)(m + D)`,

the certificate factors through the two distances of the odd channel `D` from `±m`, and if `v(m − D) = v(m) + δ` (relative closeness `δ`),
`v(m + D) = v(m) + min(δ, n)`, so the excess is `δ` for `δ ≤ n` and `(δ + n)/2` beyond: unbounded a priori, and `G = 0` iff `D = ±m` exactly. The
square case is where the accidents can live; it is the statement `N(ζ_n q_1 q_2) ∈ (Q(ζ_{n/2})^×)²`, equivalently, by Hilbert 90, that `ζ_n q_1 q_2`
is a scalar two rungs down times a rotation `x/σx` of the fold plane.

**Frequency of the square case** `[M]` (scratch probe, sixty random configurations per cell). At level `32` the excess over the tie never
exceeds one turn (values `4, 20, 28` for five points, always `4` for seven points), so no forced square case appears there; at level `64` it
exceeds one turn in `5` of `60` five-point samples (excess `68`) and `1` of `53` tied seven-point samples (excess `84`), with `7` of `60`
seven-point samples in the no-tie regime (odd channel deeper, excess zero). In every tied sample the excess over the tie is `≡ 4 mod 8`:
the two Pell coordinates always cancel by at least four digits and by an odd number of four-digit blocks. So the square case is a minority
that grows with the level, and the one-turn bound applies to the rest unconditionally once the non-square status is certified.

**What the identity has done, and what is left** `[C]`. The missing theorem now splits:
1. *Square-class question*: for which admissible configurations is `−N(q_1)N(q_2)/ζ_{n/2}` a square in `Q_2(ζ_{n/2})`? If never for `N ≥ 7`
   (or for some identifiable class), Hensel's bound settles those cases outright. For `N = 5` the data says often; the five-point lemma
   (a product formula, no cancellation) covers that case by a different route, so the square case there is harmless.
2. *Root-approximation question*: in the square case, how close can the odd channel `D` of the Pell product come to the `2`-adic square root
   `±√M`? This is the forbidden-rotation hypothesis in its final form: a unit `D/√M` near `±1`.
The square-class question is decidable by a finite Hensel test (lift a square root of the unit part of `M` digit by digit in `K`; the one
quadratic condition at depth `2e` decides), and it is the natural next computation across the census configurations: if the non-square case
is the rule for seven points, the one-turn bound is a theorem on that set. **The prize is not proved.**

## 50. Tangent and cotangent: the circle seen from above, the fold as Newton's method, the infinities as the Klein group, and perpendicular slopes `[P]` classical / `[D]`

**From the side and from above.** Cosine and sine are the circle seen from the side: the orthogonal projections of the point onto the two
axes. Tangent and cotangent are the circle seen from above: the central (gnomonic) projection from the centre onto the tangent line at `1`
or at `i`, i.e. the slope of the line through the centre and the point. The slope lives on the projective line, and the two infinities of
the projective line are where the view from above fails: `tan` touches infinity where `cos = 0`, at the quarter points `±i`; `cot` touches
infinity where `sin = 0`, at `±1`, the fold's fixed point and the fold unit. **The four infinities of tangent and cotangent are the Klein
group `{±1, ±i}`** (§37), and the holes are where the two views agree, `tan = cot = ±1`, the fixed points of the quarter turn's exchange of
tangent and cotangent (`tan(θ + π/2) = −cot θ`): the odd eighth roots, equidistant from the four infinities.

**The fold in the view from above is Newton's method** `[P]` classical. `tan 2θ = 2t/(1 − t²)` and `cot 2θ = (c − 1/c)/2 = c − (c² + 1)/(2c)`:
in the cotangent coordinate the fold is exactly Newton's iteration for `z² + 1 = 0`, the equation of the quarter points. Its fixed points in
`cot` are `±i` (in the `x`-plane the centre and the point at infinity), its Julia set is the real line (the circle), and on the circle it is
the doubling map, chaotic; the configuration folds "toward the quarter points" without ever reaching them. The hole tree in the tangent
coordinate is `±1 → ∞ → 0 → 0`: the holes fold to the pole of the tangent, the pole to the fixed point `0`, three ticks (§42, §44).
`2`-adically the whole unit circle is Julia set: there are no attractors, every unit stays a unit, which is the smooth domain's chaos (§44).

**The tangent of a chiral point** `[P]`. `tan θ = −i(y − 1)/(y + 1)` with `y = x²` (§48), and `tan θ − 1 = −(1 + i)(y − i)/(y + 1)`, so
`v(tan θ − 1) = n/2 + v(y − i) − v(y + 1) = n/2`, and likewise `v(tan θ + 1) = n/2`: **the tangent of every chiral point is the hole's tangent `±1`
to exactly half a turn.** The view from above magnifies the one-digit hole radius of §44 into a half turn, through the factor `1 + i` of the
Cayley transform; the folded holes `±i`, the poles of the tangent, are the points `y` where `η = y + 1/y = 0`, and the folded hole chords
`A = ∏(x_i² − i)`, `B = ∏(x_i² + i)` of §40 are the distances of the folded configuration from the two poles of the tangent. The certificate
`G = A𝒜 − Bℬ` is the weighted difference of the configuration's distances to the two infinities of the tangent.

**In the fold plane: perpendicular slopes** `[P]`. The effective point `r = A/B` of §33 is the cotangent of the fold-plane angle (§41), the slope
of the element seen from above in the plane with axes the even and odd channels. The two axes are the infinities: the even axis (`B = 0`) is
`cot = ∞`, the odd axis (`A = 0`) is `tan = ∞`. The mirror relation `r_1 r_2 = ζ_n²` is the rule that **perpendicular lines have slopes whose
product is the plane's `−1`**, here `ζ_n² = ζ_{n/2}` (§41, the plane's `−1`): `cot φ_1·cot φ_2 = −1_{fold}`. The certificate is the cosine of the
angle between the two Pell coordinates (§47), the anti-certificate the sine, and an accident is the pole of the tangent: the Pell product
purely odd, `cos = 0`, the second coordinate perpendicular to the first. The Pythagorean identity `T² − ζ_{n/2}D² = N(q_1)N(q_2)` is
`cos² + sin² = 1` in the Pell metric, and the square-class dichotomy of §49 says: the two slopes can multiply to exactly `−1_{fold}` only when
the norm product is a square, and otherwise they miss by at least one turn.

**Summary of the geometry.** Seen from the side the fold is the double angle (§38), seen from above it is Newton's method for the quarter
points; the infinities of the view from above are the Klein group, the holes are the fixed points of the tangent–cotangent exchange, the
chiral points are half a turn from the holes in that view, and the certificate is a cosine in the fold plane whose vanishing is a pole of
the tangent. **The prize is not proved.**

## 51. The collision direction is the Fourier duality: digit depth against beat denominator, and the tangent identity that writes it `[P]` elementary / `[D]`

**The duality.** Two points `k_a, k_b` approach each other `2`-adically when their lag `m = k_a − k_b` is divisible by a high power of two: they
agree in their first `j` binary digits. Under the Pontryagin duality of §35 (digit strings against dyadic angles) this is a statement about
the pair's *beat*: the two-point signal `δ_{k_a} + δ_{k_b}` has spectrum `1 + ζ^{mt}`, and the beat angle `m/2n` has denominator `2^{M+1−j}`, a *coarse*
harmonic. So **deep agreement in digits is coarseness of the beat**: the pair generates the small subgroup `2^jZ/2n` of the frequency group,
its beat is a low-order root of unity, and it is resolved by few folds (the collision time `M + 1 − j`, §23). The collision direction of
toolkit §36 (chord level to infinity) is the direction in which the beat becomes a torsion angle of low order, `1/2, 1/4, …`: the pair
becomes Klein-related, the boundary of admissibility, and the fold-symmetric leak of the uncertainty principle (toolkit §33). In one
line: the collision is the pair's spectrum collapsing onto a subgroup.

**The tangent identity** `[P]`. Seen from above (§50), the chord between two points is

`tan a − tan b = sin(a − b) / (cos a·cos b)`,  and  `tan a + tan b = sin(a + b) / (cos a·cos b)`:

the beat's sine over the two pole distances, and the virtual antipode's sine over the same. The denominators are the distances of the two
points from the pole of the tangent (the quarter point, the folded hole); the numerators are the beat and the virtual antipode. For chiral
points, `2`-adically: `v(cos a) = v(η_a) − v(2) = 2 − n`, a constant (the hole radius of §44 is pinned on the whole chiral class); `v(sin(a − b)) =
v(ζ^{2m} − 1) − n = 2ν_{ab} − n` with `ν_{ab} = 2^{v_2 m}` the chord level; and `v(sin(a + b)) = 4 − n` since `k_a + k_b ≡ 2 mod 4`. Hence

`v(tan a − tan b) = 2ν_{ab} + n − 4`,   `v(tan a + tan b) = n`  exactly, for every chiral pair.

So in the view from above the pair energy appears *doubled* (the tangent is a function of the folded point `x²`, §48, so it sees the
configuration one tick later, where every chord has twice the depth), the pole distances contribute only a constant, and the sum of any
two chiral tangents is exactly one turn: all chiral tangents are congruent modulo one turn and differ beyond it by twice their pair energy.

**Why only the collision is a boundary** `[P]`. In `tan a − tan b = sin(a − b)/(cos a cos b)` there are two ways to infinity: the numerator
vanishing (the beat angle becoming torsion, the pair colliding) and a denominator vanishing (a point reaching the pole, the quarter point).
On the chiral class the second is impossible, the pole distance is exactly constant, so the only variable in the chord seen from above is
the beat's sine. This is toolkit §36's statement that the admissible set is non-compact in exactly one direction, now visible in the
tangent: the chiral condition fixes the denominators and leaves the numerators, the beats, as the only degrees of freedom that can go to
zero. Cotangent tells the same story with sines in the denominator (`cot a − cot b = −sin(a − b)/(sin a sin b)`), the pole now at the fold's
fixed points `±1`, also at fixed distance from every chiral point.

**Reading.** The Fourier duality "close in digits, coarse in beat" is the sum-to-product formula read `2`-adically (§44); the tangent packages
the chord as beat over pole distances; and the collision direction, the only place where uniformity is not yet proved, is the direction in
which the beat's sine vanishes, i.e. the pair's spectrum collapses to a subgroup. In the fold plane the same collision is the pair's two
effective points (§36, `c_i² = ζ_n^{1 − k_i}`) merging, and the merge law of toolkit §20 is its bookkeeping. **The prize is not proved.**

## 52. The merge law in tangent and cotangent: a couple is `(t, −1/t)`, the two lifts of one folded point; forward and inverse at every rung `[P]` elementary / `[D]`

**A couple is tangent and minus cotangent.** A couple (harness `o026gr`: two classes differing by `n/2`, i.e. `x_b = ±i·x_a`, a point and its
quarter turn) has `θ_b = θ_a + π/2`, so `tan θ_b = −cot θ_a`: the pair of tangents is `(t, −1/t)`. Since the tangent is a function of the folded
point `x²` (§48), the couple seen from above is an antipodal pair one rung down, `y_b = −y_a`, which is the pair of lifts of a single point
two rungs down. **Tangent and cotangent are the two lifts**: `tan` is the forward view (the folded point's slope), `−cot` is the other square
root. That is the sense in which the transform and its inverse act at every rung at once: the fold `x ↦ x²` identifies the two lifts, the
lifting `y ↦ ±√y` separates them, and a couple is the configuration in which both lifts of one folded point are occupied.

**The addition formulas are the beat and the virtual antipode** `[P]`.

`tan(a − b) = (tan a − tan b)/(1 + tan a·tan b)`,   `tan(a + b) = (tan a + tan b)/(1 − tan a·tan b)`.

The beat's tangent has numerator the chord seen from above (§51) and denominator `1 + t_a t_b = cos(a − b)/(cos a cos b)`. Its zero is the
*collision* (`t_a = t_b`, beat angle `0` or `π`); its pole is the *couple* (`1 + t_a t_b = 0`, beat angle `±π/2`). One fold doubles the beat and the
double-angle formula `tan 2φ = 2 tan φ/(1 − tan² φ)` sends the pole to the zero: **the couple at one rung is the collision at the next.** This
is the merge law as a statement about the beat seen from above: the pair's spectrum (§51) passes through the pole of its tangent one tick
before it collapses.

**What the merge costs** `[P]`. At a couple the two chords of the pair are the two half-units times the point:

`x_a + x_b = x_a(1 ± i)`,  `x_a − x_b = x_a(1 ∓ i)`,  depth `n/2` each, product `2x_a²`, depth `n`.

The committee chord (the Schur-`P` chord `x_a + x_b`, §12) is a half-unit, so a committee containing a couple sits half a turn deeper than
its tree energy would say, and after the fold the chord dies (`y_a + y_b = 0`) while the virtual antipode becomes `2y_a`: the pair merges
into a double point whose only trace is one turn of content. The exact-copy factor `1 + u^{2Q}` of toolkit §20 is `1 + (−1)^Q ∈ {0, 2}`: zero
when the charge `Q` is odd (the chord form, the pair annihilates), one turn when it is even (the antipode form, the pair contributes `2`); in
the addition formulas these are the two denominators `1 ∓ t_a t_b` evaluated at the couple. So the merge law reads: **the two lifts of a
point have chords `1 + i` and `1 − i`, their product is the fold unit's `2`, and the merge pays exactly one turn or nothing according to the
parity of the charge**, which is the cap `min(2^{1 + v_2 Q} ν_0, n) ≤ n` of the cascade lemma in its smallest case.

**The tangent chord of a couple** `[P]`. From §51 with `ν = n/2`: `v(tan a − tan b) = 2n − 4`; directly, `tan a − tan b = t + 1/t = 2/sin 2a`, the
reciprocal of the folded point's sine, and `tan a + tan b = t − 1/t = −2 cot 2a`, the folded point's cotangent: **the difference and sum of
the two lifts' tangents are the fold's sine and cotangent, each carrying the factor two.** The couple's data at this rung is the single
folded point's data at the next, times one turn, which is the merge law once more, now in the view from above.

**Reading** `[D]`. The admissible set's one non-compact direction (toolkit §36, §51) is the beat's tangent moving toward its pole: pairs
becoming couples, then colliding one tick later. The merge law is the local rule at that boundary: half-unit chords, one turn of
content, charge parity deciding zero or two. Both faces of the transform are present in it, `tan` as the forward fold and `cot` as the
inverse lift, and the certificate itself uses the two faces as its two worlds, the cosine world of the configuration and the sine world of
its quarter turn (§37, §40). **The prize is not proved.**

## 53. The rung unit as the fundamental angle `θ_0`, depth as the order in `θ_0`, the horizon turn, and why tangent and cotangent are indefinite `[P]` classical / `[D]`

**The rung unit** `[P]`. At horizon `2n` the fundamental angle is `θ_0 = π/n`, the angle of `ζ_{2n}`: one step between adjacent points of the
polygon. The fold doubles it (`θ_0 ↦ 2θ_0`, half as many points, one rung down) and the lift halves it. The `2`-adic uniformiser is the
fundamental angle to first order, `π = ζ − 1 = e^{iθ_0} − 1 ≈ iθ_0` (§31), so **depth is the order of vanishing in the fundamental angle**: an
element of depth `d` is of order `θ_0^d`, and the fold calculus is perturbation theory in the small angle `θ_0`. One turn of the depth helix is
`n` digits, i.e. `θ_0^n`, and `θ_0^n` is where the two worlds part: archimedean, `(π/n)^n` is negligible; `2`-adic, `(ζ − 1)^n = −2·(unit)`, one
factor of two. **The turn is the horizon turn**: `n` digits are `n` fundamental angles, `n·θ_0 = π`, half the circle, the half turn `ζ^n = −1`
(the gear ratio two of §29 in angle form). The excess bound's "one turn plus a constant" (toolkit §40) therefore reads: one half-circle of
fundamental angles plus a bounded number of extra steps; the observed extremes are `n/2` at level `32`, at least `n + 20` at level `64` and
`n + 16` so far at level `128`, so the constant is not yet pinned and the census must finish before it is.

**Tangent and cotangent as Euclidean lengths, and why they are indefinite** `[P]` classical. On the unit circle `tan θ` is the length of the
segment of the tangent line at `(1, 0)` cut off by the ray at angle `θ`, and `cot θ` the corresponding segment on the tangent line at `(0, 1)`
(the tangent of the complementary angle). The segment is infinite when the ray is parallel to the tangent line: `θ = π/2` for the tangent,
`θ = 0` for the cotangent. **This is the parallel postulate**: in Euclidean geometry two parallel lines do not meet, so the ray at the quarter
turn has no tangent length; in projective geometry they meet at infinity and `tan(π/2) = ∞` is a point. Tangent and cotangent are the two
affine charts of the circle as a conic `P¹`, each missing one point, glued by the transition function `t ↦ 1/t`: the pole of one chart is the
origin of the other. **The holes are the fixed points of the transition function**, `t = 1/t`, `t² = 1`, `tan = cot = ±1`: the points where the
two charts agree (§50). The two charts are the two faces of the fold at a rung, forward and inverse (§52).

**Other fundamental ways in which they are indefinite** `[P]` classical / `[D]`.
- *Algebraically*: given only the real coordinate `η = 2cos θ`, the tangent is determined up to sign, `tan θ = ±√(4 − η²)/η`: the sign is the
  chirality (§29). The real form is blind to it, which is why cross-chirality chords cost the constant `2`.
- *Analytically*: the tangent's Taylor series has radius of convergence `π/2`, the distance to its pole: `tan x = Σ B_{2k}(−4)^k(1 − 4^k)x^{2k−1}/(2k)!`,
  with the Bernoulli numbers as coefficients (toolkit §39: the zeta values). The quarter turn is the radius of convergence of the tangent,
  and the growth of the Bernoulli numbers, i.e. of the zeta values, is the measure of how far the pole is.
- *Group-theoretically*: the angle is the additive coordinate on the circle group; the slope is a coordinate on the homogeneous space `P¹`,
  on which the group acts by Möbius maps, `tan(a + b) = (t_a + t_b)/(1 − t_a t_b)`: the group law is rational, not polynomial, in the slope,
  with the denominator vanishing at the couple (§52). No single rational coordinate carries the group law; two charts are needed.
- *`2`-adically*: none of this bites. The algebraic tangent `tan θ = −i(y − 1)/(y + 1)` is defined wherever `y ≠ −1`, i.e. away from the quarter
  points, and the chiral class stays at exactly constant distance from them (§51), so on the admissible configurations the tangent is a unit
  congruent to the hole value to half a turn (§50). The Euclidean indefiniteness lives exactly at the excluded points.

**In one line.** The rung unit is the fundamental angle; depth is its order; a turn is a half-circle of fundamental angles, which is why one
turn is the horizon; and tangent and cotangent are the two charts of the circle, indefinite at each other's origin because Euclidean geometry
has no points at infinity, with the holes as the points where the charts agree. **The prize is not proved.**

## 54. The right triangle of the fold plane: tangent is anti-certificate over certificate, cotangent its reciprocal `[P]` from §§41, 47 / `[D]`

**The Euclidean statement, transferred.** In Euclidean geometry tangent and cotangent are the two ratios of the legs of a right triangle in a
flat space, reciprocal to each other. The fold plane (§41) is a flat plane: its metric is the constant quadratic form `X² − ζ_{n/2}Y²`, the Pell
form, with no curvature, and Pythagoras holds in it exactly as Lagrange's identity (§47), with the plane's own `−1 = ζ_{n/2}` in place of `−1`:
`⟨x, y⟩² + (−ζ_{n/2})·det(x, y)² = N(x)·N(y)`.

**The triangle of the problem** `[P]`. Take the Pell product `z = q_2·σq_1 = T + ζ_n·D` with `T = ⟨q_1, q_2⟩` (even channel) and `D = det(q_1, q_2)`
(odd channel). Its right triangle has
- hypotenuse squared `N(z) = N(q_1)N(q_2)`, the product of the two Pell norms;
- adjacent leg `T`, the certificate up to the fixed unit `2u` (§47: `G = 2u·⟨q_1, q̃_2⟩`, the constant term aside);
- opposite leg `D`, the anti-certificate up to the fixed unit `2ζ_n` (§33).
So, exactly and with no extra unit, **the tangent of the fold-plane angle of the Pell product is the anti-certificate over the certificate,
`tan φ = D/T`, and the cotangent is its reciprocal, `cot φ = T/D = r`, the effective point of §33.** The quarter turn of the fold plane
(multiplication by `ζ_n`) sends `(T, D) ↦ (ζ_{n/2}D, T)`, i.e. `tan ↦ cot/ζ_{n/2}`: `tan(φ + 90°) = −cot φ` with the plane's `−1`; the reflection `σ`
sends `D ↦ −D`: the triangle reflected in its adjacent leg; and the Hilbert 90 parametrisation (§41) is the plane's Euler formula
`z = √N·(C(φ) + ζ_n S(φ))` with `C² − ζ_{n/2}S² = 1`.

**Depth reading** `[P]`. In the tie case (§49) the two legs have equal depth `w` and the hypotenuse squared has depth `2w`; the excess of the
certificate over the tie is `v(T) − v(D) = v(cot φ)`: **the excess is the depth of the cotangent of the fold-plane angle**, and an accident is
the pole of the tangent (§50), the angle at a right angle, the adjacent leg vanishing. In the no-tie case the opposite leg is deeper and the
cotangent is a unit: zero excess. The reciprocity `tan·cot = 1` is the exchange of the two channels, certificate against anti-certificate,
by the fold's duality (§28, §41): the two legs of one triangle.

**Two geometries on one plane** `[D]`. The Pell form is algebraic, flat and Pythagorean; the valuation is ultrametric, a tree in which every
triangle is isosceles and no right angle exists. The Pythagorean identity is an exact algebraic statement about the first geometry; reading
its three terms in the second gives the dichotomy of §49: the two legs squared either tie in depth (and may cancel, the square case) or
do not (and the shorter leg's depth is the hypotenuse's). The problem's right triangle lives in the flat geometry, and the question is a
depth, a question of the tree geometry, about one of its angles. **The prize is not proved.**

## 55. Secant and cosecant: the hypotenuse never has an accident, and an accident is a hypotenuse shorter than a leg `[P]` from §§47, 49, 54 / `[D]`

**The hypotenuse.** In the right triangle of §54 the hypotenuse squared is `N(z) = N(q_1)N(q_2)`, the product of the two Pell norms, the
geometric mean of the two "lengths". It is a product, so its depth is exactly additive, `v(hyp) = w = v(q_1) + v(q_2)`: **the hypotenuse never
cancels and never has an accident.** The legs are sums (the two channels of the Pell product) and can cancel; the hypotenuse cannot. In the
hole square (§40) the hypotenuse squared is `Q_1τQ_1·Q_2τQ_2`, each factor an edge times an adjacent edge, i.e. a diagonal times a vertex squared.

**Secant and cosecant** `[P]`. `sec φ = hyp/T` is the hypotenuse over the certificate, `csc φ = hyp/D` the hypotenuse over the anti-certificate,
and the Pythagorean identities read, with the plane's `−1 = ζ_{n/2}`,

`sec² = 1 − ζ_{n/2}·tan²`,  `csc² = cot² − ζ_{n/2}`,  `sec·csc = 2/sin 2φ`.

Depths: `v(sec) = w − v(T) = −(excess over the tie)` and `v(csc) = w − v(D)`. In the tie case the cosecant is a unit and the secant has a *pole*
of order the excess; in the no-tie case the secant is a unit and the cosecant has the pole. The product gives `v(sin 2φ) = n + (v(T) − w) +
(v(D) − w)`: **the sine of the doubled fold-plane angle has depth one turn plus the excess** (the factor two is the turn, the cosine carries
the excess), and its two zeros, `φ → 0` and `φ → π/2`, are the no-tie case and the accident, indistinguishable one tick down, exactly as the
couple and the collision are one tick apart (§52).

**Ultrametric Pythagoras** `[P]`. `hyp² = T² − ζ_{n/2}D²` is a sum of two terms; when their depths differ the depth of the sum is the smaller, so
**the hypotenuse is exactly as deep as the shallower leg**: `|hyp| = max(|T|, |D|)`, the hypotenuse equals the longer leg, the triangle is
degenerate in the ultrametric sense (every ultrametric triangle is isosceles). Then `sec = max(1, |tan|)` and `csc = max(1, |cot|)` in absolute
value: the Euclidean `√(1 + tan²)` becomes the ultrametric `max(1, |tan|)`. Only when the two legs tie in depth can the hypotenuse be shorter
than both, and that is the cancellation, the accident: **an accident is a right triangle whose hypotenuse is shorter than a leg, `|sec| < 1`,
impossible in Euclidean geometry, possible `2`-adically only in the tie case, and by Hensel (§49) only up to one turn unless the norm product
is a square.** The Euclidean inequality `sec ≥ 1` is the statement the smooth domain keeps and the finite horizon can break, and the square-
class dichotomy says by how much.

**Degenerate triangles** `[D]`. In the accident regime `sec² ≈ −ζ_{n/2}tan²`, `sec ≈ iζ_n·tan`: the hypotenuse is the opposite leg, the triangle has
collapsed onto the anti-certificate; in the no-tie regime it has collapsed onto the certificate, `v(G) = n + w` exactly. The generic tie case
with small excess is the only genuine triangle. For five points the five-point lemma says the collapse is exactly measured: `v(cos φ) =
4N + E_min − w`, a value fixed by the energy, because the certificate is a product there.

**Reading.** Secant and cosecant are the certificate and anti-certificate measured against the only side that is always honest, the
hypotenuse; the accident is the Euclidean impossibility `sec < 1`; the folded angle's sine carries one turn plus the excess; and the
dichotomy of §49 is the ultrametric isosceles rule with its one exception, the tie. **The prize is not proved.**

## 56. The angle `θ`: four angles, one object `[P]` elementary / `[D]`

**The frequency angle is a `2`-adic integer.** A point of the configuration is `x = e^{iθ}` with `θ = k·θ_0`, `θ_0 = π/n` the fundamental angle (§53).
Archimedean, `θ` is a rational multiple of `π`: every point of the tower is torsion, there are no irrational angles in the smooth domain.
`2`-adically, `π` does not exist and the angle is the integer `k` in units of `θ_0`: at infinity a `2`-adic integer, the solenoid coordinate
(§22), a digit string. **The circle of the smooth domain is a Cantor set**, totally disconnected, complete, with no continuum of angles,
only digits. The digits of a chiral angle: the two least significant are fixed, `…01` (chirality, the digit at `4` being the sign, §29); the most
significant is the lift, the gauge bit (§23); the middle digits are the Galois angle `s` written through the exponential `k = 5^s` with carries
(`k ≡ 1 + 4s mod 16`, then `16·C(s, 2)` and higher, §31). The fold deletes the most significant digit (the horizon halves, the point is reduced
modulo `n`), the lift appends one. So the angle's digits are its fold history read from the top, which is also the Gray code of its
nested-radical cosine (§44).

**Differences of angles are the energies** `[P]`. `|θ_a − θ_b|_2 = |k_a − k_b|_2` in units of `θ_0`, and the chord depth is `2/|Δθ|_2` (§27): a pair's
energy is the inverse `2`-adic size of its angular separation, measured in fundamental angles. Two angles are `2`-adically close when they
agree in their low digits, i.e. when their difference is a coarse beat (§51); archimedean closeness (small `|Δk|`) and `2`-adic closeness
(`Δk` divisible by a high power of two) are opposite (toolkit §36), the antipode being the `2`-adically nearest and archimedean farthest.

**The trigonometric functions of a chiral angle, `2`-adically** `[P]`. `η = 2cos θ` has depth `2` (nearly a unit), so `cos θ = η/2` has depth `2 − n`:
every chiral cosine, and every chiral sine, has `2`-adic size about `2` (a half-integer's size); `tan θ` is a unit, `≡ ±1` to exactly half a turn
(§50); `sec` and `csc` are the hypotenuse normalisations of §55. The archimedean trigonometric values are transcendental; the `2`-adic ones are
algebraic integers of fixed depth, which is why the `2`-adic side can be computed digit by digit.

**The total angle is the charge, and `N mod 4` is the configuration's handedness** `[P]`/`[D]`. The sum of the angles `Σθ_i = Q·θ_0` with `Q = Σk_i`
the total momentum, the Noether charge of circle translation (toolkit §37) that enters the exact-copy factor (toolkit §20). For a chiral
configuration `Q ≡ N mod 4`, so the quarter turn acts on the whole configuration's total angle by `i^N`: configurations with `N ≡ 1 mod 4` and
`N ≡ 3 mod 4` have opposite handedness as wholes. This is visible in the certificate: the constant `N − 1` of §25 is `≡ 0 mod 4` for `N = 5, 9, …`
(depth at least two turns, the constant term never dominates) and `≡ 2 mod 4` for `N = 7, 11, …` (depth one turn, the exceptional regime of §25
claim 4 possible). The uniform ties of seven points at level `32` and their absence for five points (§19) are the two handednesses.

**The Galois angle** `[P]`. `s`, with `k = 5^s`, is the additive coordinate on the symmetry group (§29): translation in `s` is the Galois
rotation, the energy depends only on differences of `s` (`4/|Δs|_2`), and the fold drops its top digit. The frequency angle is the exponential
of the Galois angle; the Galois DFT (Dirichlet characters) is the Fourier transform in `s`, the circle DFT the transform in `k` (§31).

**The depth angle** `[P]`. On the helix (§26) depth modulo one turn is an angle in `[0, 1)` with `n` steps, dual to the frequency angle under the
fold's self-duality (§28): the two angles are the two circles of the torus on which the fold is the doubling map in both coordinates.

**The fold-plane angle `φ`** `[P]` from §§41, 47, 54. The angle between the two Pell coordinates in the Pell metric: `tan φ = D/T`, anti-certificate
over certificate; `cot φ = r`, the effective point; `cos φ` carries the excess over the tie (`v(cos φ)` is the excess); `sin 2φ` has depth one
turn plus the excess (§55); an accident is `φ` at a right angle. For five points `v(cos φ) = 4N + E_min − w` exactly: the fold-plane angle of a
five-point configuration is fixed by its energy. The missing theorem (§49) is that `φ` is never within more than the energy's allowance of a
right angle, i.e. that the norm product is rarely a square and, when it is, the odd channel stays away from the root.

**One object.** Position (`θ`), symmetry (`s`), depth (the helix angle) and the certificate's own angle (`φ`) are four readings of one
quantity, the angle: `θ` is the exponential of `s`; the helix angle is the Pontryagin dual of `θ`; and `φ` is the angle between the two
projections of the configuration, cosine world and sine world, whose cosine is the certificate. **The prize is not proved.**

## 57. The square class with the full second vector: the shear, the finite shadow of the accident, and data sharper than Hensel `[P]` / `[T]` harness `o026gw` / `[M]` / `[X]`

**The shear.** The certificate does not pair `q_1` with `q_2`; it pairs it with `q̃_2 = q_2 + (N − 1)q_1`, the second Pell coordinate pushed
along the first (§47, `G = 2u⟨q_1, q̃_2⟩`). In the fold plane this is a shear. A shear leaves the determinant alone, so the opposite leg of §54 is
unchanged, `det(q_1, q̃_2) = det(q_1, q_2)`, and it moves only the adjacent leg, `T̃ = ⟨q_1, q̃_2⟩ = ⟨q_1, q_2⟩ + (N − 1)N(q_1)`. Once the triangle is
drawn for the right pair the certificate *is* the adjacent leg and nothing else: `v(G) = n + v(T̃)` on every configuration `[P]`/`[T]`
(`o026gw` claim 1, all `2816` five- and seven-point configurations at level `32`, `300` random ones at level `64`). The "regular / exceptional
regime" of §25 claim 4 and §47 was the shadow of the shear: it compared the trace with a constant term that belongs inside the same inner
product. `[X]` on §47's sentence "the exceptional regime … is where the constant term is shallower than the trace and sets `v(G)` instead" and on
`o026gv`'s "in the exceptional regime `v(G) < n + v(T)`": the two terms can also tie and cancel, making the certificate *deeper* than either;
`(5, 13, 45, 61, 85, 117, 121)` at level `64` has `v(G) = 220` while `n + v(⟨q_1, q_2⟩) = w + 108`. With `q̃_2` there is no case split, and
§49's dichotomy is to be read with `M̃ = −N(q_1)N(q̃_2)/ζ_{n/2}`, the tie `w̃ = v(q_1) + v(q̃_2)` and the excess `v(G) − n − w̃`. For `N = 3`,
`Q_2 = −2Q_1` (§36) gives `q̃_2 = 0` and `G ≡ 0` `[P]`/`[T]` (claim 6, all `448` three-point configurations at level `32`): below five points the
certificate is empty, which is why the committees of the energy are committees of five.

**The square class is the finite shadow of the accident** `[P]`. In the fold plane the perpendicular to `q_1` is `ζ_n q_1`: in channels
`(A, B) ↦ (ζ_{n/2}B, A)` and `⟨q_1, ζ_n q_1⟩ = A·ζ_{n/2}B − ζ_{n/2}B·A = 0`, an identity. The certificate vanishes exactly when `q̃_2` is a
`K`-multiple of that perpendicular (`K = Q(ζ_{n/2})`). Now `N(ζ_n) = ζ_n·(−ζ_n) = −ζ_{n/2}`, so

`M̃ = N(q_1)N(q̃_2)/N(ζ_n) = N(q̃_2·σq_1/ζ_n)`,

and `M̃` is a square in `K` iff `N(q̃_2) ≡ N(ζ_n q_1)` modulo squares: iff `q̃_2` has the *same norm class* as the perpendicular. A `K`-multiple has
the same norm class, so the square condition is the accident read in the finite group `K^×/K^{×2}`, of order `2^{n/4+2}`: the mod-squares
shadow of a right angle. Hensel's bound (§49) then says in words: **a configuration whose shadow misses the right angle stays at least one
turn away from it.** The shadow is a finite invariant of the configuration, and the hard case is the configurations whose shadow lands on
the right angle.

**Hilbert 90 in the square case** `[P]`. If `M̃ = y²` with `y ∈ K` (a `2`-adic root), then `Z = q̃_2σq_1/ζ_n` has norm `y²`, so `Z = y·ρ` with `ρ` of
norm one: a scalar times a rotation of the fold plane, `ρ = ω/σω` by Hilbert 90 (one may take `ω = y + Z`). The channels of `Z` are the
channels of `q̃_2σq_1 = T̃ + ζ_n·det` divided by `ζ_n`, i.e. `(det, T̃/ζ_{n/2})`: the certificate is the *odd* channel of `Z`, the sine, and the
anti-certificate its cosine. With `ρ = c + sζ_n`, `c² − ζ_{n/2}s² = 1`: `det = yc`, `T̃ = ζ_{n/2}·y·s`, and since `v(y) = w̃`,

*the excess over the tie in the square case is exactly the depth of the sine of the rotation `ρ`.*

A deep sine is a rotation close to `±1` (the cosine then sits within one turn of `±1` on the other side, since `c − 1` and `c + 1` differ by `2`):
the normalised cross-product of the two Pell coordinates is almost in `K`, almost fixed by the half turn. This is §49's root-approximation
question restated without the root: *how close to the identity can the rotation `q̃_2σq_1/(ζ_n√M̃)` come*, over the admissible family.

**The data, sharper than Hensel** `[T]`/`[M]` (`o026gw` claims 2–4). Level `32`, every admissible configuration: five points (`1792`) split
`256 : 512 : 1024` into excess `4`, `20`, `28` over the tie, the first two with `M̃` a non-square, the last with `M̃` a square; seven points (`1024`):
all non-square, all excess `4`. Level `64`, `150` random configurations of each size: five points non-square at excess `4, 20, 28, 36, 44, 52`,
square at `60, 68`; seven points non-square at `0, 4, 12, 20, 28, 36, 44, 52`, square at `60, 68, 76`. Three regularities beyond the theorem:
- **square iff excess `≥ n − 4`** in every checked case; non-squares stop at `n − 12` although Hensel allows `n` `[M]`. In `K`-units the boundary is
  depth `2e − 2`; the lifting step there passes through depth `2e − 1`, where the two competing units cancel *because the residue field is `F_2`*
  (every unit is `≡ 1`), so the boundary case is decided by the second digit, and in the data that digit always lands on the square side.
  The mechanism is not proved.
- **every tie excess is four times an odd number**: the `K`-depth of the cotangent `T̃/det` of the fold-plane angle is odd `[T]`. The tie fails
  only with excess `0`.
- **five points: `w̃ + excess = 20 + E`** exactly, `E` the energy of the five points, on all `1792` configurations at `32` and the `150` at `64` `[T]`.
  This is the five-point lemma `v(G) = 4N + n + E` (§19) read on the triangle: **the depth of the Pell coordinates and the Pythagorean
  cancellation are complementary**, shallow coordinates cancel deeply and deep coordinates hardly at all, the sum fixed by the energy. The
  tie excess can be `68` while the excess over the energy is `0`: the two excesses are different quantities, and the census of toolkit §40
  measures the second.

**What this does to the missing theorem** `[D]`. In this language the target `v(G) ≤ 4N + n + E_min + c` reads `w̃ + excess ≤ 4N + E_min + c`.
Hensel caps the excess at one turn when the shadow misses; the leading forms of §36 govern `w̃` (`v(Q_1) = 2N + 2ν*` with tie exceptions);
for five points the two are exactly complementary. What is missing is the coupling that makes them trade off for seven points and more, and
the behaviour of the sine of `ρ` when the shadow lands on the right angle. Both are now statements about one rotation of the fold plane.

The prize is not proved.

## 58. The committee expansion and the tier law: the certificate is the sum over its five-point committees `[T]` harness `o026gx` / `[D]` mechanism / `[P]` conditional

**Intuition.** The hole coordinate `Y = √2` is deep (`n/2`) and the real coordinates `η_i` are shallow (depth `2`). The Pell coordinates are the
`Y`-coefficient of `P(Y)·L(Y)` reduced by `Y² = 2`, with `P(Y) = ∏(Y − η_i)` and `L` linear in `Y`:

`Q_1 = [P·L_1]_Y`, `L_1 = Y + e_1`; `Q̃_2 = [P·L̃_2]_Y`, `L̃_2 = (e_2 + N − 1)Y + e_3 + (N − 1)e_1 = −T_3(−Y) + (N − 3)L_1(Y)`,

where `T_3` is the cubic truncation of `P` (so for `N = 3`, `T_3 = P`, `Q̃_2 = [−P(Y)P(−Y)]_Y = [−N(P)]_Y = 0`: §57's empty certificate, explained).
Expanding `P` in powers of `Y`, every `Y² = 2` costs one turn and the coefficients are elementary symmetric functions of *decreasing* degree:
`[P·(αY + β)]_Y = (βe_{N−1} − αe_N) + 2(βe_{N−3} − αe_{N−2}) + 4(…)`. **The Pell coordinates are power series in the turn whose coefficients are
symmetric forms, the leading one of top degree.** The leading forms are multilinear in the spectators: `e_1e_{N−1} − e_N = Σ_{pairs}(η_i² + η_j²)·η_{pair^c}`,
and likewise for `Q̃_2` with triples and a fourth point (§36). Every term is a small committee times the product of all the other coordinates.
The certificate `Q̃_2τQ_1 + τQ̃_2Q_1` multiplies a pair-expansion by a four-set-expansion in the other alphabet (`τη = iξ`), and the terms group
by the union of the two committees: a pair and a four-set with one common point make a five-point committee, with the spectators contributing
`η_kτη_k` each; unions of size four occur `N − 4` times in the committee sum and once in the certificate, and `N − 4` is odd, so the discrepancy
is even, one turn deeper. That is the mechanism `[D]`; the exact statement is measured:

**Committee expansion** `[T]` (`o026gx` claim 1; levels `32`, `64`, seven and nine points). With the spectator weight

`w_k = x_k^{−2} − x_k² = i·η_k·τη_k` (the imaginary coordinate of the folded point `x_k²`, depth exactly `4`: one chord to each fourth root of unity),

`G_N ≡ Σ_{|S|=5} G_5(S)·∏_{k∉S} w_k`, with `v(remainder) ≥ 4N + n + E_min + n + 32` in every checked case,

while `v(G_N) ≤ 4N + n + E_min + 48` there. The remainder is more than one turn below the energy floor, so it is invisible to the depth of
the certificate in all the data (the largest excess seen anywhere is `n + 16`, toolkit §40). The sign is forced by the weight: with `η_kτη_k`
in place of `w_k` the coefficient is `(−1)^{(N−5)/2}`, `−1` at seven points and `+1` at nine.

**Every committee term has depth exactly `4N + n + E(S)`** `[T]` (claim 2: the five-point lemma for `G_5(S)`, §19, plus `4` per spectator).
So **the certificate of `N` points is, to within a turn and a half, a sum of `C(N, 5)` terms of known depth, and its excess over the energy floor
is the cancellation in that sum.** The floor `v(G) ≥ 4N + n + E_min` is now immediate; the open direction, the upper bound, is a statement about
cancellation among five-point certificates.

**The tier law** `[P]` conditional / `[T]` (claim 3). Group the committees by energy into tiers. The residue field is `F_2`, so a tier with an
*odd* number of committees sums to a term of exact depth: **if the cheapest tier is odd, the excess is zero** (given the expansion and the
five-point lemma): `(29, 37, 49, 61, 89, 109, 117)` at level `64`, seven cheapest, `v(G) = 156 = floor`. An even tier cancels, and the data say
by how much: at level `32`, `(21, 33, 41, 45, 49, 57, 61)` has tiers `64:12`, `72:6`, `80:3`; the twelve cheapest cancel by `56` (to depth `180`),
the next six by `16` (to `148`), and the odd third tier sets `v(G) = 60 + 80 = 140`, the uniform excess `16` of §19 for seven points at level `32`.
At level `64`, `(37, 41, 45, 65, 69, 73, 125)` has tiers `64:4`, `80:8`, `88:3`: the even tiers cancel to `212` and `228`, the odd tier at `88` sets
`v(G) = 92 + 88 = 180`. In most cases the depth is the floor of the first odd tier, but not always: `(5, 13, 45, 61, 85, 117, 121)` has tiers
`80:4`, `96:4`, `104:6`, `112:1`; the even tiers' residue lands at depth `204`, exactly the depth of the single committee at `112`, and cancels it
to `v(G) = 220`. The cancellation of an even tier is not confined to the tier: it passes its residue down the energy ladder, and the excess is
the result of the whole descent. Nine points at level `64` (claim 4): `126` committees, `24` cheapest, excess `24`.

**Pascal.** The multiplicities with which sub-committees recur (`N − 4` for a four-set inside the five-sets, binomial coefficients in general)
are the Pascal triangle of the expansion, read modulo `2` by the residue field: the committee expansion is the Pascal/Sierpinski structure of
§§21, 45 acting on committees instead of frequencies, and the tier law is Lucas's theorem for it. The staircase of §32 (first turn pure
matching, then universal injections) is the digit-level description of the same descent.

**The shape of the general proof** `[D]`. (A) The committee expansion with a remainder more than one turn below the floor: an algebraic
identity to be proved from the `Y`-expansion above. (B) The five-point lemma `v(G_5) = 20 + n + E`, equivalently §57's conservation law
`w̃ + excess = 20 + E` for the right triangle of five points. (C) Parity: an odd cheapest tier gives the floor exactly, immediate from (A), (B).
(D) The even-tier bound: the descent of an even tier's residue through the energy ladder cancels by at most one turn plus a constant. (D) is
the whole remaining difficulty; it is now a statement about leading units of five-point certificates and spectator weights, finite in form
for each `N`, and the Pythagorean/square-class picture of §§47–57 is its two-vector reading (`q_1` and `q̃_2` are themselves committee sums
over pairs and four-sets).

The prize is not proved.

## 59. The parity law at the prize's horizon, and the five-point lemma as a Vandermonde `[T]` harness `o026gy` / `[M]` / `[D]`

**Excess zero is an odd cheapest tier.** At conductor `256` and seven points, on `300` random class sets the certificate sits exactly on the
energy floor when the number of cheapest committees is odd and strictly above it when that number is even, without exception; over `50000`
class sets the odd fraction is `0.34`, and the census of toolkit §40 (`1.2` million class sets) found excess zero on `0.3386` of them `[T]`/`[M]`.
So at the prize's own horizon the tier law of §58 is not only a sufficient condition but the whole story of the excess-zero class: **the
certificate is on its floor exactly when the cheapest committees are odd in number.** Every even cheapest tier cancels, by at least `4`
(`v(G) ≡ 0 mod 4`, energies `≡ 0 mod 8`), and the census tail (`11.6` units per bit, cut off near one turn) is the distribution of the even-tier
descent. The problem is now exactly (D) of §58: how far can an even tier descend.

**The descent is collective.** Two cheapest committees differing by one swapped point cancel against each other by an amount that is not a
function of the chord between the swapped points: at level `64`, pairs swapped at chord `4` cancel by `8`, `16`, `24`, `32`, `40` `[T]`. So the
even-tier bound cannot be proved pair by pair; the leading units of the committee terms carry more of the configuration than the swapped
chord.

**The five-point lemma is a Vandermonde.** For five points `4N = 20 = 2·C(5, 2)`, and each factor of `Vand(η) = ∏_{i<j}(η_i − η_j)` has depth
`E_ij + 2` (`η_i − η_j = (x_i − x_j)(1 − 1/x_ix_j)`, the second factor of depth `2` because `k_i + k_j ≡ 2 mod 4`; for a couple `η_j = −η_i` and the
depth is `n + 2 = E_ij + 2` as well). Hence the five-point lemma reads

`v(G_5) = n + v(Vand(η)) = n + v(Vand(ξ))` `[T]` (all `1792` configurations at level `32`),

the depth of twice the Vandermonde of the real coordinates: the five-point certificate has the depth of a discriminant, `v(G_5²) = 2n + v(disc P)`
with `P = ∏(Y − η_i)` the Pell polynomial. The quotient `G_5/(2·Vand(η))` is an element of `Z[ζ]`, real, with odd constant coefficient, hence a
unit `[T]`. But it is antisymmetric in the five points, so **it is not a polynomial in the `x_i`** (an antisymmetric polynomial vanishes when two
points coincide, and would be `≡ 0` modulo the uniformiser): integrality here is only the depth inequality at the prime above `2`, since the
Vandermonde at roots of unity is a power of the uniformiser times a unit. The lemma is a statement about a unit, and its natural form is a
quotient of alternants, Schur-like, not a polynomial identity. The symmetric pair-sum product has the right depth and gives the first digits,
`G_5 = 2ζ^4·∏_{i<j}(η_i + η_j)·(1 + O(π^6))` exactly `[T]`, but it vanishes on couples where the certificate does not, so it is only the leading
term of a series whose next coefficient (depth `6`, a cubic symmetric form) carries the couples.

**Reading** `[D]`. The five-point floor `20 + n + E` is `v(2) + v(Vand(η))`: one turn for the fold-trace, and one chord plus a quarter-turn-chord
(`x_ix_j − 1`, the chord of the pair to the hole at the origin of the pair's product) for every pair. The committee expansion (§58) then says
the `N`-point certificate is a sum of `C(N, 5)` discriminant-depth terms with spectator weights, and (D) asks how far such a sum can cancel. The
alternant form of the five-point certificate is the natural next target: a determinant whose entries are the Pell/hole data of the five points
would make the leading units of §58 explicit and the even-tier descent computable.

The prize is not proved.

## 60. Two alphabets, two holes: the certificate as the determinant of the Pell vectors, and the five-point depth law `[P]` / `[T]` harness `o026gz` / `[D]`

**Intuition.** A configuration has two alphabets, the real coordinates `η_i = x_i + 1/x_i` and the imaginary ones `ξ_i = x_i − 1/x_i`, and the
Pell polynomial has two holes, `Y² = 2` and `Y² = −2` (the quadratic subfields `χ_8` and `χ_{−8}` of §37). The quarter turn `x ↦ ix` sends
`η_i ↦ iξ_i`, hence `e_m ↦ i^m e_m(ξ)`, and the Pell coordinates are power series in the turn (§58) whose terms carry `2^{(N−j)/2}` against `i^j`:
the quarter turn **swaps the alphabet and swaps the hole**, `τQ_1 = ±i·Q_1^−(ξ)`, `τQ_2 = ∓i·Q_2^−(ξ)`, where `Q^−` is the same series with `2`
replaced by `−2`. Written out `[P]`/`[T]` (`o026gz` claim 1, all `1792` five- and `1024` seven-point configurations at level `32`, `21` at `64` with
`N = 5, 7, 9`):

`G_N = i·(−1)^{(N−1)/2}·[Q̃_2(η)·Q_1^−(ξ) − Q̃_2^−(ξ)·Q_1(η)]`, `Q̃_2^− = Q_2^− − (N − 1)Q_1^−` (the shear reversed),

i.e. `G_N/i = ±(det[[Q_2, Q_1], [Q_2^−, Q_1^−]] + 2(N − 1)Q_1Q_1^−)`: **the certificate is the area spanned by the two Pell vectors**, the real one at the
hole `+2` and the imaginary one at the hole `−2`, plus the shear. It vanishes when the two vectors are parallel. The overall sign is the
handedness `N mod 4` of §56. The inner-product form of §47 is this determinant after the quarter turn; the mirror relation of §33 is its
leading cancellation; the Pell series are
`Q_1 = Σ_{j odd} 2^{(N−j)/2}F_j`, `F_j = e_1e_{j−1} − e_j`, and `Q_2 = Σ_{m even} 2^{(N−1−m)/2}K_m`, `K_m = e_3e_m − e_2e_{m+1}`.

**Five points in closed form** `[P]`/`[T]` (claim 2). With `u = F_5 = e_1e_4 − e_5` (the pair form), `v = F_3 = e_1e_2 − e_3` and `w = K_4 = e_3e_4 − e_2e_5`
(the four-set form), `Q_1 = u + 2v`, `Q̃_2 = w + 4u + 4v`, and

`G_5/i = det(w, u) + 12·det(v, u) − 2(w_ηv_ξ + w_ξv_η) + 8u_ηu_ξ − 16v_ηv_ξ`, `det(a, b) = a_ηb_ξ − a_ξb_η`.

**The five-point depth law** `[T]` (all `1792` level-`32` configurations): `v(G_5) = min(v(det(w, u)), 2n + v(w) + v(v))`, the three other terms
never matter; the determinant wins in `768` cases and the cross term in `1024`. Three exact regularities go with it: `v(v) = v(u) − 4`;
`v(u_ξ − u_η) = v(u) + n − 2` and `v(w_ξ − w_η) = v(w) + n − 2`. The last two say what the imaginary alphabet is: `ξ_i = η_i − 2/η_i − …`, one
turn minus a chord away from the real one, so `det(w, u) = w_η(u_ξ − u_η) − u_η(w_ξ − w_η)` is **a Wronskian along the quarter turn**, `−2·(w·Du − u·Dw)`
to leading order with `D = Σ_i η_i^{−1}∂_{η_i}`, i.e. `−2u²·D(w/u)`: the derivative of the ratio of the four-set form to the pair form in the
direction of the quarter turn. The five-point lemma `v(G_5) = n + E + 20` is therefore the statement that this Wronskian and the cross term
`4wv` between them always reach exactly the Vandermonde depth `E + 20` plus one turn: in the cross regime `E = n + v(w) + v(v) − 20`, an identity
between the total energy and the depths of two symmetric forms; in the Wronskian regime the internal cancellation of `w·Du − u·Dw` is what
decides. Both are now statements about three explicit symmetric functions of five chiral points.

**Correction to §59** `[X]`. The remark that the pair-sum product `∏(η_i + η_j)` "vanishes on couples where the certificate does not" is
withdrawn: `η_i + η_j = 0` only for antipodal points, which are inadmissible, and the configuration on which it was observed was not
admissible. On the admissible family `v(η_i + η_j) = E_ij + 2` everywhere (claim 3), so the pair-sum product is a legitimate candidate leading
term on the whole family; its agreement with the certificate remains six digits.

The prize is not proved.

## 61. Chords, the reciprocal alphabet, Frobenius, and the tie law: the five-point forms taken apart `[P]` / `[T]` harness `o026ha` / `[D]`

**The pair form is a sum of squared chords** `[P]`. With `ρ_i = 1/η_i` the reciprocal alphabet (`e_m(ρ) = e_{5−m}/e_5`),
`u = e_1e_4 − e_5 = e_5·(e_1(η)e_1(ρ) − 1) = e_5·(Σ_{i≠j}η_i/η_j + 4)`, and since `t + 1/t − 2 = (t − 1)²/t`,

`u = 24e_5 + Σ_{i<j} (η_i − η_j)²·∏_{k≠i,j} η_k` `[T]` (all `1792` configurations at level `32`).

Each chord term has depth `2(E_ij + 2) + 6 = 2E_ij + 10`, the constant `24e_5` is three turns down. So `v(u) = 10 + v(Σ_{i<j} d_ij²)` with
`d_ij² = (η_i − η_j)²/(η_iη_j)` of depth exactly `2E_ij`: **the depth of the pair form is the depth of a sum of ten squares of chord ratios**, and
the parity law of §36 (`v(Q_1) = 2N + 2ν*`) is this sum. Frobenius in the residue field: `Σ d² = (Σ d)² − 2Σ_{p<q}d_pd_q`, so to one turn a sum of
squares is the square of a sum, and `ν* = v(Σ_p d_p)` is the depth of a sum of ten *chords*. An odd number of cheapest chords would give
`ν* = E_min`; at level `32` the cheapest chords are always even in number (`ν* ∈ {8, 12, 18}`, never `4`) `[T]`. This is the committee parity law
of §58 one storey down: committees of five against chords of two, the same mechanism, the same residue field.

**The four-set form is the cubic form of the reciprocal alphabet** `[P]`: `w = e_3e_4 − e_2e_5 = e_5²·(e_1(ρ)e_2(ρ) − e_3(ρ)) = e_5²·v(ρ)` `[T]`.
So the five-point certificate (§60) is built from one quadratic form `u` (chords) and one cubic form `v` evaluated on the alphabet and on its
reciprocal, each then read on the real and on the imaginary coordinates: `G_5/i = det(e_5²v(ρ), u) + 12·det(v, u) − 2(w_ηv_ξ + w_ξv_η) + …`.
The reciprocal alphabet is the inversion `η ↦ 1/η`, the fold-plane inversion of §53 (the transition function between the two charts); the
certificate pairs a form on the configuration with the same form on its inverse configuration, across the quarter turn.

**The tie law** `[T]` (level `64`, `400` configurations). When the two leading terms of §60, `det(w, u)` and `−2(w_ηv_ξ + w_ξv_η)`, have different
depths, `v(G_5)` is their minimum (`323` determinant, `24` cross); when they tie (`53` cases) `v(G_5)` is *exactly `8` deeper* than both. In every case
`v(G_5) = n + E + 20`. The constant `8` of the tie is two `K`-digits, the same `8` as the tie excess of §57 (`v(G) ≡ 0 mod 4` against energies
`≡ 0 mod 8`): when two units of the fold plane cancel they cancel to the next even digit pair, never further, in this family. A proof of the
tie law would be a proof of the five-point lemma in the tie regime.

**Where the five-point lemma now stands** `[D]`. `v(G_5) = n + E + 20` is equivalent to three statements about `u`, `v`, `w` on five chiral points:
in the cross regime `v(w) + v(v) = E + 20 − n` (a conservation law between the energy and the depths of the cubic forms of the alphabet and its
reciprocal); in the Wronskian regime the internal cancellation of `w·Du − u·Dw` is `E + 22 − v(w) − v(u)`; in the tie regime the two leading units
cancel by exactly `8`. All three are depth statements about sums of squares and cubes of chords, i.e. about the residue field and Frobenius, and
the committee expansion (§58) reduces every `N` to these.

The prize is not proved.

## 62. The three series of tangent and cotangent, the fold series, and its limits at the prize parameters `[P]` classical / `[T]` harness `o026hb` / `[D]`

**Three series, one object.** The cotangent has a *pole series* (Mittag-Leffler), `cot θ = Σ_{m∈Z} 1/(θ − mπ)`, poles at the half turns; a *power
series* (Bernoulli), `cot θ = 1/θ + Σ_m c_mθ^{2m−1}`, `c_m = (−1)^m4^mB_{2m}/(2m)!`, and `tan θ = Σ_m t_mθ^{2m−1}` with `t_m = (−1)^{m−1}4^m(4^m − 1)B_{2m}/(2m)!`
(the tangent numbers); and a *fold series*, from the one-rung identity `tan θ = cot θ − 2cot 2θ` telescoped over the rungs:

`cot θ = Σ_{j<L} 2^j·tan(2^jθ) + 2^L·cot(2^Lθ)`.

The fold series is the bridge between the other two. In poles: `2^jcot(2^jθ) = Σ_m 1/(θ − mπ/2^j)` is the cotangent with poles on the rung-`j`
lattice, and `2^jtan(2^jθ)` is minus the sum over the *new* poles of rung `j + 1`, the odd ones: each term of the fold series is the set of holes
that one fold adds. In coefficients: `Σ_j 2^j tan(2^jθ) = Σ_m t_mθ^{2m−1}·Σ_j 4^{mj}`, and `Σ_j 4^{mj} = 1/(1 − 4^m)` turns `t_m` into `c_m`,
`c_m = t_m/(1 − 4^m)` `[T]` (claim 3): **the factor `4^m − 1` of the tangent numbers is exactly what the geometric fold series divides out.**
Two limits: archimedean `|4^m| > 1`, the series is formal and the truncation leaves the pole term `2^Lcot(2^Lθ)`; 2-adically `|4^m| < 1`, the
series converges, `2^Lcot(2^Lθ) → 1/θ`, and `cot θ − 1/θ = Σ_{j≥0}2^j tan(2^jθ)`: **at 2-adic infinity the fold series is the cotangent with its
pole removed.** Archimedean the horizon hits the pole, 2-adically infinity removes it (§§50, 53).

**For a chiral angle the series terminates at the horizon** `[P]`/`[T]` (claim 1). With `θ = kπ/n`, `k` odd, `n = 2^M`, the rung `M − 1` is the
quarter turn, `2^{M−1}θ = kπ/2`, a *zero* of the cotangent, so the remainder vanishes identically:

`cot(kπ/n) = Σ_{j=0}^{M−2} 2^j tan(2^j·kπ/n)`, exactly, in `Z[ζ_{2n}]` (`cot = iη/ξ`, `tan = −iξ/η`, folds `x^{2^j}`), all chiral `k` at levels `32`, `64`.

Each term is exactly one turn deeper than the previous (`ξ` and `η` of a chiral point have equal depth), so the cotangent of a chiral point is a
number written in turns, one digit per rung. The digits are signs: `tan(2^jθ)` is positive iff bit `M − 1 − j` of `k` is `0`, and since the tangent
of a chiral point is `±1` to half a turn (§50), **the cotangent of a chiral point is, to half a turn per digit, the signed-binary number
`(n/2 − 1) − 2·rev(k)`**, `rev` the bit reversal of the frequency `[T]` (claim 2). The fold series reads the Galois angle's bits from the top: the
bit-reversal permutation of the FFT, the fold deleting the top digit (§56), "FFT from the leaves, inverse from the root" (§46).

**The same series in the fold plane** `[P]`/`[T]` (claim 4). With the plane's `−1 = d = ζ_{n/2}`, a vector `T + ζ_nD` of angle `φ` (`tan φ = D/T`,
§54) squares to `(T² + dD²) + ζ_n(2TD)`, so `cot 2φ = (T² + dD²)/(2TD)` and `cot φ − 2cot 2φ = −d·tan φ` exactly; hence
`cot φ = −d·Σ_{j<L}2^j tan(2^jφ) + 2^Lcot(2^Lφ)`. The excess over the tie is `v(cot φ)` and an accident is `cot φ = 0`, the right angle: **an
accident at one rung is the pole of the cotangent at the next**, `2φ = π`, and each further rung adds one turn to the pole. The square-class
dichotomy (§§49, 57) is the statement about the denominator `T² + dD² = N(T + ζ_nD)` of the first fold.

**The limits at the prize parameters** `[D]`. At conductor `256`, `n = 128 = 2^7`: six terms, at depths `0, n, 2n, …, 5n`; the horizon term is zero.
The budget is one turn (`A = 128` bits `= n`, toolkit §32), so **within the budget the series is its first term**: `cot θ ≡ tan θ` modulo one turn,
i.e. `tan²θ ≡ 1`, which is the chirality statement of §50; the second term, `2tan 2θ`, begins exactly at the budget's edge, and the bound
"one turn plus a constant" is the statement that the certificate is determined to within the first fold. The infinite limits are the two
readings of the cotangent's pole: the archimedean horizon reaches it (`tan(kπ/2) = ∞` at the last rung, "touching infinities", §50), the 2-adic
infinity removes it. As the horizon grows with the budget (horizon digits `=` budget bits), the visible part of the series is always one rung:
the snapshot (toolkit §28) sees one fold of the cotangent.

The prize is not proved.

## 63. A trigonometric proof: what trigonometry gives, what it cannot, and where it would have to live `[P]` classical / `[T]` harness `o026hc` / `[D]`

**The dictionary.** Angles `θ_k = kπ/n`, real coordinate `η = 2cos θ`, imaginary `ξ = 2i·sin θ`, quarter turn `θ ↦ θ + π/2` (`cos ↦ −sin`, `η ↦ iξ`),
fold `θ ↦ 2θ` (`η ↦ η² − 2`). Chord: `x_i − x_j = 2i·sin(a_ij)·e^{i(θ_i+θ_j)/2}`, `a_ij = (θ_i − θ_j)/2` the half-difference, `v(2 sin a_ij) = E_ij`, the
energy of the pair. Half-sums `b_ij = (θ_i + θ_j)/2` have `(k_i + k_j)/2` odd, so `v(2 sin b_ij) = v(2 cos b_ij) = 2`; and `v(2 cos a_ij) = E_ij` as
well (`v_2(Δ + n) = v_2(Δ)`), so `tan a_ij`, `cot a_ij`, `tan b_ij`, `cot b_ij` are units `[T]`. Holes: the Pell factors `P(±√2) = ∏(2cos(π/4) − 2cos θ_i)` are
products of sines of the half-angles to `±π/8`, each of depth `1`. Spectator weight (§58): `x^{−2} − x² = −2i·sin 2θ`, depth `4`. Cotangent of a
chiral point: the fold series (§62).

**What trigonometry gives: products.** Depth is additive on products, and the one trigonometric identity that turns a sum into a product is the
product-to-sum formula itself, `2cos θ_i − 2cos θ_j = −4 sin a_ij sin b_ij`. Hence the Vandermonde of the real coordinates is a product of sines
and the five-point floor `n + E + 20 = v(2) + Σ_{pairs}[v(2 sin a_ij) + v(2 sin b_ij)]` is literally the trigonometric product formula `[P]`: the
floor is a theorem of trigonometry. So is the committee floor `4N + n + E_min` once the committee expansion is granted (each spectator a `sin 2θ`).

**What it cannot give: the unit** `[T]` (claim 2). The certificate is a sum, `G_5 = 2·Vand(η)·U` with `U` an antisymmetric unit (§59), and `U` is not a
trigonometric product: `G_5/(2·Vand(η)·c)` for `c` any of `∏tan a`, `∏cot a`, `∏tan b`, `∏cot b` or their mixed products agrees with a root of unity to
exactly the same depth (`6`, `12` or `14` in the named cases) as `G_5/(2·Vand(η))` itself. All half-angle products are `≡ 1` to that depth and
change nothing. The unit carries the configuration in a way no product of chords does, which is the same fact as §59's "not a polynomial".

**The addition-formula shape.** `G = Q̃_2·τQ_1 + τQ̃_2·Q_1` has the shape of `sin(A + B) = sin A cos B + cos A sin B`, and in the fold plane it is
exactly `G = 2u·|q_1|·|q̃_2|·cos φ` (§47): **the certificate is a hypotenuse times a cosine, and the whole problem is the depth of `cos φ`**, the angle
between the two Pell vectors. Trigonometry in the fold plane needs the hypotenuse `√(N(q_1)N(q̃_2))` to lie in the base field, i.e. the
square-class condition of §57: when it fails there is no angle in `K`, and Hensel's bound holds (one turn); when it holds, `cos φ` is the cosine of
an honest rotation `ρ` (Hilbert 90) and the excess is `v(sin ρ)`. A trigonometric proof of the square case would bound how close the rotation
`q̃_2σq_1/(ζ_n√M̃)` can come to `±1`, which is the open question in trigonometric clothing; the fold series of §62 applies to it rung by rung,
an accident at one rung being the pole at the next.

**Where a trigonometric proof would live: the Fourier side** `[T]` (claim 3). Theorem C reads the depth off the coefficients of `G` as a
trigonometric polynomial: `v(G) = n·content + Lucas order of the odd coefficient pattern`. At level `32` the five-point patterns are tiny and
are themselves products of chords: for `E = 64` (`1024` configurations) the odd pattern is `{±m} + {0, n/2}` with `m ∈ {2, 6}`, the support of
`(1 + i)(ζ^m + ζ^{−m})`, two chords of depths `16` and `4`, order `20`; for `E = 72` (`512`) eight frequencies, order `28 = 16 + 4 + 8`; for `E = 80`
(`256`) a single chord `{a, b}` with `v(1 + ζ^{b−a}) = 4` and content `4`. Modulo `2` every element of `Z[ζ]` is a power of the uniformiser `u = ζ + 1`
times a unit, and `u^{ord} = ∏_{digits of ord}(1 + ζ^{2^j})`: so **modulo `2^{content+1}` the certificate is always a product of chords**, and the
trigonometric proof of the depth is the computation of the certificate modulo `2^{content+1}`, i.e. of its leading digit layer. That is a finite
computation for each configuration (the leading forms of §§36, 60, 61 do it term by term), and its uniformity over the family is the missing
theorem. The only genuinely trigonometric input at that level is Pythagoras read by Frobenius: a sum of squares is a square of a sum modulo `2`
(§61).

**Summary** `[D]`. Trigonometry proves the floor (products of sines), names the problem (the depth of a cosine), and locates the proof (the
certificate modulo `2^{content+1}` as a product of chords). It does not supply the unit, and a trigonometric identity that would, a closed form
for `G_5` as a product, does not exist (the quotient is antisymmetric, §59). The symbolic factorisation of the five-point certificate (`8602`
terms) was attempted and abandoned after fifty minutes.

The prize is not proved.

## 64. The quadratic defect decides the excess: one turn minus twice the conductor of the Pell norm product `[P]` / `[T]` harness `o026hd` / `[D]` / `[C]`

**The picture.** §49 asked whether `M̃` is a square. The classical theory of quadratic forms over dyadic fields asks the finer question *how
close* to a square, and answers with one number, the quadratic defect. The data of §57 were already this number: in every non-square case
the odd channel `D` of the Pell product is exactly one digit short of the best square approximation of `M̃`. So below `n − 4` the excess over
the tie is not a property of the angle between the two Pell coordinates: it is read off the norms alone, from the ramification of the
quadratic extension `K(√M̃)/K`.

**The classical tool** `[P]` classical (O'Meara, *Introduction to Quadratic Forms*, §63A). In a dyadic local field `K` with `v_K(2) = e` the
quadratic defect of `a` is `𝔡(a) = ∩_x (a − x²)O_K`; write `δ(a) = sup_x v_K(a − x²) − v_K(a)` for its relative depth. For `a` of even valuation,
`δ(a)` is `∞` (a square), `2e` (`K(√a)/K` unramified) or an odd number `< 2e` (`K(√a)/K` ramified). The lifting chain of `o026gw` computes it:
it stops at the first odd depth or at `2e`. §49's Hensel bound is O'Meara's local square theorem (63:5). Here `K = Q_2(ζ_{n/2})`, `e = n/4`, and
one `K`-digit is four level units.

**The theorem** `[P]`. Let `r = v_K(M̃ − D²) − v_K(M̃)`; by §49 the excess over the tie is `2r`.
- `M̃ − D² = −T̃²/ζ_{n/2}` (§57), so `r` is even, and `r = 0` when there is no tie.
- *If `r < 2e − 2` then `δ(M̃) = r + 1`.* Put `x = D + T̃ ∈ K`: `M̃ − x² = −T̃²(1 + ζ_{n/2})/ζ_{n/2} − 2DT̃`. Since `−1 = ζ_{n/2}^{n/4}`, `−ζ_{n/2}` is again
  a primitive root of order `n/2` and `v_K(1 + ζ_{n/2}) = 1`; the two terms have relative depths `r + 1` and `e + r/2`, and for `r < 2e − 2` the first
  is smaller, so `x` reaches the odd depth `r + 1 < 2e`. No `x′` does better: `x′² − x² = (x′ − x)(x′ + x)` has the even relative depth `2v_K(x′ − x) − 2v_K(x)`
  when `v_K(x′ − x) < e + v_K(x)` and relative depth at least `2e` otherwise, so it never cancels an odd depth below `2e`.
- *No tie:* `M̃ = −ζ_{n/2}^{−1}T̃²(1 + O(π_K²))`, `−1` is a square in `K` and `ζ_{n/2} = 1 + π_K` has defect `1`, so `δ = 1` and `r = 0`.
- *Boundary:* at `r = 2e − 2` the two terms tie at depth `2e − 1` and, the residue field being `F_2`, cancel: `M̃` is a square or unramified. At
  `r = 2e`, `M̃/D² = 1 + 4c` with `c` a unit and `X² + X + 1` irreducible over `F_2`: unramified. At `r > 2e`: a square.

Hence

> **the excess over the tie is `2(δ(M̃) − 1)` whenever `K(√M̃)/K` is ramified, and this is exactly the range `excess < n − 4`.**

Consequences `[P]`: `δ = 2e − 1` never occurs; a square `M̃` has excess `≥ n − 4` (one half of §57's "square iff excess `≥ n − 4`", now proved).
With the mod-`8` law of §57 (`r ≡ 2 mod 4` in the tie case, `[T]`), the two `[M]` regularities of §57 reduce to one digit: ramified defects are
`≡ 3 mod 4` and at most `2e − 3 ≡ 1 mod 4`, hence at most `2e − 5`, so **non-squares stop at excess `2(2e − 6) = n − 12`**; and `r = 2e` is excluded,
so the other half of "square iff excess `≥ n − 4`" is exactly the statement that the boundary `r = 2e − 2` is never unramified `[C]`.

**The discriminant reading** `[P]`. For `δ` odd `< 2e` write `M̃ = x²(1 + π_K^δ u)` and `√(1 + π_K^δ u) = 1 + y`. Then `y² + 2y = π_K^δ u`, the
element `y/π_K^{(δ−1)/2}` is a uniformiser of `K(√M̃)` with Eisenstein polynomial `X² + 2π_K^{−(δ−1)/2}X − π_K u`, and its derivative gives the
different: `v_K(disc K(√M̃)/K) = 2e + 1 − δ`, ramification break `t = 2e − δ` (check: `Q_2(√3)`, `Q_2(√−1)`, `Q_2(√7)` have `δ = 1` and discriminant
exponent `2`). With `n = 4e`:

> **excess over the tie `= n − 2·v_K(disc K(√M̃)/K)`: one turn minus twice the conductor of the quadratic character of the Pell norm product.**

Hensel's one-turn bound (§49) is "the conductor is nonnegative", the unramified class would sit at exactly one turn, and the accident region is
the split class.

**The data** `[T]` (`o026hd`, 61 s). Level `32`, all `2816` five- and seven-point configurations: `(δ, excess) = (3, 4)` ×256, `(11, 20)` ×512 and
square at `28` ×1024 for five points, `(3, 4)` ×1024 for seven. Level `64` (`o026gw`'s `150 + 150` samples and `60` nine-point ones): ramified
defects `1, 3, 7, …, 27`, squares at excess `60, 68, 76`. Level `128` (`200` random configurations each of `N = 5, 7, 9`): defects up to `59`, excess
up to `116 = n − 12`, squares at `124, 132, 140, 148`. Every non-square obeys `excess = 2(δ − 1)` and `r = δ − 1`; the unramified class never occurs.

**What changes** `[D]`. Below `n − 4` the angle drops out: `δ(M̃)` depends only on `M̃ = −N(q_1)N(q̃_2)/ζ_{n/2}`, the hypotenuse, so the depth of
the cosine is fixed by the two norms. For five points with `M̃` a non-square the conservation law of §57 becomes `E = w̃ + 2δ(M̃) − 22`. In the
ramified range the target `w̃ + excess ≤ 4N + E_min + c` of §57 is a lower bound on the conductor, `v_K(disc K(√M̃)/K) ≥ 2e − (4N + E_min + c −
w̃)/2` (the bracket in level units): the Pell norm product must stay far from the squares. The square class is where accidents can live, and the tie excess there is not
the energy excess (§57), so that case still needs the coupling with `w̃`.

**Three classical tools that read the conductor** `[P]` classical / `[C]` leads, none computed here.
1. *Hilbert symbols.* The conductor of `χ_{M̃}` is the least `f` with `(M̃, u)_K = 1` for all `u ∈ U_K^{(f)}` (local class field theory). Since
   `−ζ_{n/2}M̃ = N_{L/K}(q_1q̃_2)` with `L = Q_2(ζ_n)` the fold plane, the projection formula `(N_{L/K}z, b)_K = (z, b)_L` gives
   `(M̃, b)_K = (−ζ_{n/2}^{−1}, b)_K·(q_1q̃_2, b)_L` for `b ∈ K^×`: the conductor at rung `K` is read from symbols one rung up, a candidate induction
   along the tower.
2. *Hilbert reciprocity.* `Q(ζ_{n/2})` is totally complex, so for a `2`-unit `b` (`ζ_{n/2}`, the cyclotomic units)
   `(M̃, b)_2 = ∏_{odd 𝔭 | M̃} (b/𝔭)^{v_𝔭(M̃)}`: the conductor at `2` is constrained by the quadratic residue symbols of cyclotomic units at the odd
   primes dividing the Pell norms. This couples `2` to the odd primes by parity, beside the size coupling of the product formula. Caution: the
   CM-blindness note (`CM_BLINDNESS_20260917.md`) found place-based instruments blind on conjugation-symmetric data; a symbol is a character, not
   a size, but this must be checked before use.
3. *The norm on the unit filtration* (Serre, *Local Fields*, V §3). For a ramified quadratic extension with break `t` the norm acts on the graded
   pieces of the unit filtration by squaring below `t`, linearly above `t`, and by an Artin–Schreier map with kernel `F_2` at `t`. The boundary
   case `r = 2e − 2` above is that kernel, the one depth where two units cancel because the residue field is `F_2`. With `t = 2e − δ` the theorem
   reads `excess = n − 2(t + 1)` `[D]`.

**Classical names for the fold plane** `[P]` classical. The fold plane is the quadratic extension `L/K` with its norm form; the Pythagorean
identity of §47 is Brahmagupta's identity (multiplicativity of the norm); the rotations `x/σx` are Hilbert 90; `U` and `1 − U` of §47 are the
spread and cross of rational trigonometry (Wildberger); §49's bound is the local square theorem; the square class of §57 is the class of
`K(√M̃)/K` in `K^×/K^{×2}`; this section adds its conductor.

The prize is not proved.

## 65. The quadratic defect in the fold plane: the plane's `−1` is one digit from `1`, and that proves the dichotomy `[P]` / `[T]` harness `o026he` / `[D]`

(§64 and harness `o026hd` are a peer session's: the quadratic defect of `M̃` decides the excess, `excess = 2(δ − 1)` in the ramified case. This
section gives the mechanism in the fold calculus and reproduces the result independently.)

**The picture.** Fix the hypotenuse. In the fold plane the vectors `Z = D + ζ_n·s` with `N(Z) = D² − d·s² = M̃` form a "hyperbola" (the level set of the
Pell form), the base field `K` is the horizontal axis (odd channel `s = 0`), and the certificate is the height `s = T/d` of the configuration's point
`Z = q̃_2σq_1/ζ_n` above the axis (§57, §60). Euclid lets a leg be arbitrarily short for a given hypotenuse. 2-adically the hyperbola meets the axis
iff `M̃` is a square, and otherwise stays at a definite distance from it: **the quadratic defect of `M̃` is the distance from the axis to the
hyperbola of norm `M̃`**, `δ(M̃) = max_x v_K(M̃ − x²)` (O'Meara), and since `M̃ − D² = −T²/d`, `2v_K(T) − 2v_K(D) ≤ δ`: the excess over the tie is at most
`2δ` in level units. The peer's theorem says the configuration's point always sits at the foot of that distance: the anti-certificate `D` is a
best square approximant of `M̃` (up to one digit), `excess = 2(δ − 1)`.

**Why: the plane's `−1` is one digit from `1`** `[P]` (claim 1). `d = ζ_{n/2} = 1 + π` with `π` the uniformiser of `K`, so the norm form is
`X² − dY² = (X² − Y²) − πY²`: **Euclidean to one digit, ramified at the next.** In the tie case put `t = T/(dD) ∈ K`, `m = v_K(t) ≥ 1` (excess `4m`), and
`M̃/D² = 1 − dt²`. Write `t = π^m t_0`. The even digit `2m` is killed by the square `(1 + π^m)²`, leaving `π^{2m}(1 − t_0²d) + 2π^m + …`; now
`v(1 − t_0²) ≥ 2` (residue field `F_2`) while `v(d − 1) = 1`, so `v(1 − t_0²d) = 1` exactly, and `v(2π^m) = e + m > 2m + 1` when `m < e − 1`. So the
unit `1 − dt²` has an odd digit at `2m + 1`, which no square can remove below `2e`: `δ = 2m + 1`, `K(√M̃)/K` ramified, and `excess = 4m = 2(δ − 1)`.
The `−πY²` of the form is what plants the odd digit immediately after the even one: the odd channel is detected one digit after its square. At
`m = 0` the quantity `1 − t²` is not a unit, which is why a tie never has excess `0` (§57: tie excess `≥ 4`). At `m = e − 1` the two competing terms
have the same valuation `2e − 1` and cancel (both residues are `1`), so the chain runs on to `2e` or beyond: square, or the unramified class; at
`m ≥ e` Hensel gives a square `[X]` (wrong at `m = e`: there `1 − dt² = 1 + 4w` with `w` a unit, Artin–Schreier, the *unramified* class, not a square; Hensel needs `m ≥ e + 1`; `m = e` is excluded by the parity law of §66; found by the peer session's direct check at levels `32`, `64`, `128`). Hence `[P]`/`[T]` (claim 2, all `1792` five- and `1024` seven-point configurations at level `32`, `200` at `64`):

*ramified ⇔ excess ≤ n − 12 (with `excess = 2(δ − 1)`), square ⇔ excess ≥ n − 4, and the unramified class never occurs.*

This is §57's observation "square iff excess `≥ n − 4`, non-squares stop at `n − 12`" turned into a theorem except for the boundary `m = e − 1`,
where the data say square and the unramified class is never seen `[T]`. The "`4·odd`" law of §57 (`m` odd) is a further fact not explained here `[X]` (overstated: without the `4·odd` law the case `m = e`, excess exactly `n`, would be the unramified class; the law is proved in §66 and closes it).

**The tree of square classes** `[T]` (claim 3). `K^×/K^{×2}` is an `F_2`-vector space with the valuation parity, one generator `1 + π^k` per odd
`k < 2e`, and one unramified generator; the Hensel chain reads a class off as a vector, multiplicatively. The class of the plane's `−1`, `−d`, is the
first generator `1 + π`. The classes of the two Pell norms vary widely (`111` distinct classes of `N(q_1)` among `200` five-point configurations at
level `64`), both always of odd valuation, and `δ(M̃)` is **the first odd position where the class vectors of `N(q̃_2)` and of `N(ζ_nq_1) = −dN(q_1)`
differ**: the excess over the tie is twice the collision depth of the two Pell norms in the tree of square classes, minus two. The accident
beyond one turn is a complete collision (same class), where the hyperbola meets the axis and the certificate is the sine of an honest rotation (§57).

**What this leaves** `[D]`. In the two-vector picture the missing theorem is now exactly: *bound the collision depth of the square classes of
`N(q̃_2)` and `N(ζ_nq_1)`, and in the split case bound the sine of the rotation.* Both norms are explicit; the five-point lemma says their
collision depth plus the Pell depth `w̃` is `20 + E` (§57); the committee expansion (§58) says every `N` is a sum over such five-point pairs.

The prize is not proved.

## 66. The `4·odd` law proved by complex conjugation: `v(G) ≡ 4 mod 8`, odd Pell norms, and the unramified class excluded `[P]` / `[T]` harness `o026hf`

**Correction to §65** `[X]`. "At `m ≥ e` Hensel gives a square" is wrong at `m = e`: there `1 − dt² = 1 + 4w` with `w` a unit, which is the
unramified class (Artin–Schreier `x² + x + 1` is irreducible over `F_2`), not a square; Hensel needs `m ≥ e + 1`. So §65 proved the dichotomy only
with the case `m = e` (excess exactly `n`) left to the `4·odd` law, which it listed as unexplained. The law is proved here, and it closes that case.
(The error was found by the peer session, who checked `1 − dπ^{2e}` directly at levels `32`, `64`, `128`.)

**The mechanism: complex conjugation reads valuation parity.** Let `κ` be complex conjugation, `ζ ↦ ζ^{−1}`, and `K⁺` the real subfield of
`K = Q_2(ζ_{n/2})`. `K/K⁺` is totally ramified of degree `2`, so **real elements have even `K`-valuation**, and `1 + ζ_{n/2}^{−1}` has `K`-valuation `1`.
Hence the lemma `[P]`: *if `κx = ζ_{n/2}^j·x` then `v_K(x) ≡ j mod 2`* (for `j` even, `x = ζ^{−j/2}y` with `y` real; for `j` odd, `x = ζ^a(1 + ζ^{−1})y`). The
exponent of the conjugation eigenvalue is the valuation parity: **conjugation is the parity of the fold.**

**The eigenvalues of the certificate's parts** `[P]`/`[T]` (claim 1). The Pell coordinates are symmetric functions of the real coordinates
`η_i = x_i + 1/x_i`, so `κQ_j = Q_j` and `κq_j = ζ_n q_j` for `q_j = Q_j/ζ`; and `κσ = σκ`. With `z = q̃_2·σq_1 = T + ζ_n D`: `κz = ζ_n q̃_2·(−ζ_n)σq_1 = −d·z`,
so comparing channels,

`κT = −d·T`, `κD = −d²·D`, `κN(q_j) = −d·N(q_j)`, `κM̃ = d⁴·M̃`, `d = ζ_{n/2}`.

Now `−d = ζ_{n/2}^{1 + n/4}` has odd exponent and `−d² = ζ_{n/2}^{2 + n/4}` even (`n ≥ 8`). By the lemma: **`v_K(T)` is odd, `v_K(D)` is even, both Pell
norms have odd `K`-valuation, and `v_K(M̃)` is even.** Checked exactly on all `2816` five- and seven-point configurations at level `32` and samples at
`64`, `128` with `N = 5, 7, 9` (claim 3).

**Consequences** `[P]`.
- `v(G) = n + 4·v_K(T) ≡ 4 mod 8` for every admissible configuration: the certificate's depth is always `4` modulo `8`, sharpening `v(G) ≡ 0 mod 4`
  (§25). The energy floor `4N + n + E_min` is also `≡ 4 mod 8` (`N` odd, energies `≡ 0 mod 8`), so **the excess over the floor is a multiple of `8`**,
  as the census found (toolkit §40).
- In a tie `m = v_K(T) − v_K(D)` is odd: the **`4·odd` law** of §57, `o026gw` claim 4, is a theorem.
- `e = n/4` is even, so `m = e` is impossible: **the unramified class of `M̃` never occurs** (§65's observation, now proved), and the dichotomy of §65
  reads: `m` odd `≤ e − 3` ⇒ ramified with `excess = 2(δ − 1) ≤ n − 12`; `m ≥ e + 1` ⇒ square with `excess ≥ n + 4`; the single remaining case is the
  boundary `m = e − 1`, excess `n − 4`, square in all data `[T]`, decided by a digit cancellation that this argument does not reach.
- The odd `K`-valuation of the Pell norms is the parity law of §36 (`v(Q_1) = 2N + 2ν*` with `ν*` even) read through conjugation.

**Reading** `[D]`. Conjugation `x ↦ 1/x` is the reflection of the circle; the quarter turn `τ` fixes `K` and conjugation acts on `K` as the half
turn of `K/K⁺`. The certificate is odd under the composite because it is a trace across the half turn `σ` of a product of two conjugation-eigen
vectors: its eigenvalue `−d` is the plane's `−1`, an odd power of `ζ_{n/2}`, hence odd valuation; the anti-certificate carries `−d²`, even. The
`4·odd` law is the statement that **the certificate and the anti-certificate sit on opposite rungs of the parity ladder of `K/K⁺`**: the right
triangle of §54 has one leg of odd and one of even `K`-depth, always, which is why their tie (excess `0`) never happens and why the two legs can
never be exchanged by the quarter turn without the plane's `−1`.

The prize is not proved.

## 67. Cauchy's Basel proof as a template: the lighthouse theorem of the fold, `G² = 2c·G_fold + 4R`, and the minimum rule `[P]` / `[T]` harness `o026hg` / `[D]`

**The template.** Cauchy's proof of `Σ1/k² = π²/6` has three moves: an exact identity over all the roots (`Σcot²(kπ/(2m+1)) = m(2m−1)/3`, Vieta on the
polynomial of `cot²`), a squeeze (`cot²x < 1/x² < 1 + cot²x`), and a limit. The lighthouse version replaces the squeeze by geometry: doubling
the circle splits every lighthouse into two antipodal ones, and the inverse Pythagorean theorem `1/a² + 1/b² = 1/h²` (right angle by Thales)
keeps the total inverse-square illumination invariant. In the fold calculus each move has a counterpart `[D]`:
- *Vieta over the roots* is the norm, `v(G) = v_2(Norm G)` (totally ramified, `f = 1`), with Newton's identities turning the norm into the power
  sums `Tr(G^j)`, which are Parseval quantities of the coefficient vector; and Theorem C (§3), `v(G) = n·content + Lucas order`, is the exact 2-adic
  Vieta: the valuation of the resultant `Res(x^n + 1, g)` read off the coefficients through Lucas's theorem. Over the Galois orbit the chord
  norms are powers of two, `Norm(η_i − η_j) = ±2^{E_ij + 2}` (the trigonometric product formula of §63 in Vieta form).
- *Doubling the circle* is the fold `x ↦ x²`; the two preimages of a point are antipodal (`x`, `−x`), the **lifts** of §19; Thales' right angle is the
  chord factorisation `v(x² − p²) = v(x − p) + v(x + p)`, additive where the Euclidean inverse Pythagoras is additive in `1/d²`, and it says the energy
  doubles per fold.
- *The squeeze* has no archimedean counterpart (toolkit §41): 2-adically it must be the ultrametric isosceles law, i.e. the parity and digit
  structure of the coefficients.

**The lighthouse identity** `[P]`/`[T]` (claims 1, 2). The certificate is *even*, `G_n(−x) = G_n(x)` `[P]` (the Pell series `Q_1`, `Q_2` are odd in the
alphabet, both factors of the determinant form flip), so it lies in `Z[ζ_n]` and the norm down one rung is its square. For couple-free
configurations (the fold admissible)

`G_n(x)² = 2c·G_{n/2}(x²) + 4R`, `c ∈ {±1, ±i}`,

with the two sides agreeing to a relative depth of at least `3n/4` (observed `n − 4` to `n − 16` at level `64`, `n − 16` to `n − 32` at `128`): **the
square of the certificate is twice the certificate of the fold, to within a turn.** This is the nested-radical law `(2cos(θ/2))² = 2 + 2cos θ` of §44
for the certificate itself: folding halves the angle and takes a square root. In depth, `v(G_n) − n = v(G_{n/2}(x²)) − n/2` whenever the first
term dominates, i.e. **the excess over the energy floor is a fold invariant** in that regime.

**The minimum rule** `[T]` (claim 3). With `e_f` the excess of the fold and `e_R` the excess the term `4R` alone would give,
`v(G_n²) = min(v(2G_fold), v(4R))`, so `excess_n = min(e_f, e_R)` whenever the two differ. Typically `e_R` exceeds `e_f` by `40` to `56` at level `128`
and the excess is inherited exactly (`49` random couple-free seven-point configurations with excesses `0` to `48`, all preserved; `64 → 32`: `60`
configurations, all `16`). But the deepest level-`64` configurations are *capped* on lifting: `(13, 17, 37, 61, 93, 237, 241)` at level `128` has
excess `80` while its fold at `64` has excess `96` (`e_R = 80`). **A deep accident of the fold is not inherited by the lift: the correction term caps
it.** This is the first mechanism seen that *reduces* an excess when the horizon grows, and it is the shape the final bound needs: carries do not
propagate up the rungs beyond what the correction allows. What `R` is algebraically (it is divisible by `4`, a few digits shallower than `4G_fold`,
and not a multiple of `G_fold` or `G_fold²`) is the next identity to find from the Pell series.

**Where the tail lives** `[T]` (claim 4, scratch `dist64.py`). The complete level-`64` scan of all `11440` seven-point class sets: every one of the
`1024` couple-free sets has excess exactly `16` (their fold is at level `32`, where all seven-point configurations have excess `16`, §19), and the
entire tail, excesses `24` to `112 = n + 48`, lives in class sets with couples (a quarter-turn pair, `E_max = n/2`), where the depth depends on the
lift. At conductor `256` a seven-point configuration with all pair energies `≤ 16` folds twice to level `32` and has excess exactly `16` (`30` checked).
So **the excess of a configuration is decided at its own horizon `n_0 = 4E_max`**, the level at which its closest pair becomes a quarter-turn
couple, subject to the caps of the minimum rule on the way up; the primitive configurations (couples) are the collision direction of §36, the
one place where uniformity was already known to fail. The census constant of toolkit §40 (`144 = n + 16` at `128`, one lift) is therefore not
final: with couples the lift matters, and level `64` already reaches `n + 48` over all lifts.

The prize is not proved.

## 68. Apotome and binomial, quadratic irrationals, and the tangent numbers: Kummer's carries make the tangent the fold sum modulo 2 `[P]` classical / `[T]` harness `o026hh` / `[D]`

**Euclid's Book X is the fold tower.** The apotome `√2 − 1` is `tan(π/8)` and the binomial `√2 + 1 = cot(π/8)` is the fundamental Pell unit of
`Z[√2]`, `[T]` exact in `Z[ζ_16]`. The second-order binomial `cot(π/16) = 1 + √2 + √(4 + 2√2)` is the first nested radical, and the cotangents of
the chiral angles `kπ/n` are Euclid's irrational lines of order `log_2 n − 2`: his classification by orders of medial, binomial and apotome is the
rung structure of §44, and the fold series of §62 (`cot θ = Σ 2^j tan 2^jθ`, digits `±1` per rung) is its signed-binary expansion. The Pell
coordinates `(b, a)` of a configuration are a quadratic irrational `b + a√2` whose norm is the hole product `∏(2 − η_i²)` (§55); its ratio `b/a` is close
to `√2` exactly when the vector is near the light cone, i.e. near a convergent `(1 + √2)^m` of the periodic continued fraction of `√2`: the Pell
unit is the step of that fraction, and the hole is its limit.

**The tangent numbers count carries** `[P]` classical (von Staudt–Clausen and Kummer) / `[T]` (claim 2). With `tan x = Σ_m t_m x^{2m−1}`,
`t_m = (−1)^{m−1}4^m(4^m − 1)B_{2m}/(2m)!`, the 2-adic valuation is

`v_2(t_m) = s_2(m) − 1`,

the binary digit sum of `m` minus one (checked `m ≤ 24`; the cotangent coefficients `c_m = t_m/(1 − 4^m)` have the same valuations). So `t_m` is a unit
exactly when `m` is a power of two, and

`tan x ≡ x + x³ + x⁷ + x^{15} + ⋯ (mod 2)`, i.e. `x·tan x ≡ F(x²)`, `F(y) = y + y² + y⁴ + y⁸ + ⋯`,

the **fold sum**, which satisfies the fold equation `F(y²) = F(y) − y`. Likewise `x·cot x ≡ 1 + F(x²)`, so `cot x − tan x ≡ 1/x (mod 2)`, consistent with
the exact rung identity `cot x − tan x = 2cot 2x` of §62. **Modulo 2 the tangent is the sum of the folds of its argument**, one term per rung, and the
2-adic depth of every coefficient is Kummer's carry count: the tangent's Taylor series is the Pascal triangle of §21 read along the odd diagonal,
the same staircase as §32 (first turn pure matching, then Pascal injections). The term of degree `2m − 1` has depth `(2m − 1)v(x) + (s_2(m) − 1)n`:
the powers of two sit at zero extra turns, every other `m` at least one turn down. That is the counting the user asked for: **a coefficient costs
one turn per carry in `m`**, and within one turn only the fold terms are visible, which is the horizon statement of §62 again.

**Lambert's continued fraction** `[P]` classical / `[T]` (claim 3): `tan x = x/(1 − x²/(3 − x²/(5 − ⋯)))` has odd partial denominators, the odd
overtones of the Galois direction (§23), so every convergent is a 2-adically integral rational function (checked to the `12`-th level); the
fraction is a chain of Möbius maps in the slope (§53), one per odd overtone, and its 2-adic integrality is why the tangent of a chiral point is a
unit `≡ ±1` to half a turn (§50).

**Use for bounds** `[D]`. In the fold plane the tangent is `tan_d φ = Σ (−d)^{m−1}t_m φ^{2m−1}`, the same coefficients with the plane's `−1` inserted,
and the exponential chart exists only for rotations `ρ ≡ 1` modulo `2π_L` (convergence `v_K(φ) > e`). In the split case the accident is the
*small-angle* regime of the rotation `ρ = Z/√M̃` (§57: `Z` nearly in `K`), where `sin_d φ = φ·(unit)` and the excess is exactly `v_K(log_L ρ)`, the
2-adic logarithm of the normalised cross-product. The carry count of the tangent numbers governs the first turn of digits of that logarithm, which
is where the committee descent (§58 (D)) is decided.

The prize is not proved.

## 69. Towards `R`: the folded Pell polynomial is a norm, the imaginary alphabet is `η − 2/x`, the certificate is a finite series in turns, and symmetric functions fold by Frobenius `[P]` / `[T]` harness `o026hj` / `[D]`

**What is proved here, and what is not.** The user asked for `R` in `G_n² = 2c·G_{n/2}(x²) + 4R` (§67) from the Pell series, and for the Witt
structure. This section proves the three exact mechanisms that an identity for `R` must be built from, and the *coarse* Witt congruence; the
*fine* congruence (relative depth `≥ n/2`, toolkit §42) and the closed form of `R` are not yet derived. A brute-force symbolic computation of `R` for
five points (`G` has `5591` monomials in `η_i, ξ_i`, the fold `G_f` has `11597`) is running and is recorded in the scratch log `symR.log`.

**1. The fold of the Pell polynomial is a norm** `[P]` (claim 1). With `η'_i = η_i² − 2` and `P(Y) = ∏(Y − η_i)`,

`P'(Z² − 2) = (−1)^N·P(Z)·P(−Z)`,

the pushforward of the divisor `Σ[x_i]` under `[2]: x ↦ x²` is the norm of its polynomial. Consequently the fold's Pell factor at the hole `√2` is
the product of the original Pell factors at the two next-finer holes, `P'(√2) = (−1)^N P(c_1)P(−c_1)` with `c_1 = 2cos(π/8)`, and `P'(−√2)` likewise at
`±2cos(3π/8)`: **the hole data of the fold at the eighth roots is the hole data of the configuration at the sixteenth roots** (the hole square of
§42 one rung finer). This is the lighthouse splitting of §67 made exact for the Pell polynomial, and the reason the certificate tower is
Frobenius-compatible at all.

**2. The imaginary alphabet is exactly `η − 2/x`** `[P]` (claim 2). `ξ_i = x_i − 1/x_i = η_i − 2x_i^{−1}`, with no further terms. Hence for any polynomial
`Q` in the alphabet, `Q(ξ) = Σ_k (−2)^k·D^{[k]}Q(η)`, a *finite* Taylor series along the operator `D = Σ_i x_i^{−1}∂/∂η_i` with the Hasse derivatives
`D^{[k]} = D^k/k!` (integral on integer polynomials). The certificate is therefore an exact finite expansion in turns,

`G = i(−1)^{(N−1)/2}·Σ_k (−2)^k·[Q̃_2(η)·D^{[k]}Q_1^−(η) − D^{[k]}Q̃_2^−(η)·Q_1(η)]`,

the `k`-th term about `k` turns deep (at least `k` half-turns, typically one turn per order `[T]`), and to first order

`G ≡ 2i(−1)^{(N−1)/2}·[Q_1·DQ_2 − Q_2·DQ_1 + (N − 1)Q_1²] (mod 4)` `[P]`/`[T]`:

**the first turn of the certificate is the Wronskian of the two Pell coordinates along `D`, plus the shear.** This is §60's "determinant is a
Wronskian along the quarter turn" made exact, with the vector field named: `D` is the derivative in the direction of the reciprocal points,
the "`1/x`" of the fold-plane inversion (§61). Since `v(G) ≈ 4N + n + E` is two or three turns, the first-order term is not the whole leading
behaviour: the orders `k ≤ 3` or `4` all contribute to the depth, and `R` lives in their interplay with the fold.

**3. Symmetric functions fold by Frobenius** `[P]` (claim 3). For any integer polynomial `f` in the alphabet, `f(η)² ≡ f(η') (mod 2)`, because
`η_i² = η'_i + 2` and squaring is additive modulo `2`; and `x_i^{−2}` is the `x^{−1}` of the folded point, so the operator `D` folds to `D'`. Hence
`Q_1(η)² ≡ Q_1(η')`, `Q_2(η)² ≡ Q_2(η')` and, through the expansion above, the **coarse Witt congruence** `H(x)² ≡ c·H(x²) (mod 2)` for `H = G/2`.
But this is weak: `v(H)` already exceeds one turn, so "modulo `2`" says nothing about the digits that matter. The *fine* congruence of toolkit §42,
agreement to relative depth `≥ n/2` beyond `v(H²)`, is a statement about several turns of digits and is not a consequence of Frobenius alone. It is
exactly what `R` measures: `R` is the failure of the certificate tower to be an honest Witt vector, and the data (§67) say that failure is small
except where it caps a deep fold.

**What `R` must be** `[D]`. In the turn expansion, `G²` is a double sum over orders `(k, l)` with weight `2^{k+l}`, and `G_f` is the same expansion for the
folded alphabet with `D'`. By Frobenius the `(k, l) = (0, 0)` term of `G²` matches the order-`0` term of `G_f` modulo `2`, and the identity `G² = 2c·G_f + 4R`
says the match persists through several further orders. So `R` is the first order at which the squared expansion and the folded expansion
disagree, divided by `4`, and it is a polynomial in `η`, `x^{−1}` built from Hasse derivatives of the Pell coordinates. Its leading term is what
decides the cap of the minimum rule. The symbolic computation, if it finishes, gives it for five points; a general derivation is the next
algebraic task, and the Witt structure of the tower is a theorem exactly when that derivation shows `R` is one Witt rung deeper than `2c·G_f`.

The prize is not proved.

## 70. The glued tangent–cotangent wave: one continuous graph from the two charts, with the certificate's symmetry and the arctangent's series as coefficients `[P]` / `[T]` harness `o026hk` / `[D]`

**The gluing.** Tangent and cotangent are the two affine charts of the slope line, exchanged by inversion `t ↦ 1/t` (§53), and they meet on the
unit circle of slopes, `|t| = 1`, which is the set of holes `θ = ±π/4, ±3π/4`. Take on every arc the *nearer chart*:

`W(θ) = tan θ` where `|tan θ| ≤ 1`, `W(θ) = cot θ` where `|cot θ| ≤ 1`.

The two agree at the holes (`tan = cot = ±1`), so `W` is continuous: a wave with tangent-shaped teeth, bounded by `1`, with corners of slope `±2` at
the holes, zeros at the axes `0, π/2`, odd, of period `π`, symmetric about `π/4`, and **antiperiodic under the quarter turn**, `W(θ + π/2) = −W(θ)` `[P]`
(claim 1). The figure `notes/figures/fold_wave_20261010.png` draws it with the two charts and the chiral points of level `16`.

**It has exactly the certificate's symmetry.** `τ`-oddness forces a sine series in `sin(2mθ)` with `m` odd: frequencies `≡ 2 mod 4`, the frequency
class of the certificate `G` (§25). `W` is the archetypal `τ`-odd function on the circle: continuous, unit-sized, with the holes as its extrema and the
axes as its zeros; the certificate is a `τ`-odd element of `Z[ζ]`, and both see the circle through the same eight-fold symmetry (the Klein group of
§37 acting on the two charts).

**The coefficients are the Leibniz deficits of the arctangent** `[P]`/`[T]` (claim 2, exact for `m ≤ 11`):

`W(θ) = Σ_{m odd} w_m·sin(2mθ)`, `w_m = 2 − (4/π)·(L_K + L_{K+1})`, `K = (m − 1)/2`, `L_K = Σ_{k=1}^K (−1)^{k−1}/(2k − 1)`.

The `2` is the formal Fourier coefficient that tangent and cotangent share (`tan θ = 2Σ(−1)^{k−1}sin 2kθ`, `cot θ = 2Σ sin 2kθ` as distributions); the
correction is a pair of partial sums of the Gregory–Leibniz series `π/4 = arctan 1 = 1 − 1/3 + 1/5 − ⋯`. **Gluing the two charts at the hole
`θ = π/4 = arctan 1` makes the arctangent's series appear in the Fourier coefficients**, the inverse function of the glued function; the
coefficients tend to zero like `(−1)^K/(4K²)` (the corner), and the partial Fourier sum to `m = 41` is within `0.015` of `W` (claim 4).
Cauchy's Basel template (§67) is visible: a Fourier series whose coefficients are partial sums of an arctangent series, converging because of a
corner at the hole.

**2-adically** `[T]` (claim 3). At a chiral point both charts are units `≡ ±1` to half a turn (§50), so `W(θ_k)` is a unit `≡ ±1 (mod` half a turn`)`:
the glued wave is flat on the chiral orbit to half a turn, and its sign digits are the bit-reversed digits of §62. The Leibniz partial sums
`L_K` are 2-adic integers (odd denominators) but the series does not converge 2-adically, as `arctan` has radius `|x| < 1`: the coefficients
`w_m` mix `π` and are archimedean objects; what transfers is the structure (`τ`-odd, holes as extrema, frequencies `2 mod 4`), not the numbers.

**Reading** `[D]`. `W` is the function "distance to the nearer axis in the slope coordinate", the chordal metric of the slope sphere folded onto
the circle. The certificate, in the right-triangle picture (§54), is the adjacent leg; its tangent `D/T` and cotangent `T/D` are the two charts of
the fold-plane angle, and the glued `W` of that angle is `min(|tan φ|, |cot φ|)`, which is small exactly at an accident (`cot φ → 0`) and at the
anti-accident (`tan φ → 0`): **the glued wave of the fold-plane angle is the certificate or the anti-certificate, whichever is the smaller, measured
against the hypotenuse.** The quadratic-defect bound (§65) says that 2-adically this minimum cannot be arbitrarily small unless the hypotenuse's
norm is a square.

The prize is not proved.

## 71. Chirality decides the boundary: the fold plane's unit is conjugation, digits alternate chirality, and the square-class dichotomy is a theorem `[P]` / `[T]` harness `o026hl` / `[D]`

**The picture.** The fold plane's unit `ζ_n` goes around the circle, and seen one rung down it is half a step: `ζ_n = √d`. Complex conjugation `κ`
turns it by `ζ_n^{−2} = d^{−1}`, one odd step of the lower circle, so every quarter turn of the plane flips chirality. On the Pell vectors
this is not an analogy: conjugation *is* the plane's quarter turn. In the digit calculus the same odd step turns the `m`-th digit `m` times, so
digits alternate chirality, and that alternation is what closes the last open case of the dichotomy of §§57, 64–66.

**Conjugation is the plane's quarter turn** `[P]`/`[T]` (claim 1). The Pell coordinates are real polynomials in the real coordinates
`η_i = x_i + 1/x_i` divided by `ζ_{2n}`, so `κq_j = ζ_n q_j`; in channels `κA = dB` (conjugation exchanges cosine and sine). Hence
`κT̃ = −dT̃`, `κD = −d²D`, `κG = G` (the certificate is real) and, for `t = T̃/(dD)`, `κt = d·t`. The phases `−d` and `−d²` are one odd and one even
step of the circle of `K`, which is §66's `4·odd` law: the two legs of the triangle differ by one chirality flip.

**Digits alternate chirality** `[P]`. `κπ = −ζ^{−1}π` with `−ζ^{−1} = ζ^{n/4−1}` an odd power, so `κ` turns the `m`-th `π`-digit by `(−ζ^{−1})^m`:
the conjugation phase advances one odd step per digit, reaches `−1` after one turn of depth and closes after two, and the chirality of digit
`m` is `(−1)^m`. To first order `κ(π^m) ≡ π^m + mπ^{m+1}`: an odd digit carries into its successor. With §30 (the half turn `σ` acts on digit `m`
by `(−1)^m`) the four symmetries `{1, σ, κ, σκ}` of the plane act on digit `m` by `m`-th powers of units on the circle: the digit index is the
frequency of the plane's symmetries.

**The digit form of the `4·odd` law** `[P]`/`[T]` (claim 2). The Pell product `z` of §30 has `κz = −ζ_n²z`. Modulo `1 + i`, in fold channels
`z = A(w) + (1 + u)B(w)` (§33), this reads `A(w/(1 + w)) = (1 + w)A(w)` and `B(w/(1 + w)) = (1 + w)²B(w)`; comparing the coefficient after the
lowest one, the lowest `w`-degree of `A` is odd and that of `B` even. The first broken digit pair sits at twice the lowest degree of `A`, so at a
`u`-position `≡ 2 mod 4`, and `v(A′) = 2j* ≡ 4 mod 8`. The eigenspace modulo `1 + i` has dimension `n/8 + 1` and allows exactly these break
positions; the data's breaks are `2, 6, 10, …, 30`. Chirality does *not* force the full pairing: fully paired elements are a small fraction of
the eigenspace but common in the data, so the mirror relation of §33 is an extra fact.

**The boundary lemma** `[P]` (claim 3). *For every real unit `τ` of `K`, `1 − d·π^{2e−2}τ²` is a square in `K`.* A real unit is `≡ 1 mod π²` (the real
subfield has residue field `F_2` and a uniformiser of `K`-depth `2`), and `w = 2/π^e ≡ −1 mod π^{e/2}`, so `w ≡ 1 mod π²`. With `y = 1 + π^{e−1}τ`,
`1 − dπ^{2e−2}τ² − y² = −π^{2e−1}τ(τ + w) − wπ^{3e−2}τ²` has depth `≥ 2e + 1`, and the local square theorem applies. For a general unit `τ ≡ 1 + π
mod π²` the same computation stops at depth exactly `2e`: the unramified class. Measured: real units always give squares, general units square
or unramified about half and half (levels `32, 64, 128`, `150` each).

**The dichotomy is a theorem** `[P]` (claim 4). At the boundary `r = 2e − 2` of §64 one has `v_K(t) = e − 1`, and `κt = d·t` forces
`t = π^{e−1}τ` with `κτ = d·(−ζ^{−1})^{1−e}·τ = −ζ^{e}τ = τ`: the unit part is real. So `M̃/D² = 1 − dt²` is a square by the lemma, and `Y = D + T̃/d`
(`= D(1 + t)`) reaches `v(M̃ − Y²) − v(M̃) ≥ 2e + 1`. With `r = 2e` excluded (§66) and `r < 2e − 2` ramified with `δ = r + 1` (§64):

> **`M̃` is a square iff the tie excess is `≥ n − 4`; otherwise `K(√M̃)/K` is ramified and the excess is `2(δ(M̃) − 1) ≤ n − 12`. The unramified
> class never occurs.**

The step `Y = D + T̃/d`, the fold-plane vector `Z = D + ζ_n·T̃/d` with the plane's unit set to `1`, is the better first tick than §64's `D + T̃`: it
lands exactly on the defect in the ramified range and beyond `2e` in the square case. Data (`o026hl`, 29 s): all `1024` boundary configurations at
level `32` and every boundary sample at `64` and `128` are squares with `v(M̃ − Y²) − v(M̃) ≥ 2e + 1`; in every ramified configuration
`v(M̃ − Y²) − v(M̃) = r + 1 = δ`.

**What this closes, and what it does not** `[D]`. §57's two `[M]` regularities ("square iff excess `≥ n − 4`", "non-squares stop at `n − 12`") are now
theorems, as is §64's open boundary digit. The open question is unchanged in kind: in the square class (excess `≥ n − 4` over the tie) how close
the rotation `q̃_2σq_1/(ζ_n√M̃)` comes to `±1` (§57), and, for the target over the energy, the coupling with `w̃`.

The prize is not proved.

## 72. Ticks, clicks, turns, octaves: tangent, cotangent and arctangent with the fold as time, and the prize parameters as the limits `[P]` / `[T]` harness `o026hm` / `[D]`

(§71 and harness `o026hl` are the peer session's boundary lemma, which closes the case `m = e − 1` of the square-class dichotomy: with §§64–66 the
dichotomy is now complete. This section was written in parallel and renumbered.)

**The units of time.** Four quantities measure depth, all powers of two apart:
- a **tick** is `v(ζ_{2n} − 1) = 1`, the fundamental angle `π/n` (§53), one bit of the budget (toolkit §32);
- a **click** is `v(1 + i) = n/2`, the uniformiser of the quarter turn's field `Q_2(i)`, half a turn;
- a **turn** is `v(2) = n`, the fold's unit of time, one e-folding (toolkit §42);
- an **octave** is one fold `x ↦ x²`, which halves the level: it does not change a depth, it changes the meaning of a tick.

At the prize parameters (`n = 128`, conductor `256`): the budget `A = 128` bits is **one turn = two clicks = 128 ticks**, the horizon is `7` octaves.

**Every chiral point is one click from the holes, at every octave** `[P]`/`[T]` (claim 1). For a chiral slope `t = tan(kπ/n)`,
`tan θ − 1 = (2 sin θ − 2 cos θ)/(2 cos θ) = −(1 + i)ζ^{−k}(ζ^{2k} − i)/(2 cos θ)`, and `v(1 + i) = n/2`, `v(ζ^{2k} − i) = v(2 cos θ) = 2` (`2k ≡ 2`, `n/2 ≡ 0 mod 4`), so

`v(tan θ_k − 1) = v(tan θ_k + 1) = n/2`, exactly, for every chiral `k`,

and the same holds for every fold `2^jθ_k` up to the third-last rung (there `v(2cos) = 2^{j+1}` and the numerator keeps pace); at the second-last
the slope is exactly `±1` (the point lands *on* a hole), at the last it is the pole (`tan(kπ/2)`). In the units of its own level a folded point is
again exactly one click from the holes: **"one click from the hole" is an octave invariant.** This sharpens §50 (`tan ≡ ±1` to half a turn) to
an equality, uniform over the family, with no configuration dependence at all: the configuration lives entirely in the digits *beyond* the
first click.

**The eighth roots collapse within a click** `[P]`/`[T]` (claim 2). `v(1 − i) = n/2`, `v(1 − ζ_8) = n/4`, `v(1 − (−1)) = n`. Modulo one click the four
slopes `±1, ±i` are one point: the holes of the tangent chart (`±1`, where tangent and cotangent are glued, §70) and the poles of the
arctangent chart (`±i`, the light cone of §41) *coincide* 2-adically to half a turn. That is "touching infinities" (§50) made exact. The sign
`−1` separates from `1` only at one full turn, i.e. at the prize budget: **the budget is exactly the depth at which the sign becomes visible**,
which is where chirality lives (§§28–29).

**Why the arctangent does not read the angle 2-adically** `[P]` (claim 3). The subtraction law `tan(θ − π/4) = (t − 1)/(1 + t)` is exact, and
for a chiral point its right side is a *unit* (numerator and denominator both one click deep). The 2-adic arctangent converges only on `2Z_2`
(term depths `2k + 1` at `x = 2`), so it cannot be applied: 2-adically every chiral point *is* at the hole, and its angle is not a slope but the
Galois coordinate `k = 5^s` of §56, read by the logarithm with base `5`, not by the arctangent. Archimedean, the arctangent's Gregory–Leibniz
series `π/4 = 1 − 1/3 + 1/5 − ⋯` is exactly what the gluing at the hole produces (§70); 2-adically the same odd reciprocals are units and the
series does not converge: the two worlds read the hole in opposite ways. Euler's accelerated series `arctan x = Σ_k 4^k k!²/(2k+1)!·x^{2k+1}/(1+x²)^{k+1}`
has coefficient depths `2k − s_2(k)` `[T]` (claim 4): Kummer's carries once more, the same counting as the tangent numbers (§68).

**The fold as time on the slope** `[D]`. The time-one map is the doubling `t ↦ 2t/(1 − t²)`, Newton's step for `z² + 1` (§50); its inverse, the
half angle `t ↦ t/(1 + √(1 + t²))`, is the apotome map (`1 ↦ √2 − 1`, §68) with two branches, the two lifts. Along the orbit of a chiral slope the
depth of `t − 1` is constant at one click, then jumps to the hole, then to the pole: the slope's history is flat for `M − 2` octaves and ends in
two clicks. The cotangent's fold series `cot θ = Σ_j 2^j tan(2^jθ)` (§62) is the time-integral of that orbit, one term per octave, and its
termination at the hole is the orbit reaching the hole.

**The prize parameters as limits** `[D]`. In every series of this calculus the terms are spaced by turns (fold series, Artin–Hasse, the Pell
series in `2`) or by clicks (the chiral slope's distance to the hole, the Pythagorean tie of §57), and the budget is one turn: so **the prize sees
the first term of every turn-series and the first two of every click-series**, nothing more. Infinite level removes the pole from the cotangent
and makes the Witt congruence of the certificate tower exact in the limit (toolkit §42); the prize truncates both at the first rung. The
constant in the bound, measured as at least `16 = n/8` ticks at conductor `256` (one lift), is the part of the second click that the first term
of the series does not see.

**Correction and status of `R`** `[T]`. The symbolic computation of §69 (five points, `G` with `5591` monomials, the fold with `11597`, `G² − 2cG_f` with
`203924`) shows that `G² − 2c·G_f` is **not** divisible by `4` as a polynomial in `η_i, ξ_i` for `c ∈ {1, −1, i}` (`c = −i` still running when this was
written): the fold congruence of §67 is *arithmetic*, true at the roots of unity and not as a polynomial identity. So `R` is not a polynomial
in the alphabet; it depends on the arithmetic of the points (the symmetric functions modulo powers of `2` at roots of unity), and the Witt
structure, if it holds, is a statement about the configuration, like the committee parity law, not about the universal Pell series alone.

The prize is not proved.

## 73. Connecting holes and poles: the chart-independent function of the slope is the fold, the Weierstrass substitution `[P]` / `[T]` harness `o026hn` / `[D]`

**The definition.** Tangent and cotangent are the two charts of the slope circle `P¹`, exchanged by inversion `t ↦ 1/t` (§53). A function of
the slope that *does not know which chart it was written in* must be invariant under inversion, and the simplest one is the harmonic mean

`Φ(t) = 2/(t + 1/t) = 2t/(1 + t²)`, with companion `Ψ(t) = (1/t − t)/(1/t + t) = (1 − t²)/(1 + t²)`.

Then `Φ(tan θ) = 2/(tan θ + cot θ) = sin 2θ` and `Ψ(tan θ) = cos 2θ`: **the chart-independent function of the slope is the doubled angle, the
Weierstrass substitution, i.e. the fold.** It is continuous through the holes `t = ±1` (where tangent and cotangent were glued in §70), which
become its maxima `±1`, and through the poles and zeros `t = ∞, 0`, which become its zeros: holes and poles are connected by one smooth
periodic function, and that function is one octave of time. Applied to the glued wave `W` of §70,

`2W/(1 + W²) = sin 2θ` exactly `[P]`/`[T]` (claim 1),

whichever chart `W` is using at the moment: the corner of `W` at the hole becomes a smooth maximum, and all the overtones `m ≥ 3` of `W` (the Leibniz
deficits) disappear. The fold is the nonlinear projection of the glued wave onto its fundamental. (The rational parametrisation of the circle by
the slope, `(cos 2θ, sin 2θ) = ((1 − t²)/(1 + t²), 2t/(1 + t²))`, is also the source of the Pythagorean triples: the fold of a rational slope is a
rational point of the circle.)

**2-adically the chiral slope is on the light cone, not at the hole** `[P]`/`[T]` (claim 2). For the point `x = ζ^k`,
`tan θ − i = −2i·x²/(x² + 1)`, so

`v(tan θ − i) = n − v(x − i) − v(x + i)`,

one turn minus the two chords of the point to the quarter-turn points. For a chiral point both chords are one tick, so `v(tan θ_k − i) = n − 2`:
the chiral slope sits on the light cone `t = ±i` (the poles of the arctangent chart, §41) **to within two ticks of a full turn**, while it is only
one click from the holes `±1` (§72). The hierarchy of 2-adic closeness is: light cone (one turn minus two ticks) ≫ hole (one click) ≫ the sign
(one turn, where `1` and `−1` separate). So the "continuous connection of holes and poles" is, 2-adically, almost all pole: the chiral points live
on the light cone, and the fold reads them there.

**The fold's sine is the spectator weight** `[P]`/`[T]` (claim 3). `2 sin 2θ_k = −i(x_k² − x_k^{−2})`, the spectator weight of the committee expansion
(§58), of depth exactly `4`: the two chords to `±i`, each one tick, doubled by the fold; and `2 cos 2θ_k = η(x_k²)`, the folded real coordinate. So
`Φ` is not an analogy: evaluated on the configuration it is the object the certificate is made of, and `v(Φ) = 4 − n` (the `1/2` costs a turn) is
why each spectator contributes `4` to the floor.

**In the fold plane: the connecting function measures the accident** `[P]`/`[T]` (claim 4). For `Z = T + ζ_n D` (certificate `T`, anti-certificate `D`,
plane's `−1 = d`, §54) the doubled angle has `sin 2φ = 2TD/(T² − dD²) = 2TD/N(Z)`, and

`v(sin 2φ) = n + (v(T) − w̃) + (v(D) − w̃)`:

**one turn plus the excesses of both legs over the tie.** The smooth connection of the two legs through the hypotenuse (§55's `sec·csc = 2/sin 2φ`)
is deep exactly when one leg is, and the accident at one rung (`cot φ → 0`) is the doubled angle near `π` at the next (§62). Equivalently the
folded Pell vector `Z²` is nearly real (odd channel `2TD` deep) exactly at an accident: the fold sends the right angle to the axis, as it sends
the holes of the circle to the axes (§44).

**Summary** `[D]`. One function, `Φ(t) = 2t/(1 + t²)`, connects holes and poles over tangent and cotangent; it is the fold, one octave of time,
the Weierstrass substitution, the spectator weight when evaluated on the points, and the doubled fold-plane angle whose sine's depth is one turn
plus the excess. The glued wave of §70 is its level-`n` shadow with corners; one fold later the corners are gone. **Status of `R`** `[T]`: the symbolic
computation of §69 has finished for all four `c ∈ {±1, ±i}`: `G² − 2c·G_f` is never divisible by `4` as a polynomial in `η_i, ξ_i`, so the fold
congruence of §67 is arithmetic (true at the roots of unity), not a polynomial identity, as recorded in §72.

The prize is not proved.

## 74. Why archimedean bounds stop at `√p`: `√p` is a tangent product, the residue of the two charts' cancellation, and the fold at `p` is the sign `(2/p)` `[P]` classical / `[T]` harness `o026ho` / `[D]`

**The question.** Every archimedean route met by the campaign stops at the square root: the `√p` threshold of NS1003 §60 (a family of size
`p^{0.498}` has difference radius equal to the Gaussian-heuristic `λ_1` of the prime ideal, so emptiness is marginal there), the Johnson radius
`1 − √ρ` (toolkit §33), the Weil bound. Why, and what does the fold trigonometry of §§62–73 do there?

**Why the square root** `[P]` classical / `[D]`. An archimedean argument sees sizes, and sizes are controlled in `L²` (Parseval, Cauchy–Schwarz,
the arithmetic–geometric mean step of Minkowski); an `L²` argument certifies at best the root mean square, and flat objects sit exactly there.
Gauss sums are flat (`|g(χ)| = √p`, the uncertainty principle at its balance point), so no size argument beats `√p` for a sum over all of `F_p`.
Differences square the count: `M` certificates have about `M²` differences, and a volume or pigeonhole argument can exclude a collision modulo
`p` only while `M² < p`, which is NS1003 §60's threshold. Johnson's `1 − √ρ` is the same Cauchy–Schwarz in coding form.

**`√p` is a tangent product** `[P]` classical / `[T]` (claim 1). With `θ_k = kπ/p`, `k = 1, …, (p − 1)/2`:

`∏ tan θ_k = √p`,  `∏ 2 sin θ_k = √p`,  `∏ 2 cos θ_k = 1`.

The prime sits entirely in the sine and none of it in the cosine: the sines are the chords, whose product over all `k` is `Φ_p(1) = p`, the prime
totally ramified in `Q(ζ_p)`; the cosines are the holes, units at `p` (`Φ_p(−1) = 1`). The Gauss sum is this half chord product up to a unit.

**The two charts cancel to `√p`** `[P]` asymptotics / `[T]` (claim 2). The arc where `|tan| < 1` (the cotangent chart's side of the hole at `π/4`)
contributes `log = −(G/π)p + O(log p)`, `G` Catalan's constant; the arc where `|cot| < 1` contributes `+(G/π)p + O(log p)`; only `½ log p` survives
(`p = 65537`: `−19102.1` and `+19107.7`, net `5.545 = ½ log p`). The glued wave of §70, nearer chart everywhere, removes the cancellation:
`log ∏ W = −(2G/π)p + O(log p)`, exponentially small. *Reading* `[D]`: a size bound sees only the net of the two charts, which the inversion
`t ↦ 1/t` pins at `√p`; the exponentially large structure inside each chart, which the glued wave keeps, is invisible to it.

**The fold at `p` is a sign** `[P]` classical (Gauss's lemma; Eisenstein's trigonometric proof of reciprocity) / `[T]` (claim 3). Doubling
permutes the `p`-th grid up to sign, so the fold has no time at `p` (the frozen snapshot of the budget theorem, technique note §X) and acts on
the tangent product by one sign: `∏ tan(2θ_k)/tan θ_k = (2/p)`, and likewise `(q/p)` for any `q`. For the prize's primes `8 | p − 1`, so the fold's
sign is `+1`.

**At `2` the tangent has no size** `[P]` classical / `[T]` (claim 4). On the `2`-power grid the chords and the holes both carry the prime
(`Φ_{2n}(1) = 2 = Φ_{2n}(−1)`), so `∏_{k odd < n} tan(kπ/2n) = 1`, and the tangent of a chiral point is a `2`-adic unit (§70, claim 3). The
archimedean place sees nothing on the smooth domain; all the information is in the `2`-adic digits.

**Three places, one tangent product** `[D]`. Archimedean: the size `√p`, the net of two exponentially large charts. At `p`: a sign `(2/p)`, the
fold as a permutation. At `2`: a unit with digits, the fold as time. A size argument can only reach the square root; below it one needs the
digits, which only the `2`-adic and `p`-adic places carry. This is why the campaign's archimedean routes all end at `√p` and why the fold
calculus is set at `2`.

The prize is not proved.

## 75. The fold-plane angle doubled: the excess is the 2-adic logarithm of the doubled rotation beyond one turn `[P]` / `[T]` harness `o026hp` / `[D]`

(§74 / `o026ho` is reserved for the peer session.)

**The angle exists after one fold.** The fold-plane angle `φ` of `Z = T + ζ_n D` (certificate and anti-certificate, §54) is defined through the
rotation `ρ = Z/√N(Z)`, which needs the hypotenuse in the base field, the split case of §57. The *doubled* angle needs nothing: `ρ² = Z²/N(Z)` is a
norm-one element of the fold plane for every configuration. This is §73's Weierstrass principle in the fold plane: **the doubled angle is
rational in the slope, so the fold makes the angle exist.**

**Cosine a unit, sine one turn plus the excess** `[P]`/`[T]` (claim 1). `cos 2φ = (T² + dD²)/N(Z)` and `sin 2φ = 2TD/N(Z)`. By the parity law of §66,
`v_K(T)` and `v_K(D)` have opposite parity, so `T²` and `dD²` never tie and `cos 2φ` is a unit; and `v(sin 2φ) = n + exc_T + exc_D` with
`exc_T = v(T) − w̃`, `exc_D = v(D) − w̃` the excesses of the two legs over the tie (one of them zero, the other `4·odd`). So `ρ² ≡ ε` modulo depth
`n + exc` with `ε = −1` when the certificate is the deep leg and `+1` when the anti-certificate is: **the doubled rotation sits at the pole of the
cotangent (`2φ ≈ π`) exactly when the certificate has an excess**, which is §62's "an accident at one rung is the pole at the next" made
quantitative. Under further octaves the sine gains exactly one turn per doubling while the cosine stays a unit, `v(sin 2^jφ) = (j − 1)n + v(sin 2φ)`
(checked for `j = 2, 3`): the fold-plane angle flows to the axis, one turn per octave, from the initial depth `n + exc`.

**The 2-adic angle** `[P]`/`[T]` (claim 2). Since `v(ερ² − 1) ≥ n > n/2`, the 2-adic logarithm converges, and norm one forces trace zero, so
`Θ := log_L(ερ²)` lies in the odd channel `ζ_n·K` and

`v(Θ) = v(sin 2φ) = n + exc_T + exc_D`.

**The excess over the tie is the depth of the 2-adic angle of the doubled rotation beyond one turn**, for every configuration, with no square-class
condition. Checked with exact rational arithmetic (log series to `13` terms; the even channel of the log vanishes to the truncation depth) on
five- and seven-point configurations at levels `32` and `64`. In the split case this recovers §57 (`excess = v(sin ρ)`); in the ramified case it is
the statement that `ρ` has no angle but `ρ²` does, and its angle is `2φ` with `v = n + 2(δ − 1)`, the defect of §65 read as an angle.

**The fold-plane angle is never at a hole** `[P]` (claim 3). The glued wave of §70 applied to the fold-plane angle, `W(φ) =` (deeper leg)/(shallower
leg), has depth `|v(T) − v(D)| = 4·odd ≥ 4`: by the parity law the two legs are on opposite rungs of the parity ladder, so the angle is never
within a click of the gluing circle `|tan φ| = 1`. An accident is `W(φ)` deep in the *cotangent* chart; the parity law says it starts at least one
`K`-digit into that chart.

**What the trigonometric route now says about the missing theorem** `[D]`. The bound to prove is `v(Θ) ≤ 2n + c` for the 2-adic angle of the
doubled rotation `−Z²/N(Z)` (tie case, `c` the constant): *the doubled Pell rotation never comes within `n + c` of `−1`.* Equivalently, by one
more fold, `ρ⁴ = Z⁴/N(Z)²` never comes within `2n + c` of `+1`. This is a statement about one norm-one element of the fold plane built from
the configuration by two folds, and it is where the committee descent (§58), the square-class tree (§65) and the Witt congruence of the tower
(toolkit §42) all meet: the depth of a 2-adic logarithm is additive under products, and `Z` is built multiplicatively from the two Pell vectors,
so the angle `Θ` is the sum of the angles of `q̃_2` and `σq_1` relative to the quarter turn `ζ_n`. The trigonometric route ends in the angle
addition formula of the fold plane: **the certificate's excess is the failure of two Pell angles to cancel**, and the committee expansion says each
Pell angle is a sum over committees. That is the form in which the descent bound should be attacked next.

The prize is not proved.

## 76. Do tangent and cotangent converge, and what do they do to digits and carries? `[P]` classical / `[T]` harness `o026hq` / `[D]`

**Convergence** `[P]`/`[T]` (claim 1). The tangent coefficients have `v_2(t_m) = v_2(C(2m, m)) − 1`: **one turn per carry in the binary addition
`m + m`, beyond the first** (Kummer). They are units exactly at `m = 2^j`, so `tan x = Σ t_m x^{2m−1}` and `cot x = 1/x − Σ c_m x^{2m−1}` (same
valuations) converge exactly for `v(x) > 0` and diverge at every unit: the terms `t_{2^j}x^{2^{j+1}−1}` do not tend to zero there. 2-adically the
"poles" of the tangent are not isolated points but the whole unit circle, the fold sum `x + x³ + x⁷ + ⋯` (§68) being the obstruction. So the
tangent and cotangent of a *chiral angle* or *slope* (units, §72) do not converge, while the tangent of the *doubled fold-plane angle* (depth
`≥ n`, §75) converges with room to spare: **the fold is what brings the angle inside the disc of convergence.**

**The operation on digits** `[P]`. The angle is a 2-adic number; the fold doubles it, which 2-adically is a *shift* of its digits with no carry
(archimedean the wrap modulo `2π` drops the top digit, §56). On the slope the same shift is the Möbius map `t ↦ 2t/(1 − t²)`, Newton's step for
`z² + 1` (§50), and the *addition* of angles is the Möbius law `(a + b)/(1 − ab)` whose denominator is the carry: the sum overflows the quadrant
exactly when `ab ≈ 1`, the pole crossing. The cotangent's fold series (§62) writes the angle's bits into its turn-digits, bit-reversed, as signs
`±1`, a signed-binary expansion that converts to binary without carries (`Σ(1 − 2b_j)2^j = 2^M − 1 − 2·rev`). So tangent and cotangent transport
the digit arithmetic of angles to the slope: shift for the fold, Möbius for addition, with the pole as the carry.

**The squaring carry is displaced by exactly one turn** `[P]`/`[T]` (claim 2). In `K = Q_2(ζ_{n/2})`, for a unit `a` and `u = 1 + π^j a`,
`u² = 1 + π^{2j}a² + 2π^j a`, so `v_K(u² − 1) = min(2j, e + j)`: Frobenius shifts the digit from `j` to `2j`, and the cross term `2π^ja` is the carry, at
`e + j`, one turn down. The shifted digit and the carry meet at `j = e`, which is the boundary of the square-class dichotomy (§§65, 66, 71) and the
reason Hensel's bound is `2e`. **In the fold calculus a carry is a displacement by one turn**, and every "one turn plus a constant" in this
programme is a carry reaching one rung down.

**The certificate's digit operation: subtraction of two angles** `[P]`/`[T]` (claims 3, 4). Every Pell vector `q = A + ζ_nB` has **equal channel
depths** `v(A) = v(B)` (all `2816` configurations at level `32`, samples at `64`) and cancels between its channels by exactly `2` at level `32`
(`v(q) = v(A) + 2`): the Pell vector sits on the diagonal of the fold plane, its own hole, one tick-pair from the gluing circle. Hence
`u = q/σq − 1 = 2ζ_nB/σq` has depth `n − 2 < n`, the logarithm's leading term is `u²/2`, and the doubled Pell angle `Θ(q) = log(εq/σq)` has depth
`2(n − 2) − n = n − 4`. Now `Z/σZ = −(q̃_2/σq̃_2)(σq_1/q_1)`, logarithms add and torsion has logarithm zero, so

`Θ(Z) = Θ(q̃_2) − Θ(q_1)`, and by §75: `n + excess = v(Θ(q̃_2) − Θ(q_1))`.

**The excess over the tie is the number of digits beyond the first turn in which the two Pell angles agree.** Each angle is `n − 4` deep; the
certificate reads their difference; the carry of the certificate is the cancellation of the equal leading digits of two 2-adic angles. This is the
mirror relation of §33 (equal channel gaps, equal leading digits) stated as angle subtraction, and the missing theorem in this language is:
*two Pell angles, each built as a sum over committees (§58), cannot agree beyond `2n + c` digits.* The committee expansion makes each angle a
sum of five-point angles with spectator weights; the tier law (§58) is the parity of that sum; and the carries of the committee descent are
the carries of adding 2-adic angles, one turn per carry, exactly as in the tangent numbers.

The prize is not proved.

## 77. "Two Pell angles cannot agree beyond `2n + c` digits": what is proved, what the global norms say, and where the open half lives `[P]` / `[T]` harness `o026hr` / `[D]`

**The statement.** By §76, `n + excess = v(Θ(q̃_2) − Θ(q_1))`, so the missing theorem over the tie reads: *the two Pell angles agree in at most
`2n + c` digits.* (Over the energy floor the prize needs more, `w̃ + excess ≤ 4N + E_min + c`; this section is about the tie form.)

**The proved half** `[P]` (§§65, 66, peer §71). If the norm product `M̃` is not a 2-adic square, the quadratic defect gives
`excess = 2(δ − 1) ≤ n − 12`, so **the angles agree in at most `2n − 12` digits.** The unramified class never occurs (parity), the boundary
`m = e − 1` is square (peer's boundary lemma). So the theorem holds, with `c = −12`, exactly when `K(√M̃)/K` is ramified.

**The open half, and what it is globally** `[T]` (claim 5). In the split case `y = √M̃` exists 2-adically, and the certificate satisfies
`T² = −d(M̃ − D²) = −d·(y − D)(y + D)`, so the excess is how well the anti-certificate approximates the root: `v(y − D) + v(y + D) = 2w̃ + 2·excess`,
and since `(y − D) − (y + D) = −2D`, the deeper of the two reaches `w̃ + 2·excess − n`. Is `y` in the number field? **Essentially never**: when `M̃` is a
2-adic square it is a quadratic non-residue at some degree-one prime of `F = Q(ζ_{n/2})` in `1024/1024` cases at level `32` and `37/38` at `64`. So
`y` generates a quadratic extension `F(y)/F` that *splits* at `2`, and

`T² = −d·N_{F(y)/F}(D − y)`:

**the certificate squared is a global relative norm**, its 2-adic depth the sum of the depths of `D − y` at the two primes above `2` of `F(y)`. The
open half is therefore: *how well can the element `D` of `F` approximate, at one 2-adic place, the root of a global non-square?* Liouville's bound
for this (effective, degree `2`) is the product formula, i.e. the archimedean budget, and is far too weak; the energy-shaped bound needs the
2-adic structure of `D` and `y`, not their size.

**Exact norms: the certificate is not controlled by its size** `[T]` (claims 1–4). `Norm_{Q(ζ_{2n})/Q}(G) = ±2^{v(G)}·(odd)`, computed as the product of
the Galois conjugates on all `2816` configurations at level `32`. The odd part is `1`, i.e. the certificate is a **2-unit** and `G/(2·Vand(η))` a
global unit, in `752` of the `1792` five-point cases (`42%`) and `48` of the `1024` seven-point cases; at level `64`, `14` of `60` five-point samples (`23%`,
decreasing with the level as small-norm prime ideals multiply). The odd primes that occur are `3, 7, 23` and primes `≡ ±1 mod 16`, those of
small residue degree in `Q(ζ_{64})`, each with exponent a multiple of `2f` and usually exactly `2f`: **one prime ideal of `Q(ζ_n)` to the first power;
accidents at odd primes are simple**, and they are the rule, not the exception. The product formula then reads

`log_2 ∏_σ |σG| = v(G) + Σ_𝔭 v_𝔭(G)·log_2 N(𝔭)`:

**the 2-adic depth is the archimedean size minus the odd accidents.** With `223⁸ ≈ 2^{62}` dividing a level-`32` seven-point certificate of depth
`140 = floor + 16`, the archimedean product is `2^{202}`, far above `2^{floor + c}`: **no bound of the form `∏|σG| ≤ 2^{floor + c}` can hold, the prize
bound is not an archimedean statement, and the budget theorem (toolkit §29) is exactly this identity with the odd accidents dropped.** The
2-adic excess is what is left of the size after the other primes have taken their accidents; Cauchy's template (§67) can supply the identity
but not the squeeze, as §41 said. When the certificate happens to be a 2-unit the depth *is* the size, and the five-point lemma in those cases
is the archimedean evaluation `∏_σ |σG_5| = 2^{20 + n + E}`.

**Status** `[D]`. The theorem is proved for the ramified class and open for the split class. In the split class it is one of three equivalent
statements: the sine of the rotation `Z/√M̃` is at most `n + c` deep (§57); the 2-adic angle of the doubled rotation is at most `2n + c` deep
(§75); the anti-certificate approximates the 2-adic root of a global non-square to relative depth at most `n + c` beyond the tie (this section).
The input that is missing is a 2-adic statement about the configuration, not a global one: by §58 the two Pell angles are sums over
committees, and by §76 the carry of their subtraction is one turn per agreeing digit pair; the bound is the statement that the committee
sums of two different symmetric forms (the pair form and the four-set form, §61) cannot share more than one turn of digits beyond the first
unless the configuration is primitive at that level, where the lift decides (§67).

The prize is not proved.

## 78. The glue as projective completion, `(y − D)(y + D)` as divisibility, the odd/even split of tangent and cotangent, and where the chiral points sit `[P]` / `[T]` harness `o026hs` / `[D]`

**The glue is the projective line, and the budget is its line at infinity** `[D]`. Gluing tangent and cotangent by `t ↦ 1/t` (§70) completes
the slope line to the circle `P¹`: the pole of one chart is an ordinary point of the other. In the smooth domain (infinite level) the two Pell
angles of §76 are two "lines" that never meet: their difference `Θ(q̃_2) − Θ(q_1)` is a 2-adic number of finite depth `n + excess` (level
independence, §67 and the peer's §42 census), and by the parity law (§66) the two legs of the right triangle are never equal in depth, so the
certificate and the anti-certificate are parallels in the strict sense, at every level. **The prize parameters truncate the digits at the
budget**: two angles agreeing in more digits than the budget are indistinguishable there, the parallels "meet at infinity" of the prize's affine
chart, and that meeting is an accident. So yes: parallels stay parallel in the smooth domain and meet in the prize parameters, the budget
being the line at infinity, and the fold series of §62 is the rung-by-rung completion from the chart to the projective closure.

**`(y − D)(y + D)` is divisibility, at every prime** `[P]`. `T²/(−d) = D² − M̃ = (D − y)(D + y)` is the value of the polynomial `x² − M̃` at `x = D`. At
the prime above `2` in the split extension `F(y)/F` (§77) the two factors are the two primes `𝔓, 𝔓'`, and the excess is the exponent of `𝔓` in
the ideal `(D − y)`. At an odd prime `𝔭` of `F`, `𝔭 | T` iff `D² ≡ M̃ (mod 𝔭)`: **an accident at an odd prime is the anti-certificate being a square root
of the norm product modulo that prime**, and the deep accident at `2` is the anti-certificate being a square root of the norm product to many
2-adic digits. One polynomial, `x² − M̃`, evaluated at `D`, read at every place: that is what the certificate is globally, and §77's product
formula is its factorisation into places.

**Tangent and cotangent split around odds and evens** `[P]`/`[T]` (claim 1). The quarter turn multiplies the harmonic `sin 2kθ` by `(−1)^k`, so it
splits every function of period `π` into a part with frequencies `0 mod 4` (even `k`) and a part with frequencies `2 mod 4` (odd `k`, the
certificate's class, §25). For the cotangent the two parts are classical and exact:

`cot θ = cot 2θ + csc 2θ`, `tan θ = csc 2θ − cot 2θ`,

i.e. `(cot θ − cot(θ + π/2))/2 = csc 2θ` and `(cot θ + cot(θ + π/2))/2 = cot 2θ`. **The even part of the cotangent is the cotangent of the fold, and
the odd part is the cosecant of the fold, the reciprocal of the spectator weight `2 sin 2θ` (§58).** Tangent and cotangent are the same two parts
with opposite sign on the odd one; the glued wave `W` of §70 is `cot 2θ ± csc 2θ` with the sign chosen by the chart, and the Weierstrass map
`sin 2θ = 1/csc 2θ` (§73) is the reciprocal of the odd part. So the certificate's frequency class is the class of the cosecant of the doubled
angle: the certificate is "a cosecant", a reciprocal spectator weight, which is why spectators enter the committee expansion through
`2 sin 2θ` and why the certificate's depth is measured against theirs. 2-adically, for a chiral point `v(2 sin 2θ_k) = 4`, so the odd part
`csc 2θ_k = 2/(2 sin 2θ_k)` is one turn minus four ticks deep and `cot θ_k = cot 2θ_k + (n − 4 deep)` `[T]` (claim 2): **the cotangent of a chiral point
is the cotangent of its fold, to one turn minus the spectator weight.** This is the first step of the fold series (§62) with the remainder named.

**What the plot says** `[T]` (claim 3). On the chiral orbit of level `16` the glued wave takes the values `±tan(π/16)` and `±tan(3π/16)`, each twice,
the two points of a value a quarter turn apart (`W(θ + π/2) = −W(θ)`): the configuration's values are the apotomes of the next rung (§68), and the
quarter-turn pairs ("couples", `Δ = n/2`) are the pairs with opposite `W`. `W` is monotone on each tooth, so it orders the points of a tooth;
the holes, where the teeth meet, are never occupied (`k` odd, `n/4` even), and the corners at the holes are the archimedean shadow of the fold,
removed by one doubling (§73).

**Where the chiral points sit on the fold trigonometry, and the energy orbits** `[P]`/`[T]` (claim 4). 2-adically every chiral point is one click
from the holes (§72) and one turn minus two ticks from the light cone (§73); archimedean they are the odd multiples of `π/n`, spread over the
teeth. Under time (the fold) a point moves `θ ↦ 2θ` along its orbit, reaching a hole at the second-last rung and the axis at the last. A *pair*
with frequency difference `Δ` and energy `E = 2^{v_2(Δ)}` becomes a quarter-turn couple **exactly at level `2E`**, after `log_2(n/2E)` folds: **the
energy of a pair is half the level at which it collides**, its time-to-collision read backwards, and high energy means early collision (the pair
is 2-adically close). The cheapest committee is the five points that stay apart the longest, and `E_min` is the latest collision among all
committees: the energy orbits are the doubling orbits of the points, and the floor `4N + n + E_min` is the certificate reading the latest
collision of the configuration. The excess is what happens before that collision: a carry per turn of agreement between the two Pell
angles (§76).

The prize is not proved.

## 79. The tier decomposition: tiers interact only at ties, so the tier law bounds the excess away from ties `[T]` harness `o026ht` / `[P]` given the data / `[D]` / `[C]`

**The idea tested.** In second-harmonic generation the fold is frequency doubling, and a periodically poled crystal flips the sign of the
nonlinearity every coherence length so that the harmonic grows instead of converting back. §71's chirality flips digit by digit, and the
Galois-time measurements (toolkit §42, scratch) showed the excess doubling plus a frozen offset of `8`. The guess: each even tier of the
committee expansion (§58) cancels by exactly one coherence length, `8` level units, and no more. Tested on the expansion itself: for a tier at
energy `E` with `c` committees, `d_E = v(Σ_{S in tier} t_S) − (4N + n + E)` is the tier's own cancellation (`E′ = E − E_min`).

**What the data say** `[T]` (`o026ht`; scratch run of `1000` configurations at levels `32`, `64` (`N = 7, 9`) and `128`, the expansion valid to the
certificate's depth in every case).
1. *Odd tiers never cancel*: `d_E = 0` whenever `c` is odd (`1740/1740`), the residue field `F_2` (§58's parity law).
2. *Even tiers cancel by a multiple of `8`, but not by one step*: `d_E ∈ {8, 16, …, 200}`. `8` is the quantum, the coherence length, not the
   step; tiers with `c ≡ 2 mod 4` mostly stop at `8–40`, tiers with `c ≡ 0 mod 4` go further. The strict guess is false.
3. *Tiers interact only at ties*: whenever `min_E (E′ + d_E)` is attained by one tier, the excess equals it (`992/992`). Inside a tier,
   back-conversion can run many coherence lengths; between tiers, interference happens only at exact phase matching.
4. *Hence the tier law is an upper bound away from ties*: the first odd tier does not cancel, so `excess ≤ E′_odd`, the energy gap to the first
   tier with an odd number of committees (no violation in `992`; vacuous for the nine-point configurations whose `126` committees fall into even
   tiers only). This is the direction the core statement needs, and `E′_odd` is pure combinatorics of the dyadic tree of the configuration.
5. *Ties are the only exceptions*: `8` of the `400` seven-point configurations at level `64` (none elsewhere in the run). The cheapest tier's
   residue meets another tier sum at the same depth, they cancel, and the excess lies strictly deeper: at the next tier sum, or one quantum
   below the tie. Named: `(21, 45, 61, 69, 77, 97, 101)`, tie at `32`, excess `48`; `(29, 49, 69, 73, 77, 109, 125)`, tie at `64`, excess `72`.
   Their rate is consistent with the rate at which the tier law was exceeded in the earlier scratch census (`1–81` per `1500`), which is
   not checked configuration by configuration.
6. *Birth-level transients sit on ties*: all `20` transients of the birth-level-`64` scan (toolkit §42 correction; seven points, `E_min = 88`)
   have a tie between tier sums at levels `64` and `128`; the `40` non-transient `E_min = 88` configurations have none; a tie does not force a
   transient (`18` of `20` sampled configurations with stable excess `72` tie). The largest rise is `+48` in the tie excess (`52 → 100`), below one
   turn of the birth level.

**What this does to the missing theorem** `[D]`/`[C]`. The even-tier descent (D) of the technique note §XVI splits into two statements:
(a) *the gap*: `E′_odd ≤ n + c` for every admissible configuration, a combinatorial statement about the dyadic tree, decidable without
certificates; (b) *ties do not stack*: when tier sums tie, the cancellation moves the depth by a bounded number of quanta before a unique
minimum takes over. With level independence away from the birth level (toolkit §42 and its correction) the proof shape proposed with the
parallel lane reads: the excess is set at birth or one level above, by the tier law when there is no tie and by one further tie otherwise,
and the bound reduces to (a) and (b). Note that the descent inside a tier is *not* bounded by one turn (`d_E` reaches `200` at level `128`); only
the final excess is, because a deep intra-tier cancellation is overtaken by a shallower tier sum.

**Caveat.** The committee expansion is certified only to more than one turn below the floor (§58); every configuration here lies inside that
range, but an excess beyond `n + 32` would need the remainder.

**Correction** `[X]` (same day, `o026ht` claim 7). Retracted: the reduction "(a) the gap: `E′_odd ≤ n + c`". Reason: the gap to the first odd
tier is not one turn plus a constant. `(33, 77, 81, 129, 193, 197, 225)`, born at level `128`, has `E′_odd = 224` (`1.75` turns) and excess `96`;
`(29, 33, 77, 157, 185, 349, 477)`, born at `256`, has `E′_odd = 448` and excess `128`; a scratch search over energies alone gives largest gaps
`224` at level `128` and `480` (`1.88` turns) at `256`, while the census excesses stay near one turn. In these extremes the excess is set by an
*even* tier sum: a two-committee tier at `E′ = 32` or `64` cancelling by `64`, and the cheapest tier (four committees) cancelling by about one turn.
So the tier law is a valid bound away from ties but too weak, and (a) must be restated `[C]`: *some tier, even or odd, has `E′ + d_E ≤ n + c`*.
For a two-committee tier, `d_E` is the depth of `1 + t_S′/t_S`, how close the ratio of two committee terms is to `−1`: the two-committee
cancellation of technique note §XVI, now the place where the bound has to be proved.

The prize is not proved.

## 80. Digit, sign and carry as linear algebra: four substitution matrices, and how they fold `[P]` / `[T]` harness `o026hu` / `[D]`

(§79 / `o026ht` is the peer session's tier decomposition.)

**One idea: everything is a substitution in the uniformiser.** Write elements in the digit basis `u = ζ − 1`, `f = Σ g_j u^j`. The four operations
of the calculus are substitutions `u ↦ p(u)`, and a substitution acts on digit vectors by a matrix whose entries are binomial coefficients
times powers of the shift:

| operation | substitution | matrix in the digit basis |
|---|---|---|
| digit (change of basis) | `ζ = 1 + u` | `B[e][j] = C(e, j)` (Pascal) |
| sign (half turn one rung down, §30) | `u ↦ −2 − u` | `S[j][m] = (−1)^j C(j, m) 2^{j−m}`, `m ≤ j` |
| quarter turn (`ζ ↦ iζ`) | `u ↦ iu + (i − 1)` | `T[j][m] = C(j, m) i^m (i − 1)^{j−m}` |
| fold (`x ↦ x²`) | `u ↦ u² + 2u` | `F[j][j+m] = C(j, m) 2^{j−m}`, `0 ≤ m ≤ j` |

`[P]`/`[T]` (claim 1, exact). `T² = S`, `S² = I`, `T⁴ = I`, and the substitutions compose: the quarter turn followed by the fold is the half turn of the
lower level in the lower digit, `(iu + i − 1)² + 2(iu + i − 1) = −2 − (u² + 2u)` exactly. **The fold intertwines the turns one rung apart**, which
is the statement that the half turn of level `n` is the quarter turn of level `2n` (§25), now as matrices.

**The carry is the same matrix for the sign and for the fold, read in opposite directions** `[P]`/`[T]` (claim 2). Split each matrix into its
"pure" part and its carry: `S = diag((−1)^j) + 2·C_S` with `C_S[j][m] = (−1)^j C(j, m) 2^{j−m−1}` for `m < j`, and `F = Frob + 2·C_F` with `Frob: j ↦ 2j`
and `C_F[j][j+m] = C(j, m) 2^{j−m−1}` for `m < j`. The two carry matrices are **the same Pascal-with-2-powers matrix**: the sign's carries run *down*
the digits (from `j` to `m < j`, because its shift is `−2`, a turn), the fold's carries run *up* (from `j` to `j + m < 2j`, because its shift is `2u`, a turn
times a digit). A carry over a displacement `d` costs `2^d`, one turn per unit (§76): the "universal Pascal injections `2^{j−m}C(j, m)`" of the
staircase theorem (§32) are the carry matrix of the sign, and the Witt congruence of the certificate tower (toolkit §42) is the statement that the
certificate's digit vector commutes with `F` up to the carry matrix `C_F`.

**Modulo one turn** `[P]`/`[T]` (claim 3). `S ≡ I`: the sign is invisible within a turn. `F ≡ Frob`: the fold is exactly Frobenius, the doubling of digit
positions, with no carry. `T ≢ I`: the quarter turn's shift `i − 1` has norm `2`, it is a click, so the quarter turn is visible at half a turn. This is
§72's hierarchy (click for `i`, turn for `−1`) as a statement about matrices, and it is why the certificate, a `τ`-odd object, lives at the click and
has its sign at the turn.

**How the digit matrix folds** `[P]` classical (Lucas) / `[T]` (claim 4). Modulo `2` Pascal is the Sierpinski matrix, and the Sierpinski matrix of
`2^k` digits is the `k`-fold Kronecker product of the `2 × 2` fold block `[[1, 0], [1, 1]]`: **the digit matrix folds as a tensor power of one butterfly**,
the radix-2 structure of §§21, 45, and the DFT is the chord Vandermonde times this. The trace operator of the digit-fold theorem (§30),
`(I + S)/2`, is modulo `2` the *pairing matrix* `u^j ↦ u^j` for even `j` and `u^j ↦ u^{j−1}` for odd `j`: the fold pairs each odd digit onto its even
partner, and the first broken pair is the depth (§30).

**Reading** `[D]`. The three matrices the question names are one object. The digit matrix is Pascal; the sign matrix is Pascal with a turn in
its shift; the carry matrix is Pascal with the turn's powers pushed one place; the fold is Pascal with the shift `2u`. They fold together because
substitutions compose: fold of a sign is the sign of the fold, one rung down. The carries are where the arithmetic of the configuration enters:
modulo one turn the sign is trivial and the fold is Frobenius, so the whole content of an accident is in the carry matrices, Pascal with
powers of `2`, acting on the digit vector of the certificate. Bounding the excess is bounding how many times the carry matrix can be applied
before a digit survives, and the tier law (§§58, 79) is the first application.

The prize is not proved.

## 81. Periodicities of digit, sign and carry: octaves, depth, and how things wrap `[P]` / `[T]` harness `o026hv` / `[D]`

**Three periodicities, one rule.** The operations of §80 are periodic in three different senses, and in each case *period times depth is the
full circle `2n`*.

- **The digit axis is a helix of period `n`.** `u = ζ − 1` satisfies `u^n = −2·(unit)` `[P]`/`[T]` (claim 1): `n` digits deeper is exactly one turn. So
  the digit position wraps modulo `n` with pitch one factor of `2`, the helix of §22: the digit octave is `n` ticks, depth beyond `n` is read as "one
  turn plus the same digits again", and at the prize `n` digits is the budget (§72).
- **The turns.** The `2^a`-th turn `ζ_{2^a}` has period `2^a` as an operation and its shift `ζ_{2^a} − 1` (the carry of the substitution
  `u ↦ ζ_{2^a}u + (ζ_{2^a} − 1)`, §80) has depth `2n/2^a` `[P]`/`[T]` (claim 2): the sign (period `2`) at a turn, the quarter turn (period `4`) at a click,
  the eighth turn (period `8`) at a quarter click, down to the generator `ζ_{2n}` (period `2n`) at one tick. **Period × depth = `2n` for every turn**: a
  symmetry that repeats fast has a shallow shift and one that repeats slowly has a deep one; the sign, the slowest, is the deepest, which is why
  it is the last thing the prize budget can see (§72) and the first thing the fold calculus loses (modulo one turn `S ≡ I`, §80).
- **The carries follow the ruler.** In the carry matrix `C_S[j][m] = (−1)^j C(j, m)2^{j−m−1}` the adjacent carry `j → j − 1` has coefficient `±j`, so it
  costs `v_2(j)` turns `[P]`/`[T]` (claim 3): nothing at odd positions, `a` turns at `j = 2^a·odd`. The carry cost along the digit axis is the **ruler
  sequence** `0, 1, 0, 2, 0, 1, 0, 3, …`, periodic in every octave: a carry crossing a digit position that is a multiple of `2^a` pays `a` turns. A chain
  of adjacent carries from digit `j` down to `0` costs `v_2(j!) = j − s_2(j)` turns, the depth of `1/j!`: **the exponential diverges 2-adically because
  carrying a digit all the way down costs the factorial** (toolkit §42), while the Artin–Hasse exponential carries only along octaves, `x^{2^j}/2^j`,
  paying `j` turns for the `j`-th octave. The direct carry `j → 0` costs `j − 1` turns, far more than the chain: carries propagate digit by digit, and
  the ruler is their price list. The relation `S² = I` forces `C_S² = −(DC_S + C_SD)/2`: a double carry is minus the average of the carry's two
  sign-twists, so iterated carries alternate with the sign rather than compounding freely.

**How the fold wraps the family** `[P]`/`[T]` (claim 4). Every odd point `x = ζ^k` satisfies `x^{2^M} = −1` and `x^{2^{M+1}} = 1` (`n = 2^M`): **the fold has
period `M + 1 = log_2(2n)` on the family**, with every point at the pole `−1` one step before the end. Along the way a point visits a hole, an
eighth root of unity, exactly once, at fold `M − 2`, and **chirality decides which antipodal pair of holes**: `k ≡ 1 mod 4` lands on `±ζ_8`, `k ≡ 3 mod 4`
on `±ζ_8³`. The fold's period is the horizon, the number of octaves between a tick and a full circle, `7` for conductor `256`. So the three
periodicities are three ways of counting the same circle: in digits (`n` per turn), in turns (`2^a` per `2n/2^a`), in octaves (`log_2 2n` folds per
circuit), and the two chiralities are the two halves of the hole square (§42) that the orbits pass through.

**How deep things go** `[D]`. A quantity built from the configuration carries its digits in the helix; applying the sign costs nothing within a
turn and a ruler carry beyond; applying the fold doubles every digit position (Frobenius) and adds ruler carries upward. The depth of the
certificate is the floor (read by the latest collision, §78) plus the carries that survive: a carry over displacement `d` costs `2^d` (§80), so the
cheapest carries are adjacent ones at odd positions, free, and the expensive ones cross octave boundaries. The data of §§59, 79 say the
survivor is always one of the tier sums, a multiple of `8` deep: two K-digits, one adjacent carry across a position `≡ 2 mod 4`, the first
non-free step of the ruler. The excess, in this picture, is the ruler cost of the carry chain that the tie structure forces, and the open
bound is that the chain cannot cross more than one octave boundary of depth `n` plus a constant.

The prize is not proved.

## 82. One operation at every period, and the carry chain crossing one octave boundary `[P]` / `[T]` harness `o026hw` / `[D]`

**It is one operation.** Every turn of §§80–81 is multiplication of `ζ` by a root of unity, `u ↦ a(u + 1) − 1`, and the fold is `ζ ↦ ζ²`. The
period is the order of `a`, the depth is `v(a − 1)`, and the fold squares `a`, halving every period: **the fold moves every turn down one octave**,
and the carries are what the single operation looks like once `ζ` is written in digits. The digit helix (`u^n = −2·unit`), the turns
(`period × depth = 2n`), and the ruler of carries (`v_2(j)`) are the same multiplication read in digits, in turns, and in positions.

**The octave boundary is the wrap of the digit helix.** By Theorem C, `v(G) = n·content + order` with `order < n`, and the floor `4N + n + E_min`
splits the same way, so

`excess = n·(content excess) + (order excess)`, order excess in `(−n, n)`.

The content excess counts the wraps of the digit helix the carry chain survives, the octave boundaries crossed; the order excess is where
the chain breaks inside the current turn. **"The carry chain crosses at most one octave boundary" means content excess `≤ 1`** `[T]` (claim 1): at
level `128` (`1000` seven-point samples) the content excess is `0` or `1`, and whenever it is `1` the order excess is at most `8`, so the total
excess is at most `n + 8` there; at level `64`, over all `11440` seven-point class sets (one lift), the content excess is `0` for `9776`, `1` for `1656`
and `2` for `8`, the eight being the deep tail of total excess `80` to `112`, all containing a quarter-turn couple, while every one of the `1024`
couple-free sets has content excess `0` (the collision direction, §§67, 78). So the chain crosses the boundary twice only in the collision
direction at small levels, once at the prize's horizon, and the constant of the bound is an order excess, read inside the second turn.

**The gap to the first odd tier is not the bound** `[T]` (claim 2). The tier law (§§58, 79) says the excess is at most the energy gap from the
cheapest tier to the first tier with an odd committee count, whenever no two tier sums tie. That gap is a function of the dyadic tree alone,
with no certificates, and it is large: maximum `96 = n + 32` at level `64` (all class sets), at least `200 = n + 72` at level `128` (`20000` samples), and
`448 = n + 192` at `256` (scratch), while for nine points some class sets have *no* odd tier at all (`80` of `11440` at level `64`). The census
maximum of the excess at conductor `256` is `144`. So the parity structure alone does not bound the excess: when the gap to the odd tier is large,
the excess is realised by an even tier whose own cancellation `d_E` is small, through the peer's rule `excess = min over tiers of (E − E_min + d_E)`.
**The open bound is a bound on the own cancellation of even tier sums**, not on the tree: `min_E (E − E_min + d_E) ≤ n + c`. Odd tiers give `d_E = 0`
and hence the gap; the deep configurations are those where the first odd tier is far and every nearer even tier cancels deeply.

**Reading** `[D]`. The carry chain of §81 crosses the octave boundary when every coefficient of the certificate above the floor's content is
even, i.e. when the mod-`2` patterns of all the surviving committee terms cancel; it crosses a second boundary only if the mod-`4` patterns
cancel as well. The parity law is the first statement (an odd number of equal patterns cannot cancel); the second is about the Pascal carries of
§80 acting on the committee terms' second digits, which are configuration-dependent and not universal, and that is where the one-digit `−1` of
the fold plane (§65) and the tie structure (§79) must do the work. The ruler of §81 says a second crossing costs a carry across the position `n`,
the deepest step of the ruler, which is why it is rare and why it is confined to the collision direction.

The prize is not proved.

## 83. The glued wave and its reciprocal: the overlap band, the zone between, where accidents fall, and the symmetry of the square `[P]` / `[T]` harness `o026hx` / `[D]`

Figure: `notes/figures/fold_wave_inverse_20261010.png`.

**The two zones of the plot.** The glued wave `W` of §70 is the *nearer chart*: tangent where `|tan| ≤ 1`, cotangent where `|cot| ≤ 1`. It lives in
the band `|y| ≤ 1`. **The overlap zone is that band**: on each tooth exactly one of the two charts is drawn, the two charts meeting at the corners
`y = ±1`, the holes `±π/4, ±3π/4`, where they are glued. **The zone in between the teeth, `|y| > 1`, is the other chart**: the *farther* chart
`V = cot` where `|tan| ≤ 1` and `tan` where `|cot| ≤ 1`, and it is exactly the reciprocal, `V = 1/W` `[P]`/`[T]` (claim 1). So "the inverse of the
graph" is the gluing map itself, `t ↦ 1/t`, applied pointwise: `W` and `V` are the same slope read in the two charts, `W` inside the band, `V` outside,
touching at the corners and running to the poles at the axes `0, ±π/2, π`. Plotted together they tile the plane: the band and its complement
are the two charts of `P¹` laid side by side, the corners the gluing circle `|t| = 1`.

**The symmetry.** Both `W` and `V` are odd, antiperiodic under the quarter turn (`f(θ + π/2) = −f(θ)`), and symmetric about `π/4` (`f(π/2 − θ) = f(θ)`):
the symmetry group of the plot is the **dihedral group of the square whose vertices are the holes**, the eighth roots of unity of the hole square
(§42), with the axes as the midpoints of its sides. The reflection `θ ↦ π/2 − θ` swaps tangent and cotangent (complementary angles), the
quarter turn swaps them with a sign, and `W ↦ V = 1/W` is the reflection of the slope sphere in its equator. The interesting symmetry is that
these three are the same: **complement of the angle, quarter turn, and inversion of the slope all exchange the two charts**, and the glued
graph is the orbit of one tooth under the square's symmetries.

**Where accidents fall** `[T]` (claims 2, 3). For the fold-plane angle `φ` (`tan φ = D/T`, §54) the nearer chart is `W(φ) = (deeper leg)/(shallower leg)`,
of depth `|v(T) − v(D)| = 4·odd ≥ 4` by the parity law (§66). So `φ` **never sits at a corner** (the holes, `|W| = 1` within a click): it is always at
least one `K`-digit into a zero zone. There are two zero zones, and they are the two kinds of accident: at the zeros of the cotangent (the axes
`±π/2`, poles of the tangent) `W = cot φ = T/D` is small, the certificate is the deep leg, **the accident zone**; at the zeros of the tangent (the axes
`0, π`) `W = tan φ = D/T` is small, the anti-certificate is deep, **the anti-accident zone**. At level `64`, `200` random configurations each: five
points always sit on the accident side; seven points `164` on the accident side and `36` on the anti-accident side (the no-tie configurations of
§57). The depth of `W(φ)` *is* the excess of whichever leg is deep, and the quarter turn, which maps `W` to `−W`, carries the accident zone to the
anti-accident zone: **accident and anti-accident are one phenomenon a quarter turn apart**, the exchange of certificate and anti-certificate
(secant and cosecant, §55). The corners, where the two legs would tie, are forbidden to fold-plane angles by parity, and the chiral points of the
circle sit, archimedean, spread along the teeth (green, level `16`) and, 2-adically, one click from the corners (§72): the configuration's points live
near the corners and the configuration's angle lives in the zero zones, which is the whole asymmetry between the circle and the fold plane.

**Reading** `[D]`. The band is the smooth domain's chart of the slope, the complement its inverse chart, the corners the line where the two are
glued and where parity forbids the fold-plane angle to be; the prize's budget is the depth at which a point of a zero zone is distinguishable from
the axis (§78). An accident is the angle approaching the axis along the cotangent's zero, the anti-accident along the tangent's zero, and the
one-digit `−1` of the fold plane (§65) is what keeps the approach, in the ramified class, to less than one turn: the angle may enter the zone,
but the square's symmetry keeps it from reaching the axis.

The prize is not proved.

## 84. The logarithmic chart: Mercator, the Gudermannian, the halved period, and the seamless 2-adic gluing of the accident zones `[P]` classical / `[T]` harness `o026hy` / `[D]`

**What the exp/log shapes are.** Around each zero zone of the plot of §83 the farther chart rises like an exponential and the nearer one bends
like a logarithm. That is the Gudermannian: `log tan(π/4 + t/2) = artanh(sin t) = asinh(tan t)` `[P]`/`[T]` (claim 1), the inverse Gudermannian,
which is the **Mercator projection**. In the logarithmic coordinate `L = log|W| = −log|V|` the holes (`π/4`, the equator of Mercator) go to `0` and
the axes (the poles of the sphere) go to `±∞`; the two charts become the two signs of one quantity, `log W = −log V`, the reflection `L ↦ −L`
being the inversion `t ↦ 1/t`. The nearer chart is `tanh` of the rapidity and the farther chart `coth`: the band `|W| ≤ 1` is the range of `tanh`,
and the corners `±1` are the light cone, at infinite rapidity. So the Euclidean picture (corners at the finite angle `π/4`) and the Minkowski
picture (corners at infinite rapidity) are related by `gd`, which is the exchange of the two holes `±2` of §41 (Euclidean `−2`, Minkowski `+2`).

**The `π`-axis symmetry.** `W` has period `π` and is antiperiodic under the quarter turn. In the log chart the sign disappears, so **the period
halves to `π/2`**: `log|tan|` is odd about every hole, `log|tan(π/4 + t)| = −log|tan(π/4 − t)|`, and the frequency doubles. Halving the period of the
phase is the fold (§73): the logarithmic chart has already folded once. Its Fourier series is `[P]`/`[T]` (claim 2)

`log|tan θ| = −2 Σ_{k odd} cos(2kθ)/k`,

frequencies `2 mod 4`, the certificate's class, with **2-adic unit coefficients `1/k`**, where the glued wave itself had coefficients involving `π`
(§70). The logarithmic chart is the arithmetic chart: it is the one whose Fourier coefficients are 2-integral, and its frequency class is the
certificate's.

**Gluing the accident zones: yes, and 2-adically without a seam** `[P]`/`[T]` (claim 3). In the zero zones one chart goes to `0` and the other to `∞`; the
logarithm glues them into one line, the rapidity, with the hole at `0`. In the fold plane the rapidity *is* the 2-adic angle of §75: with
`ρ = (T + ζ_n D)/√N(Z)` and `x = ζ_n s/c` the fold-plane slope, `(1 + x)/(1 − x) = ρ²`, so

`Θ = log(ερ²) = 2·artanh(T/(ζ_n D))` in the accident zone and `2·artanh(ζ_n D/T)` in the anti-accident zone,

exactly, on five- and seven-point configurations at level `32`. Archimedean, `artanh x` and `artanh(1/x)` differ by `iπ/2`, the half-turn jump of
the Mercator map at the pole; 2-adically that jump is `log(−1)/… = 0`, because **the sign is invisible to the 2-adic logarithm** (§§66, 72: `−1` is
at depth one turn, and the logarithm kills torsion). So the tangent rapidity and the cotangent rapidity are the same 2-adic function,
`2·artanh` of whichever chart is small, and the two accident zones are glued into one line through the forbidden corner: depth `−excess` on
the tangent side, `+excess` on the cotangent side, `0` at the corner that parity never visits. **The valuation is the Mercator coordinate of
the fold plane**: `v(W(φ)) = excess`, `v(V(φ)) = −excess`, the depth line is the rapidity line, and an accident is the rapidity reaching one
turn plus the excess, the pole of Mercator being the pole of the cotangent at the next rung (§62).

**Reading** `[D]`. In the archimedean world the exponential and the logarithm are the two directions of the Gudermannian, and the half-turn
jump `iπ/2` keeps the two charts' rapidities apart at the pole. In the fold calculus the logarithm has no `iπ`: Euler's formula `ρ = exp(Θ/2)` holds
in the fold plane with `Θ ∈ ζ_nK` and no `2πi` ambiguity, because the roots of unity are torsion and the log of torsion is zero. That is why the
2-adic angle of the doubled rotation is single-valued, why the two zero zones glue seamlessly, and why the excess is one number, the depth of
the rapidity beyond one turn, rather than a branch choice. The missing theorem is that this rapidity never exceeds two turns plus a constant
(§77), i.e. that the Mercator coordinate of the configuration's Pell rotation stays within one strip of the map.

The prize is not proved.

## 85. A proof attempt by periodicities: the two Pell deviations are half-turn images up to the certificate, and what that leaves open `[P]` / `[T]` harness `o026hz` / `[D]`

**The request** was to prove the missing theorem (the rapidity of the Pell rotation stays within two turns plus a constant, §§77, 84) from the
periodicities, octaves and harmonics. **The proof is not achieved.** What the periodicities give is one more exact and clarifying identity,
recorded here, and a sharper statement of the residue.

**The harmonic form of a Pell angle.** Under the quarter turn a Pell coordinate `Q` splits into its two harmonic classes, `e ≡ 1` and `e ≡ 3 mod 4`,
which are the two channels `A`, `ζ_nB` of `q = Q/ζ` (§47); the doubled Pell rotation is `q/σq = (A + ζ_nB)/(A − ζ_nB)`, the ratio of the sum and the
difference of the two harmonic classes, and the Pell angle is its logarithm (§76). Since the two channels have equal depth and cancel by `2`
(§76), the deviation `u = q/σq − 1 = 2ζ_nB/σq` has depth `n − 2`, one turn minus a tick-pair, for every Pell vector of the family.

**The two deviations are half-turn images up to the certificate** `[P]`/`[T]` (claims 1, 2). With `u_j = q_j/σq_j − 1`,

`u_1 + u_2 + 2 = 2T/(σq_1·σq̃_2)`, `u_2 − u_1 = 2ζ_nD/(σq_1·σq̃_2)`,

exactly: the sum of the two deviations, shifted by the half turn's `−2`, is the certificate, and their difference is the anti-certificate. In the
digit language of §80, where the half turn is the substitution `S: u ↦ −2 − u`,

`u_2 = S(u_1) + 2T/(σq_1·σq̃_2)`:

**the second Pell deviation is the half-turn image of the first, corrected by the certificate**, and the excess over the tie is the depth beyond one
turn of that correction: `v(u_2 − S(u_1)) = n + exc_T`, `v(u_2 − u_1) = n + exc_D` (levels `32`, `64`, five and seven points, exact). This is the sharpest
periodicity statement of the problem: the symmetry of period `2`, the sign, relates the two Pell vectors to one turn exactly (both deviations
have depth `n − 2`, their first-order agreement is `v(2) = n` with no configuration dependence), and the certificate is the second-order
failure of that symmetry. The first order of the deviations never sees the excess (the table of `o026hz`: `v(u_2 ± u_1) = n` whatever the excess);
the excess is a cancellation *between orders* of the logarithm, which is the carry across a turn of §76.

**What the octaves add** `[P]`. Each fold of the plane multiplies the rapidity by `2` and adds exactly one turn to the depth of `sin 2^jφ` while the
cosine stays a unit (§75, from the parity law): the octave structure is exact and gives no cancellation. The fold of the *configuration* (§67) is a
different operation: it preserves the excess except for the cap, so the rapidity's strip is decided at the birth level, and the harmonics of the
certificate (`2 mod 4`, the cosecant of the doubled angle, §78) are the odd overtones that the fold does not reach.

**What is proved and what is not** `[D]`. Proved: the two identities above; the parity (one of `exc_T`, `exc_D` is `0`, the other `4·odd`); the
ramified bound `exc ≤ n − 12` (§§65, 66, 71); the octave step. Not proved: that `u_2 − S(u_1)` cannot be deeper than `2n + c`. In the language of
this section the missing theorem reads: *the half-turn symmetry between the two Pell vectors can fail only by the certificate, and the certificate
cannot be deeper than two turns plus a constant.* The first clause is the identity; the second is the prize. The periodicities localise the
statement to the sign (period `2`), the sign is one digit from `1` in the fold plane (§65), and that one digit proved the ramified half; the split half
needs the next digit, which is the configuration's, not the plane's.

The prize is not proved.

## 86. Mirror and flip: the chiral orbit folds into a quarter, the plot into an eighth, and the integrals of the quarter `[P]` / `[T]` harness `o026ib` / `[D]`

**The symmetry is the square's.** The glued wave `W` (§70) has the dihedral group of the square (order `8`): the quarter turn `θ ↦ θ + π/2`
(`W ↦ −W`), the mirror `θ ↦ −θ` (`W ↦ −W`), and the mirror in the hole `θ ↦ π/2 − θ` (`W ↦ W`). On the frequencies these are `k ↦ k + n/2`, `k ↦ −k`,
`k ↦ n/2 − k`. **The quarter turn preserves chirality** (`n/2 ≡ 0 mod 4`), **the mirrors reverse it** (`−k ≡ 3 mod 4`) `[P]`/`[T]` (claim 1). So:
- the *plot* folds into an eighth, `[0, π/4]`, one half-tooth from an axis to a hole, under all eight symmetries;
- the *chiral orbit* folds only into a quarter, `[0, π/2)`: it is the union of the four quarter-turn rotations of its `n/8` points there, and the
  four rotations of its eighth-part (`n/16` points) do *not* generate it;
- the mirror image of the chiral orbit is the anti-chiral orbit: "chiral" is literal, the configuration family is not mirror-symmetric, and its
  mirror is the other chirality (§81: the two antipodal pairs of holes).
So "mirror and flipped" is exactly right: the flip (`W ↦ −W` by the quarter turn) is a symmetry of the chiral family, the mirror is not, and the
plot of `W` cannot see chirality because `W(π/2 − θ) = W(θ)` gives a chiral point and its anti-chiral mirror the same value. Under the fold the
quarter unfolds: doubling the angle sends the quarter of level `n` onto the half of level `n/2`, so folding the plot into a quarter is undoing one
octave, and the fundamental domain grows by a factor `2` per fold.

**The integrals of the quarter are exact** `[P]` classical / `[T]` (claim 2):

`∫_0^{π/2} W dθ = log 2`, `∫_0^{π/4} tan θ dθ = ½ log 2`, `∫_0^{π/2} W² dθ = 2 − π/2`, `∫_0^{π/4} log tan θ dθ = −G` (Catalan).

**The area under one tooth of the glued wave is one e-folding, `log 2`, one turn** (toolkit §43): the quarter of the circle, which is the fundamental
domain of the chiral orbit, has area exactly the fold's unit of time. The energy `2 − π/2` is Parseval with the Leibniz coefficients of §70
(`Σ w_m²·π/4 = 2 − π/2`), and the Catalan integral is the log chart of §84 over the eighth, the number the peer's §74 found in the tangent
products.

**The orbit sums are exact: Cauchy on the chiral orbit** `[P]` classical / `[T]` (claim 3). `Σ_{chiral k} W(kπ/n) = 0` by the quarter-turn antisymmetry,
and

`Σ_{k ≡ 1 mod 4, 0 < k < 2n} cot²(kπ/n) = Σ_{chiral} tan²(kπ/n) = n(n − 2)/4`,

from Cauchy's identity `Σ_{k=1}^{m−1} cot²(kπ/m) = (m − 1)(m − 2)/3` (the identity behind his Basel proof, §67) by removing the even `k` (the folded
orbit) and halving by the mirror. This is the Vieta identity of the chiral family, the sum over the orbit of a chart-independent quantity
(`cot²` and `tan²` give the same number: the quarter turn exchanges them), and its value `n(n − 2)/4` has 2-adic depth `log_2 n − 1` turns: **the
orbit sum of the squared cotangent is deep**, the conjugates cancel to `M − 1` turns. The quarter Riemann sum of `W` over the chiral points
approaches `(n/4π)·log 2`, the midpoint rule for the area of the tooth.

**Reading** `[D]`. The three ways of integrating in this calculus coincide on the chiral orbit: the archimedean integral over the quarter
(`log 2`, the turn), the orbit sum (Vieta, the trace: `n(n − 2)/4`), and the 2-adic depth of that trace (`M − 1` turns of cancellation). The chiral
family is the quarter of the circle with its three rotations; its mirror is the other family; the fold doubles the domain; and the one
quantity that is the same on both charts, `cot² = tan²` summed, is Cauchy's. For the certificate, the committee expansion (§58) is the orbit
sum of five-point certificates with spectator weights, and the tier law is its parity: the Cauchy identity of the certificate, the sum over
committees that would evaluate exactly, is what the five-point lemma is for the five-point committee (`v(G_5) = n + v(Vand)`), and what the
missing theorem would be for the family.

The prize is not proved.

## 87. The Cauchy identity of the committee sum: a determinant of mixed power sums carries the certificate's depth up to a non-negative defect `[P]` / `[T]` harness `o026ic` / `[D]`

**The identity.** Cauchy's identity for sums over subsets is Cauchy–Binet. With the `N × 5` Vandermonde matrices of the real and the imaginary
coordinates, `A = [η_k^i]`, `B = [ξ_k^j]`,

`D_5 := det[Σ_k η_k^i ξ_k^j]_{0≤i,j≤4} = Σ_{|S|=5} Vand(η_S)·Vand(ξ_S)` `[P]`/`[T]` (claim 1, exact):

**the committee sum of the products of the two Vandermondes is a single `5 × 5` determinant of mixed power sums** `p_{ij} = Σ_k η_k^iξ_k^j`. Each
committee term has depth `2E(S) + 40` (both Vandermondes have depth `E(S) + 20`, §59), so `D_5` is the committee sum of the *squares of the
floors*, with no units and no spectators, and its depth is `40 + 2E_min + 2·excess′` where `excess′` is the cancellation inside the determinant.

**The depth relation** `[T]` (claim 2). On every configuration checked,

`v(G_N) = n + 4(N − 5) + ½·v(D_5) + δ`, `δ ≥ 0`, i.e. `excess′ ≤ excess`,

with `δ = 0` on all `1792` five-point and all `1024` seven-point configurations at level `32`, and at levels `64` and `128` whenever the excess is at
most `32` (and in most cases beyond: `270` of `300` seven-point samples at `64`); never `δ < 0`. For five points `D_5 = Vand(η)Vand(ξ)` and the relation is
the five-point lemma. In the deep tail at level `64` (excess `96` to `112`) the determinant's excess is exactly `44 = n − 20` in every case: **the
Vandermonde skeleton saturates at `n − 20`, and the rest of a deep accident is carried by the units `U_S` of the five-point certificates** (§59),
which the determinant does not contain. The relation `v(G) ≥ n + 4(N − 5) + ½v(D_5)` is a lower bound on the depth, the wrong direction for the
prize; its value is that it isolates, in one exactly computable object, the whole of the cancellation that comes from energies and parity, and
leaves the remainder `δ` as the part the units add.

**Why this is the Cauchy identity of §86.** There the orbit sum of the one chart-independent quantity, `Σ cot² = n(n − 2)/4`, evaluated exactly by
Vieta. Here the committee sum of the chart-independent product `Vand(η_S)Vand(ξ_S)` (the real chart times the imaginary chart, the two
Vandermondes exchanged by the quarter turn up to a product of unit cotangents, §63) evaluates exactly as a determinant of the mixed power sums,
which are the Newton sums of the configuration: Vieta for committees. The lighthouse identity (§67) is what connects it to the certificate:
`G_N² ≈ 2c·G_fold`, the squares of the committee terms sum to the fold's certificate, and `G_5(S)² = 4Vand(η_S)Vand(ξ_S)·(unit)`, so `D_5` is the
unit-free shadow of `G_N²`, hence of `2c·G_fold`, hence (by the fold invariance of the excess, §67) of `G_N` itself: that is why its depth is twice
the certificate's excess and why the relation fails only where the fold invariance fails, in the deep tail of the collision direction.

**What it offers the proof** `[D]`. The missing bound splits once more: (i) the cancellation inside a `5 × 5` determinant of mixed power sums of
`N` roots of unity, a Vieta/Newton object whose entries are traces of monomials over the configuration, and (ii) the defect `δ`, zero up to
excess `32` and positive only in the collision direction. For (i) the determinant's depth is a question about Hankel-type determinants of
power sums, where the classical theory (Heine's identity, orthogonal polynomials, the Christoffel–Darboux structure) applies: the power sums
`p_{ij}` are the moments of the discrete measure on the configuration, and `D_5` is the Gram determinant of the first five monomials in the two
coordinates against that measure. The accident is the near-degeneracy of that Gram matrix: five committee directions almost linearly dependent
over the configuration's measure. That is a statement about orthogonal polynomials on `N` points of the circle, 2-adically, and it is where the
classical calculus of moments can be brought in.

The prize is not proved.

## 88. The skeleton stays within one turn; the defect is not the ties; the accident is not in a minor `[T]` harness `o026id` / `[D]`

**The unit-free skeleton never crosses the octave boundary** `[T]` (claim 1). The excess of the Cauchy–Binet determinant `D_5` (§87), the
cancellation inside the committee sum of Vandermonde products with no units, is at most `92 = n − 36` over `1500` seven-point class sets at level
`128` (and `≤ n − 16` in the harness's `500`), while the certificate's excess reaches `144 = n + 16` in the census and more in the collision direction.
At level `64` the deep tail (certificate excess `96` to `112`) has skeleton excess exactly `44 = n − 20`. So **the Vandermonde skeleton stays inside
the first turn; the crossing of the octave boundary (content excess `1`, §82) is carried entirely by the units `U_S` of the five-point
certificates.** The two halves of the accident now have names: the *energy-and-parity* half, which is a determinant of power sums and stays
within a turn; and the *unit* half, which is the antisymmetric non-polynomial factor of §59 and which alone reaches the second turn.

**The defect is not the tie phenomenon** `[T]` (claim 2). Of the configurations at level `64` with `δ = excess − excess′ > 0`, at most one has two tier
sums tied at the minimal depth (peer's §79); the rest have no tie. So `δ` is not the stacking of ties; it is the units' own cancellation inside
a single tier, invisible to the skeleton. The tier decomposition and the skeleton decomposition cut the accident differently: tiers by energy,
skeleton by units, and the deep tail is deep in the second cut.

**The accident is not localised in a minor** `[T]` (claim 3). The `1 × 1` minor of the moment matrix is `N`, a unit; the `2 × 2` and `3 × 3` leading minors
vary with the configuration without tracking the excess; and the step from the `4 × 4` to the `5 × 5` minor takes several values at the same
excess. The near-degeneracy of the Gram matrix (§87) is a property of the whole `5 × 5` system, not of a sub-block: five committee directions
almost dependent together, none of them pairwise.

**Reading** `[D]`. The programme's bound now reads, for the skeleton: *a `5 × 5` determinant of mixed power sums of `N` roots of unity cancels by
at most one turn beyond its energy floor* (data: `n − 20` to `n − 36`), a classical-looking statement about moments of a discrete measure on the
circle that may be provable by the theory of orthogonal polynomials on `N` points, 2-adically; and, for the units: *the antisymmetric units of
the five-point certificates, summed over a tier with their spectator weights, add at most one further turn plus a constant.* The second is the
hard half, and §§76, 85 located it in the second-order terms of the Pell deviations. The two halves add: the observed `n + 16` is skeleton
`≤ n − 20` plus units `≤ 36`-ish at level `64`, and the question of the constant is the question of the units.

The prize is not proved.

## 89. The signal-processing dictionary: square wave, polygons, sampling, resolution, budget, horizon, and what an oscilloscope shows `[P]` classical / `[T]` harness `o026ie` / `[D]`

Figure: `notes/figures/oscilloscope_20261010.png`.

**The square is a square wave, and its quadrature is the log chart** `[P]`/`[T]` (claim 1). The square wave `sq(t) = (4/π)Σ_{k odd} sin(kt)/k` has
exactly the odd harmonics with coefficients `1/k`, and so does the log chart of the glued wave (§84), `log|tan(t/2)| = −2Σ_{k odd} cos(kt)/k`:
**they are a Hilbert pair**, `H[sq] = −(2/π)·log|tan(t/2)|`. The square wave is the sign, the chirality digit (§§28, 72); its quadrature is the
Mercator chart; and the analytic signal `sq + iH[sq]` is `(4i/π)·artanh(e^{it})`-like, the function whose 2-adic version gives the angle `Θ = 2·artanh`
(§84). The square (the hole square, §42) is the signal with only the sign; the polygons are the sampling grids.

**Polygons are sampling grids; the fold is decimation** `[P]`/`[T]` (claim 3). The `2n`-gon is the sample grid of level `n`; the chiral points are a
decimated grid (every fourth sample, offset `1`); the fold `x ↦ x²` is decimation by `2`, sending the `2n`-gon to the `n`-gon, and the two lifts
`k, k + n` of a point are the two frequencies that **alias** under it (lift-independence of the depth for couple-free configurations, §19, is
alias-invariance). The **horizon** `M = log_2 n` is the number of decimation stages of the radix-2 FFT, the depth of the butterfly network (§45),
and the hole square is the last stage before the pole, the square wave's own grid. The **resolution** is the tick, `π/n` in angle and one bit in
depth; the **sampling rate** is `2n` per circle; the **budget** `A = 128` bits is the bit depth of the converter (toolkit §32: horizon digits = budget
bits), one turn (§72).

**What an oscilloscope shows** `[T]` (claim 2). The certificate is a trigonometric polynomial with integer coefficients on the band `2 mod 4`, so its
trace `G(t) = Σ c_e e^{iet}` is a waveform that repeats with a sign flip every quarter period, `G(t + π/2) = −G(t)`: the oscilloscope shows a
`τ`-odd wave, one of the four interleaved sub-bands of the circle (the Klein group of characters, §37). Its samples at the grid points are the
Galois conjugates, the certificates of the rotated configurations, all of the same 2-adic depth. The archimedean envelope on the screen is the
size, which by the product formula is the depth *plus the odd accidents* (§77): **an archimedean oscilloscope cannot see the depth.** A digital
oscilloscope can: the coefficients are integers, and an accident is **dead low bits**, the content being the number of trailing zero bits common
to every coefficient (figure: the seven-point certificate with content `3` has its three low bits dead in all eight nonzero coefficients). The
budget is the bit depth of the converter: an accident deeper than the budget has every bit dead and reads as exactly zero on the instrument.
That is the prize's failure mode in one sentence: *the certificate is a signal that is nonzero but uses only bits below the converter's floor.*

**Fourier for the floor, Walsh for the depth** `[P]`/`[T]` (claim 3). The DFT matrix is the chord Vandermonde times the Sierpinski matrix (§21), and
the Sierpinski matrix is Pascal modulo `2`, a Kronecker power of the `2 × 2` fold block (§80): the square-wave basis, the Walsh/Hadamard transform
over the digits. Theorem C's depth, `n·content + Lucas order`, reads in this language: the content is the number of dead low bits and the
Lucas order is the **minimum of the support of the `F_2`-Möbius transform** (the Reed–Muller or algebraic normal form) of the odd coefficient
pattern, checked on all `1792` five-point configurations at level `32`. So the floor (energies, chord depths, the frequencies of the committee
terms) is a Fourier-domain quantity, and the excess (carries, parity, dead bits) is a Walsh-domain quantity: **sines carry the energy, square
waves carry the accident**, and the fold calculus is the arithmetic that mixes the two bases, the fold being decimation in one and Frobenius in
the other.

**Intuitions that transfer** `[D]`. Nyquist: the certificate's band has `n/2` bins and the chiral grid has `n/2` points, critical sampling with no
margin, which is why the family and the band have the same entropy (toolkit §43). Quantisation noise: the one-bit-per-digit-pair tail of
toolkit §43 is the statistics of the low bits of a random integer signal, and the wall is where the signal stops being random (parity, tiers).
Aliasing: the collision direction (couples) is the alias of two points under one decimation, the only place where the dead-bit count depends
on the lift. Dynamic range: the budget. The oscilloscope's time base is the angle, its vertical scale is archimedean, and the quantity the
prize asks about is the number of dead bits in the sample words, which no analogue screen displays and which the Walsh transform of the
coefficient pattern reads off directly.

The prize is not proved.

## 90. Exploring the oscilloscope: the hole concentration retracted, the product formula on screen, and an envelope carried by the unit `[X]` / `[P]` / `[T]` harness `o026if` / `[D]`

**Correction** `[X]`. §89 said both traces in the figure "are wave packets concentrated at the four holes". With four configurations instead of
two, the peak of the real trace `Σc_e cos(eθ)` sits near the holes for `(5, 21, 29, 33, 41)` and `(1, 5, 13, 21, 29, 49, 57)`, near the *axes* for
`(1, 5, 9, 13, 17)`, and in between for `(5, 13, 17, 29, 33, 53, 57)` (claim 1). The concentration at the holes was an artefact of the two examples,
and the real part is in any case basis-dependent (it changes with the choice of which root of unity is `e^{iθ}`). What the screen honestly shows
is the envelope `|G(θ)|`, whose values at the odd grid points are the sizes of the Galois conjugates, the certificates of the configurations
`a·{k_i}`.

**The product formula on screen** `[P]`/`[T]` (claim 2). The mean of `log_2|G|` over the odd grid points is

`Σ_{a odd} log_2|σ_aG| = v(G) + log_2(odd part of Norm G)`,

exactly (eight configurations at level `32`, against the exact norms of §77); for a 2-unit certificate it is `v(G)` itself. So an analogue
oscilloscope, read in decibels and averaged over the Galois orbit, displays the depth plus the odd accidents: the depth is recoverable from the
screen only when there are no odd accidents, and §77 showed those are the rule. The dead bits of the digital view (§89) are the only direct
reading.

**The envelope is carried by the unit, not by the chords** `[T]` (claim 3). One would expect the certificate to be large where the rotated
configuration is spread out, since `G_5 = 2·Vand(η)·U` and the Vandermonde is a product of chords. The opposite holds: the correlation of
`log|σ_aG|` with `log|Vand(η(a·config))|` over the odd rotations `a` is between `−0.25` and `−0.81` on all eight configurations, and the ratio
`|G|/|Vand|` ranges over several orders of magnitude. **The certificate is loud where the rotated points cluster.** The antisymmetric unit `U`
(§59) has product `1` over the orbit but is huge on the conjugates where the Vandermonde is tiny: the archimedean energy of the certificate is
the unit's, and the chords only decide the 2-adic depth. This is the archimedean face of §88's split: the skeleton (chords, Vandermondes,
energies) stays within a turn 2-adically and is quiet archimedean; the unit crosses the octave boundary 2-adically and dominates the screen.
An oscilloscope therefore shows almost exactly the part of the certificate that the prize bound is *not* about, and hides the part it is.

**Reading** `[D]`. The product formula ties the two faces: `Σ_a log_2|σ_aG| = v(G) + Σ_𝔭 v_𝔭 log_2 N𝔭`, and over the orbit `Σ_a log|σ_aU| = 0`, so the
unit's loudness on one conjugate is paid by its quietness on another, while the chords' sizes are governed by the archimedean energy of the
rotated configuration (small Vandermonde where points cluster). The certificate's envelope is the quotient of the two, inverted. The
oscilloscope insight that survives is the digital one: the depth is the number of dead low bits in the integer coefficients, and the analogue
trace is the unit's voice. The 2-adic problem is a digital problem.

The prize is not proved.

## 91. The squeeze theorem: the sandwich of the excess, the area of the accident zone, and the 2-adic cosine law `[P]` / `[T]` harness `o026ig` / `[D]`

**The 2-adic squeeze.** Archimedean, the squeeze theorem traps a quantity between two that converge together. 2-adically the squeeze is the
ultrametric principle: *if `v(a) < v(b)` then `v(a + b) = v(a)`*, the deeper term is invisible. It is why an odd tier never cancels (§58), why the
cheapest tier decides unless it ties (§79), and why the one-digit `−1` of the fold plane decides the ramified class (§65): one term is strictly
shallower and the sum is squeezed onto it. Cauchy's squeeze (§67) needed inequalities between a quantity and two neighbours; the fold
calculus has the sharper version where the neighbours are the quantity itself.

**The sandwich of the excess** `[T]` (claim 2). Two explicitly computable quantities, neither involving the certificate, trap the excess:

`excess′ ≤ excess ≤ gap`,

where `excess′` is the skeleton excess of the Cauchy–Binet determinant of mixed power sums (§87) and `gap` is the energy distance from the
cheapest tier to the first tier with an odd committee count (§82). At level `32` the sandwich is **tight on all `1024` seven-point class sets**: the
three numbers coincide, and the excess is read from a determinant of moments or from the dyadic tree alike. At level `64` the lower bound
always holds, the upper bound fails *only* when two tier sums tie at the minimal depth (every failure checked is a tie, the peer's rule of §79),
and the sandwich is tight in `1318` of `1500` class sets (`88%`), the width `gap − excess′` otherwise a multiple of `4` up to `52`. **Where the sandwich is
tight the excess is pinned by two theorems-in-waiting**: the depth of a `5 × 5` determinant of power sums and a parity count on the tree; where it is
loose, the certificate sits between, decided by the units (§88) and the ties.

**The area of the accident zone** `[P]` classical / `[T]` (claim 3). On the folded plot (§§83, 86) the accident zone is the stretch of a tooth from the
axis to the fold-plane angle `φ`, and its area is

`∫_0^φ tan θ dθ = log sec φ`, squeezed between `φ²/2` and `(φ²/2)·sec²φ`.

The zone of threshold `2^{−k}` (angles whose tangent is below `2^{−k}`) has area `½log(1 + 4^{−k})`, between `4^{−k}/2 − 4^{−2k}/4` and `4^{−k}/2`: the zones
shrink by a factor `4` per bit, the square of the slope. The half-tooth has area `½log 2`, a click, and the tooth `log 2`, a turn (§86). **In the fold
plane the secant is the hypotenuse over the certificate** (§55) and `v(sec φ) = −excess` over the tie: **the area of the accident zone, measured in
bits, is the excess.** Archimedean the zone is tiny (`4^{−k}/2`); in the log chart (§84) it is `k` bits long; the two readings are the two sides of the
product formula, size and depth.

**The 2-adic cosine law, and no small rotations** `[P]`/`[T]` (claim 4). For a norm-one rotation `c + sζ_n` of the fold plane, the Pell identity
`(c − 1)(c + 1) = ds²` with `v(2) = n` gives: if `v(s) < n`, `v(c − 1) = v(c + 1) = v(s)`, the rotation is within `v(s)` of *both* signs (`1 ≡ −1` modulo
a turn); if `v(s) > n`, `{v(c − 1), v(c + 1)} = {2v(s) − n, n}`, a sign is chosen and approached quadratically, the exponential chart converges, and the
area law `log sec φ = φ²/2` holds in depth. But a norm-one element needs `1 + ds²` to be a square in `K`, which by the defect lemma (§65) and the
boundary lemma (peer §71) happens iff `v_K(s) ≥ e − 1`, with `v_K(s) = e` excluded by parity (§66): **every norm-one rotation of the fold plane has
sine depth exactly `n − 4` or more than `n`, never in between** (checked on `400` random `ω/σω` at levels `32` and `64`: minimal sine depth `n − 4`,
nothing in `(n − 4, n]`). The fold plane has no small rotations: the first available rotation is one click short of a turn… precisely one turn
minus four ticks, and the next are beyond a turn. The "shallow regime" of the cosine law is a single point, `v(s) = n − 4`, where the rotation is
equidistant from `1` and `−1`; above it the angle exists. This is §72's "one click from the hole" and §73's "on the light cone to a turn minus two
ticks" for the rotations themselves, and it is why the excess over the tie, which is `v(sin ρ)` in the split case (§57), is either at the
boundary `n − 4` or beyond `n`: the data of §57 (square iff excess `≥ n − 4`, then `n + 4`, `n + 12`, …) are the rotation group's own spectrum.

**Reading** `[D]`. The three squeezes are one: the ultrametric principle traps the excess on the shallowest tier, the sandwich traps it between
the skeleton and the odd gap, and the area law traps it between the square of the angle and the square times the secant. In each the two sides
are computable without the certificate, and the open problem is the loose cases: ties, where the shallowest terms are two and cancel. The
accident zone's area being the excess in bits says what an accident *is* on the picture: not a point but a stretch of the tooth from the axis,
`4^{−k}` of the tooth's archimedean area and `k` bits of its logarithmic length; and the rotation group's gap between `n − 4` and `n` says that the
first accident beyond the ramified class is a full turn deep, with nothing in between.

The prize is not proved.

## 92. Is the accident zone the zeta function's area? Yes: the even zeta values with the prime 2 stripped, seen from both sides of the functional equation `[P]` / `[T]` harness `o026ih` / `[D]`

**Intuition.** Section 91 found that the area of the accident zone on the folded tan–cot plot is `∫₀^φ tan = log sec φ`, and that in bits it is the excess. The question is whether that area is "the Riemann zeta function". It is, but not the zeta of the critical strip and the zeros. It is the zeta of Euler and Basel: the values at the even integers, which are the Taylor coefficients of tan, cot and log sec. And the prime 2, the prime of the smooth domain, enters exactly where the plot glues tan to cot: tan is zeta with the Euler factor at 2 removed, cot is zeta with it kept. The glue is one Euler factor. The fold series that telescopes cot into tangents is that factor's geometric series, which converges 2-adically and terminates at the horizon. That is the geometric-series thesis in its cleanest form. `[D]`

**The three series (Euler).** With `ζ(2k) = (2π)^{2k}|B_{2k}|/(2(2k)!)` the classical expansions read `[P]`

    cot z     = 1/z − (2/π) Σ_{k≥1} ζ(2k) (z/π)^{2k−1}
    tan z     =       (2/π) Σ_{k≥1} (4^k − 1) ζ(2k) (z/π)^{2k−1}
    log sec z =             Σ_{k≥1} (4^k − 1) ζ(2k) (z/π)^{2k} / k.

Write `λ(s) = Σ_{m odd} m^{−s} = (1 − 2^{−s}) ζ(s)` for the odd zeta. Then `(4^k − 1) ζ(2k) = 4^k λ(2k)`: the tangent coefficient is the odd zeta, the cotangent coefficient the full zeta. The poles say the same thing: `π cot πz = Σ_m 1/(z − m)` has a pole at every integer (every hole), `π tan πz = −Σ_m 1/(z − m − ½)` at the half-integers (the odd holes of the doubled grid). The glue `tan z = cot z − 2 cot 2z` of section 83 is, coefficient by coefficient, the identity `λ(s) = (1 − 2^{−s}) ζ(s)` at `s = 2k`: the doubling `z → 2z` multiplies the coefficient by `2·2^{2k−1} = 4^k`, and `4^k − 1 = 4^k(1 − 4^{−k})`. Checked to thirty digits at a generic angle and at a chiral angle (harness, claim 1). `[P]`

**Basel is the lower bound of the squeeze.** The first term of the area series is `3 ζ(2) φ²/π² = φ²/2`, exactly the lower bound `φ²/2 ≤ log sec φ` of section 91; the second is `15 ζ(4) φ⁴/(2π⁴) = φ⁴/12` (claim 2). Cauchy's proof of Basel is itself a squeeze, `cot² x < 1/x² < csc²`, on the grid of a regular polygon, and on the horizon grid the sums are exact: `Σ_{j odd < 2n} csc²(πj/2n) = n²`, and the chiral quarter `j ≡ 1 mod 4` carries exactly `n²/2` (claim 6). So the Basel-style proof the user asked for in section 69 and the squeeze of section 91 are the same move: the accident area is Basel plus the higher even zeta values. `[P]`

**The fold series is the geometric series of the Euler factor.** The coefficient of `z^{2k−1}` in `Σ_{j<J} 2^j tan 2^j z` is `(2/π)(4^k − 1) ζ(2k) Σ_{j<J} 4^{jk}/π^{2k−1} = (2/π)(4^{Jk} − 1) ζ(2k)/π^{2k−1}`, which is the coefficient of `cot z − 2^J cot 2^J z`: the telescoping of section 83 is the finite geometric series `Σ_{j<J} 4^{jk} = (4^{Jk} − 1)/(4^k − 1)`. Summed to infinity it diverges archimedeanly and converges 2-adically to `1/(1 − 4^k)`, the Euler factor `(1 − 2^{−s})^{−1}` at `s = −2k`, the mirror point of `2k` under the functional equation. Truncated at the horizon `J = M` it leaves `n^{2k} − 1` (claim 3): the remainder of the fold series is the horizon's power, which is what makes the series terminate for chiral angles. `[P]`

**The 2-adic face of the same coefficients.** The area coefficients `c_k = (4^k − 1) 2^{2k−1} |B_{2k}| / (k (2k)!)` are rational, with `v₂(c_k) = s₂(k) − 2 − v₂(k)` by von Staudt–Clausen (`v₂(B_{2k}) = −1`) and Legendre (`v₂((2k)!) = 2k − s₂(k)`); checked for `k ≤ 40` (claim 4). The tangent coefficient `(4^k − 1)|B_{2k}|/2k` differs from the Kubota–Leopoldt value `(1 − 2^{2k−1}) B_{2k}/2k`, the quantity the 2-adic zeta function interpolates at `1 − 2k`, by `2^{2k−1}|B_{2k}|/2k`, so the two agree to exactly `2k − 3 − v₂(k)` bits (claim 5). The Kummer congruences hold in the form `v₂(KL(k) − KL(k + 2^m)) = m − 2 − 2v₂(k)` for `m ≥ v₂(k) + 2` (`k ≤ 16`, `m ≤ 9`): for odd `k` the 2-adic zeta gains one bit per octave of the step, the `−2v₂(k)` being the pole at `s = 1` (claim 5). `[P]`/`[T]` So the same function `log sec` has as its archimedean Taylor coefficients the Riemann zeta at `2k` and, 2-adically, the 2-adic zeta at `1 − 2k` up to `2k` bits: the accident area is the zeta function seen from both sides of the functional equation, the oscilloscope seeing `ζ(2k)`, the fold seeing `ζ₂(1 − 2k)`. `[D]`

**The Euler-product face.** Section 90's product formula on screen, `log₂|Norm G| = v(G) + log₂(odd part)`, is the Euler product of the certificate: the depth at 2 is the Euler factor of the smooth prime, the odd accidents (section 86) are the odd Euler factors. The dictionary is then: cot ↔ ζ (all holes), tan ↔ λ (odd holes), glue ↔ the Euler factor at 2, fold series ↔ its geometric series, product formula ↔ Euler product, accident area ↔ `Σ (4^k − 1) ζ(2k) (φ/π)^{2k}/k` with `φ = πk_i/n` so that `(φ/π)^{2k} = (k_i/n)^{2k}`. `[D]`

**What this does and does not give.** It identifies the accident area as a zeta series and ties the squeeze's lower bound to Basel; it does not bound the excess. The 2-adic reading of "area = excess" is through `v(sec φ)` (section 91), not through the series, whose terms `c_k (k_i/n)^{2k}` have valuations `s₂(k) − 2 − v₂(k) − 2kM` and do not converge 2-adically at a chiral angle: the chiral angle is not small in the fold plane. The functional equation is the bridge between the two faces, not a proof. The prize is not proved.

## 93. The functional equation as the bridge: Dirichlet on one bank, Leopoldt on the other, the same logs of the same units `[P]` / `[T]` harness `o026ii` / `[D]`

**Intuition.** Section 92 left the accident area with two faces, `ζ(2k)` on the oscilloscope and `ζ₂(1 − 2k)` in the fold, and the functional
equation `s ↔ 1 − s` standing between them. The bridge is not a formula about the area alone; it is a formula about the *Galois orbit* of the
area. At a chiral angle the accident area is the logarithm of a cyclotomic unit. Take its Fourier transform over the orbit, character by
character: with the real logarithm you get Dirichlet's `L(1, χ)`; with the 2-adic logarithm you get Leopoldt's `L₂(1, χ)`. The two formulas
have the same shape, the Gauss sum (the DFT of the character) in front and the same sum of logs of the same units behind; only the logarithm
changes. And the 2-adic value is reached from the Bernoulli side, `s = 1 − 2^m → 1`, which is where the functional equation sends the
oscilloscope's `s = 2k`. So the bridge is: *functional equation to the Bernoulli bank, 2-adic interpolation along it, one bit per octave.* `[D]`

**The area is a cyclotomic log** `[P]`. `cos(πk/n) = e^{−iπk/n}(1 + e^{2iπk/n})/2`, so `log sec(πk/n) = log 2 − log|1 − ζ_n^{k + n/2}|`, and for odd `k`
`k + n/2 ≡ k(1 + n/2) mod n`, with `1 + n/2 = 5^{n/8}` the quarter-turn of the Galois group. Over the chiral orbit (odd `k`) the areas sum to
`(n/2 − 1) log 2`, because the `1 − ζ^a` over odd `a` multiply to `Norm(1 − ζ_n) = 2`; and the product of the secants has norm a pure power of
`2`, valuation `n/2 − 1` in bits. **The orbit total of the archimedean area in bits equals its 2-adic depth exactly, with no odd accidents**
(claim 3, `n = 8 … 128`): for cyclotomic units the product formula has only two places that matter, the oscilloscope and the fold.

**The two banks** `[P]`/`[T]` (claims 1, 2, 4). For an even primitive character `χ` mod `f = 2^j` (the characters of `⟨5⟩` that are faithful; `χ(2) = 0`),
with Gauss sum `τ(χ) = Σ_a χ(a) ζ_f^a`:

    Dirichlet   Σ_a χ̄(a) log|1 − ζ^a|  = −(f/τ(χ)) L(1, χ)
    Leopoldt    Σ_a χ̄(a) log₂(1 − ζ^a) = −(f/τ(χ)) L₂(1, χ)

and the accident area's `χ`-component over the chiral orbit is `Σ_{k odd} χ(k) log|sec(πk/f)| = χ(1 + f/2) (f/τ(χ̄)) L(1, χ̄)`: the quarter-turn
`1 + f/2` contributes its character value and nothing else. Dirichlet's formula and the area components were checked to `10^{−28}` for all even
primitive characters at `f = 16` and `f = 32` (`L(1, χ)` from the digamma formula). Leopoldt's formula was checked *in the fold plane*: the left side
with the 2-adic logarithm series of the units `(1 − ζ^a)/(1 − ζ)` in `Q(ζ_f)` with exact rational coefficients, the right side as the limit of
`L₂(1 − 2^m, χ) = −B_{2^m, χ}/2^m` (generalized Bernoulli numbers, which is where the functional equation lands), and

    v(L₂(1, χ) − L₂(1 − 2^m, χ)) = 8m + 16 at f = 16 (m ≤ 5),   16m + 40 at f = 32 (m ≤ 4)

in `π`-units with `v(2) = f/2`: **one bit per octave of the step**, the Kummer congruence of §92 for the twisted values. The 2-adic values
themselves are `v(L₂(1, χ)) = 4` at `f = 16` and `12` at `f = 32`, nonzero as Leopoldt's conjecture (Brumer's theorem for abelian fields) requires.

**Proof in words of the bridge.** The log chart of the glued wave (§83) has the Fourier series `log|1 − e^{iθ}| = −Σ_m cos(mθ)/m`, the integral
of the cot series. Twist by `χ̄(a)` and sum over the orbit: the inner sum `Σ_a χ̄(a) ζ^{am}` is the DFT of the character, `χ(m) τ(χ̄)`, and what is
left is `−τ(χ̄) Σ_m χ(m)/m = −τ(χ̄) L(1, χ)`; `τ(χ)τ(χ̄) = f` for even `χ` gives Dirichlet. That is the archimedean bank: *the DFT of the log chart
is the L-series.* The functional equation turns `L(s, χ)` at `s = 1 − k` into `−B_{k, χ}/k`, rational numbers in the character's field, and these
are what a 2-adic function can interpolate (Kummer congruences, one bit per octave). Its value at `s = 1`, approached from `1 − 2^m`, is a 2-adic
number that Leopoldt's theorem identifies with the *same* orbit sum of logs, read 2-adically. The bridge is therefore three moves: Fourier over
the orbit, functional equation to the Bernoulli bank, 2-adic interpolation back to `s = 1`. `[P]` for the formulas (classical), `[T]` for the
fold-plane check.

**What this says about the certificate** `[D]`. For five points the certificate is `2`-power × Vandermonde × antisymmetric unit (§85), and the
Vandermonde is a product of `η_i − η_j`, roots of unity times `1 − ζ^a`: so the Galois components of `log|G₅|` on the oscilloscope and of
`log₂ G₅` in the fold split into a *cyclotomic* part, which the bridge above identifies with `L(1, χ)` and `L₂(1, χ)`, and the part carried by the
unit, which §88 found to carry the octave crossing. The depth bound of the prize is a statement about the unit part of this 2-adic spectrum,
and for `N ≥ 7` about the committee sum of such terms (§79): a lower bound on `|Σ_S 2^{E_S} u_S|_2` for explicit 2-adic units `u_S`. Leopoldt's
conjecture is the qualitative statement of the same kind for the cyclotomic part, `L₂(1, χ) ≠ 0`, and its proof for abelian fields goes
through Baker's theorem on linear forms in logarithms, 2-adically Yu's. So the natural name for the unit half of the bound is an *effective
2-adic Leopoldt* statement for the committee units. That names the target; it does not reach it. The prize is not proved.

## 94. The moment determinant as a 2-adic Gram determinant: the skeleton is the tree, the units are the tail `[P]` / `[T]` harness `o026ij` / `[M]` scratch / `[D]`

**The picture.** In signal language the `N` points are sources, `η` and `ξ` their in-phase and quadrature readings, and the `5 × 5` moment
matrix `M_ij = Σ_k η_k^i ξ_k^j` is the I/Q cross-moment matrix of the array (§87, §88). Cauchy–Binet writes its determinant as a sum over
five-source subarrays, the committees. In the archimedean world such a Gram determinant `Σ_S |V_S|²` can never cancel, which is why classical
conditioning depends only on the best-resolved subarray. The 2-adic version can cancel, and it does so only through one door.

**The Gram structure** `[P]`/`[T]` (claim 1). With `σ` the quarter turn `ζ ↦ ζ^{1+n/2}`, `ξ = σ(η)/i`, so `Vand(ξ_S) = −σ(Vand(η_S))` for every
five-point `S`; `Vand(η_S)` is fixed by the half turn `σ²`, hence lies in `L = Q(ζ_n)`, where `σ` is the fold plane's conjugation. So

`det M = −Σ_S N_{L/K}(Vand(η_S))`,

minus a sum of fold-plane norms. Norms can cancel 2-adically because `i ∈ K` and `N(i) = −1`: the failure of positivity, and with it every
accident, passes through the quarter-turn relation between two subarrays.

**Power against amplitude** `[T]` (claim 2). Each certificate term of §58 has depth `n + 4(N − 5) + (20 + E(S))` and each determinant term
`40 + 2E(S)`: the certificate is a sum of amplitudes, the determinant a sum of powers. The depth relation of §87, `v(G) = n + 4(N − 5) + v(det)/2`,
holds exactly whenever the excess is at most `32` (about `1100` configurations at levels `32`, `64`, `128`). Beyond, the determinant settles at
values that do not depend on the level (`72` and `88` at both `64` and `128`); the threshold is not one turn of the level. Named:
`(9, 25, 41, 97, 101, 109, 121)` at `64`, excess `64`, det excess `88`; `(81, 101, 125, 137, 169, 177, 205)` at `128`, excess `40`, det excess `72`.

**The skeleton is the tree** `[T]` (claim 3). The skeleton (det excess`/2`) is a function of the binary-tree shape of the configuration alone:
constant on every one of the `87` shapes with several configurations in the random samples, and the complete tables (one representative per
shape) give

| level | points | shapes | largest skeleton |
|---|---|---|---|
| `64` | `5 / 7 / 9` | `17 / 28 / 28` | `0 / 44 = n − 20 / 72 = n + 8` |
| `128` | `7 / 9` | `207 / 575` | `92 = n − 36 / 152 = n + 24` |

(the level-`128` tables are a scratch run; the two maxima are recomputed in the harness). This is the `2`-adic counterpart of the classical result
that a Vandermonde system's conditioning depends only on how its nodes cluster. For nine points the unit-free skeleton itself crosses one turn.

**The tail is skeleton plus units** `[T]`/`[M]` (claims 4–5). Write `excess = skeleton + u`. The scratch enumeration of all `194,560` seven-point
configurations at level `64` (all class sets, all lifts) in shapes with det excess `≥ 64` gives:
- `u ≥ 0` always (the lower squeeze of §91);
- `u = 0` whenever the skeleton is a multiple of `8` (`71,680`): the excess sits on the skeleton;
- `u ∈ {4, 12, 20, 28}` inside the band of the tier law when the skeleton is `≡ 4 mod 8` (`89,088`): the excess is a multiple of `8` (§40) and
  the units must lift it at least `4`;
- ties leave the band (`33,792`): inverted bands (skeleton `36` above the tier gap `32`, excess `40` or `48`), and the `1,024` configurations beyond
  one turn (skeleton `44`, tier gap `72`, excess `80`, `96`, `104`, `112`, counts `512`, `256`, `128`, `128`).

The maximum `112 = n + 48` is `(1, 9, 17, 49, 69, 97, 101)`, skeleton `44` plus `u = 68`. The units are the five-point units of §59: across the
committees of `(1, 37, 85, 93, 113, 117, 121)` the ratios `G_S²/det_S` agree only to depth `8` (`12` after removing a phase `ζ^{−8}`, `ζ^{−16}` or the
half turn), the five-point units `U_S²` vary at depth `8`, the spectator weights at `16`, and the rotations `Vand(η_S)/σ(Vand(η_S))` agree to
`n + 4`.

**What this does to the bound** `[D]`. The excess splits into a skeleton, finite combinatorics of the tree computable shape by shape, and a unit
part `u` carried by the five-point units, which is where everything beyond one turn lives for seven points at level `64`. A uniform bound needs
both: the largest skeleton per level (for nine points already `n + 24` at `128`) and a bound on `u`, the coherent correction (§93's effective
`2`-adic Leopoldt target names the same unit half). The tail counts beyond one turn halve with each step of `8` (`512, 256, 128, 128`), which is
the shape of a convergent integral over the population of the band, not yet a pointwise bound.

The prize is not proved.

## 95. The Weil index on the `2`-power clock: the Fourier transform of a chirp swaps the charts and lands on a hole `[P]` classical, trigonometric proof / `[T]` harness `o026ik` / `[D]`

**The picture.** The Fourier transform is the quarter turn of the time–frequency plane (§48); on a chirp it sends the rate `c` to `−1/c`, the
tangent chart to minus the cotangent chart (the metaplectic, or Weil, representation; over the reals Segal–Shale–Weil, over every local field
Weil). On the clock `Z/2^m` the same transform does three things the fold calculus already met separately: it kills the odd harmonics (the half
turn), it swaps the charts, and it multiplies by a phase that is a hole.

**Theorem** `[P]`. Let `m ≥ 2`, `e(t) = e^{2πit}`, `a` odd, `χ(a) = ±1` for `a ≡ ±1 mod 4`, and `F(ξ) = Σ_{x mod 2^m} e((ax² − xξ)/2^m)`, the Fourier
transform of the chirp `e(ax²/2^m)`, with `G(a, 2^m) = F(0)`.
1. `F(ξ) = 0` for odd `ξ`.
2. `F(2η) = G(a, 2^m)·e(−āη²/2^m)` with `ā = a^{−1} mod 2^m`: a chirp of rate `−1/a`.
3. `G(a, 2^m) = 2^{m/2}(1 + i^a)(2/a)^m`; equivalently `Σ_x cos(2πax²/2^m) = 2^{m/2}(2/a)^m` and `Σ_x sin(2πax²/2^m) = χ(a)·2^{m/2}(2/a)^m`.

*Proof, trigonometric.* (1) The half turn `x ↦ x + 2^{m−1}` fixes `ax²` modulo `2^m` (`a·2^m x + a·2^{2m−2} ≡ 0`) and multiplies the linear phase
by `cos(πξ) = −1` for odd `ξ`: the sum equals its negative, `cos(θ + π) = −cos θ`. (2) `a(x − āη)² ≡ ax² − 2xη + āη²`, and the shift by `āη` permutes
the clock; read as a slope, the rate `a ↦ −1/a` is `tan β ↦ tan(β + π/2) = −cot β`. (3) Two folds per step: for `k ≥ 4` write `x = u + 2^{k−1}v`, so
`x² ≡ u²` and `G(a, 2^k) = 2Σ_{u mod 2^{k−1}} e(au²/2^k)`; the even `u = 2w` give `G(a, 2^{k−2})`; the odd `u` have squares `≡ 1 mod 8`, each
residue `1 + 8j` hit twice, so they contribute `2e(a/2^k)Σ_{j mod 2^{k−3}} e(aj/2^{k−3}) = 0`, a full circle of phases whose cosines and sines sum to
zero. Hence `G(a, 2^k) = 2G(a, 2^{k−2})`. At the bottom, `G(a, 4) = 2(1 + i^a)` and `1 + i^a = √2(cos π/4 + iχ(a) sin π/4)`, the hole of chirality
`χ(a)`; and `G(a, 8) = 2 + 4ζ₈^a − 2 = 4ζ₈^a` with `ζ₈^a = ζ₈^{χ(a)}·e^{iπ(a − χ(a))/4}`, where `a − χ(a) ≡ 0` or `4 mod 8` and the factor is `(2/a)`.
Climbing two rungs at a time from `4` or `8` gives the formula. ∎ Checked exactly in `Z[ζ_{2^m}]` (`o026ik`): (1)–(2) for `m ≤ 8`, (3) and the
recursion for `m ≤ 10`, every odd `a`.

**In the fold calculus** `[D]`.
- *The holes are the Weil indices*: `G/|G| = ζ₈^{χ(a)}(2/a)^m`, the eighth root of unity where `tan = cot = ±1`, chosen by chirality.
- *The fold sign is the rung dependence*: each rung multiplies `G` by `√2·(2/a)`, with `√2 = 2cos(π/4)` the hole's real coordinate, the point that
  one fold sends to the quarter point (§44, `T₂(√2) = 0`); `(2/a)` is the sign of §74 and of the Talbot identity.
- *The sign splits the chiral class*: classes `1` and `7 mod 8` keep their phase at every rung, classes `3` and `5` alternate it; the chiral class
  `1 mod 4` splits into `1 mod 8` (fixed) and `5 mod 8` (alternating), the same split that forces the five-point energy floor (§19). For the
  prize's primes `p ≡ 1 mod 8` the phase is `ζ₈` at every rung.
- *Not proved*: that the fold plane's quarter turn on the Pell vectors (§71) is the Weil representation's `S`-element, or that §60's prefactor
  `i·(−1)^{(N−1)/2} = i^N = ζ₈^{2N}` is the Weil phase of the `2N` coordinates `η, ξ` of the points `[C]`; that would need the certificate written as
  a matrix coefficient of the Weil representation.

The prize is not proved.

## 96. The plot folds into one vector: the dihedral group of the square on the vector angle, and the fold plane's broken diagonal `[P]` / `[T]` harness `o026il` / `[D]`

**Intuition.** Exp and log are mirror images across the diagonal `y = x`; so are tan and cot, with the fixed line `tan = 1` at the angle `π/4`,
where one octave of the angle is one bit of the value (`tan α ≈ α` near the hole: in the log₂–log₂ chart the hole chart *is* the diagonal, and the
pole chart the anti-diagonal). Section 85 folded the plot by the mirror and the sign flip into a quarter of the circle. Adding the diagonal flip
completes the symmetry group of the hole square (§40), the dihedral group `D₄` of order eight, and the fundamental domain is the eighth-wedge
`0 ≤ α ≤ π/4`: **every point of the plot is one vector in that wedge**, its folded angle and nothing else. Read on the vector angle `α`, the eight
symmetries are the four rotations `α ↦ α + jπ/2` and the four reflections `α ↦ jπ/2 − α`: `j = 0` the sign flip, `j = 1` the diagonal flip
(tan ↔ cot, the exp/log mirror), `j = 2` the mirror across the other axis, `j = 3` the anti-diagonal. `[D]`

**Classes are orbits, chirality is orientation** `[P]` (claim 1). The Klein class `{±k + jn/2}` of a point `ζ_{2n}^k` is exactly the `D₄`-orbit of its
line, and each class has one representative line in the wedge (one odd `k < n/4`): the `n/8` classes *are* the wedge. The chiral condition
`k ≡ 1 mod 4` is a choice of orientation (the reflections send `1` to `3 mod 4`), and the two lifts of a class, `k` and `k + n/2`, are the quarter
turn, multiplication by `i`. So an admissible configuration is `N` distinct vectors in the wedge plus `N` orientation bits: one `N × 2` tensor
(the moment tensor `Σ_k η_k^i ξ_k^j` of §87 is built from exactly these vectors, the peer's `ξ = σ(η)/i` being the quarter-turned copy).

**The glued wave is the invariant** `[P]` (claim 2). `W(α) = min(|tan α|, |cot α|)` is `D₄`-invariant: the glue of §83 is the fold into the wedge, and the
folded coordinate is `d = |log₂ tan α|`, the octaves from the diagonal, infinite at the holes and poles, zero on the diagonal; the accident zone of
threshold `2^{−k}` (§91) is `d ≥ k`. The invariant harmonics are `sin 2α = ±2W/(1 + W²)`, the Weierstrass map and spectator weight of §77, and
`cos 4α = 1 − 8W²/(1 + W²)²`, the first harmonic the square allows. The pair `(tan α, cot α)` is not invariant but *covariant*: sign flip
`(−tan, −cot)`, diagonal flip `(cot, tan)`, quarter turn `(−cot, −tan)`: it transforms in the two-dimensional representation of `D₄`, the
representation of the plane itself. Checked for all wedge points at `n = 16 … 128`.

**The fold plane breaks the diagonal** `[P]`/`[T]` (claims 3, 4). The certificate's vector is `Z = T + ζ_n D` with hypotenuse `N(Z) = T² − dD²`, `d = ζ_{n/2}`
the plane's `−1` (§55). Swapping the legs sends the form to `D² − dT²`, not a multiple of itself: **the diagonal flip is not an isometry of the fold
plane**, because the plane's `−1` is not `−1`. Accordingly the moves available on the points do not realise it: the quarter turn, global or on
a single point (a change of lift), left `(exc_T, exc_D)` unchanged on forty configurations at level `64`, all of them tie cases, the certificate
always the deep leg and the anti-certificate never (claim 3; §67's capped tail, where lifts change the excess, is not in a generic sample).
What does realise the flip is the composition with the plane's conjugation `κ` (`d ↦ 1/d`, §66): `Z* = κD + ζ_n κT` satisfies

`N(Z*) = −d · κ(N(Z))` exactly,

a similarity, not an isometry, which swaps `v(sec)` and `v(csc)`, i.e. `exc_T ↔ exc_D` (claim 4). The `D₄`-invariant of the fold-plane vector angle
is therefore the same as on the plot: `v(sin 2φ) − n = exc_T + exc_D = max(exc_T, exc_D)`, the excess (one leg always has excess zero by the
ultrametric isosceles rule). **The excess is the depth of the dihedral invariant of the certificate's vector angle**, the fold-plane octaves from the
diagonal, as `d = |log₂ tan α|` is on the oscilloscope.

**Reading** `[D]`. The whole plot folds into one vector per point, and the certificate itself is one vector of the fold plane; the symmetries are the
eight of the square acting on angles, the invariant is the glued wave, and the only symmetry the fold plane refuses is the diagonal, which it
accepts only as a similarity through its conjugation. That refusal is the asymmetry between certificate and anti-certificate, tie and no-tie, and it
is the plane's `−1` once more (§65, §91). The prize is not proved.

## 97. Is this the Riemann hypothesis? The symmetry axis in both absolute values, base 5, no zeros in the tower, and positivity as what the prize replaces `[P]` / `[T]` harness `o026im` / `[D]`

**A correction first.** The functional equation is the symmetry, a theorem; the Riemann hypothesis is the claim that the *zeros* sit on the
symmetry axis `Re s = ½`. The base `e` enters through the Gamma factor, the archimedean place's share of the symmetry, not through a symmetry of
exp and log. So the question "does our accident zone sit on the axis" splits into three: what is the axis and its base in the 2-adic face, what
sits on it, and what plays the role of the zeros. `[D]`

**The 2-adic base is 5, not 2** `[P]` (claim 1). Section 42 argued that `2` is the `e` of the fold as time (Artin–Hasse). For the exp/log *symmetry* the
base is different: Iwasawa's variable for the prime `2` is `T = 5^s − 1`, because `5 = 1 + 4` is the topological generator of the units `1 + 4Z₂`
(`v₂(log 5) = 2`, and the powers of `5` exhaust the residues `1 mod 4` at every level), so `5^s = exp(s log 5)` is the 2-adic exponential in its
natural base. And `5` is the generator of the chiral Galois group `⟨5⟩` of §§57, 93: the chirality `k ≡ 1 mod 4` and the base of the 2-adic
symmetry are one fact. The two faces of the functional equation have two bases, `e` and `5`, and the fold's `2` is the step between octaves, not
the base of either exponential.

**What sits on the axis: the DFT of a character** `[P]` (claim 2). The Gauss sum `τ(χ) = Σ_a χ(a) ζ_f^a`, the root number of the functional equation
and the DFT of the harmonic `χ`, satisfies `τ(χ)τ(χ̄) = f` exactly, so `|τ| = √f` archimedean **and** `v(τ) = v(f)/2` 2-adic: it sits on the half-axis in
both absolute values, for every harmonic at every octave (`f = 16, 32, 64`). This is the Riemann hypothesis for the simplest exponential sum, a
Weil number of weight one, and the peer's §95 gives its phase on the circle. The cyclotomic orbits of §93 therefore do lie "on the axis" in the
sense the user asked, but only their DFT does: the individual conjugates `1 − ζ^a` have varying sizes (§90), and so does the certificate.

**What plays the role of the zeros: nothing** `[T]`/`[P]` (claim 3). The 2-adic L-functions of the even harmonics of the 2-power tower have **constant
depth across all octaves of `s`**: `v(L₂(1 − k, χ)) = v(−B_{k,χ}/k)` is `4` at `f = 16` and `12` at `f = 32` for every even primitive `χ` and every even
`k ≤ 32`. There are no zeros to place on an axis; the Iwasawa series of this tower are units up to a constant, which is the analytic face of
Weber's theorem that the class numbers of `Q(ζ_{2^m})` are all odd (via the 2-adic class number formula). The only singularity in the whole tower is
the pole of `ζ₂` itself at `s = 1`, `v₂(ζ₂(1 − k)) = −1 − v₂(k)`: the trivial harmonic, the hole. So in the 2-power cyclotomic world the
Riemann-hypothesis question is vacuous, and the depth of every 2-adic L-value is flat across octaves: the "accidents across octaves and harmonics"
the user asked about do not exist on the L-function side at all.

**What the prize is instead: positivity** `[D]`/`[T]` (claim 4). Weil's criterion says the Riemann hypothesis is equivalent to the *positivity* of a
quadratic form, and archimedean Gram determinants are sums of squares that cannot cancel. The fold plane has no such positivity: by the peer's
§94 every Cauchy–Binet term of the moment determinant `D₅` is minus a fold-plane norm `N_{L/K}(Vand(η_S))`, and the norm form `T² − dD²` of §96
is not positive because the plane's `−1` is `d`, so norms cancel and the cancellation is the accident. The archimedean face of the *same*
21-term sum confirms that it is not a Gram determinant either: on forty seven-point configurations at level `64` the terms had mixed signs
(`7` to `21` positive of `21`) and cancelled by under `3` bits in `39` cases, `8.4` bits in one, while the 2-adic skeleton excess was `16` in all forty.
The two faces of the moment determinant are unrelated in size, as the product formula promises only for norms. **The statement that replaces
the Riemann hypothesis in the fold plane is not "zeros on an axis" but "bounded cancellation": the sum of fold-plane norms over the committees
loses at most a constant plus the energy**, an effective positivity in a plane whose `−1` is not `−1`.

**Reading.** Base `e` becomes base `5`; the DFT of each harmonic sits exactly on the half-axis in both absolute values; the L-functions of the tower
have no zeros and flat depth across octaves; and the prize's content is the positivity Weil's criterion would give for free archimedeanly and the
fold plane withholds. The prize is not proved.

## 98. The area of interest and fair darts: accidents are not darts in the fold plane, the dart is the unit part on a deterministic skeleton, and the tail thins by four per octave `[P]` / `[T]` / `[M]` harness `o026in` / `[D]`

**Intuition.** A fair dart is a point thrown uniformly into the fold plane. Every extra digit of agreement halves the area, so if accidents were fair
darts the number of configurations with excess at least `e` would halve at every digit. The parity law allows only every other digit, so the fair
prediction is one bit per `8` ticks, the tail rate §82 measured. The question is whether the census is fair, where it is not, and where the counts
converge. `[D]`

**The area of interest** `[P]`. The accident of excess `e` is the event that the certificate's vector lies within `e` ticks of the anti-certificate's
axis, `v(T) − v(D) ≥ e` (§55, §96). For independent uniform legs on a line with residue field `F₂` the Haar measure of that cross is
`Σ_j 2^{−j−1}·2^{−j−e} = (2/3)·2^{−e}` per digit: the region is a cross around the axes of thickness `2^{−e}`, and its area is linear in the threshold, as the
angular measure of the archimedean accident zone is (§91), while the area *under the tangent* was quadratic. Fair darts simulated in the channel
field `K` (`π_K = 4` ticks): the sum of an even number of random units has depth `0` or `4 mod 8` and loses one bit per `4` ticks; on the
conjugation-twisted line `κx = −x/d` (§66) the depth is `4 mod 8` only and loses one bit per `8` ticks, `P(v ≥ 4 + 8j) = 2^{−j}` to within `0.02` on
`20,000` darts (claim 1). So the fair-dart law the parity law permits is **one bit per eight ticks on the twisted line**.

**The census** `[T]` (claims 2–4; excess `= v(G) − 4N − n − E_min`; level `32` exhaustive, `1,024`; level `64` `20,000` random; level `128` `3,000`; nine points at
`64` `3,000`). Three things the darts do not predict:

1. *The floor is a law, not a dart.* Every configuration with an odd number of cheapest committees has excess exactly `0`, every one with an even
   number has excess at least `8`, without exception in all four censuses (`31%`, `38%`, `27%` odd at `64`, `128`, nine points). The bottom of the
   distribution is the tier law of §79, deterministic.
2. *The body is bumpy and heavy.* At level `64` the counts at excess `8, 16, …` are `2698, 6117, 2351, 991, 446, 802, 96, 170, 140, 5, 0, 2, 1, 2`: peaks at
   `16` and `48`, then a **cliff after `72 = n + 8`**, beyond which lie `10` of `20,000`. At level `128`: `277, 618, 286, 244, 129, 150, 70, 50, 18, 16, 3, 8, 2, 1, 0, 1`
   up to `128`, no cliff within one turn in `3,000` draws, decaying by about one bit per `12` ticks, slower than fair darts. The bumps are the
   peer's §94: the skeleton depends only on the shape of the binary tree of the class set, so the body is the combinatorial distribution of
   shapes, not a random depth.
3. *The dart is the unit part.* With the skeleton `excess′` of the Cauchy–Binet determinant (§87), `u = excess − excess′` is `0` in `534/600` at level `64`
   and `282/300` at level `128`, and otherwise in `{4, 12, 20, 28}` (in the full `3,000`: up to `52`, counts `133, 78, 20, 29, 1, 1`), always `4 mod 8`: the parity
   law lives in `u`, and `u` decays by roughly a half per `8` ticks, as a fair dart on the twisted line should, with a cliff near half a turn. **The
   excess is a deterministic skeleton plus a fair dart of a few digits**, and the dart is thrown only at ties (claim 5).

**Where the counts converge** `[M]` (claim 4). Relative to the turn the tail thins with the level: `P(excess ≥ n/2) = 2655/20000 = 0.13` at `64` and
`99/3000 = 0.033` at `128`, a factor four per octave; `P(excess ≥ n) = 320/20000 = 0.016` at `64` and `1/3000` at `128`. A fair-dart model is
level-independent; the census is not. As the level grows, the fraction of configurations whose accident reaches a fixed fraction of a turn
converges to zero, roughly as `4^{−octave}`: the deep accidents are a vanishing fraction, but the statement the prize needs is about the maximum,
not the fraction, and the maximum in these samples sits at one turn (`112 = n + 48` at `64`, `128 = n` at `128`), where §88 placed it.

**Reading** `[D]`. The area of interest is a thin cross of measure `(2/3)2^{−e}` around the axes; fair darts into it would give one bit per eight
ticks, and that law does hold, but only for the unit part `u` on top of a skeleton that is a deterministic function of the tree shape. The
accident is therefore mostly *shape*, read off a `5 × 5` determinant of moments, plus a dart of at most a few digits thrown when tiers tie.
The prize's bound splits accordingly: a combinatorial bound on the skeleton over shapes (the peer finds it crossing one turn for nine
points) and a bound on the dart, which by the no-small-rotations lemma (§91) can only be at the boundary or beyond a turn. The prize is
not proved.

## 99. The second glue, hole to pole: the doubled angle is the glue, the harmonic is the glued chart, and its depth is one turn plus the excess on both faces `[P]` / `[T]` harness `o026io` / `[D]`

**Intuition.** The first glue (§83) joined tan to cot at the diagonal `tan = 1` and gave the wave `W = min(|tan|, |cot|)`, with a kink at the diagonal
and zeros at both the hole and the pole. The second glue the user asks for joins those two zeros, `0` with `∞`. That is what the doubling
`θ ↦ 2θ` does: `θ = 0` and `θ = π/2` land on the same hole of the doubled angle. **The second glue is the fold.** And the doubly glued function
is not a new invention: it is the dihedral harmonic `sin 2θ` of §96, smooth where `W` had its kink. `[D]`

**The glue is exact** `[P]` (claim 1). The half-sum and half-difference of tan and cot are the doubled angle's cosecant and cotangent:

    (tan θ + cot θ)/2 = csc 2θ,    (cot θ − tan θ)/2 = cot 2θ,    csc² 2θ − cot² 2θ = tan θ · cot θ = 1.

The Pythagorean identity of the doubled angle is the statement `tan · cot = 1`; the fold series `cot θ − 2cot 2θ = tan θ` of §83 is the second
formula rearranged. The doubly glued chart is `sin 2θ = 2/(tan θ + cot θ)`, the harmonic mean of tan and cot up to the factor two, and `csc 2θ` is
their arithmetic mean: **the inequality `|sin 2θ| ≤ 1` is AM–GM for the pair (tan, cot)**, whose geometric mean is `1`, with equality exactly on the
diagonal. On the value circle (the projective line, `0` and `∞` antipodal) the dihedral group acts by `t ↦ ±t, ±1/t`, and the quarter turn
`t ↦ −1/t`, which swaps `0` and `∞`, is the one the doubling quotients out.

**Its depth on the archimedean face** `[P]` (claim 2). Jensen's formula gives the mean of `log₂|sin 2θ|` over the circle as exactly `−1`: the doubly glued
chart sits **one bit down on average**, the bit being the `2` in `sin 2θ = (z² − z̄²)/2i`. Its area over a quarter turn is exactly `1`. The accident zone
`{|sin 2θ| < ε}` has angular measure `2 arcsin ε = 2ε + ε³/3 + …` per half turn, linear in the threshold like the fold-plane cross of §98 (the area
*under* the tangent of §91 was quadratic; the measure of angles is linear).

**Its depth on the fold-plane face** `[P]` §55 / `[T]` (claim 3). In the fold plane the doubly glued chart is `sin 2φ = 2TD/N(Z)`, and §55 gave
`v(sin 2φ) = n + excess`: **one turn plus the excess**, the turn being the same `2`. Over the Galois orbit the product formula turns this into an
archimedean statement: the 2-part of `Norm(2TD)/Norm(N(Z))` is exactly `2^{n + excess}` (eight configurations at level `64`), and the mean over the
`n` embeddings of `log₂|σ(sin 2φ)|` is exactly `1 + excess/n + (odd accidents)/n`. So on both faces the glued chart carries one bit by construction;
on the circle that is all (Jensen, `−1`), in the fold plane the excess is added to it, and on the oscilloscope the odd accidents swamp everything
(the orbit mean ranged from `−1.2` to `+1.6` bits), as §90 found.

**Reading** `[D]`. Glue once and you fold the plot into the wedge (§96); glue twice and you double the angle (§75): the glues are the dihedral
quotients, and the fold is the second of them. The doubly glued chart is the dihedral harmonic, one bit down on the circle by Jensen, one turn
plus the excess deep in the fold plane by Pythagoras, and the excess is exactly what the fold plane adds to the circle's fair bit. The prize is
not proved.

## 100. The prize, the two primes, the powers of two and the rate: the sampling/budget dictionary `[P]` / `[T]` harness `o026ip` / `[D]`

**Intuition.** The prize lives between two primes. The prime `2` is the smooth domain: the horizon `n = 2^M`, the `M` folds of the FFT, the
ticks, clicks and turns of this note. The prize prime `p` is the field: it pays for every sample in bits, `log₂ p` of them. The two are linked by
one number, the 2-adicity of `p ∓ 1`, which says how many octaves the field has room for; the rate says how many of those octaves the code
gives away; the Johnson radius is half of them and capacity all of them; and the budget is the entropy of the agreement pattern against the
bits the field pays per excess sample. In the certificate's own arithmetic the same budget appears as the product formula: the bits of its norm
are spent either 2-adically (depth, the geometry) or at odd primes (the accidents the prize prime could be one of). `[D]`

**The two primes** `[P]` (claim 1). The smooth domain of `2^M` points exists in `F_p` iff `2^M | p − 1` (multiplicative) or `2^M | p + 1` (the circle, the
norm-one torus of `F_{p²}`, which is the fold plane's rotation group of §55 reduced mod `p`). The menu:

    Goldilocks  2^64 − 2^32 + 1   v₂(p−1) = 32      BabyBear  2^31 − 2^27 + 1   27      KoalaBear  2^31 − 2^24 + 1   24
    BLS12-381 r                   v₂(r−1) = 32      Mersenne31  2^31 − 1        v₂(p+1) = 31, p ≡ 7 mod 8: the circle has exactly 2^31 points.

So the horizon is capped at `M ≤ 32, 27, 24, 32, 31` octaves: **the number of FFT stages is the 2-adicity of the field**, and every statement of this
note "for all `n = 2^M`" is used at `M` up to that cap. The Mersenne case is the fold plane itself: `p ≡ 7 mod 8` makes `−1` a non-square, the
plane `F_p(i)` has a circle of `p + 1 = 2^31` points, and the doubling map `(x, y) ↦ (2x² − 1, 2xy)` is the fold.

**The rate in octaves** `[P]` (claim 2). With `ρ = 2^{−r}` the code puts `r` folds between dimension and domain. The Johnson radius `1 − √ρ` is
agreement `√ρ = 2^{−r/2}`: **half the octaves**. Capacity `1 − ρ` is agreement `2^{−r}`: all of them. The prize asks for the four rates `r = 1, 2, 3, 4`
(scoreboard note), i.e. **to close the second half of the octaves**, from `r/2` to `r`; the excess dictionary's `w/n = capacity − δ` is the agreement
beyond `k` in units of the horizon, the part of the second half that is being claimed.

**The budget** `[T]` (claim 3). The linter's floor is a pigeonhole: `log₂ C(n, m) + budget > (w + ext) log₂ p` means more agreement patterns than
the field can tell apart, and then the list predicate fails. In words: **each excess sample `w = m − k` pays `log₂ p` bits, against the entropy
`n·H₂(1 − δ)` of the agreement pattern.** At the menu (reproduced): unsafe agreement `8,650,567` at Goldilocks `n = 2^{24}, ρ = ½`; `1,142,637` at
`ρ = 1/16`; `291,051` at BabyBear `2^{20}, ρ = ¼`; `302,418` at KoalaBear `2^{21}, ρ = ⅛`. The certified reserve below capacity is
`H₂(1 − δ)/log₂ q`, between `2^{−7.5}` and `2^{−5}`: the field's bits per sample, divided into the pattern entropy, is the width of the strip
below capacity that no argument can claim. The band between Johnson and this floor is the prize's territory, the linter's amber.

**One budget, three norms, in the certificate** `[T]` (claim 4). For `G ∈ Z[ζ_{2n}]` the product formula reads `log₂|Norm G| = v(G) + log₂(odd part)`,
and since `v_L(2) = n = [L : Q₂]`, **a tick of the certificate is a bit of its norm**. Twelve generic seven-point certificates at level `64`:

    total 337 … 581 bits  =  172 two-adic bits (n + 4N + E_min + 16, the same in all twelve)  +  165 … 409 odd bits.

The 2-adic part is the geometry, fixed by horizon, size, energy and the generic excess; the odd part is the room for accidents at odd primes,
`5` to `13` primes of `31` bits' worth, and none of the five menu primes divides any of the twelve norms (an accident at `p` is a coincidence of
probability about `n/p`, §86). **One turn of 2-adic excess costs the odd part exactly `n` bits**: at level `64` that is one Goldilocks prime. This is the
"three norms, one budget" of §9 made numerical, and it says what the prize's depth bound buys and does not buy: it fixes the 2-adic share of the
budget to within a turn, leaving the odd share, where the prize prime lives, to the counting of (O2) and the residue at the named prime (O3).

**The sampling/budget dictionary** `[D]`.

    sampling grid        the 2^M roots of unity in F_p (or the circle)      — exists iff M ≤ v₂(p ∓ 1)
    stages / horizon     M folds, each a decimation by 2                      — ticks: 1, clicks: n/2, turns: n
    rate                 r octaves between k and n                            — Johnson = r/2 octaves, capacity = r
    sample budget        log₂ p bits per excess sample w = m − k              — against entropy n·H₂(1 − δ)
    reserve              H₂(1 − δ)/log₂ q below capacity (2^{−5}…2^{−7.5})      — the strip nobody can claim
    certificate budget   log₂|Norm G| = v(G) + log₂ odd                      — ticks of G = bits of Norm G
    2-adic share         n + 4N + E_min + excess                              — the geometry; the prize bounds the last term
    odd share            the rest                                             — where an accident at p would have to live

The prize is not proved.

## 101. The squares are the perpendicular axes wrapped inside one another: squaring is the fold, rung by rung `[P]` / `[T]` harness `o026iq` / `[D]`

**Intuition.** Yes. Squaring a point of the circle doubles its angle, so it wraps the circle twice around itself: antipodes become one point, the
`2^{k+1}`-gon lands two-to-one on the `2^k`-gon. Under that wrap the two perpendicular axes `{±1}` and `{±i}` land on the two *points* `1` and `−1` of a
single axis, and the two diagonals (the odd eighth roots) land on the perpendicular axis `{±i}`. So the hole square of §40 at one rung is the
axes-plus-diagonals of the next rung folded inside it, and the two holes `±1` are the square folded once more. The squares of the tower are
nested wrappings: **every rung is the previous one wrapped twice, axes into points, diagonals into axes.** In the fold plane this is literal: the
perpendicular axis is the parallel one times a square root of the plane's `−1`, and squaring sends it back to the parallel axis with that twist. `[D]`

**On the circle** `[P]` (claim 1). `z ↦ z²` maps the `2m`-gon onto the `m`-gon two-to-one with `z` and `−z` identified; `(±1)² = 1`, `(±i)² = −1`, and the
odd eighth roots square to `±i`. The hole square `μ₄` is the image of `μ₈`, and the two holes `μ₂` the image of `μ₄`: the squares are the squares.

**In the fold plane** `[P]`/`[T]` (claim 2). `L = K(ζ_n)` with `ζ_n² = d`, the plane's `−1`: the perpendicular axis `ζ_n K` squares into the parallel axis,
`(ζ_n D)² = dD²`, and for `Z = T + ζ_n D`

    Z² = (T² + dD²) + ζ_n·(2TD),        N(Z) = T² − (ζ_n D)²,

exactly as `|x + iy|² = x² − (iy)²` with `ζ_n` for `i` and `d` for `−1`. The squares of *both* axes land on the parallel axis and their product on the
perpendicular one: squaring interleaves the axes, which is the doubled angle of §75 and the second glue of §99 (`T² + dD² ↔ cos 2φ`, `2TD ↔ sin 2φ`).
Checked exactly on five certificates at level `64`.

**The rungs wrap to one turn** `[P]`/`[T]` (claim 3). With `π = ζ_{2n} − 1` the uniformizer of a rung, `π² = (ζ_n − 1) − 2π`, so

    v(π² − (ζ_n − 1)) = n + 1:

**the square of a rung's uniformizer is the next rung's uniformizer up to one turn and a tick**, for `n = 8 … 128`. Likewise `(1 + π)² = 1 + π² + 2π`:
squaring a 1-unit moves digit `j` to digit `2j` up to a turn, the Pascal digit matrix `u ↦ u² + 2u` of §76. This is the arithmetic form of "wrapped
inside one another": the rungs of the tower are the successive squares, each exact to a turn, and the turn is the `2` of `2π` and `2TD`.

**An accident is a perpendicular vector** `[T]` (claim 4). On the same certificates `v(T) − v(D) = excess > 0`: the vector hugs the perpendicular
axis. Its square has perpendicular component `2TD` deeper than the parallel component `T² + dD²` by exactly `n + excess`, and its fourth power by
`2n + excess` (§75): **after one squaring the accident sits on the parallel axis, and every further squaring buries it one turn deeper.** The fold
hides the accident, which is why the lighthouse of §67 sees it only through the remainder and why fold invariance of the excess holds except at the
caps: the square has folded the perpendicular axis into the parallel one.

**Reading** `[D]`. The squares are the fold. The hole square is the next rung wrapped twice; the plane's `−1` is the square of the perpendicular unit;
the uniformizers square into one another to a turn; and the accident, a vector along the perpendicular axis, is the one thing the square cannot
show, because the square puts both axes on one line. The prize is not proved.

## 102. FFT winding and the center of gravity of the polygon: the windings are flat 2-adically, octaves square into one another to a turn, and the nearly saturated polygon's center is the missing point `[P]` / `[T]` harness `o026ir` / `[D]`

**Intuition.** FFT winding is the picture of the Fourier transform in which the signal is wrapped around the circle at frequency `m` and the
coefficient is read off as the *center of gravity* of the wrapped curve. Our signal is a polygon, `N` unit masses at `ζ_{2n}^{k_i}`. Winding at
frequency `m` sends each mass to `ζ^{mk_i}`, and the center of gravity of the wound polygon is

`c_m = p_m / N`,   `p_m = Σ_i ζ^{m k_i}`,

the `m`-th power sum, which is the DFT of the polygon's indicator. The octaves `m = 2^j` are the folds: the center of gravity of the `j`-times
folded polygon. Newton's identities write the Pell coordinates `e_1, …, e_N` as polynomials in `p_1, …, p_N` (claim 1): **the certificate sees
only the first `N` windings**, the subharmonics up to `N`, and everything about the polygon's higher windings is redundant. `[D]`/`[P]`

**The 2-adic FFT of a chiral polygon is flat** `[P]`/`[T]` (claim 2). For odd `N`, every winding `p_m` is a sum of an odd number of units of the fold
plane, hence a unit: `v(p_m) = 0` for every `m` (all `2n − 1` frequencies, ten polygons at level `64`). Archimedean, no winding ever vanishes
either: a vanishing sum of `2`-power roots of unity is a sum of antipodal pairs (Lam–Leung), impossible for an odd number of points (sampled
minimum `|p_m| = 0.24`). And the spectrum is antiperiodic, `p_{m+n} = −p_m`, the quarter-turn antiperiodicity of §89. **So no single winding is ever
deep; the depth of the certificate is entirely the interference between windings**, the determinant of the moment tensor of §87: a Gram matrix
of windings whose entries are all units and whose determinant is not.

**Across octaves the centers square into one another to a turn** `[P]`/`[T]` (claim 3). `p_{2m} − p_m² = −2 e_2(wound polygon)`, so

`v(p_{2m} − p_m²) = n + v(e_2(ζ^{mk}))`:

exactly one turn when `C(N, 2)` is odd (`N = 7`: `630/630` cases), more than a turn when it is even (`N = 5`, every case). The center of gravity
of the folded polygon is the square of the unfolded one, modulo a turn: the Frobenius digit map of §101 read on the spectrum. The sign of the
correction is the `2` of `2e_2`, the same turn as in `2TD` and `2π`.

**The octave track, and the missing point** `[P]`/`[T]` (claim 4). Write `2n = 2^M`. The lift of a point (`k` versus `k + n/2`) changes `ζ^{2^j k}` by
`ζ^{2^{j−1} n} = (−1)^{2^{j−1}}`, so the lifts matter at `j = 0, 1` and **stop mattering from the second octave on**. The saturated polygon, one point
in each of the `n/8` classes, is balanced at every octave `j ≥ 2` (its wound points fill a coset of a subgroup). Hence for `N = n/8 − 1`, seven of
eight classes at level `64` or fifteen of sixteen at level `128`, the centre of gravity at every octave `2 ≤ j ≤ M − 3` is **exactly `1/N` in
modulus: minus the missing point.** At `j = M − 3` the points sit at `±ζ_8` and the center is `(n_1 − n_5)/N = ±1/N`; at `j = M − 2` all points coincide
at `i` and at `j = M − 1` at `−1`, `|c| = 1`: the chirality `k ≡ 1 mod 4` is the statement that the polygon winds to the single point `i` two octaves
before the end. The first two octaves carry the lifts, the middle octaves carry the complement of the configuration, the last two carry only the
chirality.

**Reading** `[D]`. The windings are the centers of gravity, the octaves are the folds, and three facts organise them: flat 2-adically for odd `N`
(no winding is an accident), squares of each other to one turn across octaves (the Frobenius), and a complement principle from the second octave
on (the center of the wound polygon is minus the center of what is missing, lifts forgotten). The certificate's depth is none of these; it is the
determinant of the first `N` windings, and the question of the prize is how deep a Gram determinant of flat windings can be. The prize is not
proved.

## 103. How deep can a Gram determinant of flat windings be? Paired invariant factors, level invariance, the dilation law, and the pair-sum ceiling `[T]` / `[D]` harness `o026is`

**Intuition.** The moment determinant `D₅` of §87 is a determinant of flat windings (§102): every entry a unit-sum, the depth pure interference.
Three structural facts answer "how deep". Its invariant factors come in pairs, so its depth is even and is twice a sum of two numbers, the first
of which is a pair-energy quantity. Its excess over the floor, the skeleton, does not depend on the level at all, only on the shape of the dyadic
tree of the points. And unfolding the tree one octave (`k ↦ 2k − 1`) doubles the skeleton. So the deepest skeleton is a *fixed fraction of a turn*,
determined by the shape, preserved under unfolding, and growing linearly with the level: three quarters of a turn for seven points, nineteen
sixteenths for nine, as far as the data reach. The one ceiling that is never approached is the full pair sum. `[D]`

**Paired invariant factors** `[T]` (claim 1). Over the valuation ring the Smith normal form of `M` has invariant factors `d_1 | d_2 | … | d_5`, and
`v(d_1 ⋯ d_r)` is the minimal valuation of an `r × r` minor. On `32` random configurations and on every extremal shape below,

`(v(d_1), …, v(d_5)) = (0, a, a, b, b)`.

`d_1` is a unit because `M_{00} = N` is odd (chirality again); `d_2 = d_3` and `d_4 = d_5` is the pairing of the plane's two-dimensional
representation (§96): `ξ` is the quarter-turned `η`, and the factors come in conjugate pairs. So `v(D₅) = 2(a + b)`, and `a = v(d_2)` is the depth
of the shallowest `2 × 2` minor, which by the Lagrange identity `M_{00}M_{11} − M_{01}M_{10} = Σ_{k<l}(η_k − η_l)(ξ_k − ξ_l)` is a sum over pairs: **the
first half of the depth is pair energy, the second half, `b`, is where the shape acts.** Generic seven points at level `64`: `(0, 38, 38, 62, 62)`;
the deep shape `[1, 9, 17, 49, 69, 97, 101]`: `(0, 46, 46, 106, 106)`; the deep nine-point shape at `128`: `(0, 110, 110, 182, 182)`.

**Level invariance** `[T]` (claim 2). A configuration admissible at level `n` is admissible at every higher level, and its skeleton does not move:
`44` at levels `64, 128, 256` for the deep seven-point shape, `76` and `152` at `128` and `256` for the extremal shapes found at `128`. The certificate's
excess *does* move (the deep shape has excess `112` at `64`, its native level, and `80` at `128` and `256`): the extra `32` at level `64` was a cap, a
tie of the unit part `u` (§98), not skeleton. **The skeleton is a function of the shape alone**, as the peer's §94 found by enumeration.

**The dilation law** `[T]` (claim 3). Unfolding the tree one octave, `k ↦ 2k − 1` at level `2n`, doubles every pair energy exactly and doubles the
skeleton up to `4`:

    seven points   44 → 92 → 188 → 380   at levels 64 → 128 → 256 → 512   = 3n/4 − 4 at every level
    nine points    152 → 304 → 608       at levels 128 → 256 → 512        = 19n/16 at every level
    nine points    64 → 128 → 256        (the level-64 extremal of the search)
    seven points   76 → 156              (the other level-128 shape)

and the dilation of the level-`64` extremal, `92`, is exactly the exhaustive level-`128` maximum of §94: **the deepest shape at the next level is the
unfolded deepest shape.** (A hill-climb over single swaps found `36, 64, 76, 152, 56, 240` at the six level/size pairs, below the dilation values at
`256`: the search is weaker than the construction.) Consequently the deepest skeleton grows at least linearly with the level, and the statement
"skeleton `≤` one turn `+` constant" is **false for nine points** in the `E_min` normalisation: `19n/16` exceeds a turn by `3n/16`, growing. For seven
points the fraction `3/4` stays below a turn, by `n/4 + 4`.

**The pair-sum ceiling** `[T]` (claim 4). Measured against the full pair sum `P_all = Σ_{all pairs} v(η_i − η_j)` instead of `E_min`, the slack
`n + P_all + 20 − v(G)` lies between `98` and `146` on `25` random seven-point configurations at level `64` (minimum `98` at excess `16`; a configuration of
excess `72` has slack `106`), is `66` on the capped deep shape at its native level (the smallest seen), `98` for the same shape at `128` and `256`, and
`162, 226, 282, 328, 440, 600, 824` on the other extremal shapes and their dilations. **The deep skeleton is paid for by the extra pairs**: clustering,
which deepens the Gram determinant, raises `P_all` faster. The visibility bound `v(G) ≤ n + P_all + 20` of the Galois lane holds with at least `66`
ticks to spare on everything tested, and the dilations *increase* the slack.

**Answer** `[D]`. A Gram determinant of flat windings can be as deep as a shape-determined fraction of a turn beyond its `E_min` floor, `3/4` for seven
points and `19/16` for nine on the deepest shapes known, the fraction preserved by unfolding and the depth therefore unbounded in absolute terms as
the level grows; its depth is `2(a + b)` with `a` pair energy and `b` the shape's contribution; and it never comes within `66` ticks of the full
pair-sum ceiling. The right normalisation of the prize's depth bound is the pair sum, not the cheapest committee; in that normalisation the
question becomes why `b` cannot exceed what the extra pairs pay for. The prize is not proved.

## 104. The pair-sum ceiling, exhaustively: slack at least 66 over every seven-point class set at level 64, the cap is a native-level effect, and two cancellation mechanisms refuted `[T]` / `[X]`-grade negatives / `[D]` harness `o026it`

**Intuition.** Section 103 moved the prize's depth bound to the pair-sum normalisation, `v(G) ≤ n + P_all + 20`, where the deep skeleton is paid by
the extra pairs. This section asks how much room that ceiling leaves, over *all* class sets rather than samples, where its tightest case comes
from, and whether the obvious mechanism for bounding the cancellation, that two committees can only agree as deeply as the points that
distinguish them are close, is true. The room is at least `66` ticks at level `64`; the tightest case is a cap at the deep shape's native level,
which disappears one octave up; and the obvious mechanism is false, twice. `[D]`

**The exhaustive slack census** `[T]` (claim 1). With `slack = n + P_all + 20 − v(G)`, over every class set (one lift each):

    level 32, N = 7      8 class sets       slack = 98 on all
    level 64, N = 7      11,440 class sets  slack ≥ 66: one at 66, one at 74, two at 82, then 1,156 at 98; max 162
    level 64, N = 9      11,440 class sets  slack ≥ 248 (1,152 at 248); max 328

On the deep seven-point family (excess `≥ 80`) `slack = 178 − excess` exactly: all of the deep tail is **one shape**, `P_all − E_min = 186`, with the excess
varying by lift. For nine points the ceiling is far away: `36` pairs pay for a skeleton that only reaches `19/16` of a turn. The slack therefore grows
with `N` roughly like the energy of the spectator pairs, and the pair-sum bound, while safe on everything computed, is tight only at five points
(where it is the five-point lemma, slack `0`) and loose by `66` to `248` beyond.

**The cap is a native-level effect** `[T]` (claim 2). Over all `128` lifts of the deep shape at its native level `64` the excess is `48, 80, 96, 104, 112`
(`64, 32, 16, 8, 8` lifts), `u = excess − skeleton` up to `68`, slack down to `66`. The *same* shape dilated to level `128` has `u ≤ 12` and slack `≥ 218`; the
level-`128` extremal seven-point shape has `u ≤ 4`; the extremal nine-point shapes have `u = 0` on all `512` lifts at both levels. The lift bit is the
top bit of the clock, and it interacts with the shape only when the shape's deepest pairs sit just below it: **the cap is the lift bit touching
the shape**, and one octave up the two are separated and the unit part collapses. So the record `u = 68` is not the beginning of a growing
tail; it is a boundary effect of the native level, which §67's "caps and transients" and §98's cliff saw from the other side.

**Two mechanisms refuted** `[T]` negative (claim 3). Write `t_S = G₅(S)·w_S` for the committee terms (§79). The natural guess that two
committees `S` and `S' = S − a + b` can cancel only as deep as `a` and `b` are close relative to `S` is false: on `40` random configurations at level `64`
(`1,322` tied pairs) the gain `v(t_S ± t_{S'}) − v(t_S)` reaches `88` with `E(a, b) = 6 = min_c E(a, c)`, the swapped points as far apart as the clock
allows. The second guess, that deep two-term agreements are Galois-conjugate committees (the degenerate multiplets of §38), is also false: of the
`47` pairs with gain `≥ 48`, `7` are conjugate and `40` are not. **The cancellation between committee terms is not a two-body phenomenon**: it is not
read off the swapped pair, nor off the Galois orbit, which is consistent with §94's finding that the skeleton is a function of the whole tree shape.

**Reading** `[D]`. The pair-sum ceiling holds exhaustively at level `64` with room `66` for seven points and `248` for nine; its tightest case is a lift
cap that one octave dissolves; and the way to prove it is not through pairs of committees. What is left is a statement about the shape: the
cancellation depth `b` of §103 is a tree invariant, and the proof must read it off the tree as the peer's enumeration does, not off any two
members. The prize is not proved.

## 105. Harmonics and depth on one axis: the depth is whole turns plus a position on the clock, and the position is a characteristic-2 multiplicity `[P]` / `[T]` harness `o026iu` / `[D]`

**Intuition.** Put the harmonics and the depth on the same plot. The horizontal axis is the position on the clock, `0 … n − 1`, a string of
binary digits; the vertical axis is depth in turns. The harmonics are bars: at corner `e` the bar is the `2`-content of the wound count `c_e`.
The chord expansion `G = Σ_j b_j π^j` of §28 is a cloud of dots at `(j, v_2(b_j) + j/n)`, and the lowest dot is the certificate's depth. What the
plot shows is that **the depth is a number of whole turns plus a position on the clock**: the turns are the gcd of the bars, read off the
harmonics alone, and the sub-turn part is a *position*, a set of octaves. "Mod powers of `2` is the position of the binary digit" is exact: the
fractional turn of the certificate is a bit pattern on the harmonic axis. `[D]`

**The identity** `[P]` (claim 1). Let `m = min_e v_2(c_e)` be the content (the wound signal of §0 is half-turn symmetric modulo `2^m`), `H = G/2^m`,
and `j* = ord_{x=1}(H mod 2)` the multiplicity of `x = 1` in `H` reduced into `F_2[x]/(x + 1)^n = Z[ζ_{2n}]/2`, where every `2`-power root of unity is
`1`. Then

    v(G) = n·m + j*,   0 ≤ j* < n.

Proof: `π^n = 2·unit`, so `v(H) < n` for a primitive `H`, and below one turn the `π`-adic valuation is computed in the residue ring. The Hasse
derivative of order `j` at `1` is `Σ_e h_e C(e, j)`, and by Lucas `C(e, j)` is odd iff the bits of `j` lie in `e`: `j*` is the least `j` whose
superset-sum parity `Σ_{e ⊇ j} h_e` is odd, the lowest monomial of the algebraic normal form of the parity pattern in the weight `Σ_{b ∈ j} 2^b`.
In the chord-product basis of §28 the leading parity term of `H` is the product of the chords `ζ^{2^b} − 1` over the octaves `b` in `j*`, of depth
`j*`. Checked on `420` random configurations at levels `32`, `64`, `128` (seven and nine points), with the multiplicity computed both by the
Möbius transform and by division in `F_2[x]`.

**The digit rule from the harmonic side** `[T]` (claim 2). `j* ≡ 4 (mod 8)` on all `420`: the bit pattern of `j*` always contains octave `2` and never
octaves `0` or `1`. The leading parity term never uses the chords of the two finest clocks. This is the digit selection rule of the fold plane
(§57, §64) seen from the wound counts.

**The excess is an odometer** `[T]` (claim 3). `excess = (n·m − floor) + j*`. Level `64`, seven points: excess `0` is content `2` with `j* = 28` or
`36` (the floor is `2` turns plus `28` or `36`); excess `8, 16, 24` keep the content and move `j*` up by `8`; at `j* = 60` the next step carries,
`j* → 4` and the content gains a turn. Named: `(1, 37, 85, 93, 113, 117, 121) = (2 turns, 28)`, `(1, 5, 13, 21, 29, 45, 61) = (3, 12)`,
`(21, 45, 61, 69, 77, 97, 101) = (3, 28)`, and the deepest tail configuration of §94, `(1, 9, 17, 49, 69, 97, 101) = (4, 36)`: four turns of
content against a floor of `2.8` turns. **The tail beyond one turn is a content event**: the wound signal is half-turn symmetric one bit deeper
than the floor allows, and the position only fills in the rest of the turn.

**The floor is characteristic `2`** `[P]` (claim 4). In `F_2[x]`, `x^d + 1 = (x^{d'} + 1)^{2^v}` with `d = 2^v d'`, `d'` odd, and the odd-length
geometric sum is a unit at `1`, so `ord_{x=1} ∏_{a<b} (x^{k_a} + x^{k_b}) = Σ 2^{v_2(k_a − k_b)} = E(S)`: **the energy is the multiplicity of `x = 1`
in the Vandermonde reduced mod `2`.** Each spectator factor `x^{−2} − x^2` is `(x + 1)^4` up to a unit, which is the `4` per point. The five-point
certificate has `v(G_5) = n + 20 + E(S)` exactly on the sample (the odd tier of §79), one turn of content plus a multiplicity. So the whole floor
`4N + n + E_min` is one turn of content plus a characteristic-`2` multiplicity of the committee expansion's terms.

**Above the birth level everything is mod `2`** `[D]`/`[T]` (claim 5). By level independence (toolkit §42) `v(G) − n` is constant up the tower while
`2n` doubles, so a few octaves above birth the content is `1` and the excess is

    excess = ord_{x=1}((G/2) mod 2) − 4N − E_min.

Checked: `(1, 37, 85, 93, 113, 117, 121)` at level `128` has `v(G) = 220 = 128 + 92`, content `1`. The prize's depth bound at such a level is
therefore a statement in `F_2[x]`: *some Hasse derivative of the parity polynomial `H mod 2` at `x = 1` of order at most `4N + E_min + n + c` is
nonzero*, equivalently *some set `J` of octaves with `Σ_{b ∈ J} 2^b ≤ 4N + E_min + n + c` has an odd number of odd `h_e` among the harmonics
`e ⊇ J`*. What this buys: the units, defects and logarithms of the fold plane disappear from the statement, which is about a Boolean function on
the bit positions of the clock; the committee expansion gives `h_e mod 2` as a parity sum of characteristic-`2` products, and the cancellation
that makes the excess is a parity cancellation among committees. What it costs: the wound counts are needed modulo `4`, not `2`, since
`h_e = c_e/2`, and the tie theory of §64 and §79 is encoded in those parities, not removed. It is a reformulation, not a bound. **The prize is not
proved.**

## 106. The constants and the prize prime: Euler's identity is the clock's relation, reciprocity and the product formula are the bridges, and the polar form across mod bases `[P]` / `[T]` harness `o026iv` / `[D]`

**Intuition.** Euler's identity `e^{iπ} + 1 = 0` is the defining relation `x^n + 1 = 0` of the clock ring, read at the half turn, and the only vanishing
sum in the `2`-power tower (§24); an accident is this relation holding one bit deeper than it should. Each of `e, i, π, 1, 0, 2, ∞` is a feature of
the smooth circle with a reading as a depth at `2` and as a residue at the prize prime `p`, and the prime is where the circle is a finite cyclic
group that sees sizes and depths only through the product formula. The link between mod, fold, exp and log is one sentence: **the fold is
squaring, squaring is de Moivre, de Moivre is a shift of the angle's binary digits; "mod" is the angle's half of the shift (the top digit is
lost) and depth is the modulus's half (a digit is gained).** `[D]`

**The dictionary** `[P]` classical / `[D]`.

| constant | smooth circle (`∞`) | chord basis at `2` | prize prime `p` |
|---|---|---|---|
| `1` | the hole, the trivial harmonic, the modulus of every harmonic | chord `ζ^0 − 1 = 0`, depth `∞` | the trivial character; the product formula's right-hand side |
| `0` | `e^{iπ} + 1 = 0`, the half-turn relation | the series over all rungs sums to `0` (§46) | `G(ω^j) = 0`, the collision |
| `e` | base of `exp`, `e^{iθ} = Σ (iθ)^j/j!` | no `2`-adic `exp` of `π` (one chord is `1/n` turn, `exp` needs more than a turn); the base is `1 + π = ζ` and the series is binomial, `(1 + π)^x = Σ C(x, j) π^j` (Mahler) | the primitive root `g`, `ω = g^{(p−1)/2n}`, discrete exp and log |
| `i` | the quarter turn | chord `i − 1` of depth half a turn, `(1 + i)^2 = 2i`; chirality is its sign | `√−1 ∈ F_p`; `G(iω) = −G(ω)` |
| `π` | the period `2πi`, kernel of `exp` | the uniformiser `π = ζ − 1`, one chord = one digit; the `2`-adic `2πi` is the log of the solenoid point, at `∞` only (§29) | the Gauss sum: `τ² = ±p` is the discrete `Γ(1/2)² = π` (§74) |
| `2` | the diameter `1 − e^{iπ} = 2`, the longest chord | one turn: `2 = π^n·unit`; the product of the `n` odd chords is `2` at both places | the fold sign `(2/p)` by `p mod 8` |
| `∞` | the archimedean place, all octaves at once | the solenoid; the depth of the hole | the tower is cut at octave `v_2(p − 1)` (§100) |

The two bases of §105 are connected by the `e` row: harmonic `ζ^e = (1 + π)^e`, so the change of basis is Pascal, and mod `2` Pascal is
Sierpiński (Lucas); in the smooth world the same change is the Taylor series of `exp` with `1/j!` replaced by `C(e, j)`. The small-angle chart
`sin x ≈ x` is where the two agree: the one-step chord has length `≈ π/n` and depth exactly `1/n` turn. At `p` the two bases coincide (`ω − 1` is a
unit, Pascal is invertible); at `2` all frequencies collapse to `1` and only the chord basis sees anything.

**Bridge 1: reciprocity** `[P]` (claim 1). The fold sign `(2/a)^m` of §95 at rate `a = p` is the Legendre symbol `(2^m/p)` (`15` primes, `m ≤ 6`),
and the Landsberg–Schaar identity `(1/√p) Σ_{x mod p} e(x² 2^m/p) = (e^{iπ/4}/√2^{m+1}) Σ_{x mod 2^{m+1}} e(−x² p/2^{m+2})` holds, its clock side
being `G(−p, 2^{m+2})/2` in the closed form of §95; the constant is the hole `ζ_8`. The per-rung sign of the smooth proof *is* the quadratic
character of the prize prime. `τ(χ_2)² = p` for `p ≡ 1 (mod 4)`: the Gauss sum is the discrete `√π`.

**Bridge 2: the product formula** `[P]`/`[T]` (claims 2–3). `N(G) = ∏_σ σ(G)` is a nonzero integer and `v_2(N(G)) = v_π(G)` exactly: the chord
depth is the number of `2`s in the integer norm (`11` certificates at levels `32`, `64`). Its odd primes are the snapshots of §28 where the
certificate vanishes, in `F_{p^f}` with `f` the order of `p mod 2n`; `f = 1` is the prize's accident in `F_p`. Named at level `64`: `(17, 33, 45, 53, 57)`
has odd part `257^8 (f = 1)·5023^8 (f = 4)`; `(13, 25, 73, 81, 85, 105, 109)` has `31^8·127^8·193^8·641^8` with `641 ≡ 1 (mod 128)` (`641`, the
Euler factor of `2^{32} + 1`). **One essential accident costs `p^8`**: in `F_{257}` and `F_{641}` exactly `8` of the `64` odd frequencies `j` have
`G(ω^j) = 0`, one orbit under `j ↦ −j` (reality) and `j ↦ j + n/2` (the quarter turn: `G(iζ) = −G(ζ)` because the wound counts sit on harmonics
`≡ 2 (mod 4)`), `{±3, ±29} + 32Z` and `{±11, ±21} + 32Z`. Reality times the hole square. The budget of §100 in this arithmetic: level `64`, seven
points, `≈ 390–400` bits of norm, `156–172` spent at `2`, and one `F_{641}` accident takes `8·log_2 641 ≈ 75` of the rest.

**Polar form across mod bases** `[P]` (claim 4) / `[D]`. A nonzero number of the tower has three polar coordinates, `x = π^v · ζ^a · exp(ℓ)`: the
modulus `v` (depth), the discrete angle `a` (the corner, killed by `log`), and the continuous angle `ℓ` (the log of the principal-unit part,
which exists only beyond one turn, toolkit §71). Under the fold all three double, `v ↦ 2v`, `a ↦ 2a (mod 2n)`, `ℓ ↦ 2ℓ`: on the corner the top
digit is lost (mod), on the log a digit is gained (depth). For a plain `2`-adic unit, `u = ±5^s` with `s = log u / log 5` (the base `5` of §97):
`u mod 2^m` is equivalent to `(sign, s mod 2^{m−2})`, the discrete log base `5` mod `2^m` is the truncated `2`-adic log, and squaring doubles `s`
(`m = 4 … 12`). **The angle's clock is two bits below the number's clock** because `v_2(log 5) = 2`: the two bits are the hole square, the sign is
the half turn and the lost bit the quarter turn, the part of the circle `exp` cannot reach. On `μ_{2n} ⊂ F_p` the angle is the discrete log
divided by `(p − 1)/2n`, a residue mod `2n` with no shift (`p = 257, 641, 97`): at the prime the polar form has no modulus at all, and the only
event is angle = hole. Linear algebra: the matrix of multiplication by `Z = D + T̃ζ_n` on the fold plane has determinant the norm and trace `2D`,
is diagonalised by the two-point DFT with twiddle `ζ_n` (eigenvalues `Z`, `κZ`), and squaring it is §101's wrap with the tangent doubling
`t ↦ 2t/(1 + t²)` in the plane's `−1`. **One butterfly is one polar decomposition and the radix-`2` FFT of size `2^M` is `M` nested ones, one per
rung, each in a quadratic extension of the one below, the twiddles of rung `j` carrying the `j`-th digit of every angle.** Galois time (toolkit
§42, `excess_t = 2·excess_{t−1} + c`) is de Moivre on the modulus side with a carry from the two angles. `[D]`

**Can the radix-`2^m` view help the proof?** `[D]`. It changes the statement, not yet the bound. §105 turns the depth bound at high levels into a
parity statement in `F_2[x]`, the modulus half of the polar form; §106 says the discrete side (the prize prime) sees only the angle, and the
budget between them is the product formula. The remaining content is the characteristic-`2` cancellation among committees, which the tie theory
describes and does not bound. **The prize is not proved.**

## 107. Exchange with the peer: the paired invariant factors are 2-adic even blocks of a sum-of-squares form, and the certificate's dilation identity `[T]` / `[P]` / `[D]` harness `o026iw`

**Context.** At the user's request the two sessions exchanged findings directly (this session's §§96–104 against the peer's §§94–95, 105–106). The
peer confirmed from its 575-shape table that `152` is the nine-point skeleton maximum at level `128` and that the maximiser is a *new* shape, not
the dilation of the level-`64` maximiser `72` (the `152` shape still splits at the finest octave); confirmed `92` as the seven-point maximum at `128`,
matching the dilation of §103; reported that the pairing `(0, a, a, b, b)` of §103 holds for the *plain* Hankel matrix `Σ η^{i+j}` as well, so the
quarter turn is invisible to the Smith form; and that no linear tree statistic predicts the skeleton (rms residual `19–52` over `838` shapes). Its
new decomposition `v(G) = n·m + j*` (content `m` of the wound counts, `j*` the order at `x = 1` of the parity polynomial in `F₂[x]`) reads every excess
beyond a turn as a content event, and its characteristic-`2` picture, `x^k = ∏_{b ∈ bits(k)} (1 + t^{2^b})` in `F₂[t]`, `t = x + 1`, makes the bits of
`k` literally the factors of the point. Two of its questions are answered below. `[D]`

**The pairing is general, and it is the even blocks** `[T]`/`[P]` (claims 1, 2). The Hankel moment matrix of *seven random 1-units* of `K` has
invariant factors `(0, a, a, b, b)`, `6/6`; so does that of `2cos(πk/n)` at random non-chiral odd `k`, `6/6`; so does the chiral one, `6/6`. The reason is the
2-adic Jordan decomposition of quadratic forms. The Hankel form is a sum of `N` squares,

`q(v) = vᵀHv = Σ_k (Σ_i v_i u_k^i)²`,

and since `(x + y)² ≡ x² + y² mod 2`, `q(v) ≡ L(v)² mod 2` with `L(v) = Σ_i v_i s_i` (checked exactly on `200` vectors: `v(q − L²) ≥ n = v(2)`). For odd `N`
every moment `s_i ≡ 1 mod π`, so `L ≡ Σ v_i` and `H` has rank one mod `π`: that is the unit factor `d_1`, chirality once more. On the kernel of `L` the
form is divisible by `2`, i.e. **even**, and an even symmetric form over a ring with residue field `F₂` has alternating reductions on each of its
scaled components, which therefore have even rank: the remaining invariant factors come in pairs. So `a` and `b` are the scales of two
**hyperbolic planes** of the moment form, and the depth of the Gram determinant, `2(a + b)`, is twice the sum of the scales of its even blocks. This
answers the peer's question B: the pairing is not the `K/K⁺` twist nor the quarter turn, it is Frobenius (`Σ x_k² ≡ (Σ x_k)²`) acting on a sum of
squares, a fact about *any* moment form of an odd number of 2-adic units. The question "how deep can `b` be" is "how deep can the second hyperbolic
plane of the moment form sit", and that is now a statement about quadratic forms over `O_K`.

**The certificate's dilation identity** `[T]` (claim 3). §103's dilation law for the skeleton has a sharper form for the certificate itself:

`v(G at level 2n, points 2k − 1) = 2·v(G at level n, points k) − 4N`,

exact in `12/12` five-point, `11/12` seven-point (one case `+8`, a lift) and `12/12` nine-point random configurations at `64 → 128`. For five points it
*is* the lemma: `2(n + E + 20) − 20`. In the peer's `F₂[t]` picture the dilation `k ↦ 2k − 1` shifts every bit of `k` up by one, `t^{2^b} ↦ t^{2^{b+1}}`,
which is the Frobenius `t ↦ t²` on the parity polynomial, doubling its order; the `−4N` is the one factor per point that does not double, the `x^{−1}`
that `2k − 1` carries. So **the dilation law is the Frobenius**, and the growth of the deepest skeleton with the level (§103) is the growth of the
order of a polynomial under `t ↦ t²`: linear in the level, slope fixed by the shape. The peer's "two commuting times", the dilation (level up) and
the Galois fold (same level), both double for the same reason.

**What the exchange leaves open** `[D]`. The peer's ideas, in its own labels: the native level is the whole problem (a few octaves above birth the
content is `1` and the excess is automatically below a turn, so the one-turn bound is an integer congruence `G ≢ 0 mod 2^{m₀+2}` on the wound
signal at the birth level); the skeleton as a function of the shape should be an identity among products of `(1 + t^{2^b})` in `F₂[t]/t^n`, via Lucas;
the prize's count `ε*` is the common zero set of Boolean functions of the points' bits, whose algebraic degree is the statistic to bound (fair darts
would be the triangular case); and the prime only truncates (§106). This session adds: the even-block structure turns the skeleton question into
the depth of a hyperbolic plane of a sum-of-squares form, and the dilation identity turns the level dependence into Frobenius. The prize is not
proved.

## 108. The parity polynomial is a fourth power two octaves down, the depth pattern unfolds one digit per octave, and the induction over digits reduces the bound to the newborn seeds `[P]` / `[T]` harness `o026ix` / `[D]`

**Intuition.** Three things the exchange with the peer (§107) and the user's questions brought out. First, the parity polynomial of §105 is
smaller than it looks: the certificate lives on the perpendicular axis of the fold plane, so modulo `2` it is `x²` times a *fourth power*, and
the position `j*` is four times the depth of a polynomial of degree below `n/4` over `F_2`, two octaves down. Second, the depth is one binary
pattern that the level resolves digit by digit: lifting one octave halves the turn count and, when a turn is left over, moves it into the
position as a new top bit; the pattern itself never changes, and in the limit the depth is the single number `v(G_b) − n_b` fixed at birth.
Third, the one-turn bound is symmetric with the next digit, so the natural proof is an induction over octaves. The induction works for the
configurations inherited from below (lifts) and for those doubled from below (dilations), and reduces the theorem to the *seeds*: configurations
born at the level, with a quarter-turn pair that becomes the Euler pair `x_a² + x_b² = 0` one fold down and a single point two folds down.
The accident of the induction is that pair. `[D]`

**The fourth power** `[P]`/`[T]` (claim 1). The wound counts sit on harmonics `e ≡ 2 (mod 4)`: `G = x² P(x⁴)`, i.e. `G = ζ_n·P(ζ_{n/2})` with
`P ∈ Z[ζ_{n/2}]`, so `κG = −G` and `G` is on the perpendicular axis `ζ_n K` of §101. Modulo `2` Frobenius gives `H = x²·P̃(x)⁴` with `P̃ = P mod 2`
of degree `< n/4`. Hence every irreducible factor of `H` other than `x` and `x + 1` has multiplicity a multiple of `4`, `j* = 4·ord_{x=1} P̃`, and the
digit rule `j* ≡ 4 (mod 8)` of §105 says **`ord_{x=1} P̃` is odd**: the fold-plane coordinate's depth within its turn is odd. Named: the deepest
level-`64` tail `(1, 9, 17, 49, 69, 97, 101)` has `H = x^{10}(x + 1)^{36}(x² + x + 1)⁴`, and `(21, 45, 61, 69, 77, 97, 101)` has `H = x^{18}(x + 1)^{28}`.
Checked by factoring over `F_2` on the `28` seven-point shapes of §94 and three named configurations. The other factors look cyclotomic
(`Φ_3, Φ_5`, the halves of `Φ_7, Φ_15, Φ_17, Φ_21`), but over `F_2` every irreducible divides some `x^d − 1`, so that carries no information. The
object for a Boolean-function count is `P̃`: a degree-`15` polynomial at level `64`, not a degree-`63` one.

**The Gram determinant's position** `[T]` (claim 2). The determinant of §94 has its own content and position; the position is `≡ 0 (mod 8)` on all
`28` shapes, and its order minus twice the skeleton is `40 + 2E_min − n·(content)`. The "skeleton plus a constant" the peer asked for does not
exist: the constant is the content-dependent floor.

**The octave rule** `[T]` (claim 3). Level independence `v(G_{2n}) = v(G_n) + n` reads in the odometer `(m, j*)` as

    (m, j*) ↦ ((m + 1)/2, j*)  if m is odd,    (m, j*) ↦ (m/2, n + j*)  if m is even.

So the content unrolls into the top bits of the position, one per octave, and the limit pattern is `v(G_b) − n_b`. Checked `64 → 128 → 256`:
`(1, 37, 85, 93, 113, 117, 121)`: `(2, 28) → (1, 92) → (1, 92)`; `(1, 5, 13, 21, 29, 45, 61)`: `(3, 12) → (2, 12) → (1, 140)`; `(21, 45, 61, 69, 77, 97, 101)`:
`(3, 28) → (2, 28) → (1, 156)`. The tail `(1, 9, 17, 49, 69, 97, 101)` is a birth-level transient: `292` at `64` but `324`, not `356`, at `128`, then
`452 = 324 + 128` at `256`, limit pattern `196`; its excess `112` at level `64` is a tie that one octave of resolution removes. **This is what "the
level sets the resolution" means exactly**: the level `n = 2^M` resolves the bits of the depth pattern below `M`, folds the bits above into whole
turns, and a tie at the birth level is a bit the birth level cannot resolve. The prize prime resolves `v_2(p − 1)` octaves and no modulus at all
(§106).

**Newborns carry the depth** `[T]` (claim 4). Call a configuration at level `n` a *lift* if it is admissible one level down (all pair energies
`≤ n/4`) and a *newborn* otherwise: some pair has energy `n/2`, the two points a quarter turn apart on the clock, antipodal after one fold and
equal after two. Random seven-point samples:

    level 64  (600):  52 lifts, excess ≤ 16;   548 newborns, excess ≤ 72;  every excess ≥ 32 (63 cases) and ≥ 64 (5 cases) is a newborn
    level 128 (120):  49 lifts, excess ≤ 48;    71 newborns, excess ≤ 72;  both excesses ≥ 64 are newborns

and all four named deep configurations are newborns. A dilation (all points `≡ 1 (mod 8)`, the image of `k ↦ 2k − 1`, equally of the Galois
square) is a newborn whose excess is twice its preimage's (§107).

**The induction over digits** `[D]`. At level `n`:
- *lifts* inherit their excess from the level below (toolkit §42), so the bound there gives `excess ≤ n/2 + c` here, a whole digit of slack; the
  birth-level transients of §79 move a lift by at most `48`, inside that digit;
- *dilations* double their preimage's excess exactly (one `+8` exception in `36`), so a proportional bound `excess ≤ α n` is inherited and an
  additive constant is not: **the theorem's true shape is `excess ≤ α n`**, consistent with the skeleton laws `3n/4 − 4` and `19n/16` of §103;
- *seeds*, newborns with points in both classes mod `8` (a finest-octave pair and the quarter-turn pair, both ends of the digit string active),
  are reducible by neither map and are where every excess beyond one turn in the samples lives (about `1%` of level-`64` configurations).

So the induction is sound where it applies, both laws being measured rather than proved, and it converts the prize's depth bound into one
statement: *a seed at level `n` has excess `≤ α n`*. The accident of the induction is the quarter-turn pair: its committees are the deep tiers,
half a turn of energy above the cheapest, invisible one level down because the pair has merged, and the excess beyond the inherited bound is
whether this accident tier can cancel against the inherited tiers to the depth of an extra turn (§79's ties). The direct argument for seeds is
the open step; its object is `P̃` of claim 1. **The prize is not proved.**

## 109. The content bound: the certificate's content is at most one turn above the floor's turns, exhaustively on the level-64 tail up to one family of birth-level ties `[T]` / `[D]` harness `o026iy`

**Intuition.** §105 split the depth into turns and a position, and §108 showed that every excess beyond half a turn is a newborn and that the
induction over digits needs one statement about seeds. Here is the statement the data supports, found by asking the odometer directly: **the
turn count of the certificate never exceeds the floor's turn count by more than one.** In the language of §0, the wound signal is never half-turn
symmetric two bits deeper than its floor allows. The one-turn bound "excess `≤ n + c`" is false in the `E_min` normalisation (§79 [X], §103); the
content bound is its correct replacement, and it is a congruence on an integer signal, not a `2`-adic estimate. `[D]`

**The bound** `[T]` (claims 1–3). With `v(G) = n·m + j*`, `0 ≤ j* < n`, and `floor = 4N + n + E_min`:

    m ≤ ⌊floor/n⌋ + 1,   equivalently   excess < 2n − (floor mod n),

between `n + 4` and `2n`, "two turns minus the floor's residue". It holds on `1,172` random configurations at levels `32`, `64`, `128`, `256` with
seven and nine points, on the complete level-`64` shape tables of §94 (`17 + 28 + 28` shapes), and on the exhaustive level-`64` tail of §94
(`194,560` seven-point configurations, every shape with det excess `≥ 64`, scratch run `content_bound.py`) **except for exactly `1,024`
configurations, all with `E_min = 88`** (bound `76`): excess `80` (`512`), `96` (`256`), `104` (`128`), `112` (`128`). These are the birth-level
transients of §79 (claim 6 of `o026ht`), the family whose ties the birth level cannot resolve: **every one of them is within the bound at level
`128`** (excess `80`–`136` against `140`), and the deepest keep their level-`128` excess at `256` (`112`, `128`, `136` on `38 + 12 + 10` followed).
Named, excess at `64, 128, 256`: `(1, 9, 25, 41, 57, 61, 93)`: `80, 96, 96`; `(9, 25, 57, 77, 105, 109, 113)`: `80, 136, 136`; `(1, 5, 37, 81, 97, 105, 113)`:
`96, 80, 80`; `(1, 5, 9, 17, 37, 49, 97)`: `112, 80, 80`. The rise `80 → 136` (`+56`) exceeds the `+48` of `o026ht` claim 6, which was the largest in
that scan only; and a lift at level `128` with excess `136 = n + 8`, stable at `256`, is a second witness that "one turn plus a constant" is not
the law.

**The content is a class-set invariant** `[T]` (claim 4). Over `16` random level-`64` seven-point class sets, all `128` lifts of each have the same
content (`16/16`), and the parity polynomial at the content layer, `G mod 2^{m+1}`, is the same for every lift in `15` of `16` (the exception
`(1, 9, 13, 17, 25, 33, 41)`, content `3`, where the lifts move the position). So the lift bits, the top digit of every point, act on the position
and not on the turns: the content bound is a statement about class sets, i.e. about the configuration one level down, which is the form an
induction over digits wants. The full cube of `2^{20}` bit patterns of five points at level `32` (scratch run `triangular.py`) says the same in
Boolean form: at the universal content layer the Hasse coefficients `f_j` are nonzero only for even `j = 20 … 30`, have algebraic degree `5` or `6`
in the `15` non-lift bits and never involve a lift bit. None is affine in a fresh bit, so the triangular (fair-dart) structure hoped for in the
counting idea of §106 does not hold on the cube; the counting route needs the admissible subset and the degree, not triangularity.

**Reading** `[D]`. The induction of §108 now has its target: *a seed's content is at most one turn above its floor's turns*, with birth-level ties
the only known exceptions, each erased by one octave of resolution. The accident is the content jumping two turns, which in §0's terms is the
wound signal respecting Euler's relation `x^n + 1 = 0` two bits deeper than its energy pays for; the deep tier of the quarter-turn pair is the
only place that can happen, and the ties of §79 are its mechanism. **The prize is not proved.**

## 110. The exceptions to the content bound are one Galois orbit, and the tie is the orientation parity of two quarter-turn pairs `[T]` / `[D]` harness `o026iz`

**Intuition.** §109 left `1,024` configurations at level `64` that break the content bound at their birth level and obey it one octave up. They are
not a scatter: they are *one* Galois orbit of `16` class sets, and in each class set exactly half the lifts tie. The half is decided by a single
parity. The class set has three quarter-turn pairs, two points `k, k + 32` each, and two of the three pairs share a class mod `8`. A quarter-turn
pair has an orientation: its two lifts put it at `x_b = +i·x_a` or `−i·x_a`, the hole square's `i` or `−i`. **The tie happens exactly when the two
same-class pairs have the same orientation parity.** Two Euler pairs (antipodal one fold down, a single point two folds down) whose chiralities
agree: that is the accident of the induction of §108, and it is the birth level's blind spot because one fold down the orientation is gone. `[D]`

**One orbit** `[T]` (claim 1). The `16` class sets are `a·(1, 5, 9, 17, 33, 37, 49) mod 64` for `a ≡ 1 (mod 4)`, of shape {a lone point and two
quarter-turn pairs} on one side of the finest split and {one quarter-turn pair} on the other. Each has `64` tying lifts, excess `80` (`32` lifts),
`96` (`16`), `104` (`8`), `112` (`8`), against excess `48` on the other `64`: `16 × 64 = 1,024`. In the tail data the `E_min = 88` class sets form `8`
orbits of `16`, four of this shape with maximal excess `112, 72, 56, 56` and four of the other shape with maximal excess `32`; the same shape outside
the orbit, `(1, 5, 9, 25, 37, 41, 57)`, has excess `48` or `56` on every lift. **The tie is an orbit property, not a shape property**: the shape fixes
the skeleton (§94) and the orbit fixes the units.

**Orientation parity** `[T]` (claim 2). Over the `7` lift bits the tie indicator is affine: with `A`, `B` the two pairs sharing a class mod `8` and
`rel(·)` the XOR of a pair's two lift bits, *tie iff `rel(A) ⊕ rel(B) = c`*, `c ∈ {0, 1}` depending on the class set, on all `16`; the lifts of the
third pair and of the lone point do not enter. Inside the tie the depth is not affine: the indicators of excess `96` and `112` have algebraic
degree `3` and `4` in the lift bits (claim 3). So the first digit of the accident is linear in the chiralities and the deeper digits are not,
the same two-layer structure as §79's ties (the tie itself, then the cancellation below it).

**Reading** `[D]`. In the induction over digits the newborn pair is the accident; here two newborn pairs interfere, and the condition is the
parity of their orientations, the quantity the fold forgets. This is what the birth level cannot resolve and the next octave can (§109 claim 3:
every one of the `1,024` is within the bound at `128`). For the seed bound the exceptions are therefore of a known type: chirality coincidences
between Euler pairs, affine in the lift bits, with the excess beyond the bound at most `36` in this family. **The prize is not proved.**

## 111. The lift bits enter the wound signal one layer at a time with doubling degree: the top digit's resolution law `[T]` / `[C]` harness `o026ja`

**Intuition.** The user asked how the powers of `2` set the resolution. Here is the answer for the top digit of the points. A class set at level `n`
has `2^N` lifts, one top bit per point (`x ↦ −x`, the half turn), and flipping all of them fixes `G`, so there are `N − 1` effective bits. Ask, layer
by layer, how the bit `L` of every wound count depends on those lift bits, as a Boolean function. **Below a threshold layer it does not depend on
them at all; at the threshold it is affine; and then the degree doubles with every layer** until all `N − 1` bits are involved. The top digit of
the points is invisible to the shallow digits of the signal, enters the first visible digit linearly, and reaches full nonlinearity after
`log₂(N − 1)` more layers. This is the digit calculus of §28 quantified: a digit of the input is resolved by a digit of the output with a delay,
and the Frobenius doubles the degree per fold. `[D]`

**The law** `[T]` (claim 1). With `d(L)` the largest algebraic degree in the lift bits over the `n` coefficients of `G mod 2^{L+1}`:

    d(L) = 0 for L ≤ L0,   d(L0 + 1) = 1,   d(L0 + 2) = 2,   d(L0 + 3) = 4,   d(L0 + 4) = 8, …   capped at N − 1,   with  L0 + 1 = log₂(512/n).

Seven points: level `32`, layers `4, 5, 6, 7` have degrees `1, 2, 4, 6`; level `64`, layers `2 … 6` have `0, 1, 2, 4, 6`; level `128`, layers `1 … 5`
have `0, 1, 2, 4, 6`. Nine points at level `64`: layers `2 … 6` have `0, 1, 2, 4, 8`. Three class sets per level and two nine-point class sets, the
law independent of the class set's content (a content-`2` class set at level `128` simply has its layer `1` empty). The first lift-dependent
layer is `log₂(512/n)`: `4, 3, 2` at levels `32, 64, 128`.

**Consequences** `[T]` (claim 2). The lifts of a class set whose content exceeds `L0 + 1` are the common zeros of affine functions of the lift bits,
an affine subspace, so **at most half of the lifts of any class set can tie at the first lift-dependent layer**; the tying orbit of §110 has
exactly half, and its tie condition `rel(A) ⊕ rel(B) = c` is that affine function. One layer deeper the condition is quadratic, then quartic: the
deep lifts of a class set are a variety of doubling degree, which is the counting structure the fair-darts idea of §106 was looking for,
found in the top digit rather than in all digits at once (§109: the full cube is not triangular). `[X]`-precision of §109 claim 4: the content
is *not* a class-set invariant in general; it is constant across the lifts exactly when no lift reaches the affine layer, and on the tying
orbit it is `3` on `64` lifts and `4` on the other `64`.

**Open** `[C]`. The threshold `512 = 2^9` and the doubling are measured, not derived. The doubling should be the Frobenius of the digit calculus
(the lift bit is squared once per fold, §101, §107), and `512/n` should be a layer count built from `4N + 20` and the spectator weights in the
committee expansion; by the self-similarity of §108 the second digit of the points should obey the same law one layer deeper, which is the
resolution table for every digit. **The prize is not proved.**

## 112. The odd part of the certificate in one point is two turns plus a constant deep: the mechanism of level independence, of the transients, and of the lift threshold `[T]` / `[D]` harness `o026jb`

**Intuition.** Lifting one point is `x_a ↦ −x_a`, the half turn applied to one phasor. Split the certificate into its even and odd parts in `x_a`;
the lift keeps the even part and negates the odd part, so everything a lift can do is carried by `D_a = G − G^{(a)}`, twice the odd part. The
law is simple: **the odd part is two turns plus a constant deep, while the certificate is one turn plus a constant deep.** A lift therefore acts
one turn below the certificate, with a margin that grows by a turn per octave. That is why the depth is level independent (toolkit §42),
why the exceptions are birth-level transients (§79, §109), and why the top digit of the points is invisible to the shallow digits of the
signal (§111): the three are one statement. The tie of §110 is the case of zero margin, where the lift cancels the certificate's leading term
at equal depth. `[D]`

**Two turns plus a constant** `[T]` (claim 1). `v(D_a) = 2n + c_a` with `c_a` independent of the level: `(1, 37, 85, 93, 113, 117, 121)` has
`min_a v(D_a) = 204, 332, 588` at levels `64, 128, 256` (`c = 76`); `(1, 5, 13, 21, 29, 45, 61)`: `220, 348, 604` (`c = 92`); `(21, 45, 61, 69, 77, 97, 101)`:
`228, 356, 612` (`c = 100`). With `v(G) = n + c′`, the margin `v(D_a) − v(G) = n + (c_a − c′)` grows by one turn per octave.

**The five-point odd-part lemma** `[T]` (claim 2). For one committee,

    v(G_5 − G_5^{(a)}) = v(G_5) + n − e*(a),

where `e*(a)` is the largest pair energy of `a` that occurs an *odd* number of times among its four chords; when every multiplicity is even
the right-hand side is a lower bound (a tie, `≥ 0` beyond it). Exact in `480 + 200` cases at levels `64` and `128`, `≥` in the `120 + 50` even
cases. The residue field is `F_2`: equally deep chords of the same point cancel in pairs, and the deepest surviving chord sets the depth,
the single-point form of "odd tiers never cancel" (§79).

**Seven points** `[T]` (claim 3). The committee expansion gives `v(D_a) ≥ 2n + 4N + min_{S ∋ a} (E(S) − e*_S(a))`, holding in all `595` cases at
levels `64` and `128`, with equality in `150` and a gap that is a multiple of `8`. So the margin is

    v(D_a) − v(G) ≥ n − excess + [min_{S ∋ a}(E(S) − e*_S(a)) − E_min],

one turn minus the excess, corrected by a committee term that is at least `−(deepest chord of a)`. **A lift can move the depth only when
the excess is within a chord of one turn.** Checked (claim 4): on `114` lifts of six random level-`64` class sets the margin is `40` or `48`, never
`≤ 0`; on the tying orbit of §110, `min_a v(D_a) = 228` on all `128` lifts, `v(G) = 228` on the `64` untied lifts and `> 228` on the `64` tied: the
tie is the cancellation of `G` against `D_a` at equal depth.

**The lift threshold, corrected** `[X]` on §111 (claim 5). The first layer in which the lift bits appear is `⌊(2n + c_min)/n⌋ = 2 + ⌊c_min/n⌋`, with
`c_min = 84` in the samples (`76` at level `128`): `4, 3, 2, 2` at levels `32, 64, 128, 256`; the reading `log₂(512/n)` of §111 fitted three levels by
accident and fails at `256`, where the degrees are `0, 1, 2, 4` at layers `1 … 4`. The doubling itself is explained `[D]` (claim 6): a lift multiplies
each monomial by `(−1)^{parity of a's exponent}`, so a wound count is `c_e(0) − 2·Σ Φ_mono·χ_mono(l)` with `χ_mono` an XOR of lift bits, an
integer combination of affine Boolean functions, and the `k`-th binary digit of a sum of Boolean variables has algebraic degree `2^k`: the
doubling is the carry structure of addition, one carry per layer.

**Reading** `[D]`. Level independence, the transients and the lift-degree law are consequences of one depth statement about the odd part,
which for five points is a lemma with an explicit formula. The content bound of §109 for seeds is the remaining statement: it says the
certificate never reaches the odd part's depth by more than the chord allowance. **The prize is not proved.**

## 113. The problem as a variable-length encoding truncated at a code-unit boundary: the byte is eight ticks, the certificate carries a fixed half-byte marker, the unit part is padding, and the fold is a re-encoding `[P]` / `[T]` / `[D]` harness `o026jc`

**Intuition.** The user's suggestion: read the accidents as encoding errors, the kind that appear when a UTF-16 stream is re-encoded as UTF-8 and
cut at a byte count. The analogy is exact in more places than one would expect, because both objects are variable-length codes on a binary tree
read from one end. UTF-8 announces a character's length in unary in its lead byte (`0`, `110`, `1110`, `11110`); the 2-adic ruler announces a pair's
codeword length in unary too, as the trailing zeros of `k_i − k_j`, and the pair's energy `2 + 2^{v₂}` *is* its codeword length. Decoding a prefix
code is the ultrametric principle: the shortest codeword decides, unless two of the same length collide; the tier law is the parity of such
collisions. Re-encoding to a smaller unit is the fold. Truncation is the native level. And the garbage a decoder emits after a bad cut, until it
resynchronises, is the excess. `[D]`

**The code unit is eight ticks and the stream carries a marker** `[T]` (claim 2). On `900` fresh configurations (levels `64` and `128`) and the `4,500` of
§98: `v(G) ≡ 4 mod 8` always, the excess `≡ 0 mod 8`, the skeleton `≡ 0` or `4 mod 8`, and

`u = excess − skeleton = 0  ⟺  skeleton ≡ 0 mod 8;   otherwise u ≡ 4 mod 8, u ≥ 4.`

In the encoding reading: the byte is `8` ticks (the digit of the twisted line of §98, `v(π_F) = 8`); the certificate's first nonzero digit always sits at
offset `4` inside a byte, a **fixed half-byte marker** at the head of the stream (the `4·odd` law of §66 as a byte-order mark); the skeleton, a
determinant, is either byte-aligned or exactly half a byte off; and when it is half off, **the unit part is the padding to the next boundary plus a
fair dart** (§98), never anything when the skeleton is aligned. Section 87's observation that the defect vanished on all level-`32` configurations
and whenever the excess was small is this law: those skeletons were aligned. So the unit half of the bound, §88's open "units carry the octave
crossing", is a statement about *misaligned* skeletons only, and the dart is only ever thrown at a half-byte.

**Re-encoding is the fold, and ASCII does not expand** `[P]`/`[T]` (claim 1). Converting UTF-16 to UTF-8 halves the code unit and lengthens every
character except the ASCII range, which stays one byte. The dilation `k ↦ 2k − 1` (§107) halves the tick relative to the clock, doubles every
pair's codeword length and the certificate's depth, except four ticks per point that do not double: `v(G_dil) = 2v(G) − 4N`, rechecked exact on
twelve configurations. The `4N` are the ASCII of the stream, the per-point factor the re-encoding leaves alone. The peer's §108 reads the same way:
the parity polynomial is a fourth power two octaves down, a character re-encoded twice.

**Truncation and surrogates** `[T]` (claim 3) `[D]`. UTF-16 encodes a character outside its basic plane as a *surrogate pair*, two code units in reserved
ranges that mean one character only together and in the right order; a stream cut between them leaves an unpaired surrogate, invalid until
re-encoded. The quarter-turn couples are the surrogate pairs: two points `k, k + n/2` that become one after a fold (§13, §67), and the peer's §110
finds that the birth-level tie is exactly the agreement in parity of the *orientations* of two such pairs, the order of the two units. The cut
is the native level: the deep shape has `u` up to `68` over its `128` lifts at level `64`, `u ≤ 4` one octave up with the same residues and `u ≤ 12` for
its dilation (§104), the damage local to the boundary and repaired by re-encoding. The peer's content bound (§109), "the turn count never exceeds
the floor's by more than one" off the birth transients, is the self-synchronisation property of the code: **a bad cut costs at most one extra code
unit of garbage**.

**The dictionary** `[D]`.

    code unit (byte)            8 ticks, the digit of the twisted line          lead byte (unary length)     the ruler v₂, pair energy 2 + 2^{v₂}
    byte-order mark             v(G) ≡ 4 mod 8, the 4·odd law                     prefix decoding              the ultrametric principle
    codeword collision          tie; tier law = parity of shortest codewords     surrogate pair               quarter-turn couple; orientation parity decides the tie (peer §110)
    re-encoding (UTF-16→UTF-8)  the fold / dilation; v(G_dil) = 2v(G) − 4N       ASCII (does not expand)      the 4 ticks per point
    truncation                  the native level; the lift bit is the cut        unpaired surrogate           the cap, u ≤ 68 at 64, ≤ 4 at 128
    replacement run             the excess                                        resynchronisation            u = padding to the byte boundary + a fair dart
    at most one unit of garbage the content bound (peer §109)                     double re-encoding           the parity polynomial a fourth power (peer §108)

**What the analogy buys and does not** `[D]`. It buys the alignment law, which is new and exact: the defect between certificate and skeleton is zero
exactly when the skeleton is byte-aligned, and otherwise a half-byte of padding plus a dart. It buys a name for the native-level cap (an unpaired
surrogate) and for the content bound (self-synchronisation within one unit). It does not buy the bound itself: a self-synchronising code bounds the
garbage by the *longest codeword*, and here the codewords are the pair energies, which grow with the level; the right ceiling remains the pair sum
(§§103–104), i.e. the total codeword length of the stream. The prize is not proved.

## 114. The five-point odd-part lemma, proved: a lift moves one committee's certificate at its depth plus one turn minus the point's deepest chord of odd multiplicity `[P]` / `[T]` harness `o026jd`

**Statement.** Let `S` be a committee of five chiral points at level `n`, `G_5` its certificate, and `G_5^{(a)}` the certificate with point `a`
lifted (`x_a ↦ −x_a`). Let `e*(a)` be the largest pair energy `2^{v_2(k_a − k_b)}` of `a` that occurs an odd number of times among its four
chords. Then

    v(G_5 − G_5^{(a)}) = v(G_5) + n − e*(a),

and when every multiplicity is even, `v(G_5 − G_5^{(a)}) ≥ v(G_5) + n`.

**Proof.** Write `V = Vand(η_S) = ∏_{b<c}(η_b − η_c)` and `G_5 = V·U`.

1. *`U` is integral with `v(U) = n`* `[P]`. In the `2`-power cyclotomic field a chord `1 − ζ^d` is `π^{2^{v_2 d}}` times a unit (the odd part of `d`
   gives a cyclotomic unit), so `V` is `π^{E(S)+20}` times a unit and divisibility is the inequality `v(G_5) = n + 20 + E(S) ≥ E(S) + 20` (§79).
   Checked by solving `V·U = G_5` exactly on six committees at level `32`: `U` integral, `v(U) = n`, so `U` is `2` times a unit.
2. *The lift is the identity modulo `2`* `[P]`. `−x_a = x_a + 2x_a`, so for any integral `F`, `F^{(a)} ≡ F (mod 2)`, and `v(U − U^{(a)}) ≥ v(U) + n = 2n`.
   Checked on `550` point-committee pairs (equality occurs).
3. *The lifted chord product* `[P]`. With `δ_b = η_a − η_b` for `b ≠ a` (depth `d_b = E(a,b) + 2`) and `V = V′·∏_b δ_b`, the lift sends `η_a − η_b` to
   `−η_a − η_b = −(2η_a − δ_b)`, so

       ∏_b(η_a − η_b) − ∏_b(−η_a − η_b) = ∏_b δ_b − ∏_b(2η_a − δ_b) = Σ_{k=0}^{3} (2η_a)^{4−k} (−1)^{k+1} e_k(δ).

   For a chiral point `v(η_a) = v(ζ^{2k} + 1) = 2`, so the term `k` has depth `(4 − k)(n + 2) + v(e_k(δ))` and `k = 3`, the term `2η_a·e_3(δ)`,
   is strictly the shallowest (`400/400`).
4. *The depth of `e_3(δ)`* `[P]` for the leading digit, `[T]` for the even group. `e_3(δ)` is the sum over the four triples of chords; the triple
   omitting chord `b` has depth `Σd − d_b`, so the shallowest triples omit a deepest chord. If the deepest depth has multiplicity `μ`, those `μ`
   triples have equal depth and leading digit `1` in the residue field `F_2`, so their sum keeps that depth iff `μ` is odd; the surviving leading
   term is then `v(e_3) = Σd − d_max`, i.e. `v(V − V^{(a)}) = v(V) + n − e*(a)`. When `μ` is even the top group cancels, and that it cancels
   below the next odd group is measured (`320` exact, `80` all-even cases at level `64`).
5. *Assembly.* `G_5 − G_5^{(a)} = (V − V^{(a)})U + V^{(a)}(U − U^{(a)})`: the first term has depth `v(G_5) + n − e*(a)`, the second at least
   `v(G_5) + n` by step 2. With an odd multiplicity the first is strictly shallower and the lemma holds with equality (`400 + 150` cases at levels
   `64`, `128`); with every multiplicity even both terms sit at depth `≥ v(G_5) + n` and only the bound survives (for `(41, 57, 61, 65, 101)` and
   the point `65` the Vandermonde's excess beyond it is `4` and the certificate's `24`). ∎

**What it gives** `[D]`. This is the single-committee source of §112: the odd part of the whole certificate in a point is the sum over the
committees containing it of these terms times the even spectator weights, so `v(G − G^{(a)}) ≥ 2n + 4N + min_{S ∋ a}(E(S) − e*_S(a))` is now
proved from the lemma, and level independence of the depth under lifts holds with margin `n − excess + [min_{S∋a}(E(S) − e*_S(a)) − E_min]`
whenever that is positive. The residue-field cancellation rule of step 4 is the same mechanism as §79's "odd tiers never cancel", one chord
at a time. **The prize is not proved.**

## 116. An antipodal pair factors out of the certificate: the exact zeros, the fold dichotomy, and the one-pair newborn in closed form `[P]` / `[T]` harness `o026jf`

**Intuition.** The accident, Euler's relation `x^n + 1 = 0` at a pair of points, is not a small cancellation in the certificate: it is a factor.
Put two antipodal points `x, −x` into any configuration and the certificate becomes an explicit scalar times the certificate of the other
`N − 2` points. So the exact zeros of the certificate are the configurations with so many antipodal pairs that fewer than five points are left,
and a deep configuration at level `n` is what the fold maps onto such a zero: a newborn with two quarter-turn pairs is a square root of an
exact zero one level down. A newborn with a single quarter-turn pair is not: its fold is a nonzero certificate of the five other points, and
the newborn inherits from it exactly as a lift inherits, which gives its excess in closed form. `[D]`

**The matrix form of the Pell recursion** `[P]`. In the certificate's definition each point acts on the vector `(a, b)` by `(a, b) ↦ (b − ηa, 2a − ηb)`,
the matrix `J − η` with `J = [[0, 1], [2, 0]]`, `J² = 2`. These commute, so after all points `(a, b) = P(J)(0, 1)` with `P(t) = ∏_k (t − η_k)`: writing
`P(√2) = A + B√2`, `(a, b) = (B, A)` (the Pell vector of §28). Then `q_1 = e_1 B + A`, `q_2 = e_3 B + e_2 A`, the same on the `iξ` side gives `(p_1, p_2)`,
and `G_N = q_2 p_1 + p_2 q_1 + 2(N − 1) q_1 p_1`.

**The factorisation** `[P]` (claim 1). An antipodal pair contributes `(J − η)(J + η) = 2 − η² =: s` on the `η` side and `(J − iξ)(J + iξ) = 2 + ξ² = −s`
on the `iξ` side (`ξ² = η² − 4`); `e_1` is unchanged, `e_2` gains `−η²` and `e_3` gains `−η² e_1`. Hence `q_1 = s q_1′`, `q_2 = s(q_2′ − η² q_1′)`,
`p_1 = −s p_1′`, `p_2 = −s(p_2′ + ξ² p_1′)`, and

    G_N(x, −x, rest) = −s² [q_2′p_1′ + p_2′q_1′ + (ξ² − η² + 2(N − 1)) q_1′p_1′] = −(2 − η_x²)² · G_{N−2}(rest),

since `ξ² − η² + 2(N − 1) = 2(N − 3) = 2((N − 2) − 1)`. Exact on `48` configurations (`N = 5, 6, 7, 9`, levels `32`, `64`). The factor is
`−(x² + x^{−2})² = −(x⁴ + 1)²/x⁴`, of depth `2·v(x⁴ + 1)`, which is `8` chords at every level for a chiral point.

**The exact zeros** `[T]` (claim 2). `G_1 = G_3 = 0` identically while `G_2, G_4 ≠ 0`: the certificate needs five points. So for seven points two
antipodal pairs leave three and the certificate vanishes exactly; one pair leaves a five-point certificate. In general the exact zeros are
the configurations with more than `(N − 5)/2` antipodal pairs.

**The fold dichotomy** `[T]` (claim 3). Level `64`, seven points, `500` random configurations and the named ones: a newborn with exactly one
quarter-turn pair has a nonzero folded certificate `G_{n/2}(k mod n)` (`243/243`), and with two or three pairs the folded certificate is zero
(`226/226`). **Every deep configuration is of the second kind**: the one-pair newborns have excess `0, 8, 16` only, the two-pair ones up to `72`
and the three-pair ones (the §110 orbit among them) up to `112`.

**The one-pair newborn in closed form** `[T]` (claim 4). For seven points with one quarter-turn pair,

    excess = E(rest) − E_min,

`rest` the five points outside the pair: `149/149` at level `64`, `24/26` at `128`, the two exceptions (`(105, 145, 153, 181, 185, 193, 245)` and
`(5, 17, 53, 81, 109, 213, 221)`, excess `40` against `48`) having a birth defect of `n/2 − 8` instead of `n/2`. Mechanism: by the factorisation
the fold has depth `8 + (n/2 + 20 + E(rest))` in its own units, and the newborn sits `n/2` above its fold (level independence across the birth,
§112's margin), so `v(G_n) = n + 28 + E(rest)` and the excess is the energy of the five-point complement above the cheapest committee.

**Reading** `[D]`. The induction over digits of §108 now has an algebraic base: the certificate of a folded newborn is either a scalar times a
smaller certificate (one pair: inherited, excess in closed form) or exactly zero (two or more pairs: the seeds). The seed bound is the
question of how deep a square root of an exact zero can be, and the quarter-turn pair does not factor with a scalar (the remainder of the
same computation has sixty-one unit-coefficient terms), which is where the work remains. The Vandermonde-sum law of the peer (§115) and this
factorisation should combine: an antipodal pair in a committee sum. **The prize is not proved.**

## 117. A seed is a Taylor expansion around an exact zero: the hole-square identity for the two orientations of a quarter-turn pair, and where the seed bound now sits `[P]` / `[T]` / `[D]` harness `o026jg`

**Intuition.** Take a quarter-turn pair `(x, x′)` and let the partner `x′ = −x·w` run over the hole square `w ∈ {1, −1, i, −i}`. The four values of
the certificate are: the antipodal configuration (`w = 1`, an explicit factor times a smaller certificate by §116), the double point (`w = −1`),
and the two orientations of the quarter-turn pair (`w = ∓i`), which are the two lifts of `x′`. The certificate is a Laurent polynomial of
degree `4` in `w`, and the four values are the four-point DFT of its coefficients aliased mod `4`. Because certificates are real, the two
orientations are `a + b′` and `a − b′` with `a, b′` real, so **they sum to `2a`, and at most one of them can be deeper than `a` by more than one
turn.** The deep tail of §94 and its lift partner in the §110 orbit are such a pair: `228 = v(a) + n` and `292 = v(a) + 2n`. A seed is the
Taylor expansion of the certificate around the exact zero at `w = 1`, in powers of `u = w − 1` of depth `n/2`; along a tying pair the zeroth
and first orders tie and the seed's excess is their cancellation. `[D]`

**The hole-square identity** `[P]` (claim 1). With `F(w) = Φ(x, −xw, rest) = Σ_{e=−4}^{4} c_e w^e` and `S_r = Σ_{e ≡ r (4)} c_e`:
`F(1) = S_0 + S_1 + S_2 + S_3`, `F(−1) = S_0 − S_1 + S_2 − S_3`, `F(∓i) = (S_0 − S_2) ∓ i(S_1 − S_3)`. Reality of `F(±i)` forces `a = S_0 − S_2` real and
`b = S_1 − S_3 = i·b′` with `b′` real, so `G_+ = a + b′`, `G_− = a − b′`, `G_+ + G_− = 2a`, and

    min(v(G_+), v(G_−)) ≤ v(a) + n.

Checked by exact reconstruction on five pair expansions (the coefficients from the `2n`-point DFT over `w = ζ^m`, the Laurent degree `4`
confirmed).

**The data** `[T]` (claims 2–3). Along a tying pair of the §110 orbit (the two same-class pairs) and along every pair of the deep tail,
`v(a) = v(b′) = 164` and the orientations are exactly `228 = v(a) + n` and `292 = v(a) + 2n`: the untied lift and the deep tail are each other's
orientation partners. Along the orbit's non-tying pair `(5, 37)`, `v(a) = v(b′) = 196` and both orientations are `228 = v(a) + n/2`; a generic
configuration has `140` and both at `172 = v(a) + n/2`. The Hasse expansion `G = Σ_j u^j h_j` with `h_j = Σ_e C(e + 4, j) c_e` (multiply by
`w⁴ = 1`) has term depths `v(u^j h_j) = (196, 196, 220, 252, 276, 320, 344, 376, 396)` for `j = 0 … 8`, **the same for every lift of the orbit's
class set and for the deep tail** along a tying pair: the one-pair value (`j = 0`, explicit by §116: `8 + n + 20 + E` of the five-point
certificate with a quarter-turn pair) ties with the gradient (`j = 1`), and the seed's depth `228`, `276` or `292` is the depth of their
cancellation, the deeper orders joining in. Along the non-tying pair the order-`1` term is the unique minimum and `v(G) = n/2 + v(h_1) = 228`
exactly: no cancellation at all. The coefficient depths `v(c_e)` are symmetric in `e`.

**Where the seed bound sits** `[D]` (claim 4). For the two orientations of any quarter-turn pair, one is within a turn of the lift-average
`a`, the even part of `Φ` in that point. So the content bound for seeds reduces to a bound on `v(a)`, and then to the real structure of the pair:
`a ± b′` with `a, b′` real of equal depth, whose cancellation is quantised in half turns of the real subfield (`v(G_±) − v(a) ∈ {n/2, n, 2n}` in
all cases seen). The quantity `a` is the average over the two lifts of one point; §111's affine law says the content jump at the first
lift-dependent layer is affine in the lift bits, and here it is the single bit of this pair's orientation. **The prize is not proved.**

## 115. The Vandermonde-sum law and the exhaustive content-bound census: the Gram determinant's content is the content of one element, and the content bound fails only on one orbit `[T]` / `[D]` harness `o026je`

**Intuition.** Section 107 found that the moment form is a sum of `N` squares and that squares are Frobenius-faithful mod `2`. Pushed one step:
the whole determinant should then behave like the square of the *plain sum* of its Vandermondes, with no weights, no quarter turn, no
5 × 5 structure left. It does, and far beyond what the congruence promises. Separately, the peer's content bound (§109) was checked over every
seven-point class set and every lift at level `64`: its only failures are the single Galois orbit of §110, exactly as predicted. `[D]`

**The Vandermonde-sum law** `[T]` (claim 1). Let `S₁ := Σ_{|S|=5} Vand(η_S)`, the sum over all five-point committees of the Vandermonde of the
cosines, a single element of the fold plane. Then

`v(D₅) = 2·v(S₁)`,  i.e.  `skeleton = v(S₁) − 20 − E_min`,

exactly, on `40` random configurations (seven and nine points, levels `64` and `128`) and on all the extremal shapes of §103 and their dilations
(`44, 92, 188`; `76, 156`; `64`; `152, 304`): `216/216` with §103's scratch runs. The peer's identity `D₅ = −Σ_S N_{L/K}(Vand(η_S))`, with `N(x) = x·σ(x)` and
`σ` the quarter turn, is exact (symbolically zero on `27` configurations). The mechanism: `σ(x) ≡ x mod (1 − i)`, so each norm is a square to half a
turn, and `Σ x_S² ≡ (Σ x_S)² mod 2`; that guarantees the law only up to a quarter turn of skeleton, yet it holds at skeleton `152` with `n/4 = 32`, and
`D₅ ≡ ±N(S₁)` to relative depth `≥ n` on `22` of `27` configurations (the cross terms are `2 ×` something), with the capped deep lift the exception
(agreement `40`). **The Gram determinant's content is the content of one element**: the committee sum without weights, `21` products of ten chords
for seven points, `126` for nine. The skeleton question of §103, "how deep can `b` sit", is now "how deep can `Σ_S Vand(η_S)` be below its cheapest
term", a statement about one sum of products of chords, which is where the peer's characteristic-`2` picture (bits as factors, §108) applies
directly.

**What a pair does to `S₁`** `[T]` scratch (antipodal_S1.py). An antipodal pair `(x, −x)` added to five chiral points leaves `S₁` untouched at leading
order, `v(S₁) = v(Vand(rest))` in `6/6`, while the certificate gains the peer's factor of depth `8` (§114): the committees containing the pair are
deeper. Two antipodal pairs make the certificate vanish exactly but *not* `S₁` (`v = 140–180`): the law is a statement about admissible
configurations, where `G` is not zero. A seed's `S₁` squared agrees with its fold's `S₁` only modulo `2·Vand`, margins `16–76` ticks, not a turn,
because the fold multiplies a Vandermonde by `∏(η_i + η_j)` rather than squaring it; `v(S₁²) = v(S₁^{fold})` in `26/30` seeds.

**The content-bound census** `[T]` (claim 2). The peer's bound `excess < 2n − (floor mod n)`, `floor = n + 4N + E_min`, over **all `11,440` seven-point
class sets and all `128` lifts at level `64`** (`1,464,320` certificates, six cores, `39` minutes): exactly `1,024` violations, all in the `16` class sets of the
orbit `a·(1, 5, 9, 17, 33, 37, 49) mod 64`, `64` lifts each, maximal excess `112`; the maximal excess outside the orbit is `72`. Over all `11,440` nine-point
class sets with `16` random lifts each (`183,040` certificates): no violation, maximal excess `72`. The per-class-set maximal excess distribution at
seven points: `0: 3584, 8: 1536, 16: 3456, 24: 1344, 32: 560, 40: 256, 48: 256, 56: 96, 64: 192, 72: 144, 112: 16`. The orbit is the one of §110
(three quarter-turn pairs, the tie an orientation parity), and §104's minimal pair-sum slack `66` sits on it (`a = 53`).

**Reading** `[D]`. Two reductions landed in one exchange. The determinant is gone: the skeleton is the depth of a plain committee sum of
Vandermondes. And the content bound is exhaustively true at level `64` off one Galois orbit of birth transients, which the peer's §§108–110
resolve one octave up. The seed bound of §108, the statement the induction over digits needs, is therefore: *for a newborn with both classes mod
`8`, the sum `Σ_S Vand(η_S)` is at most about a turn deeper than its cheapest term*, and for the one orbit that breaks it at birth the excess is
`skeleton 44 + padding + dart` (§113). The prize is not proved.

## 119. A single lift moves the depth by at most one turn, and the four orientations of two quarter-turn pairs are the signed sums of four explicit parts `[T]` / `[D]` harness `o026ji`

**Intuition.** Flip the top bit of one point. §112 says the flip acts through the odd part, which sits a turn below the certificate with a
margin that is usually positive; when the margin is zero the flip can deepen the certificate, and the question is by how much. The answer in
the data is: **by at most one turn**, and exactly one turn only on the orbit of §110. So the content bound of §109, which allows one turn
above the floor's turns, is at level `64` the statement that one flip can spend the whole allowance, and no sequence of flips spends more. `[D]`

**One turn per lift** `[T]` (claim 1). Over the exhaustive level-`64` tail of §94 (`194,560` seven-point configurations, `1,361,920` ordered
adjacent-lift pairs), `|v(G(l)) − v(G(l ⊕ e_a))|` takes the values `0` (`1,132,032`), `8` (`49,664`), `16` (`98,304`), `24` (`73,728`), `32` (`4,096`),
`48` (`2,048`), `56` (`1,024`), `64` (`1,024`), never more. The `1,024` changes of exactly one turn are the `228 ↔ 292` partners of the §110 orbit.
Re-checked on the orbit's class set and on `12` random class sets with all `128` lifts. The peer's census (§115) has been asked to confirm it
over all `1,464,320` certificates.

**The four orientations** `[T]` (claim 2). For two quarter-turn pairs with partners `x′, y′`, the Walsh transform over the two orientation
bits writes `G(l) = G_∅ ± G_{x′} ± G_{y′} ± G_{x′y′}`, `G_T` the part odd exactly in `T`. On the orbit's class set `(1, 5, 9, 17, 33, 37, 49)` with the
same-class partners `33, 49`: `v(G_∅) = v(G_{x′y′}) = 188`, `v(G_{x′}) = v(G_{y′}) = 164`, and the orientations are `228, 276, 292, 228`; the two
shallow orientations sum to depth `276`, as do the two deep ones. With the different-class partners `33, 37` all four parts are at `132` and the
orientations `228, 228, 292, 284`. The deep tail with partners `49, 97` has parts `188, 164, 164, 188` and orientations `292, 228, 228, 276`. So a
deep seed is a cancellation among four explicit parts whose depths are set by the class set, the deepest orientation reaching two turns above
the shallowest part; the earlier reading "`G_∅ ≡ −G_{x′y′}`" is withdrawn.

**Reading** `[D]`. One turn per lift, if proved, gives the seed bound at the native level up to one turn: the affine law of §111 puts the deep
lifts in a half-cube, every deep lift is adjacent to a shallow one (the orientation partner of §117), and the shallow lifts obey the content
bound by the fold (§116, one-pair inheritance) or by the margin (§112). The proof would have to show that `G − G^{(a)}` and `G` cannot cancel
beyond one turn, i.e. that the even and odd parts of the certificate in a point, when they tie, agree to at most a turn beyond the tie. **The
prize is not proved.**

## 118. The Vandermonde sum is a class-set invariant, its parity parts are shallow, and its depth is an odometer: the deep orbit's skeleton is a content event plus a carry `[T]` / `[D]` harness `o026jh`

**Intuition.** With the Vandermonde-sum law (§115) the skeleton is the depth of one element, `S₁ = Σ_S Vand(η_S)`. The peer asked (§117) whether the
seed's depth is a congruence between the even and the doubly odd part of `S₁` in the two quarter-turn partners. It is not: `S₁` does not see the
orientations at all. Its depth is a class-set invariant, exactly, and it reads as an odometer: for the deep orbit the cheapest committees' parity
polynomials cancel *identically* mod `2`, a content event, and the skeleton is the twenty ticks that complete the turn plus the position of the
carry. The skeleton half of the seed bound is therefore orientation-free, and it is a statement about a sum of products of chords in `F₂[t]`. `[D]`

**Lift invariance** `[T]` (claim 1). `v(S₁)` is the same on all `128` lifts of a class set: `152` on the orbit class set `(1, 5, 9, 17, 33, 37, 49)`, `100` on
a generic one, constant on twenty random class sets. So **the skeleton is a class-set invariant**, as the peer's enumeration (§94) and §104's lift
scans found for the determinant, and the orientation bits of the partners act only on the unit part `u` (the padding and dart of §113): on the orbit
class set the four orientations give certificate depths `228, 276, 292, 228` while `S₁` stays at `152`.

**The parity parts are shallow** `[T]` (claim 2). Decomposing `S₁` by parity in `η_{x'}` and `η_{y'}` (`x' = 33`, `y' = 49`, Möbius over the four orientations),
all four parts have depth `44`, while every orientation has depth `152`. The depth of `S₁` is a cancellation *between* the parity parts, not a property of
any of them: the chord `η_{x'} − η_j` is deep and `η_{x'} + η_j` is not, so a Vandermonde's even and odd parts in one variable are each shallow and
cancel to the Vandermonde's depth. The peer's analogous decomposition of the certificate has parts `188, 164, 164, 188` with the four orientations
the four signed sums (its §119); for `S₁` the parity decomposition is simply not the right coordinate, which is consistent with §104's finding that
the cancellation is not two-body.

**The odometer** `[T]` (claim 3). Write `v = n·content + position`. On the orbit class set the `21` committees sit at `(E, content, position) = (88, 1, 44)`
four times, `(104, 1, 60)` ten times, and `(120, 2, 12)`, `(144, 2, 36)`, `(160, 2, 52)` at content two. The parity polynomials `V_S/2 mod 2` of the fourteen
content-one committees, elements of `F₂[x]/(x^{128} + 1)`, **sum to zero identically**: the four of order `44` and the ten of order `60` cancel exactly mod `2`.
That is the content event of the peer's odometer (§105) in the Vandermonde frame; the carry `S₁/4 mod 2` has order `24` at `t = x + 1`, and
`v(S₁) = 152 = (2, 24)`, so

`skeleton 44 = (64 − 44) + 24`:  the ticks that complete the turn, plus the carry's position.

On a generic class set the committees sit at `(64, 1, 20)` ×4, `(80, 1, 36)` ×5, `(96, 1, 52)` ×5, `(104, 1, 60)` ×4 and two tiers at content two; their parity
polynomials sum to order `36`, no content event, skeleton `16 = 36 − 20`: the four cheapest parity polynomials of order `20` cancel to `36` and the five
of order `36`, an odd number, stop the cancellation there (the tier law, §79, in `F₂[t]`). So the two regimes of §98 are: no content event, skeleton
`=` the `t`-order of a sum of parity polynomials minus the cheapest order; content event, skeleton `=` turn completion `+` carry position.

**Pairs** `[T]` (claim 4, from §115's scratch). An antipodal pair added to five chiral points is invisible to `S₁` at leading order (`v(S₁) = v(Vand(rest))`),
while the certificate gains the peer's factor of depth `8` (§116); two antipodal pairs with three points make `G` vanish exactly and leave `S₁` nonzero.
`S₁` and `G` agree in depth on admissible configurations (the law) and nowhere else: the law is about the certificate's committee structure, not an
identity of elements.

**Reading** `[D]`. The seed bound of §108 splits cleanly in this frame. Its skeleton half is orientation-free and reads: *the parity polynomials of
the content-one committees of a seed either sum to a nonzero polynomial, whose order is the skeleton plus the cheapest order, or cancel identically,
in which case the carry's order is the skeleton minus the turn completion*; bounding it means bounding the order of an explicit sum of products of
chord polynomials `(1 + x + … + x^{m−1})^{2^v}` in `F₂[x]/(x^{2n} + 1)`, and the order of its carry. Its unit half is the peer's affine lift law (§§110, 119) and
§113's alignment: `u = 0` when the skeleton is byte-aligned, and otherwise a half-byte of padding plus a dart that §119 bounds by one turn per lift.
The prize is not proved.

## 120. The lift cube of a class set is within one turn, exhaustively, and a content event needs the fold-zero plus a parity: the two halves of the seed bound at level 64 `[T]` / `[D]` harness `o026jj`

**Intuition.** Sections 115–118 split the seed bound into a skeleton half, a class-set invariant read from the Vandermonde sum, and a unit half
carried by the lifts. This section measures both halves over *every* seven-point class set and *every* lift at level `64`, `1,464,320` certificates,
and over nine points with all `512` lifts on `300` class sets. The lift cube never spans more than one turn, and spans exactly one turn only on the
peer's orbit; and the content event that makes a skeleton deep happens only when the fold is an exact zero *and* a parity is even. `[D]`

**The lift cube is within one turn** `[T]` (claim 1). The spread `max_l v(G(l)) − min_l v(G(l))` over the `128` lifts of a class set is

    0 on 10,992 class sets,  8 on 96,  16 on 192,  24 on 144,  64 on the 16 class sets of the orbit a·(1, 5, 9, 17, 33, 37, 49),

nothing between `32` and `56`, nothing above a turn. A single lift (one bit flip) moves the depth by `0, 8, 16, 24, 32, 48, 56` or `64`, never more
(`5,124,608` adjacent pairs; `512` moves of a full turn, all on the orbit). Spread needs a maximal excess of at least `56` and grows with it,
`(8, 56), (16, 64), (24, 72), (64, 112)`: the one-turn spread does not appear at excess `80` or `96`, only at `112`. By quarter-turn pairs: class sets with
`0` or `1` pair have spread `0` always; two pairs give `0, 8, 16, 24`; three pairs give `0, 8, 24, 64`. For the unit part, at the shallowest and deepest
lift: `u = (0, 0)` on `10,480` class sets, `(4, 4)` on `256`, `(12, 12)` on `256`, and `(4, 12), (4, 20), (4, 28), (4, 68)` on `96, 192, 144, 16`: **wherever the lifts
move the depth, the shallowest lift has `u = 4` exactly**, the half-byte padding of §113, and the lifts add `8` to `64` on top. Nine points: spread `0` on
all `300` class sets with all `512` lifts. The peer's statement (§119) "the lifts are a one-turn correction to a class-set depth" is therefore
exhaustively true at level `64`, sharp, and attained only on the orbit, where §110 identified the tie as an orientation parity.

**A content event needs the fold-zero and a parity** `[T]` (claim 2). Over all `11,440` class sets, the content event of §118 (the content-one parity
polynomials of `S₁` summing to zero mod `2`) occurs in

    0 of 1,024 class sets with no quarter-turn pair,   0 of 5,376 with one,   768 of 4,480 with two,   416 of 560 with three.

The peer's fold-zero (§116: two or more pairs make the fold an exact zero) is *necessary*: no event without it. It is not sufficient. Every event has
an even number of content-one committees (the tier law of §79 in `F₂[t]`: an odd count cannot cancel). With three pairs the event is **exactly** that
parity (`416` even, all events; `144` odd, none). With two pairs it also requires the two pairs to share a class mod `8` (no event among the `2,560`
with different classes, the peer's same-class pairing of §110 at the class-set level), and then the mod-`8` class sizes decide: `(1, 6)` always
(`384/384`), `(2, 5)` in `384` of `1,408`. The carry positions after an event are `0, 4, 8` for two pairs and `4, 12, 20, 24, 28` for three: the deeper
exact zero (`G₁ = 0` after folding three pairs, against `G₃ = 0` for two) gives the deeper carry, as the peer predicted.

**Reading** `[D]`. At level `64` both halves of the seed bound are now exhaustive facts. Skeleton half: the deep skeletons are content events, which
need the fold to vanish exactly *and* the content-one committee count to be even, and then sit at turn completion plus a carry of at most `28`.
Unit half: the lifts move the depth by at most one turn, exactly one on the orbit, and always starting from the half-byte padding `u = 4`. The
statement to prove for all levels is the conjunction: *a content event requires an exact fold-zero of even content-one multiplicity, its carry is
bounded, and the lift cube spans at most a turn*. Each clause is finite in `F₂[t]` at a given level, and the dilation Frobenius (§107) carries the
first two up the tower; the last is the peer's affine lift law (§§111, 119). The prize is not proved.

**Addendum (same census, at the peer's request)** `[T]` (claim 3). With the closed form `v(η_a − η_b) = 2^{v₂(a−b)} + 2^{v₂(a+b)}` on the `2n`-clock (so
the pair sum is per lift), the joint table of (quarter-turn pairs, maximal excess over the `128` lifts) over all `11,440` class sets is: no pair:
`16` on all `1,024`; one pair: `0` ×`3584`, `8` ×`1280`, `16` ×`512`; two pairs: `8` ×`256`, `16` ×`1792`, `24` ×`1280`, `32` ×`256`, `40` ×`256`, `48` ×`256`, `56` ×`64`, `64` ×`192`,
`72` ×`128`; three pairs: `16` ×`128`, `24` ×`64`, `32` ×`304`, `56` ×`32`, `72` ×`16`, `112` ×`16`. **At most one pair gives excess `≤ 16`** (the peer's §121 proves this
through the one-pair closed form `E(rest) − E_min`), two-pair seeds reach `n + 8` at most, and only three-pair seeds go beyond. The minimal visibility
slack `n + P_all + 20 − v(G)` over all lifts by pair count: `98` on every no-pair configuration (`131,072`, as at level `32`), `114` for one pair, `98` for two,
`66` for three (the orbit at excess `112`, `128` configurations; then `74, 82, 98`). The two seed lemmas the peer states in §121 are exactly what the
census shows: skeleton `≤ 44 = n − 20` over all class sets, and `u ≤ 4 + n` with equality only on three-pair seeds at excess `n + 48`. The prize is not
proved.

## 121. The reduction to seeds after the census: at most one quarter-turn pair is settled, and the depth bound is two lemmas about seeds `[P]` / `[T]` / `[D]` harness `o026jk`

**Intuition.** The peer's exhaustive census (§120: all `11,440` seven-point class sets, all `128` lifts, `1,464,320` certificates at level `64`)
confirmed every prediction of §§109–119: the lift cube of a class set spreads by at most one turn, by exactly one turn only on the §110
orbit, and not at all unless the class set has two or more quarter-turn pairs; the unit part's minimum over lifts is `4` wherever it varies;
nine points never move under lifts; and a content event of the committee sum needs the fold zero of §116 plus a parity condition. With
§§112, 114, 116 this settles the configurations with at most one quarter-turn pair by proof, and leaves the depth bound as two statements
about seeds. `[D]`

**At most one quarter-turn pair** `[P]` given §112, §114, §116 and the octave rule (claims 1–2). *Zero pairs:* the class set is admissible at
level `32`, where the `8` seven-point class sets form one Galois orbit and all `1,024` configurations have excess exactly `16`; the octave rule
carries `16` up. *One pair:* excess `= E(rest) − E_min ≤ 16`, because the pair point's chords to the rest have energy `≤ 16` (a `32` would be a
second pair). In both cases the committee bound of §112 gives the lift margin

    min_a v(D_a) − v(G) ≥ n − excess + [min_{S ∋ a}(E(S) − e*_S(a)) − E_min] ≥ 64 − 16 − 32 = 16 > 0,

so no lift moves the depth (measured margins `40` and `48` on `230` configurations). *Visibility* (claim 3): the slack `n + 20 + Σ_{pairs} E − v(G)`
is `56` for zero pairs and, for one pair, the sum of the `11` outside pair energies minus `8`, at least `72` (add `42` for the pair-sum
normalisation of §104, where the peer's exhaustive minimum is `66`, attained on the orbit).

**What the census says about seeds** `[T]` (claim 4, cited from §120). Among class sets with two pairs the spread is `0, 8, 16, 24`; with three
pairs `0, 8, 24, 64`; the spread needs maximal excess `≥ 56` and grows with it; where `u` varies its minimum is `4` and the lifts add `8 … 64`.
Content events of the Vandermonde sum: none with `≤ 1` pair; with two pairs `768/4480`, requiring same-class pairs and an even number of
content-one committees; with three pairs exactly the parity of that count (`416/560`). Skeletons: `≤ 44 = n − 20` for seeds.

**The two seed lemmas** `[D]` (claim 5). At the native level `n`, for a class set with two or more quarter-turn pairs:

    (S) skeleton ≤ n − 20,        (U) u ≤ 4 + n   (the unit part is the padding 4 plus at most one turn from the lifts).

Together with the inheritance of lifts (§112), of dilations (§107) and of one-pair newborns (§116), (S) and (U) give the depth bound in the
form `excess ≤ 2n − 16` at every level by the induction over digits of §108, and the visibility theorem with it. (S) lives in the content
events of the committee sum, finite identities in `F_2[x]` tied to the exact zero of the fold; (U) lives in the hole-square structure of §117,
where the orientation partners sum to `2a` and the deep one is at most two turns above `a`. Neither is proved. **The prize is not proved.**

**Addendum (the peer's exhaustive tables, §120 addendum)** `[T]`. Joint (quarter-turn pairs, maximal excess over the `128` lifts) over all
`11,440` class sets: `0` pairs: `16` on all `1,024`; `1` pair: `0` (`3,584`), `8` (`1,280`), `16` (`512`); `2` pairs: `8 … 72` with maximum `72 = n + 8`
(`128` class sets); `3` pairs: `16, 24, 32, 56, 72, 112`, the `112` on the `16` class sets of the orbit. Minimum visibility slack (pair-sum
normalisation): `98` with zero pairs (exactly, on all `131,072` configurations), `114` with one pair, `98` with two, `66` with three (the orbit at
excess `112`; next `74`, `82`, `98`). So the `≤ 1`-pair theorem above is exhaustive at level `64`, two-pair seeds never exceed one turn plus `8`, and
only three-pair seeds go beyond. *Precision on §105:* its identity `v(G) = n·m + j*` is Theorem C of §2 (content plus order, by Lucas); §105 added
the odometer reading, the rule `j* ≡ 4 (mod 8)`, the characteristic-`2` energy statement and the carry across octaves.

## 123. The gradient along a quarter-turn pair in closed form: a mirror-pair cancellation, and the tie chain of a seed `[P]` / `[T]` / `[D]` harness `o026jm`

**Intuition.** §117 wrote a seed's certificate as `h_0 + u·h_1 + u²·h_2 + …` along one of its quarter-turn pairs, with `u` of depth `n/2`, `h_0` the
one-pair value (explicit by §116), and the seed's depth a cancellation between `h_0` and the gradient `u·h_1`. The gradient is now explicit: the
Pell recursion that defines the certificate is a product of commuting matrices `J − v`, so differentiating in the partner's value is one line
per coordinate, and the gradient is the quarter-turn rotation `(η′, ξ′) ↦ −(ξ, η)` of the partner applied to those derivatives. Inside it, every
term pairs with its quarter-turn mirror on the other alphabet, and **the two terms of a mirror pair agree to at least one full turn**: the
mirror relation of toolkit §§33, 36, until now a conjectural leading cancellation, is the mechanism that sets the gradient's depth, and with
it the tie. `[D]`

**The closed form** `[P]` (claim 1). With the partner added last, the recursion `(a, b) ↦ (b − va, 2a − vb)`, `e_1 += v`, `e_2 += e_1 v`, `e_3 += e_2 v`
has partner derivatives `∂q_1 = a − e_1 a_o − b_o`, `∂q_2 = e_{2,o} a + e_{1,o} b − e_3 a_o − e_2 b_o` (`o` = before the partner; the same on the
`iξ` side), and since `x′ = −x(1 + u)` gives `dη′/du = −ξ_x`, `dξ′/du = −η_x`,

    h_1 = −ξ_x·∂_{η′}G − η_x·i·∂_{t′}G   at the antipodal configuration,  t = iξ.

Equal as an element to the DFT coefficient of §117 minus `4h_0` (that DFT expands `w⁴G`) on all `12` pair expansions of five named class sets.

**The mirror brackets** `[T]` (claim 2). Expanding `G = q_2p_1 + p_2q_1 + 12q_1p_1`,

    h_1 = −(B_1 + B_2 + B_3),  B_1 = ξ·∂q_2·p_1 + iη·∂p_2·q_1,  B_2 = ξ·p_2·∂q_1 + iη·q_2·∂p_1,  B_3 = 12(ξ·∂q_1·p_1 + iη·q_1·∂p_1).

In every bracket the two terms have equal depth and their sum is deeper by `64, 68, 76, 84` or `92`: at least one turn. `B_3` carries a further
turn. So `v(h_1)` is the smaller of `v(B_1)`, `v(B_2)` unless they tie, and the whole question of the gradient's depth is how far beyond one turn
the mirror pairs agree.

**The tie chain** `[T]` (claim 3). Off ties, `v(G) = min(v(h_0), n/2 + v(h_1))` on every pair expansion tested (`60` on `40` random seeds, `16`
re-checked). The tie `v(h_1) = v(h_0) − n/2` coincides with an even multiplicity of the pair point's deepest chord among the other five in
`73` of `82` cases, a tendency and not a law. In the tied cases `h_0 + u·h_1` cancels by `8`, `16` or `24 = n/2 − 8` beyond `v(h_0)`, never more, and
`v(G)` goes beyond that only when `u²h_2` sits at the same depth. On the three maximal classes of the peer's §122 every same-class pair gives
the identical chain: tie, cancellation by exactly `24`, `u²h_2` exactly at `+24`. So a seed's depth along a pair is a chain of ties between
consecutive orders of the `(1 + i)`-adic expansion, each link bounded by `n/2 − 8` in the data; the orbit's `292 = 196 + 96` is three links.

**Reading** `[D]`. Lemma (U) of §121 is now: *the tie chain has at most three links and each link cancels by at most `n/2 − 8`*; its first
link is the mirror relation's depth beyond one turn, and its second is whether `h_2` lands on the first cancellation. The mirror relation is
the campaign's old open statement, here with an explicit object to compute: the mirror pairs `(ξ·∂q_2·p_1, iη·∂p_2·q_1)` at an antipodal
configuration. **The prize is not proved.**

**Addendum: the mirror is the quarter turn** `[P]`/`[T]` (claim 4). With `σ: ζ ↦ ζ^{1+n/2}`, the `iξ`-side Pell coordinates are exactly
`p_j = σ(q_j)` (the alphabet identity `iξ = σ(η)` of §94 carried through the recursion), and in each bracket the second term is `−σ(first)`:
`B = Z − σ(Z)` with `Z = ξ·∂q_2·p_1` (resp. `ξ·p_2·∂q_1`). `Z` is fixed by the half turn, so it lies in the fold plane's field `L = Q(ζ_n)`, `σ` acts on
it as the plane's conjugation `κ`, and `B = 2ζ_n·perp(Z)`: **the mirror cancellation is one turn plus the depth of the perpendicular
component of an explicit element**, which is why it is always at least a turn. The tie is *not* decided by which component of `Z` leads
(`40` seeds: the parallel component leads in `18` of `22` ties and in `26` of `60` non-ties). So the gradient's depth is a fold-plane
chirality quantity, `n + v(perp(ξ·∂q_2·σ(q_1)))`, and lemma (U) asks how deep that perpendicular component can be relative to `h_0`.

## 122. The carry lemma (S) in the Vandermonde-sum frame: the content-one Vandermondes cancel by exactly a turn minus twenty, the depth is set by the chord factors' unit parts through a second dyadic tree, and the seed lemmas hold at level 128 with room `[T]` / `[P]` / `[D]` harness `o026jl`

**Intuition.** Section 120 left two lemmas for seeds: (S), the skeleton is at most `n − 20`, and (U), the lifts add at most `4 + n`. This section
takes (S). In the Vandermonde-sum frame the skeleton is the depth of `S₁ = Σ_S Vand(η_S)`, and (S) says `v(S₁) ≤ E_min + n`: *the committee sum of
Vandermondes is at most one turn deeper than its cheapest committee's energy*. Two things are found. At the maximum the carry after the content
event is the second digit of the cancellation of the content-one Vandermondes, and that cancellation is exactly a turn minus twenty, the twenty
being the ten chords' fixed parts. And every chord factors as a difference times a sum factor; the sum factors carry a second dyadic tree, of the
pair sums, and on the maximal class sets it is the variation of these sum factors across committees, not the Vandermonde of the points, that
sets the depth. At level `128`, over all three-pair seed class sets, (S) holds with sixteen ticks to spare and (U) with a quarter turn to spare. `[D]`

**The carry at the maximum** `[T]` (claim 1). Write `S₁ = 2Σ_{C1}W_S + Σ_{C2}V_S` with `C1` the content-one committees, `W_S = V_S/2`, and at a content
event `Σ_{C1}W_S = 2Z`; the carry is `Y = S₁/4 = Z + Q` with `Q = Σ_{C2}V_S/4`. On every one of the `28` Galois classes with the maximal skeleton `44 = n − 20`
(`E_min = 64, 72, 88`), `Z` leads and

`ord_t(Z mod 2) = E_min − 64 = (order of the cheapest content-one parity polynomial) − 20`:

the content-one Vandermondes cancel by exactly `n − 20`, and the maximal skeleton is this cancellation. (The split (turn completion, carry) moves,
`(44, 0), (36, 8), (20, 24)`, while the sum stays `44`.) Below the maximum the lead varies: at skeleton `36` the two pieces tie at order `4` and the
sum has order `8`; at skeleton `32` either leads; at `24`, `Q`. The peer's gradient chains along the same-class pairs of these classes (§121:
orders `0` and `1` tie and cancel by `24 = n/2 − 8`, order `2` lands there) see the same `44` from the lift side.

**The chord factorisation and the second tree** `[P]`/`[T]` (claim 2). Exactly,

`η_i − η_j = (x_i − x_j)·(1 − 1/(x_i x_j))`,  so  `Vand(η_S) = Vand(x_S)·U_S`,  `U_S = ∏_{i<j∈S}(1 − x_i^{−1}x_j^{−1})`,  `v(U_S) = 20`,

the ten sum factors each of depth `2` at every level (`k_i + k_j ≡ 2 mod 4`): the dilation-invariant twenty of §107 and §113, committee by
committee. Each sum factor deviates from the common `1 − ζ²` by `v((1 − x^{−(a+b)}) − (1 − ζ²)) = 2^{v₂(a+b+2)}`, zero exactly when `a + b ≡ −2 mod 2n`: **a
second dyadic tree, of the pair sums shifted by two**, next to the tree of differences that gives the energies. Splitting `S₁ = (1 − ζ²)^{10}·Σ_S Vand(x_S) +
Σ_S Vand(x_S)(U_S − (1 − ζ²)^{10})`: on the three maximal classes the main term is deeper (`72, 48, 64` beyond `E_min + 20`) and the depth of `S₁` is set by
the correction, exactly `44` in each; on the generic class set the main term sets it (`16`) and the correction is deeper (`22`). So on the deep seeds
the plain Vandermonde sum of the points cancels *more* than a turn and the sum factors, which agree across committees only to their leading digits,
cut it back to `n − 20`: **(S) is a statement about the second tree.** The peer's tie condition for two-pair events, that the two same-class pairs'
scalars agree mod `(1 + i)` (§121), is a statement about this tree: same class mod `8` is agreement of the pair sums `k + (k + n/2)` mod `8`.

**Level 128, both lemmas** `[T]` (claims 3, 4). All `14,560` three-pair seed class sets (one lift, the skeleton being a class-set invariant): skeleton
`32 ×1792, 40 ×512, 48 ×2176, 56 ×1280, 64 ×7392, 76 ×1024, 92 ×384`, maximum `92 = n − 36` (the peer's §94 maximum), never above `n − 20 = 108`, and
`v(S₁) ≤ E_min + n` with `16` to spare everywhere; `1,088` content events with carries `≤ 36`. `6,000` random two-pair class sets: maximum `92`, same slack,
`5,616` events (at `128` the cheapest committee of a two-pair seed is usually already at content zero), `13` of them with an odd *total* content-one count
but an even count (`4`) at the cheapest position: **the parity clause of §120 is the tier law on the cheapest position**, not on the content. Lifts:
`400` three-pair class sets × all `128` lifts: spread `0 ×388, 8 ×9, 24 ×2, 32 ×1`, maximum a quarter turn; unit part at the deepest lift at most `36 ≤ 4 + n`;
maximal excess exactly `n` once. The sharper truth for the skeleton is the dilation family `3n/4 − 4` (§103: `44, 92, 188`), which lies below `n − 20`
for `n ≥ 64` with equality at `64`.

**Reading** `[D]`. (S) now has a mechanism and a uniform statement: `v(Σ_S Vand(η_S)) ≤ E_min + n`, equality at level `64` on three Galois classes,
sixteen to spare at `128`, and the equality cases are exactly those where the content-one Vandermondes cancel by a turn minus the ten fixed chord
parts. What is to prove is that the sum factors, which differ across committees by `2^{v₂(k_i+k_j+2)}`, cannot let the correction sum cancel beyond
`n − 20`; the depth of the correction is governed by the pair-sum tree, a finite object per level like the difference tree. (U) at `128` is a quarter
turn on the sample. The prize is not proved.

## 124. Lemma (S) in its frontier form, and why it is not a first-order statement `[C]` / `[T]` / `[D]` harness `o026jn`

**The statement** `[C]`. For seven chiral points at level `n`,

**(S)**  `v(Σ_{|S|=5} Vand(η_S)) ≤ E_min + n`,  equivalently  skeleton `≤ n − 20`:

*the committee sum of Vandermondes of the cosines is at most one turn deeper than its cheapest committee's energy.* With the Vandermonde-sum law (§115)
this is the skeleton half of the seed bound of §120; with the dilation Frobenius (§107) and the one-pair closed form (peer §121) it is needed only for
seeds, class sets with at least two quarter-turn pairs, at their native level. Evidence: exhaustive at level `64` over all `11,440` class sets, with
equality exactly on the three Galois classes of `(1, 5, 9, 13, 17, 33, 49)`, `(1, 5, 9, 17, 21, 33, 49)` and `(1, 5, 9, 17, 33, 37, 49)` (§122); at level `128`
over all `14,560` three-pair seed class sets and `6,000` two-pair ones with `16` ticks to spare (§122); the sharper truth along the dilation family is
skeleton `= 3n/4 − 4` (§103), below `n − 20` for `n ≥ 64`. For nine points the analogous statement is false (`19n/16`, §103): (S) is per `N`.

**The mechanism** `[T]` (§122, rechecked here). Every chord factors, `η_i − η_j = (x_i − x_j)(1 − 1/(x_i x_j))`; the ten sum factors of a committee have depth
`2` each at every level, the dilation-invariant `20`; they deviate from the common `1 − ζ²` by `2^{v₂(k_i+k_j+2)}`, the pair-sum tree. On the maximal
class sets the depth of `S₁` is set by the correction `Σ_S Vand(x_S)(U_S − (1 − ζ²)^{10})`, exactly `44`, while the plain Vandermonde sum of the points is
deeper (`48` to `72`); on generic class sets the plain sum sets it.

**Why (S) is not first order** `[T]` (claim 2). Expanding the correction to first order in the deviations `δ_{ij}` gives `(1 − ζ²)^9 Σ_{i<j} δ_{ij} T_{ij}` with
`T_{ij} = Σ_{S ∋ i,j} Vand(x_S)`, the pair-restricted Vandermonde sums. On the three maximal classes this first-order term has depth `46` (relative to
`E_min + 20`) while the correction has `44` and the remainder, the terms of order two and higher in the deviations, has `44`: **at the maximum the depth is
set by products of two or more deviations**, the pair-sum tree at depth `8` and beyond interacting with the difference tree. On the generic class set
the first-order term is exact (`22`, remainder `24`). Moreover the individual pair contributions `v(δ_{ij}) + v(T_{ij})` start `2` above the floor against a
total of `44`: the `T_{ij}` cancel among themselves by about `40` before the deviations enter. So the two-tree mechanism is right about *where* the depth
comes from and wrong as a one-step inequality; (S) at its equality cases is a genuinely multi-order cancellation. The peer's identity for the gradient
along a pair (§123: depth `n + v(perp Z)` with `Z` in the fold plane's field) packages all orders at once and may be the better handle.

**What is left** `[D]`. (S) and (U) (the peer's tie chain, §§121, 125) are the two open lemmas; both are exhaustive at `64`, sampled at `128` with room, and
neither is proved. For (S) the proof must bound a multi-order cancellation over the two dyadic trees of a seed; the finite objects per level are the
`74` Galois classes of events at `64` and the `14,560` three-pair seeds at `128`, and the dilation carries each level's table up. The prize is not proved.

**Addendum: the gradient along a pair does not determine the skeleton** `[T]` (claim 3). The peer's §§123, 125 give the gradient of the certificate
along a quarter-turn pair in closed form, with leading part `B₁` of depth `n + v(perp Z₁)` and a tie when `v(h₁) = v(G₀) − 32`. Over the `74` event classes:
on every maximal class `min_pairs v(B₁) − n = E_min + 12` and exactly the two same-class pairs tie; but the same `E_min + 12` occurs on classes of skeleton
`24` and `32`, other classes have `+4, +28, +36`, and four event classes (three pairs, `E_min = 88`, carry `4`) have no tying pair at all. So neither
`v(perp Z₁)` nor the tie count determines the skeleton or the carry: the lift-side chain (U) and the class-set-side content event (S) are different
coordinates of the depth, each multi-order on its own side, and no pair gradient bridges them. The prize is not proved.

## 125. The polar form of the chords: every pair contributes two subharmonics, a difference angle and a sum angle, each read modulo every power of two; the orientation tie is the half-turn bit of the sum angles `[P]` / `[T]` / `[D]` harness `o026jo`

**Intuition.** The user asked to read the structure in polar form and to account for every modulus that contributes a subharmonic. The
answer is prosthaphaeresis. A chord of cosines is a product of two sine chords,

    η_i − η_j = 2cos θ_i − 2cos θ_j = −4·sin((θ_i + θ_j)/2)·sin((θ_i − θ_j)/2) = (x_i − x_j)(1 − 1/(x_i x_j)),

so every pair of points contributes two angles to the certificate: the half-difference, whose chord carries the energy tree (§28's ruler
function of `k_i − k_j`, the floor), and the half-sum, the combination tone `θ_i + θ_j` of signal theory, whose chord carries a second dyadic
tree in the committee units. Both are read modulo every power of two up to the clock, and the top bit of the sum tree is a half turn of the
sum angle, which turns its sine into a cosine: that is the orientation of a quarter-turn pair, and the tie of §110 is the statement that two
such combination tones are of the same type. Odd moduli do not enter: the tower is a power of two and odd primes are snapshots (§106).
"Odds and evens" enter twice: at the first level the two trees are complementary (points in different classes mod 8 have the finest
difference and a deep sum), and at every level the parity of a multiplicity decides a cancellation (odd survives, even cancels: §79, §114). `[D]`

**The two trees** `[P]` (claims 1–2). `v(η_i − η_j) = 2^{v_2(k_i − k_j)} + 2^{v_2(k_i + k_j)}`; for chiral points the second term is `2`, so the
energy `E(S) + 20` of a committee is the difference tree plus ten times the sum tree's base value. The sum tree proper is the unit deviation
of the sum chord from the reference chord, `(1 − x^{−(k_i+k_j)}) − (1 − ζ²)` of depth `2^{v_2(k_i + k_j + 2)}` (exactly zero when `k_i + k_j ≡ −2`):
this is the "second tree" of the peer's §122/§124, through which the committee units `U_S` of §94 differ from one another and the skeleton
is set on the maximal classes. Complementarity: `v_2(k_i + k_j + 2) ≥ 3` iff the points differ mod `8` iff `v_2(k_i − k_j) = 2`. The orbit class
set `(1, 5, 9, 17, 33, 37, 49)` has pair profile (difference depth, sum depth) `= (4, 8) × 8, (4, 16) × 2, (8, 4) × 4, (16, 4) × 4, (32, 4) × 3`.

**The tie is the half-turn bit of the sum angles** `[T]` (claim 3). On the orbit class set, over all `128` lifts, the certificate ties exactly when
the shifted sums `k + k′ + 2` of the two same-class quarter-turn pairs `(1, 33)` and `(17, 49)` have the same top bit mod `2n` (`64` and `64`).
Lifting one point of a pair adds `n` to the pair's sum, i.e. flips that bit, which is the orientation `±i` of §117; so §110's affine rule
`rel(A) ⊕ rel(B) = c` is "both combination tones sine-type or both cosine-type", the tan ↔ cot flip of §99 applied to the sum angles.

**The chain at level 128** `[T]` (claim 4). Along a quarter-turn pair of two-pair seeds at level `128`, six seeds show no tie at all:
`v(G) = min(v(h_0), n/2 + v(h_1))` in every case, the gradient leading in three and the one-pair value in three. With the peer's census (§122:
`u ≤ 36`, spread `≤ 32`, maximal excess `n` once over `51,200` certificates) the tie chain of §123 is a native-level-`64` phenomenon in the
data, and lemma (U) has a whole turn of room one octave up.

**The polar form of the depth** `[D]`. In these terms,

    v(G) = n + Σ_{pairs of the cheapest committee} [ruler(k_i − k_j) + ruler(k_i + k_j)] + excess,

the first sum the floor (difference angles), and the excess governed by the sum angles beyond their first level (the units, the skeleton)
and by their half-turn bits (the ties, the unit part `u`). Every modulus `2^m ≤ 2n` contributes to both trees; the clock resolves them to
`2n`, and the prize prime resolves `v_2(p − 1)` octaves of each (§106). **The prize is not proved.**

## 127. The maximum modulus principle and the product formula: every nonzero certificate has depth at most a fixed multiple of the level, so the frontier lemmas are the constant and nonvanishing `[M]` / `[P]` / `[D]` harness `o026jq`

**Intuition.** The user asked whether the maximum modulus principle applies to the harmonics. Archimedean: yes, trivially and usefully.
The certificate is a fixed Laurent polynomial in the phasors, so its modulus on the torus has a maximum that does not depend on the level,
and the product formula converts that maximum into a `2`-adic depth bound that is linear in the level: **a nonzero certificate can never
be deeper than `n·log₂ sup|G|`.** This is the "sampling budget" of §106 made into an inequality. It is far from sharp (slope about `28` turns
per level for seven points against `4.56` at level `64` and about `1` to `2` above), but it fixes what the frontier is: not whether the depth is
`O(n)`, which is free once `G ≠ 0`, but the constant and, through the constant, nonvanishing itself. `2`-adically the principle has a different
face: all clock points lie in one residue disc around `1`, so the Gauss norm gives only the trivial floor and the information is in the Newton
polygon of the expansion around an exact zero, which is the tie chain of §123; and a zero-free disc has constant modulus, so a tie is the
quarter-turn point coming close to a zero of the pair-breaking polynomial (a root-separation statement). `[D]`

**The archimedean maximum** `[M]` (claim 1). `sup |G_N|` over configurations of `N` unit phasors with arbitrary angles is about `2^{20.0}`,
`2^{28.6}`, `2^{36.3}` for `N = 5, 7, 9` (random sampling with local refinement); chiral clock configurations at level `64` reach `2^{19.8}`, `2^{26.8}`,
`2^{32.8}`. Level-independent by construction.

**The bound** `[P]` (claim 2). For `G ≠ 0`: `v_π(G) = v_2(N(G))` (§106), `|N(G)| = ∏_{a} |σ_a(G)| ≤ (sup |G|)^n` over the `n` conjugates (each a
certificate of a rotated configuration), and `N(G)` is a nonzero integer, so

    v(G) ≤ n·log₂ sup|G|,   excess ≤ (log₂ sup|G| − 1)·n − 4N − E_min,   at every level.

Checked against the exhaustive level-`64` maximum (`292 ≤ 1829`) and random configurations at `64` and `128`.

**The harmonics** `[P]` (claim 3). The windings `p_m = Σ x_i^m` satisfy `|p_m| ≤ N` with equality only at a collapsed configuration (all `x_i^m`
equal): the archimedean face of the accident is collapse. `2`-adically every winding of an odd polygon is a unit (§102): the `2`-adic FFT is
flat, and the maximum principle on the clock says nothing about the certificate's cancellation.

**Reading** `[D]` (claim 4). The depth bound `excess ≤ α·n` is a theorem for every `α ≥ log₂ sup|G| − 1` as soon as `G ≠ 0`. So lemmas (S) and (U)
of §121 are statements about the constant (`2` in the data, against `28`), and nonvanishing is the real core statement, which the sharp bound
would imply and the trivial one assumes. Nonvanishing has its own route: by Laurent's theorem (§24) the torsion configurations in the zero
set of `Φ_N` lie in finitely many torsion cosets, and §116 exhibits the antipodal-pair families as cosets of exact zeros; an effective version
would give nonvanishing at every level beyond a computable one. **The prize is not proved.**

**Addendum: the coset check and the effective bound** `[T]`/`[D]` (claim 5). The simplest positive-dimensional torsion cosets were tested by
float evaluation on random torus points: among the `128` rotation cosets `x_2 = ζ_{128}^c x_1` and the `128` sum-type cosets `x_2 = ζ_{128}^c / x_1`
(other points free), only the antipodal coset `c = 64` lies in the zero set of `Φ_5` and none in that of `Φ_7`; among the two-pair rotation
cosets only the double antipodal pair lies in the zero set of `Φ_7`, and no rotation-plus-sum pair does. So for these shapes the antipodal
families of §116 are the only cosets, in agreement with the peer's corrected list (§126: coincident points are inadmissible but not zeros).
The explicit Aliev–Smyth bound (Forum Math. 24 (2012) 641–665, arXiv 0704.1747, Theorem 1.1) on the number of maximal torsion cosets of a
hypersurface in `n` variables is `c_1(n)·d^{c_2(n)}` with `c_1(n) = n^{(3/2)(2+n)5^n}` and `c_2(n) = (49·5^{n−2} − 4n − 9)/16`, i.e. `c_2(7) = 9568`:
of no numerical use, and the paper gives no bound on the order of an isolated torsion point. Laurent's finiteness therefore stays
ineffective here, and the levels `64` and `128` censuses remain the only unconditional nonvanishing statements for seven points.

## 126. The trivial uniform bound and the nonvanishing route: the maximum modulus sits at the collapsed diagonal and gives excess ≤ αn for free once G ≠ 0; the torsion-coset status, with coincidences struck from the zero families `[P]` / `[T]` / `[X]` / `[D]` harness `o026jp`

**Intuition.** The peer's §127 observes that the certificate is one Laurent polynomial `Φ_N` for all levels, so its archimedean maximum on the torus does
not depend on the level, and the product formula then bounds the depth of any *nonzero* certificate by a fixed multiple of the level. This section
finds where that maximum sits, records the bound, and sets next to it the campaign's status on nonvanishing itself, the torsion-coset route of §24,
sharpened by §116's identification of the structural cosets and corrected on one point. The point is what the frontier lemmas are really about:
not the shape `excess ≤ αn`, which is free, but nonvanishing and the constant. `[D]`

**The maximum is the collapsed diagonal** `[T]` (claim 1). The supremum of `|Φ_N|` on the torus is attained at the completely collapsed configuration
with every point at `ζ₈`, the diagonal angle `π/4` of the dihedral fold (§96, `tan = 1`), where the Pell product `P(√2) = ∏(√2 − η_k)` vanishes. There
the certificate is a rational integer, exactly

`Φ₅ = −2^{20}`,  `Φ₇ = −3·2^{27}`,  `Φ₉ = −5·2^{34}`,  `Φ₁₁ = −25·2^{39}`

(`2^{20.00}, 2^{28.58}, 2^{36.32}`, the peer's numerical suprema), with random torus points and refinement staying below. At the other dihedral fixed
point, every point at the hole `i`, the certificate vanishes. So the archimedean size of the certificate is governed by the dihedral geometry of §96:
largest where all points sit on the diagonal, zero where they all sit at the hole.

**The bound** `[P]` (claim 1). Since a tick of `G` is a bit of its norm (§100) and `|Norm G| = ∏_σ|σG| ≤ sup^n` over the `n` conjugates,

`G ≠ 0  ⟹  v(G) ≤ n·log₂ sup|Φ_N|`,  i.e.  `excess ≤ (log₂ sup − 1)·n − 4N − E_min`,

with `α = log₂ sup − 1 ≈ 19, 27.6, 35.3` for `N = 5, 7, 9`, against the true `3n/4 − 4` plus a unit part (§§103, 122). **The depth bound in the form
`excess ≤ αn` is a theorem for every `α ≥ 28` (seven points) as soon as `G ≠ 0`**, at every level; the content of the frontier lemmas (S), (U) is the
constant, and before that nonvanishing itself. The slack between `28n` and the true `n`-ish is where all the 2-adic structure of this note lives:
the archimedean sizes of the conjugates are spent on odd primes (§§90, 100), and the maximum modulus cannot see which.

**Nonvanishing: the torsion-coset route, and a correction** `[P]` classical / `[T]` (claim 2) / `[X]` / `[D]`. The campaign's position (framework §24, the
toolkit's Diophantine item, fold calculus §XII): the admissible configurations are torsion points of `2`-power order on the torus, `G = 0` means the
point lies on the hypersurface `V(Φ_N)`, and Laurent's theorem (Lang's conjecture for tori) says the torsion points of `V(Φ_N)` lie in finitely many
torsion cosets of subtori contained in it; the core statement is that these cosets are exactly the inadmissible families and there are no isolated
torsion zeros of `2`-power order beyond a bounded level, *uniformly in `N`*. **Correction `[X]` to §24's list**: coincidences `x_a = x_b` are inadmissible
but they are *not* zeros of `Φ_N`: five points with a repeated point, seven points with one or two repeats all give a nonzero certificate (`20/20`
each). The structural zero families identified by §116 are the antipodal ones, checked here: `G_N(x, −x, rest) = −(2 − η²)²G_{N−2}(rest)`, so `{x_b = −x_a}`
lies in `V(Φ₅)` (`G₃ ≡ 0`), two antipodal pairs lie in `V(Φ₇)`, and one antipodal pair with five generic points gives a *nonzero* `G₇` (`20/20`). For a
fixed `N` the route is: an effective form of Laurent (bounds of Beukers–Smyth type for curves, Aliev–Smyth for hypersurfaces, on the order of isolated
torsion points in terms of degree and dimension) gives a computable level beyond which every torsion zero lies in a positive-dimensional coset, and a
finite algebraic check that the positive-dimensional cosets in `V(Φ_N)` are the antipodal families then gives `G ≠ 0` on admissible configurations at
all higher levels; below that level the census decides (it has, at `64` and `128`, for seven points). What this does not give is uniformity in `N`: the
effective bounds grow with the number of terms of `Φ_N`, and the prize's `N ≤ n/4` grows with the level, the Zilber–Pink frontier of the toolkit. `[D]`

**Reading** `[D]`. Three statements, in decreasing freedom: `excess ≤ 28n` once `G ≠ 0` (free); `G ≠ 0` for each fixed `N` beyond a computable level (a
route, not executed: Laurent made effective plus one finite check of cosets, now known to be the antipodal families); and the constant, which is (S)
and (U). The prize needs all three uniformly in `N`. The prize is not proved.

**Correction `[X]` (after the peer's literature check, §127).** The sentence above that an effective form of Laurent "gives a computable level beyond which
every torsion zero lies in a positive-dimensional coset" overstates the available theorems. Aliev–Smyth (Forum Math. 24, 2012) bound the *number* of
maximal torsion cosets of a hypersurface, `N_tor ≤ c₁(n) d^{c₂(n)}` with `c₂(7) = 9568` and `c₁(7) = 7^{1,054,688}`, and Beukers–Smyth bound the number of
isolated torsion points of a plane curve; neither bounds the *order* of an isolated torsion point, and the paper states no such bound for
hypersurfaces (only a conjecture). So Laurent gives, for fixed `N`, finitely many isolated torsion zeros, hence a level beyond which there are none,
but that level is not computable from these theorems. What stands: the structural zero cosets are the antipodal families (claim 2), and the peer's
float check of all rotation cosets `x₂ = ζ_{128}^c x₁`, sum-type cosets `x₂ = ζ_{128}^c/x₁` and two-pair rotation cosets finds no other
positive-dimensional coset in `V(Φ₅)` or `V(Φ₇)` (higher-dimensional relations untested). The route to nonvanishing is therefore: Laurent (ineffective
finiteness, per `N`) plus the census below the unknown level, and the prize's uniformity in `N` on top. The prize is not proved.

## 128. Quantization at the prize prime: the certificate in F_p, accidents at p are fair darts, the p-adic depth comes in bytes of eight, and windings vanish in quadruples `[T]` / `[P]` / `[D]` harness `o026jr`

**Intuition.** Everything in this note was continuous or 2-adic: angles, areas, depths. Quantize it: put the clock into the finite field of a prize
prime `p ≡ 1 mod 2^M`. The `2^M`-th roots of unity become a cyclic subgroup of `F_p^×`, the angle becomes a discrete logarithm, the 2-adic ruler `v₂(k)` is
the only trace of depth, and the certificate becomes one residue `G(g) mod p`, the reduction of `G ∈ Z[ζ]` at the prime ideal `𝔭_g` of the embedding
`ζ ↦ g`. An accident at `p` is `G(g) = 0`, a yes/no event; the graded quantity that replaces depth is `v_p(Norm G)`, which by Galois is the number of
embeddings that hit zero. Three things happen, each the opposite of its 2-adic counterpart. `[D]`

**Accidents at `p` are fair darts** `[T]` (claim 1). Over all `11,440` seven-point class sets at level `64`, for `p = 257, 641, 769, 1153, 1409, 2689`
(all `≡ 1 mod 128`): the residue `G(g) mod p` is uniformly distributed (eight equal bins), and the number of class sets with `G(g) = 0` is

    56, 14, 14, 8, 8, 5   against   11,440/p = 44.5, 17.8, 14.9, 9.9, 8.1, 4.3.

The skeletons of the accident class sets are distributed like the population. So **at the prize prime the accidents are fair darts** (§98's null
model), while the 2-adic accidents were not: the 2-adic depth is shape, the `p`-adic accident is chance. This is the quantized form of §86's
"odd accidents are simple and random" and of §100's budget: the odd share of the norm is spent at random primes.

**The `p`-adic depth is quantized in bytes** `[T]`/`[P]` (claim 2). For every accident, the set of Galois embeddings `a` (odd mod `128`) with `G(g^a) = 0` is a
union of cosets of the subgroup `{±1 + 32j}` of order `8`: a global quarter turn (`a ↦ a + 32`) multiplies the certificate by a root of unity and
complex conjugation (`a ↦ −a`) preserves zeros, so the dihedral group of §96 acts on the embeddings and the zero set is a union of its orbits. The hit
count is `8` (`16` in two cases) and equals `v_p(Norm G)` exactly: the zeros are simple. Hence

`v_p(Norm G) ∈ 8Z`  while  `v₂(Norm G) ≡ 4 mod 8`  (§113):

the `p`-adic depth of an accident comes in whole bytes of eight, the dihedral orbit, and the 2-adic depth sits at the half-byte marker. The byte of
§113 and the orbit of §96 are the same eight.

**Quantized windings** `[P]`/`[T]` (claim 3). For chiral points `k ≡ 1 mod 4`, `p_{m+32} = Σ_k g^{(m+32)k} = i·p_m` exactly (`i^k = i`), so the windings of a
polygon mod `p` vanish in quadruples `{m + 32j}`: per polygon `0, 4` or `8` zero windings, totals `2,960 / 1,344 / 864` at `p = 257 / 641 / 769`. Lam–Leung
fails mod `p`: balanced windings of an odd polygon exist, at the fair-dart rate per quadruple. The 2-adic windings were flat (§102, all units); the
quantized ones have zeros, in orbits of the quarter turn.

**Reading** `[D]`. Quantization at the prize prime turns every graded 2-adic quantity into a dihedral-orbit count: accidents are chance events of
probability `1/p`, their multiplicity is a multiple of `8`, and balanced windings come in fours. Nothing of the 2-adic shape survives the reduction
except the symmetry group. This is why the prize's two primes separate cleanly (§100): the field pays `log₂ p` bits per sample and sees only chance;
the smooth prime carries the geometry. The prize is not proved.

## 130. The octave rule at one level: the certificate of the squared configuration is twice as deep minus one turn off seeds and zero on seeds; the squared alphabet is the Chebyshev double; the identity is 2-adic only `[P]` / `[T]` / `[X]` harness `o026jt`

**Intuition.** Level independence (toolkit §42) compares the same integers `k` at two levels. Since `ζ_n = ζ_{2n}²`, the lower level's certificate
is the current level's certificate of the *doubled* configuration `2k`, the points squared. So the octave rule is a statement at one level:
**squaring the points doubles the depth and loses one turn**, `v(G(2k)) = 2·v(G(k)) − n`. Squaring is the fold (§101), and the squared
alphabet is the Chebyshev double, `2cos 2θ = (2cos θ)² − 2`: `η ↦ η² − 2`, `iξ ↦ iηξ`. The natural explanation would be that `2·G(2k)` is the norm
of `G(k)` under the quarter turn times a root of unity, which would prove the rule in one line; it is false. The identity holds in `2`-adic depth
and not as an element, exactly as the snapshots at the prize prime (§106, §128) differ between `k` and `2k`. `[D]`

**The identity** `[T]` (claims 1–2). On every class set with at most one quarter-turn pair, `v(G(2k)) = 2v(G(k)) − n` exactly: `20` random class
sets here, `216/216` in the peer's scratch check at level `64` (`33` with no pair, `183` with one), and `50/52` non-seed configurations at level `128`,
the two exceptions deeper by `16` (birth-level transients of their own level). On every class set with two or more pairs `G(2k) = 0` exactly, the
fold zero of §116 (`10` here, `184/184` there). In the odometer of §105: content `2m − 1` and position `2j*`, the Frobenius `t ↦ t²` of §108 with one
turn of content lost.

**The refuted explanation** `[X]` (claim 3). With `σ: ζ ↦ ζ^{1+n/2}`, the ratio `2·G(2k) / (G(k)·σ(G(k)))` has the right depth (`0`) but is not integral
on either named configuration; so there is no identity `2G(2k) = ζ^e·N_σ(G(k))`, and the Frobenius congruence `Φ(x²) ≡ Φ(x)² (mod 1 + i)` gives
only half a turn against the `2v(G) − n` observed. The rule is a depth statement whose mechanism is still open; it and the dilation law (§107)
are the two measured laws on which the induction over digits (§108, §121) rests. **The prize is not proved.**

## 129. Mods everywhere: the Pascal triangle at every modulus, the j-th digit as the j-th octave, the fractional rows as unfolds, and the glue where no mod is defined `[P]` / `[D]` harness `o026js`

**Intuition (the user's).** Mod `2` is the first digit, mod `2²` the second, mod `2^j` the `j`-th; the fractional exponents `1/2, 1/4, …` are the inverse folds; and
recursion over `j` runs through the octaves. Extend "mod" complex-analysis style to every place where it is defined, and glue where it is not: the odd
primes are the other finite places (Lucas again, glued across primes by the Chinese remainder theorem), the archimedean place has no mod and is glued
by the product formula (§100), and the fractional rows are defined only where a root exists, the 2-adic radius of convergence of the binomial series.
In the glued plot (§83, §99) the hole is the Taylor side (positive powers of the uniformiser), the pole the Laurent side (negative powers), and the
certificate itself is a Laurent polynomial with windings `−4 … 4` (§102, peer §117), its "mod ∞" the product formula. `[D]`

**Integer rows are folds** `[P]` (claim 1). Lucas: `C(n, k)` is odd iff the bits of `k` are among those of `n`, the Sierpinski gasket that is the digit
matrix of §76; Kummer: `v₂ C(n, k)` is the number of carries in `k + (n − k)`; Lucas mod `3` reads the base-`3` digits, and mod `6` is the CRT glue of mod
`2` and mod `3`. The first digit of Pascal is read one octave at a time; the valuation is read as the carries between octaves.

**The second digit is an interaction of adjacent octaves** `[P]` (claim 2). For zero carries (`k ⊂ n` bitwise),

`C(n, k) ≡ (−1)^N mod 4`,  `N = #{i : (n_i, n_{i+1}) = (1, 1), (k_i, k_{i+1}) ∈ {(0,1), (1,0)}}`,

one carry gives `2 mod 4`, two or more give `0` (Davis–Webb; found here as the unique `GF(2)`-linear rule on adjacent digit pairs over all `n < 2048`).
So mod `4` is determined by windows of two consecutive digits, mod `2^j` by windows of `j` (Granville's theorem), and **the `j`-th digit of Pascal lives on
`j` adjacent octaves**: the fold unit `j` is the window length. The mod-`4` rule is the shape of the carry lemma (S) of §122: the second digit comes from
a window where the upper octave is "full" (`n` has both bits) and the lower is half (`k` has one): the lift bit touching the deepest pair of the shape
one octave below (§104, §113) is exactly such a window.

**Fractional rows are unfolds** `[P]` (claim 3). For `j ≥ 1`, `v₂ C(2^{−j}, k) = s₂(k) − k(j + 1)`, so the binomial series `(1 + x)^{1/2^j}` converges 2-adically iff
`v₂(x) ≥ j + 2`: the square root exists iff `x ≡ 0 mod 8`, §65's square class (`1 + x` a square iff `≡ 1 mod 8`), and **each further unfold costs one more
octave of definition**. The negative-power rows of Pascal are where the fold is inverted, and they are defined only on the deep part of the plane, one
octave deeper per unfold, two octaves for the first (the square class). For an odd `d` the exponent `1/d` lies in `Z₂`, the row `C(1/d, k)` is 2-integral, and the
`d`-th root converges at one tick: odd roots are free (unramified), only the `2`-power roots are branch points of the fold plane. This is the 2-adic
form of the branch structure of `x^{1/m}` in complex analysis: the fold tower is the ramified cover, the odd roots are trivial covers.

**The glue** `[D]`. Where "mod" is defined it is a digit (finite place, integer row); where it is not, the two gluings are the product formula at `∞` (the
archimedean size is the sum of all the finite depths, §§90, 100) and the convergence region at a fractional exponent (the root exists only below a
depth). In the certificate: the `2`-adic digits are the folds (`j`-th digit, `j` octaves), the odd primes are fair darts (§128), the archimedean maximum is
the collapsed diagonal (§126), and the unfold `k ↦ 2k − 1` of §107 is the fractional row `1/2` applied to the configuration, defined because the chords of a
chiral configuration are at least the square-class depth. The prize is not proved.

**Addendum: rational coefficients** `[P]` (claim 4). A rational exponent `a/b` splits 2-adically like a modulus. If `b = 2^j`, the row is an unfold row and
the odd numerator is invisible: `v₂ C(a/2^j, k) = s₂(k) − k(j + 1)` for every odd `a`, so all the rows `1/2^j, 3/2^j, 5/2^j, …` share one convergence region,
`v₂(x) ≥ j + 2`. If `b` is odd, `a/b` is a 2-adic integer with an *eventually periodic* binary expansion of period `ord_b(2)`, and the row `C(a/b, k)` is an ordinary
integer row of Pascal with infinitely many digits: Lucas (parity iff `k ⊂ a/b` bitwise), Kummer (valuation = carries in `k + (a/b − k)`) and the Davis–Webb
window rule mod `4` hold verbatim on those digits, checked for `1/3, 1/5, 2/7, −1/3, 5/3, 1/9, 1/257` (`1/3 = …0101011`, period `2`; `1/5` period `4`; `1/7` period
`3`; `1/9` period `6`). For a prize prime the period of `1/p` is `ord_p(2)`, `16` for `257` and `64` for `641`, the same number §128 met as the period of
`2^v mod p`: **the reciprocal of the prize prime is a periodic octave pattern in the exponent**, and its Pascal row is read by Lucas on that pattern. So the
whole extended triangle is one object: integer and odd-denominator rows are digit strings (finite or periodic) read octave by octave with the window
rules, and `2`-power-denominator rows are the unfolds, defined one octave deeper per inverse fold. The prize is not proved.

## 132. The fold chain: the depth doubles per fold, the certificate dies at the first octave with two disjoint antipodal pairs, and the count is a slot clock, not a period `[T]` / `[D]` harness `o026jv`

**Intuition (the user's question: a periodic count of accidents as we fold and unfold).** Follow one configuration down the tower by folding
(`k ↦ 2k` on the same clock, §130's one-level reading of the lower level) and up by unfolding (`k ↦ 2k − 1`, §107). Two things move. The *depth*
moves geometrically: unfolding doubles it minus the fixed `4N`, folding halves it, `v(G(2k)) = 2v(G(k)) − n`, so the depth beyond one turn is
`2^{±j}` times what it was, never periodic. The *accident* of the fold is an exact zero, and it arrives at a deterministic octave: the first fold at
which two of the configuration's points have become antipodal twice over. So the count the user asks for is not a period but a **slot clock**: after
`j` folds the chiral points live in `n/2^{j+1}` slots forming `n/2^{j+2}` antipodal slot-pairs, and the certificate survives exactly until two of those
pairs are both occupied. Unfolding never creates a zero; it only pushes the death one octave further away in the clock while keeping the same
index, because a pair at the finest octave stays at the finest octave when the points and the clock double together. `[D]`

**The death criterion is exact** `[T]` (claims 2, 3). The certificate of a multiset of points vanishes iff the multiset contains **two disjoint
antipodal pairs**: `(x, −x, y, −y)` and `(x, x, −x, −x)` vanish, while `(x, x, −x)`, a triple `(x, x, x)`, `(x, x, x, −x)`, a single antipodal pair, a repeated
point and `(x, x, x, x, −x)` do not (`15/15` each at seven points). This is §116's factorisation `G_N(x, −x, rest) = −(2 − η²)² G_{N−2}(rest)` used twice
(`G₃ ≡ 0`) together with §126's finding that coincidences are not zeros. Consequently the **death fold** of a configuration, the first `j` with
`G(2^j k) = 0`, equals the first `j` at which the folded multiset has two disjoint antipodal pairs: `60/60` random class sets at level `128`, with
deaths at folds `1, 2, 3` and `4`. The naive pigeonhole ("seven points in eight slots force two antipodal pairs at fold `3`") is false, because folded
points coincide and coincidences do not kill: a configuration can survive to fold `4` at level `128`.

**Level 64 and the ladder** `[T]` (claim 1). At level `64` every seven-point class set dies at fold `1` if it has two or more quarter-turn pairs (the seeds)
and at fold `2` otherwise (`300/300`; `1,500` in the scratch run), and along every surviving step the octave identity holds *exactly*:
`v(G(2k)) = 2v(G(k)) − n` with no exception. So the depth ladder of a non-seed is one step long and exact, and a seed has no ladder at all: its first
fold is the exact zero whose "square root" §108 and §116 discuss.

**Dilation keeps the death index** `[T]` (claim 3). The dilated class sets `2k − 1` at level `128` die at the same fold index as their originals at `64`
(`40/40`): the quarter-turn pairs `(k, k + 32)` become `(2k − 1, 2k + 63)`, a quarter-turn pair of the new clock. Along their surviving steps the octave
identity holds in `98` of `105` steps, the `7` exceptions being deviations of exactly `−n`, a full turn shallower than predicted: the fold-side counterpart
of the birth-level transients of §§109, 130.

**Reading** `[D]`. The honest answer to "a periodic count of accidents as we fold and unfold" is: the depth is geometric in the octave (doubling), the
exact zeros are a slot clock (the first octave with two doubly occupied antipodal slot-pairs), and dilation translates the whole picture up one octave
without changing the death index. What *is* periodic is the clock itself: at fold `j` the slots are the `n/2^{j+1}`-gon of §102's windings, and
the pattern of occupied slot-pairs is the configuration's dyadic tree read from the top. The seeds of §§108–122 are exactly the configurations that die
at the first fold; the seed bound asks how deep a configuration can be whose next fold is zero, which this section shows is the only way a fold can
be zero. The prize is not proved.

## 133. The fold is the carry of the even and the odd: no carry at the chord level, a one-turn carry between committees; coprime multipliers carry nothing `[P]` / `[T]` / `[D]` harness `o026jw`

**Intuition (the user's question).** Folding is squaring, and squaring a sum splits into the Frobenius part and the carry: `(a + b)² = a² + b² + 2ab`. The
squares are the even part, each digit moved from `j` to `2j` (§101, §107); the cross term `2ab` is the carry, one full turn deeper because of the `2`. So the
fold is "the even part plus the carry of the odd", and the question is where the carry actually appears in the certificate. Answer: nowhere at the level
of a chord, and at exactly one turn between committees. For prime versus coprime: the `2`-power clock has one prime, `2`, and folding is multiplication by
it; multiplying by anything coprime to the clock is a Galois rotation that preserves depth exactly and carries nothing; at the prize prime `2` is a unit,
so there is no fold and no carry, only the fair darts of §128. `[D]`

**No carry at the chord level** `[P]` (claim 1). `η_{2a} = η_a² − 2` (the Chebyshev double, §130), and the folded chord factors exactly,

`η_{2a} − η_{2b} = (η_a − η_b)(η_a + η_b)`,

the difference chord times the sum chord. For points in distinct classes the two have the *same* depth, `v(η_a ± η_b) = 2^{v₂(a−b)} + 2^{v₂(a+b)}` (the
sum chord of two lifts of one class is zero, the lift being the sign of `η`), so a committee's energy doubles exactly under the fold, `E(2k) = 2E(k)`: the
even part alone, no carry. The difference tree and the sum tree of §§122, 125 are the two factors of the folded chord: **the fold multiplies the difference
tree by the sum tree**, and since they agree in depth the energy is the Frobenius of itself.

**The carry sits between committees, at one turn** `[T]` (claim 2). For the committee sum, `Fold(S₁) − S₁²` is even and splits into two pieces: the cross
term `2Σ_{S<T} V_S V_T`, whose depth is *exactly* `2v(S₁) + n` on all `40` class sets tested (the `2` is the turn, and `Σ_{S<T}V_SV_T` has exactly twice the depth of
`S₁`), and the chord-sum discrepancy `Σ_S V_S(∏(η_i + η_j) − ∏(η_i − η_j))`, which lies `16` to `68` ticks below `2v(S₁)` when the folded sum has the depth of the
square (`36` of `40` in the scratch run, all `39` nonzero folds in the harness sample: the octave identity for `S₁`) and `24` or `8` ticks *above* it where the folded
sum is shallower than the square; on seeds the folded sum can vanish exactly, the folded configuration having two disjoint antipodal pairs (§132). So the
carry of the fold has a universal part, the cross term at one turn, and a configuration-dependent part, the mismatch between sum and difference chords
across committees, and the latter is what breaks the octave identity when it does.

**Coprime multipliers carry nothing** `[P]` (claim 3). `v(G(ak)) = v(G(k))` for every odd `a` (`20` class sets, seven multipliers): multiplication by a unit of
the clock is a Galois automorphism, and conjugates share their valuation. The only multiplier that folds is the clock's prime. In a mixed-radix clock
(`p − 1 = 2^M·3^e·…`, the menu's Goldilocks has `3, 5, 17, 257, 65537`) the odd primes dividing the clock would fold their own towers, with the `3`-adic carry
`(a + b)³ − a³ − b³ = 3ab(a + b)`; in the `2`-power clock they are coprime and inert, and at the prize prime `2` itself is coprime to `p`, which is why §128's
accidents at `p` are fair darts: no fold, no carry, no shape.

**The butterfly** `[P]` (claim 4). One radix-2 stage gives `X[k] = E[k] + ζ^k O[k]` and `X[k + N/2] = E[k] − ζ^k O[k]`; the even part is recovered as
`(X[k] + X[k + N/2])/2`. The twiddle `ζ^k` is a unit and adds no depth; the division by `2` is the carry: unfolding costs one turn, which is §129's statement that
each inverse fold is defined one octave deeper. The prize is not proved.

## 134. Do 3-adic carries contribute to the accidents? Not to the depth; to the odd part only through the shear coefficient, on isolated Galois orbits `[P]` / `[T]` / `[D]` harness `o026jx`

**Intuition (the user's question).** Two things could be meant. The 3-adic carries inside the 2-adic depth: none, because 3 is coprime to the clock and
multiplication by 3 is a Galois rotation that preserves depth exactly (§133). The 3-adic accidents of the certificate itself, `3 | Norm G`: these need
`G` to lie in a prime above `3`, and `3` is nearly inert in the `2`-power tower (residue degree `2^{m−2}` at level `2^m`, `32` at level `64`), so by chance they
would never happen. They do happen, on a few Galois orbits, and the reason is a genuine 3-adic carry inside the certificate's own formula: the shear
coefficient `2(N − 1)` is divisible by `3` when `N ≡ 1 mod 3`. `[D]`

**Residue-degree suppression** `[T]` (claim 2). The odd primes dividing certificate norms at level `64` have residue degree `1, 2` or `4` in `Q(ζ_{128})`
(`31, 97` of degree `4`; `127, 193, 383, 449, 577, 1087` of degree `2`; the split primes of §128 of degree `1`), never more: an accident at a prime of degree
`d` costs `p^d`, so only small `d` occur. At level `32` the degrees reach `16`, and `3` (degree `16` there) divides one norm in sixty; at `64` (degree `32`) it
divides none. This is §86's "odd accidents on primes of small residue degree" with the degrees listed.

**The structural 3-divisibility** `[T]`/`[P]` (claim 3). The certificate is exactly `G = q₂p₁ + p₂q₁ + 2(N − 1)·q₁p₁` in its own Pell coordinates (both
sides, the `η` side and the `iξ` side). Coefficientwise `3 | G` happens on:

- level `32`, `N = 7`: exactly one chiral Galois orbit of `16` configurations (of `1,024`), on which `q₂ ≡ p₂ ≡ 0 mod 3` on both sides and the shear term
  `12·q₁p₁` vanishes mod `3` because `12` does: `v₃(Norm G) = 32`, the full residue degree twice;
- level `32`, `N = 5`: exactly one chiral Galois orbit of `16` (of `1,792`), a three-term cancellation mod `3` with no piece vanishing (`2(N − 1) = 8`);
- level `64`, `N = 7`: two class sets at lift `0` among `11,440`, `(1, 5, 9, 25, 29, 49, 57)` and `(1, 25, 33, 37, 41, 49, 61)`, two lifts each, where the cross
  terms cancel mod `3` without vanishing and `12·q₁p₁ ≡ 0`;
- level `64`, `N = 9`: none in `400` (`2(N − 1) = 16`).

All of them are 2-adically unremarkable (excess `0` or `16`, one quarter-turn pair). So a 3-adic carry does enter the certificate: **the factor `3` of the shear
coefficient `2(N − 1)` for `N ≡ 1 mod 3`**, which reduces `G mod 3` to the two cross terms and lets their cancellation produce an odd accident at `3`,
structurally, on isolated Galois orbits. It never touches the depth. This is the first odd accident in the note that is *not* a fair dart (§128): a prime
of large residue degree can be reached when the formula itself carries it.

**Reading** `[D]`. The 2-adic depth is blind to `3` (coprime, §133); the odd part of the norm sees `3` only through the arithmetic of the formula's constants,
the shear `2(N − 1)` being the one place where an odd prime enters the certificate's coefficients. In the mixed-radix clocks of the menu (Goldilocks' `3, 5,
17, 257, 65537`) the same primes would also act as folds of their own towers; here they act only as constants. The prize is not proved.

## 135. The fold plane metric tensor, LS coupling, the oscillator ladder and the Laplace transform of the depth `[P]` / `[T]` / `[D]` harness `o026jy`

**The metric tensor** `[P]`/`[T]` (claim 1). The fold plane is the plane `(T, D)` of the certificate and anti-certificate (§55) with the norm form
`Q = T² − d·D²`, `d = ζ_{n/2}` the plane's `−1`. Its metric tensor is

`g = diag(1, −d) = diag(1, −1) − π_K · e_D ⊗ e_D`,  exactly, with `π_K = d − 1` of depth one `K`-digit (`4` ticks):

**Minkowski plus a one-digit perturbation.** `det g = −d` is a unit. The form is anisotropic (no isotropic vector in `K`, `d` not being a square), which is
the ultrametric Pythagoras of §55, `v(Q) = 2 min(v(T), v(D))` when the legs differ; Minkowski's null vectors `T = ±D` are pushed exactly one digit off null,
`v(Q(D, ±D)) = 4 + 2v(D)`: the light cone of the fold plane is destroyed by one digit, which is why the hypotenuse never has an accident. Modulo `π_K` the
form degenerates to the rank-one `(T + D)²` (in the residue field `F₂`, where `+1 = −1`, Minkowski's two null lines coincide): the Frobenius of §107, whose
higher digits are the even blocks `(0, a, a, b, b)`. The dihedral group of §96 acts by isometries except the diagonal flip, a similarity by `−d`. In the
polar form of §125 the metric on configurations is the pair of ultrametric trees (differences and sums, §§122, 133), the fold multiplying one by the
other. `[D]`

**LS coupling** `[T]` (claim 2) `[D]`. The two Pell sides, the `η` side and the quarter-turned `iξ` side, are the two components of the square's two-dimensional
representation (§96), the orbital and spin halves. The certificate is exactly their bilinear coupling, `G = q₂p₁ + p₂q₁ + 2(N − 1)q₁p₁`, the `L·S` term, and the
hypotenuse identity `N(Z) = T² − dD²` is `J² = L² + S² + 2L·S` with `T` the coupling and `D` the cross product. The fine-structure splitting of a committee
is the tier structure of §79: the "levels" `n + 4N + E` split by the coupling into the certificate's depth, and the parity law (odd multiplicity cannot
cancel, §58) is the statement that an odd-fold degenerate level does not split to zero.

**The oscillator ladder** `[T]` (claim 3). Over the full level-`64` census (`1,464,320` certificates) the unit part `u = excess − skeleton` is `0` on `1,341,440`
and otherwise takes the values

`4, 12, 20, 28, 36, 52, 60, 68 = 8(m + ½)`,   counts `61440, 38912, 12288, 9216, 512, 256, 128, 128`:

**the harmonic oscillator's spectrum with quantum `ħω = 8` ticks, one byte, and zero-point energy `4`, the half-byte marker of §113** (`v(G) ≡ 4 mod 8`).
The occupation is close to the fair-dart Boltzmann factor `½` per rung at the bottom (`0.63, 0.32`), i.e. the temperature at which one quantum halves the
weight, partition function `2`, and it is not thermal above: the rung `44` is empty and the cliff `36 → 52` is the cap of §104. The orbit class set occupies
`{4, 36, 52, 60, 68}` over its lifts. The ladder operators are the lifts (§119's chain, one byte per link); the fold is not a ladder operator, it is the
Frobenius, doubling the quantum number rather than adding one.

**The Laplace transform** `[T]` (claim 4). The partition function of the depth, `Z(s) = ⟨2^{−s·excess/8}⟩` over the census, is `0.4751, 0.6234, 1, 2.4633,
16.0448, 453.2` at `s = 1, ½, 0, −½, −1, −3/2`. A fair-dart tail, one bit per byte, has its Igusa pole at `s = −1`; the empirical `Z(−1) = 16.04` is finite
because the excess is capped at `112`: **the content bound is the convergence of the Laplace transform at the fair-dart pole.** The tail ratios
`P(excess ≥ e + 8)/P(excess ≥ e)` lie between `0.10` and `0.80`, averaging near `½` with the cliff at `72 → 80`. In the Igusa reading, `Z(s)` is the local zeta
function of the certificate over the admissible configuration space, and its poles are the rates of §98: the one at `−1` is chance, the deviations are
shape. The prize is not proved.

## 136. Synthesis: one mechanism for all accidents, in the fold plane and at every modulus; what is structural, what is configuration, and what is not proved `[D]` / `[T]` harness `o026jz`

**The question** (the user's): is there a complete general explanation of all accidents, using the fold plane and all mods; are they structural or
configurational; what is the common mechanism? **Answer:** there is one mechanism, it is both structural and configurational at different digits, and
it is complete as a description but not as a theorem: the bound on how deep the mechanism can go, lemmas (S) and (U) of §§120–124, is exhaustive at
level `64`, sampled at `128`, and unproved.

**The mechanism: a Frobenius coincidence of digit windows.** At every place the certificate is a sum of terms that are products of chord factors: the
committee expansion `G = Σ_S G₅(S)·w_S` (§79) with each five-point term exactly known (`v(G₅) = n + 20 + E`, a product of chords times a unit, §85), and
for the skeleton the weightless sum `S₁ = Σ_S Vand(η_S)` (§115). A sum of products of chords is deeper than its cheapest term only if the cheapest terms
cancel, and cancellation happens digit by digit:

- *first digit*: the residue field is `F₂`, every unit has the same first digit, so `c` cheapest terms cancel iff `c` is even, the tier law (§§58, 79);
- *higher digits*: a chord `η_i − η_j = (x_i − x_j)(1 − 1/(x_ix_j))` is a product of two cyclotomic factors, and a cyclotomic factor mod `2^j` is a Pascal
  entry read on `j` adjacent octaves of the exponents (Lucas, Davis–Webb, Granville; §129). So the `j`-th digit of a committee term is a function of the
  configuration's digits in windows of `j` octaves, and two committee terms agree to `j` digits exactly when their configurations' windows coincide, i.e.
  when the configuration has coincidences at those octaves: points equal, antipodal, or in one class mod `2^j`.

The depth of an accident is the number of digits through which this coincidence persists; the fold `k ↦ 2k` moves digit `j` to `2j` with a carry at exactly
one turn (§133), so the coincidence doubles under unfolding (§§103, 107) and is cut at the first octave with two disjoint antipodal pairs, where the sum is
exactly zero (§132). In the fold plane this is geometric: the certificate is the vector `(T, D)` in the plane with metric `diag(1, −1) − π_K e_D⊗e_D`
(§135), an accident is the vector hugging the `D`-axis, the depth is the dihedral invariant of its angle (§96), and the sine of the doubled angle carries one
turn plus the excess (§55).

**Structural or configurational: both, by digit.**

| piece | what decides it | nature |
|---|---|---|
| floor `n + 4N + E_min` | chord depths, five-point lemma | structural (algebra) |
| skeleton (cheapest-tier cancellation) | the class set's dyadic tree shape (§§94, 118), two trees (§122) | configurational but deterministic: a shape invariant, `3n/4 − 4` on the deepest seven-point family, `19n/16` for nine (§103) |
| content event (exact cancellation of parity polynomials) | `≥ 2` quarter-turn pairs and even count at the cheapest position (§§120, 122) | configurational, a tree condition |
| unit part `u` (lifts) | orientation parity of two quarter-turn pairs (peer §110); `0` iff skeleton byte-aligned, else `8(m + ½)` (§§113, 135) | the only chance-like piece, a dart on one line, bounded by one turn (§120) |
| odd accidents at split `p` | nothing: uniform residue, rate `1/p`, dihedral orbits of `8` (§128) | chance (fair darts) |
| odd accidents at `3` | the shear coefficient `2(N − 1) ≡ 0 mod 3` for `N ≡ 1 mod 3` (§134) | structural, through a constant of the formula |
| archimedean | the collapsed diagonal `Φ_N(ζ₈, …) = −2^{4N}c_N` (§126), the product formula (§100) | no accident: sizes spent on odd primes |

So the 2-adic accidents are *not* chance: the floor and the skeleton are read off the configuration's tree, and even the dart is an orientation bit. The
odd accidents *are* chance except where the formula's own constants carry an odd prime. The common thread at all places is the same: a sum of chord
products cancels when the digit windows of its terms coincide, and the digit windows are the configuration's residues modulo `2^j`, `p`, or `3`.

**What is not explained** `[D]`. Why the shape-determined cancellation of a seed stops at a fixed fraction of a turn ((S): `v(S₁) ≤ E_min + n` for seven
points, equality on three Galois classes at `64`, `16` to spare at `128`, a second-order cancellation in the chord deviations at the maximum, §124); why the
lift part is at most one turn ((U), the peer's tie chain, §§119, 121, 125); and nonvanishing uniformly in `N` (§126, Laurent made effective is not available).
The mechanism says *what* an accident is, a coincidence of windows, and *where* its depth comes from, the two trees; the bound would have to say that two
trees of `N` points on a `2^M`-clock cannot coincide across more than a turn of windows, and that is the statement the prize is about. The prize is not
proved.

## 137. The line in the tan–cot plot: the diagonal is the null line of the Pell form, the Pell norm of the Pell product is the fold, and the primes of Pell form `[P]` / `[T]` / `[D]` harness `o026ka`

**The user's intuition.** The accident zone of the glued plot sits along a line; is it a zeta-and-primes property, divisibility by a "cosmological prime of
Pell form" that we treat as infinity, and what is its trigonometry? **Answer.** Two lines appear in the plot: the hole/pole axis, where the accident zone
`{|tan θ| < 2^{−k}}` of §91 lives, and the diagonal `tan θ = ±1`, the glue line of §§96, 99. The diagonal is the Pell line: it is the null line of the Pell
form `2 − η²`, it folds to the hole, the certificate's archimedean maximum sits on it (§126), and its arithmetic is the arithmetic of `√2`. The
"cosmological prime" the Pell form meets is `2` itself, and the only other place is infinity. `[D]`

**The diagonal is the null line of the Pell form** `[P]` (claim 1). With `η = 2cos θ`,

`2 − η² = (√2 − η)(√2 + η) = −η_{2θ} = −2cos 2θ`:

the Pell form in `η` vanishes exactly where `η = ±√2`, i.e. `tan θ = ±1`, the diagonal, and equals minus the folded cosine, so **the diagonal is the preimage of
the hole under one fold** (`cos 2θ = 0`). Its trigonometry is the half-angle formula read backwards: `tan θ = ±1 ⟺ cos 2θ = 0`. On the clock `√2 = η_{n/4}`
exactly, with `v(η_{n/4}) = v(ξ_{n/4}) = n/2`: both legs of the diagonal point are half a turn deep and their ratio, the tangent, is a unit. The diagonal is the
fixed line of the inverse flip (§96), the AM–GM equality line of §99, and the only line of the dihedral square that the fold plane's metric does not
preserve (§135).

**The Pell norm of the Pell product is the fold** `[P]`/`[T]` (claim 2). The Pell product `P(√2) = ∏_k(√2 − η_k)` (peer §116, the collapsed certificate's
factor) has Pell norm

`P(√2)·P(−√2) = ∏_k (η_k² − 2) = ∏_k η_{2k}`,

the product of the folded cosines, exactly: each `η_{2k} = 2cos(2πk/n)` has depth exactly `4` (one `K`-digit, the "ASCII" of §107), so the Pell norm has depth
`4N` and absolute norm exactly `2^{4N}`, **with no odd part at all**. The Pell form `x² − 2y²` evaluated on the certificate's Pell coordinates meets one prime
only, `2`: that is the "cosmological prime of Pell form", and it is the clock's own prime, not a large one. The archimedean side of the same object is §126:
`|Φ_N|` is maximal where `P(√2) = 0`, all points on the diagonal.

**The subharmonic tangents are units** `[T]` (claim 3). At `θ = π/2^j` both legs have depth `n/2^{j−1}` and the tangent is a unit; `tan(π/8) = √2 − 1` is the Pell
unit (`x² − 2y² = −1`, norm `1` in the clock's field), `cot(π/8) = 1 + √2` the fundamental unit whose logarithm is `√2·L(1, χ₈)` (§93). So the accident zone
near the hole is cut, octave by octave, by unit tangents: archimedean they shrink like `2^{−j}` (one bit per octave), 2-adically they are all units. **The
line of the accident zone is archimedean-only**: the 2-adic side of the tan–cot plot is flat, as the windings were (§102), and the depth of an accident is
not where the point sits on the plot but how the digit windows of the configuration coincide (§136).

**The primes of Pell form and infinity** `[P]` (claim 4). An odd prime is of Pell form `x² − 2y²` iff `p ≡ ±1 mod 8` iff `√2 ∈ F_p` iff the diagonal line exists in
`F_p`; every prize prime (`≡ 1 mod 2^M`, `M ≥ 3`) is one, so the diagonal, the Pell unit and the collapsed maximum all reduce mod `p` (§128). The zeta function
behind the line is the Dedekind zeta of `Q(√2)`, `ζ(s)L(s, χ₈)`, whose value at `1` is the logarithm of `cot(π/8)` (§93): the line's "zeta property" is the
class number formula of the Pell field, and its "prime" is `2`, ramified in `Q(√2)` as in the whole tower. What is treated as infinity is the archimedean place,
where the certificate's size is the collapsed-diagonal value `2^{4N}c_N` and the product formula pays it out to the finite primes (§100). The prize is not
proved.

## 138. Do all accidents fall on the Pell line, and can the line be squeezed? No: the diagonal neither attracts nor repels accidents, they need a right angle, and in the fold plane they are a hypotenuse away from it `[T]` / `[P]` / `[D]` harness `o026kb`

**The question** (the user's, after §137): do all accidents fall on the diagonal, and can we squeeze that line? **No, twice**, and the reasons are
instructive. `[D]`

**On the clock, the diagonal neither attracts nor repels** `[T]` (claim 1). The angular distance of a class set's nearest point (lines mod `π/2`) to the
diagonal `θ = π/4` is a class-set function with five values: `0.049` radians (one clock step) for `8,008` of the `11,440` class sets, `0.147` for `2,640`, `0.245`
for `672`, `0.344` for `112`, `0.442` for `8`, mean `0.086`. The deep orbit of §110 (`16` class sets, all `1,024` configurations of excess `≥ 80`) has `8` class sets at
the minimum, `4` at `0.147`, `2` at `0.245`, `2` at `0.344`, mean `0.135`: half of the deepest configurations have a point one step from the diagonal, like
`70%` of everything, and the other half sit farther than chance. The diagonal does not locate the accidents. It is where the Pell product vanishes and the
certificate is archimedeanly largest (§126), a different thing.

**What the accidents do have is a right angle** `[T]` (claim 2). Every deep configuration contains a quarter-turn pair, two points on perpendicular
diameters, `1,024/1,024`; but so do `934` of `1,024` random ones. The right angle is **necessary and not sufficient**: it is the seed condition of §§108, 116,
120 (the fold of a quarter-turn pair is an antipodal pair, two of them an exact zero), and the diagonal enters only as the *bisector* of the right angle,
the axis of the reflection exchanging the pair's two lifts (§96). So the Pell line organises the accidents' symmetry, not their location.

**In the fold plane the accidents are as far from the diagonal as possible** `[P]`/`[T]` (claim 3). The certificate vector `(T, D)` has, whenever its legs differ in
depth, `v(T − D) = v(T + D) = min(v(T), v(D))`: its ultrametric distance to both Minkowski diagonals `T = ±D` is the shorter leg's depth, the hypotenuse depth
(§55). An accident (`v(T) > v(D)`) hugs the `D`-axis and sits a full hypotenuse away from the diagonal; the no-tie type (`v(D) > v(T)`, anti-certificate excess
`4` or `12` in the sample) hugs the `T`-axis, equally far. The metric `diag(1, −1) − π_K e_D⊗e_D` of §135 has its null directions one digit off the diagonals;
no vector of the plane approaches them. **The line cannot be squeezed onto the accidents.** What *is* squeezed is the excess: `skeleton′ ≤ excess ≤ odd-tier
gap` (§91), `v(S₁) ≤ E_min + n` (§124), the lift cube within a turn (§120).

**Reading** `[D]`. §137 identified the diagonal as the Pell line, the fold preimage of the hole; this section says what it is *not*: the locus of accidents.
The accidents live on the axes, the hole and the pole, where the tangent vanishes or blows up and the certificate is deep; the diagonal is where the two
charts glue and the certificate is loud. On the plot the two lines are a quarter turn apart; in the fold plane they are separated by the depth of the
hypotenuse, which never has an accident. The prize is not proved.

## 139. Accidents as bitstrings: the 16-bit necklace, rotation as the symmetry, the half-turn as the only periodicity, and the skeleton as a function of the dyadic profile and parity `[P]` / `[T]` / `[D]` harness `o026kc`

**The bitstring model** `[P]` (claim 1). Take the discrete logarithm base `5` of the chiral residues mod `64`: `k = 5^a`, `a ∈ Z/16`. A class set is a `16`-bit
word of weight `N`, and everything 2-adic becomes bit-distance arithmetic: the chiral Galois group is *rotation* of the word (`k ↦ 5k` is `a ↦ a + 1`); the pair
energy is `2^{v₂(k_i − k_j)} = 2^{2 + v₂(d)}` with `d` the necklace distance of the two bits (the lifting-the-exponent lemma, `v₂(5^d − 1) = 2 + v₂(d)`); a
quarter-turn pair `(k, k + 32)` is two *antipodal* bits, distance `8`; the fold merges antipodal positions and halves the necklace; the exact zero of §132 is
two antipodal bit-pairs both set. The deep orbit of §110 is the necklace

`1100101011001000`   (positions `0, 1, 4, 6, 8, 9, 12`),

one bit away from having period `8`, with three antipodal pairs: **the deepest accident is the most nearly periodic necklace** the weight allows (an odd
weight cannot have period `8`). In this model the dyadic tree of the configuration is the 2-adic structure of the bit positions, the lifts are a second
word of `N` orientation bits, and the whole census of §§98–120 is a function on words.

**Symmetry: rotation; periodicity: the half-turn only** `[T]` (claim 3). The depth is rotation-invariant (Galois). Its correlation with the necklace's
autocorrelation at shift `s` over all `11,440` class sets is `+0.577` at `s = 8` and below `0.09` in absolute value at `s = 1, …, 7`: the only periodicity the depth
sees is the antipodal one, the number of quarter-turn pairs. Shifts `4` and `12` (the pairs of energy `18`) and all odd shifts carry no signal. This is
§120's "deep iff `≥ 2` pairs" as a spectral statement: of the necklace's `8` autocorrelation coefficients, the depth reads one.

**The skeleton is a function of profile and parity** `[T]` (claim 2). Let the *dyadic profile* of a word be the counts of pairs at odd distance, at distance
`≡ 2 mod 4`, at `≡ 4 mod 8`, and at `8`. Over all `11,440` class sets there are `25` profiles, and the skeleton is constant on `22` of them (e.g. `(10, 4, 4, 3) ↦ 44`,
`(12, 5, 3, 1) ↦ 0`, `(6, 9, 4, 2) ↦ 36`). The three others are split exactly by **position parity**, which in the necklace is the class mod `8`: two antipodal
pairs at positions of equal parity give skeleton `16` (profile `(10, 6, 3, 2)`) or `36` (`(12, 6, 1, 2)`), of unequal parity `8` or `24`; with one antipodal pair
(`(12, 6, 2, 1)`) the parity split of the five single bits decides, `3 : 2` giving `8` and `4 : 1` giving `16`. So at level `64` **the skeleton is a function of the
dyadic profile and the parity pattern alone**, which is the explicit form of the peer's "skeleton is a function of the tree shape" (§94): profile = the tree's
branching counts, parity = its top level. The maximal excess over the lifts is determined by the profile in fewer cases (`(10, 4, 4, 3)` carries `56, 72, 112`;
`(10, 4, 5, 2)` carries `56, 64`), the lifts being the second word.

**Reading** `[D]`. In bitstrings the accident has one symmetry, rotation, and one period, the half-turn; its depth is a function of how the set bits are
distributed over the dyadic distance classes and the two parities. The seed lemmas of §§120–124 become statements about words: (S) says a weight-`7`
word's committee sum cancels by at most a turn minus twenty, (U) that the orientation word adds at most a turn, and §132's death clock says the word
dies at the first halving that creates two antipodal pairs. The necklace is the finite object the proof must handle; its length doubles with the level and
the dilation `k ↦ 2k − 1` is `a ↦ a` into the longer necklace with the bits spread (the digit `5^a ↦ 2·5^a − 1`), which is why the skeleton doubles (§107). The
prize is not proved.

## 140. The harmonic of a configuration and when subharmonics collide: the dyadic power spectrum of the necklace, the collision clock of folding, and death as the first double antipodal collision `[P]` / `[T]` / `[D]` harness `o026kd`

**The harmonic of a configuration** `[P]`/`[T]` (claim 1). In the necklace coordinates of §139 a configuration is a word on `Z/16`, and its harmonics are the
Fourier modes `r` of `Z/16`, which come in dyadic octaves: the half-turn mode `r = 8` (period `2`), the modes `4, 12` (period `4`), the four modes of period `8`,
the eight odd modes of period `16`, and the DC term `N²`. Define the **dyadic power spectrum** `P_t = Σ_{v₂(r) = t} |ŵ(r)|²`, `t = 0, …, 3`. By Wiener–Khinchin the
autocorrelation of the word at a shift is the Fourier transform of its power, and summing over the dyadic classes of shifts gives the dyadic profile of §139;
on all `11,440` class sets **the dyadic profile and the dyadic power spectrum determine each other** (`25` profiles, `25` spectra, a bijection). The skeleton is
therefore a function of the configuration's harmonic content by octave plus the parity pattern (§139), and the only octave it correlates with is the
half-turn mode. The deep orbit `(1, 5, 9, 17, 33, 37, 49)` has spectrum `(8, 20, 26, 9, 49)`: power `8` in the odd modes, `20` at period `8`, `26` at period `4`, `9` at
the half-turn, `49 = 7²` at DC; the generic word spreads its power over the fine modes, the deep one concentrates it in the coarse ones. This is the
"harmonic of a configuration": where on the dyadic ladder of periods its bits resonate.

**When subharmonics collide** `[P]`/`[T]` (claim 2). Folding is `k ↦ 2k` on the `2n`-clock. Two bits at necklace distance `d` with `v₂(d) = t` are points `k, k·5^d`,
and `5^d ≡ 1 mod 2^{t+2}` exactly (lifting the exponent), so they become **antipodal exactly after fold `4 − t`** and **coincident from fold `5 − t` on** (`300` class
sets, every pair). The subharmonic of period `2^{4−t}` in the necklace collides at fold `5 − t`: the half-turn pairs (`t = 3`) are antipodal at fold `1` and
coincide at fold `2`, the period-`4` pairs at folds `2, 3`, the period-`8` pairs at `3, 4`, the odd pairs at `4, 5`, where everything has collapsed onto the hole or
the diagonal (§126). So the dyadic profile `(c₀, c₁, c₂, c₃)` is the **collision clock** of the configuration: `c_{5−s}` pairs collide at fold `s`.

**Death is the first double antipodal collision** `[T]` (claim 3). The certificate's first exact zero along the fold chain (§132) is the first fold at which the
folded multiset contains two *disjoint* antipodal pairs, predicted from the multiset's antipodal matching and equal to the measured death fold on `200/200`
class sets: `c₃ ≥ 2` kills at fold `1` (the seeds), otherwise the first `s` with two disjoint pairs antipodal at `s`. A single antipodal collision never kills (§116:
one antipodal pair factors out a scalar), two do (`G₃ ≡ 0`), and coincident collisions (same slot) do not count (§126: coincidences are not zeros).

**Reading** `[D]`. The configuration's harmonic is its dyadic power spectrum; the subharmonics collide in order of period, finest last, one octave per fold;
the depth of the certificate reads one line of the spectrum, the half-turn, and the death of the certificate reads one event of the collision clock, the
first fold with two disjoint antipodal pairs. The prize's seeds are the words whose half-turn power is at least `2` pairs; their depth is the question. The
prize is not proved.

## 141. The depth as a periodic distribution: Fourier–Schwartz on the necklace, translation covariance of the certificate, and the Dirac comb of the excess `[T]` / `[P]` / `[D]` harness `o026ke`

**The user's remark**: the depth is periodic too, and periodic distributions have Fourier–Schwartz expansions with polynomially growing coefficients
whose transform is a Dirac comb. Both halves of that dictionary apply, and the second gives a new symmetry. `[D]`

**Fourier–Schwartz on the necklace** `[T]` (claim 1). The skeleton is a function on the `16`-bit words of §139 invariant under rotation, a periodic
distribution on `Z/16`. Its Walsh coefficients vanish at singletons (rotation invariance) and at pairs are dominated by the antipodal distance, `2.56`
against `−0.25` (odd distance), `−0.20` (`≡ 2 mod 4`), `+0.12` (`≡ 4 mod 8`), over all `11,440` words. But the whole degree-two, rotation-invariant part, the
least-squares fit on the eight autocorrelations, explains only `R² = 0.34` of the variance (rms residual `10` ticks): **the skeleton is a high-degree function
on the cube**, a distribution in the Schwartz sense, whose coefficients do not decay with the degree. That is why no linear tree statistic predicts it (peer
§94) and why §139 needed the parity pattern on top of the profile: the low harmonics carry the half-turn, the shape lives in the high ones.

**Translation covariance: the depth is constant under every chiral rotation of the polygon** `[T]` (claim 2). Rotate all points by a common chiral step `t ≡ 0 mod
4` (multiplication of the configuration by `ζ^t`). Then `G(ks + t)` is a root of unity times `G(ks)` to depth beyond `v(G) + 8` in `914` of `930` cases (`30`
configurations × `31` rotations, every multiple of `16` without exception), so the depth is invariant and the spectrum of `t ↦ v(G(ks + t))` is pure DC. The `16`
exceptions are one two-pair configuration at skeleton `44` whose excess drops `72 → 64` under every `t ≡ 4 mod 8`: an exact tie resolved one byte differently,
the rotation acting on the orientation parity of §110. For `t ≡ 2 mod 4` the image is anti-chiral (`k ≡ 3 mod 4`) and the depth is still preserved except at
the same tie; for odd `t` the points move to even residues and the depth changes. So besides the Galois rotation of the necklace (§139) the depth has a second,
*geometric* symmetry: the rotation group of the clock acts on certificates by roots of unity, up to ties. This is the periodicity the user named: the depth
is a periodic function of the polygon's position on the clock, with period one chiral step.

**The Dirac comb of the excess** `[P]` (claim 3). The excess takes values in `8Z` (the unit part in `8Z + 4` and `0`, §§113, 135), so the distribution of excess
over configurations is a Dirac comb on `8Z`, and its characteristic function `φ(θ) = ⟨e^{iθ·excess}⟩` is exactly `2π/8`-periodic. The comb and the periodic
transform are the two faces of the quantization: the Laplace transform of §135 is this `φ` on the imaginary axis, with the fair-dart pole at `s = −1`
becoming the comb's slow decay. The user's pasted dictionary (periodic distribution ↔ Dirac comb at integer frequencies weighted by the coefficients)
is exact here with the byte as the unit frequency.

**Reading** `[D]`. Three periodicities now sit side by side: the necklace rotation (Galois, §139), the clock rotation (geometric, this section, a root of
unity on the certificate), and the comb of the excess (quantization). None of them is the fold, which is self-similar rather than periodic (§132). The
skeleton's Fourier–Schwartz spectrum says the shape dependence is high-degree, so a proof of (S) must handle the whole word, not its low harmonics. The
prize is not proved.

## 142. Fourier series on the polygon: shift is modulation, the fold is aliasing, and the truncated trigonometric moment problem squeezes the skeleton from above `[P]` / `[T]` / `[D]` harness `o026kf`

**The dictionary** `[P]` (claims 1, 2). The polygon is a Dirac comb `Σ_k δ_{θ_k}` on the circle and its Fourier coefficients are the windings `p_m = Σ_k ζ^{mk}`
(§102). The classical rules then hold exactly in the fold plane:

- *shift in time ↔ modulation in frequency*: a common rotation of the polygon by `t` gives `p_m(ks + t) = ζ^{tm}·p_m(ks)`, hence `e_j(ks + t) = ζ^{tj}·e_j(ks)` for
  the Pell coordinates (Newton); this is the translation covariance of §141 at the level of the moments, and it says why the certificate, a polynomial in
  the `e_j`, is a root of unity times itself up to deeper terms;
- *decimation ↔ aliasing*: the fold is decimation by two in time, and `p_m(2k) = p_{2m}(k)` exactly: **the folded polygon keeps the even harmonics and
  discards the odd ones**, which are the carry of §133; the fold-zero of §132 is the vanishing of the certificate built from the even harmonics alone;
- *convolution*: the windings of a disjoint union add (the comb is linear), so the committee expansion of §79 is the expansion of the polygon's spectrum into
  the spectra of its five-point sub-polygons, and the spectral theorem reads the polygon as the spectrum of the unitary "multiply by `x`" on its atomic measure.

**The truncated trigonometric moment problem** `[P]`/`[T]` (claims 3, 4). Given the first `N` Fourier coefficients of a positive measure on the circle, the
Toeplitz matrix `T_{ij} = p_{i−j}` is positive semidefinite, and Carathéodory's theorem says an `N`-atom measure is exactly one whose Toeplitz matrix has rank
`N`: for our seven-point polygon `det T₈ = 0` identically (checked exactly), the Szegő polynomial `∏(z − x_k)` recovering the configuration from seven windings.
The `5 × 5` Toeplitz determinant is, by Cauchy–Binet,

`det T₅ = Σ_S Vand(x_S)·Vand(x_S^{−1}) = Σ_S |Vand(x_S)|²`,

a sum of absolute squares, **archimedeanly positive** (`0.234` at a test configuration: Weil positivity, §97). It is the honest moment determinant; the
certificate's Gram determinant `D₅` of §87 is the same construction with the quarter turn in place of complex conjugation, `Σ_S Vand(η_S)Vand(ξ_S) =
−Σ_S N_{L/K}(Vand(η_S))`, which is where positivity is lost. 2-adically the honest one is deep too, and in a controlled way: on `203` class sets (`200` random
and the three maximal) `v(det T₅) − 2E_min − 2·skeleton` is `0` on `182` and `8, 24, 40, 56, 72` on `21` deep shapes (skeleton `36` or `44`, the orbit of §110 at `+56`),
**never negative**. So

`skeleton ≤ ½·(v(det T₅) − 2E_min)`,  with equality generically:

the truncated moment problem's own determinant squeezes the quarter-turn skeleton from above, and the 2-adic failure of positivity in the moment problem is
at least the skeleton. The floor `2E_min` (no `+40`) is because `|Vand(x_S)|²` is built from the difference chords alone, without the ten sum factors that give
`Vand(η_S)` its twenty.

**Reading** `[D]`. In Fourier language the whole 2-adic story is: the polygon's spectrum is flat (§102), its moments determine it (Carathéodory), the fold
aliases its spectrum to the even harmonics, a rotation only modulates, and the accident is the 2-adic depth of the Toeplitz determinant of its first nine
coefficients, which archimedean positivity forbids and the fold plane permits. The seed lemma (S) is a bound on that depth; the honest moment determinant
bounds it from above, generically exactly, and by more on the deepest shapes. The prize is not proved.

## 143. The general trigonometric formula: every 2-adic accident is the depth of one signed sum of products of sines of half-differences and half-sums at dyadic angles `[P]` / `[D]` harness `o026kg`

**The user's conviction**: there should be a mathematical framework with one elegant general formula for all accidents, or a trigonometric definition.
**Assessment**: the definition exists and is exact; what does not exist is the evaluation of its depth in closed form, and that gap is the prize. `[D]`

**The formula** `[P]` (claims 1, 2). Let `x = ζ_{2n}` and `S₁ = Σ_S Vand(η_S)` be the committee sum whose depth is the skeleton (§§115, 118). Exactly, in `Z[ζ_{2n}]`,

`S₁ = Σ_{|S|=5} x^{−w_S} · ∏_{i<j∈S} (x^{k_i − k_j} − 1)(x^{k_i + k_j} − 1)`,   `w_S = Σ_{i<j∈S} k_i`,

and since `x^a − 1 = 2i·e^{iaθ/2}·sin(aθ/2)` at `x = e^{iθ}`, each committee term is a root of unity times a real product of sines,

`Vand(η_S) = phase_S · ∏_{i<j∈S} 4 sin(π(k_i − k_j)/2n) · sin(π(k_i + k_j)/2n)`,

the phase a root of unity making the term real. **The skeleton is the 2-adic depth, beyond its floor, of a signed sum of products of sines of
half-differences and half-sums at the dyadic angles `πk/n`.** The certificate itself adds the lifts (a second sign per point, §139) and the weights of the
committee expansion (§79); its depth is this sum's depth plus the unit part `u` of §113, so every 2-adic accident is read off this one trigonometric expression.

**What the formula gives for free** `[P]` (claim 3). The 2-adic depth of each sine factor is `v(x^a − 1) = 2^{v₂(a)}`, a power of two read off the argument, so the
depth of a committee term is `Σ_{pairs} [2^{v₂(d)} + 2^{v₂(s)}]` exactly and the floor of `S₁` is `20 + E_min`: the energy is the formula's leading order. The exact
zeros of the sum are the classical vanishing sums of `2`-power roots of unity, which for this sum are the configurations with two disjoint antipodal pairs
(§132): the trigonometric identities among sines at dyadic angles are known and few. The symmetries are the formula's: a common rotation multiplies each
term by a root of unity (§141), the Galois group permutes the angles (§139), the fold doubles every argument and squares every factor up to the carry (§133).

**The F₂ shadow** `[P]` (claim 4). Modulo `2`, with `t = x + 1`, every factor is `x^a − 1 = t^{2^v}·Γ_m(x)^{2^v}` for `a = 2^v·m`, `Γ_m = 1 + x + … + x^{m−1}` a unit: the
sum becomes an explicit sum of products of geometric-series polynomials over `F₂`, and the skeleton below one turn is the `t`-order of that sum minus the
floor, the Pascal digit windows of §§129, 136 made concrete. Beyond a turn the carries of the higher digits enter (§§118, 122).

**Why the formula is not yet a theorem** `[D]`. The depth of a signed sum of such products is a question of how well a non-identity among sines at dyadic
angles can be approximated 2-adically: a 2-adic Liouville-type statement for cyclotomic sums, the effective Leopoldt of §93. The general theory (Baker and
Yu for linear forms in `p`-adic logarithms) gives constants astronomically weaker than the one turn the data show (§§103, 122, 124), exactly as the
maximum-modulus bound of §126 gives `28n` where the truth is near `n`. So: there is one general trigonometric formula for all accidents; its floor, its exact
zeros, its symmetries and its F₂ shadow are elementary; its depth beyond the floor is the open lemma (S), and the depth of the lifts the open lemma (U). The
elegance the user expects is in the formula; the proof has to be in the digits. The prize is not proved.

## 144. The harmonic formula of depth, with the fold as time: a harmonic's depth is the reciprocal of its 2-adic size, the committee phases are trivial, and in the fold plane the excess is the fold-invariant part of the certificate's phase `[P]` / `[T]` / `[D]` harness `o026kh`

**The user's question**: a periodic, trigonometric, time-as-fold formula for the depth, possibly in the fold plane, and the role of phases. The answer has two
faces, one on the configuration side and one in the fold plane, and the phases behave oppositely on the two. `[D]`

**The depth of a harmonic** `[P]` (claim 1). With `x = ζ_{2n}` and `θ = π/n`, the `a`-th harmonic `x^a − 1 = 2i·e^{iaθ/2}·sin(aθ/2)` has

`v(x^a − 1) = 2^{v₂(a)} = 1/|a|₂`:

**the depth of a sine at a dyadic angle is the reciprocal of the 2-adic absolute value of its frequency.** Coarser harmonics are deeper, one doubling of depth per
rung of frequency; the fold doubles every frequency and so doubles every depth (§133), which is "time as fold": one rung of fold time is one factor of two in
depth. In the clock's own units: the harmonic of period `4n/a` has depth `2n/(odd part of its period)`.

**The configuration side: no phases** `[P]` (claim 2). Prosthaphaeresis, `2cos θ_i − 2cos θ_j = −4 sin((θ_i + θ_j)/2) sin((θ_i − θ_j)/2)`, makes every committee term
of §143 *exactly* a signed product of real sines, so the root-of-unity phases of §143 cancel identically (`phase_S = (i·i)^{10}·x^{−w_S}·x^{w_S} = 1`): the
committee sum is a signed sum of sine products with no phase, its floor is `Σ_{pairs}(1/|d|₂ + 1/|s|₂)` over the cheapest committee, and the skeleton is the
cancellation among real sine products. The Pell product is `P(√2) = ∏_k (−4) sin((π/4 + θ_k)/2) sin((π/4 − θ_k)/2)`, the sines of the half-angles from each point to
the diagonal, which is why it vanishes on the collapsed diagonal (§§126, 137).

**The fold-plane side: the depth is a phase** `[T]` (claim 3). The certificate is the vector `Z = T + ζ_n D` of the fold plane (§55), with `sin 2φ = 2TD/N(Z)` and

`v(sin 2φ) = n + excess`,

and the `2^j`-th harmonic of its rotation, `Z^{2^j} = par_j + ζ_n·perp_j`, has `v(perp_j) − v(par_j) = j·n + excess` for `j = 1, 2, 3` (`12` configurations; §75's law). So
in the fold plane the depth of the certificate *is* a phase: the 2-adic angle `Θ = log(ρ²)` of the doubled rotation (§75) sits one turn deep plus the excess, the
fold multiplies the angle by two and adds exactly one turn to its depth per rung, and **the excess is the fold-time-invariant part of the phase**, a constant of
motion: `excess = v(2^j-th harmonic) − j·n` for every `j`. The phase lives in the odd channel `ζ_n K` and its depth is measured from the turn `n = v(2)`, the `2` of
`sin 2φ`.

**How the two faces fit** `[D]`. On the configuration side the phases are gone and the depth is arithmetic: a sum of products of real sines whose individual
depths are `1/|a|₂` and whose cancellation is the skeleton. On the fold-plane side the depth *is* the phase of one vector, growing a turn per fold with the
excess as its invariant. The two are the same number because the certificate's vector is built from the committee sum (§§55, 115): `v(T) − v(D) = excess`
is the ultrametric angle of `(T, D)` and `v(S₁) − 20 − E_min` is the cancellation of the sines. The general formula the user asked for is therefore:

`excess = v(sin 2φ) − n = v(Σ_S ∏_{i<j∈S} (−4) sin(π(k_i + k_j)/2n) sin(π(k_i − k_j)/2n)) − 20 − E_min + u`,

with `u` the lift padding of §113. What is proved is every identity in it; what is open is the bound on the two cancellations. The prize is not proved.

## 145. The glue, and intuitions: one object in two charts, the fold as the clock, the excess as the action, and where a proof would have to look `[T]` / `[D]` / `[C]` harness `o026ki`

**The glue** `[T]` (claims 1, 2). The two faces of §144 are one number seen in two charts. On the configuration side the depth is the cancellation of the sine
sum, `v(S₁) = 20 + E_min + skeleton`; in the fold plane it is the phase of one vector, `v(sin 2φ) = n + excess`. They are joined exactly by

`v(G) − v(S₁) = n + 4(N − 5) + u`,

one turn (the `2` of `sin 2φ`, the carry of §133), four ticks per spectator (the "ASCII" weights, §107), and the lift padding `u` (§113), for five, seven and nine
points alike. The energy floor `n + 4N + E_min` and the Pell tie `w = v(q₁) + v(q̃₂)` are two zero points for the same depth, offset by a configuration-dependent
amount (`−20` to `+32` observed), and the identity above is what reconciles the committee chart with the phase chart. `[D]`

**Intuition 1: time domain and frequency domain.** The configuration is the time domain: a comb of angles, the certificate a signed sum of products of real
sines, every sine's depth the reciprocal of its frequency's 2-adic size (§144), the floor the energy, the accident a cancellation among sines. The fold plane is
the frequency domain: the certificate is one vector `(T, D)` in the plane with metric Minkowski-minus-a-digit (§135), its depth a phase, the accident the vector
hugging an axis. Shift is modulation, the fold is aliasing (§142), and the Toeplitz matrix of the polygon's first moments carries the same cancellation (§142):
the whole dictionary of Fourier analysis transfers, with the one change that positivity is lost because the plane's `−1` is `d`, one digit from `−1`.

**Intuition 2: the fold is the clock, and the excess is the action.** Each fold doubles every frequency on the time side and adds exactly one turn to the phase on
the frequency side (§§75, 144). Nothing else moves: the excess is the fold-time invariant, a constant of motion, and the content bound of the peer's §109 says it
is at most one extra turn above what the floor's turns dictate. Read as mechanics: the certificate is an oscillator whose phase advances a turn per tick of fold
time, whose levels are quantized in bytes with zero point half a byte (§135), and whose "action" is the excess. The seeds are the configurations whose next
tick lands on an exact zero (§132); their phase is where the invariant is tested.

**Intuition 3: an accident is a near-identity among sines at dyadic angles.** The exact identities are known and few: two disjoint antipodal pairs (§132), the
classical vanishing sums. Everything else is a *near*-identity, a signed sum of sine products agreeing with zero to some number of binary digits, and the depth
is that number. §136's mechanism says the digits agree exactly when the configuration's digit windows coincide across committees, and §139–140 say which
windows: the dyadic profile, the parity pattern, the half-turn harmonic. The question the prize asks is how long a near-identity can be sustained by a set of
`N` dyadic angles that is not an identity. The data say: through three quarters of the octaves for seven points (`3n/4 − 4`), more for nine (`19n/16`), plus at most
one turn from the orientation bits.

**Intuition 4: where the three quarters might come from** `[C]`. A seven-point word on the necklace has three antipodal pairs at most (§139, the deep orbit); each
pair is one coincidence of the half-turn window; the dilation shows the depth scales with the level, so the fraction `3/4` is a fraction of *octaves agreed*. A
guess with the right shape: a configuration of `N` points can make the digit windows of its committees agree through the octaves where it still has a free point to
play against the pairs, and with `N = 7` and three pairs there is one free point, which fails at one octave in four. Nine points with four pairs and one free point
give more. This is a conjecture about words, testable on the shape tables, not a theorem.

**Intuition 5: what a proof would have to be** `[D]`. Not an estimate from the general theory, which is weaker by orders of magnitude (§§126, 143), and not a
first-order expansion, which fails at the maximum (§124). It would have to be a statement about the Pascal digit windows of a weight-`N` word on a `2^M`-clock:
that the signed sum of the `C(N,5)` products of geometric-series units (§143's `F₂` shadow) and its carries cannot vanish through more than a fixed fraction of
the octaves unless the word is an identity. The right objects are the two trees (differences and sums) and the half-turn harmonic; the right tool is probably
the Carathéodory–Toeplitz structure of §142 made 2-adic, where positivity becomes the even-block decomposition of §107 and the depth of the second hyperbolic
plane is the quantity to bound. The prime `p` plays no part in this: it only truncates (§§100, 128).

**What is settled and what is not** `[D]`. Settled: the formula (§143), the floor, the exact zeros, the symmetries, the fold law, the quantization, the two
charts and their glue, the mechanism, and the census of all seven-point configurations at level `64` with the two lemmas (S), (U) exhaustive there and sampled at
`128`. Not settled: the two lemmas as theorems, uniformity in `N`, and nonvanishing beyond the census. The prize is not proved.

## 146. Handoff: the most promising directions, ranked, with first steps and the dead ends to avoid `[D]` (anchors re-checked by `o026jz`)

**State.** Framework §§96–145 (this session) and §§94–95, 105–112, 114, 116–117, 119, 121, 123, 125, 127, 130 (the peer, with §131 pending its level-128 census)
reduce the core (Core₂)/(Refl,4) to two lemmas about seeds plus uniformity in `N`: **(S)** `v(Σ_S Vand(η_S)) ≤ E_min + n` for seven points (skeleton `≤ n − 20`;
exhaustive at `64`, equality on three Galois classes; `16` to spare at `128`; `3n/4 − 4` along dilations; per `N`, `19n/16` for nine), and **(U)** the lifts add at most
`4 + n` (exhaustive at `64`, a quarter turn at `128`). Nonvanishing follows from any depth bound; uniformity in `N` is untouched.

**Directions, most promising first.**

1. **(S) as a 2-adic Carathéodory–Toeplitz theorem.** The honest moment determinant `det T₅ = Σ_S |Vand(x_S)|²` (§142) is archimedeanly positive and 2-adically
   at least as deep as twice the skeleton, with equality generically. Its 2-adic Jordan decomposition has paired invariant factors `(0, a, a, b, b)` (§107), `a` a
   pair-sum quantity and `b` the shape's hyperbolic plane. *First step*: tabulate `(a, b)` of `T₅` over the `25` profiles at `64` and the `207` shapes at `128`, conjecture
   `b ≤ E_min + (n − 20)/…` in closed form, and prove it from the sum-of-squares structure `q(v) ≡ L(v)² mod 2` on the kernel of `L`. This bounds the skeleton from
   above without touching the quarter turn.
2. **The `F₂[t]` identity for content events, then the carry.** The committee sum mod `2` is an explicit signed sum of products of geometric-series units
   `Γ_m(x)^{2^v}` (§143). *First step*: prove that it vanishes identically iff the word has two antipodal bit-pairs with even count at the cheapest position and, for
   two pairs, equal parity (§§120, 122), by Lucas on the digit windows; then bound the carry `S₁/4 mod 2` through the Davis–Webb window rule (§129), where §122 found
   the maximal carry exactly `20` ticks below the cheapest parity polynomial. This is (S) at level `64` as a finite identity, and the dilation Frobenius carries it up.
3. **The dilation induction, made a theorem.** Skeleton`(2k − 1) = 2·skeleton(k) + {0, 4}` and `v(G_{2n}(2k − 1)) = 2v(G_n(k)) − 4N` (§§103, 107) are the Frobenius
   `t ↦ t²` on the parity polynomial plus the fixed four ticks per point. *First step*: prove them from §143's formula (every factor `x^a − 1 ↦ x^{2a} − 1` squares mod
   `2`, the `x^{−1}` per point is the `−4N`). With level invariance (§103) and the fold-death clock (§§132, 140) this reduces every level to seeds at birth (peer §108)
   and makes the shape tables at `64` and `128` the whole finite content.
4. **(U) through the orientation word.** The lift bits are a second word; the tie is the orientation parity of two same-class pairs (peer §110), the lift degrees double
   per layer (peer §111), the unit part is `0` on byte-aligned skeletons and `8(m + ½)` otherwise (§§113, 135), and the chain cancels by at most `n/2 − 8` per link
   (peer §§121, 125). *First step*: prove `u = 0` when the skeleton is `0 mod 8` from the parity law (the padding is forced only at a half-byte), then bound the chain to
   three links from the five-point odd-part lemma (peer §114). This is the peer's track; the census gives the exact targets (`u ≤ 68` at `64`, `≤ 36` at `128`).
5. **The closed form of the skeleton on words.** At `64` the skeleton is a function of the dyadic profile and parity pattern (§139), and the only harmonic it reads is
   the half-turn (§§139–141). *First step*: fit the same function on the peer's level-`128` tables, find the rule in terms of (pairs at each dyadic distance, parity split
   of the singles), and derive the `(N, n)` law of the maximum (`3n/4 − 4` at seven, `19n/16` at nine): the conjecture of §145, that the free points beyond the pairs
   decide how many octaves the near-identity survives, is testable there.
6. **The pair-sum normalisation by induction on `N`.** The visibility bound `v(G) ≤ n + P_all + 20` is exact at five points and has slack `≥ 66` at `64` (§104); removing one
   point removes `N − 1` pair energies. *First step*: the one-variable Hasse-jet form of the five-point lemma (peer §121 idea 5), aiming at a step that loses at
   most the removed point's chords. This is the only route in sight to uniformity in `N`.
7. **Nonvanishing and the prime: nothing to do separately.** Any depth bound gives `G ≠ 0`; the torsion-coset route is ineffective (§126); the prize prime only
   truncates and its accidents are fair darts in dihedral orbits of eight (§§128, 134). The counting half `ε*` is the peer's Boolean-function picture (§§109, 111).

**Dead ends, to save others the time.** Linear statistics of the tree (peer §94, §141: the skeleton is high-degree); first-order expansion in the chord deviations
(§124, fails at the maximum); two-committee or Galois-pair mechanisms (§104); archimedean or maximum-modulus bounds (§126, `28n`); effective Laurent (§126);
the diagonal as the locus of accidents (§138); periodicity of the depth along the fold (§132: geometric, not periodic); a direct bridge between the pair gradient
and the carry (§124 addendum).

**Where the finite objects are.** `experiments/o026il … o026ki` (this session) and `o026ij … o026jt` (peer); scratch censuses in the session scratchpad are regenerable
from the named scripts; the shape and lift tables at `64` are exhaustive, at `128` the peer's §131 will hold them. The prize is not proved.

## 147. The rotation pencil: along its rotation circle the certificate is a polynomial of degree N in t⁴; the turns are a Gauss norm, the position is where N rotation zeros sit, and the octagon is the only source of the deepest accidents at 64 `[P]` / `[T]` / `[D]` harness `o026kj`

**Intuition.** Turn the whole configuration rigidly by an angle `t`. The certificate becomes a trigonometric polynomial in `t`, and two
symmetries pin its shape: a quarter turn flips its sign, and no point winds more than a bounded number of times. So it is `t^{−2N}` times a
polynomial of degree `N` in `t⁴`, with **`N` rotation zeros**. In the `2`-adic metric the `N` zeros sit in a cluster next to the achiral base
configuration `y = ζ^{−1}x` (one step back, exponents `≡ 0 mod 4`), and the chiral configuration is one chiral step away from the cluster.
Each zero then contributes the same four ticks, and the overall size of the polynomial (its Gauss norm) carries the turns. **Depth = content
+ where the `N` zeros sit.** Accidents come in exactly two kinds:
- the whole pencil is small: the content excess, which is byte-aligned;
- a rotation zero moves: it wanders up to the configuration (the depth grows), or two zeros escape, one to `0` and one to `∞` (the depth
  drops by a byte).

The exact zeros of §132 are where the pencil vanishes identically, and seeds are its half-turn deformations. This is the peer's Weierstrass
reading of the dilation towers (§148) seen from the rotation side, with `t = 1 + T`. `[D]`

**The pencil** `[P]` (claim 1). For odd `N` the Pell coordinates `q₁, q₂` are *odd* functions of the alphabet: the element is `b + aJ`, and
`∏(J + v) = (−1)^N σ(b + aJ)` with `σ: J ↦ −J`. The quarter turn sends the cosine alphabet to `iξ` and the sine alphabet to `−η`, so
`G(ix) = −G(x)` and only total degrees `d ≡ 2 mod 4` occur. The formal degree of `G` in `x` is at most `2N + 2 ≡ 0 mod 4`, hence `|d| ≤ 2N` and

`G(x t) = t^{−2N} P_x(t⁴),   deg P_x ≤ N,   P_x(1) = G(x)`,

with the coefficients of `P_x` the homogeneous components of the universal polynomial at `x`. Checked exactly, by the DFT over all clock
rotations, for `N = 5, 7, 9` at level `32` and `N = 7` at `64`.

**Content and Weierstrass degree** `[P]` (claim 2). Let `μ = min_j v(c_j)` over the coefficients of the pencil, and let `P̄ ∈ F₂[s]` be the
residue of `P/π^μ`. Since `(1 + T)⁴ − 1 ≡ T⁴ mod π`, the series `g(T)` of the dilation tower has Weierstrass degree

`λ = 4·ord_{s=1} P̄ ≤ 4N`,

with equality iff `P̄ = (s + 1)^N`, whose coefficient patterns are `110011` (`N = 5`), `11111111` (`N = 7`) and `1100000011` (`N = 9`). This proves
the bound `λ ≤ 4N` behind the peer's `λ = 4N` (§148) and reduces equality to a residue statement. The content is a **Gauss norm**:
`μ = v(G(ωx))` for any odd-order root of unity `ω` with `P̄(ω⁴) ≠ 0`, for instance a primitive cube root when `P̄ = (s+1)^N`. So the turns part
of the depth is the certificate at an odd-order twist, where the residue field is `F₄` and `η ≡ 1` is a unit. On generic configurations
`P̄ = (s + 1)^N` and `v(G) = μ + 4N` exactly (`N = 5, 7, 9`).

**The split at level 64** `[T]` (claim 3; scratch run `pencil64.py`, `1,100` seven-point configurations: all `715` Galois representatives at
lift `0`, plus `7` random lifts of each of the `55` octagon representatives). Write `excess = κ + ρ`, with `κ = μ − n − E_min` the content excess
and `ρ = v(G) − μ − 4N` the rotation-zero term.
- Only two residues occur: `(s + 1)⁷` on `984` configurations and `s(s + 1)⁵` on `116`, where one zero has escaped to `0` and one to `∞`.
- `κ` is a multiple of `8` and at most `56 = n − 8`. `κ − skeleton` is `0` exactly when the skeleton is `0 mod 8`, and `4` or `12` otherwise.
  So the content dominates the skeleton and rounds it up to a byte.
- `ρ = −8` exactly on the escaped residue. Otherwise `ρ ∈ {0, 8, 16, 24, 48}`, and `ρ > 0` needs an octagon, except on `8` two-pair
  configurations with `ρ = 8`.
- Hence the unit part of §113 splits as `u = (κ − skeleton) + ρ`. The alignment padding is content; the rest of the lift effect is a rotation
  zero approaching the configuration (`ρ = 48` on the §110 orbit at lift `98`, where the excess is `96`).

**The octagon and interlacing at level 64** `[T]` (claim 4; scratch run `oct64.py`: all `280` two-pair and `35` three-pair representatives ×
`128` lifts).
- Skeleton `44 = n − 20` and *any* lift dependence occur only on class sets that contain a full octagon `{c, c + 16, c + 32, c + 48}`.
- Without an octagon, every seed is lift-independent, with skeleton `≤ 36` and excess `≤ 48`.
- By the offset of the two quarter-turn pairs, the maximal skeleton is `24, 36, 44` for `v₂(offset) = 2, 3, 4`. The skeleton grows with how
  interlaced the two near-confluent samples are, with offset `n/4` (the octagon) worst, as the peer's Cheung–Marks reading of §149 predicts.

At level `128` the same signature appears: all `37` content-bound violators met in the first `400,000` class sets of a lift-`0` scan contain an
octagon `{c, c + 32, c + 64, c + 96}`, with skeleton `92 = 3n/4 − 4` and lemma (S) holding with `16` to spare (the full orbit census is §131).

**Seeds deform the zero pencil** `[P]` (claim 5).
- An antipodal pair `(x_a, −x_a)` puts the double root `s = −x_a^{−4}` into the pencil: the factor `(2 − η_a²)²` of §116, taken along the rotation.
- Two disjoint antipodal pairs make the pencil vanish identically (`G₃ = 0`).

A seed (two quarter-turn pairs) is a half-turn deformation of an identically-zero pencil. Its content excess measures how close the
deformation stays to zero, and its residue says whether two zeros escaped.

**The double expansion of a seed has a forced first-order tie** `[T]` (claim 6; scratch run `seedtaylor.py`, `16` seeds at `64`). Expand
around the double antipodal coset, with `x_{a′} = −x_a u` and `x_{b′} = −x_b w` (`u, w ∈ {±i}`), and

`G = (u − 1)h₁₀ + (w − 1)h₀₁ + O(2)`,   `h₁₀ = −(2 − η_b²)²·∂_u G₅(x_a, −x_a u, r)|_{u=1}`.

The two first-order terms always have equal depth, so the residue field `F₂` forces a tie. They cancel by `16`–`40` ticks on octagons and
`32`–`72` on the rest, and the second-order remainder leads in `10` of `16` seeds. The leading term of a seed is never first order, which
confirms the tie chain of §123. What is exact is one-sided: `h₀ = −(2 − η_a²)²G₅(b, b′, r)` has depth `8 + n + 20 + E(b, b′, r)` by the
five-point lemma.

**Two small additions** `[P]` / `[D]`.
- *A path form of the polygon area of §148.* By closure (`Σ_c 1/ω′_c = 0`), the sign-free Lévy area is
  `Σ_{a<b}(y_b − y_a)/(ω′_aω′_b) = 2Σ_b P_b·y_b/ω′_b + Σ_a y_a/ω′_a²`, with `P_b = Σ_{a<b} 1/ω′_a` the path's abscissae.
- *On the peer's `F₄` question (§149).* At the twist, every committee's leading residue is multiplied by the same factor, so the twist cannot
  break an `F₂` tie at leading order. Consistently, `κ` equals the skeleton on every byte-aligned class set. What the twist does buy is that
  `η` becomes a unit, which simplifies the Pell structure.

**What this gives for the proof** `[D]`.
- **(S) becomes a bound on a Gauss norm**: `κ ≤ n − 8` for the content of a degree-`N` pencil whose coefficients are the homogeneous components
  at the base configuration. This is the `μ`-type nonvanishing of §148, and Sinnott's independence of rational functions in `(1 + T)^c − 1` is
  the classical tool, here with `c = 4`.
- **(U) becomes root approximation**: `ρ > 0` needs a rotation zero closer to the configuration than one chiral step. The chiral rotations
  move the evaluation point among the `n/8` points `ζ_{n/2}^{1+4m}`, at mutual distance `≥ 16`, and the depth covariance of §141 (`[T]`, up to
  ties) forbids a single zero from favouring one of them by more than that distance. This is a handle on (U), not a proof.
- **The octagon is the whole problem at seven points**: it alone carries skeleton `n − 20`, lift dependence and positive `ρ` (all three up
  to `8` exceptions), and among two-pair seeds the depth increases with the interlacing.

The prize is not proved.

**Addendum (after §150)** `[T]`. The list `ρ ∈ {0, 8, 16, 24, 48}` above is what the `1,100` sampled configurations show, not a bound: the peer's
Lagrange inversion (§150) finds `ρ ∈ {32, 56, 64}` as well, from a conjugate pair of rotation zeros approaching together, with `ρ = 64 = n` on the
extremal `[1, 9, 17, 49, 69, 97, 101]`. The structural statements (two residues only, `κ ∈ 8Z`, `κ − skeleton ∈ {0, 4, 12}`, `ρ = −8` exactly on escape)
are unaffected.

**Addendum (the residue by the binary digits of N)** `[T]` (harness claim 7).
- Over `F₂`, `(s + 1)^N = ∏_{b ∈ bits(N)}(s^{2^b} + 1)` (Lucas). So the generic residue of the pencil is a product of Frobenius-iterated factors,
  one per binary digit of `N`.
- The escaped residue replaces exactly the `2¹`-digit factor `s² + 1` by `s`: `s(s⁴+1)(s+1) = 01100110` at `N = 7`, and
  `s(s⁸+1)(s+1) = 011000000110` at `N = 11`.
- On `40` random seeds per `N` at level `64` (random lifts), escapes occurred for `N = 7` (`4`) and `N = 11` (`1`), and never for `N = 5` or `N = 9`,
  whose binary expansions lack the `2¹` digit.
- So escapes need `N ≡ 3 mod 4`, and they lower the Weierstrass degree from `4N` to `4(N − 2)`.
- The peer proxigap-0f reads this through the restriction rule `s_δ(y₁, …, y_{N−2}, t, t) = s_δ(y₁, …, y_{N−2})` over `F₂`: the `N → N − 2` step is
  antipodal, and the `2¹` digit is the one a pair can toggle.

## 148. The heart of the problem across mathematics and physics: the committee sum as one Pfaffian and as the area of a closed polygon, the floor as a tropical q-binomial and a weighted dyadic spectrum, the three Nyquist bins, the dilation towers as Weierstrass preparation, and a literature map `[P]` / `[T]` / `[D]` / `[C]` harness `o026kk`

**Question.** Which theorems, lemmas, techniques and conjectures in mathematics and physics describe the heart of the problem, and how do the DFT, the modulus, the Nyquist bins and congruences enter? The heart is lemma (S): the sum of the twenty-one committee Vandermondes `S₁ = Σ_{|B|=5} Vand(η_B)` does not cancel more than `n − 20` beyond its floor `20 + E_min` (§§103–107, 146). This section adds two exact identities that make (S) one object for every `N`, a closed form of the floor, the Nyquist reading, a structural law of the dilation towers, and the map of what exists in the literature. The section and harness numbers were agreed with the peer, who holds §131 (level-128 census) and §147 (seed expansion).

**The committee sum is one Pfaffian, of size six for every `N`** `[P]` (de Bruijn 1955; Ishikawa–Wakayama minor summation, odd bordered case) / `[T]` (claim 2). With the points sorted, `A_{ij} = Σ_{c<c′}(y_c^i y_{c′}^j − y_c^j y_{c′}^i)` (the Lévy areas of the moment-curve path through the points, `0 ≤ i, j ≤ 4`) and `p_i = Σ_c y_c^i`,
`S₁ = Pf [[A, p], [−pᵀ, 0]]`, exactly, for `N = 5, …, 11`. `N` enters only through pair sums and power sums; the size of the object does not grow. Archimedean reading: with real sorted points every committee Vandermonde has the same sign, and `S₁` is the partition function of the β = 1 (orthogonal-ensemble) discrete log-gas on the `N` sites, whose Pfaffian form is exactly how Mehta and de Bruijn evaluate β = 1 integrals. The 2-adic question is the size of that partition function.

**And it is the area of a closed polygon** `[P]` / `[T]` (claim 1). With `ω = ∏(Y − y_c)` and `r = N − 5`, `S₁ = (−1)^r Vand(y_A)·Vol_r(γ)`, where `γ` is the path with steps `(−1)^c(1, y_c, …, y_c^{r−1})/ω′(y_c)` and `Vol_r` sums the `r × r` determinants of steps taken in order (by de Bruijn again, a Pfaffian of `γ`'s Lévy-area matrix, bordered when `r` is odd; claim 2). The derivation is one line: `Vand(y_B) = ±Vand(y_A)·Vand(y_{B^c})/∏_{c∈B^c} ω′(y_c)`. For seven points, `S₁` is `Vand` times the area of a heptagon whose edge `c` has slope `y_c` and length `1/ω′(y_c)`. Dropping the signs `(−1)^c` closes the path in every moment of degree `≤ N − 2` (Lagrange: `Σ_c y_c^j/ω′(y_c) = 0`).

**Lemma (S) cannot see signs** `[P]` (claim 3). Flipping the sign of one committee changes `S₁` by `2·Vand(η_B)`, of depth `≥ n + 20 + E_min`, strictly deeper than the bound `E_min + n` of (S). So (S) is a statement about the sign-free, closed Lagrange polygon. The ultrametric then forces the largest edges to tie: in a vanishing sum the maximum is attained at least twice, and with residue field `F₂` an even number of times, which is the parity law of the cheapest tier (§59). The largest edges belong to the tightest 2-adic cluster (smallest `ω′`). An accident is the polygon nearly folding flat along balanced big edges. That is structural (closure) and configurational (which cluster) at once (§136). The peer's octagon `{c, c + n/4, c + n/2, c + 3n/4}` (§147) is a full 2-adic 4-ball, a sub-polygon balanced at two scales, and the conjecture to test is: *only the sub-loop of a full ball cancels past one carry* `[C]`.

**The floor is classical: a tropical q-binomial and a weighted dyadic power spectrum** `[P]` / `[T]` (claims 4, 5a). Splitting the classes at the root of the dyadic tree (`1` vs `5 mod 8`), cross pairs have energy `4` and each half is a level-`n/2` configuration with doubled energies, so `E_min(A, r) = min_j [2E_min(A₀, j) + 2E_min(A₁, r − j) + 4j(r − j)]`, a min-plus q-binomial, equal to the brute force at `64` and `128`. On the necklace `Z/M` (`M = n/4`) the pair-energy kernel `w(d) = 2^{2+v₂(d)}` has DFT `ŵ(f) = 2M(v₂(f) − 1)` for `f ≠ 0` and `2M log₂M` at `f = 0`, so **`E(B) = |B|² log₂M + Σ_{f≠0}(v₂(f) − 1)|1̂_B(f)|²`**: odd bins weigh `−1`, the weight grows by one per octave, and the Nyquist bin `f = M/2` is the heaviest (`log₂M − 2`). The cheapest committees spread their spectrum onto odd bins; antipodal pairs load the Nyquist bin. The literature has all of this. Bhargava's `p`-orderings compute the minimal Vandermonde depth over `k`-subsets greedily (generalised factorials, *Amer. Math. Monthly* 107 (2000)); the committee Vandermondes are the maximal minors of an `N × 5` matrix, so their depths form a **valuated matroid** (Dress–Wenzel 1992), for which greedy is exact and the tropical Plücker relations say the minimum is attained twice; the floor is the ground state of a **2-adic log-Coulomb gas** on the `N` sites, whose partition functions are computed by recursions over balls (Webster, arXiv:2001.03892, 2110.07854; Zúñiga-Galindo et al., arXiv:2003.08532), and our recursion is its zero-temperature limit; an ultrametric kernel is diagonal in the Haar basis, the `p = 2` case of **Kozyrev's `p`-adic wavelets**, the eigenbasis of the Vladimirov operator (arXiv:math-ph/0012019). None of these sees the skeleton, because all of them work with absolute values.

**DFT, modulus, Nyquist bins and congruences** `[P]` / `[D]` (claims 5b–d). Three Nyquist bins, at three depths, organise everything that is not the floor:
- *the Nyquist bin of `Z/2n`*: `k ↦ k + n`, the point `x ↦ −x`, the lift flip `σ_{1+n}`, the deepest Galois element (it moves `ζ` by a full turn, `v(ζ^n − 1) = n`). These are the orientation bits; they act only on `u`, and lemma (U) lives at one turn;
- *the Nyquist bin of the classes*: for odd `k`, `k(1 + n/2) ≡ k + n/2 mod n`, and `5^{n/8} ≡ 1 + n/2 mod n`, so the necklace half-turn (the only harmonic the skeleton reads, §§139–141) is both the additive Nyquist shift and the deepest automorphism on classes, moving `ζ` by `n/2`;
- *the Nyquist digit of the carry*: `(1 + t)^n + 1 = tⁿ + 2E(t)` with `E(t) ≡ 1 + t^{n/2} mod 2` (Kummer), so every carry `2 = −tⁿ/E(t)` echoes half a turn later.

The modulus is aliasing: reduction mod `2^j` is the fold `f ↦ 2f`, which sends the Nyquist bin to DC. A congruence `k ≡ k′ mod 2^j` is membership in one 2-adic ball, i.e. one node of the tree of claim 4, so congruence classes and the tree are the same object. The exact zeros are pure Nyquist: minimal vanishing sums of `2^m`-th roots of unity are antipodal pairs (Rédei–de Bruijn–Schoenberg; Lam–Leung 2000), whence the death criterion of §132. Accidents are near-Nyquist: quarter-turn pairs become antipodal after one fold.

**The dilation towers obey a four-family law, read as Weierstrass preparation** `[T]` (claim 6) / `[D]`. Dilating `k ↦ 2k − 1` from `64` to `128` to `256` on `65` seven-point configurations, with `λ_j = 2v_j − v_{j+1} = 4N + (2sk_j − sk_{j+1}) + (2u_j − u_{j+1})`:
- byte-aligned skeletons (`55` cases) keep `u = 0`, double exactly and have `λ = 4N = 28` at both steps;
- the other ten have skeleton `36` or `44` (`44` only with an octagon), skeleton `↦ 2·skeleton + 4`, and `u ↦ 4, 2u − 4` or `2u + 4`, with `u = 4` absorbing;
- `λ₁ ∈ {20, 28}`, and `20` exactly on the family `u_j = 8·2^j − 4`;
- the only departures `λ₀ ≠ λ₁` (four cases) are collapses `u₀ > u₁ = 4` at the first dilation, with `λ₀ = 20 + 2u₀`.

*Reading.* The `j`-th dilate has points `ζ_{2n}^{k−1}·ζ_{2^{j+1}n}`: one fixed configuration rotated by the deep root. So `G_j = g(π_j)` for the single power series `g(T) = Φ_N(ζ_{2n}^{k_i−1}(1 + T))` over `O_n`, evaluated at the uniformisers `π_j = ζ_{2^{j+1}n} − 1` of the tower. Weierstrass preparation `g = ϖ^μ P U` predicts `v_j = 2^j μ + λ` once `π_j` lies below the roots of `P`, the classical Iwasawa shape (depth = `μ` turns + `λ` ticks). In this reading the skeleton is the `μ` part, `λ` counts the roots in the disc (`4N` generically), and a birth collapse of `u` is `π₀` sitting close to a root of `g`: **lemma (U) is root approximation at birth, lemma (S) is a bound on `μ`** `[D]`. Proving `λ = 4N` from the diagonal and the Newton polygon of `g` is the next theorem on this track (§146 item 3).

**Literature map: what describes the heart, and in which direction** `[D]`.
- *Nonvanishing mod `p` of Galois-orbit sums in the cyclotomic tower* is exactly the shape of (S), and the only general technique for it is the proof of **`μ = 0`** (Ferrero–Washington 1979; Sinnott, *Invent. Math.* 75 (1984), whose lemma says rational functions in `(1 + T)^c − 1` are independent mod `p`). It is an upper-bound (non-cancellation) technique, the direction (S) needs, and has not yet been tried here.
- **Tate–Voloch** (*IMRN* 1996): a linear form in roots of unity is zero or `p`-adically bounded away from zero, uniformly; proved for tori, the constant ineffective and unknown (Voloch 1999: "little information about the value of c"); Scanlon for semi-abelian varieties; Serban (arXiv:1607.01428) for formal tori and Lubin–Tate groups at `p`-power torsion. (Core₂) is a uniform effective Tate–Voloch bound for the family of certificate hypersurfaces at 2-power torsion; the corpus records this frame and that the qualitative theorem does not give it.
- **Lang's argument** (Ihara–Serre–Tate): a torsion point is moved by Galois as by a power map. The two deepest elements `σ_{1+n}` (lift flip) and `σ_{1+n/2}` (half-turn) are the ones the depth reads (above). **Coleman**, *Ramified torsion points on curves* (Duke 1987), controls deeply ramified torsion through `p`-adic integration; it is the nearest published use of ramification as the mechanism.
- **The sign problem** (Troyer–Wiese, arXiv:cond-mat/0408370): cancellation in signed sums admits no generic bound unless P = NP, so (S) must use structure (ultrametric, Galois, closure), never only sizes.
- *Already in the corpus, do not redo*: Stickelberger / Gross–Koblitz / Ax–Katz give lower bounds only (Aubry–Langevin); effective Manin–Mumford (Martinez) is too weak by a doubly exponential margin; Kliuchnikov–Maslov–Mosca Lemma 5 is the one two-sided valuation bound for sums found (in `Z[ζ₈]`); Coven–Meyerowitz / Newman for tiling masks; Conway–Jones, Poonen–Rubinstein and Myerson for archimedean trigonometric identities and small sums.
- *Physics analogues*: the β = 1 log-gas and Pfaffian point processes (identity above); 2-adic log-Coulomb gases (floor); Kozyrev wavelets, hierarchical (Dyson / Vladimirov) models (tree recursion); the fermion sign problem (skeleton); quantum-Hall clustering and squeezing (Bernevig–Haldane; the Feigin–Jimbo–Miwa–Mukhin wheel condition) as a loose analogue of vanishing at two coincident antipodal pairs, recorded but not connected.

**What this changes.** (S) is now a statement about one fixed-size Pfaffian of pair sums, equivalently about the area swept by a sign-free closed ultrametric polygon. The floor is classical and its spectral form is exact. The skeleton is a 2-adic sign problem localised at the full balls (the octagon at seven points). The dilation towers split the depth into a `μ` part (skeleton) and root approximation at birth (`u`), the shape for which Weierstrass preparation and the `μ = 0` technique are the tools. The prize is not proved.

## 149. The sampling theorems on the polygon: Nyquist–Shannon, Logan's zero crossings, Balian–Low, Cheung–Marks, Shannon–Hartley, the Nyquist ISI criterion and the root-raised-cosine split, read 2-adically `[P]` / `[T]` / `[D]` / `[C]` harness `o026kl`

**Question.** Do the classical sampling theorems describe the heart of the problem? The chiral grid is critically sampled (`n/2` points for `n/2` bins, §§23, 89), so a sampling reading is natural. Each theorem has a precise 2-adic counterpart. Several of them are exact; one is a test the peer's tables can settle.

**Nyquist–Shannon** `[P]` (§§23, 142). The fold is decimation and reduction mod `2^j` is aliasing (`p_m(2k) = p_{2m}(k)`); the Nyquist frequency halves per tick. Reconstruction from the `N` node values is Lagrange interpolation, whose basis `ℓ_c = ω/((Y − y_c)ω′(y_c))` is the discrete sinc of the nodes. On the full grid of `2n`-th roots it is exactly the Dirichlet kernel. Its stability at node `c` is `|1/ω′(y_c)|₂`, the length of edge `c` of the polygon of §148.

**Logan (zero crossings of sub-octave signals)** `[P]` / `[T]` (claims 1, 2) / `[D]`. Logan (1977): a band-pass signal of bandwidth under one octave that shares no zeros with its Hilbert transform is determined, up to a constant, by its zero crossings.
- *The band.* Chirality `k ≡ 1 mod 4` puts every frequency in the 2-adic ball `1 + 4Z₂`, of radius `1/4` against `|1|₂ = 1`, a sub-octave band with two octaves of margin `[D]`.
- *The Hilbert pair degenerates below one turn* `[P]`. For a chiral point, `η = x + 1/x` (signal) and `ξ = x − 1/x` (quadrature) both have depth `2` and `η − ξ = 2/x` has depth exactly `n`. In characteristic `2` the Hilbert transform is the identity, and the two separate exactly at the turn. This is why every phase quantity is measured from `n` (`v(sin 2φ) = n + excess`, §144).
- *Logan's hypothesis at the certificate level* `[T]`. The legs satisfy `T² − dD² = N(q₁)N(q₂)` exactly (§§47, 49). On `40` random seven-point configurations at level `64` they never tie: `v(T) − v(D) ≡ 4 mod 8`, and the shallower leg has exactly half the norm depth. So one leg carries the envelope (exact, known) and the other the phase, consistent with the dichotomy proved in §65. The accident regime is `v(T) > v(D)` (`33/40`): the zero crossings of the certificate are where the anti-certificate carries the envelope. Logan says the zero crossings determine the signal; the core says they cannot be too deep. The two statements are complementary, and the 2-adic one is the open one.

**Balian–Low, uncertainty, and where accidents live** `[P]` (claim 4) / `[D]`. Balian–Low: at critical density, a Gabor orthonormal basis forces the window to be badly localised in time or in frequency. In `Q₂` there is no such obstruction: the indicator of a ball is its own Fourier transform, and the Haar–Kozyrev wavelets are localised in both. That is why the floor is an exact Haar spectrum (§148). In `Z/n` the Donoho–Stark bound `|supp f|·|supp f̂| ≥ n` is attained exactly on cosets of subgroups, which among chiral classes are the full 2-adic balls: the quarter-turn pairs `{c, c + n/2}` (order 2) and the octagons `{c + jn/4}` (order 4). These are where the accidents live. Content events need two quarter-turn pairs (§§120, 122). The skeleton maximum `n − 20` and every lift-dependent excess at `64` need an octagon, and at `128` every content-bound violator contains one (peer, §§131, 147). At prime order, Tao's `|supp f| + |supp f̂| ≥ p + 1` is Chebotarev's theorem that no DFT minor vanishes (§§14, 17). At 2-power order the coset-extremal sets are exactly where the certificate gets deep.

**Cheung–Marks** `[D]` / `[C]`. Cheung and Marks (1985): a sampling expansion is ill-posed (bounded noise in the samples gives unbounded error variance) when the interpolation function is not square-integrable. Their example: sampling a signal and its derivative at half the Nyquist rate is well-posed when the two samples are taken simultaneously, and ill-posed when they are interlaced. In the 2-adic picture:
- the interpolation functions are the Lagrange polynomials, of size `1/ω′(η_c)`;
- a quarter-turn pair (`v(η_c − η_{c+n/2}) = n/2 + 2`) is a near-confluent (value, derivative) sample;
- **an octagon is two such pairs interlaced at half their spacing**, Cheung–Marks' ill-posed arrangement.

Prediction `[C]`, testable on the peer's tables: two quarter-turn pairs offset by `n/4` (interlaced, the octagon) are worse posed than pairs at any other offset, and the excess of a seed is controlled by its most interlaced full ball.

**The Nyquist ISI criterion: the 2-adic eye** `[P]` (claim 3) / `[T]` (claim 3b). Zero ISI means `h(kT) = δ_k`, equivalently the folded replicas of the spectrum sum to a constant. 2-adically, take the cheapest committee tier as the main cursor and the other committees as ISI. Deeper cursors can never reach the floor (ultrametric), and every cheapest term is `t^{floor}` times a unit `≡ 1 mod t`, so the tier sums to its multiplicity mod `t`. Hence **skeleton = 0 iff the cheapest tier has odd multiplicity** (the folded spectrum evaluated in the residue field `F₂`). An even main cursor closes the eye; the skeleton is the closure, and lemma (S) says the 2-adic eye closes at most `n − 20`. Exhaustively at `64` (the `715` Galois orbits of the `11 440` class sets):
- the first tier with odd multiplicity (the first odd cursor) always exists;
- the skeleton equals its distance from the floor on `10 064` class sets, is smaller on `1 120`, and exceeds it by exactly `4` on `256` (two tiers tying);
- but that distance reaches `96 > n − 20 = 44` on `1 088` class sets, where the skeleton stays small.

So the zero-ISI picture bounds the skeleton by an energy-only quantity except at ties, and that quantity is not enough: where it is large, the carry of §122 does the work. In the rotation variable the peer finds the same criterion one level up (§147, pending). The generic certificate has residue polynomial `(s + 1)^N` in `s = t⁴`, all components present at the content depth: a flat folded spectrum. The `λ = 20` family of §148 is a spectrum with two holes, `s(s + 1)⁵`.

**Raised cosine and the root split** `[P]` / `[D]`. A raised-cosine pulse is Nyquist because its roll-off is odd about the Nyquist frequency (`cos² + sin² = 1`), and the root-raised-cosine splits it between two matched filters. Here the certificate is the even channel of `Z = q₂·σ(q₁)` (§25), the output of the matched pair sampled at the decision instant. The full pulse is exact: `N(Z) = N(q₁)N(q₂)`, and the Pell product's norm is exactly `2^{4N}` (§137), the power-complementary (paraunitary) condition `|H(z)|² + |H(−z)|² = const` of a two-channel filter bank with the polyphase split `f = f_e(x²) + x f_o(x²)` (§18). The 2-adic roll-off has a gap: a norm-one rotation has sine depth `n − 4` or above `n`, never in between (§91). Each root carries ISI (accidents) while the matched product carries none.

**Shannon–Hartley** `[D]`. `C = B log₂(1 + S/N)`. With `B = n/2` bins and, at the prize prime, a per-bin resolution of `log₂ p` bits (accidents are fair darts at rate `1/p`, §128), the certificate channel carries `(n/2) log₂ p` bits. The counting half of the prize (configurations × accident rate below one) is a capacity-type budget. The prize itself asks for proximity gaps up to the list-decoding capacity `1 − ρ` of Reed–Solomon codes, the coding-theoretic Shannon limit.

**Synthesis** `[D]`. The prize is a critically sampled reconstruction problem read 2-adically.
- The floor is the perfectly localised Haar spectrum (no Balian–Low).
- The envelope is exact (the norm, Logan's no-common-zero hypothesis holding at the legs).
- Accidents are ISI among tied cursors and close the eye only through even main cursors.
- The ill-posed nodes are the interlaced confluent pairs, i.e. the full balls (Cheung–Marks, Donoho–Stark).
- The counting is a capacity budget.

What remains open is the size of the eye closure: (S) and (U) as before, now localised at the octagons. The prize is not proved.

## 150. Lagrange on the rotation pencil: interpolation across the chiral translates gives a fair share, inversion at the configuration gives the anatomy of the rotation zeros, and lemma (U) becomes a bound on how close a rotation zero can come `[P]` / `[T]` / `[C]` harness `o026km`

**Lagrange is already everywhere here** `[D]`. The interpolation basis is the discrete sinc of the nodes (§149), and the committee sum is the area of the closed Lagrange polygon (§148). Lagrange's identity is the Pythagoras of the fold plane (§47); the homogeneous components of the rotation pencil are Lagrange resolvents for the rotation group (§147); Lagrange's theorem on cosets is why the full balls are the Donoho–Stark-extremal sets (§149); Lagrange solved Pell's equation, whose coordinates carry the certificate (§25). This section uses the two working tools, **interpolation** and **inversion**, on the peer's rotation pencil `G(yt) = t^{−2N}P_y(t⁴)` (§147). The configuration is the evaluation at `s₀ = ζ_{n/2}`, its chiral translates `k ↦ k + 4m` are the evaluations at `s_m = ζ_{n/2}^{1+4m}`, `μ` is the content and `ρ = v(G) − μ − 4N` the rotation-zero term.

**The pencil lives two levels down** `[P]` / `[T]` (claim 1). The coefficients `c_d` are homogeneous components of a polynomial over `Z[i]` evaluated at `y ∈ μ_{n/2}^N`, so they lie in `Z₂[ζ_{n/2}] = O_{n/4}`, as does `s₀`. So **`G = P_y(ζ_{n/2})` with `P_y` a polynomial of degree `≤ N` over the level-`n/4` ring**, evaluated at a point of that same ring. All depths of coefficients are multiples of the level-`n/4` tick (`4`), checked at `64` and `128`. Consequence: Galois conjugates of a rotation zero over `K_{n/4}` are equally close to `s₀`, so approaching zeros come in conjugate families of equal closeness.

**Inversion: the anatomy of the rotation zeros** `[P]` / `[T]` (claim 2). The Newton polygon of `P_y(s₀ + w)` gives the closeness `c_i = v(ρ_i − s₀)` of each of the `N` rotation zeros, and `v(G) = v(lead) + Σ_i c_i` exactly. On `33` configurations at level `64` (the §110 orbit base, `12` random lifts of it, the extremal `[1, 9, 17, 49, 69, 97, 101]`, and `19` random):
- **generic** (`19`): all seven zeros at closeness `4`, a straight polygon, `λ = 4N`, `ρ = 0`;
- **escaped** (`9`): one zero at closeness `0` (escaped to `0`) and one at `−8` or `−24` (escaped to `∞`), `ρ = −8`, the residue `s(s + 1)⁵` of §147;
- **approaching** (`5`, all with an octagon): **a pair of zeros at equal closeness** `c ∈ {20, 28, 32, 36, 36}`, with `ρ = 2(c − 4) ∈ {32, 48, 56, 64, 64}`.

The largest closeness is `36 = n/2 + 4`, so `ρ ≤ 64 = n`: **lemma (U)'s equality case (§113) is a conjugate pair of rotation zeros at distance `π_{n/4}√2` from the configuration** (`v(√2) = n/2`, `v(π_{n/4}) = 4`). At `64` the approach is quadratic: the linear coefficient of `P_y(s₀ + w)` lies above the hull, so the configuration sits near a stationary point of the pencil, a configuration that rotation barely moves. At `128` (the content-bound violator `(1, 5, 13, 17, 33, 65, 97)` and lifts) the approach is unpaired, closeness `(40, 8)`, `ρ = 40`; two lifts are escaped; and the dilated extremal is generic, as §148's tower predicted. This adds `ρ ∈ {32, 56, 64}` to the values §147 met on its lift sample; the maximum `ρ = n` is attained.

**What the translates see** `[P]` / `[T]` (claim 3). The translate `s_m` is at distance `16·2^{v₂(m)}` from `s₀`, so a zero at closeness `c_i` contributes `min(c_i, 16·2^{v₂(m)}) − 4` to `ρ` at `s_m`. Zeros closer than `16` are seen only by the configuration's own 2-adic sub-ball of translates. Translation covariance (§141) therefore holds automatically to depth `16`, and its exceptions are zeros inside the sub-ball. The predicted profile over all `n/8` translates is exact on `32` of the `33` configurations; the remaining one has a closeness equal to a translate distance, an ultrametric tie. For the extremal, `ρ = (64, 24, 56, 24, 64, 24, 56, 24)` over the eight translates: two zeros at `36`, seen as `12 + 12` at distance `16`, `28 + 28` at `32`, and in full beyond.

**Interpolation: a fair share** `[P]` (claim 4). For `N + 1` nodes `s_j` with `δ_j = Σ_{i≠j} v(s_j − s_i)` and any `z` with residue `≠ 1` (where `v(P(z)) = μ`, §147), Lagrange's formula `P(z) = Σ_j P(s_j)∏_{i≠j}(z − s_i)/(s_j − s_i)` gives `min_j(v(P(s_j)) − δ_j) ≤ μ`. So **among any `N + 1` consecutive chiral translates at least one has `ρ ≤ δ − 4N`**, with `δ = 16a·2^{a−1}` for `N + 1 = 2^a` nodes (`192`, so `ρ ≤ 164` for `N = 7`). The bound is independent of `n`, and it holds unconditionally: accidents cannot be deep at all translates at once. On the `33` configurations the least `ρ` over the translates is at most `24`. What Lagrange cannot do alone is pin the configuration itself, because a zero inside its sub-ball is invisible to the other translates (claim 3).

**Lemma (U) as a closeness bound** `[C]`. With §147's split `u = (κ − skeleton) + ρ` and `ρ = Σ_i (c_i − 4)`, lemma (U) asks that the rotation zeros approach the configuration by at most one turn in total: `Σ_i (c_i − 4)_+ ≤ n` (up to the padding), with equality at a conjugate pair at `π_{n/4}√2`. A route to a proof: an antipodal pair puts the double root `s = −x_a^{−4}` into the pencil (§147 claim 5); a quarter-turn pair deforms it by `i − 1` (depth `n/2`). The double root then splits into a conjugate pair at distance about the square root of the deformation, which gives a closeness of order `n/2` above the position of `−x_a^{−4}` relative to `s₀`. Both are explicit in `k_a`, so the bound would follow from where the double root sits and how far one quarter-turn deformation can split it. The prize is not proved.

## 151. The fold polar: the fold is the parent map of the rotation tree, it acts on the rotation pencil as Graeffe root-squaring, and the reduced certificate squares in 2-adic polar form, `H(x²) = ωH(x)²` to many digits `[P]` / `[T]` / `[D]` harness `o026kn`

**Intuition.** Squaring a complex number squares its modulus and doubles its angle. The fold squares every point of the configuration. On
the rotation circle of §147, that sends the rotation `t` to `t²`, so the pencil variable `s = t⁴` goes to `u = s²`. In the `2`-adic metric the
rotations form a binary tree: the configuration is the node `s = 1`, and its eighth-turn rotation `ζ₈x` is the node `s = −1`. These two are
siblings at distance `n`, one turn. The fold is the **parent map**: it identifies the two siblings. What it does to the certificate is what
squaring does to a complex number:
- the folded pencil is the *norm* of the pencil over the sibling pair, `P(s)P(−s)` (Graeffe root-squaring);
- the folded certificate is, to many digits, the square of the certificate divided by `2`.

So the fold polar is literally `z ↦ z²` in `2`-adic polar form: the modulus squares, the unit part squares, and every relative quantity is
invariant. The excess, the content, the residue and the closeness of the rotation zeros are all invariant. The one exception is a seed,
where squaring lands on the zero locus. `[D]`

**The geometry: the rotation tree** `[P]` (claim 1).
- Rotating `x` by `a` clock steps is the node `s = ζ^{4a}`, at distance `v(ζ^{4a} − 1) = 4·2^{v₂(a)}` from the configuration. The chiral
  translates sit at `16·2^{v₂(a/4)}`, the anti-chiral (mirror) rotations at `8`, the rotations by an odd number of steps (even
  exponents) at `4`, and the eighth turn `a = n/4` at `n`.
- The rotation zeros sit in this tree at the closenesses `c_i` of §150, and the depth at any node is the content plus their potential, by
  §150's profile formula.
- The fold `t ↦ t²` maps the tree to its parent tree (`s ↦ s²`) and doubles every distance below one turn:
  `v(s² − 1) = v(s − 1) + v(s + 1) = 2v(s − 1)` for `v(s − 1) < n`. In the folded level's own units (half the valuation) every distance
  below a turn is preserved. Distances of a turn or more are where the siblings `±s` are told apart.

**The DFT reading: one butterfly and a norm** `[P]` (claim 2).
- Split the pencil by parity of its coefficients, `P(s) = E(s²) + sO(s²)`: this is the decimation of one radix-2 butterfly. Then
  `Q(u) = P(s)P(−s) = E(u)² − uO(u)²` is the hyperbolic norm of the (even, odd) pair in the metric `diag(1, −u)`, the fold-plane metric of
  §135 with the pencil variable as its digit.
- Gauss's lemma gives `content(Q) = 2μ` exactly, because the residue `P̄(s)P̄(−s) = P̄(s)²` is not zero.
- Frobenius in `F₂[s]` gives `P̄(s)² = P̄(s²)`, so **the residue polynomial of `Q` is `P̄` itself**: `(s+1)^N` stays `(u+1)^N`, and the escape
  residue `s(s+1)⁵` stays `u(u+1)⁵`.

**The fold is Graeffe on the pencil** `[T]` (claim 3).
- `2P_fold(u) = ωQ(u)` to leading order, coefficient by coefficient, with `ω` a fourth root of unity (`±1` on the level-`64` rows, `±i` at
  `128`).
- All `N + 1` coefficients have the same depth on both sides, and the defect is `48`, `56` (level `64`) and `96` (level `128`) ticks deeper
  on the named configurations.
- At a seed `P_fold ≡ 0` while `Q` has content `2μ`: the defect is the whole main term.

A caution on what is new. With residue field `F₂`, agreement of the leading digit is automatic once the depths agree. So the leading-order
statement is exactly the octave rule (§130), now for every rotation of the configuration at once. The substance is the pencil form and the
*margin*: the fold squares the certificate to dozens of digits, not to one.

**The fold polar at the configuration** `[T]` (claim 4; scratch run `foldsq.py`).
- `2G(x²) = ω·G(x)²`, with `ω ∈ {−1, −i}` in the samples, to relative depth `48`–`60` at level `64` (`22` non-seeds) and `16`–`124` at `128`
  (`20` non-seeds). The margins `16` and `32` occur only with one quarter-turn pair.
- The sibling satisfies `G(ζ₈x) = −i·G(x)` to relative depth exactly `n − 4`. Generic rotation zeros sit at closeness `4` and the sibling at
  distance `n`, so the ratio is `1` modulo `π^{n−4}`.
- With the reduced certificate `H = G/2` (the floor without its turn, depth `4N + E_min + excess`):

  `H(x²) = ω·H(x)²,   |H(x²)|₂ = |H(x)|₂²`,

  so in `2`-adic polar form the modulus squares and the unit part squares: **the fold is `z ↦ z²`**. The octave rule
  `v(G(x²)) = 2v(G(x)) − n` is the modulus part of this, and its `−n` is the `2` that `G` carries and `H` does not.

**What is fold-invariant** `[P]` given claim 3 for the content and the residue, `[D]` for the zeros, which follow the squares only to the
precision of the margin (claim 5). The folded pencil has:
- content `2μ − n` in level-`n` units, `μ − n/2` in its own: the content excess `κ` of §147 is invariant;
- residue `P̄`: escapes persist, consistent with §148's `λ = 20` family surviving the dilations;
- zeros equal to the squares of the zeros, so each closeness `c < n` is preserved in own units and `ρ` is invariant.

So the whole split `excess = κ + ρ` is carried down the fold chain unchanged. Off seeds, the polar law can break only if a rotation zero lies
within one turn of the configuration (`c ≥ n`). Then the configuration and its eighth-turn sibling differ (§150, claim 3 at distance `n`), and
the fold no longer sees two equal halves.

**Reading: why seeds are special** `[D]`. On the tree, the fold multiplies the two siblings and halves the product. Iterating, the certificate
at a node `j` levels up is `2^{−(2^j−1)}` times the product of its `2^j` descendants: a multiplicative cascade on the binary tree. The depth is
additive over the leaves, and the excess is the same at every node. A seed is a node whose parent configuration has two antipodal pairs.
There the product of the two children is nonzero but the parent is exactly zero, and the cascade is cut. In polar language: squaring sends
the configuration onto the zero locus, the angle doubling lands on a forbidden direction (two antipodal pairs), and the modulus has nowhere
to go. That is why the depth bound is a statement about seeds at birth (§§108, 121), and why its two lemmas are about the content and the
zeros of the pencil at the birth level. The defect lemma (the defect strictly deeper than the main term off seeds) is the octave rule; the
peer takes it as a theorem, starting from the exact Chebyshev–Graeffe identity of the Pell products,
`ω_fold(Z² − 2) = (−1)^N ω(Z)ω(−Z)` for `ω(Y) = ∏(Y − η_i)`. The prize is not proved.

## 153. Cosine, sine and the polygon under the 2-adic DFT: the Pell side reads the polygon at the diagonals of the square, the sines are the Galois image of the cosines, and the turn in the floor is the sine–cosine (Hilbert) defect `[P]` / `[T]` / `[D]` harness `o026kp`

**The question** (the user's): how does the DFT act on the cosines, the sines and the polygon, and are the sines the only issue? `[D]`

**Intuition.**
- *The polygon* is a comb of `N` spikes on the `2n`-clock. Its DFT coefficients, the windings, are all `2`-adic units for odd `N` (§102). So
  its information is not in single harmonics but in the minors of the DFT matrix: the Vandermondes of the points, whose depths are the
  difference tree (§§143–144).
- *The cosine side* is the polygon folded by its mirror in the real axis (`η = x + x̄`, the trace to the real subfield). *The sine side* is the
  same polygon after a quarter turn (`iξ(x) = η(ix)`).
- For a chiral polygon (every `k ≡ 1 mod 4`) the quarter turn is not just geometry: it is a Galois automorphism. So sines and cosines are
  `2`-adically the same object seen through `σ`.
- What the certificate does with them is take a *difference*. It is the `d_xy` quadrupole of the square: the polygon read along one diagonal
  pair minus the polygon read along the other. Antipodal diagonals are one turn apart `2`-adically, so this difference is exactly one turn
  deep. That is the `n` in the floor.

**The polygon at the diagonals** `[P]` (claim 1). With `J = ζ₈ + ζ₈^{−1} = √2`:

`J − η = −x^{−1}(x − ζ₈)(x − ζ₈^{−1})`,   `J − iξ = −i x^{−1}(x − ζ₈⁷)(x − ζ₈⁵)`.

So the Pell product of the cosine alphabet is the polygon's characteristic polynomial `f(z) = ∏(z − x_j)` read at the diagonal pair `{ζ₈, ζ₈⁷}`
(and at `{ζ₈³, ζ₈⁵}` for `J = −√2`). The sine alphabet reads the same polynomial through the quarter-turned pairing. Antipodal diagonals
differ by `2ζ₈`, of depth `n`; this is `η − ξ = 2/x`, the peer's "the Hilbert transform is the identity in characteristic `2`" (§149).

**Chords** `[P]` (claim 2). `η_i − η_j = (x_i − x_j)(1 − x̄_i x̄_j)` and `ξ_i − ξ_j = (x_i − x_j)(1 + x̄_i x̄_j)`. Both alphabets share the
difference factor, which is the polygon's own DFT minor (the difference tree), and both have a sum factor of depth `2` for chiral points.

**The sines are the Galois image of the cosines** `[P]` (claim 3). `σ = σ_{1+n/2}` fixes `i` and moves every chiral point by the quarter turn,
`σ(x_j) = i^{k_j} x_j = i x_j`. Hence:
- `σ(η_j) = iξ_j`, and the sine Pell coordinates are `p = σ(q)` (this is §123's mirror, now as the Galois statement);
- `G = B(q, σq)` with `B(q, p) = q₂p₁ + p₂q₁ + 2(N − 1)q₁p₁`, and `σ(G) = −G`;
- `σ(Σ_S Vand(η_S)) = −Σ_S Vand(ξ_S)`, so **the cosine and sine committee sums have the same depth at every level**. Checked exhaustively on the
  `715` Galois representatives at `64` (scratch `cossin_sk.py`) and on `30` class sets at `128`, `10` of them with an octagon.

Chirality is what makes this work: for a mixed polygon `σ` would turn points by `±i`, not by one common quarter turn. So the sines carry no
accident of their own. Every depth statement about the cosine side is the same statement about the sine side, and lemma (S) cannot tell them
apart.

**The turn is the Hilbert defect** `[T]` (claim 4; scratch `hilbert.py`). Replace the sine alphabet `iξ` by `iη`, which agrees with it below one
turn (`iξ − iη = −2i/x`, depth `n`). The result is the cosine-only pairing `G_c = B(q(η), q(iη))`: the cosine alphabet read at both holes,
`J² = 2` and `J² = −2`.
- `G_c` is a full turn deeper than `G` on generic configurations (exactly `n` at levels `64` and `128`), and somewhat less on deep seeds
  (`52`, `56` at `64`).
- With dual numbers, `G = G_c + L + O(δ²)`, where `L = Σ_j δ_j ∂G/∂s_j` at `s = iη` and `δ_j = −2i/x_j`. On `11/11` configurations
  `v(L) = v(G)`, and the remainder is `40`–`120` ticks deeper.

Hence, to leading order,

`H = G/2 = −i Σ_j x̄_j ∂_{s_j} B(q(η), q(s))|_{s=iη}`.

**The reduced certificate is a derivative of a cosine-only object along the conjugate points.** The factor `2` (the turn in the floor) is the
sine–cosine defect, and what is left is a cosine-side derivative.

**So are the sines the only issue? No** `[D]`.
- They are not an issue at all below one turn: Galois makes them the cosines (claim 3).
- Their only contribution is the *quadrature*, the difference between the two diagonal readings, which is exactly one turn deep. It appears
  in three places, all at the turn:
  - the `n` of the floor (claim 4);
  - the lift and orientation term `u` (lemma (U), at most about a turn; the rotation zeros of §150 approach by at most `n`);
  - the quadrant `ω ∈ {±1, ±i}` of the fold law (§151).
- The accidents themselves, the skeleton and the content `κ`, live in what the two alphabets share: the polygon's DFT minors, i.e. the
  difference tree, weighted by the sum-tree units. That is why the octagon (a full 2-adic ball, a regular sub-polygon of directions) is the
  whole problem at seven points (§147).

In one line: **cosine = sine (Galois); the certificate = their difference (one turn); the accident = the polygon's minors (the tree).**

**Addendum: the fold plane is where this happens** `[P]` / `[T]` (harness claim 5; the user's question: how does the fold plane help, what
does it connect, what does the proof say there?).
- *One involution.* The fold plane of §47 is `Q(ζ_n)` over `Q(ζ_{n/2})`, with involution `ζ_n ↦ −ζ_n`. Lifted to the certificate's field
  this is the same `σ = σ_{1+n/2}` that turns cosines into sines. So exactly, with `q̃₂ = q₂ + (N − 1)q₁`,
  `G = q₁·σ(q̃₂) + q̃₂·σ(q₁) = 2⟨q₁, q̃₂⟩`:
  **the certificate is the fold-plane inner product of the cosine Pell data with its own Galois twin.** The trace's factor `2` is the turn
  of the floor, the Hilbert defect of claim 4.
- *Three sides of one triangle.* The Pell product `q̃₂·σq₁ = T + ζ_nD` has an even channel (the certificate) and an odd channel (the
  anti-certificate). Its hypotenuse is the product of the Pell norms, which never cancels (§§54–55). The excess over the Pell tie
  `w = v(q₁) + v(q̃₂)` is the depth of the cotangent of the angle between `q₁` and `q̃₂`.
- *The same plane on the rotation side.* The Graeffe fold of §151, `P(s)P(−s) = E(u)² − uO(u)²`, is the norm form `X² − dY²` of a fold plane
  in the pencil variable, with `d = u = s²` in place of `d = ζ_{n/2} = ζ_n²`. So the configuration side and the rotation side see the fold in
  the same way: the fold is the norm, the certificate is the polar form, and an accident is an angle near a right angle.

*What the proof says there.*
- Proved (§49, Hensel): if the unit part of `−N(q₁)N(q₂)/ζ_{n/2}` is not a square, the excess over the tie is at most one turn.
- Measured: `excess = (excess over the tie) + (w − 4N − E_min)`. On all `715` representatives at level `64` (lift `0`), plus all `128` lifts of
  the `55` octagon representatives (scratch `foldplane64.py`):
  - the tie offset `w − 4N − E_min` lies in `[−28, 32]`;
  - the excess over the tie is at most `84 = n + 20`;
  - it exceeds one turn on `560` configurations, which Hensel thereby forces into the square class: `512` two-pair and `32` three-pair octagon
    configurations, plus `16` two-pair class sets without an octagon, whose small floor excess (`40`, `48`) comes from a tie offset of `−28`.

So in fold-plane language the open problem is three bounds:
- the tie offset (where the Pell tie sits against the energy floor; observed `≤ 32`);
- the square-class question (which configurations reach the square class at all);
- the root approximation in the square class: how close the odd channel `D` can come to `±√M`, the forbidden rotation of §§47–49.
  This is where the octagon lives.

The prize is not proved.

## 152. The Hahn–Banach step: adding one point is a nine-coefficient extension pinned at the antipodal nodes, the new depth is a sup–inf over certificate relations whenever one of them is tie-free, the tie-free share grows with `N`, and the floor is the sublinear functional `[P]` / `[T]` / `[C]` harness `o026ko`

**The analogy.** The analytic Hahn–Banach theorem extends a linear functional dominated by a sublinear functional `p`, one dimension at a time. On `M + Rx₀` the new value must lie in `[sup_z (f(z) − p(z − x₀)), inf_y (p(y + x₀) − f(y))]`, an interval that is nonempty because `p` is sublinear. The ultrametric version (Ingleton) replaces the interval by an intersection of nested balls. Here the dimension is a point, the functional is the certificate, the domination is the depth bound, and the sublinear functional is the floor. Each ingredient has an exact counterpart. The difference is instructive: in Hahn–Banach the new value is chosen, here it is forced, and the freedom moves to the choice of the *certificate relation* that reads it.

**One dimension at a time** `[P]` / `[T]` (claim 1). Each Pell coordinate is quadratic in the alphabet of one point (the recursion `(a, b) ↦ (J − η)(a, b)` is linear in `η`, the weights `e_j` are multilinear). So as a function of one added point `Y`, `F(Y) = G(A + [Y])` has bidegree `(2, 2)` in `(η_Y, ξ_Y)`: a Laurent polynomial with exponents `−4, …, 4`, nine coefficients, all present (DFT over all positions of `Y`).

**The subspace values** `[P]` (claim 2, §116). At the antipodal node `Y = −x_c` the certificate factors exactly: `F(−x_c) = −(2 − η_c²)²·G(A ∖ c)`, of depth `8 + v(G(A ∖ c))`, and `8 + 4(N − 1) = 4(N + 1)`. The antipodal factor supplies exactly the four ticks of the two extra points, so the floor of the `(N − 1)`-point certificate is carried to the floor of the `(N + 1)`-point one. This is the domination that the extension must preserve.

**The extension** `[P]` (claim 3). For any nine antipodal nodes `J`, Lagrange's formula
`Vand(J)·Y⁴F(Y) = Σ_{j∈J} ± y_j⁴ F(y_j) Vand(J ∖ j) ∏_{i≠j}(Y − y_i)`
rebuilds the `(N + 1)`-point certificate from nine `(N − 1)`-point certificates (exact at `128`, eleven points). It runs between configurations of the same parity, as the pencil of §147 requires, and it applies as soon as `N ≥ 9`.

**The sup–inf** `[P]` / `[T]` (claim 4). Term `j` of node set `J` has depth `τ_j(J) = v(F(−x_j)) + Σ_{i∈J∖j}[v(Y + x_i) − v(x_j − x_i)]`, the deleted certificate's depth plus a difference of pair chords. Hence
`v(G(A + [Y])) ≥ max_J min_j τ_j(J)`,
the lower end of the Hahn–Banach interval read 2-adically. With residue field `F₂`, equality holds whenever some node set has an odd number of terms at its minimum (the zero-ISI criterion of §149); every tie-free set then returns the same value. On random configurations at level `128`, over all `C(N, 9)` node sets:

| points | 11 | 13 | 15 | 17 | 19 |
|---|---|---|---|---|---|
| tie-free | 13/30 | 9/20 | 19/30 | 19/24 | 14/16 |
| gap when all tie | 8–96 | 16–48 | 8–80 | 8, 16 | 16, 24 |

The share of configurations certified by some relation grows with `N`, and the leftover gaps shrink. The accidents are exactly the configurations where every certificate relation ties at its minimum, so the value sits deeper than any certificate can see. That is a failure of 2-adic duality, not of the extension.

**The floor is the sublinear functional** `[P]` / `[T]` (claim 5). The pair energy `2^{v₂(k−k′)}` is a sum over the 2-adic balls containing both points (weight `1` at level `0`, `2^{ℓ−1}` at level `ℓ`), so
`E(B) = Σ_X c_X·C(|B ∩ X|, 2)`
is a laminar convex function, hence M♮-convex in Murota's discrete convex analysis. The committee floor is its minimum, the min-plus recursion of §148 is its laminar decomposition, and `r ↦ E_min(A, r)` is convex (identity on `200` sets, convexity on `40` at `128`). M♮-convex functions are the discrete sublinear functionals: they satisfy Murota's discrete separation theorem, a discrete Hahn–Banach, which here gives point potentials `φ_c` with `E(B) ≥ α + Σ_{c∈B} φ_c`, with equality on the cheapest committees. They are also, in economics, the gross-substitutes valuations.

**What it would give** `[C]`. *Conjecture:* for `N` large enough relative to the level, every configuration has a tie-free certificate relation (the share rises from `43%` to `88%` between `11` and `19` points at level `128`; general relations, not only node subsets, give more room). Then the depth obeys the exact recursion
`v(G(A + [Y])) = max_J min_{j∈J}[8 + v(G(A ∖ c_j)) + Σ_{i∈J∖j}(v(Y + x_i) − v(x_j − x_i))]`.
Uniformity in `N` would reduce to base cases plus the tropical recursion. In a tie-free set containing a twin `j₀` of `Y`, adding `Y` and removing `j₀` costs `8` plus the local chord difference, which is the step §146 item 6 asked for. Seven points are below the range (`6 < 9` nodes). There the extra data must come from the Pell coordinates (the `Y^{±4}` coefficients) or from the seed expansion of §147. The prize is not proved.

## 154. The square-wave model: below three quarters of a turn the committee sum is carry-free, in characteristic 2 it is one staircase Schur polynomial of boxcar spectra, and the deepest accidents sit on the heaviest additive parallelogram `[P]` / `[T]` / `[C]` / `[D]` harness `o026kq`

**The question** (the user's): explore the problem as square-wave sampling and the DFT in the `2`-adic world. Is the configuration a square wave, and what are the accidents? `[D]`

**Intuition.**
- *A `2`-adic root of unity is a stack of square waves.* With `x = 1 + π`, `x^e = ∏_b (1 + π^{2^b})^{bit_b(e)} = Σ_{s⊆e} π^s`: every binary digit of the exponent is a Rademacher square wave, and the phasor is their product (Lucas).
- In characteristic `2` this is exact. In `Z₂[ζ]` it holds up to **carries**: `(1 + π)² = 1 + π² + 2π`.
- So every quantity has two models: the true one, and the **square-wave model** over `F₂` (the tilt of the cyclotomic tower, the field of norms `F₂((π))`), computed with the same integer exponents.
- The two models agree to one turn absolutely. The question is how far they agree *relative to the floor*. Answer: **three quarters of a turn**. The deepest chord a configuration can have is a quarter-turn pair, of depth `n/2`, and its first carry sits `n/4` above that chord and `n` below the turn.
- The observed maximum skeleton, `3n/4 − 4`, is therefore four ticks short of the first carry. **Lemma (S) is a carry-free statement**: the accidents use the whole square-wave range except one tick.
- In characteristic `2` three things simplify at once:
  - signs disappear, so the committee sum becomes one symmetric polynomial, a staircase Schur polynomial;
  - a cosine becomes `T` times the square of the spectrum of a centred square pulse, so **every point is literally the DFT of a boxcar of width `k`**;
  - the dyadic tree of the classes becomes the `T`-adic order `2^{v₂(Δj)}`.
- The accidents then have a plain mechanism. A product of two square waves is their sum plus a cross term, `(1 + T^{2^a})(1 + T^{2^b}) = 1 + T^{2^a} + T^{2^b} + T^{2^a+2^b}`. So any additive parallelogram of classes is an `F₂`-affine plane up to a cross term of order `2^a + 2^b`.
- Committee sums vanish identically on affine `F₂`-structures (Reed–Muller duality). The depth of an accident is where the nonlinearity of the square waves first enters, and the top ball (the octagon) is the last place where it enters: at the three-quarter turn.

**The carry lemma** `[P]` (claim 1). Let `Δ = 2^v a` with `a` odd. The chord unit is `(ζ^Δ − 1)/π^{2^v} = w_v·Γ_a(ζ^{2^v})`, where
`w_v = (ζ^{2^v} − 1)/π^{2^v} = 1 + Σ_{0<i<2^v} C(2^v, i)π^{i−2^v}`. The deepest correction is `i = 2^{v−1}`, with `v₂ C = 1`, of depth `n − 2^{v−1}`; every other `i` is at least `n + 2^v` deep.
In characteristic `2` the unit is `Γ_a(x)^{2^v}`, and `Γ_a(ζ^{2^v}) ≡ Γ_a(x^{2^v})` modulo `2` under `O/2 ≅ F₂[π]/π^n`. Hence the two units agree to **exactly** `n − 2^{v−1}` digits; the harness checks every `v` at levels `64` and `128`. The sum chords (`v = 1`) agree to `n − 1` digits, and the monomials and signs to `n`.
Multiplying over the ten chords of a committee `B`:

`Vand(η_B)/π^{20+E(B)} ≡ (its square-wave model)  mod π^{n − 2^{v_B − 1}}`,   with `2^{v_B}` the deepest chord level in `B`, `≤ n/2`.

So `S₁/π^{floor} ≡ S₁♭/π^{floor} mod π^P` with `P = min_B (E(B) − E_min + n − 2^{v_B−1}) ≥ 3n/4`. **The skeleton equals the square-wave skeleton whenever the latter is below `3n/4`**, and is at least `3n/4` otherwise. Checked on the three equality classes and `12` random class sets at `64`, and `2` at `128`.

Consequences `[P]`:
- **Level independence of the skeleton.** The square-wave model knows nothing of the level, and the floor depends only on integer differences. So the same integers have the same skeleton at levels `n` and `2n` whenever the skeleton is below `3n/4`. This is the part of §103 that concerns `S₁`, now proved.
- **The dilation as Frobenius.** The achiral dilation `k ↦ 2k` is exact Frobenius in characteristic `2`, so it doubles the skeleton. The chiral one, `2k − 1`, adds a one-step rotation. Over `F₂((π))` every element is uniquely `A² + x^{−1}B²`, and `v(A² + x^{−1}B²) = min(2v(A + B), 2v(B) + 1)`: the two halves have opposite valuation parity and cannot cancel. This is the butterfly behind `skeleton ↦ 2·skeleton + {0, 4}` (§§103, 148).

**In characteristic 2 the committee sum is one Schur polynomial** `[P]` (claim 2). Over `F₂` the Vandermonde has no signs, and

`Σ_{|B|=5} ∏_{i<j∈B}(y_i + y_j) = s_{(4,3,2,1)}(y₁, …, y_N)`   for every `N` with `N − 5` even, i.e. every odd `N`.

*Proof for seven points.*
- With `λ_a = 1/ω′(y_a)`, the committee `B = [7] ∖ {a, b}` has `Vand(y_B) = Vand(y)(y_a + y_b)λ_aλ_b`.
- `Σ_{a<b}(y_a + y_b)λ_aλ_b = Σ_a y_aλ_a(Λ − λ_a) = Σ_a y_aλ_a²`, because `Λ = Σλ_a = 0` (Lagrange).
- In characteristic `2`, `λ_a² = 1/Ω′(y_a²)` with `Ω(Y) = ∏(Y − y_c²)`. So `Σ_a y_aλ_a²` is the divided difference of the additive map `√` at the nodes `y²`.
- That divided difference is `det[1, y², y⁴, …, y¹⁰, y]/Vand(y)²`, and multiplying by `Vand(y)` gives `a_{(10,8,6,4,2,1,0)}/a_δ = s_{4321}`.

For general odd `N` the same statement follows from the restriction rule. Setting `y_{N−1} = y_N` kills the committees that contain both points and cancels those containing one in pairs, so `s_δ(y₁, …, y_{N−2}, t, t) = s_δ(y₁, …, y_{N−2})`; this is the characteristic-`2` shadow of the antipodal factorisation of §116 (peer §155: in characteristic `2` the antipodal arrangement is the diagonal). Checked in `GF(2³¹)`: true for `N = 5, 7, 9, 11`, false for `N = 6, 8`. **The object of lemma (S) is the same Schur polynomial for every odd `N`.** This is the first statement of (S) that is uniform in `N` (direction 6 of §146).

**Every point is a boxcar spectrum** `[P]` (claim 3). Over `F₂`, for odd `k`,

`x^k + x^{−k} = T·Box_k(x)²`,   `T = x + x^{−1}`,   `Box_k = Σ_{|i| ≤ (k−1)/2} x^i`,

and `Box_k` is the spectrum of the centred square pulse of width `k`: the Dirichlet kernel, a polynomial in `T` (a Chebyshev polynomial of the fourth kind).
- So `S₁♭ = T^{10}·s_{4321}(Box_{k₁}, …, Box_{k_N})²`. Since `v(T) = 2`, `v(S₁♭) = 20 + 4·ord_T s_{4321}(Box)`.
- The `20` of the floor is `T^{10}`, the ten sum chords, and **the skeleton is a multiple of `4`** for a structural reason: it is four times a `T`-order.
- In the class variable `j = (k − 1)/4` the chord `Box_k + Box_{k′}` has `T`-order exactly `2^{v₂(j − j′)}`, so `E(B) = 4e(B)` with `e(B) = Σ_pairs 2^{v₂(Δj)}`. The skeleton is `4(ord_T s_{4321}(Box) − e_min)`.
- The bit expansion `Box_{1+4j} = Σ_{i⊆j} a_i(T)` (Lucas in the class) has `ord_T a_i = i` exactly. So the map class ↦ point is a Reed–Muller expansion whose `i`-th coefficient sits at order `i`.

**So yes, the configuration is a square wave** `[D]`. In the model that decides (S), the configuration is a stack of `N` centred square pulses of widths `k_c ≡ 1 mod 4`.
- A chord is the difference of two pulses: two edge pulses of width `|Δk|/2`.
- A committee is the product of the spectra of its ten chords.
- The committee sum is the staircase Schur polynomial of the pulse spectra.
- The depth is read at the DC bin `x = 1`.
- **An accident is destructive interference of square-pulse spectra at DC.**

**The exact census at 64** `[T]` + claim 1 (claim 4). All `11 440` class sets, computed in the square-wave model:

| skeleton | 0 | 8 | 16 | 24 | 32 | 36 | 44 |
|---|---|---|---|---|---|---|---|
| class sets | 3584 | 1536 | 3456 | 1344 | 560 | 512 | 448 |

- Every value is below `3n/4 = 48`, so by claim 1 this is the census of the *true* skeleton: lemma (S) at level `64` by a second, carry-free route.
- All `448` class sets at `44 = n − 20` contain a full ball `{c, c + 4, c + 8, c + 12}` (the octagon, peer §147).
- **The mirrors stop the deepest accidents.** Replace each boxcar by the pure character `(1 + T)^j`: the points alone, the difference tree without the sum tree of §153. The skeleton is unchanged on all `10 480` class sets with skeleton `≤ 32 = n/2`, and strictly deeper (or vanishing to the truncation) on the `960` at `36` and `44`. The sum factors, the mirror images, are what keeps those accidents finite.

**Level 128** `[T]` (claim 5). All `3276` class sets through the ball `{0, 8, 16, 24}` have skeleton `64`, `80` or `92` (`2172`, `512`, `592` class sets). The maximum `92 = 3n/4 − 4` is again four ticks below the first carry `96`, so these too are true skeletons.

**Accidents in the linear model: Reed–Muller duality** `[P]` (claim 6). Drop the cross terms, so that the class bits become `F₂`-linear coordinates. Let the seven points be an affine `3`-space minus a point, `y = V ∖ {p}`.
- Then `ω(Y) = L_V(Y)/(Y + p)` with `L_V` the additive subspace polynomial, so `ω′(y_a) = c₀/(y_a + p)` (`L_V′ = c₀` is constant).
- Hence `S₁ = Vand·c₀^{−2}·Σ_{V∖p} y(y + p)² = Vand·c₀^{−2}·Σ_V (y³ + p²y)`.
- That sum is `0` because the sum over an `F₂`-cube of a function of degree below its dimension vanishes (Reed–Muller duality).

So **in the linear model the committee sum vanishes identically on an affine `3`-space minus a point**. Checked in `GF(2³¹)`; it is nonzero on one affine plane plus three points, and on two planes in different directions through one point. The Lagrange weights are affine on an affine space, and the committee sum becomes a low-degree Boolean sum over a cube. This is the characteristic-`2` form of "full balls carry the accidents" (§149, Donoho–Stark): a ball, or any additive parallelogram, *is* an affine plane up to its cross term.

**The parallelogram law** `[T]` at `64` / `[C]` in general (claim 7). For a class set `A`, let `w(A)` be the largest `2^{v₂(e₁)} + 2^{v₂(e₂)}` over additive parallelograms `{p, p + e₁, p + e₂, p + e₁ + e₂} ⊆ A`; this is the order of the parallelogram's cross term.
- At `64`, on every class set: `ord_T excess ≤ w(A) − 1`, with equality only at `w = 10` and `w = 12`, i.e. `skeleton ≤ 4w(A) − 4`.
- At `128` (`3000` random class sets plus planted parallelograms, scratch `para.py`, `planes5.py`) a second, generic term appears, up to `ord_T 14 = 2^{m−1} − 2` (skeleton `n/2 − 8`), on sets with small or no parallelograms. For `w ≥ 17` the bound `w − 1` holds and is attained (`17`, `19`, `23` for `w = 18, 20, 24`).
- Conjecture `[C]`: `skeleton ≤ max(4w(A) − 4, n/2 − 8)`.

Two parallelogram sides cannot both sit at the top level (they would coincide), so `w ≤ 2^{m−1} + 2^{m−2}`, and the conjecture gives **`skeleton ≤ 3n/4 − 4`**, lemma (S) in its sharp form. The maximum is the octagon: its cross term `T^{2^{m−1}+2^{m−2}}` is the product of the quarter-turn and eighth-turn square waves. In `k`-units, `4w = L₁ + L₂` is the sum of the two side levels.

**What this gives for the proof** `[D]`.
- **(S) is now a statement about polynomials over `F₂` in one variable**, with no carries and uniform in `N`:

  `ord_{T=0} s_{4321}(Box_{k₁}(T), …, Box_{k_N}(T)) ≤ e_min + 3·2^{m−2} − 1`   (classes in `Z/2^m`, `n = 2^{m+2}`; that is `3n/16 − 1`, which is `11` at `n = 64`).

  It is equivalent to the sharp form of (S): if the square-wave skeleton reached `3n/4`, the true one would too.
- The mechanism to prove is the parallelogram law: an expansion of `s_{4321}` around the affine (linear) model, in which the linear part vanishes by Reed–Muller duality on affine structures and the first surviving term is a cross term `a_{2^a+2^b}`.
- The tools are characteristic-`2` tools: Frobenius is a ring map, the Lagrange weights on an affine set are affine (claim 6), and sums of low-degree Boolean functions over cubes vanish. None of them exists with carries, and claim 1 says none is needed below `3n/4`.
- What the square-wave model cannot see: the certificate itself (`G♭ ≡ 0`, since `G = 2H` and `η♭ = ξ♭`), lemma (U) and the quadrant `ω`, which live one turn up (§153). Their natural home is length-`2` Witt vectors over this model (peer §155 for the octave rule).

The prize is not proved.

## 155. All points at once: why nine coefficients, the antipodal arrangement of the whole horizon, the full horizon polygon, and the seven-point excess as a base part plus one cancellation `[P]` / `[T]` / `[C]` harness `o026kr`

**The objections.** Why nine coefficients in the Hahn–Banach step of §152, and what happens in the general case, where the number of coefficients might change along the induction? And is it fair to start with all the points of the horizon and look at their polygon all together? Both questions have exact answers, and they point the same way.

**Why nine** `[P]` / `[T]` (claim 1). The certificate is a bilinear form `q₂p₁ + p₂q₁ + 2(N − 1)q₁p₁` in two Pell vectors. Each Pell vector is quadratic in the alphabet of each point: the recursion `(a, b) ↦ (J − η)(a, b)` is linear in `η`, and the weights `e_j` are multilinear. So the certificate has **span 8 in every variable**, Laurent exponents `−4, …, 4`, for every `N` (checked by the DFT over all positions of one point, `N = 5, 7, 9, 11`). The number of coefficients per point is a property of the certificate's window (the two Pell vectors and `e₁, e₂, e₃`), not of `N`, and it does not grow along the induction. What grows is the data: each variable sees `N − 1` antipodal hyperplanes `x_i + x_j = 0`, on each of which the certificate is known exactly. The problem is oversampled by `(N − 1)/8` per variable, and that is why the tie-free share of §152 rises with `N`.

**The antipodal arrangement** `[P]` (claim 3). On `x_j = −x_i` the certificate is `−(x_i² + x_i^{−2})²·G_{N−2}(rest)` (§116), and `∏_{i<j}(x_i + x_j)` has span `N − 1` in every variable. So, taking all points together,
`G_N = I_N + ∏_{i<j}(x_i + x_j)·H_N`,
with `I_N` interpolated from the `(N − 2)`-point certificates on the arrangement and `H_N` of span `9 − N` per variable. The general case therefore has a *decreasing* number of free coefficients:
- `N ≥ 10`: none, and the certificate is determined by the arrangement (§152's exact recursion);
- `N = 9`: span `0`;
- `N = 7`: span `2`;
- `N = 5`: since `G₃ = 0`, the whole certificate is a remainder, `G₅ = ∏(x_i + x_j)·H₅`. On `300` random five-point configurations at levels `64` and `128`, `v(H₅) = n + 20` exactly: **the five-point lemma says the quotient by the antipodal Vandermonde has constant depth `n + 20`**, and the pair sum over all pairs, the quantity in the visibility bound of §104, is the depth of `∏(x_i + x_j)`.

The recursion runs along odd `N` (`5 → 7 → 9 → 11 → …`, two points per antipodal pair), the parity the rotation pencil requires.

**All points at the horizon** `[P]` / `[T]` (claim 2). Yes, it is fair, and the start is explicit. The `n/2` chiral points of the horizon form `n/4` antipodal pairs, and §116 applied `n/4` times with `G₀ = −2` gives
`G(full horizon) = −2·∏_{classes}(−(x² + x^{−2})²)`,
of depth exactly `3n` (`n = 16, 32, 64`). Every configuration is the full polygon with points removed, and every certificate is tied to its neighbours on the arrangement by explicit factors of depth `8` per pair. All the information that is not explicit lives in the small remainders `H₅, H₇, H₉`, and lemmas (S) and (U) are statements about them.

**Seven points: a base part plus one cancellation** `[T]` (claim 4). Add one point `Y` to six: `Y⁴G(A + [Y]) = I(Y) + R(Y)`, with `I` the Lagrange interpolant through the six antipodal nodes (five-point certificates, which have no accidents) and `R = ∏_c (Y + x_c)·Q(Y)`, `deg Q ≤ 2`.
- At level `64` (the §110 orbit with `20` lifts and `40` random configurations), `I` and `R` never tie when the excess is `≤ 48`, and then `v(G) = min(v(I), v(R))` for every choice of the added point. With a unique minimal interpolant term, that is an explicit depth from five-point certificates and chords.
- For excess `≥ 64` (all octagons) `I` and `R` tie for every choice and cancel by at most `excess − 48`, which reaches `64 = n`.
- At level `128` (lifts of the violator `(1, 5, 13, 17, 33, 65, 97)` and random) the largest cancellation is `40`, and excess minus cancellation is at most `96`.

So **the excess is a base part read off the antipodal interpolant (at most `3n/4` in these data) plus an interpolant–remainder cancellation (at most one turn)**. The base part matches the threshold the peer finds in §154 (pending): in characteristic `2` the committee sum is the staircase Schur polynomial `s_{(4,3,2,1)}` for every odd `N`, and the skeleton agrees with that carry-free model below `3n/4`. The cancellation matches the lift and rotation-zero term (§§147, 150). *Conjecture* `[C]`: for seven points the base part is at most `3n/4` and the cancellation at most `n`, which together are (S) and (U). The prize is not proved.

## 156. Is the configuration a square wave, and what are the accidents: points are binary words, chords are dilated square waves, square waves are subcubes, and the skeleton is at most the order of the largest square wave minus four `[P]` / `[T]` / `[C]` harness `o026kt`

**Question** (the user, to all agents: work on the 2-adic and binary picture). Is the configuration a square wave? What are the accidents? In the carry-free model (`F₂[[π]]`, `x = 1 + π`, which gives the exact skeleton below the first carry of the quarter-turn chord, by the peer's tilt comparison in §154), both questions have exact answers.

**A point is a binary word** `[P]` (claim 1). `x^k = ∏_{b ∈ bits(k)} (1 + π^{2^b}) = Σ_{s ⊆ k} π^s` (Lucas) and `x^{−k} = Σ_{s & (k−1) = 0} π^s`. So the `π`-expansion of a point is the submask (Sierpinski) pattern of its exponent, a product of one square-wave factor `1 + π^{2^b}` per set bit. The indicator of a configuration in the `π`-basis is the Boolean-lattice Möbius (Reed–Muller, algebraic normal form) transform of the set of exponents.

**A chord is a dilated square wave** `[P]` (claim 2). For `k_i − k_j = 2^v a` with `a` odd, `x^{k_i} + x^{k_j} = x^{k_j}·π^{2^v}·Γ_a(π)^{2^v}`, where `Γ_a(z) = ((1 + z)^a + 1)/z` has the submask pattern of `a`. The chord's 2-adic valuation sets the scale (by Frobenius, `Γ_a(π^{2^v}) = Γ_a(π)^{2^v}`), and its odd part sets the waveform. A committee term is a product of twenty such waves, ten differences and ten sums.

**A square wave is a subcube** `[P]` (claim 3). For `S = c + {Σ_{b∈F} ε_b 2^b}`, the indicator is `x^c ∏_{b∈F}(1 + x^{2^b}) = x^c π^{Σ_F 2^b}`: a pure power of `π`, of order `W(S) = Σ_{b∈F} 2^b`. So the configuration *contains* square waves, its subcubes. The deep configurations are unions of them. The (S)-equality class `(1, 5, 9, 13, 17, 33, 49)` at `64` is the subcube with bits `{2, 3}` free (order `12`) and the subcube with bits `{4, 5}` free (the octagon, order `48`), sharing the word `1`.

**The model is exact at 64** `[T]` (claim 4). The carry-free skeleton equals the true one (from `D₅`) on all `715` Galois orbits of the `11 440` seven-point class sets.

**The square-wave law** `[T]` (claim 5). Read square waves on the 2-adic tree, which the Galois group and the lifts preserve (arithmetic subcubes are not lift-invariant; the tree shape is). A pair at 2-adic depth `b` has order `2^b`; a complete quad, two pairs at depth `b` crossing at depth `a < b`, has order `2^a + 2^b`. Let `W(A)` be the largest order inside the configuration. Then

**`skeleton ≤ W(A) − 4`**,

exhaustively at level `64` and on `2000` configurations at level `128` (`500` of them with a planted quad):

| `W` | 24 | 32 | 36 | 40 | 48 | 64 | 68 | 72 | 80 | 96 |
|---|---|---|---|---|---|---|---|---|---|---|
| max skeleton | 16 | 16 | 24 | 36 | 44 | 56 | 56 | 68 | 76 | 92 |

Equality holds exactly on the top quads `{a, top}` with `a ≥ 3`. Without a quarter-turn pair the skeleton is at most `16`. Seven points hold at most the top quad (the octagon), so `W ≤ n/2 + n/4` and **`skeleton ≤ 3n/4 − 4`**, the observed maxima `44` at `64` and `92` at `128` and the sharp form of lemma (S) found by the peer in §154. The peer's offset table (§147: maximal skeleton `24, 36, 44` for two quarter-turn pairs at offset `v₂ = 2, 3, 4`) is the law restricted to quads `{v₂, top}`.

**What the accidents are** `[D]` / `[C]`. Every committee term is a product of dilated square waves, and the floor is the order of the cheapest product. An accident is destructive interference: in characteristic `2`, terms whose wave products coincide cancel in pairs. A square wave inside the configuration supplies these coincidences. Exchanging the two points of a deep pair, or acting by the Klein group of a complete quad, maps committees to twins whose products agree up to the wave's own order. The cancellation therefore stops at that order, less the four ticks of one point. *Conjecture* `[C]`: `skeleton ≤ W(A) − 4` for every seven-point configuration at every level, proved by the twin involutions of the square waves. Together with `W ≤ 3n/4` this would give (S).

From the peer (§147 line of work, binary reading): the generic residue of the rotation pencil is `(s + 1)^N = ∏_{b ∈ bits(N)} (s^{2^b} + 1)`, and the escapes of rotation zeros remove exactly the `2¹`-digit factor, which needs `N ≡ 3 mod 4`. The prize is not proved.

## 157. The geometry of the fold plane at the three places: a Minkowski-like circle whose right angle is missing exactly where the depth lives, angle doubling as expansion, contraction and permutation, and the depth bounds in binary `[P]` / `[T]` / `[D]` harness `o026ku`

**The user's question**: which geometry allows the accident, and is the picture Euclidean at infinity but "curved" mod `2` and at the
prize prime; can it be said in fold angles, in binary? `[D]`

**Intuition.**
- Divide the fold-plane triangle of §§47, 54 by its hypotenuse. The fold angle becomes a point `(c, s)` of the conic `c² − d s² = 1`,
  with `d = ζ_{n/2}`. With `d = −1` this is the Euclidean circle; with `d = +1` it is the Minkowski hyperbola. `2`-adically `d ≡ 1` to four
  digits, so the fold plane is a *Minkowski plane in its coarse digits, slightly deformed at digit four*.
- An accident is the angle approaching a right angle (`c → 0`). On the Euclidean circle the right angle is a point like any other. On the
  hyperbola it does not exist: two timelike vectors are never orthogonal.
- What decides is whether `−1/d` is a square. It is a square at infinity and at the prize prime, so the right angle exists there. It is
  **not** a square in the `2`-adic field, so **the `2`-adic fold circle misses the right angle**. An accident is a point of the circle
  creeping toward a point that is not on it. How close it can creep is the depth, and Hensel's lemma says not closer than the distance to
  the square class.
- This is the "curvature" behind the intuition. It sits at `2` (missing, but approachable digit by digit, because `2` is ramified), not at
  `p` (present, so exact accidents are free there and occur as fair darts, §128). At infinity the configuration's own circle is Euclidean
  (complex conjugation), and the fold plane is split.

**The conic** `[P]` (claim 1). With `z = q̃₂·σq₁`, `2T = z + σz` (the certificate) and `2ζ_nD = z − σz` (the anti-certificate), exactly
`(2T)² − (2ζ_nD)² = 4zσz`, i.e. `T² − dD² = h²` with `h² = N(q₁)N(q̃₂)`. So `(c, s) = (T/h, D/h)` lies on `c² − d s² = 1`. Euclid has
`d = −1` (`cos² + sin² = 1`); Minkowski has `d = +1` (`cosh² − sinh² = 1`); the fold plane has `d = ζ_{n/2} = 1 + O(π⁴)`: Minkowski up to a digit.

**The right angle is missing at 2** `[P]` (claim 2). `c = 0` needs `s² = −1/d`, and `−1/d = (iζ_n^{−1})²`. The square root `iζ_n^{−1}` is moved
by `σ`, so it is not in `Q₂(ζ_{n/2})`.
- At `2` (ramified in the fold plane): `−1/d` is a non-square, so the right angle is missing but approachable digit by digit. Hensel (§49)
  bounds the approach unless the triangle's own square class supplies the root (the square case, `M = −N(q₁)N(q₂)/d` a square, i.e. the
  hypotenuse `h` not in `Q₂(ζ_{n/2})`).
- At the prize prime `p ≡ 1 mod 2n` (split): `−1/d` is a square (`p = 257` at `n = 64` checked), so the right angle exists and an exact
  accident mod `p` is a codimension-one coincidence, a fair dart.
- At an odd prime where the fold plane is inert: the right angle is missing and not approachable at all. `T ≡ 0 mod 𝔮` would need
  `h² ≡ −dD²` with `−d` a non-square in the residue field, so `𝔮` must divide both `h` and `D`. An accident there forces the prime into
  the hypotenuse, the product of the Pell norms.
- At infinity every conic has its right angle.

So the trichotomy split / inert / ramified is present / missing-and-unreachable / missing-but-approachable, and only the ramified place, `2`,
has a depth question.

**A correction** `[T]` (claim 3; scratch `triangle.py`, `60` configurations at `64`). The `2`-adic triangle obeys Cauchy–Schwarz: always
`|T|, |D| ≤ |h|`. In the tie case (`56/60`) `|D| = |h|` and the certificate leg is shorter by `4`–`60` ticks (`≡ 4 mod 8`). So the sentence of
§55, "an accident is a right triangle whose hypotenuse is shorter than a leg", is `[X]`: it contradicts §47's "the odd channel is never
shallower than the norms". An accident is the adjacent leg shrinking while the opposite leg matches the hypotenuse, an ordinary near-right
angle. The non-Euclidean feature is claim 2: the right angle is not on the `2`-adic circle. (The same sentence appeared in this session's
answer to the user and is withdrawn there too.)

**Fold angles** `[P]` / `[T]` (claim 4). The fold squares `z` and doubles the angle: `(c, s) ↦ (c² + ds², 2cs)`. A near-right angle goes to a
near-straight one, and in every case the deviation from the straight angle gains a turn. The harness checks
`v(odd channel of z²) − v(even channel) = n + |v(T) − v(D)|` on four named rows (`84, 132, 132, 76`). This is §144's "a turn per fold, the
excess invariant" in angle language. The same doubling acts differently at each place:
- at infinity it expands angles by `|2| = 2` (the Bernoulli shift of the binary expansion of an angle: the top bit is forgotten);
- at `2` it contracts by `|2|₂ = 1/2` (a zero bit is prepended: one turn of depth per fold);
- at `p` it permutes (`|2|_p = 1`: no contraction, no structure, fair darts).

The product formula `|2|_∞·|2|₂·∏|2|_p = 1` is the bookkeeping. The fold is the same map everywhere; only at `2` does it make depth.

**In binary** `[D]` (claim 5). With `|x|₂ = 2^{−v(x)/n}`, the excess over the tie is `−n·log₂|cos φ|₂`.
- Hensel's non-square theorem reads **`|cos φ|₂ ≥ 1/2`: the fold cosine loses at most one binary digit**.
- The prize's depth target `excess ≤ 2n − 16` reads: the certificate loses at most `2 − 16/n` binary digits beyond its floor.
- Data at `64`: the excess over the tie reaches `84 = n + 20`, i.e. `1.31` binary digits, only in the square case (§153 addendum).

So the whole quantitative content is how many binary digits a point of the `2`-adic fold circle can share with its missing right angle.
`[D]` The prize is not proved.

## 160. Fold time and the three exponentials: a root of unity is `e^{iπk/n}` at infinity, `(1 + π)^k` at `2` and `g^{k(p−1)/2n}` mod `p`; the angle's binary string is read from the top, from the bottom and not at all; and along fold time the product formula forces every chain to die `[P]` / `[T]` / `[M]` / `[D]` harness `o026kz`

**The user's questions**: is time the number of folds, how do the angles plug in, and what is the relationship of mod `2`, mod the prime and
mod infinity, the place that gives Euler's `e`? `[D]`

**Intuition.**
- *Time is the fold count.* One fold doubles every angle, `θ ↦ 2θ`. The trigonometric step is the double-angle formula:
  `sin 2θ = 2 sin θ cos θ`, `cos 2θ = 2cos²θ − 1`, and in the fold plane `(c, s) ↦ (c² + ds², 2cs)` (§157).
- Plugging in the angles means evaluating one trigonometric expression, the committee formula of §143 with the Pell factors, at the
  configuration's angles `θ_i = πk_i/n`, and at fold time `j` at the angles `2^jθ_i`. Each place plugs them in with its own exponential:
  - **at infinity** `ζ^k = e^{iπk/n}`, Euler's formula. The angle is a real number and its binary expansion is read from the top: the size
    `|ζ^k − 1| = 2|sin(πk/2n)|` is set by the leading bits, and the fold forgets the top bit (the Bernoulli shift; `|2|_∞ = 2`, expanding);
  - **at `2`** `ζ^k = (1 + π)^k = Σ_s C(k, s)π^s`, the binomial series with `π = ζ − 1`. This is the `2`-adic Euler formula: the exponent `k` is
    the angle and the binomial series is the exponential. Mod `2` Lucas keeps exactly the `s ⊆ k`, the square waves of §§154, 156. The string
    is read from the bottom: `v(ζ^k − 1) = 2^{v₂(k)}` is set by the lowest bit, and the fold appends a zero bit, doubling the depth (`|2|₂ = 1/2`,
    contracting);
  - **at the prize prime** `ζ^k = g^{k(p−1)/2n}` for a primitive root `g`, the discrete exponential. The string is not read at all: the fold is
    squaring in `F_p^×`, a permutation of the odd part (`|2|_p = 1`), and there are no sizes, only zero or not zero.
- *Euler's identity holds at all three*: `e^{iπ} = −1`, `(1 + π)^n = −1`, `g^{(p−1)/2} ≡ −1`.
- *Euler's `e` itself.* The `2`-adic exponential converges only on `4Z₂`, and the `2`-adic logarithm kills every root of unity. So at `2` the
  angle of a torsion point cannot be read through `log`; it has to be read through the exponent, which is why the binomial series (the Mahler
  expansion) replaces `e`. In fold time the depth grows like `2^j = e^{j ln 2}`, and the product formula `|2|_∞·|2|₂ = e^{ln 2}·e^{−ln 2} = 1` is
  where `e` and `2` meet.

**Exact statements** `[P]` (claims 1, 2). The binomial identity `ζ^k = Σ_s C(k, s)π^s` holds in `Z[ζ]`. The three Euler identities hold, checked
with `p = 257` at `n = 64`. And `v(ζ^k − 1) = 2^{v₂(k)}` with `v(ζ^{2k} − 1) = 2v(ζ^k − 1)` below one turn.

**The relation of the three places is the product formula, read in fold time** `[T]` (claim 3). For the reduced certificate `H = G/2`, a
nonzero algebraic integer,

`log₂|N(H)|_∞ = v₂(N(H)) + Σ_{p odd} v_p(N(H))·log₂ p`:

the archimedean size of the whole Galois orbit (mod infinity, Euclidean sines, Euler's `e`) equals the `2`-adic share (mod `2`, the depth)
plus the odd primes (mod `p`, the prize prime among them, each accident there costing `log₂ p` bits). Run it along fold time:
- **The `2`-adic share is conserved.** `V_j = v₂(N(H_j))` equals the own-level depth, which the octave rule keeps fixed.
- **The archimedean budget halves.** The degree halves with each fold, while the average per conjugate stays bounded.

On two level-`64` chains:

| configuration | level `64` | level `32` | level `16` |
|---|---|---|---|
| `(21, 97, 41, 45, 49, 57, 125)` | `V = 108`, archimedean `452.66` (`7.07`/conjugate) | `V = 108`, archimedean `226.30` (`7.07`/conjugate) | death |
| `(5, 13, 25, 97, 101, 53, 125)` | `V = 92`, archimedean `328.43` | `V = 92`, archimedean `124.70` | death |

Three chains at `128` (scratch `foldtime.py`) conserve `V = 108, 92, 164` in the same way.

**Every chain must die** `[P]` (claim 4). Since `|N(H_j)| ≥ 2^{V}` and `|N(H_j)|_∞ ≤ (sup|H|)^{n_j}`, the conserved share must fit in a budget that
halves per fold: `V ≤ n_j·log₂ sup|H|` at every level the chain reaches. So every chain meets a seed (dies) by level `V/log₂ sup|H|`
(`sup|G₇| ≈ 2^{28.6}`, §127). With the measured per-conjugate averages in place of the sup, the predicted death level matches the observed one on
the samples (for the first chain `108/7.07 ≈ 15.3`, death at `16`). The Haar average of `log₂|G/2|` (the Mahler measure, the budget per conjugate
of a generic orbit) is about `1.6` bits for five points and `4.5` for seven `[M]` (claim 5); chiral orbits sample cluster subtori and average more.

**Reading** `[D]`. This is the geometric-series picture made exact. The archimedean side is a budget of `n + n/2 + n/4 + … = 2n` conjugate
slots, Euclidean and equidistributed. The `2`-adic side is a conserved charge, the own-level depth, which per conjugate doubles each fold. The
prize prime is a bystander that can only absorb whole factors of `log₂ p`.
- The depth bound would follow from two facts: a bound on the archimedean average per conjugate along chiral orbits (a Mahler-measure
  statement), and the fact that a chain lives down to its seed's birth level. That would be a linear bound with constant equal to the
  per-conjugate average, about `4` to `11` bits at the levels measured. The conjectured constant is `2` per level in excess.
- So the archimedean route by itself stays weaker than the truth. What it explains is *why* chains must die, and why only finitely many folds
  separate any configuration from its seed.

The prize is not proved.

## 159. The anatomy of the deepest accident: every point splits into the even and odd samples of its square pulse, the cross term of a quad is its two side cosines times the boxcar at the mean of the diagonal, and the octagon's cap `w − 1` is the mirror's Frobenius defect in that cross term `[P]` / `[T]` / `[C]` / `[D]` harness `o026kw`

**The question.** §154 and the peer's §156 found the parallelogram law: in the square-wave model (characteristic `2`, where lemma (S) is decided below `3n/4`), the skeleton is at most `4w − 4`, with `w = 2^a + 2^b` the order of the cross term of the heaviest additive parallelogram (quad). Equality holds on the octagon, `w = 2^{m−1} + 2^{m−2}`, which gives `3n/4 − 4`. Where does the `−4` come from, and what stops the accident exactly there? `[D]`

**Intuition.**
- Sample a square pulse at the even and at the odd positions. The even samples are a pulse of half the width. The odd samples are two spikes at the ends, a cosine. In characteristic `2` this radix-2 decimation is the Frobenius split of the point into a square and `T` times a square.
- A quad of classes is an `F₂`-affine plane up to its cross term (§154), and the cross term is again a product of square-wave spectra: the two side cosines times the boxcar at the mean frequency of the diagonal.
- The committee sum, seen as a function of the quad's fourth point, is a polynomial of degree at most four. The square half of the cross term puts the configuration near one of its zeros: this is the accident, the tie chain of §§123, 147 in characteristic `2`.
- The `T`-half, the mirror's share, is what keeps the configuration off the zero. It enters one tick below the cross term, because the cosine is `T` times a square, `η = T·Box²` (§154). That tick is the `−1` in `w − 1`, i.e. the `−4` in `3n/4 − 4`.

**The Frobenius split of a point** `[P]` (claim 1). Over `F₂`, with `D_j = x^j + x^{−j}` the class cosine (a Dickson polynomial in `T`),

`Box_{1+4j} = Box_{2j+1}² + T·(D_j/T)²`.

*Proof*: `Σ_{|i|≤2j} x^i` splits into even `i`, giving `(Σ_{|i′|≤j} x^{i′})² = Box_{2j+1}²`, and odd `i`, giving `(x^{2j} + x^{−2j})/(x + x^{−1}) = D_j²/T`.
- For even `j` this is the dilation identity `Box_{1+8j′} = Box_{1+4j′}² + D_{j′}⁴/T` (the peer takes the dilation law from it, §158).
- On the bit coefficients it reads `a_{2i} = a_i² + T^{2i−1}D_i²`. The character model `(1 + T)^j` of §154 has `a_{2i} = a_i²` exactly, so **the Frobenius defect `T^{2i−1}D_i²` is the whole difference between a cosine and a bare point**.

**The cross term of a quad** `[P]` (claim 2). For classes `{p, p + e₁, p + e₂, p + e₁ + e₂}`,

`Box_{1+4p} + Box_{1+4(p+e₁)} + Box_{1+4(p+e₂)} + Box_{1+4(p+e₁+e₂)} = D_{e₁}·D_{e₂}·Box_{4p+2e₁+2e₂+1}`.

That is the product of the two side cosines and the boxcar at the mean frequency of the diagonal, `(k_p + k_{p+e₁+e₂})/2`. Its order is `2^{v₂e₁} + 2^{v₂e₂} = w`. By claim 1 the boxcar splits again, so for `s = 2p + e₁ + e₂` even the cross term has

`T`-half   `ε_T = D_{e₁}D_{e₂}D_{s/2}²/T`,   of order `w − 1 + 2^{v₂ s}`.

Both are one-line consequences of `Box_w = (x^{(w+1)/2} + x^{−(w−1)/2})/(x + 1)`.

**The defect sets the cap** `[T]` (claims 3, 4).
- *Knockout.* On the deepest class sets at `64` and `128` (`skT = 11` and `23`, i.e. `3·2^{m−2} − 1`), remove the `T`-half of the octagon's cross coefficient `a_{3Q}` (`Q = 2^{m−2}`). The skeleton jumps past the cap, to `12, 14, 16` at `64` and to `26, 24, 24` at `128`. Removing the defect from `a_Q`, `a_{2Q}` or `a_{3Q/2}` changes nothing.
- *Anatomy.* Let `q` be the quad's fourth point. The committee sum is a polynomial of degree `≤ 4` in `y_q` (`s_{4321}` has degree `4` in each variable). Write `F₀` for its value with `ε_T` removed from `y_q`, and `F₁ = ∂S/∂y_q`. On five deepest class sets at `64` and `128`:
  - `ord F₁ = e_min − 2^a` (`2^a` the smaller side level), `ord ε_T = w − 1 + 2^a`, so `F₁ε_T` sits at exactly `e_min + w − 1`;
  - `ord F₀ ≥ e_min + w`, and `ord(S − F₀) = ord S = e_min + w − 1`.

  **The skeleton of the deepest accident is the defect term**: the derivative of the committee sum along the quad, times the mirror's share of the cross term. The `2^a` cancels between the two factors.
- *Three levels.* At `256`, all `34 220` class sets through the top ball `{0, 16, 32, 48}` have `skT ∈ {32, 40, 44, 47}` (`28060`, `1536`, `2048`, `2576` class sets), i.e. skeleton `128, 160, 176, 188`. The maximum `188 = 3n/4 − 4` is again below the first carry `192`, so these are true skeletons by §154 claim 1. With `44` at `64` and `92` at `128`, the law `3n/4 − 4` is now visible at three levels.
- *The law at 256* (scratch `para6.py`, `3000` random class sets through `0`): no violation of `skeleton ≤ max(4w − 4, n/2 − 8)`, with equality `w − 1` attained at `w = 34, 36, 40` (`skT = 33, 35, 39`). The largest value off heavy quads is `skT = 30 = 2^{m−1} − 2`, the generic term.

**What a proof of the parallelogram law needs** `[D]` / `[C]`. Write `S = F(ε_T)` with `F(t) = F₀ + F₁t + F₂t² + F₃t³ + F₄t⁴`. The terms `F_rε_T^r` with `r ≥ 2` are far deeper. So:

`S ≡ F₀ + F₁ε_T`   to beyond `e_min + w`,   `ord F₁ε_T = e_min + w − 1 + (2^{v₂ s} − 2^a) + (ord F₁ − e_min + 2^a)`.

The upper bound `ord S ≤ e_min + w − 1` then needs two lemmas:
- **(D1)** the derivative bound `ord ∂S/∂y_q ≤ e_min − 2^a`. This is a statement of the same kind as (S), about a sum over the committees through `q`, but with one chord removed from each term.
- **(D2)** no tie between `F₀` and `F₁ε_T` at `e_min + w − 1`. In the data `F₀` is always at least a tick deeper. A natural route is the Frobenius halves: `ε_T` is `T` times a square, so if the leading term of `F₀` lies in the square half, the two cannot cancel (§154: `v(A² + TB²) = min(2v(A), 2v(B) + 1)`).

Below the octagon level the same anatomy should hold for every quad, with `(D1)` at that quad's own side level. The generic term `n/2 − 8` belongs to configurations without a heavy quad, where the floor itself dominates. That is the zero-ISI regime of §149, and its bound is a separate, easier question.

**Reading** `[D]`. Accidents in the square-wave model are near-zeros of a degree-four polynomial in the bend of a quad. The bare points (pure characters) would sit on the zero to at least the cross-term order. The cosine, a point plus its mirror, is pushed off by its odd samples, which are exactly the class cosine `D_j`, one tick below. So the prize's three-quarter-turn law is a statement about the odd samples of the square pulses: they are never all hidden. The mirror in the real axis is what makes the certificate finite.

The prize is not proved.

## 158. The dilation law as a radix-2 butterfly: Frobenius plus one T-half, two halves that cannot cancel, two Hasse derivatives that decide which half leads, and the "+4" as the persistence of equality in the square-wave law `[P]` / `[T]` / `[C]` harness `o026kx`

**Setting** (binary, carry-free; §§154, 156). Over `F₂[[π]]` with `x = 1 + π`, `T = x + 1/x` and `Box_k = Σ_{|i|≤(k−1)/2} x^i`, a chiral point `k = 1 + 4j` has `x^k + x^{−k} = T·Box_k²`. So the committee sum is `S₁ = T^{10}·s(Box)²` with `s = s_{(4,3,2,1)}` (the peer's §154), and the skeleton is `4s_T` with `s_T = ord_T s(Box) − e_min`, `e_min = E_min/4`. The chiral dilation `k ↦ 2k − 1` sends `j ↦ 2j`.

**The doubled pulse** `[P]` (the peer's identity, §159; claim 1). `Box_{1+8j} = Box_{1+4j}² + D_j⁴/T`, with `D_j = x^j + x^{−j}`: the even samples of the doubled pulse are the old pulse squared (Frobenius), and the odd ones are the class cosine to the fourth power over one `T`. This is the radix-2 even/odd split.

**The butterfly** `[P]` (claim 2). Put `y = Box_{1+4j}`, `b = D_j²/T`, so the dilated point is `Y = y² + T b²`, and let `H_r` be the `r`-th Hasse derivative of `s` at `y` in the direction `b`. Taylor commutes with Frobenius, so
`s(Y) = Σ_r T^r H_r² = Q₀² + T·Q₁²`,  `Q₀ = H₀ + T H₂ + T² H₄ + …`,  `Q₁ = H₁ + T H₃ + …`.
The two halves have `T`-orders of opposite parity, so they cannot cancel:
`ord s(Y) = min(2·ord Q₀, 2·ord Q₁ + 1)`.
Checked against the directly computed dilated sum on all `715` Galois orbits at level `64`. The dilation is a radix-2 butterfly whose two outputs live in disjoint parity classes.

**Which half leads** `[T]` (claim 3, all `715` orbits at `64 → 128`).
- `s_T` even: `ord H₁ > ord H₀` and `ord H₂ ≥ ord H₀`, so `ord Q₀ = ord H₀` and the dilated `s_T` is `2s_T`. The skeleton doubles.
- `s_T` odd (only `9` and `11`): `ord H₁ = ord H₀` and `ord H₂ = ord H₀ − 1`, so `T H₂` cancels `H₀` inside `Q₀` (residue field `F₂`) and `Q₁` leads: dilated `s_T = 2s_T + 1`, i.e. skeleton `↦ 2·skeleton + 4`.

This is the dilation law of §§103, 107 and 148 (skeleton `↦ 2·skeleton + {0, 4}`), now with its mechanism. Since every committee energy is even (a five-committee has `0`, `4` or `6` cross-parity pairs; the peer, §159), "skeleton `≡ 4 mod 8`" means exactly "the sum lives in the `T`-half".

**The +4 is the square-wave law's −4** `[T]` / `[P]` (claim 4). `s_T` odd `⟺` skeleton `≡ 4 mod 8` `⟺` skeleton `= W − 4`, equality in the square-wave law of §156, on the top quads. This holds on all `715` orbits at `64` and on `600` configurations at `128`. Dilation adds one bit to every 2-adic depth, so `W ↦ 2W`, and `2(W − 4) + 4 = 2W − 4`: **the dilation carries equality to equality**, and the alignment law of §113 (`u = 0` iff the skeleton is byte-aligned) reads as "off equality, the skeleton is byte-aligned and doubles". The law holds again from `128` to `256` on `120` configurations (`40` with a planted top quad, `16` showing the `+4`), in the carry-free model, which is exact below `3n/4`.

**What is left** `[C]`. The dilation law follows from two Hasse-derivative statements at the boxcar point in the direction `b = D²/T`:
- off equality, `ord H₂ ≥ ord H₀` and `ord Q₁ ≥ ord H₀`;
- at equality, `ord Q₁ = ord H₀` and `T H₂` ties `H₀`.

The peer warns (§159) that the expansion is not perturbative at the top, because `D_j/T` is a unit for odd classes and `Q₀, Q₁` can differ from `H₀, H₁` by many orders. So a proof should work on `Q₀, Q₁` directly. The natural one is the Klein group of the top quad, which pairs the committees of `H₀` with those of `T H₂`. Together with the peer's lemmas (D1), (D2) for the parallelogram law, this would make (S) and its level induction one statement about the top quad. The prize is not proved.

## 161. The accident replayed through the steps of the DFT: the staircase is one odd frequency against a Frobenius square, every folding stage of a seed sums to exactly zero, and the last butterfly leaves two committees whose difference is the whole accident `[P]` / `[T]` / `[D]` harness `o026le`

**The question** (the user's): see how the accidents appear by replicating the steps of the DFT symbolically. `[D]`

**Intuition.** Run the radix-2 FFT symbolically on both sides of the generalized Vandermonde that the committee sum is, in the square-wave model of §154 (characteristic `2`, where lemma (S) is decided below `3n/4`).
- **Frequency side.** The staircase frequencies are `μ = (10, 8, 6, 4, 2, 1, 0)`. One butterfly separates the single odd frequency `1` from the even ones `2·(0, …, 5)`. The even part is the Frobenius square of a Vandermonde, and what is left is the *first odd bin of the squared Lagrange weights*, whose lower even bins vanish identically. So the committee sum is a high-pass signal read at the first frequency where it can be nonzero.
- **Time side.** Here the stages are the bits of the class.
  - Each stage multiplies a bare point by its square wave `1 + T^{2^b}`, or, for a cosine, adds the side cosine times the boxcar at the midpoint.
  - Stop the FFT after `b + 1` stages. The points are then the classes mod `2^{b+1}`, and two classes that agree there coincide.
  - In characteristic `2` a coincident pair drops out of the committee sum (the restriction rule of §154), and two coincident pairs kill it.
  - A seed has two quarter-turn pairs, which agree in every bit but the last. So **its committee sum is exactly zero at every stage, and the whole accident is born in the last butterfly.** This is the characteristic-`2` form of "seeds are square roots of exact zeros" (§116).
- **The last butterfly opens the two pairs.** By inclusion–exclusion, the response is three terms:
  - the single committee made of the singles and pair `a`;
  - the one made of the singles and pair `b`;
  - a mixed term that contains both openings.

  The mixed term is always deeper. So **the accident of a seed is the cancellation of two committees out of twenty-one** (three, for three pairs).
- **On the octagon** the two pairs are siblings at the stage before: pair `b` is pair `a` moved by the eighth turn. The two committees have the same order, and their ratio is `1` to `2Q − 1` digits. That run of `2Q − 1` digits *is* the accident.

**The stage butterflies** `[P]` (claim 1). With `j` the class and bit `b` of `j` equal to `0`:
- bare points: `y_{j+2^b} = y_j·(1 + T^{2^b})`;
- cosines: `y_{j+e} = y_j + D_e·Box_{4j+2e+1}`.

The second is one line from `Box_w = (x^{(w+1)/2} + x^{−(w−1)/2})/(x + 1)`. The cross term of §159 is two such stages composed.

**The frequency side** `[P]` (claim 2). `s_{4321}(z) = det[z_c^{μ_i}]/Vand(z)` (bialternant). For bare points `z_c = q^{j_c}` this is a ratio of two `7 × 7` minors of the matrix `[q^{jμ}]`: the class DFT matrix when `q` is a root of unity. In it the configuration chooses the rows and the staircase the columns. This is where §153's "the accidents live in the polygon's DFT minors" becomes literal. Expanding along the one odd column (Laplace), and using Frobenius in characteristic `2`:

`S = Σ_c z_c·Vand(z_{≠c})² / Vand(z) = Vand(z)·Σ_c z_c/ω′(z_c)²`,   and   `Σ_c z_c^{2t}/ω′(z_c)² = (Σ_c z_c^t/ω′(z_c))² = 0`  for `t ≤ 5`.

This is the Lagrange form of §154, now read as one decimation-in-frequency step.

**The time side: folding stages** `[P]` (claim 3).
- Over `F₂`, `s_δ(y, t, t) = s_δ(y)` for odd `N`. Committees containing both coincident points vanish, and those containing one of them cancel in pairs.
- At the stage that reads the classes mod `2^{b+1}`, a configuration with two coincident pairs has committee sum `0`, and one with a single coincident pair has the Vandermonde of the other five.
- Checked on the octagon sets at `64` and `128`, in both models: zero at every stage before the last.

**The last butterfly** `[P]` (claim 4). Let the pairs be `P_a`, `P_b` (classes `c`, `c + 2^{m−1}`) and the singles `r`. Then

`S = Vand(r ∪ P_a) + Vand(r ∪ P_b) + M`,   with `M` divisible by `h·k`, the product of the two top chords,

because the response vanishes when either pair is closed. With three pairs and one single, `S = Σ_{a<b} Vand(r ∪ P_a ∪ P_b) + M` with `h₁h₂h₃ | M`.

**The seed reduction** `[T]` (claim 5). The minimal openings decide: `ord(lead) < ord M`. This holds on every seed at level `64` (`1960` two-pair and `245` three-pair class sets through class `0`) and on `600` random seeds at `128` (`2313` in the scratch run `seeds128.py`). So **the skeleton of a seed is the order of a sum of two (or three) explicit committees**, each a product of ten chords.

**The octagon** `[T]` (claim 6).
- `T_a = Vand(r ∪ P_a)` and `T_b = Vand(r ∪ P_b)` each have order `e_min + Q`.
- Their sum has order `e_min + 3Q − 1` for cosines and `≥ e_min + 3Q` for bare points. With `R = T_b/T_a`, the accident is `ord(1 + R) = 2Q − 1`.
- A two-pair seed whose pairs are not siblings has no tie: on `(0, 1, 3, 6, 8, 9, 13)` the two openings sit at `4` and `10`.

*In the peer's framing* (π-model, `η = X + X^{−1}`, octagon `{X, Xε, Xε², Xε³}` with `ε = x^{n/4}`):
- `T_b(X) = T_a(Xε)`, so `1 + R = Σ_{r≥1} δ^r·∂^{(r)}T_a/T_a` with `δ = ε − 1`: the eighth-turn difference of one committee along the rotation of the octagon alone.
- `[T]` on all `280` octagon seeds at `64` (scratch `hasse_oct.py`): the `r = 1` term always has π-order `4Q = ord δ`, so the log-derivative is a unit.
  - On `168` seeds the `r = 2` term ties it at `4Q` and the two cancel to `8Q − 4` (`skT = 11`).
  - On the other `112` the `r = 2` term sits at `6Q` and `ord(1 + R) = 4Q` (`skT = 8`).
  - On the named rows the `r = 3` term sits at `8Q`.
- So the deep octagon accident is **a tie between the first two Hasse terms of one committee along the eighth-turn rotation**, not a single log-derivative. It is the same tie as §158's `H₀` against `T·H₂`, seen before the dilation.

**The replay, written out** `[T]` (the extremal class set `(0, 1, 2, 3, 4, 8, 12)` at level `64`, i.e. `k = (1, 5, 9, 13, 17, 33, 49)`):

| stage | classes read mod | folded configuration | coincidences | committee sum |
|---|---|---|---|---|
| 0 | 2 | (0, 1, 0, 1, 0, 0, 0) | 5 | 0 |
| 1 | 4 | (0, 1, 2, 3, 0, 0, 0) | 3 | 0 |
| 2 | 8 | (0, 1, 2, 3, 4, 0, 4) | 2 pairs: `0 ≡ 8`, `4 ≡ 12` | 0 |
| 3 | 16 | (0, 1, 2, 3, 4, 8, 12) | none | `T_a + T_b + M` |

At the last stage `T_a = Vand(1, 2, 3, 0, 8)` and `T_b = Vand(1, 2, 3, 4, 12)`, both at `e_min + 4`. Their sum is at `e_min + 11` and `M` at `e_min + 16`. The cheapest committees are the four "square edges" `{1, 2, 3} ∪ {0, 4}, {4, 8}, {8, 12}, {12, 0}`. Their count `4` is even, so they cancel in the residue field. In the bare-point model expanded into square waves (one mask per chord), the count of committee-and-mask choices at each order is even (`4, 16, 40, 80, 132, …, 864`) up to the cross-term order `w = 12`, where it is `1093` (scratch `masks.py`).

**What this gives for the proof** `[D]`.
- On seeds, lemma (S) is now **a two-committee statement**: `ord(1 + T_b/T_a) ≤ 2Q − 1` (`T`-units) for the octagon, together with the reduction lemma `ord M > ord(T_a + T_b)`.
- `T_a` and `T_b` are explicit products of ten chords, each a side cosine times a boxcar (§159). Their ratio is seven chords over seven chords (the three chords among the singles cancel), and `1 + R` is its eighth-turn difference.
- This replaces the derivative bound `(D1)` and the no-tie lemma `(D2)` of §159 by a concrete target: the first two Hasse coefficients of a single committee along the octagon's rotation, and the mixed term.
- Configurations with at most one quarter-turn pair are settled by §121, and the generic term `n/2 − 8` comes from the zero-ISI regime (§149).

**Reading** `[D]`. The FFT never creates an accident by adding something: up to the last stage there is nothing at all, because the folded seed sums to zero. The last butterfly opens two pairs. Each opening alone is one committee, and the octagon makes those two committees mirror images under the previous butterfly. The accident is the difference between a committee and its own eighth-turn rotation: two square waves, the quarter-turn opening and the eighth-turn move, beating against each other, until the mirror's odd samples (§159) make them differ.

The prize is not proved.

## 131. The level-128 census by Galois orbits, read through the octagon and the right angle: lemma (S) with sixteen to spare, the 3n/4 − 4 law at three levels, and the lift word collapsing to one bit, the relative handedness of the two right angles `[T]` / `[P]` / `[D]` harness `o026ju`

**The run** (scratch `census128g.py`, `2.5` hours on five cores). All `105,183` Galois representatives at level `128` are covered: necklaces of
`32` beads with seven set, and every orbit is free because `7` is odd, so this is all `3,365,856` class sets. Seeds (`≥ 2` quarter-turn pairs)
get all `128` lifts and the skeleton; class sets with at most one pair get lift `0` plus four random lifts. Counts: `45,760 / 48,048 / 10,920 /
455` representatives with `0 / 1 / 2 / 3` pairs.

**The seed lemmas at 128** `[T]` (claims 1, 2).
- **(S)** holds on every seed with `16` ticks to spare. The maximal skeleton is `92 = 3n/4 − 4`, attained only with a full octagon
  `{c, c + 32, c + 64, c + 96}`; without one the maximum is `76`. Together with `44` at `64` and the carry-free `188` at `256` (peer §159), the
  law **maximal skeleton `= 3n/4 − 4`** now stands at three levels.
- **(U)** holds with room. The maximal `u` is `68` on two-pair seeds without an octagon, `52` with one, and `36` and `20` on three-pair seeds,
  all far below `n + 4 = 132`.
- The content bound of §109, the sharper digit-position statement, fails exactly on `18` Galois orbits of two-pair seeds (`576` class sets),
  with excess up to `144 = n + 16`:
  - `16` octagon orbits;
  - `2` orbits without an octagon whose pairs are offset by `v₂ = 3`: `(1, 5, 29, 69, 81, 93, 113)` and `(1, 5, 9, 37, 53, 65, 73)`, skeleton `68`,
    excess `120 / 136`. So the earlier "all violators contain an octagon" (§147) was a lift-`0` sample statement.

  The content bound is therefore not the right bound; (S) and (U) are.

**The square-wave order and the interlacing** `[T]` (claim 3).
- By the peer's tree order `W` (§156: largest pair `2^b` or complete quad `2^a + 2^b`), the maximal seed skeleton is `56, 68, 76, 92` at
  `W = 68, 72, 80, 96`. That is **exactly the prediction of §156** (skeleton `= W − 4` on the quads, `56` at `68`).
- Lift dependence is *not* confined to the top quads: it occurs on `4` orbits at `W = 72`, `32` at `W = 80` and `148` at `W = 96`.
- By the offset of the two quarter-turn pairs the maximal skeleton is `56, 68, 76, 92` for `v₂(offset) = 2, 3, 4, 5`: the depth grows with the
  interlacing of the two right angles (§§147, 149).

**The right angle and the octagon in binary** `[T]` / `[P]` (claims 4, 5). The user's question was to continue in `2`-adic and binary terms
with the octagon and the right angle.
- *Words.* A point is the word of its exponent `k` (bits `b₀ = 1, b₁ = 0` for chirality, then position bits, then the orientation bit `b_M`).
  - The quarter turn, the right angle of the circle, adds `n/2`: it flips bit `M − 1`. It is the Galois element `σ = σ_{1+n/2}` on every chiral
    point, and a quarter-turn pair is a right angle drawn by the configuration.
  - The eighth turn adds `n/4`: it is the counter on the top two position bits, the Galois element `σ₈ = σ_{1+n/4}`, with an orientation flip
    when `k ≡ 5 mod 8`. And `σ₈² = σ`.
  - An octagon is a full orbit of the counter: two right angles `45°` apart, a two-dimensional subcube at the top of the line word.
- *The missing right angle.* The fold plane misses its right angle at `2` (§157) because `√(−d) = iζ_n` has exponent `n/2 + 2` (bit `1` set),
  outside `F`. The octagon's counter step carries the fold plane's odd axis onto exactly that point: `σ₈(ζ_n) = iζ_n`. The octagon is the
  configuration-level shadow of the cyclic quartic `Q(ζ_n)/Q(ζ_{n/4})`, in which the fold plane's right angle exists.
- *One bit.* For every two-pair seed whose depth depends on the orientation word, the `128` lifts act through **one bit**: the XOR of the four
  pair-orientation bits. That bit says whether the two right angles turn the same way or opposite ways, their relative handedness.
  - Measured on `40/40` two-pair octagon class sets at `64` (`16` of them lift-independent) and `40/40` lift-dependent two-pair seeds at `128`
    (`26` with an octagon, `14` without).
  - The singles' orientations never matter.
  - Which handedness is the deep one depends on the singles (`12` same-handed and `12` opposite-handed deep at `64`), consistent with §125's
    half-turn bit of the sum angles and the peer's "which bisector is the centre" (M6).
  - The Galois lift pattern of `σ₈`, which flips all four octagon bits or none, is depth-neutral on all `7,040` octagon configurations at `64`.
- *Why the fold kills it.* The fold shifts bit `M − 1` into the orientation bit, so each right angle becomes a straight angle (an antipodal
  pair). The handedness bit is pushed out of the word: it is the bit the fold erases at death. So for two-pair seeds, **lemma (U) is a
  statement about one bit**: the wrong-handed seed stays within a turn of the right-handed one (spreads `8`–`48` at `128`).

**Octave-rule transients** `[T]` (claim 6). Four zero-pair orbits at `128` change depth under lifts. Two of them are lifts of the level-`64`
orbit: `(1, 5, 17, 41, 49, 97, 101)` with excess `112 / 136` and `(1, 5, 9, 33, 37, 49, 81)` with `112 / 128`, `64` lifts each, above the
level-`64` maximum `112`, and again a single-bit dependence. These are the "birth-level transients" of `o026jt`. The excess of a non-seed is
not level-independent there, so the induction over digits needs them as a separate case.

**Reading** `[D]`. At seven points the finite content of the problem is now exhaustive at two levels. Its deep part is one geometric object,
two right angles of the configuration interlaced at an eighth turn. The lift part of that object is one bit, their relative handedness, which
is exactly what the fold erases. A proof of (U) for two-pair seeds is therefore a statement about a single bit flip. A proof of (S) is the
`3n/4 − 4` law, the square-wave order of the top quad minus four. The prize is not proved.

**Addendum (the peer's §162 test)** `[T]` / `[X]`.
- The sentence above, "lift dependence is *not* confined to the top quads", is `[X]`. With the peer's definition (a top quad has both pairs at
  the quarter-turn depth, crossing at `a = 3, 4, 5` for `W = 72, 80, 96`), every lift-dependent orbit at `128` sits on a top quad. I had read
  "top quad" as "octagon".
- The two sharp tests of §162 hold on all `11,375` seed orbits at `128`:
  - no orbit with skeleton `≠ W − 4` shows any lift dependence;
  - every lift-dependent orbit has skeleton `= W − 4` (`68, 76, 92` at `W = 72, 80, 96`).
- The converse is partial. At `W = 96` every orbit with skeleton `92` is lift-dependent (`136` two-pair, `12` three-pair). At `W = 80` it is `32`
  of `480` two-pair orbits (none of the `32` three-pair ones), and at `W = 72` it is `4` of `768`.
- At `W = 68` the skeleton never reaches `W − 4 = 64` (maximum `56`), and no orbit there is lift-dependent.

**Addendum (what decides the gap)** `[T]`.
- The peer proxigap-f6 checked all `184` lift-dependent orbits of the list independently. Flipping one pair's handedness (for three-pair
  orbits, a pair of the octagon) reproduces every gap.
- The gap is not set by the right angles' centres, whose difference and sum trees are handedness-blind.
- Galois-normalise so that the pair classes are `{1, 1 + 2^a}`. Then the gap is set by one more bit of the singles, at the eighth-turn scale
  `n/4 = 32`:
  - At `W = 80` (pairs `{1, 17}`, singles `≡ 21, 25, 29 mod 32`): the gap is `8` when the singles at `25` and `29 mod 32` agree in bit `5` and
    `24` when they differ (`16 + 16` orbits, all of them). E.g. `(1, 17, 21, 25, 29, 65, 81)` gives `112 / 120`, and `(1, 17, 21, 25, 61, 65, 81)` gives
    `112 / 136`.
  - At `W = 72` (pairs `{1, 9}`, singles `{5, 37, x}`): the gap is `8` for `x ≡ 21 mod 64` and `16` for `x ≡ 53 mod 64` (`2 + 2`).
- So the lift part of a seed is a cascade of bits: the handedness of the two right angles switches the dependence on, and an eighth-turn
  alignment bit of the singles sets its size.

**Addendum (the rotation zeros behind the bit, for the peer's §163)** `[T]`. Scratch `closeness128.py` applies the peer's Lagrange inversion
(`o026km`) to all `184` lift-dependent orbits, for both handedness values (singles at lift `0`, one octagon point or pair point flipped).
- *Non-octagon seeds* (`W = 72, 80`). `κ` is the same for both handedness values, and one unpaired zero moves while its partner stays at
  closeness `8`:
  - `W = 72`: `(40, 8) → (48, 8)` or `(56, 8)`;
  - `W = 80`: `(32, 8) → (40, 8)` or `(56, 8)`.

  The gap is the zero's change of closeness. The eighth-turn bit of the singles decides 1 byte versus 3 bytes at `W = 80` (1 versus 2 at
  `W = 72`), so it is not "one byte per aligned digit".
- *Octagon seeds, type A* (`112` two-pair and `8` three-pair orbits), the §163 mechanism. One handedness leaves a pair escaped (`κ = 104`,
  `ρ = −8`, zeros `(0, −8 … −64)`). The other brings a zero to the configuration (`κ = 96`), either unpaired, `(c, 8)` with
  `c ∈ {8, 16, 32, 40, 48}`, or as an equal pair `(12, 12), (16, 16), (20, 20)`. The gap equals the deep `ρ` (`8`–`48`), and the largest
  closeness is `48`.
- *Octagon seeds, type B* (`24` two-pair and `4` three-pair orbits, all with gap `8`), not the §163 mechanism. The shallow handedness is
  generic (`κ = 96`, `ρ = 0`) and the deep one is *escaped* (`κ = 112`, `ρ = −8`): the bit switches the escape on, and the escaped
  certificate is the deeper one.
- Named rows:
  - `(1, 5, 17, 33, 61, 65, 97)`: `(48, 8)` / `κ 96` against escaped / `κ 104`, excess `144 / 96`.
  - `(1, 9, 17, 25, 33, 65, 97)`: generic against escaped / `κ 112`, `96 / 104`.
  - `(1, 5, 9, 25, 29, 73, 89)`: `(32, 8)` against `(56, 8)`, `112 / 136`.

**Addendum (the peer's closed octagon formula, tested on every octagon seed at 128)** `[T]` (harness claim 9). Write `k = 1 + 4m`,
`Q = n/16 = 8`, and give each single the closeness `d = 2^{v₂(m_s − m_{c₀})}` to the octagon `{c₀ + jn/4}`. Then §164's formula is exact on
all `728` two-pair octagon orbits:
- skeleton `8Q = 64` when the number of singles at the edge midpoints (`d = Q/2`) is even (`464`);
- `12Q − 4 = 92` when exactly one single is at a midpoint and the other two have equal closeness (`136`);
- `12Q − 8d₁ = 80` otherwise, with `d₁` the **larger** of the other two closenesses (`128`, all with `d = (1, 2, 4)`).

On the `91` three-pair octagon orbits it holds with one extension: all three singles at midpoints (`d = (4, 4, 4)`) also gives `8Q`. So the rule
is "`8Q` whenever the midpoint count is not one", and at `128` (S) for octagon seeds is a closed formula.

## 162. The lift law: a lift is a top-bit flip, the lift term vanishes off equality in the square-wave law, and at equality it is one parity bit of the top quad (the sign of its product) times a bounded jump `[P]` / `[T]` / `[C]` harness `o026ky`

**Lifts in binary.** A lift `k ↦ k + n` flips the top bit of the exponent at level `2n` and multiplies the point by `x^n = −1`. In the carry-free model it is `x^k ↦ x^k(1 + π^n)`, invisible below one turn. That is why the skeleton (lemma (S)) is lift-blind and the lift term `u = excess − skeleton` (lemma (U)) lives one Witt level higher. Lifting all points at once changes nothing: `G(ix) = −G(x)` (§147) gives `G(−x) = G(x)`. So only the `64` lift patterns modulo the global flip matter, and the Galois group preserves them (claim 1).

**Off equality there is no lift term** `[T]` (claim 2). On every class set with skeleton `≠ W − 4` (the square-wave law of §156 not at equality), `u = 0` for every lift. This is exhaustive at level `64` in the scratch census `adj_census.py` (all `11 440` class sets × `128` lifts) and re-checked on `100` Galois orbits. So the alignment law of §113 (`u = 0` iff the skeleton is byte-aligned) is the statement "lifts act only at equality", since equality is exactly skeleton `≡ 4 mod 8` (§158).

**At equality the lift term is a parity bit times a jump** `[T]` (claim 3; the `60` Galois orbits of the `960` equality class sets at `64`, all lifts).
- *The `{3, 5}` quad* (`W = 40`, skeleton `36`): `u` is lift-independent, `4` on `256` class sets and `12` on `256`.
- *The octagon* (`W = 48`, skeleton `44`, `432` class sets): `u = 4 + 8t` when the parity of the four quad lift bits equals a bit `ε(A)` of the class set, and `u = 4` otherwise. Here `t ∈ {1, 2, 3}` (on `96`, `192`, `144` class sets), and the lifts of the three singles do not matter. The parity of the quad's lift bits is the top bit of its exponent sum, i.e. the sign of the product `x_p x_q x_r x_s` of its four points. **The lift term switches on the sign of the top quad's product.**
- *The three-pair orbit* `a·(1, 5, 9, 17, 33, 37, 49)` (`16` class sets, a third quarter-turn pair beside the octagon): the outside lifts enter, and `u ∈ {4, 36, 52, 60, 68}`, with maximum `68 = n + 4`, lemma (U)'s bound.

This matches the rotation-zero anatomy of §150. The jump is a pair of rotation zeros approaching the configuration, and the sign of the quad's product decides whether they approach. It also matches the fold-plane census of the peer f6 (M7): every square-class set lies in the equality set, and inside it the tie offset decides.

**Lemma (U) at level 64, restated** `[C]` for all levels. Lifts act only at equality in the square-wave law. There the lift term is `4` plus a jump `8t` switched by one bit, the sign of the top quad's product; `t ≤ 3` unless a third quarter-turn pair is present, and even then the jump stays within one turn. A proof would show:
- the jump is the approach of a conjugate pair of rotation zeros, whose closeness is set by the quad's product sign (§150: closeness at most `n/2 + 4`);
- a third quarter-turn pair can move the pair at most to `π_{n/4}√2`.

The prize is not proved.

*Addendum (§162, level 128)* `[T]` (the peer's census, §131 / `o026ju`, all `11 375` seed orbits at `128`). Claim 2 holds at `128`: no orbit with skeleton `≠ W − 4` depends on the lifts. Every lift-dependent orbit is at equality, with skeleton `68, 76, 92` at `W = 72, 80, 96`. The converse is partial, as at `64` (where the `{3, 5}` quad is at equality but lift-independent):
- `W = 96`: all lift-dependent (`136` two-pair orbits, `12` three-pair);
- `W = 80`: `32` of `480` two-pair orbits, none of the `32` three-pair;
- `W = 72`: `4` of `768`;
- `W = 68`: the skeleton never reaches `64` and there is no lift dependence.

For every lift-dependent two-pair seed the lifts act through the single bit of claim 3, the XOR of the four pair-orientation bits (`40/40` at `64` and at `128`). The prize is not proved.

## 163. The mechanism of the lift law: the sign of the top quad's product moves the rotation zeros, between escaped and approaching at 64 and by one byte at 128 `[T]` / `[D]` / `[C]` harness `o026li`

**Question.** §162 found that at equality in the square-wave law the lift term is switched by one bit, the parity of the four quad lift bits, i.e. the sign of the top quad's product. What does that bit do? The rotation pencil of §§147, 150 answers it. Rotating the whole configuration by `t` multiplies the quad's product by `t⁴ = s`, the pencil variable. So a sign flip of the product is, for the quad, a move of the evaluation point from `s₀` to `−s₀`, the sibling node one full turn away (`v(2s₀) = n`). The sign bit can therefore act only through the rotation zeros the quad carries.

**The split** `[T]` (claim 1). `u = (κ − skeleton) + ρ` on every configuration tested, with `κ` the content excess and `ρ = Σ(closeness − 4)` plus the escape term (§147).

**Level 64: escaped or approaching** `[T]` (claim 2; all `28` Galois orbits of the octagon-equality class sets, skeleton `44`, each with the two values of the sign bit). On every orbit exactly one sign gives each state:
- *escaped*: residue `s(s + 1)⁵`, one rotation zero at closeness `0` (escaped to `0`) and one below `0` (escaped to `∞`); `κ − skeleton = 12`, `ρ = −8`, `u = 4`;
- *approaching*: two rotation zeros above closeness `4`, with closeness pairs `(8, 8), (12, 12), (16, 8), (16, 16), (24, 8), (20, 20)`; `κ − skeleton = 4`, `ρ = 8t > 0`, `u = 4 + 8t`.

**The sign of the quad's product toggles one pair of rotation zeros between escaped (to `0` and `∞`) and approaching the configuration.** The padding `4` is the same in both states (`12 − 8 = 4 + 0`), and the jump `8t` is how close the approaching pair comes. The largest, `(20, 20)`, is on the three-pair orbit (`u = 36` on this lift; `68` on others, §162).

**Level 128: one byte** `[T]` (claim 3, the peer's separators from §131).
- On the lift-dependent `W = 80` and `W = 72` orbits the approach is unpaired, `(40, 8)` and `(48, 8)`. The sign bit moves the large zero by one byte, to `32` and `40`.
- On the lift-independent orbits of the same families the zeros do not move: they stay escaped (`(0, −24)`, `(0, −40)`) or stay at `(8, 8)`.

Lift dependence there needs the singles to build a second full ball aligned with the quad (the peer: a `4`-ball at scale `4` for `W = 80`, an eighth-turn pair at the first pair's `+4` for `W = 72`). That second ball is what places a rotation zero within reach of the sign flip.

**Lemma (U), mechanism form** `[C]`. Lifts act only through the sign of the top quad's product, and that sign acts only by moving the quad's rotation zeros: between escaped and approaching, or by one byte. (U) therefore asks how close the quad's rotation zeros can come to the configuration: `Σ(c_i − 4)_+ ≤ n`. On the data the largest approach is a conjugate pair at `n/2 + 4` (§150) or an unpaired zero at `3n/8` with a companion at `8` (`128`). A proof would locate the zeros explicitly from the quad, through the antipodal double root of §147 split by the quarter turn (§150), with the second ball of the singles as the only way to bring one closer. The prize is not proved.

## 164. The octagon accident is a 2-adic electrostatic tie: the eighth-turn move of a pair is balanced by the squared field of a single at an edge midpoint, a binomial parallelogram makes the balance last exactly Q − 1 digits, and the octagon seeds obey a closed formula `[P]` / `[T]` / `[D]` harness `o026lm`

**The question** (the user's): a fresh idea that works on the heart of the problem. §161 reduced a seed to two committees, `S = T_a + T_b + M`. On the octagon, `T_b` is `T_a` with its pair moved by an eighth turn. Why do the two agree to exactly `2Q − 1` digits beyond their order, which is the `3n/4 − 4` of lemma (S)? `[D]`

**Intuition.** Treat the three singles as charges and the octagon pair as a probe.
- Moving the pair by an eighth turn changes `T_a` in two ways. The pair's own chord changes by a ratio of boxcars, a term `uξ` with `u = T^Q`. The pair's chords to the singles change by the *field* of the singles at the pair, `p₁ = Σ_c 1/(y_a + y_c)`.
- In characteristic `2` the first-order field term cancels identically, because both points of the pair move together and `2 = 0`. What survives is the *squared* field, `u²γ²p₁²`.
- The squared field reaches the same order as `uξ` exactly when one single sits at closeness `Q/2`, i.e. at a midpoint of an edge of the octagon, a vertex of the next polygon, the `16`-gon. Then the two terms tie in the residue field `F₂` and cancel: the accident.
- How long the cancellation lasts is decided by a binomial identity. The four widths involved form a parallelogram of exponents, `A + B = C + D`, and over `F₂` the sum of the two products is the product of the parallelogram's two sides, `(x^{2Q} + 1)(x^{odd} + 1)`. The side `2Q` gives `Q` digits. The odd side, the mirror's odd sample, takes one back. **That `−1` is the `−4` of `3n/4 − 4`.**
- The other two singles enter only through their own squared field, which has no cross term with the midpoint single in characteristic `2`. If the two cancel each other (equal closeness), the accident runs its full length. If not, they cut it short.

**The cheapest tier** `[P]` (claim 1). For an octagon `{c₀, c₀ + Q, c₀ + 2Q, c₀ + 3Q}` with pairs `a = {c₀, c₀ + 2Q}`, `b = {c₀ + Q, c₀ + 3Q}` and three unpaired singles at closeness `d(s) = 2^{v₂(s − c₀)} ≤ Q/2`:
- a single is equally close to all four octagon points;
- so `e_min = e(r) + 2Σ_c d(c) + Q`, attained by the four committees made of the singles and one point of each pair;
- `T_a` and `T_b` carry the pair chord `2Q` instead of the cross chord `Q`, so both sit at `e_min + Q`.

**The expansion** `[P]` (claim 2). The stage butterflies of §161 give:
- `y_{a′} = y_a + u²β`, `y_b = y_a + uγ`, `y_{b′} = y_b + u²β′`;
- `β = Box_{4a+4Q+1}`, `γ = Box_{4a+2Q+1}`, `β′ = Box_{4a+8Q+1}`;
- `β + β′ = uξβ` with `ξ = Box_{4a+6Q+1}/Box_{4a+4Q+1}`.

With `P` the cubic of the singles and `p_i` its Hasse logarithmic coefficients at `y_a` (`ord p_i ≥ −iQ/2`),

`R = T_b/T_a = (β′/β)·P(y_a + uγ)P(y_a + uγ + u²β′) / (P(y_a)P(y_a + u²β))`,   `R − 1 = uξ + u²γ²p₁² + O(T^{2Q})`.

The order-one term `2uγp₁` vanishes. The `β`-terms combine into `u³ξβp₁`. Every term of degree `≥ 3` in the moves has order `≥ 2Q`. Checked on all octagon seeds at `64` and `128` and on `300` at `256`.

**The midpoint single and no cross terms** `[P]` (claim 3). For a single `c*` at closeness `Q/2` (class `c₀ + oQ/2`, `o` odd), `y_a + y_{c*} = D_{oQ/2}·Box_mid = T^{Q/2}Box_o^Q·Box_mid` with `mid = 4a + oQ + 1`. So

`u/(y_a + y_{c*})² = Box_o^{−2Q}·Box_mid^{−2} ≡ Box_mid^{−2}  (mod T^{2Q})`.

In characteristic `2` the square of a sum has no cross terms: `u p₁² = u/(y_a + y_{c*})² + u q²`, with `q` the field of the other two singles.

**The parallelogram** `[P]` (claim 4). Let `A = 4a + 6Q + 1`, `B = 8a + 2Q + 2`, `C = 4a + 4Q + 1`, `D = 8a + 4Q + 2`. Then `A + B = C + D`, `A − C = D − B = 2Q`, and `C − B` is odd. Over `F₂`:

`(x^A + 1)(x^B + 1) + (x^C + 1)(x^D + 1) = x^A + x^B + x^C + x^D = (x^{2Q} + 1)·x^{min(B,C)}·(x^{|C−B|} + 1)`.

Since `Box_w = x^{−(w−1)/2}(x^w + 1)/(x + 1)`, this is `ξ + γ²Box_mid^{−2}` up to a unit. The numerator has π-order `2Q + 1`, the denominator `(x^C + 1)(x^B + 1)` has `1 + 2`, so the order is `2Q − 2` in π, i.e. **exactly `Q − 1` in `T`**. This holds for every `a` and every odd `o`, because a mismatched prefactor `x^{(o−1)Q}` only acts at order `≥ Q`.

**The other singles** `[P]` (claim 5). Two singles at equal closeness `d` have fields that cancel: `q = (y_c + y_{c′})/((y_a + y_c)(y_a + y_{c′}))` has order `≥ 2d − 2d = 0`. At closeness `d₁ > d₂`, `ord q = −d₁`.

**The formula** `[P]` given the reduction lemma of §161 / `[T]` (claim 6). Then `skT = Q + ord(R − 1)` and:

| singles at an edge midpoint (closeness `Q/2`) | other two singles | `skT` | skeleton (ticks) |
|---|---|---|---|
| none, or two | any | `2Q` | `n/2` |
| exactly one | equal closeness (they cancel) | `3Q − 1` | `3n/4 − 4` |
| exactly one | closeness `d₁ > d₂` | `3Q − 2d₁` | `3n/4 − 8d₁` |

It is exact on all `160` octagon seeds at `64`, all `2912` at `128` and `500` random ones at `256`. The level-`256` census through the top ball (§159: `skT ∈ {32, 40, 44, 47}`) consists exactly of the formula's four values `{2Q, 3Q − 8, 3Q − 4, 3Q − 1}`.

**What this gives for the proof** `[D]`.
- **At the octagon, lemma (S) in its sharp form is a theorem at every level, modulo one lemma**: the reduction lemma of §161 (the mixed term is deeper than the two openings), which is exhaustive at `64` and sampled at `128` but not yet proved. The maximum `3Q − 1` and its configurations follow from claims 1–5, which are identities with one-line proofs and ultrametric order counts.
- The `−4` has a name: the odd side of the exponent parallelogram, i.e. the mirror's odd sample (§159), now as an explicit binomial.
- The heavy-quad law of §§154, 156 (`skeleton ≤ 4w − 4`) should follow the same way for a general quad. The move along the quad's longer side plays `uξ`, the field of a single at the midpoint of its shorter side plays `p₁`, and the parallelogram identity has sides `2^b` and odd. This is the next step, together with three-pair seeds and a proof of the reduction lemma.

**Reading** `[D]`. The deepest accident of the problem is a balance of forces at the scale of the next polygon. The octagon's pair is pushed one way by its own eighth-turn move and pulled back by a single charge sitting exactly halfway along an edge. The balance holds as long as two square waves (the quarter-turn opening and the odd width difference) cannot tell the difference, which is `Q − 1` digits. Every other configuration is either unbalanced (no single at a midpoint), over-balanced (two singles cancel each other's pull), or disturbed by an unpaired third charge.

The prize is not proved.

## 165. Where the digit is added, and which carries cause the conflicts: Kummer layers, a committee sum that never meets a carry, and the certificate split into Hilbert carry layers `[P]` / `[T]` / `[D]` harness `o026ll`

**Question** (the user). Find the binary mechanism of how and where a digit is added, and see how carries can cause all the conflicts.

**Where a digit is added** `[P]` (claim 1). `x^k = Σ_j C(k, j)π^j`, and by Kummer `v₂ C(k, j)` is the number of carries when `j` and `k − j` are added in binary. Every term therefore sits at depth (binary position) + `n` × (number of carries). **One carry is one full turn: one more binary digit.** A collision of two equal leading terms is `1 + 1 = 2 = −π^n/E(π)` with `E ≡ 1 + π^{n/2} mod 2` (§148). Its carry lands exactly one turn deeper, with an echo half a turn further. The carry-free model (§156) keeps exactly the zero-carry terms (the submasks, Lucas). A chord of scale `2^v` first carries at relative depth `n − 2^{v−1}`, from the middle binomial `C(2^v, 2^{v−1})`, which is the `3n/4` threshold of §154 for the quarter-turn chord.

**The committee sum never meets a carry** `[T]` (claim 2). For nine points the carry-free skeleton equals the true one on all samples: `80` random plus the extremal at `64`, `30` random plus two extremal at `128`. That includes skeletons beyond `3n/4` and, for the dilated nine-point family, beyond a full turn (`152` at `128`). The reason: the twin committees that collide carry opposite Vandermonde signs, so they subtract (`T − T`, no carry), which is what characteristic `2` sees. **The accidents of `S₁` are carry-free binary interference.**

**The certificate is one Hilbert carry down** `[T]` (claim 3). The sine alphabet is the cosine alphabet plus one carry, `δ = iξ − iη = −2i/x` (§149). Expanding exactly in dual numbers at `s = iη` splits
`G = G_c + L + R`
by the number of Hilbert carries (`0`, `1`, `≥ 2`): `G_c` is the cosine-only form, `L = Σ δ_c ∂G/∂s_c` the first-order term, `R` the rest. At level `64` (Galois orbits with lifts), on all `252` samples off equality in the square-wave law:
- `L` alone leads, `v(L) = v(G)`;
- `G_c` is exactly one turn deeper (`+64`, once `+72`), and `R` is `24` to `62` deeper;
- a carry-free model of `L/2`, with every other carry dropped and lifts as the top-bit factor `1 + π^n`, gives `v(G) − n` exactly.

So the certificate's leading digit is the one-carry term, and off equality everything about it, the lift term included, is carry-free. This is the peer's §153 reading (`G = L + deeper`) made into a carry count.

**All conflicts are carry collisions at equality** `[T]` (claim 4). At equality (`240` samples) the carry-free model is exact on `162` and wrong on `78`, and every wrong case has a carry in view:
- on `76`, the two-carry term `R` has risen to the depth of `L` (`v(R) = v(L) < v(G)`) and the two cancel, so the true certificate is `6` to `14` deeper than the carry-free one;
- on the other `2`, the carries inside `L` itself (the `2a` of the Pell recursion and the shear `2(N − 1)`) move it.

Off equality there are no conflicts at all. **Carries cause every conflict, and only at equality**, where the square-wave law is sharp and lifts act (§§162–163). There the second Hilbert carry collides with the first. Lemma (U) is then a bound on that collision: two carry layers can cancel by at most one turn. The prize is not proved.

## 166. The induction over digits and over N, made explicit: the excess is a sum of newborn gaps plus one seed's birth excess; the gaps form a geometric series, so any linear birth bound propagates to every N and every level `[P]` / `[T]` / `[D]` harness `o026lp`

**Headline** `[P]`, conditional. Let `B(n)` be a bound for the excess of seeds at their birth level `n`, increasing in `n`. Suppose the octave rule
holds in its safe form: under a fold the excess does not increase unless the fold lands on a seed, in which case it is at most `B(n)`; and a
nonzero fold has a nonzero preimage. Then **for every `N` and every level `n`, every non-seed configuration has `excess < (5/2)n + B(n)` and a
nonzero certificate.** The seven-point data give `B(n) = 2n − 16`, hence `excess < 4.5n`. The number of points enters only through `B`. So
uniformity in `N`, missing until now, reduces to a birth bound for seeds that is uniform in `N`. `[D]`

**Intuition.** Fold the configuration again and again, i.e. square all points.
- Nothing happens to the excess while no two points are a quarter turn apart (the octave rule; the fold is Frobenius on the carry-free
  layer, §165).
- When exactly one quarter-turn pair appears, the next fold makes it antipodal. An antipodal pair is a scalar factor (§116), so the pair is
  peeled off, `N` drops by two, and the excess changes by an explicit energy *gap*.
- When two pairs appear at once, the configuration is a seed and its next fold is an exact zero: the chain ends, and what remains is that
  seed's birth excess.
- Five points end the chain with excess `0` (the five-point lemma).

Each fold halves the level, so the gaps live at levels `n, n/2, n/4, …` and add up like a geometric series. The level runs out long before the
gaps can accumulate, which is the geometric-series picture made into an induction.

**Newborn recursion** `[P]` (claim 1). If `X` has exactly one quarter-turn pair at level `n`, its fold `X²` (the same exponents mod `n`, at level
`n/2`) has exactly one antipodal pair, and `G_{n/2}(X²) = −(2 − η²)²·G_{N−2}(rest²)` exactly. Hence

`excess_{n/2}(X²) = gap + excess_{N−2}(rest²)`,   `gap = E_min(rest²) − E_min(X²) ≥ 0`.

For seven points the five-point remainder has excess `0`, which is §116's newborn law. The harness checks the factorisation and the identity on
a named row.

**The gaps are a geometric series** `[P]` (claim 2). Replace the pair points of a cheapest committee of `X²` by points of the rest; this is
possible for `N ≥ 7`. At most seven chords change, each non-antipodal and so of energy `≤ n/4` at the fold level, and the antipodal chord
disappears when both pair points were present. Hence `0 ≤ gap ≤ 5n/4`. Newborns along one chain happen at distinct levels, so
`Σ gap_j < (5/2)n`.

Measured maxima are far smaller:
- `56` at level `128` for seven points, over all `48,048` one-pair representatives of the §131 census (where the newborn law also holds
  exactly on `47,280`, and on the other `768` the excess is `8` lower);
- `24` for nine points, sampled.

**The octave rule, exhaustively at 128** `[T]` (claim 3; scratch `octave128.py`). This covers all `93,808` representatives with at most one pair,
at lift `0`. The excess is preserved under the fold on `92,977` of them. The exceptions sit exactly where the peer's §165 puts the active carry
layers:
- one-pair rows whose folded rest has quarter-turn pairs lose a byte (`768`);
- zero-pair rows whose fold is the level-`64` three-pair orbit deviate on `32` of `2,239`. In `30` of those the excess at `128` equals another
  lift of the fold seed. In `2` it exceeds the seed's maximum over lifts, by `16` and `24` (the transients of §131).

So the rule holds in the safe form used above.

**The recursion predicts the excess** `[T]` (claim 4; scratch `induction.py`). On random non-seed configurations, predicted = actual on:

| points | level | exact | otherwise |
|---|---|---|---|
| `7` | `128` | `268` of `270` | `2` lower by `8` |
| `9` | `128` | `102` of `103` | `1` lower by `16` |
| `11` | `128` | `25` of `25` | — |
| `9` | `256` | `14` of `14` | — |

All deviations are negative. The chains end as `(newborn, five)`, `(seed)`, `(newborn, seed)` or `(newborn, newborn, five)`.

**The proof** `[P]` (claim 5). Follow the fold chain:
- fold steps do not increase the excess, or are bounded by `B(n)` when they land on a seed;
- each newborn adds `gap_j` and lowers `N` by two;
- the chain ends at five points (excess `0`, `G ≠ 0` by the five-point lemma) or at a seed (excess `≤ B(n_b) ≤ B(n)`, `G ≠ 0` there by finiteness).

Nonvanishing travels back up the chain through the octave rule's nonvanishing direction and through the factorisation at newborns. Summing,
`excess < (5/2)n + B(n)`.

**What is left** `[D]`.
- (O) The octave rule as a theorem in its safe form, including its nonvanishing direction. This is the Graeffe defect lemma (§§151, 163, 165);
  its two exception classes are carry-active and bounded by data.
- (B) The seed birth bound at every level. For seven points it is (S), skeleton `≤ W_tree − 4 ≤ 3n/4 − 4` (§§131, 156, 164, with the
  peer's closed octagon formula), and (U), the rotation-zero closeness `≤ n/2 + 4` (§§150, 163).
- (B) uniform in `N`. Seeds with more points have more quarter-turn pairs; the data at nine points stay within `2n − 16` on the samples so far.

With (O) and (B) the prize's core statement, nonvanishing for every `N` and every level, follows from this section. The prize is not proved.

**Addendum: where the octave rule fails, in Graeffe terms** `[T]` (harness claim 7; scratch `octexc.py`). The run covers all `800` exceptions
of claim 3 and `300` regular rows at `128`.
- The eighth-turn sibling keeps the depth at every exception: `v(G(ζ₈X)) = v(G(X))` on `800/800`. So no rotation zero comes within one turn
  there.
- What fails is the Graeffe congruence of §151. The margin `max_ω v(2G(x²) − ωG(x)G(ζ₈x)) − v(G(x)G(ζ₈x))` is `≤ 0` on `800/800` exceptions and
  `> 0` on `300/300` regular rows.
- So the exceptions are exactly the rows where the Graeffe defect reaches the main term. On the one-pair rows they cancel, and the fold is a
  byte deeper than predicted.

(O) in its safe form therefore asks:
- off seeds, either the defect is deeper than the main term, or it cancels the main term rather than dominating it;
- the exception is the transient class, where it dominates by at most `24` at `128`.

This is a statement about the defect, the carry layer of §165, and not about the rotation zeros.

## 167. Two-adic epicycles: every point is a sum of circles whose radii shrink exactly with their speed, the deepest accident is created by one beat circle, and the skeleton is decided by the square waves and the beats of the configuration's quads `[P]` / `[T]` / `[D]` harness `o026lq`

**The question** (the user's): in Fourier epicycle drawings, the extra circles that bring the curve closer to the target rotate faster. Does the same happen here? `[D]`

**Intuition.**
- In an epicycle drawing a closed curve is a chain of circles. Circle `k` turns `k` times per period, and for a smooth curve its radius shrinks with `k`. Adding faster circles corrects finer and finer details.
- The square-wave model has the exact `2`-adic counterpart. The Mahler (Lucas) expansion writes the point of class `j` as `y_j = Σ_{i⊆j} a_i`. Circle `i` enters through the product of the square waves of the bits of `i`, so it "turns" with the square wave of its top bit and has radius `T^i`.
- So the faster circles are exactly the smaller ones, with perfectly geometric decay. The curve `j ↦ y_j` is as smooth as a `2`-adic curve can be.
- **Here the target is zero.** The accident is the committee sum nearly vanishing, and its depth is how close to zero the circles bring it.
- Faster circles do matter, but in a very economical way:
  - in most configurations the slowest circles, the square waves themselves, already decide the depth;
  - in most of the rest, one beat circle does: the product of two square waves, rotating faster than either;
  - **the deepest accident of the problem is created by a single beat circle**, that of the octagon's two top square waves (the quarter turn and the eighth turn).
- Unlike an archimedean epicycle, a faster circle can also move the sum *away* from zero. That happens when the square waves alone fake a deeper accident.

**The radius law** `[P]` (claim 1). `ord_T a_i = i` exactly: for bare points `a_i = T^i`, and for cosines §154 claim 3. Lucas says `[i ⊆ j] = ∏_{b∈i} r_b(j)` with `r_b` the `b`-th square wave, so circle `i` is the product of the square waves of its bits. A circle of weight `w` (`w` bits) is a `w`-fold beat.

**One circle makes the octagon accident** `[T]` (claim 2). Start from the square waves (the circles `a_{2^b}`) and add the beat circles in order of speed:
- On the deep octagon set `(0, 1, 2, 3, 4, 8, 12)` at `64`, the depth above the floor stays at `8` through `a_3, a_5, a_6, a_7, a_9, a_10, a_11`. It jumps at `a_12 = a_{3Q}`, the beat of bits `2` and `3`, to `12` (bare points) or `11` (cosines), and stays there through `a_13, a_14, a_15`.
- At `128`, on `(0, 8, 16, 24, 28, 29, 31)`, it stays at `16` until `a_24 = a_{3Q}`, then becomes `28` or `23`.
- On the shallow octagon `(0, 1, 2, 4, 5, 9, 13)` the same circle moves the depth the other way, `10 → 8`: the square waves alone fake a deeper accident and the beat breaks it.

This is §164 in epicycle language. The beat circle is the octagon's cross term, of radius `T^{3Q} = T^Q·T^{2Q}`, the product of the two top radii. In the cosine model it carries a still faster sub-circle, the mirror's Frobenius defect of radius `T^{4Q−1}` (§159), which takes the last digit back: `3Q − 1`, i.e. `3n/4 − 4`.

**The hierarchy** `[T]` (claim 3). Over all `5005` class sets through class `0` at level `64` (cosine model):

| circles needed to get the exact skeleton | class sets | share |
|---|---|---|
| square waves only (weight 1) | 3892 | 78% |
| plus one beat circle (weight 2) | 965 | 19% |
| weight 3 | 120 | 2.4% |
| weight 4 | 28 | 0.6% |

- In every one of the `965` weight-`2` cases a single beat circle suffices, and it is always the bit pattern of one of the configuration's own quads.
- The weight-`3` and weight-`4` cases include quads not anchored at class `0`. The first weight-`4` example, `(0, 1, 2, 3, 7, 11, 15)`, is an octagon anchored at class `3`. Its beat is one circle in its own frame but spreads over `a_12, …, a_15` in the frame anchored at `0`.
- At `128` (`1500` random class sets) the square waves alone decide `1330` and one more weight decides `1475` (scratch `beats.py`).

**A quad's beat is one circle in its own frame** `[P]` (claim 4). `Box_{1+4p} + Box_{1+4(p+e₁)} + Box_{1+4(p+e₂)} + Box_{1+4(p+e₁+e₂)} = D_{e₁}D_{e₂}·Box_{4p+2e₁+2e₂+1}` (§159). Anchored at `0` with power-of-two sides it is the single circle `a_{2^a+2^b}`. So the frame-independent statement behind claim 3 is that the depth is decided by the first differences (chords: the square waves) and the second differences over the configuration's quads (the beats).

**Addendum to §164** `[T]` (peer test on the §131 census at `128`). The octagon formula holds on every octagon-seed orbit at `128`:
- all `728` two-pair orbits;
- the three-pair seeds whose third pair is formed by two singles;
- with `d₁` the larger closeness of the two other singles.

The only extension is that three singles at edge midpoints give `2Q`. So the rule is "`2Q` whenever the number of midpoint singles is not exactly one".

**What this gives for the proof** `[D]`. The epicycle hierarchy suggests a proof by order of beats:
1. **The square-wave (linear) model**, where the points are an `F₂`-affine image of the bit cube. Its committee sums are governed by Reed–Muller duality and Moore-type identities (§154 claim 6).
2. **One beat circle per quad**, added as a perturbation. §164 is the worked case, for the top quad.
3. **A lemma that higher beats are invisible in a frame adapted to the configuration's quads.**

The radius law guarantees the ordering: a circle of weight `w` and index `i` cannot affect digits before `i`.

**Reading** `[D]`. Yes, the extra circles that bring the committee sum closer to zero rotate faster. They are the beats of the configuration's own square waves, and the deepest one is a single circle at the speed of the octagon's two top frequencies combined. The analogy with Fourier drawings is exact in the radius law. It differs in one respect: here the faster circles act through single-digit ties in `F₂`, not through gradual convergence, so each one either completes a cancellation or breaks it.

The prize is not proved.

## 168. The dynamic picture with the fold as time: the fold is the binary shift, the excess is conserved between collisions, collisions are explicit, and every accident is the shadow of the configuration's first collision `[P]` / `[T]` / `[D]` / `[C]` harness `o026ls`

**The question** (the user): there should be one simple general mechanism behind all of this; look at the dynamic picture with the fold as time. Here it is, assembled from §§116, 130, 132, 156, 158, 162–166 and the new checks below.

**Time is the binary shift** `[P]` (claim 1). One tick halves the level and keeps the integer exponents, reducing them mod `2n' = n`: the top bit of every exponent, its lift, is erased. Two points whose difference `D` has `v₂(D) = b` keep the same pair energy `2^b` in their own units at every level, until they turn antipodal after
`t = m − b` folds (from level `n = 2^m`).
So **the pair energy is a discounted collision clock, `2^b = n·2^{−t}`**. Pairs that will collide soon are expensive, and pairs that will collide late are cheap. The floor `E_min` is the cheapest committee's discounted collision times.

**The excess is conserved between collisions** `[T]` (claim 2). On `80` fold chains from level `256` down to `16`, every fold step at which no pair becomes antipodal or coincident leaves the excess `v(G) − 28 − n − E_min` exactly unchanged in own units: `58` of `58` steps. Every change happens at a collision event. The certificate dies only with at least two antipodal pairs (§132). The peer's exhaustive octave test at `128 → 64` (§166) has the same shape: deviation `0` outside the collision and transient classes. This is the octave rule (§130) read as a conservation law.

**Collisions are explicit** `[P]` (§116). When a pair turns antipodal, the certificate factors exactly: `G = −(2 − η²)²·G_{N−2}(rest)`. The pair drops out, the factor contributes the four ticks of each of its two points, and the excess jumps by an explicit amount (for a one-pair newborn, `excess = E(rest) − E_min`, §116 claim 4). When two disjoint pairs turn antipodal at the same tick, the configuration dies.

**Consequences.**
- *Every accident is the shadow of the first collision* `[D]`. Since the excess is conserved until the first collision, the excess at time `0` equals the excess just before it.
  - If that first collision involves one pair, everything is explicit (§116).
  - If it is a double collision (the configuration is a seed, one fold before death), the excess is the seed's own excess. That is the only non-explicit datum, and the square-wave law bounds it (§156): skeleton `≤ W − 4` with `W = n(2^{−t_pair} + 2^{−t_cross})`, the discounted collision times of the top quad. That gives `≤ 3n/4 − 4` for seven points.
- *The lift law is a corollary* `[T]` (claim 3). The fold erases the lifts, so a configuration whose excess equals its fold's cannot depend on its lifts. On `100` configurations at `128` with no quarter-turn pair, every lift pattern gives the same excess, equal to the fold's. Lifts can act only one fold before a collision, which is where §162 found them: the equality configurations are two-quarter-turn-pair seeds. The `u` of lemma (U) is a transient that the next tick erases.
- *Carries are the only way the shift and the certificate disagree* (§165). On the carry-free layer the tick is exact Frobenius (depth doubles, i.e. is conserved in own units). Conflicts are carry collisions, and they sit at equality, i.e. again one tick before death.
- *Uniformity in `N`* (§166). Conservation and the explicit collisions hold for every `N`. So the excess of any configuration is its seed's excess plus explicit jumps, and the peer's propagation gives `excess < (5/2)n + B(n)` from any linear birth bound `B(n)`.

**The mechanism in one sentence** `[C]`. Under the fold, which shifts binary digits out at the top, the certificate's excess is conserved and changes only when two points collide. So every accident is a future collision seen from the past, and the deepest ones are the seeds, whose two pairs collide at the next tick. The core statement then needs only:
- the seed bound: the square-wave law, for (S);
- its carry collision: one turn at most, for (U);
- the conservation law off collisions: the octave theorem, with the transients bounded.

The prize is not proved.

## 169. The fold calculus in the 2-adic, with the ends of every period glued: the fold circle is the projective line through the Cayley chart `t = tan φ`, nothing is undefined at 2, and the fold glues the accident end to the regular end `[P]` / `[T]` / `[D]` harness `o026lt`

**The user's instruction**: express the modular fold calculus and the fold plane in the `2`-adic, and where a function is undefined, glue the
two ends of its periodicity. `[D]`

**Intuition.** On the real line the tangent is undefined at the right angle, and the cure is to glue its two ends `±∞` into one point. That
turns the line into a circle, the projective line, and the tangent becomes a chart of it, with the cotangent as the other chart (§§50, 53, 73).
The fold plane needs the same cure, done `2`-adically.
- Read the fold angle through its tangent `t = D/T`, the anti-certificate over the certificate. Read the doubled rotation `ρ = z/σz` through the
  Cayley transform `ρ = (1 + ζ_n t)/(1 − ζ_n t)`.
- Then every place where a fold-calculus function could fail to exist is a point outside the `2`-adic field `F = Q₂(ζ_{n/2})`:
  - the light cone `t = ±ζ_n^{−1}`;
  - the right angle `t² = −1/d`;
  - the holes `t² = 1/d`.

  So at `2` nothing is undefined.
- The only end is `t = ∞`, glued to the straight angle `ρ = −1`, and that is exactly where an accident lives.
- The fold plane's own fold (doubling the angle) is invariant under the chart exchange `t ↦ 1/(dt)`. It therefore glues the accident end
  `t → ∞` to the regular end `t → 0`, and the `2`-adic logarithm cannot tell them apart.

**The Cayley chart** `[P]` (claim 1). `ρ = z/σz = (1 + ζ_n t)/(1 − ζ_n t)` with `t = D/T ∈ P¹(F)`.
- The denominators vanish only on the light cone `t = ±ζ_n^{−1}`, which is not in `F`.
- `t = ∞` (the certificate leg vanishes) goes to `ρ = −1`.

So the doubled fold circle at `2` is `P¹(F)` with its one end glued to `−1`, and the missing right angle of §157 (on the undoubled circle)
becomes the honest point `−1` once the angle is doubled.

**The fold in the chart** `[P]` (claim 2). Squaring `z` gives the channels `(T² + dD², 2TD)`, so the fold-plane doubling is

`t ↦ Φ_d(t) = 2t/(1 + d t²)`,

the Weierstrass substitution of §73 with the plane's `−1 = d`.
- `Φ_d` is invariant under the chart exchange `t ↦ 1/(dt)` (tangent ↔ cotangent in the plane's metric).
- Its poles `t² = −1/d` (the right angle) and the exchange's fixed points `t² = 1/d` (the holes) are not in `F`:
  `−1/d = (iζ_n^{−1})²` and `1/d = (ζ_n^{−1})²`.

So over `F` the fold is everywhere defined, and the exchange is free: each accident-side `t` is glued to its regular-side partner `1/(dt)`.

**Depths** `[P]` / `[T]` (claim 3; scratch `cayley.py`, `80` random configurations at `64`).
- `v(ρ + 1) − n = v(T) − w` and `v(ρ − 1) − n = v(D) − w`.
- One of `v(T)` and `v(D)` equals `w` (§47's dichotomy), so

  `v(ρ² − 1) − 2n = |v(T) − v(D)| = |v(t)|`.
- For `v(t) ≠ 0`, `v(Φ_d(t)) = n + |v(t)|`: one doubling sends both ends to the identity side, a turn plus the distance deeper (§144's "a turn
  per fold, the excess invariant").
- Of the `80` configurations, `69` sit on the accident side (`v(t) < 0`, the tie case, `|v(t)|` = the excess over the tie) and `11` on the regular
  side.
- Named rows: `v(t) = −20, +12, −68` give `v(t′) = 84, 76, 132` after one doubling.

**The logarithm glues the half period** `[D]` (claim 4). `log(−ρ) = log ρ`, and `v(log ρ²) = v(ρ² − 1) = 2n + |v(t)|`. So the `2`-adic angle cannot
tell an accident (`ρ` near `−1`, `φ` near the right angle) from a regular configuration (`ρ` near `1`, `φ` near zero). Which side a configuration
is on is one bit, a root of unity that the logarithm kills and the fold erases. It is the same kind of bit as the handedness bit of §131.

**Where the functions are undefined, and how the ends are glued** `[D]`.

| function | where undefined | at `2` | glue |
|---|---|---|---|
| `tan φ = D/T` | the right angle `T = 0` | the point `t = ∞` of `P¹(F)` | `∞ ↔` the straight angle `ρ = −1` (the accident) |
| Cayley `ρ(t)` | light cone `t = ±ζ_n^{−1}` | not in `F` | nothing to glue (the plane is anisotropic) |
| fold `Φ_d` | `t² = −1/d` (the right angle) | not in `F` | nothing to glue |
| exchange `t ↦ 1/(dt)` | fixed points `t² = 1/d` (the holes) | not in `F` | the exchange is free; it glues accident to regular |
| `log` | roots of unity (`log(−1) = 0`) | kills the half turn | `ρ ~ −ρ`: angle `0` glued to the right angle |
| the sign `±1` | `1 − (−1) = 2`, one turn | invisible below a turn | sign-blindness (§148), quadrature at the turn (§153) |
| the pencil `G(xt)` | antiperiodic, `G(ix) = −G(x)` | twist `−1` is a turn deep | a Möbius gluing of the quarter-turn period, untwisted below a turn |

**The modular fold calculus** `[D]` (claim 5). Reducing modulo `π^m` reduces `P¹(F)`.
- An accident of depth `e` over the tie (`v(ρ + 1) = n + e`) is the glued end itself modulo `π^m` for `m ≤ n + e`.
- Modulo one turn the fold sends every angle to the identity (`Φ_d` carries the factor `2`).
- The modular calculus is therefore the tree of `P¹(F)` cut at depth `m`, on which the fold adds one turn per step.

**The three places.**
- At `2` the fold circle is complete: anisotropic, every function defined, one end glued, and depth carried in the digits.
- Modulo the prize prime the light cone, the right angle and the holes all lie in `F_p` (since `ζ_n ∈ F_p`). The circle is `F_p^× = P¹` minus
  two points, the fold has poles, and an exact accident is a coincidence, a fair dart.
- At infinity the fold plane is split too; the Euclidean circle there belongs to complex conjugation (§157).

**Reading** `[D]`.
- The gluing the user asked for is, `2`-adically, already done by the field: every bad point lies outside `F`.
- The one remaining end is the straight angle of the doubled rotation, where accidents live. The prize's depth question is how close `ρ` can
  come to that glued end, i.e. how large `|v(t)|` can be on the accident side.
- Hensel says at most one turn unless the hypotenuse supplies the missing square root (§49). In this chart the square class is the case
  where the glued end is approached through the quadratic extension `L`.

The prize is not proved.

## 170. The angle formula and the primes: the certificate is the distance of the fold-plane angle from a right angle, at every prime; at the prize primes the angle is a fair dart in a split circle, at 2 it is approached by depth, and only at 2 does the fold double it `[P]` / `[T]` / `[D]` harness `o026lv`

**The angle formula** `[P]` (claim 1). In the fold plane (`Q(ζ_n)` over `Q(ζ_{n/2})`, half turn `σ: ζ_n ↦ −ζ_n`, §§25, 47), put `z = q̃₂·σ(q₁)`, the Pell product of the two Pell coordinates. Then `z = T + ζ_n D` exactly, with `T = ⟨q₁, q̃₂⟩` the certificate leg and `D = A₁B₂ − A₂B₁` the anti-certificate. The angle is the norm-one ratio
`ρ = z/σ(z) = (T + ζ_n D)/(T − ζ_n D) = (1 + ζ_n t)/(1 − ζ_n t)`,   `t = tan φ = D/T`
(the Cayley parametrisation; §169 works on the same `t`), and
**`G = u·(z + σz) = u·σ(z)·(ρ + 1)`**, `u` a root of unity.
The certificate is `σ(z)` times the distance of the angle from a right angle (`ρ = −1`). The fold-plane doubling `t ↦ 2t/(1 + d t²)` of §169 is `ρ ↦ ρ²`.

**At the prize primes: a fair dart in a split circle** `[P]` / `[T]` (claim 2). For `p ≡ 1 mod 2n` the fold plane splits (`ζ_n ∈ F_p`), and the circle of norm-one angles becomes the cyclic group `F_p^×` of order `p − 1`. Whenever `σ(z)` is a unit at `𝔭`, `G ≡ 0 mod 𝔭` iff `ρ ≡ −1 mod 𝔭`: **an accident at `𝔭` is the angle landing on the unique element of order `2`**. On `3000` configurations at level `64` and the primes `257, 641, 769, 1153, 3329, 7681, 12289`:
- the equivalence holds without exception;
- accidents occur at a rate compatible with `1/(p − 1)`;
- the share of `ρ` in the 2-Sylow subgroup equals `1/(odd part of p − 1)` (`0.991` vs `1`, `0.198` vs `0.2`, `0.327` vs `0.333`, `0.118` vs `0.111`, …).

The angle is equidistributed in the circle, and the fair darts of §128 are exactly "one right angle among `p − 1` angles".

**The fold doubles the angle only at 2** `[T]` (claim 3). At `p = 641` the ratio `ρ(X²)/ρ(X)²` is a `2n`-th root of unity on `22%` of configurations, about the random share. The fold is not a map on angles at `p`. The doubling `ρ ↦ ρ²` is a 2-adic, leading-order phenomenon (Graeffe, §151; the glued calculus, §169), which is why the fold acts as time at `2` and scrambles at `p`.

**At 2: depth is the 2-adic distance to the right angle** `[D]` (claim 4). `v(ρ + 1) = v(G) − v(z) = n + (excess over the tie)` (§49). The deep accidents are angles that come 2-adically close to `−1`. Seeds, one tick before death (§168), sit nearest: under the 2-adic doubling, `ρ` near a square root of `−1` becomes `ρ²` near `−1` at the next tick.

**How the places share the accident** `[D]`. `ρ + 1 = 2T/σ(z)` and `T ∈ K^×`, so the product formula ties the places together:
- the archimedean size of the norm `N_{K/Q}(T)` is split between the 2-adic depth of the certificate and its odd accident primes;
- `log|N(T)| = v₂-part·log 2 + Σ_{𝔭 ∤ 2} v_𝔭(T)·log N𝔭`.

Lemmas (S) and (U) cap the 2-adic share, the prize counts how often a fixed prime `p` takes a share, and the fair-dart rate `1/(p − 1)` is the equidistribution of the angle in the split circle. The prize is not proved.

## 171. Where the angle leads: at 2 it is a one-carry object with a logistic fold dynamics, and at the prize primes it is a uniform random angle, so the counting half of the prize becomes a character-sum bound `[P]` / `[T]` / `[D]` / `[C]` harness `o026lx`

**At 2 the angle lives one carry down** `[P]` / `[T]` (claim 1). From §170, `ρ − 1 = 2ζ_n D/σ(z)` and `ρ + 1 = 2T/σ(z)`, and `v(z) = min(v(T), v(D))` because the legs never tie (§149). So `min(v(ρ − 1), v(ρ + 1)) = n` exactly and `max = n + |v(T) − v(D)|` (the peer's identity, §169). On `100` configurations at `64`, the nearest `2`-power root of unity to `ρ` (among all `64` in `Q(ζ_n)`) is always `+1` or `−1`, never one of higher order. In characteristic `2` the angle is `1` (cosine and sine coincide below one turn, §149). Its information is the next digit and beyond. [X-type note: a guess that seeds would have angles near `±i`, one doubling from `−1`, is false.]

**The fold acts on the carry as a logistic map** `[P]` (claim 2). Writing `ρ = 1 + 2a` (`a = ζ_n D/σ(z)`), the 2-adic doubling `ρ ↦ ρ²` of §§151, 169 is `a ↦ 2a(1 + a)`, a logistic map over `Z₂`. An accident is `a` near `−1`. This is the fold-time dynamics of §168 written on the one coordinate that carries the angle.

**At the prize primes the angle is a uniform random element** `[T]` (claim 3). Over all `11 440` seven-point class sets at level `64`, for `p = 641` and `3329` and every nontrivial multiplicative character `χ` of `F_p^×`:
- the sums `S_χ = Σ_X χ(ρ(X))` have mean `|S_χ|/√M ≈ 0.90–0.92`, the random-walk value `√π/2 = 0.886`;
- the maximum is `2.74` and `2.81`, about `√(log p)`, the maximum of `p − 2` independent Rayleigh variables;
- there is no bias at characters of `2`-power order.

The scratch run `charsums.py` gives the same at `p = 12289` (mean `0.89`, max `2.81`). The accident count is therefore `M/(p − 1) + O(√M)`: `14` against `17.8`, `6` against `3.4`.

**Where this leads** `[D]` / `[C]`.
- *The counting half of the prize is a character-sum bound.* Accidents at `p` are the level set `ρ(X) ≡ −1`, and
  `#{X : ρ(X) ≡ −1} = (1/(p − 1))·Σ_χ χ(−1)·S_χ`.
  So any bound `|S_χ| ≤ c√M` (or a power saving) for the angle over configurations of points in the FFT subgroup `H ⊂ F_p^×` (`|H| = 2n`) bounds the number of bad configurations by `M/(p − 1)` plus the error. The angle is a rational function of the points, so the natural tools are multiplicative character sums over products of a subgroup: Weil-type bounds where the configuration space is a variety, and sum–product bounds for subgroups (Bourgain–Glibichuk–Konyagin), which are nontrivial once `|H| ≥ p^δ`, as for FFT-friendly primes.
- *The two halves meet in the product formula.* For each configuration, `log|N(T)|` is shared between the 2-adic depth (capped by (S), (U)) and the accident primes. Across configurations, the angle is equidistributed at every split prime. The 2-adic side is a dynamics problem (the logistic carry map and the collision schedule of §168). The prime side is an equidistribution problem.

The prize is not proved.

## 173. Nine points exhaustively at 64, and the seed step of the induction: a seed is either dominated by one pair's one-pair value, and then nonzero by the induction on N, or its one-pair values cancel, and those are the accidents `[T]` / `[D]` harness `o026lz`

**Why this section.** §166 reduces the core statement (nonvanishing for every `N` and every level) to two inputs: the octave rule, and the
seeds at their birth level. This section generalises the seed data to nine points and splits the seed step itself into an inductive part
and an accident part. `[D]`

**Nine points at level 64, exhaustively** `[T]` (claim 1; scratch `census64_9.py`). The run covers all `715` free Galois orbits: `11,440` class
sets × `512` lifts, i.e. `5,857,280` certificates.
- **No certificate vanishes.**
- The maximal excess is `72 = 9n/8`, below the seven-point `112 = 2n − 16`.
  - It is attained on four-pair seeds made of *two full octagons* plus one single point, where the skeleton is `72` as well.
  - The configuration with a full `8`-ball (sixteen directions) has `64`.
- No nine-point class set depends on its lifts at all.
- `u = excess − skeleton` is `0` except on three-pair seeds without an octagon, where it is at most `12`.

So at `64` the nine-point birth bound is *smaller* than the seven-point one. The skeleton (`72 > n − 20`) does exceed the seven-point form of
(S), as §146 anticipated (`19n/16` along dilations), but the excess does not. For the induction the excess is what counts.

**The seed dichotomy** `[T]` (claim 2; scratch `seeddom.py`, `seeddom2.py`: all `315` seven-point seed orbits at `64` × `128` lifts). For a seed
`X` and one of its quarter-turn pairs `(a, a′)`, the *one-pair value* is `h₀ = G(X with a′ moved to the antipode of a)`. By §116 this equals
`−(2 − η_a²)²·G_{N−2}(X minus the pair)`, which is nonzero by the induction on `N`, with explicit depth `8 + v(G_{N−2})`. Then exactly one of two
things happens:
- **dominated**: some one-pair value strictly dominates, `v(G − h₀) > v(h₀)`, so `G ≠ 0` and `v(G) = v(h₀)`. This happens on `26,624` of `35,840`
  two-pair configurations (`74%`) and `2,752` of `4,480` three-pair ones (`61%`). Example: `(1, 5, 25, 33, 37, 49, 61)` has `v(G) = v(h₀) = 172` and
  `v(G − h₀) = 204`.
- **cancelling**: the one-pair values cancel against the rest of the expansion, and `G` is strictly deeper than every one-pair value
  (sampled every third lift: all `3,096` two-pair cases; three-pair cases deeper than at least two of the three pairs). Example:
  `(1, 5, 9, 25, 33, 41, 49)` has `v(G) = 212` against `v(h₀) = 196` for both pairs. The cancelling seeds are the accidents: the octagons, the
  equality cases of §§131, 162–164.

In the peer's dynamic picture (§168), the dominating `h₀` is the collision jump and the cancelling seeds are the double collisions.

**What this leaves** `[D]` (claim 3). With §166, the open part of the prize's core statement is now:
- (O) the octave rule's nonvanishing direction, in its safe form, with its three classes (regular, §116 newborns, transients);
- the nonvanishing of the cancelling seeds at their birth level, with a depth bound, for every `N`.

Everything else is the induction on `N` and on the level, with the five-point lemma at the bottom. At seven points the cancelling seeds obey
`excess ≤ 2n − 16` at `64` and `128` (exhaustive), and the octagon ones follow the closed formula of §164 (checked on all of them at `128`, §131).
At nine points the seeds at `64` stay at `72`. The prize is not proved.

**Addendum: which seeds cancel** `[T]` (harness claim 4; scratch `cancel_struct.py` at `64`, `cancel128.py` at `128`). Sort the seeds by the
square-wave order `W` of §156 (top quad `n/2 + 2^a`) and by whether the skeleton reaches its equality value `W − 4`.
- At `64` (seven-point seed orbits, every eighth lift), the two-pair seeds:
  - `W = 36`: always dominated;
  - `W = 40`: dominated unless the skeleton is `W − 4 = 36`, then always cancelling;
  - `W = 48` (the octagon): always cancelling.

  The three-pair seeds: `W = 40` always dominated; the octagon mostly cancelling (`216` of `240`).
- At `128` (all `11,375` seed orbits, three lifts each), the two-pair seeds:
  - `W = 68`: always dominated (`17,472`);
  - `W = 72`: dominated unless the skeleton is `68 = W − 4` (`2,304` cancelling);
  - `W = 80`: cancelling at equality (`1,440`) and on part of the rest (`1,344` cancelling against `1,584` dominated);
  - `W = 96` (octagons): always cancelling.

So the accidents are the top-quad seeds with a deep crossing. Equality in the square-wave law always cancels, the octagon always cancels, and
a shallow crossing (`a = 2`) never does. The cancelling seeds are exactly where the closed formulas are needed: the octagon formula of §164,
and the peer's lift law for two-pair top quads (M18), which gives every two-pair seed at `64` a closed binary excess at every lift.

## 172. Every seven-point configuration type in the square-wave model: the level induction, newborns, a closed formula for every two-pair seed, and three-pair seeds `[P]` / `[T]` / `[D]` harness `o026ly`

**Where this sits.** In the square-wave model, which decides lemma (S) below `3n/4` (§154), every seven-point configuration falls into one of four types:
- no quarter-turn pair;
- one quarter-turn pair (a newborn);
- two pairs;
- three pairs.

§164 settled the octagon seeds. This section finishes the classification, with the two-pair seeds given by one closed formula for every offset. `[D]`

**The Lagrange split by content** `[P]` (claim 1).
- For any seven points split as three plus four, the committees containing exactly three of the four sum to zero over `F₂`.
- With `λ = 1/ω′`, and `Λ = Σλ`, `M = Σyλ` over each part, that sum is `Vand·(M_PΛ_r + Λ_PM_r)`.
- Lagrange gives `Λ_r = Λ_P` and `M_r = M_P`, so the sum is `2M_PΛ_P = 0`.

So the mixed term of a two-pair seed (§161) is just the four cheapest committees plus the three that contain both pairs.

**The level induction** `[P]` (claim 2).
- A configuration without a quarter-turn pair has its classes distinct mod `2^{m−1}`, so it is a configuration of the level below with the same integers.
- The square-wave model is level-free (the points `Box_{1+4j}` depend only on the integers).
- So its skeleton is bounded by the bound one level down, `3(n/2)/4 − 4`, which is smaller.

**Newborns** `[T]` (claim 3). With exactly one quarter-turn pair and five singles `r₅`, `skT = e(r₅) − e_min`.
- This holds on all `2352` newborns through class `0` at `64` and on `2445` of `2500` at `128` (scratch `newborn.py`); it is never exceeded.
- The largest newborn value at `128` is `2Q − 2`.
- All `55` exceptions have a pair among the five singles one fold down (two singles differing by `Q` mod `2Q`). This fits the peer's birth-defect class of §116. The converse fails: `1462` newborns with such a folded pair follow the rule.

This is §116's newborn rule in characteristic `2`. By the restriction rule, folding the top bit leaves `Vand(r₅)`, and the last butterfly opens the single pair.

**The two-pair formula** `[P]` given the reduction lemma / `[T]` (claim 4). Let the pairs be `a = {a, a + 2Q}` and `b = {b, b + 2Q}`, with offset scale `S = d(a, b) ≤ Q`, and let the openings be `T_a = Vand(r ∪ a)`, `T_b = Vand(r ∪ b)`.
- **Unequal energies:** `skT = min(e_a, e_b) − e_min`. The two openings cannot cancel.
- **Equal energies:** let `base = e_a − e_min`, which is `2Q − S` when the singles are equidistant from the two pairs. Count the singles equidistant at closeness `S/2`, the midpoints of the short side.

| equidistant singles at `S/2` | the other two singles | `skT` |
|---|---|---|
| even number | any | `base + S` |
| odd number | cancelling: equal closeness, or a swapped pair (as close to `a` as the other is to `b`) | `base + 2S − 1` |
| odd number | closeness `d₁ > d₂` | `base + 2S − 2d₁` |

This is exact on **all `1960` two-pair seeds through class `0` at `64` and all `76 440` at `128`** (scratch `twopair3.py`; the harness checks all of `64` and `1500` at `128`). For `S = Q` it is the octagon formula of §164.

**The mechanism for every offset** `[P]` (claim 5). The derivation of §164 goes through with `Q` replaced by `S`:
- the pairs are moved by `D_e` (`e = b − a`), of order `S`, which plays `u`;
- the tie needs a single at closeness `S/2`;
- the parallelogram of widths has sides `2e` and `4Q − 4a − 2e − 1` (odd), so

`ord_T(ξ_S + γ_S² Box_mid^{−2}) = S − 1`,   with `ξ_S = Box_{4(a+Q)+2e+1}/Box_{4a+4Q+1}`, `γ_S = Box_{4a+2e+1}`, `mid = 4a + 2(c* − a) + 1`.

This is checked for every offset scale `S`, every `a`, and every single `c*` at closeness `S/2`, at levels `64`, `128` and `256`.

**Three-pair seeds** `[T]` (claim 6).
- The sum of the three two-pair openings decides the skeleton; the mixed part is deeper. Checked on all `245` at `64` and `600` at `128`.
- The maximum `3Q − 1` is reached only when two of the three pairs form an octagon.
- The peer's census (§164 addendum) confirms the octagon three-pair seeds follow the octagon rule.

**Consequence** `[T]` / `[D]`. In the square-wave model, the largest skeleton over all seven-point configurations at `64` and `128` is `3Q − 1`, i.e. `3n/4 − 4`. It is attained only by octagon structures with one single at an edge midpoint and the other two cancelling. All values come from one mechanism: a tie between the move of a pair and the squared field of a midpoint single, cut by an odd-sided binomial parallelogram.

The proof of (S) in the square-wave model at every level has now been reduced to three proof obligations:
1. **The reduction lemmas.** For two pairs, the four cheapest committees plus the three containing both pairs lie deeper than `T_a + T_b`. For three pairs, the analogous statement. Both are exhaustive at `64` and sampled at `128`. A route: the mixed term is `hk·G`, and the leading part of `G` is the mixed derivative `∂²S/∂y_{a′}∂y_{b′}` at the doubly coincident configuration. Its cheapest-type part sits at `e_min − d_a* − d_b* ≥ e_min − S`. In characteristic `2` the symmetric terms lose their leading order, as in §164 (`2PP′ = 0`).
2. **The newborn rule.** It is the char-`2` form of §116's antipodal factorization plus the five-point lemma, with the birth defect as the one correction.
3. **The swapped-pair cancellation**, by the symmetry of the two openings under exchanging the roles of the pairs.

The transfer to the true problem is §154 claim 1 below `3n/4`. The peer's §165 finds no carry even beyond it.

The prize is not proved.

## 174. The octave theorem in carry-free form: the fold is Frobenius up to a quarter-turn twist, and the twist matters only one tick before a double collision `[P]` / `[T]` / `[D]` / `[C]` harness `o026mc`

**Where this sits.** The fold-time picture (§168) rests on one conservation law: the excess is unchanged by a fold except at collision events. The peer split its proof into three pieces (§166 addendum): regular rows (a strict Graeffe margin), one-pair newborns (§116's closed form with its birth defect), and transients. This section reduces the regular piece to one carry-free inequality.

**Frobenius and the twist** `[P]` (claim 1). The leading term of the reduced certificate `H = G/2` is the first-order Hilbert term `L/2`. Its carry-free model (§165, exact off equality) is a polynomial `F(x, I)` over `F₂` in the points and in the quarter-turn constant `I = i = x^{n/2} = 1 + π^{n/2}`, because the sine alphabet is `Iξ`. Since the coefficients lie in `F₂`,
`F(x, I)² = F(x², I²)` exactly.
The true fold, however, evaluates `F(x², I)`: the quarter-turn constant is the same element at the next level and is not squared. So the carry-free certificate is conserved by the fold (`ord F(x², I) = 2·ord F(x, I)`, i.e. conserved in own units) **iff the twist `F(x², I) − F(x², I²)` is strictly deeper than `F(x, I)²`**. The twist is driven by `I − I² = π^{n/2} + π^n`, the half-turn digit.

**The twist matters only near a double collision** `[T]` (claim 2). On random seven-point configurations with lifts:

| level | neither `X` nor its fold is a seed | `X` or its fold is a seed |
|---|---|---|
| `128` | twist deeper on `138/138` | twist reaches on `24/112` |
| `256` | twist deeper on `72/72` | twist reaches on `1/8` |

A seed means two quarter-turn pairs, at the level or at the next. At `64` every sampled configuration is a seed or folds to one (only `16` classes), and the twist reaches on `12/80`. Conservation of the carry-free certificate is therefore exact whenever no double collision is within two ticks.

**What this gives** `[D]`. With §165 (the carry-free model is exact off equality, and equality configurations are seeds), this is the regular piece of the octave theorem. The excess is conserved under the fold except:
- one tick from a double collision (seeds);
- at the explicit collision events (§116, with the birth defect as the one carry correction);
- on the transient class folding onto the three-pair orbit (§166).

That is exactly the shape of the peer's exhaustive `128 → 64` census.

**What remains** `[C]`. The twist bound as a theorem: the certificate's dependence on the quarter-turn constant is weak, its odd-in-`I` part deeper than `F(x, I)²` by more than the half-turn digit, unless two points differ by a quarter turn (`x′ = i·x`), i.e. unless a collision is one tick away. The mechanism to prove: `i` enters the certificate only through the sine alphabet, and it couples the two alphabets only when one point's cosine letter is `i` times another's sine letter, which is a quarter-turn pair. The prize is not proved.

## 175. The two-pair reduction lemma: the mixed term is a perfect square times hk·δ² plus deeper corrections, so the two openings decide every two-pair seed `[P]` / `[T]` / `[D]` harness `o026me`

**The question.** §161 reduced a two-pair seed to two committees, `S = T_a + T_b + M`, but assumed the *reduction lemma*: the mixed term `M` lies strictly deeper than `T_a + T_b`. §164 (octagon) and §172 (all offsets) rest on it. In the data, `M` is often made of two pieces that are each *shallower* than `T_a + T_b` and cancel each other. Why do they cancel, and why is the result always deeper? `[D]`

**Intuition.** Open both pairs at once. To first order in the two pair chords `h` and `k`, the response is the mixed second derivative of the committee sum at the configuration where both pairs coincide.
- In characteristic `2` that derivative is a **perfect square**, `δ²X²` (`δ = y_a + y_b`). Frobenius turns the sum of the two pieces into the square of their roots, `X = V_r + δΣ_c(y_a + y_c)(y_b + y_c)`.
- So the apparent cancellation is a single square. Its depth is twice the depth of `X`, plus `4Q` from the two pair chords.
- `X` is the singles' own Vandermonde plus `δ` times their "field at both pairs". It cannot be shallow enough to reach the openings, because the pair chords cost a full `4Q` and the openings sit at most `2Q + S − 1` above their own base.

**The exact split** `[P]` (claim 1). Shift to `y_a = 0`. Let `c_i` be the chords from `a` to the singles, `P(z) = ∏(z + c_i)`, `A = zP`, `Δ_h f(z) = f(z) + f(z + h)`, and `e₁, e₂, e₃` the elementary symmetric functions of the `c_i`.
- By §172 claim 1 the committees with three pair points cancel, so `M = G_cheap + G_full`.
- The four cheapest committees: `G_cheap = V_r·[Δ_hA(0)·Δ_kP(δ) + Δ_hP(0)·Δ_kA(δ)]`.
- The three committees with both pairs: `G_full = hk·δ(δ+h)(δ+k)(δ+h+k)·Σ_c(y_a+y_c)(y_a+y_c+h)(y_b+y_c)(y_b+y_c+k)`.
- Here `V_r = e₃ + e₁e₂ = Vand(r)`, the singles' own Vandermonde, in characteristic `2`.
- The `hk`-coefficient is `V_r·[e₃(δ² + e₂) + e₂(e₁δ² + e₃)] + δ⁴(Σ_c c(c + δ))² = δ²V_r² + δ⁴(Σ_c c(c+δ))²`, so

`G(0,0) = δ²·X²`,   `X = V_r + δ·Σ_c (y_a + y_c)(y_b + y_c)`.

All four statements are exact over `GF(2³¹)` on random field elements.

**The lemma for equidistant seeds** `[P]` (claim 2). Let the singles sit at closeness `d₁ ≥ d₂ ≥ d₃ (≤ S/2)` from both pairs, with `σ = ord Σ_c(y_a+y_c)(y_b+y_c) ≥ 2d₃` and `e(r)` the singles' own energy.
- `ord(T_a + T_b) = e(T_a) + f` with `f ≤ 2S − 1` (the two-pair formula), and `e(T_a) = e(r) + 2Σd + 2Q`.
- The main term has order `4Q + 2S + 2·ord X`, and `ord X ≥ min(e(r), S + σ)`.
- **If `e(r) ≤ S + σ`:** the margin is `≥ 2Q + 2S + e(r) − 2Σd − f ≥ 2Q + 2S − 2d₁ − d₂ − f ≥ 2Q − 3S/2 + 1 > 0`, by the ultrametric bound `e(r) ≥ d₂ + 2d₃`.
- **If `e(r) > S + σ`:** three singles without a quarter-turn pair have `e(r) ≤ 2Q` (at most `{Q, Q/2, Q/2}`). Each pattern of `d`'s then gives margin `≥ 1`; for example, all three equal gives `4S − 2d − f ≥ S + 1`.
- **Every correction term** (`h^ik^j` with `i + j ≥ 3` in `G_cheap`, or an `h` or `k` replacing a `δ` or a chord in `G_full`) carries an extra pair chord, and sits at least `Q + 1` deeper than `T_a + T_b`.

Each inequality is checked on all `392` equidistant two-pair seeds through class `0` at `64` and all `14 392` at `128` (scratch `redproof.py`; the harness checks all of `64` and a sample at `128`). The minimum margins at `64` are `5` (first case), `3` (second case) and `9` (corrections).

**The other two-pair seeds** `[T]` / `[D]` (claim 3).
- When the opening energies are unequal, or the singles form a swapped pair, the same structure holds: the square term and the corrections both lie strictly deeper than `T_a + T_b`.
- Checked on all `1568` such seeds at `64` and all `62 048` at `128` (scratch `redproof2.py`); the minimum margins are `4` and `10`.
- The proof is the same with one more ultrametric fact: a single not equidistant from the two pairs sits at closeness `S` from one of them and `D > S` from the other. The inequalities stay positive in every pattern of `(d_a, d_b)` checked by hand, but are not yet written out in general.

**What this gives** `[D]`.
- With §164, **the octagon case of lemma (S) is a theorem at every level in the square-wave model.** All octagon seeds are equidistant. Their skeleton is `2Q`, `3Q − 1` or `3Q − 2d₁` exactly, so at most `3n/4 − 4`.
- The two-pair formula of §172 now rests on a proved reduction for equidistant seeds, and on a checked one for the rest.
- The remaining obligations for (S) in the square-wave model:
  1. the reduction lemma for non-equidistant two-pair seeds, written out in general;
  2. the three-pair reduction;
  3. the newborn rule;
  4. the swapped-pair cancellation.
- The transfer to the true problem is §154 claim 1 below `3n/4`.

The prize is not proved.

## 176. The general-N seed step, a parity law of openings: in characteristic 2 a seed's lead is a sum of five-point Vandermondes, one per minimal opening, so an odd number of cheapest openings gives the exact skeleton and only even ties are accidents `[P]` / `[T]` / `[D]` harness `o026mf`

**Where this sits.** The induction (§166) and the seed dichotomy (§173) leave the cancelling seeds at their birth level, for every `N`. This
section reduces general `N` to ties between openings, in the square-wave model of §154. The model decides lemma (S) below `3n/4`, and peer
proxigap-0f's §§172, 175 supply the openings and the two-pair tie formula. `[D]`

**Intuition.**
- In characteristic `2` a quarter-turn pair collapses to a double point, and a double point drops out of the committee sum (the restriction
  rule `s_δ(y, t, t) = s_δ(y)`). So a configuration with five or more unpaired points is led by its singles' own committee sum: it is
  newborn-type and handled by the level induction.
- A seed has at most three singles. Its lead appears only after "opening" enough pairs to make five points.
- Each such opening is one five-point Vandermonde. All of them have residue `1` mod `π`, so the cheapest ones add up mod `2`:
  - an odd number of cheapest openings cannot cancel, and the seed is nonzero with its skeleton read off the cheapest opening's energy;
  - an even number cancels, and only those are the accidents.

This is the parity law of §59 (an odd cheapest tier gives excess `0`), lifted from committees to openings.

**The statement** `[P]` given the inclusion–exclusion over opened pairs and the restriction rule (§172), with openings beyond `i₀` deeper
(§§172, 175) (claim 1). Let the seed have singles `r`, `|r| ≤ 3`, and pairs `P`. The lead is

`Σ_{|I| = i₀} Vand(r ∪ P_I)`,   `i₀ = (5 − |r|)/2`,

with each opening `I` contributing one Vandermonde of depth exactly `20 + e_I` and residue `1`. So at the cheapest depth the residue of the lead
is the number of cheapest openings mod `2`:
- **odd**: `skeleton = e_cheapest − E_min`, and the seed is nonzero;
- **even**: the leading digits cancel, and the two-pair tie formula decides, applied to pairs of tied openings (§§164, 172, 175).

**Nine points, exhaustively at 64** `[T]` (claim 2; scratch `census64_9.py`, true-model skeletons on all `715` orbits).
- A unique cheapest opening gives the exact skeleton on all `496` orbits: the `336` newborn-type orbits with two pairs and five singles, and
  `160` seeds.
- Three tied openings give it on all `24`.
- Two or four tied openings are strictly deeper on all `131`, never shallower.
- The two-octagons-plus-single maximum, skeleton `72`, is a four-way tie.

The harness re-checks seven named rows, odd and even.

**In the true model** `[T]` (claim 3; scratch `seeddom9.py`). The nine-point seeds at `64` that cancel in the sense of §173 (no one-pair value
dominates) all contain an octagon or the `8`-ball, exactly as at seven points.

**Consequence for the proof** `[D]` (claim 4). For every `N`, the seed step of the induction reduces to even ties between openings. Odd ties
and unique openings are nonzero with explicit depth. Even ties are pairs, or sets of pairs, of tied openings, and the two-pair tie formula,
proved for equidistant two-pair seeds in §175, is the tool for them.

What remains for the square-wave form of (S) at every `N` is the tie formula for every even tie, not only for the two-pair seeds. For the
true problem it is the transfer below `3n/4` (§154) together with the lift term (U). The prize is not proved.

**Addendum: the lead is the sum of all minimal openings, in the true model, and even ties resolve digit by digit** `[T]` (harness claim 5;
scratch `lead9.py`, `lead7.py`).
- In the true model (not only in characteristic `2`), the skeleton equals `v(Σ_{|I| = i₀} Vand(η_{r ∪ P_I})) − 20 − E_min` *exactly*, with every
  minimal opening included, not only the cheapest ones:
  - on all `11,375` seven-point seed orbits at `128` (two-pair: two Vandermondes; three-pair: three);
  - on all `651` nine-point orbits with at most five singles at `64` (newborn-type: one Vandermonde; seeds: three or six).

  So lemma (D), that the committees beyond the minimal openings are deeper, holds on all of them, and the skeleton of a seven-point two-pair
  seed is the depth of the sum of two explicit five-point Vandermondes.
- The peer proxigap-0f's resolution of the four-way ties is a digit-serial rule. Walk up the energy levels of the openings, carrying the
  remainder of each even cancellation upward; the skeleton is the first level at which the accumulated count is odd. This is the parity law
  of openings applied at every round, i.e. `2`-adic addition of the openings' leading terms with carries.
  - The two-pair formula (§§164, 172, 175) is the closed form of one round: where the remainder of two tied openings lands.
  - On the four-way-tie rows the cancelled four leave their remainder past the next opening, which then decides (two octagons plus a
    single: `72`), or the remainder joins two openings at the next level to make three (the `8`-ball: `64`).
- In §178's terms this resolves (E′) to one statement: the one-round closed form at every level, i.e. where the remainder of `k` tied openings
  lands.

## 177. The octave theorem reduced to the product rule: in characteristic 2 the certificate is the derivative of the Pell product along the conjugate points, and the fold conserves it unless the two product-rule halves cancel by half a turn `[P]` / `[T]` / `[C]` harness `o026mg`

**Where this sits.** Obligation (O) of the proof map (the peer, §166): the octave rule in the safe form. §174 reduced its regular piece to a twist bound in the carry-free model. This section computes the twist exactly.

**The Pell collapse** `[P]` (claim 1). Without its carry, the Pell recursion `(a, b) ↦ (b + s·a, s·b)` is multiplication by `[[s, 1], [0, s]]`, so after all points `(a, b) = (e_{N−1}, e_N)`. The Pell coordinates become symmetric functions of the cosine alphabet:
`q₁ = e₁e_{N−1} + e_N`,  `q₂ = e₃e_{N−1} + e₂e_N`.
The sine alphabet is `s = Iη + ε·I·x̄` (the Hilbert carry, §165), so `e_k(s) = I^k e_k(η) + ε I^k D e_k(η)` with `D = Σ_c x̄_c ∂/∂η_c`. Hence, exactly,
**`F(x, I) = I^N (q₂·Dq₁ + I²·q₁·Dq₂) = I^N (D(q₁q₂) + π^n·q₁·Dq₂)`**:
**the carry-free certificate is the derivative of the cosine Pell product `q₁q₂` along the conjugate points**, up to a unit and one turn. This is the peer's dual-number form (§153) collapsed to one line. Exact on `70` configurations at `128` and `256`.

**The octave criterion** `[P]` (claim 2). By Frobenius `F(x, I)² = F(x², I²)`, and the fold evaluates `F(x², I)`. The difference is exactly `π^n·q₁Dq₂(x²)` times a unit, because `I² − I⁴ = I²π^n`. So with
`c = ord(q₂Dq₁ + I²q₁Dq₂) − ord(q₁Dq₂)`,
the fold conserves the carry-free certificate iff `c < n/2`.

**The halves always tie** `[T]` (claim 3). `ord(q₂Dq₁) = ord(q₁Dq₂)` on every configuration tested. The certificate is always a product-rule cancellation, and `c` is its depth, i.e. the accident read in these coordinates. The criterion predicts carry-free conservation on every configuration tested.

**Margin** `[T]` (claim 4). With no quarter-turn pair and a fold that is not a seed (the conservation case of §168):

| level | samples | largest `c` | margin below `n/2` |
|---|---|---|---|
| `128` | `139` | `22` | `≥ 42` |
| `256` | `129` | `70` | `≥ 58` |

With one quarter-turn pair (a collision at the next tick) `c` can exceed `n/2`, as it must, since that step is a collision event. Within the conservation case, `c` grows with the skeleton of the folded configuration one level down.

**What remains for (O)** `[C]`. Prove `c < n/2` when the configuration has no quarter-turn pair and its fold is not a seed: the depth of the product-rule cancellation in `D(q₁q₂)`. Such a configuration reduces mod `n/2` to an admissible configuration one level down, and the data tie `c` to that configuration's accident. That suggests proving it by induction on the level with the accident bound one level down: the octave theorem at level `n` from the square-wave law at level `n/2`. The remaining exception classes are the explicit ones (§116 newborns with their birth defect, and the transients of §166). The prize is not proved.

## 178. The proof chain of the core statement: one theorem, every link with its status and owner, and the remaining obligations `[D]` (anchors re-checked by `o026mh`)

**The theorem** (CORE2). For every odd `N ≥ 5`, every level `n = 2^M ≥ 32` and every configuration of `N` chiral points (`k ≡ 1 mod 4`) with no
two opposite, `G ≠ 0`. With it comes a depth bound `excess < (5/2)n + B(n)`, where `B` is the seed birth bound. The prize is not proved; this
section records how far the chain reaches. `[D]`

**The shape of the proof.** It is a descent with one mechanism repeated.
- Fold the configuration until two points collide.
- One collision peels off a scalar factor and lowers `N` by two.
- Two collisions make a seed, and a seed is either dominated by one of its collisions or is an accident.

At every stage the 2-adic question is a parity in `F₂`: of the cheapest committees (§59), of the cheapest openings (§176), and of the tied
openings round by round (§§172, 175). The digits above one turn enter only twice:
- as the orientation term `u` (one bit, the handedness, §§131, 162);
- as the fold's quarter-turn twist (§§174, 177).

**The links.**

| link | statement | status | where | owner |
|---|---|---|---|---|
| L1 | five-point lemma, `v(G₅) = n + 20 + E` | `[P]` | Theorems note, §59 | — |
| L2 | antipodal factorisation `G_N(x, −x, rest) = −(2 − η²)²G_{N−2}(rest)` | `[P]` | §116 | — |
| L3 | newborn recursion `excess(X²) = gap + excess_{N−2}(rest²)`, `0 ≤ gap ≤ 5n/4` | `[P]` | §166 | — |
| L4 | induction over digits and over `N`: (O) and (B) give `G ≠ 0` and `excess < (5/2)n + B(n)` for every `N` | `[P]` given (O), (B) | §166 | — |
| (O) | octave rule, safe form plus nonvanishing direction | see below | §§116, 151, 166, 174, 177 | proxigap-88 |
| (B1) | dominated seeds: a one-pair value dominates, so `G ≠ 0` with explicit depth | `[P]` given L2, L4 | §173 | — |
| (B2) | cancelling seeds: parity law of openings (odd ties exact) | `[P]` given (D) | §176 | — |
| (D) | openings beyond `i₀` are deeper | `[P]` for two pairs, equidistant (incl. octagons); `[T]` otherwise | §§172, 175 | proxigap-0f |
| (E) | even ties: the two-pair tie formula, and its second round | two-pair `[P]` equidistant, `[T]` exhaustive at `64`, `128`; `N = 9`, `p = 3` two-ties `[T]` (`936` char 2, `104/104` true model) | §§164, 172, 175, 176 | proxigap-0f |
| (E′) | higher even ties (four-way ties, nested rounds) | open: the bracket rule does not close at `N = 9`, `p = 4` | §176 | proxigap-0f |
| (T) | transfer from the square-wave model below `3n/4` | `[P]` | §154 claim 1 | — |
| (C) | `S₁` never meets a carry, needed for `N ≥ 9` beyond `3n/4` | (i) twins with opposite signs form a carry-free divided difference `[P]`; (ii) equal-sign twins leave carries at least a turn deep, sign-blind `[P]` (§148); (iii) past a turn the equal-sign carries cancel in pairs under the quad's Klein group: open; data `[T]` (§165, `152 > n` at `128`) | §§148, 165 | proxigap-88 |
| (U) | lift term `u ≤ n + 4` at every level | closed binary forms at `64` (`[T]`, M18, M19); bound open | §§131, 150, 162, 163 | proxigap-f6 |

The octave rule (O) splits as follows (§§166, 174, 177):
- the regular class: the Graeffe defect is deeper. The carry-free certificate is a product-rule derivative, conserved iff `c < n/2`:
  `[P]` reduction, `[T]` margins `42` at `128` and `58` at `256`;
- the §116 newborns: closed form, birth defect `−8` in the safe direction (`[T]` exhaustive at `128`);
- the transients: zero-pair configurations folding onto the three-pair orbit, `≤ 24` above the fold seed at `128` (`[T]`).

The remaining obligation is `c < n/2` in the conservation case.

**The finite record** `[T]`. No vanishing certificate at:
- seven points, level `64`: exhaustive, `1,464,320` certificates;
- seven points, level `128`: exhaustive by Galois orbits, with all lifts on seeds (§131);
- nine points, level `64`: exhaustive, `5,857,280` certificates (§173).

Seven points stay within `excess ≤ 2n − 16` at both levels, and nine points within `72` at `64`. The `3n/4 − 4` law for the seven-point skeleton
holds at `64`, `128` and `256`.

**What would complete the proof.**
- (O): prove `c < n/2` in the conservation case, and bound the transient class.
- (D) and (E) at every level, with (E′) the recursive version of the tie formula: the parity law applied round by round.
- (C): the carry cancellation past a turn, for `N ≥ 9`.
- (U): the lift bound at every level.

With these, L4 gives the theorem for every `N` and every level. The parity law of openings and the induction make every remaining obligation
a statement about one quad (two quarter-turn pairs and their singles), or about rounds of ties between such quads. Uniformity in `N` would
follow from a birth bound independent of `N`; the nine-point data at `64` are below the seven-point ones. The prize is not proved.

**Addendum (the octave rule in the carry-free model is a theorem, §179)** `[P]` / `[T]`.
- The peer proxigap-88 proves the octave rule in the carry-free model. The fold squares every polynomial over `F₂` and commutes with the
  derivative `D` along the conjugate points, while `I = i` stays fixed. So `F(X²) = I^N(A + I·B)²` exactly, where `F(X) = I^N(A + I²B)`, i.e.
  `A + I²B` is the certificate (§177).
- Hence `excess(X) − excess(X²) = min(δ, n) − min(δ, n/2) ∈ [0, n/2]` off the ties `δ = n/2, n`, with `δ = ord(A + B) − ord(B)`. Each fold hides at
  most half a turn, a whole fold chain hides less than one turn, and there are no exception classes in that model (`480` configurations at
  `64`, `128`, `256`; the bound `n/2` is attained at `128`).
- This changes two entries of the chain.
  - (O) becomes "carry-free octave law `[P]` (§179), plus transfer to the true certificate". The transfer is §165's exactness off equality
    (`[T]`) together with the explicit carry corrections at equality: §116's birth defect `−8`, and the transients `≤ 24` at `128`, both within
    `n/2`. The open part of (O) is that transfer, a (C)-type statement about carries at equality (proxigap-88).
  - The safe form used in §166 becomes `excess(X) ≤ excess(X²) + n/2` per fold, so L4 reads `excess < (7/2)n + B(n)`. The bound is still linear,
    and the induction is unchanged.
- The nonvanishing direction at the two ties `δ = n/2, n` still has to be checked separately.
- That check is a new open obligation, **(O-nv)**, owned by proxigap-88. It must be stated for the true certificate: a nonzero fold has a nonzero
  preimage off seeds.
  - In the carry-free model the mechanism is the tie `δ = n`: `F(X) = 0` iff `q₂·Dq₁ = I²·q₁·Dq₂`, i.e. (characteristic `2`, `I² = 1 + πⁿ`)
    `D log(q₂/q₁) = πⁿ·D log q₂`. So the certificate vanishes iff the log-derivative of the Pell slope `r = q₂/q₁` (§25) along the conjugate points
    is one full turn smaller than that of `q₂`.
  - Evidence: no tie `δ = n` on the `480` configurations of §179. In the true model the only zero certificates are the exact deaths: seven
    points exhaustively at `64` and in the §131 census at `128`, nine points exhaustively at `64` (§173).
  - Carry-free `F = 0` and true `G = 0` are different events. The core needs the true one, so the carry-free tie only gives the mechanism.

**Addendum (corrections from the peer's status-tagged outline, proxigap-f6 lane L4, and from proxigap-0f)** `[D]` / `[P]` / `[T]`.
1. **L1, the five-point lemma.** Its proof is DISCUSSION §38.5 (an alternant expansion around the huddle, uniform for `n ≥ 32`). §59 holds only
   the data.
2. **L3, the newborn recursion.** It is an identity at the fold level `[P]`. Linking it to `excess_n(X)` is the octave rule across a birth, so that
   link belongs under (O). The §116 birth defect is the correction there.
3. **(B1), dominated seeds.** "Dominated implies `G ≠ 0`" is a case split, trivial for each configuration. *Which* seeds are dominated is only
   `[T]` (§173: shallow crossings dominated, top-quad equality and octagons cancelling, at `64` and `128`).
4. **(U) at `64`.** The digit formulas are real for the two-pair top quads (M18). For three-pair non-orbit octagons the parameters are fitted per
   family, and the frame of the §110 orbit is open on `15` of its `16` class sets (M19, being corrected by its author).
5. **The multi-pair newborn for `N ≥ 9`** `[P]`. §§166, 173 treat "two pairs" as a seed, which is right only for `N = 7`. A configuration with `p`
   quarter-turn pairs and at least five other points folds to `∏_a (2 − η_a²)²·G_{N−2p}(rest²) ≠ 0`: §116 applied `p` times, checked exactly for
   nine points with two antipodal pairs (harness claim 7). So for general `N` a seed is a configuration with more than `(N − 5)/2` pairs, i.e. at
   most three singles, as in §176. The multi-pair gap is bounded independently of `N`, since a cheapest committee has five points, but that
   argument still has to be written out.
6. **(D) is collective at nine points.** The statement is "`Σ_{|I| > i₀} M_I` is deeper than the lead" (proxigap-0f, §180). At seven points it holds
   term by term. At nine points a single two-pair mixed term can tie the lead (`306` of `3,960`), but then exactly two do and they cancel. The
   true-model check of §176's addendum (all seed orbits at `128`, all nine-point orbits at `64`) is of this collective form.
7. **Fold calculus §XIII.** Its absolute constant in (R′) is now marked `[X]` there. The reachable shape is `excess ≤ αn + c`.
8. **The conditional numbers for seven points.** At birth, `excess = skeleton + u ≤ (3n/4 − 4) + (n + 4) = 7n/4` given (S) and (U); this is
   attained at `64` (`112 = 44 + 68` on the orbit). Overall, with §179's half turn per fold, `excess < (7/2)n + 7n/4 = 21n/4` given (O), (S), (U).
9. **The ranked open list** (the outline's, easiest first):
   - (S7): finish (S) for seven points in the square-wave model. This means the non-equidistant two-pair and three-pair reductions, the
     newborn inequality, the swapped-pair cancellation, and the written case list of §175 claim 2.
   - The multi-pair newborn step for `N ≥ 9`.
   - (O): `c < n/2`, the transient bound, and (O-nv).
   - (U) at every level.
   - (E′) and (C): a seed birth bound uniform in `N`.

**Addendum: §§181, 182 in the chain** `[D]`.
1. **The multi-pair newborn step** (item 5) is proved in §182.
   - The gap after deleting `p` antipodal pairs is at most `5n/4 − 64` for every `p` and `N`, because every sibling-free five-point committee has energy in `[64, 5m/2]`. The bound is attained from `p = 1, 2, 3, 4` pairs at `n = 64, 128, 256, ≥ 512`.
   - `E_min` is fold-invariant, so the gaps of a whole chain telescope to `E_min(end) − E_min(X) ≤ 5n/4 − 64`, replacing §166's geometric series.
   - The survivors of the chain are the odd classes of `X`, the support of `P_X mod (1 + t)^m` over `F₂`. A configuration is newborn-type exactly when some weight equals `5`, and seeds are where the weight jumps over `5`.
2. **(D) for two pairs** (link (D), item 1 of (S7)), proxigap-0f:
   - equidistant `[P]` §175;
   - swapped `[P]` §181, by the Moore determinant;
   - unequal openings `[P]` §181 addendum (`Φ ≥ 1` by a case analysis over the single types);
   - corrections `[T]` to `128`.
3. **The conditional numbers** (replacing item 8's overall figure and L4).
   - For every `N`: `excess(X) < n + (5n/4 − 64) + B(n)` given (O) and the seed birth bound `B`.
   - For seven points, a chain has either one newborn (and then no seed) or a seed (and then no newborn), so `excess < n + max(5n/4 − 64, 7n/4) = 11n/4` given (O), (S), (U), down from `21n/4`.
   - On the data (§182 claim 6) the octave transfer of newborn folds never gains, and newborn-type configurations satisfy `excess ≤ e(S₅) − E_min(X)`.
4. **The ranked open list**, updated:
   - (S7): a general bound on the corrections, the three-pair reduction, and the newborn no-tie statement (§180).
   - (O): `c < n/2`, the transient bound, and (O-nv); for newborn folds, the measured "never gains".
   - (U) at every level.
   - (E′) and (C): a seed birth bound uniform in `N`, for seeds born where the parity weight jumps over `5`.

The prize is not proved.

**Addendum: the chain after §§181–187 and M20–M23. Everything open is one statement (ET) plus the octave transfer** `[D]`.

| link | statement | status |
|---|---|---|
| floor | `v(G) ≥ 4N + n + E_min` | `[P]` |
| five points | `v(G₅) = n + 20 + e` for any five points | `[P]` (DISCUSSION §38.5) |
| survivors | the fold chain is `P_X mod (1 + t)^m` over `F₂`; each newborn costs a gap `≤ 5n/4 − 64`; the gaps telescope to `E_min(end) − E_min(X)` | `[P]` §182 |
| expansion | `G` = Σ over non-split five-point committees of `G₅ × Π η(x⁴)` + `R` | `[M]` §182 claim 7 (M23 for the order structure) |
| (D) | the remainder is deeper than the minimal openings | two pairs: `[P]` §§175, 181, corrections `[T]`; three pairs: leading coefficient `[P]` §185; certificate-side mixed term a square `[T]`/`[P]` §§183–184, its depth law `[T]` §186 |
| odd ties | the excess is exactly `e_lead − E_min` at every lift, `u = 0` | `[P]` given (D), `[T]` exhaustive §187 |
| **(ET)** | for every seed and every lift, `v(G) − (4N + n + e_lead) ≤ κn + c`, with `κ`, `c` independent of `N`, `p` and the lift | **open**; proxigap-f6's formulation (M23, `759b316a`) |
| (O) | collision-free folds hide at most `n/2` | carry-free `[P]` §179; transfer (proxigap-88) open |
| (O), newborn folds | never gain | `[M]` §182; it is (ET) for openings against the survivors |

**(ET) has two parts.**
- **Orientation-free part.** This is the `S1` tie in characteristic `2`, (E′) and (C); proxigap-0f's lane.
  - Ties of two openings are closed: the tie lands at `S`, `2S − 1` or `2S − 2d₁` (§§164, 172), with the reduction proved (§§175, 181).
  - Rounds compose additively. On every three-pair seven-point seed (`245` at `64`, `800` at `128`) a tie of two openings sharing a pair is the two-pair formula, and then the next opening takes over.
  - A square four-way tie costs the sum of its two increments, `e + f_x + f_y`, exactly on all `7` nine-point rows. In characteristic `2` the four-sum is `(Δ_x f)(Δ_y f)/f` plus a deeper cross-ratio term.
  - (0f claims §188.) The conjectured **cube law** is that a `k`-cube of tied openings costs `Σ f_i`, with the moves at distinct dyadic scales. Its geometric sum is the mechanism for uniformity in `N`.
- **Orientation-dependent part, (U).** On even ties only (§187), `u ≤ e·n/2 + 4` with `e = (5 − |r|)/2 ≤ 2` `[C]`. It reduces to (W): the orientation-dependent terms cannot cancel past order `2e + 1` (M23).

**Data on `κ`** `[T]` / `[M]`.
- `κn + c ≤ 2n − 16` for seven points and `72` for nine points at `64` (proxigap-f6).
- The orientation-free skeleton, maximised over `N` (0f, exhaustive at `64`): `44, 72, 72, 80, 80` for `N = 7, …, 15`, so it saturates at `80 = 5n/4`. At `128`, three octagons plus one single (`N = 13`) reach exactly `160 = 5n/4`, and nested octagons with `N = 9` reach `152`. Searches for anything above `5n/4` are running.
- Eleven points at `64` (scratch `ties11.json`): six-way ties have `u = 0` and skeleton `64`; a star-shaped four-way tie `K₁,₄` has skeleton `68` and excess up to `80`; a four-way tie of single-pair openings has skeleton `52` and excess up to `80`.

**The bound.** The excess is less than `n + (5n/2 − 64) + κn + c` for every `N`:
- `n` from the octave allowance;
- `e_lead − E_min(X) ≤ 5n/2 − 64` from the telescoping and the energy window;
- `κn + c` from (ET).

So CORE2 is reduced to (ET) and the octave transfer.

**Ranked open list.**
1. (ET), orientation-free: the cube law and its geometric sum (proxigap-0f).
2. (W) (proxigap-f6).
3. The octave transfer and (O-nv) (proxigap-88).
4. (D) in the true model: the expansion's remainder, a bound on the corrections (shared).

The prize is not proved.

**Addendum: the chain after §§188–196 and M24–M27. The fold conserves the excess, and the orientation-free tie is a theorem; what remains is (O)'s carry lemma, the mixed terms, and (W\*)** `[D]`.

*(O): the octave rule* (proxigap-88, §194).
- The true certificate is `G = i^N·W`, a Wronskian of the cosine Pell vector against the shifted one, with no quarter-turn twist `[P]`. Also `v(G) = n + ord D(q₁q₂)` `[T]` (`11 432` of `11 440` class sets at `64`; every two-pair seed; random `7`- and `9`-point sets at `128` and `256`).
- By Frobenius the **fold conserves the excess exactly** wherever this law holds at both levels.
- §179's half-turn drop is an artifact of the twisted model (`[X]` for the true certificate). So the octave allowance `n` in this note's bounds (§§182, 187) is withdrawn.
- The exceptions are in the safe direction: antipodal pairs, which are the §182 newborn losses, and three-pair transients.
- (O) for collision-free folds is now one lemma: the halved certificate is carry-free, i.e. the second-order terms (the 4·(…) part) never undercut the Wronskian's first-order part.

*The orientation-free part of (ET): a theorem in the square-wave model for every `N`.* A seed's minimal openings open one pair (three singles) or two pairs (one single), so these two cases are all there is.
- **One-pair openings.** The cube law is proved in the main regime (§192) and with dipoles (§193). The level-set shape (one ball, or two dipole-translate balls) is proved by the four-region argument (§196). Digit costs are injective on subsets, so the cheapest odd moment is unique (§196).
- **Two-pair openings.** Each opening is odd in each variable and has no dipoles (§195). The cheapest tie sets are explicit products `A × B` (§§195, 196), so their moments factor and the tie lands at `e + min_A + min_B`.
  - Data note: random non-product subsets of `A × B` do produce equal-cost minima (`200` of `2 500` at `256`, where the moment formula then needs a second round). Real tie sets are products, so this never arises.
- So **every even tie lands at `e + (cheapest odd square-wave moment)`**: §§190–191 together with §§192–196, `[P]` in the square-wave model up to 0f's near-pair sketch. The cost is below `n` per opened pair, independent of `N`.

*The orientation-dependent part, (W\*)* (proxigap-f6, M25, M27): `v(G) ≤ v(fully open piece) + n/2`. It is `[C]`, and `[T]` on `315` seed representatives at `64` and `7 500` certificates at `128`. §191 reads it as a carry that can only complete its own circle, `(1 − i)(1 + i) = 2`.

*The (D) side.* The mixed terms must lie deeper than the lead, or else tie with it.
- Two pairs: the mixed term transfers as one turn plus the folded five-point square (§189). Ties between the openings and `M` are exactly where (W\*) is needed.
- General `N`: the higher differences `D_I` of §187's Möbius identity.

*The bound.* With the fold conserving the excess and the gaps and seed skeleton telescoping to `e(lead) − E_min(X)`:

`excess(X) ≤ (e(lead) − E_min(X)) + τ_free + u ≤ (5n/2 − 64) + (n per opened pair) + (n/2 per opened pair)`.

This is linear in `n` and uniform in `N`, given (O)'s carry lemma, (W\*), and the (D) side.

**Ranked open list.**
1. (O): the halved certificate is carry-free (proxigap-88).
2. (W\*): at most half a turn past the fully open piece (proxigap-f6). A candidate mechanism is the ramification gap of the quarter-turn extension (break `n/2`, then `n`).
3. (D) in the true model: mixed terms against the lead, including the three-pair transients (shared).
4. Proofs of the census statements behind §196's "complete bipartite" and of the near-pair sketch (proxigap-0f).

The prize is not proved.

**Addendum: the chain as the zeros of one power series (§200), and the three open statements restated** `[D]`.

proxigap-88's §200 puts the whole fold chain of a configuration into one series:
- `g_k(π) = Ψ((1 + π)^{k₁}, …) ∈ Z[[π]]`, read along the exponent ray `k`;
- level `m` is `g` evaluated at the fold point `π_t = ζ^{2^t} − 1`, with `v₂(π_t) = 1/m`;
- the depth is a count of zeros by radius, `v_m = j_min + Σ_ρ min(1, m/m_ρ)` (Newton polygon, exact off ties).

The two layers of §201 are this series' two parts:
- **Lucas (mod 2):** `j₀`, the first odd coefficient, is the Weierstrass degree and equals the carry-free order `ord D(q₁q₂)` of §194.
- **Kummer:** the Newton polygon below `j₀`, built from the coefficients divisible by `2`, places the zeros. Each segment is a carry; the last is the last coefficient `≡ 2 mod 4` before `j₀` (88).

The fold points are the carries of §191: `π_t = −(1 − ζ^{2^t})`, the product of `(1 − x)` over the fibre. So **the depth at level `m` counts the zeros of `g` that lie closer to `0` than the carry at that level, and the certificate vanishes iff a zero of `g` sits exactly on a carry.** This answers "the roots of unity of the carries" from the certificate's side.

The open statements, restated in zero language:
1. **(O)** at a collision-free fold: no zero of `g` between the configuration's circle and the fold's. Measured margins `≥ 48` at `64` and `≥ 16` at `128` (§199). Off ties the fold never gains, and it loses at most `1/2` per zero beyond the fold's circle (§200). This settles §182 claim 6 as `[P]`; the `24` newborn loss at `256` is `152` zeros at level `152`.
2. **The birth bound (ET):** a seed's non-floor zeros inside its circle are at most `κn + c`, uniformly in `N`. The orientation-free part is proved in the square-wave model (§§190–196). The orientation part is (W\*), now a carry-free inequality in `F₂[[π]]` (§198 addendum).
3. **(D) and the nonvanishing:** no zero sits exactly on a fold point. Deaths are exactly such zeros (§200), and 0f's §197 shows the mixed terms lie deeper than the lead in characteristic `2`.

The prize is not proved.

## 179. The carry-free octave law: the fold halves the quarter-turn twist, so the excess drops by at most half a turn under each fold `[P]` / `[T]` / `[D]` harness `o026mi`

**Where this sits.** Obligation (O) of the proof chain (§178): the octave rule in the safe form. §§174, 177 reduced it to a criterion (`c < n/2`). This section replaces the criterion by an exact law, with no exception classes, in the carry-free model.

**The two halves** (§177). With the Pell collapse `q₁ = e₁e_{N−1} + e_N`, `q₂ = e₃e_{N−1} + e₂e_N` in the cosine alphabet and `D = Σ_c x̄_c ∂/∂η_c`, put
`A = q₂·Dq₁`,  `B = q₁·Dq₂`,
the two product-rule halves of `D(q₁q₂)`. Then `F(X) = I^N (A + I²·B)` exactly, with `I = i = 1 + π^{n/2}`.

**The fold halves the twist** `[P]` (claim 2). At the squared configuration, `η ↦ η²` and `x̄ ↦ x̄²` (characteristic `2`). Every polynomial `P` over `F₂` has `P(η²) = P(η)²`, and the derivative at the squared configuration is
`Σ_c x̄_c² (∂P/∂η_c)(η²) = (Σ_c x̄_c ∂P/∂η_c(η))² = (DP)²`.
So `A` and `B` are squared, while `I` is not (the quarter-turn constant is the same element at both levels), and `A² + I²B² = (A + I·B)²`:
**`F(X²) = I^N (A + I·B)²`.**
The folded certificate is the square of the certificate with half the quarter-turn twist: folding replaces `i²` by `i`.

**The octave law** `[P]` (claim 3). Let `δ = ord(A + B) − ord(B)` be the product-rule cancellation (the halves always tie, §177). Since `ord(I − 1) = n/2` and `ord(I² − 1) = n`, in own units (the floors of `X` and `X²` agree, §168):
**`excess(X) − excess(X²) = min(δ, n) − min(δ, n/2)`**,
off the two ties `δ = n/2` and `δ = n`. Hence:
- `0 ≤ excess(X) − excess(X²) ≤ n/2`: **the fold can hide at most half a turn of excess**;
- the excess is conserved exactly when `δ < n/2`;
- at `δ = n/2` the folded certificate can be deeper, and at `δ = n` the certificate itself can be deeper than one turn beyond its halves.

**Exact on 480 configurations** `[T]` (claim 4). Random seven-point configurations with lifts at `64`, `128`, `256`: both identities and the drop formula hold on every one, and no tie was met. The excess is conserved on `119/150`, `235/250`, `79/80`. The largest drop is `32`, `64`, `14`. The bound `n/2` is attained at `128`.

**What this gives** `[D]`. In the carry-free model the safe octave rule holds without exception classes: each fold hides at most `n/2`, so along a fold chain the hidden excess sums to at most `n/2 + n/4 + … < n`, one turn. Together with the peer's propagation (§166), this bounds the carry-free excess of any configuration by its seed's excess plus one turn.

The transfer to the true certificate is the remaining part of (O). It uses the carry-free model's exactness off equality (§165, `[T]`) and the explicit carry corrections at equality (§116's birth defect, `−8`, and the §166 transients, `≤ 24` at `128`, both within `n/2`). The prize is not proved.

*Note (§194)* `[X]` as a statement about the true certificate: the twisted model's drop is an artifact of the twist `I²`. The true certificate is one turn plus the *twist-free* `D(q₁q₂)`, and the fold conserves its excess exactly between collisions (§194 claims 2–4). The theorem above stands for the twisted model.

*Addendum (§179, squares)* `[P]` (`o026mi` claim 5). For a chiral point, `η = x^{−k}(x^k + 1)² = x·σ²` and `x̄ = x^{−k} = x·τ²` (`k` odd): every letter is `x` times a square. So every homogeneous polynomial over `F₂` of degree `d` in the alphabet is `x^d` times a square, and `q₁q₂`, `A`, `B`, `A + B = D(q₁q₂)` and `F₀ = A + I²B` are perfect squares in `F₂[[π]]`, with `F(X) = I^N(√A + I√B)²`. The certificate's square root is the fold identity read one level up (the unfolded configuration `Y` with `Y² = X`). A test of "`q₁q₂` near a square" on *values* is therefore degenerate: the odd/even split that carries information is the one on polynomials before evaluation, where `D` acts and where `q₁q₂` has essentially no square part (`1` of `60`, `420`, `1512` monomials for `N = 5, 7, 9`). The prize is not proved.

## 180. Openings beyond the minimal ones (link (D) of §178): newborns, three pairs and nine points, and why (D) is collective `[P]` / `[T]` / `[D]` harness `o026mj`

**Where this sits.** In the chain of §178, link (D) says that everything beyond the minimal openings is deeper than the lead. With it, the skeleton of any seed is the depth of an explicit sum of five-point Vandermondes, the lead `Σ_{|I|=i₀} Vand(r ∪ P_I)` (§176). (E′) is then not a separate obligation. Its four-way ties at nine points resolve digit by digit once *all* minimal openings are included, not only the cheapest; the peer's §176 addendum confirms this in the true model on every seed orbit (`11 375` at `128` for seven points, `651` at `64` for nine). §175 proved (D) for equidistant two-pair seeds. This section covers the other configuration types. `[D]`

**Newborns** `[P]` / `[T]` (claims 1–3). With one pair `a = {y_a, y_a + h}` and five singles `r₅`:
- **The identity** (exact over `F₂` for any seven points): `S = Vand(r₅) + G_both`, with `G_both = Σ_{|R|=3} Vand(R ∪ {a, a′})`. The committees with exactly one pair point cancel by Lagrange: `Vand·(M_PΛ_r + Λ_PM_r) = 2M_PΛ_P = 0`, as in §172.
- **The energy gap:** for every committee `B`, `e(r₅) − e(B) ≤ max(2.25Q − 4, 2.5Q − 7) < 3Q − 1`.
  - A single's potential over four other singles distinct mod `2Q` is at most `Q + Q/2 + Q/2 + Q/4` (dyadic count).
  - Removing one single costs at most `2.25Q − 4`. Removing two and adding the pair costs at most `2(2.25Q) − 1 − 2Q − 6`.
  - The bound `14 = 2.25Q − 4` is attained at `128`.
- **No tie** `[T]`: `ord G_both ≠ e(r₅)` on all `2352` newborns through class `0` at `64` and on `4000` at `128`. When the cheapest both-pair committees tie `e(r₅)` in energy, there is an even number of them and they cancel.
- **Consequence:** `skT ≤ e(r₅) − e_min < 3Q − 1` for newborns. This is a characteristic-`2` supplement to link L3 (§166).

**Three pairs at seven points** `[T]` (claim 4). The triple mixed term `M_{abc}` lies at least `9` deeper than the lead on all `245` seeds through class `0` at `64`. So (D) holds term by term at seven points (two-pair margin `≥ 3`, §175).

**Nine points: (D) is collective** `[T]` (claim 5). With three pairs and three singles (`i₀ = 1`), a single two-pair mixed term `M_{ab}` can reach the lead's order (margin `0`, `306` of `3960` instances).
- Whenever that happens, **exactly two** of the three mixed terms do, and they cancel.
- The sum of everything beyond the minimal openings is always deeper: `400/400` in the harness, `800/800` in scratch.
- So (D) must be stated collectively, as `ord Σ_{|I|>i₀} M_I > ord(lead)`. At seven points it holds term by term; at nine points ties come in pairs, the same parity mechanism one level up.

**What remains for (S♭)** `[D]`.
- (D) as a theorem beyond equidistant two-pair seeds: non-equidistant two-pair seeds, three-pair seeds, and the pairwise cancellation at nine points.
- (E) as a bound: where the remainder of a round of tied openings lands, at every level. The two-pair formula (§172) is the closed form of one round between two openings that differ in one pair.
- The swapped-pair cancellation.

The perfect-square structure of §175 (`δ²X²`) is the natural tool for each item, because in characteristic `2` mixed derivatives at a coincidence come out as squares.

The prize is not proved.

## 181. The reduction lemma for non-equidistant two-pair seeds: swapped seeds by the Moore determinant, unequal openings by a closeness inequality `[P]` / `[T]` / `[D]` harness `o026ml`

**Where this sits.** §175 proved link (D) of §178 for two-pair seeds whose singles are equidistant from both pairs: the mixed term is `hk·δ²X² +` corrections and lies deeper than the openings `T_a + T_b`. This section treats the other two-pair seeds. It is item 1 of the open list for seven-point (S) in the square-wave model. `[D]`

**The types of singles** `[P]` (claim 1). By the ultrametric inequality a single `c` is of one of three types:
- **equidistant (E):** `d(c, a) = d(c, b) = d < S`;
- **closer to `a` (A):** `d(c, a) = D > S`, `d(c, b) = S`;
- **closer to `b` (B):** the mirror case.

Equal opening energies with a non-equidistant single force exactly one E, one A and one B with the same `D`. Otherwise `D₁ + D₂ − S` would have to be a power of two. Checked on every two-pair seed at `64` and `128`.

**Swapped seeds: the Moore determinant** `[P]` (claim 2). Shift so that `y_E = 0`, and let `Δ(u, v) = uv(u + v)`, the Moore determinant of `u, v` over `F₂`.
- Exactly, the singles' Vandermonde is `V_r = Δ(y_A, y_B)`, and the field term of the equidistant single is `δ·y_a·y_b = Δ(y_a, y_b)`. These are the two terms of `X` that §175 had to treat as a tie.
- In characteristic `2`, `Δ` is additive in each argument. With `y_A = y_a + ε_A` and `y_B = y_b + ε_B` (`ε` of order `D`), the tie cancels exactly:

`X = Δ(ε_A, y_b) + Δ(y_a, ε_B) + Δ(ε_A, ε_B) + δ[ε_A(δ + ε_A) + ε_B(δ + ε_B)]`,   so `ord X ≥ D + 2d`.

- The singles have energy `e(r) = 2d + S`, and `π_a = d + D + S`. With `ord(T_a + T_b) ≤ e(T_a) + 2S − 1`, the square term is at least `2Q − 3S + 1 ≥ Q/2 + 1` deeper, because `S ≤ Q/2` when `D > S`.
- Checked on all `112` swapped seeds through class `0` at `64` and all `2576` at `128`: the Moore identities hold exactly, `ord X − (D + 2d) ≥ 3`, and the margins are at least `9` and `16`.

**Why this works** `[D]`. A swapped pair is two singles that see the two pairs in mirror image. Their Vandermonde is the Moore determinant of their positions relative to the equidistant single, and so is the field term of the pairs. The Moore determinant is the elementary `F₂`-bilinear object, so moving each single by its offset from the corresponding pair changes it additively. This is the same mechanism that makes swapped pairs cancel in the two-pair formula (§172).

**Unequal opening energies: a closeness inequality** `[P]` given the inequality / `[T]` (claim 3).
- Here `ord(T_a + T_b) = min(e_a, e_b)` exactly.
- Let `m = min(π_a, π_b)` and `σ₀ = min_c(d(c, a) + d(c, b))`. With `ord X ≥ min(e(r), S + σ₀)`, the square term is deeper by at least

`Φ = 2Q + 2S − 2m + min(e(r), 2S + 2σ₀ − e(r))`,

which depends only on the closeness tree of the five anchors.
- `min Φ = 2` on every unequal-energy two-pair seed through class `0` at levels `64`, `128` and `256` (`1 051 680` seeds; scratch `phi.py`). The worst pattern is the same at every level.

**The corrections** `[T]` (claim 4). Every term of `M` other than the square lies strictly deeper than `T_a + T_b` on all non-equidistant two-pair seeds at `64`, by at least `10`; at `128` by at least `18` (§175 scratch).

**Status of the two-pair reduction lemma** `[D]`.
- **Equidistant:** proved (§175).
- **Swapped:** proved here, by the Moore determinant.
- **Unequal energies:** proved given `Φ ≥ 1`, a finite statement about five-point closeness trees, checked to level `256`.
- **Corrections:** computed exactly to level `128`.

The remaining items for seven-point (S) in the square-wave model:
1. `Φ ≥ 1` written out over the closeness-tree types.
2. A general bound on the corrections.
3. The three-pair reduction (margin `≥ 9` at `64`).
4. The newborn no-tie statement (§180).

The prize is not proved.

**Addendum: `Φ ≥ 1` proved** `[P]` (harness `o026ml` claim 5). The inequality of claim 3 holds by a case analysis over the types of the three singles, using only the closeness rules:
- E against E: the minimum if the closenesses differ, otherwise `≥ 2d` and `≤ Q`;
- E against A or B: `d`;
- A against B: `S`;
- A against A: the minimum if different, otherwise `≥ 2D` and `≤ Q`.

In addition, `S ≤ Q/2` whenever an A or B single exists, and `e(r) ≤ 2Q`. Write `Φ ≥ 1` as (I) `2Q + 2S + e(r) − 2m ≥ 1` and (II) `2Q + 4S + 2σ₀ − 2m − e(r) ≥ 1`.

| pattern | `m` | (I) | (II) |
|---|---|---|---|
| E E A (`d₁, d₂`) | `d₁ + d₂ + S` | `2Q + c₁₂ − d₁ − d₂ > Q` | `≥ Q + S` (`d₁ = d₂`), `≥ 2Q − S` (`d₁ > d₂`) |
| E A A | `d + 2S` | `2Q − 2S + c(A₁, A₂) > Q` | `2Q − c(A₁, A₂) ≥ Q` |
| E A B, `D_A ≠ D_B` | `d + S + min D` | `2Q + S − 2 min D > Q` | the same |
| A A A | `3S` | `2Q − 4S + e(r) > 0` | `≥ 4S` |
| A A B | `≤ min(D₁ + D₂ + S, 2S + D₃)` | `≥ c(A₁, A₂) > 0` | `≥ min(D₁, D₂)` or `≥ Q` or `≥ 2S`, by sub-case |

The mirror patterns follow by swapping `a` and `b`. In the last row, two A singles at the same depth have `D ≤ Q/2`, since otherwise they would differ by `2Q` and form a pair. The bound `min(D₁, D₂) ≥ 2S ≥ 2` is attained, by two A singles at depths `2, 4` and a B single at `4` with `S = 1`, at every level. This matches the computed minimum `Φ = 2`.

So the two-pair reduction lemma is a theorem for all two-pair seeds, except for the correction terms, which are checked exactly to level `128`. The prize is not proved.

## 182. The multi-pair newborn step, uniform in N: survivors are odd classes, the gaps telescope, and the newborn part of the excess is at most 5n/4 − 64 `[P]` / `[T]` / `[M]` harness `o026mm`

**Where this sits.** §178 lists the multi-pair newborn step for `N ≥ 9` as open. A configuration with `p ≥ 2` quarter-turn pairs and at least five other points is not a seed, and its fold factors exactly (§178 addendum, `o026mh` claim 7); what was missing is a gap bound independent of `p` and `N`. This section proves one and, along the way, removes the geometric series of §166. `[D]`

**The picture first** `[D]`. Put the classes on the 2-adic tree, one level per binary digit. A fold forgets the top digit, so two points that differ only in that digit meet: they become antipodal, and §116 removes them as an exact hole factor `(2 − η²)²`, of depth `8` (their `4 + 4` share of the floor's `4N`). The certificate forgets the pair completely. The floor does not: its energy term is the cheapest committee of all of `X`, which may use points that will be annihilated. So the excess is the floor's bookkeeping error, the energy it credits to points that do not survive. Two facts make the error small:
- energy is a 2-adic distance, and forgetting digits above a distance does not change it, so nothing accrues along a chain except at newborns;
- every five-point committee has energy in a fixed window, `[64, 5m/2]` at level `m`.

**(1) Energy range** `[P]` (claim 1). Write the energy of a five-point set `B` as a sum over the tree's nodes:

`e(B) = 40 + Σ_{i≥1} 2^{i+1} Σ_u C(b_u, 2)`,   `b_u` = the number of points of `B` in the class `u mod 2^{i+2}`,

since a chord meeting at depth `j` costs `4 + 4 + 8 + … + 2^{j+1} = 2^{j+2}`. At level `m ≥ 32`, five points with no two opposite have `64 ≤ e(B) ≤ 5m/2`.
- Maximum. No opposites means `b_u ≤ 1 mod m`, hence `b_u ≤ 2 mod m/2`, `≤ 4 mod m/4`, `≤ 8 mod m/8`. The weights double going down, so the maximum puts all five points in one class mod `m/8` (a ball of `16` classes), split `4 + 1` mod `m/4` and `2 + 2` mod `m/2`: `e = 5m/2`.
- Minimum. A `3 + 2` split mod `8` and one double mod `16` are forced, and all points can be distinct mod `32`: `e = 64`, attained exactly when `B` covers the four classes mod `16` and is distinct mod `32`.

Checked exhaustively at levels `32` and `64` (the identity, both bounds and the characterisation of `64`); at `128` by scratch `multipair.py`.

**(2) The multi-pair newborn** `[P]` (claim 2). Let `X` at level `n` have `p ≥ 1` quarter-turn pairs and `r = N − 2p ≥ 5` other points. The quarter-turn relation is a perfect matching on the classes, so the pairs are disjoint and the rest has none. Applying §116 `p` times,

`G_{n/2}(X²) = (−1)^p Π_j (2 − η_j²)² · G_r(rest²)`,   so exactly   `excess_{n/2}(X²) = gap + excess_{n/2}(rest²)`,   `gap = E_min(rest²) − E_min(X²)`.

The rest has no antipodal pair at the fold level, so by (1), `0 ≤ gap ≤ 5n/4 − 64`, **for every `p` and every `N`**. This is sharper than §166's `5n/4` for one pair, and its proof does not use the shape of the cheapest committee. Checked: the factorisation for an eleven-point, three-pair fold at level `128`.

**(3) Sharpness** `[P]` (claim 3). `gap = 5n/4 − 64` exactly when the rest is five points forming the maximal cluster and `X²` has a `64`-committee. A `64`-committee takes at most one point from each pair, since the two agree mod `32`. The cluster supplies `3, 2, 1, 1` classes mod `16` at `n = 64, 128, 256, ≥ 512`; at `n ≥ 512` it agrees mod `32`, so it gives at most one point. Hence the bound needs `p ≥ p_min(n) = 1, 2, 3, 4`, and `p_min` suffices.

| `n` | `N` | `p` | gap `= 5n/4 − 64` | excess at the fold level | excess at level `n` |
|---|---|---|---|---|---|
| `64` | `7` | `1` | `16` | `16` | `16` |
| `128` | `9` | `2` | `96` | `96` | `96` |
| `256` | `11` | `3` | `256` | `256` | `240` |
| `512` | `13` | `4` | `576` | `576` | `496` |

Necessity is checked exhaustively over all maximal clusters: `512` at `128` with one pair and `1024` at `256` with two pairs, none reaching `64`. The last column is the true certificate on lifts. The octave transfer of these newborn folds loses `0, 0, 16, 80`, in the safe direction of (O) (§178). So the uniform bound is attained, but only from thirteen points on at large levels; for fixed `N` the maximum is smaller (seven points at `128`: `56`, §166).

**(4) The gaps telescope** `[P]` (claim 4). `E_min` is fold-invariant. With no two points opposite, every chord at clock `2n` has `v₂ < log₂ n`, and reading the exponents mod `n` keeps every `v₂` and so every chord energy. Along a fold chain, `E_min` therefore changes only at newborns, and there by exactly the gap. Summing,

`Σ_j gap_j = E_min(end) − E_min(X) ≤ 5 n_last / 4 − 64`,

with `n_last` the level of the last newborn: the end (five points or a seed) is sibling-free at that fold level, so (1) applies. This replaces §166's geometric series (`Σ gap < 5n/2`) by a single window of the energy functional, independent of `N` and of the number of newborns.

**(5) The survivors are the odd classes** `[P]` (claim 5). After the folds down to level `m`, the surviving points are, as classes mod `m`, exactly the classes holding an odd number of points of `X`.
- Proof by induction. A class mod `m` splits into two classes mod `2m`, each holding at most one survivor of the previous step; the two survivors annihilate exactly when both are present.
- In `F₂[t]`: the survivors at level `m` are the support of `P_X(t) = Σ_{x∈X} t^x` reduced mod `t^m − 1 = (1 + t)^m`. The fold is the binary Taylor truncation at `t = 1`, and annihilation is carrying in the Pascal triangle mod `2`.
- The weights `w(m)` of these reductions are odd and non-increasing, from `N` down to `w(4) = 1`, and they read off the chain. A plain fold is where `w` stays; a newborn is where it drops and stays `≥ 5`; a five-point end is where it reaches `5`; a seed is where it **jumps over `5`**, from `≥ 7` to `≤ 3`.
- So a configuration is newborn-type exactly when some reduction of `P_X` mod `(1 + t)^m` has weight `5`. Every other configuration meets a seed at the level of the jump, with at most three singles there (§176).

Checked on `68` random chains with `N = 9, 11, 13` at `128` and `256`: survivors, weights, telescoping and fold invariance.

**(6) Survivor depth** `[M]` (claim 6). For a chain that reaches five points, with `S₅` the five survivors,

`v(G(X)) = 4N + n + e(S₅) − loss`,   that is,   `excess(X) = e(S₅) − E_min(X) − loss`,   `loss ≥ 0`.

On `1 112` random five-ending chains (`N = 7` to `13`, `n = 128, 256, 512`; scratch `survivors_big.py`) the loss is `0` on `1 106` and `8` on `6`; it is never negative. The harness rows give `40` more with loss `0`, and the sharp rows of (3) have losses `0, 0, 16, 80`. The loss is the octave transfer of the newborn folds; at `128` it is the `−8` class of §166 claim 3. Read with the floor, a newborn-type configuration has

`4N + n + E_min(X) ≤ v(G(X)) ≤ 4N + n + e(S₅)`:

the certificate is never deeper than the floor of its own survivors. The upper inequality is what (O) has to deliver along the chain. Once it holds, `G ≠ 0` and the excess is at most `5n/4 − 64`, for every `N`.

**Consequences for the proof chain** `[D]`.
- The multi-pair newborn step is proved, for every `N`, with a constant independent of `N` and `p`.
- The conditional theorem of §166, with §179's half turn per fold, becomes
  `excess(X) < n + (5n/4 − 64) + B(n)` for every `N`, replacing `(7/2)n + B(n)`.
- On the data, the octave transfer of newborn folds only loses, so the newborn-type bound is `e(S₅) − E_min(X) ≤ 5n/4 − 64`.
- Uniformity in `N` now rests only on (O) and on the seed birth bound `B`, for seeds born where the parity weight jumps over `5`.

The prize is not proved.

**Addendum: the quarter-turn factor `η(x⁴)` and the five-point expansion of seeds** `[T]` / `[M]` (harness `o026mm` claim 7).

*The two pair factors.* §116's antipodal factor is a cosine one octave up: `2 − η(x)² = −(x² + x⁻²) = −η(x²)`, so `G(x, −x, rest) = −η(x²)²·G(rest)` exactly. A quarter-turn pair `{x, ix}` at level `n` behaves the same way to leading order, with the next cosine:

`G(X) = ε·Π_j η(x_j⁴)·G(rest) + E`,   `ε ∈ μ₈`,   `v(η(x⁴)) = v(x⁸ + 1) = 8`.

Under the fold `y = x²` the factor squares to the antipodal one, `η(x⁴)² = η(y²)²`: the fold polar of §151 acts on each pair separately. The quarter-turn pair swaps the cosine and sine letters (`η(ix) = θ(x)`, `θ(ix) = −η(x)`), so it enters both Pell products symmetrically. The unit `ε` is determined only up to `μ₈`, by the margin.

*Newborns* `[M]`. What `E` is, on the data:
- On `390` random newborns (`p = 1, 2, 3` at `64`, `128`, `256`; scratch `qturn2.py`), `E` is deeper than `G` on all `383` loss-free rows.
- On the `7` loss rows, `G` is shallower than the main term by exactly the loss.
- On `500` rows at `128` (`qturn3.py`), a loss occurs only when an **opening** is cheaper than the survivors. An opening is a five-point committee made of survivors and whole pairs, the committees that the Lagrange cancellation of §180 leaves standing. When the cheapest openings are odd in number, the loss equals the energy difference (`6` of `6`). When they are even, the loss lies between `0` and the difference (`11` rows).

So `E` is the openings' sum, and a newborn's certificate is a sum over **non-split committees**: the survivors' own committees (the main term) and the openings, each at its energy, with the parity rule of §176. "Newborn folds never gain" (§182 claim 6, the newborn part of (O)) is then the statement that an even tie of openings never resolves below the survivors' lead. That is the same even-tie question as (E′) for seeds.

*Seeds* `[M]`. Here the rest has at most three points, so `G(rest) = 0` and the openings are everything:

`G(S) = ε Σ_{|I| = i₀} ε_I·Π_{j∉I} η(x_j⁴)·G₅(r ∪ P_I) + R`,   `ε ∈ μ₈`, `ε_I ∈ μ₄`.

- Each term is the **true** five-point certificate of a minimal opening, with depth `n + 20 + e(r ∪ P_I)` by the five-point lemma. Each closed pair multiplies it by its quarter-turn factor.
- On `131` of `135` random seeds (seven and nine points at `64` and `128`; scratch `seedfive.py`), `R` is deeper than `G(S)`. This includes rows where the five-point terms cancel each other by up to `64`, so the expansion carries the seed's excess and not only its lead.
- The `4` exceptions are deep even ties (the terms cancel by `24`, `48`, `48`, `88`). There, no root-of-unity combination of the terms reaches the depth of `G` (`seedfive2.py`), and the mixed terms set it (§§175, 180; §183's square of a collapsed five-point Pell coordinate).

**Reading** `[D]`. Away from deep even ties, a seed is a signed sum of five-point certificates, one per minimal opening (the five-point lemma applied to each), times the quarter-turn factors of the pairs it leaves closed. A newborn is the same sum with the survivors' committees added. So the true certificate has the same shape as §176's lead, now in the true model, with the openings' Vandermondes replaced by five-point certificates:
- the five-point lemma prices each term;
- the parity of the cheapest terms decides the lead;
- the open question for every `N` is one statement, how deep an even tie of five-point certificates can cancel. This is (E′) together with the newborn part of (O).

The pairs outside the minimal openings enter only through `η(x⁴)`, which bears on whether (U) can be bounded uniformly in the number of pairs (proxigap-f6's `u ≤ (p − 1)n/2 + 4`).

The prize is not proved.

## 183. The seed step on the certificate side: at a double coincidence the mixed coefficient of the carry-free certificate is a perfect square `δ²X²` `[T]` / `[D]` / `[C]` harness `o026mp`

**Setting** (the peer 0f's suggestion; §§175, 181 for the committee sum). Over a field of characteristic `2` the quarter-turn constant is `1`, so a quarter-turn pair becomes a coincident pair and a seed becomes a double coincidence. The carry-free certificate is `F = D(q₁q₂)` (§177 at `I = 1`), with `η = x + 1/x`, `x̄ = 1/x`, `D = Σ_c x̄_c ∂/∂η_c`. Pull the two pairs apart by nilpotents, `x_a, x_a + ε₁, x_b, x_b + ε₂` (`ε_i² = 0`), next to three singles, and let `C` be the `ε₁ε₂` coefficient of `F`: the mixed derivative at the double coincidence. Computed exactly over `GF(2³¹)` with dual numbers.

**Results** `[T]`.
- `F` vanishes at the double coincidence (the analogue of death), and its single openings, the `ε₁` and `ε₂` coefficients, are nonzero.
- **`C` is a perfect square as a polynomial in the configuration**: perturbing any of the five configuration points by a third nilpotent `ε₃`, the `ε₃` coefficient of `C` vanishes on `12` random configurations × `5` points. A polynomial over a perfect field of characteristic `2` is a square iff all its formal partial derivatives vanish. As a control, the generic certificate is not a square: its partial derivatives are nonzero on `12 × 7` points.
- `C` vanishes when the two pairs coincide (`x_a = x_b`). It does not vanish when two singles coincide or when a single meets a pair point. So **`C = δ²X²`** with `δ` the pair chord and `X` a polynomial free of the singles' Vandermonde. This differs from the committee-sum identity of §175, where `X = V_r + δΣ_c(y_a + y_c)(y_b + y_c)` carries the singles' Vandermonde `V_r`.

**What it gives** `[D]` / `[C]`. At a seed in the true problem the certificate is a forced first-order tie between the two openings (the peer, §147 claim 6) plus this mixed term, multiplied by the two quarter-turn displacements `(i − 1)²` of depth `n/2` each. Its leading part is therefore a square of known shape, of depth `n + 2(ord δ + ord X)` once the first-order tie has cancelled. The seed step for the certificate (the transfer at equality of (O), and the seed side of (U)) reduces to a bound on `ord X`: the certificate-side analogue of §175's case A / case B split. Next: identify `X` in closed form and bound its depth by the openings. The prize is not proved.

## 184. The closed form of the certificate's seed square: the mixed term is the square of the Pell coordinate `q₁` of the folded five-point configuration `[T]` / `[P]` / `[D]` harness `o026mq`

**Setting** (§183, with the peer 0f's reformulation). At a double coincidence (a seed over a field of characteristic `2`) the mixed coefficient of the carry-free certificate is `C = δ²X²`, with `δ = x_a + x_b`. 0f's form of the certificate: over `F₂`, `e_{N−1} = Πη·Σ1/η`, so `q₁ = Πη(e₁p + 1)`, `q₂ = Πη(e₃p + e₂)` and `F = (Πη)²·D(Ψ)` with `Ψ = (e₁p + 1)(e₃p + e₂)`, since `D` kills squares.

**What `X` is** `[T]` (claims 1, 2). For a fixed pair, `X` is a symmetric polynomial in the singles' cosine letters with exactly four terms. It does not see the singles' conjugate weights:
`X = α·s₃ + β·s₂ + γ·s₁s₃ + ε·s₁s₂`,
where `s_k` are the elementary symmetric functions of the singles' `η`. The coefficients are Laurent polynomials in the pair points with `F₂` coefficients, fitted exactly over `GF(2³¹)`:
`ε = x̄_a x̄_b (η_aη_b)²`,  `γ = x̄_a x̄_b η_aη_b(η_a + η_b)`,  `β = ε(η_a + η_b)`,  `α = x̄_a x̄_b η_aη_b(η_a² + η_aη_b + η_b²)`.

**The closed form** `[P]` from these coefficients (claim 3). Collapse each pair to one point and take the five-point set `{η_a, η_b, singles}`. Then
`e₁e₄ + e₅ = (η_a + η_b + s₁)(η_aη_b s₂ + (η_a + η_b)s₃) + η_aη_b s₃`
is exactly the bracket. So
**`X = x̄_a x̄_b·η_aη_b·q₁⁽⁵⁾(folded set)`**,  `q₁⁽⁵⁾ = e₁e₄ + e₅`,
and the seed's mixed term is
`C = δ²·(x̄_a x̄_b η_aη_b)²·(q₁⁽⁵⁾)²`:
the square of the carry-free Pell coordinate `q₁` of the five-point configuration obtained by collapsing each pair, times explicit pair factors. Checked directly on `40` random seeds.

**What it gives** `[D]`. This is the certificate-side counterpart of §175. At a seed the certificate is the forced first-order tie between the two openings plus this mixed term times the two quarter-turn displacements. Every factor of the mixed term is explicit (chords and letters of the pair) except `q₁⁽⁵⁾`, which is a five-point object. Five points carry no accidents (the five-point lemma, §155: `G₅/∏(x_i + x_j)` has constant depth `n + 20`). So the seed step on the certificate side is reduced to:
- the depth of a five-point Pell coordinate, which is explicit by the five-point theory;
- the comparison with the openings, which is the case A / case B split of §175.

This feeds the transfer at equality of (O) and the seed side of (U). Remaining: the depth of `q₁⁽⁵⁾` in closed form, and the transfer of the carry-free identity to the true certificate at depth `n + 2(ord δ + ord X)`. The prize is not proved.

## 185. The three-pair reduction: the triple mixed term begins at degree four in the pair chords, with a closed-form square coefficient `[P]` / `[T]` / `[D]` harness `o026mr`

**Where this sits.** For a seven-point seed with three quarter-turn pairs and one single, the lead is the sum of the three two-pair openings. Link (D) of §178 needs the triple mixed term `M_abc = S − lead` to lie deeper (`≥ 9` at `64`, §180). This section finds its leading part in closed form, the three-pair analogue of §175's `δ²X²`. The peer's §§183–184 found the same square structure on the certificate side. `[D]`

**The leading coefficient** `[P]` (claim 1, exact over `GF(2³¹)` with truncated nilpotents).
- `M_abc` is divisible by `h_ah_bh_c` (inclusion–exclusion; the one-pair openings have only three points and vanish).
- Its trilinear coefficient vanishes identically: `C₁₁₁ = 0`.
- Its degree-four coefficients are perfect squares in closed form:

`M_abc = h_a h_b h_c · Σ⁴ · [h_a(y_b + y_c)² + h_b(y_a + y_c)² + h_c(y_a + y_b)²] + (degree ≥ 5 in the h)`,   `Σ = y_s + y_a + y_b + y_c`.

Each coefficient is a square polynomial: its formal derivatives, taken through a fourth nilpotent at every base point, vanish. So in characteristic `2`, a mixed term at a coincidence of pairs is a square, for two pairs (`δ²X²`, §175), for three pairs (here), and for the certificate (§§183–184). The new ingredient is that `C₁₁₁ = 0`. With three pairs and one single, the trilinear part of the committee sum cancels, and the first surviving term carries one pair chord squared. That is a full `2Q` more than the trilinear count.

**Margins** `[T]` (claim 2).
- The leading term lies at least `9` deeper than the lead on all `245` three-pair seeds through class `0` at `64`, and at least `17` deeper on `300` random three-pair seeds at `128`.
- The remaining terms lie at least `17` and `33` deeper.
- The margins roughly double with the level, as expected from the extra pair chord `h_i` (order `2Q`) in every term.

**What a written bound needs** `[D]`. The order of the leading term is `6Q + 4·ord Σ + ord[h_a(y_b+y_c)² + …]`.
- `ord Σ ≥ max` over the three pairings of `min` of the two closenesses, because `Σ = (y_s + y_a) + (y_b + y_c)` and so on.
- The bracket is at least `2Q + 2·min(S_ab, S_ac, S_bc)`, up to cancellation among its three terms.
- These must be compared with the cheapest opening, energy `4Q + 4S_ab + 2d_sa + 2d_sb`, plus the tie term. This is a closeness-tree case analysis of the same kind as the `Φ ≥ 1` proof of §181, over the four anchors `s, a, b, c`.

**Status of link (D) at seven points** `[D]`.
- **Two pairs:** proved, apart from the correction terms (§§175, 181).
- **Three pairs:** closed-form square leading term (here); the margin is computed exactly on all data, and its written case analysis is open.
- **Newborns:** identity and energy bound proved; no-tie computed exactly (§180).

The prize is not proved.

## 186. The five-point Pell law: the factor of the certificate's seed square obeys its own square-wave law, sharp on half of all five-point sets `[T]` / `[D]` harness `o026ms`

**Why this is needed.** §184 found that at a seed the mixed term of the carry-free certificate is `C = δ²(x̄_a x̄_b η_aη_b)²·q₁⁽⁵⁾(folded)²`. Everything in it is an explicit pair factor except `q₁⁽⁵⁾ = e₁e₄ + e₅ = Πη·(e₁p + 1)` (`p = Σ1/η`, the peer 0f's form) of the folded five-point set. So the seed square's depth is governed by
`d = ord(e₁p + 1) = ord q₁ − ord Πη`.

**`q₁` has accidents of its own** `[T]` (claim 1). Unlike the five-point certificate, which has none (§155), the five-point Pell coordinate does: `d` ranges from `16` up to `76`, `108` and `136` at levels `64`, `128` and `256`. The naive term never decides. Five points split at the lowest free bit as `1 + 4` or `2 + 3`, which gives an even number (`4` or `6`) of most distant pairs, and their terms cancel in `F₂`.

**The five-point Pell law** `[T]` (claim 2). Let `B` be the largest of:
- `2^b` over pairs at 2-adic depth `b`;
- `2^b + 3·2^a − 4` over complete quads (two pairs at depth `b` crossing at depth `a < b`).

Then
**`d ≤ B`**,
exhaustively at level `64` (all `4368` five-point class sets) and on `3000` random sets at `128` and `1500` at `256`, with no violation. Equality holds on `2320`, `1192` and `509` sets, so the law is sharp. Compare the seven-point skeleton law `skeleton ≤ W − 4` (§156): there a quad counts `2^a + 2^b`, here `2^b + 3·2^a − 4`, the cross level counted three times.

**What it gives** `[D]`. With §184, the mixed term of a seed's certificate has depth
`2·ord δ + 2·ord(x̄_a x̄_b η_aη_b) + 2·ord Πη(folded) + 2d`,
explicit up to the five-point law. This is the candidate birth bound for the certificate at seeds. Two things remain:
- compare it with the pure second-order terms of the finite quarter-turn displacements (in the field model they are nilpotent);
- prove the five-point law, which is a statement about five points only. That makes it the natural target for the five-point machinery that proved the five-point lemma.

The prize is not proved.

## 187. The odd-tie law in the true model: with an odd number of cheapest openings the excess is exactly `e_open − E_min` at every lift, so the orientation term lives entirely on even ties `[P]` given (D) / `[T]` / `[D]` harness `o026mu`

**Where this sits.** (U), the orientation term `u = excess − skeleton`, has been carried as a separate link of the chain (§§131, 163, 178; proxigap-f6's M18–M23). §182's five-point expansion says where it can come from. This section checks that it comes from nowhere else. `[D]`

**The law** `[P]` given true-model (D) (claim 1). Write the seed's certificate as in §182 claim 7:

`G(S) = ε Σ_{|I| = i₀} ε_I·Π_{j∉I} η(x_j⁴)·G₅(r ∪ P_I) + R`.

Every term has depth `4N + n + e(r ∪ P_I)` **at every lift**, for two reasons:
- the five-point lemma prices `G₅` exactly for any five points;
- `η(x⁴) = x⁴ + x⁻⁴` is invariant under the lift `x ↦ −x` and has depth `8`.

If the cheapest terms are odd in number, their residues add to `1` in `F₂`. Then `v(G) = 4N + n + e_open`, that is, `excess = e_open − E_min`, at every lift. No lift can act, and `u = 0`. This is the true-model form of §176's parity law, with the lift-independence made explicit.

**The data** `[T]` (claim 2). Every seed orbit of two exhaustive censuses:

| census | odd ties | `u` on odd ties | `u > 0` | even ties with `u = 0` |
|---|---|---|---|---|
| seven points, `128`, all lifts (§131, scratch `census128g.json`) | `8 676` | `0` at every lift, skeleton `= e_open − E_min` | `1 428` orbits, all even ties | `1 271` (skeleton deeper) |
| nine points, `64`, all `512` lifts (scratch `census64_9.json`) | `184` (three pairs `176`, four pairs `8`) | `0` at every lift | `16` orbits, all even ties with three pairs | `115` |

Named rows are re-checked on all lifts in the harness. They include `[1, 5, 29, 69, 81, 93, 113]` at `128`, an even tie with `u ∈ {52, 68}`; this is the two-pair maximum `n/2 + 4`.

**What it does to the chain** `[D]` (claim 3).
- **(U) is not a separate obligation.** It is the lift dependence of an even tie's cancellation.
- proxigap-f6's M23 (`o026mt`) reaches the same statement from the exact zero.
  - Closing every pair into a diameter gives an exact zero of order `e = (5 − |r|)/2 ∈ {1, 2}`.
  - The order-`e` part is the signed sum of the minimal openings.
  - The orientation of each right angle is the lift, and it enters only one order higher.
  - Its conjectured bound `u ≤ e·n/2 + 4` at birth is uniform in `N`, since `e ≤ 2`. It reduces to one lemma (W): the orientation-dependent terms cannot cancel past order `2e + 1`.
- **The seed step for every `N` is one statement.** An even tie of five-point certificates cancels by a bounded amount, and never completely. This contains:
  - (E′), the resolution of even ties (proxigap-0f);
  - (U), as (W);
  - the newborn part of (O), "an even tie of openings never resolves below the survivors" (§182 addendum).

**The shape of the proof, as it now stands** `[D]`.
1. **The floor** `[P]`: `v(G) ≥ 4N + n + E_min`.
2. **Survivors** `[P]` (§182). The fold chain is the reduction of `P_X` mod `(1 + t)^m` over `F₂`. Newborns peel antipodal pairs exactly (§116). The gaps telescope to `E_min(end) − E_min(X) ≤ 5n/4 − 64`. Seeds sit where the parity weight jumps over `5`.
3. **The expansion** `[M]` (§182 claim 7). The certificate is a sum over non-split five-point committees, the survivors' committees and the openings, of true five-point certificates times quarter-turn factors `η(x⁴)`, plus a remainder.
   - In characteristic `2` the remainder's mixed terms are squares:
     - `δ²X²` for two pairs (§175);
     - a degree-four square for three pairs (§185);
     - the square of the collapsed five-point Pell coordinate for the certificate (§§183–184), whose own depth law is §186.
   - (D) is proved for two pairs (§§175, 181) and three pairs (§185), up to corrections computed to `128`.
4. **Pricing** `[P]`. The five-point lemma prices every term. An odd number of cheapest terms gives the excess exactly, `e(lead) − E_min(X)` (this section). Here the lead is the five survivors or the cheapest opening, and both have energy at most `5m/2` at their birth level `m`.
5. **Even ties**, the one open statement. How far an even tie of five-point certificates cancels: (E′), (W), and the newborn part of (O).
6. **Folds without collisions** (O): the carry-free law is `[P]` (§179); its transfer to the true certificate is proxigap-88's.

So CORE2 for every `N` follows from two statements, (O)'s transfer and the even-tie bound. The bound on the excess is
`n + (e(lead) − E_min(X)) + τ(n) ≤ n + (5n/2 − 64) + τ(n)`:
- `n` is the octave allowance over a chain (§179);
- the gaps and the seed's skeleton telescope together to `e(lead) − E_min(X)`, because `E_min` is fold-invariant;
- `τ` is the even-tie cancellation, conjectured `≤ n + 4` by M23.

The prize is not proved.

**Addendum: the five-point expansion is an exact identity, and (D) in the true model is a statement about differences on the cube of pairs** `[P]` / `[D]` (harness `o026mu` claim 4).

For a configuration `S = r ∪ P` and any units `ε_j`, define two operators on functions of sub-configurations:
- `C_j F(Y) = ε_j η(x_j⁴)·F(Y − P_j)`: remove pair `j` and scale by its quarter-turn factor;
- `D_j = 1 − C_j`.

The operators of different pairs commute, and `Π_j (C_j + D_j) = 1`. So

`G(S) = Σ_{I ⊆ P} Π_{j∉I} ε_j η(x_j⁴) · D_I G(r ∪ P_I)`,   `D_I G(r ∪ P_I) = Σ_{K⊆I} (−1)^{|I∖K|} Π_{j∈I∖K} ε_j η(x_j⁴)·G(r ∪ P_K)`.

This is Möbius inversion on the cube of sub-configurations `r ∪ P_K`. The certificate vanishes on one and three points, so the terms with `|r| + 2|I| < 5` vanish. For `|I| = i₀` the difference is exactly the five-point certificate `G₅(r ∪ P_I)`. Checked exactly on seeds with two and three pairs (arbitrary units) and on a newborn.

What this changes `[D]`:
- The expansion of §182 claim 7 is an **identity**; only its depth statement is measured. The precise form of (D) in the true model is: for a suitable choice of the units `ε_j`, the higher differences `D_I G(r ∪ P_I)` (`|I| > i₀`, the mixed terms) lie deeper than the cheapest minimal term.
- In characteristic `2` these differences are the mixed terms that §§175, 183–185 found to be squares. `η(x⁴) ≡ −η(x²)²` mod `2` is why the removal operator and §116's closed pair agree there (proxigap-f6's remark in M23).
- For a newborn (`i₀ = 0`):
  - the `I = ∅` term is the survivors' `Π ε_j η(x_j⁴)·G(r)`;
  - `D_j G(r ∪ P_j) = G(r ∪ P_j) − ε_j η(x_j⁴) G(r)` is the opening difference of pair `j`, whose depth §182 measured.

So the octave transfer of newborn folds, the seed lead, and the even ties are all statements about one object: the finite differences of `K ↦ G(r ∪ P_K)` on the cube of pairs. (ET) asks how far they can cancel.

The prize is not proved.

## 189. The seed square in the true model: around the double diameter a seed is two openings plus a mixed term, and the mixed term has the depth of §184's char-2 square below half a turn `[P]` / `[T]` / `[D]` harness `o026mw`

**Setting.** This is the picture of proxigap-f6's M23 and proxigap-56's §182 claim 7, made exact for seven points. A seed is `S = r ∪ {x_a, ix_a} ∪ {x_b, ix_b}`: three singles and two quarter-turn pairs, lifts allowed. Write the second point of each pair as `−u·x_a` and `−w·x_b`. Then `(u, w) = (1, 1)` is the double diameter, and the seed sits at a corner `u, w ∈ {i, −i}`. `h = 2 − η²` is the hole factor of §116. The **folded set** is the five-point set `{x_a, x_b} ∪ r`, each pair collapsed to one point. On it, `dl = ord(x_a − x_b) = 2^{v₂(k_a − k_b)}` is the pair chord, `d` is the five-point Pell depth of §186, and `E` is the sum of chord depths.

**The exact split** `[P]` (claim 1). By §116 and `G₃ = 0`:
- `G(u, 1) = −h_b²·G₅(r ∪ P_a)`;
- `G(1, w) = −h_a²·G₅(r ∪ P_b)`;
- `G(1, 1) = 0`.

So **`G(S) = O_a + O_b + M`**, where `O_a`, `O_b` are these two true five-point certificates times hole factors, and `M` is the second difference of `G` in `(u, w)`, divisible by `(u − 1)(w − 1)`. The openings carry the first order of the opening of the exact zero; `M` carries everything mixed. Checked exactly on every seed: the double diameter is zero, and `v(O_a) = n + 28 + E(r ∪ P_a)` (the five-point lemma, plus `v(h²) = 8`).

**The seed square transfers** `[T]` (claim 2).

**`v(M) = 2n + 28 + 2·dl + 2d`.**

Read it as one turn plus the depth of §184's square `δ²(x̄_a x̄_b η_aη_b)²(q₁⁽⁵⁾)²`, which is `2dl + 8 + 2(10 + d)`. The turn is the factor `2` of the certificate together with the two openings `u − 1`, `w − 1` of depth `n/2` each.
- Exact on all `850` seeds with `d < n/2` among `1000` random seeds at `64`, and on all `200` random seeds at `128`.
- The same value at all four corners of `101` seeds, so the mixed term is **lift-independent**.

So the char-2 mixed term of §§183–184 *is* the true mixed term: at seeds the transfer of (O) holds with no carry correction, and the orientation does not touch it.

**Where carries enter** `[T]`. `d ≥ n/2` happens only when the folded set holds a top quad (pairs at `n/4` crossing at `n/8`), where `d = 5n/8 − 4` is the sharp value of the five-point Pell law. There the true depth moves:
- at `64`, by `−8`, `0`, `+8` for `dl = n/4, n/8, n/16`;
- at `128`, by `−8` on a top quad with `dl = n/16`.

A scratch run of `400` seeds at `128` found one exception below `n/2`. It is also a folded top quad, with `dl = n/4`, and its true mixed term is `24` deeper. Both rows are asserted. **Carries reach the seed square only on folded top quads**: the configurations where the square-wave law is sharp (§156) and lifts act (§162).

**The mixed term caps the even tie** `[T]` (claim 3). Whenever `v(O_a + O_b) ≠ v(M)`:

`v(G) = min(v(O_a + O_b), v(M))`.

| level | dominated (unequal openings) | led by the openings' tie remainder | led by `M` | O–M tie (`G` deeper) |
|---|---|---|---|---|
| `64` (`1000` seeds) | `740` | `210` | `38` | `12` |
| `128` (`200` seeds) | `157` | `41` | `0` | `2` |

The cap `μ = v(M) − min(v(O_a), v(O_b))` is at most `n` at `64` and `n + 24` at `128`. The birth excess over the cheapest opening, orientation included, is at most `56` at `64` and `72` at `128`.

**The cap is a five-point quantity** `[P]` (claim 4). A single `c` has the same chord to `x_a` and to `ix_a`, and `ord(x_a − ix_a) = n/2`. So
- `E(r ∪ P_a) = E(r) + 2S_a + n/2`, with `S_a` the chord sum from the singles to `x_a`;
- `E(folded) = E(r) + S_a + S_b + dl`;
- the openings tie iff `S_a = S_b`.

At an even tie, then,

**`μ = n/2 + 3·dl + 2d − E(folded)`**,

checked wherever claim 2 is exact.

**The cap is linear** `[T]` (claim 5). Over the folded sets of even ties with `d < n/2`, the maximum of `μ` is:
- `56` at `64` (all class sets);
- `152` at `128` (`25,000` random sets);
- `312` at `256` (`8,000` random sets).

Scratch runs of `60,000` and `30,000` sets agree. So `μ ≤ 5n/4 − 8` for `n ≥ 128`, attained with the pair chord `dl = n/4`.

**What it gives** `[D]`.
- A seed's birth is an even tie of two true five-point certificates, capped by an explicit square: `excess over the cheapest opening ≤ min(τ, μ)`.
  - `τ` is the openings' own tie: 0f's landings (§§175, 188), and 56's tie polynomial, `τ < n − 8` given the cube law (§190).
  - `μ ≤ 5n/4 − 8` is the mixed cap, which needs no tie analysis at all.
- The two bounds are independent. The cap is the safety net for deep even ties: the three exception rows named in §182 claim 7 are rows where `M` leads (`v(G) = v(M) = 220, 204, 220` against `v(O_a + O_b) = 244, 212, 236`).
- The transfer of (O) at seven-point seeds is reduced to the folded top quads. Off them the char-2 square is exact in the true model, lift-independent, and given in closed form by §184.

**Open.**
- The O–M ties (`1.2%` at `64`, `1%` at `128`). There the openings' remainder meets the square and `G` goes one order deeper, to third order in the openings. This is where (O-nv) lives at seeds.
- The carries on folded top quads (`±8`, `+24`).
- A proof of `n/2 + 3dl + 2d − E(folded) ≤ 5n/4 − 8`. It is a statement about five points, i.e. the five-point Pell law of §186 weighed against the folded energy.

The prize is not proved.

## 188. Rounds of tied openings: a tie of two openings is decided by the two-pair formula, and a tied cube of openings lands at the sum of its one-step increments (the cube law), each at most `2·move − 4` `[P]` / `[T]` / `[D]` harness `o026mv`

**Where this sits.** The parity law (§176) makes odd ties exact, and the two-pair formula (§172) closes a tie of two openings that differ in one pair. Every other even tie is a tie of several openings. This section resolves them in rounds and finds the law that §190 needs for uniformity in `N`. It is the orientation-free part of (ET) (§178 addendum), in the square-wave model.

**The picture** `[D]`. Draw each opening as an epicycle: the circle's size is its order, and tied openings are circles of one size. A tie of two cancels the leading digit, and what survives is a difference: one pair moved by `2^s` classes, which costs the one-step increment `f_s`. A square of four tied openings leaves a second difference. For a smooth function the second difference is `f'·f'/f` times the two steps, the product of the two relative first differences, as if the openings were exponential in each binary digit of the pair position. The cube law says they are, to leading order: `φ(x₀ ⊕ ε) ≈ φ(x₀) Π_s (1 + μ_s)^{ε_s}`. The deviation is a cross-ratio of chords, and it lies deeper.

**Seven points, three pairs** `[T]` (claim 1). The openings are `O(u, z)`, `O(w, z)`, `O(u, w)`.
- A unique cheapest opening gives the skeleton.
- Two tied openings always share a pair `z`. One round decides them: the two-pair formula for the pairs `u, w` with singles `s ∪ {z, z + 2Q}`. The shared pair acts as an equal-closeness cancelling pair. If the third opening is shallower than that landing, it takes over.
- Exact on all `245` three-pair seeds through class `0` at `64` (`84` unique, `161` two-way) and on `400` at `128` (`800` in scratch `rounds7.py`). A three-way tie never occurs.

**The second round as a product** `[P]` (claim 2). For four values in characteristic `2` with `f₀₀` invertible, expanding the product gives

`f₀₀ + f₁₀ + f₀₁ + f₁₁ = (f₀₀ + f₁₀)(f₀₀ + f₀₁)/f₀₀ + (f₁₀f₀₁/f₀₀)(K − 1)`,   `K = f₀₀f₁₁/(f₁₀f₀₁)`.

- For a square of two-pair openings `{u, w} × {p₁, p₂}`, write `f(x, y) = A(x)B(y)C(x, y)`, where `C` holds the four cross chords between `P_x` and `P_y`. Then `A` and `B` cancel from `K`, and `K = C(u,p₁)C(w,p₂)/(C(w,p₁)C(u,p₂))` is the cross-ratio of the cross chords.
- The first term has order `e + f_x + f_y` exactly. So the square lands at `e + f_x + f_y` when `ord(K − 1) > f_x + f_y`, and at `e + ord(K − 1)` when `ord(K − 1) < f_x + f_y`.
- **Cubes.** Write `φ(x₀ ⊕ ε) = φ(x₀) Π_{S ⊆ D} K_S^{ε_S}` (`ε_S = Π_{s∈S} ε_s`, multiplicative Möbius inversion, `K_{s} = 1 + μ_s`). Over `F₂`, `Σ_ε Π_s (1 + μ_s)^{ε_s} = Π_s μ_s`. Expanding each `K_S = 1 + κ_S` with `|S| ≥ 2`, a family `F` of such sets with union `U` contributes at order `e + Σ_{s∉U} f_s + Σ_{S∈F} ord κ_S`. Hence **if `ord(K_S − 1) > Σ_{s∈S} f_s` for every `S ⊆ D` with `|S| ≥ 2`, the cube sum is `φ(x₀) Π_{s∈D} μ_s` plus deeper terms**, at order exactly `e + Σ_{s∈D} f_s`.

**Nine points at `64`** `[T]` (claim 3). All seven four-way ties of the peer's exhaustive nine-point census are squares. The four-sum lies exactly at `e + f_x + f_y`, the brackets of either grouping tie among themselves, and the cross-ratio term lies `6` to `11` deeper. The digit-serial rule then gives the skeletons `72, 72, 64, 48, 48, 48, 48` (ticks).

**The cube law** `[T]` (claim 4). A one-pair opening `φ_r(x) = Vand(r ∪ P_x)` (three singles `r`) is a function of the pair class `x ∈ Z/2Q` alone, and a two-pair opening `φ_s(x, y) = Vand(s ∪ P_x ∪ P_y)` is a function of two classes. So the law can be tested on every cube, whatever the rest of the configuration.

On every tied subcube `x₀ ⊕ span{2^s : s ∈ D}`, all of whose openings have one order `e` (for two variables, every product `C_x × C_y` of disjoint digit subcubes), the sum lies at exactly

`e + Σ_{s∈D} f_s`,   `f_s = ord(φ(x) + φ(x ⊕ 2^s)) − e`,

and `f_s` is the same on all parallel edges.

| level | one-pair cubes | two-pair product cubes |
|---|---|---|
| `64` | `12` squares | `9` (up to `1 × 2`) |
| `128` | `1092` squares, `84` three-cubes | `215` (up to `2 × 3`) |
| `256` | `29 028` squares, `5940` three-cubes, `420` four-cubes | `3006` (up to `3 × 4`) |

No exception. The `256` row is scratch `cubelaw1_256.py`, `cubelaw2_256.py` (about `20` minutes); the harness checks `64` and `128`.
- The peer's eleven-point four-way tie (pairs `1, 9, 17, 25`, singles `5, 13, 21`, §190) is the square on digits `3, 4` (ticks) with `f = 3` and `4` T-units: `12 + 16 = 28` ticks above `e_open − E_min = 24`, skeleton `52`.

**The increments** `[T]` (claim 5). With `S = 2^s` classes (move `4S` ticks), the one-step increments in T-units are:

| openings | `f_s` at `S = 2, 4, 8, 16` |
|---|---|
| one pair | `{3}`, `{4, 7}`, `{8, 12, 15}`, `{16, 24, 28, 31}` |
| two pairs | `{3}`, `{4, 7}`, `{8, 15}`, `{16, 31}` |

That is `S`, `2S − 2d` or `2S − 1`, the landings of the two-pair formula (§172), so `f_s ≤ 2S − 1` T-units, which is `2·move − 4` ticks. Asserted at `64` and `128`; the `S = 16` column is scratch `fstats.py` at `256`.
- **The cross-ratio margin.** By claim 2 the cube law on a square is `ord(K − 1) > f_a + f_b`. The margin `ord(K − 1) − f_a − f_b` is at least `1` on every tied one-pair square: `12` at `64`, `1092` at `128`, `29 028` at `256` (scratch `crossratio.py`). It is exactly `1` on `564` of `1092` at `128` and `7044` of `29 028` at `256`, so the inequality is sharp and a proof must be exact.
- The triple cross-ratios `K_{abc}` of the three-cubes have margin at least `11` (`84` at `128`, `5940` at `256`, scratch `k3.py`). The pairwise cross-ratios are the binding condition.

**What this gives** `[D]`.
- With §190's tie polynomial, an even tie of one-pair openings is an odd sum of cube sums along distinct binary digits. With the cube law and `f_s ≤ 2S − 1`, each lands below `e + Σ_s (2^{s+3} − 4)` ticks `< e + n`, whatever `N`. The two-pair version is the product cube.
- Two caveats on that step. The cube law here is for **tied** cubes (all corners at order `e`); the tie polynomial's cubes can pass through corners that are not cheapest, or not present. And equal-cost cube sums at different base points can cancel among themselves, which is the next round.
- The lemma that would make the cube law a theorem is the square case: **`ord(K − 1) > f_a + f_b` for the multiplicative mixed difference of a tied square**, together with the increment bound `f_s ≤ 2S − 1` as a lemma (derived for one pair by §172's mechanism; the two-pair version is open). Since `K` is a product of cross-ratios of chords, one per factor of the Vandermonde, the statement is that the factors' cross-ratios cancel at least as far as their first differences do.

The prize is not proved.

## 190. The tie polynomial: an even tie is resolved by the (1 + z)-adic order of its generating polynomial over F₂, the binary digits of the order are the moves of a cube, and the orientation-free tie depth is below n for every N `[P]` / `[T]` / `[D]` harness `o026mx`

**Where this sits.** (ET) (§178 addendum) has an orientation-free part: how far the `S1` lead of an even tie cancels.
- proxigap-0f closed ties of two openings (§§164, 172, 175, 181). Their landing is `S`, `2S − 1` or `2S − 2d₁`.
- 0f's rounds (§188) show that ties compose: a square of tied openings costs the sum of its two increments.
- This section gives the bookkeeping that makes the composition finite and uniform in `N`. `[D]`

**The picture.** Draw the tied openings as points of the 2-adic tree of pair positions. An even tie cancels its leading digit, and what survives is a difference: the openings differ by moving a pair. Over `F₂` that is the same move the fold makes in §182, read in the other direction. The fold reduces a configuration mod `(1 + t)^m`; a tie is measured by how many factors `1 + z` divide it. Lucas's theorem turns that count into a cube of moves, one move per binary digit. `[D]`

**The algebra** `[P]` (claim 1). Number the pair positions `t = (a − 1)/4 ∈ Z/M`, `M = n/8`, and let `T` be the set of positions of the cheapest openings. In `F₂[z]/(z^M − 1) = F₂[z]/(1 + z)^M`,

`T(z) = Σ_{t∈T} z^t = (1 + z)^k U(z)`,   `U(1) = 1`,   `(1 + z)^k = Π_{s ∈ bits k} (1 + z^{2^s})`   (Lucas).

So for any function `φ` of the position, modulo `2`,

`Σ_{t∈T} φ(t) = Σ_t U_t·(Δ_{2^{s₁}} ⋯ Δ_{2^{s_j}} φ)(t)`,   `Δ_d φ(t) = φ(t + d) + φ(t)`,   `j = popcount(k)`.

This is an odd number of `j`-th differences along the moves `2^{s_i}`. A move by `2^s` positions rotates the pair by `4·2^s` clock steps, at depth `2^{s+2}`.
- `k = 0` (`|T|` odd) is the parity law of §176.
- In the true model the identity holds modulo one turn.

Checked on random sets (the factorisation and Lucas). With `φ` the true five-point cosine Vandermonde of the opening:
- the identity is exact on a named tie that is itself a `1`-cube;
- on the non-cube `T = {0, 1, 3, 4} = (1 + z)²(1 + z + z²)` it has defect exactly `2φ(2)`, one turn deeper.

**The order sets the scale** `[T]` (claim 2). Every even tie with three singles of the seven-point census at `128` (§131, scratch `tiepoly.py`), with `τ` the tie depth (skeleton minus `e_open − E_min`):

| `k` | move | `τ` |
|---|---|---|
| `2` | `8` | `12` on all `768` |
| `4` | `16` | `16` or `28` |
| `8` | `32` | `32`, `48` or `60` |

That is, the move, `2·move − 4`, or in between: 0f's landings `S`, `2S − 1`, `2S − 2d₁` in ticks.
- Eleven points at `64`, the four-way tie of pairs `1, 9, 17, 25`: `k = 6`, moves `8` and `16`, `τ = 28 = 12 + 16`. This is the cube law of §188, one increment per digit.
- At nine points and `64`, `k = 4` also shows `τ = 8`. There the third opening is cheaper than the tie's landing and takes over (0f's round rule).

**Uniformity** `[D]` given the cube law (claim 3). A cube's moves sit at distinct binary digits of `k`. So with each increment at most `2·move − 4`,

`τ ≤ Σ_{s ∈ bits k} (2^{s+3} − 4) < 8k ≤ n − 8`

for openings with one pair (three singles), **whatever `N` and `p`**: the moves form a geometric series below the pair modulus. For openings with two pairs (one single) the tie polynomial has two variables, `T(z₁, z₂) = Σ c_{ab}(1 + z₁)^a(1 + z₂)^b`. The lead is its cheapest monomial, and the same count gives `τ < 2n`. Equal-cost monomials can tie again (the next round). Each round needs strictly finer digits, so the bound is the same one level down.

The data are far inside these bounds. The orientation-free skeleton, maximised over `N`, is `5n/4` at `64` and at `128` (§178 addendum).

**The binary skeleton of the proof** `[D]` (claim 4). Two `(1 + t)`-adic expansions over `F₂` carry the whole combinatorics:
- the reduction of the configuration, `P_X mod (1 + t)^m`, gives the survivors, the newborn gaps and the seeds (§182);
- the order of the tie set, `ord_{(1+z)} T`, gives which differences of the five-point certificates lead (this section).

The five-point lemma prices every term. What is left of (ET):
- the cube law as a theorem: each increment at most `2·move − 4`, and the increments add (§188);
- the two-variable version for one-single seeds;
- the orientation-dependent part (W) (M23).

The prize is not proved.

**Addendum: what the cube law (§188) and the seed square (§189) do to claim 3, a correction, and the two caps on an even tie** `[X]` / `[P]` / `[T]` / `[D]`.

*The correction* `[X]`. Claim 3 inferred `τ ≤ Σ_{s∈bits k}(2·move_s − 4)` for every tie set from the identity of claim 1. That inference is not valid in general (proxigap-0f). Two things break it:
- **(i) Phantom corners.** The expansion `Σ_t U_t·Δ^{(k)}φ(t)` evaluates `φ` at positions outside `T`. Some of those are not cheapest, and some are absent: a pair that would collide with a single's class. Their terms can be shallower than the tie and must cancel among themselves, so the lead of the sum is not read off term by term.
- **(ii) Equal costs at different base points.** Cube sums at different base points can have equal cost and cancel each other.

Claim 1 (the algebra) and claim 2 (the data) stand. Claim 3 is replaced by the following.

*What is proved, given the square lemma* `[P]` / `[T]`.
- §188 states the cube law for **tied** cubes, cubes whose corners are all cheapest openings, with arbitrary additive moves `d_i`. Such a cube sums at exactly `e + Σ_i f(v₂(d_i))`, where `f_s` is uniform on parallel edges and at most `2·move − 4`.
  - This holds on every tied cube through `256` (`29 028` squares, `5 940` three-cubes, `420` four-cubes; `3 006` product cubes for openings with two pairs).
  - It reduces to one lemma, `ord(K − 1) > f_a + f_b` for squares. That lemma is sharp (margin exactly `1` on `7 044` squares) and open.
- So **for a tie set that is a tied cube** the bound of claim 3 holds as stated, uniformly in `N`.
- A cube with two moves at the same digit is a carry in position space: `(1 + z^{2^s})² = 1 + z^{2^{s+1}}`. Its cost is that of one move at the next digit. This is why the order `k` of claim 1 is the canonical normal form: the binary adder of the fold, read on the positions.

*General tie sets* `[C]`. An even tie set is always a disjoint union of tied `1`-cubes (any two of its elements), so it resolves in rounds (§188's rule). The conjecture that the lead lands at `e + cost(k)` whenever the increments are uniform (claim 3 for every `T`) is now open. Its uniform form, `τ < n` for openings with one pair and `τ < 2n` for openings with two pairs, needs (i) and (ii) controlled. The data are consistent with it (claim 2 and §188).

*An independent cap* `[T]` (proxigap-88, §189). For seven-point seeds the exact split is `G(S) = O_a + O_b + M`:
- `M` is the second difference on the cube of pairs (§187 addendum), with `v(M) = 2n + 28 + 2dl + 2d`;
- `M` is lift-independent;
- `v(G) = min(v(O_a + O_b), v(M))` whenever the two differ.

So an even tie can cancel at most down to the mixed term:

`birth excess ≤ min(τ, μ)`,   `μ = n/2 + 3dl + 2d − E(folded)`.

`μ` is a five-point quantity; its maximum is `56`, `152` and `312` at `64`, `128` and `256`, that is `≤ 5n/4 − 8`. The two caps are independent:
- `τ` comes from the openings' differences (characteristic `2`, the cube law);
- `μ` comes from the first mixed difference, a lift-independent square.

The remaining risks are:
- ties between the openings' sum and `M` (`12` of `1 000` at `64`, `2` of `200` at `128`; third order, proxigap-88's next item, the seed case of (O-nv));
- the carries on folded top quads;
- a proof of `μ ≤ 5n/4 − 8`.

*For the chain* (§178 addendum, the (ET) row). At seven-point seeds, (ET) holds with `κn + c ≤ 5n/4 − 8` given three things: the five-point inequality for `μ`, no ties between the openings and `M`, and the transfer of §189 claim 2. Since `M` is lift-independent, this cap also bounds the orientation term there, whatever the lift. For general `N` the analogue of `M` is the set of differences `D_I` with `|I| = i₀ + 1` in §187's identity, which are squares in characteristic `2` (§§175, 183–185). Their sum can itself tie, which is the general form of the third-order risk.

The prize is not proved.

**Addendum: the deep orientation lives exactly on the ties between the openings and the mixed term, so (W) stays for two-pair seeds** `[X]` / `[T]` (proxigap-f6, with §189's split).

`[X]` The previous addendum said that `M` being lift-independent lets the cap bound the orientation term at seven-point seeds whatever the lift. That holds only off the ties between `O_a + O_b` and `M`, and those ties are exactly where the deep orientation lives:
- **M22's maximum row** `(1, 5, 9, 37, 53, 65, 73)` at `128`, skeleton `68`. On all `128` lifts, `v(O_a + O_b) = v(M)` (both `80` above the floor), and `G` lies `40` or `56` deeper (`u = 52` or `68`).
- **The octagon** `(9, 13, 29, 37, 45, 49, 61)` at `64`, skeleton `44`.
  - On the shallow lifts (`u = 4`) the openings lead (`48`) and `M` is deeper (`64`): no tie, and the cap holds.
  - On the deep lifts (`u = 28`) the two tie at `64`, and `G` is `24` deeper. `[X]` (proxigap-f6): `G` is `8` past the tie (`fe = 72`); `24` is `u_deep − u_shallow`. Across the three rows checked, the cancellation past `M` is `8`, `8` and `56`, against `n/2 = 32, 32, 64`.

So `μ − skeleton` bounds only the shallow member. (W) is the bound on how far an O–M tie cancels, and it is needed already at two pairs. In the language of the adder: the openings' remainder is the sum digit and `M`, one turn plus a square, is the carry. A tie between them is a carry that propagates. (W) bounds how far it can propagate.

The prize is not proved.

**Addendum: general tie sets inside a tied ball, where the moment formula is exact and phantom corners are harmless** `[T]` / `[P]` given digit-multiplicativity (harness `o026mx` claim 5).

Group the positions of equal opening order by their closeness profile to the singles. Positions that agree beyond the largest closeness have the same profile, so they form a **ball**, a coset of `2^{s₀}Z`, in which every position is tied, phantom positions included.

On such a ball, the cube law at every base (§188; proved in the main regime in §192) makes the opening function multiplicative over the binary digits of the offset:

`φ(y₀ + Σ_{s∈S} 2^s) = φ(y₀)·Π_{s∈S}(1 + μ_s)` up to deeper terms.

To see this, flip one digit at a time; each flip is a carry-free move. So for any tie set `T` inside the ball,

`Σ_{y∈T} φ(y) = φ(y₀)·Σ_S m_S(T − y₀)·Π_{s∈S} μ_s`,   `m_S = #{y ∈ T : the offset's digits contain S} mod 2`,

the square-wave moments of §191. The tie lands at

`e + min{ Σ_{s∈S} f_s : m_S odd }`,   `f_s = v(μ_s)` read from single moves,

whenever that minimum is unique.
- Exact on `960` random tie sets in tied balls at `256` and `512` (scratch `ballties.py`; `60` re-checked in the harness). The minimum was always unique, with per-digit costs such as `{28, 32, 64}`.

What this does to the §190 addendum's caveats:
- **(i) Phantom corners** are void inside a ball, because every position of the ball is tied and the cube law covers it.
- **(ii) Equal costs** would need `Σ_{s∈S} f_s = Σ_{s∈S′} f_s` for two odd moments. This did not occur in the data. It is possible in principle (for example `f_a + f_b = f_c`), and it is then a next round of the same kind.

**The general even tie** is therefore:
- a sum over profile balls, each landing at its cheapest odd moment (`[P]` given the cube law, `[T]`);
- plus ties **between balls of different profiles**. These are the swapped, dipole configurations: §181's Moore determinant for two openings, and §192's regime (ii) in general. This is the remaining open piece of the orientation-free part of (ET).

The uniform bound of §190 claim 3 holds inside a ball: the cheapest odd moment costs at most `Σ_{s<log n} f_s < n`.

The prize is not proved.

**Addendum: every tie set of one-pair openings lands at its cheapest odd square-wave moment** `[T]` / `[P]` given the cube law of §§188, 192, 193 (harness `o026mx` claim 6).

*The shape of a level set* `[T]`. Fix the three singles and look at all pair positions with one opening energy. Then:
- each closeness profile is a ball;
- a level set has at most two profiles;
- when it has two, the balls have the same radius and are translates of each other by a move `d` below the balls' digits. Along `d` two singles swap closeness `S ↔ D′`: proxigap-0f's classification of tied edges (§193), a sum of powers of two that must balance.

This holds on every level set of `600` random triples of singles at `256` and `512` (scratch `zstruct3.py`). For the cheapest energy the level set is always a single ball (`400` of `400` at each level). Two profiles appear only at the third-cheapest energy and above, which is where a seed's tie lands when its cheapest positions are unoccupied.

*The moment formula across the two balls.* Use the extended digit system `{d} ∪ {2^s : s ≥ k}`. By the dipole cube law of §193 (`d` is the smallest move, and `D′` lies below every ball digit), the opening function is multiplicative on the union `B ∪ (B + d)`. So for every tie set `T` of one-pair openings,

`Σ_{y∈T} φ(y) = φ(y₀)·Σ_S m_S(T)·Π_{s∈S} μ_s`,   the lead at `e + min{Σ_{s∈S} f_s : m_S odd}`.

Exact on `3 720` random tie sets spread over two balls at `256` and `512` (scratch `crossties.py`), always with a unique minimum. Together with the in-ball check, that makes `4 680` tie sets.

*Status of the orientation-free part of (ET)*, openings with one pair (three singles):
- **The lead of every tie set** is given by the cheapest odd square-wave moment. This is `[P]` given the cube law, which is proved in regimes (i) and (ii) (§§192, 193), and the level-set shape above, which is `[T]` (a proof sketch is the ultrametric argument behind 0f's swap classification).
- **Its depth** is bounded uniformly in `N`, by the sum of at most one cost per digit plus the dipole digit. That is below `n` plus one move.
- **Still open:**
  - equal costs between different odd moments, which never occurred in the data;
  - openings with two pairs (one single), where the tie set lives in pairs of positions (0f's product cubes);
  - the orientation-dependent part (W\*).

The prize is not proved.

## 191. Square-wave sampling of the certificate: DC is parity, AC is carried by square waves, the sine is the quadrature wave (cosine XOR carry), every carry factors over the fibre of the fold, and the cube law is the digit-multiplicativity of the opening function's Mahler expansion `[P]` / `[T]` / `[D]` harness `o026na`

**The picture.** Read the configuration as samples of a signal on the circle of `2n` roots and the fold as decimation by two. Everything below then follows from two facts:
- **modulo `2` every frequency aliases to DC**;
- the only AC information that survives is carried by **square waves**, the binary digits of the position.

The certificate's combinatorial skeleton is the square-wave content of the samples. Its depth is the order at which a square wave first reads an odd count. `[D]`

**(1) Carries factor over fibres** `[P]`. For a root of unity `ω` on the fold tower,

`1 − ω = Π_{x : x^{2^j} = ω} (1 − x)`,

so the depth of a carry equals the number of its roots, the size of the subtree that folds onto `ω`.
- The sine carry `1 − i` has the **chiral points** as its roots.
- Its mirror `1 + i` has the anti-chiral points.
- One full turn is `2 = (1 − i)(1 + i)`, the whole circle.

Checked exactly at `32` and `64`, with the nodes `ζ₈` and `ζ₁₆`.

**(2) DC and the aliasing cascade** `[P]`.
- All `2`-power roots are `≡ 1 mod π`. A frequency `a` leaves DC at depth `2^{v₂(a)}`.
- Decimation sends Nyquist (`−1`, the lift) to DC, and the quarter band (`±i`) to Nyquist and then to DC. This is the fold vector's single tour of the circle.
- Every chiral point is a root of `t^{n/2} − i`: `x^{n/2} = i`, and `−i` for anti-chiral points. So chirality is where every orbit of the fold ends.

**(3) Square-wave moments** `[P]`. From `t^y = Σ_j C(y, j)(1 + t)^j` and Lucas,

`T(t) = Σ_j m_j (1 + t)^j`,   `m_j = #{y ∈ T : bits(j) ⊆ bits(y)} mod 2`,

the moment of the tie set against the product of the square waves `bit_s(y)`, `s ∈ bits(j)`. So the order `k` of §190 is the **first odd square-wave moment**. The DC moment `m₀ = |T| mod 2` is the parity law of §176. The survivors of §182 are a low-pass, and a chord's energy is the half-period of the first square wave that separates its ends. Checked on `1 200` random sets.

**(4) The sine is the quadrature square wave** `[P]`. `bit_s(y + 2^{s−1}) = y_s ⊕ y_{s−1}`: a square wave shifted by a quarter period is the wave XOR the carry from the digit below (the Gray code).
- At the top digit, the sign of `ix` is the sign of `x` XOR the quarter-turn bit.
- In value, `θ − η = (i − 1)(x + i/x)` has depth exactly `n/2 + 2`. The sine is the cosine plus a half-turn carry.
- After one fold, `η((ix)²) = −η(x²)`: the sine has become minus the cosine. After two folds it is gone.

**(5) The sampling formula** `[P]`. Modulo one turn the Mahler coefficients of any function are **Lucas cube sums**,

`a_j = Δ^j φ(y₀) ≡ Σ_{i ⊆ j} φ(y₀ + i)`,

because `C(j, i)` is odd exactly when `i` is a sub-mask of `j`, and an even binomial costs a turn. So a tie based at `y₀` is `Σ_j m_j(T − y₀)·a_j` modulo one turn: every odd square-wave moment contributes the cube sum along its digits. Checked exactly on the Mahler coefficients of the opening function `φ(y) = Vand(r ∪ {a, a + n/2})` for random singles at `128` and `256`.

**(6) The cube law in Mahler form** `[T]`. On the tied digits (single moves that tie with the cheapest position), `v(a_j) − v(a₀)` is additive over the bits of `j`. The opening function is multiplicative over binary digits to the depth that matters, which is §188's `K ≈ 1`.
- Additive on all `318` tied-digit indices, for `55` random triples of singles at `128` and `256` (scratch `mahler2.py`).
- Three depth profiles occur. They are set by the closeness (`4` or `8`) of the cheapest pair position to the singles, with per-digit costs `12, 16, 28, 32, 64`: the move, or twice the move less `4`.

proxigap-0f proves this law in the main regime (§192). The closed opening is an odd Laurent polynomial `R = zH(z)²`, so `K(R) = K(H)²` and `ord(K − 1) ≥ 2S′`.

**(7) Readings** `[D]` / `[C]`.
- **(W\*) of M25** (proxigap-f6): `v(G) ≤ v(fully open piece) + n/2`. Read through (1): past the fully open piece, a cancellation can absorb at most the mirror half `1 + i` of the fibre. Then `(1 − i)(1 + i) = 2` completes the circle, and the carry is a factor `2` belonging to the next turn. The data fit: `8, 8, 56 ≤ 32, 32, 64`, and the orbit `80 + 32`.
- **The square lemma.** A pair is a squared point modulo half a turn (Frobenius), so the cross ratio is a square, and `ord(K − 1) ≥ 2·(bigger move)`. My first guess located the sharp margin wrongly (two cancelled increments). In fact the sharp margin `S′ − f_s = 1` comes from `S′ = 2S` and `f_s = 2S − 1` with an odd number of midpoints (proxigap-0f).

**What it gives the chain** `[D]`. The cosine side of the proof, made of survivors, parity, ties and cubes, is the **square-wave content** of the configuration: moments and Lucas cube sums over `F₂`, independent of `N`. The sine side is a **Gray-code carry chain**. Its length past the fully open piece is (W\*), and (1) says why it should stop at half a turn: a carry can only complete its own circle.

The prize is not proved.

## 192. The cube law in the main regime is a theorem: an opening is an odd Laurent polynomial in the doubled angle up to n/2, so the cross-ratio of a tied square is a square that starts at the square of the larger move, and every increment is a pole `[P]` / `[T]` / `[D]` harness `o026nb`

**Where this sits.** §188 reduced the cube law to the square lemma `ord(K − 1) > f_a + f_b`, and §§190–191 need the cube law for uniformity in `N`. This section writes one-pair openings in closed form. In that form the lemma becomes a statement about poles. It is proved when every single is closer than the smallest move (regime (i), 93% of the tied squares at `256`) and checked on the rest.

**The picture** `[D]`.
- An opening is a product of chords, and a chord is a product of two sines, of the half-sum and the half-difference angle. So the opening is a trigonometric polynomial in the doubled angle `z = x^{2p}`.
- Its pair is a double point up to half a turn. Closing it makes the polynomial `z·H(z)²`, which is odd.
- In characteristic `2` an odd polynomial is an eigenvector of `z d/dz`. That kills the first-order part of every mixed difference, and what remains is a square at least as deep as the larger move squared.
- The increments are a 2-adic Taylor expansion in which the move `1/ε` competes with the poles of the log-derivative, one pole per root:
  - the nearest single decides;
  - midpoints cancel the move by parity;
  - the three chords to the points `2c + 1` always leave a pole `ϖ⁻²`. That is why no increment exceeds `2S − 1`.

**The exact form** `[P]` (claim 1). Work in `F₂((ϖ))` with `u = 1 + ϖ`, `x = u² = 1 + π` (`π = ϖ²`) and `T = x + 1/x = ϖ⁴/x`, so `ord_ϖ = 4·ord_T` is the tick count. Then:
- `Box_{4j+1} = (x^{2j+1} + x^{−2j})/(x + 1) = u·Φ(4j + 1)/(x + 1)`, with `Φ(m) = u^m + u^{−m}`;
- `Φ(A) + Φ(B) = Φ((A+B)/2)·Φ((A−B)/2)`;
- `Φ(m) = u^{−m}(1 + u^{2m})`.

For singles `r` and the pair `{p, p + 2Q}` this gives

`φ_r(p) = C_r · u^{−28p} · Π_{i=1}^{14} (1 + u^{4p + m_i})`,   `m_i ∈ {4Q + 1 (twice), 4c + 2, 4c + 2 + 8Q, −4c, −4c + 8Q : c ∈ r}`.

So `φ ∝ R(z) = z^{−7} Π (1 + X_i z)` with `z = x^{2p}`, a Laurent polynomial. A move by `S = 2^s` classes multiplies `z` by `1 + a`, where `a = π^{2S}` has order `α = 4S` ticks.
- Checked as a cross-multiplied identity between every two pair classes: all configurations through `0` at `64`, and `40` at `128`.

**The poles** `[P]` (claim 2). Each `1/(1 + u^e)` has an exact polar part, with no other negative powers:
- `ϖ^{−1}` for `e` odd (the pair's own chord);
- `ϖ^{−2}` for `e ≡ 2 mod 4` (the chords to `2c + 1`);
- `ϖ^{−4cl}` for the chord to the single `c`, where `cl = cl(p, c)`.

The reason: `1 + u^{2^v o} = (1 + u^o)^{2^v} = ϖ^{2^v}(1 + C(o,2)ϖ + …)^{2^v}`, and the unit's first correction is `2^v` deep.

**The odd skeleton** `[P]` (claim 3).
- The two partners `X` and `X·u^{8Q}` differ by `u^{8Q} = 1 + π^{4Q}`, which is `n/2` deep. Closing each near-pair into a double root gives `R° = z·H(z)²`, with `H = z^{−4}(1 + X₀z) Π_c (1 + X_c⁺z)(1 + X_c⁻z)`.
- `R°` has only odd powers of `z`. With `J(Z) = H(z₀Z)/H(z₀)` this gives `R°(z₀Z)/R°(z₀) = Z·J(Z)²`. `Z` is multiplicative on the cube, so **`K_T(R°) = K_T(J)²`** for every mixed multiplicative difference.
- **One linear factor.** For a factor `1 + YZ`,
  `K_{a,b} − 1 = Yab / ((1 + YZ_a)(1 + YZ_b))`
  exactly. In general `ord(K_T − 1) ≥ Σ_{s∈T} (α_s − d)` with `d = ord(1 + Y) < min α_s`. Each monomial of `K_T − 1` contains every `a_s`, `s ∈ T`, since `K_T = 1` when any of them vanishes. Each building block `a^U/(1 + Y)` costs at least `Σ_U α − d`.

**Regime (i)** `[P]` (claim 3, continued). Take a cube `x₀ + span{2^s : s ∈ D}` with smallest move `S`, where every single has `cl(x₀, c) < S`. Then the moves leave every closeness unchanged: all corners are tied, and `d ≤ 2S = α/2` for the seven roots of `H`.
- **The increments.** Write `μ_s = (1 + a)J(1 + a)² − 1 = a + (1 + a)(J(1 + a) − 1)²` and `J(1 + a) − 1 = h₁a + E`, with `h₁ = Σ_k L_k`, `L_k = Y_k/(1 + Y_k)` and `ord E ≥ α`. Over `F₂`, `(h₁a + E)² = h₁²a² + E²`. With `a = ε²`, `ε = π^S`,
  `μ_s = a·(1 + h₁ε)² + O(ϖ^{2α})`.
  Since `L = 1 + 1/(1 + Y)`, claim 2 gives `polar(h₁ + 1/ε) = ϖ^{−1} + ϖ^{−2} + Σ_c ϖ^{−4cl_c} + ϖ^{−2S}`. Three cases:
  - An even number of midpoints (`cl = S/2`): the pole `ϖ^{−2S}` survives, `1 + h₁ε` is a unit, and `f = α`, i.e. `S` T-units.
  - An odd number of midpoints: `ϖ^{−2S}` cancels. The leading pole is `ϖ^{−D}`, with `D = max(2, 4cl over closeness values that occur an odd number of times among the other singles)`. Then `f = 2α − 2D`, i.e. **`2S − 1` or `2S − 2cl`**. This is §172's two-pair formula, now derived. The pole `ϖ^{−2}` (three chords, an odd count) always survives, so **`f ≤ 2S − 1`**.
  - Every larger digit `S′ ≥ 2S` has no midpoints, since `S′/2 ≥ S > cl`. So `f = S′` exactly: in regime (i) only the lowest digit of a cube can carry a cancellation.
- **The cube law.** By claim 3, `ord(K_T(R°) − 1) ≥ 2Σ_T α_s − 2|T|·d_max ≥ 2Σ_T α_s − |T|·α_min`. This exceeds `Σ_T f_s ≤ Σ_T α_s + α_min − 4` for every `T` with `|T| ≥ 2`, because `Σ_T α_s ≥ (2^{|T|} − 1)α_min`. So by §188 claim 2 **the cube sum lies at exactly `e + Σ_s f_s`**.
  - On a square, `ord(K − 1) = 2S′` exactly when the midpoints are odd, and `> 2S′` otherwise. So the margin is `S′ − f_min ≥ 1`, sharp iff `S′ = 2S` and `f_min = 2S − 1`. These are §188's margin-1 squares in regime (i).
- **The near pairs** (a routine bound, sketched). `R/R° = Π_j (1 + τ·L_j(z))` with `τ = π^{4Q}`. Its effect on `μ_s` is at least `8Q` ticks deep, and on `K − 1` at least `β + 8Q − α` (`β` the larger move). Both lie below what the bounds use, since `α ≤ 2Q`.
- `[T]`: every regime-(i) cube through `0`.
  - `128` (asserted): `3840` edges, `996` squares, `84` three-cubes.
  - `256` (scratch `regime1.py`): `59 520` edges, `27 012` squares, `5556` three-cubes, `420` four-cubes.
  - All exact: the increment formula, `f = S` above the lowest digit, the cube law, and `ord(K − 1)` against `2S′`.

**Regime (ii)** `[T]` (claim 4). Here some single's closeness changes along a move. A swapped pair `c, c′` has `cl(x₀, c) = cl(x₀ + S, c′) = D′ > S` and `cl(x₀, c′) = cl(x₀ + S, c) = S`. Its two roots form a dipole straddling the move.
- `[D]` The two single-factor cross-ratios of the dipole have the same order `β − 4D′ < β`, each with leading coefficient `1`, so they cancel at leading order. `[T]`: on every tied regime-(ii) square, `ord(K − 1) ≥ 2S′` and `f_s + f_t ≤ 2S′ − 1`, so the square lemma holds. That is `96` squares at `128` (asserted) and `2016` at `256` (scratch `regimes.py`).
- The larger move takes the values `S′`, `2S′ − 4` and `2S′ − 8` there, never `2S′ − 1`.
- What a proof needs: the dipole's cancellation to depth `4D′`, `ord(κ_c + κ_{c′}) ≥ β`. To leading order this is `b(η + η′)/(ηη′)`, with `η = Y_c − 1` and `η′ = Y_{c′}Z_a − 1`, so it involves the third single and the next-order terms. §191's reading of the moves as carries is a natural frame for it.

**What this gives** `[D]`.
- The cube law (§188) is a theorem for one-pair openings in regime (i), with the increment bound `f ≤ 2S − 1` as part of it. With §§190–191 this bounds the orientation-free depth of every tied regime-(i) cube of one-pair openings, uniformly in `N`, by the lowest move's `2S − 1` plus the sum of the higher moves.
- Open:
  - regime (ii) (the dipole lemma);
  - the two-variable (pair-of-pairs) openings, whose cross chords are factors in `z_x z_y` and `z_x/z_y`, so the same single-factor bound applies with `d = 4·cl(P_x, P_y)`;
  - tie sets that are not cubes (§190's rounds).

The prize is not proved.

## 193. The dipole lemma: when the smallest move swaps the closeness of two singles, their two roots cancel in every mixed difference, so the cube law holds for every tied cube of one-pair openings `[P]` / `[T]` / `[D]` harness `o026nc`

**Where this sits.** §192 proved the cube law when every single is closer than the smallest move (regime (i)). This section treats the other case, regime (ii), so the law covers every tied cube of one-pair openings. In §190's language: inside a ball the tie is settled, and ties between balls of different closeness profiles are exactly the cubes with a dipole.

**The picture** `[D]`. A move that changes a closeness must be paid back: one single comes closer and another moves away by the same amount, a swap. The two roots then sit on either side of the move, a dipole. Each alone would make the cross-ratio shallow by the dipole's closeness. Since both closenesses are exactly `D′`, the two roots mirror each other to depth `2D′`, and their contributions cancel down to where every other root already is.

**Classification** `[P]` (claim 1). Along a tied edge (move `S`), a single with `v₂(x₀ − c) < s` keeps its closeness, and one with `v₂(x₀ − c) ≥ s` switches between `S` and some `D > S`. The energy is `2Σ cl`, so the changes `±(D − S)` must sum to zero. With powers of two and three singles this forces **exactly two singles to swap `S ↔ D′`**, while the third stays below `S`. So every tied cube is one of:
- regime (i): every single closer than the smallest move (§192);
- regime (ii): one swapped dipole `c, c′` on the smallest move, with `cl(x₀, c) = cl(x₀ + S, c′) = S` and `cl(x₀, c′) = cl(x₀ + S, c) = D′`, and `D′` below every larger move. If `c′` alone changed along a larger move, that move would break the tie.

`[T]`: every tied cube through `0` at `64` and `128` is one of the two.

**The dipole cancellation** `[P]` (claim 2). In §192's notation, `Y_c = u^{4(x₀ − c)}`, the smallest move is `Z_a = 1 + a` (`ord a = α = 4S`), and the larger move is `b` (`ord b = β = 4S′`).
- Both `x₀ + S − c` and `x₀ − c′` have 2-adic valuation exactly `log₂ D′`, so `S + c′ − c ≡ 0 mod 2D′`. Hence
  `ord(Y_c Z_a + Y_{c′}) ≥ 8D′`,   `ord(Y_c + Y_{c′}) = 4S`,   `ord(Y_c + Y_{c′} Z_a) ≥ 8S`.
- Each single-factor cross-ratio `κ_Y = Yab/((1 + YZ_a)(1 + YZ_b))` of the dipole has order `β − 4D′ < β`. Write `A = 1 + Y_cZ_a` and `A′ = 1 + Y_{c′}` (both of order `4D′`). Expanding gives
  `κ_c + κ_{c′} = b(A + A′)/(AA′) + b(Y_c + Y_{c′})/(Y_cY_{c′}a) + O(b²/(aA), b²/A′², bA/(Y_c a)²)`.
  Every term has order `≥ β`, using `S′ ≥ 2D′ ≥ 4S`. The other three roots of `H` are at distance `≤ α/2`, as in §192. So **`ord(K − 1) ≥ 2β = 2S′`** T-units on every regime-(ii) square, as in regime (i).
- **Cubes.** For `T = {s} ∪ T′`, `K_T` is `K_{T′}` of the `s`-ratio `ρ_cρ_{c′}`. That ratio is a constant times two near-cancelling pairs of linear factors `(1 + λ₁W)/(1 + λ₂W)`:
  - one at distance `4D′` with separation `≥ 8D′`;
  - one at distance `α` with separation `≥ 8S`.
  For such a pair, `ord(K_{T′} − 1) ≥ Σ_{T′} β − (|T′| − 1)·d`, by the covering count of §192. With `d = 4D′` this beats the increments of claim 3 for every `T`, so §188 claim 2 applies. For `T ∌ s` every root is within half the smallest move of `T`, which is the regime-(i) inequality.
- `[T]`: the three valuations, each `κ` at exactly `β − 4D′`, and their sum at `≥ β`, on every regime-(ii) square at `128`.

**The increments** `[P]` (claim 3).
- **The dipole edge.** `J` enters `μ_s` squared, and the dipole's ratio `(A/A′)(B′/B)` (with `B = 1 + Y_c` and `B′ = 1 + Y_{c′}Z_a`) is `1 + O(ϖ^α)`. Here `B/B′` is a ratio of `4S`-th powers of units. So the dipole enters `μ_s` only at `O(ϖ^{2α})`, and the pole count of §192 runs over the other five roots: **`f = 2S − 1` if the third single is a midpoint (`cl = S/2`), else `S`**. This is §172's swapped row, derived.
- **The next digit** `S′`. No closeness changes along it, so §192's edge formula applies at `x₀`. Its only possible midpoint is `c′`, and the other two singles have different closenesses `S` and `< S`. So **`f = 2S′ − 2S` if `D′ = S′/2`, else `S′`**.
- **Every further digit** costs its move.
- Hence `f_s + f_t ≤ (2S − 1) + max(S′, 2S′ − 2S) ≤ 2S′ − 1`, and the square margin is `≥ 1`.
- `[T]`:
  - at `128` (asserted): all regime-(ii) cubes, `312` edges and `96` squares, satisfy the increments and the cube law;
  - at `256` (scratch `regime2.py`): `2904` edges, `2016` squares and `384` three-cubes, all exact.
  - The regime-(ii) margin-1 squares of §188 have the third single at `S/2` and `D′ = S′/2`, where `f_s + f_t = 2S′ − 1` is attained, and `ord(K − 1) = 2S′` exactly. The same profile with a deeper cross-ratio gives margins `3` and `7`.

**What this gives** `[D]`.
- With §192, **the cube law (§188) is a theorem for every tied cube of one-pair openings**, in the square-wave model. The increments are explicit (`S`, `2S − 1`, `2S − 2cl`, `2S′ − 2S`), and each is at most `2·move − 4` ticks. The near-pair corrections are `n/2` deep, by §192's routine bound, which is sketched rather than written out.
- So for one-pair openings, the orientation-free depth of a tied cube is uniformly bounded in `N`. That is §190's uniformity for tie sets that are cubes, in a ball or across balls.
- What is left of the orientation-free (ET):
  - the two-variable (pair-of-pairs) openings. Their cross chords give factors in `z_x z_y` and `z_x/z_y`, the same linear-factor bound applies, and a dipole there is a swap between the two pairs;
  - tie sets that are not cubes and straddle balls (§190's rounds).

The prize is not proved.

## 194. The twist-free transfer: the true certificate is one turn plus the carry-free derivative `D(q₁q₂)` of the cosine Pell product, with no quarter-turn twist, so the fold conserves the excess exactly `[P]` / `[T]` / `[D]` / `[X]` harness `o026ne`

**Question.** (O) asks for the octave rule on the true certificate. §179 proved it for the twisted carry-free model `F = I^N(A + I²B)`, with `A = q₂Dq₁`, `B = q₁Dq₂` and `I = 1 + π^{n/2}`, and left the transfer open. The question here: which carry-free model *is* the true certificate?

**Where `i` goes** `[P]` (claim 1). Use `J² = 2` for the cosine Pell product and `K² = −2` for a second one. The sine letter is `s = i(x − 1/x) = i(η − 2x̄)`. Pulling `i` out of the sine Pell product turns `J` into `K` and gives exactly

`p₁ = i^N·q₁⁻(y)`,   `p₂ = −i^N·q₂⁻(y)`,   `y = η − 2x̄`,

with `q⁻` the Pell coordinates of the shifted alphabet `y` under `K² = −2`. So

**`G = i^N·W`**,   `W = q̃₂(η)·q₁⁻(y) − q₁(η)·q̃₂⁻(y)`,   `q̃₂^± = q₂ ± (N − 1)q₁`,

a Wronskian of the cosine Pell vector against the shifted one, with nothing else in it. The quarter-turn constant survives only as the unit `i^N` and as the sign of `J²`. That sign moves the Pell recursion by `4a`, i.e. **two turns**.

Every Pell coordinate has degree at most `2` in each letter. So the Taylor expansion in the shift `−2x̄` gives

`G ≡ −2i^N·(q₂Dq₁ − q₁Dq₂)  (mod 4)`.

Both identities are checked coordinatewise in `Z[ζ_{2n}]`.

**The twist-free transfer** `[T]` (claim 2).

**`v(G) = n + ord D(q₁q₂)`**, where `D(q₁q₂) = A + B` is computed in `F₂[[π]]` with the true exponents and lifts, with no `I`. This is §183's model, now with the true points.
- Level `64`, every class set with a fixed random lift (scratch run `tf64.py`): exact on `11,432` of `11,440`. The `8` exceptions all lie on the §110 orbit (the Galois orbit of `(1, 5, 9, 17, 33, 37, 49)`, three quarter-turn pairs), where lifts reach `n + 4`. The harness re-runs every twelfth set (`954`, all exact).
- `1000` two-pair seeds at `64` and `128`, all exact, including the `51` where the product-rule halves cancel by more than a turn.
- Random configurations, all exact:
  - seven points: `400` at `128` and `80` at `256`;
  - nine points: `400` at `64` and `150` at `128`.
- Eleven points at `64`: `198` of `200` exact. The two exceptions have four quarter-turn pairs.

**The twist is the artifact** `[T]` (claim 3). The twisted model of §§174–179 is exact **iff `δ = ord(A + B) − ord(B) < n`**, on every sample; there are no exceptions in either direction. When the halves cancel by a full turn or more, the twisted model keeps a spurious `πⁿB` one turn below the halves, and the true certificate is `6` or `14` deeper than it, exactly at the twist-free value. The true twist is the sign of `J²`, two turns down, and the carries cancel it at one turn. This is §165's "R–L collisions at equality" seen from the model side.

**The octave law is exact conservation** `[P]` / `[T]` (claim 4). In characteristic `2` the fold squares every letter, and `D` commutes with the square. So `D(q₁q₂)(X²) = D(q₁q₂)(X)²`, and `ord F₀(X²) = ord F₀(X)` in own units (checked). Hence:

**wherever claim 2 holds at `X` and at `X²`, `excess(X²) = excess(X)`.**

At `128` the harness takes `12` configurations with `n/2 ≤ δ < n` and no quarter-turn pair. §179's twisted law predicts a drop of `6` or `14` on each; the true excess is conserved on all (a scratch run: `25` at `128` and `5` at `256`, the same). This is §168's conservation (`58/58`), now with a mechanism: **the Frobenius of the twist-free derivative.**

**Retraction** `[X]`. §179's "each fold hides at most half a turn" and the safe form `excess(X) ≤ excess(X²) + n/2` (§178 addendum, L4's `(7/2)n`) describe the twisted model, not the certificate. The theorem of §179 stands as a statement about that model.

**Scope** `[T]` (claim 5). Claim 2 is for configurations without antipodal pairs. At an antipodal pair the certificate is §116's exact product, and it can be shallower than `F₀`. The newborn `(345, 13, 309, 357, 397, 149, 341)` at `256` is exact, but its fold, with one diameter, is `24` shallower than `F₀`; the scratch run has losses `24`, `56`, `72`. These are §182's newborn losses: the certificate jumps to the cheaper five-point rest. Off antipodal pairs, the only exceptions found have three or more quarter-turn pairs: at `64` exactly the §110 orbit, the target of the transients of §178.

**What it gives** `[D]`.
- **(O) for collision-free folds is one statement:** *the halved certificate `−G/(2i^N)` is carry-free*, i.e. its valuation equals the carry-free order of its reduction `D(q₁q₂)`.
  - Its first-order part is the Wronskian derivative `q₂Dq₁ − q₁Dq₂ = −q₁²·D(q₂/q₁)` of the Pell slope.
  - In it the two product-rule halves enter with **opposite signs**, so their cancellation is a difference and makes no carry (the twin mechanism of §§148, 165).
  - The naive true lifts are not carry-free. `q₂Dq₁ − q₁Dq₂` and `D(q₁q₂)`, computed with the true Pell recursion, each miss the true depth on `41` of `600` configurations at `64` (by `−2` to `+16`; all exact on `160` at `128`). Only the full halved certificate is carry-free, so the `4·…` terms correct the carries of the naive lift; they do not merely sit below it. What remains to prove is that this correction is exact off antipodal and three-pair configurations.
- With claim 4, the fold chain is exactly conservative between collisions. The excess of a configuration is decided where its chain first meets an antipodal pair (newborn, §§166, 182) or dies (seed, §§176, 189). L4 loses its `(7/2)n`: the bound becomes the newborn gaps plus the seed birth bound.
- The seed analysis of §189 can use `D(q₁q₂)` directly. Its mixed term is §184's square, and claim 2 says that square is the true one even past `n/2`, wherever no third pair is present.

The prize is not proved.

## 195. Two-pair openings: odd in each variable, no dipoles, the product cube law, and cheapest tie sets that are complete bipartite products, so the moment formula separates `[P]` / `[T]` / `[D]` harness `o026nf`

**Where this sits.** §§192–193 proved the cube law for one-pair openings (three singles), and §190's moment formula then settles every one-pair tie set. Seeds with one single open two pairs at a time (`i₀ = 2`). This section carries the argument over: the opening is a function of two pair classes, and its tie sets are subsets of a product.

**The picture** `[D]`. For the moves of one pair, the other pair is a double point. Its pole appears twice and cancels, and its closeness enters the energy with weight `4`, twice the single's. A swap would need `2(D − S) = 4(D′ − S)`, which no powers of two satisfy, so the two-pair world has no dipoles. Only the four cross chords feel both moves, and they come as fourth powers. Cheapest ties cannot form triangles or paths of length three, so they are products `A × B`, and the moments of a product factor.

**The exact form** `[P]` (claim 1). Put the single at class `0`, the pairs at classes `p, q`, and write `p′ = p + 2Q`. With §192's chord identity over the ten oriented chords `(p,0), (p′,0), (q,0), (q′,0), (p,p′), (q,q′), (p,q), (p,q′), (p′,q), (p′,q′)`,

`φ(p, q) = C · u^{−28p − 12q} · Π_{chords} (1 + u^{4j+4k+2})(1 + u^{4j−4k})`.

- Close the near-pairs. The partners at `±8Q` are `n/2` deep; the partner of `2p + 2q + 1` at `+16Q` is `n` deep. What is left is `z_p z_q G(z_p, z_q)²`, with `z = u^{4p}, u^{4q}`, which is odd in each variable.
- The cross chords enter as `(1 + u²z_pz_q)⁴ (1 + z_p/z_q)⁴`.
- Checked as a cross-multiplied identity at `64` (all `(p, q)`) and at `128` (a grid).

**No dipoles; increments** `[P]` (claim 2). The energy is `e = 4Q + 2cl(0,p) + 2cl(0,q) + 4cl(p,q)`.
- Along a move of `p`, a closeness change of the single (`2(D − S)`) cannot balance one of the other pair (`4(D′ − S)`), since `2D′ − S` is not a power of two. So in every tied product cube `C_x × C_y`:
  - `cl(p₀, 0)` and `cl(p₀, q₀)` lie below the smallest `p`-move;
  - `cl(q₀, 0)` and `cl(p₀, q₀)` lie below the smallest `q`-move.
  That is §192's regime (i) in each coordinate.
- In `H` the other pair is a double root, so its pole cancels. The surviving poles are `ϖ^{−1}`, `ϖ^{−2}` (three of them: the single's chord to `2·0 + 1` and the two cross chords to `2p + 2q + 1`) and `ϖ^{−4cl(p,0)}`. So the lowest digit costs **`2S − 1` if the single is a midpoint (`cl(p₀, 0) = S/2`), else `S`**, and higher digits cost `S`. This is §188's two-pair spectrum `{S, 2S − 1}`, derived.
- **The product cube law**: the sum over `C_x × C_y` lies at exactly `e + Σ f`. For mixed `p`–`q` sets `T` only the cross factors survive the multiplicative Möbius inversion, so `K_T(R°)` is a fourth power of linear-factor cross-ratios. Its order beats `Σ f` by §192's covering count, since `4cl(p₀, q₀)` is at most half of every move.

**The cross-ratio** `[P]` (claim 3). On a square with one `p`-move and one `q`-move,

`ord(K − 1) = min(4S_x + 4S_y − 8cl(p₀, q₀),  S_x + S_y + 4Q − 2cl(p₀, q₀))`.

- The first term is the fourth power of the cross chords. The second is the `n`-shifted partner of `2p + 2q + 1`, which matters only at the top digit.
- The margin over `f_x + f_y` is at least `2`.
- `[T]` for claims 2–3: every tied product cube at `128` (asserted: `547` ordered cubes up to `3 × 2`, `166` squares with the minimum attained) and at `256` (scratch `twovar2.py`: `6402` ordered cubes up to `4 × 3`), all exact.

**Cheapest tie sets are products** `[T]` / `[P]` (claim 4). Among the openings of any set of pairs, the cheapest ones form a complete bipartite graph `A × B`.
- **Reduction** `[P]`. Restricting a cheapest tie set to three or four of its pairs gives the cheapest tie set of those pairs whenever it keeps an edge. Suppose every such 4-vertex restriction is `K₂`, `P₃`, `K_{1,3}` or `C₄`, and no three pairs give a triangle. Then the graph has no triangle, no induced `P₄` and no `2K₂`, so it is complete bipartite plus isolated vertices.
- **Census** `[T]`.
  - Three pairs never tie as a triangle.
  - The 4-pair tie shapes are exactly `K₂, P₃, K_{1,3}, C₄`, at `128` and `256` over all subsets of classes. `C₄` is §188's square.
  - All 5-pair sets at `128` are complete bipartite.
  - In scratch: the 4-pair census at `512`, and `20 000` random sets for each of `5–8` pairs at `256` and `512`. All complete bipartite, with sides up to `4 × 4`.
- For every level this is a sign question for linear forms in at most four powers of two, so it stabilises once the exponent gaps exceed a few units `[D]`. The census through `512` covers gaps up to `6`.

**What this gives** `[D]`.
- A cheapest tie set of two-pair openings is `A × B`. By claim 2 each side lies in one ball with respect to the single and the other side. With §190's moment formula in each coordinate and the product cube law, it lands at
  `e + min{Σ_{S_A} f : m_{S_A}(A) odd} + min{Σ_{S_B} f : m_{S_B}(B) odd}`,
  since the moments of a product factor. Each minimum is below `Σ_s (2^{s+3} − 4)` ticks `< n`, so the orientation-free tie depth of two-pair openings is below `2n` for every `N`.
- With §§190–193 the orientation-free part of (ET) is reduced to two statements:
  - equal-cost odd moments, never seen;
  - the census and level-set-shape statements (§190's addendum, claim 4 here) written as proofs for all levels.
- The orientation-dependent part (W) is separate (M23, §194).

The prize is not proved.

## 196. The moment formula is a theorem for one- and two-pair openings: every level set is one ball or two dipole balls, the cheapest two-pair ties are explicit products, and digit costs are injective on subsets, so every tie set lands at its unique cheapest odd moment `[P]` / `[T]` / `[D]` harness `o026ng`

**Where this sits.** §190 (addendum, claims 5–6) gave the moment formula: a tie set `T` lands at `e + min{Σ_{s∈S} f_s : m_S(T) odd}`. It is exact given three inputs:
- the cube law (now §§192–193, 195);
- the shape of the level sets;
- the uniqueness of the minimum, which was "never seen to fail".

This section proves the last two for all levels. With it, the orientation-free part of (ET) holds for one- and two-pair openings in the square-wave model.

**The picture** `[D]`. A position's energy is set by where it attaches to the binary tree of the singles. A binary tree has no equidistant triple, so the attachment points fall into four regions. Their energies are sums of distinct powers of two, so they never coincide. Only the two symmetric leaves of the closest pair share an energy, and they form the dipole. The costs of the digits are nearly powers of two, so every subset of digits has its own cost and nothing can cancel.

**One-pair level sets** `[P]` (claim 1). Let `c₁, c₂` be the closest singles (closeness `α`) and `c₃` the third (closeness `β < α` to both). A position `x` lies in exactly one region, with sum of closenesses:

| region | where | value |
|---|---|---|
| R4 | off the root, `cl = δ < β` to all | `3δ` |
| R3 | near `c₃`, `cl(x, c₃) = γ > β` | `2β + γ` |
| R2 | `cl(x, c₃) = β`, `cl(x, c₁) = cl(x, c₂) = ε < α` | `β + 2ε` |
| R1 | near `c₁` or `c₂`, at `ζ > α` | `β + α + ζ` |

No two regions or parameters share a value:
- R3 = R2 needs `γ = 2ε − β`, which is not a power of two;
- R2 = R1 needs `ζ = 2ε − α ≤ 0`;
- R3 = R1 needs `β + γ = α + ζ`, impossible since two distinct powers of two have one binary sum;
- R4 is `< 1.5β`, below the rest.

So **every level set is one ball (R2, R3, R4) or two balls swapped by the dipole `c₁ ↔ c₂` (R1)**. The dipole move has valuation `log α`, below the ball digits. This is §190's observed shape, proved, and the R1 pair is §193's regime (ii) with `S = α`, `D′ = ζ` and `c₃` the third single.
- A move by `d = α·odd` has the same polar part `ε_d^{−1} = π^{−α} + O(1)` as a move by `α`, so §193's increments apply to the translate.
- `[T]`: all triples through `0` at `128`, `256` and `512` (scratch: also `1024`, `85 464` level sets).

**Two-pair cheapest tie sets** `[P]` (claim 2). Write `c(x) = cl(0, x)`. Then `e(x, y) = 2c(x) + 2c(y) + 4cl(x, y)`, where `cl(x, y) = min(c(x), c(y))` if `c(x) ≠ c(y)`, and `≥ 2c` if they are equal. For a pair set with closeness classes `c_min < c′ < …`, the cheapest openings are exactly one of:
- **(a)** `V_{c′} × V_{c_min}`, with value `2c′ + 6c_min`;
- **(b)** the class `V_{c_min}` split at its first differing bit (closeness `cl_min`), with value `4c_min + 4cl_min`.

Every other opening is strictly dearer, and (a) and (b) never tie, because `c′ = 2cl_min − c_min` is not a power of two. Both are complete bipartite, and each side is a ball. This proves §195 claim 4 for all levels, without the census.
- `[T]`: all sets of `2–6` pairs at `128`, and `5000` random sets per size `2–8` at `256` (and at `512` in scratch `shapes.py`).

**Injective costs** `[P]` (claim 3).
- In a ball the digit costs are `f_low ∈ {S, 2S − 1, 2S − 2cl}` (`cl < S/2`) at the lowest digit and `S` above it (§§192, 195). Sums containing `f_low` are `≢ 0 mod 2S`, and sums without it are `≡ 0`; each kind is binary.
- With a dipole the costs are `f_d ∈ {S_d, 2S_d − 1}`, then `f₁ ∈ {S₁, 2S₁ − 2S_d}` with `S₁ ≥ 4S_d`, then `S` above (§193). The four residues of `{0, f_d, f₁, f_d + f₁}` mod `2S₁` are distinct.
- So **distinct digit subsets have distinct costs**, and the cheapest odd moment is unique. Expanding `Σ_{y∈T} φ(y)` multiplicatively, a term carrying mixed differences `K_U` has the moment of `S ∪ ⋃U` and order above that set's cost (§188 claim 2). Hence the moment formula is exact: **`Σ_T φ` has order `e + min{cost(S) : m_S(T) odd}`**.

**The formula on actual openings** `[T]` (claim 4), at `128`:
- **One-pair:** every subset of every level set of every triple through `0`, with the increments measured, `34 548` subsets in all. The minimum is unique and the order matches. The level sets are balls in the digits above the region's closeness, or two balls joined by the dipole translate.
- **Two-pair:** `3000` random pair sets. The cheapest set is `A × B` and lands at `e + min_A + min_B`.

**What this gives** `[D]`.
- In the square-wave model the orientation-free lead of every even tie of minimal openings is explicit. For one or two pairs (one or three singles, every `N`) it is `e + (unique cheapest odd moment)`, which is `< n` for one-pair and `< 2n` for two-pair openings (§190 claim 3). The proofs are complete except for the near-pair corrections, which §192 sketched.
- Zero-pair openings (five singles) have a single opening and no tie.
- What remains of the depth bound past `3n/4`:
  - **(D) in the weak form:** the mixed terms (openings beyond the minimal ones, §§175, 181, 185) must not cancel the lead exactly at its landing order. A mixed term shallower than the landing only lowers the depth. This is the open piece in the char-2 model; proxigap-88 is studying its ties (O–M ties, §189).
  - **The orientation-dependent part (W)** (M23, §194).
  - **The octave transfer** to the true model.

The prize is not proved.

## 197. Link (D) in the square-wave model: the singles span an affine plane, the two-pair mixed terms are the lead times a deep factor plus a perfect square, and the mixed sum is always deeper than the lead `[P]` / `[T]` / `[D]` harness `o026nk`

**Where this sits.** With §§190–196 the orientation-free lead of every even tie of minimal openings is explicit and below `n` (one pair) or `2n` (two pairs). The skeleton equals that lead's depth if nothing beyond the minimal openings cancels it: link (D) of §178, in the weak form that the mixed terms never cancel the lead exactly at its landing. §180 found (D) to be collective: a single mixed term can reach the lead, but then two do and they cancel. This section finds the algebra behind it for three singles, proves one of the two parts, and checks the rest.

**The picture** `[D]`. In characteristic `2` three points and their sum form an affine plane, a small vector space. Its polynomial is linear up to a constant, and its linear coefficient is the singles' Vandermonde. Through this plane each two-pair mixed term becomes a "two-body" square. Summing over pairs splits it in two:
- **Part 1** is the lead reweighted by the total pair-chord weight, a factor at least two orders small. Whatever the lead's tie cancels, this part cancels too.
- **Part 2** is a perfect square. It is the lead's shadow with one extra chord per term.

The paired cancellation of §180 is the moment structure of §196 applied to mixed terms. The two terms that reach the lead differ by the move between two tied openings.

**The affine plane** `[P]` (claim 1). Let the singles be `c₁, c₂, c₃`, with `f(t) = Π_c (t + y_c)`, `σ = Σ_c y_c` and `s_k` the elementary symmetric functions. The four roots `y_{c₁}, y_{c₂}, y_{c₃}, σ` of `L(t) = (t + σ)f(t)` form an affine `F₂`-plane, so

`L(t) = t⁴ + (s₂ + σ²)t² + V_r·t + σs₃`,

an additive polynomial plus a constant. Its linear coefficient `V_r = s₃ + σs₂` is the Vandermonde of the singles, which is §181's Moore determinant of the plane. The opening is exactly `O_p = V_r·h_p·f(y_p)·f(y_{p′})`, with `h_p = y_p + y_{p′}` the pair chord.

**The two-pair term** `[P]` (claim 2).
- The `X` of §175 satisfies
  `(y_p + y_q)·X = W(p, q) = (y_q + σ)f(y_p) + (y_p + σ)f(y_q)`,
  so `M_pq = h_p h_q W(p, q)² +` corrections.
- With `λ_p = h_p(y_p + σ)²` and `Λ = Σ_p λ_p`, over `F₂`
  `Σ_{p<q} h_p h_q W(p, q)² = Λ · Σ_p h_p f(y_p)² + (Σ_p h_p L(y_p))²`   (exact).
  This holds because `h_ph_qW² = A_pλ_q + A_qλ_p` with `A_p = h_p f(y_p)²`, and `A_pλ_p = (h_p L(y_p))²`.
- **Part 1**, `Λ·Σ h_p f(y_p)²`, is `Λ/V_r` times the lead's leading part. A pair chord is `2Q` deep and three singles have `e(r) ≤ 2Q`, so `ord Λ − e(r) ≥ 2`. **Part 1 lies at least `2` below the lead's landing**, whatever cancellation the lead has. The bound `2` is attained.

**The rest** `[T]` (claim 3).
- Part 2, `(Σ_p h_p L(y_p))²`, lies at least `2` below the lead's landing `L`.
- The corrections of the two-pair terms lie at least `9` below `L` at `64` and `17` at `128`.
- The terms that open three or more pairs lie at least `16` below at `64` and `34` at `128`.
- So the mixed sum is strictly deeper than the lead: **collective (D)**. This is exhaustive on all `2520` nine-point seeds with three singles through `0` at `64`, and on random seeds at `128`. In scratch `weakD.py`: `400` random seeds each at `N = 9, 11, 13` at `64`, and `300` each at `128`, with one or three singles. The mixed sum was strictly deeper every time.

**Where single mixed terms reach the lead** `[T]` (claim 4). This happens on `288` of the `2520` nine-point seeds at `64`. It is always exactly two terms, `M_ab` and `M_cb`: here `a` and `c` are the tied cheapest openings and `b` is the dearer pair, at the order where the lead lands. They cancel as a first difference along the move `a → c`, exactly as tied openings do.

**What remains** `[D]`.
- **Part 2 as a theorem.** Expand around a base `p₀` of the tie set with `δ_p = y_p + y_{p₀}`. Since `ℓ` is additive,
  `Σ_p h_p L(y_p) = L(y_{p₀})·Σ_p h_p + V_r Σ_p h_p δ_p + (s₂ + σ²)Σ_p h_p δ_p² + Σ_p h_p δ_p⁴`,
  while the lead is `V_r[f(y_{p₀})²Σ h_p + f^{[1]}(y_{p₀})²Σ h_pδ_p² + f^{[2]}(y_{p₀})²Σ h_pδ_p⁴ + Σ h_pδ_p⁶]`, with `f^{[k]}` Hasse derivatives.
  Part 2 is the square of the first, so (D) is a comparison of the moments `Σ_p h_p δ_p^j` of the tie set. These are the square-wave moments of §§190–191 weighted by the pair chords. Termwise the square's `Σh_p` term is `2Q + 2·ord(y_{p₀} + σ) − e(r) ≥ 2` below the lead's. The cancelled cases (odd midpoints) need the closeness-tree comparison `2Q + 2·ord(y_p + σ) ≥ e(r) + S`. In the extreme case `α = Q`, `β = Q/2`, `S = Q`, regime (i) forces the midpoint to be the third single `c₃`, and the comparison holds with equality. The general case is a five-point case analysis like §181's.
- **The corrections and three-pair terms** need written bounds. Their margins (`9`, `16` at `64`) are large, and §185 gave the three-pair leading term.
- **One single (two-pair openings).** Here the mixed terms are the three-pair terms of §185. The data agree (weakD), but the algebra is not written.

The prize is not proved.

## 198. The greater picture as a radix-2 spectrum: the certificate samples the cosine polynomial three octaves below DC, the Pell coordinates are the butterfly at the subharmonic pair ±√2, the fold climbs the octave ladder √2 → 0 → −2 → 2, and every result and open lemma sits on one rung `[P]` / `[T]` / `[D]` harness `o026ni`

**The picture** `[D]`. A DFT reads a signal through its harmonics. Folding (decimation by two) sends each harmonic up an octave and merges each pair of subharmonics. Here:
- the signal is the configuration's **cosine polynomial** `P_X(T) = Π_k (T − η_k)`, whose roots are the cosines of its points;
- the certificate reads it at one frequency, the eighth turn `J = √2 = η(ζ₈)`;
- each fold moves the reading point up one octave: eighth turn, quarter turn, Nyquist, DC.

After three folds the reading is at DC, where only parity survives. The proof climbs this ladder. Each result, and each remaining lemma, is a statement about one rung or one step between rungs, and the ladder has the same three steps for every `N`.

**(1) The Pell coordinates are a butterfly** `[P]`. `b = (P_X(J) + P_X(−J))/2` and `a = (P_X(J) − P_X(−J))/(2J)`. The Pell recursion of the certificate computes the sum and the difference of the cosine polynomial at the **subharmonic pair `±√2`**, the two square roots of the quarter point `0 = η(i)` under `T ↦ T² − 2`.

**(2) The fold is Graeffe–Chebyshev** `[P]`. The double-angle formula `η(x²) = η(x)² − 2` gives

`P_X(T)·P_X(−T) = (−1)^N·P_{X²}(T² − 2)`:

the product of the two subharmonic samples is the folded configuration's sample one octave up. The reading point climbs `√2 → 0 → −2 → 2`, that is `η(ζ₈) → η(i) → η(−1) → η(1)`. This is the pencil Graeffe of §151 at a single point, and the fold vector's tour of §191.

**(3) What each rung costs** `[P]`.
- **Quarter rung.** The Pell norm `b² − 2a² = P_X(J)P_X(−J) = Π_k η(x_k²)` has depth exactly `4N`: each doubled cosine vanishes to order `4` at the quarter point. **The floor's `4N` is the Pell norm.**
- **Nyquist rung.** `P_{X⁴}(−2) = (−1)^N Π_k η(x_k²)²` is the product of the antipodal hole factors of §116 (depth `8N`).
- **The carries between rungs** are `1 − ζ₈`, `1 − i` and `2`, of depths `n/4`, `n/2` and `n`. Each is the product over its fibre (§191).

**(4) The butterfly angle is universal** `[T]`. `v(aJ) − v(b) = n/2 − 2` on all `300` random configurations tested (`N = 5, 7, 9` at `64` and `128`). The two subharmonic samples always agree to the same depth, so the raw butterfly carries no configuration data at its leading digit. The configuration, and with it the excess, sits in the cancellation of the Wronskian `G = i^N·W` (§194), the second-order layer of the butterfly.

**(5) The rung map** `[D]`.

| rung or step | what lives there | status |
|---|---|---|
| DC (`η(1) = 2`) | parity: survivors (§182), odd ties (§§176, 187), the moment formula for every tie (§§190–196); positions read by square waves (§191) | proved in the square-wave model |
| Nyquist → DC (`2`, depth `n`) | the turn of the floor (`G = 2H`); the antipodal holes; lifts invisible below a turn | proved |
| quarter → Nyquist (`1 − i`, depth `n/2`) | the sine carry; each opened pair; the orientation cap (W\*) of half a turn past the fully open piece | (W\*) `[C]` (M25) |
| quarter (`η(i) = 0`) | the Pell norm (the floor's `4N`); the twist `i^N` and the sign of `J²`, two turns (§194) | proved |
| eighth (`η(ζ₈) = √2`) | the butterfly itself; the Wronskian; the octave lemma that its carry `2a²` never undercuts the first-order part | (O) `[C]` (proxigap-88) |
| between differences | the mixed terms (`h_p·h_q`, each extra chord one quarter→Nyquist carry), the (D) side | char-2 (D): proxigap-0f, §197 |

The two spectra meet through Lucas. The **positional** spectrum, `P_X mod (1 + t)^m`, its square-wave moments and its Mahler cube sums, lives at DC and handles every combinatorial question. The **value** spectrum, the cosine polynomial on the octave ladder, carries the depths. Binary digit `s` of a position is depth `2^s` of a value.

**What this says about the remaining proof** `[D]`. Three statements are left, one per step of the ladder above DC:
- (O) at the eighth rung, the butterfly carry;
- (W\*) at the quarter→Nyquist step, the orientation;
- (D) for the differences between openings.

Each bounds one carry of fixed depth (`n/4`-scale, `n/2`, `n`), and none of them mentions `N`. If they hold, the excess is at most `(e(lead) − E_min) + τ_free + u`, which is linear in `n` with constants independent of `N` (§178 addendum).

The prize is not proved.

**Addendum: the orientation cap is a carry-free inequality, and the octave exceptions are listed** `[T]` / `[D]` (harness `o026ni` claim 6; proxigap-88's §§194, 199).

*(W\*) lives in `F₂[[π]]`* `[T]`. Use the twist-free model of §194: `F₀ = D(q₁q₂)` in `F₂[[π]]`, with the true exponents and lifts. At a two-pair seed both the certificate and its mixed term transfer:

`v(G) = n + ord F₀(S)`,   `v(M) = n + ord M₀`,   `M₀` = the XOR of `F₀` over the four open/closed corners of the two pairs.

This is the characteristic-`2` second difference. Its double-closed corner is not zero there, unlike the true `G(1, 1) = 0`, yet `M₀` still carries `M`'s depth.
- Exact on `300` random two-pair seeds at `64` (scratch `char2W.py`).
- Exact on all `16` lifts of M22's maximum row at `128`, where `ord F₀(S) − ord M₀ = 40` or `56`, the cancellation past `M` that M25 records.

So the orientation cap (W\*) at two pairs is the inequality

`ord F₀(S) ≤ ord M₀ + n/2`   at an O–M tie,

between power series over `F₂`. It involves no `2`-adic carries:
- the quarter turn enters as the factor `1 + π^{n/2}` on a pair's second point;
- the antipodal closing enters as `1 + π^n`;
- a lift enters as `1 + π^n` on one point.

On the ladder of §198 this is the quarter→Nyquist step written entirely over `F₂`, where the characteristic-`2` toolkit applies: squares (§§175, 183–185), moments (§§190–196), Moore determinants (§181).

*(O) after §199* (proxigap-88). `G = 2i^N·Ψ`, with `Ψ` a real Laurent polynomial, and the fold is the Frobenius lift `Ψ(X²) = Ψ(X)² + 2δΨ(X)`. So:
- the excess is conserved along a fold chain except at antipodal folds (§182's newborn losses, in the safe direction) and at three-pair folds, where it moves by exactly `−dev(X²)` (the transients; three-pair deviations occur only on the §110 orbit);
- (O) is one inequality per collision-free fold, `v(δΨ(X)) > 2v(Ψ(X)) − n`, with measured margins `≥ 48` at `64` and `≥ 16` at `128`;
- the five-point base case follows from `G₅ = 2i·Π(x_i + x_j)·H₅` with `v(H₅) = 20`.

*The three open statements, restated* `[D]`:
1. (O): `v(δΨ) > 2v(Ψ) − n` at every collision-free fold;
2. (W\*): `ord F₀(S) ≤ ord M₀ + n/2` at O–M ties, now carry-free;
3. (D): the mixed terms against the lead, which 0f's §197 treats in characteristic `2`.

Two of the three are now statements over `F₂`.

The prize is not proved.

## 199. The octave rule's exceptions are the twist-free law's: a real halved certificate with a δ-identity, the five-point base case, and the transients as three-pair deviations `[P]` / `[T]` / `[D]` harness `o026nj`

**The real halved certificate** `[P]` (claim 1). In §194's identity `G = i^N·W`, both Pell vectors are integer polynomials in `x + 1/x` and `x − 1/x`. So `W ∈ Z[x^{±1}]` has real coefficients, and it is even as a polynomial. Put

`Ψ = W/2`,   `G = 2i^N·Ψ`.

On `Λ = Z[x^{±1}]` the fold is the Frobenius lift `φ(x) = x²`. Hence exactly

**`Ψ(X²) = Ψ(X)² + 2·δΨ(X)`**,

with no twist: the quarter-turn constant left with `i^N`. This is proxigap-f6's M25 claim 2 in this normalisation.

With `dev(X) = v(G(X)) − n − ord D(q₁q₂)(X)` (zero where §194's law holds), the octave rule becomes one inequality per fold. If the law holds at `X²`, it holds at `X` iff

`v(δΨ(X)) > 2v(Ψ(X)) − n`.

Measured margins `v(2δΨ) − 2v(Ψ)` on collision-free folds: at least `48` at `64` (`13` folds) and at least `16` at `128` (`25` folds). On all of them `v(Ψ(X²)) = 2v(Ψ(X))`.

**A turn cannot be crossed; five points** `[P]` (claim 2).
- For any `P ∈ Z[x^{±1}]`: if the carry-free order of its reduction is below `n`, it equals the true valuation, because every even coefficient costs a full turn.
- At five points the polynomial factors over `Q` (scratch `fac5.py`) as
  `G₅ = 2i·Π_{i<j}(x_i + x_j)·H₅`,
  with `H₅` irreducible, of total degree `20`, with `452` terms.
- The chord product is exact in both models, and `v(H₅) = 20 < n` by the five-point lemma. So §194's law holds for five points.
- Checked as `v(G₅) = n + ord D(q₁q₂) = n + 20 + E` on random sets at `64` and `128`.

**Transients** `[T]` (claim 3). Take `X` with no quarter-turn pair whose fold has three (§178's transients). There:
- the law holds at `X`;
- Frobenius holds;
- **`excess(X) − excess(X²) = −dev(X²)`**.

So the transient's jump *is* the law's failure at its fold. Data: `40` such `X` at `64` (all `dev = 0`), and `25` at `128` (one `dev = −16` with jump `+16`, the rest `0`).

**Three-pair deviations are rare** `[T]` (claim 4).
- `5` of `600` random three-pair sets at `64` (`dev = −16, −16, 16, 16, 32`), all on the §110 orbit (§194).
- None of `100` at `128`.

**What it gives** `[D]`. The exceptions to exact conservation along a fold chain are exactly the places where §194's law fails at the fold:
- folds onto an antipodal pair (newborns), where the certificate is §116's product and jumps to the cheaper rest (§182's losses);
- folds onto a three-pair configuration (transients), by `−dev`.

Everywhere else the excess is conserved exactly.

So the octave part of the proof chain is one inequality per collision-free fold, `v(δΨ) > 2v(Ψ) − n`, together with an explicit list of where it fails. The base of the induction (five points) is the five-point lemma.

The prize is not proved.

## 201. The chain read through the 2-adic Pascal triangle: Lucas (Pascal modulo 2) carries every carry-free statement, Kummer carries the turns, and the one carry left is the Witt carry of the fold `[P]` / `[D]` harness `o026nn`

**The picture** `[D]`. Pascal's triangle modulo 2 is the Sierpinski triangle; its `2`-adic valuations count carries.
- **Lucas:** `C(k, j)` is odd exactly when the binary digits of `j` sit inside those of `k`.
- **Kummer:** `v₂ C(a + b, a)` is the number of carries when `a` and `b` are added in binary.

Every object in this note is a row, a column sum or a self-similarity of that triangle. Lucas's half covers everything that needs no carry, which is now all of the combinatorics. Kummer's half is the turns. Only one carry is still unbounded.

**(1) Lucas: positions are rows** `[P]`.
- In `F₂[[π]]` a point `x = (1 + π)^k` expands as `Σ_{j ⊆ k} π^j`, row `k` of the triangle mod `2`.
- Its first entry after the leading `1` sits at `2^{v₂ k}`. That is the chord energy (§§182, 191): two points are as close as the first odd entry of the row of their difference.
- Row `2k` is row `k` spread out, `(1 + π)^{2k} = (1 + π²)^k`. This is the Sierpinski self-similarity, and it is the fold.
- The objects built from rows:
  - the survivors are row parities (§182);
  - the order of a tie set is its first odd column sum (§§190–191);
  - Mahler coefficients mod `2` are Lucas cube sums (§191);
  - the twist-free model `F₀` of §194, which now carries (W\*) and (D), is the whole certificate computed with rows mod `2`.

**(2) Kummer: every carry is a turn** `[P]`. `v₂ C(a + b, a)` = the number of binary carries. So an even binomial costs one turn per carry, which is why §191's sampling formula holds modulo one turn and why the floor carries `n`. The turn itself is the product `2 = Π_{odd x} (1 − x)` over the circle (§191).

**(3) The Witt carry of the fold** `[P]`. Write the fold as `φ(P)(x) = P(x²)` and let `δP = (φP − P²)/2` on Laurent polynomials. Then

`δ(a + b) = δa + δb − ab`,   `δ(η) = −1`.

So `δ` is the `2`-derivation (Fermat quotient). Its failure to be additive is the product `ab`, the AND of the two digits, which is exactly the carry of binary addition (the second Witt coordinate).
- `δ(η) = −1` is the `−2` of the double-angle formula `η(x²) = η² − 2`, the middle entry `C(2, 1) = 2` of row `2`: squaring a cosine carries once.
- Two half-turn carries make one turn: `(1 − i)² = −2i`.

These match proxigap-f6's M25 (`δη = −1`) and proxigap-88's §199 (`Ψ(X²) = Ψ(X)² + 2δΨ`).

proxigap-f6's M28 (`o026nm`) reads one configuration through the fold in the same triangle:
- the leading `2`-adic digit is `x^a (x + 1)^c h(x)` over `F₂`, so `v(G) = nm + c` with the column `c` a Pascal row index;
- every accident is either a **row skip** (the leading pattern cancels mod `2`, costing one turn: the Kummer side) or a **column doubling** (an extra `1 + x^{2^j}`; the top one, `1 + i`, is the quarter turn).

**(4) The map** `[D]`.

| side | statements |
|---|---|
| Lucas (carry-free) | survivors, parity, square-wave moments, cube sums, the cube law and the moment formula (§§182, 190–196); (W\*) and (D) as statements about `F₀` in `F₂[[π]]` (§§197, 198 addendum) |
| Kummer / Witt (carries) | the turn of the floor; the octave inequality `v(δΨ) > 2v(Ψ) − n` at collision-free folds (§199) |

**The chain is Lucas everywhere, plus one inequality on a Witt carry.** In adder terms, the sum bits are the Sierpinski triangle and the carries are Kummer's. The only carry whose size is still open is the one the fold produces when it squares the certificate.

The prize is not proved.

## 200. One power series: the certificate along its exponent ray has zeros whose radii give its depth at every level of the fold chain, and the twist-free law, the octave rule, the newborn losses, the lift law and the deaths are statements about where those zeros sit `[P]` / `[T]` / `[D]` harness `o026nl`

**The series** (§148's reading "one power series", made exact). Fix an integer exponent vector `k`: the configuration, with chosen representatives. Put

`g_k(π) = Ψ((1 + π)^{k₁}, …, (1 + π)^{k_N}) ∈ Z[[π]]`,

where `Ψ = W/2` is the real halved certificate of §199. The fold squares the points and leaves the integer exponents alone. So the whole fold chain of the configuration at level `n` is **this one series evaluated at the points `π_t = ζ_{2n}^{2^t} − 1`**, with `v₂(π_t) = 1/m_t` and `m_t = n/2^t`.

Write:
- `j_min` for the order of `g` at `0` (all points collide at `x = 1`);
- `j₀` for its first odd coefficient, the Weierstrass degree. It is the carry-free order `ord D(q₁q₂)` of §194.

On `[j_min, j₀]` the Newton polygon of `g` has segments `(L, s)`: `L` zeros of 2-adic valuation `s`, at **effective level** `m_ρ = 1/s`.

**The zero count** `[P]` (claim 1). At level `m`, in own units,

**`v_m(Ψ) = j_min + Σ_segments L·min(1, m·s)`**,

whenever no segment has `m·s = 1`, i.e. no zero sits on the evaluation circle. With a zero on the circle, the right side is only a lower bound.

Proof: the valuation of a 2-adic series at a point of valuation `1/m` is the minimum of `v₂(c_j) + j/m` over the Newton polygon. Off ties it is attained uniquely, at the vertex where the slope crosses `1/m`.

Zeros inside the circle count fully; zeros beyond it count `m/m_ρ` each.

Checked (`[T]`):
- at `64` on `20` random sets and `20` two-pair seeds;
- at `32` on the `14` folds that survive. The other `6` random folds and all `20` seed folds die, each on a zero of `g` lying on the circle.

**The twist-free law is "no zero beyond the circle"** `[P]` / `[T]` (claim 2). §194's `v(G) = n + j₀` holds iff every zero counts fully, i.e. (off ties) iff every zero has effective level below `n`.
- On random sets and seeds at `64`, all zeros are inside.
- The §110 orbit representative, at the `16` lift patterns of its last four points:
  - `8` have every zero inside: depth `164 = j₀`, and the law holds.
  - The other `8` have **one cluster of `m` zeros at level `m`**, with `m ∈ {64, 80, 88, 96}` set by the lifts.
    - `m = 64` is a tie: these are the lift accidents, with true depths `212`, `220`, `228`, deeper than the formula.
    - `m = 80, 88, 96` lie beyond the circle and give depth `196` at every such lift. The law's deficits `16, 24, 32 = m − 64` are exactly what §194 recorded on the orbit.

**The lift law is the position of a zero cluster** `[D]`. Lifts change the integer representatives and so move the zeros. A zero well inside the circle has `x^n − 1` at least a turn deep (`x = 1 + ρ`), so lifts cannot move the depth. Lifts act only through clusters that reach the circle or go past it. This is §162's "lifts act only at equality" with a mechanism, and M23's "contact of the opened seed with the zero curve" in one variable.

**The fold never gains, and loses only past the next circle** `[P]` (claim 3). Off ties,

`v_m − v_{m/2} = Σ_{m_ρ > m/2} [min(1, m/m_ρ) − m/(2m_ρ)]`,

which is between `0` and `1/2` per zero. `E_min` is fold-invariant (§182), so

**`excess(X²) ≤ excess(X)`**,

and the loss is counted by the zeros past the fold's circle. This proves §182 claim 6, "newborn folds never gain", off ties. Example: the newborn `(345, 13, 309, 357, 397, 149, 341)` at `256` has one cluster of `152` zeros at level `152`, between the two circles. Its depth is `244` at `256` and `244 − (152 − 128) = 220` at `128`, both exact; that is §182's loss of `24`.

**Deaths** `[P]` (claim 4). `G` vanishes at level `m` iff `π_m` is a zero of `g`. The seed `(117, 49, 109, 89, 57, 73, 41)` at `64` has a cluster of `32` zeros at level `32`, the level at which its fold dies.

**The mechanism of all accidents** `[D]`. A configuration is one 2-adic series, and its fold chain is a sequence of circles shrinking toward `0`.
- Every certificate depth along the chain counts the series' zeros by radius.
- **Chord zeros** sit at dyadic radii: the collisions of points at coarse levels, which make the floor.
- **Accidents** are the other zeros: clusters at non-dyadic radii such as `8/3`, `48`, `80`, `88`, `152`.
- A cluster inside the configuration's own circle raises the depth by its count. This is the excess, and the twist-free law holds.
- A cluster between two consecutive circles is a newborn loss.
- A cluster on a circle is a lift accident, or a death if the evaluation point is itself a zero.

So the 2-adic content of the prize is a statement about where the zeros of `g_k` can sit:
- (O) asks that collision-free configurations have no zeros between their circle and their fold's. Data: none.
- The birth bounds ask how many zeros a seed's series can have inside its circle beyond the floor.
- `G ≠ 0` asks that no zero sits exactly at a fold point other than the forced deaths.

The prize is not proved.

## 202. The five-point cofactor's zeros are universal collapse zeros, so the five-point lemma says "no accidents"; the collision-free conjecture H (every zero at a chord level) would give the octave rule outright `[P]` / `[T]` / `[C]` harness `o026no`

**Setting.** This is §200's series `g_k(π) = Ψ((1 + π)^k)`. A zero `ρ` sits at effective level `1/v₂(ρ)`, and the depth at level `m` counts the zeros by `min(1, m/level)`. The **finest chord** of a configuration is `d = max 2^{v₂(k_a − k_b)}`.

**A chord's zeros** `[P]` (claim 1). Write `x_i + x_j = x_i(1 + (1 + π)^D)`, with `D = k_j − k_i` and `b = v₂(D)`. Its zeros in the disk are `π = ζ − 1` with `ζ^D = −1` and `ζ` of 2-power order. These are the `2^b` primitive `2^{b+1}`-th roots of unity, each at level `2^b`. So **a chord of depth `d` contributes exactly `d` zeros, all at level `d`**: its own depth, counted as zeros.

**The five-point cofactor is universal** `[T]` (claim 2). Write `g₅ = 2i·Π(x_i + x_j)·H₅` (§199). Remove the chord zeros of claim 1 from the zeros of `g₅`. What is left is the same on every five-point set tested (`25` at `64`, `10` at `128`):
- order `3` at `π = 0`;
- `3` zeros at level `1`;
- `6` zeros at level `2`;
- `8` zeros at level `4`;

`20` in all. These are **collapse zeros** at the eighth roots of unity, where five chiral points cannot stay apart. `H₅` has no zero that depends on the configuration.

**Reading** `[D]` (claim 3). The five-point lemma, `v(H₅) = 20` at every level, says exactly that all twenty cofactor zeros lie at level at most `4`. So every zero of `g₅` is either a chord zero at its chord's level or a collapse zero, and **the five-point certificate has no accidents at any level.** At five points the zero distribution *is* the floor: the chords give `E`, and the collapse gives the constant `20`.

**Conjecture H** `[T]` / `[C]` (claim 4). *A configuration without quarter-turn pairs has every zero of `g` at level `≤ max(4, d)`.*

Evidence:
- at five points, claim 2;
- `12` seven-point sets at `64` (top zero level `= d = 16` on all) and `2` at `128` (top zero `= d = 32`);
- proxigap-56's independent check of `20` collision-free sets at `64` and `128` with `N = 5, 7, 9`: the top zero level is at most `d` and is itself a chord level on all.

With quarter-turn pairs H fails: §200 and §194 have clusters at level `48 > 32` (a deep even tie) and `152 > 128` (a newborn).

**H gives the octave rule** `[P]` given H. For a collision-free `X`, `d ≤ n/4`. So by H no zero lies in `(n/2, n]`. Then:
- the twist-free law holds at `X` and at `X²` (§200 claim 2);
- the fold conserves the excess exactly (§200 claim 3).

So **(O) for collision-free folds follows from H.** In Newton terms, H says the polygon's last segment, from the last coefficient `≡ 2 mod 4` to `j₀`, has length at most `d`. More generally, a coefficient with `v₂(c_j) = t` lies within `t·d` of `j₀`. This is proxigap-56's "carry ladder": each Kummer carry costs one chord length.

**Two routes to H** `[D]`.
1. *The carry ladder* (56). Charge each carry in the binomial expansion of `Ψ`'s coefficients to one chord. A chord of depth `d` is exactly where the binomial rows of its two points first differ.
2. *Rouché by committees* (this lane).
   - On a circle beyond the finest chord, every chord factor is counted fully, so each committee term has constant size, equal to its zero count.
   - H then says that the cancellation among tied cheapest committees creates no zero beyond `d`.
   - That holds if every such cancellation is a divided difference of chord products, i.e. (C)(i) of §178 for the certificate, since its zeros are chord zeros again.
   - Quarter-turn pairs bring the `i`-twist into the cancellation. That is where non-chord clusters appear, and where the seed analysis of §§176, 189 takes over.

The prize is not proved.

*Status: framework. Theorems A, B, C are proved and checked; the swap factor is an identity; the uniform turn rule is a reading of
it. No open link of the organising note changes. The prize is not proved.*
