# Diamantane: prior-art fence + measured benchmark

*2026-07-23, Track-B depth agent (compressors). Charge: (1) fence Diamantane against the
classical syndrome-coding-of-sparse-sets literature, verified at source; state exactly what is
ours vs classical, attacking each "ours" candidate as a skeptic first. (2) A real measured
benchmark on identical sparse-subset workloads of `μ_n`, sizes AND times, no spin. Obeys the
epistemic tagging system (`RESEARCH_METHODOLOGY.md` §3), the PUN GUARD (§5), and the
admissibility rule (HANDOFF §4 — do not reintroduce overclaims). Grounded in and not
contradicting `rust/README.md`, `rust/diamantane/src/compress.rs`, `mdl_two_part_reading.md`
(the opacity-price ≈2 reading), `LOSSLESS_CONDENSER_LENS.md`.*

Reproducibility: `experiments/bench_compressors.py` (+ Rust harness
`rust/diamantane/src/bin/bench_harness.rs`), inputs and Diamantane measurements in
`experiments/bench_diamantane.json`, all coder results in
`experiments/bench_compressors_results.json`. `cargo test --workspace` passes (22 unit — 10
crystalline + 12 diamantane — + 2 doctests) and `diamantane-demo` reproduces the README grid
exactly.

---

## CORRECTION (2026-07-23, post-judge) — over-harshness fixes, per RESEARCH_METHODOLOGY.md §6

An independent adversarial judge (`notes/judge_diamantane_benchmark.md`, verdict
**SOUND-WITH-CORRECTIONS**) re-ran the full benchmark at source and found the errors clustered
**in the harsh direction** — a spin failure in a "no-spin" section, and one to own plainly. The
verdict and every prior-art / ours-vs-classical adjudication stand unchanged; the fixes are
quantitative and all in Diamantane's favour:

- **[MAJOR, F1]** §3.2 previously claimed the structure-blind sparse coders land "6–13× worse
  than even the raw `n`-bit bitmap." **FALSE.** From the committed JSON they land at
  **0.81×–1.50× the raw bitmap** (Golomb/range mostly *below* it; Elias–Fano up to 1.5×) — i.e.
  no better than storing the bitmap, not an order of magnitude above it. The "6–13×" was a
  mislabeled copy of the sparse-÷-Diamantane ratio. Corrected in §3.2/§4.
- **[MINOR, F2]** "general-purpose beats Diamantane 12×–24×" was a cross-row mix (the 24× pairs
  an `n=2¹⁴` best-GP size with an `n=2¹⁶` Diamantane size). True **per-row** range is
  **~6×–18×** (Goldilocks 12×–18×, BabyBear 6×–9×). Corrected in §3.2/§4.
- **[MINOR, F3]** decode-slowdown range reconciled to **~100×–1900×** everywhere (measured max
  ≈1887× at `n=2²⁰,w=128` vs Golomb decode; both the old "1000×" and "1800×" understated it).
- **[MINOR, F4]** test count corrected from "12 unit" to **22 unit (10 crystalline + 12
  diamantane) + 2 doctests**, matching the README.
- **[MINOR, F5, in our favour]** candidate (i)'s justification sharpened: the generic
  code-offset invariance in DRS is *not* the same object as the domain-specific full-`μ_{n/8}`-
  coset invisibility (which has no analogue in standard primitive BCH on `F_{2^m}^×`, odd group
  order). The at-source check (DRS arXiv cs/0602007 has **no** two-fluid decomposition; "coset"
  appears once, in a bibliography entry) **reinforces** the PARTIAL verdict.
- **[NIT, F6]** `Λ₀ = C(8,4) = 70` is decorative doc text; the condensate byte is a 256-state
  bitmask and never computes 70. Stated accurately where mentioned.

---

## 0. VERDICT (read first)

