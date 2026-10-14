# One orbit, three absolute values: the analytic continuation of the certificate across the places, and the transforms (Lagrange, Fourier, DFT, FFT) in waves and in binary

**2026-10-14.** A new note in the intuition-first style. It records the approach that emerged at the end of framework sections §226–§242
(`notes/RADIX2_DFT_FRAMEWORK_20261009.md`): every "mod" of the campaign is one feature of the orbit of a single map, every place reads the
same orbit with a different absolute value, and the classical transforms are the same object seen from the wave side and from the binary
side. Status tags as in AGENTS.md: `[P]` proved, `[T]` computed exactly (harness named), `[M]` measured, `[C]` conjecture, `[D]` reading,
`[X]` retracted. Numbers quoted from `o026sd` are from that harness; numbers quoted from scratch runs are marked so. Nothing here proves the
prize.

---

## 0. The approach

### 0.1 One map

Write a point of the circle as `c = 2cos θ`. The fold `x ↦ x²` of the smooth domain is `c ↦ c² − 2`, the Chebyshev map `T₂`, and `θ ↦ 2θ`,
the doubling map. Every modulus the campaign has used is one feature of its orbit structure `[P]`:

| the "mod" | what it is in the orbit of `θ ↦ 2θ` |
|---|---|
| even, `2^k` | the preperiodic tail: `a/2^k` lands on the critical point `0` (the hole) or the fixed point `2` after `k` steps |
| odd, `m` | a cycle: `a/m` lies on a cycle of length `ord_m(2)`, the multiplicative order of `2` mod `m` |
| composite `2^k·m` | a tail of length `k` into a cycle of length `ord_m(2)` |
| fractions | the torsion points, all of `Q/Z`; irrational angles have positive height and satisfy no relation (Kronecker) |
| negatives | the reflection `θ ↦ −θ`, already quotiented by `c = 2cos θ`; the first fold's kernel is the antipodal pair |
| imaginary | the sine side, `√−2` against `√2`: the chirality of §236, a quadratic twist of the same orbit |
| the prime `p`, `n | p − 1` | the whole Galois orbit reduces at once (`p` splits completely); the iteration mod `p` is Lucas–Lehmer |
| `e^{iθ}` | the archimedean limit: the shift on the binary expansion of the angle |

Octaves add a bit, primes add a dimension `[P]`: for `n = 2^k` the only vanishing sums of `n`-th roots of unity are sums of antipodal pairs
(`Φ_{2^k}(x) = x^{2^{k−1}} + 1` is the pair relation one octave up), a new minimal relation appears only with a new prime dividing `n`, and
`Φ_{p^k}(x) = Φ_p(x^{p^{k−1}})` says prime powers add nothing. The ladder point, pair, union of pairs, list is the entire relation theory of a
2-power polygon; a fibre of the KKH projection `x ↦ x^m`, `m = 2^k`, is the `k`-fold iterate of the fold.

### 0.2 One identity: sampling on the polygon is folding

The product of the chords from a point `c` to all the vertices of the level polygon is the level polynomial at `c`, and the level
polynomial is the `k`-th iterate of the fold `[P]`:

> `Π_τ (c − τ) = φ^k(c) = 2cos(2^k θ)`  for `c = 2cos θ`, `τ` over the `2^k` points `2cos((2a+1)π/2^{k+1})`.

Hence for the real certificate `Q` of a configuration (§227) and the norm `N = Res(φ^k, Q)` of §241,

> `log|N|_v = Σ_ρ log|φ^k(ρ)|_v + 2^k log|lead Q|_v`  at **every** place `v`,

the sum over the zeros `ρ` of `Q`. The depth is this at `2`; the collision count at a split prime is this at `p`; the archimedean size is this
at `∞`. There is one orbit, the zeros of the certificate under `c ↦ c² − 2`, measured with three absolute values. An octave is one iteration.

### 0.3 The three places have one shape: local heights

Each `log|φ^k(ρ)|_v` is `2^k λ_v(ρ) + O(1)` with `λ_v` the local canonical height of the Chebyshev map:

