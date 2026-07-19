# Lit sweep #15: assembly near-orthogonality — hypergeometric / Mellin / Gauss-angle faces

*2026-07-19. Object:* kernel spectra \(M_j(\chi)=g(\rho^j\chi^2)\,g(\overline\chi)\), triple Mellin convolutions \(C3_J\), and the **assembly conjecture**
\[
\bigl|\langle C3_J,C3_{J'}\rangle\bigr|\;\ll_\varepsilon\; p^{6+\varepsilon}(p-1)^{5/2}
\]
for non-paired twist triples (near-orthogonality, \(\sqrt{p-1}\) below Cauchy–Schwarz). One class proved (\(d=4\), all \(j\in\{0,2\}\)) via HD duplication → rank-1 spectra + exact Barnes-type collapse. Frontier: **rank obstruction** for odd \(j\) (rank-2 Salié/hypergeometric kernels).

Search: arXiv, AMS Memoirs/Trans, Katz Princeton PDFs, Kowalski ETH, Greene UMD, Evans; MathOverflow keywords. Classical = recent.

---

## Strand 1 — Finite-field hypergeometric identities

### 1.1 Greene — Hypergeometric functions over finite fields

**Cite.** John Greene, *Hypergeometric functions over finite fields*, Trans. Amer. Math. Soc. **301** (1987), 77–101.  
https://doi.org/10.1090/S0002-9947-1987-0879564-8  
PDF: https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf

**Quoted theorems (selected).**
- **Thm 4.4** (Pfaff / Euler analogues): e.g. \({}_2F_1\!\begin{pmatrix}A&B\\C\end{pmatrix}\!x = A(-1)\,{}_2F_1\!\begin{pmatrix}A&C\overline B\\C\end{pmatrix}\!(1-x)\) (and three further linear transformations).
- **Thm 4.20** (quadratic transformation, example): relates a \({}_2F_1\) with quadratic character substitutions to another \({}_2F_1\) (hypotheses: characters \(A,B\) of \(\mathrm{GF}(q)\), \(x\in\mathrm{GF}(q)\); \(B\) not a square in the companion Thm 4.16).
- **Thm 4.35** (Saalschütz analogue) and **Thm 4.37** (Dixon analogue) for \({}_3F_2(1)\).

**Transfer.** Catalogue of exact FF hypergeometric evaluations / transformations. Arguments of shape \((\rho^j\chi^2,\overline\chi)\) are **quadratic-substitution** \({}_2F_1\)s — squarely in Greene’s quadratic-transform regime. Does **not** by itself evaluate triple convolutions of products \(g(\rho^j\chi^2)g(\overline\chi)\). **Highest-leverage toolkit; not a finished assembly theorem.**

### 1.2 Evans–Greene — Quadratic \({}_2F_1\) transform

**Cite.** Ronald J. Evans, John Greene, *A quadratic hypergeometric \({}_2F_1\) transformation over finite fields*, Proc. Amer. Math. Soc. (2017 / Greene PDF).  
https://www.d.umn.edu/~jgreene/papers/Quadtrans_AMS_Proced.pdf

**Quote (abstract).** “In 1984, the second author conjectured a quadratic transformation formula which relates two hypergeometric \({}_2F_1\) functions over a finite field \(\mathbb F_q\). We prove this conjecture in Theorem 2. … Theorem 2 is then applied to give an elegant new transformation formula (Theorem 3).” Finite-field analogue of Gauss’s classical quadratic transform related to elliptic integrals; uses HD product.

**Transfer.** Best available **linearization tool** for rank-2 / quadratic-substituted kernels. Could, in principle, reduce odd-\(j\) \(M_j\) (Salié-type) toward rank-1 spectra of the kind used in the proved \(j\in\{0,2\}\) class — **if** the parameters match \(\rho^j\chi^2\) vs \(\overline\chi\). Needs a dedicated matching check; not automatic. **Most actionable Strand-1 item for the rank obstruction.**

### 1.3 Fuselier–Long–Ramakrishna–Swisher–Tu — Memoirs AMS

**Cite.** J. Fuselier, L. Long, R. Ramakrishna, H. Swisher, F.-T. Tu, *Hypergeometric functions over finite fields*, Memoirs AMS **280** / Memo 1382 (2022); arXiv:1510.02575.  
https://doi.org/10.1090/memo/1382 · https://ar5iv.labs.arxiv.org/html/1510.02575

**Quote (abstract).** “Using a comparison between the classical gamma function and its finite field analogue the Gauss sum, we give a systematic way to obtain certain types of hypergeometric transformation and evaluation formulas over finite fields… finite field analogues of algebraic hypergeometric identities, quadratic and higher transformation formulas, and evaluation formulas.”

**Transfer.** Modern systematic translation classical → FF via Gauss/gamma dictionary; geometric Galois interpretation. Best reference for hunting a **named** identity that matches the Barnes-type collapse already used for \(j\in\{0,2\}\). No ready-made triple-convolution orthogonality.

### 1.4 Katz ESDE Ch. 8 — Hypergeometric sheaves

**Cite.** N. M. Katz, *Exponential Sums and Differential Equations*, Annals of Math. Studies **124** (1990), Ch. 8.

**Transfer.** Sheaf-theoretic home of FF hypergeometrics; monodromy of hypergeometric local systems. Explains why odd-\(j\) kernels are rank-2 objects and why convolutions raise rank — the **obstruction**, not the fix.

### Strand 1 verdict

Exact FF analogues of Gauss / Pfaff / Saalschütz / Dixon / quadratic Gauss transforms: **FOUND** (Greene; Evans–Greene).  
A theorem that **linearizes** \(M_j=g(\rho^j\chi^2)g(\overline\chi)\) for odd \(j\) to a rank-1 spectrum: **[NOT FOUND]** as a citation — Evans–Greene is the candidate to *check*, not a pre-built match.  
Exact evaluation of \(\sum_\chi\prod_i g(\chi^{a_i})\prod_j g(\overline\chi^{b_j})\chi(x)\) covering our triple-assembly summands beyond classical Jacobi: **partial** (Greene/Fuselier catalogue); assembly-scale identity **[NOT FOUND]**.

---

## Strand 2 — Katz Mellin convolution / equidistribution

### 2.1 Katz — *Convolution and Equidistribution* (AMS 180)

**Cite.** N. M. Katz, *Convolution and Equidistribution: Sato–Tate Theorems for Finite-Field Mellin Transforms*, Annals of Math. Studies **180** (2012).  
https://press.princeton.edu/books/paperback/9780691153315/convolution-and-equidistribution  
PDF draft: https://web.math.princeton.edu/~nmk/mellin324book.pdf

**Quoted content (from book / draft).** Mellin transform \(S(M,k,\chi)=\sum_{t}\mathrm{Trace}(\mathrm{Frob}_{t,k}|M)\,\chi(t)\). Product formula under !-convolution: \(S(M\ast_! N,k,\chi)=S(M,k,\chi)S(N,k,\chi)\). Middle convolution \(\ast_{\mathrm{mid}}\) makes a Tannakian category of perverse sheaves on \(\mathbb G_m\) satisfying condition **P** (no Kummer sub/quotient). Main theorem: for suitable \(M\), the normalized values \(S(M,k,\chi)\) equidistribute in a compact form of the geometric monodromy group as \(\chi\) varies / field grows.

**On (a) decorrelation of two different convolutions.** Equidistribution is stated for **one** object’s Mellin transform. Cross-correlations \(\sum_\chi S(M,\chi)\overline{S(N,\chi)}\) for geometrically non-isomorphic irreducibles \(M\not\simeq N\) follow from **character orthogonality in the Tannakian group** + Deligne RH (different irreps are \(L^2\)-orthogonal on average) — this is the *spirit* of the book, but **not** packaged as a standalone theorem “\(\lvert\langle\mathrm{Mell}(M),\mathrm{Mell}(N)\rangle\rvert\ll q^{1/2+\varepsilon}\)” with explicit constants for triple Gauss-pair convolutions.

**On (b) rank growth.** Middle convolution of two rank-\(r_i\) objects has rank growing like \(r_1 r_2\) (Euler characteristic / Gabber–Katz); matches the rank obstruction for odd-\(j\) assemblies.

**On (c) Gabber–Katz / idempotents.** Used to build the Tannakian structure; condition **P** excludes pure Kummer sheaves (rank 1) from the interesting tensor category — consistent with the proved class living in a degenerate/rank-1 locus.

**Transfer.** **Closest existing framework** to the assembly conjecture. If non-paired \(C3_J\) are Mellin transforms of **distinct irreducible** middle-convolution objects, Katz’s formalism *predicts* near-orthogonality. Making that identification + extracting the precise \(\sqrt{p-1}\) rate is **novel work inside Katz’s machine**, not a citation. **Partial / infrastructure.**

### 2.2 Forey–Fresán–Kowalski — Arithmetic Fourier transforms

**Cite.** A. Forey, J. Fresán, E. Kowalski, *Arithmetic Fourier transforms over finite fields: generic vanishing, convolution, and equidistribution*, arXiv:2109.11961.  
https://arxiv.org/abs/2109.11961 · ETH PDF: https://people.math.ethz.ch/~kowalski/convolution-equidistribution.pdf

**Quoted Theorem 2 (schematic).** For a connected commutative algebraic group \(G/k\) and geometrically simple pure perverse \(M\) of weight 0, the arithmetic Fourier transforms of \(t_M\) against characters of \(G(k_n)\) equidistribute in a compact subgroup of \(U_r(\mathbb C)\).

**Transfer.** Generalizes Katz from \(\mathbb G_m\) to general \(G\). Same equidistribution-of-one-transform shape; same path to cross-orthogonality via Tannakian characters. Does not name our \(C3_J\). Expert contact for Strand 2 alongside Katz.

### Strand 2 verdict

Theorem “distinct irreducible Mellin/Fourier transforms are orthogonal at square-root level over the character group”: **[NOT FOUND]** as an explicit, citable, constant-sharp statement for our \(C3_J\).  
**Philosophy: FOUND** (Katz C&E + FFK). Assembly conjecture = *instantiate* that philosophy for triple Gauss-pair convolutions.

---

## Strand 3 — Equidistribution of Gauss-sum angles (joint / pattern)

### 3.1 Single equidistribution

**Cite.** N. M. Katz, *Sommes exponentielles*, Astérisque **79** (1980), Thm 1.3.3.1 — normalized \(g(\chi)/\sqrt q\) equidistributed on \(S^1\) as \(q\to\infty\) (via Deligne on Kloosterman sheaves).

### 3.2 Independent equidistribution of affine patterns

**Cite.** N. M. Katz, *Gauss sums, Kloosterman sums, and monodromy groups*, Annals Studies **116** (1988), **Theorem 9.5**: independent equidistribution on \((S^1)^n\) of \(q^{-1/2}G(\chi_1\chi),\ldots,q^{-1/2}G(\chi_n\chi)\) for **fixed** \(\chi_1,\ldots,\chi_n\) as \(\chi\) varies.

**Cite.** A. Rojas-León, *Equidistribution and independence of Gauss sums*, arXiv:2207.12439.  
https://arxiv.org/html/2207.12439v3

**Quoted Theorem 1 (schematic).** Independent equidistribution of Gauss sums attached to \(n\) **monomials** in \(r\) variable characters \(\Phi_m(\chi)=(G(\eta_i\chi^{\mathbf a_i})/\sqrt{q_m})_i\), under a linear-independence hypothesis on the exponent vectors \(\mathbf a_i\). Corollary: all monomial relations among such Gauss sums for almost all \(\chi\) are combinations of conjugation, Galois, and HD product.

**Transfer.** Patterns like \((g(\chi),g(\chi^2))\) or \((g(\rho^j\chi^2),g(\overline\chi))\) fall under **monomial** equidistribution when the exponent vectors are linearly independent over \(\mathbb Q\). For \(M_j=g(\rho^j\chi^2)g(\overline\chi)\), the **product** of two angles is **not** the same as joint equidistribution of the pair — one needs the joint law of \((\theta(\rho^j\chi^2),\theta(\overline\chi))\), which Rojas-León / Katz 9.5 supply under independence. Power-saving for \(\sum_\chi\) of products of normalized Gauss sums at related arguments: follows from Weyl criterion + Deligne, rate typically \(O(q^{-\delta})\) in the equidistribution discrepancy — enough in principle for random-phase heuristics on assembly, but **not** a direct bound on \(\langle C3_J,C3_{J'}\rangle\).

### 3.3 Heath-Brown–Patterson / DFI lineage

**Cite.** D. R. Heath-Brown, S. J. Patterson, *The distribution of Kummer sums at prime arguments*, J. Reine Angew. Math. **289** (1977); Duke–Friedlander–Iwaniec cubic/Gauss work.

**Transfer.** Number-field / cubic Kummer sums — **wrong field** for our FF Mellin assembly. Methods (automorphic) do not transfer cleanly. **Near-miss name only.**

### Strand 3 verdict

Single + independent affine/monomial Gauss-angle equidistribution: **FOUND** (Katz; Rojas-León).  
A theorem giving power-saving for the **specific** inner product \(\langle C3_J,C3_{J'}\rangle\): **[NOT FOUND]**.  
Joint law of \((\theta(\chi),\theta(\chi^2))\) as a named special case: covered by Rojas-León monomials when \(\mathbf a=(1)\) and \((2)\) are independent in \(\mathbb Z\) — **yes for \(r=1\)**.

---

## Strand 4 — Moments of Salié / twisted-quadratic families

### 4.1 Equidistribution of Salié angles

**Cite.** Classical: equidistribution of roots of \(x^2\equiv n\pmod p\) (Duke–Friedlander–Iwaniec / related) ⇒ angles of Salié sums \(K_2(m,n;p)\) equidistribute for Haar measure (as recorded e.g. in first-moment papers).

**Cite.** G. Ricotta, E. Royer, *The first moment of Salié sums*, arXiv:1107.5282.  
https://arxiv.org/pdf/1107.5282

**Quote.** “From the equidistribution of roots of quadratic congruences modulo prime moduli … follows that the angles of Salié sums \(K_2(m,n;p)\) are equidistributed with respect to the uniform measure.” Paper determines the **first moment** of Salié sums over arithmetic progressions via half-integral weight forms / exceptional poles.

**Transfer.** Equidistribution of classical Salié \(K_2\) is known; **moments** \(\sum_t|T(t)|^{2k}\) for the **specific** family \(T(t)=\sum_a\eta(a)\psi(ta^2+a)\) (the object in the proved assembly class) are **not** tabulated as a standard theorem for \(k=2,3,4\). One can derive low moments from Weil / explicit evaluation of Salié-type sums. Signed moments \(\sum_t T^m\overline T^{m'}\psi(c/t)\): **[NOT FOUND]** as a citable package for this \(T\).

### 4.2 Kloosterman / sums-of-sums methods

**Cite.** Fouvry–Michel; Blomer–Fouvry–Kowalski–Michel–Milićević–Sawin; Kowalski, *Exponential sums, twisted multiplicativity and moments* (ETH notes).  
Xi et al. bilinear forms in Salié sums (e.g. Duke–Kerr–Shparlinski–Zaharescu lineage).

**Transfer.** Powerful for averages of Kloosterman/Salié over moduli; transferable in spirit to \(\sum_t|T|^{2k}\) but requires re-setup. Not a drop-in for Mellin-assembly inner products.

### Strand 4 verdict

Salié angle equidistribution: **FOUND**.  
Complete moment table for \(T(t)=\sum\eta(a)\psi(ta^2+a)\) at \(k\le 4\): **[NOT FOUND]** as a single reference (low moments accessible by hand/Weil).  
Signed moments with \(\psi(c/t)\): **[NOT FOUND]**.

---

## Strand 5 — Citable Weil II / mixed character sums

### 5.1 Katz — Nonsingular mixed character sums

**Cite.** N. M. Katz, *Estimates for nonsingular mixed character sums*, IMRN **2007**, rnm069.  
https://web.math.princeton.edu/~nmk/nsingmixedfinal.pdf

**Quoted Theorem 1.1.** Let \(f,g\) be Deligne polynomials on \(\mathbb A^n\) of degrees \(d,e\). If \(n\ge 2\) and the highest-degree forms define transverse smooth hypersurfaces in \(\mathbb P^{n-1}\), then for nontrivial additive \(\psi\) and nontrivial multiplicative \(\chi\),
\[
\Bigl|\sum_{x\in k^n}\psi(f(x))\chi(g(x))\Bigr|\;\le\; C(n,d,e)\,(\#k)^{n/2},
\]
with \(C(n,d,e)\) explicit (generating-function formula). \(L\)-function mixed of weight \(\le n\); pure of weight \(n\) under nonsingularity of \(g=0\).

**Quoted Theorem 1.2.** Extension to \(r\) multiplicative characters and \(r+1\) Deligne polynomials under multi-transversality: bound \(C(n,d,e_1,\ldots,e_r)\,q^{n/2}\).

### 5.2 Katz — Singular exponential sums

**Cite.** N. M. Katz, *Estimates for “singular” exponential sums*, IMRN **16** (1999), 875–899.  
https://web.math.princeton.edu/~nmk/ESES.pdf

**Quoted Theorem 4 (schematic).** With singular locus dimension \(\delta\), bound \(\ll C\,q^{(n+1+\delta)/2}\) (or slightly worse if \(\varepsilon=\delta+1\)), for \(p\) large vs numerical type.

### 5.3 Adolphson–Sperber / Fu–Wan / Rojas-León

AS Newton-polyhedra estimates; Fu–Wan on Katz \((A,B)\)-sums; Rojas-León hypergeometric objects (overlaps Strand 3).

**Transfer for the needed \(W\).**  
Target \(W=\sum_{a^2+b^2=c^2+d^2}\eta(ab)\eta(cd)\psi(a+b-c-d)\) lives on a **quadric hypersurface** in 4-space (dim 3), with multiplicative weights — **not** an affine-space sum as in Thm 1.1 verbatim. After parametrizing the quadric (or using a delta-method / additive character for the constraint), one expects \(O(p^{3/2})\) from square-root cancellation in 3 effective variables — **matching the desired main+\(O(p^{3/2})\)**, but only after a reduction that must be checked for transversality / singularities (the cone \(a^2+b^2=c^2+d^2\) is singular at 0). Katz singular estimates cover the \(\delta\)-loss. **6-variable analogues \(O(p^{5/2})\):** same story — not verbatim; need a written reduction.

**Verdict:** best **citable general theorems** = Katz IMRN 2007 + IMRN 1999. **Verbatim coverage of \(W\):** **[NOT FOUND]** — must derive as a corollary. Rojas-León mixed estimates may help for hypergeometric presentations.

---

## Strand 6 — Protocol fast pass (June–July 2026)

| Item | Link | Structured-list / smooth above Johnson? |
|---|---|---|
| ABF 2026/680 (July 2026 update) | https://eprint.iacr.org/2026/680 | Challenge statement; MCA lower bound added — not a proof method |
| Chai–Fan threshold-halving 2026/858 | https://eprint.iacr.org/2026/858 | FRI above Johnson via query recalibration; absolute CA |
| Chai–Fan action-orbit 2026/861 | https://eprint.iacr.org/2026/861 | Plain RS above Johnson; orbit symmetry — not structured-list conditional |
| Jo MCA beyond Johnson 2026/1432 | https://eprint.iacr.org/2026/1432 | Deterministic MCA \(O(K^6/q)\) past Johnson — combinatorial |

**Strand 6 verdict.** **[NOT FOUND]** FRI/STIR/WHIR soundness **conditional on structured lists** (fibers of \(E_w\) / explicit algebraic family). New 2026 work strengthens absolute / combinatorial bounds above Johnson, orthogonal to the assembly route.

---

## Synthesis

### Five most actionable references

1. **Evans–Greene quadratic \({}_2F_1\) transform** (Proc. AMS / Greene PDF) — candidate to break the rank-2 obstruction.  
2. **Katz, Convolution and Equidistribution (AMS 180)** — Tannakian home of the assembly conjecture.  
3. **Rojas-León, Equidistribution and independence of Gauss sums** (arXiv:2207.12439) — monomial patterns including \(\chi^2\).  
4. **Greene, Trans. AMS 301 (1987)** — FF Barnes / Saalschütz / Dixon catalogue matching the proved collapse.  
5. **Katz, IMRN 2007 (nonsingular mixed sums)** — citable Weil-II engine for \(W\)-type reductions.

### Can finite \({}_2F_1\) theory linearize the rank-2 kernels?

**No — tested and refuted (2026-07-19).** See
[`rank2_cone_vanishing.md`](rank2_cone_vanishing.md). Evans–Greene transforms
exchange quadratic-substitution \({}_2F_1\)s; they do not kill a Gauss factor.
HD at \(p\equiv1\pmod8\) writes \(M_1\) as three Gauss sums, still rank \(\ge2\).
The unlock for odd \(j\) is instead an **exact \(t\)-line identity**: for
\(p\equiv5\pmod8\), \(\sum_t T_1^2\overline{T_2}=-g(\rho)^2 g(\eta)\) by
circle-sum vanishing under \(90^\circ\) rotation.

### Natural expert contact per strand

| Strand | Contact |
|---|---|
| 1 Hypergeometric | **John Greene**, **Ron Evans**; Ling Long / Fuselier–Swisher–Tu |
| 2 Mellin / Tannakian | **Nicholas Katz**; **Forey–Fresán–Kowalski** |
| 3 Gauss angles | **Katz**; **Antonio Rojas-León** |
| 4 Salié moments | **Fouvry / Michel / Kowalski**; Ricotta–Royer |
| 5 Mixed sums | **Katz**; Sperber; Fu–Wan |
| 6 Protocol | (unchanged) ABF / Haböck / Chai–Fan — different face |

### Confirmed absences

| Item | Status |
|---|---|
| Explicit theorem: distinct \(C3_J\) near-orthogonal at \(\sqrt{p-1}\) below CS | **[NOT FOUND]** |
| Cited linearization of odd-\(j\) \(M_j\) to rank-1 via FF \({}_2F_1\) | **[NOT FOUND]** (Evans–Greene = candidate) |
| Moment table \(\sum_t\|T|^{2k}\) for \(T(t)=\sum\eta(a)\psi(ta^2+a)\), \(k\le 4\) | **[NOT FOUND]** as package |
| Katz mixed-sum theorem covering \(W\) verbatim | **[NOT FOUND]** (corollary needed) |
| FRI soundness conditional on structured lists (2026) | **[NOT FOUND]** |
