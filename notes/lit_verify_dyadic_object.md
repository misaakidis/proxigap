# Literature verification: dyadic-tree census / two-word rung identity

**Scope.** Verification/discovery only — no proofs. Tags: `[VERIFIED: source+thm]`, `[PLAUSIBLE: needs check]`, `[NOT FOUND]`, `[REFUTED]`.
**Date.** 2026-07-17. **Local context.** `descent_certificate_roadmap.md` §2 / §4.5; `verify_rung32.py`, `verify_rung2w.py`, `verify_rung_curve.py`; rs-mca Paper B `thm:descent` / inverse-quotient (unsafe side).
**Dead ends (not re-walked).** Averaged-over-\(p\) subgroup energy; popular-prime savings; sparse-resultant heights; 2-param Zsigmondy; house≤4 classifications; BMS sparse-moduli sieve (already in `lit_verify_A536_deep_research.md` / `lit_verify_resonance_privacy.md`).
**R2 scope.** Only the three named scripts; `verify_rung_transition.py` out of FACT-C (status line only).

---

## Bottom line (verdict first)

**Neither headline kills the object.**

1. **Q1 — no prior art for the exact census identity.** FRI / BCIKS / Haböck / STIR / WHIR fold by even/odd (or \(a_i\)-way) splitting and bound agreement *in probability over random folding challenges*. No paper supplies a deterministic, per-received-word list/census identity with the \(S\)-sector accounted. Closest neighbours: the FRI fold itself; rs-mca `thm:descent` (unsafe dyadic descent / error-one at dyadic slack). **`[NOT FOUND]` for our identity.**
2. **Q3 — Masser–Zannier Pell-at-torsion finiteness exists, but does not apply.** Theorem P1 / Barroero–Capuano Thm 1.3 give finiteness of specializations \(t\) for which \(A^2-DB^2=F\) is solvable in \(\mathbb{C}[X]\). Our \(S\)-sector is a *fixed* \((A,B)\) vanishing of \(A^2-yB^2\) on many points of \(\mu_{n/2}\subset\mathbb{F}_p^\times\) — different object, different field, different question. **No usable theorem for subcritical \(S\)-emptiness.**

**What is new (narrow, as roadmap §4.5(ii) already said):** the *safe-side exact* two-word census
\[
\Lambda_a(n,m;r)=\#\bigl\{(q_0,q_1):\;2\,\mathrm{agr}^{(2)}((q_0,q_1),(r_e,r_o))+S\ge a\bigr\}
\]
with \(S\) the norm-form sector, verified digit-exact `[FACT-C]`, plus subcritical curve emptiness two rungs deep. Load-bearing faces: tree census / exact rung; Kummer/\(S\)/Pell for certificates. GREM: decorative (R3).

---

## Q1 — Novelty audit (FRI / proximity gaps / folded RS)

### Target
An exact, deterministic, per-received-word list/census decomposition across the even/odd fold (not probabilistic agreement preservation over folding challenges).

### Search coverage
BBHR FRI (ICALP 2018 / Dagstuhl LIPIcs); BCIKS proximity gaps (ePrint 2020/654, J. ACM); Haböck FRI survey (ePrint 2022/1216); DEEP-FRI; STIR (ePrint 2024/390); WHIR / mutual correlated agreement; folded-RS literature; rs-mca Paper B `thm:descent`.

### Closest statements (quoted)

**`[VERIFIED: Haböck ePrint 2022/1216 §3.1]`** — FRI fold is a *random* linear combination of even/odd parts:
> “For \(a_i=2\) this is the decomposition into odd and even parts. The verifier samples a random challenge \(\lambda_i\leftarrow\$\mathbb{F}\), sends it to the prover, which in turn responds with the linear combination \(p_i(Y)=F_0(Y)+\lambda_i\cdot F_1(Y)+\cdots\).”

