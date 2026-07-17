# Admissibility and the relation spectrum of STARK FFT primes

*Submission draft toward the Ethereum Proximity Prize (partial contribution).  
Target: peer-reviewable note → ePrint. Status tags: [FACT-C] = exact computation (`reproduce.py`); [FACT-L] = published; [DERIV] = derived here; [CONJ] = conjectured with evidence; [OPEN].  
Last calibrated against Arnon–Boneh–Fenzi ePrint 2026/680 (July 6, 2026 update) and Krachun–Kazanin–Haböck ePrint 2026/782.*

---

## Abstract

BCHKS (ePrint 2025/2055) reduce near-capacity proximity-gap failures over prime fields to an additive-combinatorial *admissibility* conjecture on multiplicative subgroups, and explicitly propose checking deployed primes by birthday collision of random ℓ-tuples. KKH (ePrint 2026/782) prove the needed sumset lower bound only for primes with \(p > s^{s/2}\) — a window that excludes every STARK FFT prime at the operative scales \(s \approx 64\text{–}256\).

We execute the BCHKS experiment on BabyBear and Goldilocks, prove an exact energy identity relating additive energy of \(\mu_s\) to projective vanishing 4-sums, and document a two-fluid law: cyclotomically forced (Lam–Leung) relations plus a Poisson gas of generic accidents with onset \(s_m(p) = \Theta\bigl((m!\,p)^{1/(m-1)}\bigr)\). Via an incidence identity between additive energy and prime divisors of cyclotomic norms, we **prove** an unconditional average-case bound \(\mathbb{E}_p[T_{\mathrm{acc}}(\mu_s)] = O(s^5/p)\) over primes \(p\equiv 1\pmod s\) (§A.4), and the same for every even weight \(m\): \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\) (§A.7) — certifying on average that only the condensate can reach the \(2^{-128}\) budget; the sharp \(O(s^m/p)\) (ensemble-observed at \(m=4,6\)) is isolated as Conjecture A.5 — dyadic-window equidistribution of the prime divisors of the cyclotomic norms \(N(\alpha_\tau)\). The data support empirical admissibility of \((\mathrm{BabyBear},\,{\sim}q,\,128)\) and Lam–Leung faithfulness through \(s = 2048\), with first weight-4 failure at BabyBear \(s = 4096\) matching the predicted onset. We state falsifiable forecasts for Goldilocks and a truncated-second-moment program for \(\ell^\infty\) fiber bounds.

This is a **partial** prize contribution: evidence and mechanism for BCHKS Conjecture 1.12 at cryptographic scales. It does **not** determine \(\delta^*\) for MCA or \(\Lambda(\mathcal{C}^{\equiv m})\); those remain open. KKH budget ceilings are already packaged in ABF26 Appendix C / §6.4 and are not claimed as new.

---

## 1. Prize context and what we do / do not claim

**Grand challenges** ([proximityprize.org](https://proximityprize.org/); ABF26): for smooth-domain RS codes at rates \(\rho \in \{1/2,1/4,1/8,1/16\}\) and \(\varepsilon^* = 2^{-128}\), determine the largest \(\delta^*\) with
\[
\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta^*)\le \varepsilon^*,
\qquad
\bigl|\Lambda(\mathcal{C}^{\equiv m},\delta^*)\bigr| \le \varepsilon^*\cdot|\mathbb{F}|.
\]

**Known window** (ABF26 Table 1; KKH26; DG25; CS25): Johnson \(\le \delta^* \le 1-\rho-\Theta(1/\log n)\). ABF26’s July update already tabulates concrete KKH / antipodal list lower bounds crossing \(2^{-128}\) near \(\delta^*\approx 0.492\) at \(\rho=1/2\).

| Claim | Status |
|---|---|
| Coset-cluster / KKH list ceiling packaging | **Not claimed** — ABF26 App. C / §6.4 |
| Coset template (Lemma A) | Rediscovery of BCHKS/KKH; confirms canonicity only |
| Empirical admissibility of BabyBear at \(b\in\{64,128,256\}\) | **Claimed** [FACT-C]; 95% \(S_{\mathrm{lo}}/p\ge 0.90\) |
| Exact identity \(E^+(\mu_s)=3s^2-3s+24s\cdot V_4\) | **Claimed** [FACT-C] |
| Poisson hierarchy \(V_m\sim\mathrm{Poisson}(s^{m-1}/(m!\,p))\) | **Claimed empirically** [FACT-C]; [CONJ] as a law |
| Unconditional average bound \(\mathbb{E}_p[T_{\mathrm{acc}}]=O(s^5/p)\) | **Claimed** [THEOREM, §A.4] |
| Weight-\(m\) bound \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^{m+1}/p)\) | **Claimed** [THEOREM, §A.7] |
| Sharp average \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=(1{+}o(1))s^m/p\) | [CONJ A.5, ensemble-anchored]; reduces to dyadic equidistribution of prime divisors of \(N(\alpha_\tau)\) |
| Condensate-truncated \(\ell^\infty\) fiber bounds | **Open** — stated program |
| Determining \(\delta^*\) (MCA / \(\mathcal{C}^{\equiv m}\)) | **Open** — out of scope for this note |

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

