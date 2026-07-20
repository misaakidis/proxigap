# Lit sweep #25: Sinnott / Ferrero–Washington, splitting-boundary valuations, Weber \(h^+\), \(p\)-adic Baker–Yu

*2026-07-21. Object.* Four asks along the cyclotomic \(\mathbb Z_2\)-tower
\(\mathbb Q\subset\mathbb Q_1\subset\cdots\subset\mathbb Q_n=\mathbb Q(\zeta_{2^{n+2}}+\zeta_{2^{n+2}}^{-1})\)
(and full fields \(\mathbb Q(\zeta_{2^{v}})\)): (1) Sinnott’s \(\mu=0\) method and whether it counts
**divisibility events** rather than class numbers; (2) \(v_{\mathfrak p}(\alpha)\) as primes
transition split\(\to\)inert, and norm-map control between levels; (3) Weber status +
cyclotomic-unit index under \(h^+=1\); (4) sharpest \(p\)-adic Baker/Yu bounds on
\(v_{\mathfrak p}\) of nonzero \(N\)-term sums of roots of unity, plus **any** counting /
average version.

Programme relevance: resonance / privacy / ladder divisibility of cyclotomic
integers of bounded weight (cf. `lit_verify_resonance_privacy.md`).

*Cross-links:* [lit_verify_resonance_privacy.md](lit_verify_resonance_privacy.md) (Q4 Weber);
sweeps [#23](lit_sweep23_Laurent_GCD.md), [#24](lit_sweep24_VMVT_Hua_EC_decoupling.md).

---

## Headline

| # | Ask | Verdict |
|---|---|---|
| 1 | Sinnott / Ferrero–Washington \(\mu=0\); applications beyond class numbers | **FOUND** (theorem + method); applications of \(\Gamma\)-transform machinery to **counting solutions / divisibility events** along the tower: **[NOT FOUND]** |
| 2 | Splitting-boundary \(v_{\mathfrak p}(\alpha)\); norm control between levels | Classical splitting law + local/global norm theory **FOUND**; packaged “split\(\to\)inert jump” for fixed \(\alpha\in\mathbb Z[\zeta_{2^v}]\): **[NOT FOUND]** |
| 3 | Weber \(h^+\) status; cyclotomic-unit index; consequences of \(h^+=1\) | **FOUND** (status + Sinnott index); \(h^+=1\) for all layers still **open** |
| 4 | \(p\)-adic Baker/Yu on sums of roots of unity; counting/average versions | Pointwise **FOUND** (Yu; Tate–Voloch qualitative); **counting / average over many sums**: **[NOT FOUND]** |

---

## Item 1 — Sinnott’s method / Ferrero–Washington

### 1A. Exact statement (Ferrero–Washington / Sinnott)

**Cite.** B. Ferrero, L. C. Washington, *The Iwasawa invariant \(\mu_p\) vanishes for abelian number fields*, Ann. of Math. **109** (1979), 377–395.  
W. Sinnott, *On the \(\mu\)-invariant of the \(\Gamma\)-transform of a rational function*, Invent. Math. **75** (1984), 273–282.  
Expositions: Washington, *Introduction to Cyclotomic Fields*, Ch. 7 / ASPM note *On Sinnott’s proof…*; Wikipedia “Ferrero–Washington theorem”.

**Statement.** Let \(K/\mathbb Q\) be abelian, \(p\) a prime, \(K_\infty/K\) the cyclotomic \(\mathbb Z_p\)-extension, \(A_n\) the \(p\)-part of the class group of the \(n\)th layer. Write
\[
|A_n|=p^{\lambda n+\mu p^n+\nu}\qquad(n\gg0).
\]
Then \(\mu=0\).

Equivalent classical form (Iwasawa): for the cyclotomic \(\mathbb Z_p\)-extension of \(\mathbb Q\), \(\mu=0\) iff certain Bernoulli / irregular-prime congruences hold; Ferrero–Washington proved those.

### 1B. Sinnott’s method (exact shape)

1. Realize the Kubota–Leopoldt \(p\)-adic \(L\)-function (hence the Iwasawa power series controlling \(A_n\)) as (essentially) the **\(\Gamma\)-transform** of a \(\mathbb Z_p\)-valued measure \(\alpha\) on \(\mathbb Z_p\):
   \[
   \Gamma_\alpha(s)=\int_{\mathbb Z_p^\times}\langle x\rangle^s\,d\alpha(x).
   \]
2. For Dirichlet characters of the first kind, \(\alpha\) is a **rational-function measure** (measure whose Mahler / power-series expansion is a rational function in \(\mathbb Z_p[[T]]\)).
3. **Key algebraic lemma:** for such rational-function measures, \(\mu(\Gamma_\alpha)=\mu(\alpha)\) (up to the usual normalisation) — \(\mu\) of the transform equals \(\mu\) of the measure. Rationality forces \(\mu(\alpha)=0\), hence \(\mu(L_p)=0\), hence \(\mu(A_\bullet)=0\).

Ferrero–Washington used \(p\)-adic \(L\)-functions + **\(p\)-adic normal numbers**; Sinnott replaces the normal-number step by the algebraic independence / rationality lemma on measures. Washington’s ASPM note rewrites Sinnott entirely in Iwasawa power-series language (“if \(p\) divides all coefficients of a polynomial, it still does after permuting exponents”).

### 1C. Later uses of the same machinery

| Extension | What it proves | Still about |
|---|---|---|
| Gillard; Schneps | \(\mu=0\) for certain CM \(\mathbb Z_p\)-extensions (elliptic units / CM \(L\)-functions as \(\Gamma\)-transforms) | class / Selmer growth |
| ASU thesis / Yager two-variable | \(\mu=0\) for Yager’s two-variable \(p\)-adic \(L\) via product / pseudo-polynomial measures | \(L\)-functions |
| Kisilevsky; Han; arXiv:2210.06182 | \(p\)-adic **limits of class numbers** in \(\mathbb Z_p\)-towers (Sinnott–announced special cases) | \(\lvert\mathrm{Cl}\rvert\), not element divisibility |

### 1D. Counting solutions / divisibility events — **[NOT FOUND]**

**Ask.** Apply Sinnott’s rational-function / \(\Gamma\)-transform package to count, along the tower, events such as
\[
\#\{\alpha\in S_v:v_{\mathfrak p}(\alpha)\ge1\}
\]
for a set \(S_v\subset\mathbb Z[\zeta_{2^v}]\) of bounded weight (resonance census), rather than \(\lvert A_n\rvert\).

**Search.** All located applications stay inside Iwasawa modules attached to **class groups**, **unit class groups** \(U_n/C_n\), or **\(p\)-adic \(L\)-functions**. No paper found that feeds a generating function / measure built from **elementwise** divisibility indicators into a \(\Gamma\)-transform and extracts a \(\mu=0\)-style conclusion for solution counts.

**Flag.** Sinnott→divisibility-counting: **[NOT FOUND]**.

---

## Item 2 — Splitting-boundary divisibility & norm control

### 2A. Classical splitting law (**FOUND**)

**Cite.** Washington, *Cyclotomic Fields*, Ch. 2; standard cyclotomic decomposition.

For odd prime \(\ell\nmid 2\), in \(\mathbb Q(\zeta_{2^{m}})\):
- unramified;
- inertia degree \(f=\mathrm{ord}_{(\mathbb Z/2^m\mathbb Z)^\times}(\ell)\) (multiplicative order of \(\ell\));
- number of primes \(g=\varphi(2^m)/f\).

In the **real** layers \(\mathbb Q_n=\mathbb Q(\zeta_{2^{n+2}}+\zeta^{-1})\):
- \(\ell\) splits completely in \(\mathbb Q_n\) iff \(\ell\equiv\pm1\pmod{2^{n+2}}\).

**Splitting boundary.** Write \(v_2(\ell-1)=a\) or \(v_2(\ell+1)=a'\) according to the sign. Then \(\ell\) splits completely through layer \(n\) with \(n+2\le a\) (resp. \(a'\)), and for larger \(n\) the Frobenius has order \(>1\) — \(\ell\) is **no longer totally split**, eventually inert in the quadratic steps of the \(\mathbb Z_2\)-tower. This is the classical “split\(\to\)inert” transition; it is completely determined by the \(2\)-adic valuation of \(\ell\mp1\).

