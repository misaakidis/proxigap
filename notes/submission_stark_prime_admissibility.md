# Admissibility and the relation spectrum of STARK FFT primes

*Submission draft toward the Ethereum Proximity Prize (partial contribution).  
Target: peer-reviewable note → ePrint. Status tags: [FACT-C] = exact computation (`reproduce.py`); [FACT-L] = published; [DERIV] = derived here; [CONJ] = conjectured with evidence; [OPEN].  
Last calibrated against Arnon–Boneh–Fenzi ePrint 2026/680 (July 6, 2026 update) and Krachun–Kazanin–Haböck ePrint 2026/782.*

---

## Abstract

BCHKS reduce near-capacity proximity-gap failures over prime fields to an *admissibility* conjecture on multiplicative subgroups \(\mu_s\subset\mathbb{F}_p^\times\). KKH prove the needed sumset bound only for \(p>s^{s/2}\) — excluding every STARK FFT prime at the operative scales \(s\approx\log p\).

**Conceptual core.** The additive relations of \(\mu_s\) form a two-fluid system: a \(p\)-independent **condensate** (Lam–Leung antipodal structure) plus a dilute **gas** of modular accidents. An exact energy identity isolates the gas:
\[
E^+(\mu_s)=(3s^2-3s)+T_{\mathrm{acc}},\qquad T_{\mathrm{acc}}=24s\cdot V_4
\]
(generically). Heuristically \(\mathbb{E}_p[T_{\mathrm{acc}}]\sim s^4/p\); we prove the slightly weaker average \(O(s^5/p)\) (and \(O(s^{m+1}/p)\) at every even weight), so on average only the condensate can threaten the \(2^{-128}\) list budget. Empirically, shared large prime factors of cyclotomic norms are almost never Poisson accidents — they are **unit resonances** \(\alpha'=u\,\pi^k\sigma_t(\alpha)\) (same odd ideal up to Galois). The remaining unlock therefore splits cleanly: **count resonances** (algebraic census \(R(s)\sim s^{1.2}\) through \(s=64\)), then assume **ideal privacy** (distinct odd ideals rarely share primes of norm \(>s^{12/5}\)).

We execute the BCHKS birthday check on BabyBear (empirical admissibility at \(b\in\{64,128,256\}\)), record Lam–Leung faithfulness through \(s=2048\) with first weight-4 failure at BabyBear \(s=4096\) matching the predicted onset, and isolate the sharp gas law as Conjecture A.5. Technical distance-to-sharpness (MRSS hybrids, Thorner–Zaman windows, \(\kappa\)/\(\theta\) packaging) is deferred to §A — scaffolding, not the face of the contribution.

**Partial** prize note: mechanism and evidence for BCHKS Conjecture 1.12 at cryptographic scales. Does **not** determine \(\delta^*\) for MCA or \(\Lambda(\mathcal{C}^{\equiv m})\). KKH ceilings are already in ABF26 App. C / §6.4.

**Prize-face pointer.** The Hamming-agreement / list-size face of the prize, the reduction tree (Λ ← PG/CA ← admissibility ← two-fluid / A.5.3\*\*), and the exact missing link (condensate-truncated \(\ell^\infty\) fibers → \(\lvert\Lambda\rvert\)) are isolated in `notes/prize_face_hamming_agreements.md`. Archimedean Bass cancellation mid-flight: `notes/archimedean_cancellation.md` (polylog \(\|\lambda(u)\|_2\) obstructed).

---

## 1. Prize context and what we do / do not claim

**Grand challenges** ([proximityprize.org](https://proximityprize.org/); ABF26): for smooth-domain RS codes at rates \(\rho \in \{1/2,1/4,1/8,1/16\}\) and \(\varepsilon^* = 2^{-128}\), determine the largest \(\delta^*\) with
\[
\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta^*)\le \varepsilon^*,
\qquad
\bigl|\Lambda(\mathcal{C}^{\equiv m},\delta^*)\bigr| \le \varepsilon^*\cdot|\mathbb{F}|.
\]

**Known window** (ABF26 Table 1; KKH26; DG25; CS25): Johnson \(\le \delta^* \le 1-\rho-\Theta(1/\log n)\). ABF26’s July update already tabulates concrete KKH / antipodal list lower bounds crossing \(2^{-128}\) near \(\delta^*\approx 0.492\) at \(\rho=1/2\).

**Face of the contribution (conceptual core).**

| Claim | Status |
|---|---|
| Exact identity \(E^+=\) Lam–Leung floor \(+\,T_{\mathrm{acc}}\) (\(=24s\cdot V_4\) generically) | **Claimed** [FACT-C / Lean] |
| Two-fluid law: condensate + Poisson gas \(\sim s^{m-1}/(m!\,p)\) | **Claimed empirically** [FACT-C]; [CONJ] as a law |
| Proved average \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\) — only condensate threatens \(\varepsilon^*\) on average | **Claimed** [THEOREM §§A.4, A.7] |
| Sharp gas law \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]\sim s^m/p\) | [CONJ A.5] |
| Tail coincidences are unit resonances, not Poisson accidents (\(s\le64\)); census \(R(s)\sim s^{1.2}\) | **Claimed** [FACT-C]; algebraic half of unlock |
| (M4) Myerson/Barber \(f(4,s)\); Lemmas A.5.3.8–9 Bass box / \(\ell^2\) gap | **(M4) cited** [FACT-L]; S1 shortcut **obstructed** [§A.5.3(h)]; polylog-\(\|\lambda(u)\|_2\) **obstructed** [`archimedean_cancellation.md`]; live [OPEN]: direct \(\|c\|_\infty=O(1)\) |
| Ideal privacy (distinct odd ideals rarely share primes \(>X\)) | [CONJ A.5.3\*\* analytic half] |
| Empirical BabyBear admissibility at \(b\in\{64,128,256\}\) | **Claimed** [FACT-C] |

**Scaffolding (how close current tools get; details in §A).** Not the conceptual content — the exponent ladder measuring distance to A.5.

| Claim | Status |
|---|---|
| Hybrid average via MRSS \(E^+\ll s^{49/20}L^{1/5}\) at TZ edge \(X=s^{12/5}\) | [THEOREM A.5.2−] |
| Weak Off / max·sum forms (\(\kappa=9/20\), eff. \(\theta=1.85\)) | [THEOREM A.5.3.6]; open improvement \(\kappa<9/20\) |
| Lemma A.5.2\* (bilinear \(\sum\rho^2\) with \(\theta<2\)) | **[OPEN]** |
| Condensate-truncated \(\ell^\infty\) fiber bounds | **Open** — stated program |
| Coset / KKH ceiling packaging; \(\delta^*\) for MCA / \(\mathcal{C}^{\equiv m}\) | **Not claimed** — ABF26 / out of scope |

### 1.1 Notation aligned with ABF26 [FACT-L]

We use the prize paper’s symbols so that the grand challenges above are unambiguous. All MCA/CA notions are with respect to the family of **affine lines** \(L=\{f_1+\gamma f_2\}_{\gamma\in\mathbb{F}}\) in \(\mathbb{F}^n\) (ABF26 §4.1). Lean spellings: `Proxigap/Code.lean`, `Proxigap/Agreement.lean`.

| Symbol | ABF26 | Meaning (one line) |
|---|---|---|
| \(\mathrm{RS}[\mathbb{F},\mathcal{L},k]\) | Def 2.11 | Reed–Solomon: evaluations of \(\deg<k\) polynomials on domain \(\mathcal{L}\) |
| \(\mathcal{C}^{\equiv m}\) | Def 2.9 | \(m\)-**interleaved** code: words \(\iota\to\mathbb{F}^m\) whose \(m\) rows each lie in \(\mathcal{C}\) |
| \(\lvert\Lambda(\mathcal{C},\delta,f)\rvert\) | Def 2.8 | number of codewords of \(\mathcal{C}\) within relative distance \(\delta\) of \(f\) |
| \(\lvert\Lambda(\mathcal{C},\delta)\rvert\) | Def 2.8 | \(\max_f\lvert\Lambda(\mathcal{C},\delta,f)\rvert\) (list-size bound) |
| \(\varepsilon_{\mathrm{ca}}(\mathcal{C},\delta_{\mathrm{fld}},\delta_{\mathrm{int}})\) | Def 4.1 | correlated-agreement error (fraction of \(\gamma\) close at \(\delta_{\mathrm{fld}}\) while the pair is far at \(\delta_{\mathrm{int}}\) on \(\mathcal{C}^{\equiv 2}\)) |
| \(\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta)\) | **Def 4.3** | **mutual** correlated-agreement error: fraction of \(\gamma\) for which some agreement set \(S\) with \(\lvert S\rvert\ge(1-\delta)n\) makes \(f_1+\gamma f_2\) agree with \(\mathcal{C}\) on \(S\), but the pair \((f_1,f_2)\) does **not** agree with \(\mathcal{C}^{\equiv 2}\) on \(S\) |
| \(\varepsilon^*\) | prize | soundness budget; we take \(\varepsilon^*=2^{-128}\) |

**Relations (ABF26):** \(\varepsilon_{\mathrm{pg}}\le\varepsilon_{\mathrm{ca}}\le\varepsilon_{\mathrm{mca}}\). The grand MCA challenge asks for the largest \(\delta^*_{\mathcal{C}}\) with \(\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta^*_{\mathcal{C}})\le\varepsilon^*\); the grand list challenge asks the same for \(\lvert\Lambda(\mathcal{C}^{\equiv m},\delta^*)\rvert\le\varepsilon^*\cdot\lvert\mathbb{F}\rvert\).

**Notational firewall.** BCHKS **admissibility** \((q,a,b)\) (Def 1.11; our §2–§3) is an additive-combinatorial property of a multiplicative subgroup of \(\mathbb{F}_q^*\). It is an *input* to proximity-gap / CA analyses, **not** a synonym for \(\varepsilon_{\mathrm{mca}}\) or \(\Lambda\). This note bounds and measures admissibility / the relation spectrum of \(\mu_s\); it does **not** claim a value of \(\delta^*\) for Def 4.3 or for \(\mathcal{C}^{\equiv m}\).

---

## 2. The literature gap we fill

**BCHKS Definition 1.11.** \((q,a,b)\) is *admissible* if some multiplicative subgroup \(G\subseteq\mathbb{F}_q^*\), \(|G|=b\), satisfies \(|G^{(+\ell)}|\ge a\) for \(\ell=b/2\).

**Conjecture 1.12.** For infinitely many primes \(q\), some \(b\le 10\log q\) makes \((q,q/10,b)\) admissible.

