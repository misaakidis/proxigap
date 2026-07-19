# Focused recon: Stepanov / subgroup-curve tools for \(E(A)\), plus claim validation

*2026-07-19. Follow-up to lit sweeps #8–#11. Object:*
\[
E(A)=\#\{(x,y)\in\mu_s^2:\Pi_A(x)=\Pi_A(y)\},\qquad
\Pi_A(x)=\textstyle\prod_{a\in A}(x-a),\ |A|=w+1,
\]
*target \(E(A)-s\le\mathrm{poly}(w)\) for generic \(A\) at \(s\sim\sqrt{p}\). Equivalent curve:
\(G_A(x,y)=\Pi_A(x)-\Pi_A(y)=0\) (degree \(D=w+1\) in each variable; nontrivial factor after cancelling \(x-y\)).*

---

# Part I — tools the attack needs

## Ranked results

### 1. Makarychev–Vyugin — polynomial equations on subgroup cosets (best \(D\)-dependence on record)

**Cite.** Sergei Makarychev & Ilya Vyugin, *Solutions of polynomial equations in subgroups of \(\mathbb F_p^*\)*, Arnold Math. J. **5** (2019) 105–121; cf. Konyagin–Makarychev–Shparlinski–Vyugin, arXiv:1711.05335 (Markoff application quoting Corvaja–Zannier).

**Exact statement (Thm 2).** Let \(P\in\mathbb F_p[x,y]\) be irreducible of bidegree \((m,n)\) with \(P(0,0)=0\), \(\deg_x P(x,0)\ge 1\), \(n\ge 1\); let \(P_1,\ldots,P_h\) be \(G\)-independent scalings; let \(G\le\mathbb F_p^\times\) with
\[
10^3<|G|<\tfrac13 p^{3/4}h^{-1/4},\qquad h<(40mn^2)^{-3}|G|^2.
\]
Let \(N_h\) be the set of solutions in \(\bigcup_k G\times G\) of \(P_k=0\). Then
\[
\#N_h\le 12\,mn\,g(m+n)\,h^{2/3}\,|G|^{2/3},
\]
where \(g=\gcd\{j_1-j_2:\exists\,a_{i_1j_1}a_{i_2j_2}\neq 0\}\) (so \(g\le n\)).

**Corvaja–Zannier form they quote (Cor. 2 of JEMS 2013).** For a smooth abs. irreducible curve \(X\) and rational \(u,v\) multiplicatively independent,
\[
\#\{(x,y)\in G\times G\text{ on }X\}\ll\max\bigl(\chi^{1/3}|G|^{2/3},\,|G|^2/p\bigr),
\]
with \(\chi\) depending on \(\deg u,\deg v\) and genus (Euler characteristic of \(X\setminus S\)).

**\(|H|\) and \(D\) exponents.** \(|H|^{2/3}\) (or \(|H|^2/p\)); prefactor \(\asymp mn(m+n)\asymp D^3\) for bidegree \((D,D)\). At \(|H|=s\sim\sqrt{p}\), \(D=w+1=\Theta(s)\): bound \(\asymp s^3\cdot s^{2/3}=s^{11/3}\gg s^2\) (**worse than trivial** \(s^2\)). Hypotheses allow \(|G|\sim\sqrt{p}\) only for small \(h,D\).

**Verdict.** **gives \(E(A)\le\mathrm{poly}(w)\) only for bounded \(w\)** (fixed \(D\)); **not applicable** at \(w=\Theta(s)\).

---

### 2. García–Voloch / Heath–Brown–Konyagin / Shkredov–Vyugin — linear shifts only

**Cites.**
- García–Voloch, *Fermat curves over finite fields*, J. Number Theory **30** (1988) 345–356: \(|R\cap(R+\mu)|\le 4|R|^{2/3}\) for \(|R|<(p-1)/((p-1)^{1/4}+1)\).
- Heath–Brown–Konyagin, Q. J. Math. **51** (2000): Stepanov; \(\ll (h|G|)^{2/3}\) solutions of \(y=x+\mu\) on \(h\) coset pairs.
- Shkredov–Vyugin, Sbornik Math. **203** (2012): \(k\) simultaneous shifts \(\ll_k|R|^{1/2+\alpha_k}\).

**\(|H|\) / \(D\).** \(|H|^{2/3}\) (or better in \(k\)); **\(D=1\) only** (linear equation).

