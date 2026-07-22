# The memory crystal and its emission into the weight crystal

*2026-07-22, orchestrator-workflow. Synthesis of three expert maps + adversarial
judge pass; honest physics/engineering. Continues optical_llm_token_speed.md,
inverter_and_helium.md, point_group_placement.md. Grounding tags per the
admissibility rule; canon terms per CANON.md (condensate / gas / Diamantane /
melting curve / syndrome). Every judge correction is folded in below —
annotated or downgraded, never dropped.*

---

## The one-sentence answer (front-loaded)

**The KV-cache is kept in electronic memory — SRAM/HBM, because no optical
crystal is simultaneously the frozen weight lattice and a fast-append,
nondestructive-read, GB-scale growing store — and it *emits* by imprinting each
stored K/V (or query) vector onto a coherent laser through a reconfigurable SLM
(Path A), whose diffracted wavefront the static odd-dead weight glass then
multiplies in the Fourier plane of a 4f correlator before a detector closes the
autoregressive loop by appending the next token's K/V.**

---

## 1. The memory material — verdict with numbers

**Symmetry placement.** The dynamic cache maps to the **acentric,
light/voltage-addressable class** of the point-group table (point_group_placement.md):
photorefractive **sillenite Bi₁₂SiO₂₀ (BSO, point group 23, Schoenflies T)**, the
one row where both the gyration pseudoscalar and the electro-optic r₄₁ survive the
loss of a center — "light-addressable per pixel." Its reconfigurable-modulator
sibling is the **DISPLAY class** (nematic/FLCoS liquid-crystal SLM). This is
categorically **not** the static, centrosymmetric, odd-dead fused-silica **weight
glass**: the weights are a fabrication-frozen permanent etch; the cache is an
acentric, addressable, per-token-growing store. Different symmetry classes *by
construction* — you cannot re-etch a growing cache into a frozen slab.

**Honest material verdict — no optical crystal cleanly keeps the KV-cache.** The
one material that actually meets the spec (append one K/V per layer every token,
re-read the whole GB-scale growing store every token, volatile-OK, indefinitely)
is **electronic SRAM (~1 ns) / DRAM (~100 ns)**. This is exactly why
Groq/Cerebras beat the decode wall with on-chip SRAM, not optics. Weight-stationary
optics lifts the *weight-streaming* ceiling; it leaves the autoregressive KV
read/write loop electronic.

**Token budget.** GPU ~1000 tok/s ⇒ ~1 ms/token; phone ~14 tok/s ⇒ ~70 ms/token.
The cache is **GB-scale and re-read every token**: a GQA Llama-70B at 32K context
in fp16 is **~10–11 GB** (8 KV heads × 128 dim × 80 layers × 2(K,V) × 2 B ≈
0.33 MB/token × 32768). [Judge C12: the earlier "60+ GB" figure assumed no-GQA
MHA and is ~6× high; the "GB-scale, re-read every token" conclusion is unchanged.]

**The write-speed wall — reframed as intensity-limited, not material-limited.**
[Judge C1, the single most important omitted physics.] Photorefractive response
time is *not* a material constant: it is the dielectric-relaxation (Maxwell) time
set by photoconductivity, so **τ ∝ 1/I** (roughly inverse in writing intensity;
sublinear in BaTiO₃). Every τ below is a snapshot at one intensity; at high
intensity the same crystals speed up by orders of magnitude. So the wall is
*intensity-limited*, and the real kill rests on erasing readout + nonvolatility +
capacity, which do **not** go away with intensity.

| medium | response τ (with intensity) | verdict |
|---|---|---|
| **Fe:LiNbO₃** (holographic workhorse) | ~tens of s at ~W/cm² | 1–4 orders too slow |
| **co-doped LiNbO₃** | LN:Bi,Mg ≈ 170 ms; LN:Zr,Fe,Mn ≈ 0.95 s (both 532 nm, ~400 mW/cm²) | still ms–s [C2] |
| **sillenites BSO/BGO/BTO** | µs–ms at high I (~10³–10⁴× higher photorefractive *sensitivity* than Fe:LiNbO₃, from higher mobility/photoconductivity) | fast, but erasing readout + volatile [C3] |
| **BaTiO₃** | **record ~21 µs** in a specially modified crystal at high I; *ordinary* BaTiO₃ responds in **seconds–minutes** | prized for two-beam-coupling gain, not speed [C5] |
| **semi-insulating MQW GaAs/AlGaAs** | sub-µs, >10⁶ frames/s, ~1 MHz, 830 nm | best fast **modulator**, not a keeper [C4] |

