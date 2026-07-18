# Attack note: \(N_t\) — coset form + FRI weakening

*2026-07-18. Operative plan after primer §11. Not a theorem.  
Parents: [primer_approach_680.md](primer_approach_680.md), [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md), [`../bridging_lemma.md`](../bridging_lemma.md), [`../lines_above_johnson.md`](../lines_above_johnson.md), [cluster_count_Nt.md](cluster_count_Nt.md).*

**North star.** Prove (or FRI-weaken) the subfield-aware cluster bound:

\[
N_t
\;\le\;
\mathrm{poly}(n)\cdot\max\bigl(1,\,\max_B A_B(t)\bigr),
\qquad
A_B(t)=\binom{n-|Z|}{t}\,|B|^{k+1-t}.
\]

Band: \(\delta\in\bigl(J(\delta_{\min}),\,\delta_{\min}-\Omega(1/\log n)\bigr)\), \(t\in(k,a_0-|Z|-1]\), non-degenerate lines.  
**Do not use** Weil / Li–Wan / deep-hole as main lemmas (\(\sqrt{q}\) vacuous past annealed cutoff at \(q=p^6\)).

**Primary this week = A2 constant-rate high-band / \(W>\tau\).** B11–B22 scaffolding demoted
(B22 closes bounded-\(k\) \(W=2\) only). Canonical: [`../objects.md`](../objects.md) § Prize focus.

---

## Dual tracks

| Track | Hypothesis class | Payoff if closed | Priority this week |
|---|---|---|---|
| **A** — worst-case coset | All non-deg. \(f_2\) on smooth \(\mathcal L\) | MCA via B3 + 680 Thm 4.22 | **A2** constant-rate high-band + \(W>\tau\) |
| **B** — FRI fold lines | \(f_1=r_e\), \(f_2=r_o\) only | Line-annealed / round soundness | Parallel if A2 stalls; \(e_2\) dial done |

Pivot rule: A1+ failed as B4–B5 corollary → do **not** wait on few-\(\gamma\); attack coset count (A2). Run B only as FRI fallback / fold specialize.

---

## Track A — coset form (attack surface)

### A.0 Restatement

Let \(D=\mathrm{RS}[\mathbb F,\mathcal L,k]+\langle f_2\rangle\) (dimension \(\le k+1\)). After translating so the line is centered and restricting to \(\mathcal L\setminus Z\),

\[
N_t
\;=\;
\#\{\text{vectors of weight }\le n-t\text{ in one fixed coset of }D\}.
\]

Equivalently: codewords \(c\) whose ratio word \(R_c=(c-f_1)/f_2\) on \(\mathcal L\setminus Z\) has a level set of size \(\ge t\).

**Invariant that matters above Johnson:** excess agreement \(e_2:=m_2-k\) of \(f_2\) with \(\mathcal C\) (random: \(e_2=O(\log_q n)\); large \(e_2\) = near-generator).

### Target lemmas (prove in order)

**Lemma A1 (collision ⇒ few challenges).** — *split; see §A.1*

| Form | Status | Statement |
|---|---|---|
| **A1− (B4 concentration)** | **[THEOREM]** = B4(ii) | If \(2t-(n-|Z|)>m_2\), then \(\lvert\Gamma\rvert\le 1\) and \(N_t\le\lvert\Lambda(\mathcal C,1-t/n,f_1+\gamma^*f_2)\rvert\). Regime: \(t>(n-|Z|+m_2)/2\), i.e. **below half-distance** \(\delta<(1-\rho)/2\) when \(m_2\ge k\) — **empty above Johnson**. |
| **A1∘ (intersection packing)** | **[THEOREM, elementary]** | If \(t\ge m_2+1\) and \(\Gamma\) carries pairwise \(t\)-clusters, then \(\lvert\Gamma\rvert\le\binom{n-|Z|}{m_2+1}/\binom{t}{m_2+1}\). (Each \((m_2+1)\)-set sits in at most one cluster set by B4(i).) |
| **A1+ (poly \(\lvert\Gamma\rvert\) in prize band)** | **[OBSTRUCTED by B4–B5 alone]** | Hoped: \(e_2=O(\log_q n)\) and \(t>k+\omega(\log n)\) \(\Rightarrow\lvert\Gamma\rvert\le\mathrm{poly}(n)\). **False as a corollary of B4–B5** in the annealed-cutoff window — see §A.1. |