**`[VERIFIED: BCIKS ePrint 2020/654 abstract / Thm 1.2]`** — proximity gaps are about affine spaces, not per-word census:
> “if \(\delta\) is smaller than half the minimal distance of an RS code \(V\subset\mathbb{F}_q^n\), every affine space is either entirely \(\delta\)-close to the code, or alternatively at most an \((n/q)\)-fraction of it is \(\delta\)-close to the code.”

**`[VERIFIED: simplified FRI soundness ePrint 2025/1993 Lem. 5.1]`** — folding preserves agreement *with high probability over the challenge*:
> “Lemma 5.1 (Folding preserves agreement set). … except with small probability over \(r\), for all large enough sets \(S_m\) on which the folded function agrees with the code, the original function agrees on \(S\) with its code.”

**`[VERIFIED: rs-mca Paper B / `slackMCA_v4.tex` Thm `thm:descent`]`** — unsafe-side dyadic descent (error one at dyadic slack), *not* a safe list census:
> “Dyadic descent: error one at every dyadic slack, DSH grade… Consequently \(\{e_t(A):|A|=\ell,\,e_1(A)=\cdots=e_{t-1}(A)=0\}\supseteq -(\ell/t)^{\wedge}(Q^t)\). … the monomial slack-\(t\) line has \(\mathrm{emca}(\mathrm{RS}[\mathbb{F}_p,D,k],1-\rho-t/N)=1\).”

### Verdict `[NOT FOUND]`
No paper states a deterministic identity equating \(\Lambda_a(n,m;r)\) to an interleaved census plus an explicit \(S\)-sector at fixed \(r\). The even/odd split is the FRI fold; the *census accounting with \(S\)* is not in the folding-soundness literature.

**Changes our claims?** No priority claim for the fold itself. Novelty of the *exact safe-side census identity* survives this pass — still `[OPEN]` only in the sense that future papers could appear; none found here.

---

## Q2 — Interleaved RS list bounds (worst-case)

### Target
Worst-case (not probabilistic) list-size / decoding-radius results usable in per-rung safe certificates, especially anything above Johnson.

### Findings

**`[VERIFIED: Bleichenbacher–Kiayias–Yung, ICALP 2003 / TCS 2007]`** — probabilistic unique decoding for interleaved RS over the \(Q\)-ary symmetric channel up to fraction \(\frac{r}{r+1}(1-\kappa)\) of errors (interleaving order \(r\)), with failure probability \(O(1/q)\) (later sharpened to \(O(1/q)\) independent of \(n\)). *Not* a worst-case list bound.

**`[VERIFIED: Schmidt–Sidorenko–Bossert, IEEE TIT 2009; arXiv:1006.1658]`** — collaborative / virtual-extension decoding beyond half distance; linked to a modified Guruswami–Sudan interpolation. Radius matches Sudan-type regimes for low rate; failure probability analysis for unique decoding — still not a worst-case list-size theorem above Johnson for arbitrary words.

**`[VERIFIED as adjacent: Coppersmith–Sudan STOC 2003]`** — reconstructing curves in higher-dimensional space from noisy data (curve list decoding). Adjacent to our norm-form sector shape, but not an interleaved RS list bound on \(\mu_n\).

**`[VERIFIED: rs-mca L2 / blueprint]`** — in-corpus open problem: sharp interleaved-list constants near capacity remain open; current safe certificates use Johnson / pair-list packaging.

### Verdict
**`[NOT FOUND]`** for a worst-case interleaved list bound *above Johnson* that plugs into safe-side per-rung certificates. Probabilistic / collaborative radii above half-distance exist but do not transfer to our quenched \(\Lambda_a\) ledger.

**Changes our claims/exponents?** No import that shrinks \(U(a_0+1)\). Descent target being 2-interleaved RS is notation-aligned with ABF Def 2.9 / rs-mca L2, not a bound upgrade.

---

## Q3 — \(S\)-sector as polynomial Pell / Masser–Zannier