### 2B. Packaged \(v_{\mathfrak p}(\alpha)\) at the transition — **[NOT FOUND]**

**Ask.** For fixed \(\alpha\in\mathbb Z[\zeta_{2^v}]\) (or a family of bounded house / weight), control how \(v_{\mathfrak p}(\alpha)\) changes when \(\mathfrak p\mid\ell\) crosses the split\(\to\)inert boundary as one climbs the tower.

**What exists.**

- Ordinary valuation theory: if \(\mathfrak p\) is unramified, \(v_{\mathfrak p}(\alpha)\) is the multiplicity of \(\mathfrak p\) in \((\alpha)\); under norms \(N_{m/n}(\mathfrak P)=\mathfrak p^f\) one has the usual relation between valuations at upper and lower primes.
- Local class field / Iwasawa: structure of local units \(U_{\mathfrak p_n}\) and cyclotomic units in the local \(\mathbb Z_2\)-extension (Tsuji JTNB on semi-local units modulo cyclotomic units; Coleman / Iwasawa local main conjecture literature).
- Global Hasse norm theorem for cyclic extensions: \(\alpha\) is a global norm from \(K_m/K_n\) iff it is a local norm everywhere (including archimedean).

**What is missing.** No theorem found of the shape
\[
v_{\mathfrak p_n}(\alpha)=v_{\mathfrak p_{n_0}}(\alpha)+c\cdot\mathbf{1}_{n>n_\ell(\mathrm{split})}
\]
(or any sharp jump formula) specifically triggered by the splitting boundary, for general cyclotomic integers \(\alpha\). Control remains case-by-case via factorisation of the minimal polynomial / resultant of \(\alpha\) against \(\Phi_{2^m}\).

