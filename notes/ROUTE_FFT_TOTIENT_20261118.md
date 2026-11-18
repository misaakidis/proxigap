# FFT factorizations, the fibre count, and the totient

*2026-11-18. Working note for one session. Harness `experiments/o026zzz_fft_fibre.py` (PASS, under a second).*

The radix-2 split already in the scroll note is decimation in time: one pairing is the sum of an even sector and an odd sector, and a root of the sum can exist when neither sector vanishes. Decimation in frequency, on a syndrome supported on one residue class, separates the rows instead of adding the sectors. At quotient excess 1 that separation leaves only the fibres of `x ↦ x^m`. Euler's totient function, through the divisor sum, the cyclotomic factorization, and Ramanujan's sums, names the same partition of the cyclic group and does not enlarge the count. The quantum Fourier transform is this factorization as a circuit: Hadamard gates plus controlled phases. Deleting the phases leaves the Boolean transform, which is the box already separated from the curve. **The prize is not proved.**

Sources read for the classical identities: the pages *Euler's totient function*, *Cyclotomic polynomial*, *Ramanujan's sum*, *Multiplicative group of integers modulo n*, *Quantum Fourier transform*, *Dyadic rational*, and *S transform*.

## The frequency split `[P]`

Let `m ≥ 1` divide `N`, and let the domain be `μ_N` in a field containing it. Take the window of length `w = 2m`, error weight `t = m`, and excess `c = m`. Index syndromes by powers `1, …, w`, stored at positions `0, …, w − 1`. Fix a class `r ∈ {1, …, m}` and write `q = r − 1`. Suppose `a` and `b` are supported on the two positions `q` and `q + m`, that each of those two column vectors in `F²` is nonzero, and that the two columns are linearly independent.

Write a monic locator of degree `m` as `λ_0 + λ_1 X + ⋯ + λ_{m−1} X^{m−1} + X^m`. Row `j` of the key equation is `Σ_i λ_i s_{j+i}`.

The position `q` is met by row `j` through the coefficient `λ_{q−j}`, and the position `q + m` through `λ_{q+m−j}`, provided the index lies in `0, …, m`. Both indices lie in range together only for `j = q`, where they are `0` and `m`. Every other row meets exactly one of the two positions, through exactly one coefficient `λ_i` with `1 ≤ i ≤ m − 1`:

- if `j < q`, the row sees `λ_{q−j}` against the low column;
- if `j > q`, the row sees `λ_{q+m−j}` against the high column.

So the two-coefficient row is `λ_0 · col_low + col_high`, and every other row is a scalar times one of the two columns.

**No non-fibre is bad.** The constant term of a split locator on `μ_N` is, up to sign, the product of its roots, hence nonzero. Suppose some middle coefficient is nonzero. A low-side coefficient and a high-side coefficient cannot both be present: the two columns are independent, so the corresponding rows are not parallel. All of the middle mass therefore lies on one side, and every active middle row is parallel to that one column.

If the side is the low column, then `λ_0 · col_low + col_high` parallel to `col_low` puts `col_high` in the span of `col_low`. If the side is the high column, the same row parallel to `col_high` forces `λ_0 = 0` or `col_low` parallel to `col_high`. Both alternatives contradict the hypotheses. A locator with a middle coefficient nonzero contributes no challenge.

The locators with every middle coefficient zero are `X^m − β`. This polynomial splits into `m` points of `μ_N` precisely when `β` lies in the image of `x ↦ x^m`, which is `μ_{N/m}`, and the roots are then one fibre. For that locator the only active row is the two-coefficient row, with `λ_0 = −β`.

**The count.** That row is never the zero row: `col_high = β · col_low` would make the columns parallel. It determines one finite challenge when its second coordinate is nonzero, and none when that coordinate vanishes. The second coordinate is linear in `β` and not identically zero, so it vanishes for at most one point of `μ_{N/m}`. Distinct fibres that do determine a challenge determine distinct challenges: a common value would again force the columns to be parallel. Therefore a pencil of this shape has either `N/m` or `N/m − 1` bad challenges, all of them fibres, and no correlated agreement at weight `m`.

The value, when the denominator `β b_low − b_high` is nonzero, is

```
z(β) = (β a_low − a_high) / (β b_low − b_high).
```

This is the section 42 ratio for `t' = 1`. The lower bound there counts the values this function takes. The matching upper bound is the statement that no other `m`-subset contributes.

`[T]` Harness, every class. At `(N, m, p) = (8, 2, 17)`, `(16, 2, 97)`, and `(16, 4, 97)`, with columns `(2, 5)` and `(3, 7)`, the denominator's root misses the image and there are exactly `N/m` challenges. At `N = 16`, `m = 4`, columns `(1, 2)` and `(1, 1)`, the denominator vanishes at `β = 1` and the finite challenges are `36`, `47`, `58`. In every case the non-fibres contribute nothing. The constant term of every locator was nonzero.

## What this is in the FFT list `[D]`