### Target
Finiteness/classification for “Pell-type conditions at many roots of unity” proving subcritical \(S\)-emptiness.

### Exact statements

**`[VERIFIED: Masser–Zannier, JEMS 17 (2015), Thm P1]`** (ePrint/EMS; DOI 10.4171/jems/560):
> “There are at most finitely many complex \(t\) for which there exist \(A\) and \(B\neq 0\) in \(\mathbb{C}[X]\) with \(A^2-DB^2=1\) for \(D=X^6+X+t\).”

**`[VERIFIED: Barroero–Capuano, arXiv:1801.02885 Thm 1.3]`**:
> “Assume that \(D\) is squarefree and has even degree at least 6 and that \(J_D\) contains no one-dimensional abelian subvariety over \(\overline{K}\). Then, if the equation \(A^2-DB^2=F\) does not have a non-trivial solution in \(\overline{K}[X]\), there are at most finitely many \(s_0\in S(\mathbb{C})\) such that the specialized equation \(A^2-D_{s_0}B^2=F_{s_0}\) has a solution \(A,B\in\mathbb{C}[X]\), \(B\neq 0\).”

**Classical link `[VERIFIED as background]`.** Solvability of \(A^2-DB^2=1\) over \(K[X]\) iff \(\infty^+-\infty^-\) is torsion on \(\mathrm{Jac}(y^2=D)\) (Abel / Chebyshev; stated in Masser–Zannier Acta 2020 and JEMS 2015 §10).

### Transfer check — does this kill our \(S\)-sector?
Our condition: for fixed \(A=q_0-r_e\), \(B=q_1-r_o\) over \(\mathbb{F}_p\), count
\[
S=\#\{y\in\mu_{n/2}:A(y)^2=y\,B(y)^2,\,(A,B)\ne0\}.
\]
MZ/BC concern: for *varying* \(D\) in a one-parameter family over \(\mathbb{C}\), finiteness of specializations where a global polynomial solution exists.

| Axis | Masser–Zannier / BC | Our \(S\)-sector |
|---|---|---|
| Field | \(\mathbb{C}(t)\) / \(\mathbb{C}\) | \(\mathbb{F}_p\) |
| Variable | specialization \(t\) | points \(y\in\mu_{n/2}\) |
| Equation | \(A^2-DB^2=F\) solvable in \(K[X]\) | \(A(y)^2=y B(y)^2\) at many \(y\) |
| Output | finiteness of bad \(t\) | emptiness / size of level set |

**Verdict `[NOT FOUND]` as usable input** for subcritical \(S\)-emptiness (and **`[VERIFIED]`** that the classical theorems exist but address a different question). Conditional analogies (unlikely intersections for torsion on Jacobians of \(A^2-yB^2=0\)) are `[PLAUSIBLE: needs check]` only as motivational pointers — no theorem found that counts roots of unity.

**Changes our claims?** No. Subcritical emptiness remains empirical `[FACT-C]` + certificate work item.

---

## Q4 — Kummer 2-towers / squaring dynamics on \(\mu_{2^v}\)

### Findings

**`[VERIFIED: Vasiga–Shallit, Discrete Math. 2003]`** (PDF `cs.uwaterloo.ca/~shallit/Papers/vas.pdf`):
> “Theorem 1. Let \(p\) be an odd prime… \(g:x\mapsto x^2\). If \(t(x)\) is the length of the tail… and \(\ell(x)\) the length of the cycle… then \(t(x)=v_2(\mathrm{ord}_p x)\) and \(\ell(x)=\mathrm{ord}_\ell 2\), where \(\mathrm{ord}_p x=2^e\cdot\ell\) with \(\ell\) odd.”
> “Corollary 3… For each positive integer divisor \(d\) of \(\ell\), \(G_{x\mapsto x^2}\) contains \(\varphi(d)/(\mathrm{ord}_d 2)\) cycles of length \(\mathrm{ord}_d 2\). … on each element in these cycles there hang reversed complete binary trees of height \(v_2(p-1)\).”

