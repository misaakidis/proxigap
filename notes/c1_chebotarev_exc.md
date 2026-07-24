# Chebotarev §1 — Exc as Frobenius / relative-norm vanishing

*2026-07-24. Inspiration menu item 1. Parents: `c1_inspiration_menu.md` §1,
`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`,
`variance_of_excess.md`, Part I Conj:SA. Script: `experiments/c1_chebotarev_probe.py`.*

---

## 0. Verdict

Individual accident classes are **cross-prime sparse** (`max_hits = 1`).
Hot packages are **Aut-orbits of one (rarely two) monoprime Norm type(s)**
`N(α)=2^a·p` (§6). Carrying-ready types are rare and almost all have
`odd_part < n²` (§7) — window hits are a thin tail. `Var_p[Exc]` / Conj:SA
reduce to a **tail bound** on that window event (plus orbit-mass control),
not pair-correlation of many independent splitters.

---

## 1. Formal object (already banked; restated for Conj:SA)

For `n=2^v`, `p≡1 mod n`, `ζ∈𝔽_p` of order `n`, a non-diagonal carrying
collision is a pair of exponent multisets `ms ≠ ms'` with

```text
Σ_{k∈ms} ζ^k = Σ_{k∈ms'} ζ^k ,   Σ_{k∈ms} ζ^{2k} = Σ_{k∈ms'} ζ^{2k}
```

in `𝔽_p`. Equivalently the cyclotomic integer

```text
α = Σ_{k∈ms} ζ^k − Σ_{k∈ms'} ζ^k ∈ ℤ[ζ_n]
```

satisfies `α ≡ 0` and its once-fold `N(α)` (relative norm
`ℚ(ζ_n)/ℚ(ζ_{n/2})`) also vanishes mod `𝔭|p` — the two power-sum conditions
are two consecutive rungs of the relative-norm tower
(`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`).

So `Exc(p)>0` is a **divisibility / Frobenius** event for a family of nonzero
`α`'s. Each fixed `α` divides only `O(log |Norm(α)| / log p)` primes
(Chebotarev / divisor bound). Annealed `Ē ≍ n²` is the union of these sparse
events; quenched Conj:SA needs control of how they cluster at a single `p`.

**Orbit identity [THM, banked]:** `Exc(p) = n · K_orb(p)` with `K_orb` the
number of free scaling orbits (`variance_of_excess.md`). The probe below
counts **scale-normalized `(Σ,Σ²)`-fiber classes** (`K_class`), an Aut-invariant
label of collision type — related to but not identical to `K_orb`
(`Exc/n` vs `K_class` differ; both concentrate on the same hot primes).

---

## 2. Var double-sum program

Write (schematically) `Exc(p) = Σ_α 1_{𝔭|α}` over a finite family of cyclotomic
`α` (one per Aut-orbit of carrying collisions). Then

```text
Var_p[Exc] = Σ_α Var(1_{𝔭|α}) + Σ_{α≠α'} Cov(1_{𝔭|α}, 1_{𝔭|α'})
```

- **Diagonal** ≈ annealed mean (each rare indicator has `𝔼 ≈ dens(α)`).
- **Off-diagonal** = joint-splitting densities `δ(α,α') = dens{p : 𝔭|α and 𝔭|α'}`.
  Independence would give `δ = dens(α)dens(α')` and `relvar → 0` as `#α → ∞`.
  Measured `relvar = Θ(1)` (parity-oscillating) forces **positive joint densities**
  — many `α` share Frobenius classes.

Under GRH / effective Chebotarev with conductor growing in `n` this is in
principle a sieve program (Lagarias–Odlyzko; Kowalski large sieve for Frobenius).
That is exactly Part I's "family grows with conductor" wall, now in Galois
language.

---

## 3. Emp probe (`c1_chebotarev_probe.py`)

Label each carrying `(Σ,Σ²)`-fiber by the lex-min Aut-orbit of its exponent
multiset frozenset (`scale_normalize` under `(ℤ/nℤ)^×`). Across even-spread
primes in `[n²,4n²]`:

