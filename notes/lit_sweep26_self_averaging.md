# Lit sweep #26: (arithmetic) self-averaging — physics source, transfers, ANT analogues

*2026-07-21. Object.* Literature behind the paper’s coined **arithmetic self-averaging**
(Conj:SA / §13 / Discussion §30): physics self-averaging; what transfers as
*inspiration* (not input); closest statements in analytic number theory /
arithmetic statistics; whether the phrase or an equivalent theorem already exists.

Paper map (internal):
- Conj:SA = \(\sup_{p\equiv1(2^v),\,p\asymp4^v}\Exc(2^v;p)=O(8^v)\) (worst-case excess ≈ annealed order).
- Ensemble = admissible primes; “disorder” = choice of \(p\); no product measure.
- Attack suggested in-paper: variance of \(\Exc(n;p)\) over primes.

*Cross-links:* `tex/sections/13-self-averaging-conjecture.tex`,
`tex/sections/30-discussion.tex`, `notes/NAME.md`, `notes/CANON.md`.

---

## Headline

| Strand | Ask | Verdict |
|---|---|---|
| A | Physics self-averaging (definitions, critical vs off-critical) | **FOUND** (canonical) |
| B | Phrase / theorem “arithmetic self-averaging” outside this project | **[NOT FOUND]** — paper coinage |
| C | Direct transfer of physics theorems → Conj:SA | **[NOT FOUND]** / blocked (no independence; arithmetic ensemble) |
| D | Closest ANT analogues (annealed≪quenched over primes / families) | **FOUND** as *shape* (Bombieri–Vinogradov, large sieve, almost-all vs all); none packages \(\Exc(\mu_n;p)\) |
| E | Quenched/annealed language in ANT | Rare; **Harper** etc. use random models, not SA vocabulary |
| F | Inspiration usable for Conj:SA | Variance / relative-variance test; criticality analogy (\(n\sim\sqrt p\)); strong/weak/non-SA trichotomy |

---

## A. Physics self-averaging — exact definitions (**FOUND**)

### A1. Classical definition (Lifshitz → modern)

**Cite.** I. M. Lifshitz (concept); Wikipedia *Self-averaging*; disordered-systems notes
(e.g. LPTMS / Cugliandolo lecture notes).

**Statement.** For an observable \(X\) on a disordered sample of size \(N\), with ensemble
average \([X]\) and variance \(V_X=[X^2]-[X]^2\), the **relative variance** is
\[
R_X=\frac{V_X}{[X]^2}.
\]
\(X\) is **self-averaging** if \(R_X\to0\) as \(N\to\infty\). Then one large sample represents
the ensemble: quenched typical value \(=\) annealed mean.

**Quenched vs annealed.** Quenched: \(\overline{\log Z}\) (average free energy at fixed
disorder). Annealed: \(\log\overline{Z}\) (average partition function). They coincide when
the free-energy density is self-averaging.

### A2. Strong / weak / non-self-averaging (critical disordered systems)

**Cite (canonical).**
- A. Aharony, A. B. Harris, *Absence of Self-Averaging and Universal Fluctuations in
  Random Systems near Critical Points*, Phys. Rev. Lett. **77** (1996), 3700.
- S. Wiseman, E. Domany, *Lack of self-averaging in critical disordered systems*,
  Phys. Rev. E **52** (1995); *Self-averaging, distribution of pseudocritical
  temperatures…*, Phys. Rev. E **58** (1998).

**Trichotomy (Aharony–Harris).** Near criticality, for linear size \(L\):

| Regime | Relative variance \(R_X\) | Name |
|---|---|---|
| Off critical, \(L\gg\xi\) | \(R_X\sim L^{-d}\) (CLT) | **strong SA** |
| Critical, randomness *irrelevant* | \(R_X\sim L^{-\theta}\) with \(0<\theta<d\) | **weak SA** |
| Critical, randomness *relevant* | \(R_X\to R_\infty>0\) universal | **non-SA** |

Harris criterion: randomness relevant when \(\alpha>0\) (pure specific-heat exponent).
At criticality with relevant disorder, **a single sample is not representative** —
exactly the quenched≠annealed phenomenon.

**Transfer as inspiration (not theorem).** Paper’s critical density \(n\asymp\sqrt p\) is
where diagonal and random (annealed) terms balance — the arithmetic analogue of
“criticality.” Conj:SA asserts **strong/weak SA** for \(\Exc\) (worst-case \(O(\)annealed
upper scale\()\)); failure would be **non-SA** (some primes with \(\Exc\gg\) average).
The physics taxonomy **names the risk**; it does not prove either side for \(\Exc\).

