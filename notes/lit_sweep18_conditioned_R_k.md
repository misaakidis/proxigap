# Lit sweep #18: conditioned signed energy of square-root atoms

*2026-07-20. Prompt from `delta_N_vs_sweeps_10_11.md` §6.*

**Question.** \(p\) prime, \(\mu_h\subset\mathbb F_p^\times\) a \(2\)-power subgroup of order
\(h\sim\sqrt p\), \(r(\cdot)\) a fixed choice of square-root representatives
(\(r(c)^2=c\)). For \(\kappa\ge 3\), average over pairs
\((c,c')\in\mu_h^\kappa\times\mu_h^\kappa\) with \(\sum c_i=\sum c'_i\). Is the
signed additive energy
\[
R_k(\rho)=\#\{\pm\rho_{i_1}\pm\cdots\pm\rho_{i_{2k}}=0\}
\]
of the \(2\kappa\) atoms \(\rho=(r(c_1),\ldots,r(c_\kappa),r(c'_1),\ldots,r(c'_\kappa))\)
bounded on average by its unconstrained value, up to poly factors?

Equivalently: **does conditioning subgroup elements on a fixed sum of squares
inflate the additive energy of their square roots?**

Context: FJLS Halász-\(\mathbb F_p\) (Thm 1.4) reduces \(\delta_N\) to this averaged
\(R_k\); unconditioned subgroup energy is published (MRSS / HBK). Sweeps #10–#11
target harder objects (max / two signed forms).

Four targets: (1) averaged LO; (2) energy under power-sum constraint; (3) post-2024
Shkredov line; (4) square-roots-of-constrained-sets.

Search: arXiv, JLMS, JIMJ, Shkredov/Shparlinski/Kerr/Zaharescu, Samotij pages.

---

## Target 1 — Averaged Littlewood–Offord / FJLS corollaries

### 1.1 Ferber–Jain–Luh–Samotij — Halász over \(\mathbb F_p\) + counting

**Cite.** A. Ferber, V. Jain, K. Luh, W. Samotij, *On the counting problem in inverse
Littlewood–Offord theory*, J. Lond. Math. Soc. **103** (2021) 1334–1362.  
https://arxiv.org/abs/1904.10425 · https://www.math.tau.ac.il/~samotij/papers/counting-LO-revised.pdf

**Quote (Thm 1.4).** Odd prime \(p\), \(\boldsymbol a\in\mathbb F_p^n\setminus\{\boldsymbol 0\}\),
\(30M\le|\mathrm{supp}(\boldsymbol a)|\), \(80kM\le n\):
\[
\rho_{\mathbb F_p}(\boldsymbol a)\le\frac1p+\frac{C\,R_k(\boldsymbol a)}{2^{2k}n^{2k}M^{1/2}}+e^{-M}.
\]

**Quote (Thm 1.7 — counting, not averaging over a structured family).** Bounds the
**number** of vectors \(\boldsymbol a\in\mathbb F_p^n\) (or with support constraints) for which
\(R_k(\boldsymbol a)\) is large — via double counting of signed \(2k\)-tuples. Used to show
that “most” vectors in the ambient cube have small \(\rho\).

**Transfer.** Thm 1.4 is **pointwise** in \(\boldsymbol a\): \(\delta_N\) follows once
\(\mathbb E[R_k(\rho)]\) over the conditioned family is near-random. Thm 1.7 gives an
**ambient** average / count over \(\mathbb F_p^n\), **not** an average over
\(\{(c,c')\in\mu_h^\kappa\times\mu_h^\kappa:\sum c=\sum c'\}\). No stated corollary
“\(\mathbb E_{\boldsymbol a\sim\mathcal F}[R_k(\boldsymbol a)]\ll\cdots\) for a constrained
family \(\mathcal F\subset\mu_h^{2\kappa}\)”.

### 1.2 Related averaged / counting LO (2023–2026)

**Cite.** Various: singularity / cokernel papers citing FJLS (e.g. Ferber–Jain
symmetric matrices; recent cokernel universality arXiv:2601.09704) — use counting
to bound **bad** coefficient vectors in random-matrix models, still ambient / product
measures, not subgroup-sum constraints.

**Cite.** arXiv:2308.04284 — LO-type bounds in \(\mathbb Z_p\) for fixed-cardinality
subsets; not energy of square-root atoms.

### Target 1 [NOT FOUND]

- Averaged Halász / LO corollary for coefficient vectors drawn from a
  **multiplicative subgroup** (or square-root representatives thereof) under a
  **linear constraint on the squares**: **[NOT FOUND]**.
- FJLS statement of \(\mathbb E[R_k]\) over any algebraically constrained family:
  **[NOT FOUND]** (only ambient counting).

---

## Target 2 — Additive energy of subgroups under power-sum / square-sum constraint

### 2.1 Unconstrained baseline (already in corpus)

**Cite.** B. Murphy, M. Rudnev, I. Shkredov, Y. Shteinikov, *On the few products, many
sums problem*, J. Théor. Nombres Bordeaux **31** (2019) 573–602.  
https://arxiv.org/abs/1712.00410

**Quote.** For multiplicative \(\Gamma\subseteq\mathbb F_p^\times\), \(|\Gamma|\le\sqrt p\),
\[
\mathsf{E}(\Gamma)\ll|\Gamma|^{49/20}\log^{1/5}|\Gamma|.
\]

**Cite.** Heath-Brown–Konyagin, Q. J. Math. **51** (2000): \(\mathsf{E}(\Gamma)\ll|\Gamma|^{5/2}\)
for \(|\Gamma|\le p^{2/3}\).

**Transfer.** Controls \(R_k\) for **unconditioned** short tuples from \(\mu_h\) /
\(\{r(c):c\in\mu_h\}\) (the latter is essentially a coset union of a subgroup of
comparable size). Does **not** address conditioning \(\sum c_i=\sum c'_i\).

### 2.2 Higher energies / common energies — still unconstrained partitions

**Cite.** I. D. Shkredov, *An introduction to higher energies and sumsets*,
arXiv:1512.00627; *On common energies and sumsets*, JCTA **213** (2025) 106026
(arXiv:2408.08113); *On common energies and sumsets II*, arXiv:2502.20702.

**Quote (common energy criterion, informal).** Doubling of \(A\) is polynomially
equivalent to a uniform upper bound on \(E(X,Y)\) for large subsets \(X,Y\subseteq A\).

**Transfer.** Partitions of a **fixed** set \(A\); not sampling \(2\kappa\)-tuples from
\(\mu_h\) subject to \(\sum c_i=\sum c'_i\), nor energies of their square roots.

### Target 2 [NOT FOUND]

- Bound on \(\mathbb E\bigl[R_k\bigl(r(c),r(c')\bigr)\bigr]\) (or on
  \(\mathsf{E}^+\) of the atom multiset) averaged over \(\sum c_i=\sum c'_i\) on
  \(\mu_h^\kappa\times\mu_h^\kappa\): **[NOT FOUND]**.
- Any theorem of the form “power-sum level set does not inflate additive energy of
  a multiplicative subgroup / its roots”: **[NOT FOUND]**.

---

## Target 3 — Post-2024 Shkredov / Konyagin / Shparlinski / Murphy–Rudnev line

### 3.1 Kerr–Shkredov–Shparlinski–Zaharescu — energy of modular roots

**Cite.** B. Kerr, I. D. Shkredov, I. E. Shparlinski, A. Zaharescu, *Energy bounds for
modular roots and their applications*, J. Inst. Math. Jussieu (2023).  
https://arxiv.org/abs/2103.09405

**Quote (Def.).** For \(\mathcal N\subseteq\mathbb F_q\) and \(k\ge 1\),
\[
E_k(\mathcal N;q)=\#\{b_1+\cdots+b_2=b_3+\cdots+b_4:\; b_i^k\in\mathcal N\}
\]
— additive energy of the set of \(k\)-th roots of elements of \(\mathcal N\).

**Quote (interval case, improved).** For \(\mathcal N=\{1,\ldots,N\}\) embedded in
\(\mathbb F_q\), nontrivial bounds such as
\[
\mathsf{E}_2(N;j,q)\ll\min\bigl\{N^4/q+N^{5/2},\, N^{7/2}/q^{1/2}+N^{7/3}\bigr\}\,q^{o(1)}
\]
(and further improvements in Thms 1.1–1.4).

**Transfer.** **Closest published object:** energy of **square roots of a set**. But
\(\mathcal N\) is an **interval** (or small-doubling set), not a multiplicative subgroup
of order \(\sqrt p\), and there is **no** conditioning on \(\sum n_i=\mathrm{const}\).
Philosophy matches (roots inherit additive unstructure from multiplicative /
interval structure); the constrained-subgroup lemma is not stated.

### 3.2 Follow-ups (2024–2026)

**Cite.** Shkredov–Shparlinski–Zaharescu average energy for almost all moduli
(SSZ24, cited in arXiv:2503.18009); S. Baier, *On certain bilinear sums with modular
square roots*, Open MIND / arXiv:2601.15448 (2026).

**Transfer.** Continue the modular-roots-of-intervals programme (large sieve for
square moduli, Salié bilinear forms). Still not \(\mu_h\) + square-sum constraint.

### 3.3 Shkredov common energies 2024–2025

**Cite.** arXiv:2408.08113 / JCTA 2025; arXiv:2502.20702. See §2.2.

**Transfer.** Structural energy–doubling dictionary; no subgroup conditioning.

### Target 3 [NOT FOUND]

- Post-2024 theorem answering the precise conditioned \(R_k(\rho)\) question:
  **[NOT FOUND]**.
- Energy of square roots of **subgroup** elements (as opposed to intervals):
  **[NOT FOUND]** as a packaged statement (reducible to ordinary subgroup energy
  when unconstrained, via \(r(\mu_h)\) being a subgroup coset union).

---

## Target 4 — Square-roots-of-a-constrained-set additive structure

### 4.1 What exists

KSSZ / Dunn–Zaharescu lineage (§3.1): \(E_k(\mathcal N)\) for \(\mathcal N\) interval or
small doubling — “roots of a structured set are additively unstructured.”

### 4.2 What the programme needs

Average energy of \(2\kappa\) **specific** roots \(r(c_i),r(c'_i)\) where the **base**
tuple \((c,c')\) lies on the hypersurface \(\sum c_i=\sum c'_i\) inside \(\mu_h^{2\kappa}\).

### Target 4 [NOT FOUND]

- Additive structure of square roots of elements of a **multiplicative subgroup
  constrained by a power-sum equation**: **[NOT FOUND]**.
- Comparison theorem “constrained average \(R_k\) \(\le\) poly × unconstrained average
  \(R_k\)” for this model: **[NOT FOUND]**.

---

## Synthesis against \(\delta_N\)

| Input | Status |
|---|---|
| FJLS Thm 1.4 (Halász-\(\mathbb F_p\)) | **[THM]** — applies pointwise |
| Unconditioned \(E^+(\mu_h)\) / near-random short \(R_k\) | **[FACT-L]** MRSS, HBK |
| Averaged \(R_k\) over \(\sum c=\sum c'\) | **[MEASURED]** rounds 15–16; **[NOT FOUND]** as theorem |
| Sweeps #10 / #11 B as blockers | **NO** (harder problems) — cf. `delta_N_vs_sweeps_10_11.md` |

**Natural proof sketch (not found in literature, but standard):** detect
\(\sum c_i=\sum c'_i\) by additive characters; expand \(\mathbb E[R_k(\rho)]\) as a
character sum over \(\mu_h^{2\kappa}\); diagonal term = unconstrained average;
off-diagonal = exponential sums over \(\mu_h\) of phases involving
\(r(c_i)=\sqrt{c_i}\). Bound the latter by Weil / Stepanov / subgroup-exp-sum
technology. The missing lemma is exactly the off-diagonal estimate.

## Five most actionable references

1. **FJLS JLMS 2021 / arXiv:1904.10425** — Halász-\(\mathbb F_p\); Thm 1.7 counting (ambient only).  
2. **MRSS JTNB 2019 / arXiv:1712.00410** — unconstrained \(E(\mu_s)\) at \(s\le\sqrt p\).  
3. **Kerr–Shkredov–Shparlinski–Zaharescu arXiv:2103.09405** — energy of modular
   **roots** (closest object; wrong base set).  
4. **Heath-Brown–Konyagin Q. J. Math. 2000** — classical subgroup energy / Stepanov.  
5. **Shkredov common energies arXiv:2408.08113 / 2502.20702** — modern energy
   calculus (tooling, not the lemma).

## Verdict

The conditioned-\(R_k\) lemma remains **[OPEN] / [NOT FOUND]** as a published
theorem. Closest adjacent work (KSSZ modular roots) treats roots of **intervals**,
not sum-constrained **subgroup** tuples. FJLS supplies the LO machine and an
**ambient** counting average, not the constrained-family average.

**Most promising route to the lemma:** Fourier detection of \(\sum c=\sum c'\) +
subgroup exponential sums for phases in the square roots (Konyagin / Shparlinski /
Shkredov toolkit), using MRSS as the diagonal input — i.e. prove the off-diagonal
does not inflate beyond poly. This is a **single analytic lemma**, consistent with
the programme diagnosis, not a missing LO theory.

## Expert contacts

| Target | Contact |
|---|---|
| 1 Averaged LO / FJLS | **Wojciech Samotij** / **Vishesh Jain** / **Asaf Ferber** |
| 2 Subgroup energy under constraints | **Ilya Shkredov** / **Misha Rudnev** |
| 3 Post-2024 energy / modular roots | **Igor Shparlinski** / **Bryce Kerr** / **Shkredov** |
| 4 Roots of constrained sets | **Shparlinski** / **Alexandru Zaharescu** / **Shkredov** |
