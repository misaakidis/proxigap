# The band as a lossless-compression margin: FRI-fold reversibility, Landauer, Schumacher — synthesis + pun-guard

*2026-07-23, SYNTHESIZER (Opus depth). Charge (user's framing, sharpened): formalize the physical
reading in which (1) the FRI fold is a **reversible FFT butterfly = lossless compression by 2**, the
protocol lossy only at the verifier's random-combination step, Bennett-reversibilized by the
transcript; (2) the covered-strip deficit `γ* = (1−ρ)−δ*` is a **Landauer floor** — how far short of
the Shannon limit you must stay to remain losslessly/uniquely decodable; (3) a quantum
(Schumacher/von-Neumann) version. Adjudicate honestly what it delivers. **EXTENDS, does not
duplicate:** `landauer_adjudication.md` (the "is it Landauer?" final ruling — log2/log p/probability
are three different objects; kT·ln2 NOT-APPLICABLE), `johnson_landauer_residual_entropy.md`
(`log₂Λ_max` = residual entropy = C1-as-sub-extensive), `mdl_two_part_reading.md` (Diamantane = crude
two-part MDL code), `quantum_rmt_attack.md` (quantum Singleton = erasure/unique-decoding, misses the
list band), `fri_deployment_benchmark.md` / `ethstark_absolute_bits.md` (γ* = (1+log₂n)/(2log₂p), the
covered strip, GATED-on-C1 for the fold sector). Method: `RESEARCH_METHODOLOGY.md` §4 (admissibility),
§5 (PUN GUARD). No commit; orchestrator commits.*

**Tags.** `[THM]` proved/Lean · `[DERIV]` exact from our objects · `[VERIFIED src]` confirmed at
primary literature this session · `[GROUNDED]` rests on a corpus theorem/measurement · `[ANALOGY]`
real structural parallel, currency named, no mechanism transferred · `[PUN]` shared word/number, no
shared mechanism · `[FENCE]` binding refusal · `[OPEN]`.

---

## 0. VERDICT — read first: **A (clean applied-side synthesis; does not crack C1 — it re-encodes)**

> **The Landauer/compression reading is a genuine, bankable APPLIED-SIDE reframing** — it correctly
> names the FRI fold's shared reversible primitive and reframes the covered band as the
> **soundness margin of the fold-compressor**, unifying the two artifacts (Diamantane-syndrome and
> Crystalline-FRI) as two readings of the same μ_n radix-2 decimation algebra. **But on C1 it
> RE-ENCODES:** "entropy production of the fold = residual list entropy `log₂Λ_max` = the same
> object," and *self-averaging of that entropy production IS C1 restated* (already the standing
> reading, `johnson_landauer_residual_entropy.md` §3). No new lemma, nothing conditional-new. So the
> default honest outcome holds: **clean applied reframing, C1 untouched.**
>
> **Three components of the user's thesis fail the pun-guard and are fenced (C-graded), which is what
> keeps the A-synthesis honest:**
>
> 1. **"Lossless compression by 2" is a category error.** The reversible butterfly
>    `f ↦ (f_e, f_o)` is **dimension-preserving** (`k = k/2 + k/2`) — it re-indexes losslessly and
>    does **not** compress. The 2× degree reduction happens only at the **lossy** projection to
>    `g_α = f_e + α f_o` (dim `k → k/2`). You get *either* lossless-non-compressing *or*
>    compressing-lossy — never both in one step. `[DERIV — pun caught]`
> 2. **"1 bit/query erased" conflates two different numbers** (exactly the `log 2` vs `log p` split
>    already banked in `landauer_adjudication.md` §2). The `1` bit is the **geometric** 2-to-1 sign
>    ambiguity of `x ↦ x²` (which preimage `{x,−x}`); the information the projection actually drops
>    per round is a whole degree-`k/2` polynomial `= (k/2)·log₂p` **field** bits. `[DERIV]`
> 3. **The quantum/Schumacher leg re-derives the ERASURE (unique-decoding) regime and misses the
>    list band** — the quantum-Singleton wall of `quantum_rmt_attack.md`. Schumacher bottoms at the
>    von Neumann entropy = the *erasure/distance* threshold; the past-Johnson list band is a
>    different object it does not see. Quantum reframing = `[PUN]` for the band. `[VERIFIED src +
>    GROUNDED]`
>
> **On γ* as a "Landauer floor":** the reading **reproduces the formula's shape and gives every
> factor an honest information-theoretic name** (numerator `1+log₂n` = base + fold depth = number of
> erasure rounds; denominator `2log₂p` = 2-to-1 arity × per-symbol field entropy/coherence), **but
> the derivation that actually produces γ* is the corpus's union-bound norm-rigidity chain
> (`log p`/rung × `log n` rungs), not an independent Landauer/rate-distortion computation.**
> "Landauer floor" is an *evocative relabel of the rigidity margin*, not a new route to it —
> **reproduces-the-shape, relabels-the-mechanism**, between "reproduces" and "merely rhymes."
> `[DERIV + ANALOGY]`
>
> **Bennett-reversibility of FRI is TRUE but not load-bearing:** the prover's transcript (Merkle
> roots + Fiat-Shamir) *is* a Bennett history tape, so the prover is a globally reversible
> computation dissipating no logical `kT` — but **prover reversibility ⊥ verifier soundness.** The
> content of the band lives entirely on the verifier side (the *soundness of a lossy reduction*),
> which Bennett's theorem says nothing about. Correct observation, wrong side of the protocol for
> the band. `[VERIFIED src + FENCE]`

