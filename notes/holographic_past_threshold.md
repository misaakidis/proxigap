# Past-threshold holography (non-isometric codes, Python's Lunch) vs the past-Johnson list regime — the last holographic corner

*2026-07-23, PUN-GUARDED probe (Opus). Charge: the ONE holographic regime no earlier probe
touched — MODERN PAST-THRESHOLD holography (non-isometric codes, Akers–Engelhardt–Harlow–Penington
arXiv:2207.06536; the Python's Lunch, Brown–Gharibyan–Penington–Susskind arXiv:1912.00228; the
strong Python's Lunch, Engelhardt et al.) — the regime that structurally rhymes with our past-Johnson
band. Adjudicate under the pun guard: does it give a genuine dictionary entry for the LIST regime
(a holographic quantity = "number of valid decodings" = our `Λ`/`N̄`), or is it (i) the erasure
threshold [owned/fenced], (ii) the COMPLEXITY of finding ONE reconstruction [≠ counting], or (iii)
qualitative state-dependence [no count]? Verified at source this session; extends — does not
contradict — `quantum_rmt_attack.md` §3/§6 and `geometry_of_c1_and_physics_verdict.md` §3. NEW file;
touched no parallel-workflow files. Not committed.*

**Tag legend** (per `RESEARCH_METHODOLOGY.md` §3/§5): `[THM]` proved · `[VERIFIED src]` confirmed
against primary literature this session · `[CONJECTURE]` stated as conjecture by its own authors ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[ANALOGY]` real structural parallel, no
mechanism · `[PUN]` shared word, not shared mechanism · `[NO-BRIDGE]` mapping fails on inspection ·
`[OBSTRUCTION]` neutral structural lemma (a fact about the object).

---

## 0. VERDICT — read first

> **EXPORT-ONLY.** Past-threshold holography does **not** give an importable dictionary entry for the
> past-Johnson list regime — the last holographic corner closes the way the other seven faces did.
> The genuine, bankable value runs the OTHER way: **our proved covered-strip / third-radius theorem
> is a rigorous, deterministic toy model of the conjectured isometric → non-isometric progression** —
> a related-work / remark paragraph, tagged `[ANALOGY]` with a proved core on our side.
>
> **(a) DICTIONARY — NO count-analog of `Λ_max`.** The two NEW past-threshold quantities are neither
> the erasure threshold (already owned/fenced) NOR a worst-case count of codewords in a Hamming ball:
> - **Python's Lunch = COMPLEXITY, not counting.** The "bulge" quantity is `exp[½(S_gen[bulge] −
>   S_gen[throat])]` — the **computational complexity** (a Grover-search cost) of *finding ONE*
>   reconstruction behind a non-minimal quantum extremal surface. It is a *complexity-of-computation*
>   statement, and the reconstruction it searches for is essentially **unique** (Grover finds a marked
>   item) — so it is not even a list. Our `N̄` is a **count** (number of valid decodings). **Complexity
>   ≠ counting**, and here also **unique-but-hard ≠ many-and-ambiguous** — the exact pun fault-line the
>   charge flagged, confirmed at source. `[VERIFIED src + PUN caught]`
> - **Non-isometric codes = qualitative state-dependence, no count.** "Non-isometric codes protected
>   by computational complexity" is a physics **framework/soluble model**, not a theorem; it asserts
>   ambiguity/null-states/state-dependence with **no quantitative list size**. The one count-like
>   quantity — `dim(ker V) ~ exp(N_bulk − N_boundary)`, the excess of bulk over boundary **capacity**
>   — is an **erasure/capacity** dimension (information genuinely *absent*), the SAME axis
>   `quantum_rmt §3` already fenced, not an *error/list* count. `[VERIFIED src + OBSTRUCTION]`
>
> **(b) TRANSFER — nothing proven transfers.** Python's Lunch (and strong-PL) are the authors' own
> **`[CONJECTURE]`**; non-isometric codes are a **model/framework**; and the quantitative backbone —
> **random tensor networks** — is **Haar-averaged / replica-trick ANNEALED ensemble** statements. That
> is the identical disorder/admissibility wall (deterministic arithmetic vs random tensor networks)
> that fences the other seven faces (`geometry §3(c)`). No bound on a deterministic worst-case count
> survives the crossing. `[VERIFIED src + GROUNDED]`
>
> **(c) EXPORT — the genuine value.** Our **three-regime** structure on an explicit algebraic code —
> *unique* (below Johnson) / *provably-small list* (the covered strip, `Λ_max = Λ₀ = O(n)`, past
> Johnson, unconditional T1/T4) / *exponential* (at capacity) — is a rigorous instance of the
> conjectured holographic progression *isometric / (Python's-Lunch) intermediate / fully
> non-isometric*. The OUTER two regimes align cleanly (unique↔isometric; capacity-blowup↔non-isometric
> interior); the MIDDLE aligns only as *"past-threshold intermediate,"* NOT on the measured quantity
> (ours = small COUNT; theirs = exponential COMPLEXITY). State it as an ANALOGY with the proved core
> on OUR side. `[ANALOGY, export]`
>
> **(d) One line.** *At the erasure threshold holography gave `min-cut = list-size` numerology
> (refuted); past threshold it gives Python's-Lunch complexity and non-isometry state-dependence —
> a complexity and a capacity-excess, still not our worst-case list count. Import fails on
> "complexity ≠ counting" and "capacity-excess ≠ Hamming-ball list," both conjectural and annealed;
> what survives is the export: our covered-strip theorem is the rigorous deterministic instance of
> their isometric→non-isometric conjecture.*

---

## 1. Why this corner is the structural match — and what earlier probes fenced

`ads_cft_connection.md` and `quantum_rmt_attack.md` §3 fenced **isometric / within-threshold**
holography: our RS/MDS codes ARE the AME/perfect tensors, but the certified property is the
**quantum Singleton = erasure/distance = unique-decoding** radius; `RT/min-cut = list-size` is
**`[NUMEROLOGY]`/REFUTED** (min-cut counts cut legs = erasure/geometry; `Λ_max` counts codewords in
a ball = error/combinatorics); `erasure ≠ error`; `redundancy ≠ ambiguity`. Every quantity there
lives *within unique decoding* — the complementary half of our subject.

Modern **past-threshold** holography is the one regime that structurally rhymes with **past
Johnson**: when the bulk exceeds the boundary capacity the encoding becomes **non-isometric** and
reconstruction becomes state-dependent / ambiguous — *morally* a list, not a unique decode. No
earlier probe (grep-confirmed: `non-isometric`, `python`, `Akers`, `Penington`, `bulge` appear in
**zero** prior notes) touched it. This note closes it. `[GROUNDED: ads_cft §2; quantum_rmt §3]`

---

## 2. At-source status of the two flagship claims (theorem vs conjecture; complexity vs counting)

### 2.1 The Python's Lunch (arXiv:1912.00228; strong-PL, Engelhardt et al.) — COMPLEXITY, CONJECTURE

Verified at source this session (abstract + secondary expositions read):
- **It is a CONJECTURE, by the authors' own word.** Abstract: *"we conjecture a precise formula
  relating the computational hardness of distilling information to geometric properties of the
  wormhole."* `[VERIFIED src]`
- **The quantity is COMPUTATIONAL COMPLEXITY, not a count.** The obstruction is *"an exponentially
  complex Grover search to decode"* the operators behind a **non-minimal quantum extremal surface**;
  the paper *"traces computational difficulty to a geometric obstruction."* This is the **hardness of
  performing the reconstruction**, not the number of reconstructions. A Grover search moreover seeks
  a **marked (essentially unique) item** — the reconstruction *exists and is unique*, it is merely
  exponentially hard to find. `[VERIFIED src]`
- **The "bulge" is an entropy difference between two non-minimal QES.** Complexity `≈ exp[½(S_gen[bulge]
  − S_gen[throat])]` — the Grover √ of the sub-volume being searched. It is a **gap between two
  generalized entropies (areas/4G + bulk entropy)** of a *constricting* wormhole geometry
  (bulge→throat). `[VERIFIED src]`
- **Strong Python's Lunch** (Engelhardt et al.): *"nonminimal QESs are the exclusive source of
  exponential complexity in the holographic dictionary"* — a **strengthening, still a `[CONJECTURE]`**;
  extended to timelike-separated QES / bounces in 2023–2024 follow-ups (`arXiv:2308.16226`), still
  conjectural. `[VERIFIED src]`

**Does "bulge" map to anything of ours?** The charge asked: the Johnson↔capacity gap? the covered
strip? the `log n`? **No — on the pun guard it does not**, because the bulge is a **complexity**, and
none of our three (`log n` gap, covered-strip width, `N̄`) is a complexity: `N̄`/`Λ_max` is a **count**,
the covered strip is a **radius interval**, `log n` is a **mean→max deficit of a count**. Mapping
bulge→(any of these) crosses **complexity ⇄ counting** — the likely pun-fault-line named in the
charge, now confirmed: the bulge is the cost of *finding* the (unique) reconstruction; `N̄` is the
*number* of reconstructions. Different quantities; no dictionary entry. `[PUN caught]`

### 2.2 Non-isometric codes (arXiv:2207.06536; follow-ups) — FRAMEWORK, no count

Verified at source:
- **It is a FRAMEWORK / soluble model, not a theorem-with-a-count.** *"quantum error correction can
  be used to explain the emergence of the black hole interior, via 'non-isometric codes protected by
  computational complexity'"*; the paper's contribution is a **unifying framework** into which prior
  ideas *"all fit naturally,"* demonstrated in a *"soluble model."* `[VERIFIED src]`
- **No quantitative list-size / ambiguity count.** The abstract's non-uniqueness content is
  **null states** and **state-dependent / state-specific operator reconstruction** — *qualitative*
  ambiguity, with **no formula counting candidate reconstructions** as a function of how far past
  threshold. Follow-ups (`2304.12345` fundamental+effective dynamics; `2411.07296` non-isometry &
  state dependence; `2311.12921` backwards-forwards map) refine the *construction*, not a count.
  `[VERIFIED src — absence confirmed across the sweep]`
- **The one count-like quantity is erasure/capacity, not error/list.** A non-isometric encoding
  `V : H_bulk → H_bdy` with `dim H_bulk > dim H_bdy` has a kernel; the "number of bulk states
  consistent with a boundary state" is governed by `dim(ker V) ~ exp(N_bulk − N_boundary)` = the
  **excess of bulk over boundary CAPACITY**. This is (i) an **erasure/inaccessibility dimension**
  (information genuinely *absent* from the boundary — the axis `quantum_rmt §3(c)` fenced), not an
  *error/list* count (codewords in a Hamming ball around a *corrupted* word); (ii) a **generic/typical
  (Haar) dimension**, not a worst case; (iii) never stated as a list-decoding theorem. So it is **not**
  `Λ_max`. `[VERIFIED src + OBSTRUCTION]`

### 2.3 The explicit list-decoding sweep — no bridge in the literature

Searches (`non-isometric` + `list decoding`; `holographic` + `list decoding`; `python's lunch` +
`error correction` + `list`) return the two topics **separately, with no paper connecting them**:
the holographic side discusses complexity/state-dependence; the list-decoding side (Johnson bound,
`(ρ,L)`-list-decodability, capacity-achieving codes) is a disjoint literature. **No prior art maps
non-isometric/Python's-Lunch to list decoding** — which is why the export (§4) is a genuinely open,
unclaimed framing, and equally why there is nothing to import. `[VERIFIED src]`

