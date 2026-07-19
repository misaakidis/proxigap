# A problem in ℓ-adic monodromy: Gaussian equidistribution of a quadratic subgroup exponential sum

*A focused, self-contained problem for an arithmetic geometer (Katz-school
ℓ-adic monodromy / exponential sums). It is the `w=2` case of a family whose
large geometric monodromy would settle a list-decoding question; here it also
serves as a falsifiable template, since the low moments are known elementarily.
2026-07-19.*

## The sums

Let `p` be an odd prime, `s ∣ p−1`, `d = (p−1)/s`, and `μ_s ⊂ 𝔽_p^×` the subgroup
of order `s`. Fix a nontrivial additive character `ψ` of `𝔽_p`. For
`ξ = (ξ_1, ξ_2) ∈ 𝔽_p^2` set

  `P(ξ) = \sum_{a∈μ_s} ψ(ξ_1 a + ξ_2 a^2)`.

We are interested in the distribution of `P(ξ)` as `ξ` ranges over `𝔽_p^2`, in the
regime `s → ∞` with `s ≈ p^{1/2}` (more generally `p^δ`, any fixed `0 < δ < 1`).

## What is known elementarily (the target law)

Parseval and the fact that `a ↦ (a, a^2)` is injective give the exact moments

  `\frac1{p^2}\sum_{ξ∈𝔽_p^2} |P(ξ)|^2 = s,`
  `\frac1{p^2}\sum_{ξ∈𝔽_p^2} |P(ξ)|^4 = 2s^2 − s`

(the second because `Σa = Σb` **and** `Σa^2 = Σb^2` force `\{a\}=\{b\}` as
multisets, so the only 4-point coincidences are the `2s^2−s` diagonal ones). Hence
the normalized **fourth moment** is

  `M_4 = \dfrac{\frac1{p^2}\sum|P|^4}{\big(\frac1{p^2}\sum|P|^2\big)^2} = 2 − \tfrac1s \;\longrightarrow\; 2.`

`M_4 = 2` is exactly the fourth moment of a standard **complex Gaussian**. This is
the signature that, conjecturally, `P(ξ)/\sqrt{s}` equidistributes as a standard
complex Gaussian as `p → ∞`, equivalently that the associated geometric monodromy
is **large of `GL`-type** (unitary, not self-dual). We have verified the higher
moments numerically: writing `R_k = p^{-2}\sum_ξ|P(ξ)|^{2k}`, one finds
`R_k = D_k + N_k` to within a factor `≤ 1` for all `k` tested, where
`D_k ∼ k!\,s^k` is the multiset-diagonal count and `N_k = s^{2k}/p^2` the annealed
main term — the moments of the conjectural Gaussian, with the `N_k` correction that
takes over once `k > 2` at this `s`.

> **Problem (equidistribution form).** Prove `P(ξ)/\sqrt{s}` equidistributes as a
> standard complex Gaussian; equivalently `R_k = (1+o(1))(D_k + N_k)` as `p → ∞`.
>
> **Problem (sharpened: a joint Larsen alternative).** The needed moment inputs
> are already in hand — `M_4 → 2` exactly, and `R_2 = 2s^2−s` is elementary
> (machine-checked). If `P` were the trace of a *single* local system, Larsen's
> alternative would convert the fourth moment into large monodromy, hence all
> moments at once. It is not: `P = \frac1d\sum_j T_j` and the trivial twist `T_0`
> is rank 1 (abelian), so the Gaussian law lives in the **interference** of the
> twist family. The sharpened problem is therefore: **formulate and prove a
> Larsen-alternative for the family `{T_j}` jointly** — deduce, from the exact
> low-order joint moments of `(T_0,…,T_{d−1})` (given below), that the family is
> jointly independent in the Fouvry–Kowalski–Michel sense, up to the two exact
> resonances (pairing, and the `Σj`-selection rule), and conclude the Gaussian law
> for the average. The answer must respect two known exact constraints: the
> **torus selection rule** (joint moments vanish unless `Σj ≡ Σj' \bmod d`) and
> the **Hasse–Davenport product relation** on the coset `\{χρ^j\}_{j<d}`.

