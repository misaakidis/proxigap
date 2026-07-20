# Lit sweep #23: effective Laurent / torsion mod \(p\) / GCD theorems

*2026-07-20. Context:* \(V\subset\mathbb G_m^6\) the fixed 4-fold
\(\{x_1+x_2+x_3=y_1+y_2+y_3,\;x_1^2+x_2^2+x_3^2=y_1^2+y_2^2+y_3^2\}\) over \(\mathbb Q\)
(degrees \(1,2\)). Count \(\mu_n^6\cap V\) in char \(0\) and mod \(p\) with \(n\approx\sqrt p\).
Cf. [prize_face_torsion_attempt.md](prize_face_torsion_attempt.md).

---

## Headline

| # | Ask | Verdict |
|---|---|---|
| 1 | Effective Laurent: # and degrees of maximal torsion cosets; uniform order \(N_0\) for isolated points | **FOUND** (Aliev–Smyth / Beukers–Smyth / Ruppert); applies to general subvarieties (Thm 1.2). Explicit \(N_{\mathrm{tor}}(6,2)\) shape: astronomical. Separate published “order \(\le N_0\)” constant: **effective via algorithm**, rarely packaged as a single \(N_0(V)\) |
| 2 | \(\#(\mu_n^k\cap V(\mathbb F_p))\), \(n\sim\sqrt p\), beyond Weil | **[NOT FOUND]** as a counting theorem. Closest: Chang–Kerr–Shparlinski–Zannier (large order of coordinates for almost all \(p\)); Voloch / Scanlon–Voloch (curves). Wrong direction for counting small-order torsion |
| 3 | GCD: BCZ / CZ / Levin; FF analogues; mod-\(p\) analogue | NF+Levin **FOUND**; char-\(0\) FF (Ailon–Rudnick / Silverman contrast) **FOUND**; **mod-\(p\) / \(\mathbb F_q[T]\) Diophantine GCD** for the programme: **[NOT FOUND]** (Silverman: \(\mathbb F_q[T]\) GCD is *large*) |
| 4 | Assemble FF “excess \(=O(\mathrm{main})\)” from published FF GCD | **Obstruction:** char-\(0\) FF GCD is strong; char-\(p\) FF GCD fails (Silverman). No composable path to mod-\(p\) excess control |

---

## Item 1 — Effective Laurent / torsion cosets

### 1.1 Laurent / Lang (qualitative)

**Cite.** M. Laurent, Invent. Math. **78** (1984); Lang conjectures.

**Statement.** Torsion points on a subvariety \(V\subset\mathbb G_m^k\) lie in finitely many maximal torsion cosets (translates of algebraic subtori by torsion points).

**Method.** Diophantine / Galois.

### 1.2 Beukers–Smyth — plane curves

**Cite.** F. Beukers, C. J. Smyth, *Cyclotomic points on curves*, Number theory for the millennium I (2002), 67–85.

**Statement (Main Theorem).** Let \(f\in\mathbb C[x^{\pm1},y^{\pm1}]\) with Newton-polytope area \(V(f)\). Then \(f=0\) has either at most \(22\,V(f)\) cyclotomic points, or infinitely many. In the infinite case, \(f\) has a factor \(x^iy^j-\omega\) for some root of unity \(\omega\).

**Method.** Cyclotomic-part algorithms + intersection.

**Range.** Curves in \(\mathbb G_m^2\) only.

### 1.3 Ruppert

**Cite.** W. M. Ruppert, *Solving algebraic equations in roots of unity*, J. reine angew. Math. **435** (1993) 119–156.

**Statement.** Algorithmic / effective treatment of equations in roots of unity; conjectured bound \(c(n)\,d_1\cdots d_n\) on isolated torsion points on a hypersurface with partial degrees \(d_i\).

### 1.4 Aliev–Smyth — general \(n\), explicit counts

**Cite.** I. Aliev, C. Smyth, *Solving algebraic equations in roots of unity*, Forum Math. **24** (2012) 641–665; arXiv:0704.1747. *(Not arXiv:1008.0018.)*

**Theorem 1.1 (hypersurface, verbatim shape).** For \(f\in\mathbb C[X_1,\ldots,X_n]\), \(n\ge 2\), total degree \(d\), hypersurface \(\mathcal H(f)\subset\mathbb G_m^n\):
\[
N_{\mathrm{tor}}(\mathcal H)\le c_1(n)\,d^{c_2(n)},
\]
\[
c_1(n)=n^{\tfrac32(2+n)5^n},\qquad
c_2(n)=\tfrac1{16}\bigl(49\cdot 5^{n-2}-4n-9\bigr).
\]

**Theorem 1.2 (general subvariety).** 
\[
N_{\mathrm{tor}}(n,d)\le c_3(n)\,d^{c_4(n)},
\]
with
\[
\begin{aligned}
c_3(n)&=n^{(2+n)2^{n-2}\sum_{i=2}^{n-1}c_2(i)}\prod_{i=2}^n c_1(i),\\
c_4(n)&=\sum_{i=2}^n c_2(i)\,2^{n-i}+2^{n-1}.
\end{aligned}
\]
Here \(N_{\mathrm{tor}}(n,d)=\max N_{\mathrm{tor}}(V)\) over subvarieties defined by polynomials of total degree \(\le d\).

**Codim-2 complete intersections.** Thm 1.2 applies **directly** to any subvariety cut by equations of degree \(\le d\) (not only hypersurfaces). Alternatively: apply Thm 1.1 per equation and compose via resultants / Thm 1.3 intersection (degrees inflate: \(\deg g_k\le 2d^2\) in the inductive step).

**Numeric shape for \(k=6\), \(d=2\).**
\[
c_2(6)=\tfrac1{16}(49\cdot 5^{4}-24-9)=\tfrac{30592}{16}=1912,
\]
\[
c_1(6)=6^{\tfrac32\cdot 8\cdot 5^{6}}=6^{187500}.
\]
Hypersurface bound alone: \(N_{\mathrm{tor}}(\mathcal H)\le 6^{187500}\cdot 2^{1912}\). Full \(N_{\mathrm{tor}}(6,2)\) via \(c_3,c_4\) is still larger. **Usable as “finite / effective,” not as a practical constant.**

**Method.** Minkowski geometry of numbers + intersection/elimination; constructive algorithm (§6).

### 1.5 Uniform order bound \(N_0\) for isolated torsion points

**What is published.** Theorems bound the **number** of maximal torsion cosets (and, for curves, isolated cyclotomic points). Isolated points outside positive-dimensional cosets have finite order; the Beukers–Smyth / Aliev–Smyth **algorithms** produce them as roots of univariate cyclotomic factors whose degrees are bounded by explicit functions of \(n,d\) (resultants of degree \(\le 2d^2\), etc.). Hence an **effective** \(N_0=N_0(n,d)\) exists constructively.

**What is rarely packaged.** A clean theorem “every torsion point on \(V^\circ\) has order \(\le N_0(\deg V,k)\)” as a single displayed constant — **[NOT FOUND]** as a standalone cited lemma (though implied by the algorithms). Galateau–Martínez / Dill-lineage work gives degree bounds for torsion cosets on **abelian** varieties (different ambient).

**For the programme’s \(V\).** Thm 1.2 with \(n=6\), \(d=2\) applies. Special locus (paired permutations / antipodes) is the positive-dimensional torsion-coset part (Lean-banked). Isolated excess in char \(0\) is finite in number and of effectively bounded order — supporting candidate Thm L in `prize_face_torsion_attempt.md`, with the caveat that \(N_0\) is algorithmically huge, not a small explicit integer in the papers.

### 1.6 Recent (2015–2026)

- Galateau–Martínez, Trans. AMS **377** (2024): \(\deg(V_{\mathrm{tors}}^j)\ll_A \delta(V)^{g-j}\) on abelian varieties.
- Dill / Barroero–Dill: Zilber–Pink / unlikely intersections (abelian), not a sharper toric \(N_{\mathrm{tor}}(6,2)\).
- Leroux, Math. Comp. **81** (2012): computing torsion points for **lacunary** polynomials.

**Item 1 [NOT FOUND]:** practical small \(N_0(V)\) for this \(V\); Hrushovski-style model-theoretic bounds that improve Aliev–Smyth’s \(5^n\) exponent for tori specifically in 2024–2026.

---

## Item 2 — Torsion / multiplicative dependence mod \(p\)

### 2.1 Chang–Kerr–Shparlinski–Zannier — large order on reductions

**Cite.** M.-C. Chang, B. Kerr, I. E. Shparlinski, U. Zannier, *Elements of large order on varieties over prime finite fields*, J. Théor. Nombres Bordeaux **26** (2014) 579–593.

**Statement.** Let \(\mathcal V\) be a fixed variety defined by \(m\) polynomials in \(n\) variables over \(\mathbb Z\). There is \(C(\mathcal V)\) such that for almost all primes \(p\), for all but at most \(C(\mathcal V)\) points on the reduction of \(\mathcal V\) mod \(p\), at least one coordinate has **large** multiplicative order. Step toward Poonen’s conjecture on semiabelian varieties.

**Method.** Combinatorial / exponential sums / specialization from char \(0\).

**Transfer.** Opposite direction to the programme: forces coordinates to have **large** order, not a bound on the number of points of order dividing \(n\sim\sqrt p\).

### 2.2 Voloch / Scanlon–Voloch — curves

**Cite.** J. F. Voloch, *On the order of points on curves over finite fields*, Integers **7** (2007); Scanlon–Voloch on torsion on curves in \(\mathbb G_m^2\) over \(\overline{\mathbb F}_p\).

**Statement (shape).** On a plane curve over \(\mathbb F_q\), coordinates cannot both have very small order unless the curve is a torsion coset; high-order guarantees for one coordinate.

**Transfer.** Again: lower bounds on orders, not upper bounds on \(\#\{P\in V(\mathbb F_p):P\in\mu_n^k\}\).

### 2.3 Ostafe–Shparlinski et al. — multiplicative dependence

**Cite.** Ostafe–Sha–Shparlinski–Zannier (Michigan Math. J. 2019; QJM 2018); related dynamics / Northcott generalizations.

**Statement.** Finiteness of multiplicatively dependent values of rational functions / torsion points with dependent coordinates — primarily over **number fields**, not counting \(\mu_n^k\cap V(\mathbb F_p)\).

### 2.4 Higher-dimensional counting at \(n\sim\sqrt p\)

**Ask.** \(\#(V(\mathbb F_p)\cap\mu_n^k)\) for fixed \(V\), \(n\approx p^{1/2}\), beating Weil / trivial \(O(n^{\dim V})\) or \(O(p^{\dim V/2})\).

**Status.** Curve case: Corvaja–Zannier / García–Voloch already banked (\(\ll n^{2/3}\) etc. for subgroup grids). Higher-dimensional complete intersections with \(n\sim\sqrt p\): **[NOT FOUND]** as a general “Manin–Mumford mod \(p\)” counting theorem beyond incidence / Stepanov methods already in the corpus.

### Item 2 [NOT FOUND] ledger

- Bound on \(\#(\mu_n^6\cap V(\mathbb F_p))\) for this \(V\) with \(n\sim\sqrt p\) beyond CZ/Stepanov shadows: **[NOT FOUND]** as Laurent-mod-\(p\).
- “Manin–Mumford mod \(p\)” counting theorem matching char-\(0\) torsion-coset structure at conductor scale: **[NOT FOUND]**.

---

## Item 3 — GCD theorems

### 3.1 Bugeaud–Corvaja–Zannier

**Cite.** Y. Bugeaud, P. Corvaja, U. Zannier, *An upper bound for the G.C.D. of \(a^n-1\) and \(b^n-1\)*, Math. Z. **243** (2003) 79–84.

**Statement.** For multiplicatively independent positive integers \(a,b\) and \(\varepsilon>0\), there is \(n_0\) so that for \(n\ge n_0\),
\[
\gcd(a^n-1,b^n-1)\le\exp(\varepsilon n).
\]

**Method.** Schmidt subspace theorem.

### 3.2 Corvaja–Zannier / Hernández–Luca — \(S\)-units

**Cite.** Corvaja–Zannier; Hernández–Luca.

**Statement.** For \(\varepsilon>0\),
\[
\log\gcd(u-1,v-1)\le\varepsilon\max\{\log|u|,\log|v|\}
\]
for all but finitely many multiplicatively independent \(S\)-units \(u,v\).

**Related.** Corvaja–Zannier, *A lower bound for the height of a rational function at \(S\)-unit points*, Monatsh. Math. **144** (2005) — height lower bounds for \(\varphi(u,v)\) on finitely generated \(\Gamma\subset\mathbb G_m^2\).

### 3.3 Levin — multivariable GCD / Vojta for toric blowups

**Cite.** A. Levin, *Greatest common divisors and Vojta’s conjecture for blowups of algebraic tori*, Invent. Math. **215** (2019) 493–533.

**Statement (shape).** Bounds on \(\gcd(F_1(\mathbf u),F_2(\mathbf u))\) for multivariable polynomials at \(S\)-unit arguments \(\mathbf u\), generalizing BCZ / CZ to arbitrarily many variables; equivalently special cases of Vojta for blowups of toric varieties. Exceptional set: proper Zariski-closed subset.

**Hypotheses.** Coprimality / non-vanishing conditions on \(F_i\); multiplicatively independent coordinates / \(S\)-unit structure.

**Method.** Schmidt subspace theorem.

### 3.4 Function-field analogues — char \(0\)

**Cite.** N. Ailon, Z. Rudnick, *Torsion points on curves and common divisors of \(a^k-1\) and \(b^k-1\)*, Acta Arith.

**Statement.** For multiplicatively independent \(a,b\in\mathbb C[T]\),
\[
\deg\gcd(a^n-1,b^n-1)\le C(a,b)\qquad\text{for all }n\ge 1.
\]

**Cite.** P. Corvaja, U. Zannier, *Some cases of Vojta’s conjecture on integral points over function fields*, J. Algebraic Geom. **17** (2008) 295–333 — includes uniform FF estimates for \(\gcd(1-u,1-v)\) for \(S\)-units, and applications to torsion on curves.

**Method.** Derivations / FF Diophantine approximation (stronger quantitative control than NF).

### 3.5 Function fields over \(\mathbb F_q\) — obstruction

**Cite.** J. H. Silverman, *Common divisors of \(a^n-1\) and \(b^n-1\) over function fields*, New York J. Math. **10** (2004) 37–43; arXiv:math/0401356.

**Statement (Thm 4).** For nonconstant monic \(a,b\in\mathbb F_q[T]\), any \(q^k\) and any residue class \(n_0\bmod q^k\), there is \(c>0\) such that
\[
\deg\gcd(a^n-1,b^n-1)\ge c\,n
\]
for infinitely many \(n\equiv n_0\pmod{q^k}\).

**Trichotomy (Silverman):**
| Ring | GCD size |
|---|---|
| \(\mathbb Z\) | \(\log\gcd\le\varepsilon n\) |
| \(\mathbb C[T]\) | \(\deg\gcd\le C\) |
| \(\mathbb F_q[T]\) | \(\deg\gcd\ge cn\) infinitely often |

### 3.6 Analytic / Nevanlinna GCD

**Cite.** Pastén–Wang; Levin–Wang, *Greatest common divisors of analytic functions…*, Crelle (2019+).

**Transfer.** Complex / meromorphic analogues; not \(\mathbb F_p\).

### 3.7 Mod-\(p\) / finite-field Diophantine GCD

**Ask.** Published analogue of Levin/CZ bounding \(\gcd(F_1(\zeta),F_2(\zeta))\) for \(\zeta\in\mu_n^k\subset\mathbb F_p\), or average versions.

**Hits that are NOT the ask:**
- Algorithmic sparse polynomial GCD over \(\mathbb F_q\) (Huang–Monagan, Zippel, …).
- Cilleruelo–Garaev concentration on modular hyperbolas / boxes (incidence, not GCD of two forms at torsion).
- Shparlinski divisibility / order estimates.

**Verdict.** Diophantine mod-\(p\) GCD theorem for torsion arguments: **[NOT FOUND]**.

### Item 3 [NOT FOUND] ledger

- Mod-\(p\) analogue of Levin/CZ GCD at roots of unity: **[NOT FOUND]**.
- Average-over-\(p\) GCD saving that would give excess \(o(n^3)\): **[NOT FOUND]** as a theorem.

---

## Item 4 — Specific FF target for excess

### Desired assembly

In \(\mathbb F_q(T)\)-arithmetic: for coprime multiplicative-combination forms \(F_1,F_2\) on \(\mathbb G_m^6\), Levin-type FF GCD \(\Rightarrow\) \(\#\{\text{common high-valuation }S\text{-unit/torsion points}\}\) bounded \(\Rightarrow\) model of \(\mathrm{excess}(V,n\text{-torsion})=O(\mathrm{main})\).

### What composes

| Piece | Status | Role |
|---|---|---|
| Ailon–Rudnick / CZ FF GCD in char \(0\) | **FOUND** | Bounded \(\deg\gcd\) for \(\mathbb C[T]\) / number-field-like FF |
| Corvaja–Zannier FF Vojta cases | **FOUND** | Integral points / \(\gcd(1-u,1-v)\) uniform |
| Levin NF multivariable GCD | **FOUND** | Template for many variables |
| Silverman \(\mathbb F_q[T]\) | **FOUND — negative** | GCD **large** infinitely often |
| Scanlon–Voloch / Voloch torsion on curves over \(\overline{\mathbb F}_p\) | **FOUND** | Structural, not excess counts at \(n\sim\sqrt{\#k}\) |

### Obstruction (exact)

1. The **strong** FF GCD theorems live in **characteristic \(0\)** function fields (\(\mathbb C(T)\), number-field FF). They do **not** transfer to \(\mathbb F_q(T)\), where Silverman proves the opposite inequality.
2. The programme’s reduction is **mod \(p\)** (char \(p\)), closer to \(\mathbb F_q[T]\) pathology than to Ailon–Rudnick.
3. Even in char \(0\) FF, going from “\(\deg\gcd(F_1(u),F_2(u))\) bounded for \(S\)-units \(u\)” to “excess of \(n\)-torsion on a fixed 4-fold is \(O(n^3)\)” needs a dictionary (valuation \(\leftrightarrow\) congruence) that is **not** a published theorem for this \(V\).

**Composable path to programme excess:** **[NOT FOUND]**. Direction I (FF model) clarifies the **obstruction**, rather than supplying a transferable theorem (consistent with Sweep #20 Prompt 2).

---

## Method one-liners

| Result | Method |
|---|---|
| Laurent | Diophantine / Galois |
| Beukers–Smyth / Aliev–Smyth | Cyclotomic algorithms + Minkowski + elimination |
| BCZ / Levin GCD | Schmidt subspace / Vojta |
| Ailon–Rudnick FF | Char-\(0\) FF Diophantine |
| Silverman \(\mathbb F_q[T]\) | FF PNT + reciprocity |
| Chang–Kerr–Shparlinski–Zannier | Exp sums / specialization |
| CZ subgroup–curve (banked) | Stepanov / AG |

---

## Five most actionable references

1. **Aliev–Smyth, Forum Math. 2012 / arXiv:0704.1747** — explicit \(N_{\mathrm{tor}}(n,d)\); bank Thm L carefully.
2. **Beukers–Smyth 2002** — curve case \(22V(f)\); algorithm template.
3. **Levin, Invent. Math. 2019** — multivariable GCD / toric Vojta.
4. **Silverman, NYJM 2004** — FF char-\(p\) GCD obstruction (must-cite for Item 4).
5. **Chang–Kerr–Shparlinski–Zannier, JTNB 2014** — closest “MM mod \(p\)” (large order, not small-torsion counts).

## Expert contacts

| Item | Contact |
|---|---|
| 1 Effective Laurent | Smyth, Aliev, Zannier, Ruppert† |
| 2 MM mod \(p\) | Shparlinski, Chang, Voloch, Zannier |
| 3–4 GCD / FF Vojta | Levin, Corvaja, Zannier, Wang, Pastén, Silverman |

---

## Net for `prize_face_torsion_attempt.md`

- **Thm L (char-\(0\) uniform-order vacuity):** essentially **bankable** via Aliev–Smyth Thm 1.2 + algorithm (apply to \(V\) with \(n=6\), \(d=2\)); record that \(N_0\) is effective but not a small published integer, and that the theorem packages **counts of cosets**, with order bounds implicit in the algorithm’s degree control.
- **Residual mod-\(p\) two-form GCD:** confirmed as literature hole — Levin/CZ have **no** mod-\(p\) analogue; FF char-\(0\) GCD does **not** transfer (Silverman).
- **Do not** claim a published FF assembly of \(\mathrm{excess}=O(\mathrm{main})\) for this \(V\).
