# Other information transformations: where the worst-case-list / proximity-gap / residue-degree machinery genuinely bites

*2026-07-23, Track-C depth agent (`round_plan_fri_compressor_transformations.md`). Charge: survey
transformations NOT already covered (extractors/condensers, Ring-LWE, holographic codes, Kyber NTT
are done — see `it_lens_for_fri_starks.md`, `pq_crystals_connections.md`, `LOSSLESS_CONDENSER_LENS.md`).
Rank the survivors by (groundedness × stakes); honest negatives are first-class. Every external
claim tagged; at-source where reachable. Tag key per `RESEARCH_METHODOLOGY.md` §3: [THM]/[MEASURED]/
[VERIFIED source]/[GROUNDED corpus]/[DERIV]/[ANALOGY]/[PUN → killed]/[OPEN].*

*Verification note: eprint.iacr.org PDF endpoints sit behind a Cloudflare interstitial (403 to
non-browser fetches) this session; abstract HTML pages and secondary sources (ACM/Springer/
ethereum.org/EIPs) were reachable and are the [VERIFIED source] basis below. Where only the
abstract or a secondary summary was readable, the tag is [VERIFIED source: abstract]. The deeper
technical claims inherit `crystalware_network_coding.md`'s prior reading, which is itself
**abstract-level** (its ledger reads "[VERIFIED at source: 2026/1055 abstract]"), NOT deep-PDF; PDFs
remain 403 this session. The independent adversarial judge (`judge_transformations_survey.md`,
2026-07-23) re-confirmed the 2026/1055 and 2026/1367 abstracts **verbatim**, so the substance of the
load-bearing quotations stands at abstract level.*

> **⚠ CORRECTION 2026-07-23 (post-judge, MAJOR — `judge_transformations_survey.md` Finding 1).**
> The first draft of this note attributed **past-Johnson** `Λ_max` spending to 2026/1055
> ("the exact resource FRI-DAS-beyond-unique-decoding spends"). **That was a regime conflation and is
> wrong.** At source, 2026/1055 reaches **beyond the *unique-decoding* radius up to the *Johnson*
> radius** — its MCA analysis is Johnson-*proven*, i.e. it operates in the *classical* list-decoding
> interval `(unique-decoding, Johnson]` where the list is bounded by the Johnson bound itself and adds
> nothing new to price. The corpus's distinctive past-**Johnson** covered-strip result (`Λ_max = Λ₀`
> in `(γ*, γ_J)`) is therefore the **next, unbuilt frontier**, NOT the resource 2026/1055 already
> consumes. The positive is genuine but **conditional/frontier**, not realized-today. The SoK
> (2026/1367) report that the generic large-field MCA-past-capacity route was disproved in late 2025
> is the *motivation* for a smooth-`μ_n` arithmetic past-Johnson route, not evidence that any deployed
> work spends it. §0 row #1, §1.2, the bridge box, and tag-ledger line 5 below are corrected
> accordingly; §1 no longer contradicts §2 (which always correctly said MCA is Johnson-proven,
> beyond-Johnson conjectural).

---

## 0. FRONT-LOADED RANKED VERDICT

The machinery bites in **exactly one place with real stakes, and there it bites in only half the
landscape** — and that half is not the deployed one. Ranked by (groundedness × stakes):

