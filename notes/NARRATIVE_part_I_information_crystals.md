# Part I narrative — Information Crystals

*2026-07-24; rev 3 (2026-07-25) — **RATIFIED**. Audience: information theory / coding / proof
systems. Method (SESSION §28): derive from **IT + mathematics** only. Cross-discipline enters
only as tagged analogies that describe contributions — never as theorem premises.*

**Rev 3 ratifications** (user, 2026-07-25; recorded as `paper_terminology_policy.md`
**Amendment 8**):

1. The **three-stratum spine** is Part I's thesis. The earlier two-way *type/scale*
   (originally *chemistry/mass*) split is **retired** — it implied soundness is a function of
   `p mod 2^k`, which is false.
2. **Amendment 8** (placement rule): "information crystal" never appears in a theorem's
   hypotheses.
3. **The fence precedes the class definition** (§2 before §3).
4. The **ring-crystal / CRYSTALS witness is main text** (§3.5).
5. The **deployment inversion is its own numbered section** (§8).

*Derivation and the corrected overclaim: `NARRATIVE_general_vs_specimen_balance.md`.*

---

## The spine (one sentence; everything else is an instance)

> **Dependence on the host prime factors into three strata: a *type* that congruence data
> sees, a *scale* that entropy data sees, and a *residue* that neither sees — visible only to
> the arithmetic of `ℤ[ζ_n]`. The past-Johnson soundness problem lives entirely in the
> residue.**

| Stratum | Lens | Content | Our results there |
|---|---|---|---|
| **Type** | `p mod 2^k` | `f = ord_n(p)`; NTT / circle / ECFFT; fold algebra; `(ε,t)` trajectory | Atlas (§6); **T3** `1/(fγ)` — the one proved crossing into soundness |
| **Scale** | `log p` | capacity term; `log p` rigidity per decimation | **T1** in-box; the deployment inversion (§8) |
| **Residue** | `ℤ[ζ_n]` only | `Λ_max` past Johnson; exceptional primes; the high-degree fold line | **T2, T4, T5**; **C1** open |

The paper's own impossibility theorem is the first instance: generic entropy tools see only the
scale. **C1 is not one more open problem — it is the name of the third stratum.**

---

## Contribution (Part I)

We study Reed–Solomon codes on smooth multiplicative domains `μ_n ⊂ F_p^×` as
**lattice-organized codes** — alias: **information crystals** (type specimen: **code
crystal**). We classify their arithmetic structure, prove worst-case list / proximity behavior
**past the Johnson radius** (melting), and pose arithmetic self-averaging over primes
(disorder). Working artifacts instantiate the object.

Novelty is in the **theorems and conjecture**, not in inventing RS or FFT domains.

---

## One breath

An evaluation code on a cyclic domain is a deterministic channel: the source is agreement
patterns with the code; the syndrome is a bounded-capacity observation. Information theory
names the capacity and equivocation boundaries and proves that generic entropy tools cannot
upper-bound worst-case list size. The interior is arithmetic. We grow the domain crystal,
classify its Galois type, prove where the condenser melts, and ask how that melting behaves
over primes.

---

## §1 The object and the wall

### The code
Fix a prime field `F_p` and `n | p−1` with `n = 2^k` (or more generally smooth). Let
`μ_n = ⟨ω⟩ ⊂ F_p^×` be the unique subgroup of order `n`. The object is the Reed–Solomon
evaluation code

\[
C = \bigl\{\, (f(x))_{x\inμ_n} :\ \deg f < ρ\,n \,\bigr\}
\subset F_p^{μ_n}.
\]

A standard object — the FRI / STARK LDE domain. We study its **information properties** as
functions of `(p, n, ρ)` and of agreement / distance.

### The wall
Inside the Johnson radius, classical coding finishes the job. **Deployed FRI does not live
inside Johnson**, and past it worst-case list size `Λ_max` is not controlled by generic
packing. That is the wall this paper is about; §2 proves that information theory alone cannot
climb it.

### IT reading (foundation)
- A putative nearby word is an **adversarial source**.
- Power-sum / syndrome maps `E_w` are a **deterministic channel**.
- Worst-case list size `Λ_max` is **equivocation** of that channel.
- LIST = **seedless** lossless condensing; MCA = **seeded** extraction (one field element `γ`).
- FRI queries = channel uses; soundness bits subtract `log₂Λ_max` bit-for-bit
  `[DERIV, hypothesis-testing converse — not [THM]]`.

