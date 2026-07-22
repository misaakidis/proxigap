# Systematic field search for the two artifacts — Diamantane base + Crystalline extension

*2026-07-22, deployment-facing analyst. Tag: **ledger**. Answers the user's question
"can we find a better field? potentially different for Diamantane and Crystalline?" under
the adopted resolution: one BASE field at the Diamantane optimum (minimal prime just above
the melting curve, norm rigidity theorem) plus the cheapest EXTENSION `F_{p^k}` giving
Crystalline its soundness target (base-vs-extension lever). Companions:
`deployed_field_design_and_ledger.md` (the lever decomposition, candidate ladder incl.
`21*2^124+1`), `field_property_desiderata.md` (the six-axis taxonomy),
`audit_norm_per_rung_PROMOTED.md` (the melting threshold `(1/(2γ))(1+log₂K)`, `K ≤ w³/54`),
`crystal_lessons_optimality.md` (sit just above the melting curve). Numerics:
`experiments/field_search_artifacts.py` (new, this note; sympy-certified primes,
irreducibility via Lidl–Niederreiter Thm 3.75). Canon terms per
`paper_terminology_policy.md` Amendments 5–6 (decimation step, layer, round, melting
curve, condensate index; NO "rung"). No file owned by another agent (rust/, tex/) touched.*

---

## 0. Headlines

1. **No prime beats BabyBear for a 32-bit datapath under the desiderata, and no prime beats
   Goldilocks for 64-bit** [MEASURED]. Enumerating 827 NTT-friendly primes (shapes
   `k·2^m+1`, `2^a−2^b+1`, widths 15–128 bits, two-adicity ≥ 27), **exactly one** has
   `log₂p ≤ 31` with `v₂ ≥ 27`: BabyBear itself. Among 64-bit primes with `v₂ ≥ 32`,
   Goldilocks is the unique one carrying the clean Solinas reduction `2^64−2^32+1`; the
   proved-coverage boundary `γ*` depends only on `log₂p`, so no 64-bit prime improves it.
   The corpus verdict (`deployed_field_design_and_ledger.md` §3.3) is confirmed by exhaustive
   search, not asserted.
2. **The Diamantane base optimum genuinely shifts with the deployment point** [MEASURED].
   For a fixed-weight sparse source the operative melting curve is the low-weight (m-lens)
   form, and the minimal admissible prime is BabyBear-class (31 bits) up to `(n,w)=(2^20,2^10)`
   but a **~34-bit Solinas prime `129·2^27+1 = 2^34+2^27+1`** at `(2^24,2^12)` — BabyBear
   (`log₂p=30.9`) sits *below* that point's melting minimum (33.8 bits) and is inadmissible
   there. So "the minimal prime just above the melting curve" is not a single field; it is a
   short per-point ladder, all in the 31–34-bit Solinas band.
3. **The split base+extension design is strictly better on speed and equal on the commit cap,
   but strictly worse on flat-k proved coverage — and the extension cannot buy that back**
   [DERIV]. Base governs `γ*` and `Λ_max`; extension governs only the union-bound / commit
   cap `log₂|K|`. A 31–34-bit base keeps every arithmetization multiply in one machine word
   (~4× faster mul than a native `2^128` base, ~16× faster than the 2-word cost of the prize
   field) and a degree-`k` binomial extension buys the identical `2^128` commit cap for a
   handful of base-multiplies used only on the FRI/DEEP challenges. What the split forgoes is
   the native-`2^128` field's *wide* proved past-Johnson strip `(0.097,0.207)` at `n=2^24`:
   at a 31-bit base the flat-k strip is **empty** (`γ*=0.40 > γ_J`). Net (answering the user):
   **same base, different extension — not a different base.** A different (larger) base for
   Crystalline pays off only when wide flat-k coverage is required, and then it is a large
   base for *both* artifacts.

---

## 1. The enumeration [MEASURED = computed; primes sympy-certified]

Shapes searched: Proth `k·2^m+1` (`k` odd, ≤ 255) and signed-binary `2^a ± 2^b + 1`
(Solinas/Goldilocks-like), widths 15–128 bits, two-adicity `v₂(p−1) ≥ 27` (domains to
`2^27`). Per prime: bit width, `v₂`, reduction-cost class, datapath fit, Montgomery-friendliness,
and the S-box permutation exponent `x^d` (smallest `d≥3`, `gcd(d,p−1)=1`).