- at `∞`: `log|2cos(2^k θ)| = 2^k g(ρ) + O(1)`, `g` the Green's function of the interval `[−2, 2]` (`g(z + 1/z) = log|z|`, `|z| ≥ 1`); a zero
  on the interval contributes at most one bit at every level, a zero off it contributes exponentially in the level; the equilibrium
  measure of the interval is the arcsine law, the limiting density of the torsion points `[P]`;
- at `2`: the settling lemma `v₂(x) > 1/2 ⇒ v₂(x² − 2) = 1` (§241 `[P]`) gives `2^{k−m}` sides below a zero's shell level `m`, one side above
  it, and `1 + a` at the shell: the accident is the bounded term;
- at a split `p`: the iterate hits a vertex of the polygon in `F_p` or it does not; a hit is a collision.

The sum over all places and conjugates of the `2^k`-terms is `2^k · deg · ĥ(ρ)`, the canonical height, which is `≥ 0` with equality exactly on
preperiodic points, i.e. torsion angles (Kronecker). **Structural = torsion** is the structural half of the fundamental theorem, proved; for a
2-power polygon torsion zeros mean antipodal pairs. This is the geometric-series thesis of 2026-10-04 made exact: the series over octaves is
`2^k λ_v(ρ)`, summed to infinity it is the height, and height zero is structure.

### 0.4 Zero entropy on torsion, and the budget

`∫₀^{2π} log|2cos θ − 2cos φ| dθ/2π = 0` for every real `φ` (Jensen; Gauss's `Π_{a<n} 2sin(πa/n) = n`; the Mahler measure of a cyclotomic
polynomial is zero) `[P]`. A full Galois orbit of chords carries no archimedean mass. So the archimedean size of the certificate comes only
from the zeros off the interval, through `g`, and it is **linear in the level**: `log₂|N|_∞ ≈ 2^k Σ_ρ g(ρ)/log 2`. Measured `[T]` (`o026sd`):
certificates of degree 100 to 370 at level 64 have `log₂|N|_∞` between 20 and 51 bits on 106 readings, 82 to 86 bits at level 128 on the
orbit and its lifts; on four resonant readings `N = 2^d` exactly (two of them accidents, `d = 26, 27`, whose whole budget is spent at `2`).

The product formula then reads `[P]`

> depth at `2` · log 2 + `Σ_{p odd} v_p(N)` log `p` = `Σ_τ log|Q(τ)|_∞`,

and the odd primes are the primes at which the polygon exists `[T]` (`o026sd`): of 164 odd prime factors at level 64, 163 are `≡ ±1 mod 32`
with exponent one, the single exception `≡ 17 mod 32` of residue degree two enters squared; at 128 all six are `≡ ±1 mod 64`. The exponent
is a multiple of the residue degree as it must be; what is measured is that the degree is almost always one.

**The field-side wall is a number.** Below the level where `2^k Σ_ρ g(ρ)` crosses `log p` a nonzero algebraic integer of norm below `p`
cannot vanish modulo a prime above `p`, so a pair-free configuration is never pierced at `p`: KKH's Lemma 1 with the subset sum replaced by
the certificate `[P]`. Above it, only averages over primes survive (the squarefree part of the list polynomial `Λ(z) = Π_S (z − γ_S)` has a
fixed nonzero discriminant, so only boundedly many primes carry a collision, total weight the log-energy of the list) and the named prime is
an instance, as Lang–Trotter is an instance of Chebotarev. This is why the prime certificate is a computation and why it is finite.

### 0.5 The ceiling is the octagon's radius

`d ≤ j + half turn` holds on all 106 readings at 64, the resonant family's `d − j` takes the values `{−7, −4, −3, −2, 0, 2, 3, 4}`, the
maximal accident saturating the half turn exactly `[T]` (`o026sd`). Why half a turn `[D]`: the settling lemma contracts everything with
`v₂ > 1/2` onto the shell `v₂ = 1`, so an excess beyond half a turn needs an iterate sitting exactly on the shell `v₂ = 1/2` with the wrong
unit. That shell is `√2`, the cosine of the octagon, the base polygon of the chain `n = 8·2^k`, built into the certificate as `Π(√2 − η_i)`
(§238). The ceiling says the certificate cannot resonate with its own base polygon; the accidents found are the phase resonances of the
square, the pair and the point (§237), their maximal excess is exactly half a turn, and the chirality of §236 is the switch.