---

## §2 The fence — why arithmetic is forced

**[THM, `INFORMATION_THEORY_LENS.md:40-44`]** Min-entropy chain rules yield only the trivial
lower bound `Λ_max ≥ A`. No inequality using only `(H(M), |supp Z|, H(Z))` can exclude
concentration — *the chain rule is tight for concentrated maps* (a map sending everything to a
single syndrome satisfies it). **Any upper bound must consume the arithmetic of `E_w` on
`μ_n`.**

Companion `[DERIV]`: the entropy method (Shearer/Han) caps exactly at Johnson — applied to the
constant-weight-code reformulation it sees only the minimum-distance property, and distance-only
bounds satisfy `GV = Johnson`.

**Why this section comes first (ratification 3).** The fence is what makes the lattice
load-bearing rather than decorative: it is a *theorem* that the arithmetic of the domain's group
is the only remaining resource. The class definition in §3 therefore arrives as a consequence,
not a naming preference. In the spine's terms, §2 is the theorem that **entropy sees only the
scale**.

### The LIST/MCA separation, with a witness
`LIST ⇒ MCA` with loss; `MCA ⇏ LIST`. A lossless condenser is an extractor with **zero** error
— no exceptional seeds at all — so the implication cannot reverse, and the corpus **has the
witnesses**: near-code generators with `N_t ≈ q` that are nonetheless MCA-harmless. State the
hierarchy *and* exhibit the separation; an IT audience values the second far more.

### Condenser framing, corrected
`[LOSSLESS_CONDENSER_LENS.md §4a, verified at source]` Guruswami–Umans–Vadhan **do** give an
RS-based condenser — a **lossy** one, retaining `(1−α)` of min-entropy; Parvaresh–Vardy gives
the lossless case. So (R★) is exactly *"the RS condenser is lossless up to `poly`"* — sharper
than `(1−α)`-lossy. Do **not** write "the standard workaround is to change the code" (retracted
as too strong). Whether any *impossibility* for plain RS as a lossless condenser is known is
`[OPEN]`.

---

## §3 The class — what the object is an instance of

**Budget: ≤8–10% of Part I.** Governed by **Amendment 8**.

### 3.1 Definition
An **information crystal** is a pair `(L, I)`: a lattice / discrete domain `L` with designated
symmetry group `G_L`, together with a family `I` of information properties on functions or codes
on `L` whose definitions **use the lattice action** (encode, transform, constrain, probe).

**Type specimen — code crystal:** `L = μ_n ⊂ F_p^×`,
`I = {`RS rate-`ρ` code; fold / decimation; proximity / list geometry`}`.

### 3.2 Acceptance test (all four must hold)
1. **Sites** — data lives on, or is indexed by, `L`.
2. **Symmetry does work** — at least one nontrivial information operation is defined using
   `G_L`.
3. **Probeability** — a well-posed local→global question exists whose answer depends on the
   lattice structure.
4. **Non-metaphor** — removing `L`'s group structure breaks the *definition* of `I`, not just
   the intuition.

Non-examples and the tagged species catalog: appendix
(`NARRATIVE_information_crystal_species.md`).

### 3.3 Scope label (verbatim, mandatory)

> *No theorem below quantifies over this definition. It fixes the object of study, states the
> acceptance test that keeps the term from drifting into metaphor, and organizes the results.
> All theorems are about Reed–Solomon codes on `μ_n ⊂ F_p^×`.*

### 3.4 Worked example — symmetry that forbids an attack channel
The antipode `−1 ∈ μ_n` (centrosymmetry, `n` even) yields the **selection rule**: odd
cross-response channels are forbidden by character orthogonality. This is clause 2 of the
acceptance test at its cleanest — a single group element eliminating a class of attacks.
*One genuine rhyme, guarded:* Neumann's principle also says "symmetry forbids a response," but
there it is a **tensor vanishing** and here **character orthogonality**. Same slogan, different
mechanism; **no fact transfers**.