### A3. What physics needs that arithmetic lacks

Physics proofs of SA use: spatial additivity / blocking, CLT on weakly dependent blocks,
RG relevance, product disorder measures. Paper Discussion already flags the block:
ensemble of primes is **not** a product measure; \(\Exc(n;p)\) is deterministic arithmetic;
**no** standard concentration inequality applies directly.

**Flag.** Direct theorem transfer: **[NOT FOUND]** / structurally blocked.

---

## B. “Arithmetic self-averaging” as a term — **[NOT FOUND]**

Search for the exact phrase (and close variants “self-averaging” + primes/moduli as
technical definition of a Diophantine count) finds:

- Physics / soft-matter / quantum-circuit uses of “self-averaging.”
- No prior paper defining **arithmetic self-averaging** as
  \(\sup_p X(p)\asymp\mathbb E_p[X(p)]\) for an arithmetic observable \(X\) over a
  prime ensemble.

**Verdict.** Term is a **project coinage** (`notes/NAME.md`, `notes/CANON.md`). Safe to
claim novelty of the *name*; the *shape* is classical (see §D).

---

## C. Structural analogues the Discussion already lists (**FOUND** as metaphors)

| Field | Parallel | Transfer to Conj:SA |
|---|---|---|
| Disordered systems | quenched vs annealed; \(R_X\to0\) | Vocabulary + variance attack; **no** theorem |
| Complexity | worst-case ↔ average-case reductions | Opposite direction (hardness); **no** reduction for \(\Exc\) |
| Probability | concentration inequalities | Need independence / Lipschitz; **blocked** for primes |

These match §30 of the paper; literature confirms the parallels are standard and
non-transferring.

---

## D. Closest analytic-number-theory shapes (**FOUND** as analogues)

None is Conj:SA; all illustrate “average over moduli/primes ≪ individual / worst-case.”

### D1. Bombieri–Vinogradov / large sieve — average over moduli

**Cite.** Bombieri–Vinogradov; Tao 254A notes; Barban–Davenport–Halberstam.

**Shape.** GRH-quality error for primes in APs holds for **almost all** moduli \(q\le x^{1/2}/(\log x)^A\),
not for all \(q\). Worst-case individual moduli remain open at that level (Elliott–Halberstam
conjecture).

**Map.** Annealed (average over \(q\)) ≪ quenched (all \(q\)). Same logical gap as Conj:SA,
different object. **Does not** control \(\Exc(\mu_n;p)\).

### D2. “Almost all characters / primes” vs “all”

**Cite.** Large character-sum literature (e.g. Granville–Soundararajan; recent
“either \(\chi\) or almost all \(\chi^\ell\)” cancellation — arXiv:2405.00544); Harper on
moments of random multiplicative functions / character-sum models.

**Shape.** Cancellation or moment asymptotics for **almost all** characters / random
models; exceptional set may be thin but nonempty. Pointwise Pólya–Vinogradov-type
bounds are weaker.

**Map.** Again annealed-type vs quenched-type. Harper’s Steinhaus model is a
*probabilistic proxy* for character sums, not an SA theorem over primes \(p\equiv1(n)\).

### D3. Level of distribution / averaged APs

**Cite.** Zhang / Maynard / divisor functions in APs with averaged moduli
(e.g. arXiv:2308.06839); \(\mathbb F_q[t]\) analogues (Sawin et al.).

**Shape.** Distribution theorems that require averaging over moduli (or squarefree
progressions) to beat square-root barriers.

**Map.** Inspiration: **averaging is the available technology**; individual moduli are
harder. Same slogan as Conj:SA’s annealed half already proved in-paper.

### D4. Variance of arithmetic observables over families

**Cite.** Keating–Rudnick (and Rodgers–Roditty-Gershon) on **variance** of sums in APs
over function fields; classical Montgomery pair correlation / form-factor for
moments of \(L\)-functions; Goldston–Montgomery variance of \(\psi(x;q,a)\).

**Shape.** Compute \(\mathrm{Var}\) of a counting function over an arithmetic family;
sometimes the variance is asymptotic and implies concentration for almost all members.