**Flag.** Splitting-boundary valuation jump package: **[NOT FOUND]**.

### 2C. Norm-map control between levels (**FOUND**, standard)

- Relative norms \(N_{m,n}:\mathrm{Cl}(K_m)\to\mathrm{Cl}(K_n)\) and on units / circular units are the transition maps of Iwasawa modules.
- Local norm index \([U_{K_n,\mathfrak p}:N U_{K_m,\mathfrak P}]\) is given by local class field theory (order of the norm residue group); for the cyclotomic \(\mathbb Z_p\)-extension, local norms on principal units are of finite index controlled by the local \(\mu,\lambda\).
- Hasse principle for norms in cyclic extensions of number fields: **FOUND** (class field theory textbook).

These control **whether** an element / ideal is a norm from a higher layer; they do **not** by themselves give the splitting-boundary valuation jump of §2B.

---

## Item 3 — Weber’s problem & cyclotomic-unit index

### 3A. Status of Weber’s class number problem (**FOUND**)

**Conjecture (Weber).** For all \(n\ge0\), \(h_n:=h(\mathbb Q_n)=h^+(\mathbb Q(\zeta_{2^{n+2}}))=1\).

**Proved pieces.**

| Result | Statement |
|---|---|
| Weber | \(h_n\) odd for all \(n\) |
| Horie | primes \(\ell\equiv3,5\pmod8\) never divide \(h_n\) |
| Fukuda–Komatsu I–III | no prime \(\ell<10^9\) divides any \(h_n\); also \(\ell\not\equiv\pm1\pmod{32}\) (resp. stronger congruence barriers in I–II) never divide |
| van der Linden | \(h(\mathbb Q(\zeta_{128}+\zeta^{-1}))=1\); GRH: conductor \(256\) |
| Miller, Acta Arith. 164 (2014); arXiv:1405.1094 | **Thm 2.1:** \(h(\mathbb Q(\zeta_{256}+\zeta^{-1}))=1\) unconditional; **Thm 2.2:** GRH \(\Rightarrow\) \(h(\mathbb Q(\zeta_{512}+\zeta^{-1}))=1\) |

**Status.** Full conjecture **open**. For all computational layers used in-house (\(s\le64\) and far beyond Miller’s unconditional range), \(h^+=1\) is known. Asymptotically as \(v\to\infty\), \(h^+=1\) remains conjectural, with FK barriers making counterexamples (if any) involve only huge prime factors.

*(Consistent with `lit_verify_resonance_privacy.md` Q4.)*

### 3B. Cyclotomic / circular unit index (**FOUND**)