So tower depth / tree height is controlled by \(v_2(p-1)\) — exactly the gating quantity in the roadmap’s condensate prediction.

**`[PLAUSIBLE: analogy only]`** to §A.5.3 resonance / Bass-word structure: same Kummer filtration of \(\mathbb{F}_p^\times\), but Bass-box / cyclotomic-norm statements are about integer Galois modules, not about the \(S\)-sector count. Tag as **analogy**, not theorem transfer.

**Changes our claims?** Supports the \(v_2(p-1)\) gating language; does not prove curve emptiness.

---

## Q5 — Stat-mech / GREM with deterministic disorder

### Search coverage
Sourlas (Nature 1989; EPL 1994); Nishimori / Kabashima–Saad; Derrida GREM (J. Phys. Lett. 1985); Bovier–Kurkova; Merhav arXiv:0712.4209 (GREM ↔ hierarchical *random* code ensembles).

### Exact neighbour

**`[VERIFIED: Merhav arXiv:0712.4209 abstract]`**:
> “The generalized REM (GREM) extends the REM in that it introduces correlations between energy levels in an hierarchical structure. In this paper, we explore some analogies between the behavior of the GREM and that of *code ensembles which have parallel hierarchical structures*.”

Disorder is **random** (drawn codebooks / i.i.d. energy components on tree branches). Corpus primer (`physics_primer_rem_two_fluid.md`) uses **REM / local REM**, not GREM.

### Verdict `[NOT FOUND]`
No work found mapping **arithmetic / deterministic** hierarchical disorder (or RS/algebraic codes, not LDPC) onto GREM with a free-energy formula usable for worst-case level sets of \(\Lambda_a(r)\).

**Changes our claims?** Demote GREM face to decorative (see R3).

---

## Q6 — Tree recursions / transfer operators

### Findings

**`[VERIFIED: Evans–Kenyon–Peres–Schulman, Ann. Appl. Probab. 10 (2000)]`**:
> “For general infinite trees, we establish a sharp threshold: the probability of correct reconstruction tends to \(1/2\) as \(n\to\infty\) if \((1-2\varepsilon)^2<p_c(T)\), but the reconstruction probability stays bounded away from \(1/2\) if the opposite inequality holds.”

Broadcasting / Ising reconstruction on trees — probabilistic root recovery, not worst-case census level sets over words.

### Verdict `[NOT FOUND]`
No importable transfer-matrix formalism that computes worst-case level sets \(\Lambda_a(r)\) on the dyadic quotient tree. Our weighted census recursion is self-similar FFT decimation; EKPS-style machinery does not transfer.

**Changes our claims?** No.

---

## R1 — Independent re-derivation + planted trap

### Identity (char \(\ne2\)) `[DERIV]`
Write \(r(x)=r_e(y)+x\,r_o(y)\), \(c(x)=q_0(y)+x\,q_1(y)\), \(A=q_0-r_e\), \(B=q_1-r_o\). At the pair \(\{\pm x\}\):
\[
c(x)-r(x)=A+xB,\qquad c(-x)-r(-x)=A-xB.
\]
Both agree \(\Leftrightarrow A=B=0\) (contrib \(2\)); exactly one agrees \(\Leftrightarrow A^2=yB^2\) and \((A,B)\ne0\) (contrib \(1\)). Summing over \(y\in\mu_{n/2}\) gives
\[
\mathrm{agr}_n(c,r)=2\,\mathrm{agr}^{(2)}((q_0,q_1),(r_e,r_o))+S,
\]
hence the two-word rung identity of roadmap §4.5(i).

### E-type / enumerator exhaustiveness
At \(m=5\): \(\deg q_1\le\lfloor(m-2)/2\rfloor=1\), so mixed members have \(\le1\) E-type fiber — enumerator on \(C(n/2,5)\cdot2^5\) sign-subsets is exhaustive for \(a\ge7\) (docstring of `verify_rung_curve.py`).