**Diamantane's compression *mechanism* is classical: it is PinSketch — the BCH/Reed–Solomon
syndrome secure-sketch of Dodis–Reyzin–Smith — instantiated on a smooth 2-power domain `μ_n`,
and the "size independent of `n`" behaviour is the shared property of the whole
syndrome/set-reconciliation family (PinSketch, Minsky–Trachtenberg–Zippel CPISync, IBLT,
Graphene).** The decode is Prony's method = Berlekamp–Massey = BCH syndrome decoding, one
algorithm under three names. On the benchmark Diamantane **loses on both axes at every
practical parameter**: on pure size it is **4×–16× above the position entropy `log₂C(n,w)` and
4×–16× above the plain Golomb–Rice winner**; on time its `O(n·w)` reference decoder is
**~100×–1900× slower** than Golomb/Elias–Fano and blows up to 0.4–0.8 s at `n = 2²⁰` where the
sparse coders finish in <0.5 ms.

**What is genuinely ours is NOT in the artifact's compression behaviour.** It is upstream, in
the *decoding theory* the paper contributes (the worst-case list size `Λ_max` past Johnson on
`μ_n`), and in the *identity* that Diamantane's syndrome primitive is literally the FRI
prover's per-layer emission (Crystalline). Of the three "ours" candidates: (i) the condensate
peel is **PARTIAL, mostly CLASSICAL** — it is the coset-invariance the sketch has *by
construction* (a full `μ_{n/8}`-coset is a codeword, invisible to the syndrome by a vanishing
geometric sum = "systematic absence"), packaged for `μ_n` in one byte; (ii) the melting curve
*as a compressor failure boundary* is **CLASSICAL** unique decoding — its identification with
`Λ_max` past Johnson is **OURS**, but that is a decoding-radius theorem the artifact does not
actually exercise (it runs at the unique-decoding radius, not in the list regime); (iii)
"Crystalline = Diamantane iterated along the renormalization flow" is **OURS as framing** (a
self-description of two of our own artifacts sharing one primitive), `[ANALOGY]`-grade, not a
theorem and not a compression claim.

**Sharpest honest sentence.** *Diamantane is PinSketch on `μ_n` wearing crystallographic
vocabulary; it is beaten on size by a 1970s Golomb code and on speed by every sparse coder in
the benchmark, and its only non-classical distinction is that its syndrome is the FRI prover's
own — the compressor and the STARK are one construction, which is an argument about code reuse,
not about compression.*

This does not contradict `mdl_two_part_reading.md`: Diamantane pays the opacity price ≈2
(asymptotically) / 4–16× (measured, where `log p ≫ log n` has not yet kicked in) precisely
because a syndrome coordinate is a full field element — the cost of linearity (Ancheta), and
linearity/homomorphism is the property it trades size for.

---

## 1. PRIOR-ART FENCE (verified at source)

Syndrome coding of a sparse set is classical. The exact chain: represent the sparse support
`M ⊂ μ_n` as an error pattern; its **syndrome** = the first `2w` power sums
`S_s = Σ_{i∈M}(ω^i)^s` = the BCH/RS syndrome of the indicator; recover `M` by finding the
shortest linear recurrence the `S_s` satisfy (Berlekamp–Massey) and rooting its characteristic
(error-locator) polynomial. That last step **is** Prony's method **is** BCH decoding.

