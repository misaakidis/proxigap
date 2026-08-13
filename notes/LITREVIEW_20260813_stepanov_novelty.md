# Literature review — 2026-08-13 brief

Prompt: `notes/LIT_RESEARCH_PROMPT_20260813.md`. Literature only; hypotheses as printed; names and exponents from memory corrected in place. Sources: local PDFs in `refs/` (CS25, KKH, BCH⁺25, BCI⁺20 ePrint, BCI⁺23 NSF PAR / J. ACM 70(5)); arXiv/journal copies of Garcia–Voloch, HBK (as quoted by Schoen–Shkredov arXiv:1008.0723), Vyugin–Shkredov, Corvaja–Zannier JEMS 2013 (EMS Press), Makarychev–Vyugin / Konyagin–Shparlinski–Vyugin, Kowalski on BGK, Zhu–Wan arXiv:1101.0289; secondary quotes labelled as such.

**Three corrections to the brief, before anything else.**

1. The `h = 1` linear equation `x + y = c` with `x, y ∈ H` is **Garcia–Voloch (1988)** and **Heath-Brown–Konyagin (2000)**, not primarily Vyugin–Shkredov. Vyugin–Shkredov 2012 is the *multi-shift* refinement of that same Stepanov argument. The two-variable linear case is recovered as their `k = 1`.
2. The energy exponent `|H|^{5/2}` is **Heath-Brown–Konyagin**, valid for `|H| ≤ p^{2/3}`, and is **sharp at `|H| ∼ p^{2/3}`**. The Shkredov school *improved* it: Murphy–Rudnev–Shkredov–Shteinikov give `|H|^{49/20} (log |H|)^{1/5}` for `|H| ≤ √p`. Incidence geometry (Rudnev), not Stepanov, supplies the extra saving.
3. **Mei-Chu Chang is not the H × H-on-a-curve theorem.** That theorem is Corvaja–Zannier JEMS 2013. Chang’s nearby papers are large multiplicative order of coordinates on varieties, and double character sums over subgroup × interval.

---

## Item 1 — Stepanov / small-subgroup / unlikely intersections

### 1.1 Linear equations in a multiplicative subgroup (`h = 1`, two variables)

**Garcia–Voloch 1988.** A. Garcia, J. F. Voloch, *Fermat curves over finite fields*, J. Number Theory **30** (1988) 345–356.

- **Statement** (as quoted throughout the later Stepanov literature, e.g. Vyugin–Shkredov / arXiv:1302.3839 and Makarychev–Vyugin arXiv:1504.01354; original not re-read here). Let `G ⊂ 𝔽_p^×` be a subgroup with `|G| < (p−1)/((p−1)^{1/4} + 1)`, and `μ ∈ 𝔽_p^×`. Then `|G ∩ (G + μ)| ≤ 4 |G|^{2/3}`.
- **Hypotheses.** Prime field; `|G| ≲ p^{3/4}`; one additive shift.
- **Mechanism.** Algebraic geometry of Fermat curves (Garcia–Voloch); equivalently the Stepanov auxiliary-polynomial argument in the later re-proofs. **Stepanov-flavoured.** No additive error floor.
- **Regime.** Nontrivial vs trivial `|G|` as soon as `|G| ≪ p^{3/4}`. At `|H| = p^{0.078}` the bound is `|H|^{2/3}` against annealed `|H|^2/p = |H|^{2 − 1/0.078} ≈ |H|^{−10.8}` (so the count is typically 0 or 1) and against trivial `|H|`.
- **Relevance.** This *is* `Φ_1({x, y}) = c` after scaling, i.e. two-element `h = 1`. It survives `|H| = p^{0.078}` as a pointwise unconditional bound. It does **not** survive being pushed to `|A| = j > 2` (a `j`-term linear equation) or to `h > 1`.

**Heath-Brown–Konyagin 2000.** D. R. Heath-Brown, S. V. Konyagin, *New bounds for Gauss sums derived from kth powers, and for Heilbronn’s exponential sum*, Q. J. Math. **51** (2000) 221–235.

- **Statement** (as quoted by Schoen–Shkredov arXiv:1008.0723, Thm 2.2 / Lemma 2.3, and by Corvaja–Zannier JEMS 2013 p. 1930). Stepanov re-proof of Garcia–Voloch: `|R ∩ (R + μ)| ≪ |R|^{2/3}` in the same range. Average form: if `Q` is `R`-invariant and `|Q| ≪ p^3 / |R|^3`, then `Σ_{ξ ∈ Q} (R ∘ R)(ξ) ≪ |R| |Q|^{2/3}`. Consequence: `E(R) ≪ |R|^{5/2}` for `|R| = O(p^{2/3})`.
- **Hypotheses.** Multiplicative subgroup of `𝔽_p^×`; `|R| ≲ p^{2/3}` for the energy lemma.
- **Mechanism.** **Stepanov** (auxiliary polynomial vanishing on `{x : x^{|R|} = 1, (x+μ)^{|R|} = 1}`). Not Fourier.
- **Regime.** Energy nontrivial vs trivial `|R|^3` throughout `|R| ≤ p^{2/3}`. Sharp at `|R| ∼ p^{2/3}`. At `|H| = p^{0.078}` the energy bound is `|H|^{5/2}` vs annealed `∼ 2|H|^2` and trivial `|H|^3`.
- **Relevance.** Canonical Stepanov calibration. The two-variable linear bound survives `ε = 0.078`; the energy bound survives but is not close to annealed. Neither is a codimension-`h > 1` statement.

**Vyugin–Shkredov 2012.** I. V. Vyugin, I. D. Shkredov, *On additive shifts of multiplicative subgroups*, Sb. Math. **203** (2012) 844–863; arXiv:1102.1172.

- **Statement** (Cor. 1.2, as quoted in `notes/lit_sweep17_two_condition_Stepanov.md` and Vyugin’s 2021 slides). For distinct nonzero `μ_1, …, μ_k` and `32k · 2^{20 k log(k+1)} ≤ |R|`, `p ≥ 4k |R|(|R|^{1/(2k+1)} + 1)`,
  `|R ∩ (R+μ_1) ∩ ⋯ ∩ (R+μ_k)| ≤ 4(k+1) (|R|^{1/(2k+1)} + 1)^{k+1}`.
  In particular `k = 1` recovers `≪ |R|^{2/3}`. Also (Thm 5.5): `|R| ≪ p^{1/2}` implies `|R ± R| ≫ |R|^{5/3} / log^{1/2}|R|`.
