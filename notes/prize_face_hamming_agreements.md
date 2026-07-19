# Prize face: Hamming agreements on smooth domains

*Briefing for continued work (2026-07-17). Status tags: [FACT-L], [FACT-C], [DERIV], [CONJ], [OPEN], [THEOREM].  
Parent redirect from multi-place Bass / archimedean cancellation — that track remains an **input** to A.5.3\*\* (see `archimedean_cancellation.md`, `multiplace_obstruction.md`), not the prize face itself.*

---

## 0. One-sentence target

**Prize face.** Bound (or locate) the maximum number of degree-\(<k\) polynomials that can agree with a received word on a large subset of a **smooth** evaluation domain \(\mathcal{L}\subset\mathbb{F}\) — equivalently, pin \(\lvert\Lambda(\mathcal{C}^{\equiv m},\delta)\rvert\) (and/or \(\varepsilon_{\mathrm{mca}}\)) for \(\mathcal{C}=\mathrm{RS}[\mathbb{F},\mathcal{L},k]\) at rates \(\rho\in\{1/2,1/4,1/8,1/16\}\) and cryptographic budget \(\varepsilon^*=2^{-128}\).

This is **not** solved by classical RS list decoding on the full field; smooth FFT domains inject additive subgroup structure that changes both lower and upper bounds.

---

## 1. Precise formal statement (ABF / prize symbols)

