# Physics and math primer: from first principles to the REM toolkit
*(undergraduate textbook expansion for the Proximity Prize program)*

Companion to `undergrad_smooth_domains_proximity.md`.  
**Goal:** build every concept used in our physics-domain transfer — probability, statistical mechanics, REM / local REM, two-fluid hydrodynamics, and the number-theoretic objects on the reading list — from first principles, step by step.

---

# Part I — Probability background

## I.1 Random variables, expectation, moments

A **discrete random variable** \(X\) takes values in a countable set with probabilities \(P(X=x)\).

- **Expectation** (mean): \(\mathbb{E}[X]=\sum_x x\,P(X=x)\).
- **Variance:** \(\mathrm{Var}(X)=\mathbb{E}[(X-\mathbb{E} X)^2]=\mathbb{E}[X^2]-(\mathbb{E} X)^2\).
- **\(k\)-th moment:** \(\mathbb{E}[X^k]\).
- **Falling factorial / factorial moment:**
  \[
  \mathbb{E}\bigl[X^{\underline{k}}\bigr]
  :=\mathbb{E}\bigl[X(X-1)\cdots(X-k+1)\bigr].
  \]

**Why factorial moments?** If \(X\) counts “number of rare events,” the \(k\)-th factorial moment is (essentially) the expected number of *ordered* \(k\)-tuples of distinct events. That matches how one proves Poisson limits.

**Linearity** always holds: \(\mathbb{E}[aX+bY]=a\mathbb{E} X+b\mathbb{E} Y\), even if \(X,Y\) are dependent. This is why first-moment arguments are robust.

---

## I.2 The Poisson distribution (rare events)

**Definition.** \(X\sim\mathrm{Poisson}(\lambda)\) if
\[
P(X=k)=e^{-\lambda}\frac{\lambda^k}{k!},\qquad k=0,1,2,\ldots
\]
Then \(\mathbb{E}[X]=\lambda\), \(\mathrm{Var}(X)=\lambda\), and
\[
\mathbb{E}\bigl[X^{\underline{k}}\bigr]=\lambda^k.
\]

**Binomial \(\to\) Poisson (law of rare events).**  
If you have \(n\) independent coin flips, each with success probability \(p_n\), and \(np_n\to\lambda\), then the number of successes \(\to\mathrm{Poisson}(\lambda)\).

**Intuition.** Many almost-independent opportunities, each tiny probability, fixed expected count \(\Rightarrow\) Poisson.

**In our work.** Accidental vanishing \(m\)-sums of \(\mu_s\) mod \(p\) are rare events with expected count \(\sim s^{m-1}/(m!\,p)\). Heuristic: \(V_m\sim\mathrm{Poisson}(\lambda)\).

---

## I.3 Method of moments / factorial moments \(\Rightarrow\) Poisson

**Theorem (sketch).** Let \(N_n\) be integer-valued random variables. If for every fixed \(k\ge 1\),
\[
\mathbb{E}\bigl[N_n^{\underline{k}}\bigr]\to\lambda^k,
\]
then \(N_n\Rightarrow\mathrm{Poisson}(\lambda)\) (convergence in distribution).

**Proof idea.** The factorial moments determine the ordinary moments; the Poisson law is uniquely determined by its moments; convergence of all moments \(\Rightarrow\) convergence in distribution for this family (tightness is automatic for non-negative integers with converging means).

**Step that physics papers execute.** Compute \(\mathbb{E}[N]\), \(\mathbb{E}[N(N-1)]\), … by expanding indicators and estimating correlations. If off-diagonal terms factor, you get \(\lambda^k\).

**BCMN** do this for a *local window* of a REM-like spectrum.  
**We** want the same for \(T_{\mathrm{acc}}\) or \(V_m\), with randomness over primes.

---

## I.4 Poisson point processes (extremes as a gas)

A **Poisson point process** on the line with intensity measure \(\mu\) is a random set of points such that:

1. the number of points in a measurable set \(A\) is \(\mathrm{Poisson}(\mu(A))\);
2. disjoint sets get independent counts.