| `n` | `#p` | hit-rate `K>0` | `E[K_class]` | `#classes` | **max cross-hits** | 80% mass on |
|---|---|---|---|---|---|---|
| 16 | 15/15 | 0.13 | 1.60 | 24 | **1** | 2/15 primes |
| 32 | 23/23 | 0.39 | 13.91 | 320 | **1** | 7/23 primes |
| 64 | 30/49 | 0.37 | 67.20 | 2016 | **1** | 5/30 primes |

Hot examples: `(16,337)` has `K_class=16`, `Exc=576`; `(32,1217)` has
`K_class=64`, `Exc=4608`; `(64,7937)` has `K_class=1088`, `Exc=73728`.

**Reading.**

1. **Cross-prime sparsity [EMP]:** no labeled class hits two primes in the
   window. Pairwise `P(A∧B)/(P(A)P(B))` across primes is unmeasurable here —
   there are no frequent classes. Matches the Chebotarev sparse-family shape
   for each individual `α`.
2. **Within-prime clustering [EMP]:** overdispersion is carried by a few hot
   primes where dozens–thousands of classes fire together. This is the Cov
   term: joint vanishing of many `α` at one `𝔭`.
3. **Consequence for Conj:SA path (B):** proving `relvar→0` needs a bound on
   *simultaneous* splitting (how large a package of `α`'s can share a common
   Frobenius), not a better union bound on individuals. The annealed scale is
   already explained by sparsity; the quenched obstruction is the package size
   at hot primes.

---

## 4. What this does / does not buy

**Buys.** Clean Galois restatement of the Var wall; emp separation of
cross-prime sparsity vs within-prime package size; confirms menu §1's sparse
Exc mechanism at the level of Aut-labels; points the sieve at joint densities.

**Does not buy.** No bound on package size; no GRH-conditional theorem; the
relative-norm tower still bottoms at Kambiré's resultant (circular for a
*fixed*-`p` count). Exact norm identities explain *mechanism*, not
*magnitude*.

---

## 5. Next (still §1, or fork)

1. ~~Replace Aut-labels by fixed char-0 `α`~~ → done, §6.
2. ~~Classify hot primes~~ → done, §6.
3. ~~Law of `odd_part(N(α))`~~ → done, §7.
4. Parallel fork: menu §2 amplifier — started (`c1_amplifier_maxP.md`);
   μ_n dead, `F_p^*` live.
5. Still open: prove fold sieve / window-odd count (§8.2); IS weights for log-removal.

---

## 6. Char-0 Norm types — packages are monoprime Aut-orbits [EMP]

Script: `experiments/c1_chebotarev_char0_census.py` (+ `c1_chebotarev_char0_lib.py`).
For each carrying pair at a window prime, build `f_D`, compute
`N(α)=Res(Φ_n,f_D)`, classify the doubled digit vector
(`auto2` / `fold_char0` with `Nb≡0` / `both`).

### 6.1 Census (even-spread `[n²,4n²]`)

**`n=16`:** only two hot primes; each is a **single** Norm type:

| `p` | `|N(α)|` | kind | Aut-reps | `odd_part` |
|---|---|---|---|---|
| 257 | `2^8·257` | `auto2` | 8 | `=p` |
| 337 | `2^5·337` | `fold_char0` | 16 | `=p` |

**`n=32`:** nine hot primes; typically **one** Norm type per prime
(1217 has two types, both with odd part `1217`):

| `p` | `|N(α)|` (sample) | kind | monoprime? |
|---|---|---|---|
| 1217 | `2^2·1217`, `2^{10}·1217` | both / fold_char0 | yes |
| 1249 | `2^{10}·1249` | fold_char0 | yes |
| 2017 | `2^9·97·2017` | fold_char0 | **no** (extra 97) |
| 2113 | `2^3·2113` | both | yes |
| 2273…4001 | `2^9·p` | fold_char0 | yes |

Across the whole window: **no Norm-type hits two distinct primes**.
Tautological once `N=2^a·p` (or `2^a·97·p`): the only Conj-window host is `p`.

### 6.2 Reading — revises the Var picture

The §3 “many `α` share a Frobenius” package is **not** independent joint
splitting. It is:

> **one** (rarely two) cyclotomic integer(s) whose Norm is essentially
> `2^a · p`, plus the full Aut-orbit of carrying pairs realizing that type.

So `K_class(p) ≈ |Aut-orbit(α_*)|` when `p = odd_part(N(α_*))`, else `0`.
Overdispersion = heavy-tailed orbit sizes on rare monoprime hits, not
Cov of many independent indicators.