Decimation in frequency, radix `m`, is the factorization of `z^N − 1` by the residue of the frequency index. A spectrum supported on one residue is one input of that factorization. The coefficient sectors `Λ(X) = Σ_{s < m} X^s Λ_s(X^m)` are the dual grouping. At excess 1 and weight `m` the sectors `s ≥ 1` are single coefficients, so each of them contributes a row with no internal sum. The only sector that still has two terms is `s = 0`, and those two terms are the constant and the leading `X^m`, which is the fibre equation `X^m − β`.

Sections 66–68 are the other decimation. They split the word in the domain and add the two sector pairings into one row. The `N = 2` cancellation of section 69 is a root of that sum. It uses a syndrome that meets more than one residue class. On a one-class syndrome the odd word-sector is absent and the rows do not add.

The same shape is the family measured in section 42: `w = 8`, `t = 4`, so `m = 4`, one class modulo 4, quotient excess 1. The measurement found `N/4` challenges and no other support. The argument above is that count, including the pencils whose Möbius expression has a pole on the image.

## The other factorizations `[D]`

The domain at the answer point is a 2-power. The factorization that exists internally to that group is the repeated radix-2 step, which is the case `m = 2` of the split above, iterated.

The prime-factor algorithm rewrites the transform as a tensor product when `N = N_1 N_2` with `gcd(N_1, N_2) = 1`. The reindexing is a ring isomorphism, and there is no twiddle. That isomorphism is the same Chinese-remainder decomposition that makes `φ` multiplicative. A 2-power has no such factorization.

Winograd factors `z^N − 1` into cyclotomic polynomials and turns a full circulant into componentwise multiplication on those factors. The key equation is a window of `c` consecutive shifts. Sections 52–56 already followed the group-ring image of that factorization; the ideal of window minors does not descend.

Bluestein's identity `nk = (n² + k² − (n − k)²) / 2` rewrites a geometric evaluation as a convolution against a chirp. An equivalence preserves the set of bad challenges. The chirp asks for a `2N`-th root of unity.

Split-radix writes one transform of length `N/2`, on the even indices, and two of length `N/4` on the odd indices. Bruun factors `z^{2M} + a z^M + 1` with `a = 2 cos φ`, so the factors are stable under `ζ ↦ ζ^{−1}`. The even-index transform is the quotient, attached to `Y^{N/2} − 1`. The cosine recursion factors the other half, `z^{N/2} + 1 = Φ_N(z)`. A syndrome on the even class is the quotient transform. The cosine factors are the half that class does not use.

## The totient is the same partition `[P]`

Gauss's divisor sum says `Σ_{d | n} φ(d) = n`. The proof on the totient page is the partition of the cyclic group: `μ_n` is the disjoint union, over `d | n`, of the primitive `d`-th roots, and there are `φ(d)` of those. Equivalently, `φ(d)` is the number of generators of the unique subgroup of order `d`.

The cyclotomic page records the polynomial form of the same partition,

```
X^n − 1 = ∏_{d | n} Φ_d(X),        deg Φ_d = φ(d),
```

with `Φ_n(X) = ∏_{d | n} (X^d − 1)^{μ(n/d)}`. For the prime power `2^k`, `k ≥ 1`,

```
φ(2^k) = 2^{k−1},        Φ_{2^k}(X) = X^{2^{k−1}} + 1.
```

The radix-2 Cooley–Tukey step is the partial product of this factorization:

```
X^{2^a} − 1 = (X^{2^{a−1}} − 1) (X^{2^{a−1}} + 1)
            = (∏_{k < a} Φ_{2^k}(X)) · Φ_{2^a}(X).
```

The first factor is the spectrum on the subgroup of squares. Its degree is `Σ_{k < a} φ(2^k) = 2^{a−1}`. The second factor is the primitive layer, and its degree is `φ(2^a) = 2^{a−1}`. The odd half of the radix-2 FFT is the set of primitive `N`-th roots, and the divisor sum is the statement that the two halves have the same length.

The fibre count of the previous section is the same sum one level down. The image `μ_{N/m}` has

```
N/m = Σ_{d | (N/m)} φ(d)
```

elements, and the fibres are partitioned by the order of `β` into blocks of size `φ(d)`. The challenge map is injective on the fibres where it is defined, so the bad challenges inherit that partition, with the pole deleting at most one `β`.

`[T]` At each `(N, m)` above, the blocks have sizes `φ(d)` for `d` dividing `N/m`. For `N = 16`, `m = 4` the image has order dividing `4`, and the block sizes are `φ(1) = 1`, `φ(2) = 1`, `φ(4) = 2`.

For `N = 2^a` the set of primitive `2^k`-th roots is already one fibre of `x ↦ x^{2^{k−1}}`, the fibre over `−1`. Its locator is `Φ_{2^k}`. Those locators are among the fibres already counted. The totient partition does not add a second family of supports.

## Ramanujan sums are the layers of the kernel sum `[P]`

Ramanujan's sum `c_q(n)` is the sum of the `n`-th powers of the primitive `q`-th roots of unity. Kluyver's formula, obtained by Möbius inversion from the complete exponential sum, is

```
c_q(n) = Σ_{d | gcd(q, n)} μ(q/d) · d,
```

