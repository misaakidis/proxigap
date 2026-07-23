# The post-quantum security lens: the layer split, what is proven, and why the PQ cost lands on the cheap lever

*2026-07-22, deployment-facing analyst. Tag: **ledger**. Companion to
`deployed_field_design_and_ledger.md` (the base-vs-extension lever; the ethSTARK λ split),
`field_property_desiderata.md` (the hash/S-box axis), `it_lens_for_fri_starks.md` (the
source/channel reading), `security_bits_ledger.md`, `stark_playbook.md` (challenge-grinding
resistance, item 10). Table: `experiments/pq_ledger_column.py` (new). Sources this session:
ethSTARK (eprint 2021/582) read in full via pdftotext [VERIFIED at source]; Chiesa–Manohar–
Spooner QROM (2019/834) and Don–Fehr–Majenz–Schaffner multi-round FS-QROM via ePrint
abstract + search (PDFs Cloudflare-blocked — abstract-level, tagged accordingly); BHT/Grover
are textbook [RECALLED]. Corpus discipline: 22+ corrections; every claim tagged; their claims
vs my verification kept distinct. No existing file modified; no commit.*

---

## 0. Thesis

> **A STARK's soundness splits into a quantum-immune arithmetic core and a quantum-exposed
> compilation shell, and the split is exactly the campaign's base-vs-extension lever.** The
> IOP core — proximity, `Λ_max`, correlated agreement, the proved-past-Johnson strip — is a
> statement against *unbounded* provers and takes **no quantum discount by type**. The shell —
> Merkle + Fiat–Shamir + grinding — is the entire quantum surface, and its cost lands on the
> extension/hash/grinding lever, which is the *cheap* one. **The proved-strip query savings are
> preserved exactly post-quantum; the PQ migration cost of a STARK is: double the grinding,
> size the digest for Grover, widen the FS challenge field — all shell, never core.**

---

## 1. LAYER SPLIT

### 1.1 (a) The IOP core is quantum-immune BY TYPE — no discount

The campaign's objects are all **information-theoretic soundness statements against an
unbounded prover**:

- worst-case list size `Λ_max` (a fixed combinatorial count),
- correlated / mutual correlated agreement error `ε_ca, ε_mca` (fractions of a challenge line),
- the proximity radius `δ`, the query-soundness `(1−δ)^t`,
- the norm-per-rung [THM] and the proved strip `Λ_max = Λ₀`.

None of these references a computational assumption. A quantum prover has no more power than an
unbounded classical one against them — there is nothing to speed up, because the prover is
*already* assumed all-powerful. **[DERIV, type-level]** The IOP soundness *value* is unchanged
post-quantum. This is the precise content of the "STARKs are post-quantum" folklore, and it is
correct **for this layer only** (§3d qualifies it).

### 1.2 (b) The compilation shell is the actual quantum surface

To make the IOP non-interactive and succinct, the BCS/Micali transform adds two hash-based
gadgets, and these are where quantum adversaries act:

- **Merkle vector commitment** — a quantum adversary attacks it by generic **collision**
  (Brassard–Høyer–Tapp, `≈2^{n/3}` for an `n`-bit digest, with a large-qRAM caveat that makes
  it impractical for realistic hardware) or **preimage** (Grover, `2^{n/2}`) [RECALLED,
  textbook].
- **Fiat–Shamir** — deriving the verifier's challenges (fold `β`, DEEP point, FRI query
  indices) from the random oracle. A quantum adversary can Grover-search RO inputs to bias the
  derived challenges; **grinding** (proof-of-work on the FS output) is the deployed defense, and
  it takes a **quadratic (Grover) speedup**: `ζ` bits of grinding give `ζ/2` quantum bits.

So the quantum surface = `{Merkle digest size, FS/grinding budget, challenge-field size}` — the
**shell**, all of it hash- or extension-governed.

---

## 2. FORMAL STATUS (verified where reachable)