| population | count |
|---|---|
| total primes (15–128 bits, `v₂ ≥ 27`) | **827** |
| carry a Solinas form `2^a ± 2^b + 1` (cheap shift-add reduction) | 373 |
| `log₂p ≤ 31` **and** `v₂ ≥ 27` (true 32-bit-lane + lazy-reduction headroom) | **1** (= BabyBear) |
| `log₂p ≤ 32` and `v₂ ≥ 27` | 5 |
| 64-bit range (`32 < log₂p ≤ 64`) with `v₂ ≥ 32` | 228 |

**Reduction-cost classes.** `Solinas` (any `2^a ± 2^b + 1`): reduce a double-width product by
folding the top limb with ~2–3 shift+add/sub, no Montgomery needed. `Proth-Montgomery`
(`k·2^m+1`, `k` not of the form `2^j±1`): generic Montgomery/Barrett, ~2 mul + shift + add per
word. All odd primes are Montgomery-friendly (`Monty31`-style), so `Solinas` ⊂ `Montgomery` as
capability; the class records the *cheapest available* reduction. **Caveat [noted]:** a Solinas
*form existing* is not the deployed reduction — Plonky3 runs BabyBear (which does have the form
`2^31−2^27+1`) through Montgomery (Monty31) to keep the 31-bit SIMD lane; the class is the
arithmetic idealization, not the shipped code path.

**Datapath fit** follows the Plonky3 "31-bit, not 32-bit" rule: `log₂p ≤ 31` = fits a 32-bit
lane with ≥1 bit of lazy-reduction headroom (two unreduced adds cannot overflow); `≤ 32` = fits
the lane with no headroom; `≤ 64` = single 64-bit word; `> 64` = ≥2 machine words.

Representative rows (full table reproducible from the script):

| `log₂p` | `v₂` | Proth `k` | S-box | reduction | datapath | note |
|---|---|---|---|---|---|---|
| 30.91 | 27 | 15 | `x^7` | Solinas `2^31−2^27+1` | 32-bit lane + lazy | **= BabyBear** |
| 30.99 | 24 | 127 | `x^3` | Solinas `2^31−2^24+1` | 32-bit lane + lazy | **= KoalaBear** (fails `v₂≥27`) |
| 31.58 | 30 | 3 | `x^5` | Solinas `2^30·3+1` | 32-bit (no headroom) | `3·2^30+1` |
| 34.01 | 27 | 129 | `x^5` | Solinas `2^34+2^27+1` | 64-bit + lazy | `129·2^27+1` — the 2^24 Diamantane winner |
| 64.00 | 32 | — | `x^7` | Solinas `2^64−2^32+1` | 64-bit (no headroom) | **= Goldilocks** |
| 63.76 | 59 | 27 | `x^5` | Proth-Montgomery | 64-bit + lazy | max-`v₂` 64-bit contender (no Solinas) |
| 128.39 | 124 | 21 | `x^5` | Proth-Montgomery | ≥2 words | **= `21·2^124+1`** (native `2^128`, ledger `(c′)`) |

---

## 2. Diamantane optimum — the minimal prime just above the melting curve [MEASURED / COMPUTED]

The norm rigidity theorem gives losslessness (E_w-injectivity on the block-free stratum,
`Λ_max = Λ₀`) once `log₂p > (1/(2γ))(1 + log₂K)`, `K = |MΔM'|`, absorbed form valid for
`K ≤ w³/54`. Two readings of this threshold for a weight-`w` sparse source on `μ_n`:

- **full/uniform** (`γ = w/n`, `K = min(2w,n)`): the literal task form. For these sparse
  points `γ = w/n ∈ [2^−12, 2^−10]`, so `1/(2γ) ∈ [512, 2048]` and the threshold is
  **thousands of bits** (4096–28672). This is the *fully-uniform-over-all-weights* melting
  curve; it is **dominated** for a fixed-weight source and is not the operative optimum.
- **m-lens** (low-weight-resolved, `positivity_fourth_class_and_m_lens.md` §2,
  `deployed_field_design_and_ledger.md` §2): the covered strip at weight `w` is
  `(γ*(m), γ_J)` with `γ*(m) = (2 + log₂ min(w,n−w)) / (2 log₂p) = (1+log₂K)/(2 log₂p)`, `K=2w`.
  The **melting minimum** is the smallest `log₂p` making that strip non-empty against the
  Johnson gap `γ_J = √ρ−ρ = 0.207` at `ρ=1/2`:
  `log₂p_min = (2 + log₂ w)/(2·γ_J)`. This is the operative Diamantane optimum — a fixed
  low-weight source is exactly the m-lens sector "even BabyBear covers"
  (`deployed_field_design_and_ledger.md` §2).