- **Hypotheses.** Same as HBK, plus a lower bound on `|R|` exponential in `k`; the multi-shift is still *linear* (degree 1).
- **Mechanism.** **Stepanov**, with a combinatorial/energy overlay for the sumset theorem.
- **Regime.** Pointwise single-shift exponent stays `2/3`. Multi-shift exponent `1/2 + 1/(2(2k+1))` in the usual rewriting, still one variable.
- **Relevance.** Not a new `h = 1` theorem; it is HBK with `k` simultaneous shifts of *one* subgroup. That is still a curve (intersection of lines), not `H^j` on a codimension-`h` subvariety of `𝔾_m^j`. Survives `ε = 0.078` for small fixed `k`. Does not address `h > 1` moment vanishing.

### 1.2 Additive energy of multiplicative subgroups

**Heath-Brown–Konyagin energy.** As above: `E_+(H) ≪ |H|^{5/2}` for `|H| ≤ p^{2/3}`. **Stepanov.** Sharp at the upper end of the range. The brief’s remembered `5/2` is correct as the *classical* bound and wrong as “the Shkredov-school bound”.

**Murphy–Rudnev–Shkredov–Shteinikov 2019.** B. Murphy, M. Rudnev, I. Shkredov, Y. Shteinikov, *On the few products, many sums problem*, J. Théor. Nombres Bordeaux **31** (2019) 573–602; arXiv:1712.00410.

- **Statement** (Cor. 6.1). For multiplicative `Γ ⊆ 𝔽_p^×`, `|Γ| ≤ √p`:
  `E(Γ) ≪ |Γ|^{49/20} log^{1/5}|Γ|`, and `T_3(Γ) ≪ |Γ|^4 log |Γ|`.
- **Hypotheses.** `|Γ| ≤ √p` (stricter than HBK’s `p^{2/3}`).
- **Mechanism.** **Incidence geometry** (Rudnev point-plane) on top of Stepanov energy input. Not pure Stepanov.
- **Regime.** Best published energy at `|H| ≤ √p`. At `|H| = p^{0.078} ≪ √p` it applies: `|H|^{2.45}` vs annealed `|H|^2`. Gap `|H|^{0.45}`.
- **Relevance.** Lowest Vinogradov cell, pointwise, unconditional, no archimedean budget. Still `h = 1` in the energy sense (four-term additive equation), not `Φ_h` for `h > 1`. Does not close the gap to annealed.

**Konyagin 2002 higher energies** (quoted as Thm 6 of Shkredov arXiv:1311.5726; original not re-read). For `|Γ| < √p`,
`T_d(Γ) ≪_d |Γ|^{2d − 2 + 2^{1−d}}`. The excess over annealed `|Γ|^{2d−2}` is `|Γ|^{2^{1−d}}`, worst at `d = 2` (energy). **Stepanov / combinatorial.** Survives `ε = 0.078`. Still additive equations, not power-sum vanishing of a *subset*.

### 1.3 Curves: Corvaja–Zannier and the Stepanov re-proofs

**Corvaja–Zannier 2013.** P. Corvaja, U. Zannier, *Greatest common divisors of `u−1`, `v−1` in positive characteristic and rational points on curves over finite fields*, J. Eur. Math. Soc. **15** (2013) 1927–1942. Read from the EMS Press file.

- **Statement, Theorem 2.** Let `X` be a smooth projective absolutely irreducible curve over a field `κ` of characteristic `p`. Let `u, v ∈ κ(X)` be rational functions, **multiplicatively independent modulo `κ^×`**, with **nonzero differentials**; `S` their zeros and poles; `χ = |S| + 2g − 2` the Euler characteristic of `X \ S`. Then
  `Σ_{ν ∉ S} min{ν(1−u), ν(1−v)} ≤ max( 3√3/2 (deg u · deg v · χ)^{1/3}, 12 deg u · deg v / p )`.
- **Corollary 2.** Let `X ⊂ 𝔾_m^2` be an absolutely irreducible plane curve of Euler characteristic `χ`, **not the translate of a subtorus**, defined by `f(x,y) = 0` of bidegree `(d_1, d_2)`. Then
  `|X ∩ (μ_{m_1} × μ_{m_2})| ≤ max( 3√3/2 (m_1 m_2 d_1 d_2 χ)^{1/3}, 12 m_1 m_2 d_1 d_2 / p )`.
  Specialising to the line `x + y = c` and `m_1 = m_2 = m | (p−1)` recovers `max(3√3/2 m^{2/3}, 12 m^2/p)`, matching Garcia–Voloch up to the constant.
- **Hypotheses.** Irreducibility; not a torsion-coset / subtorus translate; multiplicative independence of `u, v`; `max(deg u, deg v) < p/12` for nontriviality of the second term.
- **Mechanism.** **Hyper-Wronskians / Hasse hyperderivatives** — a characteristic-zero gcd method transported to char `p`. The authors say explicitly: *“our gcd-method has its origin in characteristic zero, while Weil’s and Stepanov’s have no known analogue in characteristic zero.”* **Algebraic-geometric, not Stepanov, not Fourier.**
- **Regime.** The `|H|^{2/3}` term is the same Stepanov-shape saving. Prefactor `≍ (deg)^{4/3} χ^{1/3}` (or `mn χ^{1/3}`). At `|H| = p^{0.078}` and **bounded degree** it is nontrivial. At degree `Θ(|H|)` it is worse than trivial.
- **Relevance.** The correct “`H × H` on a curve” theorem. Survives `ε = 0.078` for **fixed-degree** curves. Stops at curves. The non-torsion-coset hypothesis is exactly the crystal/subtorus exception we already isolate as Theorem A in char 0.

**Makarychev–Vyugin 2019 / arXiv:1504.01354.** S. Makarychev, I. Vyugin, *Solutions of polynomial equations in subgroups of `𝔽_p^*`*, Arnold Math. J. **5** (2019) 105–121.

- **Statement, Theorem 2.** `P ∈ 𝔽_p[x,y]` of bidegree `(m,n)`, `P(0,0) ≠ 0`, `deg_x P(x,0) ≥ 1`; `100 (mn)^{3/2} < |G| < (1/3) p^{3/4}`; then `# {(x,y) ∈ g_1 G × g_2 G : P(x,y)=0} ≤ 16 m n^2 (m+n) |G|^{2/3}`.
- **Mechanism.** **Stepanov** (auxiliary `Φ(X,Y,Z)`, `Ψ(x,y) = Φ(x, x^t, y^t)`, Bézout). Re-proof of the CZ shape.
- **Relevance.** Same curve limitation; degree prefactor `≍ D^3` for bidegree `(D,D)` kills it at `D = Θ(|H|)`.

