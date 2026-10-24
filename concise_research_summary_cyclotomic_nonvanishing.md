# Concise research summary: cyclotomic nonvanishing, fold/unfold, and common mathematical structure

**Prepared:** 24 October 2026  
**Purpose:** A shorter companion to `research_dossier_cyclotomic_nonvanishing_fold_unfold_20261023.md`. This document preserves the main setup, equations, reductions, what was learned from unsuccessful approaches, and the exact open targets—without reproducing the full archive.

## Executive summary

The central problem is a coefficient-nonvanishing conjecture for a polynomial formed by deleting two roots from a complete antipodal section of the roots of unity. Several exact reformulations have been found:

1. a **quotient recurrence** expressing each target coefficient as a sum of section coefficients;
2. an **injectivity criterion** on the complete section;
3. an **integer polynomial divisibility criterion** equivalent to a putative zero;
4. a **binary carry / sheet-balance system** that removes roots-of-unity notation;
5. a **fold/unfold tower** which exposes the base obstruction and the lift bits at each conductor scale.

These formulations are exact, but the universal nonvanishing conjecture remains **unproved**. The hard region is the middle coefficients of near-full, two-defect bases. Their first parity layer can pass; cancellations can occur between terms at the same cyclotomic valuation; and finite-depth congruences do not suffice because examples may survive many layers.

A wider Reed–Solomon proximity-gap programme was also organized around a structured-plus-random counting bound. Its entropy threshold formulas are conditional on a family-classification/counting conjecture and are not an unconditional theorem.

---

## 1. Core problem: exact statement

Let

\[
M=2^m,\qquad N=2M=2^{m+1},
\]

let \(\zeta\) be a primitive \(N\)-th root of unity, and let \(G\subset\mu_N\) be a **complete antipodal section**: exactly one representative from each pair \(\{x,-x\}\), so \(|G|=M\). Define

\[
E_G(X)=\prod_{g\in G}(1+gX)=\sum_{k=0}^M c_kX^k.
\]

For distinct \(u,v\in G\), remove those two elements:

\[
P(X)=\prod_{g\in G\setminus\{u,v\}}(1+gX)
=\sum_{r=0}^{M-2}a_rX^r,
\qquad a_r=e_r(G\setminus\{u,v\}).
\]

**Target conjecture:**

\[
\boxed{a_r\ne0\quad\text{for every }0\le r\le M-2.}
\]

The endpoints are immediate: \(a_0=1\) and \(a_{M-2}\) is a product of nonzero roots. The conjecture is about the interior coefficients.

A broader **pair-free base conjecture** asks for nonvanishing of elementary symmetric records for arbitrary distinct exponent classes with one signed lift per antipodal pair. The two-defect problem is a more structured near-full instance and is the more focused target.

## 2. Main exact identities

### 2.1 Complete-section fold identity

Because the squares \(g^2\) range through \(\mu_M\),

\[
\begin{aligned}
E_G(X)E_G(-X)
&=\prod_{g\in G}(1-g^2X^2)\\
&=\prod_{\omega\in\mu_M}(1-\omega X^2)\\
&=1-X^{2M}.
\end{aligned}
\]

Thus

\[
\boxed{E_G(X)E_G(-X)=1-X^{2M}.}\tag{1}
\]

For any finite set \(G\), not necessarily a complete section,

\[
E_G(X)E_G(-X)=E_{G^2}(-X^2),
\]

where \(G^2=\{g^2:g\in G\}\). Coefficient comparison gives the Graeffe/root-squaring relation

\[
\boxed{e_k(G^2)=e_k(G)^2+2\sum_{i=0}^{k-1}(-1)^{i+k}e_i(G)e_{2k-i}(G).}\tag{2}
\]

Out-of-range coefficients are zero.

### 2.2 Two-defect autocorrelation

Since \(E_G(X)=(1+uX)(1+vX)P(X)\),

\[
\boxed{P(X)P(-X)=\frac{1-X^{2M}}{(1-u^2X^2)(1-v^2X^2)}.}\tag{3}
\]

