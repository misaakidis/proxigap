# Lit sweep #17: two-condition Stepanov / subgroup intersections

*2026-07-19. Object from `two_condition_stepanov.md`.*

**Object.** \(p\) prime, \(\mu_s\subset\mathbb F_p^\times\) of order \(s\sim\sqrt p\). For fixed degree-2
rational \(F_1,F_2\) (explicit: \(F_i\) with common denom \(2+2m+2m^2\), no multiplicative
relation),
\[
N=\#\{m\in\mathbb F_p:F_1(m)\in\mu_s\text{ and }F_2(m)\in\mu_s\}.
\]
Measured: \(N\) at \(\log p\) scale. Naive Stepanov with frequencies \((m,F_1^s,F_2^s)\)
plateaus at \(s^{2/3}\) independent of #conditions. Line slice \(F_i\) linear = classical
\(\#(\mu_s\cap(\mu_s+c))\). Pencil second moments of \(N(z)\) controlled.

Search: arXiv, MathNet, Shkredov/Shparlinski/Konyagin/Garaev/Cochrane pages. Classical + recent.

---

## Strand 1 — Line case: state of the art for \(N_c=\#\{x\in\mu_s:x+c\in\mu_s\}\)

### 1.1 Garcia–Voloch (1988)

**Cite.** A. Garcia, J. F. Voloch, *Fermat curves over finite fields*, J. Number Theory
**30** (1988) 345–356. (As quoted throughout the Stepanov literature.)

**Quote (as in Vyugin–Shkredov / arXiv:1302.3839).** For multiplicative
\(G\subseteq\mathbb F_p^*\) with \(|G|<(p-1)/((p-1)^{1/4}+1)\) and any \(\mu\in\mathbb F_p^*\),
\[
|G\cap(G+\mu)|\leqslant 4|G|^{2/3}.
\]

**Transfer.** Exact \(s^{2/3}\) shape for the line slice at \(s\lesssim p^{3/4}\). Covers
\(s\sim\sqrt p\).

### 1.2 Heath-Brown–Konyagin (2000)

**Cite.** D. R. Heath-Brown, S. V. Konyagin, *New bounds for Gauss sums derived from
\(k\)th powers, and for Heilbronn’s exponential sum*, Q. J. Math. **51** (2000) 221–235.  
https://doi.org/10.1093/qjmath/51.2.221

**Quote (role).** Re-prove / generalize Garcia–Voloch via Stepanov; obtain
\(|R\cap(R+\mu)|\ll|R|^{2/3}\) in the Stepanov range, and the multi-value refinement used
for Heilbronn (Strand 4). Also: \(E(R)\ll|R|^{5/2}\) for \(|R|\le p^{2/3}\) (sharp at the
upper end).

**Transfer.** Canonical citation for “HBK \(s^{2/3}\)”. Machinery: Stepanov auxiliary
polynomial vanishing on \(\{x:x^s=1,(x+c)^s=1\}\).

### 1.3 Vyugin–Shkredov (2012) — multi-shift + sumset

**Cite.** I. V. Vyugin, I. D. Shkredov, *On additive shifts of multiplicative subgroups*,
Sb. Math. **203** (2012) 844–863.  
https://arxiv.org/abs/1102.1172 · https://www.mathnet.ru/eng/sm7857

**Quote (Cor. 1.2, single / multi).** For distinct nonzero \(\mu_1,\ldots,\mu_k\) and
\(32k\,2^{20k\log(k+1)}\le|R|\), \(p\ge 4k|R|(|R|^{1/(2k+1)}+1)\),
\[
\bigl|R\cap(R+\mu_1)\cap\cdots\cap(R+\mu_k)\bigr|
\le 4(k+1)\bigl(|R|^{1/(2k+1)}+1\bigr)^{k+1}.
\]
In particular \(k=1\) recovers \(\ll|R|^{2/3}\). Also (Thm 5.5): for \(|R|\ll p^{1/2}\),
\[
|R\pm R|\gg\frac{|R|^{5/3}}{\log^{1/2}|R|}.
\]

**Transfer.** Sumset improvement uses energy / combinatorial ideas on top of Stepanov;
**pointwise** single-shift bound remains \(2/3\).

### 1.4 Murphy–Rudnev–Shkredov–Shteinikov (2019)

**Cite.** B. Murphy, M. Rudnev, I. Shkredov, Y. Shteinikov, *On the few products, many
sums problem*, J. Théor. Nombres Bordeaux **31** (2019) 573–602.  
https://arxiv.org/abs/1712.00410

**Quote (Cor. 6.1 / energy at \(s\le\sqrt p\)).** For multiplicative \(\Gamma\subseteq\mathbb F_p^\times\),
\(|\Gamma|\le\sqrt p\),
\[
\mathsf{E}(\Gamma)\ll|\Gamma|^{49/20}\log^{1/5}|\Gamma|,\qquad
\mathcal T_3(\Gamma)\ll|\Gamma|^4\log|\Gamma|.
\]
(Improves classical \(\mathsf{E}\ll|\Gamma|^{5/2}\) of HBK in the small-subgroup range.)

**Quote (asymmetric / tightness remark, related Shkredov notes).** “If \(\Gamma\subseteq\mathbb F_p\)
is a multiplicative subgroup with \(|\Gamma|<p^{1/2}\), then for any \(x\neq0\) one has
\(|\Gamma\cap(\Gamma+x)|\ll|\Gamma|^{2/3}\) and **this bound is tight in some regimes**.”

**Transfer.** Best energy at \(s\sim\sqrt p\). Yields better **average** control of \(N_c\)
(via \(\sum_c N_c(N_c-1)\asymp E\)) and sumsets, **not** a uniform pointwise exponent
\(<2/3\) for every \(c\).

### Strand 1 verdict on “below \(2/3\) for all \(c\)”

**No.** At \(s\sim\sqrt p\), the uniform pointwise bound remains
\[
N_c\ll s^{2/3}
\]
(Garcia–Voloch / HBK / Vyugin–Shkredov \(k=1\)). Improvements below \(2/3\) are for
**energies, sumsets, and averages**, or for **many** simultaneous shifts (Strand 2).
Machinery of improvements: additive energy, eigenvalues / operator method (Shkredov),
incidences (MRSS).

### Strand 1 [NOT FOUND]

- Uniform bound \(N_c\ll s^{2/3-\delta}\) for some \(\delta>0\), all \(c\neq0\), at
  \(s\sim\sqrt p\): **[NOT FOUND]** (and literature marks \(2/3\) as tight in regimes).

---

## Strand 2 — Multi-condition / several additive shifts

### 2.1 Vyugin–Shkredov (2012) — \(k\) shifts improve the exponent

**Cite.** Same as §1.3, https://arxiv.org/abs/1102.1172

**Quote.** Cor. 1.2 above. Asymptotically:
\[
\bigl|R\cap(R+\mu_1)\cap\cdots\cap(R+\mu_k)\bigr|
\ll_k |R|^{1/2+\alpha_k}
\quad\text{for }1\ll_k|R|\ll_k p^{1-\beta_k},
\]
with \(\alpha_k,\beta_k\to0\) as \(k\to\infty\). Explicit for small \(k\):
- \(k=1\): \(\ll|R|^{2/3}\)
- \(k=2\): \(\ll|R|^{3/5}\)
- \(k=3\): \(\ll|R|^{4/7}\), …

**Also (Thm 1.1 — on average over scaled shifts).** For \(R\)-invariant \(Q\),
\[
\sum_{\lambda\in Q}
\bigl|R\cap(R+\lambda\mu_1)\cap\cdots\cap(R+\lambda\mu_k)\bigr|
\le 4(k+1)\bigl(|Q|^{1/(2k+1)}+1\bigr)^{k+1}|R|.
\]

### 2.2 Vyugin–Solodkova–Shkredov (2016)

**Cite.** I. V. Vyugin, E. V. Solodkova, I. D. Shkredov, *Intersections of shifts of
multiplicative subgroups*, Math. Notes **100** (2016) 185–195.  
https://doi.org/10.1134/s0001434616070154 · arXiv:1302.3839

**Quote (arXiv:1302.3839).** For (possibly different) subgroups \(G_0,\ldots,G_k\),
\[
|G_0\cap(G_1+\mu_1)\cap\cdots\cap(G_k+\mu_k)|
\le 4k(k+2)\,(|G_0|\cdots|G_k|)^{1/(2k+1)}.
\]

**Transfer.** A **third** line-membership **does** improve the Stepanov exponent
(\(2/3\to 3/5\)). Bounds are **per-shift** (Cor. 1.2) and **averaged** over invariant
families of shifts (Thm 1.1). This is **not** a contradiction of the user’s frequency
ledger: the line-case Stepanov construction is different from the
\((m,F_1^s,F_2^s)\)-frequency construction for quadratic rationals, where each frequency
costs degree \(\sim s\) and the optimum sticks at \(2/3\).

### 2.3 Bourgain–Glibichuk–Konyagin

**Cite.** J. Bourgain, A. A. Glibichuk, S. V. Konyagin, *Estimates for the number of sums
and products…*, (additive structure / exp sums over subgroups). Used as background for
large-subgroup distribution, not for beating \(2/3\) pointwise on small subgroups.

### Strand 2 [NOT FOUND]

- Bound below \(s^{2/3}\) for \(\#\{m:F_1(m),F_2(m)\in\mu_s\}\) with **quadratic rational**
  \(F_i\) (as opposed to additive shifts of \(\mu_s\)): **[NOT FOUND]**.
- Proof that a third rational membership \(F_3(m)\in\mu_s\) improves the exponent in the
  **frequency-Stepanov** ledger for degree-2 \(F_i\): **[NOT FOUND]** (and the ledger
  predicts it does **not**).

---

## Strand 3 — Simultaneous power residues, large \(d\)

### 3.1 Weil / character-sum expression (classical)

**Cite.** Weil bound as in Schmidt / Ireland–Rosen / standard FF texts; cf.
https://www.math.toronto.edu/swastik/courses/rutgers/finitefields-F19/polycharsum.pdf

**Quote (Weil).** For nontrivial multiplicative \(\chi\) of order \(m\) and \(f\) not of the
form \(c\,g^{m}\),
\[
\Bigl|\sum_{x\in\mathbb F_q}\chi(f(x))\Bigr|\le (r-1)\sqrt q
\]
(\(r=\#\) distinct roots). **Independent of the order \(m\)** — depends on geometry of \(f\).

**Completion for two \(d\)-th power conditions.** With \(s=(p-1)/d\),
\[
N=\frac1{d^2}\sum_{\chi^d=\psi^d=1}\sum_m\chi(F_1(m))\psi(F_2(m))
=\frac p{d^2}+O\bigl(d^2\sqrt p\bigr)
\]
if each nontrivial mixed sum is \(O(\sqrt p)\) (fixed-degree \(F_i\), nondegenerate).

**Transfer at \(d\sim\sqrt p\) (\(s\sim\sqrt p\)).** Main term \(p/d^2\sim 1\); error
\(O(d^2\sqrt p)=O(p^{3/2})\) — **worse than trivial** \(N\le p\). Character completion
is the right tool for **fixed / small** \(d\), not for our large-\(d\) regime.

### 3.2 Hooley / Norton — consecutive power residues (classical)

**Cite.** C. Hooley, *On character sums and power residues*, Trans. AMS **161** (1971);
K. K. Norton, consecutive residue literature.

**Transfer.** Intervals in \(\mathbb Z\), fixed or slowly growing power index — not
\(\mathbb F_p\) with \(d\sim\sqrt p\) and polynomial arguments.

### 3.3 Cochrane–Pinner / Mordell-type large-degree exp sums

**Cite.** T. Cochrane, C. Pinner, *An improved Mordell type bound…*, Proc. AMS **133**
(2005); T. D. Wooley, *Simultaneous congruences, II: Mordell revised*, J. Aust. Math.
Soc. **88** (2010).  
https://doi.org/10.1017/s1446788710000121

**Transfer.** Mean-value / Mordell bounds when **polynomial degree** is large vs \(p\).
Related spirit (large parameters kill Weil), different object from large **character order**
with fixed-degree rationals.

### Strand 3 [NOT FOUND]

- Error term for \(\#\{m:f(m),g(m)\text{ both }d\text{-th power residues}\}\) that beats
  trivial completion when \(d\sim\sqrt p\) and \(\deg f,\deg g=O(1)\), other than
  Stepanov-type \(s^{2/3}\) after rewriting as subgroup membership: **[NOT FOUND]**.
- Result where the character-sum error is \(o(\sqrt p)\) **uniformly in large \(d\)**
  for two fixed polynomials: **[NOT FOUND]** (Weil already gives \(O(\sqrt p)\) per
  character; the \(d^2\) factor kills the sum).

---

## Strand 4 — Stepanov on average / over families

### 4.1 Heath-Brown–Konyagin — multi-value Stepanov (Heilbronn)

**Cite.** Same HBK Q. J. Math. **51** (2000).  
Also: D. R. Heath-Brown, *An estimate for Heilbronn’s exponential sum*, in Analytic
Number Theory vol. 2, Progr. Math. **139**, Birkhäuser, 1996.

**Quote (HBK introduction, as summarized in secondary sources / Oxford notes).**  
“In the present paper we improve the application of Stepanov’s method to bound the
number of solutions of [the congruence \(f(X)\equiv n\)] for **several different values of
\(n\) simultaneously**.” This yields \(\sum_r N_r^2\ll p^{7/2}\) type bounds and
\(|H_p(a)|\ll p^{7/8}\).

**Quote (Mit’kin precursor).** D. A. Mit’kin, *An estimate for the number of roots of
some comparisons by the Stepanov method*, Math. Notes **51** (1992) 565–570 —
single-value \(N_r=O(p^{2/3})\); HBK upgrades to a **family** of \(r\).

**Transfer.** **Exact shape needed:** one auxiliary polynomial arranged to vanish on many
fibers at once, producing \(\#\{r:N_r>T\}\) / moment bounds rather than a uniform
per-fiber \(T\). Closest published precedent for “Stepanov over a parametric family.”

### 4.2 Shkredov — Heilbronn improvements via energy

**Cite.** I. D. Shkredov, *On Heilbronn’s exponential sum*, Q. J. Math. (and
arXiv:1302.3839 §5–6). Combines Stepanov energy of a \(p^2\)-subgroup with spectral
methods.

**Transfer.** Family / energy hybrid, still Heilbronn — not pencil of conics.

### 4.3 Guth–Katz / polynomial method for multiplicative subgroups

**Transfer.** Incidence geometry over \(\mathbb R\); FF analogues exist (MRSS uses
point-plane) but **[NOT FOUND]** as a packaged “Stepanov-on-incidence-variety for
\(\#\{z:N(z)>T\}\) over a conic pencil.”

### Strand 4 [NOT FOUND]

- Published Stepanov (or poly-method) bound for
  \(\#\{z\in\text{pencil}:N(z)>T\}\) with \(N(z)=\#\{m:F_1^{(z)}(m),F_2^{(z)}(m)\in\mu_s\}\):
  **[NOT FOUND]**.
- Explicit theorem “HBK multi-value Stepanov for rational membership in \(\mu_s\) over a
  2-parameter family”: **[NOT FOUND]** (method exists; application does not).

---

## Strand 5 — Extreme values / Poisson / constructions

### 5.1 Tightness constructions (near \(s^{2/3}\))

**Cite.** Shkredov, *Some remarks on the asymmetric sum-product phenomenon*,
arXiv:1705.09703, Rem. 21 / §4: \(2/3\) “tight in some regimes”; for \(\Gamma\)-invariant
\(Q\) with \(|\Gamma|<\sqrt p\),
\[
|Q\cap(1-Q)|\gg\frac{|\Gamma|^{2/3}}{\log|\Gamma|}.
\]

**Transfer.** Shows Stepanov \(2/3\) is essentially sharp for **some** structured
intersections — **not** a construction of \(N_c\gg(\log p)^{C}\) at \(s\sim\sqrt p\) for a
**generic** shift \(c\) (expected size \(\sim s^2/p\sim 1\)). Does **not** refute a
\(\mathrm{polylog}\,p\) conjecture for typical / pencil fibers; **does** warn that worst-case
line shifts can be as large as \(s^{2/3}/\mathrm{polylog}\).

### 5.2 Random / Poisson model (heuristic, not theorem)

At \(s\sim\sqrt p\), \(\mathbb E[N_c]\sim s^2/p\sim 1\). If \(N_c\) were roughly independent
Poisson, \(\max_c N_c\sim\log p/\log\log p\). Matches the user’s measured \(\log p\) scale
for pencil fibers. **No theorem.**

### Strand 5 [NOT FOUND]

- Proven extreme-value / \(\log/\log\log\) law for \(\max_c|\mu_s\cap(\mu_s+c)|\) at
  \(s\sim\sqrt p\): **[NOT FOUND]**.
- Construction of \(c\) with \(N_c\gg(\log p)^{C}\) (any fixed \(C\)) uniformly in the
  \(s\sim\sqrt p\) regime that would refute the corrected conic-gas conjecture for
  **pencil** fibers: **[NOT FOUND]** (structured \(s^{2/3}\) lower bounds exist, but for
  invariant-set intersections, not for the measured pencil).
- GRH-conditional polylog bound for \(N\): **[NOT FOUND]**.

---

## Five most actionable references

1. **Heath-Brown–Konyagin, Q. J. Math. 51 (2000)** — Stepanov \(s^{2/3}\) + **multi-value**
   Stepanov (Heilbronn) = Strand 4 template.  
2. **Vyugin–Shkredov, Sb. Math. 203 (2012) / arXiv:1102.1172** — multi-shift exponents
   \(2/3\to 3/5\to\cdots\to 1/2\); average over invariant \(Q\).  
3. **Murphy–Rudnev–Shkredov–Shteinikov, JTNB 2019 / arXiv:1712.00410** — best energy
   \(E(\mu_s)\ll s^{49/20}\mathrm{polylog}\) at \(s\le\sqrt p\).  
4. **Garcia–Voloch (1988)** — original \(4|G|^{2/3}\) intersection bound.  
5. **Vyugin–Solodkova–Shkredov, Math. Notes 2016 / arXiv:1302.3839** — intersections of
   **different** subgroups’ shifts; Heilbronn applications.

## Verdict: most promising route

**(b) Stepanov-on-average over the pencil** beats (a) and (c).

- **(a) Shkredov-energy → quadratic arguments.** Energy / multi-shift tools improve the
  **line** case (averages, \(k\ge2\) exponents). Transfer to degree-2 rational \(F_i\) is
  unexplored and does not automatically beat the frequency-Stepanov \(2/3\) wall for a
  single fiber; MRSS energy is already available as an **average** input, which the
  program already partially uses via pencil second moments.
- **(c) Large-\(d\) simultaneous power residues.** Character completion + Weil gives
  error \(O(d^2\sqrt p)\), useless at \(d\sim\sqrt p\). No substitute error that beats
  Stepanov in this regime.
- **(b) Stepanov-on-average.** HBK already ran Stepanov on **many fibers simultaneously**
  for Heilbronn. The pencil supplies exactly the missing structure: controlled second
  moments of \(N(z)\) and a 2-parameter incidence variety. Goal
  \(\#\{z:N(z)>T\}\ll(\text{main term})/T^2\) is the natural upgrade from per-fiber
  \(s^{2/3}\) toward measured \(\mathrm{polylog}\,p\) maxima.

## Expert contact per strand

| Strand | Contact |
|---|---|
| 1 Line case / HBK | **Sergei Konyagin**; **Ilya Shkredov**; classical: Heath-Brown |
| 2 Multi-shift intersections | **Ilya Shkredov** / **Il’ya Vyugin** |
| 3 Simultaneous power residues | **Todd Cochrane** (KSU); **Igor Shparlinski** (UNSW) |
| 4 Stepanov-on-average / Heilbronn | **Sergei Konyagin**; **Ilya Shkredov**; method: Heath-Brown |
| 5 Extremes / constructions | **Ilya Shkredov**; **Moubariz Garaev**; **Igor Shparlinski** |
