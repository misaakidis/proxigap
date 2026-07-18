# Lit sweep #3: mixed ensembles, coset normalization, subset-restricted RS

*2026-07-18. Adversarial research brief (follow-up to [`cluster_count_Nt.md`](cluster_count_Nt.md)). Objects created by B8 (half-quenched moment) and B10 (translation / coset-leader supply). Dead ends from sweeps #1–2 not re-reported.*

Parent: [CORPUS.md](CORPUS.md). Related: [`bridging_lemma.md`](../bridging_lemma.md) B8–B10, [`Nt_attack.md`](Nt_attack.md), [`lines_above_johnson.md`](../lines_above_johnson.md).

**Regime (mandatory).** \(n=2^{21}\), \(k=n/2\), KoalaBear \(p\approx2^{31}\), challenge field up to \(q=p^6\approx2^{186}\). Annealed \(A(t)=\binom{n}{t}q^{k+1-t}\). Lightweight log-cutoff (Stirling/`lgamma`):

| quantity | value |
|---|---|
| \(A(t)<1\) at \(q=p^6\) | \(t\approx 1{,}059{,}856\) (\(+11{,}280\) above \(k\); \(\approx0.505\,n\)) |
| \(A(t)<1\) at base \(p\) | \(t\approx 1{,}116{,}050\) (\(+67{,}474\) above \(k\)) |
| Johnson agreement \(\lceil n\sqrt{R}\rceil\) | \(\approx 1{,}482{,}911\) (\(\approx0.707\,n\)) |
| mid-window | \(t\in(k,\sqrt{kn})\subset(k,t_J)\) |
| \(\sqrt{q}\) | \(\approx2^{93}\) bits — vacuous additive error past cutoff |

Matches the cutoff numbers already logged in [`cluster_count_Nt.md`](cluster_count_Nt.md).

---

## Q1 — Mixed (quenched/annealed) ensembles for list / agreement statistics

**Target.** A bound that is **uniform in one word** and **on-average in a correlated second word** that *generates a line* \(\{f_1+\gamma f_2\}\): \(\forall f_1\), for almost all generators \(f_2\), a list-type / cluster statistic is \(\le |\Lambda(\cdot,f_1)|+\)annealed slack (B8). Also: any prior naming of an “exceptional set of generators” of a line and its census.

### Spielman–Teng smoothed analysis (JACM 2004; STOC’01) — [BREAKS]

**Statement.** For an algorithm \(A\), smoothed complexity \(=\max_x\mathbb E_{\tilde x\leftarrow\mathrm{pert}(x)}[\mathrm{cost}(A,\tilde x)]\).

**Regime.** Algorithmic runtime under input noise. Not a list / agreement enumerator; not a line in \(\mathbb F^n\); no \(\forall f_1\) / almost-all-\(f_2\) coding-statistic theorem.

### Code-smoothing / decoding↔LPN reductions (Debris–Alazard–et al.; arXiv:2408.03742 and lineage) — [BREAKS]

**Statement.** A distribution \(Z\) \(\varepsilon\)-smooths a code if \(X_C+Z\) is TV-close to uniform; used to reduce worst/average decoding hardness to LPN-like problems.

**Regime.** Average over **noise / syndrome** randomness, not over a second generator of an affine line. Smoothing distributions are channel-side. Quantifiers wrong for B8.

### Guruswami–Smith oblivious / computationally bounded channels (JACM 2016; FOCS’10) — [BREAKS]

**Statement.** Codes achieving Shannon rate against additive (oblivious) errors, and list-decoding against poly-size / log-space channels.

**Regime.** “Partially adversarial” = restricted **channel**. Averaging is over channel coins or over a circuit class — not over a generator word \(f_2\) correlated with a fixed base \(f_1\).

### Random-error unique decoding for every code (Guruswami–Hastad–Kopparty–et al.; arXiv:1001.1781) — [BREAKS]

**Statement.** For every code of relative distance \(\delta\), for \(\rho\le\delta-\varepsilon\), a **random** error pattern of weight \(\rho n\) leaves a unique codeword in the ball w.h.p.