Writing \(P(X)=\sum_i a_iX^i\), the coefficient of \(X^{2r}\), for \(2r<2M\), yields

\[
\boxed{H_r(u^2,v^2)=(-1)^r a_r^2+2\sum_{i=0}^{r-1}(-1)^i a_i a_{2r-i},}\tag{4}
\]

where \(H_r(A,B)=\sum_{j=0}^{r}A^jB^{r-j}\).

This is an exact constraint, but not a positivity proof: cyclotomic coefficients and cross terms can cancel.

### 2.3 Quotient recurrence — the principal local formula

Set

\[
H_s(u,v)=\sum_{j=0}^{s}u^jv^{s-j}.
\]

Using

\[
\frac{1}{(1+uX)(1+vX)}=\sum_{s\ge0}(-1)^sH_s(u,v)X^s,
\]

we obtain

\[
\boxed{a_r=\sum_{s=0}^{r}(-1)^sH_s(u,v)c_{r-s}.}\tag{5}
\]

Hence the target zero is a cancellation among the terms \(H_s(u,v)c_{r-s}\).

### 2.4 Cyclotomic valuations and resonance

Let

\[
\frac uv=\zeta^D,\qquad \alpha=v_2(D)<m,
\qquad L=2^{m+1-\alpha},
\]

so \(L\) is the order of \(u/v\). For \(u\ne v\),

\[
H_s(u,v)=\frac{u^{s+1}-v^{s+1}}{u-v},
\]

and therefore

\[
\boxed{H_s(u,v)=0\iff L\mid s+1.}\tag{6}
\]

With \(\pi=1-\zeta\), normalized by \(v_\pi(\pi)=1\), the recorded valuation formulas are

\[
\boxed{v_\pi(1-\zeta^d)=2^{v_2(d)},\qquad v_\pi(2)=M,}\tag{7}
\]

for nonzero exponents modulo \(N\), and, when \(H_s\ne0\),

\[
\boxed{v_\pi(H_s(u,v))=2^\alpha\bigl(2^{v_2(s+1)}-1\bigr).}\tag{8}
\]

For complete-section coefficients, the notes use

\[
\boxed{v_\pi(c_k)=M-2^{v_2(k)},\qquad 1\le k<M.}\tag{9}
\]

Consequently the valuation of a nonzero term in (5), for \(r-s\ge1\), is

\[
v_\pi(H_sc_{r-s})=2^\alpha(2^{v_2(s+1)}-1)+M-2^{v_2(r-s)}.
\]

A **unique** least-valuation term would prove nonvanishing. But the general “no tied minimum” claim was later rejected: tied terms may cancel. Some earlier parity/resonance classifications were proposed from this formula, but the dossier explicitly says to re-audit the special-case derivations before treating them as theorems.

## 3. Two equivalent ways to isolate the obstruction

### 3.1 Injectivity reformulation

Define the truncated section polynomial

\[
E_G^{(\le r)}(X)=\sum_{k=0}^{r}c_kX^k
\]

and

\[
F_r(x)=x^{r+1}E_G^{(\le r)}(-1/x)
=\sum_{k=0}^{r}(-1)^kc_kx^{r+1-k}.
\]

Direct subtraction gives

\[
\boxed{F_r(u)-F_r(v)=(-1)^r(u-v)a_r.}\tag{10}
\]

Thus, for a fixed \(r\), the target is equivalent to

\[
\boxed{F_r\text{ is injective on }G.}\tag{11}
\]

This shifts the problem from bounding individual summands to proving a global injectivity property on the section. It is a reformulation, not yet a proof.

### 3.2 Integer polynomial divisibility and binary carries

Represent the complete section by lift bits

\[
G=\{(-1)^{\varepsilon_a}\zeta^a:0\le a<M\},\qquad \varepsilon_a\in\{0,1\}.
\]

For deleted indices \(i,j\), let \(B=\{0,\ldots,M-1\}\setminus\{i,j\}\). For a subset \(S\subseteq B\), write