**Map to Conj:SA.** This is exactly the **line of attack** named in §13 Remarks and
§30: estimate \(\mathrm{Var}_p(\Exc(n;p))\) over \(p\equiv1(n)\), \(p\asymp n^2\). Literature
shows the *method* is standard in ANT; **no** computation of this variance for the
Vinogradov excess \(\Exc(\mu_n;p)\) was found.

**Flag.** \(\mathrm{Var}_p(\Exc)\): **[NOT FOUND]** as a published result; open computational /
analytic target.

---

## E. Quenched / annealed vocabulary in number theory

| Usage | Location | Match to paper? |
|---|---|---|
| Quenched/annealed free energy | Spin glasses, REM | Metaphor only |
| Paper’s SA-annealed / SA-quenched tiers | `notes/CANON.md` | Internal |
| “Annealed” for average moments of \(L\)-functions | Occasional informal | Rare; not standard ANT jargon |
| Random multiplicative functions | Harper et al. | Probabilistic *model*, not prime ensemble SA |

**Flag.** Do not expect referees to know “annealed/quenched” as ANT terms; Physics
citation (Aharony–Harris or Wikipedia/Lifshitz) + one sentence of definition is enough
for placement, consistent with the paper’s “place the statement, not technical input”
disclaimer.

---

## F. Transfer checklist for Conj:SA (inspiration only)

| Physics idea | Arithmetic reading | Status |
|---|---|---|
| Relative variance \(R_X\to0\) | \(\mathrm{Var}_p(\Exc)/(\mathbb E\Exc)^2\to0\) | Attack route; **unproved** |
| Criticality / Harris | \(n\sim\sqrt p\) balance of \(D_3\) vs \(N_3\) | Analogy for why SA is subtle *here* |
| Strong SA off critical | Dense zone \(n\gg p^{2/3}\) (thm:dense-zone) | Paper’s unconditional “SA-type” regime — **different balance** than Conj:SA (cf. review note: not an instance of Conj:SA) |
| Non-SA at relevant criticality | Hypothetical primes with \(\Exc\gg8^v\) | What Conj:SA denies |
| Single sample represents ensemble | One prime \(p\asymp4^v\) controls list size | Cryptographic reading (`self-averaged design`) |

**What does *not* transfer.** Blocking/CLT, RG relevance exponents, replica tricks,
product disorder averages — none apply to \(\{p\equiv1(2^v)\}\).

---

## G. Adjacent false friends

| Hit | Why not SA |
|---|---|
| “Nonconventional averages along arithmetic progressions” (arXiv:1110.2354) | Ergodic / spin averages along APs — different “arithmetic” |
| Bombieri–Vinogradov | Average over moduli, not self-averaging of a fixed excess |
| Equidistribution of exponential sums (Deligne / FKM) | Average over characters or \(t\), not over primes of a discrete count \(\Exc(p)\) |

---

## Programme implications

1. **Cite physics for placement only** (Aharony–Harris PRL 1996 or Wiseman–Domany;
   Lifshitz/Wikipedia for definition) — matches Discussion’s disclaimer.
2. **Novelty:** the *name* and the *specific* Conj:SA for \(\Exc(\mu_n;p)\) appear
   **[NOT FOUND]** externally; the *logical shape* (annealed vs quenched over a family)
   is ubiquitous in ANT (Bombieri–Vinogradov paradigm).
3. **Best external inspiration for a proof attempt:** variance asymptotics over arithmetic
   families (Keating–Rudnick style; large-sieve second-moment methods) aimed at
   \(\mathrm{Var}_p(\Exc(n;p))\). No such computation found for this \(\Exc\).
4. **Do not** claim the dense-zone theorem as an “instance” of Conj:SA (referee note
   already: different balance \(N_3>D_3\) vs critical \(D_3>N_3\)).

---

## Bibliography (primary)

**Physics.**
1. Aharony–Harris, PRL **77** (1996), 3700.
2. Wiseman–Domany, PRE **52** (1995); PRE **58** (1998).
3. Lifshitz (historical); Wikipedia *Self-averaging*; LPTMS disordered-systems notes.

**ANT shape analogues (not Conj:SA).**
4. Bombieri–Vinogradov; Barban–Davenport–Halberstam; Tao 254A Notes 3.
5. Harper, *Moments of random multiplicative functions I*, Probab. Math. Phys. (2020).
6. Keating–Rudnick et al., variance of sums in APs (function fields).
7. Large-sieve / level-of-distribution literature (Zhang, Maynard, averaged \(\tau_k\)).
