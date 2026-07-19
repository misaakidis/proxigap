# Focused recon: Dickson value sets / fibers on \(\mu_s\), \(s\approx\sqrt{p}\)

*2026-07-19. Object: bounds on
\[
\#\{a\in\mu_s^k: D_s(B(a),C(a))=2,\; C(a)\in\mu_s\}
\]
toward annealed \(\approx s^{k+2}/p^2\) (at \(s\sim\sqrt{p}\): \(\approx s^{k-2}\)), vs trivial \(s^k\).
Equivalent: \(C\in\mu_s\) and \(B\in\{r+Cr^{-1}:r\in\mu_s\}\).*

---

## Ranked results

### 1. Chou–Mullen–Wassermann — exact single-variable Dickson fibers over **full** \(\mathbb F_q\)

**Cite.** Wun-Seng Chou, Gary L. Mullen, Bertram Wassermann, *On the number of solutions of equations of Dickson polynomials over finite fields*, Taiwanese J. Math. **12** (2008) 917–931.

**Exact statement (Thm 4).** For \(a\in\mathbb F_q^\times\), \(c\in\mathbb F_q\), writing \(m=\gcd(n,q-1)\), \(\ell=\gcd(n,q+1)\), and \(\theta\) a root of \(X^2-cX+a^n=0\) in \(\mathbb F_{q^2}\),
\[
N\bigl(D_n(x,a)=c\bigr)
\]
equals an explicit combination of complete multiplicative character sums of orders \(m(q+1)\) and \(\ell(q-1)\) (hence in \(\{0,1,2,\ldots\}\) with size determined by gcd data). Recovers Chou–Gomez-Calderon–Mullen value-set cardinalities.

**Also:** Chou, Gomez-Calderon, Mullen, *Value sets of Dickson polynomials over finite fields*, J. Number Theory **30** (1988) 334–344 — \(|V_{D_n}|\) exact formula.

**Hypotheses.** Domain = full \(\mathbb F_q\), not \(\mu_s\). Single variable.

**For our object.** Gives genuine **ℓ∞ fiber sizes** of \(D_n(\,\cdot\,,a)\) on \(\mathbb F_q\) (typically \(O(\gcd(n,q\pm1))\)). Restriction to \(\mu_s\) and the composed map \(a\mapsto D_s(g(a),h(a))\) are **not** treated. Multivariate \(k\ge 2\) only as sums \(\sum c_i D_{n_i}(x_i,a_i)=c\) over full field (character-sum estimates, Weil-scale).

