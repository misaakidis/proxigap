# Lit sweep #13: proving (V) — growing-\(w\) monodromy / subgroup Vinogradov / CLT

*2026-07-19. Target:*
\[
R_k=\#\{(a,b)\in\mu_s^{2k}:p_j(a)=p_j(b),\,1\le j\le w\}
\le\mathrm{poly}(s)\,(D_k+N_k),
\]
*with \(D_k\sim k!\,s^k\), \(N_k=s^{2k}/p^w\), regime \(s\sim\sqrt p\), \(s=2^v\), **\(w,k\) up to \(\Theta(s)\)**. Equivalently Gaussian equidistribution of \(P(\xi)/\sqrt s\) with cancellation across \(\xi\), not pointwise Weil.*

Search paths: arXiv (Katz/Sawin/Bonolis/Mudgal/Ostafe), ePrint 2026/*, MathOverflow keywords, personal pages (Katz Princeton, Kowalski ETH, Sawin, Shparlinski UNSW). Explicit 2025–2026 pass included.

---

## Strand 1 — \(w\)-uniform / growing-rank big monodromy

### 1.1 Katz — Moments, monodromy, and twisted \(L\)-functions (classical backbone)

**Cite.** N. M. Katz, *Moments, Monodromy, and Perversity* (Annals of Math. Studies **159**, 2005); *Twisted \(L\)-Functions and Monodromy* (Annals of Math. Studies **150**, 2002); *Exponential Sums and Differential Equations* (Annals of Math. Studies **124**, 1990); with Pham Tiep: *Moments, Exponential Sums, and Monodromy Groups* (Forum of Math. Sigma **article**) and the **monograph** *Exponential Sums, Hypergeometric Sheaves, and Monodromy Groups* (Princeton UP). *(Corrected 2026-07-19: the first pass cited a single "kt24 monograph" conflating the article and book titles.)*

**Exact content (MMP Thm / Moment Theorem, schematic).** For a “\(d\)-separating” function space \(\mathcal F\) on a variety and a suitable Twist perverse sheaf, the even moments \(M_{2k}\) of the associated lisse sheaf are controlled for all \(2k\le d\), and the geometric monodromy is determined via Larsen’s alternative when moments match classical groups.

**Hypotheses.** Degree / Swan conductor / separating parameter **fixed** relative to \(p\); monodromy computations for Airy / hypergeometric / moment-curve phases typically fix the phase degree \(w\).

**Transfer.** Gives the *philosophy* of (V) (moments \(\Leftrightarrow\) monodromy) for **fixed** \(w\). When \(w=\Theta(s)=\Theta(\sqrt p)\), the sheaf rank / Swan conductor grow with \(p\); Katz’s theorems do **not** claim uniformity in that range. **VACUOUS** for \(w=\Theta(s)\).

**Found via.** Direct Katz bibliography + “moments exponential sums monodromy”.

### 1.2 Sawin–Forey–Fresán–Kowalski — Quantitative sheaf theory

**Cite.** Will Sawin, Arthur Forey, Javier Fresán, Emmanuel Kowalski, *Quantitative sheaf theory*, J. Amer. Math. Soc. **36** (2023); arXiv:2101.00635.

**Exact statement (informal from abstract / Thm on complexity).** There is a complexity \(c(\mathcal F)\) of \(\ell\)-adic complexes on quasi-projective varieties such that the six operations are continuous in \(c\), and \(c\) bounds the sum of Betti numbers, often **uniformly in the characteristic**.

**Transfer.** Best modern tool for *uniform-in-\(p\)* Betti control. Complexity of Artin–Schreier sheaves attached to degree-\(w\) phases typically grows like \(\mathrm{poly}(w)\). Controlling the \(2k\)-th moment of \(P(\xi)\) via \(H_c^*(\mathrm{tensor}^{2k})\) therefore incurs \(\mathrm{poly}(w)^{O(k)}\) losses — **catastrophic** when \(w,k=\Theta(s)\). Does **not** deliver \(R_k\le\mathrm{poly}(s)(D_k+N_k)\). **Partial infrastructure / VACUOUS as a direct proof of (V).**

### 1.3 Bonolis–Kowalski–Woo (2025) — Uniform stratification in families

**Cite.** Dante Bonolis, Emmanuel Kowalski, Katharine Woo, *Stratification theorems for exponential sums in families*, arXiv:2506.18299 (June 2025). Motivated by Bonolis–Pierce–Woo, arXiv:2505.11226.

**Exact statement (Thm 1.6 / 1.8, schematic).** Katz–Laumon / Fouvry–Katz stratifications admit **algebraically and analytically uniform** variants when \((V,f)\) vary in families: KL-data (strata degrees, constants, primes of bad reduction) bounded in terms of coefficient sizes / complexity of the family.

**Transfer.** Excellent for sieves with **varying coefficients at fixed degree**. Does not compute geometric monodromy of the moment-curve family as \(w\to\infty\), nor cancel the \(p^{k/2}\) Weil loss in \(\sum_\xi|P|^{2k}\). **Partial / not a proof of (V).** **Newest 2025 hit on Strand 1.**

### 1.4 Finite monodromy for \(x^d+tx\) (growing \(d\), fixed family shape)

**Cite.** A. Rojas-León et al. / related, arXiv:1711.01584: numerical criterion for finite monodromy of \(t\mapsto\sum_x\psi(x^d+tx)\).

**Transfer.** Degree \(d\) can grow, but the **family is 1-parameter** and monodromy is often *finite* for special \(d\) (APN-related) — opposite of the large-monodromy / Gaussian regime needed for (V). **not applicable.**

### Strand 1 verdict

**[NOT FOUND]** any theorem giving moment bounds for exponential-sum families with **both** moment order \(k\) and phase degree \(w\) growing polynomially in \(p\) (or in \(s\sim\sqrt p\)).

---

## Strand 2 — Averages over characters trivial on a subgroup

### 2.1 Katz — *Convolution and Equidistribution*

**Cite.** N. M. Katz, *Convolution and Equidistribution: Sato–Tate Theorems for Finite-Field Mellin Transforms* (Annals of Math. Studies **180**, 2012).

**Content.** Mellin transforms over \(\mathbb F_q^\times\); equidistribution of character-twisted sums as the multiplicative character varies.

**Transfer.** Closest classical match to the decomposition \(P=(1/d)\sum_{j=0}^{d-1}T_j\) with \(T_j\) twisted moment-curve sums. Treats **varying \(\chi\)**, not the **joint law of a fixed coset** \(\{\rho^j\}_{j<d}\) of characters trivial on \(\mu_s\), nor the destructive interference that makes \(P\sim\sqrt s\) while each \(|T_j|\sim p^{w/2}\). **Partial philosophy / not the joint object.**

### 2.2 Perret-Gentil — Gaussian short sums of trace functions

**Cite.** Corentin Perret-Gentil, *Gaussian distribution of short sums of trace functions over finite fields*, Math. Proc. Cambridge Phil. Soc. **163** (2017) 385–422; arXiv:1609.09334.

**Exact hypothesis.** Short **intervals** \(I_q\subset\mathbb F_q\) with \(\log|I_q|=o(\log q)\); center varies; Deligne equidistribution + Katz monodromy \(\Rightarrow\) Gaussian limit.

**Transfer.** **Intervals, not multiplicative subgroups.** No version for \(\sum_{a\in\mu_s}\psi(f(a))\) with \(s\sim\sqrt p\) and \(f\) of growing degree. **not applicable** to Strand 2 as stated. (Found via “Perret-Gentil Gaussian trace”.)

### Strand 2 verdict

**[NOT FOUND]** joint equidistribution / interference control for \((T_0,\ldots,T_{d-1})\) along the coset of characters trivial on \(\mu_s\), in the regime \(d=(p-1)/s\sim\sqrt p\), \(w\) growing.

---

## Strand 3 — Energy / Vinogradov on multiplicative subgroups

### 3.1 Mudgal–Mansfield — quadratic Vinogradov in \(\mathbb F_p\) (best \(w=2\))

**Cite.** Sam Mansfield & Akshat Mudgal, *A quadratic Vinogradov mean value theorem in finite fields*, Q. J. Math. (2024); arXiv:2310.02950.

**Exact (Thm 1.3).** For \(s\ge 3\), \(A\subseteq\mathbb F_p\) with \(|A|\ll p^{1/2}\),
\[
J_s(A)=\#\{x\in A^{2s}:\textstyle\sum(x_i-x_{i+s})=\sum(x_i^2-x_{i+s}^2)=0\}
\ll|A|^{2s-2-1/9}.
\]

**Transfer.** Exactly the ordered \(w=2\) energy at \(s\sim\sqrt p\). Saving \(s^{1/9}\) over trivial \(s^{2s-2}\); annealed is \(\asymp s^{2s-3}+s^{2s-1}/p\). **Does not reach** \(D_k+N_k\); **\(w=2\) only**; \(k\) here is the Vinogradov \(s\)-parameter (confusing notation), not unrestricted. **Best Strand-3 hit; still short of (V).** (Cf. lit sweep #8.)

### 3.2 MRSS / HBK — additive energy of subgroups (\(w=1\))

**Cite.** Murphy–Rudnev–Shkredov–Shteinikov, J. Théor. Nombres Bordeaux **31** (2019); Heath–Brown–Konyagin, Q. J. Math. **51** (2000).

**Transfer.** \(E^+(\mu_s)\ll s^{49/20}\mathrm{polylog}\) at \(s\le\sqrt p\) — near but above annealed \(s^2\). Only \(w=1\).

### 3.3 Ostafe–Shparlinski–Voloch — Weil sums over small subgroups

**Cite.** Alina Ostafe, Igor E. Shparlinski, José Felipe Voloch, *Weil sums over small subgroups*, Math. Proc. Cambridge Phil. Soc. **176** (2024) 39–53; arXiv:2211.07739.

**Exact (Thm 1.1).** For \(f\in\mathbb F_p[X]\) of degree \(n\ge 1\) and subgroup \(G\) of order \(\tau\ge p^{3/7+\varepsilon}\),
\[
S(G;f)\ll \tau\,p^{-\eta_n(\varepsilon)}
\]
(with explicit \(\eta_n(\varepsilon)>0\) depending on \(n,\varepsilon\)). Nontrivial below the classical Weil-completing range \(\tau\ge p^{1/2+\varepsilon}\).

**Transfer.** At \(\tau\sim\sqrt p>p^{3/7}\), gives **pointwise** saving for fixed \(n=\deg f\). Implied constants / exponents depend on \(n\); **\(n=\Theta(\sqrt p)\) not covered**. Does not control \(\sum_\xi|P(\xi)|^{2k}\). **Partial / pointwise only; VACUOUS for \(w=\Theta(s)\).**

**Validation addendum (2026-07-19, PDF read, Thm 1.1 confirmed verbatim).** Two upgrades to the first-pass reading:
(i) the vacuity is **quantitative**: their remark after (1.7) gives \(\eta_n(\varepsilon)\ge c\,(7\varepsilon/9)^{n-1}/(n-2)!\) — the saving decays *factorially* in the degree, so at \(n=w=\Theta(s)=\Theta(\sqrt p)\) it is dead beyond any constants-chasing.
(ii) **Remark 1.3 (missed in the first pass): the bound holds with \(\eta_r\) in place of \(\eta_n\) when \(f\) has only \(r\) monomials — the saving depends on SPARSITY, not degree.** Our phase \(\xi\cdot(a,\dots,a^w)\) at an \(r\)-sparse challenge \(\xi\) is exactly this shape. Combined with 1.3 (BKW uniform stratification), this suggests the one concrete partial route this sweep surfaces: stratify \(\sum_\xi|P(\xi)|^{2k}\) by the sparsity of \(\xi\), price sparse strata pointwise via \(\eta_r\) (honest, degree-free), and confine the equidistribution burden to the dense strata. Does not prove (V); first real bridge between Strands 1 and 3. See §V below.

### 3.4 Corvaja–Zannier / Makarychev–Vyugin — subgroup points on curves

**Cite.** Corvaja–Zannier, JEMS **15** (2013); Makarychev–Vyugin, Arnold Math. J. **5** (2019). Bound \(\#\{(x,y)\in G\times G:P(x,y)=0\}\ll\max(|G|^{2/3},|G|^2/p)\) with degree-dependent prefactors.

**Transfer.** Controls **one** equation (\(w=1\) avatar of collisions). For the full system \(p_j(a)=p_j(b)\) (\(w\) equations) one needs a **complete intersection / higher-dimensional** analogue — **[NOT FOUND]** at \(w=\Theta(s)\). Degree-\(\Theta(s)\) prefactors make bounds trivial (sweep #12).

### Strand 3 verdict

**[NOT FOUND]** Vinogradov mean value on \(\mu_s\) for **\(w\ge 3\)** with \(k>w\) reaching \(D_k+N_k\) at \(s\sim\sqrt p\). No char-\(p\) decoupling theorem for the moment curve on subgroups.

---

## Strand 4 — CLT for exponential sums over subgroups

### 4.1 Perret-Gentil (above) — intervals only

**not applicable.**

### 4.2 Classical \(w=1\) — Gauss sums over subgroups

Standard; not joint \(w\ge 2\).

### Strand 4 verdict

**[NOT FOUND]** Gaussian limiting law for \(\sum_{a\in H}\psi(\xi_1 a+\cdots+\xi_w a^w)\) with \(H=\mu_s\), \(s\sim\sqrt p\), **\(w\ge 2\)** (joint phase), as \(p\to\infty\). Function-field analogues with growing \(w\) likewise **[NOT FOUND]** as published CLTs.

---

## Strand 5 — Counterexample-shaped / excess solutions

### 5.1 Lam–Leung / Sivek — 2-power vanishing condensate

**Cite.** Known to the program: for \(s=2^v\), structured vanishing of low power sums on cosets. **Structural**, not “accidental char-\(p\)” excess in the gas.

### 5.2 Alon et al. — additive patterns in subgroups

**Cite.** e.g. Alon–Bourgain, additive patterns in multiplicative subgroups — thresholds for \(x+y=z\) in subgroups.

**Transfer.** Different equations; does not refute (V).

### Strand 5 verdict

**[NOT FOUND]** any lower bound \(R_k\gg (D_k+N_k)\cdot s^{\varepsilon}\) from accidental char-\(p\) components of the moment variety meeting \(\mu_s\), beyond the known 2-power condensate. A refutation of (V) remains open (and valuable).

---

## Strand 6 — Prize-adjacent sweep (June–July 2026 pass)

| Item | Link | Relevance to (V) / list GC |
|---|---|---|
| Arnon–Boneh–Fenzi 2026/680 | eprint.iacr.org/2026/680 | Open problems; smooth \(\mu_{2^v}\) domain — **context**, not a proof of (V) |
| Chai–Fan 2026/858 | Threshold-halving FRI above Johnson | Protocol soundness; **not** fiber/\(R_k\) number theory |
| Chai–Fan 2026/861 | Action–orbit FRI \(O(1)/\|F|\) | Same; reduces to number-theory Q1/Q2 (norms) — adjacent but not (V) |
| Jo 2026/1432 | MCA beyond Johnson, \(O(K^6/q)\) | MCA face; polynomial bad-parameter count — **not** (V) |
| SoK 2026/1367 | FRI→STIR/WHIR survey | Systematizes post-2025 capacity disproof |
| Crites–Stewart 2025/2046; KKH 2026/782; Diamond–Gruen 2025/2010 | Capacity disproofs / related | Already in corpus |

**[NOT FOUND]** any June–July 2026 posting that proves RS list-size \(\Lambda_{\max}\le\mathrm{poly}\cdot A\) on smooth domains above Johnson, or that proves (V).

---

## Ranked shortlist (5 most actionable)

1. **Katz, *Moments, Monodromy, and Perversity* (2005) + *Convolution and Equidistribution* (2012)** — correct language for (V); Mellin/twist structure of \(P=\frac1d\sum T_j\). Fixed-\(w\) only.
2. **Sawin–Forey–Fresán–Kowalski, *Quantitative sheaf theory* (JAMS 2023)** — only modern complexity calculus that could *in principle* track \(w\)-growth; currently too lossy for \(w,k=\Theta(s)\).
3. **Mudgal–Mansfield (QJM 2024)** — best published \(w=2\) energy at \(s\sim\sqrt p\); template for what a \(w\ge 3\) theorem must beat.
4. **Ostafe–Shparlinski–Voloch (Math. Proc. Camb. 2024)** — best pointwise Weil-over-subgroup below \(\sqrt p\); shows AG+additive mix can beat completing — still pointwise/fixed deg.
5. **Bonolis–Kowalski–Woo, arXiv:2506.18299 (2025)** — newest uniform stratification; useful if one sieves over \(\xi\) or over \(A\), not a monodromy computation.

## Single most promising named technique for (V)

**Katz’s Moment Theorem / Larsen alternative on the Mellin–Fourier sheaf of the twisted moment curve, upgraded by Quantitative Sheaf Theory to track growing \(w\)** — i.e. compute (or bound) geometric monodromy of the object on \(\mathbf G_m\times\mathbf A^w\) encoding \((T_0,\ldots,T_{d-1})\), then deduce Gaussian moments up to \(k=\mathrm{poly}(s)\).

No published paper executes this with \(w\to\infty\). The obstruction is precisely Strand 1’s **[NOT FOUND]**: complexity/Betti bounds polynomial in \(w\) destroy room when \(w=\Theta(\sqrt p)\).

## Experts to consult

| Person | Why |
|---|---|
| **Will Sawin** | Quantitative sheaf theory; growing-complexity equidistribution |
| **Emmanuel Kowalski** / **Javier Fresán** / **Arthur Forey** | Trace functions; 2025 stratification; multi-variable appendix |
| **Nicholas Katz** | Moment-curve / Airy / Mellin monodromy (classical source) |
| **Akshat Mudgal** | Only person with Vinogradov-on-\(\mathbb F_p\) at \(s\sim\sqrt p\) |
| **Igor Shparlinski** / **Alina Ostafe** / **Felipe Voloch** | Weil sums / systems on small subgroups |
| **Pham Tiep** | Finite/large monodromy classification with Katz |

## Per-strand [NOT FOUND] summary

| Strand | Confirmed absence |
|---|---|
| 1 | Moments with **both** \(k\) and \(w\) polynomially growing in \(p\) |
| 2 | Joint law of twists trivial on \(\mu_s\) (interference \(\Rightarrow P\sim\sqrt s\)) |
| 3 | Subgroup Vinogradov for **\(w\ge 3\)** reaching \(D_k+N_k\) at \(s\sim\sqrt p\) |
| 4 | CLT for joint phases over multiplicative subgroups, \(w\ge 2\) |
| 5 | Accidental excess lower bound refuting (V) |
| 6 | New (June–July 2026) proof of list GC / (V) on smooth domains |

---

## V. Validation (2026-07-19, independent citation replay)

*Method: direct fetch of arXiv abstracts/PDFs and ePrint pages for every citation not
already vouched for by earlier sweeps; theorem statements read from the source, not
paraphrases. Discipline as in sweep #12's validation.*

**PASS (quoted correctly, verdicts stand).**

| Item | Check |
|---|---|
| Mansfield–Mudgal arXiv:2310.02950 | Title/authors/Thm confirmed verbatim: \(J_s(A)\ll|A|^{2s-2-1/9}\), \(s\ge3\), \(|A|\ll p^{1/2}\) |
| Ostafe–Shparlinski–Voloch arXiv:2211.07739 | Thm 1.1 read from PDF, confirmed verbatim (\(\tau\ge p^{3/7+\varepsilon}\), \(S\ll\tau p^{-\eta_n(\varepsilon)}\)); see §3.3 addendum for two upgrades |
| Bonolis–Kowalski–Woo arXiv:2506.18299 | Exists; abstract confirms part-survey + new uniform (algebraic & analytic) stratification theorems in families |
| ePrint 2026/1367 | Exists: Skatharoudis, *SoK: Hash-Based Polynomial Commitments and Low-Degree Tests: From FRI to Basefold, STIR, and WHIR*. Context-only, as stated |
| SFFK arXiv:2101.00635 (JAMS 2023), Perret-Gentil arXiv:1609.09334 (MPCPS 163) | Known-good from prior sweeps/corpus |

**CORRECTED.**

1. §1.1 Katz–Tiep citation: the "kt24 monograph" conflated the Forum Math. Sigma
   *article* (*Moments, Exponential Sums, and Monodromy Groups*) with the Princeton UP
   *monograph* (*Exponential Sums, Hypergeometric Sheaves, and Monodromy Groups*).
   Fixed in place.

**ADDED (material the first pass missed).**

2. OSV vacuity made quantitative: \(\eta_n(\varepsilon)\ge c(7\varepsilon/9)^{n-1}/(n-2)!\)
   — factorial decay in degree (§3.3 addendum (i)).
3. **OSV Remark 1.3 sparsity accommodation** (\(\eta_r\), \(r\) = #monomials): pointwise
   savings on sparse-\(\xi\) strata are degree-free. With BKW (§1.3) this yields the
   sweep's one concrete partial route to (V): **sparsity-stratified layer-cake** —
   sparse strata priced pointwise by \(\eta_r\), dense strata carry the equidistribution
   burden (§3.3 addendum (ii)). Falsifiable next experiment: split
   \(\sum_\xi|P(\xi)|^{2k}\) by \(\|\xi\|_0\) at toys, measure each stratum's share of
   \(R_k\) and per-stratum \(\max|P|\), and check whether the diagonal \(D_k\) mass sits
   in the dense strata (predict: yes — resonant/condensate \(\xi\) are dense; sparse
   strata are volume-suppressed \(\binom{w}{r}(p-1)^r/p^w\) and OSV-priced).

**Net after validation.** The six [NOT FOUND]s are load-bearing-safe: (V) and the
\(w=2\) template (`monodromy_w2_problem.md`) are confirmed unclaimed, and the expert
list stands. The single new actionable item produced by validation is the
sparsity-stratification probe above.

**Probe RESULTS (2026-07-19, `experiments/sparsity_strata.py`, predictions
in-file).** P1 PASS (dense stratum ≥ 84% of \(R_k-N_k\) for \(k\le w{+}1\), all 5
domains); P5 PASS (fold-axis identity exact). **Headline: at the prize shape
\(s\approx\sqrt p\) (μ₁₈/𝔽₁₆₃, μ₂₄/𝔽₇₃) the dense stratum carries ≈93–97% of
\(R_k-N_k\) FLAT in \(k\le6\), and the global \(\max|P|\) is dense** — P2/P4
split: fold-axis max only at inflated \(s/\sqrt p\ge3\) (there sparse share
crosses 10% at \(k^*=3\)–\(4\); at \(s\approx\sqrt p\), never, \(\le3.4\%\)).
So the sparsity-stratified route is VIABLE exactly in the prize regime: sparse
strata OSV-priceable and negligible, (V) burden localized to dense \(\xi\).
Follow-on: `monodromy_w2_execution.md` (twist mechanism exact at \(k\le w\);
measured k=3 non-paired twisted sums \(\sim p^{5/2}\) — the quantity a monodromy
theorem must reproduce).