| result | statement | tag |
|---|---|---|
| **Chiesa–Manohar–Spooner, "Succinct Arguments in the QROM", ePrint 2019/834 (TCC'19)** | Micali's RO SNARG (the PCP/one-message BCS special case) is **unconditionally secure in the QROM**; the BCS transform is analyzed; interactive-BCS is post-quantum secure when the vector commitment is **collapsing / collapse-binding** | [VERIFIED at source: abstract + summary; full PDF Cloudflare-blocked] |
| **Don–Fehr–Majenz–Schaffner (measure-and-reprogram 2.0)** | multi-round **Fiat–Shamir in the QROM** incurs an `O(q²)` security loss for `q` RO queries, and a Grover-search attack shows the **quadratic loss is optimal** up to constants | [VERIFIED at source: abstract + search] |
| **Zhandry compressed oracles** | the standard technique behind the above QROM proofs (recording quantum RO queries) | [RECALLED — not fetched] |
| **ethSTARK grinding accounting (2021/582)** | grinding `ζ` applied only before FRI-query selection; total acceptance `ε₀ + (1−ε₀)·2^{−ζ}·ε₁` (Eq. 18); `λ ≥ min{−log₂ε₀, ζ − log₂ε₁} − 1`; conjectured form `λ ≥ min{ζ + R·s, log₂|K|} − 1` | **[VERIFIED at source: full pdftotext read]** |

**What is PROVEN vs what is ASSUMED, pinned:**

- **Proven (QROM):** the *compilation* (Micali/BCS with a collapsing commitment; multi-round FS
  with the `q²` loss) is post-quantum secure *given* a sound IOP. CMS/DFMS supply exactly this —
  the shell has a QROM proof, with a quadratic loss that hash-sizing and grinding absorb.
- **Assumed by deployed systems:** (i) that their specific hash (Poseidon2/Blake2s/Keccak) is a
  good quantum RO / collapsing — an *idealized-model* assumption, not a reduction to a hard
  problem; (ii) that the **IOP soundness itself holds at their chosen radius** — and if that
  radius rests on a *refuted capacity conjecture*, the QROM proof compiles a **false**
  IOP-soundness statement (§3d). The QROM result is conditional on IOP soundness; it does not
  manufacture it.
- ethSTARK's PQ discount is **not spelled out in 2021/582** (its numbers are the classical/
  conjectured mode); the grinding line (Eq. 18) is the hook where the Grover halving enters.

---

## 3. CAMPAIGN-SPECIFIC SHARPENINGS

### 3.a The PQ discount splits along the base-vs-extension lever [DERIV — the core finding]

The security-bit terms partition by which field governs them (`deployed_field_design_and_ledger.md`
§1), and the quantum discount respects that partition exactly:

| term | governed by | search target? | quantum discount |
|---|---|---|---|
| grinding `ζ` (FS PoW) | hash / FS | **yes** (find a PoW nonce) | **Grover: `ζ → ζ/2`** |
| Merkle digest / commit `n/|𝔽_e|`, `log₂|K|` | **extension `p^f`** / hash | yes (collision/preimage) | **Grover: digest `→ 2λ`** |
| challenge sampling error (fold `β`, DEEP) | **extension `p^f`** | yes (bias FS challenge) | absorbed by `2λ` FS field + `q²` FS loss |
| **`Λ_max` / the proved strip / query soundness `(1−δ)^t`** | **base `p`** (arithmetic) | **NO** — a fixed combinatorial constant, not a value the adversary *searches* for | **NONE** |

> **The arithmetic terms take no discount because they are not search targets.** `Λ_max` is a
> *count* (how many bad codewords exist), a fixed number the adversary neither searches for nor
> can shrink with a quantum algorithm; the query soundness `(1−δ)^t` is the IOP-layer error
> against an unbounded prover. Grover/Ambainis speed up *searches*, and there is no search here.
> The discount falls entirely on the shell terms, which are exactly the **extension/hash-governed
> (cheap) lever**.