**Konyagin–Shparlinski–Vyugin 2020/2022.** S. V. Konyagin, I. E. Shparlinski, I. V. Vyugin, *Polynomial equations in subgroups and applications*, in *Analysis at Large*, Springer 2022; arXiv:2005.05315. Read from the Springer/IITP text.

- **Statement, Theorem 1.2.** `P` irreducible, `deg_x P = m`, `deg_y P = n`, at least two monomials. `G`-independent scalings `P_k(X,Y) = P(λ_k X, μ_k Y)`, `k = 1, …, h`. For `t = |G|` with `(1/2) p^{3/4} h^{−1/4} ≥ t ≥ max(h^2, c_0(m,n))`,
  `Σ_{i=1}^h # {(u,v) ∈ G^2 : P_i(u,v)=0} < 12 m n (m+n) g h^{2/3} t^{2/3}`.
- **Hypotheses.** Still **one bivariate polynomial**, plus `h` multiplicative scalings. The word “system” in the abstract means this averaging, **not** a complete intersection of `h` independent equations in `𝔾_m^j`.
- **Mechanism.** **Stepanov.**
- **Relevance.** The closest the literature comes to “several equations”, and it is still a curve (one `P`) counted in a scaling orbit. **Not** `H^j ∩ V` for `codim V = h > 1`.

**Chang (correction).** M.-C. Chang, *Elements of large order in prime finite fields*, Bull. Aust. Math. Soc. **88** (2013) 169–176; Chang–Kerr–Shparlinski–Zannier, *Elements of large order on varieties over prime finite fields*, J. Théor. Nombres Bordeaux **26** (2014) 579–593; Chang–Shparlinski, *Double character sums over subgroups and intervals*, arXiv:1401.6611.

- **What they actually prove.** Almost all `𝔽_p`-points on a fixed variety have a coordinate of large multiplicative order; double sums `Σ_{x∈I, y∈G} χ(x+ay)`. **Not** a bound on `# (H × H) ∩ X`.
- **Relevance.** Does not supply a third mechanism for `Φ_h`. The brief’s pairing of Chang with Corvaja–Zannier as curve-counts is a misremembering.

### 1.4 Fourier vs Stepanov tagging (deliverable)

| Result | Mechanism | Additive floor? | Archimedean budget? | Nontrivial at `|H|=p^{0.078}`? |
|---|---|---|---|---|
| Garcia–Voloch / HBK intersection `|H ∩ (H+μ)| ≪ \|H|^{2/3}` | **Stepanov** | no | no | yes (vs trivial \|H\|) |
| HBK energy `E ≪ \|H|^{5/2}` (`\|H\|≤p^{2/3}`) | **Stepanov** | no | no | yes (vs trivial \|H\|^3) |
| Vyugin–Shkredov multi-shift | **Stepanov** | no | no | yes for small `k` |
| Corvaja–Zannier curve | **hyper-Wronskian / AG** | no | no | yes at bounded degree |
| Makarychev–Vyugin / KSV curve+scalings | **Stepanov** | no | no | yes at bounded degree |
| MRSS energy `\|H|^{49/20}` | **incidence** (Rudnev) + Stepanov input | no | no | yes |
| Weil / Gauss: `max_{ξ≠0} |Σ_{x∈H} e_p(ξx)| ≤ √p` | **Fourier / complete sums** | yes (`√p` independent of \|H\|) | no | **no** (`√p > \|H\|`) |
| **BGK 2006** (below) | **Fourier + sum-product / BSG** | yes, when fed into a circle-method identity | no | yes as a *sum* bound, with ineffective `ν(γ)` |
| **Bourgain–Mordell 2005** (below) | **sum-product / Fourier** | yes | no | sparse polynomials, not subsets of `H` |
| Cochrane–Pinner binomial sums | **Stepanov** | n/a (full-field sum) | no | applies, but **exactly trivial** at `n ∼ √p` |

**Bourgain–Glibichuk–Konyagin 2006.** J. Bourgain, A. A. Glibichuk, S. V. Konyagin, *Estimates for the number of sums and products and for exponential sums in fields of prime order*, J. Lond. Math. Soc. **74** (2006) 471–480. (2003 CRAS announcement with Konyagin.) Statement as in Kowalski, *Exponential sums over small subgroups, revisited*, arXiv:2401.04756, Thm 1.1, read in full:

> Let `γ > 0`. There exists `ν = ν(γ) > 0` such that for any prime `p` and any subgroup `H ⊂ 𝔽_p^×` with `|H| ≥ p^γ`,
> `|Σ_{x∈H} e(ax/p)| ≪ |H| p^{−ν}` for all `a ∈ 𝔽_p^×`.

- **Mechanism.** Sum-product in `𝔽_p` (Bourgain–Katz–Tao) + Balog–Szemerédi–Gowers. **Fourier / additive combinatorics, not Stepanov.** The saving `ν(γ)` is ineffective in the original (Shkredov later made `ν` explicit). Weil already gives `√p`, nontrivial only for `|H| ≳ √p`; BGK is the tool that reaches arbitrarily small `γ > 0`.
- **Relevance.** Applies at `γ = 0.078`. Feeding it into `#solutions = C(n,j)/p^h + p^{−h} Σ_{t≠0} S_j(t)` produces an additive floor of size roughly `(p^{−ν} |H|)^c`, which is still **exponentially larger than `exp(88)`** at deployed `n = 2^{20}` unless `ν` is huge. This is the Fourier mechanism the brief already priced out. **Not a third mechanism.**

**Bourgain, *Mordell’s exponential sum estimate revisited*, J. Amer. Math. Soc. 18 (2005) 477–499.** For `f(x) = Σ_{i=1}^r a_i x^{k_i}` with `(k_i, p−1) < p^{1−ε}` and `(k_i − k_j, p−1) < p^{1−ε}`, `|Σ_{x=1}^p e_p(f(x))| < C p^{1−δ}` with `δ = δ(r,ε) > 0`. **Sum-product on `𝔽_p × 𝔽_p`, Fourier.** Sparse full-field sums, not subset counts in `H`. Does not give `Φ_h(A) = 0`.

### 1.5 Past curves / higher codimension