Numerically (`experiments/gaussian_law.py`, full enumeration over `𝔽_p^2`) this is
sharp: at `μ_{18}/𝔽_{163}` and `μ_{24}/𝔽_{577}` (`s ≈ √p`) the real part
`\mathrm{Re}\,P/\sqrt{s/2}` has mean `0`, variance `1`, and **excess kurtosis
`≈ 0`** (`−0.08`, `+0.06`), and `R_k/s^k → k!` (the complex-Gaussian moments:
`1, 1.95, 5.7, 24.2, …`), with `R_k/(k!\,s^k + N_k) ∈ [0.84, 1.02]` across `k`.

**On the mechanism (and what "monodromy" buys).** `P(ξ) = \sum_{a∈μ_s}ψ(φ_ξ(a))`
is a sum of `s` phase functions of `ξ`; the Gaussian law is a **central-limit
theorem over these `s` terms**, and its precise content is that the phases
*jointly decorrelate* as `ξ` varies — which is exactly the diagonal-exactness of
the `R_k` (no unexpected coincidences among products of the `ψ(φ_ξ(a))`). Large
geometric monodromy is the algebraic-geometry *tool* for proving that joint
decorrelation; equivalently one wants **joint independence of the family of trace
functions** `\{T_j\}` (Fouvry–Kowalski–Michel), not merely largeness of a single
sheaf's monodromy. Either lens leads to the sheaf-theoretic setup below.

## Progress: step 1 executed (`monodromy_w2_execution.md`)

The first stratum has been worked out explicitly, and it confirms the mechanism:

- **`T_0` is rank 1 (abelian).** `T_0(ξ) = χ_2(ξ_2)\,g_ψ\,ψ(−ξ_1^2/4ξ_2) − 1` — a
  Gauss-sum sheaf. So *no single twist has large monodromy*; the Gaussian law comes
  entirely from **twist interference** — the joint-independence reading above,
  confirmed, not the largeness of any one `𝓕_j`.
- **`k ≤ w` is exact twist-pairing combinatorics** (no cohomology): the
  orthogonality `p^{-2}\sum_ξ T_j\overline{T_{j'}} = (p−1)δ_{jj'}` gives `R_1 = s`,
  and a fourth-order pairing identity gives `R_2 = 2s^2 − s` for every twist tuple
  (`R_2` now Lean-formalized, commit `a4743ea`). The subgroup diagonal `D_k` **is**
  twist-pairing resonance; genuine geometry begins only at `k = w+1`.
- **The first cohomological stratum is `k = 3`,** and it is the sharp target:
  the non-paired sum-resonant sums are measured at `∼ p^{5/2}` — one full
  square-root of cancellation below the pointwise Weil budget, but above the naive
  `p^{\dim/2}=p^2`. The step-2 obligation is that the `H^\bullet_c` weights of the
  twist-isotypic components reproduce `p^{5/2}`. **The falsifiable check is now the
  `k=3` twist spectrum — sharper than `R_2` or the kurtosis.**
