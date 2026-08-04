# PREDICTIONS.md — the standing registry of falsifiable predictions

Created 2026-07-29 (orchestrator). Every entry names: the prediction, its
source in the corpus, its test, and its status (OPEN / CONFIRMED /
REFUTED / FIRED-AND-SHARPENED). Rule: entries are never silently edited —
status changes append, with date and evidence. This file is the theory's
exposure; keeping it current is a standing duty of every round.

## A. Census-exact predictions (the theory's home turf — every new cell is a trial)

A1. **Anchored classification exactness.** Λ_max = C(B−1, ⌊t/D⌋) + 1
    with the two-branch fibre law, at every chain instance (n, q, p).
    Source: Anchored.lean + census. Test: every future census cell —
    including the v7_q2/q3 tail running on the user's laptop right now.
    Status: OPEN (26/26 so far; each new cell is a fresh trial).
    STATUS UPDATE (2026-08-04, R187 appendix): **REFUTED, AND THE ROW
    WAS STALE FOR THE WHOLE INTERVAL.** R71 banked
    A1.CEILING.FALSIFIED.CENSUS.DEGENERATE.AT.T.OVER.D.EQUALS.ONE:
    A1 is "FALSE AS STATED, BY A CHAR-0 COUNT", the repaired law is
    C(B, ⌊t/D⌋), and — the sharper point — THE 26/26 VALIDATION WAS
    DEGENERATE, every one of the 19 checkpoint cells sitting at
    t/D = 1 exactly, where the two candidate laws COINCIDE. So the
    row's own confidence statement is precisely what R71 refuted: the
    trials were not trials. The repaired law was later measured on the
    discriminating slice (task #57, A1.REPAIRED.LAW.HOLDS…): 7/10
    exact, 3/10 above prediction, 0/10 for the old formula. No new
    measurement was needed for this disposition — only reading the
    banked refutation against the row.

A2. **Anchored-argmax quantifier.** Every exhaustive q ≥ 3 cell has
    block-confined argmax fibre (known exception class: the v5_q4_t8
    p=97 near-tie). Source: CENSUS.LAPTOP.PARTIAL.V567. Status: OPEN.

A3. **The l = 12 half-occupancy defect recurs.** The deepest band shell
    is half-occupied (g pattern rounds up) in EVERY chain instance —
    three appearances at the prize; predicted at all sizes. Source:
    R50.3. Test: small-instance censuses. Status: OPEN.
    STATUS UPDATE (2026-08-04, R187 appendix): **SCOPE NARROWED — the
    narrowing is carried here rather than deferred.** R71 killed the
    l = 12 signature as DECORATIVE and narrowed A3 to "a prediction
    about q, not about saturation — that scope must now be carried."
    The row did not carry it and now does. A3 REMAINS OPEN in its
    narrowed form (a q-prediction); the saturation reading is
    WITHDRAWN and may not be cited. Not a firing: the narrowed
    prediction has not been tested against a cell that would
    discriminate it.

A4. **ε-biased crystal suppression.** Interpolating (ε-biased,
    non-subgroup) domains lose the crystal dichotomy: no anchored
    classification, no pure-branch emptiness. Source: R33's falsifiable
    prediction; banked task #62. Test: the ε-biased census (script
    pending). Status: OPEN — the theory's designed self-falsifier.
    STATUS UPDATE (2026-07-30): **CONFIRMED** — the #62 census fired in
    the confirming direction, monotonely and permanently: block-spike
    sharpness 17.8 → 10.8 → 4.7 → 0.0 as ε = 0 → 0.05 → 0.10 → 0.20,
    exactly 0 through ε = 1.0; Λ_max floors at the gas baseline by
    ε = 0.35. Ledger: A4.CONFIRMED.EPSILON.BIAS.DISSOLVES.THE.CRYSTAL.
    SPIKE.MONOTONELY.AND.PERMANENTLY (measurement, commit 387740f).

A5. **Frenkel line = A < 1 everywhere.** sporadic_frac = 0 ⟺ annealed
    count < 1, at every instance and prime. Source: R35's resolution
    (20/20). Status: OPEN (each census extends the trial).
    STATUS UPDATE (2026-08-04, R187 appendix): **THE BICONDITIONAL IS
    DEAD; ONE DIRECTION SURVIVES.** THE ESCAPE WAS CHECKED FIRST AND
    FAILS: the #139 slice's E_sporadic is
    (C(n,t)·C(n−t,t) − crystal_term)/p^q — the DISJOINT-pair annealed
    count, i.e. the same observable A5's "annealed count" names, up to
    an O(1) normalisation (unordered factor 2, crystal-term
    subtraction) that cannot span four orders of magnitude; and
    sporadic_frac = 0 ⟺ N_sporadic = 0 trivially. So the two are the
    same observable and A5 is answerable for the slice.
    MEASURED FROM THE RAW SLICE DATA: of 19 collapsed cells (N = 0),
    **16 VIOLATE A5** — N = 0 with E ≥ 1, E running up to 9248.12
    (log₂E = 13.17) at n = 128, and 4203.70 at n = 32 — four orders of
    magnitude above the registering claim's own bracket, whose largest
    collapsed A was 0.0957 "WITH NO CELL INSIDE THE GAP". R149
    re-derived these from raw per-prime data in exact rationals with
    zero mismatch, so they are not a summary artifact. AND THE SERIES
    IS NON-MONOTONE at n = 16, t = 8, q = 1: N = 688, 128, 0, 32, 0,
    0, 0, 0, 0, 0 across p = 17 … 69697, the count returning to 32 at
    p = 577 (E = 22.17) after hitting 0 at p = 241 (E = 53.08) — no
    threshold biconditional can hold across that.
    WHAT SURVIVES: the SUFFICIENT direction, A < 1 ⟹ collapse. All 3
    slice cells with E < 1 have N = 0 and there are ZERO reverse
    violations in 44 cells. That direction is retained as OPEN on weak
    evidence (3 cells); "⟺" is WITHDRAWN and may not be cited.

## B. Negative-form predictions (what will never be found)

B1. **The form restriction.** No provably fundamental, non-running
    dimensionless constant of nature will be found outside the form
    {dyadic rational} × {ratio of log p} × {small closed-form algebraic
    constant}. Source: R54 draft + audit. Status: OPEN (α conforms by
    being non-fundamental; unfalsified).

B2. **No equilibrium time-crystal ground state** in any chain-condition
    system. Source: the vacuum theorem (finite W–O analogue). Status:
    OPEN (consistent with all lab results to date).

B3. **No quasicrystal over any finite field** (pure-point diffraction ⟺
    periodicity). Source: R33 theorem. Status: PROVEN-INTERNAL; external
    trials = any claimed finite-field aperiodic order would refute.

## C. Deployment predictions (renewed at every engineering decision)

C1. **Chain-domain convergence.** Every future deployed proximity-
    verification system sits on a chain domain (2-power multiplicative
    or circle-group of 2-power order) or pays measurable overhead.
    Source: the invoice identity; deployed-prime audit; circle-STARK
    out-of-sample hit. Status: OPEN, running record positive.