**What was searched.** Garcia–Voloch, HBK, Vyugin–Shkredov (linear, multi-shift), Corvaja–Zannier, Makarychev–Vyugin, Konyagin–Shparlinski–Vyugin 2020 (“systems of several polynomials”), Vyugin slides on `{x : f_i(x) ∈ G, i = 1,…,n}`, Cochrane–Pinner binomial sums, Mit’kin, Shparlinski *Polynomial values in small subgroups*, Chang–Kerr–Shparlinski–Zannier large-order on varieties, Mansfield–Mudgal quadratic Vinogradov (arbitrary sparse `A`, two equations, incidence).

**What “systems” means in KSV 2020.** `h` *scalings of one bivariate* `P`. Still a curve.

**Vyugin’s one-variable several-conditions theorem** (slides, not independently re-proved here; treat as second-hand): for polynomials `f_1, …, f_n` of degrees `m_i`, under a non-degeneracy condition on the `f_i(0)` and a range `C_1(m) < |G| < C_2(m) p^{1 − 1/(2n−1)}`,
`# {x : f_i(x) ∈ G for all i} < C_3(m) |G|^{1/2 + 1/(2n)}`.
This is `n` conditions on **one** variable (a 0-dimensional complete intersection in `𝔸^1`), not `H^j` on a codimension-`h` subvariety of `𝔾_m^j`.

**Mansfield–Mudgal 2024** (arXiv:2310.02950, local `refs/mansfield-mudgal_2310.02950.pdf`). For arbitrary `A ⊆ 𝔽_p`, `|A| ≪ p^{1/2}`, the quadratic Vinogradov count `J_3(A) ≪ |A|^{35/9}`. Two additive equations, incidence, **not** Stepanov, **not** a subgroup theorem. Weaker than banked subgroup records.

**Verdict.** No unconditional, pointwise, small-subgroup bound was found for the number of points of `H^j` (or `Sym^j H`) on a subvariety of `𝔾_m^j` of **codimension `h > 1`**. Every Stepanov-type argument located stops at: (i) a plane curve, (ii) `k` linear shifts of one subgroup, or (iii) several polynomial conditions on a *single* variable. **That negative is the item-1.5 deliverable.** The moment map `Φ_h` for `h > 1` is not a theorem in this literature.

### 1.6 Unlikely intersections over finite fields / char `p`

**Naive Manin–Mumford is false in char `p`.** Brownawell–Masser, *Unlikely intersections for curves in additive groups over positive characteristic*, Proc. AMS (2016), recalling Masser/Leitner: `x + y = 1` has only two solutions in roots of unity in char 0, but infinitely many in `𝔽̄_p` (take any `x ≠ 0,1` and set `y = 1−x`). Mordell–Lang likewise fails by Frobenius (Silverman; `t^{q} + (1−t)^{q} = 1`).

**Leitner 2013.** D. J. Leitner, *Unlikely intersections for curves in multiplicative groups over positive characteristic*, Q. J. Math. (2013). (Masser is the “second author” in later Brownawell–Masser citations of this work.)

- **Conjecture** (as recorded by MaRDI / Brownawell–Masser Thm B). `K` algebraically closed of char `p > 0`; `C ⊂ 𝔾_m^n` an irreducible curve over `K`. Assume that for any linearly independent `(r), (s) ∈ ℤ^n`, the two monomials are **algebraically independent over `𝔽_p` on `C`**. Then only finitely many `ξ ∈ C(K)` satisfy two independent multiplicative relations `ξ^a = ξ^b = 1`.
- **Proved for `n = 3`**, and for some special lines in general dimension. In char 0 the hypothesis can be weakened to a single monomial not identically 1 (Maurin); that weakening is false in char `p`.
- **Mechanism.** Logarithmic differentiation along a transcendental; **not** Stepanov, **not** a finite-field small-subgroup count.
- **Relevance.** Qualitative ZP for *curves* in `𝔾_m^n` over `𝔽̄_p`, still conjectural for `n > 3`. It is **not** a theorem about `V^{gap} ∩ μ_n^j` inside `𝔽_p`, and it does not give an effective bound at `|H| = p^{0.078}`. The finite-field small-subgroup analogue of Laurent — “the only excess intersections of a subvariety with a small subgroup are those explained by subtori contained in it” — is **not a theorem in this literature**. It is the shape of Leitner’s conjecture (curves only) plus CZ’s quantitative curve bound. Higher-codimension finite-field ZP was not found.

Scanlon’s *Positive characteristic Manin–Mumford* (arXiv) and Hrushovski / Moosa–Scanlon treat function-field Mordell–Lang with Frobenius structure, not `μ_n ⊂ 𝔽_p^×` of size `p^ε`.

### 1.7 Davenport constant / zero-sum

**Olson; Savchev–Chen; Gao; Geroldinger–Halter-Koch.** The structure theorem for *long minimal zero-sum sequences over a cyclic group `C_k`* (Savchev–Chen 2007, independently Yuan 2007; textbook form Geroldinger–Halter-Koch):

- `D(C_k) = k`. Every zero-sum-free sequence of length `k−1` is `g^{k−1}` for a generator `g`.
- **Chen–Savchev–Yuan.** If `S` is a minimal zero-sum sequence over `C_k` (`k ≥ 3`) of length `|S| ≥ ⌊k/2⌋ + 2`, then there is a generator `g` and positive integers `t_i` with `Σ t_i = k` such that `S = Π (t_i g)`.
- Savchev–Chen 2017 extends the classification down to length `⌊k/3⌋ + 3`, with a two-coset form.

**Mechanism.** Combinatorial number theory over an abstract abelian group. **Not** Stepanov, **not** finite-field addition.

**Relevance — a dictionary mismatch.** These theorems describe sequences in `(ℤ/nℤ, +)`, i.e. exponents. Our `Φ_1(A) = Σ_{a∈A} a = 0` is a subset-sum in `(𝔽_p, +)` with terms restricted to `μ_n`. The two coincide only after a discrete logarithm, which **does not preserve addition**. So Savchev–Chen does **not** classify our solutions. No bound was found on the *number* of minimal zero-sum subsets of a fixed cyclic group through a fixed element, in the finite-field-subset-sum sense. Zhu–Wan (Item 4) is the actual subset-sum-in-`H` count, and it is Fourier.

---

## Item 2 — novelty check (proximity gaps / MCA below capacity)