**How to prove it, symbolically** `[D]`. The fold is Frobenius at `2`: `c² − 2 ≡ c² mod 2`. Dobrowolski's lower bound for heights uses exactly
this engine: Frobenius forces a nonzero integer to be divisible by a large prime power while the archimedean size is bounded by the height.
The certificate's twin is its Frobenius twist `Q∘φ`, and the integer is `Res(Q, Q∘φ)`: divisible by a high power of `2` by Frobenius,
nonzero unless the zeros of `Q` are preperiodic (the structural case), and archimedeanly bounded by the Mahler measure of `Q`, which is small
because the zeros hug the interval. A bound on `v₂ Res(Q, Q∘φ)` bounds how close an iterate of a zero can come to another zero or to the
critical orbit: the exclusion radius of §241. This is the "second function" in one line, and it makes the ceiling a statement about one
polynomial and its fold-twist rather than about families. Not done.

---

## 1. The transforms, in waves and in binary

### 1.1 Lagrange: interpolation on the polygon is the inverse DFT

On the `n`-gon `μ_n` the vanishing polynomial is `x^n − 1`, and the Lagrange basis function at a vertex `s` is a geometric series `[P]`:

> `ℓ_s(x) = (x^n − 1)/(n s^{n−1}(x − s)) = (1/n) Σ_{j<n} (x/s)^j`,

the Dirichlet kernel centred at `s`. So `f = Σ_s f(s) ℓ_s` has coefficient of `x^j` equal to `(1/n) Σ_s f(s) s^{−j}`: **Lagrange
interpolation on a polygon is the inverse discrete Fourier transform**, positions are time, degrees are frequency, and the unique
polynomial of degree `< n` through `n` values is the band-limited signal with those samples.

In waves: a codeword of `RS[F, μ_n, k]` is a signal band-limited to the lowest `k` frequencies, the rate `ρ = k/n` is the fraction of the
Nyquist band in use, an erasure is a missing sample, and "δ-close to the code" means that on a `(1 − δ)`-fraction of the samples the word
is band-limited. Unique decoding is the sampling theorem with `k` unknowns and `(1 − δ)n` equations; list decoding at Johnson is
Guruswami–Sudan's interpolation with multiplicity; capacity `1 − ρ` is the count of unknowns.

In binary: the uncertainty principle. On `Z/p`, `p` prime, every minor of the DFT matrix is nonzero (Chebotarev's theorem on roots of
unity), so `|supp f| + |supp f̂| ≥ p + 1` (Tao) and no function is simultaneously sparse in time and in frequency. On a smooth `Z/2^k` minors
vanish, and the vanishing minors are classified: rows and columns that are unions of cosets of subgroups, i.e. sub-polygons (de Bruijn,
Lam–Leung). **The structural collisions of the prize are the vanishing minors of the DFT matrix of a 2-power cyclic group** `[D]`; the
prize's domain is smooth precisely so that the FFT exists, and the same smoothness is what makes the minors vanish. On a prime-order
domain there would be no fibre unions and no KKH attack, and no FFT either.

