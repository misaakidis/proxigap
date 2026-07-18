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

- **Spread (image) lower bounds** — Dias da Silva–Hamidoune, *Bull.
  London Math. Soc.* **26** (1994) 140–146 [VERIFIED: venue by two
  independent reviews; statement classical:
  \(|h^{\wedge}A|\ge\min(p,\,h(|A|-h)+1)\)], Alon–Nathanson–Ruzsa,
  Károlyi. Spread lower-bounds the image; by pigeonhole it controls the
  **average** fiber. The unsafe side's prefix floors use
  symmetric-function prefixes in the *same spirit* (pigeonhole over the
  image) — not a literal DSH application. Spread says nothing about the
  **max** fiber, which is the safe side; "joint DSH" is not a posed
  problem in the literature.
- **\(e_1\)-fiber counting on multiplicative subgroups** — Zhu–Wan,
  *An asymptotic formula for counting subset sums over subgroups of
  finite fields*, arXiv:1101.0289 [VERIFIED: paper + object (k-subsets
  of multiplicative \(H\) with prescribed sum, Li–Wan sieve); the
  precise Thm 1.1 error term and small-index hypothesis remain
  [PLAUSIBLE, PDF check pending]]. Regime-opposite to the prize (their
  asymptotics need large \(H\)/small index; \(\mu_{2^v}\) has huge
  index). Same question shape at \(w=1\); no transferable theorem.
- **Joint-\(w\) neighbor** — Gottig–Pérez–Privitelli, *An approach to
  the moments subset sum problem through systems of diagonal equations
  over finite fields*, arXiv:2401.06964 [VERIFIED: abstract — counts
  \(k\)-subsets \(S\subset D\subseteq\mathbb F_q\) with prescribed
  power sums \(\sum_{a\in S}a^i=b_i\), \(i\le m\); algebraic-geometry
  point counts on diagonal varieties]. Newton-equivalent to fibers of
  \(E_w\). Regime: their estimates live where \(D\) is large in
  \(\mathbb F_q\) [PLAUSIBLE, pending paper]; the small-\(\mu_{2^v}\)
  joint-\(w\) case remains untouched. **[NOT FOUND as a transferable
  prize theorem; VERIFIED as the nearest joint-\(w\) relative.]**
- **Bracket (published):** Guruswami–Sudan (poly lists to Johnson, any
  domain); Ben-Sasson–Kopparty–Radhakrishnan (subspace domains blow up
  above Johnson); Brakensiek–Gopi–Makam, arXiv:2206.05256 [VERIFIED:
  abstract — generic/random RS over exponentially large fields achieve
  list-decoding capacity, resolving Shangguan–Tamo]. Smooth
  multiplicative domains are the open middle case.

## Two-fluid formula [CONJ as a law; identity at the energy layer]

\[
\Lambda_{\max}(m)\;=\;\mathrm{Cond}(n,m,w)\;+\;\mathrm{Gas},
\]
- **Cond**: characteristic-zero relations. Attribution now verified:
  **Lam–Leung** (J. Algebra 224 (2000)) — which *weights* admit
  vanishing sums *with repetitions*; **Sivek**, *On vanishing sums of
  distinct roots of unity*, INTEGERS **10** (2010) #A31, 365–368
  [VERIFIED: PDF read — Thm 2: \(n\) is \(k\)-balancing iff both
  \(k\) and \(n-k\in\mathbb Np_1+\dots+\mathbb Np_r\)] — the
  **distinct**-roots case, which is what our subsets are; structural
  decomposition lineage: Mann (Mathematika 1965), Conway–Jones (Acta
  Arith. 30 (1976)), Rédei–de Bruijn–Schoenberg. For \(2\)-powers the
  condensate is antipodal. \(p\)-independent tower combinatorics;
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


## Lit status footer (2026-07-18, verified pass)

- [VERIFIED] Sivek Thm 2 (PDF read); BGM 2206.05256, GPP 2401.06964,
  Zhu–Wan 1101.0289 at abstract level; DSH venue by review consensus.
- [PLAUSIBLE, pending PDF] Zhu–Wan Thm 1.1 exact error term; GPP
  large-\(D\) regime detail.
- [NOT FOUND] Any peer-reviewed max-fiber theorem for \(E_w\) on
  \(\mu_{2^v}\) in the prize regime (huge index, joint \(w\),
  cryptographic \(\varepsilon^*\)).
- [CORRECTED 2026-07-18] ePrint 2026/858 (Chai–Fan, "FRI Soundness
  Above the Johnson Bound via Threshold Halving") **exists and was
  previously audited in-corpus** (`minimal_reading_list.md`,
  `proximity_prize_report.md` §9): half-threshold CA via RVW +
  Poisson/sub-Poisson moments of the *list size* \(M\) — a different
  random variable from our \(V_m\); **no folding census identity**, so
  the Rung Theorem's novelty is untouched. My earlier "[EXCLUDED — no
  such audit]" was wrong (searched proxigap notes only after the fact).
  Watch-item for the next deep-read: whether their sub-Poisson
  concentration claims on \(M\) are word-uniform (quenched-adjacent)
  or ensemble-level only.
- Cheng–Wan (SIAM JC 2007, DLP-hardness) noted as wrong-kind, not a
  polarity neighbor.