| # | candidate | contact | what we ADD | verdict |
|---|---|---|---|---|
| **1** | **Ethereum DAS (PeerDAS / danksharding / FRIDA)** | **split: PUN-free but regime-gated** | `Λ_max` on `μ_n` past the **Johnson** radius is the proved resource a FRI-DAS pushed **past Johnson** *would* spend. 2026/1055 reaches only **beyond unique decoding up to Johnson** (MCA-proven, classical list); the corpus's past-Johnson strip is the **next frontier**, not what 2026/1055 already consumes | **HONEST NEGATIVE for deployed DAS** (KZG + unique-decoding RS: our past-Johnson machinery is irrelevant); **CONDITIONAL/FRONTIER POSITIVE** for a future transparent FRI-DAS pushed *past Johnson* (the late-2025 large-field MCA disproofs motivate the arithmetic route) |
| **2** | **Polynomial-commitment family (KZG / FRI / STIR / WHIR / Basefold / Ligero-Brakedown)** | mechanism, per family | which family prices soundness in the list-decoding regime (→ `Λ_max`) vs unique decoding vs algebraic binding | grounded; **stakes overlap Track A** — one tagged paragraph each, defer numbers to `fri_deployment_benchmark.md` |
| **3** | **Compressed sensing / Prony / super-resolution (finite-field, exact)** | **REAL mechanism** (Prony over `F_p` = our syndrome decoder verbatim) after killing the real-valued RIP half | the above-threshold ambiguity count **IS the RS list-decoding list size** (well-studied — spark/coherence just aren't the tools that give it); what is *ours* is only its **smooth-`μ_n` past-Johnson VALUE** `Λ_max = Λ₀` | grounded, conceptual yield; a remark, not a chapter |
| **4** | **Sketching / streaming (l0-sampling, linear sketches, robust streaming)** | **PARTIAL** — linear sketch = syndrome (real); l0-sampling's *`s`-sparse inner primitive* = `F_p` sparse recovery (real); but the robust-streaming worst-case is a **different axis** | nothing the robust-streaming worst-case needs (our seedless map *sidesteps* the Hardt–Woodruff seed-attack); a real *second* contact is the deterministic-vs-randomized `2w` tradeoff (our `k_max` law is the price randomization avoids) | weak survivor / near-miss — same "for-all" count as #3, wrong adversary model |
| **5** | **Network coding** | **REAL, already grounded** (`crystalware_network_coding.md`) | round's lens changes nothing; reinforces the DAS/`Λ_max` tie | **status confirmed, no redo** |
| — | Regenerating codes / repair bandwidth | **PUN** (shared "MDS/RS" only) | nothing | **KILLED** |
| — | Freivalds / PIT / polynomial-evaluation arguments | **PUN** (shared "polynomial over `F_p`") | nothing — soundness is the *channel-floor* term our arithmetic explicitly does not govern | **KILLED** |
| — | Proof-of-retrievability / PDP | same family as DAS | folds into #1's negative (unique-decoding erasure + spot-check) | **folded into #1** |

**The one-sentence yield.** Across every "other transformation," the smooth-domain worst-case list
bound `Λ_max` has genuine mechanism contact in precisely the systems that (a) test proximity to a
Reed–Solomon code by sampling and (b) *operate past the unique-decoding radius* — today only the
transparent-FRI-DAS / hash-PCS frontier, never a deployed KZG system. But its **distinctive
past-Johnson** value bites only *past the Johnson radius*, which no built system yet reaches (2026/1055
stops at Johnson); in the built (unique-decoding, up-to-Johnson) regime the relevant facts are
classical (MDS distance, Johnson/Guruswami–Sudan list size) and our past-Johnson work adds nothing.
Everywhere outside this frontier the contact is either a classical unique-decoding/MDS fact or a
vocabulary pun.

---

## 1. Ethereum DATA AVAILABILITY SAMPLING — the highest-stakes candidate (split verdict)

### 1.1 The at-source question, answered precisely: unique decoding, list decoding, or proximity gaps?

DAS has **two** decoding-flavored guarantees, and they must not be conflated:

- **Reconstruction guarantee** (a light node, or the network, can rebuild the blob from the available
  fraction). PeerDAS extends each blob by a **1-D Reed–Solomon** code, `≈2×` blow-up (e.g. 64 → 128
  cells), and any **≥ 50%** of cells reconstruct the degree-`<k` polynomial by interpolation
  [VERIFIED source: EIP-7594 / ethereum.org; `crystalware_network_coding.md` §2c]. This is **erasure
  interpolation from an MDS code — strictly *below* even the unique-decoding radius** (erasures, not
  errors). It is classical (Reed–Solomon 1960); **residue degree `f = ord_n(p)`, the melting curve,
  proximity gaps play no role.** Full danksharding's 2-D RS is likewise unique (tensor interpolation).

- **Soundness guarantee** (a malicious block builder cannot make *unavailable* data pass enough
  samples). This is the binding of the **commitment**, and it splits by scheme:
  - **PeerDAS / KZG (deployed):** binding is **algebraic** — the KZG commitment *is* to the
    polynomial; a valid cell-proof certifies that cell is the true evaluation of the committed
    polynomial [VERIFIED source: EIP-7594 cell-KZG-proofs]. There is **no list / proximity object**
    (the committed object is a polynomial by construction). The MDS *distance* still underlies
    sampling and reconstruction — it is why "any ≥50% of cells reconstruct" and why a sampler that
    hits random cells rejects unavailable data — but that is a **unique-decoding / erasure fact, never
    a list one**; sampling soundness is a counting/union bound over the available fraction plus
    binding (pairing/`d`-DLOG), with no proximity-gap or list component anywhere. Not on any *list*
    decoding radius.
  - **FRIDA / transparent FRI-DAS:** the commitment is a Merkle root over an *alleged* codeword, so
    soundness needs a **proximity test** — FRI — to force "the committed word is close to RS."
    **FRIDA (Hall-Andersen–Simkin–Wagner, CRYPTO 2024, 2024/248) is analyzed at the *unique-decoding
    radius*** [VERIFIED source: abstract + ZKSecurity summary + `crystalware_network_coding.md` §2c]:
    proximity within unique decoding ⟹ a *unique* closest codeword ⟹ a well-defined reconstruction
    target. Here **proximity gaps are the FRI soundness mechanism and unique decoding is the
    reconstruction target** — list decoding does not enter.

> **Crisp answer to the charge.** DAS reconstruction rests on **unique decoding** (in fact MDS
> erasure interpolation, below unique decoding). DAS soundness rests on **commitment binding** —
> *algebraic* for KZG (no code-distance object), *proximity-test* (FRI proximity gaps, at the
> unique-decoding radius) for FRIDA. **List decoding / worst-case list size enters DAS in exactly one
> place: the optimization that pushes FRI-DAS past unique decoding.**

### 1.2 Where our bounds touch it — and where they honestly do not

**The negative (deployed DAS).** For PeerDAS and any KZG-anchored danksharding, the smooth-domain
**past-Johnson** worst-case list machinery — norm rigidity, `Λ_max`, the melting curve, `f = ord_n(p)`
delineation — **is irrelevant**. The reason is structural, not incidental: KZG binding removes the
"which codeword" ambiguity that list decoding measures, and reconstruction is a below-unique-decoding
erasure fact. **This is a first-class honest negative:** *our machinery does not touch deployed DAS
because deployed DAS is an algebraically-bound, unique-decoding erasure system, and our contribution
is precisely about the list ambiguity past Johnson that binding + unique decoding eliminate.*
[DERIV, grounded on EIP-7594 + `it_lens_for_fri_starks.md` §1]

**The positive — CONDITIONAL / FRONTIER (transparent FRI-DAS past Johnson).** FRIDA's restriction to
the unique-decoding radius is *the* source of its large commitments; shrinking them means operating in
the **list-decoding regime**. **"Extending FRIDA Beyond Unique Decoding for Free" (Mohnblatt et al.,
2026/1055)** does exactly this — but only so far: it defines *opening-consistency **with assign*** — a
property that **"crucially does not depend on the unique-decoding radius of the code"** — and analyzes
FRI-DAS **beyond unique decoding up to the Johnson radius** using **mutual correlated agreement
(MCA)**, yielding **smaller commitments** [VERIFIED source: abstract + IACR-news + search
corroboration]. Crucially, its MCA analysis is **Johnson-*proven***, so 2026/1055 spends the
**classical up-to-Johnson list size** (Johnson / Guruswami–Sudan) — an object that is *not* new and
that the corpus's past-Johnson work does **not** improve. Pushing the radius **past Johnson** — the
corpus's covered strip `(γ*, γ_J)` where `Λ_max = Λ₀` is *proved* (`it_lens_for_fri_starks.md` §2, §4;
`THE_FORMULA.md`; arithmetic self-averaging C1 past it) — is a **further, unbuilt step**. And since the
SoK (2026/1367) reports the **generic large-field MCA route past capacity was disproved in late 2025**,
a smooth-`μ_n` **arithmetic** past-Johnson bound is exactly what such a step would require. That is the
corpus's contribution as a **future** DAS input, not a cost of any current scheme. The
beyond-unique-decoding frontier is nonetheless a live engineering target — **Deep-FRIDA** (smaller-size
transparent DAS, Cybersecurity 2026, `10.1186/s42400-026-00564-9`) and **FRIVail** (FRI-Binius DAS,
2025/2292) chase smaller commitments [VERIFIED source: listings] — so a future member pushed past
Johnson is plausible, not fanciful.