**Regime.** Average over noise. Uniform in the *code*, not mixed \(\forall f_1 / \mathbb E_{f_2}\) over a line.

### “Almost all evaluation points” RS list decoding (Rudra–Wootters; Guo–Li–Shangguan–Tamo–Wootters; BGM23; GZ23; AGL24) — [BREAKS] as Q1 match; [PLAUSIBLE] neighbour for Q3

**Statement.** For almost all choices of distinct evaluation points, RS is list-decodable (far) beyond Johnson / to capacity.

**Regime.** Randomness is in the **domain**, not in a line generator. Closest surface-level “\(\forall\) / almost-all” dialect in list decoding, but wrong free variable.

### Exceptional-generator census / mixed line ensembles — [NOT FOUND]

No prior theorem found that bounds a list-type statistic of the pencil \(\{f_1+\gamma f_2\}\) with quantifiers \(\forall f_1\), average / almost-all \(f_2\). No named “exceptional set of generators” of a line matching B8’s \(q^{-s}\)-sparse exceptional census.

---

## Q2 — Coset-leader normalization in CA / MCA / proximity-gap proofs

**Target.** Do BCIKS20 / BCHKS25 / Hab24–25 / GG25 / FRI soundness proofs already normalize received words modulo the code (“WLOG \(f\) is a coset leader” / “WLOG \(\Delta(f,C)\) attained at \(0\)”), and if so, is that combined with **per-line hypothesis supply**?

### Classical single-word fact — [VERIFIED] folklore; not B10

For a **linear** code \(C\), \(\Delta(f-c,C)=\Delta(f,C)\) for all \(c\in C\). So for a **single** received word one may translate so that a nearest codeword is \(0\) (standard-array / coset-leader decoding). This is textbook; it is **not** the two-word MCA-line package.

### BCIKS20 (ePrint 2020/654; NSF full text inspected) — [NOT FOUND] for B10-style step

**What is there.** Proximity gaps for affine spaces via BW/GS over function fields; FRI section uses **domain** cosets of 2-smooth groups (fold partitions), not coset leaders of the RS code as a WLOG on received words. Grepped full text: “without loss of generality” appears for linear-algebra rank reductions; “coset” is overwhelmingly FRI-domain language.

**What is not there.** No lemma of the form “WLOG both generators of the tested line are coset leaders of \(C\)” feeding a per-line hypothesis. No MCA bad-fraction invariance under \((f_1,f_2)\mapsto(f_1-w,f_2-v)\).

### BCHKS25 / Haböck MCA notes (ECCC TR25-169; ePrint 2025/2110 HTML/PDF text) — [NOT FOUND] for B10 package

**What is there.** Improved proximity-gap / MCA bookkeeping; AHIV17–style collinearity: if many \(z\) have \(\Delta(u_0+zu_1,p_0+zp_1)\le\gamma\) then correlated agreement on a common domain (ePrint 2025/2110, Lemma 1 citing AHIV17/BKS18).

**What is not there.** Collinearity assumes proximate combinations; it does not normalize \((u_0,u_1)\) to coset leaders before supplying a line kernel. No translation-class reduction of the hypothesis.

### GG25 / Crites–Stewart / concurrent FRI (2025–2026) — [NOT FOUND] for B10 package

Inspected abstracts and available HTML for CS25 (2025/2046), threshold-halving (2026/858), action–orbit (2026/861): none advertise a coset-leader WLOG on both line words combined with per-line supply. (2026/861 uses multiplicative **orbit** structure on challenges — different “coset”.)

### Attribution hygiene (precise)

| Claim | Status |
|---|---|
| Single-word translate-by-codeword for Hamming distance to linear \(C\) | Classical — **do not claim novelty** |
| MCA / CA proofs already do B10’s two-word translation + restrict supply to leaders | **[NOT FOUND]** in BCIKS / BCHKS / Hab / GG25 |
| B10 novelty | Shrink to: **invariance of the line’s MCA bad set/fraction under translating either word**, **re-reading B8’s exceptional set as translation-removable**, and **Lean supply theorem** `mcaErrorLE_of_lineKernel_main` (scalar lines \(1/q\) + class bounds at some translate of every non-scalar line) |

