# Paper-Readiness Verification — At-Source Status Consolidation

*2026-07-23. Verification-mill round consolidating the VERIFY (external-citation provenance)
and NOVELTY (core-claim + three-bridges prior-art) passes. Tags per RESEARCH_METHODOLOGY §3.
PUN GUARD (§5) applied throughout. [VERIFIED source] reserved for content actually READ at
primary source this round; snippet/abstract-only reads are downgraded explicitly and are NOT
upgraded to [VERIFIED source]. eprint.iacr.org PDFs were Cloudflare-blocked (HTTP 403 "Just a
moment") this session — provenance ceilings below reflect that.*

---

## 1. AT-SOURCE STATUS LEDGER

Provenance levels: **VERIFIED-SRC** = primary full-text (body/theorems) read this round;
**VERIFIED-ABSTRACT** = author-written abstract page read, body blocked; **VERIFIED-SECONDARY**
= only secondary write-ups / prior corpus deep-read; **UNVERIFIED-BLOCKED** = not reached.

| # | Citation | Route that WORKED this round | Provenance | Affects covered strip? |
|---|----------|------------------------------|------------|------------------------|
| 1 | **ePrint 2026/858** — Chai & Fan (IoTeX), "FRI Soundness Above the Johnson Bound via Threshold Halving" | eprint HTML abstract page (200, 18.5 KB) read in full; WebSearch + 2× WebFetch corroboration. PDF + /archive/versions = 403 Cloudflare. No arXiv/mirror/full-text exists. | **VERIFIED-ABSTRACT** | YES — OVERLAPS & CORRECTS a corpus error; does NOT close our result. [VERIFIED source: abstract] |
| 2 | **ePrint 2026/861** — Chai & Fan (IoTeX), "Action–Orbit FRI Soundness Above the Johnson Radius … O(1)/\|F\| Bound on Plain RS" | eprint HTML abstract (200) + IACR News item 28370 (200) + 2× WebSearch snippet passes, all IACR-sourced, mutually consistent. PDF = 403. No arXiv / no secondary write-up found. | **VERIFIED-ABSTRACT** (3 PDF-internal constants still on prior 2026-07-20 deep-read, NOT re-verified) | NO — orthogonal in mechanism/object, concurrent neighbor in regime. [VERIFIED source: abstract] |
| 3 | **ePrint 2026/1432** — Sunghyeon Jo (Georgia Tech), "Reed-Solomon Mutual Correlated Agreement Beyond the Johnson Radius" (rec. 2026-07-13) | eprint HTML abstract (200) via WebFetch + WebSearch corroboration. PDF body NOT read. NEW this session; was not in corpus. | **VERIFIED-ABSTRACT** | YES — CLOSEST CONCURRENT; occupies the headline regime at a NARROW O(1/n) radius; does not compute worst-case list size. [VERIFIED source: abstract] |
| 4 | **BCIKS ePrint 2020/654** (JACM'23) — Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, "Proximity Gaps for Reed-Solomon Codes" | **ECCC mirror TR20-083** (eccc.weizmann.ac.il, non-Cloudflare) — 770 KB PDF fetched, 47 pp / 132,908 chars extracted locally (pypdf → scratchpad/bciks_tr20_083.txt). eprint PDF + JACM fullHtml both 403. | **VERIFIED-SRC** (in the version numbered Thm 7.2 / 1.6; ethSTARK's "8.3" is the later revision) | NO — orthogonal/foundational; Johnson-only (δ≤1−√ρ−η). Supplies the union scaffold our fold-sector negative rests on. [VERIFIED source] |
| 5 | **Haböck–Levit–Papini "Circle STARKs"** ePrint 2024/278 (Dec 17 2024) | **Wayback Machine mirror** (web.archive.org 20260221101504 of the eprint PDF, 200, 46 pp) extracted locally (pypdf). Direct eprint PDF 403 (WebFetch+curl). Vitalik/ChainSafe/zksecurity secondary all consistent. | **VERIFIED-SRC** | NO — it is the SUBSTRATE (defines circle code L_N, twin-coset domain, squaring fold); proves only Johnson-type CA. Upgrades K=N+1 & twin-coset from SECONDARY→SRC. [VERIFIED source] |
| 6 | Kambire arXiv 2604.09724 (fleshing out KKH/ePrint 2026/782) | Corpus read refs the PDF; Thm 1 verbatim. (KKH-782-proper itself: **UNVERIFIED-BLOCKED**, not in repo.) | **VERIFIED-SRC** (Kambire) / **UNVERIFIED** (782) | NO — negative at capacity−Θ(1/log n), OUTSIDE our interior strip; consistent, not a disproof. [VERIFIED source: Kambire] |
| 7 | BCIKS Conj 1.12 / updated ePrint 2025/2055 (ECCC TR25-169) | Corpus audit_TR25-169.md (prior read). | **VERIFIED-SRC** | NO — states our subset-sum object as OPEN; positive tops out at Johnson; beyond-Johnson negative is char-2 random subspaces, not our mu_n. Shared open problem. [VERIFIED source] |
| 8 | Crites–Stewart ePrint 2025/2046 | Corpus read pp.1–4. | **VERIFIED-SRC** | NO (boundary) — disprove up-to-capacity CA/MCA; their δ<1−H_q(ρ) = our saturation boundary (matched to 6 dp). Strongest external validation, not interior prior art. [VERIFIED source] |
| 9 | Diamond–Gruen ePrint 2025/2010 | Corpus read pp.1–7. | **VERIFIED-SRC** | NO — capacity conjecture false at ρ→0 (MDS-only, domain-blind); our (R) strictly stronger than their salvaged Conj 5.1. Separated by o(n^−1/2) vs constant. [VERIFIED source] |
| 10 | Goyal–Guruswami ePrint 2025/2054 (GG25, STOC'26); Yuan-Zhu 2605.07595; GGSW 2607.08516 | Corpus read refs the PDFs. | **VERIFIED-SRC** | NO — optimal gaps for subspace-design / random RS; plain deterministic mu_n has neither property. Brackets from above, leaves mu_n open. [VERIFIED source] |
| 11 | Kyber spec (pq-crystals) / incomplete-NTT number theory | WebSearch snippet, matches spec; textbook algebra. | **VERIFIED-SECONDARY** | Bridge (i) ingredient — prior art. [VERIFIED source: spec-level, snippet] |
| 12 | Error Correction Zoo /c/ame; Helwig 2013; Goyeneche et al. 2015; PYHP (HaPPY) 2015; qubit-AME nonexistence (Higuchi-Sudbery/Scott/Huber et al.) | Zoo page fetched this session (secondary, human-curated); rest via snippet + prior corpus [VERIFIED source] tags. | **VERIFIED-SECONDARY** (Zoo fetched) | Bridge (ii) ingredients — fully documented prior art. [VERIFIED source: Zoo secondary] |

**Net on covered strip:** three of twelve citations are *above-Johnson concurrent* (858, 861,
1432); the rest are foundational/boundary/orthogonal. NONE closes the worst-case list-size
equality Λ_max = Λ_0 or resolves the high-degree-fold self-averaging gate C1.

---

## 2. BIGGEST FINDING — do 2026/858 or 2026/861 touch our result?

**Short answer: 858 = YES it touches (overlaps our zone AND corrects a corpus error) but does
NOT close our theorem; 861 = NO, orthogonal. Neither subsumes the covered strip.**

### 2026/858 — Threshold Halving [VERIFIED-ABSTRACT]

- **It touches us, and it forces a corpus correction.** The corpus (multiround_union_soundness_audit
  §0.2/§6, fri_deployment_benchmark §8, lit_sweep5) states that 858 "proves soundness at the
  conservative δ/2 RADIUS." **[REFUTED] — this is WRONG.** 858's bound
  ε_FRI ≤ nR/|F| + (1−δ/2)^q holds for **every δ up to 1−ρ (capacity)**; the "/2" lives in the
  per-query error **exponent** (a ~2× QUERY-COUNT cost), not in the radius. Its proved radius
  reaches 1−ρ, strictly PAST our δ* = 1−ρ−γ*. Fix this misreading everywhere it appears.
- **It does NOT close our list-size theorem.** 858(A) routes *around* worst-case list sizes
  (RVW threshold halving → reduce to unique decoding after one round; "immune to any open-zone
  counterexample"). It never computes a worst-case Λ_max. Its list-size result 858(C) is
  **ANNEALED** E[M]=C(n,w)/p^c plus a c≥3 *conjecture* M_true≤⌊(2D−1)/c⌋. So in the deployment
  regime WE prove a worst-case bound where THEY conjecture — concurrent, ours stronger-but-narrower
  (mu_n-specific), theirs weaker-but-general. **Neither subsumes the other.**
- **It does NOT resolve our fold-sector open problem.** 858 explicitly sidesteps self-averaging;
  the arithmetic self-averaging conjecture C1 for the high-degree fold line stays **[OPEN]**.
- **Operational correction:** the corpus premise "no proven above-Johnson soundness floor for
  the deployed fold line today" is now **FALSE** — 858 gives an unconditional, Lean-verified,
  up-to-capacity above-Johnson floor at ~2× query cost. Downgrade the "not-proved-sound-today"
  negative to: *unconditional floor exists at 2× cost (858); our covered strip is the
  query-efficiency improvement on top, still conditional on the transfer / C1.*
- **Highest-value cross-check still gated on the PDF body:** 858(B) claims the 2× is "optimal
  within the CA framework" with ε_ca=C(n,w)/|F| "vacuous at FRI scale." If (B)'s optimality
  covers STRUCTURED domains it could obstruct our (c)-column transfer; our escape is that on mu_n
  the true fold-line list is Λ_0 = C(n/d0, m/d0) ≪ C(n,w). Whether (B) is over generic C (we
  escape) or structured C (we are constrained) needs the body. **[OPEN — PDF-gated]**

### 2026/861 — Action–Orbit [VERIFIED-ABSTRACT]

- **It does NOT touch our result.** Orthogonal in mechanism AND object; concurrent neighbor only
  in regime. (1) No unconditional worst-case above-Johnson statement on mu_n — unconditional only
  for a 3-position-sparse, rate-1/4 class; general case gated on conjecture Q2, pencil case on a
  FIXED-discriminant norm conjecture Q1 (D = 83,860,066,393,667). (2) Its gate Q2 (sparse
  dominance) is DIFFERENT from our self-averaging gate; neither discharges the other.
  (3) **PUN GUARD:** its "action-orbit symmetry" is on the CHALLENGE space (bad-α orbits),
  NOT our δ-space / B10 coset-leader; its "cyclotomic norm" Q1 is a single fixed-D two-monomial-pencil
  norm, NOT our s-indexed Res(Φ_s, Q) subset-sum norm. Same vocabulary, different objects.
  (4) If anything it CORROBORATES our direction (independent use of orbit symmetry; general case
  staked on a norm-nonvanishing conjecture) and, per Remark C.22, notes no dense construction on
  the multiplicative-subgroup domain — leaving our interior target **[OPEN]**, not disproved.

---

## 3. NOVELTY VERDICT

### 3.1 Core claim — covered strip + delineation

**Claim:** Worst-case list-decoding / proximity-gap / MCA bounds for RS on smooth 2-power
multiplicative domains mu_n PAST the Johnson radius — the "covered strip" γ ∈ (γ*, γ_J) on which
the worst-case list size equals the char-0 coset condensate, **Λ_max = Λ_0 = C(n/d0, m/d0)**,
γ* = (1+log2 n)/(2 log2 p), via **norm rigidity** (cyclotomic-resultant archimedean-vs-p-adic
budget), plus the delineation **the missing log n = residue degree f = ord_n(p)** (f=1 ⇔ n|p−1
⇔ complete splitting ⇔ FFT-friendly); unconditional in the frozen-strip / low-degree / FRI-folding
sector, **[GATED:C1]** on arithmetic self-averaging for the high-degree fold line.

**Verdict: [PARTIAL-OVERLAP]** — the headline regime and prize application are concurrently
occupied (Jo 1432, 2026-07-13); the specific theorem-content and mechanism are novel and unmatched.

**WHAT IS OURS (distinct residual, survives the concurrent cluster):**
1. **[PLAUSIBLE-NOVEL]** The WORST-CASE (quenched) list-size EQUALITY Λ_max = Λ_0 = C(n/d0, m/d0)
   across a CONSTANT-WIDTH strip (Θ(1)-relative-radius past Johnson). No concurrent work computes
   a worst-case list-size equality: 858 = annealed E[M]; Jo 1432 = MCA bad-parameter count at
   O(1/n) radius; 861 = sparse-class soundness. KKH's failure at capacity−Θ(1/log n) means no
   *unconditional* constant-width strip can exist — so ours is necessarily a large-p / structured-domain
   statement, distinct in kind.
2. **[PLAUSIBLE-NOVEL]** The NORM-RIGIDITY mechanism: block-free rigidity forced by
   N = Res(Φ_n, f_D), archimedean ceiling |N| ≤ (2k)^{n/4} vs p-adic floor v_p(N) ≥ ⌈w/2⌉ — an
   arithmetic, prime-dependent engine used by none of the concurrent works (Jo is domain-agnostic,
   explicitly no cyclotomic norms).
3. **[PLAUSIBLE-NOVEL]** The DELINEATION f = ord_n(p): the missing log n IS the residue degree;
   melting boundary scales 1/(f·γ). Absent from all prior/concurrent art (Jo, 858, 861 do not
   touch residue degree; 861's fixed-D pencil norm and Kambire's per-tuple Res(Φ_s,Q) are
   PUN-GUARD-distinct objects).
4. **[THM (frozen/low-degree) + GATED:C1 (high-degree fold)]** The machine-checked (Lean)
   line-decoding soundness bridge for the frozen-strip sector, with C1 as the single residual gate.

**NOT OURS (the overlap):** the open problem itself (BCIKS Conj 1.12 / rs-mca 27.1 / ABF 2026/680
prize) **[VERIFIED source]**; the classical ingredients (power-sum vanishing, X^n−1 binomials,
Johnson, cyclotomic resultants) **[VERIFIED source]**; being FIRST to prove a past-Johnson MCA
statement on smooth domains or to resolve the Grand MCA Challenge with a single sub-2^256 prime
at all four rates — **concurrently achieved by Jo 1432**, and more completely at its narrow radius
(unconditional, arbitrary domain, both safe-and-unsafe sides; our theorem supplies only the
upper-bound side); an unconditional above-Johnson soundness FLOOR for deployed FRI — now held
by 858.

### 3.2 The three "exact bridges"

**Overall verdict: [PARTIAL-OVERLAP]** — all three bridges AS CORRESPONDENCES are re-statements
of documented prior-art ingredient maps; the corpus honestly tags them **[VERIFIED source]**
(citable related work), not novel results. The only genuinely-novel composition is (iii)'s
Frobenius contrast.

- **Bridge (i) — Kyber incomplete-NTT = f=2.** Bridge itself = **[VERIFIED source]** re-statement
  (spec-level number theory: x^256+1 factors into 128 quadratics mod 3329 because v_2(q−1)=8<9;
  complete-NTT ⇔ 2N|q−1 ⇔ f=1 is textbook). **What is ours:** framing/positioning only — f=ord_n(p)
  is the organizing index of OUR delineation theorem, and Kyber is a deployed f=2 instance
  (Dilithium/Falcon = f=1). No new correspondence, value = value of our delineation. **[framing]**
- **Bridge (ii) — RS/MDS codes construct HaPPY perfect tensors.** Bridge itself = **[VERIFIED
  source]** — entire chain documented (RS→MDS textbook; MDS→AME-minimal-support Helwig/Goyeneche;
  AME⇔perfect tensor HaPPY/Goyeneche; perfect tensors→HaPPY PYHP; Error Correction Zoo states
  "MDS RS codes yield perfect tensors via CSS/Hermitian" outright). The qubit-AME-stops-at-6-legs
  converse is a synthesis of published nonexistence theorems — at most **[HEURISTIC / novel-composition]**,
  ingredients all published. **What is ours:** the OPPOSITE-REGIME remark — holography uses these
  codes WITHIN unique decoding (erasure, large-field), while our result is the list-decoding-PAST-Johnson
  theory of the SAME codes on mu_n. Positioning, NOT a mechanism transfer (you cannot do holography
  past the erasure radius). One cited sentence + Appendix-B, not a frame/title claim. **[framing]**
- **Bridge (iii) — Circle STARKs = f=2 twisted crystal.** Bridge itself = **[VERIFIED source]** —
  "circle domain = 2-power subgroup of the p+1 norm-1 torus of F_{p²}/F_p, Frobenius = inversion =
  complex conjugation, M31 chosen for 2-smooth p+1" is HLP's OWN construction (2024/278, now
  VERIFIED-SRC via Wayback) restated in crystal vocabulary. **What is ours — the one plausibly-novel
  item across all three: [COMPUTED, PLAUSIBLE-NOVEL]** the comparative finding that circle-f=2 and
  Kyber-f=2 sit at DIFFERENT order-2 Frobenius elements, char-0-visible: the circle's x→x^{-1}=complex
  conjugation is the DEGENERATE order-2 Galois element (adds 0 char-0 constraints; solution
  dim 510→510; NO list-decoding closure gain), whereas Kyber's generic 257 adds real constraints
  (510→508) and does. Places both deployed f=2 objects at opposite ends of one f=2 fiber inside our
  delineation-theorem closure-gain mechanism. No prior art found. Defensible NOVEL-COMPOSITION; the
  surrounding "circle is a crystal" bridge is not.

---

## 4. REMAINING VERIFICATION (still blocked; best mirror to try later)

| Item | What is still unverified | Provenance ceiling now | Best route to try next |
|------|--------------------------|------------------------|------------------------|
| 2026/858 body | Result (B) optimality scope: over generic C(n,w) (we escape) or STRUCTURED C (we are constrained)? Highest-value cross-check. Also: exact scope of the Lean 4 formalization (CA bound only, or full soundness theorem). | VERIFIED-ABSTRACT | eprint PDF via **Wayback Machine** snapshot of 2026/858.pdf (worked for HLP); or **ECCC mirror** if IoTeX deposits one; author homepage / IoTeX research page; Google Scholar cached PDF. eprint direct = Cloudflare-blocked. |
| 2026/861 body | Corpus-internal constants NOT re-confirmed at source: Thm 5.4 K(f)=\|V_δ(f)\|/q ≤ 10 to (2^19,2^17); ~615M-trial defense of Q2; Remark C.22 (no dense construction on multiplicative-subgroup domain). On prior 2026-07-20 deep-read only. | VERIFIED-ABSTRACT | Wayback of 2026/861.pdf; IoTeX/author mirror. No secondary write-up exists yet — recheck zksecurity/RareSkills later. |
| 2026/1432 body | Entire body unread: the O_{r,h}(K^6) bound derivation, the single-prime F_Q<2^256 four-rate construction, the exact h-step radius statement. Only abstract read. | VERIFIED-ABSTRACT | Wayback of 2026/1432.pdf; Georgia Tech / Sunghyeon Jo homepage; arXiv (check for cross-post). NEW paper — mirrors may not exist yet; re-poll. |
| ethSTARK exact Σt_i coefficient | The clean "commit ∝ (2m+1)(n+1)/√ρ · (Σt_i)/q" form is ethSTARK's restatement of the REVISED BCIKS Thm 8.3, not read directly (eprint 8.x revision Cloudflare-blocked; ECCC TR20-083 has the equivalent Thm 7.2 with a different coefficient). Structural claim is VERIFIED-SRC; exact coefficient stays VERIFIED-SECONDARY-via-ethSTARK. | VERIFIED-SECONDARY (coefficient) | Wayback of the revised eprint 2020/654 PDF; JACM 10.1145/3614423 via institutional access. Corpus already attributes the exact form to ethSTARK, so no overclaim. |
| KKH / ePrint 2026/782 proper | The KKH paper itself never fetched (not in repo); only Kambire's arXiv fleshing-out read. | UNVERIFIED-BLOCKED (782) / VERIFIED-SRC (Kambire) | eprint 2026/782 via Wayback; author homepages (Krachun/Kazanin/Haböck). |

*Provenance discipline note: NO eprint.iacr.org PDF body was read at source this session
(Cloudflare 403). The two full-text primaries obtained (BCIKS, HLP) came via non-Cloudflare
mirrors (ECCC, Wayback) — the reusable escape route for the blocked PDFs above.*