### 3.5 Witness — the ring crystal (main text, per ratification 4)

The class is not populated by our specimen alone, and the second inhabitant is deployed
cryptography. In CRYSTALS-Kyber the ring is `ℤ_q[x]/(x^256+1) ≅ ℤ_q[ζ]/(Φ_512)` with
`q = 3329`. Since `q − 1 = 2^8·13` has 2-adic valuation `8 < 9`, `F_q` contains `μ_256` but not
`μ_512`, so `x^256+1` splits into **128 quadratic** factors rather than 256 linear ones. That is
the "incomplete NTT" the Kyber literature names as an implementation fact — and it is **our
residue degree `f = 2`**: the same invariant `ord_n(p)`, on the same kind of multiplicative
domain, deciding the same thing, namely how far the transform diagonalizes. Dilithium
(`q = 8380417`, `v₂ = 13`) and Falcon (`q = 12289`, `v₂ = 12`) have 2-adicity to spare and split
completely, `f = 1`. `[VERIFIED source, pq_crystals_connections.md]` The type stratum is
therefore not an artifact of our specimen; it is the axis along which a deployed post-quantum
standard already sorts its own parameter choices.

The correspondence reaches one stratum deeper, and it is instructive that it reaches there as a
theorem on their side and a conjecture on ours. Ring-LWE's worst-case-to-average-case reduction
(Ajtai/Regev lineage) *is* the statement that the ensemble self-averages;
Elias–Lauter–Ozman–Stange (CRYPTO 2015) exhibit **provably weak** instances whose weakness turns
on the modulus and the splitting/error geometry, and Peikert (SCN 2016) shows that any instance
satisfying the worst-case hypotheses is immune. In our vocabulary: a reduction that
self-averages, with a classified sparse family of exceptions — exactly C1's shape.
**The honest gap:** the two disorders are different objects. Their randomness is the LWE secret
and error over a *fixed* ring; ours is the *prime* at which a characteristic-zero configuration
is reduced. **No theorem ties them.** We cite the alignment as evidence that the three strata
are the right axes for lattice-organized codes generally — not as a bridge — and nothing in
Part I's proofs depends on it.

### 3.6 Naming
**Information crystal** = lattice domain + information properties organized by the domain's
group action. **Code crystal** = the RS type specimen. *Analogy (optional, not a premise):*
like a physical crystal, order is carried by a lattice; unlike a mineral claim, every theorem is
about `C` and `μ_n`. Physical-crystal recurrence is `[NO-BRIDGE]` decoration — see the retracted
`2^k` pun (`CORRECTION_only_math_certifies.md`) and the engine-level `[RHYME]` remark in the
appendix.

---

## §4 The three strata

Stated once, in full, as the map for §§5–9.

| Stratum | Visible to | Controls | Status |
|---------|-----------|----------|--------|
| **Type** | congruence `p mod 2^k` | transform (NTT / circle / ECFFT); residue degree `f`; fold algebra | `[THM]` classical |
| **Scale** | `log p` | capacity term `nH(μ) − γn·log₂p`; `log p` rigidity per decimation | `[THM]` T1 in-box |
| **Residue** | neither — only `ℤ[ζ_n]` arithmetic | `Λ_max` past Johnson; which primes are exceptional; the high-degree fold line | T3/T4 partial; **C1 open** |

**The one proved crossing.** **T3** `[THM]`: the corpus's "missing `log n`" factor equals
`f = ord_n(p)`, and the melting boundary scales `∝ 1/(fγ)`. Since `f` is a function of
`p mod 2^k`, the boundary's host dependence factors through the residue class at exactly this
one place. Verified exactly over `F_81` (`n=16, p=3, f=4`; 271,960 evaluations, 0 violations)
`[MEASURED, exact]`. T3 is a delineation — "it says nothing new about `f=1` directly."

**Two lenses, provably blind.** Entropy data cannot upper-bound `Λ_max` at all (§2). Congruence
data cannot separate the exceptional primes: `v₂(p−1) ∈ {5,6}`, `ord₃(p)`, `p mod 64`,
`p mod 128` all vary across the measured family — *"the resultant is the sole known
discriminator."* This pairing is the paper's structural claim: **the two cheap lenses are each
provably blind to the stratum that decides security.** It localizes the difficulty instead of
gesturing at it.