and `φ(q) = c_q(q)`, which is the Möbius formula for the totient. Write `η_q(n)` for the sum of the `n`-th powers of all `q`-th roots of unity. The roots of order dividing `q` are the disjoint union of the primitive `d`-th roots for `d | q`, so

```
η_q(n) = Σ_{d | q} c_d(n) = { q  if q divides n;    0  otherwise }.
```

Section 64 is this evaluation: the inner sum over a coset of `μ_m` equals `m` when `m` divides the exponent and equals `0` otherwise. That sum is `η_m`.

A general fibre is a translate of the kernel. If `γ^m = β` and `ζ` runs through `μ_m`,

```
Σ_ζ (γ ζ)^j = γ^j η_m(j).
```

When `m` divides `j` this is `m β^{j/m}`; otherwise it is `0`. Every fibre, not only the subgroup, has its power sums supported on the multiples of `m`, and on that class the sum is `m` times a monomial in `β`. The factor `m` in sections 64 and 65 is `η_m` on those exponents. By the inversion above it is the sum of the Ramanujan layers `c_d` for `d | m`.

`[T]` On `μ_16 ⊂ F_97`, for each fibre of `x ↦ x^4` and each exponent `1, …, 8`, the power sum equals `4 β^{e/4}` when `4` divides the exponent and equals `0` otherwise. For every `q ∈ {1, 2, 4, 8, 16, 32}` and every `n ≤ 2q`, the sum of `c_d(n)` over `d | q` equals `η_q(n)`, and `c_q(q) = φ(q)`.

Von Sterneck's evaluation at `q = 2^k`, `k > 1`, is the explicit layer:

```
c_{2^k}(n) =  φ(2^k)     if 2^k divides n,
            = −2^{k−1}    if 2^{k−1} divides n and 2^k does not,
            =  0          otherwise.
```

`[T]` The same range of `q` and `n` matches this trichotomy.

The primitive layer is therefore nonzero on two dyadic classes: exact valuation `k − 1`, with value `−2^{k−1}`, and valuation at least `k`, with value `+2^{k−1}`. A syndrome carried by that layer does not satisfy the one-class hypothesis of the frequency split. The cyclotomic factorization separates primitive from imprimitive frequencies; it does not put the primitive layer onto a single residue class modulo `2^k`.

The Fourier formula on the totient page is one bin of the same transform: `φ(n) = Σ_{k=1}^n gcd(k, n) exp(−2π i k / n)`. For `n = 2^a` one has `gcd(k, n) = 2^{min(v_2(k), a)}`, so the summand depends on the valuation only. The formula computes `φ(n)`. It does not count challenges.

## The unit group has no single generator `[D]`

The order of `(Z/nZ)×` is `φ(n)`. The group is cyclic precisely for `n = 1, 2, 4, p^k, 2p^k` with `p` an odd prime. For `k ≥ 3`,

```
(Z/2^k Z)× ≅ C_2 × C_{2^{k−2}},
```

and the exponent is the Carmichael function `λ(2^k) = 2^{k−2} = φ(2^k)/2`. There is no primitive root modulo `2^k`.

Rader's algorithm uses a generator of `(Z/pZ)×` for a prime transform length `p`, a cyclic group of order `φ(p) = p − 1`, and rewrites the additive transform as a cyclic convolution of that length. The length at the answer point is a 2-power at least `8`. Its unit group is a product of two cyclic groups, so there is no single generator to index such a convolution. The additive group of the domain is cyclic, which is the group Cooley–Tukey factors.

`φ` itself is multiplicative because of the Chinese remainder theorem: if `gcd(m, n) = 1` then `(Z/mnZ)× ≅ (Z/mZ)× × (Z/nZ)×`. That is the prime-factor algorithm's reindexing, and it requires coprime factors. The prime-power formula `φ(2^k) = 2^{k−1}` counts the odd residues, which are the exponents of the primitive `2^k`-th roots, which are the roots of `Φ_{2^k}`.

## The quantum circuit is the same factorization `[P]`

On `n` qubits the quantum Fourier transform is the discrete Fourier transform of length `N = 2^n`, applied to amplitudes. The page writes a basis state as a product, up to a reversal of the output qubits,

```
QFT(|x⟩) = N^{−1/2} ⨂_{j=1}^{n} ( |0⟩ + ω^{x · 2^{n−j}} |1⟩ ),
```

built from Hadamard gates and controlled phase gates `R_k = diag(1, exp(2π i / 2^k))`. The identity underneath the circuit is classical. With `k = Σ_j k_j 2^j` and `ω` of order `2^n`,

```
ω^{x k} = ∏_j (ω^{2^j})^{k_j · (x mod 2^{n−j})}.
```

Bit `j` of the frequency contributes a phase of order `2^{n−j}`, and that phase depends on `x` only through its least significant `n − j` bits. The gate `R_{n−j}` is that phase. The Hadamard gate is the length-2 transform on a single bit.

`[T]` In `F_17`, with `ω = 2` of order `8`, the product reproduces `ω^{xk}` for every `x, k < 8`.

