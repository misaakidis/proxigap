# THE PRIZE — ROUND 282 (analytic): the sparse-relation question, put in closed form — **the count of ternary relations in `𝔭` is an exact average of Dirichlet kernels along one geometric orbit**, `N = \frac1p\sum_λ\prod_{i<h}\frac{\sin(3πλα^i/p)}{\sin(πλα^i/p)}`, whose `λ=0` term is `3^h/p` and whose remaining terms carry a **sign equal to the parity of how many orbit points land in the middle third of the circle** — so the cancellation the campaign needs is a *parity of an orbit statistic*, and the middle third is exactly the gap of the balanced-ternary Cantor set that R169 identified as the separated member of the fiber IFS; the subset-sum version has modulus `2^h\prod_i|\cos(πλα^i/p)|`, i.e. **the Fourier transform of a Bernoulli convolution with ratio `α`**, which places rungs 3 and 4 on Erdős's problem exactly where R169 put them. Also: the canonical form of the question, the unconditional `w ≥ p^{2/h}` certificate with R170's verdict on sharpening it, and the `𝔮`-adic parity `𝔮\mid D \iff w` even (R169-A recovered in one line)

**2026-08-18.** Analytic only. Continuing the single question both gates now reduce to (R281 §17).

---

## 1. The question, canonicalised

Let `n = 2^v`, `h = φ(n) = n/2`, `K = ℚ(ζ_n)`, `p ≡ 1 \pmod n`, and `𝔭` the prime of `O_K = ℤ[ζ]`
determined by `ζ ↦ α ∈ 𝔽_p` of order `n`.

By R281-C the adversary escapes the char-`0` classification **only** if `𝔭` divides a nonzero element
of height one. Three reductions put that in canonical form.

- **Signs become exponents.** `−1 = ζ^{n/2}`, so a `\{0,\pm1\}`-combination is a `\{0,1\}`-combination:
  the question is about a **subset** `S ⊆ ℤ/n` with `\sum_{i∈S}ζ^i ≡ 0 \pmod 𝔭`.
- **Antipodal pairs are free.** They vanish identically (281-A), so we may take `S` antipodally free,
  `S ∩ (S+n/2) = ∅`, hence `|S| ≤ h`.
- **Fold to the `ℤ`-basis.** With `\{ζ^i\}_{i<h}` a `ℤ`-basis and `ζ^{i+h} = −ζ^i`, `S` becomes a
  **ternary vector** `ε ∈ \{0,\pm1\}^h`, `ε ≠ 0`, and

> ### the question is: **can `\displaystyle\sum_{i<h}ε_i\,α^{\,i} ≡ 0 \pmod p` for a nonzero ternary `ε` of weight `w`?**  Equivalently: does the relation lattice `𝔭 ⊂ ℤ^h` (index `p`) contain a nonzero ternary vector?

This is R111's `L` verbatim, reached from the *downstairs* side. The two gates are the same lattice.

## 2. What is unconditional, and why it cannot be sharpened

**(a) The norm certificate.** `\deg D < h = \deg Φ_n`, so `D(ζ) ≠ 0` and `N(D) ∈ ℤ∖\{0\}` is divisible
by `p`, whence `|N(D)| ≥ p`. For `D` of degree `< h`, evaluation at the `h` primitive roots satisfies
`\sum_{j\text{ odd}}|D(ζ^j)|^2 = h\|ε\|_2^2`, so AM–GM on `|N(D)|^2 = \prod_j|D(ζ^j)|^2` gives

> `p^{2/h} \;≤\; |N(D)|^{2/h} \;≤\; \tfrac1h\sum_j|D(ζ^j)|^2 \;=\; \|ε\|_2^2 \;=\; w.`
>
> ### **Unconditionally: any ternary relation has weight `w ≥ p^{2/h}`.**

**(b) And that is the end of that road.** R170 measured the two sources of slack in this chain: the
index term `\mathrm{Res}/p = 1` at every prime tested (the shortest relation generates `𝔭` — zero
index slack), so *all* the looseness is the AM–GM flatness defect, whose value is the
random-polynomial Mahler gap `e^γ` — a **typical** value, hence not attainable as a worst-case
bound. **Do not try to sharpen the `ℓ^2` certificate.** (R279 §5 names the reason structurally: it is
a Ridge object applied to a Lasso problem.)

**(c) The ramified parity, in one line.** `𝔮 := (1−ζ)` has residue field `𝔽_2` and `ζ ≡ 1 \pmod 𝔮`, so
`D ≡ \sum_iε_i \pmod 𝔮`, and for a ternary vector `\sum_iε_i ≡ w \pmod 2`. Hence

> `𝔮 \mid D \iff w` **is even** — R169-A's parity ("a same-weight collision needs an even number of
> odd coordinates"), recovered from the ramified prime in a single congruence.

## 3. The exact formula: a Dirichlet kernel along one geometric orbit

Count by characters. With `e_p(x) := e^{2πix/p}` and `\sum_{c∈\{0,\pm1\}}e_p(λcα^i) = 1 + 2\cos(2πλα^i/p)`:

