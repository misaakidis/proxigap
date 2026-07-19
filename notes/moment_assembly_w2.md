# The moment assembly: convolution spectra, and (V) as near-orthogonality

*2026-07-19. The assembly layer of A2′ (`../plan_V.md`), following the kernel
layer (`jacobi_kernel_w2.md`). One exact identity, three structural
corollaries, and the quantitative random-phase confirmation. Verified in
`experiments/moment_assembly_w2.py` (MA1–MA4 registered in-file).*

## 1. The assembly identity [THM, verified 1e−13]

Let `M_j[k] = g(ρ^j χ_k^2)·g(\overline{χ_k})` be the kernel spectrum
(`jacobi_kernel_w2.md` §2) and

  `C3_J := M_{j_1} \circledast M_{j_2} \circledast M_{j_3}`

its triple **multiplicative (cyclic) convolution** over the character-exponent
group `ℤ/(p−1)`. Then

  `F_3^{\mathrm{dense}}(J;J') \;=\; \frac{\langle C3_J,\ C3_{J'}\rangle}{p^2 (p−1)^4}.`

Verified three independent ways (FFT convolution, the t-line sum, brute force
over all balanced tuples at p=17): relative error ≤ 1e−13. Every constant is
pinned.

## 2. Three structural corollaries

**(a) Paired classes are norms.** `J' ∼ J` gives `S = \|C3_J\|^2` — real,
positive, no cancellation possible. The measured paired exponent `3.00` is
*structural*, and the paired assembly constant is `\sqrt{p−1}` **exactly**:
measured `C = 15.99 / 31.75 / 63.97` at `n = 256 / 1008 / 4092`
(`\sqrt n = 16.0 / 31.7 / 64.0`).

**(b) Cauchy–Schwarz is the exponent-3 barrier.** For any class,
`|S| ≤ \|C3_J\|\|C3_{J'}\| ∼ p^6 (p−1)^3` — exponent 3. The weight-5 truth
`|S| ∼ p^6 (p−1)^{5/2}` sits a full `\sqrt{p−1}` **below** Cauchy–Schwarz:

> **(V) at `k=3, w=2` ⇔ distinct twisted convolution spectra are
> near-orthogonal** — `|\langle C3_J, C3_{J'}\rangle| ≪_ε p^{6+ε}(p−1)^{5/2}`
> for every non-paired `(J;J')`.

This is the sharpest form of the assembly conjecture: one-sided, anchored at
Cauchy–Schwarz, over an explicit finite alphabet.

**(c) The Katz frame, closed loop.** `C3_J[c]` is a convolution of
Gauss-monomial spectra — a finite-field **hypergeometric-type** trace, and
`\circledast` is precisely the Mellin convolution of Katz's *Convolution and
Equidistribution*. So the assembly conjecture is a statement **inside the
framework Katz built**: near-orthogonality of distinct convolution objects =
the FKM joint-independence of the twist family (`properties_of_V.md` P2/P18),
now with the exact objects named. The `k=1` analogue (equidistribution of
Gauss-sum angles over the character group) is classical (Katz). What is
needed is the pattern/joint version for the specific rank-≤3 convolutions
`C3_J` — a posed question for the expert list.

## 3. Quantitative confirmation [MEASURED]

`C(p, \text{class}) := |S|/(p^6 (p−1)^{5/2})` — the random-phase model says
`C = O(1)` for non-paired classes:

- **All non-paired `C ≤ 3`** at every `p ∈ \{257, 1009, 4093\}`; the three
  largest classes hold flat (slopes of `\log C` vs `\log p`: −0.09, −0.11,
  −0.33).
- **MA2's registered two-sided band was mis-designed (honest):** three
  class-pairs have slopes −0.46/−0.55 (extra cancellation — *below* the
  random-phase level, the safe direction), and the class `(0,1,3);(0,2,2)`
  shows slope +0.91 — but this is **recovery from anomalously deep
  cancellation** (C = 0.007 at p=257, rising to 0.09 at p=4093, still < 1),
  and it is the *same* class flagged by the Frobenius r=2 test (purity
  +1.07): its r=1/small-p sizes under-represent its weight. No class exceeds
  the random-phase level anywhere.
- **Degenerate strata are negligible** (MA3): share of |S| from tuples with
  any trivial Gauss argument ≤ 5% at p=4093, decreasing in p.
- **No hidden main term** (MA4): phases of `S` scatter over `(−180°, 180°]`
  with no common direction — the non-paired classes are genuine
  cross-correlations, not a missed resonance.

## 4. Status and hand-off

| item | status |
|---|---|
| assembly identity `F_3 = \langle C3, C3'\rangle/(p^2(p−1)^4)` | **[THM, verified 3 ways]** |
| paired = norms; `C_{\mathrm{paired}} = \sqrt{p−1}` exactly | **[THM]** + measured to 3 digits |
| Cauchy–Schwarz = the exponent-3 barrier | **[THM, one line]** |
| assembly conjecture (near-orthogonality, `\sqrt{p−1}` below C–S) | **[OPEN]** — (V) at `k=3`, final form |
| random-phase law `C = O(1)`, strata negligible, no main term | [MEASURED, 3 primes × 10 classes] |

The open core of (V) at the first cohomological stratum is now: *prove that
two distinct triple Mellin convolutions of Gauss-pair spectra decorrelate at
square-root level.* Next moves (either): (i) sweep #15 — literature on joint
equidistribution of Gauss/Jacobi angle patterns and decorrelation of Mellin
convolutions (Katz C&E, Kowalski et al. sums-of-products); (ii) attempt the
smallest case analytically: `d = 4`, classes with `j ∈ \{0, 2\}` reduce to
quadratic/quartic Gauss sums with known explicit evaluations (Gauss,
Jacobsthal) — a fully classical sub-case that may be provable by hand and
would be the first *proven* non-paired class.