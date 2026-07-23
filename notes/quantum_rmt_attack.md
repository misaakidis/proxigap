# The quantum / random-matrix attack on C1: does GUE-statistics or QECC-structure reach the QUENCHED worst-case?

*2026-07-23, mathematical-physics depth agent. Charge: attack C1 (arithmetic self-averaging, the
campaign's central open conjecture) via two QUANTUM sub-angles — (1) random-matrix / quantum-chaos
statistics of the character sums, (2) quantum-information / QECC structure of our AME/perfect-tensor
codes — each adjudicated against the SAME crux: does it reach the QUENCHED (worst-case-over-generators/
primes) bound `Λ_max = poly(n)`, or does it stall at the ANNEALED (typical) bound like the moment
routes? A different quantum angle from MIPT (which is analogy-only, `mipt_self_averaging_probe.md`).
Sources read at source this session: Tracy–Widom typical-vs-large-deviation structure, quantum
Singleton / AME↔MDS, Katz–Sarnak monodromy↔RMT. Corpus anchors: `FLAGSHIP_PROOF_LEDGER.md` §6,
`self_averaging_synthesis_2026-07-23.md`, `rem_extreme_value.md`, `c1_replica_overlap_self_averaging.md`,
`ads_cft_connection.md`, `STATE.md`. Tags per `RESEARCH_METHODOLOGY.md` §3; PUN GUARD (§5) applied hard.*

**Tag legend.** `[THM]` proved · `[MEASURED]` numeric/exact-DP evidence · `[VERIFIED src]` confirmed
against primary literature this session · `[GROUNDED]` rests on a corpus theorem/measurement ·
`[ANALOGY]` real structural parallel, no mechanism · `[PUN]` shared word not shared mechanism ·
`[DERIV]` exact algebra · `[OBSTRUCTION]` neutral structural lemma (a fact about the object) · `[OPEN]`.

---

## 0. VERDICT — read first

> **NEITHER quantum angle reaches the QUENCHED worst-case bound. Both stall at the same ANNEALED wall
> the moment routes hit — and for the SAME reason, now stated in random-matrix language.** This is an
> **[OBSTRUCTION]** (a clean structural lemma), not an advance and not a counterexample.
>
> **Sub-angle 1 (RMT).** The measured signature `P(ξ)/√s → complex Gaussian, kurtosis 0`
> (`STATE.md` line 26; `smooth_prize_composition.md` §; `M_4→2`, `live_routes_B2.md`) is a **bounded-
> moment / bulk-law** statement = the ANNEALED statistics of a TYPICAL character sum. Reaching
> `Λ_max = max_z G(z)` (an `L^∞` / extreme-value functional) from it requires **either** all-order
> uniform moment control (= the `(V)` / big-monodromy conjecture, which by Katz–Sarnak IS the RMT
> content, and which is `[OPEN]` and provably **as-hard-as-C1**, `self_averaging_synthesis` §T3),
> **or** a genuine extreme-value tail bound. The one RMT-specific hope — that the Tracy–Widom /
> GUE **extreme-value tail** is a worst-case statement that transfers — **FAILS on inspection**:
> (a) Tracy–Widom is itself the **TYPICAL fluctuation** of the largest eigenvalue (scale `N^{−2/3}`),
> **annealed over the ensemble**; the worst-case-over-primes spike is the **right LARGE-DEVIATION
> tail**, a *separate rate function* the Gaussian/TW bulk law does **not** control `[VERIFIED src]`;
> (b) the worst case is measured to sit on **deterministic algebraic strata** — the `z=0` fixed point
> and the sporadic-orbit count `N_sp` (a Chebotarev splitting count of a 0-dimensional scheme) — which
> a random-matrix ensemble / union-bound is **structurally blind to** ("a union bound over cells cannot
> see `z=0`", `rem_extreme_value.md` §5) `[MEASURED]`. **RMT buys the bulk (already-owned annealed
> mean) and nothing past it. Verdict: ANNEALED. [OBSTRUCTION]**
>
> **Sub-angle 2 (QECC/AME).** Our RS codes DO construct the AME/perfect-tensor states of holographic
> QECC `[VERIFIED src, `ads_cft_connection.md`]`. But the property the QECC structure certifies is the
> **quantum Singleton bound** (Knill–Laflamme / Rains), i.e. the **distance** `d = n−k+1` = optimal
> **erasure** correction = the **unique-decoding** radius. `Λ_max` is a **list-decoding (error)**
> quantity **past Johnson** — precisely the regime the AME/holographic construction *does not touch*
> (`ads_cft_connection.md`: erasure ≠ error; RT↔`Λ_max` is `[NUMEROLOGY]`; wedge-ghosts `[NO-BRIDGE]`).
> The quantum Singleton bound is **the classical Singleton/MDS distance dressed quantum** — the same
> content we already own — and gives **no independent bound on `Λ_max`**. The "holographic RT/min-cut =
> list-size" correspondence flagged in the charge is corpus-**REFUTED** (min-cut counts cut legs =
> erasure/geometry; `Λ_max` counts codewords in a Hamming ball = error/combinatorics; no map).
> **Verdict: SAME MDS/Singleton content, does not even engage the quenched list regime. [OBSTRUCTION]**
>
> **One-line adjudication:** *A GUE/Gaussian bulk law and a quantum-Singleton distance bound are both
> TYPICAL/erasure statements; the quenched worst-case `Λ_max` past Johnson is a large-deviation /
> list-decoding object that lives outside both — the RMT ensemble cannot see the algebraic spike, and
> the QECC bound stops at unique decoding. Same `one-factor-log-n` wall as the moments, relabelled.*