*Consequence if A1+ held:* \(N_t\le\lvert\Gamma\rvert\cdot\lvert\Lambda(\mathcal C,1-t/n)\rvert\). Need a new ingredient (beyond B4–B5) for A1+, or abandon “few \(\gamma\)” and attack the coset count directly (A2).

**Lemma A2 (gas emptiness past cutoff).** [OPEN] — **primary Track A** — outline §A.2  
For \(e_2\) small and \(A_{\mathbb F}(t)\ll 1\): the sporadic (non-family) contribution to the low-weight coset count is \(\le\mathrm{poly}(n)\). Structured mass absorbed into \(\max_B A_B\).

**Lemma A3 (subfield absorption).** [OPEN — packaging]  
Every known structured excess (base-field condensate, antipodal floors) is \(\le\mathrm{poly}(n)\cdot A_B(t)\) for some intermediate \(B\). Domination (B7) + audited floors already force the \(\max_B\); this lemma is the matching upper direction for those sectors only.

### A.1 Quantified A1 — proof attempt log (2026-07-18)

**Setup.** \(\Gamma:=\{\gamma:\exists\,c\text{ with }\mathrm{spor}_\gamma(c)\ge t\}\) (challenges carrying a \(t\)-cluster). \(M:=n-|Z|\), \(m_2=k+e_2\).

**What works (A1−).** B4(ii): if \(2t-M>m_2\) then any two \(t\)-clusters share \(>m_2\) points, impossible at distinct \(\gamma\), so \(\lvert\Gamma\rvert\le 1\). With \(m_2\ge k\) this forces \(\delta<(1-\rho)/2\) at the top of the window — already recorded in `bridging_lemma.md`. **No above-Johnson content.**

**What works (A1∘).** Pick one agreement set \(S_\gamma\) per \(\gamma\in\Gamma\). B4(i) \(\Rightarrow\) pairwise \(\lvert S_i\cap S_j\rvert\le m_2\). Hence each \((m_2+1)\)-subset of \(\mathcal L\setminus Z\) lies in at most one \(S_\gamma\), and
\[
\lvert\Gamma\rvert\cdot\binom{t}{m_2+1}\;\le\;\binom{M}{m_2+1}.
\]

**Where A1+ fails.** Prize mid-window: \(Z\approx 0\), \(\rho=1/2\), \(e_2=O(\log_q n)\) so \(m_2\approx k\), and \(t\) only slightly above \(k\) (annealed cutoff at large \(q=p^6\)). Then:
1. \(2t-M\approx 2k-n\le 0<m_2\) — A1− does not fire.
2. A1∘ gives \(\lvert\Gamma\rvert\le\binom{n}{k+1}/\binom{t}{k+1}\), which at \(n=2^{10}\) is \(\sim 2^{1000}\) near annealed and still \(\sim 2^{400}\) at Johnson agreement \(t\approx n\sqrt{\rho}\); becomes \(\mathrm{poly}(n)\) only for \(t\gtrsim 0.91\,n\), **after** A1− already gives \(\lvert\Gamma\rvert\le 1\) (\(t>0.75\,n\)).
3. B5 family-free bound \(N_t\le 2\binom{M}{k}/\binom{t}{k}\) is likewise exponential in the mid-window; it constrains *design shape*, not \(\lvert\Gamma\rvert=\mathrm{poly}\).

**Verdict.** Strong A1+ is **not** an elementary corollary of B4–B5 in the band that matters. Surviving Track A content of rigidity: sporadic clusters form an **almost-design** of pairwise \(\le m_2\)-intersecting \(t\)-sets, each \(k\)-set in at most two challenges (B5). That is input to A2, not a reduction to “few lists.”

**Pivot.** Primary math target → **Lemma A2** (coset gas). Parallel empirics → **Track B** (\(e_2\) dial on fold lines). Revisit A1+ only with a new ingredient (e.g. syndrome / RS locator constraints stronger than intersection size).

### A.2 Lemma A2 outline — locator / syndrome route (2026-07-18)

*Goal:* replace “few \(\gamma\)” by an exact count of **singleton-\(\gamma\) agreement sets**, then bound that count by annealed (subfield-aware).

#### A2.0 Affine syndrome system [elementary — to write cleanly]

