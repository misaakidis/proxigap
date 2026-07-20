# Lit sweep #21: signed / non-positive large sieve & twisted energies

*2026-07-20. Target: machinery that tracks **sign structure** of twisted
cross-terms rather than passing through Schatten / positivity / absolute values.
Programme open lemma: Signed Rung
\(\sum_{\emptyset\neq S\subseteq[6]} R_3^{\lambda_S}(\mu_s)=O(\mathrm{excess}/\log p)\)
(equivalently \(\mathrm{excess}(\mu_{s/2})=(1/8)\,\mathrm{excess}(\mu_s)\,(1+O(1/\log p))\));
see [signed_skewness_attack.md](signed_skewness_attack.md),
[anchored_ladder_field_design.md](anchored_ladder_field_design.md).*

---

## Headline verdict

**[NOT FOUND]** a published signed / non-positive large-sieve or operator inequality
that controls cancellation among quadratic-character-twisted energy / Vinogradov
counts of a multiplicative subgroup \(\Gamma\le\mathbb F_p^\times\) (or of
\(\mu_s\)) in the conductor-scaling regime \(|\Gamma|\sim\sqrt p\).

**Also [NOT FOUND]:** any bound on \(E(\Gamma)-8\,E(\Gamma^2)\) (or analogous
differences of additive energies of a subgroup and its index-2 subgroup of
squares).

Closest published objects are (i) Shkredov’s **weighted** operators \(T^g_A\)
(real even \(g\), but energy applications take \(g\ge 0\) / PSD), (ii) classical
and Kowalski **dual** large sieves (bilinear, but \(\ell^2\)), (iii) absolute
bounds on **character sums** / bilinear forms with Legendre twists over
subgroups, (iv) asymptotic large sieves (main-term formulae still via duality).
None deliver a signed cross-term cancellation of the ⅛-rung shape.

---

## Strand 1 — Shkredov signed / weighted energies & operators

### 1.1 Operator \(T^g_A\) (weighted energy)

**Cite.** I. D. Shkredov, *Some new inequalities in additive combinatorics*,
arXiv:1208.2344; IPAM notes *The additive energy and the eigenvalues*; FFA 30
(2014) / arXiv:1311.5726.

**Setup.** For \(A\subseteq G\) abelian and real even \(g\) (\(g(-x)=g(x)\)),
\[
T^g_A(x,y)=g(x-y)\,A(x)\,A(y).
\]
Hermitian when \(g\) is even. Spectrum \(\mu_1\ge\mu_2\ge\cdots\); variational
principle. For \(\Gamma\)-invariant even \(g\), multiplicative characters on \(\Gamma\)
are eigenfunctions.

**Energy link.** With \(g=A\circ A\ge 0\), \(T\) is positive-semidefinite and
\(\mu_1\ge E(A)/|A|\). Higher energies \(\mathsf E_k\) via Schatten-type traces.

**Transfer.** The formalism *allows* signed \(g\) in principle (any real even
weight). In all published energy / \(M(\Gamma)\) applications, either:
- \(g\ge 0\) (autocorrelation), or
- the argument immediately passes to \(|\widehat\Gamma|\), \(\mathsf E_3=\sum(\Gamma\circ\Gamma)^3\),
  or operator norms / variational lower bounds that are **sign-blind**.

FFA 2014 Remark / (30)–(31): bounds
\(\max_{\xi\neq 0}|\sum\chi(x)e(2\pi i x\xi/p)|\) for characters \(\chi\) on \(\Gamma\),
and \(\sum_\alpha|\widehat\chi_\alpha(x)|^6\le p\,\mathsf E_3(\Gamma)\) — absolute sixth
moments, not signed cancellation between twist classes.

**Verdict.** Weighted-operator technology exists; **signed energy of subgroups
as a theorem controlling \(\sum_\lambda\varepsilon(\lambda)E^\lambda(\Gamma)\)**:
**[NOT FOUND]**.

### 1.2 Macourt–Shkredov–Shparlinski — weighted trilinear sums

