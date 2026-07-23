# C1 / Self-Averaging — Final Verdict, Round of 2026-07-23

*Post-judge synthesis. Three adversarial judges (overclaim / scale / route-liveness) returned
OVERCLAIMS / OVERCLAIMS / SOUND-WITH-CORRECTIONS. Every non-frivolous finding is applied below;
a consolidated corrections ledger is in §6. Every claim is epistemically tagged per
RESEARCH_METHODOLOGY.md §3. Impossibility results are recorded as first-class NEUTRAL structural
lemmas (§6 methodology), not as failures.*

---

## (1) Verdict — one line

**STILL OPEN.** [OPEN] The quenched (worst-case-over-generators) bound on the folding-vulnerable
high-degree family is unproved; the annealed (average-over-generators) bound is proved **[THM,
Lean — B8]**. This round did **not** close it and produced **no counterexample** in any cell
searched. It sharpened the reduction (pinned the required moment order and proved every
bounded-order moment strictly too weak) and added accessible-scale evidence, but did **not** move
the object 4× deeper as the pre-judge draft claimed — the deeper-scale run does not exist in any
committed artifact (§6 R1). The gap is unchanged in kind: **one residual factor log n** (the
mean→max / annealed→quenched step).

---

## (2) The three routes

### Route A2 / second-moment → exponential-moment

**Established (pre-round) [THM / DERIV, unchanged, verified at source]:**
- Annealed first moment `E_{f₂}[N̄] ≤ A(a) = C(n,a)·q^{k+1−a} ≪ 1` in-phase. **[THM, Lean — B8;
  VERIFIED-SOUND: `card_agreeOn_eq`/`card_agree_ge_le`/`card_generators_cluster_le`/
  `sum_generators_cluster_le` in LineDecoding.lean, sorry-free].**
- Injective coset-dictionary reduction `N̄ ≤ |Λ(C+⟨f₂⟩,≥a,f₁)|`; degree-stratified refinement gives
  poly(n) for deg f₂ < t but is **VACUOUS for the high-degree open family**. **[THM]**
- Elementary packing bound `N_t ≤ C(M,m₂+1)/C(t,m₂+1)` is **exponential** past Johnson — the honest
  combinatorial ceiling. **[THM, honest limit]**
- No spin-glass/concentration tool transfers: bounded-differences constant of N̄ is Θ(p), so
  McDiarmid/Efron-Stein give `Var ≤ O(np²) ≫ E²` — **vacuous on exactly C1's inputs**. **[DERIV,
  obstruction ledger]**

**Advanced this round:**
- **Sufficient-lemma reduction [DERIV]:** IF `E_{f₂∈Fam}[e^{sN̄}] ≤ exp(A(a)(e^s−1))` (uniform
  sub-Poisson MGF with the Lean annealed mean), THEN a Chernoff union over `M=q^n` generators gives
  `max_{f₂} N̄ ≤ T* = 1/(γ − H/log₂q) = O(1/γ)`. **[DERIV]**
  - **CORRECTED (§6 R6):** `O(1/γ)` is **NOT** n-independent / O(1). At the live open-residual
    γ-floor `γ_c ≈ H/(2 log₂ n)` (THE_RESIDUE.md line 74; the open window is
    `max(H/log₂p, H/(2log₂n)) ≲ γ ≲ 1/8`), `O(1/γ) = Θ(log n)` — i.e. the reduction **reproduces
    the one-factor-log-n gap, it does not remove it.** The numerically "n-flat" `T*` values
    (21.9→23.4→23.85) were computed **holding γ fixed** while sweeping n; that is arithmetic on the
    capacity law at a constant γ away from the open window, not evidence about the asymptotic
    quenched bound over the open γ-region. "n-INDEPENDENT" and "indeed O(1)" are **withdrawn**.
- **Strict moment separation [DERIV]:** the second moment is categorically too weak. Chebyshev/
  Paley-Zygmund over the family gives `T_cheb = μ + √(M·Var) = exp(Θ(n log q))` (`log₂T_cheb`
  368→1472→5888, linear in n). Dichotomy `√M` (2nd moment) vs `log M` (MGF): only the full MGF
  converts M's cardinality into an additive `T·log` term. **[DERIV, new]**