Sources: [proximityprize.org](https://proximityprize.org/); Arnon–Boneh–Fenzi, *Open Problems in List Decoding and Correlated Agreement*, ePrint [2026/680](https://eprint.iacr.org/2026/680) (local `../2026-680.pdf`); Lean mirrors in `Proxigap/Code.lean`, `Proxigap/Agreement.lean`.

### 1.1 Objects

| Symbol | Source | Meaning |
|---|---|---|
| \(\mathcal{C}=\mathrm{RS}[\mathbb{F},\mathcal{L},k]\) | ABF Def 2.11 | evaluations of \(\deg<k\) on domain \(\mathcal{L}\), \(\lvert\mathcal{L}\rvert=n\), rate \(\rho=k/n\) |
| smooth \(\mathcal{L}\) | ABF Def 2.12 | multiplicative subgroup of \(\mathbb{F}^\times\) of **2-power** order |
| \(\mathcal{C}^{\equiv m}\) | ABF Def 2.9 | \(m\)-interleaved: \(m\) rows each in \(\mathcal{C}\) |
| \(\Lambda(\mathcal{C},\delta,f)\) | ABF Def 2.8 | \(\{c\in\mathcal{C}:\Delta(f,c)\le\delta n\}\) |
| \(\lvert\Lambda(\mathcal{C},\delta)\rvert\) | ABF Def 2.8 | \(\max_f\lvert\Lambda(\mathcal{C},\delta,f)\rvert\) |
| agreement set \(S\) | ABF §1 | \(f\) and \(c\) agree on \(S\) with \(\lvert S\rvert\ge(1-\delta)n\) ⇔ \(f\) is \((S,\delta)\)-close to \(\mathcal{C}\) |

**Translation of the informal question.**  
“How many large Hamming agreements with degree-\(<k\) polynomials?”  
\[
\boxed{\;\lvert\Lambda(\mathcal{C},\delta,f)\rvert
\;=\;
\#\{\,p\in\mathbb{F}[X]_{<k}:
\#\{x\in\mathcal{L}:p(x)=f(x)\}\ge(1-\delta)n\,\}.\;}
\]
The prize asks for the worst-case \(f\) (list size) and the largest \(\delta\) keeping that size cryptographically small.

### 1.2 Grand list-decoding challenge [FACT-L]

Given \(\mathcal{C}\) as above, \(\varepsilon^*=2^{-128}\), constant \(m\), determine the largest \(\delta^*_{\mathcal{C}}\in[0,1]\) such that
\[
\bigl\lvert\Lambda(\mathcal{C}^{\equiv m},\,\delta^*_{\mathcal{C}})\bigr\rvert
\;\le\;
\varepsilon^*\cdot\lvert\mathbb{F}\rvert,
\]
assuming \(\lvert\mathbb{F}\rvert\) large enough that such a \(\delta^*\) exists  
([proximityprize.org](https://proximityprize.org/); ABF26 §1).

**Why \(\varepsilon^*\cdot\lvert\mathbb{F}\rvert\).** Soundness of FRI-style / toy protocols typically pays a term \(\lvert\Lambda\rvert/\lvert\mathbb{F}\rvert\) (ABF26 §6; Lean `Proxigap/Protocol.lean` Lemma 6.12 form).

### 1.3 Twin: grand MCA challenge [FACT-L]

Same codes/rates/\(\varepsilon^*\); determine largest \(\delta^*_{\mathcal{C}}\) with
\[
\varepsilon_{\mathrm{mca}}(\mathcal{C},\delta^*_{\mathcal{C}})\le\varepsilon^*
\]
(ABF Def 4.3). Always \(\varepsilon_{\mathrm{pg}}\le\varepsilon_{\mathrm{ca}}\le\varepsilon_{\mathrm{mca}}\). MCA is what several modern IOP compilers need; list size is the classical combinatorial twin.

### 1.4 What “large agreement” means operationally

Fix received \(f:\mathcal{L}\to\mathbb{F}\) (or \(m\) interleaved rows). A codeword \(c\) gives a **large agreement** at radius \(\delta\) iff the agreement set
\[
S_{f,c}=\{x\in\mathcal{L}:f(x)=c(x)\}
\]
satisfies \(\lvert S_{f,c}\rvert\ge(1-\delta)n\). Counting such \(c\) is \(\lvert\Lambda(\mathcal{C},\delta,f)\rvert\).

---

## 2. Reduction tree (prize face ← … ← our μ_s work)

```
                    ┌─────────────────────────────────────┐
                    │ PRIZE FACE (Boneh / ABF 680)        │
                    │ δ* for |Λ(C^{≡m},δ)| ≤ ε*|F|        │
                    │ and/or ε_mca(C,δ) ≤ ε*              │
                    └──────────────┬──────────────────────┘
                                   │
          ┌────────────────────────┼────────────────────────┐
          ▼                        ▼                        ▼
   lower bounds on Λ         upper bounds on Λ        MCA / CA errors
   (force δ* small)          (force δ* large)         (ABF Def 4.1–4.3)
          │                        │                        │
          │                        │              ┌─────────┴─────────┐
          │                        │              ▼                   ▼
          │                        │     Johnson/CA theorems    list⇒MCA (√loss)
          │                        │     BCIKS / BCHKS          GCXK25 Thm 3
          │                        │              │             N_t ⇒ line dec.
          │                        │              ▼             ⇒ MCA (B0–B1)
          │                        │     admissibility (q,a,b)
          │                        │     BCHKS Def 1.11 / Conj 1.12
          │                        │              │
          ▼                        ▼              ▼
   KKH Rem 5 / coset         condensate-        |μ_s^{(+t)}| ≥ a
   clusters (uncond.         truncated ℓ∞       ⇐ sumset / energy
   near-capacity lists)      fiber upper        ⇐ two-fluid E⁺, T_acc
          │                  bounds [OPEN]            │
          │                        │                  ▼
          │                        │            A.5.3** unlock
          │                        │            (gas / admissibility)
          │                        │
          │              ┌─────────┴─────────┐
          │              ▼                   ▼
          │     Route (V) / Vinogradov    Route N_t
          │     P on μ_s, moments R_k     sporadic clusters
          │              │                   │
          │              ▼                   ▼
          │     seed (G): Gram of T_J     Nt_attack Track A/B
          │     boneh_to_gram.md          primer_approach_680
          │              │
          └──────────────┴──────────► Gap B: Vinogradov / fiber
                                      ⇒ |Λ| or N_t  [OPEN]
```

Full Boneh↔(G) chain with lemma IDs B0–B6: [`boneh_to_gram.md`](boneh_to_gram.md).

### 2.1 Layer map with honesty tags

| Layer | Statement | Status |
|---|---|---|
| Prize δ\* for \(\Lambda\) / \(\varepsilon_{\mathrm{mca}}\) | ABF grand challenges | **[OPEN]** (the prize) |
| Johnson floor \(\delta^*\ge 1-\sqrt{\rho}-o(1)\) | Joh62; BCIKS20; BCHKS25 (improved exception counts) | **[FACT-L] / [THEOREM]** |
| Capacity / near-capacity **lower** bounds on \(\Lambda\) | KKH Rem 5; ABF App. C; Diamond–Gruen; Crites–Stewart | **[FACT-L]** |
| Random-domain capacity list decoding | BGM/GZ/AGL | **[FACT-L]** (wrong domain class for STARTs) |
| Char-2 subspace domains: CA fails for all τ | BCHKS Thm 1.6 | **[FACT-L]** |
| Prime-field smooth domains near capacity: PG/CA fail | KKH26 unconditional | **[FACT-L]** |
| BCHKS admissibility ⇒ improved PG/CA in their theorems | Def 1.11 funnel | **[FACT-L]** (conditional theorems) |
| Admissibility at \(s\sim\log p\) (STARK scales) | Conj 1.12; our BabyBear empirics | **[CONJ]** + **[FACT-C]** empirics; **[OPEN]** as theorem |
| Two-fluid \(E^+=3s^2-3s+T_{\mathrm{acc}}\) | our identity | **[THEOREM]** Lean + **[FACT-C]** |
| Sharp \(\mathbb{E}[T_{\mathrm{acc}}]\sim s^4/p\) / A.5.3\*\* | resonance + privacy | **[CONJ]** / **[OPEN]** |
| List ⇒ MCA without √-loss on smooth RS | strengthening GCXK25 | **[OPEN]** |
| Tiny CA error ⇒ list decoding | BCHKS Thm 1.9; Crites–Stewart Thm 2 | **[FACT-L]** (barrier: need \(\lvert\Lambda\rvert<\lvert\mathbb{F}\rvert\) first) |
| Extremal lists are coset-structured (“reduction completeness”) | our Lemma A sketch | **[OPEN]** |
| Direct formula \(E^+(\mu_s)\mapsto\lvert\Lambda\rvert\) | — | **does not exist** [FACT-L survey; see §4] |
| Seed (G): Gram near-orthonormality of twist tensors | `core_problem_gram.md` | **[CONJ]** — (V) at \(w=2,k=3\) |
| (G) ⇒ Vinogradov on \(\mu_s\) ⇒ \(\lvert\Lambda\rvert\)/\(N_t\) | `boneh_to_gram.md` B2–B5 | **[OPEN]** chain; B5 = Gap B |

---

## 3. What literature already gives for agreement counts

### 3.1 Positive (upper bounds on \(\lvert\Lambda\rvert\) / CA)

1. **Johnson / Cassuto–Bruck.** For MDS rate \(\rho\), \(\lvert\Lambda(\mathcal{C},1-\sqrt{\rho}-\eta)\rvert\le O(1/(\eta\rho))\) [Joh62; ABF Cor 3.3].  
2. **Guruswami–Sudan** matches Johnson algorithmically for (generalized) RS [GS99].  
3. **BCIKS20** — Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for Reed–Solomon Codes*, ePrint [2020/654](https://eprint.iacr.org/2020/654) / J. ACM’23: proximity gaps / CA up to the Johnson radius (affine spaces; function-field Berlekamp–Welch / GS analysis).  
4. **BCHKS25** — Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, ePrint [2025/2055](https://eprint.iacr.org/2025/2055):  
   - unique-decoding radius: \(O_{\varepsilon^*}(1)\) exceptions;  
   - Johnson radius: \(O(n)\) exceptions (was \(O(n^2)\));  
   - **admissibility** Def 1.11 + Conj 1.12 as the combinatorial unlock past their unconditional range;  
   - Thm 1.9: tiny CA error forces \(\lvert\Lambda\rvert<\lvert\mathbb{F}\rvert\).  
5. **GCXK25** (cited ABF Thm 5.1): \(\lvert\Lambda(\mathcal{C},\delta)\rvert\le L\) ⇒ MCA at radius \(1-\sqrt{1-\delta}+\eta\) with error \(O(L^2 n/(\eta\lvert\mathbb{F}\rvert))\) — **square-root proximity loss**.  
5b. **GYXK26** (arXiv [2607.10572](https://arxiv.org/abs/2607.10572)): converse direction — list-decoding *counterexamples* ⇒ \(\varepsilon_{\mathrm{MCA}}\) lower bounds on a related code (≤1 evaluation point changed for RS/AG). Lean: `Proxigap.ListToMCA` (`mcaErrorGE_of_rs_append_spread`, `exists_mcaErrorGE_of_rs_puncture_append`). Does **not** by itself pin prize \(\varepsilon_{\mathrm{mca}}\) for a fixed smooth \(\mathcal{L}\).  
6. **Random evaluation domains** list-decode to capacity [AGL24] — **not** smooth FFT domains.

### 3.2 Negative (lower bounds on \(\lvert\Lambda\rvert\) / force δ\* down)

1. **First-moment / entropy:** \(\lvert\Lambda\rvert\ge\mathrm{Vol}/q^{n-k}\) ⇒ \(\delta^*\le\delta_{\mathrm{LDC}}+o(1)\) [Eli57; Diamond–Gruen ePrint 2025/2010; Crites–Stewart ePrint 2025/2046].  
2. **KKH26** — Krachun–Kazanin–Haböck, ePrint [2026/782](https://eprint.iacr.org/2026/782): proximity gaps **fail** at \(\eta=\Theta(1/\log n)\) below capacity on prime-field smooth domains; Rem 5 / App. C of ABF: unconditional list lower bounds from vanishing polynomials / antipodal structure, e.g. \(\lvert\Lambda\rvert\ge\binom{s}{r-1}\) at radius \(1-\rho-\Theta(1/s)\).  
3. **Char-2 full-field / subspace** CA failures [BGKS20 Lem 3.3; BCHKS Thm 1.6].  
4. **Concrete Lean lower bounds** in-repo: `Proxigap/Instances/KoalaBear.lean` (`listSize_ge_central`, antipodal), `Cartography.lean`, ABF App. C restatements.

### 3.3 Known vs open for smooth domains vs full-field RS

| Regime | Full-field / random \(\mathcal{L}\) | Smooth 2-power \(\mathcal{L}\) (prize) |
|---|---|---|
| Up to Johnson | PG/CA known (BCIKS/BCHKS) | Same theorems apply |
| Between Johnson and capacity | Random: capacity list decoding [AGL]; CA/MCA subtle | **Structured failures** (KKH); δ\* in \([1-\sqrt{\rho},\,1-\rho-\Theta(1/\log n)]\) |
| At / past capacity | Generalized Singleton / alphabet barriers | Condensate lists already blow \(\varepsilon^*\lvert\mathbb{F}\rvert\) (ABF App. C tables) |
| Operative STARK \(s\sim\log p\) admissibility | N/A | **[OPEN]** theorem; empirics for BabyBear [FACT-C] |

---

## 4. Exact missing links from our μ_s work to an agreement-count formula

### 4.1 There is no \(E^+\to\Lambda\) dictionary [FACT-L]

Sweep of ABF/BCHKS/KKH/MCA/S-two/858 (also recorded in `proximity_prize_report.md` §9): **no** STARK/proximity paper states a formula
\[
\lvert\Lambda(\mathrm{RS}[\mathbb{F},\mathcal{L},k],\delta)\rvert
\;=\;
F\bigl(E^+(\mu_s),\,T_{\mathrm{acc}},\,\hat\mu_s(\xi)\bigr).
\]
Closest neighbours:

- BCHKS Def 1.11: admissibility is a **sumset cardinality** predicate, not an energy identity.  
- KKH Lemma 1: cyclotomic-norm injectivity when \(p>s^{s/2}\) (wrong scale).  
- Chai–Fan ePrint [2026/858](https://eprint.iacr.org/2026/858): Poisson language on **list-size** random variable \(M\), not on \(V_m\).  
- Our \(V_m\sim\mathrm{Poisson}(s^{m-1}/(m!\,p))\) is about **vanishing sums**, which feed **fibers of subset sums / symmetric functions**, which *then* feed list constructions — two steps removed from \(\Lambda\).

### 4.2 The sharpest missing link (single sentence)

**To turn our two-fluid / A.5.3\*\* package into a prize-face bound, we still need a theorem that converts (condensate-truncated) \(\ell^\infty\) fiber control of \(t\)-subset sums / elementary symmetric maps on \(\mu_s\subset\mathbb{F}_p\) into an upper bound on \(\lvert\Lambda(\mathrm{RS},\delta)\rvert\) for smooth \(\mathcal{L}\) containing that subgroup structure — or, on the dual side, a complete BCHKS-style deduction of \(\varepsilon_{\mathrm{ca}}/\varepsilon_{\mathrm{mca}}\) from admissibility at \(s\sim\log p\) without re-proving their coding lemmas.**

Concretely, two gaps of different flavours:

| Gap | Direction | What we have | What is missing |
|---|---|---|---|
| **A (floor / positive PG)** | admissibility ⇒ larger safe δ | empirics + partial A.5; BCHKS conditional theorems | prove Conj 1.12 / A.5.3\*\* at STARK scales; then **cite** BCHKS |
| **B (ceiling / list upper bound)** | fiber bounds ⇒ \(\lvert\Lambda\rvert\) small below KKH radius | energy averages; condensate taxonomy | **ℓ∞ fiber theorem** after subtracting Lam–Leung; + reduction completeness to coset clusters |

Gap B is the one that directly answers “how many agreements?” with an **upper** bound. Gap A improves soundness proofs that already assume PG/CA. The prize asks for the **largest** δ\* with small \(\Lambda\), so both sides of the sandwich matter; KKH already nails a near-capacity **upper** bound on δ\* (lower bound on Λ). The open fine structure is the constant in \(\Theta(1/\log n)\) and the behaviour between Johnson and that ceiling.

### 4.3 Where A.5.3\*\* / archimedean cancellation sits

Closing A.5.3\*\* (resonance census + ideal privacy + Bass \(\lVert c\rVert_\infty=O(1)\)) sharpens the **gas** half of admissibility / average energy. It does **not** by itself count Hamming agreements.

Mid-flight obstruction on the Bass path (`archimedean_cancellation.md`, `verify_archimedean_cancel.py`): the hoped upgrade
\[
\lVert\lambda(u)\rVert_2=O((|k|+1)\mathrm{polylog}\,s)
\]
is **empirically false** — Bass columns already have \(\lVert\mathrm{col}\rVert_2=\Theta(\sqrt{s})\), so nontrivial circular units (hence resonance units) satisfy \(\lVert\lambda(u)\rVert_2=\Theta(\sqrt{s})\). Live algebraic gap reframes to **direct** \(\lVert c\rVert_\infty=O(1)\) / 2-adic Bass methods, not polylog \(\lVert\lambda\rVert_2\).

---

## 5. Attackable lemmas (start of a proof path)

### 5.1 Lemma PF.1 (agreement ⇔ roots of \(f-p\)) [DERIV — elementary]

Let \(\mathcal{C}=\mathrm{RS}[\mathbb{F},\mathcal{L},k]\), \(f:\mathcal{L}\to\mathbb{F}\), and identify \(f\) with any interpolant of degree \(<n\). For \(p\in\mathbb{F}[X]_{<k}\),
\[
\#\{x\in\mathcal{L}:f(x)=p(x)\}
\;=\;
\#\bigl(\text{roots of }(f-p)\text{ in }\mathcal{L}\bigr).
\]
Hence \(\lvert\Lambda(\mathcal{C},\delta,f)\rvert\) equals the number of \(p\) of degree \(<k\) such that \(f-p\) has \(\ge(1-\delta)n\) roots in \(\mathcal{L}\).  
*Proof.* Definition of Hamming agreement on \(\mathcal{L}\). ∎

### 5.2 Lemma PF.2 (coset-cluster ⇒ list lower bound) [DERIV; cf. `proximity_prize_note.md` Lem A + KKH Rem 5]

Let \(n=ms\), \(\psi(x)=x^m\), \(G=\psi(\mathcal{L})\) a smooth subgroup of size \(s\), and \(k\) with \((r-2)m<k\le(r-1)m\). For each \(r\)-subset \(T\subset G\) set
\[
c_T(x)\;=\;u(x)-\prod_{b\in T}(x^m-b)
\]
with \(u\) chosen so \(\deg c_T<k\) whenever the elementary-symmetric constraints on \(T\) match a fixed \(\alpha\). Then distinct \(T\) in a fiber of \((e_1,\ldots,e_J)\) yield distinct codewords at distance exactly \(1-rm/n=1-r/s\). Consequently
\[
\lvert\Lambda(\mathcal{C},1-r/s)\rvert
\;\ge\;
\max_\alpha\;\#\{T\in\binom{G}{r}: e_j(T)=\alpha_j,\;j\le J\}.
\]
**Status.** Elementary bookkeeping [DERIV]; matching KKH/ABF App. C constructions [FACT-L]. Constants (deg \(\le k\) vs \(<k\), interleaved lift) need a line-by-line sync with ABF Defs before claiming prize-facing sharpness.

### 5.3 Lemma PF.3 (condensate fiber lower bound) [FACT-L]

On any \(\mu_s\) (\(s\) even), antipodal pairing gives
\[
\max_\alpha\mathrm{fiber}(e_1,\ldots)
\;\ge\;
\binom{s/2^{\ell^*}}{t/2^{\ell^*}}
\]
along the squaring tower (KKH Rem 5 / our earlier Lem B). Budget arithmetic at \(\varepsilon^*=2^{-128}\), \(q\sim 2^{192}\) already tabulated in ABF App. C — **do not re-package as new**.

### 5.4 Conjecture PF.4 (condensate-truncated list upper bound) [CONJ / OPEN]

**[CONJ]** For smooth \(\mathcal{L}\) of size \(n=ms\) over prime fields, at radius \(\delta=1-r/s\) with \(r/s=\rho+\gamma\) and \(\gamma\gg 1/\log q\),
\[
\lvert\Lambda(\mathcal{C},\delta)\rvert
\;\le\;
\underbrace{\mathrm{Tower}(s,r)}_{\text{condensate}}
\;+\;
\frac{\binom{s}{r}}{q^{J}}\cdot q^{o(1)},
\]
i.e. after removing cyclotomically forced fibers, remaining fibers are at most polylog-above-uniform.  

**Evidence.** ℓ² / birthday uniformity [FACT-C]; weight-4 rigidity until onset \(s_4(p)\) [FACT-C]; no theorem at \(s=p^{o(1)}\) [OPEN].  
**Dependency.** Needs average equidistribution of dilates (Weyl) + truncated second moment after condensate subtraction — Open Problem 2 in `proximity_prize_report.md`.

#### Tiny-\(s\) attack (Lemma PF.4₀) — status 2026-07-17

Script: `verify_pf4_fibers.py` (pure Python; exact \(|S|\) only for \(s\le 16\); \(s\ge 32\) injectivity = halves + streaming collision sample, peak RSS \(\sim 80\,\mathrm{MB}\); Goldilocks \(s\ge 32\) skipped by policy). Log: `data_s128/pf4_full.log`.

**Antipodal model [DERIV].** With \(\kappa=t\bmod 2\),
\[
\mathrm{Tower}(s,t)=\binom{s/2-\kappa}{(t-\kappa)/2},\qquad
\mathrm{GasComb}(s,t)=\binom{s/2-\kappa-2}{(t-\kappa-2)/2}\ \text{(even \(t\))}.
\]
If \(\varepsilon\mapsto\sum_i\varepsilon_i a_i\) is injective on \(\{-1,0,1\}^{s/2}\), then \(\max_\alpha F_t(\alpha)=\mathrm{Tower}\) and (even \(t\)) \(\max_{\alpha\neq 0}F_t=\mathrm{GasComb}\).

| Check | Result | Tag |
|---|---|---|
| Exact \(\lvert S\rvert=3^{s/2}\) on P_BIG / BabyBear / Goldilocks, \(s\in\{8,16\}\) | 6/6 YES | **[FACT-C]** |
| Signed-sum injectivity \(s=32\) (P_BIG / BabyBear; streaming) | **NO** — explicit Minkowski collision; halves still injective | **[FACT-C]** |
| Goldilocks \(s\ge 32\) injectivity | skipped (policy) | — |
| Exact \(\ell^\infty\) fibers vs Tower+GasComb (cheap \(t\): \(s\le 16\) all; \(s=32\) \(t\le 6\); \(s=64\) \(t\le 4\)) on STARK/large | **56/56 YES** | **[FACT-C]** |
| \(F_t(0)=\mathrm{Tower}\) MITM even \(t\) (incl. \(s=32\), \(t=16\)) on STARK/large | **28/28 YES** | **[FACT-C]** |
| Pigeonhole \(3^{s/2}>p\) at \(s=64\) on BabyBear/P_BIG | injectivity impossible | **[FACT-C]** |
| Wraparound toy \(\mathbb{F}_{97}\): \(\max F>\mathrm{Tower}\) once \(3^{s/2}>p\) | worst excess \(8864\) at \(s=32,t=6\) (\(\max F=9424\), Tower \(=560\)) | **[FACT-C]** |

**Verdict (tiny \(s\)).** **Partial.** Best empirical fiber bound on large fields:
\[
\max_\alpha F_t(\alpha)=\mathrm{Tower}(s,t)
\]
on all checked \((s,t)\), including \(s=32\) (cheap \(t\) + central \(F(0)\)) and \(s=64\) (\(t\le 4\)), **despite** signed-sum injectivity failing at \(s=32\). The naïve full-injectivity ⇒ fiber path stops at \(s=16\); Lemma PF.4½ (§5.4½) replaces it by **restricted** injectivity, which holds for all \(t\le 8\) at \(s=32\) BabyBear. Full prize-face PF.4 (\(\lvert\Lambda\rvert\) list-size) remains **[CONJ/OPEN]**.

**Honesty.** Not a theorem at operative \(s\sim\log p\); no commit as clean theorem. Caps not raised (fiber enum / MITM as in script).

#### Lemma PF.4½ (antipodal layer formula; Tower without full injectivity) — 2026-07-17

**Setup.** Let \(n=s/2\), fix antipodal reps \(a_1,\ldots,a_n\) of \(\mu_s\), and write
\[
N_k(\alpha)\;=\;\#\{\varepsilon\in\{-1,0,1\}^n:\mathrm{wt}(\varepsilon)=k,\;\textstyle\sum_i\varepsilon_i a_i\equiv\alpha\}.
\]

**Lemma PF.4½ (layer formula)** [[DERIV] = unconditional antipodal bookkeeping].
For every \(t\) and \(\alpha\),
\[
F_t(\alpha)
\;=\;
\sum_{\substack{k\equiv t\pmod{2}\\ 0\le k\le t}}
\binom{n-k}{(t-k)/2}\,N_k(\alpha).
\]
Consequently, writing \(\kappa=t\bmod 2\) and \(\mathrm{Tower}(s,t)=\binom{n-\kappa}{(t-\kappa)/2}\),
\[
\max_\alpha F_t(\alpha)=\mathrm{Tower}(s,t)
\]
whenever the **restricted injectivity** hypothesis
\[
\forall\alpha:\qquad
\sum_{\substack{k\equiv t\pmod{2}\\ k\le t}} N_k(\alpha)\;\le\;1
\]
holds (at most one contributing signed vector of admissible weight). Full \(\{-1,0,1\}^n\)-injectivity is sufficient but **not necessary**.

**Proof sketch.** Each \(t\)-subset meets each antipodal pair in \(\{0,1,2\}\) elements. Recording the \(k\) singleton pairs by \(\varepsilon\in\{-1,0,1\}^n\) of weight \(k\), the remaining \(m=(t-k)/2\) doubletons are chosen freely among the \(n-k\) unused pairs, giving the binomial factor. Summing over \(\varepsilon\) with fixed signed sum \(\alpha\) yields the display. The Tower claim is then immediate: the binomial \(\binom{n-k}{(t-k)/2}\) is maximised at \(k=\kappa\), and restricted injectivity puts at most one unit mass on the whole sum. \(\square\)

**Collision structure at \(s=32\) (BabyBear \(=\) P_BIG \(=15\cdot2^{27}+1\))** [[FACT-C]; script `verify_pf4_half_collisions.py`, log `data_s128/pf4_half_collisions.log`; peak RSS \(\sim198\,\mathrm{MB}\)].

| Fact | Result |
|---|---|
| \(N_k\le 1\) and \(N_k(0)=0\) (\(k>0\)) for all \(k\le 8\) | YES |
| Cross-weight \(\mathrm{im}(N_{k_1})\cap\mathrm{im}(N_{k_2})=\emptyset\) for distinct \(k_1,k_2\le 8\), same parity | YES |
| ⇒ restricted injectivity for every \(t\le 8\) | YES ⇒ \(\max F_t=\mathrm{Tower}\) by PF.4½ |
| First same-weight multiplicity | \(k=9\) (\(320\) doubles); \(k=10\) has \(2560\) doubles, \(\max N=2\) |
| First same-parity cross-weight | \((k=8,k=10)\) with \(\lvert\mathrm{im}_8\cap\mathrm{im}_{10}\rvert=480\) |
| Explicit MITM collisions | exist; sample mixes cross-parity (e.g. wt \(5{+}14\)) and same-parity high wt (e.g. \(9{+}11\), \(11{+}13\)) |
| Goldilocks \(s=32\) | \(5^{16}/p\ll 1\) predicts empty \(\delta\)-kernel (injectivity plausible; not re-run) |

**Why \(\max F\) still equals Tower past the injectivity wall.** Collisions inflate some \(N_k(\alpha)\) only for **large** \(k\), where the prefactor \(\binom{n-k}{(t-k)/2}\) is tiny versus Tower. Illustrative bounds with \(\max N_k\le 2\) on \(k\in\{9,10\}\):
- \(t=10\): stack \(k=8{+}10\) gives \(\binom{8}{1}+\binom{6}{0}=9\ll\mathrm{Tower}=4368\);
- \(t=16\): stack \(8{+}10\le 90\ll\mathrm{Tower}=12870\).

Cross-parity collisions (e.g. wt \(5\) with wt \(14\)) never co-contribute to a single \(F_t\). Empirically \(F_t(0)=\mathrm{Tower}\) for central even \(t\) as well (§5.4 table), consistent with \(N_k(0)=0\) for nonempty even \(k\) in the checked range.

**Honesty / status.**
- Layer formula + restricted-injectivity ⇒ Tower: **[DERIV]** (clean).
- Restricted injectivity for \(t\le 8\) at \(s=32\) on BabyBear: **[FACT-C]** ⇒ Tower for those \(t\) is **[DERIV from FACT-C]**, not a field-uniform theorem.
- Full PF.4 (\(\lvert\Lambda\rvert\) list-size) and Tower at operative \(s\sim\log p\): still **[CONJ/OPEN]**. Missing piece: a uniform bound on \(\max_\alpha N_k(\alpha)\) (Fourier / Weyl on \(\prod_i(e^{2\pi i\mathrm{Tr}(\xi a_i)/p}+e^{-2\pi i\mathrm{Tr}(\xi a_i)/p})\), or quotient by Lam–Leung) for all \(k\le n\).
- No commit as clean theorem.

**Proof paths still open (ordered).**
1. Prove restricted injectivity for \(k\le k_*(s,p)\) with \(k_*\) large enough that remaining layers are combinatorially \(<\mathrm{Tower}\) (partial: \(k_*=8\) at \(s=32\) BabyBear).
2. Fourier: bound \(\max_\alpha N_k\) via character sums over \(\mu_s\) reps; invert only for the max fiber.
3. Generating-function positivity / induction on antipodal pairs without passing through injectivity.

### 5.5 Conditional corollary PF.5 (admissibility ⇒ PG fragment) [FACT-L citation, not new]

If \((p,p/10,b)\) is admissible in the sense of BCHKS Def 1.11, then the **positive** proximity-gap / CA statements in BCHKS that are conditioned on admissibility apply verbatim to RS codes whose folding / deep-fold subgroups involve a size-\(b\) multiplicative group.  

**Status.** Pure citation. Our job on this branch is to **prove admissibility** (A.5.3\*\* / birthday → theorem), not to redo BCHKS.

### 5.6 Obstruction note PF.6 (Bass \(\lVert\lambda\rVert_2\) path) [FACT-C + DERIV]

The A.5.3.9 plan “prove \(\lVert\lambda(u)\rVert_2=O(\mathrm{polylog}\,s)\) ⇒ \(\lVert c\rVert_\infty=O(\mathrm{polylog})\)” is blocked: for Bass generators, \(\lVert\lambda(\eta_a)\rVert_2=\Theta(\sqrt{s})\) already (`verify_archimedean_cancel.py`). See `archimedean_cancellation.md`.

---

## 6. Recommended proof programme (ordered)

1. **Freeze prize-face symbols** to ABF Def 2.8–2.12, 4.3 and Lean `listSize` / `Agreement` — done in §1.  
2. **Prove or refute PF.4 at tiny \(s\)** — tiny-\(s\) fiber attack done (`verify_pf4_fibers.py`; §5.4); layer formula PF.4½ + restricted injectivity ⇒ Tower for \(t\le8\) at \(s=32\) (`verify_pf4_half_collisions.py`; §5.4½). Next: Fourier / uniform \(N_k\) bound at operative \(s\), then bridge fibers→\(\lvert\Lambda\rvert\).  
3. **Close algebraic half of A.5.3\*\*** with honest Bass methods (not polylog-\(\lVert\lambda\rVert_2\)); keep ideal privacy as an axiom if needed.  
4. **Write the BCHKS citation bridge** (PF.5) as a one-page lemma in the submission once admissibility is theorem-shaped.  
5. **Interleaved lift** \(\Lambda(\mathcal{C})\to\Lambda(\mathcal{C}^{\equiv m})\) and MCA: track Crites–Stewart Thm 2 / GCXK25; do not claim MCA from list size without the √-loss caveat.  
6. **Only then** attempt a theorem-shaped sandwich
   \[
   1-\sqrt{\rho}-o(1)
   \;\le\;
   \delta^*
   \;\le\;
   1-\rho-\Theta_\rho(1/\log n)
   \]
   with explicit constants for \(\rho\in\{1/2,1/4,1/8,1/16\}\) and \(\varepsilon^*=2^{-128}\).

---

## 7. Bibliography (primary)

| Ref | Citation | URL | Use |
|---|---|---|---|
| Prize site | Ethereum Foundation Proximity Prize | https://proximityprize.org/ | official challenges |
| ABF26 | Arnon–Boneh–Fenzi, ePrint 2026/680 | https://eprint.iacr.org/2026/680 | grand challenges, defs, survey, App. C |
| BCIKS20 | Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, ePrint 2020/654 | https://eprint.iacr.org/2020/654 | proximity gaps to Johnson |
| BCHKS25 | Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, ePrint 2025/2055 | https://eprint.iacr.org/2025/2055 | improved PG; **admissibility** Def 1.11 |
| KKH26 | Krachun–Kazanin–Haböck, ePrint 2026/782 | https://eprint.iacr.org/2026/782 | near-capacity failure; Rem 5 lists |
| CS25 | Crites–Stewart, ePrint 2025/2046 | https://eprint.iacr.org/2025/2046 | capacity conjectures false; CA⇒list |
| GCXK25 | (as cited ABF Thm 5.1) | via ABF26 | list⇒MCA with √-loss |
| AGL24 | Alrabiah–Guruswami–Li et al. capacity for random RS | via ABF Thm 3.6 | random domains ≠ smooth |
| GS99 | Guruswami–Sudan | classical | algorithmic Johnson |
| Joh62 | Johnson bound | classical | list-size floor |

**Failed / low-value hits (brief).**  
- Blog/explainer pages on FRI — skip; use ABF.  
- Additive-energy papers on subgroups that never mention RS list size (e.g. generic Sárközy-type) — adjacent, no agreement formula.  
- ePrint 2026/858 Poisson-on-\(M\) — different random variable.  
- Full-field char-2 CA counterexamples — warn against over-transfer to prime-field smooth domains.

---

## 8. Repo pointers

| File | Role |
|---|---|
| `proximity_prize_report.md` | corrected state of the art; open-problem ranking |
| `submission_stark_prime_admissibility.md` | admissibility / two-fluid / A.5.3\*\* draft (**not** δ\*) |
| `proximity_prize_note.md` | Lemma A coset clusters; Lemma B tower (KKH-aligned) |
| `undergrad_smooth_domains_proximity.md` | intuition |
| `archimedean_cancellation.md` / `multiplace_obstruction.md` | Bass-box side inputs |
| `verify_archimedean_cancel.py` | ‖λ(u)‖₂ numerics |
| `verify_pf4_fibers.py` / `data_s128/pf4_full.log` | PF.4₀ tiny-\(s\) fibers vs Tower (§5.4) |
| `verify_pf4_half_collisions.py` / `data_s128/pf4_half_collisions.log` | PF.4½ \(s=32\) collision structure / restricted injectivity (§5.4½) |
| `Proxigap/Instances/*.lean` | concrete \(\lvert\Lambda\rvert\) lower bounds |
| `Proxigap/Agreement.lean`, `Protocol.lean` | MCA / soundness forms |

---

*Last updated: 2026-07-17 — PF.4½: layer formula [DERIV] + restricted injectivity ⇒ Tower for \(t\le8\) at \(s=32\); full injectivity unnecessary; \(\lvert\Lambda\rvert\) PF.4 still open.*
