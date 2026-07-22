# Adversarial audit: can a quantum adversary break "the arithmetic core is quantum-immune; Shor finds nothing"?

*2026-07-22, adversarial-audit agent. Charge: try to BREAK the immunity claim of
`machine_quantum_capabilities.md` §A / `pq_security_lens.md` §1.1. Companions read at source
this session: Kachigar–Tillich quantum ISD (ePrint 2017/213), CMSZ "Post-Quantum Succinct
Arguments" (arXiv 2103.08140 = ePrint 2021/334, FOCS'21), Chiesa et al. "Quantum Rewinding for
IOP-Based Succinct Arguments" (ePrint 2025/947 = arXiv 2411.05360), BHT/Zhandry collision line,
Bernstein cost analysis. Canon terms per `paper_terminology_policy.md` Amendments 4–6 (Λ_max,
condensate/gas, defect/exceptional prime, decimation step, layer, round, Crystalline, Diamantane).
Tags: [VERIFIED source] / [VERIFIED corpus] / [COMPUTED] / [RECALLED] / [OPEN].*

---

## 0. VERDICT — read first

> **The immunity claim SURVIVES, and it survives for the right reason: the core statements are
> counting bounds (worst-case list size Λ_max, MCA error ε_mca, proximity radius δ), and a
> counting bound is not a computation — there is no algorithm, quantum or classical, that changes
> how many codewords sit in a Hamming ball.** Shor's engine (period-finding / HSP / discrete log)
> has **no valid input** anywhere in the machine: every periodic or group-structured object in the
> protocol (the domain μ_n, the syndrome map E_w, the exceptional-prime discriminator, the
> condensate index) is **public**, so there is no secret period to extract. **[VERIFIED corpus +
> COMPUTED, this audit]**
>
> **The sharpest attack found does not touch the core at all.** It is a **collision attack on an
> under-provisioned Merkle shell**: effective deployed soundness is `min(core [immune], shell
> [hash-capped])`, and a quantum collision (BHT, `2^{n/3}` queries) on a digest sized only for the
> classical birthday bound lets a cheating prover open a commitment two ways — defeating soundness
> **no matter how good Λ_max is.** The core's immunity is *necessary but not sufficient*; the
> quantum adversary wins, if anywhere, in the **casing**, and the collision row is where the
> pricing is genuinely contested.
>
> **The one real parameter correction (favorable): the corpus's "3λ / BHT-conservative" digest
> column is an over-conservative query-model bound, not the operative recommendation.** Under the
> realistic cost model (Bernstein; van Oorschot–Wiener; NIST/CNSA posture) the quantum collision
> advantage evaporates and **2λ digests suffice** — so the proved-strip proof-size value is
> **unchanged post-quantum**, not 1.5× larger. See §3 and the amendment in §4.

### Verdict table

| # | attack surface | best known quantum advantage | effect on our parameters | verdict |
|---|---|---|---|---|
| A | **Core counting bounds** (Λ_max, ε_mca, δ, query soundness `(1−δ)^t`) | **none** — a fixed combinatorial count is not a search target | none | **IMMUNE (by type)** |
| B1 | **Prover-side decoding** — find a codeword within δ of a target (generic-code view) | quantum ISD (Bernstein Grover-Prange `2^{0.0603n}`; Kachigar–Tillich walk `2^{0.0587n}`) ≈ halves the *generic* decoding exponent | **none on us** — wrong code family (random ≠ RS) and wrong object (the count, not the search) | **IMMUNE (misdirected)** |
| B2 | **Prover-side RS list decoding** (Guruswami–Sudan / list *size*) | no known quantum speedup; GS is already poly-time; list *size* is an existence count | none | **IMMUNE** |
| C | **Cheating quantum prover in the interactive argument** (rewinding / state-restoration) | covered: CMSZ + Chiesa'25 prove interactive Kilian/BCS PQ-secure in the standard model given a **collapsing / collapse-binding** VC | soundness preserved; VC must be *collapsing* (⊇ collision-resistant) | **PRICED (proven safe)** |
| D | **Hidden-period / Shor / HSP on core objects** (μ_n, E_w syndrome map, exceptional primes, condensate index, grinding salt) | **none** — no secret, valuable period exists; every candidate is public or is a preimage search (Grover, not Shor) | none | **IMMUNE (no HSP instance)** |
| E | **Preimage on the Merkle/FS hash** (Grover) | `2^{n/2}`, Grover-optimal (BBBV) | digest **2λ**; grinding `ζ → ζ/2` | **PRICED (2λ, exact)** |
| **F** | **Collision on the Merkle vector commitment** (binding) | **BHT `2^{n/3}` queries** (Zhandry-tight lower bound `Ω(2^{n/3})`), but needs `2^{n/3}` qRAM | query model → **3λ**; **cost model → 2λ suffices** (operative) | **PRICED — 2λ operative, 3λ margin** |
| G | **Grinding / FS re-roll** (Q2 barrier) | Grover on the PoW nonce, `ζ → ζ/2` | double grinding `ζ → 2ζ` | **PRICED** |
| H | **Conjecture-drift inheritance** (deploying past the proved strip on a refuted capacity conjecture) | none *quantum-specific* — broken classically and quantumly alike | deploy only in the proved strip | **OPEN (not a quantum issue)** |

