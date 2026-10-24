# Research dossier: cyclotomic coefficient nonvanishing, fold/unfold reductions, and the cross-domain mathematics thread

**Compiled:** 23 October 2026  
**Purpose:** durable technical record of the problem formulation, exact identities, reductions, proof attempts, diagnostics, corrections, and remaining gaps.  
**Status:** the central nonvanishing conjecture and the full structured-plus-random proximity theorem remain **unproved**. This dossier deliberately separates identities from conjectures and preserves the earlier technical notes in full at the end.

## How to read this dossier

Status labels used throughout:

- **[P] Exact/proved in the cited derivation** — an identity, lemma, or theorem with an actual derivation in the working notes.
- **[D] Derived formulation / conditional consequence** — follows once stated assumptions hold, or is a proposed unification of proved ingredients.
- **[T]/[M] Tested/measured** — supported by finite enumeration or numerical experiments, not a general theorem.
- **[C] Conjectural / missing lemma** — the point still to prove.
- **[X] Correction** — a previous assertion that was retracted, sharpened, or shown insufficient.

The appendices reproduce the underlying notes from 21–22 October 2026 verbatim. They include some historical claims later corrected elsewhere in the archive. The synthesis and the correction ledger here take precedence whenever the documents conflict. The included archive is not a claim that every archived research assertion was independently re-proved during this compilation.

---

# Part I — The exact coefficient problem and its isolation

## 1. The current core target

Let

\[
M=2^m,\qquad N=2M=2^{m+1},
\]

and let \(\zeta\) be a primitive \(N\)-th root of unity. A **complete antipodal section** \(G\subset\mu_N\) contains exactly one member of each pair \(\{x,-x\}\); hence \(|G|=M\). Define

\[
E_G(X)=\prod_{g\in G}(1+gX)=\sum_{k=0}^{M}c_kX^k.
\]

For distinct \(u,v\in G\), remove those two roots and write

\[
P(X)=\prod_{g\in G\setminus\{u,v\}}(1+gX)
=\sum_{r=0}^{M-2}a_rX^r,
\qquad a_r=e_r(G\setminus\{u,v\}).
\]

**Target conjecture (two-defect nonvanishing):**

\[
\boxed{a_r\ne0\quad\text{for every }0\le r\le M-2.}
\]

The endpoint cases \(a_0=1\) and \(a_{M-2}=\prod_{g\ne u,v}g\ne0\) are immediate. The content is in the interior coefficients.

This is a special near-full case of the broader **pair-free coefficient problem** (called `(K1)` in the tower notes): for a set of distinct exponents modulo \(M\), choose one lift from each antipodal pair and ask whether any elementary symmetric record can vanish. The two-defect target is more structured than the arbitrary pair-free case: it is obtained from a complete section by deleting two specified elements.

## 2. Wider problem from which the core was isolated

There are two nested mathematical problems in the working notes; they must not be conflated.

### 2.1 Base cyclotomic nonvanishing problem

For a pair-free set

\[
G=\{s_i\zeta^{b_i}:1\le i\le g\},\qquad
b_i\in\{0,\dots,M-1\}\text{ distinct},\quad s_i\in\{\pm1\},
\]

ask whether

\[
e_r(G)=\sum_{|S|=r}\prod_{i\in S}s_i\;\zeta^{\sum_{i\in S}b_i}\ne0
\]

for all nontrivial \(r\). The notes call this the **fold-injective / pair-free base conjecture**. Extreme layers are known; the hard part is the middle layers where many subset sums can collide and cancel.

### 2.2 The larger Reed–Solomon proximity-gap problem

Let \(N=2^n\), let \(p\) be a prime with \(N\mid p-1\), and evaluate a Reed–Solomon code on \(\mu_N\subset\mathbb F_p\). Write

\[
\rho=\frac{k}{N},\qquad t=\delta N,\qquad g_{\rm gap}=1-\rho-\delta,\qquad a=g_{\rm gap}N,\qquad b=\log_2p.
\]

For a subset \(A\subseteq\mu_N\), define the power sums

\[
p_j(A)=\sum_{x\in A}x^j
\]

and the line-free count

\[
\mathcal N(p;N,j,h)=
\#\{A\subseteq\mu_N:|A|=j,\ p_1(A)=\cdots=p_h(A)=0\text{ in }\mathbb F_p\}.
\]

A bad set on an affine line of codewords produces a point in such a moment/power-sum locus. The tube reduction recorded in the source notes is

\[
\varepsilon(\delta)\le \operatorname{poly}(N)\max_j\mathcal N(p;N,j,h),\qquad h\asymp a,
\]

with the exact parameters set by the relevant code/line formulation. For a uniformly random line, a fixed set is bad with probability approximately

\[
p^{-(a-1)}(1+O(1/p)),
\]

so the random benchmark is

\[
\mathcal R\asymp {N\choose t}p^{-(a-1)}.
\]

The global aim is a **structured-plus-random** bound: characteristic-zero/fold-closed families contribute a structured excess; genuinely unstructured finite-field solutions contribute at the random rate. The broader field statement is Conjecture B below. The two-defect coefficient conjecture sits on the characteristic-zero/fold-injective side of this larger programme.

## 3. Exact section identities

### 3.1 Antipodal product identity [P]

Because \(G\) chooses one representative from every \(\{x,-x\}\), the squares \(g^2\) run once through \(\mu_M\). Therefore

\[
\begin{aligned}
E_G(X)E_G(-X)
&=\prod_{g\in G}(1+gX)(1-gX)\\
&=\prod_{g\in G}(1-g^2X^2)\\
&=\prod_{\omega\in\mu_M}(1-\omega X^2)\\
&=1-X^{2M}.
\end{aligned}
\]

Thus

\[
\boxed{E_G(X)E_G(-X)=1-X^{2M}.}\tag{3.1}
\]

For any pair-free set \(G\) (not necessarily a complete section), the analogous exact fold identity is

\[
E_G(X)E_G(-X)=E_{G^2}(-X^2),\qquad
E_{G^2}(Y)=\prod_{g\in G}(1+g^2Y).
\]

Comparing coefficients yields the Graeffe/root-squaring relation

\[
\boxed{
e_k(G^2)=e_k(G)^2+2\sum_{i=0}^{k-1}(-1)^{i+k}e_i(G)e_{2k-i}(G).\n}\tag{3.2}
\]

Out-of-range coefficients are zero.

### 3.2 Removing two factors [P]

Since \(E_G(X)=(1+uX)(1+vX)P(X)\),

\[
\boxed{P(X)P(-X)=
\frac{1-X^{2M}}{(1-u^2X^2)(1-v^2X^2)}.}\tag{3.3}
\]

Write \(P(X)=\sum_i a_iX^i\). Comparing the coefficient of \(X^{2r}\) in (3.3), for \(2r<2M\), gives

\[
\boxed{
H_r(u^2,v^2)=(-1)^r a_r^2+
2\sum_{i=0}^{r-1}(-1)^i a_i a_{2r-i},
}\tag{3.4}
\]

where

\[
H_r(A,B)=\sum_{j=0}^{r}A^jB^{r-j}.
\]

**What this provides:** exact nonlinear autocorrelation constraints on the coefficients. **What it does not provide:** a sign/positivity argument, because the coefficients live in a cyclotomic field and the cross terms may cancel.

## 4. Exact quotient recurrence for the desired coefficients

For \(s\ge0\), define

\[
H_s(u,v)=\sum_{j=0}^{s}u^jv^{s-j}.
\]

The formal power-series identity

\[
\frac1{(1+uX)(1+vX)}
=\sum_{s\ge0}(-1)^sH_s(u,v)X^s
\]

implies

\[
P(X)=E_G(X)\sum_{s\ge0}(-1)^sH_s(u,v)X^s.
\]

Taking the coefficient of \(X^r\) gives the exact formula

\[
\boxed{a_r=\sum_{s=0}^{r}(-1)^sH_s(u,v)c_{r-s}.}\tag{4.1}
\]

This is the main local formula for the two-defect problem. The possible zero is a cancellation among the terms \(H_s(u,v)c_{r-s}\).

### 4.1 Resonance and local valuations

Let

\[
\frac uv=\zeta^D,\qquad \alpha=v_2(D)<m,
\qquad L=2^{m+1-\alpha},
\]

so \(L\) is the order of \(u/v\). The geometric-series formula yields

\[
H_s(u,v)=\frac{u^{s+1}-v^{s+1}}{u-v}\quad(u\ne v).
\]

Therefore

\[
\boxed{H_s(u,v)=0\iff L\mid s+1.}\tag{4.2}
\]

Let \(\pi=1-\zeta\) and normalize \(v_\pi(\pi)=1\). For a nonzero geometric sum, the cyclotomic valuation calculation gives

\[
\boxed{v_\pi(H_s(u,v))=2^\alpha\bigl(2^{v_2(s+1)}-1\bigr),}\tag{4.3}
\]

provided \(L\nmid s+1\). The relevant root-difference valuation is

\[
v_\pi(1-\zeta^d)=2^{v_2(d)}\quad(d\not\equiv0\pmod N),
\qquad v_\pi(2)=M.
\]

For complete-section coefficients, the prior tower notes use

\[
\boxed{v_\pi(c_k)=M-2^{v_2(k)},\qquad 1\le k<M.}\tag{4.4}
\]

Combining (4.1), (4.3), and (4.4) gives a list of candidate term valuations

\[
v_\pi\bigl(H_s c_{r-s}\bigr)
=2^\alpha(2^{v_2(s+1)}-1)+M-2^{v_2(r-s)}
\]

when \(r-s\ge1\) and \(H_s\ne0\); the endpoint \(s=r\) uses \(c_0=1\). A unique least-valuation term would prove \(a_r\ne0\), but **a tie at the minimum is not enough to prove a zero, and a no-tie argument is false in general** (see Section 11 and the correction ledger).

A prior coefficient-profile pass reported the following partial classification from this valuation comparison:

- even \(r\): asserted nonvanishing;
- odd \(r\) with \(L\nmid r+1\): asserted nonvanishing via a unique lowest valuation in (4.1);
- strict resonance \(L\mid r+1\): a residual case, with a reported lower bound \(v_\pi(a_r)\ge M\).

**Caution:** the full derivations of these specialised profile statements were not re-audited during this compilation. They are recorded as prior proposed partial results, not promoted here to unconditional theorems. The later tower archive expressly retracts a general no-tie lemma.

## 5. Injectivity reformulation [P identity, C target]

Define the truncated section polynomial

\[
E_G^{(\le r)}(X)=\sum_{k=0}^{r}c_kX^k
\]

and

\[
F_r(x)=x^{r+1}E_G^{(\le r)}(-1/x)
=\sum_{k=0}^{r}(-1)^kc_kx^{r+1-k}.
\]

The coefficient identity is

\[
\boxed{F_r(u)-F_r(v)=(-1)^r(u-v)a_r.}\tag{5.1}
\]

For distinct \(u,v\), the target \(a_r\ne0\) is therefore equivalent to

\[
\boxed{F_r\text{ is injective on }G\text{ for every fixed }r.}\tag{5.2}
\]

This reframes coefficient nonvanishing as a global injectivity statement on the finite section, rather than termwise control of an elementary symmetric sum. It is a precise reformulation, not a proof.

## 6. Integer polynomial divisibility and binary carry layers

This is the other central exact reduction.

Represent a complete section by lift bits:

\[
G=\{(-1)^{\varepsilon_a}\zeta^a:0\le a<M\},\qquad
\varepsilon_a\in\{0,1\}.
\]

For deleted base indices \(i,j\), put

\[
B=\{0,\dots,M-1\}\setminus\{i,j\}.
\]

For \(S\subseteq B\), define

\[
\sigma(S)=\sum_{a\in S}a,\qquad
\varepsilon(S)=\sum_{a\in S}\varepsilon_a,
\]

and define the **integer signed subset-sum polynomial**

\[
\boxed{
Q_r(T)=\sum_{\substack{S\subseteq B\\|S|=r}}
(-1)^{\varepsilon(S)}T^{\sigma(S)}\in\mathbb Z[T].}\tag{6.1}
\]

Then

\[
a_r=Q_r(\zeta).
\]

Because the minimal polynomial of the primitive \(2M\)-th root \(\zeta\) is \(T^M+1\), a hypothetical zero implies exact polynomial divisibility:

\[
\boxed{a_r=0\Longrightarrow Q_r(T)=(T^M+1)R_r(T),\quad R_r\in\mathbb Z[T].}\tag{6.2}
\]

This eliminates algebraic-number notation from the coefficients: a zero is an integer polynomial divisibility event.

### 6.1 Expand at \(T=1\)

Write

\[
Q_r(1+Z)=\sum_{n\ge0}b_nZ^n,\qquad
R_r(1+Z)=\sum_{n\ge0}q_nZ^n.
\]

Then

\[
b_n=\sum_{|S|=r}(-1)^{\varepsilon(S)}{\sigma(S)\choose n}.
\tag{6.3}
\]

Also

\[
(1+Z)^M+1=2+\sum_{j=1}^{M-1}{M\choose j}Z^j+Z^M.
\]

Comparing coefficients in (6.2) gives, for every \(n\),

\[
\boxed{
b_n=2q_n+\sum_{j=1}^{\min(n,M-1)}{M\choose j}q_{n-j}
+\mathbf1_{n\ge M}q_{n-M}.}\tag{6.4}
\]

Because \(M\) is a power of two, \({M\choose j}\) is even for \(0<j<M\). Consequences:

\[
\boxed{b_n\equiv0\pmod2\quad(0\le n<M),}\tag{6.5}
\]

and at the first carry horizon,

\[
\boxed{b_M\equiv q_0\equiv b_0/2\pmod2.}\tag{6.6}
\]

Equation (6.5) is the first divisibility layer. Higher layers involve increasingly detailed binary carry information; stopping at a bounded number of layers is insufficient for the general pair-free problem.

### 6.2 The carry-parity obstruction

By Lucas' theorem, since \(M=2^m\),

\[
{n\choose M}\equiv\left\lfloor\frac nM\right\rfloor\pmod2.
\]

Let

\[
\kappa(S)=\left\lfloor\frac{\sigma(S)}M\right\rfloor\pmod2.
\]

Modulo two the signs in (6.3) disappear. Under the vanishing/divisibility assumption, (6.6) becomes

\[
\boxed{
\sum_{|S|=r}\kappa(S)
\equiv\frac12\,e_r\bigl(\{(-1)^{\varepsilon_a}:a\in B\}\bigr)
\pmod2.}\tag{6.7}
\]

This is an exact necessary constraint on the parity of the number of subset sums crossing the \(M\)-boundary an odd number of times.

A specialised resonance calculation in the earlier notes takes

\[
\alpha=v_2(i-j),\qquad b=v_2(r+1),\qquad \alpha+b\ge m+1.
\]

In the strict-resonant regime, it records the claimed implications \(r\equiv3\pmod4\), \(\alpha\ge2\), and the parity formula

\[
\boxed{
\sum_{|S|=r}\kappa(S)
\equiv(1+i+j)\frac{r+1}{4}\pmod2.}\tag{6.8}
\]

Since \(i,j\) have the same parity, \(1+i+j\) is odd. Thus (6.8), if all hypotheses in its derivation are met, rules out the zero for \(r\equiv3\pmod8\), but does not rule out \(r\equiv7\pmod8\). This is a **partial obstruction only**, not a complete proof of strict resonance. The specialised derivation is preserved in the previous working context but should be independently checked before being used as a theorem.

### 6.3 Full tower, not just parity

The divisibility recurrence (6.4) gives all coefficient constraints one layer at a time. The obstruction at layer 1 only says the base subset-sum distribution is even; layer 2 incorporates carries and lift bits; deeper layers encode higher binary information. The unresolved task is to show that the full sequence of constraints cannot all hold for a pair-free near-full set.

## 7. Fold/unfold geometry and two exact decimations

The cyclic root sets form a tower under squaring:

\[
\pi:\mu_N\to\mu_{N/2},\qquad \pi(x)=x^2,\qquad\ker\pi=\{\pm1\}.
\]

One fold is one octave. A set can be described by its folded bulk plus a defect set. Folding reduces conductor and exposes antipodal structure; unfolding chooses lifts/defect signs.

Two different decimations of the same record polynomial were identified.

### 7.1 Decimation in frequency (split by exponent parity)

Write

\[
G=G_0\sqcup\zeta G_1,\qquad G_0,G_1\subset\mu_M.
\]

Then

\[
\boxed{E_G(X)=E_{G_0}(X)E_{G_1}(\zeta X),}\tag{7.1}
\]

and

\[
\boxed{e_r(G)=\sum_j\zeta^j e_j(G_1)e_{r-j}(G_0).}\tag{7.2}
\]

Since \(\{1,\zeta\}\) is a basis over \(\mathbb Z[\zeta^2]\), if the right side vanishes then the even- and odd-\(j\) coefficient classes must each vanish separately. Thus a zero at one level induces two equations one octave down.

More generally, splitting by exponent residue modulo \(2^k\),

\[
G=\bigsqcup_{\rho<2^k}\zeta^\rho H_\rho,
\qquad H_\rho\subset\mu_{N/2^k},
\]

gives

\[
\boxed{E_G(X)=\prod_{\rho<2^k}E_{H_\rho}(\zeta^\rho X).}\tag{7.3}
\]

### 7.2 Decimation in time (fold the roots)

The identity \(E_G(X)E_G(-X)=E_{G^2}(-X^2)\) gives the Graeffe relation (3.2). At the set level, a subset decomposes into a folded bulk and a defect; at the polynomial level, the coefficients are a radix-2 convolution of rung defects. These two decimations are the two radix-2 FFTs of the same object: residue classes in exponent space versus antipodal/fold structure.

### 7.3 Fibre coordinates for general prime-power towers

For \(N=p^k\), set \(Q=N/p\). Fix a base \(\bar S=\{\beta_1,\ldots,\beta_g\}\subset\mathbb Z/Q\) and lift coordinates \(\tau\in(\mathbb Z/p)^g\), with

\[
G_\tau=\{\zeta^{\beta_i+Q\tau_i}\}.
\]

For an \(r\)-subset \(T\), write

\[
\beta(T)=\sum_{i\in T}\beta_i,\quad
\kappa(T)=\left\lfloor\frac{\beta(T)}Q\right\rfloor,\quad
m(T)=\beta(T)\bmod Q.
\]

Then

\[
\boxed{e_r(G_\tau)=\sum_{|T|=r}\zeta^{\beta(T)}\zeta_p^{\langle 1_T,\tau\rangle}.}\tag{7.4}
\]

This is a Fourier transform over the lift/fibre coordinates, supported on the Hamming-weight-\(r\) slice.

For odd \(p\), the tower notes identify \(v_\pi(e_r)\ge jQ\) with the vanishing, for every base class \(m\), of the first \(j\) power moments of the class carries

\[
\sum_{T\in\mathcal T_m}\bigl(\kappa(T)+\langle1_T,\tau\rangle\bigr)^i\equiv0\pmod p,
\qquad i<j.
\tag{7.5}
\]

For \(p=2\), the corresponding layer statement is a congruence modulo \(2^j\) on sheet differences

\[
d_m(\tau)=\sum_{T\in\mathcal T_m}(-1)^{\kappa(T)+|T\cap U|},
\qquad U=\operatorname{supp}(\tau).
\tag{7.6}
\]

At layer 1, the condition depends only on the base subset-sum distribution. At layer 2, it becomes an affine linear system in the lift bits; layer \(j\) has polynomial degree \(j-1\). The tower of constraints is exact. The obstacle is that for \(p=2\), examples can survive \(\Theta(\log M)\) or more layers, so no fixed finite truncation proves nonvanishing.

## 8. Sheet-balance formulation: eliminate roots of unity entirely

Let

\[
G=\{s_i\zeta^{b_i}\},\quad b_i\in\{0,\ldots,M-1\}\text{ distinct},\quad s_i\in\{\pm1\}.
\]

Define the signed integer subset-sum polynomial

\[
\boxed{\Psi_r(z)=\sum_{|S|=r}s^S z^{\sum_{i\in S}b_i}
=[u^r]\prod_i(1+s_iuz^{b_i})\in\mathbb Z[z].}\tag{8.1}
\]

Then \(e_r(G)=\Psi_r(\zeta)\), so

\[
\boxed{e_r(G)=0\iff z^M+1\text{ divides }\Psi_r(z).}\tag{8.2}
\]

Now separate the integer carry/sheet of the exponent sum:

\[
\Psi_r(z)=\sum_q z^{qM}A_q(z),\qquad \deg A_q<M,
\]

where

\[
A_q(z)=\sum_{\substack{|S|=r\\\lfloor\sum_Sb_i/M\rfloor=q}}
s^S z^{\sum_Sb_i-qM}.
\]

Since \(\zeta^M=-1\),

\[
e_r(G)=\sum_q(-1)^q A_q(\zeta).
\]

The powers \(1,\zeta,\ldots,\zeta^{M-1}\) are linearly independent over \(\mathbb Q\). Therefore

\[
\boxed{e_r(G)=0\iff \sum_q(-1)^qA_q(z)\equiv0\text{ as a polynomial}.}\tag{8.3}
\]

This is the **alternating sheet-balance form**. It makes the core difficulty a finite integer/combinatorial statement: the signs cannot make the carry sheets cancel identically.

A bit-level version writes \(G=\{\zeta^{b_i+M\varepsilon_i}\}\). For an \(r\)-subset \(S\), its upper-half/sheet bit is

\[
\beta(S)=\left\lfloor\frac{\sum_S b_i}{M}\right\rfloor
+\langle1_S,\varepsilon\rangle\pmod2.
\tag{8.4}
\]

Group \(r\)-subsets by their folded sum class

\[
F_c=\{S:|S|=r,\ \sum_{i\in S}b_i\equiv c\pmod M\}.
\]

The vanishing condition says that within **every** such fibre, the twisted sheet bit (carry plus lift-sign parity) takes values 0 and 1 equally often. The base conjecture says no lift vector \(\varepsilon\) balances all those fibres simultaneously, except for genuine antipodal/fold mechanisms where the matching is real.

## 9. What is proved for full bases and arcs

These results constrain the conjecture but do not solve the two-defect middle.

### 9.1 Full-base theorem [P]

For a full base \(\bar S=\mathbb Z/Q\), translation by 1 permutes the subset-sum classes. Their cardinalities \(|\mathcal T_m|\) are constant on cosets of \(\langle r\rangle=p^{v_p(r)}\mathbb Z/Q\). Kummer's theorem gives the relevant class total a \(p\)-adic valuation zero, so at least one class has size not divisible by \(p\). Thus the first layer fails for every lift.

Consequently, for a full base (a complete section in the 2-power case), every coefficient is nonzero and

\[
v_\pi(e_r(G))<Q.
\]

The near-full two-defect base is hard precisely because it can evade this first-layer obstruction: deletion of two base points can make all relevant class counts even.

### 9.2 Arc formula [P]

For the arc \(A_n=\{1,\zeta,\ldots,\zeta^{n-1}\}\), the Gaussian-binomial identity gives

\[
\boxed{e_r(A_n)=\zeta^{r(r-1)/2}{n\brack r}_\zeta.}\tag{9.1}
\]

The Gaussian binomial factorization is

\[
{n\brack r}_q=\prod_d\Phi_d(q)^{\epsilon_d},\qquad
\epsilon_d=\left\lfloor\frac nd\right\rfloor-
\left\lfloor\frac rd\right\rfloor-
\left\lfloor\frac{n-r}{d}\right\rfloor\in\{0,1\}.
\]

At a primitive \(2^K\)-th root \(\zeta\), set \(\pi=1-\zeta\). Only the cyclotomic factors at powers of two contribute to the \(\pi\)-valuation. The notes derive

\[
\boxed{v_\pi(e_r(A_n))=
\sum_{j=1}^{K-1}2^{j-1}c_j(r,n-r),}\tag{9.2}
\]

where \(c_j(r,n-r)\) is the carry into bit \(j\) when adding \(r\) and \(n-r\). Vanishing occurs exactly when a carry reaches the conductor horizon:

\[
\boxed{e_r(A_n)=0\iff c_K=1\iff n\ge N.}\tag{9.3}
\]

This is a Kummer-style weighted carry formula for arcs. It does **not** extend automatically to arbitrary pair-free sets, because coincident subset sums create additional integer carries of weight \(M\).

### 9.3 Scale lemma [P]

If a set is pair-free and \(x_0\in G\), write \(x/x_0=\zeta^{b-b_0}\). Then

\[
v_\pi(x/x_0-1)=2^{v_2(b-b_0)}\le M/2,
\]

and at most \(M/2^j-1\) other points have valuation at least \(2^j\). This controls the available cyclotomic rungs but does not control cancellation among coefficients at the same rung.

## 10. Additional exact geometric reductions

These are alternative formulations explored for the middle-layer obstruction.

### 10.1 Two-point extension as a Möbius involution [P]

For a core \(G''\), assuming \(e_{r-2}(G'')\ne0\), let

\[
\alpha=\frac{e_{r-1}(G'')}{e_{r-2}(G'')},\qquad
\beta=\frac{e_r(G'')}{e_{r-2}(G'')}.
\]

The elementary-symmetric extension identity is

\[
\boxed{e_r(G''\cup\{x,y\})
=e_r(G'')+(x+y)e_{r-1}(G'')+xy e_{r-2}(G'').}\tag{10.1}
\]

Thus the extension has a zero precisely when

\[
xy+\alpha(x+y)+\beta=0,
\]

or equivalently

\[
\boxed{(x+\alpha)(y+\alpha)=\alpha^2-\beta,\qquad
y=-\frac{\alpha x+\beta}{x+\alpha}.}\tag{10.2}
\]

The map \(y=\mu(x)\) is a trace-zero Möbius involution of \(\mathbb P^1\). Its fixed points are \(-\alpha\pm\sqrt{\alpha^2-\beta}\); antipodal solutions \(y=-x\) require \(x^2=\beta\). This organizes zero extensions in pairs, but does not classify the torsion points fixed by the involution.

### 10.2 Circle condition [P]

For \(|x|=1\), the image \(\mu(x)\) is on the unit circle iff

\[
|\alpha x+\beta|=|x+\alpha|,
\]

which expands into the line condition

\[
\boxed{|e_r(G'')|^2-|e_{r-2}(G'')|^2+2\Re(H_r(G'')x)=0,}\tag{10.3}
\]

with

\[
H_r(G'')=e_{r-1}\overline{e_r}-\overline{e_{r-1}}e_{r-2}.
\]

If \(H_r\ne0\), at most two points of the unit circle map back to it. In the even middle, complement symmetry can force \(H_r=0\), allowing a circle-preserving involution. This yields rigidity off the middle but leaves the middle case structurally exceptional.

### 10.3 Middle coefficient as a dipole/cosine sum [P identity]

For \(|G|=2r\) and \(x_i=e^{i\theta_i}\), pair each balanced bipartition \(T\sqcup T^c\) and define its dipole

\[
D(T)=\sum_{i\in T}\theta_i-\sum_{i\in T^c}\theta_i.
\]

Then

\[
\boxed{e_r(G)=e_g^{1/2}\sum_{\{T,T^c\}}2\cos(D(T)/2),\qquad
e_g^{1/2}=e^{i\sum_i\theta_i/2}.}\tag{10.4}
\]

The middle coefficient is a root of unity times a totally real algebraic integer. Its vanishing is equivalent to a classwise balance of the dipole distribution under the sign relation for cosine. This is another form of sheet-balance, with complement symmetry built in. The claim that an antipodal pair by itself cancels the middle coefficient is **false**; see the correction ledger.

### 10.4 Rotation/Fourier sum [P identity]

For \(G=\{\zeta^{b_i}\}_{i=1}^g\), coefficient extraction by discrete Fourier transform gives

\[
\boxed{
e_r(G)=\frac{\zeta_{2N}^{b(G)}}{N}
\sum_{c\in\mathbb Z/N}\zeta_N^{(g/2-r)c}W(c),}\tag{10.5}
\]

where

\[
W(c)=\prod_{i=1}^g2\cos\!\left(\frac{\pi(b_i+c)}N\right)\in\mathbb R.
\]

Thus the records are Fourier coefficients of a real cosine-product sequence on rotations. For even \(g\), the middle record corresponds to the unweighted rotation sum. Its zeros and sign changes are constrained, but real-rootedness/positivity alone does not prohibit a coefficient from vanishing.

## 11. Other general algebraic reductions: windows, characters and rank

The tower notes also address the larger Reed–Solomon/conjecture problem, which involves not just one \(e_r\) but linear windows of consecutive records.

### 11.1 Coproduct for a record and for a window [P]

For disjoint \(B,X\),

\[
E_{B\sqcup X}(Z)=E_B(Z)E_X(Z),
\]

so

\[
\boxed{e_m(B\sqcup X)=\sum_q e_q(X)e_{m-q}(B).}\tag{11.1}
\]

For a linear window

\[
L(T)=\sum_m\beta_m e_m(T),
\qquad L^{(q)}(B)=\sum_m\beta_m e_{m-q}(B),
\]

we get the exact shifted-window formula

\[
\boxed{L(B\sqcup X)=\sum_q e_q(X)L^{(q)}(B).}\tag{11.2}
\]

If moving roots have the torus form \(x_i(y)=\omega_i y^{v_i}\), with \(v_i\in\mathbb Z^d\), then

\[
L(B\sqcup X(y))=\sum_{S\subseteq I}\omega_S L^{(|S|)}(B)y^{v(S)}.
\tag{11.3}
\]

Grouping by subset-sum character \(\mu\), define

\[
C_{q,\mu}=\sum_{\substack{|S|=q\\v(S)=\mu}}\omega_S.
\]

Then an identity of Laurent polynomials is equivalent to the exact system

\[
\boxed{\sum_qC_{q,\mu}L^{(q)}(B)=0\quad\text{for every }\mu.}\tag{11.4}
\]

This defines the coefficient matrix \(C=(C_{q,\mu})\).

### 11.2 What the phase-matching lemma proves [P] and what it does not

For a **single record** that vanishes identically, each fixed-size character fibre must have as many occurrences of each phase as of its opposite, because for \(N=2^n\),

\[
\Phi_N(Z)=Z^{N/2}+1
\]

and \(1,\zeta_N,\ldots,\zeta_N^{N/2-1}\) form a basis. Equivalently, every fixed-size fibre admits phase-reversing pairings. The incidence-vector difference of paired subsets lies in

\[
\Lambda_0=\ker(V)\cap\ker(\mathbf1^T),
\]

where \(V\) is the character matrix.

But for a general window (11.4), the entries are weighted by different values \(L^{(q)}(B)\). The phase-pairing conclusion does **not** follow merely from \(\sum_q C_{q,\mu}L^{(q)}=0\). This distinction was a major formula-audit result.

### 11.3 Exposed-character lemma [P under stated hypotheses]

Let

\[
F_B(y)=\sum_{S\subseteq I}\omega_S L^{(|S|)}(B)y^{v(S)}.
\]

Group moving roots by equal character \(v_i=v\), with phase record

\[
P_v(Z)=\prod_{i\in I_v}(1+\omega_iZ).
\]

Call a group record-regular if all coefficients of \(P_v\) are nonzero. If all groups are record-regular and not all shifted-window values vanish, then an identity \(F_B\equiv0\) forces a nonempty zero-sum submultiset of moving characters:

\[
\boxed{\exists D\ne\varnothing:\ \sum_{i\in D}v_i=0.}\tag{11.5}
\]

If zero characters have been absorbed into the core, \(|D|\ge2\). The proof chooses a generic linear functional to expose a unique leading character-occupancy profile for each cardinality; a global leading-term cancellation requires two cardinalities with the same exponent, and their nested profile difference is the zero-sum block.

Consequently, in the record-regular charge-free case, the coefficient matrix has full row rank:

\[
\boxed{\operatorname{rank}C=|I|+1.}\tag{11.6}
\]

This is a local exact lemma. It does not classify the zero-sum block or handle overlapping charges.

### 11.4 Isolated zero-sum block / charge equations [P under separation hypotheses]

Let \(D\) be a zero-sum block of size \(s\), and suppose (i) no nonempty proper subset has character sum 0, (ii) proper subsets with the same character sum have the same size, and (iii) each intermediate subset size has at least one nonzero character-fibre phase sum. Then \(F_B\equiv0\) forces

\[
\boxed{L^{(q)}(B)=0\quad(1\le q\le s-1),}\tag{11.7}
\]

and the endpoint pin

\[
\boxed{L(B)+\omega_D L^{(s)}(B)=0,\qquad
\omega_D=\prod_{i\in D}\omega_i.}\tag{11.8}
\]

This identifies the row cost of an isolated circuit. The missing global theorem must propagate these equations through overlapping circuits and nested cores, and show that any persistent zero-cost configuration comes from a fold/orbit stabilizer.

### 11.5 Matrix rank does not by itself imply entropy loss [X]

The system can be written \(C\ell(B)=0\), with \(\ell(B)=(L^{(q)}(B))_q\). The rank of \(C\) counts conditions on an unrestricted vector; the vector \(\ell(B)\) lies on a constrained algebraic image. The relevant quantity on a core variety \(Y\) is instead the codimension

\[
\boxed{\Delta_C(Y)=\operatorname{codim}_Y\{B\in Y:C\ell(B)=0\},}\tag{11.9}
\]

or the height of the ideal generated by the restricted equations. At a smooth point the Jacobian \(C\,D\ell\) may bound this codimension, but rank-drop strata must be classified. Codimension also needs a uniform degree/count bound before it yields a uniform entropy saving.

The derivative identity from the shifted-window product is

\[
\sum_qL^{(q)}(B)Z^q=\beta(Z)E_B(Z^{-1}),
\tag{11.10}
\]

and, for a core coordinate \(b_i\) in a coefficient parametrization,

\[
\frac{\partial L^{(q)}(B)}{\partial b_i}=L^{(q+1)}(B\setminus\{b_i\}).
\tag{11.11}
\]

Thus the Jacobian equations are explicit, but their rank is not automatically high on nested cores.

## 12. The wider fold-weighted entropy and threshold programme

This part is not a proof of the two-defect conjecture; it explains how the base coefficient problem fits into the outer code-theoretic result.

### 12.1 Orbit alphabet and horizon entropy

For a candidate equality family with symmetry group \(H\), let orbit symbols \(\alpha\) have occupancy weights \(w(\alpha)\), and define

\[
P_H(Y)=\sum_{\alpha\in A_H}Y^{w(\alpha)}.
\]

For \(q\) orbits and total size \(sq\), the number of configurations is

\[
\boxed{L_H(q,s)=[Y^{sq}]P_H(Y)^q.}\tag{12.1}
\]

For every \(Y>0\),

\[
L_H(q,s)\le\frac{P_H(Y)^q}{Y^{sq}}.
\]

Writing \(|H|\) for the orbit size and optimizing,

\[
\boxed{h_H(\rho)=\frac1{|H|}\inf_{Y>0}\log_2\frac{P_H(Y)}{Y^{s_H(\rho)}}.}\tag{12.2}
\]

If the fold stops at base margin \(b_H\), the horizon size is

\[
\boxed{N_h=\frac{b_H}{g_{\rm gap}}.}\tag{12.3}
\]

Hence the family count has exponent

\[
\boxed{\log_2L_H\le\frac{b_Hh_H(\rho)}{g_{\rm gap}}
=\frac{c_H(\rho)}{2g_{\rm gap}},\qquad c_H=2b_Hh_H.}\tag{12.4}
\]

If the family list were complete at the leading exponential scale, this would give

\[
\boxed{\log_2 L_{\rm struct}\le\frac{c^*(\rho)}{2g_{\rm gap}}+o(1/g_{\rm gap}),
\quad c^*(\rho)=\max_H2b_Hh_H(\rho).}\tag{12.5}
\]

At \(\rho=1/2\), the archived calculations give candidates: translation \(c=2\); antipode \(c=2\log_2 3\approx3.1699\); Klein-even \(c=(5/2)\log_2 3\approx3.9624\). The first two have proved/construction status in the archived notes subject to distinct-challenge qualifications; the completeness/optimality of the full list, and thus the 3.96 as the true maximum, remains conjectural.

### 12.2 Threshold algebra [conditional]

Let \(b=\log_2 p\). If the error is bounded by \(L/p\) and the target is \(\varepsilon\le2^{-\lambda}\), then

\[
L\le p\,2^{-\lambda}\iff\log_2L\le b-\lambda.
\]

Substituting (12.5) requires

\[
\boxed{g_{\rm gap}\ge\frac{c^*(\rho)}{2(b-\lambda)},}\tag{12.6}
\]

or

\[
\boxed{\delta\le1-\rho-\frac{c^*(\rho)}{2(b-\lambda)}.}\tag{12.7}
\]

The random count also requires approximately

\[
a\,b\gtrsim N H_2(\delta)+\lambda,
\qquad a=g_{\rm gap}N,
\tag{12.8}
\]

where \(H_2\) is the binary entropy. The structured threshold usually dominates near capacity. These implications are conditional on the classification/counting hypothesis and on checking that the constructed challenges are distinct.

### 12.3 Conjecture B (field-level random excess)

For \(N=2^n\), \(p\equiv1\pmod N\), define

\[
\mathcal N_{\rm even}(p;N,j,h)=
\#\{A:|A|=j,\ p_m(A)=0\text{ for every even }m\le h\}.
\]

The conjectured recursive form is

\[
\boxed{\mathcal N(p;N,j,h)\le P(N)\left[
\mathcal N(p;N/2,j/2,\lfloor h/2\rfloor)
+p^{-\lceil h/2\rceil}\mathcal N_{\rm even}(p;N,j,h)
\right].}\tag{12.9}
\]

Its interpretation: solutions beyond the exact fold-closed part should satisfy the odd-moment conditions at essentially the random rate, independently of even-moment completion. This is **Conjecture B**, not a theorem in general. It has proofs in certain regimes recorded in the source archive.

## 13. What was tried, and why each approach did not close the proof

This section is deliberately explicit because the repeated failure mode was to find a promising local obstruction and then overstate it as global closure.

### 13.1 Simple least-valuation / no-tie dominance — rejected as a general proof [X]

The hope was: expand a record in powers of \(\pi=1-\zeta\), show one summand has uniquely minimal valuation, and conclude it cannot vanish. This works in some local/arc cases. It fails as a universal argument because pair-free records can have cancellations among minimal terms and can be divisible by high powers of 2. Later notes explicitly retract the general no-tie lemma. Any use of valuations must track tied leading digits and subsequent layers, not merely the minimum valuation.

### 13.2 A fixed congruence modulo 2, 4, or another bounded power — insufficient [X]

The first divisibility layer forces even subset-sum counts, but some pair-free records have depth substantially larger than \(2M\), with measured/proposed maxima of order \((M/2)\log_2M\). Thus “a nonzero pair-free record is never divisible by 4” is false, and no fixed finite 2-adic modulus can resolve all cases without a new argument. The layer tower can be \(\Theta(\log M)\) deep.

### 13.3 The antipodal pair cancels the middle coefficient — corrected [X]

For \(G=G'\cup\{x,-x\}\),

\[
\boxed{e_r(G)=e_r(G')-x^2e_{r-2}(G').}\tag{13.1}
\]

This is zero only if the **pinned ratio** \(e_r(G')/e_{r-2}(G')=x^2\) holds. A pair by itself does not force zero. The explicit check \(G=\{x,-x,y,z\}\) gives \(e_2=yz-x^2\), generally nonzero.

### 13.4 Archimedean positivity — insufficient

Elementary symmetric sums of roots of unity have complex phases. The coefficient identities are not sums of nonnegative real terms. Norms, real parts, cosine-product representations and triangle inequalities can constrain zeros, but do not yield universal nonvanishing without a separate rigidity theorem.

### 13.5 Norms, Parseval and squared-balance tests — useful bounds, not closure

A self-complementary record can have a square/near-square norm, and Parseval can bound how many prime ideals divide it. But a norm measures the **amount** of prime divisibility, not the arrangement of the prime ideals across Galois conjugates. It does not rule out the particular interval or subset-sum cancellation being tested. The square criterion is one-way; the 2-adic square test is empty in the difficult regime.

### 13.6 Laurent/torsion-coset classification — not uniform enough

Laurent's theorem can classify torsion-coset closures at a fixed conductor. The global counting theorem needs uniform control as conductor and dimension grow, including a \(2^{o(N_h)}\) residual bound. Fixed-conductor finiteness is not that estimate.

### 13.7 Matrix rank / circuit cost — local rank does not automatically imply entropy loss [X]

A coefficient matrix may have high ambient rank while its equations vanish identically on a constrained core stratum. Overlapping circuits can make their row conditions dependent. Zero-displacement relations such as \(v_1+v_2=v_3+v_4\) can cancel inside one subset-size fibre without immediately paying a shifted-row cost. A proof needs restricted rank/codimension plus uniform counting, not ambient rank alone.

### 13.8 Averaging over lines or primes — does not prove the required universal quantifiers

Random-line tests at small conductors match the Poisson/random benchmark, and averaging gives statements for most lines or most primes. The desired proximity theorem requires every relevant line at every split prime. An exceptional line can be associated to every prime unless a uniform deterministic incidence/height bound closes the gap. The field-level Conjecture B is precisely the unresolved part.

### 13.9 Arc formula generalized to every pair-free set — missing step

For arcs, the Gaussian-binomial factorization gives an exact carry valuation formula. For general pair-free sets, repeated subset-sum exponents introduce additional integer carries. The needed “general Kummer carry calculus” has not been proved; arc behavior cannot simply be assumed for arbitrary sets.

### 13.10 Paracompactness / local-to-global intuition — analogy only

The paracompact-space link suggested a possible “local constraints glue to a global obstruction” viewpoint. But no topology, cover, sheaf or partition-of-unity construction has been identified that preserves the cyclotomic coefficient conditions. In finite/discrete algebraic settings, paracompactness alone adds no nonvanishing theorem. It remains an analogy unless a concrete local-to-global mechanism is constructed.

## 14. Finite experiments and what they do—and do not—show

The archive records exhaustive small-conductor censuses and random-line tests. These are diagnostic evidence, not proof. Among the specific recorded checks:

- Pair-free zero-record searches at conductors 32 and 64 found no counterexample in the enumerated size range \(g\le8\); this supports but does not prove the general conjecture.
- Full-base layer-1 checks agree with the theorem that the first layer already fails for every lift.
- At small RS conductors (notably \(N=32\)), random-line bad-set counts and pencil multiplicities were consistent with the Poisson benchmark within the measured precision. These tests concern random lines, not adversarial all-line bounds.
- The maximum 2-adic depths for pair-free records grow far beyond the first few layers; this is evidence against bounded-layer proof strategies.
- Near-full bases with two defects are where the difficult records concentrate: the base can pass layer 1, leaving carry/lift equations at deeper layers.

Do not infer that a finite search establishes the conjecture outside its enumerated parameters.

## 15. The exact missing theorem, stated without pretending it is proved

There are three closely related targets that would close different parts of the programme.

### Target A — core two-defect nonvanishing

For the specific near-full base \(B=\{0,\ldots,M-1\}\setminus\{i,j\}\), prove that no sign assignment and no interior \(r\) can satisfy

\[
Q_r(T)\equiv0\pmod{T^M+1},
\]

equivalently that the full carry-layer system (6.4) cannot all be satisfied. A direct alternative is to prove injectivity of \(F_r\) on \(G\), using (5.1).

### Target B — pair-free sheet-balance rigidity

Prove that a non-antipodal pair-free lift vector cannot balance the carry bit on every folded subset-sum fibre, i.e. that the sheet condition from (8.4) is impossible for all relevant interior \(r\). This is the finite combinatorial form with the roots of unity eliminated.

### Target C — window matching rigidity for the outer theorem

For any 2-power conductor and consecutive record window, prove a uniform statement: if a phase-weighted subset-sum fibre system has restricted shift rank below the fold/orbit threshold, then it has a nontrivial fold/orbit stabilizer; otherwise it has enough rank/codimension to cause a strict entropy deficit. The theorem must include overlapping circuits, zero-displacement relations, nested cores and a uniform bound on the residual torsion configurations.

Targets A/B close the elementary symmetric base problem; Target C closes the broader structured family count. None has been established in the archived work.

## 16. Recommended next steps

1. **Focus on the almost-full base, not the entire conjectural universe.** Work with the actual defect pair \(\{i,j\}\), the polynomial \(Q_r(T)\), and the full recurrence (6.4). The defect structure has more information than a generic pair-free set.
2. **Make the resonance proof auditable.** Re-derive (6.8) from first principles; enumerate small \(m\) to verify each implication and carefully separate a valid obstruction from a nonvanishing theorem.
3. **Use the exact injectivity identity.** For fixed \(r\), seek a structural property of \(F_r\) on the complete section, rather than trying to show each summand of (4.1) dominates.
4. **Track complete coefficient layers.** If a proposed congruence kills only layers up to \(j\), state that as a partial result and continue; do not claim the tower closes from finite-depth evidence.
5. **For the outer theorem, prove a uniform restricted-rank/circuit theorem.** Explicitly classify the zero-cost mechanisms (folds, orbit symmetries, mirror/charge cases), and prove that every remaining stratum contributes a quantitatively smaller count.
6. **Keep theorem labels honest.** Finite enumerations, norm estimates, partial resonance obstructions and conditional threshold consequences must not be labelled as a full proof.

---

# Part II — The common-mathematics thread from this conversation

The other part of the conversation asked about units for time, distance, energy, potential, resistance, speed, tension, thermal equilibrium, matter, radiation and conserved quantities, then suggested that “the same math applies.” The mathematical point is that many domains share formal structures without making their observables physically interchangeable.

## 17. Physical quantities: units, dimensions, states and invariants

| Quantity | SI unit | Dimension | Note |
|---|---|---|---|
| Time | second (s) | \(T\) | Coordinate or elapsed time, depending on theory |
| Distance | metre (m) | \(L\) | Length/displacement require their own definition |
| Mass | kilogram (kg) | \(M\) | Distinguish inertial, rest and effective mass as context requires |
| Energy/work | joule (J) | \(ML^2T^{-2}\) | A state property / transfer, depending on context |
| Electric potential | volt (V) | \(ML^2T^{-3}I^{-1}\) | Energy per unit electric charge |
| Resistance | ohm (\(\Omega\)) | \(ML^2T^{-3}I^{-2}\) | Voltage/current ratio in the linear regime |
| Speed | m/s | \(LT^{-1}\) | Scalar speed versus vector velocity |
| Force/tension | newton (N) | \(MLT^{-2}\) | Tension is a type of force |
| Temperature | kelvin (K) | \(\Theta\) | Equilibrium parameter in thermodynamics |
| Entropy | J/K | \(ML^2T^{-2}\Theta^{-1}\) | Thermodynamic entropy; distinct from information entropy unless mapped carefully |
| Charge | coulomb (C) | \(IT\) | Electric charge |
| Power | watt (W) | \(ML^2T^{-3}\) | Energy per unit time |
| Pressure | pascal (Pa) | \(ML^{-1}T^{-2}\) | Force per area |
| Frequency | hertz (Hz) | \(T^{-1}\) | Cycles per unit time |
| Momentum | kg·m/s | \(MLT^{-1}\) | Conserved under isolated translationally invariant evolution |
| Information entropy | bit or nat | Dimensionless in dimensional analysis | Semantics depend on variables and logarithm base |

Thermal equilibrium is a condition, not a unit-bearing scalar. Matter and radiation are categories of physical systems/fields rather than single quantities. “Reserved quantities” was interpreted provisionally as “conserved quantities”; that reading was not confirmed.

## 18. Abstract state-space framework

Let \(x_t\) represent the state of a system, and let its evolution be

\[
\boxed{x_{t+\Delta t}=\Phi_{\Delta t}(x_t).}\tag{18.1}
\]

An observable is a function of the state:

\[
\boxed{q_i=f_i(x_t).}\tag{18.2}
\]

A conserved quantity \(C\) obeys

\[
\boxed{C(\Phi_{\Delta t}(x))=C(x)}\tag{18.3}
\]

under the relevant dynamics and boundary conditions. Equilibrium can mean a fixed state, or a stationary probability distribution, depending on the model. A hidden variable may be an omitted microscopic degree of freedom, latent statistical variable, proposed quantum hidden variable, or a variable concealed by constraints/gauge redundancy. An unobserved variable is not automatically a new fundamental entity.

The shared pattern is

\[
\text{state}\to\text{dynamics}\to\text{constraints/invariants}\to\text{observables}.
\]

The fact that multiple domains use this same mathematical architecture does not establish one hidden universal substance. A stronger unification needs new relationships or discriminating predictions.

## 19. Information-theoretic bridge and Infotropic Efficiency sketches

For a discrete random variable \(X\),

\[
H(X)=-\sum_xp(x)\log p(x),
\]

and

\[
I(X;Y)=H(X)-H(X\mid Y).
\]

These are representation-dependent measures of uncertainty and shared information. They can be applied across domains, but do not automatically equal thermodynamic entropy or imply a universal efficiency law.

The prior Infotropic Efficiency (IE) research sketches retained in the broader research context are:

\[
\mathcal I_t=I(X_t;X_{t+\Delta t})+\Phi(X_t)-\lambda C(X_t),
\]

\[
\boxed{\mathcal I_{\mathrm{eff},t}=
\frac{\alpha I(X_t;X_{t+\Delta t})+\beta\Phi(X_t)}{H(X_t)},}\tag{19.1}
\]

\[
\boxed{\mathcal L_{\mathrm{infotropic}}=
\alpha I(X_t;X_{t+\Delta t})+\beta\Phi(X_t)-\lambda H(X_t),}\tag{19.2}
\]

and an entropy-import ratio

\[
\boxed{R_t=\frac{H(X_t)}{H(E_t)}.}\tag{19.3}
\]

Here \(I(X_t;X_{t+\Delta t})\) is intended as temporal predictive information; \(\Phi\) is a possible synergy/integration measure (not necessarily IIT's consciousness-oriented quantity); \(H(X_t)\) is proposed as system internal entropy; \(H(E_t)\) is environmental entropy. These are **research proposals**. To make them rigorous, define the state, sampling interval, estimator, costs, normalization, degenerate cases, and benchmark predictions for each domain; check dimensional/operational consistency and compare with information bottleneck, entropy rate, predictive information, control cost and domain-specific performance.

## 20. Paracompact-space link: what it contributed

A paracompact space is one in which every open cover admits a locally finite open refinement; in the paracompact Hausdorff case, partitions of unity subordinate to open covers exist. This suggested a general local-to-global motif: local descriptions that can be glued into a global object. No rigorous construction was found that applies this topology to the cyclotomic coefficient conjecture or establishes a physical unification. It should remain an analogy until the precise topological space, cover, local constraints and gluing map are specified and shown to preserve the relevant algebraic invariant.

---

# Part III — Correction ledger and confidence boundaries

## 21. Corrections that must be carried forward

1. **[X] “Minimal valuation terms cannot cancel” is false as a global principle.** It can work where a unique term is proved; pair-free examples show cancellation among tied terms. The general no-tie lemma was explicitly retracted.
2. **[X] “An antipodal pair makes the middle record vanish” is false.** The exact fold identity is (13.1), and vanishing needs the extra pinned-ratio condition.
3. **[X] “High ambient coefficient-matrix rank implies entropy loss” is false without restriction to the core variety.** Use restricted codimension/Jacobian rank and uniform counting, not the ambient rank alone.
4. **[X] The single-record phase-matching lemma does not automatically apply to a weighted linear window.** Different sizes are mixed through values \(L^{(q)}(B)\).
5. **[X] The fold-normalization statement \(\log_2L/a\) invariant under \((N,a)\mapsto(N/2,a/2)\) is inconsistent as written.** The corrected invariant is the entropy per horizon point \((\log_2L)/N_h\), while \(L\), \(g=a/N\), and \(N_h\) stay fixed along the zero-defect branch.
6. **[X] The conductor-512 “balanced generator” line was corrected in the later note.** Norm considerations show the claimed perfectly balanced generator is impossible for the stated ideal norm; the earlier unit argument based on it is vacuous.
7. **[X] The Stickelberger membership shortcut was resolved negatively for the window indicator described in the source note:** its coefficient sum is 4 whereas the relevant Stickelberger ideal and norm element have coefficient sums divisible by 128 (or 256), so the universal-principality route fails.
8. **[C] The no-new-family / complete-orbit-list claim remains conjectural.** Finite censuses and a list of known subgroup families do not prove completeness.
9. **[C] The field-level random-rate assertion is Conjecture B.** Random-line experiments are not a proof for every line and every prime.
10. **[C] The two-defect coefficient nonvanishing itself remains open in the archived notes.** Do not report the prize or full theorem as proved.

## 22. Compact status table

| Component | Status | Exact target / limitation |
|---|---|---|
| Complete-section identity | [P] | \(E_G(X)E_G(-X)=1-X^{2M}\) |
| Two-defect autocorrelation | [P] | Formula (3.4); not positive-definite enough by itself |
| Quotient coefficient formula | [P] | Formula (4.1); hard case is cancellation of tied terms |
| Injectivity reformulation | [P] identity, [C] property | Prove \(F_r\) injective on \(G\) |
| Cyclotomic divisibility | [P] reduction | A zero iff \(T^M+1\mid Q_r(T)\) |
| First binary carry layer | [P] necessary condition | Higher layers remain; layer 1 often passes for two-defect bases |
| Sheet-balance form | [P] equivalence | Need show no sign/lift balances all fibres |
| Full-base nonvanishing | [P] in the notes | Near-full bases with two defects evade first-layer proof |
| Arc valuation formula | [P] for arcs | General Kummer carry calculus still missing |
| Two-point Möbius map | [P] identity | Torsion-orbit classification remains missing |
| Exposed-character lemma | [P] under assumptions | Identifies a zero-sum circuit, not its global classification |
| Isolated charge rows | [P] under separation assumptions | Overlapping circuits and nested cores open |
| Orbit-alphabet entropy | [P] for named families | Completeness of family list is conjectural |
| Threshold formula | [D] conditional | Depends on Conjecture A/B and distinctness/count controls |
| Physical common-state formalism | [D] general framework | Not evidence for a new universal variable |
| Infotropic Efficiency | [C]/research proposal | Needs operational definitions and empirical validation |
| Paracompactness as proof method | Analogy only | No formal connection established |

## 23. Archive inventory

The following prior working notes are included verbatim in Part IV so that intermediate derivations, formulas, experiments, and historical corrections remain available:

1. `FOLD_UNFOLD_TOWER_20261021.md` — 2-adic fold/unfold tower, base conjecture, sheet-balance, geometric reductions, finite tests, horizon/entropy framing.
2. `CONDITIONAL_THEOREM_20261022.md` — conditional proximity-gap theorem, Conjecture B, field/height attempts and regimes of proof.
3. `FOLD_WEIGHTED_ENTROPY_RIGIDITY_DRAFT_20261022.md` — shifted-window coefficient matrix and proposed rank/circuit/entropy theorem.
4. `FORMULA_BACKTRACK_AND_CLOSURE_AUDIT_20261022.md` — exact formula genealogy and corrections to rank, normalization and prefactor reasoning.
5. `EXPOSED_CHARACTER_CHARGE_DERIVATION_20261022.md` — leading-character lemma, zero-sum charges and exact shifted-window equations.

---

# Part IV — Verbatim technical archive

The original working notes follow as preserved source records. They are included to retain the complete derivations and formulas that would be lost in a short synthesis. Where a source note has an earlier claim subsequently corrected in the synthesis or another later note, use the correction ledger above and the chronologically later correction.



---

# APPENDIX A — FOLD / UNFOLD TOWER (21 October 2026)

**Preserved source filename:** `FOLD_UNFOLD_TOWER_20261021.md`

> Archive note: this section reproduces the source note verbatim. Historical claims and corrections are not silently reconciled here; consult Part III of the dossier for the consolidated status.

# FOLD / UNFOLD: THE TOWER AS THE MECHANISM (2026-10-21, session f8)

Discussion note, parametric throughout in `(N, ρ, δ, b, λ)`. No subfamilies, no censuses. Status tags as in the round note:
`[P]` proved (with the section that proves it), `[D]` derived reading, `[C]` conjecture, `[M]` measured. Terms are the
established ones: fold = the squaring map and its polyphase decomposition (FRI folding), Graeffe iteration, Forney erasure,
renormalization group, Frobenius lift. "Horizon" and "singularity" are defined in §1 and used only in that sense.

The claim of the note: the one mechanism is fold and unfold along the 2-adic tower of `μ_N`. Statements at the singularity
are proved by folding down to the horizon; statements at the horizon are read off by unfolding the limit. The count of bad
sets obeys an exact recursion along the tower; its fixed point is the structured law; the prize threshold is the crossing of
that fixed point with the field size.

---

## 0. The parametric skeleton (2026-10-21, latest) `[D]`

Eight mechanisms, each with its one-line reason; `(N, ρ, δ, b, λ)` free, `g = 1 − ρ − δ`, `a = gN`, `t = δN`.

1. **One object** `[P]` (tube reduction): `ε(δ) ≤ poly(N)·max_j #{A ⊂ μ_N : |A| = j, e_1(A) = ⋯ = e_h(A) = 0}`. Lines are gone.
2. **Count law** `[P]`: for fixed `T` the map `(u, w) ↦ (H_uσ_T, H_wσ_T) ∈ F_p^{2a}` is onto, and rank `≤ 1` pairs number `p^{a+1} + p^a − p`,
   so `Pr_line[T bad] = p^{−(a−1)}(1 + O(1/p))` exactly; `E L = C(N, t)·p^{−(a−1)}`.
3. **Pair law** `[P]`: `span_T ∩ span_{T′}` has dimension `max(0, |T ∩ T′| − (t − a))`, so two sets are exactly independent iff they
   overlap in at most `t − a` points; Johnson is `t²/N = t − a`; random lines are Poisson above it.
4. **Fold law** `[P]`: a line that is a function of `x^M` keeps only the rows `j ≡ 0 mod M`, so level `N` with margin `a` is level `N/M`
   with margin `a/M`; `log L / a` is invariant; the random exponent flows as `b − D/2^j`, `D = ab − NH(δ)`.
5. **Alphabet law** `[D]`, lower bound `[P]`: for an isotropy group `H` of the dihedral group, distinct challenges are words over the
   orbit alphabet `A_H` with silent completions, `h_H = |H|^{−1} min_Y log₂ P_H(Y)/Y^{s(ρ)}`, base margin `b_H` where the `H`-fixed row space
   is one-dimensional; `c*(ρ) = max_H 2 b_H h_H(ρ)`, `(5/2)log₂3` at rate ½ from Klein-even `1 + Y + Y²`.
6. **Threshold** `[D]`: `b − λ ≥ c*(ρ)/(2g)`, i.e. `δ* = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b/b)`, the log term from the `N_h^{−1/2}` of the
   horizon coefficient.
7. **Characteristic zero** `[P]` in parts: isolated zeros are antipodal balances (Lam–Leung), accidents at small primes obey the budget
   `N𝔩 ≤ N_odd(E)` from the product formula, mirror forms have square odd norm, the budget is a monotone function of the fold profile.
8. **Field prime** `[C]` = Conjecture B: torsion points within `1/p` of `X_h` number `2^{o(N)}·C(N, j)·p^{−h}` beyond those on it;
   mechanism: a prime field has no additive subspaces (sum-product at `|μ_N| ≈ p^{0.08}`); must be an incidence proof.

**The one sentence.** The list of a line is the free energy of its isotropy group: every term of `L(u, w)` is a fold (rows killed), an
alphabet (orbit spins), or the random rate, and the two conjectures say there is nothing else, in characteristic zero (A) and at `p` (B).

**Generalization** `[D]`: for any evaluation set and field, `c* = max_H 2 b_H h_H` over window-preserving isotropy subgroups `H` of
`Aut(code) ⋊ ⟨Frobenius⟩` with a one-dimensional fixed row space. A chain of subgroups (`μ_{2^k}` over a prime field) gives a finite
`c*`; the Frobenius of an extension field adds families; a Gaussian-binomial lattice of subspaces (characteristic 2) gives `log L ≍ N` just
past Johnson. The structured exponent is monotone in the automorphism group, which is the structural content of "prime fields are
different".

## 1. The tower, fold, unfold, horizon, singularity

**The tower.** `π : μ_N → μ_{N/2}`, `π(x) = x²`, kernel `{±1}`. Iterated, `μ_N → μ_{N/2} → … → μ_2 → μ_1`. The levels are the
octaves: one octave = one squaring.

**Fold acts on every object of the problem.**
- *Words.* `f(x) = f₀(x²) + x·f₁(x²)`: the polyphase decomposition. `RS[μ_N, k]` folds to two interleaved copies of
  `RS[μ_{N/2}, k/2]`. This is the FRI fold.
- *Locators.* `σ_T(X)·σ_T(−X) = ±σ_{π(T)}(X²)` as multisets: the Graeffe root-squaring step. The gcd `h(X²) = gcd(F(X), F(−X))`
  of the lending theorem (§223) is the fold-invariant part of `F`.
- *Sets.* Every `T ⊂ μ_N` decomposes uniquely as `T = π⁻¹(Ū) ⊔ S`, `Ū ⊂ μ_{N/2}` the folded bulk and `S` the defect, which
  contains no antipodal pair. (§215)
- *Pencils.* A pencil `(u, w)` with margin `a` and a defect `S` fold to the stacked pencil `Π_S = (P_{u,r}, P_{w,r})_{r<2}` at
  level `N/2`: two Hankel blocks, `a` rows in total, words twisted by `σ_S` (the Forney erasure of `S`). (§215, §216)

**Unfold is the inverse direction.**
- A `2^j`-block stacked pencil at level `N/2^j` is the polyphase form of exactly one ordinary pencil at level `N` (interleaving).
  So the class `𝒞(a)` of stacked pencils of total margin `a` is the class of ordinary pencils seen at a lower octave. `[P]`, by
  definition of the polyphase decomposition.
- A set `Ū` at level `N/2` unfolds to the single coset-closed set `π⁻¹(Ū)`, and to the sets `π⁻¹(Ū) ⊔ S` once a defect is
  chosen. The choice of defect is the only freedom in unfolding, and it is what the defect entropy `H(ε)` counts.

**Horizon and singularity.** Fix a pencil of margin `a` at level `N` and fold it; each octave halves `N` and, for a pencil whose
words are functions of `x²`, halves the margin. The fold stops being informative when the margin reaches 2. Call that level the
**horizon** of the pencil:
> `N_h = 2N/a = 2/(1 − ρ − δ)`.

The horizon is a conductor, and it depends on the gap `g = 1 − ρ − δ` only. The **singularity** is `g → 0`, equivalently
`N_h → ∞`, equivalently the pole of the count at capacity. So:
- the singularity is far from the horizon exactly when the gap is small, which is the prize regime;
- at the prize threshold the horizon conductor is `N_h ≈ (b − λ)/H(δ)`, a few hundred points (see §4). The prize at `N ≈ 2^{24}`
  is decided at conductor a few hundred, seen through `a/2 ≈ 2^{14}` unfoldings.

---

## 1½. The one object at three places (2026-10-21, later) `[D]`

**The line can be removed.** By the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`, the AG chain's step 0), the worst case
over all lines is controlled by one line-free count:
> `ε(δ) ≤ poly(N)·max_j N(p; N, j, h)`, `N(p; N, j, h) = #{A ⊂ μ_N : |A| = j, e_1(A) = ⋯ = e_h(A) = 0 over F_p}`.
So the general object is the set of `N`-torsion points of `G_m^j`, modulo permutation, on the single variety
`X_h = {e_1 = ⋯ = e_h = 0}`, read at each place:
- **archimedean / characteristic 0**: torsion points *on* `X_h`. Laurent: torsion cosets (the fold and orbit families, the Landau list)
  plus isolated points; at 2-power `N` isolated points are decided by Lam–Leung antipodal balance, since the relation module of
  2-power roots of unity has no exotic vanishing sums.
- **the prime above 2**: the valuations of the records, exact by Lucas and Kummer through `e_m(T) = Σ_k C(t−k, m−k) e_k(T − 1)`; the
  fold is the Frobenius lift; the ultrametric tree is the only invariant of the orbit monoid.
- **the field prime `p`**: torsion points *near* `X_h`, within `𝔭`-adic distance `1/p`. Qualitatively Tate–Voloch (torsion cannot be
  `p`-adically close to a variety it does not lie on); quantitatively, the count at rate `p^{−h}`, which is Conjecture B.
- **all primes**: the product formula ties the places (budget, square norm), Chebotarev places each prime at its rung, the prime number
  theorem governs the tail.

**Survival rule** (corpus `K.cyclotomic.rank_core_and_k_are_torsion_on_and_near_the_variety`): a statement holds over `F_p` iff its proof
is pure incidence; over `Q` iff it uses the product formula. Every all-primes law in this note is of the second kind and is slack by
`p^{h−1}` at the field prime; B needs the first kind. Its physical mechanism is the one the deployed system itself names
(`L.cghll26_stwo`, Appendix A.5): a prime field has no additive subspaces, so the small multiplicative subgroup `μ_N` cannot be additively
structured, which is the sum-product phenomenon at `|μ_N| ≈ p^{0.08}`, where the known bounds (Bourgain–Glibichuk–Konyagin) save
`7·10^{−4}` bits of the needed hundreds. The amplification lemma does not rescue this: its baseline `r^{−j}(1 − r)^{−N}` is itself
exponentially above `C(N, j)`, so it needs a constant-factor saving `η < 1 − τ`, not a relative one.

## 2. Octaves and orbits: are they a symmetry?

The endomorphisms of `μ_N` are `x ↦ x^m`, `m ∈ Z/N`, the monoid `(Z/N, ·)`. It splits:
- **units** `m` odd: the Galois automorphisms; with the rotations `x ↦ ζx` they form `Aff(Z/N)`, the automorphism group of the
  pair (code, evaluation set). Its orbits on `t`-sets are the **orbits**.
- **non-units** `m = 2^j·m′`: the **octaves** composed with units. They are not invertible: an octave is not a symmetry of a
  level.

**Answer.** Orbits are the symmetry of each level. Octaves are the symmetry of the tower, not of a level: they are the structure
maps of the inverse system `(μ_{2^j})_j`. Two facts make them behave like a symmetry anyway:

1. **They commute with the orbits.** `π(ζx) = ζ²·π(x)` and `π(x^m) = π(x)^m`. So `Aff(Z/N)` acts on the whole tower compatibly,
   and every tower-statement can be made orbit-wise. `[P]`, trivial.
2. **They become invertible in the limit.** On the Tate module `T_2 μ = Z_2(1)` the octave is multiplication by 2, an
   isomorphism after inverting 2. So the octave is a genuine symmetry of the limit object and a symmetry "up to isogeny" at
   every finite level. This is the sense in which the fold is the Frobenius lift of the cyclotomic tower: `ζ ↦ ζ²` is the
   canonical `δ`-ring structure on `Z[ζ_{2^∞}]`, and the mod-fold-plane lane's "fold = Frobenius lift" is this fact.

**The invariant of the full monoid.** The orbit of a set under all of `(Z/N, ·)` is determined by its **fold profile**: how much of
`T` is coset-closed at each octave, equivalently the 2-adic tree of the exponent differences. This is the ultrametric structure
of `μ_N`, and it is the *only* invariant of the pair (code, evaluation set) beyond the orbit itself. Every statement that is
not an orbit-statement is a statement about the fold profile. `[D]`

**The operators.** Fold and unfold act on functions on sets: `π_*π^* = 2` (degree of the cover) and `π^*π_*` = averaging over
the antipodal fibre, with eigenvalues `0` and `2` on the odd and even parts. The "fold doubling" `H_I = K ⊕ K` of the apolar
note is the splitting of `π^*π_*` into these two eigenspaces. So the octaves generate an operator algebra on the counts, and
the constants in the laws below (`κ = 2`) are its eigenvalues. `[D]`

---

## 2½. Radix-2, Pascal and the fold calculus: the same tower at the prime 2 `[D]`

The earlier lanes (fold calculus, radix-2 framework, mod-fold plane, carry layers) are the exact theory of the place above 2. The
dictionary to this note:
- **butterfly = descent.** The polyphase split `f = f₀(x²) + x f₁(x²)` is the Cooley–Tukey radix-2 step; §215's descent is the butterfly
  applied to the key equation. The entropy factorisation `(1 + Y)^N = ((1 + 2Y) + Y²)^{N/2}` is Pascal's triangle folded once.
- **Pascal mod 2 = the fold profile.** `e_m(T) ≡ C(t, m)` modulo `(1 − ζ)`, and `e_m(T) = Σ_k C(t−k, m−k) e_k(T − 1)` gives
  `v(e_m(T)) ≥ min{k : C(t−k, m−k) odd}` (Lucas); Kummer's carries are the rungs. The radix-2 framework's "sheet bits", "sections",
  "crystal", "pin" are this note's sign vectors, antipodal alphabets, antipodally closed stratum and class congruence.
- **alphabets are merged Pascal rows.** The full orbit alphabet of `H` is `(1 + Y)^{|H|}`; silence and the pin merge coefficients:
  `(1+Y)² → 1 + 2Y` (antipode), `(1+Y)⁴ → 1 + Y + Y²` on pairs (Klein-even). Merging costs entropy and buys base margin; `2b_Hh_H` is the
  trade.
- **what the 2-adic calculus cannot do.** Its statements are valuations, i.e. product-formula statements at one place; the window
  condition does not descend the fold over `F_p` (the Graeffe cross term `2γX^l` survives in odd characteristic) and `F_p[Z/N]` is
  semisimple, so turns, Lucas layers and digits have no analogue at the field prime. This is the survival rule again: the 2-adic lane
  proves the place-2 and characteristic-0 halves and is silent on B, exactly as this note's archimedean half is.
- **pairs are 2-adic, triples are not `[P]`.** `Res(σ_T, σ_{T′}) = Π(x − y)` over roots of unity has 2-power norm, so the gcd structure
  of two locators, hence the pair law and the Johnson radius, is identical over `Q` and over every odd `F_p`; a `k`-configuration of
  locators with `k ≥ 3` has Sylvester-type minors of general norm, and mod-`p` rank drops begin there.

## 2¾. Every limit continued `[D]`+`[C]`

Where the framing stops, the next structure in the same direction:

1. **Pairs → k-configurations: Gabriel's ladder.** The `k` locator spans `V_i = σ_{T_i}·F[X]_{<a}` are `k` subspaces of `W = F[X]_{<t+a}`,
   a representation of the star quiver with `k` arms. `k = 2`: the only invariant is `dim V_1 ∩ V_2 = (|T_1 ∩ T_2| − (t − a))⁺`, discrete and
   field-free since resultants of locators are 2-units. `k = 3`: finite type (`D_4`), discrete isomorphism types, a mod-`p` rank drop is a
   type change at a prime dividing one determinant, so averaged over primes it is controlled up to a polynomial factor by heights.
   `k = 4`: tame (`D̃_4`), the first continuous modulus, a cross-ratio `λ ∈ F_p`, with exceptional orbits at `λ = −1` (harmonic, 2-torsion)
   and `λ = −ω` (equianharmonic, 3-torsion). This is the first place where the odd torsion of `F_p^×` can act, invisible in `Q(ζ_{2^K})`,
   which has no `ω`. `k ≥ 5`: wild. Conjecture B lives in the wild regime, which is the structural reason it is hard. "Triples mod 3" is
   right one step later: 3-torsion enters at quadruples.
2. **The 2-tower → `q`-towers.** For a `μ_q`-symmetric line the surviving rows are `j ≡ 0 mod q`, base margin `q`, and the orbit alphabet
   is the proper subsets of a `q`-orbit modulo silence, `2^q − 1` symbols at the uniform point: `c ≈ 2·log₂(2^q − 1)`, i.e. `3.17` for
   `q = 2` (the antipode) and `5.6` for `q = 3`, `9.9` for `q = 5`. **The structured exponent grows with the largest prime factor of `N`**:
   2-smooth domains are the safest smooth domains. `[C]`, needs the `q`-term extremal line (the three-term analogue of the two-term line).
   **`[X]` as stated (G4, 2026-10-21):** at `N = 24` the 7-symbol alphabet per 3-orbit is realised on the line `s_u = e(2) + βe(K−2)`, but
   margin 3 forces a second condition, `e_1(T)` a root of unity (`0.57 %` of signatures), and orbits `c`, `c + 4` have identical
   contribution sets so `e_2` takes only `19²` values: `Λ = 76` at `t = 9` against `7^8`; best line found `Λ = 80`. The extra rows of a
   `q`-tower are genuine conditions, not congruences; the `2^q − 1` entropy is not collected. The monotonicity claim is withdrawn.
3. **Two words → `k + 1` words.** Batching `u_0 + Σ γ_i u_i` gives a `(k+1) × a` window with codimension `a − k`; the Landau rule asks for a
   `k`-dimensional fixed row space, `b_H^{(k)} ≈ k·b_H`, so `δ*_k ≈ 1 − ρ − k·c*(ρ)/(2(b − λ))`: each batched word costs one more `c*/(2b)`.
4. **The prize prime's hypothesis, refined.** Beyond "no additive subspaces": the odd Sylow towers of `F_p^×` act on configuration moduli
   of order `k` through their `k`-torsion; `p − 1 ≡ 2 mod 3` removes the equianharmonic structure, and a small odd factor `q | p − 1`
   is a potential source of `q`-configuration families with no characteristic-zero shadow. The TOY32 prime has `p ≡ 2 mod 3`.

## 2⅞. The classification that does not go wild: Forney indices of the locator row `[P]`+`[D]`

The spans `V_i = σ_{T_i}·F[X]_{<a}` are not arbitrary subspaces: they are shift-modules of a polynomial in one variable, and `F[X]` is a
principal ideal domain. So the configuration of any number of them is classified for every `k`, by the invariant factors of a module,
and the star-quiver wildness of §2¾ does not apply. Concretely, `Σ_i V_i` is the image of `(A_i) ↦ Σ A_iσ_{T_i}` on `(F[X]_{<a})^k`, its
kernel is the part of the syzygy module `Syz(σ_{T_1}, …, σ_{T_k})` of row degree `< a`, and the syzygy module of a `1 × k` polynomial row is
free of rank `k − 1` with a row-reduced basis of degrees `d_1 ≤ ⋯ ≤ d_{k−1}`, the **Forney indices** (minimal indices) of the row. By
the predictable-degree property,
> **`dim(V_1 + ⋯ + V_k) = k·a − Σ_{i<k} (a − d_i)⁺`**, with `Σ_i d_i = t − deg gcd(σ_{T_1}, …, σ_{T_k})`.
So a `k`-configuration of error sets is classified, over every field, by a partition of `t − deg gcd` into `k − 1` parts. The pair law is
the case `k = 2`, `d_1 = t − |T_1 ∩ T_2|`. Generic tuples have the most balanced partition, `d_i ≈ t/(k−1)`, hence full rank iff
`k − 1 ≤ t/a ≈ b`; structured tuples have unbalanced partitions (pull-backs have indices divisible by `M`); and a mod-`p` accident
of a configuration is a change of the partition at `p`, which happens iff `p` divides a subresultant of the row, i.e. a maximal minor of
the degree-`d` Sylvester matrix of `(σ_{T_i})`. For `k = 2` these minors are products of root differences, 2-units; for `k ≥ 3` they have
general norm. The `k`-th moment over lines is a sum over partition types with explicit weights `p^{−rank}`; the structured count of a line
is the unbalance of the partition of its whole bad family. Conjecture B in this language: **the Forney partition of a configuration of
locators is the same over `F_p` as over `Q` except at the random rate**, uniformly in `k`. The classification is complete; the arithmetic
statement is unchanged.

## 3. The two inductions

### 3.1 Descent (fold): the exact recursion `[P]`

By §215/§216, over **any** field containing `μ_N` and with challenges preserved:
> **`bad_N(Π) = ⨆_S bad_{N/2}(Π_S)`**, the disjoint union over defects `S` of the bad sets of the twisted stacked pencils.

Consequences, all `[P]` modulo the identity:
- *Counts.* `#bad_N(Π) = Σ_S #bad_{N/2}(Π_S)`, and the same for distinct challenges per defect.
- *Random rates match.* `Σ_S #{Ū avoiding π(S), |π⁻¹(Ū) ⊔ S| = t} = C(N, t)` by uniqueness of the decomposition. So if every
  twisted pencil at level `N/2` has accidents at its own random rate `#Ū / p^{a−1}`, the pencil at level `N` has accidents at
  `C(N, t)/p^{a−1}`. **Conjecture B descends exactly**: B at level `N` for all pencils is implied by B at level `N/2` for all
  twisted two-block pencils, uniformly over the twist.
- *Exponents.* `h_E(a, δ) ≤ H(ε) + h(a, [δ − ε, δ])/2`: a defect extension carries half the exponent of one octave down plus the
  defect entropy (§215(b)).
- *Iterated to the horizon.* B at level `N` is implied by B at the horizon `N_h = 2N/a`, for `a/2`-block stacked pencils whose
  words are Forney twists of the polyphase components of `u, w`, **uniformly over all twists**. This is the honest residual of
  B in tower form: not a large conductor, but a small conductor with a large family of words. `[P]` for the reduction, `[C]`
  for the residual.

So "prove at the singularity by folding to the horizon" is a theorem for the *reduction*. What the fold cannot do is remove the
uniformity over twists; that is where the arithmetic of the prime must enter.

### 3.2 Lift (unfold): structure comes from below `[P]` locally, `[C]` globally

- Every coset-closed family at level `N` is the unfolding of a family at level `N/2` (trivial direction of the decomposition).
- The tie lemma (§213) says that on every positive-dimensional coset of bad sets the window degrees are tropically rank one and
  every lost degree is a tie or a charge; the affine ties are free points, free cosets `Z^M − s` and mirror pairs. Free cosets are
  unfoldings; mirror pairs are the dihedral part of the orbits. The local statement is therefore: **positive-dimensional
  structure is generated by unfolding and by the orbits.** `[P]`
- The global assembly, that every positive-dimensional component of the bad locus over `C` is such an unfolding, is the
  structure half of Conjecture A. In torus language it is Laurent's theorem for the determinantal variety; in tower language it
  is: **the only fixed points of the fold are the folds.** `[C]`

### 3.2½ The global assembly for product ties: rotating groups are pull-backs of pair-free patterns `[P]`, and what remains

**Setting.** A product tie moves disjoint groups of points of `T` by independent parameters: `T(y) = B ⊔ ⊔_i ω_{G_i}·y_i`, with a fixed core
`B`, patterns `ω_{G_i} ⊂ μ_N`, and `y_i` on a torus. By §213(b) (Segre), rank `≤ 1` along a product tie reduces to **linear windows**: on a
silent tie one word `g = c_w u − c_u w` has all `a` rows zero, on an active tie each word has `a − 1` rows zero. So it suffices to treat one
linear window `L(T) = Σ_m β_m e_m(T)`, with shifts `L^{(k)} = Σ_m β_m e_{m−k}` (for pencil rows, the shift moves the row up the Hankel
matrix: `E_j^{(k)} = E_{j−k}`, the extended window).

**Coproduct `[P]`.** `e_m(B ⊔ X) = Σ_r e_r(X)e_{m−r}(B)`, hence `L(B ⊔ X) = Σ_r e_r(X)·L^{(r)}(B)`, and for rotating groups
`e_r(ω_G y) = y^r e_r(ω_G)`:
> `L(T(y)) = Σ_{r_1,…,r_k} y_1^{r_1}⋯y_k^{r_k} · Π_i e_{r_i}(ω_{G_i}) · L^{(r_1+⋯+r_k)}(B)`.
It vanishes identically iff every coefficient does. Write `F(B) = {r : L^{(r)}(B) = 0}` for the **free shifts** of the core and
`R_i = {r : e_r(ω_{G_i}) ≠ 0}` (always `0, |G_i| ∈ R_i`). The family condition is
> **`R_1 + ⋯ + R_k ⊆ F(B)`**:
the core must be free at every sum of nonzero-record indices of the patterns. In particular `0 ∈ F` (the core is bad) and `Σ|G_i| ∈ F`.

**Classification of one pattern `[P]`.** `e_{g−1}(ω_G) = e_g(ω_G)·e_1(ω_G^{−1})`, and a vanishing sum of `g` distinct 2-power roots of
unity is a union of antipodal pairs (Lam–Leung). So `g − 1 ∉ R` iff `ω_G` is antipodally closed, `ω_G = π^{−1}(ω_1)`, and then
`e_r(ω_G) = 0` for odd `r` and `e_{2r′}(ω_G) = ±e_{r′}(ω_1)`: the condition descends one octave with `R ↦ R/2`. Induct:
> every rotating pattern is `ω_G = π_M^{−1}(ω′)` with `ω′ ⊂ μ_{N/M}` **pair-free**, `M = 2^j`, and `R(ω_G) = M·R(ω′)`.
The rows killed by the fold (`r ∉ MZ`) cost the core nothing; the surviving shifts `M·R(ω′)` must be free shifts of the core. Three cases:
- `ω′` a single point: `R = {0, 1}`, `ω_G` is a full coset of `μ_M`, the core must be free at shifts `0, M`: the **fold** (source D).
- `ω′` record-free (all `e_{r′} ≠ 0`, the generic pair-free set): the core must be free at `0, M, 2M, …, M|ω′|`: `|ω′|` extra rows one
  octave down: **free points / defects** (sources A, E), each point of `ω′` costing one row.
- `ω′` pair-free with interior record zeros: the **sporadic patterns**, isolated by Laurent, no exponential families.
A mirror pair `{xy, x′/y}` gives `L(B) + (xy + x′y^{−1})L^{(1)}(B) + xx′L^{(2)}(B) ≡ 0`, i.e. `L^{(1)}(B) = 0` and `L(B) = −xx′·L^{(2)}(B)`: a
**charge** between shifts 0 and 2, which the palindromic lines of §188(b) satisfy identically; this is the reflection source with its
class condition.

**Checked exhaustively at `N = 32`, `g ≤ 8` (proxigap-d0, 15 033 172 sets exact) `[T]`, with one correction.** Lam–Leung holds (all `2516`
sets with `e_{g−1} = 0` are antipodally closed) and the pull-back law `Z(G) = {r : M ∤ r} ∪ M·Z(G′)` holds for every set, with `M` the
largest 2-power such that `G` is a union of `μ_M`-cosets. **Pair-free sets never have a vanishing record** (none for any `g ≤ 8`): the
pair-free interior carries no sporadic zeros at this conductor. The case analysis above missed the class **partially paired `G′`**:
antipodal pairs `X` plus a pair-free part `F`, not antipodally closed, whose records vanish by cancellation in the peeling identity
`e_r(G′) = Σ_i (−1)^i e_i(X²)e_{r−2i}(F)`. All of these are charges: `F` mirror-symmetric with centre a pair square (`9968` sets, e.g.
`{x, −x} ∪ {y, z}` with `yz = x²` gives `Z = {2}`), mirror with another centre (`4416`), two pairs forming a `μ_4`-coset with the product
condition `ΠF = 1` (`2816`, seven orbits, `Z = {4}`), and exactly two sporadic orbits (`384` sets, `g = 8`: `[0,1,2,4,8,17,18,22]` and
`[0,1,2,3,9,16,18,23]`). So the third case of the classification reads: **the free part of a pattern is record-free unless a charge
relation ties it to the pairs**, and charges are codimension-one relations among the pattern's points, polynomial in count.

**Consequence `[D]`.** On product ties the positive-dimensional part of the bad locus is generated by three mechanisms and nothing else:
folds, free points with their row cost, and charges between shifts; the patterns' only freedom beyond these is the sporadic layer. The
count of a family is `#{cores with the required free shifts} × #{patterns}`, which is the variational problem of §189 with the deficit
accounting of §4: the fold is the only mechanism that removes rows without cost, which is why the alphabets sit at the horizon. The
proof uses the coproduct, Lam–Leung and induction on the octave only.

**What remains for the full global assembly `[C]`.** Ties whose coordinates carry mixed characters (`x_i = ω_i y^{v_i}` with the `v_i`
not along axes): the coproduct still gives a Laurent polynomial in `y`, but its coefficients collect several `(r_i)` with the same
monomial, so the condition is a cancellation among core shifts rather than a product of vanishing conditions. §213(e) calls these
barycentric charges of size `≥ 3`. Laurent's theorem says these cosets exist in finite number for a given pencil; whether any carries
positive entropy is the open half, and the Venn forcing of §2⅞ (a syzygy with `|E_i| ≥ a` kills `A_i`) is the tool to try on them.

### 3.2¾ What the sporadics are: the horizon relation unfolded rung by rung `[P]` on the two orbits, `[D]` in general

Both sporadic orbits at `N = 32` are telescopes of the single relation `ζ^{16} = −1` through fold and arc identities. Write
`G = X ⊔ F` (pairs, free part); the vanishing record is `e_4(G) = e_4(F) − e_1(X²)e_2(F) + e_2(X²)` by peeling.

**Orbit 1, `G = [0,1,2,4,8,17,18,22]`**: pairs `{1,17}, {2,18}` with squares at exponents `2, 4` (an arc of step 2), free part
`F = {0,4,8} ⊔ {22}`, an arc of step 4 plus a point. Then `e_1(A) = 1 + ζ⁴ + ζ⁸ = (1 − ζ^{12})/(1 − ζ⁴)` for the arc `A`,
`e_2(F) = e_1(A)(ζ⁴ + ζ^{22})`, `e_4(F) = ζ²`, `e_1(X²) = ζ²(1 + ζ²)`, `e_2(X²) = ζ⁶`, and the vanishing is the identity
> `(1 + ζ²)(1 − ζ²)·(1 + ζ⁴ + ζ⁸)·ζ⁴ = (1 − ζ⁴)(1 + ζ⁴ + ζ⁸)ζ⁴ = ζ⁴(1 − ζ^{12}) = ζ⁴ − ζ^{16} = 1 + ζ⁴`,
a Graeffe step `(1 − ζ²)(1 + ζ²) = 1 − ζ⁴`, an arc telescope `(1 − ζ⁴)(1 + ζ⁴ + ζ⁸) = 1 − ζ^{12}`, and the horizon `ζ^{16} = −1`.

**Orbit 2, `G = [0,1,2,3,9,16,18,23]`**: pairs `{0,16}, {2,18}`, squares at `0, 4`; free part two mirror pairs `{1,9}, {3,23}` with antipodal
centres (`ζ^{10}`, `ζ^{26} = −ζ^{10}`). Then `e_2(F) = (ζ + ζ⁹)(ζ³ + ζ^{23}) = ζ⁴(1 + ζ⁸)(1 − ζ⁴)`, `e_4(F) = ζ⁴ = e_2(X²)`, `e_1(X²) = 1 + ζ⁴`, and
> `(1 − ζ⁴)(1 + ζ⁴)(1 + ζ⁸) = 1 − ζ^{16} = 2`,
two Graeffe steps ending at the horizon.

**General law `[D]`.** Records of arcs are Gaussian binomials at `ζ`, products of the cyclotomic numbers `1 − ζ^m` (corpus
`M.arc_records_are_gaussian_binomials`). The multiplicative relations among the `1 − ζ^m` for 2-power conductor are generated by the
distribution relations `Π_{k<d}(1 − ζ^m ζ_d^k) = 1 − ζ^{md}` and conjugation (Bass, Ennola); for `d = 2` the distribution relation is
the Graeffe step `(1 − ζ^m)(1 + ζ^m) = 1 − ζ^{2m}`, i.e. the fold. So **a sporadic zero is a vanishing sum whose antipodal balance is not
termwise but appears after regrouping the set into arcs across rungs, so that the product of their Gaussian binomials telescopes by
distribution relations to the horizon relation.** Structured zeros are the termwise balances (cosets and mirrors), sporadic zeros the
telescoping ones, and both are the one relation `1 + ζ^{N/2} = 0` unfolded: cosets unfold it by whole rungs, arcs by partial rungs.
This is the induction from the horizon the fold/unfold calculus predicts: every rung contributes one Graeffe factor, every arc one
geometric series. It also predicts that sporadic orbits are indexed by chains of arc steps compatible across rungs, hence polynomially
many per record, while charges on products of records (the minors) can combine them exponentially.

**Checked at `N = 64`, all `5.13·10⁹` sets with `g ≤ 8` (proxigap-d0) `[T]`.** The pull-back law holds on all `350 984` sets with a vanishing
record, pair-free sets never vanish, the charge taxonomy covers everything except `5` orbits (`3840` sets, `g = 8`, `Z = {4}`): two are the
`N = 32` orbits embedded by doubling, two are the same two shapes with the pair offset at `32`, one is new (`[0,1,5,21,32,37,43,45]`).
The agent's termwise certificate for all seven orbits: after cancelling the `56` of `70` terms that meet a pair in one point, the `14`
survivors live in `Z[ζ_{N/2}]` and cancel as one **half-mirror** (a 2-subset of `F` whose product is a pair square, e.g. `f_0f_4 = y_2`) plus
a five-pair antipodal **transfer** `y_i f_af_b = −y_j f_cf_d`, entirely one level down. That is the termwise form of the telescoping above:
the half-mirror is the arc's end, the transfer is the Graeffe step. Sporadic orbits so far: `2` at `32`, `5` at `64`, consistent with
polynomial growth by arc chains.

### 3.2⅞ Mixed-character ties: the relation lattice of the characters, pins, and the entropy ordering `[P]`+`[D]`

**The general tie criterion `[P]`.** Group the moving points by character: tied groups `G_v` with patterns `ω_{G_v}`, characters `v ∈ Z^m`
(distinct across groups). Every subset `S` of the moving part is `⊔_v S_v`, with weight `Σ_v |S_v|·v`, so the coproduct gives
> `L(T(y)) = Σ_μ y^μ · Σ_{r : Σ_v r_v v = μ} Π_v e_{r_v}(ω_{G_v}) · L^{(|r|)}(B)`, `|r| = Σ_v r_v`.
For product ties the characters are independent and each `μ` has one `r`: the §3.2½ criterion. For mixed ties several `r` share a `μ`
exactly when `r − r′` lies in the **relation lattice** `Λ = {n : Σ_v n_v v = 0}` of the characters, and then terms at shifts `|r|` and
`|r| + |n|` can cancel: a **charge of size `|n|`**. Relations with `|n| = 0` are tied groups (already classified); the mirror pair is the
relation `n = (1, 1)` on characters `(v, −v)`, size 2; the barycentric triple is `(1,1,1)` on `v_1 + v_2 + v_3 = 0`, size 3.

**Pins need geometric lines `[P]`.** A charge of size `s` cancels the weight-`μ` coefficient only if `L^{(|r|+s)}(B)/L^{(|r|)}(B)` equals a
fixed ratio of pattern records. For this to hold on a positive-dimensional family of cores, the two shifted windows must be
proportional as linear forms, `β_{m+s} = κβ_m`, i.e. the word's syndromes are geometric with period `s`: the word is a sum of point
masses over a fibre of `x ↦ x^s`, a `μ_s`-coset, so `s = 2^j`. For a single core the pin can hold by coincidence, which is the isolated
layer. On an `s`-geometric line a pinned `s`-tuple (characters summing to zero, product `= −1/κ`) requires the core to be free at shifts
`1, …, s − 1` and nothing at shift 0; the single points and sub-tuples force the odd shifts but not `L(B)` precisely because their weights
are distinct from `0`. Sub-relations kill the pin: a 4-tuple on a 2-geometric line has pair sub-weights that force `L(B) = 0`.

**Entropy ordering `[D]`.** Rows bought per point, in the three mechanisms: a full coset (fold) costs no row per point; a pinned
`2^j`-tuple costs `(2^j − 1)` rows for `2^j` points, `½` per point at `j = 1`, rising to one per point as `j` grows; a free point costs one row.
So folds dominate, then mirror pairs, then larger barycentric charges, then free points. This is why the maximal families are generated
by the dihedral group: folds and size-2 relations. Together with §3.2½ it gives the completeness of the Landau list at the exponent
level, conditional on the strictness of the ordering in §189's variational currency `2·b_H·h_H`, which is computed only for `j = 1`.

**The exponential "sporadic" counts resolved `[D]`.** Isolated zeros of a single record are arc telescopes, polynomially many (§3.2¾). The
earlier measured `2^{0.4N}` non-coset zeros of the minor are not isolated points: by descent, `T = π^{−1}(Ū) ⊔ F` is bad iff `Ū` is bad for the
`F`-twisted pencil one octave down, so they are the defect source (E), families at lower level with a varying twist, whose exponent §215
already bounds by `H(ε) + h/2`. Laurent's finiteness therefore applies to a polynomially small set, and `A_spor′` in the form "the
0-dimensional part is `2^{o(N)}`" is the statement that isolated zeros of minors are telescopes too.

**What is still unclear.**
1. The exact `(b, h)` of pinned `2^j`-tuple families for `j ≥ 2`, to make the entropy ordering a strict inequality in `2bh`.
2. Relation lattices of rank `≥ 2` (a mirror pair inside a pinned quadruple, nested relations), where several charges share weights.
3. Nested cores: when the core is itself a positive-dimensional coset, the ratios of its shifted windows are rational functions on it,
   and the pin condition becomes a tie condition one level in; the recursion should close by induction on `t`, not written.
4. Isolated zeros of two-column minors: whether every one is a product of distribution relations (the test queued with the agent).
Venn forcing was the wrong tool for cosets: it classifies configurations of several sets; for one family the right invariant is the
relation lattice of the characters, which is what produced the criterion above.

### 3.2.9 The nested-core recursion in general: every record is the radix-2 convolution of its rung defects `[P]`, and the one base conjecture

**The canonical decomposition.** Every set has one tower decomposition: `B_0 = T`, and at each rung `B_j = S_j ⊔ π^{−1}(B_{j+1})` with `S_j`
the pair-free part of `B_j` (the rung-`j` **defect**, a subset of `μ_{N/2^j}`) and `B_{j+1}` the squares of its antipodal pairs. No core,
no moving part: the "core" at each rung is the next bulk, and nesting is the tower itself.

**The identity `[P]`.** Iterating the peeling identity `e_m(B_j) = Σ_i (−1)^i e_i(B_{j+1}) e_{m−2i}(S_j)` down the tower gives
> **`e_m(T) = Σ_{r_0 + 2r_1 + 4r_2 + ⋯ = m} (−1)^{r_1 + r_2 + ⋯} · Π_j e_{r_j}(S_j)`**:
the record of a set is the radix-2 convolution of the records of its rung defects, the index `m` read in binary with digit `r_j` at rung
`j` (digits may exceed 1; they are the record indices). A linear window is then
`L(T) = Σ_{(r_j)} ± β_{Σ 2^j r_j} Π_j e_{r_j}(S_j)`, a multilinear form in the defect records with the syndromes read in radix 2.
Special cases: `S_0 = ∅` gives `e_m(T) = ±e_{m/2}(B_1)` for even `m` and `0` for odd `m`, the fold law; one rung gives the descent lemma;
the sporadic identity `e_4 = e_4(F) − e_1(X²)e_2(F) + e_2(X²)` is the two-rung case.

**The mechanism, once `[D]`.** Along a family only defects move. The window vanishes identically iff, for each moving defect, the
rotating-group criterion holds against the twisted window formed by the other rungs. Hence there are exactly three ways a window
vanishes on a family, and they are the three mechanisms found piecemeal above:
1. **absent digits**: a defect is empty at a rung, so every index with a nonzero digit there is killed: the fold, free of rows;
2. **vanishing twisted windows**: a moving defect with nonzero records forces the other rungs' convolution to vanish at every index it
   touches: free points, one row each;
3. **cross-rung identities**: cancellation inside the convolution between products of records from different rungs: charges when the
   line is geometric (the pins), telescopes when the defects are arcs (the sporadics), both distribution relations of cyclotomic units.
Within one rung no cancellation is available if the defect is pair-free and record-free, which is the next point.

**The base conjecture `[C]`, with its standing.** *Pair-free records are nonzero:* for `G ⊂ μ_{2^K}` with no antipodal pair,
`e_r(G) ≠ 0` for `0 ≤ r ≤ |G|`. Equivalently (bialternant) a specific minor of the `2^K`-point DFT with fold-injective rows is nonzero, which
is Chebotarev's theorem at 2-power order on the fold-injective locus; the corpus notes it is false off that locus (combs) and that
Frenkel's `p`-adic proof fails here because the residue field is `F_2`. It holds when `C(|G|, r)` is odd (reduce modulo `1 − ζ`), and
exhaustively for all `G` with `|G| ≤ 8` at `N = 32, 64` and all sizes at `N ≤ 16`. It is a statement about one set, one record, no line
and no prime, and it is the base case of the whole recursion: given it, mechanisms 1–3 are the complete list of ways a family can be
bad in characteristic zero, and the structured theorem reduces to the entropy accounting of §189 plus the finiteness of telescopes.

### 3.2.10 On proving the base conjecture: what is proved, what the corpus already knows, and why congruences cannot do it

**Identification.** The base conjecture is the corpus's `(K1)` on the fold-injective locus: `M.no_pair_free_zero_record_at_conductor_32`
(exact for sizes 4, 6, 8), `M.pair_free_extreme_layers_nonvanishing` (`e_1, e_2, e_{g−2}, e_{g−1} ≠ 0` for every pair-free set, proved),
`M.one_tick_law` (the radix split `e_j = P + ζQ`, `P, Q ∈ Z[ζ_{N/2}]`, with `e_j = 0` iff `P = Q = 0`), and the measured depth laws of the
sections (`K.padic.the_depth_saturates_at_two`: the maximal valuation of a pair-free record reaches `5h/2 − 6` with `h = N/2 = v(2)`).

**Two layers proved here in one line each.** `e_1(G) ≠ 0`: in `F_2[w]/(w^M)` with `z^b = (1+w)^b = Σ_{k⊆b} w^k`, the coefficient of `w^k` in
`Σ_i z^{b_i}` is `#{i : k ⊆ b_i}`, which is `1` for a bitwise-maximal `b_i`. `e_{g−1}(G) = e_g(G)·e_1(G^{−1}) ≠ 0` by the mirror law.

**A necessary condition, and why it is not sufficient `[P]`+`[X]`.** Write a pair-free `G` as `{s_iζ^{b_i}}` with `b_i ∈ [0, N/2)` distinct
and signs `s_i`; the `ζ^c`, `c < N/2`, are a `Z`-basis, so
> `e_r(G) = 0 ⟹ e_r(G) ∈ 2Z[ζ_N] ⟹` every `r`-subset-sum count of the folded set `B = {b_i} ⊂ Z/(N/2)` is even,
equivalently `e_r(z^{b_1}, …, z^{b_g}) = 0` in the group algebra `F_2[Z/(N/2)]`. For `r = 1` this is the maximal-bit argument; for
`g ≤ 4`, `r = 2` a coincidence count shows it fails (the three parallelogram relations force two points equal). But as a route to the
conjecture it is dead: records of pair-free sets can be divisible by `4` (depth `5h/2 − 6 > 2h`), so the "parity lemma" that would be
needed, `e_r(G) ∉ 2Z[ζ]`, is false in general. No congruence argument modulo a fixed power of 2 can prove `(K1)`; the corpus's
`K.cyclotomic.generic_point_arguments_cannot_prove_core2` says the same for ultrametric and Mahler-measure arguments: it is an equality
case, decided by an identity. The fold recursion modulo 2, `e_r(B)² = Σ_{i+2j=r} e_i(S̄)e_j(X̄²)`, is lossy for the same reason: squaring
kills the top half of the digits.

**What the structured theorem actually needs `[D]`.** Not `(K1)` exactly, but its counting form: pair-free `g`-sets with a vanishing
`e_r` are `2^{o(N)}` in number. A positive-dimensional family of such zeros would be a tie for the monomial window `e_r`, and by the
rotating-group criterion with `L^{(k)} = e_{r−k}` a rotating pair-free pattern `G′` against a core `B` needs `e_{r−k}(B) = 0` for
`0 ≤ k ≤ |G′|`, i.e. a core with `|G′| + 1` consecutive vanishing records, which is a smaller instance; so by induction on size the
pair-free zeros of one record form no positive-dimensional family, and Laurent makes them finite per conductor. The exact nonvanishing
remains open; its counting form is what the exponent-level theorem uses, and it is within reach of this recursion.

### 3.2.11 The counting form made explicit: the two-record reduction, the charge cores, and the sheet-balance form of `(K1)`

**Two-record reduction `[P]`.** Let a product torsion coset of pair-free zeros of `e_r` have patterns `ω_v` (pair-free, since subsets of
pair-free sets) and core `B`. The coproduct with `L = e_r`, `L^{(k)} = e_{r−k}`, gives `Π_v e_{r_v}(ω_v)·e_{r−Σr_v}(B) = 0` for all `(r_v)`.
Taking all `r_v = 0` gives `e_r(B) = 0`; taking one `r_v = 1` and using `e_1(ω_v) ≠ 0` for pair-free patterns (the maximal-bit argument,
proved) gives `e_{r−1}(B) = 0`. So **every product family of pair-free zeros of one record has a strictly smaller pair-free core with two
consecutive vanishing records**, and nesting families adds one consecutive vanishing record per level, bounded by `e_1 ≠ 0`. Hence the
statement "no pair-free set has two consecutive vanishing records" (a special case of `(K1)`) already forbids all product families of
pair-free zeros; the extreme-layer theorem forbids them when `r ≤ 3` or `r ≥ g − 2`.

**Charge cores for mixed families `[P]`.** With character relations, the weight-zero coefficient acquires extra terms: for a mirror pair
of product `c`, `e_r(B) + c·e_{r−2}(B) = 0`. So mixed families of pair-free zeros need cores satisfying a two-term window with a
root-of-unity coefficient, a pinned ratio `e_r(B)/e_{r−2}(B) ∈ −μ_N`. The recursion therefore does not close on records alone; it
closes on the class of **short linear windows with cyclotomic coefficients**, which is the general tie problem of §3.2⅞. This is the
precise sense in which the base conjecture and the global assembly are one induction: on the size of the set and the length of the
window.

**Isolated points.** Laurent makes the isolated pair-free zeros of `e_r` finite per conductor, but the known effective bounds
(Aliev–Smyth, `c_1(g)·d^{c_2(g)}` with `c_2` exponential in the number of variables `g ≈ N/2`) are far beyond `2^{o(N)}`. So the counting
form rests on the exact statement after all, unless the telescope classification (§3.2¾) is proved complete for pair-free sets, where no
example is known.

**The sheet-balance form of `(K1)` `[P]` as a reformulation.** Write a pair-free `G = {ζ^{b_i + (N/2)ε_i}}`, `b_i ∈ [0, N/2)` distinct,
`ε ∈ F_2^g`. For an `r`-subset `S` the exponent sum is `Σ_S b_i + (N/2)Σ_S ε_i`, so its sheet (which half of `μ_N` it lands in) is
`β(S) = carry(S) + ⟨1_S, ε⟩ mod 2`, with `carry(S) = ⌊Σ_S b_i/(N/2)⌋ mod 2` depending on `B` alone. Lam–Leung then reads:
> **`e_r(G) = 0` iff on every fibre `F_c = {S : |S| = r, Σ_S b ≡ c mod N/2}` of the folded subset-sum map, the twisted carry
> `carry(S) + ⟨1_S, ε⟩` takes the values 0 and 1 equally often.**
`(K1)` says no linear twist `ε` balances the carry on all fibres at once. The parity route of §3.2.10 is the case of an odd fibre; the
open case is when every fibre is even and the carry pattern itself must be shown unbalanceable. This is the corpus's sheet-bit picture
(records as Reed–Muller codewords in the sheet bits) in its sharpest form, and it is a finite combinatorial statement about one set
`B ⊂ [0, N/2)` and the carries of its subset sums: no roots of unity remain in it.

### 3.2.12 The formula sheet: two decimations, one divisibility, and the alternating sheet sum `[P]`

Let `E_T(X) = Π_{x∈T}(1 + xX) = Σ_r e_r(T)X^r` be the record polynomial. Three exact identities organise everything above.

**Decimation in frequency (the butterfly).** Split `G` by exponent residue mod `2^k`: `G = ⊔_ρ ζ^ρ H_ρ` with `H_ρ ⊂ μ_{N/2^k}`. Then
> `E_G(X) = Π_{ρ<2^k} E_{H_ρ}(ζ^ρ X)`, and for `k = 1`: `e_r(G) = Σ_j ζ^j e_j(H_1) e_{r−j}(H_0)`.
`G` is pair-free iff every `H_ρ` is pair-free in `μ_{N/2^k}`. Since `{1, ζ}` is a `Z[ζ²]`-basis, `e_r(G) = 0` iff both parity-class sums
`Σ_{j even}(ζ²)^{j/2}e_j(H_1)e_{r−j}(H_0)` and `Σ_{j odd}(ζ²)^{(j−1)/2}e_j(H_1)e_{r−j}(H_0)` vanish: the one-tick law's `P = Q = 0`, two
equations one octave down in the records of two pair-free sets. For a window, `L(G) = Σ_j ζ^j e_j(H_1)L^{(j)}(H_0)`.

**Decimation in time (the tower, §3.2.9).** `e_m(T) = Σ_{Σ2^j r_j = m} ± Π_j e_{r_j}(S_j)` over the pair-free rung defects, with Graeffe
`E_G(X)E_G(−X) = E_{G²}(−X²)`, i.e. `e_k(G²) = e_k(G)² + 2Σ_{i<k}(−1)^{i+k}e_i(G)e_{2k−i}(G)`, as the one-step version. The two decimations
are the two radix-2 FFTs of the same polynomial; the first splits by residue of the exponent, the second by antipodal structure.

**The divisibility form of `(K1)`.** Write a pair-free `G = {s_iζ^{b_i}}`, `b_i ∈ [0, M)` distinct, `M = N/2`, `s_i = ±1`, and let
> `Ψ_r(z) = Σ_{|S|=r} s^S z^{Σ_S b_i} = [u^r] Π_i (1 + s_i u z^{b_i}) ∈ Z[z]`,
the signed integer subset-sum polynomial (no reduction). Then `e_r(G) = Ψ_r(ζ)`, so
> **`(K1)` ⟺ `Φ_N(z) = z^M + 1` never divides `Ψ_r(z)`** for distinct `b_i < M`, any signs, `1 ≤ r ≤ g − 1`.
Split `Ψ_r` into sheets by the integer carry, `Ψ_r(z) = Σ_q z^{qM} A_q(z)` with `deg A_q < M`, `A_q(z) = Σ_{S : ⌊Σ_S b/M⌋ = q} s^S z^{Σ_S b − qM}`.
Then `e_r(G) = Σ_q (−1)^q A_q(ζ)` and, the `ζ^c` (`c < M`) being a basis,
> **`e_r(G) = 0` ⟺ `Σ_q (−1)^q A_q(z) = 0` as a polynomial**: the alternating sum of the sheet polynomials vanishes identically.
This is the sheet-balance form of §3.2.11 with the signs built in. Its proved cases are degree arguments: `Ψ_1` and `Ψ_{g−1}` (after the
monomial factor `z^{Σb}`) have degree `< M` and are nonzero, so they sit on one sheet and cannot vanish at `ζ`; `Ψ_g` is a monomial.
The middle layers have `r` sheets, and the statement is that no choice of signs makes the alternating sheet sum cancel. The necessary
condition of §3.2.10 is its reduction modulo 2, where the signs disappear.

**What the formula sheet gives and does not give.** Every mechanism of the structured theorem is one of these identities applied along
a tie; the base conjecture is the one statement that is not an identity but the absence of one. Its honest standing: extreme layers
proved, all sizes `≤ 8` at `32` and `64` exhaustive, the alternating-sheet form as the object on which an invariant has to be found.

### 3.2.13 The technique to invent: a carry calculus at the horizon (Kummer for pair-free sets) `[P]` for arcs, `[C]` in general

**The thinking model in one sentence.** A record of a set of `2^K`-th roots of unity is divisible by the uniformiser `π = 1 − ζ` once
for every carry in a binary addition, each carry at rung `j` costing `2^(j−1)`; the record vanishes only when a carry reaches the
horizon rung `K`, whose cost is infinite; a pair-free set is exactly a set with no horizon rung. The elegant proof of `(K1)` is the
calculus that makes the first clause true for every pair-free set and not only for arcs.

**The arc theorem, proved.** Let `ζ` be a primitive `N = 2^K`-th root of unity, `M = N/2`, `π = 1 − ζ`, so `v_π(2) = M` and
`v_π(1 − ζ^b) = 2^(v_2(b))` for `b ≢ 0 (N)`. For the arc `A_n = {1, ζ, …, ζ^(n−1)}` the `q`-binomial theorem gives
`e_r(A_n) = ζ^(r(r−1)/2) [n choose r]_ζ`, and the cyclotomic factorisation
`[n choose r]_q = ∏_d Φ_d(q)^(ε_d)`, `ε_d = ⌊n/d⌋ − ⌊r/d⌋ − ⌊(n−r)/d⌋ ∈ {0,1}`, evaluated at `q = ζ`, has `Φ_d(ζ)` a `π`-unit unless
`d = 2^j`, where `v_π(Φ_(2^j)(ζ)) = 2^(j−1)` for `1 ≤ j ≤ K−1` and `Φ_(2^K)(ζ) = 0`. Since `ε_(2^j) = 1` exactly when the binary
addition `r + (n−r)` carries into bit `j`,

    v_π(e_r(A_n)) = Σ_(j=1)^(K−1) 2^(j−1) · c_j(r, n−r),      c_j = carry into bit j,      e_r(A_n) = 0  ⟺  c_K = 1  ⟺  n ≥ N.

Three readings. (i) It is Kummer's theorem with the integer weight of a carry, `v_π(C(n,r)) = M · Σ_j c_j`, replaced by the fold weight
`2^(j−1)`: the integer binomial sees every carry at horizon weight `M = 2^(K−1)`, the record at `ζ` sees rung `j` at weight `2^(j−1)`,
the two agree at the horizon, and the ratio `2^(K−j)` is the fold multiplicity of rung `j`. (ii) The rung weights form the geometric
series `1 + 2 + … + 2^(K−2) = M − 1 = v_π(2) − 1`: a pair-free arc (`n ≤ M < N`) can carry at every rung below the horizon and its
record is then exactly one step short of being even, `e_1(A_M) = 2/(1−ζ)`; summed to infinity the series is the 2-adic zero. This is the
geometric-series thesis of the campaign in valuation form. (iii) Chebotarëv at prime order `p` is the one-rung case: `v_π(1 − ζ_p^b) = 1`
for every `b ≢ 0`, all root differences sit on the same rung, and Frenkel's expansion has a single leading form, a Vandermonde in
exponents that are distinct mod `p`. At `2^K` the differences `x/x_0 − 1`, `x ∈ G`, sit on rungs `1, …, K−1` (valuations
`1, 2, …, M/2`), the leading form at rung 1 is a Vandermonde in exponents mod 2, which vanishes, and one has to descend the ladder.
That is the whole difficulty of the prime-power case, and the reason the pair-free condition is the right hypothesis: it says the
ladder stops one rung below the horizon.

**The scale lemma `[P]`.** For pair-free `G` and any base point `x_0 ∈ G`, every `x ∈ G ∖ {x_0}` has `v_π(x/x_0 − 1) = 2^(v_2(b−b_0))
≤ M/2`, and at most `M/2^j − 1` points have valuation `≥ 2^j`. Proof: pair-free means the exponents are distinct mod `M`, so
`v_2(b − b_0) ≤ K−2`, and residues mod `2^j` have at most `M/2^j` representatives among exponents distinct mod `M`. So the Newton
polygon of `E_G` expanded at any of its own roots is known exactly: its slopes are the rung weights, none is the horizon, and the
roots of a pair-free set are all closer to one another than `2` is to `0`.

**The twisted convolution and the tie problem.** Decimation in frequency (§3.2.12) writes `G = G_0 ⊔ ζ G_1` with `G_0, G_1 ⊂ μ_M`
pair-free in `μ_M`, and

    e_r(G) = Σ_i e_i(G_0) · ζ^(r−i) · e_(r−i)(G_1).

By induction every term is nonzero; the record vanishes only if the terms of minimal valuation cancel. The twist `ζ^(r−i)` is a unit,
so it does not move valuations; it moves leading digits, and `ζ^j − 1` has valuation `2^(v_2(j))`: two tied terms with twists `ζ^j`,
`ζ^j'` are separated at depth `2^(v_2(j−j'))`, one rung down. This is the unfold step: a tie at rung `j` is decided at rung `j−1`.

**The two lemmas the proof needs.** (S) the scale lemma, proved; (NT) the no-tie lemma `[C]`: in the twisted convolution of a pair-free
set, the terms of minimal valuation either are unique or are separated by the twist strictly before the horizon, so that
`v_π(e_r(G)) < ∞`. When `G` has an antipodal pair the tie is exact and is never separated, which is the fold identity
`e_r = e_r(G') − x² e_(r−2)(G')`; (NT) says pair-freeness is the only way a tie survives to the horizon.

**What the general carry calculus has that the arc does not.** Writing `e_r(G) = Σ_m c_r(m) ζ^m`, a multiplicity `c_r(m) ≥ 2`
(two `r`-subsets with the same exponent sum) is an integer carry of weight `M`; the arc hides these in its product formula, which is why
its depth stays below `M`, while the corpus has pair-free records divisible by 4, depth `≥ 2M`, for non-arcs. So the formula to
invent has two kinds of carries, cyclotomic carries at weights `2^(j−1)` from the exponent arithmetic and integer carries at weight `M`
from coincident subset sums, and the statement to prove is that their total is finite exactly when no exponent coincidence is antipodal.
The right coordinates are the sheet polynomials of §3.2.12: the 2-adic digits of `Ψ_r(z) mod (z^M + 1)` reduced mod 2 are polynomials
in `F_2[z]`, `z^M + 1 ≡ (1+z)^M`, and `v_π(e_r(G)) = min_k [kM + v_(1+z)(digit_k)]` as long as the minimiser's digit is not divisible by
`(1+z)^M`; a digit divisible by `(1+z)^M` is a carry into the next 2-adic digit. The pair-free arc is the case where no digit beyond the
first is ever needed.

**Status.** Arc theorem `[P]` (it is the cyclotomic factorisation of the Gaussian binomial, read at `q = ζ`); scale lemma `[P]`;
the no-tie lemma `[C]` is the one technique to invent, and it is a statement about one rung at a time, so it is the kind of statement
the fold/unfold induction can carry. The prize is not proved.

### 3.2.14 The fibre form: the condition becomes a symmetry, and the only forbidden locus is the diagonal `[P]` identities, `[C]` target

**The move.** A pair-free set is a condition on a subset of `μ_N`; conditions breed families. Replace it by a symmetry. Fix the base
`S = G² ⊂ μ_M`, `|S| = g`, with square roots `y_i` fixed once. The pair-free sets with base `S` are exactly the `2^g` points
`εy = (ε_1 y_1, …, ε_g y_g)`, `ε ∈ {±1}^g`, of the fibre of the fold `μ_N → μ_M` over `S`, and every subset `S ⊂ μ_M` has such a fibre.
So `(K1)` is a statement about all subsets of `μ_M` with no condition at all: the record `e_r` has no zero on any fibre. Equivalently,
in the Kummer algebra `A_S = Z[ζ_M][y_1, …, y_g]/(y_i² − s_i)`, whose points are the fibre, the element `e_r(y)` is never a zero
divisor.

**The identities on a fibre `[P]`.** With `|y_T| = 1` and `y_T² = s_T`,

    Σ_ε e_r(εy) · conj(e_r'(εy)) = 2^g · C(g, r) · δ_(r r')          (records are orthogonal on the fibre, mean square C(g, r))
    Σ_ε e_r(εy) · e_r'(εy)       = 2^g · e_r(S) · δ_(r r')            (the second moment of a record is the record of the base)
    Π_ε E_(εy)(X)                = E_S(−X²)^(2^(g−1))                 (the fibre product of the record polynomials)
    σ_(1+M)(e_r(G))              = e_r(ε^∘ y),  ε^∘_i = (−1)^(b_i)    (the Galois element ζ ↦ −ζ is the butterfly sign flip)

The last line says half of the fibre symmetry is arithmetic: the Galois group of `Q(ζ_N)/Q(ζ_M)` flips the signs of the odd-exponent
elements, and a zero of a record on a fibre comes with its flipped partner. The other sign flips are not Galois; they are the symmetry
the fibre form adds.

**The invariant.** The fibre norm

    R_r(S) = Π_(ε ∈ {±1}^g) e_r(ε_1 √s_1, …, ε_g √s_g) = det_(A_S)(multiplication by e_r(y)) ∈ Z[s_1, …, s_g]

is a symmetric polynomial with integer coefficients, one for each `(g, r)`, and `(K1)` for all `K` at once reads: `R_r` has no zero at a
point of `μ_(2^∞)^g` with distinct coordinates. For `r = 1` it is the norm of a sum of square roots, `R_1 = (s_1 − s_2)²` at `g = 2`
and the square of Heron's form `s_1² + s_2² + s_3² − 2s_1 s_2 − 2s_2 s_3 − 2s_3 s_1` at `g = 3`; its zeros at roots of unity are the
vanishing signed sums of square roots, which by Lam–Leung are the doubled multisets, so `R_1 ≠ 0` on sets is the proved layer `e_1`.
Complement symmetry: `R_(g−r)(S) = e_g(S)^(2^g) R_r(S^(−1))`.

**Why this is the right place.** The zero set of `R_r` in the torus is the image of `{e_r = 0}` under coordinatewise squaring; by
Laurent's theorem its torsion points lie on finitely many torsion cosets; `(K1)` says that the cosets carrying 2-power torsion all lie in
the diagonals `s_i = s_j`. There is nothing to classify: the diagonal is the only allowed locus, the sets with antipodal pairs are
exactly its 2-power torsion points, and every other torsion coset of `{R_r = 0}` must be 2-power-torsion-free (as the `μ_3` cosets of
`{e_1 = e_2 = 0}` are). The technique to invent is a formula for `R_r(S)`, or for its `π`-adic valuation, as a function of the base
alone, in the way Heron's form is a formula for `R_1` at `g = 3`: a cofactor `w_r ∈ A_S` with `e_r(y) w_r ∈ Z[ζ_M] ∖ 0`. The arc theorem
of §3.2.13 computes the valuation of one factor of `R_r` when the base is an arc of `μ_M` lifted to an arc; the fibre form asks for the
product over all lifts, which is a symmetric function of the base and so has no lifts to classify. The prize is not proved.

### 3.2.15 The fibre as a group of hyperbolic angles, the twisted cube, and the cofactor at `r = 2` `[P]`

**The hyperbolic form `[P]`.** Write `C(X) = E_S(−X²) = ∏ (1 − s_i X²)` for the base and, for a fibre point `εy`,
`Θ_ε(X) = Σ_i ε_i artanh(y_i X)`, an odd power series whose coefficients are the odd power sums
`q_j(ε) = Σ_i ε_i s_i^j y_i = p_(2j+1)(εy)`, `Θ_ε = Σ_j q_j X^(2j+1)/(2j+1)`. Then

    E_(εy)(X) = √C(X) · exp Θ_ε(X),      A = √C cosh Θ_ε,      X B = √C sinh Θ_ε,      A² − X² B² = C.

The Pell identity of the records is `cosh² − sinh² = 1`; the fibre is the set of `2^g` hyperbolic angles `Θ_ε`, and it is closed under
addition on agreeing coordinates: `exp(Θ_ε + Θ_ε') = E(εy|agree)(X)/E(εy|agree)(−X)`, `Θ_(−ε) = −Θ_ε`. The even power sums of a
fibre point are base quantities, `p_(2k)(εy) = p_k(S)`; the odd ones are the fibre coordinates `q_j`. By Newton, `e_r(εy)` is a fixed
polynomial in `q_0, …, q_(⌊(r−1)/2⌋)` with coefficients in the base: `e_1 = q_0`, `2 e_2 = q_0² − P_1`,
`6 e_3 = q_0³ − 3 q_0 P_1 + 2 q_1`, `24 e_4 = q_0⁴ − 6 q_0² P_1 + 3 P_1² + 8 q_0 q_1 − 6 P_2` with `P_k = p_k(S)`, and the recursion
`(r+1) e_(r+1) = Σ_k q_k e_(r−2k) − Σ_k P_(k+1) e_(r−2k−1)`. So `(K1)` says: on the fibre, the odd power sums never satisfy any of
these base-coefficient relations. Fibre averages: `2^(−g) Σ_ε exp Θ_ε = 1/√C` (so the average of `E_(εy)` is `1`) and
`2^(−g) Σ_ε exp 2Θ_ε = E_S(X²)/E_S(−X²)` (so the average of `E_(εy)²` is `E_S(X²)`, the second-moment identity of §3.2.14).

**The cofactor at `r = 2` `[P]`.** `2 e_2(εy) = q_0(ε)² − e_1(S)`, hence

    R_2(S) = 2^(−2^g) · Q_S(e_1(S))²,      Q_S(T) = ∏_(ε mod ±) (T − (Σ_i ε_i √s_i)²),

where `Q_S(T²) = ∏_ε (T − Σ ε_i √s_i)` is the Swinnerton-Dyer polynomial of the base, the norm form of a sum of square roots. So a record
`e_2` vanishes on the fibre iff the base record `e_1(S)` is the square of a signed sum of square roots of `S`, the Pythagorean condition
`(Σ ε_i y_i)² = Σ y_i²`. Check at `g = 2`: `Q_S(s_1 + s_2) = −4 s_1 s_2`, `R_2 = s_1² s_2²`. The layer `e_2` of the corpus is the
statement that a signed sum of distinct 2-power roots of unity never squares to the sum of their squares.

**The norm forms of the base `[P]` for `g ≤ 4`.** With `e_k = e_k(S)`: `R_1 = e_1² − 4e_2` at `g = 2`; `R_1 = (e_1² − 4e_2)²` at
`g = 3` (Heron); `R_1 = (e_1² − 4e_2)² − 64 e_4` at `g = 4` (checked at `S = (1,1,1,1)`, `(1,1,4,4)`, `(1,4,9,16)`, all zero as they
must be). The last is a difference of two squares over the half-fibre ring `Z[ζ_M][√e_4]`, `e_4 = (y_1 y_2 y_3 y_4)²`: the fibre norms
factor along the subgroup lattice of the sign group, each factor a norm from a smaller Kummer extension. That is the structure the
cofactor formula for general `r` has to follow.

**The twisted cube `[P]`.** In the monomial basis `y_U`, `U ⊂ [g]`, multiplication by `e_r(y)` has matrix
`M_r[U,V] = s_(U∖V)` if `|U Δ V| = r`, else `0`: the distance-`r` adjacency operator of the `g`-cube, twisted by the base. Its
eigenvalues are the fibre values `e_r(εy)` and `R_r(S) = det M_r`. At the collapsed base `S = (1, …, 1)` the eigenvalues are the
Krawtchouk values `K_r(k; g)` with multiplicity `C(g, k)`, whose integer zeros are Lloyd's theorem and an open problem in general; the
collapsed base is the deepest point of the diagonal, where every fibre point is a multiset of `±1`. `(K1)` is the statement that the
twist by a base of distinct 2-power roots of unity moves every Krawtchouk zero off `0`: the diagonal is where the zeros live, and
distinctness is what resolves them. The prize is not proved.

### 3.2.16 Ratio rigidity: the exact equivalent of `(K1)`, and the mirror theorem `[P]`

**The one-step form `[P]`.** For any `G'` and `x`, `e_r(G' ∪ {x}) = e_r(G') + x e_(r−1)(G')`. So a pair-free `G = G' ∪ {x}` has
`e_r(G) = 0` iff `x = −e_r(G')/e_(r−1)(G')`. Hence, by induction on `g`,

    (K1)  ⟺  (RR) for every pair-free G' and every r: if e_r(G')/e_(r−1)(G') is a root of unity, it lies in ±G'.

(If the ratio is `ω ∈ μ_N ∖ ±G'`, then `G' ∪ {−ω}` is pair-free with a vanishing record; if `ω ∈ ±G'`, adding `−ω` repeats a point or
creates a pair.) By Kronecker, "the ratio is a root of unity" is the same as "the two consecutive records have the same absolute value
at every embedding", a statement with no roots of unity in it. `(RR)` has no families: it asks where, on a pair-free set, two
consecutive records can have equal size at all places.

**The mirror theorem `[P]`.** Let `G` be mirror-symmetric, `G = c/G` for some `c ∈ μ_N`. Then `∏_(x∈G)(1 + (c/x)X) = E_G(X)` gives
the palindromic law `e_r(G) = c^r e_(g−r)(G)/e_g(G)` for all `r`. If moreover `G` is pair-free of odd size `g = 2r − 1`, the mirror has
exactly one fixed point `x_f ∈ G` (the two square roots of `c` are antipodal), `e_g = c^(r−1) x_f`, and

    e_r(G) / e_(r−1)(G) = c / x_f = x_f  ∈ G.

So the middle ratio of an odd mirror-symmetric pair-free set is a root of unity, namely the fixed point of the mirror, and the unique
point whose addition kills the record is its antipode `−x_f`. This is the whole content of the mirror ties of the structured theorem
in one line, and it is exactly the case `(RR)` allows. For an arc `A_n` the ratio `ζ^(r−1)[n−r+1]_ζ/[r]_ζ` is a root of unity iff
`n − r + 1 ≡ ±r (mod N)`, precisely iff `n + 1 = 2r`, the mirror case; no other arc ratio is torsion.

**The closing statement `[C]`.** Strong ratio rigidity: for pair-free `G ⊂ μ_(2^K)`, `e_r(G)/e_(r−1)(G)` is a root of unity only when
`G` is mirror-symmetric of size `2r − 1`, and then it is the fixed point. This is `(K1)` plus a converse, a rigidity theorem of
Kronecker type one level up: a torsion ratio of consecutive records forces a symmetry of the set, as unit-modulus conjugates force
torsion. It is the statement a closing proof of `(K1)` would prove, and the first thing to test, since a single non-mirror torsion
ratio at `N = 16` or `32` would show that the mechanism is not symmetry alone. The prize is not proved.

### 3.2.17 Two measurements: the no-tie lemma is false, and torsion ratios live only at complementary positions `[M]` + `[P]`

**(NT) of §3.2.13 is retracted `[X]`.** Exhaustive at `N = 16` (6 560 sets) and `N = 32` (all 43 046 720 pair-free sets, every `r`),
sampled at `N = 64` (133 537 sets plus 59 665 arc unions), exact arithmetic (experiment agent, scratch `nt_notie/`): the twisted
convolution identity holds everywhere and `e_r ≠ 0` everywhere, but the minimal-valuation terms of the convolution cancel exactly in
128 (`N=16`), 156 160 (`N=32`) and 151 (`N=64`) cases, and in a quarter of all tied cases the excess exceeds the twist separation; when
the tie cancels, finiteness comes from the untied terms. So the mechanism of `(K1)` is not dominance of a term in any rung-indexed
expansion; the valuation of a record is a global quantity. Smallest instance: `B = {3, 4, 6, 15} ⊂ Z/16`, `r = 2`, two tied terms
`ζ² , −ζ²` cancel, the untied term has valuation 6. Maximal depth `v_π(e_r(G))`: `8 = M` at `N = 16` (`g = 6`), `30 < 2M` at `N = 32`
(`g = 10`), `64 = 2M` at `N = 64` (`g = 30`, `r = 15`, `B = {15, …, 45} ∖ {30}`, the 31-arc without its midpoint, a fixed-point-free
mirror-symmetric set), so records of pair-free sets are divisible by 4 from `N = 64` on; depth `≥ M` always comes with two `r`-subsets
of equal integer exponent sum, but pigeonhole forces that in almost every case, so it is not a criterion.

**Ratio rigidity, measured `[M]`.** Exhaustive at `N = 16, 32`, sampled at `64` (scratch `rr/`): every torsion ratio
`e_r(G)/e_(r−1)(G) ∈ μ_N` on a pair-free set has (i) `g = 2r − 1`, a middle ratio, never otherwise, at even `g` none at all; (ii) the
root of unity in `G`, never in `−G`, never outside; (iii) the set mirror-symmetric with the ratio its fixed point, except for exactly four
affine orbits at `N = 32`, `g = 9`, `r = 5` (`2048` sets): `G = C ∪ {ω}` with `C` one of the two charge cores of size 8
(`{0,1,2,3,4,6,8,13}`, `{0,2,3,5,10,11,14,17}`) and `ω² = e_5(C)/e_3(C)` their pinned ratio. Counts at `N = 32` by `g = 3, 5, …, 15`:
`448, 2688, 8960, 19968, 21504, 14336, 4096`, of which non-mirror only the `2048` at `g = 9`.

**The law behind (i) `[P]` for the position, `[C]` for the exclusion.** Complex conjugation is inversion, `e_r(G^(−1)) = conj(e_r(G))`,
and `e_(g−r)(G) = e_g(G) · conj(e_r(G))`. Hence `e_r/e_(g−r) = (e_r/conj(e_r))/e_g` is a root of unity iff the record `e_r` lies on one
of the `2N` rational lines `R · μ_(2N)` through the origin. A torsion ratio between consecutive records at `g = 2r − 1` is this
statement for the middle record; a torsion ratio at any other pair of positions `(r, r')` would be equality of `|e_r|` and `|e_r'|` at
every place, archimedean and finite, which never occurs in the data. So the step `g → g + 1` of `(K1)` is exactly: **the middle record
of an odd pair-free set lies on a rational line only if the line's root of unity is a point of the set**, and the two ways it happens are
the two mechanisms of the structured theorem, a mirror (the fixed point, §3.2.16) and a charge core (the pinned ratio). Torsion ratios
at non-complementary positions would give two vanishing records at once in `G ∪ {−ω}`, the two-record situation of §3.2.11.

**Status.** `(K1)` is confirmed exhaustively to `N = 32` by both measurements; the rung-indexed route is closed; the closing statement
is the rational-line law for the middle record, whose two known sources are symmetries. The prize is not proved.

### 3.2.18 The two exact targets: the complementarity law and the middle record as a cosine sum `[P]` reductions, `[C]` targets

**Complement symmetry `[P]`.** `e_(g−r)(G) = e_g(G) · e_r(G^(−1)) = e_g · conj(e_r)` at the identity embedding, and the same at every
embedding. So complementary records always have equal size at every place, archimedean and finite, and a zero record always comes
with its complement: a zero of a set of size `g'` at `r ≠ g'/2` is two zeros.

**The reduction `[P]`.** Write `(CL)` for the complementarity law: *two consecutive records of a pair-free set have equal size at every
place only if they are complementary, `r − 1 = g − r`*; and `(RR_mid)` for: *if the middle record of an odd pair-free set lies on a
rational line, the ratio `e_r/e_(r−1)` is a point of the set*. Then

    (K1)  ⟺  (CL) + (RR_mid).

Proof. A zero of a pair-free `G'` at `r ≠ g'/2`: remove any point `x`; the ratio `e_r/e_(r−1)` of `G' ∖ x` is the root of unity `−x`,
at positions that are not complementary since `g' ≠ 2r`; `(CL)` forbids it (a torsion ratio is a unit with all conjugates of modulus one,
so equality of sizes at every place). A zero at `r = g'/2`: remove any `x`; `G' ∖ x` is odd with a torsion middle ratio `−x`;
`(RR_mid)` puts `−x` in `G' ∖ x`, so `G'` has the pair `{x, −x}`. Conversely `(K1)` gives both by the one-step identity. `(CL)` is
measured with no exception and no near miss at `N ≤ 32` exhaustively (§3.2.17: torsion consecutive ratios occur only at `g = 2r − 1`);
`(RR_mid)` holds there with the two sources mirror and charge core.

**The middle record of an even set is a cosine sum `[P]`.** Let `|G| = 2r`, `x_i = e^(iθ_i)`, and for a balanced bipartition
`T ⊔ T^c` of `G` let `D(T) = Σ_T θ − Σ_(T^c) θ` be its angular dipole, a rotation-invariant quantity. Then

    e_r(G) = e_g^(1/2) · Σ_({T, T^c}) 2 cos(D(T)/2),        e_g^(1/2) = e^(i Σ θ_i / 2),

so the middle record is a root of unity times a totally real algebraic integer of `Q(ζ_(2N))^+`, the sum over the `C(2r, r)/2`
bipartitions of the cosine of half the dipole. The dipoles are lattice angles, `D(T)/2 ∈ (π/N) Z`, and the numbers `2 cos(πκ/N)`,
`0 ≤ κ < M`, are a `Z`-basis of `Z[ζ_(2N)]^+` (they are the Chebyshev polynomials of `2cos(π/N)`), while `cos(π(κ+N)/N) = −cos(πκ/N)`
and `cos(π/2) = 0`. Hence the real Lam–Leung law: *the middle record of an even set vanishes iff the dipole distribution of its balanced
bipartitions is balanced class by class*, `#{T : D(T)/2 ≡ ±κ (2N)} = #{T : D(T)/2 ≡ ±κ + N (2N)}` for every `κ < M`. This is the
sheet-balance form of §3.2.11 in the coordinates where complement symmetry is built in: every term is already paired with its
complement, and the only relations among the terms are the sign flips `cos(θ + π) = −cos θ`. The pair mechanism in these coordinates:
a pair `{x, −x} ⊂ G` matches each bipartition with the one obtained by swapping the pair, which changes the dipole by `±2π`, hence
the sign of the cosine; the matching is fixed-point-free, so the sum vanishes. `(K1_even-mid)` says that no other involution of the
bipartitions of a pair-free set shifts every dipole by an odd multiple of `π`.

**What the closing proof now has to be.** Two rigidity statements about sizes of records at all places, `(CL)` and `(RR_mid)`, or one
statement about the dipole distribution of balanced bipartitions. Neither is a congruence, neither is a dominance, and neither is
indexed by a rung. The prize is not proved.

### 3.2.19 The two-point law: an involution of the line, the circle lemma, and phases as ideals `[P]`

**Two-point extensions `[P]`.** For any `G''` with `e_(r−2)(G'') ≠ 0` put `α = e_(r−1)(G'')/e_(r−2)(G'')`, `β = e_r(G'')/e_(r−2)(G'')`. Then

    e_r(G'' ∪ {x, y}) = 0   ⟺   xy + α(x + y) + β = 0   ⟺   (x + α)(y + α) = α² − β   ⟺   y = μ(x) := −(αx + β)/(x + α).

`μ` is a Möbius map of trace zero, hence an involution of the projective line; its fixed points are `−α ± √(α² − β)`; its antipodal
solutions `y = −x` are `x² = β`, the pinned ratio of the charge mechanism. The zeros of a record are therefore described, two points
at a time, by one involution of `P¹` attached to three consecutive records of the rest, and a zero set `G` at position `r` is a set every
two of whose points are exchanged by the involution of the other `g − 2`.

**The circle lemma `[P]`.** For `x` on the unit circle, `μ(x)` is on the unit circle iff `|αx + β| = |x + α|`, that is

    |e_r|² − |e_(r−2)|² + 2 Re(H_r x) = 0,        H_r(G'') := e_(r−1) conj(e_r) − conj(e_(r−1)) e_(r−2),

a line in the `x`-plane. Hence: if `H_r(G'') ≠ 0`, at most two points of the unit circle are sent to the unit circle, forming at most
one unordered pair `{x, μ(x)}`; if `H_r = 0` then `|e_r| = |e_(r−2)|` follows and `μ` preserves the circle, so every `x` on it has
`μ(x)` on it. At the even middle, `|G''| = 2r − 2`, complement symmetry gives `e_(r−2) = e_(g'') conj(e_r)` and
`e_(r−1) = e_(g'') conj(e_(r−1))`, so `H_r = 0` identically: the middle zeros of even sets come in one-parameter circle families, and
torsion is a question of which points of `μ_N` the involution keeps in `μ_N` (a Möbius map not in the dihedral group `x ↦ ηx^(±1)` keeps
only finitely many). Off the middle, `H_r ≠ 0` generically and a two-point zero extension on the circle is unique if it exists at all:
this is why `(CL)` shows no near miss in the data while `(RR_mid)` has whole families (mirror: `μ(x) = c/x` keeps all of `μ_N`).

**Phases are ideals `[P]`.** For `0 ≠ z ∈ Z[ζ_N]`, `z/conj(z)` has modulus one at every archimedean place, so by Kronecker it is a root
of unity iff it is an algebraic integer, iff `(z) = (conj z)` as ideals, iff `v_𝔭(z) = v_(conj 𝔭)(z)` for every prime `𝔭`. The prime
above 2 is conjugation-stable; a prime `𝔩_a = (ℓ, ζ − a)`, `ℓ ≡ 1 (N)`, has conjugate `𝔩_(a^(−1))`, and `e_r(G) mod 𝔩_a` is the
record of the reduced set `{a^(b_i)} ⊂ F_ℓ`. Since `e_(g−r)(G) = e_g conj(e_r(G))`, the ideal `(e_r(G))` is conjugation-stable iff
`e_r` and `e_(g−r)` have equal valuation at every finite prime. So every "rational line" statement of §3.2.17–18 is an exact statement
about valuations of records at finite primes, and the base conjecture reads: **(i) off the middle, two consecutive records of a pair-free
set never generate the same ideal while having equal archimedean sizes; (ii) at the odd middle, if `e_r` and `e_(r−1) = e_(g−r)`
generate the same ideal, the resulting root of unity `e_r/e_(r−1)` is a point of the set.** At an inert prime `ℓ ≡ −1 (N)`, where
Frobenius is complex conjugation and the residue field is `F_(ℓ²)`, the hypothesis of (ii) says the residue of the middle record lies in
the subgroup `μ_((ℓ−1)N)` of index `(ℓ+1)/N`, a power-residue condition; the mirror sets satisfy it identically because
`e_r = x_f e_g conj(e_r)` there.

**Status.** Three exact structures, no proof: the involution describes all zeros two points at a time; off the middle the circle lemma
makes a zero extension rigid; and the obstruction in every case is the equality of valuations of two records at all finite primes. The
prize is not proved.

### 3.2.20 Corrections and three exact forms: angle doubling on the dipole distribution, the Hankel inversion, the rotation sum `[P]`

**Correction to §3.2.18 `[X]`.** The sentence "the matching is fixed-point-free, so the sum vanishes" is wrong for `r ≥ 2`. The swap
involution of a pair `{x, −x} ⊂ G` is fixed-point-free only on the bipartitions that separate the pair; those cancel, and what remains
is the fold identity `e_r(G) = e_r(G') − x² e_(r−2)(G')`, `G' = G ∖ {x, −x}`, which vanishes only under the further pinned-ratio
condition `e_r(G') = x² e_(r−2)(G')`. Check: `G = {x, −x, y, z}` has `e_2 = yz − x² ≠ 0`. A single pair does not kill a middle
record; a pair plus a pinned ratio does (the charge), and a mirror of odd size plus the antipode of its fixed point does (§3.2.16).

**Angle doubling `[P]`.** For `|G| = 2r` with integer exponents `b_i` and dipoles `d(T) = Σ_T b − Σ_(T^c) b` over the `r`-subsets `T`,
let `n(d) = #{T : d(T) ≡ d (mod 2N)}`, the dipole distribution on `Z/2N`, symmetric and supported on one parity class. Then for every
rung `j = 0, 1, …, K`

    e_r(G^(2^j)) = e_g(G)^(2^(j−1)) · Σ_T ζ_(2N)^(2^j d(T)) = e_g^(2^(j−1)) · n̂(2^j),

the Fourier transform of one fixed combinatorial object at the frequencies `2^j`. At `j = K` the right side is `± C(2r, r)`; at `j = 0`
it is the top record. The fold tower acting on a set is angle doubling acting on its dipole distribution, and the base conjecture at the
even middle says the top character `n̂(1)` is nonzero when `G` is pair-free, equivalently `n` is not `N`-periodic. This is the
sheet-balance form once more, now with the whole tower in one line.

**The Hankel inversion `[P]`.** With `m = −e_(r−1)(G'')/e_(r−2)(G'')` and `Δ_r = e_(r−1)² − e_r e_(r−2)`, the two-point law reads

    e_r(G'' ∪ {x, y}) = 0   ⟺   (x − m)(y − m) = Δ_r / e_(r−2)²,

an inversion centred at the Newton midpoint `m` with radius² the Turán determinant of three consecutive records; equivalently `x, y` are
harmonic conjugates with respect to the two roots `(−e_(r−1) ± √Δ_r)/e_(r−2)` of `e_(r−2) t² + 2 e_(r−1) t + e_r = 0`, the condition
`e_r(G'' ∪ {t, t}) = 0` for a double point. The mirror is the case `m = 0`, impossible for pair-free `G''` since `e_(r−1)(G'') ≠ 0` by
induction, so for pair-free `G''` the inversion is never centred at the origin. At the even middle the inversion preserves the unit circle
and is of hyperbolic type (two fixed points on the circle) iff `|e_(r−1)(G'')| ≤ |e_(r−2)(G'')|`, of elliptic type (a half-turn about an
interior point, no fixed point on the circle) iff the middle record of `G''` dominates its neighbours.

**The rotation sum `[P]`.** For any `G` and `r`, from `e_r = N^(−1) Σ_c ζ^(−rc) E_G(ζ^c)` and `1 + ζ^a = ζ_(2N)^a · 2cos(πa/N)`,

    e_r(G) = (ζ_(2N)^(b(G)) / N) · Σ_(c ∈ Z/N) ζ_N^((g/2 − r) c) · W(c),        W(c) = ∏_(i=1)^g 2 cos(π (b_i + c)/N) ∈ R.

So the records of `G` are the discrete Fourier transform of the real sequence `W` of cosine products over the `N` lattice rotations of
`G`, and the middle record of an even set is the plain sum `Σ_c W(c)`. `W` vanishes exactly at the `g` rotations `c ∈ M − B`, has sign
`(−1)^(#(ζ^c G in the open left half-plane))`, and is band-limited to `g + 1` frequencies: as a trigonometric polynomial of degree `g/2`
it has the maximal number `g` of real zeros, all at lattice points, a pair-free set of them. Real-rootedness alone allows vanishing
coefficients (`sin(rφ)`), whose zero sets are the coset structures; the arithmetic of the lattice zero set is what the base conjecture
is about.

**Status.** The base conjecture now has four equivalent exact forms with no families in them: dipole distribution not `N`-periodic;
no torsion harmonic pair for the Hankel quadratic of a pair-free set off the trivial ones; the rotation sum of cosine products nonzero;
equal ideals of consecutive records only at the mirror and charge configurations. None is proved. The prize is not proved.

### 3.2.21 The Frégier point: every zero of the even middle is a chord through one point `[P]`, and the corpus cross-references

**What the corpus already had.** The circle lemma of §3.2.19 is in the orthocentre note (§252, geometry lane G27, reviewer R14),
where it refuted `(Inv)`, "no record-ratio involution has three incidences off the dihedral cases": a Möbius involution with three
incidences on the unit circle is real, hence the Frégier involution of a point, and three incidences are three concurrent chords, whose
census (Theorem O) contains the altitude family (orthocentres `a + b + c` of lattice triangles, chords `{a, −bc/a}`) and the mirror
family. The one-point and two-point shift recursions are §169 of the round note ("a Littlewood–Offord problem on a conic"). The
endgame shape of every closed layer is one mechanism (round note audit): the pair equations plus duality force a symmetric function of
a half to have unit modulus at every place, Kronecker makes it a root of unity, and pair-freeness computes its coordinate norm above 1;
it fires when a half's record is a unit (`j = 3`, the split `(3,6)`), not when both halves have size `≥ 4`. `(TOE)`, nonvanishing of
all Toeplitz minors of records, is refuted by a parity-imbalance rectangle, but its `Q = 2` cells need `|G| ≥ M − 1`, so the Turán
determinant `Δ_r` of §3.2.20 is unconstrained by that refutation for smaller sets. Archimedean positivity is TERMINAL (vanishing middle
hafnians on real lines). The two-lemma shape (dominant term after one Frobenius layer) is REFUTED, matching §3.2.17.

**The Frégier point `[P]`.** Let `|G''| = 2r − 2` be pair-free, so the involution `μ` of §3.2.19 preserves the unit circle. A projective
involution of a conic is the Frégier involution of a point: its pairs are the chords through one point `P`. Writing the chord through
`x, y` on the unit circle as `z + xy · conj(z) = x + y` and substituting `x + y = −(xy + β)/α` gives, for all `xy` at once,

    P = −β/α = −e_r(G'')/e_(r−1)(G''),

the consistency condition `conj(P) = −1/α` being exactly `β = α/conj(α)`, the circle-preserving condition. So:

* the one-point zero of `e_r` is the point `P` itself (`e_r(G'' ∪ {x}) = 0 ⟺ x = P`);
* the two-point zeros of `e_r` are exactly the chords of the unit circle through `P`;
* the antipodal solution `x² = β` is the diameter through `P` (`P` lies on the ray of `−√β`, since `α/√β` is real);
* the mirror family is `P = ∞` (parallel chords), excluded for pair-free `G''` because `e_(r−1)(G'') ≠ 0`;
* `P` is on the circle iff `|e_(r−1)(G'')| = |e_(r−2)(G'')|` (then `Δ_r = 0`, the map degenerates to the constant `P`), and
  `P ∈ μ_N` is a torsion ratio at non-complementary positions, which `(CL)` forbids.

For a fixed-point-free mirror set `G''` the point `P` lies on the diameter through the mirror's fixed directions `±x_f` (because
`e_k ∈ x_f^k R` for every `k`), and the diameter gives the mirror zero `G'' ∪ {x_f, −x_f}`; the mirror pairs `{x, c/x}` themselves are
not zeros.

**The chord form of the base conjecture `[P]` equivalence.** `(K1)` at the even middle, size `2r`, is the statement

    for pair-free G'' of size 2r − 2, the point P(G'') = −e_r(G'')/e_(r−1)(G'') lies on no chord of the N-gon
    whose two endpoints both avoid ±G'' and are not antipodal with x² = β.

A lattice chord `{ζ^a, ζ^b}` with `a + b ≡ s` is one of the parallel family perpendicular to `ζ_(2N)^s`, so `P` is on it iff its
projection on that direction is a lattice cosine: `Re(P ζ_(2N)^(−s)) = cos(π(a − b)/N)`. Clearing denominators, with `k = a − b`:

    e_r conj(e_(r−1)) ζ_(2N)^(−s) + conj(e_r) e_(r−1) ζ_(2N)^(s) + e_(r−1) conj(e_(r−1)) (ζ_(2N)^k + ζ_(2N)^(−k)) = 0,

a vanishing sum of `2 C(g'', r) C(g'', r−1) + 2 C(g'', r−1)²` roots of unity of order `2N`, to which Lam–Leung applies: the terms
`ζ^(b(T) − b(T'))ζ_(2N)^(∓s)` and `ζ^(b(T') − b(T''))ζ_(2N)^(±k)` must match into antipodal pairs. This is the base conjecture written
on `G''` alone, with two integer parameters `s, k` in place of the two added points. The structured solutions are: `k ≡ M` with the
chord a diameter (the charge), and chords with an endpoint in `±G''`. Poonen–Rubinstein's classification of concurrent diagonals of
the regular `N`-gon (via Conway–Jones on vanishing sums of roots of unity) is the classification of points on *several* lattice chords;
the base conjecture needs the finer statement that the specific points `P(G'')` are on *none*. The prize is not proved.

### 3.2.22 The Frégier sequence, the Blaschke step, the mirror reduction to cosine coordinates, and a uniform theorem at size 6 `[P]`

**The Frégier sequence `[P]`.** For a set `A` of size `n` put `P_k(A) = −e_k(A)/e_(k−1)(A)`, `k = 1, …, n`. Then
`e_k(A) = (−1)^k P_1 P_2 ⋯ P_k`, complement symmetry reads `P_(n+1−k) = 1/conj(P_k)` (the sequence is symmetric under inversion in
the unit circle; for odd `n` the middle point lies on the circle), and adding a point `z` updates every level by one rule,

    P_k(A ∪ {z}) = P_(k−1)(A) · (P_k(A) − z) / (P_(k−1)(A) − z).

`(K1)` says that for pair-free sets no `P_k` is ever `0` or `∞`: the point added never coincides with a current Frégier point
(`P_k(A ∪ z) = 0 ⟺ z = P_k(A)`, `= ∞ ⟺ z = P_(k−1)(A)`).

**The Blaschke step `[P]`.** For even `A` with central pair `Q = P_(n/2+1)(A)`, `P_(n/2)(A) = 1/conj(Q)`, the new middle point of
`A ∪ {w}` is

    P_mid(A ∪ {w}) = (Q − w)/(1 − conj(Q) w) = −B_Q(w),

minus the Blaschke factor with zero at `Q`, a hyperbolic isometry of the disc; and by the chord equation `z + wy conj(z) = w + y` the
second endpoint of the chord through `Q` and `w` is exactly `−B_Q(w)`. So the Frégier involution of §3.2.21 on the circle is
`w ↦ −B_Q(w)`, its fixed points are `w² = β` (the charge), and `(K1)` at the even middle says: for `w ∈ μ_N ∖ ±A`, `−B_Q(w) ∈ μ_N` only
when `−B_Q(w) = −w` or `−B_Q(w) ∈ ±A`.

**Cosine coordinates for mirror-symmetric sets `[P]`.** Let `G = c/G`, `c = e^(iφ_c)`, `|G| = 2r`, pair-free, hence fixed-point-free
with `r` mirror pairs `{x_i, c/x_i}`. Put `γ_i = cos(θ_i − φ_c/2) ∈ R`, a lattice cosine (`θ_i − φ_c/2 ∈ (π/N)Z`). Then
`(1 + x_i X)(1 + cX/x_i) = 1 + 2c^(1/2) γ_i X + cX²`, and with `Y = c^(1/2)X + c^(−1/2)X^(−1)`,

    E_G(X) = (c^(1/2) X)^r ∏_i (Y + 2γ_i),      e_r(G) = c^(r/2) · ⟨∏_i (2cos ψ + 2γ_i)⟩_ψ = c^(r/2) Σ_(j even) 2^(r−j) C(j, j/2) e_(r−j)(γ),

the mean over the circle of a product of `r` shifted cosines: the records of a mirror set are the cosine-moment transform of the
elementary symmetric functions of its cosine coordinates (the real Pell/Chebyshev form of the campaign). In these coordinates
*pair-free* is exactly: `γ_i ∉ {0, ±1}` and `|γ_i|` pairwise distinct (`γ_i = 0` is `x_i = −c/x_i`, `|γ_i| = |γ_j|` is `x_j = −x_i`
or `x_j = −c/x_i`, `γ_i = ±1` is a fixed point). For a general set, pairing its `2r` points arbitrarily gives
`W(φ) = ∏_k (2cos(φ + m_k) + 2γ_k)` with `m_k` the pair midpoints and `γ_k` the cosine of the half-separation; the mirror case is
`m_k` all equal, and then the midpoint sums of balanced sign patterns collapse to `0` and the `C(2r, r)` bipartitions fall into words
with weights `C(j, j/2)`.

**Theorem (mirror sets of size 6) `[P]`, uniform in `N`.** A pair-free mirror-symmetric subset of `μ_(2^K)` of size 6 has
`e_3 ≠ 0`. Proof. `e_3 = 4c^(3/2) (2γ_1γ_2γ_3 + γ_1 + γ_2 + γ_3)`, and with `A = e^(ia_1)`, `B = e^(ia_2)`, `C = e^(ia_3)`
(`γ_i = cos a_i`), `8γ_1γ_2γ_3 + 4(γ_1+γ_2+γ_3) = Σ_(ε ∈ {±1}³) A^(ε_1) B^(ε_2) C^(ε_3) + 2 Σ_(U ∈ {A,B,C}) (U + U^(−1))`, a sum of
20 roots of unity of 2-power order. By Lam–Leung it vanishes only if the multiset is a union of antipodal pairs. The element `A`
has multiplicity at least 2. Its antipode `−A` is not `A^(−1)` (that is `cos a_1 = 0`), not `B^(±1)` or `C^(±1)` (that is
`|γ_1| = |γ_2|` or `|γ_1| = |γ_3|`), not `A B^(±1) C^(±1)` (that is `|γ_2| = |γ_3|`), so it can only be `A^(−1) B^(ε_2) C^(ε_3)`,
and two different `(ε_2, ε_3)` would give `B^(±2) = 1`, `C^(±2) = 1` or `(BC^(±1))^(±2) = 1`, each excluded. Hence `−A` has
multiplicity at most 1, the multiset is not balanced, and `e_3 ≠ 0`. ∎ The same computation shows that the only solutions of
`2γ_1γ_2γ_3 + γ_1 + γ_2 + γ_3 = 0` in lattice cosines are the paired ones, which is `(K1)` at size 6 on the mirror class for every `N`.

**What the proof used, and why it does not extend as it stands.** The symmetry collapsed the `C(6,3) = 20` bipartitions into words of
length 3 (weight 1) and length 1 (weight 2); Lam–Leung then compares multiplicities of an element and its antipode, and the weight
imbalance between word lengths is the obstruction. For general `r` the mirror system is
`2^r F_r = Σ_(j even) C(j, j/2) Σ_(|S| = r−j) Σ_(ε) e^(i Σ_S ε a)`, with weights `1, 2, 6, 20, …`, and from `r = 4` on the heaviest
weight can be matched by several lighter words, so the argument needs the coincidence structure of the words. For a set with no
symmetry every bipartition is its own word with weight 1 and no imbalance exists at all; that is the precise sense in which the general
case is harder than every symmetric case, and the reason the Klein configurations (two pairs with one midpoint) are the first
non-mirror structures to appear in the alphabet law of §4. The prize is not proved.

### 3.2.23 Measurement: the circle lemma is sharp and the complementarity law is archimedean `[M]`

Experiment agent, scratch `ci_circle/`, exact arithmetic, `N = 16` and `32` exhaustive (all pair-free sets), `N = 64` sampled
(`10^5`). Three results.

* **`H_r` vanishes only at the even middle.** `H_r = (e_(r−1) e_(g−r) − e_(g−r+1) e_(r−2))/e_g` is `0` in every one of the
  `21 523 360` even-middle cases at `N = 32` and in none of the off-middle cases at any `N`. So off the middle the two-point zero
  extension of a pair-free set is rigid (at most one chord of the circle), and at the middle it is always a Frégier family.
* **Ideal equality without torsion exists, archimedean equality never.** At non-complementary consecutive positions,
  `(e_r) = (e_(r−1))` as ideals happens (`31 808` of about `4·10^8` positions at `N = 32`, mostly unit pairs, some with norm up to
  `4096`, e.g. the arc `{0, …, 8}` at `r = 3`), but in none of them is `|e_r| = |e_(r−1)|`, and the torsion ratio `e_r/e_(r−1) ∈ μ_N`
  never occurs off the complementary position. Since `|e_r|² − |e_(r−1)|² = e_r conj(e_r) − e_(r−1) conj(e_(r−1))` is an algebraic
  number, equality at one embedding is equality at all; so the content of `(CL)` is archimedean: *two consecutive records of a
  pair-free set never have the same modulus unless they are complementary*. For arcs this is the strict monotonicity of `sin` on
  `(0, π/2)`, since `|e_r/e_(r−1)| = sin(π(n−r+1)/N)/sin(πr/N)`.
* **Torsion pairs at the even middle.** Every torsion pair `(x, μ(x))`, `μ(x) ≠ −x`, of the involution of a pair-free set of size
  `2r − 2` has `x` or `μ(x)` in `G ∪ −G` (all `21 523 360` cases at `N = 32`), which is `(K1)` at size `2r` in the chord form of
  §3.2.21. Pairs per set at `N = 32`: `0` for `96%` of sets, at most `6` against `N − 2` for a dihedral involution: the Frégier
  involution of a pair-free set is far from dihedral.

So the two targets of §3.2.18 now read: `(CL)` is the archimedean statement `|e_r| ≠ |e_(r−1)|` off the complementary position, with
the ideal half known to fail on its own; `(RR_mid)` is the chord statement above. The prize is not proved.

### 3.2.24 Two routes closed by measurement, and the base conjecture in Frégier form `[M]` + `[P]`

**Closed `[M]`.** (i) Fibre norms (scratch `fn_fibre/`): for `g ≤ 5` and every `1 ≤ r < g`, `R_r(S) = F_r(S)²` with `F_r` a single
irreducible polynomial over `Z` of degree `2^(g−2)` in each `s_i`, no discriminant factors for `g ≥ 3`; `F_1` is the Cayley–Menger
form at `g = 3` and an iterated resultant of Heron forms at `g = 4, 5`; the complement law is `R_(g−r)(S) = (∏s)^(2^(g−1)) R_r(1/S)`.
At `M = 8, 16` (all subsets) and `M = 32` (sampled) no fibre norm vanishes, `v(R_r(S)) ≥ 2^(g−1) κ(g,r)` with
`κ = min{k : C(g−k, r−k) odd}` attained for every `g < M`, and the valuation vector is determined by nothing short of the affine
orbit (not by size, pair count, gap multiset, 2-adic distances or tree shape). So the cofactor route of §3.2.14 is closed: there is
no product formula for the fibre norm, and `(K1)` cannot be read factor by factor. (ii) Coordinate norms (scratch `cn_arch/`):
`|e_r|² = |e_(r−1)|²` as algebraic numbers happens only at the complementary position (`0` exceptions at `N = 16, 32`, exhaustive),
but the coordinate norm `Q_k = (1/M) Σ_σ |e_k|_σ²` ties off the complementary position in `2 293 504` set-positions at `N = 32` and
`k ↦ Q_k` is not unimodal for `20–40%` of sets from `g = 10` on; `E[Q_k] = C(g, k)` exactly over the sign fibre. So `(CL)` is exact
and archimedean but does not follow from any mean-square counting.

**The base conjecture in Frégier form `[P]`.** With `P_k = −e_k/e_(k−1)` and `P_(g+1−k) = 1/conj(P_k)`,
`e_k e_(g−k)/(e_(k−1) e_(g−k+1)) = P_k conj(P_k) = |P_k|²`, so

    (CL)  ⟺  no Frégier point of a pair-free set lies on the unit circle, except the forced middle point of an odd set;
    (RR_mid)  ⟺  the middle Frégier point of an odd pair-free set is an algebraic integer only when it is the antipode of a point of the set.

For `(CL)`, adding `z` gives `|P_k(A ∪ z)| = |P_(k−1)(A)| · |P_k(A) − z| / |P_(k−1)(A) − z|`, so `|P_k(A ∪ z)| = 1` iff `z` lies on
the Apollonius circle of `(P_k(A), P_(k−1)(A))` with ratio `1/|P_(k−1)(A)|`; that circle is the unit circle exactly when the two points
are inverse in it, the central pair of an even `A` (the Blaschke step), and otherwise meets the unit circle in at most two points.
So off the centre at most two points of the circle can put a Frégier point on the circle, and `(CL)` says they are never lattice points
outside `±A`; all such intersection points lie in `Q(ζ_N)` with every conjugate of modulus one, so each is a root of unity iff it is an
algebraic integer. For `(RR_mid)`, `P_mid conj(P_mid) = 1` and conjugation preserves `π`, so `v_π(P_mid) = 0` always: **the prime
above 2 never decides the middle statement**; integrality of `P_mid` can fail only at odd primes `𝔩 ≠ conj(𝔩)`, i.e. `(RR_mid)`
says that for a non-symmetric odd pair-free set the finite-field zero set of the middle record is conjugation-asymmetric at some
odd prime. Equivalently: writing `e_r(A') = η ρ` whenever the middle record is real up to a phase `η ∈ μ_(2N)`, one has
`P_mid = −η²/e_g`, and the statement is `η²/e_g(A') ∈ A'`. By Lam–Leung, "real up to the phase `η`" means the `r`-subsets of `A'`
can be perfectly matched so that each matched pair has `y_T = −y_(T')` or `y_T y_(T') = η²`: internal antipodes or `η²`-mirror pairs
of subsets. The mirror set realises the second kind with `η² = c^r`, the charge core the first kind plus one point. The prize is not
proved.

### 3.2.25 The primes at the rungs: what each place of `Q(ζ_N)` can and cannot see of the base conjecture `[P]`

**The place above 2 is the tree.** `v_π(x − y) = 2^(v_2(b − b'))` for `x, y ∈ μ_N`: the 2-adic ultrametric on the set *is* the
fold tree, pair-free means no two points at the horizon distance `M`, and the records' depths are the subject of §3.2.13 and §3.2.17.
But `P_mid · conj(P_mid) = 1` and conjugation preserves `π`, so `v_π(P_mid) = 0`: **the 2-adic place is blind to `(RR_mid)`**. The
same holds for every statement of the form "a torsion ratio", because torsion ratios are units.

**An odd prime sits at a rung and is a fold-fibre rotation.** For an odd prime `ℓ`, put `j = v_2(ℓ − 1)` if `ℓ ≡ 1 (4)` and
`j = v_2(ℓ + 1)` composed with the mirror if `ℓ ≡ 3 (4)` (§6¾). The decomposition group is `D_ℓ = ⟨ℓ⟩ = 1 + 2^j Z/N` (times `−1` in the
mirror case), the residue field `F_(ℓ^f)` with `f = 2^(K−j)` contains `μ_N`, and Frobenius `x ↦ x^ℓ = x · ζ^(b(ℓ−1))` rotates each
fold fibre of depth `K − j`, so its orbits on `μ_N` are the fibres of `μ_N → μ_(2^j)`; the tower `F_ℓ ⊂ F_(ℓ²) ⊂ …` adds one rung per
squaring. The primes above `ℓ` are `𝔩_u`, `u ∈ (Z/N)^*/D_ℓ ≅ (Z/2^j)^*`, with `v_(𝔩_u)(e_r(A)) = v_𝔩(e_r(σ_u A))`: the valuations at
the rung-`j` primes are the vanishing orders, at one prime, of the records of the rung-`j` Galois conjugates of the set. Conjugation
acts as `u ↦ −u`; `𝔩_u = conj(𝔩_u)` iff `−1 ∈ D_ℓ` iff `ℓ ≡ −1 (mod N)`. So the **mirror primes `ℓ ≡ −1 (N)` are blind to `(RR_mid)`**
too, and every other odd prime can see it. No odd prime sees the tree: distinct roots of unity are distinct mod `𝔩`.

**What `(RR_mid)` says place by place.** `(e_r(A)) = (e_(r−1)(A))` for odd `A` ⟺ the ideal `(e_r(A))` is ambiguous,
`𝔟 = conj(𝔟)` ⟺ at every rung `j` and every non-mirror prime `ℓ` at that rung the asymmetry `a_ℓ(u) = v_(𝔩_u)(e_r) − v_(𝔩_(−u))(e_r)`
vanishes on `(Z/2^j)^*`. The rung-`j` relative norm `N_j(e_r) = N_(Q(ζ_N)/Q(ζ_(2^j)))(e_r(A)) ∈ Z[ζ_(2^j)]`, the record folded down to
rung `j` multiplicatively, sees the coarse-grained asymmetry `Σ_(u ≡ 1 (2^j)) a_ℓ(u)` at the completely split primes of the rung-`j`
field; at rung 2 it is a Gaussian integer and ambiguity means `N_2(e_r)` is real or imaginary up to powers of `1 + i`. The two middle
records of an odd set always have equal norms (`N(e_r) = ±N(e_(r−1))`), equal archimedean size at every embedding (`(CL)` is the
statement that this never happens elsewhere), and by the product formula equal total finite mass; `(RR_mid)` says the finite mass is
distributed asymmetrically between `𝔩` and `conj(𝔩)` at some non-mirror prime unless the set is a mirror or a charge core plus its
point. So the structured theorem's last statement is: **a non-symmetric odd pair-free set has, at some rung `j ≥ 2`, a prime at which
exactly one of its two middle records vanishes modulo the prime.** Ultrametricity at that prime is the whole content of "vanishes":
the record is a sum of `C(g, r)` units of `F_(ℓ^f)`, and `|e_r|_𝔩 < 1` is a cancellation, the accident of Conjecture B seen at a
single prime; the base conjecture asks for one accident at one prime that its conjugate does not share.

**What is missing, named.** Gauss sums have a rung formula: Stickelberger, in Gross–Koblitz form, gives `v_𝔩(g(χ^a))` as an `ℓ`-adic
digit sum, a carry count, and that formula is never conjugation-symmetric, which is why Gauss-sum ideals are never ambiguous. Records
have no multiplicative structure and no such formula, and that absence is exactly the gap: the experiment of task OP measures which
rung and which prime first witness the asymmetry, and a proof of `(RR_mid)` is a reason that some rung must. The prize is not proved.

### 3.2.26 The witness measured, and the square criterion: the middle statement is a statement about one integer `[M]` + `[P]`

**Measured (task OP, scratch `op_witness/`, exhaustive by affine orbits at `N = 16, 32`).** Every non-torsion odd pair-free set has
an odd prime at which exactly one of its two middle records vanishes; `2` is never a witness and `ℓ ≡ −1 (N)` is never a witness,
both as predicted in §3.2.25 (such `ℓ` do divide the norms, always to an even power). The witness is `≡ 1 (mod N)` in `96%` of sets at
`N = 32`, otherwise at a lower rung (`17, 15, 7, 3, 23 mod 32`), and it is the smallest odd prime of the norm in `99.2%` of sets; the
primes it skips are `≡ −1 (N)` or split primes with symmetric valuations, always squared. The odd part of `|N(e_r)|` is a single prime
power in every orbit at `N = 16` and has on average `1` to `2.2` distinct prime factors at `N = 32`, often a single large prime
(`≈ 2^60` at `g = 15`), so a witness below `N²` exists in only `42%` of sets: the witness is not small, it is *structural*.

**The square criterion `[P]`.** Let `𝔟 = (e_r(A))` for odd pair-free `A`. If `𝔟` is ambiguous, `𝔟 = conj(𝔟)`, then its prime
factorisation pairs every non-self-conjugate prime with its conjugate, and the self-conjugate primes are `π` (norm `2`) and the primes
above `ℓ ≡ −1 (N)` (norm `ℓ²`). Taking norms,

    (e_r(A)) ambiguous   ⟹   |N(e_r(A))| = 2^(v_π(e_r)) · (an odd perfect square).

Since `(RR_mid)` fails at `A` only when `(e_r(A))` is ambiguous (§3.2.19), we get a sufficient condition for the middle statement:
**if the odd part of the integer `N(e_r(A)) = Res(Φ_N, Ψ_r)` is not a perfect square, then the middle Frégier point of `A` is not a
root of unity, and `A` admits no pair-free one-point zero extension at the middle.** The torsion sets (mirrors, charge cores plus
point) necessarily have square odd norms. In the measured data the odd part of the norm is typically a prime to the first power, hence
not a square. The statement to prove therefore becomes: *for a non-symmetric odd pair-free set the odd part of `N(e_r)` is not a
square* (stronger than `(RR_mid)`, to be tested), and its tools are those of one integer: the unit part `N(e_r)/2^(v_π)` modulo 8,
which is a function of finitely many `π`-adic digits of the record (a square is `≡ 1 (8)`, and that is the whole 2-adic square test),
and Jacobi symbols at auxiliary primes. The prize is not proved.

### 3.2.27 The square criterion is sufficient only, and the 2-adic square test is empty `[M]` + `[P]`

**Measured (task SQ, scratch `sq_square/`, exhaustive at `N = 16, 32`).** Torsion ⟹ square odd norm holds in every case. The converse
fails: `157 760` non-torsion sets at `N = 32` (`0.74%`) and `672` at `N = 16` (`23.6%`) have a square odd part of `|N(e_r)|`, by two
mechanisms: a prime of even residue degree (`ℓ ≢ 1 (N)`, every prime above it has norm `ℓ^f` with `f` even), or a split prime hit by
two different degree-one ideals on `e_r` and two others on `e_(r−1)`. So the stronger statement proposed in §3.2.26 is refuted `[X]`,
and the square criterion covers `99.26%` of the non-torsion sets at `N = 32` without being a proof. Jacobi symbols of the odd part at
auxiliary primes behave like a random quadratic character (smallest non-residue prime `3` in half the cases, halving thereafter).

**The 2-adic square test is empty `[P]`.** `N(e_r)/2^(v_π(e_r)) ≡ 1 (mod N)` for every set, torsion or not. This is local class field
theory: the norm group of `Q_2(ζ_(2^K))/Q_2` is `⟨2⟩ × (1 + N Z_2)` and `N(π) = 2`, so the norm of every `π`-unit of `Z[ζ_N]` is
`≡ 1 (mod N)`. In particular the unit part of the norm is always `≡ 1 (8)`, and no `π`-adic digit of a record can decide squareness.
This is the exact 2-adic form of the fact that the place above 2 is blind to the middle statement (§3.2.25).

**Where the middle statement stands.** By Hilbert 90, `P_mid = −e_g^(−1) · e_r/conj(e_r)`, so `(RR_mid)` is precisely: *the phase of
the middle record of a non-symmetric odd pair-free set is not in `(π/2N) Z`*; equivalently `(e_r(A))` is not an ambiguous ideal;
equivalently some non-mirror prime divides `e_r(A)` asymmetrically. For Gauss sums the analogous irrationality of the phase is a theorem
because Stickelberger gives the prime factorisation; for records no factorisation is known, the witnessing prime is structural (often a
single prime of size `2^60` at `N = 32`), and every invariant coarser than the factorisation itself (depth, norm, squareness of the
norm, residues mod 8) has now been shown not to decide it. The structured part of Conjecture A therefore closes modulo two statements
about the records of pair-free sets, `(CL)` archimedean and `(RR_mid)` arithmetic, both exact, both verified exhaustively to `N = 32`,
neither proved. The prize is not proved.

### 3.2.28 Squared balance: multiplicities for every set from the doubling, and the two-line proof at size 4 `[P]`

**The problem with the plain balance.** `e_r(G) = 0` is, by Lam–Leung, a perfect antipodal matching of the `C(2r, r)` subset
products `y_T`, all with weight one; the mirror theorem of §3.2.22 closed because the symmetry collapsed subsets into words of
different weights. The doubling supplies weights for every set: `e_r(G)² = Σ_(T,T') y_T y_(T')`, and the monomial `x^m`,
`m ∈ {0,1,2}^(2r)`, `|m| = 2r`, is reached by `C(|U|, |U|/2)` ordered pairs, `U = {i : m_i = 1}`.

**Theorem (squared balance) `[P]`.** Let `|G| = 2r` and, for disjoint `t`-subsets `T_0, T_2 ⊂ G`, let `R_t(v) = #{(T_0, T_2) :
y_(T_2)/y_(T_0) = v}` (so `R_0(v) = [v = 1]`, `R_1(v)` the quotient multiplicity `#{(j,i) : x_i = v x_j}`, and `R_t(v) = R_t(1/v)`).
Put

    F(v) = Σ_(t=0)^(r) C(2r − 2t, r − t) · R_t(v),      v ∈ μ_N.

Then `e_r(G) = 0  ⟺  F(v) = F(−v) for every v  ⟺  F factors through the fold μ_N → μ_N/±1`. (The weight of `x^m` is
`F(x^m/y_G)` with `|T_0| = |T_2| = t` the zero and two positions of `m`; apply Lam–Leung to `e_r² = Σ_m wt(m) x^m`, all weights
positive, and use `e_r² = 0 ⟺ e_r = 0`.) In words: *a zero of the middle record requires the weighted quotient-representation profile
of disjoint subset pairs to be the same on the two lifts of every base quotient*; the weights fall from `C(2r, r)` at `t = 0` by a
factor about `4` per step.

**The top equation `[P]`.** At `v = ±1`, with `A_t` (resp. `E_t`) the number of ordered disjoint `t`-pairs with antipodal (resp.
equal) products,

    Σ_(t=1)^(r) C(2r − 2t, r − t) · (A_t − E_t) = C(2r, r),

and for pair-free `G` the `t = 1` terms vanish. **Size 4 in two lines:** for pair-free `{a, b, c, d}` the equation reads
`A_2 − E_2 = 6`, so all three bipartitions into pairs are antipodal, `ab = −cd`, `ac = −bd`, `ad = −bc`; multiplying the first two
gives `a² = d²`, a pair or a repeat. Hence `(K1)` at the even middle of size 4, for every `N`, from the top equation alone. At the
quotient points `v = x_a/x_b ≠ 1` the equation is `C(2r−2, r−1) R_1(v) = Σ_(t≥2) C(2r−2t, r−t)(R_t(−v) − R_t(v))`, so every
quotient of two points must be compensated by antipodal relations among larger disjoint subsets; summing over the `2r(2r−1)`
quotients gives a counting contradiction at `r = 2` for sets with no antipodal 2-products, and no contradiction by counting alone
from `r = 3` on, where the compensating terms are more numerous than the quotients.

**What the doubling tower gives and does not.** The identity `e_r(G)² = e_r(S) + 2X`, `S = G²`, `X ≡ P(r) (mod π)` with `P(r)` odd
iff `r` is a power of 2, forces `v_π(e_r(S)) = M` exactly for a zero `G` when `r` is a power of two and `≥ M + 1` otherwise; iterated
down the tower it reproduces only the parity `2 | C(2r, r)` at the bottom and never a contradiction, in agreement with the corpus.
The squared balance is therefore a new exact system with weights, closing size 4 uniformly and giving the necessary condition above
for every size; it is not a proof of `(K1)`. The prize is not proved.

### 3.2.29 Correction: the squared balance is Parseval; and the uniform mechanisms that remain `[X]` + `[D]`

**Correction `[X]`.** At the even middle `e_r = e_g conj(e_r)`, so `e_r² = e_g |e_r|²` and the weighted profile `F` of §3.2.28 is
the coefficient function of `|e_r|² = Σ_k c_k ζ^k`: `c_0 = C(2r,r) − Σ_t C(2r−2t, r−t)(A_t − E_t) = Q_r` (the coordinate norm) and
`c_k = F(ζ^k) − F(−ζ^k)` (experiment agent, exact, every even pair-free set at `N = 16, 32`). The "top equation" is `Q_r = 0 ⟺ e_r = 0`,
the two-line proof at size 4 is the computation `Q_2 > 0`, and nothing in §3.2.28 is a mechanism beyond Parseval. Measured for the
record: `Q_r/C(2r,r)` has minimum `2/70, 4/252, 4/924, 24/3432, 118/12870` at `g = 8, …, 16` (`N = 32`), attained at sets whose
`|e_r|²` is nearly a rational integer; charge zeros have `Σ = C(2r,r)` exactly.

**What a mechanism must be.** By §3.2.18–3.2.19 the base conjecture is `(CL)` + `(RR_mid)`, and both are statements of the form
"an algebraic quantity attached to a pair-free set by its consecutive records (a Frégier point, a Hermitian line, a middle phase) avoids
the lattice except through a symmetry". Every route that classifies by `r`, by rung, or by family is excluded by construction; every
coarse invariant (depth, norm, squareness, residues, coordinate norm, fibre norm, mean square) is measured not to decide it. The
uniform mechanisms that are not killed are these, each with the exact statement it needs:

1. **Induction on size through the Frégier sequence.** The rule `P_k(A ∪ z) = P_(k−1)(A)(P_k(A) − z)/(P_(k−1)(A) − z)` and
   `P_(g+1−k) = 1/conj(P_k)` are uniform in `k` and `g`; the ambiguity defect of every record is a product of central Frégier points,
   `(e_k/conj(e_k)) = (P_(k+1) ⋯ P_(g−k))^(−1)`. Needed: an invariant of pair-free sets, monotone or conserved under adding a point,
   that is incompatible with `|P_k| = 1` off the centre and with `P_mid ∈ μ_N ∖ (−A)`. Not found.
2. **Induction on the conductor through the fibre.** `G = G_0 ⊔ ζ G_1` with `G_0, G_1` pair-free in `μ_M`, and a zero at level `N` is
   the pair of level-`M` equations `Σ_(j even) e_(r−j)(G_0) ζ_M^(j/2) e_j(G_1) = 0 = Σ_(j odd) e_(r−j)(G_0) ζ_M^((j−1)/2) e_j(G_1)`,
   conjugate to each other when `|G_0|, |G_1|` are odd. Needed: a level-`M` theorem about twisted convolutions of two record
   sequences, i.e. `(K1)` for the two-set object `A ⊔ τB` with `τ² ∈ μ_M`, `τ ∉ μ_M`; it is the same statement one level up, so
   the induction closes only with a strengthening that is not yet formulated.
3. **Generalisation to every prime power.** `(K1)_p`: a subset of `μ_(p^k)` containing no coset of `μ_p` has all records nonzero.
   For `k = 1` it is Chebotarëv (the only coset is `μ_p` itself); for `p = 2` it is `(K1)`; arcs satisfy it for every `p` by the
   `q`-Lucas factorisation; Lam–Leung for prime powers has the same shape (minimal vanishing sums are cosets). If it holds for odd `p`
   the mechanism is uniform in `p` and cannot use anything special to signs; if it fails, the proof must use the degree-two Kummer
   algebra. Decided by one experiment (`p = 3, N = 27`: `7^9` coset-free sets, exhaustive; `p = 5, N = 25`: `31^5`).
4. **A Stickelberger-type factorisation of records.** `(RR_mid)` is the non-ambiguity of `(e_r(A))`; Gauss sums have it from an
   explicit factorisation. Needed: any formula or lower bound for `v_𝔩(e_r(A))` at a non-mirror prime that is not symmetric under
   `𝔩 ↦ conj(𝔩)`. No such formula is known for sums without multiplicative structure.
5. **A depth bound by tower induction**, the pattern that proved `v(e_2(A)) ≤ H/2 − 4` in the corpus. Needed: `v_π(e_r(G)) ≤ Λ(N)`
   for all pair-free `G` (measured maxima `M, 2M−2, 2M` at `N = 16, 32, 64`). The doubling identity gives only lower bounds for the
   base from the top, and the corpus records that its minimal terms always tie, so the step is a cancellation; no mechanism.

The prize is not proved.

### 3.2.30 Mechanism 3 set up: the base conjecture at every prime power, what transfers and what disappears `[P]` + `[C]`

**Statement.** `(K1)_p`: a subset `G ⊂ μ_(p^k)` containing no coset of `μ_p` has `e_r(G) ≠ 0` for every `r`. For `k = 1` the only coset is
`μ_p` itself and the statement is Chebotarëv, which at prime order is nothing but Lucas: a proper subset has `g ≤ p − 1`, so no binomial
`C(g, r)` is divisible by `p`, and `e_r ≡ C(g, r) ≢ 0 (mod π)`. For `p = 2` it is `(K1)`. The two hypotheses "no full coset" and "at most
one point per coset" (fold-injective) coincide at `p = 2` and differ for odd `p`; task KP tests both.

**What transfers verbatim (no use of `p = 2`) `[P]`.** Complement symmetry `e_(g−r) = e_g conj(e_r)`; the one-step and two-point laws,
the involution `μ`, the circle lemma, the Frégier point `P = −e_r/e_(r−1)` and the Blaschke step; the Frégier sequence and its inversion
symmetry; the equivalence `(K1)_p ⟺ (CL)_p + (RR_mid)_p` with the same proof; Lam–Leung in its prime-power form (a vanishing sum of
`p^k`-th roots of unity with non-negative coefficients is a sum of rotated `μ_p`-cosets), so a zero record is a partition of the subset
products `{y_T}` into cosets and the subset-sum distribution mod `N` is `N/p`-periodic; the arc theorem with fold weights
`v_π(Φ_(p^j)(ζ)) = φ(p^j)`, `j < k`, giving `v_π(e_r(arc_n)) = Σ_(j<k) φ(p^j) c_j(r, n−r)` with base-`p` carries, maximum
`p^(k−1) − 1 < v_π(p) = (p−1)p^(k−1)`, zero iff a carry reaches the horizon iff `n ≥ N`, and every coset-free arc has `n ≤ (p−1)N/p`;
and the truncation law: `Z[ζ_(p^k)]/π^(p^j) ≅ F_p[t]/(t^(p^j) − 1)` with `ζ ↦ t`, so `e_r(G) mod π^(p^j)` is the image of the
`r`-subset-sum distribution of the exponents mod `p^j` in the group algebra `F_p[Z/p^j]`, for every `p^j ≤ v_π(p)`: the first `p^j`
digits of a record see only the fold tree to depth `j` from the bottom, and `v_π(e_r) ≥ p^j` iff all `r`-subset-sum counts mod `p^j`
are divisible by `p`.

**What disappears for odd `p` `[P]`.** `−1 ∉ μ_N`. Hence: there are no antipodal pairs and no charge zeros (the diameter solution
`y = −x` of the involution leaves `μ_N`); a mirror `G = c/G` has exactly one fixed point `x_f = c^(1/2)` (squaring is a bijection of
`μ_N`), the mirror theorem still gives `e_r/e_(r−1) = x_f ∈ G` at the middle of an odd mirror set, but the one-point zero `−x_f` lies in
`−μ_N`, outside the lattice, so mirrors produce no zeros either; a torsion ratio produces a zero in `μ_N` only if it lies in `−μ_N`, a
root of unity of even order `2p^j`. **The only structured zeros at an odd prime power are the folds**, `G ⊇ x μ_p`, where
`E_G = (1 + x^p X^p) E_(G')` and `e_r(G) = e_r(G') + x^p e_(r−p)(G')` vanishes under the pinned ratio `e_r(G')/e_(r−p)(G') = −x^p`.
So `(K1)_p` for odd `p` has no near-miss families at all, and the Frégier form reads: *the Frégier point of a coset-free even set lies on
no lattice chord whatsoever*, the diameter being the one exception that exists only because `−1 ∈ μ_(2^K)`. Also, for odd `p` the
self-conjugate primes (blind to `(RR_mid)_p`) are all `ℓ` of even order mod `N`, a positive-density set, against the single class
`ℓ ≡ −1 (N)` at `p = 2`.

**Reading.** If `(K1)_p` holds for odd `p` (task KP), the base conjecture is a prime-power Chebotarëv theorem on the coset-free locus
and its proof cannot use signs, the Kummer algebra of degree 2, or antipodes; the diameter/charge and mirror zeros of `p = 2` are then
the artefacts of `−1 ∈ μ_N`, and the right proof treats them as the unique exception forced by the group, not as mechanisms. If it fails,
the failure exhibits a new vanishing mechanism beyond folds, and `(K1)` at `p = 2` is a statement about signs. Either outcome removes
the ambiguity about which structure the proof must use. Cross-reference: the conditional theorem note §9.6–9.8 places the same tree of
primes (rungs `r(ℓ) = v_2(ℓ ∓ 1)`, non-split primes see only ball windows, the leaf statement `(U)`) on the Conjecture-B side; §3.2.25
here is the Conjecture-A side of the same tree. The prize is not proved.

### 3.2.31 Mechanism 3 decided: the hypothesis is fold-injectivity at every prime, zeros are two points in one fibre `[T]` + `[P]`

**Measured (task KP, scratch `kp_oddprime/`).** `(K1)_p` with the coset-free hypothesis is **false**: at `p = 3`, `N = 27`, exhaustively,
there are `1944` zero records, all middle records of even sets of size `10` and `12`, e.g. `{0,1,2,3,4,5,6,10,15,20}` (`e_5 = 0`) and
`{0,1,2,3,4,5,6,7,10,13,15,20}` (`e_6 = 0`), every one with two elements in some `μ_3`-coset (profiles `(2,2,2,1,1,1,1)` and
`(2,2,2,2,1,1,1,1)`), none reflection-symmetric; they lift to every `3^k`, `k ≥ 3`, by `j ↦ 3j`; `N = 9` has none. The fold-injective
hypothesis (at most one point per coset, i.e. `x ↦ x^p` injective on `G`, which is pair-freeness at `p = 2`) has **no zero anywhere
tested**: exhaustive at `p = 3, N = 27`; `p = 5, N = 25`; `p = 7, N = 49` (`2 097 151` sets); sampled at `p = 3, N = 81`. Moreover in
every exhaustive odd case the fold-injective records have `v_π < φ(N) = v_π(p)`: no fold-injective record is divisible by `p` there
(maxima `8` of `18`, `4` of `20`, `6` of `42`; sampled `30` of `54` at `N = 81`).

**The corrected statement.** `(K1)_FI`: *if `x ↦ x^p` is injective on `G ⊂ μ_(p^k)`, then `e_r(G) ≠ 0` for every `r`.* The zeros of
coset-free sets at `p = 3` are the odd-prime form of the pair mechanism: two points of one fibre of the fold, `{x, xω}` in place of
`{x, −x}`, and the agent's reading of them is the middle-record mechanism of §3.2.17–3.2.18 (`e_(g−r) = e_g conj(e_r)` makes the middle
record real up to a phase and halves the number of conditions). So the universal statement is: **a zero needs two points in one fibre of
the single fold; a section of the fold has no zeros.** This settles the branch of §3.2.29: the proof cannot be a prime-power Chebotarëv
theorem on the coset-free locus, and it cannot rest on signs or antipodes either; it must use fold-injectivity as such, i.e. the structure
of `G` as a section over its base `S = G^p ⊂ μ_(N/p)` with fibre coordinates in `Z/p`.

**The fibre-distribution form, uniform in `p` `[P]`.** Write `b_i = β_i + (N/p) τ_i` with `β_i ∈ [0, N/p)` distinct (this is
fold-injectivity) and `τ_i ∈ Z/p`, `w = t^(N/p)` the generator of the fibre subgroup `H ≅ Z/p`, `δ = w − 1`. In `F_p[Z/N]`, a free
`F_p[H]`-module on `{t^β : β < N/p}`, the subset-sum element is

    Ψ_r = Σ_(m < N/p) t^m · f_m(w),      f_m(w) = Σ_(c ∈ Z/p) n_m(c) w^c,      n_m(c) = #{T : |T| = r, β(T) ≡ m (N/p), τ(T) + ⌊β(T)p/N⌋ ≡ c (p)},

the fibre distribution over the base class `m`, with the carry of the integer base sum. Then: `e_r(G) = 0` over `Z` iff every `n_m` is
uniform (Lam–Leung); `Z[ζ_N]/(p) = F_p[Z/N]/(δ^(p−1))` with `δ = −π^(N/p)`, so for `1 ≤ j ≤ p − 1`,
`v_π(e_r(G)) ≥ j N/p` iff every `f_m` is divisible by `(w − 1)^j` iff every fibre distribution has its first `j` moments
`Σ_c n_m(c) c^i`, `i < j`, zero mod `p`; and `e_r(G) ≡ 0 (mod p)` iff every fibre distribution is constant mod `p`. At `p = 2` the
fibre has two points and `p − 1 = 1`: the mod-`p` analysis stops at depth `M` (the parity condition) and everything beyond is the
2-adic carry structure of the counts. At odd `p` it reaches depth `(p−1)N/p = v_π(p)`.

**Why `p = 2` is the hard prime, and a caution for odd `p`.** Counting: fold-injective sets number about `(p+1)^(N/p)` and the mod-`p`
constancy of all fibre distributions is `(p−1)N/p` conditions mod `p`; at `p = 2` that is `3^M` against `2^M` (underdetermined, and
indeed pair-free records divisible by 2 and by 4 exist), at `p = 3` it is `4^(N/3)` against `3^(2N/3)` (overdetermined, and indeed no
fold-injective record divisible by 3 was found). But the corpus's middle-layer maximum law at `p = 2`, `v = (a+1)2^(k−1) − 2^a` for the
flipped wall pairs (`160` at conductor `128`, `M.K1pp_ceiling` refuted), gives pair-free depth of order `(M/2) log_2 M`: no fixed power
of `2` ever bounds it, so at `p = 2` the base conjecture is irreducibly `2`-adic to unbounded depth. If the same flip mechanism acts at odd
`p` the depth of fold-injective records would pass `v_π(p)` at `k` of order `2p`, and the mod-`p` statement `(S_p)` would be a small-`k`
accident; task FD tests this at `p = 3`, `N = 81, 243`, on sections over arcs with all fibre patterns. The prize is not proved.

### 3.2.32 The fibre-distribution form developed: the layer tower in the fibre coordinates, and the full-base theorem `[P]`

**Sections as points of a torsor.** Fix a prime `p`, `N = p^k`, `Q = N/p`, a base set `S̄ = {β_1, …, β_g} ⊂ Z/Q` (distinct) and fibre
coordinates `τ ∈ (Z/p)^g`; the section is `G_τ = {ζ^(β_i + Q τ_i)}`, and every fold-injective set is one `G_τ` over its base. With
`β(T) = Σ_T β_i ∈ Z`, `κ(T) = ⌊β(T)/Q⌋` the carry and `m(T) = β(T) mod Q` the base class,

    e_r(G_τ) = Σ_(|T| = r) ζ^(β(T)) · ζ_p^(⟨1_T, τ⟩),

the Fourier transform on `(Z/p)^g`, at the point `τ`, of the function `1_T ↦ ζ^(β(T))` supported on the weight-`r` slice of the cube.
`(K1)_FI` says this transform has full support for every base: an uncertainty principle on `(Z/p)^g` for functions on a Hamming slice
with multiplicative values `∏_(i∈T) x_i`. Two exact consequences: the `p`-th moment over the fibre is the base record,
`Σ_τ e_r(G_τ)^p = p^g e_r(S)`, `S = G^p` (only `T_1 = ⋯ = T_p` survives), and the Galois group of `Q(ζ_N)/Q(ζ_Q)` acts on sections by
`τ ↦ τ + c β̄`, `β̄_i = β_i mod p`, the bottom digit of the base exponent, so that

    e_r(G_τ) = Σ_(a ∈ Z/p) ζ^a E_a(τ),   E_a(τ) = Σ_(T : β(T) ≡ a (p)) ζ_Q^((β(T) − a)/p) ζ_p^(κ(T) + ⟨1_T, τ⟩) ∈ Z[ζ_Q],

and since `{ζ^a}_(a<p)` is a `Z[ζ_Q]`-basis, `e_r(G_τ) = 0` iff all `p` components `E_a(τ)` vanish: the record vanishes iff its
decimations by the bottom digit of the base sum vanish, each a sum of `Q`-th roots of unity twisted by the same characters of the fibre.
Iterating over the digits of `β(T)` ends at the base classes `𝒯_m = {T : m(T) = m}` and the fibre distributions
`n_m(c) = #{T ∈ 𝒯_m : κ(T) + ⟨1_T, τ⟩ ≡ c}` of §3.2.31.

**The layer tower `[P]`.** For `p` odd and `1 ≤ j ≤ p − 1`, `v_π(e_r(G_τ)) ≥ jQ` iff for every base class `m` the first `j` moments
`Σ_(T ∈ 𝒯_m) (κ(T) + ⟨1_T, τ⟩)^i`, `i < j`, vanish mod `p`. For `p = 2`, `v_π(e_r) ≥ jM` iff every sheet difference
`d_m(τ) = Σ_(T ∈ 𝒯_m) (−1)^(κ(T) + |T ∩ U|)` (`U = supp τ`, the flip set) is `≡ 0 (mod 2^j)`. In both cases **layer `j` is a system of
polynomial equations of degree `j − 1` in the fibre coordinates over `F_p`, one equation per base class**:

* layer 1: `|𝒯_m| ≡ 0 (mod p)` for every `m`, a condition on the base alone (the base's `r`-subset-sum distribution mod `Q` is
  identically `0` mod `p`; equivalently `Ψ̄_r(S̄) = 0` in `F_p[Z/Q]`, equivalently `v_π(e_r) ≥ Q` for one, hence every, section);
* layer 2: the linear system `⟨w_m, τ⟩ ≡ −K_m` (odd `p`), `⟨w_m, τ⟩ ≡ K_m + |𝒯_m|/2` (`p = 2`), with `w_m = Σ_(T∈𝒯_m) 1_T` the
  class–point incidence vector and `K_m = Σ_(T∈𝒯_m) κ(T)` the class carry, both read mod `p`; its solutions form an affine subspace of
  `(Z/p)^g`, and only sections in it can have depth `≥ 2Q`;
* layer `j`: forms of degree `j − 1` on that subspace; a zero of the record is a common solution of all layers.

So the zeros of a record over a fixed base are the points of a tower of polynomial systems in the fibre coordinates, one degree higher
per layer, and `(K1)_FI` says the tower is empty for every base. At `p = 2` the corpus's depth law (`(M/2) log_2 M` on flipped wall
pairs) shows that `Θ(log M)` layers can be consistent, so no bounded number of layers suffices there; at odd `p` the measured absence
of records divisible by `p` says layers `1..p−1` are already inconsistent at small `k` (task FD tests larger `k`).

**Theorem (full-base sections) `[P]`, every `p`, `k ≥ 2`, every `r`.** *Every section over the full base `S̄ = Z/Q`, i.e. every
fold-injective `G ⊂ μ_(p^k)` of maximal size `|G| = Q`, has `e_r(G) ≠ 0`, and in fact `v_π(e_r(G)) < Q`.* Proof. Translation by `1`
is a bijection `𝒯_m → 𝒯_(m+r)`, so `|𝒯_m|` is constant on the cosets of `⟨r⟩ = p^a Z/Q`, `a = v_p(r)`; there are `p^a` cosets of size
`Q/p^a`, and summing over one representative per coset gives `p^a C(Q, r)/Q`, whose `p`-adic valuation is `a + (k − 1 − a) − (k − 1) = 0`
by Kummer (adding `r` and `Q − r` in base `p` carries exactly `k − 1 − a` times). A sum of `p^a` integers prime to `p` has a term prime
to `p`, so some class has `|𝒯_m| ≢ 0 (mod p)`, its fibre distribution cannot be uniform, nor constant mod `p`, and layer 1 fails for
every `τ`. ∎ At `p = 2` these are the pair-free sets of size `M`, the sets with `G ∪ (−G) = μ_N`; the measured maxima agree
(`7 < 8` at `N = 16`, `15 < 16` at `N = 32`). More generally, **the layer-1 criterion**: if the base's `r`-subset-sum distribution mod `Q`
has any value prime to `p`, no section over that base has a vanishing `e_r`; the bases that escape it are the "`r`-null" ones, and the
deep records live over near-full arcs with two defects, where layer 1 holds and the carries decide.

**The zero mechanism in these coordinates `[P]`.** Two points of one fibre, `β + Qτ` and `β + Q(τ + 1)` (and their `p − 2` siblings),
give a fixed-point-free involution (a free `Z/p`-action) on the subsets that separate them, preserving `m(T)` and `κ(T)` and shifting
the fibre coordinate: every fibre distribution is balanced on the separating subsets exactly, leaving the fold identity on the rest. A
section has no two points in one fibre, so no local involution exists, and a zero would need a global matching of each class `𝒯_m` by
*base collisions*, distinct `r`-subsets of the set `S̄` with equal sums mod `Q`, arranged so that the carries and the flips make every
fibre distribution uniform. The additive structure of the base (its collision graph) is the only resource, and the full-base theorem is
the case where that structure is maximal and still insufficient by a parity. The prize is not proved.

### 3.2.33 Induction from the horizon in the fibre form: complete sections, defects, and what the step must be `[P]` + `[D]`

**The combinatorial statement, final form `[P]`.** Let `H = {0, Q, …, (p−1)Q}` be the subgroup of order `p` of `Z/N`. Fold-injective
means `G ⊂ Z/N` is a partial transversal of the `H`-cosets. Lam–Leung gives: `e_r(G) = 0` iff the `r`-subset-sum distribution
`c_r(m) = #{T ⊂ G : |T| = r, ΣT ≡ m (N)}` is constant on every `H`-coset. So

    (K1)_FI  ⟺  the r-subset-sum distribution of a partial transversal of the order-p subgroup of Z/p^k is never H-coset-constant.

Two points in one coset `{x, x+Q}` make the separating subsets `H`-balanced by the swap; a transversal has no swap and would need
global collisions. `H`-constancy on the coset of `m` with `c_r` summing to `|𝒯_(m mod Q)|` over the coset forces `p | |𝒯_m|` for
every base class (layer 1) and in particular `p | C(g, r)`: **whenever `C(g, r) ≢ 0 (mod p)` (Lucas: no carry adding `r` and
`g − r` in base `p`) every fold-injective set of size `g` has `e_r ≠ 0`, a `π`-unit.** This covers all `r` at `g = Q − 1` (`Q − 1` is all
ones in base... at `p = 2`; in general `C(Q−1, r) ≡ (−1)^r (mod p)`), so with the full-base theorem the two largest sizes are closed
for every prime, every `k`, every `r`.

**Complete sections and defects `[P]`.** At `p = 2` every pair-free `G` lies in `2^(M−g)` complete sections `Ĝ` (one point per antipodal
pair, `|Ĝ| = M`, `Ĝ ∪ (−Ĝ) = μ_N`), and `E_G = E_Ĝ / ∏_(δ ∈ D)(1 + x_δ X)` with `D = Ĝ ∖ G` the defect set, so

    e_r(G) = Σ_(n=0)^(r) (−1)^n h_n(x_D) e_(r−n)(Ĝ),

the complete homogeneous transform of the complete section's records by the defect points; all `e_k(Ĝ)` are nonzero of depth `< M`
by §3.2.32. For one defect, `e_r(G) = 0` iff `−x_δ` is a root of the reversed `r`-truncation of `E_Ĝ`; for `d` defects, iff the
`r`-truncation of `E_Ĝ` is divisible by the defect polynomial modulo `X^(r+1)`. The class sizes and layer data of a near-full base are
inclusion–exclusion sums over subsets `E ⊂ D` of the full-base data at sizes `r − |E|` and classes `m − β(E)`, and the full-base class
sizes are explicit by cyclic sieving, `N_s(m) = Q^(−1) Σ_(d | gcd(Q,s)) (−1)^(s + s/d) C(Q/d, s/d) c_d(m)` with Ramanujan sums `c_d`.
So the layer tower over a base with defect set `D` is an explicit finite object, uniform in `N` and `r`, built from binomials, Ramanujan
sums and the carries of `D`: this is the horizon induction (from `d = 0` upward in the defect size) in the fibre coordinates.

**What the closing proof must be, and why it is not yet one `[D]`.** `(K1)_FI` is the emptiness of the layer tower for every base. The
horizon (`d = 0`) is closed by a parity of orbit sums; `d = 1` by Lucas; at `d = 2` the flipped wall pairs already reach depth
`(M/2) log_2 M`, so the tower is `Θ(log M)` layers deep and the step `d → d + 1` cannot be a bounded-layer argument. Removing a point
is the inverse of the one-point extension of §3.2.16, so a step "all records of `G` nonzero ⟹ all records of `G ∖ x` nonzero" is the
ratio statement `(RR)` for `G ∖ x` and is circular; the step has to use the defect structure itself, i.e. the truncation
divisibility `E_Ĝ^(≤ r) ≡ (defect polynomial) · R (mod X^(r+1))`, against the known arithmetic of the complete section
(`E_Ĝ(X) E_Ĝ(−X) = 1 − X^N`, since `Ĝ ∪ −Ĝ = μ_N`: **the complete sections are exactly the square-root factors of `1 − X^N`**, and
`E_Ĝ(X) ≡ (1 + X)^M (mod π)`). That a `2^M`-element family of polynomials, all dividing `1 − X^N` in pairs `E(X)E(−X)`, has no
truncation divisible by any product of its own linear factors with a small quotient, is the statement in its most concrete form; it is
not proved. The prize is not proved.

### 3.2.34 The layer tower measured, and the horizon induction as Newton divided differences `[T]` + `[P]`

**Measured (task LT, scratch `lt_tower/`).** The three layer formulas of §3.2.32 hold with `0` counterexamples at `N = 16, 32, 64`
(every pair-free set at `32`; every base and section at `64` for `g ≤ 8`, every base for `g ≤ 10` and `g ≥ 27`, sampled between), and
the full base `Z/M` never reaches depth `M` (maxima `7, 15, 31`), the full-base theorem confirmed. Structure of the tower: layer 1 is rare
(`0.108%` of `(base, r)` pairs at `N = 32`, never at `g = 2^k − 1`); at `N ≤ 32`, and at `N = 64` for `g ≤ 10`, **every** layer-1 system
has an inconsistent layer 2 (ranks `3–9`), so no section reaches depth `2M`; consistent layer-2 systems occur **only at even `g ≥ 18` and
only at the middle `r = g/2`**, with ranks `6–14`, and then exactly `2^(g − rank)` sections reach depth `2M`; layer 3 is reached by
exactly one base at `N = 64` (`g = 24`, tower `2^24 → 2^15 → 32 → 0`, depth `102 = 3M + 6`), and every other consistent base dies at
layer 3 (`2^g → 2^(g−rank) → 0`). The deepest sections are the near-full middles: `Z/32 ∖ {15, 31}` at `r = 15` (depth `64`) and
`Z/32 ∖ {13, 27, 29, 31}` at `r = 14` (depth `78`). So at `p = 2` the whole difficulty sits in near-full bases at the middle record,
exactly the regime of the prize (`|T| ≈ M`), and everywhere else the tower is empty by layer 2 at the sizes tested.

**The horizon induction as divided differences `[P]`.** Let `Ĝ` be a complete section (`|Ĝ| = M`, a square-root factor of `1 − X^N`)
and `D ⊂ Ĝ` a defect set of size `d`. Partial fractions `1/∏_(δ∈D)(1 + δX) = Σ_δ λ_δ/(1 + δX)`, `λ_δ = δ^(d−1)/∏_(δ'≠δ)(δ − δ')`, give

    e_r(Ĝ ∖ D) = Σ_(δ ∈ D) λ_δ e_r(Ĝ ∖ δ) = f_r[D],      f_r(x) = x^(d−1) e_r(Ĝ ∖ x),

the `(d−1)`-th Newton divided difference over the nodes `D` of the one-defect record function, and
`e_r(Ĝ ∖ x) = Σ_n (−x)^n e_(r−n)(Ĝ) = (−x)^r E_Ĝ^(≤ r)(−1/x)`: **the one-defect records are the truncations of the complete
section's polynomial evaluated at its own roots `−1/x`**, and they are `π`-units because `C(M − 1, r)` is odd. Hence:

* `d = 0`: the full-base theorem (orbit parity), depth `< M`;
* `d = 1`: `e_r(Ĝ ∖ x) ≡ 1 (mod π)`, Lucas;
* `d = 2`: `e_r(Ĝ ∖ {x_1, x_2}) = (x_1 e_r(Ĝ∖x_1) − x_2 e_r(Ĝ∖x_2))/(x_1 − x_2)`, so `(K1)` at size `M − 2` is the statement that
  **`x ↦ x^(r+1) E_Ĝ^(≤ r)(−1/x)` is injective on `Ĝ`** for every complete section and every `r`; equivalently the polynomial
  `P_(r+1)(y) = Σ_(k ≤ r+1) e_k(Ĝ) y^(r+1−k)` takes distinct values at the points `−δ`, `δ ∈ Ĝ`. This is the regime of the deepest
  records (flipped wall pairs), open;
* general `d`: `e_r(Ĝ ∖ D) = 0` iff the interpolation polynomial of `f_r` at the `d` nodes has degree `≤ d − 2`, i.e. iff `d` points of
  `Ĝ` see the degree-`(r+d−1)` polynomial `x^(d−1)(−x)^r E_Ĝ^(≤ r)(−1/x)` as a polynomial of degree `d − 2`.

So the induction from the horizon is an induction on the defect size through Newton divided differences of one proved object, the
truncations of a complete section at its own roots, and its first open step is an injectivity statement at `d = 2`. The complete sections
carry the arithmetic `E_Ĝ(X) E_Ĝ(−X) = 1 − X^N`, `E_Ĝ ≡ (1 + X)^M (mod π)`, and `e_k(Ĝ)` of depth `< M`; the step has to turn these into
a separation of the values of a truncation at distinct roots. The prize is not proved.

### 3.2.35 Odd primes measured along the tower: the mod-`p` statement survives, with a two-thirds margin `[T]` + `[M]` + `[P]`

**Measured (task FD, scratch `fd_depth/`, `p = 3`).** No fold-injective record is divisible by 3 anywhere: exhaustive over all `4^27`
fold-injective sets at `N = 81`, and in `≈ 4·10^8` annealer evaluations plus exact near-full-base searches at `N = 243` and `729`. The
maximal depth is `2, 8, 30` (exact at `N = 9, 27, 81`) and `102, 318` (best found at `243, 729`), i.e. `(4/9)N − 6 = (2/3)φ(N) − 6`
from `N = 81` on, attained by the full base minus two points `9` apart at `r = (Q − 3)/3` with `τ = 0`, and never above `0.654 φ`;
the `×3` lift multiplies depth by `3`, so `max v/φ` is non-decreasing in `k` and the conjectured law is `v ≤ (2/3)φ − 6` for `k ≥ 4`
`[C]`. Arc bases are `τ`-blind (every fibre pattern over an arc has the same depth, `≤ N/p − 1`, by the Kummer formula), so the deep
records are not arcs with flips but near-full bases. For comparison at `p = 2` the pair-free depth passes `M = v_π(2)` from `N = 16`
(`3, 8, 30, ≥ 64, ≥ 102` at `N = 8..128`, the corpus value `160` at `128`). So the odd-prime and the `p = 2` behaviours differ, and the
theorem candidate at odd `p` is the mod-`p` statement

    (S_p)   for p odd and x ↦ x^p injective on G ⊂ μ_(p^k):   e_r(G) ≢ 0 (mod p)   for every r,

`[T]` for `p = 3, N ≤ 81`, `[M]` at `243, 729`, which implies `(K1)_FI` at `p = 3` outright.

**The mod-3 structure is affine-linear in the fibre coordinates `[P]`.** In `Z[ζ]/(3) = F_3[s]/(s^(2Q))`, `ζ = 1 + s`, the fibre
generator `u = s^Q = ζ_3 − 1` satisfies `u² = 0`, so `ζ^(β + Qτ) = (1+s)^β (1 + τu)` and

    e_r(G_τ) ≡ e_r(x) + u · Σ_i τ_i x_i e_(r−1)(x ∖ x_i)      (mod 3),   x_i = ζ^(β_i) the τ = 0 section,

with `e_r(x) = Ψ̄_r(S̄) + u·K`, `Ψ̄_r(S̄) = Σ_m |𝒯_m| t^m` the base's subset-sum element and `K = Σ_m K_m t^m` the class-carry element,
both in `F_3[Z/Q] = F_3[s]/s^Q`. Hence `3 | e_r(G_τ)` iff layer 1 (`Ψ̄_r = 0`, all class sizes `≡ 0 (3)`) and the linear system
`K + Σ_i τ_i V_i = 0`, `V_i = Σ_(T ∋ i) t^(m(T))`, `Q` equations over `F_3` in `g ≤ Q` unknowns. In the basis of binomial moments
`φ_j(f) = Σ_m C(m, j) f_m`, equation `j` reads `Σ_T C(m(T), j) σ(T) ≡ 0` with `σ(T) = κ(T) + τ(T)`; by Lucas the equations
`j = 0, 1, 2` are the first moments of the fibre coordinate on the three bottom-digit classes `β(T) ≡ a (3)` and involve the unknowns
only through the three sums `σ_b = Σ_(β̄_i = b) τ_i`, equation `3` first involves the second digit, and so on up the digits of the base
class. The measured satisfiable prefix is `J = 3` at `N = 81` but `21` at `243` and `75` at `729`, i.e. `J ≈ Q/3 − 6`: the obstruction
to divisibility by `3` is **not** at bounded depth but a margin of two thirds of the equations, growing with `Q`. So `(S_3)` is a
statement that the class-carry element `K` lies at distance about `2Q/3` from the span of the class–point incidence vectors `V_i`, a
rank-type statement about one matrix over `F_3` built from the base's subset sums and carries, uniform in `k`.

**Reading.** At `p = 2` the fibre has no room: `u² = 0` kills the `τ`-dependence mod 2 entirely (`(1 + τu)` with `u = s^M`, and
`Z[ζ]/(2) = F_2[s]/s^M` does not even contain `u`), which is why divisibility by 2 depends on the base alone and the problem is pushed
to the 2-adic digits. At odd `p` the first digit already carries a linear layer in `τ`, and the data say that layer is never fully
solvable. The base conjecture therefore has two faces: at odd primes a linear-algebra statement over `F_p` with a large structural
margin, at `p = 2` an unbounded 2-adic tower. The prize is not proved.

### 3.2.36 The mod-`p` statement in the polynomial ring: four exact forms of `(S_p)` and the structure of the layer-2 map `[P]`

**Form 1, divisibility.** Let `b_i ∈ [0, N)` be the exponents of a fold-injective set (distinct mod `Q`) and
`Ψ_r(t) = Σ_(|T|=r) t^(b(T)) ∈ Z[t]`. Since `Z[ζ_N]/(p) = F_p[t]/Φ_N(t)` and `Φ_N(t) ≡ (t − 1)^(φ(N)) (mod p)`,

    (S_p)   ⟺   ord_(t=1) Ψ_r(t) < φ(N) = (p − 1)Q   in F_p[t].

The order of vanishing at `t = 1` is the first `j` with a nonzero binomial moment `Σ_T C(b(T), j) (mod p)`, and by Lucas these moments
for `j < N` depend on `b(T) mod N` only; the moments with top digit `j_(k−1) ≤ p − 2` are exactly those required, and the functions
`c ↦ C(c, e)`, `e ≤ p − 2`, span the complement of the constants on `Z/p`, so **`ord ≥ φ(N)` iff every fibre distribution
`c ↦ c_r(m' + Qc)` is constant mod `p`**, the criterion of §3.2.31 recovered from the polynomial side.

**Form 2, the two-variable expansion.** With `b_i = β_i + Q τ_i`, `T := t^Q`, `T − 1 = (t−1)^Q` in `F_p[t]`, and `τ(T) = Σ_(i∈T) τ_i`
as an integer,

    Ψ_r(t, T) = [u^r] ∏_i (1 + u t^(β_i) T^(τ_i)) = Σ_(j ≥ 0) (T − 1)^j A_j(t),      A_j(t) = Σ_T C(τ(T), j) t^(β(T)),

and writing each `A_j` in base `t^Q − 1` with digits `A_(j,i)` of degree `< Q`, the `(t^Q − 1)`-adic digits of `Ψ_r` are
`B_n = Σ_(i+j=n) A_(j,i)`; layer `n + 1` of §3.2.32 is `B_0 = ⋯ = B_n = 0`. In particular `B_0 = Ψ̄_r(S̄)` (the base's subset-sum
element), the class-carry element is the second digit of the base polynomial, `K = A_(0,1) = (Π_r/(t^Q − 1)) mod (t^Q − 1)` where
`Π_r = Σ_T t^(β(T))`, and `B_1 = K + Π_r^τ mod (t^Q − 1)` with `Π_r^τ = Σ_T τ(T) t^(β(T))`. For `p = 3`: `(S_3) ⟺ (t^Q − 1)²` never
divides `Π_r + (t^Q − 1) Π_r^τ`.

**Form 3, the Frenkel expansion mod `p`.** With `t = 1 + s` and `δ_i = (1+s)^(b_i) − 1`, `ord_s δ_i = p^(v_p(b_i)) =: ν_i`,

    Ψ_r(1 + s) = Σ_(k=0)^(r) C(g − k, r − k) e_k(δ_1, …, δ_g)   in F_p[s],

where the binomial coefficients are `0` or units. Fold-injectivity in these terms: at most `Q/p^a` of the `ν_i` are `≥ p^a` for
`a ≤ k − 2`, and at most one is `≥ Q`. The leading form of `e_k(δ)` at its minimal order is the `k`-th elementary symmetric function of
the leading digits of the minimal-order points, `[u^k] ∏_(c=1)^(p−1) (1 + cu)^(n_c) (mod p)` with `n_c` the number of such points with
leading digit `c`: a Krawtchouk value mod `p` (`(1+u)^(n_1)(1−u)^(n_2)` at `p = 3`). Ties between different `k` are the whole
difficulty, exactly as at `p = 2`, but the target here is only `ord < (p−1)Q`, not finiteness.

**Form 4, the layer-2 map.** `Σ_i τ_i V_i = Σ_(n ≥ 1) (−1)^(n−1) Ψ̄_(r−n)(S̄) · p_n^(τ)`, with `p_n^(τ) = Σ_i τ_i t^(n β_i) ∈ F_p[Z/Q]`
the `τ`-weighted power sums of the base. The kernel of `τ ↦ Σ τ_i V_i` contains the all-ones vector (`Σ_i V_i = r Ψ̄_r = 0` under
layer 1) and the Galois vector `β̄` (bottom digits), and the spaces of `n`-th powers shrink along the tower,
`dim span{t^(n β_i)} ≤ Q/p^(v_p(n))`. `(S_p)` says the class-carry element `K` is never in the image for a fold-injective base with
layer 1; task RK measures the rank and the distance. The prize is not proved.

### 3.2.37 Consolidated status of the base conjecture, and the two exact targets that remain `[P]`/`[T]`/`[C]` as marked

**The statement.** `(K1)_FI`: if `x ↦ x^p` is injective on `G ⊂ μ_(p^k)` then `e_r(G) ≠ 0` for every `r`. At `p = 2` this is the
pair-free base conjecture; the coset-free weakening is false at `p = 3` (§3.2.31). Equivalent forms: `(CL) + (RR_mid)` (§3.2.18,
§3.2.24); the Frégier point of an even fold-injective set lies on no lattice chord but the forced diameter (§3.2.21); the subset-sum
distribution of a partial transversal of the order-`p` subgroup is never coset-constant (§3.2.33); the layer tower in the fibre
coordinates is empty for every base (§3.2.32); `Φ_N ∤ Σ_T t^(b(T))` in `Z[t]` (§3.2.12).

**Proved this session, uniform in `N` (and in `p` where stated).** Arc theorem (Kummer with fold weights, every `p`, §3.2.13, §3.2.30);
scale lemma; mirror theorem and palindromic law (§3.2.16); one-step, two-point and Frégier laws, circle lemma, Blaschke step
(§3.2.19–22); fibre identities and the `p`-th moment law (§3.2.14, §3.2.32); the truncation law `Z[ζ]/π^(p^j) ≅ F_p[Z/p^j]` and the
layer tower with its explicit layers 1 and 2, verified exactly (§3.2.32, §3.2.34); **the full-base theorem**, every section of
maximal size `N/p` has all records nonzero with depth `< N/p`, every `p`, every `k`, every `r` (§3.2.32); **the size `N/p − 1` case**
by Lucas, and every `(g, r)` with `p ∤ C(g, r)` (§3.2.33); mirror sets of size 6 at `p = 2` (§3.2.22); the divided-difference form of
the defect induction (§3.2.34); the four polynomial forms of the mod-`p` statement (§3.2.36).

**Measured, exhaustive unless stated.** `(K1)` at `p = 2` to `N = 32`; `(K1)_FI` at `p = 3, 5, 7` to the sizes of §3.2.31; no
fold-injective record divisible by `3` to `N = 81` (sampled to `729`), depth law `(2/3)φ − 6`; at `p = 2` depth passes every fixed
power of 2 (corpus law `(M/2) log_2 M`); torsion ratios only at complementary positions, only mirror and charge cores; the circle lemma
sharp; ideal equality without torsion exists but never with equal moduli; fibre norms irreducible squares; layer 2 consistent only at
even `g ≥ 18` at the middle at `N = 64`, tower dead by layer 4 there.

**Closed routes (do not retry).** Rung dominance and the two-lemma shape; archimedean positivity; coordinate norms and mean squares;
fibre-norm factorisation; squareness of the norm and all residue tests mod 8; the squared balance (it is Parseval); the coset-free
hypothesis at odd `p`; Chebotarëv-at-prime-order methods (they are Lucas); bounded-layer arguments at `p = 2`.

**The two targets.**
1. **Odd `p`, `(S_p)`:** for a fold-injective base in layer 1, the class-carry element `K` (the second `(t^Q − 1)`-adic digit of the
   base polynomial `Σ_T t^(β(T))`) is not in the `F_p`-span of the class–point incidence vectors `V_i = Σ_(T ∋ i) t^(m(T))`. A sufficient
   condition in `s`-adic terms: `min_i D(B̄ ∖ β_i, r − 1) > D(B̄, r) − Q`, where `D(B, r) = ord_(t=1) Σ_(|T|=r) t^(β(T))` in `F_p[t]`
   is the intrinsic depth of an integer set, since `v_s(K) = D(B̄, r) − Q` and `v_s(V_i) = min(D(B̄∖β_i, r−1), Q)`; the measured margin
   (two thirds of the equations) says the true obstruction is a rank statement about the map `τ ↦ Σ_(n≥1) (−1)^(n−1) Ψ̄_(r−n) p_n^(τ)`.
   Proving `(S_3)` closes `(K1)_FI` at `p = 3` outright; the same shape at every odd `p`.
2. **`p = 2`, defect two:** for every complete section `Ĝ` (every square-root factor of `1 − X^N`) and every `r`, the map
   `x ↦ x^(r+1) E_Ĝ^(≤ r)(−1/x)` is injective on `Ĝ`; equivalently `e_r(Ĝ ∖ {x_1, x_2}) ≠ 0`. This is the regime of the deepest
   records and the first rung of the defect induction that is open; its `d`-defect generalisation is that `d` points of `Ĝ` never see
   `x^(d−1)(−x)^r E_Ĝ^(≤r)(−1/x)` as a polynomial of degree `d − 2`.

Neither target is proved. What is now settled is that any proof must use fold-injectivity as the section structure over the base, not
signs, not antipodes, not coset-freeness, not any invariant coarser than the layer tower; and that at odd primes the whole statement
lives in the finite ring `Z[ζ]/(p)` while at `p = 2` it does not. The prize is not proved.

### 3.3 Reading the horizon from the limit `[C]`

The isolated bad sets (sporadics) do not descend to structure. Their count is governed by the local-global mass law of the
strategy note: archimedean phase density times a product over primes of local densities, each prime entering at its rung
`v₂(ℓ − 1)`. The limit `N → ∞` of the tower is where the product is an Euler product over all rungs. A finite level is its
truncation at rung `log₂ N`, and the truncation error is a geometric series in the rung (Chebotarev gives density `2^{1−m}` to
rung `m`). This is the "unfold from the singularity" direction: the law is exact in the limit by self-similarity, and each
finite horizon is the limit cut at its rung. Stated, not proved.

---

## 4. The renormalization-group reading `[D]`

Treat one octave as one RG step and the count of bad challenges `L` as the observable.

**The invariant.** For a pencil whose words are functions of `x²`, one octave sends `(N, a, log L) ↦ (N/2, a/2, log L)`. So
> **`log L / a` is invariant under the fold.**

**The base value is set by the orbits, not by the margin alone** (corrected 2026-10-21 against §189(b), which is the exact
form). A structured family is a subgroup `G` of the orbit group acting on `μ_N`, with two numbers: its **base margin** `b_G`, the
margin at which every admissible pattern is bad for the symmetric line, and its **alphabet** `A_G`, the active configurations a set
can have on one `G`-orbit. By the tie lemma, full orbits inside `T` are silent ties and do not move the challenge, so the distinct
challenges at the horizon are the words over `A_G`, one symbol per orbit:
> `h_G(δ) = log₂|A_G| / |G|` when the size constraint is slack, the saddle-point entropy otherwise (§189(b)).

The horizon of the family is the level where the margin reaches `b_G`, `N_h = b_G/g`, and there `log L = N_h·h_G`. Carried up by
the invariant:
> **`log₂ L_worst(δ) = max_G b_G·h_G(δ) / (1 − ρ − δ) = c*(ρ)/(2g)`, `c*(ρ) = max_G 2·b_G·h_G(ρ)`.**

Values at `ρ = ½` (§189 table, `c(a)` over `a`): translation (`G` trivial, `b = 1`, `h = H(δ)`) gives `2.00`; antipode (`b = 2`,
three symbols `{0, +, −}` per diameter) gives `2·log₂3 = 3.17`; Klein even (`b = 5`, three symbols per 4-orbit) gives
`(5/2)·log₂3 = 3.96 = c*(½)`. So `c*` is **not** `4H(ρ)`; the closeness recorded earlier is numerical. Pure coset pull-backs alone
give only `c = 2H(ρ)`: the factor between `2H` and `c*` is the richer alphabets of the larger orbit groups, that is, the orbits are
what doubles the exponent. `[D]`, with the ingredients `[P]`/`[T]` in §189. Lower bound by explicit families; upper bound is
Conjectures A and B.

**Closed form at every rate `[D]`, checked against all sixteen entries of the §189 table.** With `P_G(Y)` the generating function of
the alphabet (`Y` marking the unit of size a symbol carries) and `s_G(ρ)` the size exponent per orbit,
> `h_G(ρ) = |G|^{−1}·min_{Y>0} log₂ [ P_G(Y) / Y^{s_G(ρ)} ]`, `c(a, ρ) = 2·b_G·h_G(ρ)` at `a = b_G·2^j`, `c*(ρ) = max_G 2·b_G·h_G(ρ)`.

- Trivial `G`: `P = 1 + Y` per point, `s = 1 − ρ`: `h = H(ρ)`, `c = 2H(ρ)` = `2.00, 1.62, 1.09, 0.67`.
- Antipode, `b = 2`, challenge `= e_1(T)`, badness = one class congruence (§177.2): a diameter is silent (empty or full, `e_1`
  unchanged) or signed; `k` signed diameters admit a size-`t` completion iff `k ≤ Nρ`. So `h₂ = ½[H₂(q) + q]` at `q = min(2ρ, ⅔)`,
  `c(2) = 2[H₂(q) + q]` = `3.17, 3.00, 2.12, 1.34`.
- Klein even, `b = 5`, challenge modulo `μ_N` = multiplicity vector over Klein orbits, `P₅ = 1 + Y + Y²` per 4-orbit (`Y` a pair),
  `s = 2(1 − ρ)`: the saddle point solves `(1 + 2Y)Y = 2(1−ρ)(1 + Y + Y²)`, giving `h₅ = ¼·log₂[(1+Y+Y²)/Y^{2(1−ρ)}]` at
  `Y = 1, (1+√13)/2, (3+√37)/2, (7+√109)/2` and `c(5) = (5/2)·log₂[…]` = `3.96, 3.25, 2.22, 1.41`.
- Klein mixed, `b = 3`, `P₃ = 1 + 3Y + Y²`: `h₃ = ¼·log₂5` at `ρ = ½`, `c(3) = 3.48`; the folds give `c(6) = 3.48`, `c(7) = c(8) = 3.17`,
  `c(4) = 3.17` (antipode folded once).

Every entry agrees to the printed precision. So the structured exponent is a Legendre transform of the orbit alphabets, one
line per subgroup, and the only inputs are `(b_G, P_G)`.

**The random field.** `log R = N·H(δ) − (a − 1)·b` is not invariant: one octave sends it to `(log R + b)/2`. Its fixed point is
`log R = b`, reached at margin 1, where every challenge is bad. The random field is irrelevant in the RG sense: it flows to the
field size and cannot set the exponent above the horizon; only the structured invariant can.

**The threshold** is the crossing of the invariant with the allowance:
> **`b − λ ≥ c*(ρ)/(2(1 − ρ − δ))`**, i.e. the worst family's horizon conductor `N_h = b_G/g` satisfies `N_h·h_G ≤ b − λ`.

In words: the proximity gap holds exactly while the horizon conductor of the worst family is below the field's bit length per
unit of its alphabet entropy. The two conjectures in this language:
- **A**: the only RG fixed points are the folds (no structured family other than unfoldings and orbits), so the invariant is
  the whole structured exponent.
- **B**: at one prime the random field takes its random value, uniformly over twists at the horizon.

**Three universality classes**, by the subgroup lattice of the evaluation set: a chain (`Z/2^k`) gives `log L ≍ 1/g`, the pole
in the exponent above; no subgroups (random codes) gives `log L ≍ log(1/g)`; a Gaussian-binomial lattice (`F_2^m`, the
Ben-Sasson–Kopparty–Radhakrishnan examples) gives `log L ≍ N` just past Johnson. Johnson itself is not a transition of the
object; it is where the pairwise argument (a positive-semidefinite Gram matrix) loses stability.

---

## 4½. One series for Johnson, capacity and the structured threshold `[D]` + `[C]`

**The deficit series (adversary side) `[D]`.** With `D = a·b − N·H(δ)` the slack below the counting bound in bits, a fold-symmetric line
folded `j` times is a generic pencil at level `N/2^j` with margin `a/2^j`, so its count is the random rate there:
> `log₂ L_j = b − D/2^j`: **the deficit halves per octave.** Rung 0 is the first moment over lines (the Elias side, `D ≥ λ`);
> the worst line is the deepest reachable rung, `log₂ L = b − D·b_G/a`; the gap holds iff `D ≥ λ·2^j` for every reachable rung,
> i.e. `D ≥ λ·a/b_G`. The limit `j → ∞` is `2^b = p`, every challenge bad; `D = 0` saturates every rung at once.

**The power-mean series (decoder side) `[D]`, literature.** The classical radii are power means of the multiset `(k, …, k, N)` with
`M − 1` copies of `k`:
- arithmetic, `((M−1)k + N)/M`: the generalized Singleton bound for list size `M − 1`, `δ = (1 − 1/M)(1 − ρ)`; `M = 2` is unique decoding;
- geometric, `(k^{M−1}N)^{1/M}`: the Guruswami–Rudra radius of folded Reed–Solomon with block size `M`, `δ_M = 1 − ρ^{1 − 1/M}`;
  `M = 2` is Johnson `1 − √ρ`, and the gap to capacity `g_M = ρ^{1−1/M} − ρ ≈ ρ·ln(1/ρ)/M` **halves per octave** `M = 2^j`;
- both tend to `k`, capacity, as `M → ∞`.
So Johnson is one fold on the decoder side exactly as it is pairs on the moment side and the antipodal fold on the adversary side,
and capacity is the infinite tower on every side.

**Where the structured threshold sits `[D]`.** Equating the conditional threshold `g* = c*(ρ)/(2(b − λ))` with the geometric series:
> `M* ≈ 2(b − λ)·ρ·ln(1/ρ)/c*(ρ)`, i.e. the field buys `M*` folds at `c*(ρ)/(2ρ ln(1/ρ))` bits per fold (`5.7` bits at rate ½, `M* ≈ 22`
> at the prize's `b − λ = 126.86`),
against the list-size series, which at `M = 2^{b−λ}` is capacity minus `2^{−127}`. The truth for `μ_N` lies on the geometric series
because the symmetric lines realize the folds.

**What would make it literally one series `[C]`.** A fold decoder for plain Reed–Solomon on `μ_N` whose radius at block size `M` is
`δ_M`, with the polyphase stacking (stacked key equations along the tower) replacing Guruswami–Rudra's Frobenius correlation, which
is unavailable over `F_p` with `p ≫ N`. Then achievability and converse would be the two sides of one statement: the code is
fold-decodable to the depth the field affords, and the orbit alphabets at that depth show it is not decodable beyond. The depths do
not yet match (`M* ≈ 22` against the adversary's horizon depth `a/b_G`), which is the content of the open item.

## 4¾. The Landau dictionary `[D]`

**Partition function and exact mean field.** The number of `t`-sets with window vector `c ∈ F_p^d` is the Fourier inversion over the
conjugate fields `ξ`:
> `𝒩(c) = p^{−d} Σ_ξ ψ(−ξ·c)·Z(ξ)`, `Z(ξ) = e_t(w_ξ) = [Y^t] Π_{x∈μ_N} (1 + Y·ψ(f_ξ(x)))`, `f_ξ(x) = Σ_j ξ_j x^{k+j}` (§218 V2).
The sites decouple at fixed `ξ`, so
> `−log Z(ξ)/N = F(Y; ξ) = −Σ_{k≥1} (−1)^{k+1} (Y^k/k)·m_k(ξ)`, `m_k(ξ) = N^{−1} Σ_x ψ(k f_ξ(x))`:
a **Landau expansion in the fugacity `Y`** (`δ = Y/(1+Y)` at the saddle) whose coefficients are the moments of the phase distribution on
`μ_N`. The `ξ = 0` term is the random rate (mean field); `Σ_{ξ≠0}` is the fluctuation sum. The order parameters conjugate to `ξ` are the
power sums `p_j(T)`, the Fourier coefficients of `1_T`.

**Landau's symmetry rule = the structured families.** `Z(ξ)` is large when the phases align, i.e. `f_ξ` is constant on the cosets of a
subgroup `H ≤ μ_N` (`ξ` in the `H`-isotropy subspace of the window): the soft modes. The families of §189 are the isotropy subgroups of the
dihedral group acting on the window rows; the base margin `b_H` is where the `H`-fixed row space is one-dimensional, which is Landau's
"single irreducible component" and is the same as `a_eff = 1` of §188(a). The alphabet `A_H` is a local order parameter per `H`-orbit
(spin-1 for the antipode, `{0, ±}`, and for Klein-even, `{0, 1, 2}` pairs), and `h_H` is its free energy at the saddle. **The wild Galois
part `x ↦ x^m` does not act on the window rows of an `F_p`-line at all**: it conjugates the field, so over a split prime it generates no
family. This closes the open item of §4 and §6.1 in the negative for the prize prime; at a non-split prime the Frobenius is a genuine
symmetry of Frobenius-rational lines (experiment E1).

**Exponents.** Johnson's `L ≤ 1/(1 − x)` is a Curie–Weiss divergence of `L` (`γ = 1`) at the pair radius; the structured law `log L = c*/(2g)`
is a Curie–Weiss divergence of `log L` at capacity, one exponential level up: an infinite-order singularity of Kosterlitz–Thouless type,
which no Landau expansion produces.

**Ginzburg criterion = the square-root barrier.** Mean field is justified iff `Σ_{ξ≠0}|Z(ξ)| ≪ Z(0)·2^{−λ}`. With square-root cancellation
per `ξ` the left side is `≈ p^{a−1}·√Z(0)`, and at the threshold `Z(0) ≈ p^{a−1}2^{b−λ}` this never holds: the problem is always below its
upper critical dimension, and the only known way through is the renormalization group, here the fold.

**Goldstone modes = silent ties; defects = charges.** One-parameter ties are flat directions of the window on the torus; silent ties
leave the challenge invariant (exact zero modes), active ties rotate it. Laurent's theorem is the statement that the flat directions of a
torus-invariant potential are subtori. The isolated zeros and the mod-`p` accidents carry no local order parameter: they are the
topological defects, charges with logarithmic energy (heights), neutrality (product formula) and screening (budget), bound in neutral
pairs `𝔩𝔩̄` for mirror-symmetric forms, and their unbinding at capacity is the non-Landau half of the problem.

**Johnson inside the same frame: the pair correlation is a gcd `[P]`+`[D]`.** The `a` window functionals of `T` on syndrome space are
the coefficient vectors of `X^jσ_T`, `j < a`, so their span is `{A·σ_T : deg A < a} ⊂ F[X]_{<t+a}`. For two sets the spans meet iff
`A σ_T = B σ_{T′}`, which with `g = gcd(σ_T, σ_{T′})` forces `σ_{T′}/g | A`, possible iff `deg g > t − a`:
> `dim( span_T ∩ span_{T′} ) = max(0, |T ∩ T′| − (t − a))`.
So the conditions "`T` bad" and "`T′` bad" on a random line are independent exactly when `|T ∩ T′| ≤ t − a`, and the pair correlation
function of bad sets is `g(s) = p^{max(0, s − (t−a))}` in the overlap `s`. A typical pair has `s = t²/N`, and it enters the correlated
region when `t²/N = t − a`, i.e.
> `(1 − δ)² = ρ`: **the Johnson radius is where the typical pair of sets becomes window-correlated.**
Below it, distinct-challenge bad sets must overlap less than random pairs do, which packing forbids in quantity; above it the second
moment equals the square of the first and says nothing. Define the pair deficit `D₂ = N((1 − δ)² − ρ)`, positive below Johnson. The two
deficits `D₂` (pairs, points) and `D = ab − NH(δ)` (first moment, bits) are the two coefficients that change sign; the first at Johnson,
the second at the counting threshold; the rung series lives between them.

**Consistency of the structured law with Johnson `[D]`.** `log L = b_G h_G/g` is the `g → 0` asymptotics of the exact horizon count
`[Y^{t_h/2}] P_G(Y)^{N_h/|G|}` with `N_h = b_G/g`. For `g` of order one the horizon is a bounded conductor, the coefficient is `O(1)`, and the
horizon pencil is itself a Johnson-regime pencil at the same `(ρ, δ)`, so its count obeys Johnson's bound. Hence no family can have `c`
growing without bound: a sequence of families with `c_M → ∞` would give unbounded lists at fixed `g > g_J`, contradicting Johnson.

**Base margins from the row action `[D]`, with one gap.** Rotation by `μ_M` kills the rows `j ≢ 0 mod M` (`⌈a/M⌉` survive; one survives
iff `a ≤ M`: the cyclic families, `b = M`, pull-backs, `c = 2H`). A reflection pairs row `j` with row `a − 1 − j` and kills the central
row when its sign is `−1`: one fixed direction iff `a ∈ {2, 3}`, so `b_R ≤ 3`. Klein: even rows then reflection, one direction iff
`⌈a/2⌉ ∈ {2, 3}`, i.e. `a ∈ {3, …, 6}`; the size parity (the even family needs even `t` at its level, and `a` fixes the parity of `t`) removes
`4` and `6`, leaving `3` (mixed) and `5` (even). For `D_M` with `M ≥ 4` the row count allows `b ≤ 3M`, but on the span of `μ_M`-closed
locators the joint rank-one condition with a point-mass `u` forces `Σ_i (s_{Mi+r} − x₀^r s_{Mi})·c_{Mi}(T) = 0` for all such `T`, hence
`s_{Mi+r} = x₀^r s_{Mi}`: `w` is itself point-mass-like at `x₀` up to words invisible on the span. At `M = 2` the invisible words are the
two-term words that supply the class congruence; whether any survive at `M ≥ 4` is the one gap. If none do, the Landau list is exactly
§189's, and Conjecture A's structure half reduces to the global assembly of ties.

**The Fourier barrier as an entropy identity `[P]`.** For unimodular `w` on `μ_N` with first power sum `η = Σ_x w(x)`, Cauchy on the
circle `|Y| = r` and Jensen applied to the concave function `u ↦ log(1 + 2ru + r²)` give
> `|e_t(w)| ≤ min_r r^{−t}·(1 + 2r·|η|/N + r²)^{N/2}`,
tight at `η = N` (it returns `r^{−t}(1+r)^N ≥ C(N,t)`), so unlike the amplification lemma it loses nothing at the baseline. At the saddle
`r = δ/(1−δ)` the saving from cancellation in the first moment alone is `−½log₂(1 − 2δ(1−δ)(1 − |η|/N))` bits per point, and at perfect
cancellation `|η| = 0` it equals `½·H₂(δ)`, half the collision (Rényi-2) entropy, since `δ² + (1−δ)²` is the collision probability. Hence
every termwise bound on the Fourier side has error at least
> `2^{N·(H(δ) − ½H₂(δ))} ≥ 2^{N·H(δ)/2} = √C(N,t)`,
the typical size of one conjugate `e_t(w_ξ)`, against an allowance `2^{b−λ}`: the square-root barrier of §219 as an identity, failing iff
`N·(H − ½H₂) > b − λ`. What B needs is therefore not cancellation inside the sums but **cancellation among the `p^h` Fourier terms**, which
are the Galois conjugates of `E = e_t(ζ_p^{c(x)} : x ∈ μ_N)` in the Gauss-period field: `p·#{T : P(T) = 0} − C(N,t) = Tr(E)`-type sums, and B is
square-root cancellation in that trace. The monodromy route to such cancellation (Deligne–Katz) needs a variety with few Betti numbers;
here the underlying variety is the Boolean cube in two hyperplanes, with `2^N` points, so that route is closed too.

## 5. Horizon ↔ singularity: what moves in which direction

| statement | where it is proved | direction | what transports it |
|---|---|---|---|
| exact recursion of bad sets, challenges included | every level `[P]` §215/216 | down | fold (polyphase + Forney twist) |
| exponent bound `h_E ≤ H(ε) + h/2` | every level `[P]` §215(b) | down | fold |
| B averaged over primes, B at bounded window degree | horizon `[P]` | needs up | heights do not survive unfolding past `N ≲ 2√b` |
| B at the threshold | open | down to horizon done; residual = uniformity over twists | fold `[P]`, residual `[C]` |
| local structure (ties, charges) | every level `[P]` §213 | up | unfold + orbits |
| global structure (fixed points are folds) | open `[C]` | up | Laurent / Manin–Mumford form |
| structured law `log L = 2H/g` | lower bound `[P]` §189 | invariant | RG invariant `log L / a` |
| sporadic count | horizon `[M]`, limit `[C]` | down from the limit | mass law truncated at the rung |

---

## 6. Open lemmas, in fold/unfold form (general and parametric)

1. **Base-margin law.** A formula for `(b_G, A_G)` from the orbit structure of `G ≤ Aff(Z/N)` alone, reproducing `b = 1, 2, 3, 5`
   for the trivial, antipodal, reflection and Klein-even groups, and extended to the wild Galois part `⟨5⟩ ≤ (Z/N)^×` which §189
   does not include. With it, `c*(ρ)` is a closed variational formula over subgroups, and Conjecture A is its completeness.
   (The earlier item here, "every set bad at margin 2 on a single block", is false: the margin-2 minor is
   `Σ_{p<q}(s_p s′_q − s_q s′_p)(e_{m_p}e_{m_q+1} − e_{m_p+1}e_{m_q})` and the quadratics are independent, so it vanishes on all sets only
   for a degenerate line.)
2. **Uniformity over twists at the horizon.** For every prime above its horizon and every Forney twist, the `a/2`-block stacked
   pencil at conductor `N_h` has accidents at its random rate up to `2^{o(N)}`. This *is* Conjecture B; the fold has moved it to
   a small conductor and a large family of words. Any proof must use `b ≫ log N_h`.
3. **Unfolding theorem.** Every positive-dimensional component of the bad locus over `C` is an unfolding composed with an orbit.
   Local half proved (§213); global half is Laurent's theorem specialised to the Hankel determinantal variety.
4. **Truncation law.** The sporadic count at level `N` equals the limit mass law truncated at rung `log₂ N`, with a geometric
   error in the rung. The local densities `d_ℓ` across all primes at conductors 16 and 32 are being measured for this
   (experiment lane, task of 2026-10-21).
5. **Density recursion.** Since the descent identity holds modulo every prime, the local density of a pencil at level `N`
   is the twist-average of the local densities of its folds at level `N/2`: `d_ℓ(Π, N) = Σ_S w_S·d_ℓ(Π_S, N/2)` with weights
   `w_S = #Ū_S / C(N, t)`. This is exact `[P]` and is the form in which the mass law should be proved: by induction on the
   octave, with the prime fixed.

---

## 6½. The budget law, from the local-density measurement of 2026-10-21 `[M]` + `[P]`

Experiment lane (proxigap-d0), line `e_7(T) = 0` at `N = 32` and `e_3(T) = 0` at `N = 16`, every odd prime `ℓ ≤ 2000` and fifty split
primes to `10^6`, exact in `Z[ζ_N]`, `Z_∞ = 723 280` and `392` matching §220. Findings, as reported:
- accidents never exceed the random rate; split primes `ℓ ≤ 2000` run at `0.87 ± 0.05` of it, and the ratio falls with `log ℓ`
  (`≈ 0.6` at `2^{13}`, `0.44` at `2^{15.5}`, `≈ 0` at `2^{19}`);
- below the horizon (`f > 1`) the ratio collapses to `0.0–0.4`; the charge primes `17` and `7` of §224 sit at the random rate;
- for `ℓ ≡ −1 mod N` the right rate is `ℓ^{−f/2}`, because `conj(e_7) = e_7/e_{14}` makes `e_7` real up to a root of unity;
- joint accidents at two primes are `0.41` of the product, more repelled for larger `ℓ₁ℓ₂`; the Poisson tail is cut at `k = 2`;
- cause: `log₂ N(e_7(T))` has mean `28.8` bits, of which the prime above 2 carries `9.9` (minimum `7`) and the odd part `18.9`.

**All of it is one law.** For `E ≠ 0` in `Z[ζ_N]`, the product formula `Σ_𝔩 v_𝔩(E)·log N𝔩 = Σ_σ log|σE|` says the nonarchimedean mass
equals the archimedean one. Split off the prime above 2:
> **`𝔩 | E ⟹ N𝔩 ≤ N_odd(E)`**, hence `d_𝔩 ≤ Pr_T[N_odd(E_T) ≥ ℓ^f]`, `d_{𝔩₁𝔩₂} ≤ Pr_T[N_odd(E_T) ≥ ℓ₁^{f₁}ℓ₂^{f₂}]`.

The deficit curve, the repulsion and the Poisson cut are this one distribution function of `log N_odd(E_T)` evaluated at `ℓ`, `ℓ₁ℓ₂`
and `Πℓ_i`. The random rate is the envelope approached when the budget is slack (small `ℓ`). `[P]` for the inequalities, `[M]` for the
agreement.

**The 2-adic part has a closed lower bound `[P]`.** Write `x = 1 + (x − 1)` and expand:
> `e_m(T) = Σ_{k≤m} C(t − k, m − k)·e_k(T − 1)`, with `v(e_k(T − 1)) ≥ k` since `v(x − 1) ≥ 1` on `μ_N ∖ {1}` (`v(1 − ζ) = 1`, `v(2) = N/2`).

So `v_𝔭₂(e_m(T)) ≥ min_k [k + (N/2)·v₂C(t − k, m − k)] = min{k : C(t − k, m − k) odd}`, which Lucas' theorem reads off the binary digits.
At `(t, m) = (14, 7)` every `C(14 − k, 7 − k)` with `k < 7` is even, so `v ≥ 7`: the measured minimum. The 2-adic mass of a window entry
is a carry statement, as in the carry-layer sections.

**Mirror descent `[P]`.** A window form fixed up to a root of unity by an element `s` of the orbit group lives in the fixed field of `⟨s⟩`,
and its local densities are those of that field: for `s = −1` and `ℓ ≡ −1 mod N` the residue degree halves. The orbits enter the mass
law as Galois descent of the form's field of definition.

**What it says about B.** Small-syndrome lines at small conductor are budget-limited, and the budget binds at every prime above about
`2^{19}`; this is the heights regime, not B's. For syndromes of size `p` the budget per entry is about `N(b + t)/2` bits and never binds, so
the toy regime for B is random lines over `F_ℓ`, not integer lines. The mass law's product over primes is therefore a **constrained**
product: factors multiply only while their combined norm fits the archimedean mass. `[D]`

## 6¾. Primes as orbit elements; the square-norm theorem; the budget is the fold profile (2026-10-21, later)

**Every prime is an orbit element `[P]`.** A prime `ℓ` acts on `μ_N ⊂ F_{ℓ^f}` by its Frobenius `x ↦ x^ℓ`, an element of the Galois
part of the orbit group, of order the residue degree `f = ord(ℓ mod N)`. For `ℓ ≡ 1 mod 4` with `v = v₂(ℓ − 1)`, `⟨ℓ⟩ = 1 + 2^vZ/N`, and
the Frobenius orbit of a primitive point `ζ^i` is `ζ^i·μ_{N/2^v}`: **the fibre of the fold down to the prime's horizon `2^v`.** For
`ℓ ≡ 3 mod 4` the orbits are fold fibres composed with the mirror `x ↦ 1/x`, horizon `2^{v₂(ℓ+1)}`. The prize prime, fully split, is
the unique case of trivial Frobenius: no fold is available to a decoder over it, which is why Guruswami–Rudra's correlation is absent
there. Chebotarev puts density `2^{1−v}` of primes at rung `≥ v`.

**Square-norm theorem `[P]`.** Let `E ∈ Z[ζ_N]` satisfy `σ_{−1}(E) = E/w` with `w ∈ μ_N` (every self-complementary window form, e.g.
`e_{t/2}` by the mirror law `e_j(T^{−1}) = e_{t−j}(T)/e_t(T)`). Pairing each Galois element with its composite with `σ_{−1}`,
> `N(E) = Π_{σ ∈ G⁺} σ(E)² / σ(w) = P²/W`, `P ∈ Z[ζ_N]`, `W ∈ μ_N`,
so `√(N(E)·W) ∈ Q(ζ_N)`; the only quadratic irrationalities of a 2-power cyclotomic field are `√−1, √2, √−2`, hence
**`N(E) ∈ {m², 2m²}` and the odd part of the norm is a perfect square.** Measured: all `470 712 320` nonzero `e_7(T)` at `N = 32` and all
`7616` at `N = 16` `[T]`. Consequence, the sharp budget: `𝔩 | E ⟹ 𝔩̄ | E`, so `ℓ^f | M := √N_odd(E)` for `𝔩 ≠ 𝔩̄` and `ℓ^{f/2} | M` for
conjugation-stable `𝔩` (`ℓ ≡ −1 mod N`): zero violations in `706 192` accident events `[T]`. Accidents of a mirror-symmetric form come
in neutral pairs; its anti-real divisor is trivial.

**The budget is the fold profile `[P]`+`[M]`.** By the peeling identity `e_j(T) = Σ_i (−1)^i e_i(X)·e_{j−2i}(F)` (`X` the squares of the
antipodal pairs, `F` the pair-free core), a set with `m` pairs has `e_7` built from records of a core of `14 − 2m` points; at `m = 6` it is
`±e_3(X)·(x + y)`, a level-16 record times a cyclotomic unit. Measured mean `log₂ N_odd` by pairs at `N = 32`: `27.7, 26.4, 23.1, 18.8,
14.5, 9.3, 2.2` for `0..6` pairs, and the pure-2-power fraction rises to `0.87`; by arcs the law is non-monotone and the arc prediction
(Gaussian binomials) holds only to about six arcs. So the odd norm, hence the number of primes within budget, is a monotone function of
how fold-closed the set is: the sporadic layer is small-prime because fold-closed sets are small-norm.

**The prime number theorem in the tail `[M]`+`[D]`.** Given the budget `M ≥ ℓ^{f⁺}`, the conditional accident rate exceeds `ℓ^{−f⁺}` by a
factor growing with `ℓ` (`1.3` at `97`, `2.0` at `5·10³`, `4.3` at `10⁵`, `8.6` at `9·10⁵`). Reading: far in the tail of `log M`, a set within
budget has `M` just above `ℓ^{f⁺}`, so its top prime-ideal factor has norm about `ℓ^{f⁺}` and the chance that it is the given one is the
inverse density of prime ideals in that window, which grows like `ln ℓ` and faster as the tail steepens. Two-prime repulsion is about
twice the budget prediction (`0.49` against `0.76–0.94`), and three-prime events four times rarer than budget: to be re-read with `M²`.

**Random lines over `F_ℓ` `[M]`.** `N = 32`, `t = 14`, margin 2, exhaustive, 20 lines per prime for ten primes `97 … 9857`: bad sets
divided by `C(32, 14)/ℓ` equal `0.9995 ± 0.0022`, spread at the Poisson level, no decay in `ℓ`. This is Conjecture B's regime at toy
scale: unstructured lines sit on the random rate exactly, and everything else in this note is about what structure adds.

## 6⅞. Experiments E1–E3 (proxigap-d0, 2026-10-21) and the question of bypassing B

**Frobenius descent law, exact `[M]`+`[P]`.** Over `F_q = F_{ℓ^f}` the code on `μ_32` is stable under `φ: u_y ↦ (u_{y^{1/ℓ}})^ℓ`, value
Frobenius composed with coordinate Frobenius, and the `φ`-fixed lines are those with syndromes in `F_ℓ`. For such a line and a set of
exact Frobenius period `d | f` the windows lie in `F_{ℓ^d}`, so the bad rate is `ℓ^{−d}`, an enhancement `ℓ^{f−d}` over the random rate.
Measured at `N = 32`, `t = 14`, margin 2, primes of residue degree 2, 4, 8 and both signs: ratios `0.94–1.09` throughout, exact over all
invariant sets where enumerable. Random lines over `F_q` show no preference for invariant sets and sit at the random rate for every
`f` and sign (`E2`, ratios `0.96–1.07`, Poisson spread). `F_ℓ`-valued words are not the right ensemble and show no enhancement. So
"every prime is an orbit element" is now measured: the Frobenius of a non-split prime enlarges the isotropy group of rational lines and
adds Frobenius families at exactly the residue-degree collapse, and the split prize prime is the case with none.

**`N = 24` `[M]`.** Random lines at `0.9995 ± 0.014`. Symmetric lines show pull-backs only, "full cosets carry the bottom code", no
reduced alphabet on 3-orbits for random symmetric lines (alphabets need extremal lines, as at `N = 32`). The line-free sets with
`det M_S = 0` are characteristic-zero objects (`3672` at `t = 9`, `612` with `e_2(S) = 0` at `t = 10`, the same at every prime).

**Repulsion revisited `[M]`.** Counting real primes with conjugates merged, two accidents at different `ℓ` are independent (`1.05×`),
two non-conjugate primes above the same `ℓ` are `1.48×` enhanced, and the cut is at `k ≥ 3` (`0.17×`, `0.004×`). The `M`-budget alone
over-predicts pair repulsion (`1.73×`); the budget is a constraint, not the whole distribution.

**Can B be bypassed? `[D]`** Three partial bypasses exist and no full one.
1. *All lines but a fraction, at every prime* `[P]` in shape: the pair law is pure incidence (resultants of locators have 2-power norm),
   so random lines are Poisson at every prime; Chebyshev gives MCA up to the structured threshold for all but a `2^{−(b−λ)}` fraction of
   lines. Higher moments over lines would shrink the exception, and the union bound closes at order `k ≈ 2^{30}`; but the `k`-th moment
   involves configurations of `k` locators whose Sylvester minors have general norm, and their rank drops at `p` are B again.
2. *All primes but a fraction, for integer lines*: heights; exact for structured families and specific pencils, slack by `p^{a−2}` for
   general lines, and undefined for `F_p`-lines, which have no canonical lift.
3. *The conditional theorem*: everything proved, B stated line-free as the single hypothesis.
A full bypass would need the prize statement not to depend on the field, which it does; the structured half is unconditional and
already an attack, the field half is B.

## 6.9. Reframing the field half `[D]`

**The quantifier lemma.** Two averaged statements are provable in shape: for every prime, all but a `2^{−(b−λ)}` fraction of lines
(pair law, Poisson); for every integer line, all but a small fraction of primes (heights, once the minors of a set are shown coprime on
average, the arithmetic degree of `G2`). The prize needs the corner "every prime, every line". No averaging reaches it: with `2^{2nb}`
integer lines of height below `2^b` and `2^b/(bN)` primes, a per-line exceptional fraction `f` allows every prime to own a bad line unless
`f < 2^{−2nb}`. So the corner is B, and it is reached only by structure (an inverse theorem) or by changing the question.

**Reframing 1, the mathematical content is characteristic zero.** Over `Q(ζ_N)`, with integer words of height `≤ H` and challenges in
`[0, 2^b)`, badness is an exact polynomial identity, so the bad challenges are the characteristic-zero zeros: Laurent's torsion cosets
and the Lam–Leung isolated points, nothing else. The proximity gap over `Q` is therefore exactly the structured theorem, Conjecture A
alone, with threshold `δ* = 1 − ρ − c*(ρ)/(2(b − λ))` and no field half. The statement over `F_p` equals this plus the reduction layer.
This is the theorem to state and prove in full generality; it is the information-theoretic content of the prize.

**Reframing 2, the reduction layer as a falsifiable assumption.** In the Forney language the field half is one property of the prime:
> `(Gen_p)`: no configuration of locators has a Forney partition over `F_p` more unbalanced than over `Q` by more than the random rate.
Equivalently the gapped counts `N(p; N, j, h)` equal their characteristic-zero part plus `C(N, j)p^{−h}·2^{o(N)}`. `(Gen_p)` is
line-free, stated for one explicit variety `X_h`, implied by B and implying it, and of the same type as the collision-resistance of
algebraic hashes over `F_p`: a property that is tested, not proved. For deployed security the computational form suffices: no efficient
algorithm finds a line whose bad-challenge count exceeds the structured bound, since an accidental excess has no structure to search by.
The TOY32 runs are tests of `(Gen_p)` at small conductor for a prize-shaped prime.

**What is not a reframing.** Extension fields (the trivial `p^{1−f}` for base-field words stops after one batching round), product
rings (coincident accidents still need a pointwise bound at each prime), moments over lines (the third moment is the problem), lifting
to a chosen integer line (every lift carries its own accidents).

## 6.95. The lattice register, and two corrections from the corpus `[D]`

**It is a lattice problem, in the sense the lattice lane already fixed.** The degree-one prime `𝔭 = (p, ζ_N − ω)` is, in the power
basis, the knapsack lattice `{v ∈ Z^{N/2} : Σ v_i ω^i ≡ 0 mod p}` of determinant `p`; an accident is a structured vector in it (a ternary
vector for a monomial line, the corpus's TIV; in this note's language the coefficient vector of a configuration subresultant). The
corpus states the field half in four registers, `ℓ∞`-SVP, cube emptiness, ternary Ring-SIS, density-½ knapsack, and in each the task is to
certify absence; it is decidable per prime by lattice reduction in dimension `N/2` up to `N ≈ 1024`, Minkowski certifies absence only
for `p > L^{L/2}`, and at the prize scale the Gaussian heuristic puts `λ_1(𝔭) ≈ √(N/4πe) ≈ 2^{11}`, so the ideal is full of short
vectors and the question is the count of a thin algebraic family among them, a regime where reduction, Minkowski and smoothing say
nothing. The lattice register is therefore a restatement, as the corpus itself records ("six languages, a table of contents").

**The sharpest exhibit of the gap, from the trace form.** For a monomial line the count is `(3^L + Tr_{K/Q}(u_0))/p` with
`u_0 = Π_{x∈μ_N}(1 + ζ_p^x + ζ_p^{−x})` a cyclotomic unit of the Gauss-period field (corpus `M.tiv_count_is_the_trace_of_one_unit`). Its
conjugates are `Π_{z∈yμ_N} (1 + 2cos(2πz/p))`, and since `∫ log|1 + 2cos θ| dθ = 0` (Mahler measure one), an equidistributed coset gives
`|u_0^σ| = 2^{O(√N)}` while the trivial bound is `3^N`. The count is random-rate as soon as `max_y Σ_{z∈yμ_N} log₃|1 + 2cos(2πz/p)| ≤ N(½ − ε)`,
which holds if every coset `yμ_N` is equidistributed on the circle `R/pZ` to within a constant factor at a fixed scale. So **B for one
condition is implied by: no coset of `μ_N` is lumpy at constant scale on the circle**, one line of geometry about `N` points, true in every
model, and open: the known Gauss-period bounds save `p^{−γ}` with `γ ≈ 10^{−6}`, not a constant. For `h ≥ 2` conditions even constant-factor
cancellation per term is insufficient (the entropy identity of §4¾), so the lattice form of the general B is the joint emptiness of `h`
coupled knapsacks, with no per-term route.

**Two corrections.** (i) The prize's quantity is information-theoretic, soundness against an unbounded prover, so a computational form of
`(Gen_p)` serves deployed security but not the prize (corpus `K.complexity.the_currency_is_a_count_with_a_threshold`). (ii) Reframing 1
is stronger than an analogy: the safety half is upper semicontinuous and a single first-order sentence, so the theorem over `C` gives the
theorem over `F_p` for every `p ≥ p_0(N)`, with `p_0` **ineffective** by compactness (corpus
`K.complexity.the_safety_half_transfers_from_characteristic_zero_but_ineffectively`). The characteristic-zero theorem is the `F_p` theorem
for all large primes at fixed conductor; the prize regime `N ≈ p^{0.1}` is where no effective threshold reaches.

## 6.97. G1–G4 at prize-shaped primes (proxigap-d0, 2026-10-21): the heights theorem at the toy, and everything characteristic zero

**The Parseval–AM–GM budget `[P]`.** For `A ⊂ μ_N` with `s` points not in an antipodal pair, `S_c = Σ_{a∈A} ζ^{ca}`, Parseval over the odd
characters gives `Σ_{c odd} |S_c|² = (N/2)·s`, the conjugates of `e_1(A)` are the `S_c`, and AM–GM over the `N/4` conjugate pairs gives
> **`|N(e_1(A))| ≤ s^{N/4}`.**
So for `p > s^{N/4}` no prime above `p` divides a nonzero `e_1(A)`: accidents in the first power sum are impossible, and the gapped counts
`N(p; N, j, h)` equal their characteristic-zero part for every `h ≥ 1`. At `N = 32`, `s ≤ 14` gives `2^{30.5} < 2^{32.3}`: at every TOY32 prime
the toy is exactly characteristic zero (measured: `0` accidents over 21 primes against `0.16–9.0` expected for `h = 1`; max `log₂ N_odd(e_1)`
`29.0` against the bound `29.46`). At `N = 64` the bound is `s^{16} ≤ 2^{48}` and one rotation class of accidents appears at a `2^{30}` prime
(`64` against `66.6` expected). The horizon of heights is therefore `N ≲ 4b/log₂N` for one power sum and shrinks with the degree of the
form: the TOY32 note's "smallest toy where safety needs structure" is exact, since at `N = 32` the field half is this theorem and the
whole question is A.

**Characteristic-zero gapped sets `[T]`.** At `N = 16, 32`, every zero of `e_1 = ⋯ = e_h = 0` is a union of `μ_d`-cosets with `d > h`;
no isolated zeros (stabiliser histograms in `g1_32.txt`). At `N = 64`, `j = 8`: `35960` (`h = 1`), `120` (`h = 2`), all coset unions.

**Arithmetic degree `[M]`.** Over all `471 435 600` fourteen-subsets of `μ_32`, `log₂ N(Z[ζ]/(e_1, e_2))` has mean `0.0416`; the ideal is `(1)`
for `99.51 %` of sets; the random-ideal prediction's split-prime part is matched at every split prime (`0.98–1.09`), and the whole
excess over the prediction is the primes `17` and `7` of §224. The 2-part vanishes identically because `e_2 ≡ C(14,2) = 91` is odd.
So the averaged field half, coprimality of the minors over primes, is random at split primes, with the small-prime charges as the
only deviation.

**Forney partitions are characteristic-zero invariants `[M]`.** `6.6·10⁶` k-tuples (`k = 2..5`) at `5 440 012 289 ≡ 2 mod 3` and
`5 574 230 017 ≡ 1 mod 3`: zero rank accidents; `2.4·10⁶` index vectors: zero partition changes between `Q` and either prime. Uniform tuples
are balanced given the gcd (`97.3 %`, `99.3 %`, `99.9 %` at `k = 3, 4, 5`); the only syzygies that depend on the points being roots of unity
rather than generic are characteristic-zero and clustered (e.g. `(2,4)` with gcd `8`: `12` of `164`). No cross-ratio excess at `p ≡ 1 mod 3`.

**Symmetric lines at field-size primes `[M]`.** `N = 24`, five primes `≡ 1 mod 24` near `2^{30}` with non-smooth cofactor: random lines
`0` bad sets in `100` lines; symmetric lines carry exactly the two structured families on every line, identical counts across primes
(`μ_3, t = 9`: `Λ = 852`; `μ_3, t = 10`: `Λ = 260`; `μ_2, t = 8`: `Λ = 495`), nothing else.

**The horizon of heights, measured `[M]`+`[P]` (proxigap-d0, later).** Parseval for any `v ∈ Z[ζ_N]`: `Σ_{c odd}|v(ζ^c)|² = (N/2)‖v‖²`, so
`log₂ N(v) ≤ (N/2)log₂‖v‖`. For `e_1` this gives `(N/4)log₂ t` and is nearly attained (climbed maxima `29.0, 76.0, 175.1, 394.8` bits at
`N = 32, 64, 128, 256` against bounds `29.5, 77.5, 189.5, 445.5`), so the field half for the first power sum is a theorem for
`N_h(b) ≈ 4b/log₂b` (`32, 32, 64, 128` at `b = 32, 64, 128, 256`). For `e_2` the horizon is about twice that. For the middle two-column minor
`D = e_me_{m+1} − e_{m−1}e_{m+2}`, the object that carries a general line's accidents, the measured maxima are `92, 376, 1233, 3604` bits,
growing like `0.22·(N/2)·t`, quadratically in `N`, and the naive bound (`389` at `N = 32`) is useless: **heights prove nothing about the
pencil minor at any conductor for `b ≤ 64`, and at `b = 256` only up to `N = 32`.** The minor's cancellation is invisible to Parseval.
Mean `log₂ N_odd` of `D` for a random set: `48, 220, 852, 3005` bits.

**Reading.** At every conductor the experiments can reach, with primes shaped like the prize's, the field half for gapped sets is a
theorem by heights, and for general lines it is random-rate as measured; the structured half is the whole content. The prize regime is the one where `N ≫ 4b/log₂N`, and nothing measurable at `N ≤ 64` can
speak to it; the toy's job is to test the structured theorem, which it does.

## 6.985. Random pencils at the TOY32 primes are Poisson (experiment lane, 2026-10-22) `[M]`

Requested by session f8 before it ended, delivered to the direction-space session. `RS[F_p, μ_32, 16]`, margin 2, `t = 14`, pencils
`s_u = s_{u0} + λ s_e` with `s_w` fixed; each of the `471 435 600` sets is bad for exactly one `λ_T = −D_0/D_1`, so one enumeration gives the bad-set
count of every line of the pencil. At `p_1 = 5 440 012 289` (two pencils) and `p_2 = 5 574 230 017` (one pencil), the number of lines with `k` bad sets
against `p·Poisson(k; μ)`, `μ = C(32,14)/p = 0.08666` and `0.08457`: ratios `1.000001` and `0.99997–1.00001` at `k = 0, 1`; `1.00034, 1.00033,
0.99994` at `k = 2`; `1.0009, 0.9992, 0.9992` at `k = 3`; `1.002, 1.010, 1.006` at `k ≥ 4`; maximum multiplicity `6` in each pencil (about `3` lines
expected). Colliding pairs against `C(D, 2)/p`: `1.00038, 1.00027, 0.99990` (`z = +1.7, +1.2, −0.4`); the two `p_1` pencils' `2·10^7` colliding pairs
have empty intersection (`0.004` expected); no degenerate sets; nothing different at `p ≡ 1 mod 3`. Validated against a full census at `p = 12289`
and a Python recheck of `10^5` sets. Random one-parameter families only, not adversarial lines. Report and code in the experiment lane's
scratchpad (`pencil_toy32/REPORT.txt`, `pencil.c`, `check.py`). The prize is not proved.

## 7. Status

The mechanism is fold/unfold; the recursion is exact at every level and over every field; the structured law is its RG
invariant evaluated at the horizon; the threshold is `b − λ ≥ 2H(δ)/(1 − ρ − δ)`. Conjecture A is the statement that the folds
are the only fixed points; Conjecture B is the statement that the random field is random at one prime, uniformly over twists at
the horizon. The prize is not proved.



---

# APPENDIX B — CONDITIONAL THEOREM AND UNCONDITIONAL ATTACK (22 October 2026)

**Preserved source filename:** `CONDITIONAL_THEOREM_20261022.md`

> Archive note: this section reproduces the source note verbatim. Historical claims and corrections are not silently reconciled here; consult Part III of the dossier for the consolidated status.

# THE CONDITIONAL THEOREM AND THE UNCONDITIONAL ATTACK: THE CLOSING SHAPE (2026-10-22)

Deliverable note. It assembles, with status tags, the one theorem the campaign can state in full: the proximity-gap threshold of Reed–Solomon
codes on `μ_N` over `F_p`, conditional on a single line-free hypothesis, together with the unconditional attack that shows the threshold is
tight on one side, and the regimes in which the hypothesis is proved. Everything cited is banked: round note `notes/PRIZE_PROOF_O026_20260902.md`
(§187–§225), `notes/APOLAR_FORM_20261020.md` §3¾, `notes/FOLD_UNFOLD_TOWER_20261021.md`, `notes/SPECTRAL_TOWER_20261021.md`, corpus
`M.mca_bounded_by_gapped_set_count`. Parametric in `(N = 2^n, ρ, δ, b = log₂ p, λ)`, `g = 1 − ρ − δ`, `a = gN`, `t = δN`, `h` the window length.

## 1. Objects

- **Line.** `u + γw`, `u, w ∈ F_p^{μ_N}`, code `RS_k(μ_N)`, `k = ρN`. A `t`-set `T` is bad at `γ` iff `u + γw` agrees with a codeword off `T`; the
  gap statement is `ε(δ) := Pr_γ[∃ T bad at γ] ≤ 2^{−λ}`, and `δ*(ρ, b, λ)` is the largest `δ` for which it holds for every line.
- **Line-free count.** `N(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_1(A) = ⋯ = p_h(A) = 0 in F_p}`: `j`-subsets whose indicator has a Fourier gap on `[1, h]`.
- **Structured families.** Subgroups `G ≤ Aff(Z/N)` (translations, antipode, reflection, Klein) with base margin `b_G` and orbit alphabet `P_G(Y)`;
  exponent `h_G(ρ) = |G|^{−1} min_Y log₂ P_G(Y)/Y^{s_G(ρ)}`, `c(a, ρ) = 2 b_G h_G(ρ)` at `a = b_G 2^j`, `c*(ρ) = max_G 2 b_G h_G(ρ)` (round note §189,
  fold note §4). Values at `ρ = ½`: translation `2.00` (`= 2H(ρ)`), antipode `3.17`, Klein-even `3.96 = c*(½)`.

## 2. Proved inputs `[P]`

1. **Tube reduction** (corpus `M.mca_bounded_by_gapped_set_count`, PROOFCHAIN 08-13 step 0): `ε(δ) ≤ poly(N)·max_j N(p; N, j, h)`, `h ≈ a`.
2. **Count law** (fold note §0.2): on a random line each `T` is bad with probability `p^{−(a−1)}(1 + O(1/p))`; the counting threshold is
   `a_c b = N H(δ) + λ`, i.e. `g_c ≈ (H(δ) + λ/N)/b`.
3. **Shell law / fold recursion** (spectral note §2, round note §215–§216): `N(p; N, j, h)` decomposes exactly by fold depth; the `μ_{2^v}`-closed
   sets are bad with probability `p^{−⌊h/2^v⌋}` and are the structured families seen line-free.
4. **Structured lower bound** (round note §189(a) with its gate addendum): the translation family gives, for `a ≤ M = 2^j ≤ k`, at least
   `C(N/M, (1−ρ)N/M − 1)` bad sets of a pull-back line, hence `log₂ L ≥ (N/a)·H(ρ)·(1 − o(1))`, i.e. `c ≥ 2H(ρ)`; distinct challenges are checked
   exactly at small conductors `[T]` and asymptotically assumed `[D]`. The richer alphabets (antipode, Klein) give `c* = 3.96` at `ρ = ½` `[T]` at
   small `N`, `[D]` asymptotically.
5. **Pair law** (fold note §4¾): two sets are window-independent iff they overlap in at most `t − a` points; Johnson `(1−δ)² = ρ` is where the typical
   pair becomes dependent; the pair structure is field-free (resultants of locators have 2-power norm). Below Johnson the gap holds unconditionally.
6. **Characteristic zero** (spectral note §5½, §5.99): every integer-valued function on `μ_N` with a Fourier gap on `[1, h]` is `μ_{2^{⌊log₂ h⌋+1}}`-
   invariant; over `C` the only bad sets are the fold-closed ones; every modular excess is an accident.

## 3. The hypothesis

**(H) Line-free B at every level.** For every 2-power `N′ ≤ N`, every window `h′`, every `j`, and the prime `p`:
> `N(p; N′, j, h′) ≤ 2^{o(N)}·( C(N′, j)·p^{−h′} + N_struct(N′, j, h′) )`,
where `N_struct` counts the fold-closed sets (the `μ_{2^v}`-closed `A` whose quotient satisfies the quotient window), i.e. the structured part of the
shell law. Equivalent forms, all exact reformulations (spectral note): the first moment over non-fold directions is `≤ 2^{o(N)} C p^{−h′}` (§5);
the signed sums of odd moments over the singletons are equidistributed modulo `p` and independent of the completion by doubles (§5½); the ternary
vectors of weight `s` are equidistributed modulo the product `𝔞_W` of the conjugate primes named by the interval window (§5⅞); the complete weight
enumerator of `RS_{h′+1}(μ_{N′})` is random-like at `z_v = 1 + Yψ(v)` (§5.98). `(H)` is Conjecture B of the campaign in its sharpest known form; it
implies Conjecture AB_θ of the apolar note with `θ = 1`.

## 3′. The conjecture, posed (2026-10-22)

Two registers, one statement. The mathematician's form is a counting statement about subsets of a cyclic group with no code and no
protocol in it; the cryptographer's form is an assumption on the Reed–Solomon family that STARK soundness analyses can cite, with the
term the current "up-to-capacity" heuristics are missing. Everything is parametric; `P(N)` denotes an absolute polynomial (the cryptographic
form) or `2^{o(N)}` (the asymptotic form).

### Mathematician's form: independence of the odd and even moment conditions

Let `N = 2^n`, `p` a prime with `N | p − 1`, `h ≥ 1`, `0 ≤ j ≤ N`. Write `p_m(A) = Σ_{x∈A} x^m ∈ F_p` and
> `𝒩(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_m(A) = 0 for 1 ≤ m ≤ h}`,
> `𝒩_even(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_m(A) = 0 for even m ≤ h}`.
Both are well-defined counts. For `A` antipodally closed (`A = −A`) the odd conditions hold automatically and the even ones are the conditions
of the quotient: `#{A = −A, |A| = j, even conditions} = 𝒩(p; N/2, j/2, ⌊h/2⌋)` (zero for `j` odd), exactly (spectral note Law 2).

**Conjecture B (recursive form).** For all `N, p, h, j`:
> **`𝒩(p; N, j, h) ≤ P(N) · [ 𝒩(p; N/2, j/2, ⌊h/2⌋) + p^{−⌈h/2⌉} · 𝒩_even(p; N, j, h) ].`**

In words: *on sets that are not antipodally closed, the odd moment conditions hold at the random rate `p^{−⌈h/2⌉}` and independently of the
even ones.* Iterated down the tower it bounds `𝒩(p; N, j, h)` by the fold-closed solutions plus the random rate at every level, and the
iteration terminates at the horizon where the window has one odd condition and the statement is a theorem (§6). Equivalent exact
reformulations, proved in the spectral note: the ternary vectors of weight `s` are equidistributed modulo the product `𝔞_W = Π_{k∈W} 𝔭_k` of the
conjugate primes above `p` indexed by the odd window `W` (§5⅞); the first moment over the non-fold directions of `F_p^h` is at most `P(N)·C(N,j)p^{−h}`
(§5); the complete weight enumerator of `RS_{h+1}(μ_N)` at `z_v = 1 + Yψ(v)` is random-like (§5.98). Over `C` the right side is exactly the first
term (Lam–Leung), so B says the field prime adds only the random rate. The ball-window analogue (odd frequencies in a 2-adic ball instead of an
interval) is a theorem up to conductor 128 by heights; the interval is the content.

**What it is not.** It is not a statement about one line, one prime, or one `N`: it is uniform in all of them with the same `P`. It is not
"the count is random": the first term is an exact structured excess, exponentially above the random rate near capacity, and it is the source
of the attack. It is falsifiable at every scale: a counterexample is a set `A`, not antipodally closed, satisfying the window at a rate above
`P(N)p^{−⌈h/2⌉}` of its even-conditioned peers, and at the horizon it is a ternary vector of an ideal lattice (§5.999). Every exhaustive census
at conductors 16 to 64, every random-line experiment at toy primes, the lumpiness census and the conductor-256 reduction are consistent with it.

### Cryptographer's form: the structured-plus-random proximity gap

For the code `𝒞 = RS[F_p, μ_N, k]`, rate `ρ = k/N`, gap `g = 1 − ρ − δ`, agreement margin `a = gN`, let `ε_mca(𝒞, δ)` be the mutual
correlated agreement error of ePrint 2026/680 (the fraction of `γ ∈ F_p` at which `u + γw` is `δ`-close while the line is not), and let
> `𝒮(ρ, g, N) = max_G 2^{N h_G(ρ)/2^{j_G}}`, `2^{j_G} = a/b_G` (the structured census, `= 2^{c*(ρ)/(2g)}` up to polynomial factors),
> `ℛ(ρ, δ, N, p) = C(N, δN) · p^{−(a−1)}` (the random census).

**Assumption SR (structured-plus-random gap).** For every `δ` with `g > 0` and every affine line,
> **`ε_mca(RS[F_p, μ_N, k], δ) ≤ P(N) · max( 𝒮(ρ, g, N), ℛ(ρ, δ, N, p) ) / p`.**

Consequences a designer can use:
1. **Parameter rule.** `ε_mca ≤ 2^{−λ}` iff `g ≥ c*(ρ)/(2(b − λ)) + O(log N/(b−λ))` and `g ≥ (H(δ) + λ/N)/b`; the first dominates. Security of
   the gap step: `λ ≤ b − c*(ρ)/(2g)`, with `c*(ρ)` the structured exponent (`3.17` proved modulo distinctness, `3.96` conjectured, at rate ½).
2. **The term is necessary.** Without `𝒮` the assumption is false: the two-monomial line attacks rung `a* = 8193` at the menu
   (`[P mod ★]`, PRIZE_GRAPH §1, §3½), and the Klein family reaches rung `≈ 12288` if its challenges are distinct. Any analysis that assumes
   `ε ≈ P(N)/p` up to capacity is off by the factor `2^{c*(ρ)/(2g)}`.
3. **Batching and rounds.** For `k` batched words the structured term is raised to the batch (fold note 2 3/4: `k` times the correction in bits);
   over FRI rounds the errors add, and the gap `g` of each round is the one of its own rate.
4. **Field choice.** Only `b = log₂ p` enters. Keep the evaluation domain a 2-power subgroup of the base field and sample the challenge in an
   extension if the base field is small; a domain inside an extension adds Frobenius families and raises `c*`.

### How it fits the prize

- The prize asks for `δ*` two-sided at `ε* = 2^{−128}`. Its **attack half** is the structured census: rung `8193` at the menu row, proved modulo
  the distinctness ★ (O4), with the Klein family as the conjectural sharper bracket. Its **safety half** (O2, the uniform bound over all lines)
  **is Assumption SR**, and Assumption SR follows from Conjecture B through the tube reduction and the shell law (§4 above). Under B the answer
  point is pinned: `a* = ⌈c*(ρ) n / (2A)⌉` up to the polynomial, `A = log₂(ε*|F|)`; under Conjecture A (completeness of the structured list in
  characteristic zero) the constant `c*(ρ)` is the finite variational formula of round note §189.
- Where B is proved (§6) the prize's safety half is proved: below Johnson, for one odd condition, for ball windows to conductor 128, over the whole
  group `F_p^×`, and on average over primes. Where it is not, the obstruction is the one described in §7: the cancellation among tilted directions
  that no absolute bound sees, equivalently the count of ternary vectors in an ideal lattice of index `p^{⌈h/2⌉}`, first open at conductor 256.

## 4. The theorem

**Theorem (conditional on (H)).** For `RS_k(μ_N)` over `F_p`, `b = log₂ p`, and every `λ`,
> `δ*(ρ, b, λ) = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b / b)`,
and for every `δ` below this value every line has `ε(δ) ≤ 2^{−λ}`.

*Proof.* By input 1 it suffices to bound `N(p; N, j, h)` for `h ≈ a = gN`. By input 3 and `(H)` it is at most `2^{o(N)}` times the larger of the
random count `C(N, j)p^{−h}` and the structured count. The random count is below `2^{b−λ}` as soon as `g > g_c`, which is `O(1/b)` and smaller than
the structured threshold. The structured count is `max_G 2^{N h_G(δ)·(2^j)^{−1}}` at the depth `2^j = a/b_G`, i.e. `2^{c*(ρ)/(2g)}` up to polynomial
factors (fold note §4, the invariant `log L / a`), and it is below `2^{b−λ}` iff `g ≥ c*(ρ)/(2(b − λ))`; the `log b / b` term is the polynomial
prefactor (the horizon coefficient `N_h^{−1/2}`, fold note §0.6). The reverse inequality is input 4. ∎

*What the field does.* `p` enters only through `b` (and `λ`); the value `c*(ρ)` is a characteristic-zero variational problem over subgroups of the
affine group of `μ_N`, and `(H)` says the prime adds nothing beyond the random rate.

## 5. The unconditional attack `[P]` + `[T]` + `[D]`

**Theorem (attack).** For every `ρ, b, λ`: `δ*(ρ, b, λ) ≤ 1 − ρ − 2H(ρ)/(2(b − λ))·(1 − o(1))` `[P]` for the count of bad sets, `[T]`/`[D]` for the
distinctness of their challenges; and `δ*(ρ, b, λ) ≤ 1 − ρ − c*(ρ)/(2(b − λ))·(1 − o(1))` with `c*(½) = 3.96` `[T]` at small conductors, `[D]` asymptotically.
At the prize instance (`b − λ = 126.86`, `ρ = ½`) the conjectured frontier is `(256, 3)`, `δ = 0.48828` (round note §189 table), i.e. the gap cannot reach
closer to capacity than about `1/64` in `δ`. **The gap does not reach capacity at rate `1/poly(b)` better than `Θ(1/b)`; the constant is `c*(ρ)/2`.**

## 6. Regimes in which (H) is proved `[P]`

| regime | statement | mechanism |
|---|---|---|
| one condition, any `N` | `N(p; N, j, 1) = C(N, j)/p·(1 + o(1))` | subgroup Gauss-period bound compounded over `N` points (round note §218) |
| `h ≤ cN/b` conditions, `c` the per-point saving | random rate | same compounding, given polynomial sums over `μ_N` (`≈ 11` conditions at the prize) |
| ball windows `U_m`, `m ≤ 7`, any `N`, `p > 2^{192}` | no sign-sector accidents | heights at conductor `2^m` after fibrewise descent (spectral §5⅞); includes the window of the prize's size |
| whole group `F_p^×`, `h ≪ √p/log p` | random rate | Weil for complete sums (spectral §5.99) |
| averaged over primes | all but a `2^{−(b−λ)}` fraction of admissible primes | Chebotarev and the product formula (earlier rounds, STATE item 7) |
| below Johnson, any `p` | gap holds | pair law, field-free |
| direction-space second moment | `h ≤ ½ log_p C(N, j)` | projective collisions of window vectors (spectral §4) |

## 7. Why (H) is open, in one table `[P]` for the limits

| tool | reaches | needed at the prize |
|---|---|---|
| heights / product formula | conductor `≤ 128` (ball windows), `N_h ≤ 46` (horizon) | conductor `2^{24}`, interval window |
| absolute-value Fourier, any equidistribution input | `h ≤ N·ln(π/2)/ln p = N/391` | `h* = N/64` |
| second moment over directions or primes | half the counting margin | four times the counting margin |
| moments over directions | circular at every order (B for larger alphabets) | first moment |
| Weil | the whole group `F_p^×` | one coset out of `(p−1)/N` |
| compounding of subgroup bounds | `≈ 11` conditions | `≈ 2^{18}` |

The one coset, the interval shape of the window, and the first moment are the three faces of the same missing input. The smallest instance
carrying all of it is the one-condition problem at conductor 512 at the prize prime, a count of about `2^{151}` ternary vectors of an ideal lattice.

## 7′. Routes to a proof by contradiction, and the wall of each (2026-10-22) `[P]` for the walls

Assume many non-closed bad sets and try to derive a contradiction. Every known route converts the hypothesis into one of three objects,
and each object has an exactly located wall.

| route | what the hypothesis becomes | the wall | reach |
|---|---|---|---|
| **product formula / heights** | a nonzero `±1`-vector `V_T ∈ Z[ζ_N]` in `h_o` conjugate primes above `p`: `p^{h_o} ≤ |N(V_T)| ≤ s^{N/4}` | the archimedean bound is tight for typical sets (conjugates are Fourier coefficients of size `≈ √s`); heights bound the **number** of conjugate primes dividing `V_T`, `|Z(T)| ≤ N log₂ s/(4b) ≈ N/46`, and are blind to their **arrangement**; B needs: no interval of length `N/128` in `Z(T)` | horizon, `h_o ≥ N/46`; factor `≈ 2.8` short |
| **algebraic geometry over `F_p`** | points of a zero-dimensional variety with all `N`-torsion rational | Frobenius trivial at a split prime: no cohomology, Weil and Deligne count nothing | none |
| **incidence / sum–product** | the zero set `Z(T) ⊂ (Z/N)^×` is multiplicatively structured (Galois acts on `(T, k)`) and must contain no long additive progression | Bourgain–Chang-type savings are `p^{−ε}`, the prize needs `2^{−Θ(N)}` | `≈ 11` conditions by compounding |
| **lattice point counting** | ternary vectors are the integer points of the cube `[−1,1]^{N/2}`; B is `#(𝔞_W ∩ cube) ≈ vol/det` for the ideal lattice `𝔞_W` of index `p^{h_o}` | Schmidt–Davenport error terms need `λ_n ≪ 1/n`; an integral lattice has `λ_n ≥ 1`; only Siegel's mean value holds, which is the average over primes | average only |
| **transference / ideal structure** | `λ_1(𝔞_W) ≥ 1/λ_n(𝔞_W^*)`; AM–GM on the ideal | transference loses the dimension; AM–GM is heights | horizon |
| **pigeonhole / differencing** | two ternary vectors agreeing on `m` further coordinates differ by a `{−2..2}`-vector in `𝔞_{W∪W″}` | alphabet doubling cancels the coordinate gain exactly; the chain ends at the trivial bound `p^{N/2−h_o}` | none |
| **moments over directions or primes** | `k`-fold collisions of window vectors | each moment is B for a larger alphabet (spectral §5.99); the second reaches half the counting margin | half of `h_c` |
| **Hecke-orbit / Siegel genericity** | B ⟺ the specific lattice `𝔞_W(p)` is Siegel-generic for the cube; the family `{𝔞_W(p) : p ≡ 1 mod N}` is a Hecke-type orbit, its classes equidistribute in `Cl(Q(ζ_N))` (Chebotarev), and each class has one shape | equidistribution theorems for Hecke orbits are statements about the **set**, never about one point; the set statement is the averaged theorem already proved | average only |

**What a contradiction must use.** The two extremes are theorems: a 2-adic ball of frequencies is a coset of a Galois subgroup, descends to a
subfield and heights finish it; an interval contains no coset of any nontrivial subgroup (for `k < 2h_o ≤ N/2`, `−k` and `k + N/2` leave the
window) and nothing descends. The proof has to use the **carries** that the interval forces between the fibres of `Z[ζ_N]` over `Z[ζ_{2^m}]`, the
Lucas–Kummer structure of the prime above 2, read modulo `p`. That algebra is exact in characteristic zero (the 2-adic lanes) and has no analogue
at the field prime; supplying one is the missing input, and no listed route supplies it.

**Differential geometry: the placement in homogeneous dynamics (2026-10-22) `[D]`.** Scaled to covolume one, the ideal lattice `𝔞_W(p)` is a
point of the locally symmetric space `X_n = SL_n(Z)\SL_n(R)`, `n = N/2`, and the sign sector of B says that the function "number of integer points of
the unit cube in the lattice" takes its Siegel mean value at that point. The ideal lattices of `K = Q(ζ_N)` are the points of the **compact orbits of
the maximal torus** `(K ⊗ R)^×`, one orbit per ideal class, and `𝔞_W(p)` is the canonical point of the orbit of its class; the cube count is not
constant along the orbit (only the roots of unity among the units preserve the cube). Equidistribution of **packets** of torus orbits is Duke's
theorem (quadratic) and Einsiedler–Lindenstrauss–Michel–Venkatesh (cubic), as the discriminant grows; here `K` is fixed and the classes of `𝔞_W(p)`
equidistribute in `Cl(K)` by Chebotarev, which is the averaged theorem. A statement about **one torus orbit**, let alone one point of it, is the hard
case of homogeneous dynamics: unipotent flows have Ratner's theorem, diagonal and torus actions do not, and the Littlewood conjecture is the rank-two
instance. B at the prize is a single-point statement on a single torus orbit in rank `2^{23}`. The flat torus `(R/Z)^n` and the cyclotomic line give
Weyl's criterion, i.e. the Fourier analysis already in the notes; the Cayley graph on `F_p^h` generated by the moment curve of `μ_N` has eigenvalues
the spectra `S(ξ)`, and B is its distinct-generator return probability, the direction-space problem under another name; Arakelov geometry is the
product formula, i.e. heights; the Boolean cube has no Lipschitz structure for the window map. Geometry classifies B; it does not supply the input.

**The Riemann hypothesis: no implication, a precise analogy, two quantitative facts (2026-10-22) `[D]`.**
- *GRH for Dirichlet `L`-functions modulo `p` is silent in the regime.* It controls character sums over intervals `I` with error `O(√|I| log p)`; the
  number of points of a coset `cμ_N` in an arc is `N|I|/p + O(√|I| log p)`, and for `N ≪ √p log p` the error exceeds the subgroup. The `√p` wall for
  small subgroups is not moved by GRH; Bourgain–Glibichuk–Konyagin is unconditional and is all there is.
- *RH over finite fields (Weil, Deligne) controls complete sums; ours are incomplete.* Restricting to `μ_N` can be written as a sum over the `N`
  elements of `μ_N` of complete sums (Gauss sums, hyper-Kloosterman sums), each bounded by Deligne; the trivial sum of `N` such bounds is what remains,
  and the needed `√N` cancellation across the `N` terms is a small-subgroup statement again (spectral note §5.99 for the diagonal-orbit version).
- *GRH for Hecke `L`-functions of `Q(ζ_N)` makes the averaged theorem effective, with error `O(√x polylog)` for primes up to `x`.* At `x = p ≈ 2^{255}`
  that error is `≈ 2^{127.5}`, and the prize's allowance for bad challenges is `ε*p = 2^{127}`: **the deviation of one prize-breaking prime fits inside
  the GRH error term of the prime average.** Even an idealised GRH-effective average cannot exclude a single exceptional prime at the prize scale; the
  prize is set exactly at the square-root scale `ε*p ≈ √p`.
- *The analogy.* B has the logical shape of a **no-exceptional-character statement**. The structured directions (fold-invariant, Landau list) are
  the explicit exceptional terms, like the contribution of an exceptional character; the averaged theorem is the Landau–Page statement that
  exceptional moduli are rare; B at one prime is "no Siegel zero for this modulus", which GRH asserts and nobody proves individually; and the measured
  repulsion of accidents between primes (fold note §6¾, §6⅞) is a Deuring–Heilbronn-type phenomenon. The analogy explains why B is GRH-hard. It is not
  an implication: there is no `L`-function with an Euler product whose zeros encode the bad sets, since the direction sum `Σ_ξ Z_j(ξ)` has no
  multiplicative structure in `ξ`, and B is square-root cancellation in that sum with the exceptional directions removed.

**The Siegel-zero dictionary in torsion and square-root terms (2026-10-22) `[D]`, with the one structural difference.**
Write the partition function of a direction as a characteristic polynomial, `Z(ξ; Y) = Π_{x∈μ_N}(1 + Yψ(f_ξ(x))) = det(1 + Y·U_ξ)`,
`U_ξ = diag(ψ(f_ξ(x)))_{x∈μ_N} ∈ U(N)`. Then:

| Dirichlet / Siegel | torsion / square roots |
|---|---|
| primes `p`, of varying norm | torsion points `x ∈ μ_N`, all of "norm one" (every local factor has degree one) |
| modulus `q`; characters `χ mod q` | level `N`, window `h`; directions `ξ ∈ F_p^h`; in the sign sector, sign vectors `s ∈ {±1}^S` |
| real characters `χ_D`, `χ_D(p) = (D/p)` = whether `D` has a square root mod `p` | sign vectors = the choice of square root `±√y` at each diameter; `Z` real; the odd sector |
| principal character; pole of `ζ` at `s = 1` | `ξ = 0`; the main term `C(N, j)` |
| imprimitive characters induced from `q′ ∣ q` | fold-invariant directions `V_v`, induced from level `N/2^v`: `Z = Z_lower^{2^v}`; their contribution is the structured law |
| `L(s, χ) = Π_p (1 − χ(p)p^{−s})^{−1}` | `Z(ξ; Y) = Π_x (1 + Yψ(f_ξ(x)))`; the "Riemann hypothesis" (zeros on `|Y| = 1`) holds trivially |
| explicit formula `log L = Σ_p Σ_m χ(p)^m p^{−ms}/m` | `log Z = Σ_m (−1)^{m+1} Y^m S(mξ)/m`; the "prime sums" `S(mξ)` are the Galois conjugates of `S(ξ)` |
| `L(1, χ) ≠ 0` for `χ ≠ χ_0` (Dirichlet) | `p_1(T) ≠ 0` over `C` for nonempty pair-free `T` (Lam–Leung, the `±1` basis argument, §5½) |
| Siegel zero: `L(1, χ_D)` archimedean-small | accident: `p_k(T)` `p`-adically small, i.e. `∈ 𝔭`, for `k` in the window |
| class number formula; Siegel's ineffective `L(1, χ_D) ≫ D^{−ε}` | product formula; heights, which reach the horizon and no further |
| Landau–Page: at most one exceptional modulus up to `Q` | the averaged theorem: all but a `2^{−(b−λ)}` fraction of primes |
| GRH: no exceptional zero for this modulus | B at the prize prime |
| Deuring–Heilbronn repulsion | measured repulsion of accidents between primes (fold note §6¾, §6⅞) |
| Katz–Sarnak: `L`-functions ↔ CUE matrices, **repelling** eigenvalues, secular coefficients `O(1)` (`E|Sc_j|² = 1`) | `U_ξ` is diagonal with eigenvalues the values of a polynomial mod `p`: **Poisson** statistics for a generic direction (`E|e_j|² = C(N, j)`), exact multiplicity `2^v` (eigenvalue attraction) for `ξ ∈ V_v` |

The last row is the structural difference and it is the whole difficulty. An `L`-function has repelling zeros, so its coefficients are small
termwise and the hard part is the family average; our "zeros" `ψ(f_ξ(x))` have no repulsion, so a generic direction is subexponential by the
log-normal effect (spectral §5.97) while rare tilted directions carry coefficients of size up to `C(N, j)`, and all the cancellation must come across
the family. In this dictionary B reads: **for primitive real characters (sign vectors on sets that are not antipodally closed), the window
`L`-values `p_k(T)`, `k` odd `≤ 2h_o − 1`, are simultaneously `p`-adically small only at the random rate.** Dirichlet's non-vanishing is the
characteristic-zero statement and is a one-line theorem here; Siegel's ineffective bound is the heights argument and stops at the horizon;
Landau–Page is the prime average and is proved; the individual-modulus statement is B. Nothing in the dictionary is an implication; it is the
reason the problem has the texture of an exceptional-zero problem, with the twist that the exceptional terms (the imprimitive directions) are
known exactly and the conjecture is about the primitive ones.

**Verdict.** B at the prize scale has the logical shape of "this specific large prime is not exceptional": proved on average, supported by every
measurement, out of reach for an individual prime by every current method. The deliverables stand: the conditional theorem with B as the single
hypothesis (§4), the averaged theorem, the proved regimes (§6), the attack (§5).

## 9. A technique: positivity of the odd sector, and B as a Sanov theorem for codes (2026-10-22) `[P]` for the lemma, `[D]`/`[C]` for the programme

**The lemma `[P]`.** For a direction `η` supported on odd frequencies (`g_η(−x) = −g_η(x)`) and real `Y > 0`, pairing `x` with `−x` gives
> `Z(η; Y) = Π_{y∈μ_{N/2}} |1 + Y ψ(g_η(x_y))|² > 0`,
and summing over the `p^{h_o}` odd directions,
> **`Σ_{η odd} Z(η; Y) = p^{h_o} · N_odd(Y)`, `N_odd(Y) = Σ_{A : p_k(A) = 0, k odd ≤ 2h_o−1} Y^{|A|}`,**
a sum of **positive** terms. The antipodally closed sets contribute exactly `(1 + Y²)^{N/2}` to `N_odd`, the direction `η = 0` contributes `(1 + Y)^N`,
and `E_{i.i.d.}[Π_y (1 + Y² + 2Y cos θ_y)] = (1 + Y²)^{N/2}` exactly. (Checked at `N = 16`, `p = 17`, `h_o = 2`: every term real and positive,
the identity exact.) Hence, writing `κ = 2Y/(1 + Y²) ∈ (0, 1]` and `n = N/2`,
> **B_odd ⟺ `Σ_{η ≠ 0} Π_{y} (1 + κ cos(2π g_η(x_y)/p)) ≤ P(N)·p^{h_o}`,**
the **exponential moment of the tilt functional** `L(η) = n^{−1} Σ_y log(1 + κ cos θ_y(η))` over the nonzero odd codewords is at most polynomial;
for i.i.d. phases it is exactly `1`. Since every term is positive, Markov converts this into a large-deviation statement and back:
> `#{η ≠ 0 : L(η) ≥ t} ≤ P(N)·p^{h_o}·e^{−nt}` for all `t ∈ (0, L_max]`,
with no cancellation anywhere. **In the odd sector with doubles, B is a statement about the size of the terms, not their phases.** This sharpens
§7 and spectral §5.97: the cancellation diagnosis is correct for the full complex partition function and for the sign problem conditioned on a
fixed singleton set (the pair-free alphabet `1 + 2Y cos θ` changes sign), and it disappears exactly when the doubles are left free, because
`1 + 2Y cos θ + Y² = |1 + Ye^{iθ}|²`. The same holds on every pure shell: for `ξ ∈ V_v ∖ V_{v+1}`, `Z(ξ; Y) = Z_{N/2^v}(ξ↓; Y)^{2^v}` with `ξ↓` odd, hence real,
hence positive for `v ≥ 1`. Mixed-shell directions are the only complex ones.

**The statement in the language of types.** A codeword `g` of the odd window code `C_o = {Σ_{k odd ≤ 2h_o−1} η_k x^k}` has an empirical value
distribution `ρ_g` on `F_p` (its type), and `Π_y (1 + κ cos θ_y) = exp(n ∫ log(1 + κ cos 2πv/p) dρ_g(v))`. B_odd says
> **the number of codewords of type `ρ` is at most `P(N)` times the fair share `|T_ρ|·|C_o|/p^n`**, for every tilted type `ρ`
(`|T_ρ| ≈ e^{nH(ρ)}` the size of the type class), i.e. **a Sanov theorem for the uniform distribution on `C_o`**: the probability that a random
codeword has type `ρ` is `≤ P(N) e^{−n·KL(ρ ‖ uniform)}`. The `h_o`-wise independence of the code gives the first `h_o` cumulants of `L` exactly
(the i.i.d. values); the MDS property gives the exact weight distribution, i.e. the type of the zero value; the full Sanov statement is the content.
For the **whole field** as evaluation set this is a theorem: the count of permutation polynomials and of polynomials with prescribed value-set
statistics (Konyagin–Pappalardi; Cohen; Wan) is the fair share up to Weil error, via complete character sums. For the subgroup `μ_N` it is B_odd.

**The technique (programme) `[D]`.**
1. *Fold martingale.* A uniform random `j`-set is a nested hypergeometric refinement along the tower (binomial splitting of each multiplicity into
   its two fibres); the window conditions split by shells, and `M_v = Pr[A bad | depth-v quotient]` is a martingale whose increments B predicts.
2. *Per level, the new input is the positive odd sector*: the Sanov statement above for `C_o(N/2^v, h_v)`. It is the one place where the
   difficulty is a pure large deviation of types, provable in principle by the method of types if the type-class intersections of `C_o` are
   controlled.
3. *Independence of the completion.* Given the odd accidents, the even conditions (the lower level) must hold at their random rate. This is the
   residual signed statement; it is a conditional Sanov theorem for the joint type of the odd and even parts, and it is where mixed-shell
   directions, the only complex ones, enter.
4. *The induction closes* at the horizon, where the odd window has one frequency and Sanov is the one-condition theorem.

**Why I believe the Sanov statement.** The exponential moment is exactly `1` for i.i.d. phases; the code matches the i.i.d. cumulants to order `h_o`;
the structured excess lives entirely on lower shells, which the odd sector excludes by construction; the measured maximum tilt over all cosets
(experiment lane, `N` up to `2^{22}`) is the i.i.d. extreme value `1.348√(2 ln(p/N)/N)` with no excess; and the only tilted codewords with a
mechanism (`c·x^{N/2^k}` at depth `k ≥ log₂(1/g)`, §5.97) are imprimitive. The intuition is that a tilted codeword of an RS code on a
subgroup is an unexpectedly short vector of an ideal lattice (§5.999), and ideal lattices of prime norm have no mechanism for short vectors other
than the fold, which the odd sector has removed.

**What a proof would need, and the honest wall.** The method of types needs `#(C_o ∩ T_ρ)` for tilted `ρ`; `h_o`-wise independence controls products
over at most `h_o` coordinates, and a type is a product test over all `n`. Known results that fool product tests with `k`-wise independence lose
`2^{−Θ(k)}`, not `2^{−Θ(n)}`; the exact quantity is the complete weight enumerator at the positive point `z_v = 1 + κ cos(2πv/p)`. So the
programme localises B into one positive counting problem per level, with Konyagin–Pappalardi as the whole-field prototype, and leaves that
problem open for the subgroup. No new inequality is claimed.

### 9.1 Derivations in the positive sector (2026-10-22) `[P]` unless marked

Notation: `n = N/2`, `x_y` the chosen root over `y ∈ μ_n`, `C_o` the odd window code (dimension `h_o`), `κ = 2Y/(1+Y²)`,
`Acc(Y) = Σ_{A not closed, odd sums vanish} Y^{|A|}`, `A_k^{pf} = #{pair-free T, |T| = k, odd sums vanish}`.

**(a) The random count is a lower bound.** Dropping all terms but `η = 0` in the positive sum,
> `N_odd(Y) ≥ (1 + Y)^{2n}/p^{h_o}`, i.e. **`Acc(Y) ≥ (1 + Y)^{2n} p^{−h_o} − (1 + Y²)^n`.**
In the major-arc regime (random count above the closed count) the odd accidents are at least `random − closed`; B_odd says they are at most
`P(N)·random`. **B_odd is two-sided and its lower half is a theorem.** (At `N = 16`, `p = 17`, `Y = 0.7`: `N_odd = 28.47 ≥ 16.84`.) In the tail
regime the bound is vacuous, as it must be. Nothing of the kind holds for the interval window, whose Fourier sum is not positive.

**(b) The exponential moment is `1 + O(κ^{h_o+1})` exactly.** `E_η[Π_y (1 + κ cos θ_y(η))] = Σ_{T pair-free, odd sums vanish} (κ/2)^{|T|} = 1 + Σ_{k>h_o} A_k^{pf} (κ/2)^k`,
since `A_k^{pf} = 0` for `k ≤ h_o` by the Vandermonde in the distinct `y`. The accident generating function is the Taylor remainder of the
positive moment beyond the independence degree, with nonnegative coefficients; the random value of each coefficient is `C(n, k) p^{−h_o}`.

**(c) Galois orbits are Littlewood–Offord.** For a fixed codeword `g` with value vector `(g_y)_y`, summing the positive term over its dilates,
> `Σ_{c∈F_p^×} Π_y (1 + κ cos(2π c g_y/p)) = p·Z_g(κ) − (1 + κ)^n`, `Z_g(κ) = Σ_{(R, ε) : Σ_{y∈R} ε_y g_y = 0} (κ/2)^{|R|}`,
the `κ`-weighted number of **zero-sum signed subsets of the codeword's values** (checked at `N = 16`, `p = 97`). Hence
> **B_odd ⟺ `E_{g ∈ C_o ∖ 0}[Z_g(κ)] ≤ 1 + P(N)·((1 + κ)^n − 1)/p`:**
the value vectors of nonzero odd Reed–Solomon codewords have, on average, no more zero-sum signed subsets than random vectors (for which the
expectation is exactly `1 + ((1+κ)^n − 1)/p`). This is the Littlewood–Offord concentration of the signed sums `Σ ε_y g_y` at `0`, averaged over the
code. The inverse Littlewood–Offord theorem (Tao–Vu) says polynomial concentration `≥ n^{−A}` forces all but `n^{o(1)}` of the values into a generalised
arithmetic progression of rank `O_A(1)` and size `n^{O(A)}`; the exponential concentration `≈ 1/p` that B needs is far below that theory's reach.

**(d) Dual heights: no concentrated codeword.** If a nonzero odd window codeword has all its values represented by integers `|a_y| ≤ L`, then
`α = Σ_y a_y ζ^{e_y} ∈ Z[ζ_N]` is nonzero and lies in the complementary ideal `𝔞_{W^c} = Π_{m odd ∉ W} 𝔭_m`, of norm `p^{n − h_o}`, so
`(nL)^{N/2} ≥ |N(α)| ≥ p^{n−h_o}` and
> **`max_y |a_y| ≥ p^{1 − 2h_o/N}/n`.**
At the prize (`h_o = N/128`, `b = 255`) this is `2^{228}`: no odd window codeword has all its values in an interval of length `2^{229} ≈ p/2^{26}`,
nor, by dilation, in any rank-one progression of that size. (At `N = 16`, `p = 97`, `h_o = 2`: minimum over codewords of the largest value `22`,
bound `3.9`.) This is the dual face of the heights argument and it is tight in the same sense: it reaches arcs of relative length `p^{−2h_o/N}·n^{−1}`
and says nothing about arcs of relative length `½`, which is where tilted codewords live.

**(d′) Dual heights for progressions of bounded rank `[P]`.** Suppose the values of a nonzero odd window codeword all lie in a generalised
arithmetic progression `{Σ_{i≤r} k_i q_i : |k_i| ≤ K_i}` of rank `r`, `q_i ∈ F_p`. Lift the `q_i` to integers and write
`α = Σ_y a_y ζ^{e_y} = Σ_i q̃_i β_i` with `β_i = Σ_y k_{y,i} ζ^{e_y}`, `|σ(β_i)| ≤ nK_i` in every embedding. Then `α ∈ 𝔞_{W^c}` says the reductions
of the `β_i` modulo `𝔞_{W^c}` are `F_p`-dependent, so every `r × r` minor `Δ_M = det(σ_m(β_i))_{i, m∈M}`, `M ⊂ W^c`, lies in `𝔭`. Galois moves
minors to minors, `σ_u(Δ_M) = Δ_{uM}`, so `Δ_M ∈ Π_{u : uM ⊂ W^c} 𝔭_{u^{−1}}`, an ideal of norm at least `p^{n − r h_o}`. If the progression has
genuine rank `r` (the `β_i` are `Q`-independent; otherwise lower `r`), some `Δ_M ≠ 0`, and comparing with `|N(Δ_M)| ≤ (r!·n^r·Π K_i)^n` gives
> **`r!·n^r·Π_i K_i ≥ p^{1 − r h_o/n}`:** no odd window codeword has all its values in a progression of rank `r` and size below `p^{1 − 2rh_o/N}/(r! n^r)`.
At the prize this excludes rank `2` up to size `2^{200}` and ranks up to about `9`; for `r = 1` it is (d). This is the form in which inverse
Littlewood–Offord produces structure (rank `O_A(1)`, size `n^{O(A)}`), so the only obstacle left in (e) is the exceptional-coordinate clause, not
the rank. `[D]` A version of inverse Littlewood–Offord with **no** exceptional coordinates for `n`-term sums of a vector whose entries are the values
of a low-degree polynomial on a subgroup would, with (d′), give polynomial anti-concentration for every odd codeword; the exponential statement
would still be out of reach.

**(e) Where (c) and (d) meet, and the gap between them `[D]`.** If a codeword had polynomial zero-sum concentration, inverse Littlewood–Offord would
put almost all of its values into a small progression, and (d) forbids a codeword with **all** values in a progression of size below `2^{229}`. The
clause "all but `n^{o(1)}`" is exactly what (d) cannot absorb: the few exceptional values can be as large as `p/2` and the norm bound is then empty.
Closing that clause, a version of (d) robust to `n^{o(1)}` exceptional coordinates, would prove polynomial anti-concentration for every odd codeword,
still far from the exponential statement, but the first anti-concentration result on the subgroup beyond the compounding reach. I do not have it.

**(f) The whole-field prototype `[D]`.** For `μ_N` replaced by `F_p^×` the Galois-orbit identity is the same, the Littlewood–Offord average is
controlled by complete sums, and the Sanov statement is the Konyagin–Pappalardi count; (d) becomes vacuous there (`n = p − 1`). The subgroup is
precisely the case where (d) has content and Weil has none.

### 9.2 The knife-edge at conductor 512: heights plus one 2-adic bit (2026-10-22) `[P]`

Setting: `d` a 2-power conductor, `W` **any** set of `h_o` odd frequencies modulo `d` (interval or not), `p ≡ 1 mod d`, `𝔞_W = Π_{k∈W} 𝔭_k ⊂ Z[ζ_d]`
of norm `p^{h_o}`, degree `φ = d/2`. A pair-free set `T` is a ternary vector `x` of weight `s ≤ d/2` with Parseval `Σ_σ |σ(x)|² = φ·s`.

**Theorem (heights to the full section).** If `x ∈ 𝔞_W` is nonzero then AM–GM gives `s ≥ p^{4h_o/d}`. Hence, whenever
> **`p^{4h_o/d} ≥ d/2`**, i.e. `h_o·b ≥ (d/4)·log₂(d/2)`,
the only possible ternary vectors in `𝔞_W` are the **full sections** (`s = d/2`, every diameter a singleton), and these are excluded by the
prime above 2: a full section `x = Σ_{e<d/2} s_e ζ^e` satisfies `x ≡ Σ_{e<d/2} ζ^e = 2/(1−ζ) mod 2`, so `v_{(1−ζ)}(x) = φ − 1` exactly and
`N(x) ≥ 2^{φ−1} p^{h_o} > (d/2)^{φ/2} ≥ N(x)`, a contradiction. **So `𝔞_W` contains no nonzero ternary vector: no nonempty pair-free subset of
`μ_d ⊂ F_p` has vanishing power sums at the frequencies in `W`.** (Checked at `d = 32`, `h_o = 1`: at `p = 97` the count is `443 776`, the random
value; at the first prime `≡ 1 mod 32` above `2^{32}`, where the theorem applies, the count is `0`.)

**At the prize ratio** `h_o = d/128` the condition reads `p^{1/32} ≥ d/2`, i.e. **`d ≤ 2^{b/32 + 1}`**: conductor `512` for `b ≥ 256`, conductor `256` for
`b = 255`. For any 256-bit prime with `μ_{512} ⊂ F_p` the odd prize-ratio window at conductor 512 is therefore **proved empty**, interval or ball alike.
At BLS12-381 (`b = 254.86`) the bound is `p^{1/32} = 249.7`, and weights `250` to `255` survive AM–GM by at most `3.9` bits.

**What survives forces principality.** For a surviving `x` (weight `250 ≤ s ≤ 255` at the prize prime), `N(x) = p^4·m` with `m ≤ 2^{3.9} < 15`, so
`(x) = 𝔞_W·𝔟` with `N(𝔟) = m < 15`; the only ideals of `Z[ζ_512]` of norm below `7681 = 15·2^9 + 1` are the powers of `(1−ζ)` (an odd `ℓ` has
residue degree `ord_{512}(ℓ)`, so norm `≥ min(7681, 3^{128})`). Hence
> **a ternary vector in `𝔞_W` at conductor 512 at the prize prime exists only if `𝔞_W·(1−ζ)^j` is principal for some `j ≤ 3`, with a generator whose
> conjugates are nearly balanced (AM–GM defect `≤ 3.9` bits over 256 embeddings).**
In class-group terms `𝔞_W = 𝔭^{θ_W}`, `θ_W = Σ_{k∈W} σ_k^{−1} ∈ Z[G]`, `G = (Z/512)^×`. If `θ_W` lies in the Stickelberger ideal `S` (modulo the norm
element), `𝔞_W` is principal for **every** prime, with a generator that is a product of Jacobi sums (whose prime factorisations are the carry sets
`{t : {at/d} + {bt/d} ≥ 1}`); if not, `𝔞_W` is principal only when the class of `𝔭` lies in a proper subgroup of `Cl⁻`, which for one prime is a
class-group statement we cannot decide. Membership of `θ_W` in `S` is a finite integer-lattice question in `Z^{256}` (experiment request below).
Either way the first open ball-free instance at the prize ratio is now: *a near-balanced ternary generator of `𝔞_{1,3,5,7}(1−ζ)^j` in `Z[ζ_512]`
at `r`*, and for every 256-bit prime the instance is closed.

**Reading.** The heights regime for the odd window ends exactly at `d = 2^{b/32+1}`, the full section is always one 2-adic bit beyond its edge, and
the first conductor past the edge reduces to principality of a product of four conjugate primes. Past that, at conductor 1024 and beyond, the AM–GM
slack is hundreds of bits and no principality conclusion follows; that is where B proper begins.

### 9.3 At the edge: the balanced generator and the near-perfect-sequence form (2026-10-22) `[P]` + `[D]`

Continuing §9.2 at conductor 512, `W = {1, 3, 5, 7}`, prize prime, surviving weights `250 ≤ s ≤ 255`.

- **The unit argument (`j = 0`) `[P]`.** If `𝔞_W = (γ)` with `|σ(γ)|²` constant (`= p^{1/32}`), a ternary `x ∈ 𝔞_W` of weight `s` is `x = γu` with `u` a unit and
  `|σ(u)|² = |σ(x)|²/p^{1/32}`; Parseval and the defect bound force all `|σ(u)|` within about `1 %` of `1`, so the Mahler measure of `u` is below
  `e^{3}`, while Amoroso–Dvornicich gives `M(u) ≥ e^{256·(log 5)/12} = e^{34}` for a non-torsion unit of an abelian field. Hence `u` is a root of unity and
  **the ternary vector, if it exists, is the balanced generator of `𝔞_W` up to a root of unity**: one explicit element, uncomputable at `r` (it is a
  product of Jacobi sums over `F_r`), whose coordinates in the power basis would have to be `0, ±1`. For `j ≥ 1` the factor `(1−ζ)^j` destroys balance and
  the unit `u` must compensate it; whether `(1−ζ)^j` has a nearly balanced generator is a question about the torsion point `Log(1−ζ)` modulo the log-unit
  lattice (its order divides 256), not settled here.
- **The prime-free form `[P]` for the identity.** `Σ_{k odd} |σ_k(x)|⁴ = 256·Σ_τ C(τ)²` with `C` the negaperiodic autocorrelation of the ternary
  sequence `x` (`C(0) = s`). To second order the AM–GM defect is `(128/(s² ln 2))·Σ_{τ≠0} C(τ)²`, so a ternary vector in `𝔞_W` would be a ternary
  sequence of length 256, weight `≥ 250`, with `Σ_{τ≠0} C(τ)² ≲ 1350`: RMS negaperiodic autocorrelation about `2.3` at nonzero shifts. **A lower bound
  `Σ_{τ≠0} C(τ)² > 1400` for all such sequences would close conductor 512 at every prime whose AM–GM slack is below the corresponding defect, the prize
  prime included, with no class group involved.** This is a relaxed Ryser (circulant-Hadamard) problem in the negaperiodic, non-self-conjugate setting
  (`p ≡ 1 mod 512` is never self-conjugate), the classically hardest case; the exact perfect case is excluded for binary sequences of length `> 2`, the
  relaxed ternary case with up to six zeros is open to my knowledge.
- **How to continue (assessment).** Induction along the tower is exact bookkeeping and cannot cross the edge `N_v = 2^{b/32+1}`, because the per-level
  input is scale-invariant. Contradiction works exactly to the edge and reduces the edge to (i) non-principality of `𝔞_W(1−ζ)^j`, `j ≤ 3`, or (ii) the
  flatness lemma above. Beyond the edge (conductor 1024, slack 264 bits) nothing in the toolkit applies; that is B proper, localised by §9 to the
  exceptional-coordinate clause of inverse Littlewood–Offord. Recommended: close the edge, by (ii) if a field-descent argument can be made to work in the
  non-self-conjugate case, else by (i) through the Stickelberger test; then the conditional theorem is the deliverable above the edge.

### 9.4 The edge, corrected and sharpened; and what is above it (2026-10-22) `[P]` unless marked

**Two corrections to §9.3 `[X]`.**
- *No balanced generator exists.* A balanced element `γ` (all `|σ(γ)|²` equal) has `γγ̄ = c ∈ Z`, so `N(γ) = c^{128}` is a 128th power; `𝔞_W(1−ζ)^j` has
  norm `p^4·2^j`, never a 128th power. The bullet "if `𝔞_W = (γ)` with `γ` balanced" is vacuous, and the unit argument built on it proves nothing.
  (Gauss and Jacobi sums are balanced, which is exactly why they generate products of about `128` conjugate primes, never four.)
- *The Stickelberger test is decided by weight, and the answer is no.* Every element of the Stickelberger ideal of `Q(ζ_{512})` has coefficient sum
  divisible by `128 = φ/2` (`θ_c = (c − σ_c)θ` has sum `128(c − 1)`, `512θ` has sum `128·512`; checked for `c = 3, 5, 7, 9, 255`), and the norm element
  has sum `256`; the window indicator `θ_W` has sum `4`. So `θ_W ∉ S + Z·norm`: `𝔞_W = 𝔭^{θ_W}` is **not** principal for every prime, only for those `𝔭`
  whose class lies in the proper subgroup `ker(θ_W) ⊂ Cl⁻`. Experiment item 10 of the spectral note is therefore resolved without computation.
- *The defect factor.* The AM–GM defect is `D(x) = 2·log₂(s^{128}/N(x))`, twice the slack quoted in §9.3, so the autocorrelation thresholds there are low
  by a factor two. Correct table below.

**The edge at the prize prime, exactly.** `x ∈ 𝔞_W(1−ζ)^j` ternary of weight `s`, `N(x) = p^4 2^j`. Parity: `x ≡ s mod (1−ζ)`, so `s` even ⟺ `j ≥ 1`.
Slack: `D(x) = 2(128 log₂ s − 4b) − 2j ≥ 0`. The full section `s = 256` is excluded by `v_{(1−ζ)} = 255`. What remains, with the second-order
autocorrelation threshold `Σ_{τ≠0} C(τ)² ≲ D·ln 2·s²/128`:

| `(s, j)` | `D` (bits) | `Σ_{τ≠0} C(τ)² ≲` | RMS `|C(τ)|` |
|---|---|---|---|
| (251, 0) | 1.86 | 634 | 1.6 |
| (252, 1) | 1.33 | 456 | 1.3 |
| (253, 0) | 4.79 | 1660 | 2.6 |
| (254, 1) / (254, 2) / (254, 3) | 4.25 / 2.25 / 0.25 | 1484 / 785 / 86 | 2.4 / 1.8 / 0.6 |
| (255, 0) | 7.70 | 2711 | 3.3 |

`s = 250` is excluded outright (even, so `j ≥ 1`, but `D(250, 1) < 0`). Every surviving case requires **`𝔞_W` principal at `r`**, i.e. `[𝔭_r] ∈ ker(θ_W)`, a
class-group coincidence of heuristic probability `1/|θ_W·Cl⁻|`, and in addition a generator of defect at most `7.7` bits, a near-odd-perfect ternary
sequence of length 256 (binary parity: for a `±1` sequence `C(τ) ≡ 2 mod 4` at odd `τ`, giving `Σ ≥ 512`; with zeros this constraint disappears). So:
> **cube emptiness at `(512, {1,3,5,7}, r)` holds unless `𝔞_W` is principal at `r` with a near-flat ternary generator; for every 256-bit prime it holds
> unconditionally (§9.2); deciding principality at `r` is a class-group computation in degree 256 that is out of reach.**

**Above the edge.** Fix the prize ratio `h_o = N_v/128` and let the conductor grow.
- *AM–GM is scale-invariant and the cube is not.* The bound `s ≥ p^{4h_o/N_v} = p^{1/32} ≈ 250` does not move; the cube's circumradius² `N_v/2` grows. The
  required improvement over AM–GM is a factor `N_v/500` in norm²: `2` at conductor 1024, `4` at 2048, `3·10^4` at the prize conductor. The Gaussian
  heuristic for `λ_1(𝔞_W)²` is `≈ 7N_v`, so B_odd says `λ_1 ≥ GH/3.7` for the ideal lattice, a weak SVP lower bound that no theorem provides.
- *Archimedean information dies at about conductor 1600.* Excluding a ternary `x` by its norm needs AM–GM defect `≥ (N_v/4) log₂(N_v/500)`, i.e.
  geometric-mean spectral flatness `≤ √(500/N_v)`. Random ternary sequences have geometric-mean flatness `e^{−γ} ≈ 0.56`, so for `N_v > 1600` **typical**
  ternary vectors have norm above `p^{h_o}` and nothing archimedean can exclude them. What excludes them must be the arrangement of their zeros among
  the conjugate primes, i.e. `p`-adic structure, which is B.
- *The class-group framing and its margin.* A ternary `x ∈ 𝔞_W` has `(x) = 𝔞_W 𝔟` with `N(𝔟) = N(x)/p^{h_o} ≤ 2^{slack}`, slack `(N_v/4) log₂(N_v/500)`
  bits (`264` at 1024). So B_odd(`N_v`) says no smooth twist `𝔞_W 𝔟` of that size is principal with a ternary generator. The number of ideals of norm
  `≤ 2^{slack}` against `h⁻(Q(ζ_{N_v}))` (about `2^{420}` at 1024) gives a heuristic margin of order `150` bits at conductor 1024, shrinking with the
  conductor and gone at the prize conductor, where smooth ideals cover every class; there only the ternary-generator condition remains, which is
  Siegel-type equidistribution of the ternary cube across the Arakelov class group, not a counting statement.
- *Field size does not move the ratio.* Heights cover `g ≥ log₂(N/2)/(2b)` and the structured threshold is `g* = c*(ρ)/(2(b−λ))`; their ratio
  `log₂(N/2)/c*(ρ) ≈ 6` at `N = 2^{24}`, rate ½, is independent of `b`. A larger field raises the edge conductor `2^{b/32+1}` but not the fraction of the
  margin that heights control.

**How to work with it `[D]`.** Below the edge: theorems (§9.2). At the edge: the residual is one class-group statement; the honest options are to
leave it as the single named coincidence or to attack principality of `𝔭^{θ_W}` for `θ_W` of weight 4 by the Iwasawa-module structure of `Cl⁻`, which would
settle it for all primes if `θ_W·Cl⁻` could be shown to be all of `Cl⁻`-sized, i.e. if the kernel is small. Above the edge: the problem is `p`-adic and
Siegel-type, and the conditional theorem is the deliverable; the one quantitative handle is the class-group margin, which is a heuristic, not a proof.

### 9.5 Above the edge: the `p`-adic and Siegel-type structures, derived (2026-10-22) `[P]` unless marked

Objects: conductor `N_v = 2^v`, window `W` of `h_o` odd frequencies, `𝔞_W^{(v)} = Π_{k∈W} 𝔭_k^{(v)} ⊂ Z[ζ_{2^v}]`, ternary `x` of weight `s`.

**(a) The window ideals form a norm-compatible tower, and the relative norm is the Pell form.** `Gal(Q(ζ_{2N})/Q(ζ_N)) = {1, ζ ↦ −ζ}`, and the
degree-one prime `𝔭_k^{(N)}` splits into `𝔭_k^{(2N)}, 𝔭_{k+N}^{(2N)}`, each of relative norm `𝔭_k^{(N)}`. For an interval `W` with `2h_o ≤ N/2`
(no wrap), `N_{2N→N}(𝔞_W^{(2N)}) = 𝔞_W^{(N)}` with the **same** `W`. For `x = E(ζ²) + ζ·O(ζ²)`,
> `N_{2N→N}(x) = x(ζ)x(−ζ) = E(Y)² − Y·O(Y)²`, `Y = ζ²`,
the Pell form of §5.95, with coefficients bounded by `s`. So **a ternary vector in `𝔞_W` at conductor `2N` descends to a small-coefficient vector
(entries `≤ s`) in `𝔞_W` at conductor `N`**, same window. Checked at `p = 193`, conductors 64 → 32, `W = {1}` and `{1, 3}`: all relative norms land in
the lower window ideal, entries `≤ 15`. The descent amplifies the alphabet (ternary → `[−s, s]`), so heights at the lower level gain nothing (the
product formula is level-independent), and the descended statement is B for a larger alphabet, the circularity of the moment method in tower form.
In the limit the classes `[𝔞_W^{(v)}] = θ_W·[𝔭^{(v)}]` form a norm-compatible element of the Iwasawa module `X⁻ = lim Cl_v^−` of the cyclotomic
`Z_2`-tower, and `θ_W ∉ S` by weight (§9.4), so `θ_W·X⁻ ≠ 0` unless `Ann(X⁻)` is strictly larger than the Stickelberger ideal, which the main
conjecture (Mazur–Wiles) makes unlikely at the level of characteristic ideals `[D]`.

**(b) The arrangement statement, three ways.** Let `Z(x) = {k odd : σ_k(x) ∈ 𝔭}` be the support of the divisor of `x` on the Galois orbit of `𝔭`.
- *Runs.* Heights give `|Z(x)| ≤ N log₂ s/(4b)` (density `≤ 1/23` at the prize). B_odd says **`Z(x)` contains no run `{k, k+2, …, k+2h_o−2}` of
  `h_o` consecutive odd frequencies**, i.e. the complement of `Z(x)` has no gap of length `N/128` among the odd frequencies. A random set of density
  `1/23` has runs of length `O(log N)`; the structured sets (fold-closed) have `Z ⊇` a whole shell. The statement is about arrangement, which the
  archimedean side cannot see.
- *`q`-Pochhammer.* In `F_p[X]`, `Λ_W(X) = Π_{j<h_o} (X − ω̄·β^j)`, `β = ω̄²` of order `N/2`: the window polynomial is a **`q`-shifted factorial at
  `q = β`**, its coefficients are Gaussian binomials `[h_o choose i]_β` up to monomials, and B_odd says no nonzero ternary polynomial of degree
  `< N/2` is divisible by it. The `q`-Lucas theorem at roots of unity is the fold law in this language; for `h_o < N/2` it does not reduce `Λ_W`.
- *`p`-adic non-vanishing.* With `ω` the Teichmüller lift, B_odd says: for ternary `v ≠ 0`, the `h_o` `p`-adic integers `Σ_e v_e ω^{ke}`, `k ∈ W`, are
  not all in `pZ_p`. This is a `p`-adic non-vanishing statement for **additive** combinations of roots of unity with coefficients `0, ±1`. The
  theory of `p`-adic linear forms (Yu) concerns multiplicative combinations `α_1^{b_1}⋯α_n^{b_n} − 1`; for additive sums of roots of unity the only
  known `p`-adic input is the norm bound, i.e. heights, which reach the edge and stop.

**(c) Siegel-type: what averaging can and cannot do `[D]`.** The ideal lattices of a fixed field lie on a finite union of compact torus orbits
(one per ideal class; the Arakelov class is the position on the orbit) in the space of lattices `SL_{N/2}(Z)\SL_{N/2}(R)`: a submanifold of
dimension about `N/4` inside a space of dimension about `N²/8`. Siegel genericity in the usual sense is therefore meaningless for them, and the three
averages that exist are: over the **torus orbit** (the Littlewood-type case, no theorem), over the **class group** at fixed field (Chebotarev in `p`,
which is the proved prime average), and over **fields** (Duke, ELMV, which needs the discriminant to grow and does not apply). For the specific
lattice `𝔞_W(r)` no average applies. The compact phase torus `U(1)^{N/4}` preserves the canonical norm but not the coefficient cube, so even the
phase average of the cube count is a different quantity from the lattice-point count.

**(d) What is left to work with above the edge `[D]`.** The arrangement statement (b) has one algebraic handle: the Iwasawa module. If `θ_W` acts with
small kernel on `Cl_v^−` for the relevant levels, then `𝔞_W` is non-principal for all primes outside a small subgroup, and the edge instance becomes
"is `[𝔭_r]` in that small kernel", which is still a per-prime class-group statement. For one prime nothing decides it short of the Hilbert class field.
Above the edge the ternary condition itself is needed and the lattice is one point on one torus orbit. **Conclusion: the `p`-adic and Siegel-type
structures above the edge are fully named, each reduces either to the prime average or to the arrangement statement, and none supplies the
arrangement.** The conditional theorem stands as the deliverable there.

### 9.6 Ultrametricity, equidistribution, and where the problem sits in the tree of primes (2026-10-22) `[P]` for the fence, `[D]` for the reading

**Two trees.** The fold tower `μ_N → μ_{N/2} → ⋯ → μ_1` is the 2-adic tree of the problem (the place above 2: Lucas–Kummer carries, exact). Every
odd prime `ℓ` attaches to it at its **rung** `r(ℓ) = v_2(ℓ − 1)` (for `ℓ ≡ 3 mod 4`, `v_2(ℓ + 1)` with the mirror): Frobenius `x ↦ x^ℓ` is
multiplication by `ℓ` on exponents, its orbits on `μ_N` are the fold fibres over level `2^{r}`, the primes above `ℓ` in `Q(ζ_N)` number `2^{r−1}` with
residue degree `f = N/2^{r}` (`r < n`), and `F_ℓ ∩ μ_N = μ_{2^r}`: the levels `≤ r` of the fold tree are rational at `ℓ`, the levels above are not.
The field prime `p` has `r(p) ≥ n` (`32` for BLS12-381): it attaches at the leaves, every level is rational, Frobenius is trivial.

**Does ultrametricity give equidistribution? No; it gives rigidity where the two trees are aligned, and nothing where they are not.**
- At the place above 2, the valuations of window entries are determined by carries (Lucas, Kummer): exact, not random.
- At a prime of rung `r < n`, the window conditions live in `F_{ℓ^f}` and the Frobenius descent law (fold note §6⅞, exact) gives the accident rate
  `ℓ^{−d}` for sets of Frobenius period `d`, an **exact structured deviation** from the naive `ℓ^{−f}`: the `ℓ`-adic tree, through Frobenius, reproduces
  the fold tree from rung `r` up, and equidistribution fails in a computable way.
- At the field prime, rung `≥ n`, the Frobenius orbit of a point is the point: the residue field contains the whole fold tree as rational points, the
  `p`-adic tree (Teichmüller digits of `ω^k`) carries no information about the arrangement of the `N/2` conjugate primes among the Galois group, and the
  residues `V(ω̄^k)` have no ultrametric structure in `k`. Equidistribution there is a sum-product question, not an ultrametric one.

**The fence in the tree of primes `[P]`.** For a ternary element `V` of weight `s`, heights give `|N(V)| ≤ s^{N/4}`, so a prime above `ℓ` of rung `r`
can divide `V` only if its norm fits: `ℓ^{N/2^r} ≤ s^{N/4}`, i.e.
> **`log₂ ℓ ≤ 2^{r−2}·log₂ s`.**
`[X]` (2026-10-22, §9.8) This fence is not sharp: the primes above a rung-`r` prime are **extended** from `Q(ζ_{2^r})` (inert in the rest of
the tower), so divisibility descends fibrewise and the relevant weight is that of a fibre, `≤ 2^{r−1}`, not `s`. The sharp fence is
`log₂ ℓ ≤ (r−1)·2^{r−2}`, independent of `N` and `s`; see §9.8. At 255 bits the fence is between rungs 7 and 8, not 5 and 6.
At `s = N/4 = 2^{22}` the allowance is `22, 44, 88, 176, 352, …` bits at rungs `2, 3, 4, 5, 6, …`. **For 255-bit primes the fence is between rungs 5
and 6**: no 255-bit prime `≡ 1 mod 32` but `≢ 1 mod 64` divides any ternary element of weight `≤ 2^{22}`, while primes `≡ 1 mod 64` can. By
Chebotarev, primes at rung `≥ r` have density `2^{1−r}`, so the accident-capable 255-bit primes are a `1/32` fraction, and the field prime sits far
below the fence (rung `32`). Small primes sit above their rung's fence only when `ℓ ≤ s^{2^{r−2}}`: this is the fold note's "sporadics are small-prime
coincidences" with the exponent made explicit.

**Where the problem sits.** The divisor of `V_T` is one object spread over the tree: its total mass is capped by the archimedean size (product
formula), each prime point at rung `r` costs `(N/2^r) log ℓ`, low rungs are expensive and host accidents only for small `ℓ`, and the leaves (`r ≥ n`)
host them cheaply, at most `N log₂ s/(4b) ≈ N/46` points per element. **The averaged theorem is the statement about the ensemble of leaves**
(Chebotarev over primes of rung `≥ n`, Poisson statistics measured); the mass law of the fold note is the Euler product over rungs, truncated at
rung `log₂ N` with geometric error. **B is the statement about one leaf**: that its `N/2` cheap prime points, which the budget allows in number,
are not arranged in an interval of length `N/128`. Nothing in the tree above the leaf constrains the arrangement at the leaf: the lower rungs are
explained by the fold, the leaves are mutually independent in every proved sense, and the one leaf we need has no Frobenius, no descent, and no
ultrametric handle. That is the precise location of the conjecture: at a leaf of the prime tree, below the fence, in the arrangement variable.

### 9.7 At the leaf: the arrangement variable disappears in the tail, and the leaf problem is a quantitative uncertainty principle over `F_p` (2026-10-22) `[P]` unless marked

**The reduction `[P]`.** For a pair-free ternary `T` let `ν(T) = |Z(T)| = #{k odd : p_k(T) ≡ 0 mod p}`, the number of odd-frequency zeros of the
`F_p`-DFT of `1_T − 1_{−T}`, and `ν(N, p) = max_T ν(T)` over nonzero pair-free `T`. If `ν(N_v, p) < h_o,v = N_v/128` at a level, then no non-closed set
satisfies the odd window there, so the shell recursion is **exact**: `𝒩(p; N_v, j, h_v) = 𝒩(p; N_v/2, j/2, ⌊h_v/2⌋)`. Hence
> **if `ν(N_v, p) < N_v/128` for every level `N_v ≤ N`, then `𝒩(p; N, j, h)` equals its characteristic-zero value (the fold-closed sets) exactly, and
> B holds at the prize ratio with no error term and no independence hypothesis.**
In the tail regime the window shape, the runs, the dilates and the interval structure all drop out; what remains is one Galois-invariant number per
level, the maximal number of conjugate primes above `p` dividing a ternary sum of roots of unity. The arrangement variable was the right description
of the major-arc regime (counting bad sets above one); at the prize ratio every level is in the tail and the problem is a size statement after all.

**The three values of `ν`.**
| | `ν(N, p)` | at `b = 255`, `N = 2^{24}`, `s = N/4` |
|---|---|---|
| over `C` | `0` (Lam–Leung) | `0` |
| heights (Parseval, AM–GM) | `≤ N log₂ s / (4b)` | `N/46` |
| random model (where `#T·C(N/2, m)p^{−m} ≈ 1`) | `≈ 0.8 N/b` | `N/320` |
| needed for B at the prize ratio | `< 2N/b` (`= N/128`, since `c*/(4(b−λ)) ≈ 2/b`) | `N/128` |
Exhaustive at `N = 16`: `ν = 2, 1, 0, 0, 0` at `p = 17, 97, 257, 7681, 65537`, each at or below the heights value, zero once `b ≥ 8`.

**The conjecture in this form.** **(U)** For every 2-power `N`, every prime `p ≡ 1 mod N` with `b = log₂ p`, and every nonzero pair-free ternary `T ⊂ μ_N`:
`ν(T) < 2N/b`. Equivalently: *the `F_p`-DFT of a `±1/0` pair-free vector of length `N` has fewer than `2N/log₂ p` zeros among the odd frequencies.*
(U) at all levels implies B at the prize ratio exactly. Heights prove (U) when `N log₂(N/2)/(4b) < 2N/b`, i.e. `log₂(N/2) < 8`, **conductor `≤ 256`**;
at conductor 512 the heights value is `4.0` against the threshold `4.01` (the knife-edge of §9.2), and from 1024 on (U) is open. The random model
has a factor `2.5` of room. (U) is the uncertainty principle of the problem: over `C` a pair-free ternary vector has no odd-frequency zeros at all;
over `F_p` with `N | p − 1` the Vandermonde minors can vanish, intervals of zeros are bounded by MDS (`< 2s` consecutive), coset indicators reach
`N − w` zeros but are excluded by pair-freeness, and the truth for pair-free ternary vectors sits between `N/320` and `N/46`.

**The ramification form `[P]`.** With `φ_T(X) = Π_{x∈T}(1 − xX)/(1 + xX)`, a rational function of degree `s` with `φ_T(−X) = 1/φ_T(X)`,
`log φ_T = −2Σ_{k odd} p_k(T) X^k/k`, so the number of leading vanishing odd power sums is `(e_0 − 1)/2` with `e_0` the ramification index of
`φ_T` at `X = 0` over the value `1`; over `C`, `e_0 = 1`. Riemann–Hurwitz gives total ramification `2s − 2`; B for the interval from `1` says the
fibre over `1` carries less than `1/32` of it at the single point `0`, modulo `p`. The ideals `I_m(T) = (p_1, p_3, …, p_{2m−1})(T)` increase with `m` from
`(p_1(T))`, of norm `≤ s^{N/4}`, to the full odd window, where the ideal is a power of `(1−ζ)`: no odd prime divides all odd power sums of a pair-free
set (the `±1`-vector argument works modulo every odd prime). B interpolates between these two exact endpoints.

**What is tractable here `[D]`.** (U) is a statement about one integer-valued function of `T`, invariant under Galois and rotation, with proved
value at conductors `≤ 256`, a measured value at tiny conductors, and a clean random prediction. The lane can measure `ν(N, p)` exhaustively at
`N = 32` and by search at `N = 64, 128` over many primes to find the constant in `ν ≈ cN/b` and whether it ever exceeds the random value; that is the
first time the leaf problem has a single number to compare. On the proof side the target is any improvement of the heights bound on the number of
conjugate primes dividing `p_1(T)` by a factor `2.8`, which cannot come from the archimedean size of `p_1(T)` alone (it is tight for typical `T`) and
must use that the divisor's points are all **degree-one primes above the same `p`**: `Π_{k∈Z}𝔭_k | p_1(T)` with `|Z| = m` means `p_1(T) ∈ 𝔞_Z`, and
the question is whether `𝔞_Z` for `|Z| ≥ 2N/b` can contain a ternary element at all, for any `Z`. This is cube emptiness for every window of size
`2N/b`, the union over `C(N/2, 2N/b)` windows of the statements of §9.2; the random model says the union has `2^{−1.2N}` expected members.

### 9.8 (U) across the tree: it is not a property of the split prime; what the split prime alone has is the interval (2026-10-22) `[P]` unless marked

**Non-split primes have only ball windows.** For `ℓ` of rung `r < n` (`ℓ ≡ 1 mod 2^r`, `≢ mod 2^{r+1}`), `⟨ℓ⟩ = U_r = {k ≡ 1 mod 2^r}` in `G = (Z/N)^×`,
the primes above `ℓ` in `Q(ζ_N)` are indexed by `G/U_r`, and `σ_k(V) ∈ 𝔩_c ⟺ k ∈ cU_r`: the zero set of `V_T` at `ℓ` is a union of cosets of the
ball subgroup. **A non-split prime cannot see an interval; its only windows are balls.** Moreover `ℓ` splits completely in `Q(ζ_{2^r})` into the
degree-one primes `𝔮_c`, each inert up the rest of the tower, so `𝔩_c = 𝔮_c O_N` and, by the basis `{ζ^e : e < N/2^r}` over `Z[ζ_{2^r}]`,
> `V_T ∈ 𝔩_c ⟺ every fibre sum `c_e = ζ^{−e}Σ_{x∈T∩ζ^eμ_{2^r}} x ∈ Z[ζ_{2^r}]` lies in `𝔮_c`,`
a pair-free sum of `2^r`-th roots of unity of weight `≤ 2^{r−1}` lying in a degree-one prime of norm `ℓ`. So **"`𝔩 ∤ V_T` for all pair-free
`T ⊂ μ_N`" is exactly the one-condition statement at conductor `2^r` for the prime `ℓ`, which is a leaf prime of conductor `2^r`.** The tree of primes
of conductor `N` is self-similar: its rung-`r` primes are the leaves of conductor `2^r`, and the statement at rung `r` is the leaf statement there.
Pair-free sets also have full Frobenius period at every rung (their Frobenius orbits are maximal), so the descent law's enhancement never applies
to them: there is no structured excess at non-split primes beyond the fold.

**The fence, corrected `[P]`.** Heights at conductor `2^r`: `|N(c_e)| ≤ (2^{r−1})^{2^{r−2}}`, so a rung-`r` prime can divide a ternary `V_T` only if
> **`log₂ ℓ ≤ (r−1)·2^{r−2}`:** `1, 4, 12, 32, 80, 192, 448, 1024, 2304` bits at rungs `2..10`.
Checked exactly at `N = 16` for `ℓ = 5, 13, 29, 37` (rung 2, fence 1 bit): no pair-free `T` has `V_T` in a prime above `ℓ`, via the relative norm to
`Z[i]`. So the "random count" `3^{N/2}/ℓ^{N/4}` of §9.6-style reasoning is wrong for non-split primes: the descent forces structure, and e.g. `ℓ = 5`
is accident-free although that count is exponentially large. For 255-bit primes: **rungs `≤ 7` are accident-free for every ternary element; rung 8
is the open tail (the conductor-256 instance of §5.9999); rungs `≥ 9` are major-arc at a single prime** (conductor-512 one-condition problem,
`3^{256}/2^{255} ≈ 2^{151}` accidents expected), as is the leaf.

**(U) across the tree.** For the leaf prime of conductor `2^r`, (U) reads `ν < 2·2^r/b`, heights give `ν ≤ (2^r/4)(r−1)/b`, so
> **heights prove (U) at conductor `2^r` for every prime, for all `r ≤ 9`;** the ratio heights/needed is `(r−1)/8`: `1` at conductor 512, `1.125`
> at 1024, `2.75` at `2^{24}`.
For a rung-`r` prime `ℓ` of conductor `N` the same statement bounds the number `m` of primes above `ℓ` dividing `V_T`: `m ≤ (r−1)2^{r−2}/log₂ ℓ`,
and (U) asks `m < 2^{r+1}/log₂ ℓ`; these agree for `r ≤ 9`. **The first open instance of (U) in the prize tree is rung 10:** a 255-bit prime
`ℓ ≡ 1 mod 1024`, `≢ mod 2048`, with heights allowing `9` of its `512` primes to divide a pair-free sum of 1024th roots of unity and (U) requiring at
most `8`; the slack is `9` bits, the weight must exceed `ℓ^{9/256} ≈ 499` of `512`, the full section is excluded by the 2-adic bit, and the survivors
force `𝔞_Z (1−ζ)^j` principal for a 9-set `Z` of conjugate primes, `j ≤ 9` (the only ideals of norm below `12289 = 12·1024+1` are powers of `(1−ζ)`):
the same shape as the B knife-edge of §9.2–9.4, one conductor higher.

**So: is (U) a property of the split prime?** No. (U) is a property of pairs (conductor, leaf prime of that conductor), self-similar down the tree,
proved by heights for conductors `≤ 512` at every prime, with difficulty ratio `(r−1)/8` growing with the conductor. **What is special to the fully
split prime is not (U) but the existence of windows that are not balls.** Every non-split prime is forced into a ball window, which descends to its
rung and is governed there by (U) at that conductor; the field prime, split to the top, is the only place where the Reed–Solomon interval window
can be imposed, and the interval does not descend. (U) at the leaf implies B at the prize ratio (§9.7); the interval enters only through the
knife-edge correction (`ν ≤ h_o − 1` versus `ν ≤ h_o`) and through nothing else.

**Consequences.** If B holds: a Sanov theorem for Reed–Solomon codes on 2-power subgroups, hence value-set statistics of odd polynomials on `μ_N`
at exponential precision, equidistribution of ternary vectors modulo the interval ideals, a sum-product statement for 2-power subgroups at
exponential strength, the prize's safety half, and FRI soundness up to the structured threshold. If B fails: a prime `p` and a conductor `N` at
which the odd Reed–Solomon code has exponentially many tilted codewords, i.e. an exceptional ideal lattice with short vectors beyond the fold, a
finite-field analogue of a Pisot phenomenon for the root of unity `ζ̄_N` (the balanced-ternary expansions in base `ζ̄_N` modulo `p` would fail to
equidistribute), an attack on the proximity gap beyond the structured families at that prime, and the collapse of the random model for small
subgroups at exponential scale. The distributions in play: Bernoulli for the signs, hypergeometric and binomial for the tower refinement and the set
sizes, Poisson for accident counts across primes, normal for the archimedean side (the Gaussian spectrum of a generic direction, which is heights),
log-normal for the products, and Sanov's large deviations of types for the per-level input, which is the right one.

## 10. Status

Everything above is banked with its tag. The theorem is conditional on `(H)`; the attack is unconditional in its `2H(ρ)` form and conjectural in
its `c*(ρ)` form; the regimes of §6 are proved; the limits of §7 are proved. The prize is not proved.



---

# APPENDIX C — FOLD-WEIGHTED ENTROPY RIGIDITY DRAFT (22 October 2026)

**Preserved source filename:** `FOLD_WEIGHTED_ENTROPY_RIGIDITY_DRAFT_20261022.md`

> Archive note: this section reproduces the source note verbatim. Historical claims and corrections are not silently reconciled here; consult Part III of the dossier for the consolidated status.

# Fold-weighted entropy rigidity: a proposed closing theorem

**Research draft — 22 October 2026.** This is a sharpened proof programme for Conjecture A, based on `FOLD_UNFOLD_TOWER_20261021.md` and `CONDITIONAL_THEOREM_20261022.md`. It contains one proved coefficient lemma and exact reductions, followed by clearly marked conjectural steps. **It is not a proof of Conjecture A or of the prize theorem.**

## 0. Executive claim

The most promising general closing statement is not a “unique lowest valuation term” theorem. That route has already been falsified: minimal-valuation terms can cancel in pair-free examples. The better invariant is the **character-fiber coefficient matrix together with its rank on the core-shift space**.

- The fibers record which subsets of moving points have the same character.
- Within each fixed subset-size layer, vanishing is exactly an antipodal matching condition on products of roots of unity.
- Between subset-size layers, the coefficient matrix records which shifted-window forms must cancel. Its rank measures the number of independent core constraints.
- Folds and orbit symmetries are the expected equality cases: they generate many subset choices without paying the same constraint cost as generic relations.

The proposed closure principle is a uniform inverse theorem: **if a family has enough entropy to compete with the known structured exponent, then its character-fiber matchings must have a nontrivial fold/orbit stabilizer; after quotienting by that stabilizer, the same statement repeats.** All other families must have a quantified entropy deficit or be subexponential in the horizon.

This is a research target, not something implied by Laurent's theorem alone.

## 1. Exact setup and a proved coefficient identity

Let the moving points of a torus family be

\[
 x_i(y)=\omega_i\,y^{v_i},\qquad i=1,\ldots,m,
\]

where `y` lies in a torus, each character exponent is \(v_i\in\mathbb Z^d\), and each phase \(\omega_i\in\mu_{2^n}\). Repeated characters are allowed and should be grouped into patterns as in the fold/unfold note. For a subset \(S\subseteq[m]\), put

\[
 v(S)=\sum_{i\in S}v_i,\qquad
 \omega(S)=\prod_{i\in S}\omega_i.
\]

For a fixed subset-size \(q\), elementary symmetric expansion gives the exact identity

\[
 e_q(x_1(y),\ldots,x_m(y))
 =\sum_{\mu\in\mathbb Z^d} C_{q,\mu}\,y^\mu,
 \qquad
 C_{q,\mu}=\sum_{\substack{|S|=q\\v(S)=\mu}}\omega(S).
 \tag{1}
\]

Consequently,

\[
 e_q(x_1(y),\ldots,x_m(y))\equiv0
 \quad\Longleftrightarrow\quad
 C_{q,\mu}=0\ \text{for every }\mu.
 \tag{2}
\]

This is just coefficient comparison in the group algebra of the character lattice; no conjecture is used.

### Lemma 1 — antipodal matching in each fixed-size fiber `[P]`

Suppose \(N=2^n\), all \(\omega_i\in\mu_N\), and \(C_{q,\mu}=0\). Then the multiset

\[
 \{\omega(S): |S|=q,\ v(S)=\mu\}
\]

admits a perfect matching in which the two phases in every matched pair are negatives of each other.

**Proof.** Write every phase as \(\zeta_N^a\). Since \(\Phi_N(z)=z^{N/2}+1\), the powers \(1,\zeta_N,\ldots,\zeta_N^{N/2-1}\) form a \(\mathbb Z\)-basis of \(\mathbb Z[\zeta_N]\), and \(\zeta_N^{a+N/2}=-\zeta_N^a\). The equality \(C_{q,\mu}=0\) therefore says that, for every \(a<N/2\), the number of occurrences of \(\zeta_N^a\) equals the number of occurrences of \(-\zeta_N^a\). Match them. \(\square\)

This is the exact 2-power vanishing-sum mechanism behind Lam–Leung, written in the coordinates of the moving family. It identifies what a cancellation must look like, but it does **not** say that the matching is induced by pairing two points of the original set. That compatibility question is the hard part.

## 2. The coefficient matrix for a whole window

Let \(L=\sum_q\beta_q e_q\) be a linear window. Let \(B\) be the fixed core and let \(L^{(q)}(B)\) denote the shifted-window values arising from the coproduct identity in the fold/unfold note. Expanding the moving part and collecting equal characters gives

\[
 L(B\sqcup X(y))
 =\sum_\mu y^\mu
   \sum_q C_{q,\mu}\,L^{(q)}(B).
 \tag{3}
\]

Thus a family is bad identically in its parameters precisely when

\[
 C\,\ell(B)=0,\qquad
 C=(C_{q,\mu})_{\mu,q},\quad
 \ell(B)=(L^{(q)}(B))_q.
 \tag{4}
\]

Equation (4) is the proposed bookkeeping object. It separates two very different mechanisms:

1. **Pattern-side cancellation:** the rows \(C_\mu\) are zero or dependent because subset products in a character fiber cancel.
2. **Core-side cancellation:** nonzero rows of \(C\) annihilate the vector of shifted windows \(\ell(B)\), forcing the core into another structured locus.

The rank

\[
 r_{\rm shift}(X):=\operatorname{rank}_{\mathbb Q(\zeta_N)} C
 \tag{5}
\]

is the number of independent linear conditions on the unrestricted shift vector. On a constrained core, the relevant quantity is the rank of these rows after restriction to the tangent/coordinate algebra of that core. This *restricted rank* must be tracked recursively; using only the rank in the ambient space would miss nested-core degeneracies.

The character relation lattice is

\[
 \Lambda=\ker\bigl(V:\mathbb Z^m\to\mathbb Z^d\bigr),
 \qquad V(a)=\sum_i a_i v_i.
\]

The fibers in (1) are the intersections of the Boolean slice \(\{0,1\}^m\) at weight \(q\) with cosets of \(\Lambda\). The coefficient matrix therefore remembers both the **circuit structure of** \(\Lambda\) and the **phase matching** needed inside each fiber.

## 3. The local theorem that is already proved

### Lemma 2 — product-character separation `[P]`

If \(V\) is injective on the subset-count vectors under consideration (in particular, for independent product characters), each coefficient equation in (3) separates. Consequently every nonzero pattern product \(\prod_i e_{r_i}(\omega_i)\) forces the corresponding shifted-window value of the core to vanish.

This is exactly the algebraic reason the product-tie case is tractable. Combined with the coproduct formula and the 2-power vanishing-sum law, it produces the three mechanisms recorded in the source note:

- full cosets / folds, where entire classes of rows disappear;
- free points or defects, which force additional shifted rows;
- charges and sporadic cancellations, which survive only through relations among the pattern records and core shifts.

The rotating-pattern classification and the product-tie criterion in the source note are therefore the established base case of this programme.

### Lemma 3 — a nonzero shift recurrence is restrictive `[P]` in the generic-core case

For a finite window coefficient sequence \((\beta_j)\), the full formal shifts of its coefficient polynomial are linearly independent unless an additional relation has been imposed on the core. If a shift proportionality

\[
 L^{(q+s)}\equiv\kappa L^{(q)}
 \tag{6}
\]

holds as an identity on an unrestricted positive-dimensional core, its coefficient sequence satisfies the corresponding geometric recurrence. In the present 2-power evaluation setting, a persistent nontrivial coset fiber of the associated power map has order a power of two. This is the source-note mechanism by which a charge of displacement \(s\) can persist along a family only when it reduces to a permitted 2-power fold, or else the core must lie on an additional lower-dimensional stratum.

**Qualification.** This is not a proof for a nested core: on a restricted core, new shift dependencies can appear. The theorem needed is a recursive version in which those dependencies are charged to the rank/entropy budget at the next level.

## 4. Proposed global theorem: Fold-weighted entropy rigidity

Fix rate \(\rho\), gap \(g=1-\rho-\delta>0\), and 2-power evaluation conductors. For any irreducible torsion-coset family \(\mathcal F\) contained in the characteristic-zero determinantal bad locus, define its **horizon data** as follows.

- \(b(\mathcal F)\): the maximal window margin at which the family persists identically (the family-specific base margin).
- \(P_{\mathcal F}(Y)\): the generating function of feasible orbit-occupancy symbols after quotienting by the family stabilizer, with \(Y\) marking the size contribution. For a known subgroup family this is exactly the alphabet polynomial \(P_H(Y)\) in the source note.
- \(h_{\mathcal F}(\rho)\): the size-constrained entropy per orbit, defined by the saddle point / Legendre transform of \(P_{\mathcal F}\), or equivalently by the limsup of the normalized logarithmic count of admissible torsion configurations in that family.
- \(\mathcal C_{\mathcal F}\): the coefficient matrix (4), together with its ranks after restriction to each nested core stratum.

### Conjecture FWER — fold-weighted entropy rigidity `[C]`

There is a uniform decomposition of the characteristic-zero bad configurations into fold/orbit families and a residual family collection such that:

**(i) Entropy inequality.** Every persistent family obeys

\[
 2\,b(\mathcal F)\,h_{\mathcal F}(\rho)
 \le c^*(\rho),
 \qquad
 c^*(\rho)=\max_{H\in\mathscr H}2b_Hh_H(\rho),
 \tag{7}
\]

where \(\mathscr H\) is the window-preserving subgroup class in the source note, not merely the currently tabulated translation/dihedral examples.

**(ii) Equality classification.** If equality holds at leading order, then after quotienting by a fold and applying an affine/orbit symmetry, the restricted coefficient matrix has the same zero-cost profile as one of the extremal subgroup families \(H\in\mathscr H\). Any primitive non-fold charge has positive row-cost or creates a nested core whose own entropy inequality is strict.

**(iii) Residual bound.** After all equality families are removed, the total contribution of isolated/sporadic configurations and non-extremal families is \(2^{o(N_h)}\), uniformly in the horizon regime. This is stronger than finiteness at each fixed conductor; the error must be uniform as the conductor grows.

**Consequence if FWER is proved.** Summing over the decomposition gives the characteristic-zero structured count

\[
 \log_2 L_{\mathbb C}(\rho,\delta,N)
 \le \frac{c^*(\rho)}{2g}+o(1/g),
 \tag{8}
\]

with matching lower bounds from the explicit subgroup constructions. This is the structured half of the proposed proximity-gap threshold. It does not settle Conjecture B, which concerns extra finite-field accidents.

## 5. The key missing lemma: a circuit–matching–rank inequality

The candidate engine for FWER is a theorem about each primitive circuit of the character relation lattice, *together with its phase matching and restricted shift rank*. A circuit alone is not enough: the same character lattice can support very different phase assignments \(\omega_i\), and the same pattern can impose different conditions on different cores.

### Proposed circuit–matching–rank lemma `[C]`

For each character fiber, expand all coefficient sums into root-of-unity terms and choose an antipodal matching from Lemma 1 whenever a fixed-size coefficient vanishes. Across a full window, these matchings must be compatible across the consecutive subset sizes and across all rows of the determinantal pencil. Then precisely one of the following holds:

1. **Stabilizer case:** the compatible matching is generated by a nontrivial fold/orbit action. Quotient by that action and repeat.
2. **Constraint case:** the matching does not arise from such an action, and its coefficient rows impose enough independent conditions on the core that the increase in allowed-pattern entropy is strictly smaller than the lost row budget.
3. **Exceptional case:** the configuration is isolated at that stage; the total number of such exceptions across the tower is subexponential in the horizon.

The quantitative content must be strong enough to imply (7), uniformly over all relation lattices and all nested cores. This statement is the actual missing theorem; Lemma 1 is only its local starting point.

### Why a naive cost-per-circuit inequality is insufficient

For a relation whose two matching terms have different total subset sizes, the displacement in \(q\) forces a relation among different shifted windows. For example, a mirror relation has displacement 2; a barycentric triple can have displacement 3. The source note explains why a persistent shift proportionality is tied to a 2-power coset, so non-2-power displacements should force extra core conditions or be isolated.

But a relation with **zero total-degree displacement** can pair terms at the same subset size. It pays no row cost automatically. An example of the algebraic shape is a character relation \(v_1+v_2=v_3+v_4\), where the two subset products have the same character. If their phases are opposite, their contribution to that one coefficient cancels identically. A whole window must rule out this mechanism as a leading-entropy improvement, not merely count its displaced rows. This is why the matching compatibility across *all* subset sizes and all pencil minors is essential.

## 6. What the fold induction should prove

The intended induction is on the tower depth / horizon, with a secondary induction on the dimension of the core stratum.

1. **Take a maximal torsion coset.** Laurent's theorem justifies the torsion-coset language for a fixed algebraic variety. It does not give the needed uniform bound on the number and entropy of components as the conductor and ambient dimension grow.
2. **Form the coefficient matrix.** Compute the subset-sum fibers and their antipodal matchings, and then the rank of the shift constraints.
3. **Split by circuit displacement.** Nonzero displacement invokes shift-rigidity; zero displacement invokes matching compatibility and a combinatorial rank inequality.
4. **Quotient every zero-cost stabilizer.** A fold reduces the conductor and margin together and preserves \(\log L/a\). Affine/dihedral symmetries act within the level. The resulting alphabet is counted at the horizon.
5. **Recurse on nested cores.** If shift dependencies emerge only after restricting the core, count the entropy already spent to reach that stratum, then apply the same theorem below. This is where the source note's defect recursion and the restricted ranks in (5) need to interact.
6. **Prove a uniform residual bound.** Show that compatible matchings with no stabilizer are either exponentially less numerous or have enough independent constraints to be subleading. Laurent finiteness at each fixed conductor is not enough by itself.
7. **Apply the saddle-point inequality.** For subgroup/equality families, use the orbit alphabet and its Legendre transform. For all other types, use the circuit–matching–rank inequality to show their entropy lies below the maximum in (7).

## 7. Four stress tests against the source notes

### Test A — independent product ties `[P]`

Here character fibers have no collisions. Equation (4) separates completely, so one obtains the free-shift conditions in the source note. Rotating patterns reduce to pull-backs of pair-free patterns; folds cost no rows, while defects/free points cost rows. FWER is consistent with and extends this proven case.

### Test B — mirror / antipodal charge `[P]` locally, `[C]` in global entropy

A relation between characters \(v\) and \(-v\) creates same-character terms at subset sizes separated by 2. The coefficient equations force a pinned ratio between shifts 0 and 2. When the core window is 2-geometric, this is the mirror/dihedral mechanism in the note. Its row cost and alphabet can be counted exactly; it is a candidate equality family only when it matches the corresponding subgroup variational maximum.

### Test C — barycentric and nested charges `[C]`

A three-term relation with displacement 3 cannot be explained by a nontrivial order-3 subgroup of a 2-power domain. The proposed induction therefore has to show that it either creates at least two independent core constraints, becomes a nested fold after restriction, or belongs to the lower-order exceptional residual. The same argument must survive rank-two relation lattices and overlapping circuits. This is not proved by the source note.

### Test D — pair-free record zeros `[C]`

Pointwise nonvanishing of every pair-free record is stronger than the entropy theorem needs. The source note's useful target is the counting statement that pair-free sets with a vanishing record are \(2^{o(N)}\) in number. Under FWER, these are the single-record version of residual matchings without a stabilizer. Proving this uniform counting lemma would strengthen the programme, but the whole structured theorem needs the analogous statement for the minors/windows, not just for one \(e_r\).

## 8. Corrections to the first intuition

The source note explicitly retracts the earlier no-tie lemma: minimal-valuation terms can cancel, including in pair-free examples. Therefore **no proof step may assume valuation dominance of one summand**. Any valuation calculation must track the full sum or its norm, not only the smallest valuation.

Likewise, the following are insufficient on their own:

- Laurent's theorem, because it classifies torsion-coset closures at a fixed stage but does not supply the required uniform entropy count across growing conductors;
- pointwise pair-free nonvanishing, because an exponent theorem may need only subexponential exceptions, and proving every case may be harder;
- the product-tie coproduct calculation, because mixed-character fibers allow different subset choices to collide;
- counting the cost of each circuit independently, because circuits can overlap and their induced shift equations can be dependent on a nested core.

The coefficient matrix is intended to resolve the last two issues in one object; the circuit–matching–rank lemma is the nontrivial conjectural step.

## 9. Minimal next theorem to prove

Instead of attacking the entire FWER statement at once, prove this uniform, finite-combinatorial lemma first:

> **Window matching rigidity.** For every 2-power conductor and every consecutive window of shifts, a phase-weighted subset-sum fiber system whose coefficient matrix has restricted shift rank below the fold/orbit threshold admits a nontrivial fold/orbit stabilizer. Otherwise its rank is at least the threshold needed to force a strict entropy deficit.

It should be stated for arbitrary character relation lattices (including zero-displacement circuits), not just independent product characters, not just single records, and not just one fixed conductor. A proof would simultaneously address the mixed-character and nested-core gaps. It should yield the sharp finite variational bound (7) after the orbit-alphabet saddle point.

**Status:** Lemma 1, equations (1)–(5), product-character separation, fold recursion and the known subgroup-family lower bounds are proved in the source materials. FWER, the circuit–matching–rank lemma, the uniform residual bound and the completeness of the full subgroup variational list remain conjectural. This is the cleanest theorem-level route I can currently justify without claiming the missing proof.



---

# APPENDIX D — FORMULA BACKTRACK AND CLOSURE AUDIT (22 October 2026)

**Preserved source filename:** `FORMULA_BACKTRACK_AND_CLOSURE_AUDIT_20261022.md`

> Archive note: this section reproduces the source note verbatim. Historical claims and corrections are not silently reconciled here; consult Part III of the dossier for the consolidated status.

# Formula backtracking and closure audit

**Research note — 22 October 2026.** This note checks the proposed Fold-Weighted Entropy Rigidity programme against the two source notes. It distinguishes exact identities, valid conditional consequences, and gaps that the proposed coefficient-matrix/circuit approach has not yet bridged. It does not claim to prove Conjecture A.

## 1. The formula genealogy

The intended chain is

\[
\text{torsion-family identity}
\Longrightarrow\text{allowed orbit words}
\Longrightarrow\text{entropy per horizon point}
\Longrightarrow\log_2 L\sim \frac{c^*(\rho)}{2g}
\Longrightarrow g\gtrsim\frac{c^*(\rho)}{2(b-\lambda)}.
\]

The first and last arrows are exact or elementary once the family list and the error-count interpretation are given. The middle arrow—the assertion that the listed families exhaust the leading exponential contribution—is the substance of Conjecture A. The coefficient matrix organises that missing step but does not prove it on its own.

## 2. Re-derive the coefficient equations from the record polynomial

For a finite set \(T\), define

\[
E_T(X)=\prod_{x\in T}(1+xX)=\sum_m e_m(T)X^m.
\]

For disjoint sets \(B,X\), the product identity \(E_{B\sqcup X}=E_BE_X\) gives

\[
e_m(B\sqcup X)=\sum_q e_q(X)e_{m-q}(B).
\]

For a linear window \(L(T)=\sum_m\beta_m e_m(T)\), define the shifted values

\[
L^{(q)}(B):=\sum_m\beta_m e_{m-q}(B).
\]

Substituting and interchanging sums yields the exact coproduct formula

\[
L(B\sqcup X)=\sum_q e_q(X)L^{(q)}(B). \tag{A}
\]

Now let the moving points be \(x_i(y)=\omega_i y^{v_i}\), with \(\omega_i\in\mu_N\) and \(v_i\in\mathbb Z^d\). For a subset \(S\), put \(v(S)=\sum_{i\in S}v_i\) and \(\omega(S)=\prod_{i\in S}\omega_i\). Expanding one elementary symmetric function gives

\[
e_q(X(y))=\sum_\mu C_{q,\mu}y^\mu,\qquad
C_{q,\mu}=\sum_{\substack{|S|=q\\v(S)=\mu}}\omega(S). \tag{B}
\]

Putting (B) into (A) gives

\[
L(B\sqcup X(y))=\sum_\mu y^\mu\Big(\sum_q C_{q,\mu}L^{(q)}(B)\Big). \tag{C}
\]

Distinct Laurent monomials are linearly independent, so (C) vanishes identically in \(y\) if and only if

\[
\sum_q C_{q,\mu}L^{(q)}(B)=0\qquad\text{for every }\mu. \tag{D}
\]

Thus equations (A)–(D) are exact. They are the legitimate starting point for the proposed matrix \(C=(C_{q,\mu})\).

## 3. What the antipodal-matching lemma proves—and what it does not

When a **single record** vanishes identically, \(e_q(X(y))\equiv0\), equation (B) gives \(C_{q,\mu}=0\) for every \(\mu\). Since \(N=2^n\), the minimal polynomial is \(\Phi_N(Z)=Z^{N/2}+1\); the first \(N/2\) powers of \(\zeta_N\) form a \(\mathbb Z\)-basis. Therefore

\[
\sum_a n_a\zeta_N^a=0\quad\Longleftrightarrow\quad
n_a=n_{a+N/2}\quad(0\le a<N/2),
\]

where \(n_a\) is the multiplicity of phase \(\zeta_N^a\). This proves that the multiset of subset products in each such fixed-size character fibre can be paired into opposite phases.

For a matched pair `S,S′` in the same `(q, μ)`-fibre, the difference of incidence vectors satisfies

\[
\mathbf 1_S-\mathbf 1_{S'}\in\Lambda_0:=\ker(V)\cap\ker(\mathbf 1^T),
\qquad \frac{\omega(S)}{\omega(S')}=-1.
\]

Thus the record-level problem has a concrete combinatorial form: every relevant Boolean-slice fibre must admit a perfect matching by phase-reversing, zero-displacement relations. The desired inverse theorem would say that if these matchings are coherent across enough layers to contribute leading entropy, their generating relations come from a fold/orbit stabilizer; otherwise they force a strict entropy deficit. That inverse statement remains unproved.

**Limitation:** for a general window, equation (D) is a *weighted* sum across different sizes \(q\). The values \(L^{(q)}(B)\) are not generally roots of unity, so the same basis argument does not provide a perfect antipodal matching for (D). The matching lemma is a proved local input for record-by-record vanishing; it is not yet a matching theorem for arbitrary window cancellations. A general proof must handle these weighted cancellations directly or reduce them to record-level equations using additional structure.

## 4. The matrix rank does not yet imply an entropy loss

Equation (D) can be written \(C\ell(B)=0\), with \(\ell(B)=(L^{(q)}(B))_q\). The rank of \(C\) is exactly the number of independent linear equations on an **unrestricted vector** \(\ell\). The core vector \(\ell(B)\), however, varies on a constrained algebraic image \(\Phi(Y)\), often with symmetries and nested degeneracies.

For example, if \(C=(1,-1)\) and a core stratum satisfies \(\ell_1(B)=\ell_2(B)\) identically, the equation \(C\ell(B)=0\) imposes no further condition on that stratum despite \(\operatorname{rank}C=1\). This is exactly the type of dependency that a nested-core argument must resolve, not ignore.

The correct local invariant for a core variety \(Y\) is the scheme-theoretic codimension

\[
\Delta_C(Y):=\operatorname{codim}_Y\{B\in Y:C\ell(B)=0\},
\]

or, more concretely, the height in \(\mathcal O(Y)\) of the ideal generated by the entries of \(C\ell\). At a smooth generic point, the Jacobian \(C\,D\ell\) can provide a lower bound on this codimension. But a uniform lower bound for all components requires classifying its rank-deficient strata recursively. That is a substantive missing lemma.

There is a second gap: codimension alone does not give a uniform bound on the number of torsion points or on the number of components as the conductor and number of variables grow. A uniform degree/counting argument is also required to turn codimension into an entropy deficit.

Consequently, the draft's “circuit–matching–rank lemma” is a useful research target, but matrix rank by itself does not establish Fold-Weighted Entropy Rigidity.

## 5. Backtrack the orbit-alphabet entropy formula

Fix one already-classified subgroup family \(H\) with orbit size \(|H|\). At the horizon, suppose there are

\[
q=\frac{N_h}{|H|}
\]

orbits, and each orbit can take one of finitely many occupancy symbols with size weights \(w(\alpha)\). Its generating polynomial is

\[
P_H(Y)=\sum_{\alpha\in A_H}Y^{w(\alpha)}.
\]

If the total size is \(s q\), the exact number of configurations is

\[
L_H(q,s)=[Y^{sq}]P_H(Y)^q. \tag{E}
\]

For every real \(Y>0\), positivity of coefficients gives

\[
L_H(q,s)\le \frac{P_H(Y)^q}{Y^{sq}},
\]

so

\[
\frac{1}{N_h}\log_2 L_H(q,s)
\le \frac1{|H|}\inf_{Y>0}
\log_2\frac{P_H(Y)}{Y^s}
=:h_H(\rho). \tag{F}
\]

Under the usual interior saddle-point conditions (feasible density, non-degenerate alphabet and lattice span), a local central-limit/saddle-point estimate makes (F) sharp up to a logarithmic prefactor. Without those conditions, use (F) as an upper bound and verify attainability separately.

The fold stops when the margin has fallen from \(a=gN\) to the family-specific base margin \(b_H\). Thus the fold factor is \(M=a/b_H\) and the horizon conductor is

\[
N_h=\frac{N}{M}=\frac{b_H}{g}. \tag{G}
\]

Combining (F) and (G) yields

\[
\log_2 L_H\le N_hh_H=\frac{b_Hh_H}{g}
=\frac{c_H(\rho)}{2g},\qquad c_H(\rho):=2b_Hh_H(\rho). \tag{H}
\]

This is the actual derivation of the structured exponent for a known family. The variational formula for \(c^*\) follows **if and only if** the family list is complete at the relevant exponential scale:

\[
\log_2 L_{\rm struct}\le\frac{\max_Hc_H(\rho)}{2g}+o(1/g).
\]

The generating-function calculation is not the missing theorem. Completeness of the family list, and the uniform residual bound, are.

## 5.1. Check the numerical constants at rate one-half

These checks verify the alphabet-to-constant calculation for the documented families; they do not verify completeness of the list.

- **Translation / trivial stabilizer.** With \(P(Y)=1+Y\), selected fraction \(s=1-\rho\), and \(Y=(1-\rho)/\rho\), the Legendre transform gives \(h=H_2(\rho)\). At \(\rho=1/2\), \(h=1\), \(b_H=1\), so \(c_H=2b_Hh=2\).
- **Antipode.** The three active symbols give \(P(Y)=1+2Y\); at \(\rho=1/2\), the saddle occupancy is \(q=2/3\), attained at \(Y=1\). Thus the per-original-point entropy is \(h=\frac12\log_2 3\), \(b_H=2\), and \(c_H=2\log_2 3\approx3.1699\).
- **Klein-even.** With \(P(Y)=1+Y+Y^2\), orbit size 4 and occupancy \(s=2(1-\rho)=1\), the saddle is again \(Y=1\). Hence \(h=\frac14\log_2 3\), \(b_H=5\), and \(c_H=\frac52\log_2 3\approx3.9624\).

These are direct applications of (E)–(H). They validate the arithmetic of the quoted constants for those families. They do **not** prove that no other family has a larger value.

## 5.2. A useful exact reformulation of the shifted-window vector

Let \(\beta(z)=\sum_m\beta_m z^m\). By definition,

\[
\sum_q L^{(q)}(B)z^q
=\beta(z)E_B(z^{-1}),
\]

where the coefficient of \(z^q\) on the right is \(\sum_j\beta_{q+j}e_j(B)=L^{(q)}(B)\). Equivalently,

\[
L(B\sqcup X)=\operatorname{CT}_z\bigl[\beta(z)E_B(z^{-1})E_X(z^{-1})\bigr]. \tag{K}
\]

This is exact and may be more useful than viewing \(\ell(B)\) as an unstructured vector: it is the coefficient sequence of a product of the window polynomial and the reciprocal locator polynomial. It also makes the fold operation an algebraic factorization problem in the record polynomial.

If \(B=\{b_1,\ldots,b_s\}\) is parameterized by its individual points, then

\[
\frac{\partial L^{(q)}(B)}{\partial b_i}
=L^{(q+1)}(B\setminus\{b_i\}). \tag{L}
\]

Consequently, for \(F_\mu(B)=\sum_q C_{q,\mu}L^{(q)}(B)\),

\[
\frac{\partial F_\mu}{\partial b_i}
=\sum_qC_{q,\mu}L^{(q+1)}(B\setminus\{b_i\}). \tag{M}
\]

Equations (L)–(M) give a concrete Jacobian for the rank-drop programme. They do not guarantee that its rank is large: the derivatives can be dependent on a nested core. But they specify the exact matrix whose degeneracy locus needs to be classified, instead of leaving “restricted rank” abstract.

## 6. A scaling correction in the source note

The source note states that an exact zero-defect fold sends

\[
(N,a,\log_2L)\mapsto(N/2,a/2,\log_2L)
\]

and then calls \(\log_2L/a\) invariant. That conclusion does not follow: under the displayed map, \(\log_2L/a\) doubles.

The consistent invariant data along a branch that preserves the same bad-challenge set are:

- the challenge count \(L\), hence \(\log_2L\), is unchanged;
- the normalized gap \(g=a/N\) is unchanged;
- the horizon \(N_h=b_HN/a=b_H/g\) is unchanged;
- the entropy per horizon point \((\log_2L)/N_h\) is unchanged.

Therefore the statement “\(\log_2L/a\) is invariant” should be corrected or its observable redefined. The formula (H) can be derived from the horizon count without this incorrect invariant.

This correction is important: a closing proof should use the exact recursion on counts and the horizon normalization, not the stated \(\log L/a\) claim.

## 7. Backtrack the threshold formula

Let \(b=\log_2p\). If the error is bounded by a union/incidence estimate \(\epsilon\le L/p\), then a target \(\epsilon\le2^{-\lambda}\) follows from

\[
L\le p\,2^{-\lambda},\qquad \log_2 L\le b-\lambda. \tag{I}
\]

Using the leading structured count (H), this requires

\[
\frac{c^*(\rho)}{2g}\le b-\lambda,
\]

and hence

\[
g\ge\frac{c^*(\rho)}{2(b-\lambda)},\qquad
\delta\le 1-\rho-\frac{c^*(\rho)}{2(b-\lambda)}. \tag{J}
\]

This is a valid **conditional implication** of family completeness and the error-count interpretation. The lower-bound attack gives the reverse frontier only when the constructed family really contributes sufficiently many *distinct challenges*; distinctness must remain a separate hypothesis/proof obligation.

### Prefactors and the error term

If the horizon coefficient has a standard saddle-point prefactor \(q^{-1/2}\), then

\[
\log_2L_H=\frac{c_H}{2g}-\tfrac12\log_2N_h+O(1)
\]

in the regular interior case. Since \(N_h\asymp1/g\) and at the boundary \(g\asymp1/b\), this prefactor shifts the leading \(g\) by order \(\log b/b^2\), not by order \(\log b/b\). The looser \(O(\log b/b)\) enclosure may still contain the shift, but it does not follow merely by naming the \(N_h^{-1/2}\) prefactor.

More importantly, a factor \(2^{o(N_h)}\) is adequate for the leading-order constant in (J), but does not justify a specific second-order error. A claimed \(O(\log b/b)\) remainder needs a quantitative uniform estimate at the **horizon scale**. Any tube-reduction factor polynomial in the original \(N\) contributes \(O(\log N)\) to the log count and must be accounted for explicitly; it cannot silently be treated as a polynomial in \(N_h\).

## 8. The strongest corrected closing theorem to target

The proposed theorem should not use the ambient rank of \(C\) as a proxy for entropy. A mathematically honest version is:

> **Uniform fold-weighted torsion-count theorem (target).** For every conductor \(N=2^n\), rate \(\rho\), and relevant window, decompose the torsion configurations in the bad determinantal locus into the explicitly classified fold/orbit families and a residual. The total count of the classified families is bounded by the generating-function entropy in (F)–(H). Every residual stratum whose restricted coefficient ideal has positive codimension contributes an entropy penalty quantitatively controlled by that codimension, uniformly in the conductor. Strata of zero codimension are exactly the fold/orbit equality cases, and all residual strata together contribute \(2^{o(N_h)}\).

The statement about zero-codimension strata is the hard geometric/combinatorial classification; the quantitative residual bound is the hard counting statement. Neither follows from Lemma 1, Laurent's theorem at a fixed conductor, or ordinary matrix rank alone.

### A viable route

1. For each torsion-coset/core stratum \(Y\), form the ideal \(I_Y=(\sum_q C_{q,\mu}L^{(q)}|_Y)_\mu\), and compute its height / generic Jacobian rank.
2. Stratify the core by rank drops of the restricted Jacobian. On each stratum, use the exact fold decomposition to identify which rank drops arise from a fold/orbit stabilizer.
3. Prove a **rank-drop rigidity lemma**: any other persistent rank drop forces a strict loss in the number of independent orbit symbols (or contributes only a subexponential residual). The lemma must include zero-displacement circuits and weighted cross-size cancellations; the simple antipodal matching result is insufficient there.
4. Apply the saddle-point count (E) on equality strata and recursively on lower-level cores. Bound the total number/degree of non-equality strata uniformly.
5. Only then maximize \(2b_Hh_H\) over the complete stabilizer class to obtain \(c^*(\rho)\).

## 9. Status ledger

**Exact/proved algebra:** (A)–(D); coefficient comparison; antipodal matching for a single record vanishing in the 2-power cyclotomic ring; exact orbit generating function (E); coefficient upper bound (F); horizon identity (G); and the conditional threshold implication (I)–(J).

**Established for the listed families:** their orbit alphabets, saddle-point entropies, and matching structured lower bounds, subject to the distinct-challenge checks stated in the source notes.

**Still conjectural:** a uniform classification of all leading-entropy torsion families; a rank-drop/circuit theorem controlling mixed-character and nested-core cancellations; a uniform subexponential residual bound; and completeness/optimality of the subgroup variational list.

**Corrections:** \(\log L/a\) is not invariant under the fold map as written; the single-record antipodal-matching lemma does not apply unchanged to general weighted-window equations; ambient matrix rank alone does not give entropy loss; and the second-order error term needs explicit uniform prefactors.



---

# APPENDIX E — EXPOSED-CHARACTER REDUCTION AND CHARGE DERIVATION (22 October 2026)

**Preserved source filename:** `EXPOSED_CHARACTER_CHARGE_DERIVATION_20261022.md`

> Archive note: this section reproduces the source note verbatim. Historical claims and corrections are not silently reconciled here; consult Part III of the dossier for the consolidated status.

# Exposed-character reduction and charge derivation

**Research note — 22 October 2026.** Continuation of *Fold-Weighted Entropy Rigidity* and *Formula Backtrack and Closure Audit*. The goal is to reduce the global structured-family classification to a small number of explicit algebraic lemmas. This note proves a leading-character dichotomy and the row equations for an isolated charge. It does **not** claim to prove Conjecture A: the record-zero exception and the propagation/classification of overlapping charges remain open.

## 1. Family equation in the character ring

Let `I` be the set of moving points and let

\[
 x_i(y)=\omega_i y^{v_i},\qquad \omega_i\in\mu_{2^n},\quad v_i\in\mathbb Z^d,
\]

where `y=(y_1,…,y_d)` ranges over an algebraic torus. Let `B` be the fixed core and let

\[
 L(T)=\sum_m\beta_m e_m(T),\qquad
 L^{(q)}(B)=\sum_m\beta_m e_{m-q}(B).
\]

The coproduct identity gives the exact Laurent polynomial

\[
 F_B(y):=L(B\sqcup X(y))
 =\sum_{S\subseteq I}\omega_S L^{(|S|)}(B)y^{v(S)},
 \tag{1}
\]

where `ω_S=∏_{i∈S}ω_i` and `v(S)=∑_{i∈S}v_i`. Equivalently,

\[
 F_B(y)=\sum_\mu y^\mu\sum_q C_{q,\mu}L^{(q)}(B),\qquad
 C_{q,\mu}=\sum_{\substack{|S|=q\\v(S)=\mu}}\omega_S.
 \tag{2}
\]

Equation (1) is the useful form for a leading-term argument. It is an identity in `C[y_1^{±1},…,y_d^{±1}]`, not just an equality at torsion values of `y`.

Group indices with the same character. For each distinct character `v`, define

\[
 I_v=\{i:v_i=v\},\qquad
 P_v(Z)=\prod_{i\in I_v}(1+\omega_i Z)
       =\sum_{r=0}^{|I_v|} e_r(\Omega_v)Z^r.
 \tag{3}
\]

Call a character group **record-regular** if every coefficient `e_r(Ω_v)` is nonzero. Since the points are distinct at a generic parameter value, the constants within a character group are distinct. If the base conjecture `(K1)` holds, a character group that is not record-regular must contain an antipodal pair: otherwise its phases are pair-free and every record is nonzero.

This produces the first fork in the closing proof:

- a non-record-regular character group gives two coordinates `ω y^v` and `−ω y^v`, an antipodal pair present throughout the family (a fold step);
- after removing such folds, one may assume all character groups are record-regular, or pay for the exceptional pair-free record-zero patterns in the exponent-level version of `(K1)`.

The second clause is an assumption/target, not a proved consequence of the derivation below.

## 2. The exposed-character lemma

### Lemma 1 — leading-character obstruction

Assume every character group `I_v` is record-regular. Assume also that not all of `L^{(q)}(B)` vanish for `0≤q≤|I|`. If `F_B(y)` in (1) vanishes identically, then there is a nonempty submultiset `D` of the moving characters such that

\[
 |D|\ge 1,\qquad \sum_{i\in D}v_i=0.
 \tag{4}
\]

If constant characters `v_i=0` have already been absorbed into the core, then `|D|≥2`.

### Proof

Choose a real linear functional `\ell:\mathbb R^d\to\mathbb R` generically so that distinct character vectors have distinct weights `\ell(v)`, and distinct subset-sum vectors have distinct weights unless the vectors themselves are equal. Only finitely many hyperplanes must be avoided, so this is possible.

Fix a subset size `q`. To maximize

\[
 \ell(v(S))=\sum_{i\in S}\ell(v_i)\quad\text{subject to }|S|=q,
\]

one takes all points from the character groups with the largest weights, then (if necessary) a prescribed number `r` of points from the boundary group, then none from lower-weight groups. Since distinct character groups have distinct weights, this maximal **group-occupancy profile** is unique. Its coefficient in `e_q(X(y))` is the product of the full records of all fully selected groups, the boundary coefficient `e_r(Ω_v)`, and the empty-record coefficients of the unselected groups. Record-regularity makes this coefficient nonzero.

Let `u_q` be the character exponent of this unique leading profile. For every `q` with `L^{(q)}(B)≠0`, the corresponding term of (1) has nonzero coefficient and exponent `u_q`. Choose `q_*` for which `\ell(u_q)` is maximal over such sizes. If no other such `q` has `u_q=u_{q_*}`, then the coefficient of the globally largest Laurent monomial in `F_B` is a single nonzero term. That contradicts `F_B\equiv0`.

Consequently there are `q<q'` with `L^{(q)}(B)`, `L^{(q')}(B)` nonzero and

\[
 u_q=u_{q'}.
\]

The maximizing occupancy profiles for size `q` and size `q'` are nested: the larger profile adds `q'-q` points from the next character groups in the same descending order. Their difference is a nonempty submultiset `D`, and

\[
 \sum_{i\in D}v_i=u_{q'}-u_q=0.
\]

This proves (4). If a zero character has not already been absorbed into `B`, it gives the one-point case. Otherwise every moving character is nonzero and a zero-sum submultiset has at least two points. `∎`

### What this lemma does accomplish

It rules out a general kind of family that the previous rank-matrix proposal did not exclude: if all within-character records are nonzero and no nonempty submultiset of moving characters sums to zero, **no nontrivial linear window can vanish identically on the family**. In particular, a collection of same-size subset-sum collisions is not enough. The top Laurent monomial cannot cancel unless a positive-size charge is exposed.

The lemma does not yet classify the block `D`. Its strength is to show that one can start with a zero-sum block rather than an arbitrary relation `v(S)=v(S')` with different cardinalities: the latter is not necessarily exposed and need not control the leading term.

### Corollary 1 — full row rank in the charge-free case

Let `C=(C_{q,μ})` be the coefficient matrix in (2), with rows `q=0,…,|I|`. Under record-regularity, if no nonempty submultiset of moving characters sums to zero, then

\[
\operatorname{rank} C=|I|+1.
\tag{4a}
\]

Indeed, a failure of full row rank would give a nonzero vector `\ell=(\ell_q)` in the left kernel. Substituting `L^{(q)}=\ell_q` into (1) gives an identically zero polynomial, contradicting Lemma 1. Thus, before any charge appears, the coefficient equations have no nonzero annihilating window at all. This is stronger than saying that the equations are generically independent: it is an exact rank statement for the full character coefficient matrix.

For a proper-size-separated zero-sum block of size `s`, the columns for proper-subset fibres span each intermediate coordinate `q=1,…,s−1`, while the zero-character column has nonzero entries only at `q=0,s`. Hence `rank C=s` and `dim ker(C^T)=1`; its unique annihilator is precisely (6)–(7). This is the matrix-rank version of the row-cost calculation. For overlapping blocks, extra nullity can occur and must be explained by the circuit filtration.

## 3. Isolated zero-sum blocks give exact shifted-window equations

Call a zero-sum block `D`, `|D|=s≥2`, **proper-size-separated** if (i) no proper nonempty subset has character sum `0`; (ii) two proper subsets with the same character sum always have the same cardinality; and (iii) for every `q=1,…,s−1`, at least one character fibre of its `q`-subsets has a nonzero phase sum:

\[
 C^D_{q,\mu}:=\sum_{\substack{R\subseteq D,\ |R|=q\\ v(R)=\mu}}\omega_R\ne0
 \quad\text{for at least one }\mu.
 \tag{5}
\]

This is weaker than requiring all proper subset sums to be distinct: same-size collisions are permitted. What is excluded is a collision between proper subsets of different sizes, since that could make two shifted-window values cancel in the same Laurent coefficient. Condition (iii) prevents a whole size layer from vanishing on its own; it follows, for example, if the character groups within `D` are record-regular by the leading-character argument in Lemma 1.

### Lemma 2 — isolated charge equations

Let `D` be proper-size-separated and suppose the only moving coordinates are those in `D`. If

\[
 F_B(y)=L(B\sqcup X_D(y))\equiv0,
\]

then

\[
 L^{(q)}(B)=0\quad(1\le q\le s-1),
 \tag{6}
\]

and

\[
 L(B)+\omega_D L^{(s)}(B)=0,
 \qquad \omega_D:=\prod_{i\in D}\omega_i.
 \tag{7}
\]

### Proof

Expand (1) over subsets of `D`:

\[
 F_B(y)=\sum_{R\subseteq D}\omega_R L^{(|R|)}(B)y^{v(R)}.
\]

At a nonzero character `\mu` represented by a proper subset, condition (ii) ensures that only one subset size `q` contributes, so the coefficient is `C^D_{q,\mu}L^{(q)}(B)`. For every intermediate size `q`, condition (iii) supplies at least one such coefficient with `C^D_{q,\mu}\ne0`; its vanishing forces `L^{(q)}(B)=0`. By condition (i), the character-zero coefficient receives only the empty and full subsets, giving (7). `∎`

Equation (6) shows the row cost: the circuit forces the `s−1` intermediate shifts to vanish. Equation (7) is the endpoint pin. If the endpoint pin is an additional independent condition on the core, it costs one more constraint; if it is automatic along a positive-dimensional core family, a shift symmetry is present. This is the precise source of the entropy dichotomy in the notes. Blocks failing proper-size separation are the overlapping-circuit case that the global propagation lemma must handle.

## 4. Endpoint pinning and geometric syndrome windows

Rewrite the shifted-window values as coefficients of one product:

\[
 \sum_q L^{(q)}(B)Z^q=\beta(Z)E_B(Z^{-1}),
 \tag{8}
\]

with the indexing convention of the source note. On the full Vieta coefficient space, the elementary symmetric coefficients `e_j(B)` are algebraically independent coordinates; the map from ordered distinct core points to these coefficients is generically finite, with Jacobian the Vandermonde. Therefore, if the endpoint relation

\[
 L^{(s)}(B)=\kappa L(B)
 \tag{9}
\]

holds identically on a core stratum that is dense in the full coefficient space for the relevant indices, coefficient comparison in (8) gives

\[
 \boxed{\beta_{m+s}=\kappa\beta_m}\tag{10}
\]

throughout the common valid window. This implication is **not** automatic for an arbitrary constrained nested-core stratum: there it holds only if the endpoint pin vanishes identically on that stratum. Otherwise (7) is another proper equation on the core, so the stratum loses dimension and must be counted recursively.

The useful dichotomy is therefore:

1. **Independent endpoint pin:** equation (7) cuts the core stratum further. It is not a free charge.
2. **Persistent endpoint pin:** the restricted shifted windows are proportional; if the core stratum is sufficiently dominant, this is the geometric recurrence (10). If not, the nesting itself needs a recursive classification.

This is where the previous “rank-drop” formulation should be sharpened: count a pin as free only when its shift relation holds *as a function on the relevant core stratum*, not merely because the ambient vectors happen to be linearly dependent at one point.

## 5. A full syndrome recurrence has only dyadic support fibres

This step is exact once recurrence (10) holds for the complete cyclic syndrome sequence, not merely for a short finite interval.

Let `w=(w_x)_{x∈μ_N}` be a word, with Fourier/syndrome values

\[
 \beta_m=\sum_{x\in\mu_N}w_xx^m,\qquad m\in\mathbb Z/N\mathbb Z.
\]

If `β_{m+s}=κβ_m` for every `m` modulo `N`, then

\[
 0=\beta_{m+s}-\kappa\beta_m
   =\sum_{x\in\mu_N}w_x(x^s-\kappa)x^m
 \quad\text{for every }m.
\]

Fourier inversion on `μ_N` implies

\[
 w_x(x^s-\kappa)=0\quad\text{for every }x\in\mu_N,
 \qquad \operatorname{supp}(w)\subseteq\{x:x^s=\kappa\}.
 \tag{11}
\]

For several compatible pinned shifts `s_1,…,s_r`, the support lies in the intersection

\[
 \bigcap_j\{x:x^{s_j}=\kappa_j\}.
\]

If nonempty, this intersection is a coset of the kernel of

\[
 \mu_N\longrightarrow (\mu_N)^r,\qquad x\longmapsto(x^{s_1},\ldots,x^{s_r}),
\]

whose order is

\[
 M=\gcd(N,s_1,\ldots,s_r)=2^j.
 \tag{12}
\]

Thus every persistent collection of full-period shift recurrences gives a single dyadic fibre. `M=1` is a one-point support (the degenerate line); `M=2` is the antipodal/mirror case; larger `M` is a higher dyadic orbit. This derives the **dyadic nature of a persistent pin** from the fact that the evaluation group has 2-power order. No assumption that an arbitrary integer shift `s` itself equals a power of two is needed: only the effective kernel size `gcd(N,s_1,…,s_r)` matters.

**Important limitation:** a recurrence known only on the finite coefficient window does not by itself imply (11). A proof must establish extension to a full cyclic recurrence, or work directly with the finite-window rank condition and prove the same fibre conclusion. The source note's “pins need geometric lines” is exactly the intended bridge; the general nested-core case remains to be supplied.

## 6. From circuits to the orbit entropy formula

Suppose the circuit/pinning argument has shown that a persistent family is contained in the `H`-fixed locus of an admissible subgroup `H`, and that every other circuit either forces an additional independent row or belongs to a lower-level core. Then the exact orbit-alphabet calculation applies.

Let `P_H(Y)=∑_{\alpha\in A_H}Y^{w(\alpha)}` encode active occupancy states on one `H`-orbit. At horizon size `N_h`, with `q=N_h/|H|` orbits and target occupancy `s q`,

\[
 L_H=[Y^{sq}]P_H(Y)^q.
\]

For any `Y>0`,

\[
 L_H\le \left(\frac{P_H(Y)}{Y^s}\right)^q,
\]

so the entropy per horizon point obeys

\[
 h_H(\rho)=\frac1{|H|}\inf_{Y>0}\log_2\frac{P_H(Y)}{Y^{s(\rho)}}.
 \tag{13}
\]

If the family-specific base margin is `b_H`, folding reaches

\[
 N_h=\frac{b_H}{g},\qquad g=1-\rho-\delta,
\]

and therefore

\[
 \log_2 L_H\le \frac{b_Hh_H(\rho)}{g}
 =\frac{c_H(\rho)}{2g},\qquad c_H(\rho)=2b_Hh_H(\rho).
 \tag{14}
\]

The numerical values already in the source note follow by this coefficient bound. The **new requirement** is the implication

\[
 \text{persistent character circuits}\Longrightarrow
 \text{admissible }H\text{-orbit family or additional row cost},
 \tag{15}
\]

not another saddle-point calculation.

For the stated constant `c*(ρ)` to be correct, there is one more independent obligation:

\[
 \sup_{H\text{ admissible}}2b_Hh_H(\rho)=c^*(\rho),
 \tag{16}
\]

where the supremum must include all admissible character stabilizers, not just the initially enumerated dihedral examples. If that equality is not established, the rigorous theorem should use the left-hand side as a generalized constant.

## 7. The remaining combinatorial lemma: exposed-circuit propagation

The natural global lemma, now in a form that has testable hypotheses, is the following.

> **Exposed-circuit propagation (target).** Consider a bad torus family after all character groups with pair-free record-zero patterns have been excluded or bounded subexponentially. Repeatedly expose a maximal Laurent character as in Lemma 1. Each exposed cancellation produces a zero-sum block. Decompose overlapping blocks into a circuit filtration. For every circuit in this filtration, either (a) its endpoint pin cuts the current core stratum by an additional independent equation, or (b) the pin is identically dependent on the stratum and forces a compatible shift recurrence. The collection of recurrences identifies a dyadic fibre as in (12). Consequently, every family not contained in an admissible fold/orbit locus has a quantitative deficit in its orbit-symbol entropy.

This is the right candidate closing lemma because it covers the exact pathology the old rank argument missed: *a constraint is free only when it is a functionally persistent shift symmetry; accidental linear dependence at a point is not enough*.

The proof needs to handle three things that are not done here:

1. **Overlapping subset-sum circuits.** Lemma 1 gives an exposed zero-sum block, but its proper subset sums need not be distinct. Overlap can produce same-size collisions and multi-term cancellation. A circuit filtration must show that this either creates another exposed block or reduces the available symbol entropy.
2. **Nested cores.** Equation (7) may vanish identically on a constrained core without the ambient identity (10). Induction must show that such a core already has a lower-level fold/orbit structure, or that the new equation adds codimension.
3. **Quantitative entropy.** A positive algebraic codimension at fixed conductor is not yet a uniform subexponential bound as conductor and number of variables grow. One needs a uniform dimension/degree estimate or a direct orbit-alphabet injection, uniform over the tower.

## 8. Closing theorem, now as a conditional derivation

The derivations above prove the following conditional implication.

> **Conditional structured theorem.** Assume (i) pair-free record-zero patterns contribute only `2^{o(N_h)}` configurations; (ii) exposed-circuit propagation holds uniformly, including overlapping circuits and nested cores; and (iii) the admissible subgroup optimization (16) equals the claimed `c*(ρ)`. Then
>
> \[
> \log_2 L_{\mathrm{bad}}\le \frac{c^*(\rho)}{2g}+o(1/g),
> \]
>
> and the structured contribution meets the target `ε≤2^{-λ}` when
>
> \[
> g\ge \frac{c^*(\rho)}{2(b-\lambda)}
> \]
>
> at leading order, with quantitative uniform error terms needed for any sharper remainder.

This is not a circular restatement of Conjecture A: assumptions (ii) and (iii) are now decomposed into explicit algebraic statements, and Lemma 1 is a proven reduction to a positive zero-sum character block. But assumptions (i)–(iii) are substantial and remain open, so the prize theorem is not closed by this note.

## 9. Corrections and status

- **Proved here:** the leading-character obstruction, conditional on nonzero within-character records; the isolated charge equations (6)–(7); the full-cycle Fourier implication (11)–(12); and the generating-function/horizon derivation (13)–(14).
- **Conditional on the existing base conjecture or its counting form:** replacing every within-character record-zero exception by a fold pair or a subexponential exceptional family.
- **Still open:** the circuit filtration for non-separated blocks; the persistent-pin versus codimension dichotomy on nested cores; the uniform residual count; and the complete subgroup/alphabet maximization.
- **Not used:** the invalid assumption that all minimal-valuation terms are unique. The derivation works with exact Laurent coefficients and allows cancellation; it only forces a cancellation at the global leading exponent to involve different subset sizes.