**Cite.** W. Sinnott, *On the Stickelberger ideal and the circular units of an abelian field*, Invent. Math. **62** (1980), 181–234.  
Standard form: for totally real abelian \(F/\mathbb Q\),
\[
(U_F:C_F)=c_F\cdot h_F,
\]
where \(C_F\) is Sinnott’s group of **circular units**, \(U_F\) the full unit group, and \(c_F\) an explicit rational constant (often a power of \(2\); \(p\)-part of \(c_F\) trivial in semi-simple situations).

For the real cyclotomic layers \(\mathbb Q_n\), this specialises to
\[
(U_n:C_n)=c_n\cdot h_n.
\]
Under Weber (\(h_n=1\)), \((U_n:C_n)=c_n\) — units are circular up to a **bounded / explicit** index (powers of \(2\)).

### 3C. Consequences of \(h^+=1\) for divisibility criteria (**FOUND**, limited)

If \(h^+=1\):

1. Every ideal of odd norm in \(\mathbb Q_n\) (or in \(\mathbb Q(\zeta_{2^{n+2}})^+\)) is **principal**.
2. An odd prime \(\ell\) divides the absolute norm \(N(\alpha)\) for \(\alpha\in\mathbb Z[\zeta_{2^{v}}]\) iff the principal ideal \((\alpha)\) is divisible by some prime above \(\ell\) — i.e. divisibility of norms \(\Leftrightarrow\) ideal divisibility, with no class-group obstruction.
3. Combined with Sinnott index: one may replace general units by circular units (up to \(c_n\)) when normalising generators of principal ideals.

**Does not give:** an effective criterion for \(v_{\mathfrak p}(\alpha)\ge1\) beyond evaluating \(\alpha\bmod\mathfrak p\), nor asymptotic density of divisible resonance elements without further input (Baker–Yu, height, etc.).

---

## Item 4 — \(p\)-adic Baker / Yu on sums of roots of unity

### 4A. Yu’s linear forms in \(p\)-adic logarithms (**FOUND**)

**Cite (sharpest line).** K. Yu, *\(p\)-adic logarithmic forms and group varieties I–III* (Crelle 1998; Acta Arith. 1999; Forum Math. 2007), building on *Linear forms in \(p\)-adic logarithms I–III* (Acta Arith. 1989; Compositio 1990, 1994).  
Two-log sharpening: Bugeaud–Laurent, *Minoration efficace…*, J. Number Theory 1996.

**Shape (Yu 2007, Forum Math.).** For nonzero algebraic \(\alpha_1,\ldots,\alpha_n\in K\), prime ideal \(\mathfrak p\mid p\), integers \(b_j\) with \(\Xi=\alpha_1^{b_1}\cdots\alpha_n^{b_n}\ne1\),
\[
\mathrm{ord}_{\mathfrak p}(\Xi-1)\le C^*(n,[K:\mathbb Q],p)\,h'(\alpha_1)\cdots h'(\alpha_n)\,(h^*+\log c^*),
\]
with \(C^*\) **free of the classical \(n!/2^{n-1}\) Kummer-descent cost**. Specialises to bounds on
\[
v_{\mathfrak p}\Bigl(\sum_{j=1}^{N}c_j\zeta_j\Bigr)
\]
after rewriting a linear combination of roots of unity as a unit equation / \(S\)-unit form when the \(\zeta_j\) generate a multiplicative group of controlled rank (standard Baker application).

**Degree-\(1\) primes.** When \(\mathfrak p\) lies over a rational prime \(\ell\) that splits completely (residue degree \(1\)), \(\mathrm{ord}_{\mathfrak p}\) coincides with the \(\ell\)-adic valuation of the rational integer \(N_{K/\mathbb Q}(\alpha)\) up to the splitting number — Yu’s bound applies verbatim with \(d=[K:\mathbb Q]\).

**For \(N\)-term sums of roots of unity.** Effective upper bounds on \(v_{\mathfrak p}\) exist whenever the sum is rewritten as a nondegenerate \(S\)-unit combination; constants are **tower-type / huge** in \(N\) and \([K:\mathbb Q]\). Not sharp enough for census-scale counting without extra structure.

### 4B. Tate–Voloch — qualitative uniform discreteness (**FOUND**)

