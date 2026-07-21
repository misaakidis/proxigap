# Review: citations, attribution, and scope honesty of `tex/` (2026-07-21)

*Review-only audit (no edits made) of `tex/main.tex`, `tex/sections/*.tex`, `tex/refs.bib`
against the lit sweeps, `map_680.md` (terminology), `paper_background_pre_session.md §7`
(attribution/missing cites), `fetch_OSV_Shkredov_2003.md` (OSV scope), and the Lean status
(`lean_status.md`, `proof_completion_sweep.md`). Format per item: location / severity /
problem / fix. Blockers first.*

---

## BLOCKERS (fix before circulation)

### B1. Johnson-radius list bound miscited to BCIKS20
- **Location:** `21-capacity-map.tex` line 12 (`\S\ref{sec:capacity}`): "Up to the Johnson
  radius $1-\sqrt\rho$, the list size $\Lambda_{\max}$ is polynomial in $n$ for every word and
  every code~\cite{BCIKS20}."
- **Severity:** HIGH (attribution).
- **Problem:** The polynomial list-size bound up to the Johnson radius is the **Johnson
  bound / Guruswami–Sudan** result, not BCIKS20. BCIKS20 proves **proximity gaps**
  (correlated agreement for lines) up to Johnson — a different statement (correctly used in
  the *next* sentence and in the intro). As written, the flagship classical list bound is
  attributed to the wrong paper.
- **Fix:** Cite the Johnson bound (Guruswami–Sudan for RS list decoding) for the
  $\Lambda_{\max}$-polynomial claim; keep `\cite{BCIKS20}` for the line dichotomy only. Add a
  Guruswami–Sudan (or Johnson) entry to `refs.bib`.

