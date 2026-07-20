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

## 3. Theorem (priced rung and class quenched ceiling) [RETRACTED]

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

## 9. Cell independence — predictions (before `verify_almost_all_f_p3.py`)

Deferred P3 from §8. Fiber \(r(x)=f(x^4)\) gives \(r_e(y)=f(y^2)\);
cell of \(y\in\mu_{n/2}\) is \(y^2\in\mu_{n/4}\). For fixed
\((q_0,q_1)\) with \(q_1(y)\ne0\):
\[
\mathbf 1_{\mathrm{hit}}(y)\iff f(y^2)\in\{q_0(y)\pm s(y)q_1(y)\}
\quad\Rightarrow\quad
\mathbb P_f[\mathrm{hit}(y)]\le 2/p.
\]
Distinct cells \(\Rightarrow\) independent over \(f\).

Toy: \(n{=}16\), \(m{=}8\), \(p\in\{97,193\}\), \(N_f{=}2000\),
\(N_{\mathrm{pairs}}{=}30\) random pairs.

1. **P3a.** Empirical mean hit rate \(\le 2/p\) (5% sampling slack).
2. **P3b.** Diff-cell: \(\mathbb E[I_y I_{y'}]\approx\mathbb E[I_y]\mathbb E[I_{y'}]\).
3. **P3c.** Same-cell joints visibly larger than diff-cell (dependence).

**RESULTS (`verify_almost_all_f_p3.py`, 2026-07-18) [FACT-C].**

