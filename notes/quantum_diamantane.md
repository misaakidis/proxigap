# Quantum Diamantane: a quantum analogue of the compressor, and the melting curve for quantum sources on μ_n

*2026-07-22, quantum-research agent. Charge: resolve the QUANTUM DIAMANTANE open flag
(`machine_quantum_capabilities.md` §C). Does a quantum analogue of Diamantane exist, and does a
melting curve exist for quantum sources on μ_n? Grounded in and not contradicting:
`machine_quantum_capabilities.md`, `mdl_two_part_reading.md`, `it_lens_for_fri_starks.md`,
`inverter_and_helium.md` (the supersolid reading), `pq_security_lens.md`, `crystal_lessons_optimality.md`.
Canon terms per `paper_terminology_policy.md` Amendments 1–6: melting curve, freezing threshold,
condensate, syndrome, decimation step, layer (never "rung"). Diamantane = the lossless compressor of
§9.1, `M ↦ E_w(M) + condensate index` (Amendment 5).*

*Tag key: [VERIFIED source] = confirmed this session against the cited paper/abstract;
[COMPUTED] = a derivation or accounting done this session; [ANALOGY] = a faithful correspondence
asserted, not a theorem; [OPEN] = a gap or a claim not established.*

---

## 0. VERDICT (read first)

**A quantum Diamantane EXISTS, and the melting curve transfers — but the classical object's
*double duty* (one map that both compresses and corrects) SPLITS into two quantum thresholds, and
no-cloning is dissolved (not obstructed) by reversibility.** Precisely, in one sentence each:

1. **[COMPUTED] The compressor exists as a coherent isometry.** The classical fact that `E_w` is
   *injective on `w`-sparse supports above the melting curve* (unique decoding / the algebraic
   Nyquist–Prony rate `2w`) is exactly the condition for the map `V:|M⟩ ↦ |E_w(M)⟩` to be an
   **isometry**. A reversible classical map lifts to a quantum unitary on the subspace it spans, so
   `V` is a genuine coherent compressor of superpositions over sparse supports into `2w` qudits.
   **Its existence boundary IS the classical melting curve, sharp and identical.**

2. **[COMPUTED] No-cloning is dissolved, not violated.** The task's stated obstruction — classical
   decompression *clones* the recovered `M`; a quantum version cannot — is handled because
   decompression is `V†` (coherent Berlekamp–Massey run in reverse): it **restores** `|M⟩` from
   `|E_w(M)⟩` without ever producing a second copy. Reversible restoration replaces read-out-and-copy.
   This is the exact "syndrome extraction + correction rather than read-out" the charge anticipated.

3. **[VERIFIED source + COMPUTED] The classical unification splits into two thresholds.** Classically
   Diamantane is *one* object because the sparse `M` is treated as an error pattern and its syndrome
   is simultaneously the compressed form and the decoder input. Quantumly these separate:
   - **rate** is governed by **Schumacher's threshold = von Neumann entropy `S(ρ)`**, and is only
     *asymptotically* faithful (fidelity → 1, not exactly lossless at finite `n`);
   - **correction** is governed by the **Knill–Laflamme distance `2w+1`** of the Galois-qudit RS code.
   The coherent isometry sits at the correction threshold (rate `2w` qudits, opacity price ≈ 2, exactly
   the classical figure); reaching the Schumacher floor `S(ρ)` is the **quantum analogue of Conjecture
   C1** — CLOSED as forced for exact linear `V` (`quantum_c1_probe.md`); residual OPEN only
   if the syndrome/composable interface is dropped.

4. **[VERIFIED source + ANALOGY] The supersolid claim is coherent and half-realized — its precise
   failure is Eastin–Knill.** "Quantum Diamantane = a QEC code on μ_n whose syndrome is the compressed
   form and whose transversal gates are the supersolid (frictionless) updates" is a coherent object,
   and the closest known code family is exactly the **Aharonov–Ben-Or quantum polynomial code =
   Galois-qudit Reed–Solomon CSS code over `F_p` on our domain** (`machine_quantum_capabilities.md`
   §C). Non-demolition stabilizer syndrome extraction IS the rigid-lattice-with-undisturbed-flow
   (supersolid) property, made literal. But "**all** logical updates are frictionless transversal
   operations" is **OBSTRUCTED by the Eastin–Knill theorem**: no code has a universal transversal gate
   set. Some updates must leave the transversal regime (code switching / magic-state injection) — a
   genuine "phase change," the precise located limit of the supersolid picture.

