# Focused recon: (A) inverse-LO condensate counts inside \(\mu_s\), and (B) joint anticoncentration of two subgroup-linear forms

*2026-07-19. Follow-up to [`lit_sweep10_Littlewood_Offord_signlayer.md`](lit_sweep10_Littlewood_Offord_signlayer.md). Regime: \(s=2^v\mid(p-1)\), \(s\sim\sqrt{p}\), coset reps of \(\pm\) pairs in \(\mu_s\).*

**Piece A.** Turn inverse Littlewood–Offord (large \(\rho(T)\Rightarrow\{r_j\}\) in a GAP \(Q\)) into
\[
\#\{T\subseteq\mu_s:\rho(T)\gg\mathrm{poly}(|T|)/p\}\le\mathrm{poly}(s).
\]

**Piece B.** Joint fiber of \(L_1(\varepsilon)=\sum\varepsilon_j r_j\) and a folded form \(L_2\) on \(\mu_{s/2}\) (e.g. \(\sum\varepsilon_j r_j^2\) or support-profile linear form) should decorrelate to \(\approx(2^{|T|}/p)\cdot(\text{marginal}_2)\).

---

## Ranked results (most relevant first)

### 1. Subgroup ∩ additive shifts / energy — dissociation engine for Piece A

**Cites (Stepanov lineage).**
- A. Garcia & J. F. Voloch, *Fermat curves over finite fields*, J. Number Theory **30** (1988) 345–356: for multiplicative \(R\subset\mathbb F_p^\times\) with \(|R|<(p-1)/((p-1)^{1/4}+1)\) and \(\mu\neq0\),
  \[
  |R\cap(R+\mu)|\le 4|R|^{2/3}.
  \]
- D. R. Heath-Brown & S. V. Konyagin, *New bounds for Gauss sums derived from \(k\)th powers…*, Q. J. Math. **51** (2000) 221–235: Stepanov energy of subgroups; \(|R\pm R|\gg|R|^{3/2}\) for \(|R|\ll p^{2/3}\).
- I. D. Shkredov & I. V. Vyugin, *On additive shifts of multiplicative subgroups*, Sbornik Math. **203** (2012) 844–863; arXiv:1102.1172, **Cor. 1.2**: for \(k\ge1\), distinct nonzero \(\mu_i\), and
  \[
  32k\,2^{20k\log(k+1)}\le|R|,\qquad p\ge4k|R|(|R|^{1/(2k+1)}+1),
  \]
  \[
  \bigl|R\cap(R+\mu_1)\cap\cdots\cap(R+\mu_k)\bigr|\le4(k+1)\bigl(|R|^{1/(2k+1)}+1\bigr)^{k+1},
  \]
  i.e. \(\ll_k|R|^{1/2+\alpha_k}\) in the range \(1\ll_k|R|\ll_k p^{1-\beta_k}\). Also \(|R\pm R|\gg|R|^{5/3}/(\log|R|)^{1/2}\) for \(|R|\ll p^{1/2}\).
- Murphy–Rudnev–Shkredov–Shteinikov (J. Théor. Nombres Bordeaux **31**, 2019): \(E^+(R)\ll|R|^{49/20}(\log|R|)^{1/5}\) for \(|R|\le\sqrt{p}\).

**What this gives for \(|\mu_s\cap Q|\).** These bound **intersections of subgroup translates** and **additive energy**, not literally \(|\mu_s\cap Q|\) for a proper GAP \(Q\) of rank \(r\) and volume \(K\). Transfer:
- Rank-1 GAP = AP of length \(K\): nontrivial bounds exist via character sums / Stepanov (classical; see also Bourgain–Garaev–Konyagin–Shparlinski interval–subgroup technology, J. Anal. Math. **124** (2014) 117–143 / arXiv:1210.6429), but the clean published form is typically \(|R\cap I|\ll|R|^\theta K^\eta\) or energy-implied, **not** a packaged \(\mathrm{poly}(r)\,K^{o(1)}\) at \(s\sim\sqrt{p}\).
- Higher-rank GAP: reduce to counting solutions of a linear form on a box landing in \(\mu_s\); **no** standard theorem states \(|\mu_s\cap Q|\le\mathrm{poly}(r)\,K^{o(1)}\) uniformly for proper GAPs at \(s\sim\sqrt{p}\).

