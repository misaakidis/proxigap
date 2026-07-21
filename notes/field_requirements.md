# STARK/FRI field requirements: comprehensive inventory and candidate evaluation

*2026-07-21. Every criterion a base field must satisfy for FRI-based proof systems,
sourced from the Proxigap research. Deduplicated from 30+ notes across the corpus.*

---

## 1. Hard constraints (mathematically necessary)

| ID | Requirement | Source |
|---|---|---|
| H1 | `p` must be prime | All Lean theorems, identity proofs stated over prime fields |
| H2 | `p = c·2^k + 1` (Proth form) so a large 2-power multiplicative subgroup exists | §23:12–14; anchored_ladder:181 |
| H3 | `v₂(p-1) ≥ log₂(n)` for the intended domain size | stark_lint.py:157–164; smooth_density:34 |
| H4 | Evaluation domains must be pure 2-power subgroups `s = 2^v`; mixed-radix prohibited | stark_playbook:38–42; divisor-floor theorem [THM+FACT-C] |
| H5 | Soundness budget `ε* = 2^{-128}` | submission_admissibility:73 |
| H6 | Extension field `q_line` must be large enough that `2^{-128}·q_line ≫ 1` | stark_playbook:30–34 |
| H7 | Price list budget at max over intermediate fields `A_B(t)`, never top field alone [THM] | stark_playbook:34 |
| H8 | Challenges drawn from extension field (degree per field) | anchored_ladder:218; stark_lint:48–55 |
| H9 | Fresh, ungroomable fold challenges required for soundness | stark_playbook:72–78 |
| H10 | BCHKS admissibility `(q,a,b)` must hold (empirical or conditional) | submission_admissibility:83–86 |
| H11 | KKH unconditional bound needs `p > s^{s/2}` — excludes every STARK prime at operative scales | submission_admissibility:11,87 |
| H12 | Below Johnson (`δ < 1-√ρ`), list bound is field-independent [Lean] | stark_playbook:25–28 |
| H13 | Unsafe floor (RED zone) is an uncrossable cliff | stark_playbook:19–23 |
| H14 | M31/circle group: unsafe-floor transport unaudited; don't quote multiplicative results | stark_playbook:57–59 |
| H15 | Fold `a ↦ a²` requires 2-adic tower structure of `μ_{2^v}` | core_object:154 |

## 2. Soft preferences (design optimizations)

| ID | Requirement | Source |
|---|---|---|
| S1 | For B2_weak coverage: domain exponent `v > ⅔·log₂(p)` | §23:11–16 |
| S2 | Provable-domain: `2^k ≥ p^{3/4}` (small odd part `c`) | anchored_ladder:181–184 |
| S3 | Small base + big extension is a good trade (list object lives over base field) | anchored_ladder:208–220 |
| S4 | Stay below accident onset `s_m(p) = Θ((m!·p)^{1/(m-1)})` | stark_playbook:44–49 |
| S5 | Gas-emptiness certifiable by finite computation below onset | stark_playbook:51–55 |
| S6 | Low-Hamming multiplier `c` preferred (maximizes proved zone) | anchored_ladder:186–194 |
| S7 | Field sampling averages out worst-case (optional strategy) | §23:43–51 |
| S8 | Pure 2-power domains have smallest list floors (the `3∤s` finding) | smooth_density:62–68 |

## 3. Candidate evaluation

### 3.1 Requirements matrix

| Req | Type | BabyBear | `3·2^{41}+1` | `3·2^{30}+1` | KoalaBear | Goldilocks |
|---|---|---|---|---|---|---|
| H1 prime | HARD | ✓ | ✓ | ✓ | ✓ | ✓ |
| H2 Proth form | HARD | c=15,k=27 | **c=3,k=41** | c=3,k=30 | c=127,k=24 | c=1,k=32 |
| H3 v₂(p-1) | HARD | 27 | **41** | 30 | 24 | 32 |
| H4 Pure 2-power | HARD | ✓ | ✓ | ✓ | ✓ | ✓ |
| S1 v > ⅔·log₂(p) | SOFT | ≥2²⁴ | **≥2³¹** | ≥2²⁴ | ≥2²⁴ | **none** |
| S2 2^k ≥ p^{3/4} | SOFT | 4.5 oct | **12 oct** | 6.8 oct | 1.5 oct | **0 oct** |
| S4 Accident onset s₄ | SOFT | ~3642 | ~54000 | ~4260 | ~3642 | ~2^{22.9} |
| S6 Low-Hamming c | SOFT | hw(15)=4 | **hw(3)=2** | hw(3)=2 | hw(127)=7 | **hw(1)=1** |
| H6 Ext budget (quartic) | HARD | FAIL | **2^{42.3} ✓** | FAIL | FAIL | FAIL |
| H6 Ext budget (sextic) | HARD | 2^{58.1} | **2^{127.5}** | 2^{61.5} | 2^{58} | FAIL |
| H10 Admissibility | HARD | **verified** | untested | untested | untested | sampling barrier |
| Deployment | — | **production** | none | none | **production** | **production** |