---

## 1. The exact object and the two annealed→quenched gaps

Fix notation (`FLAGSHIP §6`, `rem_extreme_value.md` §1, `STATE.md`):
- `G(z) = #{M ⊆ μ_n, |M|=m : (Σx, Σx²,…) = z}` the syndrome-fibre count; `Λ_max = max_z G(z)`.
- The frequency-side character sum `P(ξ) = Σ_{a∈μ_s} ψ(ξ·(a,a²,…,a^w))`. The fibre counts are the
  Fourier side of `|P|²`: the `k`-th moment `R_k = (1/p^w) Σ_ξ |P(ξ)|^{2k}` is the degree-`k`
  Vinogradov/collision count, and `Λ_max = ℓ_∞` of the fibre counts (`STATE.md` line 27–28). `[DERIV]`

So `Λ_max` is the `L^∞` of a landscape whose `L^{2k}` norms are the moments `R_k`. Two distinct
"typical → worst" gaps sit between the measured RMT law and C1, and **both** are annealed→quenched:

1. **`L^{2k} → L^∞` (within a fixed prime).** The Gaussian equidistribution controls all *fixed*
   moments `R_k`; `Λ_max` is the max over `z`. Going moment→max needs order `k* = log(p^w)/log(Λ_max/A)`,
   which **`→ ∞` exactly in the deep-constant-gap regime `A ≲ 1`** that C1 lives in
   (`rem_extreme_value.md` §4.2: `k* > 128` and still `3.7%` short at `k=64` when `A ≲ 1`). `[MEASURED]`
2. **typical prime → worst prime (C1 proper).** The Gaussian law is measured for *typical* `p`; C1 is
   the worst-case over the prime ensemble. `[GROUNDED]`