Only rows **E, F, G** carry a genuine quantum price, and all three live in the **shell** (hash /
Fiat–Shamir / grinding), exactly the campaign's cheap extension-governed lever. **No row touches
the arithmetic core.** Row **F** is the only one whose accepted pricing the corpus states too
conservatively (§3–§4).

---

## 1. TAXONOMY — what "attack the core" can even mean

The core statements are **information-theoretic**: worst-case list-size bounds `Λ_max`, MCA error
`ε_mca`, proximity radius `δ`, all against an *unbounded* prover (`eprint680_quantifier_and_box.md`;
`pq_security_lens.md` §1.1). A counting bound is a statement about *how many objects exist*, not
about *how hard they are to find*. **No computation — quantum or classical — can falsify a true
count.** So "attack the core" cannot mean "compute the bound away." It can only mean one of four
honest attack surfaces. Steelmanning each:

### (a) The PROVER-side search problem — decoding within radius δ

*Steelman:* even if the count `Λ_max` is fixed, a **quantum prover** might *find* a far word
faster and exploit it. The relevant quantum art is **quantum information-set decoding (ISD)**:

- **Bernstein (2010), "Grover vs. McEliece":** Grover over Prange's ISD gives a quadratic speedup
  on the decoding exponent — worst-case `2^{0.06035n}` for binary random codes. [VERIFIED source]
- **Kachigar–Tillich (PQCrypto'17, ePrint 2017/213):** quantum-walk ISD (subset-sum walks over
  MMT/BJMM) improves this to `2^{0.05869n}`, beating plain Grover-Prange. [VERIFIED source]
- Classical baseline for the same generic problem: Prange `2^{0.0576n}` … BJMM `2^{0.0494n}` …
  May–Ozerov `2^{0.0473n}`. [VERIFIED source] So quantum ISD ≈ **halves the classical exponent**
  (Grover-type), with walks a small further gain.

**Why this does not touch us. [COMPUTED]**
1. **Wrong code family.** Quantum ISD attacks *generic random linear codes* — the McEliece / LPN
   hardness assumption. Reed–Solomon list decoding is **not** that problem: it is algorithmically
   *easy* (Berlekamp–Welch to unique-decoding; **Guruswami–Sudan poly-time up to the Johnson
   radius** `1−√ρ`, no quantum speedup known or needed). There is no exponential prover search on
   `μ_n` to accelerate — the condensate is the **classified `μ_{d₀}`-coset unions, enumerable in
   poly(n)**, and the gas is *measured dead above capacity* (`pq_security_lens.md` §3c;
   `gas_death_capacity_law.md`).
2. **Wrong object.** Even granting an *instant* decoder, soundness rests on the **count** (few far
   words) times **random queries** `(1−δ)^t`, both of which are unbounded-prover statements the
   IOP already accounts for. Finding a far word faster does not create more far words. **Verdict:
   immune (the speedup is real but misdirected).**