---

## §5 Grow — the domain as lattice

The multiplicative group `μ_n ≅ ℤ/nℤ` is a **one-dimensional arithmetic lattice on the
circle**. Translations are dilations `x ↦ g·x`. The FRI fold `x ↦ x²` is the 2-to-1 decimation
of that lattice (field-norm face of the same map on 2-power domains).

**Structural laws (G1–G4):** dilation group, fold/norm identities, conjugacy / `f`-spine —
algebraic properties of the evaluation set, stated as theorems about `μ_n` and the Galois
action, not about matter.

**Referee-critical scoping** (`general_crystal_theorems_G1-G4.md:475-497`):

- State **G2′**, the rate-independent *forms-count* dichotomy (`O(1)` structured forms
  multiplicatively vs `N^{Θ(m)}` additively). The naive version compares BKR at rate → 0 with
  our constant-rate bound — a mismatch a referee will find. G2′ is **not** a Binius security
  claim and **not** a lower bound on `μ_n`.
- G1's general-`n` windowed classification has **no closed form** (numerics to `n ≤ 30/48`);
  the Lean-checked case is the 2-power one.
- **G4 is organisational** — "no new constant or bound." Say so.
- G3's residual (a fibre-intrinsic symmetry induced by no map of `μ_n`) is closed empirically
  (0/800), not abstractly.
- **Cite Conway–Jones (1976) and Lam–Leung (2000)** for the vanishing-sums classification —
  load-bearing and currently uncited. Add **Laurent** (Manin–Mumford for tori) for the general
  principle.

*Analogy (optional):* the same parent ring `ℤ[ζ_n]` admits a geometric cut-and-project shadow
(quasicrystal for `n ≥ 8`). Siblinghood is classical algebraic number theory; it **does not**
enter any soundness proof. Baake–Grimm / Washington for exposition only.

---

## §6 Classify — the type stratum, and its exact boundary

### Three senses of "periodic" (IT-native)

| Sense | Meaning | Tag |
|-------|---------|-----|
| **(i) Object** | `μ_n` is a cyclic group — the code's sites have period `n` | EXACT |
| **(ii) Law** | Transform type, residue degree `f`, and fold algebra recur as exact functions of `p` with period `2^k` | `[THM]` — the load-bearing periodicity |
| **(iii) Table format** | Splitting chart laid out like a periodic table | Pedagogical alias only |

Sense (ii) is why periodicity belongs in an **information theory** paper: the *structural* data
of the evaluation code — which FFT you get, which fold tower, which residue degree, and through
T3 one factor `1/(fγ)` of the melting boundary — is periodic in the host prime. Parameter design
is not a scatterplot of primes; it is a periodic law on residue classes **plus** arithmetic in
the stratum that law cannot see. Sense (ii) does **not** say `Λ_max` is periodic, nor that the
exceptional set is a union of residue classes.

### The splitting chart (formal name)
Rows `k` (`n = 2^k`); columns = residue classes of `p` mod `2^k`.

- **Spine:** `f = ord_n(p)`, constant on a cell.
- **Type (fixed by cell):** NTT (`p≡1`), circle (`p≡−1`), ECFFT (interior — **fenced**: off
  `μ_n`, G1 breaks and most of G3 breaks, so this column classifies transforms, not theorem
  coverage).
- **Scale:** `log p` — capacity term and norm rigidity; not fixed by type.
- **Residue:** `Λ_max` past Johnson, and which primes are exceptional — fixed by neither.
- **Fingerprint `(ε,t)`:** closed-form trajectory of `f` up the whole tower. For odd `p`, with
  `a = v₂(p−1)`, `t = v₂(p²−1)`, `ε = p mod 4`: `ord_{2^k}(p) = 1` if `k ≤ a`, else
  `2^max(1, k−t+1)`. `[THM]` by lifting-the-exponent; 0 mismatches for all odd `p < 10^5`,
  `k = 3..20`. **Scoped honestly:** `t = v₂(p−1) + v₂(p+1)`, so `(ε,t)` bundles two classical
  2-adic valuations, and the classifier is **non-injective** (168 primes `< 10^5` share
  `(1,3)`) — hence *fingerprint*, not *atomic number*. Contribution = the closed-form trajectory
  and the chart; no new fact about primes, no new performance parameter.