### B2. The vanishing-sums classification is used but uncited (flagship char-0 theorem)
- **Location:** `10-system-and-decomposition.tex`, proof of `\cref{thm:char0}` ("by the
  classification of vanishing sums of roots of unity of prime-power order the minimal
  relations are exactly $\eta+(-\eta)=0$"); also `90-lean-artifacts.tex` ("the antipodal
  vanishing-sum lemma").
- **Severity:** HIGH (load-bearing, uncited).
- **Problem:** The reduction rests on the classification of vanishing sums of roots of unity
  of prime-power order — **Conway–Jones (1976)** / Mann / **Lam–Leung** — which is not cited
  anywhere. `grep` confirms no `\cite` and no Conway/Jones/Lam/Leung mention in the tex.
- **Fix:** Key and cite **Conway–Jones 1976** (and/or **Lam–Leung**) at the point of use in
  `\S\ref{sec:system}` and the appendix. Both are already in the `refs.bib` TODO list.

### B3. `thm:dense-zone` unconditionality rests on an unwritten adaptation
- **Location:** `22-dense-zone-theorem.tex`, `\cref{thm:dense-zone}` (stated as an
  unconditional Theorem) and its `\begin{proof}[Outline]`; consumed by
  `12-annealed-theorems.tex` (`\cref{prop:annealed-anchor}`), `13`-, and the field-design
  guarantees in `23-consequences-and-field-design.tex` ("without appeal to \cref{conj:SA}").
- **Severity:** HIGH (scope honesty of a headline unconditional result).
- **Problem:** The proof outline's core step — "the spectral treatment of Shkredov, adapted
  from the single power-sum constraint to the two constraints" — is, in the corpus, a
  **structural/[DERIV]** transfer (`annulus_R3_extension.md`: the operator analogue is "well
  defined … modulo verification"; `osv_missing_input_II.md §6` *asserts* unconditionality but
  does not write the adaptation). Adapting Shkredov's convolution-operator bootstrap from the
  additive third energy (two *linear* constraints) to the two-constraint parabola (one linear
  + one quadratic, operator on $\{(a,a^2)\}$) is non-trivial and is not written out. As a
  Theorem it must be complete; as an outline it is a "we adapt" claim.
- **Fix:** Either (a) supply the full adaptation (the spectral bootstrap with $\Rk2$ exact +
  the OSV pointwise input), or (b) explicitly downgrade to "we adapt Shkredov's method;
  details will appear separately," and re-tag downstream "unconditional" claims accordingly.
  Do **not** leave §23's "without appeal to \cref{conj:SA}" resting on an unverified step.

*(B1, B2 are clean citation fixes; B3 is a completeness/honesty check on the paper's one
unconditional analytic theorem.)*

---

## MEDIUM

### M1. §13.1 spectral "equivalent form" is muddled and reads against §11.3
- **Location:** `13-self-averaging-conjecture.tex` §"Equivalent form."
- **Problem:** (i) "The count $\Rk3$ is the diagonal of the correlation $\langle
  C_J,C_{J'}\rangle$" is inaccurate: per `paper_background §3.8`, $\Rk3=\sum_{J,J'}\langle
  C_J,C_{J'}\rangle/\text{const}$ (the **full** sum), while the near-diagonal target is the
  **frame potential** $\sum_{J,J'}|\langle C_J,C_{J'}\rangle|^2$ — a distinct, higher object.
  As written it conflates the first moment ($=\Rk3$) with the second moment (the large-sieve
  face). (ii) There is a stray unmatched `)` after "$\sum_i j_i\equiv\sum_i j_i'$)". (iii)
  Presenting the frame-potential near-diagonality as the "equivalent form" sits in apparent
  tension with `11-boundary.tex §"Why second-moment methods do not suffice"` (which says any
  second-moment inequality only reproduces the triangle bound) — both are correct (it is an
  equivalent *form*, not a provable *route*), but the reader needs that distinction stated.
- **Severity:** MEDIUM.
- **Fix:** Rewrite per `§3.8`: $\Rk3=\sum_{J,J'}\langle C_J,C_{J'}\rangle$; the large-sieve
  face is the near-diagonality of $\sum|\langle C_J,C_{J'}\rangle|^2$; note explicitly that
  this face is equivalent to the conjecture but (§11.3) not attainable by second-moment
  methods. Fix the stray paren.

### M2. Abstract "sole remaining input needed for the worst-case bound"
- **Location:** `00-abstract.tex` ("it is the sole remaining input needed for the worst-case
  bound"); echoed in `01-introduction.tex` (\S Results) and `13` (\S"What is known").
- **Problem:** True for the **counting** bound $\Rk3\le Cn^3$ (the base of the interleaving
  reduction). But the **full** worst-case list challenge is at agreement $m=\Theta(n)$
  ($w=\Theta(n)$), which — as `30-discussion.tex` correctly admits — "requires, beyond
  \cref{conj:SA} at the base of the interleaving tower, the analogous control at the higher
  levels, which we have not established." The abstract's unqualified "sole remaining input …
  worst-case bound" can be read as claiming conj:SA alone closes the list challenge.
- **Severity:** MEDIUM (scope).
- **Fix:** Qualify: "the sole remaining input for the counting bound $\Rk3\le Cn^3$ (the base
  case of the interleaving reduction)," and cross-reference §30's higher-level caveat.

### M3. AlievSmyth2012 over-attribution; general principle is Laurent/Manin–Mumford; the $3\mid n$ fact is ours
- **Location:** `10-system-and-decomposition.tex` (after `thm:char0`: "effective forms of
  that principle~\cite{AlievSmyth2012} show there are no isolated non-diagonal torsion
  solutions of any order, and the only positive-dimensional family … is present when
  $3\mid n$"); `01-introduction.tex` line 122 ("effective forms of the Manin–Mumford property
  for tori~\cite{AlievSmyth2012}").
- **Problem:** (i) The *general principle* (a fixed subvariety of a torus meets torsion in a
  controlled way) is **Laurent's theorem** (Manin–Mumford for $\mathbb{G}_m^n$); Aliev–Smyth
  is a specific effective roots-of-unity result — verify it actually yields "no isolated
  non-diagonal torsion of any order." (ii) The specific "$3\mid n$ / no positive-dimensional
  family otherwise" statement comes from the corpus's **own computation**
  (`thmL_N0_computation.md`), not from Aliev–Smyth; attributing it to \cite{AlievSmyth2012}
  over-credits the reference.
- **Severity:** MEDIUM (attribution).
- **Fix:** Cite **Laurent** for the general principle; keep Aliev–Smyth as "an effective form"
  only if verified; attribute the $3\mid n$ classification to the paper's own computation (or
  to the Conway–Jones structure). Note: for $n=2^v$ the paper does **not** use any of this —
  it uses the elementary antipodal argument — so this whole passage is orientation and should
  be flagged as such.

### M4. Verify ePrint 2026/782 authorship (Kambiré-vs-KKH ambiguity in the corpus)
- **Location:** `refs.bib` `@misc{KKH2026}` (authors "Krachun, Kazanin, Hab\"ock", title
  "Failure of Proximity Gaps Close to Capacity", 2026/782); used in `01`, `21`.
- **Problem:** The corpus attaches **2026/782 to two different works**: the dominant
  attribution is KKH / near-capacity failure (`CORPUS.md:206`, `ethereum_fri_pcs.md:45`,
  `layer2_discussion_log`), but `core_object.md:159` writes "(KKH `2026/782` / Kambiré)" and
  `core_object.md §12` + `targetE_relative_norm_exact.md` attribute a **resultant**
  construction to "Kambiré/2026/782" — a different topic. The paper's usage (near-capacity
  proximity-gap failure) matches the dominant reading, but the author names and the
  Kambiré collision are unverified.
- **Severity:** MEDIUM (verify against the actual ePrint).
- **Fix:** Confirm the true authors/title of 2026/782 from the ePrint; reconcile the corpus's
  Kambiré-vs-KKH usage so the `\cite{KKH2026}` is correct. (If Kambiré's resultant is a
  *different* ePrint, correct the notes — not the paper.)

---

## MINOR

- **L1 — "decoupling" uncited.** `01` line 107 ("efficient congruencing~\cite{Wooley2019EC}
  and decoupling"): add **Bourgain–Demeter–Guth**.
- **L2 — quadratic VMV attribution.** `01`: the $k=2$ (quadratic) mean value is classically
  **Hua's inequality**; efficient congruencing / BDG is the general-$k$ tool. Rephrase, or cite
  Hua for the quadratic case, so Wooley2019EC is not read as the source of the $k=2$ result.
- **L3 — Mansfield–Mudgal range.** `01`: MM requires $|A|\ll p^{1/2}$ (strictly sub-critical);
  "a bound weaker than the diagonal at the critical size" should read "for sparse sets below
  critical size."
- **L4 — CorvajaZannier2008 entry.** The bib entry is the *Vojta/function-field integral
  points* paper; the "gcd estimates of Corvaja–Zannier type" the intro gestures at are the
  S-unit/gcd papers. Cited "for orientation only," so low, but verify it is the intended work.
- **L5 — "self-averaging" is physics-derived.** `map_680.md` discourages physics imports as
  primary jargon (names "quenched"). The paper **does not** use "quenched" (good; uses
  "worst-case" throughout) and defines "self-averaging" and disclaims the physics theory
  (§13.3, §30). Acceptable, but note the policy's spirit; the term is now the paper's coinage.
- **L6 — OSV scope citation.** `22` uses OSV correctly and *in scope* (per
  `fetch_OSV_Shkredov_2003.md`: Thm 1.1 is uniform over coefficients; **Lemma 3.7 (binomials)**
  covers $f=ax^2+bx$ with $a,b$ ranging over $\mathbb F_p^\ast$ uniformly; $\eta_2(1/14)=1/54$
  at $\tau=\sqrt p$). Optional: cite the binomial Lemma 3.7 explicitly, since that is the exact
  case used. **No scope violation** — this is the one citation that is exactly right.
- **L7 — BCIKS20 bib formatting.** `journal = {IEEE FOCS / J. ACM}` — pick one venue.
- **L8 — pole discrepancy (notes only, not in paper).** Internal notes disagree on the excess
  generating-function pole: `1/8` (`WickLayer`, `rung_as_norm_divisibility.md`) vs `1/4`
  (`broader_implications_symmetries.md`, `excess_measure_coefficients.md`). The paper wisely
  states only "single-exponential / rational generating function" without a pole (`12`). Keep
  it that way until the notes are reconciled; do **not** commit to a pole in the paper yet.

---

## Missing-citations list (Task 2)

**Needed by current prose/proofs (must add):**
| cite | needed at | why |
|---|---|---|
| Conway–Jones 1976 (and/or Lam–Leung) | §10 `thm:char0`, §90 | vanishing-sums classification — load-bearing, uncited [B2] |
| Johnson bound / Guruswami–Sudan | §21 | the polynomial Johnson-radius list bound [B1] |
| Bourgain–Demeter–Guth (decoupling) | §01 | "and decoupling" [L1] |
| Laurent (Manin–Mumford for tori) | §10, §01 | general torsion principle; AlievSmyth is only the effective form [M3] |
| Hua (optional) | §01 | the quadratic ($k=2$) VMV is classical [L2] |

**Already keyed, cited for orientation only (verify, don't necessarily use):** Sinnott1984,
FerreroWashington1979, CorvajaZannier2008 (verify L4).

**In `refs.bib` TODO but NOT referenced in current prose** (defer until sections need them):
Bourgain–Glibichuk–Konyagin 2006, Levin (Invent. 2019), Silverman (NYJM 2004), the ABF680
July-2026 update, and ePrints 2025/2046, 2026/858, 2026/861, 2026/1432. The current draft does
not make claims that require these (e.g. §21 does not assert the capacity-conjecture disproofs
with a cite), so they are genuinely deferrable — the TODO is not blocking.

---

## Scope-honesty summary (Task 3)

- **Does the paper imply the prize is closer to resolved than it is?** Mostly **no** — the
  abstract, §21.2, §22 `prop:no-crossing`, and §30 are candid ("does not resolve," "does not
  prove \cref{conj:SA}," "partial range," list-size $\neq$ correlated-agreement). The residual
  risks are: **B3** (dense-zone unconditionality resting on an unwritten adaptation, which §23
  then leans on), **M1** (§13.1's muddled equivalent form), and **M2** (abstract's "sole
  input" over-reading). Fixing these keeps the honest framing intact.
- **Katz/monodromy framing & "family grows with the conductor":** **accurate and not
  overclaimed.** §01/§11/§13 correctly state that Katz–Tiep/Katz-CE/FKM govern the *individual*
  sums but do not cover the critical-density family because it grows with the conductor
  (`~d^{2\kappa-1}$ sheaves, $d\sim\sqrt p$) — matching `paper_background §3.7`. The one fix
  is M1's internal muddle in the spectral restatement.
- **Intro related-work paragraph:** fairly represents borrowed-vs-new, with the caveats above
  (B1 Johnson misattribution, M3 AlievSmyth over-attribution, L1/L2 congruencing/decoupling).
- **Lean appendix (§90):** **accurate.** All four listed items are Lean, 0-sorry, on standard
  axioms (verified this session: `WickLayer` builds 0-sorry on `[propext, Quot.sound]`;
  `CharZeroVacuity`, `Char0Count`/`Char0Assembly`/`Char0Fibre` (E_ℂ unconditional),
  `DiagonalCount`/`D3Assembly`, `ConverseBase` all build 0-sorry — the apparent `sorry`
  matches in Char0* are the words "no `sorry`" in comments). The claim "complete, no unproved
  steps, standard axioms" holds. Minor: some modules use *fewer* axioms (no `Classical.choice`).

## Terminology / residual-numbers / attempts check (Task 4)

- **Invented terminology:** none against `map_680.md`. No "quenched," "persistent sector,"
  "adversarial $Z$," "$\varepsilon_{\mathrm{ll}}$," "condensate," or "gas" in the tex.
  "self-averaging" is a defined coinage (see L5).
- **Residual measurement numbers:** none. §12 explicitly says "We do not reproduce the
  numerical data here"; no stray decimals/valuations/`1e-` constants in the sections (grep
  clean). The primes in §23 and exponents in §22 are design parameters / theoretical
  thresholds, not measurements.
- **Unproductive attempts:** none narrated. §11 frames obstructions structurally (not as
  "we tried X and failed"); §13.3/§30 honestly note the un-attempted variance computation.
  No slipped-in dead-end accounts.