Deleting the controlled phases leaves one Hadamard gate on each qubit. The page records that this is the other Fourier transform on the same register: the bits are read as the Boolean group `(Z/2Z)^n` rather than as the cyclic group `Z/2^n Z`. The Boolean transform is a tensor product, with no twiddle, because the group is a direct product of groups of order `2`. Its character is `∏_j (−1)^{x_j k_j}`. At `x = k = 1` and `N = 8` that value is `−1`, while the cyclic character is `ω = 2`.

Section 20 is this product formula, written as the multilinear extension `Û(x, x^2, x^4, …)`. Section 21 is the Boolean reading: on the box, a non-codeword is far from the code, and no inequality transfers that distance to the curve `Γ` where the bits are the digits of one element. The controlled phases are the identification that glues the box into the cyclic group. Removing them leaves the Boolean transform, and section 21 shows that distance on the box does not transfer to the curve.

A word constant on the cosets of a subgroup is an abelian hidden-subgroup instance. The transform of the indicator of the subgroup `μ_m` is supported on the annihilator, the frequencies divisible by `m`. That support is `η_m`, already exact in section 64; Fourier sampling returns elements of the same annihilator one at a time. The fibre theorem says that, at this excess, the bad locators are the cosets of that subgroup. Scroll note §30(b) records the matching limitation: Fourier sampling names a stabiliser, and a configuration with trivial stabiliser is outside the promise. The frequency split is the exact form of that limitation for a one-class syndrome of weight `m`.

Coppersmith's approximate transform drops the controlled phases of small angle, the gates `R_k` for large `k`, and the gate count falls from `O(n^2)` to `O(n log n)`. Those gates are the deep twiddles. The key equation asks for exact zeros. Dropping a phase does not preserve them.

The finite-field formula on the same page is a different transform. For a linear map `φ: F_q → F_p` it sends `|x⟩` to `q^{−1/2} Σ_y ω^{φ(xy)} |y⟩`, an additive character sum. The syndrome is the multiplicative transform on `μ_N`. Unitarity of either full matrix says the complete set of frequencies determines the word. The key equation keeps a window of `c` coordinates. A coordinate projection of a unitary matrix is not unitary, which is why the cyclotomic diagonalization of the full circulant does not pass to the window.

Measurement returns one basis vector. A sample can show that a frequency occurs. The bound required here is an upper bound on the number of challenges, and a sample does not give one. The change in query cost for a quantum prover, scroll note §30(a), rescales the target `ε` and leaves this count unchanged.

## Where this stops

The frequency split uses a window of length `2m` and weight `m`, so each sector of positive index is one coefficient. At quotient excess above 1 a sector polynomial has positive degree. A row then sees several coefficients of one sector, and two nonzero sectors can share a challenge while every constant term stays nonzero. The primitive-layer sums meet two dyadic classes, so they do not fall under the one-class hypothesis either.

A general pencil has a syndrome on every class. The rows mix sectors, the sum of sections 66–68 returns, and a challenge can be produced by cancellation. Equidistribution was not used. The prize is not proved.

## The same statement as a sampled wave `[D]`

A dyadic rational is an integer over a power of two. On the circle the phases `k/2^n` are those numbers modulo 1. They are the only phases with a finite binary expansion, and the phase gates `R_k = exp(2π i / 2^k)` of the quantum circuit are evaluations at those phases. The domain `μ_N`, `N = 2^n`, is one cycle of a periodic wave sampled on that grid. The samples are equally spaced. Halving the grid stays on the grid. Dividing the step by an odd integer leaves it: `1/3` is not dyadic, and a coprime factorization of the length is a different sampling lattice. The ring `Z[1/2]` is closed under addition and halving and not under division, which is why the fold that exists inside this grid is repeated halving.

A codeword of degree less than `k` is a band-limited wave on that cycle: a trigonometric polynomial using only the lowest `k` harmonics. The menu rates `1/2`, `1/4`, `1/8`, `1/16` are the fraction of the Nyquist band that may be occupied. A received word is the same `N` samples with some of them corrupted. The fraction corrupted is `δ`. One round of the fold pairs the samples half a cycle apart, at `x` and `−x`, and replaces the pair by one sample on the squared grid, mixed by a phase `z`. Each later round halves the grid again. A challenge is one choice of that mix. It is bad when the folded samples still lie on a legal low band. The proximity gap asks for the largest `δ*` such that many bad mixes are possible only when the original samples were already close to one legal wave, and for a proof that past `δ*` a genuine interference pattern produces too many such mixes. On the rate-`1/2` menu the answer point stands at rung `8193`, one sample past the dyadic length `8192`, with `δ* = 0.49219`. The known attack is a two-tone pattern, the two monomials, whose folds stay coherent on a positive fraction of the mixes.

The fibre count is the case of a periodic burst. Interference constant on the blocks of length `m` — the same error on every `m`-th sample of the cycle — is a pullback. The mixes that clean it are the mixes aligned with those blocks, one per fibre of `x ↦ x^m`, and there are `N/m` of them, or one fewer when the mix has a pole on the image. A burst that is not aligned with the blocks produces no extra clean mix, at window `2m` and weight `m`.

The S-transform is the nearest standard time–frequency picture, and it is a different window. Stockwell’s formula phase-corrects a continuous wavelet whose window is Gaussian of width proportional to frequency,