- **Noble columns:** deployed FRI hosts (BabyBear-class `≈ +1`; Mersenne-31-class `≈ −1`).
- **Isotopes:** `p=17` with `n=8` and BabyBear-class fields share type at different scale — the
  smallest machine predicts the large host's *kind*, never its `Λ_max`.
- **Exceptionals:** in-column anomalies for list / proximity — **placed**, discriminated by a
  window resultant, not by any congruence, and not class-group explained (§9).

**Classical prior art — concede once, then move forward.** Chebotarev = Dirichlet for this
tower; "FFT-friendly" / 2-adicity already names the noble `p≡1` column; Circle STARKs the
`p≡−1` side. *(Do not re-concede later; the earlier draft conceded three times and read
apologetic.)*

**Ours (the atlas):** the closed-form whole-tower fingerprint; the isotope reading; exceptionals
placed; C1 stated per column; and — load-bearing — the **explicit boundary of what the column
decides**.

*Pedagogical alias, once:* "periodic table of information crystals." Theorems say **splitting
chart**.

**Full section draft:** `NARRATIVE_information_crystal_periodicities.md` (rev 2).

---

## §7 Melt — past Johnson

### Clean face (cited, not new)
Within unique decoding / MDS erasure, enough symbols reconstruct uniquely. Classical coding;
FRI security *within* Johnson uses that face. Physics holographic codes (HaPPY) use the same MDS
face for perfect tensors — **footnote only**: shared object, opposite regime (Appendix B, one
paragraph).

### Melting (contribution)

| Result | Content | Status |
|--------|---------|--------|
| **T1** Norm rigidity | Each decimation step contributes a full `log p` of rigidity; `Λ_max = Λ₀` in the box | `[THM]` audited; per-decimation Lean statement is `proof_wanted` |
| **T2** `v=1` half-threshold | Mod-`p²` separation excluded at half the T1 threshold, on the measured locus | `[THM/DERIV]`; `w=2` excluded as degenerate |
| **T3** Delineation | The missing `log n` is `f = ord_n(p)`; boundary `∝ 1/(fγ)` | `[THM]` + `[MEASURED, exact]` |
| **T4** Degree-stratified cluster | Unconditional proximity / MCA past Johnson in the low-degree sector | `[THM]` low-degree; **high-degree gated on C1** |
| **T5** Agreement-level union | Block-free stratum sums to `O(d₀)` across agreement levels | `[THM]`; a counting bound feeding T4, not itself a proximity-gap statement |

**IT gloss:** melting is when the RS condenser ceases to be lossless in the worst case;
`log₂Λ_max` is residual equivocation subtracted from soundness.
**Security gloss** `[DERIV]`: `λ ≈ t·log₂(1/(1−δ)) − log₂Λ_max`.

**Honesty constraints.** Do **not** headline the dense-zone theorem: `review_correctness.md` B1
finds its decisive step "stated in prose with no derivation," and two corpus notes disagree on
whether the two-constraint Shkredov adaptation extends — write the proof or mark it conditional.
The averaged critical-density statement is **numerical/measured**, not a result to state
declaratively. Drop "equivalent to square-root cancellation" — only sufficiency holds. Note that
the T4 cluster lemma is **false** on raw lines; the scalar / near-codeword carve-outs are
load-bearing, not cosmetic.

**Positioning.** No primacy claim on past-Johnson MCA — Jo (ePrint 2026/1432) owns the general
boundary. Frame as **arithmetic surplus above Jo's boundary**.

*Analogy (optional):* "melting" names loss of holographic license (few samples ⇒ whole). Not a
thermodynamic phase transition of matter; not a black-hole horizon. **Fenced, do not
reintroduce:** `γ` as a BCS gap; "freezing transition at `k*≈12`"; "the condensate is what
freezes"; critical temperature as a physical transition; Landauer as verifier thermodynamics.

---

## §8 The deployment inversion