**Consequence:** the PQ migration cost of a STARK lands almost entirely on the cheap lever —
double the grinding, size the digest for Grover, widen the FS challenge field to `≥ 2^{2λ}`. The
arithmetic core (the base prime, `Λ_max`, the proved strip) needs **no change**. This is the
sharpest campaign-specific PQ statement, and it is the base-vs-extension lever read in the
quantum column.

### 3.b Proved radius gains are preserved — and worth *more* proof-size — post-quantum [MEASURED = computed, `pq_ledger_column.py`]

Recompute the Goldilocks covered-strip ledger (`deployed_..._ledger.md` §4.1) with a PQ column.
Per the charge's own accounting rule (**IOP query-soundness terms unchanged**, grinding halved/
restored, digests resized): the **query-count savings are identical classical and quantum**
(they are IOP-layer, base-governed, §3a), and their *value in proof size* grows because each
saved FRI query saves a Merkle authentication path whose digests are quantum-sized.

`ρ=½, λ=100`, Goldilocks; `q̄` = queries saved by deploying at the proved radius `δ*` vs Johnson;
proof-bytes/query = `(path depth = log₂n) × (digest bits)/8`:

| n | δ* | t_Johnson | t* | **queries saved** (cl = PQ) | proof-bytes saved: classical & PQ(Grover) | PQ(BHT, conservative) | grinding |
|---|---|---|---|---|---|---|---|
| 2^12 | 0.398 | 200 | 145 | **55** | 16.6 KB | 24.9 KB | 20 → 40 |
| 2^16 | 0.367 | 200 | 155 | **45** | 17.8 KB | 26.8 KB | 20 → 40 |
| **2^20** | 0.336 | 200 | 174 | **26** | **13.2 KB** | 19.7 KB | 20 → 40 |
| 2^24 | 0.305 | 200 | 196 | **4** | 2.6 KB | 3.9 KB | 20 → 40 |

Readings:

- **The covered-strip advantage is fully preserved post-quantum** — same `26` queries saved at
  `n=2^20` (the arithmetic core is quantum-immune, §3a). Unlike the *conjectured-capacity*
  advantage (which is refuted quantumly and classically, §3d), the proved-strip advantage
  survives the quantum column intact.
- **Its proof-size value is unchanged under the practical (Grover-only) hash model** (both
  classical Merkle and PQ preimage use `2λ` digests) and **grows ~1.5× under the conservative
  (BHT collision, `3λ`) model.** Either way it does not shrink — the saved queries are worth at
  least as much post-quantum.
- **The only PQ cost is on the shell:** grinding doubles (`ζ → 2ζ`), digest `2λ → 2λ`(Grover) or
  `3λ`(BHT). The query count `t` and radius `δ*` are untouched.

**Honest subtlety (which the charge flagged).** In the FS-compiled non-interactive setting the
FRI query indices are RO-derived, so a quantum prover *could* Grover-search FS nonces to re-roll
queries toward its good set — which, absent grinding, would halve the effective query-soundness
bits `t·log₂(1/(1−δ))`. **Grinding is exactly the deployed defense against this re-rolling**
(ethSTARK applies `ζ` precisely at query selection, Eq. 18), and grinding takes the Grover hit
(`ζ/2`). So the accounting above — query counts fixed, grinding doubled — is the *deployed*
reading (grinding absorbs the re-rolling); the *conservative* reading (no grinding) doubles the
query counts and, correspondingly, **doubles the covered-strip query savings** (`2·q̄`). Either
reading preserves or amplifies the proved-strip advantage; neither erodes it. I present the
grinding-absorbed reading as primary because it is what a deployed system actually does.

### 3.c Quantum search does not help at the code layer [MEASURED + guard-railed]