> **The bridge, at exact strength and no stronger:** *IF a FRI-DAS is pushed **past the Johnson
> radius** (2026/1055 is not — it stops at Johnson), THEN `Λ_max = Λ₀` on smooth `μ_n` in the covered
> strip is the proved resource it would spend; our past-Johnson list bound is a **future** DAS
> commitment-size input, not a cost of any current scheme and not a competitor to any.* The late-2025
> large-field MCA-past-capacity disproofs (2026/1367) are the motivation for taking the *arithmetic*
> smooth-domain route to that frontier. [DERIV + VERIFIED source 2026/1055, 2026/1367; = a corrected,
> conditional sharpening of `crystalware_network_coding.md` §2c.]

**Stakes.** High and asymmetric. The negative closes off the loudest possible overclaim ("our RS list
work secures Ethereum DAS" — false for what is deployed). The positive is narrow and **conditional**:
past-Johnson worst-case list size *would* be a design knob for a production-track (post-quantum,
trusted-setup-free) DAS **only once such a system is pushed past Johnson** — which none is today
(2026/1055 stops at Johnson). What is real *now* is that shrinking transparent-DAS commitments is an
active target and past-Johnson is the *next* lever on that same axis; the corpus supplies the proved
arithmetic for that lever before anyone has needed it.

**Tractability.** The bridge object already exists in the corpus (`Λ_max`, covered strip, C1). What is
*not* done: pricing a concrete FRI-DAS parameter set (blob size, sample count, commitment size) under
(a) unique decoding, (b) our covered-strip bound, (c) the up-to-capacity conjecture — the DAS analogue
of Track A's STARK repricing table. That is a well-posed, tractable follow-up (shares machinery with
`fri_deployment_benchmark.md`).