\[
\sigma(S)=\sum_{a\in S}a,\qquad \varepsilon(S)=\sum_{a\in S}\varepsilon_a,
\]

and define

\[
\boxed{Q_r(T)=\sum_{\substack{S\subseteq B\\|S|=r}}(-1)^{\varepsilon(S)}T^{\sigma(S)}\in\mathbb Z[T].}\tag{12}
\]

Then \(a_r=Q_r(\zeta)\). Since the minimal polynomial of \(\zeta\) is \(T^M+1\),

\[
\boxed{a_r=0\iff T^M+1\text{ divides }Q_r(T)\text{ in }\mathbb Z[T].}\tag{13}
\]

A hypothetical zero can therefore be studied entirely as integer polynomial divisibility.

Expand at \(T=1+Z\):

\[
Q_r(1+Z)=\sum_n b_nZ^n,\qquad R_r(1+Z)=\sum_n q_nZ^n,
\]

if \(Q_r=(T^M+1)R_r\). Then

\[
b_n=\sum_{|S|=r}(-1)^{\varepsilon(S)}{\sigma(S)\choose n},\tag{14}
\]

and coefficient comparison gives

\[
\boxed{b_n=2q_n+\sum_{j=1}^{\min(n,M-1)}{M\choose j}q_{n-j}+\mathbf1_{n\ge M}q_{n-M}.}\tag{15}
\]

Since \(M\) is a power of two, all \({M\choose j}\) with \(0<j<M\) are even. Necessary conditions include

\[
\boxed{b_n\equiv0\pmod2\quad(0\le n<M),}\tag{16}
\]

and

\[
\boxed{b_M\equiv q_0\equiv b_0/2\pmod2.}\tag{17}
\]

By Lucas' theorem, \({n\choose M}\equiv\lfloor n/M\rfloor\pmod2\). Define the binary carry bit

\[
\kappa(S)=\left\lfloor\frac{\sigma(S)}M\right\rfloor\pmod2.
\]

Then the first horizon relation is

\[
\boxed{\sum_{|S|=r}\kappa(S)\equiv
\frac12 e_r(\{(-1)^{\varepsilon_a}:a\in B\})\pmod2.}\tag{18}
\]

This is a precise necessary condition on the parity of subset sums crossing the \(M\)-boundary. Higher equations in (15) form the **full carry tower**. A bounded initial segment is not known to force contradiction.

A special strict-resonance calculation in the archive reports an additional parity obstruction in a subcase (ruling out some \(r\equiv3\pmod8\) cases), but its own status is “partial only”; it should be re-derived independently before being cited as a theorem. It does not remove all resonant cases.

## 4. Fold/unfold and sheet-balance view

The roots form a tower under squaring:

\[
\pi:\mu_N\to\mu_{N/2},\qquad x\mapsto x^2,\qquad \ker\pi=\{\pm1\}.
\]

One fold reduces the conductor by a factor of two; unfolding chooses lifts / sign bits. Two exact decimations were identified.

### 4.1 Split exponent parity (“frequency” decimation)

Write \(G=G_0\sqcup\zeta G_1\), with \(G_0,G_1\subset\mu_M\). Then

\[
\boxed{E_G(X)=E_{G_0}(X)E_{G_1}(\zeta X),}\tag{19}
\]

so

\[
\boxed{e_r(G)=\sum_j\zeta^j e_j(G_1)e_{r-j}(G_0).}\tag{20}
\]

Separating even and odd powers of \(\zeta\) yields two lower-conductor equations if a coefficient vanishes. More generally split into exponent classes modulo \(2^k\).

### 4.2 Fold the roots (“time” decimation)

The Graeffe identity (2) relates coefficients before and after squaring the roots. At the combinatorial level, records decompose into folded bulk plus defect data. At the polynomial level, coefficients form a radix-2 convolution of contributions from successive fold rungs.

### 4.3 Fibre/lift coordinates

