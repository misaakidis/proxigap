# Storyline: the three strata — general class vs code-crystal specimen

*2026-07-25, rev 2. Answers the user's storyline question: how to introduce a general
definition of information crystals while keeping focus on code crystals and periodicity.
**Rev 2 corrects a load-bearing overclaim in rev 1** (see §0.1) after four audits of the
corpus (ledger / novelty / IT-lens / periodicity). Companions:
`NARRATIVE_part_I_information_crystals.md`, `NARRATIVE_information_crystal_periodicities.md`,
`NARRATIVE_information_crystal_species.md`, `RESEARCH_hm_formalization_gaps.md` §2,
`general_crystal_theorems_G1-G4.md`, `FLAGSHIP_PROOF_LEDGER.md`, `pq_crystals_connections.md`.
Guards honoured: `CORRECTION_only_math_certifies.md`, `point_group_placement.md`,
`ENTROPY_ROUND2_CORRECTIONS.md`, `landauer_adjudication.md`, `RESEARCH_METHODOLOGY.md`
(PUN GUARD). No new theorems; structure only.*

---

## 0. The rule

The risk is not generality; it is **unpaid** generality. A class definition is tolerated
exactly as far as something in the paper quantifies over the class.

### The hard rule

> "Information crystal" appears in **definitions, section titles, and prose**.
> It **never** appears in a theorem's hypotheses. Theorems say *RS code on `μ_n ⊂ F_p^×`*.

### 0.1 CORRECTION to rev 1 — the two-stratum spine was false

Rev 1 proposed: *"information properties split into a discrete type fixed by the symmetry's
arithmetic and periodic in the host, and a continuous scale."* **The soundness half of that
is not proved and the corpus contradicts it three ways:**

- `periodic_table_information_crystals.md:111-114` — the `(ε,t)` classifier is
  "chemistry-determining … but **scale-blind**" (class `(1,3)` spans `p = 5` to `69997`).
- `periodic_table_information_crystals.md:90` — "'large `t` = exceptional' is **false as an
  iff** — exceptionality is a further **resultant** condition."
- `exceptional_primes_residual_entropy.md:80-81` — "No cheap congruence/order invariant
  separates them … the **resultant is the sole known discriminator**."
- `domain_and_prime.md:18` — the capacity term is `nH(μ) − γn·log₂p`: driven by the
  **magnitude** of `p`, not its residue class.

What *is* proved as a function of `p mod 2^k` is **splitting/Galois type only** —
`f = ord_n(p)`, the transform trichotomy — which is classical (Chebotarev = Dirichlet).
A clean type/scale dichotomy would be an overclaim of exactly the kind the corpus has
retracted before.

**The fix is a better story, not a weaker one.** The honest decomposition has *three*
strata, and the third is where the whole problem lives.

---

## 1. The spine (rev 2): three strata of host dependence

> **For a lattice-organized code, dependence on the host prime factors into three strata:
> a *type* that congruence data sees, a *scale* that entropy data sees, and a *residue*
> that neither sees — visible only to the arithmetic of `ℤ[ζ_n]`. The past-Johnson
> soundness problem lives entirely in the residue.**

| Stratum | Visible to | Content | Status |
|---|---|---|---|
| **Type** | congruence `p mod 2^k` | `f = ord_n(p)`; NTT / circle / (ECFFT, caveat §5); fold tower; `(ε,t)` trajectory | `[THM]` classical + elementary LTE packaging |
| **Scale** | `log p` | capacity term `nH(μ) − γn log₂p`; `log p` rigidity per decimation (T1); melting margins | `[THM]` T1 in-box |
| **Residue** | neither — only `ℤ[ζ_n]` arithmetic | `Λ_max` past Johnson; exceptional primes (resultant discriminator); the high-degree fold line | T3/T4 partial; **C1 open** |

### Why this is the right spine

It makes the paper's own impossibility theorem the *first instance* of the thesis, and it
states the same fence three times at three altitudes:

- **Congruence sees type.** `f` is a function of `p mod 2^k` — and by **T3** `[THM]` the
  melting boundary scales `∝ 1/(fγ)`, so type *does* touch soundness, through exactly one
  factor. This is the one honest bridge from periodicity to soundness, and it is proved.
- **Entropy sees scale.** `[THM, INFORMATION_THEORY_LENS.md:40-44]`: *"no inequality using
  only `(H(M), |supp Z|, H(Z))` can exclude concentration … Any upper bound must consume
  the arithmetic of `E_w`."*
- **Neither sees the residue.** The exceptionals have no congruence discriminator and no
  scale discriminator; the sole known one is a window resultant
  `Res(Φ_32, f_D) = ±2^a p²`. C1 is the conjecture that the residue is sparse.

Each theorem in Part I is then locatable in one cell, and **C1 is not "one more open
problem" — it is the name of the third stratum.**

### Mnemonic (tagged, transfers nothing)

`[ANALOGY, organizing only]` The trichotomy reads as structure type / lattice parameter /
defects. Useful for memory; **no fact transfers** — each of our three terms is defined
arithmetically. Explicitly *not* the retracted crystallographic-restriction pun
(`CORRECTION_only_math_certifies.md`, `point_group_placement.md`).

---

## 2. Paying for the generality — two witnesses

### Witness 1 — G1–G4 are class-level
Allowed char-0 forms (G1), the additive/multiplicative defect dichotomy (G2), the symmetry
classification (G3), the norm-map RG flow (G4). Statements about the **class**, distinct
from T1–T5 (one crystal, one radius).

**Referee-critical caveats to carry** (`general_crystal_theorems_G1-G4.md:475-497`):
- **State G2 as G2′**, the rate-independent *forms-count* version. The naive version
  compares BKR (rate → 0) with our constant-rate bound — a rate mismatch a referee will
  find. G2′ is also *not* a Binius security claim and *not* a lower bound on `μ_n`.
- G1's general-`n` windowed classification has **no closed form** (numerics to `n ≤ 30/48`);
  the Lean-checked case is the 2-power/binary one.
- G4 is **organisational** — "no new constant or bound." Say so.
- G3's residual (a fibre-intrinsic symmetry induced by no map of `μ_n`) is closed
  empirically (0/800), not abstractly.

### Witness 2 — ring crystals (CRYSTALS-Kyber), the strong one
`pq_crystals_connections.md` **[VERIFIED source]**: Kyber's incomplete NTT **is** `f = 2`
incomplete splitting (`q = 3329`, `v₂(q−1) = 8 < 9` ⇒ 128 quadratics); Dilithium
(`v₂ = 13`) and Falcon (`v₂ = 12`) are `f = 1`. ELOS (CRYPTO 2015) weak Ring-LWE instances
/ Peikert (SCN 2016) immunity are **their residue stratum**; their worst-case-to-average-case
reduction is a **theorem** where C1 is a **conjecture**.

This is what makes the *type* stratum general rather than parochial: the same index
`(ℤ/2^kℤ)^×` governs a second species, in a different subfield, deployed.

**Honest gap, state it:** their disorder is the LWE sample over a fixed ring; ours is the
prime ensemble. **No theorem ties the two.** Structural alignment, not a bridge.

---

## 3. Which cross-science recurrence to use — and which to fence

**Not physical crystallography.** Own audits retracted it: the "`2^k`-fold symmetry is
forbidden" step was a **pun** (spatial rotational symmetry vs multiplicative order of a
field element); `μ_n` is not a periodic Euclidean lattice, so no restriction theorem bears
on it.

**Maximum honest statement** (one tagged Remark, appendix):

> `[RHYME, engine-level]` Classical crystallographic restriction and G1 are both computed in
> `ℤ[ζ_n]` through the ℤ-module rank `φ(n)`. Shared machinery, different objects (spatial
> embeddings into `GL(d,ℤ)` vs multiplicative collisions in `F_p`). **No fact transfers.**
> Cf. `names_and_the_quasicrystal_sibling.md` §B3.