```
S_x(t, f) = ∫ x(τ) |f| exp(−π (t−τ)² f²) exp(−2π i f τ) dτ,
```

and the discrete form shifts the DFT by a voice `m` and multiplies by `exp(−π p² / m²)` before the inverse transform. The window shortens at high frequency, so a high-frequency burst is sharp in time and broad in pitch. The fast version is invertible and keeps as many points as the signal. The page records that this linear windowed analysis has no Wigner cross term.

The fold uses the dyadic partition instead of that Gaussian. Daubechies wavelets are non-smooth at the dyadic rationals; the branch points of the fold tree are those points. A Gaussian taper blurs a bin. The key equation asks for an exact zero, so the taper is the same kind of approximation as dropping a deep phase gate. The cross term the S-transform is built to avoid is the open term here: on a general pencil the even-harmonic track and the odd-harmonic track are both present, and their sum can vanish when neither track does. A one-class syndrome is the case in which one track is silent, the cross term is absent, and the fibre count closes. The prize, read as a statement about waves, is the exact dyadic filter bank of one sampled cycle: how many phase mixes of the octave decimation can look low-band, for a wave that is not. The prize is not proved.

## The phase-locked window transform `[P]`

The Gaussian in the S-transform is replaced by the exact dyadic window, and the phase is locked to absolute time as in Stockwell's correction and in the quantum circuit. Let `N = 2^n`, let `ω` have order `N`, and write `g = gcd(m, N)`. The representatives of the cosets of `μ_g` are `c = ω^i` for `0 ≤ i < M`, `M = N/g`. For a word `u`,

```
W(u)(c, m) = Σ_{ζ^g = 1} u(c ζ) (c ζ)^m.
```

The sum runs over one fibre. The factor `(c ζ)^m` rather than `ζ^m` is the phase lock: `W(u)(c, m) = c^m Σ_ζ u(c ζ) ζ^m`.

`[P]` **Partition.** The fibres partition `μ_N`, so

```
Σ_c W(u)(c, m) = Σ_x u(x) x^m.
```

Summing the windows recovers the Fourier bin. The transform is linear in `u`, so a pencil passes through it as `W(u) + z W(v)`, with no product inside a window.

`[P]` **A pure tone has three states.** Let `u(x) = x^a`. The inner sum `Σ_ζ ζ^{a+m}` equals `g` when `g` divides `a + m` and equals `0` otherwise, so

```
W(u)(c, m) = g c^{a+m}    if g | (a + m),    and 0 otherwise.
```

The geometric sum on the representatives then gives the trichotomy.

- *Dead.* `g` does not divide `a + m`. Every window is `0`, and the bin is `0`.
- *Cancelling.* `g` divides `a + m` and `N` does not. Every window is nonzero, and the windows sum to `0`. The bin vanishes by cancellation across the quotient.
- *Coherent.* `N` divides `a + m`. Every window equals `g`, and the bin equals `N`.

`[P]` **The cancelling phases are a 2-group.** In the cancelling and coherent states the window values on `c = ω^i` are `g ω^{i(a+m)}`. For a difference `δ` with `v = v_2(δ)`, the set `{ω^{i δ} : 0 ≤ i < M}` has

```
2^{min(v_2(M), n − v)}
```

elements when `v < n`, and one element when `v ≥ n`. The proof is the fundamental theorem on the exponent: `δ = 2^v · odd`, multiplication by the odd unit is a bijection of `Z/NZ`, and an arithmetic progression of step `2^v` and length `M = 2^{n−s}` meets `2^{min(n−s, n−v)}` residue classes modulo `2^n`. That cardinality is the order of a cyclic 2-group, hence equals `Σ_{d | q} φ(d)` for `q` equal to the cardinality. The divisor sum is counting the same set; it is not an extra constraint.

`[P]` **Two tones.** Let `u = x^a` and `v = x^b`, both live at scale `g`, so each window root is `z(c) = −c^{a−b}`. The number of distinct window roots is the cardinality above, applied to `δ = a − b`. The global bin `S_m(u) + z S_m(v)` is one affine function of `z`.

- Both coherent: the global root is `z = −1`, and every window vanishes there.
- One cancelling and one coherent: the global root is `z = 0`, the root that selects the cancelling tone, and every window of that tone is nonzero at the root. The bin is silent because the windows cancel, not because they vanish.
- Both cancelling or both dead: the global bin is `0` for every `z`.

So a single Fourier bin of a pure two-tone pencil never needs a partial dissent count. Either the windows vanish together, or the silence of the bin is the complete character sum of a nontrivial power on the quotient. Partial dissent, a barycenter of unequal window roots, needs a word that is not a monomial or a locator that couples several frequencies. That is the same gap as the sum of the two sector pairings: the transform isolates it as the failure of the trichotomy.

`[P]` **One coset.** If `u` and `v` are supported on a single coset of `μ_g`, every window but one is `0`. The global ratio equals that window's ratio. A burst that fills one dyadic window has no cross-window cancellation. A pullback is the opposite support condition, constant across windows, and its window roots agree for the same reason the fibre theorem gives one challenge per image locator.