**Cite.** S. Macourt, I. D. Shkredov, I. E. Shparlinski, *Multiplicative energy of
shifted subgroups…*, Canad. J. Math.; related trinomial / weighted multilinear
sums.

**Transfer.** Complex / arbitrary weights on trilinear exponential sums over
subgroups — still upper bounds on \(|\sum\alpha\beta\gamma\,e(\cdots)|\), not
signed differences of energies.

---

## Strand 2 — Kowalski / classical large sieve (dual form)

### 2.1 Dual large sieve

**Cite.** E. Kowalski, *The Large Sieve and its Applications* (CUP 2008);
*The principle of the large sieve*, arXiv:math/0610021;
note *On the dual form of the large sieve*
(https://people.math.ethz.ch/~kowalski/dual-large-sieve.pdf).

**Quote (dual form, classical).** \(\Delta\) is any constant such that for
arbitrary \(\beta(q,a)\),
\[
\sum_n\Bigl|\sum_{q}\sum_{a}\beta(q,a)\,e(an/q)\Bigr|^2
\le\Delta\sum_{q,a}|\beta(q,a)|^2
\]
(and multiplicative-character analogues). Equivalently, operator-norm / bilinear
form bound on correlations \(W(\varphi,\varphi')\).

**Transfer.** Duality is the standard path to large-sieve constants. The inequality
is still \(\ell^2\) (squares of absolute values). It does **not** track the sign of
individual twisted cross-terms; conjugating or flipping a character class only
reshuffles the same \(\Delta\).

### 2.2 Asymptotic large sieve

**Cite.** Conrey–Iwaniec / Friedlander–Iwaniec lineage; e.g. asymptotic LSI for
bilinear forms in Dirichlet characters (AIM notes / u14.pdf style).

**Transfer.** Replaces crude upper bounds by **asymptotic main terms + error**.
Still obtained after duality / diagonal extraction; off-diagonal is estimated in
absolute value. Not a signed cancellation theorem for subgroup-twisted energies.

### 2.3 Kowalski Frobenius / trace-function sieves

**Cite.** Kowalski book; FKM / Katz C&E (cf. [lit_sweep16_CE_FKM_largesieve.md](lit_sweep16_CE_FKM_largesieve.md)).

**Transfer.** Powerful for families of sheaves / characters as \(q\to\infty\), but
the sieve constant is again an \(\ell^2\) almost-orthogonality bound. Conductor-scaling
regime \(\#\{\text{sheaves}\}\approx\text{conductor}\) is exactly where Strand 4 of
sweep #16 returned **[NOT FOUND]** for constants independent of \(d\sim\sqrt p\).

**Verdict.** Dual / asymptotic / Frobenius large sieves: **no signed variant**
meeting the programme ask.

---

## Strand 3 — Character / Legendre twists over subgroups (absolute bounds)

These are the closest *signed-looking* published objects: the summands oscillate,
but theorems bound absolute values.

### 3.1 Double character sums over subgroups and intervals

**Cite.** J. Bourgain, M. Z. Garaev, S. V. Konyagin, I. E. Shparlinski, *Double
character sums over subgroups and intervals*, Bull. Austral. Math. Soc. (2014);
arXiv:1401.6611.

**Object.**
\[
S_\chi(a,\mathcal I,\mathcal G)=\sum_{x\in\mathcal I}\sum_{\lambda\in\mathcal G}\chi(x+a\lambda).
\]
Nontrivial for ranges below Burgess / Weil thresholds, using Shkredov additive
energy of \(\mathcal G\).

### 3.2 Shkredov–Volostnov — \(\sum\chi(a+b)\)

**Cite.** I. D. Shkredov, A. S. Volostnov, *Sums of multiplicative characters with
additive convolutions*, Proc. Steklov Inst. Math. **296** (2017); arXiv:1712.09355.

**Object.** \(\sum_{a\in A,\,b\in B}\chi(a+b)\) for arbitrary \(A,B\subseteq\mathbb F_p\),
including near-\(\sqrt p\) sets; Paley-graph applications when \(\chi=(\cdot/p)\).

### 3.3 Shparlinski — bilinear character / exponential sums

**Cite.** I. E. Shparlinski, *On bilinear exponential and character sums with
reciprocals of polynomials*, arXiv:1504.03192; Bag–Shparlinski and later bilinear
modular-square-root sums.

**Transfer.** Oscillating weights \(\chi\), \(e_p\), complex \(\alpha_u\beta_v\) —
always \(|S|\ll\cdots\). No theorem of the form
\[
\sum_{\lambda}\varepsilon(\lambda)\,E^\lambda(\Gamma)\ll |\Gamma|^{2+o(1)}
\]
or signed difference of two energies.

**Verdict.** Rich absolute theory of twisted bilinear forms; **signed energy
cancellation**: **[NOT FOUND]**.

---

## Strand 4 — Green–Tao dual formulations

**Cite.** B. Green, T. Tao, *An inverse theorem for the Gowers \(U^3(G)\) norm*,
Proc. Edinburgh Math. Soc. (2008); later \(U^3\) on all finite abelian groups
(Discrete Analysis 2021+).

**Transfer.** “Dual” here means **dual functions / inverse theorems**: large
\(U^3\) \(\Rightarrow\) correlation with a quadratic phase. The Gowers norms
themselves are built from signed 8-fold averages
\[
\mathbb E_{x,a,b,c}\,f(x)\overline f(x+a)\cdots f(x+a+b+c),
\]
so signs appear internally — but the output is a **norm** (absolute correlation
bound), not a large-sieve inequality for twisted subgroup energies, and not a
comparison \(E(\Gamma)\) vs \(E(\Gamma^2)\).

**Verdict.** Wrong object for the ⅛-rung; **[NOT FOUND]** as a signed LS tool.

---

## Strand 5 — Sawin

**Cite.** W. Sawin, *Square-root cancellation for sums of factorization functions
over short intervals in function fields*, Duke / arXiv:1809.05137; Acta Math. 2024
(squarefree progressions).

**Transfer.** Geometric (étale cohomology / singular locus) square-root cancellation
in \(\mathbb F_q[T]\). Uses geometric monodromy, not a signed large sieve over
\(\mathbb F_p^\times\) subgroups. No number-field transfer to
\(E^\lambda(\mu_s)\) (cf. Sweep #20 Prompt 2).

**Verdict.** **[NOT FOUND]** for the \(\mathbb F_p\) signed-energy ask.

---

## Strand 6 — \(E(\Gamma)-8\,E(\Gamma^2)\) / index-2 twisted energy

### 6.1 What would be needed

For \(\Gamma\le\mathbb F_p^\times\) of even order, \(\Gamma^2=\{\,x^2:x\in\Gamma\,\}\)
is the index-2 subgroup. With Legendre / order-2 character \(\lambda\) trivial on
\(\Gamma^2\),
\[
\mathbf 1_{\Gamma^2}=\tfrac{1+\lambda}{2}\quad\text{on }\Gamma,
\]
and additive energy (or Vinogradov \(R_3\)) of \(\Gamma^2\) expands as an average of
twisted energies of \(\Gamma\). The programme’s ⅛-rung is exactly the claim that
the signed sum of nontrivial twists nearly cancels, leaving
\(\mathrm{excess}(\Gamma^2)\approx\tfrac18\mathrm{excess}(\Gamma)\).

### 6.2 Published status

| Claim | Status |
|---|---|
| Absolute bounds \(E(\Gamma)\), \(E(\Gamma^2)\) separately (MRSS, HBK, Shkredov) | **[FOUND]** |
| Asymptotic \(E_3(\Gamma)\) in the annulus (Shkredov FFA 2014 Prop 18) | **[FOUND]** |
| Bound on \(E(\Gamma)-8\,E(\Gamma^2)\) or \(\bigl|E(\Gamma)-c\,E(\Gamma^2)\bigr|\) | **[NOT FOUND]** |
| Bound on \(\sum_{\lambda\neq 1}E^\lambda(\Gamma)\) with cancellation | **[NOT FOUND]** |
| Same for Vinogradov \(R_3^{\lambda_S}\) twist sum (programme lemma) | **[OPEN]** / **[NOT FOUND]** externally |

Related but different: additive **decomposition** theorems for the set of squares
\(S_2\) (Shkredov; Yip et al. arXiv:2309.10950) — structural, not energy ratios.

---

## Strand 7 — Fringe / non-standard “signed large sieve”

**Cite.** G. Esposito, *A Signed Large–Sieve Inequality for the Prime–Power Log
Lattice…*, Zenodo (2026).

**Transfer.** Claims a signed LS for \(\{\log p^k\}\) in an RKHS, reducing RH to
one inequality. **Not** peer-reviewed number-theory literature on
\(\mathbb F_p^\times\) subgroups; do not bank as a tool for the programme.

---

## Comparison to programme need

| Toolshape | Sign-aware? | Applies to \(\mu_s\) at \(\sqrt p\)? | Closes ⅛-rung? |
|---|---|---|---|
| Shkredov \(T^g\) / \(\mathsf E_k\) / Schatten | No (PSD / absolute) | Yes (energy / \(M\)) | No |
| OSV Weil-over-subgroup | No (pointwise \(\lvert S\rvert\)) | Yes (\(\eta_2=1/54\)) | No |
| Classical / dual / asymptotic LS | No (\(\ell^2\)) | Wrong family / \(d\)-dep. constants | No |
| Absolute \(\chi\)-bilinear over subgroups | Oscillating summands; abs. bound | Partial | No |
| Green–Tao \(U^3\) dual | Norm of signed average | Wrong object | No |
| Sawin FF geometry | Cancellation via cohomology | No NF transfer | No |
| **Signed Rung Lemma** | **Yes (required)** | **Yes** | **[OPEN]** |

---

## Five most actionable references (adjacent, not closing)

1. **Shkredov arXiv:1208.2344 / IPAM notes** — \(T^g_A\) formalism (signed \(g\)
   allowed, unused for cancellation).
2. **Shkredov FFA 30 (2014)** — operator method for \(M(\Gamma)\); character
   absolute sixth moments.
3. **Kowalski dual large sieve note** — dual bilinear form; clarifies what “dual”
   means (still \(\ell^2\)).
4. **Bourgain–Garaev–Konyagin–Shparlinski arXiv:1401.6611** — double character
   sums over subgroups (absolute).
5. **Shkredov–Volostnov arXiv:1712.09355** — \(\sum\chi(a+b)\) near \(\sqrt p\).

## Expert contacts

| Strand | Contact |
|---|---|
| Weighted / operator energies | Shkredov |
| Large sieve dual / asymptotic | Kowalski, Iwaniec |
| Character twists over subgroups | Shparlinski, Garaev, Konyagin |
| \(U^3\) / dual functions | Green, Tao |
| FF geometric cancellation | Sawin |

---

## [NOT FOUND] ledger (exact asks)

1. Signed / non-positive large-sieve inequality tracking twisted cross-term signs
   for character or exponential sums over multiplicative subgroups at
   \(|H|\sim\sqrt p\): **[NOT FOUND]**.
2. Bilinear forms with oscillating weights that bound a **signed sum of energies**
   \(E^\lambda(\Gamma)\), not \(\lvert\sum\rvert\): **[NOT FOUND]**.
3. Large sieve for characters twisted by subgroup indicators with
   conductor-scale family size: **[NOT FOUND]** (cf. Sweep #16 Strand 4).
4. Bound on \(E(\Gamma)-8\,E(\Gamma^2)\) or twisted-energy difference vs index-2
   subgroup: **[NOT FOUND]**.
5. Published theorem equivalent to the Signed Rung Lemma: **[NOT FOUND]**.

**Net.** The corpus standing gap is confirmed: every banked analytic engine
(OSV, Shkredov operators, MRSS, classical LS) is structurally sign-blind at the
⅛-rung. Closing the rung requires a new signed input, not a better absolute bound.