**Tag:** [VERIFIED source: EIP-7594, 2024/248, 2026/1055 (abstracts/secondary)] + [DERIV] + [GROUNDED
corpus: `Λ_max`, covered strip, C1].

---

## 2. Polynomial-commitment landscape — one tagged paragraph each

Where worst-case-vs-average list bounds enter each family's soundness. The organizing reference is the
**SoK "Hash-Based Polynomial Commitments and Low-Degree Tests: From FRI to Basefold, STIR, and WHIR"
(2026/1367)**, which names the soundness axis — **unique decoding / Johnson list-decoding bound /
capacity (conjectural)** — as *"the load-bearing and least-consistently-reported dimension of the
design space,"* and records that the **up-to-capacity forms, including the MCA conjecture behind the
newest schemes, were disproved over large fields in late 2025, while Johnson-bound soundness is
unaffected and the repricing is modest** [VERIFIED source: 2026/1367 abstract]. This is the exact
frame the corpus already operates in (Crites–Stewart / KKH / Diamond–Gruen; `ethereum_fri_pcs.md` §3).

- **KZG** — *no contact.* Binding is algebraic (pairing/`d`-DLOG); the committed object is a polynomial
  by construction, so there is no distance-to-code object, no list, no proximity gap. Worst-case list
  bounds are meaningless here. [DERIV, grounded]
- **FRI / STIR / WHIR** — *primary contact.* Soundness is priced by **proximity gaps → correlated
  agreement → MCA**; proven up to **Johnson**, conjectured up to **capacity**. WHIR runs *"with
  proximity parameters up to the Johnson list-decoding bound"* and carries an **MCA conjecture** for
  the beyond-Johnson regime [VERIFIED source: 2026/1367; search]. `Λ_max` past Johnson is the resource;
  this is Track A's core — numbers there, not here. [GROUNDED corpus + VERIFIED source]
- **Basefold / FRI-Binius** — *list-regime contact, explicitly.* **"Basefold in the List Decoding
  Regime" (2024/1571)** and the non-linear subcode-correlated-agreement variant push Basefold-like
  and row-batched FRI-Binius protocols into list decoding [VERIFIED source: 2024/1571 listing]. Binius
  lives on **additive** subspace domains — the one family (BKR subspace polynomials) where a
  worst-case super-poly RS list construction is *native*, per `it_lens_for_fri_starks.md` §3.2; so the
  worst-case-vs-average question has the *opposite* shape there. [GROUNDED corpus + VERIFIED source]
- **Ligero / Brakedown** — *unique-decoding contact.* Interleaved / tensor linear-code tests, classically
  analyzed at proximity `< d/3` (unique decoding) via correlated agreement of the *interleaved* code.
  Worst-case list size enters only if pushed past unique decoding (as WHIR/Basefold do); at their
  standard `e < d/3` parameters our past-Johnson machinery adds nothing. [DERIV — abstract-level;
  not re-verified at source this session, tag [OPEN-verify] for the exact radius per implementation]
- **New (worth flagging for Track A):** **"Reed–Solomon Mutual Correlated Agreement Beyond the Johnson
  Radius" (2026/1432)** — directly in our past-Johnson MCA territory; **"FRI Soundness Above the
  Johnson Bound via Threshold Halving" (2026/858)** already in `ethereum_fri_pcs.md` §3. [VERIFIED
  source: listings]

**Verdict:** grounded but stakes overlap Track A; keep as a one-paragraph taxonomy with pointers.

---

## 3. Compressed sensing / Prony / super-resolution — real mechanism after the pun-guard

### 3.1 Kill the pun, keep the mechanism

