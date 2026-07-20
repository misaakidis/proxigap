# Lit sweep #24: Vinogradov / Hua / efficient congruencing / \(\ell^2\)-decoupling — subgroups & \(\mathbb F_p\)

*2026-07-21. Object.* Three asks on technology that, over \(\mathbb Z\)-intervals, controls
quadratic Vinogradov \(J_{s,2}\) (esp. \(s=3\)) and discrete Fourier restriction for the
parabola — but with the **variable set** a multiplicative subgroup \(\mu_n\le\mathbb F_p^\times\)
(or coset/union), or with the **nesting / transference** running in finite-field /
\(p\)-adic geometry rather than short intervals.

Programme target: \(R_3(\mu_s)\ll s^3\) at \(s\sim\sqrt p\) (annealed \(J_3\sim s^{3}\);
trivial \(s^{4}\)). Record banked \(\sim s^{11/3}\) / \(s^{18/5}\).

*Cross-links:* Sweeps [#8](lit_sweep8_X0_joint_vanishing.md),
[#13](lit_sweep13_growing_w_monodromy_V.md),
[#19](lit_sweep19_cross_domain_R3_moment.md),
[#20](lit_sweep20_pointwise_FF_circle_annulus.md),
[#22](lit_sweep22_joint_PQ.md);
[annulus_R3_extension.md](annulus_R3_extension.md);
[properties_of_V.md](properties_of_V.md).

---

## Headline

| # | Ask | Verdict |
|---|---|---|
| 1 | Hua / VMVT (\(J_{s,2}\), esp. \(s=3\)) with variables in a **multiplicative subgroup** (or arbitrary sparse \(A\subseteq\mathbb F_p\)) | **Partial FOUND** — Mansfield–Mudgal (arbitrary \(A\), \(|A|\ll p^{1/2}\)): \(J_3\ll|A|^{4-1/9}\). Covers \(s=3,k=2\) as a statement; **does not** reach critical \(\lvert A\rvert^{3}\). Classical **Hua lemma on subgroups**: **[NOT FOUND]**. Named authors Wooley/Demeter EC–decoupling on \(\mu_n\): **[NOT FOUND]** |
| 2 | Efficient / nested congruencing whose nesting runs along \(\mu_{2^v}\supset\mu_{2^{v-1}}\supset\cdots\) (or any abstraction away from \(p\)-adic digits / intervals) | **Partial FOUND** — Wooley nested EC extends to **number fields** and \(\mathbb F_q(t)\) (valuation / degree filtrations); Pierce–Wooley: needs **translation–dilation invariance (TDI)** + congruence filtration. Nesting along a **multiplicative subgroup tower**: **[NOT FOUND]** |
| 3 | \(\ell^2\)-decoupling transference to \(\mathbb F_p\) / \(\delta\)-separated subsets of the parabola over \(\mathbb Z/p\) | **Partial FOUND** — \(\mathbb Q_p\) parabola decoupling (Guo–Li–Yung / Li); discrete restriction corollary in \(\mathbb F_p\) via MM Cor. 1.7 (weak). Full \(\ell^2\) **Bourgain–Demeter-style** decoupling over \(\mathbb F_p\) for \(\delta\)-caps on the parabola: **[NOT FOUND]**. Critical \(R_3\) / \(J_3\ll s^3\): **not covered** |

Net: the only published quadratic Vinogradov bound that applies **verbatim** to
\(\mu_s\) at \(s\sim\sqrt p\) is Mansfield–Mudgal’s incidence bound — weak for Target E.
EC and BD decoupling live in Henselian / archimedean worlds whose filtrations are
**additive** (\(p\)-adic / degree), not multiplicative subgroup towers.

---

## Item 1 — Hua / VMVT over multiplicative subgroups

### 1A. Mansfield–Mudgal — quadratic Vinogradov in \(\mathbb F_p\) (**best hit**)

**Cite.** S. Mansfield, A. Mudgal, *A quadratic Vinogradov mean value theorem in finite
fields*, Q. J. Math. (2024); arXiv:2310.02950.

**Exact (Thm 1.3).** For \(s\ge 3\) and \(A\subseteq\mathbb F_p\) with \(|A|\ll p^{1/2}\),
\[
J_s(A)=\#\Bigl\{x\in A^{2s}:\sum_{i=1}^{s}(x_i-x_{i+s})=\sum_{i=1}^{s}(x_i^2-x_{i+s}^2)=0\Bigr\}
\ll |A|^{2s-2-1/9}.
\]
In particular \(s=3\): \(J_3(A)\ll|A|^{4-1/9}=|A|^{35/9}\).

**What replaces the interval.** **Nothing structural** — the result is for **arbitrary**
nonempty \(A\subseteq\mathbb F_p\) in the sparse regime. Multiplicative subgroups / cosets /
unions of size \(\ll\sqrt p\) are included as special cases. Method: incidences between
\(A\times A\) and modular hyperbolae / point-line incidences — **not** Hua, **not**
efficient congruencing, **not** decoupling.

**Critical exponent \(s=3,k=2\).** Statement **covers** \(J_{3,2}\). Bound is
\(|A|^{35/9}\) vs desired annealed \(\lvert A\rvert^{3}\) (and vs trivial \(\lvert A\rvert^{4}\)).
Saving \(A^{1/9}\) only. Authors explicitly flag the gap to \(J_s\ll_\varepsilon|A|^{2s-3+\varepsilon}\)
as open (display after Thm 1.3). Dense regime \(|A|\gg p^{1/2+\cdots}\) is elementary
(Prop. 1.2: \(J_s\ll|A|^{2s-1}/p+|A|^2 p^{s-2}(\log|A|)^{2s}\)).

**Cor. 1.7 (restriction avatar).** For \(\mathfrak a\) supported on such \(A\),
\[
\|F_{\mathfrak a}\|_{L^6(\mathbb F_p^2)}\ll(\log|A|+1)^{1/2}|A|^{4/27}\|\mathfrak a\|_2,
\]
with \(F_{\mathfrak a}(x,y)=\sum_n\mathfrak a(n)e_p(xn+yn^2)\). Improves CS by
\(|A|^{1/54-o(1)}\); recovers Thm 1.3 up to \((\log|A|)^3\). Finite-field analogue of
**discrete Fourier restriction** for the parabola — still far from critical \(L^6\) /
\(J_3\sim|A|^3\).

**Programme transfer.** At \(A=\mu_s\), \(s\sim\sqrt p\): \(R_3(\mu_s)\ll s^{35/9}\).
Does **not** beat banked \(s^{11/3}\approx s^{3.667}\) (MM is \(s^{3.889}\)); confirms
the object is studied, not the Target-E exponent.

### 1B. Classical Hua over subgroups — **[NOT FOUND]**

**Classical Hua lemma** (over \(\mathbb Z\)): for Weyl sum \(g(\alpha)=\sum_{n\le X}e(\alpha n^k)\),
\[
\int_{[0,1]}|g|^{2^j}\,d\alpha\ll_\varepsilon X^{2^j-j+\varepsilon}\qquad(1\le j\le k).
\]
Interval structure + differencing / mean-value iteration.

**Search.** No statement found of Hua’s lemma (or a mean-value bound of Hua shape
for \(\sum_{x\in\Gamma}e_p(\alpha_1 x+\cdots+\alpha_k x^k)\)) with \(\Gamma\) a
**multiplicative subgroup** of \(\mathbb F_p^\times\), nor for a coset of such a
subgroup. Closest objects are:

- exponential-sum bounds over medium/small subgroups (Shkredov FFA 2014;
  Bourgain–Glibichuk–Konyagin; OSV Weil-over-subgroup) — **pointwise / \(L^\infty\)**,
  not Hua moments;
- additive energy \(E_3(\Gamma)\) (Shkredov Prop. 18; MRSS) — **one** equation
  \(\sum x_i=\sum y_i\), not the joint \((\sum x,\sum x^2)\) system.

**Flag.** Hua-on-subgroups: **[NOT FOUND]**.

### 1C. Named authors checklist (Item 1)

| Author / work | Hit? | Note |
|---|---|---|
| Mansfield–Mudgal arXiv:2310.02950 | **FOUND** | §1A; best published \(J_{s,2}\) for sparse \(A\subseteq\mathbb F_p\) |
| Mudgal, diameter-free quadratic VMVT (PLMS 2022) | adjacent | Over \(\mathbb Z\) / diameter-free sets — **not** \(\mathbb F_p\) subgroups |
| Wooley EC / nested EC | intervals / \(\mathfrak O_K\) / \(\mathbb F_q[t]\) | **not** \(\mu_n\subset\mathbb F_p\) |
| Demeter / BDG decoupling | \(\mathbb R\) (and \(\mathbb Q_p\) via Li–Guo–Yung) | **not** \(\mathbb F_p\) subgroups |
| Shkredov | \(E^+(\Gamma)\), exp sums over \(\Gamma\) | energy / Fourier, **not** \(J_{s,2}\) |
| Petrov | **[NOT FOUND]** for this ask | (character-sum / Vinogradov-bilinear literature is different “Vinogradov”) |

---

## Item 2 — Efficient congruencing abstracted from intervals

### 2A. What the method needs (Pierce / Wooley)

**Cite.** L. B. Pierce, *The Vinogradov mean value theorem [after Wooley, and
Bourgain–Demeter–Guth]*, Séminaire Bourbaki 1134 (2017); T. D. Wooley,
*Nested efficient congruencing…*, Proc. LMS **118** (2019); arXiv:1708.01220;
*Translation invariance, exponential sums, and Waring’s problem*, arXiv:1404.3508.

**Structural ingredients (exact shape).**

1. A **translation–dilation invariant (TDI)** Diophantine system: if
   \((x_i)\) solves \(\sum\varphi_j(x_i)=\sum\varphi_j(y_i)\), then so does
   \((qx_i+\xi)\) (binomial / Wronskian nonvanishing for relatives).
2. A **congruence filtration** compatible with TDI: residue classes modulo
   \(p^a\subset p^b\subset\cdots\), or degree / ideal powers in a Henselian
   setting — so that “congruence nesting” upgrades \(x\equiv y\pmod{p^a}\) to
   \(x\equiv y\pmod{p^{b}}\) with \(b>a\), shrinking the effective range
   \(X\mapsto X/p^{b}\).
3. Orthogonality via additive characters on the ambient ring.

**What replaces the interval.** In extensions already written down:

| Setting | “Interval” replaced by | Filtration |
|---|---|---|
| \(\mathbb Z\) | \(\{1,\ldots,X\}\) | \(p\)-adic digits \(p^a\mid(x-\xi)\) |
| Number field \(K\) (Wooley §15) | unit cube in \(\mathfrak O_K\) | prime-ideal powers |
| Function field \(\mathbb F_q(t)\), \(\mathrm{ch}>k\) (Wooley §17) | \(\deg\le d\) polynomials | degree / place at \(\infty\) |

Pierce (Bourbaki): EC applies to Vinogradov-type problems in number-field and
function-field settings precisely because TDI + Henselian congruence structure
survive; decoupling’s multilinear Kakeya is the obstacle that EC avoids.

### 2B. Nesting along \(\mu_{2^v}\supset\mu_{2^{v-1}}\supset\cdots\) — **[NOT FOUND]**

**Ask.** Run the “congruence nesting” along the **multiplicative** chain of
2-power subgroups (programme ladder), rather than along \(p\)-adic digits.

**Obstruction (structural, not just missing citation).**

- \(\mu_{n/2}\subset\mu_n\) is an index-2 **multiplicative** subgroup, not a
  residue class for an additive TDI system on \(\mathbb F_p\).
- Squaring \(\mu_n\to\mu_{n/2}\) is a group homomorphism, not a dilation
  \(x\mapsto qx+\xi\) preserving Vinogradov equations in the EC sense.
- In \(\mathbb F_p\) there is **no** infinite ascending congruence tower
  \(p^a\) inside a field of characteristic \(p\); EC’s nesting lives in
  \(\mathbb Z_p\) / \(\mathbb F_q[[t^{-1}]]\), not in \(\mathbb F_p\) itself.

**Search.** No paper found that formulates nested efficient congruencing with
congruence steps indexed by a tower of multiplicative subgroups of \(\mathbb F_p^\times\),
nor a “congruencing” mean-value inequality whose auxiliary mean values are
supported on successive \(\mu_{2^v}\).

**Flag.** Subgroup-tower EC: **[NOT FOUND]**.

### 2C. EC in \(\mathbb F_p\) proper — **[NOT FOUND]**

Wooley’s function-field theorem is about **polynomial rings** \(\mathbb F_q[t]\),
not about exponential sums / Vinogradov systems with variables restricted to a
subset of the **prime field** \(\mathbb F_p\). No EC proof of \(J_{s,2}(A)\) for
\(A\subseteq\mathbb F_p\) was found (MM uses incidence geometry instead).

**Critical \(s=3,k=2\).** Classical / nested EC **does** cover \(k=2\) over \(\mathbb Z\)
(elementary / divisor-type; Pierce §4 works \(k=2\) as the toy case). That does
**not** transfer to \(\mu_s\subset\mathbb F_p\).

---

## Item 3 — \(\ell^2\)-decoupling transference to \(\mathbb F_p\)

### 3A. Bourgain–Demeter parabola decoupling (real) — set-agnostic locally

**Cite.** J. Bourgain, C. Demeter, *The proof of the \(\ell^2\) decoupling conjecture*,
Ann. of Math. **182** (2015).

**Statement (shape).** For \(f\) with Fourier support in a \(\delta\)-neighborhood of the
truncated parabola, partitioned into \(\delta^{1/2}\)-caps \(\theta\),
\[
\|f\|_{L^6(\mathbb R^2)}\ll_\varepsilon\delta^{-\varepsilon}\Bigl(\sum_\theta\|f_\theta\|_{L^6}^2\Bigr)^{1/2}.
\]
Implies discrete restriction / quadratic VMVT over \(\mathbb Z\) at the critical
exponent. Cap geometry uses curvature + parabolic rescaling; **not** tied to
\(\{1,\ldots,N\}\) beyond the discrete corollary.

### 3B. \(\mathbb Q_p\) analogue — **FOUND** (not \(\mathbb F_p\))

**Cite.** S. Guo, Z. K. Li, P.-L. Yung, *Improved discrete restriction for the
parabola*, Math. Res. Lett. **30** (2023); Z. K. Li, *An introduction to decoupling
and harmonic analysis over \(\mathbb Q_p\)*, arXiv:2209.01644; also Li’s
EC-inspired \(\ell^2\) proofs for the parabola (RMI 2021).

**Exact (shape).** For odd prime \(q\), \(R\in q^{2\mathbb N}\), \(F:\mathbb Q_q^2\to\mathbb C\)
with Fourier support in a \(1/R\)-neighborhood of the \(p\)-adic parabola,
\[
\|F\|_{L^6(\mathbb Q_q^2)}\le C_{\varepsilon,q}(\log R)^{O(1)}\Bigl(\sum_{|\tau|=R^{-1/2}}\|F_\tau\|_{L^6}^2\Bigr)^{1/2}.
\]
Implies improved discrete restriction over \(\mathbb Z\) (log powers).

**What replaces the interval.** Ultrametric balls / residue classes in \(\mathbb Q_q\);
nesting is still **additive** \(q\)-adic. Delivers number-theoretic conclusions over
\(\mathbb Z\), **not** a theorem about subsets of \(\mathbb F_p\).

### 3C. Finite-field restriction / extension — adjacent, not decoupling

**Cite.** Mockenhaupt–Tao (paraboloid restriction over \(\mathbb F_q\)); Iosevich–Koh;
Rudnev–Shkredov; recent sharp endpoint extension for the **moment curve** over
finite fields (arXiv:2508.08377).

**Transfer.** These bound \(\|(fd\sigma)^\vee\|_{L^r(\mathbb F_q^n)}\) for functions on the
**full** paraboloid / moment curve in \(\mathbb F_q^n\). They are **restriction /
extension**, not \(\ell^2\)-decoupling into \(\delta\)-caps on a \(\delta\)-separated
subset. No theorem found stating BD-type \(\ell^2\) decoupling for a
\(\delta\)-net on \(\{(t,t^2):t\in S\}\subset(\mathbb Z/p)^2\) with
\(S\subseteq\mathbb F_p\) arbitrary or \(S=\mu_n\).

**Mansfield–Mudgal Cor. 1.7** (§1A) is the closest **sparse-set** Fourier-restriction
statement in \(\mathbb F_p^2\); exponents are subcritical for \(R_3\).

### 3D. Chen / Guo / Li / Zorin-Kranich — discrete / arithmetic decoupling

| Work | Domain | Transfers to \(\mathbb F_p\) parabola? |
|---|---|---|
| Guo–Zorin-Kranich (quadratic surfaces, moment manifolds) | \(\mathbb R\) | No |
| Guo–Li–Yung / Li \(\mathbb Q_p\) | \(\mathbb Q_p\) | No (local field ≠ \(\mathbb F_p\)) |
| Chang–de Dios Pont–…–Li–Madrid, fractal subsets of parabola | \(\mathbb R\) | No |
| Cook–Hughes–Li–Mudgal–Robert–Yung, decoupling reading of classical Vinogradov | \(\mathbb R\) / \(\mathbb Z\) | No |
| Decoupling for short Dirichlet sequences (APDE) | \(\mathbb R\) | Arithmetic progression structure ≠ \(\mathbb F_p\) caps |

**Flag.** \(\ell^2\)-decoupling transference principle producing BD-quality bounds for
\(\delta\)-separated subsets of the parabola over \(\mathbb Z/p\): **[NOT FOUND]**.

### 3E. Critical \(s=3,k=2\) / \(R_3\)

| Tool | Covers \(s=3,k=2\)? | Critical bound? |
|---|---|---|
| BD / \(\mathbb Q_p\) decoupling | yes over \(\mathbb Z\) / \(\mathbb Q_p\) | yes (up to \(\varepsilon\) / logs) |
| MM Thm 1.3 / Cor. 1.7 | yes in \(\mathbb F_p\) sparse | **no** (\(35/9\) vs \(3\)) |
| FF restriction (Mockenhaupt–Tao et al.) | full paraboloid | different object |
| Subgroup-tower EC / Hua | — | **[NOT FOUND]** |

---

## Programme implications

1. **Do not expect** EC or BD decoupling to drop onto the ladder
   \(\mu_{2^v}\supset\cdots\supset\mu_{2}\) by renaming “congruence class” → “coset of
   \(\mu_{n/2}\)”. The missing ingredient is TDI + additive Henselian filtration;
   multiplicative index-2 is a different symmetry (signed rung / \(\lambda\)-twist).
2. **Best external \(J_{3,2}\) on \(\mu_s\)** remains Mansfield–Mudgal \(s^{35/9}\),
   weaker than in-house / Shkredov-adjacent energy records for the single-equation
   \(E_3\), and short of Target E.
3. Live routes for \(R_3\) stay combinatorial-incidence / OSV-stratified /
   signed-rung — not a citation of Wooley or Bourgain–Demeter.

---

## Bibliography (primary)

1. Mansfield–Mudgal, arXiv:2310.02950 (Q. J. Math. 2024).
2. Wooley, arXiv:1708.01220 (Proc. LMS 2019) — nested EC; §§15,17 number/function fields.
3. Pierce, Bourbaki 1134 (2017) — EC vs decoupling; TDI discussion.
4. Bourgain–Demeter, Ann. of Math. 182 (2015) — parabola \(\ell^2\) decoupling.
5. Guo–Li–Yung, Math. Res. Lett. 30 (2023); Li, arXiv:2209.01644 — \(\mathbb Q_p\) decoupling.
6. Shkredov, FFA 30 (2014) — exp sums / energy over medium subgroups (adjacent).
7. Mockenhaupt–Tao et al. — FF restriction (adjacent, not decoupling).