### 4.4 Falsifiable predictions

1. \(s_4(\mathrm{Goldilocks})\approx(24p)^{1/3}\approx 2^{22.9}\): Lam–Leung-exact at weight 4 through \(s=2^{22}\); first accidents at \(s=2^{23}\)–\(2^{24}\).
2. \(s_6(\mathrm{Goldilocks})\approx(720\cdot 2^{64})^{1/5}\approx 2^{14.7}\).
3. For any new FFT prime, onset table from \((m!\,p)^{1/(m-1)}\) in advance.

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
By Thorner–Zaman (PNT in APs, smooth modulus \(s\), valid for \(X\ge s^{12/5+\varepsilon}\)), \(\#\{p\equiv1(s):X<p\le2X\}\sim \tfrac{2X}{s\log X}\); dividing yields the claim. ∎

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

#### A.5.1 Attack sketch (not a proof)

What would suffice, and where standard tools stop:

1. **Large-sieve / bilinear forms.** Conjecture A.5 is an averaged statement \(\sum_{\tau}\sum_{X<p\le2X,\,p\equiv1(s)}v_p(N(\alpha_\tau))\). After removing the \(v_p\ge 2\) contribution (negligible: \(\sum_p(\log N)/p^2\ll s^m/X\)), it reduces to counting pairs \((\tau,p)\) with \(p\parallel N(\alpha_\tau)\). A large-sieve inequality for the sparse sequence of integers \(\{N(\alpha_\tau)\}\) in residue classes mod \(q\le Q\), or a bilinear estimate for \(\sum_\tau\sum_p\mathbf{1}_{p\mid N(\alpha_\tau)}\), would give the dyadic restriction. The obstruction is sparsity: only \(\le s^m\) integers, each of size up to \(m^{s/2}\), with massive algebraic dependence (many \(\tau\) yield associate or Galois-conjugate norms).

2. **Effective Chebotarev.** For fixed \(\tau\), \(p\mid N(\alpha_\tau)\) with \(p\equiv1\pmod s\) means some degree-one prime of \(\mathbb{Z}[\zeta_s]\) above \(p\) divides \(\alpha_\tau\), i.e. a Chebotarev condition in a ray class field (or in \(\mathbb{Q}(\zeta_s)(\sqrt[d]{\alpha_\tau})\) after clearing content). An effective Chebotarev error of size \(o\bigl(X/(\varphi(s)\log X)\bigr)\) uniformly for the \(\le s^m\) extensions of degree \(O(s)\) and discriminant \(\exp(O(s\log m))\) would sum to the main term. Lagarias–Odlyzko / Serre-type bounds require a zero-free region whose width depends on \(\log|\mathrm{disc}|\asymp s\log m\); at the theorem's threshold \(X\ge s^{12/5+\varepsilon}\) this is far past the unconditional range. GRH restores square-root cancellation per field but still leaves a union bound of size \(s^m\cdot\sqrt{X}\log(|\mathrm{disc}|X)\), which overwhelms \(\#\{p\equiv1(s)\}X\) unless \(m\) is tiny.

3. **Prime factors of sparse cyclotomic integers.** The family \(\{\alpha_\tau\}\) is a short linear form in roots of unity — close in spirit to results on prime factors of \(\Phi_n(a)\), aurifeuillian factorizations, and norm-form values. Existing theorems control either fixed degree and large height, or height \(X^{o(1)}\) with degree growing slowly; here degree \(\varphi(s)=s/2\) and height \(m^{O(1)}\) grow together with \(s=\Theta(\log X)\) in the cryptographic regime. No off-the-shelf theorem covers this diagonal.

4. **What is not needed.** Pointwise equidistribution for every \(\tau\) is stronger than necessary: the conjecture asks only for the \(\ell^1\) average over \(\tau\). Squarefree sieving and the contribution of \(p\le s^{O(1)}\) are routine. The ensemble (§A.2) already calibrates the main-term constant.

### A.6 Why this is the right first theorem

(i) The physics skeleton transfers intact (factorial moments + Fourier → character/divisor sums); (ii) the unconditional half needs only *standard* analytic number theory (cyclotomic norms + Thorner–Zaman), avoiding open equidistribution at \(s=p^{o(1)}\); (iii) the sharp half isolates a single, clean, ensemble-anchored arithmetic conjecture (Conjecture A.5). It does **not** pin \(\delta^*\); it makes rigorous (on average, up to the exponent) the condensate/gas mechanism on which the §5 fiber conjecture rests. Higher factorial moments (full Poisson, breakdown at \(s_m(p)=(m!\,p)^{1/(m-1)}\)) remain open, mirroring BCMN Part II.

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
- [ ] Prove Conjecture A.5 (or the weaker \(O(s^m/\log X)\) upper bound) → sharp \(\mathbb{E}_p[T_{\mathrm{acc}}^{(m)}]=O(s^m/p)\) [CONJ → theorem]
- [ ] Full Poisson: higher factorial moments; breakdown at \(s_m(p)=(m!\,p)^{1/(m-1)}\) [OPEN]
- [ ] Align notation with ABF26 Def 4.3 (MCA) and interleaved \(\mathcal{C}^{\equiv m}\)
- [x] Lean: exact energy identity in `Proxigap/EnergyIdentity.lean` — defs `E⁺`/`forcedFloor`/`T`/`T_acc`/`V₄`/`GenericStabilizer`; proved `T=T_triv+T_acc`, `|T_triv|=2s−3`, scaling `E⁺=s²+s·T`, forced floor, and boxed form under generic stabilizer (**0 `sorry`**)
- [ ] Peer-review venue (coding theory / crypto foundations) → ePrint timestamp → email proximityprize@ethereum.org

---

## 8. Reproducibility

All computations: `notes/reproduce.py` (entropy tables, energies, relation counts, birthday tests, V₄/V₆ enumerations; pure Python / NumPy / mpmath, no network; \(\approx 3\) min), `notes/verify_avg_v4.py` (the §A ensemble average-case rate; \(\approx 2\) min), and `notes/verify_birthday.py` (§3 birthday CIs + exact small-\(s\) coverage; \(\approx 6\) min). Lab notebook: `proximity_prize_session_archive.md`. Corrected claims only: `proximity_prize_report.md`.

Lean: `Proxigap/EnergyIdentity.lean` formalizes the §4.1 identity (`E⁺`, forced floor, `T`/`T_acc`, projective `V₄`, boxed form under `GenericStabilizer`) with **0 `sorry`**; see checklist.

---

## References (minimal)

1. Arnon–Boneh–Fenzi, *Open Problems in List Decoding and Correlated Agreement*, ePrint **2026/680** (July 6, 2026 update).
2. Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for Reed–Solomon Codes*, ePrint **2025/2055**. Def 1.11, Conj 1.12, §1.4.3.
3. Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity*, ePrint **2026/782**. Lemma 1, Remark 5.
4. Crites–Stewart, *On RS Proximity Gaps Conjectures*, ePrint **2025/2046**.
5. Diamond–Gruen, *On the Distribution of the Distances of Random Words*, ePrint **2025/2010**.
6. Lam–Leung, vanishing sums of roots of unity (char‑0 classification).