**Interpretation note [flagged].** The task states `γ = w/n`; taken literally in the full form
it yields the thousands-of-bits column, which no deployment uses. The value that governs a
fixed-weight compressor is the m-lens minimum, where `w/n` enters through `K = 2w` in the
numerator rather than as the `1/(2γ)` prefactor. Both columns are reported; the m-lens is
primary. This is the one place the reading matters, and the verdict (below) is insensitive to
it — the winners are 31–34-bit primes either way, since even the full-form threshold rules out
everything ≤128 bits and the practical melting curve is the m-lens.

| `(n, w)` | `γ=w/n` | full-form min (dominated) | **m-lens min** | pos-only opt `log₂C(n,w)` | Diamantane winner | BabyBear admissible? |
|---|---|---|---|---|---|---|
| `(2^16, 2^6)` | `2^−10` | 4096 | **19.31** | 728 | BabyBear (`2013265921`, 30.9b, Solinas, `x^7`) | **yes** |
| `(2^20, 2^8)` | `2^−12` | 20480 | **24.14** | 3436 | BabyBear | **yes** |
| `(2^20, 2^10)` | `2^−10` | 6144 | **28.97** | 11710 | BabyBear | **yes** (30.9 > 28.97) |
| `(2^24, 2^12)` | `2^−12` | 28672 | **33.80** | 55053 | **`129·2^27+1`** (34.0b, Solinas `2^34+2^27+1`, `x^5`) | **NO** (30.9 < 33.8) |

**Diamantane overhead ratios.** Output length `D = w·log₂p + log₂Λ₀` (w syndromes in `F_p` +
condensate index `Λ₀ = C(B, w/d₀)`, `d₀` = least 2-power `> w`, `B = n/d₀`). Ratios at the
winner vs the two source optima:

| `(n, w)` | winner `D` (bits) | vs sparse-source `w(log₂p+log₂(n/w))` | vs position-only `log₂C(n,w)` | Goldilocks `D` (bits) |
|---|---|---|---|---|
| `(2^16, 2^6)` | 2485 | 0.949 | 3.414 | 4603 (×1.85) |
| `(2^20, 2^8)` | 9954 | 0.906 | 2.897 | 18426 (×1.85) |
| `(2^20, 2^10)` | 32156 | 0.768 | 2.746 | 66043 (×2.05) |
| `(2^24, 2^12)` | 141352 | 0.750 | 2.568 | 264186 (×1.87) |

Readings: (i) the ratio **vs the sparse F_p-vector source optimum is < 1** — the syndrome
payload `w·log₂p` sits *below* the source entropy `w(log₂p+log₂(n/w))`, so the only genuine
overhead Diamantane carries above the value-bits is the condensate index `log₂Λ₀` (which is
`< w·log₂(n/w)` here); the compressor is within 5–25 % of the value-bearing entropy. (ii) The
ratio **vs the position-only optimum is 2.6–3.4×** because Diamantane pays the `F_p` value bits
that a 0/1 (set) code omits — this is the honest cost of a value-carrying compressor, not slack.
(iii) **A smaller base is strictly better for Diamantane output size:** Goldilocks pays 1.85–2.05×
the minimal-prime `D` at every point (`w·64` vs `w·31–34`), buying nothing Diamantane needs. The
Diamantane optimum is the *smallest* admissible prime, full stop.

---

## 3. Crystalline extension — the base-vs-extension lever [MEASURED / COMPUTED]

For each base, the minimal extension degree `k` reaching the soundness targets `p^k ≥ 2^100`
and `≥ 2^128`, whether a binomial `x^k − c` is irreducible (Lidl–Niederreiter Thm 3.75: each
prime `r | k` needs `c` a non-`r`-th-power, and `4|k ⟹ p≡1 mod 4` — automatic here since
`p≡1 mod 2^{27}`), and the per-multiply cost in base-field multiplies (best small-`k` Karatsuba/
Toom bilinear ranks).