| \(p\) | \(2/p\) | mean hit | \(\mathbb E[I_y I_{y'}]\) diff / prod | same / prod |
|---|---:|---:|---|---|
| 97 | 0.02062 | 0.02032 | \(4.04\cdot10^{-4}\) / \(4.12\cdot10^{-4}\) | \(2.95\cdot10^{-4}\) / \(4.15\cdot10^{-4}\) |
| 193 | 0.01036 | 0.01034 | \(1.20\cdot10^{-4}\) / \(1.07\cdot10^{-4}\) | \(1.81\cdot10^{-4}\) / \(1.07\cdot10^{-4}\) |

- **P3a HOLD** (mean hit \(\le 2/p\) both primes).
- **P3b HOLD** (diff-cell joint \(\approx\) product).
- **P3c FAIL in predicted direction at \(p{=}97\)** — same-cell joint can be
  *smaller* than the product (anti-correlation when the two target
  2-sets for \(f(\mathrm{cell})\) are disjoint). At \(p{=}193\) same-cell
  joint exceeds the product. Dependence is real; the sign is not
  uniformly positive. **Better for moments:** intra-cell coupling can
  suppress multi-hits inside a cell.

## 10. First-moment sketch for \(\mathbb E_f[T]\) [DERIV]

Notation at a fixed rung half-domain of size \(h=n/2\). Fiber disorder
\(f\) uniform on \(\mathbb F_p^{h/\tau}\) (\(\tau=t/2\) after even
push-down; toy \(\tau=2\), \(h/\tau=4\) cells). For a pair
\((q_0,q_1)\) with \(q_1\not\equiv0\),
\[
S=\sum_{y\in\mu_h}\mathbf 1_{\mathrm{hit}}(y),\qquad
T=\#\{(q_0,q_1):\ S\ge s_0\}.
\]
Write \(\mu_h=\bigsqcup_{c}\mathrm{Cell}(c)\) by \(c=y^2\).

**Lemma (per-point hit).** If \(q_1(y)\ne0\) then
\(\mathbb P_f[\mathrm{hit}(y)]\le 2/p\). If \(q_1(y)=0\) the point is
not an S-contributor (E-lemma regime). [FACT-C: §9.]

**Lemma (diff-cell independence).** For \(y,y'\) in distinct cells,
\(\mathbf 1_{\mathrm{hit}}(y)\) and \(\mathbf 1_{\mathrm{hit}}(y')\) are
independent over \(f\). [FACT-C: §9.]

**Intra-cell.** Conditions in one cell share \(f(c)\); the event
"\(\ge k\) hits in \(\mathrm{Cell}(c)\)" is a Boolean condition on a
single field element against \(\le 2|\mathrm{Cell}|\) targets determined
by \((q_0,q_1)\) — a pair-only predicate (rs-mca quotient-locator shape).

**First-moment bound (toy shape).** Let \(\mathcal P\) be the set of
mixed pairs of the correct degree. Then
\[
\mathbb E_f[T]
=\sum_{(q_0,q_1)\in\mathcal P}
\mathbb P_f[S\ge s_0].
\]
Partition \(S=\sum_c S_c\) by cells. On the event that each cell
contributes at most \(1\) hit (the typical regime when targets disagree —
§9 anti-correlation), \(S\) is a sum of independent Bernoulli(\(\le2/p\))
across cells, so
\[
\mathbb P_f[S\ge s_0]
\le\binom{C}{s_0}\Bigl(\frac2p\Bigr)^{s_0},
\]
\(C=\#\)cells. At the toy (\(C=4\), \(s_0=4\), \(p=97\)):
\(\binom44(2/97)^4\approx1.8\cdot10^{-7}\). Multiplying by
\(|\mathcal P|\le p^{m_0+m_1}-p^{m_0}\) (\(m_0{=}4,m_1{=}3\Rightarrow
\sim p^7\)) gives a crude union
\[
\mathbb E_f[T]\;\lesssim\;p^7\cdot(2/p)^4\;=\;16\,p^3,
\]
which is **vacuous** at toy (\(16\cdot97^3\sim10^7\)) — the same
structural underdetermination as the no-go lemma, now at the averaged
level unless one restricts \(\mathcal P\) to the E-lemma window
(pairs that can reach agreement \(a\) at all).

**Sharpening (the live cut).** Only pairs that already meet the
list-decoding interpolation constraints for some fiber \(r\) can enter
\(T\). Equivalently, enumerate by choosing \(s_0\) hit cells and solving
for \((q_0,q_1)\) — the §6 rate-half atom count. Empirically
\(|\{(q_0,q_1):S=4\}|\) per \(f\) has mean \(0.6\)–\(0.7\) (§8), so the
effective \(|\mathcal P_{\mathrm{live}}|\) after interpolation is
\(O(p^{O(1)})\) with a small constant, not \(p^7\). **Open:** replace
the empirical live-pair count by a Weil/interpolation bound so that
\[
\mathbb E_f[T]\;\le\;O\bigl(C^{s_0}(2/p)^{s_0}\cdot\#\{\text{pairs fixed by }s_0\text{ hits}\}\bigr)
\]
is \(o(1)\) (or \(\le\) budget) at the prize \(s_0=g+2\).

**Status.** Lemmas for the \(f\)-average of a *fixed* pair are in place
(§9). Closing \(\mathbb E_f[T]\) needs the live-pair / interpolation
count — next theorem target, not more toys at \(n{=}16\).

## 11. Live-pair atom count — predictions (before `verify_live_pair.py`)

At the toy atom \(a{=}10\), \(s_0{=}4\): mixed survivors need
\(\mathrm{agr}^{(2)}=3\) and \(S=4\) (since \(2\cdot3+4=10\) and
\(\mathrm{agr}^{(2)}\le\deg q_1\le3\)). So \(q_1=\lambda\pi_E\) for a
3-set \(E\subset\mu_8\), and \(q_0\) meets 3 E-conditions plus 4 signed
S-conditions — **7 constraints on 5 unknowns**, excess 2.

Config count \(N_{\mathrm{cfg}}=\binom83\binom54 2^4=4480\).
Heuristic \(\mathbb E[T]\approx N_{\mathrm{cfg}}/p^2\)
(\(p{=}97\Rightarrow0.48\); \(p{=}193\Rightarrow0.12\)).

1. **P1.** Atom rigidity: every counted member has \(\mathrm{agr}^{(2)}=3\), \(S=4\).
2. **P2.** Heuristic order-matches empirics (§8: \(0.70/0.60\)).
3. **P3.** Exhaustive solve over \((E,\Sigma,\varepsilon)\) reproduces
   \(\mathbb E_f[T]\) within sampling error [FACT-C target].

**RESULTS (`verify_live_pair.py`, 2026-07-18) [FACT-C]: GO.**
Same fiber sampler / seed as §8. Solve vs list enumerator match
bit-for-bit on every sample.

| \(p\) | \(\mathbb E[T_{\mathrm{solve}}]\) | \(\mathbb E[T_{\mathrm{list}}]\) | match | heur \(N_{\mathrm{cfg}}/p^2\) | atom rigid | free cfgs |
|---|---:|---:|---|---:|---|---:|
| 97 | 0.70 | 0.70 | yes | 0.476 | yes | 0 |
| 193 | 0.60 | 0.60 | yes | 0.120 | yes | 0 |

- **P1 HOLD.** Every solved survivor has \((\mathrm{agr}^{(2)},S)=(3,4)\).
- **P2 PARTIAL.** Heuristic underestimates (esp. \(p{=}193\)): excess-2
  rank drop / config bias inflates the mean above \(N_{\mathrm{cfg}}/p^2\).
  Still the right scale at \(p{=}97\).
- **P3 HOLD.** Live-pair atom enumeration **is** the list count — no
  ghost solutions, no missed members.

## 12. Live-pair theorem (toy shape; lift target)

**Theorem sketch [CLAIM → to prove].** Fix even fiber \(r=f(x^t)\) on
\(\mu_n\), rate-half degrees \((m_0,m_1)\), threshold \(a\), and
E-lemma floor \(s_0=a-2(m_1-1)\). At the atom
\((\mathrm{agr}^{(2)},S)=(m_1-1,s_0)\) with \(2(m_1-1)+s_0=a\):

1. **Rigidity.** Every mixed list member with \(S\ge s_0\) at agreement
   \(\ge a\) sits on this atom (no higher-\(S\) / lower-\(\mathrm{agr}^{(2)}\)
   trade in the toy; lift needs an E-lemma converse).
2. **Enumeration.** Members are in bijection with configs
   \((E,\Sigma,\varepsilon)\) where \(E\subset\mu_{n/2}\), \(|E|=m_1-1\),
   \(\Sigma\subset\mu_{n/2}\setminus E\), \(|\Sigma|=s_0\),
   \(\varepsilon\in\{\pm1\}^{s_0}\), such that the \(m_0+1\) unknowns
   \((q_0,\lambda)\) solve the \(m_1-1+s_0\) linear conditions
   (\(q_1=\lambda\pi_E\)).
3. **Excess.** Constraint excess
   \(\delta=(m_1-1+s_0)-(m_0+1)\) equals \(2\) at the toy
   (\(7-5\)). Generic full-rank ⇒ each config contributes with
   probability \(p^{-\delta}\), hence
   \[
   \mathbb E_f[T]\;=\;N_{\mathrm{cfg}}\cdot p^{-\delta}\cdot\bigl(1+O(p^{-1/2})\bigr)
   \]
   under a Weil/character estimate on the resultant of the excess
   equations. **EMPIRICALLY FALSE at toy (§13): \(\mathbb E[T]\) stays
   \(O(1)\) while \(p^{-2}\) drops; design matrices are always full rank,
   so the failure is fiber-structured dependence among the excess
   equations, not combinatorial rank drop.** Do not cite the displayed
   main term as a theorem.
4. **Lift.** At prize \(s_0=g+2\) the same *enumeration* shape still
   applies; the pricing must use whatever corrected \(\rho(p)\) replaces
   \(p^{-\delta}\). Closing almost-all-\(f\) may go through concentration
   even if \(\mathbb E[T]\not\to0\).

**Status.** Toy bijection [FACT-C]. Analytic \(p^{-\delta}\) main term
**retracted** pending a structural rewrite (§13).

## 13. Effective excess \(\delta_{\mathrm{eff}}\) — PREDICTIONS (before `verify_live_pair_delta.py`)

Define the per-config success rate
\[
\rho(p)=\mathbb E_f\bigl[\#\{\text{ok configs}\}\bigr]/N_{\mathrm{cfg}}
\]
and \(\delta_{\mathrm{eff}}(p)=-\log\rho(p)/\log p\). Under generic
full-rank excess-2, \(\rho\sim p^{-2}\) so \(\delta_{\mathrm{eff}}\to2\).
P2 bias at small \(p\) says \(\delta_{\mathrm{eff}}<2\).

Predictions (toy atom, \(N_{\mathrm{cfg}}=4480\), \(n_f\ge40\), same
fiber sampler as §11):
1. **P1.** \(\delta_{\mathrm{eff}}(97)\in[1.6,1.9]\) (matches
   \(\mathbb E[T]\approx0.70\Rightarrow\rho\approx0.70/4480\),
   \(\delta_{\mathrm{eff}}\approx1.82\) if one-ok-config-per-pair).
2. **P2.** \(\delta_{\mathrm{eff}}(p)\) **increases** toward 2 on
   \(\{97,193,257,353,641\}\) (Weil main term emerges).
3. **P3.** Mean ok-configs per \(f\) equals \(\mathbb E[T]\) (no multi-
   config collisions on the same pair) — already suggested by free\(=0\)
   and solve≡list; re-check while measuring \(\rho\).
4. **P4.** Fraction of configs with column-rank \(<5\) on the \(7\times5\)
   matrix (before rhs) is \(O(1/p)\) or smaller — structural deficiency
   is not the dominant bias.
5. **P5 (concentration, before re-run).** \(\mathrm{frac}(T{=}0)\ge0.7\)
   on the same prime set; \(\mathbb E[T^2]/(\mathbb E[T])^2=O(1)\)
   (no heavy tail) — needed if we pivot from vanishing mean to
   Markov-on-second-moment.

**RESULTS (`verify_live_pair_delta.py`, 2026-07-18) [FACT-C]: P2 FAILED
(headline).** \(n_f=40\), same fiber sampler. Rank deficiency is absent;
ok-count equals \(T\) on every sample; the \(p^{-2}\) main term is
**false** at this toy.

| \(p\) | \(\mathbb E[T]\) | \(\rho\) | \(\delta_{\mathrm{eff}}\) | \(p^{-2}\) | \(\rho/p^{-2}\) | rank\(<5\) |
|---|---:|---:|---:|---:|---:|---:|
| 97 | 0.70 | \(1.56\cdot10^{-4}\) | 1.92 | \(1.06\cdot10^{-4}\) | 1.5 | 0 |
| 193 | 0.60 | \(1.34\cdot10^{-4}\) | 1.69 | \(2.68\cdot10^{-5}\) | 5.0 | 0 |
| 257 | 0.70 | \(1.56\cdot10^{-4}\) | 1.58 | \(1.51\cdot10^{-5}\) | 10 | 0 |
| 353 | 0.30 | \(6.70\cdot10^{-5}\) | 1.64 | \(8.03\cdot10^{-6}\) | 8.3 | 0 |
| 641 | 0.30 | \(6.70\cdot10^{-5}\) | 1.49 | \(2.43\cdot10^{-6}\) | 28 | 0 |

- **P1** mild miss / edge: \(\delta_{\mathrm{eff}}(97)=1.92\) (band was
  \([1.6,1.9]\)); the derived \(\rho\) from \(\mathbb E[T]/N_{\mathrm{cfg}}\)
  is fine — the band was just tight.
- **P2 FAILED in direction.** \(\delta_{\mathrm{eff}}\) *falls* with \(p\)
  because \(\mathbb E[T]\) stays \(O(1)\) (0.3–0.7) instead of decaying
  like \(N_{\mathrm{cfg}}/p^2\). Equivalently \(\rho\) is roughly flat at
  \(\sim10^{-4}\), while \(p^{-2}\) drops by \(\sim40\times\) from 97 to
  641. The Weil-style main term of §12.3 is **empirically false** on this
  atom; bias is not a small \(O(p^{-1/2})\) correction.
- **P3 HOLD.** \(\#\{\text{ok configs}\}=T\) on every \(f\) (no
  multi-config collisions).
- **P4 HOLD, stronger.** \(0/4480\) configs have column-rank \(<5\) at
  every tested \(p\) — the \(7\times5\) design is always full rank 5.
  Bias is entirely in the *rhs / fiber-structured* excess equations, not
  in combinatorial rank drop.

**Consequence for the north star.** Closing almost-all-\(f\) via
\(\mathbb E[T]=N_{\mathrm{cfg}}p^{-\delta}(1+O(p^{-1/2}))\) is the wrong
shape at toy. Need either (i) a structural (condensate / quotient)
decomposition of the live atom whose main term is \(p\)-independent at
this scale, with gas \(p^{-\delta}\) on top, or (ii) a second-moment /
concentration argument that does not require \(\mathbb E[T]\to0\). Kill
criterion in `DIRECTION.md` (pivot if \(\mathbb E[T]\) stays \(\gg1\)
with no concentration) is **approached**: means are \(O(1)\), so check
\(\mathrm{frac}\{T=0\}\) / \(\mathbb E[T^2]\) next before claiming a
budget.

## 14. Fiber-codimension split — PREDICTIONS then RESULTS

Hypothesis (script docstring of `verify_live_pair_delta.py`, recorded
before codim run): the 4-dimensional fiber RHS subspace
(\(r_e(y)=f(y^2)\)) meets the rank-5 row space in codimension 1 or 2,
with \(p\)-independent counts \(N_1,N_2\), so
\[
\mathbb E[\#\mathrm{ok}]\;\approx\;N_1/p+N_2/p^2
\]
rather than \(N_{\mathrm{cfg}}/p^2\).

**RESULTS (`verify_live_pair_delta.py codim`, 2026-07-18) [FACT-C]: GO
— shape explained.** On every tested \(p\):

\[
N_1=96,\qquad N_2=4384,\qquad N_1+N_2=4480
\]
(exactly the full config set; histogram \(\{1{:}96,\ 2{:}4384\}\)).

| \(p\) | \(N_1/p+N_2/p^2\) | \(\mathbb E[T]\) (§13) | ratio |
|---|---:|---:|---:|
| 97 | 1.46 | 0.70 | 0.48 |
| 193 | 0.62 | 0.60 | 0.97 |
| 257 | 0.44 | 0.70 | 1.59 |
| 353 | 0.31 | 0.30 | 0.98 |
| 641 | 0.16 | 0.30 | 1.87 |

The §13 flat-\(\rho\) / falling-\(\delta_{\mathrm{eff}}\) phenomenon is the
**\(N_1/p\) term dominating** as \(p\) grows (96 configs of fiber-codim 1).
Naive \(p^{-2}\) ignored them. Residual factor-\(\sim2\) mismatch at
\(n_f{=}40\) shrinks at \(n_f{=}200\) (table below) — sampling noise, not
a second leading term.

| \(p\) | \(N_1/p+N_2/p^2\) | \(\mathbb E[T]\) (\(n_f{=}200\)) | \(\mathrm{frac0}\) |
|---|---:|---:|---:|
| 97 | 1.46 | 0.92 | 0.770 |
| 193 | 0.62 | 0.52 | 0.870 |
| 353 | 0.31 | 0.34 | 0.915 |
| 641 | 0.16 | 0.22 | 0.945 |

**Corrected live-pair shape [DERIV].**
\[
\mathbb E_f[T]\;=\;\Theta(N_1/p)+\Theta(N_2/p^2)
\]
with \(N_1=96\) combinatorial at this toy. Almost-all-\(f\) / Weil work
should price the **codim-1 stratum** (leading \(1/p\)) and treat codim-2
as lower order — not a uniform \(p^{-2}\) over all configs. Identifying
the 96 configs geometrically is §15.

## 15. Geometric ID of the 96 — PREDICTIONS (before `verify_live_pair_N1.py`)

Cells of \(\mu_8\): the 4 antipodal pairs \(\{y,-y\}\) (equivalently
fibers of \(y\mapsto y^2\) onto \(\mu_4\)). Fiber \(r_e\) is constant on
each cell. \(E\) has 3 points; types:
- **pair+sing:** one full cell + one singleton — \(\binom41\binom31\cdot2=24\);
- **3-sing:** three singletons from three cells — \(\binom43\cdot2^3=32\).

Predictions:
1. **P1.** All 96 are a single \(E\)-type (not mixed); candidate
   \(24\times4\) (pair+sing) or \(32\times3\) (3-sing).
2. **P2.** Within that type, the codim-1 condition is a sign/cell
   alignment rule on \(\Sigma\) (e.g. \(\Sigma\) omits the mate of the
   singleton, or contains a prescribed antipodal pair) — a
   \(p\)-independent Boolean predicate with exact count 96.
3. **P3.** The same 96 combinatorial types appear at \(p=97\) and
   \(p=641\) (cell combinatorics, not arithmetic of \(p\)).
4. **P4.** Among the 96, \(\Sigma\) always contains at least one full
   antipodal cell (stronger than the weak 3456 count for all configs).

**RESULTS (`verify_live_pair_N1.py`, 2026-07-18) [FACT-C].**
Identical at \(p{=}97\) and \(p{=}641\). Cells of \(\mu_8\) are \(\mu_4\)
via \(y\mapsto y^2\).

| stratum | \# of the 96 | \(E\)-geometry | omit | \(\Sigma\) |
|---|---:|---|---|---|
| **pair+sing** | 32 | full cell \(c\) + singleton in cell \(-c\) (8 such \(E\); all of them) | mate of the singleton (forced) | the other two cells, complete (forced) |
| **3-sing** | 64 | 16 of 32 one-per-cell \(E\)'s (4 per cell-triple) | mate of some \(E\)-point | two mates + one fresh full cell |

- **P1 FAILED** (as a single type): split \(32+64\), not one \(E\)-type.
- **P2 PARTIAL:** universal necessary rule — **omitted point is always
  an antipodal mate of an \(E\)-point**. For pair+sing, \(E\)-sets are
  completely classified by \(c_{\mathrm{sing}}=-c_{\mathrm{full}}\) in
  \(\mu_4\) [FACT-C, exact]. Sign patterns: exactly 4 of 16 per such
  \(E\) land in \(N_1\) (which 4 still [OPEN]). For 3-sing, the 16
  special \(E\) among 32 are [OPEN] in canonical form (not Z-order
  halves).
- **P3 HOLD.**
- **P4 HOLD** (pair+sing: 2 full cells; 3-sing: 1 full cell).

**Counting check.** Pair+sing: \(4\) choices of \(c\in\mu_4\), \(2\)
singletons in \(-c\), \(4\) good sign patterns \(\Rightarrow 4\cdot2\cdot4=32\).
Three-sing: \(16\) special \(E\times 4\) patterns \(\Rightarrow 64\).
Total \(96\).

**Next.** (i) Name the 4 good sign patterns and the 16 three-sing \(E\)
without chart dependence; (ii) prove fiber-codim\(=1\) on this set and
\(=2\) off it; (iii) price \(\mathbb E[T]\) as
\(32\cdot\rho_{\mathrm{ps}}+64\cdot\rho_{3\mathrm{s}}\) with leading \(1/p\).

**RESULTS (`verify_live_pair_N1.py`, 2026-07-18) [FACT-C]: P1 FAIL;
P3–P4 HOLD; geometry of \((E,\Sigma)\) identified; signs still open.**

Identical at \(p\in\{97,641\}\):

| stratum | \(N\) | \(E\)-type | omitted point | \(\Sigma\) cells |
|---|---:|---|---|---|
| A | 64 | 3-sing (3 cells × 1 pt) | mate of one \(E\)-point | 1 fresh full cell + 2 mates of the other \(E\)-pts |
| B | 32 | pair+sing (1 full + 1 sing) | mate of the \(E\)-singleton | the other 2 cells, both full |

- **P1 FAILED.** Two \(E\)-types, not one (\(64+32=96\)).
- **P2 PARTIAL.** The *support* \((E,\Sigma)\) is a \(p\)-independent
  Boolean rule as in the table (verified: every N1 member matches; the
  raw “omit-mate ∧ \(\Sigma\) has a full cell” predicate is necessary but
  over-counts — 1920 configs, precision \(96/1920=1/20\)). Sign patterns
  further thin to exactly 96; no one-line sign rule isolated yet
  (histogram in `verify_live_pair_N1.py`).
- **P3 HOLD.** Same type counts and rule histogram at \(p=97\) and \(641\).
- **P4 HOLD.** Every N1 config has \(\ge1\) full antipodal cell in
  \(\Sigma\) (stratum A: exactly 1; stratum B: exactly 2).

**Confirmation with \(n_f{=}200\)** (same sampler; corrects §13/§14
undersampling): \(\mathbb E[T]\in\{0.92,0.52,0.34,0.22\}\) at
\(p\in\{97,193,353,641\}\), tracking \(N_1/p+N_2/p^2\) and rising
\(\mathrm{frac0}\in\{0.77,0.87,0.92,0.95\}\).

**Next algebraic cut.** Closed-form sign predicate on strata A/B (so
\(N_1=96\) becomes a theorem, not a count), then Weil on the leading
codim-1 stratum only.

## 16. Sign / 3-sing dictionary — PREDICTIONS (before `verify_live_pair_signs.py`)

Working in \(\mu_8=\langle g\rangle\), cells \(\mu_4=\{y^2\}\cong\{1,i,-1,-i\}\).
Tonelli on antipodes satisfies \(\sqrt{-y}/\sqrt y=\sqrt{-1}=:i\) (fixed branch).

1. **P1 (pair+sing signs).** For geometric \(E\) (\(c_{\mathrm{sing}}=-c_{\mathrm{full}}\)),
   the 4 good sign patterns are exactly those making the two full
   \(\Sigma\)-cells have **matching** \(\lambda\)-weights up to the
   \(i\)-twist:
   \(\varepsilon_y\sqrt y\,\pi_E(y)=\varepsilon_{-y}\sqrt{-y}\,\pi_E(-y)\)
   on neither cell, but a cross-cell ratio condition — or equivalently
   a fixed 4-element subgroup of \(\{\pm1\}^4\). Predict: the good set
   is a coset of a rank-2 subgroup (size 4).
2. **P2 (3-sing \(E\)).** The 16 special \(E\) are the 3-point sets whose
   discrete logs form a 3-term AP in \(\mathbb Z/8\mathbb Z\) **or** the
   complement of that class among one-per-cell triples (exactly one of
   these two size-16 classes).
3. **P3 (3-sing signs).** Given special \(E\) and omit-mate, exactly 4
   of 16 signs work; same “size-4 coset” shape as P1.
4. **P4.** Predicates are identical at \(p=97\) and \(p=641\).

**RESULTS (`verify_live_pair_signs.py`, 2026-07-18) [FACT-C]: dictionary
CLOSED — exact Boolean predicate, \(p\in\{97,641\}\).**

Write \(w(y)=\varepsilon_y\sqrt{y}\,\pi_E(y)\) (Tonelli branch as in the
solver). Cells \(=\mu_4\) via \(y\mapsto y^2\); \(\mu_8=\langle g\rangle\).

**Stratum A (3-sing) — 64 configs.**
1. \(E=\{g^a,g^{a+d},g^{a+2d}\}\) with \(d\not\equiv0\pmod8\) and three
   distinct cells (equivalently: one-per-cell and discrete logs form a
   3-term AP in \(\mathbb Z/8\mathbb Z\)) — exactly 16 such \(E\).
2. Omit the antipode of the AP **midpoint** \(g^{a+d}\).
3. \(\Sigma=\) mates of the two endpoints \(+\) the fresh full cell.
4. Signs: \(w=w\) on the fresh antipodal pair, and \(w=-w\) on the two
   endpoint-mates.

**Stratum B (pair+sing) — 32 configs.**
1. \(E=\) full cell \(c\) + singleton in cell \(-c\) (8 such \(E\)).
2. Omit the antipode of the singleton; \(\Sigma=\) the other two cells.
3. Signs: if \((a_1,b_1)\), \((a_2,b_2)\) are the weight pairs
   \((w(y),w(-y))\) on the two \(\Sigma\)-cells (points ordered by
   Tonelli/sort), then
   \[
   (a_1,b_1)=-(a_2,b_2)
   \quad\text{or}\quad
   (a_1,b_1)=-(b_2,a_2).
   \]

**Verification.** The predicate selects exactly the 96 codim-1 configs
at both primes (no false positives/negatives). P1: signs are size-4
cosets **HOLD** (consequence of the weight rules). P2: 3-sing \(E=\)AP3
**HOLD**. P3 **HOLD**. P4 **HOLD**.

**P2 prediction refinement.** The earlier “AP or complement” fork
resolves to **AP only** (intersection 16/16).

**Next.** Promote the predicate to a lemma (why these weight matchings
force fiber-codim 1); then price \(\mathbb E[T]\sim 96/p\) leading term.

## 17. Why weight matchings force fiber-codim 1 — PREDICTIONS / RESULTS

**Setup.** Rank-5 config \(A\) (\(7\times5\)) has left nullity 2. Fiber-codim
equals the rank of the \(2\times4\) matrix of **cell-sums** of a left-null
basis (equivalently \(\mathrm{rank}([A|B])-\mathrm{rank}(A)\)).

**P1.** Every dictionary config (pred A/B) has proportional cell-sums
\(\Rightarrow\) fiber-codim \(=1\).

**P2.** Continuous weight pairing on the \(\lambda\)-column is *not*
enough: on the pairing variety \(\sim\) half the points have cd\(=1\) and
half cd\(=2\). The discrete ray \(w=\varepsilon W\) with
\(W_y=\sqrt{y}\,\pi_E(y)\) hits exactly 4 cd\(=1\) points — the dictionary
signs.

**P3.** On each of the 8 pair+sing geometries and each of the 16 AP3
\(E\)'s, exactly 4 of 16 signs have cd\(=1\), coinciding with pred A/B.

**RESULTS (`verify_live_pair_codim.py`, 2026-07-18) [FACT-C]: P1–P3 HOLD
at \(p\in\{97,193,641\}\).** Supporting probes only; closed form below.

### Weight-matching lemma [DERIV]

Every atom config omits one point \(\mathrm{om}\in\mu_8\). Write
\(\mathrm{Orth}=\{v:\sum v(y)\,p(y)=0\ \forall\deg\le3\,p\}\) on the
seven points (\(\dim=3\)) and
\(\rho(v)_c=\sum_{y\in\mathrm{cell}\,c}v(y)\). Then
\(\mathrm{rank}\,\rho=2\) always, so \(\dim\ker\rho=1\).

**Closed form of \(\ker\rho\).** Let \(m=-\mathrm{om}\) (singleton cell).
On the three full cells with pair representatives \(y_0,y_1,y_2\),
\[
v(m)=0,\qquad v(-y_i)=-v(y_i),\qquad
\alpha:=(v(y_i))_{i}=y\wedge y^{3}
\]
(i.e. \(\alpha_i=y_j y_k(y_k^{2}-y_j^{2})\)). Even polynomials give no
constraint on odd \(v\); the two odd conditions \(\langle\alpha,y\rangle=
\langle\alpha,y^{3}\rangle=0\) cut the three pair amplitudes to a line.

**Main equivalence.** With \(W_s=\varepsilon_s\sqrt{s}\,\pi_E(s)\),
\[
\text{fiber-codim}=1
\iff
\sum_{s\in\Sigma}v_{\mathrm{om}}(s)\,W_s=0.
\]
*Proof.* Left nullspace of the atom matrix is
\(\mathrm{Ker}_W=\{v\in\mathrm{Orth}:\langle v|_\Sigma,W\rangle=0\}\).
Fiber-codim \(=\dim\rho(\mathrm{Ker}_W)\). Since \(\dim\ker\rho=1\),
this equals \(1\) iff \(\ker\rho\subset\mathrm{Ker}_W\) iff the displayed
orthogonality. \(\square\)

**RESULTS (`verify_live_pair_lemma.py`, 2026-07-18) [DERIV+FACT-C].**
Closed form matches numeric \(\ker\rho\) on all 8 omits at
\(p\in\{97,641\}\). Orthogonality \(\Leftrightarrow\) fiber-codim\(=1\)
\(\Leftrightarrow\) §16 Boolean dictionary on all 4480 configs (0
mismatches; \(N_1=96\)).

The Boolean weight rules are the discrete cut of this one linear
condition on the ray \(W=\varepsilon\odot(\sqrt{\,\cdot\,}\,\pi_E)\); they
are no longer an independent mystery.

**Next.** Price live pairs; see §18 for the N2 correction.

## 18. Live-pair pricing — N2 does not pay \(p^{-2}\)

**PREDICTIONS (before `verify_live_pair_price.py`).**
Main term was conjectured \(M(p)=96/p+4384/p^{2}\) from *linear*
fiber-codim. For live pairs (`solve_atom_config`, λ≠0):

1. **P1.** N1 solve rate ≈ \(1/p\).
2. **P2.** N2 solve rate ≈ \(1/p^{2}\).
3. **P3.** \(\mathbb E[\#\mathrm{sol}]\approx M(p)\).

**RESULTS (`verify_live_pair_price.py` / census, 2026-07-18) [FACT-C]:
P1 HOLD; P2–P3 FAIL (headline).**

Linear fiber-codim \(2\) means \(\dim(V\cap\mathrm{col}(A))=2\), but on
that entire intersection \(\lambda\equiv0\) — **no live pairs**. Exact
enum of \(\ker(UB)\) (\(|\ker|=p^{2}\)) on \(12\) N2 configs at \(p{=}97\):
\(0\) live atoms. Empiric fiber census: \(0\) N2 atom-hits at
\(p\in\{97,193,641\}\).

| \(p\) | \(n_f\) | \(\mathbb E[T]\) | \(96/p\) | old \(M\) | N2 hits |
|---|---:|---:|---:|---:|---:|
| 97 | 100 | 0.64 | 0.99 | 1.46 | 0 |
| 193 | 80 | 0.25 | 0.50 | 0.62 | 0 |
| 641 | 80 | 0.20 | 0.15 | 0.16 | 0 |

(Sampling noise \(O(n_f^{-1/2})\) on \(\mathbb E[T]\); N2 emptiness is
exact on the tested ker enums.)

**Mechanism.** Fiber-codim counts \(Ax=Bf\) conditions. On N2 the
surviving flat lies in \(\{\lambda=0\}\), discarded by
`solve_atom_config`. On N1, \(\dim(V\cap\mathrm{col}(A))=3\) with a
\(1-O(1/p)\) live fraction, so fiber rate \(=p^{3}/p^{4}=1/p\).

**Corrected main term [DERIV].** Leading order \(96/p\); exact toy
formula in §19: \(96(p-1)/p^2\).

**Next.** See §19 (exact rate; no Weil at toy).

## 19. Exact N1 rate — no Weil error at the toy

**PREDICTIONS (before `verify_live_pair_weil.py`).**
1. **P1.** Each N1 config has fiber consistency \(H=\{f:\langle a,f\rangle=0\}\)
   (linear hyperplane from \(\mathrm{rank}(UB)=1\)).
2. **P2.** On \(H\), the solved \(\lambda\) is a homogeneous linear form
   \(\langle\ell,f\rangle\) nontrivial on \(H\).
3. **P3.** Live set \(=H\setminus\{\lambda=0\}\) has size \(p^3-p^2\), rate
   \((p-1)/p^2\). Total
   \(\mathbb E[\#\mathrm{atom\text{-}hits}]=96(p-1)/p^2=96/p-96/p^2\).
4. **P4.** Holds at \(p\in\{97,193,641\}\).

**RESULTS [FACT-C]: P1–P4 HOLD** (`verify_live_pair_weil.py`).
All 96 configs admit a linear \(\lambda\) fit with \(c_0=0\) and
\((\ell\bmod a)\ne0\).

**Consequence.** At this toy there is **no** character-sum / Weil error
in the first moment of atom hits: the indicator is the difference of two
linear conditions. The \(O(p^{-3/2})\) placeholder was unnecessary.

**Corrected exact main term [DERIV].**
\[
\mathbb E_f[\#\mathrm{atom\text{-}hits}]
=96\cdot\frac{p-1}{p^2}
=\frac{96}{p}-\frac{96}{p^2}.
\]

**Next.** (i) atom-hits vs distinct \((q_0,q_1)\) pairs (collision);
(ii) second moment \(\mathbb E[T^2]\); (iii) lift \(N_1(n,m,s_0)\) beyond
the toy \((16,8,4)\).

## 20. Second moment — antipodal blocks of 4

**PREDICTIONS (before `verify_live_pair_T2.py`).**
1. **P1.** \(T\in\{0,4\}\) always.
2. **P2.** Hits = antipodal \(\{E,-E\}\), each with complementary signs
   \(\{\sigma,-\sigma\}\) (2+2).
3. **P3.** \(\mathbb E[T^2]=4\,\mathbb E[T]=384(p-1)/p^2\).
4. **P4.** 12 antipodal cofire orbits (\(=96/8\)).

**RESULTS [FACT-C]** (`verify_live_pair_T2.py`, \(p\in\{97,193,641\}\)).
P1–P2 HOLD; \(T\in\{0,4\}\); active count \(\in\{0,2\}\); geometry hit
size always 2; cofiring \(E\)-pairs are antipodal. Hence P3 holds
conditionally on the §19 mean. Atom hits coincide with distinct pairs
at this density (no collision in §19 spot-check).

**Almost-all consequence.** Markov:
\(\mathbb P(T\ge 1)=\mathbb E[T]/4=24(p-1)/p^2\to0\).
Concentration is better than independent Bernoulli: the 96 indicators
collapse to 12 binary block indicators.

**Next.** See §21 (antipodal normals + n=32 lift).

## 21. Antipodals share normals; n=32 lift probe

### A. Block normals — PREDICTIONS / RESULTS (`verify_live_pair_blocks.py`)

1. **P1.** 96 N1 configs → 24 blocks of 4, one shared fiber normal each.
2. **P2.** Block \(=\{E,-E\}\times\{\sigma,-\sigma\}\).
3. **P3.** Same at \(p\in\{97,193,641\}\).

**RESULTS [FACT-C]: P1–P3 HOLD.** Sign transport \(E\to-E\) is not
global keep/flip [OPEN as closed form]; the block partition is enough
for \(\mathbb E[T^2]=4\mathbb E[T]\).

### B. Lift to \(n{=}32\) — PREDICTIONS / RESULTS (`verify_live_pair_lift32.py`)

Atom: \(m{=}16\), \(\mathrm{agr}^{(2)}{=}7\), \(s_0{=}4\), unknowns \(9\),
excess \(2\), fiber cells \(8\), \(N_{\mathrm{cfg}}\approx2.31\cdot10^7\).

1. **P1.** Design rank \(=9\) a.s.
2. **P2.** Fiber-codim \(\in\{1,2\}\) with positive cd-1 mass.
3. **P3.** cd-1 fraction \(p\)-independent.
4. **P4.** Record \(\widehat N_1\) and \(\widehat{\mathbb E}[T]\sim\widehat N_1(p-1)/p^2\).

**RESULTS [FACT-C]:**

| \(p\) | \(n_{\mathrm{samp}}\) | frac cd1 | \(\widehat N_1\) | \(\widehat{\mathbb E}[T]\) |
|---|---:|---:|---:|---:|
| 97 | 20000 | \(4.5\cdot10^{-4}\) | \(1.04\cdot10^4\) | \(\sim106\) |
| 193 | 15000 | \(4.0\cdot10^{-4}\) | \(9.2\cdot10^3\) | \(\sim48\) |
| 641 | 10000 | \(2.0\cdot10^{-4}\) | \(4.6\cdot10^3\) | \(\sim7\) |

P1 HOLD. P2 HOLD. P3 **PARTIAL** (same order, mild \(p\)-drift).
If \(\widehat N_1=O(10^4)\) stays \(p\)-bounded, then
\(\mathbb E[T]\sim N_1/p\to0\) at cryptographic \(p\) — almost-all
survives the lift *in scale*. Full N1 dictionary at \(n{=}32\) OPEN.

**Next.** See §22 (live rate + omit-mate).

## 22. n=32 N1 are live at rate \(1/p\); omit-mate necessary

**PREDICTIONS (before `verify_live_pair_lift32_rate.py`).**
1. **P1.** Sampled cd-1 configs have ambient live rate \(\approx 1/p\).
2. **P2.** No λ≡0-dead among cd-1 (unlike toy N2).
3. **P3.** Every N1 omits **exactly one** antipode of an \(E\)-point.
4. **P4.** \(E\) always has a cell doubleton (occupancy starts with 2).

**RESULTS [FACT-C]** (\(p\in\{97,193,641\}\)):
- On the consistency flat, \(\lambda\neq0\) fraction \(\approx1-1/p\) (all
  tested cd-1 are live-capable).
- Ambient live mean \(\approx1/p\).
- omit-mate count \(=1\) on every sample.
- \(E\)-occupancy types: \((2,1^5)\), \((2,2,1^3)\), \((2^3,1)\) only.

**Pricing correction at lift.** §21 \(\widehat N_1\) counted all cd-1;
all of them appear live, so
\[
\mathbb E[T]\;\sim\;\widehat N_1/p\;\approx\;10^{3\text{–}4}/p
\]
still \(\to0\) at cryptographic \(p\). The omit-mate=1 constraint is a
dictionary seed for bounding \(N_1(32)\).

**Next.** Enumerate/bound configs with omit-mate=1 and a cell doubleton
in \(E\); prove they are exactly the cd-1 set (or an \(O(1)\) cover);
close antipodal sign transport on the toy.

## 23. Geometric cover \(A\cup B\cup C\) for \(N_1(32)\)

**Raw seed** (omit-mate\(=1\)): \(267680\) geos \(\times16=4.28\cdot10^6\)
configs; precision \(\sim0.3\%\).

**Refined cover** (cell-occupancy; sign-free; \(p\)-independent):

| pat | \(E\)-occ | \(\#\)dbl | \(\Sigma\) fill | \(\lvert\mathrm{geo}\rvert\) |
|---|---|---:|---|---:|
| A | \((2,1^5)\) | 1 | 4 singletons | 26880 |
| B | \((2,2,1^3)\) | 2 | 1 full + 2 sing | 40320 |
| C | \((2^3,1)\) | 3 | 2 full | 3360 |

Total \(70560\) geos, \(\le1\,128\,960\) configs.

**PREDICTIONS / RESULTS** (`verify_live_pair_lift32_cover.py`) [FACT-C]:
1. Geo counts identical at \(p=97,193\).
2. Recall of \(A\cup B\cup C\) on sampled N1 is \(1\) at
   \(p\in\{97,193,641\}\).
3. Pattern precisions \(\sim1\text{–}2.5\%\); stratified
   \(\widehat N_1\sim1.5\cdot10^4\) (matches §21).

**Theorem-shaped bound [DERIV from cover].**
\[
N_1(32,16,4)\;\le\;16\cdot70560=1128960.
\]
Hence \(\mathbb E[T]\le 1128960\cdot O(1/p)\). At cryptographic \(p\) this
is already \(o(1)\); sharpening needs the sign cut (toy had \(4/16\)).

**Next.** §24 (live-geo A4∪B4∪C; \(N_{1,4}=6528\)).

## 24. Live-geo dictionary on \(A\cup B\cup C\); exact \(N_{1,4}\)

Omit point \(\mathrm{om}\) (unique mate of an \(E\)-point). Cell
\(\mathrm{omit}_c=\mathrm{om}^2\). A **mid-pair** of \(\Sigma\)-points
\(\{y_a,y_b\}\) means \(y_a\cdot y_b=\mathrm{om}^2\) (hence
\(\mathrm{omit}_c^2=y_a^2\cdot y_b^2\)).

### Closed \(n_{\mathrm{good}}=4\) strata [FACT-C]
(`verify_live_pair_lift32_signs.py`)

| stratum | live-geo predicate | \(\lvert\mathrm{geo}\rvert\) | \(N_1\) |
|---|---|---:|---:|
| C | \(\mathrm{omit}_c^2=s_0 s_1\) and \((s_0/s_1)^4=1\) | 480 | 1920 |
| A4 | \(\Sigma\) partitions into **two** mid-pairs | 576 | 2304 |
| B4 | full cell \(=-\mathrm{omit}_c\); sings form one mid-pair | 576 | 2304 |

\[
N_{1,4}\;=\;6528\qquad(p\text{-independent at }p\in\{97,193,641\}).
\]
On every such geo, exactly \(4\) of \(16\) signs have fiber-codim \(1\).

### Residual \(n_{\mathrm{good}}=2\) [FACT-C counts; Boolean OPEN]

| \(p\) | A live2 | B live2 | \(N_1\) total | \(N_1-N_{1,4}\) |
|---:|---:|---:|---:|---:|
| 97 | 1632 | 1920 | 13632 | 7104 |
| 193 | 672 | 768 | 9408 | 2880 |
| 641 | 192 | 0 | 6912 | 384 |

Live2 collapses with \(p\) (B residual already \(0\) at \(641\));
asymptotic candidate \(N_1\to N_{1,4}=6528\). Pricing
\(\mathbb E[T]\sim N_1/p\) is then \(\le O(10^4)/p\to0\).

**Next.** Bound/close the remaining A-live2 (or prove \(o(p)\));
optional sign-flat description inside A4/B4/C.

## 25. A-live2 collapse — PREDICTIONS
(before `verify_live_pair_Alive2.py`)

§24 “A live2” column is **geo** count (each geo contributes 2
configs). So A-live2 configs \(=2\cdot(\textrm{table})\) and
\(a(p):=(\#\textrm{A-live2 configs})/96\) gives
\(a(97)=34\), \(a(193)=14\), \(a(641)=4\).

1. **P1.** A-live2 configs \(=96\cdot a(p)\) with \(a(p)\in\mathbb Z_{\ge0}\)
   at every tested \(p\) (\(32\mid p-1\)).
2. **P2.** At \(p{=}257\), \(4<a(p)<14\) (strict decay between 193 and 641).
3. **P3.** At \(p{=}673\), \(a(p)=0\) (6e5 random hunt found no A-live2).
4. **P4.** \(A4{=}576\) unchanged.
5. **P5.** A-live2 geos split by mid-edge count; the zero-mid subtype
   shrinks faster than the one-mid subtype.

**RESULTS (`verify_live_pair_Alive2.py`, 2026-07-18) [FACT-C]: P1–P5
HOLD; P3 is the headline — residual vanishes.**

| \(p\) | \(a(p)\) | A-live2 configs | A2 mid-edge geos \(\{0{:}1\}\) | \(A4\) |
|---|---:|---:|---|---:|
| 97 | 34 | 3264 | \(1152{:}480\) | 576 |
| 193 | 14 | 1344 | \(576{:}96\) | 576 |
| 257 | 10 | 960 | \(192{:}288\) | 576 |
| 641 | 4 | 384 | \(0{:}192\) | 576 |
| 673 | **0** | **0** | — | 576 |
| 769 | **0** | **0** | — | 576 |

At \(p\ge673\) (tested), \(N_1(32)=N_{1,4}=6528\) exactly.
Zero-mid A-live2 is already dead by \(p{=}641\); one-mid dies by \(673\).

**Pricing freeze [DERIV].** For cryptographic \(p\) with \(32\mid p-1\) and
\(p\ge673\),
\[
\mathbb E[T]\;\sim\;\frac{6528}{p}\;\to\;0.
\]
(Toy exact form was \(96(p-1)/p^{2}\); lift uses the leading \(N_1/p\) with
live fraction \(1-O(1/p)\) as in §22.)

**Still OPEN.** Closed Boolean for the one-mid A-live2 stratum;
modular law for \(a(p)\) (non-monotone: \(a(577)=0<a(641)=4\), §30).

**Next.** Prove \(a(p)=0\) for all large \(p\), or accept empirical freeze
and move to almost-all-\(f\) Markov at the lift.

## 26. Almost-all-\(f\) at the lift — PREDICTIONS
(before `verify_almost_all_f_lift32.py`)

At \(p\ge673\), \(N_1=N_{1,4}=6528\). Sample fiber disorders \(r=f(x^4)\);
\(T=\#\) live atom hits on the N1₄ dictionary.

1. **P1.** \(\mathbb E[T]\approx 6528/p\) (leading); refine
   \(6528(p-1)/p^{2}\) if λ-cut matches the toy.
2. **P2.** \(\mathrm{frac}(T{=}0)\) rises with \(p\) and is
   \(\ge 1-O(\mathbb E[T])\) (Markov-compatible).
3. **P3.** \(\mathbb E[T^{2}]/\mathbb E[T]=O(1)\) (block/cofire structure,
   not Poisson of 6528 independent indicators).
4. **P4.** Same shape at \(p\in\{673,769\}\); at \(p{=}641\) use
   \(N_1{=}6912\) (includes A-live2).

**RESULTS (`verify_almost_all_f_lift32.py`, 2026-07-18) [FACT-C]:
P1 HOLD; P2 FAIL (headline); P3 HOLD.**

| \(p\) | \(n_f\) | \(\mathbb E[T]\) | \(6528/p\) | \(\mathrm{frac0}\) | \(\mathbb E[T^2]/\mathbb E[T]\) | \(T\) support |
|---|---:|---:|---:|---:|---:|---|
| 673 | 60 | 9.27 | 9.70 | 0.083 | 13.4 | \(4\mathbb Z\cap[0,24]\) |
| 769 | 60 | 9.73 | 8.49 | 0.067 | 12.9 | \(4\mathbb Z\cap[0,28]\) |

**P2 FAIL.** At these primes \(\mathbb E[T]\sim10\), so typical fibers are
*unsafe*; \(\mathrm{frac0}\) is small and does not rise from 673→769.
Markov \(P(T\ge1)\le\mathbb E[T]\) is vacuous here. Useful almost-all
needs \(\mathbb E[T]\ll1\), i.e. cryptographic \(p\gg6528\) (or at least
\(p\gtrsim 6528/4\) for a block-4 Markov).

**P3 HOLD.** \(T\in4\mathbb Z\) always in the sample; the ratio
\(\mathbb E[T^2]/\mathbb E[T]\approx13\) matches \(\sim12\) independent
size-4 blocks (toy had 12 antipodal orbits), not 6528 free Bernoullis
(\(T\) would then have ratio \(\sim\mathbb E[T]\) with
\(\mathbb E[T^2]/\mathbb E[T]^2\approx1+1/\mu\), but the lattice-4
constraint is the structural win).

**Corrected almost-all statement [DERIV].** Conditional on the §25
freeze \(N_1=6528\) for \(p\ge673\),
\[
\mathbb E_f[T]\;\sim\;\frac{6528}{p},\qquad
\mathbb P(T\ge1)\;\le\;\frac{\mathbb E[T]}{4}\;\sim\;\frac{1632}{p}
\]
(using \(T\in4\mathbb Z_{\ge0}\)). This is \(o(1)\) as soon as
\(p\to\infty\) — the theorem is asymptotic, not a claim at 10-bit primes.

**Next.** (i) Prove block size 4 / orbit count at the lift (close P3);
(ii) all-\(p\) \(a(p)=0\); (iii) write the almost-all-\(f\) theorem with
explicit exceptional fraction \(O(1/p)\).

## 27. Lift block-4 structure — PREDICTIONS
(before `verify_live_pair_lift32_blocks.py`)

Toy (§20–§21): 96 N1 → 24 blocks of 4 via shared fiber normal;
block \(=\{E,-E\}\times\{\sigma,-\sigma\}\); \(T\in\{0,4\}\).

Lift (\(N_{1,4}=6528\), \(p\ge673\)):

1. **P1.** Configs partition into \(1632=6528/4\) **atomic** antipodal
   blocks of 4. Fiber normals may merge pairs of atoms into size-8
   classes (count \(p\)-dependent).
2. **P2.** Size-4 normal class \(=\) one atom; size-8 class \(=\) two atoms
   sharing a normal.
3. **P3.** Atoms fire all-or-nothing; size-8 classes fire in
   \(\{0,4,8\}\) (with \(4=\) exactly one atom). Hence \(T\in4\mathbb Z\).
4. **P4.** Atom count \(1632\) identical at \(p\in\{673,769\}\).

**RESULTS (`verify_live_pair_lift32_blocks.py`, 2026-07-18) [FACT-C]:
P1–P4 HOLD.**

| \(p\) | normals | size‑4 | size‑8 | atoms | illegal fires |
|---|---:|---:|---:|---:|---:|
| 673 | 1592 | 1552 | 40 | **1632** | 0 |
| 769 | 1576 | 1520 | 56 | **1632** | 0 |

(Check: \(4\cdot1552+8\cdot40=6528\).) Atomic block \(=\{E,-E\}\) with
complementary signs on each side. Merged size‑8 classes are
\(p\)-dependent coincidences of shared normals — not extra configs.

**Second-moment consequence [DERIV].** \(T=4\sum_{b=1}^{1632}I_b\) with
block indicators \(I_b\). Hence
\[
\mathbb E[T]=4\sum\mathbb E[I_b],\qquad
\mathbb P(T\ge1)=\mathbb P(\exists I_b{=}1)\;\le\;\sum\mathbb E[I_b]
=\frac{\mathbb E[T]}{4}.
\]
With \(\mathbb E[T]=6528(p-1)/p^{2}\) (§29), the Markov bound is
\(1632(p-1)/p^{2}\).

## 28. Almost-all-\(f\) theorem (lift atom) [DERIV]

**Assumptions** (all [FACT-C] at tested primes; lift range \(p\ge673\),
\(32\mid p-1\)).

1. \(N_1(32)=N_{1,4}=6528\) (§25 freeze; \(a(p)=0\)).
2. Live rate per N1 config \(=(p-1)/p^{2}\) (§29), so
   \(\mathbb E[T]=6528(p-1)/p^{2}\).
3. \(T=4\sum_{b=1}^{1632}I_b\) (§27).

**Theorem (almost-all fiber words, lift atom).** Under (1)–(3), for a
uniform random quotient disorder \(f\),
\[
\mathbb P_f\bigl(T(f)\ge1\bigr)
\;\le\;
\frac{\mathbb E_f[T]}{4}
\;=\;
1632\frac{p-1}{p^{2}}.
\]
In particular, as \(p\to\infty\), all but an \(O(1/p)\) fraction of fiber
words \(r=f(x^4)\) have **no** live E-lemma atoms at
\((n,m,a,s_0)=(32,16,10?,4)\) (rate-half window). Explicitly: the
exceptional set has measure \(\le1632(p-1)/p^{2}\).


**Scope.** This is the **atom** almost-all statement (first-moment cut on
the live-pair dictionary), not yet a full S-census bound at every rung.
It is the contentful almost-all-\(f\) product of the pricing track after
the annealed no-go (§7).

**Still OPEN.** (i) Prove \(a(p)=0\) for all \(p>641\) (§31 finite
freeze); (ii) lift past \(n{=}32\).
(Exact \(\mathbb E[I_b]\) closed in §29.)

**Next.** Prove \(p>641\) vanishing; submission one-pager; or lift
past \(n{=}32\).

## 29. Exact per-block rate at the lift — PREDICTIONS
(before `verify_live_pair_lift32_rate_exact.py`)

Toy (§19): each N1 config has fiber hyperplane \(H=\{\langle a,f\rangle=0\}\)
in \(\mathbb F_p^4\) and \(\lambda=\langle\ell,f\rangle\) nontrivial on \(H\),
so live rate \(=(p-1)/p^{2}\).

Lift (§27): 8 cells; atomic blocks share a normal. Predict:

1. **P1.** Every N1₄ config has \(\mathrm{rank}(C)=1\) (\(C=UB\)), so
   consistency is a linear hyperplane in \(\mathbb F_p^{8}\).
2. **P2.** On \(H\), solved \(\lambda\) is homogeneous linear
   \(\langle\ell,f\rangle\) with \(\ell\nparallel a\).
3. **P3.** Per-config live rate \(=(p-1)/p^{2}\) exactly; hence
   \(\mathbb E[T]=6528(p-1)/p^{2}\) and \(\mathbb E[I_b]=(p-1)/p^{2}\).
4. **P4.** Holds at \(p\in\{673,769\}\) (exhaust all 6528 configs).

**RESULTS (`verify_live_pair_lift32_rate_exact.py`, 2026-07-18)
[FACT-C]: P1–P4 HOLD.**

| \(p\) | configs | ok | fail | \(\mathbb E[T]_{\mathrm{exact}}\) |
|---|---:|---:|---:|---:|
| 673 | 6528 | **6528** | 0 | \(6528\cdot672/673^{2}=9.6854\) |
| 769 | 6528 | **6528** | 0 | \(6528\cdot768/769^{2}=8.4779\) |

Every N1₄ config: \(\mathrm{rank}(C)=1\); \(\lambda=\langle\ell,f\rangle\)
homogeneous with \(\ell\nparallel a\) on \(H\). Live rate
\((p-1)/p^{2}\) per config [DERIV from linear structure]. Hence
\[
\mathbb E[T]=6528\frac{p-1}{p^{2}},\qquad
\mathbb E[I_b]=\frac{p-1}{p^{2}},\qquad
\mathbb P(T\ge1)\le1632\frac{p-1}{p^{2}}.
\]
Refines §28 asymptotics \(\sim6528/p\) → exact \(6528(p-1)/p^{2}\).

**Verdict.** GO — exact per-block rate closed at the lift atom
(tested \(p\ge673\)).

**Next.** Prove \(a(p)=0\) for all large \(p\); submission one-pager;
lift past \(n{=}32\).

## 30. One-mid A-live2 Boolean — PREDICTIONS
(before `verify_live_pair_Alive2_dict.py` / holdouts)

A-live2 is incomplete A4: zero-mid (often dead by mid-\(p\)) or exactly
one mid-edge. At \(p{=}641\) the residual is pure one-mid (192 geos).
Mine orphan-pair / \(\mu_{16}\) cuts vs one-mid dead contrast.

1. **P1.** Some orphan-pair Boolean (ratio\(^k{=}1\), product \(=\pm\mathrm{om}^{2}\),
   or \(\mu_{16}\) midpoint) separates live from one-mid dead at \(641\)
   with 0 FP/FN.
2. **P2.** Locked `pred_A2` matches one-mid A-live2 counts at
   \(\{97,193,257,641\}\).
3. **P3.** `pred_A2` empty at \(\{673,769\}\).
4. **P4.** The 2 good signs are always complementary \(\{\sigma,-\sigma\}\).

**RESULTS (2026-07-18) [FACT-C]: P4 HOLD; P1–P3 FAIL as stated.
Headline: \(a(p)\) is non-monotone.**

### Holdout census (`verify_live_pair_Alive2.py`)

| \(p\) | \(a(p)\) | mid \(\{0{:}1\}\) | notes |
|---|---:|---|---|
| 97 | 34 | \(1152{:}480\) | §25 |
| 193 | 14 | \(576{:}96\) | |
| 257 | 10 | \(192{:}288\) | |
| **353** | **4** | \(192{:}0\) | zero-mid residual |
| **449** | **4** | \(0{:}192\) | pure one-mid |
| **577** | **0** | — | empty |
| 641 | **4** | \(0{:}192\) | nonempty after empty |
| 673 | 0 | — | |
| 769 | 0 | — | |
| **929** | **0** | — | |

So \(a(577)=0\) but \(a(641)=4\): residual is **not** a size cutoff.
Empirical freeze \(a(p)=0\) at tested \(p\in\{673,769,929\}\) stands;
all-\(p\) vanishing needs a modular / character law, not \(p\ge673\).

### Dictionary mining (`verify_live_pair_Alive2_dict.py`,
`verify_live_pair_Alive2_mu16.py`)

At \(p{=}641\): 192 live / 10176 one-mid dead; signs complementary
\(192/192\).

- Cheap ratio / omit-cell cuts: **no** exact separator (P1 FAIL).
- Necessary: \(\mathrm{orp\_span}=7\) on \(\mu_{16}\) (equiv.
  orphan log-diff \(\in\{7,9\}\)); still 1344 FP.
- Fixed-\(\zeta\) raw \(\mathrm{S\_rel}\) / \(\mathrm{E\_rel}\) sets cut
  **exactly** at \(641\) (0 FP/FN), but labels are
  \(\mathrm{Aut}(\mu_{16})\)-gauge dependent and **do not transfer**
  to \(\{97,257,449\}\) (P2 FAIL).
- \(\mathrm{Aut}\)-canonical \((\mathrm{E},\mathrm{S})\) still leaks
  \(576=3\cdot192\) FP at \(641\); live canon types differ by \(p\).

**Verdict.** GO on structure (P4 + non-monotone census); Boolean
CLOSED deferred. Pricing freeze remains empirical at tested
\(p\ge673\).

**Still OPEN.** \(p\)-independent `pred_A2` (likely needs the
weight-matching / fiber-linear lemma, not pure geo); modular death
law for \(a(p)\).

**Next.** Character / resultant law for \(a(p)>0\); or lift past
\(n{=}32\) under the empirical freeze; or submission one-pager with
explicit “\(a(p)=0\) at tested \(p\ge673\)” hypothesis.

## 31. Biquadratic / odd-part death law for \(a(p)\) — PREDICTIONS
(before `verify_live_pair_Alive2_mod.py`)

### Round 1 (biquadratic-11)
Among tested \(p\ge353\): \(a>0\) at \(\{353,449,641\}\), else \(0\).
Candidate: \(11^{(p-1)/4}\equiv1\).

1. **P1.** \(a(p)>0\iff 11\) biquadratic, for \(p\ge353\).
2. **P2.** \(a(p)\in\{0,4\}\).
3. **P3.** \(a(1153)=0\).
4. **P4.** \(a(1697)=4\).

### Round 2 (after P4 FAIL)
Survivors: \(\mathrm{bq}(11)\land\mathrm{bq}(35)\), or \(\mathrm{bq}(11)\oplus\mathrm{bq}(15)\).

5. **Q3.** \(a(1217)\) discriminates xor vs and.
6. **Q4.** \(a(3617)=4\) if and/xor survive.

### Round 3 (odd part of \(p-1\))
Positives \(\{353,449,641\}\) are exactly \(p=2^k q+1\) with
\(q\in\{5,7,11\}\). Unique further such prime \(<20\mathrm{k}\): \(1409=2^7\cdot11+1\).

7. **R1.** For \(p\ge353\), \(a(p)=4\iff (p-1)/2^{v_2(p-1)}\in\{5,7,11\}\);
   else \(a(p)=0\). Predict \(a(1409)=4\).
8. **R2.** (alt) \(a(p)=0\) for all \(p>641\); then \(a(1409)=0\).

**RESULTS (`verify_live_pair_Alive2_mod.py`, 2026-07-18) [FACT-C].**

| claim | verdict | evidence |
|---|---|---|
| P2 \(a\in\{0,4\}\) for \(p\ge353\) | **HOLD** | all tested |
| P1 / P4 bq(11) | **FAIL** | \(a(1697)=0\) with \(11\) biquadratic |
| Q xor(11,15) | **FAIL** | \(a(1217)=0\) |
| Q and(11,35) | **FAIL** | \(a(3617)=0\) |
| R1 odd part \(\in\{5,7,11\}\) | **FAIL** | \(a(1409)=0\) (odd part \(11\)) |
| R2 \(a(p)=0\) for all \(p>641\) | **HOLD** so far | zeros at \(673,769,929,1153,1217,1409,1697,3617\) |

Extended table (\(32\mid p-1\)):

| \(p\) | \(a(p)\) | odd\((p-1)\) |
|---|---:|---:|
| 353 | 4 | 11 |
| 449 | 4 | 7 |
| 577 | 0 | 9 |
| 641 | 4 | 5 |
| \(>641\) tested | 0 | (incl. 1409 with odd \(11\)) |

**Freeze [CONJ→ empirically FACT-C on tested].** The only
\(p\ge353\) with \(a(p)>0\) among all tested are
\(\{353,449,641\}\). In particular \(N_1=N_{1,4}=6528\) for every
tested \(p>641\). Character laws overfit the three positives.

**Verdict.** GO on finite-exception freeze; death-law Boolean /
character form still OPEN (no closed modular rule survived 1409/3617).

**Still OPEN.** Prove \(a(p)=0\) for all \(p>641\) (or find a
counterexample); \(p\)-independent geo Boolean for the three
exceptional primes.

**Next.** Prove the \(p>641\) vanishing (or hunt a counterexample
at larger sparse shapes); or lift past \(n{=}32\) under the freeze;
or submission one-pager.

## 32. Lift to \(n{=}64\) — PREDICTIONS
(before `verify_live_pair_lift64.py`)

Same rate-half atom, one doubling past §21:
\(m{=}32\), \(\mathrm{agr}^{(2)}{=}15\), \(s_0{=}4\), unknowns \(17\),
excess \(2\), fiber cells \(16\), \(N_{\mathrm{cfg}}\sim2.15\cdot10^{13}\).
Requires \(64\mid p-1\).

1. **P1.** Design rank \(=17\) a.s. on samples.
2. **P2.** Fiber-codim \(\in\{1,2\}\) with positive cd-1 mass.
3. **P3.** \(\mathrm{frac}_{cd1}\) same order at \(p\in\{193,257,769\}\).
4. **P4.** If \(\widehat N_1=O(10^{c})\) with \(c\ll\log p_{\mathrm{crypto}}\),
   then \(\widehat{\mathbb E}[T]\sim\widehat N_1/p\to0\) — almost-all
   scale survives another lift.

**RESULTS (`verify_live_pair_lift64.py`, \(n_{\mathrm{samp}}=20000\),
2026-07-18) [FACT-C]: P1 HOLD; P2 HOLD; P3 order-of-magnitude HOLD
(Poisson-noisy); P4 HOLD at crypto scale, FAIL at toy \(p\).**

| \(p\) | rank\(=17\) | cd hist | frac cd1 | \(\widehat N_1\) | \(\widehat{\mathbb E}[T]\) |
|---|---|---|---:|---:|---:|
| 193 | 20000/20000 | \(\{1{:}1,\,2{:}19999\}\) | \(5\cdot10^{-5}\) | \(\sim1.1\cdot10^{9}\) | \(\sim5.6\cdot10^{6}\) |
| 257 | 20000/20000 | \(\{2{:}20000\}\) | \(0\) | \(0\) (noisy) | \(0\) |
| 769 | 20000/20000 | \(\{1{:}1,\,2{:}19999\}\) | \(5\cdot10^{-5}\) | \(\sim1.1\cdot10^{9}\) | \(\sim1.4\cdot10^{6}\) |

\(N_{\mathrm{cfg}}=C(32,15)\,C(17,4)\,16\approx2.15\cdot10^{13}\).
Design always full rank. cd\(\in\{1,2\}\) only. Raw cd-1 rate
\(\sim5\cdot10^{-5}\) (1 hit / 20k at two primes; zero at 257 is
compatible with \(\lambda\approx1\)).

**Scale reading [DERIV].** \(\widehat N_1\sim10^{9}\) is huge vs toy
\(p\), so almost-all **fails at 10-bit probes** (same regime as early
§21 \(n{=}32\) before the dictionary cut \(N_1\) to 6528). At
cryptographic \(p\gg10^{9}\), \(\widehat{\mathbb E}[T]\sim N_1/p\to0\)
still — the lift does not break the asymptotic story.

**Next.** Seed/cover cut for \(n{=}64\) (omit-mate / cell patterns,
as §22–§24 did for \(n{=}32\)) to replace the \(10^{9}\) estimate by
an exact or sharply bounded \(N_1\); or return to prove \(a(p)=0\) for
\(p>641\) at \(n{=}32\).

## 33. n=64 omit-mate seed — PREDICTIONS
(before `verify_live_pair_lift64_seed.py`)

Mirror §22 at one more doubling. Raw frac\(\sim5\cdot10^{-5}\) is too
thin to enumerate; hunt N1 and test the n=32 seed laws.

1. **P1.** Every hunted N1 has omit-mate exactly 1.
2. **P2.** E always has \(\ge1\) doubleton cell.
3. **P3.** Among omit-mate\(=1\) configs, \(\mathrm{frac}_{cd1}\)
   \(\gg5\cdot10^{-5}\) (precision boost).
4. **P4.** N1 occupancy types \((E_{\mathrm{occ}},\Sigma_{\mathrm{occ}})\)
   concentrate (cover seed for a later ABC-style cut).

**RESULTS (`verify_live_pair_lift64_seed.py`, 2026-07-18) [FACT-C]:
P2–P4 HOLD; P1 holds on all observed N1 (omit1-filtered); raw hunt
too thin to stress-test P1 independently.**

Raw hunt \(150\mathrm{k}\) configs at \(\{193,769\}\): **0** N1 hits
(compatible with revised raw rate \(\sim10^{-6}\), not the lucky
§32 \(5\cdot10^{-5}\)).

Omit-mate\(=1\) conditioned samples (\(15\mathrm{k}\) each):

| \(p\) | omit1 rate | frac cd1 \| omit1 | \(n_1\) hits | \(\widehat N_1\) |
|---|---:|---:|---:|---:|
| 193 | \(2.06\cdot10^{-3}\) | \(8.0\cdot10^{-4}\) | 12 | \(\sim3.5\cdot10^{7}\) |
| 769 | \(2.09\cdot10^{-3}\) | \(3.3\cdot10^{-4}\) | 5 | \(\sim1.5\cdot10^{7}\) |

\(\widehat N_1=N_{\mathrm{cfg}}\cdot(\mathrm{omit1\ rate})\cdot(\mathrm{frac}|{\mathrm{omit1}})\)
cuts the §32 raw \(\sim10^{9}\) by \(\sim30\)–\(70\times\).

**Occupancy of the 17 N1 hits [FACT-C].** All have \(\ge5\) E-doubletons
(P2). Types seen:

| \(E_{\mathrm{occ}}\) | \(\Sigma_{\mathrm{occ}}\) | count (193+769) |
|---|---|---:|
| \((2^{5},1^{5})\) | \((1^{4})\) or \((2,1^{2})\) | 10 |
| \((2^{6},1^{3})\) | \((1^{4})\) or \((2,1^{2})\) | 6 |
| \((2^{7},1)\) | \((2,2)\) | 1 |

Cover seed = omit-mate\(1\) + \(\ge5\) E-doubletons + \(\Sigma\) in
\(\{(1^{4}),(2,1^{2}),(2,2)\}\) — the \(n{=}64\) analogue of A∪B∪C,
with higher doubleton weight (\(\mathrm{agr}^{(2)}=15\)).

**Verdict.** GO — omit-mate is the right seed; \(\widehat N_1\sim10^{7}\)
order; dictionary cut still OPEN.

**Next.** Enumerate/bound the three occupancy strata (exact geo counts
or Monte-Carlo with signs) for a theorem-shaped \(N_1\le\ldots\) at
\(n{=}64\); or return to \(n{=}32\) \(a(p)=0\) proof / submission one-pager.