RMT addresses gap 1 (the shape of a single sum's landscape); C1 is gap 2. The charge's crux — quenched
vs annealed — is whether the RMT machinery crosses *either* gap. It crosses **neither**.

---

## 2. Sub-angle 1 — RANDOM-MATRIX STATISTICS

### 2.1 What the measured GUE fingerprint actually is [MEASURED + GROUNDED]

The corpus's RMT signature is precise and machine-measured:
`R_3 = 6s³ ⟺ |P(ξ)|/√s → complex Gaussian` (because `E|Z|^6 = 3! = 6`), and `M_4(P) → 2` exactly
(`smooth_prize_composition.md` §; `live_routes_B2.md`; `STATE.md` line 26; `targetE_central_moment_
reduction.md`). **This is a bulk / bounded-moment law**: it pins the *typical* value distribution of
the character-sum family `{P(ξ)}` to a complex Gaussian, matching moments through (measured) order ~4.
It is the finite-field **Sato–Tate / Katz–Sarnak** statement: by Katz–Sarnak (*Random Matrices,
Frobenius Eigenvalues, and Monodromy*, AMS Colloq. 45, 1999) a **big monodromy group controls the
distribution of Frobenius eigenvalues = the random-matrix statistics** `[VERIFIED src]`. **So "the
character sums have GUE-like statistics" IS the monodromy statement — the RMT route and the corpus's
big-monodromy Layer-2 route are the same object, not two.** `[GROUNDED: c1_replica_overlap §4 —
"big-monodromy = simultaneous control of all joint trace moments (Deligne/Katz–Sarnak)"]`

### 2.2 The moment-to-max gap: bounded Gaussian = annealed, all-order = as-hard-as-C1 [THM, negative]

Pin exactly what the Gaussian law buys, per the charge:
- **A Gaussian/GUE law controlled to FIXED order `k` bounds `R_k`**, hence bounds the `L^{2k}` norm,
  hence gives `Λ_max ≤ B_k = A + (p^w R_k)^{1/k}`. Measured: usable (`B_k/Λ_max → 1`) **only when
  `A ≫ 1`** (the already-known regime); **useless when `A ≲ 1`** (`B_2/Λ_max = 17–21`,
  `rem_extreme_value.md` §4.2). `[MEASURED]`
- **Reaching `Λ_max` = poly(n) needs the FULL (all-order, uniform) equidistribution** — the `(V)`
  conjecture `R_k ≤ poly(D_k + N_k)` for all `k` = joint independence / maximal monodromy
  (`STATE.md` line 24–25). By `self_averaging_synthesis` §T3 / `STATUS_high_degree §T3`, controlling
  the sub-Poisson MGF to the Chernoff-optimal `s* = Θ(n log q)` **IS `r = Ω(n)`-order moment control =
  the full worst case.** So "use the Gaussian law to bound the max" is, at the order that matters, **as
  hard as C1 itself**, not a reduction. `[THM, negative — the moment wall, verified at source in §T3]`

**This is the same wall the moment routes hit.** The Gaussian law relabels it ("GUE statistics")
without moving it: bounded moments = annealed; all-order = C1.

### 2.3 The RMT-specific hope: does the Tracy–Widom EXTREME-VALUE tail transfer? — NO [VERIFIED src]

The charge asks the sharp question the moment framing does not: the **Tracy–Widom / extreme-value tail
of a GUE ensemble IS a worst-case statement** (it is about the *largest* eigenvalue) — does *that*
transfer to `max_z G` where fixed moments do not? Verified at source, the answer is **no**, for two
independent reasons.

**(a) Tracy–Widom is itself ANNEALED-over-disorder; the relevant worst case is its right
large-deviation tail, which the Gaussian/TW bulk does NOT control. [VERIFIED src]**
The largest-eigenvalue density has a **central Tracy–Widom part describing the TYPICAL fluctuations**
(scale `N^{−2/3}`), **flanked by two large-deviation tails describing extremely rare fluctuations**
(verified this session: "the Tracy–Widom distribution describes the *typical* fluctuations… the large
deviation tails are associated to *extremely rare* fluctuations"; the **right** tail = "a single
eigenvalue appearing far to the right," needing *no* bulk rearrangement). Mapping to our problem:
- `Λ_max` ↔ the extreme value (largest "eigenvalue") of the character-sum landscape.
- **Tracy–Widom's law describes the TYPICAL such extreme — i.e. the typical `Λ_max` over the prime
  ensemble. That is exactly the ANNEALED prediction C1 already owns.**
- **The QUENCHED worst-case — a specific prime where `Λ_max` spikes anomalously high — is the RIGHT
  LARGE-DEVIATION TAIL**, governed by a *separate rate function* (an "instanton", per the extreme-value
  literature) that the Gaussian bulk / Tracy–Widom central law says **nothing** about. `[VERIFIED src]`

So the extreme-value theory of GUE does **not** give a worst-case bound that transfers: its worst-case
statement is *the typical value of the max*, and the atypical spike — the glass — is precisely the
un-foreclosed right tail. **The finite-scale error is not merely "too weak"; the object TW controls is
the wrong one (typical extreme, not worst-case extreme).** `[VERIFIED src + DERIV]` This is the RMT
translation of the corpus's `mean→max` diagnosis: `Λ_max = max_z G` is an **extremal / order-parameter**
functional, the arithmetic analogue of the spin-glass `P(q)` that is *designed not to self-average*
(`c1_replica_overlap §3`, `self_averaging_gate`). RMT does not supply a new tool here; the extreme-value
tail it offers is the large-deviation object, not the typical law that is measured.

**(b) The worst case lives on DETERMINISTIC ALGEBRAIC STRATA the RMT ensemble cannot see. [MEASURED —
the decisive structural obstruction]**
`rem_extreme_value.md` (44 exact cases, `n ≤ 64`, `w=2`) establishes that the generic landscape *is*
short-range/independent (RMT-applicable) and its generic tail above `3·max(A, Λ₀)` is **empirically
EMPTY** (18/18 cases) — so **the RMT/EV picture cleanly controls the annealed bulk**. But the actual
`Λ_max` is carried by two **non-random-matrix** objects:
- the **`z=0` fixed point** (the `μ_n`-symmetry point), a **deterministic char-0 coset count**
  `Λ₀ = C(n/4, m/4)` plus sporadic orbits — an outlier up to `10.9 σ` that "the independent model
  misses by up to 4.5 orders of magnitude"; **"a union bound over cells cannot see `z=0`; any EV proof
  must treat it as a separate algebraic term"** (`rem_extreme_value.md` §0, §4.3, §5). `[MEASURED + THM
  for the char-0 count]`
- the **sporadic-orbit count `N_sp`** entering `G(0) = Λ₀ + Σ_{sporadic O} |O|`, where whether a
  sporadic orbit exists at a given `p` is a **Chebotarev-type splitting condition** on `F_p`-points of an
  explicit 0-dimensional scheme (`rem_extreme_value.md` §10.2) — an *arithmetic* jump (`G(0,0)` leaps
  `32 → 160` with no size trend), invisible to any ensemble average. `[MEASURED]`

A random-matrix ensemble is, by construction, blind to a **measure-zero deterministic set** and to a
**Chebotarev point-count**: no Gaussian/GUE statistics of the *bulk* landscape constrain a value pinned
by cyclotomy at one algebraic point. And even for the generic part, **no uniform tail constant exists**
in the data — `σ_gen/√(2 ln N_orb)` ranges `0.62–2.92`, "no uniform constant" (`rem_extreme_value.md`
§8.2) — so the RMT/EV bound is not even rigorous on the bulk it *does* describe; it is measured, not
proved. `[MEASURED]`

### 2.4 Sub-angle 1 verdict: ANNEALED. [OBSTRUCTION]

RMT reaches the **annealed/typical** statistics (the bulk Gaussian = the owned annealed mean) and
**cannot cross to quenched**. The all-order route to `Λ_max` = big monodromy = `(V)` = provably
**as-hard-as-C1** (§2.2); the extreme-value route = Tracy–Widom = **annealed-over-disorder**, its
worst-case content is the *typical* extreme, and the actual worst case is a **large-deviation right tail
plus deterministic algebraic strata** the ensemble is structurally blind to (§2.3). **Same wall as the
moments, in random-matrix vocabulary.** The GUE fingerprint is genuine and is exactly the corpus's
big-monodromy evidence — it is not a *new* lever, and it does not smuggle the quenched result
(PUN-GUARD held: "GUE ⇒ generic/typical" is precisely what it delivers, and typical ≠ worst-case).
`[OBSTRUCTION — neutral structural lemma]`

---

## 3. Sub-angle 2 — QUANTUM-INFORMATION / QECC (AME / perfect tensors)

### 3.1 The bridge is real but carries the ERASURE property, in the UNIQUE-DECODING regime [VERIFIED src]

Our RS/MDS codes construct the **perfect tensors = absolutely maximally entangled (AME) states** that
tile holographic QECC (HaPPY), `[VERIFIED src, `ads_cft_connection.md` §2(a)]`. This session's source
check confirms the QECC content precisely: **AME states ⟺ 1-dimensional quantum-MDS codes, saturating
the quantum Singleton bound** (Knill–Laflamme; Rains), and the property is **erasure correction** —
recovery of an intact logical operator from a large-enough region `[VERIFIED src: Huber et al.;
Raissi et al.; the AME↔q-MDS↔quantum-Singleton chain]`.

The load-bearing fact: **the quantum Singleton bound is a DISTANCE bound.** It certifies
`d = n − k + 1` (the MDS/maximum-distance property), hence the **unique-decoding radius** `(1−ρ)/2` and
the erasure threshold. `Λ_max` is a **list-decoding (error) quantity PAST Johnson** — strictly beyond
unique decoding. `[VERIFIED src + GROUNDED]`

### 3.2 The quantum bound gives no independent handle on `Λ_max` — same MDS content, dressed quantum [OBSTRUCTION]

Test the charge's specific candidates:

| candidate quantum bound | what it certifies | reaches `Λ_max` past Johnson? |
|---|---|---|
| **quantum Singleton / AME** (Knill–Laflamme, Rains) | distance `d = n−k+1` = MDS = **erasure** correction = unique-decoding radius | **No** — it is the classical Singleton/MDS distance we already own; stops at unique decoding `[VERIFIED src]` |
| **perfect-tensor / AME condition** (multiunitarity) | every balanced bipartition maximally entangled = optimal erasure/secret-sharing threshold | **No** — an *erasure* (loss) threshold, not an *error/list* threshold; below it: **inaccessible**, not a list of ghosts (`ads_cft §2(c)`, `[NO-BRIDGE]`) |
| **holographic RT / min-cut = "list size"** (flagged in charge) | von Neumann entropy = # cut tensor legs (geometry/erasure) | **No** — corpus-**REFUTED** as `[NUMEROLOGY]`: RT counts cut legs; `Λ_max` counts codewords in a Hamming ball; no map (`ads_cft §2(b),(d)`) |
| **entanglement-wedge non-uniqueness** | many boundary reps of ONE bulk operator (**redundancy**) | **No** — runs *opposite* to list ghosts (one corrupted word → many messages = **ambiguity**); redundancy ≠ ambiguity (`ads_cft §2(c)`) |

Every quantum-information quantity attached to our codes is an **erasure / distance / redundancy**
object living **within unique decoding** — the exact regime `ads_cft_connection.md` fenced as the
*complementary half* of our subject. C1 is about the code **beyond** that radius. **The QECC structure
gives the MDS distance (already ours, classically) and nothing past Johnson.** There is no
quantum-Singleton-type inequality for list *size* beyond unique decoding — the source check found the
AME/quantum-MDS literature is uniformly about distance/erasure, with **no** list-decoding-past-Johnson
statement. `[VERIFIED src — absence confirmed across the AME/q-MDS sweep]`

PUN-GUARD (§5) audit: the seductive step "our codes ARE holographic QECC, so the recoverability
property bounds `Λ_max`" fails on **erasure ≠ error** — the same category slip `ads_cft_connection.md`
already retracted from `holography_connection.md`. The QECC recoverability is *erasure* recoverability;
`Λ_max` is *error/list* ambiguity. Shared word "recoverability," different object. `[PUN caught]`

### 3.3 Sub-angle 2 verdict: SAME MDS/SINGLETON CONTENT, does not engage the quenched question. [OBSTRUCTION]

The quantum/QECC view supplies the **distance = unique-decoding** guarantee (which the classical MDS
property already gives) and **no independent bound on the list-decoding `Λ_max`**. It does not reach
annealed *or* quenched for C1 — it does not enter the past-Johnson list regime at all. `[OBSTRUCTION]`

---

## 4. Adjudication table — quenched vs annealed, per angle

| angle | mechanism | crosses `L^{2k}→L^∞`? | crosses typical→worst prime? | verdict |
|---|---|---|---|---|
| **1a. Gaussian bulk (kurtosis 0), fixed order** | bounded-moment `B_k` bound | only when `A ≫ 1` (owned) | no | **ANNEALED** `[MEASURED]` |
| **1b. all-order equidistribution = `(V)` / big monodromy** | uniform control of all `R_k` | YES if proved | YES if proved | **= C1 itself** (as-hard-as, `[THM neg]`); `[OPEN]` |
| **1c. Tracy–Widom / GUE extreme-value tail** | largest-eigenvalue law | describes *typical* extreme, not worst | no — worst = right large-dev tail | **ANNEALED** `[VERIFIED src]` |
| **1d. deterministic strata (`z=0`, `N_sp`)** | char-0 count + Chebotarev | n/a — outside the ensemble | no — ensemble is blind to them | **OUT OF SCOPE for RMT** `[MEASURED]` |
| **2. quantum Singleton / AME / RT-min-cut** | distance / erasure | n/a — wrong radius (within unique dec.) | n/a | **SAME MDS content** `[VERIFIED src]` |

**Net:** the only row that would reach quenched is **1b**, and it is **identically the corpus's open
big-monodromy Layer-2 route**, proved **as-hard-as-C1** at the order required. Every genuinely
*quantum-specific* lever (Tracy–Widom extreme value; quantum Singleton / AME / holographic RT) is either
annealed (1c) or the wrong-regime MDS content (2). **No quantum angle reaches the QUENCHED worst-case.**

---

## 5. Honest positives, and why they are not advances

1. **RMT cleanly certifies the annealed bulk and localizes ALL difficulty onto non-RMT objects.**
   `rem_extreme_value.md`: the generic (RMT-applicable) tail above `3·max(A,Λ₀)` is *empty* (18/18), so
   the entire residue is the deterministic `z=0` fixed point + sporadic orbits `N_sp`. This is a
   **useful neutral structural lemma**: it states *why* RMT cannot reach quenched — the worst case is
   not an ensemble draw but a **cyclotomic value at one algebraic point** plus a **Chebotarev
   splitting count**. It sharpens, but does not move, the `mean→max` wall. `[OBSTRUCTION]`
2. **The GUE fingerprint is real evidence FOR big monodromy** (hence soft evidence for C1's *truth*),
   consistent with the corpus's `[MEASURED]` anti-glass inventory. It is not evidence that C1 is
   *provable by RMT* — the provability question is the `(V)`/Layer-2 route, `[OPEN]`, stuck at the
   `√p` wall (`FLAGSHIP §6`, `self_averaging_synthesis`). `[GROUNDED]`
3. **No counterexample.** Nothing here produces a glass instance; the adjudication is a method-class
   boundary (`[FENCE]`, per `c1_replica_overlap §5`): it bounds what RMT/QECC *methods* deliver, and
   implies **no unprovability** of C1. The direct routes (SDP-3, big-monodromy Layer-2) are untouched
   and remain the standing leads.

---

## 6. Source ledger (this session)

| # | claim | tag |
|---|---|---|
| 1 | Measured `P(ξ)/√s → complex Gaussian, kurtosis 0`; `R_3 = 6s³ ⟺` Gaussian; `M_4 → 2` | [MEASURED, GROUNDED: STATE.md, smooth_prize_composition, live_routes_B2] |
| 2 | `Λ_max = ℓ_∞` of fibre counts; `R_k = L^{2k}` moment = degree-`k` Vinogradov count | [DERIV, GROUNDED: STATE.md, rem_extreme_value §1] |
| 3 | moment→max needs `k* → ∞` at `A ≲ 1`; `B_k` useless there | [MEASURED: rem_extreme_value §4.2] |
| 4 | all-order MGF/moment control = `r = Ω(n)` = full worst case (as-hard-as-C1) | [THM, negative: self_averaging_synthesis §T3] |
| 5 | Katz–Sarnak: big monodromy ⟺ random-matrix statistics of Frobenius eigenvalues (RMT route = monodromy route) | [VERIFIED src: Katz–Sarnak AMS Colloq. 45 (1999)] |
| 6 | Tracy–Widom = TYPICAL largest-eigenvalue fluctuation (scale `N^{−2/3}`); flanked by large-deviation tails for rare fluctuations; right tail = separate rate function | [VERIFIED src: Majumdar–Schehr and the largest-eigenvalue large-deviation literature] |
| 7 | worst-case carried by `z=0` (char-0 count, `10.9σ` outlier) + sporadic `N_sp` (Chebotarev); union bound "cannot see z=0"; no uniform Gaussian tail constant (`σ_gen/√(2lnN) ∈ [0.62,2.92]`) | [MEASURED: rem_extreme_value §0,§4.3,§5,§8.2,§10.2] |
| 8 | AME ⟺ 1-dim quantum-MDS, saturating quantum Singleton bound (Knill–Laflamme, Rains); property = erasure/distance | [VERIFIED src: AME↔q-MDS↔quantum-Singleton sweep] |
| 9 | quantum Singleton = distance `n−k+1` = unique-decoding radius; no list-past-Johnson bound in the AME/q-MDS literature | [VERIFIED src + GROUNDED: ads_cft_connection §2] |
| 10 | RT/min-cut ↔ `Λ_max` is NUMEROLOGY; wedge = erasure ≠ list-error; erasure/ambiguity dual not same | [GROUNDED: ads_cft_connection §2(b),(c),(d)] |
| 11 | "query = measurement" / MIPT is analogy-only (distinct probe, not repeated here) | [GROUNDED: mipt_self_averaging_probe] |
| 12 | overall: neither quantum angle reaches quenched; same annealed wall as moments | VERDICT [OBSTRUCTION] |

*No files outside this note written. No Lean touched. No experiments run (this is a literature + corpus
adjudication). C1 status: unchanged, `[OPEN]`. This note records a NEUTRAL structural lemma — the RMT
ensemble is blind to the algebraic worst-case, and the QECC bound stops at unique decoding — not a
"way we failed."*

## Sources (verified at source this session)
- N. Katz, P. Sarnak, *Random Matrices, Frobenius Eigenvalues, and Monodromy*, AMS Colloq. Publ. 45 (1999).
- Tracy–Widom typical-vs-large-deviation structure: Majumdar–Schehr, "A simple derivation of the
  Tracy–Widom distribution…" (arXiv:1102.0738) and the largest-eigenvalue large-deviation / third-order
  phase-transition literature (Edinburgh RMT colloquium summary; "Instantons and Extreme Value
  Statistics of Random Matrices," arXiv:1307.3118).
- Quantum Singleton / AME↔MDS: Huber–Grassl et al. and Raissi et al. lines; "Constructing optimal
  quantum error correcting codes from absolutely maximally entangled states" (arXiv:1701.03359);
  "AME states, quantum-MDS codes, and quantum repeaters" (arXiv:1907.11253).