**Bottom line: [NEW-OBJECT, assembled from named literature, with one genuinely new named map (the
coherent Diamantane isometry) whose existence threshold = the classical melting curve]. Not
obstructed; no-cloning dissolved by reversibility. Two honest limits: Schumacher-optimality is the
quantum C1 closed as [FORCED] for exact linear `V` (`quantum_c1_probe.md`), and universal
frictionless updates are barred by Eastin–Knill [VERIFIED].** Sequel placement in §4.

*Addendum 2026-07-24:* (i) existence boundary [MEASURED] on `(n=8,p=17)` —
injective at `L=2w`, collisions at `L=2w−1`
(`quantum_diamantane_isometry_measured.md`); (ii) quantum C1 [FORCED opacity 2 for exact
linear] — Singleton/kernel distance, not an arithmetic conjecture
(`quantum_c1_probe.md`); unrestricted flat sparse sources reach `S(ρ)` by reversible
enumeration (nonlinear; drops the Diamantane interface); (iii) `E_w` Shor/HSP followup
[KILLED] (`quantum_Ew_attack_probe.md`).*

---

## 1. FOUNDATIONS, verified at source

### 1.1 Schumacher compression — what replaces `H`, and what "lossless above threshold" means

[VERIFIED source] The quantum source coding theorem (Schumacher 1995; Jozsa–Schumacher 1994) replaces
Shannon entropy `H` with the **von Neumann entropy `S(ρ) = −Tr[ρ log₂ ρ]`**. For an i.i.d. source `ρ`,
`n` signals compress to `n·S(ρ)` qubits with fidelity → 1 as `n → ∞` (achievability), and no scheme
using `n(S(ρ)−δ)` qubits keeps fidelity bounded away from 0 (converse). The mechanism is projection
onto the **typical subspace** of dimension `2^{nS(ρ)}`, coded while its orthogonal complement is
discarded.

