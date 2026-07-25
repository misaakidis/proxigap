# W_both census at n=32 — full Aut-rep sweep

*2026-07-24. Parent: `c1_fold_sieve.md` §2.1, §8. Script:
`experiments/c1_wboth_census.py` (re-run: `python3 c1_wboth_census.py 5`).*

---

## 0. Executive summary

Full census of **1 148 533** Aut-reps at `n=32` (27 min wall time).

| quantity | value |
|---|---|
| `#Aut-reps` | 1 148 533 |
| window-monoprime `q∈[1024,4096]` | 117 728 (10.25%) |
| `kind=both` in window | 117 504 |
| **`q\|Nβ` among window-both** | **384 / 117 504 = 0.3268%** |
| mean `1/q` over 23 window primes hit | 0.000465 |
| **ratio emp / naive `1/q`** | **7.0×** |
| **`W(32)`** | **608** |
| `W_auto(32)` | 224 (all `fold_char0`) |
| **`W_both(32)`** | **384** (all `both`, 4 Norm types) |
| `P(ready \| win mono)` | 0.516% |
| `P(ready \| all)` | 5.29×10⁻⁴ |

**Verdict on target §2.1:** `P(q|Nβ | both, q in window) ≈ 0.33%` is **≪ 1**
(not ≪ `1/q` unconditionally — ratio ~7× naive mean `1/q`). However, hits
occur at only **4 / 23** window primes; on those primes the per-`q` rate is
`64–128 / ~8000–12000 ≈ 0.8–1.3%` vs `1/q ≈ 0.05–0.08%` (10–20×). The
fold sieve still rejects **99.48%** of window-monoprime reps.

---

## 1. Window-ready `both` types (complete list)

Four distinct `(q, |Nα|, |Nβ|)` packages; each is a single Aut-orbit of size 16.

| `q` | `\|Nα\|` | `\|Nβ\|` | `gcd(q,Nβ)` | `#reps` | hot? |
|---|---|---|---|---|---|
| 1217 | `2²·1217` | `2⁴·1217²` | 1217 | 128 | yes (char0 census) |
| 1249 | `2²·1249` | `2⁴·1249²` | 1249 | 64 | no (fold_char0 only in collision census) |
| 1409 | `2·1409` | `2²·1409²` | 1409 | 64 | no |
| 2113 | `2³·2113` | `2⁶·2113²` | 2113 | 128 | yes (char0 census) |

**Structural pattern [EMP → identity]:** whenever `q|Nβ`, we have
`|Nβ| = |Nα|²` exactly (hence `q²|Nβ` when `Nα=2^a q`). See
`notes/c1_square_link.md` Lemma G.

Sample at `q=1217`: char0 collision census finds `|Nα|=4868=2²·1217 kind=both`
at hot prime 1217; full sweep confirms 128 Aut-reps (8× the 16-pair collision
slice) all with `|Nβ|=2⁴·1217²`.

### 1.1 Closed forms [THM/EMP]

Reduce digit vectors via `ζ₁₆ = −1` (fold support into `[0,16)`). Each package
is the Aut-orbit of a **4-sparse** cyclotomic integer; each `q` also arises as a
**pure** Norm `N(β)=q`:

| `q` | `|Nα|` | package template | pure atom `N(β)=q` |
|---:|---|---|---|
| 1217 | `2²·1217` | `1+ζ+ζ²−ζ⁹` | `1+ζ−ζ³+ζ⁵−ζ⁷` |
| 1249 | `2²·1249` | `1+ζ+ζ³+ζ⁸` | `1−ζ+ζ²+ζ⁴+ζ⁶` |
| 1409 | `2·1409` | `1+ζ−ζ²+ζ⁶` | `1+ζ+ζ²+ζ⁴+ζ⁵` |
| 2113 | `2³·2113` | `1+ζ+ζ²−ζ³` | `1−ζ−ζ³−ζ⁵−ζ⁹` |

Algebraic factorizations (same Norms):

