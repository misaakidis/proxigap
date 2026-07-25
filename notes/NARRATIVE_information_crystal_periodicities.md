# Information Crystal Periodicities

*2026-07-24, rev 2 (2026-07-25). Part I section draft. Audience: information theory /
coding / FRI–STARK. Method: IT + mathematics; classical prior art cited; atlas contribution
scoped honestly. Companions: `NARRATIVE_general_vs_specimen_balance.md` (the three-stratum
spine, and the corrections applied here); `periodic_table_meaning_and_lean.md` §0;
`NARRATIVE_part_I_information_crystals.md` **§6** (rev 3 numbering — this note is the full
draft of that section). Spine and Amendment 8 RATIFIED 2026-07-25.*

**Rev 2 changes.** Rev 1's organizing claim — a two-way split into *type* (fixed by the
residue class, said to govern soundness "blindness of the same kind") and *scale* — was an
**overclaim**. Soundness is *not* a function of `p mod 2^k`: the classifier is scale-blind,
exceptionality is a **resultant** condition with no congruence characterization, and the
capacity term depends on `log p`. Rev 2 states the honest **three-stratum** decomposition,
under which periodicity does exactly one proved job for soundness (T3's `1/(fγ)`), and the
hard part is named as its own stratum.

---

## 0. Claim in one paragraph

Reed–Solomon codes on smooth domains `μ_n ⊂ F_p^×` (`n = 2^k`) depend on their host prime
through **three strata**. The **type** — residue degree `f = ord_n(p)`, the transform
trichotomy, the fold algebra — is an exact function of `p mod 2^k`, hence periodic; this is
classical (Frobenius in the 2-power cyclotomic tower; Chebotarev = Dirichlet), and STARK
engineering already exploits the noble classes as FFT-friendly / 2-adicity and circle. The
**scale** — `log p` — carries the capacity term and the per-decimation rigidity. The
**residue** — worst-case list size past Johnson, and the exceptional primes — is visible to
**neither** congruence nor entropy data, only to the arithmetic of `ℤ[ζ_n]`. This section's
contribution is the atlas of the type stratum (a closed-form whole-tower **fingerprint**
`(ε,t)`; **isotopes**; **exceptionals placed** as in-column anomalies; **C1** stated per
column) together with the honest statement of where it stops: **type touches soundness at
exactly one proved point**, T3's melting-boundary factor `1/(fγ)`. Periodicity organizes
which arithmetic you must do; it does not do it.

**What this section does not claim:** that soundness, `Λ_max`, or exceptionality is a
function of the residue class. It is not (§3.3, §4).

---

## 1. Three senses of periodicity

| Sense | Statement | Status |
|-------|-----------|--------|
| **(i) Object** | The evaluation domain `μ_n` is cyclic of order `n` — sites have period `n` under dilation | Exact, standard |
| **(ii) Law** | Symmetry and transform properties of the code — NTT vs circle vs ECFFT, residue degree `f = ord_n(p)`, fold algebra — are exact functions of `p` with period `2^k` | `[THM]` classical (Dirichlet / Chebotarev for `ℚ(ζ_{2^k})`); load-bearing for parameter design |
| **(iii) Format** | The splitting chart laid out as a “periodic table” | Pedagogical alias only |

Sense **(ii)** is the information-theoretic content: the *structural* data of the channel
attached to `(μ_n, F_p)` — its fold tower, residue degree, and transform type — repeats when
`p` advances by multiples of the period. Field design is therefore not an unstructured search
over primes; it is navigation on a periodic parameter space **plus** arithmetic in the
stratum the navigation cannot see (§3.1, §4). Note carefully what sense (ii) does *not* say:
the numerical equivocation `Λ_max` is not periodic, and the set of exceptional primes is not
a union of residue classes (§3.3).

**Formal name:** splitting chart of the 2-power cyclotomic tower.  
**Alias (once):** periodic table of information crystals — with an explicit prior-art
sentence on FFT-friendly design. Theorems and Lean say **splitting chart**.

---

## 2. Prior art (what people already knew)

For odd primes `p` and `n = 2^k`:

- `p` is unramified in `ℚ(ζ_n)` (only primes dividing `n` ramify).
- Residue degree `f = ord_n(p)`; complete splitting iff `p ≡ 1 \pmod n`.
- `Frob_p = (p \bmod n)` in `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/nℤ)^×`; Chebotarev reduces to Dirichlet
  — each residue class has density `1/φ(n)`.

Crypto and STARK practice already named the operational consequence:

- **FFT-friendly / high 2-adicity:** large `v_2(p−1)` so a long `μ_{2^k}` lives in `F_p`
  (noble column `p ≡ 1` along the tower).
- **Circle STARKs:** exploit the `p ≡ −1` side when multiplicative 2-power subgroups are
  scarce in `F_p^×`.

We **cite** this. We do **not** claim discovery of periodic field design.

---

## 3. The atlas (what we add)

### 3.0 Table A — splitting chart (excerpt)

Rows = tower level `k` (`n = 2^k`); columns = odd residue classes mod `n`;
cell = `(f = ord_n(p)`, sample primes). Density per odd class: `1/2^{k−1}`.
**Type** is constant on a cell; **scale** is which isotope you pick. Full chart:
`tex/periodic_table_information_crystals.html`. Formal name: splitting chart.