- Measurement (exact kernel, n=16,k=5,a=8): in-phase concentration deepens (`E[N̄]`
  0.370→0.0086→0; MAX 3→1→0) but **relative variance Var/E² DIVERGES 2.56→116→∞** — Chebyshev-style
  relative concentration fails precisely where C1 lives. Gas control p=97: Fisher Var/mean=1.029,
  MAX=5. **[MEASURED, exact — n≤16 consistency scale only]**

**Exact remaining blocker [OPEN]:** the required sub-Poisson MGF is **FALSE on the raw family** —
near-codeword generators have `N̄=|F|=p`, and their `e^{sp}` term dominates at the Chernoff-optimal
`s*=Θ(n log q)` even at fraction `q^{−n}`. Two banked obstructions bear directly and were
**not cited in the pre-judge recommendation (§6 R2):**
- **[THM, elementary — STATUS_high_degree §T3]:** the max-over-f₂ moment method loses `q^{(n−a+1)/r}`
  for bounded order r; **poly requires r=Ω(n) moments = the full worst case.** A sub-Poisson MGF
  controlled to `s*=Θ(n log q)` **IS** r=Ω(n)-order moment control — so the "clean sufficient lemma"
  is tantamount to the full worst case (as-hard-as-C1), not a reduction to something weaker.
- **[MEASURED — rem_extreme_value §4.2, banked in C1 map B.3]:** for the analogous max-of-count
  object the moment ladder **never converges (k*>128) when A≲1** — the deep-constant-gap regime C1
  lives in. The round's own n=16 data (Var/E²→∞ in-phase) is measured evidence the MGF's
  concentration fails in the target regime.

The honest reduced statement: *quenched N̄=O(1/γ)=Θ(log n) ⟸ sub-Poisson MGF WITH the near-codeword
blowup separately discharged.* That discharge is the near-codeword carve-out, **VACUOUS on the
folding-vulnerable {wt(e_o)/n>γ} line** (deg e_o∼n/2 AND wt/n∼2δ*>γ). A2 lands on the identical wall
reached from the moment side. **[OPEN]**

### Route E2 / DIRECT WORST-CASE on the open high-deg high-wt fold family

**Established (pre-round) [MEASURED-exact, unchanged]:**
- Exact p-independent k-subset kernel validated against full `p^k` brute force on all generator
  classes. **[MEASURED-exact / VERIFIED]**
- On non-blowup open leaders, **sporadic N̄ stays 0–1 and |Γ| stays 1–2** at every cell up to n=64.
  Blowup `N̄=|F|=p` occurs on carve-out controls (adv680/near-cw/antipodal) **and on the odd-part
  e_o coset generator itself** (see CORRECTION below), all translation-discharged. **[MEASURED]**
- Reduction `N̄ ≤ |Γ|·Λ0` held on every non-blowup open row (Λ0=1). **[MEASURED confirms THM T1]**
- The prior Track-3 "N̄=n+2=Θ(n)" claim is **[RETRACTION]** — it measured a counting convention on
  the degenerate adv680 near-codeword carve-out, not the open family.