### Planted trap — **caught independently**
\(\deg q_1\le\lfloor(m-2)/2\rfloor\):

| \(m\) | \(\deg q_1\le\) | E-type bound for mixed |
|---|---:|---|
| 5 | 1 | \(\le1\) (enumerator OK) |
| 6 | 2 | \(\le2\) — **breaks** |
| 7 | 2 | \(\le2\) |
| 8 | 3 | \(\le3\) |

**`[REFUTED]` as a general-\(m\) claim:** the \(\deg q_1\le1\) exhaustiveness assumption fails for all \(m\ge6\) (plan planted “\(m\ge7\)”; algebra is tighter — break at \(m\ge6\)). Scope the enumerator / roadmap claim to \(m\le5\) (or \(m=5\) as written), or generalize to \(C(n/2,\,a-2E_{\max})\cdot2^{a-2E_{\max}}\) with \(E_{\max}=\lfloor(m-2)/2\rfloor\).

### Other gaps (flagged, not fatal to `[FACT-C]`)
- Odd thresholds: even-sector agreements always even \(\Rightarrow\) lift to \(\lceil a/2\rceil\).
- Char 2: needs \(2^{-1}\); identity reformulation required.
- Repeated roots / non-2-to-1 squaring: fine for \(\mu_n\) of even order in char \(\ne2\).

---

## R2 — Re-run `[FACT-C]` (2026-07-17)

### `verify_rung32.py` (32→16, \(m=5\), \(a=6\))
| \(p\) | word | \(\lvert L_{32}\rvert\) | even | mixed | identity |
|---|---|---:|---:|---:|---|
| 97 | 0 | 7436 | 436 | **7000** | PASS |
| 97 | 1 | 7630 | 434 | **7196** | PASS |
| 97 | 2 | 7394 | 446 | **6948** | PASS |
| 193 | 0 | 4448 | 464 | **3984** | PASS |
| 193 | 1 | 4538 | 470 | **4068** | PASS |
| 193 | 2 | 4514 | 458 | **4056** | PASS |

Claim (a)/(b) PASS everywhere. Matches roadmap digit-exact mixed counts.

### `verify_rung2w.py` (general words, \(a=6\), \(p=97\))
**8/8** word/class combinations PASS accounting. Pure-interleaved (\(S=0\)) sector shrinks with odd-noise: \(349\to170\to\sim4\) at \(1/4/16\) perturbed pairs (roadmap: \(349\to170\to\sim4\)).