**k = 3** (`mod 8`, density `1/4`):

| `p ≡ 1` | `p ≡ 3` | `p ≡ 5` | `p ≡ 7` |
|---------|---------|---------|---------|
| `f=1` · NTT | `f=2` | `f=2` | `f=2` · circle |
| 17, 41, 73 | 3, 11, 19 | 5, 13, 29 | 7, 23, 31 |

**k = 4** (`mod 16`, density `1/8`) — noble ends + bifurcation:

| `p ≡ 1` | interior (`f≥4`) | `p ≡ 15` |
|---------|------------------|----------|
| `f=1` · NTT · 17, 97, 113 | `≡3,5,11,13` · ECFFT hosts | `f=2` · circle · 31, 47, 79 |

(Also `f=2` at `≡7,9`; full 8-column row in the HTML.)

**Deployed isotopes** (same noble types, large scale):

| Field | Column | Scale notes |
|-------|--------|-------------|
| `p=17` (toy) | `ε=1` NTT | light isotope |
| BabyBear / KoalaBear / Goldilocks | `ε=1` NTT | heavy; high `v₂(p−1)` |
| M31 | `ε=3` circle | heavy; high `v₂(p+1)` |

### 3.1 The three strata

| Stratum | Visible to | Controls | Status |
|---------|-----------|----------|--------|
| **Type** | congruence `p mod 2^k` (chart cell) | Which transform: NTT (`p≡1`), circle (`p≡−1`), ECFFT (interior, §3.1a); residue degree `f`; fold algebra | `[THM]` classical |
| **Scale** | `log p` | Capacity term `nH(μ) − γn·log₂p`; each decimation buys `log p` rigidity `[THM, T1]` | `[THM]` in-box |
| **Residue** | neither — only `ℤ[ζ_n]` arithmetic | Worst-case `Λ_max` past Johnson; which primes are exceptional; the high-degree fold line | T3/T4 partial; **C1 open** |

Two primes in the same cell are the **same type** at different scale — and may still differ
in the residue stratum. Conflating "FFT-friendly" with "safe past Johnson" mixes all three.

**The one proved crossing from type into soundness** is T3 `[THM]`: the corpus's "missing
`log n`" factor equals `f = ord_n(p)`, and the melting boundary scales `∝ 1/(fγ)`. Since `f`
is a function of `p mod 2^k`, the *boundary's* host dependence factors through the residue
class at exactly this one place. Verified exactly over `F_81` (`n=16, p=3, f=4`; 271,960
evaluations, 0 violations) `[MEASURED, exact]`. T3 is a delineation — "it says nothing new
about `f=1` directly."

**No further crossing is claimed.** `Λ_max` itself is not a function of the class (§3.3).

#### 3.1a ECFFT column — fence

`[FENCE, circle_ecfft_domains.md]` Off `μ_n`, **G1 breaks and most of G3 breaks**; ECFFT
hosts are crystals "only in the extended G4 sense." The interior column is therefore a
**transform** classification only — our structure theorems do not cover it. Do not let the
chart's visual uniformity imply theorem coverage across all three columns.

### 3.2 Tower fingerprint `(ε, t)`