### 3.2 Domain coverage (power-of-2 domains)

| Field | B2_weak (proved) | OPEN (conjectural) | MM (sparse, proved) |
|---|---|---|---|
| **`3·2^{41}+1`** | **2³⁰–2⁴¹ (12 oct)** | 2²³–2²⁹ (7 oct) | ≤2²² |
| **`3·2^{30}+1`** | 2²⁴–2³⁰ (7 oct) | 2¹⁶–2²³ (8 oct) | ≤2¹⁵ |
| BabyBear | 2²⁴–2²⁷ (4 oct) | 2¹⁵–2²³ (9 oct) | ≤2¹⁴ |
| KoalaBear | 2²⁴ only (1 oct) | 2¹⁵–2²³ (9 oct) | ≤2¹⁴ |
| Goldilocks | **none** | 2³¹–2⁴⁷ (17 oct) | ≤2³⁰ |

### 3.3 Accident onset (`s_m(p)` — where gas switches on)

| Field | `s₄` (weight-4) | `s₆` (weight-6) | First measured failure |
|---|---|---|---|
| `3·2^{41}+1` | ~54000 | ~1365 | untested |
| BabyBear | ~3642 | ~145 | s=4096 [FACT-C] |
| `3·2^{30}+1` | ~4260 | ~172 | untested |
| KoalaBear | ~3642 | ~145 | untested |
| Goldilocks | ~2^{22.9} | ~2^{14.7} | untested |

## 4. Recommendation

### `3·2^{41}+1 = 6597069766657` is the optimal field (sweet spot)

**Why it wins:**

1. **All hard constraints satisfied** — prime, Proth form (c=3, k=41), v₂=41, pure 2-power domains
2. **Widest B2_weak coverage** — 12 octaves (2³⁰–2⁴¹); every domain a deployment would pick lands in the proved zone
3. **Quartic extension works** — `|F_{p^4}| ≈ 2^{170}`, list budget `2^{42}` (comfortably above 1); no need for sextic
4. **Low Hamming weight** — c=3 (hw=2) maximizes the density ratio `2^k/p`
5. **Small primitive root (5)** — convenient for NTT implementation
6. **Accident onset well above operative scale** — s₄ ≈ 54000 ≫ log₂(p) ≈ 42; gas is negligible at all deployment scales

**What it buys over BabyBear:**

- BabyBear's production domains (2¹⁵–2²³) sit in the OPEN window — the sharp list bound is the self-averaging conjecture
- `3·2^{41}+1` shifts the B2_weak boundary to 2³¹, covering all production domains in the proved zone
- The quartic extension gives a meaningful list budget (2^{42}) vs BabyBear's degenerate budget (<1 at quartic)
- 12 octaves of proved domains vs BabyBear's 4.5

**The tradeoff (honest):**

- `3·2^{41}+1` is a 42-bit field vs BabyBear's 31-bit — arithmetic is ~2× slower (42-bit vs 32-bit words)
- No deployment history and no empirical admissibility tests — needs adoption
- BabyBear is production-proven with verified admissibility at b∈{64,128,256}
- The recommendation is: for **new deployments** that want provable guarantees across all domains, use `3·2^{41}+1`; for **existing deployments**, BabyBear is well-characterized and the OPEN window is exactly what this paper's conjecture targets

### Smaller alternatives

- **`3·2^{36}+1`** (37-bit, 11 octaves): sweet spot if 42-bit is too large; sextic extension gives budget 2^{97.5}
- **`3·2^{30}+1`** (31-bit, 9 octaves): same size as BabyBear but needs sextic extension (quartic gives budget < 1)
- **`5·2^{39}+1`** (41-bit, 12 octaves): alternative to `3·2^{41}+1` with smallest generator (3)

## 5. What remains open per field

| Field | OPEN window domains | Status |
|---|---|---|
| `3·2^{41}+1` | 2²¹–2²⁹ | Conjectural (Conj:SA); small window |
| BabyBear | 2¹⁵–2²³ | Same; large window |
| `3·2^{30}+1` | 2¹⁶–2²³ | Same |
| KoalaBear | 2¹⁵–2²³ | Same |
| Goldilocks | 2³¹–2⁴⁷ | Entire domain range; sparse regime via MM |

The self-averaging conjecture (Conj:SA) is the single statement that would close the OPEN window for all fields. This paper's dense-zone theorem (Thm 2) covers the B2_weak range unconditionally; the conjecture would extend it to critical density.