**At \(s\sim\sqrt{p}\).** Does not bound \(\#\{a\in\mu_s:D_s(g(a),h(a))=2\}\).

**Verdict.** **value-set + ℓ∞ on full field / single-variable-only** — closest Dickson fiber theorem; **not applicable** to \(\mu_s\) or multivariate target.

---

### 2. Shparlinski–Voloch — Kloosterman / Gauss sums over subgroups (Dickson Waring engine)

**Cite.** Igor E. Shparlinski & José Felipe Voloch, *On the Waring problem with Dickson polynomials modulo a prime*, New Zealand J. Math. **56** (2025) 1–13; arXiv:2410.08732. Builds on Ostafe–Shparlinski–Voloch Kloosterman bounds (2021) and Ostafe–Shparlinski, *On the Waring problem with Dickson polynomials in finite fields*, Proc. Amer. Math. Soc. **139** (2011) 3815–3820.

**Exact statement (Lemma 2.1).** For multiplicative \(H\subset\mathbb F_p^\times\) of order \(\tau\), and \((\alpha,\beta)\ne(0,0)\),
\[
K_p(H;\alpha,\beta)=\sum_{u\in H}e_p(\alpha u+\beta u^{-1})
\ll\min\bigl\{p^{1/2},\;\tau^{23/36}p^{1/6},\;\tau^{20/27}p^{1/9}\bigr\}.
\]
(Classical Weil: \(\ll p^{1/2}\).) Used to bound Waring numbers \(g_a(e,p)\) for sums of Dickson values covering \(\mathbb F_p\).

**Link to Dickson.** \(D_e(u+a u^{-1},a)=u^e+a^e u^{-e}\); Kloosterman phases are the \(e=1\) case of the same rational functions.

**At \(s=\tau\sim\sqrt{p}\).** Best term \(\tau^{23/36}p^{1/6}=p^{35/72}\approx p^{0.486}\) vs trivial \(\tau=p^{1/2}\) — tiny saving; still \(\asymp\sqrt{p}\), far from the cancellation needed for annealed single-variable fibers \(\sim s\cdot(s/p)^2\sim s^{-1}\).

**For multivariate target.** Controls exponential sums in **Waring / covering** arguments (many Dickson summands), not \(\#\{a\in\mu_s^k:D_s(B(a),C(a))=2,\,C(a)\in\mu_s\}\).

**Verdict.** **partial / single-variable exponential-sum** — best subgroup–Dickson analytic input; does **not** close \(k=2\) or \(k=\Theta(s)\).

---

### 3. Gómez–Gutiérrez–Shparlinski — exponential sums with Dickson polynomials

**Cite.** Domingo Gómez-Pérez, Jaime Gutiérrez, Igor E. Shparlinski, *Exponential sums with Dickson polynomials*, Finite Fields Appl. **11** (2005) / doi:10.1016/j.ffa.2004.08.001.

**Statement.** Nontrivial bounds on \(\sum_{x\in\mathbb F_q}\psi(D_n(x,a))\) and related complete sums (Weil-type, degree-dependent).

**Regime.** Full field. Dynamics / PRNG papers of Gómez–Ostafe–Shparlinski treat iteration and sparsity, not fibers on \(\mu_s\).

**Verdict.** **single-variable-only / full-field** — not applicable to \(\mu_s^k\).

---

### 4. García–Voloch / Heath-Brown–Konyagin / Makarychev–Vyugin — subgroup meets translate / curve

**Cite A.** A. García & J. F. Voloch (1988 line; cf. Fermat-form refinements): for multiplicative \(G\subset\mathbb F_p^\times\) with
\[
|G|<(p-1)/\bigl((p-1)^{1/4}+1\bigr),
\]
the number of solutions of \(y=x+\mu\) in \(G\times G\) is \(\le 4|G|^{2/3}\).

**Cite B.** Heath-Brown–Konyagin, Q. J. Math. **51** (2000) 221–235 — Stepanov upgrade: solutions in unions of \(h\) cosets \(\ll (h|G|)^{2/3}\) in the same size range.

**Cite C.** Makarychev–Vyugin, *Solutions of polynomial equations in subgroups of \(\mathbb F_p^*\)*, Arnold Math. J. **5** (2019) 105–121 — bound \(\#\{(x,y)\in(\cup\mathrm{cosets})^2:P(x,y)=0\}\) generalizing Corvaja–Zannier; implies
\[
\#\{(x,y)\in G\times G:P(x,y)=0\}\ll\max\bigl(|G|^{2/3},\,|G|^2/p\bigr)
\]
(up to degree factors) for suitable plane curves.

**At \(s\sim\sqrt{p}\).** García–Voloch hypothesis fails (\(\sqrt{p}\not\ll p^{3/4}\)). Corvaja–Zannier / Makarychev–Vyugin second term \(|G|^2/p\sim 1\) is annealed-scale for **\(k=1\)** intersections \(\#\{x\in G:x+\mu\in G\}\), but the \(2/3\)-power term dominates when available only for smaller \(G\).

**For Dickson.** \(B\in\{r+Cr^{-1}\}\) is a **hyperbola / Kloosterman** condition, not a fixed translate \(x+\mu\). Closest transfer: view as \(P(r,C)=0\) with \(r,C\in\mu_s\) (bivariate on \(G\times G\)). That gives bounds of shape \(s^{2/3}\) or \(s^2/p\) for **pairs** \((r,C)\), i.e. a \(k=1\) avatar of “\(C\in\mu_s\) and \(B=r+Cr^{-1}\) for some \(r\in\mu_s\)” when \(B,C\) are **coordinates**, not polynomials in a free \(a\in\mu_s^k\).

**Verdict.** **partial** for the \(k=1\) reformulation \((r,C)\in\mu_s^2\); **not applicable** as stated to free \(a\in\mu_s^k\) with polynomial \(B(a),C(a)\), nor to \(k=\Theta(s)\).

---

### 5. Cilleruelo–Garaev–Ostafe–Shparlinski / Chang — polynomial values in subgroups

**Cite.** I. Shparlinski, *Polynomial values in small subgroups of finite fields*, arXiv:1401.0964 (and related Cilleruelo–Garaev–Ostafe–Shparlinski concentration papers; Chang et al. points on curves in small boxes).

**Exact flavour (Thm 7, quadratic case).** For square-free quadratic \(f\in\mathbb F_p[X]\), interval \(I\) of length \(H\), subgroup \(G\) of order \(T\),
\[
N_f(I,G)=\#\{x\in I:f(x)\in G\}\le 1+H^{3/4}p^{-1/8}T^{1/2}p^{o(1)}.
\]

**Hypotheses.** Domain = **interval**, not multiplicative subgroup. Target = values in a subgroup.

**Our need.** \(\#\{x\in\mu_s:f(x)\in\mu_s\}\) or \(\#\{a\in\mu_s^k:C(a)\in\mu_s,\,B(a)\in\mathrm{Dickson}(\mu_s)\}\). Interval technology does not transfer; replacing \(I\) by \(\mu_s\) is a different (harder) problem.

**Bourgain–Garaev / Shkredov** additive-multiplicative estimates give nontrivial \(\#\{x\in\Gamma:f(x)\in\Gamma\}\) in some ranges via sum-product, typically for \(|\Gamma|\ge p^\varepsilon\) or structure theorems — **no** published bound of shape \(\mathrm{poly}(s)\max(1,s^2/p)\) for arbitrary low-degree \(f\) at \(s\sim\sqrt{p}\) found.

**Verdict.** **not applicable** (wrong domain: intervals). Subgroup-meets-subgroup image at \(s\sim\sqrt{p}\): **[NOT FOUND]** at annealed strength.

---

### 6. Ostafe–Shparlinski–Voloch — Weil sums over small subgroups

**Cite.** Alina Ostafe, Igor E. Shparlinski, José Felipe Voloch, *Weil sums over small subgroups*, Math. Proc. Cambridge Phil. Soc. **176** (2024) 39–53; arXiv:2211.07739.

**Statement.** For \(\deg f=n\ge 1\) and subgroup \(G\) of order \(\tau\ge p^{3/7+\varepsilon}\),
\[
\bigl|S(G;f)\bigr|\ll\tau\,p^{-\eta_n(\varepsilon)}.
\]

**At \(s\sim\sqrt{p}\).** \(\sqrt{p}>p^{3/7}\), so in range — power saving on \(\sum_{x\in\mu_s}\psi(f(x))\).

**For Dickson fibers.** Character-sum expansion of indicators \(1_{D_s(g(a),h(a))=2}\) and \(1_{h(a)\in\mu_s}\) produces such sums; saving \(p^{-\eta}\) beats trivial but at \(s\sim\sqrt{p}\) annealed single-variable count is \(O(1)\) or \(o(1)\), while error after orthogonality is typically \(\gg s\cdot p^{-\eta}/\mathrm{poly}\) still large vs annealed unless \(\eta\) is strong.

**Multivariate \(k\ge 2\).** No statement for sums over \(\mu_s^k\).

**Verdict.** **partial / single-variable** — usable input for \(k=1\) character-sum attacks; does **not** close annealed multivariate.

---

### 7. Cusick / Cohen / Fried — classical value-set theory

**Cusick**, *Value sets of some polynomials over finite fields*, SIAM J. Comput. **27** (1998) 120–131 — evenly distributed value counts for special families (often char 2).  
**Cohen**, *The values of a polynomial over a finite field*, Glasgow Math. J. **14** (1973) 205–208 — general value-set cardinality vs degree.  
**Fried** — Schur covers / exceptional polynomials (Dickson among them); permutation criteria, not fiber equidistribution on subgroups.

**Verdict.** **value-set-only** — cardinality of image, not max-fiber on \(\mu_s\).

---

### 8. Stepanov for systems / high-\(k\) subgroup variables

**What exists.** HBK Stepanov for **several** values of a **univariate** congruence simultaneously; Shkredov–Vyugin for intersections of **several additive shifts** of subgroups; García–Voloch / Corvaja–Zannier / Makarychev–Vyugin for **bivariate** \(P(x,y)=0\) on \(G\times G\); Hanson–Petridis / Yip Stepanov for product-set structure in shifted subgroups.

**What is missing.** Stepanov auxiliary polynomials for
\[
\#\{(a_1,\ldots,a_k)\in\mu_s^k: F_1(a)=\cdots=F_r(a)=0\}
\]
with \(k\ge 2\) free subgroup variables, \(r\ge 2\), saving toward \(s^{k}/p^{O(1)}\), especially \(k=\Theta(s)\).

**Verdict.** **[NOT FOUND]** for Stepanov-for-systems on \(\mu_s^k\), \(k\ge 2\).

---

## Explicit [NOT FOUND] list

1. Multivariate Dickson fiber bound
   \(\#\{a\in\mu_s^k:D_s(B(a),C(a))=2,\,C(a)\in\mu_s\}\le\mathrm{poly}(s)\max(1,s^{k+2}/p^2)\)
   for \(k=2\) or \(k=\Theta(s)\) at \(s\sim\sqrt{p}\).
2. ℓ∞ (max-fiber) result for \(a\mapsto D_s(g(a),h(a))\) **restricted to** \(\mu_s\) (even \(k=1\)).
3. Stepanov-for-systems on \(\mu_s^k\) with \(k\ge 2\) free variables beating trivial toward annealed.
4. \(\#\{x\in\mu_s:f(x)\in\mu_s\}\le\mathrm{poly}(s)\max(1,s^2/p)\) for general low-degree \(f\) at \(s\sim\sqrt{p}\).

---

## Exponent card (target vs literature)

| Object | Trivial | Annealed at \(s\sim\sqrt{p}\) | Best published shape |
|---|---|---|---|
| \(k=1\): \(\#\{a\in\mu_s:D_s(g,h)=2,\,h(a)\in\mu_s\}\) | \(s\) | \(\sim s^{-1}\)–\(O(1)\) | Char-sum / OSV: \(s\,p^{-\eta}\) or Kloosterman \(p^{35/72}\) — **partial** |
| \(k=2\) multivariate Dickson | \(s^2\) | \(O(1)\) | **[NOT FOUND]** |
| \(k=\Theta(s)\) | \(s^{\Theta(s)}\) | \(s^{\Theta(s)-2}\) | **[NOT FOUND]** |
| Dickson fiber on full \(\mathbb F_p\) | — | — | Chou–Mullen–Wassermann **exact** ℓ∞ |
| \((r,C)\in\mu_s^2\) on hyperbola | \(s^2\) | \(O(1)\) | García–Voloch / CZ \(\max(s^{2/3},1)\) for **smaller** \(s\); range issue at \(\sqrt{p}\) |

---

## Bottom line

- **Closes \(k=2\)?** No.  
- **Best leverage for a \(k=1\) attack:** Kloosterman-over-subgroup (Shparlinski–Voloch) + OSV Weil-small-subgroup, via the \(B=r+Cr^{-1}\) rewrite — still short of annealed.  
- **Best leverage for bivariate structure:** Makarychev–Vyugin / Corvaja–Zannier on \(G\times G\), only if one reduces to free \((r,C)\in\mu_s^2\) without a large ambient \(a\in\mu_s^k\).  
- **Multivariate Dickson on \(\mu_s^k\):** genuinely **[NOT FOUND]**.