**Headline: (a) and (b) as stated are absent from CS25, KKH, BCH⁺25, and the BCI⁺20 ePrint and J. ACM versions. Closest published attacks sit either past list-decoding capacity (CS25) or at `η = Θ(1/log n)` below the *Singleton* radius for infinitely many `n = 2^b`, `p = Θ(n^β)` (KKH / Kambiré / BCH⁺25 §7), not at `η ≈ 1.2–1.4%` on every admissible field, and not as a `2^{−128}` ceiling below `r_E` at rates `1/4, 1/8, 1/16`.**

### 2.1 Crites–Stewart, ePrint 2025/2046 — **(a) absent, (b) absent**

Local `refs/cs25_eprint_2025-2046.pdf`, 24 pp., read.

**Quantifiers of the conjectures they quote and then modify.**

- **BGKS20 Conjecture 2.3** (list-decodability up to capacity), quoted verbatim: for every `ρ > 0` there is `C_ρ` such that **every** RS code of length `n` and rate `ρ` is list-decodable from `δ ≤ 1 − ρ − η` with list `(n/η)^{C_ρ}`. Domain unrestricted. **Refuted** by Elias/GRS14 Thm 7.4.1(ii) because `H_q(δ) > δ`.
- **BCI⁺23 Conjecture 8.4**, quoted verbatim: there exist `c_1, c_2` such that for **all `η > 0`**, Theorems 1.2, 1.4, 1.6 of BCI⁺23 hold for proximity parameter `δ ≤ 1 − ρ − η` with error `ε ≤ (ηρ)^{−c_1} n^{c_2}/q` (and the curve version with `ℓ`). **All RS codes, all domains, all fields.** They refute this *beyond list-decoding capacity*, by Corollary 1: when `n(1 − H_q(f/n)) + 2 + √(n H_q(f/n) − f) ≤ k ≤ n − f − 2` (and `q ≥ 10`, `q ≥ n`), **every** `λ` is close, so `ε` cannot be `< 1`. The kill needs `q > (2n)^{c_1+c_2}`.
- **ACFY24b Conjecture 4.12** (MCA): **every smooth** RS code `RS[𝔽, L, m]` (rate `ρ := 2m/|L|` in their normalisation). Two parameterisations: up to Johnson, and up to capacity `0 < δ < 1 − ρ − η` with `err^* = (ℓ−1)^{c_2} d^{c_2} / (η^{c_1} ρ^{c_1+c_2} |𝔽|)`. Refuted because MCA ⇒ CA.

**Their own replacement conjectures** (prime fields): replace `δ ≤ 1 − ρ − η` by `H_q(δ) ≤ 1 − ρ − η` (list) / `δ ≤ 1 − H_q(δ) − 1/n − η` (CA, Our Conjecture 2) / `0 < H_q(δ) < 1 − 1/n − ρ − η` (MCA, Our Conjecture 3). They still **conjecture** the poly(`n`)/`q` error **below** list-decoding capacity. Claim 1: the `δ → H_q(δ)` substitution costs at most `1/log_2 q`.

**Theorem 1** is a quantitative CA lower bound for **arbitrary** `D ⊆ 𝔽_q` (smooth included): if `Δ(u^{(1)}, RS) > f`, some `u^{(0)}` has at least `C(n,f) / (C(n,f) + q^{n−f−k} g(f(n−f)/q))` good `λ`. Below capacity this fraction is typically `≪ 1/q` (their own analysis of Our Conjecture 2). **Corollary 1 is the `ε = 1` regime, which is past `r_E`.**

**Is (a) present, even as a remark?** **Absent.** No family is exhibited with MCA failure `> 2^{−128}` at radii **strictly below** `r_E = H_q^{−1}(1−ρ)`. No discussion of folklore `r_E − Θ̃(1/n)` at rates `1/4, 1/8, 1/16`. The paper’s negative results live **beyond** list-decoding capacity; its modified conjectures assert that **below** `r_E` the small-error statement still holds.

### 2.2 KKH, ePrint 2026/782 — **(a) absent; (b) not as stated**

Local `refs/kkh_eprint_2026-782.pdf`. Smooth multiplicative subgroup of a **prime** field; `n = 2^b`.

**Theorem 1.** For `τ ≥ 1`, `δ ∈ (0,1)`, `β > max{τ+1, 12/5}`: infinitely many `n = 2^b` and primes `p ≡ 1 (mod n)`, `p = Θ(n^β)`, code `RS[𝔽_p, H, k]`, `δ^* = δ + o(1/log n)`, `η = c/(τ log n) · (1+o(1))`:
1. list size `ℓ(δ^* − η) ≥ 2^{c/η} = n^{τ−o(1)}`;
2. proximity-gap count `a(δ^* − 2η) ≥ n^{τ−o(1)}` while `Δ(u_1, C) ≥ δ^* − η`.

**Proposition 4** (App. A): `|{λ : Δ(u_0+λ u_1, C) ≤ δ^* − 2η}| ≥ p/(2n)`, `η = Θ(1/log n)`, `β > 12/5` only.

**Relation to (a).** KKH never mentions `r_E`, `2^{−128}`, or rates `1/4, 1/8, 1/16`. The attack radius is `δ^* − Θ(1/log n)` with `δ^* ≈ 1 − ρ` (Singleton). For large `q`, `r_E` sits within `1/log_2 q` of `1−ρ` (CS25 Claim 1), so at `n = 2^{20}` and `β ≈ 12/5` one has `η = Θ(1/20)` which can lie **below** `r_E` — but KKH does not check or claim this, and the failure probability is `n^{τ}/p` or `1/(2n)`, not a `2^{−128}` ceiling at `r_E − Θ̃(1/n)`. **(a) absent.**

**Relation to (b).** Same vanishing-polynomial / crystal family, **different quantifiers**: infinitely many `n`, `p = Θ(n^β)` with `β > 12/5`, `η = Θ(1/log n)`, lists `n^{τ−o(1)}`. **Not** “every admissible field”, **not** `η ≈ 1.2–1.4%`, **not** lists `2^{23}–2^{61}`. **(b) as stated: absent.** Implied only at the level of “this construction genus exists”.

**Stated corollaries** (complete numbered list in `refs/DIGEST_kkh_eprint_2026-782.md`): Conjectures 1–2 (BCI⁺20 / BGKS20) false for smooth prime-field RS at `η = Θ(1/log n)`; Thm 1; Props 1–4; Lemmas 1–3. Nothing of the form of (a) or (b).