`[THM, FLAGSHIP_PROOF_LEDGER.md:156-165]` The deployed prize-box prime is `≈2^199.9`, above both
the injectivity threshold (`≈146` bits at `ρ=1/16, γ=0.15`) and the list-size constraint
(`≈172–175` bits). Therefore fixed-word `Λ_max = Λ₀` at the deployed box is a **theorem** —
T1's frozen strip plus Pascal — **not gated on C1**. The deployed base code is *inside* the
frozen strip.

What remains conditional is one object: the **T4 high-degree fold-line sector** — "the one
object that cannot be brought above the injectivity threshold **for any `p`**."

> *Raising the field turns every part of this problem into a theorem — except one, which no
> field size can reach. That one object is the fold line, and it is what C1 is about.*

This replaces "we prove some things and C1 gates the rest" with an exact localization, and it
prices the payoff honestly. The covered strip is a proved **third radius** between Johnson
(proved, ½ bit per query) and capacity (conjectured, disproved at the boundary) — worth **~30%
fewer queries in ethSTARK's own units (104 → 74 @ 100 bits)**, *unconditional in the low-degree
sector, C1-conditional for the deployment-relevant fold line*. FRI's multi-round structure does
not rescue the fold sector: the conditionality is a **proof gap, not a vulnerability** — say so
in those words.

### 8.1 Field gating — a second, independent boundary (state it with the `f` carve-out)

The strip has a **second** limit that is not C1 and not scale-in-general, but the *base field
together with its residue degree*. Past Johnson requires
`γ* = (1+log₂n)/(2·log₂p) < γ_J = √ρ − ρ`, i.e. `log₂p > 60.4` at `n=2^24, ρ=1/2`.

| Host | Strip at deployed `n` | Note |
|---|---|---|
| Goldilocks (64-bit), ethSTARK-p (61-bit) | **nonempty** | `[MEASURED]` |
| **M31 / Circle-Stwo (`f=2`)** | **nonempty** `(0.169, 0.207)` | `f=2` doubles `v_p(N)` ⇒ 62-bit budget; **list-size only** |
| BabyBear / KoalaBear (`f=1`, `n\|p−1`) | **empty** | *"cannot get it by extension tricks — it requires leaving the 31-bit base"* |
| PeerDAS as deployed (1D, `n=2^13`, `ρ=1/2`) | **empty** | short-codeword 2D *column* (`n=2^9–2^11`) is nonempty |

**Do not write "empty at 31-bit."** M31-circle is a carve-out: `γ*_circle = (1+log₂n)/(2 log₂ p²)`
because the `f=2` conjugate zero is an independent norm factor
(`circle_ecfft_domains.md` §1.3 + `incomplete_splitting_delineation.md` §3, carried through in
`circle_covered_strip_transfer.md`; deployed-code transport judge-reviewed in
`xline_rs_transport_audit.md`). This is the **one deployed place where T3's `f` lever pays a
concrete engineering dividend** — and therefore the strongest available evidence that the type
stratum is not bookkeeping.

Scope discipline, three parts: it is a **list-size** budget, not a soundness radius (the
conversion is gated, and **negative** for the FRI-native fold shortcut); the `f=2` gain is one
octave, degenerate at the residue endpoint; and it reverts to the 31-bit reading on the
sub-dominant conjugation-symmetric stratum `A = A^{-1}`.

---

## §9 Disorder — primes as an ensemble, and the residue stratum

Fix the domain family; vary the prime host **within a chart column**.

- **Annealed:** average list / proximity behavior over primes in a column.
- **Quenched:** worst prime in the ensemble.
- **C1 (conjecture):** arithmetic self-averaging — quenched `Λ_max` tracks annealed; no glass
  phase of atypical hosts beyond a sparse exceptional set.

**C1 is the name of the residue stratum**, not a stray hypothesis. Its residual scope after the
2026-07-23 resolution is exactly the T4 high-degree fold line (§8). Self-averaging is naturally
stated on a Dirichlet class, where type is fixed and only scale and sparse exceptionals vary —
not over all primes mixed.

### Exceptionals, at true census scale
`p` is exceptional iff some block-free difference `f_D = 1_M − 1_{M'}` with equal first-`w`
power sums has a **monoprime-saturated** window resultant `Res(Φ_n, f_D) = ±2^a·p^{⌈w/2⌉}`.
Census: **one domain `n = 32`, one window `w = 4`**, `m = 8` (one member needs `m = 10`); family
`{1217, 1249, 2113, 2273, 2657}`; all `p ≡ 1 mod 32` in `[97,4000]` plus spot checks to `7297`.
**No congruence discriminator exists** — the resultant is the sole known one. Sparsity from an
explicit archimedean height ceiling `p ≤ (2k)^{n/(2w)}`.