At a general prime-power conductor \(N=p^k\), put \(Q=N/p\), let base exponent classes be \(\beta_i\in\mathbb Z/Q\), and choose lifts \(\tau_i\in\mathbb Z/p\):

\[
G_\tau=\{\zeta^{\beta_i+Q\tau_i}\}.
\]

For an \(r\)-subset \(T\), let \(\beta(T)=\sum_{i\in T}\beta_i\). Then

\[
\boxed{e_r(G_\tau)=\sum_{|T|=r}\zeta^{\beta(T)}\zeta_p^{\langle1_T,\tau\rangle}.}\tag{21}
\]

This is a Fourier transform over the lift coordinates, restricted to the Hamming-weight-\(r\) slice. For odd \(p\), higher valuation layers correspond to vanishing moments of carry values modulo \(p\); at \(p=2\), the corresponding constraints are congruences on sheet differences modulo increasing powers of two. Layer 1 depends only on the base subset-sum distribution; layer 2 becomes a linear system in lift bits; deeper layers are higher-degree constraints.

**Key isolation:** complete bases fail already at the first layer, but a near-full base with two deleted points can satisfy that layer. The proof must use the special two-defect structure and/or the entire carry/lift tower, not merely the first parity condition.

### 4.4 Eliminate roots of unity: alternating sheet balance

For a pair-free set \(G=\{s_i\zeta^{b_i}\}\), with distinct \(b_i\in\{0,\ldots,M-1\}\) and \(s_i\in\{\pm1\}\), define

\[
\Psi_r(z)=\sum_{|S|=r}s^S z^{\sum_{i\in S}b_i}
=[u^r]\prod_i(1+s_iuz^{b_i})\in\mathbb Z[z].
\]

Then

\[
\boxed{e_r(G)=0\iff z^M+1\mid\Psi_r(z).}\tag{22}
\]

Split \(\Psi_r(z)=\sum_q z^{qM}A_q(z)\) with \(\deg A_q<M\). Since \(\zeta^M=-1\) and \(1,\zeta,\ldots,\zeta^{M-1}\) are linearly independent over \(\mathbb Q\),

\[
\boxed{e_r(G)=0\iff \sum_q(-1)^qA_q(z)\equiv0\text{ as a polynomial}.}\tag{23}
\]

Equivalently, within every folded-sum fibre, the combined exponent-carry bit and lift-sign bit must balance equally between the two sheets. The base conjecture says this cannot happen simultaneously for all fibres, apart from genuine fold/orbit mechanisms. Proving that rigidity is an exact finite-combinatorial route to the problem.

## 5. Additional useful reductions

### 5.1 Full bases and arcs

The archived tower notes prove the **full-base first-layer obstruction**: for a full base, the first layer already fails for every lift; hence the complete-section coefficients are nonzero and have

\[
v_\pi(e_r(G))<M.
\]

This does not extend directly to a near-full base after deleting two indices.

For the arc \(A_n=\{1,\zeta,\ldots,\zeta^{n-1}\}\),

\[
\boxed{e_r(A_n)=\zeta^{r(r-1)/2}{n\brack r}_\zeta,}\tag{24}
\]

and the Gaussian-binomial valuation is described by weighted binary carries. This supplies a Kummer-style carry formula for arcs, but arbitrary pair-free sets have colliding subset sums and additional cancellation, so the arc result is not a general proof.

### 5.2 Two-point extension as a Möbius involution

For a core \(G''\), assuming \(e_{r-2}(G'')\ne0\), set

\[
\alpha=\frac{e_{r-1}(G'')}{e_{r-2}(G'')},\qquad
\beta=\frac{e_r(G'')}{e_{r-2}(G'')}.
\]

Then

\[
\boxed{e_r(G''\cup\{x,y\})=e_r(G'')+(x+y)e_{r-1}(G'')+xy e_{r-2}(G'').}\tag{25}
\]

A zero extension satisfies

\[
\boxed{(x+\alpha)(y+\alpha)=\alpha^2-\beta,\qquad
y=-\frac{\alpha x+\beta}{x+\alpha}.}\tag{26}
\]