> ### `\displaystyle N_{\mathrm{tern}} \;=\; \#\{ε ∈ \{0,\pm1\}^h : \textstyle\sum_i ε_iα^i ≡ 0\} \;=\; \frac1p\sum_{λ∈ℤ/p}\ \prod_{i=0}^{h-1}\Big(1 + 2\cos\tfrac{2πλα^i}{p}\Big).`

And `1 + 2\cos θ = \dfrac{\sin(3θ/2)}{\sin(θ/2)}` (from `\sin 3x = \sin x\,(1+2\cos 2x)`), i.e. the
**Dirichlet kernel of order 1**. For height `H` the same computation gives `D_H(θ) = \frac{\sin((2H+1)θ/2)}{\sin(θ/2)}`.

> ### **The sparse-relation count is an average, over the `p` additive characters, of a product of Dirichlet kernels evaluated along the single geometric orbit `\{λα^i\}_{i<h}`.**

This is R134's holonomy identity (`ρ_σ(𝔭) = \frac1p\sum_c\prod_jθ_3(cα^j/p)`) with the Gaussian weight
replaced by the exact ternary one, and it is the same object Li–Wan's sieve expands (R185). **It is
the downstairs and upstairs halves in one line.**

## 4. Where the cancellation lives: a middle-third parity

Split off `λ = 0`:

> `N_{\mathrm{tern}} \;=\; \dfrac{3^{\,h}}{p} \;+\; \dfrac1p\sum_{λ≠0}\prod_{i<h}D_1\!\big(2πλα^i/p\big).`

The first term is the count one expects from pure density. Everything else is a **signed** sum, and
its sign is completely explicit:

> `1 + 2\cos θ < 0 \iff θ ∈ \big(\tfrac{2π}{3},\tfrac{4π}{3}\big)` — the **middle third** of the circle.
>
> ### Hence `\mathrm{sign}\prod_i D_1(2πλα^i/p) = (-1)^{M(λ)}`, where `M(λ) := \#\{\,i<h : \{λα^i/p\} ∈ (\tfrac13,\tfrac23)\,\}`. **The cancellation the campaign has been looking for is the parity of how many points of one geometric orbit land in the middle third of the circle.**

Two things this says immediately.

- **It is a parity, not a magnitude.** Every method the campaign priced dead — moments, theta bounds,
  entropy, LP, SDP — sees `|\prod D_1|` and never `(-1)^{M(λ)}`. That is *why* they all reproduced the
  density term and missed the rest: **they were bounding a signed sum by its absolute value.** This is
  the precise, formula-level version of R281's lesson that vanishing sums are invisible to magnitudes.
- **The middle third is not a coincidence.** `\{0,\pm1\}` digits with the middle third excluded is the
  **balanced-ternary Cantor set** — which R169 identified as the *separated* member of the fiber IFS
  `x ↦ (x+ε)/α` (the Sierpiński gasket being the `α=2` member). The self-similar picture of R169 and
  the character sum of R134 are the same object: `M(λ)` counts how often the orbit visits the Cantor
  gap.

## 5. The subset version is a Bernoulli convolution

Do the same count with `\{0,1\}` digits instead of `\{0,\pm1\}`:

> `\displaystyle \#\{S ⊆ [h] : \textstyle\sum_{i∈S}α^i ≡ 0\} = \frac1p\sum_λ\prod_{i<h}\big(1 + e_p(λα^i)\big)`, and `\Big|\prod_i\big(1+e_p(λα^i)\big)\Big| = 2^{\,h}\prod_{i<h}\Big|\cos\tfrac{πλα^i}{p}\Big|.`

> ### A product of cosines along a geometric progression **is** the Fourier transform of a **Bernoulli convolution** with ratio `α`. So the subset-sum count is a discrete Bernoulli convolution on `ℤ/p`, and Erdős's problem — for which ratios does `\prod\cos(θα^i)` fail to decay — is *literally* our question.

This is exactly where R169 placed the two rungs, and now it is a derivation rather than an analogy:
rung 4 sits at **Hochman's exponential separation** (our norm certificate `w ≥ p^{2/h}` *is* its
separation hypothesis) and rung 3 at the **`L^q, q→∞` endpoint of Shmerkin's theorem** (the `L^∞`
statement, open even for genuine Bernoulli convolutions). The pointwise-versus-average wall the
campaign has met since R111 is the same wall Erdős's problem has: **transversality gives almost-every
ratio; a single ratio is open.**

## 6. What this changes, and what it does not

**Changes.** The question now has (i) one closed formula, (ii) an explicit sign, (iii) a named
classical home for each rung, and (iv) an explanation of every prior failure that is *structural*
rather than empirical: all of them bounded `|\cdot|` where the content is `(-1)^{M(λ)}`.

**Does not change.** No bound is proved here. The two levers the formula exposes are:

- **the parity lever** — show `M(λ)` is not systematically even; equivalently, show the orbit
  `\{λα^i\}` is not correlated with the Cantor gap. This is a *cancellation* statement of exactly the
  kind R281 showed to be the right species, and it is not an averaging statement;
- **the self-similarity lever** — the product over `i` is a cocycle along the map `x ↦ αx` on `ℤ/p`,
  so `\log\big|\prod_iD_1\big|` is a **Birkhoff sum** for that map. The needed statement is an
  *effective* one about a single orbit of a single map — which is why every ergodic/equidistribution
  input has been "almost every" and never "this one".

**Stated as the next target:**

> ### **Target 282-A.** For the fixed `α` of order `n` in `𝔽_p^×`, bound `\displaystyle\Big|\sum_{λ≠0}\prod_{i<h}D_1(2πλα^i/p)\Big| < 3^{\,h}` — i.e. show the signed remainder does not cancel the density term. Any such bound closes the sparse-relation question, hence (by 281-C) the downstairs gate, hence — since it *is* the upstairs certificate — both.

## 7. Scale (parameters only here)

With `n = 256`, `h = 128`, `p ≈ 2^{255}`:

- the certificate gives `w ≥ p^{2/h} = 2^{510/128} = 2^{3.98} ≈ 15.83`, i.e. **weight `≥ 16`**;
- the density term is `3^{128}/2^{255} = 2^{128\log_23 - 255} = 2^{202.88-255} = 2^{-52.1}`, and with
  the free negacyclic orbit of size `2h = 256` this is the corpus's **`2^{-60.1}`** (R169) —
  **heuristically there are no ternary relations at all, with sixty bits of room**;
- so the gap is not quantitative but logical: `2^{-60}` on average since R143-A, and pointwise open
  for the given prime since R111.

## 8. Status

```
canonical form   nonzero ternary eps in {0,+-1}^h with sum eps_i alpha^i = 0 mod p; equivalently a
                 nonzero ternary vector in the index-p lattice p-ideal -- R111's L, reached from
                 the DOWNSTAIRS side via 281-C. One lattice, both gates.
unconditional    w >= p^{2/h} (norm + AM-GM). R170: cannot be sharpened -- all slack is the
                 typical Mahler gap e^gamma. q-adic parity: q | D iff w even (R169-A in one line).
CLOSED FORM      N_tern = (1/p) sum_lambda prod_{i<h} D_1(2 pi lambda alpha^i / p),
                 D_1(theta) = sin(3theta/2)/sin(theta/2) = 1 + 2 cos theta.
                 = R134's holonomy identity with the exact ternary weight; downstairs and
                 upstairs in one line.
THE SIGN         1 + 2cos(theta) < 0 exactly on the MIDDLE THIRD, so each term carries
                 (-1)^{M(lambda)}, M = #{i : orbit point in (1/3,2/3)}. Every method priced dead
                 bounded the absolute value and therefore could only ever recover the density term.
                 And the middle third is the balanced-ternary Cantor gap -- R169's separated IFS
                 member -- so the self-similar picture and the character sum are one object.
BERNOULLI        the subset version has modulus 2^h prod |cos(pi lambda alpha^i / p)| = the Fourier
                 transform of a Bernoulli convolution with ratio alpha. Rung 4 = Hochman's
                 exponential separation (our certificate IS its hypothesis); rung 3 = the L^infty
                 endpoint of Shmerkin. The pointwise-vs-average wall is Erdos's wall.
Target 282-A     |sum_{lambda != 0} prod_i D_1| < 3^h. Closes the sparse-relation question, hence
                 both gates.
Scale            weight >= 16 unconditional; density term 2^{-60.1}; sixty bits of room on average,
                 pointwise open.
```

## Fences

§1's reduction to a ternary vector is exact and elementary (`−1 = ζ^{n/2}`, antipodal pairs vanish by
281-A, `\{ζ^i\}_{i<h}` a `ℤ`-basis). §2(a) is the corpus's certificate re-derived, with the Parseval
step `\sum_{j\text{ odd}}|D(ζ^j)|^2 = h\|ε\|^2` valid because `\deg D < h` (no aliasing at the
even-index roots); §2(b) quotes R170's **measurement**, not a theorem. §3's identity is exact
character orthogonality, and the Dirichlet-kernel form follows from `\sin 3x = \sin x(1+2\cos 2x)`.
§4's sign statement is exact; **it is not a bound**, and nothing here shows `M(λ)` is unbiased. §5's
identification with Bernoulli convolutions is exact as a formula; the transfer of Hochman's and
Shmerkin's theorems is a *placement* (they are stated for real ratios and Lebesgue-almost-every
parameter, ours is one ratio in `ℤ/p`), and it is the same placement R169 made, now derived rather
than asserted. Target 282-A is a target. No computation was run.

**The prize is not proved.** But the last question is now one line long, its main term is known
exactly, its error term carries an explicit sign, that sign is a parity of a single orbit against the
Cantor middle third — and the reason a hundred rounds of bounds could not touch it is now visible in
the formula itself: every one of them replaced a signed sum by its absolute value.