```text
1+ζ+ζ²−ζ⁹     = −(1+ζ²)·(−1−ζ+ζ³−ζ⁵+ζ⁷)     →  N = 4 · 1217
1+ζ+ζ³+ζ⁸     = (1+ζ)·(1+ζ³−ζ⁴+ζ⁵−ζ⁶+ζ⁷)     →  N = 2 · (2·1249)
1+ζ+ζ²−ζ³−ζ⁷−ζ⁸ = −(1−ζ)(1+ζ+ζ²)(1+ζ+ζ²+ζ⁴+ζ⁵)
                  (unit · 2 · 1409; 4-sparse form above is cleaner)
```

So `W_both(32)` is not a diffuse 0.33% lottery — it is **four explicit
cyclotomic Norm atoms** whose odd parts land in the carrying window. Same shape
as Lemma F / Lemma I at `n=16`.

Verify: `python3 experiments/c1_wboth_census.py --verify-forms`.

---

## 2. Per-window-prime table

23 odd primes in `[1024,4096]`. Only 4 have any `q|Nβ` hit.

| `q` | `#mono` | `#ready` | `auto2` | `fold0` | `both` | `q\|Nβ` | `1/q` | `P(q\|Nβ\|both)` |
|---|---|---|---|---|---|---|---|---|
| 1217 | 12 224 | 160 | 0 | 32 | 12 192 | 128 | 0.000822 | 1.05% |
| 1249 | 7 840 | 96 | 0 | 32 | 7 808 | 64 | 0.000800 | 0.82% |
| 1409 | 7 744 | 64 | 0 | 0 | 7 744 | 64 | 0.000710 | 0.83% |
| 2113 | 9 952 | 128 | 0 | 0 | 9 952 | 128 | 0.000473 | 1.29% |
| 2273 | 7 488 | 32 | 0 | 32 | 7 456 | 0 | 0.000440 | 0 |
| 2593 | 7 008 | 32 | 0 | 32 | 6 976 | 0 | 0.000386 | 0 |
| 2689 | 6 592 | 32 | 0 | 32 | 6 560 | 0 | 0.000372 | 0 |
| 3137 | 7 200 | 32 | 0 | 32 | 7 168 | 0 | 0.000319 | 0 |
| 4001 | 6 368 | 32 | 0 | 32 | 6 336 | 0 | 0.000250 | 0 |
| *14 other q* | *varies* | 0 | 0 | 0 | *all* | 0 | *≤0.00087* | 0 |

---

## 3. Comparison to hot-prime collision census

Script: `c1_chebotarev_char0_census.py 5`. Nine monoprime incidences among
23 window primes.

| hot `p` | collision census kind | full-sweep window-ready |
|---|---|---|
| 1217 | `both` `\|Nα\|=2²·1217` + `fold_char0` `\|Nα\|=2¹⁰·1217` | both 128 + fold_char0 32 = 160 ready |
| 1249 | `fold_char0` only | both 64 + fold_char0 32 = 96 ready |
| 2017 | `fold_char0` (odd≠p) | 0 ready |
| 2113 | `both` `\|Nα\|=2³·2113` | both 128 ready |
| 2273,2593,2689,3137,4001 | `fold_char0` | fold_char0 32 each |

**1409** and **1249-both** are invisible to the collision-first hot scan
(no carrying collision at those primes in the char0 census budget), but appear
in the full Aut-rep sweep. Hot detector remains sound: all collision-census
`both` hits match full-sweep Norm types exactly.

---

## 4. W(n) split at n=32

```text
W(32) = W_auto(32) + W_both(32) = 224 + 384 = 608
```

Automatic kinds (`c1_automatic_kinds.py 5`): `auto2=1657`, `fold_char0=1880`;
`W_auto=224` from **7** distinct `(q,|N|)` pairs (all `fold_char0`, orb=16 each).
No window-ready `auto2` at n=32.

**Density vs n=16:** `W(32)/n = 19` vs `W(16)/n = 1.5`. Not yet `≪ n` at n=32
in absolute terms, but `W/n` may grow slowly; orbit mass per ready type is ≤16.