The second expression is a Möbius involution. It organizes zero extensions, but the missing step is to classify which torsion points of the roots-of-unity set it can map to other roots in the set.

### 5.3 Middle coefficient, cosine sums and Fourier view

For \(|G|=2r\), complement-pairing of \(r\)-subsets gives a middle coefficient expressible as a root-of-unity prefactor times a real sum of cosines of subset-sum differences. The middle zero problem becomes a classwise sign-balance problem. It does **not** become a positivity problem: cosine terms may have mixed signs.

A separate rotation formula expresses records as Fourier coefficients of a real cosine-product sequence. Again, Fourier/realness structure constrains the problem but does not itself rule out a zero.

## 6. What was tried—and why it did not close the proof

1. **Least-valuation / “no tied minima.”** Unique least valuation works in an individual case. A universal no-tie lemma was retracted: tied terms may cancel. Therefore it cannot prove all coefficients nonzero without a separate analysis of the tied leading terms.
2. **Bounded congruences mod 2, 4, etc.** The first carry layer is exact and useful, but two-defect bases can pass it. Experiments and the tower show surviving cases at deeper layers; no fixed finite truncation is known to force a contradiction.
3. **Archimedean positivity.** Coefficients are sums of complex phases / cosines with mixed signs. Real-valued formulations help expose symmetry but do not yield universal positivity.
4. **Norms, Parseval, squared balance.** Useful identities and bounds, but they often reduce to Parseval/energy conservation and do not distinguish a true zero from cancellation-compatible configurations.
5. **A single antipodal-pair argument for the middle coefficient.** Corrected: the presence of an antipodal pair alone does not force the middle record to vanish; extra pinned-ratio conditions are required.
6. **Laurent/torsion-coset classification.** Can handle some structured families but is not yet uniform enough to classify every near-full pair-free lift.
7. **Ambient coefficient-matrix rank.** Not enough: a rank statement on an unrestricted vector does not imply codimension or entropy loss on the constrained algebraic image of the core. Need restricted codimension/Jacobian-rank control and a uniform counting bound.
8. **Applying single-record phase pairing to a weighted window.** Invalid without extra conditions, because different subset sizes are weighted by different shifted-window values.
9. **Averaging over lines or primes.** Random-line experiments do not prove a worst-case bound for every line and every permitted prime.
10. **Paracompactness / local-to-global analogy.** The intuition “local obstructions should glue into a global obstruction” is evocative, but no cover, sheaf, or partition-of-unity construction has been found that preserves the cyclotomic identities. It is not currently a proof method.

## 7. Computation and status of evidence

The source archive reports exhaustive searches at small conductors and sizes, plus random-line tests for small Reed–Solomon instances. Recorded pair-free searches at conductors 32 and 64 found no counterexample in the enumerated size range \(g\le8\). Full-base first-layer calculations agree with the theorem. Random-line data were consistent with the Poisson benchmark at tested toy sizes. These are **finite diagnostics, not general proofs**.

The tower experiments also show that some two-defect/middle records survive multiple carry layers; 2-adic depth can grow with the conductor. This is why a strategy relying only on a small fixed number of congruences is structurally inadequate.

## 8. Wider Reed–Solomon proximity-gap programme (conditional)

This is related to, but distinct from, the cyclotomic base conjecture.

Let \(N=2^n\), let \(p\) be prime with \(N\mid p-1\), and for \(A\subseteq\mu_N\) define

\[
p_j(A)=\sum_{x\in A}x^j,
\]

and

\[
\mathcal N(p;N,j,h)=\#\{A\subseteq\mu_N:|A|=j,\ p_1(A)=\cdots=p_h(A)=0\text{ in }\mathbb F_p\}.
\]

The intended outer result separates structured symmetry families from genuinely random finite-field solutions. A random-line heuristic/benchmark is approximately

\[
\mathcal R\asymp {N\choose t}p^{-(a-1)},
\]