Two objects wear the words "sparse recovery," and only one is ours:

- **[PUN → killed] Real-valued compressed sensing (RIP / coherence / spark of *random* Gaussian
  measurement matrices; ℓ₁ minimization; noise-robust recovery).** Different field (`ℝ`), different
  failure mode (stability under noise), different matrix ensemble (random real). Our finite-field
  worst-case-list machinery says **nothing** about it; the shared word "spark/recovery" is a pun.
  Do not transport.
- **[REAL mechanism] Exact finite-field sparse recovery = Prony / super-resolution over `F_p`.**
  **Prony's method is syndrome decoding of the dual Reed–Solomon code** — power sums → error-locator
  polynomial (Berlekamp–Massey) → root-finding (Chien) → values (Forney) [VERIFIED source: search
  corroboration ("Prony can be seen as syndrome decoding of the dual to the RS code") + standard
  (Blahut)]. **This is Diamantane's decoder verbatim** (`crystalware_network_coding.md` §2a;
  `experiments/network_coding_headroom.py` — same Berlekamp–Massey + Chien + Forney over BabyBear).
  The unifying survey is **"Sparse polynomial interpolation: sparse recovery, super-resolution, or
  Prony?" (Adv. Comput. Math., 2019/2020)** — it names the three vocabularies for one object
  [VERIFIED source: Springer listing]. Vandermonde/DFT **spark is classical** (`= 2w+1` rows ⟹ any
  `2w` columns independent = MDS), so the *unique-recovery threshold* `2w` power sums ↔ `w` locations
  is exactly our **melting curve** [GROUNDED corpus].

### 3.2 What worst-case list size adds that spark/coherence does not

Spark and coherence certify the **unique-recovery threshold** and nothing above it. The right
prior-art frame for "above threshold" is the **for-all vs for-each** dichotomy of the sparse-recovery
literature (Gilbert–Indyk survey): a **for-all** (uniform) guarantee must succeed for *every* sparse
signal against one fixed public matrix; a **for-each** guarantee holds only for a signal fixed before
the (random) matrix is drawn [VERIFIED source: Gilbert–Indyk *Sparse Recovery Using Sparse Matrices*].
**For-all/for-each IS the worst-case/average distinction** — and our `Λ_max` is a for-all quantity:

> **[DERIV] Above the unique-recovery threshold, the worst-case list size `Λ_max` = the number of
> `≤ w'`-sparse explanations that share the same `2w` power sums on `μ_n`, in the worst case — i.e.
> the *for-all ambiguity* of under-sampled Prony recovery on a smooth roots-of-unity domain.** By the
> Prony = dual-RS identity above, **that count IS the RS list-decoding list size** — the number of RS
> codewords in a Hamming ball, an object studied for decades (Johnson, Guruswami–Sudan, and the
> corpus's own past-Johnson work). So the *quantity* is not new. What spark and coherence do is
> different: spark says "unique below threshold," coherence gives a stability radius; **neither is a
> tool that counts the above-threshold list at all.** And what is *ours* is not the quantity's
> existence but its **smooth-`μ_n` past-Johnson VALUE**: `Λ_max = Λ₀` in the covered strip
> (`THE_FORMULA.md`; the melting-curve boundary). The reframing for the compressor paper: Diamantane's
> melting curve is the for-all recovery threshold of finite-field Prony, and its past-Johnson list
> value is the RS list size on `μ_n` that our arithmetic pins down.

**Prior art.** The above-threshold count itself is **not** open — it is the RS list-decoding list
size, studied for decades (Johnson, Guruswami–Sudan, and the corpus's own past-Johnson work). What is
thin is the *value on smooth roots-of-unity domains past Johnson*: the CS literature studies list
recovery of *codes* (Guruswami–Indyk) and for-all/for-each thresholds, but — as far as reachable this
session, and per the judge's independent prior-art pass (`judge_transformations_survey.md` Finding 3:
found the standard "Prony = dual-RS syndrome decoding" framing but **no** paper computing the
worst-case count on roots-of-unity past Johnson) — no one has computed that specific `μ_n` past-Johnson
value. [OPEN — a targeted pass ("list decoding Prony", "ambiguity of sparse Fourier below Nyquist",
"identifiability of super-resolution past the Rayleigh limit over finite fields") before any novelty
claim.] Honest status: the *quantity* is a well-studied RS list size; the *smooth-`μ_n` past-Johnson
value* `Λ_max = Λ₀` is ours, and I have not confirmed no one has stated that value.

**Stakes / tractability:** conceptual — this reframes Diamantane's melting curve as "the for-all
threshold of finite-field Prony, and `Λ_max` as its above-threshold ambiguity." A clean remark for
the compressor paper; tractable (all machinery in hand); modest stakes. **Tag:** [VERIFIED source:
Prony=syndrome, Gilbert–Indyk for-all/for-each] + [DERIV] + [GROUNDED corpus] + [OPEN prior-art].

---

## 4. Sketching / streaming — partial contact, wrong adversary (near-miss)

**The real mechanism, scoped precisely.** A **linear sketch is a syndrome**: both are `F_p`-linear
(or `ℝ`-linear) maps `v ↦ Mv` to a low-dimensional space. l0-sampling's **`s`-sparse-recovery inner
primitive** (1-sparse recovery via `(Σ v_i, Σ i·v_i, fingerprint)` over a prime field; `s`-sparse
composes these) **is** Prony/Berlekamp–Massey (§3), hence our decoder — genuine mechanism contact.
But our object is that **inner primitive only**, not the whole l0-sampler: the sampler wraps it in
**randomized level-subsampling** (geometric level sets, hashed selection), and *that randomized outer
layer* is where the seed lives. So "linear sketch = syndrome" is exact; "l0-sampling = our decoder"
**over-identifies** — our seedless map is the deterministic core, missing precisely the randomized
layer the adaptive adversary attacks (which *reinforces* the different-adversary verdict below).
[DERIV + VERIFIED source: standard l0-sampling constructions]

**Why it is nonetheless a near-miss for our worst-case theme.** The headline worst-case result in
streaming — **Hardt–Woodruff: linear sketches are inherently non-robust to an adaptive adversary**,
and the **Ben-Eliezer et al. robust-streaming framework** that repairs it [VERIFIED source: JACM
2021 *A Framework for Adversarially Robust Streaming*; Ben-Eliezer–Yogev] — is about a **different
worst-case axis than ours**:

- Their adversary is **adaptive** and attacks a **randomized** sketch by *learning its random seed*
  from the outputs. The failure is seed-recovery, not input-count ambiguity.
- **Our syndrome map is a fixed, public, deterministic map with no seed.** The Hardt–Woodruff attack
  has nothing to learn; our object is *inherently the "for-all" / deterministic sketch*. A
  deterministic sketch that is for-all-correct is *automatically* robust — that is the point of the
  for-all guarantee (§3.2).

> **[DERIV] Our deterministic syndrome *sidesteps* the robust-streaming worst-case rather than
> answering it.** What we would add — the for-all ambiguity count `Λ_max` above the sparsity
> threshold — is the *same* quantity as §3, and it is precisely the object the robust-streaming
> literature does **not** compute (they study randomized seed-robustness, not deterministic
> above-threshold ambiguity). So: real mechanism contact, but the marquee "robust streaming = our
> worst-case-vs-average" identification is **false** — different adversary, different failure.

**The genuine tradeoff bridge (not to be discarded).** "Sidesteps" is not "null." A deterministic
*for-all* sketch is not free — recovering every `w`-sparse vector demands **`≥ 2w` measurements**
(the note's own "spark `= 2w+1` rows" fact; the corpus's `k_max = ⌊W/w⌋` melting-curve law). **That
deterministic-recovery lower bound is exactly the price randomized streaming pays randomization to
avoid** — buying sublinear/for-each recovery at the cost of the seed-attackable robustness
Hardt–Woodruff exploits. So the two settings sit at opposite corners of one **deterministic-vs-
randomized** tradeoff: our map is the *"expensive (`2w`) but robust (seedless)"* corner that robust
streaming is trying **not** to pay for. This is a real contact — and it ties §4 back to the corpus's
`k_max` law — it is just a *tradeoff* bridge, not a worst-case-theme identification. [DERIV + GROUNDED
corpus: `k_max = ⌊W/w⌋`]

**Verdict:** weak survivor. The l0-inner-primitive ↔ Prony ↔ our-decoder chain is a genuine mechanism
link (linear sketches = syndromes is worth one sentence), and the deterministic-vs-randomized `2w`
tradeoff is a real second contact — but it yields the same for-all count as #3 and does **not**
connect to the adversarially-robust-streaming worst-case, which is a seed-robustness question our
seedless map does not have. Lower stakes than #1–#3. **Tag:** [DERIV] + [VERIFIED source:
Hardt–Woodruff / Ben-Eliezer] + [GROUNDED corpus: `k_max`] + [PARTIAL / near-miss].

---

## 5. Network coding — already grounded; round's lens confirms, does not change

