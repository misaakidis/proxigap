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
threshold and \(+1\) per rung for the exact-match pair.** **CORRECTION (2026-07-18, caught during assembly attempt) [REFUTED as
useful]:** this ceiling is *dominated by the trivial degree argument*.
For a polynomial word of degree \(\le D\), \(c-r\) is a polynomial of
degree \(\le\max(m-1,D)\), so \(\Lambda_a(r)\le1\) outright for
\(a>\max(m-1,D)\) — one line, no descent; and for \(a\le\max(m,D)\)
the slack \(\Sigma_P\approx\max(m,D)\) makes the recursion vacuous
(at the deployed row \(m=k=2^{20}\), so \(\Sigma_P\approx m\gg g\)).
The polynomial stratum is the *trivial* stratum of the list problem.
What survives of this section: the Lemma (§1) and the S-ceiling (§2)
are true and explain the toy-scale observations; the deployed-scale
"product" claim is retracted.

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
assembly strategy update (post-correction): the polynomial class gives
only the trivial one-line ledger \(\Lambda_{a_0+1}\le1\le B^*\) for
degrees \(\le a_0\) — record it, do not oversell it. The contentful
class for deployed assembly is the **quotient-symmetric (fiber) class**
\(r=f(x^t)\): it is closed under descent (fiber words descend to fiber
words with \(r_o=0\)), its even-sector recursion is exact at every
rung with no degree hypotheses, and its per-rung S-census showed
ceilings (max \(S=7\)) *below* the degree bound at toys — suggesting a
quotient-graded S-ceiling (per-fiber restriction of \(P\)) as the next
theorem target. The arbitrary-word extension remains gated on the
kernel (§4), whose statement is unaffected by this correction.


## 6. Rate-1/2 prize-shape toy [FACT-C, `verify_rate_half.py`, 2026-07-18]

First experiment at the deployed *shape* (rate 1/2: \(n{=}16,m{=}8\),
excess small; annealed crossover at \(a\approx10\)); 60 words/class,
\(p\in\{97,193\}\), rung identity asserted per member (all PASS):

- **Subcritical (\(a=11,12\)): S-sector empty** in all classes at both
  primes — the fifth and sixth thresholds at which subcritical
  S-emptiness holds, now including the prize shape. Fiber words keep a
  small \(p\)-persistent condensate residue (max \(|L|=1\)).
- **Near-critical (\(a=10\)): the fiber-class \(S=4\) atom — CORRECTED
  READING (2026-07-18).** Direct interrogation refuted the first
  interpretation: the even-\(S\) pattern is a *threshold-parity
  artifact* (every \(S>0\) member has total agreement exactly \(10\)),
  and S-points do **not** fill cosets (majority pattern: one full
  \(\{\pm y\}\) coset + two scattered points, \(48{:}16\) at
  \(p{=}97\)). The atom's true mechanism is the **E-lemma in
  disguise**: for even pair-words (\(r_o=0\)), interleaved agreement at
  \(y\) requires \(q_1(y)=0\), so mixed members have
  \(\mathrm{agr}^{(2)}\le\deg q_1\le m_1-1\), forcing
  \[
  S\;\ge\;a-2(m_1-1)
  \]
  — at the toy, \(S\ge10-6=4\), the observed atom, exactly.

**Consequence for the class staircase (sharpened target).** The
coset-pattern shortcut is dead, but the E-lemma bound derives the
correct pricing threshold at deployed scale: at the KoalaBear-list first
rung (\(m_1=2^{19}\), \(a=a_0{+}1=1116047\)), **every mixed member
needs \(S\ge a-2(m_1-1)=67473=g+2\)** twisted hits. The class
staircase's one remaining theorem is therefore precisely:
\[
\#\{(q_0,q_1):\ S\ge g+2\ \text{against a fiber word}\}\;\le\;
\text{per-rung budget},
\]
a \(g\)-scale collision count of exactly the prefix-floor shape the
audited v13 entropy calculus handles — with the threshold now *derived*
from the E-lemma rather than assumed. [OPEN: prove the priced bound.]


## 7. No-go for annealed pricing; the almost-all-f reformulation
*(2026-07-18, from the attempted proof of the §6 priced bound)*