| prior work | what it does | relation to Diamantane | tag |
|---|---|---|---|
| **PinSketch** — Dodis, Ostrovsky, Reyzin, Smith, *Fuzzy Extractors* (SIAM J. Comput. 2008; eprint 2003/235); set-difference sketch from Dodis–Reyzin–Smith | secure sketch of a set = **`SS(w) = syn(x_w)`**, the syndrome of the characteristic vector under a `[n, n−tα, 2t+1]` BCH code; size `≤ log₂C(n,t)`; recover by syndrome decoding | **This is Diamantane's exact mechanism.** Power sums = BCH syndrome; Berlekamp–Massey decode is identical. Diamantane compresses a set from scratch rather than a set *difference*, and side-channels the syndrome-invisible full cosets (the condensate byte) — otherwise the same object. | [VERIFIED source: DORS arXiv cs/0602007 §6, *"the syndrome construction says that `SS(w) = syn(xw)`… an `(n−k)`-bit quantity"* — extracted at source by the judge, `notes/judge_diamantane_benchmark.md`; also Wikipedia *Secure sketch*. The judge confirms DORS contains **no** two-fluid decomposition and no full-subgroup-coset side-channel ("coset" occurs once, in a bibliography entry) — reinforcing candidate (i) PARTIAL.] |
| **CPISync** — Minsky, Trachtenberg, Zippel, *Set Reconciliation with Nearly Optimal Communication Complexity*, IEEE-IT 49(9):2213–2218, 2003 | encode a set as a **characteristic polynomial**, transmit its evaluations (equivalently power sums), interpolate the ratio to recover the symmetric difference; communication `~ #differences m`, **independent of universe size** for sparse differences | Same primitive (power sums ↔ characteristic-polynomial coefficients via Newton's identities). CPISync **already owns "size independent of `n`"** — Diamantane's flat-in-`n` size is not new. | [VERIFIED source: IEEE-IT ref + abstract — "polynomial encoding of sets… nearly optimal communication complexity when the sets… are sparse"] |
| **IBLT set reconciliation** — Eppstein, Goodrich, Uyeda, Varghese, *What's the Difference?*, SIGCOMM 2011; IBLT data structure: Goodrich & Mitzenmacher, Allerton 2011 | invertible Bloom lookup table reconciles two sets in space `O(d)`, `d = |symmetric difference|`, **independent of `n`**; probabilistic peeling decode | Same "size ∝ #differences, not `n`" regime. Differs: IBLT decode is *probabilistic* (can fail); the syndrome decode is *deterministic* — this is Diamantane's one honest edge over IBLT, and it is PinSketch's edge, not Diamantane's. | [VERIFIED: Wikipedia *IBLT* (attributes the data structure to Goodrich–Mitzenmacher 2011) + search on E-G-U-V SIGCOMM 2011] |
| **Graphene** — Ozisik, Andresen, Bissias, Houmansadr, Levine, CBT 2017 | block propagation by set reconciliation: **Bloom filter + IBLT**; ≈10% of Compact Blocks' bytes | Deployed set-reconciliation system; size ∝ difference, not `n`. Same family; no algebraic domain. | [VERIFIED: search — "novel combination of a Bloom filter and an IBLT", "~10% of Compact Blocks"] |
| **Prony / compressed sensing over finite fields** — Prony 1795; Berlekamp–Massey; Blahut's theorem | recover a `t`-sparse support from its first `2t` power sums via a linear-recurrence + root-finding; syndrome decoding = ℓ₀ sparse exact recovery | The decoder **is** Prony's method; the unique-decoding radius `w` **is** the exact-recovery threshold. "Melting curve as exact-recovery boundary" is the standard sparse-recovery threshold in disguise. | [VERIFIED standard/textbook: Prony ↔ Berlekamp–Massey is the classical identity (Blahut); Wikipedia *Prony's method* confirms the linear-recurrence + characteristic-polynomial-rooting mechanism] |

**Fence conclusion.** Every ingredient of Diamantane-the-compressor — the syndrome map, the
power-sum encoding, the Berlekamp–Massey/Prony decode, the size-independent-of-`n` behaviour,
the linear/homomorphic sketch, even the deterministic-vs-probabilistic edge over IBLT — is
present in the PinSketch / CPISync / IBLT / Prony literature. The compressor claims **only a
COMPOSITION** (per methodology §8), and the composition is thin.

---

## 2. WHAT IS OURS — the three candidates, attacked then adjudicated

### (i) The two-fluid condensate peel via systematic absence — **PARTIAL, leaning CLASSICAL**

*Claim:* full `μ_{d0}`-cosets (`d0 = n/8`) are syndrome-invisible on smooth 2-power domains
and are peeled into the condensate byte (labelled `Λ₀ = C(8,4) = 70` in the docs — decorative
crystallographic vocabulary, see below); this exploits extinction and is ours.

**Skeptic.** A full block `{i : i ≡ b (mod 8)}` contributes
`S_s = ω^{bs} Σ_j (ω^8)^{js} = 0` for all `1 ≤ s ≤ 2w < n/8`, because the geometric sum over a
full coset of `μ_{n/8}` vanishes unless `(n/8) | s`. The *generic* half of this is classical:
DORS's `SS(w)=syn(x_w)` reveals only the coset of the input under the **code** `C` (the
`x mod C` code-offset invariance), universal to any linear sketch. **But** — and this is where
the earlier draft over-conceded — the condensate does not peel a generic `C`-coset; it peels a
specific object, the full **multiplicative-subgroup** cosets `ω^b·μ_{n/8}`, which happen to be
`C`-codewords *only because of the smooth 2-power structure of `μ_n`* (`8 | n`, window
`2w < d0`). Standard primitive BCH on `F_{2^m}^×` has **no analogue**: that evaluation group
has *odd* order `2^m − 1`, hence no index-8 subgroup and no full-coset invisibility at all (at
source: the judge's DRS extract — DORS have no two-fluid decomposition; `notes/judge_diamantane_benchmark.md`).
So the picture is: the *vanishing character sum* is classical (orthogonality, 1800s), and the
generic code-coset invariance is DORS; the *choice to exploit the domain's own full subgroup
cosets* is not in either and is the narrowly-ours part. The crystallographic name "systematic
absence / extinction" for the vanishing sum is **not a pun** (PUN GUARD §5: same math), but the
*object* it names is domain-specific.

**Adjudication: PARTIAL.** Mechanism (character-sum vanishing + linear-sketch coset invariance)
CLASSICAL; the composition — side-channelling the smooth domain's full `μ_{n/8}`-cosets, which
have no counterpart in ordinary BCH, enumerable in one byte, and *needed* for
losslessness-from-scratch (a pure PinSketch difference-sketch would silently lose the invisible
cosets) — is genuinely ours, a touch more so than "coset-invariance made explicit" would
suggest. It remains a narrow, domain-specific engineering choice, not a new capability, so
PARTIAL stands — now with an at-source negative (the peel is absent from PinSketch) behind it.

### (ii) The melting curve as the worst-case-list statement — compressor boundary **CLASSICAL**; `Λ_max` past Johnson **OURS but not exercised here**

*Claim:* the compressor's failure boundary IS the paper's central object (the melting curve =
worst-case list size `Λ_max`).

**Skeptic.** As *implemented* (`compress.rs`), Diamantane fails when the residual weight
exceeds `w`, the **unique-decoding budget** from `2w` syndromes. That is the textbook BCH
unique-decoding radius — classical, and nothing past Johnson happens: the code operates at,
not beyond, the unique-decoding radius. The genuinely novel object — the worst-case list size
`Λ_max` *past Johnson* on `μ_n` (HANDOFF §2, the norm-rigidity / degree-stratified-cluster
theorems) — is a statement about **list** decoding, which the artifact never invokes.

**Adjudication.** The *artifact's* boundary is CLASSICAL unique decoding. The *paper's* melting
curve (`Λ_max` past Johnson) is **OURS and is the real contribution** — but it lives in the
decoding theory (the math track), and it is a decoding-*radius* theorem, not a compression
property of Diamantane. Honest framing: do not sell the compressor's clean-failure boundary as
the past-Johnson result; they coincide only at the unique-decoding radius, which is classical.
The correct sentence is "the compressor's determinism *illustrates* the object the paper
studies," not "the compressor *is* the worst-case-list statement."

### (iii) "Crystalline = Diamantane iterated along the renormalization flow" — **OURS as framing, `[ANALOGY]`-grade**

*Claim:* one guarantee read twice — statically losslessness (Diamantane), interactively
soundness (Crystalline).

**Skeptic.** This is a self-description of two of *our own* artifacts, so "prior art" is the
wrong test; the test is whether it has theorem-content. It does not: it says both use the same
power-sum/low-degree primitive (`syndrome()` is literally shared code, emitted per FRI layer —
`compress.rs` docstring, README). "Losslessness ↔ soundness" is an apt expository duality, not
a proved equivalence, and recursive Fiat–Shamir soundness is explicitly OPEN (HANDOFF §4).

**Adjudication: OURS as framing** — a correct, non-punning structural observation about our own
construction, admissible as pedagogy per the admissibility rule (§4), tagged `[ANALOGY]`. It is
**not a compression claim** and carries no benchmark consequence. Its practical content is code
reuse (one syndrome primitive serves both artifacts), which is the single true differentiator
Diamantane has over PinSketch — an argument about engineering economy inside this project, not
about compression.

---

## 3. MEASURED BENCHMARK

Identical workloads for every coder (exact supports emitted by the Rust harness). Sizes in
**bits**. General-purpose coders run on both the packed `n`-bit indicator bitmap and a
varint-delta index stream (best of the two shown). Golomb–Rice (optimal parameter `k`),
Elias–Fano, and the static binary range coder are **round-trip verified**. Diamantane figures
are the harness measurement (paper accounting `2w·log₂p + 8`), matching the README.

### 3.1 Random sparse subsets (the README grid) — size (bits)

| field | log n | w | Diamantane | `log₂C(n,w)` (entropy) | Golomb–Rice | Elias–Fano | range-coder | best general-purpose | Diam ÷ entropy | Diam ÷ Golomb |
|---|---|---|---|---|---|---|---|---|---|---|
| Goldilocks | 10 | 8 | 1032 | 65 | **66** | 70 | 96 | 120 | 15.96× | 15.6× |
| Goldilocks | 12 | 16 | 2056 | 148 | **151** | 159 | 176 | 240 | 13.92× | 13.6× |
| Goldilocks | 14 | 32 | 4104 | 330 | **336** | 351 | 360 | 464 | 12.43× | 12.2× |
| Goldilocks | 16 | 64 | 8200 | 728 | **737** | 767 | 760 | 1000 | 11.26× | 11.1× |
| Goldilocks | 20 | 64 | 8200 | 984 | **993** | 1023 | 1216 | 1248 | 8.33× | 8.3× |
| Goldilocks | 20 | 128 | 16392 | 1844 | **1864** | 1919 | 1984 | 2216 | 8.89× | 8.8× |
| BabyBear | 10 | 8 | 504 | 65 | **66** | 70 | 96 | 120 | 7.79× | 7.6× |
| BabyBear | 16 | 64 | 3976 | 728 | **737** | 767 | 760 | 1000 | 5.46× | 5.4× |
| BabyBear | 20 | 64 | 3976 | 984 | **993** | 1023 | 1216 | 1248 | 4.04× | 4.0× |
| BabyBear | 20 | 128 | 7944 | 1844 | **1864** | 1919 | 1984 | 2216 | 4.31× | 4.3× |

**Golomb–Rice wins outright** (within ~1% of the entropy floor), Elias–Fano and the range
coder trail slightly, general-purpose coders pay byte-granularity overhead on tiny inputs but
**still beat Diamantane by 4–16×**. Diamantane is last on every random-sparse row. BabyBear
halves Diamantane's absolute size (half-width field element) but is still 4–8× the floor.

### 3.2 Structured / condensate workloads — where the peel is supposed to matter (bits)

Full `μ_{n/8}`-cosets (the condensate) + a few gas points. This is the workload built to show
the condensate peel.

| workload (Goldilocks, n=2¹⁶ unless noted) | weight | Diamantane | Golomb–Rice | range-coder | **best general-purpose** |
|---|---|---|---|---|---|
| 2 full cosets + 10 gas | 16394 | 8200 | 57352 | 53216 | **448** (brotli/bitmap) |
| 4 full cosets + 20 gas | 32788 | 8200 | 65532 | 65568 | **672** (zlib/bitmap) |
| 2 full cosets + 8 gas (n=2¹⁴) | 4104 | 4104 | 14343 | 13336 | **344** (zlib/bitmap) |

**The honest, two-sided finding** *(F1/F2 corrected — the earlier draft overstated in the harsh
direction here)*. The condensate peel **matters only against structure-blind sparse coders**:
Golomb–Rice, Elias–Fano and the entropy coder treat the 16k–33k structured points as a dense
random set and **fail to compress it at all** — landing at **0.81×–1.50× the raw `n`-bit
bitmap** (Golomb/range mostly *below* the bitmap at 0.81–1.00×; Elias–Fano up to 1.50× at
4full+20gas), i.e. no better than just storing the bitmap, and **3.2×–24.7× larger than
Diamantane** (Goldilocks 6.5–12×, BabyBear 13–25×). Diamantane's syndrome stays flat because it
only ever encodes the 8–20 gas points; the condensate byte carries the rest for free. **But
general-purpose compressors crush Diamantane here**: per row, brotli/zlib on the bitmap beat
Diamantane by **~6×–18×** (Goldilocks 12×–18×, e.g. 8200 vs 448 at 2full+10gas; BabyBear 6×–9×),
because a full residue class mod 8 is a *byte-periodic* bitmap (repeating `0x09`), exactly the
redundancy deflate/brotli are built to find. (The `344`-bit best-GP figure belongs to the
`n=2¹⁴` row, where Diamantane is `4104`, not `8200` — quote per row.) So the condensate's
advantage is **relative to sparse coders that have no notion of structure, not absolute** — a
general compressor that sees the periodicity wins. The condensate's true, non-size virtue is
that its 1-byte description is **workload-independent and exact**: it captures *any* full-coset
pattern deterministically regardless of whether the bitmap happens to be byte-aligned-periodic,
whereas brotli's win is opportunistic on this particular layout.

### 3.3 Time (ms) — encode / decode, random sparse, Goldilocks

| log n | w | Diamantane enc | **Diamantane dec** | Golomb enc/dec | Elias–Fano enc/dec | range enc/dec | brotli(bitmap) enc/dec |
|---|---|---|---|---|---|---|---|
| 10 | 8 | 0.008 | 0.066 | 0.007 / 0.015 | 0.007 / 0.016 | 0.20 / 0.25 | 0.67 / 0.005 |
| 14 | 32 | 0.182 | 3.35 | 0.025 / 0.074 | 0.035 / 0.073 | 3.05 / 3.91 | 8.79 / 0.006 |
| 16 | 64 | 0.834 | 25.6 | 0.058 / 0.157 | 0.062 / 0.167 | 12.6 / 15.3 | 21.1 / 0.011 |
| 20 | 64 | 2.22 | **395.8** | 0.068 / 0.228 | 0.073 / 0.223 | 238 / 247 | 25.0 / 0.083 |
| 20 | 128 | 5.07 | **792.5** | 0.126 / 0.420 | 0.140 / 0.429 | 194 / 254 | 45.0 / 0.067 |

Diamantane's decode is `O(n·w)` (root-finding sweep over the whole domain) and **explodes to
0.4–0.8 s at `n = 2²⁰`**, where Golomb/Elias–Fano decode in **<0.5 ms** — a **~100×–1900×** gap
(measured max ≈1887× at `w=128` vs Golomb decode).
The README flags this as a reference-implementation choice (a production coder would use
NTT-based multipoint evaluation, ~`O(n log n)`); even so, as-measured, Diamantane is the
slowest decoder in the table by three orders of magnitude at large `n`. Golomb/Elias–Fano
encode+decode scale with `w`, essentially flat in `n`; the range coder scales with `n`.

### 3.4 The one dimension where Diamantane's *size* is qualitatively different

Diamantane's size `2w·log₂p + 8` is **independent of `n`** (8200 bits at both `log n = 16` and
`log n = 20`, `w = 64`), while Golomb/Elias–Fano grow as `~w·log₂(n/w)` (737 → 993 bits over
the same range). So for astronomically large `n` Diamantane's flat size eventually wins — but
the crossover is `log₂(n/w) ≈ 2·log₂p`, i.e. `n/w ≈ 2¹²⁸` (Goldilocks) or `2⁶²` (BabyBear).
**Never realized at any practical `n`.** And "flat in `n`" is CPISync's / IBLT's headline
property, not Diamantane's. It is the set-reconciliation regime, and Diamantane sits in it at a
punishing constant (`2·log₂p` bits per element).

---

## 4. HONEST READING — where it wins, where it loses, by how much

**Loses (measured):**
- **Size, random sparse:** last place, **4×–16× above entropy** and above the Golomb–Rice
  winner. BabyBear 4–8×, Goldilocks 8–16×.
- **Size, structured:** beaten **~6×–18×** per row by general-purpose compressors that see the
  byte-periodic coset pattern (Goldilocks 12×–18×, BabyBear 6×–9×).
- **Speed:** decode **~100×–1900× slower** than Golomb/Elias–Fano at large `n` (reference `O(n·w)`
  decoder; NTT would narrow but not close the gap).

**"Wins" (all shared with the classical syndrome/reconciliation family, none unique to us):**
- **Vs structure-blind sparse coders on structured input:** 3.2×–24.7× smaller than
  Golomb/EF/range on the condensate workloads (Goldilocks 6.5×–12×, BabyBear 13×–25×) — because
  those coders have no structure model and Diamantane's syndrome only pays for the gas. Real,
  but the comparison is against the wrong tool; a general compressor beats both.
- **Determinism:** exact syndrome decode, no probabilistic failure (unlike IBLT). This is
  PinSketch's edge.
- **Linearity / homomorphism:** `S_s(A ∪̇ B) = S_s(A) + S_s(B)` — streamable, mergeable,
  updatable; Golomb/EF/entropy-coders are not. This is CPISync's / PinSketch's edge.
- **Size independent of `n`:** yes, but asymptotic-only (crossover `n/w ≈ 2⁶²`–`2¹²⁸`) and it is
  the set-reconciliation family's property.

**The one thing that is only ours:** the syndrome primitive is *identical to* the FRI prover's
per-layer emission — Diamantane and Crystalline are one construction (§2 iii). That is an
argument for **code/commitment reuse inside this project**, not a compression advantage. If
Diamantane has a reason to exist over PinSketch, it is this identity and the `μ_n` domain, not
its numbers.

**No-spin summary.** As a compressor, Diamantane is a pedagogical instantiation of PinSketch on
`μ_n` that loses on size and speed at every practical parameter. Its value is expository (it
makes the two-part / syndrome / crystallographic story concrete) and architectural (shared
primitive with the STARK), and the paper should present it as such — never as a competitive
compressor. This is consistent with `mdl_two_part_reading.md` §0 (it does not beat entropy; it
pays the opacity price for linearity) and `SESSION_2026-07-22 dialogue captures` §1.

---

## 5. TAG LEDGER

| # | claim | tag |
|---|---|---|
| 1 | Diamantane's mechanism = PinSketch (BCH/RS syndrome secure-sketch, `SS(w)=syn(x_w)`, Berlekamp–Massey decode) | [VERIFIED source: DORS arXiv cs/0602007 §6 extracted at source by judge (`SS(w)=syn(x_w)`, an `(n−k)`-bit quantity); + Wikipedia *Secure sketch*] |
| 2 | CPISync (Minsky–Trachtenberg–Zippel) already owns "size ∝ #differences, independent of universe" via characteristic-polynomial encoding | [VERIFIED source: IEEE-IT 49(9) abstract] |
| 3 | IBLT / Graphene: set reconciliation in space ∝ symmetric difference, independent of `n`; IBLT decode probabilistic | [VERIFIED: Wikipedia *IBLT* + search on E-G-U-V SIGCOMM 2011, Graphene CBT 2017] |
| 4 | Decoder = Prony's method = Berlekamp–Massey = BCH decode = ℓ₀ sparse exact recovery; unique-decoding radius = exact-recovery threshold | [VERIFIED standard/textbook; Wikipedia *Prony's method* confirms recurrence+rooting mechanism] |
| 5 | Candidate (i): mechanism classical (character-sum vanishing + generic linear-sketch code-coset invariance in DORS), but the peeled object — full multiplicative-subgroup cosets `ω^b·μ_{n/8}`, no analogue in primitive BCH on `F_{2^m}^×` (odd order) — is domain-specific and narrowly ours; peel is absent from DORS at source | [GROUNDED: compress.rs derivation + judge at-source DRS check; PARTIAL-ours, reinforced] |
| 6 | Candidate (ii) implemented melting curve = classical unique-decoding radius `w`; the artifact does not operate past Johnson | [GROUNDED: compress.rs `AboveMeltingCurve`] |
| 7 | Candidate (ii) `Λ_max` past Johnson on `μ_n` is ours, but is a decoding-radius theorem, not a compression property | [THM (paper) — but not a compressor claim] |
| 8 | Candidate (iii) "Crystalline = Diamantane iterated" = ours as framing, shared `syndrome()` primitive, no theorem content; recursive FS soundness OPEN | [ANALOGY; OPEN for soundness] |
| 9 | Random-sparse: Diamantane 4–16× above `log₂C(n,w)` and above Golomb–Rice | [MEASURED: bench_compressors_results.json] |
| 10 | Structured: general-purpose compressors beat Diamantane ~6–18× per row (byte-periodic cosets); structure-blind sparse coders land at 0.81–1.50× the raw bitmap and 3.2–24.7× larger than Diamantane on the same input | [MEASURED; F1/F2 corrected post-judge] |
| 11 | Diamantane decode `O(n·w)` → 0.4–0.8 s at `n=2²⁰`, ~100–1900× slower than Golomb/EF (max ≈1887×) | [MEASURED; F3 reconciled] |
| 12 | Size-flat-in-`n` crossover vs Golomb at `n/w ≈ 2⁶²`(BabyBear)–`2¹²⁸`(Goldilocks): never practical | [COMPUTED] |
| 13 | Diamantane's only non-classical distinction = identity with the FRI prover primitive (code reuse, not compression) | [GROUNDED: README, compress.rs] |
| 14 | `cargo test --workspace` passes (22 unit — 10 crystalline + 12 diamantane — + 2 doctests); `diamantane-demo` reproduces README grid exactly | [MEASURED this session; F4 corrected] |
| 15 | `Λ₀ = C(8,4) = 70` is decorative doc text; the condensate byte is a 256-state 8-bit mask and never computes 70 anywhere in `compress.rs` | [GROUNDED: compress.rs; F6] |

