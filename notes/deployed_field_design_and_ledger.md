# Deployed usage, base-vs-extension lever decomposition, and a field-design map for the proved-past-Johnson phase

*2026-07-21, deployment-facing analyst. Tag: **ledger**. Companions:
`security_bits_ledger.md`, `FRI_TRANSFER.md`, `ethereum_fri_pcs.md`,
`audit_norm_per_rung_PROMOTED.md` (the authoritative §4 phase tables),
`positivity_fourth_class_and_m_lens.md` (the m-lens), `anchored_ladder_field_design.md`
and `smooth_density_design_landscape.md` (prior field-design work — this note EXTENDS
them with the norm-per-rung [THM] phase, does not re-derive). Numerics:
`experiments/field_design_map.py` (new, this note; reproduces the audit §4 Goldilocks
strips ±0.001 and the m-lens rows). External parameters tagged [VERIFIED at source]
were fetched this session (eprint 2026/1371 "Small-Field Turn"; Plonky3/Stwo docs;
the FRI-soundness literature). Corpus discipline: ~22 recorded corrections; every
claim tagged; the audit note's §4 is authoritative over earlier phase tables.*

---

## 0. Headlines

1. **The base-field / extension-field lever decomposition [VERIFIED at source].** In
   deployed FRI the evaluation domain `μ_n ⊂ 𝔽_p` lives over the **base prime p**, while
   the folding/batching challenges are drawn from an **extension `𝔽_{p^f}`**. The two
   soundness terms are governed by *different* fields: the union-bound / proximity-gap
   error `ε ≈ Λ_max · n/|𝔽_{p^f}|` has the **extension** in its denominator, but
   `Λ_max` itself — and therefore the entire norm-per-rung phase (`γ*`, the covered
   strip, the whole campaign) — is a **base-field** count that depends on `log₂p` and
   `n` **only**. *Bigger extension* shrinks the `n/|𝔽|` term (cheap: sample challenges
   from a wider field). *Bigger base prime* is the lever for `Λ_max` and for
   proved-past-Johnson coverage. These do not substitute for each other.
2. **The proved-past-Johnson strip is a real deployed-parameter deliverable, and it is
   Goldilocks-only among deployed fields.** The norm-per-rung [THM] proves
   `Λ_max = Λ₀ = O(1)` on `γ ∈ (γ*, γ_J)`, `γ* = (1+log₂n)/(2log₂p)`. Goldilocks covers
   `(0.133,0.207)` at `n=2^16` … `(0.195,0.207)` at `n=2^24`; BabyBear / KoalaBear / M31
   are **empty at every deployed n** (their `γ* > 0.27 > γ_J`). Propagated through the
   `security_bits_ledger.md` model, this buys **26 fewer FRI queries (200→174, 13%) at
   n=2^20, ρ=1/2, 100-bit** — or +15.5 proved bits at fixed query count — *conditional
   on the list→proximity-gap transfer* (§4 caveat). This is the campaign's first nonzero
   deployed-parameter number, against `security_bits_ledger.md`'s standing "0 bits today".
3. **Field design: both "better" axes want p LARGE; the p ≈ n² "widest window" optimum is
   the WORST choice for a safety-first designer.** A native `~2^128` prime field
   (candidates below) gives proved coverage `(0.097,0.207)` at `n=2^24` — 3× wider than
   Goldilocks — at a 2-word arithmetic cost. Among 64-bit fields Goldilocks is optimal
   (`γ*` depends only on `log₂p=64`; the lever is `n` or `ρ`). The `~2^44–2^52`
   window-optimum band proves **nothing** past Johnson at `n ≥ 2^20, ρ=1/2` — its merit
   is a smaller provably-broken floor, not coverage.

---

## 1. Q1 — how the domain is used, and where the campaign's objects enter

### 1.1 The deployed pipeline (FRI/RS PCS; `ethereum_fri_pcs.md` scope)

