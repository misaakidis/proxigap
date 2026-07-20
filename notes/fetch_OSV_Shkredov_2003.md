# Fetch: OSV Thm 1.1 / arXiv:2003.06165 / Shkredov \(E_3\) asymptotic

*2026-07-20. Verbatim extracts for Sweep #20 follow-up (quadratic phases at \(|H|\sim\sqrt p\); annulus \(E_3\)). Source: ar5iv HTML of arXiv:2211.07739, 2003.06165, 1311.5726.*

---

## 1. Ostafe–Shparlinski–Voloch — Weil sums over small subgroups

**Cite.** A. Ostafe, I. E. Shparlinski, J. F. Voloch, *Weil sums over small subgroups*,
Math. Proc. Camb. Phil. Soc. **176** (2024) 39–53; arXiv:2211.07739.

### Setup

\[
S(\mathcal X;f)=\sum_{x\in\mathcal X}e_p(f(x)),\qquad e_p(z)=\exp(2\pi i z/p).
\]

### Exponent sequence

For \(\varepsilon>0\),
\[
\eta_1(\varepsilon)=\eta_2(\varepsilon)=\frac{7}{27}\varepsilon,
\]
and for \(n=3,4,\ldots\)
\[
\eta_n(\varepsilon)=\frac{7\varepsilon}{18\,\kappa_n(\varepsilon)},\qquad
\kappa_n(\varepsilon)=\Bigl\lceil\frac{n-2-7\varepsilon/3}{2\eta_{n-1}(\varepsilon)}+3\Bigr\rceil.
\]
In particular
\[
\eta_3(\varepsilon)=\frac{7\varepsilon}{18\bigl\lceil 27\varepsilon^{-1}/14-3/2\bigr\rceil},
\]
and for \(\varepsilon<1/2\), some absolute \(c>0\),
\[
\eta_n(\varepsilon)\ge c\,\frac{(7\varepsilon/9)^{n-1}}{(n-2)!}.
\]

### Theorem 1.1 (verbatim)

> Let \(f(X)\in\mathbb F_p[X]\) be a polynomial of degree \(n\ge 1\), and let
> \(\mathcal G\subseteq\mathbb F_p^*\) be a subgroup of order \(\tau\ge p^{3/7+\varepsilon}\) for some
> fixed \(\varepsilon>0\). Then
> \[
> S(\mathcal G;f)\ll\tau\,p^{-\eta_n(\varepsilon)},
> \]
> where \(\eta_n(\varepsilon)\) is defined by (1.5) and (1.6).

**Remark 1.2.** Linear polynomials are included, but stronger results exist (e.g. Shkredov).

**Remark 1.3.** If \(f\) has only \(r\) monomials, the bound holds with \(\eta_r(\varepsilon)\) in place of
\(\eta_n(\varepsilon)\).

### Companion lemmas (base of induction)

**Lemma 3.6 (monomials).** For \(f(X)=aX^n\) with \(a\neq 0\), \(n\ge 1\),
\[
S(\mathcal G;f)\ll\min\bigl\{p^{1/2},\,\tau^{1/2}p^{1/6}(\log p)^{1/6}\bigr\}.
\]
(Reduces to the linear case via \(d=\gcd(\tau,n)\).)

**Lemma 3.7 (binomials).** For \(f(X)=aX^m+bX^n\) with \(n>m\ge 1\) and \((a,b)\neq(0,0)\),
\[
S(\mathcal G;f)\ll\tau^{20/27}p^{1/9}.
\]
(If \(ab=0\), reduce to Lemma 3.6. Improves Weil for \(\tau\le p^{21/40}\); nontrivial for
\(\tau\ge p^{3/7+\varepsilon}\).)

### Answers to the four questions

**(i) Uniform over coefficients?** **Yes.** Stated for an arbitrary polynomial of degree \(n\);
the proof writes
\[
f(X)=a_r X^{n_r}+\cdots+a_1 X^{n_1},\qquad a_i\in\mathbb F_p^*,\quad n_r>\cdots>n_1\ge 1,
\]
and the inductive moment hypothesis (Lemma 3.2 / (3.3)) is for **all** nonzero vectors
\((a_1,\ldots,a_r)\). In particular \(f(x)=ax^2+bx\) with \(a,b\) ranging over \(\mathbb F_p^*\) is
covered uniformly (binomial base case).