**Cite.** J. Tate, J. F. Voloch, *Linear forms in \(p\)-adic roots of unity*, Internat. Math. Res. Notices 1996.

**Statement.** For fixed \(a_1,\ldots,a_n\in\mathbb C_p\), \(\exists\,c>0\) such that for any roots of unity \(\zeta_i\in\mathbb C_p\),
\[
\sum a_i\zeta_i=0\quad\text{or}\quad\Bigl|\sum a_i\zeta_i\Bigr|_p\ge c.
\]
I.e. nonzero linear forms in roots of unity are **uniformly bounded away from \(0\)** in \(\mathbb C_p\). Constant \(c\) is **ineffective** in the general statement (existence via Noetherian / scheme stabilisation); effective only in special reductions (Teichmüller / prime-to-\(p\) order).

**Relation to Yu.** Tate–Voloch = qualitative non-vanishing / gap; Yu = **effective** (but large) upper bound on the valuation when the form is \(\Xi-1\) or an \(S\)-unit expression. Neither is a counting theorem.

### 4C. Counting / average versions — **[NOT FOUND]**

**Ask.** Any result of the shape
\[
\sum_{\alpha\in\mathcal F}\mathbf{1}_{v_{\mathfrak p}(\alpha)\ge1}\ll\cdots
\quad\text{or}\quad
\mathbb E_{\alpha\in\mathcal F}\bigl[v_{\mathfrak p}(\alpha)\bigr]\ll\cdots
\]
for a family \(\mathcal F\) of many distinct \(N\)-term sums of roots of unity (e.g. all weight-\(\le4\) cyclotomic integers up to Galois in layer \(v\)), at degree-\(1\) primes \(\mathfrak p\).

**Search.** Baker–Yu / Bugeaud–Laurent / Tate–Voloch / subspace-theorem literature give **pointwise** bounds or finiteness for \(S\)-unit equations. No average / counting theorem over a large family of such sums at fixed or varying \(\mathfrak p\) was found. (Subspace theorem implies **finiteness** of nondegenerate solutions to \(\sum_{i=1}^N x_i=0\) in roots of unity up to scaling — Mann / Evertse–Schlickewei–Schmidt — which is orthogonal to averaging valuations of **nonzero** sums.)

**Flag.** Counting/average Baker–Yu for sums of roots of unity: **[NOT FOUND]**.

---

## Programme implications

1. **Sinnott \(\mu=0\)** is a theorem about **Iwasawa modules of class / unit-class groups**, not a black box for resonance divisibility counts. Do not cite it as controlling \(\#\{\alpha:v_{\mathfrak p}(\alpha)\ge1\}\).
2. **Splitting boundary** is completely classical at the level of prime decomposition; the missing lemma is a **valuation jump** for fixed cyclotomic integers across that boundary — currently DIY via factorisation.
3. **Weber \(h^+=1\)** is safe through Miller’s unconditional range (and FK barriers far beyond); under it, odd divisibility \(\Leftrightarrow\) principal ideal divisibility, with units \(\approx\) circular (Sinnott index).
4. **Yu / Tate–Voloch** give pointwise gaps / valuation caps; **no** average form exists to feed a density argument over the resonance census. Any counting step must be combinatorial or height-theoretic, not a citation of Baker–Yu alone.

---

## Bibliography (primary)

1. Ferrero–Washington, Ann. of Math. **109** (1979).
2. Sinnott, Invent. Math. **75** (1984) (\(\Gamma\)-transform / \(\mu=0\)); Invent. Math. **62** (1980) (circular units / index).
3. Washington, *Introduction to Cyclotomic Fields*; ASPM note on Sinnott’s proof.
4. Fukuda–Komatsu, Exp. Math. 18 (2009); JTNB 22 (2010); IJNT 7 (2011).
5. Miller, Acta Arith. **164** (2014); arXiv:1405.1094.
6. Yu, Forum Math. 2007 (sharpest \(p\)-adic log forms); Compositio 1994 and earlier.
7. Bugeaud–Laurent, J. Number Theory 1996 (two \(p\)-adic logs).
8. Tate–Voloch, IMRN 1996 (linear forms in \(p\)-adic roots of unity).
9. Kisilevsky / arXiv:2210.06182 (\(p\)-adic limits of class numbers — adjacent Sinnott offspring).
