# Focused recon: Erdős–Littlewood–Offord anticoncentration over \(\mathbb F_p\) for signed sums of roots of unity, and joint decorrelation

*2026-07-19. Narrow follow-up to lit sweeps #5–#9. Object:*
\[
N(T,z)=\#\{\varepsilon\in\{\pm1\}^T:\textstyle\sum_{j\in T}\varepsilon_j r_j\equiv z\pmod p\},
\]
*with \(\{r_j\}_{j\in T}\) distinct coset reps of \(\pm\) pairs in \(\mu_s\subset\mathbb F_p^\times\), \(s=2^v\mid(p-1)\). Target at \(s\sim\sqrt{p}\), \(|T|\le\Theta(s)\):*
\[
\max_z N(T,z)\le\mathrm{poly}(|T|)\cdot\frac{2^{|T|}}{p}
\]
*for generic \(T\), plus a classification of exceptional “sign condensates”, plus a joint / bilinear form with a second folded linear constraint.*

**Count vs probability.** Throughout, \(\rho(T):=\max_z N(T,z)/2^{|T|}\). Target is the **count** \(\max N\le\mathrm{poly}\cdot 2^{|T|}/p\), equivalently \(\rho\le\mathrm{poly}/p\). Classical LO statements are usually probability bounds; multiply by \(2^{|T|}\) for the fiber count.

---

## Ranked results (most relevant first)

### 1. Halász over \(\mathbb F_p\) — annealed main term + structure error

**Cite.** Asaf Ferber, Vishesh Jain, Kyle Luh, Wojciech Samotij, *On the counting problem in inverse Littlewood–Offord theory*, J. Lond. Math. Soc. **103** (2021) 1334–1362; arXiv:1904.10425. Adaptation of G. Halász, *Estimates for the concentration function of combinatorial number theory and probability*, Period. Math. Hungar. **8** (1977) 197–211.

**Exact statement (Thm 1.4).** Odd prime \(p\), \(\boldsymbol a\in\mathbb F_p^n\setminus\{\boldsymbol 0\}\), \(k\ge 0\), \(M>0\) with \(30M\le|\mathrm{supp}(\boldsymbol a)|\) and \(80kM\le n\). Let \(R_k(\boldsymbol a)\) be the number of solutions of \(\pm a_{i_1}\pm\cdots\pm a_{i_{2k}}=0\) in \(\mathbb F_p\) (repetitions allowed). Then
\[
\rho_{\mathbb F_p}(\boldsymbol a)\le\frac1p+\frac{C\,R_k(\boldsymbol a)}{2^{2k}n^{2k}M^{1/2}}+e^{-M}.
\]

**Fourier / character form (exact identity).** With additive characters \(e_p(\xi\cdot)=\exp(2\pi i\xi\cdot/p)\),
\[
\frac{N(T,z)}{2^{|T|}}=\frac1p\sum_{\xi\in\mathbb F_p}e_p(-\xi z)\prod_{j\in T}\cos\Bigl(\frac{2\pi\xi r_j}{p}\Bigr),
\]
hence
\[
\max_z N(T,z)\le\frac{2^{|T|}}{p}\Biggl(1+\sum_{\xi\neq 0}\prod_{j\in T}\Bigl|\cos\Bigl(\frac{2\pi\xi r_j}{p}\Bigr)\Bigr|\Biggr).
\]
Halász’s \(R_k\) term is a packaged bound on this character-sum error (via moments of the recurrence set).

**Hypotheses / regime.** Applies for **any** nonzero coeffs in \(\mathbb F_p\), including \(a_j=r_j\in\mu_s\). At \(n=|T|=\Theta(s)=\Theta(\sqrt p)\), choose e.g. \(M=n^{\Theta(1)}\) (within the allowed range for fixed/mild \(k\)).

**Exponent for our object.** Gives annealed \(\frac{2^n}{p}\) **plus** an additive-structure penalty. Closes \(\rho\le\mathrm{poly}(n)/p\) **iff** \(R_k(\boldsymbol a)\ll\mathrm{poly}(n)\,n^{2k}/p\) (near-random additive energy of signed \(2k\)-tuples). Does **not** automatically give annealed for every \(T\subseteq\mu_s\).

