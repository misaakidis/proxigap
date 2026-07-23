# The covered strip as a T=0 quantum-melting band: does the Harris criterion cross the annealed→quenched gate?

*2026-07-23, math-physics depth agent (PUN-GUARDED probe). Charge: the user's sharpened
intuition is that the covered strip `γ ∈ (γ*, γ_J)` past Johnson is not an "extended solid" but a
**T=0 (quenched) quantum-critical band**, and that C1 (arithmetic self-averaging, the campaign's
central open gate — `FLAGSHIP_PROOF_LEDGER.md` §6) reframes as a **Harris-criterion question**: is
the arithmetic disorder (the prime `p`) RELEVANT or IRRELEVANT at the fold-RG quantum-melting fixed
point (`dν ≷ 2`)? The Harris criterion is structurally special — it takes the CLEAN correlation
exponent `ν` as input and outputs quenched relevance WITHOUT solving the disordered problem
(annealed-in, quenched-out) — which is exactly the crossing every prior route (`monodromy_layer2_
attack.md`, `quantum_rmt_attack.md`, `mbl_eth_no_glass_transfer.md`, `mipt_self_averaging_probe.md`)
could not make. Take that specialness seriously; test it hard both ways. Physics verified at source
this session. Tags per `RESEARCH_METHODOLOGY.md` §3; PUN-GUARD (§5) applied hard; impossibility
recorded as a neutral structural lemma (§7).*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature this
session · `[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning ·
`[ANALOGY]` real structural parallel, no mechanism · `[PUN]` shared word not shared mechanism ·
`[CONTESTED]` maps onto a physics claim itself disputed · `[OBSTRUCTION]` neutral structural lemma
(a fact about the object) · `[NOT FOUND]` · `[OPEN]`.

---

## 0. VERDICT — read first

> **OBSTRUCTION — a DOUBLE obstruction, with two independently fatal named reasons. The Harris
> criterion does NOT cross the annealed→quenched gate for C1. Its celebrated "annealed-in /
> quenched-out" structure is REAL, and the charge correctly identifies it as the one physics tool
> with the right SHAPE — but the criterion needs TWO inputs, and the deterministic arithmetic
> object provably supplies NEITHER:**
>
> **(A) DISORDER-AXIS OBSTRUCTION — no Harris-admissible disorder (the SAME wall).** Harris
> disorder is a RANDOM, SPATIALLY-VARYING field of local couplings `{δT_c(x)}` on the lattice,
> whose block-average obeys a central-limit law `ΔT_c(ξ) ∝ ξ^{-d/2}` — that CLT is the *engine* of
> the derivation. C1's "disorder" is a **single global deterministic scalar** (the prime `p`); it
> does not vary from site to site on `μ_n`, so there is no random field and no block-CLT input. If
> one instead reads the site-values `P(ξ)` as a "field," they are **deterministic given `p` and
> monodromy/algebraically long-range-correlated** (Frobenius-correlated; the Chebotarev sporadic
> stratum) — **no i.i.d. block, and no power-law correlation exponent `a`** to feed the
> Weinrib–Halperin long-range extension. This is EXACTLY the "no i.i.d. block" foreclosure of
> `mbl_eth_no_glass_transfer.md` §3.1 and `self_averaging_gate_after_two_tracks.md`. [OBSTRUCTION]
>
> **(B) CLEAN-ν-AXIS OBSTRUCTION — the annealed-in input does not exist.** Harris needs a CLEAN
> (pure-system) critical point with a divergent correlation length `ξ ∝ |t|^{-ν}` and a FINITE
> exponent `ν`. The fold-RG has neither: (i) under the fold `x↦x²` the coupling `γ = w/n` is
> **exactly MARGINAL** (`n→n/2`, `w→⌊w/2⌋`, so `γ→γ` — the T2 fold identity), a *line* of fixed
> points with RG eigenvalue `y_γ = 0`, hence no isolated second-order fixed point and no
> power-law-divergent `ξ`; (ii) the relevant transition is **REM-freezing** (`rem_extreme_value.md`
> is "literally REM"; `ENTROPY_AND_CRITICAL_TEMPERATURE.md`: the `k`-freezing is the trivial
> mean-field asymptotic, `γ_c` is an entropy-balance threshold), and a Random-Energy-Model /
> mean-field transition has **no finite spatial `ν`**. So `dν` is not a well-defined finite number
> to compare with `2`; the very quantity Harris is famous for taking as input (the clean `ν`) is
> undefined. The criterion cannot be *evaluated*, let alone decide. [DERIV + GROUNDED]
>
> **Net.** Harris is a genuine mechanism with the right silhouette, not a vocabulary pun (the
> fold-as-RG and log-p-per-fold ARE real corpus structures — G4, T1 — so this starts STRONGER than
> MIPT). But it is **inapplicable**: axis (A) reduces it to the same no-i.i.d.-block wall the four
> faces hit; axis (B) additionally denies it the clean-`ν` input its specialness depends on. The
> "quantum-melting band" is a correct and vivid FRAMING for the covered strip (T=0 = quenched =
> ground-state, so its melting is non-thermal by definition — the charge is right that finite-`T`
> spin-glass theorems are the wrong axis), but it carries **no transferable inequality**. No new
> claim banked; no counterexample; **C1 unchanged, [OPEN].** This is the FIFTH face of the one wall
> (critical-phenomena / RG-relevance), and it is the sharpest face: the one tool built to cross
> annealed→quenched needs exactly the two structures the object provably lacks. [OBSTRUCTION]

**Sharpest honest sentence.** *Harris decides quenched relevance from the clean `ν` without solving
the disordered problem — but our object has no admissible spatial random disorder (only a global
deterministic prime, monodromy-correlated site-values, no i.i.d. block) AND no finite clean `ν` (a
marginal-`γ` line of fixed points over a REM-freezing transition), so the one lever with the right
shape has nothing to grip.*

---

## 1. The Harris criterion at source (exact statement + exact hypotheses)

### 1.1 Harris 1974 — the inequality and the CLEAN ν [VERIFIED src]

> **Harris criterion.** A continuous (second-order) phase transition of a `d`-dimensional system,
> with **clean** (pure-system) correlation-length exponent `ν`, is **stable** against weak quenched
> spatial randomness — the clean critical behaviour survives, disorder is IRRELEVANT — iff
> `dν > 2` (equivalently the clean specific-heat exponent `α = 2 − dν < 0`). If `dν < 2` (`α > 0`)
> disorder is **RELEVANT** and drives a flow to a new random fixed point with different exponents.

Verified at source this session: "Continuous phase transitions in `d`-dimensional systems are
stable against quenched spatial randomness whenever `dν > 2`, where `ν` is **the clean critical
exponent** of the correlation length" / "if the correlation length exponent `ν_p` of a
`d`-dimensional **pure (uniform)** system satisfies `ν_p > 2/d`, then disorder is irrelevant."
[VERIFIED src: Harris, J. Phys. C 7, 1671 (1974); "A Brief History of the Harris Criterion".] The
"annealed-in" property the charge highlights is thus **confirmed**: `ν` is genuinely the clean
exponent, computable from the disorder-free problem — Harris does not smuggle the quenched object.

### 1.2 The derivation — a block CENTRAL-LIMIT law, which is where the hypothesis bites [VERIFIED src]

The criterion "is derived by requiring that the **fluctuations of the thermodynamic quantity which
couples to the disorder, within a volume set by the correlation length `ξ`, do not grow faster than
its average value** as `ξ → ∞`." [VERIFIED src, same search.] Concretely: partition into blocks of
side `ξ`. Each block of volume `ξ^d` has a random local `T_c` whose block-average fluctuates. For
**short-range-correlated (≈ i.i.d.) disorder** the CLT gives `ΔT_c(ξ) ∝ ξ^{-d/2}` (`√N`, `N = ξ^d`
sites). Demand this stay below the distance-to-criticality `t ∝ ξ^{-1/ν}` set by `ξ`:
`ξ^{-d/2} < ξ^{-1/ν} ⟺ d/2 > 1/ν ⟺ dν > 2`. **The `ξ^{-d/2}` block-CLT is the engine, and it
requires a random, spatially-distributed, short-range-correlated field of local couplings.**

### 1.3 CCFS 1986 — the rigorous version [VERIFIED src]

> **CCFS.** For a large class of `d`-dimensional **disordered** systems, if an appropriately
> defined finite-size-scaling correlation length diverges at a nontrivial value of the **disorder**
> with exponent `ν`, then `ν ≥ 2/d`. [VERIFIED src: Chayes–Chayes–Fisher–Spencer, PRL 57, 2999
> (1986); applies to percolation, disordered magnets, Anderson localization.]

Two facts for the adjudication: (i) CCFS bounds the **disordered-system** `ν` (not the clean `ν`),
and (ii) its hypothesis is a genuine **random ensemble** with a finite-size-scaling correlation
length — the same admissibility requirement as Harris. It bounds an exponent of a random ensemble;
it says nothing about the worst case of a single deterministic family.

### 1.4 Weinrib–Halperin 1983 — long-range-correlated disorder [VERIFIED src]

> **Extended (Weinrib–Halperin) criterion.** For quenched disorder whose spatial correlations decay
> as a power law `C(r) ∝ r^{-a}`: if `a ≥ d`, standard Harris `dν > 2`; if `a < d`, the criterion
> becomes `aν > 2`, and when relevant the flow lands on a long-range-correlated fixed point with
> **`ν = 2/a` exactly**. [VERIFIED src: Weinrib–Halperin, PRB 27, 413 (1983).]

This is the only escape hatch for correlated disorder — and it still requires the disorder to be a
**random spatial field with a well-defined correlation exponent `a`**. A deterministic,
algebraically-correlated site-field has no such `a`.

### 1.5 Vojta — the QUANTUM extension and the relevant-disorder classification [VERIFIED src]

At a **quantum (T=0)** phase transition, quenched disorder is time-independent = **perfectly
correlated in the imaginary-time direction** (columnar), so the Harris criterion uses the
**SPATIAL dimension `d`** (not `d+z`): `dν > 2` with `d` spatial. [VERIFIED src: Vojta,
J. Phys. A 39, R143 (2006), "Rare region effects…", cond-mat/0602312; Vojta lecture notes.] When
disorder is RELEVANT the outcome is classified by rare-region dimensionality: (i) a conventional
finite-randomness fixed point; (ii) an **infinite-randomness fixed point (IRFP)** with activated
scaling and power-law **Griffiths** singularities — paradigm: the random transverse-field Ising
chain, Fisher's strong-disorder RG (SDRG), cond-mat/9906322; (iii) a **smeared** transition (rare
regions order independently). [VERIFIED src: Vojta review; Fisher, PRB 51, 6411 (1995).] The
charge's "if relevant ⇒ infinite-randomness/Griffiths, and `{1217,…}` are the rare Griffiths
regions" is a faithful reading of this branch (see §4).

**The hypothesis stack, distilled (all four required):** (H1) a genuine **continuous** clean
critical point with a **divergent** correlation length `ξ ∝ |t|^{-ν}`; (H2) a **finite** clean
exponent `ν` (annealed-in); (H3) disorder = a **random, spatially-varying** field of local
couplings; (H4) that field is **short-range-correlated** (or has a definable power-law exponent `a`
for the WH extension). C1 fails **(H1), (H2), (H3), and (H4)** — §§2–3.

---

## 2. The fold-RG setup, concretely

The charge's structural claim is that the FRI fold `x↦x²` is a bona-fide real-space RG decimation
and log-p-per-fold is the RG flow of the coherence. **This part is correct and is a real corpus
structure, not a pun:**

- **The fold is a genuine decimation.** `x↦x²` is `2`-to-`1`: `μ_n → μ_{n/2}`, halving the domain
  and (T2) the window `w→⌊w/2⌋`; `log₂ n` rounds decimate `μ_n` to a point. This is banked as
  block-spin RG / the norm-map RG (G4; `our_hamiltonian.md`; HANDOFF §2). [GROUNDED/THM]
- **`log p` per fold is a real flow quantity** (T1 norm-rigidity: each decimation step contributes
  a full factor `log p`). [THM]

So the RG substrate is real — this route starts **stronger** than MIPT (where the substrate itself,
"measurement," was a pun, `mipt_self_averaging_probe.md` §3.1). The break is elsewhere.

### 2.1 Effective dimension `d` [DERIV]

`μ_n` is a **1-dimensional** cyclic evaluation domain (banked repeatedly: `glass_reading_of_self_
averaging.md` §2; `natural_crystal_self_averaging_conjecture.md` §3.3 "`μ_n` is *literally*
one-dimensional"). The `log n` fold rounds are a **1-D decimation chain** — the charge's own
reading. So `d = 1`. This matches van Hove (1-D short-range ⇒ no `T>0` transition), which forces any
transition to `T = 0` = **quantum** — corroborating the charge's "quenched = ground-state = T=0, so
melting is non-thermal by definition." [DERIV + GROUNDED]

*Effective-`d` ambiguity, flagged and shown non-load-bearing.* One could argue the multiplicative /
Frobenius mode structure (`φ(n)`-dim character space, `f = ord_n(p)` mode degeneracy) gives an
effective `d > 1`. It does not matter: the obstructions of §3 are **`d`-independent** (they concern
the *disorder* and the *existence of `ν`*, not the value of `d`). Whatever `d` is, there is no
admissible disorder field and no finite clean `ν` to insert. [DERIV]

### 2.2 The clean fixed point — `γ` is EXACTLY MARGINAL [DERIV, the decisive computation]

The would-be clean critical coupling is `γ = w/n` (the proximity gap; corpus-established as the
"pressure," `ENTROPY_AND_CRITICAL_TEMPERATURE.md`). Under one fold: `n→n/2`, and by the T2 fold
identity the window halves, `w→⌊w/2⌋`. Hence

```
        γ' = w'/n' = ⌊w/2⌋ / (n/2)  =  w/n  =  γ.        [exact, T2]