**Advanced this round — CORRECTED (§6 R1, R3, R4, R5):**
- Direct measurement of open-family sporadic N̄ over the coset-representative generators. **True
  reach: n = 16, 32, 64 (k=2 ladder, THREE points) and n = 16, 32 (k=4 ladder, TWO points)**
  (`experiments/open_family_gamma_out.txt`; script cells `[(16,2,4),(32,2,4),(64,2,4)]` and
  `[(16,4,6),(32,4,6)]`).
  - **The pre-judge claims "extended to n=256 (4× deeper)", "five rungs 16→256", "α=0.000 across
    five rungs", and "RAN EXIT 0" are RETRACTED (§6 R1):** no committed script defines an n=128 or
    n=256 scale and `open_family_gamma_out.txt` contains zero occurrences of 128 or 256. Where an
    n=256 ladder does exist (the RETRACTED Track-3 `track3_growth.py`), it measures raw
    total-agreement `N̄=n+2=258` on the adv680 carve-out — i.e. GROWTH on the retracted object, the
    opposite of "flat at 1." The pre-judge synthesis pasted the retracted ladder's *reach* onto the
    sporadic object's *value*; this re-commits the exact over-read the Track-3 retraction corrected.
  - Honest fit: on non-blowup open leaders `N̄` is flat at 1 and `|Γ| ∈ {1,2}` for n≤64;
    the fitted exponent α=0.000 is from **3 points (k=2)** / **2 points (k=2 for N̄; k=4 has 2
    points)**, not 5.
  - **The odd-part e_o coset generator does NOT sit at |Γ|=1:** `open_oddpart` blows up to `|Γ|=p`
    at n≥32 (n=32 |Γ|=108161=p; n=64 |Γ|=1906241=p; n=32,k=4 |Γ|=2718817=p) with sporadic N̄=1
    (carve-out, translation-discharged). The flat |Γ|=1 floor is the max over **non-blowup random
    leaders**, not the odd-part generator. **Do not attribute "|Γ|=1 at every rung" to "the true
    odd-part e_o generator"** — report `|Γ| ∈ {1,2}`.
  - **Object naming (§6 R5):** two distinct objects must not be merged under one "e_o" banner:
    (i) coset-rep sporadic-N̄/|Γ| ladder on `μ_n`, deg n−1, wt/n≈0.75–0.97 (`open_family_gamma.py`,
    n≤64); (ii) descent e_o degree/weight structural checks on `μ_{n/2}`, deg≈n/2, wt/n≈0.44–0.50
    (`descent_e2_validation.py`, C1/C2/C3 checks, not a growth ladder). The flat-N̄ ladder is object
    (i); the "deg n/2−1, wt/n 0.44–0.50" line is object (ii).
- **Phase (§6 R3):** **every E2 ladder cell at n≥32 is out of phase** (in-phase threshold ∼2^n
  vs primes chosen tiny to fix the annealed mean; all rows labelled OUT(gas-alive)). There is **no
  in-phase worst-case measurement above n=16.** "Floor holds even out of phase" overstated — the
  entire accessible ladder is out of phase for n≥32.

**Exact remaining blocker [OPEN]:** n≤64 **cannot separate O(1) from a slowly-growing poly(n) whose
leading term is 1** (fundamental scale wall; deployed in-phase needs p∼2^200, n∼2^12–2^16). The
ladder additionally (§6 R4) **holds (k,m,w) fixed while growing n, so ρ=k/n→0** (0.31→0.06→0.03) —
it degenerates toward a trivial low-rate corner. At the **deployed rate ρ=1/2**,
`a=(1−δ*)n > n−k`, so by the covering-radius bound the coset-leader sporadic N̄ **≡ 0 identically**
(open_family_gamma_computation.md §0/§5; measured n=16,k=8: open worst N̄=0). **The sporadic object
carries NO worst-case mass at deployment**; the deployed C1 difficulty moves entirely to `|Γ|` and
the persistent class `L̄`, which this ladder does not track at n≥32 in-phase. E2 supplies
right-object/right-generator evidence FOR C1 at a fixed-k/ρ→0 consistency scale, but proves nothing
asymptotic and crosses no mean→max gap. **[OPEN]**

### Route Monodromy / AG (sporadic-variety + Kummer-twist sheaves)

**Established [THM / DERIV, unchanged]:**
- Geometry is as good as possible: `V_{m,w}` is a complete intersection, dim=m−1−w, deg=w!; at w=2
  the Gram is `(I+J)/2`. **`V_{m,2}` is absolutely irreducible for all m≥4** — the symbolic basis is
  the **rank-of-Gram argument** (`(I+J)/2` has full rank m ⇒ the quadric has rank ≥3 for m≥4 ⇒
  absolutely irreducible); the committed `sporadic_variety_irred.py` supplies **corroborating
  Lang-Weil count-ratio numerics at sampled (m,p)**, not the universal symbolic proof (§6 R7).
  **[THM (rank-of-Gram) + MEASURED (Lang-Weil corroboration)]**
- Variety reproduces sporadic subsets exactly, 36/36 cells. **[VERIFIED]**
- DIRECT count route delivers poly only for m=4; for the worst case m∼n/2 the Lang-Weil count is off
  by `n^{Θ(n²)}`. Even full Katz square-root cancellation reaches only γ>1/4, inside the proved
  region. **[DERIV, main negative]**
