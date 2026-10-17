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

---

## 3. The certificate as a Coleman system

### 3.1 The tower is Lubin–Tate for the prime 2

The 2-power torsion of the formal multiplicative group is `{ζ − 1 : ζ ∈ μ_{2^∞}}`, the tower `Q₂(μ_{2^k})` is the Lubin–Tate extension of `Q₂`
for the uniformiser `2` and the formal group `Ĝ_m`, its Galois group acts by `[u]`, `u ∈ Z₂^×`, the dilations, and the endomorphism `[2](T) =
(1 + T)² − 1` is the fold. In the coordinate `c = x + 1/x`, which is `Ĝ_m` modulo `±1`, `[2]` is `c ↦ c² − 2` and the `2^k`-torsion is the
level polygon. The identity of §0.2, `Π_τ (c − τ) = φ^k(c)`, is `[2^k](T) = (1 + T)^{2^k} − 1 = Π_{ζ^{2^k} = 1} ((1 + T) − ζ)` read in `c` `[P]`.
The odd torsion `μ_m` lies in the unramified extensions, where the fold is Frobenius and permutes the `m`-gon in cycles of length
`ord_m(2)`, the residue degree of `2` in `Q(ζ_m)`: this is the table of §0.1 with its reason, odd mods are unramified cycles and even mods are
ramified tails, and the same power series below evaluated at odd torsion is a unit with no depth, only a Frobenius orbit.

### 3.2 The fold of the certificate is Coleman's norm operator

Coleman's theorem: every norm-compatible system along the tower is one power series evaluated at `ζ_{2^k} − 1`, and the norm operator `N`,
`(N f)([2]T) = Π_{ζ² = 1} f(ζ(1 + T) − 1)`, sends the value at level `k + 1` to its relative norm at level `k`. In the `c`-coordinate, with
`c_{2n}² − 2 = c_n` and conjugate `−c_{2n}` over `Q(c_n)`, the norm operator on a polynomial `Q` is

> `(F Q)(c² − 2) = Q(c) Q(−c)`,  i.e.  `(F Q)(y) = Q_e(y + 2)² − (y + 2) Q_o(y + 2)²`  for `Q = Q_e(c²) + c Q_o(c²)`.

Three identities follow `[P]`, checked by `o026se` on the orbit, its lift and three random live sets:

1. **the depth folds**: `d_{2n}(Q) = d_n(F Q)`, because the relative norm of `Q(c_{2n})` is `(F Q)(c_n)` and in a totally ramified quadratic
   step the valuations in the two uniformisers agree;
2. **the Lucas order is invariant**: `F Q ≡ Q mod 2` as polynomials, since `Q(c)Q(−c) ≡ Q(c)² ≡ Q(c²) mod 2` over `F₂` and `c² ≡ y`; the norm
   operator is Frobenius-compatible, as Coleman's is;
3. **the tower is a sequence of constant terms**: `d_{8·2^k}(Q) = v₂((F^k Q)(0)) = v₂ Res(φ^k, Q)`, because level `8` is the hole itself,
   `c₈ = 0`, and the `k`-th norm's constant term is the absolute norm of `Q(c_n)`.

The system `(Q(c_n))_n` is Coleman's power series `f(T) = Q(2 + T²/(1 + T))`, since `c = (1 + T) + (1 + T)^{−1}` with `T = ζ_{n/2} − 1`. One
power series carries the whole tower, its Amice measure is the configuration's transform, and the depth at level `k` is the valuation of
the product of `f` over the `2^k`-torsion. This is the universal formula of the earlier sessions in its native form.

**The radix law in one line** `[P]`. The octave-chord basis `β_w = Π φ^i(c)^{w_i}`, `w < 2^k`, has `v(β_w) = w` because `v(φ^i(c_n)) =
v(c_{n/2^i}) = 2^i`; these are `2^k` distinct valuations `0, …, 2^k − 1` in a totally ramified extension of degree `2^k`, so the ultrametric
inequality gives `v(Σ a_w β_w) = min_w (w + 2^k v₂(a_w))` with no ties, which is §226. The basis is the Lubin–Tate integral basis of the
tower, the sub-level uniformisers multiplied together.

### 3.3 The depth is the Newton polygon of the polyphase components at the alias point

Write `Q(c) = Σ_{r < 2^k} c^r Q_r(c^{2^k})`: the `Q_r` are the **polyphase components** of `Q` for decimation by `2^k`, the filter-bank
decomposition of signal processing, and `c_n^{2^k} ≈ −2` (the turn unit `u = c^{2^k}/(−2)` is `1` to three half-turns, §228). §229 computed
`[T]`, exactly on every finite reading, that

> `d_n(Q) = min_r ( r + 2^k v₂(Q_r(−2)) )`,

the polyphase components evaluated at the alias value of `c^{2^k}`. To leading order `Q_r(−2)` is the `r`-th Lagrange resolvent of
`Q(c_n)` over the cyclic Galois group `Z/2^k` of `Q₂(c_n)/Q₂`, the Galois-side DFT of §1.1 `[D]`. In this language:

- the **Lucas order** `j` is the first position with an odd coefficient; its column `r = j mod 2^k` has `Q_r(−2) ≡ q_j·(−2)^{m_j} mod` higher
  terms, `m_j = (j − r)/2^k` its turn count;
- a **loss** (`d < j`) is an even, lower component winning: `r' + 2^k v₂(Q_{r'}(−2)) < j` for some `r'`, which needs `j ≥` one turn, the
  one-turn lemma of §226;
- an **accident** (`d > j`) is the Lucas component vanishing at the alias point beyond its forced order, `v₂(Q_r(−2)) > m_j`, with no other
  component below; the two-coefficient tie of §228 is the cancellation between the `m_j`-th and `(m_j − 1)`-th coefficients of that one
  column, forced whenever `q_{j − 2^k} ≡ 2 mod 4`, and §231's "Lucas tie partner always present" says this is the generic situation, so the
  Lucas column generically cancels at least one turn and the depth is decided by the **neighbouring components**;
- the **ceiling** `d ≤ j + 2^{k−1}` is therefore the statement: *whenever the Lucas column cancels, some component within half a turn above it
  has valuation `≤ m_j` at the alias point.* It is a statement about two digits: `Q mod 4` decides whether the Lucas column cancels (the
  second digit of `q_{j−2^k}`), `Q mod 2` decides where the next odd component sits (the first digit). The first digit has a closed form on
  the Chebyshev line (§204). What the ceiling needs is the **second digit**, the Witt coordinate `δ(Q)` of the fold as Frobenius lift
  (§M25), Pascal's row `2` over `2`: the second digit of a product is the carry of the first digits. The reading on record `[C]`: the Lucas
  column cancels exactly when a carry from the square-and-pair sub-polygon of §237 lands on it, and a carry has its source within half a
  turn, the resonance at `π/16` and `π/8` being one and two octave-digits above the square.

### 3.5 Granville mod 4 on the chord digits: the turn recursion, and the carry is the square

Take the frequency basis seriously. At level `n = 8·2^k` the point is `t = ζ_{2n}` and the certificate `Ψ` lives in `Z[t]/(t^n + 1)`, whose
`Z`-basis `t^i`, `i < n`, is unimodularly equivalent (Pascal's matrix) to the basis `(t − 1)^m`, `m < n`, of **distinct valuations** `m` in a
totally ramified extension of degree `n`. So the valuation of any combination is the minimum of `m + n·v₂(coefficient)` with no ties ever,
and the depth is a two-step recursion `[P]`, checked on 96 readings at level 64 (`o026sf`):

> `8d + 4 = n·r + J_r`,  `2^r` the content of the reduced certificate `R = Ψ mod (t^n + 1)`, `J_r` the multiplicity of `t = 1` in `R/2^r mod 2`.

The coefficients of `R` in the `(t − 1)`-basis are the binomial transform `Σ_i a_i C(i, m)` of the aliased frequency coefficients `a_i =
Σ_s (−1)^s ψ°_{i + sn}`, i.e. the Hasse derivatives of `R` at `t = 1`: Pascal on the aliased spectrum. Mod 2 this is Lucas (the Möbius
transform of §XXV); mod 4 it is Granville's two-bit window.

**The one-turn lemma and the two-turn lemma.** If the unreduced Lucas multiplicity `J_raw = 8j + 4` is below `n`, the reduced
certificate is odd and `J_0 = J_raw`: depth = Lucas order (§226, reproved in one line). The census says more `[T]`: on all 79 readings with
`J_raw < 3n` the depth is the Lucas order, and **every reading at the third turn deviates**, as an accident or a loss (17 readings, `r = 3`).

**The carry across a turn is the square.** The reduction is division by `t^n + 1 = (t + 1)^n − 2S`, and the second Witt digit of the level
polynomial is `[P]`

> `S = Σ_{0<i<n} (C(n, i)/2)·t^i ≡ t^{n/2} (mod 2)`,

because `v₂ C(n, i) = k' − v₂(i)` (Kummer: the carries in `i + (n − i)`) equals `1` only at the central coefficient. So dividing out one
turn adds `S·q ≡ t^{n/2}·q` to the next digit, where `q ≡ (t + 1)^{J − n}·u` is the quotient, the raw digit's continuation: **the carry is the
raw digit rotated by `t^{n/2} = i`, a quarter turn of the circle, the square.** When the rotated copy meets the raw digit,

> `raw + raw·t^{n/2} = raw·(1 + t^{n/2}) ≡ raw·(t − 1)^{n/2} (mod 2)`,

the order rises by exactly `n/2`: the half turn, and nothing in the reduction supplies more. The census shows exactly this `[T]`: at
`r = 3`, a raw order `J_0 = 4` (the collapse order, `v(y₂)`) is realised as `20, 28, 36` (8 readings), i.e. `4 + n/4, 4 + 3n/8, 4 + n/2`, the rotations
`ζ₈, ζ₈³, i` of the octagon, which are §233's masses `a ∈ {1/4, 3/8, 1/2}`; and a raw order `20, 28, 36, 60` is realised as `4` (9 readings), the carry
of order `4` dominating (the losses). The partial accidents are the rotated copy spoiled by the octagon's terms `C(n, n/4)/2·t^{n/4}`,
which enter one 2-adic digit later. The anomaly `3/2` turns of §228 is this same central coefficient read in the `c`-basis after the unit's
Frobenius cancels its half-turn term.

**What the ceiling is now.** The raw digit, its `i`-rotated copy from the central binomial, and the binary carries `K = q̂ ∧ t^n q̂` of the
subtraction together with the raw second digit `Ψ'`. The order of `raw + raw·t^{n/2}` is `J_0 + n/2`; the ceiling `a ≤ 1/2` says `K + Ψ'`
never cancels that term, i.e. no second half-turn shift exists in the carries. Since the only coefficient of Pascal's row `n` with a single
carry is the central one, the only quarter-rotation available is `i`, and a second one would need `i²  = −1`, which is `t^n = −1`, the
reduction itself. The proof should be: one Pascal carry per turn, and it is the square `[C]`. Why the third turn: the raw degree must exceed
`2n` for `q̂ ∧ t^n q̂` to be nonzero and for the rotated copy to land on the Lucas digit; at seven points and level 64 that is three turns.

### 3.4 What is proved, what is the target

Proved here: the fold of the certificate is the Coleman norm, the Lucas order is a tower invariant, the depth is the constant term of the
iterated norm, the radix law is the ultrametric inequality on the Lubin–Tate basis. Reformulated exactly: the depth is the Newton polygon
of the polyphase components at the alias point, and the ceiling is a two-digit statement, first digit against second digit, in the Lucas
column and its half-turn neighbourhood. Target: the second-digit closed form on the Chebyshev line, by Witt's addition polynomial applied
to the Pell product `b + √2 a = Π(√2 − η_i)`, from which the carry into the Lucas column is read. Not done. 

---

## 4. Theta functions and the modular lambda function: the fold is Landen's transformation

### 4.1 The duplication formulas are the fold, the norm and the odd part

Jacobi's theta nulls `θ₂, θ₃, θ₄` at `2τ` are the arithmetic mean, the geometric mean and the half-difference of `θ₃², θ₄²` at `τ` `[P]`
(classical):

> `θ₃²(2τ) = (θ₃²(τ) + θ₄²(τ))/2`,  `θ₄²(2τ) = θ₃(τ) θ₄(τ)`,  `θ₂²(2τ) = (θ₃²(τ) − θ₄²(τ))/2`.

This is Gauss's arithmetic–geometric mean, and it is Landen's transformation `τ ↦ 2τ` of the modulus, `λ(2τ) = ((1 − k')/(1 + k'))²` with
`k' = √(1 − λ)`. The three outputs are exactly the three operations of §1.4 and §3.2: the FFT butterfly keeps the sum and the difference
(FRI's even and odd parts), the Coleman norm keeps the product. **The fold is one Landen step; the FFT and the Coleman norm are the arithmetic
and the geometric halves of the AGM** `[D]`. Jensen's inequality, AM `≥` GM, is entropy `≤` energy (§1.3), and the AGM's quadratic convergence
is one octave per step. Summing the fold to infinity computes a period, `K(k) = (π/2)/M(1, k')`: the universal formula summed to infinity is a
period, which is the geometric-series thesis in its classical form.

The circle is the cusp. As `q → 0` the elliptic functions degenerate to trigonometric ones (`sn → sin`, `cn → cos`), the Landen step degenerates
to the double-angle formula `cos 2θ = 2cos²θ − 1`, i.e. `c ↦ c² − 2`, the Tate curve `G_m/q^Z` degenerates to `G_m`, and its torsion
`μ_n × ⟨q^{1/n}⟩`, two ladders, degenerates to the one ladder `μ_n`. The second ladder is the radial direction, the "imaginary mod" of §0.1
with a parameter attached. Jacobi's identity `θ₃⁴ = θ₂⁴ + θ₄⁴`, i.e. `λ + (1 − λ) = 1`, is the Pythagorean relation of the two sides, and its
degenerate form is the Pythagorean identity of the two Pell coordinates, cosine side against sine side (Refl-4 real form, §238).

### 4.2 The lane's constants are singular moduli

| lane constant | where it appears | modular identity |
|---|---|---|
| `cos(π/4) = 1/√2` | the octagon, level 16, the base of the chain | `k(i) = 1/√2`, `λ(i) = 1/2`, the lemniscatic point, the square lattice `Z[i]` |
| `tan(π/8) = √2 − 1`, slope `cot(π/8) = 1 + √2` | the half-octagon chirality of §236 | `k(√−2) = √2 − 1`, the lattice `Z[√−2]`, discriminant `−8` |
| `u = 3 + 2√2 = (1 + √2)²` | the turn unit at level 32, `c₃₂⁴ = 2u` (§228) | `1/k(2i) = (1 + √2)²`, one Landen step from the lemniscatic point |
| `√2` and `√−2` | the cosine and sine sides of the Pell product (§238) | the two quadratic subfields of `Q(ζ₈)` besides `Q(i)`, the Klein-four level-2 structure |

`[P]` for the identities, `[D]` for the dictionary. The three quadratic subfields `Q(i), Q(√2), Q(√−2)` of the octagon field are the three
nontrivial 2-torsion points of the `λ`-structure, permuted by the anharmonic group of `λ ↦ 1 − λ, 1/λ, …`. By complex multiplication the
singular moduli `λ(2^m i)` generate the ray class fields of `Q(i)` of 2-power conductor, which are the fields `Q(ζ_{2^k})`: **the Chebyshev
tower `c_n` and the Landen tower `λ(2^m i)` are two coordinates on the same tower of fields**, and the fold `c ↦ c² − 2` is the level-2 modular
polynomial `Φ₂(λ(τ), λ(2τ)) = 0` read at the cusp. Abel's division of the lemniscate (constructible iff `n` is a 2-power times distinct Fermat
primes, the same law as Gauss's for the circle) is the elliptic form of the statement that the 2-power tower is the whole story.

### 4.3 The half turn is the self-dual point

At `τ = i` the modulus is self-dual, `k = k' = 1/√2`, `λ = 1/2`: the cosine and the sine side have equal weight, the Fricke involution
`τ ↦ −1/τ` fixes the point, and `cos(3π/8) = sin(π/8)` (§236) is its shadow on the circle. In the Ising model this is the Kramers–Wannier
self-dual point, where the high- and low-temperature expansions coincide, and Onsager's solution is written in exactly these elliptic
moduli. Reading `[C]`: the excess `a` of an accident is a modulus with the duality `a ↔ 1 − a` (cosine side against sine side, even against odd
flips), the depth reads the smaller of the two, and the ceiling `a ≤ 1/2` is the statement that an accident can be pushed to the self-dual
point and no further, because beyond it duality reflects it back. The anomaly `v(u + 1) = 3/2` turns of §228 is `1 + 1/2`: one turn plus the
distance to the self-dual point. Not proved.

### 4.4 Theta at the prime: Gauss sums, Dwork, Gross–Koblitz, and the square-root barrier

Theta at a cusp is a Gauss sum (`θ(a/N)` by the modular transformation, Landsberg–Schaar's reciprocity is `τ ↦ −1/τ`), so the additive
character sums over the 2-power subgroup of §239 are theta nulls at cusps reduced mod `p`. The `p`-adic theta is Dwork's exponential
`exp(π(x − x^p))`, `π^{p−1} = −p`, which lifts the additive character of `F_p` to a `p`-adic analytic function on the Teichmüller points: it is
to `e^{−st}` at `p` what `(1 + T)^s` is at `2`, with Frobenius `x − x^p` built in. Gross–Koblitz writes a Gauss sum as a product of `p`-adic
Gamma values with valuation the digit sum of the index: the `p`-adic Chowla–Selberg, and Stickelberger's floor (ledger: floors only).

What the modular picture adds to the wall `[D]`: counting pierced sets at `p` for a cyclotomic pencil is counting `F_p`-points on a curve cut
out of a modular curve by the configuration, and Hasse–Weil counts them with error `√p`. At `|F| = 2^256` that error is `2^128 = ε*|F|`: the
prize's parameters sit exactly at the Weil bound, which is why the structural count must be exact and why no character-sum argument can
decide the instance.

### 4.5 The inspiration for the ceiling: theta functions have no accidental zeros

A theta function vanishes only at the lattice translates of its half-period, simply, by the triple product `Π(1 − q^{2n})(1 + q^{2n−1}z)(1 +
q^{2n−1}/z)`. The certificate's chords `2sin((θ − φ)/2)` are degenerate thetas, the Pell product `Π(√2 − η_i)` is a truncated triple product,
and the zeros of `Q` off the interval, the ones that carry the archimedean budget and can produce accidents, are what the truncation
creates. The elliptic lift of the exclusion radius, "no zero of a live certificate within half a side of a torsion point", is the theorem
that a theta function's zeros are exactly the structural ones. The suggestion `[C]`: `q`-deform the configuration, each point of the polygon
weighted on the second ladder `q^{j/n}` of the Tate curve, so that the certificate becomes a theta quotient whose zero set is controlled by
the triple product, and recover the circle's statement as `q → 0`, with the second ladder's coordinate `j` the digit position of §240. The
two ladders of the Tate curve's torsion are the angle and the radius; the Weil pairing couples them; the product formula across places is
the degenerate form of that coupling. Not done.

---

## 5. The hidden property: image and fibre of the moment map

On a fibre union `S = ψ^{−1}(T)` the attack pencil's bad `γ` is `−e₁(T)`, and for a `q`-monomial pencil the bad values are
`(e₁, …, e_q)(T)`. So the MCA count is the **image** of the moment map `T ↦ (e₁, …, e_q)(T)` on `r`-subsets of the small polygon `G`, and
the list size at `γ` is its **fibre**. KKH's useful families are large fibres, their distinct sums a large image, and since fibres partition,

> `(number of bad γ) × (largest list) ≥ C(s, r)`.

The two grand challenges are conjugate. The prize demands both below `ε*|F| = |F|^{1/2}`, the geometric-mean split of the configuration
count: the same self-dual point as `λ = 1/2`, the Weil scale `√p`, the half turn `[D]`.

Additively, `e₁(T)` is a subset sum of a multiplicative subgroup of `F_p`: the sum-product phenomenon. Safety at `δ` is the dissociativity
of the 2-power subgroup at the corresponding `r`; over `Z` it is Lam–Leung, within KKH's budget it is the product formula, beyond it the
instance. In AIR terms a bad `γ` is a batching randomness at which two aliased constraint quotients cancel on a coset union: pole-zero
cancellation along a fibre, the only cancellation aligned with the domain because the vanishing minors of the DFT matrix of `Z/2^k` are
coset unions. Over `C` the moment values are endpoints of `r`-step walks with unit steps at the polygon's angles, dense in a disk; an
archimedean near-collision is, by the product formula, a collision at some prime. In the certificate's zeros the same duality is mass of
zeros in a residue disk (list, §232) against the number of residue disks with a zero (MCA), and the fold conserves `γ` (§242): the bad set is
a tower invariant plus the pair-free newborns.

The regime: the critical polygon has `s ≈ log p` vertices, below every sum-product threshold `p^ε` and just past the resultant budget
`s log s < 2 log p`. The prize lives in the gap between the two methods. The one sum-product tool without a threshold is Stepanov's
polynomial method (Heath-Brown–Konyagin: additive energy of a subgroup `≪ s^{5/2}` for every `s`), which uses `x^s = 1` as a degree reducer,
i.e. the fold's kernel, and Hasse derivatives, i.e. Pascal; Guruswami–Sudan is it with multiplicities and Guruswami–Rudra's folded codes
are it with the fold handed to the decoder. Not tried here `[D]`.

---

## 6. Integrals and derivatives, and the geometry of sum-product on the polar fold plane

**Derivatives.** The fold's derivative is `2c`: zero at the hole (the critical point), `4` at the fixed point `2` (multiplier `2²`), and in the
angle it is uniform doubling, one octave; the entropy of the map is `log 2`, one bit per fold. At `2` the derivative is the finite difference
`Δf(x) = f(x + 1) − f(x)`, and Mahler's theorem `f(x) = Σ_k Δ^k f(0)·C(x, k)` is Taylor's theorem with the binomial kernel: the Hasse
derivatives of §2.2, the binomial transform of §3.5. On the circle the logarithmic derivative of a chord is `½cot(θ/2)`, and the slope
`1 + √2 = cot(π/8)` of §236 is this derivative at the octagon's angle.

**Integrals.** At infinity the invariant measure of the fold is the arcsine law `dc/(π√(4 − c²))`, the equilibrium measure of `[−2, 2]`
and the limiting density of the torsion points, for which the Chebyshev polynomials are the orthogonal family: the integral is the trace
over the tower. At `2` the integral is Volkenborn's, `∫f = lim 2^{−k} Σ_{a<2^k} f(a)`, the limit of averages over the `2^k`-polygon, whose
moments are the Bernoulli numbers. The fundamental theorem of calculus on the polygon, `Σ_{a<2^k} Δf(a) = f(2^k) − f(0)`, is the telescoping
of digit increments over a turn: turn conservation is the FTC. The integral of the log-chord over an arc is Clausen's function, so the Mahler
measure of a sum of roots of unity is a sum of Clausen values, Bloch–Wigner dilogarithms, hyperbolic volumes (Smyth's `m(1 + x + y)`), and
the discrete version, the sum over the polygon, is Gauss's `Σ log 2sin(πa/n) = log n`. **Euler–Maclaurin** relates the sum over the polygon
(the certificate's norm) to the integral (the Mahler measure) with Bernoulli corrections (Volkenborn): it is the product formula in analytic
form, the archimedean and 2-adic integrals as its two sides `[D]`.

**Sum-product on the polar fold plane.** In log-polar coordinates `(log r, θ)` multiplication is translation and the fold `z ↦ z²` is a
homothety by `2`; vector addition is the transcendental operation `log|z₁ + z₂| = ρ₁ + log|1 + e^{Δρ + iΔθ}|`, whose integral is Clausen.
Sum-product is the clash of the two group laws on the plane. The regular polygon is at once the minimum of the logarithmic energy on the
circle (Fekete) and the maximum-entropy step distribution, so its sumsets spread the most: expansion is the entropy of a random walk with
Haar steps. The sumset `rG` is the set of endpoints of `r`-step walks; its size is the support of the `r`-fold convolution of the uniform
measure on `G`; mod `p` the walk is tree-like (all endpoints distinct, dissociation) until `C(s, r) ≈ p` and then mixes: a cutoff. The
answer point is `128` bits before the cutoff, where `log C(s, r) = log p − 128`, and the fundamental theorem is "tree-like until the cutoff".
Over `C` the `C(s, r)` endpoints fill a disk of radius `r` and are distinguishable at resolution `ε*·r` iff `C(s, r) ≤ ε*^{−2} = |F|`: the
same crossing, so the pair `(ε*, |F|) = (2^{−128}, 2^{256})` is self-dual under the product formula `[D]`.

**Incidences.** Pencils are lines, configurations are points, a pencil passes through a configuration when the set is pierced; the MCA
error is the richest line, and a proximity gap is a gap theorem for rich lines: a line is either poor (`≤ ε`) or full (in the code). Elekes'
proof of sum-product counts points on lines of a grid, and the Elekes–Szabó theorem says a surface with many grid points is locally a
group law, with the degeneracy decided by a differential criterion (Elekes–Rónyai: `f` is a function of `x + y` or `xy` iff a second
logarithmic derivative vanishes). For us: a pencil with abundant pierced sets is the group law of the fold, the fibre structure of
`x ↦ x^m` `[D]`. Over `F_p` these theorems exist only with polynomial savings for large sets (Bourgain–Katz–Tao, Stevens–de Zeeuw), so
again the principle transfers and the quantitative form does not.

---

## 7. The Euclidean statement: the chord budget, the factor structure, and what the ceiling costs at infinity

### 7.1 The budget identity

The product formula for the single element `Q(c_n)` reads `[P]`

> **chord mass** `= Σ_a log₂|Q(τ_a)|` `=` **depth** `+ Σ_{p : S pierced at p} log₂ p`,

because the odd primes dividing the norm are, by §243, the primes at which the certificate vanishes at a vertex modulo a prime above `p`, which
is the prize's own event "the configuration is pierced at `p`" for the cyclotomic pencil. `[T]` (`o026sg`): the orbit configuration has
chord mass `31.57 = 20 + log₂ 3041`: it is pierced at exactly one odd prime. So the 2-adic accident and the piercing primes compete for one
Euclidean budget: the deeper the accident at `2`, the fewer and smaller the primes at which the configuration is pierced, and a
configuration is pierced at `p` only if `log₂ p ≤ chord mass − depth`. At level 64 no seven-point set tested is pierced above `2^31`; the
chord mass is the Euclidean quantity that bounds the primes, and KKH's Lemma 1 is its coarse form.

### 7.2 What the certificate is made of

Factoring `Q` over `Z` on the orbit, three accidents and the loss set `[T]`:

- the **2-power torsion factors** `(c − 2)(c + 2)⁴ (c² − 2)(c⁴ − 4c² + 2)²`, the fixed point, the square (the critical value `−2`, four times), the
  octagon and the 16-gon, with 2-adic mass equal to their degree, `1 + 4 + 2 + 8 = 15` on every set, and archimedean mass `15`: exact structure, the same on all five sets;
- the **odd-torsion factors** (the point `−1`, the 3-, 5-, 7-, 9-, 11-, 13-gons): 2-adic mass `0`, archimedean mass `0`, units at every place,
  the cycles of §0.1 made visible: odd mods contribute nothing to the depth, nothing to the budget;
- exactly **one core**, irreducible, of degree `81, 149, 146, 219, 141`, carrying 2-adic mass `5, 13, 11, 9, 12`, i.e. depth minus `15`,
  archimedean mass `16.6` to `30.3` and the entire odd leak, `7.6` to `21.3` bits.

So `depth = 15 + (core mass)`, the Lucas order predicts a core mass of `j − 15`, and the accident or loss is the core alone. The accident
orbit is the core, and it is not clean: the chat conjecture of this session that an accident orbit leaks nothing is refuted `[X]`. The
per-orbit band of the signature move is true but not sharp: the core's archimedean mass (26 bits on the `d − j = 4` reading) is far above
`2^k·3/2 = 12`, the difference being its odd leak. The ceiling cannot be read on one orbit at infinity alone; it is a statement about how
the core's budget splits between `2` and the split primes. Per zero, most of the core is neutral at every place (`|φ^k(ρ)| ≈ 1`, 2-adic
unit): only a few charged zeros carry the Lucas remainder and the accident, and the average Green's function of the core is about `0.02`,
the zeros hug the plate.

### 7.3 The certificate at a vertex as Euclidean geometry

At a real vertex `t = e^{iθ}` project the configuration onto the two axes: `η_a = 2cos(k_aθ)`, `s_a = 2sin(k_aθ)`. The primitive 8th roots
project to `±√2` on both axes. The cosine-side Pell coordinates are the two products of signed distances to the lines `x = ±√2` `[P]`,

> `b + √2 a = Π_a (√2 − η_a)`,  `b − √2 a = Π_a (−√2 − η_a)`,

the sine side the same with `√−2` and the lines `y = ±√2`, and the certificate is the fixed bilinear expression
`Ψ = ((q₂ + (N−1)q₁)m₁ − q₁(m₂ − (N−1)m₁))/2` in `(q₁, q₂) = (e₁a + b, e₃a + e₂b)` and the sine-side `(m₁, m₂)`, i.e. half the
cross product of the two Pell vectors plus `(N − 1)` times the product of their first coordinates, checked at every vertex `[T]`. So
`|Q(τ_a)|` is a Euclidean function of four distance products to the square of primitive 8th roots and of the first three symmetric
functions of the projections, and the chord mass is the sum of its logarithms over the polygon. On a union of cosets the products
collapse by `Π_j (x − 2cos(α + 2πj/m)) = 2T_m(x/2) − 2cos(mα)` to single chords at the coarse level: the chord mass is fold-covariant,
which is §242's covariance at infinity.

### 7.4 What this does to the ceiling

The ceiling `a ≤ 1/2` is, by §7.1, `Σ_{pierced p} log₂ p ≥ chord mass − j − n/2`: a lower bound on how much of the Euclidean budget the
split primes must absorb. It is not an archimedean inequality by itself, and the clean-orbit shortcut is closed. What remains is the
ramified-place argument of §244, one Pascal carry per turn, with the Euclidean budget as the exact accounting of what that carry costs
at the other places. 

---

## 8. Balance: per orbit, per octave, per harmonic, and what balance is in the smooth domain

**Three decompositions, three symmetries** `[D]`. The torsion of the circle carries three commuting-up-to-intertwining actions: rotations
`x ↦ ζx`, dilations `x ↦ x^u` (Galois), and the fold `x ↦ x²` (dilation by `2`, the Frobenius, not invertible). Working per harmonic
diagonalises rotation (the DFT), per orbit diagonalises dilation (irreducible factors over `Z`), per octave follows the fold (the tower).
Each decomposition has its own exact balance, and each balance is a theorem:

- **per orbit**: the product formula for the orbit's norm, `Σ_v log|N|_v = 0`, which is unique factorisation of one integer; the budget
  splits into the 2-adic mass, the split primes and the chord mass (§7);
- **per octave**: Coleman's norm compatibility, the depth at `2n` is the depth at `n` of the normed certificate (§3.2), and the Frobenius
  congruence `Ψ(t²) ≡ Ψ(t)² mod 2`, which gives the settling lemma; the turn recursion `8d + 4 = n·r + J_r` (§3.5);
- **per harmonic**: Plancherel at infinity (the energy of the values on the polygon equals the energy of the Chebyshev coefficients),
  and at `2` the ultrametric rule on the Lubin–Tate basis, where the "energy" is a minimum rather than a sum: no interference between
  distinct valuations (§226, §3.2). The DFT matrix of a 2-group is maximally non-unitary at `2` (its determinant is a power of `2`), which
  is why the archimedean balance is a sum and the 2-adic balance is a minimum.

So the belief that they balance is not a belief: each is an identity. What is not an identity is how the budget splits, and that is the
ceiling.

**What balance is in the smooth domain** `[D]`. The polygon's own balance is the vanishing of its power sums: `Σ_{x∈μ_n} x^j = 0` for every `j`
not divisible by `n`. The polygon is the most balanced configuration there is, a design of maximal strength, white in the frequency
domain; its sub-polygons are balanced at every frequency not divisible by their order, and an antipodal pair is balanced at every odd
frequency. For a configuration `S` the moments `p_j(S) = Σ_{s∈S} s^j` are the DFT of its indicator; the `h`- and `e`-transforms of §2.2 are
functions of the moments by Newton's identities; so **a set is pierced when a nonlinear condition on its moments holds, and KKH's useful
families are the sets balanced in their first `q` moments relative to one another**. The two challenges are the image and the fibre of
the moment map (§5), i.e. how many distinct balances and how many sets share one. Over the integers every balanced configuration of a
2-power polygon (every vanishing sum of distinct `2^k`-th roots of unity) is a union of antipodal pairs (de Bruijn); at the prime a
balanced configuration is a silence of §239, structural or accidental.

**Balance folds** `[P]`. `p_{2j}(S) = p_j(S^{(2)})`, the even moments of a set are the moments of its fold (with multiplicity), and the odd
moments are killed by antipodal pairs. So across an octave the even harmonics descend exactly and the odd harmonics are the pair-free
information: this is §242's covariance of piercing in the language of moments, and it is why the only newborn pierced sets at a level
are pair-free.

**Where the three accountings put the accident.** Per orbit it is in the core (§7.2). Per octave it is at the third turn (§3.5). Per
harmonic it is the Lucas column and its half-turn neighbour, the square's quarter rotation (§3.3). A proof of the ceiling must say the
same thing in all three: one carry per turn (octave), charge `i` (harmonic), paid for out of the core's budget (orbit). 

---

## 9. Exp and mod are inverse: the S-plane, the three decompositions of the unit group, and the tropical limit

**The S-plane is the log coordinate, and the fold is linear there** `[P]`. `z = e^s`: the exponential is reduction modulo `2πi`, the
logarithm is the lift, the S-plane is the universal cover of the punctured `z`-plane. Positions on the circle are the imaginary axis,
scale (the Green's function `log|z|`) is the real axis, the unit circle is `Re s = 0`, the poles `0, ∞` are `Re s = ∓∞`. The fold `z ↦ z²` is
`s ↦ 2s`, a homothety; the Galois dilations are `s ↦ us`; rotations are translations `s ↦ s + 2πi a/n`: the symmetry semigroup is the affine
semigroup of the line, and the level-`n` polygon is the lattice `2πi(1/n)Z` on the imaginary axis. This is the Böttcher–Green coordinate
of the dynamics: external rays `Im s = const` land on the plate at `2cos(2πθ)`, equipotentials `Re s = const` are the Bernstein ellipses,
and the binary digits of the external angle are the kneading itinerary, which side of the hole each iterate falls on (Douady–Hubbard).
The lane's "binary digits of the angle = octave digits" is kneading theory for the Chebyshev map.

**At each place the unit group splits into a torsion part (mod) and an exponential part (exp)** `[P]`:

| place | unit group | mod part | exp part | where the polygon sits |
|---|---|---|---|---|
| `∞` | `C^× = S¹ × R_{>0}` | the circle | the radial direction | in the mod part, as torsion of the circle |
| `p` | `Z_p^× = μ_{p−1} × (1 + pZ_p)` | the Teichmüller polygon | the domain of `log_p` | entirely in the mod part |
| `2` | `Z₂^× = {±1} × (1 + 4Z₂)` | the antipodal pair | `4Z₂` via the 2-adic log | in the exp part, `ζ = 1 + π`, except the pair |

This is the precise sense in which exp and mod are inverse between the two primes: at `p` the polygon is pure torsion, Frobenius is
static, and the count is a first-digit question inside the kernel of the logarithm, which no logarithm sees; at `2` the polygon is pure
exponential, `(1 + π)^s` with Pascal's digits, Frobenius is the fold, and the calculus works. The pair is the one remnant of torsion at
`2`, which is why it is the only relation there. The wall of §0.4 is the kernel of `log_p`: the prize's count is whether a Teichmüller
digit vanishes, and the second digit on (§239) is where `log_p` begins to see.

**Tropical limit** `[D]`. In log coordinates multiplication is addition and vector addition is `log(e^{s₁} + e^{s₂}) = s₁ + log(1 + e^{s₂−s₁})`,
the log-sum-exp, whose large-scale limit is `max(s₁, s₂)`, the tropical semiring. The ultrametric rule "valuation of a sum is the
minimum" is this limit holding exactly, so the 2-adic calculus is the tropicalisation of the archimedean one: the radix law is the
tropical sum on the Lubin–Tate basis, the Newton polygons of §229–§230 are tropical polynomials, a tie is a point of the tropical
hypersurface, and the tropical balancing condition at a vertex is the balance of §8 in its 2-adic form. The accidents live on the
tropical hypersurface of the certificate, and the ceiling is a statement about how far the valuation can exceed the tropical value there,
i.e. about the carries.

**Mellin and Fourier are conjugate by exp** `[P]`. Dilations are diagonalised by Mellin (characters mod `n`, the Galois side, where norms
and the product formula live), rotations by Fourier (frequencies, the DFT, where the code and the moments live); the exponential
relates them, and the bridge is the theta–`L`-function correspondence (Poisson, Hecke). The design of §239 is the Fourier side of the
identity whose Mellin side is §243's budget.

**The S-plane of a pencil.** The bad `γ` are poles of the pencil's list polynomial; the pierced points on a ray are zeros of the
certificate on the imaginary axis of its S-plane; the band `|Re s| ≤ log(1 + √2)/2^k` of §7 is a stability strip around the axis,
dilated by `2` per octave. 

---

## 10. π in the DFT and in the decoder: precision is level, Fourier becomes wavelets, decoding becomes FRI

**π in the DFT** `[P]`. `ζ^{ij} = (1 + π)^{ij} = Σ_m C(ij, m) π^m`: the character table is Pascal's matrix in the digits. Since `ζ^a ≡ ζ^{a'}
mod π^{2^e}` iff `2^e | a − a'`, the DFT modulo `π^{2^e}` depends on `ij` modulo `2^e` only: **the DFT modulo `π^{2^e}` is the DFT of the
domain folded to level `e`**; modulo `π` it is the all-ones matrix (the polygon is one point), and each doubling of the precision is one
octave. The 2-adic distance between vertices is the level at which they merge, a tree metric, so the π-adic DFT is Fourier analysis on
the binary tree, the Walsh and Haar bases scale by scale; archimedean Fourier sees all frequencies at once, the DFT with `π` sees them
octave by octave, and the FFT is the bridge (Haar steps plus twiddles, the twiddles being the carries). Lucas and Granville compute the
digits.

**Decoding modulo π** `[D]`. Syndromes modulo `π^{2^e}` are the syndromes of the folded word at level `e`; the locator `Π(1 − ζ^i z)` is
`(1 − z)^{weight}` modulo `π` and reveals one more bit of the error positions per precision step: decoding modulo `π` is decoding the
positions from the coarsest scale down, Hensel lifting along the tower, which is FRI's architecture. The depth is the precision at which
the folded decoder first sees that a configuration is not pierced, the Lucas order is where it should, and an accident is the decoder
fooled for up to half a turn longer, i.e. the configuration coinciding with its quarter rotation at that precision (§244).

**At `p`** there is no uniformiser for the polygon, which is Teichmüller; the refinement there is in the value, `Z/p^M`, Galois-ring
decoding with Witt-vector syndromes, the second digit of §239. The two refinements are orthogonal and are the two ladders of §4.1: `π`
refines positions (angles, levels), `p` refines values (digits); the full object is the DFT over `Z_p[ζ_{2^∞}]`, and the prize's quantity is
its corner at position precision `2^{−k}` and value precision `p^{−1}`, coupled by the product formula.

**To build** `[D]`: a π-adic decoder, Berlekamp–Welch over `Z₂[ζ]` modulo `π^{2^e}` for increasing `e`, whose list at each precision is the set
of configurations consistent with piercing at that level, the residue-disk mass of §232 as a function of `e`; for a cyclotomic pencil the
full-precision list is the structural one, its first Teichmüller digit at `p` is the prize's count, and the MCA quantity is the number of
`γ` whose list survives to the prize's precision: the decoding form of the budget identity of §7. 

---

## 11. Aliasing, and the π-adic decoder built

### 11.1 The aliasing picture

**Domain and kernel.** Sampling on `N` points identifies frequencies `j` and `j + N`: the aliasing domain is the frequency line folded onto
`Z/N`, the kernel the multiples of `N`, the fundamental domain the Nyquist zone, the formula Poisson's (the sampled spectrum at `j` is the
sum over the alias class), the interpolation kernel the aliased sinc, Dirichlet's, the Lagrange basis of §1.1. A code of rate `ρ` is a band
inside the zone, alias-free by construction.

**On the interval aliasing is folding.** On Chebyshev points `T_{2n±m} ≡ T_m`: the frequency line is reflected at `0` and `n`, a dihedral
quotient, and `T_m ∘ T_2 = T_{2m}`: the fold `c ↦ c² − 2` is Chebyshev's `T₂`, decimation on the interval is composition with it, and the fold
calculus is the aliasing calculus of Chebyshev sampling, one reflection per level. The frequency basis in `t` wraps (`t^n = −1`), the real
basis in `c` folds, which is where the ties and the anomaly come from.

**The weight at the three sampling points** `[P]`. With `Q(c) = Σ_r c^r Q_r(c^{2^k})` the `Q_r` are the alias sums (polyphase components) and
the alias weight is the value of `c^{2^k}` at the sampling point: `1` on the polygon (Poisson), `−1` at a primitive `2n`-th root, `−2u` at the
ramified point (§228–§229: `d = min_r (r + 2^k v₂(Q_r(−2)))`), and `−2 ≡ C(2^k, 2^{k−1}) mod 8` is Pascal's central coefficient, as the square
carry `t^{n/2}` of §244 is the central coefficient of row `n`. Alias weights and carries are the same Pascal entries: every wrap counts once
at infinity and costs a turn at `2`.

**Geometry: circle, strip, spiral** `[D]`. At infinity aliasing wraps the frequency line onto a circle; on the interval it folds it into a
strip; at `2` it wraps it onto a spiral staircase, each wrap one turn lower by a factor `2`. A turn is one wrap, the Lucas order is the first
wrap with an odd coefficient, an accident is two wraps interfering through the staircase's single carry. The aliasing plane (frequency
against level) is the binary tree again: alias classes are branches, the fold is the parent map, and since the DFT exchanges position and
frequency, aliasing in frequency is folding in position (decimation in time against decimation in frequency; FRI's fold against the comb).

**Properties.** Aliasing is a ring homomorphism commuting with the Galois dilations, the alias sum a trace over the fibre; the polygon's
spectrum is a comb (§239), and by Poisson duality comb in frequency ↔ sub-polygon in position: KKH's pencil, a comb at multiples of `m`, has
as pierced sets exactly the fibre unions, so **the attack is the Fourier dual of aliasing** and the proximates `V_T(x^m)` are pull-backs
from the coarse polygon. Even moments descend, odd moments are killed by pairs (§8). At finite 2-adic precision the character table itself
aliases, `ζ^{ij} mod π^{2^e}` depending on `ij mod 2^e` (§10).

### 11.2 The decoder, and what it sees `[T]` (`o026sh`)

For a pencil `(x^a, x^b)` over `Z[ζ]` and a set `S` of `k + 1 + e` points, the **piercing precision** `M*(S)` is the largest `M` such that some
`γ` makes every `k`-th divided difference of `x^a + γ x^b` over `S` vanish modulo `π^M`; the divided differences are `V(S')h_{j−k}(S')` over the
`(k+1)`-subsets, and `M*` is read off the valuations of the `2×2` minors against the subset of minimal `v(B)`, with `M* = ∞` for exact
piercing. Built in exact cyclotomic arithmetic with valuations by the Pascal transform.

- **KKH on antipodal pairs** (`μ₃₂`, `m = 2`, `r = 3`, `k = 4`, words `x⁶, x⁴`): all 560 unions of three pairs are pierced exactly; 300 random
  6-sets have precisions between 18 and 58 π-units (one to 3.6 turns, `v(2) = 16`), none exact.
- **KKH on four-point fibres** (`m = 4`, `r = 2`, `k = 4`, words `x⁸, x⁴`, `e = 3`): all 28 fibre unions exact; random 8-sets between 24 and 40,
  107 of 300 exactly at 24, one and a half turns, none exact.
- **The lane's accidents are invisible to two-word pencils.** At level 64 with `k = 5`, the orbit, the two accidents (`d = 28, 26`) and the
  loss set (`d = 24`) have one and the same precision for each of twelve monomial pencils and the same twelve with Chebyshev words
  `y^a, y^b` at `y = x + 1/x`, and no pencil's precision equals `8d` plus a constant on the random sets. The lane's certificate is the
  real-form alternant with chirality sheets `s_u` (framework §, "`[C^j | s_u x_u C^j | Q | R]`"), and the half-turn accident lives in the
  sheets: a decoder for a plain pencil, monomial or Chebyshev, does not see it.

So the π-adic decoder is the right object for the structural statement (fibre unions exact, everything else finite) and for the folded
decoding of §10, and the accident is a feature of the chiral certificate specifically. 

---

## 12. Modified kernels, π in place of e, alternatives to frequency, and what "dual" means

**Dual** `[P]`. Pontryagin: the dual of a group is its character group, subgroups go to annihilators, and the Fourier transform of the
indicator of a subgroup is the indicator of its annihilator: comb ↔ sub-polygon is subgroup ↔ annihilator, which is why KKH's comb pencil
has the fibre unions as its pierced sets. Applying the transform twice is the reflection `f(x) ↦ f(−x)`: **Fourier of Fourier is the
antipode**, `F² = the pair`, `F⁴ = 1`, and the eigenvalues of the DFT are the fourth roots of unity, the square. The self-dual objects are
the combs of spacing `√N` and the theta/Gaussian kernels (`θ(−1/τ) ∼ θ(τ)`), the uncertainty principle is the duality's quantitative form
(§1.1), and dilations act compatibly on both sides, so Galois orbits are self-dual.

**Kernels modified for aliasing** `[P]`/`[D]`. Chebyshev's cosine kernel makes aliasing a folding (§11.1). The chirp kernel `e^{iπj²/N}`,
quadratic in the frequency, is the theta kernel (Bluestein: the DFT is two chirp multiplications around a chirp convolution); it aliases
with a sign, periodic for even `N` and antiperiodic for odd, the even/odd dichotomy, and over `F_p` it is the Gauss sum, theta at a cusp
(§4.4). Hermite nodes (confluent Vandermonde, Hasse derivatives) are the polynomial method's kernel (§5). Lagrange at the integers is
Mahler's binomial basis, the 2-adic Lagrange (§2.1). Padé is Berlekamp–Massey (§2.3).

**π in place of e, three ways** `[P]`. (i) Angular: `ζ = 1 + π`, the kernel `(1 + π)^{jk}` is Pascal in the digits, the DFT modulo `π^{2^e}` is
the folded DFT (§10). (ii) Radial: the kernel `π^{jk}` samples along the scale ladder instead of the angle, the Laplace–Mellin side; its
valuation is bilinear, `v(π^{jk}) = jk`, so its tropical form is `v(Σ_k a_k π^{jk}) = min_k (v(a_k) + jk)`: **the Legendre transform of the
coefficient valuations, which is the Newton polygon**; the depth formulas of §229–§230 are the tropical Fourier transform with the radial
kernel, and the theta kernel `Σ q^{n²}z^n` is the two ladders in one function. (iii) **Dwork's π.** At a prime `ℓ` the `p`-adic "`2πi`" is
Dwork's constant with `π_D^{ℓ−1} = −ℓ`, a uniformiser of `Q_ℓ(ζ_ℓ)`, and the additive character is `exp(π_D(x − x^ℓ))`. At `ℓ = 2`:
`π_D = −2`. **The alias weight `−2` at the ramified point (§229, `c^{2^k} ≈ −2`) is Dwork's constant for the prime `2`**, a turn is one
factor of Dwork's π, and the sine side `√−2` is its square root, the half turn. The lane's calculus is Dwork theory at `2` with the fold
`x − x²` as its Artin–Schreier term `[D]`.

**Alternatives to frequency** `[D]`. Sequency (Walsh: the character of the Boolean cube, carry-free frequency); scale (wavelets, the octave
index, Mellin); chirp rate (theta, quadratic phase); the Galois character (Dirichlet, multiplicative frequency on the dilations); the
valuation slope (the Legendre dual variable, the tropical frequency). **Frequency of frequency** is `F²`, the antipode, trivially; the
non-trivial second-order transform is the cepstrum, the Fourier transform of `log|Q(e^{iθ})|`: its coefficients are the power sums of the
zeros inside and outside the unit circle (Newton's identities), its zeroth coefficient is the Mahler measure (§1.3), and its
minimum-phase/maximum-phase split, zeros inside against outside the circle, is the archimedean twin of the Lucas order (the number of
zeros inside the open 2-adic unit disk, §241); its 2-adic form is the Newton polygon. 

---

## 13. Four explorations: the sheet cube, the collision budget, the primes' angles, Dwork at 2; and the transform that would give the missing piece

**The sheet cube** `[T]` (`o026si`). At level 64 lifting an exponent by 64 flips the point to its antipode, the other sheet of the real form.
On the 128 sheet patterns of the orbit base the certificate is an **even function of the sheet signs**: its Walsh transform over the cube is
supported in degrees 0, 2, 4, 6 (1, 21, 35, 7 coefficients), so the sheets enter only through products `s_u s_v`, a `Z/2`-cocycle on pairs.
The minimal Walsh charge (68 π-units) is carried by eight pair-characters; every pattern's depth exceeds it by 96 to 160 π-units; pairs of
minimal charges agree to exactly 32, 48 or 56 (half turn, three quarters, seven eighths), never less. The sheet basis is a basis of
massive ties, like the DFT at 2, so monodromy does not isolate the accident as a two-term cancellation `[X]` for the chat idea "the
accident is a two-charge tie on the sheets". What it does give: the depths over the cube are 164, 196, 212, 220, 228 π-units on 64, 32, 16,
8, 8 patterns, i.e. an excess of 0, 4, 6, 7, 8 c-units over the base with weights 1/2, 1/4, 1/8, 1/16, 1/16: **the law of the 2-adic valuation
of a uniformly random element**, the geometric-series thesis measured on the sheet cube.

**The exact collision budget** `[T]`. For three-subset sums of the 16-gon the 2-adic valuation of the norm of a difference is distributed as
`2^{1−m}` over pairs, 115 of 60,000 pairs collide exactly over `Z`, and the largest odd part of any norm is `4097 = 17 × 241`, both primes `≡ 1
mod 16`: no prime above 241 sees a collision among those pairs, against KKH's budget `s^{s/2} = 2^{32}`. The exact chord budget is nineteen
bits tighter at `s = 16`.

**The primes' angles** `[T]`. The bits of `(p − 1)/2^{v₂(p−1)}` just above the trailing zeros are all ones for every FFT-friendly prime tested
(BLS12-381 `r`, Goldilocks, BabyBear, KoalaBear, Mersenne31): each is `2^{v+a} − 2^v + 1`, 2-adically close to `1 − 2^v`, the antipode one level
up. The element `2` generates 28 of the 32 octaves of BLS `r`, 6 of Goldilocks' (2 has order 192 there), 26 of 27 in BabyBear, 20 of 24 in
KoalaBear, none in Mersenne31.

**Dwork at 2 and the Tate curve with nome −2** `[M]`/`[P]`. The coefficients of `exp(−2(x − x²))` have valuations `0 1 2 4 2 3 4 6 3 4 5 7 …`, a
carry pattern in the binary digits of the index above Dwork's bound `m/4`. The Tate curve `G_m/(−2)^Z` over `Q₂` has `2^k`-torsion field
`Q₂(ζ_{2^k}, (−2)^{1/2^k})`: the cyclotomic ladder and a Kummer ladder whose first rung is `√−2`, the sine side; its nontrivial 2-torsion
points are `−1` (the pair) and `±√−2` (the chirality).

**The transform that would give the missing piece** `[D]`. The field-side instance is a count of zeros of polynomials on the polygon
`μ_{2^k} ⊂ F_p`, hence Gauss's cyclotomy: moments of Gauss periods, polynomials in Jacobi sums of order `2^k`. Stickelberger gives their
valuations (floors); **Gross–Koblitz gives their exact `p`-adic value** as products of Morita's `Γ_p` at the fractions `a/2^k` with Dwork's
`π` as uniformiser: the `p`-adic Mellin transform of the additive character, Gamma as the Mellin transform of exp. It is exact, every
Teichmüller digit (§239's second digit is its first nontrivial term), and not fast: the instance becomes the **phase of the `2^k`-th-order
Gauss sum at the named prime**, Kummer's problem in the cubic case, known there only statistically (Heath-Brown–Patterson equidistribution):
the statistical part is the equidistribution of Gauss-sum phases over primes and the instance is one phase. The ring-side missing piece,
one carry per turn, lives in Witt coordinates linearised by the ghost map (§224) and exponentiated by the **Artin–Hasse exponential**
`E(x) = exp(Σ_i x^{2^i}/2^i)`, integral at `2`, whose logarithm is the fold summed over all octaves with the turn weight `2^{−i}`: the universal
formula as a classical function, with Dwork's `exp(π_D(x − x²))` its twin. At infinity the same Gamma is Euler's, with Chowla–Selberg and
Kronecker's limit formula as the budget. One transform, three places. 

---

## 14. Resonance across mods

**What it is.** An angle `a/(2^k m)` with `m` odd has a 2-part, the binary tail, and an `m`-part, the cycle of length `ord_m(2)` (§0.1). Resonance
across mods is commensurability between these: the `m`-gon lives in `F_{2^k}` exactly when `m | 2^k − 1` (the Mersenne divisors are the odd
moduli that resonate with `k` octaves); the `2^k`-gon and the `m`-gon live in `F_p` exactly when they divide `p − 1`, so the factorisation of
`p − 1` is the field's spectrum of resonant moduli (BLS12-381 `r`: `2^{32}·3·11²·19·…`); and the Frobenius at `p` permutes the `m`-gon in
cycles of length `ord_m(p)`, Chebotarev's quantity. The resonance of §237 (square, pair, point at consecutive octave phases) is resonance
across the 2-power mods, three consecutive bits of one carry chain.

**Odd mods in the certificate** `[T]` (`o026sj`). The certificate of a chiral seven-point configuration at level 64 vanishes exactly at the
`m`-gon's cosine for odd `m` (the odd-torsion factors of §245) **exactly when the configuration read modulo `4m` has a collision**: two
exponents coincident, conjugate (`a + b ≡ 0`) or antipodal (`a − b ≡ 2m`) modulo `4m`. On nine sets and all odd `m` below 40 every odd-torsion
zero is explained by such a collision and none is unexplained (orbit: `m = 3, 13`; a random set: `3, 5, 9, 11, 33`). So resonance across odd
mods is aliasing of the configuration onto a smaller polygon where it dies, neutral at every place: no 2-adic mass, no archimedean mass,
no odd leak. Odd mods enter the prize only through the field (`p − 1`'s odd part) and through these neutral zeros.

**The second Witt coordinate** `[T]`/`[X]`. `δ(Ψ) = (Ψ(t²) − Ψ(t)²)/2` has `(t + 1)`-adic order 264 modulo 2 (four turns plus 8) on the orbit, on
the accident `d = 28` and on the loss `d = 24` alike, and its two parts modulo 2 (the second bits of the coefficients at even positions, and
`e₂` of the odd support) always have the same order (8, 24, 40, …). The chat hypothesis that the order of one Witt coordinate decides the
third-turn deviation is retracted `[X]`: the deviation is in the carries of the reduction by `t^n + 1` (§244), not in `δ(Ψ)`'s order; the
Artin–Hasse coordinates of §13 would have to carry the reduction, not only the certificate. 

---

## 15. The transform that makes resonance commensurable across mods: CRT, the solenoid, the adeles

**Finite: CRT and Good–Thomas** `[P]`. A polygon of order `2^k m` is the torus `Z/2^k × Z/m` with the circle as a closing diagonal; the DFT
factors accordingly (prime-factor FFT); the fold is a shift on the 2-coordinate and a permutation on the `m`-coordinate (Fitting
decomposition of multiplication by `2`). Structural relations are Möbius inversion over the divisor lattice, `Φ_n = Π(x^{n/d} − 1)^{μ(d)}`;
for a 2-power the lattice is a chain and the inversion is the pair.

**Which moduli resonate with which primes** `[P]`. `m` resonates with `k` octaves iff `m | 2^k − 1`, and with a prime `p` iff `p | Φ_m(2)`, i.e.
the element `2` is a primitive `m`-th root of unity in `F_p` (Zsigmondy: every `m ≥ 7` has its own primitive resonant prime). The
FFT-friendly primes that are cyclotomic values of `2` are those where the number `2` itself sits on a polygon: Mersenne `Φ_q(2)`, Fermat
`Φ_{2^{k+1}}(2)`, and **Goldilocks `= Φ₁₉₂(2) = 2^{64} − 2^{32} + 1`**, where `2` has order 192 and `8 = 2³` generates the 64-gon (§240, §247).

**Infinite: the solenoid** `[P]`. The inverse limit of circles under the fold is the dyadic solenoid `(R × Q₂)/Z[1/2]`: the natural extension
in which the fold is invertible, a point being an angle with a coherent choice of all backward images, a 2-adic integer. Locally a circle
times a Cantor set, path components dense lines, cross-section `Z₂`; geometrically the Smale–Williams attractor of the fold on a solid torus.
**The plane is `R × Q₂`**, the polar fold plane with its two readings of the binary angle made into one space. Periodic orbits are the odd
mods (period `ord_m(2)`), the dyadic angles are the fibres over the 2-power torsion, the tower is a fibre, a Coleman power series is a
function on the fibre, the Amice transform (§2.1) is the Fourier transform on the fibre, and the solenoid's Fourier transform has
frequencies in `Z[1/2]`, all octaves at once.

**With the prime, and all primes** `[P]`. Adjoin `Q_p` and the plane is `(R × Q₂ × Q_p)/Z[1/2p]`; adjoin all primes and it is the adele class
group `A/Q`, dual to `Q`. Tate's thesis is the Fourier analysis on it and the product formula (§8's balance) is its Poisson summation. The
smooth domain is the pure 2-adic fibre of the solenoid; the prime is a static third coordinate; the resonances that matter are the
periodic orbits the field can see (the divisors of `p − 1`) and the carries between adjacent octaves along the fibre. 

---

## 16. The scope audit, and (K1⁺⁺) as the turn recursion

**What the named-prime certificate covers** (from `STATE.md` and `notes/PRIZE_PROOF_NS1003_20260907.md`). The attack half is proved at
`r_{BLS12-381}`: `ε_mca > 2^{−128}` for every `δ > δ*` by exact lattice enumeration (NS1003 §71). The safety half's named-prime residue is
bounded on the **structured family only**, every line the attack uses (§72, scope-corrected in §76); a general line is open in
characteristic zero and modulo `p` alike, and its characteristic-zero content is **(K1)** at conductor 256: every pair-free `U ⊂ μ₂₅₆` and
every `j` has `e_j(U) ≠ 0`, with the quantitative forms **(K1⁺⁺)**, `8 ∤ e_j(T)` for every fold-injective `T`, and **(TOE⁺⁺)** for rectangular
minors. So uniformity over all pencils is load-bearing, and the ring side is one of its sub-problems.

**(K1⁺⁺) is a turn recursion** `[P]`/`[T]` (`o026sk`). With `ζ = ζ_{2h} = 1 + π`, `e_j(T) = Σ_{|I|=j} ζ^{ΣI}`, so its π-adic coefficients are the
binomial moments `Σ_I C(ΣI, m)` of the subset sums, its reduction modulo `t^h + 1` is NS1003's antipodal imbalance vector
`Δ_j(m) = #{I : ΣI ≡ m} − #{I : ΣI ≡ m + h}`, and its valuation is `v = h·r + J_r` with `2^r` the content of `Δ_j` and `J_r` the
multiplicity of `t = 1` of the primitive part mod 2 (§3.5). Hence `(K1) ⟺ Δ_j ≠ 0` and **`(K1⁺⁺) ⟺ r ≤ 2`: the records never reach a third
turn.** NS1003 §61(iii)'s defect census at conductor 128 is reproduced exactly with this machinery: 3843 records, turn histogram
`{0: 3794, 1: 48, 2: 1}`, the one two-turn record at `(w, j) = (32, 31)` with `v = 154 = 5h/2 − 6`, and `v = h·r + J_r` on every record.

**One statement, two instances** `[D]`. The lane's ceiling (§244: one and two turns exact for the certificate, every deviation at the third
turn and bounded by half a turn) and `(K1⁺⁺)` (the records never reach the third turn) are the same statement, "the third turn is
bounded", for the certificate and for the records. Both are three-digit statements about binomial moments of subset sums, Granville's
three-bit windows, and the single carry across a turn is the square (§244). The whole characteristic-zero content of the safety half is
this one statement at conductor 256, and the field-side residue beyond it is the Gauss-sum phase of §13. 

---

## 17. Characteristics as digits, the octave before p, and NS1003's exact law as the half-turn ceiling

**Characteristic 2^r is r bits.** The content `r` of a record is the largest `r` with the record zero in characteristic `2^r` (§16); the
induction over `r` is Witt lifting, over the values' digits with positions fixed; its `p`-adic twin is Teichmüller and the Witt digits at `p`
(§239). The octave induction is over positions. The two are perpendicular ladders. Seen from the octave ladder `p` is a point of the tower:
the field holds `v₂(p − 1)` octaves and above them Frobenius at `p` is the dilation by `p`'s angle (§247), each further octave a quadratic
extension. The only characteristic-`p` fact is the wrap of values at `2^{256}` (§240).

**The octave before `p`, three ways** `[D]`. (1) In the field: the domain stops at `v₂(p − 1)` octaves. (2) In the proof: (TOE) descends every
general line to conductor 256, the critical polygon with `≈ log₂|F|` vertices, so the characteristic-zero content of the safety half is
`(K1⁺⁺)` at conductor 256: no record of characteristic 8 on an 8-octave polygon. (3) In the budget: a record vanishes at `p` only if
`log₂ p ≤ chord mass − depth` (§7), the chord mass is linear in the level, and the free regime reaches conductor 32 with the crude bound
(NS1003 §103) and about 64 with the exact chord mass. **The open window is conductors 64 to 256, three octaves, and three digits deep.**

**NS1003's exact law is the half-turn ceiling** `[D]`. The maximal record depth obeys `M(h) = min(h/2 + 2M(h/2), 5h/2 − 6)` (NS1003 §58). In
turns: one octave up doubles the previous maximum (the settling of §241, a zero below its shell doubles per level) and adds half a turn (the
carry of §244, the square); uncapped this reaches three turns by conductor `2^{12}`, and the cap `5h/2 − 6` is **two turns and a half**: the
third turn cut off at the half. This is the lane's ceiling measured on the records as their exact law, and it is why the depth saturates at
characteristic 8 at every conductor: structural two turns plus one bounded carry. The digit depth does not grow with the octave, which is
what makes stopping at the critical octave legitimate. 

---

## 18. The sheet cube at 128 and 256, the sections that reach content two, lifts over octaves, harmonics and subharmonics

**Cubes** `[T]` (`o026sl`). Over 64 sections (four structured, sixty random) and every layer at conductor 128: rigid fold `[0,64)∖{0,32}`
content `{0: 2944, 1: 956, 2: 4}` with max `v = 154 = 5h/2 − 6`; defect `{0,8}` `{0: 3712, 1: 192}`, max 114; defect `{0,8,16}` `{0: 3456, 1: 384}`,
max 90; ground state `{0: 4032}`, max `63 = h − 1`. At conductor 256 (16 sections) the same pattern: rigid fold `{0: 1504, 1: 492, 2: 4}`, max
`314 = 5h/2 − 6`; defect `{0,16}` max 214; ground state max 127. **(K1⁺⁺) holds throughout**, and content two appears only on the rigid fold,
only at the middle layer, and only for the structured sections (base, parity, mod-4, half), all four with the same `(r, J)`.

**Which sections reach content two** `[T]`. Rigid fold at 128, middle layer: **every** section that is a function of `v mod 8` (all 256) has
`r = 2`, with `J ∈ {22, 26, 32}`; every sampled section that is a function of `v mod 16` (600) has `r = 2`; random sections have `r = 1` on
1497 of 1500 (with `J = 30, 34, 38, …` in halving counts, the valuation law again) and `r = 2` on 3; single flips of the base reach `r = 2` on
14 of 62. The maximal valuation over all sections is **`160 = 5h/2` exactly**, `J₂ = h/2`: two turns and a half on the nose, which sharpens
NS1003's base-section law `5h/2 − 6` to the clean half turn. So content two is a resonance of the *section* with a sub-polygon: a periodic
section is a stabilizer state of the shift by its period (§: the Heisenberg kernel), and that resonance is what the second turn needs.

**Lifts over octaves, harmonics, subharmonics** `[T]`. Lifting a base configuration at `h₀ = 32` over `a = 1, 2, 3` octaves (sub-sheets
`c(v) ∈ [0, 2^a)`, conductors 128, 256, 512) leaves the records' maximal valuation fixed in absolute units, 64 (rigid fold), 31 (ground
state), 56 (two-point defect): **depth is intrinsic to the base conductor**, in agreement with the one-turn lemma. The harmonics `p_j(T) =
Σ_t ζ^{jt}` have content at most one, with exactly one turn attained at the octagon frequency `j = h'/8` on the rigid fold, and the fold
covariance `p_{2j}(T) = p_j(T²)` holds on every even harmonic tested: subharmonics are the harmonics of the fold, exactly. 

---

## 19. The parametric picture

**Parameters.** The base prime `ℓ` (here `2`); the octave `k`, `h = 2^k`, conductor `2h`; the digit depth `r`, characteristic `ℓ^r`; the layer or
frequency `j`; the section `s`; the place `v ∈ {∞, 2, p}`; for the field `v₂(p − 1)` and the angle of `p`.

**Master law** `[D]`, with `[T]` on every census of §§244–250 and `[P]` for the structural turns:

> `v = h·r + J_r`, `r` = the number of nested alignments of the configuration with sub-polygons, each full alignment one turn (one carry, one
> digit, read by Granville's `r`-bit windows of the binomial moments of the subset sums), the last partial alignment at most the half turn,
> the rotation by `i`, Pascal's central coefficient: `J_r ≤ h/2` at the last turn.

Ground state `r = 0`; a defect that is an antipodal coset `r = 1`; a periodic section on that fold `r = 2`; never `r = 3`. This is `(K1⁺⁺)`, the
lane's ceiling and NS1003's exact law in one line; the unproved part is the half: a partial alignment never pays a full turn.

**Every constant is a parameter value.** `8 = ℓ³` (three digits); `5/2 = 2 + 1/2`; `h/2` the half turn; `−6` a base-section offset gone over all
sections; `3/2 = 1 + 1/2` the anomaly; `1/4, 3/8, 1/2` the octagon's rotations as accident sizes; `−2` the alias weight and Dwork's `π`; `−1` the
pair, `F²`; `i` the square and the carry; `√2, √2 − 1, 1 + √2` the singular moduli at `τ = i, √−2`; `π/8, π/16` the first non-Clifford phases;
`256` the critical polygon `log₂|F|`; `32, 27, 24` the octaves a field sees; `192` with Goldilocks `= Φ₁₉₂(2)`.

**Even/odd, fractions, negatives, complex.** Even harmonics descend, odd are newborn; even moduli are tails, odd are cycles and units; even
characteristic carries digits, odd `p` is static; the parity section is the first resonant one. Fractions: dyadic angles are tails, odd
denominators cycles, fractions of a turn are digit positions, the accident sizes are `1/4, 3/8, 1/2`. Negatives: sheet signs, the antipode,
Dwork's constant, the alias weight, all the pair. Complex: `i` the carry, `√−2` the sine side and the Kummer ladder's first rung, chirality
the sign of the imaginary part; the Tate curve with nome `−2` holds both ladders.

**Prediction** `[C]`. For an `ℓ`-power domain the same law with the turn `v(ℓ)`, the carry the `ℓ`-gon's rotation `ζ_ℓ` (the central multinomial
coefficient of row `ℓ^k`), the partial alignment worth `1/ℓ` or `1 − 1/ℓ` of a turn (indistinguishable at `ℓ = 2`), and no record vanishing in
characteristic `ℓ³`. 

---

## 20. The carry polynomial for every prime: the prediction of §19 tested symbolically

**Statement** `[P]` (`o026sm`). With `h = ℓ^k`, `π = ζ_{ℓh} − 1`, a turn `v(ℓ) = (ℓ − 1)h`, the level polynomial is Eisenstein,
`Φ_{ℓh}(1 + π) = π^{(ℓ−1)h} + ℓ·S_ℓ(π)`, and the **carry polynomial** `S_ℓ mod ℓ` has a support independent of `k`:

- the `ℓ`-gon rotations `t^{jh}` at the fractions `j/(ℓ − 1)` of a turn, `j = 0, …, ℓ − 2`, with coefficients `C(ℓ, j + 1)/ℓ ≡ (−1)^j/(j + 1)`, the
  Witt addition polynomial of §239 (hockey stick over Lucas);
- the `ℓ²`-gon rotations `t^{(ℓ−2)h + uh/ℓ}` at the fractions `(ℓ − 2)/(ℓ − 1) + u/(ℓ(ℓ − 1))`, `u = 1, …, ℓ − 1`.

`ℓ = 2`: `{0, 1/2}`. `ℓ = 3`: `{0, 1/2, 2/3, 5/6}`. `ℓ = 5`: `{0, 1/4, 1/2, 3/4, 4/5, 17/20, 9/10, 19/20}`. Checked exactly for `k` up to 5, 3, 2.

**Cancellation** `[P]`. A carry term `c·t^s·raw` cancels the raw digit's leading term iff `c ≡ −1 mod ℓ`, and then the gain is `v((1 + π)^s − 1)
= ℓ^{v_ℓ(s)}`. The coefficient `(−1)^j/(j + 1)` equals `−1` only at `ℓ = 2, j = 0` (the alias constant); at the `ℓ²`-gon positions the
coefficient is `−1` for `u = 1` (`ℓ = 2`), `u = 1, 2` (`ℓ = 3`), `u = 1, 4` (`ℓ = 5`), with gain `h/ℓ`. **So, for every prime, the only cancelling
carry is at the `ℓ²`-gon and it is worth one position digit, `h/ℓ = turn/(ℓ(ℓ − 1))`**: the half turn and the square at `ℓ = 2`, a sixth of a
turn and the 9-gon at `ℓ = 3`, a twentieth and the 25-gon at `ℓ = 5`. The prediction "`1/ℓ` of a turn, carry the `ℓ`-gon" of §19 is corrected
`[X]`: the carry is the `ℓ²`-gon and the fraction is `1/(ℓ(ℓ − 1))`. The prime `2` is the worst case, and the only prime at which the alias
constant itself cancels, which is what produces the second turn of the rigid fold.

**The 3-adic rigid family produces no turn** `[T]`. At `h = 9` (conductor 27) every one of the 729 sections of `[0, 9) ∖ {0, 3, 6}` has content
0 at every layer with maximal valuation 6, a third of a turn; so do all 2187 sections of `[0, 9) ∖ {0, 3}` and of `[0, 9) ∖ {0, 1}` (max 6, 2);
at `h = 27` sampled sections give content 0 with max 30 of 54. Random 3-adic sections and subsets at conductors 27 and 81 have content 0
throughout. The depth-two phenomenon of the 2-adic rigid fold is the alias-constant cancellation, which has no odd-prime analogue.

**Parametric reading** `[D]`. Three value digits and one position digit at every prime: `(K1⁺⁺)` is "no record vanishes in characteristic
`ℓ³`" and the ceiling is "the last partial alignment is worth one position digit". The accident sizes of §233 and §244, `1/4, 3/8, 1/2` of a
turn, are the digits of `S₂` itself: `S₂ ≡ Σ_{m≥1} 2^{m−1} Σ_{u odd} t^{uh/2^m}` (Kummer), digit `m` the odd rotations of the `2^{m+1}`-gon, so
the carry polynomial is the whole ladder of sub-polygons, one per digit. 

---

## 21. The induction across digits: the carry ladder, the turn-to-turn formula, the Frobenius tower to the third digit

**The carry ladder** `[P]` (`o026sn`). `S = Σ_{0<i<h} C(h, i)/2 · t^i` has `v₂(S_i) = k − 1 − v₂(i)` (Kummer): the odd rotations of the `2^{m+1}`-gon
enter the carry at digit `m`, the square at digit 1 with coefficient `−1 mod 4`, the octagon's `ζ₈, ζ₈³` at digit 2, the 16-gon at digit 3.
The accident sizes `1/2, 1/4, 3/8` of §233 and §244 are the digits of one polynomial.

**The turn-to-turn formula and the dichotomy** `[P]`/`[T]`. When the reduced record `R = P mod (t^h + 1)` is even, with `P = P₀ + 2P₁`,
`Q₀ = P₀/(t^h + 1)` over `F₂`, `K = (P₀ − (t + 1)^h Q₀)/2`,

> `R/2 ≡ K + P₁ + t^{h/2}·Q₀  (mod 2, (t + 1)^h)`,

the next digit is the raw data plus the square-rotated raw digit. With `J₀ = J − h` the order of `Q₀`: `J₁ = J₀` if `ord(K + P₁) > J₀`;
`J₁ = ord(K + P₁) < J₀` is a loss; and a **tie** `ord(K + P₁) = J₀` is the accident, with `J₁ = min(ord(K + P₁ − Q₀), J₀ + h/2)` unless the two
coincide, the only way past the half turn. An accident is the raw second digit agreeing with the square-rotated first digit: the record
Teichmüller-like for one more digit. At conductor 128 (rigid fold with 13 sections, a defect with 6, four layers) the formula is exact on
all 32 single-turn readings: 6 no-accident, 9 losses, 4 ties with `J₁ = 12, 14, 16, 38` against `J₀ + h/2 = 42, 42, 42, 66`, no double
coincidence.

**The Frobenius tower** `[P]`/`[T]` (NS1003 §54, re-derived and checked). `E^{(2N)}(X)E^{(2N)}(−X) = E^{(N)}(−X²)` gives

> `e_j^{(N)}(S̃) = e_j^{(2N)}(S̃)² + 2(−1)^j Σ_{i<j} (−1)^i e_i^{(2N)}(S̃) e_{2j−i}^{(2N)}(S̃)`,

exact in `Z[ζ_{2N}]` for a set of integers `S̃` (155/155 at `(32, 64)` and `(64, 128)`): the record one conductor down is the Frobenius
square of the record plus twice an **interference of the layers `i` and `2j − i`**. Composed once more, modulo 8 the record is a polynomial in
the conductor-`4n` records of the lift (75/75 exact). **Induction across digits is induction across octaves of the integer lift**: the `r`-th
digit at conductor `n` is a Lucas parity of bit-containment counts at conductor `2^{r−1}n`; three digits are two octaves up; and `(K1⁺⁺)` is
one parity identity in the conductor-`4n` shadows of layers up to `4j`. The second-digit carry law `ē_j(T̃) = z^h(1 + z^{h/2})·Fr^{−1}(R)` is
the turn-to-turn formula in the `z`-basis, and its third-digit analogue is the lemma that remains. 

---

## 22. The smallest move: forces, the affine subspace of content two, the quadric of content three

**The smallest move is the Euler derivation** `[P]` (`o026so`). Moving one point by one vertex, `x_a ↦ ζx_a`, changes a record by `π·D_a e_j`
with `D_a = x_a ∂/∂x_a`; Euler's identity `Σ_a D_a e_j = j·e_j` says the sum of all single-point forces is the degree times the record. A
sheet flip `x_v ↦ −x_v` is `h` smallest moves at once and contributes `(1 − x_vX)/(1 + x_vX) = 1 − 2x_vX/(1 + x_vX)`, so for a fold image `V`
and a section `s`:

> `e_j(T_s) = e_j(V) − 2Σ_{v∈s} F_v + 4Σ_{u<v∈s} G_{uv} (mod 8)`, with `F_v = D_v e_j(V) = x_v·e_{j−1}(V∖v)`, `G_{uv} = x_ux_v·e_{j−2}(V∖{u,v})`,

exactly, since `E_V/(1 + x_vX) = E_{V∖v}`; in full, `e_j(T_s) = Σ_{I ⊆ flipped} (−2)^{|I|} x_I e_{j−|I|}(V∖I)`, the inclusion–exclusion over the
flipped set: **digit `r + 1` is the removal of `r` points, one turn each**, Pascal's rule for symmetric functions run from the ground state.

**Content two is a linear subspace** `[T]`. Rigid fold at conductor 128, middle layer: `e_j(V) ≡ 0 mod 4`, so content `≥ 2` is the kernel
`Σ_{v∈s} f_v = 0` of the force matrix mod 2, which has rank 10 on 62 columns: a subspace of dimension 52, density `2^{−10}` (19 of 20000
random sections; §250's 3 of 1500). The forces fall into 18 classes: the 14 points of the 16-gon have force 0 (hence those single flips keep
content two), the 16 points `≡ 2 mod 4` share one force, and the odd points form 16 mirror pairs `{v, 64 − v}` with equal forces spanning 9
dimensions; the forces sum to zero on every residue class mod 8, which is why every section periodic mod 8 lies in the kernel. The force
of a point depends only on its orbit under reflection and the sub-polygon structure, and the forces are in equilibrium on every crease of
the third fold.

**Content three is a quadric** `[T]`. On the kernel, content `≥ 3` is the zero set of the 64 quadrics `Q(s) = b + Σ_{v∈s} g_v + Σ_{u<v∈s}(G_{uv} +
f_uf_v)` (`b` the third digit of `e_j(V)`, `g_v` the second digit of the force, `f_uf_v` the binary carry of adding forces). On 3000 sampled
points of the kernel the quadric has no zero, as `(K1⁺⁺)` requires, and no coordinate of it is identically 1: the 64 equations exclude
content three only jointly, there is no one-line certificate of the kind NS1003 found at conductor 64. The lemma that remains is that this
system has no `F₂`-point on the kernel for every pair-free fold and layer. The prize is not proved.

---

## 23. The folding picture and the square-wave limit

**Folds and creases** `[D]`. Fold the circular sheet in half: the crease is the diameter, and the first digit of a subset count is the parity of
the signed count by crossings of that crease (`t^h = −1`). Fold again: the creases are the two perpendicular diameters, the square, the
carry of the second digit. A third time: the four diameters of the octagon, the carry of the third digit (§252's ladder, digit `m` the
`2^{m+1}`-gon). A record of content `r` is one whose signed crossing counts are balanced through `r` folds. The number of crossings of a
single subset path is unbounded and irrelevant; what is bounded is the number of successive folds at which balance can persist, and the
claim is two. A diameter in the set, an antipodal pair, balances at every fold forever: structure, infinite content, the fibre unions.
Without one, balance at fold `r` is bought by symmetry of the configuration one fold deeper (§22: content two needs sections periodic mod
8, the creases of the third fold, and the forces are in equilibrium on those creases), and symmetry two folds deeper does not buy balance at
the third fold because the third digit is quadratic in the sheets.

**Square waves** `[D]`. A square wave is the signal antisymmetric under the half-period shift, hence with only odd harmonics: that is
`t^h = −1`. Reducing the records modulo `t^h + 1` projects the subset-sum distribution onto the `−1`-eigenspace of the antipodal shift, its
square-wave component, which is the antipodal imbalance `Δ_j`; a union of pairs is even (no square-wave content, the record vanishes), a
pair-free set has square-wave content, and the depth is its 2-adic size. The sections periodic mod `2^r` are the Rademacher–Walsh square
waves on the sheet cube; §250 is square-wave sampling: period 8 buys the second digit, finer periods add nothing. **The square-wave limit is
the octagon**: three folds, three digits, with the octagon the last whose square waves balance a digit and the first that cannot balance
fully. The polygon's Nyquist frequency is `n` (the code is the low band, the attack words sit just above it and alias onto the coarse
polygon, the fold tower has `log₂ n` rungs); the field's is `p` (Fermat aliasing `x^p = x`), never approached by degrees below `2^{40}`, so
the field is static and contributes only the cutoff `v₂(p − 1)` on the rungs. The Gibbs overshoot is the archimedean analogy: a fixed
fraction of the jump at every resolution, as the half turn is a fixed fraction of a turn at every level. The prize is not proved.

## 24. Square the roots: one norm for every section, the jet recursion, and the certificate

**The move** `[P]`. `P(X)P(−X) = Q(X²)`. On the word it is the FRI fold, on the error locator it is Graeffe's root-squaring (the recurrence
`q_j = e_j² − 2e_{j−1}e_{j+1} + 2e_{j−2}e_{j+2} − ⋯` is §252's tower identity, exact), on the index it is the binary shift that drops the sheet
bit. In the plane it doubles angles and separates nothing on the unit circle; in the tree it squares every chord, one turn closer to 1 per
step: the same derivative `2t` read at the two places of the number 2. Its fibre is a sheet choice per root, and modulo 2 the fibre of
squaring is a coset of the half-turn ideal, since `(x + d)² ≡ x²` exactly when `v(d) ≥ h/2`: a list is a half-turn ball. The three
decoding thresholds are the three means of `(1, R)`: unique decoding `(1+R)/2` (the butterfly, arithmetic mean), Johnson `√R` (the Coleman
norm, geometric mean: a random-like agreement set of density `α` folds to density `α²`), capacity `R` (the AGM limit, the whole tower).

**One norm** `[P]`. On the rigid fold `V = [0,h) ∖ {0, h/2}` every section has `E(X)E(−X) = (1 − X^{2h})/(1 − X⁴)`, because the fold of `V` is
`μ_h ∖ {±1}`, pair-complete: the odd records are square roots of zero one fold up. Consequences, all exact: the half-turn lemma
`e_m ≡ [m even] mod π^{h/2}`, sharp; the energy identity `|e_j|² = 2Σ_{i<j}(−1)^i|e_i|²` at the middle layer, a vanishing Witten index under
particle–hole `e_{n−i} = ±ē_i`; and `E² = N·exp(2Y)`, `Y = Σ_{u odd} p_u X^u/u`, so the section enters only through the odd moments, with a
turn in front. Even moments are shifts down the tower, `p_{2^s u}(T) = p_u(T^{2^s})`; on the rigid fold level 1 vanishes and every level
`s ≥ 2` contributes `−1/2`, so the section-independent factor is `(1 − X⁴)^{−1/2}(1 − X^{2h})^{1/2}`, the random walk's return series.

**The ladder** `[P]`/`[T]`. Folded to conductor `2^a ≤ h/2` the rigid fold has `e_j^{(2^a)}(V) = [X^j](1 − X^{2^a})^{h/2^a}/(1+X)²`, middle value
`±2^a C(h/2^a − 2, h/2^{a+1} − 1)`, 2-adic valuation `k − 1` by Kummer (an all-ones block of digits), frozen at every conductor up to `h/2`;
at conductor `h` the record is exactly `0`; at `2h` it is resurrected with depth `min((k−1)h/2, 5h/2 − 6)` (24, 64, 154, 314 at `h = 16..128`).
The interference at conductor `h` is the pure count `h/4`, and at `2h` the alternating energy is `h/4` plus half-turn corrections of
valuation exactly `4h − 12` at every `h`: the deficit 12 is universal and masked by the constant below `h = 64`. The corrections are a sum
over pairs of odd frequencies of products of odd moments with Basel weights `1/(mm′)`, the two removed points contributing the leading
phases `(1 + i^m)(1 + i^{m′}) ∈ {2, ±2i}`.

**The jet recursion** `[P]`. Write `E = N₀ + π^{h/2}G`, `N₀ = 1 + X² + ⋯ + X^{h−2}`. Then `G(X)G(−X) + π^{h/2}wN₀G_even = −wΛ` exactly, with
`2 = π^h w` and `Λ = (N₀² − N)/2 = Σ c_n X^{2n}`, `c_n = #{m < m′ < h/2 : m + m′ = n}`. Squaring is additive at this precision, so the digit of
every record at the half turn is universal, `e_n(T_s) ≡ [n even] + [c_n odd]π^{h/2} mod π^{3h/4}`, and iterating places the universal
digits at `h − h/2^r`, a geometric series of square roots that sums to exactly one turn, where the sections begin. The removal norm
`N/(1 − ζ^{2v}X²)` is a Frobenius square mod 2, so the force is a Dirichlet kernel to a half turn, `F_v ≡ ζ^v(1 − i^v)/(1 − ζ^{2v})`, the
end-of-window phase over the chord of `2v`: zero phase on the 16-gon, phase 2 on `v ≡ 2 mod 4` (valuation exactly `h − 4`), a half-turn
phase on odd `v` (valuation exactly `h/2 − 2`), and `F_{h−v} = −conj F_v` exactly, so mirror pairs share a force. This is §22's table of 18
force classes derived from one formula. The double removal is the double Dirichlet kernel and is as shallow as the forces.

**The certificate** `[P]`. At conductor 128, layer 31, the third digit on the content-two kernel (rank 10, dimension 52) is a quadric whose
constant term is the base's jet `e_j(V)/4 mod 2`, of order `h/2 − 6`. The sum of its ζ-basis coordinates over `{2,6,10,12,14,16,18,20,22,26,30}`
is identically `1`: expanded exactly in the 52 kernel coordinates it has constant 1 and no linear or bilinear part. In the π-basis the
support `{2,4,12,20,24,32}` works, all even positions, the Frobenius image. The 64 quadrics span 29 dimensions on the kernel, so the
certificates form a 35-dimensional family and no support is canonical. Content three is therefore impossible on the whole family at this
conductor and layer. The reading `[D]`: each squaring makes one digit additive, but the additive room halves with each Frobenius (positions
`h/2`, then `h/4`) while the bilinear interference grows, so the third digit is overdetermined. Random pair-complete folds with random
lifts and random pair-free sets never exceeded content 1 in 15,000 records at `h = 16, 32`.

**What this does not prove.** The same bound at every layer, every conductor and every pair-free fold, which is (K1++); the field side,
where the residue ring `F_p^h` is reduced and perfect, the fold's pullback (even functions) and squaring are different maps, and the
only bridge is the integer `N(T)` through the product formula; and the general orphan count beyond two-frequency pencils. The prize is
not proved.

## 25. The Galois move: adjoin the sheet, read the discriminant

**The move** `[P]`. The ambiguity is the sheet; adjoin it. The records of a pair of sheets are the two roots of one quadratic over the
ring of sheet-invariants, which is the ring of functions of the fold:

    Z² − 2P(X²)·Z + N(X²) = 0,   E(±X) = P ± √(P² − N),   P² − N = X²·R(X²)².

The invariants are the trace `2P` (the live layers) and the norm `N` (the fold); the odd part `R` (the dead layers) is the square root of
the discriminant, and "a list is a half-turn ball" is "a square root of a discriminant is determined modulo 2 up to the kernel of
squaring". The depth of the uncertain part is half the depth of the discriminant, `AM² − GM²`, Landen's gap.

**The square of the uncertain coefficient** `[P]`. With `P = N₀ + D_e`, `N₀ = 1 + Y + ⋯ + Y^{h/2−1}` and `D_e` the even deviations (half a
turn deep), `P² − N = 2Λ + 2N₀D_e + D_e²`, and the coefficient of `Y^{h/2−1}` of `P² − N = YR²` is `Σ_{a+b=h/2−2} e_{2a+1}e_{2b+1}`, so at the
middle layer (exact, harness o026sq)

    e_j²/2 = h/4 + Σ_m d_{2m} + Σ_{m<m′} d_{2m}d_{2m′} − Σ_{a<b, a+b=h/2−2} e_{2a+1}e_{2b+1}.

The count `h/4`, the even deviations, their pairwise products, minus the pairwise products of the lower odd records at particle–hole
partner layers (`e_{2b+1} = ±ē_{2a+1}`): the holomorphic twin of the energy identity, which it reproduces by conjugation. Content two is
the right side `≡ 0 mod π^{3h}`, content three `≡ 0 mod π^{5h}`. The dead layers do not disappear, but they enter only in pairs and one
turn deeper than the live ones; the uncertain coefficient itself has been replaced by its square, a symmetric function of the two
sheets. (A first draft claimed the odd layers drop out; the harness caught it `[X]`.)

**Two bases of the sheet cube** `[P]`. On the cube the record is homogeneous, `e_j(T_s) = Σ_{|J|=j} ζ^{ΣJ} χ_J(s)` with
`χ_J(s) = (−1)^{Σ_{v∈J}s_v}`: a Walsh polynomial of degree exactly `j`, unit coefficients, no 2-adic information. The digits appear only
in the monomial basis through `(−1)^{s_v} = 1 − 2s_v`, which produces §253's `Σ_I (−2)^{|I|} s_I ζ^{ΣI} e_{j−|I|}(V∖I)`. Content `r` is
the vanishing of the Möbius expansion below degree `r`, and the number 2 is the conversion factor per variable between the
multiplicative basis (characters, Fourier, Galois) and the additive basis (monomials, radix, carries). It is the same binomial transform
that gives the position digit on the polygon's index bits; the turn digits are the sheet-cube transform, the position digit the index
transform: "three value digits × one position digit" with both transforms named.

**The norm** `[P]`. Over `Gal = (Z/2h)^× = {±1} × ⟨5⟩` the conjugation factor is the energy and the octave factors are the twists `σ_a`,
so `N(e_j(T_s)) = Π_{a∈⟨5⟩} |σ_a e_j(T_s)|² ∈ Z` with `v₂(N) = v(e_j)` in turns: content is the number of times 2 divides a product of
`h/2` energies of twisted configurations, and the energy identity is Galois-equivariant. Depth has become divisibility of a rational
integer, the form the field side reads (`p | N` is the orphan at `p`).

**Three mirrors, three prices** `[D]`. The antipode `x ↦ −x` squares the signs away (`E(X)E(−X) = N`) and localizes the uncertainty to a
half-turn ball at the price of halving the information; conjugation (particle–hole `e_{n−i} = ±ē_i`) turns the Newton identity at the
dead degree into the energy identity at the price of a turn and another halving (`2v(e_j) = h + v(Σ)`); the reflection `v ↦ h − v` gives
`F_{h−v} = −conj F_v`, mirror pairs share a force, and shapes the quadric's bilinear part. The transfer is square root → energy → count plus
corrections, each step a symmetrization over the ambiguity; what the symmetric functions cannot see is exactly the list.

**Status by layer and conductor** `[T]` (harness o026sq). A layer is alive iff `j ≡ 3 mod 4` (the pair-count parity). The content-two
set is empty at every alive layer except the middle, at `h = 32, 64` for all odd layers and at `h = 128` for the middle, and at `h = 16`
it is empty at the middle as well (content ≤ 1 everywhere, as the first test found); at the middle for `h ≥ 32` it is a subspace of
codimension `h/8 + 2`, dimension `7h/8 − 4`. Linear certificates are exact at `h = 32, 64`. At `h = 128`
(conductor 256) the quadric space has dimension 56 on the 108-dimensional kernel, no zero was sampled, and no certificate of degree one
or two exists: the constant is independent of the quadrics and their pairwise products. An earlier claim of a degree-two certificate was
the trivial solution with the constant as an unknown `[X]`. Content three at conductor 256 is open; a random model would allow `2^{52}`
zeros among `2^{108}` kernel points, invisible to sampling, so the uniform proof must come from the structure of `D_e²` (Frobenius
squares and Basel-weighted cross terms), not from linear algebra on the quadrics. The prize is not proved.

## 26. Discussion ledger: constants, decoder, two frequencies, the three directions at 2, the transfer to p

`[D]` throughout; nothing here is banked as a theorem.

- **e, π, i at the prime 2.** `e` is the radix 2 (the discrete exponential, `Δ2^s = 2^s`; Mahler's binomials replace `1/k!` because
  `v₂(k!) = k − s₂(k)`); Dwork's `π` is `−2` (`π^{p−1} = −p`), so `π = −e`; `i` is one half turn from 1 and `(1−i)² = −2i`, so Dwork's `π` is
  the square of the half-turn chord up to `i`. Euler's identity is `(1+π)^h = −1`, i.e. the carry polynomial `π^h = −2S₂(π)`, and Dwork's
  `exp(−2(x − x²))` takes the value `−1` at `x = 1` (checked: the partial sums converge 2-adically). The periods: `π/2` is the DFT as the
  quarter turn of the time–frequency plane (`F² = parity = the antipode`, `F⁴ = 1`, trace of the unitary DFT `1 + i` = the half-turn
  chord, eigenvalue multiplicities the quadrant counts); `π` is the turn `v(2) = h`; `2π` is `ζ^{2h} = 1`, and 2-adically `log ζ = 0`:
  no period, torsion instead; `π²` is the Gaussian/chirp, `e^{−πx²}` the fixed point of `F`, Bluestein's `xy = (x² + y² − (x−y)²)/2` with
  the chirp living one octave up, and 2-adically `4 = π²`, the threshold where `exp` and `log` exist, the Klein group `(Z/8)^×`.
- **Square the roots.** `P(X)P(−X) = Q(X²)`: FRI on the word, Graeffe on the locator (the tower identity), the binary shift on the index.
  Expands the circle, contracts the tree: the product formula for the number 2. Fixed points 0, 1, ∞; critical value `−2`; only
  diameters balance. Lists are fibres of squaring, half-turn balls mod 2. Decoding is inverting it: fold to `(1 − X)^n` (the Hamming
  weight is the locator at the bottom), unfold by Hensel with one sheet bit per root, pay in turns; the Jacobian is the force matrix.
- **The decoder dictionary.** Distance = degree of the locator; the fold = Graeffe image minus coherent cancellations (a lone error cancels
  only at `γ = −x`, a pair only at the Möbius value `x(ρ+1)/(ρ−1)`); proximity gap = no loss beyond coherent cancellations; CA = one
  agreement set upstairs; MCA = no orphans (the list of the fold is the fold of the list); list decoding = the tower carries lists down
  and up. A radix-2 list decoder (fold with two `γ`, recurse, pair lists by agreement set, lift) is correct exactly when MCA holds; the
  Grand MCA challenge is its failure probability. The three thresholds are the three means of `(1, R)`: unique `(1+R)/2`, Johnson `√R`,
  capacity `R`; the fold squares a random-like agreement density, so Johnson is the agreement that one fold sends to the floor; lists
  over one folded set are a Plotkin code of sections; Hensel: unique = simple root, list = multiple root, Reed–Muller levels.
- **Two frequencies.** `x^a + γx^b = x^b(x^{a−b} + γ)`: Ptolemy's epicycle, beat at `a − b`, zeros on a coset of `μ_{gcd(a−b,N)}`: the exact
  orphans are sub-polygons, pair-free removes them. Each level has its Euler identity `1 + x^{2^s·odd} = 0` on a coset. The fold drops
  the low bit of a frequency; `γ` enters only at the bits where `a, b` differ (their Hamming distance); frequencies merge after
  `k + 1 − v₂(a − b)` folds, the FFT's bit reversal being point/frequency duality. Odd frequencies are Galois conjugates `σ_a`, chirality is
  the sign digit, the lane's family (exponents `≡ 1 mod 4`) is one fibre of `x ↦ x^{h/2}` over `i`, a 2-adic quarter. Real form: a Lissajous
  figure cut by a line; Fourier dual: a two-point configuration, orphans = two translates of `1̂_S` in the low-pass span; rank one of the
  general line-meets-subspace problem.
- **The budget.** Chord mass `= v₂(N(T)) + Σ_{odd q} v_q log₂ q`; an integer below `p` is a `p`-unit, so configurations with odd leak
  below 256 bits are immune outright (the deterministic radius, small); beyond it the budget `2^{−128} = p^{−1/2}` is the Weil error term
  of the point count on `{p | N(T)}`, the answer point; `2^{−128}` is also 128 turns of absolute depth, more than the field's tower, so
  the field-side budget is counting, not depth.
- **The three directions at 2.** Unramified: `F_{2^n}`, Galois rings `GR(4,n)`, Kerdock/Preparata, odd polygons, Frobenius an automorphism.
  Ramified: `F₂[i] = F₂[ε]/(ε²)` the dual numbers, `F₂[ζ_{2h}] = F₂[ε]/(ε^h)` the jets of the fat point at 1, forces are first-order jets,
  Frobenius `ε ↦ ε²` is the fold with kernel the half-turn ideal. Both: `Z₂[ζ_{2h}]` bigraded by turns and positions, glued by
  `ε^h = −2S₂(ε)`. At `p` all three collapse: `F_p^h` is reduced and perfect, the fold's pullback (even functions) and squaring are
  different maps, so "the second digit is a square hence linear" has no translation; what transfers is the pullback halving in the
  Galois–Fourier (resolvent) basis, where Gross–Koblitz makes the character index `a/2h` a literal valuation, and the integer `N(T)`.
- **Radix-2 arithmetic.** Both operations are shifts with carries as the only coupling; `p_{2^s u}(T) = p_u(T^{2^s})` decomposes the
  moments by level, `E_T = exp(Σ_u [p_u(T)X^u − Σ_s p_u(T^{2^s})X^{2^s u}/2^s]/u)` with Artin–Hasse's shape and integrality by the
  Frobenius congruences; on the rigid fold level 1 vanishes and every level `≥ 2` gives `−1/2`, the fixed factor being the random
  walk's return series. The Pell butterfly: `(P, R)` additive, `N` multiplicative, `P² − YR² = N`, content the 2-adic AGM gap. Content as a
  carry chain through levels (generate/propagate = the Frobenius congruences). Signed digits (NAF) as the real form at every level.
- **The corrections.** `Σ_{even}(|e_i|² − 1) − Σ_{odd}|e_i|²` is a truncated Witten index, energies are products of distances to `±2` on
  the Chebyshev line, and by `E² = N exp(2Y)` the alternating energy is `±[X^{h−2}]N sinh²(Y)`, a sum over pairs of odd frequencies with
  Basel weights `1/(mm′)`, the two removed points giving the leading phases `(1 + i^m)(1 + i^{m′})`; periodic flip sets have odd
  spectrum `2Σ_a ζ^{am}/(1 − ζ^{8m})`, two turns minus 8 deep, the Gibbs leakage of the half window, which is why they are deep. Content
  two is linear because the quadratic term in the flips is a Frobenius square: `Λ(s)² ≡ M(s) mod 2` with `Λ(s) ≈ Σ_{v∈s} artanh_{<h/2}(ζ^v)`;
  the second digit sees the flip set only through one fold (`δ_u² ≡ δ_{2u}`), the third is the first to see the sheets.

The prize is not proved.

## 27. The count ceiling: content three exists at conductor 256, and the depth is half the depth of the count

**The fact** `[T]` (harness o026sr, exact). At conductor 256, middle layer, 32 of the 256 mod-8-periodic sections of the rigid fold have
`v(e_63) = 384 = 3h`: pair-free subsets of `μ_256` whose middle record is divisible by 8. Over the periodic sections the maximal depth
is `24, 64, 160, 384` at `h = 16, 32, 64, 128`, which is `(k−1)h/2`; `5h/2` was its value at `k = 6` only. Random sections never exceed it.

**The law** `[P]`. `e_j² = ±2Σ` and `Σ = h/4 + C`: the count of even layers below the middle, a power of 2 sitting at `(k−2)h`, plus the
half-turn corrections. When the corrections cancel below the count, the count alone sets the depth, `v(e_j) = (k−1)h/2`: a square root of
zero is exactly as deep as the square root of the number of live layers. The periodic sections are those whose corrections cancel that
far (`[T]` all maximal sections have `v(C) > (k−2)h`); the base's corrections stop at `4h − 12`, giving `min((k−1)h/2, 5h/2 − 6)`. The
ceiling can fail only at a tie `v(C) = (k−2)h`, the one open case on this family. Quantization in the plainest sense: the depth is the
2-adic size of a count.

**What it retracts** `[X]`. The half-turn ceiling per zero, "the third turn is bounded", (K1++) as `8 ∤ e_j(T)` for pair-free `T`, and §25's
expectation that content three at 256 is excluded. What it keeps: (K1), since the count is nonzero; the certificate at 128, which is the
shadow of `5h/2 < 3h` at `k = 6`; every identity of §§24–25. What it explains: why a parity certificate exists at 128 and no certificate of
any degree at 256 (the ceiling there is exactly `3h`), and why the content-three sections are the periodic ones (their odd spectrum is
the Gibbs leakage of the half window, two turns minus 8 deep, so their corrections are the deepest).

**Where this leaves the chain** `[D]`. The ring-side item was a fixed bound on digits; the true statement is a logarithmic bound set by one
explicit integer. The question "how deep can a square root of zero be" now has the answer "half as deep as the count, unless a tie", at
least on the rigid fold; for another pair-free fold the count is another integer (the number of layers whose folded record is a unit),
to be read off the same identity. The field side is untouched: at `p` the count `h/4` is a unit and the whole mechanism is silent, so
the safety half cannot come from digit bounds at all; it must come from counting at `p`. The prize is not proved.

## 28. The count law in general, in the language of ideals

**One identity for every configuration** `[P]`. For `T` of even size `n`, middle layer `j = n/2`, `ω = Π t`:

    Σ_{i=0}^{n} (−1)^i |e_i(T)|² = (−1)^j ω̄ · e_j^{(h)}(T²).

Positive at ∞ on the left, one record one fold down on the right. On a dead-middle fold the right side is zero and the depth of the
middle record is `(h + v(Σ_{<j}))/2`, `Σ_{<j}` the alternating energy below the middle.

**Lists are half-turn balls for every `T`** `[P]`. `E_T² ≡ E_{T²}(X²) mod 2` and squaring is additive, so each record is the Frobenius square
root of the folded record to a half turn. The leading term of `Σ_{<j}` is therefore a quantity of the fold alone, the count
`K(W) = Σ_{i<j}(−1)^i |√e_i^{(h)}(W)|²`, and the depth potential of the whole list over `W` is `(h + v(K(W)))/2`, attained unless the corrections
tie the count.

**The count is the number of unit layers of the fold** `[T]`. For the half polygon minus the `2^a`-torsion the folded generating function is
`(1 − X^h)/(1 − X^{2^a})`, a geometric series, the unit layers are the multiples of `2^a`, the count is `h/2^{a+1}`, and the maximal depth is
at most `(k−a)h/2` (harness o026ss), attained at `h = 32` (`64, 48, 32`), `h = 64` (`160, 128, 96`) and for `a = 1, 3` at `h = 128` (`384, 256`);
at `h = 128, a = 2` the sample stops at `308 = 320 − 12`, the base-type deficit, so the potential is an upper bound there. For `a = 0` the count is 1 and
every section of the full half polygon has depth exactly `h/2`. The rigid fold is the deepest member because its fold is the most regular
generating function there is, and each further torsion level costs half a turn. The same count explains the layer scan of §25: at an odd
layer `j` the count is `(j+1)/2`, deep only when `j + 1` is a large power of two.

**Ideals** `[D]`. `(e_j(T)) = (π)^v 𝔞`: the exponent of the one ramified prime is the content, the odd part `𝔞` is supported on degree-one primes,
exactly the prize fields in which `T` is an orphan configuration, with `N𝔞` bounded by the chord mass. The sheet involution fixes `(e_j)` and
its relative norm is `(e_j)²`; on a dead fold `(e_j)² = (2)(Σ)`, so `(Σ) = (π)^{2v−h} 𝔞𝔞̄`: the odd part of the alternating energy is a norm from
`K` to `K⁺` and every odd prime in it comes with its conjugate; the count is the pure ideal `(π)^{(k−2)h}` with no odd part. Weber: the units
of the smooth domain are (where known) the chord ratios, so a record is `π`-power × odd primes × chords. Stickelberger is the model for an
ideal law at `p` (Gauss sums' exponents are digit sums); the record's law at 2 has the same shape with the count in place of the digit sum.

**The trace is a collision count** `[P]`. `Tr(ζ^m)` is `h, −h, 0` for `ζ^m = 1, −1`, other, so `Tr(|e_i(T)|²) = h(A_i(0) − A_i(h))`, collisions
of subset sums minus antipodal collisions, and `Tr(Σ) = h𝒜` with `𝒜` the alternating collision count. A record of `m` turns forces
`2^{m−k} | 𝒜`: depth forces collisions. A tie beyond the count would need `C ≡ −2^{k−2}` modulo `π^{(k−2)h+1}` simultaneously for all Galois
twists of the configuration, a Galois-invariant cancellation, and then an even collision count. The prize is not proved.

## 29. The move at every place, the fibre's statistics, and the complement

**The signature move.** Pair each layer with its hole, alternate, and the sum folds:
`Σ_i (−1)^i e_i(T) e_i(T^{−1}) = ± ω̄ e_{n/2}(T²)`, one identity in `Z[ζ]`, read at three places. At 2: a count plus Gibbs corrections, depth
born only where the fold dies and never growing on the way up (`v₂(e_j(T)) ≤ v₂(e_j(T²))` off ties). At ∞: a sum of squares, and
`N(e_j) = 2^{h/2} N⁺(Σ)`, so the record's integer is the real norm of its energy and size pays for every orphan. At `p`: a unit equation,
orphan `⟺` the corrections equal minus the count, and counting orphans is a Boolean exponential sum on the half polygon, a spin chain with
polygon-covariant couplings whose ordered states are the Walsh sections that are deepest at 2; the second half of the move at `p` is to
count by characters on both sides at once, `λ ∈ F_p` and `s` on the cube, so a count becomes a partition function, then diagonalize the
couplings by the DFT. What the move cannot remove is the Boolean constraint on the spins; that constraint is the list.

**Fibre averages are fold invariants** `[P]`. On the sheet cube `e_j(T_s) = Σ_{|J|=j} x_J χ_J(s)` and the Walsh characters are orthogonal, so
`𝔼_s[e_a e_b] = [a = b] e_a(T²)`: the mean square of a list is the folded record, zero on a dead fold. Pairing with the inverted configuration,
`𝔼_s[e_j(T_s) e_j(T_s^{−1})] = C(|T|, j)`: the mean energy of a list is a binomial coefficient, and on the rigid fold the count `h/4` is the mean
alternating energy to leading 2-adic order, so depth at 2 is the mean's and the deep sections are those whose correction equals the mean
correction. All even moments are universal polynomials in the folded records, odd moments vanish, and the joint generating function
factors over the fold: `𝔼_s Π_r E_{T_s}(X_r) = Π_{w∈T²} F_R(w; X)`, `F_R` the even part of `Π_r(1 + √w X_r)`, whose roots in `√w` are the points
where `Σ_r artanh(yX_r)` is a half period: Euler's identity in the `X`-variables. Over a full polygon the product is a resultant with
`Y^h − 1`, a closed form.

**The orphan count is a Fermat moment** `[P]`. At `p ≡ 1 mod 2h`: `#{s : e_j(T_s) = 0} ≡ 2^m − Σ_s e_j(T_s)^{p−1} ≡ 2^m(1 − M_{p−1}(T²)) mod p`, with
`M_{p−1}` the `(p−1)`-th fibre moment, a universal polynomial in the folded records: the number of orphan sections modulo `p` is an invariant of
the base point, with the shape of a Hasse–Witt invariant (points of a curve mod `p` are 1 minus a coefficient of a power of its equation).
Averaging over the whole tower of fibres gives the universal count of random configurations, the answer point.

**The complement** `[P]`. `E_D(X) = 1 − X^{2h}` on the full polygon, so `e_j(T) = (−1)^j h_j(D∖T)`: the record of an agreement set is the complete
symmetric function of its error set, the divided difference `[t_1, …, t_e] x^{j+e−1}`, which is §11's piercing condition seen from the other
side of the polygon; the sheet cube passes to the complement. Two errors: `h_j = (t₁^{j+1} − t₂^{j+1})/(t₁ − t₂) = 0 ⟺ (t₁/t₂)^{j+1} = 1`: an orphan
is an error pair on a sub-polygon of the layer's period, the Euler identity of that level; over the four sheet choices the count is 0, 2 or 4
by whether the ratio is `(j+1)`- or `2(j+1)`-torsion. For `e` errors the condition is a Vandermonde-weighted power sum vanishing, a
hypersurface of degree about `j + e` whose exact solutions are the sub-polygon configurations. The fibre moments of a large agreement set are
the full polygon's closed form divided by `e` factors, one per folded error.

**The √p threshold** `[D]`. Counting solutions on `μ_{2h}^e` by the characters of `F_p^×` trivial on the polygon gives `(p−1)/2h` characters per
coordinate and Weil bounds of size `p^{e/2}`, which beat the main term `(2h)^e/p` only when `2h > √p`. The prize polygon is `2^{32}` against
`√p = 2^{128}`: Weil is useless, `ε* = p^{−1/2}` is the scale at which it would stop being so, and below it the count must come from the
polygon's own structure, torsion configurations plus whatever the field adds.

**The deficit 12** `[T]`. The Basel-weighted corrections split as window×window at `4h − 12`, window×two-point at `4h − 10`, two-point×two-point
at `(k−1)h` (a count, one turn below `h/4`, the 2-adic Basel problem: a Basel sum over a dyadic block is as deep as the block). Inside
window×window the single extreme pair `(1, h−3)` and the bulk are both at `3h − 2` and cancel to `4h − 12`: the overshoot of the truncated half
window, fixed in chord positions as the archimedean Gibbs constant is fixed in amplitude. The base's deficit 6 is its square root. Not the
Basel denominators (those are units 2-adically); the chords. The prize is not proved.

## 30. The residue balance: the middle layer at the prime p

**The divisibility series** `[P]`. Across layers the records of an agreement set are the syndrome sequence of the error locator,
`j ↦ h_j(E) = Σ_t Res_t x^{j+e−1}/Λ_E(x)`, a cyclotomic recurrence of order `e`, periodic in `j` with period `2h`. Two errors give the Lucas
sequence `U_{j+1}(t₁,t₂)` with norms that are powers of two: no odd orphan primes at all. From three errors on the norms acquire primitive
prime divisors `≡ 1 mod` the order of the polygon they see (§243's census): the non-torsion orphans are the primitive divisors of a periodic
cyclotomic Lucas sequence of order `e`. (All of this is the regime `e ≪ h`; the lane's pair-free sets have `e ≥ h`.)

**The residue balance** `[P]`. At the middle layer `j = h − e/2` the exponent is `h + e/2 − 1`, `t^h = ε_t` is the sheet sign, and the residues of
`x^{e/2−1}/Λ_E` sum to zero, so

    h_j(E) = 2 · Σ_{t on one sheet} Res_{x=t} x^{e/2−1} / Π_{k∈E}(x − t_k).

The middle record is one turn times the residue sum over a sheet; an orphan is a configuration whose residues balance between the two
sheets. In alternant form `h_j V = −2·det[[odd]_i t_i^{e/2−1}, t_i^{e−2}, …, 1]`. One-sheet error sets vanish identically; a set with one error
alone on a sheet never does. For four errors the condition is the divided difference `[t₃,t₄] x/((x−t₁)(x−t₂)) = 0`, which is `t₃t₄ = t₁t₂`:
the exact middle-layer orphans are the multiplicative parallelograms with same-sheet pairs, and nothing else (exact, `h = 16, 32`).

**What the field shows** `[T]`. At `h = 16`, `e = 4`, `F_97`, exhaustively: one-sheet triples have a full coset of completions, mixed triples at most
one, the parallelogram point `t₁t₂/t₃` when it is new, mean 0.933 against the random density `1/p ≈ 0.3`. So at the middle layer the orphans
at `p` are all exact ones, torsion-type, with no random component; the random `1/p` density, the primitive divisors, appears only off the
middle layer, where the lacunary gap is not a turn. On each sheet the equation has degree `≤ e − 2` in any one error, so mixed-sheet sets have
at most `2(e−2)` completions per `(e−1)`-subset at every prime, Weil-free.

**Correction** `[X]`. A first draft identified one-sheet sets with "non-pair-free" and claimed the bound for pair-free sets; for `e ≪ h` no
agreement set is pair-free. The dichotomy is one-sheet versus mixed-sheet, and the residue balance is the general statement.

**Where this leaves the field side** `[D]`. The single-record question at the middle layer is now exactly solved for four errors and
structurally described for all `e`: residues balancing across the two sheets, torsion-type solutions. The non-torsion orphans are a
divisibility-sequence phenomenon off the middle layer, and the pair-free regime `e ≥ h` is where the lane's (K1) lives, where the same
residue balance has `h` terms per sheet and the count is the question. The prize is not proved.

## 31. Resonance and the Hamiltonian: the field side at small primes

**The dictionary** `[D]`. `E_T(X) = Π(1 + x_vX)` is the grand partition function of a free lattice gas with activities on the unit circle, the
layer is the particle number (the Euler operator has `e_j` as eigenstate with energy `j`), the configuration is its own Lee–Yang zero set,
the fold is decimation by 2 (the Lee–Yang zeros square; the Julia set of `z ↦ z²` is the circle at ∞ and the Gauss point at 2, as for the
hierarchical models of Derrida–De Seze–Itzykson), the sheets are a `Z₂` gauge field whose average is the fold (block spins), the alternating
energy is a Witten index invariant under the RG (the signature move), the digits are degenerate perturbation theory in the coupling `−2`
(forces first order, the quadric the second-order effective Hamiltonian with the `G_uv` as virtual transitions), and the count law is an
entropy: depth is half the log of the number of intermediate states.

**Resonance at `p`** `[T]`. The MCA error is the partition function at imaginary temperature, `S_j(λ) = Σ_s ψ(λ e_j(T_s))`. At the free layer it is
a product of cosines over the configuration, exponentially small once the scaled polygon `λμ_{2h}` is not concentrated near 0 mod `p`
(Bourgain–Glibichuk–Konyagin suffices for that). At layer 2 it is a Gauss sum, because `e_2 = (e_1² − p_2)/2` with `p_2` a fold invariant, and
its size is `2^m/√p`: the Weil scale is the quadratic layer's character sum, measured at `h = 16`, `p = 97, 193`, for the rigid fold and a
random set. Higher layers are smaller; the middle layer about `0.026·2^m` at these sizes. In the pair-free regime the orphan counts sit at
the random value `2^m/p` at every layer: no resonance. Resonance is where the scaled polygon has a block near 0: at the named primes the
radix block `1, 2, 4, …` of the polygon, i.e. the structured family and the attack.

**The toy radix lattice** `[T]`. For `p = 241 = Φ₂₄(2)` the short Boolean vectors of `{c : Σ c_i 2^i ≡ 0}` are exactly the cyclotomic polynomials
in the radix (`Φ₈(2³)`, `Φ₂₄(2)`, `Φ₃(2^8)` with shifts and signs: 24, 48 + 16), above chance at supports 2 and 3, and from support 5 on the count
is the random expectation to 1%. Resonance is the small-support block; off it the lattice is random at density `1/p`. For the named primes
the block is generated by the sparse `x` of `p = Φ_n(x)` rather than by 2 itself.

**Abelian or not** `[D]`. Everything at 2 is abelian: cyclic polygon, elementary sheet group, abelian Galois group, the fold being the Adams
operation `ψ²` of the λ-ring of symmetric functions (a Galois automorphism on the odd torsion, an endomorphism with kernel `{±1}` on the
2-part). Non-abelian structure enters three times: the Clifford/Heisenberg phases of the `Z/4` refinement at the third digit (Brown's
invariant, the octagon), the symmetric group in the alternants at `p`, and the affine group `F_p ⋊ F_p^×` behind the exponential sum over a
small subgroup, which is the sum-product obstruction and the one place no abelian argument reaches. The prize is not proved.

## 32. The two cycles together, and geometry on F_p^×

**The two cycles** `[P]`. `F_p^× ≅ μ_{2^v} × μ_m`, the polygon and the odd cycles, and by Kronecker–Weber `Q(ζ_p)` contains `K₂`, cyclic of
degree `2^v` with Galois group the polygon (the fold tower reappears as `Q ⊂ Q(√p*) ⊂ … ⊂ K₂`, Gauss's sign at the first step, Matthews'
quartic sign at the second, the `2^k`-order phases open beyond: the lane's item (iii) is this tower read at `p`), and `K_m`, the odd field fixed
by the polygon. The Gauss-sum transform exchanges the cycles: the polygon's additive sums are built from the odd-order Gauss sums, the
odd cycles' from the 2-power ones. Goldilocks is the regular case: its odd part is `3·5·17·257·65537`, the Fermat primes, each a field whose
unit group is itself a pure 2-power polygon.

**The free layer is a unit of the odd field** `[P]`/`[T]`. `Π_{x∈H}2cos(2πλx/p)` is, in absolute value, a cyclotomic unit of `K_m`, its `m`
conjugates are the cosine products over the cosets, their product is exactly `±1` (verified in `Z[ζ_p]` at `p = 97, 193`), and the layer-1
orphan count of the full sheet cube is `(2^N + N·Tr u)/p`, an integer (`44278048`; `95578984837942144`). The excess over random is the
resonant conjugate, the coset concentrated near 0, holding the radix-type small integers (2 at 97; 8 at 193), and it is `N·P_max/p` to 1%.
This is the first exact 2-and-`p` measurement: the resonance of the 2-cycle inside the additive circle of `p` is one conjugate of one unit.

**Geometry on `F_p^×`** `[D]`. Two circles, additive `x/p` and multiplicative `log x/(p−1)`, embed `F_p^×` in a torus equidistributed at scale
`p^{−1/2}`; the polygon is a horizontal slice and the field side is the distribution of its vertical projection. The geometry that computes
is the polygon lattice `L_ω = {c ∈ Z^N : c(ω) ≡ 0 mod p}`, determinant `p`, the preimage of the prime above `p` in `Z[ζ_N]`: a record is a
closed loop on the additive circle with polygon edges weighted by the histogram, an orphan is a lattice point, the exact sublattice
`I = (x^{N/2} + 1)` is the pair-complete part (vanishing at every place, Lam–Leung), pair-free means `Δ ∉ I`, content at 2 is the 2-adic
distance to `I`, orphan at `p` is membership in `L_ω`, and the Gaussian heuristic is the random count `1/p`. Resonance is a short vector of
`L_ω` outside `I`: Goldilocks' triangle `2^{64} − 2^{32} + 1`, BLS's triangle in `μ₄ × μ₃`. A third geometry, the word metric of double-and-add,
has resonance as the small ball around 1 and MCA as the spectral gap of the Cayley graph, which is the equidistribution of `⟨2⟩`.

**The pencil sweep** `[T]`/`[X]`. For `x^{11} + γx³` on `μ_{32}` over `F_{97}` the only lists beyond noise are the zero codeword on the coset where
the pencil vanishes, agreement `gcd(a−b, N) = 8`, at the four zero-set values of `γ`; the cusp values give the noise level. The epitrochoid's
cusps are not list-creating; its passages through the origin are. "Lists are polygons" holds in the only form it was ever true: the
vanishing cosets. The prize is not proved.

## 33. The whole chain in the key-equation basis, and the one place it stops

**Three facts, each one line.** Agreement on `S` is the vanishing of the window `[t, t+g)` of `Λ_E^{rev}·ā`, the error locator times the
reversed syndrome (framework §262.1): the code is the kernel of `g` divided differences, and the only thing the field knows about the
domain is that `Λ_E` divides `Z^n − 1`. A bad `γ` is a set `S` whose two windows `u_S, w_S ∈ F^g` are parallel (§262.2); the whole prize is
"how many torsion secant planes of the rational normal curve does a line meet". And the locator of a periodic set is a polynomial in the
period (§262.3), so a periodic set pierces at level `n` iff its fold pierces the `ℓ` folded sub-pencils at level `n/ℓ` with one common `γ`.

**The signature move, once more.** Squaring the roots is `Λ_E(Z)Λ_E(−Z) = ±Λ_{E²}(Z²)`; in the key-equation basis it says the conditions
descend without loss, the periodic part of a set becoming a polynomial in `Z²` and the pair-free part a twist of the syndrome. The attacks
are the pencils supported on one frequency class, the eigenvectors of the shift `x ↦ −x`: for them all sub-pencils but one vanish, the
common-`γ` constraint is void, and after `log₂(n/N)` descents one equation on `μ_N` is left, whose exact solutions on the Boolean cube are the
`3^{N/2}/N` family. Fixed points of the symmetry on one side, free orbits counted by Burnside on the other: the MCA count and the list
count are the two terms of the same orbit count.

**Where it stops.** Everything with a pair-free part of size at least two is the twist, and (Twist) says it costs more conditions than it
frees. In characteristic zero this is Manin–Mumford for an explicit determinantal variety in `G_m^t` (Laurent: the exact solutions sit on
finitely many torsion cosets of subtori; the subtori cut by the shifts are the periodic families); at `p` it is the equidistribution of
`⟨ζ_n⟩` in `g − 1` conditions, below `√p`, which is open for generic `p` and false at the named primes. The three periods, `2`, odd `ℓ`,
and `p − 1` itself, are one descent: the smooth domain is the fold of `F_p^×` by its odd part. The chain is now one lemma long and the
lemma is the prize. The prize is not proved.

## 34. The balance theorem: what the polygon proves by itself

**One theorem, three sizes.** A weighted subset of the `q^K`-gon balances at the centre iff it is invariant under the rotation by `2π/q`
(framework §263, Theorem 1; the proof is the factorisation `Φ_{q^K}(Z) = Φ_q(Z^{n/q})` read coefficient by coefficient). For the `2^K`-gon:
iff centrally symmetric. For the `p`-gon: iff all weights equal. Everything the lane calls pair-free, dead fold, imbalance vector, "the odd
frequencies belong to the twist", is this theorem applied to a histogram: power sums are balances of the fold's multiplicities, records are
balances of subset-sum histograms, and depth at `2` is how far a histogram is from balanced.

**The other two classical facts.** The product of distances from a point to an inscribed regular `ℓ`-gon depends only on the point's `ℓ`-th
power, which is the descent; and the dual-code weight of a point is the product of its chords to the errors, which is the key equation.

**What geometry still owes.** (Twist) asks for the balance theorem of a *quadratic* histogram, the signed convolution of two chord-product
histograms, and asks for it only modulo `𝔭`. The linear case is Theorem 1, the quadratic case over `Z[ζ]` is open, and modulo `𝔭` the
balance has to be replaced by a count, which is the field half. The prize is not proved.

## 35. Transforms for lists: MacWilliams in agreement form, its Laplace form, the slice, and Padé with torsion poles

**Fourier for lists** `[P]`. For a word `f`, agreement size `s = k + g`, and the dual code `C^⊥ = {xR(x) : deg R < m}`: since `[f|_A ∈ C|_A] =
p^{−g}Σ_{u∈C^⊥∩𝔢_A}ψ(⟨f,u⟩)` and distinct codewords share no `s`-set,

    Σ_{c∈C} C(n − d(f,c), s) = p^{−g} Σ_{u∈C^⊥} ψ(⟨f,u⟩) · C(n − wt u, s − wt u).

The left side is the list weighted by binomials; the right side is the Fourier transform of `f` on the dual code, with the agreement
Krawtchouk kernel. The `u = 0` term is the random count `p^{−g}C(n,s)`; only dual shells of weight `k+1 ≤ w ≤ s` contribute, and these are the
almost-split polynomials `Λ_Z R` with `|Z| = n − w`, `deg R < w − k ≤ g`. Using only `|ψ| ≤ 1` (the shell sizes) is Delsarte's LP and reaches
Johnson; the prize is the alignment of the phases `ψ(⟨f, Λ_Z R⟩)` on the low shells, i.e. the polygon sums of §263 Theorem 5.

**Laplace for lists** `[P]`. With `κ_β(0) = 1 + (p−1)β`, `κ_β(≠0) = 1 − β`,

    Σ_{c∈C} β^{d(f,c)} = p^{−m} Σ_{deg R < m} Π_{x∈μ_n} ψ(f(x) x R(x)) κ_β(R(x)),

the coset weight enumerator as a one-body spin model over the dual RS code with local fields `f(x)`; `|Λ(f,δ)| ≤ β^{−t}·(this)` for every
`β ∈ (0,1]` (Chernoff). The exponential kernel factorises over positions, which the hard window does not; the fold acts on `R` by decimation.
Its zeros in `β` are the Lee–Yang zeros of §31.

**The slice for pencils** `[P]`. `Σ_γ N_s(f₁ + γf₂) = p^{1−g} Σ_{u ∈ C^⊥ ∩ f₂^⊥} ψ(⟨f₁,u⟩) C(n − wt u, s − wt u)`: the pencil's agreement count
is the restriction of the transform to the hyperplane orthogonal to the second word (Fourier slice theorem over `F_p`). The transform of the
decodable set `W_t = ∪_E V_E` is supported on the union of the dual secant spaces `V_E^⊥ = C^⊥ ∩ 𝔢_S`, so MCA is a restriction problem for a
union of `g`-planes.

**Padé with torsion poles** `[P]`. The Cauchy transform `S_f(Z) = Σ_{x∈μ_n} f(x)/(Z − x)` has Laurent coefficients the Fourier coefficients of
`f`; `f = c + e` with `e` on `E` gives `S_f − S_c = Ω_E/Λ_E`, `deg Ω_E < t`: the list is the set of Padé approximants of the window series whose
denominators are torsion, the torsion convergents of the continued fraction that Berlekamp–Massey computes.

Each transform is exact and each moves the whole difficulty into the same phase sums over polygon subsets. The prize is not proved.

## 36. The twist point carries γ on its sheet

**The move.** Fold the Laplace kernel once (framework §264.1): the phase folds exactly into the interleaved pairing of the two components,
the kernel is local on the fibre. Then sort pencils by how the shift acts. One-class pencils are shift eigenvectors: their bad `γ`'s are
antipodal orbits of maximal agreement sets, and a single unpaired point never creates a new `γ`. Mixed pencils, one word even and one odd,
have no periodic bad set at all, and their single twists are exact: `E = P ⊔ {x₀}` pierces at level `n` iff `P̄ ∪ {x₀²}` is a common agreement
set of the two folded words one fold down, individually, and `γ = ±√X₀ · A_q/B_q`. The unpaired point pays one rung and in exchange
carries `γ` on its sheet sign, so the common-`γ` constraint disappears: **MCA for a mixed pencil at level `n` is twice a list count at level
`n/2`.** For larger twists the same elimination (Graeffe on the twist, `A_U² − YB_U² = Λ_{Ū}`) shows every pierced set projects to a common
agreement set one fold down, with `u − 1` consistency conditions left over; (Twist) is the statement that those cut by `p^{1−u}`.

**Why it matters.** The answer point sits at an odd rung, where periodic sets cannot be maximal, so the extremal families are twists; the
theorem says the simplest of them are lists one level down, and the list challenge is the easier of the two grand challenges. The chain
now reads: MCA at `(n, g)` for mixed pencils ≤ 2 × lists at `(n/2, (g−1)/2)` for single twists, plus the consistency count. The prize is
not proved.

## 37. Kernels on pairs: the joint enumerator, the γ-map, and piercing as an equality in Cauchy–Schwarz

**Correction first.** §36 said a mixed pencil's single-twist MCA count is twice a list count one fold down. That is the count of pierced
sets up to a factor `q + 1`, not of bad `γ`'s: each common error set `Ē` at level `h` lifts in `2|Ē|` ways, one for each choice of the point
that stays on one sheet, and the `γ` of a lift is `±√X₀ · C̃₁(X₀)/C̃₂(X₀)`, a rational function of the chosen point. When the two folded
words are proportional the function is `±√X₀/λ`, the bad `γ`'s lie in a coset of `μ_h`, and the pencil realises exactly the linear floor `n`
and nothing more. So a large common list is necessary for a large MCA count and never sufficient; the `γ`'s must be separated by a rational
map on torsion points, and that map is now written down.

**The joint kernel.** The common agreement count of two words is the joint weight enumerator with the agreement kernel in the joint
support, or, read the other way, a list of lists: for each codeword near the first word, the agreement count of the second word restricted
to that agreement set. Its maximum is at proportional words, where the `γ`-map degenerates. The two needs of a mixed pencil pull apart.

**Reproducing kernels.** The code on a subset is a reproducing kernel space whose orthogonal polynomials end with the locator, `Φ_s = Λ_A`;
the twisted syndromes are the orthogonal-polynomial coefficients of the word in degrees `[k, s)`; and a pencil is pierced by `A` exactly when
the two words, projected onto the high-degree orthogonal polynomials of `A`, are parallel, an equality in Cauchy–Schwarz. Periodic sets have
sparse Verblunsky sequences, `α_j = 0` unless `j ≡ −1 mod ℓ`, so the Schur transform of a set makes its period a sparsity and its twist the
rest. The prize is not proved.

## 38. Duality: the descent is an adjunction, resonance is a short reciprocal vector, the random term is Poisson's zero term

Words are vectors, dual codewords are covectors, `γ` is a scalar. Restriction to an agreement set is dual to extension by zero, which is why
the piercing functionals are the dual codewords supported on the set; the fold pulls words back and pushes functionals forward, and the
pairing is natural, which is the exact descent; periodic sets are pullbacks and the twist is the failure to be one (framework §266.1).

The polygon lattice `L_ω` of §32 has reciprocal lattice `Z^N + Z·v_ω/p` with `v_ω` the moment-curve vector of the polygon. Poisson summation
on it against any box is exact and finite: the count is `|box|/p` plus one term per nonzero `a ∈ F_p`, a product of `N` Dirichlet kernels along
the coset `a·μ_N` in the additive circle. The free-layer count of §261 is this identity with the cube as the box, the cyclotomic unit is the
`a`-sum in Galois orbits, and the excess is the most concentrated coset, the shortest reciprocal vector. So resonance is a short dual vector,
a resonant prime is a layered lattice, and the random term of the field half is Poisson's zero term. What is open is the higher layers,
where the box is the image of the cube under the subset-sum map and the Dirichlet kernels become Boolean exponential sums; the
non-concentration of every coset of `μ_N` below the Weil scale, the subgroups-in-short-intervals problem, is the field half in its oldest
form. The prize is not proved.

## 39. Two relation lattices of the polygon: the vertices add, the chords multiply, and a named prime is a short vector in both

**The evaluation form of the Boolean sums** `[P]`. Every window functional is a combination of evaluations of the locator at a few points,
and on the sheet cube `Λ_{T_s}(y) = Π_v (y − s_v x_v) = Λ_V(y) · Π_{v : s_v = −1} r_v(y)` with the chord ratios `r_v(y) = (y + x_v)/(y − x_v)`. So a
Boolean exponential sum of a single evaluation is a **subset-product sum** `Σ_{S⊂V} ψ(c · Π_{v∈S} r_v)`: the field half is the equidistribution
of subset products of chord ratios in `F_p^×`, a sum-product statement, which is where the lane's "affine group at `p`" came from. The
cancellation needed is that the `2^N` subset products do not pile up, i.e. that the chords are multiplicatively independent modulo `𝔭`.

**The multiplicative lattice** `[D]`. Beside the additive relation lattice `L_ω = {c : Σ c_a ζ^a ≡ 0 mod 𝔭}` of §32 (index `p`, reciprocal
generated by the moment-curve vector, §38) there is the multiplicative one, `L^×_ω = {c : Π_a (1 − ζ^a)^{c_a} ≡ 1 mod 𝔭}` (index dividing
`p − 1`), the relations among the chords. Over `Z` both are classical: the additive relations are Lam–Leung's pairs, the ideal `(x^{N/2}+1)`;
the multiplicative relations among cyclotomic units are the norm and distribution relations (Bass, Ennola), and the chord `2 = 1 − (−1)` to the
antipode generates the subgroup `⟨2⟩` whose equidistribution is open item (3). A **named prime** `p = Φ_n(x)` with small `x` has a vertex of small
height, hence chords of small height, hence short vectors in both lattices at once: the radix block of §260 is the orbit of the small vertex,
and resonance (§38) is its concentration. The field half of (Twist), in this form: *modulo `𝔭` the two relation lattices of the polygon have
no short vectors beyond their characteristic-zero sublattices, below the Weil scale.* The Gauss sum is the transform between the two
lattices (additive characters of the vertices against multiplicative characters of their logarithms), and Stickelberger is its exact
factorisation; this is why layer 2 sits exactly at the Weil scale and why item (5), the `2^k`-order Gauss-sum phases, is the same question
one lattice over. The prize is not proved.

## 40. The kernel trick on the polygon: ghost against Witt, the universal basis, and which hyperplane one can reach

**Two feature maps, one logarithm apart** `[P]`. Ghost: `x ↦ ν(x) = (x^r)_r`, the moment curve; a set becomes the vector sum `Σ_{x∈E} ν(x)
= (p_r(E))_r`, the DFT of its indicator, so the **set is linear** and the piercing condition is polynomial (Newton: `e_j` is a polynomial of
degree `j` in `p_1..p_j`). Witt: `x ↦ [x] = 1 − xZ`, the Teichmüller lift; a set becomes the product `Λ_E^{rev}`, so the **condition is linear**
(a hyperplane of codimension `g` for each `γ`) and the set is a product. The two are exchanged by `exp`/`log` with the Newton denominators,
and `v_ℓ(j!) = (j − s_ℓ(j))/(ℓ − 1)` (Legendre) is where every prime's digits come from: **the prime `ℓ` sees its first digit at layer `j = ℓ`.**
At `2` the first digit is at layer 2, the Gauss-sum layer; at the prize's `p` no layer `j ≤ t < p` has a `p`-adic digit, so modulo `𝔭` the
records are Newton polynomials with unit coefficients in the DFT of the set and the field half is a characteristic-zero polynomial system
read modulo `𝔭`, with the idempotent constraint `1̂_E ∗ 1̂_E = 1̂_E` as the only trace of the Boolean cube.

**The universal basis** `[P]`. The binomial (Mahler) basis `C(x, m)` is integral at every prime at once; its coefficients are finite
differences. At `2` it is the Pascal transform of the subset-sum histogram (`e_j(T) = Σ_r π^r Σ_m A_j(m)C(m,r)`, harness o026sk), and it is the
same expansion at every `ℓ` with `π_ℓ = ζ_ℓ − 1`. The sheet cube is the inverse of squaring, and in its Walsh basis the `j`-th record is the
homogeneous degree-`j` part, `e_j(T_s) = e_j(s ⊙ x)`, so the orphan locus at layer `j` is a hyperplane in the degree-`j` Walsh features whose
normal is the rank-one tensor `x_I = Π_{v∈I}x_v`.

**The kernel** `[P]`/`[D]`. The feature map `E ↦ (s_λ(E))_λ` (all Schur functions) has Gram kernel the Cauchy kernel
`K(E,E') = Π_{x∈E,y∈E'}(1 − xy)^{−1} = exp(Σ_r p_r(E)p_r(E')/r)`, the reproducing kernel of the Hall inner product; the records `e_j = s_{1^j}` are
features, so a pencil's piercing at fixed `γ` is a hyperplane in Schur space. On torsion configurations the kernel is a product of inverse
chords: `2`-adically `exp` of the tree mass between `E` and `E'^{−1}`, at `p` a unit with poles exactly on the collisions `E ∩ E'^{−1} ≠ ∅`, the
collision count of §258. **The hyperplane one can reach** is the list problem (fixed `γ`); the MCA condition is quadratic in the locator, and
its quadratic features under the sheet involution `Λ = A(Y) + ZB(Y)` are three: `A² − YB² = Λ_{E²}` (fold-invariant, linear in the folded
locator, seen by the descent), `A² + YB²` and `AB` (the twist). Periodic sets have only the first; a single-twist set has all three
proportional to `Λ_{P̄}²` with coefficients `(X₀ − Y), (X₀ + Y), −x₀`, which is §264's theorem in feature language. A hyperplane for MCA lives
in the symmetric square of the sheet representation, dimension about `t²/2`, and the price of linearity is counting torsion points on a
Veronese image, which is the same count. The prize is not proved.

## 41. MCA lives a fold and one point above correlated agreement

For every pencil, a bad `γ` whose witness has exactly one unpaired point is, one rung down, a periodic agreement set of the same point of
the line, together with one link equation `x₀·P_{γ,q} = Q_{γ,q}` tying the unpaired point to the leading window coefficients of the two folded
sub-pencils (framework §267). Two regimes: if the periodic set was already a bad witness, the link fixes the point and the `γ` is not new;
if the periodic set was jointly good, a correlated agreement of the folded components, the link fixes `γ` from the point, and each such set
yields `2(q+1)` bad `γ`'s. So MCA at `(n, g)` with single twists is MCA at `(n, g−1)` on periodic sets plus `2(q+1)` times the interleaved list of
the folded components at `(n/2, (g−1)/2)`: a fold, plus one point, above correlated agreement. The two grand challenges meet here: the
second term is a list count, and the first is the same statement one rung lower. Not covered: twists of two or more points. The prize is
not proved.

## 42. The odd window is the square root of the even window

Every pierced set of every pencil is now described (framework §268): pair up its unpaired points, and the periodic set so obtained is an
agreement set of the same line point `u` rungs down; on the window the even and odd folded sub-pencil points are then recurrent with
characteristic roots the folded twist points `X_i`, and the `u` remaining conditions say that the odd window is the square root of the even
window, each `X_i`-component multiplied by the sheet `x_i` that was chosen. Single twists have no further condition; a twist of `u` points
costs `u − 1` link determinants, for a mixed pencil and two points the single equation `α₁β₂x₀ = β₁α₂x₁` on the eigen-coefficients of the two
folded words, which proportional words can never satisfy. So the twist is priced: `p^{1−u}` per lift, unless a link determinant vanishes
identically over `Z[ζ]`, and (Twist) is the statement that it does not beyond the periodic families. The metric route (Gram matrices,
Johnson, semidefinite refinements) is dead at the answer point, where the pairwise constraint is vacuous; the earlier SDP suggestion is
withdrawn. The prize is not proved.

## 43. The dichotomy: nearly periodic witnesses are lists down the tower, pair-free witnesses are the random term

Read §268 through error values and it becomes obvious: agreeing off a set is agreeing off its periodic closure plus the error vanishing on
the mirror sheets, and the "square root of the even window" is that vanishing written in window coefficients. In the jointly-good regime
the mirror condition gives `γ = −Ω₁(1/y)/Ω₂(1/y)`, the ratio of the two evaluator polynomials at the inverse of the mirror point: every bad `γ`
generated by a correlated agreement is a value of that ratio on the error set, at most one per error point, and the `γ`-map of §37 was this
ratio all along. Then the dichotomy (framework §269.4): a witness whose twist is at most its rung has a closure that is either a periodic bad
witness, which descends, or jointly good, which gives `γ` as an evaluator ratio; a witness whose twist exceeds its rung is pair-free and does
not descend. So every bad `γ` is an evaluator ratio on a jointly-good periodic set of the descended pencil at some level of the tower, or
it is carried by a pair-free witness. The first kind is counted by interleaved lists down the tower times the error-set size: the
structured half of MCA is the list challenge, with polynomial factors. The second kind is the bulk of all sets at the answer point, twist
about `n/2` against rung `n/128`, and its count is the random term; that is (Twist), untouched, and it is what the count law and the pair-free
regime of §§27–30 are about. The prize is not proved.

## 44. Calculus on the polygon: what ln, e, d/dx, ∮ and lim become, and where they are indeterminate

**ln.** The logarithm is the ghost map: `log Λ_E^{rev} = −Σ_r p_r(E)Z^r/r`, products of chords become the DFT of the indicator, sets become
linear (§40). Two-adically the logarithm *kills torsion*: `log ζ = 0` for every polygon vertex, so under `ln` the whole polygon collapses to the
point `1` and the identity `π − π²/2 + π³/3 − … = 0` for `π = ζ − 1` is Euler's formula at 2. The information is not in `ln x` but in the
digits of `x − 1`, which is why the Witt coordinates and not the ghosts carry the 2-adic structure. At `p` the polygon is prime to `p`, `ln` is
injective on it (Teichmüller), and the ghosts are the right coordinates: the choice of coordinates is the choice of place.

**e.** The exponential series does not converge at `2` below the threshold `v > 1` (`4 = π²`), so `e` is replaced by the binomial series
`(1 + π)^x = Σ C(x,m)π^m`, the Mahler basis of §40; "`e → 2`" means "`exp` → binomial, digits → binomial coefficients, carries → Kummer". The
Dwork exponential `exp(π_D(x − x^p))` with `π_D = −2` converges only because `x − x^p` cancels the first digit; at `x = 1` it is `−1`, the
additive character of `F_2`.

**d/dx.** `Λ_E'(x)` is the product of chords from `x` to the rest of `E`: Forney's error values, the Szegő quadrature weights `1/Λ_S'(x)` of the
agreement set (`Σ_{x∈S}P(x)/Λ_S'(x) = [X^{s−1}]P`, exact for `deg P < s`), the dual-code multipliers. The invariant differential `dZ/Z` has
`∮ Λ_E'/Λ_E · dZ/2πi = |E|`: the argument principle counts the set, and two-adically the argument principle *is* the Newton polygon, the number
of zeros in a disc being a slope length, which is the lane's "depth = zero count by radius" (§200). On a pair, the odd component is a
difference quotient over the chord `2x`, `e_P(X) = (e(x) − e(−x))/2x`, a 2-adic derivative to one turn; the twist link `e(−x) = 0` then reads
`e(x) = 2x·e_P(X)`: the error at an unpaired point is the antipodal chord times a derivative.

**∮.** Sums over the polygon are contour integrals: `Σ_{x∈μ_n}g(x) = n·Σ_{j≡0 (n)}g_j` is Cauchy's theorem aliased modulo `n`, the dual-code
functionals are residues of `f(z)z^i dz/Λ_S(z)` at the points of `S`, and the key equation is the residue theorem (the sum of residues at `S`
equals minus the residue at infinity, the window coefficient). At `p` the average over the polygon is a Shnirelman integral, since the
polygon is prime to `p`: the fold at `p` is analytic, Cauchy applies, and that is why pullback is tame there. At `2` the average over `μ_2` is
not an integral but a Frobenius: the fold is a digit operation, which is why the digit mechanism lives at `2` only. Evens fold, odds
integrate, and the prime decides which is which.

**lim, and the indeterminate forms.** Merging two points of a set turns a divided difference into a derivative (Hermite): the quadrature
weight `1/Λ'` blows up and L'Hôpital replaces it; for torsion sets no two points merge, but antipodal points are *2-adically* nearly confluent,
one turn apart, which is the half-turn lemma. The evaluator ratio `γ = −Ω₁(1/y)/Ω₂(1/y)` of §43 is `0/0` exactly at the points where both
words agree, and L'Hôpital gives the ratio of derivatives there, the next-order error. The one genuine discontinuity is the merge of a
twist point with the mirror of another: the pair-free family does not tend to a pair-free limit, it jumps into the periodic stratum where
`u` link conditions disappear at once. In intersection-theoretic words the incidence correspondence `{(E, γ) : E pierces}` meets the
periodic strata improperly: **the periodic families are the excess components, computed by the descent (lists down the tower, §43), and the
pair-free witnesses are the proper intersection, whose expected count is the random term.** (Twist) is "the proper part obeys Bézout",
and the reason it is open is that Bézout does not count torsion points. The prize is not proved.

## 45. Torsion in the digits world

**Angles are finite binary strings.** A vertex `ζ^a` of the `2^K`-gon is the angle `a/2^K`, a `K`-bit string; torsion means the string is finite
(a dyadic rational), and the whole tower `μ_{2^∞}` is the Prüfer group `Q₂/Z₂`, the finite binary fractions. The group law is binary addition
of angles, and Kummer says the carries are the turns: `v₂(C(a+b, a))` is the number of carries when adding `a` and `b`. The fold `a ↦ 2a`
deletes the top bit, the sheet sign *is* the top bit, a coset of `μ_{2^j}` is "low `K − j` bits fixed, top `j` bits free", a subtree of the trie,
and a twist point is a leaf whose sibling (top bit flipped) is missing. A compatible choice of square roots at every level, a sheet choice all
the way up the tower, is a 2-adic integer: the inverse limit of the fold tower is the Tate module `Z₂(1)`, an infinite digit string, and the
sheet cube at one level is one more digit.

**In the uniformizer, a vertex is a row of Pascal mod 2.** With `π = ζ − 1`, `ζ^a = (1 + π)^a = Σ_m C(a,m)π^m`; by Lucas the odd coefficients
are the `m` whose bits lie inside the bits of `a`, so to the first turn the digits of `ζ^a` are the row `a` of the Sierpiński gasket, `2^{s₂(a)}`
ones, and the even coefficients are carried to higher turns. `−1 = (1+π)^h = 1 + π^h + …`: the antipode is "one plus one turn", Euler's formula
at 2, and the chord `2 = 1 − (−1)` is the turn itself. The 2-adic distance between vertices is read off the trailing zeros of the angle
difference, which is the ultrametric trie of §33.

**At `p`, torsion is a single Witt digit.** The Teichmüller lift of `x ∈ μ_{p−1}` is the Witt vector `(x, 0, 0, …)`: odd-order torsion, unramified,
is one digit and nothing else. The Witt carry of adding two Teichmüller digits is the polynomial `(x^p + y^p − (x+y)^p)/p`; at `p = 2` it is
`xy`, the AND gate, so `W(F₂) = Z₂` with binary addition. Two-power torsion at 2 is the ramified kind, a Pascal row in the uniformizer, and
odd torsion at 2 (the odd cycles) is the unramified kind, one Witt digit in `W(F_{2^f})`: evens are rows, odds are digits, and the prime says
which is which.

**Records in digits.** `e_j(T) = Σ_m A_j(m)(1+π)^m = Σ_r π^r Σ_m A_j(m)C(m,r)`: the digits of a record are the binomial moments of its subset-sum
histogram with carries, the depth is the first odd moment after the carries, a vanishing record is a histogram balanced in the sense of §34,
and a union of disjoint sets has records given by the convolution of the two records, the product of locators, which is Witt addition in the
big Witt ring with no carries in the `e`-coordinates and all the carries in the passage to the ghosts. The prize is not proved.

## 46. Induction between 2 and p: the duplication formula is Graeffe for Gauss sums, and the Jacobi sums are the digits of p in the polygon's ring

**Two things that do not induct.** The product formula (§245: chord mass = depth + Σ log p over the orphan primes) bounds, for one
configuration, the total of all its bad primes; summed over configurations it gives `C(n,t)·O(n log n)/log p` at a single `p`, useless
against `C(n,t)/p^{g−1}`. And there is no Frobenius on the polygon at `p`: the fold is a Shnirelman integral there (§44), not a digit map.
So no induction carries a digit statement at `2` to `p` directly.

**The induction that exists.** Davenport–Hasse duplication, for a character `χ` of `F_p^×` and the quadratic character `ρ`:

    g(χ) g(χρ) = χ̄(4) g(ρ) g(χ²),        equivalently      g(χ)² = J(χ,χ) g(χ²),   J(χ,χ) = χ̄(4) J(χ,ρ).

This is the signature move for Gauss sums: `χ` and `χρ` are the two sheets over `χ²`, the fold is `χ ↦ χ²`, the quadratic Gauss sum
`g(ρ) = √(±p)` is the half turn at `p` (Gauss's sign, the step `k = 1` of §32), and the twist factor `χ̄(4) = χ̄(2)²` is the antipodal chord `2`
evaluated by the character, which is where the subgroup `⟨2⟩` of open item (3) enters the tower explicitly. The phases `J(χ_{2^k}, χ_{2^k})` lie in
`Z[ζ_{2^k}]`, the polygon's own ring, have absolute value `√p`, and generate the primes above `p` there with Stickelberger exponents given by
`p`-adic digit sums: **the Jacobi sums of 2-power order are the digits of `p` written in the polygon's ring**, `p = JJ̄` at `k = 2` (`p = a² + b²`,
`J = a + bi`), Matthews' quartic sign at the next step, and the general step is item (5). Their `π`-adic digits at `2` (Pascal rows, §45) are
how the ramified place reads the prime; a named prime `p = Φ_{2^k}(x)` has `J ~ x + ζ_{2^k}` up to a unit, one digit, which is the resonance of
§§38–39 seen from inside `Q(ζ_p)`.

**What it carries.** Layer 2 of the lane is a Gauss sum (§260), so the layer-2 orphan counts down the fold tower obey the duplication
recursion with the phases `J(χ,χ)`: at layer 2 the induction between 2 and `p` is the classical theory, exact, and the Weil scale `√p` is
`g(ρ)`. The records' own identity `Σ(−1)^i|e_i|² = ±ω̄ e_{n/2}(T²)` (§258) has the same shape, square at level `n` equals a phase times the fold,
with a torsion phase in place of a Jacobi sum. What is missing is the duplication formula for the layer-`j` Boolean sums with `j ≥ 3`, whose
phases would be higher Jacobi-type sums, and the Stickelberger for them, the digit-sum formula for their `p`-adic valuation, which is the
Newton-above-Hodge statement of §§38, 40. That formula is the first new theorem to aim for, and it is of the same kind as Stickelberger,
not of the kind of Weil. The prize is not proved.

## 47. Weil kernel times cyclotomic unit: why the low layers are random at every prime

Expand the character of a record in characters of its odd power sums (framework §270): every Boolean layer is a complete exponential sum in
`⌈j/2⌉` variables, a Weil kernel of size `p^{⌈j/2⌉/2}`, applied to the free layer twisted by an odd polynomial, `Π_v 2cos(2πQ(x_v)/p)`. Layer 2
is the quadratic Gauss transform of the free layer, layer 3 the cubic one with the twist `x_v(μ + λv/3)`, the affine group in person. The
twisted free layers do not depend on the sheets, because `Q` is odd and cosine is even, and they are cyclotomic units of `Q(ζ_p)`, of size
`2^{o(N)}` whenever the twist equidistributes and near `2^N` only when it concentrates. So the field half at a fixed low layer is "polynomial
loss from the kernel against exponential gain from the unit", and it is a theorem at every prime once sparse odd polynomials
equidistribute on the polygon (a Bourgain-type input whose exact hypotheses are not checked here). What it does not reach is the middle
layers of a dense pencil, where the kernel has `N` variables and the Weil loss is `p^{N/2}`: the pair-free regime again. The structured attacks
are sparse pencils, so their field half is the low-layer case. The prize is not proved.

## 48. Two more dictionaries: 2 and p as waves, and the polygon as a double strand

**Waves** `[D]`, with the exact parts marked. The polygon is the overtone series of its fundamental: the 2-power tower is the octaves, the odd
part of `p − 1` is the pitch classes (a harmonic `k = 2^a·m` has pitch class `m`), a Fermat prime is a pure octave chord, and "digits are
octaves" is literal. The chord product `Π(1 + xZ)` on the unit circle is a wave whose Fourier coefficients are the records (§127), and depth
at 2 is the number of octaves a record survives. At `p` the exact statement is this: **a Boolean layer sum is the characteristic function of
a random walk on the additive circle whose steps are torsion points**, `Π_v 2cos(2πλx_v/p) = E[e(λ·(Σ s_vx_v)/p)]`, the orphan count is the return
probability `P[walk ≡ 0 mod p] = (1/p)Σ_λ(char. function)`, Fourier inversion, and the field half at the free layer is the local limit theorem
for that walk, with the Weil scale as its Berry–Esseen error. A named prime is a polygon whose vertices form a radix, so the signed sums
fill an interval and the characteristic function is a Dirichlet kernel concentrated at `λ ≈ 0`: resonance is commensurate steps. The Gauss
sum is the minimal-uncertainty wave packet between the additive and multiplicative circles (`|g| = √p` is Heisenberg with equality), which
is why `√p` is the scale at which the two circles can be heard together.

**The double strand** `[D]`. Sheets are strands, antipodal pairs are base pairs, the fold `x ↦ x²` forgets the strand, the sheet cube is the
ensemble of strand assignments, a twist point is an unpaired base, a twist is a loop and the periodic part is the stem. RNA folding
thermodynamics is then the right intuition for (Twist): stems gain, loops cost, and §268 prices a loop of `u` unpaired bases at `p^{1−u}`, a
loop penalty linear in `u` with coefficient `log p`. The Laplace kernel of §35 is McCaskill's partition function, and **melting is the Elias
radius**: entropy of configurations `C(n,t)` against energy `(g−1)log p` balance exactly where the random term is `1`, so below Elias the
structured (double-stranded) phase is the only one, above it everything melts; the answer point `0.492` sits inside the frozen phase, below
Elias `0.496`, where only the periodic stems carry lists. Chargaff's first rule (exact pairing across strands) is Lam–Leung's balance, his
second (statistical balance along one strand) is the law of large numbers, the random term. Epistasis of order `j` is Walsh degree `j`: the
`j`-th record is a fitness landscape with pure `j`-th order interactions, and an orphan locus is a neutral network. White's formula
`Lk = Tw + Wr`, linking conserved while twist and writhe trade, is the shape of the lane's turn conservation (§§226, 232: depth is a
conserved integer part plus digits and accidents that redistribute); whether the certificate is literally a linking number of the
configuration's ribbon on the circle is a question, not a result. The one piece of this dictionary with a method behind it: the fold is a
decimation step of real-space renormalisation (§264.1 is the transfer matrix along the tower), the structured families are its fixed
points, periodic directions are relevant and twists irrelevant, and (Twist) says the irrelevant directions decay at rate `p^{−1}` per point.
The prize is not proved.

## 49. The renormalisation step: an unpaired point is a zero of an error function on one sheet

Close a pierced set under the antipode and the closure is a periodic witness one rung down for every unpaired point; the set itself is the
closure minus the mirror points, and it pierces exactly when the error function of the closure vanishes at those mirrors (framework §271).
So the twist census of a pencil is the census of single-sheet zeros of the error functions of its periodic witnesses, one equation per
unpaired point, "the ratio of the two folded evaluators at the inverse point is a square root of the point", `Ω_o(1/Y) = y·Ω_e(1/Y)`. At a
generic prime a torsion point satisfies that with probability `2/p`, the support has at most `t ≪ p` points, so a random periodic witness
has no twists at all: periodic directions are relevant, unpaired points are irrelevant and decay at `1/p` each. The fixed points cannot be
coherent sheet choices on cosets, since a square root on a coset is not a rational function of bounded degree; they are the incoherent
patterns, the sheet cube. (Twist) in this form: evaluators vanish, or their ratio repeats, on torsion only for structural reasons. The prize
is not proved.

## 50. Shapes at the three places: the circle is an ellipse at ∞ and at 2 and a hyperbola at p

**The circle.** `x² + y² = 1` with `x = (ζ + ζ^{−1})/2`, `y = (ζ − ζ^{−1})/2i`. Over `R` it is compact, an ellipse, angles are arguments. Over
`F_p` with `4 | p − 1` (the prize's case) `−1 = i²`, the conic factors as `(x + iy)(x − iy) = 1`, a **hyperbola**, the split torus `F_p^×` with
`p − 1` points, and the angle is a discrete logarithm: trigonometry at `p` is hyperbolic, `2cos θ = u + 1/u` with `u ∈ F_p^×`. Over `Q₂`, `−1` is
not a square and `Q₂(i)` is ramified, so the norm-one torus is anisotropic, compact, an **ellipse** again, and the polygon sits in a disc of
radius one turn around `1`: angles at 2 are valuations of chords, depths in the tree. The Chebyshev identities `T_m(cos θ) = cos mθ` are
algebraic and hold at every place; what changes is the meaning of `θ`: argument, discrete log, tree depth. Mod `π` itself (the residue field
`F₂`) every vertex is `1`: the polygon is a fat point, a jet `F₂[ε]/ε^h`, and all shapes are tangent to each other; the geometry mod 2 is the
geometry of a formal neighbourhood, which is why digits are the only coordinates there.

**Parabola.** `y = x²` is the fold. The tower is the iterated parabola, the Chebyshev map `c ↦ c² − 2` is the parabola in the real coordinate,
and the quadratic Gauss sum `Σψ(ax²)` of absolute value `√p` is the parabola's exponential sum: the Weil scale is the parabola at `p`. A
parabola has `p` points over `F_p`, no more and no less, which is the fold being `2`-to-`1` on `p − 1` points plus the fixed point `0`.

**Hyperbola.** `xy = 1` is the pairing `x ↔ 1/x`, complex conjugation on the circle, the sheet involution of the real form; the Chebyshev line
`c = x + 1/x` is its quotient. Pell's conic `a² − 2b² = 1` is the octagon's real subfield: its integer points are the units `(1 + √2)^k`, the
cyclotomic units of `Q(ζ₈)^+`, and the lane's Pell coordinates are coordinates on this hyperbola; at `p ≡ ±1 mod 8` it splits into two lines.

**Lines.** A pencil is a line in syndrome space, with `p` points at `p` and a disc at 2; bad `γ`'s are its meetings with the torsion secant
planes (§262). A line through the origin in direction `f₂` is the attack with the largest Laplace-sum (§35). Over `F_p` a line and a hyperbola
meet in at most two points, which is the statement that a two-term pencil has at most two zeros on a coset, the vanishing-coset lists of §32.

**Triangles.** Three-term relations are Ptolemy's, the Plücker relation among `2 × 2` minors, the exchange law of pierced sets (§263). Two-adically
every triangle is isosceles with the two long sides equal, the ultrametric triangle, which is the sibling structure of the tree: the two
points of a pair are closer to each other than to anything else. A balanced triangle, centroid at the centre, needs `1 + ω + ω² = 0`, a cube
root of unity: it exists mod `p` exactly when `3 | p − 1` (Goldilocks has it) and never in a 2-power polygon, by §263 Theorem 1. The
equilateral triangle is the first shape that 2 forbids and odd `p` allows.

**Polygons and loops.** Regular `m`-gons are the subgroups `μ_m ⊂ F_p^×`, one for each `m | p − 1`; the 2-power ones are the prize's domains,
the odd ones the pitch classes of §48, `F_p^×` itself the `(p−1)`-gon. A closed polygonal path is a vanishing sum: by Lam–Leung it closes by
backtracking only in the 2-power polygon and by regular `q`-gons when `q | n`. Loops in the group are the two cycles of §32.

**Angles.** Three notions, one at each place: the argument at `∞`, the valuation of the chord at `2` (an angle is a depth, `2^{v₂(a)+1−K}`
turns, §33), the discrete logarithm at `p`. The Gauss sum is the exponential-of-logarithm transform between the last two readings on the
same field, which is why it has absolute value `√p`: it is the change of angle from hyperbolic to circular, paid at the geometric mean of
the two periods `p` and `p − 1`. The prize is not proved.

## 51. Two trees, and the Iwasawa dictionary: content is μ, J is λ, the fold is the norm, Ferrero–Washington is the model theorem

**Why the shapes do not give one geometric proof.** The polygon is anisotropic at `∞` and at `2` and split at `p` (§50). At the anisotropic
places there is compactness and an argument principle: zeros are counted by radius, which is the Newton polygon, which is the 2-adic
method. At the split place there is none, and the count is a value-distribution problem. Over `C` the exact half *is* geometric: the
pierced 2-torsion points of `G_m^N` on the determinantal variety lie on finitely many torsion cosets (Laurent), with effective bounds for
hypersurfaces (Aliev–Smyth), doubly exponential in `N` and so not usable at the prize's size but of the right kind. Over `F_p` the accidents
are torsion points `P` with `𝔭 | f(P) ≠ 0` for the lifted minor `f`, and no cohomology sees a 0-dimensional set.

**All p-adics are ultrametric, so there are two trees.** The 2-adic tree is on the *domain*: the polygon is ramified at 2 and its vertices
are leaves of a binary trie (§33). The `p`-adic tree is on the *values*: the polygon is unramified at `p`, its vertices are all at distance
one from each other at the root, but the window determinants, syndromes and records are elements of `Z_p` with `p`-adic digits, and
"pierced mod `𝔭`" means value-depth at least one. The field half is a statement about the value tree: how often does the window minor
have `p`-adic depth `≥ 1` over the `2^N` sheet patterns. Stickelberger is the one known formula that computes value-depths from domain
digits: the `p`-adic valuation of a Gauss sum is a digit sum of the index of its character. An analogue for the Boolean sums of the higher
layers, value-depths from the domain's binary digits, is the theorem that would close the field half, and §§46–47 say what its first
instance beyond the Gauss-sum layer must look like.

**Zeta functions, three readings.** The Hasse–Weil zeta of the orphan set is `(1 − T)^{−#}` because every torsion point is `F_p`-rational:
nothing. The Ihara zeta of the polygon's Cayley graph on the additive circle has as primes the primitive closed walks, the minimal Boolean
relations `c(ω) ≡ 0 mod p`, the short vectors of `L_ω` (§38), and the Riemann hypothesis for it, the Ramanujan property, is the
equidistribution of §32; the spectral bounds for Ramanujan graphs come from Deligne, so it is Weil again. The reading that computes is the
**Iwasawa dictionary** `[P]` for the identifications marked:

- The fold tower `μ_{2^∞}` is the cyclotomic `Z_2`-extension; `π = ζ − 1` is Iwasawa's variable `T`; a record `e_j(T)` as a function of the level is
  an element of `Z_2[[T]]`, its `π`-adic expansion (§45) being its Mahler/Iwasawa series.
- **Weierstrass preparation is the turn recursion** `[P]`: `F = 2^μ P(T) U(T)` with `P` distinguished of degree `λ`, and at level `K`, `v(F(π)) = hμ + λ`
  in `π`-units (`v(π − α_i) = v(π)` for the `λ` roots once the level is large). The lane's `v = h·r + J_r` of harness o026sk, content `r` and order
  `J_r`, is exactly `(μ, λ)`. The retracted ceiling "content `≤ 2`" was the statement `μ ≤ 2`; content three at 256 says the extremal sections are
  not one fixed Iwasawa element but change with the level, which is why their depth has slope `(k−1)/2` rather than a constant `μ`.
- The Graeffe identity `E_T(X)E_T(−X) = E_{T²}(X²)` is norm compatibility down the tower, so a periodic configuration's locators form a
  norm-compatible system, an Euler-system-shaped object, and the chords are the cyclotomic units, the Euler system of the tower.
- The Kubota–Leopoldt `ζ_2` interpolates `ζ(1 − k) = −B_k/k` along this tower, and the Bernoulli numbers are the chord power sums of the
  polygon (`Σ_{a=1}^{n−1} csc²(πa/n) = (n² − 1)/3` is `B_2`): the "2-adic Basel part" of §258 is a Bernoulli denominator, von Staudt's `2`.
- **Ferrero–Washington is the model theorem**: `μ = 0` for the Iwasawa series of abelian `p`-adic `L`-functions, i.e. the series is not divisible
  by `p`, proved by the equidistribution of `p`-adic digits (Ferrero–Washington) or algebraically by the independence of rational functions
  under the Γ-transform (Sinnott). It is a "digits are not all divisible" theorem of exactly the shape the field half needs, and §230's
  pointer to it is now a dictionary entry rather than a hope: the quantity whose `μ` must vanish is the Iwasawa series of the window minor
  of a pair-free witness along the tower.

The prize is not proved.

## 52. The torsion tour: twelve properties and what each one connects

1. **Finite order.** `μ_n = {x : x^n = 1}` is cyclic; `μ_∞ ≅ Q/Z` is "rational angles", and its 2-part is the Prüfer group `Q₂/Z₂` of finite binary
   strings (§45). Connects: the smooth domain is the `2^K`-torsion of `F_p^×`, and `exp(2πi·Q) = torsion` is the bridge from angles to algebra.
2. **Minimal polynomial.** `Z^n − 1 = Π_{d|n}Φ_d`, `Φ_{2^K} = Z^{2^{K−1}} + 1`. Connects: the locator of a set divides `Z^n − 1`, which is the whole content
   of the prize beyond unique decoding (§262); the tower of halvings is the factorisation.
3. **Galois.** `Gal(Q(ζ_n)/Q) = (Z/n)^×` acting by `ζ ↦ ζ^u`; `Tr(ζ_n) = μ(n)`, the Möbius function (a Ramanujan sum); `N(1 − ζ_n) = p` for `n = p^k`
   and `1` otherwise, so the chord `1 − ζ_{2^K}` has norm `2` (the uniformizer) and every chord ratio is a unit. Connects: Kronecker–Weber says
   every abelian extension is cyclotomic, so every abelian symmetry anywhere in the chain is generated by torsion; the Galois orbits of a
   configuration are the "free points are Galois-equivariant" of §134.
4. **Height zero.** Kronecker: an algebraic integer whose conjugates all lie on the unit circle is a root of unity; Mahler measure `1`
   characterises cyclotomic polynomials; Lehmer's problem is the gap above. Connects: torsion is exactly the set of points of height `0`,
   which is why Manin–Mumford-type theorems single it out, and why the twisted free layers of §47 have `log` of mean `0`.
5. **Vanishing sums.** Lam–Leung (lengths in the semigroup of the prime divisors), Mann, Conway–Jones; for `n = 2^K` only antipodal pairs.
   Connects: §263's balance theorem, the pair-free notion, the `2`-adic content as distance to the ideal `(x^{N/2}+1)`, and check A of §272.
6. **Characters and minors.** The DFT of `Z/n` is built from torsion, `Σ_{x∈μ_n}x^j = n[n | j]`. Chebotarev (Tao): for *prime* `n` every minor
   of the DFT matrix is nonzero, the uncertainty principle `|supp f| + |supp f̂| ≥ n + 1`. For composite `n`, in particular `2^K`, minors vanish,
   and the vanishing minors are exactly the torsion cosets. Connects: **the prize is hard on smooth domains precisely because smooth means
   composite means vanishing DFT minors means periodic structured lists**; on a prime-length domain Chebotarev forbids them, but there is no FFT.
7. **Places.** `Q(ζ_n)` is totally ramified at the primes dividing `n` and unramified elsewhere; `p` splits completely iff `p ≡ 1 mod n`, and
   then Frobenius `ζ ↦ ζ^p` is trivial on the torsion. Connects: the prize fields are the degree-one primes of the polygon's ring; the
   torsion is a tree at `2` and flat at `p` (§§33, 51); the two trees of §51.
8. **Teichmüller and Kummer.** At `p ∤ n` the torsion lifts canonically to `Z_p` as one Witt digit (§45); Kummer theory says `F(a^{1/2})/F` has
   group `μ_2`, so a sheet sign is a Kummer character and the fold tower is a Kummer `2`-tower. Connects: the sheet cube is the Kummer group
   of the base, rational at `p` (all square roots exist, `2n | p − 1`) and ramified at `2`.
9. **Tate module and cyclotomic character.** `lim← μ_{2^k} = Z₂(1)` with Galois acting through the cyclotomic character. Connects: a
   compatible sheet choice up the tower is a `2`-adic integer (§45); the Weil pairing is the duality between torsion and characters.
10. **Torsion cosets.** Laurent (Lang's `G_m` conjecture): the torsion points of a subvariety of `G_m^t` lie on finitely many translates of
    subtori by torsion points. Connects: exactly pierced families are torsion cosets, periodic ones for the subtori `x_i = ζx_j`, parallelogram
    ones for `x_ix_j = ζx_kx_l` (§259), arcs for `x_i = ζ^ix`; the exact half of (Twist) is the statement that the subgroup-type cosets are the
    largest (§§262, 269).
11. **Gauss sums and Stickelberger.** Characters of `μ_{p−1}` against characters of `F_p^+` give sums of absolute value `√p` whose prime
    factorisation above `p` is governed by digit sums; Jacobi sums of `2`-power order lie in the polygon's own ring. Connects: layer 2 (§260),
    the duplication tower (§46), the two trees (§51): the only known passage from domain digits to value depths.
12. **Units.** The chord ratios are the cyclotomic units, of finite index in all units (Sinnott), index `h⁺`; Weber's class-number problem
    asks whether `h⁺(Q(ζ_{2^k})) = 1` for all `k` (known for small `k`). Connects: "the units of the smooth domain are, where known, the chord
    ratios" (§28) is Weber's problem; the ideal `(e_j) = (π)^v·𝔞` factorisation of a record (§28) is exact up to those units; the chords are the
    Euler system of the tower (§51).

**What the tour says.** Torsion is simultaneously the domain, the symmetry, the characters, the units and the primes of the problem, and
each identification is a classical theorem. The prize's two halves are the two halves of this list: items 2–6 and 10–12 are the exact half,
over `Z[ζ]`, where torsion is rigid (height `0`, vanishing sums are pairs, torsion cosets are finite in number); items 7–9 and 11 are the
field half, where the torsion is flat at `p` and the only structure is what Gauss sums and Stickelberger carry across. The prize is not proved.

## 53. Mod 0, mod 1, the fold plane, and the binary digits of 1/p

**Mod 0** is `Z[ζ]` itself, the exact half: Lam–Leung, Laurent, Weber's units, check A of §272 (no pair-free set of size `≤ 8` has a vanishing
record at conductor 32). **Mod 1** is the real circle `R/Z`, and it appears twice. On the *domain* side the angle `a/n mod 1` is the
archimedean reading of a vertex, the fold is the doubling map `θ ↦ 2θ mod 1`, the binary digits of the angle (§45) are the itinerary of the
doubling map, the `2`-power torsion is the backward orbit of the fixed point `0` (a complete binary tree of depth `K`, the trie of §33), and
the odd-order torsion is the periodic orbits, with period the order of `2` modulo the odd order. On the *value* side, `x/p mod 1` is the
additive circle of §32, and the field half is Weyl equidistribution there: the polygon's vertices `x_v/p` and their odd-polynomial twists
`Q(x_v)/p` must equidistribute mod 1 (§§38, 47). The classical results are exactly those: a complete sum over a subgroup `H` is a Gauss
period, `|Σ_{x∈H}e(ax/p)| ≤ √p`, nontrivial only for `|H| > √p`; Korobov and Vinogradov for the orbit of `2` in ranges above `p^{1/2+ε}`;
Bourgain–Glibichuk–Konyagin `p^{−δ}` for `|H| > p^ε`, which §270 showed suffices for the low layers. The product formula ties the four
readings: for one configuration, archimedean size = depth at `2` + `Σ log p` over the orphan primes (§245), so mod 1 bounds mod 2 and
mod `p` together, which is why it cannot separate them.

**The fold plane** is the Minkowski plane of the real subfield: for the octagon `Q(√2)`, coordinates `(a, b) ↦ (b + √2a, b − √2a)`, the two real
embeddings. The two sheets are the two embeddings, the fold is the norm `(b + √2a)(b − √2a) = b² − 2a²`, Pell's form (§50), so at the
archimedean place "squaring the roots" is literally taking the norm, and the Pell coordinates of the lane are coordinates in this plane.
Mod 1 in the fold plane is Dirichlet's logarithmic embedding: the chord ratios are the units, they form a lattice on the line `x + y = 0`
with spacing the regulator `log(1 + √2)`, which is the archimedean turn, and the archimedean digits are the continued fraction of `√2`,
`[1; 2, 2, 2, …]`, whose convergents are the units and whose recursion `a_{k+1} = 2a_k + a_{k−1}` is the archimedean carry. For the `2^k`-gon the
plane becomes `R^{2^{k−2}}`, the unit lattice has rank `2^{k−2} − 1`, and Weber's problem (§52, item 12) asks whether the chord ratios fill it.

**The binary digits of `1/p`** `[P]`. Open item (3), the equidistribution of `⟨2⟩` below `√p`, is the same as the equidistribution of the
binary digits of `1/p`: the expansion has period `ord_p(2)` and its `i`-th digit is the parity of `⌊2·(2^{i−1} mod p)/p⌋`. For a generic prime
this is a normality question beyond current technology when `ord_p(2) < √p`. **At Goldilocks it fails outright**: `p = 2^{64} − 2^{32} + 1 = Φ_6(2^{32})`
gives `2^{96} ≡ −1`, so `ord_p(2) = 192`, `⟨2⟩ = μ_{192}`, and the 64-gon inside the prize's polygon is `μ_{64} = ⟨8⟩`, whose vertices `8^i` are
plain integers below `2^{63}` for `i ≤ 21`: a third of the 64-gon is a radix-8 digit system, the 16-gon is `⟨4096⟩`. Both relation lattices of
§39 have short vectors there, and the random heuristic for accidental piercings at the bottom of the tower cannot hold at Goldilocks. For
KoalaBear `2^{31} − 2^{24} + 1` (`p − 1 = 2^{24}·127`, `ord_p(2) = 2^{20}·127 = (p−1)/16`) and BabyBear `2^{31} − 2^{27} + 1` (`p − 1 = 2^{27}·15`,
`ord_p(2) = 2^{26}·15 = (p−1)/2`) the order of `2` is large (computed exactly), so they are generic in this respect; Goldilocks is the deployed prime where the field half must be checked rather than assumed, by an exact census of
the structured attacks at levels 16 and 64 over `F_p`. The prize is not proved.

## 54. Five theorems about torsion, and what each one says to the chain

**Torsion modules (the structure theorem).** Over the Iwasawa algebra `Λ = Z₂[[T]]` a finitely generated torsion module has characteristic
ideal `(2^μ · Π f_j^{m_j})` with `f_j` distinguished; `μ` and `λ = Σ deg f_j` are its invariants. Over the group ring `F[Z]/(Z^n − 1)` the whole word
space is a torsion module whose primary decomposition is the DFT, the code being the part annihilated by the window's characters. Says:
the content and order of a record (§51, Weierstrass = turn recursion) are the invariants of the `Λ`-module its norm-compatible system
generates; a bound on content is a bound on `μ`; the retracted ceiling was the claim that one module serves all levels.

**Universal coefficient theorem** `[P]`. For the record map `φ : Z^{(sets)} → Z[ζ]` with kernel `K` (the exact relations) and cokernel `C`, the
snake lemma gives `0 → K ⊗ F_p → ker(φ ⊗ F_p) → C[p] → 0`: **the kernel modulo `p` is the exact kernel reduced, extended by the `p`-torsion of the
cokernel.** Accidental orphans are a Tor term: they exist linearly only at primes dividing the index of the record lattice `span_Z{e_j(E)}` in
`Z[ζ]`, and the orphan lattice of §38 is this extension written out (`ker ψ ⊃ K + pZ^{(sets)}` for the composite to one degree-one prime). The UCT's
degree shift, `Tor` of the *previous* degree, has the shape of the dichotomy of §269, where a witness at rung `g` is a periodic witness at a
lower rung plus mirror conditions; a chain complex graded by rung whose homology counts pierced sets, with UCT relating its mod-`p` and
integral homology, is the structure to look for `[D]`.

**Jordan–Schur and Burnside.** Finite linear groups in characteristic `0` have an abelian normal subgroup of bounded index (Jordan–Schur),
finitely generated torsion linear groups are finite (Burnside–Schur), and in characteristic `p` both fail exactly for the `p`-part. The
symmetry group of the problem is the affine group `Z/n ⋊ (Z/n)^×` in characteristic `0`, abelian normal part the shifts, quotient the Galois
group, and `F_p ⋊ F_p^×` at `p`, where the additive circle is the Sylow `p`-subgroup: the "affine group at `p`" obstruction of the dictionary is
the part of the symmetry that Jordan's theorem does not control. Brauer's decomposition theory, ordinary characters reduced modulo `p`
against Brauer characters, with blocks and defect groups, is the representation-theoretic UCT; the Gauss sums are the change of basis between
the additive and multiplicative bases of the affine group's irreducible of degree `p − 1` (§52, item 11). Burnside–Schur says the structured
families are finite because torsion is linear-algebraically rigid, which is Laurent's theorem in group-theoretic words.

**Analytic torsion** `[P]` for the anchors. Franz computed the Reidemeister torsion of lens spaces as products of chords `Π(ζ^{r} − 1)`, and
Franz's independence lemma says the chords satisfy no multiplicative relation beyond the trivial ones: **the characteristic-zero
multiplicative relation lattice of §39 is exactly Franz's**, and the field half is Franz's lemma modulo `𝔭`, which fails at the radix primes.
Cheeger–Müller, analytic torsion equals combinatorial torsion, is the product formula of §245 in this setting: the analytic side is the sum
of log-chords, the chord mass, and the combinatorial side is the integer resultant whose `2`-adic part is the depth and whose odd part is
the orphan primes. The Laplacian of the polygon graph has eigenvalues `|1 − ζ^a|²`, so its determinant is `n²`, the chord product squared,
Kirchhoff's `n` spanning trees times `n`; the analytic torsion of the polygon is the chord mass of the full configuration. What this
suggests: the certificate is a torsion in the Reidemeister sense, an alternating product of determinants of a complex (the resultants
`Res(φ^k, Q)` of §§241, 245 are such), and its invariance properties, the lane's turn conservation, are the invariance of torsion under
simple homotopy. The prize is not proved.

## 55. Resonance measured: Goldilocks is lattice-generic at every 2-power level, and the toy radix excess is a factor 1.5

**The measure.** Resonance (§38) is a vector of the polygon lattice `L_ω` (dimension `N`, determinant `p`) shorter than a generic lattice of that
shape would have, the Gaussian heuristic `λ₁ ≈ √(N/2πe)·p^{1/N}`. At Goldilocks `p = 2^{64} − 2^{32} + 1`:

| level `N` | generic `λ₁` | the radix relation of `p` in the polygon's generator | its norm |
|---|---|---|---|
| 16 (`μ_16 = ⟨2^{12}⟩`) | 15.5 | `p = 16·(2^{12})^5 − 256·(2^{12})^2 + 1` | 256.5 |
| 64 (`μ_64 = ⟨8⟩`) | 3.9 | `p = 2·8^{21} − 4·8^{10} + 1` | 4.6 |
| 256 | 4.6 | no power of 2 beyond `μ_64` | — |
| 1024 | 8.1 | — | — |

At no 2-power level is the radix relation shorter than generic: the vertices `8^i` are small integers, but the relation that makes `p` out of
them has coefficients `2, −4, 1`, not `±1`, and a lattice of determinant `2^{64}` in dimension `64` has vectors of norm about `4` anyway. The
one resonant object at Goldilocks is the 6-gon `⟨2^{32}⟩` of the odd part, `Φ_6(2^{32}) = p`, a relation of norm `√3` in dimension `6` against a
generic `λ₁ ≈ 0.6·p^{1/6} ≈ 950`: that is resonance, and it lives in the odd cycles, outside the prize's polygon. **§53's alarm is reduced
accordingly**: the deployed 2-power domains at Goldilocks are lattice-generic by this measure; the exact census remains the right check, but
the expectation is now a modest excess, not a failure.

**Calibration at the toy prime.** At `p = 241 = Φ_{24}(2)` the accidental Boolean relations of §260 (those vanishing mod `241` but not at `ζ_{24}`)
number `48` at support `3` and `576` at support `4`, against generic expectations `C(24,3)·4/241 ≈ 34` and `C(24,4)·8/241 ≈ 353`: excess factors
`1.4` and `1.6`, the orbit of the defining relation `2^8 − 2^4 + 1 = 0` under rotations and signs sitting on top of a random background. This is
what resonance looks like at a named prime: one short vector and its symmetry orbit, a constant-factor excess at small support, and
nothing at large support (§260: random from support `5`), which is also what check B shows on the full base at `257` and `641`.

**A retraction of a suggestion.** §54 proposed a rung-graded chain complex to which the universal coefficient theorem would apply. It
would not: the UCT compares coefficients on one complex, while exact and accidental piercing are two different complexes (the lifted
pencil's and the reduced pencil's). The exact tool is the snake-lemma statement of §54 for the record map, and no more. The prize is not
proved.

## 56. Techniques for the torsion, and what the right one should say

**For the exact half (torsion points of the gap variety over `Z[ζ]`).**
- *Laurent, Beukers–Smyth, Aliev–Smyth.* A torsion point of odd order has its square as a Galois conjugate, so it lies on `X ∩ [2]^{−1}X` and
  Bézout bounds the sporadic points (`22·deg²` for curves). For `2`-power order squaring is the fold, not a conjugate; the conjugates are
  `P ↦ P^{±3^j}`, so the trick becomes `X ∩ [3]^{−1}X`, with the fold as a second, non-Galois map. Qualitatively right, quantitatively
  doubly exponential in `t`: it says *what* is true, not *how many*.
- *Bilu, Zhang.* Galois orbits of torsion points equidistribute on the polycircle, and a subvariety can carry a dense orbit only if it
  contains the torsion coset: Lang's conjecture by equidistribution. Same verdict: shape, not count.
- *Lam–Leung turns the exact half into an integer Boolean system.* Every exact vanishing is a vanishing integer combination of `2`-power
  roots of unity, hence a sum of antipodal pairs (§263): a link determinant `D(E)` vanishes iff its coefficient histogram is centrally
  symmetric, `d(m) = d(m + n/2)`, `n/2` integer equations in the `N` Boolean variables of `E`, over `Z` and with no prime in sight. Large
  solution families of such sumset-symmetry equations are the province of additive combinatorics (Freiman, Balog–Szemerédi–Gowers): many
  additive coincidences force a near-subgroup structure, and the descent turns near-periodic into periodic.
- *Entropy.* The extremal families are products over fibres (`3^{N/2}` states at rung 2, KKH's pinned symmetric functions), and Shearer's
  lemma is the natural tool to show a family with the fibre structure cannot beat the product count.
- *The descent itself.* Induction down the tower with the balance theorem at each level, the odd frequencies of a configuration being its
  twist's alone (§263, Corollary 2), so a twist cannot be hidden by the fold.

**For the field half (accidents mod `𝔭`).**
- *Bourgain's subgroup estimates plus the Weil kernel* (§270): the low layers and every sparse pencil, hence all the structured attacks,
  random to `p^{−δ}`. Done modulo an exact citation.
- *The Gauss-sum tower and Stickelberger* (§46): exact at layer 2; the missing theorem is the digit-sum formula for the higher layers.
- *Second moments and the large sieve.* They control the orphan count only up to `√(excess collisions)`, which loses `√p` against the main
  term: the field half is a statement about individual Boolean exponential sums, a Weyl-sum problem, not an average.
- *Structure versus randomness.* For dense pencils in the pair-free regime the sums have full rank in the cube (`≈ N` odd power sums enter),
  the Weil kernel loses `p^{N/2}`, and the only plausible route is a dichotomy: a pencil with many bad `γ`'s has a large structured component
  (then it is nearly sparse, handled) or is pseudorandom (then the random count holds). No such dichotomy is proved.

**What the right technique should say.** For the exact half: *every exactly pierced family of a pencil is, after the descent, a pullback of
a family at the bottom of the tower whose members have pinned low symmetric functions, KKH's `(G, r, q)`-useful families, up to twists of
bounded size; its census is the product count.* For the field half: *at every prime, the number of pierced sets is the exact census plus
`C(n,t)p^{1−g}(1 + o(1))`, except at primes with a short vector in a bottom-level polygon lattice, where the correction is the orbit of that
vector, a constant factor* (the `1.5` of §55). Together: `ε_mca(C,δ)·|F|` equals the periodic-plus-single-point census of §§123, 269 up to a
constant, and the answer point is where that census crosses `2^{−128}|F|`, for every prime of the prize's range. That is the theorem I
expect, with the exact half provable by Lam–Leung plus additive combinatorics plus the descent, and the field half provable for sparse
pencils now and for dense pencils only after a structure-versus-randomness dichotomy that does not yet exist. The prize is not proved.

## 57. Torsion theory and localization: the two halves are the two primary parts of one finite module, and finite modules split

**A correction to §54** `[X]`. The snake-lemma sequence `0 → K ⊗ F_p → ker(φ ⊗ F_p) → C[p] → 0` is correct for `φ ⊗ F_p`, whose target is
`Z[ζ]/pZ[ζ] = Π_{𝔭|p}F_p`, all the degree-one primes above `p` at once. So the Tor term `C[p]` governs the *Galois-invariant* accidents, records
with `e(E) ∈ pZ[ζ]`, vanishing at every prime above `p` simultaneously. An orphan at one prime `𝔭` is the kernel of the composite to one
factor, `φ^{−1}(𝔭)`, a sublattice of index `p` whatever the cokernel is: the ordinary density-`1/p` orphans are a hyperplane phenomenon, not
a Tor phenomenon. The sentence in §54 identifying the orphan lattice of §38 with the Tor extension is withdrawn; the UCT statement stands for
the invariant accidents.

**The primary decomposition of a record** `[P]`. For one configuration the cokernel `Z[ζ]/(e_j(E))` is a finite module of length `log N(e_j(E))`,
the chord mass of §245, and its primary decomposition is the factorisation `(e_j(E)) = (π)^v · 𝔞` of §28: the `2`-primary part has length `v`,
the depth, and the `𝔭`-primary part has length `v_𝔭(e_j(E))`, the orphan multiplicity. Localising at `π` (completing at 2) keeps the
certificate and kills the orphans; localising away from 2, which is inverting the chords since every chord of a `2`-power polygon has norm a
power of `2`, keeps the orphans and kills the depth. In the language of torsion theories, the two halves of the prize are the torsion
classes of two hereditary torsion theories on `Z[ζ]`-modules, supported at `(π)` and away from it, and **a finite module is the direct sum of
its primary parts**: for a single configuration the depth and the orphan structure are independent, tied only through the total length.
That is the categorical form of §261's "two independent coordinates tied only by size", and the reason no induction between `2` and `p`
runs through single configurations (§46): the arithmetic square `Z[ζ] = Z[ζ][1/2] ×_{Q_2(ζ)} Z_2[ζ]` has trivial gluing on finite modules. The
Gauss-sum tower couples the primes only because a Gauss sum is not one configuration but a Galois-equivariant sum over the whole field,
whose Stickelberger factorisation ties the primes above `p` to each other through the Galois action on the index of the character.

**Elementary divisors** `[D]`. For an integer pencil the record map `Z^{(sets)} → Z[ζ] ≅ Z^{φ(n)}` has a Smith normal form over `Z`; its elementary
divisors `d_1 | d_2 | …` carry the whole torsion of the cokernel, so the primes with Galois-invariant accidents at layer `j` are the primes
dividing `Π d_i`, and the `2`-adic valuations of the `d_i` are the depth profile of the record lattice: one normal form per layer and
conductor computes both halves' invariant parts at once. A check to run.

**Tilting** `[D]`. A torsion pair tilts to a new heart in which the torsion-free class sits in degree `0` and the torsion class in degree `−1`:
the formal operation that exchanges the roles of the two halves. The only realisation of such an exchange in the chain is the Gauss-sum
transform, which swaps the two cycles of `F_p^×` (§32) and the additive and multiplicative bases of the affine group's representation (§54).
The prize is not proved.

## 58. The two checks, in one line each

No pair-free set of size at most 8 in the 32-gon has a vanishing record at any layer, exactly (framework §272, harness o026sx): the exact
half is rigid at small size. The full sheet cube over the 64-gon is random at layers 1 to 4 and the middle layer, singly and jointly, at
all sixteen primes `1 mod 64` below 3500, including the two where `2` is a vertex: resonance does not show on a full base, only at small
support, and then as a constant factor (§55). The prize is not proved.

## 59. Can torsion theory and localization prove it? Three theorems, and the boundary

Yes for the linear part, no for the count. **Hasse principle for exact piercing** `[P]`: a configuration is exactly pierced over `Q̄` iff it is
pierced modulo almost every degree-one prime, since a nonzero algebraic integer has finitely many prime divisors, with the total logarithm
of its orphan primes bounded by the chord mass (§245). **Elementary divisors** `[P]`: the Smith normal form of an integer pencil's record
map carries the depth profile (2-adic valuations) and the Galois-invariant accident primes (odd divisors) at once, prime by prime by the
local-global principle for finitely generated modules. **Splitting** `[P]`: the two halves are the two primary parts of one finite module
(§57). **The boundary**: sets are not submodules; torsion theory sees the invariant accidents (Tor) and not the ordinary ones (a hyperplane
of index `p`); the count becomes module-theoretic only through Poisson summation on `φ^{−1}(𝔭)` (§38), which moves the question to the
short vectors of the dual lattice, the same open statement. What it organises: the safety half as a theorem over `Z[ζ][1/R]`, `R` the
resonant primes, with a finite check at `R`; checks A and B and §55 say `R` is small and its effect a constant factor. The prize is not
proved.

## 60. The Boolean ring: digits are Boolean degree, periodic sets are clopens, and the Iwasawa algebra is the dual of the tower's Boolean ring

**The Möbius expansion of a record** `[P]`. Write the sheet signs as `s_i = 1 − 2b_i` with `b ∈ F₂^N`, so the sheet cube is the Boolean ring
`B = F₂^N` and functions on it are multilinear polynomials in the `b_i` (the algebraic normal form, the Möbius basis `b_J = Π_{i∈J}b_i`). From
`e_j(T_s) = Σ_{|I|=j} x_I χ_I(s)` and `χ_I = Π_{i∈I}(1 − 2b_i) = Σ_{J⊂I}(−2)^{|J|}b_J`,

    e_j(T_s) = Σ_{J ⊂ V} (−2)^{|J|} · x_J · e_{j−|J|}(V ∖ J) · b_J .

The coefficient of the Boolean monomial of degree `d` is `(−2)^d` times a record of the base with `d` points removed, so **modulo `2^k` a record
is a Boolean polynomial of degree at most `k − 1` in the sheet bits**: the first digit is the constant `e_j(V)`, the second is affine with the
forces `x_v e_{j−1}(V ∖ v)` of §254 as its linear coefficients, the third is a quadric (§22), and in general the `k`-th 2-adic digit has Boolean
degree `k − 1`. Flipping a sheet changes a record by a multiple of the antipodal chord `2 = π^h`, one turn, so **turns are Boolean degree**,
and the content-`r` locus of the sheet cube is an `F₂`-variety of degree `r − 1`, countable by Gauss sums over `F₂` and `Z/4` (the Brown
formula of the checkpoint). This is the Boolean ring as the home of the 2-adic half. At `p` the same expansion holds with `(−2)^d` a unit:
the degree filtration collapses, every Boolean degree contributes at the same scale, and the orphan locus is the zero set of a multilinear
polynomial of full degree `j`, which is the Boolean-ring reason the field half has no digit structure.

**Boolean Chevalley–Warning** `[P]`. For a multilinear `g` on `{0,1}^N`, `Σ_b (−1)^{|b|} g(b) = (−1)^N·[b_1⋯b_N]g`. With `g = 1 − e_j^{p−1}` the orphan
indicator over `F_p`, of Boolean degree at most `j(p−1)`: if `j(p − 1) < N` then `Σ_b (−1)^{|b|}[e_j(T_s) ≡ 0] ≡ 0 mod p`, the orphans are balanced
between even and odd sheet parity modulo `p`; and without the sign, `#orphans ≡ 2^N − Σ_s e_j(T_s)^{p−1} mod p`, the Fermat moment of §258.
Exact congruences, not bounds.

**Stone duality** `[P]`. The Boolean rings of the sheet cubes up the fold tower form an inverse system whose Stone space is the boundary of
the binary tree, the Cantor set `Z₂(1)` of §45; the limit Boolean ring is the ring of clopen subsets of `Z₂`, i.e. finite unions of balls
`a + 2^kZ₂`, which are the periodic sets: **periodic means clopen**, and the pair-free part of a set is what is not a union of balls. The dual
of this Boolean ring, the `Z₂`-valued measures on `Z₂`, is the Iwasawa algebra `Λ = Z₂[[T]]` (Mahler's theorem is the Möbius basis of the
Boolean ring; measures are power series), so a record along the tower is a measure on the Cantor set, and §51's dictionary is Stone duality
applied to the tower. The prize is not proved.

## 61. How to prove the prize: the plan in six steps

Steps 0 and 1 are proved: the reformulation and the descent with its dichotomy (every bad `γ` is an evaluator ratio on a jointly-good
periodic set some levels down, or rides a pair-free witness). Step 2, the exact half, is reduced to one additive-combinatorics statement, that
a relation lattice whose record variety has a large linear defect contains a periodic sublattice, plus the product count on periodic cosets.
Step 3, the field half for sparse pencils and low layers, is proved modulo Bourgain's equidistribution of sparse odd polynomials on the
polygon. Step 4, the field half for dense pencils in the pair-free regime, is the open problem; its shape is an inverse theorem, many
pair-free witnesses force a structured spectral component, with random and sparse pencils as the two proved ends. Step 5, the named primes,
is a finite check at the resonant primes with the lattice measure saying there are few. Step 6 is the certificate. The plan is in STATE.md.
The prize is not proved.

## 62. The elaborate frameworks: what each makes exact, and the one statement they all point to

Covering spaces and Grothendieck's Galois theory: the fold is the Kummer double cover, the tower its iterates, the Tate module the fibre
functor, the sheet cube the sections over the base; the descent of §262 is effective descent along the cover, periodic sets are the descended
objects, twists the non-descendable sections, mirror conditions the gluing on the other sheet; split at `p`, wildly ramified at `2`. q-de Rham
and prismatic cohomology: `q = ζ`, `q − 1 = T`, the q-difference operator annihilates one-class words, Frobenius is the fold, and the Nygaard
filtration is "depth is born where the fold dies" (§29): the 2-adic half is the q-deformation of the torus's de Rham cohomology and the count
law a Nygaard divisibility. Stone duality: periodic means clopen, measures are the Iwasawa algebra (§60). Lefschetz: signed counts are top
coefficients, the Fermat moments and Boolean Chevalley–Warning. The straightforward proof in this language, count = trace of the
fold-Frobenius, periodic part = fixed points, twist = filtered correction, fails for three reasons stated by the frameworks themselves: the
prize is an unsigned sup and homology gives signed counts; at `p` the Boolean degree carries the unit `(−2)^d` and there is no Nygaard
filtration; and in Katz's monodromy language the `λ`-family is abelian and tautological while the base family over the torus gives the random
count for a generic base only, the polygon being a torsion point, the special locus of the DFT. **The framework-level form of (Twist): the
exceptional locus of the Boolean-sum sheaf on the torus meets the torsion points only along the periodic subtori**, a big-monodromy statement
of Katz's type. A reformulation, not a proof. The prize is not proved.

## 63. Higher categories and physics: three exact contacts, one gauge picture, and why traces are not sups

Exact: the quadratic Gauss sum is the partition function of abelian Chern–Simons at level `p` on a lens space (Jeffrey), its S-matrix
`e(2ab/p)/√p` is the Weil scale of §260, and the Reidemeister torsion of the lens space is the chord product of §54; the content-three count
of the checkpoint, a sum of `Z/4` Gauss sums with Brown's invariant, is a Pin⁻ bordism invariant; the free layer is a free spin system, layer 2
is Gaussian, layers `≥ 3` are interacting, which is why Stickelberger stops at layer 2. Gauge picture: the sheet sign is a `Z/2` gauge field on
the fibres of the fold cover, periodic sets are gauge-invariant, twist points are symmetry-breaking defects priced at `1/p` (§268), the mirror
condition is the boundary condition at the defect, and (Twist) says the defect-free phase dominates below the Elias melting point (§48).
Why not a proof: extended TQFTs assign traces, traces are signed counts, the Witten index of the orphan theory is the Boolean
Chevalley–Warning (§60), and the prize is an unsigned cardinality, a 0-categorical quantity that no higher invariant protects. The one
higher idea with content is quantization as pushforward (Hopkins–Singer): the orphan count is the pushforward of the record's additive
character along the cube, Fourier inversion (§35), and evaluating it at a torsion point of the torus is the open step. The prize is not proved.

## 64. Torsion, the dynamics: one tree, three metrics, and why the dive goes down but not up

**The dynamics.** Squaring doubles the angle. On the `2^K`-gon it maps the polygon onto the `2^{K−1}`-gon two-to-one, `x` and `−x` to the same
point, and iterating it sends every vertex to `1` in `K` steps: 2-power torsion is the backward orbit of the fixed point `1` under squaring,
a binary tree of depth `K` whose leaves are the polygon, whose parent map is the fold, whose siblings are antipodes. Odd-order torsion is
the periodic orbits of the same map, cycles of length the order of `2` modulo the odd order. The fold commutes with Galois
(`(x^u)² = (x²)^u`), so "exact" and "descended" are compatible structures, and the fold halves the order: it eats the top bit of the angle,
the sheet.

**One tree, three metrics.** The tree is the same at every place; what changes is the distance between leaves. At `2` the distance is the
tree distance (antipodes are closest, primitive roots farthest): balls are subtrees, periodic sets are unions of balls, the metric *is* the
tree. At `∞` the distance is the chord, `2|sin|`, the tree is the angle-doubling dynamics on the circle. At `p` the distance is flat: every two
leaves are at distance one, the tree is present only combinatorially (the fold is still defined, both square roots are still in `F_p`), and
no metric distinguishes a union of balls from an arbitrary subset. That is the whole difficulty in one sentence: **all the exact structure
lives on the tree, and at `p` the tree has no metric signature.**

**How torsion links rungs and folds.** A set of `t` leaves folds to a function on the parent polygon with values `0, 1, 2`, how many of the two
children are in the set. Values `0, 2` are the periodic part, value `1` the twist points. The window's `g` conditions descend exactly through
the values `0, 2` (the locator of a pair is a polynomial in `Z²`, §262.3), splitting into `⌈g/2⌉ + ⌊g/2⌋` on the two sub-pencils with a common
`γ`; each value `1` costs one rung and generates one mirror condition, the error vanishing on the absent child (§§268–269). So the fold
preserves the relative rung `g/n` on the periodic part and spends rung on twists: rungs are the currency, twists the price, and the
periodic sets are the configurations that descend for free. Down the tower a set becomes a histogram on ever smaller polygons until, at the
root, only `t` is left; the self-similar part of a pierced family is what survives each parent map, the noisy part what the mirror
conditions kill.

**Diving between the domains.** The torsion points are the only elements of `F_p^×` with a canonical lift to characteristic zero
(Teichmüller), so the polygon is the bridge: reduction `Z[ζ] → F_p`, `ζ ↦ ω`, is a ring map that preserves every algebraic relation, every
locator, every record, every window functional. Diving down is exact for the group structure, hence for periodicity: a union of cosets
stays a union of cosets. What the dive loses is the digits: a record with `v` vanishing `2`-adic digits is, modulo `𝔭`, one element of `F_p`,
generic unless it is exactly zero. What the dive cannot do is come back: a pencil over `F_p` has no canonical lift, and the elements of `𝔭`,
the accidents, are nonzero exact records that reduce to zero. So the certificate (digits, 2-adic) dives down to nothing but "nonzero over
`Z[ζ]`", which bounds the accident primes in total (§245) and says nothing at one `p`; and the structured families (group-theoretic) dive
down intact, which is the attack half at every prime. The two "domains" meet exactly on the torsion and nowhere else.

**Why torsion is problematic, geometrically.** Too much symmetry on the circle: the `2^K`-gon has a subgroup for every divisor, unions of
cosets are invisible to the window (the vanishing DFT minors of §52), and those are the structured lists; a prime-length polygon would
have none, and no FFT. Too much closeness at `2`: all vertices are infinitesimally close to `1`, everything is digits, depth is a weak
invariant. Too little at `p`: all vertices equidistant, no notion of near, only the two cycles of `F_p^×` and their sum–product interaction.
The count is wanted at `p`, where the torsion is flat. The prize is not proved.

## 65. Quantization as pushforward, worked out: the fold is a Galois cover, the orphan count is the gauge-invariant part, and the theory is weakly coupled at 2 and strongly coupled at p

**The pushforward** `[P]`. The fold `π : G_m^N → G_m^N`, `x ↦ x²`, is a finite étale Galois cover with group the sheet cube `C = μ_2^N` acting by
`s·x = (s_vx_v)`, and its fibre over the folded point `V` is the sheet cube of the base. For the Artin–Schreier sheaf `L_ψ(λe_j)` on the total
space, the trace of the pushforward `π_*L_ψ(λe_j)` at `V` is `Σ_{s∈C}ψ(λe_j(s·x)) = S_j(λ)`: **the Boolean layer sum is the Frobenius trace of
the fold-pushforward sheaf at the base**, a function of `V` alone (which is why the twisted free layers of §270 did not depend on the
section), and the orphan count is the trace of `π_*(𝟙_{e_j=0})`, Fourier inversion `(1/p)Σ_λ`. Expanding `s ↦ ψ(λe_j(s·x))` in the characters
of `C` (Walsh), the sum is `2^N` times the coefficient of the trivial character: **the orphan count is the gauge-invariant projection of the
record's additive character**, the integral over the `Z/2` gauge field of §63. Deligne's equidistribution for the traces of `π_*L` over
`V ∈ G_m^N(F_p)` gives the random count for a generic base (the mean square over `V` is `2^N p^N` plus Deligne-small cross terms); the
polygon is one special point of the folded torus, and the pushforward's value there is the whole question.

**The Hamiltonian** `[P]`. By §60, `e_j(s·x) = Σ_J c_J b_J` with `c_J = (−2)^{|J|} x_J e_{j−|J|}(V ∖ J)` in the Boolean coordinates `b ∈ F₂^N`. So the
Boolean sum is the partition function `Σ_b ψ(λH(b))` of a `Z/2` spin system on the complete hypergraph of the base with a `|J|`-body coupling
`c_J` on every subset `J`, at imaginary temperature: a lattice gauge theory on the fold cover, hierarchical along the tower. **At `2` it is
weakly coupled**: the `d`-body coupling carries `2^d`, `d` turns, so perturbation theory in the coupling `−2` converges and its orders are the
digits (the dictionary's "digits as degenerate perturbation theory", now exact). **At `p` it is strongly coupled**: `(−2)^d` is a unit, every
order of interaction enters at the same scale, and there is no expansion. The fold is the renormalisation step that integrates out one
gauge field (§§264, 271); its fixed points are the periodic configurations.

**The weak-coupling computation** `[P]`. The number of sheet patterns of depth at least `r` turns (content `≥ r`) is the number of `b` with
`H(b) ≡ 0 mod 2^r`, and modulo `2^r` the Hamiltonian truncates to Boolean degree `r − 1`; Fourier inversion modulo `2^r` gives

    #{b : H(b) ≡ 0 mod 2^r} = 2^{−r} Σ_{λ ∈ Z/2^r} Σ_b e(λ H_r(b)/2^r),

a sum of Boolean Gauss sums of degree `r − 1` with values in `Z/2^r`. For `r = 2` the polynomial is affine and the count is `2^{N − rank}` or `0`
(the affine subspace of content two, §§22, 254); for `r = 3` it is a `Z/4`-valued quadratic form and the count is Brown's Gauss sum, the Pin⁻
invariant (the checkpoint's formula, §63); for `r ≥ 4` it is a `Z/2^r`-valued form of degree `r − 1`, whose Gauss sums have no general closed
form: the content-three ceiling and its failure at 256 (§256) are the first non-Gaussian order of this perturbation theory. Degree equals
modulus exponent minus one along the whole series, which is the Nygaard-type coupling of depth to interaction order.

**What this buys** `[D]`. A single object, the fold-pushforward sheaf, whose trace at a generic base is random (Deligne), whose Walsh
decomposition isolates the gauge-invariant part, whose Hamiltonian is explicit, and whose two regimes are the two halves: perturbative at
`2`, where the orphan counts by depth are a computable series of higher Arf-type invariants, and non-perturbative at `p`, where the same
partition function at the special base `V` is the open problem. The pushforward does not evaluate itself at a torsion point; it says
precisely that the field half is the strong-coupling limit of a hierarchical `Z/2` gauge theory at the polygon. The prize is not proved.

## 66. The direction of the fold: down from the prime, up by Kummer, and two maps between the places

A fold is a quotient, so it descends: `μ_{p−1} → μ_{2^v} → μ_{2^K} → … → μ_2 → 1`, odd folds and 2-folds commuting (abelian group, a product of
towers). The smooth domain is the prime's group with its odd part folded out (§32); the prize's level `n` sits in the middle, the structured
families are born at a bottom level `N`, the safety argument descends `n → N` (§§262–271) and the attack ascends `N → n` by pullback (§116).
Ascending is Kummer/Verschiebung, adjoining roots, ramified at the prime of the root: wild at 2 for the 2-folds (one digit per halving),
tame for the odd folds; at `p` the whole tower is split and the direction is invisible. Between the places there are two maps, not inverse
to each other: reduction `Z[ζ] → F_p` (from 2 to `p`, exact on groups, lossy on digits, §64) and the Jacobi sums of 2-power order (from `p` to 2,
`p`'s primes written in the polygon's ring with Stickelberger digit sums, §46), the Gauss-sum transform exchanging the polygon's tower
`Q ⊂ Q(i) ⊂ Q(ζ_8) ⊂ …` with the 2-power subfield tower of `Q(ζ_p)`. The prize is not proved.

## 67. The way back along the tower is known (fold calculus); the way back across the places is not. A correction to §§64, 66

**Correction** `[X]`. §§64 and 66 said the fold "eats the top bit" and that "the dive cannot come back". Along the tower that is wrong as
stated, and §255 is the reason: write the locator as even plus odd part, `E(X) = P(X²) + X·R(X²)`; then `E(−X) = P − XR`, the fold is
`N = E(X)E(−X) = P² − X²R²` (Graeffe), and the two sheets' locators are the roots of `Z² − 2PZ + N`, the odd part being the square root of the
discriminant, `R = ±√((P² − N)/X²)`, **the sign of the square root is the sheet**. So the unfold is the quadratic formula: fold plus even part
plus one sign per point recovers the configuration; the bit the fold removes is not lost, it is the sign, and fold calculus carries it. The
carries are the binomial transform between the character basis (Walsh, multiplicative, Galois) and the monomial basis (Möbius, additive,
§60) with `2` as the conversion factor, `(−1)^s = 1 − 2s`. Landen's reading: `P` is the arithmetic mean of the two sheets, `√N` the geometric
mean, `XR` the gap, and the fold is one step of the arithmetic–geometric mean; the tower is an AGM iteration, which is why depth doubles per
fold off ties. What §§64 and 66 should have said: the way back *across the places* is what does not exist.

**What the back mechanism is at each place** `[P]`. The identities (Graeffe, the quadratic, the binomial transform, the energy identity of
§258) hold in `Z[ζ]` and hence at every place. At `2` the conversion factor `2` is `π^h`, one turn, so the carries create digits and the
unfold is a filtered, perturbative object (§65). At `∞` the unfold is the half-angle formula with a sign, `2cos(θ/2) = ±√(2 + 2cosθ)`, the
nested radicals of §33, and the AGM converges quadratically. At `p` the same identities hold with `2` a unit: the unfold is the same quadratic
formula with the discriminant's square root a unit choice, no digits, no filtration; the only relation it transports between levels at `p` is
exact, e.g. "the fold is an orphan iff the alternating energy of the unfolded configuration vanishes" (§258), the renormalisation step.

**The literature's one cross-place AGM, and why it does not apply.** Mestre's 2-adic AGM computes point counts of elliptic curves over
`F_{2^n}` by iterating Landen on a 2-adic lift and reading the Frobenius trace: the AGM's place equals the field's characteristic, the
canonical lift is nontrivial, and the count is a Frobenius trace. For the prize the field has odd characteristic `p`, the AGM of the fold
lives at `2`, the polygon's lift is the trivial Teichmüller lift, and the count is not a Frobenius trace since Frobenius is trivial on
`μ_n ⊂ F_p`. A `p`-adic AGM would need the polygon's tower to ramify at `p`, which it does not. The prize is not proved.

## 68. The cell

One fold, any place (framework §274): the bad `γ`'s at level `n` are at most the common-`γ` bad `γ`'s of the double sub-pencil at level `h`,
plus the distinct evaluator ratios on the jointly-good periodic sets, plus the bad `γ`'s carried only by pair-free witnesses. An identity,
no prime in it. The exact cell over `Z[ζ]` is the same inequality with exact objects, and its open content is the Freiman step. The field
cell adds exactly two accidental counts: accidental interleaved CA events one level down (A1), dominated, and accidental pair-free
witnesses at the level itself (A2), which is (Twist). The step from 2 to `p` is "add (A1) and (A2)", the step back is "keep the Galois-stable
members". Depth at 2 and orphan status at `p` are independent, so there is no digit step between the places. The prize is the Freiman step
at 2 and (A2) at `p`, and nothing else. The prize is not proved.

## 69. The cell drawn: the fold is value plus derivative along the fibre, a twist is a residual segment touching zero at one end, a bad γ is a direction in the residual plane, and the digits are the finite differences along the cube

**Picture 1, the fold of a configuration.** A configuration is `2h` vertices on a circle, red errors and blue agreements. Squaring doubles
angles: the circle wraps twice onto a circle of half the size and each antipodal pair lands on one vertex of the `h`-gon, which now carries
a mark: `2` if both preimages were red, `0` if both blue, `1` if one of each. The periodic part is the vertices marked `0` and `2`; the twist is
the vertices marked `1`; the closure `Ẽ` paints every `1` as a `2`.

**Picture 2, the fold of a function.** A word on the `2h`-gon becomes, on the `h`-gon, a pair of values at each vertex, `f(±y) = f_e(X) ± y·f_o(X)`:
a little segment centred at the even part with half-length the sheet times the odd part. The even part is the mean over the fibre and the
odd part is the difference quotient across the pair, `(f(y) − f(−y))/2y`: **the fold is value plus derivative along the fibre.** The residual
`e = f − C` of the line point against the codeword of the closure folds the same way into a residual segment at every vertex of `Ẽ`. An
agreement pair is a segment collapsed to `0`; an error pair is a segment not touching `0`; **a twist point is a segment touching `0` at exactly
one end**, `e(−y) = 0 ⟺ e_e(X) = y·e_o(X)`, value equals sheet times derivative: the first-order extrapolation across the pair lands on zero at
the other sheet. That is the mirror condition of §§268–271, drawn.

**Picture 3, where the bad `γ`'s come from.** At a vertex `y` of a jointly-good closure the two words have residuals `e¹(y), e²(y)`; plot the
point `(e²(y), e¹(y))` in the residual plane. The line point `f₁ + γf₂` has residual `e¹ + γe²`, which vanishes at `y` exactly when the point
lies on the line of slope `−γ` through the origin. So each vertex of `Ẽ` is a point in the plane, **a bad `γ` is a direction through the origin
that hits at least one of them**, the count of bad `γ`'s from `Ẽ` is the number of distinct directions among its `|Ẽ|` points, proportional
errors put all points on one line (one direction, the linear floor of §265), and a twist of `u` points is `u` points on one direction. At `p`
the directions are the `p + 1` points of `P¹(F_p)`.

**Picture 4, the pair-free witnesses.** The window of a configuration is two vectors `u_E, w_E` in `F^g`; the configuration pierces when they
are parallel, i.e. when the point `(u_E, w_E) ∈ F^{2g}` lies on the rank-one cone, codimension `g − 1`. A nearly periodic configuration gets
there by descent, through Pictures 2 and 3. A pair-free configuration gets there only by landing on the cone: (A2) of §274 is the number of
configurations whose window point falls on a codimension-`(g−1)` cone, expected `p^{1−g}` each.

**Picture 5, the digits as derivatives.** On the sheet cube the Möbius coefficients of a record are its finite differences along the cube
directions, `c_J = Δ_J e_j`, and §60 says `Δ_J e_j = (−2)^{|J|}x_Je_{j−|J|}(V ∖ J)`: **the `d`-th order finite difference carries `2^d`.** At 2 each order
shrinks by a turn, the record is "analytic" on the cube, its Taylor series in the sheet variables converges, and the `k`-th digit is the
`(k−1)`-th order of the expansion (the fold's "value plus derivative" iterated). At `p` the orders do not shrink, the record is rough on the
cube, and no finite expansion sees the count. The same two pictures, one convergent and one not, are the two halves. The prize is not proved.

## 70. Derivation and integration with the prime as the variable

The fold `ζ ↦ ζ²` is a ring endomorphism of `Z[ζ_{2^K}]` congruent to squaring modulo 2, a Frobenius lift, so Buium's arithmetic derivation
`δ₂(x) = (φ(x) − x²)/2` exists on the polygon's ring (framework §275). For a section of the sheet cube, `φ` of its record is the base's record,
hence `e² = e(V) − 2δ₂(e)`: the record's square is the folded record minus twice its 2-derivative, and on a dead fold `δ₂(e)` is minus the
alternating energy, the count plus the corrections. The count law is the first-order arithmetic differential equation
`v(e) = (v(2) + v(δ₂e))/2`; integration along the tower is the quadratic formula with the sheet as the sign; the iterated derivation is the
digit. At `p` with `p ≡ 1 mod n` the Frobenius lift is the identity, the derivation is the Fermat quotient `(x − x^p)/p`, the Fermat moment's
first digit is the orphan count and its second the integral of the `p`-derivative over the non-orphans, and no equation relates levels. The
two derivations commute and do not couple. One infinitesimal step at a time exists at each place, along different trees, and never between
them. The prize is not proved.

## 71. Arithmetic PDEs on the polygon (Buium–Simanca)

Space is a prime with the Fermat-quotient derivation, time is a formal variable `q` with `δ_q = q∂_q`, the Frobenius lift sends `q` to `q^p`,
and the paper's own verdict on two primes is that they do not combine non-trivially and that there is no arithmetic Laplacian. Read with
space `= 2` and time `q = ζ` (framework §276): the fold is the Frobenius lift, the 2-adic digits of a record are its Taylor coefficients in
time at `q = 1`, the Kolchin derivative of the locator is the ghost map (all frequencies), and Buium's arithmetic logarithmic derivative
`½ log(φ(u)/u²)` of the locator is the series of its odd power sums, the twist: periodic sets are the arithmetically harmonic locators. At
`p` the character is the ghost map with the multiples of `p` removed, the trivial Frobenius. The paper is the 2-adic lane in a published
calculus, and its remark on several primes is the splitting of §57 stated by the calculus's authors. The prize is not proved.

## 72. The equation of the tower

Every locator satisfies `ψ_q(u) + Σ_k φ^k(δ_qψ₂(u)) = 0` (framework §277): its Kolchin derivative, all frequencies, is minus the sum over the
octaves of the Frobenius iterates of its arithmetic character, each iterate carrying the frequencies of one 2-adic valuation. Harmonicity to
order `j`, the vanishing of the first `j` iterates, is exactly `μ_{2^j}`-periodicity, and the twist is the first octave that does not vanish.
No locator is a heat flow in the Buium–Simanca sense, so the turn recursion is not a heat equation; it is the quadratic Graeffe identity
`φ(u) = u²exp(2ψ₂(u))` read coefficient by coefficient, which the linear theory of characters does not contain. Linear for the periodic
part, quadratic for the count. The prize is not proved.

## 73. Digits in other bases: base p on values has one digit, mixed radix is the CRT of the folds, base ω mod p is a redundant non-positional system, and the fold on digit strings is the FFT butterfly

**Base `p` on the values.** The records' `p`-adic digits are the value tree of §51: the first digit is orphan or not, the deeper ones are
deeper divisibility at density `p^{−r}` with no structure, because Frobenius at `p` fixes the polygon (§275). One meaningful digit. And the
`p`-fold itself, `x ↦ x^p`, is the identity on `μ_n` for `p ≡ 1 mod n`: folding by the prime does nothing.

**Mixed radix on the domain.** `F_p^× = Π_ℓ μ_{ℓ^{a_ℓ}}` over the primes of `p − 1`, and an element's "digits" are its components, each with its own
`ℓ`-adic expansion; the `ℓ`-fold `x ↦ x^ℓ` is §262.3 for the period `ℓ`, exact and parametric. Odd folds are tame at 2 (one Teichmüller digit, §45)
and wild at `ℓ`; the prize's code uses only the 2-part, the ambient odd parts carry the resonances (Goldilocks's 6-gon, §55). At Goldilocks
the odd part is `3·5·17·257·65537`, Fermat primes, whose character groups `F_ℓ^×` are 2-power polygons, so the Gauss sums of the odd folds lie
in 2-power cyclotomic fields: at that prime the odd digits are binary again, and the whole tower is one radix.

**Base `ω` modulo `p`.** Writing an element of `F_p` as `Σ_m c_mω^m` with `ω` of order `N` and digits `c_m ∈ {−1,0,1}` is a balanced,
redundant, non-positional digit system: `3^N` strings onto `p` values, each value hit about `3^N/p` times, and the orphans are the strings
representing `0`, the Boolean points of the polygon lattice `L_ω` (§38). **The field half is the uniform redundancy of the `ω`-ary digit
system.** At a radix prime `ω = 2` the system is positional, the strings are binary numbers, and "orphan" is "divisible by `p`": resonance is
the digit system becoming positional. For generic `ω` there are no carries and no positions, which is why there are no digits at `p`.

**The fold on digit strings is the butterfly** `[P]`. `Σ_m c_mω^m = A(ω²) + ω·B(ω²)` with `A, B` the even- and odd-position substrings read in
base `ω²`: the fold deinterleaves a length-`N` string into two length-`N/2` strings one level down with the twiddle `ω`, Cooley–Tukey's radix-2
step, the FFT's own index map (the bit the fold removes is the lowest position bit, §45). An orphan at level `n` is therefore either two
orphans at level `n/2` (`A(ω²) = B(ω²) = 0`, the descended, periodic case) or a pair of non-orphan halves whose ratio is minus the twiddle,
`A(ω²) = −ω·B(ω²)`: **the twist is the twiddle condition**, the `γ`-map of §269 in the FFT's language, the twiddle being the sheet. Digits
in any other base along the fold are this same binary index map; the only positional systems in the problem are base 2 on angles and
base `p` on values, and they never meet. The prize is not proved.

## 74. Carries and positions at p: the Fourier transform is evaluation at the base, the inherited carry is antipodal annihilation, the new carries are the short vectors of the polygon lattice, and positional means geometric positions on the additive circle

**The transform is the digital operation** `[P]`. A record is `e_j(T) = Σ_m A_j(m)ζ^m`: the subset-sum histogram `A_j` is a digit string, the
vertices `ζ^m` are the positions, and the record is "the number with digits `A_j` in base `ζ`", which is the Fourier transform of the string at
the frequency `ζ`. Four digit systems are four choices of base for the same string: base `ζ` on the unit circle (Fourier: cyclic positions),
base `e^{−s}` inside the disc (Laplace: positional, overflow carries `β·1_m = 1_{m−1}`), base `π = ζ − 1` (the 2-adic expansion: positional,
Pascal carries, §45), and base `ω` modulo `p` (the reduction `ζ ↦ ω`: cyclic positions, the system of §73). So the exact mechanisms of the
`ζ`-ary system at 2 are the ones that survive at `p`, and the mechanisms of the `π`-ary system are the ones that do not.

**Positions at `p`.** The positions of base `ω` are the vertices `ω^m ∈ F_p`, and as points of the additive circle they sit at `ω^m/p mod 1`. A
digit system is positional when its positions form a geometric progression, `1/p, 2/p, 4/p, …`, which happens exactly when `ω` is a small
integer: **resonance is the positions of the polygon lining up geometrically on the additive circle**, the concentrated coset of §38 seen
as a place-value system. At a generic prime the positions are scattered (the equidistribution of §§38, 53) and there is no place value.

**Carries at `p`** `[P]`. In base `ζ` over `Z[ζ]` the digit set `{−1, 0, 1}` is not closed under addition and the carry rule is not an overflow
but an annihilation: `ζ^m + ζ^{m+N/2} = 0`, a unit at a position plus a unit at the antipodal position is zero, and Lam–Leung (§263) says this
is the *only* carry rule of a 2-power polygon: a string represents `0` iff it is antipodally balanced. This rule survives reduction
(`ω^{N/2} = −1`), so **the antipodal carry is inherited at `p`**. The new carries at `p` are the representations of `0` that are not antipodal:
the vectors of the polygon lattice `L_ω = {c : c(ω) ≡ 0 mod p}` outside the ideal `(x^{N/2} + 1)`, and the representation of the integer `2`,
`2 ≡ Σ d_mω^m`, is the carry rule `1 + 1 = (that string)`. At a radix prime the string is short and local (`2 = ω` at `ω = 2`, or `2^8 − 2^4 + 1 = 0`
at `241`: a three-position rule), and the system is positional; at a generic prime the shortest representation of `2`, and of every small
integer, is a generic vector of a lattice of determinant `p` in dimension `N`, long and global, and every carry involves the whole string.
**The field half is the statement that all new carries are long**: the Gaussian heuristic for `L_ω` (§38), the absence of short vectors
(§55), the non-concentration of cosets (§53), in one phrase.

**The fold is the butterfly, with the carries.** By §73, `c(ω) = A(ω²) + ω·B(ω²)`; the inherited antipodal carry at level `n` becomes, after
the fold, the pair `(A, B)` with `A` and `B` each antipodally balanced in base `ω²` (positions `ω^{2m}`, antipode `ω^{2m+N/2}`), and the twist
is the twiddle condition `A(ω²) = −ωB(ω²)`, a carry between the two halves through the base itself. The representation count `r(v) = #{c :
c(ω) = v}` has additive Fourier transform `Π_m(1 + ψ(λω^m))`, the free layer of §261: the redundancy profile of the digit system is the
twisted free layer, Dirichlet-kernel-like when positional and a small unit when not (§§38, 47). The prize is not proved.

## 75. Pascal's triangle at 2 and at p, in the ζ-ary picture

**Pascal is the change of base from ζ-ary to π-ary** `[P]`. `ζ^m = (1 + π)^m = Σ_r C(m,r)π^r`, so a digit string `A` in base `ζ` becomes the string
`B_r = Σ_m A(m)C(m,r)` in base `π`: the binomial transform of harness o026sk, with the matrix `(C(m,r))` unitriangular. At 2 Kummer's theorem,
`v₂(C(m,r)) =` the number of carries when adding `r` and `m − r` in binary, makes the transform a *filtration*: the depth of the record is
`min_r (r + h·v₂(B_r))`, and the rows of Pascal modulo 2 up to row `n = 2^K` form the Sierpiński gasket of depth `K`, the tree of §33 drawn as
a triangle. At `p` the same transform is the same unitriangular matrix, but since `p > n` no entry `C(m,r)` with `m < n` is divisible by `p`:
**the first `n` rows of Pascal are solid modulo `p`**, Lucas's gasket begins at row `p`, beyond the horizon, which is §40's "a prime sees its
first digit at layer `p`" seen in the triangle. The ζ-ary string and its π-ary image are the same element either way; only at 2 does the
image carry valuations.

**The fold is Sierpiński's self-similarity** `[P]`. The fold squares the vertex, `ζ^{2a} = (ζ^a)²`, so on Pascal rows it is Vandermonde's
self-convolution, `C(2a,r) = Σ_iC(a,i)C(a,r−i)`; modulo 2 this reads `C(2a,r) ≡ C(a,r/2)` for even `r` and `0` for odd `r` (Lucas): row `2a` is
row `a` spread out by two with the odd positions empty, the butterfly of §73 on rows, and zooming the gasket out by a factor two is one fold.
Modulo `p`, rows below `p` have no scale-two self-similarity; their first self-similar scale is `p`.

**The annihilation carry in Pascal** `[P]`. `1 + ζ^{N/2} = 0` reads `Σ_r (C(m,r) + C(m+N/2,r))π^r = 0`: in base `ζ` the carry is local, two antipodal
positions, and in base `π` it is global, two entire rows summing to a representation of zero; local in one base is global in the dual base,
the carry ladder of §21. At `p` the local form survives (`ω^{N/2} = −1`) and the global form is an identity among units.

**Pascal entries are mean energies** `[P]`. `E_s|e_j(T_s)|² = C(N, j)` (§258). At 2, `v₂(C(2^k, j)) = k − v₂(j)`: the mean energy of layer `j` has
depth `k − v₂(j)`, the alive and dead layers of §§255, 257, the count `K` of unit layers. At `p` every `C(N,j)` is a unit: no dead layers, the count
is a unit, the mechanism is silent (§27).

**Two extreme rows.** Row `N/2` at 2 is the half turn: `C(2^{K−1}, m)` is odd only at `m = 0` and `m = 2^{K−1}`, the sparsest row, `−1 = 1 + π^{N/2} + …`.
Row `p − 1` at `p` is Fermat's exponent: `C(p−1, m) ≡ (−1)^m`, the fullest row, every entry a unit with alternating sign, which is why the
Fermat moment `Σ_s e_j^{p−1}` expands with unit coefficients and no sparsity. The vertex `−1` and the exponent `p − 1` are the two ends of
the same triangle, read at the two places. The prize is not proved.

## 76. The proof in the digit framing: one object, the imbalance of the window strings, and two statements about it

**The object.** A configuration `E` has, for each layer `r`, the digit string `A_r(E)`, the histogram of its `r`-subset sums on the positions
`m ∈ Z/N`; the record is the base-`ζ` number `Â_r(ζ)`. The `g` window functionals of a pencil point are integer combinations of records, so
each is a base-`ζ` number whose digit string `W_i(E) = Σ_r a'_{i,r}A_r(E)` is an integer combination of the histograms. **`E` pierces the point iff
its `g` window strings all represent zero.** Every string splits into its balanced part and its imbalance `Δ_i(E)(m) = W_i(E)(m) − W_i(E)(m + N/2)`
(the imbalance vectors of harness o026sk), and the record's value depends only on `Δ`: `Ŵ(ζ) = Δ̂(ζ)` up to the balanced part, which is zero.

**Step 1, exact piercing is balance** `[P]`. In base `ζ` over `Z[ζ]` the only carry is antipodal annihilation (§§263, 74), so `E` is exactly
pierced iff all `Δ_i(E) = 0`: `g` integer-linear conditions on the histograms, i.e. on polynomials of degree `≤ t` in the indicator of `E`.

**Step 2, the butterfly descends balance** `[P]`. Balance of a string at level `n` is balance of its even-position and odd-position
substrings at level `n/2` (positions `2m` and `2m + N/2 = 2(m + N/4)` are antipodal one level down), and for a periodic set the odd-frequency
substrings vanish identically (its locator is a polynomial in `q²`), so periodic sets descend with no condition; a twist leaves both halves
alive and ties them by the twiddle (§73). This is §262.3 in digit language, and the attack half is its bottom: at the last level one balance
equation on a short string remains, whose solutions are the ternary family `3^{N/2}/N` (§116), exactly.

**Step 3, modulo `p` the strings gain carries** `[P]`. A string represents zero modulo `𝔭` iff it lies in the polygon lattice `L_ω`, which is the
balanced sublattice plus the new carries (§74). So `E` pierces modulo `𝔭` iff `Δ̂_i(E)(ω) ≡ 0` for all `i`: the exactly pierced sets (`Δ = 0`) plus the
accidental ones, those whose imbalance, evaluated at the base `ω`, vanishes in `F_p`.

**Step 4, what is left: two statements about `Δ`** `[C]`.
  (E) *Balanced means periodic:* the configurations with `Δ_i(E) = 0` for all `i` are, after the descent, pullbacks of bottom-level families
      up to bounded twists (the Freiman step of §273; large families of solutions of integer-linear balance equations on subset-sum
      histograms are near-periodic).
  (F) *Unbalanced imbalances equidistribute at the base:* as `E` ranges over the `C(n,t)` configurations with `Δ ≠ 0`, the vectors
      `(Δ̂_i(E)(ω))_i ∈ F_p^g` hit zero no more often than `p^{1−g}` plus the resonant correction, i.e. the new carries of base `ω` are long (§74:
      the Gaussian heuristic for `L_ω`, no short vectors, non-concentration of cosets).
With (E) and (F): `#bad γ ≤ (periodic-plus-single-point census, exact, §116) + C(n,t)p^{1−g}(1 + o(1))`, the answer point follows, and the
attack half gives the matching lower bound. **That is the proof, and (E) and (F) are its two unproved lemmas**, the same two as in §§273–274,
now statements about one vector per configuration: its vanishing, and its value at the base. At 2 the lane measures `Δ` by its content and
proves the count law; at `p` `Δ` is measured by one residue, and the claim is that the residue is random unless the base is a radix. The prize
is not proved.

## 77. Correction: no Frobenius lift at 2 on the polygon's ring; and yes, §76 is the final form

`ζ ↦ ζ²` is not a ring map on `Z[ζ_{2^K}]` (it would send `−1` to `1`), no Frobenius lift exists on that ramified ring, and Buium's `δ₂` of §275 does
not exist there; the identification of `δ₂` with the alternating energy and the differential form of the count law are withdrawn
(framework §278). The fold acts on configurations and on `q`, as Graeffe, and the count law's quadratic identity is the off-diagonal
convolution of §255, which never needed a derivation. The octave equation and "harmonicity is periodicity" of §72 stand with the Graeffe
operator in place of a Frobenius; the `p`-derivation of §70 stands, `p` being unramified. None of this touches §76: balance, the butterfly
and the polygon lattice are what the proof skeleton uses, and (E) and (F) are its final form. The prize is not proved.

## 78. One record, two classes: the second layer never dies on a pair-free set

Split a configuration by the parity of its exponents and the ring splits with it, `Z[ζ_n] = Z[ζ_h] ⊕ ζ_nZ[ζ_h]`: a vanishing record at level `n`
becomes two relations at level `h` between the records of the two classes (framework §279). At layer 2 the odd relation is the product of
the two first records, a domain forces one factor to vanish, the balance theorem forces that class to be empty, and the set descends intact
one level down until it is too big to be pair-free there. So a pair-free set of size at least two never has a vanishing second record, at
any 2-power conductor, and by inversion duality never a vanishing `(e−2)`-nd one; layers `1` and `e − 1` are the balance theorem. The middle
layers have two-term relations and remain open; check A covers sizes up to 8. (E) for one record is proved at the four extreme layers. The
prize is not proved.

## 79. Two telescopes: the fold, for twist at most rung, and the rung, for everything

The fold telescopes exactly what §269 telescoped: conditions are conserved down the tower, the random terms fall geometrically, the
bottom is the finite ternary census, and everything with twist at most rung descends. Configurations with twist above rung never enter it,
and both open lemmas are about them. For those there is a second telescope (framework §280): relative to any `k` points of an agreement
set, interpolation is linear, so the remaining `g` agreement points must all lie in one level set of the ratio of residuals
`r_{S₀}(y) = −e¹(y)/e²(y)`; a pierced set is a `g`-fold coincidence of one rational function on torsion points, the bad `γ`'s at rung `g` are the
values with a level set of size at least `g` for some `k`-subset, and the rung telescopes by monotonicity, one more rung being one more point
in the same level set. (F) says the level sets are tiny for dense pencils at generic primes; (E) says the large ones over `Q̄` are unions of
cosets. The prize is not proved.

## 80. Shift and fold together: the chain

AIR is the shift, FRI is the fold, and for a 2-power polygon the subgroups form a chain, so the stabiliser of a set under rotations is the same
thing as the number of folds it survives without twist (framework §281): the two symmetries are one invariant, at every level, from the
horizon or from the singularity. For a pencil whose words share a frequency class modulo `M`, Burnside counts the bad `γ`'s as orbits of
pierced sets, and a witness with trivial stabiliser, every pair-free one, is discounted by `1/M`; for words in different classes the bad
`γ`'s form torsion cosets of `F_p^×`. Symmetry forces structure, exactly. The converse, that many bad `γ`'s force symmetry, is the inverse
theorem the plan still lacks. The prize is not proved.

## 81. Which stabiliser, and what a generic pencil is

**Three stabilisers, one chain, the antipode at its root.** The shift group `μ_n` acts on words by `f(x) ↦ f(ζx)`, on sets by `E ↦ ζE`, and on
the line's parameter by Möbius maps (§266). The stabiliser of a *set* is some `μ_{2^j}` and equals its periodicity depth (§281); its root is
the antipodal map: a set is stabilised by `−1` iff it is paired, `E = −E`, and a pair-free set has trivial stabiliser, since `E ∩ −E = ∅` and
`E = −E` cannot both hold. The stabiliser of a *pencil* is the largest `μ_M` such that both words are eigenvectors of rotation by `ζ_M`, i.e.
each word's frequencies lie in one class modulo `M`; its root is again the antipode: stabilised by `−1` iff both words have a definite parity,
which is the trichotomy of §§264–273, one-class (same parity), mixed (opposite parities), general (no parity, trivial antipodal stabiliser).
The stabiliser of the *bad-`γ` set* is the image of the pencil's stabiliser under the Möbius action: trivial action for one-class pencils
(bad `γ`'s are orbits of sets), `γ ↦ −γ` for mixed ones (the `±γ` of §265), cosets of a subgroup of `μ_M` in general. So yes, "they are antipodals":
the antipode is the first rung of every one of these chains, and the fold is the quotient by it.

**What needs which stabiliser.** The descent (§§262–271) needs none: the closure `E ∪ −E` is an agreement complement of the point whenever
twist `≤` rung, for every pencil, because agreeing off `E` implies agreeing off the larger set. The Burnside count of §281 needs the *pencil's*
stabiliser: only then does rotation carry witnesses of `γ` to witnesses of the same `γ`. The torsion-coset structure of the bad set needs the
pencil's stabiliser with different classes. (E) and (F) are about the *witnesses'* stabilisers being trivial (pair-free) while the pencil's
is arbitrary.

**Generic pencils.** A pencil is generic when its stabiliser is trivial and its spectrum is not close to any single class modulo any `M ≥ 2`:
dense syndromes with no arithmetic concentration, the Kronecker form of its Hankel pencil balanced. For such a pencil `f_i(−x)` is a
different word, the mirror of a witness is a witness of the *mirror pencil*, not of the pencil, and no orbit identification exists. Random
pencils are generic and safe by counting (expected bad `γ`'s `≈ C(n,t)p^{1−g}`); the attacks are at the opposite end, stabilisers `μ_{4096}` for
the two-term line and `μ_M` with different classes for the free-row pencils (one word a single frequency, hence an eigenvector of every
rotation). The prize's worst case is whatever lies between: pencils with trivial stabiliser but a large structured component, and the
inverse theorem of step 4 is the claim that their census is governed by the nearest symmetric pencil. The prize is not proved.

## 82. Torsion is what a scalar can kill: modules, the universal coefficient theorem, and the DFT over the integers

**Scalars that cannot divide.** A vector space is a module over a field, and in a field every nonzero scalar divides. A module over `Z` or over
`Z[ζ_n]` is the same thing with scalars that sometimes do not divide, and *torsion* is the set of elements some nonzero scalar kills. A lattice
inside a lattice of the same rank has a finite quotient; that quotient is torsion, and its order is a determinant. Everything the chain calls
a carry, a digit, a turn, a depth, is an element of such a quotient.

**The DFT over the integers is a lattice inside a lattice.** Over a field the DFT is a change of basis. Over `Z` the DFT of `Z/n` sends integer
words into the direct sum of the cyclotomic rings `Z[ζ_d]`, `d | n`, injectively, and the quotient is finite: the inverse transform divides by
`n`. For `n = 2^K` the quotient has order `2^{n−1}`, exponent `n`, and `n/2` cyclic summands (§282). It is built one butterfly at a time, and one
butterfly is a *Milnor square*: the group ring of `μ_n` is the fibre product of the group ring of `μ_{n/2}` (the fold) and the ring `Z[ζ_n]` (the
twist) over the ring `F_2[ε]/ε^{n/2}`, the first digit of the ramified ring. In words: a window string is determined by its fold and its
imbalance, and the only constraint between the two is that they agree in the first digit. The quotient of one butterfly is the `n/2` carries
of that level. For a domain of order `q^K` the same holds with `q`-adic carries, and for the field prime `p ∤ n` there are no carries: that is
what "smooth domain" means to a module. The DFT over `F_p` is the integral DFT with nothing lost.

**What a field sees of an integral complex.** The universal coefficient theorem says: homology after changing the coefficients from the ring
to a residue field is the integral homology reduced, plus the torsion of the degree below. The field cannot see the torsion directly, only its
shadow one degree up. For the DFT complex the shadow at `F_2` is the `n/2`-dimensional kernel of the mod-2 transform, the balanced-mod-2
words; at `F_p` there is no shadow. Two earlier attempts at this theorem (§§54, 57) were taken over `Z` with coefficients `F_p`, which is all
the places above `p` at once, and saw only Galois-invariant accidents. Taken over `Z[ζ_n]`, a Dedekind domain where the theorem holds, with
coefficients the residue field of *one* place, the Tor term is the torsion at that one place. That is the whole repair.

**One complex per configuration, three places.** The pencil's two syndrome rows on a configuration `E` form a `2 × g` integral matrix; the
complex is that map. Its kernel is exact piercing, true over `Q(ζ_n)` and hence at every place at once; its cokernel's torsion is the accidents,
place by place, with order ideal the ideal of `2 × 2` minors. The ramified place reads the `π`-adic valuation of the second elementary divisor,
which is the decoder's precision; a place above `p` reads whether that prime divides it, which is the orphan; the infinite place reads the
product formula, which is the Euclidean budget. The census at a prime is the Galois average over configurations of the number of places
above `p` in the support of this ideal. The exact half of the prize is "the kernel is nonzero only on torsion cosets" (Laurent); the field half
is "the torsion of a pair-free configuration is as random as the cokernel of a random matrix" (Cohen–Lenstra), and the random term
`p^{1−g}` is exactly the Cohen–Lenstra probability for a `2 × g` matrix.

**What the module does and does not do.** It separates, exactly and once, the part of the census that does not depend on `p` from the part
that does; it identifies the three places as three localisations of one ideal; it explains why Graeffe is the first digit (the gluing
congruence of the Milnor square) and why there is no Frobenius lift behind the higher digits (fibre products are not endomorphisms). It does
not count. Counting is equidistribution of the minors at `𝔭`, and that is the lemma (F) as before. The prize is not proved.

## 83. Two operations on one complex: pairs concatenate, twists quotient

**The split.** Every configuration is its paired part, the points whose antipodes are also in it, and the rest, which is pair-free. The
locator factors accordingly, and the syndrome matrix of the configuration is the syndrome matrix of the paired part, on a window longer by
the number of pair-free points, multiplied by the Toeplitz matrix of the pair-free locator. That is one line, and it is the whole tower.

**Pairs concatenate.** The paired part descends: its locator is a polynomial in `X²`, so its syndromes split into the even and the odd
coefficients of the words, and its complex is the diagonal of the two sub-pencils' complexes on the squared set. Modules have a reflex for a
diagonal: a short exact sequence of complexes and a long exact sequence of homology. It says three things. The exact kernel of the pairs is
the intersection of the two sub-kernels, a common `γ`. The cokernel of the pairs is an extension of the two sub-cokernels by a *link module*,
the quotient of `O²` by the two sub-kernels, which is finite exactly when both sub-pencils pierce exactly with different `γ`'s, with order ideal
`(γ₁ − γ₀)`: a twist is torsion of the link module. And when no sub-pencil pierces exactly, the link module is free and the torsion of the pairs
sits inside the torsion of the blocks. In valuations: the precision of the pairs at any place is the minimum of the two block precisions and
the depth to which the two block `γ`'s agree. Pairing selects torsion; it never adds any. The chord mass of a paired configuration is at most
that of any of its sub-pencil readings.

**Twists quotient.** The pair-free points act by a surjection whose kernel is the module of linear recurrences with roots at those points.
The complex of the configuration is the complex of its paired part followed by that surjection, so its kernel is the preimage of the
recurrence module and its cokernel is the cokernel of the pairs with the recurrence module killed. A configuration is pierced at a place iff
some word of the pencil has periodic-part syndromes that are a recurrence with roots at the pair-free points. With no pairs at all this is
Berlekamp–Massey; with no twist at all it is the common-`γ` descent. Killing a module creates torsion, and that is where accidents are made:
at the twist, by the quotient, never at the pairs.

**The tower, and what it says to the two halves.** Read from the top, a configuration is a word in two letters, pairs and twist, and the
second elementary divisor is computed by one rule per letter: minimum at a pair step, quotient at a twist step. A configuration that is pairs
all the way down has its accidents made of link ideals of exact sub-piercings at lower levels, which are torsion cosets; a configuration with
a twist at the top has its accidents made at the top. The first kind is the exact half and telescopes; the second is the field half and does
not. Concatenating random blocks gives a random matrix, so pairing leaves the Cohen–Lenstra term `p^{1−g}` unchanged; structure changes the
count only through exact sub-piercings, where a block costs nothing and the whole costs its link. The prize is not proved.

## 84. Links are pencils in reverse

**Three or more blocks.** With two sub-pencils the link module is finite and its order is one chordal distance, `γ₁ − γ₀`. With `ℓ` sub-pencils
it has rank `ℓ − 2` and its torsion has order the gcd of all pairwise chordal distances. A gcd is divisible by a prime only when every term is,
so the support of the link torsion is where *all* the sub-`γ`'s meet, `ℓ` points of the projective line coinciding, cost `p^{−(ℓ−1)}`, and the
depth at which they meet is the precision of the pairs. Nothing new is created at a pair step, at any number of blocks.

**The twist is a small matrix.** Take a configuration with `u` pair-free points and its closure by their mirror points. When the closure is
an error set of the whole pencil, each word has an error value at each mirror point, the Forney value, and the `u × 2` matrix of these values
is the link matrix. The configuration is pierced at a place iff that matrix has rank one there: all the evaluator ratios at the mirror
points agree, and the common ratio is the bad `γ`. For one mirror point there is nothing to agree, and every ratio is bad: the single-twist
theorem. For two, it is the link determinant. For `u`, it is the ideal of all `2 × 2` minors, the second elementary divisor of the link matrix,
exactly as the piercing itself is the second elementary divisor of the syndrome matrix.

**Reverse.** The piercing criterion is two words at `g` frequencies, rank at most one. The link criterion is two words at `u` points, rank at
most one. The DFT exchanges frequencies and points, and the two criteria are the same sentence read in the two domains. An exact twist is a
link matrix of rank one over the field of the polygon, which a one-class pencil never has (Theorem A of §273): its maximal witness is
symmetric, so its mirror points never agree.

**Four costs, one formula.** The probability that a random matrix with one side `2` and the other `m` has rank at most one at a prime is
`p^{1−m}` up to the constant `1 + 1/p − p^{−m}`. Top-level piercing is `m = g`; the twist on a jointly-good closure is `m = u`, which is the
`p^{1−u}` of §268 and is a generic count, not a bound in either direction; the twist on a singly-good closure is a vector, `p^{−u}`, and makes
no new `γ`; the `ℓ`-block link is `p^{−(ℓ−1)}`. A configuration is cheap exactly when its closure is jointly good, and the census of jointly
good closures down the tower is the exact half. The field half is the regime with no closure at all, where only the big matrix exists. The
prize is not proved.

## 85. Three pages read against the problem

**Modules.** Submodules of a module form a lattice under sum and intersection; the whole descent-and-twist calculus of §§83–84 is three
submodules of the syndrome space, the row space, the recurrence module and the polyphase splitting, and piercing is "two of them meet".
The recurrence module of the pair-free points is the graph of the sheet map on the recurrence module of their squares: choose a square root
of each point, multiply the coefficient by it. Over the ring of the polygon, torsion-free modules are sums of ideals and are free only when the
ideals are principal; the exact kernel of a pierced configuration is an ideal class, principal for every conductor up to `32`, not in general
from `64` on, where the class number is `17`. The `γ` is a point of the projective line regardless; its integral coordinates carry the class.
And the mod-2 group algebra is uniserial: its submodules are a single chain indexed by the order of vanishing at `1`. Depth is turns plus
position because each digit is a copy of that chain, stacked by the carries.

**The universal coefficient theorem.** Its homology form, over the ring of the polygon with coefficients at one place, says accident equals
`𝔭`-torsion of the syndrome cokernel (§82). Its cohomology form says the same torsion module, read through Ext, is the cokernel on the
parameter side, and the `𝔭`-torsion there is the bad `γ` itself, a point of the projective line over the residue field. The page's slogan,
torsion in one degree reappears in the next, is: the accident on the syndrome side is the bad `γ` on the parameter side. For `Z/2`
coefficients the page points to the Bockstein spectral sequence, whose `r`-th page detects the summands of order `2^r`; the Bockstein is the
carry from the first digit to the second, a record's content is the page at which its class dies, and the conjectured structure of the DFT's
torsion says the mod-2 kernel halves at every page.

**The DFT.** The key equation is the convolution theorem, and the `1/n` in the inverse is the torsion. The transform has order four and its
square is the inversion `x ↦ 1/x`, which is the real form, the Chebyshev words and the duality of the layers. The uncertainty principle,
support times support at least `n`, is an equality exactly for the picket fences, the cosets of subgroups, which on a 2-power domain are the
periodic configurations, the exactly pierced sets of every structured attack; on a prime-order domain there are none. So the exact half of
the prize is the census of the uncertainty principle's equality cases, and the smooth domain is the domain with the most of them. The
number-theoretic transform needs a root of unity and an invertible `n`: the field has both, the polygon's ring has the root and not the
inverse, and the difference is the carries. The page's recipe for multiplying large integers, transform, multiply, propagate carries, is the
digit picture of the chain.

**And the link minors.** Written with Forney's formula, a link minor at two mirror points vanishes iff the evaluator ratio of the closure takes
the same value at both. The link matrix of §84 and the level sets of §79 are one statement, and the exact census at a twist step is a count of
torsion points on the curves "same value of the ratio at two points", which is bounded uniformly in the degree. The curve changes with the
closure; the count over closures is still the cell. The prize is not proved.

## 86. Symmetry gives structure; the rest is counting

**Four facts about the ring, and they are the rigidity.** The vanishing sums of the polygon are generated by one antipodal pair. The first
digit is a chain. The carries are copies of that chain. Supports of a function and its transform interpolate between the subgroup sizes
(Meshulam, which is Tao's inequality on every octave). Everything the attacks use follows from these and from the two actions, shift and
Galois, whose orbits on a 2-power polygon are torsion cosets because the subgroups form a chain. The module framework proves this half
completely: a pencil with a symmetry has a bad set made of orbits, and its census is a Burnside average.

**The other half is not a module statement.** A pencil with no symmetry has no orbits to inherit, and the claim that its census is then the
random one is a count. Modules fix what is counted, over which sets, and which part does not depend on the prime; they do not count. The
two lemmas have their natural homes elsewhere: (E) is torsion points on the level-set curves of the evaluator ratio, (F) is square-root
cancellation of an exponential sum over pair-free configurations. Studying the domain's torsion alone cannot reach them, because that
torsion does not know the configuration; studying the configuration torsions alone cannot sum them, because they are indexed by subsets.

**A correction, because the framework made it visible.** (E) was written as "balanced means periodic". It is false in that form for dense
integer pencils: two words that are each a polynomial plus an error on a non-periodic set form a pencil without correlated agreement whose
exact witnesses are those two sets. Its census is two, harmless, but not periodic. What the proof uses is the count: no integer pencil
without correlated agreement has more exact bad `γ`'s than the periodic-plus-single-point families. That is an extremal statement in
characteristic zero; the structural form holds exactly for pencils with a symmetry, and only there is it needed.

**So, to the question.** Yes, the framework makes the exact half straightforward and intuitive, and it makes the two remaining lemmas
precise. No, it does not bypass them, and it says why nothing of its kind can: it produces structure from symmetry, and the lemmas assert
randomness from its absence. The prize is not proved.

## 87. The ω-base system is the additive circle, and a position has three angles

**Three readings of one position.** A position `m` of the polygon is an angle `m/n` on the unit circle at the archimedean place, a row of
Pascal's triangle at 2 (the binary digits of `m`, with no angle left, only a depth), and an additive angle `ω^m/p` on the circle `R/Z` at the
field prime. A digit string is read at each place as a number in the corresponding base, and its value is a closed polygon walk, a
valuation, and a point of the additive circle respectively. The antipode is the only carry at the first two places and it survives at the
third as the reflection `θ ↦ −θ`. The fold is the doubling of the angle at the archimedean place, Graeffe at 2, and squaring on the additive
circle at `p`, which is not a rotation: that is why the angle doubles only at 2, where it has become a depth.

**What the additive angle is.** It is the first `p`-adic digit of the vertex, the vertex being the root of unity in `Z_p` that reduces to
`ω^m`. The second digit is the Fermat quotient of the vertex; an accident is a coincidence in the first digit, and the second digit says
whether it lifts. At 2 the digits of a vertex are binomial coefficients and there is no Frobenius; at `p` the digits are produced by the
Frobenius, which fixes the vertex and computes its lift. The carries of base `ω`, the integer relations among the additive angles, are the
vectors of the prime ideal above `p` in the coefficient embedding: the polygon lattice of §38 modulo balance is that ideal, of determinant `p`,
and resonance is the ideal having a short vector, which at Goldilocks is the radix relation.

**Two circles at `p`.** The window values live on the additive circle; the fold-plane angle of §§170–171 lives on the multiplicative circle,
where it is a fair dart. The Gauss sum is the correlation of the two, and the field half is the statement that they are independent: the
polygon angle is rigid, the additive angle is pseudo-random, and (F) says the additive angles of the window values of pair-free
configurations equidistribute. This is literal only where the telescope bottoms out, at the small levels of the answer point, where the
configurations are the sheet patterns of a polygon with a few hundred vertices and the needed cancellation is square-root; at the top the
random term is already astronomically small and the statement is not about distribution at all. The prize is not proved.

## 88. Average over the primes, and the resonance integer

**The budget works on average.** At a single prime the Euclidean budget is useless: a configuration has far more archimedean mass than one
prime needs, so nothing stops it from being pierced there. But a nonzero algebraic integer of `H` bits has at most `H/252` prime factors of
`252` bits, and the window of admissible primes holds `2^{229}` of them. Summing the accidental count over the window and dividing, the average
prime sees, at the level where the rung is two, at most `2^{27}` accidental witnesses of a fixed integer pencil, so all but a `2^{−93}` fraction
of the admissible primes keep the answer point's margin. The bad primes are the resonant ones, whose prime ideal has too many short vectors
against the records: resonance now has a density. This is the attack half made robust, the lower bound of the two-sided prize holding at
almost every prime. It is not the safety half: a general pencil changes with the prime and cannot be averaged, and from the level where the
rung is four the configurations outnumber the primes and the budget of one minor cannot see the rung.

**One integer per level.** The product of the rung-two minor over all sheet patterns of a level is the norm of an element of the group ring
of the sheet cube, and its norm down to `Z` is one integer, the resonance integer of the level. A prime has an accidental witness at that
level iff it divides that integer. So (F) at a level, for a specific prime, is "the prime does not divide one number", of `2^{143}` bits at
level 256; the averaging theorem is the trivial bound on how many primes of the window can divide it. Its 2-adic part is the depth sum of the
family, its odd part is all the accidents, and its structure is the structure of the minor in the Walsh basis of the cube, where the
integral transform is the Walsh–Hadamard transform with the same butterfly torsion as the polygon's.

**Where the two ideas stop.** Beyond the covered levels the proof needs two minors to be divisible by the same prime no more often than
independent chance, which is the gcd of values of two coprime polynomials at torsion points, which is the Fitting ideal, which is (F). And
the top level is not a distribution question at all: the random term there is `2^{−10^6}`, and what is needed is that the lacunary product
`(X^d + γ)Λ_E` has no pair-free solutions, an algebraic statement that nothing in the chain reaches. The prize is not proved.

## 89. Three pictures: the tree, the pizza, the needle; and what resonance means

**The Pythagoras tree is the tower.** At every node a string splits into its fold and its imbalance, and the energies make a right triangle:
Parseval is the area conservation of the Pythagoras tree. A periodic string is a stick, all area in the fold branch for as many levels as its
period, and the length of the stick is the periodicity depth. An accident is the right angle, all area in the imbalance leg; the lane's depth
is how close to a right angle the node is, 2-adically, and at the field prime the angle is a fair dart. The integral tree has no `1/√2`, so
each butterfly coarsens the lattice by a factor `2`, and the torsion of the DFT over `Z` is one factor `2` per internal node of the tree:
`2^{n−1}`. The carry conjecture reads as one cyclic summand per node, of order two to the height of the node.

**The pizza theorem is fold-then-Nyquist.** Its proof pairs antipodal slices, which kills the part of the radius that is odd under a half
turn, the twist, and then applies band-limited cancellation to what remains, a degree-two harmonic against the sign character, which works
whenever the number of cuts exceeds four. The balance theorem is the same mechanism at the top character; the pizza theorem is it at the
bottom one. Where the pizza theorem fails, at four cuts, the harmonic reaches the Nyquist frequency, and that is the bottom of the tower,
where the balance equation has its genuine solutions, the ternary family. The attack half of the prize is the regime where the pizza theorem
fails.

**The needle is the pencil in syndrome space.** Modulo the code a word is a point of a space of dimension `t + g`, a unit error at a vertex
is a point of the rational normal curve, and a `t`-close word is a point on a `t`-secant plane of the polygon's points. The pencil is a line, a
bad `γ` is the line meeting one of the planes, and the random term is Buffon's needle: the chance that a random line crosses a fixed plane of
codimension `g`. The shift is a torus acting on the curve, the polygon is an orbit, and the attacks are the lines that are eigen-lines of a
subgroup, threading `2^{124}` planes. The inverse theorem says a needle that threads many planes of a torus orbit is itself torus-symmetric.
Dvir's method does not carry over; the degrees are too high and the set too thin.

**Resonance.** Two periodicities coherent, so phases lie on a lattice and a character sum does not cancel. The problem has three kinds: the
configuration coherent with the tower (a stick, the exact half, completely described), the polygon coherent with the additive circle (a
radix prime, the failure mode of the field half, now with a density bound), and the needle coherent with the arrangement (the attack). The
prize is the claim that the third kind never happens without the first, at a prime free of the second. The prize is not proved.

## 90. One level, one digit: the carries of the DFT computed

**The recursion.** A word has every spectral value divisible by `2^r` iff it is balanced modulo `2^r` and its half, one level down the tower,
has every spectral value divisible by `2^{r−1}`. The proof is two lines of the Milnor square: the top component vanishes modulo `2^r` iff the
two halves agree modulo `2^r`, and then the fold is twice the half, and dividing by `2` costs one digit. Each level consumes one digit and
leaves one free digit, so the count is `2^{h + h/2 + … + h/2^{r−1}}`, and from the counts for every `r` the group is read off: one cyclic
summand of order `n/d` per basis vector of each proper component `Z[ζ_d]`. The number of summands of order at least `2^r` is `n/2^r`, which is
the halving at every Bockstein page. The same two lines work at any prime power and the coprime parts split, so the torsion of the
integral DFT of a cyclic group of any order is known: each proper cyclotomic component reduced modulo the number of levels above it.

**What the kernel is.** The relations modulo `2^r` are generated by the coset indicators of the 2-power subgroups, a coset of the subgroup
of order `2^s` weighted by `2^{r−s}`: the deeper the subgroup, the cheaper the coset. Modulo `2` this is Lam–Leung, the antipodal pair; modulo
`2^r` it is Lam–Leung with an ultrametric price list. The subgroup norm of order `2^s` realises a class of order exactly `2^s` in the
carries, and the trivial character's is the one of order `n`.

**Two warnings.** The isomorphism is of groups, not of modules under the shift: already at `n = 4` the shift glues the summands. And the
theorem is about the domain alone; it closes the domain's torsion and says nothing new about the torsion of a configuration against a
pencil, which is where the two lemmas live. The prize is not proved.

## 91. The configuration torsion: what it is, and how it moves

**What it is.** One finite module per configuration and pencil: the torsion of the cokernel of the two syndrome rows. Its order ideal is the
ideal of `2 × 2` minors of the syndrome pair, its support is the set of places where the configuration is pierced, and its `𝔭`-rank is the
piercing dimension: none, one bad `γ`, or every `γ`. For a monomial pencil the minors are skew Schur functions of two-column shapes
evaluated at the points of the configuration, and at rung two the torsion is one Schur value, of the partition whose columns are `t − b` and
`t − a + 1`. Schur values at roots of unity are classical: a full subgroup gives `0` or `±1`, so subgroups have no accidents, and a union of
cosets factors over Littlewood's quotient, which is the polyphase descent of §83 in the language of partitions.

**Across the places.** The module is the sum of its primary parts: content plus precision at `2`, the order of the accident at each odd
place, all of them adding up to the archimedean size. Galois permutes the places and the configurations together; the shift, for a
symmetric pencil, permutes configurations and keeps the module.

**Across the fold.** Torsion is created at twists and selected at pairs. When the band is shorter than the period, every residue class of the
band is a sub-pencil of rung at most one, every sub-pencil pierces, and the torsion is pure link torsion. The answer point is this
resonance: the rung there is one more than the period of the attack family, so the band catches one surviving frequency per class, the
periodic configurations pierce for free, and the census is a binomial coefficient.

**Along the rung.** Wider bands have more minors and fewer supported places: a decreasing filtration. At rung one everything is pierced;
in the code-free limit the support is where the complement of the configuration lies in one level set of the ratio of the two words. The
attractor of the filtration is the level-set census of the pencil's own ratio.

**Dynamics.** Piercing at a column pair is a cross-ratio equal to one; depth is its distance from one. The fold squares the cross-ratio to
leading order, and squaring a `1`-unit adds to its distance from one the smaller of that distance and one turn. So the depth, in turns,
doubles until it reaches one turn and then grows by exactly one turn per fold: slope two, then slope one, the kink at the first turn. The
attractor is one, reached at one turn per fold, and the exact accidents of the tower are the `2`-power roots of unity among the cross-ratios:
`−1` is pierced now and trivial after one fold, a primitive `2^j`-th root is `j − 1` folds from an accident, and depth at a lower level is
distance to the corresponding torsion point. At the field prime the angle has no dynamics, but the domain does: the squaring map on the
multiplicative cycle has the `2`-Sylow subgroup as the basin of `1`, with the polygon at its top, and the odd part as its cycles. The prize is
not proved.

## 92. Why it is hard, and arcs

**The difficulty.** Four bits of margin, so nothing may be lost. The accidents that matter live where the configurations are as many as the
field elements, the square-root barrier. The polygon is a tiny subgroup of a huge field, where Weil is silent. The quantifier is over all
pencils, and a pencil over the field has no characteristic zero. And the dichotomy is sharp, exact symmetry or nothing, which means the
proof has to be an identity, not an estimate.

**The shape of the problem.** For each `γ` the compatible locators form the kernel of a linear matrix pencil, and `γ` is bad when that kernel
meets the finite set of degree-`t` divisors of `X^n − 1`. That set has one structure, the torus, and its points are torsion points, so the
exact half splits into: which torus cosets lie in the determinantal variety (an identity, provable by algebra; the periodic families are
the known answer), and how many isolated torsion points it has (the pair-free witnesses, where general theorems are hopeless and the
specific shape of the minors, Schur functions, is the only handle).

**Arcs.** The records of an arc of the polygon are Gaussian binomials at `ζ`. Their valuation is Kummer's carry count with ultrametric
weights: a carry into binary position `b` costs `2^{b−1}`, a carry into the top position costs half a turn, and the record is a unit exactly
at the Lucas layers. Every factor is a cyclotomic unit times a power of `π`, so an arc has no vanishing record at any layer and no accident at
any odd prime. Every configuration is a union of arcs, and its records are the convolution of the arcs' Gaussian binomials with the arc
starts as phases. So all odd torsion of a configuration is made by the convolution, exact vanishing is a tie among minimal terms, and the
pair-free exact witnesses are exact cancellations among `q`-binomial products at a root of unity. That is the form in which I would attack
the middle layers and the field half: closed forms for the atoms, cancellation for the rest. The prize is not proved.

## 93. Two arcs, and the gap

**One gap, one polynomial.** Two arcs with a gap between them have records that are the `q`-Vandermonde sum of the merged arc with each
term twisted by a power of the gap phase. When the gap is zero the sum closes and the arcs merge; otherwise the phase breaks the summation,
and that breaking is the only source of odd torsion in the configuration. For fixed lengths and layer, the record is a polynomial in the gap
phase of degree at most the shorter length, so at most that many gaps have a vanishing record, and at most that many gaps have the record
divisible by a given prime: a bound that holds at every prime, resonant or not, the first of its kind in the chain, far from the expected
count but uniform.

**The fold on an arc.** Squaring an arc shorter than a half circle gives an arc, and the `q`-binomial at `q` becomes the same `q`-binomial at
`q²`; the fold doubles the depth of every record exactly. Arcs shorter than a half circle are shallower than half a turn at every layer;
the half circle is at least half a turn deep at every layer, the top carry appearing exactly when the arc closes on the antipode of its
start. That is where the half-turn law comes from.

**Many arcs.** A configuration with `r` arcs of given lengths is a point of a torus of `r − 1` gap phases, a torsion point, and its records are
polynomials of known degree on that torus. The exactly pierced configurations of a profile are torsion points on a variety of bounded
degree, so their number is bounded independently of `n` (two arcs: a degree; three: Beukers–Smyth; more: Aliev–Smyth) unless the variety
contains a torsion coset, which is a repeating-gap structure, a periodic sub-pattern. The periodic witnesses of the attacks have the most
arcs there are, arcs of length one, so the arc basis is blind exactly where the attack lives: arcs and combs are Fourier duals, and the
inverse theorem says an exact witness must be a comb. The prize is not proved.

## 94. The heart, in general

**What is left after the fold.** Pairs descend; the new witnesses at every level are pair-free, transversals of the antipodal pairs, and
their fold covers the lower polygon, so the induction is blind to them. The heart is a top-level statement about an arbitrary pencil over
the field, and nothing in it can use characteristic zero.

**Its shape.** Pair-free piercing is the norm of the error word to the folded polygon vanishing at every point: `h` quadrics in the `h`
coefficients of the polynomial, with exactly `2^h` solutions, all rational, one per sheet pattern, Bezout sharp. The further condition, `g`
more zeros, is the key equation; its dual form says the syndrome series is a multiple of the agreement locator, the two locators of a
transversal and its opposite being inverse series of each other. For each `γ` the admissible locators are the degree-`t` part of a rank-two
module with two Berlekamp–Massey generators, the last two convergents of a continued fraction that moves with `γ`; the union over `γ` is a
scroll of degree `g` and codimension `g − 1`; the witnesses are the points of that scroll among the divisors of `X^n − 1`. A sheet flip
multiplies the locator by a Blaschke factor, additive to first order at `2`, which is why the lane has linear algebra, and multiplicative at
the field prime, which is why the field half has none.

**The residue.** One count: the points of a degree-`8193` scroll among the squarefree divisors of `X^n − 1` with no antipodal pair of roots,
at most `2^{128}` unless the scroll is torus-symmetric. The scroll has a degree and the divisor set has a torus, and no theorem relates them.
Everything proved in this chain sits on one side or the other: Burnside and Laurent on the torus side, prime averaging and Schwartz–Zippel
on the degree side. The prize is not proved.

## 95. Lines and circles, and what the standard theorems say

**The relationship you expect is there, exactly.** In the prize's fields the circle is split: it is the multiplicative group, the torus of
the Weil representation, with the polygon as its `2`-power torsion and, dynamically, the preperiodic set of `z ↦ z²`. The parameter `γ` lives
on the projective line, which contains the circle. A rotation of the polygon leaves every pencil's bad set unchanged, and for a symmetric
pencil it rotates `γ`, so the bad set is a union of cosets of the circle inside the line: circles on the line. The inverse theorem asks whether
a large bad set must be a union of circles; the Cayley transform of the lane is the same line-to-circle map, with the accident at `−1`.

**Which theorems fit.** The circle method: major arcs are the torsion cosets, computed exactly; minor arcs are (F), a Weyl-sum bound over the
sheet cube, and the missing piece is a mean value theorem for symmetric-function Weyl sums. Weyl and Myerson: at a fixed level, as the
prime grows, the additive angles of the polygon equidistribute because a nonzero algebraic integer has finitely many prime factors, so (F)
is a theorem in the limit; the prize couples the prime to the level, and the averaging of §88 is the effective form. The replica identity:
every moment of the records over the sheet cube is a symmetric function of the folded points, the second moment is the record of the fold,
and the accidental count at a bottom level is a `(p − 1)`-th moment, which determines it exactly when the cube is smaller than the prime.
Furstenberg and sum–product: the sheet locators are the subset products of fixed units in the truncated polynomial ring, and (F) says they
avoid an additive subspace as a random set would. Renormalisation: the fold is the group, the periodic parts are relevant, the pair-free
parts irrelevant, one turn per fold is the exponent, and the answer point is where the irrelevant operator is marginal.

**Which do not.** Weil on a subgroup below `√p`, Guruswami–Sudan beyond Johnson, Gowers norms at degree `t`, Dvir without a low-degree
vanishing polynomial. The residue stands as in §94. The prize is not proved.

## 96. A prediction tried: linearise the cube by its odd moments

**The prediction.** The locator of a sheet pattern is the square root of the folded locator times the exponential of the odd power sums,
and the odd power sums are linear in the signs. So the sheet cube maps linearly, and injectively, into the space of odd moments, the pierced
patterns are the preimage of a variety of codimension `g`, the Fourier transform of the cube's image is a product of cosines, which is the
free layer of §270 with its polynomial named, and the Fourier transform of the variety is the Weil kernel. The elegant technique would be
Plancherel plus Deligne: main term the random count, error controlled by square-root cancellation on the variety.

**The trial.** The error is at most the square root of the cube's size times the largest Fourier coefficient of the variety. Perfect
square-root cancellation on the variety gives `p^{(h/2 − g)/2}`; the main term needs `2^{h/2}p^{−g}`. The gap is `2^{63h}`. The cube has `2^h` points
in a space of `p^{h/2}`, a density of `2^{−127h}`, and Fourier analysis cannot count the points of a set that thin on any variety, however
well the variety behaves. The technique is dead on arrival, and the computation says why: the hardness is not in the variety, it is in the
thinness of the set of configurations. For words with arbitrary error values the set is the whole space and the count is trivial.

**What survives.** Distinct sheet patterns have distinct odd moments, and the odd moments are the twist. The attack mechanism in one
sentence: one frequency class modulo the period kills every polyphase sub-pencil but one, so periodic sets need no link, and a band shorter
than the period gives the survivor rung one, so every periodic set is a witness. And the smallest form of the inverse theorem, with no `γ`
and no cube in it: a quadric in record space that contains a positive fraction of the divisors of `X^N − 1` must be invariant under the
torus. That is the next prediction to try. The prize is not proved.

## 97. What one must understand to read the proof

**Five objects.** A configuration and its locator; the syndrome pair and its `2 × 2` minors; the records as base-`ζ` numbers with the
subset-sum histogram as digits; the sheet cube of pair-free patterns; the parameter line with the circle acting on it.

**Four operations.** The fold, which is the quotient by the antipode and splits a pencil into two with the same `γ`; the twist, which is a
link, a recurrence module, a Blaschke factor; the carry, which is one antipode at the archimedean place, Pascal's triangle at `2`, and the
prime ideal at `p`; and the orbit, which is what symmetry does to a bad set.

**Three counts.** Burnside for symmetric pencils, exact. Cohen–Lenstra for the four matrices, heuristic, with the budget averaged over primes
making it a theorem at the bottom levels for almost all primes. The replica identity, exact, which says the moments of the sheet cube are
symmetric functions of the fold and the accidental count is a `(p − 1)`-th moment.

**Two statements.** (E): no pencil without correlated agreement beats the symmetric census; its smallest form is that a quadric containing
a positive fraction of the divisors of `X^N − 1` is torus-invariant. (F): at the levels where configurations are as many as field
elements, pair-free witnesses are no more frequent than chance; proved in the limit, proved for almost every prime at the bottom, open for
a given prime and for general pencils.

**One obstruction.** The set of configurations is thin: `2^h` sheet patterns in a moment space of `p^{h/2}` points. Every analytic method
fails on that thinness, every algebraic method sees only the torus, and the two have no theorem in common. Framework §297 has the table.
The prize is not proved.

## 98. Regular means commuting with the fold

**How far the regularity goes.** The smooth domain is the domain on which one operation, squaring, halves everything at once: the group,
the code at its rate, the words, the pencils with their parameter, the group ring through the Milnor square, the carries one digit at a time,
the records by Graeffe, the uncertainty principle along the chain, the orbits of the shift. Every function on the domain and every module
over its group ring inherits this, and for every one of them the chain has an exact theorem. Ideals apply directly in five places, all
proved: the relation ideal is the antipode, the prime ideals are the places where configurations are pierced, the carry ideals are the
weighted subgroup norms, the Fitting ideals are piercing and linking, and the folding ideals of the group ring, the isotypic components of
subgroups, are where the attacks live. The code is an ideal, the error spaces are spans of group elements, the two bases are mutually
unbiased, and every sum of the two is direct, so the family the line must avoid is perfectly uniform.

**Where it stops.** A configuration is a subset, not a function, and a subset commutes with the fold only through the norm of its
indicator, which sees the pairs and loses the rest. The configuration space is a cube bundle over the tower: a base of folded multisets,
on which all the regular structures act, and fibres that are sheet cubes, on which nothing acts but the flips. Both lemmas live in the
fibres. The intuition that the domain is the most regular object in mathematics is correct and complete, and it is exactly why the exact
half is done; the prize quantifies over subsets and over all lines, and a subset of a regular object has no regularity of its own. The
same is true of cap sets, sum-free sets and Freiman's theorem: symmetry names the extremals, and proving them extremal takes another
idea. In the language of ideals the inverse theorem reads: the only lines with many witnesses are, up to a negligible census, the lines of
the folding ideals. That is the right statement, and it is open. The prize is not proved.

## 99. Residue fields, irreducibles, necklaces and zeta functions

**Three residue fields.** The exact half lives at the generic point, in `Q(ζ_n)`; the digit calculus lives above `2`, where the residue field
is `F_2` and the local ring is a fat point whose nilpotents are the carries; the prize is stated above `p`, in `F_p`, where piercing is a
statement in the residue field and the bad `γ` is a residue-field point of the parameter line. A configuration is a closed point of the
configuration scheme, its residue field is its field of moduli, and the rational points, the configurations stable under every Galois
dilation, are the unions of shells: the attacks are the rational points.

**One map, two domains.** On exponents the Frobenius of `F_2` is doubling. For odd `n` doubling is a permutation, its cycles are necklaces,
each necklace is an irreducible factor of `X^n − 1` over `F_2`, the prime `2` is unramified, Frobenius lifts exist, and there is no fold. For a
`2`-power doubling is a contraction to zero, its paths are the fold tree, `X^n − 1` is `(X − 1)^n`, one fat point, the prime `2` is totally
ramified (Eisenstein, which is Gauss's lemma), and there is no Frobenius lift. Each domain has one of the two structures, never both. The
smooth domain traded the Frobenius for the fold, and that trade is the whole shape of the chain.

**Necklaces on a chain.** Shift orbits of configurations are necklaces; the Möbius function of the divisor chain of `2^K` has one nonzero
step, so inversion is a single difference and the census by stabiliser is "all minus one fold down", level by level: the telescope.

**Zeta functions.** The polygon scheme's zeta function is the product of the cyclotomic Dedekind zetas with `K` Euler factors at `2` removed
by the gluing; the configuration scheme's is a product of Dedekind zetas of fields of moduli. Both are blind to the nilpotents above `2`,
which is everything the lane computes, and neither sees the configurations as anything but closed points. Every zeta function in the
problem is a known object; the difficulty is a thin subset of rational points, which no zeta function counts. The prize is not proved.

## 100. What the fold is, in nine theories

**A square root.** The norm to the folded polygon is a sum of hyperbolic planes, its Clifford algebra is a matrix algebra on a spinor
space whose weight basis is the sheet cube, the position operator is a Dirac operator whose square is the folded position, a sheet pattern
is a polarisation, a configuration is a coordinate Lagrangian, its records are the characteristic polynomial of the Dirac operator on it,
a flip is a Pauli conjugation, the Blaschke factor is the ratio, the replica identity is a spinor trace, and the window is a transfer matrix.
This is the language for exact identities on the cube.

**The operator `U_2`.** On `q`-series the fold is Atkin's `U_2`; its 2-adic spectral theory, slopes as Newton polygons of its characteristic
series, has explicit answers (Buzzard–Calegari) that are carry counts. The lane's turns are slopes of the fold and the arcs' depth
profile is a carry count. Whether they coincide with a known slope sequence is a finite check worth making.

**Doubling.** The polygon is the backward orbit of zero, paired configurations are full fibres, the Galois dilations are the maps `×u`, and
the attacks are the sets invariant under both. Furstenberg rigidity is the shape of the inverse theorem; its effective form by sum–product
works on odd domains, where doubling is a permutation, and not on `2`-powers, where it is nilpotent and the tower is the substitute.

**The shift.** On binary exponents the fold drops the top bit, periodic sets are cylinder sets, pair-free sets are sections, and the
structured-but-not-periodic configurations are the automatic ones, Thue–Morse first: the test family for exact witnesses beyond combs.

**A Kummer extension.** Each level adjoins a square root; the swap is the Galois involution; the norm is the form above; Washington bounds
the odd parts of the ideal classes of exact kernels along the tower.

**No odd geometry.** The discriminant of every sub-polygon is a power of `2`, so configurations have no odd arithmetic of their own; odd
accidents are relations between the pencil and the points, never properties of the points.

The FFT butterfly, Graeffe, and the `Z_2`-tower are the three the chain already runs on. The prize is not proved.

## 101. The `U_2` check

**The sequences do not match.** Buzzard–Calegari's slopes of `U_2` on weight-zero forms are `1 + 2v₂((3n)!/n!)`, which is `4n + 1` minus twice
the digit sum of `n` plus twice the carries of `n + 2n`: unweighted Kummer carries on a line. The arcs' depth profile is Kummer's carries of
`j + (t − j)` with the carry into position `b` weighted by `2^{b−1}`, the `π`-adic Kummer theorem: in turns, half for the top carry, a quarter
for the next, so arcs are shallower than half a turn. Different additions, different weights; the lane's turns are not the slopes of `U_2`.

**The mechanism does.** Their proof factors the operator as unipotent-mod-two times diagonal times unipotent-mod-two and reads the slopes
off the diagonal because its entries are distinct: no ties. Ours is the same shape: the sheet flips are unipotent modulo two, the arcs are
the diagonal, the profile of a configuration is the tropical sum of its arcs' profiles when the minimal term is unique, and a tie always
gains because the residue field has one unit, so equal-valuation terms cancel at least one digit. That is the tie lemma, and symmetric
configurations always tie, which is why accidents are symmetric. The precedent confirms the digit calculus and closes the identification
with `U_2`. The prize is not proved.

## 102. The mechanism at work: digits below a turn are parities

**Why the lane's models are true.** In base `π` the digits are `0` and `1`, and two ones make a `2`, which is a unit times `π` to the turn: a
carry jumps a full turn. So below one turn there are no carries at all, and every digit of a sum is the parity of the number of summands
with a one there. That is the carry-free model, and the one-turn lemma is where the first carry can land. The digits of a root of unity
below a turn are its Lucas pattern, the binary sub-patterns of its exponent.

**The first digit** of every record is `C(t, j)` modulo `2`, because every vertex is `1` modulo `π`: a unit at the Lucas layers, zero elsewhere,
whatever the configuration.

**The diagonal and its ties.** Write a configuration as arcs; its record at a layer is a sum over the ways of splitting the layer among the
arcs, each way a unit times `π` to the sum of the arcs' Kummer profiles. The valuation is the minimum unless the minimal ways are even in
number. A two-term tie gains exactly the `2`-adic distance of the phase difference from the half turn: one for an odd difference, at most
half a turn for any difference that is neither zero nor a half turn, a full turn when the phases coincide, everything when they are
antipodal. That is the half-turn law with its reason. Symmetric profiles always tie, so symmetric configurations are always deeper than
their diagonal, which is why accidents are symmetric.

**The second digit** is explicit: a sum over the minimal splittings of the second digits of the units, which are Lucas parities of the
phases and a fixed parity of the cyclotomic factors. It is affine in the arc starts modulo `2`: the forces, derived for every profile.

**What remains.** A vanishing record needs every digit below a turn to vanish, `h` parity equations on the profile and the starts, the first
two now written down. The pair-free conjecture at the middle layers is the claim that no pair-free set satisfies them all. At an odd
prime none of this exists: many units, no gain at ties, no digit addition. The prize is not proved.

## 103. Ternary digits

**At the field prime they count, they do not calculate.** Every antipodal pair of the polygon is in one of four states; the pair state
descends, and the other three make a ternary digit per base point, the layer-one imbalance. The locator of any configuration is the folded
locator of its pairs, times the square root of the folded locator of its twist's support, times the exponential of the signed odd moments
of the ternary string; and the odd moments vanish exactly when there is no twist. The ternary moment map is linear, its Fourier transform
is a product of `1 + 2cos`, the free layer with the digit zero allowed, and the bottom family of the attack, `3^{N/2}/N`, is the ternary cube
at rung one modulo rotation. But a ternary cube is as thin in moment space as a binary one, so Fourier counts nothing, and in base `ω` the
digit set `{−1, 0, 1}` is redundant and non-positional with a residue field of `p − 1` units: ties do not gain and no carry jumps. A counting
device, not a calculus.

**At the ramified prime of a `3`-power domain they calculate.** Replace the polygon by `μ_{3^K}` and the prime `2` by `3`: three sheets per base
point, the fold `x ↦ x³`, the three-term coset sum as the only relation, carries that jump a turn of `2·3^{K−1}`, digits that add modulo three
below a turn, first digit `C(t, j)` modulo three, arcs whose depth is Kummer's carries in base three weighted by `2·3^{b−1}`, a top carry
worth a third of a turn, and ties that gain only in threes. At a general prime `q` the weights are `(q − 1)q^{b−1}`, the top carry is a `q`-th of
a turn, and only `q`-fold ties gain. The `2`-power domain is the extreme: two sheets, pair relations, and the only residue field where every
two-term tie gains. That is why its calculus is the most rigid, its accidents are pairs, and its half-turn law is the sharpest. The prize
is not proved.

## 104. Binary and ternary

**One pair, one butterfly.** A pair of antipodal vertices carries two bits, present or absent on each side. Their sum is the count, `0`, `1`
or `2`; their difference is the ternary digit, `−1`, `0` or `1`; and the count and the digit have the same parity. That butterfly on two bits is
the whole correspondence: binary is the sheet, ternary is sheet-or-absent, and the fourth state, the full pair, is the one the fold
removes. The ternary cube is the union over twist supports of binary cubes.

**Two towers.** Iterating fold and imbalance without twiddles gives digit sets that grow, `2, 3, 5, 9, …` values, and the `k`-fold imbalance at
a base point is the sum over its fibre weighted by Thue–Morse, the all-ones Walsh character of the bits: zero on a full fibre, maximal on the
Thue–Morse set, which is the configuration twisted at every level. Iterating with twiddles gives the records, the DFT on the fibres. The
two towers coincide at the first level, differ from the second, and agree modulo `π` at every level, because every twiddle is `1` modulo
`π`: the Walsh picture of a configuration is the first digit of its record picture.

**One carry.** In the uniformiser, `1 + 1` is a carry that climbs one turn; in the vertex, `1 + 1` is a `+1` here and a `−1` at the antipode. Both
are `2 = 1 − ζ^h`: a turn is the antipode. Binary is the positional reading, ternary the cyclic one, and the fold is the change of base
between them. At the field prime the two readings fall apart, since there is no uniformiser, which is why no digit step crosses from `2`
to `p`. The prize is not proved.

## 105. Two weights, and the third record

**Rotation cuts a quadric into weights.** A record of layer `j` is multiplied by `ζ^j` when the set is rotated. A product of two records is
one weight, the sum of the layers. The difference of two such products, of weights differing by `d`, vanishes on a free orbit at either no
point or exactly `gcd(d, N)` points, unless both products are zero. A pair-free set has no symmetry, so its orbit is the whole polygon, and
the fraction of pair-free sets where the two products agree is at most `gcd(d, N)/N`. At conductor `16` the bound is attained: differences of
`1`, `2` and `4` really do vanish `1`, `2` and `4` times on some orbit.

**The far pencils.** Two frequency classes, each a single monomial, meet when one minor of four records vanishes. If the monomials sit within
two places of either end of the locator, those records are the extreme ones, which a pair-free set never kills. The fraction is then at most
the orbit bound, and at most `2^{−4}` when the offset is not divisible by `N/8`.
Equal weights are the other case: agreement at one point of an orbit is agreement on the whole orbit, a union of circles, and that is what
remains of the two-class count.

**The third record.** Its first digit is the binomial coefficient `C(t, 3)` modulo `2`, odd exactly when the size is `3` mod `4`, so for those
sizes the record is a unit. A zero in the other sizes splits into the two parity classes. A class of size one or two cannot occur: it would
force a second record to vanish on a set large enough that the second record is nonzero. Both classes therefore have size at least `3`, and
each still has a nonzero third record. The zero has become a ratio, the third record over the first on one class equal to the second record
of the other. Three roots of unity sum to length `1` only when two of them are antipodal, so a pair-free triple sum is never a torsion unit;
it can still be a unit, `1 + ζ₈ + ζ₈²` has norm `1`, and the ratio is not forbidden by that. No pair-free set through conductor `32` has a
vanishing third record. The ratio is the open step, and it is the same shape as the equal-weight minor. The prize is not proved.

## 106. Digits all the way to `p`

**Four readings of one number.** A window value is one algebraic integer. Read in the uniformiser at `2` it is positional with binary digits,
the carry climbs a turn, and the vertex's digits are the Lucas pattern of its exponent. Read in the vertex it is cyclic with ternary digits
and the carry is an antipodal dipole. Read modulo a prime above `p` it is cyclic in the field with the prime ideal as its carry lattice. Read
`p`-adically through Teichmüller it is positional with digits from `0` to `p − 1`, the carry climbs one position, and the second digit of a
vertex is its Fermat quotient. The extension to `p` is exact: a tie there is an accident, with probability `1/p` instead of being forced, and
its gain is the vanishing of a Fermat-quotient combination, again `1/p`.

**Why the calculus is at `2`.** Because `ζ = 1 + π`: the digits of a vertex are the digits of its exponent, and every twiddle of the FFT is one
positional digit. The binary digits of the index, the stages of the transform, the levels of the fold and the `π`-adic digits of the vertex
are the same tower. At `p` the vertex is a discrete exponential, its digits are unrelated to its exponent's, and that unrelatedness is the
discrete logarithm. The one exception is the radix prime, where `ω` is a power of two, the vertices' binary digits are shifted exponents,
the transform is Schönhage–Strassen's, and the structure of the place `2` returns inside the field: that is resonance, in digit form.

**The problem and the proof, in digits.** Exact piercing is zero in base `ζ`: balanced strings, ties at every level, symmetric
configurations, Burnside. Piercing at `p` is a first `p`-adic digit equal to zero, and the field half says the signed subset sums of the
power generator `m ↦ ω^m` with histogram weights hit zero no more often than a random sequence's, at the scale where patterns are as many as
field elements; resonant primes are where the generator has digit structure and the claim can fail. The inverse theorem is a reverse
Hensel, many residue zeros forcing an integer zero, and no such lifting principle exists: it is a count. The framing makes the two halves
clean and names the one line that separates them; it does not shorten either proof. The prize is not proved.

## 107. Resonant primes

**What a resonant prime is.** The additive angles of the polygon are the orbit of `1/p` under multiplication by `ω` on the circle, a
periodic orbit of an expanding map whose entropy is the size of `ω`. When `ω` is small the orbit is structured, when `ω` is of the size of `p`
it is random; every root of unity has a rational representative of size `√p`, and resonance is a representative far smaller than that: a
two-term short vector of the prime ideal. The vertices are powers of two exactly when the level divides the order of two, and then the
angles are samples of the binary digits of `1/p` at a spacing of the order divided by the level; the radix arc, where the vertices are honest
powers of two below `p`, has length the field's bit size over that spacing. Goldilocks has a radix arc of `21` vertices at level `64`;
BabyBear and KoalaBear have none worth the name.

**Who is resonant.** The sparse primes, Proth and Solinas, chosen for fast reduction: the base-`2^r` expansion of `p` is a short vector of the
ideal at every level that divides the order of two, short in proportion to the sparsity and to how well the binary terms of `p` align with
the spacing. The deployed primes are resonant by construction, weakly.

**What resonance does.** It produces an orphan at a layer only if the short vector is the imbalance of a histogram up to rotation and
dilation; Goldilocks' radix vector has entries `2` and `4` that no low-layer histogram realises, and the measurements agree. It raises the
Gauss period by the length of the radix arc. And it has a critical level: once the level exceeds twice the bit size of the field, every prime
has short relations among its vertices, resonance is universal, and it is exactly there that the averaging over primes stops working and
the rung alone keeps the count down. Below that level generic primes are rigid and the resonant ones are the sparse ones; a lattice
reduction in dimension half the level certifies a field non-resonant there, which is the check the named fields deserve. The prize is not
proved.

## 108. The torsion of a resonant prime, and the critical level

**Torsion.** The subgroup of the field generated by `2` has a `2`-power torsion part, and that part is exactly the set of radix levels: the
levels whose vertices are powers of two. The strength of the resonance is the bit size of the field divided by the odd part of the order of
`2`, and a prime is resonant precisely when it is a primitive divisor of a cyclotomic number `Φ_{2^v m}(2)` with `m` odd and at most half the
bit size. Goldilocks is `Φ_{192}(2)`, radix torsion `μ_{64}` inside `μ_{2^{32}}`, strength `21`. Fermat primes are the strongest possible and
their resonance is invisible: the two terms of `p` sit at antipodal positions, which every polygon identifies anyway. What a sparse prime
shows is its binary expansion modulo the antipode; what it does is limited to histogram imbalances equal to that. The angle vector of the
polygon generates the dual of the prime ideal, and a resonance is the angles lying close to a rational relation.

**Three critical levels.** At the bit size of the field the configurations of a level equal the field in number: the answer point. At `1.26`
times the bit size ternary relations among the vertices appear. At twice the bit size the first sign pattern summing to zero is expected,
the shortest vector of the prime ideal becomes generic for every prime, and the averaging over primes stops: one count, `2^{N/2}` patterns
against `p` residues, seen three ways.

**Where the prize lives.** With the rung growing in proportion to the level, the expected number of accidental witnesses falls like
`2^{256 − 1.5N}`: below one from level `170`, `2^{−4}` at level `256`, nothing above. So at the answer point the field half is the statement that
nothing accidental happens at levels `256` to `512`, proved for almost every prime and certifiable for a given one, and everything else is
the exact census at the bottom: at level `128` the rung is one, every configuration is a witness for a one-class pencil, and the claim is
that no pencil with several classes has its class-wise `γ`-maps coincide on more configurations than that. That is the inverse theorem in
its smallest form, and it is what the parallel session's two-weight bound begins. The prize is not proved.

## 109. The mechanism, as far as it shows

**The torus.** A witness of a pencil with several frequency classes must make the classes agree, a quadric in the records; the shift
multiplies each record by its weight, so along an orbit a quadric becomes a polynomial in a root of unity with one term per weight. A
homogeneous quadric vanishes on whole orbits; an inhomogeneous two-term one vanishes on at most a `gcd/N` fraction of each orbit, unless
both terms vanish, which on the extreme layers they never do. One-class pencils are homogeneous in everything, so their witnesses come in
full orbits and their census is Burnside's; a pencil mixing two weights is cut by the torus on every orbit. That is the mechanism for
sparse pencils, and it is proved. For dense pencils the quadric has as many terms as there are weights and the torus cuts nothing.

**One turn of digits.** The paired configurations are cut out by `h = N/2` parity conditions, one per pair, each a fair coin, a subspace of
codimension `h` in the bit space; so they number `2^{−h}` times all configurations. At level `256` that is `2^{−128}`, and `2^{−128}·C(256, 127)` is
the attack census to within the central-binomial correction of `3.8` bits. The answer point is the level at which one turn of digits is
exactly the security parameter. In digit language the inverse theorem reads: the only families cut out by one turn of parity conditions
on which a pencil's minors vanish identically are the pairing subspaces and their images under rotation and dilation, the periodic
configurations of a pencil that descends freely. The count of the family and the structure of the conditions are proved; the uniqueness
of the family is not.

**The chord ring.** A quadric in the records is a linear functional of the product over the configuration of the chord units `(X − x)(Y − x)`
in the bivariate polynomial ring; its zero set is the configurations whose subset product of chords lies in a hyperplane. Multiplicative
structure against a hyperplane: the sum–product setting. The dense inverse theorem says a hyperplane catching a `2^{−h}` fraction of the
subset products must be an eigenfunctional of the rotation, a one-class condition. That is Bourgain's dichotomy in the chord ring, the
mechanism I see for the dense case, with no proof at the strength the margin needs. The prize is not proved.

## 110. A turn is a degree

**Three facts with one-line proofs.** Modulo `2`, the two points of every antipodal pair have the same image, so the first turn of any
polynomial in the records depends only on the folded multiset: the sheets are invisible. Modulo `4`, a sheet flip multiplies the locator by
one plus twice something, so every polynomial in the records is affine in the sheet bits: the forces. Modulo `2^r`, only products of at
most `r − 1` flips survive, so the `r`-th turn is a Boolean polynomial of degree `r − 1` in the sheets: the arithmetic jets, one degree per
turn.

**What follows.** Exact vanishing is a graded system of `h` Boolean equations per turn on the sheet cube over each multiset, of degree one
less than the turn. It degenerates only in two ways: when there are no sheets, the paired family, where the attack lives; or when the
pattern has a symmetry, where ties make every jet vanish. Otherwise each turn costs, the first the fraction of multisets that pass, the
second the rank of the forces, the rest by quadrics, cubics and so on. The bound is general: exact zeros are at most the sum over multisets
of two to the number of singles minus the rank of the forces, over the multisets that pass the first turn. The paired census and the
one-turn cost `2^{−h}` are the same `h`: the paired multisets are where the first turn is vacuous, and the first turn is `h` equations because
the residue ring has `h` coefficients.

**The inverse theorem, restated.** The graded system is non-degenerate on every sheet cube over a non-symmetric multiset with singles. The
first two turns are theorems; the higher turns are an algebraic claim about a graded Boolean system, no longer a count. At the field prime
there is one coefficient, no gain at ties, and no grading: that is the whole difference between the two halves. The prize is not proved.

## 111. Trying to beat the margin

**What the attack's free point is.** On a paired configuration the odd records vanish, so a two-column minor vanishes exactly when its
columns have different parity: the band meeting the period. Add one point: the minor becomes that point times a bracket of two Schur
functions of the paired part, and the bracket is identically zero when the longer column is even. That parity is the whole reason the
attack gets one point for free. Add two points: the minor becomes `xy(x + y)` times an adjacent minor of the folded paired part, never zero
on all paired parts, zero on the `4`-periodic ones only when the column difference is `3` modulo `4`, and so on up a tower of ever smaller
families. A second free point does not exist.

**Free points do not add `γ`'s.** The free point multiplies the matrix's column by itself and changes no kernel, so every twist of a closure
shares the closure's `γ`. The count that the prize budgets is the number of closures, and no number of free points moves it. Only a
jointly-good closure gives a `γ` per mirror point, and the pencils whose closures are all jointly good are the degenerate ones.

**The other doors are shut.** Mixed classes lose witnesses to the torus; non-periodic exact zeros are priced by the graded system and have
not been seen; deeper periods cannot have the right size at the answer point. Within every mechanism in the chain the margin stands: one
free point, one `γ` per closure, `C(128, 63)` against `2^{128}`. The prize is not proved.

## 112. Two turns, written out

**The jet expansion.** Flipping one point of a configuration to its antipode changes the imbalance at layer `j` by minus twice the shifted
imbalance at layer `j − 1` of the configuration without that point, exactly. Flipping a set of points expands over its subsets, each subset
of size `k` contributing with the coefficient `(−2)^k`, the shift by its sum, and the imbalance `k` layers down of the configuration with it
removed. That is the whole jet, with its coefficients.

**The first turn.** A record has one full turn of depth iff the folded histogram of the configuration, the subset-sum counts of the
multiset on the half polygon, is even everywhere: `h` parity equations per layer on the multiset, none on the sheets.

**The second turn.** Given the first, a sheet pattern passes the second turn iff an affine equation in its flip bits holds, whose force at
a point is the shifted folded histogram one layer down of the configuration without that point. The force of a flip set is the folded
histogram of the subsets that meet it an odd number of times, and the kernel of the force map is the partial Newton identity in the
uniserial ring: the flip sets whose power sums, weighted by the multiset's records, vanish modulo `2`. The global flip is in the kernel at
even layers, being the antipodal symmetry; nothing else is forced.

**What remains.** Exact witnesses are at most the multisets passing the first turn, each weighted by two to the dimension of its kernel.
Two statements finish the exact half: the forces are independent on every multiset without symmetry, a Vandermonde statement in a
finite ring, and the multisets passing the first turn are one turn's worth. Both are precise; neither is proved. The prize is not proved.

## 113. The forces, computed

**Layer one.** The force of a point is its vertex in the mod-2 polygon, the forces of distinct points are the Lucas basis, and the rank is
full with no exception.

**Layer two.** The force of a flip set is the product of the first power sum of the set and that of its complement among the singles; in
a ring with zero divisors it vanishes when the two valuations add to a turn, and a power sum is deep to half a turn exactly when the set is
paired on the base. So the kernel is the empty set, the whole set, and the base-paired subsets with base-paired complements at
complementary depths: a symmetry of the multiset one level down, and nothing else.

**Layer three.** The kernel condition is one Schur identity, `e₃(S) = e₁(S)e₂(S^c)`, and a single flip is force-free only when the doubles
are paired one level down, the lane's content-three sections in miniature.

**The fold.** The force condition is a gap of a product of generating functions; squaring it in characteristic two sends the gap on the
even layers at one level to a gap on the same layers one level down, for the squared flip set. Kernel elements telescope down the tower, and
a multiset whose folds have no symmetry at any level has only the empty and the full flip in its kernel on every even layer it reaches.
What remains for the rank statement is the odd layers, the link, and the bottom, where one layer and a finite ring decide. The prize is not
proved.

## 114. The forces, digit by digit

**Two corrections.** The force condition folds entirely, but folding is the same condition at half precision, since squaring in the ring
kills the top half of the digits; so an induction down the tower does not close, and at the lowest level every even flip set is
force-free. The rank statement must be proved at the top, digit by digit.

**Layer two.** The kernel is a dichotomy: if the singles are paired on the base, every base-paired subset is force-free and `2^{s/2}`
patterns survive the second turn; if not, only the empty and the full flip survive. A symmetric twist support is the one door.

**The digits.** The force of a flip set is a sum of products of records, and the records expand in the uniformiser with Lucas statistics as
coefficients: digit zero of the force is the parity of the set's size times a binomial of `t − 1`; digit one, for even sets, is the parity
of the number of odd exponents times a binomial of `t − 2`; digit `k` sees the exponents modulo `2^k`. On a window that contains the Lucas
layers of `t − 1`, `t − 2`, and so on, which the answer point's window does, a force-free flip set is balanced modulo every power of two, hence
empty, or the antipodal flip at even layers. That is the rank statement for pair-free configurations, with digits zero and one written and
the closed form of the higher digits the one step not yet done. With it, the exact pair-free witnesses of any integer pencil are at most
twice the multisets passing the first turn, and the exact half is the first-turn count. The prize is not proved.

## 115. Digits are octaves, for the forces

**Silent sets.** A flip set balanced modulo `2^a`, each residue class of its exponents even in number, has a force divisible by `ε^{2^a}` at
every layer, with no condition: pair the elements within classes, and every pair-sum is divisible by `ε^{2^a}` because `u_{x'}/u_x` is a `2^a`-th
power of a one-unit. Balance to a depth is silence to that depth.

**The next digit.** Modulo the next power only the pairs that split at the next bit speak, each once, and the first digit they produce is
the parity of their number times a binomial of `t − 2`. So on a layer where that binomial is odd, a set balanced to depth `2^a` whose split
pairs are odd in number has a force of valuation exactly `2^a`.

**The block is the fold.** Beyond its first digit, the block of digits from `2^a` to `2^{a+1}` is the digit calculus of the set of split
representatives read modulo `2^a`, the unsplit pairs acting as doubles: the `a`-th dyadic block of one top-level force is the force of the
`a`-th fold of the flip set. That is the octave structure of the chain, exact in its leading digit. A block is silent iff the split set is
balanced one level down, iff there are no split pairs, iff the set is balanced at the next bit.

**The induction.** Force-free on a window containing the right Lucas layers means balanced modulo `2`, then modulo `4`, then modulo every
power up to `h`, hence empty, or the antipodal flip. Each block's leading digit is proved; the self-similarity of the whole block is the one
statement left to write. With it the forces are independent on every pair-free configuration and the exact pair-free witnesses are at most
twice the first-turn count. The prize is not proved.

## 116. The forces are independent on pair-free configurations

**The force is a derivative.** In characteristic two the force of a flip set is the record of the complement's generating function times
the formal derivative of the set's own, and the derivative keeps exactly the odd records. A set balanced to a depth has a derivative
divisible to that depth, because each within-class pair-sum is a unit times a `2^a`-th power of a one-unit minus one.

**Every block has the same leading digit.** When only the pairs split at the next bit speak, each contributes its vertex times a squared
generating function of degree `s − 2`, so the leading digit of the block is the parity of the number of split pairs times `C(t − 2, j − 1)`;
inside the block the split representatives form a set of the same kind, and the same binomial leads every sub-block at every depth.

**Two inductions.** On a window with a layer where `C(t − 1, j − 1)` is odd, one where `C(t − 2, j − 1)` is odd, and an odd layer where
`C(t, j)` is odd, a force-free flip set is even, is not the whole set, is balanced to some maximal depth, and at that depth its split
representatives form a nonempty set of distinct classes that the next block resolves bit by bit until a nonempty set would have to be
balanced, which it cannot. So the set is empty: the forces of a pair-free configuration are independent.

**What follows.** At most one sheet pattern over each all-singles multiset passes two turns, so the exact pair-free witnesses of any
integer pencil are bounded by the number of `t`-subsets of the half polygon whose window histograms are all even: a first-turn count on
sets, one level down, with no sheets in it. The answer point's window contains the three layers. The exact half now rests on that one
count. The prize is not proved.

## 117. The first turn, and who passes it

**Digit zero is about the pencil.** Modulo the uniformiser every vertex is one, every record is a binomial coefficient of `t`, and the two
rows of a window matrix are the words convolved with the Lucas string of `t`. If those two binary strings are not proportional on the
window, no configuration of size `t` is an exact witness, whatever it is. At the answer point `t` is odd, so no paired configuration has the
right size and every witness carries an odd twist; and a one-class pencil whose offset is an odd multiple of the period has complementary
rows on every window and no witnesses at all. The free single point of §111 is this parity read at digit zero.

**Descending configurations pass by descent.** Modulo two a pair is a double, a double is a vertex of the fold, and the records of a
paired part with a twist are the records of the fold joined with the twist. With a single twist point the window's columns pair up
proportionally and the first turn is the first turn of the fold on the halved window; down the tower to the bottom, where the rung is one,
everything passes. That is the attack census, passing the first turn as it must.

**Pair-free sets pay digit by digit.** Each digit of the first turn is a combination of binomials fixed by the pencil times a Lucas statistic
of the set; a digit where the pencil's combination vanishes costs nothing, every other digit costs one parity. The pair-free first-turn
count is one half per non-degenerate digit, `2^{−h}` of the sets for a pencil non-degenerate everywhere, more for a degenerate one. A pencil is
structured exactly in the measure of its degenerate digits, and the attack pencil is degenerate at digit one by necessity. What remains
of the exact half is the count of degenerate digits of a pencil on pair-free sets: a finite computation, and for the budget it suffices that
fewer than `h − 4` of the `h` digits are degenerate. The prize is not proved.

## 118. Checkpoint: the proof in six sentences

The smooth domain is regular because everything that is a function on it commutes with the fold, and a configuration is not a function
but a subset, a cube bundle over the tower whose fibres are the problem. In the fibres the only structure is 2-adic: ties gain because the
residue field has one unit, a turn is a degree, digits are octaves, and exact vanishing is a graded Boolean system of `h` equations per
turn. The exact witnesses of any integer pencil are its descending ones, counted by orbits, plus at most one sheet pattern per multiset
that passes the first turn, because the forces are independent on pair-free configurations; and the first turn is paid one parity per
digit where the pencil is not degenerate. The attack is the pencil that descends freely at the answer point, where the band resonates with
the period and one turn of digits is the security parameter. Accidents are absent in expectation everywhere, proved absent for almost every
prime at the bottom, and certifiable per prime below the critical level. What is not proved is a finite count of degenerate digits, the
field half above the critical level for a given prime, and anything at all for pencils with no characteristic zero. The prize is not proved.

## 119. The period is the degeneracy

A one-class pencil of period `ℓ` has its two words offset by a multiple of `ℓ`, and every binomial of `t − k'` for `k'` below the period has a
Lucas pattern that such a shift cannot see, because the numbers `t − k'` have every bit set above the period's bit. So the two rows of
the window matrix agree in every digit below `ℓ`, the minors vanish there for every configuration, and the pencil imposes no condition on
pair-free sets in its first `ℓ` digits: the digit form of the descent, with the free single point as its first digit. Above the period the
patterns change and each digit costs a parity. The pair-free first-turn count of the attack pencil is therefore `2^{−(h − ℓ)}` of the sets,
nothing at the answer point, and the exact census is the descending one with the mechanism now visible. For a general integer pencil the
degenerate digits are the agreement depth of its two words' Lucas convolutions, and only a pencil whose words agree to within four digits
of a full turn can threaten the budget, which is a pencil that is nearly one word. The prize is not proved.

## 120. The small version

One vertex of the fold with `a` points on one sheet and `b` on the other is a signed Pascal row: the record at layer `j` is the Krawtchouk polynomial `K_j(b; t) = [X^j](1 + X)^{t−b}(1 − X)^b` times a phase that never enters a vanishing question. Its turns are a walk up the left diagonal of Pascal's triangle, `K_j = Σ_k (−2)^k C(b, k) C(t − k, j − k)`: digit zero is Lucas, digit one is the row above times the sign count, digit `r` is a polynomial of degree `r` in the signs, and the force of one flip is minus two times the record one point and one layer down, the same for every point at the vertex. Exact zeros are integer zeros of Krawtchouk polynomials: the paired family at imbalance zero on odd layers, and sporadic points on the plane curves `d² = t`, `d² = 3t − 2`, a quartic Pell equation at layer four.

The signs are not the degrees of freedom. The record sees `2^t` sheet patterns only through the imbalance histogram, one integer per occupied vertex with a binomial fibre; pair-free sets are the ternary histograms where the fibre is trivial. Without signs a monomial window is never rank one, because the ratio of consecutive binomials is strictly monotone; sign flips make the row oscillate, and the small version of the prize is how long a run of zeros the product of a two-term polynomial with a signed Pascal row can have. At the first digit the run can never cover a Lucas layer. The margin is the peak of the sign bell: `2^h/C(h, h/2) ≈ √(πh/2)`, which is `3.8` bits at `h = 128`.

The dictionary is one line per framework: Sierpiński for the first digit, Davis–Webb for the next, base-`p` digitwise factorisation for the field half, hues for the general fold, the Hamming scheme and the Walsh transform of spheres for the branchial picture, Lloyd polynomials for the window. The toy is the doubles regime, so it is where the rank theorem's open extension lives, in the variable of imbalances. The prize is not proved.

## 121. Four patterns that are theorems

The gap is the rung minus one. With `t = h − g` a layer is Lucas iff its bits avoid those of `g − 1`, the Lucas layers are periodic with period twice the top bit of `g − 1`, and the longest run of non-Lucas layers is exactly `g − 1`: every window of `g` layers holds a unit, the extreme windows hold exactly one at an edge, and the run of `8192` at the answer point is `g − 1` by arithmetic, not by accident.

Metallic means are one plus a chord. The cyclotomic unit `1 + ζ_N + ζ_N^{−1}` has modulus `1 + 2cos(2π/N)`: the golden ratio at the pentagon, the silver ratio at the octagon, the nested radicals up the tower. Pell's equation is the norm form of the octagon's real field, Pell numbers are the coordinates of a hexagon vertex repeated, and the hexagon is not in the tower; Weber's problem asks whether every real unit of the tower is a product of chords.

Ultrametricity is the fold tree. The valuation of `ζ^g − ζ^{g'}` is `2^{v₂(g − g')}`, so vertices are 2-adically close exactly when they fold together for many steps; the archimedean distance is the angle; the product formula makes the uniformiser's norm `2` and its archimedean size the exterior angle.

The real tower is the backward orbit of the repelling fixed point `2` of `x ↦ x² − 2`, and Viète's product `2/π = Π cos(π/2^k)` builds the archimedean turn from the tower's half-chords, while the 2-adic turn is the half polygon. Rotation, mirror, antipode and fold act on the record sequence as phase ramp, reversal, alternating sign and Frobenius. The period-doubling cascade, Thue–Morse kneading, pitchforks and attractors are rhymes for mechanisms already proved. The prize is not proved.

## 122. The triangle twice

The Pascal matrix is the change of base from hues to π-adic digits, `ζ^m = Σ_k C(m, k)π^k`; its inverse is the signed triangle, which is the antipode; the truncated digit basis is orthogonal for the valuation, so the valuation of a record is the lowest point of its digit staircase. A configuration is a submatrix of the triangle, the Lucas matrix modulo two, and the fold spreads its columns. The triangle is a one-parameter group whose rows at the vertices are the one-vertex locators and which is an involution modulo two.

Within a row, Descartes' rule says a real-rooted row has no two consecutive zero coefficients, and a pencil of offset `ℓ` can be rank one on a window of `g` layers at one vertex only if `g ≤ ℓ + 1`, with equality only for even offset and negative ratio: the attack pencil's `(8192, 8193)`. The gap of `g − 1` against the window of `g` now has three origins, Lucas, the class period, and Descartes. The note `notes/TRIANGLE_REPRESENTATIONS_20261017.md` holds the table of representations and the five things to explore next. The prize is not proved.

## 123. Cells unfold

Modulo two a vertex is the product of its fold-level factors, `ζ^m = Π_s (1 + ε^{2^s})^{bit_s(m)}`, so a row of the Sierpiński triangle is the digit-visibility profile of a vertex: the power-of-two columns are the fold levels, the other columns are their interactions, the first nonzero cell is the ultrametric, the antipode is invisible for a whole turn and `i` separates from `1` at half a turn. The first turn unfolds the tower down to the square but never to the sheet; the sheet is the second turn, affinely.

Folding a row is Graeffe's step, `F_E(X)F_E(−X) = F_{E²}(−X²)`: the folded cell is an alternating autocorrelation of the unfolded row, the self-term is the first turn and the cross-terms the second, so the order of interference is the turn and unfolding is a square root modulo the cross-terms. Periodicity, frequency, histogram, orbit, energy, interaction, interference and resonance each name one object of this frame; the first-turn problem is a cyclic subgroup of order `h` inside the unit group of `F_2[ε]/ε^h`. The prize is not proved.

## 124. Octaves, harmonics, resonance

The fold is the octave of the hue wheel and the only harmonic that is not a symmetry: odd harmonics are Galois conjugates, even ones factor through the fold, subharmonics are the sheets. The odd power sums are linear in the sheet signs, the even ones belong to the fold, and the records are the exponential of the harmonic series with the turns as its denominators; with doubles the odd harmonics are the odd Vandermonde applied to the imbalances, injective at the price of the fold-tree distances.

A pencil's window is rank one iff the record sequence is `γ`-periodic with period `ℓ` on the window, iff the configuration superposed with a virtual regular `ℓ`-gon is silent there. At digit zero and `ℓ` a power of two the two rows merge into row `t + ℓ` of Pascal's triangle: the odd multiple of the class period gives the all-ones row and is dead in one line, the even multiples are alive; an odd part of the offset brings in the unramified residue field. Periodic configurations resonate with every offset that is a multiple of their period and pay one equation per multiple inside the window, the free-row family. Retracted: §122's remark that the attack sits on the Descartes boundary; its offset is an even multiple of the period and the bound holds with slack. The prize is not proved.

## 125. Signs are torsion

A sign is the element of order two in the unit group of the modulus. At `2` it is the second digit, `Z_2^× = {±1} × (1 + 4Z_2)`; inside the first turn `−1` is invisible and the order-two units are the upper half of the digits, with `i` as the sign; modulo `4` the sheet enters affinely, modulo `2^r` with degree `r − 1`. At an odd prime the sign is the Legendre symbol with its `2^s`-th power refinements, and the prime sees `v₂(p − 1)` octaves of the tower. The sheet bit of a vertex is the top digit of its exponent in two's complement, and the mirror is "flip all levels and carry".

Moduli are harmonics: the Frobenius at `p` is the `p`-th harmonic, its action on the sheets of level `s` is `p mod 2^{s+1}`, which for the square and the octagon is the two supplements of quadratic reciprocity. The prize's primes fix every sheet, so the field half has the same signs as the exact half and differs only in collapsing `h` independent hues to one residue, one relation of codimension one. The Gauss sum of the tower is the square's uniformiser raised to the depth plus one, with Gauss's sign. The prize is not proved.

## 126. The triangle rotated

The Sierpiński triangle of `2^K` rows has the three-fold symmetry `(n, k) ↦ (2^K − 1 − k, n − k)`, cycling layer, co-layer and deficit; a cell is odd iff the three partition the bit positions, and the valuation is the overlap count, symmetric too. At the answer point the deficit is one bit, so the row of the answer point is the rotation of the fold-level column `2^{13}` and the Lucas-gap theorem is the rotation of "a bit alternates in blocks". The rotation carries sets of vertices to sets of digits, a duality of the first turn. The turns of a cell run up its anti-column with the period of the co-layer's level. The circle enters as the row axis modulo `N` with rotation equal to Vandermonde convolution, as the three corners, and as the deformation parameter `q = ζ` whose Gaussian cells are the records of arcs with `q`-Lucas as Lucas in the base of the polygon. The prize is not proved.

## 127. The tower of group rings

The first-turn ring is the group algebra `F_2[Z/h]`, and its quotient by `ε^{2^{s+1}}` is the group algebra of the fold image at level `s + 1` with multiplicities, keeping that polygon's antipode. So block `s` of the digits of every record depends only on the exponents modulo `2^{s+1}`, the fresh information at each level is the vector of split imbalances, and each block is the toy with doubles at the small polygon: digit one of the first turn is `n_1·C(t − 1, j − 1)`, the toy's second 2-adic digit with `(ε, y)` for `(2, −1)`. The window condition is the conjunction over the tower and the first-turn count factorises along it as a product of conditional fractions, the blocks below the pencil's period being degenerate. For the live one-class pencils the first non-degenerate block is level `14`, where the fresh entropy is `3·2^{13}` bits against `g·2^{13}` conditions, and the lemma to prove is the rank theorem with doubles at the `2^{14}`-gon. On the field side the tower collapses to one level. The prize is not proved.

## 128. The block condition, exactly

In `R_s` with `δ = ε^{2^s}` and `δ² = 0`, the record of the level-`(s+1)` multiset is the lifted level-`s` record plus the parity forces, `e_j = g_j + δ Σ (b_{c'} mod 2) y^{c'} e_{j−1}(M_s ∖ c')`, exactly. In the full ring, bit `i'` of a split at level `s` first appears at block `s + i'`, with the force of the Frobenius image of the class in the configuration with `2^{i'}` copies removed, `2^{i'}` layers down; products of bits are the interaction digits. The leading map of a block is therefore affine in the new parities and in one bit from each older level, and the lemma that closes the first turn is its injectivity modulo the `γ`-line on admissible bit vectors. Corrected: §127's entropy count; a parity-only bound gives `2^{−6g}` against `C(h, g) ≈ 2^{7.4g}` and does not close, while the full tower, with every bit tested at some block, gives §119's number. The fold tower is a shift register: a bit written at one level is read at every later one through the Frobenius powers. The prize is not proved.

## 129. The reading, the tree, and the combinatorial statement

§316 uses the complement's locator only through its augmentation, so its rank theorem holds for the class-parity forces of every multiset; but §312 and §316 are about silence, records vanishing with no `γ`, and the pencil needs the silence of the combination `e_{j+ℓ} + γe_j`, with `γ` pinned at a Lucas layer and the leading binomial replaced by a pencil-fixed combination `β_j`, odd exactly at the non-degenerate digits of §119. That is the precise residue of the exact half for one-class pencils.

Folding and branching on the signs is the binary tree of the holes; the data the tower tests is the dyadic parity profile of the hole set, its Haar transform modulo two, its Pascal transform, the digit expansion of `e_1`. Summing over sheets silences every layer, taking the union silences the odd ones; characters give Krawtchouk, flip bits give the jet, and the turns are degrees only in the second. A configuration is `log₂ C(h, g)` bits spent one per node of the tree against conditions that outnumber them by a factor `g` at every block. The first turn is the combinatorial problem of counting the `t`-subsets of `Z/h` whose parity histograms of `j`-subset sums satisfy a recurrence on a window, a subset-sum problem in a cyclic 2-group with its dyadic filtration, whose known solutions are unions of cosets with a defect. The prize is not proved.

## 130. The block check, and sampling

For `k' < 2^{13}` every `t − k'` has bits `14..18` set and bit `13` clear, so the Lucas patterns of `t`, `t − 1`, `t − 2` are invariant under the shift by `2^{14}` and the pencil-combined leading coefficient of §129 vanishes identically: the leading digit of every block is degenerate, which corrects §129's hypothesis. From `k' = 2^{13}` on the shift flips bit `14`, so the combined force of a flip set balanced to depth `a` first speaks at digit `2^a + 2^{13}`, through the split count at bit `13`, and the inner induction sees the bits above `13` directly and the bits below only in interaction with bit `13`. The kernel of the force map is spanned by pairs of classes differing only below bit `13` with bit `13` clear, the degenerate directions, totalling the `2^{13}` degenerate digits; the lemma is now that the kernel is exactly that span.

Nyquist: the rung `g = ℓ₀ + 1` is the shortest window that cannot miss a sample of a sequence of period `ℓ₀`; the fold is decimation by two with the sheets as aliases; the blocks are the octave bands of a multiresolution analysis of the hole set; the pencil is a decoder with a dead band below its own period, so only configurations constant on the bands it reads, the unions of cosets, pass. Shannon: the hole set is a `7.4g`-bit message against a `gh`-bit syndrome, typical messages fail, the witnesses are the atypical set, which is the code. The prize is not proved.

## 131. The live pencil's digits, explicitly

Digit `k` of a record is a sum over `u` of `C(n − u, i − u)` times the Lucas statistics of order `k` on `u` points. For the one-class pencil of offset `2^{14}` the rows agree modulo `ε^{2^{13}}` and their difference at digit `2^{13}` is `C(n_1, 2^{13})`, bit `13` of the number of odd-exponent points, the same at every layer. The first-turn condition is `D_j = ρ_j D_{j*}` on `h − 2^{13}` digits; digit zero forces that bit to vanish, digit one forces two more statistics to vanish, and digit `r` is the vanishing at the non-Lucas layers of the order-`(2^{13} + r)` statistics in explicit combinations. Those statistics are binomials of the coarse class counts at order `2^{13}`, which test whether the counts of the cosets of `μ_{2^{13}}` are multiples of the period, times fine parities: unions of cosets satisfy them identically, generic sets fail one bit per digit. Conjectured: the ratio is forced to one and the condition is exact `2^{14}`-periodicity of the records on the window. The prize is not proved.

## 132. The formulas, directly

For a 2-power offset the row difference is a record row: `e_{i+ℓ} + e_i` is the record of `M` with `ℓ` copies of the vertex `1` adjoined, so its digits are `Σ_u C(t + ℓ − u, i + ℓ − u)·S_u^{(k)}(M)`. For the design `t = 2^K − g` the rows `t + ℓ − u` sit above `2^K` and are dark on the window until `u = ℓ − g + 1`, where the row is all ones: the degenerate depth is `D = ℓ − g + 1`, the leading digit of the difference is `C(n_1, D)` at every layer, and the digits above it have brackets `[(i + g − 1 − r') ∧ r' = 0]`; this corrects §130's depth for the offset `2^{15}`. The ratio is one to depth `D + 1` for every witness and exactly one when the window contains a full forbidden zone, which refines §131's conjecture. In characteristic zero the pencil is the superposition of `E` with the regular `ℓ`-gon up to the line `(1 − γ)X^ℓ F_E`, so the exact problem is the silence of `E ⊔ μ_ℓ` modulo a second-turn line, the problem §116 treats. For a general two-word pencil the brackets are the words' difference convolved with the row `t − u`, and the degenerate depth is the least `u` where that is nonzero on the window. The prize is not proved.

## 133. Status of the direction

The direction of §§120–132 can close the exact half for 2-power-offset monomial pencils and, pencil by pencil, for general integer pencils: the window is the silence of `E ⊔ μ_ℓ` modulo a line, the first turn is a count by explicit statistics, the second is §116 on a multiset, and what remains is writing. It cannot close the prize. The field half has no filtration, no turns and no degenerate depth; the minors' heights dwarf the prime; a set is an accidental witness for few primes but the prize asks about one prime, and the margin leaves no room for averaging. The structure theorem of the exact half, that witnesses respect the pencil's own cosets, is what a field-half argument must rest on; the lever visible is that the bad primes of a set are the prime support of the norm of its minor ideal, and the open mechanism is passing from few primes per set to few sets per prime. The prize is not proved.

## 134. The field path, restated

Over `F_p` the fold is a homomorphism and the virtual polygon of a pencil is a coset of `μ_ℓ`, but Graeffe's cross term survives so the window condition does not descend the fold, the witness set is dihedral rather than Galois, and the digits, Lucas layers, degenerate depth and Descartes are gone. The per-level objects are the divisor set `V_N`, the record vectors of the `t_N`-subsets, against the pencil quadrics of rank at most four; `|V_N| ≈ 2^N` against `p` gives the critical level `256`, below which the reduction is injective and the quadric ideal is the characteristic-zero one. The bottom statement is that no nonzero pencil quadric vanishes on more of `V_{128}` than the structured families with distinct `γ`: its characteristic-zero part is an exact-half question at conductor `128`, in reach of §§120–132, and its per-prime part is accidental vanishing of integer minors at one prime, bounded in the random model at about `2^9` points per quadric and controlled by no proof. Corrected: §133's bound of `2^{32}` primes per set counts one minor; the ideal of all minors is the unit ideal for almost every set, and the structured sets' bad primes are the factors of the resonance integer. The prize is not proved.

## 135. The zone theorem, and the limit

On a window containing a full forbidden zone, the bracket functions below the zone's length are the columns of the Lucas matrix `[r' ⊆ j]`, unitriangular, so the window condition at the zone's layers forces every statistic `S_{D+r'}^{(D+r)}` with `r' ≤ r < g − 1` to vanish and the ratio to be `1` modulo `ε^ℓ`. The pure statistics say one thing, that the bits `s', …, s − 1` of the odd-exponent count are not all set; the mixed ones are vacuous unless those bits are set; so for the generic set the digits below `ℓ` impose nothing and the whole first-turn information sits at digits `≥ ℓ`.

There is no closing proof. The exact half for this family needs the digits `≥ ℓ` counted, which is the unproved reverse inclusion of §130's lemma; general pencils need the same with their agreement-depth brackets; (E) at conductor `128` is a finite first-turn computation not yet done; and the field half has no first turn at all and no per-prime mechanism in the chain. The prize is not proved.