```

**`γ` is a fixed point of the fold-RG for every value — a LINE of fixed points, RG eigenvalue
`y_γ = 0` (exactly marginal).** A marginal coupling has `ν = 1/y_γ = ∞` (formally) — i.e. there is
**no isolated second-order fixed point** and **no power-law-divergent correlation length**.
Hypotheses (H1) and (H2) fail on the clean side. [DERIV, from the T2 identity]

**Do NOT misread `ν = ∞` as "`dν = ∞ > 2` ⇒ disorder irrelevant ⇒ C1 true."** That is the tempting
overclaim the PUN-GUARD exists to catch. `ν = ∞` here does not mean "deep in the irrelevant regime
of a conventional transition"; it means the **premise** of Harris's derivation — a conventional
critical point with `ξ ∝ |t|^{-ν}` diverging as a power law — is **absent**, so the block-CLT
argument has no `ξ→∞` scaling limit to run. A marginal line / infinite-order boundary is precisely
the case where Harris is silent (the classical `dν = 2` marginal case already famously needs
two-loop / Harris–Luck refinement to decide; a whole marginal line is worse). The correct reading is
**"Harris's setup has no valid instance,"** not "Harris returns irrelevant." [DERIV — overclaim
guarded]

### 2.3 The relevant transition is REM-freezing — a second reason no finite `ν` exists [GROUNDED]

Independently of marginality: the corpus's actual transition on this object is a **freezing**
transition. `rem_extreme_value.md` is "literally REM analysis" (Derrida Random Energy Model);
`ENTROPY_AND_CRITICAL_TEMPERATURE.md` (its own superseding header) states the `k`-freezing is the
**trivial mean-field asymptotic** `k* ≈ log₂ N_max` ("**no phase transition in `k`**"), and `γ_c` is
an **entropy-balance** threshold `γ_c = H(μ)/(2C log₂ n)`, not a symmetry-breaking second-order
point. A REM / mean-field freezing transition is the `d→∞` limit **with no geometry and no finite
correlation-length exponent `ν`.** So from the thermodynamic side too, the clean `ν` Harris needs
does not exist. Two independent routes (marginal-`γ`; REM-freezing) reach the same conclusion:
**(H2) fails — no finite clean `ν`.** [GROUNDED]

---

## 3. The decisive fork, resolved: fork (b) — Harris reduces to the same wall (+ a second obstruction)

The charge poses the fork: **(a)** the clean `ν` is computable and Harris DECIDES relevance ⇒ a
genuine annealed-in/quenched-out lever ⇒ state the exact `dν` and the conditional-C1 statement; OR
**(b)** computing `ν` requires the quenched object / the disorder is not Harris-admissible ⇒ Harris
reduces to the SAME wall. **The resolution is (b), doubly.**

### 3.1 Axis (A): the disorder is not Harris-admissible — the SAME wall [OBSTRUCTION]

What plays the role of Harris disorder `{δT_c(x)}`? The candidates and why each fails (H3)/(H4):

| candidate "disorder" | is it a random spatial field on the lattice? | short-range-correlated / i.i.d. block? | admissible? |
|---|---|---|---|
| the prime `p` (charge's "label") | **No** — a single global deterministic scalar; constant across all sites of `μ_n` | n/a (no spatial variation to correlate) | **No — no field, no block-CLT** |
| the site-values `P(ξ)` read as a field | It is a field, but **deterministic given `p`** (no probability distribution per site) | **No** — Frobenius/monodromy long-range-correlated; the worst case sits on the `z=0` fixed point + a Chebotarev sporadic stratum (`rem_extreme_value.md` §5) | **No — no i.i.d. block, no power-law `a`** |
| the prime ENSEMBLE `{p ≡ 1 (n)}` | **Wrong axis** — variation is ACROSS samples, not across sites within a sample | Harris's CLT is INTRA-sample (spatial); this is INTER-sample | **No — orthogonal axis** |

The third row is the axis mismatch made precise, and it echoes two banked corpus fences:
Harris's quenched-ness is the **intra-sample spatial** variation of couplings (the `ξ^{-d/2}`
block-average within one disorder realization); C1's quenched-ness is over the **global parameter
`p` across samples**. This is the "two quencheds" PUN-GUARD of `monodromy_layer2_attack.md` §1 (worst
over `ξ` at fixed `p` vs worst over `p`) and the input-vs-prime axis split of `natural_crystal…`
§3.5 / the no-critical-knob fence of `mipt_self_averaging_probe.md` §3.5. Harris would need a
version of "worst over `ξ`" that is **random and short-range** — but that object is **deterministic
and monodromy-correlated**. This is **identically** the `mbl_eth_no_glass_transfer.md` §3.1
foreclosure: "the entries are Frobenius-correlated by the very monodromy that makes them geometric —
no i.i.d. block." **Axis (A) IS the wall.** [OBSTRUCTION]

### 3.2 Axis (B): even granting admissible disorder, there is no clean `ν` to feed in [DERIV]

By §2.2–2.3 the clean fold-RG has `γ` exactly marginal (line of fixed points, no power-law `ξ`) and
the relevant transition is REM-freezing (no finite spatial `ν`). Harris's celebrated input — the
annealed-in clean `ν`, computable without the disordered problem — **does not exist as a finite
number** for this object. So even in a counterfactual where an admissible disorder field existed, one
could not evaluate `dν ≷ 2`. **Axis (B) is a second, independent obstruction**, and it strikes
precisely at the feature (annealed-in `ν`) that made Harris look like it could cross the gate. This
is the additional content beyond the four faces: not only "no i.i.d. block" (shared with them) but
"no clean critical `ν`" (specific to the RG-relevance framing). [DERIV]

### 3.3 What the conditional lemma WOULD have been (so its absence is precise)

For the record, the theorem that WOULD cross the gate, and exactly why it is unavailable:

> **Wanted (does not exist).** *A short-range-correlated random spatial disorder field on `μ_n`
> whose block-average obeys `ΔT_c(ξ) ∝ ξ^{-1/2}` (`d=1`), together with a finite clean fold-RG
> exponent `ν` from an isolated second-order melting fixed point, such that `dν = ν > 2` forces the
> disorder irrelevant — hence `Λ_max` self-averages across the covered strip = C1.*

Both antecedents are **[NOT FOUND]**, and provably so: the disorder is a deterministic scalar with a
monodromy-correlated site-field (axis A), and the clean fixed point is a marginal-`γ` line over a
REM-freezing transition (axis B). Even if forced, the criterion could at best conclude self-averaging
of the **already-owned annealed mean / `Λ₀` slice** (the frozen strip, a `[THM]`), never the full
`N̄ = |Γ|·Λ₀` high-degree sector that IS C1 (`FLAGSHIP` §6, `STATUS_high_degree_line_sector.md`) —
because a relevance verdict is a statement about the *typical* critical behaviour, not the
worst-case extreme `max_{f₂}`. Consistent with the adversarial requirement: Harris gives self-
averaging of the bulk, not of the tail functional. [DERIV]

---

## 4. The Griffiths / infinite-randomness branch — a recurring silhouette, still not a mechanism

The charge's relevant-side picture (dν<2 ⇒ IRFP/Griffiths glass, `{1217,1249,2113,2273,2657}` = rare
Griffiths regions) deserves a fair hearing, because it rhymes with a genuine banked measurement.

**The rhyme is real.** `rem_extreme_value.md` already found the worst case is carried by **rare
deterministic strata** — the `z=0` fixed point (a `10.9σ` outlier the ensemble misses by 4.5 orders)
plus a **Chebotarev sporadic-orbit count `N_sp`** — and named this the "Griffiths points the wrong
way" phenomenon (`mbl_eth_no_glass_transfer.md` §3.2): rigorous Griffiths theory confirms rare
regions dominate the tail, i.e. it is a rigorous account of *why the tail is anomalous*, the
**opposite** of a no-glass guarantee. So the exceptional-primes-as-rare-regions silhouette is a true
recurring structure across the corpus. [GROUNDED + ANALOGY]

**Why it is not a Harris mechanism.** (i) It is the disorder-**RELEVANT** branch — it would predict
C1 **FALSE** (a Griffiths glass), not true; the charge's own fork. (ii) We cannot evaluate `dν` to
know which branch we are on (axis B: no `ν`). (iii) The exceptional primes are a **Chebotarev
splitting condition** — a deterministic arithmetic jump, not random rare regions with a
probability-weighted density — so even the Griffiths-region identification is an [ANALOGY], subject
to the same no-i.i.d.-block foreclosure (axis A). The IRFP/Griffiths picture is a vivid *framing* for
the exceptional primes; it carries no inequality. And the universality of higher-`d`
infinite-randomness criticality is itself an area of active research, so mapping onto it imports open
questions, not theorems. [ANALOGY + CONTESTED-adjacent]

---

## 5. PUN-GUARD audit

| ingredient | pun or mechanism? | ruling |
|---|---|---|
| **fold `x↦x²` as RG decimation** | genuine mechanism | **NOT a pun** — banked as block-spin/norm-map RG (G4, T1). The substrate is real; this is why the route starts stronger than MIPT (whose substrate "measurement" *was* a pun). |
| **`log p` per fold as RG flow of coherence** | genuine mechanism | **NOT a pun** — T1 norm-rigidity, a `[THM]`. |
| **`γ = w/n` as the critical coupling ("pressure")** | genuine, corpus-established | **NOT a pun** — but the fold makes it *exactly marginal* (§2.2), so it is not a conventional relevant/irrelevant coupling. |
| **"Harris criterion" applied to C1** | mechanism with the right SHAPE, but hypotheses fail | **INAPPLICABLE, not a pun** — the annealed-in/quenched-out structure is real; it just needs a random short-range disorder field (absent, axis A) and a finite clean `ν` (absent, axis B). A mechanism whose premises are unmet, not a vocabulary coincidence. |
| **"quantum melting band" for the covered strip** | correct framing (T=0=quenched=ground-state) | **[ANALOGY]** — vivid and correct as pedagogy; carries no transferable inequality. The charge's point that this is the WRONG AXIS for finite-`T` spin-glass theorems (Talagrand above the AT line) is **right** and consistent with `natural_crystal…` §1.2, but "right axis to rule those out" ≠ "a tool that decides C1." |
| **exceptional primes = rare Griffiths regions** | recurring silhouette | **[ANALOGY]** — matches `rem_extreme_value.md`; but Chebotarev-deterministic, not random rare regions; wrong-signed (relevant/glass branch). |

The honest distinction this note draws: unlike MIPT (a pun on "measurement"), the Harris route is
built on a **real RG mechanism correctly identified** — the failure is not vocabulary but
**hypothesis-admissibility**, on precisely the two axes (random short-range disorder; finite clean
`ν`) the deterministic arithmetic object cannot satisfy. That is a cleaner and more informative
foreclosure than an analogy-only verdict.

---

## 6. Status ledger

| # | claim | tag |
|---|---|---|
| 1 | Harris: clean-`ν` `d`-dim transition irrelevant-to-disorder iff `dν > 2` (`α = 2−dν < 0`); `ν` is the CLEAN/pure exponent (annealed-in confirmed) | [VERIFIED src: Harris J. Phys. C 7, 1671 (1974)] |
| 2 | derivation = block-CLT `ΔT_c(ξ) ∝ ξ^{-d/2} < ξ^{-1/ν}`; requires a random short-range spatial disorder field | [VERIFIED src] |
| 3 | CCFS rigorous: disordered-system `ν ≥ 2/d`; needs a random ensemble + FSS correlation length | [VERIFIED src: Chayes–Chayes–Fisher–Spencer, PRL 57, 2999 (1986)] |
| 4 | Weinrib–Halperin: long-range disorder `C(r)∝r^{-a}`, `a<d` ⇒ criterion `aν>2`, `ν=2/a`; needs a definable correlation exponent `a` | [VERIFIED src: PRB 27, 413 (1983)] |
| 5 | quantum Harris uses SPATIAL `d` (disorder ⊥-correlated in imaginary time); relevant ⇒ finite-/infinite-randomness (IRFP, RTFIM/Fisher SDRG) / Griffiths / smeared | [VERIFIED src: Vojta cond-mat/0602312; Fisher PRB 51, 6411] |
| 6 | fold `x↦x²` = genuine RG decimation `μ_n→μ_{n/2}`; `log p` per fold = real flow (T1) | [GROUNDED/THM: G4, T1, `our_hamiltonian.md`] |
| 7 | `μ_n` is 1-D ⇒ `d=1` (1-D decimation chain); forces `T=0` (quantum) transition; effective-`d` ambiguity is non-load-bearing | [DERIV + GROUNDED] |
| 8 | fold makes `γ=w/n` EXACTLY marginal (`γ→γ`, T2 identity) ⇒ line of fixed points, `y_γ=0`, no finite clean `ν` | [DERIV] |
| 9 | `ν=∞`/marginal is NOT "irrelevant"; it means Harris's PREMISE (isolated 2nd-order point, power-law `ξ`) is absent | [DERIV — overclaim guarded] |
| 10 | relevant transition is REM-freezing / entropy-balance ⇒ mean-field, no finite spatial `ν` (2nd route to H2-failure) | [GROUNDED: `rem_extreme_value.md`, `ENTROPY_AND_CRITICAL_TEMPERATURE.md`] |
| 11 | axis (A): disorder = single global deterministic scalar / monodromy-correlated deterministic site-field ⇒ no i.i.d. block, no `a` ⇒ SAME wall | [OBSTRUCTION — = `mbl_eth` §3.1] |
| 12 | axis (A): Harris quenched-ness is intra-sample spatial; C1's is inter-sample over `p` ⇒ orthogonal axes | [DERIV — = `monodromy_layer2` §1 two-quencheds, `mipt` §3.5] |
| 13 | axis (B): no finite clean `ν` ⇒ `dν` undefined ⇒ criterion cannot be evaluated (strikes the annealed-in input) | [DERIV] |
| 14 | Griffiths/IRFP branch: real recurring silhouette (`z=0`+Chebotarev rare strata) but wrong-signed (glass), Chebotarev-deterministic, no inequality | [ANALOGY + GROUNDED: `rem_extreme_value`, `mbl_eth` §3.2] |
| 15 | conditional lemma that WOULD cross the gate: both antecedents [NOT FOUND]; at best would give the owned `Λ₀`/annealed slice, never the `N̄` tail | [DERIV] |
| 16 | **overall: OBSTRUCTION (double, named); Harris inapplicable — same wall on axis A + no clean `ν` on axis B; C1 unchanged [OPEN]** | VERDICT |

---

## 7. Honest outcome (methodology §7) and reconciliation with the four-faces corpus

**Primary: OBSTRUCTION — a double, named obstruction (neutral structural lemma).** The Harris
criterion is a real mechanism with the exactly-right silhouette (annealed-in clean `ν` → quenched-out
relevance without solving the disordered problem — the charge's identification is correct and this
is genuinely the crossing every prior route lacked). It does not apply, for two independent reasons:
**(A)** C1 has no Harris-admissible disorder — a single deterministic prime plus a monodromy-
correlated deterministic site-field, no i.i.d. block, no power-law correlation exponent — which is
**the same wall** the four faces hit (moment/AG, RMT, spin-glass, ETH all stall at annealed because
their theorems control the bulk of an independent-entry ensemble); and **(B)** C1 has no finite clean
`ν` — the fold-RG makes `γ` exactly marginal (a line of fixed points, `y_γ=0`) over a REM-freezing
transition — so the annealed-in input Harris is celebrated for taking **does not exist**. Either is
fatal; (B) is the new content, striking the very feature that made the route hopeful.

**The neutral structural lemma (this note's contribution):**

> **Fifth face of the one wall (critical-phenomena / RG-relevance).** The Harris criterion — the
> unique physics tool that converts a clean (annealed) correlation-length exponent into a verdict on
> quenched-disorder relevance without solving the disordered problem — cannot be applied to C1
> because its two required inputs are exactly the two structures a single deterministic arithmetic
> family lacks: (i) a random, short-range-correlated, spatially-varying disorder field (C1 has a
> global deterministic prime and monodromy-correlated deterministic site-values = no i.i.d. block);
> and (ii) a finite clean correlation-length exponent `ν` from an isolated second-order fixed point
> (the fold-RG has an exactly marginal coupling `γ` over a REM-freezing transition = no finite `ν`).
> The one lever with the right shape has nothing to grip. This does not weaken C1 (no
> unprovability), produces no counterexample, and leaves the standing direct routes — degree-6
> SDP-3 and big-monodromy Layer-2 — untouched.

**Secondary: framing confirmed, no technique.** The "covered strip = T=0 quantum-melting band"
reading is **correct as framing**: the strip IS a quenched (worst-case = ground-state = T=0) object,
so its "melting" is non-thermal/quantum by definition, and the charge is right that this is *why*
finite-`T` spin-glass theorems (Talagrand's absence-of-RSB, proven only above the AT line) are the
wrong axis — they live at `T>0`, the strip lives at `T=0`. That axis diagnosis is a genuine
sharpening (consistent with `natural_crystal…` §1.2, `mbl_eth` §3.1(a)). But "it's a T=0 quantum
critical region" is a *description*, not a *tool*: the quantum-critical machinery that would decide
self-averaging (Harris, SDRG, IRFP) all need the admissible disorder and the finite clean `ν`
foreclosed above. [ANALOGY, sharpened]

**Reconciliation (five faces, one wall).** Consistent with and extending: `monodromy_layer2_
attack.md` (Deligne discrepancy `k`-uniform only to `k=O(log p)`, the AG face);
`quantum_rmt_attack.md` (Tracy–Widom = typical extreme, not worst; the RMT face);
`mbl_eth_no_glass_transfer.md` (no rigorous ETH/no-glass crosses the tail; symplectic class is a
bulk classifier; the ETH/spin-glass face — and the explicit "no i.i.d. block" foreclosure this note
inherits on axis A); `mipt_self_averaging_probe.md` (structural-analogy-only; the MIPT template).
The moment/AG, RMT, spin-glass, and ETH faces all stall because their theorems control the **bulk of
an independent-entry ensemble** and C1's worst case is the **tail of a single deterministic family**.
The **Harris/RG-relevance face** stalls for the same axis-A reason **plus** the axis-B reason that
its transition has no finite clean `ν`. C1 status: **unchanged, [OPEN].** Nothing banked as proved;
no counterexample; the pun-guard held (the RG substrate is real, but `ν=∞`/marginal was NOT misread
as "disorder irrelevant"), and the boundary is sharper: the one tool built to cross annealed→quenched
needs precisely the two structures the object provably lacks.

---

## Sources (verified at source this session)

- A. B. Harris, "Effect of random defects on the critical behaviour of Ising models," J. Phys. C 7,
  1671 (1974) — the criterion `dν>2`, `ν` the clean exponent. [VERIFIED src]
- J. T. Chayes, L. Chayes, D. S. Fisher, T. Spencer, "Finite-Size Scaling and Correlation Lengths
  for Disordered Systems," Phys. Rev. Lett. 57, 2999 (1986) — rigorous `ν ≥ 2/d`. [VERIFIED src]
- A. Weinrib, B. I. Halperin, "Critical phenomena in systems with long-range-correlated quenched
  disorder," Phys. Rev. B 27, 413 (1983) — extended criterion `aν>2`, `ν=2/a`. [VERIFIED src]
- T. Vojta, "Rare region effects at classical, quantum and nonequilibrium phase transitions,"
  J. Phys. A 39, R143 (2006), cond-mat/0602312; and Vojta lecture notes on disordered quantum
  systems — quantum Harris uses spatial `d`; IRFP/Griffiths/smeared classification. [VERIFIED src]
- D. S. Fisher, "Critical behavior of random transverse-field Ising spin chains," Phys. Rev. B 51,
  6411 (1995); infinite-randomness fixed points, cond-mat/9906322 — the SDRG paradigm. [VERIFIED src]
- Corpus: `FLAGSHIP_PROOF_LEDGER.md` §6, `monodromy_layer2_attack.md`, `quantum_rmt_attack.md`,
  `mbl_eth_no_glass_transfer.md`, `mipt_self_averaging_probe.md`,
  `natural_crystal_self_averaging_conjecture.md`, `ENTROPY_AND_CRITICAL_TEMPERATURE.md`,
  `rem_extreme_value.md`, `ethstark_absolute_bits.md`, `self_averaging_gate_after_two_tracks.md`.