`[T]` Harness `experiments/o026zzza_window_transform.py`, `N = 8` in `F_17` and `N = 16` in `F_97`. Partition, phase lock, the monomial formula, the image cardinality, the two-tone trichotomy, and the one-coset ratio all agree.

The transform sees every frequency as a sum of phase-locked dyadic windows, and the totient counts the distinct phases in a cancelling tone. It does not bound the number of bad challenges of a general locator. A locator couples the frequencies, the row becomes a sum of window pairings at several scales at once, and the root of that sum can sit where no window is singular. The prize is not proved.

## The three together `[D]`

The Fourier transform of the domain is a field automorphism of the code, and each ingredient makes one piece of that sentence true. The smooth domain makes the sample points a group, so its characters are the monomials `x ↦ x^j`. Reed–Solomon geometry says those same monomials are the basis of the code: a word is legal exactly when a block of those character sums vanishes, and the key equation is the Hankel form of the block. The split prime puts every root of unity in `F_p`, so the character table is a Vandermonde matrix over the base field. A fold, a fibre sum, a phase-locked window, and a layer of exact order `2^k` are then linear maps of the code, defined over `F_p`, and they land on a Reed–Solomon code on the quotient. The sum `Σ_{d | M} φ(d) = M` counts challenges the verifier can sample.

Drop the smooth domain and a fold no longer maps the code to itself. Drop the split prime and the fibres are conjugate tuples in an extension of degree `φ(d)`, not challenges in `F_p`. Drop Reed–Solomon and the group transform remains, but a fold does not land on a code of the same kind, and the key equation is no longer linear in the mix. The conjunction does not make a random pencil worse than a random point set. It adds the torsion cosets, which a random point set does not have, above the Johnson radius. The same three facts are the descent that can name that family.

## The ring `[D]`

Place `N = 2^n` ports equally around a ring, or take one period of a comb whose teeth are exact harmonics of the repetition rate. A legal field occupies only azimuthal numbers below a cutoff. On this ring those harmonics are the monomials, so the cutoff is the Reed–Solomon condition. Exact commensurability is the split: the octave of every tooth lands on a tooth, and every dyadic subharmonic is still a mode. Frequency doubling then maps legal fields to legal fields on the coarser ring. A tone constant on the blocks of a dyadic partition is an eigenmode of that decimation. It stays dark, or stays bright, for many settings of the carrier-envelope phase. A field that is dark only in the integrated bin, while the arcs stay bright, is the cancelling state of the window transform. It is not an eigenmode.

## What the physics literature already measured `[D]`

Telle, Steinmeyer, Dunlop, Stenger, Sutter, and Keller, *Applied Physics B* **69**, 327 (1999), proposed the beat `2f_n − f_{2n} = f_0`. Jones, Diddams, Hall, and coworkers, *Science* **288**, 635 (2000), measured it on an octave-spanning Ti:sapphire comb; Apolonski et al., *Physical Review Letters* **85**, 740 (2000), did the same. Fortier and Baumann, *Communications Physics* (2019), and Diddams, Vahala, and Udem, *Science* **369**, eaay3676 (2020), review the lock as the device one builds. Dispersion is the split failing: group delay and phase delay differ, and the octave misses the tooth.

Lin, Fürst, Strekalov, and Yu, *Applied Physics Letters* **103**, 181107 (2013), phase-match second harmonic on four arcs of a BBO whispering-gallery disk, about `4.6 %/mW`, because the index oscillates around the circumference and the azimuthal number is conserved. Chembo, Strekalov, and Yu, *Physical Review Letters* **104**, 103902 (2010), show a Kerr comb in that geometry is stable only while dispersion keeps the modes on the equal grid.

Hofstadter, *Physical Review B* **14**, 2239 (1976): a lattice electron in magnetic flux `p/q` has exactly `q` subbands, and irrational flux has a Cantor spectrum with no finite cell. Aubry and André, *Annals of the Israel Physical Society* **3**, 133 (1980), prove localization for an irrational period. Das and Christ, arXiv:1909.10191, put the Harper model on a ring of cold atoms and see the transition on a commensurate ring of eight sites with `α = 5/8`. Coherent sampling in a power-of-two FFT is the engineering form of the same trichotomy: an integer number of cycles puts the tone in one bin, and anything else leaks.

None of these papers counts how many envelope phases a corrupted field can still look locked at. That count is the prize. They stabilize the one phase that works.

## An experiment that tests the gap, and does not prove it `[D]`

A laboratory closes finitely many lengths, one noise floor, and the archimedean place. The prize quantifies every split prime and every length at `ε* = 2^{−128}`. The protocol below is the prize's decision run on the ring. A positive result is a measurement of the gap. It is not a proof. The prize is not proved.

**Apparatus.** A mode-locked laser, microstructure fibre, and an `f–2f` interferometer as in Jones et al. (2000). Insert a programmable waveshaper on the comb before the interferometer. The waveshaper writes a complex mask on `N = 256` resolved teeth, `N = 2^8`. A legal mask is the spectrum of a polynomial of degree less than `k = N/2`: the lowest `k` time samples, Fourier-transformed onto the teeth. The repetition rate and the carrier-envelope offset are both locked, then the offset lock is opened and the envelope phase `z` is scanned by a piezo on the interferometer delay, over a full turn, in `1024` equal steps.