**KKH Lemma 1.** If \(p>s^{s/2}\) and \(s\) is a 2-power, then \(\#\{\text{distinct \(r\)-sums of }\mu_s\}\ge 2^r\binom{s/2}{r}\). Norm bound: \(s\lesssim 15\) for BabyBear (\(p\approx 2^{31}\)), \(s\lesssim 24\) for Goldilocks (\(p\approx 2^{64}\)).

**Operative prize scales.** Admissibility and FRI folding use \(s\approx\log q\) up to a few hundred — **outside every theorem**. BCHKS §1.4.3: for practical \(q\), check collision probability of random \(\ell\)-tuples from a size-\(b\) subgroup. That is the experiment we run.

---

## 3. Empirical admissibility [FACT-C]

**Setup.** BabyBear \(p=2^{31}-2^{27}+1\), generator \(31\); Goldilocks \(p=2^{64}-2^{32}+1\), generator \(7\). Birthday test: \(N=2\times 10^6\) random \(t\)-subsets of \(\mu_s\), collision count \(C\) among sums. Support estimator via Cauchy–Schwarz: \(|G^{(+t)}|\ge 1/\sum\hat\pi_v^2=N(N-1)/(2C)\). Confidence: Garwood 95% upper CL on \(C\sim\mathrm{Poisson}\) (valid regime \(N\ll p\)), hence a 95% lower CL \(S_{\mathrm{lo}}\) on support (`verify_birthday.py`).

### 3.1 BabyBear — quantitative admissibility

Uniform prediction \(\mathbb{E}[C]=N(N-1)/(2p)=993.4\). Need \(S_{\mathrm{lo}}\ge p/10\) for BCHKS \((q,q/10,b)\).

| Set | \(t\) | \(C\) | \(C/\mathbb{E}_{\mathrm{unif}}\) | \(S_{\mathrm{lo}}/p\) (95%) |
|---|---|---|---|---|
| \(\mu_{64}\) | 32 | 1006 | 1.013 | **0.937** |
| \(\mu_{128}\) | 64 | 955 | 0.961 | **0.986** |
| \(\mu_{128}\) | 32 | 973 | 0.979 | **0.968** |
| \(\mu_{256}\) | 64 | 1053 | 1.060 | **0.897** |
| \(\mu_{256}\) | 128 | 946 | 0.952 | **0.995** |
| random 128-set | 64 | 1012 | 1.019 | 0.932 |
| AP \(\{1,\ldots,128\}\) | 64 | \(2.68\times 10^9\) | \(\sim 10^6\) | (structured) |

All \(\mu_s\) counts lie within \(\approx 2\sigma\) of uniform, and every 95% lower CL satisfies \(S_{\mathrm{lo}}/p\ge 0.90\gg 0.1\). Hence **empirical admissibility of \((\mathrm{BabyBear},\,{\sim}q,\,b)\) for all \(b\in\{64,128,256\}\)** — in particular \(b=128\le 10\ln q\approx 214\).

### 3.2 Goldilocks — sampling barrier

At \(N=2\times 10^6\), \(\mathbb{E}_{\mathrm{unif}}[C]=1.08\times 10^{-7}\). Observed: \(C=0\), all \(N\) sums distinct, for every \((s,t)\in\{64,128,256\}\times\{s/2,s/4\}\). The zero-collision Garwood bound only gives \(S_{\mathrm{lo}}\approx 6.7\times 10^{11}\) (\(S_{\mathrm{lo}}/p\approx 3.6\times 10^{-8}\)) — **\(2.8\times 10^{6}\) short of \(p/10\)**. Reaching \(S_{\mathrm{lo}}\ge p/10\) from a collision-free certificate needs \(N\gtrsim\sqrt{0.6\,p}\approx 3.3\times 10^9\); getting \(O(1)\) expected collisions under uniformity needs \(N\sim 2^{32}\). Birthday sampling at feasible \(N\) therefore **cannot** certify Goldilocks admissibility; the evidence for Goldilocks remains the exact rigidity of §3.3 (energy / vanishing sums), not a support lower bound.

### 3.3 Complementary exact rigidity

Weight-3 vanishing sums: \(0\). Weight-4: exactly \(\binom{s/2}{2}\) (antipodal-pair unions only) for \(s\in\{128,256\}\) in both fields. Additive energy \(E^+(\mu_s)=3s^2-3s\) exactly for \(s\le 2048\) (both fields) and \(s=4096\) in Goldilocks. First excess: BabyBear \(s=4096\), \(+294{,}912=72s\).

Exact \(t\)-sum coverage for enumerable \(\binom{s}{t}\) (identical in both fields — char-\(0\) forcing):

| \(s\) | \(t\) | \(\lvert\mu_s^{(+t)}\rvert\) | \(\binom{s}{t}\) |
|---|---|---|---|
| 16 | 8 | 3 281 | 12 870 |
| 20 | 10 | 28 321 | 184 756 |
| 24 | 12 | 119 953 | 2 704 156 |

Small-\(s\) coverage \(\ll p\): the admissibility regime is \(s\sim\log p\), consistent with §3.1.

*Caveat.* The Garwood CL treats \(C\) as Poisson; the true collision count is a U-statistic. Dependence is weak for \(N\ll p\) and \(\mathbb{E}[C]=O(10^3)\), but a fully rigorous Bernstein-U bound remains a polishing item.

---

## 4. The two-fluid law [FACT-C / CONJ]

### 4.1 Exact identity

Quotienting the scaling symmetry of \(x+y=z+w\) on \(\mu_s^4\):
\[
\boxed{E^+(\mu_s) = 3s^2 - 3s + 24s\cdot V_4(\mu_s,p)\,.}
\]
Here \(V_4\) counts projective nondegenerate vanishing 4-sums (no antipodal pair, up to \(\mu_s\)-scaling); \(24=4!\). The floor \(3s^2-3s\) is the Lam–Leung count (char-\(0\) forced, identical mod every \(p\)).

Verified: every nonzero excess among 13 observations across 12 NTT primes is a multiple of \(24\); BabyBear \(s=4096\) has \(V_4=3=72/24\) by direct enumeration (generic exponents, \(\gcd=1\)).

### 4.2 Poisson hierarchy

\[
V_m(\mu_s,p)\;\sim\;\mathrm{Poisson}\!\Bigl(\frac{s^{m-1}}{m!\,p}\Bigr),\qquad
s_m(p)=\Theta\bigl((m!\,p)^{1/(m-1)}\bigr).
\]

| Evidence | Points | Fit |
|---|---|---|
| \(m=4\) | 44 \((p,s)\) across 11 NTT primes | zeros and counts (e.g. \(5\cdot 2^{25}+1\): packs \((0,0,12,96)\) vs \(\lambda=(0.20,1.6,12.8,102.4)\)) |
| \(m=6\) | 9 points | BabyBear \(s=512\): \(V_6=24\) vs \(\lambda=24.27\); KoalaBear: \(23\) vs \(22.94\); \(5\cdot 2^{25}+1\): \(303\) vs \(291.3\) |

Extracted accidents are structureless (no torsion/subfield pattern), including the early fluctuation at \(27\cdot 2^{26}+1\).

### 4.3 Interpretation

\(\mu_s\) mod \(p\) is a **two-fluid** system:
- **Condensate:** cyclotomically forced relations (Lam–Leung) — exact, \(p\)-independent; dominate \(\ell^\infty\) (max fiber).
- **Gas:** Poisson accidents — rate \(s^{m-1}/(m!\,p)\); dominate \(\ell^2\) (energy, birthday).

At admissibility scale \(s\approx\log p\), relations of weight \(m\lesssim\log p/\log\log p\) should be exactly forced. Gas fibers are \(O(1)\); **only the condensate threatens the \(\varepsilon^*\) budget**.

**Unlock in one sentence [DERIV / FACT-C].** Shared large prime factors of the cyclotomic norms \(N(\alpha_\tau)\) are, through \(s=64\), **unit resonances** (same odd ideal up to Galois), not independent accidents — so the sharp average reduces to an algebraic census of resonances plus an analytic **ideal-privacy** axiom (§A.5.3). The MRSS / Thorner–Zaman / \(\kappa\)-\(\theta\) material in §A measures how far standard tools already reach; it is scaffolding around this split.

### 4.4 Falsifiable predictions

1. \(s_4(\mathrm{Goldilocks})\approx(24p)^{1/3}\approx 2^{22.9}\): Lam–Leung-exact at weight 4 through \(s=2^{22}\); first accidents at \(s=2^{23}\)–\(2^{24}\).
2. \(s_6(\mathrm{Goldilocks})\approx(720\cdot 2^{64})^{1/5}\approx 2^{14.7}\).
3. For any new FFT prime, onset table from \((m!\,p)^{1/(m-1)}\) in advance.

### 4.5 Tool validation pointer

Bookkeeping identities, onsets, Mertens obs/pred, MRSS hybrid saving, and CS/Off \(\theta\)-implication are validated in **§A.2 (Tool validation of the calculus)** [FACT-C]. Python orbit-gcd sanity remains in `verify_pair_vanishing.py` (\(s=8\): zero; \(s=16\): only \(\{17,113\}\)).

---
## 5. Consequences for the prize funnel

1. **BCHKS Conj 1.12 at STARK primes** is empirically supported at the exact scales protocols use — the hole KKH Lemma 1 leaves open.
2. **Faithfulness onset is predictive**, not mysterious: BabyBear \(s=4096\) is the first measured failure of the KKH conclusion at a real prime, matching \(s_4(p)\).
3. **Sharpened fiber conjecture** [CONJ]:  
   \[
   \max_\alpha \#\{T\in\binom{\mu_s}{t}: e_j(T)=\alpha_j,\,j\le J\}
   \;\le\;
   \underbrace{\text{forced term}}_{\text{condensate}}
   +
   \frac{\binom{s}{t}}{q^J}\cdot 2^{O(\log q)}.
   \]
   Proof strategy: truncated second moment after subtracting the condensate; missing input is average Weyl equidistribution of dilates \(t\cdot\mu_s\) (weaker than pointwise Bourgain).

4. **Not sufficient alone** for \(\delta^*\): still need (i) reduction completeness (extremal clusters coset-structured), (ii) lift to MCA / \(\mathcal{C}^{\equiv m}\) (Crites–Stewart Thm 2 barrier; ABF26 §5).

---

## 6. Relation to concurrent prize work

| Effort | Focus | Overlap |
|---|---|---|
| ABF26 (July update) | Survey + concrete KKH attack tables | Owns the ceiling packaging; we cite, not redo |
| KKH26 | Unconditional near-capacity CA/list failure for Linnik/Thorner–Zaman primes | Complementary: they need large \(p\); we study fixed STARK primes |
| DeltaStar / ArkLib | Lean MCA decoupling; pins \(\delta^*\) in [Johnson, KKH] | Orthogonal: formal MCA reduction vs arithmetic of \(\mu_s\) |
| ePrint 2026/1432 | Tiny positive MCA past Johnson (\(O(1/n)\)) | Positive side; we supply negative-side arithmetic evidence |

---

## A. Proof program: the average-case gas rate (BCMN skeleton) [DERIV + FACT-C anchor]

This section upgrades the Poisson law of §4.2 from a single-prime fit to an **average-over-primes statement** with an explicit proof skeleton. The relevant physics engine is the factorial-moment / Fourier method of Borgs–Chayes–Mertens–Nair (local REM for number partitioning, ePrint cond-mat/0501760) and Bovier–Kurkova (local REM for spin glasses, hal-00004581). Those papers prove Poisson convergence of *random* energy spectra; here the "energy" is deterministic (a cyclotomic integer), so the randomness is transported to the **choice of prime** \(p\equiv 1\pmod s\), and the analytic inputs become cyclotomic norms + PNT in arithmetic progressions.

### A.1 The robust object: accidental additive energy

Work with the always-integer quantity
\[
T_{\mathrm{acc}}(\mu_s,p) := E^+(\mu_s,p) - (3s^2-3s),
\]
the excess additive energy over the Lam–Leung condensate floor. Generically \(T_{\mathrm{acc}} = 24s\cdot V_4\); we use \(T_{\mathrm{acc}}\) rather than \(V_4\) because at small primes some accidents have a nontrivial stabilizer under the \(\mu_s\)-scaling / \(S_4\) action, so the clean \(24s\) orbit factor (hence integrality of \(V_4\)) fails. \(T_{\mathrm{acc}}\) never does.

### A.2 Ensemble anchor [FACT-C, `verify_avg_v4.py`]

Averaging the exact \(T_{\mathrm{acc}}\) over all primes \(p\equiv 1\pmod s\) in a window, compared to \(\sum s^4/p\):

| \(s\) | window | #primes \(\equiv 1\) | \(\sum T_{\mathrm{acc}}\) | obs \(/\sum(s^4/p)\) | obs \(/\sum(s^3/p)\) |
|---|---|---|---|---|---|
| 64 | \([10^6,5\cdot10^6]\) | 8442 | 30 720 | 0.53 | 34.0 |
| 128 | \([10^6,5\cdot10^6]\) | 4237 | 431 616 | 0.93 | 118.9 |
| 128 | \([5\cdot10^6,9\cdot10^6]\) | 3936 | 204 288 | 1.32 | 168.3 |
| 256 | \([10^6,3\cdot10^6]\) | 1083 | 2 552 832 | 0.98 | 251.2 |

The \(s^4/p\) column is \(O(1)\) and consistent with constant \(1\); the \(s^3/p\) column diverges with \(s\). **Conclusion:** \(\mathbb{E}_p[T_{\mathrm{acc}}] = s^4/p\cdot(1+o(1))\), i.e. \(\mathbb{E}_p[E^+(\mu_s)] = 3s^2-3s + s^4/p\,(1+o(1))\) — exactly the average form of \(V_4\sim\mathrm{Poisson}(s^3/(24p))\).

**Weight-6 ensemble [FACT-C].** Same script, excess \(T_{\mathrm{acc}}^{(6)}=E_3^+-F_6(s)\) over the Lam–Leung floor \(F_6\) (measured at accident-free reference primes):

| \(s\) | window | #primes | \(\sum T_{\mathrm{acc}}^{(6)}\) | obs\(/\sum(s^6/p)\) | obs\(/\sum(s^5/p)\) |
|---|---|---|---|---|---|
| 64 | \([10^6,1.5\cdot10^6]\) | 1103 | 51 135 360 | 0.83 | 52.9 |
| 128 | \([10^6,1.8\cdot10^6]\) | 901 | 2 858 615 040 | 0.98 | 125.4 |

Again \(s^6/p\) sits at constant \(\sim 1\), while \(s^5/p\) diverges — the average form of \(V_6\sim\mathrm{Poisson}(s^5/(720p))\), matching §A.7's sharp conjecture \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]\sim s^m/p\).

#### Tool validation of the calculus [FACT-C]

Independent recomputation of the bookkeeping identities, rates, and onsets via Wolfram Language / Wolfram|Alpha MCP (`WolframLanguageEvaluator`, `WolframAlpha`), cross-checked against `verify_avg_v4.py` / `verify_pair_vanishing.py` where noted. **Consistency of the calculus only — does not prove Conjecture A.5 or Lemma A.5.2\*.**

**Confirmed.**

| Check | Result |
|---|---|
| Condensate floor \(E^+(\mu_s)=3s^2-3s\) over \(\mathbb{C}\) (\(V_4=0\)) | Exact high-precision root-of-unity energy for \(s=8,16,32\) (excess \(0\)) |
| \(\lambda_4=s^3/(24p)\); \(T_{\mathrm{acc}}=24s\cdot V_4\Rightarrow\mathbb{E}[T_{\mathrm{acc}}]=s^4/p\) when \(\mathbb{E}[V_4]=\lambda_4\) | Algebraic identity, all tested \(s\in\{8,\ldots,256\}\), BabyBear / Goldilocks |
| Crude \(O(s^5/p)\) vs sharp \(s^4/p\) | Ratio exactly \(s\); hybrid A.5.2− / MRSS at \(X=s^{12/5}\): numerical saving \(s^{3/20}\) (= \(1.87,\,2.07,\,2.30\) at \(s=64,128,256\); \(s^{3/20}/L^{1/5}=1.40,\,1.51,\,1.63\)) |
| Onset \(s_4=(24p)^{1/3}\), \(s_6=(720p)^{1/5}\) | BabyBear: \(3642.26\) (\(\approx2^{11.83}\)), \(270.55\) (\(\approx2^{8.08}\)). Goldilocks: \(7.622\cdot10^6\) (\(\approx2^{22.86}\)), \(2.659\cdot10^4\) (\(\approx2^{14.70}\)) |
| Protocol \(s\) vs onset | BabyBear FRI \(s\le2048\): \(0.56\times s_4\) (pre-onset); \(s=4096\): \(1.12\times s_4\) (near onset; obs \(V_4=3\), \(\lambda_4\approx1.42\)). Goldilocks: \(2^{20}\) at \(0.14\times s_4\); near onset only \(\sim2^{22}\)–\(2^{23}\). Weight-6 onset much earlier (BB \(\lambda_6(s=512)\approx24.3\); GL \(s_6\sim2^{14.7}\)) |
| §A.2 Mertens \(\sum s^4/p\) | Wolfram recompute on the four \(m=4\) windows: obs/pred \(0.531,\,0.929,\,1.315,\,0.981\) (matches table). \(m=6\): \(0.811,\,0.980\) |
| Off-diagonal per-pair bound \(\log\gcd/\log X\le s\log2/\log X\) | At \(s=16\), \(X=s^{12/5}\approx776\): bound \(=5s\log2/(12\log s)=5/3\approx1.667\) |

**Stressed.**

- **CS bridge / Off vs A.5.2\*.** Averaged Off \(\ll s^9/\log X\) (Thm A.5.3−) is missing a factor \(1/X\) relative to the Lemma A.5.2\* shape \(s^{9+\theta}/(X\log X)\). At the TZ edge \(X=s^{12/5}\) this forces effective \(\theta=\log_s X=12/5=2.4>2\), so Off alone **cannot** unlock any \(\theta<2\). Against a trial \(\theta=1.9\), the Off/target ratio is \(\sqrt{s}\) (\(=8,\,11.3,\,16\) at \(s=64,128,256\)).
- Poisson rare-event layer (not multi-prime histogrammed here): at BabyBear \(s=4096\), \(\lambda_4\approx1.42\), \(P(V=3)\approx0.116\) (obs \(V_4=3\) unsurprising). Ensemble reports \(\sum T_{\mathrm{acc}}\), not \(\mathrm{Var}(V_m)\).

**Not proved** (untouched by these tools): Lemma A.5.2\* (\(\theta<2\)); sharp Conjecture A.5; Goldilocks \(V_4\) at \(s\sim2^{23}\) (infeasible by direct search).

### A.3 Cyclotomic reformulation [DERIV]

Let \(\zeta\) be a primitive \(s\)-th root of unity and, for \(\tau=(i,j,k,l)\), set \(\alpha_\tau := \zeta^{i}+\zeta^{j}-\zeta^{k}-\zeta^{l}\in\mathbb{Z}[\zeta_s]\). By Lam–Leung (for \(s\) a 2-power the only vanishing sums of \(s\)-th roots of unity are antipodal pairings), \(\alpha_\tau=0\) exactly on the forced/condensate tuples (count \(3s^2-3s\)); every other \(\alpha_\tau\) is a **nonzero** cyclotomic integer with all \(\varphi(s)=s/2\) archimedean conjugates of modulus \(\le 4\), hence
\[
\bigl|N_{\mathbb{Q}(\zeta_s)/\mathbb{Q}}(\alpha_\tau)\bigr| \le 4^{\varphi(s)} = 2^{s},
\qquad \omega(N(\alpha_\tau)) \le s .
\]
An accidental solution mod \(p\) is precisely a tuple with \(\alpha_\tau\in\mathfrak{p}\) for some prime \(\mathfrak{p}\mid p\) of \(\mathbb{Z}[\zeta_s]\); the exact bookkeeping (with the correct \(s/2\) multiplicity) is the incidence identity of §A.4.

### A.4 The incidence identity and the unconditional first-moment theorem

**Lemma (incidence identity) [DERIV].** For \(p\equiv 1\pmod s\), with \(\alpha_\tau := \zeta^{i}+\zeta^{j}-\zeta^{k}-\zeta^{l}\) for \(\tau=(i,j,k,l)\),
\[
\tfrac{s}{2}\,E^+(\mu_s,p) \;=\; \sum_{\tau\in(\mathbb{Z}/s)^4} \#\{\mathfrak{p}\mid p:\ \alpha_\tau\in\mathfrak{p}\},
\]
the inner count over the \(\varphi(s)=s/2\) degree-one primes of \(\mathbb{Z}[\zeta_s]\) above \(p\) (all of norm \(p\), since \(p\) splits completely).

*Proof.* Each \(\mathfrak{p}\mid p\) induces \(\mathbb{Z}[\zeta_s]/\mathfrak{p}\cong\mathbb{F}_p\) sending \(\zeta_s\mapsto\omega_\mathfrak{p}\), a primitive \(s\)-th root of unity in \(\mathbb{F}_p\). Then \(\alpha_\tau\in\mathfrak{p}\iff \omega_\mathfrak{p}^{i}+\omega_\mathfrak{p}^{j}=\omega_\mathfrak{p}^{k}+\omega_\mathfrak{p}^{l}\), so \(\#\{\tau:\alpha_\tau\in\mathfrak{p}\}=E^+(\mu_s,p)\); this is independent of \(\mathfrak{p}\) because \(\tau\mapsto t\tau\) (\(\gcd(t,s)=1\)) is a bijection of \((\mathbb{Z}/s)^4\) preserving the equation. Summing over the \(s/2\) primes gives the identity. ∎

Split \(\tau\) by whether \(\alpha_\tau=0\) in \(\mathbb{Z}[\zeta_s]\). By Lam–Leung (weight-4 vanishing sums of 2-power roots of unity are unions of antipodal pairs), the forced set has size exactly \(3s^2-3s\); each forced \(\tau\) has \(\alpha_\tau\in\mathfrak{p}\) for all \(s/2\) primes, recovering the condensate floor. Hence
\[
T_{\mathrm{acc}}(\mu_s,p)=\tfrac{2}{s}\!\!\sum_{\tau\ \text{non-forced}}\!\!\#\{\mathfrak{p}\mid p:\alpha_\tau\in\mathfrak{p}\}\ \le\ \tfrac{2}{s}\!\!\sum_{\tau\ \text{n.f.}}\!\! v_p\!\bigl(N(\alpha_\tau)\bigr),
\]
using \(\#\{\mathfrak{p}\mid p:\alpha_\tau\in\mathfrak{p}\}\le\sum_{\mathfrak{p}\mid p}v_\mathfrak{p}(\alpha_\tau)=v_p(N(\alpha_\tau))\).

**Theorem (unconditional first moment) [THEOREM].** Fix \(s=2^v\), \(\varepsilon>0\), and \(X\ge s^{12/5+\varepsilon}\). Then
\[
\frac{1}{\#\{p\equiv1(s):X<p\le 2X\}}\sum_{\substack{p\equiv1(s)\\X<p\le2X}}T_{\mathrm{acc}}(\mu_s,p)\ \le\ (\log 2+o(1))\,\frac{s^5}{X}\ =\ O\!\Bigl(\frac{s^5}{p}\Bigr).
\]

*Proof.* Every non-forced \(\alpha_\tau\) is a nonzero cyclotomic integer with \(|N(\alpha_\tau)|\le 4^{\varphi(s)}=2^{s}\) (each of \(\varphi(s)=s/2\) archimedean conjugates has modulus \(\le 4\)). For \(p>X\), \(\sum_{X<p\le2X}v_p(N(\alpha_\tau))\le \log N(\alpha_\tau)/\log X\le s\log2/\log X\). Summing the displayed bound over the \(\le s^4\) non-forced tuples,
\[
\sum_{\substack{p\equiv1(s)\\X<p\le2X}}T_{\mathrm{acc}}\ \le\ \tfrac{2}{s}\cdot s^4\cdot\tfrac{s\log2}{\log X}=\tfrac{2\log2\,s^4}{\log X}.
\]
By Thorner–Zaman (PNT in APs; [2108.10878](https://arxiv.org/abs/2108.10878), *Math. Z.* 2023, Thm 1.1: asymptotic once \(h/\varphi(q)\ge x^{7/12+\varepsilon}\) absent an exceptional zero, with powerful-modulus improvements for \(q=2^v\) via Cor. 3.1 — the edge \(s^{12/5}\) is exactly the inversion of \(\theta=7/12\); *not* the ANT 2019 Chebotarev paper, which is cited separately in §A.5.1), \(\#\{p\equiv1(s):X<p\le2X\}\sim \tfrac{2X}{s\log X}\); dividing yields the claim. ∎

**Corollary (funnel, on average) [DERIV].** With \(s=\Theta(\log q)\) and \(q\ge2^{192}\), \(O(s^5/p)=o(1)\) per prime: the accidental/gas relations cannot reach the \(2^{-128}\) budget. Only the deterministic condensate \(3s^2-3s\) can — exactly the split §5 requires.

### A.5 Dyadic-window equidistribution conjecture [CONJ, ensemble-anchored]

**The gap.** The ensemble (§A.2) shows the truth is \(s^4/p\) (\(m=4\)) and \(s^6/p\) (\(m=6\)), a factor \(s\) below Theorems A.4–A.7; the numerical crude/observed ratio grows linearly in \(s\) (54.8, 62.4, 168.8 at \(s=64,128,256\)), confirming the loss equals the log-spreading factor. The slack is entirely in "\(\log p\ge\log X\)": the crude bound permits a single norm \(|N(\alpha_\tau)|\le m^{s/2}\) to place all \(\sim (s\log m)/(2\log X)\) of its large prime factors inside one dyadic window. Empirically the prime divisors of the family \(\{N(\alpha_\tau)\}\) spread over the full log-range \([0,\tfrac{s}{2}\log m]\), so only a \(\approx 1/s\) fraction fall in any dyadic window.

**Setup.** Fix even \(m\ge 4\) and \(s=2^v\ge 4\). Let \(\zeta\) be a primitive \(s\)-th root of unity and, for \(\tau=(i_1,\ldots,i_m)\in(\mathbb{Z}/s\mathbb{Z})^m\),
\[
\alpha_\tau\;:=\;\sum_{k=1}^m\zeta^{i_k}\in\mathbb{Z}[\zeta_s],\qquad
N(\alpha_\tau)\;:=\;N_{\mathbb{Q}(\zeta_s)/\mathbb{Q}}(\alpha_\tau)\in\mathbb{Z}.
\]
Write \(\mathcal{T}_{\mathrm{nf}}=\{\tau:\alpha_\tau\neq 0\}\) for the non-forced (non-Lam–Leung) tuples, so \(|\mathcal{T}_{\mathrm{nf}}|\le s^m\) and every \(N(\alpha_\tau)\) for \(\tau\in\mathcal{T}_{\mathrm{nf}}\) is a nonzero integer with \(|N(\alpha_\tau)|\le m^{s/2}\). For an interval \(I\subset\mathbb{R}\) set
\[
\Omega_I^{(s)}(n)\;:=\;\sum_{\substack{p\in I\\p\equiv 1\pmod s}}v_p(n).
\]

**Conjecture A.5 (dyadic equidistribution of prime divisors of cyclotomic norms).**
Fix even \(m\ge 4\), \(s=2^v\ge 4\), \(\varepsilon>0\), and \(X\ge s^{12/5+\varepsilon}\). Then
\[
\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}\Omega_{(X,2X]}^{(s)}\!\bigl(N(\alpha_\tau)\bigr)
\;=\;
(1+o(1))\,\frac{s}{2}\sum_{\substack{p\equiv1(s)\\X<p\le2X}}\frac{s^m}{p}.
\]
By Mertens in the progression \(p\equiv1\pmod s\) (under Thorner–Zaman), the right-hand side is \(\sim(\log 2)\,s^m/\log X\). Equivalently: the \(\Omega\)-mass of the family \(\{N(\alpha_\tau)\}_{\tau\in\mathcal{T}_{\mathrm{nf}}}\) among primes \(p\equiv 1\pmod s\) is equidistributed across the \(\asymp s\) dyadic windows in \([2,m^{s/2}]\), with main-term constant fixed by matching \(\sum_p T_{\mathrm{acc}}^{(m)}\sim\sum_p s^m/p\). [CONJ, ensemble-anchored: §A.2 gives \(\mathrm{obs}/\sum(s^m/p)\in[0.53,1.32]\) at \(m=4\) and \(\in[0.83,0.98]\) at \(m=6\).]

*Remark.* The matching unconditional upper bound (used in Theorems A.4–A.7) is \(\sum_\tau\Omega_{(X,2X]}^{(s)}(N(\alpha_\tau))\le s^m\cdot\tfrac{s\log m}{2\log X}\); Conjecture A.5 saves exactly the factor \(\asymp s\). An upper bound of size \(O\bigl(s\sum_p s^m/p\bigr)\) (equivalently \(O(s^m/\log X)\)) already upgrades the theorems to the sharp \(O(s^m/p)\).

**Corollary (sharp first moment) [CONJ].** Assume Conjecture A.5, and that the incidence inequality of §§A.4–A.7 is sharp on average (i.e. \(\sum_p T_{\mathrm{acc}}^{(m)}=(\tfrac{2}{s}+o(1))\sum_\tau\Omega_{(X,2X]}^{(s)}(N(\alpha_\tau))\), as holds when almost all contributing primes are unramified and squarefree for \(\alpha_\tau\)). Then, under the same hypotheses on \(s,X\),
\[
\sum_{\substack{p\equiv1(s)\\X<p\le2X}}T_{\mathrm{acc}}^{(m)}(\mu_s,p)
\;=\;
(1+o(1))\sum_{\substack{p\equiv1(s)\\X<p\le2X}}\frac{s^m}{p},
\]
equivalently \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=(1+o(1))s^m/p\). In particular \(\mathbb{E}_p[T_{\mathrm{acc}}]=(1+o(1))s^4/p\) and \(\mathbb{E}_p[V_4]=(1+o(1))s^3/(24p)\). This is the deterministic analogue of BCMN's first-moment step \(\mathbb{E}[N(t)]\to t\), and is the sole missing input for the sharp average law.

#### A.5.1 Attack sketch and literature calibration (corrected; not a proof)

**Finite-integer formulation (honest shape of A.5).** For each fixed \(s=2^v\), the family \(\{N(\alpha_\tau):\tau\in\mathcal{T}_{\mathrm{nf}}\}\) is a **finite multiset of ordinary integers** (at most \(s^m\) many, each of height \(\le m^{s/2}\)) living in the **single** cyclotomic field \(\mathbb{Q}(\zeta_s)\). Conjecture A.5 is equidistribution of the \(\Omega\)-mass of that fixed multiset among primes \(p\equiv1\pmod s\) across the \(\asymp s\) dyadic windows in \([2,m^{s/2}]\). It is **not** a statement about a tower of number fields with \(\mathrm{disc}\to\infty\).

**Pierce mismatch [FACT-L].** Pierce–Turnage-Butterbaugh–Wood (*Inventiones*; arXiv 1709.09637) prove effective Chebotarev for *almost all* fields in families with **varying** discriminant, fixed degree, and controlled Galois group. That hypothesis does **not** match A.5: here the field is fixed and only a finite list of integers varies. Earlier drafts wrongly ranked Pierce as the preferred route because A.5 is \(\ell^1\) in \(\tau\); the \(\ell^1\) average is over tuples/norms, not over fields. Pierce remains thematically adjacent but is **not** an on-diagonal tool for A.5.

What would suffice, where standard tools stop:

0. **Preferred intermediate: large sieve / Turán–Kubilius on the finite sequence \(\{N(\alpha_\tau)\}\).** After discarding \(v_p\ge 2\) (negligible), A.5 is a count of pairs \((\tau,p)\) with \(p\parallel N(\alpha_\tau)\) and \(p\equiv1\pmod s\). Kowalski’s large-sieve / “sieve for Frobenius” framework, Turán–Kubilius for additive functions on sparse sets, and Bombieri–Vinogradov-type theorems for *sparse moduli* (Baier–Zhao; multivariate / norm-form moduli, e.g. arXiv 2110.13257) are the classical tools for spreading prime factors of a fixed finite (or slowly growing) integer sequence. Obstruction: sparsity + Galois dependence (many associate / orbit-duplicate norms). A bilinear upper bound \(\sum_\tau\sum_p\mathbf{1}_{p\mid N(\alpha_\tau)}=O(s^m/\log X)\) already upgrades Theorems A.4–A.7 to the sharp \(O(s^m/p)\) without the full main-term constant of A.5 — **this is the highest-leverage near-term theorem**.

1. **Pointwise effective Chebotarev — quantitatively out of range.** For fixed \(\tau\), \(p\mid N(\alpha_\tau)\) with \(p\equiv1\pmod s\) is a Chebotarev condition in an extension of degree \(O(s)\) and \(\log|\mathrm{disc}|\asymp s\log m\). Thorner–Zaman (*Algebra Number Theory* 2019) improve Lagarias–Odlyzko uniformly, but still require \(x\) larger than a power of the discriminant (roughly \(\exp(\Omega(s))\) here). At the gas-theorem threshold \(X\ge s^{12/5+\varepsilon}\) this is far too large. GRH + union bound over \(s^m\) fields still swamps \(\#\{p\equiv1(s)\text{ in }[X,2X]\}\) unless \(m\) is tiny. **Conclusion:** do not attempt A.5 one \(\tau\) at a time.

2. **Norm forms / \(\Phi_n(a)\) prime factors — nearby but not on-diagonal.** Results on greatest prime factors of \(n^2+1\), incomplete norm forms, and \(\Phi_n(a)\) control either fixed degree and large height, or slowly growing degree. Our diagonal — degree \(\varphi(s)=s/2\) and height \(m^{O(1)}\) with \(s=\Theta(\log X)\) at crypto scales — is not covered off the shelf.

3. **What the 2024–2026 additive-combinatorics wave does *not* give.** Recent work on additive decompositions of multiplicative subgroups, shifted subgroups, and energy distribution in \(\mathbb{F}_p\) (Sárközy-type; arXiv 2602.01781, etc.) and on degrees of fields generated by short cyclotomic integers (arXiv 2508.16732) is thematically adjacent but does **not** prove dyadic equidistribution of \(N(\alpha_\tau)\) among \(p\equiv1\pmod s\). No ePrint in the prize lane (ABF/KKH/BCHKS/MCA) addresses A.5. **No paper currently proves A.5.**

4. **What is not needed.** Pointwise equidistribution for every \(\tau\); full Poisson (higher factorial moments). Squarefree sieving and \(p\le s^{O(1)}\) are routine. The ensemble (§A.2) already calibrates the main-term constant.

**Empirical probe [FACT-C, `verify_A5_norms.py`].** Factor every non-forced weight-4 norm; histogram \(\Omega\)-mass on \(p\equiv1\pmod s\) by dyadic bucket. Compare fractions to the Mertens shape \(\propto\sum_{p\equiv1(s),\,p\in I}1/p\) on occupied windows (not flat-in-\(\log\)).

| \(s\) | non-forced | \(\Omega\)-mass | occupied windows (obs; obs/Mertens) | notes |
|---:|---:|---:|---|---|
| 8 | 3928 | 512 | \([16,32)\colon0.75\) (\(1.06\times\)); \([32,64)\colon0.25\) (\(0.85\times\)) | close to Mertens; \(<0.01\)s |
| 16 | 64816 | 36352 | \([16,32)\colon0.73\) (\(1.30\times\)); \([64,128)\colon0.17\) (\(0.92\times\)); \([128,256)\colon0.014\) (\(0.16\times\)); \([256,512)\colon0.085\) (\(0.53\times\)) | no \(p\equiv1(16)\) in \([32,64)\); excess at \(p=17\); \(0.09\)s |
| 32 | 1045600 | 753664 | \([64,128)\colon0.18\) (\(1.22\times\)); \([128,256)\colon0.076\) (\(1.03\times\)); \([256,512)\colon0.19\) (\(1.47\times\)); \([512,1024)\colon0.18\) (\(1.76\times\)); \([1024,2048)\colon0.090\) (\(1.16\times\)); \([2048,4096)\colon0.12\) (\(1.63\times\)); \([4096,8192)\colon0.065\) (\(0.97\times\)); then underweight through \(2^{18}\); sparse tail \([2^{24},2^{25})\colon0.0027\) (\(0.07\times\)) | 13 occupied windows; max obs/Mertens \(1.76\times\); small-\(p\) overweight persists; \(\approx 52\)s |

Mass is **not** collapsed into a single window of width \(\log|N|\sim s\) (crude bound defeated). Spreading improves with \(s\), but the histogram is not flat-Mertens: small primes carry excess \(\Omega\)-mass (obs/Mertens up to \(1.3\times\) at \(s=16\), \(1.76\times\) at \(s=32\)). Treat as weak positive evidence for spreading; further empirics are lower leverage than proving the §A.5.2 large-sieve upper bound.

#### A.5.2 Weaker target: large-sieve upper bound [OPEN; rigorous sketch + partial results]

**Goal.** Prove
\[
\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}\Omega_{(X,2X]}^{(s)}\!\bigl(N(\alpha_\tau)\bigr)
\;=\;
O\!\Bigl(\frac{s^m}{\log X}\Bigr)
\]
uniformly for \(s=2^v\), even \(m\ge4\), \(X\ge s^{12/5+\varepsilon}\). Combined with the incidence identity this upgrades Theorems A.4–A.7 from \(O(s^{m+1}/p)\) to the sharp \(O(s^m/p)\) (losing only the main-term constant of Conjecture A.5).

##### Quantities [DERIV]

Fix even \(m\ge4\), \(s=2^v\), and a dyadic window \((X,2X]\) with \(X\ge s^{12/5+\varepsilon}\). Write \(\mathcal{P}_X:=\{p\in(X,2X]:p\equiv1\pmod s\}\) and
\[
\begin{aligned}
S_\Omega&:=\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}\Omega_{(X,2X]}^{(s)}\!\bigl(N(\alpha_\tau)\bigr)
=\sum_{p\in\mathcal{P}_X}\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}v_p\!\bigl(N(\alpha_\tau)\bigr),\\
S_1&:=\sum_{p\in\mathcal{P}_X}\rho(p),\qquad
\rho(p):=\#\{\tau\in\mathcal{T}_{\mathrm{nf}}:p\mid N(\alpha_\tau)\}.
\end{aligned}
\]
Always \(S_1\le S_\Omega\). The crude bound of Theorems A.4–A.7 is \(S_\Omega\le s^m\cdot\tfrac{s\log m}{2\log X}=O(s^{m+1}/\log X)\). Target: \(S_\Omega=O(s^m/\log X)\).

**Lemma (incidence comparison) [DERIV].** For each \(p\in\mathcal{P}_X\), writing \(\#\{\mathfrak{p}\mid p:\alpha_\tau\in\mathfrak{p}\}\) for the count of degree-one primes above \(p\),
\[
\tfrac{s}{2}\,T_{\mathrm{acc}}^{(m)}(\mu_s,p)
=\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}\#\{\mathfrak{p}\mid p:\alpha_\tau\in\mathfrak{p}\}.
\]
Hence \(\tfrac{2}{s}\rho(p)\le T_{\mathrm{acc}}^{(m)}(p)\le\rho(p)\) whenever every contributing zero is simple at every \(\mathfrak{p}\mid p\) (so \(\#\{\mathfrak{p}:\alpha_\tau\in\mathfrak{p}\}\in\{0,1\}\) for \(\tau\in\mathcal{T}_{\mathrm{nf}}\)); in general
\[
T_{\mathrm{acc}}^{(m)}(p)\le\tfrac{2}{s}\sum_{\tau\in\mathcal{T}_{\mathrm{nf}}}v_p\!\bigl(N(\alpha_\tau)\bigr),
\]
and summing over \(\mathcal{P}_X\) yields \(\sum_{p\in\mathcal{P}_X}T_{\mathrm{acc}}^{(m)}\le\tfrac{2}{s}\,S_\Omega\). Thus \(S_\Omega=O(s^m/\log X)\) upgrades the theorems to \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^m/p)\). Conversely, under average simplicity of zeros one has \(S_\Omega\asymp\sum_p T_{\mathrm{acc}}^{(m)}\) up to the factor \(s/2\), so A.5.2 is essentially equivalent to the sharp \(O()\) first moment (not merely a convenient reformulation).

**Lemma (orbit / associate removal) [DERIV].** The map \(\tau\mapsto|N(\alpha_\tau)|\) is invariant under the action of
\[
\Gamma:=(\mathbb{Z}/s\mathbb{Z})\rtimes(\mathbb{Z}/s\mathbb{Z})^\times
\]
by translations \(\tau\mapsto\tau+(a,\ldots,a)\) and Galois scalings \(\tau\mapsto u\tau\) (\(|\Gamma|=s\cdot\varphi(s)=s^2/2\)). Let \(\mathcal{R}\) be a set of orbit representatives in \(\mathcal{T}_{\mathrm{nf}}\). Then \(|\mathcal{R}|\ge|\mathcal{T}_{\mathrm{nf}}|/|\Gamma|\) on free orbits and
\[
S_\Omega=\sum_{\rho\in\mathcal{R}}|\Gamma\cdot\rho|\,\Omega_{(X,2X]}^{(s)}\!\bigl(N(\alpha_\rho)\bigr)\le\tfrac{s^2}{2}\sum_{\rho\in\mathcal{R}}\Omega_{(X,2X]}^{(s)}\!\bigl(N(\alpha_\rho)\bigr).
\]
Orbit collapse removes multiplicity but does **not** by itself save the log-spreading factor \(s\): applying the crude bound on \(\mathcal{R}\) recovers the same \(O(s^{m+1}/\log X)\).

**Lemma (squarefree reduction; honest range) [DERIV].** For each \(\tau\), \(\sum_{p\in\mathcal{P}_X}(v_p(N(\alpha_\tau))-1)_+\le\log|N(\alpha_\tau)|/\log X\). Summing over \(\tau\) therefore bounds the excess \(S_\Omega-S_1\) by the same crude \(O(s^{m+1}/\log X)\) as Theorems A.4–A.7 — **not** negligible relative to the target \(O(s^m/\log X)\). In the much larger range \(X\ge m^{s/4}\) one has \(p^2\nmid N(\alpha_\tau)\) automatically for all \(p>X\), hence \(S_\Omega=S_1\); that range is far beyond Thorner–Zaman. Conclusion: either bound \(S_\Omega\) directly, or prove \(S_1=O(s^m/\log X)\) *and* a matching excess bound of the same strength.

**Lemma (negative: maximal \(\Omega^{(s)}\) does not help) [DERIV].** For \(n\le Y:=m^{s/2}\), the maximal order of \(\Omega^{(s)}(n)=\sum_{p\equiv1(s)}v_p(n)\) is \(\asymp(\log Y)/\log(s\log Y)\asymp s/\log s\), obtained by taking the product of the smallest primes \(\equiv1\pmod s\) (AP prime theorem: \(\sum_{p\le z,\,p\equiv1(s)}\log p\sim z/\varphi(s)\)). At the theorem threshold \(\log X\asymp\log s\) one has \(\log Y/\log X\asymp s/\log s\) as well, so replacing \(\log|N|/\log X\) by \(\omega^{(s)}(N)\) does **not** improve the exponent in Theorems A.4–A.7.

##### Detection [DERIV]

For \(p\in\mathcal{P}_X\), \(p\) splits completely in \(\mathbb{Q}(\zeta_s)\) and \(\mathbb{Z}[\zeta_s]/(p)\cong\prod_{\mathfrak{p}\mid p}\mathbb{F}_p\). Fix a primitive \(s\)-th root \(\omega\in\mathbb{F}_p\). Then
\[
p\mid N(\alpha_\tau)\iff\exists\,u\in(\mathbb{Z}/s\mathbb{Z})^\times:\ \sum_{k=1}^m\omega^{u i_k}=0.
\]
Detecting a single vanishing by additive characters,
\[
\mathbf{1}_{\sum_k x_k=0}=\frac1p\sum_{a\in\mathbb{F}_p}e_p\!\Bigl(a\sum_k x_k\Bigr),
\]
and summing over embeddings / Galois scalings recovers the standard Fourier formula
\[
R_m(\mu_s,p)=\frac1p\sum_{a\in\mathbb{F}_p}\Bigl|\sum_{j=0}^{s-1}e_p(a\omega^j)\Bigr|^m=\frac{s^m}p+\frac1p\sum_{a\neq0}|S_p(a)|^m.
\]
The gas \(T_{\mathrm{acc}}^{(m)}\) is *not* the \(a=0\) term (that is \(s^m/p\)); the Lam–Leung condensate is carried by the nontrivial sums \(S_p(a)\). Equivalently, A.5.2 asks for control of \(\sum_{p\in\mathcal{P}_X}T_{\mathrm{acc}}^{(m)}(p)\) after the condensate has been subtracted from \(R_m\). Detecting \(p\mid N(\alpha_\tau)\) as a rational integer via \(p^{-1}\sum_k e_p(k N(\alpha_\tau))\) misses the splitting multiplicity \(\varphi(s)=s/2\) and is the wrong expansion for the main term.

##### Where Cauchy–Schwarz / BMS enter [DERIV, not a theorem]

**Second-moment identity.** \(\sum_{p\in\mathcal{P}_X}\rho(p)^2=\sum_{\tau,\tau'\in\mathcal{T}_{\mathrm{nf}}}\Omega_{(X,2X]}^{(s)}\bigl(\gcd(N(\alpha_\tau),N(\alpha_{\tau'}))\bigr)\). Cauchy–Schwarz gives
\[
S_1^2\le\#\mathcal{P}_X\cdot\sum_{p\in\mathcal{P}_X}\rho(p)^2.
\]
Under Thorner–Zaman, \(\#\mathcal{P}_X\sim 2X/(s\log X)\). From \(T_{\mathrm{acc}}\le\rho\le\tfrac{s}{2}T_{\mathrm{acc}}\) (union bound over the \(\varphi(s)\) embeddings) and the sharp size \(T_{\mathrm{acc}}\asymp s^m/p\), one has \(\rho(p)\asymp s^{m+1}/(2p)\), hence
\[
\sum_{p\in\mathcal{P}_X}\rho(p)^2\asymp\frac{s^{2m+1}}{X\log X},
\]
and CS recovers \(S_1\asymp s^m/\log X\). Off-diagonal pairs \((\tau,\tau')\) not in the same \(\Gamma\)-orbit contribute through large common prime factors of two distinct norm values — the arithmetic content of Lemma A.5.2\* below.

**Proposition (CS bridge) [DERIV].** Assume \(S_\Omega=S_1+O(s^{m+\theta/2}/\log X)\) (e.g. squarefree in range \(X\ge m^{s/4}\), or a matching excess bound). If
\[
\sum_{p\in\mathcal{P}_X}\rho(p)^2\ll\frac{s^{2m+1+\theta}}{X\log X}
\]
for some fixed \(\theta<2\), then \(S_1\ll s^{m+\theta/2}/\log X\) and therefore
\[
\mathbb{E}_{p\in\mathcal{P}_X}\bigl[T_{\mathrm{acc}}^{(m)}\bigr]=O\!\Bigl(\frac{s^{m+\theta/2}}{X}\Bigr).
\]
In particular \(\theta=0\) yields the sharp \(O(s^m/p)\) (losing only A.5’s main-term constant).

**Proposition (MRSS bilinear packaging) [THEOREM].** For \(m=4\), \(X\ge s^{12/5+\varepsilon}\), MRSS gives \(\rho(p)\le\tfrac{s}{2}E^+(\mu_s)\ll s^{69/20}L^{1/5}\) (\(L=\log s\)) on \(\mathcal{P}_X\), while \(S_1\le S_\Omega=O(s^5/\log X)\) by Theorems A.4–A.7. Hence
\[
\sum_{p\in\mathcal{P}_X}\rho(p)^2
\;\le\;
\max\rho\cdot S_1
\;\ll\;
\frac{s^{169/20}L^{1/5}}{\log X}
\;=\;
\frac{s^{8.45}L^{1/5}}{\log X}.
\]
At the TZ edge \(X=s^{12/5}\) this equals \(s^{10.85}L^{1/5}/(X\log X)\), i.e. Lemma A.5.2\* shape with effective \(\theta=1.85<2\). The CS bridge then yields
\[
\mathbb{E}_p[T_{\mathrm{acc}}]\ll\frac{s^{4.925}L^{O(1)}}{X},
\]
a power saving \(s^{0.075}\) over crude Theorem A.4. **However**, Theorem A.5.2− already gives \(\mathbb{E}_p[T_{\mathrm{acc}}]\ll s^{49/20}L^{1/5}=s^{2.45}L^{1/5}\) at the same edge (since \(s^5/X=s^{2.6}\)), which is stronger than \(s^{4.925}/X=s^{2.525}\). Conclusion: MRSS+CS unlocks formal \(\theta=1.85<2\) against the crude first moment, but **does not improve** the hybrid Theorem A.5.2−. Earlier drafts that packaged \(\sum\rho^2=O(s^9/\log X)\) were wrong: the MRSS term \(s^{8.45}L^{1/5}/\log X\) is strictly smaller than \(s^9/\log X\).

**Baker–Munsch–Shparlinski (roles-reversed; no special case).** BMS (*Mathematika* 2022; arXiv:2103.12659) bound large-sieve constants for *sparse moduli* by the additive energy of the modulus sequence. The set \(\mathcal{P}_X\subset\{p\equiv1(s)\}\) does have small additive energy (primes in a short interval / AP), so BMS applies on that side — but it sieves a coefficient sequence \((a_n)_{n\le N}\) against moduli in \(\mathcal{P}_X\), i.e. an interval (or dense set) of integers. Our object is the dual sparse list \(\{N(\alpha_\tau)\}\) of size \(\le s^m\). **No theorem in BMS (nor Baier–Zhao / Halupczok–Munsch) specializes to Lemma A.5.2\*:** low \(E^+(\mathcal{P}_X)\) is necessary for their shape of inequality but does not bound \(\sum_p\rho(p)^2\) for a fixed cyclotomic-norm multiset. The dual Fourier picture lands back on \(\sum_p p^{-1}\sum_{a\neq0}|S_p(a)|^m\).

**Baier–Zhao / Halupczok–Munsch.** Sparse-moduli BV / incomplete-norm-form large sieves control primes in APs to polynomial moduli — roles reversed vs. A.5.2.

##### What is unconditional vs what needs a new lemma

| Claim | Status |
|---|---|
| Incidence comparison \(T_{\mathrm{acc}}\leftrightarrow S_\Omega\); orbit lemma; squarefree honesty; max-\(\Omega^{(s)}\) negative; CS bridge | **Proved** [DERIV] above |
| Crude \(S_\Omega=O(s^{m+1}/\log X)\) | **Proved** [THEOREM A.4–A.7] |
| Hybrid \(m=4\): \(\mathbb{E}_p[T_{\mathrm{acc}}]\ll\min(s^5/X,\,s^{49/20}L^{1/5})\) via MRSS | **Proved** [THEOREM A.5.2−] — best current average at TZ |
| MRSS+CS: \(\sum\rho^2\ll s^{169/20}L^{1/5}/\log X\) (eff. \(\theta=1.85\)); \(\mathbb{E}[T_{\mathrm{acc}}]\ll s^{4.925}L^{O(1)}/X\) | **Proved** [THEOREM] — beats A.4 slightly; **dominated by A.5.2−** at TZ |
| Lemma A.5.2\* with \(\theta=0\) (sharp) | **[OPEN]** |
| Pair-vanishing tail mass at \(\kappa=9/20\) (Thm A.5.3.6); Conjecture A.5.3\* below \(9/20\) | **Proved + CONJ** [§A.5.3] |
| \(S_\Omega=O(s^m/\log X)\) | **Open** — sharp A.5.2 |

**Theorem A.5.2− (hybrid first moment, \(m=4\)) [THEOREM].** Fix \(s=2^v\), \(\varepsilon>0\), and \(X\ge s^{12/5+\varepsilon}\). Then \(s\le\sqrt{X}\) (in fact \(s=o(\sqrt{X})\)), so Murphy–Rudnev–Shkredov–Shteinikov (arXiv:1712.00410, Thm 3 / Cor. 12; journal numbering *J. Théor. Nombres Bordeaux* **31** (2019) 573–602, Thm 1.4 / Cor. 6.1) gives
\[
E^+(\mu_s,p)\ll s^{49/20}\log^{1/5}s\qquad(s\le\sqrt{p}),
\]
hence \(T_{\mathrm{acc}}(\mu_s,p)\le E^+(\mu_s,p)\ll s^{49/20}L^{1/5}\) with \(L=\log s\). (The older Konyagin / Heath–Brown–Konyagin bound \(E^+\ll s^{5/2}\) for \(s\le p^{2/3}\) is weaker in this range.) Averaging over \(\mathcal{P}_X\) and combining with Theorem A.4,
\[
\mathbb{E}_{p\in\mathcal{P}_X}\bigl[T_{\mathrm{acc}}(\mu_s,p)\bigr]
\ll\min\Bigl(\frac{s^5}{X},\,s^{49/20}\log^{1/5}s\Bigr).
\]
The two bounds cross at \(X\asymp s^{51/20}/L^{1/5}\). At the Thorner–Zaman edge \(X=s^{12/5}=s^{48/20}\) this is \(O(s^{49/20}L^{1/5})\) vs crude \(O(s^{13/5})=O(s^{52/20})\), a factor \(s^{3/20}/L^{1/5}\) — strictly better than the previous Konyagin hybrid’s \(s^{1/10}\), but still far from the sharp \(O(s^4/X)=O(s^{8/5})\). For \(X\ge s^{51/20}\) the divisor bound of §A.4 dominates. No analogous hybrid closes the factor-\(s\) gap uniformly in \(X\).

**Lemma A.5.2\* (bilinear divisor energy; missing) [OPEN].** Fix even \(m\ge 4\), \(s=2^v\ge 4\), \(\varepsilon>0\), and \(X\ge s^{12/5+\varepsilon}\). With \(\mathcal{P}_X\) and \(\rho(p)\) as above, there exists a fixed \(\theta<2\) such that
\[
\boxed{\sum_{p\in\mathcal{P}_X}\rho(p)^2\ll\frac{s^{2m+1+\theta}}{X\log X}.}
\]
*Target strength:* \(\theta=0\) matches the conjectural size and, by the CS bridge, yields A.5.2 (\(S_1=O(s^m/\log X)\), hence \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^m/p)\)). *Any* \(\theta<2\) already improves Theorems A.4–A.7 to \(O(s^{m+\theta/2}/p)\). *Hypotheses:* only \(s=2^v\), \(p\equiv1\pmod s\) in a TZ-admissible dyadic window; no GRH. *Equivalent forms:* the same bound for \(\sum_p T_{\mathrm{acc}}^{(m)}(p)^2\) (since \(T_{\mathrm{acc}}\asymp_{s}\rho\)); or a matching off-diagonal estimate \(\sum_{\tau\not\sim_\Gamma\tau'}\Omega_{(X,2X]}^{(s)}(\gcd(N(\alpha_\tau),N(\alpha_{\tau'})))\ll s^{2m+1+\theta}/(X\log X)\).