---

## Q3 — List decoding of RS restricted to adversarial subsets of a structured domain
##       (post-B10 persistent sector; center of gravity)

**Object.** After B10, surviving difficulty is agreements of \(\mathrm{RS}[\mathbb F,\mathcal L=\mu_n,k]\) with a fixed word **on a large adversarial** \(Z\subsetneq\mathcal L\) (zero set of a small-support coset-leader generator) — i.e. list decoding of the code punctured/restricted to \(Z\), where \(Z\) is **not** promised to be a subgroup, coset, or random set.

### (a) List sizes on arbitrary \(n'\)-subsets of \(\mu_n\) beyond Johnson

| Result | Flag |
|---|---|
| Johnson / Guruswami–Sudan on **any** evaluation domain | **[VERIFIED]** — algorithmic list decoding up to Johnson for every RS instance; applies to \(Z\) |
| Capacity / beyond-Johnson for **random** evaluation sets (BGM23; GZ23; AGL24; Shangguan–Tamo conjecture resolved) | **[VERIFIED]** — wrong quantifier (random \(Z\), not adversarial) |
| Large-list lower bounds for **structured / full** domains (Ben-Sasson–Kopparty–Radhakrishnan; Guruswami–Rudra list-recovery limits) | **[VERIFIED]** — shows structure can force huge lists; does not classify arbitrary subsets of \(\mu_n\) |
| Beyond-Johnson poly list size for **every** / **adversarial** \(Z\subset\mu_n\) of size \(\asymp n\) | **[NOT FOUND]** |

**Regime.** Prize mid-window agreements sit in \((k,\sqrt{kn})\), i.e. **below** Johnson agreement \(\approx0.707n\). So even on \(Z\), the live question is combinatorial list size in a below-Johnson / near-annealed band — where structured domains are known to be dangerous and random domains are known to be good, with **nothing in between for adversarial subsets of \(\mu_n\)**.

### (b) Do BGM / GZ / AGL techniques apply to adversarial subsets of a structured domain?

**GM-MDS / Shangguan–Tamo intersection matrices / higher-order MDS.** These are **genericity** tools: they require evaluation points that are algebraically generic or sampled randomly (or randomly punctured from a large ambient field). Proofs are probabilistic method over the domain, or algebraic identities that fail when points satisfy unexpected polynomial relations.

**Flag.** **[BREAKS]** as a transfer to worst-case \(Z\subset\mu_n\). An adversary choosing \(Z\) as the zero set of a sparse coset leader can keep multiplicative structure (unions of cosets of a subgroup of \(\mu_n\), AP in discrete log, etc.) that is the opposite of “generic.”

No paper found that runs GM-MDS / MDS(\(\ell\)) analysis for evaluation sets that are arbitrary subsets **of a fixed multiplicative subgroup**.

### (c) Does puncturing a smooth domain by a constant fraction restore near-generic list behavior?

| Statement | Flag |
|---|---|
| **Random** puncturing of RS / low-bias codes restores strong list-decodability (Rudra–Wootters “abundant puncturings”; BGM randomly punctured RS; Guo–Zuckerman-style) | **[VERIFIED]** positive for *random* puncturing |
| **Adversarial** / structured puncturing of \(\mu_n\) restores capacity-level lists | **[NOT FOUND]** |
| Counterexample direction: large structured RS remain bad (BSKR full-field; AGL Prop.\ 1.5-style: RS of length \(n\ge q/c\) can fail capacity for some rates; KKH attacks exploit smooth-domain structure) | **[PLAUSIBLE]** that some large \(Z\subset\mu_n\) retain structured sublists — not a theorem that *every* large \(Z\) is bad |

**Closest evidence either way.** Positive: abundance of *good* random puncturings. Negative: existence of *bad* evaluation configurations and structured-domain attacks. Neither answers the persistent-sector quantifier (adversary-chosen \(Z=\)zeros of a weight-\(e_2\) leader).

---

## Q4 — Delta watch (days matter)