**Corruption.** For a fraction `δ` of the `N` time samples, replace the sample by an independent draw of the same amplitude. Transform back to the teeth and load the mask. The two-tone control is the mask of `x^{a} + z_0 x^{b}` with `a − b` a power of two, the pattern whose window roots are the 2-group counted above. The periodic-burst control is a mask constant on the cosets of `μ_m`, `m = 4`.

**Readout.** At each envelope phase, record the `f–2f` beat note and the residual on the octave tooth after subtracting the best band-limited fit of degree less than `k/2` on the decimated grid. Declare the phase bad when that residual is within the tooth's own shot-noise distance of a legal short codeword. The fraction of bad phases is the laboratory `ε`. Repeat for `δ` from `0.40` to `0.55` in steps of `0.01`, twenty masks each, plus the two controls at every `δ`.

**Decision.** The gap is present if there is a `δ*` such that, below it, every random mask has either fewer than `1/N` bad phases or, when it has many, the reconstructed time signal is within distance `δ` of one legal polynomial, and above it the two-tone control has a bad-phase fraction bounded away from zero while remaining far from every legal polynomial. The burst control must show a bad-phase count of `N/m` or `N/m − 1`, the fibre count, and the random masks at the same `δ` must not exceed it. The shot-noise threshold is fixed before the scan, from the unlocked comb with the legal mask loaded.

**Falsification.** The gap is absent if a random mask below the two-tone onset has many bad phases and is far from every legal polynomial, or if the burst control produces a bad-phase count larger than `N/m` by more than the phase-step resolution `1024^{−1}`.

**The split prime, run on the same masks.** Digitize each mask as integer samples in `F_p` with `p = 65537`, so `256 | p − 1` and `μ_256 ⊂ F_p`. Evaluate the key equation at every field element, not at `1024` phases. This arm is exact. It tests the fibre count and the two-tone image size in the split prime the optics cannot represent. Agreement of the optical bad phases with the reduction of those field elements, to within one phase step, is the check that the ring and the field are the same experiment. A discrepancy is dispersion or leakage, the split failing, and the optical arm is then not a measurement of the code.

**What would still be open if the gap is seen.** `N = 256` and `p = 65537` are below the answer point. Rung `8193` at rate `1/2` needs length `128 · 8193` and a prime near `2^{256}`. The experiment does not reach `ε* = 2^{−128}`, and a finite census does not bind every prime. The prize is not proved.

## The necessary condition `[D]`

The specialty is the necessary condition for a bad set of prize scale. The fold is a field-linear automorphism of the code: it sends Reed–Solomon words on `μ_N ⊂ F_p` to Reed–Solomon words on the quotient, and it does so inside `F_p` only because the domain is the group, the code is the span of the characters, and the prime splits. A pattern fixed by some scale of that automorphism is coherent in the window transform. Its bad phases repeat, one per fibre or one per invariant support, and the totient sum, or the binomial count of those supports, is the size. The two-monomial family is one coherent pattern, and its census crosses `ε*|F|` at rung `8193`. That is the sufficient side.

The necessary side is the converse. A pattern in the dead state has no window to repeat. A pattern in the cancelling state silences a bin by a character sum and does not repeat across phases. So a bad set larger than the generic scroll intersection occurs only in the coherent state, at some scale. Once that is granted, the size is the census of coherent patterns, which is already computed, and the prize is the comparison of that census with `ε*|F|`. No fourth structure is required. Equidistribution, a Weil bound, and a robust uncertainty inequality are names for this same converse, not extra inputs.

What is proved toward the converse is the fibre theorem at window `2m` and weight `m`, and the monomial trichotomy: cancelling does not produce a repeated root. What is not proved is the converse for a general pencil at every scale. The prize is not proved.

## Bad challenges in the specialty `[P]`

Let `N = 2^n`, `μ_N ⊂ F_p` with `N | (p − 1)`, and let `g | N`. Write `M = N/g` and let `c` run through the representatives `ω^i`, `0 ≤ i < M`. For a word `f` and a frequency `m` with `gcd(m, N) = g`,

```
W(f)(c, m) = Σ_{ζ^g = 1} f(c ζ) (c ζ)^m,        Σ_c W(f)(c, m) = Σ_x f(x) x^m.
```

The second identity is the partition of the domain. Each `c` and each `ζ` lies in `F_p`. The map `f ↦ W(f)` is the field-linear automorphism of the specialty: it sends a Reed–Solomon word to a Reed–Solomon word on the quotient, sector by sector.

For a pencil `u + z v` and a split locator `Λ = Σ_i λ_i X^i` of a `t`-set, the key-equation row `j` is the sum of the windowed rows

```
Σ_c Σ_i λ_i W(u + z v)(c, i + j) = Σ_c (A_{c, j} + z B_{c, j}).
```

`[P]` **Expression.** A field element `z` is a bad challenge at distance `t` if and only if some split locator makes every row of that sum vanish. Correlated agreement is the case in which some locator makes every row vanish for every `z`.