Fix \(T\subseteq\mathcal L\setminus Z\) with \(\lvert T\rvert=t>k\). For \(\gamma\in\mathbb F\), the word \(g_\gamma:=f_1+\gamma f_2\) agrees with some \(c\in\mathcal C\) on all of \(T\) iff the **excess syndromes** of \(g_\gamma|_T\) vanish (Merge Lemma / Prony–Hankel dictionary in `descent_certificate_roadmap.md` §1: \(t-k\) linear conditions).

Those conditions are **affine in \(\gamma\)**:
\[
\mathrm{Syn}_j(g_\gamma|_T)
\;=\;
\mathrm{Syn}_j(f_1|_T)+\gamma\,\mathrm{Syn}_j(f_2|_T),
\qquad j=0,\ldots,t-k-1.
\]
Write \(A_T+\gamma B_T=0\) in \(\mathbb F^{t-k}\). Then exactly one of:

| Case | Meaning | Role in \(N_t\) |
|---|---|---|
| \(B_T=0\) and \(A_T=0\) | every \(\gamma\) works | **family / Inv** — both \(f_1,f_2\) look like codewords on \(T\); large \(m_2\) |
| \(B_T=0\) and \(A_T\neq 0\) | no \(\gamma\) | empty |
| \(B_T\neq 0\) | at most one \(\gamma\) | **sporadic candidate** |

**Definition.** \(\mathcal T_{\mathrm{spor}}:=\{T:\lvert T\rvert=t,\; B_T\neq 0,\;\exists!\gamma\text{ with }A_T+\gamma B_T=0\}\).  
Crude: \(N_t^{\mathrm{spor}}\lesssim\lvert\mathcal T_{\mathrm{spor}}\rvert\) (repair overcount in A2.d).

#### A2.1 Annealed recovery [sanity]

Random \(f_1,f_2\): \(\Pr[T\in\mathcal T_{\mathrm{spor}}]\asymp q^{-(t-k)}\) (one free \(\gamma\), \(t-k\) constraints) \(\times\binom{M}{t}\) recovers \(A_{\mathbb F}(t)\). B8 already gives half-quenched \(\mathbb E_{f_2}[N_t]\le A(t)\). A2 = quenched both words, small \(e_2\).

#### A2.2 Candidate lemmas

**A2.a (exclude all-\(\gamma\) / multi-\(\gamma\) supports).** **[THEOREM, elementary]**  
If two distinct challenges \(\gamma_1\neq\gamma_2\) each admit a codeword agreeing with \(f_1+\gamma_i f_2\) on the same \(T\subseteq\mathcal L\setminus Z\), then \(u:=(\gamma_1-\gamma_2)^{-1}(c_1-c_2)\in\mathcal C\) agrees with \(f_2\) on \(T\), so \(\lvert T\rvert\le m_2=k+e_2\).  
**Corollary.** For \(t>m_2\), every \(T\) of size \(t\) has \(\lvert\{\gamma:\exists c\text{ agreeing on }T\}\rvert\in\{0,1\}\). Family / multi-\(\gamma\) contamination is empty in that window.  
*Note.* Same slope extraction as B4(i), applied to a common \(T\) rather than to \(S_1\cap S_2\). Verified exhaustively: `experiments/verify_A2a.py` (\(p=17\), \(n=8\), \(k=2\); random / planted / codeword \(f_2\), all \(T\) with \(t>m_2\)).

**A2.b (rank for \(t>m_2\)).** **[THEOREM, elementary]**  
For every \(T\subseteq\mathcal L\setminus Z\) with \(\lvert T\rvert=t>m_2\), the \((k+1)\)-column matrix \(\bigl[\mathrm{Vandermonde}_{T,k}\ \big|\ f_2|_T\bigr]\) has full rank \(k+1\) (else \(f_2|_T\) lies in the RS span on \(T\), so \(\lvert T\rvert\le m_2\)). Hence the pencil for \((P,\gamma)\) is never underdetermined on such \(T\): solutions are empty or unique. (Matches A2.a.)

**A2.c− (weak quenched bound).** **[THEOREM]** = B11  
For \(t>m_2\): \(N_t\le\binom{M}{t}=A_{\mathbb F}(t)\cdot q^{t-k-1}\).

**A2.c seed (improved).** **[THEOREM]** B12 (\(e_2=0\)) / **B13** (general \(e_2\), seed size \(m_2+1\))  
\[
N_t\;\le\;\frac{\binom{M}{m_2+1}}{\binom{t}{m_2+1}}\quad(t>m_2).
\]