zkVM/zkEVM trace → commit evaluations on smooth `ℒ = μ_{2^v} ⊂ 𝔽_p` (the FFT domain)
→ FRI/STIR/WHIR fold rounds, soundness priced by correlated agreement (CA) / mutual CA
(MCA) / list size `|Λ|` / proximity gaps → optional SNARK wrap (out of scope).
Systems in scope [VERIFIED at source]: Plonky2/Plonky3 (BabyBear, KoalaBear, Goldilocks),
Polygon Miden / zkProver (Goldilocks), Stwo / Starknet (M31 circle), RISC Zero / SP1 /
OpenVM (BabyBear-class, explicit conjectured-vs-proven modes).

### 1.2 The deployed fields [VERIFIED at source: eprint 2026/1371, Plonky3, Stwo]

| field | `p` | `log₂p` | `v₂(p−1)` (max 2-power domain) | extension for challenges |
|---|---|---|---|---|
| **BabyBear** | `2^31−2^27+1 = 15·2^27+1` | 30.91 | **27** (`2^27`) | quartic/quintic → `~2^124`–`2^155` |
| **KoalaBear** | `2^31−2^24+1 = 127·2^24+1` | 30.99 | **24** (`2^24`) | quartic/quintic → `~2^124`–`2^155` |
| **M31 / circle** | `2^31−1` | 31.00 | **1** (no mult. domain — uses circle `|C|=p+1`) | QM31 = deg-4 → `~2^124` |
| **Goldilocks** | `2^64−2^32+1` | 64.00 | **32** (`2^32`) | quadratic → `~2^128` |

KoalaBear trades one bit of 2-adicity (24 vs 27) for a smaller S-box exponent in the
Poseidon2 hash [VERIFIED at source: 2026/1371]. M31's `v₂ = 1` is why Circle STARKs
exist at all: there is no smooth multiplicative 2-power subgroup, so the FFT domain is a
`2^k`-subgroup of the order-`(p+1)` circle group.

### 1.3 The base-vs-extension subtlety — which field governs each error term [VERIFIED at source]

This is the load-bearing clarification for the whole field-design question.

> [VERIFIED at source] "FRI challenges can be drawn from an extension field `𝔽_e` of the
> base field `𝔽`, and the soundness error bound improves accordingly, replacing `|𝔽|`
> with `|𝔽_e|`. … there is a decoupling between the field used for arithmetization and
> the one required for good soundness in the FRI step." (FRI-soundness literature;
> BCHKS-line list-decoding analyses.)

The recent FRI soundness form [VERIFIED at source, eprint 2024/1512 / 2026/858 line]:
`soundness error ≤ max{ O((1/η)·n/|𝔽_e|), (1−δ)^t }` on `δ ≤ 1−√ρ−η` (Johnson).
Read against the campaign's objects (`FRI_TRANSFER.md` §1,
`ε ≈ Λ_max·(1−δ)^t`, `λ = t·log₂(1/(1−δ)) − log₂Λ_max`):

| deployed error term | which field's size enters | which lever moves it |
|---|---|---|
| commit/list union bound `n/|𝔽_e|`, `Λ/|𝔽_e|` | **extension `p^f`** | make the **extension** bigger (cheap) |
| query term `(1−δ)^t`, and `δ` reachable | radius `δ`, query count `t` | more queries, or a proved larger `δ` |
| **worst-case list size `Λ_max`** (subtracted bit-for-bit) | **base `p`** and `n` | make the **base prime** bigger |
| **proved-past-Johnson phase** `γ*=(1+log₂n)/(2log₂p)` | **base `p`** and `n` | make the **base prime** bigger |
| provably-broken floor `γ_sat=H/log₂p` | **base `p`** | make the **base prime** bigger |