`[RETRACTED]` "All exceptionals satisfy `p ≡ 1 mod 32`" — construction artifact; `f = 2`
(circle-column) families exist, so the necessary condition is **nobility** `p ≡ ±1 mod 2^k`.
`[CORRECTED]` an earlier `2^32` ceiling estimate was empirically falsified (measured `|R|` to
`≈2^34.9`).

### Honesty about the evidence
`FLAGSHIP_PROOF_LEDGER.md:140-143, 176-183, 290-291` — state these, or a referee will find them:

- `[RETRACTED]` the naive C1 reduction inequality is **false** (over-counts); exact
  counterexample `n=16, m=12, p=1153` (literal 15 > `Λ₀ = 4`).
- `[WITHDRAWN]` the earlier growth-law evidence measured a **near-codeword carve-out**
  generator, not the open high-degree family. "The affirmative evidence for C1 is thinner than
  the headline suggested."
- `[RETRACTED]` an `n=256` "4× deeper" scaling headline.
- Above the T1 injectivity threshold the reduced sub-claim is closed **unconditionally**; below
  it, C1 stays open.
- `RESULTS.md:24-26`: "~50% historical retraction rate on confident claims" — every
  `[DERIV]`/`[MEASURED]` tag must read as exactly that, never as a near-theorem.

*Analogy (optional):* disordered systems / self-averaging in statistical mechanics — vocabulary
only; the conjecture is arithmetic. *(Sanctioned coinage per `CANON.md`: **arithmetic
self-averaging**, the only one.)*

---

## §10 How this informs FRI / STARK

Part I is not abstract coding in a vacuum: the object *is* the FRI/STARK LDE medium.

| Finding | FRI / STARK payoff | Stratum |
|---------|-------------------|---------|
| IT fence (no generic upper bound on `Λ_max`) | Why field/domain arithmetic — not Shannon packing — decides security past Johnson | proves entropy sees only scale |
| `log₂Λ_max` as equivocation | Makes `λ = t·log₂(1/(1−δ)) − log₂Λ_max` an accounting identity, not a fudge `[DERIV]` | — |
| **T1** norm rigidity (`log p` per decimation) | Prices each FRI layer: bigger `p` buys rigidity per fold | scale |
| **T3** delineation `1/(fγ)` | Residue degree is a **design lever on the melting boundary**, not just a transform label | type → residue |
| **Deployment inversion** (§8) | At the deployed box the fixed-word bound is a **theorem**; the entire residual is the fold line, which no `p` can lift | scale → residue |
| Melting curve / clusters past Johnson | When MCA / proximity claims are unconditional vs C1-gated. **Arithmetic surplus above Jo's boundary, not primacy** | residue |
| Frozen strip | ~30% fewer queries in ethSTARK units (104→74 @ 100 bits) — but field-gated: **empty for multiplicative 31-bit (`f=1`) hosts**, nonempty for Goldilocks/ethSTARK-p **and for M31-circle via `f=2`** (§8.1) | scale |
| **`f=2` circle carve-out** | The one deployed case where T3's `f` lever pays: `62`-bit effective budget on a 31-bit base. **List-size only** — conversion gated, negative for the fold shortcut | type → scale |
| Splitting chart / `(ε,t)` | Field design: column for NTT/circle architecture and the `f`-lever; `log p` for margins | type |
| Isotope reading | `p=17` toy and BabyBear share type — predicts the host's *kind*, never its `Λ_max` | type |
| Exceptionals | Concrete blacklist for parameter linters — **generated by a resultant test, not a congruence** | residue |
| C1 | If true: annealed design transfers across a column; if false: certify per prime | residue |
| Artifacts (Diamantane / Crystalline) | Compress and prove on the same object the theorems discuss | — |