The attackable structure on a smooth `μ_n` domain is **explicit and search-free**: the
condensate is the classified `μ_{d₀}`-coset unions (`Λ₀`), enumerable in `poly(n)`; the KKH
near-capacity failure is a *construction*, not a search (`FRI_TRANSFER.md`); and the arithmetic
"gas" is **measured dead above the saturation/capacity boundary** (`gas_death_capacity_law.md`;
`THE_RESIDUE.md` §6). There is no large unstructured search space over which a bad codeword hides
— the bad list is either the explicit condensate or empty. **So there is nothing for Grover
(unstructured search) or Ambainis (element distinctness / collision-finding) to accelerate at the
code layer** beyond what an unbounded classical adversary already has (which the IOP soundness
already accounts for).

> **Guard-rail (analogy discipline, applied strictly).** This is an argument about **known
> attack classes** (Grover on search, Ambainis on collision), not a proof of no quantum advantage.
> It says: the code-layer attack surface is *structured and enumerated*, so the two generic
> quantum speedups have no unstructured target here.
>
> **§3c followup CLOSED 2026-07-24 (`quantum_Ew_attack_probe.md`).** The concrete
> Shor/HSP/period-finding / hidden-shift angle on `E_w` is [KILLED]: the map is a public
> linear syndrome whose kernel and cyclic equivariance are public — Fourier sampling returns
> only the known row space; there is no secret period. Quantum BM/Prony recovers public words
> only and cannot change a counting bound. Residual caveat: no general no-quantum-algorithm
> theorem (DQI/RS soft-decoder literature is real but not reduced to an `E_w` forgery).

### 3.d The conjecture-drift inheritance is a quantum liability too [DERIV]

"STARKs are post-quantum" is true **only for the arithmetic-core layer, and only if that layer's
soundness actually holds.** A system that priced its proximity radius on a **refuted capacity
conjecture** (BCIKS 8.4 / DEEP-FRI 2.3 / WHIR 4.12 / ethSTARK `ρ^t` — all refuted 2025–26; the
`ρ^t` mode is [VERIFIED at source, 2021/582]) has a **false IOP-soundness statement**, and the
CMS/DFMS QROM proof faithfully compiles that false statement into a non-interactive argument.
The compilation is quantum-secure; the thing compiled is unsound — **classically and quantumly
alike.** So:

> A refuted-conjecture STARK is **equally broken quantum and classical**; the quantum-immunity
> folklore does not rescue it. The **proved strips** (`Λ_max = Λ₀` in the covered window) are the
> *unconditional-at-the-IOP-layer* portion — the only part of a past-Johnson deployment whose
> quantum-immunity claim is not hostage to a refuted conjecture. This is a second reason (beyond
> §3b's query savings) that the proved strip is the PQ-honest place to deploy.

---

## 4. REPO STATUS AND THE MINIMAL FORMAL DELIVERABLE

**Current status [VERIFIED, README]:** "No formal quantum model in the repo; the Grover-grinding
security analysis is prose only. Formalizing a QROM grinding bound is out-of-scope but noted."
`stark_playbook.md` item 10 already treats challenge-grinding resistance as a soundness parameter
(salting, wide challenge fields) — the classical half of the shell story.

**A minimal formal PQ deliverable** (two pieces, both small and self-contained):

1. **A QROM grinding-bound axiom** in the Lean development: an axiomatized statement `grinding_ζ`
   gives `ζ/2` quantum bits (the DFMS/CMS quadratic loss, taken as a black-box axiom with its
   citation), feeding the non-interactive soundness ledger. This makes explicit which terms are
   shell (discounted) vs core (not), matching §3a's partition — and forces the base-vs-extension
   attribution to be machine-checked rather than prose.
2. **A PQ column in the linter** (`linter/stark_lint.py`): alongside the classical GREEN/AMBER/
   RED, print the PQ accounting — grinding `ζ → 2ζ`, digest `→ 2λ` (Grover) / `3λ` (BHT), FS
   field `≥ 2^{2λ}` — and confirm the arithmetic verdict (the `Λ_max`/proved-strip certificate)
   is **unchanged** in the quantum column. `experiments/pq_ledger_column.py` computes every input;
   wiring it into the linter is the deliverable.

Both are shell-level bookkeeping over the campaign's existing core theorems — no new mathematics,
and they make the layer split (§1) an auditable output rather than a narrative.

---

## 5. THE THREE SHARPEST PQ TAKEAWAYS

1. **The PQ discount lands entirely on the cheap lever.** IOP-core terms (`Λ_max`, the proved
   strip, query soundness) are quantum-immune by type — no discount; the discount falls on
   grinding (`ζ→ζ/2`), digests (`→2λ`), and the FS challenge field — all extension/hash-governed.
   **PQ migration = double grinding, size digest for Grover, widen the challenge field; touch
   nothing arithmetic.**

2. **The proved strip is worth at least as much post-quantum, and it is the PQ-honest region.**
   The 26-query / n=2^20 covered-strip saving is preserved exactly (base-governed), and its
   proof-size value is unchanged (Grover-only) to 1.5× larger (BHT). The conjectured-capacity
   alternative is broken quantumly and classically — the proved strip is the only past-Johnson
   deployment whose PQ claim is not hostage to a refuted conjecture.

3. **There is no quantum target at the code layer — but say only that.** The bad list is the
   explicit, enumerable condensate; the gas is measured dead above capacity; Grover/Ambainis have
   no unstructured search to accelerate. This is an argument about **known attack classes**, not a
   proof of no quantum advantage. The concrete Shor/HSP angle on `E_w` is now
   [KILLED] (`quantum_Ew_attack_probe.md`); residual: no general no-quantum-algorithm theorem.

## 6. Ledger of claims

| claim | tag |
|---|---|
| IOP core = unbounded-prover soundness = quantum-immune by type; shell = Merkle+FS = quantum surface | [DERIV, type-level] |
| CMS 2019/834: Micali/BCS unconditionally secure in QROM (collapsing commitment) | [VERIFIED at source: abstract/summary] |
| DFMS: multi-round FS-QROM `O(q²)` loss, Grover-optimal | [VERIFIED at source: abstract] |
| ethSTARK grinding Eq. 18, `λ ≥ min{−log₂ε₀, ζ−log₂ε₁}−1`; `ρ^t` = capacity mode | [VERIFIED at source: full read] |
| BHT collision `2^{n/3}` (qRAM-caveated); Grover preimage `2^{n/2}`; grinding `ζ→ζ/2` | [RECALLED, textbook] |
| PQ discount splits along base-vs-extension lever; arithmetic core takes NO discount | [DERIV — core finding] |
| covered-strip query savings preserved exactly PQ; proof-size value 1.0–1.5× | [MEASURED = computed, `pq_ledger_column.py`] |
| grinding-absorbed vs conservative (query-doubling) readings; both preserve/amplify the advantage | [DERIV, both computed] |
| code layer: no unstructured quantum search target; gas dead above capacity | [MEASURED (gas death) + DERIV; guard-railed to known attack classes] |
| refuted-conjecture STARKs equally broken quantum & classical; proved strip = PQ-honest portion | [DERIV] |
| repo has no formal quantum model; minimal deliverable = QROM grinding axiom + linter PQ column | [VERIFIED: README] + [DERIV] |

## 7. Caveats and followups

- **QROM proofs are idealized-model, not reductions.** CMS/DFMS assume the hash is a quantum RO /
  collapsing; a break of the concrete hash (Poseidon2 etc.) as a quantum RO is outside the model.
- **The FS query-re-rolling subtlety** (§3b) means the "query counts unchanged" column depends on
  grinding doing its job; the conservative reading doubles both query counts and savings. Both
  are computed; neither erodes the proved-strip advantage.
- **§3c Shor/HSP on `E_w`:** CLOSED — [KILLED] for the stated map
  (`quantum_Ew_attack_probe.md`). Residual OPEN only as “no general no-algorithm theorem”
  (DQI not reduced to forgery).
- **Not touched (other agents):** SOS/SDP, PTE height bounds, gcd/subspace triage.
