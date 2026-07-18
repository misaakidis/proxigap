# Minimal reading list — annotated bibliography
*(external sources for the corpus; read after the two primers)*

Parent index: [CORPUS.md](CORPUS.md).  
Internal prerequisites: [undergrad_smooth_domains_proximity.md](undergrad_smooth_domains_proximity.md), [physics_primer_rem_two_fluid.md](physics_primer_rem_two_fluid.md).  
Citation neighborhood (who cites the hubs): [literature.md](literature.md).

This file expands the “minimal reading list” into a usable research bibliography: **what each item is, what to learn, what to skip, and how it plugs into our program.**

---

## How to use this list

1. Do **not** start here cold — finish Parts I–V of the physics primer and the undergrad coding primer first.  
2. For each item below: read the **Learn** bullets; use **Map to our work** when returning to the submission.  
3. Depth tiers: ★ skim / ★★ read carefully / ★★★ study proofs.

---

## A. Physics / disordered systems (our proof skeleton)

### A1. Derrida — Random Energy Model ★★

**What it is.** The solvable mean-field spin glass with i.i.d. Gaussian energies and no geometry.

**Learn**
- Configuration space as a pure list of random energies.
- Freezing / condensation onto low states at low temperature.
- Extreme energies organize as a Poisson point process after scaling.

**Skip (first pass).** Full replica calculations; historical spin-glass controversy.

**Map to our work.** Accidental relations ↔ rare low “energies”; Poisson gas intuition for \(V_m\).

**Entry points.** Derrida’s original REM papers (1980–81); any modern lecture notes titled “Random Energy Model” or chapters in Bovier’s *Statistical Mechanics of Disordered Systems*.

**Prereq in corpus.** Physics primer §§II–III.1–III.2.

---

### A2. Borgs–Chayes–Mertens–Nair — local REM / number partitioning ★★★

**What it is.** Proof that a *window* of the number-partitioning spectrum has Poisson statistics, via factorial moments + Fourier analysis.

**Citation (common).** Borgs, Chayes, Mertens, Nair — *Random Energy Model and number partitioning* / related local-REM notes (cond-mat era; e.g. arXiv cond-mat/0501760 lineage).

**Learn**
- Difference between global extremes and a **local window** count \(N(t)\).
- Factorial-moment method: \(\mathbb{E}[N^{\underline{k}}]\to\lambda^k\Rightarrow\mathrm{Poisson}(\lambda)\).
- How correlations are killed (characteristic functions / Fourier).

**Skip (first pass).** Optimal algorithmic consequences of partitioning; constant polishing.

**Map to our work.** Submission §A is the arithmetic remix:  
disorder = prime \(p\equiv1\pmod s\),  
energy = cyclotomic norm,  
\(N(t)\) = accidental energy / \(V_m\).  
First moment ↔ Theorems A.4–A.7 + Conjecture A.5; higher moments still open.

**Prereq in corpus.** Physics primer §I.3, §III.3; submission §A.1–A.6.

---

### A3. Bovier–Kurkova — local REM for spin glasses ★★

**What it is.** Local Poisson statistics for (some) spin-glass Hamiltonians — same window phenomenology beyond number partitioning.

**Entry.** Bovier–Kurkova local REM papers / HAL reports (e.g. hal-00004581 lineage); Bovier’s book chapters on REM and p-spin.

**Learn**
- Universality of local Poisson level statistics in disordered spectra.
- Language of point processes in the extreme regime.

**Map to our work.** Justifies treating “local REM” as a *method class*, not a one-off partitioning trick.

**Prereq.** Physics primer §II.3, §III.2–III.4.

---

### A4. (Optional) Two-fluid / BEC notes ★

**What it is.** Landau two-fluid model; ideal Bose gas condensation.

**Learn.** Macroscopic coherent component vs thermal excitations — *bookkeeping*, not microscopic dynamics.

**Map.** Condensate ↔ Lam–Leung; gas ↔ accidents. Physics primer Part IV is enough for our purposes; a standard statistical-mechanics chapter on BEC is optional color.

---

## B. Arithmetic condensate (forced relations)

### B1. Lam–Leung — vanishing sums of roots of unity ★★★