**Correction guard (HANDOFF §4).** This note does not reintroduce any retracted overclaim; in
particular it does not claim Diamantane beats entropy, and does not read "systematic absence /
crystal" as a mechanism beyond the character-sum vanishing it names (PUN GUARD §5 applied and
passed — the crystallography and coding vocabularies denote the *same* vanishing sum). It also
does not commit the *opposite* error: the peeled object (full multiplicative-subgroup cosets of
the smooth domain) is genuinely absent from PinSketch and has no primitive-BCH analogue, so
candidate (i) is PARTIAL-ours, not fully classical — the §CORRECTION block records the earlier
draft's over-harshness on this point and on the §3.2 benchmark ratios.

**Unverified / follow-up.** (a) The PinSketch construction is now **[VERIFIED at source]** —
the judge extracted `SS(w)=syn(x_w)` verbatim from DORS arXiv cs/0602007 §6 and confirmed the
peel/condensate is absent from DORS (`notes/judge_diamantane_benchmark.md`). CPISync's
mechanism remains confirmed at the abstract level; a formula-level re-audit of the
rational-interpolation step is a cheap optional follow-up (the construction is standard). (b)
Whether any *impossibility* for plain RS as a lossless condenser exists remains OPEN
(`LOSSLESS_CONDENSER_LENS.md` §5), orthogonal to this benchmark.