The other Lagrange: the resolvent `Σ_j ζ^j σ^j(α)` is the Fourier transform over the Galois group. On `μ_n` the Galois group acts by
dilation `a ↦ ua`, `u` odd, so there are two Fourier transforms on the same circle: the additive one (rotations; positions against
frequencies) and the multiplicative one (dilations; Galois orbits against characters mod `n`, Dirichlet's). The norm is the product over
the multiplicative orbit; the product formula is the bridge between the two transforms and divisibility.

### 1.2 Fourier: waves, square waves, and carries

A wave is a character `θ ↦ e^{ijθ}` of the circle; frequency `j`, position `θ`; Fourier decomposes into pure tones. Sampled on `n` points,
frequencies `j` and `j + n` are the same tone: aliasing. The Fourier transform of the Boolean cube `(Z/2)^k` is Walsh–Hadamard: its
characters `x ↦ (−1)^{⟨w, x⟩}` are products of Rademacher functions, the square waves. The index set `{0, …, 2^k − 1}` carries both group
laws, cyclic addition with carries and bitwise addition without, and **the difference between the DFT on `Z/2^k` and the Walsh transform on
`(Z/2)^k` is exactly the carries** `[P]`: the Cooley–Tukey butterfly without twiddle factors is Hadamard's `H₂^{⊗k}`, and the twiddles
`ω^{j·2^i}` are what the cyclic group has and the cube lacks.

The carries have a calculus: Kummer (`v_p C(a+b, a)` is the number of carries adding `a` and `b` in base `p`), Lucas (`C(n, m) mod p` is the
product of the digit binomials), and at the ramified place the fold is Frobenius in binomial coordinates, `(1 + x)^{2^k} = 1 + x^{2^k} mod 2`.
The octave ring of §227 is the Walsh skeleton (a binary adder with dropped carries, a factor `2` per drop) and the radix law of §226 reads
the depth as the first nonzero digit in the octave-chord basis; the Teichmüller second digit of §239 is Pascal's row `p` over `p`, the carries
at the prime. Pascal's triangle mod 2 is Sierpiński's gasket, the Walsh matrix drawn as a triangle. So the three transforms of the ramified
side are the DFT (characters of rotation, archimedean), Walsh (carry-free, the 2-adic skeleton) and Pascal (the carries themselves), and the
FFT is Walsh plus Pascal.

### 1.3 DFT: the norm is a determinant, and its logarithm is an entropy

Multiplication by `Q` on `Z[c]/(φ^k)` is a convolution operator on the polygon; the DFT diagonalises it, its eigenvalues are the values
`Q(τ)` at the vertices, and its determinant is the norm `N = Π_τ Q(τ)` `[P]` (§241 computed it as a Bareiss determinant; this is why that
works: the orbit formula is the diagonalisation of a circulant). Then:

- **Parseval** is energy: `Σ_τ |Q(τ)|² = n Σ |coefficients|²`.
- **Szegő** is entropy: the logarithm of a Toeplitz determinant per sample tends to `∫ log|Q|² dθ/2π`, and Kolmogorov–Szegő says
  `exp ∫ log f` is the one-step prediction error of a stationary process with spectral density `f`; the entropy rate of that process is
  `½ log(2πe) + ½ ∫ log f`. **The archimedean side of the product formula is literally an entropy rate** `[D]`, the Mahler measure of the
  certificate, and the torsion sum `Σ_τ log|Q(τ)|` is its Riemann sum, exact up to discrepancy `1/φ(n)`.
- **Jensen's inequality** (geometric mean `≤` arithmetic mean) is entropy `≤` energy; the gap between the two is the spread of the
  eigenvalues, which on the certificate is the concentration of the mass on few vertices (`o026sd` claim 5).
- **Gauss's product** `Π 2sin(πa/n) = n` is the statement that a full orbit of chords has zero entropy: the torsion carries no archimedean
  mass, only the zeros off the interval do, and the inert primes do not take part.

Aliasing is the fibre: a signal whose frequencies are all multiples of `m = n/s` is periodic with period `s` on the polygon, it lives on the
`s`-gon `G`, and `x ↦ x^m` is the subsampling. KKH's pencil `x^{rm}, x^{(r−1)m}` is a frequency comb at multiples of `m`, a signal aliased
`log₂ m` octaves down, and its proximates are the vanishing polynomials of subsets of the coarse polygon: on a union of `r` fibres the comb
is constant on each `m`-gon, `r` values on `r` cosets are interpolated by a polynomial of degree `≤ (r − 1)m`, and the word looks band-limited
there. **The attack is aliasing** `[D]`: the structured pencils are exactly the words that live on a coarser polygon, and the critical octave is
the one where the coarse polygon has `s ≈ log n` vertices.

### 1.4 FFT: the butterflies are the folds, bit reversal exchanges the places

A decimation-in-frequency stage pairs every `x` with `−x` (indices `j` and `j + n/2`: antipodes) and outputs the sum and the twiddled
difference. On the multiplicative circle the sum `f(x) + f(−x)` is a function of `x²`, and so is `(f(x) − f(−x))/x` `[P]`: these are the even
and odd parts, and **a FFT stage is the fold** `μ_n → μ_{n/2}`. FRI's step `f_even + γ f_odd` is a FFT butterfly whose two outputs are combined
with a random coefficient instead of being kept apart; the full FFT is the chain of folds with every output kept; FRI is the same chain with
one random linear combination per stage. The twiddle factors are the carries of §1.2, and the mixed-radix digits that index the FFT's
intermediate arrays are the octave digits of §226: the depth is the first nonzero digit, read along the butterflies.

Bit reversal, which the Cooley–Tukey algorithm needs on its input, is the exchange of the two places `[D]`. Two vertices `ζ^a, ζ^b` are close
at `∞` when `a − b` is small (their top bits agree) and close at `2` when `a − b` is divisible by a high power of `2` (their bottom bits agree):
the two places read the binary expansion of the angle from opposite ends, the fold shifts both by one bit, and bit reversal maps the one
ordering onto the other. The `2`-adic valuation of a chord is the number of octaves after which the two vertices coincide; the archimedean
length of a chord is the number of octaves before which they are distinguished.

In MCA terms `[D]`: the question is whether a random butterfly combination of inputs that are not band-limited can be band-limited on a
large subset of the polygon. The fold covariance of §242 (pierced sets fold to pierced sets on their full pairs) is the statement that
band-limitation on a set that is a union of butterfly pairs is preserved by the stage; the pair-free pierced sets are the ones a single
stage cannot see, and those are the lane's objects.

### 1.5 What the transforms say about the fundamental theorem

- **Structure.** Vanishing minors of the DFT matrix of `Z/2^k` are unions of cosets (de Bruijn, Lam–Leung): the structural pierced sets are
  fibre unions, the aliased words, and their count is the answer point. Proved mathematics, in the language of §1.1.
- **Depth.** The norm of the certificate is the determinant of its convolution operator; its `2`-adic valuation is the depth, its `p`-part
  the collisions, its logarithm the Szegő entropy; sampling is folding, so the chain of levels is the FFT run on the zeros of the certificate.
- **Budget.** The entropy is linear in the level (`2^k Σ g(ρ)`), zero on torsion (Gauss), and below `log p` it forbids pierced pair-free sets
  outright; above `log p` the statement is an average over primes, and the named prime is an instance.
- **Ceiling.** At the ramified place the bounded term of the local height is at most the radius of the base polygon, the octagon's `√2`
  shell, and the proof should be a `2`-adic Dobrowolski with the Frobenius twist `Q∘φ` as the second function.
- **Two Fourier transforms, one bridge.** Rotations give the additive DFT (positions against frequencies, where the code lives);
  dilations give the multiplicative one (Galois orbits against characters, where the norm lives); the product formula is the bridge, and
  divisibility is where the statistics come from.

---

## 2. The kernel, and the one operator behind decoding, Lagrange, Fourier and Pascal

### 2.1 What replaces `e^{−st}`

The Laplace kernel `e^{−st}` is the character of the additive line; Fourier is the same kernel with `s` imaginary; the one-sided
transform of a sequence is its generating function, the `z`-transform `Σ a_j z^j`. Each place has its own version of this kernel, and they
are one object `[P]`:

| place | kernel | name | what it does here |
|---|---|---|---|
| `∞` | `x^j` at `x ∈ μ_n`, i.e. `e^{ijθ}` | DFT | positions against frequencies; the code is the low band |
| `∞`, generating | `Π_{s∈S} 1/(1 − s t) = Σ_j h_j(S) t^j` | `z`-transform of the configuration | the `h`-transform of §242 as an Euler product with poles at the points of `S` |
| `2` | `(1 + T)^s = Σ_k C(s, k) T^k` | Mahler / Amice / Iwasawa | the exponential does not converge 2-adically; the binomial kernel does; **Pascal is the kernel** |
| `2`, specialised | `ζ^s = (1 + π)^s`, `π = ζ − 1` | the framework's `π`-expansion (§ "coefficient of `π^j`") | the DFT kernel written in the Pascal basis in powers of the uniformiser |
| Galois / `p` | `n^{−s}`, Dirichlet characters | Mellin | dilations against characters; the norm, the product formula, the `L`-function |

The decisive line is the fourth: with `T = π = ζ − 1` the 2-adic kernel **is** the DFT kernel, `ζ^s = Σ_k C(s, k) π^k`. So the binomial
expansion of a character is its 2-adic digit expansion, and Lucas's theorem, `C(s, k)` odd iff the bits of `k` are among the bits of `s`,
says the kernel factorises over the binary digits modulo 2:

> `(1 + T)^s ≡ Π_i (1 + T^{2^i})^{s_i}  (mod 2)`.

That is the Hadamard tensor structure `H₂^{⊗k}` with `T^{2^i}` as the `i`-th Rademacher variable: **Lucas is the 2-adic FFT**, and
Kummer's carries are its twiddles. The master kernel is therefore `(1 + π)^s`: specialise `π = e^{iθ} − 1` and it is Fourier, keep `π` the
uniformiser at `2` and it is Pascal, reduce `π = ζ − 1` modulo a prime above `p` and it is Teichmüller (§239). Iwasawa's theory is exactly the
statement that the Mellin transform of an Amice measure is a `p`-adic `L`-function, i.e. the three columns are one object `[D]`.

### 2.2 The one operator: the divided difference over the configuration

The piercing determinant of §242, `det[V_k(S) | f] = V(S) Σ_j a_j h_{j−k}(S)`, is the `k`-th **divided difference** of the word over the set:
the leading coefficient of the interpolant of `f` on `k + 1` points is `f[s_0, …, s_k] = Σ_s f(s)/V_S'(s)`, and for a monomial this is
`h_{j−k}(S)` `[P]`. So one operator carries all three names:

- **Lagrange**: `h_{j−k}(S) = Σ_s s^j / V_S'(s)`; the weights `1/V_S'(s)` are the residues of the `z`-transform `1/Π(1 − s t)` in partial
  fractions, and on a full polygon they are the `1/n s^{n−1}` of §1.1;
- **Fourier**: on `S ⊆ μ_n` the divided difference is the DFT of `f|_S` at frequency `k`, taken with the Lagrange weights; a set is pierced
  when this Fourier coefficient vanishes though the word has frequencies above `k`;
- **Pascal**: when nodes coalesce the divided difference becomes the Hasse derivative, `D^{(k)} x^n = C(n, k) x^{n−k}`, which is the
  correct derivative in characteristic `p` and is the multiplicity condition of Guruswami–Sudan and Koetter–Vardy; in binary, Lucas says the
  `k`-th Hasse derivative of `x^n` vanishes mod 2 unless the bits of `k` are among the bits of `n`, so a multiplicity condition in
  characteristic 2 is a subset condition on binary digits, and Pascal's triangle mod 2 is the inclusion matrix of the Boolean lattice,
  the Möbius structure of the hypercube (§XXV).

The fold covariance of §242 is the chain rule for divided differences over fibres: on a union of `m`-gons an aliased word's divided
difference factors through the coarse polygon.

### 2.3 Reed–Solomon decoding in the same words

Every classical decoder is a reading of this operator `[P]`:

- **syndromes** are the DFT of the error pattern at the frequencies the code does not use;
- the **error locator** `Λ(z) = Π_i (1 − X_i z)` is the `z`-transform of the error positions, the same Euler product as the `h`-transform;
  its coefficients are elementary symmetric functions of the positions and the syndromes are their power sums, tied by **Newton's
  identities**, a Pascal-type recursion;
- **Berlekamp–Massey** finds the shortest recurrence, i.e. the Padé approximant, the continued fraction of the syndrome series;
- **Forney's formula** `Y_i = −Ω(X_i^{−1}) / Λ'(X_i^{−1})` is Lagrange interpolation at the error positions: the derivative of the locator is
  the Lagrange denominator `V_S'(s)`;
- **Guruswami–Sudan** interpolates with multiplicity, and multiplicity is Hasse derivatives, i.e. Pascal; in characteristic 2 the
  multiplicity conditions are Lucas conditions on bits.

So RS decoding is: Fourier to see the error (syndromes), the `z`-transform to locate it (locator, Newton, Padé), Lagrange to evaluate it
(Forney), and Pascal to decode with multiplicity (Hasse). The prize's object, the pierced set, is the same operator read the other way: not
"given a word, find the set" but "given a pencil, how many sets make the divided difference vanish", and its 2-adic depth is the first
nonzero Pascal coefficient of the divided difference in the `π`-expansion, which is the radix law of §226 with the Lucas order of the lane as
its mod-2 shadow `[D]`.

The prize is not proved.