*Guardrail (kept from `pq_security_lens.md` §3c):* this is an argument about *known attack
classes* (Grover on search, quantum-walk on collision/subset-sum), not a proof of no bespoke
quantum advantage. It says the code-layer target is structured and enumerated, so the generic
speedups have no unstructured foothold. Row (c) closes the specific Shor/HSP bespoke class below.

### (b) The soundness-error EXPLOITATION side — a quantum cheating prover

*Steelman:* the danger is not the count but the **compiled argument**: a quantum prover with
rewinding/superposition might cheat the interactive protocol even if each round's IOP error is
fixed. This is the CMSZ / quantum-rewinding line, and it is **covered — proven safe:**

- **Chiesa–Ma–Spooner–Zhandry, "Post-Quantum Succinct Arguments: Breaking the Quantum Rewinding
  Barrier" (arXiv 2103.08140 = ePrint 2021/334, FOCS'21):** **Kilian's four-message succinct
  argument is post-quantum secure in the *standard model*, instantiated with *any* PCP and *any*
  collapsing hash function** (collapsing from LWE). New quantum rewinding extracts arbitrarily many
  accepting transcripts (prior work: constant). Scope: the *interactive* Kilian protocol (one-
  message-IOP / PCP special case). [VERIFIED source]
- **Chiesa, Fenzi, et al., "Quantum Rewinding for IOP-Based Succinct Arguments" (ePrint 2025/947 =
  arXiv 2411.05360, 2025):** extends to the **interactive BCS transformation (multi-round IOP +
  vector commitment)** — i.e. the **FRI/STARK construction shape**. Standard-model PQ soundness
  when the VC is **collapse-(position-)binding**; new rewinding works for *any number of rounds*.
  [VERIFIED source] — **newer than the corpus's citations** (CMS 2019/834 QROM, DFMS FS-QROM);
  it upgrades interactive-BCS PQ security from QROM to the **standard model**.
- Non-interactive (Fiat–Shamir) STARKs are covered by the QROM line already in the corpus:
  **DFMS** multi-round FS-QROM `O(q²)` loss (Grover-optimal); **Block–Garreta** `ε_FS ≤ B·ε_RBR +
  3(B²+1)/2^κ`, the `log₂B` grinding barrier (`fiat_shamir_quench.md`). [VERIFIED corpus]

**Reading.** The interactive certainty machine is PQ-sound *given a collapsing VC*. Collapsing is
**strictly stronger than collision-resistant** but is implied by collision-resistance in the ROM;
for **parameter sizing** the binding-relevant hash property is still collision resistance, so the
digest question of row (F) is the operative one. **Verdict: priced, proven safe — the loss lands
on the hash (collapsing/collision) and the FS `q²`/grinding terms, all shell.**

### (c) HIDDEN-period structure — is there anything for Shor / HSP to eat?

*Steelman hardest.* Shor breaks things by extracting a **secret** period / discrete log / hidden
subgroup. For Shor to "find something" the machine must contain a function whose period is
**secret AND valuable**. Enumerate every group-flavored object and check secrecy:

| candidate object | is it periodic / group-structured? | is the period SECRET & valuable? | Shor purchase |
|---|---|---|---|
| the smooth domain **μ_n** (cyclic order n) | yes, cyclic of order n | **no** — n is *public* (the whole point: the crystal's cyclic structure is displayed) | **none** |
| the **syndrome map E_w** `M ↦ (S_1,…,S_w)` power sums | its fibres are cosets of the BCH code C_w | **no** — the "hidden subgroup" is the code C_w, which is *public*; and E_w is a symmetric-function evaluation, not a homomorphism with a secret kernel | **none** |
| the **exceptional primes** (defect family) | characterized by the resultant `Res(Φ_n, f_D)` | **no** — a *public arithmetic* discriminator; computing which primes are exceptional is number theory, not period-extraction | **none** |
| the **condensate index** (Diamantane's `M ↦ E_w(M)+index`) | a deterministic public encoding | **no** — public, invertible, no hidden period | **none** |
| the **grinding salt / nonce** | a proof-of-work preimage | **no period at all** — it is an *unstructured* preimage search → **Grover**, quadratic, not Shor | Grover only (row E/G) |

**Result [COMPUTED].** *Every* period in the machine is public; the one genuinely cyclic object
(μ_n) has its order printed on the box. There is **no hidden-subgroup instance**: the syndrome
map's only kernel is the public code, and a HSP algorithm on a *known* subgroup returns known
information. This **closes, in the negative for the Shor/HSP class specifically,** the corpus's
own flagged followup (`pq_security_lens.md` §3c, §7: "is there a quantum period-finding attack on
the E_w syndrome map?"). Answer: not of Shor/HSP type — the map is not a group homomorphism whose
kernel is secret; its kernel (C_w) is public. (Per analogy discipline this is a statement about the
**HSP/period-finding class**, not a proof against an arbitrary bespoke quantum algorithm — that
residual remains [OPEN] by type, as any such non-existence claim must.) **Verdict: immune — Shor
has no input.** This is the precise content of "you cannot steal what is displayed."

### (d) Quantum attacks on the hash shell BEYOND Grover — collision

*Steelman.* Grover (preimage, `2^{n/2}`) is the well-known shell discount, and 2λ digests handle
it optimally. But **Merkle binding needs collision resistance**, and quantum collision search
(**BHT, `2^{n/3}`**) is *better than Grover*. Does the casing's collision budget account for BHT,
and does 2λ suffice or is 3λ needed? **This is the one row that can move a parameter — worked in
full in §3.**

---

## 2. Which shell property each attack targets (precise)

| shell attack | hash property targeted | quantum complexity | classical | digest for λ bits | reading |
|---|---|---|---|---|---|
| **Grover preimage** | one-wayness / preimage resistance | `2^{n/2}` (BBBV-optimal) | `2^n` | **n = 2λ** | exact, settled |
| **FS challenge re-roll / grinding** | RO unpredictability (PoW) | Grover `ζ → ζ/2` | `2^ζ` | double grinding `2ζ` | exact, settled |
| **BHT collision** | **binding** (collapse / collision) | **`2^{n/3}` queries, `2^{n/3}` qRAM** | `2^{n/2}` (birthday) | query: **3λ**; cost: **2λ** | **contested — §3** |

The FS challenge-sampling error and the DEEP/fold challenges are governed by the extension field
`|F| ≥ 2^{2λ}` plus the DFMS `q²` loss — absorbed by the `2λ` FS field, not a fresh row.

---

## 3. THE COLLISION / DOUBLE-κ QUESTION — worked carefully [COMPUTED, both readings]

Merkle vector-commitment binding is a **collision** property (a two-way opening = a hash
collision), so the digest must be sized against **quantum collision search**, which is *strictly
faster than Grover preimage*. Take target `λ = 128`.

**Reading A — worst-case query complexity (unbounded qRAM).**
- **BHT (Brassard–Høyer–Tapp, 1997):** `O(2^{n/3})` quantum queries find a collision in an n-bit
  hash. [VERIFIED source]
- **Zhandry lower bound:** collision needs `Ω(2^{n/3})` queries; `Pr[collision after q queries]
  ≤ q³/2^n` — so BHT is **query-optimal**. [VERIFIED source]
- Therefore, to keep `2^λ` collision work, set `2^{n/3} = 2^λ ⟹ **n = 3λ**`. For `λ=128`,
  **n = 384** (SHA-384). At `n = 256` (SHA-256), collision work drops to `2^{256/3} ≈ 2^{85.3}`.
  [COMPUTED]

**Reading B — realistic cost / bounded quantum memory (the operative model).**
- **BHT needs `≈ 2^{n/3}` qRAM**: for SHA-256 that is `≈ 2^{85}` qubits of quantum-accessible
  storage — "astronomically large / utterly unrealistic." [VERIFIED source]
- **Bernstein's cost analysis:** a *classical* parallel-rho collision search runs in time `≈2^{n/4}`
  on `2^{n/4}` parallel units (AT-cost `2^{n/2}`), and **"all known quantum algorithms to find
  collisions are less cost-effective than classical cryptanalytic hardware"** once time–space is
  charged. [VERIFIED source] Gate-count estimates put quantum SHA-256 collision at `≈2^{146}`
  gates — **no improvement over classical.** [VERIFIED source]
- **NIST / CNSA posture:** NIST treats **256-bit digests as Category-2 (≈128-bit) collision-secure
  post-quantum** — i.e. `n = 2λ` — precisely because BHT's qRAM makes the cube-root speedup
  non-cost-effective. CNSA 2.0 mandates SHA-384 for classified long-term use as an **ultra-
  conservative margin**, not because 256 is believed broken. [VERIFIED source]

**Synthesis — does "double κ" survive?** [COMPUTED]

| property | Grover/BHT bound | digest (query model) | digest (cost model, operative) | multiplier vs classical digest |
|---|---|---|---|---|
| **preimage** (Grover) | `2^{n/2}` | 2λ | **2λ** | 1.0× (and Grover-optimal — no escape) |
| **collision** (BHT) | `2^{n/3}` | 3λ | **2λ** | query: 1.5× (3λ/2λ); **cost: 1.0×** |

- **The double-κ rule is EXACTLY right for preimage** (Grover is provably optimal, `2λ`,
  unavoidable). This half of the immunity claim's pricing is airtight.
- **For collision, `2λ` (double-κ) is the operative recommendation and it holds** under the cost
  model that NIST and Bernstein actually use. The **`3λ` reading is a defensible worst-case
  query-model *upper bound*, realized only with `2^{n/3}` qRAM — treat it as an ultra-conservative
  margin, NOT a deployment requirement.**
- **Both readings stated honestly:** *if* an adversary is granted unbounded qRAM, `256` bits buys
  only `~85`-bit collision security and you need `384`; *in any realistic cost model*, `256` bits
  keeps `~128`-bit collision security and `2λ` suffices. Deployed practice (NIST, Ethereum STARKs,
  CNSA-2 outside classified) sits on Reading B.

**Consequence for the corpus.** `pq_security_lens.md` §3b prices the covered-strip proof-size value
as "unchanged (Grover-only) to 1.5× larger (BHT/3λ, conservative)." The **`1.5×` figure is the
Reading-A query-model bound**, and presenting it as the "conservative" deployment column
**overstates the quantum collision cost**: under the operative Reading B the digest stays `2λ` and
**the proved-strip proof-size value is *unchanged* post-quantum, full stop** — the immunity claim's
favorable side is *stronger* than the corpus states, not weaker.

---

## 4. FLAGGED AMENDMENT PROPOSAL for `pq_security_lens.md` (not edited — proposed here)

**Amendment (proposed): reclassify the collision/BHT digest row.**

1. **§3a table & §5 takeaway 1** currently read "digest `→ 2λ` (Grover) / `3λ` (BHT)" as if `3λ`
   were the conservative deployment number. *Proposed:* annotate that `3λ` is the **query-model
   bound (unbounded qRAM)**; the **operative digest is `2λ`** because (i) BHT needs `2^{n/3}` qRAM
   (`2^85` qubits at n=256, unrealistic), (ii) Bernstein: no quantum collision search beats
   classical cost, (iii) NIST treats 256-bit as Category-2 PQ-collision-secure. `3λ` = ultra-
   conservative long-term margin (CNSA-2 SHA-384), not a requirement.
2. **§3b covered-strip table:** relabel the "PQ(BHT, conservative) 1.5×" column as an **upper
   bound under an unrealistic (unbounded-qRAM) model**; the **operative PQ proof-size value equals
   the classical value** (2λ digests both), so the proved-strip advantage is *unchanged* post-
   quantum, not 1.0–1.5×. Keep the 1.5× row only as a stated worst-case margin.
3. **§3c / §7 followup** ("quantum period-finding on the E_w syndrome map?"): *proposed resolution*
   — **closed in the negative for the Shor/HSP class** (this audit §1c): the syndrome map's only
   kernel is the *public* code C_w and μ_n's order is public, so there is **no hidden-subgroup
   instance**. Downgrade from open flag to "closed for the HSP/period class; arbitrary bespoke
   quantum algorithms remain out of scope by type."
4. **Add row (C) citation:** interactive-BCS PQ soundness is now **standard-model** (Chiesa et al.
   ePrint 2025/947), not only QROM (CMS 2019/834) — strengthens the shell's proven-safe status for
   collapse-binding VCs.

Net posture change: **the immunity claim is confirmed and, on the collision axis, the corpus is
currently *more* conservative than the operative cost model warrants.** No weakening anywhere.

---

## 5. THE SHARPEST ATTACK FOUND (and why immunity still holds)

> **Effective deployed soundness = `min( core [immune], shell [hash-capped] )`.** Shor finds
> nothing in the core (§1a–d). The one place a quantum adversary "finds something" is a **BHT
> collision on an under-provisioned Merkle digest**: a two-way commitment opening breaks binding
> and lets a cheating prover pass **regardless of Λ_max**. This is the correct steelman of "attack
> the core" — you do not break the count, you **bypass** it through the casing that carries it.

Why it does not break the *claim*: the claim is precisely that the core is immune *by type* and
the price lands on the *shell* — which this attack confirms. The attack is **priced, not a breach**
(row F): size the digest to `2λ` (operative) / `3λ` (ultra-conservative), and the collision work
returns to `2^λ`. The immunity claim is about *where the price lands*, and the sharpest attack lands
it exactly where the claim says: the hash shell, the cheap extension-governed lever.

**Does "Shor finds nothing" survive verbatim?** **Yes.** No object in the machine presents Shor a
secret period (§1c). "Shor finds nothing" is *literally* true; the honest sharpening is that
**Grover and BHT find shell-sized things, and those are priced** — which the original claim already
says ("Grover-discounted exactly").

---

## 6. Source ledger (this session)

| claim | tag |
|---|---|
| Bernstein Grover-Prange quantum ISD `2^{0.06035n}`; Kachigar–Tillich walk `2^{0.05869n}` (binary random codes) | [VERIFIED source: ePrint 2017/213] |
| classical ISD: Prange `.0576` / BJMM `.0494` / May–Ozerov `.0473` | [VERIFIED source] |
| RS list decoding = poly-time (GS up to Johnson); no relevant quantum speedup; list *size* is a count | [VERIFIED corpus + COMPUTED] |
| CMSZ 2021/334 (FOCS'21): Kilian 4-msg PQ-secure, standard model, any PCP + any collapsing hash (LWE) | [VERIFIED source: arXiv 2103.08140] |
| Chiesa et al. 2025/947: interactive BCS (IOP+VC) PQ-secure, standard model, collapse-position-binding VC, any #rounds | [VERIFIED source: arXiv 2411.05360] |
| DFMS FS-QROM `q²` (Grover-optimal); Block–Garreta `B·ε_RBR + 3(B²+1)/2^κ` grinding barrier | [VERIFIED corpus] |
| BHT collision `2^{n/3}` queries; Zhandry `Ω(2^{n/3})` lower bound, `q³/2^n` | [VERIFIED source] |
| BHT needs `2^{n/3}` qRAM (`2^85` qubits @ n=256); Bernstein: quantum collision less cost-effective than classical; SHA-256 collision `≈2^{146}` gates quantum | [VERIFIED source] |
| NIST 256-bit = Category-2 PQ-collision-secure (2λ); CNSA-2 SHA-384 = conservative margin | [VERIFIED source] |
| preimage 2λ exact/Grover-optimal; collision 2λ operative (cost) / 3λ query-model (1.5× the 2λ digest) | [COMPUTED] |
| no hidden-subgroup instance: μ_n order public, E_w kernel = public code C_w, exceptional primes = public discriminator, grinding = Grover not Shor | [COMPUTED] |
| effective deployed soundness = min(core immune, shell hash-capped); sharpest attack = BHT on under-sized Merkle digest | [DERIV] |