*Literature check.* BMS / Baier–Zhao / Halupczok–Munsch do **not** imply the display for \(\rho\) built from \(\{N(\alpha_\tau)\}\), even though \(E^+(\mathcal{P}_X)\) is small. Pointwise Chebotarev and classical Turán–Kubilius likewise fail at \(X=s^{O(1)}\) (cf. §A.5.1). No special case is currently citable.

**Tiny \(\rho\)-sanity check [FACT-C].** Ordered non-forced weight-4 tuples, \(\rho(p)=\#\{\tau:p\mid N(\alpha_\tau)\}\) over \(p\equiv1\pmod s\): \(s=8\) gives \(\sum\rho=512\), \(\sum\rho^2=163840\) on \(\{17,41\}\); \(s=16\) gives \(\sum\rho=31744\), \(\sum\rho^2=5.09\times10^8\) on 6 primes (max at \(p=17\)). Mass sits on few small primes — consistent with the §A.5.1 small-\(p\) overweight, not a probe of the large-\(X\) lemma. Stop further empirics.

##### Obstruction (one sentence)

The missing input is Lemma A.5.2\* — a bilinear upper bound on \(\sum_{p\in\mathcal{P}_X}\rho(p)^2\) for the fixed finite multiset \(\{N(\alpha_\tau)\}\) among primes \(p\equiv1\pmod s\) — and no off-the-shelf large sieve, Turán–Kubilius, BMS special case, or pointwise Chebotarev theorem provides it at \(X=s^{O(1)}\).

**Research next step.** Prove Lemma A.5.2\* for any \(\theta<2\) (even \(m=4\) only). Empirics through \(s=32\) already show spreading with persistent small-\(p\) overweight — stop further probes. Do **not** invest in Pierce’s varying-field hypotheses.

**2026-07-17 web calibration [FACT-L].** No on-diagonal theorem for A.5 / A.5.2. Highest-leverage adjacent tools: Baker–Munsch–Shparlinski ([2103.12659](https://arxiv.org/abs/2103.12659)) energy-controlled sparse large sieve (best *shape*, wrong side of the duality — does **not** give Lemma A.5.2\* for \(p\equiv1(s)\)); Baier–Zhao ([math/0602116](https://arxiv.org/abs/math/0602116)) and Halupczok–Munsch ([2110.13257](https://arxiv.org/abs/2110.13257)) — roles-reversed sparse-*moduli* sieves; Murphy–Rudnev–Shkredov–Shteinikov ([1712.00410](https://arxiv.org/abs/1712.00410)) \(E^+(\mu_s)\ll s^{49/20}\log^{1/5}s\) for \(s\le\sqrt{p}\) — upgrades Theorem A.5.2− to a \(s^{3/20}\) TZ-edge saving. Kowalski’s elliptic sieve and Stewart’s \(\Phi_n(\alpha,\beta)\) results do not transfer to a fixed finite multiset in \(\mathbb{Q}(\zeta_s)\). Classical TK needs dense \(n\le x\).

**2026-07-17 second-pass verification (load-bearing citations + \(\kappa\)-inputs) [FACT-L].** (i) *MRSS verified*: arXiv Thm 3 / Cor. 12 = *J. Théor. Nombres Bordeaux* **31** (2019) 573–602, Thm 1.4 / Cor. 6.1; hypothesis exactly \(|\Gamma|\le\sqrt p\) (Heath-Brown–Konyagin \(E^+\ll|\Gamma|^{5/2}\) covers up to \(p^{2/3}\) but is weaker here); **no published \(49/20-\delta\)** for \(|\Gamma|\le\sqrt p\) found through 2026. (ii) *TZ edge verified*: \(12/5=(7/12)^{-1}\) from [2108.10878](https://arxiv.org/abs/2108.10878) Thm 1.1; under GRH the edge drops to \(s^{2+\varepsilon}\), where MRSS still dominates \(s^5/X\) — GRH alone does **not** beat \(\kappa=9/20\). (iii) *Averaged subgroup energy over \(p\equiv1(s)\)* (fixed \(s\), varying prime field): **[NOT FOUND]** — the missing-average claim of this section is confirmed accurate; nearest neighbours all average over the wrong variable (shifts \(b\), fixed-\(p\) APs, sparse moduli). (iv) *Popular-prime / level-set power savings* beyond first-moment Chebyshev for a fixed multiset of \(s^{O(1)}\) integers of height \(2^{O(s)}\): **[NOT FOUND]**. (v) *gcd landscape*: Bugeaud–Corvaja–Zannier (*Math. Z.* **243** (2003) 79–84, \(\log\gcd(a^n-1,b^n-1)<\varepsilon n\)) and Silverman (*Monatsh. Math.* **145** (2005) 333–350, Vojta \(\Rightarrow\) gcd bounds) are the right family for a per-pair \(o(s)\) bar but are **not uniform** over sparse families with exponents growing with the order — conditional north star only. **Char-\(p\) function-field warning**: Ailon–Rudnick (*Acta Arith.* **113** (2004) 31–38) bounds \(\deg\gcd(a^n-1,b^n-1)\le C(a,b)\) over \(\mathbb{C}[T]\), but Silverman (*New York J. Math.* **10** (2004) 37–44) proves \(\deg\gcd\ge cn\) infinitely often over \(\mathbb{F}_q[T]\) — so an \(\mathbb{F}_q(t)\) toy model of Conjecture A.5.3\* is **not** a freebie and may even fail; only the \(\mathbb{C}(t)\) analogue is safe. (vi) *Sparse roots in subgroups*: CFKLLS (*Israel J. Math.* **120** (2000), Lemma 7) / Kelley ([1602.00208](https://arxiv.org/abs/1602.00208)) give \(R(f)\ll q^{1-1/(t-1)}D^{1/(t-1)}\) with \(D\) built from \(\gcd(a_i-a_j,q-1)\) — degenerates to trivial when all exponent gaps share large powers of \(2\), so any use on \(\mu_{2^v}\) needs a non-degeneracy split. (vii) *Congruence-lattice second moments*: Strömbergsson–Venkatesh (*Acta Arith.* **118** (2005) 41–78, Thm 2) give the Poisson law over the **full** Hecke orbit; no thin order-\(s\)-direction variant exists. Net effect on §A.5.3: **no citation moves \(\kappa=9/20\)**; the recalibrated conjecture is accurately open.

##### Routes to sharp \(s^4/p\) (literature sweep, 2026-07-17) [FACT-L]

**Verdict.** No paper proves \(\mathbb{E}_p[T_{\mathrm{acc}}]\sim s^4/p\), nor Lemma A.5.2\*. STARK/proximity ePrints (ABF/BCHKS/KKH/MCA/S-two) contain no such average-energy law. The only published *savings* toward the factor-\(s\) gap are pointwise energy bounds (MRSS → Thm A.5.2−, save \(s^{3/20}\) at the TZ edge) — not dyadic \(\Omega\)-equidistribution.

**Ranked by leverage for Lemma A.5.2\* / sharp \(O(s^4/p)\).**

| Rank | Tool / paper | Proves | Why it might apply | Obstruction at our \((s^m,\,m^{s/2},\,X=s^{O(1)})\) |
|---|---|---|---|---|
| 1 | Off-diagonal gcd / pair-vanishing count (Frenkel–Pelikán arXiv:1608.07936; Heath-Brown binary-form gcd tradition; sparse-resultant survey arXiv:2602.13039) | \(\gcd(f(n),g(n))\mid\mathrm{Res}(f,g)\); common primes of form-values controlled by resultants | \(\sum_p\rho(p)^2=\sum_{\tau,\tau'}\Omega(\gcd(N_\tau,N_{\tau'}))\); diagonal \(\Gamma\)-orbits give the conjectural main term; off-diagonal is a *pair* of vanishing \(m\)-sums mod \(p\) | Norms are degree-\(\varphi(s)=s/2\) cyclotomic, not fixed-degree binary forms; univariate \(4\)-nomial Res stays at Hadamard height \(2^{O(s)}\) even after sparse/Newton-polytope bounds (§A.5.3 calibration) — **no** factor-\(X\) or \(o(s)\) log-height win. Must exploit *large-prime* distribution of gcds (Conjecture A.5.3\*), not generic eliminant size |
| 2 | Fourier form of \(\sum_p T_{\mathrm{acc}}(p)^2\) | — (reformulation) | \(\sum_p\rho^2\) expands as averaged double energy of \(\mu_s\); condensate subtraction is explicit | Needs cancellation in \(\sum_{p\equiv1(s)}p^{-2}\sum_{a,b}|S_p(a)|^m|S_p(b)|^m\). Pointwise Weil/\(E^+\) bounds already used; *averaging over \(p\)* of these moments is not in the literature |
| 3 | Glibichuk arXiv:1107.4679; Shkredov–Rudnev–Roche-Newton–Solymosi / MRSS | Average \(E^+(A,bA)\) over *multiplicative shifts* \(b\); pointwise \(E^+(\mu_s)\ll s^{49/20}L^{1/5}\) | Energy technology for subgroups | Wrong averaging variable (\(b\), not \(p\equiv1(s)\)). No paper does \(\mathbb{E}_{p}[E^+(\mu_s)-E^+_{\mathrm{forced}}]\). Already harvested as Thm A.5.2− |
| 4 | BMS / Baier–Zhao / Halupczok–Munsch | Large sieve / BV for *sparse moduli* | Shape matches \(\sum\rho^2\) if roles were reversed | Sieves dense \((a_n)\) against sparse moduli; our sparse object is \(\{N(\alpha_\tau)\}\) |
| 5 | Kowalski large sieve / “sieve for Frobenius”; elliptic divisibility TK | \(\Omega\)-statistics for *sequences* with monodromy | Spreading of prime factors | Needs growing family / random walk / EDS; we have one fixed finite multiset in fixed \(\mathbb{Q}(\zeta_s)\) |
| 6 | Classical Turán–Kubilius / Erdős–Kac for polynomial values (Granville–Soundararajan; multi-variable EK) | \(\omega(f(n))\) normal for dense \(n\le x\) or fixed-degree \(f\) | Dyadic \(\Omega\)-mass heuristics | Requires sieve hypotheses on a dense set. Finite list of size \(s^m\), degree \(\asymp s\), height \(m^{s/2}\): off-shelf TK does not apply |
| 7 | Pierce–TTBW effective Chebotarev for almost-all fields | Almost-all Chebotarev in varying-disc families | Thematic adjacency to prime divisors of norms | Field fixed, only \(\tau\) varies (Pierce mismatch; §A.5.1) |
| 8 | Pointwise Lagarias–Odlyzko / Thorner–Zaman Chebotarev | Effective primes in conjugacy classes | \(p\mid N(\alpha_\tau)\) is Chebotarev in an \(O(s)\)-degree extension | Needs \(x\gg\mathrm{disc}^{O(1)}\asymp\exp(\Omega(s))\); far beyond \(X=s^{O(1)}\). GRH + union over \(s^m\) tuples still swamps \(\#\mathcal{P}_X\) |

**Weaker savings in analogous problems.** Fractional-power savings for largest prime factors of fixed polynomials (e.g. \(P^+(n^2+1)\gg n^{1.3}\)) and almost-all Bateman–Horn after averaging over coefficients (Kravitz–Woo–Xu) show that *extra averaging* unlocks sharp laws — consistent with our ensemble evidence, but not a theorem for the fixed cyclotomic list. No published “save \(\log\log\)” or “save \(s^\varepsilon\)” for dyadic \(\Omega\)-mass of a fixed sparse multiset of size \(s^{O(1)}\) and height \(\exp(\Theta(s))\) was found. The only concrete saving on our problem remains Thm A.5.2− (\(s^{3/20}\) at TZ).

**Conditional routes (honest).**

- **GRH alone (Artin \(L\)-functions for the fields cut out by each \(\alpha_\tau\)):** pointwise dyadic counts become usable at \(X=s^{O(1)}\), but a union bound over \(\le s^m\) tuples re-introduces at least a factor \(s^{O(1)}\) loss unless one has cancellation in \(\sum_\tau\). **Not sufficient for sharp \(O(s^m/p)\) by itself.**
- **GRH + bilinear / large-sieve cancellation over \(\tau\):** plausible route to \(\theta=0\) or small \(\theta\); still requires a new estimate of the same shape as Lemma A.5.2\*.
- **Elliott–Halberstam / level of distribution \(>1/2\):** strengthens sparse-*moduli* BV (roles still reversed); helps only after reformulating A.5.2 as a sieve *on* \(\{N(\alpha_\tau)\}\).
- **Squarefree range \(X\ge m^{s/4}\):** kills \(S_\Omega-S_1\) excess automatically, but lies far past Thorner–Zaman; useful only in a hybrid with pointwise energy.
- **Almost-all \(\tau\) (Pierce-style):** even if \(1-o(1)\) of tuples equidistribute, the exceptional \(o(1)\)-fraction charged at the crude rate \(s/\log X\) must be \(\ll 1/s\) to upgrade the \(\ell^1\) sum — much stronger than usual almost-all theorems.

**Concrete next lemma.** The pair-vanishing skeleton is now in §A.5.3 (Lemmas A.5.3.1–5, Thm A.5.3−, Thm A.5.3.6). Sparse-resultant heights do not beat Hadamard for our univariate \(4\)-nomials (calibration in §A.5.3). Edge \(\theta=1.85<2\) is closed by the tail max·sum (Thm A.5.3.6 = A.5.3\* at \(\kappa=9/20\)); remaining: any \(\kappa<9/20\) is new, and \(\kappa<3/10\) is the bar that beats Theorem A.5.2− at the TZ edge itself.

#### A.5.3 Off-diagonal pair-vanishing for \(m=4\) [THEOREM partial + OPEN]

Fix \(s=2^v\ge4\), \(m=4\), \(\mathcal{P}_X=\{p\in(X,2X]:p\equiv1\pmod s\}\) with \(X\ge s^{12/5+\varepsilon}\), and non-forced \(\tau,\tau'\in(\mathbb{Z}/s\mathbb{Z})^4\). Write \(N_\tau:=|N_{\mathbb{Q}(\zeta_s)/\mathbb{Q}}(\alpha_\tau)|\) with \(\alpha_\tau=\sum_{k=1}^4\zeta^{\tau_k}\), and \(\Gamma=(\mathbb{Z}/s)\rtimes(\mathbb{Z}/s)^\times\) as in the orbit lemma. Let \(P_\tau(x):=\sum_{k=1}^4 x^{\tau_k}\in\mathbb{Z}[x]\), so \(N_\tau=|\mathrm{Res}(\Phi_s,P_\tau)|\) (up to the usual unit sign).

##### Structural lemmas [THEOREM]

**Lemma A.5.3.1 (pair sum = fixed-gcd support) [THEOREM].** For any non-forced \(\tau,\tau'\),
\[
\sum_{p\in\mathcal{P}_X}\mathbf{1}_{p\mid N_\tau}\,\mathbf{1}_{p\mid N_{\tau'}}
\;=\;
\#\{p\in\mathcal{P}_X:p\mid\gcd(N_\tau,N_{\tau'})\}
\;\le\;
\frac{\log\gcd(N_\tau,N_{\tau'})}{\log X}
\;\le\;
\frac{s\log2}{\log X}.
\]
In particular the left-hand side vanishes whenever \(X>\gcd(N_\tau,N_{\tau'})\). (Proof: the indicators force \(p\mid D:=\gcd(N_\tau,N_{\tau'})\); a prime power \(p^v\|D\) contributes at most \(v\le\log D/\log X\) to the count of primes in a dyadic window of ratio \(2\), and \(D\le N_\tau\le4^{\varphi(s)}=2^s\).)

**Lemma A.5.3.2′ (only large good primes feed Off) [THEOREM].** Write \(\gcd_{1(s)}^{>X}\) for the product of prime-power factors \(p^v\| \gcd(N_\tau,N_{\tau'})\) with \(p\equiv1\pmod s\) and \(p>X\). Then
\[
\sum_{p\in\mathcal{P}_X}\mathbf{1}_{p\mid N_\tau}\mathbf{1}_{p\mid N_{\tau'}}
\;\le\;
\frac{\log\gcd_{1(s)}^{>X}(N_\tau,N_{\tau'})}{\log X}.
\]
In particular, pairs whose good common primes are all \(\le X\) contribute \(0\) to \(\mathrm{Off}\) in \(\mathcal{P}_X\). At the Thorner–Zaman edge \(X=s^{12/5}\), only the **large** part of the gcd matters for Lemma A.5.2\*.

*Proof.* Immediate from Lemmas A.5.3.1–2. ∎

**Lemma A.5.3.3 (simultaneous vanishing = relative Galois twist) [DERIV].** For \(p\equiv1\pmod s\) with primitive \(s\)-th root \(\omega\in\mathbb{F}_p\),
\[
p\mid N_\tau\text{ and }p\mid N_{\tau'}
\iff
\exists\,v\in(\mathbb{Z}/s\mathbb{Z})^\times:\ \sum_{k}\omega^{\tau_k}=\sum_{k}\omega^{v\tau'_k}=0.
\]
(Proof: \(N_\tau=\prod_{u\in(\mathbb{Z}/s)^\times}\bigl(\sum_k\omega^{u\tau_k}\bigr)\) under the identification \(\zeta\mapsto\omega\), so \(p\mid N_\tau\) iff some twist of \(\tau\) vanishes; same for \(\tau'\); replacing \(\omega\) by \(\omega^{u}\) absorbs the first twist into a relative \(v\).)

**Lemma A.5.3.4 (Lam–Leung obstruction over \(\mathbb{C}\)) [THEOREM].** If \(\tau\) and \(\tau'\) are both non-forced, then for every \(v\in(\mathbb{Z}/s)^\times\) the system
\[
\sum_{k}\zeta^{\tau_k}=\sum_{k}\zeta^{v\tau'_k}=0
\]
has **no** solution in primitive \(s\)-th roots \(\zeta\in\mathbb{C}\). (Proof: each equation separately would be a weight-4 vanishing sum of \(2\)-power roots of unity, hence antipodal by Lam–Leung, contradicting non-forced.) Therefore every common prime \(p\equiv1\pmod s\) is a pure reduction / modular accident — it does not lift to characteristic \(0\).

**Lemma A.5.3.5 (resultant form when coprime) [THEOREM].** Fix \(v\in(\mathbb{Z}/s)^\times\). If \(\gcd(P_\tau,P_{v\cdot\tau'})=1\) in \(\mathbb{Q}[x]\), then \(R_v:=\mathrm{Res}(P_\tau,P_{v\cdot\tau'})\neq0\) in \(\mathbb{Z}\), and every prime \(p\) at which \(\tau\) and \(v\cdot\tau'\) vanish at the same \(\omega\in\mathbb{F}_p\) divides \(R_v\). Hadamard on the Sylvester matrix (each row has at most four \(\pm1\) entries) gives \(|R_v|\le2^{O(s)}\), so Lemma A.5.3.1 applied to \(R_v\) recovers the same strength as the norm-gcd bound — **no automatic factor-\(s\) saving**. When \(\gcd(P_\tau,P_{v\cdot\tau'})=d\) is nontrivial, \(\Phi_s\nmid d\) (else both forced over \(\mathbb{C}\)), and common modular roots of \(\Phi_s\) and \(d\) are controlled by \(\mathrm{Res}(\Phi_s,d)\neq0\); exploiting that \(d\mid P_\tau\) is a factor of a \(4\)-nomial to beat height \(2^{O(s)}\) remains [OPEN] (negative sparse-resultant calibration below).

**Multiplicity bookkeeping [FACT-L].** Gómez-Pérez–Gutiérrez–Ibeas–Sevilla (*Bull. Aust. Math. Soc.* **79** (2009); [doi:10.1017/s0004972708001275](https://doi.org/10.1017/s0004972708001275)) prove \(v_p(\mathrm{Res}(F,G))\ge\deg\gcd(F,G\bmod p)\). Applied to \(R_v\) (or \(\mathrm{Res}(\Phi_s,d)\)), this upgrades the crude “\(p\mid R_v\Rightarrow\) common root” implication to a lower bound on \(p\)-adic multiplicity by modular gcd degree — useful if one tracks \(\Omega\) rather than \(\omega\), but it does **not** shrink \(\log|R_v|\) and therefore does **not** improve the \(\ell^1\) large-prime Off bound of Lemma A.5.3.1.

##### Sparse-resultant height lead [FACT-L + DERIV + OPEN closed negatively]

**Lit pointer [FACT-L].** Checa–Emiris–Konaxis, *A sparse overview on sparse resultants* ([arXiv:2602.13039](https://arxiv.org/abs/2602.13039)), surveys Canny–Emiris matrices, Koszul/toric formulas, and Newton polytopes of sparse resultants. Sombra (*Amer. J. Math.* **126** (2004); [math/0211449](https://arxiv.org/abs/math/0211449)) bounds the *coefficient* height of the mixed sparse resultant polynomial by
\[
h(\mathrm{Res}_{\mathcal{A}})\;\le\;\sum_i\mathrm{MV}_{-i}(\Delta)\,\log(\#\mathcal{A}_i).
\]

**Assessment for our \(4\)-nomials [DERIV].** The objects in Lemma A.5.3.5 are *univariate* \(4\)-nomials \(P_\tau,P_{v\tau'}\in\mathbb{Z}[x]\) (supports of size \(4\), diameter \(\le s\)). In one variable the sparse resultant coincides with the classical Sylvester resultant (up to lattice index); the relevant mixed volumes equal support diameters \(\le s\), **not** \(O(1)\) from the term count. Sombra’s bound therefore gives \(h(\mathrm{Res}_{\mathcal{A}})=O(s)\) for the resultant *as a polynomial in the eight coefficient variables*. Specializing to \(\pm1\) coefficients, the specialized integer still satisfies \(\log|R_v|=O(s)\) — the same order as the draft’s row-sparse Hadamard / \(\ell^2\) bound \(|R_v|\le2^{O(s)}\) already used above. (Dense Sylvester *polynomial* height is \(O(s\log s)\); sparsity saves a \(\log s\) on coefficient size of \(\mathrm{Res}_{\mathcal{A}}\), but the specialized \(\pm1\) Hadamard bound already encodes row sparsity and does not improve further.)

For \(s=2^v\), \(\Phi_s(x)=x^{s/2}+1\) is itself a binomial, so \(N_\tau=|\mathrm{Res}(\Phi_s,P_\tau)|\) is already a sparse-vs-\(4\)-nomial resultant; the crude \(N_\tau\le4^{\varphi(s)}=2^s\) of Lemma A.5.3.1 is the same \(\Theta(s)\) log-height class.

**Tiny symbolic check [FACT-C, nix/sage].** Random \(4\)-nomial pairs at \(s\in\{8,16,32\}\): \(\max\log_2|R_v|\approx 8,\,14,\,29\) against Hadamard \(\log_2\)-bounds \(14,\,30,\,61\) (ratio \(\approx1/2\)); explicit diameter-\(\sim s\) pairs give \(\log_2|\mathrm{Res}|\approx6,\,25,\,45\) at \(s=16,32,64\). For \(\mathrm{Res}(\Phi_s,P_\tau)\): \(\max\log_2|N|\approx3,\,8,\,15,\,26\) at \(s=8,16,32,64\) (still \(\Theta(s)\), below the crude \(2^s\)). **No asymptotic exponent saving** — constant-factor room only.

**Verdict for Conjecture A.5.3\* [OPEN closed on this path].** Sparse-resultant / Newton-polytope technology does **not** shrink \(\log|R_v|\) below \(O(s)\), hence cannot supply the missing factor \(X\) (or an average \(\log\gcd_{1(s)}^{>X}\) saving of size \(s^{c}\) with \(c>2/5\)) needed to upgrade Theorem A.5.3− toward Lemma A.5.2\*. Conjecture A.5.3\* remains the live unlock; its content is *distribution of large good prime factors*, not universal eliminant height. Item 2 below is demoted from “possible height win” to a dead end at the Hadamard order.

##### Averaged consequences [THEOREM + honesty]

Expand \(\sum_{p\in\mathcal{P}_X}\rho(p)^2=\mathrm{Diag}+\mathrm{Off}\) with
\[
\mathrm{Off}
:=\sum_{\tau\not\sim_\Gamma\tau'}\sum_{p\in\mathcal{P}_X}\mathbf{1}_{p\mid\gcd(N_\tau,N_{\tau'})},\qquad
\mathrm{Diag}
:=\sum_{\tau\sim_\Gamma\tau'}\sum_{p\in\mathcal{P}_X}\mathbf{1}_{p\mid N_\tau}.
\]
For free orbits one has \(\mathrm{Diag}=(s^2/2)\,S_1\) up to stabilizer \(O(1)\) losses, so the CS bridge is informative in the regime where \(\mathrm{Off}\) dominates \(\sum\rho^2\) (heuristically \(X\ll s^3\), including the Thorner–Zaman edge \(X\asymp s^{12/5}\)).

**Theorem A.5.3− (averaged off-diagonal, trivial) [THEOREM].**
\[
\mathrm{Off}
\;\le\;
\frac{s^{8}\cdot s\log2}{\log X}
\;=\;
O\!\Bigl(\frac{s^{9}}{\log X}\Bigr).
\]
*Proof.* At most \(s^8\) ordered pairs and Lemma A.5.3.1. ∎

Compare to Lemma A.5.2\*'s off-diagonal target \(O\bigl(s^{9+\theta}/(X\log X)\bigr)\): **Theorem A.5.3− loses a factor \(X\)**. Feeding A.5.3− into Cauchy–Schwarz does **not** improve Theorem A.4 (the resulting \(S_1\) bound is weaker than the crude first-moment estimate at the TZ edge). The same obstruction blocks packaging A.5.3.1 alone as a uniform \(\theta<2\).

**Strongest rigorous bilinear inequality currently available.** Combining the per-pair Off bound with MRSS as in the packaging proposition above,
\[
\sum_{p\in\mathcal{P}_X}\rho(p)^2
\;\ll\;
\frac{s^{169/20}L^{1/5}}{\log X}
\;=\;
O\!\Bigl(\frac{s^{8.45}L^{1/5}}{\log X}\Bigr)
\]
(not \(O(s^9/\log X)\)). This is Lemma A.5.2\* shape with \(\theta=1.85\) at TZ, but the resulting moment is **dominated by Theorem A.5.2−**. The averaged Off-only bound \(O(s^9/\log X)\) remains too weak to beat either.

##### Tiny sanity check [FACT-C, `verify_pair_vanishing.py`]

Exact norms \(\mathrm{Res}(\Phi_s,P_\tau)\); \(\Gamma\)-orbit representatives; gcd of norms on primes \(p\equiv1\pmod s\). TZ edge \(X=s^{12/5}\). By Lemma A.5.3.2′, only pairs with a good prime \(>X\) can feed \(\mathrm{Off}\) in \(\mathcal{P}_X\).

| \(s\) | \(X_{\mathrm{TZ}}\) | share | share \(>X\) | \(\sum\log D\) | \(\sum\log D_{>X}\) | \(\sum\log D_{>X}/s^8\) | large primes |
|---:|---:|---:|---:|---:|---:|---:|---|
| \(8\) | \(147\) | \(0\) | \(0\) | \(0\) | \(0\) | \(0\) | — |
| \(16\) | \(776\) | \(56\) | \(0\) | \(178\) | \(0\) | \(0\) | — (all shared \(p\le113<X\)) |
| \(32\) | \(4096\) | \(134\) | \(1\) | \(699\) | \(10.4\) | \(9.5\cdot10^{-12}\) | \(\{32993\}\) |

**Punchline.** At \(s=16\), the TZ-window off-diagonal on orbit representatives is **identically zero** (every shared good prime lies below \(X_{\mathrm{TZ}}\)). At \(s=32\), a single orbit-pair carries the entire large mass (\(\sum\log D_{>X}\approx10\)). This is vastly stronger than Conjecture A.5.3\*’s \(\kappa<0.6\) budget — but still not a proof for all \(s\). Caveat: \(32993\approx s^3\) shows large primes can appear; the useful object is the **\(>X\)** mass, not a uniform \(s^{O(1)}\) bound on all shared primes. Stop further \(s\) (Sage twin: `verify_offdiag_sage.sage`).

**Level-set / resonance anatomy [FACT-C, `verify_resonance.py` + `verify_levelset.py` + `verify_unit_resonance.py`, 2026-07-17].** Write \(d(p):=\#\{\Gamma\text{-orbits}:p\mid N_{\mathrm{orb}}\}\) (so \(\rho(p)\approx\tfrac{s^2}{2}d(p)\) on free orbits) and \(V(X):=\sum_{p>X}(d(p)-1)_+\) (Lemma A.5.3.7). Tail profile over primes \(p\equiv1\pmod s\), \(p>X_{\mathrm{TZ}}\):

| \(s\) | orbits | tail \(p\), \(d\ge1\) | \(d\ge2\) | \(\sum d\) | \(\sum d^2\) | \(d_{\max}\) | \(V\) | trivial \(V\)-bound \(2\ln2\,s^3/\ln X\) | \(\sum\log D_{>X}\) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(16\) | \(50\) | \(0\) | \(0\) | \(0\) | \(0\) | \(0\) | \(0\) | \(853\) | \(0\) |
| \(32\) | \(150\) | \(16\) | \(1\) | \(17\) | \(19\) | \(2\) | \(1\) | \(5461\) | \(10.4\) |
| \(64\) | \(498\) | \(133\) | \(26\) | \(176\) | \(316\) | \(6\) | \(43\) | \(36409\) | \(836\) |

Tail level sets collapse fast (\(s=64\): \(N(D)=133,26,10,5,1,1\) for \(D=1..6\)); \(V/\)trivial \(=1.2\times10^{-3}\) at \(s=64\), i.e. empirically \(V\approx s^{0.9}\) — but the jump \(V: 0,1,43\) across \(s=16,32,64\) warns against naive exponent fits (threshold effects: at small \(s\) most shared primes sit below \(X_{\mathrm{TZ}}\)).

**Anatomy — the coincidences are unit resonances, not accidents [FACT-C].** At \(s=64\), *every* one of the \(26\) tail coincidence clusters has all pairwise norm ratios equal to a power of \(2\) (times occasional additional good primes): e.g. \(N=2p,4p\); \(2p^2,4p^2\) (at the Fermat prime \(p=65537\), \(d=6\), all norms \(\{2,p\}\)-smooth); \(2\cdot193\cdot p,\,4\cdot193\cdot p\). Exact verification (`verify_unit_resonance.py`, five pairs including the extremes): writing \(\pi=1-\zeta\) (the ramified prime above \(2\), \((2)=(\pi)^{s/2}\)), each tested coincidence pair satisfies
\[
\alpha_{\tau'}=u\cdot\pi^{k}\cdot\sigma_t(\alpha_\tau),\qquad u\in\mathbb{Z}[\zeta_s]^\times,\ \sigma_t:\zeta\mapsto\zeta^t,
\]
with \(k=v_2(N')-v_2(N)\) — i.e. **the two orbits generate the same odd ideal up to Galois**, so they share *every* good prime, deterministically. Verified instances: the \(s=32\) pair \((0,0,1,2)/(0,0,1,3)\) has \(\alpha'=u\,\pi\,\sigma_{17}(\alpha)\) — this **corrects** the earlier reading of that pair as a "pure modular accident": the polynomials are \(\mathbb{Q}[x]\)-coprime for all twists (common-factor branch of Lemma A.5.3.5 genuinely empty), but the *values* are associates up to \(\pi\)-powers and twist, an algebraic channel invisible to polynomial gcds. At \(s=64\) even a \(k=15\) resonance occurs (\((0,1,2,16)\) vs \((0,0,1,17)\)) whose unit has coefficients \(\sim10^{13}\) — resonances are *not* confined to bounded-length binomial-ratio identities. **No non-resonant (Poisson-accidental) tail coincidence has been observed at any \(s\le64\).**

##### What would finish \(\theta<2\) — and what is already finished [THEOREM + OPEN]

1. **Large-gcd height.** The target here was: prove that the \(\Omega\)-mass of good gcds on primes \(>X\) (equivalently \(\sum\log\gcd_{1(s)}^{>X}\)) is \(O(s^{8+\kappa})\) for some \(\kappa<0.6\), uniformly for \(X\ge s^{12/5}\). Empirics: this mass is \(0\) at \(s=16\) and \(\approx10\) at \(s=32\). **This budget is in fact already a theorem** (2026-07-17 recalibration):

**Theorem A.5.3.6 (tail max·sum; the \(\kappa<0.6\) budget is unconditional) [THEOREM].** For all \(s=2^v\ge8\), \(m=4\), and \(X\ge s^{12/5}\),
\[
\sum_{\tau,\tau'\in\mathcal{T}_{\mathrm{nf}}}
\Omega_{(X,\infty)}^{(s)}\!\bigl(\gcd(N(\alpha_\tau),N(\alpha_{\tau'}))\bigr)
\;\ll\;
\frac{s^{169/20}L^{1/5}}{\log X}
\;\le\;
C\,s^{8+9/20}.
\]
*Proof.* Every \(p>X\ge s^{12/5}\) satisfies \(s\le p^{5/12}<\sqrt p\), so MRSS applies pointwise on the **whole tail**, not only the dyadic window: \(\rho(p)\le\tfrac{s}{2}T_{\mathrm{acc}}(p)\le\tfrac{s}{2}E^+(\mu_s,p)\ll s^{69/20}L^{1/5}\). The tail first moment is trivial: \(\sum_{p>X}\rho(p)\le\sum_\tau\#\{p>X:p\mid N_\tau\}\le\sum_\tau\log N_\tau/\log X\le s^5\log2/\log X\). Max·sum gives \(\sum_{p>X}\rho(p)^2\le\max_{p>X}\rho\cdot\sum_{p>X}\rho\ll s^{169/20}L^{1/5}/\log X\), which covers the \(\omega\)-part \(\sum_{\tau,\tau'}\mathbf{1}_{p\mid N_\tau}\mathbf{1}_{p\mid N_{\tau'}}\). The multiplicity excess is bounded by the same product via \(\min(v_p,v'_p)\le\mathbf{1}_{p\mid N_\tau}\mathbf{1}_{p\mid N_{\tau'}}+(v_p(N_\tau)-1)_+\mathbf{1}_{p\mid N_{\tau'}}\) and \(\sum_\tau\sum_{p>X}(v_p(N_\tau)-1)_+\le\sum_\tau\log N_\tau/\log X\). Since \(\log X\ge\tfrac{12}{5}L\), the total is \(\le C s^{8.45}L^{-4/5}\le Cs^{8+9/20}\). ∎

*Consistency check:* feeding \(\kappa=9/20\) into the Corollary below reproduces \(\theta=1.4+0.45=1.85\) — exactly the MRSS+CS packaging. Theorem A.5.3.6 is the \((X,\infty)\)-globalization of that proposition; it adds no strength at the TZ edge, and that is precisely the point: **the previously conjectured budget \(\kappa<0.6\) carried no information beyond what was already proved.**

**Conjecture A.5.3\* (average good-gcd height; recalibrated) [CONJ, ensemble-anchored].** There exist absolute \(C,\kappa\) with \(\kappa<9/20\) such that for all \(s=2^v\ge8\), \(m=4\), and \(X\ge s^{12/5}\),
\[
\sum_{\substack{\tau,\tau'\in\mathcal{T}_{\mathrm{nf}}\\\tau\not\sim_\Gamma\tau'}}
\Omega_{(X,\infty)}^{(s)}\!\bigl(\gcd(N(\alpha_\tau),N(\alpha_{\tau'}))\bigr)
\;\le\;
C\,s^{8+\kappa}.
\]
The two-fluid/Poisson model predicts far more: the tail coincidence count (distinct orbit-pairs sharing any good prime \(>X\)) should be \(\asymp s^{3}/(X\log X)=s^{3/5}/\log s\) at the edge (observed: \(0\) at \(s=16\), \(1\) at \(s=32\)), i.e. tuple-level mass \(\approx s^{4.6}\), \(\kappa_{\mathrm{model}}\approx-3.4\) [DERIV, model].

**Corollary.** A.5.3\* budget \(s^{8+\kappa}\) \(\Rightarrow\) Lemma A.5.2\* shape with \(\theta=1.4+\kappa\) at the TZ edge \(\Rightarrow\) \(\mathbb{E}_p[T_{\mathrm{acc}}]=O(s^{4+\theta/2}/p)\). Calibration ladder at \(X=s^{12/5}\):

| \(\kappa\) | \(\theta=1.4+\kappa\) | status / meaning |
|---:|---:|---|
| \(9/20\) | \(1.85\) | **[THEOREM]** (Thm A.5.3.6 = MRSS+CS); beats A.5.2− only for \(X\ge s^{2.475}\) |
| \(<9/20\) | \(<1.85\) | **[OPEN]** — first genuinely new information |
| \(3/10\) | \(1.7\) | ties Theorem A.5.2− at the edge: \(s^{4+\theta/2}/X<s^{49/20}\iff\theta<1.7\iff\kappa<3/10\) |
| \(0\) | \(1.4\) | \(O(s^{4.7}/p)\) (uniform power saving short of sharp \(s^4/p\)) |
| \(\approx-3.4\) | — | Poisson/gas truth [CONJ] |

**Lemma A.5.3.7 (level-set reduction) [THEOREM].** For \(X\ge s^{12/5}\) write \(d(p):=\#\{\Gamma\text{-orbits }O:p\mid N_O\}\) and
\[
V(X):=\sum_{\substack{p>X\\p\equiv1\ (s)}}\bigl(d(p)-1\bigr)_+
\qquad\text{(coincidence-restricted first moment).}
\]
Then the off-diagonal \(\omega\)-mass satisfies
\[
\mathrm{Off}^{\omega}_{(X,\infty)}
\;\le\;\tfrac{s^4}{4}\sum_{p>X}d(p)\bigl(d(p)-1\bigr)
\;\le\;\tfrac{s^4}{4}\Bigl(\max_{p>X}d(p)\Bigr)\,V(X)
\;\ll\;s^{4+29/20}L^{1/5}\,V(X),
\]
using \(d(p)\le\tfrac{2}{s^2}\rho(p)\le E^+(\mu_s,p)/s\ll s^{29/20}L^{1/5}\) pointwise on the whole tail (MRSS, \(s\le\sqrt p\) as in Thm A.5.3.6); the \(\Omega\)-multiplicity excess is bounded by the A.5.3.6 argument unchanged. *Losslessness:* \(V(X)\le\sum_{p>X}d(p)\le\sum_O\log N_O/\log X\le 2\log2\,s^3/\log X\) recovers Theorem A.5.3.6 exactly, so the reduction costs nothing.

**Corollary (transfer) [THEOREM].** If \(V(X)\ll s^{3-\delta}\) uniformly for \(X\ge s^{12/5}\), then Conjecture A.5.3\* holds with \(\kappa=9/20-\delta+\varepsilon\). In particular \(\delta>0.15\) beats the edge bar \(\kappa<3/10\), and \(\delta>2.4-\varepsilon\) would be Poisson-sharp.

**Conjecture A.5.3\*\* (coincidence first moment) [CONJ, ensemble-anchored].** \(V(X)\ll s^{3-\delta}\) for some absolute \(\delta>0\). In level-set language \(V(X)=\sum_{D\ge2}N(D)\) with \(N(D):=\#\{p>X:d(p)\ge D\}\); the trivial bound is first-moment Chebyshev \(N(D)\le\sum d/D\), and *any* power-saving level-set estimate at *any* scale \(D\) gives \(\delta>0\). This is the sharpest known isolation of the wall: heights and per-prime energy are both fully spent in Lemma A.5.3.7, and what remains is purely that large good primes of the \(\sim2s^2\) orbit norms should rarely be *shared* — no averaged-over-\(p\) input for it exists in the literature (second-pass verification, Q2/Q3 above).

**Resonance decomposition (2026-07-17 empirics, \(s\le64\)) [FACT-C + CONJ].** Split \(V=V_{\mathrm{res}}+V_{\mathrm{acc}}\): \(V_{\mathrm{res}}\) from *unit-resonant* pairs \(\alpha'=u\,\pi^k\sigma_t(\alpha)\) (same odd ideal up to Galois — these share their good primes deterministically, so they are **not** governed by any Poisson model), \(V_{\mathrm{acc}}\) from genuine modular accidents. Empirically \(V_{\mathrm{acc}}=0\) at all \(s\le64\) — every observed coincidence is resonant — while \(V_{\mathrm{res}}(64)=43\approx s^{0.9}\). The naive Poisson coincidence prediction \(s^{3/5}/\log s\) applies only to \(V_{\mathrm{acc}}\); the earlier claim that the two-fluid model anchors the *whole* coincidence count is hereby corrected. Revised route to \(\delta>0\): (i) **count resonances** — \(R(s):=\#\{\text{unit-resonant orbit-pairs}\}\); since each resonant pair contributes \(\le\log N/\log X\ll s/\log s\) to the pair mass, \(R(s)\ll s^{2+c}\) with \(c<1\) bounds \(V_{\mathrm{res}}\)-mass acceptably; counting solutions of the unit equation \(\alpha'=u\,\pi^k\sigma_t(\alpha)\) in weight-4 \(\mu_s\)-sums is a *structured* problem — but **not** via binomial ratios: a \(4\)-nomial factors as binomial\(\times\)binomial iff its exponent multiset is \(\{c,c{+}r,d,d{+}r\}\), and all such orbits have purely \(2\)-power norms (\(N(1+\zeta^m)\) is a \(2\)-power for \(s=2^v\)), so they lie in the \(2\)-smooth class and explain **zero** of the odd-part resonances (checked exhaustively at \(s\le64\): \(0/188\) candidates involve a binomial product [FACT-C]). The Lam–Leung/binomial-ratio route is closed as an explanation; the live route is the general multiplicative-relation structure of cyclotomic numbers \(1-\zeta^a\) (Bass generators, Ennola relations) — [OPEN]; plus (ii) **exclude accidents** — \(V_{\mathrm{acc}}\ll s^{3-\delta}\), which is the Poisson-anchored part with \(4\) orders of magnitude of empirical headroom. Neither half is proved; but the wall now has *two named, independent components*, one of which (resonance counting) is a solvable-looking algebraic problem rather than an analytic averaging problem.

**Resonance census [FACT-C, `verify_resonance_census.py`, 2026-07-17].** Strict resonance forces equal odd norm parts (\(N(\pi)=2\), \(N(u)=\pm1\)), so grouping orbits by \(\mathrm{odd}(N)\) is an exact prefilter; exhaustive associate-testing (all Galois twists, mutual integrality in \(\mathbb{Z}[\zeta_s]\)) on all equal-odd-part pairs gives:

| \(s\) | orbits | \(2\)-smooth | odd-classes \(\ge2\) | equal-odd pairs | \(R_{\mathrm{strict}}\) | classes (max size) | \(R_{\mathrm{tail}}\) | tail pairs: strict / partial / collision |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(16\) | \(50\) | \(28\) | \(6\) | \(24\) | \(18\) | \(4\) (\(6\)) | \(0\) | \(0/0/0\) |
| \(32\) | \(150\) | \(57\) | \(21\) | \(77\) | \(69\) | \(17\) (\(7\)) | \(1\) | \(1/0/0\) |
| \(64\) | \(498\) | \(114\) | \(67\) | \(188\) | \(166\) | \(61\) (\(7\)) | \(52\) | \(52/17/1\) |

Findings. (a) **Growth**: \(R_{\mathrm{strict}}=18,69,166\), i.e. \(\log_s R\approx1.04,1.22,1.23\) — consistent with \(R\asymp s^{1.2\pm}\) (about \(s\) resonance classes of bounded size \(\le7\)), *refuting* a naive \(s^2\)-growth guess and sitting \(s^{2.2}\) under the \(R\ll s^{3+\kappa}\) budget of the decomposition above: **resonant mass is provably harmless as soon as the census scaling is proved**. (b) Equal odd part *almost* implies resonance (\(18/24,\,69/77,\,166/188\)); the failures are distinct ideals of equal norm. (c) **Three-channel tail anatomy at \(s=64\)** (70 coincident pairs): \(52\) strict resonances; \(17\) *partial* resonances — all at only \(4\) primes, always pairing a composite-odd-part orbit (e.g. \(\mathrm{odd}(N)=p^2\) or \(q\cdot p\)) against a strict-class member, i.e. products built from the same resonance classes; and exactly \(1\) *norm-collision* pair (\((0,0,1,54)\) vs \((0,0,2,36)\), both \(\mathrm{odd}(N)=65537^2\), **not** associates — a rational-gcd coincidence that may involve no shared prime ideal at all, the Galois-misalignment channel inherent to the norm-gcd formulation). **Zero pairs with unrelated norms sharing an unrelated large prime through \(s=64\): the pure-accident channel \(V_{\mathrm{acc}}\) remains empirically empty.**

(d) **Literature status (third-pass verification, `lit_verify_resonance_privacy.md`, 2026-07-17) [FACT-L].** No classification of cyclotomic integers of house \(\le4\) exists — the completed range is house \(<2\) (Robinson's Conjecture 1, resolved by Bajpai–Das–Kedlaya–Le–Lee–Leudière–Mello, [2510.20435](https://arxiv.org/abs/2510.20435), completing Cassels *J. Reine Angew. Math.* **238** (1969) up to \(\sqrt5\)) and Frobenius–Perron dimension \(\le76/33\approx2.30\) (Calegari–Morrison–Snyder, *Comm. Math. Phys.* **303** (2011), Thm 1.0.1) — so **this census appears to be the first enumeration of weight-4 sums up to unit/Galois equivalence in the \(\mathbb{Z}_2\)-tower**. The resonance units live in the circular-unit group, whose relation module is generated by conjugation + distribution relations (Bass, *Nagoya Math. J.* **27** (1966), Thm 1 — *not* Crelle/Annals) up to the Ennola 2-torsion (Ennola, *J. Number Theory* **4** (1972)); the known exotic Ennola relations require \(\ge3\) distinct odd primes in the conductor, so at pure 2-power conductor they are expected inactive [PLAUSIBLE] — the classification target is Bass-relations combinatorics only. Background \(h^+\) (Weber): \(=1\) unconditionally through conductor \(256\) (Miller, *Acta Arith.* **164** (2014), Thm 2.1; GRH through \(512\), Thm 2.2), and no prime \(<10^9\) divides any \(h_n\) (Fukuda–Komatsu, *Int. J. Number Theory* **7** (2011)) — identifying odd ideals with elements-up-to-units is safe at all computational scales used here. The privacy axiom's closest literature template remains BCZ \(\gcd(a^n-1,b^n-1)<e^{\varepsilon n}\) (*Math. Z.* **243** (2003)), with the mismatch (uniformity over the sparse family; prime ideals rather than rational gcds) recorded there; 2-parameter Zsygmondy-type theorems: confirmed absent.

(e) **Bass-coordinate structure of the resonance units [FACT-C, `verify_bass_coords.py`, 2026-07-17].** Let \(\eta_a=(1-\zeta^a)/(1-\zeta)\), \(a\) odd, \(3\le a\le s/2-1\), be the Bass basis of circular units (\(=\) the full unit lattice at these conductors: Kummer index \(=h^+=1\), so *membership* is vacuous and the informative datum is coordinates). Every one of the \(18+69+166\) resonance units at \(s=16,32,64\) verifies **exactly** as
\[
u=\pm\zeta^j\prod_a\eta_a^{c_a},\qquad \|c\|_\infty\le2,
\]
and all but \(3\) have \(\|c\|_\infty\le1\) — including the \(k=15\) resonance whose power-basis coefficients are \(\sim10^{13}\): a *short Bass word with large expansion*. The \(\ell^1\)-length is **not** bounded (up to \(15=\mathrm{rank}\) at \(s=64\); median \(\approx3\)), so resonances are *coefficient-bounded*, not *length-bounded*, Bass words. Consequence: the census-scaling target is now fully explicit — count solutions of
\[
\alpha'=\pm\zeta^j\Bigl(\textstyle\prod_a\eta_a^{c_a}\Bigr)\pi^k\,\sigma_t(\alpha),\qquad c\in\{-2,\dots,2\}^{s/4-1},
\]
with \(\alpha,\alpha'\) non-forced weight-4 sums; [OPEN] to prove \(\|c\|_\infty=O(1)\) a priori (a house-≤4 rigidity statement: both sides have house \(\le4\), which should force near-cancellation of the log-vector \(\sum c_a\log|\eta_a|\) at every embedding) and to count.

(f) **Conditional rigidity (calibrated 2026-07-17; lit-corrected) [FACT-L + DERIV + FACT-C, `verify_rigidity.py`].** Two ingredients:

**(M4) Weight-4 Myerson minimum — proved [FACT-L].** Let \(f(k,n)\) be the smallest nonzero modulus of a sum of \(k\) complex \(n\)th roots of unity (Myerson, *Amer. Math. Monthly* **93** (1986), 457–459). For \(k=4\) and \(n\) even (large), the exact value is (Barber, arXiv:[2104.15057](https://arxiv.org/abs/2104.15057), Prop. 3(c); *Bull. Lond. Math. Soc.*):
\[
f(4,n)=4\sin^2(\pi/n)=4\pi^2/n^2\cdot\bigl(1+O(1/n^2)\bigr).
\]
Since \(s=2^v\) is even, signed weight-4 sums are ordinary 4-sums of roots of unity, and Galois conjugates stay in that class, so for non-forced \(\alpha\)
\[
\min_w|\alpha|_w=f(4,s)=\frac{4\pi^2}{s^2}\bigl(1+O(1/s^2)\bigr).
\]
Our calibration at \(s\le256\) (\(\min\cdot s^2\to39.476\) vs \(4\pi^2\approx39.478\)) is a numerical check of this theorem, **not** a new micro-conjecture. The chord-pairing argument in Barber/Myerson is exactly the “pair into two chords” sketch previously marked [DERIV] here. **Demotion:** (M4) is an unconditional input to Lemma A.5.3.8 with explicit \(c_0=2\pi^2\) for large \(s\) (or \(c_0=2\sin^2(\pi/s)\cdot s^2\) exactly).

**(Λ) Bass-lattice conditioning [DERIV + FACT-C; OPEN to make effective].** The log-matrix \(M=(\log|\eta_a|_w)\) has smallest singular value \(\sigma_{\min}=0.984,\,0.932,\,0.907,\,0.894,\,0.888\) at \(s=16..256\) — essentially constant. Structurally \(\sigma_{\min}\) is controlled by \(|L(1,\chi)|\) over even characters of conductor dividing \(s\); real characters of \(2\)-power modulus have conductor \(\le8\), so **there are no Siegel zeros in this family**, and effective lower bounds are classical. Closest literature geometry: Cramer–Ducas–Peikert–Regev on the log-embedding of circular units for prime-power conductors (well-conditioned canonical generators; index \(h^+\)). Exact absolute lower bound \(\sigma_{\min}\ge c_1>0\) remains [OPEN] to write out, but is not the conceptual bottleneck.

**Lemma A.5.3.8 (conditional rigidity) [DERIV].** Assume (Λ) with \(\sigma_{\min}\ge c_1>0\) (and use proved (M4) with \(c_0=2\pi^2\)). For any resonance \(\alpha'=\pm\zeta^j(\prod\eta_a^{c_a})\pi^k\sigma_t(\alpha)\) between non-forced weight-4 sums,
\[
\|\lambda(u)\|_\infty\le\log4+|k|\log\tfrac{s}{\pi}+2\log s+\log c_0^{-1}\ll(|k|+3)\log s,
\qquad
\|c\|_\infty\le\|c\|_2\le\frac{\sqrt{s}\,(|k|+3)\log s}{2c_1}.
\]
So resonance units are confined to an explicit **polynomial** box — per-pair finiteness with effective constants. **Live gap (the novel step):** empirics give \(\|c\|_\infty\le2\); the \(\sqrt{s}\) loss comes from using only the \(\ell^\infty\) constraint at the *worst* place, whereas the truth uses the weight-4 / Myerson constraint at *every* place simultaneously. No literature found that closes this multi-embedding Bass-coordinate bound for weight-4 ratios. Closing \(\|c\|_\infty=O(1)\) is the remaining [OPEN] step before \(R(s)\ll s^{1.2+\varepsilon}\) becomes a theorem.

(g) **Multi-place \(\ell^2\) refinement [DERIV + OPEN].** The \(\sqrt{s}\) in Lemma A.5.3.8 is an \(\ell^\infty\to\ell^2\) conversion on the place set (\(\| \lambda\|_2\le\sqrt{r}\,\|\lambda\|_\infty\), \(r=\mathrm{rank}=s/4-1\)). Replacing it:
\[
\|c\|_2\le\frac{\|\lambda(u)\|_2}{c_1}
\qquad\bigl(\sigma_{\min}\ge c_1\bigr).
\]
**Lemma A.5.3.9 (\(\ell^2\) form) [DERIV].** Under (Λ), any resonance unit satisfies \(\|c\|_\infty\le\|\lambda(u)\|_2/c_1\). In particular, a bound \(\|\lambda(u)\|_2\ll(|k|+1)(\log s)^A\) upgrades A.5.3.8 from polynomial-in-\(s\) to polylog Bass boxes; \(\|\lambda(u)\|_2=O(|k|+1)\) would match the empirical \(\|c\|_\infty=O(1)\).

**Why \(\|\lambda\|_2\) should be small [DERIV / heuristic].** Write \(\lambda_w=\log|\alpha'|_w-\log|\sigma_t\alpha|_w-k\log|\pi|_w\). For a generic weight-4 sum, \(\log|\alpha|_w=O(1)\) at all but \(O(1)\) near-Myerson places (where \(|\alpha|_w\asymp 1/s^2\)); the large \(k\log|\pi|_w\) term (which alone would contribute \(\asymp|k|\sqrt{s}\) to \(\|\cdot\|_2\)) must cancel against the \(\alpha'/\sigma_t\alpha\) logs because \(u\) is a unit — the three terms are not independent. Empirics (§e): \(\|c\|_\infty\le2\) for all \(253\) resonance units through \(s=64\), which under (Λ) forces \(\|\lambda\|_2\ll 1\) on those samples. **[OPEN]** Prove \(\|\lambda(u)\|_2=O((|k|+1)\mathrm{polylog}\,s)\) for units of the form \(\alpha'/(\pi^k\sigma_t\alpha)\) with weight-4 non-forced \(\alpha,\alpha'\) — this is the precise remaining algebraic step (multi-place cancellation), not a new analytic conjecture.

**(h) Obstruction to the S1 multi-place shortcut [FACT-C + DERIV; `verify_small_places.py`, `multiplace_obstruction.md`, 2026-07-17].** Strategy: if only \(O(1)\) places have \(|\alpha|_w<s^{-\delta}\), conclude \(\|\lambda(\alpha)\|_2=O(\log s)\) and kill the \(\sqrt{s}\) in A.5.3.8–9.

**Lemma A.5.3.9− (S1 implication fails) [DERIV].** The constant sum \(\alpha=4=(0,0,0,0)\) is non-forced, satisfies \(\#\{w:|\alpha|_w<s^{-\delta}\}=0\) for every \(\delta>0\), and
\[
\|\lambda(\alpha)\|_2=\sqrt{s/4}\,\log4=\Theta(\sqrt{s}).
\]
Hence \(O(1)\) (even zero) near-Myerson places do **not** imply \(\|\lambda(\alpha)\|_2=O(\log s)\). The \(\ell^2\) mass is carried by the bulk of places with \(|\alpha|_w=\Theta(1)\).

**Small-place census [FACT-C].** Exhaustive non-forced orbits at \(s=16,32,64\) and samples at \(s=128,256\):

| \(s\) | \(\max\#\{|\alpha|<s^{-1}\}\) | \(\max\#\{|\alpha|<1\}\) | mean \(\|\lambda(\alpha)\|_2\) | mean\(/\!\sqrt{r}\) |
|---:|---:|---:|---:|---:|
| \(16\) | \(0\) | \(2=s/8\) | \(1.53\) | \(0.76\) |
| \(32\) | \(0\) | \(4=s/8\) | \(2.18\) | \(0.77\) |
| \(64\) | \(1\) | \(8=s/8\) | \(3.09\) | \(0.77\) |
| \(128\)† | \(1\) | \(16\) | \(4.35\) | \(\sim0.77\) |
| \(256\)† | \(1\) | \(32\) | \(6.17\) | \(\sim0.77\) |

(† random non-forced samples.) So the S1 *count* at scale \(s^{-1}\) is indeed \(O(1)\), while fixed-threshold counts \(\#\{|\alpha|<c\}\) for \(c\in(0,1]\) grow as \(\Theta(s)\), and \(\|\lambda(\alpha)\|_2\sim\Theta(\sqrt{s})\) with stable mean\(/\!\sqrt{r}\). Norm bookkeeping alone yields only \(\#\{|\alpha|<s^{-1}\}\le O(s/\log s)\) — too weak to matter, and unnecessary given Lemma A.5.3.9−.

**Fourier does not bypass the obstruction [DERIV].** Diagonalizing \(M\) over even characters replaces \(c\)-recovery by \(\hat c(\chi)=\widehat{\lambda(u)}(\chi)/\mu(\chi)\) with \(\mu(\chi)\) of Gauss-sum/\(L(1,\chi)\) type, but triangle inequality on \(\lambda(u)=\lambda(\alpha')-k\lambda(\pi)-\lambda(\sigma_t\alpha)\) still gives only \(\|\lambda(u)\|_2=O((|k|+1)\sqrt{s}\log s)\): each of \(\lambda(\alpha)\), \(\lambda(\pi)\) has bulk \(\Theta(\sqrt{s})\) profile. Character-side bounds from \(\|\lambda\|_\infty\) alone lose further factors of \(s\). Cancellation among the three archimedean profiles **is** the A.5.3.9 gap; Fourier rephrases it.

**S2 (\(\pi\)-adic) / S3 (interpolation) [OPEN, no win].** Reducing the resonance identity modulo \(\pi^m\) could in principle trap Bass coordinates via the 2-adic logarithm of circular units; the power-basis expansion of \(u\) is *not* sparse (coeffs \(\sim10^{13}\) at the \(k=15\) resonance), so any such argument must run natively in Bass/Coleman coordinates — not carried out here. S3 (combine A.5.3.8 with sparsity) is blocked until S1 or S2 supplies a polylog/sparsity constraint. Full writeup: `notes/multiplace_obstruction.md`.

**Status of the Bass-box gap after S1.** Polylog-\(\|\lambda(u)\|_2\) upgrade **obstructed** [FACT-C]: Bass columns have \(\|\mathrm{col}\|_2=\Theta(\sqrt{s})\), so nontrivial units already violate the A.5.3.9 polylog hypothesis (`archimedean_cancellation.md`, `verify_archimedean_cancel.py`). Live [OPEN]: prove \(\|c\|_\infty=O(1)\) by a route that does not require \(\|\lambda\|_2=O(\mathrm{polylog}\,s)\) (e.g. effective 2-adic Bass / S2). S1 “few Myerson dips” remains closed negatively (§h).

**Prize-face lift.** Admissibility / A.5.3\*\* feed BCHKS-style PG/CA (Gap A); converting fiber control into \(\lvert\Lambda\rvert\) upper bounds is a separate Gap B — see `prize_face_hamming_agreements.md`.

**Counting corollary [DERIV].** If Lemma A.5.3.9 holds with \(\|c\|_\infty\le C_0\) absolute, then the census is finite enumeration of Bass words in \(\{-C_0,\ldots,C_0\}^{s/4-1}\) solving a weight-4 identity; with \(C_0=2\) as in the data, and given the observed \(\sim s\) resonance classes of bounded size, one expects \(R(s)\ll s^{1+o(1)}\) (or \(s^{1.2+\varepsilon}\) with room).

**Gauge-fixed restatement [DERIV].** The divisibility observable depends on \(\alpha_\tau\) only through its odd ideal \(\mathfrak{a}_\tau\); the full gauge group is \(\Gamma\) extended by unit multiplication and \(\pi\)-powers, so the natural state space is the multiset of odd ideals \(\{\mathfrak{a}\}\) with multiplicities \(w(\mathfrak{a})=\) resonance-class size. Then \(V=V_{\mathrm{res}}+V_{\mathrm{acc}}\) becomes: \(V_{\mathrm{res}}\) is algebraically determined by the weights \(w\) (bounded by the census scaling), and \(V_{\mathrm{acc}}\) is **ideal privacy** — distinct odd ideals rarely share good primes \(>X\) — the Zsygmondy-mirror statement, with classified-exception architecture exactly parallel to Bang–Zsygmondy/BHV for Lucas–Lehmer sequences. Conjecture A.5.3\*\* thus splits into a provable-looking algebraic half (census scaling \(R\ll s^{2+c}\), \(c<1\)) and a single analytic axiom (ideal privacy) that carries all the remaining risk.

2. **Sparse eliminant below \(2^{O(s)}\) — closed negatively [DERIV].** Sparse-resultant / Sombra height bounds for univariate \(4\)-nomial pairs stay in the Hadamard class \(\log|R_v|=O(s)\) (calibration above); they do **not** reach \(s^{O(s/\log s)}\) or any \(o(s)\) log-height that would unlock \(\theta<2\) by itself.

3. **Fourier double energy over \(p\equiv1(s)\):** estimate \(\sum_{p\in\mathcal{P}_X}p^{-2}\sum_{a,b\neq0}|S_p(a)|^4|S_p(b)|^4\) after condensate removal; no cancellation theorem available at \(X=s^{O(1)}\).

**Status (conceptual first).** The live unlock is Conjecture A.5.3\*\*: \(V=V_{\mathrm{res}}+V_{\mathrm{acc}}\). Algebraic half: (M4) Myerson/Barber **proved**; A.5.3.8 polynomial Bass box under (Λ); A.5.3.9 reduces the novel gap to proving \(\|\lambda(u)\|_2=O((|k|+1)\mathrm{polylog}\,s)\) for weight-4 resonance units (empirically \(\|c\|_\infty\le2\)); S1 “few Myerson dips \(\Rightarrow\) small \(\ell^2\)” **obstructed** (Lemma A.5.3.9− / §A.5.3(h)). Analytic half: ideal privacy. Lemma A.5.2\* \(\theta=0\) remains **[OPEN]**.

**Status (scaffolding).** Edge \(\theta=1.85\) / \(\kappa=9/20\) is **proved** (MRSS+CS; Thm A.5.3.6) and does not beat A.5.2− at the TZ edge; open improvement needs \(\kappa<9/20\) (edge-useful \(\kappa<3/10\)). Heights and pointwise energy are spent. Exponent arithmetic belongs here, not in the abstract.

### A.6 Why this is the right first theorem

(i) An exact condensate/gas split (Lean identity) makes the mechanism rigorous without pinning \(\delta^*\); (ii) the proved average \(O(s^{m+1}/p)\) already says only the condensate threatens \(\varepsilon^*\) on average, using only cyclotomic norms + Thorner–Zaman; (iii) the sharp half isolates a *named* pair of problems — resonance census + ideal privacy — rather than a vague equidistribution wish. The exponent ladder in §A.5 is the yardstick of progress toward (iii), not the contribution itself. Higher factorial moments (full Poisson) remain open, mirroring BCMN Part II.

### A.7 Weight-\(m\) generalization [THEOREM]

The same skeleton applies verbatim to every even weight \(m=2r\ge 4\). Write \(R_m(\mu_s,p)\) for the number of ordered \(m\)-tuples in \(\mu_s^m\) with vanishing sum (so \(R_4=E^+\) when \(s\) is even, since \(-\mu_s=\mu_s\)), and
\[
T_{\mathrm{acc}}^{(m)}(\mu_s,p)\,:=\,R_m(\mu_s,p)-R_m^{\mathrm{forced}}(s),
\]
where \(R_m^{\mathrm{forced}}(s)\) is the Lam–Leung count: for \(s=2^v\), the only vanishing sums of \(s\)-th roots of unity over \(\mathbb{C}\) are unions of antipodal pairs, so \(R_m^{\mathrm{forced}}\) is exact, \(p\)-independent, and \(T_{\mathrm{acc}}^{(m)}\) is always a non-negative integer. (Odd \(m\): \(R_m^{\mathrm{forced}}=0\) and the same divisor bound applies to the full \(R_m\).)

**Lemma (weight-\(m\) incidence) [DERIV].** For \(p\equiv 1\pmod s\) and \(\alpha_\tau:=\sum_{k=1}^m\zeta^{i_k}\) (\(\tau\in(\mathbb{Z}/s)^m\)),
\[
\tfrac{s}{2}\,R_m(\mu_s,p)=\sum_{\tau\in(\mathbb{Z}/s)^m}\#\{\mathfrak{p}\mid p:\ \alpha_\tau\in\mathfrak{p}\}.
\]
Proof identical to §A.4: each of the \(\varphi(s)=s/2\) split primes of \(\mathbb{Z}[\zeta_s]\) above \(p\) contributes exactly \(R_m\) zeros, and the count is \(\mathfrak{p}\)-independent by the \(\tau\mapsto t\tau\) (\(\gcd(t,s)=1\)) bijection. ∎

Hence \(T_{\mathrm{acc}}^{(m)}\le\tfrac{2}{s}\sum_{\tau\text{ n.f.}}v_p(N(\alpha_\tau))\). Every non-forced \(\alpha_\tau\) satisfies \(|\sigma(\alpha_\tau)|\le m\) at all \(\varphi(s)\) archimedean places, so
\[
\bigl|N(\alpha_\tau)\bigr|\le m^{\varphi(s)}=m^{s/2}\qquad\bigl(=(2\lceil m/2\rceil)^{s/2}\text{ for even }m\bigr),
\]
and \(\omega(N(\alpha_\tau))\le\tfrac{s}{2}\log_2 m\).

**Theorem (unconditional first moment, weight \(m\)) [THEOREM].** Fix even \(m\ge 4\), \(s=2^v\), \(\varepsilon>0\), and \(X\ge s^{12/5+\varepsilon}\). Then
\[
\mathbb{E}_{\substack{p\equiv1(s)\\X<p\le2X}}\bigl[T_{\mathrm{acc}}^{(m)}(\mu_s,p)\bigr]
\ \le\ \tfrac{\log m}{2}\,(1+o(1))\,\frac{s^{m+1}}{X}
\ =\ O\!\Bigl(\frac{s^{m+1}}{p}\Bigr).
\]

*Proof.* Summing \(\sum_{X<p\le2X}v_p(N(\alpha_\tau))\le\log N(\alpha_\tau)/\log X\le\tfrac{s}{2}\log m/\log X\) over the \(\le s^m\) non-forced tuples and applying the incidence bound,
\[
\sum_{\substack{p\equiv1(s)\\X<p\le2X}}T_{\mathrm{acc}}^{(m)}
\ \le\ \tfrac{2}{s}\cdot s^m\cdot\tfrac{s\log m}{2\log X}
\ =\ \frac{s^m\log m}{\log X}.
\]
Thorner–Zaman gives \(\#\{p\equiv1(s):X<p\le2X\}\sim\tfrac{2X}{s\log X}\); dividing yields the claim. For \(m=4\) this recovers §A.4 (\(\log4=2\log2\Rightarrow(\log2)\,s^5/X\)). ∎

**Sharp rate [CONJ A.5].** The same log-spreading loss of a factor \(s\) appears at every weight: Conjecture A.5 (stated uniformly in \(m\)) upgrades the theorem to \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=(1+o(1))s^m/p\), matching the ensemble/heuristic \(V_m\sim\mathrm{Poisson}(s^{m-1}/(m!\,p))\) with orbit \(T_{\mathrm{acc}}^{(m)}\asymp m!\,s\cdot V_m\). The funnel corollary is unchanged at cryptographic scales: with \(s=\Theta(\log q)\) one has \(s^{m+1}/p=o(1)\) for every fixed \(m\), so only the condensate can reach the \(2^{-128}\) budget.

---

## 7. Submission checklist

- [x] Tighten §3: Garwood 95% CIs on \(|G^{(+\ell)}|\) from collision counts (`verify_birthday.py`)
- [x] Extend birthday tests to Goldilocks (sampled) and \(b\in\{64,128,256\}\) — BabyBear certified; Goldilocks hits \(N\sim 2^{32}\) barrier (§3.2)
- [x] Ensemble-verify the average-case rate \(\mathbb{E}_p[T_{\mathrm{acc}}]\sim s^4/p\) (`verify_avg_v4.py`); §A.2
- [x] Prove unconditional first-moment bound \(\mathbb{E}_p[T_{\mathrm{acc}}]=O(s^5/p)\) via incidence identity + cyclotomic norms + Thorner–Zaman (§A.4) [THEOREM]
- [x] Weight-\(m\) incidence lemma + unconditional \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\) (§A.7) [THEOREM]
- [x] State precise dyadic-equidistribution conjecture for prime divisors of \(N(\alpha_\tau)\) (Conjecture A.5) with sharp-moment corollary + attack sketch (§A.5)
- [ ] Prove Conjecture A.5 (or the weaker \(O(s^m/\log X)\) upper bound of §A.5.2) → sharp \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^m/p)\) [CONJ → theorem]
- [x] Rigorous A.5.2 attack: \(S_\Omega/S_1\), orbit lemma, detection, CS bridge, BMS non-applicability; hybrid Thm A.5.2− via MRSS \(E^+\ll s^{49/20}L^{1/5}\) (saves \(s^{3/20}\) at TZ); isolated [OPEN] Lemma A.5.2\* on \(\sum\rho^2\)
- [x] MRSS+CS packaging: \(\sum\rho^2\ll s^{8.45}L^{1/5}/\log X\) (eff. \(\theta=1.85\)); moment beats A.4, dominated by A.5.2− at TZ
- [ ] Prove Conjecture A.5.3\* (large-prime avg gcd height) → beat A.5.2− [CONJ → theorem]
- [ ] Prove Lemma A.5.2\* with \(\theta=0\) (sharp) [OPEN]
- [x] Off-diagonal pair-vanishing attack \(m=4\): Lemmas A.5.3.1–5; Thm A.5.3− Off \(O(s^9/\log X)\); sanity `verify_pair_vanishing.py` (\(s=8,16,32\); avg \(\log D\) decreasing) — **no** \(\theta<2\) yet (§A.5.3)
- [x] Sparse-resultant / Sombra height lead for \(4\)-nomial pairs: stays Hadamard-order \(\log|R_v|=O(s)\) — does **not** unlock A.5.3\* (§A.5.3 calibration; Gómez-Pérez–Gutiérrez–Ibeas–Sevilla multiplicity cited for bookkeeping only)
- [x] Lemma A.5.3.8: (M4) = Myerson/Barber \(f(4,s)=4\sin^2(\pi/s)\) [FACT-L demotion of micro-conjecture]; (Λ) Bass \(\sigma_{\min}\) calibrated; polynomial Bass box; live [OPEN] multi-place \(\|c\|_\infty=O(1)\)
- [x] Lemma A.5.3.9: \(\ell^2\) form — novel gap isolated as \(\|\lambda(u)\|_2=O((|k|+1)\mathrm{polylog}\,s)\) for weight-4 resonance units
- [x] S1 multi-place shortcut obstructed: Lemma A.5.3.9− + `verify_small_places.py` / `multiplace_obstruction.md` (bulk \(\|\lambda(\alpha)\|_2=\Theta(\sqrt{s})\) even with \(O(1)\) Myerson dips)
- [ ] Prove \(\|\lambda(u)\|_2\) cancellation \(\Rightarrow\|c\|_\infty=O(1)\) \(\Rightarrow R(s)\ll s^{1.2+\varepsilon}\) [OPEN]
- [ ] Full Poisson: higher factorial moments; breakdown at \(s_m(p)=(m!\,p)^{1/(m-1)}\) [OPEN]
- [x] Align notation with ABF26 Def 4.3 (MCA) and interleaved \(\mathcal{C}^{\equiv m}\) (§1.1); Lean: `Agreement.lean` / `Code.lean`
- [x] Lean: exact energy identity in `Proxigap/EnergyIdentity.lean` — defs `E⁺`/`forcedFloor`/`T`/`T_acc`/`V₄`/`GenericStabilizer`; proved `T=T_triv+T_acc`, `|T_triv|=2s−3`, scaling `E⁺=s²+s·T`, forced floor, and boxed form under generic stabilizer (**0 `sorry`**)
- [ ] Peer-review venue (coding theory / crypto foundations) → ePrint timestamp → email proximityprize@ethereum.org

---

## 8. Reproducibility

All computations: `notes/reproduce.py` (entropy tables, energies, relation counts, birthday tests, V₄/V₆ enumerations; pure Python / NumPy / mpmath, no network; \(\approx 3\) min), `notes/verify_avg_v4.py` (the §A ensemble average-case rate; \(\approx 2\) min), `notes/verify_birthday.py` (§3 birthday CIs + exact small-\(s\) coverage; \(\approx 6\) min), `notes/verify_A5_norms.py` (A.5 dyadic \(\Omega\)-mass; \(s\le32\)), and `notes/verify_pair_vanishing.py` (§A.5.3 off-diagonal gcd sanity; \(s=8,16\) only). ABF26 notation (§1.1) matches `Proxigap/Code.lean` (Defs 2.8–2.9, 2.11) and `Proxigap/Agreement.lean` (Defs 4.1, 4.3). Energy identity: `Proxigap/EnergyIdentity.lean`. Lab notebook: `proximity_prize_session_archive.md`. Corrected claims only: `proximity_prize_report.md`. Corpus index: `CORPUS.md`.

Lean: `Proxigap/EnergyIdentity.lean` formalizes the §4.1 identity (`E⁺`, forced floor, `T`/`T_acc`, projective `V₄`, boxed form under `GenericStabilizer`) with **0 `sorry`**; see checklist.

---

## References (minimal)

1. Arnon–Boneh–Fenzi, *Open Problems in List Decoding and Correlated Agreement*, ePrint **2026/680** (July 6, 2026 update).
2. Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for Reed–Solomon Codes*, ePrint **2025/2055**. Def 1.11, Conj 1.12, §1.4.3.
3. Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity*, ePrint **2026/782**. Lemma 1, Remark 5.
4. Crites–Stewart, *On RS Proximity Gaps Conjectures*, ePrint **2025/2046**.
5. Diamond–Gruen, *On the Distribution of the Distances of Random Words*, ePrint **2025/2010**.
6. Lam–Leung, vanishing sums of roots of unity (char‑0 classification).