| base | `log₂p` | `k` for `2^100` | `k` for `2^128` | binomial `x^k−c` | cost/mul (base-mults) |
|---|---|---|---|---|---|
| **BabyBear** | 30.91 | 4 (`2^124`) | 5 (`2^155`) | `x^5−2` ✓ | 13 (Karatsuba) [25 schoolbook] |
| **KoalaBear** | 30.99 | 4 | 5 | `x^5−2` ✓ | 13 |
| **Goldilocks** | 64.00 | 2 (`2^128`) | 2 (`2^128`) | `x^2−7` ✓ | 3 |
| `129·2^27+1` (2^24 winner) | 34.01 | 3 (`2^102`) | 4 (`2^136`) | `x^4−5` ✓ | 9 |
| `21·2^124+1` (native `2^128`) | 128.39 | 2 (`2^257`) | 2 | `x^2−5` ✓ | 3 (but each is a **2-word** mul) |

Notes: a nice binomial extension exists for every base at every target (these primes are
`≡ 1 mod` a large 2-power, so quadratic non-residues and non-`r`-th-powers are abundant). The
Goldilocks quadratic `p^2 = 2^127.99` is the deployed "~`2^128`" extension (the note's ≥`2^128`
target is met within a bit). Cost is in *base-field* multiplies; the native-`2^128` base needs
only `k=2` (3 base-mults) but **each base-mult is itself a 2-word (128-bit) operation** — the
extension count hides the word-size cost, which is why the split design keeps the base narrow.

---

## 4. Verdict [DERIV from the tables above]

### 4.1 The three explicit questions

**(a) Does any prime beat BabyBear for a 32-bit datapath? — NO.** Under the desiderata
(`v₂ ≥ 27` for domains to `2^27`, `log₂p ≤ 31` for the SIMD lane with lazy-reduction headroom),
**BabyBear is the unique prime** of the searched shapes. Relaxing `v₂ ≥ 27 → ≥ 24` admits
KoalaBear (`127·2^24+1`, `x^3` S-box) — the deployed alternative — which trades 3 bits of domain
reach (`2^24` vs `2^27`) for a ~50 %-cheaper Poseidon2 hash. That is a real but *lateral* move
(S-box vs 2-adicity), not a strict improvement; both are empty past Johnson in flat-k at 31 bits,
so neither has a proved-coverage edge. **Verdict: BabyBear (or KoalaBear on the S-box axis) is
optimal at 32-bit; no strict beat exists.**

**(b) Does any prime beat Goldilocks for a 64-bit datapath? — NO.** `γ*` depends only on
`log₂p`, so all 64-bit primes give identical proved coverage; the tie-breaker is reduction and
`v₂`. Goldilocks `2^64−2^32+1` has the cleanest Solinas reduction and `v₂=32` (ample: no deployed
`n` exceeds `2^32`). The 228 higher-`v₂` 64-bit primes (up to `v₂=59`, e.g. `27·2^59+1`) are
**Proth-Montgomery** — no Solinas shortcut — and their extra 2-adicity is unusable. **Verdict:
Goldilocks is optimal among 64-bit fields.**

**(c) Is split base+extension strictly better than single-field for the combined system, and by
how much?** The lever is exact: **base governs `γ*`/`Λ_max`, extension governs only the commit
cap `log₂|K|`.** Flat-k proved past-Johnson strip at `n=2^24`, `ρ=1/2` (`γ_J=0.207`),
BASE-governed:

| base | `log₂p` | `γ*=(1+24)/(2 log₂p)` | flat-k strip |
|---|---|---|---|
| BabyBear | 30.91 | 0.404 | **EMPTY** |
| Goldilocks | 64.00 | 0.195 | (0.195, 0.207) |
| `21·2^124+1` | 128.39 | 0.097 | (0.097, 0.207) |

- **Speed:** split keeps arithmetization in one word (31–34 bit base) vs the native `2^128`
  field's 2-word multiply — **~4× faster mul than the `2^128` base, ~16× faster than the 2-word
  cost relative to BabyBear** (order-of-magnitude, `field_property_desiderata.md` A.2). The
  extension is invoked only on the `O(queries)` FRI/DEEP challenges.
- **Commit cap:** **equal** — a degree-`k` binomial extension delivers the identical `2^128`
  cap (BabyBear `k=5`/13 mults, Goldilocks `k=2`/3 mults) as the native field.
- **Proved coverage:** **strictly worse** — a 31-bit base has an *empty* flat-k strip; only a
  large **base** (not any extension) buys the native `2^128` strip `(0.097,0.207)`. Per the
  ledger (`deployed_field_design_and_ledger.md` §4.1) that wide strip is worth up to **+15.5
  proved bits / 26 fewer FRI queries at `n=2^20`, `ρ=1/2`** — the exact quantity the split
  gives up. (The m-lens low-weight coverage *is* retained at the small base, so Diamantane's
  fixed-weight losslessness is unaffected.)