- **Where the burden lives (`s ≈ √p`):** the `(V)` mass concentrates on the
  **dense** `ξ` (all `ξ_j ≠ 0`); sparse strata are Ostafe–Shparlinski–Voloch–
  priceable and negligible there (lit sweep #13, `experiments/sparsity_strata.py`).
  So the open equidistribution is specifically for dense `ξ`. Note the fold axis is
  explicit: `P(0, ξ_2) = 2\sum_{b∈μ_{s/2}} ψ(ξ_2 b)`, the once-folded subgroup sum.

## The sheaf-theoretic structure

Detect the subgroup by the `d` characters trivial on `μ_s` (the `ρ^j`,
`ρ = χ^s` of order `d`, `χ` a generator of `\widehat{𝔽_p^×}`):

  `P(ξ) = \frac1d \sum_{j=0}^{d-1} T_j(ξ), \qquad T_j(ξ) = \sum_{a∈𝔾_m(𝔽_p)} ρ^j(a)\,ψ(ξ_1 a + ξ_2 a^2).`

Each `T_j(ξ)` is a trace function of an explicit object. Viewing `T_j` as the
`ξ_1`-Fourier transform of `a ↦ ρ^j(a)ψ(ξ_2 a^2)`, and completing the square for
`ξ_2 ≠ 0` (`c = ξ_1/2ξ_2`):

  `T_j(ξ) = ψ\!\big(-\tfrac{ξ_1^2}{4ξ_2}\big)\sum_{b∈𝔽_p^×} ρ^j(b - c)\,ψ(ξ_2 b^2),`

a **quadratic Gauss sum twisted by a shifted Kummer character** — a Salié sum when
`ρ^j` is quadratic, and a Gauss-sum × character in general. The sheaves `𝓕_j` on
`𝔸^2_ξ` carrying `T_j` are (twists of) the Gauss/Salié/Kloosterman sheaves whose
geometric monodromy Katz computed (GKM, ESDE). Each `𝓕_j` is mixed, pure of weight
`2` on a dense open, of small rank; `|T_j(ξ)| ≤ C\,p` there.

## The two genuine subtleties (why it is not immediate)

1. **The subgroup sum is 0-dimensional.** `P(ξ) = \sum_{a∈μ_s}ψ(ξ·(a,a^2))` sums
   over `s` points, not a positive-dimensional variety; Deligne/Weil-II act only
   after the completion into the `T_j` over `𝔾_m`. The monodromy that governs `P`
   is therefore not the monodromy of a single geometric sum but of the completed
   family.
2. **The `Σ_j` is where the cancellation lives.** Each `T_j` has size `∼ p = p^{w/2}`,
   yet `P = \frac1d\sum_j T_j` has typical size `\sqrt s = p^{1/4} ≪ p`. So the `d`
   twists must destructively interfere down to `\sqrt s`; the Gaussian law for `P`
   is a statement about the **joint distribution of `(T_0,\dots,T_{d-1})`** across
   `ξ`, not about any single `T_j`. The natural home is a single sheaf on
   `𝔾_m × 𝔸^2` (the parameter of the `d`-th-power/coset structure together with
   `ξ`), whose monodromy controls all `j` simultaneously; or, dually, the family of
   moment varieties in the next paragraph.

## Equivalent cohomological form (perhaps the cleanest to attack)

`R_k = p^{-2}\sum_ξ|P(ξ)|^{2k} = \#\{(a,b)∈μ_s^{2k} : \sum a_i = \sum b_i,\ \sum a_i^2 = \sum b_i^2\}`
is the number of `𝔽_p`-points of the subgroup-restricted variety
`V_k = \{(a,b)∈𝔾_m^{2k} : a_i^s = b_i^s = 1,\ p_1(a)=p_1(b),\ p_2(a)=p_2(b)\}`.
The claim `R_k = D_k + N_k + o(\cdot)` is a main-term-plus-square-root statement
for `\#V_k(𝔽_p)`; the diagonal `D_k` is the "expected" component and the question
is that the remaining components contribute only the annealed `N_k` (no extra
top-dimensional or accidental component). For `w=2` and each fixed `k` this is a
finite cohomological computation.

**A third face: diagonal systems and Jacobi sums.** Since `μ_s = (𝔽_p^×)^d`,
substituting `a = x^d` gives `d^{2k} R_k = \#\{x,y ∈ (𝔽_p^×)^{2k} : \sum x_i^{jd}
= \sum y_i^{jd},\ j = 1,2\}` — a **system of diagonal equations** with exponents
`d, 2d` (identity verified exactly). By Weil's classical evaluation, this count is
expressible in **Jacobi sums**, so `R_k` has a closed form: main term + a finite
sum over character tuples of Jacobi-sum products. (V) then reads: *the Jacobi
products never conspire beyond the resonant tuples.* The `p`-adic valuations of
such products are exact combinatorics (Stickelberger / Gross–Koblitz), and the
composed phase `P(x^d)` is precisely the family whose generic Newton polygons
Blache–Férard–Zhu computed (Hodge–Stickelberger, MRL 15) — for the single sum,
fixed `w`. **The `k = w+1` moment-level weight computation in this calculus is
absent from the literature** (lit sweep #14) and may be the shortest route: the
measured `p^{5/2}` below becomes a digit-sum prediction.

## Why `w=2` is the template (and where the real difficulty is)

For `w=2` the fourth moment `R_2 = 2s^2−s` is *elementary*, so the Gaussian/large-
monodromy conclusion is a **check**: the monodromy computation must reproduce the
known `R_1, R_2` (and the numerically-observed higher `R_k`) through Deligne
equidistribution. Establishing it validates the mechanism end-to-end in the one
case where every ingredient (Gauss/Salié sheaves, their monodromy) is classical.

The genuine open frontier is `w ≥ 3` **uniformly in `w` up to `w = Θ(s)`**: the
phase is `\sum_{j≤w} ξ_j a^j`, the sheaves `𝓕_j` become higher (Airy /
higher-Kloosterman-type) local systems of rank and Swan conductor growing with
`w`, and a `w`-uniform large-monodromy statement for this family — which would
close the list-decoding problem in its full (constant-rate, above-Johnson) regime
— is not in the literature. `w=2` is the toehold.

## Verification data (what any proposed solution must reproduce)

All items measured/proved in this repository; scripts under `experiments/`.

| datum | value | status |
|---|---|---|
| `R_1`, `R_2` | `s`, `2s^2−s` exactly | elementary; Lean-checked |
| joint twist moments, `k ≤ w` | pairing − sum-resonance formula, exact | verified 1e−12 |
| selection rule | joint moments `= 0` unless `Σj ≡ Σj' (d)` | proved (torus action) |
| Gaussian law | excess kurtosis `≈ 0`; `R_k/s^k → k!` | measured, two domains |
| first cohomological stratum `k=3` | non-paired twisted sums `∼ p^{5/2}` (generic `d ≥ 3`) | measured, cross-checked |
| **Frobenius `r=2` test** (`frobenius_weight_test.py`) | non-paired `exponent_2 ≤ 2.58` in every class (d=5, d=9); paired classes **quantized** at exactly `3.00`/`4.00`; two classes with deep `r=1` cancellation revealed at `2.18` | measured — cancellation-proof: no weight-6 twist-isotypic component in any tested class |
| quadratic twist `d = 2` | **degenerate**: Salié, extra cancellation (`r=2` max `2.15` vs generic `2.58`) | measured — the control case: any general argument must break here |
| support | ~95% of `R_k − N_k` on dense `ξ` at `s ≈ √p` | measured |

The `d = 2` row is the end-to-end test of the sheaf dictionary: quadratic twist
⟹ Salié ⟹ small/self-dual monodromy ⟹ extra cancellation — found by measurement
*before* the classification was consulted.

## Pointers

- N. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups* (Ann. Math.
  Studies 116); *Exponential Sums and Differential Equations* (AMS 124);
  *Twisted L-Functions and Monodromy*; *Convolution and Equidistribution*.
- Deligne, *La conjecture de Weil II*; the equidistribution theorem.
- Fouvry–Kowalski–Michel, *Algebraic trace functions over the primes* /
  *A study in sums of products* — modern framework for sums/averages of trace
  functions and their moments (relevant to the `Σ_j` average).
- Salié sums and their sheaves; the Weil representation / theta viewpoint on
  quadratic Gauss sums.
- Blache–Férard–Zhu, *Hodge–Stickelberger polygons for L-functions of exponential
  sums of `P(x^s)`* (MRL 15, arXiv:0706.2340) — generic `p`-adic slopes for
  exactly the composed phase here (single sum, fixed degree).
- Gross–Koblitz (Ann. Math. 109) — `p`-adic Γ; exact valuations for the Jacobi
  face. Cochrane–Pinner (PAMS 133) — the full-field AP-exponent moment at
  `k = w` (their Example 3.1).

*Context: `P` is the fiber-counting exponential sum for Reed–Solomon list
decoding on a smooth (FFT) domain; large monodromy ⇒ a subgroup Vinogradov main
conjecture ⇒ the list bound above the Johnson radius. The self-contained problem,
however, is the equidistribution statement above.*

*A worked instance now exists: `notes/first_class_theorem.md` proves the
`k=3` near-orthogonality for the rank-one twist sector at `d = 4`
(Hasse–Davenport duplication ⟹ exact rank-one convolution collapse ⟹
spectral Cauchy–Schwarz + a fixed-dimension Weil II moment), with the rank-2
sector measured at the same generic Deligne scale (`notes/rank2_cone_vanishing.md`,
Theorem D for one class at `p≡5 (mod 8)`). The open mathematics is
uniformity in `d` up to `d ∼ √p`.

*Mellin packaging of the same seed (`notes/tannakian_assembly_identify.md`):*
on the dense line, `T_J(t)=∏_i T_{j_i}(1,t)` is the trace of
`G_J=F_{j_1}⊗F_{j_2}⊗F_{j_3}` on `G_m`; its Mellin transform is the triple
convolution `C3_J`. Near-orthogonality of non-paired `C3_J` is Tannakian
orthogonality for distinct `G_J`. Digit-sum shortcuts to the weight do not work
(`notes/a2_door_digit_weights.md`); the remaining obligations are irreducibility,
non-isomorphism, and the sharp rate, uniform in `d`.*

## The sharpest current form: two layers, one equidistribution ask

*(`notes/brainstorm3_two_layers.md`; `notes/rank2_p1mod8_closure.md`;
measurements: `experiments/brainstorm3_duniform.py`,
`class_phase_equidistribution.py`.)*

The `k=3` case factors into two layers:

- **Layer 1 (per-class; d-uniform; partially proved).** For a fixed twist
  tuple, `F_3(J;J′)` is a character sum on a **fixed** variety with
  characters of order `d`; Weil II bounds it by `C\,p^{5/2}` with `C`
  independent of `d` (measured: the same `O(1)` constants at `d = 4, 28,
  62`). The rank-one sector and one rank-2 class are **proved
  unconditionally over `p ≡ 1 (mod 4)`** by four classical tools; the
  conjugation relation `T_{d−j}(t) = ρ^j(−1)\overline{T_j(−t)}` brings
  every class type within the kit's reach.
- **Layer 2 (across classes; the open ask).** Per-class bounds summed over
  the `∼ d^5` selection-allowed tuples are `√p` short of the truth; what is
  needed is **square-root cancellation of the class values across the twist
  coset**. Measured: the phases of `F_3(J;J′)` equidistribute (all low
  circular harmonics at the `1/\sqrt N` level at `d = 28, 62`), and they are
  **not** Gauss-monomial-shaped (registered two-sided test: residual
  concentration ≤ 0.11 against the natural Gauss-product law; shift
  covariance absent). Layer 2 is genuine mixing, not a classical angle
  pattern.

> **The Layer-2 problem (the current sharpest ask — `κ`-uniform form).**
> Prove quantitative equidistribution — square-root cancellation in the
> coset size — of the normalized class values `F_κ(J;J′)/p^{κ−1/2}` as
> `(J;J′)` ranges over the selection-rule coset of `(ℤ/d)^{2κ}`, **jointly
> in the `2κ` twist slots and uniformly in `κ ≤ O(n)`** (constants `C^κ`
> admissible). This is a Convolution-and-Equidistribution-type statement
> about a **fixed** object in the asymptotic `d → ∞`: the growing parameter
> of the original problem appears only as the **size of the averaging
> set** — on the *favorable* side of the theory, unlike every previous
> formulation (where growing `d` meant growing rank and Swan conductor).
> The `κ = 3` case is the seed; per-class bounds are proved for every `κ`
> (`notes/layer1_all_k_680.md`) with constants measured `≈ 1.5^κ`, so this
> single mixing statement **is** the subgroup Vinogradov conjecture (V) at
> `w = 2` in its entirety — and, through the tilted-Halász assembler, the
> smooth-domain list bound of ePrint 2026/680 on the `w = 2` slice.