- Missing tool named and confirmed absent: `#(V∩μ_n^r)` for a complete intersection of dim≥2 at
  n∼√p — **[NOT-FOUND, two literature sweeps]**.
- **Monodromy Layer 1 PROVED** (twist family big monodromy; E1/E2/E3 exact; `G_geom⊇SL₂`).
  **[PROVED]**
- **Monodromy Layer 2:** per-class GKR orthogonality equals the banked triangle `d^5`; the `d^5→d^4`
  saving needs a d-uniform Tannakian large sieve at critical density = the √p wall = Bourgain P5.
  The **diagonal [2]-descent half is now [THM]** (A0(5) distinctness, V_minus1 distinctness,
  Katz-Tiep identification verified 1.1e-14); the **JOINT / w-uniform half is [OPEN]**.
- Residual measured-only edge E5: band exceeded (2.03–2.87), recorded as extreme-value growth.
  **[MEASURED-ONLY]**

**Status this round (§6 R9):** no new AG computation. Status is **[OPEN, live — one diagonal half
[THM], joint half open]**, NOT a flat "[OBSTRUCTION]": the pre-judge §2 "[OBSTRUCTION] at two walls,
status unchanged" understated a route the authoritative C1 map ranks as live vehicle #2 with genuine
partial progress (proved diagonal [2]-descent). The joint Layer-2 half remains blocked at the √p
wall.

---

## (3) Single most promising route + precise next step

**CORRECTED (§6 R2, R8):** the pre-judge draft crowned the MGF-on-sporadic route "#1 most
promising / within reach" and demoted SDP-3 and monodromy Layer-2 to fallbacks. This **inverts the
authoritative same-dated ranking** (C1_convergence_and_bounds_map.md §4) with no new evidence that
the round's MGF work cleared the obstructions banked against its method-class. Restored ordering:

