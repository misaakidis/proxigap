# Lit sweep #14: diagonal / lacunary / Jacobi faces of \(M_k\)

*2026-07-19 (audit pass same day). Object (no subgroup reformulation):*
\[
M_k=\#\bigl\{(x,y)\in(\mathbb F_p^\times)^{2k}:
\sum_{i\le k}x_i^{jd}=\sum_{i\le k}y_i^{jd}\text{ for }j=1..w\bigr\}.
\]
By orthogonality, for \(S(\xi)=\sum_{x\in\mathbb F_p^\times}\psi(\xi_1 x^d+\cdots+\xi_w x^{wd})\),
\[
\sum_{\xi\in\mathbb F_p^w}|S(\xi)|^{2k}=p^w\,M_k
\]
(so \(M_k\) **is** the coefficient-space \(2k\)-moment; the Proxigap \(\mu_s\)-restricted count is a different but parallel object).
Regime: \(d\approx\sqrt p\) so \(s=(p-1)/d\approx\sqrt p\); \(w,k\) up to \(\Theta(s)\).
Target: \(M_k\le\mathrm{poly}(s)\,(\mathrm{diagonal}+s^{2k}/p^w\cdot d^{2k})\) for \(k>w\).

Search: arXiv, AMS/journal pages, personal PDFs (Cochrane KSU, Wan UCI), MathOverflow keywords
(“systems of diagonal equations”, “Mordell exponential sum”, “Hodge-Stickelberger”,
“Hasse–Davenport product”), ePrint 2025–2026 FRI/STIR/WHIR. Explicitly **skipped**
subgroup-curve formulations (already in sweeps #7–#13).

**Audit status.** Corrections from re-check against PDFs/ar5iv are marked **[CORR]** below; new hits **[ADD]**. Verdicts that survived are unmarked.

---

## Strand 1 — Systems of diagonal equations over finite fields

### 1.1 Weil (1949) — Numbers of solutions of equations in finite fields

**Cite.** A. Weil, *Numbers of solutions of equations in finite fields*, Bull. Amer. Math. Soc. **55** (1949), 497–508.  
https://doi.org/10.1090/S0002-9904-1949-09245-8

**Content (classical).** For a diagonal hypersurface \(a_1 x_1^{d_1}+\cdots+a_n x_n^{d_n}=b\), the number of \(\mathbb F_q\)-points is expressed via Jacobi sums; the error is controlled by \(|J|\le q^{(n-2)/2}\) (Weil). Specializes to Fermat hypersurfaces when all degrees equal.

**Transfer.** Exact **per-equation** (or per-hypersurface) counts via Jacobi sums. Does **not** treat simultaneous systems with degrees in AP \(\{d,2d,\ldots,wd\}\), nor mean values over the coefficient/target space \(M_k\). Degrees and number of variables are fixed relative to \(q\) in the classical applications. **Infrastructure only** (Jacobi evaluation toolkit). **Found via.** Standard citation trail from Cao–Sun / Baoulina.

### 1.2 Cao–Sun — Factorization formulae for diagonal zeros

**Cite.** Wei Cao, Qi Sun, *Factorization formulae on counting zeros of diagonal equations over finite fields*, Proc. Amer. Math. Soc. **135** (2007), 1283–1291.  
https://doi.org/10.1090/S0002-9939-06-08622-9

**Quote (abstract / setup).** For \(N=\#\{(u_1,\ldots,u_n):a_1 u_1^{d_1}+\cdots+a_n u_n^{d_n}=0\}\) with \(d_i\mid(q-1)\), “based on a partition of \(\{d_1,\ldots,d_n\}\), we obtain the factorizations of \(I\), \(L\) and \(N\)”.

**Transfer.** Exact formulae / factorizations for **one** diagonal equation; partition of exponents helps when several \(d_i\) share factors. No AP-system \(\sum x_i^{jd}\) for \(j=1..w\); no moment over targets. **VACUOUS** for \(M_k\) with \(w,k=\Theta(s)\). **Found via.** “systems of diagonal equations finite fields Jacobi”.

### 1.3 Baoulina — Explicit diagonal counts via Gauss/Jacobi

**Cite.** Ioulia N. Baoulina, *On a class of diagonal equations over finite fields*, Finite Fields Appl. **40** (2016), 201–213.  
https://doi.org/10.1016/j.ffa.2016.04.005  
Also: *On the number of solutions to certain diagonal equations…*, Int. J. Number Theory **6** (2010), 1–14. https://doi.org/10.1142/S1793042110002776

**Quote (2016 abstract).** “Using properties of Gauss and Jacobi sums, we derive explicit formulas for the number of solutions to a diagonal equation of the form \(x_1^{2m}+\cdots+x_n^{2m}=0\) … in terms of parameters occurring in quadratic partitions of some powers of \(p\).”

**Transfer.** Closed forms for **special** equal-exponent families (even powers, cubic with congruence conditions on \(p\)). Not AP multi-degree systems; not coefficient-space moments. **VACUOUS** for the target. **Found via.** same search; author trail Qi Sun / Wolfmann.

### 1.4 Pérez–Privitelli — Simultaneous diagonal systems (geometric estimates)

**Cite.** Mariana Pérez, Melina Privitelli, *On the number of simultaneous solutions of certain diagonal equations over finite fields*, arXiv:2010.02410.  
https://ar5iv.labs.arxiv.org/html/2010.02410  
**[CORR]** First pass attributed to “M. Pérez” alone.

**Quote (Spackman citation in intro).** Under nonsingularity of the coefficient matrix, Spackman obtains \(N=q^{t-n}+\mathcal O(q^{(t-1)/2})\) with implied constant depending on \(d_1,\ldots,d_t,n,t\) (not explicit). Pérez–Privitelli give geometric estimates for systems (1.1) and variants (Markoff–Hurwitz, Dickson, deformed).

**Transfer.** Fixed \(n=\#\)equations, fixed degree tuple; \(t=\#\)variables large. **Not** the AP moment-curve system, **not** a mean over targets/coefficients. **Near-miss structurally; VACUOUS quantitatively.**

### 1.5 Classical Davenport–Lewis / Spackman / Knapp

**Cite.** H. Davenport, D. J. Lewis (additive equations / simultaneous congruences, 1960s–70s).  
K. Spackman, *Simultaneous solutions to diagonal equations over finite fields*, J. Number Theory **11** (1979), 324–336.  
**[CORR]** Michael P. Knapp’s series (*Systems of diagonal equations over \(p\)-adic fields*, JLMS 2001; *On systems of diagonal forms*, Austral. Math. Soc. 2007, etc.) is **\(p\)-adic / Artin-conjecture**, not finite-field Jacobi counting — excluded as wrong face (user brief named Knapp; recorded as misspecified).  
W. M. Schmidt, *Equations over finite fields: an elementary approach* (LNM) — elementary estimates, not AP moments.

**Transfer.** Existence when #variables ≫ degrees; Spackman elementary character-sum estimate for fixed systems. No annealed \(M_k\). **Structural ancestor only.**

### Strand 1 verdict

**[NOT FOUND]** any theorem giving \(M_k\) (mean value over the \(w\)-dimensional target/coefficient space) for the AP-degree system \(\sum_i x_i^{jd}=\sum_i y_i^{jd}\) (\(j=1..w\)) in the regime \(d\sim\sqrt p\), \(w,k=\Theta(s)\).  
The Jacobi literature is rich for **single** diagonal equations with special exponents; the simultaneous literature is geometric/asymptotic for **fixed** degree tuples and many variables. Closest combinatorial hit is Cochrane–Pinner Example 3.1 (Strand 2), which treats AP exponents but only as an upper-bound illustration for Mordell’s \(M\).

---

## Strand 2 — Fewnomial / sparse exponential sums and coefficient moments

### 2.1 Cochrane–Pinner — Improved Mordell; \(M\) is exactly our solution count

**Cite.** Todd Cochrane, Christopher Pinner, *An improved Mordell type bound for exponential sums*, Proc. Amer. Math. Soc. **133** (2005), 313–320.  
PDF: https://www.math.ksu.edu/~cochrane/research/mordell.pdf  
Companion: Cochrane–Coffelt–Pinner, *A further refinement of Mordell’s bound…*, Acta Arith. **116** (2005), 35–41. https://doi.org/10.4064/aa116-1-4  
Fewnomial with \(\gcd(k_i,p-1)\): *Bounds on fewnomial exponential sums over \(\mathbb Z/p\)*, Math. Proc. Camb. Phil. Soc. **149** (2010), 241–262. https://doi.org/10.1017/S0305004110000319

**Quoted definitions / theorems.**
\[
M=\#\bigl\{(x_1,\ldots,x_r,y_1,\ldots,y_r)\in(\mathbb Z_p^*)^{2r}:
\sum_i x_i^{k_j}=\sum_i y_i^{k_j},\; j=1,\ldots,r\bigr\}.
\]
**Theorem 1.2.** \(|S(\chi,f)|<(p-1)^{1-2/r}\,p^{1/(2r)}\,M^{1/r^2}\).  
**Lemma 3.1.** \(M\le (4e/r^2)\binom{2r}{r}(\ell_1\cdots\ell_r)(p-1)^r\) (Bézout / Wooley).  
**Lemma 3.2 (\(r=2\)).** \(M<k_1 k_2(p-1)^2\) (positive exponents).  
**Example 3.1 (AP exponents — critical).** “Let \(k\mid(p-1)\) … and suppose that \(k_i=k\cdot i\), \(1\le i\le r\) and \(p>r\). Then … by the Newton–Girard identities … \(M\sim k_1 k_2\cdots k_r\, p^r\) as \(p\to\infty\).”

**Transfer.** **[CORR]** wording on “not annealed”.
- By orthogonality, \(M\) **is** the coefficient-space \(2r\)-moment \(\sum_a|S(a)|^{2r}/p^r\). Cochrane–Pinner bound it by **Bézout**, then feed into Hölder for a **pointwise** \(|S|\) bound. So they do control the annealed \(2r\)-moment — but only at the combinatorial/diagonal size, with \(r=\#\)monomials \(=\#\)equations.
- \(M\) with \(r=w\) and \(k_j=jd\) is **exactly** our full-field \(M_w\) (not \(\mu_s\)). Example 3.1: AP degrees saturate \(M\sim(\prod k_i)p^r\), so for \(k=w\) the diagonal dominates the random \(p^w\) term by \(\asymp d^w w!\).
- For \(k>w\) they do **not** study the larger moment. Regime \(r=\Theta(\sqrt p)\): Bézout is catastrophic. **Partial for \(k=w\) fixed; VACUOUS for \(w,k=\Theta(s)\).**

**Found via.** “Cochrane Pinner Mordell exponential sums”.

### 2.2 Bourgain — Mordell’s estimate revisited (sum-product)

**Cite.** J. Bourgain, *Mordell’s exponential sum estimate revisited*, J. Amer. Math. Soc. **18** (2005), 477–499.  
https://doi.org/10.1090/S0894-0347-05-00476-5

**Quoted Theorem 1.** Given \(r\in\mathbb Z_+\) and \(\varepsilon>0\), there is \(\delta=\delta(r,\varepsilon)>0\) such that if \(f=\sum_{i=1}^r a_i x^{k_i}\) with \((a_i,p)=1\) and
\[
(k_i,p-1)<p^{1-\varepsilon}\quad(1\le i\le r),\qquad
(k_i-k_j,p-1)<p^{1-\varepsilon}\quad(i\neq j),
\]
then \(\bigl|\sum_{x=1}^{p-1}e_p(f(x))\bigr|<p^{1-\delta}\).

**Transfer. [CORR]** First pass incorrectly called this **VACUOUS** at \(d\sim\sqrt p\).
- For AP exponents \(k_j=jd\): \((jd,p-1)=d\sim p^{1/2}\) and \((jd-jd',p-1)=d\cdot\gcd(|j-j'|,s)\). Taking \(\varepsilon\in(0,1/2)\) (e.g. \(\varepsilon=1/3\)), both hypotheses hold for **fixed** \(w=r\). Bourgain **applies** pointwise: \(|S(\xi)|\le p^{1-\delta(w,\varepsilon)}\) for nonzero \(\xi\) (under the gcd conditions).
- Still **does not** give the refined diagonal+off-diagonal moment for \(k>w\): a pointwise \(p^{1-\delta}\) bound yields only the crude \(M_k\le p^w\cdot p^{2k(1-\delta)}\), useless versus the target once \(k\) is large.
- When \(w=\Theta(s)\), \(\delta(w,\varepsilon)\) is unavailable / collapses. **Partial for fixed \(w\); VACUOUS for growing \(w\).**

### 2.3 **[ADD]** Garaev–Rudnick–Shparlinski — sparse sums, averaging, moments

**Cite.** M. Z. Garaev, Z. Rudnick, I. E. Shparlinski, *On a family of sparse exponential sums*, Math. Nachr. **297** (2024), 4214–4231; arXiv:2309.11887.  
https://ar5iv.labs.arxiv.org/html/2309.11887

**Quoted setup.** \(T(\mathbf a,\mathbf r;p)=\sum_{x\in\mathbb F_p^*}\mathbf e_p(a_1 x^{r_1}+\cdots+a_t x^{r_t})\). Vertical value-distribution: average over \(\mathbf a\in\mathbb F_p^t\). “The first moment … vanishes, and the second moment equals \(p-1\). The first nontrivial moment is the third, which we study in the trinomial case \(t=3\). We assume that for at least one \(i=1,2,3\) we have \(\gcd(r_i,p-1)=1\)…”

**Also:** explicit averaged bounds \(U,V\) over short intervals of bases \(\mathbf h\) (Theorems 1.1–1.3); not the same as moments over coefficients for high \(2k\).

**Transfer.** Closest literature hit on **coefficient-space moments** of sparse sums. But:
- only the **3rd** moment, only \(t=3\);
- requires some \(\gcd(r_i,p-1)=1\), which **fails** for AP exponents \(r_j=jd\) (all share factor \(d\sim\sqrt p\));
- no \(k>t\) even-moment dichotomy.

**Near-miss; VACUOUS in operative AP regime.** Missed in first pass (“moments sparse exponential”).

### 2.4 Macourt / Shparlinski / explicit Bourgain

**Cite.** Sparse-polynomial papers of Macourt–Shparlinski et al.; explicit Bourgain: arXiv:2412.07989.

**Transfer.** Explicit \(\delta\) under restrictive exponents; pointwise. Does not upgrade §2.3.

### Strand 2 verdict

Even moments \(M_k\) for \(k>w\) with AP exponents: **[NOT FOUND]** (survives audit).  
**[ADD]** GRS2024 treats the **3rd** moment over \(\mathbf a\) for trinomials, but under a coprimality hypothesis incompatible with AP.  
For \(k=w\), Cochrane–Pinner \(M\) + Example 3.1 remains the sharp combinatorial reference; Bourgain gives nontrivial **pointwise** savings at fixed \(w\), \(d\sim\sqrt p\).

---

## Strand 3 — Stickelberger / Gross–Koblitz / Newton polygons for AP fewnomials

### 3.1 Adolphson–Sperber — Newton polyhedra of exponential sums

**Cite.** A. Adolphson, S. Sperber, *Exponential sums and Newton polyhedra: cohomology and estimates*, Ann. of Math. **130** (1989), 367–406.  
https://doi.org/10.2307/1971424  
Survey: D. Wan, *An introduction to the theory of Newton polygons for L-functions of exponential sums*, arXiv:math/9905216. https://arxiv.org/pdf/math/9905216

**Content.** For nondegenerate Laurent \(f\), \(L^*(f,T)^{(-1)^{n-1}}\) is a polynomial of degree \(n!\,\mathrm{Vol}(\Delta)\); Newton polygon lies above the Hodge polygon of \(\Delta\).

**Transfer.** Our phase \(\xi_1 x^d+\cdots+\xi_w x^{wd}\) is 1-variable with Newton polytope determined by \(\{0,d,\ldots,wd\}\). Framework exists; **explicit slope tables for this AP family at \(d\sim\sqrt p\), \(w=\Theta(\sqrt p)\)** are not in AS. **Infrastructure.**

### 3.2 Blache–Férard–Zhu — Hodge–Stickelberger for \(P(x^s)\)  ★ closest match

**Cite.** Régis Blache, Éric Férard, Hui June Zhu, *Hodge-Stickelberger polygons for \(L\)-functions of exponential sums of \(P(x^s)\)*, Math. Res. Lett. **15** (2008), 1053–1071; arXiv:0706.2340.  
https://ar5iv.labs.arxiv.org/html/0706.2340

**Quoted Theorem 1.2.** For any Laurent \(\overline P\in\mathbb A_{d_1,d_2}(\mathbb F_q)\),
\[
\mathrm{NP}_q\bigl(\overline P(x^s);\mathbb F_q\bigr)\succ\mathrm{HS}(\mathbb A_{d_1,d_2},\nu,s).
\]
Polygons coincide iff \(p\equiv 1\bmod\mathrm{lcm}(sd_1,sd_2)\) (one-pole: iff \(p\equiv 1\bmod sd_1\) or \(d_1=1\)).

**Quoted Theorem 1.4.** For each \(\nu\in(\mathbb Z/s\mathbb Z)^\times\), a Zariski-dense open \(\mathcal U_\nu\subset\mathbb A_{d_1,d_2}\) such that
\[
\lim_{p\to\infty,\,p\equiv\nu\bmod s}\mathrm{NP}(P(x^s)\bmod\mathcal P)=\mathrm{HS}(\mathbb A_{d_1,d_2},\nu,s).
\]

**Transfer.** Our sum is \(S(\xi)=\sum\psi\bigl(P(x^d)\bigr)\) with \(\deg P=w\) and composition exponent \(s=d\) in their notation (or \(s\) our index-\(d\) subgroup order — match carefully: phase \(P(x^d)\) with \(\deg P=w\) is exactly \(\overline P(x^{s})\) with \(s=d\), \(d_1=w\)). So **generic \(q\)-adic slopes of \(L(S)\) are combinatorial** (HS polygon = Hodge of \(P\) convolved with Stickelberger slopes of \(x^d\)).

Caveats for the program:
- Gives slopes of the **L-function of one exponential sum**, not the **\(k=w+1\) moment** (mean value / twisted weight) over \(\xi\).
- Hypotheses: \(p\nmid d_1 d_2\), \(p\nmid s\); genericity in coefficient space of \(P\); asymptotic \(p\to\infty\) with \(d_1=w\) **fixed**. When \(w=\Theta(\sqrt p)\) the degree grows with \(p\) — outside the stated asymptotic.
- Coincidence with HS requires \(p\equiv 1\pmod{d\cdot w}\), incompatible with \(d\sim\sqrt p\) for large \(w\).

**Partially built** for single-sum \(p\)-adic weights; **not** a pre-built \(k=w+1\) moment machine. **Found via.** “Newton polygon \(x^d+t x^{2d}\)” → Hodge–Stickelberger \(P(x^s)\).

### 3.3 Zhu / Wan — \(p\)-adic variation; monomial Stickelberger

**Cite.** H. J. Zhu, *\(p\)-adic variation of \(L\) functions of one variable exponential sums, I*, Amer. J. Math. **125** (2003), 669–690.  
D. Wan, notes *Exponential sums over finite fields* (UCI), https://www.math.uci.edu/~dwan/expsum.pdf — Stickelberger \(\mathrm{ord}_p G_k(j)=\sigma_p(j)/(p-1)\); monomial \(S_k(x^d)\).

**Transfer.** Digit-sum slopes for pure monomials; deformation for \(x^d+ax\). Two-monomial AP \(x^d+t x^{2d}\) falls under §3.2 rather than classical Stickelberger alone. **Found via.** Wan / Zhu citation trail.

### Strand 3 verdict

Explicit combinatorial slopes for the **AP-composed** family \(P(x^d)\): **partially built** (Blache–Férard–Zhu).  
Slopes / weights for the **\(k=w+1\) twisted mean** over \(\xi\): **[NOT FOUND]**.

---

## Strand 4 — Hasse–Davenport and character-coset products

### 4.1 Classical HD product / lifting

**Cite.** H. Davenport, H. Hasse, *Die Nullstellen der Kongruenzzetafunktionen in gewissen zyklischen Fällen*, J. Reine Angew. Math. **172** (1935).  
Product form (Ireland–Rosen §11.4 / Wikipedia):
\[
\prod_{a\bmod m}\tau(\chi\rho^a,\psi)=-\chi^{-m}(m)\,\tau(\chi^m,\psi)\prod_{a\bmod m}\tau(\rho^a,\psi),
\]
\(\rho\) of exact order \(m\mid(q-1)\).  
**[CORR]** Lifting (Wikipedia): \((-1)^s\cdot\tau(\chi,\psi)^s=-\tau(\chi',\psi')\) for the degree-\(s\) lift to \(\mathbb F_{q^s}\) (equivalently Ireland–Rosen: \(-G(\chi_n)=(-G(\chi))^n\)). First pass had the sign off by one.

**Transfer.** Exact multiplicative relation among Gauss sums on a character coset. Formal skeleton of “fold \(d\to 2d\)” at the level of **individual** Gauss sums — not of moments of lacunary \(S(\xi)\). **Infrastructure.**

### 4.2 Gross–Koblitz → HD via \(p\)-adic \(\Gamma\)

**Cite.** B. H. Gross, N. Koblitz, *Gauss sums and the \(p\)-adic \(\Gamma\)-function*, Ann. of Math. **109** (1979), 569–581.

**Transfer.** Explains HD product from Morita \(p\)-adic \(\Gamma\); combines with Stickelberger for exact valuations. Useful if one expands \(M_k\) into Gauss/Jacobi products — valuations become digit sums — but the **archimedean** size of the off-diagonal still needs cancellation. **Partial.**

### 4.3 Modern multiplicative relations / coset products

**Cite.** e.g. LSU thesis *Explicit multiplicative relations between Gauss sums* (repository.lsu.edu); classical Evans / Berndt–Evans–Williams *Gauss and Jacobi sums*.

**Transfer.** Catalogues when products of Gauss sums reduce via HD + norm relations (Hasse’s conjecture essentially settled in restricted form). **[NOT FOUND]** any paper that uses HD product specifically to evaluate or bound **moments of** \(\sum_x\psi(\xi_1 x^d+\cdots+\xi_w x^{wd})\) under index doubling \(d\to 2d\) (FRI fold).  
**[NOT FOUND]** exact evaluations of **Jacobi-sum products over character cosets** tailored to the AP multi-degree system beyond the single-equation Weil formula.

### Strand 4 verdict

HD product for \(d\to 2d\): classical tool **exists**; modern use for our lacunary family / FRI fold: **[NOT FOUND]**.

---

## Strand 5 — Mixed-degree Vinogradov (char 0, structural transfer)

### 5.1 Brandes–Parsell — Repeated and differing degrees

**Cite.** J. Brandes, S. T. Parsell, *Simultaneous additive equations: repeated and differing degrees*, Canad. J. Math. **69** (2017), 258–283; arXiv:1508.03169.  
https://doi.org/10.4153/CJM-2016-006-4  
**[CORR]** First pass said “JTN Bordeaux / related”; correct venue is CJM.

**Content.** Bounds on #variables for Hasse principles / asymptotics for hybrid systems with differing degrees and repeated like degrees; nonsingularity hypotheses.

**Transfer.** AP \(\{d,2d,\ldots,wd\}\) is a scaled incomplete Vinogradov system. Char-0 main-conjecture philosophy: diagonal \(X^{s+\varepsilon}\) vs off-diagonal \(X^{2s-K}\) with \(K=\sum jd\). Shape transfer only.

### 5.2 Brandes–Wooley — Optimal MV beyond Vinogradov

**Cite.** J. Brandes, T. D. Wooley, *Optimal mean value estimates beyond Vinogradov’s mean value theorem*, Acta Arith. (arxiv:1901.03153).  
https://arxiv.org/abs/1901.03153

**Transfer.** Main conjecture for certain mixed systems when multiplicities are nested (\(r_\ell\ge r_{\ell+1}\)); superposition of Vinogradov systems. AP \(\{1,2,\ldots,w\}\) after scaling is the classical Vinogradov system — main conjecture now known (Bourgain–Demeter–Guth / Wooley), giving the clean diagonal/off-diagonal dichotomy for **consecutive** degrees. Our exponents are \(\{d,2d,\ldots,wd\}=d\cdot\{1,\ldots,w\}\), so after the change \(z=x^d\) one recovers Vinogradov on the image of the \(d\)-power map — **exactly the subgroup face already searched**. Char-0 confirms: once on the image, expect Vinogradov dichotomy. **Found via.** “Brandes Parsell mixed degree Vinogradov”.

### Strand 5 verdict

Diagonal-vs-off-diagonal for AP degrees: **expected from char-0 Vinogradov**; no new finite-field theorem. Transfer is philosophical only.

---

## Strand 6 — Protocol-side (FRI / structured list / conditional OOD)

### 6.1 DEEP / OOD with absolute list bounds (classical)

**Cite.** Ben-Sasson–Goldberg–Kopparty–Saraf, DEEP-FRI; STIR (ACFY24); WHIR ePrint 2024/1586; SoK ePrint 2026/1367.  
Out-of-domain sampling eliminates pretenders **given** a list-size bound (Johnson).

**Transfer.** Union bound over the **absolute** list; not conditional on an explicit algebraic family.

### 6.2 **[ADD nuance]** List polynomial commitments ≠ structured-list hypothesis

**Cite.** Kattis–Panarin–Vlasov, *RedShift: Transparent SNARKs from List Polynomial Commitments*, ePrint 2019/1400 (CCS 2022); Vortex ePrint 2024/185; Haböck FRI summary ePrint 2022/1216 §4.2.

**Content.** An LPC commits to an **arbitrary** list of ≤ \(L\) low-degree polynomials (list-decoding radius); openings may return any list member. Haböck notes the KPV19 model “is not strong enough to capture correlated agreement”.

**Transfer.** Near-miss name collision: “list” here means worst-case list-decoding list, **not** “list carried by fibers of \(E_w\) / an explicit family”. Does not give conditional-OOD soundness under a structured-list hypothesis. Strand-6 **[NOT FOUND]** stands.

### 6.3 2025–2026 FRI soundness (MCA, FRIDA list regime)

**Cite.** Garreta–Mohnblatt–Wagner, ePrint 2025/1993; *Extending FRIDA beyond unique decoding*, ePrint 2026/1055; Haböck, *Basefold in the list decoding regime*, ePrint 2024/1571.

**Transfer.** MCA / opening-consistency with assign; absolute proximity hypotheses only.

### Strand 6 verdict

**[NOT FOUND]** (survives audit, with LPC near-miss recorded) FRI/STIR/WHIR soundness **conditioned** on a structured explicit algebraic list family, or OOD whose error is only a union bound over such a family.

---

## Synthesis

### Audit changelog (what changed)

| Item | First pass | After audit |
|---|---|---|
| Bourgain at \(d\sim\sqrt p\) | called VACUOUS (gcd) | **wrong** — holds for fixed \(w\) with \(\varepsilon<1/2\); still useless for growing \(w\) / high moments |
| GRS2024 Math. Nachr. | missed | **added** — 3rd moment over \(\mathbf a\), but \(\gcd=1\) kills AP |
| Cochrane–Pinner “not annealed” | overstated | \(M\) **is** the \(2r\)-moment; bound is Bézout, not spectral |
| Brandes–Parsell venue | “JTN Bordeaux?” | **CJM 69 (2017)** |
| Pérez authorship | “M. Pérez” | **Pérez–Privitelli** |
| Knapp | named in brief | **\(p\)-adic**, not FF — recorded as wrong face |
| HD lifting sign | off-by-one | corrected to \((-1)^s\tau^s=-\tau'\) |
| Strand 6 | absolute [NOT FOUND] | stands; **LPC** noted as name-collision near-miss |
| Orthogonality identity | vague “equivalently” | made precise: \(\sum_\xi\|S|^{2k}=p^w M_k\) |

### Five most actionable references (revised)

1. **Cochrane–Pinner, Proc. AMS 133 (2005)** — \(M=M_w\); AP Example 3.1.  
2. **Blache–Férard–Zhu, MRL 15 / arXiv:0706.2340** — HS slopes for \(P(x^d)\).  
3. **Garaev–Rudnick–Shparlinski, Math. Nachr. 297 (2024)** — only serious coefficient-moment attempt for sparse sums (3rd moment; AP-incompatible).  
4. **Bourgain, JAMS 18 (2005)** — pointwise \(p^{1-\delta}\) at fixed \(w\), \(d\sim\sqrt p\) **does** apply.  
5. **Brandes–Parsell, CJM 69 (2017)** + Brandes–Wooley — char-0 diagonal/off-diagonal shape.

*(Weil + Gross–Koblitz remain the evaluation layer; demoted from top-5 only because they are infrastructure rather than new transfer.)*

### Jacobi / Stickelberger route to \(k=w+1\) twisted weights

**Partially built** — unchanged under audit.
- Single-sum HS/Stickelberger: yes (BFZ, fixed \(w\)).
- \(k=w+1\) moment as digit-sum / HS lattice count: **absent**.

### Natural expert contact (diagonal-systems face)

**Todd Cochrane / Christopher Pinner** still primary.  
**[ADD]** **Igor Shparlinski** (and Rudnick / Garaev) for the coefficient-moment face of sparse sums.  
Secondary: Zhu / Wan / Blache; Baoulina / Cao; Brandes / Wooley (char 0).

### Confirmed absences (results — survived audit)

| Item | Status |
|---|---|
| \(M_k\) annealed bound for AP system, \(k>w\), \(w=\Theta(s)\) | **[NOT FOUND]** |
| Even moments over \(\mathbf a\) for sparse AP phases beyond Bézout \(M\) at \(k=w\) | **[NOT FOUND]** (GRS = 3rd moment, non-AP) |
| Explicit HS/Stickelberger computation of \(k=w+1\) twisted weights | **[NOT FOUND]** |
| HD product used for FRI \(d\to 2d\) fold of lacunary families | **[NOT FOUND]** |
| FRI soundness conditional on structured explicit list family | **[NOT FOUND]** (LPC ≠ structured) |