**Verdict.** **not applicable** to \(\Pi_A(x)=\Pi_A(y)\) (degree \(w+1\)).

---

### 3. Stepanov (1969) / Mit’kin (1992) — method, not the \(E(A)\) theorem

**Cites.** S. A. Stepanov, *On the number of points of a hyperelliptic curve over a finite prime field*, Math. USSR-Izv. **3** (1969) 1103–1114; D. A. Mit’kin, *Stepanov method of estimating the number of roots of some equations*, Math. Notes **51** (1992) 565–570 (Heilbronn / one-variable applications).

**What they give.** Auxiliary-polynomial method yielding Weil-strength point counts for special curves; Mit’kin: root counts for certain 1-variable congruences \(\ll p^{2/3}\)-type.

**Degree dependence.** Encoded in the auxiliary degree; **no** ready-made \(\#\{(x,y)\in H\times H:G=0\}\le\mathrm{poly}(D)|H|^{2/3}\) theorem for arbitrary plane \(G\) of degree \(D=\Theta(|H|)\).

**Verdict.** **partial** as method; **not applicable** as a cited bound for our \(G_A\) at \(D=\Theta(s)\).

---

### 4. Value-set / collision of a polynomial on a subgroup

**Cites (representative).** Chou–Gomez-Calderon–Mullen value sets of Dickson polys (J. Number Theory 1988); Voloch / Shparlinski lines on \(f(H)\cap H\) and interval images (e.g. Gómez-Pérez–Shparlinski; Shparlinski, *Polynomial values in small subgroups*, arXiv:1401.0964): bounds on \(|f(I)\cap G|\), not \(\{(x,y)\in H^2:f(x)=f(y)\}\) for \(f=\Pi_A\) with \(\deg=w+1=\Theta(|H|)\).

**Level-set statistic** \(Y_A=\#\{c:|f^{-1}(c)\cap H|=w+1\}\): **[NOT FOUND]** as a published theorem (only the combinatorial relation to \(E(A)\), Part II(f)).

**Verdict.** **not applicable** to \(E(A)-s\le\mathrm{poly}(w)\) at \(s\sim\sqrt{p}\), \(w=\Theta(s)\).

---

### 5. Degree reduction under the squaring / fold map

**Need.** Relate \(\#\{(x,y)\in\mu_{2^v}^2:G(x,y)=0\}\) to a lower-degree count on \(\mu_{2^{v-1}}\) via \(x\mapsto x^2\).

**Status.** **[NOT FOUND]** — no Stepanov / subgroup-curve precedent for fold-tower degree reduction of this shape. (FRI fold identities exist for *evaluations of codewords*, not for plane-curve point counts on \(\mu_s\).)

**Verdict.** **not applicable / load-bearing gap.**

---

### 6. Uniformity over a family of curves / degenerate locus

**Makarychev–Vyugin** treats \(h\) \(G\)-independent scalings of a *fixed* \(P\) with an \(h^{2/3}|G|^{2/3}\) factor — uniformity in a **scaling orbit**, not over all coefficients of all \(\Pi_A\).

**Uniform Stepanov over all \(A\in\binom{\mu_s}{w+1}\)** with usable \(D=\Theta(s)\) bound: **[NOT FOUND]**.

**Degenerate locus** \(\Pi_A(x)=x^{w+1}-c\) (or permutation-polynomial / Dickson cases): classical value-set theory (Chou–Mullen–Wassermann, sweep #9) handles special \(f\) on the **full** field; subgroup + family uniformity still **[NOT FOUND]**.

**Verdict.** **partial** (scaling families only); full \(\prod_A\)-uniformity **[NOT FOUND]**.

---

### 7. Coding-theory face — coset weights / covering radius

**Cites.**
- T. Helleseth et al. — covering radius / coset weight distributions for cyclic and RS-related codes (classical line).
- Cohen–Honkala–Litsyn–Lobstein, *Covering Codes*, North-Holland 1997 — survey of covering radius; RS covering radius \(\rho=n-k\) for GRS.
- Deep-hole literature for GRS (e.g. Cheng–Murray; Li–Wan; arXiv:1309.3546) — classify vectors at distance \(\rho\), not max multiplicity of weight-\(m\) vectors in a fixed coset from \(\{-1,0,1\}^s\).

**Max coset count** \(\max_c\#\{v\in\{-1,0,1\}^s:\mathrm{wt}(v)=m,\,v\in c+C\}\): **[NOT FOUND]** as a bound of shape \(\mathrm{poly}\cdot A\). MacWilliams gives the *average* / full enumerator, not the max restricted to the ternary cube (cf. Part II(e) lossiness).

**Verdict.** **partial** (covering radius known); **not applicable** to max ternary coset fibers.

---

## Part I summary table

| Tool | \|H\| exponent | D dependence | Closes \(E(A)\le\mathrm{poly}(w)\)? |
|---|---|---|---|
| Makarychev–Vyugin / Corvaja–Zannier | \(2/3\) or \(2\) via \(H^2/p\) | \(\asymp D^3\) (bidegree) | **bounded \(w\) only** |
| García–Voloch / HBK / Shkredov–Vyugin | \(2/3\) / \(1/2+\alpha_k\) | \(D=1\) | **not applicable** |
| Stepanov / Mit’kin | method | implicit | **not applicable** as cited |
| Value-set on \(H\) | various | fixed/small deg | **not applicable** at \(D=\Theta(s)\) |
| Fold degree reduction | — | — | **[NOT FOUND]** |
| Uniform-over-\(A\) Stepanov | — | — | **[NOT FOUND]** |
| Max coset weight | — | — | **[NOT FOUND]** |

---

# Part II — claim validation

### (a) Interior theorem (Weil + Newton \(\Rightarrow\Lambda_{\max}\))

**Rating: SUPPORTED** (with constant caveat already absorbed).

- Subgroup phase: \(|\sum_{a\in\mu_s}\psi(k\cdot\varphi(a))|\le w\sqrt{p}\) uniform in \(k,\xi\), via completing + Weil–Carlitz–Uchiyama mixed sums; pure additive Weil is \((w-1)\sqrt{p}+1\le w\sqrt{p}\) — the \(w\sqrt{p}\) envelope is **correct as an upper bound**, slightly loose vs \(w-1\). Documented in [`majorization.md`](../majorization.md) (prize-half).
- Newton majorization \(|e_m|\le\binom{\beta+m-1}{m}\) from \(|p_k|\le\beta\): **SUPPORTED** (elementary; Lean `Proxigap/NewtonBridge.lean`).
- Together \(\Lambda_{\max}\le A+\binom{w\sqrt{p}+m-1}{m}\) by Fourier triangle inequality: **SUPPORTED**. Yields \(\mathrm{poly}\cdot A\) only in the **deep interior** (\(n\gtrsim w\sqrt{p}\), \(m\) large) — not a blanket list-challenge close.

### (b) Sign-layer closure (Halász-\(\mathbb F_p\) + MRSS \(\Rightarrow\rho\le(1+o(1))/p\))

**Rating: OVERSTATED.**

- Ferber–Jain–Luh–Samotij JLMS 2021 Thm 1.4 and hypotheses \(30M\le|\mathrm{supp}|\), \(80kM\le n\): **SUPPORTED** (exact).
- MRSS \(E^+(\mu_s)\ll s^{49/20}(\log s)^{1/5}\) for \(s\le\sqrt{p}\): **SUPPORTED**.
- “Margin \(s^{-0.05}\) to annealed \(1/p\)”: **OVERSTATED**. Annealed energy is \(\asymp s^2\); MRSS is \(s^{2.45}\) — **gap \(s^{0.45}\)** above annealed. The \(s^{0.05}\) is only the improvement of MRSS over Heath–Brown–Konyagin \(s^{5/2}\), not a margin below annealed. Translating \(E^+\) into Halász \(R_k\) to force \(\rho\le(1+o(1))/p\) for all / generic \(T\) is **not** a published corollary — still **needs-citation** / effectively **UNSUPPORTED** as stated.

### (c) Dual-cube identity + Mahler measure

**Rating: SUPPORTED.**

- Poisson / MacWilliams on the dual: \(|C\cap\{-1,0,1\}^s|=p^{-w}\sum_{\xi\in C^\perp}\prod_i\bigl(1+2\cos(2\pi\xi_i/p)\bigr)\) (up to the exact normalization of the dual for RS \([s,s-w]\)): **SUPPORTED** as the standard additive-Fourier expression for the ternary-cube indicator.
- \(\int_0^{2\pi}\log|1+2\cos\theta|\,\frac{d\theta}{2\pi}=0\): **SUPPORTED** — equals \(\log M(1+z+z^2)=\log 1=0\) (Mahler measure of \(\Phi_3\)).

### (d) 2-power-forced lemma

**Rating: SUPPORTED.**

- Odd prime \(q\mid s\), coset \(\{a\omega^i\}_{i=0}^{q-1}\): \(\sum_i(a\omega^i)^k=a^k\sum_i\omega^{ik}=0\) for \(1\le k\le q-1\). **Trivial, correct.**
- \(q=2\): \(a^k+(-a)^k=0\) iff \(k\) odd. **Correct** — does not give joint vanishing for all \(1\le k\le w\) when \(w\ge 2\).

### (e) MacWilliams / MDS lossiness \(A_{2d}\asymp\binom{s}{2d}p^{2d-w-1}\)

**Rating: OVERSTATED.**

- Exact MDS weight enumerator (e.g. MacWilliams–Sloane): for \([s,s-w,w+1]_p\),
  \[
  A_\ell=\binom{s}{\ell}\sum_{j=0}^{\ell-w-1}(-1)^j\binom{\ell-1}{j}\bigl(p^{\ell-w-j}-1\bigr)
  \]
  (here \(d_{\min}=w+1\), so \(w_{\mathrm{formula}}-d+1=\ell-w\)). Leading term \(\asymp\binom{s}{\ell}p^{\ell-w}\).
- For \(\ell=2d\): \(\asymp\binom{s}{2d}p^{2d-w}\), **not** \(p^{2d-w-1}\). Off by a factor \(\sim p\). Ratio to a \(2^{2d}\) ternary baseline is \(\asymp p^{2d-w}/2^{2d}\). The lossiness conclusion (MacWilliams is exponentially lossy vs annealed) remains directionally right; the written exponent is wrong.

### (f) Level-set reduction \(Y_A\le E(A)/(w(w+1))\)

**Rating: SUPPORTED.**

- Write \(r(c)=|\{x\in\mu_s:\Pi_A(x)=c\}|\), \(E(A)=\sum_c r(c)^2\), so \(E(A)-s=\sum_c r(c)(r(c)-1)\). Each \(c\) with \(r(c)=w+1\) contributes \(w(w+1)\). Hence
  \[
  Y_A\cdot w(w+1)\le E(A)-s\le E(A)\implies Y_A\le\frac{E(A)}{w(w+1)}.
  \]
  (Sharp form uses \(E-s\).)

---

# Explicit [NOT FOUND]

1. **Degree-\(\Theta(s)\) subgroup-curve bounds** — usable \(\#\{(x,y)\in\mu_s^2:G=0\}\le\mathrm{poly}(D)+\mathrm{poly}(s)\) (or \(E(A)-s\le\mathrm{poly}(w)\)) when \(\deg G=\Theta(s)=|\mu_s|\).
2. **Fold-tower degree reduction** — relating curve counts on \(\mu_{2^v}\) to lower-degree counts on \(\mu_{2^{v-1}}\).
3. **Uniform-over-family Stepanov** — bounds uniform in all coefficients of \(\{\Pi_A\}\) (with controlled degenerate locus \(\Pi_A=x^{w+1}-c\)).
4. **Max coset-weight bounds** for RS/BCH restricted to \(\{-1,0,1\}^s\) (max number of weight-\(m\) ternary vectors in a coset).

**Also absent:** published level-set theorem for \(\#\{c:|f^{-1}(c)\cap\mu_s|=w+1\}\) beyond the combinatorial inequality (f).

---

## Bottom line

| Attack need | Best tool | Status |
|---|---|---|
| \(E(A)\) at bounded \(w\) | Makarychev–Vyugin / Corvaja–Zannier \(\|H|^{2/3}\) | **partial — closes bounded \(w\)** |
| \(E(A)\) at \(w=\Theta(s)\) | — | **[NOT FOUND]** (existing bounds trivial) |
| Fold descent for large \(w\) | — | **[NOT FOUND]** |
| Claim (a) interior | Weil + Newton | **SUPPORTED** (interior only) |
| Claim (b) sign-layer annealed | Halász + MRSS | **OVERSTATED** |
| Claims (c)(d)(f) | — | **SUPPORTED** |
| Claim (e) MDS exponent | — | **OVERSTATED** (off-by-one) |