**Policy:** *generality is earned by cryptographic siblings, not by physical crystals.*
Physics is decoration under `[NO-BRIDGE]`; crypto is evidence — and it lands with the exact
audience judging the paper.

**Also fenced, do not reintroduce** (`ENTROPY_ROUND2_CORRECTIONS.md`,
`landauer_adjudication.md`, `mdl_two_part_reading.md`):
`γ` as a BCS gap · "freezing transition at `k*≈12`" · "the condensate is what freezes" ·
critical temperature as a physical phase transition · Landauer as verifier thermodynamics ·
"log p per fold" as an erasure count · any NML reading of Diamantane · sophistication /
structure-function as proof leverage.

---

## 4. The three narrative assets the audits surfaced

These are the sharpest true things available. Use them.

### 4.1 The deployment inversion — the best single beat in Part I
`FLAGSHIP_PROOF_LEDGER.md:156-165`: the deployed prize-box prime `≈ 2^199.9` sits **above**
both the injectivity threshold (`≈146` bits) and the list-size constraint (`≈172–175` bits).
So **fixed-word `Λ_max = Λ₀` at the deployed box is a THEOREM, not C1-gated** — the deployed
base code is *inside* the frozen strip. C1's genuine residual is exactly the **T4 high-degree
fold-line sector**, "the one object that cannot be brought above the injectivity threshold
**for any `p`**."

Narrative form:

> *Raising the field turns every part of this problem into a theorem — except one, which no
> field size can reach. That one object is the fold line, and it is what C1 is about.*

This replaces a vague "we prove some things, C1 gates the rest" with a sharp, honest,
memorable localization. It also correctly prices the payoff: ~30% fewer queries in
ethSTARK's units (104→74 @ 100 bits) — **unconditional in the low-degree sector,
C1-conditional for the deployment-relevant fold line**.

**Second, independent boundary — field gating, stated with the `f` carve-out** `[added 2026-07-25]`.
Do **not** write "empty at 31-bit": that lumps M31 in with the multiplicative hosts and
contradicts the judge-reviewed transfer. Past Johnson needs
`γ* = (1+log₂n)/(2·log₂p) < γ_J = √ρ−ρ`. Empty for **BabyBear / KoalaBear** (`f=1`, `n|p−1`);
nonempty for Goldilocks / ethSTARK-p; and nonempty for **M31-circle** because `f=2` makes the
conjugate zero an independent norm factor, doubling `v_p(N)` to a 62-bit budget —
strip `(0.169, 0.207)` at `n=2^20, ρ=1/2`. That is the **one deployed place T3's `f` lever pays**,
and the best evidence that the type stratum is not bookkeeping. It is a **list-size** budget only:
the conversion is gated and **negative for the FRI-native fold shortcut**; the gain is one octave,
degenerate at the residue endpoint; and it reverts to 31-bit on the conjugation-symmetric stratum.
Full map and scope: Part I §8.1; `fri_deployment_benchmark.md` §2 CORRECTION 2026-07-25.

### 4.2 LIST ⇒ MCA, strictly one way, with a witness
`CHALLENGES_IN_IT_TERMS.md:43-52`: LIST is **seedless** condensing, MCA is **seeded**
extraction; `LIST ⇒ MCA` (with loss), `MCA ⇏ LIST`. A lossless condenser is an extractor
with zero error. The converse genuinely fails, and the corpus **has the witnesses**:
near-code generators with `N_t ≈ q` that are MCA-harmless. An IT audience will value a
separation with an explicit witness far above a stated hierarchy.
Also correct the GUV framing: RS gives a **lossy** `(1−α)` condenser (GUV), PV the lossless
one — (R★) is exactly *"the RS condenser is lossless up to poly."* Do **not** write "the
standard workaround is to change the code" (retracted as too strong).

