# Lit sweep #20: pointwise wall / FF model / circle STARKs / annulus \(R_3\)

*2026-07-20. Three prompts + annulus confirmation.*

---

# Prompt 1 — Pointwise wall: \(E^+(f(H))\), conic–grid counts

## 1A. Additive energy / exp sums of polynomial images of subgroups

### A1. Unconstrained subgroup energy (baseline)

**Cite.** Murphy–Rudnev–Shkredov–Shteinikov, *J. Théor. Nombres Bordeaux* **31**
(2019); arXiv:1712.00410.

**Quote (Cor. 6.1).** For multiplicative \(\Gamma\subseteq\mathbb F_p^\times\), \(|\Gamma|\le\sqrt p\):
\[
\mathsf{E}(\Gamma)\ll|\Gamma|^{49/20}\log^{1/5}|\Gamma|,\qquad
\mathcal T_3(\Gamma)\ll|\Gamma|^4\log|\Gamma|.
\]

**Quote (Thm 6.5 — annulus).** For \(p^{1/2}\le|\Gamma|\le p^{2/3}\):
\[
\mathsf{E}(\Gamma)\ll\log^{1/4}|\Gamma|\cdot\max\Bigl\{\bigl(|\Gamma|^{104}/p^3\bigr)^{1/40},\,
\bigl(|\Gamma|^{68}/p^5\bigr)^{1/24}\Bigr\}.
\]
Improves classical \(\mathsf{E}\ll|\Gamma|^{5/2}\) for \(|\Gamma|\lesssim p^{5/8}\).

**At \(|H|=\sqrt p\) exactly:** Cor. 6.1 applies (nontrivial vs \(|H|^3\)).

### A2. Shkredov — medium-size exp sums / \(E_3\)

**Cite.** I. D. Shkredov, *On exponential sums over multiplicative subgroups of medium
size*, Finite Fields Appl. **30** (2014) 72–87.

**Quote (as in ScienceDirect abstract / body).** For \(p^{1/2}\ll|\Gamma|\ll p^{3/4}\),
\[
E_3(\Gamma)=\frac{|\Gamma|^6}{p^2}+O(|\Gamma|^3\log^3|\Gamma|)
+O\bigl(p^{1/3}M^{4/3}(\Gamma)\,|\Gamma|^{5/3}\log^3|\Gamma|\bigr),
\]
and analogous formulae for \(\Gamma\)-invariant sets. Application: symmetric \(\Gamma\) is an
additive basis of order 5 for \(|\Gamma|\gg p^{1/2}\log^{1/3}p\).

**Transfer.** Directly nontrivial at \(|H|\sim\sqrt p\) and into the annulus. \(E_3\) is a
**sixth-moment** quantity — relevant to the annulus question below.

### A3. Polynomial images — mostly intervals, not subgroups

**Cite.** I. D. Shkredov, I. E. Shparlinski, *Additive energy of polynomial images*,
SIAM J. Discrete Math. (2023+); doi:10.1137/23m1582941.

