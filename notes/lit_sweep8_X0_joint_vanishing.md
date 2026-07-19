# Focused recon: \(X_0\) / max fiber of joint power sums on \(\mu_s\), \(s\approx\sqrt{p}\), \(w\ge 2\)

*2026-07-19. Narrow follow-up to lit sweeps #5–#7. Object:
\[
X_0=\#\{M\subset\mu_s:|M|=m,\;\textstyle\sum_{a\in M}a^j=0\text{ for all }1\le j\le w\},
\]
target \(X_0\le\mathrm{Struct}+\mathrm{poly}(s)\max(1,\binom{s}{m}/p^w)\) at \(s\sim\sqrt{p}\), \(w\ge 2\).*

---

## Ranked results (most relevant first)

### 1. Mudgal–Mansfield — quadratic Vinogradov over \(\mathbb F_p\) (ordered \(w=2\))

**Cite.** Sam Mansfield & Akshat Mudgal, *A quadratic Vinogradov mean value theorem in finite fields*, Q. J. Math. (2024); arXiv:2310.02950.

**Exact statement (Thm 1.3).** Let \(s\ge 3\) and \(A\subseteq\mathbb F_p\) with \(|A|\ll p^{1/2}\). Let
\[
J_s(A)=\#\{x\in A^{2s}:\textstyle\sum_{i=1}^s(x_i-x_{i+s})=\sum_{i=1}^s(x_i^2-x_{i+s}^2)=0\}.
\]
Then \(J_s(A)\ll|A|^{2s-2-1/9}\).

**Hypotheses.** Sparse regime \(|A|\ll\sqrt{p}\) — **includes** \(A=\mu_s\) at \(s\approx\sqrt{p}\).

**What it gives for \(X_0\).** Bounds the **\(2s\)-th moment** of the joint map
\((p_1,p_2):A^s\to\mathbb F_p^2\) (ordered tuples with matching first two power sums).
For \(A=\mu_s\), \(s\sim\sqrt{p}\): \(J_s(\mu_s)\ll s^{2s-2-1/9}\), while diagonal/annealed
lower order is \(\asymp s^{2s-3}+s^{2s-1}/p\).

**Exponent vs target.** Saving \(s^{1/9}\) over trivial \(s^{2s-2}\); **not** down to
annealed \(s^{2s-3}\) (gap \(s^{1-1/9}=s^{8/9}\)). Passing to unordered \(m\)-set fibers
and then to \(\max_z\) via Cauchy–Schwarz loses another \(p^{w/2}=p\) for \(w=2\).

**Verdict.** **partial / second-moment-family** — best published \(w=2\) tool at
\(s\sim\sqrt{p}\); does **not** close max-fiber \(X_0\le\mathrm{poly}\cdot\max(1,\binom{s}{m}/p^2)\).

---

### 2. Murphy–Rudnev–Shkredov–Shteinikov — additive energy of subgroups (\(w=1\) only)

**Cite.** Brendan Murphy, Misha Rudnev, Ilya Shkredov, Yuri Shteinikov,
*On the few products, many sums problem*, J. Théor. Nombres Bordeaux **31** (2019)
573–602; arXiv:1712.00410. (Thm 1.4 / Cor. 6.1 in journal; Thm 3 / Cor. 12 on arXiv.)

**Exact statement.** For multiplicative \(\Gamma\subset\mathbb F_p^\times\) with
\(|\Gamma|\le\sqrt{p}\),
\[
E^+(\Gamma)\ll|\Gamma|^{49/20}(\log|\Gamma|)^{1/5}.
\]

**Regime.** Exactly \(s\approx\sqrt{p}\) (and below).

**For \(X_0\).** Controls \(w=1\) second moment of the sum map on \(\Gamma\) (or on
ordered pairs). Annealed \(E^+\asymp s^3/p+s^2\asymp s^2\) at \(s\sim\sqrt{p}\); MRSS gives
\(s^{2.45}\mathrm{polylog}\) — saving \(s^{0.05}\) short of annealed \(s^2\), far from
max-fiber.

**CS loss.** \(\max_b r_\Gamma(b)\le\sqrt{E^+}\ll s^{49/40}\mathrm{polylog}\); annealed max
fiber of 2-sums is \(\sim s\). Does not address \(w\ge 2\).

**Verdict.** **second-moment-only / not applicable** to \(w\ge 2\) (closes nothing for
joint vanishing; confirms \(w=1\) energy is nearly annealed).

---

### 3. Heath–Brown–Konyagin — Stepanov energy / Gauss sums (\(w=1\))

**Cite.** D. R. Heath-Brown & S. V. Konyagin, *New bounds for Gauss sums derived from
\(k\)th powers, and for Heilbronn’s exponential sum*, Q. J. Math. **51** (2000) 221–235.