| Item | Relation to brief | Flag |
|---|---|---|
| **ABF 2026/680** — July 2026 update (KKH comparison, MCA lower bound) | Survey refresh of the prize substrate | **[CONCURRENT]** meta |
| **2026/861** Action–Orbit FRI soundness above Johnson (\(O(1)/\|F\|\); cyclic domain symmetry; sparse-input unconditional; general-input ↔ dominance conjecture Q2) | Uses smooth-domain multiplicative structure; cites ABF Lemma 6.13; **not** mixed ensembles / B10 / subset-restricted RS | **[CONCURRENT]**; different mechanism |
| **2026/858** FRI via threshold halving | CA-based above-Johnson FRI with inherent \(2\times\) query overhead | **[CONCURRENT]** |
| Line-local / mixed-ensemble MCA; cluster-count \(N_t\); RS+\(\langle f_2\rangle\) coset weights; translation-invariance packaging | — | **[NOT FOUND]** new external item since sweep #2 |

*Note.* 2026/861’s “coset” language is challenge-orbit / domain-coset, not B10 coset-leader normalization. Do not conflate.

---

## (i) Top-3 transferable

1. **Random-puncturing / generic-RS capacity line (BGM–GZ–AGL)** — techniques and statements are the correct *neighbourhood* for Q3, but only after replacing adversarial \(Z\) by a random one; use as the “what proved territory looks like” benchmark, not as a black-box for the persistent sector.
2. **AHIV / BKS / Hab collinearity lemmas** — correct CA/MCA glue once a line has many good challenges; orthogonal to B8/B10; cite when closing MCA from line bounds.
3. **2026/861 action–orbit** — shows smooth-domain multiplicative symmetry can buy above-Johnson FRI *without* CA; relevant as a parallel Track-B neighbour, not as a solution to Q1–Q3.

## (ii) Explicit [NOT FOUND] list (first-class)

1. Mixed \(\forall f_1 / \)almost-all-\(f_2\) bound on a **line-cluster / list-type** statistic (B8 shape).
2. Named **exceptional-generator census** for affine lines in the CA/MCA literature.
3. **B10 package** in BCIKS / BCHKS / Hab / GG25: two-word translation invariance of MCA bad fraction **plus** restricting hypothesis supply to coset-leader representatives.
4. Beyond-Johnson / capacity list bounds for **adversarial** evaluation subsets \(Z\subset\mu_n\).
5. Transfer of GM-MDS / higher-order MDS proofs to **worst-case subsets of a fixed structured domain**.
6. Theorem that **adversarial** (constant-fraction) puncturing of \(\mu_n\) restores near-generic list behavior.
7. External post-sweep-#2 item on mixed-ensemble MCA, \(N_t\), or translation-packaged line kernels.

## (iii) Agent synthesis — Q3 routes the descent endgame

**Synthesis (labeled).** The answer is **not** “puncturing restores generic behavior” for the post-B10 persistent sector.

- Closest **positive** evidence: random puncturings are abundant and achieve capacity (Rudra–Wootters; BGM/GZ/AGL). If the zero set \(Z\) were random, the endgame would land in proved territory.
- Closest **negative** evidence: structured / full domains admit large lists and explicit attacks (BSKR; KKH; AGL-style large-\(n/q\) failures). The persistent \(Z\) is chosen by an adversary as \(\{f_2=0\}\) for a small-support coset leader — structurally closer to “structured remnant of \(\mu_n\)” than to “uniform random subset.”
- Therefore: **descent after B10 lands in a new named open problem**, peer to the cluster-count kernel in §7 / [`cluster_count_Nt.md`](cluster_count_Nt.md):

> **Persistent-sector list problem.** Bound \(\lvert\Lambda(\mathrm{RS}[\mathbb F,\mu_n,k],\,1-(t+1)/n,\,f|_Z)\rvert\) (or the agreement list on \(Z\)) for adversarial \(Z\subsetneq\mu_n\) of size \(\ge(1-O(e_2/n))n\) arising as zero sets of coset-leader generators, in the prize window \(t\in(k,\sqrt{kn})\).

Both outcomes remain valuable: a proof that every such \(Z\) behaves like a random puncturing would close into BGM-style territory; a structured counterexample on some coset-leader zero set would join \(N_t\) as a prize-facing open problem.