with parameters set by the code rate, distance and gap. The proposed theorem is a **structured-plus-random** upper bound; the universal field-level random-excess statement (“Conjecture B” in the long dossier) remains conjectural.

For structured families with symmetry group \(H\), orbit alphabet polynomial \(P_H(Y)=\sum_{\alpha\in A_H}Y^{w(\alpha)}\), and occupancy target \(s q\), the count is

\[
\boxed{L_H(q,s)=[Y^{sq}]P_H(Y)^q.}\tag{27}
\]

For any \(Y>0\),

\[
L_H(q,s)\le \frac{P_H(Y)^q}{Y^{sq}},
\]

defining the per-orbit entropy bound

\[
\boxed{h_H(\rho)=\frac1{|H|}\inf_{Y>0}\log_2\frac{P_H(Y)}{Y^{s_H(\rho)}}.}\tag{28}
\]

If the fold horizon size is \(N_h=b_H/g_{\rm gap}\), the structured exponent is

\[
\boxed{\log_2L_H\le \frac{b_Hh_H(\rho)}{g_{\rm gap}}
=\frac{c_H(\rho)}{2g_{\rm gap}},\qquad c_H=2b_Hh_H.}\tag{29}
\]

If (and only if) the symmetry-family list is complete at the leading exponential scale and the relevant distinctness/counting hypotheses hold, a target error \(\varepsilon\le2^{-\lambda}\) with a bound \(\varepsilon\le L/p\) leads conditionally to

\[
\boxed{g_{\rm gap}\ge\frac{c^*(\rho)}{2(\log_2 p-\lambda)},\qquad
\delta\le1-\rho-\frac{c^*(\rho)}{2(\log_2 p-\lambda)}.}\tag{30}
\]

The formula is useful, but its theorem-level use depends on an open classification/counting hypothesis. Do not present it as unconditional.

For shifted windows, if \(L(T)=\sum_m\beta_m e_m(T)\) and \(B,X\) are disjoint, the exact coproduct identity is

\[
\boxed{L(B\sqcup X)=\sum_q e_q(X)L^{(q)}(B),\quad
L^{(q)}(B)=\sum_m\beta_m e_{m-q}(B).}\tag{31}
\]

A moving-root/character expansion gives coefficient equations \(\sum_q C_{q,\mu}L^{(q)}(B)=0\) for every character \(\mu\). Product-character separation and isolated zero-sum-circuit lemmas are proved under stated regularity/separation hypotheses, but overlapping circuits, nested cores, and uniform entropy savings remain open. Ambient matrix rank alone does not resolve this.

## 9. Exact open targets and suggested next moves

### Target A — two-defect nonvanishing

For every permitted \(i,j,r\), prove that no sign assignment can satisfy

\[
Q_r(T)\equiv0\pmod{T^M+1},
\]

equivalently prove injectivity of \(F_r\) on \(G\). Best focus: exploit that the base is exactly \(\mathbb Z/M\) with two deleted indices, rather than attacking all pair-free sets at once.

### Target B — sheet-balance rigidity

Prove that no non-antipodal lift/sign vector balances the two sheets in every folded subset-sum fibre simultaneously. This is the same obstruction expressed as finite combinatorics.

### Target C — outer window/entropy rigidity

For every relevant consecutive coefficient window, prove that low restricted character rank forces a genuine fold/orbit stabilizer, and that every other stratum has enough codimension to produce a uniform entropy/counting deficit. This needs explicit treatment of overlapping circuits, zero-displacement relations and nested cores.

### Recommended workflow

1. Re-derive and test every special resonance parity formula, especially the strict-resonance carry obstruction.
2. Work directly with the two deleted indices and the entire recurrence (15), rather than extrapolating a bounded layer.
3. Use (10) to seek a structural injection theorem for \(F_r\).
4. Convert any alleged zero into both the integer divisibility condition (13) and sheet balance (23), and check whether the two constraints add independent information.
5. In the outer theorem, distinguish ambient rank from rank/codimension on the constrained core variety and supply uniform degree/count estimates.
6. Label finite searches and conditional implications as such. The central conjecture is still open in the archive.

