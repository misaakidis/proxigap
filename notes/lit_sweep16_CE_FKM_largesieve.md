# Lit sweep #16: coset cancellation for six-fold twist products

*2026-07-19. Full six-strand prompt.*

**Object.** Fix prime \(p\), order-\(d\) character \(\rho\) of \(\mathbb F_p^\times\), and
\[
T_j(t)=\sum_{a\in\mathbb F_p^\times}\rho^j(a)\,\psi(a+ta^2),\qquad
F(J;J')=\sum_{t\in\mathbb F_p^\times}\prod_{i=1}^3 T_{j_i}(t)\,\overline{T_{j'_i}(t)}.
\]
Proved: \(|F|\le C p^{5/2}\) with \(C\) independent of \(d\) (G_tame / fixed-variety Weil II).
Measured: phases of \(F\) on the coset \(\{\sum j=\sum j'\bmod d\}\) equidistribute on the
circle (low harmonics at \(1/\sqrt N\), \(d\le 62\)); not a Gauss-sum monomial law.
**Target:** square-root cancellation of \(\sum_{(J;J')\in\mathrm{coset}} F(J;J')\) over
\(\sim d^5\) terms at \(d\sim\sqrt p\) (joint equidistribution of error phases / near-orthogonality
of distinct tensor triples \(G_J=\mathcal F_{j_1}\otimes\mathcal F_{j_2}\otimes\mathcal F_{j_3}\)).

Search: arXiv, journal pages, Katz Princeton PDFs, Kowalski ETH, MathOverflow-adjacent
surveys, ePrint (July 2026). Classical + recent.

---

## Strand 1 — Quantitative / effective Katz C&E

### 1.1 Katz — Convolution and Equidistribution (AMS 180, 2012)

**Cite.** N. M. Katz, *Convolution and Equidistribution: Sato–Tate Theorems for Finite-Field
Mellin Transforms*, Annals of Mathematics Studies **180**, Princeton Univ. Press, 2012.  
https://press.princeton.edu/books/paperback/9780691153315/convolution-and-equidistribution  
Draft: https://web.math.princeton.edu/~nmk/mellin324book.pdf

**Quote (main equidistribution, Ch. 1 / Cor. 1.2).** For \(N\) perverse, \(\iota\)-pure of weight
zero, satisfying condition **P** (no Kummer sub/quotient): as \(E/k\) runs over larger finite
extensions, the sums \(\{S(N,E,\rho)\}_{\rho\text{ good}}\) become equidistributed in \(\mathbb C\) for the
image under Trace of Haar measure on a compact form \(K\) of \(G_{\mathrm{arith},N}\).
Weyl-criterion estimates in the body are of shape
\[
\frac1{\#G(E)}\sum_{\rho\text{ good}}\mathrm{Trace}(\Lambda(\theta_{E,\rho}))=O\bigl(1/\sqrt{\#E}\bigr)
\]
(for nontrivial irreps \(\Lambda\)), after discarding \(O(1/\#E)\) bad characters.

**Quote (Ch. 27, Thm 27.1 — “situation over \(\mathbb Z\)” / horizontal).** Given a sequence of
fields \(k_i\) with \(\#k_i\to\infty\), objects \(N_i\) with \(G_{\mathrm{geom}}=G_{\mathrm{arith}}=G\) fixed, and a
uniform bound \(C\ge n\) with \(\mathrm{gen.rk}(N_i)\le C\) and \(\#\mathrm{Bad}(N_i)\le C\), the sets
\(\Theta_i=\{\theta_{k_i,\chi}\}_{\chi\text{ good}}\) become equidistributed in \(K^\#\). Explicit Weyl bound
(once \(\#k_i\ge(1+C)^2\)):
\[
\Bigl|\frac1{\#\Theta_i}\sum_{\theta\in\Theta_i}\mathrm{Trace}(\Lambda(\theta))\Bigr|
\le \frac{2(a+b+1)C^{a+b}}{\sqrt{\#k_i}}.
\]

**Order vs conductor.** Constants depend on Betti / generic rank / \(\#\mathrm{Bad}\) of the
**fixed** object \(N\) (or uniform \(C\) across a sequence of \(N_i\)) — **not** on character order.
Averaging is over **all** (good) characters of \(G(k_i)\), size \(\sim\#k_i\).

**Transfer.** Exactly the Tannakian home for Mellin of one object. Our \(T_j\) are Kummer
twists of a rank-2 Gauss/Salié-type sheaf: each satisfies **P** for \(j\not\equiv0\). Ch. 27
gives \(1/\sqrt p\) rates when averaging over **all** \(\sim p\) characters. It does **not** give
equidistribution / Weyl cancellation along a **coset of size \(\sim d\sim\sqrt p\)** inside the
order-\(d\) subgroup, nor simultaneous cross-correlations of \(\sim d^5\) distinct tensor triples.

### 1.2 Forey–Fresán–Kowalski — Arithmetic Fourier transforms (2021+)

**Cite.** A. Forey, J. Fresán, E. Kowalski, *Arithmetic Fourier transforms over finite fields:
generic vanishing, convolution, and equidistribution*, arXiv:2109.11961.  
https://arxiv.org/abs/2109.11961 · PDF https://people.math.ethz.ch/~kowalski/convolution-equidistribution.pdf

**Quote (Thm 2 — equidistribution on average).** For connected commutative \(G/k\) and
geometrically simple pure weight-0 perverse \(M\), there is compact \(K\subset U_r(\mathbb C)\) such that
sums \(S(M,\chi;k_n)\) over characters \(\chi\) of \(G(k_n)\) become equidistributed **on average**
w.r.t. Trace pushforward of Haar on \(K\). Relies on Sawin quantitative sheaf theory for
Betti bounds when \(\dim G\ge 2\).

**Transfer.** Sharpens / generalizes Katz C&E to all commutative groups; still averages over
**full** character groups of \(G(k_n)\), not order-\(d\) cosets of size \(\sqrt p\). Horizontal
equidistribution chapter does not package our coset target.

### 1.3 Fouvry–Kowalski–Michel — Algebraic twists of modular forms

**Cite.** É. Fouvry, E. Kowalski, Ph. Michel, *Algebraic twists of modular forms and Hecke
orbits*, Geom. Funct. Anal. **25** (2015) 580–657.  
https://arxiv.org/abs/1207.0617 · https://people.math.ethz.ch/~kowalski/twists.pdf

**Quote (Thm 2.3 setting).** For isotypic trace functions \(K_p\) with **conductor \(\le M\)**
(fixed) and intervals \(I_p\subset[1,p]\), twisted Hecke-orbit measures equidistribute / show
absence of correlation with Fourier coefficients of cusp forms (Burgess-type power saving).

**Transfer.** Wrong object (modular forms \(\times\) FF traces). Conductor bound \(M\) is the right
shape for us, but no theorem about \(\sum_{\chi\in\text{subset},\,|\mathrm{subset}|\sim\sqrt p}\) of
six-fold products of Kummer-twisted Gauss/Salié traces.

### 1.4 Perret-Gentil — Short sums of trace functions

**Cite.** C. Perret-Gentil, *Gaussian distribution of short sums of trace functions over
finite fields*, Math. Proc. Camb. Phil. Soc. **163** (2017) 385–422.  
https://doi.org/10.1017/s0305004117000020  
Thesis: https://doi.org/10.3929/ethz-a-010794902

**Transfer.** Short incomplete sums as the **origin** varies (CLT via monodromy random walks).
Not Mellin equidistribution along character cosets.

### Strand 1 [NOT FOUND]

- Published **effective** C&E rates for equidistribution of Mellin values along a **proper
  subgroup / coset** of the character group of size \(\sim\sqrt p\): **[NOT FOUND]**.
- Bounds for \(\sum_{\chi\in\text{subset}}\cdots\) with \(|\mathrm{subset}|\sim\sqrt p\) giving power
  saving for six-fold twist products: **[NOT FOUND]** (FKM algebraic twists do not do this).
- Post-2012 title “equidistribution of Mellin transforms” with coset uniformity: **[NOT FOUND]**
  beyond FFK’s full-group average.

---

## Strand 2 — FKM sums of products vs growing-order twists

### 2.1 Fouvry–Kowalski–Michel — A study in sums of products

**Cite.** É. Fouvry, E. Kowalski, Ph. Michel, *A study in sums of products*,
Phil. Trans. R. Soc. A **373** (2015) 20140309.  
https://doi.org/10.1098/rsta.2014.0309 · arXiv:1405.2293  
PDF: https://people.math.ethz.ch/~kowalski/sums-of-products.pdf  
PMC: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4375377/

**Quote (Cor. 1.6).** “Let \(p\) be a prime and let \(K\) be the trace function modulo \(p\) of a
bountiful sheaf \(\mathcal F\) with conductor \(c\). Then, for any \(k\ge 1\), there exists a
constant \(C=C(k,c)\) **depending only on \(c\) and \(k\)** such that:  
(1) If \(\mathcal F\) is self-dual … for any \(k\)-tuple \(\boldsymbol\gamma\) of elements of
\(\mathrm{PGL}_2(\mathbb F_p)\) and any \(h\in\mathbb F_p\), provided either \(\boldsymbol\gamma\) is
normal or \(h\neq 0\),
\[
\Bigl|\sum_{x\in\mathbb F_p} K(\gamma_1\cdot x)\cdots K(\gamma_k\cdot x)\,e_p(hx)\Bigr|
\le C\sqrt p.
\]”

**Conductor.** \(c(\mathcal F)=\mathrm{rank}+|\mathrm{Sing}|+\sum\mathrm{Swan}\) (standard FKM/Katz).
For hypergeometric / Kloosterman / Salié examples, \(c\) is bounded by combinatorial data
**independent of character order** and of \(p\).

**Goursat condition.** Square-root cancellation when the \(\mathrm{PGL}_2\)-translates form a
“normal” / \(r\)-normal tuple (no shared geometric isogenies / special involutions) — the
Goursat–Kolchin–Ribet independence packaged as “bountiful / generous”.

**Transfer.** **GOOD** constant dependence: our sheaves have rank 2, tame at \(0/\infty\), one
wild point → \(c=O(1)\) even as \(d\to\infty\). Formally, a **fixed** product of \(k=O(1)\) such
traces has \(\lvert\sum_t\prod K_i\rvert\ll_{k,c}\sqrt p\). **Gap:** the target sums over a
**parameter family** of \(\sim d^5\) different Kummer-twist triples \((J,J')\), not a fixed
\(\mathrm{PGL}_2\) \(k\)-tuple of one sheaf. Growing twist order does not inflate \(c\), but FKM
does not average over the twist lattice.

### Strand 2 [NOT FOUND]

- FKM (or sequel) bound for \(\sum_{(J;J')\in\mathrm{coset}} F(J;J')\) with
  \(\lvert\mathrm{coset}\rvert\sim d^5\), \(d\sim\sqrt p\): **[NOT FOUND]**.
- Ready verification that \(\{T_j\}_{j<d}\) is a generous tuple under GKR uniform in \(d\):
  **[NOT FOUND]** (must be proved; abelian \(T_0\) is a known failure mode for the full family).

---

## Strand 3 — Tensor-product irreducibility / Goursat–Kolchin–Ribet

### 3.1 Katz — GKM / ESDE (classical Goursat input)

**Cite.** N. M. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Ann. Math.
Studies **116**, 1988; *Exponential Sums and Differential Equations*, AMS **81**, 1990.  
Goursat criterion as used in FKM: Katz, Prop. 1.8.2 in ESDE lineage / Ka-GKM.

**Transfer.** Standard tool to prove geometric monodromy of a **single** sheaf is “as large
as possible,” and to check that a **fixed** tuple of sheaves has product monodromy via GKR.

### 3.2 Katz–Tiep — Monodromy of Kloosterman / hypergeometric sheaves

**Cite.** N. M. Katz, Pham Huu Tiep, *Monodromy groups of Kloosterman and hypergeometric
sheaves*, Geom. Funct. Anal. **31** (2021) 562–662.  
https://web.math.princeton.edu/~nmk/ktcondSpublished.pdf

**Quote (tensor indecomposability, Thm 2.1 / Lemmas).** A hypergeometric sheaf of type
\((D,m)\) with \(D>m>0\) and \(D\neq 4\) is tensor indecomposable as a representation of
\(\pi_1(\mathbb G_m/\overline{\mathbb F}_p)\) (under stated local-monodromy hypotheses); Kloosterman
sheaves of any rank are tensor indecomposable.

**Transfer.** Controls **one** hypergeometric factor. Does **not** classify when
\(\mathcal F_a\otimes\mathcal F_b\otimes\mathcal F_c\) (three rank-2 Kummer twists) is irreducible as a
single object, nor when two such triples are non-isomorphic as \(j\) varies in \(\mathbb Z/d\).

### 3.3 FKM generous / bountiful tables; Polymath8b-style criteria

**Cite.** FKM §1–3 (Definitions 1.2–1.4, Cor. 1.6–1.7); analytic applications often \(k\le 4\)
or fixed even \(k\).

**Transfer.** Criteria tables cover **fixed** numbers of \(\mathrm{PGL}_2\)-translates of one
bountiful sheaf (including products that look like “tensor” at the trace-function level).
They do **not** list parameter families of tensor triples indexed by \((\mathbb Z/d)^3\).

### 3.4 Fu — \(\ell\)-adic GKZ hypergeometric sheaves

**Cite.** Lei Fu, *\(\ell\)-adic GKZ hypergeometric sheaves and exponential sums*, Adv. Math.
**298** (2016) 51–88.  
https://doi.org/10.1016/j.aim.2016.04.021

**Transfer.** Higher-dimensional tori / Adolphson–Sperber sums. Irreducibility can depend
on the twisting character (explicit 1-d example: trivial vs nontrivial product of characters
changes weights). Cautionary for our twists, not a ready triple-tensor theorem.

### Strand 3 [NOT FOUND]

- Theorem: for distinct triples \(J,J'\) outside paired/resonant loci, \(G_J\) and \(G_{J'}\) are
  geometrically irreducible and non-isomorphic, uniformly for \(d\sim\sqrt p\): **[NOT FOUND]**.
- FKM / Polymath8b criteria table covering **tensor triples of Kummer-twisted rank-2
  Gauss/Salié sheaves** as the twist parameters vary: **[NOT FOUND]**.

---

## Strand 4 — Averages over the twist parameter / large sieve for order-\(d\)

### 4.1 Baier–Young — Cubic large sieve

**Cite.** S. Baier, M. P. Young, *Mean values with cubic characters*, J. Number Theory /
arXiv:0804.2233.  
https://arxiv.org/abs/0804.2233

**Quote (cubic LS, (9) / Thm).** For squarefree \(m,n\in\mathbb Z[\omega]\),
\[
\sum_{N(n)\le N}^\star\Bigl|\sum_{N(m)\le M}^\star a_m\Bigl(\frac{m}{n}\Bigr)_3\Bigr|^2
\ll (M+N+(MN)^{2/3})(MN)^\varepsilon\sum|a_m|^2.
\]
Order is **fixed** (\(3\) or \(6\)); average is over **moduli** (norms).

### 4.2 Baier–Zhao — Quartic large sieve

**Cite.** S. Baier, L. Zhao, *Large sieve inequalities for quartic characters*,
arXiv:1101.3646.  
https://ar5iv.labs.arxiv.org/html/1101.3646

**Quote.** Large sieve for \(\chi^4=\chi_0\), \(\chi^2\neq\chi_0\), sum over \(Q<q\le 2Q\); constants
depend on the **fixed** order 4.

### 4.3 Heath-Brown — Quadratic large sieve

**Cite.** D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith.
**72** (1995) 235–275 (quadratic large sieve).

**Transfer (4.1–4.3).** Sharpest classical sieves for characters of **fixed small order**,
averaging over many moduli. At growing order \(d\sim\sqrt p\), either unavailable or (Elliott)
constants \(\ll_d\). **Cannot** plug in our coset of \(\sim d\) powers of a **fixed** \(\rho\bmod p\)
and beat triangle for \(\sim d^5\) six-fold products.

### 4.4 Elliott — Large sieve for \(k\)-th order characters

**Cite.** As quoted e.g. Lamzouri arXiv:1503.07196, Lem. 2.6 (Elliott).  
https://ar5iv.labs.arxiv.org/html/1503.07196

**Quote.** Implied constant **depends on \(k\)** (the order). Fatal at \(k=d\sim\sqrt p\).

### 4.5 Xi — Moments of (multiplicative) Kloosterman analogues over characters

**Cite.** Ping Xi, *Moments and equidistributions of multiplicative analogues of Kloosterman
sums*, Acta Arith. (2022); arXiv:2105.15051.  
https://arxiv.org/abs/2105.15051

**Quote (Thm 1.1).** As \(p\to\infty\), \(\{|K(\chi)|:\chi\in A(p)\}\) equidistributes in \([0,2]\)
for the arcsine / Sato–Tate measure (average over **all** nontrivial characters with
\(\chi(-1)=1\)).

**Transfer.** Moments over the **full** character group, size \(\sim p\), not a coset of size
\(d\sim\sqrt p\). Related spirit (Mellin equidistribution) but wrong averaging set.

### 4.6 Fouvry–Michel — Sommes de modules; Kıral–Young fifth moment

**Cite.** É. Fouvry, Ph. Michel, *Sommes de modules de sommes d’exponentielles*, Pacific J.
Math. **209** (2003).  
E. M. Kıral, M. P. Young, *The fifth moment of modular \(L\)-functions*, JEMS **23** (2021)
237–314; arXiv:1701.07507.

**Transfer.** Automorphic / Kloosterman-modulus moments — different ambient. Not
\(\sum_{j\bmod d}\mathrm{tr}(\mathrm{twist\text{-}by{-}}\rho^j)\).

### Strand 4 [NOT FOUND]

- Large sieve for the set \(\{\rho^j:j\bmod d\}\) of order-\(d\) characters of a **fixed**
  \(\mathbb F_p^\times\), with constants **independent of \(d\sim\sqrt p\)**, controlling sums of
  products of bounded-conductor FF traces: **[NOT FOUND]**.
- Direct application of cubic/quartic/quadratic LS that beats trivial on a coset of
  \(\sim d^5\) six-fold products at \(d\sim\sqrt p\): **[NOT FOUND]**.

---

## Strand 5 — Mixing / higher-order independence of twisted families

### 5.1 Katz — Witt vectors II (Entin–Keating–Rudnick independence)

**Cite.** N. M. Katz, *Witt Vectors and a Question of Entin, Keating, and Rudnick*,
IMRN **2014**.  
PDF: https://web.math.princeton.edu/~nmk/witthcharindepall20.pdf

**Quote (Thm 1.3).** Fix \(d\ge 2\), \(n\ge 5\). In any sequence of fields \(k_i\) with
\(p\ge 2d+1\) and \(\#k_i\to\infty\), the collections of \(d\)-tuples
\[
\{(\theta_{k_i,\Lambda},\,\theta_{k_i,\Lambda^2},\,\ldots,\,\theta_{k_i,\Lambda^d})\}_{\Lambda\text{ primitive even}}
\]
become equidistributed in \((PU(n-1)^\#)^d\).

**Transfer.** Closest published **joint law** for a character and its powers — genuine
higher-order independence / “mixing” in a Mellin-adjacent setting. Ambient is Witt-vector
Artin–Schreier \(L\)-functions, not our Gauss/Salié Kummer twists on \(\mathbb G_m\), and
averaging is over many \(\Lambda\) as \(q\to\infty\), not over a length-\(d\) coset at
\(d\sim\sqrt q\).

### 5.2 Sawin — Quantitative sheaf theory / Tannakian horizontal equidistribution

**Cite.** W. Sawin, quantitative sheaf theory (as used in FFK arXiv:2109.11961);
notes https://williamsawin.com/ArithmeticExponentialSums.pdf

**Transfer.** Supplies Betti bounds making equidistribution effective uniformly in
families; does not by itself give joint laws of
\((S(\chi\lambda_1),\ldots,S(\chi\lambda_r))\) for our twist tensors.

### 5.3 Katz C&E Cor. 20.2 lineage — \(r\)-tuples of Gauss sums

**Cite.** Katz C&E / Ka-GKM 9.3, 9.5: equidistribution of \(r\)-tuples of normalized Gauss
sums in \((S^1)^r\).

**Transfer.** Fixed \(r\), full character variation. Suggestive of multi-angle independence;
not our coset of tensor-triple phases.

### Strand 5 [NOT FOUND]

- Joint equidistribution / mixing for
  \(\bigl(S(\chi\lambda_1),\ldots,S(\chi\lambda_r)\bigr)\) of **our** twisted exponential sums
  (or of phases of \(F(J;J')\)) as \(\chi\) runs over an order-\(d\) coset at \(d\sim\sqrt p\):
  **[NOT FOUND]**.
- “Mellin flow mixing” theorem tailored to Kummer twists of a fixed rank-2 sheaf:
  **[NOT FOUND]**.

---

## Strand 6 — Fast pass: July 2026 postings (ABF 680 / KKH 782 / FRI–STIR–WHIR)

### 6.1 Arnon–Boneh–Fenzi — Open problems (ABF 2026/680)

**Cite.** G. Arnon, D. Boneh, G. Fenzi, *Open Problems in List Decoding and Correlated
Agreement*, Cryptology ePrint **2026/680**.  
https://eprint.iacr.org/2026/680  
Note: July 2026 update — KKH comparison, concrete attack estimates, MCA lower bound.

**Transfer.** Problem statement for the Proximity Prize; not a proof of (V) / B2_assemble.

### 6.2 Krachun–Kazanin–Haböck — Failure near capacity (KKH 2026/782)

**Cite.** D. Krachun, S. Kazanin, U. Haböck, *Failure of proximity gaps close to capacity*,
ePrint **2026/782**.  
https://eprint.iacr.org/2026/782

**Quote (abstract).** For RS over multiplicative subgroups of prime fields, proximity gaps
**fail** near capacity as conjectured in BCIKS20: at
\(\theta=1-\rho-\eta\) with \(\eta=\Theta_\rho(1/\log n)\), an affine line not entirely
\(\theta\)-close still contains \(2^{\Omega_\rho(1/\eta)}\) close points.

**Transfer.** Negative for up-to-capacity proximity-gap conjectures on **smooth** domains.
Does not prove list bounds above Johnson; constrains the prize landscape.

### 6.3 MCA beyond Johnson (2026/1432)

**Cite.** *Reed–Solomon Mutual Correlated Agreement Beyond the Johnson Radius*, ePrint
**2026/1432**.  
https://eprint.iacr.org/2026/1432

**Quote.** At error budget \(E=\lfloor n-\sqrt{n(K-1)}\rfloor+h\) (fixed \(h\) steps past
Johnson), every affine line has \(\le O_{r,h}(K^6)\) bad parameters, hence
\(\varepsilon_{\mathrm{mca}}=O_{r,h}(K^6/q)\).

**Transfer.** Positive **deterministic** MCA past Johnson by \(O(1/n)\) in relative radius —
relevant to prize MCA track, **not** to Track A’s analytic engine
(\(\sum_{\mathrm{coset}}F\)).

### 6.4 Interleaving stability (2026/891); FRI above Johnson (2026/858)

**Cite.** ePrint **2026/891** (interleaving MCA / curve decodability);  
R. Chai, X. Fan, *FRI Soundness Above the Johnson Bound via Threshold Halving*, ePrint
**2026/858**.  
https://eprint.iacr.org/2026/858

**Transfer.** Protocol-side soundness above Johnson via threshold halving / CA recalibration
(\(\sim 2\times\) queries). Conditional on structured lists only insofar as CA framework;
does **not** prove combinatorial RS list size above Johnson on smooth domains.

### 6.5 Crites–Stewart et al. — Capacity conjectures false (2025)

**Cite.** *On Reed–Solomon Proximity Gaps Conjectures*, ePrint **2025/2046**.  
https://eprint.iacr.org/2025/2046

**Transfer.** Disproves CA / MCA / list-decodability **up to capacity**. Leaves Johnson and
slightly-beyond-Johnson (cf. 1432) as the live combinatorial zone.

### Strand 6 [NOT FOUND]

- New (July 2026) posting that **proves** RS combinatorial list bounds above Johnson on
  smooth FFT domains in the sense needed to close ABF Track A / statement (V):
  **[NOT FOUND]**.
- New FRI/STIR/WHIR soundness that removes the need for structured-list / MCA input in the
  prize regime: **[NOT FOUND]** (858 still uses CA; capacity form remains dead per 782/2046).

---

## Five most actionable references

1. **FKM Phil. Trans. 2015 / arXiv:1405.2293** — sums of products; \(C=C(k,c)\) free of character order.  
2. **Katz C&E AMS 180, esp. Ch. 27** — effective full-group Mellin equidistribution; template for Weyl rates.  
3. **Katz Witt II (Entin–Keating–Rudnick)** — joint independence of character-power tuples (best mixing precedent).  
4. **Katz–Tiep GAFA 2021** — tensor indecomposability / \((S+)\) for hypergeometrics (GKR input).  
5. **Forey–Fresán–Kowalski arXiv:2109.11961** — modern C&E + Sawin Betti control.

## Verdict: single most promising route

**FKM sums-of-products + GKR / joint Larsen for the twist family (Strands 2–3), informed by
Katz Witt-style independence (Strand 5) — not effective C&E alone, not large sieve over
order-\(d\).**

- **Effective C&E** already underlies G_tame (per-tuple \(\sqrt p\)-cancellation). Making it
  “effective on a \(\sqrt p\)-sized coset for \(d^5\) cross terms” **is** the target; Ch. 27
  averages over all \(\sim p\) characters, so triangle / Cauchy still lose at \(d\sim\sqrt p\).
- **Large sieve for order-\(d\)** either has \(\ll_d\) constants (Elliott) or fixed small order
  + many moduli (Baier–Young / Heath-Brown). Wrong for a fixed-\(p\) twist coset.
- **FKM** has the right conductor calculus (\(C=C(k,c)\), \(c=O(1)\) as \(d\) grows). The
  missing step is algebraic: irreducibility / non-isomorphism / GKR for non-paired tensor
  triples \(G_J\) as \(j\) varies (Target JL / A3-mono), after which Cor. 1.6-type bounds
  assemble the coset sum. Katz Witt II is the best **existence proof** that joint laws of
  twisted families can be proved; it does not transfer verbatim.

## Expert contact per strand

| Strand | Contact |
|---|---|
| 1 Effective C&E / Mellin | **Nicholas Katz** (Princeton); FFK: **Emmanuel Kowalski** / **Javier Fresán** / **Arthur Forey** |
| 2 FKM sums-of-products | **Emmanuel Kowalski** (ETH) / **Philippe Michel** (EPFL) |
| 3 GKR / tensor triples | **Nicholas Katz**; hypergeometric monodromy: **Pham Huu Tiep** |
| 4 Twist averages / order-\(d\) LS | **Matthew Young** (cubic/quartic LS); FF: **Kowalski**; moments: **Ping Xi** |
| 5 Mixing / joint laws | **Nicholas Katz** (Witt II); **Will Sawin** (quantitative sheaves) |
| 6 ABF / KKH / FRI soundness | **Giacomo Fenzi** / **Dan Boneh** (680); **Ulrich Haböck** (782); FRI: **Chai–Fan** (858) |
