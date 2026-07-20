# Lit sweep #22: joint \((P,Q)\) — incomplete quadratic sums & quadratic twists

*2026-07-20. Object.* \(p\) prime, \(\mu_n\le\mathbb F_p^\times\), \(n=2^v\approx\sqrt p\), \(\lambda\) the
order-2 character on \(\mu_n\) (trivial on \(\mu_n^2\)). For \((t,u)\in\mathbb F_p^2\):
\[
P(t,u)=\sum_{a\in\mu_n}e_p(ta+ua^2),\qquad
Q(t,u)=\sum_{a\in\mu_n}\lambda(a)\,e_p(ta+ua^2).
\]
Individually \(|P|,|Q|\) admit OSV power saving (arXiv:2211.07739; fetch note). Ask: joint
\((P,Q)\) as \((t,u)\) varies — five items below.

*Cross-links:* Sweeps [#13](lit_sweep13_growing_w_monodromy_V.md),
[#15](lit_sweep15_assembly_hypergeometric_Mellin.md),
[#16](lit_sweep16_CE_FKM_largesieve.md),
[#19](lit_sweep19_cross_domain_R3_moment.md),
[#20](lit_sweep20_pointwise_FF_circle_annulus.md),
[#21](lit_sweep21_signed_largesieve.md);
[signed_skewness_attack.md](signed_skewness_attack.md);
[A0_is_katz_tiep_family.md](A0_is_katz_tiep_family.md).

---

## Headline

| # | Ask | Verdict |
|---|---|---|
| 1 | Joint equidistribution / Goursat independence of \((\mathcal F,\mathcal F\otimes\mathcal L_\chi)\) ⇒ joint moments of incomplete \((P,Q)\) | **Partial FOUND** (full-field / full-character Mellin); **[NOT FOUND]** for incomplete sums over \(\mu_n\sim\sqrt p\) |
| 2 | Sixth+ moments Gaussian (\(k!\,s^k\)) for \(\sum_{a\in H}e_p(f(a))\), \(H\sim\sqrt p\) | **[NOT FOUND]** (4th-ish energy yes; 6th Gaussian no) |
| 3 | Joint phases of a Salié sum and its quadratic twist / sign correlations | **[NOT FOUND]** (individual Salié equidistribution FOUND; joint twist **[NOT FOUND]**; subgroup Salié **[NOT FOUND]**) |
| 4 | \(E(\Gamma^2)=E(\Gamma)/8\cdot(1+o(1))\) or \(R_3\) analogue with \(1_{\Gamma^2}=(1+\lambda)/2\) | **[NOT FOUND]** (Sweep #21 confirmed) |
| 5 | Almost-orthogonality \(\sum_{t,u}f(P)g(Q)\) for odd \(f,g\), or mixed \(\sum P^3\overline Q^3\), beyond CS+individual | **[NOT FOUND]** |

Net: geometric joint Sato–Tate for **complete** Mellin pairs \((\mathcal F,\mathcal F\otimes\mathcal L_\chi)\) is classical
(Katz C&E / FKM Goursat); nothing packages the **incomplete** pair \((P,Q)\) over
\(\mu_n\sim\sqrt p\), nor the signed ⅛-rung energy comparison.

---

## Item 1 — Joint equidistribution of a sum and its character twist

### 1A. Katz C&E — Mellin / Tannakian (full character group)

**Cite.** N. M. Katz, *Convolution and Equidistribution*, Annals of Math. Studies **180**
(2012); *Gauss Sums, Kloosterman Sums, and Monodromy Groups* (1988).

**Statement (shape).** For a geometrically irreducible perverse sheaf \(M\) on \(\mathbb G_m\)
satisfying **P** (no Kummer sub/quotient), Mellin transforms
\(S(M,k,\chi)=\sum_{x\in k^\times}t_M(x)\chi(x)\) equidistribute w.r.t. Trace pushforward of Haar
on a compact form of the geometric monodromy group, as \(\chi\) runs over **all** good
characters of \(k^\times\) (and extensions \(k_n\)).

**Kummer autoequivalence.** \(M\mapsto M\otimes\mathcal L_\chi\) is a Tannakian autoequivalence of
the **P**-category. Joint laws for several Mellin transforms follow from the monodromy of
a tensor / convolution product, via Goursat–Kolchin–Ribet when the factors are
geometrically independent.

**Range.** Full multiplicative group (or all characters); \(q\to\infty\). **Not** incomplete
sums over a fixed subgroup of size \(\sqrt p\).

**Method.** Monodromy / Tannakian / Deligne RH.

### 1B. Forey–Fresán–Kowalski — arithmetic Fourier transforms

**Cite.** A. Forey, J. Fresán, E. Kowalski, arXiv:2109.11961.

**Statement.** Equidistribution on average of \(S(M,\chi;k_n)\) over **full** character groups
of \(G(k_n)\) for connected commutative \(G\).

**Transfer.** Same limitation as C&E: full character average, not coset of size \(\sqrt p\),
not incomplete \(\mu_n\)-sums. (Sweep #16 Strand 1.)

### 1C. FKM — sums of products / Goursat for twists

**Cite.** É. Fouvry, E. Kowalski, Ph. Michel, *A study in sums of products*, Phil. Trans. R.
Soc. A **373** (2015); arXiv:1405.2293. Also *Algebraic twists…*, GAFA 2015;
bilinear Kloosterman forms (Annals / related).

**Statement (Cor. 1.6 shape).** For bountiful sheaf \(\mathcal F\) of conductor \(c\), \(k\)-fold
products of \(\mathrm{PGL}_2\)-translates of the trace function have square-root cancellation
with \(C=C(k,c)\) **independent of character order**, under Goursat / “normal tuple”
hypotheses.

**Joint \((\mathcal F,\mathcal F\otimes\mathcal L_\chi)\).** Standard input: if \(\mathcal F\) and
\(\mathcal F\otimes\mathcal L_\chi\) are not geometrically isomorphic (and satisfy bountiful /
generous criteria), GKR gives product monodromy \(\approx G\times G\), hence asymptotic
independence of their trace functions when summed over the **full** \(\mathbb F_p\).

**Uniformity in twist.** Conductor of \(\mathcal F\otimes\mathcal L_\chi\) stays \(O(c)\) as the
order of \(\chi\) grows — the right shape for Kummer twists. Corpus uses this for Layer 1
(FKM Prop 1.1 + Katz–Tiep); see [lit_sweep16_validation_fkm_fit.md](lit_sweep16_validation_fkm_fit.md).

**Transfer to \((P,Q)\).** \(P,Q\) are **incomplete** Weil sums over \(\mu_n\), not full-field
traces of a fixed sheaf as the point varies. Completing \(P\) to a full sum replaces
\(\mathbf 1_{\mu_n}\) by a character average of length \(d=(p-1)/n\sim\sqrt p\) — exactly the
coset-Mellin regime Sweep #16 flagged **[NOT FOUND]**.

### 1D. Katz–Tiep 2021–2025

**Cite.** N. M. Katz, P. H. Tiep, *Monodromy groups of Kloosterman and hypergeometric
sheaves*, GAFA / Condensed Math.; *Exponential Sums, Hypergeometric Sheaves, and
Monodromy Groups* (PUP 2025); *Moments, Exponential Sums, and Monodromy Groups*,
Forum Math. Sigma **13** (2025); *Multiplicative character sums and Kloosterman sheaves*,
J. Algebra **684** (2025).

**Statement.** Determine \(G_{\mathrm{geom}}\) for broad families (incl. type \((2,1)\)
hypergeometrics \(F(2,1,\chi)\)); \((S+)\) criterion; dense open for multi-parameter families
with fixed monodromy. Corpus: \(G^\circ_{\mathrm{geom}}(F(2,1,\chi))=\mathrm{SL}_2\) for \(p>5\)
([A0_is_katz_tiep_family.md](A0_is_katz_tiep_family.md)).

**Transfer.** Supplies monodromy for **one** Kummer-twisted rank-2 sheaf (and tensors under
GKR). Does **not** prove joint laws for the incomplete pair \((P,Q)\) over \(\mu_n\).

### 1E. 2024–2026: robust GKR / bilinear trace forms

**Cite.** e.g. arXiv:2511.09459 (*Bilinear forms with trace functions*) — soft stratification
+ robust Goursat–Kolchin–Ribet for sums of products under qualitative monodromy hypotheses
(including some finite monodromy).

**Transfer.** Strengthens FKM-style absolute cancellation for full-field traces; still not
incomplete \(\mu_n\) joint \((P,Q)\).

### Item 1 [NOT FOUND] ledger

- Joint Sato–Tate / independence for **incomplete** \((P,Q)\) over \(\mu_n\sim\sqrt p\):
  **[NOT FOUND]**.
- Quantitative Weyl bounds for joint moments
  \(\mathbb E[P^a\overline P^b Q^c\overline Q^d]\) in that regime: **[NOT FOUND]**
  (beyond what absolute OSV + Cauchy–Schwarz give).
- Equidistribution of Mellin along a **character coset of size \(\sim\sqrt p\)**:
  **[NOT FOUND]** (Sweep #16 / #20).

**What is FOUND:** full-field / full-character joint laws for \((\mathcal F,\mathcal F\otimes\mathcal L_\chi)\)
via Katz C&E + FKM Goursat, with twist-uniform conductor.

---

## Item 2 — Sixth+ moment Gaussianity over subgroups \(|H|\approx\sqrt p\)

### 2A. Mansfield–Mudgal — quadratic Vinogradov (best published \(w=2\))

**Cite.** S. Mansfield, A. Mudgal, *A quadratic Vinogradov mean value theorem in finite
fields*, Q. J. Math. (2024); arXiv:2310.02950.

**Statement.** For \(A\subseteq\mathbb F_p\), \(|A|\ll p^{1/2}\), \(s\ge 3\),
\[
J_s(A)\ll |A|^{2s-2-1/9}
\]
(quadratic mean value / energy-type). At prize size, power saving past diagonal but **not**
the Gaussian \(D_k+N_k\) with \(D_k\sim k!\,|A|^k\).

**Method.** Additive combinatorics / decoupling-adjacent.

### 2B. Shkredov / MRSS — \(E_2\), \(E_3\), \(T_3\) (not Gaussian CLT)

**Cite.** MRSS JTNB 2019; Shkredov FFA 30 (2014) Prop 18 (Sweep #20 / fetch).

**Statement.** Absolute / asymptotic control of additive \(E(\Gamma)\), \(\mathsf E_3(\Gamma)\) for
\(p^{1/2}\ll|\Gamma|\ll p^{3/4}\). Sixth **additive** moment, not
\(\frac1{p^2}\sum_{t,u}|P(t,u)|^6\sim 6!\,n^3\).

### 2C. OSV — uses 6th moment as **input**, not Gaussian output

**Cite.** arXiv:2211.07739. Needs strong \(Q_3(\mathbf n;\mathcal G)\) (6-fold diagonal
systems) to bound pointwise \(S(\mathcal G;f)\); does not prove
\(\mathbb E|P|^{2k}\sim k!\,n^k\).

### 2D. Perret-Gentil — short-sum CLT (intervals)

**Cite.** C. Perret-Gentil, *Gaussian distribution of short sums of trace functions…*,
Math. Proc. Camb. Phil. Soc. **163** (2017); arXiv:1609.09334.

**Statement.** Short **interval** sums of \(\ell\)-adic traces, origin varies:
asymptotically Gaussian; quantitative moments via random-matrix monodromy (Lamzouri-style).
All moments \(k\) accessible in the limit under monodromy hypotheses; rates from moment
comparison.

**Range.** \(\log|I|=o(\log q)\); intervals, **not** multiplicative subgroups of size
\(\sqrt p\).

**Method.** Monodromy random walks / method of moments.

**Transfer.** Wrong base set. No published CLT for
\(\sum_{a\in\mu_n}e_p(ta+ua^2)\) as \((t,u)\) varies with \(n\sim\sqrt p\).

### 2E. “Moments of moments”

Kloosterman symmetric-power moments (Evans / Fresán–Sabbah–Yu / Broadhurst–Roberts) and
zeta moments-of-moments (Fyodorov–Keating) are **wrong objects** (full Kloosterman sheaf
moments, or \(\zeta\) on the critical line) — not incomplete subgroup sums on \(\mathbb F_p\).

### Item 2 [NOT FOUND]

- \(M_k\) matching complex-Gaussian \(k!\,s^k\) for \(k\ge 3\) for incomplete sums over
  \(H\sim\sqrt p\): **[NOT FOUND]**.
- Vinogradov \(J_{s,k}(\mu_n)\) reaching \(D_k+N_k\) at \(s\sim\sqrt p\), \(w\ge 2\), \(k\ge 3\):
  **[NOT FOUND]** (Sweep #13).
- Perret-Gentil-type CLT with rates for subgroup sums: **[NOT FOUND]**.

---

## Item 3 — Salié phases / joint twist structure

### 3A. Classical evaluation & individual equidistribution — FOUND

**Cite.** H. Salié (1932): closed form
\(T(a,b;p)=g\cdot\sum_{y^2=4ab}e_p(y)\), hence \(|T|\le 2\sqrt p\).

**Cite.** Duke–Friedlander–Iwaniec, *Equidistribution of roots of a quadratic congruence…*,
Ann. Math. **141** (1995); Tóth; Shparlinski-type discrepancy results.

**Statement.** Angles of Salié sums \(K_2(m,n;p)\) equidistribute in \([0,\pi]\) (Haar /
Sato–Tate for the associated \(e^{i\theta}+e^{-i\theta}\)) when \(p\) varies with \(mn\) a
residue, or when \((m,n)\) vary in large sets with many quadratic-residue products.

**Method.** Equidistribution of quadratic roots / spectral / automorphic (first moments:
Ricotta–Royer arXiv:1107.5282).

### 3B. Modern Salié bilinears / energies (2020–2026) — FOUND, wrong joint object

**Cite.** Dunn–Kerr–Shparlinski–Zaharescu, *Bilinear forms in Weyl sums for modular square
roots…*, arXiv:1908.10143; Shkredov–Shparlinski–Zaharescu, *Energy bounds for modular
roots…*, JIMJ **24** (2025); Shparlinski–Xiao, *Shifted bilinear sums of Salié sums…*,
arXiv:2601.10113; Dunn–Zaharescu twisted second moments of half-integral weight
\(L\)-functions (JEMS 2025).

**Statement.** Power-saving bounds on bilinear forms in Salié sums / modular square roots;
applications to equidistribution of \(\sqrt{\mathrm{primes}}\bmod q\) and moments of
half-integral weight \(L\)-functions.

**Transfer.** Correlations between **different** Salié parameters \((m,n)\), not the joint
phase of a **fixed** Salié-type sum and its quadratic-character twist as incomplete sums
over \(\mu_n\).

### 3C. Subgroup-restricted Salié — [NOT FOUND]

Confirmed Sweep #19 §A2: no evaluation / moment theory for
\(\sum_{x\in H}\lambda(x)e_p(ax+b/x)\) with proper multiplicative \(H\).

### 3D. Joint phases of a sum and its twist — [NOT FOUND]

No theorem of the form: the pair of angles
\((\theta(P),\theta(Q))\) (or \(\mathrm{sign}(P),\mathrm{sign}(Q)\) when real) is
equidistributed in \([0,\pi]^2\) (or \(\{\pm1\}^2\)) with product Sato–Tate measure, for
incomplete quadratic sums over \(\mu_n\sim\sqrt p\).

Katz Salié equidistribution is for the **full** Salié sheaf as parameters vary — one
marginal, not a \((P,Q)\) pair over a subgroup.

### Item 3 [NOT FOUND] ledger

- Joint phases / sign correlation of a Salié-type sum and its quadratic twist:
  **[NOT FOUND]**.
- Subgroup-restricted Salié: **[NOT FOUND]**.

---

## Item 4 — Signed comparison \(E(\Gamma^2)\) vs \(E(\Gamma)\)

**Already Sweep #21.** Restated for this ask:

| Claim | Status |
|---|---|
| Absolute \(E(\Gamma)\), \(E(\Gamma^2)\) separately | **[FOUND]** (MRSS, HBK, Shkredov) |
| \(E(\Gamma^2)=\tfrac18 E(\Gamma)\,(1+o(1))\) | **[NOT FOUND]** |
| Same for Vinogradov \(R_3(\Gamma^2)\) vs \(R_3(\Gamma)\) | **[NOT FOUND]** / programme **[OPEN]** |
| FF analogue of the ⅛-rung | **[NOT FOUND]** (KR/Sawin are full-family variances) |
| Twisted decomposition \(1_{\Gamma^2}=(1+\lambda)/2\) used to **prove** cancellation of nontrivial twists | Identity **[FOUND]** (elementary); cancellation theorem **[NOT FOUND]** |

**Method gap.** Absolute tools (Stepanov, sum-product, Schatten operators, OSV) are
sign-blind (Sweep #21).

---

## Item 5 — Almost-orthogonality of joint phases / mixed moments

### Target statements

For odd test functions \(f,g\) (e.g. \(f(z)=z^3\), \(g(w)=\overline w^3\)):
\[
\sum_{t,u}f\bigl(P(t,u)\bigr)\,g\bigl(Q(t,u)\bigr)
\quad\text{or}\quad
\sum_{t,u}P^3\,\overline Q^3,
\]
with saving past Cauchy–Schwarz + individual OSV bounds
\(\lvert P\rvert,\lvert Q\rvert\ll n\,p^{-1/54}\).

### Status

**[NOT FOUND]** as a published theorem for this pair.

**Closest adjacent:**
- FKM sums-of-products: full-field traces, not \((P,Q)\).
- Absolute mixed moments of Kloosterman/Salié over the **full** field (Fu–Wan, Evans,
  Garcia–Todd 6th moment of Kloosterman) — wrong summation domain (Sweep #19 §A3).
- Programme measurements: phases of twist classes equidistribute / cancel
  ([signed_skewness_attack.md](signed_skewness_attack.md)) — **[MEASURED]**, not a theorem.

Cauchy–Schwarz + OSV gives only
\[
\Bigl|\sum_{t,u}P^3\overline Q^3\Bigr|
\le\Bigl(\sum|P|^6\Bigr)^{1/2}\Bigl(\sum|Q|^6\Bigr)^{1/2},
\]
which is the **unsigned** sixth-moment wall (Target E / \(R_3\)), not signed cancellation.

---

## Method map (one-liners)

| Hit | Method |
|---|---|
| Katz C&E / FFK Mellin | Monodromy / Tannakian / Deligne |
| FKM sums-of-products | Goursat–Kolchin–Ribet + Deligne |
| Katz–Tiep monodromy | Group theory \((S+)\) + AG |
| Mansfield–Mudgal \(J_s\) | Additive combinatorics |
| Shkredov \(E_3\) / \(M(\Gamma)\) | Spectral operators / Stepanov intersections |
| OSV Weil-over-subgroup | AG irreducibility + Bourgain induction |
| Perret-Gentil CLT | Monodromy random walks (intervals) |
| Salié angle equidistribution | Quadratic-root equidistribution / automorphic |
| Salié bilinears 2020–26 | Additive energy of modular roots / spectral |

---

## Five most actionable references

1. **Katz C&E (AMS 180)** + **FKM arXiv:1405.2293** — joint full-field
   \((\mathcal F,\mathcal F\otimes\mathcal L_\chi)\) independence template (what incomplete
   \((P,Q)\) would need an analogue of).
2. **Katz–Tiep PUP 2025 / Forum Math. Sigma 2025** — monodromy of the rank-2 twist family.
3. **Mansfield–Mudgal arXiv:2310.02950** — best subgroup Vinogradov at \(\sqrt p\) (still
   short of Gaussian 6th).
4. **Perret-Gentil arXiv:1609.09334** — only published higher-moment Gaussian CLT for
   incomplete sums (intervals, not subgroups).
5. **Shparlinski–Xiao arXiv:2601.10113** / **SSZ JIMJ 2025** — latest Salié bilinear /
   energy tech (absolute correlations, not \((P,Q)\) joint phases).

## Expert contacts

| Item | Contact |
|---|---|
| 1 Joint Mellin / Goursat | Katz, Tiep, Kowalski, Michel, Fresán |
| 2 Subgroup moments / CLT | Mudgal, Shkredov, Perret-Gentil, Sawin |
| 3 Salié phases | Shparlinski, Zaharescu, Kerr, Dunn, Xi |
| 4–5 Signed rung / mixed moments | Shkredov, Kowalski (no published tool) |

---

## Net for the programme

The geometric engine for **independence of a sheaf and its quadratic twist** exists in the
**complete / full-character** world (Item 1 FOUND). The programme’s \((P,Q)\) lives in the
**incomplete \(\mu_n\sim\sqrt p\)** world, where:

- individual bounds exist (OSV),
- joint equidistribution, Gaussian 6th moments, joint Salié-twist phases, the ⅛ energy
  comparison, and mixed-moment almost-orthogonality are all **[NOT FOUND]**.

This matches Sweeps #16 (coset Mellin), #19 (subgroup Salié gap), #21 (signed LS gap): the
⅛-rung / signed \((P,Q)\) cancellation remains an external literature hole.