**A2.c / B14–B19.** [PARTIAL]  
Closed slices for \(t\ge k+2\): meets code (B14.i, \(N_t=1\)); \(W=1\) (B16, \(\le1\));
\(W\ge d-1\) (B17, \(=0\)); unique-decoding large \(t\) (B18); \(W=d-2\Rightarrow N_t=0\)
for \(t\ge k+3\) (B19). MDS: B15.  
**Open:** \(\sum_{w\le n-t}B_w\) for \(2\le W\le d-2\) past annealed cutoff.

#### A2.3 Status / next

| Item | Status |
|---|---|
| B11–B22 | **[THEOREM]** (B22: \(W=2\Rightarrow N_{k+2}\le 1+\binom{n-2}{k-1}\)) |
| Constant-rate high-band; \(W>\tau\) | **[OPEN]** — true remaining kernel |
| A3 / B1 | open |

**Next:** upgrade B22 to \(n^{O(1)}\) at \(\rho=\Theta(1)\), or attack \(W>\tau\); FRI-specialize uses B22 as-is for small \(k\).

### A.2.4 Census / B22 log (2026-07-18)

Scripts: `midW_coset_census.py`, `leader_genericity_census.py`, `verify_B21.py`, `verify_B22.py`.

**B22:** proved \(B_{d-2}\le\binom{n-2}{k-1}\) for \(W=2\); verified on \((13,8,1)\),(17,8,2),(19,9,2).
Empiric \(B_{d-2}\le 3\) ≪ binomial. Closes annealed-edge \(W=2\) for **bounded \(k\)** only.

### This week (A)

1. ~~B21–B22~~ **done** (spectrum + bounded-\(k\) high band).
2. **Next:** constant-rate high-band or \(W>\tau\).
3. Track B may cite B22 directly for fold lines with small \(k\).

---

## Track B — FRI / crypto weakening

*Pedagogy / why this is legitimate:* [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md) §7.

### B.0 Restriction

Only lines with \(f_1=r_e\), \(f_2=r_o\) for a committed word \(r\) on smooth even-order \(\mathcal L\) (dichotomy Thm 2 / fold factorization). Persistent sector = antipodal-symmetry locus of \(r\). Sporadic = gas.

**Dial:** large \(e_2\) for \(f_2=r_o\) = proximity of the odd part one fold down → descent induction (`descent_certificate_roadmap.md`), not a closed case by itself.

### Target lemmas

**Lemma B1 (fold-line gas).** [OPEN]  
On FRI lines with \(e_2=O(\log_q n)\), sporadic \(N_t\le\mathrm{poly}(n)\cdot\max_B A_B(t)\) in the prize band.  
*Weaker acceptable:* line-annealed \(\varepsilon_{\mathrm{ll}}=O(1)/q\) for modest \(T\).  
*Route:* specialize A2.0–A2.a to \(f_2=r_o\); feed rung.