At a single level one records `f = ord_{2^k}(p)`. The fingerprint gives the **whole
trajectory** in closed form. For odd `p` set `a = v₂(p−1)`, `t = v₂(p²−1)`, `ε = p mod 4`.
Then

`ord_{2^k}(p) = 1` if `k ≤ a`, else `2^max(1, k−t+1)`,

with `a = t−1` if `ε=1` and `a = 1` if `ε=3` (exactly one of `v₂(p∓1)` equals 1). So
`(ε,t)` fixes `ord_{2^k}(p)` for **every** `k`. `[THM]` by lifting-the-exponent at 2
(`v₂(p^{2^j}−1) = t+j−1`); verified 0 mismatches for all odd `p < 10^5`, `k = 3..20`;
Mathlib already has the engine (`padicValNat.pow_two_sub_one`).

**Scoped honestly.** `t = v₂(p−1) + v₂(p+1)` — the pair `(ε,t)` is a **bundling of two
classical 2-adic valuations**, and "2-adicity" is already the engineering community's
vocabulary (RISC Zero, Plonky3, ePrint 2022/586). The classifier is also **non-injective**
(168 primes `< 10^5` share `(1,3)`) — hence *fingerprint*, not *atomic number*. The
contribution is the closed-form **trajectory** and the chart that organizes it; it adds no
performance parameter and no new fact about primes. It answers one operational question:
when domain size or recursion climbs the tower, does the host stay noble, twist to circle,
or exit to ECFFT?

### 3.3 Exceptionals — the residue stratum, placed

Some primes are atypical for worst-case list size / proximity — **exceptionals**. They sit
**inside** an ordinary type column and fail on **equivocation / `Λ_max`**, not on "can I run
an NTT?" They are not a new Frobenius column and not explained by class-group folklore
`[NO-BRIDGE]`.

**Definition and true scale** `[MEASURED]`. `p` is exceptional iff some block-free
difference `f_D = 1_M − 1_{M'}` with equal first-`w` power sums has a **monoprime-saturated**
window resultant `Res(Φ_n, f_D) = ±2^a·p^{⌈w/2⌉}`. Census scale: **one domain `n = 32`, one
window `w = 4`**, `m = 8` (one member needs `m = 10`); family
`{1217, 1249, 2113, 2273, 2657}`; all `p ≡ 1 mod 32` in `[97, 4000]` (36 primes) plus spot
checks to `7297`; no fresh colliders in `(2273, 20000]` at `m = 8`.

**No congruence discriminator exists.** `v₂(p−1) ∈ {5,6}`; `ord₃(p)`, `p mod 64`, `p mod 128`
all vary. *"The resultant is the sole known discriminator."* This is the sharpest statement
of why the residue stratum is a stratum: it is not congruence-visible, and it is not
scale-visible either.

**Sparsity.** An explicit archimedean height ceiling `p ≤ (2k)^{n/(2w)}` makes the family
finite — the real codimension statement. `[CORRECTED]` an earlier `2^32` ceiling estimate was
empirically falsified (measured `|R|` to `≈2^34.9`).

`[RETRACTED]` "All exceptionals satisfy `p ≡ 1 mod 32`" — a construction artifact. `f = 2`
(circle-column) exceptional families exist; the necessary condition is **nobility**
`p ≡ ±1 mod 2^k`.

Operational reading: a parameter linter needs an exceptional list **per column**, and that
list cannot be generated from a congruence — it needs the resultant test.
Good type ≠ automatic list-safety.

### 3.4 Isotopes

**Light isotope:** `p = 17` with `n = 8` — complete split, NTT type, tiny scale.  
**Heavy isotope:** BabyBear-class fields — same noble-column type, large scale.

The minimal holographic machine on `(8, 17)` probes the **kind** of host used in
deployment; scaling `log p` upgrades the soundness ledger without changing transform
type. Toy and production are isotopes, not different species.

### 3.5 Ensemble laws per column

Arithmetic self-averaging (**C1**, conjecture) — quenched `Λ_max` tracks annealed —
is naturally stated on a **Dirichlet class** (one chart column), where type is
fixed and only scale and sparse exceptionals vary. Averaging over all primes muddies
columns. If C1 holds in a column, field design may use annealed margins; if not,
security is per-prime.

---

## 4. Information-theoretic reading — three lenses, three blind spots

