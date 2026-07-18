# Pricing the S-sector: deterministic ceilings for polynomial word classes,
# and conservation of the kernel for arbitrary words

*2026-07-18. The per-rung certificate question of
`descent_certificate_roadmap.md` §2/§3, resolved into one theorem (for
polynomial word classes) and one precisely-stated obstruction (for
arbitrary words). Notation as in `rung_theorem.md`.*

## 1. Lemma (valuation parity) [THEOREM]

Let \(A,B\in\mathbb F_p[y]\). If \(A^2=y\,B^2\) in \(\mathbb F_p[y]\),
then \(A=B=0\).

*Proof.* If \(B\neq0\), the \(y\)-adic valuation of the right side is
\(2v_y(B)+1\), odd, while the left side has even valuation \(2v_y(A)\) —
contradiction. So \(B=0\), hence \(A^2=0\), hence \(A=0\). \(\square\)

(Equivalently: \(y\) is not a square in \(\mathbb F_p(y)\). This is the
polynomial-coefficient analogue of the fact that the norm form of the
quadratic extension is anisotropic.)

## 2. Theorem (deterministic S-ceiling, polynomial pair-parts) [THEOREM]

Suppose the received word's pair split is polynomial:
\(r_e,r_o\in\mathbb F_p[y]\) with \(\deg r_e\le D_e\),
\(\deg r_o\le D_o\). Then for every codeword pair \((q_0,q_1)\) **except
at most one** (the exact match \(q_0=r_e,\ q_1=r_o\), possible only if
\(r_e,r_o\) already lie in the component code spaces),
\[
S\;\le\;\deg\bigl(A^2-yB^2\bigr)\;\le\;
\max\bigl(2\max(m_0{-}1,D_e),\ 2\max(m_1{-}1,D_o)+1\bigr)\;=:\;\Sigma(D).
\]

*Proof.* \(A=q_0-r_e\) and \(B=q_1-r_o\) are polynomials of the displayed
degrees. By the Lemma, \(P:=A^2-yB^2\equiv0\) iff \(A=B=0\), the exact
match. Otherwise \(P\) is a nonzero polynomial and its zero set on
\(\mu_{n/2}\) (which contains all S-points) has size \(\le\deg P\).
\(\square\)

**[FACT-C] check.** Fiber words \(r=f(x^4)\) at \(n=32\) have
\(D_e=6,D_o=0\), so \(\Sigma=12\); over all \(10{,}984\) mixed list
members at \((32,5,a{=}6)\), \(p\in\{97,193\}\): observed
\(\max S=7\le12\) ✓ (S-histograms concentrated at \(\{4,\dots,7\}\)).

## 3. Theorem (priced rung and class quenched ceiling) [THEOREM]

Let \(r\) be a degree-\(\le D\) polynomial word on \(\mu_n\) (i.e. \(r\)
is the restriction of a polynomial of degree \(\le D\); the class
contains all codewords and their degree-\(\le D\) perturbations). Its
pair-split parts are polynomials of degree \(\le\lceil D/2\rceil\), and
this halves at every rung. Applying the rung identity
(`rung_theorem.md`) and the S-ceiling at each level:
\[
\Lambda_a(n,m;r)\;\le\;\Lambda^{\mathrm{int}}_{\lceil(a-\Sigma_1)/2\rceil}
\bigl(n/2;\cdot\bigr)\;+\;1,
\]
and iterating \(j\) rungs, the total threshold slack is
\(\sum_{i\le j}\Sigma_i\le 4\max(D,m)+2j\): **for degree-\(\le D\)
polynomial words the census obeys the interleaved tower recursion
exactly, up to an additive slack \(O(D+\log n)\) in the agreement
threshold and \(+1\) per rung for the exact-match pair.** At deployed
scale (\(a\sim10^6\), \(D,\log n\) small) the slack is negligible: this
is a deployed-scale-valid, word-class-uniform quenched ceiling — the
descent's first theorem-backed product beyond toy scale.

## 4. The obstruction for arbitrary words [DERIV — kernel conserved]

For arbitrary \(r\), the pair parts \(r_e,r_o\) are arbitrary words, so
\(A,B\) carry no degree structure and \(P\) is not a polynomial: the
S-points are not the zero set of any bounded-degree object, and no
Weil/degree argument applies. Worse, the S-census is *self-referential*:
\(S\)-conditions \(A(y)=\pm s(y)B(y)\) at \(s(y)=\sqrt y\in\mu_n\) are
exactly the odd-part agreement conditions of the original level-\(n\)
problem, so a word-uniform subcritical S-bound at one rung **is** a
worst-case list bound in the band at that level. The descent conserves
the kernel; it does not dilute it. What the descent adds for the worst
case is (i) exact transport of the maximization (the pair split is a
bijection of word spaces), (ii) the class theorem of §3 covering the
polynomial stratum at all scales, and (iii) the reduction of the
residual to a single, minimal statement: *word-uniform subcritical
S-emptiness*, empirically clean through two rungs and now theorem-backed
on the polynomial stratum.

## 5. Consequences for assembly, and relation to rs-mca

The §3 ceiling is the descent-side analogue of rs-mca Paper B v4's
"theorem-backed high-agreement boundary layer," proved by a different
mechanism (valuation parity + rung identity vs tangent/interleaved
uniqueness), and valid at *all* agreements for the class rather than
only the high-agreement range — the two should be compared and
cross-cited before any packet claims [OPEN, mechanical]. Deployed
assembly strategy update: run the KoalaBear-list assembly **for the
polynomial word class first** (fully theorem-backed by §3 + the audited
\(a_0=1116046\)); the arbitrary-word extension is gated on the kernel,
now stated in its minimal S-form in §4.