**Quote (object).** For \(f\in\mathbb Z[X]\), interval \(I=\{1,\ldots,H\}\subseteq\mathbb Z/m\mathbb Z\), bounds on
\(E^+_{f,m}(I)=\#\{v+w=x+y:v,w,x,y\in f(I)\}\). Application to character sums.

**Transfer.** **Wrong base set** (interval, not multiplicative subgroup). Does not give
\(E^+(f(H))\) for \(H\le\mathbb F_p^\times\), \(f(x)=x^2+cx\).

### A4. Multiplicative energy of shifted subgroups

**Cite.** S. Macourt, I. D. Shkredov, I. E. Shparlinski, *Multiplicative energy of shifted
subgroups…*, Canad. J. Math. (2018); arXiv:1701.06192.

**Transfer.** \(E^\times(H+c)\), collinear triples — feeds trinomial exp sums. Not additive
energy of \((H+c)^2\).

### A5. Weil / quadratic-phase sums over small subgroups

**Cite.** A. Ostafe, I. E. Shparlinski, J. F. Voloch, *Weil sums over small subgroups*,
Math. Proc. Camb. Phil. Soc. (2023); arXiv:2211.07739.

**Quote (Thm 1.1).** For \(\deg f=n\ge 1\) and subgroup \(G\) of order \(\tau\ge p^{3/7+\varepsilon}\),
\[
S(G;f)\ll \tau\,p^{-\eta_n(\varepsilon)}.
\]
Nontrivial below the Weil threshold \(\tau\ge\sqrt p\).

**Cite (linear phases).** Di Benedetto–Garaev–Garcia–González-Sánchez–Shparlinski–
Trujillo, arXiv:2003.06165 (not Kerr–Shparlinski): for \(p^{1/4}<H<p^{1/2}\),
\(\max_a|S_a(\mathcal H)|\lesssim H^{1-31/2880}\). *(Earlier sweep misattributed \(H^{5/8}\); that
exponent is not the main theorem of 2003.06165.)*

**Cite (quadratic / Weil over \(G\)).** OSV arXiv:2211.07739 Thm 1.1: for any
\(f\in\mathbb F_p[X]\) of degree \(n\), \(\tau\ge p^{3/7+\varepsilon}\),
\(S(\mathcal G;f)\ll\tau p^{-\eta_n(\varepsilon)}\) with \(\eta_1=\eta_2=\tfrac7{27}\varepsilon\).
At \(\tau=p^{1/2}\) take \(\varepsilon=1/14\): \(\eta_2=1/54\). Uniform in all nonzero coefficient
vectors; \(f(x)=ax^2+bx\) is the binomial base case (Lemma 3.7). Full fetch:
see session notes / user Fetch 1–2 (2026-07-20).

**Transfer.** Quadratic phase \(e_p(u\,x(x+c))\) over \(H\) of size \(\sqrt p\) is covered by
OSV with saving \(p^{-1/54}\) (relative to \(\tau\)). Not a packaged “\(E^+((H+c)^2)\)” theorem.

### Prompt 1A [NOT FOUND]

- Packaged bound \(E^+\bigl(f(H)\bigr)\) or \(E^+\bigl((H+c)^2\bigr)\) for fixed quadratic \(f\),
  \(|H|\approx\sqrt p\), better than “transfer from \(E(H)\) via \(y\mapsto y^2\)”: **[NOT FOUND]** as a
  titled theorem (though \(E(H)\) + bijectivity of squaring on odd-order \(H\) reduces some
  cases).
- Sidon / \(B_2^+\) theorem specifically for \(f(H)\) with \(|H|\sim\sqrt p\): **[NOT FOUND]**
  (full quadratic residues are near-Sidon for other reasons; small \(H\) inherits from
  energy bounds only heuristically).

---

## 1B. Conic–grid counts \(\#(H\times H\cap C_\delta)\)

### B1. Line / additive-shift case = classical \(2/3\)

**Cite.** Garcia–Voloch; Heath-Brown–Konyagin; Vyugin–Shkredov arXiv:1102.1172
(sweep #17).

**Quote.** \(|H\cap(H+\delta)|\ll|H|^{2/3}\) (pointwise); multi-shift improves to
\(|H|^{1/2+\alpha_k}\); average over invariant \(Q\):
\(\sum_{\lambda\in Q}|H\cap(H+\lambda\mu_1)\cap\cdots|\le\cdots\).

**Tightness.** Shkredov: \(2/3\) “tight in some regimes” (invariant-set lower bounds
\(\gg|H|^{2/3}/\mathrm{polylog}\)).

### B2. Modular hyperbolas / boxes (Cilleruelo–Garaev)

**Cite.** J. Cilleruelo, M. Z. Garaev, *Concentration of points on two and three
dimensional modular hyperbolas*, Geom. Funct. Anal. **21** (2011) 892–904.  
Chang–Cilleruelo–Garaev–Hernández–Shparlinski–Zumalacárregui, *Points on curves in
small boxes*, Michigan Math. J. (2014).

**Transfer.** Concentration of \(xy\equiv N\) (or polynomial curves) in **boxes**, not
Cartesian products of a **small multiplicative subgroup** \(H\times H\) with \(|H|\sim\sqrt p\).
Different regime (large ambient, small box).

### B3. Corvaja–Zannier / Kerr–Mérai–Shparlinski

**Transfer.** Diophantine / S-unit analogues and related FF intersection bounds exist in
the broader literature; **no** packaged theorem found giving
\(\#(H\times H\cap C)\ll|H|^{1/2}\) for irreducible conic \(C:(x-y)(x+y+c)=\delta\) at
\(|H|\sim\sqrt p\).

### B4. \(L^2\) average over the pencil

**Cite.** Vyugin–Shkredov Thm 1.1 (average over scaled shifts of **additive**
intersections). MRSS / Shkredov \(E_3\) asymptotics give moment control of
\(r(\delta)=|H\cap(H+\delta)|\) via \(\sum_\delta r(\delta)^2\sim E(H)\).

**Transfer.** For the **line** pencil, \(\sum_\delta\#(H\times H\cap L_\delta)^2\) is essentially
additive energy — controlled at \(|H|\sim\sqrt p\) by MRSS. For a **genuine conic pencil**
\((x-y)(x+y+c)=\delta\): equivalent (after linear change) to counting solutions of a
bilinear form on \(H\times H\), closely related to \(E(H)\) / incidence — **partially**
accessible, but a clean statement
\(\sum_\delta\#(H\times H\cap C_\delta)^2\ll|H|^{2+o(1)}\) as a theorem for that specific conic
family: not found under that formulation (program’s pencil second moments are the
right object).

### Prompt 1B [NOT FOUND]

- Pointwise \(\#(H\times H\cap C)\ll|H|^{1/2}\) for irreducible conic at \(|H|\sim\sqrt p\):
  **[NOT FOUND]** (SoTA remains \(2/3\)-type / Stepanov).
- Published \(L^2\)-pencil bound \(\sum_\delta\#(H\times H\cap C_\delta)^2\ll|H|^{2+o(1)}\) for the
  specific conic \((x-y)(x+y+c)=\delta\): **[NOT FOUND]** as stated (line case reduces to
  \(E(H)\), which **is** known).

---

# Prompt 2 — Function-field model

### 2.1 Keating–Rudnick — variance in short intervals / APs

**Cite.** J. P. Keating, Z. Rudnick, *The variance of the number of prime polynomials
in short intervals and in residue classes*, IMRN **2014**; arXiv:1204.0708.  
http://www.math.tau.ac.il/~rudnick/papers/KeatingRudnickIMRNfinal.pdf

**Quote (Thm 2.1).** For short intervals \(I(A;h)=\{f:|f-A|\le q^h\}\) of monic degree-\(n\)
polynomials, \(h<n-3\):
\[
\lim_{q\to\infty}\frac1{q^{h+1}}\mathrm{Var}\,\nu(\bullet;h)=n-h-2.
\]
Critical range: interval size \(q^{h+1}\) vs ambient \(q^n\); when \(h\sim n/2\), family size is
square-root of the “field” \(q^n\).

**Input.** Katz equidistribution of \(L\)-functions of Dirichlet characters (full groups of
characters mod \(T^{n-h}\)), matrix integrals over \(U(n-h-2)\).

**No number-field analogue of the proof:** uses Deligne/Katz geometric monodromy as
\(q\to\infty\) with degrees fixed — the standard FF advantage.

### 2.2 Katz — Witt / squarefree conductor (KR questions)

**Cite.** N. M. Katz, *Witt vectors and a question of Keating and Rudnick*, IMRN 2013;
*On a question of Keating and Rudnick about primitive Dirichlet characters…*, IMRN 2013.

**Transfer.** Equidistribution over **all** primitive characters of a fixed conductor
shape as \(q\to\infty\) — not over a **subgroup / coset of size \(\sqrt q\)** inside a fixed
character group.

### 2.3 Sawin — short-interval square-root cancellation

**Cite.** W. Sawin, *Square-root cancellation for sums of factorization functions over
short intervals in function fields*, Duke Math. J. (2021); arXiv:1809.05137.

**Quote.** Approaches square-root cancellation for \(\sum_{f\in I(A;h)}\Lambda(f)\) (and related)
via étale cohomology / singular-locus dimension — stronger than RH alone for short
intervals.

**Transfer.** Geometric method with **no** classical number-field analogue. Still averages
over short intervals in \(\mathbb F_q[T]\), not Mellin averages over a character **subgroup**
of index \(\sqrt q\).

### 2.4 FFK / C&E (from sweep #16)

Katz C&E and Forey–Fresán–Kowalski equidistribute Mellin transforms over the **full**
character group of \(G(k_n)\). Coset-of-size-\(\sqrt q\) equidistribution: **[NOT FOUND]**
(sweep #16 Strand 1).

### Prompt 2 [NOT FOUND]

- Theorem: square-root cancellation for Mellin / character averages over a **subgroup
  of the character group of index \(\approx\sqrt q\)** (rather than the full group):
  **[NOT FOUND]**.
- Direct FF analogue of “\(R_3(\mu_s)\) at \(s\sim\sqrt p\)” as a theorem that transfers
  verbatim to \(\mathbb F_p\): **[NOT FOUND]** (KR/Sawin prove related **variance**
  statements, but via geometric inputs unavailable over \(\mathbb Z\)).

**Verdict on direction I.** Function fields **do** prove critical-range variance theorems
(KR, Sawin) that are open over \(\mathbb Z\), using Katz monodromy / étale cohomology.
They do **not** hand you coset-Mellin cancellation of size \(\sqrt q\); the FF win is
full-family equidistribution as \(q\to\infty\), not sparse character averages at fixed \(q\).

---

# Prompt 3 — Field design + circle STARKs

## 3A. Choosing \(p\) / domain for **provable** proximity gaps

### C1. BCIKS / ethSTARK lineage — proven vs conjectured \(\delta\)

**Cite.** Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity gaps for Reed–Solomon
codes*, J. ACM / SIAM (BCIKS20).  
StarkWare ethSTARK docs; Blocki–Lee–et al., *On the concrete security of
non-interactive FRI*, ePrint **2024/1161**.

**Quote (2024/1161, proximity selection).** Systems typically set \(\delta=1-\sqrt\rho\)
(conjectural capacity-adjacent); **provable** FRI uses smaller \(\delta\) (e.g.
\(1-\tfrac76\sqrt\rho\) from BCIKS with parameter \(m=3\)). Concrete security drops sharply
when reverting from conjecture to proven bounds.

**Cite.** SoK ePrint **2026/1367**; Crites–Stewart **2025/2046**; Chai–Fan **2026/858**,
**2026/861** — post-capacity-refutation landscape; threshold-halving / action-orbit for
proven above-Johnson soundness.

### C2. Domain size \(n\) vs \(p^{3/4}\), \(p^{1/2}\)

**Transfer.** Literature discusses **rate** \(\rho=k/n\) and proximity \(\delta\) relative to
Johnson \(1-\sqrt\rho\), not algebraic-geometry constraints \(n\ge p^{3/4}\) or \(n\le p^{1/2}\)
for making **Track A character-sum** bounds work. Field choice (BabyBear, M31,
Goldilocks) is driven by FFT-friendliness and arithmetic speed.

### Prompt 3A [NOT FOUND]

- Paper that selects FFT domain size \(\ge p^{3/4}\) or \(\le p^{1/2}\) specifically so that
  **proximity gaps / RS list bounds become theorems via number-theoretic estimates
  on \(\mu_s\)**: **[NOT FOUND]**.
- Engineering discussion linking ABF Track A regime \(s\sim\sqrt p\) to STARK parameter
  selection: **[NOT FOUND]** outside the Proximity Prize / ABF 680 circle.

## 3B. Circle STARKs / M31 / norm-one torus

### C3. Haböck–Levit–Papini — Circle STARKs

**Cite.** U. Haböck, D. Levit, S. Papini, *Circle STARKs*, ePrint **2024/278**.  
https://eprint.iacr.org/2024/278

**Quote (App. A / soundness).** “We cite the celebrated correlated agreement theorem
for Reed–Solomon codes [BSCI+20], and explain how it is taken over to circle codes.”
Circle codes are AG codes on \(x^2+y^2=1\) (genus 0 → generalized RS). Soundness of
circle FRI reduces to (weighted) CA for RS / circle codes in the list-decoding regime
\(\theta\in\bigl[(1-\rho)/2,\,1-\sqrt\rho\bigr]\).

**Transfer.** **Yes:** there is a stated CA analogue for circle codes (via the
identification with generalized RS). Same Johnson-regime limitations as ordinary FRI;
capacity form still subject to 2025 refutations. Dimension-1 FFT gap is “tame.”

### C4. Exponential sums on the norm-one torus

**Cite.** Classical: Katz GKM / Gauss sums over nonsplit tori; twisted Kloosterman;
Weil bound \(O(\sqrt p)\) for complete sums.

**Transfer.** The circle group \(C(\mathbb F_p)\) has order \(p+1\); subgroups of size
\(\sim\sqrt p\) are the natural FFT domains for circle STARKs. Published **power-saving**
bounds for incomplete / subgroup sums on the norm-one torus in the \(|H|\sim\sqrt p\)
range, parallel to Shkredov medium-size sums on \(\mathbb F_p^\times\): sparse compared to
the split case. Ostafe–Shparlinski–Voloch-style results are stated for
\(\mathbb F_p^\times\) subgroups, not systematically for \(C(\mathbb F_p)\).

### Prompt 3B [NOT FOUND]

- Dedicated exponential-sum literature for subgroups of the **norm-one torus** at
  \(|H|\approx\sqrt p\) with power saving past Weil: **[NOT FOUND]** as a developed parallel
  to Shkredov’s medium-size theory (classical complete-sum Weil applies; incomplete /
  sparse theory thinner).

---

# Annulus question: \(R_3\) / sixth moment for \(p^{1/2}\ll s\ll p^{3/4}\)

### Verdict: **partially refute** the “uncovered annulus” belief

| Quantity | \(s\le\sqrt p\) | \(p^{1/2}\ll s\ll p^{2/3}\) | \(s\sim p^{2/3}\) | \(s\to p\) |
|---|---|---|---|---|
| \(\mathsf{E}=E_2\) (4-energy) | MRSS \(\ll s^{49/20}\mathrm{polylog}\) | MRSS Thm 6.5 improves on \(s^{5/2}\) for \(s\lesssim p^{5/8}\); HBK \(s^{5/2}\) to \(p^{2/3}\) | HBK sharp \(s^{5/2}\) | trivial \(\sim s^4/p\) |
| \(E_3\) / \(T_3\) (6-linear) | MRSS \(\mathcal T_3\ll s^4\log s\) | **Shkredov FFA 2014**: asymptotic \(E_3=s^6/p^2+\)errors for \(p^{1/2}\ll s\ll p^{3/4}\) | covered | main term dominates |

**Quote (Shkredov FFA 2014).** For \(p^{1/2}\ll|\Gamma|\ll p^{3/4}\),
\(E_3(\Gamma)=|\Gamma|^6/p^2+O(\cdots)\) — a **power-saving error** past the trivial /
dense main term, using spectral / operator methods.

**Caveat for the programme’s \(R_3\).** Programme \(R_3\) is the Vinogradov count
\(\#\{a,b\in\mu_s^3:p_1(a)=p_1(b),p_2(a)=p_2(b)\}\) (power-sum matching), not exactly
\(\mathsf{E}_3(\mu_s)=\#\{x_1+x_2+x_3=y_1+y_2+y_3\}\). The annulus **is** covered for
classical additive \(E_3\); the Vinogradov \(R_3\) in the annulus may still be open
(Mansfield–Mudgal / B2_MM covers small \(s\); dense regime is trivial).

**So:** “annulus uncovered for all sixth-moment subgroup statistics” is **false**.
“Annulus uncovered for Vinogradov \(R_3\) / statement (V)” may remain **true**.

---

## Five most actionable references

1. **MRSS arXiv:1712.00410** — \(E\) at \(\sqrt p\) and Thm 6.5 in the annulus.  
2. **Shkredov FFA 30 (2014)** — \(E_3\) asymptotic for \(p^{1/2}\ll s\ll p^{3/4}\).  
3. **Ostafe–Shparlinski–Voloch arXiv:2211.07739** — Weil sums over subgroups
   \(\ge p^{3/7+\varepsilon}\).  
4. **Keating–Rudnick IMRN 2014** — FF critical-range variance (direction I model).  
5. **Haböck–Levit–Papini ePrint 2024/278** — circle CA via BCIKS transfer.

## Expert contacts

| Strand | Contact |
|---|---|
| 1A Energy / poly images | Shkredov, Shparlinski, Rudnev, Kerr |
| 1B Conic grids | Garaev, Cilleruelo†, Shparlinski |
| 2 Function fields | Rudnick, Katz, Sawin, Keating, Entin |
| 3A FRI field design | Haböck, Ben-Sasson, Chiesa/Fenzi |
| 3B Circle / torus | Haböck, Levit, Papini; exp sums: Katz, Shparlinski |
| Annulus \(E_3\) | Shkredov |