### 2.3 BCH⁺25 §6 — **this is KKH’s “Lemma 3 [BCI⁺20]”**

Local `refs/2025-2055.pdf`. Section 6, pp. 34–36 of the ePrint.

**Lemma 6.1** (verbatim shape). Let `L` be a set of functions `S → 𝔽_q`. Suppose any two elements of `L` have at most `A` agreements. Then
`𝔼_{α ∈ S} [|L(α)|] ≥ (1/2) min(|L|, |S|/A)`,
where `L(α) = {h(α) : h ∈ L}`.

**Proof mechanism.** Second-moment / Cauchy–Schwarz on `W(α, y) = |{h ∈ L : h(α)=y}| / |L|`; `𝔼 Σ_y W^2 = (1/|L|^2) ( |L| + Σ_{h_1 ≠ h_2} agree(h_1,h_2) )`; harmonic-mean bound. **Exactly** the argument KKH attributes to `[BCI⁺20]` and then says “we refer to [BCH⁺25, Section 6] for details.”

**§6.2 / Theorem 1.9.** `γ = LDR_{𝔽_q, D, q}(δ) + 2/n` ⇒ there exist `f, g` with `|{z : Δ(f+zg, C) ≤ γ}| ≥ q/(2n)` but `Δ([f,g], C^2) ≥ δ − 1/n`. This is a **list-decoding-radius barrier** for proximity gaps, for **any** domain, not a sub-capacity smooth-domain ceiling of type (a).

**Does §6 support KKH’s attributed statement?** **Yes**, as a general combinatorial lemma, proved here. **No**, as a lemma of BCI⁺20. KKH’s App. A construction (quotienting a large list) uses 6.1 with `S = 𝔽_q` and `A ≤ k`, which is licensed by 6.1 but is not a theorem of BCI⁺20.

### 2.4 BCI⁺20, J. ACM 70(5) 2023 — **no Lemma 3 of that shape**

ePrint 2020/654 (local `refs/bci20_eprint_2020-654.pdf`, 61 pp.) was already read in full; no such lemma (`refs/DIGEST_bci20_2020-654.md`).

**Journal version.** Eli Ben-Sasson, Dan Carmon, Yuval Ishai, Swastik Kopparty, Shubhangi Saraf, *Proximity Gaps for Reed–Solomon Codes*, J. ACM **70**(5) (2023), doi:10.1145/3614423. Accessed via NSF PAR (`par.nsf.gov/servlets/purl/10467091`), which is the ACM-typeset article (© 2023 ACM, ISSN 0004-5411). OCR is dirty; **lemma numbers are not**. Occurring lemmas: **4.2, 4.3, 4.4, 5.3, 6.3, 7.5, 7.6, 8.2, A.1**. There is **no Lemma 3**. Lemma 6.3 is: if an affine space has many `δ`-close points then the corresponding *linear* space is entirely `δ`-close — a proximity-gap reduction, **not** `𝔼_α |L(α)| ≥ (1/2) min(|L|, |S|/A)`. No second-moment argument on agreement distributions `W_α` appears.

**Definitive: no.** The journal version does not contain a “Lemma 3” of the attributed shape that the ePrint lacks. KKH’s bracket `[BCI⁺20]` is a mis-citation; the proof lives in BCH⁺25 Lemma 6.1.

### 2.5 Broader 2020–2026 sweep

Searched: “proximity gap”, “correlated agreement”, “mutual correlated agreement”, “list decoding capacity Reed-Solomon lower bound”, “FRI soundness counterexample”, “smooth domain Reed-Solomon”.

| Paper | Verdict vs (a)/(b) |
|---|---|
| **Diamond–Gruen ePrint 2025/2010** | Explicit CA counterexamples; `ρ → 0`, `γ → 1`, `q = n^{c^*+1}`, `err > n^{c^*}/q`. **Not** smooth-domain, **not** rates `1/4, 1/8, 1/16`, **not** below `r_E` in the STARK regime. |
| **BCH⁺25 Thm 1.6 / 1.13** | Char-2 subspace-domain failures; prime-field failures **conditional** on Conjecture 1.12 (sumsets of small multiplicative subgroups). KKH discharges a weaker variant. Not (a)/(b). |
| **Kambiré ePrint 2604.09724** | Companion to KKH §2; `ρ ∈ (0,1/2)`, `η = Θ(1/log n)`, smooth `μ_n`. Same family as KKH, same quantifier gap vs (b). |
| **Goyal–Guruswami ePrint 2025/2054, GGSW 2607.08516, Yuan–Zhu** | **Positive** results for subspace-design / **random** RS up to `r_E`. They isolate the smooth deterministic domain as the remaining gap; they do not exhibit (a) or (b). |
| **Haböck MCA-to-Johnson; Zei24; GKL24** | Positive MCA to Johnson. Not counterexamples. |

No 2020–2026 paper was found that states an explicit MCA failure probability `> 2^{−128}` at radii strictly below `r_E` for smooth domains at rates `1/4, 1/8, 1/16`, nor an unconditional construction at every admissible field with `η ≈ 1.2–1.4%` and lists `2^{23}–2^{61}`.

---

## Item 3 — integer circulant determinants and small Mahler measure

**Dedekind group determinant.** For finite abelian `G`, `det(x_{gh^{−1}})_{g,h} = Π_{χ ∈ Ĝ} (Σ_g χ(g) x_g)`. For `G = C_n` this is the circulant identity `det C(a_0,…,a_{n−1}) = Π_{k=0}^{n−1} f(ζ_n^k)` with `f(x) = Σ a_i x^i`. Equivalently `Res(f, x^n − 1)` up to sign. Classical; mechanism algebraic (characters). **Relevance:** names our `Res(P, x^n−1)`.

**Newman 1980a.** M. Newman, *On a problem suggested by Olga Taussky-Todd*, Illinois J. Math. **24** (1980) 156–158. (Abstract/text from the journal page and later expositions; original PDF not obtained.)

- **Statement.** Let `S(n)` be the set of integers occurring as `n × n` integer circulant determinants. If `gcd(m,n) = 1` then `m ∈ S(n)`. If `p | gcd(m,n)` and `p^α ‖ n`, then `p^{α+1} | m`. In particular `n ∉ S(n)` for `n > 1`.
- **Mechanism.** Factorisation `det = Π_{d|n} N_{ℚ(ζ_d)/ℚ}(f(ζ_d))` and the unique prime above `p` in the `p`-power cyclotomic field when `p | n`.
- **Relevance.** A **divisibility obstruction when `p | n`**. Our bad primes divide `Res(P, x^n−1)` with `p ∤ n` (`n | p−1`). Newman’s theorem does **not** constrain that case. No multiplicity-`h` count for a fixed large `p`.