---

## 5. Blockers / next

1. **Prove or refute `|Nβ|=|Nα|²` ⟺ `q|Nβ`** on window-both (Lemma G —
   `notes/c1_square_link.md`); emp 384/384 on window, 99.96% globally.
2. **Lemma I / liftability (Conj I₂):** prove `α_η` carries `q` ⟺ equality
   lift; classify liftable sparse packages — emp only the 4 (§7).
3. **Bound target:** `W_both(n) ≤ (#equality window atoms) · (max orb)`.
4. **n=64 census:** sparse `v₂`-filter + exact-package / lift-equality probe.
5. ~~Classify the 4 Norm-square both types~~ — **done** §1.1.
6. ~~Classify the 7 `W_auto` fold_char0 types~~ — **done**
   `c1_automatic_norms.md` §3.
7. ~~Cheap 22→4 filter~~ — **done** §6 (exact packages; Ker Norm on lifts).
8. ~~Equality-lift def + emp 4 yes / lore no~~ — **done** §7.

---

## 6. Cheap filter beyond low `v₂` [EMP]

Script: `experiments/c1_wboth_equality_filter.py`
(`python3 experiments/c1_wboth_equality_filter.py` full; `--lifts` for
closed-form Aut-lifts only).

Parent observation (`c1_automatic_norms.md` §3.3): sparse Norms with
`v₂∈{1,2,3}` hit **22 / 23** window primes — too loose for `W_both`.

### 6.1 Filter comparison on sparse digit vectors

| filter | `#primes` | result |
|---|---:|---|
| sparse odd in window, `q≡1 mod n` | 23 | all |
| + `v₂(|N|) ∈ {1,2,3}` | **22** | ⊇ `W_both` |
| + **exact packages** `{(1217,2),(1249,2),(1409,1),(2113,3)}` | **4** | **= `W_both`** |
| + `|N|=M_{n/2}` on the sparse `f` itself | **0** | too strong / wrong class |

**Proposed W_both selector (emp, no Aut-rep sweep):**

```text
{ (q,a) : ∃ sparse f, |N(f)| = 2^a·q, q∈[n²,4n²], a∈{1,2,3} }
  ∩  { (1217,2), (1249,2), (1409,1), (2113,3) }
```

Exact package exponents — not merely “some low `v₂`” — are required:
e.g. `1409` also has sparse `|N|=2²·1409`, and `1217` has `v₂∈{2,3,…}`,
but only the tabulated `(q,a)` are window-ready both.

### 6.2 Why sparse `|N|=M_half` fails (Ker(Norm) lives on lifts)

The 4-sparse closed forms (§1.1) and the sparse-census atoms with the same
`|N|` are **folded** representatives (`ζ^{16}=−1`). On those vectors,
`m_half` (coeff add mod `n/2`) does **not** equal `|N|`, and doubled
`|Nβ|≠|Nα|²`.

True equality holds on **3+3 Aut-rep lifts** that occupy both halves of
`ℤ/32ℤ`. Emp (lift search + random Aut-reps):

| `q` | ready Aut-rep | `|Nα|=M_{n/2}` | `|Nβ|=|Nα|²` |
|---|---|---|---|
| 1217 | e.g. `{1,5,21}−{2,9,16}` | ✓ | ✓ |
| 1249 | e.g. `{1,3,17}−{11,20,30}` | ✓ | ✓ |
| 1409 | e.g. `{0,1,22}−{7,8,21}` | ✓ | ✓ |
| 2113 | e.g. `{1,8,17}−{9,10,11}` | ✓ | ✓ |

So the proof cut is still **Ker(Norm)** / `|Nα|=M_{n/2}` on Aut-reps
(`c1_square_link.md` §7). The sparse package filter is a **Norm-list
proxy**: those four integers appear in the sparse class, and no other
low-`v₂` window package is `W_both`.

### 6.3 Lore extras `{1153,2017,2657}`