Covered in depth by `crystalware_network_coding.md` (verdict verified at source: Ahlswede–Cai–Li–Yeung
2000, Li–Yeung–Cai 2003, Ho et al. 2006 RLNC, Luby/Shokrollahi fountain). I **read
`experiments/network_coding_headroom.py`** (the parked artifact): it establishes, by exact BabyBear
computation, (A) `E_w` is `F_p`-linear so *sum of syndromes = syndrome of sum* — RLNC is free
[THM+MEASURED, 200 trials zero mismatch]; (B) the headroom law **`k_max = ⌊W/w⌋`** with a sharp
decode cliff (100% at k=8 → 0% at k=9, `W=64,w=8`) [MEASURED]; (C) cancellation is `~1/p` for honest
coefficients, forcible by a chosen-coefficient adversary [MEASURED].

**Does this round's worst-case-list lens change its status? No.** The lens *reinforces* one link:
in-network combining ≡ FRI batching, whose soundness is CA/MCA (Johnson-proven; 2026/1055's DAS use
stays at Johnson). Network coding therefore touches our **past-Johnson** work only through the same
**conditional future-frontier** channel as #1 — i.e. only *if* a FRI-DAS is pushed past Johnson — not
independently and not through any deployed or currently-built system. The `k_max=⌊W/w⌋` law is a
*unique-decoding* (Berlekamp–Massey) fact, orthogonal to `Λ_max`.
**Status: grounded, done; no redo warranted.** [GROUNDED corpus + MEASURED artifact]

---

## 6. KILL-LIST (honest negatives — first-class outputs)

- **Regenerating codes / repair-bandwidth / distributed storage (Dimakis et al.; MSR/MBR).**
  **KILLED — pun.** The theory is MDS + subpacketization + interference alignment; the free parameters
  are the storage/repair-bandwidth tradeoff and subpacketization level. **`f = ord_n(p)`, the
  smooth-domain 2-adic structure, and the melting curve do not appear** — field size matters only for
  *existence* (large enough for the alignment), never the residue degree or NTT-friendliness. The only
  shared vocabulary is "MDS / Reed–Solomon." No worst-case-list contact: repair operates strictly
  within unique decoding. Fenced as a neutral structural fact. [DERIV; standard — not a candidate.]

- **Freivalds / polynomial identity testing / polynomial-evaluation arguments.**
  **KILLED — pun, and instructively so.** Freivalds' `r^T(AB−C)=0` and PIT soundness are
  **Schwartz–Zippel per-point** facts: a nonzero low-degree polynomial vanishes at a random point with
  probability `≤ deg/|F|`. In our IT lens (`it_lens_for_fri_starks.md` §1, §4) this is the **channel
  noise floor `n/|𝔽_e|` governed by the *extension* field** — the *pure-IT converse* term, explicitly
  the one object our *arithmetic* source-condensing machinery does **not** and need not govern.
  There is no code-distance, no list, no proximity gap. Sharing "polynomial over `F_p`" is a pun; the
  soundness mechanism is orthogonal. [DERIV, grounded on the it-lens converse split.]

- **Proof-of-retrievability / provable data possession (PoR / PDP).**
  **FOLDED into #1's negative.** Mechanism = erasure code (often RS) + random spot-checking +
  homomorphic tags — the same *unique-decoding erasure + sampling* shape as KZG-DAS. Reconstruction is
  below unique decoding; audit soundness is the homomorphic-tag / commitment binding. Our past-Johnson
  list work does not touch it for the identical reason it does not touch PeerDAS. Not a separate
  survivor.

---

## 7. TAG LEDGER