**Newman 1980b.** *Determinants of circulants of prime power order*, Linear and Multilinear Algebra **9** (1980) 187–191. Determines `S(p)` and sandwiches `S(p^2)`. Not a high-multiplicity statistic.

**Kaiblinger 2012.** N. Kaiblinger, *On integer circulant determinants of order 16* is later; the 2012 result (as quoted by arXiv:2204.05014 Thm 1.1 of the order-16 paper): `S(4) = ℤ_{odd} ∪ 16ℤ`; `S(8) = ℤ_{odd} ∪ 32ℤ`; `ℤ_{odd} ∪ 2^{2k−1}ℤ ⊂ S(2^k) ⊂ ℤ_{odd} ∪ 2^{k+2}ℤ` for `k ≥ 4`. **Which integers occur**, not how often a fixed `p` divides to power `h`.

**Order-16 completion.** arXiv:2204.05014: `S(16) = ℤ_{odd} ∪ 128ℤ ∪ {64 p^2 m : p ≡ 3 (mod 8)}`. Still a value-set, not a multiplicity distribution.

**Lehmer / Mahler measure.**

- **Smyth 1971.** C. J. Smyth, *On the product of the conjugates outside the unit circle of an algebraic integer*, Bull. London Math. Soc. **3** (1971) 169–175. If `α` is non-reciprocal, `M(α) ≥ θ_0` where `θ_0 ≈ 1.324717` is the real root of `x^3 − x − 1` (smallest Pisot number). **Unconditional, sharp.**
- **Dobrowolski 1979.** E. Dobrowolski, *On a question of Lehmer and the number of irreducible factors of a polynomial*, Acta Arith. **34** (1979) 391–401. If `α` is not a root of unity, `deg α = d ≥ 2`, then `M(α) > 1 + (1/1200) (log log d / log d)^3`. Voutier later made the constant `1/4` for all `d ≥ 2`. The `(log log d / log d)^3` shape has not been improved.
- **Mechanism.** Resultant of the minimal polynomial of `α` and of `α^p` is a multiple of `p^d`; auxiliary polynomial. Archimedean.

**What we wanted and did not find.** A bound on the number of `n` (or of bounded-height coefficient vectors) for which a **fixed large prime `p`** divides the circulant determinant to **multiplicity `h`**. Newman/Kaiblinger constrain *which* integers arise as determinants. Dobrowolski/Smyth bound `Π_ζ |P(ζ)|` from below in the archimedean metric, i.e. the same height budget already in the resultant no-go. Neither gives a `p`-adic multiplicity statistic. **Not found.**

---

## Item 4 — equidistribution / point-counting

**Li–Wan distinct-coordinate sieve.** J. Li, D. Wan, *A new sieve for distinct coordinate counting*, Sci. China Math. **53** (2010) 2351–2362. Replaces `2^{C(k,2)}` inclusion-exclusion terms by `k!`. **Combinatorial sieve + Weil/character sums** when applied.

**Zhu–Wan 2010.** G. Zhu, D. Wan, *An asymptotic formula for counting subset sums over subgroups of finite fields*, arXiv:1101.0289. Local `refs/zhu-wan_1101.0289.pdf`. **This is `Φ_1` averaged.**

- **Theorem 1.1.** `H ≤ 𝔽_q^×` of index `m`, `|H| = (q−1)/m`. For `1 ≤ k ≤ |H|` and `b ∈ 𝔽_q^×`,
  `|M_H(k,b) − (1/q) C(|H|, k)| ≤ √(2/q) · C(⌊√q⌋ + k + m √(q/p)⌋ , k)`
  (display as in the PDF: error `≤ √2/√q · C(√q + k + m √(q/p), k)`); a similar bound for `b = 0` without the `√2`.
- **Corollary 1.2.** If `p > 2`, `m < c √q`, and `6 ln q < k ≤ |H|/2`, then `M_H(k,b) > 0` for all `b`.
- **Mechanism.** **Fourier / Gauss and Jacobi sums** plus the Li–Wan sieve. Additive floor of Weil size.
- **Regime.** Nontrivial when the index `m` is small, i.e. `|H|` a **large** subgroup (`m ≪ √q` means `|H| ≫ √q`). At `|H| = p^{0.078}` one has `m ≈ p^{0.922}`, far outside the corollary. The error then swamps the main term.
- **Relevance.** Exact tool for distinct `k`-subset sums in `H`, but the **large-subgroup / small-index** side of the brief’s “flank where the count is large”. Does not bite at `ε = 0.078`. `h = 1` only.

**Finite-field Vinogradov / decoupling / efficient congruencing.** Already checked in `notes/lit_sweep24_VMVT_Hua_EC_decoupling.md`. Update: still **no** Bourgain–Demeter `ℓ^2`-decoupling and **no** Wooley efficient congruencing with the variable set a small multiplicative subgroup of `𝔽_p`. Mansfield–Mudgal (incidence, arbitrary sparse `A`, `|A| ≪ p^{1/2}`) is the only quadratic VMVT that applies verbatim to `μ_n` at `n ∼ √p`, and it is weaker than subgroup-specific records. Wooley’s nested EC needs translation–dilation invariance of an additive filtration, not the tower `μ_{2^v} ⊃ μ_{2^{v−1}}`.

**Deep holes of RS over subgroup domains.** Cheng–Murray conjecture (deep holes of *standard* RS, domain `𝔽_q`, are degree-`k` words) is still open in general; Li–Wan / Zhu–Wan / Cafure et al. give partial results via Weil + the distinct-coordinate sieve. Guruswami–Vardy: deciding deep holes of *generalized* RS is co-NP-complete. For **multiplicative-subgroup domains** the classification is false in general (cited as [25], [26] in Wan’s projective-RS survey). No theorem was found that the covering radius / deep-hole support on `μ_n` is exactly the crystal.

---

## Item 5 — pattern theorem

**Kesten 1963.** H. Kesten, *On the number of self-avoiding walks*, J. Math. Phys. **4** (1963) 960–969.