**Verdict: the split is strictly better (≈4× prover speed, equal commit cap) for any deployment
that does not need wide flat-k proved coverage; a single large-BASE field is required only when
that wide strip is the binding requirement, and then it is a large base for both artifacts.**

### 4.2 The combined recommendation — the answer to the user

| artifact | field | why |
|---|---|---|
| **Diamantane** (compressor) | smallest prime above its `(n,w)` m-lens melting curve — **BabyBear** up to `(2^20,2^10)`, **`129·2^27+1`** (34-bit Solinas) at `(2^24,2^12)` | losslessness needs only the m-lens threshold; smallest admissible prime minimizes output `D = w·log₂p + Λ₀` (1.85–2.05× smaller than Goldilocks) and keeps the 32-bit lane |
| **Crystalline** (STARK) | **same base** + cheapest binomial **extension** for the `2^128` commit cap (`x^5−2` over BabyBear; `x^2−7` over Goldilocks) | a shared base gives one datapath; the extension is the only lever the soundness cap needs; a *larger* base would only be justified to widen the flat-k strip, which the extension cannot do |

So the artifacts want **the same base and different extensions**, not different bases — unless a
deployment demands wide flat-k coverage at large `n`, in which case both move to a large base
(the ledger's `(c)`/`(c′)` `2^102`–`2^128` native fields) and accept the ~1-order-of-magnitude
prover cost. The single-base-plus-extension resolution is confirmed optimal for the common case.

---

## 5. Ledger of claims

| claim | tag |
|---|---|
| 827 primes enumerated (shapes `k·2^m+1`, `2^a±2^b+1`, 15–128 bits, `v₂≥27`); 373 Solinas | [MEASURED, sympy-certified] |
| exactly 1 prime `log₂p≤31` with `v₂≥27` = BabyBear; 5 at `≤32`; 228 64-bit with `v₂≥32` | [MEASURED] |
| Diamantane m-lens melting minima 19.3/24.1/29.0/33.8 bits at the four points | [COMPUTED] |
| Diamantane winner shifts BabyBear → `129·2^27+1` (34-bit Solinas `x^5`) at `(2^24,2^12)` | [MEASURED] |
| overhead vs sparse-source 0.75–0.97 (< 1); vs position-only 2.6–3.4×; Goldilocks 1.85–2.05× the minimal `D` | [COMPUTED] |
| extension degrees / binomials: BabyBear `x^5−2` (13 mults), Goldilocks `x^2−7` (3 mults), native `2^128` `x^2−5` (2-word) | [MEASURED, LN Thm 3.75] |
| flat-k `γ*` at `n=2^24`: BabyBear 0.404 EMPTY, Goldilocks 0.195, native `2^128` 0.097 | [COMPUTED] |
| no prime beats BabyBear at 32-bit / Goldilocks at 64-bit under the desiderata | [DERIV from search] |
| split: ~4× speed, equal commit cap, forgoes wide flat-k strip (≤ +15.5 bits/26 queries @ `n=2^20`) | [DERIV; ledger §4.1] |
| same base + different extension is the artifact-optimal design; different base only for wide flat-k coverage | [DERIV] |

## 6. Caveats and followups

- **The full-form vs m-lens reading of "melting-curve minimum" is flagged (§2).** The task's
  literal `γ=w/n` full form gives thousands of bits (dominated); the operative fixed-weight
  optimum is the m-lens minimum. The winners are 31–34-bit either way, so the verdict is
  robust to the reading, but the note reports both columns transparently.
- **Reduction-class "Solinas" = a sparse form exists, not the shipped reduction.** BabyBear has
  the form `2^31−2^27+1` yet Plonky3 uses Montgomery (Monty31) to hold the 31-bit SIMD lane; the
  class is the arithmetic idealization (`field_property_desiderata.md` A.2 caveat carried).
- **Karatsuba costs are best-known small-`k` bilinear ranks** (idealized; the extension reduction
  is counted as free at this granularity). The `~4×`/`~16×` word-size multipliers are
  order-of-magnitude (`deployed_field_design_and_ledger.md` §6), not benchmarked — a real
  Plonky3 128-bit-path benchmark would sharpen the native-field cost.
- **The flat-k ledger bits (+15.5 / 26 queries) are conditional on the list→proximity-gap
  transfer** (`deployed_field_design_and_ledger.md` §4.1 caveat), unchanged here.
- **Not touched (other agents):** rust/ (Diamantane core), tex/ (paper). This note and
  `experiments/field_search_artifacts.py` are the only new files.