The three states are properties of the summands, not of the sum.

- *Coherent.* `A_{c, j} + z B_{c, j} = ρ(c) (A'_j + z B'_j)` with one ratio `z` for every centre. The sum vanishes exactly when the image locator's row vanishes. The bad challenges are the values of that ratio on `μ_M`, at most `Σ_{d | M} φ(d) = M` of them, or `M − 1` if a pole meets `μ_M`.
- *Dead.* Every summand is `0`. The scale contributes no root.
- *Cancelling.* The sum is `0` at a `z` for which no summand is `0`. The bin is silent and `z` is not a challenge of any window, hence not a challenge of the quotient.

`[D]` A bad challenge of prize scale is a coherent one: the windows agree, and `z` is a bad challenge of the folded code. A cancelling root is one root of one row and does not repeat.

`[X]` The second sentence is false for the sum over centres. The fibre challenges constructed below are cancelling across the size-2 windows, and there are `M` of them. The prize is not proved.

## Coherence, and a construction `[P]`

Coherence of the windows is one ratio at every centre. Coherence on the quotient is one ratio for the image locator, which may be a sum of dissenting windows. The bad challenges that the specialty constructs are the second kind.

Let `N = 8`, `p = 17`, `ω = 2`, and let the words be the pullbacks of

```
ũ = (7, 4, 11, 15),    ṽ = (2, 0, 15, 8)
```

on `μ_4 = {1, 4, 16, 13}`, in that order. The code is the polynomials of degree less than `4`. For each `β ∈ μ_4` the fibre locator is `X^2 − β`, and the quotient key equation in powers `1` and `2` has the root

```
z(β) = − (−β S_1(ũ) + S_2(ũ)) / (−β S_1(ṽ) + S_2(ṽ)).
```

`[T]` The four roots are `z(1) = 7`, `z(16) = 1`, `z(4) = 15`, `z(13) = 11`. Each is bad for its own fibre and for no other pair. Harness `experiments/o026zzzb_coherence.py`.

`[T]` At `β = 4`, `z = 15`, the fibre is `{2, 15}`. The size-2 window row of `X^2 − 4` in powers `2` and `4` is

| centre | `A` | `B` | ratio |
|---|---|---|---|
| `1` | `9` | `5` | `5` |
| `2` | `0` | `0` | dead |
| `4` | `8` | `14` | `14` |
| `8` | `8` | `2` | `13` |

None of the live ratios equals `15`. The sum of the rows is `8 + 15 · 4 = 0` in `F_17`, and `u + 15 v` agrees with a polynomial of degree less than `4` off `{2, 15}`.

So a bad challenge is built as follows. Pull the pencil back from the quotient, take the fibre locator `X^2 − β`, and take the quotient ratio `z(β)`. The windows need not agree. Their barycenter is `z(β)`, the split prime puts `β` and `z(β)` in `F_p`, and Reed–Solomon geometry on the quotient makes that one ratio a real agreement on the big domain. The four challenges are the coherent states of the quotient. Across the windows they are cancelling states. Window-coherence, one ratio at every centre, is a stricter demand; a search of `200` random pencils found no non-fibre pair whose windows agreed and whose common ratio was bad. The prize is not proved.

## The image, at the unique radius `[T]`

The average `E(Λ, z) = Σ_c (A_c + z B_c)` vanishes for every bad locator, fibre or not: it is the key-equation row. The square sum of the same residuals does not separate them either. Both are nonzero for a fibre and for a non-fibre.

`[T]` Harness `experiments/o026zzzc_level_image.py`. `N = 8`, `p = 17`, degree less than `4`, distance exactly `2`, the unique radius `(N − k)/2`. Seed `1`, `80` pencils that are not pullbacks: `69` have at least one such challenge, with image sizes `1` (`34`), `2` (`19`), `3` (`13`), `4` (`1`), `5` (`2`). Two non-fibre supports never meet at the same challenge, and the largest number of non-fibre supports at one challenge is `1`. Four of the `69` happen to use only fibres. The first pencil is bad at `z = 9` on the non-fibre `{8, 15}` alone; both rows have average `0` and square sums `1` and `15`.

`[T]` Seed `2`, `40` pullbacks along `x ↦ x^2`: `24` have image size `4`, `10` have size `3`, one has size `16`, five have none. No non-fibre support is bad. Size `4` is `N/2`, one challenge per fibre; size `3` is the pole on the image; size `16` is one degenerate pencil.

The same pattern at `N = 16`, degree less than `12`, distance exactly `2`, in a session run of `10` unstructured pencils and `6` pullbacks: unstructured images of size `1` or `2`, never two non-fibres at one challenge; pullback images of size `8` or `7`, and no non-fibre. That run is not in the harness.

At this radius unique decoding already forbids two supports at one challenge, so a large level set cannot appear. What the specialty changes is the image. A pullback produces one challenge per fibre. A pencil that is a pullback at no scale produces a handful, each from its own locator, square sum nonzero. The answer point sits past this radius, where one challenge can have many supports. That is where a second image, not made of fibres, could still appear. The prize is not proved.