**Subgroup coeffs — help or hurt?** Multiplicative structure of \(\{r_j\}\subset\mu_s\) tends to **help** anticoncentration: \(R_k\) is controlled by additive energies of subsets of \(\mu_s\), and at \(s\sim\sqrt p\) one has near-annealed \(E^+(\mu_s)\) (Murphy–Rudnev–Shkredov–Shteinikov, J. Théor. Nombres Bordeaux **31** (2019); Heath–Brown–Konyagin, Q. J. Math. **51** (2000) — cf. sweeps #7–#8). That suggests generic \(T\) have small Halász error. It does **not** by itself upgrade the Halász remainder to a published uniform bound \(\rho\le\mathrm{poly}/p\) for all \(|T|=\Theta(s)\). Extreme additive structure (short GAP) **hurts** — large \(R_k\), large \(\rho\).

**Verdict.** **partial / closes sign layer off structured exceptional sets** — best published \(\mathbb F_p\) tool shaped like the target; annealed only when \(R_k\) is near-random.

---

### 2. Classical Erdős / Sárközy–Szemerédi / Halász (\(\mathbb Z\) or torsion-free) — wrong scale for annealed

**Cites.**
- P. Erdős, *On a lemma of Littlewood and Offord*, Bull. Amer. Math. Soc. **51** (1945) 898–902: \(\rho\le\binom{n}{\lfloor n/2\rfloor}/2^n=O(n^{-1/2})\) for nonzero \(a_j\).
- A. Sárközy & E. Szemerédi, *Über ein Problem von Erdős und Moser*, Acta Arith. **11** (1965) 205–208: distinct \(a_j\Rightarrow\rho=O(n^{-3/2})\).
- Halász (1977), as above: \(\rho\le C\sqrt k\,R_k/(2^{2k}n^{2k+1/2})+e^{-n/\max\{k,C\}}\) over \(\mathbb Z\).

**Exponent at \(n=\Theta(\sqrt p)\).** Erdős: \(\rho=O(n^{-1/2})=O(p^{-1/4})\), count \(O(2^n/n^{1/2})\). Annealed target is \(2^n/p=2^n/n^2\). Gap: factor \(\asymp n^{3/2}=p^{3/4}\). Distinct / Sárközy–Szemerédi: \(O(n^{-3/2})=O(p^{-3/4})\), still short of \(1/p\) by factor \(\asymp n^{1/2}=p^{1/4}\).

**\(\mathbb F_p\) caveat.** These are \(\mathbb Z\)-bounds (or torsion-free). Over \(\mathbb F_p\) the pigeonhole floor is \(1/p\); the Erdős \(n^{-1/2}\) bound is **weaker** than \(1/p\) whenever \(n\ll p\), and does not see the field size.

**Verdict.** **probability-only / wrong exponent** — does not reach \(\mathrm{poly}\cdot 2^n/p\) at \(|T|=\Theta(s)\).

---

### 3. Inverse Littlewood–Offord — sign condensate = GAP / Bohr structure

**Cites.**
- Terence Tao & Van Vu, *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*, Ann. of Math. **169** (2009) 595–632.
- Hoi Nguyen & Van Vu, *Optimal inverse Littlewood–Offord theorems*, Adv. Math. **226** (2011) 5298–5319 (Thm 2.1 / journal Thm 1.3): if \(\rho(\boldsymbol a)\ge n^{-C}\) over \(\mathbb Z\), then all but \(\varepsilon n\) coordinates lie in a proper symmetric GAP \(Q\) of rank \(r=O_{C,\varepsilon}(1)\) and \(|Q|=O_{C,\varepsilon}(1/(\rho\,n^{r/2}))\).
- Hoi Nguyen & Melanie Matchett Wood, *Random integral matrices: universality of surjectivity and the cokernel*, Invent. Math. **228** (2022) 1–76, **Theorem 7.3** (inverse Erdős–LO over \(\mathbb Z/p\mathbb Z\)): for \(p\gg n^{C}\), \(\alpha_n\)-balanced iid coeffs, if \(\rho(w)\ge n^{-C}\) then a proper symmetric GAP \(Q\subset\mathbb F_p\) of rank \(O_{C,\varepsilon}(1)\) contains all but \(n_0\) coordinates, with
  \[
  |Q|\le\max\bigl\{1,\,O_{C,\varepsilon}\bigl(\rho(w)^{-1}/(\alpha_n n_0)^{r/2}\bigr)\bigr\}.
  \]
- Matthew Kwan & Lisa Sauermann, *An algebraic inverse theorem for the quadratic Littlewood–Offord problem*, arXiv:1909.02089 / related Compositio work: **quadratic** inverse (low-rank forms), not linear sign sums on subgroups.

**Application to \(T\subseteq\mu_s\).** “Sign condensate” = supports where \(\rho(T)\gg\mathrm{poly}(|T|)/p\), hence (by Nguyen–Wood) \(\{r_j\}\) mostly lie in a low-rank GAP/Bohr set of \(\mathbb F_p\). Heuristically, \(|\mu_s\cap Q|\) for short proper GAPs is tiny (sum-product / Stepanov philosophy; MRSS energy), so large condensates at \(|T|=\Theta(s)\) should be rare.

**Poly-count of exceptional \(T\)?** **[NOT FOUND]** as a published enumeration of \(T\subseteq\mu_s\) with \(\{r_j\}\) in a small GAP. Inverse LO classifies **coefficient vectors**, not the number of subgroup-supported exceptions. Threshold subtlety: annealed \(\rho\sim 1/p=n^{-2}\) sits at the edge of the \(n^{-C}\) scale (\(C=2\)); forcing *small* \(|Q|\) needs \(\rho\) substantially larger than \(1/p\) (Erdős-scale or worse).

**Verdict.** **partial / structural characterization** — defines the condensate shape (GAP); does **not** deliver a poly-count of bad \(T\subset\mu_s\), nor a uniform annealed bound for all \(T\).

---

### 4. Finite-field / cyclic-group LO variants (signed or subset-sum) — not annealed at \(n=\Theta(\sqrt p)\)

**Requested cite.** Le Anh Vinh, *The Littlewood–Offord problem in finite fields* — **[NOT FOUND]** (no matching title / arXiv / OpenAlex / Crossref hit under that name or under Vinh+Littlewood–Offord; Vinh’s published FF work is incidence / distance / expander, not LO).

**Closest published \(\mathbb F_p\) / \(\mathbb Z_p\) anticoncentration.**
- Ferber–Jain–Luh–Samotij Halász-\(\mathbb F_p\) (item 1) — best match for **signed** sums.
- Huy Tuan Pham & Lisa Sauermann, *On Graham’s rearrangement conjecture*, arXiv:2602.15797, **Thm 1.3**: for \(S\subseteq\mathbb Z_p\), \(C\log|S|\le m\le 10^{-3}|S|/\log|S|\), random size-\(m\) subset \(R\subseteq S\),
  \[
  \max_z\mathbb P[\Sigma(R)=z]\le\frac1p+\frac{C}{|S|\sqrt m}.
  \]
  **Different model** (fixed-cardinality subset sums, not Rademacher signs). At \(|S|\sim\sqrt p\), \(m=\Theta(|S|)\), error \(\asymp 1/(|S|\sqrt m)\asymp p^{-3/4}\), count-scale still short of annealed \(1/p\) by \(\asymp p^{1/4}\). Cor. 1.4 similar with \(\sqrt{\log|S|}\).
- V. F. Lev; Vaughan–Wooley; Griggs; Juškevičius–Semetulskis — cyclic / \(\{0,v_i\}\) variants (see Costa, arXiv:2602.16595 survey). Bounds of shape \(O(1/(n\sqrt\ell))\) or Lev-type asymptotics for large \(\ell\); none give uniform signed \(\rho\le\mathrm{poly}/p\) at \(n=\Theta(\sqrt p)\).

**Verdict.** **partial / probability** — Pham–Sauermann reaches \(1/p+O(p^{-3/4})\) for subset sums; **not** the signed \(\mu_s\) fiber count at annealed scale. Vinh title as stated: **[NOT FOUND]**.

---

### 5. Coefficients in a multiplicative subgroup / roots of unity — philosophy only

**Sum-product / energy inputs (not LO theorems).**
- J. Bourgain & M. Z. Garaev, *On a variant of sum-product estimates and explicit exponential sum bounds in \(\mathbb F_p\)*, Math. Proc. Cambridge Phil. Soc. **146** (2009) 1–21.
- I. D. Shkredov (and MRSS as above): additive energy of multiplicative subgroups.
- Philosophy: multiplicative structure \(\Rightarrow\) additive unstructure \(\Rightarrow\) small \(R_k\) \(\Rightarrow\) Halász anticoncentration.

**Dedicated theorem.** Bound \(\max_z N(T,z)\le\mathrm{poly}(|T|)\,2^{|T|}/p\) for all (or generic) \(T\subseteq\mu_s\) at \(s\sim\sqrt p\), \(|T|=\Theta(s)\): **[NOT FOUND]**.

**Verdict.** **not applicable as a theorem** — supports the heuristic that generic subgroup supports are good; no published roots-of-unity LO.

---

### 6. Bilinear / joint / multilinear LO — wrong setting for fold decorrelation

**Cites.**
- Kevin Costello, Terence Tao, Van Vu, *Random symmetric matrices are almost surely nonsingular*, Duke Math. J. **135** (2006) 395–413 — quadratic LO for singularity.
- Kevin Costello, *Bilinear and quadratic variants on the Littlewood–Offord problem*, Israel J. Math. **194** (2013) 359–394; arXiv:0902.1538: for bilinear \(x^T Ay\) with Rademacher \(x,y\), concentration \(\gg n^{-1}\) forces near-degeneracy; quadratic with many nonzero coeffs has \(\rho\ll n^{-1/2+o(1)}\).
- Kwan–Sauermann, *Resolution of the quadratic Littlewood–Offord problem*, Compositio Math. **161** (2025) 3089–3139; arXiv:2312.13826: optimal \(O(1/\sqrt m)\) under robust dependence on \(m\) variables — **real** quadratic forms, not two \(\mathbb F_p\)-linear forms on subgroup supports.

**Our joint target.** Bound
\[
\#\{(\varepsilon,\mathrm{config}):\textstyle\sum\varepsilon_j r_j=z_1,\;\sum c_j b_j=z_2\}
\]
decoupling a sign-layer form on \(\mu_s\) from a second linear form on the folded subgroup \(\mu_{s/2}\) (shared / profile-constrained support).

**Status.** **[NOT FOUND]**. Existing bilinear/quadratic LO is over \(\mathbb R\) (or abstract degeneracy), degeneracy = low-rank algebraic forms — not “two additive characters on related multiplicative subgroups.”

**Verdict.** **not applicable** — no published joint anticoncentration for the sign-layer + fold pair.

---

## Regime table (\(s\sim\sqrt p\), \(n=|T|=\Theta(s)\))

| Tool | Bound on \(\rho\) | vs annealed \(1/p\) | Count \(=2^n\rho\) |
|---|---|---|---|
| Annealed target | \(\mathrm{poly}/p\) | — | \(\mathrm{poly}\cdot 2^n/p\) |
| Erdős | \(O(n^{-1/2})=O(p^{-1/4})\) | short by \(p^{3/4}\) | \(O(2^n/n^{1/2})\) |
| Sárközy–Szemerédi (distinct) | \(O(n^{-3/2})=O(p^{-3/4})\) | short by \(p^{1/4}\) | \(O(2^n/n^{3/2})\) |
| Halász-\(\mathbb F_p\) | \(1/p+O(R_k/(n^{2k}M^{1/2}))\) | **annealed iff** \(R_k\) small | annealed + structure |
| Pham–Sauermann (subset sum) | \(1/p+O(1/(s\sqrt m))\) | error \(p^{-3/4}\) | not signed \(N(T,z)\) |
| Inverse LO | structure when \(\rho\ge n^{-C}\) | classifies failures | does not bound all \(T\) |

---

## Explicit [NOT FOUND]

1. **Mod-\(p\) signed LO at \(|T|=\Theta(s)\), \(s\sim\sqrt p\), reaching annealed** \(\max_z N(T,z)\le\mathrm{poly}(|T|)\cdot 2^{|T|}/p\) uniformly (or for all but poly-many \(T\)).
2. **Vinh, *The Littlewood–Offord problem in finite fields*** — no matching publication located.
3. **Roots-of-unity / multiplicative-subgroup-specific anticoncentration** theorem for Rademacher sums \(\sum\varepsilon_j r_j\) with \(r_j\in\mu_s\).
4. **Poly-count of sign condensates** — number of \(T\subseteq\mu_s\) (or coset-rep sets) for which \(\{r_j\}\) lie in a small GAP/Bohr set of \(\mathbb F_p\) with \(\rho(T)\gg\mathrm{poly}/p\).
5. **Joint / bilinear decorrelation** of two subgroup-linear forms (sign layer on \(\mu_s\) + folded constraint on \(\mu_{s/2}\)) over \(\mathbb F_p\).

---

## Bottom line for the sign layer

| Need | Status |
|---|---|
| Fourier identity / Halász-\(\mathbb F_p\) shape | **in hand** (Ferber–Jain–Luh–Samotij Thm 1.4) |
| Classical Erdős-scale bound | **in hand**, **wrong exponent** at \(n\sim\sqrt p\) |
| Annealed for generic \(T\) via small \(R_k\) | **heuristic** from subgroup energy; not a theorem |
| Uniform annealed at \(|T|=\Theta(s)\) | **[NOT FOUND]** |
| Sign-condensate = GAP (inverse LO) | **in hand** (Tao–Vu / Nguyen–Vu / Nguyen–Wood) |
| Poly-count of condensates in \(\mu_s\) | **[NOT FOUND]** |
| Joint sign + fold decorrelation | **[NOT FOUND]** |

**One-line program verdict.** Halász-\(\mathbb F_p\) **partially closes** the sign layer for unstructured supports; classical LO is **probability-only at the wrong scale**; inverse LO **names** the condensate but does not count it; roots-of-unity-specific and joint fold decorrelation remain **[NOT FOUND]**.