**What it is.** Classification of when \(\sum_{i=1}^n\zeta_i=0\) for \(m\)-th roots of unity over \(\mathbb{C}\).

**Citation.** T.Y. Lam, K.H. Leung — *On vanishing sums of roots of unity* (J. Algebra / arXiv math/9511209).

**Learn**
- Possible weights = non-negative integer combinations of prime factors of \(m\).
- For \(m=2^v\): only antipodal-pair constructions — our condensate.

**Map.** Forced floor \(3s^2-3s\) in \(E^+\); faithfulness = “no gas yet.”

**Prereq.** Physics primer §V.1–V.2; undergrad primer §§3–4.

---

### B1b. Myerson / Barber — how small can a weight-4 sum be? ★★

**What it is.** \(f(k,n)=\) smallest nonzero \(|\sum\) of \(k\) complex \(n\)th roots of unity|.

**Citations.** G. Myerson, *Amer. Math. Monthly* **93** (1986), 457–459; S. Barber, arXiv:[2104.15057](https://arxiv.org/abs/2104.15057) (Prop. 3(c); *Bull. Lond. Math. Soc.*) — exact
\[
f(4,n)=4\sin^2(\pi/n)\quad(n\text{ even, large})=4\pi^2/n^2\,(1+O(1/n^2)).
\]

**Map.** Unconditional input (M4) to Lemma A.5.3.8: \(\min_w|\alpha|_w=f(4,s)\) for non-forced weight-4 \(\alpha\) in the \(\mathbb{Z}_2\)-tower. **Not** our discovery — cite, do not re-conjecture.

**Prereq.** Lam–Leung (B1); submission §A.5.3(f).

---

### B2. (Optional) Washington — *Introduction to Cyclotomic Fields* ★★

**Learn.** \(\mathbb{Q}(\zeta_s)\), Galois action, ring of integers, norms — enough to read the incidence identity.

**Map.** \(N(\alpha_\tau)\) and splitting of \(p\equiv1\pmod s\).

**Prereq.** Physics primer §V.3.

---

## C. Prize / coding theory (the target)

### C1. Arnon–Boneh–Fenzi — Open Problems… ★★★

**Citation.** ePrint [2026/680](https://eprint.iacr.org/2026/680) (July 2026 update). Local copy if present: `../2026-680.pdf`.

**Learn**
- Grand MCA and grand list-decoding challenges; \(\varepsilon^*=2^{-128}\).
- Notation: \(\varepsilon_{\mathrm{mca}}\), \(\Lambda(\mathcal{C}^{\equiv m})\), smooth domains.
- Known window (Johnson to near-capacity ceilings); what ABF already tabulates (KKH packaging).

**Map.** Our note is a **partial** contribution: admissibility / relation spectrum at STARK scales — not a full \(\delta^*\).

**Also:** [proximityprize.org](https://proximityprize.org/) for rules (peer review, ePrint timestamp, Lean encouraged).

---

### C2. Ben-Sasson–Carmon–Haböck–Kopparty–Saraf (BCHKS) ★★★

**Citation.** ePrint [2025/2055](https://eprint.iacr.org/2025/2055) — *On Proximity Gaps for Reed–Solomon Codes* (and lineage from BCIKS).

**Learn**
- Definition of **admissibility** (Def 1.11) and Conjecture 1.12.
- §1.4.3 proposal: check deployed primes by birthday collisions of random \(\ell\)-tuples.
- Funnel from proximity gaps to additive combinatorics of subgroups.
- **Thm 1.9:** proximity gaps past the list-decoding radius with \(o(1)\) loss need \(a\ge q/(2n)\) — PG above Johnson requires list above Johnson (same polarity as Crites–Stewart / `ListToMCA`).
- Beyond-Johnson hardness (Thm 1.6) uses **char-2 additive subspace** domains — does **not** kill smooth \(\mu_{2^v}\) MCA; not an A2/\(N_t\) tool.

**Map.** BabyBear birthday + CIs execute their admissibility experiment. Thm 1.9 supports the line-decoding reduction; do not import additive-domain hardness into the smooth-domain kernel.

---

### C3. Krachun–Kazanin–Haböck (KKH) ★★★

**Citation.** ePrint [2026/782](https://eprint.iacr.org/2026/782) — *Failure of proximity gaps close to capacity*.

**Learn**
- Lemma 1: sumset lower bounds for \(\mu_s\) when \(p>s^{s/2}\) (norm / resultant method).
- Remark 5: list-size lower bounds from combinatorial vanishing polynomials — **unconditional** near-capacity lists.
- Where their theorem **stops**: STARK scales \(s\sim\log p\) lie outside \(p>s^{s/2}\).

**Map.** Ceiling packaging ∈ ABF; our novelty is the hole they leave (deployed primes + gas law), not rediscovering Remark 5.

---

### C4. Crites–Stewart ★★

**Citation.** ePrint [2025/2046](https://eprint.iacr.org/2025/2046).

**Learn.** Capacity-style conjectures fail; barriers for lifting CA/MCA; corrected formulations toward list-decoding capacity.

**Map.** Why “prove admissibility” ≠ “prize \(\delta^*\) solved.”

---

### C5. Concurrent MCA progress (skim) ★

| Item | Why skim |
|---|---|
| ePrint [2026/1432](https://eprint.iacr.org/2026/1432) | Tiny MCA past Johnson (\(O(1/n)\) in radius) |
| ePrint [2026/891](https://eprint.iacr.org/2026/891) | Interleaving stability for MCA |
| ePrint [2025/2051](https://eprint.iacr.org/2025/2051) | Polynomial generators preserve MCA to Johnson |
| arXiv [2607.10572](https://arxiv.org/abs/2607.10572) (GYXK26) | List counterexample ⇒ MCA lower bound (Lean: `ListToMCA`) |

**Map.** Orthogonal positive-MCA track; cite, don’t duplicate. GYXK is the *negative* dual of GCXK.

---

### C6. STARK-lane adjacency (new / underexploited) ★★

Items already on the queue that were unchecked, plus concurrent FRI papers and one concurrent Lean census that touches Lam–Leung.

| Item | Why read | Overlap vs us |
|---|---|---|
| S-two whitepaper [2026/532](https://eprint.iacr.org/2026/532) **App. A.5** | Formal Conjectures 1–2: prime-field list/line-decodability up to Elias radius; cites KK/KKH | Same *hope* about prime fields; **no** energy identity / \(V_m\) / BabyBear birthday |
| Fenzi–Sanso [2025/2197](https://eprint.iacr.org/2025/2197) | Extension-code list-size ⇒ ~10-bit soundness cut for BabyBear/Goldilocks/KoalaBear | Practical stakes for small fields; **not** admissibility arithmetic |
| Chai–Fan [2026/858](https://eprint.iacr.org/2026/858) | Half-threshold CA above Johnson; **Poisson/sub-Poisson** moments of *list size* \(M\) | **Annealed** \(M\) (Thm 23/39), not quenched \(E_w\) max-fiber; different RV from \(V_m\) |
| Action–Orbit FRI [2026/861](https://eprint.iacr.org/2026/861) | Cyclic-domain orbit symmetry ⇒ \(O(1)/\|F\|\) FRI commit soundness; mentions BabyBear/Goldilocks deployment | Uses \(\mu_n\) structure for *bad-challenge orbits*, not additive energy of \(\mu_s\) |
| Zhu–Wan [arXiv:1101.0289](https://arxiv.org/abs/1101.0289) | \(e_1\)-fiber asymptotics for multiplicative \(H\); Thm 1.1 | Nonvacuous only \(\|H\|\gtrsim\sqrt q\); **vacuous** at prize huge index |
| Gottig–Pérez–Privitelli [arXiv:2401.06964](https://arxiv.org/abs/2401.06964) | Joint-\(m\) moment SSP via diagonal varieties | \(D=\mathbb F_q\) (or large image); small \(\mu_{2^v}\) **breaks** |
| Lai–Wan [arXiv:1910.05894](https://arxiv.org/abs/1910.05894) / FFTA 2020 | Poly-time decision \(N>0\) for monomial/Dickson images, fixed \(m\) | Thm 10 needs \(\|D\|\gtrsim n\sqrt q\); prize \(D\) **breaks**; not max-fiber |
| Nguyen PhD 2019 (UCI) | Exact \(N_2\) for \(D=\mathbb F_q\); Li–Wan sieve | Full-field only; subgroup cites Zhu–Wan |
| rs-mca `slackMCA` (concurrent draft) | Locator fibers \(=\) list size; Galois-amplified monomial-prefix poly lists for huge \(p\) | Same object shape; threshold \(\exp(Cn\log n/\sigma)\) ≠ STARK; not a peer-reviewed close |
| Haböck–Levit–Papini Circle STARKs [2024/278](https://eprint.iacr.org/2024/278) | M31 circle FFT / FRI; (M31⁴, …, 248) admissibility instance already in BCHKS | Domain change; BCHKS already records Mersenne admissibility |
| ArkLib / DeltaStar research map (Lean census) | Explicit 2-power Lam–Leung + antipodal decomposition for *vanishing-sum census* attacks | **Closest narrative twin** to our condensate bookkeeping; no Poisson gas / \(E^+=3s^2-3s+24s\cdot V_4\) |

**Formula absence (STARK lane).** No ePrint surveyed states \(E^+(\mu_s)=3s^2-3s+24s\cdot V_4\), \(V_m\sim\mathrm{Poisson}(s^{m-1}/(m!\,p))\), or \(\mathbb{E}_p[T_{\mathrm{acc}}]\sim s^4/p\). Closest formula cousins live in additive combinatorics (Konyagin/MRSS upper bounds on \(E^+(\Gamma)\); KKH resultant/norm for *injectivity* of \(r\)-sums when \(p>s^{s/2}\)), not as average accidental-energy laws.

**Map.** Import orbit-counting (861) and half-threshold CA (858) for protocol context; treat DeltaStar Lam–Leung as concurrent Lean priority (cite, align condensate language); keep our novelty claim on two-fluid + empirical BabyBear admissibility. Zhu–Wan / GPP / Lai–Wan / Nguyen are polarity neighbors that **break or vacate** at huge-index \(\mu_{2^v}\); rs-mca locator-fiber draft is the closest concurrent positive shape (watch, not a close).

---

## D. Analytic number theory (inputs to §A)

### D1. Prime number theorem in arithmetic progressions / Thorner–Zaman ★★

**Learn.** Quantitative counts of primes \(p\equiv a\pmod q\) for smooth \(q\); ranges of uniformity.

**Map.** Ensemble of disorder \(p\equiv1\pmod s\) in Theorems A.4–A.7 (\(X\ge s^{12/5+\varepsilon}\)).

**Entry.** Thorner–Zaman papers on PNT in APs / Chebotarev refinements; Iwaniec–Kowalski chapters for classical background.

---

### D2. Large sieve / sparse factorizations (for Conjecture A.5) ★★★

**Learn.** Large-sieve inequalities for sparse sequences; Turán–Kubilius; why pointwise Chebotarev fails at \(X=s^{O(1)}\); **why family Chebotarev (Pierce) is a mismatch** for fixed-\(s\) finite norm lists.

**Map.** Attack sketch in submission §A.5.1–A.5.2 (finite-integer formulation; large-sieve weaker target).

**Priority reading**
- Kowalski — large sieve / sieve for Frobenius (sparse integer sequences) — **preferred near-term route for Lemma A.5.2\*** / \(O(s^m/\log X)\).
- Murphy–Rudnev–Shkredov–Shteinikov ([1712.00410](https://arxiv.org/abs/1712.00410)) — \(E^+(\mu_s)\ll s^{49/20}\log^{1/5}s\) for \(s\le\sqrt{p}\); upgrades hybrid Thm A.5.2− (saves \(s^{3/20}\) at TZ). Older Konyagin \(E^+\ll s^{5/2}\) is weaker in this range.
- Baker–Munsch–Shparlinski, *Mathematika* 2022 ([2103.12659](https://arxiv.org/abs/2103.12659)) — sparse large sieve controlled by \(E^+\) of moduli; best nearby *shape*, but **does not** imply Lemma A.5.2\* (roles-reversed; low \(E^+(\mathcal{P}_X)\) insufficient for our \(\rho\)).
- Optional / roles-reversed: Baier–Zhao (*Acta Arith.* 2006; [math/0602116](https://arxiv.org/abs/math/0602116)); Halupczok–Munsch ([2110.13257](https://arxiv.org/abs/2110.13257)) — large sieve / BV for sparse *moduli*, not for factoring a fixed norm list.
- Thorner–Zaman, *Algebra Number Theory* **2019** ([1803.02823](https://arxiv.org/abs/1803.02823)) — unified/improved pointwise Chebotarev (explains why single-\(\tau\) bounds fail at \(X=s^{O(1)}\)).
- Pierce–Turnage-Butterbaugh–Wood, *Inventiones* ([1709.09637](https://arxiv.org/abs/1709.09637)) — effective Chebotarev for almost all fields in a **varying-disc** family; **not on-diagonal for A.5** (fixed cyclotomic field, finite \(\{N(\alpha_\tau)\}\)).
- Stewart, *Acta Math.* 2013 — large prime factors of \(\Phi_n(\alpha,\beta)\) with congruence \(\equiv\pm1\pmod n\); nearby cyclotomic factorization, wrong parameters (growing \(n\)).
- **Negative calibration (eliminant height):** Checa–Emiris–Konaxis ([2602.13039](https://arxiv.org/abs/2602.13039)) + Sombra ([math/0211449](https://arxiv.org/abs/math/0211449)) — sparse-resultant Newton-polytope heights; for univariate \(4\)-nomial pairs stay Hadamard-order \(\log|R_v|=O(s)\) (submission §A.5.3). Gómez-Pérez–Gutiérrez–Ibeas–Sevilla (*Bull. Aust. Math. Soc.* 2009; [doi:10.1017/s0004972708001275](https://doi.org/10.1017/s0004972708001275)) — \(v_p(\mathrm{Res})\ge\deg\gcd\bmod p\) (multiplicity bookkeeping only).

**Prereq.** Physics primer §V.5; submission §A.5–A.5.2; probe [`verify_A5_norms.py`](verify_A5_norms.py).

**Negative calibration.** Sparse-moduli BV / norm-form sieves are **roles-reversed** vs A.5. Max-order \(\Omega^{(s)}\) and squarefree excess do not save a factor \(s\) at \(X=s^{O(1)}\). Classical TK needs dense \(n\le x\). No paper currently proves A.5 / A.5.2.

---

## E. Internal corpus (re-read as “papers”)

Treat these as first-class documents in the research corpus:

| Doc | Read as |
|---|---|
| [proximity_prize_report.md](proximity_prize_report.md) | Survey of *our* corrected claims |
| [submission_stark_prime_admissibility.md](submission_stark_prime_admissibility.md) | Partial prize note |
| [proximity_prize_session_archive.md](proximity_prize_session_archive.md) | Lab notebook / history of dead ends |
| [EnergyIdentity.lean](../Proxigap/EnergyIdentity.lean) | Formal artifact for §4.1 |

---

## Suggested study schedule

| Day | Task |
|---|---|
| 1 | Primers (coding + physics Parts I–IV) |
| 2 | Lam–Leung + undergrad §§4–6 + report §§5–6 |
| 3 | Derrida skim + BCMN first-moment section |
| 4 | BCHKS Def 1.11–1.12 + our §3 birthday writeup |
| 5 | KKH Lemma 1 + Remark 5; compare to report §3, §8 retractions |
| 6 | Submission §A end-to-end; Conjecture A.5 |
| 7+ | ABF 2026/680 selectively; analytic NT as needed for A.5 |

---

## Checklist (reading progress)

- [ ] Derrida / REM intuition  
- [ ] BCMN factorial moments  
- [ ] Bovier–Kurkova local REM (skim)  
- [ ] Lam–Leung  
- [ ] Myerson / Barber \(f(4,n)\) (input to A.5.3.8)  
- [ ] BCHKS admissibility  
- [ ] KKH Lemma 1 + Remark 5  
- [ ] ABF 2026/680 grand challenges  
- [ ] Crites–Stewart barriers (skim)  
- [ ] Thorner–Zaman role in §A  
- [ ] Our submission §A + Conjecture A.5  

---

*This file is the external + annotated half of the corpus; [CORPUS.md](CORPUS.md) links everything else.*