**No-go lemma [DERIV].** At deployed shape (\(h=m=2^{20}\),
\(s_0=g+2=67473\)), every word-independent (union/anchor/annealed)
bound on \(T(s_0)=\#\{(q_0,q_1):S\ge s_0\}\) is vacuous:
\(s_0<m\) makes the \(S\)-system underdetermined, giving
\(T\le\binom h{s_0}2^{s_0}p^{m-s_0}\approx2^{3.1\times10^7}\) against
a \(2^{58}\) budget; adding the E-point conditions
(\(2e+s\ge a\Rightarrow\) overdetermined by \(g{+}1\)) still leaves a
pattern count \(\approx2^{1.3\times10^6}\). This is structural: the
fiber class contains the near-unsafe witnesses, so no word-independent
argument can separate \(a_0\) from \(a_0{+}1\). **The class-staircase
theorem is the kernel restricted to the class** — "one theorem away"
must be read with that weight.

**The tractable weakening [OPEN, next]: almost-all fiber words.**
Average over the class disorder \(f\) (uniform on
\(\mathbb F_p^{h/\tau}\)): for a fixed pair, S-conditions at points in
*distinct* \(f\)-cells are independent over \(f\) (probability
\(\le2/p\) each), while conditions inside one cell share the value
\(f(\mathrm{cell})\) and their consistency becomes a *pair-only
polynomial condition on the coset* — the quotient-locator mechanism of
rs-mca Paper A, now appearing inside the safe-side S-census, and exactly
where Weil/coset pricing bites. The moments
\(\mathbb E_f[T],\ \mathbb E_f[T^2]\) are therefore computable
exponential-sum counts (the §A.5.3 coincidence machinery is the
\(T^2\) tool), and concentration would give an
**almost-all-fiber-words staircase**: all but an explicit \(o(1)\)
fraction of the class is safe at \(a_0+1\), with the exceptional set
containing (and hopefully characterized by) the unsafe witnesses.
Weaker than worst-case-class, but a real theorem plausibly within the
verified toolkit — and the natural meeting point of the two programs:
rs-mca's quotient locators price the intra-cell couplings, proxigap's
resonance calculus prices the pair coincidences in \(\mathbb E_f[T^2]\).

## 8. Toy moment probe — predictions (before `verify_almost_all_f.py`)

Primary DIRECTION item after T1–T5. Toy: \(n{=}16\), \(m{=}8\), fiber
\(r=f(x^4)\), \(a{=}10\), \(s_0=a-2(m_1-1)=4\) (E-lemma), \(p\in\{97,193\}\),
\(N_f=40\) disorders.

1. \(\mathbb E_f[T(s_0)]=O(1)\) or \(\ll1\) at \(a{=}10\); at \(a{=}11\)
   expect \(\approx0\) (subcritical S-empty already [FACT-C]).
2. Mild concentration: \(T\) mostly \(0/1\) or \(\mathrm{Var}/\mathrm{mean}^2\)
   not \(\gg1\).
3. (Deferred) distinct-cell S-hit averages \(\le2/p\) over \(f\).

**RESULTS (`verify_almost_all_f.py`, 2026-07-18) [FACT-C]: GO.**

| \(p\) | \(a\) | \(s_0\) | \(N_f\) | \(\mathbb E[T]\) | \(\mathbb E[T^2]\) | \(\mathrm{frac}(T{=}0)\) | \(\max T\) | S-hist |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 97 | 10 | 4 | 40 | 0.70 | 2.80 | 0.825 | 4 | \(\{4{:}28\}\) |
| 193 | 10 | 4 | 40 | 0.60 | 2.40 | 0.850 | 4 | \(\{4{:}24\}\) |
| 97 | 11 | 5 | 20 | 0 | 0 | 1.000 | 0 | empty |

Predictions 1–2 **HOLD** (\(\mathbb E[T]=O(1)\); \(\approx83\)–\(85\%\) of
fiber words have \(T=0\); at \(a{=}11\) identically zero). All observed
mixed survivors sit exactly on the E-lemma atom \(S=4\) — no higher-S
tail in this sample. Second-moment ratio \(\mathbb E[T^2]/\mathbb E[T]^2
\approx5.7\)–\(6.7\) (heavier than Poisson) comes from a thin
\(\max T=4\) tail on an otherwise near-zero base — still concentration
in the almost-all sense (explicit exceptional fraction \(\approx15\%\)
at near-critical \(a{=}10\); \(0\%\) one step subcritical).

**Verdict.** Toy evidence supports the almost-all-\(f\) program: most
fiber disorders are already safe at the E-lemma threshold; the
exceptional set is small and atom-structured. Next: prove
\(\mathbb E_f[T]\) / concentration at this shape (cell independence +
pair coincidences), then lift \(n\).