## 10. The “same mathematics applies” thread from the session

The conversation briefly broadened to physical quantities—time, distance, energy, potential, resistance, speed, tension, equilibrium, matter, radiation and conserved quantities—and the possibility of hidden variables.

The shared abstract framework is:

\[
\boxed{\text{state}\;\longrightarrow\;\text{dynamics}\;\longrightarrow\;\text{constraints/invariants}\;\longrightarrow\;\text{observables}.}
\]

A system state is \(x_t\); its evolution can be written \(x_{t+\Delta t}=\Phi_{\Delta t}(x_t)\); an observable is \(q_i=f_i(x_t)\). A conserved observable obeys

\[
C(\Phi_{\Delta t}(x))=C(x).
\]

Different physical domains can share this mathematical structure without making their quantities interchangeable. Units encode dimensions: e.g. distance is length, speed has dimension \(LT^{-1}\), energy \(ML^2T^{-2}\), force/tension \(MLT^{-2}\), and electric potential and resistance have their own derived dimensions. Thermal equilibrium is a condition, not a unit; matter and radiation are not single scalar quantities.

If the state is uncertain, information-theoretic quantities add a common statistical layer:

\[
H(X)=-\sum_xp(x)\log p(x),\qquad I(X;Y)=H(X)-H(X\mid Y).
\]

The discussion connected this to **Infotropic Efficiency** as a possible cross-domain measure of useful/effective information relative to internal uncertainty/entropy during system evolution. It remains a research proposal requiring operational definitions, choice of state variables, empirical tests, and careful separation of representation-dependent quantities from physical invariants. A shared mathematical language does not itself prove a hidden universal variable.

The paracompact-space link was treated as a possible local-to-global analogy: partitions of unity glue local data in topology, but no concrete construction was found that translates that machinery into the finite cyclotomic divisibility problem. For now it contributes intuition only.

## 11. Final status table

| Item | Status | What it gives / does not give |
|---|---|---|
| Complete-section identity (1) | Exact | Fold symmetry; does not alone prove two-defect result |
| Two-defect autocorrelation (3)–(4) | Exact | Nonlinear coefficient constraints, not positivity |
| Quotient recurrence (5) | Exact | Makes every possible cancellation explicit |
| Valuation/resonance formulas (6)–(9) | Exact under stated conditions | Unique lowest term can help; tied terms remain dangerous |
| Injectivity identity (10) | Exact | Equivalent global formulation; injectivity unproved |
| Divisibility/carry recurrence (12)–(18) | Exact necessary framework | Full tower is the obstruction; bounded layers fail to close it |
| Fold/unfold and sheet balance (19)–(23) | Exact reductions | Identifies base/fibre obstruction; global rigidity unproved |
| Full-base first-layer theorem | Proved in archived notes | Does not extend immediately after two deletions |
| Arc Gaussian-binomial/carry formula (24) | Proved in archived notes | Arcs are special; arbitrary collisions complicate extension |
| Möbius two-point extension (25)–(26) | Exact reduction | Torsion-point classification missing |
| Finite computations | Empirical | Support conjecture at tested sizes only |
| Two-defect nonvanishing | **Open** | Main unresolved result |
| Pair-free sheet-balance rigidity | **Open** | Equivalent broader base obstruction |
| Reed–Solomon random-excess / optimal family count | **Conjectural/conditional** | Entropy thresholds depend on classification and uniform counting |
| Infotropic common-math connection | Research direction | Needs formal operationalization; no universal hidden quantity established |

## Source relationship

This is a **compressed companion**, not a replacement for the full dossier. For derivation details, historical formula variants, larger tower experiments, and the five preserved source notes, consult:

- `research_dossier_cyclotomic_nonvanishing_fold_unfold_20261023.md`

Use the long dossier’s correction ledger where an archived historical claim conflicts with a later correction. Most importantly: do not use “no tied minimal valuation,” ambient matrix rank, a bounded congruence layer, or finite computation as if it were a proof of the global conjecture.