1. **Degree-6 character-SDP / SOS positivity (SDP-3).** **[OPEN, PARKED — live vehicle #1]** The
   last unexcluded *collective* mechanism; has exactly the union-bound shape `exponent_race` proves
   is required; the level-3 read-out at Lasserre level 2(B−1)∼log n is the single blocking item.
   Environment-limited but resumable. The missing factor realized as certificate degree, not
   height-exponent.
2. **Big-monodromy Layer-2 (w-uniform joint).** **[DERIV reduction; DIAGONAL half [THM]; JOINT
   OPEN — live vehicle #2]** The diagonal [2]-descent big-monodromy and A0(5)/V_minus1 distinctness
   are proved with a verified Katz-Tiep identification; the open half is the joint w-uniform
   monodromy large sieve (governs the moment axis, not directly worst-case N̄).
3. **MGF-on-sporadic (this round's A2 work).** **[OPEN, live but BLOCKED — supporting spadework,
   NOT within reach].** Its enabling sufficient lemma (sub-Poisson MGF to order `s*=Θ(n log q)`) is,
   by §T3, r=Ω(n)-moment control = **the full worst case**; rem_extreme_value gives measured
   evidence against it at A≲1; and its tractability premise — that the |F| blowup is "provably
   absent on the sporadic object" — is **corpus-flagged [FLAG/OPEN]** (self_averaging_gate §4a: the
   raw-vs-sporadic N̄ input and the {γ−x} persistent-vs-sporadic classification "must be settled
   against LineDecoding.lean, not asserted") and is **VACUOUS on the actual open family e_o**
   (deg∼n/2, wt/n>γ). Removing one heavy-tail source from the sporadic *count* (definitionally) does
   **not** establish sub-Poisson control of all higher moments — the two were conflated. The route
   is not proved dead (T3 refutes bounded-order, not the r→∞ MGF-with-true-Poisson-MGF), but "a
   proof within reach" misrepresented a route whose enabling lemma is corpus-classified as
   equivalent to the target and measured to fail in the target regime.

**Precise next step (for route #3, the one concrete proof-not-measurement lever, honestly framed):**
attempt a sub-Poisson MGF bound for the **best-translate sporadic** N̄ on the high-deg high-wt line,
using B8's annealed mean as the Poisson parameter — but **first discharge the [FLAG/OPEN]
premise**: settle against LineDecoding.lean whether the sporadic count actually excludes the |F|
spike on e_o (measurements are consistent with it — open_oddpart n=32 has total |Γ|=p but sporadic
N̄=1 — but the corpus flags this unproved). If the spike genuinely lives only in the persistent/Z(f2)
part, the MGF obstruction *may* dissolve on the correct object; if not, the route inherits T3's full-
worst-case hardness. This is the only place a proof rather than more measurement is even candidate-
reachable, but it is gated, not "within reach."

---

## (4) Counterexample search — extent and license

**Extent this round:** adversarial glass-instance hunt over the two named danger strata plus the
open family. Object = sporadic best-translate N̄ (the true conjecture object, LineDecoding.lean L58).
Cells: n=16,k=5,m=8,w=3 (past-Johnson, δ=0.5>J=0.441) at gas-alive p∈{97,113,193,241} and in-phase
p=10337; n=32,k=4,m=8,w=4 at EXCEPTIONAL primes {1217,1249,2113,2273,2657}. Maximized over
f₁∈{zero,negdom,inversion-symmetric,random} and (on blowup candidates) over best-translate.

**Result:** **NO glass instance.** Sporadic best-translate N̄ = 1 on every open-family and every
inversion-closed (A=A⁻¹) generator in every cell. Tally: N̄=1 ×121, =2 ×4, =3 ×5, =6 ×1 (all non-1
on inversion-VALUE generators at gas-alive below-threshold p=97/113). The only N̄=p is the antipodal
condensate carve-out control, translation-discharged. **Zero SUPERLIN flags (n<N̄<p) anywhere.** One
honest adversarial signal: the inversion-symmetric-VALUE stratum is the warmest below-threshold
stratum (N̄ up to 6) but **collapses to 1 in-phase** (p=10337) — as C1 requires. **[MEASURED, exact
— scratchpad artifacts `scratchpad/inphase.out`, `scratchpad/exc32.out`; NOT committed to
`experiments/`; §6 R5-tally. Tag: the individual run outputs are verified; the aggregate
131-instance categorization is not independently reproducible from a committed file.]**

Additional caveat (§6 R-nit): translate minimization was actually exercised only on blowup
candidates (`raw>n`); on the open family N̄=1 is the raw value with **no translate applied**
(`inphase.out` shows "(no-translate)" on every open row). Harmless to the bound (translation only
lowers N̄) but the "maximized over best-translate" phrasing overstated the search performed.

**What it licenses:** evidence that the most natural algebraic glass candidate (the inversion-closed
stratum) does NOT glass in-phase, and that the exceptional-prime and open-family strata stay O(1) at
accessible scale. **What it does NOT license:** any asymptotic claim. A NO-COUNTEREXAMPLE at n≤32/64
is consistent with **both** O(1) and a poly(n) with leading term 1. It rules out a *catastrophic*
early counterexample; it cannot rule out slow super-poly growth beyond reach.

---

## (5) Scale caveat (load-bearing)

**n≤64 (and there is NO in-phase worst-case measurement above n=16) CANNOT separate poly(n) from
O(1).** Every affirmative number in this report — worst-case N̄=1, α=0.000, |Γ|∈{1,2}, MGF payoff
T*→24 — is either a fixed-k/ρ→0 consistency-scale measurement or pure arithmetic on the capacity law
at fixed γ, **NOT** a measurement of the open family at separating scale, and NOT at deployed ρ=1/2
(where the measured sporadic object is identically 0 by convention). Deployed in-phase requires
p∼2^200, n∼2^12–2^16, which is environment-limited and unrun. **No measurement in this corpus is
dressed as proof:** the sole [THM]s remain the annealed B8 (Lean, sorry-free), the elementary A2
sub-lemmas including the T3 moment-impossibility, the low-degree/near-codeword carve-outs, the
variety geometry (rank-of-Gram), and monodromy Layer 1 + the diagonal Layer-2 half. The quenched
worst-case bound on the folding-vulnerable family — the entire content of C1 — is **[OPEN]**, gated
on the one factor log n. The `O(1/γ)` MGF payoff, correctly evaluated at the open-window γ-floor
`γ_c≈H/(2log₂n)`, equals `Θ(log n)` — consistent with, not a closure of, that gap.

---

## (6) Corrections / retractions ledger (first-class, this round)

- **R1 [RETRACTION, MAJOR/FATAL — overclaim + scale judges].** The E2 headline "extended n≤64 →
  n=256 (4× deeper), N̄ pinned at 1 and |Γ|=1 at every rung n=16,32,64,128,256, α=0.000 flat across
  five rungs, RAN EXIT 0" is **retracted**: no committed script defines n=128/256 and
  `open_family_gamma_out.txt` has zero 128/256 rows. True reach: n≤64 (3 points k=2, 2 points k=4).
  The only place these values appear at n=256 is the already-RETRACTED Track-3 ladder, where the
  object *grows* (n+2). "4× deeper / RAN EXIT 0 / five-rung α fit" withdrawn.
- **R2 [DOWNGRADE, MAJOR — route-liveness judge].** MGF-on-sporadic demoted from "#1 most
  promising / within reach" to **[OPEN, live but blocked]**: its sufficient lemma is r=Ω(n)-moment
  control = full worst case (STATUS_high_degree §T3), with measured evidence against it
  (rem_extreme_value, A≲1). T3 and rem_extreme_value now cited in the recommendation.
- **R3 [CORRECTION, MINOR — overclaim + scale].** "Floor holds even out of phase" → the **entire
  E2 ladder is out of phase for n≥32**; no in-phase worst-case measurement above n=16.
- **R4 [CORRECTION, MAJOR — scale].** E2 ladder is a **fixed-k / ρ→0 consistency probe**, not
  deployed-regime evidence; at ρ=1/2 the measured sporadic object is **≡0** by covering-radius, so
  deployed C1 mass lives in |Γ|/L̄ (unmeasured at n≥32 in-phase).
- **R5 [CORRECTION, MINOR — overclaim + scale].** (a) Odd-part e_o coset generator **blows up to
  |Γ|=p** at n≥32 (carve-out, sporadic N̄=1); flat |Γ|=1 floor is on non-blowup random leaders;
  report |Γ|∈{1,2}, not "=1 at every rung", not attributed to "the odd-part e_o generator".
  (b) Two objects separated: coset-rep ladder (μ_n, deg n−1) vs descent e_o (μ_{n/2}, deg n/2,
  wt/n 0.44–0.50). (c) §4 tally is a scratchpad artifact, not committed; tag qualified.
- **R6 [CORRECTION, MAJOR — scale].** A2 `T*=O(1/γ)` is **not** n-independent/O(1): at
  γ_c≈H/(2log₂n) it is **Θ(log n)**. "n-INDEPENDENT", "indeed O(1)" withdrawn; the n-flat 21.9→24
  numbers hold γ fixed and are arithmetic, not asymptotic evidence.
- **R7 [CORRECTION, NIT — overclaim].** `V_{m,2}` irreducibility "for all m≥4" rests on the
  **rank-of-Gram** symbolic argument; the cited script runs **Lang-Weil corroborating numerics** at
  sampled m, relabelled accordingly.
- **R8 [CORRECTION, MINOR — route-liveness].** Live-route ranking restored to the corpus ordering
  (SDP-3 #1, monodromy Layer-2 #2, MGF #3), reversing the pre-judge inversion.
- **R9 [CORRECTION, NIT — route-liveness].** Monodromy Layer-2 reconciled: **[OPEN, live — diagonal
  half [THM], joint half open]**, not a flat "[OBSTRUCTION]"; §2/§3 inconsistency removed.
- **Prior-round [RETRACTION] carried forward:** Track-3 "N̄=n+2=Θ(n) as evidence FOR C1" measured a
  counting convention on the adv680 near-codeword carve-out, not the open family.

*Unchanged and VERIFIED-SOUND: the B8 Lean anchor is a genuine sorry-free theorem; the negative
[THM]s (T3/T4 vacuity, packing exponential-past-Johnson, second-moment insufficiency) are honestly
stated limitations; the top-line OPEN status is correct and fenced.*