Fix agreement / rate parameters. The adversarial source and syndrome channel `E_w` depend on
the pair `(μ_n, F_p)`. The three strata are exactly what three different lenses can see:

| Lens | Sees | Blind to |
|------|------|----------|
| **Congruence** (`p mod 2^k`) | Type: fold algebra, transform, `f`-spine; via T3 the `1/(fγ)` boundary factor | Scale; the residue |
| **Entropy** (`H(M)`, `\|supp Z\|`, `H(Z)`) | Scale: the capacity term, trivial lower bound `Λ_max ≥ A` | Any upper bound on `Λ_max` — see fence |
| **`ℤ[ζ_n]` arithmetic** | The residue: `Λ_max` past Johnson, which primes are exceptional | (this is the working lens) |

**The fence, exactly as proved** `[THM, INFORMATION_THEORY_LENS.md:40-44]`:

> No inequality using only `(H(M), \|supp Z\|, H(Z))` can exclude concentration — the
> min-entropy chain rule is **tight for concentrated maps** (a map sending everything to one
> syndrome satisfies it). Any upper bound must consume the **arithmetic** of `E_w`.

Read alongside the exceptionals' resultant discriminator (§3.3), this gives the section its
real content: **the two cheap lenses are each provably blind to the hard stratum.** Congruence
data cannot separate the exceptionals; entropy data cannot bound `Λ_max` at all. Periodicity
organizes *which* arithmetic you must do; it does not replace it with Shannon packing.

Thus periodicity is how the **parameter space** of a structured code family is organized for
security analysis — a periodic family of channels, not a single IID channel — while the
quantity that decides security sits in the stratum the periodicity cannot see.

---

## 5. How this informs FRI / STARK

| Atlas item | Payoff | Stratum |
|------------|--------|---------|
| Type ≠ scale ≠ residue | Choose column for prover/FFT architecture; `log p` for rigidity budget; then still run the residue tests | all three |
| T3 `1/(fγ)` | The one place the column moves the melting boundary — `f` is a design lever, not just a transform label | type → residue |
| Fingerprint `(ε,t)` | Predict type under domain growth / recursion, in closed form | type |
| Isotopes | Validate type on light hosts; deploy at large scale | type + scale |
| Exceptionals | Blacklist / special-case inside an otherwise noble column — **requires the resultant test, not a congruence** | residue |
| Melting / frozen strip | Scale + `(n,ρ)` place the host relative to the proved `Λ_max = Λ₀` window (T1); chart says *kind*, strip says *coverage* | scale → residue |
| C1 per column | When annealed security transfers across a column | residue |

**Security ledger** `[DERIV — hypothesis-testing converse, synthesized from `THE_FORMULA.md`
+ `FRI_TRANSFER.md`; not `[THM]`]`:
`λ ≈ t · log₂(1/(1−δ)) − log₂Λ_max`, with each decimation buying `log p` rigidity and
`Λ_max` governed by arithmetic on a host whose **type** is periodic in `p` — and whose
`Λ_max` is not.

---

## 6. What this section is not

- Not a claim that soundness, `Λ_max`, or exceptionality is a function of `p mod 2^k`.
- Not a new Mendeleev law for primes; not a claim that FFT-friendly design was unknown.
- Not a class-group explanation of columns or exceptionals.
- Not a materials or Bott-periodicity analogy as a theorem (`[NO-BRIDGE]` to the tenfold
  way — the shared powers-of-two clock is coincidence, consistent with the corpus's
  retracted `2^k` pun).
- Not a periodic-table claim for the Part II organ grid (barred: that would be the
  layout-gimmick move its own prior-art report documents).

---

## 7. Close

*The domains FRI already uses sit in a periodic parameter space, and that periodicity is
classical. What the atlas adds is a clean separation of what the periodicity decides from
what it cannot: the column fixes the transform, the fold algebra, and — through T3's
`1/(fγ)` — one factor of the melting boundary; the field size fixes the margins; and the
quantity that actually decides past-Johnson security sits in a third stratum that neither a
congruence nor an entropy inequality can see. Naming that stratum is what makes C1 a
structural conjecture rather than one more open problem, and it is why field design for list
and proximity is chart navigation plus arithmetic — never chart navigation alone.*