**Exact statement (standard form).** For multiplicative \(\Gamma\subset\mathbb F_p^\times\) with
\(|\Gamma|\le p^{2/3}\),
\[
E^+(\Gamma)\ll|\Gamma|^{5/2}.
\]
(Method: Stepanov auxiliary polynomials; also Mit’kin *Math. Notes* **51** (1992)
565–570 for related root-count forms.)

**Regime.** Includes \(s\sim\sqrt{p}\). Weaker than MRSS in this range (\(5/2=2.5>49/20=2.45\)).

**Stepanov for max fibers?** HBK/Mit’kin bound **representation numbers /
intersections** (e.g. \(\#\{x:f(x)=r\}\) for specific \(f\), or \(\#(\Gamma\cap(\Gamma+a))\)),
which for the **sum** map is closer to max-fiber technology than pure energy — but
still for **single** additive conditions, not simultaneous \(p_1=\cdots=p_w=0\).

**Verdict.** **partial** for \(w=1\) max-fiber style bounds via Stepanov;
**not applicable** as stated to \(w\ge 2\) joint fibers on \(\mu_s\).

---

### 4. Classical vanishing-sum structure (condensate) — existence / classification, not char-\(p\) counts

| Cite | Statement | Count? |
|---|---|---|
| **Lam–Leung**, *On vanishing sums of roots of unity*, J. Algebra **224** (2000) 91–109 (arXiv:math/9511209) | Weight \(n\) of a vanishing sum of \(m\)th roots (repetitions allowed) over \(\mathbb C\) is exactly an \(\mathbb N\)-combination of the prime factors of \(m\). | Existence of weights, not \(\#\) of \(m\)-sets |
| **Sivek**, *On vanishing sums of distinct roots of unity*, INTEGERS **10** (2010) #A31, 365–368 | \(n\) is \(k\)-balancing (distinct roots) iff both \(k\) and \(n-k\) lie in \(\mathbb Np_1+\cdots+\mathbb Np_r\). For \(n=2^v\): only even \(k\) via antipodal pairs. | Existence / structure |
| **Mann**, *On linear relations between roots of unity*, Mathematika **12** (1965) 107–117; **Conway–Jones**, *Trigonometric Diophantine equations*, Acta Arith. **30** (1976) 229–240 | Classification of minimal vanishing sums with few distinct roots | Structure |
| **Poonen–Rubinstein**, *The number of intersection points made by the diagonals of a regular polygon*, SIAM J. Discrete Math. **11** (1998) 135–156 | Classifies minimal vanishing sums of weight \(\le 12\) (for polygon diagonal counts) | Finite enumeration for small weight, not general \(m\) |
| **Steinberger**, *Minimal vanishing sums of roots of unity with large coefficients*, Proc. London Math. Soc. (2008) | Minimal vanishing sums can have arbitrarily large coefficients | Structure, not \(X_0\) |

**Char-\(p\) accidental relations.**

**Cite.** Lam–Leung, *On vanishing sums of \(m\)th roots of unity in finite fields*,
Finite Fields Appl. **2** (1996) 380–400? (arXiv:math/9605216; MSRI 1996-028).

**Statement (Thm 1.3).** For \(K=\mathbb F_{p^k}\) containing the \(m\)th roots,
\(d=(p^k-1)/m\), under mild exclusions, every weight \(n>d\) lies in the char-\(p\)
weight set \(W_p(m)\) (i.e. vanishing sums **exist** for all large weights).

**Does it count accidents?** **No** — only that \(W_p(m)\) eventually contains all
large integers. **No theorem found** giving
\(\#\{\text{char-\(p\)-only vanishing \(m\)-subsets of }\mu_s\}\).

**Verdict.** **closes structural term** (condensate enumerable for \(s=2^v\) via
antipodes); **not applicable** to gas/\(X_0\) upper bound. Accidental count:
**[NOT FOUND]**.

---

### 5. Kongsiriwong–Prugsapitak — PTE counts over \(\mathbb Z/p\mathbb Z\) (full field, fixed size 3)

**Cite.** Sarachai Kongsiriwong & Supawadee Prugsapitak, *On the number of solutions
of the Tarry–Escott problem of degree two and the related problem over some finite
fields*, Period. Math. Hungar. **69** (2014); doi:10.1007/s10998-014-0060-1.

**Statement.** Completely determine the number of ideal size-3 degree-2 PTE
solutions over \(\mathbb Z/p\mathbb Z\) (\(p>3\)), and of solutions to
\(\sum_{i=1}^3 a_i^r=\sum_{i=1}^3 b_i^r\) for \(r=1,2,5\) (\(p>5\)).

**Regime.** Variables in **full** \(\mathbb F_p\), not restricted to \(\mu_s\). Fixed
tuple size 3.

**Verdict.** **not applicable** to \(X_0\) on \(\mu_s\) (wrong domain; existence/count
of PTE pairs, not subset fibers of \(\mu_s\)).

---

### 6. “Subgroup energy on the parabola / moment curve”

**What exists.** Additive energy \(E^+(\Gamma)\) of the subgroup **as a subset of
\(\mathbb F_p\)** (items 2–3) — geometrically points on the line, not on the parabola.

**Mudgal \(J_s(A)\)** (item 1) **is** the energy of the lifted set
\(\{(a,a^2):a\in A\}\) in the sense of matching first two power sums — i.e. the
natural “parabola Vinogradov energy.” No stronger specialized bound for
\(A=\mu_s\) than the general \(|A|\ll\sqrt{p}\) theorem was found.

**Rudnev point–plane** (*On the number of incidences between points and planes in
three dimensions*, Combinatorica 2018 / arXiv) is the incidence engine behind many
energy proofs; it does **not** by itself give a max-fiber of \(E_w\) on \(\mu_s\).

**Higher \(E_k(\Gamma)\).** Schoen–Shkredov, *Higher moments of convolutions*, J.
Number Theory **133** (2013) 1693–1737 — general \(E_k\) calculus; subgroup
applications exist but **no** near-annealed \(E_k(\mu_s)\) for \(k\ge 3\) at
\(s\sim\sqrt{p}\) found (cf. sweep #7).

**Verdict.** Best curve-energy exponent for joint \((p_1,p_2)\) at \(s\sim\sqrt{p}\)
is Mudgal’s \(2s-2-1/9\) (ordered). **second-moment-family / partial.**

---

### 7. Stepanov for max fiber of a **polynomial map** on a subgroup

**Cite lineage.** Stepanov (1969); Mit’kin, *Math. Notes* **51** (1992); Heath–Brown–
Konyagin (2000); Shkredov–Vyugin additive shifts (Mat. Sb. 2012); Ostafe–Shparlinski–
Voloch, *Weil sums over small subgroups*, Math. Proc. Cambridge Phil. Soc. **176**
(2024) 39–53 (arXiv:2211.07739) for exponential sums when \(|G|\ge p^{3/7+\varepsilon}\).

**What they bound.** Cardinalities of solution sets to **one** (or few) polynomial
congruences on subgroups / shifts — e.g. \(\#(\Gamma\cap(\mu_1\Gamma+\cdots))\),
\(N_r=\#\{x:f(x)=r\}\) for special \(f\), Weil-type sums \(S(G;f)\).

**Max fiber of \(f:\mu_s^m\to\mathbb F_p^w\) for \(w\ge 2\)?** **[NOT FOUND]** as a
Stepanov theorem. Single-equation Stepanov can give √q-free max fibers for **\(w=1\)**
maps in favorable cases; systems of \(w\ge 2\) power-sum equations on \(\mu_s^m\) are
not treated.

**Verdict.** **partial** for \(w=1\); **not applicable** (as published) to joint
\(w\ge 2\) max-fiber \(X_0\).

---

## Explicit [NOT FOUND]

1. Upper bound \(X_0\le\mathrm{Struct}+\mathrm{poly}(s)\max(1,\binom{s}{m}/p^w)\) for
   \(w\ge 2\), \(s\sim\sqrt{p}\).
2. Count of **char-\(p\)-only** (accidental) vanishing \(m\)-subsets of \(\mu_s\).
3. Max-fiber (ℓ∞) bound for the map \(M\mapsto(p_1(M),\ldots,p_w(M))\) on
   \(\binom{\mu_s}{m}\) for \(w\ge 2\).
4. Stepanov / Mit’kin theorem giving max fibers of **systems** of \(w\ge 2\) power-sum
   equations on a multiplicative subgroup.
5. Subgroup-specialized improvement of Mudgal’s \(1/9\) saving.

---

## Bottom line for the target

| Need | Status |
|---|---|
| Structural term (Lam–Leung / Sivek antipodes for \(s=2^v\)) | **in hand** |
| \(w=1\) annealed / near-annealed energy | **in hand** (MRSS / HBK) |
| \(w\ge 2\) second-moment (ordered) at \(s\sim\sqrt{p}\) | **partial** — Mudgal \(s^{2s-2-1/9}\) |
| \(w\ge 2\) max-fiber / \(X_0\) poly-annealed | **[NOT FOUND]** |

**Cauchy–Schwarz wall.** Even a perfect annealed second moment
\(\sum_z X_z^2\sim \binom{s}{m}^2/p^w\) only yields
\(\max_z X_z\le\sqrt{\sum X_z^2}\cdot(\#\mathrm{support})^{1/2}\) type bounds that lose
\(p^{w/2}\) (or worse) — **exactly as flagged**. Mudgal/MRSS are in this family.
Closing the problem requires a genuine ℓ∞ / Stepanov-for-systems / truncated-fiber
argument beyond energy.