**Dissociation heuristic.** Near-annealed \(E^+(\mu_s)\) at \(s\sim\sqrt{p}\) forbids a large subset of \(\mu_s\) from sitting in a short GAP (else energy blows up). So large condensates are rare — but this is an energy implication, not a counting theorem for supports.

**Verdict.** **partial / structural dissociation** — best engine for “few roots of unity in short APs/shifts”; does **not** by itself yield \(\#\{\text{bad }T\}\le\mathrm{poly}(s)\).

---

### 2. Chang / Freiman structure in \(\mathbb F_p\) — wrong direction for condensate count

**Cites.**
- Mei-Chu Chang, *A polynomial bound in Freiman’s theorem*, Duke Math. J. **113** (2002) 399–419 — improved Freiman dimension/volume dependence.
- Green–Ruzsa Freiman theorem in abelian groups (coset progressions).
- Mei-Chu Chang, *Arithmetic progressions in multiplicative groups of finite fields*, arXiv:1608.05449: for **large** \(G\subset\mathbb F_p^\times\) (\(|G|>p^{1-\kappa(r)}\)), dense subsets of \(G\) contain \(r\)-term APs (Szemerédi–Green–Tao). **Opposite direction:** APs *inside* large subgroups, not “how few subgroup elements lie in a short GAP.”

**Verdict.** **not applicable** to counting \(\mu_s\cap Q\) for *small* \(Q\); Freiman classifies small-doubling sets as GAP-like (used inside inverse LO), not the intersection bound.

---

### 3. Corvaja–Zannier / Bombieri–Zannier — char-0 unlikely intersections

**Cites.** Bombieri–Masser–Zannier (IMRN 1999; Trans. AMS 2006); Corvaja–Zannier GCD / torsion-intersection papers. Finiteness of curve ∩ torsion cosets in \(\mathbb G_m^n\) over char 0.

**Hypotheses.** Characteristic zero / number fields; algebraic curves vs algebraic subgroups.

**For \(\mathbb F_p\), \(s\sim\sqrt{p}\).** **not applicable** as a quantitative \(|\mu_s\cap Q|\) bound. Philosophy (“multiplicative torsion is additively sparse”) aligns with Piece A but transfers no exponent.

**Verdict.** **not applicable.**

---

### 4. Inverse LO + counting variants — structural / wrong alphabet

**Structural (single vector).**
- Tao–Vu, Ann. of Math. **169** (2009); Nguyen–Vu, Adv. Math. **226** (2011): \(\rho\ge n^{-C}\Rightarrow\) most coeffs in proper symmetric GAP of rank \(O_{C,\varepsilon}(1)\) and volume \(O(1/(\rho n^{r/2}))\).
- Nguyen–Wood, Invent. Math. **228** (2022) **Thm 7.3**: same over \(\mathbb Z/p\mathbb Z\) for \(\alpha_n\)-balanced iid steps, \(p\gg n^C\).

**Counting (many vectors), unrestricted alphabet.**
- Ferber–Jain–Luh–Samotij, JLMS **103** (2021); arXiv:1904.10425 **Thm 1.7**: bounds the number of \(\boldsymbol a\in\mathbb F_p^n\) with hereditarily large \(R_k^\alpha\) (hence large \(\rho_{\mathbb F_p}\)), effective down to \(\rho\sim\exp(-c\sqrt{n\log n})\). Counts vectors in the **full** \(\mathbb F_p^n\), not subsets of a fixed multiplicative subgroup.

**Effective inverse-LO for coefficients in a fixed set \(\mu_s\)?** **[NOT FOUND]** — no theorem enumerating \(\{T\subseteq\mu_s:\rho(T)\gg\mathrm{poly}/p\}\) or giving \(\#\le\mathrm{poly}(s)\).

**Does combining 1+4 close Piece A?** Sketch only: inverse LO \(\Rightarrow\) bad \(T\) mostly in some \(Q\); dissociation \(\Rightarrow|Q\cap\mu_s|\) small \(\Rightarrow\binom{|Q\cap\mu_s|}{|T|}\) tiny; need also to count admissible \(Q\). Gaps: (i) no published \(|\mu_s\cap Q|\) for general GAP at \(s\sim\sqrt{p}\); (ii) annealed threshold \(\rho\sim\mathrm{poly}/p=n^{-2+o(1)}\) sits at the edge of \(n^{-C}\) inverse-LO range, so volume of \(Q\) need not be tiny; (iii) no written poly-count. **Not a theorem.**

**Verdict.** **structural-only** (inverse LO); Ferber–Jain counting is **partial / wrong alphabet** for \(\mu_s\)-supports. Target poly-count of condensates: **[NOT FOUND]**.

---

### 5. Multidimensional / vector Littlewood–Offord — wrong ambient for annealed \(1/p^2\)

**Cites.**
- G. Halász, *Estimates for the concentration function…*, Period. Math. Hungar. **8** (1977); multidimensional form (also Tao–Vu book / survey): if \(a_1,\ldots,a_n\in\mathbb R^d\) robustly span \(\mathbb R^d\) (no hyperplane contains \(\ge n/2\) of them), then
  \[
  \max_x\Pr\Bigl(\textstyle\sum\varepsilon_j a_j=x\Bigr)\le C_d\,n^{-d/2}.
  \]
  For \(d=2\): \(O(n^{-1})\).
- Frankl–Füredi, *Solution of the Littlewood–Offord problem in high dimensions*, Ann. of Math. **128** (1988) 259–270; Tao–Vu, arXiv:1002.5028 — small-ball versions in \(\mathbb R^d\), Erdős-scale \(n^{-1/2}\) for point masses after projection.
- Geometric/o-minimal LO (Fox–Kwan–Sauermann type, arXiv:2106.04894): still \(\mathbb R^d\), \(n^{-1/2+o(1)}\) onto definable sets.

**Exponent for two linear forms over \(\mathbb R\).** Product of two independent 1D Erdős bounds would be \(n^{-1}\); Halász \(d=2\) matches \(O(n^{-1})\) under nondegeneracy. At \(n=\Theta(\sqrt{p})\): \(n^{-1}=p^{-1/2}\).

**Annealed joint over \(\mathbb F_p^2\).** Target \(\rho_{\mathrm{joint}}\le\mathrm{poly}/p^2\) (count \(\le\mathrm{poly}\cdot 2^n/p^2\)). Gap vs Halász \(d=2\): factor \(p^{2}/n=p^{3/2}\) — **wrong scale**, same disease as 1D Erdős vs \(1/p\).

**\(\mathbb F_p^2\)-valued Halász / vector LO for a pair of additive forms in the same \(\pm\) variables.** **[NOT FOUND]** as a published inequality reaching \(1/p^2+\)structure.

**Fourier identity (exact).** For \(a_j=r_j\), \(b_j=r_j^2\),
\[
\Pr\bigl((L_1,L_2)=(z_1,z_2)\bigr)=\frac1{p^2}\sum_{\xi,\eta}e_p(-\xi z_1-\eta z_2)\prod_j\cos\Bigl(\frac{2\pi(\xi r_j+\eta r_j^2)}{p}\Bigr).
\]
Decorrelation = controlling the \((\xi,\eta)\neq(0,0)\) product. No packaged theorem does this for \(r_j\in\mu_s\).

**Verdict.** **partial / probability-only / wrong scale** for the joint annealed product; **not applicable** as an \(\mathbb F_p^2\) annealed closer.

---

### 6. Correlated forms on the fold / parabola — incidence philosophy only

**Object.** Joint law of \((\sum\varepsilon_j r_j,\,\sum\varepsilon_j r_j^2)\) — coefficients are points \((r_j,r_j^2)\) on the parabola, or second form living on \(\mu_{s/2}\) via \(r\mapsto r^2\).

**Related published technology (wrong shape).**
- Curve energy / Vinogradov over \(\mathbb F_p\) (Mudgal–Mansfield, sweep #8): moments of \((p_1,p_2)\) on ordered tuples from a set — **not** Rademacher anticoncentration.
- Incidence / Szemerédi–Trotter over finite fields; Kloosterman / parabola sums — control exponential sums, not \(\max_{z_1,z_2}\#\{\varepsilon: L_1=z_1,L_2=z_2\}\).

**Dedicated joint LO on the graph of the fold.** **[NOT FOUND].**

**Verdict.** **not applicable** as published; incidence/parabola tools are adjacent but do not close joint sign+fold fibers.

---

### 7. Bilinear / quadratic LO obstruction check (Costello; Kwan–Sauermann)

**Cites.** Costello, *Bilinear and quadratic variants…*, Israel J. Math. **194** (2013); Kwan–Sauermann, Compositio Math. **161** (2025) — \(\mathbb R\)-bilinear \(x^TAy\) / quadratic \(Q(\xi)\), degeneracy = low algebraic rank.

**Vs our need.** Two **additive** characters on a multiplicative subgroup and its square, shared Rademacher variables — not a bilinear form in two independent sign vectors, not a quadratic polynomial in the \(\varepsilon_j\) alone (note \(\sum\varepsilon_j r_j^2\) is still **linear** in \(\varepsilon\)).

**Confirmation.** No \(\mathbb F_p\) result in this lineage handles \((\sum\varepsilon_j r_j,\sum\varepsilon_j r_j^2)\) or sign+fold profile forms. Genuinely **absent**.

**Verdict.** **not applicable** — confirms Piece B gap is real, not a misreading of bilinear LO.

---

## Target checklist

| Need | Status | Verdict tag |
|---|---|---|
| \(|\mu_s\cap Q|\) for proper GAP rank \(r\), size \(K\), at \(s\sim\sqrt{p}\) | Partial via shifts/energy/intervals; no clean \(\mathrm{poly}(r)K^{o(1)}\) theorem | **partial** |
| \(\#\{T\subseteq\mu_s:\rho(T)\gg\mathrm{poly}/p\}\le\mathrm{poly}(s)\) | **[NOT FOUND]** | — |
| Those \(T\) = coset/GAP-structured | Inverse LO: **structural-only**; coincide heuristically | **structural-only** |
| Joint \(\rho\le\mathrm{poly}/p^2\) for \((L_1,L_2)\) | **[NOT FOUND]** | — |
| Halász \(d=2\) over \(\mathbb R\) | \(O(n^{-1})\), short of \(1/p^2\) by \(p^{3/2}\) | **partial / wrong scale** |
| Bilinear LO closes fold pair | No | **not applicable** |

---

## Explicit [NOT FOUND]

**(i)** A theorem giving \(|\mu_s\cap Q|\le\mathrm{poly}(r)\,K^{o(1)}\) (or any bound strong enough to force poly-many condensates) for every proper GAP/Bohr set \(Q\subset\mathbb F_p\) of rank \(r\) and volume \(K\), in the regime \(|\mu_s|\approx\sqrt{p}\).

**(ii)** A polynomial upper bound
\[
\#\{T\subseteq\mu_s:\rho(T)\gg\mathrm{poly}(|T|)/p\}\le\mathrm{poly}(s)
\]
(or even \(\mathrm{poly}(s)\cdot s^{o(|T|)}\) with usable union-bound consequences) — whether via inverse LO + intersection or via restricted-alphabet counting.

**(iii)** Joint / bilinear anticoncentration over \(\mathbb F_p\) for the sign form and the folded form (shared \(\pm\) variables; second coordinate on \(\mu_{s/2}\) or on the parabola \((r,r^2)\)), reaching the product of annealed marginals \(\mathrm{poly}\cdot 2^{|T|}/p^2\) (or \(2^{|T|}/p\) times an annealed \(L_2\) fiber).

**Also absent (supporting gaps):** effective Nguyen–Vu/Nguyen–Wood enumeration for coefficients restricted to a fixed multiplicative subgroup; Halász-type inequality in \(\mathbb F_p^d\) with main term \(1/p^d\).

---

## Bottom line

| Piece | Best published input | Closes target? |
|---|---|---|
| **A** (count condensates) | Shkredov–Vyugin / HBK / MRSS dissociation + inverse LO structure + Ferber–Jain unrestricted counting | **No** — **structural-only** + dissociation **partial**; poly-count **[NOT FOUND]** |
| **B** (joint sign+fold) | Halász \(d=2\) over \(\mathbb R\) (\(n^{-1}\)); Fourier product identity | **No** — wrong scale; \(\mathbb F_p\) joint on fold **[NOT FOUND]** |

**One-line program verdict.** Piece A is a **countability gap** (structure known, enumeration of \(\mu_s\)-supports missing); Piece B is a **genuine absence** of joint \(\mathbb F_p\) anticoncentration for the fold pair — bilinear LO does not fill it.