**Consequence.** The campaign's entire apparatus — `Λ_max`, correlated agreement on
`μ_n`, the block/condensate structure, the norm-per-rung rigidity phase — is a **base-
field statement**. `Λ_max` counts base-field `m`-subsets of `μ_n ⊂ 𝔽_p`; it does not
change when you widen the challenge extension. So *"make the extension bigger"* is the
lever for the `n/|𝔽_e|` union-bound term and buys nothing on the list size or the phase;
*"make the base prime bigger"* is the lever for `Λ_max`, `γ*`, and `γ_sat`, and is the
only thing that moves the proved-past-Johnson frontier. `anchored_ladder_field_design.md`
§(i) reached the same base-field conclusion for the list object ("small base + big
extension is a strictly good trade") — this note pins *which* term each field size owns.

### 1.4 Where each campaign object enters deployed soundness

- **`Λ_max` (worst-case list size).** Enters directly: `λ = t·log₂(1/(1−δ)) −
  log₂Λ_max` — subtracted bit-for-bit from security (`FRI_TRANSFER.md` §1 [THM/DERIV]).
- **Correlated agreement / MCA.** The proximity-gap error per fold; BCIKS/BCHKS prove it
  up to Johnson `δ < 1−√ρ` unconditionally [THM]. Past Johnson it is exactly the open
  window; the up-to-capacity conjectures are **disproved** (Crites–Stewart 2025/2046, KKH
  2026/782, Diamond–Gruen 2025/2010 [VERIFIED at source, prior corpus audits]).
- **Block/condensate structure.** `Λ_max = Λ₀ + gas`, `Λ₀ = C(n/d₀, m/d₀)` = the
  `μ_{d₀}`-coset-exchange classes [THM, Lean `CharZeroGeneral.lean`]. In *covered* cells
  (§2) the gas is proved absent, so `Λ_max = Λ₀` exactly and the bad list **is** the set
  of coset words = the FRI folding fibres (`FRI_TRANSFER.md` §3).
- **The proved rigidity phase.** The norm-per-rung [THM]: for `log₂p > (1/(2γ))(1+log₂K)`
  (`K = min(2m,n)`, exact rung max) every collision difference is `μ_{d₀}`-coset-constant,
  `Λ_max = Λ₀`, block-free stratum `E_w`-injective. This is what puts a *proved* list
  bound into the past-Johnson open window at real deployed `(p,n)`.

---

## 2. The proved / open / broken map at deployed parameters [MEASURED = computed exactly]

`γ = (1−ρ) − δ` = gap to capacity; the past-Johnson **open window** is
`γ ∈ (floor, γ_J)`, `γ_J = √ρ − ρ` (0.207 at ρ=1/2). Boundaries (THE_RESIDUE §1
Correction 17, at `μ=1/2`):

- **broken floor** `= max(γ_sat, γ_c)`, `γ_sat = H/log₂p` (saturation; binds iff `p<n²`),
  `γ_c = H/(2log₂n)` (condensate/KKH). Below it the list challenge is **provably false**.
- **proved-past-Johnson** `γ* = (1+log₂n)/(2log₂p)` (full-`m` uniform, norm-per-rung THM);
  the theorem covers `γ ∈ (γ*, γ_J)`.
- **open (conjectural)** `γ ∈ (floor, γ*)` — the entropy core of the m-lens.

| field | n=2^16 | n=2^20 | n=2^24 | broken floor |
|---|---|---|---|---|
| **Goldilocks** | **PROVED (0.133,0.207)** | **PROVED (0.164,0.207)** | **PROVED (0.195,0.207)** | 0.021–0.031 |
| BabyBear/KoalaBear | empty (γ*=0.274) | empty (γ*=0.339) | empty (γ*=0.403) | 0.032 |
| M31/circle | empty + no mult. domain | — | — | 0.032 |

**m-lens (min-weight-resolved, `γ*(m)=(2+log₂min(m,n−m))/(2log₂p)`):** even
BabyBear/KoalaBear cover their **low-weight** sector — `(0.065,0.207)` for
`min-weight ≤ 4`, `(0.194,0.207)` for `≤ 2^10` — despite being empty in the flat-`k`
picture. Goldilocks covers the **entire** open window `(0.031,0.207)` for min-weight ≤ 4.
The uncovered residue is a lens around `m = n/2` (the entropy core), which is exactly
where the BCH-floor wall lives. [MEASURED, reproduces `positivity_fourth_class_and_m_lens.md`
§2 and `audit …_PROMOTED.md` §4.]

---

## 3. Q3 — the field-design deliverable

### 3.1 Dimensions of "better", and why they mostly agree on `p`

| axis | what it wants | why |
|---|---|---|
| (i) proved-past-Johnson coverage | **p LARGE** | `γ*=(1+log₂n)/(2log₂p)` ↓ in `p`; strip `(γ*,γ_J)` widens |
| (ii) provably-unsafe floor | **p LARGE** | `γ_sat=H/log₂p` ↓; smaller p = larger broken region |
| (iii) 2-adicity `v₂(p−1)` | `≥ log₂n` | max multiplicative domain size |
| (iv) prover performance | **p SMALL**, word-fit, Solinas/Montgomery | 31-bit mul ≫ 64-bit ≫ 128-bit throughput |
| (v) window width (safety) | open window **empty or covered, NOT wide** | widest window = most conjectural territory |
| (vi) outlier hygiene | screen sub-threshold accident primes | PTE family {1217,1249,2113,2273,2657} at n=32 |

Axes (i),(ii),(v) all pull `p` **up**; axis (iv) pulls it **down**. This is the entire
tension, and it is why 31-bit fields won on performance while proving nothing past
Johnson. The window-width fact (v) resolves cleanly: the corpus's "widest at `p≈n²`"
(THE_RESIDUE Corr. 17) is the **worst** point for a safety-first designer, because at
`p≈n²`, `γ*=(1+log₂n)/(4log₂n)→1/4 > γ_J=0.207` — the proved strip is **empty** and the
whole (maximally wide) open window is conjectural. A designer wants the open window
**covered** (big p) or, failing that, **narrow** — never widest.

### 3.2 Candidate primes [MEASURED = computed; primes sympy-certified]

All of form `c·2^k+1` (Proth, Hamming-2/3 multiplier, FFT-friendly), `v₂(p−1) ≥ 24` so
they support `n` up to `2^24`.

| candidate | `p` | `log₂p` | `v₂` | proved strip @ n=2^24, ρ=1/2 | verdict |
|---|---|---|---|---|---|
| **BabyBear** (baseline) | `15·2^27+1` | 30.9 | 27 | **empty** | performance king, proves nothing |
| **Goldilocks** (baseline) | `2^64−2^32+1` | 64.0 | 32 | (0.195,0.207) | optimal 64-bit |
| (a) window-optimum | `15·2^44+1` | 47.9 | 44 | empty (covers n≤2^16 only) | **dominated** — see §3.3 |
| (a′) window-optimum | `15·2^48+1` | 51.9 | 48 | empty (n=2^20 barely: 0.202,0.207) | **dominated** |
| (c) mid-batching | `57·2^96+1` | 101.8 | 96 | **(0.123,0.207)** | wide coverage, ~1.5-word cost |
| **(c′) native-batching** | `21·2^124+1` | 128.4 | 124 | **(0.097,0.207)** | **widest; 2-word cost** |
| (c″) native-batching | `11·2^125+1` | 128.5 | 125 | (0.097,0.207) | v₂=125, alt |

### 3.3 The three requested candidates, answered honestly

**(a) A 2-adic `~2^40–2^50` prime at the `p≈n²` optimum — exists, but is the wrong
direction.** Concrete: `15·2^44+1` (`≈2^48`, `v₂=44`), `15·2^48+1` (`≈2^52`, `v₂=48`),
`3·2^41+1` (`≈2^42.6`, `v₂=41`). All prime, all FFT-friendly. **Coverage verdict
[MEASURED]:** at `ρ=1/2` they cover a thin strip at `n=2^16` (`~0.16–0.20, 0.207`) and
are **EMPTY at n=2^20 and n=2^24** — because `γ*` needs `log₂p > 21/0.414 ≈ 51` bits to
cover anything at `n=2^20`, and `> 60` bits at `n=2^24`. So a `~2^44` field proves
nothing past Johnson at large deployed domains. Its only genuine merit over BabyBear is
axis (ii): being `> n²` at `n=2^20`, it is condensate-limited (floor 0.025) rather than
saturation-limited (floor 0.032) — a marginally smaller broken region. **Verdict: better
than BabyBear only in a smaller provably-broken floor (0.025 vs 0.032); worse in prover
cost (44–52-bit vs 31-bit mul); no proved-coverage gain at n ≥ 2^20. Not recommended.**

**(b) A second-generation 64-bit prime beating Goldilocks — does not exist.** `γ*`
depends on `log₂p` and `n` only, so at fixed 64 bits the coverage is **fixed** regardless
of the prime's other structure. Goldilocks additionally has `v₂=32` (ample) and a Solinas
reduction (`2^64−2^32+1` is maximally reduction-friendly). **Verdict: Goldilocks is
optimal among 64-bit fields; the only levers left at 64 bits are `n` (smaller domain →
smaller `γ*` → wider strip) and `ρ`.** Confirmed exactly by the coverage engine.

**(c) A `~2^128` native-field / batching design — the clear winner for proved coverage.**
Concrete: `p = 21·2^124+1` (`≈2^128.4`, `v₂=124`), `11·2^125+1` (`≈2^128.5`, `v₂=125`),
and a `~2^102` middle option `57·2^96+1`. Deploying the evaluation domain **natively**
over such a prime (base = 2^128) gives the widest proved coverage of any candidate:
`(0.097,0.207)` at `n=2^24`, `(0.082,0.207)` at `n=2^20` — **3× the Goldilocks strip** —
because `γ*=(1+24)/256=0.098`. This is exactly the Q1 lever decomposition made concrete:
a native 2^128 base field also drives the union-bound term `n/|𝔽|` to `~2^{-104}`
for free. **Cost, stated honestly [axis iv]:** 128-bit modular arithmetic is ~2 machine
words; roughly **4× slower mul than 64-bit and ~16× slower than 31-bit** (throughput,
order-of-magnitude — a Solinas-friendly 2^128 prime narrows the constant but not the
word count). This is the prize-box scale (`audit …_PROMOTED.md` §4 goes further to
`~2^200` for the `2^{-128}·|F|` list-budget constraint). **Verdict: better than BabyBear
in proved-past-Johnson coverage (wide strip at every deployed n vs empty), in the
union-bound term (native huge field), and in the broken floor; worse in prover throughput
by ~1 order of magnitude. The right choice when soundness must be PROVED rather than
conjectured and prover time is not the binding constraint.**

### 3.4 Outlier hygiene (axis vi) — negligible at deployed n, honestly

The PTE family `{1217,1249,2113,2273,2657}` (at `n=32`, `blockfree_census_B4.md`
addendum) carries sub-threshold arithmetic-accident collisions (`k=7` PTE-degree-4
solutions). These are `p`-specific and *sub-threshold*: they live at `p ≈ n²`-scale
primes, orders of magnitude below any deployed FFT prime. A designed prime **can** be
screened (check small PTE-resultant / cube-triple divisibility, cf.
`smooth_density_design_landscape.md`'s `3∤s` rule), but at deployed `n ≥ 2^16` with
`p ≥ 2^31` the accident density is `~n³/p²` [MEASURED, Poisson], i.e. `< 2^{-10}` and
falling — **negligible; not worth a screening step at deployed scale.** The one real
hygiene rule that survives is the established one: **pure 2-power domains only** (mixed
radix admits `μ_q`-coset cube-triple condensates the fold cannot kill; `stark_playbook.md`
item 5, `smooth_density_design_landscape.md`).

---

## 4. Q2 — implications, the ledger propagation (EXECUTED), and simplifications

### 4.1 Ledger propagation at covered Goldilocks cells [DERIV from THM; EXECUTED]

The dispatched task (m-lens §3 task a): in covered cells `Λ_max = Λ₀ = C(n/d₀, m/d₀)`
(pure condensate, coset-exchange classes = folding fibres), so propagate `Λ = Λ₀` through
the `security_bits_ledger.md` model. Model: `λ = t·B(δ) − log₂Λ_max`,
`B(δ)=log₂(1/(1−δ))`. Johnson-only accounting can deploy only at `δ_J = 1−√ρ`
(`γ=γ_J`); the norm-per-rung [THM] licenses the larger radius `δ* = 1−ρ−γ*` with
`Λ_max = Λ₀`. At `ρ=1/2, λ=100`, Goldilocks (`experiments/field_design_map.py`):

| n | γ* | δ* (vs δ_J=0.293) | B* (vs B_J=0.5) | d₀ | log₂Λ₀ | t* @100 (vs 200) | queries saved | +bits @ fixed t |
|---|---|---|---|---|---|---|---|---|
| 2^12 | 0.102 | 0.398 | 0.733 | 512 | 6.13 | 145 | **55** | **40.5** |
| 2^16 | 0.133 | 0.367 | 0.660 | 16384 | 2.58 | 155 | **45** | **29.4** |
| 2^20 | 0.164 | 0.336 | 0.591 | 262144 | 2.58 | 174 | **26** | **15.5** |
| 2^22 | 0.180 | 0.320 | 0.557 | 2^20 | 2.58 | 184 | 16 | 8.8 |
| 2^24 | 0.195 | 0.305 | 0.524 | 2^22 | 2.58 | 196 | 4 | 2.3 |

**Result: proved-past-Johnson at Goldilocks buys 4–55 fewer FRI queries (2–28%)
depending on `n`, or +2–40 proved security bits at fixed query count.** At the most
common large deployment (`n=2^20`): **26 queries saved (13%), or +15.5 bits** — the
campaign's first nonzero deployed-parameter number, against the ledger's standing "0 bits
today". The strip thins as `n` grows (`γ*` rises toward `γ_J`), so the gain is largest
for small circuits and shrinks to ~nothing at `n=2^24`.

> **⚠ CAVEAT — this is the LIST-SIZE-side accounting.** Using `δ*` in FRI soundness needs
> the **correlated-agreement / proximity-gap statement at `δ*`** (the list→gap direction),
> not just the list-size bound. TR25-169 Thm 1.9 gives only the *necessary* direction
> (gaps ⟹ list bounds; THE_RESIDUE §0). The campaign supports the sufficient direction at
> covered cells via the fold-destroys-condensate mechanism (`FRI_TRANSFER.md` §3: the
> coset words = folding fibres, "β-mixing" destroys them, commit `e2d93e5`) — but that is
> [DERIV], a per-round argument, **not** a full proximity-gap proof. So the numbers above
> are what proved-past-Johnson list size **would buy conditional on the proximity-gap
> transfer**. That transfer is the single remaining deliverable to make these bits
> unconditional; it is the highest-value open protocol task for Goldilocks deployments.

### 4.2 Protocol simplification: the bad list is explicit, hence structurally excludable

In covered cells the worst-case list is *not* a black box: `Λ_max = Λ₀`, and every bad
word is a union of `μ_{d₀}`-cosets (`CharZeroGeneral.lean` [THM]). Two consequences a
verifier or domain designer can use:

1. **Enumerable, and it is the folding fibre.** The bad words are exactly the depth-`log₂d₀`
   FRI folding fibres. `security_bits_ledger.md` §5 already assessed the "condensate
   monitor" as *not a soundness primitive* (it certifies `Λ₀`, the part that was never the
   problem) — but in a **covered** cell that verdict flips: the gas is *proved absent*, so
   `Λ₀` is the **entire** list, and enumerating/ruling out coset words is a complete
   soundness side-check, not a partial one. Cost is `poly(n)` in the open window
   (`Λ₀ ≤ 2^{1/γ}`; `security_bits_ledger.md` §5).
2. **A domain tweak can rule them out.** The coset words survive precisely because they
   are `μ_{d₀}`-coset-constant. A protocol that folds one extra round past the block scale,
   or that adds an out-of-domain (DEEP-FRI) constraint transverse to the coset structure,
   destroys the entire proved list — turning `Λ_max = Λ₀` into `Λ_max = 1` (unique
   decoding) at the covered radius. This is a *structural* rather than probabilistic
   defense and is only available because the list is fully classified.

### 4.3 New directions for practice

1. **Linter upgrade (cheap, dispatchable).** `linter/stark_lint.py` currently reports
   GREEN (deep/Johnson) / AMBER (kernel) / RED (unsafe floor). Add a **GREEN-rigidity**
   verdict: for `(field,n,ρ,δ)` with `γ=(1−ρ)−δ ∈ (γ*, γ_J)` and `log₂p` above the exact
   rung threshold `(1/(2γ))(1+log₂K)`, print `Λ_max=Λ₀=C(n/d₀,m/d₀)` and the proved
   past-Johnson certificate (norm-per-rung [THM]). This is a pure function of
   `(log₂p, log₂n, ρ, δ)` and `experiments/field_design_map.py` already computes every
   input. It would make the AMBER band's *covered sub-strip* machine-certifiable.
2. **Recommend deployments move into the covered strip.** A Goldilocks deployment at
   `n=2^20, ρ=1/2` sitting at Johnson (`δ=0.293`) can move to `δ=0.336` (`γ=γ*=0.164`) and
   **prove** the same 100-bit soundness with 26 fewer queries — no conjecture consumed,
   once the §4.1 proximity-gap transfer is discharged. This is strictly better than the
   refuted "price at capacity" and strictly better than staying at Johnson.
3. **For new deployments that need proved past-Johnson at n=2^24: go to a ~2^128 native
   base field** (§3.3c) and accept the ~1-order-of-magnitude prover-throughput cost. This
   is the only design that proves a *wide* strip at the largest deployed domains.

---

## 5. Ledger of claims

| claim | tag |
|---|---|
| base field governs `Λ_max`/`γ*`/`γ_sat`; extension governs `n/|𝔽_e|` union term | [VERIFIED at source] + [DERIV] |
| deployed primes, `v₂`, extension degrees (table §1.2) | [VERIFIED at source: 2026/1371, Plonky3, Stwo] |
| Goldilocks covers (0.133–0.195, 0.207) at n=2^16..2^24; 31-bit fields empty | [MEASURED, reproduces audit §4] |
| m-lens `γ*(m)`; low-weight sectors covered even on BabyBear | [MEASURED] |
| p≈n² is the widest-window = worst safety point (γ*→1/4 > γ_J) | [DERIV] |
| Goldilocks optimal among 64-bit (γ* fixed at 64 bits) | [DERIV] |
| candidate primes (a) 15·2^44+1, (c′) 21·2^124+1 etc., coverage strips | [MEASURED, sympy-certified] |
| ledger propagation: 26 queries / 15.5 bits at Goldilocks n=2^20, ρ=1/2 | [DERIV from THM, EXECUTED] — CONDITIONAL on list→gap transfer |
| covered list is enumerable folding-fibre; structurally excludable by extra fold / DEEP | [DERIV] |
| PTE outlier screening negligible at deployed n | [MEASURED, Poisson density n³/p²] |

## 6. Caveats and followups

- **The ledger numbers are conditional on the proximity-gap transfer at `δ*`** (§4.1
  caveat). Discharging it (list→gap in covered cells, via the fold-destroys-condensate
  mechanism) is the single task that converts these into unconditional deployed bits. It
  is the highest-value open protocol direction surfaced here.
- **`Λ_max = Λ₀` is literal only when `d₀ | m`** (else the char-0 max `C(B,⌊B/2⌋)`);
  the ledger used the char-0 upper value, so the `log₂Λ₀` column is an upper bound on the
  subtracted term — the bit gains are if anything slightly conservative.
- **The norm-per-rung [THM] rests on the audited §4 tables**; small-`n` numeric cells
  (`n ≤ 32` real pairs, `n=16` in-phase MITM) — asymptotic content is on the algebra.
- **Prover-throughput multipliers (4×, 16×) are order-of-magnitude**, not benchmarked;
  a Solinas 2^128 prime narrows the constant. A real benchmark on Plonky3's 128-bit path
  would sharpen candidate (c′).
- **Not touched (other agents):** SOS/SDP, PTE height bounds, gcd/subspace triage.