**Lemma B2 (descent step).** [OPEN] — sketch §B.2  
If the odd part is \(\delta'\)-far from \(\mathcal C\) one level down, then \(e_2\) small enough for B1; if close, charge structured list to the child rung certificate.

**Lemma B3 (planting quietness under fold).** [EMPIRICAL → theorem]  
A plant at one \(\gamma^*\) does not elevate \(N_t\) at other challenges on fold lines (census F1).

### B.2 Descent sketch (rung ↔ \(e_2\))

From `rung_theorem.md`: \(\mathrm{agr}_n(c,r)=2\,\mathrm{agr}^{(2)}+S\) for \(c\leftrightarrow(q_0,q_1)\), \(r\leftrightarrow(r_e,r_o)\).

**Link.** \(m_2=\max\mathrm{agr}(r_o,u)\) on the child domain \(\Rightarrow e_2=m_2-k_{\mathrm{child}}\).

- \(r_o\) **\(\delta'\)-far** \(\Rightarrow e_2\) small \(\Rightarrow\) B1 hypothesis.
- \(r_o\) **close** \(\Rightarrow\) some \(q_1^*\) near \(r_o\); charge parent mass to child \(\Lambda(\mathcal C_{n/2},\delta',r_o)\), not sporadic \(N_t\).

```
parent (r_e, r_o) --γ--> clusters
        |                    |
      rung               dichotomy
        v                    v
  agr(r_o, ·)          persistent | sporadic
        |                    |          |
   large e2? --yes--> child Λ         A2/B1 gas
             --no---> e2 small → B1
```

**Gap.** Quantify \(\delta'\)-far \(\Rightarrow e_2=O(\log_q n)\) at child rate; show sporadic parent clusters cannot hide child-proximity.

### This week (B)

1. ~~\(e_2\) dial census~~ **done** (E4).
2. ~~B2 sketch~~ **done** (§B.2).
3. Larger \(n\) toy — defer until A2.b needs scale.
4. **Next (parallel):** after A2.a, specialize to fold lines (B1).

### B.1 E4 census log (2026-07-18)

`experiments/two_tier_census.py` E4 — mean extension-family counts over 5 draws, \(\mathbb F_{289}/\mathbb F_{17}\), \(n=16\), \(k=3\):

| mode | \(e_2\) | \(t=5\) | \(t=6\) | \(t=7\) |
|---|---|---|---|---|
| random | 2.6 | 0.0 | 0.0 | 0.0 |
| err8 | 5.0 | 0.2 | 0.0 | 0.0 |
| err6 | 7.0 | 1.0 | 0.2 | 0.0 |
| err4 | 9.0 | 1.6 | 0.2 | 0.0 |
| err3 | 10.0 | 2.6 | 0.0 | 0.0 |
| err2 | 11.0 | 4.0 | 0.2 | 0.0 |
| err1 | 12.0 | 5.6 | 0.0 | 0.0 |
| err0 (codeword) | 13.0 | 9.2 | 1.6 | 0.0 |

**Reading.** Monotone rise of \(t=5\) families with \(e_2\); random/\(e_2\approx 3\) silent past extension cutoff; pure-codeword \(f_2\) activates \(t=6\) at \(O(1)\) (still \(\ll A_B(6)\approx 28\)). Supports Lemma B1’s small-\(e_2\) hypothesis and the descent dial (large \(e_2\) ⇒ charge child list). No kill of \(\max_B A_B\).

---

## Shared kill / success criteria

| Outcome | Action |
|---|---|
| A1+ via new ingredient | Pivot effort to list-at-\(1-t/n\) on those words; MCA package via B3 |
| A1+ obstructed (done: B4–B5 alone) | Documented §A.1; primary → A2 mid-\(W\) |
| A2.a / B11–B21 spectrum slices proved (done) | **Demoted scaffolding**; open = high-band \(B_*\) + \(W>\tau\) |
| Mid-\(W\) \(N_t\) / A2 closed | Draft MCA package via B3 + 680 Thm 4.22 |
| A2 stalls; B1 fold-line closed | Draft **FRI-weakened** note (say so explicitly) |
| Leader-genericity census: non-aligned \(Z_v\) annealed | Closes primary persistent half |
| Census finds \(N_t\gg\max_B A_B\) on a fold line | **Kill** the annealed conjecture in that form; revise subfield max or window |

---

## Explicit non-goals (this sprint)

- Calibrating \(c\approx 0.68\) in the \(c/\log n\) law.
- Expanding the primer further.
- Weil / full-field distance-distribution proofs.
- Lean formalization of the open kernel.
- Curve-cluster (\(N_t\) for \(\ell>2\) generators) — only after lines.
- More Bonneau / MDS edge cases (\(W=1\), \(W\ge d-1\), unique-decoding strip) unless they yield a mid-\(W\) idea.
- Aligned-\(Z\) / C.6 examples (settled); sparse-root transfers on leaders.
- Elevating the certification game to a third equal open problem.
- Rung↔line weld / \(\varepsilon_{ll}\) unification unless FRI is the chosen submission path.

---

## Pointers

| Need | Where |
|---|---|
| Definitions / dichotomy | `../dichotomy_lemma.md` |
| B1–B7 bridge, \(e_2\), domination | `../bridging_lemma.md` |
| Conjecture statement | `primer_approach_680.md` §11.3 |
| Coset / MDS / Track B primer | `coset_Nt_geometry_primer.md` |
| Lit dead ends | `cluster_count_Nt.md` |
| Experiments | `../experiments/cluster_census.py`, `../experiments/two_tier_census.py` |
| Descent scaffolding | `descent_certificate_roadmap.md` |