All three are window primes `≡1 mod 32` with sparse low-`v₂` Norms, and
appear in exceptional-family / PTE lore — but **not** in `W_both`:

| `q` | sparse `v₂` | exact `W_both` package? | sparse equality? |
|---|---|---|---|
| 1153 | `{0,1,2}` | no | no |
| 2017 | `{0,1,2,3}` | no | no |
| 2657 | `{0,1}` | no | no |

They fail because no Aut-rep with monoprime `|Nα|=2^a·q` lands on the
equality / `q|Nβ` locus. (`2017` appears as `fold_char0` in the hot
collision census with **0** window-ready mass — different branch.)

### 6.4 Emp table (22 → 4)

```text
23 window primes
  └─ 22 with sparse v₂∈{1,2,3}
        ├─ 4 exact packages  → W_both   {1217,1249,1409,2113}
        └─ 18 rejected       → includes lore {1153,2017,2657}
  └─ 1 with no low v₂        → 2753 (v₂={0} only)
```

---

## 7. Equality lifts — Lemma I structure [DEF/EMP/CONJ]

Parent formalization: `notes/c1_equality_norms.md` §6.
Script: `python3 experiments/c1_wboth_equality_filter.py --lemma-i`.

### 7.1 Definition

An Aut-rep `f` is an **equality lift** of a sparse package atom `f₀` with
`|N(f₀)|=2^a·q` when `fold_{n/2}(f)∈Aut·f₀`, `|N(f)|=2^a·q`, and
`|N(f)|=M_{n/2}(f)` (Ker Norm / square-link). Emp: lifts are 3+3 Aut-reps
on both halves of `ℤ/32ℤ`; the sparse reduction never equals.

### 7.2 Emp confirmation table

| `q` | package | sparse `|N|=M`? | `#eq` lifts | `odd(M)` on sparse | `odd(M)` on lift | lift? |
|---:|---|:---:|---:|---|---|:---:|
| 1217 | `2²·1217` | no | 128 | `{1}` | `{1217}` | **yes** |
| 1249 | `2²·1249` | no | 64 | `{1}` | `{1249}` | **yes** |
| 1409 | `2·1409` | no | 32† | `{17}` | `{1409}` | **yes** |
| 2113 | `2³·2113` | no | 128 | `{17}` | `{2113}` | **yes** |
| 1153 | `2^{0,1,2}` | no | 0 | — | — | **no** |
| 2017 | `2^{0..3}` | no | 0 | — | — | **no** |
| 2657 | `2^{0,1}` | no | 0 | — | — | **no** |

†vs census ready 64. Sample lifts: `+[13,25,29]−[16,17,18]` (1217),
`+[2,8,18]−[16,17,19]` (1249), `+[6,15,31]−[2,16,17]` (1409),
`+[10,19,26]−[16,17,18]` (2113).

**3+3 vs reduced:** each lift folds back to the §1.1 closed form; reduced
sparse has `M_{n/2}` missing `q`, lift puts `q` into `Norm(α_η)`.

### 7.3 Structural conjecture (liftability)

```text
(q,a) W_both-ready  ⟺  ∃ equality lift of sparse |N|=2^a·q
                    ⟺  ∃ Aut-rep f in class with odd_part(M_{n/2}(f))=q.
```

Lore packages fail the second criterion under targeted 3+3 lift search of
their sparse fold classes (and full Aut census: 0 ready). See Conj I₁–I₂
in `c1_equality_norms.md` §6.3. **Next theorem:** prove the `α_η`-carries-`q`
criterion for the four closed forms and refute it for the other low-`v₂`
packages (or classify all liftable sparse atoms).

### 7.4 n=16 as the same phenomenon

`W_both(16)=0` because the equality Norm list (§`c1_equality_norms.md`) has
14 values / 5 odd parts, all `<n²=256`. Equality is common (16% of both);
the **window cut** is empty — Lemma I with zero liftable∩window packages,
not failure of Ker(Norm).