**(ii) Degeneracy conditions?** Non-constant polynomials; exponents \(\ge 1\) (no constant
term in the sparse form). **Monomials and binomials are included**, not excluded — they
are the induction base. Sparse forms get a **stronger** \(\eta_r\) (Remark 1.3). No
generic-\(f\) caveat in Thm 1.1.

**(iii) \(\eta_2\) at \(\tau=p^{1/2}\).** Need \(\tfrac12\ge\tfrac37+\varepsilon\), i.e. \(\varepsilon\le\tfrac1{14}\).
At \(\varepsilon=\tfrac1{14}\):
\[
\eta_2\!\left(\tfrac1{14}\right)=\frac7{27}\cdot\frac1{14}=\frac1{54}.
\]
Hence \(S\ll\tau\,p^{-1/54}\). The direct binomial bound \(\tau^{20/27}p^{1/9}\) at
\(\tau=p^{1/2}\) gives the **same** relative saving \(p^{-1/54}\).

**(iv) Method / improvable for \(n=2\)?** Blend of **algebraic geometry** (absolute
irreducibility of auxiliary curves + Corvaja–Zannier-type count
\(\#\{F=0\}\le 4d^{4/3}p^{2/3}+3p\), Lemma 2.1) with **Bourgain induction** on the number of
monomials. Base \(r=1\): Shkredov; \(r=2\): sixth-moment count \(Q_3(m,n;\mathcal G)\). Not pure
Stepanov, not sum-product as the main engine. For \(n=2\) the bottleneck is the binomial
\(Q_3\) / AG input — better sixth-moment or better linear \(M(\Gamma)\) improves \(\eta_2\)
directly.

---

## 2. arXiv:2003.06165 — linear sums over small subgroups

**Cite.** D. Di Benedetto, M. Z. Garaev, V. C. Garcia, D. González-Sánchez,
I. E. Shparlinski, C. A. Trujillo, *New estimates for exponential sums over multiplicative
subgroups and intervals in prime fields*, arXiv:2003.06165.

**Correction.** This is **not** Kerr–Shparlinski. The bound is **not** \(H^{5/8+o(1)}\).

### Abstract / main claim (verbatim)

> Let \(\mathcal H\) be a multiplicative subgroup of \(\mathbb F_p^*\) of order \(H>p^{1/4}\). We show that
> \[
> \max_{(a,p)=1}\Bigl|\sum_{x\in\mathcal H}e_p(ax)\Bigr|\le H^{1-31/2880+o(1)},
> \]
> which improves a result of Bourgain and Garaev (2009).

### Theorem 3.1 (verbatim)

> Let \(\mathcal H\) be a multiplicative subgroup of \(\mathbb F_p^*\) of order \(H\) with
> \(p^{1/2}>H>p^{1/4}\). Then
> \[
> \max_{(a,p)=1}|S_a(\mathcal H)|\lesssim H^{2689/2880}\,p^{1/72}.
> \]
> In particular, when \(H>p^{1/4}\),
> \[
> \max_{(a,p)=1}|S_a(\mathcal H)|\lesssim H^{1-31/2880}.
> \]

**Notation.** \(A\lesssim B\) means \(|A|<B\,p^{o(1)}\) (equivalently: for every \(\varepsilon>0\),
\(|A|\le c(\varepsilon)\,B\,p^\varepsilon\)). Improves Bourgain–Garaev’s saving
\(175/9437184\) to \(31/2880\).

---

## 3. Shkredov — \(E_3(\Gamma)\) asymptotic (FFA 30, 2014)

**Cite.** I. D. Shkredov, *On exponential sums over multiplicative subgroups of medium
size*, Finite Fields Appl. **30** (2014) 72–87; arXiv:1311.5726.

### Definition of \(M(\Gamma)\)

\[
M(\Gamma):=\max_{\xi\neq 0}\Bigl|\sum_{x\in\Gamma}e^{2\pi i x\xi/p}\Bigr|.
\]

Higher energy:
\[
\mathsf E_3(\Gamma)=\sum_{x\in\mathbb F_p}(\Gamma\circ\Gamma)(x)^3.
\]

### Proposition 18 (verbatim)

> Let \(\Gamma\subseteq\mathbb F_p\) be a multiplicative subgroup, \(p^{1/2}\ll|\Gamma|\ll p^{3/4}\). Then
> \[
> \mathsf E_3(\Gamma)
> =\frac{|\Gamma|^6}{p^2}
> +O(|\Gamma|^3\log^3|\Gamma|)
> +O\bigl(p^{1/3}M^{4/3}(\Gamma)\,|\Gamma|^{5/3}\log^3|\Gamma|\bigr).
> \]
> Moreover, for any \(\Gamma\)-invariant set \(S\),
> \[
> \begin{aligned}
> \mathsf E_3(\Gamma,S)
> &=\frac{|\Gamma|^2|S|^4}{p^2}
> +O\Bigl(|S|^2|\Gamma|\log^3|\Gamma|+\frac{|S|^3 M^2(\Gamma)}{p}\Bigr)\\
> &\qquad+O\bigl(p^{2/3}M^{2/3}(\Gamma)|S|^2|\Gamma|^{-1/3}\log^3|\Gamma|\bigr),
> \end{aligned}
> \]
> and
> \[
> \mathsf E_3(S)
> =\frac{|S|^6}{p^2}
> +O(|S|^4|\Gamma|^{-1})
> +O\bigl(p|S|^3|\Gamma|^{-4/3}\log^3|\Gamma|\bigr).
> \]

(Remark 19: the \(p^{1/3}M^{4/3}|\Gamma|^{5/3}\) error is essentially tight under current
Stepanov-type intersection bounds.)

### Proof skeleton (enough to judge transfer)

1. Expand via Fourier:
   \[
   \mathsf E_3(\Gamma)
   =\frac1{p^2}\sum_{x,y}|\widehat\Gamma(x)|^2|\widehat\Gamma(y)|^2|\widehat\Gamma(x-y)|^2.
   \]
2. Peel main term \(t^6/p^2\) and error \(O(t^3 M^2/p)\).
3. Dyadic level sets of \(|\widehat\Gamma|\) on the remaining triple sum \(\sigma\).
4. Large level sets: Parseval \(\Rightarrow\) main-term size.
5. Small level sets: Stepanov-type intersection / convolution bounds
   (\(|\Gamma\cap(\Gamma+\delta)|\)-flavour) \(\Rightarrow\) the \(p^{1/3}M^{4/3}t^{5/3}\) term.

The paper’s main Thm 1 (\(M(\Gamma)\ll|\Gamma|^{1/2}p^{1/6}\log^{1/6}|\Gamma|\) for
\(|\Gamma|\le p^{2/3}\)) uses a **different** tool — weighted operators \(T^g_A\) / spectral
variational estimates — and does **not** derive \(M\) from \(E_3\). Prop 18 **inputs** \(M\)
into an \(E_3\) asymptotic.

### Transfer to \(\sum x_i=\sum y_i\) **and** \(\sum x_i^2=\sum y_i^2\)?

**Does not extend cleanly.** Prop 18 controls a single additive matching (triple additive
energy). Programme / Vinogradov \(R_3\) needs the joint diagonal system for exponents
\((1,2)\), i.e. \(Q_k((1,2);\Gamma)\) — OSV’s object, not Shkredov’s 1D Fourier analysis.
Replacing the expansion by a 2D Weyl/Vinogradov mean over \((t,u)\) is a different
argument.

---

## Cross-links

- Sweep context: [lit_sweep20_pointwise_FF_circle_annulus.md](lit_sweep20_pointwise_FF_circle_annulus.md)
- Annulus regime map: [live_routes_B2.md](live_routes_B2.md)
- Prior OSV reading: [lit_sweep13_growing_w_monodromy_V.md](lit_sweep13_growing_w_monodromy_V.md) §3.3