- **Statement** (as in Madras–Slade, *The Self-Avoiding Walk*, Ch. 7, and Janse van Rensburg’s appendix). A *pattern* `P` is a finite SAW. `P` is *proper* if it can occur at least twice on some SAW. Then there exist `a > 0` and `c > 0` such that the number of `n`-step SAWs containing fewer than `a n` occurrences of `P` is at most `μ^n e^{−c n}` (“almost all” = except an exponentially small fraction). Equivalently, the growth rate of pattern-avoiding walks is **strictly smaller** than `μ`.
- **Hypotheses.** Nearest-neighbour SAW on `ℤ^d`, `d ≥ 2`; properness (insertable more than once); the proof uses **bridges** (Hammersley–Welsh unfolding) whose counts are supermultiplicative, and a geometric insertion of `P` into a bridge.
- **Mechanism.** Concatenation / unfolding combinatorics. Not algebraic.

**Sumners–Whittington 1988.** D. W. Sumners, S. G. Whittington, *Knots in self-avoiding walks*, J. Phys. A **21** (1988) 1689–1694. Independently **Pippenger**, *Knots in random walks*, Discrete Appl. Math. **25** (1989) 273–278.

- **Statement.** All except exponentially few sufficiently long self-avoiding polygons on the simple cubic lattice are knotted. There exists `μ_0 < μ` such that the number of unknotted `n`-gons is `e^{o(n)} μ_0^n`. Hence `Pr(unknotted) → 0` exponentially. The engine is Kesten’s theorem applied to a knotted insertable pattern (a trefoil in a cube, connectable as a bridge).
- **Relevance.** Exact shape of the desired statement (structured phase has strictly smaller exponential growth). The geometry (bridges, lattice insertion) is not free.

**Abstract / axiomatized versions.**

- **Madras 1999.** N. Madras, *A pattern theorem for lattice clusters*, Ann. Comb. **3** (1999) 357–384; arXiv:math/9902161. Extends Kesten to bond/site animals and trees on a **periodic lattice in `ℝ^d`**: if a local configuration of sites and bonds can occur in large clusters, it occurs `≥ a n` times in all but `e^{−c n}` of the `n`-clusters. Used to get `lim |C_{n+1}|/|C_n| = λ`. Hypotheses are geometric (periodicity, a concatenation/insertion scheme on the lattice). **Not** an axiom system for an arbitrary supermultiplicative monoid.
- Weighted / interacting SAWs and SAPs: Janse van Rensburg 2007, *J. Phys. A* **40** 7539, “fits into Madras’s framework”.
- **Not found:** a theorem stated for a general supermultiplicative combinatorial monoid with an insertable local pattern, with no residual lattice geometry. The Hopf-monoid “pattern group” literature is representation-theoretic and unrelated.

**Relevance.** The solution monoid under disjoint union plus the always-insertable antipodal pair `{a, −a}` matches the *shape* of Kesten’s hypotheses, but every published pattern theorem still uses a geometric insertion (bridges, lattice animals). Importing it requires redoing that insertion in the subset-of-`μ_n` category; there is no off-the-shelf abstract theorem.

---

## Item 6 — completeness

**Reed–Muller low-weight codewords.** Kasami–Tokura: the codewords of `RM(r, m)` of weight `< 2^{m−r+1}` (i.e. below `2.5` times the minimum distance `2^{m−r}`) are classified; they are affine-geometry objects (supports of products of `r` linearly independent affine forms, and a short list of exceptions). Minimum weight is `2^{m−r}`, achieved by affine subspaces of codimension `r`. **Boolean cube, char 2, additive domain.** No theorem was found that the minimum weight of a **binary** (`{0,1}`-valued) codeword in a dual-RS / split BCH / gap code `𝒟_h` over `𝔽_p` with evaluation domain `μ_n` is the crystal parameter `M` rather than `h+1`. Sweep `#28` already recorded the split-BCH ternary near-min-weight count as unpublished.

**Croot–Lev–Pach / slice rank.** E. Croot, V. Lev, P. Pach, *Progression-free sets in `ℤ_4^n` are exponentially small*, Ann. of Math. **185** (2017) 331–337; Tao slice-rank reformulation; Ellenberg–Gijswijt capsets in `𝔽_q^n`.

- **Statement (CLP).** A progression-free `A ⊆ (ℤ/4ℤ)^n` has `|A| ≤ 4^{γ n}` for an explicit `γ < 1`.
- **Ground set.** `(ℤ/4ℤ)^n` or `𝔽_q^n` — a **vector space**. The polynomial method uses the graded algebra of functions on that space.
- **Over `ℤ`:** not found as a slice-rank theorem. Over a **multiplicative-subgroup ground set**: not found. (Naslund–Sawin sunflowers in `{0,1}^n` is still a vector-space / cube theorem.)
- **Relevance.** Already priced out internally; no published variant moves the ground set to `μ_n` or to `ℤ`.

---

## Five-line executive summary

1. **Stepanov is real at `h = 1`, two variables, and at energy, down to `|H| = p^{0.078}`** — Garcia–Voloch / HBK `|H ∩ (H+μ)| ≪ |H|^{2/3}` and `E_+(H) ≪ |H|^{5/2}` (improved to `|H|^{49/20}` by MRSS at `|H| ≤ √p`) — with no additive floor and no archimedean budget; the remembered `5/2` is HBK, not Shkredov, and is sharp only at `|H| ∼ p^{2/3}`.
2. **Nothing located goes past curves / single equations** to a pointwise unconditional bound on `H^j ∩ V` for `codim V = h > 1` in the small-subgroup regime; KSV’s “systems” are scalings of one bivariate `P`; Leitner’s char-`p` ZP is a *conjecture* for curves in `𝔾_m^n` (proved for `n=3`), and naive MM is false in char `p`.
3. **BGK is Fourier/sum-product, not Stepanov**, and re-imports the additive floor; it is calibration, not the third mechanism.
4. **(a) and (b) are absent** from CS25, KKH, BCH⁺25, and both the ePrint and J. ACM forms of BCI⁺20; CS25 still *conjectures* small error below `r_E`; KKH is `η = Θ(1/log n)` for infinitely many `n=2^b`, `p=Θ(n^β)`, not a `2^{−128}` ceiling at `r_E − Θ̃(1/n)` and not `η ≈ 1.2–1.4%` on every admissible field.
5. **KKH’s “Lemma 3 [BCI⁺20]” is BCH⁺25 Lemma 6.1**; the J. ACM 70(5) 2023 article has no lemma of that shape (lemmas 4.2–4.4, 5.3, 6.3, 7.5–7.6, 8.2, A.1 only) — that open citation is closed.