[C2] Plain MgO doping does the *opposite* of speeding writes — it is the standard
optical-damage-resistance dopant, added to *suppress* photorefraction (raise
photoconductivity so gratings don't form). Sub-second photorefractive LiNbO₃ comes
from co-doping, not plain Mg; the old "Mg:LiNbO₃ 73 ms fast-writer" line was
backwards.

[C4] The MQW SLM is **not** a "keeper": its storage time *is* its response time
(sub-µs dielectric relaxation, no deep traps) — the very property that makes it
fast makes it unable to hold anything. It is the best real optical **fast
modulator / real-time correlator**, not a memory. Correct device numbers stand:
sub-µs at ~1 mW / 830 nm, >10⁶ correlations/s, ~3% diffraction efficiency at
~20 V applied field, ~2 µm-thick film — a tiny 2-D depth against a GB-scale
growing cache, volatile, destructive readout.

**The universal physics killer** (intensity-independent): **destructive readout +
a volatility dilemma.** The read beam sits in the crystal's sensitive band, so
every read partially erases the stored grating — fatal when the spec is
re-read-every-token. Making storage nonvolatile needs one of two *distinct*
mechanisms [C6]:
- **Thermal fixing** — a genuinely slow thermal develop step, 100–160 °C for
  ≥30 min (tens of minutes).
- **Two-color / two-center (doubly-doped) recording** — recording speed is
  comparable to ordinary photorefractive writing (**not** minutes); it addresses
  *destructive readout*, not write speed, but needs a separate gating/UV beam and
  trades away sensitivity and diffraction efficiency.

Neither yields an operating point that is simultaneously fast-append,
fast-nondestructive-read, and stable across a long context.

**Wrong memory classes.** GST phase-change is store-NV with melt-quench rewrites
and finite endurance (10⁵–10¹³ cycles); its write is asymmetric — RESET
(amorphize, melt-quench) ~ns–tens of ns, but **SET (crystallize) tens–hundreds of
ns and rate-limiting**, so a full rewrite is SET-bound (16 dB contrast) [C11].
FeRAM switches in ns but reads *electrically and destructively*, not as an emitted
wavefront. Both are the wrong class for an emitted-wavefront cache.

---

## 2. The emission mechanism — two paths and the 4f coupling

The cache lives in a writable medium and is **emitted into the weight glass each
token.** Two paths; Path A dominates.

**Path A — electronic-memory → SLM (E/O emitter, the practical winner).** The
cache sits in SRAM/HBM; a spatial light modulator imprints the stored K or V (or
Q) vector onto a coherent beam.
- **LCoS** (HOLOEYE GAEA-2.1: ~10 Mpixel, multilevel *phase*) — many pixels, but
  ~60 Hz (**≈16.7 ms frame; multi-ms LC settling**) [C7].
- **DMD/MEMS** (TI DLP7000: 32 kHz but *binary amplitude only*; ~125 Hz effective
  once real activation values are needed).
- **MQW SEED** (QCSE, 3–21 GHz) — the true GHz emitter, but arrays are small
  (10²–10³).
- **On-chip TFLN Mach-Zehnder** — highest per-lane bandwidth (canonical CMOS-voltage
  device, Wang et al., Nature 2018: **VπL ≈ 2.3 V·cm at ~100 GHz**; >110 GHz has
  been shown in a *different* hybrid Si–LN device — the two should not be stitched
  into one spec [C10]), at the cost of *serializing* the vector into d_model lanes.

**Path B — all-optical photorefractive holographic readout (no E/O).** Store each
key K as a volume index grating (Pockels/space-charge) in the sillenite; illuminate
with the reference/query beam; it Bragg-diffracts and re-emits the stored page
directly as light, 10³–10⁴ angle-multiplexed pages. Elegant emission — but
**disqualified for a per-token cache** by the ms-scale write (even reframed as
intensity-limited) and the erasing readout. Path B belongs to the *static weights*
(write-once, read-many). **Path A dominates.**

**The coupling — the 4f / VanderLugt correlator** (the physical realization of
"emit the stored vector, then pass it through the weight glass"):

> **Beam origin:** a single-frequency, collimated, spatially- and
> temporally-coherent laser illuminates the **input/SLM plane**, where the emitter
> imprints the stored K/V (or query) vector as phase/amplitude on the wavefront.
> **→ Fourier lens (focal length f):** a free 2-D optical Fourier transform.
> **→ Weight plane (back focal plane, @ f):** the etched weight hologram / matched
> filter *multiplies in the Fourier domain* — the static odd-dead weight glass
> doing the matmul as light passes through.
> **→ Second Fourier lens (f):** inverse transform.
> **→ Detector / output plane (@ f; total input→output = 4f):** a photodetector
> array reads the result and re-enters the nonlinearity + sampling + KV-append loop.

**Transit:** the free-space 4f leg runs in **ns (≈4f/c** — e.g. f = 5 cm gives
20 cm ≈ 0.7 ns); **ps is reachable only in the on-chip MZI-mesh variant** [C8],
which swaps the two Fourier lenses for a Mach-Zehnder mesh (same matmul, no
free-space FT). Coherence is a hard constraint on both the 4f filter and every
hologram: the weight/Fourier plane is an *interference recording*, so the emitter
must write onto a coherent beam (phase-capable LCoS or MQW/TFLN), never an
incoherent LED.

---

## 3. Theory identification

**KV-cache = supersolid-*like* Diamantane — but the mapping is sparsity-gated.**
[C13, load-bearing.] "Supersolid" is an **[ANALOGY]**, not a material claim
(inverter_and_helium.md: no diamondoid is a supersolid; the confirmed supersolids
are 2019 dipolar quantum gases, and the Kim–Chan He-4 claim was effectively
retracted). What is *grounded* is the mathematical property, rust-measured. The
supersolid ideal — rigid crystalline order **and** frictionless superflow
coexisting — maps to the two KV operations, **but only for the sparse fraction:**

- **Condensate (sparse fraction — attention sinks, heavy-hitters, low-rank KV,
  StreamingLLM/H₂O eviction):** the supersolid-like Diamantane. **APPEND** = the
  frictionless flow: a mobile vacancy threading the rigid syndrome at **O(log n)**,
  no re-encode. **READ** = the rigid committed lattice: every past K/V immutable.
  Here the syndrome / 2w melting-curve capacity (Prony → Berlekamp–Massey; the
  algebraic Nyquist rate for sparsity, inverter_and_helium.md) applies.
- **Gas (dense generic-token bulk):** a **glass, not a Diamantane.** No small
  sparsity w ⇒ no 2w syndromes, no melting-curve capacity, no "O(log n)
  frictionless append through the syndrome." A dense append is a plain **O(1)
  write**, a read is **O(n)**, with no syndrome or commitment structure at all.

So the *append/read duality* (rigid + immutable past + cheap append) is the honest
top-line claim; the *O(log n) frictionless append and the capacity law are
properties of the sparse syndrome representation only*, not of the whole cache.

**Attention = dynamic memory–memory coupling** (vs static weight–activation).
Clean rule: *a matmul is glass-static iff exactly one operand is a frozen trained
weight.*
- **MLP projection = glass-static:** one operand is the etched weight W (never
  re-read ⇒ weight-stationary optics fits, escapes the memory wall); the other is
  a live activation.
- **Attention QKᵀ and softmax(·)V = memory-dynamic:** **zero** frozen operands. Q
  is a fresh activation, K/V are the cache, softmax is per-step — nothing to etch.
  Both operands load from the store into a reconfigurable modulator. This *is* the
  corpus's "a fixed slab cannot do QKᵀ" wall (optical_llm_token_speed.md).

The tempting "attention is memory×memory in one diffraction shot" realization —
store K as a grating, illuminate with Q, read the correlator spot — is **Path B**
[C14], and therefore subject to the same fast-write wall (ms-scale grating write vs
~1 ms/token, plus erasing readout) and would require re-recording every cached K
grating each token. It is an elegant *static-weight / write-once* mechanism, an
aspirational aside, **not** a per-token attention engine. Per-token attention,
having zero frozen operands, falls back to **Path A** — both K and Q loaded from
electronic memory into a reconfigurable emitter — which is exactly wall #2 of
optical_llm_token_speed.md. And even in the Path-B aside the readout is squared:
the diffracted **field amplitude ∝ Q·K**; the detected **intensity ∝ |Q·K|²**, so
recovering the *signed* inner product needs coherent/homodyne detection, not the
raw spot intensity [C9].

**Context growth = gas filling the volume** (KV-cache = vapor pressure; activations
= working fluid). Two-fluid split: the **condensate** = the compressible,
exactly-enumerable core (O(1) index) that can freeze to a Diamantane; the **gas** =
the incompressible dense bulk carried in full. The **melting curve =
capacity/freezing threshold.**

---

## 4. The certify-the-memory angle — committed KV-cache

Two objects, and the upgrade between them is **sparsity-gated** [C15]:
- A plain **Merkle / hash accumulator** over the cache is the *classical crystal*:
  rigid and committed. Each append **hash-recomputes** an O(log n) path.
- A **Diamantane / homomorphic accumulator** is the *supersolid*: a committed cache
  whose append is a **homomorphic / linear update — no re-encode of old data**
  (inverter_and_helium.md).

The distinction is **homomorphic/linear update vs hash recompute**, *not* a cost
gap — both appends are O(log n). And the homomorphic (supersolid) version exists
**only for the sparse/compressible fraction** (same gate as §3): a **dense**
KV-cache is exactly-certifiable only as the plain Merkle commitment; it never gets
the supersolid version.

For the sparse fraction, Crystalline (the STARK) then proves the read/append
trace, and the cache becomes **committed + certified = testimony-grade memory
(zkML Level 3).** The catch: this certifies the *exact digital* cache. The
optically-emitted analog read (diffraction into the weight glass) is inexact and
can only be **Freivalds tolerance-checked** with a random light probe (shine random
r, verify A(Br)=Cr) — never exactly. Exact certification of the fast analog cache
read is **OPEN**; only the digital-shadow cache is exactly certifiable today.

---

## 5. Where it breaks — honest limits (every judge issue folded in)

- **Fast-write optical memory is the genuine unsolved block, and the write-speed
  argument itself is intensity-limited, not material-limited** [C1]. Response τ ∝
  1/I (Maxwell/dielectric-relaxation): the ms–s figures are snapshots at one
  intensity, and the same crystals speed up by orders of magnitude at high
  intensity (the BaTiO₃ 21 µs record is itself high-intensity in a specially
  modified crystal [C5]). The real kill is intensity-independent: **destructive
  readout + volatility dilemma + capacity/depth.** The dynamic cache stays
  **electronic**; "fast-write, high-density, nondestructive optical append memory
  at token rate" is the honest OPEN problem — the one result that would overturn
  this verdict.
- **Attention dynamics are the reconfigurable-modulator wall.** Zero frozen
  operands ⇒ attention *must* run through a reconfigurable emitter loaded from
  memory. The bottleneck is **E/O conversion bandwidth × pixel count (the
  emitter's space-bandwidth-time product), NOT the ns optical transit** through the
  weight glass. LCoS refresh (Hz–kHz), DMD binary rate (32 kHz), or photorefractive
  write (intensity-limited) caps token rate; only narrow MQW/TFLN reach GHz, at the
  cost of parallel width (~10¹³ modulated-elements/s best case, a fixed product
  however spent). This re-introduces exactly the electronic O/E/O + data-movement
  latency that optical_llm_token_speed.md names as the autoregressive loop floor
  (walls #2, #3). Optics lifts the compute ceiling; it does not remove the loop
  floor.
- **The Diamantane mapping and the capacity model are sparsity-only** [C13]. The 2w
  melting-curve capacity and O(log n) frictionless append hold only for **sparse**
  caches (sink/windowed/local, StreamingLLM, H₂O heavy-hitter eviction, low-rank
  KV). **Dense full attention is a glass**: O(1)-write / O(n)-read, no syndrome, no
  commitment structure, cache held in full. Only the append/read *duality* survives
  density; the capacity claim does not.
- **The certification upgrade is sparsity-gated** [C15]. A dense cache is
  exactly-certifiable only as a plain Merkle commitment (classical crystal, O(log n)
  hash recompute); the supersolid homomorphic accumulator (frictionless O(log n)
  update, no re-encode) is available only for the sparse fraction. The
  Merkle-vs-Diamantane difference is homomorphic vs recompute, not a cost gap.
- **The analog/exact certification wall.** The optically-emitted read is analog
  (~8-bit) and cannot be certified exactly — only **Freivalds-spot-checked** with a
  random probe as a *tolerance* test. A proof system for approximate/analog linear
  algebra is OPEN. Fast and certified are different tokens.
- **Device-number caveats** (supporting, not load-bearing): co-doped LiNbO₃ figures
  correctly attributed (plain MgO suppresses photorefraction) [C2]; sillenite
  advantage is ~10³–10⁴× *sensitivity*, not a clean 10⁵ [C3]; the MQW SLM is a fast
  modulator, not a keeper [C4]; ordinary BaTiO₃ is seconds–minutes, prized for gain
  [C5]; thermal fixing (tens of min) and two-color recording (fast, gated) are
  distinct mechanisms [C6]; LCoS GAEA is ~60 Hz / ≈16.7 ms with multi-ms LC settling
  [C7]; 4f transit is ns free-space, ps only on-chip [C8]; correlator intensity is
  |Q·K|², sign needs homodyne [C9]; TFLN VπL≈2.3 V·cm/~100 GHz and >110 GHz are two
  different devices [C10]; GST rewrite is SET-bound, tens–hundreds of ns [C11]; GQA
  Llama-70B at 32K is ~10–11 GB, not 60+ GB [C12].

---

## 6. The one clean architectural sentence

**The KV-cache is kept in electronic memory as a committed cache — supersolid-like
Diamantane only for its sparse condensate fraction (rigid over all past tokens,
frictionless on each O(log n) append), a plain glass with O(1)-write/O(n)-read for
its dense gas bulk — and it emits by imprinting each stored K/V vector onto a
coherent laser through a reconfigurable SLM (Path A), whose diffracted wavefront
the static odd-dead weight glass multiplies in the Fourier plane of a 4f
correlator, because no crystal is simultaneously the frozen weight lattice and the
fast, nondestructive, growing store.**

See tex/figures/fig_memory_emission.mmd for the signal path.