C2. **Clean-prime audit table.** Specific deployed primes pass/fail the
    census properties as computed (Goldilocks 2^32·m, BabyBear, KoalaBear,
    M31, Falcon's 12289). Source: applications passes; banked task #64.
    Status: OPEN (auditor script pending).

C3. **Exact DEEP/DAS accounting.** One out-of-domain sample kills a
    crystal orbit; danksharding-style sampling security thresholds are
    exactly the computed ones, not the heuristic ones. Source:
    applications pass 2. Status: OPEN.

## D. Cross-domain predictions (the surprising ones)

D1. **RoPE positional aliasing.** Transformers using rotary embeddings
    have a specific blind-spot/aliasing structure at 2-power-related
    context lengths (the theory's comb aliasing theorem transferred).
    Source: applications pass 3. Test: an ML experiment (banked).
    Status: OPEN — the only prediction in machine learning.

D2. **Subharmonic = darkness.** In any Floquet (period-doubling)
    hierarchy on a 2^k system, subharmonic order and invisibility-to-
    angular-probes coincide (both = v₂). Source: the time-crystal
    section. Status: OPEN (vocabulary-risk flagged; needs an exact
    lab-system mapping before it is a real trial).

## E. What the theory EXPLAINS (pointers, not repetition)

Structural dissolutions and exact models: see DEEP "Open problems and
paradoxes" (measurement, Loschmidt/arrow, UV exactness, duality,
holography-inversion; information-paradox structure, glass non-transfer,
quasicrystal absence, prime convergence, collision-class classification).
Mechanism ownership: the mod-8 critical-dimension arithmetic (R65),
confinement-without-gluons (R40), chirality selection (R62 pending),
mass-ramification inversion m_l·e₂(l) = φ(n) (R50), the flatness row
(Ω = 1 measured vs tuning = 1 forced). The paradox table and the
constants map are the canonical lists; this registry is only the
forward-looking half.

## F. FIRED

F1. **Donoho–Stark equality shape** (#91): the naive "combs are the
    equality cases" prediction FIRED against the true classification
    (all-subgroup coset indicators, modulated) — and sharpened the
    model (the crystal is the equality CLASS up to the symmetry the
    theorem itself names). Recorded as the registry's proof that
    entries here can lose.

F2. **H1's "and no others" clause** (2026-07-29, DTC design round): the
    divisor-ladder prediction FIRED on first contact with the primary
    literature. A ℤ₂-symmetric clean spin-1/2 chain under a period-T
    (also binary/kicked) drive hosts robust period-3 and fractional-n
    subharmonics via an EMERGENT ℤ_n — Pizzi–Knolle–Nunnenkamp,
    Nat. Commun. 12, 2341 (2021), arXiv:1910.07539 — so a 2-power
    microscopic group does NOT bound the response ladder. Sharpened to
    H1′ (symmetry-protected SSB + short-range MBL/prethermal only; the
    long-range crossover α* is the new measurable), with a confirmed
    second rung (4T on qubits, arXiv:2309.11560), an unobserved third
    rung (8T, nobody), and a designed self-falsifier. Full adjudication:
    notes/dtc_experiment_design.md. Second entry in this section, and
    the first one fired by *reading the sources instead of the corpus*.

## G. Global falsifiers — what kills the WHOLE theory, layer by layer (2026-07-29)

The theory is layered; each layer has a named killer. Ordered from the
deepest kill outward, with what SURVIVES each one stated honestly.

G1. **A harith counterexample** — a configuration with more than 2^128
    wormhole mouths (a band-rigidity violation at the prize instance).
    Kills: the prize claim, vacuum uniqueness, the anti-landscape bet
    (rung iv), the fundamentality reading. Survives: every Lean theorem,
    the census classification (which never assumed harith), the
    applications. THE HUNT IS LIVE: task #56's adversarial search is
    running right now; R38.6's descended falsifier is specced. The
    theory's deepest exposure is already under active attack by its own
    program.

G2. **A classification counterexample** — one census cell violating the
    anchored law beyond slack, or a q ≥ 3 sporadic argmax outside the
    named exception class, at any (n, q, p). Kills: the classification
    conjecture's generality, hence A1/C1's "forced" status. Survives:
    the per-instance theorems. LIVE TRIALS: the v7 tail on the user's
    laptop; every future cell.
    STATUS UPDATE (2026-08-04, R187 appendix): **NOT FIRED — the
    trigger is not met, and the reason is that A1 was repaired rather
    than merely broken.** G2 kills "the classification conjecture's
    generality, hence A1/C1's forced status". R71 did falsify
    A1-AS-STATED, but it supplied a REPAIRED law in the same breath,
    so the classification survived with a corrected constant; a
    counterexample that comes with its own repair is not the
    generality-killing event G2 names. On the slack question: task
    #57's 3/10 cells measuring ABOVE the repaired prediction (1884 and
    1852 vs 1820; 2144 vs 2016) are 3.5%, 1.8% and 6.3% excesses — G2
    says "beyond slack" without defining slack, so THE TRIGGER IS NOT
    DECIDABLE AS WRITTEN and is not fired on an undefined term. G2 is
    REGISTERED AS NEEDING A NUMERICAL SLACK DEFINITION before it can
    fire; until then it cannot be triggered by any measurement.

G3. **A universality break** — a prime where the crystal structure
    genuinely differs (p-dependence of the law). Kills: the class-not-
    token claim, the universe-prime-as-class story. Survives: per-prime
    results.
    STATUS UPDATE (2026-08-04, R187 appendix): **DISPOSED — NOT FIRED,
    on a banked reading of the same data.** The candidate surfaces are
    #167's 155-vs-331 type counts at the same n and different p, and
    R112's prime-to-prime variation. R112 EXPLICITLY ADJUDICATED that
    variation and called it "ordinary instance-to-instance arithmetic
    fluctuation", declining to read it as a transition type. G3
    requires the structure to differ GENUINELY — a p-dependence of the
    LAW, not of the instance — and fluctuation in a count at fixed law
    is exactly what G3 was written to exclude. NOT FIRED, and the row
    now records why. NOTE FOR FUTURE TRIALS: R186's retyping is
    relevant here — "the average is over PRIMES", so prime-to-prime
    spread is the expected behaviour of the ensemble and is evidence
    against G3 rather than for it.

G4. **An invoice violation** — EITHER an ε-biased (non-chain) domain
    exhibiting the crystal dichotomy, OR a deployed non-chain proximity
    system with provably no overhead. Kills: the forcing argument
    (argument 1's engine), the convergent-engineering evidence.
    Survives: the chain-instance theory as a special structure among
    many. TRIAL PENDING: the ε-biased census (#62).

G5. **A form-restriction violation** — a provably fundamental,
    provably non-running dimensionless constant outside
    dyadic × log p × small-algebraic form. Kills: the model's claim to
    constrain physical constants at all; retroactively unmasks the α
    verdict as unfalsifiable. Survives: the mathematics.

G6. **A computability violation** — physical hypercomputation
    (Church–Turing–Deutsch false). Kills: P1, hence the no-alternative
    argument entirely. Survives: the model as the theory of verifiable
    computation, decoupled from physics.

G7. **A substrate-fermion no-go** — a proof that fermion statistics
    cannot be emergent from THIS bosonic substrate (note: emergent
    fermions from bosonic lattices are known possible in general —
    string-net condensation — so the falsifier must be specific to our
    odd-sector structure). Kills: the dressing architecture's ability
    to ever meet the Standard Model. Survives: everything else.

G8. **A fundamental-boost observation** — substrate-level exact Lorentz
    symmetry with no preferred filtration (if R62's absence theorem
    lands). Kills: time-as-v₂ and the causal layer. Survives: the
    spectral/arithmetic layers. (Conversely: observed Planck-scale
    dispersion anomalies would SUPPORT the filtration layer.)

G9. **An axiom-audit collapse** — R60 finding A1–A5+C1–C2 inconsistent,
    or a derivation in the necessity table resting on a circular
    import. Kills: the axiomatization's clean story. Survives: the
    individual theorems (they never depended on the axiom FRAMING).

**The ranking by cost-to-run:** G1 (#56, running) < G2 (laptop census,
running) < G4 (ε-biased script, pending) < G3 (small-prime sweeps) <
G5/G8 (physics-dependent) < G6/G7 (deep theory). The theory's cheapest
falsifiers are already executing — which is the strongest single
sentence available about its epistemic posture: **the whole theory's
deepest killer is a computation its own program started.**

## Status appends (2026-07-29, post-R54 audit — the registry's discipline in action)

B1 **STATUS CHANGE → VACUOUS-AS-STATED, REPAIR NAMED** (R54 audit): every
measured constant is a dyadic rational inside its error bars, so the
form restriction as written excludes nothing. Repair path named by the
audit: add the HEIGHT bound the corpus actually satisfies (odd parts
∈ {1, 3, 7, 127}, all of the form 2^k ± 1) — the repaired prediction
("fundamental constants have 2-power-adjacent odd parts / bounded
height") is falsifiable and is the version this registry now carries.
The unrepaired form stays here as a lesson: a form restriction without
a height bound is not a prediction.

G5 note: correspondingly, the G5 killer now targets the REPAIRED form
(a fundamental constant of unbounded height / non-2-adjacent odd part).

Flatness row (constants map): **PRICED AT ZERO** by R54 — 0 bits under
either reading of q (free q = a fit, ratios 0.25/0.5/1/4 all exhibited;
q := n/log₂p = a tautology; the readings exhaust the options). The
"measured 1 vs forced 1" sentence is withdrawn as evidence; the row
survives only as a consistency statement.

R54.5's status paragraph is the quotable summary of the validation
position; the hunt for a new forced quantitative output returned NO,
with a characterization (two integers generate every model constant,
and their ring misses all six measured constants at 10⁻⁴).

---

## H. PHYSICAL-EXPERIMENT predictions (added 2026-07-29 on the user's clarification: "predict" = predict an experiment's outcome)

Scope note: these are experiments on PHYSICAL systems whose outcome the
theory constrains. Honesty clause: each prediction applies to systems
that instantiate the chain condition (the type); the claim "our
universe's substrate is such a system" is the token bridge, still open.
Post-R54 discipline: no entry here may rest on the flatness row or the
unrepaired form restriction.

H1. **Floquet time-crystal subharmonics on chain platforms.** In driven
    systems whose symmetry/drive group is cyclic of 2-power order
    (2^k-qubit chains, period-2^k drives), the stabilizable subharmonic
    responses are exactly the divisor ladder: periods 2^l, l ≤ k, and
    no others. Odd-fraction subharmonics require leaving the chain
    class. Source: the v₂/subharmonic identity; the divisor-lattice
    structure. Test: existing DTC platforms (trapped ions, NV centers)
    restricted to 2-power drives. Status: OPEN — and CHEAP (re-analysis
    of published DTC data may suffice).
    **STATUS APPEND (2026-07-29) → FIRED-AND-SHARPENED. Design exists,
    see notes/dtc_experiment_design.md. Class-boundary adjudication:
    H1 AS WRITTEN IS FALSIFIED BY PUBLISHED DATA** — Pizzi, Knolle &
    Nunnenkamp, Nat. Commun. 12, 2341 (2021) = arXiv:1910.07539
    exhibits robust plateau-stabilized period-3, -5, -6, -7, -9, -10
    AND fractional n = 8/3, 16/7, 12/5, … in a CLEAN SPIN-1/2 CHAIN
    that is explicitly ℤ₂-symmetric, under a period-T drive (including
    a binary/kicked protocol, their Supp. Note 4) — i.e. INSIDE H1's
    own class, via an EMERGENT ℤ_n which the microscopic 2-power group
    does not bound. The clause "odd-fraction subharmonics require
    leaving the chain class" is contradicted. Conforming exemptions
    (structural, not verbal): ℤ₃ qutrit level-cycles (Choi et al.
    Fig. 4, arXiv:1610.08057; arXiv:2412.13141), dissipative
    limit-cycle locking (Rydberg n ≤ 14 plus fractional,
    arXiv:2402.13657; hierarchical TCs, arXiv:2601.09779),
    quasiperiodic drives (PRX 15, 011055). REPAIR CARRIED FORWARD as
    H1′: the divisor ladder holds only for subharmonics protected by
    SSB of a finite cyclic 2-power group under MBL/prethermal
    SHORT-RANGE (α ≳ 2) stabilization — not mean-field/LMG mode
    locking, not dissipation — with the crossover α* itself a
    measurable. Confirmed second rung: emergent-ℤ₄ 4T-DTC on qubits,
    arXiv:2309.11560 (IBM ibmq_cairo, N = 8, ED/tMPS to N = 32).
    Third rung (8T) unobserved on ANY platform; the nested ℤ/2^k
    ripple-counter protocol P8 and its odd-harmonic amplitude ratio
    A(3/8)/A(1/8) = 1/3 are the theory's non-trivial, unattempted
    signature. The designed self-falsifier (P3: the arXiv:1910.07539
    protocol ported to hardware at α ≳ 2) is specified in the note.
    **STATUS APPEND (2026-07-30) → H1′ CONFIRMED AT k = 2, BY MEASUREMENT.**
    The #113 re-analysis target was run: exact statevector simulation of
    arXiv:2309.11560's Eq. (1) model, N = 4…12 qubits, 400 Floquet
    periods, R = 36 (and 220) disorder realisations, spectra averaged.
    See notes/reanalysis_2309_11560.md; code experiments/dtc_z4_reanalysis.py
    (seeded). Result: the spectral support COLLAPSES onto the dyadic
    ladder with system size — strongest non-dyadic peak falls from 100%
    of the main peak at N = 4,6 to **0.56% at N = 12**, where ν = 1/4
    sits at exactly 0.25000 (z = 4705) and EVERY preregistered forbidden
    frequency (1/3, 1/6, 1/5, 2/5, 1/7, 2/7, 3/7, 1/9, 1/12, 5/12, 1/10,
    1/14, and the over-rungs 1/8, 3/8, 1/16, 3/16) is ABSENT (max
    z = 2.2 < 3σ). The preregistered falsifier — a forbidden peak that
    clears 5σ AND grows with N — does not occur (21.9 → 9.3 → 11.3 → 3.6
    → 2.2). The 1/4 peak is pinned within one bin across a 6% drive
    detuning and melts by 14% WITHOUT opening any odd-denominator
    channel (max forbidden z ≤ 3.3 anywhere in the sweep). Controls
    behave: the thermal point has NO 1/4 peak and a forest of
    incommensurate peaks; the J = 0 point (stabilizer off) locks at
    ν = 0.225, non-dyadic.
    **THREE CORRECTIONS THIS ROUND, all against our own claims:**
    (i) the odd-harmonic ratio A(3/4)/A(1/4) = 1/3 asserted in the design
    note is WRONG — it is identically 1 for any real signal
    (|F(1−ν)| = |F(ν)|), measured 1.000000000000. Corrected law:
    A(m/2^l)/A(1/2^l) = sin(π/2^l)/sin(mπ/2^l), so the first testable
    rung ratio is k = 3's A(3/8)/A(1/8) = √2 − 1 = 0.414214, and there is
    NO ratio test at k = 2.
    (ii) arXiv:2309.11560's cycle is the 2-bit GRAY code, not a binary
    counter, so it carries ZERO weight at ν = 1/2 (measured
    allowed-but-empty everywhere): a Gray drive realises only the TOP
    rung. The ladder-completeness claim C1 is therefore untestable on any
    existing platform, and P8 must be a binary RIPPLE counter.
    (iii) the preregistered global-z statistic misfires on spectra with
    one dominant peak (σ_bg collapses); local PROMINENCE is the correct
    primary statistic and is what cleanly separates locked peaks
    (prominence 3 → 426) from broadband shoulders (16.9 → 1.47 ≈ 1).
    **ENTANGLEMENT UNIFICATION (DEEP's proposal that H1′'s mechanism list
    collapses to area-law dynamics): REFUTED.** The J = 0 control has
    half-chain entropy identically 0.0000 for 400 periods — a product
    state, the strictest area law — and is the LEAST dyadic run in the
    campaign; meanwhile the runs that DO confine are extensively
    entangled (S/S_max ≈ 0.40–0.50, S growing with the cut). Area law is
    neither sufficient nor necessary; confinement tracks J ≠ 0, system
    size, and disorder averaging instead. H1′'s three mechanism
    conditions stay independent. α* bracket from the fetched long-range
    MBL literature: **UNSETTLED, α* ∈ [1.16, 2]** — Burin's dimensional
    constraint α ≤ 2d and the Jan-2026 avalanche FSS (arXiv:2601.13485)
    both give exactly 2 in 1d, matching H1′'s clause, but ED numerics
    give 1.16 ± 0.17 and Pizzi's own exemption closes near 1.2–1.5. The
    coincidence is recorded as a PREDICTION for protocol P3 to test, not
    as an upgrade. Remaining exposure of H1′ is entirely at k = 3: the
    8T rung, the simultaneous tower, and the 0.414214 ratio — untouched
    by any published experiment or simulation.

H2. **Exact integer Landauer cost in 2^k registers.** Erasing an n-bit
    chain register at the model's temperature costs EXACTLY q = n/log₂p
    energy quanta — an integer, not an approximation (R52's bridge,
    closed at exactly q; load-bearing input R48.5). Test: single-shot
    erasure calorimetry on 2^k-bit registers (state of the art is
    approaching single-kT resolution). Status: OPEN; the sharpest
    quantitative physical prediction the theory currently owns.

H3. **Exact-height mode death under engineered decimation.** In
    experimentally realized hierarchical (Dyson-type) systems —
    cold-atom or trapped-ion chains with engineered decimation
    dynamics — a mode of label r survives exactly v₂(r) decimation
    steps: death heights are exact integers, not exponential tails.
    Source: the exact-height theorem (FoldNetwork.lean). Status: OPEN.

H4. **Even/odd qudit anomaly structure.** Quantum platforms with qudit
    dimension d = 2^k exhibit the parity/metaplectic anomaly (negativity
    of discrete Wigner representations, magic-state structure) that
    odd-prime-d platforms provably lack (Gross's theorem is the odd
    side; our ζ₈ = signature-mod-8 invariant is the even side, now
    identified — R55). Prediction: anomaly-sensitive protocols
    (distillation thresholds, contextuality tests) differ between
    d = 2^k and odd d in the specific pattern the ζ₈ invariant fixes.
    Status: OPEN (partially post-dictive — the odd/even split is known;
    the ζ₈-patterned quantitative form is ours).

H5. **Ultrametric aging in chain-driven glassy dynamics.** Systems with
    2-power hierarchical dynamics show temporal correlations organized
    by 2-adic distance (no-common-past cone structure, R52): echo and
    aging experiments see ultrametric, not metric, overlap statistics.
    Source: R52's cone theorem; spin-glass ultrametricity as the known
    adjacent phenomenon. Status: OPEN (vocabulary-risk: must be stated
    as a chain-platform prediction, not a generic glass claim).

H6. **Conditional (awaiting R62): dispersion nulls.** If the
    absence-of-boosts theorem lands WITH the protected continuum limit,
    the theory predicts NO Planck-scale photon dispersion from the
    substrate (the filtration is exact, not approximate) — against
    generic discrete-spacetime models which predict dispersion. A
    clean discriminator: observed dispersion would falsify our
    substrate reading; continued nulls (current data) are consistent.
    Status: CONDITIONAL on R62.

## I. PHYSICAL MYSTERIES the theory explains (added 2026-07-29; "explain" = a still-mysterious physical phenomenon given a mechanism)

Type/token clause applies to all: the mechanism is exact in-model; its
applicability to our universe is the standing token bridge.

I1. **Why is the world quantum at all?** Finiteness + duality force
    Weyl kinematics and SvN forces its uniqueness. Being quantum is not
    an axiom but the only option for a finite self-dual system.
I2. **Why does time have an arrow though microlaws look reversible?**
    The only dynamics is the projection cascade; reversible kinematics
    + irreversible dynamics coexist without contradiction; the arrow is
    the tower direction.
I3. **Why does measurement look like collapse?** Collapse IS the
    dynamics; there is no second (unitary) evolution to conflict with.
I4. **Why does renormalization work?** Because RG is EXACT in the
    hierarchical shadow: modes die at exact heights; the continuum's
    divergences are artifacts of completing the tower.
I5. **Why confinement?** A band condition produces gapped,
    neutral-cluster-only sectors with NO force carriers (harith_conf;
    minimal cluster = min{d ∣ m, d > q}) — confinement as arithmetic
    of the allowed move set, addressing the mechanism half of the
    Clay-adjacent mystery.
I6. **Why is the effective world chiral (parity-violating)?** Any
    dissipative radial dynamics must choose a kernel; the fold discards
    a definite parity; handedness is the price of having an arrow
    (I2 and I6 are the same choice seen twice).
I7. **Why holography (area laws, boundary-encodes-bulk)?** The bulk is
    constructed from the boundary (fold tower); the question inverts to
    "which bulk data is intrinsic" — answered: the v₂ filtration only.
I8. **Why entanglement-geometry duality (ER=EPR)?** In-model the two
    relations are one relation by definition (census = wormhole count),
    pending R63's audit of the quantifier.
I9. **Why can the vacuum's energy be exactly zero while empty space
    still carries an energy-like term?** The model exhibits the split
    consistently: zero-locus vacuum theorem + state-independent
    capacity term — the STRUCTURE of the cosmological-constant paradox,
    with no claim on the value (R53 priced the value claims at zero).

NOT claimed (post-audit): flatness (R54: zero bits), dark matter/energy
as substances (R51: artifacts), any coupling-constant value (R40/R54),
fermion content (R50: the substrate has none; fermions are the
dressing's problem).

## Status appends (2026-07-29, post-R59 — symplectic reduction round)

**NEW A6. The deficit slope is exactly ½ bit per shell.** `deficit(l) =
deficit(0) + l/2` at every chain instance, because the `l/2` is the
`ℓ²`/AM–GM square root of the collision degeneracy `gcd(r,n) = 2^l`
(R59.4, tested against R42.1's reported column at `l = 0, 1, 10, 11, 12`).
Test: recompute the deficit column at small `(n,q)` — any instance whose
profile is not affine with slope ½ refutes the provenance claim. Status:
OPEN. *(Note the scope: this is a prediction about the ESTIMATE's
profile, not about `harith`. A break would relocate the wall's shape, not
the wall.)*

**NEW A7. The moment condition survives off the chain.** In any `(G,R,H)`
instance, the fold-analogue's surviving sector is `μ⁻¹(0)` for the moment
map of the reducing isotropic subgroup (R59.2: at `G = ℤ/2^v` with
`K = ⟨(n/2,0)⟩`, `μ(a,b) = (n/2)b` and `μ⁻¹(0)` = the even sector,
exactly). Test: the non-chain instances already specced for A4/G4 —
`m = 12, q = 2` with its antichain `{3,4}` — where reduction by the
isotropic `ℤ/3` should return `(ℤ/4)²`. Status: OPEN, and it rides free on
the ε-biased/non-chain experiment already pending. *A break here would be
the first evidence that the reduction reading is 2-power-specific rather
than structural.*

**E append (mechanism ownership).** Add: **the fold's chirality** — the
odd sector is discarded because symplectic reduction discards everything
off `μ⁻¹(0)` (R59.2), which subsumes R40.4's function-ring argument,
R45.4's real-eigenvalue argument, R39.7's constraint-sector
identification and the angular-momentum selection rule under one cause.
And **the Lagrangian condition**: `D·B = n` is isotropy, so the machine's
memory-commutation law and maximal isotropy are one statement (R59.1).

**Retirement of a slogan, not a prediction.** "Difficulty concentrates at
2" now has exactly **one** surviving member — ramification
`e₂(l) = 2^{19−l}` (R42.1). Hilbert wildness at 2 is trivial for our
pairs (R57.2) and `u(ℚ_p) = 4` at every `p` (R58). Any future text using
the slogan must cite that one item; the plural form is withdrawn.
*(The `ζ₈`/mod-8 items are arithmetic AT 2 without being difficulties at
2, and belong to R55/R58's `ℤ/8` of finite quadratic forms.)*

**Oseledets, for the record.** The "wall's slope = a Lyapunov exponent"
reading is CONFIRMED as a numerical identity with a shared cause and
DEMOTED as a mechanism: normalized, the fold's Lyapunov spectrum is
`{0, −∞}`, so there is no chaos anywhere in the model and no dynamical
instability for the wall to be made of. Recorded here because it is the
kind of appealing reading a later round would otherwise re-propose.

## Status appends (2026-07-29, post-R60 — the axiom audit)

**G9 STATUS CHANGE → HALF CLOSED.** The "inconsistency" branch of G9 is
**CLOSED**: A1, A2, A5, C1 are simultaneously satisfiable at every cell
tested and Dirichlet supplies an admissible prime at every `v`, so the
axiom set is consistent with exhibited models (R53's certificate at
`v = 405` among them). That branch cannot fire. The **circular-import**
branch is **AUDITED CLEAN**, with three conditionality labels added
rather than a collapse: `R42.2`'s per-shell identities, `R52.3`'s
Landauer identity and the flatness row all import `C2`; nothing imports
`harith`. Status: G9 now targets only the circular-import branch, and
that branch has been run once and passed.

**A self-correction, recorded here because the registry is where
conditionality must be visible.** `R52.3`'s Landauer result splits: the
cost of erasing the `n`-bit boundary register at `T = 1/log p` is
**unconditionally** `n / log₂p` energy units, and equals `q` **only at
zero-slack instances** (at `q = 2048` with the same `n, p` the cost is
still 4096). Any future use must carry the condition. `R42.2`'s `l = 12`
defect is unaffected — it is a band-window rounding fact.

**NEW B4 (negative-form). The axiom set will never prove its own vacuum
unique.** Every axiom as listed is finite/algebraic, and `R44` proved
`harith` requires an archimedean size input or an exact global
evaluation; so `A1–A5 + C1` are **provably** insufficient. Prediction:
no proof of `harith` will be found that uses only the listed axioms —
equivalently, every future serious attempt will import a norm, a height
or a size. Test: inspect any claimed proof for an archimedean ingredient;
its absence would refute `R44`, not this entry. Status: OPEN, and it is
the sharpest statement the program has about the *shape* of its own
missing step. *(This is not a prediction about physics; it is a
prediction about proofs.)*

**Axiom-set bookkeeping (for whoever writes the axioms up).** The minimal
generating set is **four data** — `A1` domain, `A2` prime, `A5` band,
`C1` admissibility — with `A3` derivable from `A1` and `A4` canonical up
to Galois (endomorphisms of `ℤ/2^v` with a two-element kernel are exactly
`2u`, `u` odd), whose axiomatic residue is "reduce by an isotropic `ℤ/2`"
(R59). `C2` is demoted from *selection principle* to *instance
selection*. `A5`'s necessity witness is corrected: removing the band
gives **total degeneracy** (all `2^n` subsets are ground states), not
"pure vacuum".

**Connes–Rovelli named open object: RESTATED.** "A vNa whose
automorphisms realize the Frobenius tower with a state KMS at
`β = log p`" is **impossible** — the fold is non-invertible at every
level and in both limits, so no modular flow can realize it. The usable
target is a **crossed product by an endomorphism** carrying a KMS state
at `β = log p`, plus the `ℤ₂`-action for the symmetry. Recorded so the
open object is not pursued in the wrong category.

## Status appends (post-R61/R62)

**G8 STATUS CHANGE → LIVE TWO-SIDED TEST (was: pending R62's absence
theorem).** The model's side is now a theorem: every automorphism of
`ℤ/2^v` is multiplication by an odd unit, so `v₂` is invariant under the
full automorphism group — which *is* the Galois group — and the
ultrametric's full isometry group (order `2^{n−1}`, brute-forced at
`v = 2,3`) preserves `v₂` by definition of isometry. So **the model does
not fail to predict Lorentz invariance; it predicts substrate-level
violation, with the violation's structure fixed: a filtration that no
symmetry can rotate.** G8 fires on exact substrate-level Lorentz
symmetry with no preferred filtration; Planck-scale dispersion anomalies
would support the filtration layer. Status: OPEN, and now symmetric —
either observation is informative.

**A6 amendment (the deficit slope).** R61 supplies the discipline that
should have accompanied A6: before calling an agreement exact, vary the
level and inspect the residual's scaling. Applied to the sliver's
Stirling correction it downgraded "exactly the first term" to "first
order plus a measured `Θ(1/B²)` residual, coefficient ≈ 0.031". A6's
`½`-slope claim is exact arithmetic on R42's reported column and is
unaffected, but any future "exact" in this family must pass the
level-variation test.

**Sliver bookkeeping (R61).** The census slack constant, the `4.8286`-bit
latent heat and the degenerate branch's equator sum at `B = 128` are the
**same rational** `2^128/C(127,64) = 28.4147043591…`, because
`C(128,64) = 2·C(127,64)`. And `sliver_bits(B) = ½ + ½log₂B + ½log₂π`, so
the corpus's "inductive constant 4" and "Gaussian π" are the two summands
of one closed form, with the gap exactly `½log₂π = 0.825748`. Three
surrounding claims corrected: the 2-part is a clean 2-power at only
**half** the tower levels (`log₂B` odd), the `[4,5]`-bit window is
`B ∈ [41,163]` not `[64,256]`, and R51.4's `16√π = 2^4·Γ(1/2)` holds **at
`B = 128`** and does not generalise up the tower.

**Standing rule appended (R57.2 + R62.4, two occurrences).** `ζ₈` has
order **8** and keeps being paired with two-valued objects (the Hilbert
symbol; the metaplectic double cover, whose kernel is `ℤ/2ℤ` verbatim).
**Check the order first.** The anomaly's home is the Weil index in `μ₈` =
Milgram's `σ = 1` (R55), inside the `ℤ/8` of finite quadratic forms (R58).

H7. **Macroscopic dyadic tower (added 2026-07-30).** In quadratic-
    parametric (Mathieu-class) platforms — cascaded degenerate OPOs,
    nested Faraday waves, varactor divider chains — the SPONTANEOUS
    subharmonic lattice is exactly the dyadic tower {f/2^l}, with
    geometrically narrowing tongue widths, and odd division (f/3)
    never arises without a nameable class exit (cubic nonlinearity,
    injection locking, dissipative Arnold tongue). Source: the Mathieu
    tongue structure + the chain condition; design in
    notes/dtc_experiment_design.md (M1-M3). Status: OPEN — M1's graded
    tower (widths + phase lattice + /3 exclusion in one device) is
    unmeasured; M3's engineering record is informal prior art to be
    compiled. The classical shadow of H1′, deliberately free of the
    entanglement class boundary.

## Status appends (post-R63/R64/R65)

**NEW B5 (negative-form). The crystal type will never satisfy an
anomaly-cancellation condition of the `σ ≡ 0 mod 8` family.** `σ = k mod 8`
for the rank-`k` finite quadratic form, so `σ ≡ 0` requires rank `≡ 0 mod 8`
(the `E8`/Leech condition, and the string anomaly's transverse
`D − 2 ∈ {8,24}`), while the crystal's domain has **rank 1** (R41.2: one
circle, not a product) and its one-generator family has `σ` **odd at all
128 cells tested**. Prediction: no construction internal to the crystal type
will produce `σ ≡ 0`. Test: any claimed crystal-side anomaly cancellation
must exhibit an even-rank domain, which the chain condition does not
provide. Status: OPEN (R65). *This is the sharpest negative the physics arc
produced: the model owns Milgram's theorem and provably sits at the wrong
point of it.*

**G7 promoted to THE architecture's single falsifier.** R65 located the
division-of-labour proposal's entire debt: the dressing must supply
**fermions**, which R50.1 proved this substrate lacks at three levels. So
`G7` is not one falsifier among many for the dressing story — it is its
only one. Status: OPEN, and now load-bearing.

**Claim-form corrections that the registry must reflect (R64).**
Argument 1's uniqueness is **per-instance** (a two-parameter family, unique
once `(v, log₂q)` are fixed), and the word must be fenced against the slide
into `harith`'s *different* uniqueness. Argument 2 needs "**losslessly**"
(all `2^n − 1` nonempty states survive every fold; one survives all folds
losslessly). **Argument 7 is withdrawn** — its weakest premise is `C2`,
priced at zero. Arguments 3 and 4 drop a grade each.

**The token claim's empirical support is audited to ZERO in every cited
row** — flatness (R54.1), holography-as-saturation (R55.4), deployment
convergence (R39.3). The TYPE claim is stronger than advertised in form; the
TOKEN claim has no priced-positive row. This belongs in the registry because
it is the program's actual exposure to measurement.

**Wormhole language (R63), for anyone quoting it.** `harith` ⟺ "no
configuration has more than `2^128 − 1` wormhole mouths" is an **exact
translation with stipulated vocabulary** — the best one-sentence rendering
of the prize for physicists *because* it renames rather than claims. Do not
pair it with any assertion that the model contains gravity's wormholes.
Causality is protected by one-slice-ness plus fold-covariance
(`p_r(fold M) = p_{2r}(M)`), **not** by shell-preservation: the band `{1..q}`
has rows at every depth `0..log₂q`.

## Status appends (post-R66 — the A0 audit)

**NEW B6 (negative-form, and it is A0's ONLY live test). No conservation
law of arbitrarily high order.** A0 demands a hard bandwidth cutoff — a
clean gap between the low conservation set and the free sector — where
rivals allow towers (integrable systems have them). The model's own
catalog has exactly four low-order laws (energy, particle number,
charge/band, angular momentum — R59). Prediction: **no fundamental theory
of the world will exhibit a tower of arbitrarily high-order conservation
laws.** Test: any established high-order conservation law of a
fundamental (not effective/integrable-sector) theory refutes it. Status:
OPEN — and after R66 this is the **only** discriminating observable A0
has, the other two being weak (quantized enforcement separates classical
continuum rivals only) and circular (the projection signature restates
the model's chosen single dynamics, and the world is unitary between
measurements).

**A0's claimed elementary evidence is WITHDRAWN.** "The second law is the
observation that law is band-limited" does not discriminate: A0's premise
is a false dichotomy omitting the real rival (Hamiltonian/unitary
dynamics constrains the *trajectory*, leaves the instantaneous state
unconstrained, and has entropy by coarse-graining). "Entropy exists" is
compatible with every bandwidth. Status: this is a **removal**, and the
registry records removals.

**What replaced it, and it is exact.** The band **is** a macro-variable
set: syndrome map = coarse-graining, fibre = macrostate,
`log₂|fibre|` = its Boltzmann/Jaynes entropy, `Λ_max` = the largest
macrostate multiplicity (verified at `n = 16, q = 2`). So the model is a
**Jaynes instance with a distinguished macro set**, and `harith` acquires
a second faithful translation: **a bound on the entropy of the most
degenerate macrostate** (alongside R63's wormhole-mouth rendering). Both
are translations, not evidence.

**A0's post-audit form, for citation.** `A0a` the identification
`[EXACT]`; `A0b` *the universe's macro-variables are the low power sums,
`q ≪ n`* `[ASSUMPTION — the real hinge, zero elementary evidence]`; `A0c`
*"law verifies, it does not evolve"* `[WITHDRAWN — it denies A4]`. The
Frenkel face is an **internal** theorem (registry `A5`) whose inference
to the world needs the token claim, audited to zero at R64; its threshold
is `q ≤ log₂Ω(n,t)/log₂p`, so the line depends on `t` and `p` too. The
code-rate/`¼` contact is dead on a units audit (`½ ≠ ¼`, and the model's
entropy-area coefficient is exactly `1`).

## Status appends (post-R67 — the symplectic attack on harith)

**A route-space exclusion, in R44's genre — the anomaly arc is off the
critical path.** `σ mod 8` is a datum at the place 2, and R44 proved no
finite conjunction of finite-place conditions forces vanishing. So the
`ζ₈`/Milgram arc (R45, R46, R55, R57, R58, R62, R65) **provably cannot
contribute to a proof of `harith`.** More generally: **the whole
symplectic frame is finite** — phase space `(ℤ/n)²`, Lagrangian
Grassmannian (`2n − 1` points, so `π₁ = 0` and there is no Maslov index
at all), reduction, moment map — so it supplies only finite-place data.
**R60.5's demand sharpens: neither the axioms nor the symplectic frame
built on them contains an archimedean datum**, and the missing input must
come from the height/Mahler family (R56.2,
`notes/heights_and_the_window.md`). Recorded here because it retires a
class of attempts, which is the registry's job.

**Where `harith`'s wall is, restated for future rounds.** Not at the
dimension: our statement's char-0 version is **true** at 2-power
dimension (R40.1, Lam–Leung). At the **characteristic** — and R40.1
already named the breaking step (mod `p`, the antipodal classification is
wildly false, one linear condition having ≈ `2^n/p` solutions). Any future
angle indexed by "what goes wrong at 2" is in the wrong variable.

**Two thresholds now measured, for pricing future mechanisms.**
Localization is exact at `r = 2` and reaches `2` of `4096` band rows
(`2^{−11}`); the wall is at `r = 3` exactly. And the fold's collapse factor
on configurations is `2^{|M|}`, so at the prize `2^{520192}` — any descent
argument through the fold overshoots the `2^{128}` target by `520064` bits
(R38's verdict, now with the factor).

**One geometric restatement worth keeping.** `harith`'s hypothesis is the
vanishing of the characteristic function on a **segment of one Lagrangian
line** (`{0} × {1..q}`, i.e. `q` of `n²` phase-space points, `2^{−28}` at
the prize), and **admissibility `R ∩ H^⊥ = ∅` is the disjointness of that
segment from where the crystal's Lagrangian meets the momentum
Lagrangian.** Zero bits, but it is the sharpest available picture of what
the conjecture assumes — and it quantifies why Hudson-type theorems cannot
be borrowed: their hypothesis is `2^{28}` thicker.

## Status appends (post-R68 — the height/Mahler attack on harith)

**The archimedean branch of R44's route space is now capped, so B4's
prediction sharpens.** `B4` (above) says every future serious attempt will
import a norm, a height or a size. R68 adds the price: **the
size-estimate branch is worth at most `0.2180` bits against a
`14.9943`-bit wall**, because `NormBound`'s Parseval/AM–GM step is an
**equality** on the antipodal-flip class `B = A + n/2`
(`mean_{m odd}|ĉ(m)|² = 4t − ‖c_fold‖²` exactly, and `‖c_fold‖ = 0` for
flips), and adding a Rudin–Shapiro half brings an explicit **admissible**
family to within `0.2180` bits of the whole bound. **Revised prediction:
no proof of `harith` will improve the archimedean estimate by more than
`0.2180` bits**, and any claimed archimedean input must therefore be
**band-aware** — it must extract archimedean content from the mod-`p`
hypothesis rather than from the coefficient class. Test: exhibit a norm
bound on `{−1,0,1}` coefficient data beating `1 + ½log₂t − 0.2180` at the
prize; a flip × flat counterexample refutes the claim, not this entry.
Status: OPEN.

**Mode 12's slack figure is corrected downward (registry-visible because
the number is quoted in briefs).** `TIGHT.ESTIMATE.WALL.MODE12` records
`γ/(2 ln 2) = 0.4164` as *"total slack available from improving EVERY
archimedean step"*. That is the **flip × generic** line. The three
distinct lines are: generic pair `0.9164`, flip × generic `0.4164`,
flip × Rudin–Shapiro `≤ 0.2180` — and only the last bounds what a proof
can gain. **Mode 12 is stronger than recorded: tight to `2.1%`, with an
explicit attaining family.** Residual wall after spending every
archimedean bit: **`14.7763` at orbit 11.**

**A negative prediction about the height literature, in R44's genre.**
Every theorem in the Lehmer family — Lehmer, Dobrowolski, Voutier, Smyth,
Schinzel–Zassenhaus, Bogomolov/Zhang/Amoroso–David — is a **lower** bound
on archimedean size, and the `𝔭`-adic hypothesis already forces
`|N(x)| ≥ p^{q/2}` extremally. Prediction: **no lower-bound height
theorem, including a proof of Lehmer's conjecture, will ever appear in a
proof of `harith`**; the required input is an *upper* bound. Test: any
claimed use must show where the lower bound contradicts the divisibility —
it cannot, since divisibility implies it. Status: OPEN (and it is a
prediction about proofs, not about heights).

**The corpus's own height asset is priced, and it is dominated.**
`notes/heights_and_the_window.md`'s THM needs `log₂p > 11258.2` at the
prize cell where `NormBound` needs `2686.7` and the challenge supplies
`256`; in wall units its deficit is `20.9887`, i.e. `11.4944` bits worse
than the orbit-0 estimate. Its `§8.3` framing (*"the exponent race `2/γ`
vs the deployed `2..4`"*) is at **constant `γ`**; at the prize
`γ = q/n = 1/256`, so the race is `n^{512}` vs `n^{12.8}`. Anyone
returning to that note must carry both numbers.

**`16√π`, placed for good: one Γ at three points.** Borwein–Lockhart's
`Γ(1+q/2)` is the generic `L_q` normalisation on the Littlewood class:
`1` at `q = 2` (Parseval — the corpus's own step, exact), `√π/2` at
`q = 1`, and `e^{−γ/2}` as `q → 0`. **`harith`'s ledger is the `q → 0`
member**, so its Γ-constant is `e^{−γ/2}` and **the wall is `π`-free by
placement, not by luck.** The sliver `√(2πB)` (`B = n/d₀ = 128`) is the
Γ-factor of the **count** — it is the `3.8286`-bit margin by which
`C(128,64)` sits under `2^{128}`, i.e. of the *conclusion* — while the
wall wants the Γ-factor of the **height**, i.e. of the *hypothesis*.
Prediction: **no Gaussian/`√π` refinement will ever move the wall**,
because `Γ(1+q/2)` is an average over the class and the wall is a
supremum whose extremiser is exhibited (flip × Rudin–Shapiro). And
`R22.1`'s `0.4944 = ½log₂(520192/262128)` is **not** the `γ`-constant it
sits next to: it is place-2 arithmetic. Status: CLOSED as a route,
recorded so the constant stops being re-investigated.

## Status appends (post-R69 — exact global evaluation)

**`NormBound`'s criterion is sharpened, exactly, and this is a registry
item because every future pricing must use the new form.** Since `p` is
odd, the 2-part of `sepRes` is invisible to `p^{q/2} ∣ sepRes`, so the
test is on the **odd part**:

```text
   |sepRes n f| / 2^{v_2(sepRes n f)}  <  p^{q/2}   =>   band-vanishing impossible
   v_2(sepRes n f) = a*phi(n) + ord_{(X+1)}(g mod 2) ,   f mod Phi_n = 2^a g
```

exact (49/49 against Bareiss resultants, `n = 8..64`), combinatorial, and
Lean-ready. **Prediction: every future audit of a specific configuration
will differ from the old ledger by exactly `v₂/φ(n)` bits.** Test:
recompute any banked `sepRes` figure both ways.

**A trade between the two places, and the family that defeats it.**
`c_fold(y) = c(y) + c(y+n/2)` governs the archimedean equality case
(`‖c_fold‖ = 0` ⟹ the bound is attained, R68) *and* the place-2 gain
(`c_fold ≡ 0 mod 2` ⟹ a full bit, R69) — in **opposite** directions. On
R68's own extremizer the exact evaluation gains **`2.1957` bits**, ten
times R68's proved `0.2180`-bit cap on every estimate. **But near-flips
separate them** (one broken antipodal pair at an *odd* offset:
archimedean cost unchanged, `ord_{(X+1)} = 1`), so the **worst-case gain
is `0.0000`** and the wall stands at `14.9943`. **Successor question,
typed and ranked: a lower bound on `ord_{(X+1)}(c_fold mod 2)` for
band-constrained `c`** — worth up to `2.0000` bits, and by R44 it cannot
suffice alone, which the measured `0.0000` independently confirms.
Status: OPEN, and it is the sharpest live sub-question the program has.

**The archimedean branch of exact evaluation has no witness.** Even
Rudin–Shapiro — 2-automatic, transfer-matrix, obeying the exact Golay
identity `P·P̃ + Q·Q̃ = 2h` (verified as a polynomial identity, `k = 1..6`)
— has resultant odd parts `1, 1, 17, 13217, 2113·8476663297`, then 36-
and 89-digit primes: **no pattern**. Prediction: **no closed form for the
Mahler measure / resultant of any full-support `±1` family will appear**;
the Golay identity is an equation in two unknowns, not an evaluation.
Test: exhibit one. (The literature agrees — Erdélyi 2014 exists because
not even nontrivial lower bounds were known.)

**And route #2's real shape, for the completion map.** Every closed form
in this family (Gauss, Jacobi, coset, Stickelberger) evaluates an object
given by an explicit **rule**; `harith`'s object is given by an implicit
**condition** (`q` vanishings mod `p`). **A condition has no evaluation
until it is solved.** So SYNTHESIS §14 A1.2 is not a technique awaiting
application — it presupposes the classification of the band's solution
set, i.e. `harith`. **Prediction: no exact-evaluation route will be found
that does not first classify the band's solutions**; the one exception is
the place 2, which needs no rule because mod 2 the signs die and `f_D`
degenerates to its support indicator. Status: OPEN as stated, and it
retypes A1.2 from "missing lemma" to "presupposes the conclusion".

## Status appends (post-R70 — the p-adic Poincaré seed, adjudicated)

**The seed's own pre-registration is confirmed on both branches, which
is the registry's cleanest possible outcome.** (a) STRUCTURE landed in
full: hierarchical eigenspaces = the `v₂` filtration = R36's Galois
orbits (one decomposition, three names; every Vladimirov operator is
Galois-equivariant for free); Kozyrev's `p = 2` wavelets = Haar wavelets
= coset exchanges = **the char-0 solution set**; and
`C_opt = 1/λ₁ = 1/n` exactly, minimised by the antipodal mode.
(b) HARITH inert at `0.0000` bits.

**A new registry-grade prediction, and it is falsifiable by a single
example.** A hierarchical Dirichlet form is diagonal in the `v₂` grading,
so it can only see the band's **Galois closure** (`1048448` of `1048576`
rows against the band's `4096` — a factor `256 = 1/γ`). **Prediction: no
ultrametric functional inequality — Poincaré, Sobolev, Nash,
log-Sobolev, spectral-gap, concentration — will ever price the band
rather than its closure**, because all of them are built from the
hierarchical form and the form is `v₂`-diagonal. Test: exhibit an
ultrametric functional inequality whose constant distinguishes two
configurations with the same `v₂`-level profile. Status: OPEN.

**`harith`, restated in the wavelet language (use this sentence).** The
Kozyrev/Haar basis spans exactly the char-0 solutions, so
**`harith` ⟺ the mod-`p` kernel of the band map does not grow past the
wavelet span.** Zero bits, but it is the shortest true statement of the
conjecture the program has, and it is the one that makes the physics face
("the vacuum is the wavelet basis") literal.

**The citable contribution, recorded so it is not lost in a route file.**
Determining the Poincaré constant is, verbatim, *"in general, a very hard
task"*, with Payne–Weinberger's `d/π` *"the best possible estimate in
terms of the diameter alone"*. On our tower it is exact (`1/n`), and the
reason is that **the chain condition plays convexity's role**: the
subgroup chain simultaneously diagonalises every hierarchical form, so
Rayleigh minimisation is a comparison of `v` numbers rather than a shape
problem. **Prediction: the ultrametric optimal-constant problem is
exactly solvable precisely under the chain condition** — i.e. the same
hypothesis R33 conjectures is sharp for the classification. Test: a
non-chain finite abelian `G` with a hierarchical form whose optimal
constant is not a rational function of the level data. Status: OPEN, and
it links the functional-analysis face to B2 of the completion map.

**Placement, third instance.** `π` is not in the finite model: the cyclic
gap is `|1 − ζ_n|² = 4sin²(π/n)`, **algebraic** at every `n`, and
`n²/(4π²)` is only its limit — while the ultrametric gap is a dyadic
rational at every level *and* in the limit. Together with R68's `Γ(1/2)`
placement, the law now reads: **archimedean constants are limits;
ultrametric constants are values.** And `1 − ζ_n` is the uniformizer at
2, so the Wirtinger gap and R69's exact valuation are **one element at
two places**, tied by `Φ_n(1) = 2`.

## Status appends (post-R71 — the pre-horizon adjudication)

**A1 → REFUTED AS STATED, REPAIRED (2026-07-30, R71).** Per this file's
rule, the entry above is not edited; its status changes here.
`Λ_max = C(B−1,⌊t/D⌋)+1` is **false** at every instance with `D ∣ t` and
`t/D ≥ 2`, by a characteristic-zero count needing no prime: a full
`μ_D`-coset has `Σ g^{rx} = 0` for all `r < D`, hence for every band row
`r ≤ q < D`, so **every** union of `j = t/D` blocks lies in the
zero-syndrome fibre and

```text
      C(B,j) − (C(B−1,j)+1) = C(B−1,j−1) − 1 ≥ B − 2 > 0     (j ≥ 2, B ≥ 3).
```

**Repair: `Λ_max` (blocked branch) `= C(B,⌊t/D⌋)`, and the blocked branch
is EMPTY when `D ∤ t`** — 16/16 exact, `n = 16, 32, 64`, primes to
`65537` (`n=16,q=1,t=4`: `28 = C(8,2)` vs A1's `22`; `n=16,q=3,t=8`:
`6 = C(4,2)` vs `4`). Evidence: `experiments/r71_pre_horizon.py` §5.
**The repair reproduces every one of the 26 validating cells**, so the
census record is not contradicted — it was uninformative.

**And the methodological entry, which is the more valuable one.** The
26/26 validation was **degenerate in a hidden parameter**: every
censused cell has `t/D = 1` exactly, and there `C(B−1,1)+1 = B = C(B,1)`.
**A prediction validated only where two candidate laws agree has not been
validated.** New standing duty: every census-exact prediction in section
A must state the parameter slice its cells occupy, and any new cell
request must move a parameter that separates the candidate laws. Status:
adopted as a rule.

**A3 → SCOPED (2026-07-30, R71).** The `l = 12` half-occupancy defect is
a statement about **`q`** — `M(l) = #{r ≤ q : v₂(r) = l}` is a function
of `q` alone — and therefore **cannot** be a pre-horizon or saturation
signature: it is constant along the capacity direction and present at
every occupancy, including the empty configuration. A3 stands as
predicted; its physics gloss ("innermost-shell irregularity before the
horizon") is withdrawn.

**A new census-exact prediction, A6.** `Λ ≥ 14 ⟹ the fibre is entirely
blocked`, for every `q ≥ 3` chain instance (measured: 11 exhaustive
cells, `B ≤ 16`, max gas fibre `13`). **Known exception class: `q ≤ 2`,
where the gas branch is on top** (`n=16,q=1,t=4`: gas `44`, blocked `0`).
The `B`-dependence is untested — the deciding cell is `(n=128, q=3, t=4)`
with `B = 32`, cheap and not yet run. Test: any `q ≥ 3` cell with a gas
fibre of size `≥ 14`. Status: OPEN.

**The prize's own margin is corrected downward by exactly 1 bit.** At the
prize `t/D = 63.5` is not an integer, so the blocked branch is empty and
the governing count is `C(t+u,t) ≤ C(128,64)`, whose margin under
`2^{128}` is **`3.8286` bits `= log₂(8√π)`**, not `4.8257 = log₂(16√π)`.
R71 reached the same factor 2 twice independently (the A1 branch count
and the equatorial-DOS normalisation `√(πB/2)`). **Prediction: every
future quotation of the prize margin is `3.8286` bits; `16√π` is the
margin's *double* and belongs to `2^{129}/C(128,64)`.** Test: recompute.

**The criticality-clustering signature is NOT supported by present data.**
4 anomalous of 20 records (non-block argmax) at `q = 2,2,2,4`;
permutation null `p = 0.4044` in `q`, `0.1052` in `q/t`. The coordinates
are now tabulated (R71.4). **Prediction: with the v7 tail added, the
`q/t` statistic reaches `p < 0.05`** — a genuine pre-registration, since
the present data cannot distinguish the claim from the null. Status:
OPEN, awaiting the laptop census.

**EOS entry: the two estimator columns are the two classical gases,
exactly — and the name is Tonks, not Van der Waals.**
`annealed_disjoint/annealed_loose = C(n−t,t)/C(n,t)` exactly (4/4 cells),
which is the excluded-volume `b`-term and nothing else. **Prediction: no
attractive (`a/V²`-analogue) term will ever be found in the census's
estimators**, because the model has no attraction; any future "van der
Waals" reading must exhibit the `a`-term or drop the name. Status: OPEN
(negative form).

## Status appends (post-R72 — G7, fermion emergence)

**G7 RESOLVES SPLIT (2026-07-30, R72), and the split is the entry.**
POSITIVE at the algebra layer: `(ℤ/n, q)` with `q(j) = j²/(2n)` is a
nondegenerate metric group (a modular abelian anyon theory of rank `n`)
with `σ = 1`, and `θ_j = −1` **exactly** on the shell `v₂(j) = v/2` —
`2^{v/2−1} = 512` labels at the prize, generating a **Lagrangian**
subgroup of order `√n` on which the braiding is trivial and `q` is not.
NEGATIVE at the particle layer: braiding needs `π₁ ≠ 0` and R67 proved
the frame is finite, so the `−1` is an **eigenvalue, not an exchange
phase**. **The dressing interface inherits a label, not an object.**

**GAPS.md's flagged contradiction risk DOES NOT FIRE — and the scopes
are now mandatory when quoting.** R50.1 = *"no fermionic **STATES**"*
(a claim about the amplitude vector `1_M ≥ 0`: no antisymmetric lift
exists in the Hilbert space). R72 = *"a `−1` topological spin on the
mid-shell **LABELS**"* (a claim about the spectrum of the diagonal
metaplectic `T` on the Fourier index). Neither implies the other in
either direction, and the toric code is the standard precedent (bosonic
qubit space, emergent fermion `ε = e×m` with `θ = −1`). **Neither may be
quoted as the other**; any future round that does has introduced the
contradiction, not found it.

**A new negative-form prediction, B-series.** No exchange statistic will
ever be exhibited in this model — for any label, not only the mid-shell
one — because `π₁ = 0` for every configuration space in the frame
(R67's finiteness, fourth application). **Test: exhibit a
non-contractible loop in any configuration space of the model.** Its
existence would refute R67's finiteness, not this entry. Status: OPEN.

**A new census/structure prediction, A7: the parity law.** The family's
statistics are governed by `v mod 2`: `v` **even** ⟹ a fermion at the
shell `v₂ = v/2` and **no** semions; `v` **odd** ⟹ **no** fermion and
semions at `v₂ = (v−1)/2`. Asserted exhaustively for `v = 1..14`; at
`v = 1` the model **is** the semion theory, and the prize (`v = 20`) sits
on the toric-code side. **So the toric-code / double-semion contrast is
literally the parity of the tower height** — the sharpest available
statement of where rank-`n` sits. Test: any `v` with both a fermion and a
semion, or with neither. Status: OPEN.

**And one correction to carry.** The pre-registration's *"the semion …
whose square sits at `−1`"* is **false**: `q(2j) = 4q(j)`, so
`θ_{2j} = θ_j⁴ = 1` — the fusion square of a semion is a **boson**,
exactly as in double semion (`s × s = 1`). The semion and the fermion are
**alternatives** indexed by `v mod 2`, never a tower.

## Status appends (post-R73 — the collar transfer)

**The Gauss paradigm is now typed, and the type forecloses a family of
future attempts.** `|G| = √p = ‖χ‖₂`: **the Gauss sum saturates
Parseval**, so its closed form *equals* the trivial bound rather than
beating it. **Prediction: no exact-evaluation identity of Gauss/Jacobi
type will ever produce an archimedean SAVING for `harith`** — the family
produces exactness, and `harith` needs savings. Test: exhibit a
character-sum identity whose value is strictly below the `L²` bound of
its own summand. Status: OPEN (negative form), and it retires the
"transfer the Gauss paradigm" genre as a source of bits while keeping it
as a source of identities.

**The pairing identity, bankable.** `σ_{−1}` is complex conjugation, so
`sepRes(f)² = N_{K/ℚ}(F(ζ))` with `F = f(X)f(X^{−1})` the
**autocorrelation** (18/18 exact, Bareiss). The involution buys
positivity, degree halving (`φ(n)/2`), and the symmetrised band
(`F ≡ 0 mod p` on `±{1..q}`, verified on all 396 same-fibre differences at
`(32,3,97,4)`) — and **no size**. Any future round quoting "the flip
buys invariance" must quote the price: `0.0000` bits.

**A6-adjacent, and the round's most durable object — the gap is a
missing GROUP, deficiency `2^{18}`.** `Stab({1..q}) = {1}` always;
`Stab(±{1..q}) = {±1}` exactly; and **no nontrivial subgroup of
`(ℤ/n)^×` is contained in `[1,q]`** (`n = 32..1024`). So the band is a
union of `U`-orbits only for `U = {1}`: **a rule for the trivial group and
for nothing else**, and the minimal group that would make it a rule is
the whole of `(ℤ/n)^×`, whose invariants are the `v₂` shells — the Galois
closure, `1048448` of `1048576` rows. **Prediction: every future
"make the band a rule" proposal will either be trivial or pass to the
closure, losing the factor `1/γ = 256` in rows.** Test: exhibit a
subgroup `U ≠ {1}` of `(ℤ/n)^×` with `U·{1..q} = {1..q}`. Status: OPEN
(negative form), and it is the group-theoretic type of R69.5's
condition-vs-rule gap.

**Two window-compatible multipliers, not one.** `heights_and_the_window`
§4 recorded *"the one window-compatible multiplier is 2"*. The count is
now **two**: the fold's `2` (non-invertible, window-semistable) and the
flip's `−1` (invertible, window-symmetrising via the pairing). The note's
§4 dichotomy should be read with both, and neither is enough: together
they generate a group of order 2 acting on an index-`2^{18}` problem.

## Status appends (post-R74 — complexity in the crystal)

**The wall now has a TYPE, and the type is a registry item because it
constrains every future attempt.** An archimedean property
`P_θ = [λ < θ]` is **useful** exactly for `θ ≤ budget = 1.0000` (R44's
extremality makes `budget` the only lower bound divisibility supplies)
and **large** exactly for `θ > λ(typical) = 9.5780`. **The two windows are
disjoint by `8.5780` bits at orbit 0 and `14.0780` at orbit 11** — that
separation *is* the wall. **Prediction: no property that is
simultaneously large, constructive, and a function of the spectral
magnitudes will ever be useful against the band-killers.** Test: exhibit
one — i.e. a poly-time spectral statistic holding for `1−o(1)` of
configurations and failing on every killer. Status: OPEN (negative form).

**And here the corpus is stronger than the analogy it borrows from.**
Razborov–Rudich must *assume* pseudorandom functions; our analogue —
**band-killers are archimedean-pseudorandom** — is **measured**, in three
independent null channels (R16's `GM/QM` `0.994–1.036`;
`NEG.DEPLETION`'s Mahler `+1.07`/`−0.26` sd; R68.4's `QM`). **Prediction:
a fourth archimedean channel will also come back null.** Test: any new
spectral statistic measured on the extra-prime witnesses. Status: OPEN.

**Scope, so the claim cannot be over-quoted.** This is a barrier against
a **named class**, not against all proofs: there is no
pseudorandom-function family here and no complexity class `C`. What
transfers is the *shape* and the *accounting*. **It is a type for the
missing proof, not an impossibility theorem** — and any future round
quoting "harith has a natural-proofs barrier" must carry that sentence.

**THE TWO-COORDINATE MAP (R74 × R73) — adopted as the program's route
triage.** Coordinate 1: the property may not be large **and**
constructive **and** archimedean. Coordinate 2: the proof must supply a
group under which the band is a rule (the band admits only the trivial
group; deficiency `2^{18}`). Every dead route is large-and-constructive
on (1) and trivial-or-order-2 on (2); **R69's place-2 valuation is the
only entry that escapes coordinate 1, and it is the only route that ever
gained bits (`2.0000` on the extremizer class) — the map predicts its own
one success.** **Prediction: the next route that gains bits will also be
non-archimedean, or will carry a group of order `> 2`.** Test: score any
future proposal on both coordinates before spending on it. Status:
adopted as a triage rule.

**CSP taxonomy: the model sits in the k-NAE / k-coloring class.** A5's
`sporadic_frac = 0 ⟺ A < 1` says the **first-moment bound is tight** at
our instances (reproduced `20/20`), which in the standard taxonomy means
`|S| = E|S|·e^{o(n)}` — *not* the k-SAT behaviour `E|S|·e^{−Ω(n)}` — and
that is the banked no-glass result reached independently. **Prediction:
no census cell will ever show `sporadic_frac = 0` with `A > 1` or
`sporadic_frac > 0` with `A < 1`** (this is A5 restated in CSP form, and
a violation would be a condensation transition). Status: OPEN, `20/20`.

**Tractability is a SPLIT, not a floor (R29 stands).** The anchored
branch is polynomial — output-linear fibre listing, `O(n)` membership,
FFT syndrome — and the gas branch is structureless. **Prediction: no
complexity floor will be found for the gas branch either**, since R29's
two quantifier reasons are untouched. Status: OPEN.

H8. **Two-axis ultrametricity (added 2026-07-30).** On a chain-driven
    platform (P8's ripple counter ideal: legs = radial axis), radial
    three-scale overlaps satisfy the strong triangle inequality
    EXACTLY (with integer mode-death heights), while lateral state-
    overlap distributions show NO ultrametric organization (cube
    statistics, no Parisi tree) — the exact INVERSE of the mean-field
    spin-glass signature (lateral ultrametricity). Source: the chain
    axiom + the fibres-are-cubes correction + measured concentration.
    Status: OPEN — the model's only prediction that DISCRIMINATES it
    from SK-type theories on one dataset.

## Status appends (post-R75 — the near-flip round)

**R74's map made a prediction and it held.** The map said the
archimedean channels stay null and the place-2 channel is the one that
might not be. **It is not: band-killers carry systematically higher
`(X+1)`-order than weight-matched random configurations, ratio `1.21 →
8.03`, monotone in `p`, saturating at `ord = φ(n)` exactly.** The three
archimedean channels sit at `0.99–1.04`. **This is the first non-null
channel in the program**, and the map's second successful prediction.
Status: the map is now twice-confirmed and stays adopted as triage.

**The successor question (R69) is ANSWERED and CLOSED.** A bound
`ord ≥ β·φ(n)` exists with `β = 1` — but it **is** the window note's
large-`p` rigidity at the place 2 (`ord = φ(n) ⟺ the support is
antipodally paired`, the sign-blind shadow of §7(c2)'s forced antipodal
symmetry), so it inherits that threshold: `log₂p > 5629.1` at the prize
against the challenge's `256`. **Bit-gain at the prize `0.0000`;
`1.0000` in the large-`p` phase, where it is the note's theorem
restated.** Status: CLOSED as a route; the address remains exact.

**A new registry item, and it is the sharpest thing the round produced.**
The place-2 saturation occurs **far below** the provable threshold:
measured complete at `p = 12289 = 2^{13.6}` where the note's theorem
needs `p > 2^{80}` (at `n=32, q=2`). **The distance between the true
forcing threshold and the provable one is now a number.** Prediction:
**every cell will show saturation at a `p` exponentially below its
provable threshold**, and closing that gap is worth the full `1.0000`
bit. Test: measure `ord` saturation at `n = 64, 128` and compare with the
note's per-cell threshold. Status: OPEN — and it is the most concrete
open lever the program currently has.

**A correction to R73 that the map depends on.** *"The band is a rule for
the trivial group and for nothing else"* is exact **for multipliers**
(subgroups of `(ℤ/n)^×` acting on the frequency index) and **false for
translations**: the band condition is invariant under the **full additive
`ℤ/n`**, order `2^{20}`. Coordinate 2 of the triage map must be scored
with both groups; `ord_{(X+1)}` is invariant under the large one, which is
why it scores best of anything in the corpus.

**And a unit correction that changes what is worth asking.** One unit of
`ord` is `1/φ(n) = 1.9 × 10^{−6}` bits, not one bit. Only bounds of the
form `ord ≥ β·φ(n)` have value (`β` bits). Near-flips are worth
`2^{v₂(offset)}/φ(n)` — **up to `0.5` bits for a 2-adically deep offset**,
`2 × 10^{−6}` for an odd one — so the family is *not* uniformly worthless
and future work must state the offset's valuation.

## Status appends (post-R76 — the four halves)

**The half-family FACTORISES, and the factorisation is the registry
item.** Three halves — `q/D = 1/2` (the deepest shell's occupancy),
`D/2 = q` (R34's half-block), `q+1−D/2 = 1` (R34's radical deficit) —
are one identity, `d₀ = 2q ⟺ q` a 2-power, in its ratio, size and
additive faces; and that identity is **forced** by the Schwarzschild
knife-edge, since `q = n/log₂p` with `n = 2^{20}` and `log₂p = 2^8` both
2-powers. The fourth half (`t/D = 63.5`) is **not** in that family: it
needs the `n/2`, i.e. the rate. **So the prize is doubly tuned — one
forced identity and one chosen rate — and `63.5` is where they meet
(integer part chosen, half forced).**

**R34's "tight by exactly one" is upgraded to an explanation.**
`deficit = q + 1 − D/2`, which is `1` **exactly** when `D = 2q`; off the
prize it is `953` (`q = 3000`) and `2048` (`q = 4095`). Any future use
must say *tight by one because `d₀ = 2q`*, not merely *tight by one*.

**The fifth half is a SELECTION EFFECT, not a criticality marker.**
ePrint 2026/680, verbatim: *"the rate `ρ(C) := k/L` is one of `1/2`,
`1/4`, `1/8`, `1/16`."* The corpus's instance picked `ρ = 1/2`.
**Prediction: no consequence drawn from "the prize is at the self-dual
rate" will survive re-instantiation at `ρ = 1/4`** — and anything that
does survive was really a consequence of `d₀ = 2q`. Test: re-run any
rate-dependent claim at `ρ = 1/4`. Status: OPEN, and it is a cheap audit
of a large class of banked physics-face statements.

**A new rate-independence prediction, A8.** With the observed radius form
`t = n(1−ρ) − q`, the half-integrality of `t/D` holds at **all four** menu
rates (`127/2, 191/2, 223/2, 239/2`) and `D ∤ t` at every one. **So R71's
empty pure branch and the spine audit's protection are RATE-INDEPENDENT**
— they follow from `d₀ = 2q` alone. Prediction: at `ρ = 1/4, 1/8, 1/16`
the pure (blocked) branch is empty exactly as at `ρ = 1/2`, while `63.5`
becomes `95.5, 111.5, 119.5`. Test: instantiate the census at another menu
rate. Status: OPEN.

## Status appends (post-R77 — the threshold gap attacked)

**The pre-registered `v₂(p−1)` hypothesis is REFUTED by its own
discriminator.** `corr(sat, v₂(p−1)) = −0.0855 / +0.1886` against
`corr(sat, log₂p) = +0.7517 / +0.7174`, and the magnitude effect
**survives at fixed `v₂`** (`+0.8615` within the `v₂ = 4` class alone).
Where a `v₂` signal is visible at all it runs **backwards**: at
`n=16, q=2` the non-saturating primes are `v₂ = 8, 5, 6` while every
`v₂ = 4` prime saturates. **Consequence: the prize's admissibility
(`v₂(p−1) ≥ 20`) does not hand it the bit**, and the wavelet-span
mechanism hunt is not launched.

**THE GAP IS NOW A SCALING LAW, and this is the registry's most
actionable item.** At fixed `(q,t) = (3,4)`: measured threshold
`p = 97, 257, 1409` at `n = 16, 32, 64`, fitting **`p ≈ n²/3`**
(`log₂p = 2log₂n − 1.65`, ±0.25 bits); provable threshold `20, 40, 80`
bits, i.e. **`log₂p ∝ n`**. **The truth is polynomial in `n` and every
theorem we own is exponential in it** — ratio `3.03 → 5.00 → 7.65`,
diverging like `n/log n`. **Prediction: no argument that prices one
archimedean budget against a fixed window will ever have a polynomial
threshold** — the window mechanism's is linear in `n` in bits by
construction. Test: exhibit a forcing argument with threshold
`p ≳ poly(n)`. Status: OPEN, and it names the missing theorem's shape.

**The single most valuable experiment on the board (named, cheap, NOT
run).** The matched-`γ` sweep: `γ = 3/16` at `n = 16, 32, 64`
(`q = 3, 6, 12`). The measured cells have `γ = 3/16, 3/32, 3/64` against
the prize's `1/256`, so the extrapolation across three orders of `γ` is
**not licensed**. **Prediction: at matched `γ` the measured threshold
stays polynomial in `n`.** If it does, the prize's `p = n^{12.8}` sits
~`218` bits inside the forced phase and the whole `1.0000` bit is
available with only the proof missing. If it does not, the polynomial
reading dies and the gap is `γ`-driven. Status: OPEN — run this next.

## Status appends (post-R78 — the SMBH spin batch)

**A new exact negative, and it is the angular twin of the no-fermions
theorem.** For every real configuration the angular energy distribution
is invariant under `r ↦ −r`, and angular momentum is `ℤ/n`-valued so only
that distribution is meaningful — hence **every oriented quantity (net
rotation, chirality, a spin axis) is identically zero: the model's states
do not rotate.** Verified to `1.0e-12`. **Prediction: no oriented state
quantity will ever be exhibited in this model.** Test: exhibit one; it
would have to violate `M̂(−r) = conj(M̂(r))`, i.e. leave the real
configurations. Status: OPEN (negative form). *Scope, as with R50.1 vs
R72: this is about STATES; label-level orientation is not excluded.*

**Capacity is provably spin-blind.** Every full coset kills every band row
alone, so `S_B` acts on the anchored fibre by permutation and
`Λ_max = C(B,⌊t/D⌋)` is `S_B`-invariant — it depends on **how many**
blocks, never on **which**. **Prediction: no in-model capacity statement
will ever acquire an angular dependence.** Test: any claimed
angular-dependent bound must break `S_B`-invariance, which the coset
identity forbids. Status: OPEN.

**And the astrophysical disagreement is a MISSING STRUCTURE, recorded so
it is not re-litigated.** The `~5×10^{10} M_☉` limit is spin-dependent
through the ISCO; the model has **no ISCO because it has no radial
geometry** (R42.4's discreteness — fourth application, after R67's Maslov
index and R72's braiding). The in-model bound is the `a = 0` case with no
family around it, i.e. **the spin-blind skeleton** of the astrophysical
statement. Any future "spin" must enter through a metric, never through
the fibre count. Status: CLOSED as a route; kept as a scope note.

## Status appends (post-R79 — the matched-γ sweep)

**R77's lever SURVIVES at prize-`γ`, reattributed from `n` to `1/γ = n/q`
— and this gates the R82 construction POSITIVE.** The literal matched-`γ`
sweep is degenerate (holding `γ` drives `q ≥ t`, Newton-injective, no
collisions — measured `0` pairs at `n=32,q=6,t=4`), but separating the
variables shows the forcing threshold is a function of **`1/γ`, not `n`**:
the matched-`γ=1/16` cells `(16,1)` and `(32,2)` agree to `0.2` bits
across an `n`-doubling, and the threshold is **flat in occupancy `t`**
(plateau `8.40` bits, `t=5..7`). The law is `log₂p_thr ≈ 3.16·log₂(1/γ)`
(polynomial in `1/γ`) against a provable bound linear in `1/γ` in bits.
Extrapolated to the prize's `1/γ = 256`: `log₂p_thr ≈ 24` vs the prize's
`256` and the provable `5629` — **~232 bits inside the forced phase.**

**A6-adjacent correction and sharpening.** R77's "polynomial in `n`" is
superseded: the driver is `1/γ = n/q`, the domain size `n` is inert at
fixed `γ`, and occupancy `t` is inert (plateau). **Prediction: the
forcing threshold `log₂p_thr` depends on `(n,q,t)` only through `n/q`**,
and is flat in `n` and `t` separately. Test: any two cells with equal
`n/q` have equal threshold (to `O(1)` bits). Status: OPEN, `2/2` matched
pairs so far.

**The residual gap, honestly.** The `n`- and `t`-dependences are measured
flat, so the only remaining extrapolation is in `1/γ`, from `16` to `256`
(four `log₂` doublings) — cleaner than R77's three-variable confound.
**Prediction: at `1/γ = 32, 64` (reachable via `t ~ n/2` at small `n`, or
`(n,q)` with a moderate `n`) the law `log₂p_thr ≈ 3.16·log₂(1/γ)` holds.**
Status: OPEN — the next cheap extension, if the doubly-tuned cells can be
sampled (not exhaustively).

## Status appends (post-R82 — the constructive attack)

**The polynomial forcing argument has a TYPE and a TARGET, and they are
the registry's most actionable items on the bit.** The wreath-FFT chain
recursion was tried and FAILS to compress the forcing — the binding
near-flip obstruction sits at level 0 (its `c_fold` is already nonzero
mod 2), so the descent has no tower to climb and R73's `2^{18}` group is
not supplied by induction. But the construction REDIRECTS, confirmed
`6/6`: the polynomial threshold R79 measured IS the **near-flip
elimination threshold** — a COUNTING statement, not a valuation descent
(elim-p = R79's saturation threshold exactly at all six cells).

**The target for the whole bit, precisely posed.** Prove
`#{near-flip band-killers} ≤ poly(n)·p^{−c}` for some `c > 0` — a
**first-moment bound on the low-weight near-flip sub-family** (not the
full family, R13; not a descent, R82.1). Measured: the count decays as
`poly(n)·p^{−α}` with `α ≈ 2`, so elimination is forced at polynomial
`p`, structurally deriving R79's law. **Prediction: the near-flip count
decays with a stable `α ∈ [1.5, 3]` at every cell, and its elimination
threshold is `log₂(N0)/α`, polynomial in `n`.** Test: measure `α` at
`n = 128`; a bounded-below `α` confirms the target is reachable. Status:
OPEN — this is the closest live route to the bit, and the remaining work
is a proof that `α > 0`, i.e. a second-moment/counting theorem on a
structured PTE sub-family.

**The prize, structurally forced (pending the bound).** With `α ≈ 2` and
`N0 ~ n² = 2^{40}`, the near-flip elimination threshold is `~20` bits vs
the challenge's `256` — so the near-flips are eliminated and the prize is
forced by counting, matching R79's `~24`. **This is the same conclusion
as R79's lever, now with a mechanism (near-flip counting) rather than a
raw extrapolation.**

## Status appends (post-R84 — the near-flip counting target, and a correction of R82)

**R82's `α ≈ 2` is REFUTED; the correct exponent is `α ≈ q`.** Clean
audit: `α = 0.97, 1.75, 3.28, 3.02` at `q = 1..4`. R82's `2` was a `q=2`
fitting artifact. The near-flips are **typical disjoint pairs** (their
count `= C(n,t)C(n−t,t)p^{−q}` to within `0.5–0.9×`, first moment
~tight), not a distinguished small family. The CAT(0) cross-check
independently gives `α =` transverse codimension `= q`. **Prediction:
`α(q)/q → 1` at every cell** (the exponent is the naive first-moment one).
Status: OPEN, confirmed `q = 1..4`.

**R82's reduction is DEMOTED and its optimism WALKED BACK.** The near-flip
first moment IS the R13 annealed count, whose prize threshold `2/γ = 512`
bits **exceeds** the prize's `256` — so a first-moment bound does **not**
force the prize (mode-12 deficit). R82's "harith reduced to a standard
first-moment counting theorem / closest we have stood to the bit" is
corrected: **the counting theorem needed is the SECOND moment
(concentration), which is mode 12** — the program's central wall — not a
fresh first-moment result.

**What survives, and the entangled gaps.** R79's *directly measured*
threshold is flat in `n` at fixed `γ` (where annealed decreases) and
`3–9` bits below annealed — a genuine second-moment steepening.
**Prediction: the true sporadic count falls below the first moment near
the elimination threshold** (this steepening is the whole content of
harith). Test: measure `count/E[count]` as `p → threshold` at larger `n`;
a ratio `→ 0` confirms concentration, `→ 1` confirms annealed (prize
unforced). The two gaps are now entangled: `3.16·log₂(1/γ)` (R79, prize
forced) vs `2/γ` (annealed, prize unforced) cannot be distinguished on
`1/γ ∈ [5,16]`. **This is the decisive open measurement**, and R74's
k-NAE tightness would favour the annealed (pessimistic) reading. Status:
OPEN — the honest status of the bit is: still behind mode 12.

## Status appends (post-R81 — the uniformization trichotomy)

**Caught pun, recorded — with a real common cause.** `χ(coset) = 0` is a
**character sum** (universal orthogonality, holds for every finite
abelian coset, no curvature input) and the parabolic `χ = 0` is an
**Euler characteristic** (a topological classification). Different
invariants sharing the letter and the value; identifying them is a pun,
the tell being that a universal statement cannot be a classification.
**But both descend from one fact — the domain is a group** (R56).
**Prediction: no result will ever ride on `χ(coset) = 0` *as* a
curvature/Euler statement**; any that appears to is using arithmetic
orthogonality. Status: CLOSED as a route, recorded so the pun is not
re-minted.

**The real coincidence is on the *other* `χ`, and it is worth keeping.**
R56's `χ_Euler(G_m) = 0` (the domain is parabolic) and today's
CAT(0)-flat `χ_Euler(T^k) = 0` are the **same topological invariant** —
flat = parabolic — genuinely aligned. **The prize's domain is parabolic
(rate-independent, a property of `G_m`) and sits in a CAT(0) flat.** This
is the honest geometric restatement the round delivers.

**The trichotomy is truncated to a dichotomy.** CAT(0) everywhere ⟹ no
spherical (`χ > 0`) leg; and curvature (fixed) cannot equal capacity
(a phase variable). **Prediction: no spherical/positive-curvature regime
will ever be found in the model** (the symmetry group is CAT(0)). Status:
OPEN (negative form). R56's p-adic Teichmüller kill reaffirmed — the
period route stays closed.

## Status appends (post-R85 — the elegant second-moment route BREAKS)

**The synthesis was make-or-break and it BROKE, honestly.** The elegant
route (second moment organized by replica overlap, R14+R69+R73+R75+R79+
R83+R84) is CIRCULAR, and partly INVERTED. The DEEP brief's
`harith ⟺ E[N²] ≈ E[N]²` is backwards: at elimination `N = 0` while
`E[N] = annealed = 40–330 ≫ 1`, so harith lives in the **condensation**
regime `E[N²] ≫ E[N]²` — a second moment proving concentration would
prove sporadics *exist*, i.e. disprove harith.

**MODE 12 IS THE FIXED POINT of second-moment attacks** — the round's
finding, and a registry item because it forecloses a class. Every such
attack collapses to a demand equal to the conclusion: (i) the fixed
instance behaves like the annealed ensemble (pseudorandomness, R74,
measured not proven), or (ii) the correction family is small with a known
law (false — R84: the near-flips are the bulk). **Prediction: no
second-moment / replica / cluster-expansion / interpolation argument will
prove harith without an input from OUTSIDE the ensemble** (the exact
global evaluation R44 named). The barrier (R74/R80) and the circularity
are the same wall. Test: any claimed second-moment proof must exhibit its
ensemble-to-instance transfer as a non-pseudorandomness step. Status:
OPEN (negative form), and it is the sharpest statement of why mode 12
resists.

**#139 reinterpreted.** The `count/E[count]` measurement stays worth
running — but as a direct measurement of the predicted **condensation**
(`count/E → 0`, the annealed loose), **not** as the elegant route's
empirical test: the route is circular regardless of #139's outcome.
Prediction: `count/E[count] → 0` near elimination at larger `n`
(condensation confirmed), consistent with harith being possible and the
annealed loose, proving neither. Status: OPEN (gated to builder/laptop).

## Status appends (post-R86 — the large-deviations rate function)

**The rate function is the CORRECT FRAME for harith, and it RELOCATES
(does not escape).** Unlike R85's second moment (a concentration tool),
the rate function is built for condensation: **harith = `I(0) > 0`** (the
atom at `N = 0` with `E[N] ≫ 1`). This is the honest name for what a
proof computes. But duty 2 closes negative: the R79 matched-`γ` family is
a **deterministic** sequence, not a probability ensemble, and the rate
function requires a measure — so over it the object is a deterministic
growth-rate gap `J = lim(1/λ)(log E[N] − log N)`, whose positivity is
harith and whose sign **#139 measures** (`count/E → 0`). Computing `J` is
computing the true count's growth rate = R44's exact global evaluation —
**relocation, not escape**.

**R85's fixed point CONFIRMED from the large-deviations side.** The rate
function inherits R85's ensemble problem verbatim (`I` = Legendre of
`log E[e^{θN}]`, needs the measure); the three ensembles are the circular
pseudorandom one, the annealed random-`p` one, and the deterministic R79
one. **The correct condensation tool still hits the ensemble wall** —
mode 12 is the fixed point of large-deviations attacks too. **Prediction:
no rate-function / large-deviations argument will prove harith without an
input from outside the ensemble** (exact global evaluation, R44). Status:
OPEN (negative form), reinforcing R85.

**#139, now doubly interpreted.** `count/E[count] → 0` is (a) the
condensation signal (R85) and (b) deterministic-rate-gap positivity
`J > 0` = the analogue of `I(0) > 0` (R86). It measures the target
directly but proves nothing without the ensemble transfer. The
parallel-axis theorem `E[N²] = Var + E[N]²` confirms condensation is
variance-dominated (the rate function is non-quadratic, `I(0) > 0` atom,
not Gaussian) — `[VOCAB]`, no handle.

## Status appends (post-R87 — Banach contraction at infinity)

**The archimedean contraction is real and its constant is named, but it
RELOCATES (third consecutive time).** Birkhoff: `L = tanh(Δ/4)` for any
positive `T` with fixed point = crystal, and **`L < 1 ⟺ Δ < ∞ ⟺ T
strictly positive ⟺ no sporadic near-vacuum ⟺ harith`.** So the
contraction constant `L` IS R44's missing archimedean input; naming it
does not escape (proving `L < 1` = proving harith). **Prediction: the
sharpest decidable-in-principle form of harith is `Δ < ∞`** (finite
projective diameter of the transfer operator). Test: any claimed Banach
proof must exhibit `L < 1` as a non-harith input. Status: OPEN.

**A concrete theorem: the fold's archimedean shadow is NEUTRAL (`L = 1`).**
The fold matrix is sparse with zero entries, so `Δ = ∞` and
`L = tanh(∞/4) = 1` — R38's deficit-invariance in Birkhoff language,
independent of harith. **The prize sits at the neutral/parabolic/`χ = 0`
point (R76) where Banach's strict-contraction hypothesis fails by the
flatness.** The crystal is a **neutral, not attracting**, fixed point (a
contracting `T` would make it attracting = concentration = disprove
harith, R85).

**THE META-FINDING — every elegant frame relocates to the same wall.**
Three consecutive: second moment (R85), large deviations (R86),
Banach/Birkhoff (R87). **The contraction constant `L`, the rate function
`I(0)`, the second-moment ratio, and the projective diameter `Δ` are four
names for one number**, and computing any is computing harith.
**Prediction: no fixed-point / variational / free-energy reframe will
escape** — they are all R44's exact-global-evaluation wall dressed
differently. This is the natural-proofs barrier (R74/R80) in its most
general form: harith is a fixed point of its own proof strategies.
Status: OPEN (negative form), and it is the program's sharpest
structural statement about why the last step resists.

---

## R88 (task #144, 2026-07-30) — the deployment cut, and the local/global split of the archimedean object

**The band edge is NOT the proven boundary, and the miss is an exact
formula.** Writing every FRI radius as `δ = 1 − ρ − g`, the band (the last
orbit) is `g = q/n = 1/log₂p`, and the best proved backoff is
`γ* = (1+log₂n)/(2 log₂p)`, so **`γ*/γ_band = (1+log₂n)/2` exactly and
`p`-independently** (`= 10.5` at `n = 2^20`). **Prediction: no reparametrisation
closes that factor** — it is `(1 + log₂n)/2` because the norm-per-rung ledger
pays `1 + ½log₂n` per rung where the band pays `1`. Test: any claimed proof at
a backoff below `γ*` must exhibit the missing half-`log₂n`. Status: OPEN.

**`harith` is worth `26–41` bits per large-field deployed card, and `0` at
31-bit bases.** Daylight (band edge minus best-proved) vs residual overdraft
(capacity minus band edge): `27.23/3.76` ethSTARK, `36.50/4.44`
Plonky3-Goldilocks, `36.87/7.73` Stone-Cairo, `26.25/3.21` Stwo-circle — ratio
`4.5×–9.1×`. **Prediction: `harith`'s deployment value is `82–90%` of the
conjecture gap above the proved strip, never "just the overdraft".** And at
KoalaBear the band edge (`106.98` b) is **`7.97` b above** #125's proven ceiling
(`99.01` b), so **the band cut is a large-field statement**; small-field systems
are not rescued by `harith` and must be repriced, not re-proved. Status: MEASURED
(`experiments/r88_band_vs_capacity_cut.py`), reproduces every banked number.

**A shipped-parameter audit finding.** Plonky3's `CapacityBound` backoff
`η = ρ/20` is rate-dependent; the band width `1/log₂p` is not. Crossover
`ρ = 20/log₂p`. **At Goldilocks only `ρ = 1/2` clears it — at `ρ ≤ 1/4` the
deployment sits strictly inside the band edge, a radius `harith` would not
license even if proved.** Test: any future `CapacityBound` calibration should be
rate-independent. Status: MEASURED.

**THE ARCHIMEDEAN OBJECT SPLITS IN TWO, AND ONLY ONE HALF IS COMPUTABLE.**
R88's part-2 answer to "is our gamma factor determined by symmetry alone?" is
**yes** — `√n` (self-dual finite normalisation), `Γ(1/2) = √π` (Tate's
archimedean local factor), `Γ(1+q/2)^{1/q}` (the `L_q` normalisation; `harith`'s
ledger is the `q→0` member `e^{−γ_E/2}`) — all fixed by self-duality, all
`harith`-independent, **all banked already at R44.3 and R68**, and all worth
`≤ 0.2180` bits against `14.9943`.
**Prediction (the sharpened form, and it supersedes the hope that a computable
gamma factor is an escape): every archimedean LOCAL FACTOR in this program is
symmetry-determined, computable, and worth `≤ 0.2180` bits; the missing input is
an archimedean GLOBAL SUP (`|N(c(ζ))| < p^{q/2}`, `=` R87's `L`, `=` R86's
`I(0)`), which is `harith` itself.** This is RH's own shape — knowing `ζ`'s
Γ-factor exactly is worth zero toward RH — so the analogy, taken faithfully,
*predicts* the inertness the corpus measured independently.
**Operational test, now mandatory for every future archimedean proposal: classify
it as LOCAL FACTOR or GLOBAL SUP before pricing it. Local ⟹ inert by R68.
Global ⟹ it is `harith`, by R44/R87.** Status: OPEN (negative form); the
local/global triage is the round's transferable instrument.

---

## R89 (task #145, 2026-07-30) — the place-selection law, and two inversions

**THE PLACE-SELECTION LAW (banked, swept).** Classify each banked *quantity*
by its defining functional: **Type F** = a finite algebraic computation at
finitely many places on a fixed instance (valuation, resultant, group order,
binomial, exact identity); **Type S** = a `sup`/`max`/`lim` over an
instance-unbounded family (Mahler measure, `Λ_max`, `Exc`, Birkhoff's `Δ`,
`I(0)`). **Law: every Type-F quantity is SOLVED; every OPEN quantity is Type S.**
Swept over all 388 claims: `14` OPEN, **all 14 Type S**, **zero** open Type-F,
**zero** open place-2. R39.5 is the law's *boundary condition*, not a violation
— `harith`'s truth value is a decidable bit, but the quantity the route needs is
`sup_c GM(c)`, and the brute `Σ₁` witness is precisely "Type S over a finite
family reduces to Type F, at cost `2^{~10^6}`". **The law is a FEASIBILITY law
on R80's axis.** Honest fence: one direction is near-tautological; the content is
the census. **Prediction: the next `OPEN → SOLVED` transition arrives with an
EXHIBITED EXTREMAL FAMILY** (sup → max at a named point ⟹ Type F). R68's `0.2180`
cap already has that shape; `Δ` and `I(0)` do not. **Test: any claimed solution
of a Type-S quantity without a named extremal family is to be audited for a
hidden ensemble assumption (R85).** Status: OPEN (standing audit rule).

**`harith` is NOT a square-root-cancellation claim — it is `√t` stronger.**
Parseval/AM–GM (an *identity*, already ours) gives `GM ≤ 2√t = 10.4943` bits;
the estimate route needs `GM < p^{M/φ(n)} = 2` = `1.0000` bit, **`t`-independent**.
Gap `9.4943` (orbit 0) / `14.9943` (orbit 11). **Prediction: no positivity or
character-sum theorem will close this, because `O(1)` is FALSE for generic `±1`
data (Mahler `≈ √deg`) and R68 exhibited the attaining family.** The Weil
precedent inverts: `|α| = √q` is the hard-won *conclusion* there and the free
*starting line* here. Status: OPEN (negative form).

**The `½` in `p^{q/2}` is a PRIME COUNT, and the `τ = i` category error is now
threefold.** `M = #{odd r ≤ q} = ⌈q/2⌉` (R15.3's Galois multiplicity), tight by
R16.1 *because* it is a count. A valuation is an integer; `Re(s)` is a continuous
parameter. **Prediction: no critical-line/critical-point transport will succeed,
because every one needs a parameter space (moduli, character variety) and our
involutions act on OBJECTS.** Status: OPEN (negative form), three data points
(R46 `τ=i`, R88 strip, R89 line).

**The involution's ANTI-fixed locus is the hard class.** Our one order-2 map is
the half-shift `σ : y ↦ y + n/2` (`S` has order 4, `S² = PARITY`). Measured
`n = 16..128`: the **fixed** (`+1`) sector has every odd row zero ⟹ `sepRes ≡ 0`
(degenerate); the **anti-fixed** (`−1`) sector *is* the antipodal flips, with
`c_fold ≡ 0` exactly and `mean/4t = 1.000000` = R68's equality case.
**Prediction: any structure theorem for `harith` must be stated on the `−1`
eigenspace of `σ`.** Status: MEASURED, and the sharpest available localisation of
the extremal family.

**`ℚ_p` IS NOT ORDERABLE at the prize's prime — a second, independent name for
the missing archimedean input.** `p ≡ 1 mod 2^20 ⟹ p ≡ 1 mod 4 ⟹ −1` is a QR
⟹ (Hensel) `−1` is a square in `ℚ_p` ⟹ no order. Verified to `p^9` on
`7340033 / 13631489 / 23068673`. R44 forbids finite-place-only proofs by strong
approximation; R89 forbids order-only completions by non-orderability.
**Prediction: THE ORDER is the archimedean input's proper name** — every
successful archimedean step in the corpus uses an order comparison, and no
place-2 argument can supply one. Status: OPEN (structural).

**Eudoxus is LITERAL and produces exactly `ℚ`.** Every *linear* banked tower
sequence is an honest almost-homomorphism (classes `1/2`, `1`, `1/256` — all
rational); every *superlinear* one (`φ(2^v)`, `C(v,2)`, `(v/2)log₂v`) has
unbounded defect and no class; and our irrational constants (`e^{−γ_E/2}`, `√π`,
`0.2180`, `tanh(Δ/4)`) are **suprema over** the tower, not growth rates **of**
it. **Prediction: "reals as tower boundary data" is a construction, not a source
— no new real will be produced from the tower's linear data.** Status: MEASURED.

---

## R93 (task #149, 2026-07-30) — two positivities, and the puncture has a name

**THE TWO-POSITIVITY SEPARATION (the round's transferable rule).** SPECTRAL
positivity (PSD / Gram / `CC†` — an eigenvalue statement, AGGREGATE) and
ENTRYWISE positivity (Perron–Frobenius cone interior — `Δ < ∞`, POINTWISE) are
**logically independent**: `I` is positive definite and invertible with `Δ = ∞`,
`L = 1`; `[[1,2],[2,1]]` has `L = tanh(log4/4) = 0.3333` and eigenvalues `3, −1`.
**Prediction: no spectral-positivity theorem will ever supply R87's `L < 1`**, and
conversely no cone argument will supply a Gram nondegeneracy. **Operational rule,
now mandatory: before importing any "positivity ⟹ …" theorem, classify it
SPECTRAL or ENTRYWISE.** Status: EXACT (two witnesses), standing triage rule.

**ADH's PUNCTURE HAS AN EXACT NAME HERE.** For the fold, `g := T*T = 2P_σ`,
`g² = 2g`, `spec(g) = {0, 2}` each with multiplicity `n/2` (verified `n = 8..64`)
— PSD and **rank-deficient by construction**. And
**`ker(g)` = the σ-anti-invariant sector = the antipodal flips = R68's equality
case = R89's location of `harith`'s extremal class.** **Prediction: any
reconstruction/recovery framing of `harith` will reconstruct on the *support* of
`g` (the even sector, where `sepRes ≡ 0` and `harith` is silent) and be vacuous on
the kernel.** Test: R93's own ADH import already does exactly this. Status: EXACT.

**Four of five live positivity readings are SPECTRAL; R87's is the odd one out.**
ADH App. B, Weil/Hodge (R89), DEEP's Gram nondegeneracy, R94's Bochner SOS, and
R93's `ker(T*T)` are all spectral; only R87's Birkhoff `Δ` (and Perron–Frobenius
irreducibility) is conic. **Prediction: the wall degenerates on a KERNEL, not on a
cone boundary — so the actionable line is R94's exact SOS identity, and R87's
frame is the right STATEMENT of the wall but the wrong TOOL.** Status: OPEN, and
this is the handoff R89→R93→R94.

**The static functor: "complete at level 0" is not a weakening.** R38's
deficit-invariance makes the invariant's separating power level-independent, so
complete-at-0 ⟺ complete-at-every-level ⟺ `FibreTransitive` ⟺ `harith` (R83);
in ADH language, NO PUNCTURE. **Prediction: an NbE proof of `harith` is not an
independent route** — DEEP's own consistency check, now confirmed with the
mechanism. Status: RESOLVED (negative).

---

## R94 (task #152, 2026-07-30) — the Bochner identity is Parseval, and integrality kills the estimate route on the extremal class

**THE BOCHNER IDENTITY EXISTS AND IS R68's.**
`Σ_{m odd}|ĉ(m)|² + (n/2)‖c_fold‖² = 2nt` — exactly Witten's shape
(`|∇ψ|² + curvature = boundary mass`), verified exactly `n = 8..64`, with
**equality iff `‖c_fold‖ = 0` iff the antipodal flips iff `ker(T*T)`** (R93). But
it is **inverted in content** (the flat equality case is the *adversary*, not the
rigid good case) and it **telescopes to Parseval** down the tower
(`E_l = (n/2^l)‖c^{(l)}‖² − (n/2^{l+1})‖c^{(l+1)}‖²`, `Σ_l E_l = n‖c‖² − |ĉ(0)|²`,
exact). **Prediction: no re-bracketing of the quadratic layer will gain a bit** —
R38's "exact and worth exactly zero", now closed as a telescoping. Status: EXACT.

**THE ESTIMATE ROUTE IS DEAD ON THE FLIP CLASS — EXACTLY, BY INTEGRALITY.**
On `ker(T*T)`, `c ≡ 2D (mod Φ_n)` with `D = 1_A` a `0/1` polynomial of degree
`< n/2`, so `|N(c(ζ))| = 2^{φ(n)}|Res(Φ_n,D)| ≥ 2^{φ(n)}`, i.e. **`GM ≥ 2`**,
unconditionally, equality iff `1_A(ζ_n)` is a unit. The route needs `GM < 2`.
**Prediction (strong, and it supersedes R68's cap on this class): the archimedean
repair budget on the antipodal-flip class is `0.0000` bits, not `0.2180` — the
obstruction is integrality of a resultant, not tightness of an inequality, so no
sharper estimate of any kind can close the prize there.** Test: any proposed
archimedean improvement must be checked against `GM ≥ 2` on flips first.
Status: THM (verified `n = 8, 16, 32`).

**R13's KNIFE-EDGE HAS A MEANING.** The route is possible on the flip class **iff
`q·log₂p > n`**, and the prize sits at `q·log₂p = 1048576 = n` exactly.
**Prediction: `q·log₂p = n` is the death-line of the archimedean estimate route on
`harith`'s extremal class — a THIRD tuning on top of R76's double-tuning, and the
reason the knife-edge keeps reappearing.** Status: EXACT.

**SOS EQUALITY PINS THE CONFIGURATION, NEVER THE OPERATOR.** Equality forces
`c(y) + c(y+n/2) = 0` for every `y` — a real pointwise condition — but on the
**vector**, while R87's `Δ < ∞` is about the **operator's** entries; and the
algebraic equality case (`|Res| = 1` ⟺ a unit) is a determinant condition, i.e.
spectral. **Prediction: R93's SPECTRAL/CONIC separation is not crossable by
equality-case analysis** — pre-registered outcome (b), sharpened form confirmed.
Status: EXACT.

**THE TYPE OBSTRUCTION (the round's most transferable statement).** SOS lives on
**quadratic** forms; `harith`'s functional is `Σ_{m prim} log|c(ζ^m)|`, a
**logarithm**. The step between is **Jensen**, whose gap is transcendental in the
coefficients and carries no SOS certificate (R68 priced it at `≤ 0.2180` bits).
**Prediction: the Bochner/SOS escape reaches the quadratic layer exactly — it IS
Parseval — and stops one function-type below the wall. Any future "exact identity"
proposal must be checked for whether it lives above or below the logarithm.**
Status: OPEN (negative form), and it is the sharpest statement yet of why DEEP's
item-5 escape does not open.

---

## R90 (task #146, 2026-07-30) — two metadata rulings, and the Hessian is the complementary projection

**OVERLAP-ULTRAMETRICITY: ARTIFACT, with a closed form.** In `J(B,2)` the
distance takes only two values, and a strong-triangle violation is exactly a
**3-edge path in `K_B`**, so
`isoceles = 1 − B(B−1)(B−2)(B−3)/(2·C(C(B,2),3))` = `0.400000 / 0.743590 /
0.922233 / 0.978653` — matching the measurements to every printed digit.
**Prediction: no hierarchical/RSB signal will be found in any two-valued-distance
family; the correct null is a matched two-valued spectrum, against which the
excess is identically zero.** The do-not-cite fence is liftable with this ruling
attached. Status: EXACT (brute-forced at `B = 4, 8`).

**R38.6: THE PRE-REGISTRATION WAS DEFECTIVE, on pre-existing grounds.** All nine
tested cells sit deep in R15.4's unforced phase (deficits `−6.10` to `−56.68`),
and `"E[N] > 1"` predicts `"K* = 1 found"` in **9/9 cells**, the single exception
being the only cell at the annealed threshold (`E[N] = 2^{−0.0}`). **The falsifier
measured R13's annealed count and nothing else — its refutation reading is
RETRACTED.** The builder's measurement stands; the `q = D−1` refinement (clean at
`t = D`, `85152` sporadics at `t = 2D`) is the real product; the `K > 1` curve is
still unrun. **Standing rule extracted: price a PRE-REGISTRATION against the
banked criteria before registering it, exactly as R36 requires for a repair.**
Status: EXACT.

**`Hess(Q) = 2n·P_anti` IS THE COMPLEMENT OF R93's `g`.** `Q(c) = Σ_{m odd}|ĉ(m)|²
= n‖P_anti c‖²` (exact, `n = 8..64`), so `Hess(Q)/(2n) + g/2 = I`. Consequences:
**(i)** a projection has spectrum `{0,1}` — **no transition width** — so #150's
zero-width shell jump is a **theorem** and **no Airy window can live on the shell
axis**; any oscillation window must be **lateral** (`D` vs `p` near threshold,
where R77/R79 measured real width). **(ii)** Degeneracy locus `=` condensation
locus, the **fifth exact name** for the one number (with `L`, `I(0)`, the
second-moment ratio, `Δ`). **Prediction: DEEP's stationary-phase picture is dead
radially and open laterally.** Status: EXACT.

**SALIÉ EVALUABILITY IS EXACTLY THE SOLVED CASE.** Coset unions give a geometric
series (identically `0.0000` on the band); generic sets have no multiplicative
structure to twist. **Prediction: evaluability and the open problem are
complementary by definition — no closed-form evaluation will ever cover the open
configurations.** Status: EXACT.

**THE PRIME-FREE-GEOMETRY LAW, sharpened.** Geometry prime-free, occupancy
prime-dependent, **and the interface is the knife-edge** (`q·log₂p` vs `n`, R94).
Status: banked.

**DELIGNE–ILLUSIE: RIGHT SIDE OF R94's FENCE, WRONG PLACE.** D-I is an arithmetic
*identity* mechanism (so on the exact-evaluation side) with hypotheses satisfied
trivially here, and its conclusion is cohomological hence **spectral** — but
R94's obstruction `|Res(Φ_n,D)| ≥ 1` is **archimedean**, and Frobenius splitting
is a finite-place device that cannot bound an integer's absolute value.
**Prediction: R44's prohibition applies to every char-`p` structural device,
D-I included.** Status: KILLED for the asked question.

**THE SPIN OBSTRUCTION FIRES — any Bochner identity must be METAPLECTIC.**
Milgram `σ = 1`, semion `c ≡ 1 mod 8`, and R12.7's `ℤ[ζ₈]` anomaly (*"the
obstruction to extracting that square root inside the group"*) are a
double-cover obstruction of exactly `w₂` type. **Prediction: the spinor bundle for
any future SOS identity is the banked Weil representation (#53, R62), not a naive
Dirac bundle — and R94's type obstruction (quadratic vs logarithm) applies to the
metaplectic version identically.** Status: OPEN (form identified, identity not
produced). Attribution flagged UNVERIFIED AT SOURCE pending the scanner note.

---

## R91 (task #147, 2026-07-30) — the finite place has neither ORDER nor ANGLE

**ANGLES ARE ARCHIMEDEAN — NOW A THEOREM, AND IT COMPLETES R89.**
Jordan–von Neumann plus the ultrametric inequality: `‖x+y‖² + ‖x−y‖² ≤ 2max² ≤
2(‖x‖²+‖y‖²)` **always**, strict already at `x = y = 1` (`1/4` vs `4`, factor 16).
So **`ℚ_p` has no inner product, hence no angles**; and R89 proved it has **no
order**. **Prediction: every archimedean step in this corpus is either an ORDER
comparison (a size bound) or an ANGLE computation (Parseval / Cauchy–Schwarz /
Gram), because those are exactly the two operations the finite place cannot
perform — and R44's missing input must be one of them.** Test: classify any
proposed archimedean input as order-type or angle-type; there is no third kind.
Status: THM.

**THE SINGLE-INSTANCE QUANTIFIER IS THE CLOSED-POINT/GENERIC-POINT SPLIT.**
Theory lives at the generic point (residue field `=` the function field `k(t)`);
the prize is a **closed** point (small residue field). Generic properties hold on
a dense **open** set of closed points, **not at every one**. **Prediction: every
future "it holds for generic `p`" result will fail to transport to the prize for
this reason, and R77/R79's exceptional primes are the closed complement.** This is
a NAME, not an escape — consistent with R80 (the closed point is still decidable,
just not reachable from the generic one). Status: EXACT.

**THE GRAM/FFT PROGRAM IS DOUBLY DEAD.** No `O(n)` acts (second reason beside
R35's Noether decline), and by the theorem above there are **no inner products at
place 2**, so any Gram coordinatization is archimedean-only — where R68 already
capped the class at `≤ 0.2180` bits. **Keeper placed: PTE `=` apolarity,
catalecticant `=` rank `=` SPECTRAL**, i.e. the side R93 proved cannot reach R87's
conic statement. **Prediction: no invariant-theoretic route reaches the wall.**
Status: KILLED.

**Three placements.** R33's chain condition **is** the DVR axiom (`ℤ/2^k` has
`k+1` totally ordered ideals — the maximally degenerate modular lattice), so the
lattice generality buys nothing. Chirality is an **ANOMALY** (no global choice
exists — the `ℤ[ζ₈]` square-root obstruction), not a branch **CONVENTION** (where
a choice exists): different in kind. And `e₂ = φ(n) = deg` because `Φ_{2^v}(1) = 2`
makes 2 **totally ramified** — one branch point, full monodromy — so the two
readings of `φ(n)` in R69's formula coincide by a theorem rather than by accident.
Status: EXACT.

---

## R92 (task #148, 2026-07-30) — logical relations die at shell 0

**THE PLOTKIN SKELETON IS AVAILABLE — AND THE PROOF DIES AT THE FIRST STEP.**
R94's telescoping makes every shell energy a function of the **radial** profile
(`E_l = (n/2^l)‖c^{(l)}‖² − (n/2^{l+1})‖c^{(l+1)}‖²`), so shell-indexed
reducibility candidates are well defined and fold-closed at every level of the
13-shell tower. **But the radial data does not determine the target functional:**
at `n = 8` the single profile `[6,2,2,0]` carries `|N| = 2` *and* `|N| = 98`
(**ratio 49**, three distinct values); at `n = 16`, `8` vs `136`. **Prediction: no
shell-indexed predicate built from radial data can prove `harith`, and the
death-shell is SHELL 0, not a late one.** Status: THM (exhibited falsifier).

**THE REASON IS JENSEN AGAIN — R94's TYPE OBSTRUCTION IN PROOF-THEORETIC
CLOTHING.** A shell energy is a **sum** over the shell; `harith`'s functional is a
**product**. Sum → product is AM–GM, whose gap lives in the *distribution within*
the shell — the **Galois angle**, i.e. R90's **lateral** coordinate — while the
radial profile records only total mass. **Prediction: every radial/inductive proof
strategy fails at the same step, and the diagnostic is always "does the predicate
see the lateral coordinate?"** Status: EXACT, and it is now the standing test for
tower-induction proposals.

**AND R74 APPLIES VERBATIM ANYWAY.** A reducibility candidate is a
largeness-preserving, semantically-defined predicate — **the natural-proofs
barrier's own target class** (windows disjoint by `8.5780` / `14.0780` bits).
**Prediction: even a lateral-aware candidate would then be caught by R74**, so
normalization-theoretic routes are doubly blocked. Status: KILLED.

**Three placements.** R39.5 sits in the Statman/Grzegorczyk-`E₄`/TOWER
neighbourhood **by shape only** — no completeness claimed or available, since a
single finite assertion has no complexity class (R29, R80). NbE succeeds **iff**
the invariant is complete **iff** `harith` (R93/R90), and item 3's failure is the
same fact from the other side: reification needs the lateral data. Category
bookkeeping is **naming-only** — `ℤ` initial, `Spec(ℤ)` terminal, universal
properties as comma-category initial/terminal objects, CCC `=` STLC — correct
names, no computation, composing with R91's metadata 7 (*the prize is a closed
point of `Spec(ℤ)`*). **Sourcing decision recorded: the irreducible-closed ↔ prime
correspondence is a four-fetch miss — derive it, stop chasing pages.**

---

## R95 (task #154, 2026-07-30) — spatiality is Dirichlet, quantitative spatiality is Linnik

**THE ENOUGH-POINTS LITERATURE CANNOT SUPPLY A FINITE CUTOFF — ARCHITECTURALLY.**
Points **are** ultrafilters (BPI = choice ⟹ no size bound by construction), and
locale theory's constructive half is precisely its **point-free** half (localic
Tychonoff constructs no points). **Where it is quantitative it has no points;
where it has points it is not quantitative. Prediction: no theorem in this
literature will ever bound a point at a finite cutoff — the question is retired,
not open.** Status: KILLED (structural).

**THE CLASSICAL ANALOGUE, EXACT.** Spatiality `=` **Dirichlet** (points exist);
quantitative spatiality `=` **Linnik** (the least point is `≤ X`) — a separate,
harder theorem. Measured on our own admissibility: least `p ≡ 1 mod 2^v` runs
`3, 5, 17, 17, 97, …, 5767169, 7340033` for `v = 1..20`. **Prediction: every
"enough X exist" frame the program imports will have this shape — existence
proved, location a different theorem — and the location half will carry the R39.5
ineffectivity signature.** Third appearance (Voronin R88, `Σ₁` witness R89, least
admissible prime R95). Status: EXACT.

**COSTUME DUPLICATION CONFIRMED: the locale frame IS the scheme frame.** A
spectral space is by definition `Spec` of a commutative ring, and *"sober with
unique generic points"* is literally R91's closed-point/generic-point condition.
**Prediction: no further topological reframing of the quantifier will add
content** — R91's naming is the canonical one and later frames will re-derive it.
Status: CONFIRMED.

**AND THE ONE GENUINE ADDITION IS UNAVAILABLE.** Pointless locales exist
(surjections `ℕ → ℝ`: nontrivial lattice, no points), so lattice-truth can exceed
point-truth **absolutely** — but `Spec(ℤ)` is spectral ⟹ sober ⟹ **spatial**, so
this cannot happen here. **Prediction: `harith` is never a "no points at all"
failure; it is always a "no uniform certificate" failure.** Status: KILLED.

**QUANTITATIVE SPATIALITY IS NOT SCARCITY.** The cutoff holds `~2^{229.5}`
admissible prime-points (`256 − 19 − 7.47`). **The difficulty is that each must be
checked and the lattice certifies none — R74/R80's barrier wearing a topology.**
**Prediction: any frame that reduces `harith` to "are there enough X" is
misdiagnosing it; the correct form is always "is there a uniform certificate over
X".** Status: EXACT.

**A THIRD NAME FOR R91's THEOREM.** A Stone space is **totally disconnected**;
`ℝ`'s **order** (IVT) and **angle** (inner product) are both consequences of
**connectedness**; `ℚ_p` is totally disconnected and has neither. **No order
(R89) `=` no angle (R91) `=` totally disconnected (R95) — one fact, three
vocabularies.** Place-2/Stone citation chain now complete (`ℤ₂` profinite `=`
Stone space `=` clopen-algebra dual), so R52's ultrametric-balls result retires
into standard vocabulary. Status: CONTENT (consistency check).

---

## R96 (task #156, 2026-07-30) — the log-unit lattice is ORTHOGONAL to `harith`

**THE CLOUD SITS ON THE BOUNDARY, IT DOES NOT AVOID IT.** `Σλ = log|N(c(ζ))|`, and
on the flip sector `= φ(n)log2 + log|Res(Φ_n,D)|`. Computed exactly: excess
`0.0000` at **every odd `t`** (`n = 8`: `t = 1,3`; `n = 16`: `t = 1,3,5,7`),
because `1_A(ζ)` is a cyclotomic **unit** there. **Prediction: the correct
geometric statement is *on or above, always, touching at the units* — no
`harith` statement should ever be phrased as avoidance of the norm hyperplane.**
Status: EXACT (corrects the brief's item-1 phrasing).

**THE CDPR TRANSFER DIES BY ORTHOGONALITY — the sharpest form of the
pre-registered kill.** `Log(O_K^×)` is a lattice **in the sum-zero subspace**;
`harith`'s quantity **is** `Σλ`. So the lattice's entire span is orthogonal to the
question, and **every CDPR bound is invariant under exactly the translations that
preserve what we need bounded.** **Prediction: no unit-lattice / Babai / dual-basis
result will ever bear on `harith`** — not for weakness but for orthogonality. And
the corollary rule: **before importing a lattice bound, check which subspace it
lives in.** Status: KILLED.

**GENUINELY OUTSIDE R68's FENCE — AND USELESS FOR THE SAME REASON.** CDPR's
`L(1,χ)` input is **unconditional and elementary** (scanner's correction adopted),
so this is a real archimedean-through-a-basis instrument, not a disguised height
estimate. **Different subspace, not different strength.** Triage: `‖b_j^∨‖` is
**SPECTRAL**. `h⁺` conditionality fenced (CDPR *assume* `[Log(O_K^×):Log(C)]` small
`=` `h⁺` small; unproven; **no power-of-2 numerics anywhere in the cluster**).
Status: EXACT.

**THE FLATNESS UNIFICATION IS R81's PUN A SECOND TIME.** `ℝ^r/Λ` is genuinely a
flat torus with `χ = 0`, but R76's `χ(coset)` is a **character sum**, and no map
identifies the two. **R90's linear-algebra-witness standard refuses the bank:
there is no sixth name and the one number gets no home.** **Prediction: every
future "flatness" unification must exhibit a witness of the
`Hess(Q)/(2n) + g/2 = I` kind or be refused.** Status: KILLED.

**Brauer–Siegel: unsourced in the cluster, parked, not banked.** From own
knowledge with attribution **flagged unverified**: `log(hR) ~ log√|d|`, ineffective
via possible Siegel zeros — which if sourced would be a **fourth** R39.5
ineffectivity rhyme. Status: UNSOURCED HYPOTHESIS.

---

## R97 (task #157, 2026-07-30) — the first classical object ALIGNED with the axis

**WHAT CLASSICAL ANALYTIC NUMBER THEORY PINS ON `harith`'s AXIS.** The axis is
`Σλ = log|N(x)|`. Classical theory pins its **ends** and nothing else:
`Σλ ≥ 0` (integrality), `Σλ = 0` iff `x` is a unit (Dirichlet), and
`min_{x≠0∈O_K} Σλ ≤ log M_K` (Minkowski, from `√|Δ|`). **The interior is free —
and `harith` is an interior statement about a prescribed finite family.**
**Prediction: this is the complete classical content of the axis; any future import
either restates one of these three or is orthogonal to the axis entirely (R96).**
Status: EXACT — the cleanest description of the axis yet.

**THE DISCRIMINANT IS ALIGNED WHERE THE REGULATOR IS NOT.** `R` is a covolume
*inside* the sum-zero subspace (orthogonal, R96); `√|Δ|` is a covolume under the
**full** Minkowski embedding and bounds `|N|` itself. **First aligned classical
object.** But it is **vacuous here, with a number**: `log₂M_K = 4 315 717.3`
against R94's flip-cloud floor `524 288` — **looser by `3 791 429.3` bits
(8.23×)** — because Minkowski is an existence statement about the whole lattice
while `harith` is pointwise about a subfamily. **Prediction: alignment without
pointwise resolution is the recurring shape; check both before importing.**
Status: EXACT.

**THE CONSERVATION-VS-DECOMPOSITION PATTERN — third instance.** R94 (Bochner
telescopes to Parseval, 0 bits), R92 (shell energies pin the radial sum; `harith`
needs the lateral distribution), R97 (the residue formula pins `hR`; every question
needs a factor). **An exact identity conserves a TOTAL; every open question is
about the SPLIT; the identity is silent on it.** **Prediction: this explains why
exact identities keep pricing at 0.0000 — and the operational rule is: before
importing an exact identity, ask whether the target is the total or a part.**
Status: CONTENT, now a standing diagnostic.

**THE `h⁺` ASSUMPTION IS DOING AGGREGATE→POINTWISE WORK.** The formula bounds
`hR` = the **covolume** unconditionally; CDPR needs **basis quality**
(`‖b_j^∨‖`). `h⁺` small is exactly that bridge. **Prediction: the aggregate/
pointwise gap is not a feature of our import but of the source machinery itself.**
Status: EXACT (fourth consecutive round; SPECTRAL triage holds throughout).

**Method note, owned.** My Stage-2 rows 2/8 assignment to `f` was an **R81
letter-pun** — matching the symbol, not the object — the exact error class four
rounds were spent adjudicating against. Re-ruled: row 2 → `RigidPair`
(compositional: row 4 consumes it and lands there; `v_2` rejected as the same pun
one level down), row 8 → `crystal` (blocks are the minimum-uncertainty states).
And "`fold` is already in the registry" was **false** — I read values-in-use, not
the registry. **Standing rule: registry ≠ values in use; check the registry.**

---

## R98 (2026-07-30) — inheritance NO, diagnostic YES; the axis's classical content closes

**THE INEFFECTIVITY-INHERITANCE HYPOTHESIS IS DEAD, AND DEAD FROM THE GOOD SIDE.**
Stark (sourced): `f(n_K) = n_K!` general and useless; **`f(n_K) = 1` for GALOIS**.
Our fields are cyclotomic ⟹ abelian ⟹ **Galois** ⟹ the **effective** case. The
classical ineffectivity concentrates on exactly the families we are not in.
**Prediction: no ineffectivity result will ever transmit to this programme through
the field family — the R39.5 resemblance is a rhyme, permanently.** Status: KILLED.

**BUT THE JOINT SURVIVES ONE LEVEL DOWN, AND IT IS THE SPLIT.** Stark's effectivity
is effectivity **for the product**: Siegel's `lim log(h_K R_K)/log√d_K = 1`,
Conjecture 1.1's `lim log(h_K R_K)/g_K = 1`, the residue form's
`lim log ρ_K/g_K = 0` — `h` and `R` appear **only together, in every sourced
statement**. **The literature never performs the split, even where fully effective.**
This upgrades R97's conservation-vs-decomposition diagnostic from a corpus pattern
to a **literature-wide sourced fact**. **Prediction: every exact identity imported
from analytic number theory will pin a total and be silent on the split — that is
the subject's shape, not a gap in the sources.** Status: BANKED.

**THE AXIS'S CLASSICAL CONTENT IS NOW COMPLETE AND CLOSED — a three-rung ladder
degrading along two axes at once.**

```
 rung  statement                              scope       granularity
 (i)   lim log ρ_K/g_K = 0        [BS]        a FAMILY    asymptotic TOTAL
 (ii)  ∏L(1,χ) = c·hR/√|Δ|        [CNF]       one FIELD   exact TOTAL
 (iii) —                                      a SUBFAMILY the SPLIT      ← harith
```

Plus R97's endpoints (floor `0` at the units; Minkowski `log₂M_K = 4 315 717.3`,
**3 791 429.3 bits too loose**). **Prediction: nothing classical reaches rung (iii);
any future import restates rung (i) or (ii), or is orthogonal (R96).** Status: EXACT.

**Lemma 2.4's `L(1,χ)` LOWER bound adds nothing** — R96's orthogonality kill is
about **which subspace**, not which way an inequality points. SPECTRAL; R93's
separation holds a fifth consecutive round. Status: KILLED.

**"`harith` = the crystal's PHASE PROBLEM" — CONTENT-grade and faithful.**
Intensities `=` checks ↔ R74's measured magnitude-blindness (three null channels);
phases `=` lateral Galois data ↔ **R92's exhibited falsifier** (the note's "same
powder, different phases" *is* the `[6,2,2,0]` pair, ratio 49); extinction-rule
converse `=` `harith` ↔ band-vanishing ⟹ block union. **Every leg has a measurement
or a computation behind it**, and the naming predicts correctly: the classical phase
problem needs **extra information**, and R44 proves an archimedean input is
logically required — same slot. **Fenced: a NAMING, not a reduction; phase-retrieval
instruments are a future scan.** Status: BANKED (CONTENT).

---

## R99 (2026-07-30) — the Sayre descent is finiteness in disguise, and the disguise costs more than brute force

**SAYRE REMOVES NO 0/1 POINT.** Every `0/1` point satisfies `c_y² = c_y`, so the
quadrics delete nothing from the integer locus — their whole effect is cutting the
magnitude relaxation's **phase torus** back to the integer points. **It cannot
separate R92's factor-49 pair: both members survive every quadric.**
**Prediction: no constraint satisfied identically by the target set can ever
separate members of it — check this before inventing a route.** Status: EXACT.

**THE COST IS DIMENSION, NOT DEGREE — AND EQUIVARIANCE BUYS ONLY `|G|`.** Boolean
regime ⟹ low Nullstellensatz degree, but `2^n` coefficients. Burnside, exact:
compression `10.67 / 94.57 / 141.97 / 177.57` at `n = 8/16/20/24` against
`|G| = n·φ(n) = 32/128/160/192` — **the compression IS `|G|`, polynomial.** At the
prize the invariant certificate space is `2^{1048537}` against R31.2's brute
enumeration `2^{1048519.5}`: **larger by `2^{17.5}`.** **Prediction: any
"equivariant certificate" route pays Burnside — compression is bounded by `|G|`,
so a polynomial group never beats an exponential space.** Status: THM. **Verdict:
DEAD, not relocated** — a relocation restates at equal cost; this restates higher.

**NO NEW INSTRUMENT.** `c_y² = c_y` **is** integrality — used since R13 and already
exploited in its strongest form by R94 (`|Res(Φ_n,D)| ≥ 1`, which killed the
estimate route on the flip class with zero slack). **Prediction: the coordinatewise
form of a fact costs `2^n` where the global form costs one line — prefer the global
form.** Status: EXACT.

**Two hypotheses verified rather than assumed**, and one identification corrected:
`|G| = 2^{39}`, `p > 2^{255}`, coprime ⟹ **Noether averaging is valid** (the
hypothesis holds; the conclusion is worthless). And the relevant invariant dimension
is **the number of `G`-orbits on subsets**, *not* #137's conjugacy-type count — a
different and much larger quantity. **Barrier check recorded:** a certificate is an
**identity**, not a predicate, so R74/R80 do not forbid it (consistent with the
exact-evaluation branch staying open), and R39.5 is exactly consistent (existence
decidable; the claim was only about **size**). **No barrier was violated and none
was needed — arithmetic alone closed it.** Test 4 (fold-tower `V_k`) recorded as
**unrun with the reason**, not silently skipped.

---

## R100 (task #162, 2026-07-30) — A3 stays open; a critical point on the ε axis

**A3 → STAYS OPEN-AS-PREDICTED (R71-scoped). The Maslov identification is FENCED.**
The map is genuinely exhibitable (Weil cocycle carries Maslov mod 8; our banked
scalar is `√n·ζ₈`, R45.4 — attribution flagged unverified) and the signature
genuinely matches (EBK `μ/4 = 1/2`, a half-integer filling offset). **But R36/R90
already give A3's exact mechanism: `M(l) = 2^l·⌈q/2^{l+1}⌉`, and the "rounds up" IS
that ceiling.** A ceiling in a divisor count is not a Maslov index. **Prediction: a
second explanation never displaces an exact banked one — check for an existing
mechanism before proposing a physical identification.** Status: A3 unchanged
(OPEN); identification recorded as fenced so it is not re-proposed.

**NEW: THERE IS A CRITICAL POINT ON THE ε AXIS.** The #62 curve
(`17.78, 10.79, 4.69, 0.00` at `ε = 0, .05, .10, .20`) **terminates**, it does not
decay: the exponential fit predicts `1.308` at `ε = 0.20` where the measurement is
**exactly `0.00`** and stays zero through `ε = 1.0`, and **a smooth decay cannot
reach exact zero**. So the ε-response is an **order parameter vanishing at a
critical point**, bracket `0.10 < ε_c ≤ 0.20`. **Prediction: a fine sweep of
`ε ∈ [0.10, 0.20]` will locate `ε_c` and show the order parameter hitting zero at
finite ε, not asymptotically.** **FENCE: `β = 1.27` is NOT determined (three points,
three parameters = interpolation) and must not be quoted; `ε_c = 0.154` is a
bracket.** Only the **shape class** is determined — by the fourth point alone.
Status: OPEN, and it is the cheapest new measurement the programme has.

**Three kills and a not-a-result.** Lindemann is a **constant** (quarter-spacing)
criterion, hence scale-free, while R79's threshold grows as `3.16·log₂(1/γ)`
(`6.32 → 25.28` over `γ = 1/4 … 1/256`) — **unbounded; not a Lindemann law**.
Hofstadter dies on combinatorics: our tower is a **chain** (R91: the DVR axiom),
continued-fraction self-similarity is the **Stern–Brocot tree** — and the scan's
in-source Wikipedia error ("distinct primes" for coprime) is noted and **not built
on**. Supersolid is a fair gloss that **predicts nothing** (the sporadic sector is
defined by non-block-reachability, not transport). And the **crystal Runge–Lenz is
not-a-result**: Pauli's template explains an *accidental* degeneracy, but ours is
**forced** — R90 showed the shell/angle split *is* the place-2 polar decomposition,
so there is no coincidence to explain. **Einstein–de Haas deferred with a
pre-registered kill: R78 proved the states do not rotate.**

---

## R101 (task #164, 2026-07-30) — the crystal clusters exactly, and `harith` is still open

**CLUSTER ⟹ UNIQUENESS FAILS HERE.** In the ultrametric there is no "far away",
only "different ball" (R52 nested-or-disjoint; R91/R95 totally disconnected), so
the crystal's cluster statement is an **identity, not a limit** — and it is already
banked: `psum_block_eq_zero` / frustration-freeness gives a full block vanishing
band sum at **every row separately**. **The hypothesis is exactly satisfied while
`harith` remains open.** **Prediction: no clustering-type hypothesis will ever give
vacuum uniqueness here, because ultrametric clustering is free.** Status: KILLED.

**AND THE CONVERSE ROUTE IS CLOSED BY OUR OWN THEOREMS.** Perron–Frobenius needs a
gap and primitivity; R87 proved `Δ = ∞`, `L = 1` (sparse fold matrix, no gap) and
R90 proved the natural operators are **projections** (`2P_σ`, `2n·P_anti`) —
idempotent, not primitive. **Prediction: no sixth equivalent form via clustering;
spectral-gap arguments are unavailable to this object by construction.**
Status: KILLED.

**THE MASS-GAP PARALLEL — same shape, different mechanism.** Shape matches (a gap
holding in every finite approximation, unproven at the object of record). **But
their continuum is a genuine LIMIT (limit-interchange failure) and our prize is a
fixed CLOSED POINT of `Spec(ℤ)` (SPECIALIZATION failure)** — R91's naming is the
distinction. **Banked as a DIAGNOSTIC difficulty class the corpus can recognise on
sight, with both fences: neither prize helps the other instrumentally.**
Status: BANKED (corrected).

**Reflection positivity is SPECTRAL** (Osterwalder–Schrader; own knowledge,
attribution flagged) — a PSD/Gram condition, sixth consecutive round, provably
unable to reach R87's conic statement.

**R85's circularity, third costume.** Degenerate vacuum `=` **mixed**, unique `=`
**pure**; our annealed ensemble *is* the mixed object, so transferring it to the
instance assumes purity — the conclusion. After R93's QEC clothing. **Prediction:
every state-based frame will reproduce this, because our instance has no state.**

**BRST: naming only — no differential exhibited.** R90's witness standard refuses
the bank, as it did R96's flat torus. `#137`'s sampled **constant 2** is consistent
with almost any structure and is **not** evidence for a cohomology. **Re-open only
with a candidate `Q` satisfying `Q² = 0`.** DHR **parked unsourced**, not guessed.

**Method note.** This round produced **no script**: every item discharged against a
banked theorem. **The corpus is now dense enough that a new frame is tested by
consultation rather than by measurement** — and that is worth watching as a
programme-level indicator.

## R102 (task #165, 2026-07-30) — the catalogue becomes a theorem, and the count becomes a ceiling

**THE TYPE-CEILING IS A THEOREM.** At `n = 2^v`, `q = 1` (so `D = 2`), `t = 2`, for
**every** valid prime `p`, the full-wreath type count of syndrome-matching
not-both-full-block pairs is **`≤ 2`**, with only `ALIGNED/ALIGNED` and
`ALIGNED/STRADDLING` possible. **This is the finitization branch's first EXACT
confirmation**: `#137` asked whether the sporadic-type count is polynomial or
exponential in `n`, and at `D = 2` the answer is neither — it is **bounded by an
absolute constant, provably, with no dependence on `n` or `p` at all**.
**Prediction: the ceiling is a `D = 2` alphabet-size fact and will NOT survive to
`D = 4`** — the banked negative control (`11, 1, 138, 82`) already says so, and any
`D ≥ 4` ceiling claim should be treated as refuted on arrival unless it exhibits its
own normal-form lemma. Status: PROVED (27/27 cells consistent).

**THE EXCLUDED THIRD KEY IS `harith`'s EXTREMAL CLASS.** `ALIGNED/ANTI-ALIGNED`
occurs exactly for `B = A + n/2` — R89.3's `σ`-anti-invariant sector, R93's `ker(g)`,
R68's equality case — and it is excluded because `syn(σA) = −syn(A)` while the
`q = 1` band is the single **odd** row `r = 1`, the very rows carrying all of that
sector's mass. **Prediction: at `q ≥ 2` the exclusion weakens rather than
disappears** — `syn` matching on a `σ`-pair kills only the ODD rows, so the anti
sector re-enters the catalogue through the EVEN rows, and a `q = 2` census should
show a third type appearing. **This is a cheap, decisive, pre-registered test of the
whole explanation.** Status: BANKED, with the `q ≥ 2` test registered and UNRUN.

**`#161`'s "constant 2" IS A CEILING PLUS SATURATION — corrected.** 27-cell sweep:
ceiling holds `27/27`, `AL/A1` never appears, but the **value** is `2` at only `12`
(all `n = 32/64`); it is `1` at `(8,17)`, `(16,97)`, `(16,113)`, `(16,257)`,
`(16,337)` and `0` where the sporadic set is empty. **Prediction: every future
"constant `k` across cells" report should be re-read as a ceiling-plus-saturation
until the small-`n` end is swept** — the saturated regime is where measurements are
cheap and is exactly where constancy is uninformative. Status: CORRECTED.

**SHAPE OF A REPRESENTATIVE IS NOT AN INVARIANT — and here it is not even generator-
independent.** The raw six-class table at `n = 32, p = 193` is `ST/ST = 80` under
`g = 8` and `ST/ST = 112` under the builder's `g = 185`, over the **same** 416
unordered sporadic pairs and with the **same** canonical catalogue (`224` / `192`);
the two labellings differ by `8 = 185^17`, i.e. by the unit `1 + n/2` that flips the
offset of every odd point. **Prediction: any statistic computed from `x mod n/2` /
`x div n/2` before canonicalization is generator-noise.** Status: EXACT.

**Method note.** The pre-registered kill-test fired clean but the round's actual
product came from *proving* what the test verified — and one of this round's three
computational models (the block move for the scope fence) was **wrong on first
write** and reported 960 spurious moves before being corrected against R83's text.
**Run the check, then read the definition that the check assumed.**

## R103 (task #166, 2026-07-30) — the Millennium batch: one instrument, one sibling, three cousins

**HODGE IS THE ONLY TRUE SHAPE-SIBLING.** Of the five Millennium problems the corpus
touches (P vs NP, Yang–Mills, Navier–Stokes, Hodge, Riemann — BSD has **zero**
occurrences anywhere in `Domain/`, Poincaré is solved), exactly **one supplies an
instrument** — P vs NP, because its content is a **barrier** (R74/R80) and barriers
constrain. Of the three that supply shape, only **Hodge** has our *type* of
difficulty: Yang–Mills and Navier–Stokes are **limit** problems and fall under R101's
limit-vs-closed-point fence, while Hodge is a **fixed object, weak condition, strong
conclusion, no limit anywhere**. **Prediction: every future analogy to a limit-type
open problem will reproduce R101's fence, and only fixed-object realization problems
will survive it — so the fence is now a cheap membership test, applied before any
analogy is developed.** Status: BANKED (diagnostic, fenced against instrumental use).

**OUR GRIFFITHS TRANSVERSALITY IS THE TRIVIAL DECOMPOSITION GROUP AT A COMPLETELY
SPLIT PRIME.** The Hodge structure matches in all three parts: easy direction
(`psum_block_eq_zero` ↔ cycle class is Hodge); simplest stratum **proven on both sides
by a duality argument** (Lefschetz `(1,1)`'s exponential-sequence connecting map ↔ our
annihilator duality plus `orbit({1..q}) = ℤ/n ∖ d₀(q)ℤ`); generalization **blocked by a
named theorem on both sides**. **Prediction: any future attempt to push the char-0
rigidity proof into char `p` will fail at the same step — Galois sends `P | x_r` to
`σ_u(P) | x_{ur}`, a different prime for each unit — and should be recognised on sight
rather than re-derived.** Status: BANKED.

**AND `harith` IS A WEAK ⟹ REGULAR IMPLICATION WITH A FINITE TEST CLASS.** `ĉ(r) = 0`
for `r ≤ q` is satisfaction "in mean value" against `q` test characters; block-periodic
is the regular class. Leray's asymmetry, finitized. Status: EXACT.

**THE FOLD DOES NOT CARRY A GRIFFITHS TRANSVERSALITY — and it is better that it
doesn't.** The candidate map fails three ways, most decisively because **a theorem
cannot correspond to a definition** (`DepthSector k` *is* the image of the `k`-fold
pullback, so our shift is true by construction). **And granting it would make the
parallel worse: where they have an obstruction we have an instrument.** **Prediction:
this same-shape-opposite-role failure mode will recur, and the diagnostic question to
ask first is "which side of the ledger does the structure sit on there, and here?"**
Status: KILLED (R46/R89's category error, **fifth** appearance).

**OGUS IS THE BEST-SHAPED FINITE-PLACE THEOREM THE PROGRAMME HAS FOUND, AND R44 RULES
OUT ITS WHOLE CLASS.** Our syndrome fibre **is** a set of lifts of one char-`p` datum
and `harith` **is** uniqueness-of-lift; Ogus bounds exactly that, sharply — but
`p`-adically, and R44 proved the finite place extremal. **Prediction: the object worth
looking for is an ARCHIMEDEAN analogue of Ogus's lifting bound — a sharp control on how
two integral lifts of one char-`p` datum differ at the infinite place. That is not what
Ogus proves, and it is the specific missing theorem.** Status: KILLED as a route,
REGISTERED as a target shape.

**THE DIVIDED POWERS ARE INVISIBLE HERE, IDENTICALLY.** `q < d₀(q) ≤ n` and
`p ≡ 1 mod n` give `q < p` at **every** instance the corpus has ever used, so every band
index has `v_p(i!) = 0` and every `1/i!` is a `p`-adic unit (prize: `q = 4096` against
`p ≥ 2^255`). **Prediction: no banked valuation law is hiding a divided-power
correction, and any crystalline construction imported here will find its characteristic
device (the PD structure) FREE — which is the quantitative form of why the
Grothendieck-crystal name is a pun.** Status: EXACT.

**THE ONE SUCCESSFUL FINITE→GLOBAL TRANSFER CARRIES A RANK STATEMENT.** Deligne–Illusie
run the direction R44 forbids us and succeed — by transferring `E₁`-degeneration, which
is **spectral** by R93's triage, the side R93 proved cannot reach the conic wall.
**Prediction: every finite→global success in this literature will be spectral, and the
appearance of a non-spectral one would be the first genuine crack in the wall's
description.** Status: EXACT (R90.X's attribution flag now removed; conclusions
unchanged).

**HOMOMETRY IS INCOMPARABLE WITH FIBRE-EQUIVALENCE, MEASURED BEFORE THE LITERATURE
ARRIVED.** Homometry is **invariant** under translation/reflection while the syndrome is
only **equivariant** — different quotients — exhibited both directions at six cells; and
the crystal has **zero** stage-1 leaks across seven cells though nontrivial homometry
classes genuinely exist. R92's factor-49 pair is **not** homometric (a stage-2→3
impostor, filed one stage up). **Pre-registered and binding: when the homometry note
lands, KILL ON CONTACT unless it supplies a uniqueness theorem whose hypothesis is
checkable on a SYNDROME (few frequencies, phase kept) rather than an AUTOCORRELATION
(all frequencies, phase destroyed) — which the incomparability shows cannot exist.**
Status: MEASURED, note pending.

**TWO CORRECTIONS TO THE MEAN-IFICATION TOWER (hours old).** Leray is **not** stage
`3→4` (he averages within one instance; stage `3→4` averages over instances), and **the
band is not a stage at all** — restriction to `q` phase-*preserving* coordinates is not
a quotient by a group action. **Restriction is not averaging.** **Prediction: "`harith`
= injectivity of the composite" will keep misleading unless the transversality is stated
in front of it.** Status: CORRECTED.

**Method note.** The batch's value was almost entirely in **refusing** transfers whose
shape was genuinely right — Ogus's theorem is `harith`'s *type* and is still ruled out
by R44. **A correspondence being of the correct type is not evidence that it helps; the
place-selection law decides that separately, and it decided against every item here.**

## R103.4 addendum (task #163, 2026-07-30) — the ε-criticality claim, corrected

**R100's TERMINATION READING IS WITHDRAWN, AND ITS DISCRIMINATOR WAS A SINGLE SEED.**
`#62`'s "gap_ratio **exactly** `0.00` at `ε = 0.20`" — the one number carrying the whole
"a smooth decay cannot reach exact zero" argument — was **one seed landing on a zero
inside a dispersed band**. With six seeds per `k` the values stay nonzero through
`k = 9`: `k=6 [0,0,0,0.9377,0,0]`, `k=7 [0.9412,0,0,0.9422,0,0]`, `k=8
[0,0,0.9412,0,0,0]`, `k=9 [0.9408,0]`, and only from `k = 10` (`ε = 0.312`) is every seed
exactly zero. Corrected shape class: a **finite-width crossover** (exponential over
`k = 0..3`, decay ratio `0.605`/step, plus **one anomalous ~2.6× accelerated step** at
`k = 3→4`), `ε_c ≈ 0.09–0.13`. **Prediction (method, and it generalises): a
discriminator resting on ONE measurement is *less* robust than a three-parameter fit,
not more — "determined by a single point" is fragility read as strength, and every
future shape-class call must be re-run with seed replication before it is banked.**
Status: CORRECTED.

**AND ε IS NOT THE CONTROL VARIABLE — `k = ⌊εn⌋` IS.** At `n = 32` a `0.005`-spaced `ε`
grid inside one `k`-band returns **byte-identical** results. **Prediction: every law in
this family stated in `ε` at fixed `n` is a `k`-threshold wearing a continuous costume,
and restating in `k` will be necessary before any `n`-scaling comparison means
anything.** Status: EXACT.

**THE CRYSTAL HAS TWO TRANSITION TYPES, AND THE TYPE MATCHES THE PLACE.** The
**ultrametric/shell** axis transitions with **exactly zero width** — a *theorem*, via
R90's `Hess(Q) = 2n·P_anti` being a **projection** — while the **lateral/ε** axis
transitions as a **broad band** (~6–8 `k`-steps, ~25% of the range,
configuration-dependent). **This is R101's identity-versus-limit distinction turned into
a measurable width: an identity has no width, a limit does.** And it **reverses R100's
emphasis** — a band on a deformation axis is what classical transitions look like (pipe
flow: laminar `< Re 2300`, turbulent `> 2900`, a `600`-wide band), so **the ε transition
is the ordinary one and the zero-width shell transition is the remarkable one.**
**Prediction: any further crystal observable deformed along a place-2/radial coordinate
will show zero transition width, and any deformed along a set-varying/lateral coordinate
will show a finite band — width is now a *place* diagnostic.** Status: BANKED (with the
axis identification fenced as a structural reading on the ε side).

**BIMODALITY IS NOT YET EARNED — the observable is quantised.** What *is* established:
at fixed `k` the outcome depends on **which** points are swapped, so **`k` is not a
sufficient statistic** and no law in `ε` alone is complete inside the band. What is not:
near the floor the realised levels are `0`, `0.9377–0.9422`, `1.8845`, `2.8115–2.8244`,
`3.7506–3.7682`, `6.5632–6.5918` — i.e. `≈ 0.94·m` for `m = 0,1,2,3,4,7` — so with six
seeds and ~five achievable levels, apparent clustering is what an unstructured **discrete**
observable produces. **Registered decisive follow-up: ~200 seeds at `k = 3,4,5`,
histogramming the INTEGER numerator `m` rather than the ratio. A depleted middle at an
achievable level (mass at `m=0` and `m=4`, hole at `m=2`) = genuine two-branch structure
and the crystal's analogue of transition-regime intermittency; a unimodal quantised
histogram = mere discreteness and the reading closes.** Status: OPEN, parked, test
registered.

**UNIVERSALITY REMAINS UNANSWERED AND IS NOT IMPLIED.** `n = 16` collapses at `k = 1`,
but that cell holds `t = 8` fixed so `t/n = 0.5` against `n = 32`'s `0.25` — one swapped
point touches `50%` of all `t`-subsets versus `25%`. **Confounded, not a result.** The
matched instance (`n = 64, q = 3, t = 16, D = 4, B = 16`) is specified and **unrun**.
**Prediction: if the band sits at the same `k/n` there, the transition is universal in
the deformation fraction; at a different `k/n` it is not — and only the matched cell can
say.** Status: OPEN.

## R104 (2026-07-30) — the spin map is real, the confinement inverts, and gauge is vocabulary

**THE SPIN-STRUCTURE MAP LANDS — ONE LEVEL DOWN, AND IT IS THE FOLD.** The synthesis
names `ℤ/2n → ℤ/n`, which collapses `σ`-parity (every pullback of a `ℤ/n`-character has
even `ℤ/2n`-frequency). The right cover is `π : ℤ/n → ℤ/(n/2)`, deck `σ = T^{n/2}`,
fibres `{x, x+n/2}` = the `μ₂`-**blocks** — **`π` is the fold** — and `foldE`/`foldO` are
already machine-checked as its two isotypic projections. **Prediction: any future
"double cover" proposal here should be tested by asking what the total space is; our
configurations live on `ℤ/n`, so `ℤ/n` is the cover and anything above it covers nothing
we have.** Status: EXACT.

**BUT `harith` LIVES IN NEITHER PURE SECTOR — the confinement claim inverts.**
Pure-even is **always empty** (one line: `σc = c` forces `A`, `B` to be block unions).
Pure-odd is empty at `t = 2` — that emptiness *is* R102's excluded type — but
**populated and vanishingly thin** at `t = 4`: `8/4456`, `64/1901312`, `144/3787376` =
`0.180%`, `0.0034%`, `0.0038%`. **Over 99.99% of sporadic pairs are mixed.**
**Prediction: no sector-confinement statement about `harith` will survive a census; the
sectors bound the problem and do not contain it.** Status: KILLED.

**AND THE ERROR HAS A NAME — the transferable one.** R89/R93's odd sector is the
**equality case of R68's archimedean estimate**. **THE EQUALITY CASE OF A BOUND IS NOT
THE LOCUS OF THE PROBLEM.** Same family as R100's "determined by the fourth point
alone": an extremal witness read as a structural fact. **Prediction: this substitution
will recur, and the check is one question — is this where the objects are, or where the
bound is tight?** Status: EXACT.

**#167 FIRED R102's PRE-REGISTERED TEST, AS PREDICTED.** R102 registered that at `q ≥ 2`
the `σ`-exclusion weakens because syndrome matching on a `σ`-pair kills only the **odd**
rows. `#167`: the exclusion **breaks** at `q = 2` (types `4 / 331 / 155` against `q = 1`'s
exact `2`; the `t = 2` design degenerate at `q = 2`). **Mechanism confirmed — and it
confirms that the sector's emptiness is a cell-specific arithmetic fact, not a
confinement.** Status: CONFIRMED.

**THE FREQUENCY FORM IS TRUE AND SAYS SOMETHING SHARPER THAN PROPOSED.** Relative to the
base `ℤ/(n/2)`, odd `m = 2j+1` has base frequency `m/2 = j + ½`: **the odd spin
structure's characters are exactly the half-integer (anti-periodic/NS) modes.** But
`harith` does *not* live there. What does: **the band's odd rows ARE the half-integer
modes, and R15.3's forced `p`-divisibility comes precisely from them** (`p^{q/2} | N(x₁)`).
**THE CONSTRAINT SITS AT THE HALF-INTEGER MODES WHILE THE OBJECTS DO NOT.** **Prediction:
this constraint-versus-object separation is the general shape — every "the problem lives
at X" claim here should be re-tested as "the constraint is imposed at X".** Status:
EXACT.

**THE `½` INVENTORY IS COMPLETE AND THE TWO SURVIVORS DO NOT UNIFY.** Four halves, two
covers: exponent `q/2` (a **count**, R89 — but of exactly the modes the domain cover
indexes, so "count" and "cover" are **compatible**, not exclusive); rate `ρ = ½` (a
**menu choice**, R76 — dead, attached to nothing); `ζ₈`/Maslov (a **phase**, on the
metaplectic cover of the **symmetry group** — survives, fenced by R100); the
anti-periodic shift (an **index offset**, on the **domain** cover — survives, new).
**A phase is not an index offset**, exactly as R100 ruled a ceiling is not a Maslov
index; **the same conflation exists in physics** (zero-point `½` vs the fermionic
Matsubara shift) and we decline it. **Prediction: no further unification of these two;
any proposal must first exhibit a map between a cover of the group and a cover of the
space.** Status: EXACT.

**GAUGE IS VOCABULARY, AND THE SIMPLEST REASON IS DECISIVE: THE PHASE TORUS DOES NOT
ACT.** A gauge symmetry must act on the configuration space; our `c` are integral, and a
generic phase rotation destroys integrality, so the torus has **no orbit inside the
space** — R103's tiny homometry classes (`1, 2, 10, 31, 3, 4`) confirm it where a
positive-dimensional orbit would be a continuum. The block factor is **measured** not to
be a symmetry off the crystal (`400/400` vs `23/400`), and the lifting reading **assumes
its conclusion** (fibre `=` orbit *is* `FibreTransitive` *is* `harith`) — **R85's
circularity, fourth costume.** **Prediction: every frame proposed for `harith` will
either fail the configuration-space test or reduce to R85; the circularity check stays
the first duty.** Status: KILLED.

**THE FOUR DERIVED LAWS TOUCH AT TWO POINTS, NOT FOUR.** KEEP conservation (= R92's
sum-vs-product with the factor-49 falsifier) and time/terminal point (= the ultrametric
sink, mode 12 at shell 12). DROP entropy/phase — R103 proved `harith` does not factor
through mean-tower stage 1. COLLAPSE causality into time — "exact except inside the last
ball" conflates **three** distinct ultrametric structures (the `μ_{2^k}` coset chain; the
shell/`v₂` valuation; and the **overlap** ultrametric on configuration *pairs*, which R90
gave a nonzero closed-form **excess** for and which is therefore *not* exactly
ultrametric), and it is the third the claim requires. **Prediction: "ultrametric" will
keep merging three different structures in this corpus; name which one before composing.**
Status: BANKED (2 of 4).

**Least action is the SIXTH name, not a mechanism** — `psum_block_eq_zero` under closed-
shell nobility = Meissner expulsion = syndrome inertness = frustration-freeness = cluster
property = least action. Recorded as a **lens** on `FRUSTRATION.FREE.IS.A.FOURTH.NAME`,
not re-minted. The new content is the *direction*: **by A0 the extremal principle is the
definition of existence, not an outcome of a dynamics.**

**Provenance rulings (curator sweep 3).** `MILE.GAS.INDEX`: **EMP clears** — not because
the concern was answered but because the identity edge to `SPORADIC.COLLAPSE.IS.CAPACITY`
demotes it to a **lens**, and a lens does no independent load-bearing work; the threshold
half stays unquotable (it rests on the refuted uniform-syndrome null). `NEG.G3.RESIDUAL`:
**EMP clears** by the same test — a `0/800` closure confined to the degenerate `w = 2`
corner cannot be load-bearing (R71's lesson); **parked**, re-open only off the corner.
Three open rows **linked** (`KKH.C7.CEILING.TARGET` → its discharged odd family;
`BACKUP.STATISTICAL.PRIME.TRANSFER` → the char-0 rigidity that makes it well-posed;
`BACKUP.TENSOR.EIGENCONFIG` → the fold filtration its hook (i) names), one **linked as a
second reading of one wall** (`DEEP.BIRTHDAY.PREFACTOR` → the largeness/usefulness
separation: birthday gives the scale, natural proofs the mechanism).

## R105 (task #168, 2026-07-30) — no doubler, no symbol, and a scope settled

**THE DOUBLER DIES ON A CHARACTER COMPUTATION.** The framing's first equation is right —
`π` = the antipode = mode `n/2`, and the naive lattice Dirac operator's symbol really
does vanish exactly on `{0, n/2}` (verified at `n = 16/32/64/1024`). Its second is wrong:
σ-parity is the parity of the **frequency**, so the σ-anti sector is **all odd `m`** — half
the zone — while the zone-edge mode is `m = n/2 = 2^{v−1}`, **even** for every `v ≥ 2`
(checked through the prize `n = 2^20`). **The putative doubler is σ-EVEN — in the sector
R104 proved holds no sporadic pair.** **Prediction: "the antipode" will keep being used
for two different objects here — the half-shift `σ` (a half-zone grading) and the
zone-edge frequency `n/2` (one mode); name which before composing.** Status: KILLED.

**AND A PROJECTION IS NOT A DISPERSION RELATION.** The fold's operators are `2P_σ` and
`2n·P_anti` — projections — so their symbols are indicator functions vanishing on `16` of
`32` modes, against the naive Dirac operator's exactly `2`. **Prediction: no
mode-counting, doubling, or band-structure import will attach to this object, because
none of its natural operators has isolated symbol zeros** — this is R90's no-window
statement and R103.4's zero width, third appearance. Status: KILLED.

**NIELSEN–NINOMIYA IS INAPPLICABLE, NOT REFUTED.** Sourced hypothesis: *even* dimensional,
*bilinear fermionic* theory. We are `d = 1` with no fermionic field and no Weyl
decomposition, and our `ζ₈` anomaly is a cocycle on the **symmetry group** (R104), not a
chiral anomaly of a lattice theory. We *do* have a grading — `γ = 2P_σ − I` acts by
`(−1)^m`, so **γ is the half-shift σ**, and `M_{χ₁}` anticommutes with it — but `M_{χ₁}`
is **diagonal in position**, a mass term, not a difference operator. **A grading with no
Dirac operator.** **Prediction: every fermion-structure import will fail at "exhibit the
Dirac operator", and that is the question to ask first.** Status: N/A.

**"THE ANOMALY FORCES THE ODD SECTOR TO EXIST" — REFUSED, by R104's own argument, second
application.** The odd sector exists because `ℤ/n` has a subgroup of index 2,
unconditionally and for free. **A forcing argument whose conclusion is available without
any hypothesis explains nothing.** Status: REFUSED.

**THE SHARPEST IMPORT, BANKED AS SHAPE ONLY.** *"The chiral anomaly cannot be simulated
with chirally invariant theories as it trivially vanishes"* — **exact symmetry buys
triviality, not power**, which is a second face of the banked R73 (*"the band is a rule
for the trivial group and for nothing else"*). **Prediction: this shape will recur
wherever perfect equivariance is proposed as an asset; it is a cost.** Status: BANKED
(shape), REFUSED (instrument).

**THE ε-BIAS IS NOT WILSON — AND THE RESIDUE EXPLAINS A MEASUREMENT.** Wilson deforms the
**operator**; the ε-bias deforms the **lattice**; there is no doubler to kill; and the
control variable is the integer `k = ⌊εn⌋`, not a continuous `r`. But the right neighbour
is **staggered**, which *"violates translational invariance"* — and translational
invariance is exactly what gives an operator a **symbol**. **So under ε-bias there is no
symbol, and the transition cannot be spectral — which is *why* R103.4 measured
configuration-dependence (`k` is not a sufficient statistic) rather than a `k`-determined
threshold.** **Prediction: any attempt to write the ε-transition as a mode-counting or
band-structure phenomenon will fail on the missing symbol; and R103.4's two transition
types differ not merely in width but in whether a spectral description exists at all.**
Status: KILLED (transfer), EXACT (residue).

**THE `w₂` OBSTRUCTION'S SCOPE, SETTLED ONCE AND FOR ALL: THE SYMMETRY GROUP.** The Weil
representation is a representation of the **metaplectic** group — a cover of `Sp` — while a
spin structure on our **domain** costs nothing (R104: it is just a choice of double cover
of `ℤ/n`, of which there are two, both free). **Therefore any formulation that evades
domain spin structures — Dirac–Kähler included — is irrelevant to the obstruction we
have; it relaxes a requirement we never had.** *(Sourcing: D–K `=` staggered is exact and
sourced; the D–K spin-structure-free claim is **explicitly not on the page** and is used
nowhere.)* Status: SCOPE FIXED.

**Conformal boundary: refused on content.** A conformal class needs **angles**; R91/R95
(totally disconnected), R87 (`Δ = ∞`, `L = 1`) and R89/R46 (no parameter space) leave
none. Source is course notes, flagged lower-authority by the scanner.

**TRIAGE: SPECTRAL, EIGHTH CONSECUTIVE ROUND.** Symbol zero sets, mode counting and the
index-theorem content behind N-N are all rank statements, provably unable to reach R87's
entrywise conic statement. **The batch could not have reached the wall even had every
identification landed** — which is worth stating as the round's cheapest lesson: run the
triage before the identification, not after.

## R106 (task #169, 2026-07-30) — the orbits are the shells, and a builder task correctly not registered

**THE TRIAGE WAS RUN FIRST, AND IT PAID.** Per the guidance adopted after R105, the
SPECTRAL/CONIC triage ran before any identification: the orbit method computes
**dimensions**, Mackey counts **orbits and stabilizer irreps**, Stone–von Neumann is a
**uniqueness** statement, purity is a **sum of squared eigenvalues** — all rank data,
all provably unable to reach R87's entrywise conic statement (**ninth** consecutive
round). **It predicted item 4's outcome before the computation.** **Prediction: the
triage will keep predicting outcomes, and running it first is the cheapest step
available — a seed round that skips it pays in builder tasks.** Status: ADOPTED, now
with a track record.

**THE `H`-ORBITS ON `N̂` ARE THE SHELLS.** `AGL(1, ℤ/n) = ℤ/n ⋊ (ℤ/n)^×` is exactly the
little-group setting; the units act on `N̂` by **multiplication**, so at `n = 2^v` the
orbits are the **2-adic valuation levels**, `|Stab| = 2^{v₂(m)}`, and `dim = |O|`. The
dimension formula — **unsourced** after two pages, per the scan — is **derived** from
orbit-stabilizer plus induction and **verified** by `Σ dim² = n·φ(n)` at `v = 3,4,5,6`
and at the prize `v = 20` (`1 572 863` irreps, `549 755 813 888`). Status: THM.

**AND THE TRIPLE INVARIANT IS ORBIT-STABILIZER BOOKKEEPING.** `shell` = the **orbit
label**, `Galois-orbit` = the **orbit**, `collision-degeneracy` = the **isotropy order**
(`2^l`, matching the banked `card_dyadic_fibre`). One decomposition read three times.
**Prediction: no further "coincidence" will be found among these three, because they are
the two factors of `|O|·|Stab| = |H|` plus the label.** Status: EXACT.

**R100's RUNGE–LENZ QUESTION, ANSWERED IN R100's OWN DIRECTION.** There *is* a symmetry
explaining the degeneracy — `H = (ℤ/n)^×`, the **semidirect factor** — but it is
**manifest**, where Runge–Lenz is prized precisely because `SO(4)` is invisible in the
Kepler Hamiltonian. **The hidden symmetry is not hidden, so nothing can be discovered.**
Status: ANSWERED (R100 unchanged, reason improved).

**THE PURITY OBSERVABLE IS KILLED BEFORE REGISTRATION — by two vectors.** `tr(ρ²) = 1`
identically on the pure state; the non-trivial version uses the fold tower's own tensor
factorization; and on R92's factor-49 pair it returns **`13/18` for both members** at
every `k`. All six proper bipartitions: `4/6` identical as matrices, **`6/6` isospectral**
(charpoly `[1, −6, 5]`). **Every reduced-density-matrix spectral invariant — purity, von
Neumann, every Rényi, the whole entanglement spectrum — is identical on the pair while
`|N|` differs by `49`.** **THE BUILDER TASK IS NOT REGISTERED.** **Prediction: any
entanglement-type observable proposed here must first be tested on the factor-49 pair,
and any that is a function of the reduced *spectrum* will fail.** Status: KILLED.

**AND THAT IS THE TRIAGE'S FIRST EXHIBITED WITNESS.** Nine rounds have applied R93's
separation abstractly. Here it is measured: **identical entanglement spectrum at every
bipartition, conic quantity differing by 49**, on the pair the corpus already trusts for
exactly this purpose. **Prediction: this pair is now the standard first test for any
proposed discriminator — cheaper than a census and decisive.** Status: EXACT.

**What `P_k` *does* see, derived:** `P_k = tr(K²)/‖c‖⁴` with `K` the **coset-slice Gram**;
at `k = 1` both `K₀₀+K₁₁` and `K₀₁` are radial, so its only non-radial content is the
**half-weight imbalance** — R102's offset / R104's σ coordinate, which R104 already proved
does not locate `harith`. *(Honest scope: this is not a proof that `P_k` is radial-only in
general.)*

**Powder = decoherence: exhibitable map, no content.** `ρ_c` is pure and mean-tower stage
`1→2` really is "keep the diagonal in the frequency basis". It fails three ways: the
**pointer basis is stipulated** (einselection **unsourced**, per the scan); R104 says the
destroyed phases are **determined observable data**, not unobservable relative phases; and
R103 proved the resulting quotient is the **wrong one**. Fourth costume of an
already-fenced stage. Status: KILLED.

**Mandatory disambiguation, now that both words are in play:** **our "band" is a set of
frequencies** (the low rows `r ≤ q`, a truncation); **a solid-state band is an energy
branch**. R105 already established our operators have no dispersion relation, so there is
no branch to plot. **Prediction: these two will drift together if not separated in
writing.**

**The classification's limit, banked with it:** the orbit method classifies **the group,
not the fibres** — R20 proved the naive Schur form false (`2^124.149` orbit size vs
`2^119.690` irrep dimension) and `ANTISYMMETRY.NO.SPLIT` measured **no** `S_B`-representation
off the crystal. Correct, exhibited, and **off the critical path** — as the triage said
before it was computed.

## R107 (the elasticity round, 2026-07-30) — same curve, no mechanism; and one number twice

**THE TRIAGE ALLOCATED, NOT JUST EXCLUDED — a refinement of the rule.** Sorting six items
before analysis: Korn is **coercivity**, the action functional is a **quadratic form**,
Born is a **modulus**, the lateral Poincaré constant is a **spectral gap**, nucleation is
an **energy barrier** — all SPECTRAL, **tenth** consecutive round, all closed by R93 in
advance. **The yield point was the only non-spectral item**, so the triage said where to
spend the round. Every other item produced exactly the bookkeeping it predicted.
**Prediction: the triage's value is now allocation as much as exclusion — read it as a
budget, not just a filter.** Status: ADOPTED, refined.

**THE YIELD-POINT MATCH IS PHENOMENOLOGY-ONLY, AND THE ABSENCE IS PROVED.** Elastic-vs-
plastic is **defined** by reversibility (sourced both ways). But **every census observable
is a function of the final domain alone** — nothing stores a history — so any two loading
paths ending at the same domain give the same value. **Path-independent ⟹ no hysteresis
⟹ no plastic branch ⟹ no yield point in the defined sense.** *Plasticity needs a state
variable with memory; our crystal is a function of the control parameter with none.*
**Prediction: every thermodynamic/mechanical import that presupposes history (work
hardening, fatigue, creep, nucleation kinetics) will fail at the same step — ask "what is
the state variable?" first.** Status: KILLED (shape banked, mechanism refused).

**BUT THE MATCH SCORES 2/2 ON PHENOMENOLOGY AND FIXES A REPORTING ERROR.** The classical
yield point is *"**arbitrarily defined** … 0.1% or 0.2% plastic strain"* and *"extremely
sensitive to the materials processing"* — matching R103.4's band and its
configuration-dependence, and composing with R105's independent finding that **the ε-axis
has no symbol**. And R103.4 already gave `ε_c` **two ways, two numbers** (half-decay
`0.11`, bifurcation-onset `0.094`) — exactly the offset-yield structure. **REPORTING RULE
ADOPTED: `ε_c` is convention-defined; quote the convention with the number, never a bare
`ε_c`.** **Prediction: the search for an intrinsic `ε_c` is retired — the classical
archetype of this curve has no intrinsic point either, so R100's order-parameter reading
was looking for something that does not exist even in the reference phenomenon.**
Status: CORRECTED.

**THE QUANTUM OF ACTION IS EXACTLY `n/2`, AND ITS ORIGIN IS INTEGRALITY.**
`Q(c) = (n/2)·Σ_{x<n/2}(c(x) − c(x+n/2))²`, so for integer `c` the sum is a non-negative
integer: **`Q` is quantized in units of `n/2`, minimum nonzero `= n/2`.** Verified three
ways (750/750 formula agreement at `n = 4..64`; all values multiples; minimum attained).
**Unlike `ℏ` this is not a physical constant but a consequence of the configuration space
being a lattice** — composing with R99. **Prediction: any "quantum" found in this corpus
will trace to integrality, not to a quantization postulate.** Status: THM.

**AND THE SAME NUMBER IS THE SURFACE TENSION — the round's one unification.** That identity
makes `Q` an **Ising domain-wall energy** counting broken antipodal bonds, so the tension
is **`n/2` per bond**. **This refutes the zero-tension nucleation candidate by exhibiting
the quantity it needed absent**: the tension is nonzero at every `n`, grows linearly, and
**the tuning does not enter the formula at all**. Curvature refused (`χ = 0` is R76's
group-geometry flatness, not an interface curvature — third `χ`-pun after R81/R96); the
`L = 1` fallback naming declined (a Birkhoff coefficient is not mechanical equilibrium).
**Nucleation is recorded here as an UNPRICED HYPOTHESIS: no barrier calculation, no
droplet size, no rate — it has neither a pressure nor a curvature, and until both are
exhibited it prices nothing.** Status: KILLED (candidate), UNPRICED (hypothesis).

**THE GRADIENT DICTIONARY IS ONE LENS, NOT THREE.** "Zero gradient norm ⟺ homogeneous"
**is** "`Q = 0` ⟺ σ-invariant", so gradient-rigidity and least action are **Legendre-dual
phrasings** and the surface gradient is the **intrinsic form** of the same thing — the
**sixth** name for `psum_block_eq_zero`, said differently. **THE FAMILY COUNT DOES NOT GO
UP.** *(Fenced to `D = 2`: for `D > 2`, `σ`-invariance is strictly weaker than
block-periodicity.)* **Prediction: further "new" characterizations of the crystal will
keep landing in this family; the test is whether the characterization has a witness the
others lack.** Status: LENS (one).

**THE LATERAL POINCARÉ CONSTANT DEGENERATES.** `λ_min = 4sin²(π/2^{v−2})`, so
`C_lat = Θ(n²)` — `1.741×10⁹ = 2^30.697` at the prize, matching `n²/(64π²)` to six
figures. **The lateral Poincaré inequality is vacuous at scale**, and SPECTRAL besides.
Pre-registered expectation confirmed with a number. Status: EXACT.

**Korn**: the shape is genuine ("kernel = symmetry plus a quantitative bound off it" *is*
`harith`'s shape, and R103's Hodge descent shape) but the **proof is coercivity** —
SPECTRAL, closed by R93 — and R87's `Δ = ∞`, `L = 1` leaves no gap to be coercive with.
The formal kernel statement is **unsourced**; nothing is cited for it.

**Wave-function items all banked**, and the phase item is **stronger here**: in QM the
global phase is a genuine gauge freedom, while here **even the global phase is
unavailable** because integrality forbids it (R104).

## R108 (audit of THE ASSEMBLED MODEL, 2026-07-30) — a sound dictionary with a 2-of-6 centre

**THE CENTRE'S IDENTIFICATION CHAIN VERIFIES AT TWO LINKS OF SIX.** Banked: `harith = fibre
transitivity` and `harith = vacuum uniqueness` (machine-checked). Weakened to *related*:
purity, no-hair. **Removed**: no-puncture. **Ambiguous**: "the gap". **Prediction: capstone
assemblies will keep over-identifying, because the dictionary form invites equality signs
where the ledger has fenced relations — audit the `=` signs first, they are where the
errors are.** Status: SPLIT VERDICT.

**THE HEADLINE ERROR IS THE ONE THE CORPUS LEARNED TO NAME LAST ROUND.** `harith = no
puncture` identifies `harith` with `ker(g)` — R93's **extremal class** — which R104 proved
is not where `harith` lives (`>99.99%` of sporadic pairs are mixed). **The equality case of
a bound is not the locus of the problem**, violated by a capstone written *after* the round
that proved it. **Prediction: a lesson proved in round N will be violated in round N+1
unless it is written into the artifact being assembled, not just into the round entry.**
Status: REF.

**TWO PROCEDURAL RULES, and both failure modes are invisible to a reader who trusts tags.**
*(1) A CITATION IS NOT AN AUDIT* — the causality cell reads "[R104-corrected scope]" while
reproducing exactly the phrase R104 removed (it conflates three ultrametrics and needs the
one R90 gave a **nonzero excess** for). *(2) A TAG INHERITED FROM PROSE IS NOT BANKED* —
`no-hair = harith` has **no ledger row at all**; the phrase came from a DEEP brainstorm and
R13–R26 prose, and neither cited round establishes it. **Prediction: these two are the
dominant failure modes for any assembled artifact, and both are cheap to test — grep the
ledger for the row, and re-read the cited round for what it actually concluded.**
Status: EXACT.

**THE MODEL OMITS THE ATTACK SURFACE.** No layer carries R79's threshold, R85's
condensation, R86's `I(0) > 0`, the ensemble-instance gap, or `#139` — the frontier — and
the barriers have no home because L0–L9 are *object* layers. **Prediction: any "complete
model" assembled from the physics dictionary will omit the counting wall, because the wall
is not a property of the object but of the methods available to it.** Status: GAP.

**THE CENTRE'S FORMAL STATUS, BANKED: an incompleteness PHENOMENON with no incompleteness
THEOREM.** All four legs verify. *(a)* Stronger than proposed — `harith` is decidable, both
it and its negation are `Σ₁`, so the true one is provable in **Robinson arithmetic `Q`**;
and R80 adds that **no first-order `T ⊇ Q` fails to prove it**, so independence is *vacuous*.
*(b)* Already banked (R39.5 item iii: Gödel-2 applies to the **soundness** sentence, not the
prize); R108 adds the sharpening *provability by methods of a class*, with R74 supplying the
class and the measured windows (`8.5780` / `14.0780` bits). *(c)* The ubiquity echo was
**weakened by this round's own audit and then repaired**: Gödel's ubiquity is one *analogous*
sentence per theory, not one shared sentence — so "each layer names its own open statement,
two provably identical" is the **faithful** analogue. The escape clause is quantified: **a
longer computation, not a stronger axiom.** *(d)* Bounded arithmetic / proof complexity as a
**pointer only**, attribution flagged, no system named. **Prediction: the open version of
`harith` lives in proof complexity, and any future "independence" framing should be
redirected there on sight.** Status: DERIV (lens, not theorem).

**METHOD DATUM — R101's PREDICTION CONFIRMED, SECOND INSTANCE.** R101 predicted the corpus
is now dense enough that a new frame is tested **by consultation rather than by
measurement**. R108 required **no script**: all six corrections and all four legs discharged
against the ledger and ROUTES. **Prediction: audit rounds should budget zero compute and
full ledger access; if an audit needs a script, the claim being audited was never properly
banked.** Status: CONFIRMED (2/2).

## R109 (task #170, the completeness triad, 2026-07-30) — the domain is complete; harith is a probe

**THE DOMAIN IS COMPLETE THREE WAYS, AND harith IS NOT A COMPLETENESS QUESTION ABOUT IT.**
*Rank-complete*: the fold filtration closes at **finite height `v = log₂n`** [MC] — where
set theory's hierarchy closes only via a **stronger axiom** (an inaccessible, Gödel-2).
*Logically complete*: `harith` decidable in **Robinson `Q`**, independence vacuous (R108).
*Yoneda-complete*: full evaluation is **fully faithful** — always reconstructs (place 2
evaluates exactly, R44). **harith is the faithfulness of ONE small probe (the band, `q` of
`n`) at ONE instance**, the full probe being always faithful; **the wall is the resource
cost of the full probe** (`~2^1048519.5` lines) — a fact about observers, never the domain.
**Prediction: this replaces every "is our domain incomplete?" worry — the answer is no on
all three axes, and any future incompleteness framing should be redirected to "which probe,
at which instance, within which budget."** Status: BANKED, replacing the loose framing.

**THE RANK CONTRAST IS AN ANTI-ANALOGY WITH THE PUN CAUGHT.** "rank / height-graded" is the
honest shared word (von Neumann rank vs `v₂(r)`, both heights); **"tower" is not** — set
theory builds by **powerset**, we build by the **fold**. **Prediction: "tower" will keep
inviting the pun; the shared structure is *graded-by-a-height*, and the contrast that
matters is *completeness costs a stronger axiom for V, nothing beyond Q for us*.**
Status: EXACT.

**THE YONEDA AND SEPARATOR LEGS ARE LENSES.** Full-faithfulness is **trivial by finiteness**
(Fourier inversion); the presheaf content is the banked Bragg-naturality (#158), not a
Yoneda gloss. Separator-faithfulness (`Hom(G,−)` faithful, the *weaker* condition) is
`harith` restated — **the third equivalent formulation of `harith` proper** (with fibre
transitivity and vacuum uniqueness), **not the seventh name of `psum_block_eq_zero`**. Two
families; do not sum them. **Prediction: the value of the categorical dress is the word
"faithful-enough" — harith as a *quantitative* Yoneda question — and any claim that it adds
mechanism should be checked against "is the full-faithfulness anything but finiteness?"**
Status: LENS.

**METHOD DATUM — R101's PREDICTION CONFIRMED, THIRD INSTANCE (3/3).** No script; every leg
by consultation. **Prediction: framing/audit rounds are now reliably script-free; the
prediction is strong enough to plan around — budget zero compute for a consultation round
and treat a needed script as a signal that something is not yet banked.** Status: CONFIRMED.

## R110 (task #171, the h-principle round, 2026-07-30) — a real relaxation, a frame that still fails

**THE FRAME FAILS AT BOTH ENDS, AND THE HYPOTHESIS-END FAILURE IS A DIFFERENCE OF LOGICAL
TYPE.** The relaxation object is real and banked — R99's **phase torus**, magnitudes fixed
and "the arguments free" — so the *shape* of a formal solution is genuinely present. But the
constraint restored is **integrality**, a **pointwise** condition, where **holonomy is a
global integrability condition** — and an h-principle asks precisely whether a *global*
obstruction vanishes. **We have no global obstruction to ask about.** **Prediction: any
future "our relaxation = their formal solutions" import should be tested by asking what
TYPE the restored constraint is — pointwise constraints cannot host an h-principle.**
Status: KILLED.

**AND THE CONCLUSION IS VACUOUS INDEPENDENTLY.** An h-principle reduces geometry to
**homotopy**; `HOMOTOPY.FORGETS.CARDINALITY` banks that every homotopy invariant here is
trivial. **"The h-principle fails here" would be uninformative — it fails for want of a
target, not for rigidity.** **Prediction: every topological-reduction frame will die on this
same fact; check the target before checking the map.** Status: KILLED.

**THE PREDICTED INVARIANT IS THE MISSING CONTENT.** The frame predicts something separating
formal from genuine. The triple invariant labels shells; R15.3's divisibility is what every
band-killer *has*; R94's `|Res| ≥ 1` is **trivially true and detects nothing**; the detecting
quantity is `|N| < p^{q/2}`, **which is `harith`**. **Prediction: frames that "predict an
invariant" should be scored by whether they supply one — this one renames the problem.**
Status: RESTATEMENT, not tool.

**NO TRANSPORTED CONVEX-INTEGRATION BUILDER — and this is the bankable negative.** A working
one would have *constructed* sporadic pairs and bounded `harith`. Ampleness fails twice:
**no convex structure** (R99 measured that convexifying "removes no 0/1 point", so the hull
leaves the space and returns nothing) and **finitely many scales** (the fold filtration
closes at height `v = log₂n`, so the oscillation has nowhere finer to run). **Prediction: no
construction-by-refinement method will ever transport here — the scale ladder is finite by
theorem, and that is a permanent structural veto, not a technical gap.** Status: BANKED
(negative).

**`q`-AS-REGULARITY IS R13'S ANNEALED CRITERION IN A NEW COSTUME.** "More band rows leave
less room" *is* `E[N] = C(n,t)C(n−t,t)p^{−q}`; the transition *is* that criterion crossing 1
(R79's threshold locating it); the knife-edge *is* R76's forced tuning. **And the proposed
"oscillation" does not exist**: R104 proved the phase torus does not act on the configuration
space, so **there is no oscillation room at any `q`** — the transition is counting, not
squeezing. **Counted honestly: a third family (the annealed criterion), NOT a family-A lens
and NOT a family-B formulation — family B remains exactly three.** **Prediction: "flexibility
squeezed out by constraints" will keep resurfacing; it is always the first moment.**
Status: LENS, with R85's overcounting fence attached.

**TOPONOGOV IS VACUOUS; THE FLATS ARE THE GROUP'S.** Comparison theorems are about **geodesic
triangles**, and place 2 is **totally disconnected** — no non-constant paths, no geodesics,
empty hypothesis class. Flats *do* correspond to a banked object (R76's CAT(0) flats of the
space group), but that is the **group's** geometry, and identifying it with the configuration
ultrametric would be the `χ = 0` pun a **fourth** time (after R81, R96, R107). **Prediction:
every comparison-geometry import dies on the absence of geodesics; state it once and reuse.**
Status: KILLED + FENCED.

**THE NASH POST-MORTEM FOR R96 IS POETRY.** R96 died of **orthogonality** — the embedding
exists and points the wrong way — while `C¹`-vs-`C²` is about how much structure an embedding
**preserves**. *Regularity versus direction: different failure modes, no map.* And finite
ultrametrics embed in Hilbert space anyway, so there was never an embedding obstruction to be
flexible or rigid about. **Prediction: post-mortem readings should be scored against the
banked cause of death, which is usually already named.** Status: KILLED.

**METHOD — R101's PREDICTION CONFIRMED, FOURTH INSTANCE (4/4), with a new observation.**
Three of the four kills reused results from the **two immediately preceding rounds** (R109's
finite rank, R104's no-phase-torus-action, R107's `χ`-pun fence). **Prediction: the corpus's
density is now such that the most useful tools for a round are the last two rounds' results —
consult backwards before consulting broadly.** Status: CONFIRMED.

## R111 (task #173, the compression budget, 2026-07-30) — the frame dies at its own load-bearing joint

**THE FRAME FAILS ITS OWN GATE (tests 1, 3, 4 required; 1 is a restatement, 3 and 4 killed).**
The closing claim — "the error term's entrywise control is the program's single named missing
object" — is **not banked**. Naming an error term whose main term provably cannot exist in
usable form is not a missing object; it is a missing object's missing prerequisite.
Status: DEAD.

**TEST 4 IS REFUTED BY THE CLAIM THE FRAME CITES — and that is the round's reusable method
note.** The escape was that our `f(n)=1` Galois position puts us on Stark's **effective**
side "where splits are what descent provides". R98, the same claim establishing that
placement, says: *"Stark's effectivity is effectivity FOR THE PRODUCT `h_K R_K` … the
literature never performs the split, **even where it is fully effective**."* **Effectivity
and splitting are different axes.** **Prediction: CONSULTING THE CLAIM A FRAME CITES FOR ITS
ESCAPE IS ITSELF A KILL-TEST — run it before anything else, because a frame's own citation is
where it is least guarded.** Status: KILLED.

**TEST 3 — THE SIEVE HAS NO USABLE MAIN TERM.** Exact first term = the census itself (zero
compression); cheap first term = the annealed count, an expectation under the uniform-syndrome
null that `NEG.PTE.UNIFORM.NULL` **refutes in both directions** and which "is not a bound of
either sign". **The main term cannot be both exact and cheap.** R84 compounds it: near-flips
are *typical* (`0.88, 0.82, 0.46`), so the proposed special class **is** the main term — and it
already overshoots the prize by **256 bits** (`512` vs `256`). **Prediction: any sieve-shaped
proposal here dies at the main term, not the error term; price the main term first.**
Status: KILLED.

**WHAT SURVIVES: A QUANTITATIVE ROUTE-CLOSURE.** Corrected, the ledger says every symmetry
compressor totals **tens of bits** — AGL orbits `39` (= R99's `|G| = n·φ(n) = 2^39`), fold
filtration polynomial, FFT **zero** on the binding cost, type ceiling **inapplicable at the
prize** — against a deficit of **~10^6 orders**. **Quotient-by-symmetry is not one group short;
it is the wrong TYPE of compressor by six orders of magnitude of magnitude.** **Prediction:
"find another symmetry" is closed as a route and should be declined on sight; only Type-E
(evaluative-identity) compressors have the right order, and R99 does *not* cap those.**
Status: BANKED (negative).

**TWO LEDGER CORRECTIONS.** *(1)* The **type-ceiling row is a scope error** — R102 is `q=1,
t=2, D=2` with its own do-not-quote-elsewhere fence, and `#167` broke the exclusion at `q=2`;
the prize is `q=4096, t=520192, D=8192`, so it saves **nothing** there. *(2)* The **`#139`
forecast is backwards**: an `I(0)>0` result would **tighten** the annealed cap, not loosen it,
because `I(0)>0` **is** condensation and R85 banked that a *concentration* proof would
**disprove** `harith`. Exactly: it changes that row's status from capped-[inferred] to
capped-[measured] and changes nothing else. **Prediction: results that "would help if they
land" should be checked for sign — this one helps the wall, not the route.** Status: CORRECTED.

**§3's UNIFICATION: half banked, half overclaim.** R108's escape-is-a-longer-computation and
R109's wall-is-the-observer's-cost **are** one statement (R109 banked it); the split diagnostic
is about what *identities do* and the Hodge sibling about the *difficulty class* — neither is
about compression. **Joining all four repeats the R108-centre error of over-identifying where
the ledger has fenced relations.** **Prediction: capstone unifications will keep reaching for
a fourth member; the test is whether each is a statement about the same *kind* of thing.**
Status: SPLIT.

**METHOD — R101's PREDICTION CONFIRMED, FIFTH INSTANCE (5/5).** R110's consult-backwards law
paid again: R99, R98, R84 and `NEG.PTE.UNIFORM.NULL` decided four of five tests between them.
Status: CONFIRMED.

---

## R113 (task #175, the crystal-film round, 2026-07-31) — an arithmetic audit that deflates a flagged coincidence, and a taxonomy for killing physics imports

**THE CAPACITY LEDGER IS WRONG IN EVERY FIGURE AND NEW IN NONE.** Exact values at the prize
(`n = 2^20`, `t = n/2 − q = 520192`, `log₂p = 256`): `log₂C(n,t) = 1048519.5076` (DEEP said
`~1048522`), band headroom `56.4924` (DEEP said `~54`), `log₂C(n−t,t) = 60962.6231` (DEEP said
`~61055`), `log₂E[N] = 60906.1306` (DEEP said `~61000`). **All five were already computed exactly
in §155**, where the headroom is R10's occupancy `2^{−56.5}` and the surplus is R13's annealed
count. **Prediction: capacity arithmetic done from a hand-rounded `H₂` will be wrong by ~2 bits at
`n = 2^20` every time — six significant figures in a per-site quantity is a two-bit error in the
total. Use exact binomials or `lgamma`, never a quoted entropy.** Status: CORRECTED.

**THE "CHECKABLE COINCIDENCE" IS AN IDENTITY.** `log₂C(n,t)` and R31.2's brute figure agree to
**0.0076 bits**, not "within 2", because R31.2's figure *is* `C(n,t)` — ROUTES states it as
*"enumerates the configuration space"*. **Prediction: a numerical near-agreement flagged as
suspicious between two corpus quantities should first be checked for being the same definition
twice; the residual gap will usually be the checker's own rounding, not signal.** Status: KILLED
(as new content), CONFIRMED (as an identity).

**THE TEMPERATURE DERIVATION SURVIVES AND SHARPENS.** `Q = nB` exhaustive at `n = 8, 16`;
`Q = 0` **iff** minimal-`H` closed shell (an iff, not one direction — `{0,n/2}` is itself a
subgroup), with coarser strata strictly inside; `T(B) = n/ln((n/2−B)/B)` verified, off-symmetric
error `0.0086–0.096%` at the prize's own `q/m = 2^{−7}`. **The crystal is at `T = 0`.**
Status: CONFIRMED.

**THE FIFTH HALF DIES ON UNIVERSALITY, NOT ON SAMENESS.** `log₂C(n/2,t/2)/log₂C(n,t)` measures
`0.49999555` at the prize and `0.49969709` at `n = 12000` (not a 2-power) — it holds *everywhere*,
being the extensivity of binomial entropy at fixed density on an index-2 subgroup. R76's family is
defined by prize-specificity (radical deficit `953` at `q = 3000`). **Prediction: candidate members
of a tuned family must be tested OFF the prize before being minted; a quantity that survives
off-prize is not a tuning of anything and belongs to a different category, not to the list.**
Status: KILLED.

**THE PRECONDITION TEST — the round's method contribution.** Three imported frames died because
the corpus has already proved absent the exact structure each mechanism *requires*: photonic band
gap needs a dispersion relation (R105, **no symbol**); hexatic phase needs an orientation (R91,
**no angle**); brick wall needs a divergence to regulate (R110's finite tower + R109's
cost-not-pathology, against our finite `2^{60906.13}`). **Prediction: asking "what structure does
this mechanism require?" and looking it up in the negative ledger will decide most physics imports
faster and more decisively than analogy-scoring, and will keep producing kills at the mechanism
level rather than the resemblance level.** Status: REGISTERED (3/3 this round).

**THE BRICK-WALL CONTRAST'S REASON NEEDED CORRECTING.** Not derived-vs-fitted — `q·log₂p = n` is a
chosen identity, not a derivation — but **fitted-to-a-known-answer vs fixed-independently-of-any-
answer**. **Prediction: "ours is derived" claims about the challenge parameters will not survive
inspection; the defensible asymmetry is always about what the constant was fitted TO.**
Status: CORRECTED.

**THE COEXISTENCE PREDICTION CONFIRMS TWO-SIDED AND DISAMBIGUATES.** Lower side checked against
`#163`'s own `k = 0,1,2` at matched 6-seed resolution: contiguous level sets, no interior hole
(`k=0` byte-identical across seeds, `k=2` two adjacent quanta) against `k=3`'s `{2,3,7}` with a
three-wide hole. Unimodal below, bimodal at `k = 3–4`, unimodal above. **It matches `#163`'s narrow
`ε_c` bracket (`k ∈ {3,4}`) exactly and fails the wide `6–8`-step crossover at `k = 5`. Prediction:
the bimodality window, not the mean-decay crossover, is the correct locator of the transition —
testable now by 200 seeds at `k = 1, 2` (raise the lower side to the upper side's resolution) and at
`k = 6, 7` (the only way the wide-band reading could be rescued).** Fenced: the observable is
`λ_max − second_max`, SPECTRAL, so R93 bars the route to `harith`; and two-sided bimodality at a
transition is textbook first-order phenomenology, so the PNAS attribution is VOCAB.
Status: BANKED (measured) + REGISTERED.

---

## R114 (task #176, the stabilizer-ladder round, 2026-07-31) — a negative that gets stronger, and a control that was not one

**THE DECOUPLING NEGATIVE HOLDS, AND IS STRONGER THAN ARGUED.** The subgroup lattice of `ℤ/2^k`
is a chain, so `Stab(c) ⊇ ⟨2^j⟩` forces `Stab(c) ⊇ ⟨2^{j'}⟩` for all `j' ≥ j` — the rungs are
nested and "symmetry retained" is a single integer. The strengthening the section left on the
table: L6/M7 bank **time = fold depth**, and the fold tower *is* the `⟨2^j⟩` chain, so our
"spatial" and "temporal" orders are **provably the same object**, not two that happen not to
separate. **Prediction: negatives resting on a banked identity survive re-examination; negatives
resting on "we could not find a second X" do not. When adjudicating a proof-shaped negative, look
for whether the corpus already identifies the two objects it says are not independent.**
Status: CONFIRMED + STRENGTHENED.

**THE BOTTOM RUNG, AND A TRUNCATED LADDER AT THE PRIZE.** The Bragg step verifies:
`H = ⟨2^j⟩`-invariance gives `ĉ(m)(ω^{2^j m} − 1) = 0`, so `ĉ(m) = 0` unless `2^{k−j} | m`; hence
`{0,n/2}` kills only the odd characters and band-darkness needs `|H| ≥ d₀(q) = D`. Following it to
the prize: `|H| | t` forces `|H| ≤ 2^{12}` (since `t = 2^{12}·127`) while band-darkness forces
`|H| ≥ 2^{13}` — **the band-dark rung is empty at the prize**, which is the banked theorem
`CRYSTAL.FRACTION.NEVER.INTEGRAL` (63 `μ_8192` blocks plus a 4096-point defect; R76's `.5` is the
oddness of 127). **Prediction: the ladder's occupied rungs at the prize stop at `|H| = 2^{12}`, so
any construction reaching for band-darkness through translation symmetry alone is empty before it
starts.** Status: COMPOSED from banked results.

**A CONTROL WHOSE NEGATIVE SIDE IS FORCED BY A TYPE CONDITION IS NOT A CONTROL — the round's
method note.** The census compared `(D=2, D=3)` at composite `n` against `(D=2, D=3)` at a
2-power, but `3 ∤ n` there, so `ONLY_3 = 0` **by divisibility**, not by lattice shape. The
non-trivial control is a *comparable* pair at the same `n`: `n=16, t=8` gives `ONLY_E2 = 64`,
`ONLY_E4 = 0`; `n=32, t=8` gives `1792`, `0` — **zero by nesting**. Grid side: `n=12, t=6` gives
`18` and `4` simultaneously; `n=24, t=6` gives `216` and `24`. **Prediction: the discriminator is
INCOMPARABILITY of the two subgroups, not compositeness of `n` and not the existence of two
thresholds — a chain has graded thresholds too, merely nested. Any future "two transitions" claim
should be tested by asking whether both ONLY-classes populate at once, which a chain forbids.**
Fenced: weight-gated (`t` must be divisible by both block sizes — at `n=12, t=4` it fails), and
type-level only, so no evidence about the prize instance. Status: MEASURED + CORRECTED.

**§5 DIES TWICE, AND THE COSTUME WAS MISATTRIBUTED.** Defect proliferation maps to the near-flip
family, which R84 measured **typical** — a saturated order parameter cannot mark a transition.
Persistence decay fails R113's precondition test: a correlation decay needs a correlation time,
which R105's no-symbol and R107's path-independence forbid. And it renames the **block/`d₀`
threshold** (`q = E−1 → E`, band-dark iff `q < E`), **not** R13's annealed criterion `E[N] ~ 1` as
pre-registered. **Prediction: the "fifth costume" prior keeps firing, but the object being worn
must be named correctly each time — a negative ledger that accumulates wrong attributions stops
working as the lookup table the precondition test needs.** Status: KILLED ×2 + attribution
CORRECTED.

**ON #150 (already banked by the curator), one adjudication left open.** The ladder is **not
confirmed, not refuted**: its distinguishing prediction is the *step count* `k = log₂n`, and one
drop fits every single-drop shape. The measurement's content is **two refutations and one
survivor**. `l ≥ 3` is unreachable at any affordable scale — and since `C(n,16)` is smallest at the
minimal `n = 32`, no larger `n` helps. **Prediction: the step count will stay untested by exhaustive
census at every scale this programme can afford; if it is ever to be decided it must be by a
non-exhaustive argument.** Status: ADJUDICATED (scoping unchanged).

---

## R115 (task #178, the brick-wall direction, 2026-07-31) — a pre-registered measurable fires, and the direction closes

**THE FILM DECOMPOSITION DIES TWICE.** (a) Its radial coordinate `d(c)` = distance to the
closed-shell family is **undefined at the prize**, because that family is provably empty there
(R114 + `CRYSTAL.FRACTION.NEVER.INTEGRAL`: `|H| | t` forces `|H| ≤ 2¹²`, band-darkness forces
`|H| ≥ 2¹³`). A distance to the empty set is not a coordinate — a *definition* failure, visible in
the census as a plain `None` at `n=16, t=6`. (b) Where the coordinate exists, the mass is at the
**far edge**: at `(n=16, t=8, q=1, p=17)`, `d ∈ {3,4}` carries 87% of members and the maximum
`d = 4` carries 36%, while `d = 0` is crystal-only and `d = 1` is empty. **Prediction: the
architecture inverts — the inner annulus is empty as claimed, but the undecided content lives in the
far region, exactly the piece a thin-film restriction discards. Any future "restrict the domain"
move must first show its discarded region is the empty one.** Status: KILLED ×2.

**AND THE R84 TENSION IS NOT RESOLVED BY IT**, contrary to the section's hope that the histogram
would "subsume both ends": `d(c)` is a one-configuration observable, R84's near-flip statistic is
pair-internal. **Prediction: proposals that claim a single measurement will resolve two open
questions are usually type-mismatching one of them; check the observable's arity before crediting
the subsumption.** Status: FENCED, tension stays open.

**ITEM 2 IS WELL-POSED AND UNDECIDABLE TODAY.** The section asserts existing census data may
already decide whether the threshold constant transports without refit. It cannot: `#139`'s three
cells are **confounded** (R112, `t/n = 0.5, 0.25, 0.0625`). First deconfounded cell run here
(`n=16, t=4`, `t/n = 0.25`): `p_c ∈ (353, 401]` at `q=2` and `(17, 97]` at `q=3`. **Prediction: a
constant tested for drift on cells that move in two variables will produce a spurious verdict either
way; the matched-`t/n` pair is the only protocol that can decide it, and the `(32,8)` partner is a
builder-scale run.** Status: OPEN, one point, no slope.

**A SHAPE, NOT A CONSTANT.** At `n=16, t=4, q=2` the sporadic count sits on an **exact floor of 16**
across `p = 193, 257, 353` — a 1.8× range — then hits exactly 0. **Prediction: floor-then-cliff, not
smooth decay, is the crash's shape, and it will reproduce at the matched cell; if it does, the wall
altitude `h_crystal` is a real observable and if it does not, item 5 dies with item 2.** Status:
REGISTERED as suggestive, explicitly not banked as a wall.

**THE BOULWARE ESCAPE IS VACUOUS, NOT MERELY CIRCULAR.** `T(B)` is derived *from* `Ω(B)`, so the
Boltzmann fit is `Ω` against a function of `Ω`; but the sharper point is that the `B`-axis has **zero
transition width** by R90.3's projection theorem, so there is no shape on it to fit. **Prediction:
when a proposal offers a "fit this shape" escape from a renaming charge, check first that the shape
exists — a zero-width axis defeats every fit, circular or not.** Status: VOCAB.

**METHOD — A PRE-REGISTERED MEASURABLE BEATS A PRE-REGISTERED ARGUMENT.** This section named the
exact criterion that would kill its own item 3; the measurement was cheap and fired within one
round. **Prediction: sections that name their own falsifier get decided in one round; sections that
only name kill-*tests* get triaged instead, which is slower and less decisive. Ask brainstorms for
falsifiers, not just for tests.** Status: METHOD NOTE.

**THE DIRECTION CLOSES.** R113 triaged the brick-wall batch down to Liu–Zhao's item C, handed on
fenced ("their restriction is justified BY the divergence; ours needs an independent justification").
Item 3 was that attempt. **Prediction: what continues is item 2 under its own name as a universality
test on `p_c(n,q,t)` — carrying it under the wall's name would import an epistemic defence ("ad hoc
but plausible… but universal") our constant has not earned.** Status: CLOSED + one item carried.

---

## R116 (task #179, p-adic AdS/CFT, 2026-07-31) — first round under phenomena-over-mechanisms

**THE PROPAGATOR IDENTITY IS EXACTLY TRUE WHERE THE DEGREE MATCHES AND EXACTLY FALSE WHERE IT DOES
NOT.** `φ(v) = 2^{−d(x,v)}` is harmonic on **every** degree-3 internal vertex (`k = 3,4,5`, exact
rationals), and fails at all `2^k` leaves and at the root. **Prediction: when an imported identity
is stated for a regular structure, test it vertex-by-vertex rather than in aggregate — the pattern
of failure locates the disanalogy, and an identity that holds on half the object is more
informative than one that fails everywhere.** Status: KILLED, shape recorded.

**AND THE TWO FAILURES DIFFER IN ORDER — which corrects the scan's own bundling.** Root defect
`2^{−(k+1)}` (`2^{−21}` at the prize, asymptotically harmless); leaf defect **exactly `−1/2`**,
independent of `k` and of which leaf, at `2^k` places. **Prediction: finiteness is NOT what breaks
this analogy — R110's finite-scales result, which closed several other imports, does not close this
one. The boundary does. Future tree/tower imports should be tested at the boundary first, since
that is where the defect is `O(1)`.** Status: CORRECTED.

**SECOND, INDEPENDENT KILL, ON THE PHENOMENON SIDE.** The leaf-to-leaf propagator is
`2^{−2Δk}|x−y|_2^{−2Δ}`, strictly positive at every separation; R101 banked that our disjoint balls
factorize **exactly**, so the connected correlator is identically zero. **Prediction: no finite
conformal weight `Δ` will ever describe the crystal's boundary correlations, because the target is
the zero function — any future CFT-shaped import should be tested against exact factorization
before its dictionary is built.** Status: KILLED.

**PHENOMENON 1 — HOLOGRAPHY: crystal-native and simpler.** Capacity saturation, `q·log₂p = n`
exactly (R113), no metric/action/propagator, with the not-an-area-law narrowing attached.
**Prediction: every future holography-shaped import will reproduce a weaker version of this
identity, not a stronger one.** Status: NATIVE.

**PHENOMENON 2 — RADIAL = RG SCALE: crystal-native, and the import EARNS its vocabulary.** The fold
filtration does this anyway (R34/R35, #88, R50.3, L6/M7), and HMSS's "RG becomes exact in
hierarchical models" is the one sentence of theirs that is about our object. **Prediction: this is
the shape of a legitimate import under the new rule — vocabulary that names what the crystal already
does, adding language and not content. Imports that cannot pass this test should be recorded as
phenomena, not adopted as dictionary.** Status: EARNED (vocabulary, not content).

**PHENOMENON 3 — POWER-LAW CORRELATORS: absent, missing structure named** (any coupling between
disjoint balls). **Prediction: the absent-problems list will keep growing from R101's factorization
identity, because every phenomenon requiring interaction between separated regions is absent for the
same single reason.** Status: ABSENT (recorded, not closed — Melzer unfetched).

**PHENOMENON 4 — BULK LOCALITY: absent on the boundary, missing structure MEASURED** (degree;
defect `−1/2`; `2^k` places). A sharper form of R105's no-symbol. Status: ABSENT.

**FRONTIER RESIDUE — THE ROOT.** `T_p` is homogeneous; our tower is rooted, and a root is a marked
boundary point at infinity. **Prediction: the question "which crystal object is the marked point?"
is the real residue of this import. Candidate flagged and NOT banked: the `r = 0` row, the
always-imposed weight constraint, R97/R98's TOTAL. The round's own arithmetic deprioritizes it
(`2^{−21}` vs `1/2`).** Status: FRONTIER.

**THREE OVERFITS NAMED AND DECLINED** — band-as-bulk-radial-data (renames R50.3, buys nothing);
harith-as-bulk-reconstruction (wrong direction, imports a false expectation); root-as-infinity
(frontier, not banked). **Prediction: the anti-overfit clause will bite hardest in exactly the
rounds where a rich dictionary is available — this one had three temptations and no other round so
far has had more than one.** Status: DECLINED, recorded.

---

## R117 (task #180, extremal / thermodynamics, 2026-07-31) — a corrected negative, an inverted phenomenon, and a saved fetch

**THE RIGIDITY KILL IS ONE MISSING STRUCTURE, NOT TWO.** Both positive-energy engines presuppose a
Riemannian manifold; minimal-surfaces-vs-spinors is only what each needs *on top*. **Prediction:
when a source presents two independent proof routes and we fail both, the default is that we fail
them for one shared reason — check the common precondition before recording two ledger entries.**
Status: CORRECTED.

**AND THE NEGATIVE MUST BE STATED AS "no spin structure on a Riemannian manifold", NOT "no
spinors"** — the fold *is* a double cover and the σ-odd sector is projective (R104). **Prediction:
loosely-stated negatives will collide with banked positives as the corpus grows; the fix is to name
the missing structure at the precision the engine actually requires.** Status: FENCED.

**PHENOMENON 1 — MINIMUM-ENERGY UNIQUENESS: absent AND INVERTED.** Schoen–Yau's minimum is a point;
ours is `C(n/2,t/2) = 524255.09` bits. Missing structure named: `Q = nB` is blind to all but the
antipodal disagreement count. **Prediction: the crystal will keep landing on the *extremal* side
(degenerate minimum, `T = 0`, nonzero entropy) rather than the *rigidity* side (unique flat minimum)
of every such dichotomy — an inversion is more informative than an absence and should be looked for
first.** Status: INVERTED.

**AND THE SCAN'S HEADLINE IS DECLINED TWICE** — content opposite, and `harith`'s banked "vacuum
uniqueness" is about the solution set of the band condition, not about energy minimizers.
**Prediction: word-level shape matches between a banked formulation and an imported theorem will
usually fail on the object, not on the statement; check what each side quantifies over.**
Status: DECLINED.

**PHENOMENON 2 — DEGENERACY AT THE BOUND: crystal-native, and Majumdar–Papapetrou is a THIRD
instance of R113's one-sided coincidence** (theorem there, tautology here). **Prediction: the
extremality parallel will keep recurring and will keep being VOCAB, because our side collapses
"extremal" and "exactly counted" into one hypothesis; treat further instances as confirmations of
the collapse, not as accumulating evidence for the parallel.** Status: VOCAB ×3.

**A SAVED FETCH — reversing the scan's own priority.** Strominger–Vafa was called "the round's
biggest gap", but R113's kill is located on *our* side and detail about theirs cannot repair a
tautology on ours. **Prediction: a fetch that cannot change a verdict is not a gap; asking "which
side of the analogy is the kill on?" will retire several outstanding fetch requests.**
Status: RECOMMEND CLOSING.

**PHENOMENON 3 — TRANS-PLANCKIAN: absent and NOT POSABLE** (needs an unbounded scale hierarchy;
R110 closed ours at `v = log₂n`). **And the analogue-gravity name is DECLINED as half-earned** — the
smallest-scale half is ours, the horizon-phenomenology half is what R113 and R115 removed.
**Prediction: "the crystal is on side X of debate Y" claims will usually be half-earned; separate
the halves before adopting the name.** Status: ABSENT + DECLINED.

**PHENOMENON 4 — THE THIRD LAW: not posable, and the contrast was ill-posed *independently* of
Kehle–Unger** — unattainability is dynamical and R105/R107 leave no process. **This is the
precondition test firing for the third consecutive round** (R113 divergence, R116 degree, R117
process). **Prediction: the precondition test will keep being the fastest kill available, and its
hit-rate is now high enough that it should be run FIRST on every import, before triage.**
Status: ABSENT.

**AND IT IS R124's FIRST CONCRETE ITEM, reached from the physics side.** Under the dynamics reframe
the third law becomes posable with a native subject: **is the `Q = 0` manifold reachable in finite
time from a generic configuration under an added single-flip dynamics with `Q` as Hamiltonian?**
Companion residue: **what is the connectivity of the `Q = 0` manifold under that dynamics** — the
analogue of Majumdar–Papapetrou's stratum being a moduli space rather than a bare set. **Prediction:
several banked "not posable" verdicts will convert into well-posed questions under R124's added
layer, and that conversion — not any new formalism — is what the dynamics extension actually buys.**
Status: REGISTERED ×2.

---

## R118 (task #181, the activation thesis, 2026-07-31) — a proposal that passes the precondition test, and a generalization that assumes its own conclusion

**PRECONDITION-TEST-FIRST, NOW STANDING POLICY, BEHAVES DIFFERENTLY ON A PASS.** All three activation
maps have their preconditions present (energy, ensemble, bounded observer) — the first proposal in
four rounds to clear the test. But it still did the round's most useful early work: it located the
fence. **Prediction: a test that only kills is a filter; one that also locates fences is a tool — and
on passing proposals the precondition test will keep returning the one clause that needs bounding
rather than a verdict.** Status: POLICY ADOPTED, first application.

**ACTIVATION IS A CHOICE, NOT AN EVENT.** Read as a process — the substrate *becoming* physical —
it needs a dynamics (R105/R107). Read as a choice of sector/state/probe it needs nothing absent.
**Prediction: every "the substrate becomes X" phrasing in this programme will need the same
conversion to "one may choose X", and R124 is exactly the round that may lift the restriction.**
Status: FENCED.

**THE THREE-WAY SPLIT SURVIVES, AND ON A THEOREM.** The pre-registered collapse "(B) = (A) averaged"
is refuted by R90.3: the `B`-axis is a projection with **zero transition width and no shape**, while
(B) carries condensation and the measured crash — phenomena that are not functions of `B`.
**Prediction: R90.3's zero-width projection will keep being the decisive fact whenever a proposal
tries to route a phenomenon through the `B`/energy axis — it has now done so twice (R115's Boltzmann
escape, R118's collapse candidate) and should be checked first in that situation.** Status: CONFIRMED
(count stays three).

**AND THE THREE ARE THREE TYPES** — (A) a point, (B) a measure, (C) a map. **Prediction: this typing
is why no two collapse, and it is the form the split should be quoted in from now on.**
Status: SHARPENED.

**THE UNIVERSALITY CLAIM SPLITS, AND ITS SUBSTANTIVE HALF IS CIRCULAR AT THE PRIZE.** "Probe
faithfulness holds iff at/above capacity" applied at the prize — which sits *at* capacity, since
`q·log₂p = n` exactly — yields "faithful", i.e. **it implies `harith`**. **Prediction: generalizations
of a conjecture will keep arriving in forms that quietly include the conjecture's own instance;
the test is to evaluate the general claim AT the open case before banking it as a lens.** Status:
framing half BANKED as lens, substantive half REFUSED.

**"LAWS = TOTALS, PHENOMENA = SPLITS" is half theorem (R97/R98), half definition.** The converse of
the theorem half is neither banked nor plausible. **Prediction: composite slogans of the form
"X = Y, Z = W" will usually have exactly one half that is a result; quote the halves separately.**
Status: LENS.

**PHENOMENON — APPARENT COLLAPSE WITHOUT A COLLAPSE PROCESS: crystal-native and simpler** (fibre
conditioning; no wave function, no guidance equation, no dynamics). The Bohmian conditional wave
function is a genuine **phenomenon-level** confirmation of map (C); the **mechanism does not
transport**, because DBB conditions on a spatial subsystem's actual configuration while we condition
on a spectral functional, and R109 banked the band as a probe, not a subsystem. **Prediction: several
quantum-foundations imports will confirm our phenomena while failing on the system/environment
factorization, because we have no tensor-factor structure to condition over — that specific
mismatch is worth testing first in R120.** Status: NATIVE + partial support granted.

**UNRUH PARKED AS R124 ITEM (e), precondition named** (trajectory = dynamics). **Prediction: this is
the third banked "not posable" verdict to convert into a well-posed question under the added layer
(after R117's reachability and connectivity pair) — which suggests the dynamics extension's main
product is the CONVERSION of existing verdicts, not any new formalism.** Status: PARKED, conditional.

---

## R119 (task #182, Schrödinger / oscillator, 2026-07-31) — a decoupling that earns an import

**THE GAUSSIAN'S TWO ROLES COME APART, AND CAN BE COUNTED.** Minimum-uncertainty and zero-energy are
**independent**: `n=16` gives 31 DS-equality vs 255 `Q=0`, with 16 in the first not the second (the
**singletons** — `|supp|=1`, `|supp ĉ|=n`, `B=1`, `Q=n`) and 240 in the second not the first.
**Prediction: where an imported object carries two roles at once, the crystal will generally separate
them, and the separation identifies which role any argument is leaning on. Look for decouplings
before looking for matches.** Status: CORRECTED (candidate 4).

**A CARDINALITY TRAP, RECORDED.** At `n=8` both counts are 15 and the sets still differ (intersection
7). **Prediction: equal counts will keep being mistaken for equal sets at small `n`; compare
membership, never cardinality.** Status: TRAP RECORDED.

**AND THE INTERSECTION IS THE COMB — so candidate 3 is right, for a reason.** DS-equality = cosets of
subgroups *including* the trivial one; `Q=0` **iff** the stabilizer is nontrivial (R114). The
intersection is exactly the comb family. **Prediction: this is the shape of an earned import under
the anti-overfit clause — the crystal singles out the object by an intersection it computes on its
own, without reference to the import. Imports that cannot be re-derived this way should stay
phenomena.** Status: CONFIRMED + EARNED.

**ONE MISSING STRUCTURE EXPLAINS THREE OF FIVE CANDIDATES.** The kinetic term (R105's no symbol)
makes zero-point energy exactly zero (`½ℏω` is the price of localizing *against* a kinetic term),
makes our discreteness **integrality** rather than **confinement**, and turns candidate 2 into the
dynamics extension itself. **Prediction: the precondition test's newest mode is PARTITIONING a batch
before adjudication — expect multi-candidate seeds to split into base-object questions and
extension questions along exactly one missing structure.** Status: POLICY, fourth round.

**TWO ITEMS HAND TO R124, AND THEY ARE THE SAME ITEM.** `H = Vladimirov + Q` is inventory item (iii);
the ladder kill-test resolves to the single-flip move, which is candidate dynamics (a). **Prediction:
the ladder has NO canonical `a†` — the rungs are massively degenerate (`Ω(B)` states each), so only a
rung count exists. And one constraint on the extension: since `Q` is diagonal, ANY added kinetic term
is the entire source of non-stationarity, so the extension's whole content is off-diagonal and none
of it is constrained by `Q`.** Status: REGISTERED ×2 (now five R124 items from adjudication rounds).

---

## R120 (task #183, pilot-wave / SVT / cosmological constant, 2026-07-31) — a mechanism that fails on the programme's own wall

**THE CONDITIONAL WAVE FUNCTION DOES NOT INSTANTIATE.** DBB **substitutes** into a factorization
`Q = Q^I × Q^II`; we take the **preimage of a map**. These agree only when the map is a coordinate
projection — and the factorization **exists over the ambient `𝔽_p^n`** yet **fails on the
configuration space**, because the change of basis does not preserve the 0/1 points (R99: "Sayre
removes no 0/1 point"). **Prediction: quantum-foundations imports will keep failing at the
system/environment factorization, and they will keep failing there for the SAME reason the counting
is hard — integrality, not structure. When an import needs a tensor factorization, test it on the
0/1 points, not on the ambient space.** Status: KILLED, obstruction identified.

**R118's PHENOMENON GRANT STANDS UNCHANGED** — mechanism bounded, phenomenon unrevised. **Prediction:
the split-the-verdict discipline (phenomenon banked separately from mechanism) will keep letting a
later round sharpen the mechanism without disturbing the phenomenon — the two-claim structure is
doing real work.** Status: CONFIRMED.

**THE NONLOCALITY-RESIDENCE MATCH IS A DIMENSION ERROR** — `ĉ` lives on the dual of the *group*
(`n` points), not the dual of configuration space (`2^n`); it is the analogue of **real** space, so
the identification inverts the distinction it was meant to match. **Prediction: "our X likewise lives
on Y" claims should be checked by counting points before being adopted; verbal parallels between
spaces are the highest-frequency overfit in this programme.** Status: DECLINED.

**SVT DIES IN ONE LINE** — emergent Lorentz from a phonon spectrum **is** a dispersion relation
(R105). The staleness flag does no work. **Prediction: page-reliability caveats will rarely be
load-bearing, because the precondition test decides first and independently.** Status: KILLED.

**MASS GENERATION: crystal-native, arithmetic** — R50.3's `m_l = gcd(r,n) = 2^l`, mass is
ramification depth. No condensate, no gap, no interaction. Status: NATIVE.

**THE CC COMPARISON IS A CATEGORY ERROR — the round's main decline.** Resolutions rank only *inside*
a problem; we lack the gravitating sector, so we are not in the comparison. **Prediction: "our escape
is stronger than theirs" will almost always be a category error in this programme, because our
absences usually remove the problem rather than solve it — the honest form is an existence statement
about the type.** What may be said: the crystal is a type-level **existence proof that ground-state
energy can be exactly zero BY THEOREM**, touching Weinberg's no-go only in that the no-go concerns
cancellation among *nonzero* contributions and we have none. **R53/R54 enforced: no `Λ` prediction.**
Status: DECLINED + type-level statement banked.

**METHOD — precondition test, fifth round, third mode: PRE-SORTING a heterogeneous batch.** Three of
four items decided before adjudication began. **Prediction: on mixed batches the test will keep
reducing the real work to one item; budget rounds accordingly.** Status: POLICY paying.

---

## R121 (task #184, twistor / amplitudes / GUT, 2026-07-31) — a clean sweep, and two one-liners corrected

**THE PRECONDITION TEST CLEARS THE WHOLE BATCH — 5 of 5 in one pass** (spinor indices, analytic
cohomology, S-matrix ×2, gauge embedding). **Prediction: on batches drawn from a single physical
tradition the test will often sweep, because the tradition shares its preconditions — expect the
work to move entirely into the phenomenon lines, and budget the round that way.** Status: SWEEP.

**CHARGE QUANTIZATION IS NATIVE, SIMPLER, AND *NOT* A FOURTH COSTUME OF R106.** GUT needs the
embedding to fix **ratios**; we need none — discreteness is **finiteness**, ratios are fixed by
**cyclicity**. **Prediction: R106's orbits say which characters are EQUIVALENT, not why values are
DISCRETE — merging them would credit a theorem with a triviality. Expect more near-merges of this
shape, where a banked nontrivial result is offered as the explanation of something trivial.**
Status: CORRECTED (attribution).

**THE GOOGLY ONE-LINER: right conclusion, wrong reason.** Not "no chirality to miss" but **chirality
is not definable here** — it needs an orientation and a Hodge star, hence a metric — and the fold's
`ℤ/2` is a **parity** (R117's fence, one round old). Positive disanalogy: the googly problem is a
*one-sided* construction, while R104 banked `harith` in **neither pure σ sector**. **Prediction:
"we don't have X" one-liners will usually need upgrading to "X is not definable here", and the
difference matters because the first invites a search and the second closes it.** Status: CORRECTED.

**THE OPTICAL THEOREM: restatement AND blind, exactly as pre-registered.** Our forward element is
`|ĉ(0)|² = t²` — a square, hence non-negative, and **constant**. A total, so R97/R98 applies.
**Prediction: positivity-from-unitarity observables will keep landing on constants here (this is the
second, after Zaslavskii's trace integral) — the split diagnostic should be run on any imported
observable before it is developed.** Status: VOCAB.

**ONE EARNED LENS, ONE NOT-POSABLE PHENOMENON.** *A point below is an extended object above* is
literally the fold (`R104`: the cover **is** the fold) — earned, **fenced by size** (`CP¹` infinite
vs a 2-element fibre, so no moduli/sections/degree). *Spacetime emergent from a basic arena* is **not
posable** — we have no spacetime to derive. **Prediction: the overfit available here — identifying
the twistor reversal with R109's substrate/probe distinction — will recur; R109 is about what an
observer EXTRACTS, not about one geometry GENERATING another.** Status: EARNED + ABSENT + DECLINED.

**TWO CROSS-REFERENCES LEFT OPEN RATHER THAN GUESSED** (Penrose transform vs R59's Čech material;
amplituhedron positivity → R123's determinantal kill-test). **Prediction: recording an unclosed
cross-reference costs one line and prevents a fabricated adjudication — worth doing every time the
precondition test has already closed the item on other grounds.** Status: OPEN ×2.

---

## R122 (task #185, the universality synthesis, 2026-07-31) — one type, matter without interactions, and one absence seen twice

**(a) THE ONE-COSMIC-INSTANCE READING SPLITS: a CERTIFIED object with an UNSUPPORTED hinge.** R53
certified `p = 3·2^408+1` (124 digits, Proth witness `a=11`) *and* killed the Λ numerology on
instability; R66 found A0's forcing claim has **zero elementary evidence**. **Prediction: the two
halves will keep being quoted together by anyone summarising the programme — they must not be. The
sayable form is "a real arithmetic object with no established connection to our universe".**
Status: SPLIT, R54 enforced.

**(a2) R66's POSITIVE IS THE SYNTHESIS'S BEST SENTENCE: the band IS the coarse-graining**, exactly —
a Jaynes instance with a forced macro-variable set. **Prediction: this is why "laws = totals" is half
a theorem — the totals ARE the macro-variables — and it should replace metaphorical statements of
the LAW layer wherever they appear.** Status: NATIVE.

**(b) ONE CONFIGURATION, MANY FIBRES — AND THE FIBRES ARE NOT WAVEFUNCTIONS.** Equivalence classes:
no amplitude, no norm, no dynamics. R120 already killed the Bohmian instantiation on the 0/1 points.
**Prediction: the temptation to upgrade "fibre" to "state" will recur in every quantum-adjacent
round; the test is whether the object carries a norm.** Status: CORRECTED (adjacency, not
instantiation).

**(c) FIVE NATIVE MACROSCOPIC ACCOUNTS, ONE EXACT STOPPING LINE.** Coarse-graining (exact, R66),
vacuum, excitation dictionary (R50), **mass = ramification depth** (no Higgs, no condensate),
classicality by powder averaging. **Prediction — and this is the binding one: a force is `dp/dt`,
and we have neither momentum nor a time derivative, so THE CRYSTAL HAS MATTER AND NO INTERACTIONS —
no forces, no bound states, no aggregation, NO CHEMISTRY. Any future round that mints chemistry
contradicts this and should be stopped at the stopping line.** Status: STOP LINE, exact.

**(d) THE FERMION NEGATIVE IS ABOUT STATISTICS ONLY.** Bosons yes; Fermi statistics no at three
levels. **Prediction: "no fermions" will keep being misremembered as "no spinors" or "no half-spin";
both are fenced (R117, R121), and R123 will likely establish half-spin as PRESENT.** Status:
CONFIRMED, R123 not preempted.

**(e) INTERACTING CRYSTALS: EMPTY BY THEOREM.** Composite-`n` gives **separability** — the antonym of
interaction; prime-to-prime variation is ensemble noise; the SdS two-films item lacks its own two
temperatures. Underneath: R101's exact factorization. **Prediction: every future "two crystals"
proposal dies on R101 before it reaches its own details — check factorization first.**
Status: KILLED.

**THE UNIFICATION IS AN ABSENCE.** R116's missing power-law correlators and R122's missing
inter-crystal interaction are **one missing structure — any coupling between disjoint balls — seen
twice**. **Prediction: the absent-problems list will consolidate rather than grow, because a small
number of missing structures generates most of the absences; expect the next several absences to
reduce to this one, to the kinetic term (R119), or to the time derivative (R117).**
Status: UNIFIED.

**REGISTERED: R63 pre-empts R127's wormhole item.** Fibre = PTE-class = mouth bundle,
`mouths = Λ_max − 1`, `harith` = "no configuration has more than `2^128 − 1` mouths" (banked EXACT and
PRICED); ER=EPR a **tautology in-model**. **Prediction: the user's `log₂(orbit-count)` hole size is
R63's mouth count in LOG UNITS — a units change on a banked object, not a new object — so R127's
honest product is the MASS SPECTRUM (the distribution of `Λ_max` over syndromes), and the
lens-not-fourth-member counting law should fire.** Status: REGISTERED.

---

## R123 (task #186, fermions disassembled, 2026-07-31) — three confirmations, one theorem, one refuted prediction

**HALF-SPIN IS PRESENT AND EXACT, IN ONE LINE:** `χ_m(x+n/2) = (−1)^m χ_m(x)`, machine-checked for
all characters and all points at `n = 8, 16, 32`. The σ-odd sector is **projective on the base,
linear only on the cover**. **Prediction: the three-fold statement — double cover YES, spin structure
on a manifold NO, chirality NOT DEFINABLE — must be quoted whole, or any single piece will read as
contradicting another. Expect this to be the most-misquoted result in the corpus.** Status: CONFIRMED.

**NEWTON IS ALWAYS VALID HERE — a one-line theorem the section did not expect.** `p ≡ 1 mod n` gives
`p > n`; disjointness gives `2t ≤ n`; hence `p > n ≥ 2t > t` in **every** admissible instance.
**Prediction: no `(G,R,H)` fence is needed for symmetric-function arguments — the bound comes from
admissibility plus disjointness, not from the 2-power hypothesis. Other "char large enough" worries
in this programme will dissolve the same way.** Status: THEOREM (new).

**THE BOSON–FERMION THREAD'S ONE GENUINE PREDICTION IS REFUTED, INFORMATIVELY.** At `q = t−1` the
stable collisions are **exactly the block pairs**, count `C(n/t, 2)` — measured `1, 6, 1, 28` at
`(8,4), (16,4), (16,8), (32,4)`, matching `C(2,2), C(4,2), C(2,2), C(8,2)`, witnesses being cosets of
the order-`t` subgroup. **No `t=8` vs `t=4` asymmetry.** **Prediction: the correspondence re-derives
the EASY DIRECTION and nothing else — and this is the general shape to expect from
symmetric-function reformulations, since the band constraints already ARE power sums. A
reformulation that renames the hypothesis will re-derive whatever the hypothesis already
constructs.** Status: REFUTED (postdiction), LENS (framing).

**AND THE SMALL-`p` EXCESS IS THE BANKED ACCIDENTAL-PAIR PHENOMENON** (126 at `p=17` → 6 from `p=97`,
stable). **Prediction: any count that decays with `p` toward a stable floor is separating accidental
from forced pairs; the floor is the structural answer and the excess is noise.** Status: CONSISTENT
with R114.

**DETERMINANTAL POSITIVITY IS NOT DEFINABLE — one line, and it retires R121's forward flag.**
Positivity of minors needs an **order**; R89 banked none. **Prediction: "is our X positive?" questions
will keep resolving as "positive is not a predicate here" — the same shape as chirality (R121). Check
for the ordered-field precondition before investigating any positivity property.** Status: KILLED,
flag discharged negative.

**ONE TEST LEFT OPEN HONESTLY** (tau-function totals) and **one scope note** (`#46`'s own statement
was not re-read). **Prediction: recording these costs two lines and prevents a fabricated
adjudication.** Status: OPEN + SCOPED.

---

## R124 (task #187, the dynamics extension, 2026-07-31) — one design law, a Johnson graph, and an attack whose teeth point the wrong way

**THE BANKED ABSENCES CONVERT INTO ONE DESIGN LAW: an added dynamics must have the banked statics as
its STATIONARY MEASURE.** R105 constrains the generator to be configuration-dependent; R107
*confirms* the ε-drive as quasi-static; M7 constrains nothing; R89/R91/R95 block a continuous-time
metric generator; R101 is the sharp one — coupling disjoint balls would **replace** the base object,
not extend it. **Prediction: every future extension proposal should be tested against its stationary
measure, not against its generator — that is where all the banked content lives.** Status: LAW (new).

**Q = 0 IS REACHABLE TRIVIALLY (2–4 swaps), so the converted third-law question DISSOLVES.**
**Prediction: converted "not posable" questions will often turn out trivial once posable — the
conversion's value is in flushing them out, not in the answers.** Status: DISSOLVED.

**BUT CONNECTIVITY IS A GENUINE POSITIVE: the Q=0 manifold is TOTALLY DISCONNECTED under single
swaps and the CONNECTED JOHNSON GRAPH `J(n/2, t/2)` under pair swaps** (`|Q=0| = C(n/2,t/2)` measured
`6, 20, 70, 28`). **Prediction: R117's Majumdar–Papapetrou residue is discharged — the stratum is a
bare set for the natural move and a connected graph for the natural SYMMETRY-PRESERVING move. Expect
this two-move distinction to matter wherever the ground-state manifold is treated as an object.**
Status: DISCHARGED POSITIVELY.

**THE JERRUM–SINCLAIR ROUTE DIES AT THE ESTIMATOR, NOT THE MIXING** — relative variance
`E[N²]/E[N]² − 1` against R85's condensation and R112's measured zero-against-thousands. **Prediction:
no improvement in mixing analysis helps, because the failure is in the second moment. Any future
sampling-based attack should be priced against `E[N²]/E[N]²` before its chain is designed.**
Status: KILLED.

**AND THE HEADLINE — PROVING IT WORKS WOULD DISPROVE `harith`.** An FPRAS proof *is* a concentration
result, and R85 banked that concentration disproves `harith`. **Prediction: the only genuine candidate
attack in this queue is a candidate REFUTATION strategy, not a proof strategy. Any future algorithmic
route that would certify the count should be checked for this inversion first — if it needs
concentration, it is pointed at the conjecture's falsity, not its truth.** Status: HEADLINE.

**THE NATURAL-PROOFS FENCE DOES NOT FIRE**, and the non-firing is informative: R74/R80 is about
circuit lower bounds, an FPRAS is an algorithm — this route hits the **second-moment** wall instead.
**Prediction: the negative ledger will accumulate distinct walls that get conflated; naming which
wall fires is as important as recording that one did.** Status: NEG (different wall).

**UNRUH DIES EVEN WITH THE LAYER, on a SECOND precondition (no horizon).** **Prediction: the
conditional-parking device works and should be reused — a parked item costs one line, becomes posable
automatically when its precondition arrives, and resolves at zero extra cost.** Status: KILLED,
device vindicated.

**OPEN:** automaton/AIR dynamics not adjudicated; the "does Q decrease under the fold" question is
**ill-posed** (the fold changes the ambient group, so the two `Q`s live on different spaces).
Status: OPEN + ILL-POSED.

---

## R125 (task #188, the crystal xi, 2026-07-31) — a composition, a parity fence, and the totals/split diagnostic at 4-for-4

**THEOREM A VERIFIES EXACTLY BUT IS A COMPOSITION OF BANKED PIECES** — the comb transform *is* #158's
Bragg factorization. **Prediction: the section's own kill-test (c) was right, and this is the general
shape for "proof programs" built on a rich banked base — the theorem will usually already be there
and the READING will be the new content. Cite, don't mint.** Status: LENS (xi-reading new).

**AND THE CHECK SURFACED A FENCE THE SECTION MISSED: the self-dual shell exists ONLY FOR EVEN `v`**
(`v=3,5` none; `v=4,6` one). **Prediction: "the critical line is the tower's half-height" is right,
but "the critical line is a shell" holds only half the time — a genuine disanalogy with the
archimedean case, where `Re s = 1/2` is always a line. Any type-level statement must carry the parity
hypothesis, and any Hilbert–Pólya construction inherits it (at odd `v` there is no shell for the
operator to live on).** Status: CORRECTED.

**THEOREM B IS BORROWED, NOT RE-PROVED** — I verified only the final arithmetic step. **Prediction:
recording which steps were actually checked, versus which were quoted, will matter more as rounds
build on each other; "verified" should always name its scope.** Status: SCOPED.

**THE TOTALS/SPLIT PLACEMENT IS THE ROUND'S RESULT, AND IT IS NOW 4-FOR-4.** Critical-line statements
are **total**-type (magnitude of a complete sum, Parseval-grade); `harith` is **split**-type.
Instances: (i) `|G| = √p` provable; (ii) R121's optical theorem blind; (iii) R116's connected
correlators absent while totals stay fixed; (iv) R123's boson–fermion thread re-deriving only the
identity-type easy direction. **Prediction: this diagnostic will keep sorting the corpus — expect
every provable statement about the crystal to be total-type and every open one to be split-type, and
use it as a triage before investing in any new attack. RH-in-the-crystal is provable and `harith` is
open FOR THIS REASON.** Status: UNIFY, 4/4.

**THE ARCHIMEDEAN FENCE, mandatory and operative.** Sayable: *the crystal's xi-symmetry and critical
line are theorems, in the Weil–Deligne function-field lineage.* Not sayable: *proves / approaches /
is progress toward / suggests a route to* the archimedean RH. R98's Brauer–Siegel lesson generalizes
to **no inheritance in either direction**. **Prediction: this is the highest-risk fence in the corpus
for being dropped in summary — it must travel with every quotation.** Status: ENFORCED.

**FORMALIZER OFFER, honest:** Theorem A is a **short corollary file** over already-checked material
(#53, #67, #158), not a new theorem; Theorem B over `ZMod` would be a port. **Prediction: offering it
as a corollary is fine; presenting either as new mathematics would be the overfit.** Status: OFFERED
with scope.

---

## R126 (task #189, the protected index, 2026-07-31) — no, twice over, and the third independent no-shortcut wall

**AN INDEX IS A TOTAL — so R97/R98 answers the question in one line, and the diagnostic is now
5-for-5.** A deformation-invariant weighted count is by construction a sum over the whole space;
that is *what makes it invariant*. **Prediction: the totals/split diagnostic is now reliable enough
to be run FIRST on any proposed attack — if the proposed object is a total, it cannot decide
`harith`, and no amount of cleverness in its construction changes that.** Status: KILLED (arg 1).

**AND PROTECTION IS EXACTLY WHAT MAKES IT BLIND.** If `I` is ε-invariant and sensitive to the
sporadic sector, invariance forces `I` constant along a path the ε-family *measurably* traverses from
sporadic-rich to sporadic-free — contradiction. **Prediction: not "none has been found" but NONE CAN
EXIST. This is the classical "an index cannot see states that can be lifted", instantiated exactly —
and it should be the first thing checked whenever a deformation-invariant quantity is proposed:
does the deformation destroy the thing you want to detect?** Status: KILLED (arg 2, independent).

**THREE CANDIDATES, THREE DISTINCT BANKED REASONS** — powder averages are orbit-*totals*; orbit
bookkeeping is 39 bits against `~n`; σ-parity sums are spectral (R93/R106). **Prediction: when every
candidate in a class fails for a *different* already-ledgered reason, the class is closed rather than
under-explored — that pattern is the signature of a real wall rather than a gap.** Status: ×3.

**THE PHENOMENON IS PRESENT IN ITS COUNTING HALF AND ABSENT IN ITS BRIDGING HALF.** Family A counts
the closed-shell stratum exactly — the *same* stratum SV counts — but SV's theorem joins **two
independently defined quantities** and **we have only one side**; nothing plays the role of the area.
**Prediction: the missing structure is "a second, independently defined quantity to agree with", and
this is the third and cleanest statement of the one-sidedness R113 and R117 recorded as VOCAB. Expect
every future BPS-flavoured import to fail at exactly this joint.** Status: NATIVE (half) + ABSENT
(half, structure named).

**THIRD INDEPENDENT NO-SHORTCUT RESULT.** R111 closed quotient-by-symmetry; R124 closed
sampling/FPRAS at the estimator (with the inversion that a proof would *disprove* `harith`); R126
closes deformation-invariant counting. **Prediction: three shortcut classes, three independent walls
— symmetry, second moment, totals/split. A fourth proposed shortcut should be classified against
these three before it is developed; if it falls in none of them, that itself is the interesting
datum.** Status: NEG, sharp form banked.

**SCOPE, stated:** argument 1 carries no extra hypothesis; argument 2 is a theorem **given** the
measured ε-connectivity, which is assumed at the prize. **Prediction: an index invariant under Galois
and AGL but NOT under the ε-family would escape argument 2 — and would still die on argument 1.**
Status: SCOPED.

---

## R127 (task #190, hole-in-the-screen, 2026-07-31) — the spectrum measured, and the counting law fires a third time

**THE HOLE-MASS SPECTRUM IS MEASURED, and the maximal hole IS the closed-shell family at every cell**
(`Λ_max = 4` at `t=4`, `6` at `t=8`, always the single syndrome-zero fibre). So R63's `Λ_max` **is**
the family-A count and `mouths = |A| − 1`. **Prediction: `Λ_max` will remain the family-A count at
every cell, because the forced family is the only construction guaranteed to collide — any cell where
`Λ_max` exceeds `|A|` contains a sporadic and is sub-threshold.** Status: MEASURED.

**IT IS BIMODAL — but structurally, not thermodynamically.** Two populations: **one maximal forced
hole** and **a gas of size-2 holes hiding exactly 1 bit each** (408 at `t=8, q=3, p=97`, total hidden
`410.58 = 408·1 + log₂6` exactly). **Prediction: the registered reading (that the `k=3–4` bimodality
window would appear here as phase coexistence) is WRONG — the spectrum re-derives the crystal/gas
split instead. Expect hole-language restatements to keep reproducing banked splits rather than
revealing new ones.** Status: CORRECTED.

**AND IT COLLAPSES WITH `p` TO A STABLE FLOOR** — `4321` holes at `p=17` against `409` at both `p=97`
and `p=193`, identical spectra an octave apart. **Prediction: two primes giving identical spectra is
the signature of the structural floor; anything above it is accidental pairs (R114, R123).**
Status: CONFIRMED.

**R63 PRE-EMPTS THE DEFINITIONS: the `log₂` hole size is a UNITS CHANGE on a banked object.**
`mouths = Λ_max − 1`; the minimal hole hiding "1 bit" is `log₂2`. **Prediction: the new content is the
DISTRIBUTION, which R63 did not measure — reformulations of banked objects should be mined for what
they make measurable, not for what they redefine.** Status: PRIOR.

**THE COUNTING LAW FIRES, THIRD CONSECUTIVE TIME.** "No wormholes at the prize" reduces to
fibre-transitivity, so it is banked as a **lens on family B, not a fourth member** — family B stays at
three. **Prediction: the law is now reliable enough that any new one-sentence phrasing of `harith`
should be assumed a lens until an inequivalence is proved.** Status: LENS.

**WHERE HOLES LIVE: both halves confirmed.** AGL orbit **no** (39 bits, a rounding error);
energy/disorder ladder **yes**, with R115's far-edge inversion as measured confirmation. Phenomenon
line: **holes concentrate where information density is highest and the vacuum's neighbourhood is
measured hole-free** — the crystal's "collapse needs matter". **MANDATORY FENCE: `d` is undefined at
the prize, so this is SUB-THRESHOLD-ONLY.** **Prediction: this fence is the most likely to be dropped
in any retelling, because the phenomenon line is quotable and the fence is not.** Status: CONFIRMED +
FENCED.

**AND THE VACUUM'S EMPTINESS IS NOW MEASURED TWICE** — radially (R115) and spectrally (the family-A
fibre is the unique maximal hole and the only one surviving to large `p`). **Prediction: independent
confirmation from two different observables is the strongest form available in this programme; look
for it before treating any phenomenon line as established.** Status: DOUBLE-CONFIRMED.

---

## R128 (task #191, natural phenomena from first principles, 2026-07-31) — 5 of 7, one refutation, one exact intertwining

**FIVE OF SEVEN SURVIVE (two partially), ONE REFUTED, ONE DOWNGRADED.** **Prediction: the two failures
are the two that made the STRONGEST claims — a universal quadratic-observation rule and a complete
two-type constant classification. Expect over-general accounts to fail first; scope is the binding
constraint, not mechanism.** Status: SCORED 5/7.

**B5 IS REFUTED ON ITS OWN CRITERION: `√2 = ζ₈ + ζ₈^{-1}` is an algebraic irrational with no `π`, and
`ζ₈` sits INSIDE the fold tower at `v ≥ 3`.** `|G| = √p` (R125) is a second instance. **Prediction:
the repair is a TRICHOTOMY — rational everywhere / algebraic at split places / transcendental with no
finite-place avatar — and it is R133's to bank. The middle class was the omission, and it is a
bookkeeping gap rather than a physics one.** Status: REFUTED, repair registered.

**B3's STRONG FORM IS REFUTED BY R113 — the band reads AMPLITUDES.** The honest form is the section's
own anticipated inversion: **`harith`'s probe is the exception, amplitude-reading at finite-place
cost**. **Prediction: this is exactly why R103 measured homometry and fibre-equivalence INCOMPARABLE —
they sit on the two sides of the quadratic/linear divide. Any future "observation is quadratic" claim
must exempt the band.** Status: DOWNGRADED, inversion kept.

**B7's KILL-TEST RETURNED BETTER THAN EITHER OFFERED ANSWER: folding and conditioning DO NOT COMMUTE
AND INTERTWINE EXACTLY** — `σ_{n/2}(fold c)_r = σ_n(c)_{2r}`, verified on 704,072 pairs. **Prediction:
the fold destroys every ODD row, and R123 banked that `harith`'s binding constraint lives on the odd
rows — SO THE THERMODYNAMIC ARROW ERASES EXACTLY WHAT THE EPISTEMIC ARROW NEEDS. That composition is
the round's best new sentence and should be tested for further consequences.** Status: CONFIRMED with
exact content.

**B2's KILL-TEST PASSES: nothing banked requires irreducible chance.** The annealed ensemble is a
modelling choice; the ε-family's RNG is a sampling choice; R48's Born-gap closure *composes*.
**Prediction: "no intrinsic randomness" is falsifiable within the model and will stay true — any
future claim needing irreducible chance should be treated as a modelling artifact until proved
otherwise.** Status: CONFIRMED.

**C1 IS THE SIXTH INSTANCE OF THE TOTALS/SPLIT DIAGNOSTIC**, and its formulation is the sharpest yet:
**Noether's crystal avatar comes with a built-in limitation theorem** — symmetry gives exactly the
quantities that cannot decide sector questions. **Prediction: this is why every physics import whose
engine is a conservation law has landed harmless, four separate times this session. Run the diagnostic
on any import's ENGINE before adjudicating its content.** Status: CONFIRMED 6/6.

**TWO KILL-TESTS RECORDED AS UNRUN** (B1's eight-operation audit; B6's R50 dictionary row-audit).
**Prediction: both are cheap and both would settle their accounts outright — worth a builder task
rather than a reasoning round.** Status: PARTIAL ×2.

---

## R129 (task #192, e and Euler's identity, 2026-07-31) — the fold's kernel verified, and the thermodynamic `e` dissolves into a units choice

**§1 VERIFIES EXACTLY: the kernel of squaring on `μ_{2^k}` is `{1,−1}` at EVERY level** (computed
`k = 1..8`), so Euler's identity names the one element the fold kills universally — and `{1,−1}`
multiplicatively **is** R114's minimal rung `{0, n/2}` additively. **Prediction: Euler's identity is
the fold tower's terminal nontrivial constant, and the level attributions (parity → `i` → `ζ₈`) are
confirmed — with R128 supplying level 3 independently from the constants side.** Status: CONFIRMED.

**§2's BOLTZMANN INVERSION IS EXACT** — `B/(m−B) = e^{−n/T}`, one line, holding at the prize to
`0.0086–0.096%` by R113's measured off-symmetric error. Status: CONFIRMED.

**BUT THE SHARP FINDING IS THAT THIS `e` IS A UNITS CHOICE.** `T_nats/T_bits = 1/ln 2` **exactly** at
every `B`; in bits the formula has no `e` and the factor is `2^{−n/T}`. **Prediction: the crystal's
own base is 2 and `ln 2` is the exchange rate — the section's summary is right and its §2 headline
overstates it. Any future "`e` is derived here" claim should be tested by rewriting in bits.**
Status: SHARPENED.

**AND §2's `e` IS NOT §3's `e`.** Stirling's `e` is base-independent and survives the rewrite; the
nats `e` does not. **Prediction: these two must never be merged — one is removable, the other is
structural bookkeeping for unordered selection.** Status: DISTINGUISHED.

**§4's DICHOTOMY INHERITS R128's REFUTATION** (`√2` is substrate-side, irrational, no `π`, no `e`) —
what survives is the sound rendering-only argument for `e` (no derivative operator ⟹ no tangent
direction at the identity) and the characterization of the trichotomy's **third** class as
`(π,e)`-laden. **Prediction: R133's trichotomy is the repair, and §4's contribution is the third
class's description, not the classification.** Status: SPLIT.

**AND §4's OWN KILL-TEST IS ANSWERED: no banked substrate constant involves `e`.** The `ln` in `T(B)`
is thermodynamic-layer (R113/R118/R124) and removable anyway. **Prediction: the ℂ-quarantine holds,
with the LAYERING doing the work — substrate / thermodynamic layer / rendering is the right
three-way split, and constants should be placed by layer before being classified by type.**
Status: CONFIRMED, no counterexample.

**REGISTERED FORWARD FOR R133: the five Plato items**, with the two failures stated plainly (no space
for solids to be assembled in; interconversion is an event and needs R124's layer) and the
own-knowledge attribution flagged. Status: REGISTERED.

---

## R130 (task #193, the Basel round, 2026-07-31) — the finite sum annihilates, and the trichotomy must be rebuilt on provenance

**THE FINITE BASEL SUM VANISHES: `Σ_{x∈𝔽_p*} x^{-2} = 0` for every `p > 3`** (measured at nine
primes; `p = 2, 3` the only exceptions, and admissibility forces `p ≥ 5`), with the `μ_n` version
equal to `n` exactly when `n | 2` and zero at every admissible `n = 2^v, v ≥ 2`. **Prediction: at the
finite place, exact orthogonality does not simplify archimedean answers — it ANNIHILATES them. Expect
this pattern for every "famous constant" sum: the finite avatar is 0 or a small rational, never a
scaled copy.** Status: THEOREM, one line each.

**THE ROUND'S REAL PRODUCT IS A CORRECTION BEFORE R133 BANKS THE TRICHOTOMY.** The scan sources
`ζ(3)` as *"irrational, but not known whether transcendental"* and names `γ`, **not known irrational
at all** — so **algebraic nature is UNDECIDED for constants the classification must sort**.
**Prediction: classify by PROVENANCE, not algebraic type — finite-place-and-Galois-fixed / substrate
cyclotomy at split places / archimedean limit only. Under provenance `γ` and `ζ(3)` are class 3
immediately and their transcendence never has to be settled. PROVENANCE IS ALWAYS DETERMINABLE;
ALGEBRAIC TYPE IS NOT.** Status: CORRECTION, registered for R133.

**AND THE SCAN'S TEXTURE FINDING INDEPENDENTLY SUPPORTS IT** — the wild organizes by
convergence/divergence, with rationality labels ad hoc and no systematic taxonomy. **Prediction: the
algebraic axis is THIS programme's own framing, which is exactly why it must rest on something the
programme can always determine.** Status: CONFIRMED.

**ATTRIBUTION FLAGGED ON THREE ITEMS** — `ζ(4) = π⁴/90` and `6/π²` are **confirmed absent** from the
page, so the `90`-contrast and the coprimality item are own-knowledge. **Prediction: the
no-numerology fence is easiest to hold when the source is absent — record the absence and the
temptation dies with it.** Status: FLAGGED.

**`Σ1/k! = e` IS THE NON-REMOVABLE `e`** (Stirling-adjacent), not R129's nats-convention one.
**Prediction: R129's two-`e` distinction will keep doing work; every new `e` sighting should be
sorted into removable-by-units vs structural before being placed.** Status: CONSISTENT.

---

## R131 (task #194, the universe-prime function, 2026-07-31) — the multiplier is derived; the universe instance is NOT tuned

**`F(408) = 3·2^408+1` EXACTLY.** `c=1` dies in one line (`257 | 2^408+1`, remainder checked `0`),
depth-exactness forces `c` odd, so `c=3` is next and R53 certified it prime. **Prediction: the
multiplier is DERIVED and the instance's free data drops from `(c,v)` to `v` alone — a real
reduction, and ALL of it. Nothing here touches why `v = 408`.** Status: VERIFIED.

**`F` IS THE FUNCTION THE CORPUS ALREADY USED** — `F(20) = 7340033` is R95's banked number.
**Prediction: naming an existing selection is worth doing, but it is a naming; expect no new leverage
from `F` itself.** Status: CONSISTENT. **And `F` is NOT monotone** (`F(3)=41 > F(4)=17`) — the
`v`-exact condition is what breaks it, and it is the right condition.

**THE OFF-TUNING CHECK IS THE BETTER FINDING: no knife-edge can exist over `p*`.** Bit length
`410 = 2·205`, `205` odd, so `log₂p*` is not a 2-power. **Prediction: the two banked instances are
selected by TWO DIFFERENT AND INCOMPATIBLE RULES — prize TUNED (`q·log₂p = n` exactly, forcing three
of R76's four halves), universe MINIMAL (least prime at its depth). They share only the `(G,R,H)`
type.** Status: MEASURED.

**AND THAT SHARPENS R122's SPLIT RATHER THAN SOFTENING IT.** Whatever makes the prize special is
absent from `p*` **by arithmetic, not omission**. **Prediction: this is the first STRUCTURAL (rather
than evidential) constraint the corpus has on the A0 hinge, and it points AGAINST reading the
cosmological instance as the same kind of object as the prize.** Status: CONFIRMED.

**MINIMALITY IS AN AESTHETIC, NOT A DERIVATION** — accepted as a stipulation making `F` well defined.
**Prediction: "the universe uses `F`" is exactly the A0-grade assumption R66 found unsupported; the
derivation of `c` is real, the principle that picks it is chosen.** Status: FENCED.