### Subcritical \(a=10\) (descent enumerator; same seed/fiber as validate)
| \(p\) | even (\(a'=5\)) | curve | \(\Lambda_{10}\) |
|---|---:|---:|---:|
| 97 | 1 | **0** | 1 |
| 193 | 0 | **0** | 0 |

Matches roadmap: lone even-sector survivor at \(p=97\); empty at \(p=193\). Curve sector empty subcritically.

### `verify_rung_curve.py validate`
Curve-census \(=7000/7196/6948\) (\(p=97\)) and \(3984/4068/4056\) (\(p=193\)) — digit-exact vs direct mixed.

### `verify_rung_curve.py rung 12` (\(p=193\), 676s)
\[
\Lambda_{12}(64,5)=1+0=1
\]
(even-sector \(=\) level-32 census at \(a'=6\) gives \(1\); curve empty). Matches roadmap.

**Mismatch vs FACT-C?** None. Transition script (`verify_rung_transition.py`) not in this FACT-C block.

---

## R3 — GREM identification audit

Demand: ultrametric hierarchy + level correspondence + free-energy / level-set map — not “tree-shaped counting.”

| Ingredient | Present? |
|---|---|
| Dyadic quotient tree of domains \(\mu_n\to\mu_{n/2}\to\cdots\) | Yes (FFT decimation) |
| Hierarchical *random* energy components (Derrida GREM) | No — disorder is arithmetic / fixed \(r\) |
| Free-energy formula for \(\log\Lambda_a(r)\) | No |
| Ultrametric Gibbs measure / Ruelle cascades | No |
| Level-set correspondence (GREM phase ↔ agreement threshold) | No |

Corpus uses REM / local REM for the *gas* of accidental relations (`physics_primer_rem_two_fluid.md`). Merhav’s GREM↔codes link is for *random hierarchical ensembles*, wrong side.

**Verdict:** demote GREM face to **decorative analogy**. Do not cite GREM as load-bearing for certificates.

---

## R4 — Verdict table (faces)

| Face | Role |
|---|---|
| Tree census / exact two-word rung identity | **Load-bearing** — Q1 found no prior art |
| Kummer / \(S\)-sector / Pell | **Load-bearing for certificates**; Q3 does *not* supply external finiteness |
| GREM | **Decorative** (R3) |

Closest existing names: FRI even/odd fold; rs-mca unsafe `thm:descent` / inverse-quotient; interleaved RS (BKY/SSB) as the descent *target*, not the identity.

---

## Final summary table

| Q | Best source | Statement | Confidence | Changes our claims/exponents? how |
|---|---|---|---|---|
| Q1 | Haböck ePrint 2022/1216 §3.1; BCIKS 2020/654; FRI Lem. 5.1 (ePrint 2025/1993) | Fold = random even/odd linear combo; proximity gaps over affine spaces; agreement preserved *whp over challenge* | `[NOT FOUND]` for exact census identity | **No** — novelty of safe census identity stands |
| Q1b | rs-mca `thm:descent` | Unsafe dyadic descent / \(\mathrm{emca}=1\) at dyadic slack | `[VERIFIED]` | No — different side |
| Q2 | BKY 2003; SSB TIT 2009; arXiv:1006.1658 | Probabilistic / collaborative interleaved radii; no worst-case list \(>\) Johnson | `[NOT FOUND]` usable bound | **No** import for \(U\) |
| Q3 | MZ JEMS 2015 Thm P1; BC arXiv:1801.02885 Thm 1.3 | Finitely many \(t\) for Pell/almost-Pell over \(\mathbb{C}[X]\) | `[VERIFIED]` theorems; `[NOT FOUND]` transfer | **No** — wrong object for \(S\)-emptiness |
| Q4 | Vasiga–Shallit 2003 | Squaring digraph trees of height \(v_2(p-1)\) | `[VERIFIED]` | Supports gating language only |
| Q5 | Merhav arXiv:0712.4209; Derrida GREM 1985 | GREM ↔ *random* hierarchical code ensembles | `[NOT FOUND]` for deterministic/arithmetic disorder | Demote GREM (R3) |
| Q6 | EKPS Ann. Appl. Probab. 2000 | Broadcasting reconstruction threshold on trees | `[NOT FOUND]` for worst-case census transfer ops | **No** |
| R1 | Independent algebra | Identity OK; \(\deg q_1\le1\) breaks at \(m\ge6\) | `[DERIV]` + trap caught | Scope enumerator to \(m\le5\) |
| R2 | Three verify scripts | All roadmap FACT-C numbers match | `[FACT-C]` | **No mismatch** |

---

## Bottom line (repeat)

1. **Q1:** no FRI/BCIKS census identity — exact safe-side rung with \(S\) remains new relative to folding-soundness literature.
2. **Q3:** MZ/BC Pell finiteness is real but does not prove subcritical \(S\)-emptiness over \(\mu_{n/2}\subset\mathbb{F}_p\).
3. **R2:** FACT-C confirmed end-to-end (8/8; mixed digit-exact; \(a=10\) curve empty; \(\Lambda_{12}(64,5)=1+0\)).
4. **R1 trap:** enumerator exhaustiveness is \(m=5\)-scoped; breaks for \(m\ge6\).
5. **GREM:** decorative. Load-bearing work is the census identity + per-rung \(S\)-certificates.