| claim | tag |
|---|---|
| PeerDAS = 1-D RS `2×` extension, reconstruct from ≥50% cells (MDS erasure interpolation, below unique decoding); KZG cell proofs bind algebraically | [VERIFIED source: EIP-7594 / ethereum.org] |
| DAS reconstruction = unique/erasure decoding; soundness = binding (algebraic KZG vs proximity-test FRI); list decoding enters ONLY beyond-unique-decoding FRI-DAS | [DERIV + VERIFIED source] |
| FRIDA (2024/248) analyzed at the unique-decoding radius; large commitments the cost | [VERIFIED source: abstract — independently re-confirmed 2026-07-23 + ZKSecurity summary] |
| 2026/1055 "opening-consistency with assign" extends FRI-DAS **beyond unique decoding up to Johnson** (MCA-*proven*) → smaller commitments; spends the **classical up-to-Johnson list size**, NOT a past-Johnson quantity | [VERIFIED source: abstract — independently re-confirmed 2026-07-23 + IACR-news] |
| **(CORRECTED, judge Finding 1)** `Λ_max` on `μ_n` **past Johnson** = the proved resource a FRI-DAS *pushed past Johnson* **would** spend; it is the **next frontier**, NOT what 2026/1055 (which stops at Johnson) consumes; a **future** DAS input, not a competitor | [DERIV + GROUNDED corpus] |
| Deployed KZG-DAS: our past-Johnson worst-case list machinery is IRRELEVANT (honest negative) | [DERIV, grounded] |
| SoK 2026/1367: soundness axis = unique / Johnson / capacity; up-to-capacity + MCA conjectures disproved over large fields late 2025; Johnson unaffected | [VERIFIED source: 2026/1367 abstract] |
| KZG no list contact; FRI/STIR/WHIR = proximity-gap/MCA (Johnson proven, capacity conjectured); Basefold/FRI-Binius in list-decoding regime (2024/1571); Ligero/Brakedown unique-decoding | [VERIFIED source (WHIR/Basefold) + DERIV (Ligero radius [OPEN-verify])] |
| Prony over `F_p` = syndrome decoding of dual RS = Diamantane's Berlekamp–Massey decoder; unique-recovery threshold = melting curve | [VERIFIED source (Prony=syndrome; ACM survey) + GROUNDED corpus] |
| Real-valued RIP/coherence/spark CS is a PUN on "sparse recovery"; killed | [PUN → killed] |
| for-all vs for-each (Gilbert–Indyk) = worst-case vs average; `Λ_max` = for-all ambiguity above threshold on `μ_n`; spark/coherence do not count it | [VERIFIED source + DERIV] |
| prior art for this exact "list sparse recovery" count unconfirmed | [OPEN prior-art] |
| linear sketch = syndrome (exact); l0-sampling's `s`-sparse *inner primitive* = `F_p` sparse recovery = our decoder (real mechanism); "l0-sampling = our decoder" over-identifies (misses the randomized outer layer) | [DERIV + VERIFIED source: standard l0-sampling] |
| Hardt–Woodruff / Ben-Eliezer robust-streaming worst-case = adaptive-adversary-vs-randomized-seed = DIFFERENT axis; our deterministic seedless map sidesteps it | [DERIV + VERIFIED source: JACM 2021] |
| genuine *second* contact: deterministic for-all recovery costs `≥2w` measurements (= corpus `k_max=⌊W/w⌋`) — the price randomized streaming avoids paying; a deterministic-vs-randomized tradeoff bridge, not a worst-case-theme identification | [DERIV + GROUNDED corpus: `k_max`] |
| network coding grounded (`crystalware_network_coding.md`); `k_max=⌊W/w⌋` unique-decoding fact; touches `Λ_max` only via DAS channel; status unchanged | [GROUNDED corpus + MEASURED artifact] |
| regenerating codes: no `f=ord_n(p)` / smooth-domain contact (MDS+subpacketization+alignment); pun on "RS/MDS" | [DERIV — killed] |
| Freivalds/PIT: Schwartz–Zippel per-point = channel-floor term (extension field), NOT source-condensing; pun on "polynomial" | [DERIV, grounded on it-lens converse split — killed] |

## 8. Honest gaps / followups

- **DAS repricing table not built** (§1.2): the tractable, high-value follow-up — a FRI-DAS
  parameter set priced under unique / covered-strip / capacity, the DAS analogue of Track A's STARK
  table. Shares machinery with `fri_deployment_benchmark.md`.
- **PDFs behind Cloudflare this session:** 2024/248, 2026/1055, 2023/1079 read via **abstract** +
  secondary sources; the *deep* technical claims (exact FRIDA consistency-criterion statement, the
  2026/1055 main theorem's precise radius/list-size dependence) rest on **abstract-level** reading —
  `crystalware_network_coding.md`'s backstop is itself abstract-level, NOT deep-PDF. The judge
  independently re-confirmed the 2026/1055 and 2026/1367 abstracts verbatim, so the substance stands
  at abstract level; re-verify against the PDFs (the Johnson-vs-past-Johnson radius above all) when a
  browser-capable fetch is available.
- **"List sparse recovery" prior-art pass** (§3.2) before any novelty claim on the above-threshold
  ambiguity count.
- **Ligero/Brakedown exact proximity radius** per deployed implementation [OPEN-verify] (§2).
- **Not touched (other tracks):** FRI/STARK repricing numbers (Track A `fri_deployment_benchmark.md`);
  Diamantane prior-art/benchmark (Track B `diamantane_prior_art_and_benchmark.md`).