**Crucial difference from classical Diamantane, stated honestly.** Schumacher is *asymptotically*
faithful, **not exactly lossless at finite block length** ("faithful only in the asymptotic limit; many
have asked whether finite-case lossless compression is possible"). Classical Diamantane is *exactly*
lossless above the melting curve (`crystal_lessons_optimality.md` lesson 2: no half-crystal). So the
"lossless above a threshold" language transfers only in the asymptotic-fidelity sense for the *rate*
question — and this is exactly why the exact-recovery boundary must come from somewhere else (the
QEC distance, §2.2), not from Schumacher.

### 1.2 Quantum polynomial / RS codes — the evaluation domain is OUR domain

[VERIFIED source: Aharonov–Ben-Or STOC'97; errorcorrectionzoo.org/c/galois_polynomial] The
Aharonov–Ben-Or polynomial code is a **Galois-qudit CSS code over `F_p`** built from two Reed–Solomon
codes: a superposition over all degree-`d` polynomials, each party holding the evaluation at a distinct
point of `F_p∖{0}`. Confirmed structural facts:

- **`q = p > n` is required** (field size strictly exceeds code length); evaluation points are `n`
  distinct points of `F_p^×`. Parameters `[[n,k₂,d]]_p` with `d = min(n−k₁+1, k₁−k₂+1)` — the quantum
  Singleton/MDS form.
- **[COMPUTED] Our `μ_n ⊂ F_p^×` with `n | p−1` is exactly such a domain**, and the requirement `p > n`
  is precisely the corpus's **domain-limited regime `log p ≫ log n`** (`it_lens_for_fri_starks.md` §1,
  Term 2) — i.e. the regime *above the melting curve*. **2-power multiplicative domains ARE usable** as
  the evaluation domain of a Galois-qudit RS code; the very condition that makes the quantum code well
  defined (`p > n`) is the condition under which Diamantane is lossless. The domain structure the
  classical campaign built is, verbatim, an admissible quantum-code evaluation domain.
- The polynomial codes are the ones Aharonov–Ben-Or chose *because* of their algebraic manipulability
  (Fourier and product gates by concatenation + degree reduction) — foreshadowing §3's transversal
  discussion.

### 1.3 Quantum syndrome decoding — non-demolition extraction IS the supersolid property

[VERIFIED source: QuEra/PostQuantum glossaries; surface-code QND parity measurement] Stabilizer syndrome
extraction entangles data qudits with ancillas and measures the ancillas, yielding classical syndrome
bits that **reveal the error without collapsing the logical state** — quantum non-demolition (QND)
parity measurement. "A flip in a check result tells the decoder an error hit a nearby qubit *without
revealing the logical 0/1*."

**[ANALOGY, tight] This is the quantum supersolid property, made literal.** `inverter_and_helium.md`
reads Diamantane as a supersolid: *rigid* (committed, verifiable syndrome lattice) AND *flowing*
(frictionless O(log n) linear updates through the syndrome). QND syndrome extraction is exactly this
combination for quantum data: the stabilizer group is the rigid code lattice; the logical information
flows through it **undisturbed** while the syndrome is read. The classical statement "syndrome extraction
without collapsing the encoded data" — which the charge identifies as the whole point of QEC — is the
quantum-native form of "rigid code lattice + information flowing undisturbed."

---

## 2. THE QUANTUM MELTING CURVE

### 2.1 The construction: the coherent Diamantane isometry [COMPUTED]

Let the source be a **superposition over `w`-sparse supports** on `μ_n` over `F_p`:
`|ψ⟩ = Σ_M α_M |M⟩`, where `M` ranges over `w`-sparse configurations (`w` positions in `μ_n`, `w` values
in `F_p^×`) and `|M⟩` are orthonormal computational-basis states. This is the honest quantum lift of the
classical melting-curve source (`SESSION_2026-07-22_dialogue_captures.md` §1: a `w`-sparse *vector* over
`F_p`).

Define `V:|M⟩ ↦ |E_w(M)⟩`, where `E_w(M) = (p_1,…,p_{2w})` are the `2w` power-sum syndromes (canon: the
`E_w` map, `it_lens_for_fri_starks.md`).

> **[COMPUTED] `V` is an isometry ⟺ `E_w` is injective on `w`-sparse supports ⟺ we are above the
> melting curve (freezing threshold, and `p > n` domain-limited).** Injectivity sends the orthonormal
> `{|M⟩}` to orthonormal `{|E_w(M)⟩}`, so `V` preserves inner products: an isometry onto a `2w`-qudit
> image. Below the melting curve two supports share a syndrome, `V` is not invertible, cannot be
> completed to a unitary, and the compressor fails — a **sharp, exact-existence boundary, identical to
> the classical one.**

Physical realization is textbook reversible computing: compute `E_w` coherently into `2w` ancilla qudits,
then **uncompute** `|M⟩` by the reversible Berlekamp–Massey/Prony decoder (available *because* `E_w` is
injective above the curve). This is Bennett uncomputation; the net unitary compresses `span{|M⟩}` into
`2w` qudits. `inverter_and_helium.md` already records "Diamantane IS Prony's method; the melting curve at
`2w` is the algebraic Nyquist rate for sparsity" — the quantum isometry is Prony run *coherently*.

### 2.2 Rate, opacity price, and the split of the two thresholds [COMPUTED + VERIFIED source]

Rate accounting (scratch-verified this session):

- Source entropy of the flat sparse-vector ensemble: `S(ρ) ≈ log₂ C(n,w) + w·log₂(p−1)`, which in the
  domain-limited regime `log p ≫ log n` tends to `w·log₂ p`.
- The isometry emits `2w` qudits over `F_p` = `2w·log₂ p` bits.
- **Opacity price ≈ 2, exactly the classical figure** (`mdl_two_part_reading.md` §1). The quantum
  compressor inherits the classical rate and the classical opacity price with no change.

The **two thresholds now separate** (they coincide only in the classical single-object Diamantane):

| threshold | governs | quantum status | classical counterpart |
|---|---|---|---|
| **Knill–Laflamme distance `2w+1`** (= Galois-qudit RS `d`) | exact recovery / correction of `w` errors; existence of the isometry | sharp, exact; = the melting curve | the `2w` syndrome / unique-decoding boundary |
| **Schumacher `S(ρ)`** (von Neumann entropy) | the *optimal* qudit rate | asymptotic-fidelity sharp; **the isometry does NOT reach it** (sits at `2w`, opacity 2) | the entropy floor `w·log₂ p`; Diamantane's opacity price above it |

**[CLOSED — quantum C1 for exact linear `V`; `quantum_c1_probe.md`.]** Exact global
`F_p`-linear recovery of all `w`-sparse vectors forces `r ≥ 2w` (kernel distance + Singleton;
RS attains). Measured sharp on the hydrogen atom
(`quantum_diamantane_isometry_measured.md`). Not an Ancheta converse and not a self-averaging
question. Unrestricted route to `S(ρ)`: reversible enumeration of the sparse alphabet
(nonlinear; opacity → 1 flat) — quantum supplies no extra leverage. Residual [OPEN] only if one
demands both entropy rate *and* the syndrome/composable Diamantane interface (constrained
variant). Knill–Laflamme/CSS govern correction, not source-compression rate.

### 2.3 What EXISTS in the literature vs what is new [VERIFIED source]

Honest inventory of the neighbourhood:

- **Quantum compressed sensing** (Gross–Liu–Flammia–Becker–Eisert 2010; Flammia et al. 2012) recovers
  **low-rank density matrices** in `O(rd log²d)` settings via nuclear-norm minimization/RIP. **This is
  not the quantum-Diamantane object**: it is *tomography* (many copies → a classical description of a
  low-**rank** state), not coherent compression of a single sparse-**support** superposition. It is
  cloning-friendly by construction (it consumes copies).
- **Sparse quantum state tomography** (learning a uniform superposition over `k` unknown basis states)
  has sample complexity `O(s/ε²·log(s/δ))`, `s` = sparsity — a real sharp threshold *in the number of
  copies*, again in the read-out/tomography regime. Compressed-sensing sample bounds `O(2^d sn)` for
  sparse low-degree phase states (Arunachalam et al.) are the closest "sparsity → threshold" quantum
  results.
- **What is NEW here:** the **coherent, single-copy, reversible** compressor `V` that preserves
  superposition and entanglement with a reference, whose existence threshold is the *arithmetic* melting
  curve on `μ_n` (not a copy-count threshold). The literature's sparse-quantum results all live on the
  tomography (many-copy, read-out) side; the coherent isometry on `μ_n` is the object none of them
  supplies, and it is exactly the one no-cloning forces you toward (§0.2). The building blocks
  (reversible-map → unitary lifting; RS syndrome injectivity; QND extraction) are each standard, so this
  is an **assembly**, not a new theorem — but the assembled map is not named in the literature.

---

## 3. THE QUANTUM SUPERSOLID CLAIM

**The claim to test:** *quantum Diamantane = a QEC code on μ_n whose syndrome IS the compressed form and
whose transversal gates ARE the supersolid updates.*

### 3.1 Where it holds [VERIFIED source + ANALOGY]

- **Rigid syndrome lattice:** the stabilizer group of the Galois-qudit RS / Aharonov–Ben-Or polynomial
  code on `μ_n` (§1.2). Exists, on our exact domain, in the exact `p > n` regime.
- **Syndrome without collapse = frictionless flow through a rigid lattice:** QND stabilizer extraction
  (§1.3). This is the supersolid combination, literal.
- **Syndrome IS the compressed form:** holds under the **sparse-support-as-error-pattern encoding**
  (§2.1): treat `M` as the error, and `V:|M⟩↦|E_w(M)⟩` makes the (coherent) syndrome the compressed form.
  Note the honest caveat — in *ordinary* QEC the syndrome of a valid codeword is trivial (all-zero) and
  the logical data is *invisible* to it; the compression reading requires the Diamantane frame where the
  data itself is the error pattern being syndromed. That frame is exactly Ancheta syndrome-source-coding
  (`mdl_two_part_reading.md` §2.5) lifted coherently.
- **Transversal gates as frictionless updates:** the classical O(log n) linear/homomorphic syndrome
  update (`inverter_and_helium.md`) has a genuine quantum counterpart — **transversal logical gates act
  on encoded data without decoding**, the frictionless-flow-through-the-rigid-lattice move. Polynomial/RS
  codes were chosen by Aharonov–Ben-Or precisely for their rich manipulable (largely transversal) gate
  structure (§1.2). To this extent the supersolid update picture is *realized* by the code family.

### 3.2 The precise failure: Eastin–Knill [VERIFIED source]

> **[VERIFIED source: Eastin–Knill, PRL 2009, arXiv:0811.4262] No quantum error-correcting code admits a
> *universal* set of transversal gates.** The transversally implementable logical group is finite, hence
> non-universal.

**Located failure of the supersolid claim.** "**All** logical updates are frictionless transversal
operations" is false by Eastin–Knill. A CSS/RS code gives the Clifford-like layer transversally
(frictionless), but at least one gate (e.g. the non-Clifford `T`) requires leaving the transversal regime
— **code switching or magic-state injection**. In the supersolid image this is a genuine **phase change**:
a step where the rigid lattice must locally melt/deform and re-form, not a frictionless glide. So:

- The **compression + correction + Clifford-layer updates** are frictionless (supersolid) — this is real.
- **Universal computation on the compressed form is NOT frictionless** — Eastin–Knill forbids it; the
  non-transversal gate is the defect-mediated, dissipative step. This is the exact analogue of the
  corpus's own defect/exceptional-prime honesty (`crystal_lessons_optimality.md` lesson 3): perfect
  frictionless order cannot be total; a bounded population of costly steps is thermodynamically forced.

This is a satisfying convergence: the classical theory *already* says optimality holds only up to a
classified sparse defect population; Eastin–Knill is the quantum theorem that *forces* the corresponding
sparse non-frictionless population on the update side.

---

## 4. VERDICT and sequel placement

**VERDICT: [NEW-OBJECT, assembled — with named requirements]. Not [OBSTRUCTED]; and not simply [EXISTS
under another name], because the coherent single-copy compressor on `μ_n` is not the low-rank/tomography
object the "quantum compressed sensing" literature supplies.**

Exact requirements for quantum Diamantane, stated as a specification:

1. **Domain:** `μ_n ⊂ F_p^×`, `n | p−1`, `p > n` — the Galois-qudit RS evaluation domain, = the
   domain-limited / above-melting-curve regime [VERIFIED source: `p>n` requirement].
2. **The compressor:** the coherent isometry `V:|M⟩↦|E_w(M)⟩`, existing **iff `E_w` is injective on
   `w`-sparse supports** (= above the melting curve), realized by coherent-`E_w` + reversible
   Berlekamp–Massey uncomputation [COMPUTED].
3. **Decompression is `V†`** (reversible restoration), which is *why* no-cloning is respected — no second
   copy is ever formed [COMPUTED].
4. **Rate = `2w` qudits, opacity price ≈ 2** for exact linear `V` — [FORCED]
   (`quantum_c1_probe.md`); entropy floor needs dropping the syndrome interface.
5. **Correction threshold = Knill–Laflamme distance `2w+1`** of the code — distinct from the Schumacher
   *rate* threshold; the classical single-object coincidence splits [VERIFIED source + COMPUTED].
6. **Supersolid updates = transversal logical gates**, frictionless up to the **Eastin–Knill** ceiling;
   universal computation needs a code-switching "phase change" [VERIFIED source].

Closest known code family: **Aharonov–Ben-Or quantum polynomial codes = Galois-qudit Reed–Solomon CSS
codes over `F_p`** — already named in `machine_quantum_capabilities.md` §C as "quantum crystals on our
lattice"; this note confirms they are the exact carrier and pins the six requirements.

**Sequel placement.** This is a *sequel*, not a section of "Information Crystals." Candidate: a follow-up
"**Quantum information crystals**" (or an appendix-to-sequel), whose spine is the one clean theorem-shaped
statement — *the coherent Diamantane isometry on `μ_n` exists exactly above the classical melting curve* —
framed by (i) Schumacher/Knill–Laflamme threshold split, (ii) QND extraction = quantum supersolid, (iii)
Eastin–Knill as the update-side defect law. It reuses the paper's melting-curve machinery unchanged and
adds no new classical mathematics; its one open engine is the quantum C1, which is the classical C1 read
in the von Neumann register. Do **not** fold it into the main paper: it depends on Schumacher/CSS
apparatus outside the paper's self-imposed scope, and the honest status of its rate-optimality is the
same open conjecture wearing a quantum coat.

---

## 5. Ledger of claims

| # | claim | tag |
|---|---|---|
| 1 | Schumacher: `H → S(ρ)` von Neumann entropy; rate `S(ρ)`; typical-subspace; **asymptotic** fidelity, not exact | [VERIFIED source] |
| 2 | Aharonov–Ben-Or polynomial code = Galois-qudit RS CSS over `F_p`; requires `q=p>n`; distinct points in `F_p^×` | [VERIFIED source] |
| 3 | `μ_n` (`n∣p−1`, `p>n`) is an admissible quantum-RS domain; `p>n` = domain-limited = above the melting curve | [COMPUTED] |
| 4 | QND stabilizer syndrome extraction reveals errors without collapsing logical data = the supersolid property, literal | [VERIFIED source + ANALOGY] |
| 5 | `V:|M⟩↦|E_w(M)⟩` is an isometry ⟺ `E_w` injective on `w`-sparse supports ⟺ above the melting curve; sharp, identical boundary | [COMPUTED] |
| 6 | No-cloning dissolved: decompression = `V†` (reversible BM), restores `|M⟩` with no second copy | [COMPUTED] |
| 7 | Rate `2w` / opacity ≈2 for exact linear `V` [FORCED]; unrestricted flat → `S(ρ)` by enumeration | [COMPUTED; probe] |
| 8 | Two thresholds split: Knill–Laflamme distance `2w+1` (correction/existence) vs Schumacher `S(ρ)` (rate) | [VERIFIED source + COMPUTED] |
| 9 | Quantum compressed sensing / sparse tomography = low-rank / many-copy / read-out regime — NOT the coherent object | [VERIFIED source] |
| 10 | Supersolid updates = transversal logical gates; frictionless up to **Eastin–Knill**; universal comp. needs code-switching "phase change" | [VERIFIED source + ANALOGY] |
| 11 | Verdict: NEW-OBJECT assembled from named parts; not obstructed; closest family = Aharonov–Ben-Or / Galois-qudit RS | [COMPUTED] |

## 6. Sources (this session)

- Schumacher compression / von Neumann entropy / typical subspace / asymptotic fidelity:
  Wilde lecture notes (dias.ie), UIO MAT4430 lecture 9, arXiv:1604.07450 (Quantum Shannon Theory). [VERIFIED source]
- Aharonov–Ben-Or polynomial codes = Galois-qudit RS CSS over `F_p`, `q>n`, evaluation in `F_p^×`,
  `d=min(n−k₁+1,k₁−k₂+1)`: errorcorrectionzoo.org/c/galois_polynomial; Aharonov–Ben-Or STOC'97
  (arXiv:quant-ph/9906129). [VERIFIED source]
- QND stabilizer syndrome extraction without collapse: QuEra glossary, postquantum.com B.2, surface-code
  parity-measurement literature. [VERIFIED source]
- Quantum compressed sensing / sparse-state tomography sample complexity: Gross et al. 2010
  (arXiv:0909.3304 lineage), Flammia et al. 2012 (arXiv:1205.2300), sparse-state learning
  `O(s/ε² log)` and Arunachalam et al. phase-state bounds. [VERIFIED source]
- Eastin–Knill (no universal transversal gate set): PRL 2009, arXiv:0811.4262. [VERIFIED source]

## 7. Caveats and non-claims

- **The isometry is not Schumacher-optimal.** It sits at the forced `2w`/opacity-2 linear point;
  reaching `S(ρ)` requires leaving the syndrome interface (`quantum_c1_probe.md`).
- **"Lossless above the curve" is exact only for *existence/correction* (Knill–Laflamme), asymptotic for
  *rate* (Schumacher).** Do not merge the two the way the classical single object invites.
- **The supersolid update picture is bounded by Eastin–Knill**; "frictionless" covers compression,
  correction, and the transversal (Clifford-like) layer only, never universal computation.
- **This note asserts an assembly, not a new theorem.** Each part is standard; the named coherent map on
  `μ_n` and the melting-curve = isometry-existence identification are the contribution, both [COMPUTED].
- **`E_w` Shor/HSP (`pq_security_lens.md` §3c):** CLOSED [KILLED] —
  `quantum_Ew_attack_probe.md`. Residual: no general no-algorithm theorem (DQI not reduced).