### 4.3 Symmetry that forbids an attack channel
`crystal_groups_and_information.md`: the antipode `−1 ∈ μ_n` (centrosymmetry) yields the
**selection rule** — odd cross-response channels are forbidden by character orthogonality.
This is the cleanest instance of the acceptance test's clause 2 ("symmetry does work"):
a group element eliminating a class of attacks. Put it in §2 as the worked example, and
note the one genuine rhyme with Neumann's principle (symmetry forbids a response) with the
guard that one is a tensor vanishing and the other character orthogonality.

---

## 5. Corrections the periodicity section needs

Applied in `NARRATIVE_information_crystal_periodicities.md` rev 2:

1. **Delete the claim that type fixes "structural syndrome blindness of the same kind."**
   Not proved. Type fixes the *transform and fold algebra*; soundness enters only via T3's
   `1/(fγ)` factor.
2. **`(ε,t)` stated modestly.** Proved by lifting-the-exponent, verified 0 mismatches for
   odd `p < 10^5`, `k = 3..20`; but `t = v₂(p²−1) = v₂(p−1)+v₂(p+1)` is a **bundling of two
   classical valuations**, and the classifier is **non-injective** (168 primes `< 10^5`
   share `(1,3)`) — hence "fingerprint," not "atomic number." Contribution = the closed-form
   *whole-tower trajectory* + the chart. Not a new fact about primes.
3. **ECFFT column carries a fence.** `circle_ecfft_domains.md`: off `μ_n`, **G1 breaks and
   most of G3 breaks**. ECFFT hosts are crystals "only in the extended G4 sense." The chart's
   interior column is therefore a *transform* classification, not a classification our
   structure theorems cover.
4. **Exceptionals stated at true scale.** `n = 32`, `w = 4`, `m = 8` (one member needs
   `m = 10`); family `{1217, 1249, 2113, 2273, 2657}`; primes `p ≡ 1 mod 32` in `[97,4000]`
   plus spot checks to `7297`; sole discriminator = window resultant monoprime-saturated
   `±2^a p²`; finiteness/sparsity from an archimedean height ceiling `p ≤ (2k)^{n/(2w)}`.
   **Retracted:** "all exceptionals are `p ≡ 1 mod 32`" was a construction artifact —
   `f = 2` (circle-column) families exist; the necessary condition is **nobility**
   `p ≡ ±1 mod 2^k`. An earlier `2^32` ceiling estimate was empirically falsified
   (measured `|R|` to `≈2^34.9`).
5. **Concede prior art once.** One Remark (FFT-friendly / 2-adicity names the `p≡1` column;
   Circle STARKs the `p≡−1` side; Chebotarev = Dirichlet here), then forward. Currently
   conceded in §0, §2 **and** §6 — reads apologetic.

---

## 6. Revised Part I arc (fence before class)

The one structural change worth making: **the impossibility fence moves ahead of the class
definition**, so the general frame arrives as a *forced consequence* rather than a naming
preference.

| § | Beat | Why here |
|---|---|---|
| **1** | The object and the wall — RS on `μ_n`; past Johnson is where STARKs live | Reader is home by ¶2 |
| **2** | **The fence** `[THM]` — generic IT cannot upper-bound `Λ_max` | Motivates everything; makes "you must use the lattice" a theorem |
| **3** | **The class** — `(L,I)`, acceptance test, antipode worked example, Kyber witness, scope label. **≤8–10% of Part I** | The fence just proved the lattice is load-bearing; naming it is now earned |
| **4** | **Three strata** — type / scale / residue; splitting chart = type; `(ε,t)`; ECFFT fence | The spine, stated once |
| **5** | Grow / classify — G1, G2′, G3, G4 | Class-level structure |
| **6** | Melt — T1, T3 (`1/(fγ)`: type touches soundness), T2, T4, T5 | The residue stratum, attacked |
| **7** | **The deployment inversion** — frozen strip vs deployed params; the one object no `p` can reach | The payoff beat (§4.1) |
| **8** | Disorder — C1 as the name of the residue stratum; exceptionals at true scale | C1 stops being "another open problem" |
| **9** | FRI/STARK payoff · artifacts · what Part I is not | As drafted |
| **App** | Species catalog (tagged), fenced rhymes, non-examples, `[RHYME]` remark | Cheap to read, hard to mistake for a claim |