**One paragraph for the FRI reader:** *Deployed FRI already runs on our code crystals. Host
dependence factors into three strata, and we can say exactly which lens sees which: congruence
data fixes the transform, the fold algebra, and — through T3 — one factor of the melting
boundary; the field size fixes the margins, and at deployed sizes it already turns the
fixed-word bound into a theorem; and the quantity that actually decides past-Johnson security
sits in a third stratum that no entropy inequality can bound and no congruence can separate. We
supply the arithmetic that attacks that stratum, an atlas for the first two, and a conjecture —
C1 — that is precisely the claim that the third is sparse. The ledger: queries buy
`t·log₂(1/(1−δ))`; equivocation spends `log₂Λ_max`; each decimation spends half the domain and
buys `log p` of rigidity; the type is periodic in `p mod 2^k` and the number is not.*

---

## §11 Artifacts

- **Diamantane:** syndrome / compression face of the crystal (working register).
- **Crystalline:** prover / AIR face (working register).

They show the object is operable in software. They are not the definition of an information
crystal and not a claim of new hardware. **No NML reading of Diamantane** (fenced).

---

## §12 What Part I is not

- Not a discovery of RS, FRI, or FFT-friendly primes.
- Not a claim that soundness, `Λ_max`, or exceptionality is a function of `p mod 2^k`.
- Not a primacy claim on past-Johnson MCA (Jo, ePrint 2026/1432, owns the general boundary).
- Not a materials or optical computing paper.
- Not AdS/CFT, Lloyd cosmology, or QHM foundations.
- Not "we invented holographic machines" (zkVMs already implement the architecture).
- Not a new Mendeleev law for primes (columns are classical; the atlas is ours).

Part I = **IT vocabulary + arithmetic theorems** about when lattice-organized RS codes on smooth
domains remain sound under list / proximity stress — plus a **periodic law for the type stratum**
of the hosts FRI already uses, and an honest account of the stratum that law cannot reach.

---

## Arc checklist (Part I) — ratified numbering

- [ ] **§1 Object and wall** — RS on `μ_n`; deployed FRI lives past Johnson
- [ ] **§2 The fence** `[THM]` — *before* the class definition, so the lattice frame is forced;
      LIST/MCA separation with witness; GUV lossy / PV lossless correction
- [ ] **§3 The class** (≤8–10%) — `(L,I)`, acceptance test, **scope label**, antipode worked
      example, **ring-crystal witness in main text** with its honest gap
- [ ] **§4 Three strata** — type / scale / residue; T3 as the one proved crossing; two lenses
      provably blind
- [ ] **§5 Grow** — G1, **G2′** (rate-independent), G3, G4-as-organisational; cite
      Conway–Jones / Lam–Leung / Laurent
- [ ] **§6 Classify** — three senses; splitting chart; `(ε,t)` scoped; ECFFT fence; isotopes;
      prior art conceded **once**
- [ ] **§7 Melt** — T1–T5 in IT gloss; MDS face cited only; dense-zone conditional; Jo
      positioning
- [ ] **§8 Deployment inversion** — own section; the one object no `p` can reach
- [ ] **§9 Disorder** — C1 as the residue stratum's name; exceptionals at true census scale;
      retractions stated
- [ ] **§10 Payoff** (mandatory for IT/crypto readers) · **§11 Artifacts** · **§12 Not**
- [ ] **App** — species catalog (tagged), engine-level `[RHYME]` remark, non-examples
- [ ] Citation blockers cleared: Johnson → Guruswami–Sudan (not BCIKS20); Conway–Jones /
      Lam–Leung added; Aliev–Smyth de-credited; Laurent added; **KKH ePrint 2026/782 author
      list verified**
- [ ] **Amendment 8 grep**: no crystal vocabulary inside any theorem environment or Lean name
- [ ] Analogies: footnotes / remarks, tagged, never in proof trees

---

## Close

*We take the lattice-organized code that FRI already runs on, name its information properties in
the language of channels and condensers, and prove that generic information theory cannot finish
past-Johnson soundness. That impossibility is also the paper's organizing principle: host
dependence has three strata, and the two cheap lenses — congruence and entropy — are each
provably blind to the one that decides security. We map the strata they do see, show that at
deployed field sizes all but a single object becomes a theorem, and supply the arithmetic — and
the conjecture that names what is left — for the object that no field size can reach.*