The Var double sum collapses toward:

```text
Var_p[Exc] ≈ Var_p[ n · |Orb(α_*)| · 1_{p | N(α_*)} ]
```

over a sparse list of char-0 types `α_*`. Joint densities between *distinct*
types are empirically ~0 in the window (never co-host). The open arithmetic
question is the **law of `odd_part(N(α))` and `|Orb(α)|`** as `α` runs over
excess-capable digit vectors — when the odd part lands in `[n²,4n²]`.

Exception `p=2017` (`N=2^9·97·2017`) shows the odd part need not be pure
monoprime; still one type, one host.

### 6.3 Status (superseded detail in §7)

| claim | tag |
|---|---|
| Exc ↔ relative-norm / Frobenius | [THM] banked |
| Aut-labels cross-prime sparse | [EMP] §3 |
| hot package = monoprime Norm Aut-orbit | [EMP] §6 |
| distinct types co-hit in window | [EMP] never (n=16,32) |
| law of `odd_part(N(α))` | [EMP] §7 |
| Conj:SA bound from odd-part tails | [OPEN] |

---

## 7. Law of `odd_part(N(α))` [EMP]

Script: `experiments/c1_chebotarev_oddpart.py`.
Universe = Aut-orbit reps of pairs of distinct 3-multisets with `N(α)≠0`.
**Carrying-ready** = monoprime `odd_part(N)` and fold OK
(`auto2` / `fold_char0`, or `both` with that prime also dividing `N(β)`).
A window prime `p` is predicted hot iff ∃ type with `p|N(α)` and fold OK
(covers multi-odd such as `97·2017`).

### 7.1 Full census `n=16` (43 222 Aut-reps)

| quantity | value |
|---|---|
| kinds | both 98.2%, auto2 1.0%, fold_char0 0.8% |
| monoprime odd (no fold filter) | 51% |
| **carrying-ready** | **4.20%** |
| carrying-ready with odd in `[n²,4n²]` | **24 reps (0.055% of all)** |
| window types | `257: auto2 2^8·257` (8 reps); `337: fold_char0 2^5·337` (16) |
| `odd/n²` among carrying-ready | med `0.07`; **98.7% below `n²`**; 1.3% in window; **0% above `4n²`** |
| Exc>0 prediction | **TP=2 FP=0 FN=0 TN=13** (exact on 15 window primes) |

Raw monoprime (ignoring fold) puts 25% of odds in the window — almost all
false; the fold filter is the load-bearing sieve.

### 7.2 Random sample `n=32` (20 000 Aut-reps)

| quantity | value |
|---|---|
| carrying-ready | 1.29% |
| of those, odd in window | 4.2% of ready (`≈0.055%` of all — same order as n=16) |
| `odd/n²` among ready | med `0.09`; 95% `<1`; 4% in `[1,4]`; 0.4% `>4` |

Lex-prefix samples miss many `fold_char0` hot types (FN on prediction);
use full enum or collision-first census (§6) for hit lists. Location law is
stable under random sampling.

### 7.3 Reading for Conj:SA

1. **Rarity:** only ~1–4% of Aut-reps are carrying-ready; ~95–99% of those
   have `odd_part < n²` (below the Conj window). Window hits are a thin tail.
2. **Exact detector (n=16):** `p` hot ⇔ ∃ carrying type with `p|N(α)` and fold
   OK. Quenched Exc is the orbit mass of that thin set.
3. **Annealed scale** is then
   `#types · P(ready) · P(odd∈[n²,4n²]|ready) · 𝔼[Exc|hit]`,
   matching sparse monoprime packages.
4. **Proof target:** bound `P(odd_part(N(α))∈[n²,4n²] and fold OK)` by
   `O(1/n)` or better (archimedean size of `N` vs Chebotarev); Conj:SA
   follows if orbit masses are `O(n²)` on that event.
5. **Caveat:** `Exc/(n·K_class)` calibrates to `{9/8, 9/4}` on hot primes
   (§8); hit detection is exact, magnitude is a constant multiple of `K_class`.

---

## 8. Calibration + proof-attack shape

### 8.1 `Exc` vs `K_class` [EMP]