**One sentence.** *The fold shares one reversible primitive (the radix-2 butterfly) with the FFT and
with Diamantane's syndrome map — a real, unifying, applied-side fact; but the band is the
soundness margin of the fold's **lossy** step, reproduced by union-bound rigidity and only relabelled
(not re-derived) as a Landauer floor, and its self-averaging is C1 verbatim — so this cracks nothing,
it re-encodes, cleanly.*

---

## 1. The four physics/IT statements, at source

All four verified at primary/authoritative source; (i)–(ii) re-pinned this session, (iii)–(iv) already
at-source in the corpus and re-cited.

**(i) Landauer's principle** `[VERIFIED src: Landauer, IBM J. Res. Dev. 5, 183 (1961); Bérut et al.,
Nature 483, 187 (2012) saturating it quasistatically]`. Erasing one bit of information in a memory
coupled to a heat bath at temperature `T` dissipates **`≥ kT ln 2`** joules. It prices a *logically
irreversible, in-place* operation, and requires all of: a physical substrate, a thermal reservoir, a
temperature `T`, and an actual reset event.

**(ii) Bennett reversible computation** `[VERIFIED src, re-confirmed this session: Bennett, "Logical
Reversibility of Computation," IBM J. Res. Dev. 17, 525 (1973)]`. *Any* irreversible Turing machine
can be embedded in a **reversible** one by keeping a **history tape** and running compute–copy–
uncompute, leaving only (input, output); such a machine has **no thermodynamic lower bound** on
dissipation — it can run "dissipating considerably less than `kT` per logical step." **Corollary
(load-bearing here):** a many-to-one function is *not* itself an erasure; the Landauer cost is
incurred only where the history needed to invert it is actually discarded. Logical irreversibility and
thermodynamic irreversibility are independent.

**(iii) Schumacher noiseless quantum coding** `[VERIFIED src, this session: B. Schumacher, "Quantum
coding," Phys. Rev. A 51, 2738 (1995)]`. For an ensemble of pure signal states with density operator
`ρ`, the **von Neumann entropy `S(ρ) = −Tr ρ log ρ`** equals the number of qubits per signal needed
to represent the source with fidelity `→ 1` — the quantum lossless-compression floor (holds whether
or not the signal states are orthogonal; `S(ρ) < 1` for non-orthogonal states). The exact quantum
analogue of Shannon's source-coding theorem.

**(iv) Quantum Singleton / AME** `[VERIFIED src, corpus `quantum_rmt_attack.md` §3, §6; Knill–
Laflamme; Rains; Huber et al.]`. A quantum `[[n,k,d]]` code obeys `d ≤ (n−k)/2 + 1`; AME / perfect
tensors saturate it = quantum-MDS. The property it certifies is **distance = optimal erasure
correction = the unique-decoding radius** — *not* a list-size bound past Johnson.

---

## 2. Claim (1): the fold as a reversible butterfly — adjudicated

**The bijection is real and is the DIT-FFT butterfly.** `[DERIV, VERIFIED — standard]` Write a degree
`<k` polynomial by even/odd parts: `f(x) = f_e(x²) + x·f_o(x²)`, with `f_e, f_o` of degree `<k/2`. On
`μ_n` (`x ↦ x²` maps `μ_n` 2-to-1 onto `μ_{n/2}`), the map

```
    Φ :  RS_{<k}(μ_n)  ⟶  RS_{<k/2}(μ_{n/2}) × RS_{<k/2}(μ_{n/2}),      f ↦ (f_e, f_o)
```

is a **linear bijection** — the decimation-in-time FFT butterfly, entropy-preserving, zero logical
erasure. This part of the thesis is exactly correct and is the shared reversible primitive.

**But three sharp corrections keep it honest (pun-guard):**

- **[category error] `Φ` does not compress.** `dim = k = k/2 + k/2` on both sides. The butterfly is a
  *reindexing*, not a compressor. "Reversible = lossless compression by 2" fuses two different steps:
  the reversible step (`Φ`) is dimension-preserving; the *compression* (degree `k → k/2`) is the
  **lossy** verifier fold `(f_e, f_o) ↦ g_α := f_e + α f_o`, a rank-`k/2` projection with a
  `k/2`-dimensional kernel. So the object is **lossless-XOR-compressing**, never both at once. The
  honest statement: *FRI is a **sound reduction** (degree-halving) whose lossy step's error is exactly
  the proximity gap* — not a lossless code. `[DERIV — pun caught]`

- **[two-numbers] the lossy step is not "1 bit."** `landauer_adjudication.md` §2 already separated
  `log 2` (geometric fold arity, the `{x,−x}` sign — a genuine 1 bit of logical irreversibility) from
  `log p` (an arithmetic/field quantity). The user's "1 bit/query" names the geometric `log 2`; the
  polynomial information the projection `g_α` actually drops per round is a full degree-`k/2` function
  `= (k/2)·log₂p` field bits. Conflating them re-imports precisely the `log2`↔`logp` pun the corpus
  already fenced. `[DERIV, GROUNDED]`

- **[wrong side] Bennett-reversibility is true but orthogonal to the band.** The prover's Merkle
  commitments + Fiat-Shamir challenges *are* a Bennett history tape: FRI-prove is a globally
  reversible computation (nothing is erased in place; every intermediate oracle is retained and
  committed), so the *prover* has no logical-erasure floor — correct, and a pretty observation.
  **But the band is a VERIFIER-side soundness quantity**, and Bennett's theorem prices *dissipation of
  a computation*, saying nothing about *the soundness of a probabilistic reduction*. Soundness is
  consistency-checking of the committed record (right, per the thesis), and consistency-checking has a
  **false-accept probability** — the proximity-gap error — which is the whole subject. Prover
  reversibility ⊥ verifier soundness; the band lives entirely on the latter. `[VERIFIED src + FENCE]`

**Net on (1):** the reversible-butterfly identification is a genuine, clean structural fact
`[DERIV]`; the "lossless compression by 2," the "1 bit/query," and the "reversibility is the point"
readings are each a pun/category-slip already fenced in the corpus. What survives and is *useful*: the
butterfly is the **shared kernel of both artifacts** (§5).

---

## 3. Claim (2): γ* as a compression deficit — from-scratch derivation attempt

**Target** (`fri_deployment_benchmark.md` R1, `audit_norm_per_rung_PROMOTED.md`):
`δ* = 1−ρ−γ*`, with

```
    γ*  =  (1 + log₂ n) / (2 log₂ p).
```

The thesis wants this to *be* `capacity − provable-lossless-radius = (fold-erasure entropy log n)/
(coherence log p)`, a Landauer floor. I attempt the accounting from scratch and report where it lands.

**The accounting that reproduces the shape.** FRI runs `L = log₂ n` rounds (degree `n → 1`). Each
round is the 2-to-1 fold; two distinct list-members `c ≠ c′` are *accidentally merged* by the random
projection `g_α` iff their difference folds into the low-degree agreement — a Schwartz–Zippel/
proximity event of probability `≲ (candidates)/|𝔽|` with `|𝔽| = p`. To keep the whole `log n`-round
descent **injective on the worst-case list** (i.e. to keep the reduction *sound* = "losslessly
invertible given the transcript"), take a union bound over the `L = log₂ n` rounds; the per-round
suppression is `log₂ p` (one field symbol's worth of coherence), and the 2-to-1 arity forces only
`⌈w/2⌉` of the collision constraints — the **½**. Balancing accumulated risk against field coherence,
the slack you must hold below capacity is

```
    γ*  ≈  (base + fold-depth) / (arity × per-symbol field entropy)
        =  (1 + log₂ n) / (2 · log₂ p).                                   ✓  reproduces the shape
```

**The dictionary (each factor gets an honest name):**

| factor in γ* | information-theoretic meaning | status |
|---|---|---|
| `log₂ n` (numerator) | **fold depth** = number of decimation rounds = number of erasure events in the descent | genuine `[DERIV]` |
| `1` (numerator) | the base round / the single leading collision term | genuine `[DERIV]` |
| `log₂ p` (denominator) | **per-symbol field entropy** = "coherence": how many bits one `𝔽_p` symbol suppresses a collision by | genuine `[DERIV]` |
| `2` (denominator, the ½) | the **2-to-1 fold arity** (`⌈w/2⌉` forced constraints) | genuine `[DERIV]` |

**The honest verdict: reproduces-the-shape, relabels-the-mechanism.** Every factor *does* carry a
correct IT meaning — this is more than a rhyme. **But the derivation that produces γ* is the corpus's
own union-bound / norm-rigidity chain** (`audit_norm_per_rung_PROMOTED.md`: each rung's integer norm
`N = Res(Φ_{n_r}, f)` gains one factor `p` per forced zero, `v_p(N) ≥ ⌈w_r/2⌉`, chained over `log n`
rungs against the archimedean ceiling). That chain and the "Landauer erasure-accounting" above are
**the same union bound**, written twice. A genuine Landauer/rate-distortion derivation would compute a
*rate–distortion function* or an *erasure cost* and land on γ*; instead we land on γ* via a
*collision union bound*, which is not thermodynamics. So:

> **γ*-as-Landauer-floor is a faithful *coordinate renaming* of the rigidity margin — it reproduces
> the formula and correctly interprets its factors, but it is not an independent information-theoretic
> re-derivation. The mechanism is arithmetic (p-adic valuation vs archimedean height, union-bounded
> over fold depth), not a heat/erasure cost.** `[DERIV + ANALOGY, currency = soundness bits]`

This matches, and does not exceed, `landauer_adjudication.md` §2(B): the `log p` slope is a
"constraint-restriction, not a many-to-one erasure." The renaming is *useful* (it makes the two logs
legible as depth and coherence) but must not be sold as a proof route.

**Limit checks (the thesis's own, and they hold `[DERIV]`):** `log₂p → ∞ ⟹ γ* → 0 ⟹ δ* → 1−ρ`
(capacity — "compress to the Shannon limit" in the reading; the field coherence is so high the
reduction never merges). `31-bit p ⟹ γ* > γ_J = √ρ−ρ ⟹ strip empty` (nothing past Johnson — the
covered-strip emptiness at BabyBear/KoalaBear/M31, `fri_deployment_benchmark.md` §3). Both are correct
and already banked; the compression reading narrates them faithfully.

---

## 4. Claim (3): quantum / Schumacher — re-derives erasure, misses the band

The user's own pun-guard is correct and is already the corpus verdict (`quantum_rmt_attack.md` §3).

- **Is "entropy of quantum codewords as they fold" well-posed?** Partially. Our RS/MDS codes *do*
  construct the AME / perfect-tensor states `[VERIFIED src, ads_cft_connection.md]`, and a stabilizer/
  quantum-RS fold is a well-defined unitary preserving `S(ρ)`. So a Schumacher object exists.
- **What is ITS band?** Schumacher lossless compression bottoms at `S(ρ)` qubits; for these codes the
  operative quantum bound is the **quantum Singleton** `d ≤ (n−k)/2+1` (AME saturates it) = the
  **distance / optimal-erasure / unique-decoding** radius `(1−ρ)/2`. That is **not** our `δ*`: it is
  the *erasure* threshold, the complementary half of the subject, strictly *below* Johnson — whereas
  `δ*` is a **list**-decoding radius *past* Johnson.
- **Does treating the codewords as quantum change the band?** **No.** The unitary fold preserves von
  Neumann entropy and re-derives the erasure/distance guarantee (which we already own classically as
  MDS); it supplies **no independent bound on the list size `Λ_max`**. The source sweep found the AME/
  q-MDS literature uniformly about distance/erasure with **no** list-past-Johnson statement
  (`quantum_rmt_attack.md` §3.2, verified absence). The seductive "unitary ⟹ von-Neumann entropy ⟹
  list ambiguity" step fails on **erasure ≠ error**: Schumacher's `S(ρ)` is the *erasure/redundancy*
  entropy, `log₂Λ_max` is the *list/error* ambiguity — shared word "entropy," different object.

> **Verdict on (3): the quantum reframing is a genuine erasure statement and a `[PUN]` for the list
> band.** It re-derives the unique-decoding/erasure regime (Schumacher = quantum-Singleton = the MDS
> distance, already ours) and does not enter the past-Johnson list regime at all. `[VERIFIED src +
> GROUNDED; PUN caught — same erasure≠error slip already fenced in ads_cft_connection.md]`

---

## 5. The honest fork resolved — and the bankable applied positive

**Fork = A (applied synthesis; re-encodes C1), with the C-flagged components fenced above.**

**(B) is ruled out.** Nothing here is conditional-new or a new lemma. The one place the reading
touches C1 is a *re-encoding*: the fold's "entropy production" is the residual list entropy
`log₂Λ_max` (`johnson_landauer_residual_entropy.md` §2: one quantity, four readings — list size,
`H_∞`, security bits, spin-Hamiltonian residual entropy `S₀/k_B ln2`), and "the compressor stays
lossless-to-margin past the melting boundary" is *exactly* "`log₂Λ_max` stays sub-extensive past
Johnson" = **C1 = crystal-not-glass** (`johnson_landauer` §3). Self-averaging *of the entropy
production* is C1 verbatim. No advance. `[GROUNDED]`

**(A) is delivered, and is a real positive for the compressor thread (the campaign's original
charge).** State it crisply:

> **The covered band is the soundness margin of the fold-compressor, and the fold-compressor is one
> object underlying both artifacts.** Diamantane (compressor = PinSketch **syndrome**) and Crystalline
> (prover = **FRI fold**) are two readings of the *same μ_n radix-2 decimation algebra*: both are
> RS/FFT-structured linear maps built from the **radix-2 butterfly** `Φ` (§2). Diamantane runs it as a
> **syndrome / two-part MDL code** — `M ↦ E_w(M)` — lossless-to-entropy modulo the opacity price ≈2
> (`mdl_two_part_reading.md`); Crystalline runs it as a **degree-halving sound reduction** — the fold.
> The band `γ*` is how far below capacity the reduction must stay to remain
> collision-free-given-the-transcript; its factors are fold depth `log n` and field coherence `log p`.
> This unifies the two artifacts under one primitive and one margin — a clean, citable
> applied-side framing. `[ANALOGY, currency = soundness bits; DERIV for Φ and the factor dictionary]`

Caveat on the unification (admissibility, don't overclaim): the syndrome map and the fold are *not the
same operator* — one projects onto the low-frequency dual, the other decimates — they are two
operations in the *same* FFT algebra sharing the butterfly primitive. "One reversible transform, read
two ways" is the honest phrasing; "literally the same map" would be a mild overclaim.

**Paper placement.** Appendix-B analogy-ledger grade, one measured paragraph, cross-referencing
`landauer_adjudication.md` / `johnson_landauer_residual_entropy.md` / `mdl_two_part_reading.md`. The
contribution remains the algebraic soundness mathematics; this is connective tissue with its currency
(soundness bits, never joules) named — never a dissipation result, never a C1 lever.

---

## 6. Pun-guard audit table

| thesis claim | shared word/number | shared mechanism? | verdict |
|---|---|---|---|
| fold `Φ: f↦(f_e,f_o)` is a reversible bijection = FFT butterfly | "reversible" | **YES** — literal linear bijection, entropy-preserving | **[DERIV, GENUINE]** |
| ...= "lossless compression by 2" | "compression" | **NO** — `Φ` is dimension-preserving; compression is the *lossy* projection | **[PUN — category error]** |
| verifier's `g_α` step = "1 bit/query erased" | "1 bit" | **NO** — `1` is geometric `log 2` (sign); dropped info is `(k/2)log₂p` field bits | **[PUN — the log2/logp split]** |
| FRI is Bennett-reversible (transcript = history tape) | "reversible computation" | **YES for the prover** — but ⊥ the band (verifier soundness) | **[VERIFIED src; true, not load-bearing]** |
| soundness = consistency-checking of the record, not erasure | "no erasure" | **YES structurally** — but has a false-accept prob = the proximity gap = the whole subject | **[GROUNDED; correct, and the point]** |
| γ* = "Landauer floor" = capacity − lossless radius | "Landauer" / erasure cost | **PARTIAL** — factors carry honest IT names; mechanism is union-bound rigidity, not heat | **[reproduces-shape, relabels-mechanism]** |
| quantum fold preserves `S(ρ)`; Schumacher floor = list ambiguity | "entropy" / "compression" | **NO** — `S(ρ)` = erasure/distance (q-Singleton); `log₂Λ_max` = list/error | **[PUN — erasure≠error, misses the band]** |
| kT·ln2 dissipated by the fold/verifier | "Landauer's principle" | **NO** — no substrate, no T, no reset event | **[NOT-APPLICABLE, per landauer_adjudication §3]** |
| entropy production self-averages ⟹ progress on C1 | — | **= C1 restated** (`log₂Λ_max` sub-extensive) | **[RE-ENCODING, not an advance]** |

---

## 7. Status ledger

| # | claim | tag |
|---|---|---|
| 1 | `Φ: RS_{<k}(μ_n) ≅ RS_{<k/2}(μ_{n/2})²`, `f↦(f_e,f_o)` — reversible dimension-preserving butterfly | **[DERIV, VERIFIED — standard DIT-FFT]** |
| 2 | "lossless compression by 2" is a category error: `Φ` doesn't compress; compression = the lossy projection `g_α`, whose error is the proximity gap | **[DERIV — pun caught]** |
| 3 | "1 bit/query" = geometric `log 2` (sign `{x,−x}`); polynomial info dropped per round = `(k/2)log₂p` field bits | **[DERIV, GROUNDED: landauer_adjudication §2]** |
| 4 | FRI-prove is Bennett-reversible (Merkle+Fiat-Shamir = history tape); no prover logical-erasure floor | **[VERIFIED src: Bennett 1973]** |
| 5 | Prover reversibility ⊥ verifier soundness; the band is a verifier-side false-accept margin | **[FENCE]** |
| 6 | γ* = (1+log₂n)/(2log₂p) shape reproduced by fold-depth × field-coherence × arity accounting; every factor has honest IT name | **[DERIV]** |
| 7 | ...but the derivation IS the corpus union-bound norm-rigidity chain; "Landauer floor" relabels the mechanism, does not re-derive it | **[DERIV + ANALOGY]** |
| 8 | limits: `log p→∞ ⟹ δ*→1−ρ` (capacity); 31-bit ⟹ strip empty | **[DERIV, GROUNDED: fri_deployment_benchmark §3]** |
| 9 | Schumacher (`S(ρ)` qubits, PRA 51, 2738) + quantum Singleton (`d≤(n−k)/2+1`) = erasure/unique-decoding; misses the past-Johnson list band | **[VERIFIED src + GROUNDED: quantum_rmt_attack §3]** |
| 10 | quantum reframing = PUN for the list band (erasure≠error); re-derives the MDS distance we already own | **[PUN caught]** |
| 11 | kT·ln2 NOT-APPLICABLE to the abstract verifier (no substrate/T/reset) | **[VERIFIED, per landauer_adjudication §3]** |
| 12 | applied POSITIVE: band = soundness margin of the fold-compressor; Diamantane-syndrome + Crystalline-FRI = one radix-2 butterfly algebra, two readings | **[ANALOGY, clean; DERIV for Φ]** |
| 13 | C1 touch = re-encoding: entropy production = `log₂Λ_max`; its self-averaging IS C1 (crystal-not-glass) | **[GROUNDED: johnson_landauer §3]** — C1 status UNCHANGED `[OPEN]` |

**Sources verified at source this session:** Schumacher, *Quantum coding*, Phys. Rev. A **51**, 2738
(1995) — `S(ρ)` qubits, holds for non-orthogonal states. Bennett, *Logical Reversibility of
Computation*, IBM J. Res. Dev. **17**, 525 (1973) — history-tape reversible TM, compute–copy–
uncompute, no `kT`-per-step floor. (Landauer 1961; quantum Singleton / AME — re-cited from corpus
at-source checks in `landauer_adjudication.md` §3 and `quantum_rmt_attack.md` §6.)

*No files outside this note written. No Lean touched. No experiments run (synthesis + at-source
adjudication). C1 status unchanged, `[OPEN]`. This note records a clean applied-side reframing and
three fenced puns — not a "way we failed," and not a C1 advance.*
