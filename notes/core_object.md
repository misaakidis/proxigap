# The core object (canonical statement, post-review)

*2026-07-18. Corrected after external adversarial review (accepted: DSH
polarity, Lam–Leung attribution, Zhu–Wan neighbor, language hedges,
kernel-equivalence demand). Citation flags per repo discipline.*

## Object and formula

Via the interpolation/Prony bijection, the list face of the prize is the
**quantitative max-fiber problem for truncated elementary-symmetric maps
on subsets of the 2-power multiplicative subgroup**:
\[
E_w:\ \{M\subset\mu_n:\ |M|=m\}\to\mathbb F_p^w,\quad
M\mapsto(e_1(M),\dots,e_w(M)),\qquad w=m-k,
\]
\[
\Lambda_{\max}(m)=\max_{z}\bigl|E_w^{-1}(z)\bigr|,\qquad
\delta^*(\varepsilon^*)=\sup\{1-m/n:\ \Lambda_{\max}(m)\le\varepsilon^*q\}.
\]
By Newton–Girard, \((e_1,\dots,e_w)\leftrightarrow(p_1,\dots,p_w)\):
truncated power sums (Weyl-type sums over \(m\)-sets), *not* "incomplete
character sums" in the analytic sense.

## Polarity map (who studies what)

- **Spread (image) lower bounds** — Dias da Silva–Hamidoune
  [FACT-L: Bull. LMS 26 (1994), venue to verify], Alon–Nathanson–Ruzsa,
  Károlyi: \(|e_1\text{-image}|\ge\min(p,m(|A|-m)+1)\). By pigeonhole,
  spread bounds the **average** fiber — this is the mechanism of the
  unsafe side's prefix floors (mint \(a_0\)). They say nothing about the
  **max** fiber, which is the safe side. Dual spirit, opposite
  inequality; "joint DSH" is *not* a posed problem — the joint max-fiber
  question at small 2-power domains appears unposed.
- **Fiber counting on multiplicative subgroups** — Zhu–Wan / Li–Wan
  sieve [FACT-L: arXiv:1101.0289, exact statement pending verification]:
  near-uniform \(e_1\)-fibers for subgroups of **small index**
  (\(\mathrm{index}<c\sqrt q\)). Regime-opposite to the prize (tiny
  \(\mu_{2^v}\), huge index); same question shape at \(w=1\), no
  transferable theorem.
- **Bracket (published):** Guruswami–Sudan (poly lists to Johnson, any
  domain); Ben-Sasson–Kopparty–Radhakrishnan (subspace domains blow up
  above Johnson); generic/random RS reaches capacity
  (Brakensiek–Gopi–Makam lineage). Smooth multiplicative domains are
  the open middle case.

## Two-fluid formula [CONJ as a law; identity at the energy layer]

\[
\Lambda_{\max}(m)\;=\;\mathrm{Cond}(n,m,w)\;+\;\mathrm{Gas},
\]
- **Cond**: characteristic-zero relations. Structure input: vanishing
  sums of \(2^v\)-th roots decompose into antipodal pairs — classical
  Rédei–de Bruijn–Schoenberg/Mann lineage; Lam–Leung (J. Algebra 2000)
  supplies the prime-power weight/structure results [FACT-L: exact
  theorem attribution to verify — cite as "Lam–Leung + 2-power
  structure", not LL alone]. \(p\)-independent tower combinatorics;
  predicts \(\delta^*=1-\rho-c/\log n\) — **predicted closed form, not
  delivered by the proved rungs**.
- **Gas**: \(p\)-specific excess. Floor: Barber (\(f(4,n)=4\sin^2\pi/n\))
  [verified digit-exact]. Averages: MRSS subgroup energy + Thorner–Zaman
  (our \(\kappa=9/20\) theorem). Structure: resonances = short Bass-unit
  words [FACT-C census]. These give **average** control; quenched
  max-fiber negligibility is *not* in these papers — it is the kernel.

## The proved rungs (with review hedges)

1. Lists \(=\) fibers of \(E_w\) [exact, elementary].
2. Energy-layer two-fluid identity [Lean, 0 sorry].
3. Gas average theorems [proved; average ≠ quenched — hedge explicit].
4. Dyadic self-similarity: the rung identity
   \(\mathrm{agr}_n=2\,\mathrm{agr}^{(2)}+S\) [THEOREM, member-verified;
   "renormalization fixed point" language retired — the identity is the
   claim].
5. **Kernel [OPEN]**: uniform quantitative max-fiber control beyond the
   condensate. Two formulations in use — (i) joint-\(E_w\) fiber bound;
   (ii) word-uniform subcritical \(S\)-bound (\(g\)-scale twisted
   collisions on fiber words) — **their equivalence is to be proved as a
   lemma via rung induction, not asserted** [OPEN, small].

## One-sentence closer (corrected)

The list face of the prize is the max-fiber problem for truncated
elementary-symmetric maps \(E_w\) on \(m\)-subsets of
\(\mu_{2^v}\subset\mathbb F_p^\times\) — dual in spirit to
Dias da Silva–Hamidoune (spread of \(e_1\)), studied asymptotically for
large subgroups by Zhu–Wan, open for small 2-power domains at joint
\(w\); empirically and at the energy layer the fibers split as a
Rédei–de Bruijn–Schoenberg/Lam–Leung condensate plus a dilute,
energy-controlled gas, and the remaining theorem is a uniform
quantitative bound on that max fiber (equivalently, after the dyadic
rung, a \(g\)-scale \(S\)-collision bound on fiber words), which no
peer-reviewed result currently supplies in the prize regime.