---

## 3. Dictionary adjudication (a): is there ANY holographic quantity = "number of valid decodings"?

| candidate past-threshold quantity | what it actually is | is it `Λ_max` (worst-case # codewords in a ball)? |
|---|---|---|
| **RT / min-cut** (baseline) | von Neumann entropy = # cut legs (erasure/geometry) | **No — `[NUMEROLOGY]`/REFUTED** (`quantum_rmt §3`, `ads_cft §2b`) — carried forward |
| **Python's-Lunch bulge** | `exp[½ΔS_gen]` = **complexity** (Grover cost) of finding ONE (unique) reconstruction | **No — complexity ≠ counting; unique ≠ list** `[VERIFIED src, PUN]` |
| **non-isometry / null-states** | qualitative state-dependence, NO count | **No — no count exists** `[VERIFIED src]` |
| **non-isometry excess** `dim ker V` | `exp(N_bulk − N_bdy)` = bulk-over-boundary **capacity** excess | **No — erasure/capacity dimension, generic/annealed; the fenced axis** `[OBSTRUCTION]` |

**Result of (a): NO genuine dictionary entry.** Past-threshold holography's quantities are a
**complexity** (Python's Lunch), a **qualitative state-dependence** (non-isometry), and a
**capacity-excess dimension** (kernel) — none is a worst-case count of codewords in a Hamming ball.
The `min-cut = list-size` numerology stays refuted; the two NEW candidates add two NEW pun
fault-lines specific to past threshold: **complexity ≠ counting** and **capacity-excess ≠ list-count**.
This **extends** `quantum_rmt §3`'s `erasure ≠ error` fence into the past-threshold regime rather
than overturning it. `[OBSTRUCTION]`

## 3′. Transfer adjudication (b): even mapped, does anything PROVEN transfer? — NO

Three independent blocks, any one fatal:
1. **Conjectural.** Python's Lunch and strong-PL are the authors' `[CONJECTURE]`s; non-isometric
   codes are a `framework/model`. There is no *theorem* to import. `[VERIFIED src]`
2. **Wrong quantity.** Where a proved skeleton exists (random-tensor-network RT), it computes the
   **erasure min-cut**, already fenced. The past-threshold *content* (bulge complexity, non-isometry)
   is exactly the un-proved part. `[GROUNDED]`
3. **Annealed / admissibility wall.** The quantitative machinery — random tensor networks — is
   **Haar-averaged, replica-trick ENSEMBLE** computation (search-confirmed: "ensemble-averaged Rényi
   entropy," "replica trick to average over random tensors," Haar-measure local tensors). That is an
   **annealed** statement over a *random* code ensemble; C1 is the **quenched worst case of a single
   deterministic arithmetic family**. Identical disorder/admissibility wall to the other seven faces
   (`geometry §3(c)`: "random tensor network results are ANNEALED ensemble statements"). `[VERIFIED src
   + GROUNDED]`

**Verdict (b): IMPORT NOT VIABLE.** Nothing proven, about the right quantity, on a deterministic
object, exists to transfer. `[OBSTRUCTION]`

---

## 4. Export assessment (c): our covered-strip theorem as a rigorous toy of the non-isometric transition

This is where the corner pays. Our proved structure is a **three-regime progression on an explicit
algebraic code** (`FLAGSHIP §0,§4,§9`; `geometry §2`):

| regime | our object (RS on `μ_n`) | status | holographic rhyme |
|---|---|---|---|
| **unique** | below Johnson: list `= 1` (unique decoding) / `≤ poly` (Johnson) | `[THM]` classical | **isometric** reconstruction (below minimal QES; within capacity) |
| **small list** | the **covered strip**, past Johnson: `Λ_max = Λ₀ = O(n)`, provably **poly** | `[THM]` (T1 frozen strip; T4 low-degree) | **intermediate** (Python's-Lunch bulge region: past minimal QES) |
| **exponential** | at/beyond capacity `1−ρ`: list can blow up super-poly | expected/boundary | **fully non-isometric** interior (bulk ≫ boundary capacity) |

**The export claim, stated carefully `[ANALOGY, proved core on our side]`:**
> The conjectured holographic progression *isometric → (Python's-Lunch) intermediate → fully
> non-isometric interior* has, on our side, a **rigorous deterministic instance**: an explicit
> Reed–Solomon code on the smooth domain `μ_n` for which the three regimes — **unique decoding**, a
> **provably small (poly) list across a constant-width strip past the Johnson radius** (our "third
> radius"), and **list blow-up at capacity** — are separated by *theorems* (T1 norm rigidity, T4
> low-degree cluster), not conjectures or ensemble averages. It is a proved toy model of the
> isometric→non-isometric transition on a single fixed code.

**The honest caveat that keeps it an ANALOGY, not an identity (the pun guard on our own export):**
- The **outer** regimes align on the *phenomenon*: unique↔isometric (both recover uniquely);
  capacity-blowup↔non-isometric interior (both = reconstruction genuinely breaks / ambiguity
  proliferates). Reasonable `[ANALOGY]`.
- The **middle** regimes align only as *"past-threshold intermediate,"* **not on the measured
  quantity**: OUR covered strip is a statement that a **COUNT stays small** (and decoding stays easy);
  the **Python's-Lunch** middle is a statement that a **COMPLEXITY becomes exponential** (while the
  reconstruction stays essentially unique). On the count axis they even point *opposite* ways (ours
  small; theirs unique). So the middle-regime correspondence is a rhyme of *position* (both sit past
  the first threshold, before full breakdown), not of *mechanism*. Flag this explicitly wherever the
  remark is used. `[ANALOGY — position, not quantity]`

**Why the export is worth banking anyway.** (i) It is genuinely **unclaimed** — the §2.3 sweep found
no paper connecting non-isometric/Python's-Lunch to list decoding, so a rigorous deterministic
three-regime instance is a novel related-work bridge. (ii) It **inverts the usual weakness**: on the
seven physics faces we could only ever *import annealed bulk* and were blocked at the quenched tail;
here we have the *proved* object and *they* have the conjecture, so the direction that carries content
is **ours → theirs**. (iii) It costs nothing epistemically: it is an `[ANALOGY]` remark resting on
`[THM]`s we already own (T1/T4), fenced exactly like the Class-C export in `geometry §4`. `[export]`

**Placement.** A related-work / remark paragraph (sequel or discussion), NOT a paper contribution
claim, NOT a frame — same discipline as `ads_cft §3` placement ruling and `geometry §4`. One
sentence + the caveat. Do NOT let it inflate into "our theorem proves the black-hole-interior
conjecture" (it does not — it is a code-theoretic *instance* of a *structural analogy*).

---

## 5. Reconciliation with `quantum_rmt_attack.md` §3/§6 (extend, don't contradict)

`quantum_rmt §3` fenced the **isometric/within-threshold** holography: AME/quantum-Singleton =
erasure/distance/unique-decoding; RT/min-cut = list-size is NUMEROLOGY; wedge = erasure ≠ error;
redundancy ≠ ambiguity. **This note EXTENDS that fence to the past-threshold regime** — the regime
§3 did not reach — and reaches the **same class of verdict** by **two new pun fault-lines**:

| axis | `quantum_rmt §3` (within threshold) | this note (past threshold) |
|---|---|---|
| candidate quantity | RT/min-cut; AME distance; wedge | Python's-Lunch bulge; non-isometry / `dim ker V` |
| what it is | erasure / distance / redundancy | **complexity** (bulge); **capacity-excess** (kernel) |
| the fault-line | **erasure ≠ error**; min-cut counts cut legs, not codewords | **complexity ≠ counting**; **capacity-excess ≠ Hamming-ball list** |
| status | `[VERIFIED src]`, no list-past-Johnson bound in AME/q-MDS | `[VERIFIED src]`, `[CONJECTURE]` + **annealed** RTN backbone |
| verdict | SAME MDS content, does not engage quenched list | **EXPORT-ONLY**; no import; genuine value is the export toy |

**Net addition to the corpus.** The holographic dictionary is now audited on **both** sides of the
melting curve/threshold: **within** (owned = erasure/distance, `quantum_rmt §3`) and **past**
(this note = complexity + capacity-excess + state-dependence, all conjectural/annealed). In **no**
regime does a holographic quantity equal our worst-case list count `Λ_max = N̄`. The one durable,
positive transfer is **outward**: our proved third-radius/covered-strip is a rigorous deterministic
toy of the (conjectural) isometric→non-isometric progression. C1 status **unchanged, `[OPEN]`**; this
note adds a neutral structural lemma (the past-threshold fence) and one export `[ANALOGY]`, no advance
and no counterexample. Consistent with `geometry §3` (seven faces, one wall) — past-threshold
holography is an **eighth face on the same wall**, plus the first face that also yields a clean export.

---

## 6. Source ledger (this session)

| # | claim | tag |
|---|---|---|
| 1 | Python's Lunch (1912.00228): the exponential is **computational complexity** (Grover search) of finding a reconstruction behind a non-minimal QES; a **conjecture** ("we conjecture a precise formula relating computational hardness to geometry") | [VERIFIED src] |
| 2 | The "bulge" = `exp[½(S_gen[bulge]−S_gen[throat])]`, a **difference of generalized entropies** of two non-minimal QES; Grover √ of the searched sub-volume | [VERIFIED src] |
| 3 | Strong Python's Lunch (Engelhardt et al.): nonminimal QES = exclusive source of exponential complexity — a **strengthening, still a conjecture**; timelike extension (2308.16226) also conjectural | [VERIFIED src] |
| 4 | Non-isometric codes (2207.06536): a **framework / soluble model** ("non-isometric codes protected by computational complexity"), NOT a theorem; non-uniqueness = null states / state-dependence, **no quantitative list-size count** | [VERIFIED src] |
| 5 | Non-isometry count-like quantity = `dim ker V ~ exp(N_bulk−N_bdy)` = bulk-over-boundary **capacity excess** = erasure/inaccessibility dimension, generic (Haar) — NOT `Λ_max` | [VERIFIED src + OBSTRUCTION] |
| 6 | Literature sweep: **no paper** connects non-isometric/Python's-Lunch to **list decoding** or classical worst-case decoding radii | [VERIFIED src — absence] |
| 7 | Random tensor networks (the quantitative backbone) = **Haar-averaged / replica-trick ANNEALED ensemble** statements (ensemble-averaged Rényi, replica trick) | [VERIFIED src] |
| 8 | Our three-regime structure (unique / covered-strip small-poly-list / capacity exponential) is a **proved deterministic instance** of the isometric→non-isometric progression; middle regimes rhyme by position, DIFFER in quantity (count vs complexity) | [ANALOGY + GROUNDED: FLAGSHIP §9, geometry §2] |
| 9 | Extends `quantum_rmt §3`: past-threshold adds two new pun fault-lines — **complexity ≠ counting**, **capacity-excess ≠ list-count** — same verdict class as `erasure ≠ error` | [GROUNDED] |
| 10 | Overall: past-threshold holography is **EXPORT-ONLY**; no import; bankable as a remark/related-work `[ANALOGY]` | VERDICT [OBSTRUCTION + export] |

## Sources (verified at source this session)
- C. Akers, N. Engelhardt, D. Harlow, G. Penington, S. Vardhan (et al. line), *The black hole
  interior from non-isometric codes and complexity*, arXiv:2207.06536.
- A. R. Brown, H. Gharibyan, G. Penington, L. Susskind, *The Python's Lunch: geometric obstructions
  to decoding Hawking radiation*, arXiv:1912.00228 (JHEP 08 (2020) 121).
- Strong Python's Lunch / restricted QES: Engelhardt–Penington–Shahbazi-Moghaddam line; timelike
  extension arXiv:2308.16226.
- Non-isometry follow-ups: arXiv:2304.12345 (fundamental+effective dynamics), arXiv:2411.07296
  (non-isometry, state dependence & holography), arXiv:2311.12921 (backwards-forwards map).
- Random tensor networks (annealed backbone): Hayden et al. arXiv:1601.01694; reflected-entropy /
  Rényi RTN literature (ensemble-averaged, replica-trick).

*No files outside this note written; no parallel-workflow files (`newmath_*`, `kappa3_*`,
`amplification_*`) touched. No Lean, no experiments. Not committed. C1 status: unchanged, `[OPEN]`.
This note records a NEUTRAL structural lemma (the past-threshold holographic fence) plus one export
analogy — not a "way we failed."*

---

## §8. The CORE holographic principle IS realized — the worst-case is boundary-controlled (2026-07-23 discussion addendum)

*Distinct from §0–7 (which fenced the AdS/CFT *past-threshold* frontier as export-only). The user
pasted the foundational holographic principle (Bekenstein bound, entropy=area-not-volume, bulk
encoded on boundary). Verdict: unlike the frontier, the CORE principle is GENUINELY realized in our
object — as the physical name for the ZR/Arakelov two-place boundary structure. FRAMING (unifies
C=4 + T1 + the period problem under one principle; explains why bulk methods fail), not a lever
(the boundary quantities are exactly what we compute). Cross-ref: geometry_of_c1_and_physics_verdict
§7, lemma_x_strategy_audit §C, CAMPAIGN_STATE_AND_NEWMATH_INTUITION §3/§6.*

- **Grothendieck–Ogg–Shafarevich IS an area law `[DERIV]`.** The 2k-th moment error is
  `tr(Frob|H¹_c(𝓕^{⊗2k}))`; the bulk "volume" is `dim = 4^k` (the full DOF count). But the proved
  break-count gives `dim H¹_c(𝓕^{⊗2k}) = Swan_∞(𝓕^{⊗2k})` — a LOCAL invariant at the single boundary
  point `∞` (wild inertia `P_∞`). **The entire `4^k` bulk is encoded on the boundary `∞`, exactly**
  (`C=4` sharpness = no redundancy). Boundary data captures all bulk DOF = the holographic principle
  verbatim; GOS (global Euler char = boundary ramification data) is the area law.
- **T1 IS a Bekenstein bound `[DERIV]`.** Worst-case entropy = `log N̄` (list min-entropy = Boltzmann
  microstate count; Shannon↔Boltzmann banked in ENTROPY, `k`=inverse temperature). T1 bounds it by
  BOUNDARY (two-place) data: `p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}` (finite place `𝔭` + archimedean `∞`).
  "Entropy ≤ area" ↔ "list-entropy ≤ two-place height."
- **The unification `[synthesis]`.** The problem is boundary-controlled, and the boundary of the
  arithmetic surface = the place `∞`, split into: (geometric `∞`) wild inertia → Swan → the **C=4
  wall**; (archimedean `∞`) → `|U|_∞` → the **period problem**; plus the finite `𝔭` (Gross–Koblitz,
  done). **The holographic principle = the physical name for "the two-place boundary controls the
  bulk," and C=4 / T1 / the period core are its three boundary components.** This EXPLAINS THE
  HARDNESS: the bulk is genuinely boundary-encoded, so there is no bulk shortcut — every route that
  worked "in the bulk" (moment sums, statistics) failed because the information is not there; it is
  on the boundary. Do the boundary analysis (Swan at geometric `∞`; `|U|_∞` at archimedean `∞`).
- **Black-hole saturation (nice) `[GROUNDED]`.** The Weil-saturation lemma (bounded-rank maxes
  saturate `2√p`, `amplification_sup_norm_route`) = Bekenstein saturation: the max-entropy config
  saturates the boundary bound, as a black hole saturates the area bound.
- **Strong–weak duality (the trap) `[DERIV]`.** AdS/CFT's power is hard-boundary ↔ easy-bulk-gravity.
  A "gravity dual" trivializing the quenched sup-norm IS Missing Lemma X in disguise; no such dual is
  known. The duality is the framing of the wall, not a way through it.

**Net:** the CORE holographic principle is the correct FRAMING (boundary-controlled worst-case,
unifying C=4 + T1 + period), sharper than the export-only AdS/CFT frontier, and it names precisely
why bulk/statistical methods cannot reach C1. Not a lever. C1 [OPEN].

---

## §9. Riding the black hole: the FORMULAS for what we are missing (2026-07-24 discussion)

*Charge from the user: "ride the black hole concept, in particular try to get the formulas for what
we are missing." Written after the period-core split (`period_core_hasse_davenport.md`, commit
59c977c) handed this framing its sharpest payload. Pun guard ON throughout: each entry is tagged by
whether it is a genuine FORMULA (rigorous or measured), a genuine PARALLEL that reorganizes a
measurement, or FRAMING only. The section closes with the honest "what the black hole does NOT buy."*

### 9.0 The one object we are missing
Everything reduces to a single quenched bound. Write the moment error as a Frobenius trace on the
middle cohomology of the tensor-power sheaf:

    S(prime) = tr( Frob_p | H¹_c( 𝓕^{⊗2k} ) ) = Σ_{j=1}^{Δ} α_j,   |α_j| = √p^{(deg)}   [Weil]

with **Δ = dim H¹_c = Swan_∞ = ½(4^k − C(2k,k))** FORCED by the break-count (the C=4 two-sided wall,
GOS area law). The count Δ is known and large; **what we are missing is the size of the SUM** — the
quenched sup over the family of the phase-cancellation among Δ unit vectors of length √p. That sup
bound, uniform over the family, IS Missing Lemma X. The black-hole question is: *does the worst prime
saturate the area (aligned phases) or radiate thermally (cancelled phases)?*

### 9.1 FORMULA — the trace is a thermal spectrum (Dyson log-gas)  `[THM, Deligne/Katz–Sarnak]`
The phases θ_j = arg(α_j/√p^{deg}) of a symplectic (Class-C, USp) monodromy family equidistribute by
the **Sato–Tate law for USp(2g)**. The USp eigenvalue density is *exactly* a Dyson Coulomb-gas
(log-gas) Boltzmann measure

    dμ_{USp} ∝ ∏_{i<j} |cos θ_i − cos θ_j|^β · ∏_i (weight),   β = 1 (orthogonal-symplectic class),

i.e. the Frobenius phases are the microstates of a **thermal ensemble at Dyson inverse-temperature
β**. This is not analogy: the Sato–Tate measure of the family *is* a Coulomb-gas partition function.
Consequence for the generic (thermal) prime:

    |S| ≈ √p^{deg} · | Σ_j e^{iθ_j} |  ≈  √Δ · √p^{deg}        [square-root cancellation, "thermal"]

versus the extremal (fully aligned) value

    |S|_max = Δ · √p^{deg}.                                     [aligned, "extremal black hole"]

The gap between these two is the entire C1 problem — √Δ vs Δ is the annealed-vs-quenched gap.

### 9.2 PARALLEL — the split IS the replica-wormhole / Page computation  `[GROUNDED, today's data]`
S is a **replica sum** (the 2k-th moment = a 2k-replica partition function Z_n). The period-core split
decomposes it into exactly the two saddles of the gravitational replica path integral:

| gravity | our object | scaling | sign | role |
|---|---|---|---|---|
| **disconnected / Hawking saddle** | `D_NP` (Gauss-monomial, factorized legs) | d^2.58 p^3.69 | +24/26 | thermal, gives the paradox |
| **connected / replica-wormhole saddle** | `pQ_NP` (connected quadric period) | d^4.47 p^2.70 | **−26/26** | carries the coherent information |

The **connected saddle dominates** (by a roughly constant factor ≈ 30–35 on the ρ≈1 band — an O(1),
not parametric, dominance; state this honestly) and it is the **sign-definite** one. That the
coherent/sign-definite part is precisely the *connected* part is the physical content of the replica
trick: connected saddles restore unitarity and carry the island. The dominance of the wormhole saddle
over the naive Hawking saddle is the **arithmetic Page transition**. This reorganizes the measured
split into one statement and tells us *where to point the period tools*: at the connected saddle
`pQ_NP`, never at the disconnected `D_NP` red herring.

### 9.3 FORMULA (the missing one) — the island/RT bound = Lemma X in gravity clothes  `[the target]`
The Ryu–Takayanagi/island prescription computes an entropy as
`S = min_islands [ Area(∂I)/4 + S_matter(I) ]`. Transcribed to our arithmetic surface, the boundary
`∂I` is the place `∞`, `Area/4` is the Swan/`C=4` area term, and `S_matter` is the connected period.
The bound we are missing is the statement that the worst prime's connected period saturates only the
**square-root** of the area, uniformly except on a sparse remnant set:

    MISSING FORMULA (C1, black-hole form):
      sup_{prime ∈ family}  |pQ_NP(prime)|  ≤  C · √{Swan_∞} · p^{3/2} · (elementary factor)
      for all primes OUTSIDE the sparse "remnant" family {1217,1249,2113,2273,2657}.

Equivalently: the arithmetic black hole **radiates thermally (√Δ) at every prime except the remnants**,
where it retains coherence (Δ). This is *exactly* Missing Lemma X (the κ/d-uniform sheaf-side large
sieve) — the RT/island formula gives the entropy *given which saddle dominates*, but WHICH saddle
dominates at the single worst prime is the open input. No free lunch: gravity organizes, does not
supply the estimate.

### 9.4 FORMULA — the temperature and the "no-remnant" (cosmic-censorship) reading  `[DERIV]`
- **Temperature.** The Dyson β of the USp ensemble is the black-hole temperature; the *rate of
  approach* to Sato–Tate (the spectral gap / low-lying-zero repulsion of the family's L-functions) is
  the surface gravity κ. A prime is "hot/thermal" iff its Frobenius sits in the bulk of `dμ_{USp}`.
- **Remnants = super-thermal primes = Siegel zeros.** A prime where coherence survives (aligned
  phases, |S| near Δ√p) is a **remnant black hole**: a near-extremal configuration escaping
  thermalization — the **Siegel-zero analog** (a low-lying zero unusually close to the edge = a
  spectral gap that fails to open). Lemma X = a uniform lower bound on the spectral gap over the family
  = **"no remnants form"** = an arithmetic cosmic-censorship statement: no near-extremal black hole is
  hidden at an un-classified prime.
  **CAVEAT (weight-crossing, flagged 2026-07-24).** It is tempting to identify these remnants with the
  *classified* exceptional family {1217,1249,2113,2273,2657}. That identification is a **conjecture,
  not supported by present data**: the classified family is a **w=4, n=32** phenomenon (the T1
  height/resultant side, `f2_exceptional_check.py` — the Layer-1 rarity census), whereas the remnant
  here is a property of the **w=2, k=3** connected period `pQ_NP` (Layer-2 strength). The clean test
  (does the connected period at the *matching* weight w=4 flag those primes as super-thermal?) is not
  yet run. Do not assert remnant = classified-exceptional without it.

### 9.5 Pun guard — what the black hole does and does NOT buy
- **Buys (genuine):** (i) the trace = a thermal Coulomb-gas spectrum with a literal Dyson β `[THM]`;
  (ii) the connected/disconnected split = the replica-wormhole/Hawking saddles, with today's
  sign-definiteness of `pQ_NP` as the "coherent = connected" tell and the O(1) dominance as an
  arithmetic Page transition `[GROUNDED]`; (iii) the exceptional family recast as remnant black holes
  / Siegel zeros, and Lemma X as a no-remnant (cosmic-censorship) spectral-gap bound `[DERIV]` —
  a clean, correct restatement of the missing formula that points the tools at `pQ_NP`.
- **Does NOT buy:** the estimate itself. The RT/island formula, the Page curve, and Hawking-radiation
  thermality are all *consequences of knowing which saddle dominates*; establishing that the connected
  saddle stays thermal (√Δ, not Δ) at the worst prime is Lemma X, and no gravitational identity
  supplies it — the strong–weak duality that would trivialize it is the trap already logged in §8.

**Net (§9):** the black hole yields three genuine formulas — thermal trace (β-Coulomb gas),
replica-wormhole split (today's `pQ_NP`/`D_NP`), no-remnant spectral-gap bound — and pins the missing
one to the *connected quadric period* `pQ_NP` with a precise target inequality. It sharpens the
FRAMING and the TARGET; it is not itself the lever. C1 [OPEN].

### 9.6 "Inverse black hole" — the negative sign IS the Page-curve turnover  `[PARALLEL, reinterprets the sign]`
The entropy is `S = −∂_n Tr ρⁿ|_{n=1}` and `Tr ρⁿ` = (disconnected Hawking saddle) + (connected
wormhole saddle). The disconnected part makes entropy *grow* (the paradox/runaway); the connected
wormhole enters with the *opposite sign* and pulls it back *down* — that downturn IS the Page curve.
Our measured signs match this exactly:
- `D_NP` (disconnected/Hawking, the runaway) — sign **+** (24/26);
- `pQ_NP` (connected/wormhole, the correction) — sign **− (26/26)**.

So the stubborn negative sign (logged as the arithmetic-Hodge-index self-intersection≤0 curiosity) is
the **wormhole subtracting**. We are NOT bounding a black hole's entropy; we are bounding the island's
entropy **deficit** — the negative correction that *prevents* the runaway list (the black hole) from
forming. **C1 = "the anti-entropy correction turns the curve over at every prime except the
remnants."** Generically we live in the island-dominated *inverse* phase; the black hole (coherence
surviving, entropy running away) is the *exceptional failure* at the remnant primes.

Bound direction inverts at one place too: place `∞` gives the Bekenstein **ceiling** (entropy ≤ area),
but the finite place `𝔭` gives an **anti-Bekenstein floor** (list ≥ p^{⌈w/2⌉}, forced by Gross–Koblitz
valuation-exactly-1 — it *cannot* be smaller). The two-place height is a black-hole ceiling (`∞`)
against a white-hole-like floor (`𝔭`).

Pun guard: the minus-sign ↔ Page-turnover is a genuine PARALLEL, not a theorem (`S_NP` is a Frobenius
trace, not a von Neumann entropy). What it earns: the negative sign stops being a numerical accident
and becomes *the mechanism* — the correction is *supposed* to be negative, and its magnitude is what
C1 must lower-bound. Does not buy the estimate: "the correction turns the curve over at the worst
prime" is Lemma X in the island's clothes.