**REM extremes.** The lowest energies of the REM, after centering and scaling, converge to a Poisson point process on \(\mathbb{R}\). Locally (in a window), the count of levels is Poisson — a “gas of eigenvalues / energies.”

**Transfer.** After removing forced relations, accidental relations in a fixed \((p,s)\) window behave like such a gas.

---

## I.5 Birthday paradox and \(\ell^2\) vs \(\ell^\infty\)

Throw \(N\) balls independently into \(p\) bins (uniform).

- Expected number of colliding *pairs*: \(\approx N(N-1)/(2p)\).
- This depends on \(\sum_v \pi_v^2\) if bin probabilities are \(\pi_v\) (not necessarily uniform).

**Cauchy–Schwarz / collision bound.** If \(\pi\) is a probability on \(\{1,\ldots,p\}\),
\[
\sum_v \pi_v^2 \ge \frac{1}{|\mathrm{supp}\,\pi|},
\]
so many collisions \(\Rightarrow\) small support, and conversely a support lower bound follows from an upper bound on \(\sum\pi_v^2\).

**Norms of a multiplicity function.** Let \(r(v)=\#\{\text{objects mapping to }v\}\).

- \(\|r\|_2^2=\sum_v r(v)^2\) — energy / collisions (**annealed-friendly**).
- \(\|r\|_\infty=\max_v r(v)\) — worst fiber (**quenched / adversarial**).

Always \(\|r\|_\infty\le\|r\|_2\le\sqrt{\#\text{bins}}\,\|r\|_\infty\) in crude forms; more importantly, **they can scale differently**. A distribution can have \(\sum\pi_v^2\approx 1/p\) (looks uniform) while \(\max\pi_v\) is huge on a structured subset you never hit by random sampling.

**That is the birthday vs list-size paradox in one line.**

---

## I.6 Additive energy (combinatorics)

For \(G\subset\mathbb{F}_p\),
\[
E^+(G)=\#\{(x,y,z,w)\in G^4:x+y=z+w\}=\sum_v r_G(v)^2,
\]
where \(r_G(v)=\#\{(x,y)\in G^2:x+y=v\}\).

So energy *is* an \(\ell^2\) statistic of the sumset. Large energy \(\Leftrightarrow\) additive structure. For \(G=\mu_s\) we split energy into forced + accidental (Part V).

---

## I.7 Second moment method and truncation

**Second moment method (Paley–Zygmund style).**  
For a non-negative random variable \(X\),
\[
P(X>0)\ge\frac{(\mathbb{E} X)^2}{\mathbb{E}[X^2]}.
\]
If \(\mathbb{E}[X^2]\approx(\mathbb{E} X)^2\), then \(X\) is usually positive and concentrated in relative \(\ell^2\).

**Failure mode.** If one “bad atom” dominates \(\mathbb{E}[X^2]\) (a condensate peak), the ratio collapses and you learn nothing about the rest.

**Truncation / condensate subtraction.** Define \(X=X_{\mathrm{forced}}+X_{\mathrm{gas}}\) and apply moments only to \(X_{\mathrm{gas}}\). In log-correlated fields this is standard; in our fiber program it is: subtract Lam–Leung fibers, then estimate the remainder.

---

# Part II — Statistical mechanics background

## II.1 Configurations, energy, Boltzmann weights

A physical system has:

- a set \(\Sigma\) of **configurations** \(\sigma\) (e.g. spin assignments \(\pm 1\));
- an **energy function** \(E(\sigma)\in\mathbb{R}\);
- at inverse temperature \(\beta=1/T\), the **Boltzmann weight** \(e^{-\beta E(\sigma)}\);
- the **partition function** \(Z=\sum_{\sigma}e^{-\beta E(\sigma)}\);
- the **Gibbs measure** \(P(\sigma)=e^{-\beta E(\sigma)}/Z\).

**Ground state** = configuration(s) of minimal energy.  
**Low-temperature physics** = behaviour near the bottom of the energy spectrum.

We rarely need \(Z\) itself in the prize program; we need the *organization of low-lying levels*.

---

## II.2 Disorder: annealed vs quenched averages

Some systems have a random environment \(J\) (couplings, site energies). Then \(E_J(\sigma)\) depends on \(J\).

Two ways to average an observable \(O\):

1. **Annealed:** \(\mathbb{E}_J\bigl[\langle O\rangle_{E_J}\bigr]\) — average over disorder and thermal noise together (or average the partition function). Often easier; can erase rare bad samples.

2. **Quenched:** \(\mathbb{E}_J\bigl[f(\langle O\rangle_{E_J})\bigr]\) for a nonlinear \(f\) (e.g. free energy \(\log Z\), or \(\max\)). One sample of disorder is fixed first — the physically relevant case for a single material / a single prime field.

**Slogan.** Annealed = “average world.” Quenched = “typical fixed world,” with attention to extremes.

| Coding / arithmetic | Physics |
|---|---|
| Birthday / \(E^+\) over random subsets | Annealed / \(\ell^2\) |
| Max fiber, list size \(\Lambda\) for one \(p\) | Quenched / \(\ell^\infty\) |
| Average of \(T_{\mathrm{acc}}\) over primes \(p\equiv1(s)\) | Annealed over “disorder = prime” |

---

## II.3 Spin glasses (only what we need)

A **spin glass** has competing random interactions: many metastable states, rugged energy landscape. The REM is the *mean-field caricature* with **no geometry** — energies are i.i.d., so the landscape is maximally rugged and analytically solvable.

We do not need the Parisi formula. We need: *extremal statistics of many nearly independent energies \(\Rightarrow\) Poisson process.*

---

# Part III — The Random Energy Model (Derrida)

## III.1 Definition from scratch

- Configurations: \(\sigma\in\{1,\ldots,M\}\), usually \(M=2^N\).
- Energies: i.i.d. Gaussians \(E_\sigma\sim\mathcal{N}(0,N/2)\) (variance conventions vary).
- No notion of “neighbors”: the model is a pure list of random numbers.

**Partition function** \(Z=\sum_{\sigma}e^{-\beta E_\sigma}\). One can compute the free energy \(\mathbb{E}\log Z\) exactly in the large-\(N\) limit and see a freezing transition: below a critical temperature, the measure concentrates on a few lowest states.

## III.2 Extreme value statistics → Poisson

Order the energies \(E_{(1)}\le E_{(2)}\le\cdots\). After affine normalization \(e_i=a_N E_{(i)}+b_N\), the point process \(\sum_i\delta_{e_i}\) converges to a Poisson point process on \(\mathbb{R}\) with intensity \(\sim e^{c\,e}\,de\) (Gumbel/Poisson–Dirichlet phenomenology).

**Local REM.** Instead of the whole half-line of extremes, look at energies in a **window** of width \(O(1)\) around a level \(t\). Let \(N(t)\) = number of configurations with energy in that window. Then \(N(t)\to\mathrm{Poisson}(\lambda(t))\) under suitable scaling.

**Why “local”?** Global extremes are dominated by the absolute minimum; local windows see a dilute gas of levels — exactly the factorial-moment regime.

---

## III.3 Number partitioning and BCMN

**Number partitioning:** given random weights \(w_i\), find a subset with sum as close as possible to half the total — equivalent to minimizing \(|\sum \varepsilon_i w_i|\) for \(\varepsilon_i=\pm1\). Energies are correlated (they share weights), but in a window the REM approximation becomes accurate.

**Borgs–Chayes–Mertens–Nair (BCMN)** prove local REM / Poisson statistics for this model using:

1. indicator variables for “configuration in the window”;
2. Fourier analysis / characteristic functions to estimate correlations;
3. factorial moments \(\to\lambda^k\).

**What we steal.** Not the weights — the **proof architecture**:
\[
\text{count rare events}
\;\to\;
\text{expand }\mathbb{E}[N^{\underline{k}}]
\;\to\;
\text{show factorization}
\;\to\;
\mathrm{Poisson}(\lambda).
\]

---

## III.4 Bovier–Kurkova local REM

Same Poisson local statistics for certain spin-glass Hamiltonians. Confirms the phenomenon is not an artifact of number partitioning: **local spectral windows of disordered systems are Poisson gases.**

---

# Part IV — Condensate and two fluids

## IV.1 Bose–Einstein condensation (minimal)

Bosons (integer spin particles) can occupy the same quantum state. In an ideal Bose gas below a critical temperature, a **macroscopic fraction** of particles occupies the lowest single-particle mode — the **condensate**. The rest form a **thermal cloud** (excited states).

**Two-fluid picture (Landau):** hydrodynamics of He-II as interpenetrating

- **superfluid / condensate component** — coherent, dissipationless, fixed by the macroscopic wavefunction;
- **normal / gas component** — excitations that carry entropy.

You do not need quantum fields for our analogy. You need the **bookkeeping split**: macroscopic forced piece + dilute fluctuating piece.

## IV.2 Why this maps to roots of unity

Some additive relations among \(s\)-th roots of unity hold **identically over \(\mathbb{C}\)** (hence mod every prime): e.g. \(\zeta+(-\zeta)=0\). Lam–Leung classify vanishing sums; for \(s=2^v\) they are unions of antipodal pairs.

Those relations are the **condensate**: symmetry-forced, \(p\)-independent, macroscopic contribution to energy and to max fibers.

Other relations hold only when a cyclotomic integer is \(0\) mod a prime above \(p\). Those are the **gas**: rare, \(p\)-dependent, Poisson-like.

**Design rule.** Bound or analyze them separately. Never apply a single second moment to condensate + gas mixed together.

---

## IV.3 Classical plasma / two-fluid MHD (optional analogy)

Plasma physics also uses two-fluid equations (ions + electrons): collective modes vs collisional kinetic gas. Same moral — **collective / forced sector vs particle-like accidents** — but REM + BEC are the closer templates for our proofs.

---

# Part V — Number theory background on the reading list

## V.1 Roots of unity and \(\mu_s\)

A complex number \(\zeta\) is a **primitive \(s\)-th root of unity** if \(\zeta^s=1\) and \(\zeta^k\neq1\) for \(0<k<s\). The set of all \(s\)-th roots is the cyclic group \(\mu_s=\{1,\zeta,\zeta^2,\ldots,\zeta^{s-1}\}\).

In a finite field \(\mathbb{F}_p\) with \(s\mid(p-1)\), there is an isomorphic copy inside \(\mathbb{F}_p^*\). That is the “small circle” of the coding primer.

## V.2 Vanishing sums (Lam–Leung)

**Question.** For which weights \(n\) do there exist \(\zeta_1,\ldots,\zeta_n\in\mu_m\) (repetitions allowed) with \(\sum\zeta_i=0\) in \(\mathbb{C}\)?

**Lam–Leung theorem (statement for intuition).** The possible weights are exactly the non-negative integer combinations of the prime factors of \(m\). In particular, for \(m=2^v\), the only prime factor is \(2\), so vanishing sums have even weight and are built from **antipodal pairs** \(\zeta+(-\zeta)\).

**Role for us.** Exact description of the condensate for 2-power FFT subgroups.

## V.3 Cyclotomic fields and norms

The **\(s\)-th cyclotomic field** is \(\mathbb{Q}(\zeta_s)\), degree \(\varphi(s)\) over \(\mathbb{Q}\). Its ring of integers contains \(\mathbb{Z}[\zeta_s]\).

The **field norm** of \(\alpha\in\mathbb{Q}(\zeta_s)\) is
\[
N(\alpha)=\prod_{\sigma}\sigma(\alpha)\in\mathbb{Q},
\]
product over the \(\varphi(s)\) embeddings \(\sigma:\mathbb{Q}(\zeta_s)\to\mathbb{C}\). For \(\alpha\in\mathbb{Z}[\zeta_s]\), \(N(\alpha)\in\mathbb{Z}\).

**Key bridge.** For \(p\equiv1\pmod s\), the prime \(p\) splits completely into \(\varphi(s)\) degree-one primes of \(\mathbb{Z}[\zeta_s]\). Reducing mod such a prime sends \(\zeta_s\mapsto\omega\in\mathbb{F}_p\). Then
\[
\alpha_\tau=\sum\pm\zeta^{i_k}\equiv 0\pmod{\mathfrak{p}}
\quad\Leftrightarrow\quad
\text{the corresponding vanishing / energy equation holds in }\mathbb{F}_p.
\]
So accidents \(\Leftrightarrow\) \(p\) divides \(N(\alpha_\tau)\) (up to multiplicity bookkeeping — the incidence identity).

**Bound we use.** Each archimedean conjugate of a weight-\(m\) form has size \(\le m\), so \(|N(\alpha_\tau)|\le m^{\varphi(s)}\).

## V.4 Primes in arithmetic progressions (Thorner–Zaman role)

**Dirichlet.** Infinitely many primes \(p\equiv1\pmod s\) if \(\gcd(1,s)=1\).

**Quantitative PNT in APs.** For smooth moduli \(s=2^v\), refined theorems (Thorner–Zaman and related) give asymptotic counts of such primes in dyadic windows \([X,2X]\) once \(X\) is larger than a power of \(s\) (in our writeup: \(X\ge s^{12/5+\varepsilon}\)).

**Role.** Turns “average over \(p\equiv1(s)\)” into a theorem with an explicit range — the disorder ensemble is under analytic control.

## V.5 Chebotarev density (for Conjecture A.5 intuition)

**Chebotarev.** In a Galois extension \(L/K\), prime ideals are equidistributed among conjugacy classes of \(\mathrm{Gal}(L/K)\).

Splitting of \(p\) in cyclotomic fields is the model case (reduces to \(p\bmod s\)). Effective versions control error terms; uniformity in families of extensions with large discriminant is the bottleneck for proving sharp equidistribution of prime factors of all \(N(\alpha_\tau)\) at once.

**A.5.2 calibration (not Chebotarev).** The sharp-average gap is really a finite-integer problem: bound the collective \(\Omega\)-mass of \(\le s^m\) fixed norms among \(p\equiv1\pmod s\) in \((X,2X]\). Pointwise Chebotarev is out of range at \(X=s^{O(1)}\); the live attack is a bilinear count \(\sum_p\rho(p)\) (or \(\sum\rho^2\)) after orbit removal, with BMS-shaped sparse large sieves as the nearest toolshape. Konyagin’s pointwise \(E^+(\mu_s)\ll s^{5/2}\) only yields a hybrid \(\min(s^5/X,s^{5/2})\) — not the factor-\(s\) saving.

---

# Part VI — The domain transfer, step by step

## Step 1 — Identify rare events

Non-forced solutions to additive equations on \(\mu_s\) mod \(p\).

## Step 2 — Remove the condensate

Subtract Lam–Leung / trivial families:
\[
T_{\mathrm{acc}}=E^+-(3s^2-3s).
\]

## Step 3 — Replace disorder

BCMN: random weights.  
Us: random prime \(p\equiv1\pmod s\). Deterministic \(\alpha_\tau\), random divisibility.

## Step 4 — First moment (done unconditionally, sharp conjecturally)

Expand \(T_{\mathrm{acc}}\) via incidence with norms; bound \(\sum v_p(N(\alpha_\tau))\) using \(|N|\le m^{s/2}\) and count primes with Thorner–Zaman \(\Rightarrow\) \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\).  
Conjecture A.5 / target A.5.2 removes one factor \(s\); hybrid Thm A.5.2− (MRSS \(E^+\ll s^{49/20}\)) saves \(s^{3/20}\) near the TZ edge — still not sharp. Missing input: Lemma A.5.2\* on \(\sum\rho(p)^2\).

## Step 5 — Higher moments (open)

Prove \(\mathbb{E}_p[T_{\mathrm{acc}}^{\underline{k}}]\to\lambda^k\) for full Poisson — BCMN Part II analogue.

## Step 6 — Quenched fibers (open program)

Subtract condensate from max-fiber statistics; truncated second moment + average Weyl equidistribution of dilates \(t\cdot\mu_s\).

---

# Part VII — What transfers / what does not

| Concept | Transfers? | How |
|---|---|---|
| Annealed vs quenched | Yes | \(\ell^2\) vs \(\ell^\infty\); avg over \(p\) vs fixed \(p\) |
| Condensate / gas split | Yes | Lam–Leung vs accidents |
| Factorial moments → Poisson | Yes (program) | First moment partly proved |
| Local REM window / onset | Yes (heuristic + data) | \(s_m(p)=(m!p)^{1/(m-1)}\) |
| Gaussian energies, \(\beta\), \(Z\) | No | Not used |
| Literal BEC Hamiltonian | No | Bookkeeping only |
| Weather chaos / Lyapunov | No | Different randomness |

---

# Part VIII — Minimal reading list, with context

**Full annotated bibliography:** [minimal_reading_list.md](minimal_reading_list.md) (citations, learn/skip/map, study schedule).  
**Corpus index:** [CORPUS.md](CORPUS.md).

Short list (details there):

1. **Derrida — Random Energy Model** — Poisson extremes; prereq §§II–III.1–III.2.  
2. **Borgs–Chayes–Mertens–Nair — local REM / number partitioning** — factorial moments; our §A remix.  
3. **Bovier–Kurkova — local REM for spin glasses** — universality of local Poisson.  
4. **Lam–Leung — vanishing sums of roots of unity** — condensate classification.  
5. **Companion coding primer** — [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md).  
6. **Prize / coding targets** — ABF 2026/680, BCHKS 2025/2055, KKH 2026/782 (reading list §C).

**Optional deeper math (for Conjecture A.5 / fibers).**  
Washington (cyclotomic fields); effective Chebotarev surveys; large sieve; soundness sections of BCHKS / ABF — see reading list §§B2, D.

---

# Part IX — Worked micro-example (weight 4)

1. Over \(\mathbb{C}\), \(\zeta+(-\zeta)=0\) always — condensate.  
2. Count ordered solutions to \(x+y=z+w\) on \(\mu_s\): energy \(E^+\).  
3. Forced contribution evaluates to \(3s^2-3s\).  
4. Excess \(T_{\mathrm{acc}}=E^+-(3s^2-3s)=24s\,V_4\) when stabilizers are generic.  
5. Heuristic: \(\sim s^4/p\) ordered excesses \(\Rightarrow\) \(\mathbb{E} V_4\sim s^3/(24p)\).  
6. Physics: \(V_4\) is the local-REM count \(N\) in a window of density \(\lambda\sim s^3/(24p)\).  
7. Theorem: average excess \(O(s^5/p)\). Conjecture A.5: sharpen to \(s^4/p\).

---

## Exercises

1. Derive \(\mathbb{E}[X^{\underline{2}}]=\lambda^2\) for \(X\sim\mathrm{Poisson}(\lambda)\) from the p.m.f.  
2. Give an example of a probability vector on \(\{1,\ldots,p\}\) with \(\sum\pi_v^2=1/p\) but \(\max\pi_v\ge 1/2\). (Hint: impossible for the equality case of CS unless uniform — instead arrange \(\sum\pi_v^2\approx 2/p\) with one large atom and a flat sea; compute birthday vs \(\|r\|_\infty\).)  
3. Why does subtracting \(3s^2-3s\) before applying a second moment mirror “removing the condensate”?  
4. In the BCMN→arithmetic dictionary, what plays the role of (a) configuration, (b) energy, (c) disorder, (d) window count \(N(t)\)?  
5. Read Lam–Leung’s statement for \(m=p\) prime vs \(m=2^v\); why are FFT domains the rigid case?

---

## Pointers in this repo

- Corpus index: [CORPUS.md](CORPUS.md)
- Coding primer: `undergrad_smooth_domains_proximity.md`
- Annotated reading list: `minimal_reading_list.md`
- Full program: `submission_stark_prime_admissibility.md` §4 and §A
- Claims only: `proximity_prize_report.md` §5
- Lean energy identity: `../Proxigap/EnergyIdentity.lean`