Movements grow → classify → melt → disorder survive intact as §§5–8.

---

## 7. Honesty constraints the draft must respect

From the ledger and review audits — all pre-existing, restated so the narrative does not
trip them:

- **Do not claim primacy on past-Johnson MCA.** Jo (ePrint 2026/1432) owns that. Frame as
  *arithmetic surplus above Jo's general boundary*.
- **Do not headline the dense-zone theorem.** `review_correctness.md` Blocker B1: its
  decisive step "is stated in prose with no derivation," and two corpus notes **disagree**
  on whether the two-constraint Shkredov adaptation works. Either write the proof or mark
  it conditional.
- **Do not state the averaged critical-density result declaratively.** It is
  numerical/measured (`review_referee.md` M3).
- **Drop "equivalent to square-root cancellation"** — only sufficiency holds
  (`review_referee.md` M4).
- **The λ ledger formula is `[DERIV]`**, a hypothesis-testing converse synthesized from
  `THE_FORMULA.md` + `FRI_TRANSFER.md` — not `[THM]`. Tag it.
- **Citation blockers to clear before drafting:** cite Conway–Jones (1976) / Lam–Leung
  (2000) for the vanishing-sums classification (load-bearing, currently **uncited**);
  attribute the Johnson radius to Guruswami–Sudan/Johnson, **not** BCIKS20; de-credit
  Aliev–Smyth (the "no isolated torsion, `3|n` only" conclusion is our own computation, not
  their effective bound); add Laurent (Manin–Mumford for tori); **verify the KKH ePrint
  2026/782 author list** — the corpus is internally inconsistent on it.
- **`RESULTS.md:24-26`:** "measured ~50% historical retraction rate on confident claims."
  Every `[DERIV]`/`[MEASURED]` must read as exactly that.
- **`CANON.md`:** one sanctioned coinage — *arithmetic self-averaging*. No other capitalized
  coinages. "Cyclotomic coset" is reserved (BCH Frobenius orbits) — our `μ_{d₀}`-coset
  objects are **blocks**.

---

## 8. Decisions — ALL RATIFIED 2026-07-25 (user)

| # | Decision | Status | Where applied |
|---|----------|--------|---------------|
| 1 | **Three-stratum spine** is Part I's thesis; two-way type/scale (orig. chemistry/mass) **retired** | ✅ RATIFIED | Part I rev 3 spine table; periodicities rev 2 §0, §3.1 |
| 2 | **Hard rule** as a numbered amendment | ✅ RATIFIED as **Amendment 8** | `paper_terminology_policy.md` |
| 3 | **Fence precedes the class definition** | ✅ RATIFIED | Part I rev 3 §2 before §3 |
| 4 | **Kyber/ring-crystal witness in main text** (~2 ¶) | ✅ RATIFIED | Part I rev 3 §3.5 (drafted prose) |
| 5 | **Deployment inversion its own numbered section** | ✅ RATIFIED | Part I rev 3 §8 |

Amendment 8 records 2–5 as companion structural ratifications so the terminology authority and
the narrative cannot drift apart.

### Remaining work (not decisions — execution)

- [ ] Clear the four citation blockers before drafting prose (Conway–Jones / Lam–Leung added;
      Johnson → Guruswami–Sudan; Aliev–Smyth de-credited; Laurent added; KKH author list
      verified).
- [ ] Write out or downgrade the dense-zone theorem's decisive step (Blocker B1).
- [ ] Decide whether to pursue **trace crystals** as a third type-stratum witness — the only
      remaining candidate in the species table (`NARRATIVE_information_crystal_species.md`).
- [ ] Enforce Amendment 8 mechanically: grep theorem environments and Lean names for crystal
      vocabulary.