All tested hot fibres have size 2. With `K = #carrying classes = #Aut-reps`:

| `n` | `p` | kind(s) | `Exc/n` | `K` | `Exc/(n K)` |
|---|---|---|---|---|---|
| 16 | 257 | auto2 | 9 | 8 | **9/8** |
| 16 | 337 | fold_char0 | 36 | 16 | **9/4** |
| 32 | 1217 | both+fold_char0 | 144 | 64 | **9/4** |
| 32 | 2017 | fold_char0 | 36 | 32 | **9/8** |

So `Exc = c·n·K` with `c∈{9/8,9/4}` (not always the free-orbit `c=1` of the
raw orbit lemma’s labelling — bookkeeping mismatch between class count and
`K_orb`, constant-bounded). For Conj:SA, `Exc≪n³` ⇔ `K≪n²` on every window
`p`.

### 8.2 Proof target (non-circular direction)

**Want:** `#{α Aut-rep : fold OK and odd_part(N(α))∈[n²,4n²]} ≪ n`
(emp ≈ `0.00055·#reps`, and `#reps≍n^6`, so ≪`n` is plausible).

Then hot primes ≤ that count (monoprime), each with `K≪n` (emp `K≤n` at
n=16, `K≤2n` at n=32), hence `Exc≪n·n·n = n³`.

**Usmmas to prove:**

1. **Archimedean.** For 6-sparse `f_D`, `|N(f_D)| ≤ H^{φ(n)/2}` with
   `H=O(1)` ⇒ `log|N| ≪ n`. Limits how large `odd_part` can be, not whether
   it lands in `[n²,4n²]`.
2. **Fold sieve.** `P(fold OK | odd monoprime ∈ window) ≪ 1/n` or better —
   the emp gap between 25% raw monoprime-in-window and 1.3% carrying-ready.
   This is the load-bearing step; likely a second independent Norm condition
   (`p|N(β)` for `both`) of density `1/p≍1/n²`.
3. **One type per odd.** Emp: ≤2 Norm types per hot `p`. Needs: the fibre
   of `Res(Φ_n,·)` at value `±2^a p` is Aut-small.

**Circularity guard.** Counting `#{p:p|N(α)}` for fixed `α` is easy
(Chebotarev); counting `#{α:p|N(α)}` for fixed `p` **is** the excess. The
route above avoids that by bounding the **char-0 set** of `α` whose
`odd_part` falls in the window (archimedean + fold), then pushing forward
to primes — dual to the Kambiré resultant direction, but restricted to the
fold-OK thin set.

### 8.3 Status

| item | tag |
|---|---|
| `Exc/(nK)∈{9/8,9/4}` | [EMP] |
| fold sieve as SA engine | [EMP] §7; proof [OPEN] |
| window-odd char-0 count `≪n` | [OPEN] proof target |
| menu §2 `F_p^*` amplifier | [EMP] live — `c1_amplifier_maxP.md` |

Status: **§1 empirically closed; proof = fold sieve + window-odd count;
§2 corrected symmetry (`F_p^*` not `μ_n`).**

---

## 9. Fold sieve attack (detail in `c1_fold_sieve.md`)

Formal lemmas + per-`q` tables: `notes/c1_fold_sieve.md`,
`experiments/c1_fold_sieve.py`.

**Sharpening since §8.2:**

- Fold OK trichotomy proved char-0: `auto2` / `fold_char0` automatic;
  `both` ⟺ need `q|N(β)` when `q=odd_part(Nα)`.
- **`n=16` full:** among 5 432 window-monoprime reps, only **24** fold OK;
  **5 408** blocked, all `both` with **`q∤Nβ` (exact 0/5408)**.
- Compression factor `P(ready|win mono) ≈ 0.0044` (~230×); stable
  `P(ready|all) ≈ 5.5×10⁻⁴` at `n=32` sample.
- **Conditional Conj:SA:** `W(n):=#window-ready ≪ n` + hot orbit mass `≪ n`
  ⇒ `Exc≪n³` via `Exc/(nK)∈{9/8,9/4}`.

| item | tag |
|---|---|
| fold OK ⟺ `q|Nβ` on `both` | [THM] |
| `n=16` exact `both` rejection | [EMP] |
| `W(n)≪n` | [OPEN] |
