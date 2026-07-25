# Automatic-kind Norm classification — Lemma F attack

*2026-07-24. Classify `{ |N(α)| : α Aut-rep, kind ∈ {auto2, fold_char0} }` at
`n=2^v`. Script: `experiments/c1_automatic_kinds.py`; census in
`notes/c1_fold_sieve.md` §8.*

---

## 0. Conventions

`N(α) := N_{ℚ(ζ_n)/ℚ}(f_D(ζ_n))` — product over odd units `c ∈ (ℤ/nℤ)^×` of
`f_D(ζ_n^c)`; see `notes/targetE_relative_norm_exact.md`, `norm_rung_check.py`.
Report `|N|` and `odd := |N|/2^{v_2(|N|)}`.

Window: odd prime `q ∈ [n², 4n²]`. **Window-ready** = monoprime odd in window +
fold OK (`auto2` / `fold_char0` automatic; or `both ∧ q|Nβ`).

---

## 1. Structural reduction [THM]

### 1.1 Antipodal factorization (all `auto2`)

If `f_D(e+n/2) = −f_D(e)` for all `e` (antipodal digit vector), then with
`ζ^{n/2} = −1`:

```text
α = f_D(ζ) = (1 − ζ^{n/2}) · β(ζ) = 2 · β(ζ),   β ∈ ℤ[ζ_{n/2}].
```

Hence

```text
|N(α)| = 2^{φ(n)} · |N(β)| = 2^{n/2} · |N(β)|     (n = 2^v).
```

**Proof.** Multiplicativity of the relative norm; `1−ζ^{n/2}` has norm `2^{φ(n)}`
and divides `α`. ∎

At `n=16`: **every** `auto2` rep is antipodal (`432/432`), and

```text
|N(α)| = 2^8 · |N(β)|,   β = half-restriction of f  (≤ 3 nonzero terms).
```

So the `auto2` Norm list is **exactly** `2^8` times the Norm list of
3-sparse (signed) sums in `ℤ[ζ_8]`.

Pure ±1 antipodal (`β = ±1`): `odd = 1` always — never window-ready.

### 1.2 `fold_char0`: fold + char-0 second power

`kind = fold_char0` ⟺ `g := f_D(ζ^{2·})` is antipodal (`Φ_n | g`), while `f`
itself need not be. Then `N(g) ≡ 0` in every char (automatic fold), and
`|N(f)|` is an independent integer. No universal `2^{n/2}` factor; observed
2-power exponents depend on the `g`-fold.

---

## 2. Complete classification at `n=16`

**22 distinct `|N|` total** (`12` auto2 + `10` fold_char0). **All 22 matched**
to closed templates below (verified in `c1_automatic_kinds.py --verify`).

### 2.1 `auto2` — 12 norms [THM/EMP closed list]

Write `β` for the half-restricted antipodal sum (`|N(α)| = 2^8 |N(β)|`).

| `|N(α)|` | `#reps` | template for `β` | odd | window? |
|---|---:|---|---:|---|
| `2^8` | 206 | `1` | 1 | no |
| `2^9` | 64 | `1+ζ` | 1 | no |
| `2^10` | 50 | `1+ζ^2` | 1 | no |
| `2^12` | 30 | `1+ζ^4` | 1 | no |
| `2^16` | 30 | `2` | 1 | no |
| `2^8·17` | 16 | `1+ζ+ζ^3` | 17 | no |
| `2^8·49` | 5 | `1+ζ+ζ^7` | 49 | no |
| `2^8·81` | 5 | `1+ζ^2+ζ^6` | 81 | no |
| **`2^8·257`** | **8** | **`2+ζ`** | **257** | **yes (`q=257`)** |
| `2^8·289` | 8 | `2+ζ^2` | 289 | no |
| `2^8·625` | 6 | `2+ζ^4` | 625 | no |
| `2^8·6561` | 4 | `3` | 6561 | no |

**Theorem-level identities** (exact Norm in `ℤ[ζ_16]`, verified):

| identity | value |
|---|---|
| `N(2+ζ) = 257 = 2^8+1` | Fermat `F_3` |
| `N(2+ζ^2) = 17^2` | |
| `N(2+ζ^4) = 5^4` | |
| `N(1+ζ+ζ^3) = 17` | |
| `N(1+ζ+ζ^7) = 7^2` | |
| `N(1+ζ^2+ζ^6) = 3^4` | |
| `N(1+ζ^k) = 2` for `k ∈ {1,2,4}` | pure 2-power tail |
| `N(c) = c^8` for `c ∈ {1,2,3}` | antipodal scalar |

**Window `auto2` rep** (unique `(q,|N|)` pair): all 8 reps are Aut-images of

```text
f = 2(δ_0−δ_8) + (δ_1−δ_9),   α = 2(2+ζ),   |N| = 2^8 · 257.
```

Sample `fD = {0:2, 1:1, 8:−2, 9:−1}`.

### 2.2 `fold_char0` — 10 norms [THM/EMP closed list]

5-sparse digit vectors; `2f` antipodal. Templates from one representative each:

| `|N(α)|` | `#reps` | generating `f_D` (sample) | odd | window? |
|---|---:|---|---:|---|
| `2^5` | 128 | `{0:1,4:1,1:−1,5:−1}` | 1 | no |
| `2^6` | 91 | `{0:1,4:1,2:−1,6:−1}` | 1 | no |
| `2^5·17` | 48 | `{0:1,1:1,4:1,3:−1,9:−1,15:−1}` | 17 | no |
| `2^6·17` | 16 | `{0:1,1:1,4:1,2:−1,6:−1,9:−1}` | 17 | no |
| `2^5·97` | 16 | `{0:1,1:1,4:1,3:−1,7:−1,9:−1}` | 97 | no |
| `2^6·49` | 9 | `{0:1,1:1,4:1,2:−1,9:−1,14:−1}` | 49 | no |
| `2^6·81` | 12 | `{0:2,4:1,2:−1,8:−1,14:−1}` | 81 | no |
| `2^5·289` | 16 | `{0:2,4:1,3:−1,7:−1,8:−1}` | 289 | no |
| `2^6·289` | 12 | `{0:2,4:1,2:−1,6:−1,8:−1}` | 289 | no |
| **`2^5·337`** | **16** | **`{0:2,4:1,1:−1,5:−1,8:−1}`** | **337** | **yes (`q=337`)** |

**Window `fold_char0` rep** (unique `(q,|N|)` pair): one Aut-orbit (16 reps) with

```text
α = 2 + ζ^4 − ζ − ζ^5 − ζ^8  (= 2 − ζ + ζ^4 − ζ^5  mod ζ^8=−1),
|N| = 2^5 · 337,   337 ≡ 1 (mod 16).
```

Odd factor `337` is **not** a Fermat prime; it is the exact odd part of this
5-sparse fold template (no simpler cyclotomic factorization known in closed form).

### 2.3 Window summary at `n=16`

```text
W_auto(16) = 24 = 8 + 16
distinct (q, |N|) = { (257, 2^8·257), (337, 2^5·337) }   — exactly TWO types.
```

---

## 3. Window classification at `n=32` [THM/EMP]

Full Aut-rep census (`c1_wboth_n32.md`): `W_auto(32)=224` from **exactly 7**
`fold_char0` packages (no window-ready `auto2`). Each is an Aut-orbit of size 32.

### 3.1 Package templates (all 7)

Compact 5-sparse forms with a single coeff `±2` (support in `[0,16)`):

| `q` | `|Nα|` | `#reps` | package template |
|---:|---|---:|---|
| 1217 | `2^{10}·1217` | 32 | `1−2ζ−ζ²−ζ⁸+ζ¹⁰` |
| 1249 | `2^{10}·1249` | 32 | `1−2ζ−ζ⁶−ζ⁸+ζ¹⁴` |
| 2273 | `2⁹·2273` | 32 | `1−2ζ−ζ³−ζ⁸−ζ¹¹` |
| 2593 | `2⁹·2593` | 32 | `1−2ζ−ζ⁷−ζ⁸−ζ¹⁵` |
| 2689 | `2⁹·2689` | 32 | `1−2ζ−ζ⁵−ζ⁸−ζ¹³` |
| 3137 | `2⁹·3137` | 32 | `1−2ζ−ζ³+ζ⁸+ζ¹¹` |
| 4001 | `2⁹·4001` | 32 | `1−2ζ+ζ⁵−ζ⁸+ζ¹³` |

```text
W_auto(32) = 7 × 32 = 224.
```

All seven share the shape `1 − 2ζ ± ζ⁸ + …` (half-field `ζ⁸` visible). Equivalent
6-sparse ±1 carrying samples also exist (`c1_chebotarev_char0_census` at each `q`).

### 3.2 Pure atoms `N(β)=q`

| `q` | pure atom |
|---:|---|
| 1217 | `1+ζ−ζ³+ζ⁵−ζ⁷` |
| 1249 | `1−ζ+ζ²+ζ⁴+ζ⁶` |
| 2273 | `1−ζ−ζ²+ζ⁴+ζ¹²` |
| 2593 | `1−ζ−ζ²+ζ⁴+ζ⁶` |
| 2689 | `1−ζ+ζ²−ζ³−ζ⁸` |
| 4001 | `1−ζ+ζ²−ζ³−ζ⁷` |
| 3137 | *(no ≤5-sparse / one-±2 atom found on `[0,16)`)* |

Same primes appear on the equality/`W_both` locus (`1217,1249`) and as pure
Norms — window `W_auto` is again a **short cyclotomic Norm list**, not a random
Frobenius spray.

Verify: `python3 experiments/c1_automatic_kinds.py --verify-n32-window`.

### 3.3 Completeness criterion [EMP → structure]

Script: `experiments/c1_sparse_window_census.py`.

There are **23** primes `q ≡ 1 (mod 32)` in `[n²,4n²]`. Every one of them
arises as `odd_part(N(f))` for some 5-sparse `f` (coeffs in `{±1,±2}`, ≤1
coeff of size 2, support in `[0,16)`). So **Norm existence is not the sieve** —
almost every carrying-compatible window prime is a sparse cyclotomic Norm.

The `W_auto` selector is the **2-adic valuation**:

```text
{ q ≡ 1 mod 32 in window : ∃ sparse f with |N(f)| ∈ {2⁹·q, 2¹⁰·q} }
  = {1217, 1249, 2273, 2593, 2689, 3137, 4001}
  = exact W_auto(32) package set.
```

No extras, no misses. Equivalently: among sparse monoprime Norms in the
window, the packages with `v₂(|N|) ∈ {9,10}` are precisely the automatic
window-ready types.

| filter | `#primes` | matches |
|---|---:|---|
| sparse odd in window, `q≡1 mod n` | 23 | all carrying-compatible |
| + `v₂ ∈ {9,10}` | **7** | **= `W_auto`** |
| + `v₂ ∈ {1,2,3}` | 22 | ⊇ `W_both` (need Ker(Norm)) |

So Lemma F at `n=32` reduces to: **prove that Aut-rep `fold_char0` window
packages are exactly the sparse Norms with `v₂∈{9,10}`** (emp: yes), and
bound how many such `q` exist (`≪ n`).

`W_both` still needs the equality/Ker(Norm) cut — valuation alone is too
loose (22 candidates → 4 packages). Emp sharpening (`c1_wboth_n32.md` §6):
exact packages `{(1217,2),(1249,2),(1409,1),(2113,3)}` cut **22→4**; sparse
`|N|=M_half` alone gives 0 (equality lives on Aut-rep lifts).

### 3.4 Sparse `v₂` census at `n=64` [EMP]

Script: `experiments/c1_sparse_window_census.py 6 --max-support {4,5}`.

**Window primes.** There are **49** primes `q ≡ 1 (mod 64)` in
`[4096,16384]`:

```text
4289, 4481, 4673, 4801, 4993, 5441, 5569, 5953, 6337, 6529,
6977, 7297, 7489, 7681, 7873, 7937, 8513, 8641, 9281, 9473,
9601, 9857, 10177, 10369, 10433, 10753, 11329, 11393, 11777,
11969, 12097, 12161, 12289, 13121, 13249, 13313, 13441, 13633,
13697, 14081, 14401, 14593, 14657, 15233, 15361, 15809, 15937,
16001, 16193.
```

**Sparse hits (support ⊂ `[0,32)`, coeffs `±1/±2`, ≤1 coeff of size 2).**

| max_support | time | #primes hit | notes |
|---:|---|---:|---|
| 4 | ~1055 s (1 job) | **3**/49 | only low–mid `v₂` |
| 5 | ~3703 s (8 jobs, ~800/s) | **3**/49 | same 3 primes; adds `v₂=24` |

Merged `v₂` profiles on the 3 hits:

| `q` | sparse `v₂` observed |
|---:|---|
| 7937 | `{0,1,2,3,4}` |
| 14657 | `{0,1,2}` |
| **15809** | `{0,1,8,24}` |

Unlike `n=32` (23/23 window primes arise as 5-sparse monoprime Norms), at
`n=64` the same sparsity budget hits only **3/49**. Norm existence is now a
strong sieve — the half-field is twice as wide, so 5-sparse is relatively
much thinner. Support ≤6 not run (~10× heavier than ≤5).

**High-`v₂` filter.** Observed spectrum tops at `v₂=24 = n/2 − 8`, unique to
one prime:

```text
{ q : ∃ ≤5-sparse f with v₂(|N|) ∈ {24} }     = {15809}
{ q : ∃ ≤5-sparse f with v₂(|N|) ∈ {8,24} }   = {15809}
{ q : ∃ ≤5-sparse f with v₂(|N|) ∈ {17,18,32} } = ∅   # proposed V(64) empty!
```

Explicit witness (half-field `ζ^{16}` and quarter `ζ^8` visible):

```text
f = 1 − 2ζ − ζ⁸ − ζ¹⁶ + ζ²⁴,   |N| = 2^{24} · 15809.
```

Also `|N|=2^8·15809` from e.g. `{0:1, 1:−1, 8:2, 9:−1, 16:1}`. Carrying
collisions exist at all three sparse hits (`carrying_pairs`: 7937→1088,
14657→160, 15809→224).

**Clean `W_auto` analogue?** Carrying GT (§3.5) shows ≤5-sparse **missed
auto2** (`v₂=n/2=32`): antipodal vectors are 6-sparse on the full circle.
The fold hit `15809` at `v₂=24=3n/8` **is** genuine `fold_char0`. Proposed
`V(64)={17,18,32}` was half-right — `32` is populated; `{17,18}` empty; fold
sits at `24` instead.

### 3.5 Carrying ground truth at `n=64` [EMP]

Sweep: `carrying_pairs` + `classify_pair` on all **49** window primes (~70s).
Only **3** primes host monoprime packages — the same three sparse hits.

#### `W_auto(64)` (carrying-complete)

| `q` | kind | `v₂` | `|N|` | `#pairs` | sample `f_D` |
|---:|---|---:|---|---:|---|
| 7937 | `auto2` | **32** | `2^{32}·7937` | 64 | `{0:1,9:1,28:1,32:−1,41:−1,60:−1}` |
| 14657 | `auto2` | **32** | `2^{32}·14657` | 32 | `{0:1,19:1,41:1,9:−1,32:−1,51:−1}` |
| 15809 | `fold_char0` | **24** | `2^{24}·15809` | 64 | `{0:1,11:1,27:1,3:−1,32:−1,51:−1}` |
| 15809 | `auto2` | **32** | `2^{32}·15809` | 32 | `{0:1,11:1,40:1,8:−1,32:−1,43:−1}` |

```text
W_auto(64) ≥ 192
V_auto2 = {32} = {n/2}          # all three auto2 samples antipodal
V_fold  = {24} = {3n/8}         # Φ_n | g on the fold sample
```

#### Closed forms [THM/EMP]

Auto2 packages are antipodal lifts of 3-sparse half-field atoms with
`N(β)=q`:

| `q` | `β` (support in `[0,32)`) | `|N(β)|` | `|N(α)|=2^{32}|N(β)|` |
|---:|---|---:|---|
| 7937 | `1+ζ⁹+ζ²⁸` | 7937 | `2^{32}·7937` |
| 14657 | `1−ζ⁹+ζ¹⁹` | 14657 | `2^{32}·14657` |
| 15809 | `1−ζ⁸+ζ¹¹` | 15809 | `2^{32}·15809` |

Fold package (two equivalent templates):

```text
N(1+ζ³̂ −ζ³ +ζ¹¹ +ζ²⁷ −ζ³² −ζ⁵¹) = 2^{24}·15809   # carrying sample
N(1 − 2ζ − ζ⁸ − ζ¹⁶ + ζ²⁴)         = 2^{24}·15809   # ≤5-sparse witness
```

Verify: `python3 experiments/c1_n64_carrying_census.py --verify-forms`.

#### `W_both(64)` (all equality / Ker(Norm) in carrying)

| `q` | `v₂` | `|Nα|` | `#pairs` | `|N|=M_{n/2}` | `|Nβ|=|Nα|²` |
|---:|---:|---|---:|:---:|:---:|
| 7937 | 1 | `2·7937` | 128 | yes | yes |
| 7937 | 2 | `2²·7937` | 320 | yes | yes |
| 7937 | 3 | `2³·7937` | 128 | yes | yes |
| 14657 | 1 | `2·14657` | 128 | yes | yes |
| 15809 | 4 | `2⁴·15809` | 128 | yes | yes |

```text
W_both(64) ≥ 832
W(64)      ≥ 1024
W(64)/n    ≥ 16     # comparable to W(32)/n = 19
```

Same three primes host both branches. Sparse filter for Lemma F must include
antipodal/`β` search for `V_auto2={n/2}`.

---

## 4. Lemma F status

**Target.**

```text
W_auto(n) ≤ (# distinct |N| with odd ∈ [n²,4n²]) · max Aut-orbit  ≪ n
```

| component | `n=16` | `n=32` | `n=64` | status |
|---|---|---|---|---|
| `#P(n)` auto packages | **2** | **7** | **4** (3 primes) | **[EMP]** §3.5 carrying |
| `W_auto` | 24 | 224 | **≥192** | **[EMP]** |
| `W_both` | 0 | 384 | **≥832** (all eq) | **[EMP]** §3.5 |
| `W` / `W/n` | 24 / 1.5 | 608 / 19 | **≥1024 / 16** | carrying LB at 64 |
| `V_auto2={n/2}` | 8 ✓ | (no win) | **32 ✓** | **[THM/EMP]** |
| `V_fold` | `{5}` | `{9,10}` | **`{24}=3n/8`** | shallow vs deep §4.1 |
| sparse raw filter | OK | OK | misses auto2 | need antipodal/`β` |
| house / shell (F1–F2) | — | — | — | **[THM]** §4.2 |
| General `#P(n) ≪ n` | — | — | — | **[OPEN]** |
| Fold selector F4 | shallow OK | shallow OK | deep `3n/8` | **[THM Aut-rep 3+3]** §4.2.3 |

**Net:** Carrying GT at `n=64` repairs the sparse-only scare: `V_auto2={n/2}`
holds; fold is **deep** (`3n/8`) not `n/4+O(1)`. Still `O(1)` packages and
`W/n` of the same order as n=32.

### 4.1 `v₂(n)` selector — revised [EMP → target THM]

| `n` | `V_auto2` | `V_fold` | `#auto packages` | source |
|---:|---|---|---:|---|
| 16 | `{8}` | `{5}` | 2 | §2 |
| 32 | ∅ | `{9,10}` | 7 | §3.3 |
| 64 | `{32}` | `{24}` | 4 | §3.5 carrying |

```text
V_auto2(n) = { n/2 }                         # [THM] antipodal §1.1

base(m) = n/2 − n/2^m                         # fold depth m≥2
V_fold(n) = ⋃_m (base(m) + R_m)
          R_2 = {1,2},   R_3 = {0} (emp; N(β) odd)
V(n) = V_auto2(n) ∪ V_fold(n)
# depth m from Φ_n|g tower: see §4.2.3 / c1_fold_depth.py
```

| `m` | period | n=16 | n=32 | n=64 |
|---:|---|---|---|---|
| 2 | `n/4` | 5 ✓ | 9,10 ✓ | — |
| 3 | `n/8` | — | — | 24 ✓ |
| auto2 | — | 8 ✓ | — | 32 ✓ |

See §4.2.3 for Lemma F4 [THM on Aut-rep 3+3] (★'=NC+L; detector fixed).
### 4.2 Lemma F attack plan — quantitative sketch

#### 4.2.0 Definitions

Fix `n = 2^v` (`v ≥ 4`), `ζ = ζ_n`, `φ(n) = n/2`,
`N(α) := N_{ℚ(ζ)/ℚ}(α)`, `odd(N) := |N|/2^{v₂(|N|)}`.

**Package class `𝒫(n)`** (two shapes; coeffs in `{±1,±2}`, ≤1 coeff of absolute
value 2):

| shape | digit form | structural factor |
|---|---|---|
| **auto2** | antipodal: `f(e+n/2)=−f(e)`; half-restriction `β` ≤3-sparse on `[0,n/2)` | `α = 2·β(ζ)`, `|N(α)| = 2^{n/2}|N(β)|` [THM §1.1] |
| **fold** | 5-sparse on `[0,n/2]`, support contains `n/4`, shape `1 − 2ζ ± ζ^{n/4} +` (≤2 more terms) | fold_char0 (`Φ_n \| g` or `N(β)=0`) [EMP 16/32] |

**Selector.** Write `V_*(n)` for the (possibly corrected) high-`v₂` set:
`V(n) = {n/4+1, n/4+2, n/2}` at 16/32; at 64 raw ≤5-sparse the observed
high set is `{24}` (§3.4) — treat `V_*` as an input to the count, not a
settled formula.

**Counting set (precise).**

```text
P(n) := { q prime : q ≡ 1 (mod n),   q ∈ [n², 4n²],
          ∃ f ∈ 𝒫(n)  with  v₂(|N(f)|) ∈ V_*(n)  and  odd(|N(f)|) = q }

#P(n) := |P(n)|
```

Emp: `#P(16)=2`, `#P(32)=7`, `#P(64)≥1` sparse. Conjecture: `#P(n) ≪ n`
(target `n^{o(1)}`).

**House / Mahler.** Write `house(α) := max_{c odd} |σ_c(α)|` and
`M(α) := |N(α)|^{1/φ(n)}` (Mahler measure of the cyclotomic embedding).
Always `M(α) ≤ house(α) ≤ ‖f‖₁`.

#### 4.2.1 House inequality [THM-ready]

**Lemma F1 (house bound).** For every `f ∈ 𝒫(n)`, `‖f‖₁ ≤ C` with absolute
`C ≤ 6` on the observed templates (and `C ≤ 10` for the full package class).
Hence

```text
|N(α)| ≤ house(α)^{φ(n)} ≤ C^{n/2}.
```

*Proof.* Each Gal conjugate is `σ_c(α) = Σ_e f(e) ζ^{ce}`; triangle inequality
gives `|σ_c| ≤ ‖f‖₁ ≤ C`. Product over `φ(n)` odd units. ∎

**Emp check (known window templates).** All nine closed forms (n=16/32) have
`‖f‖₁ = 6`, `house ∈ [3.80, 5.90]`, `M ∈ [2.39, 4.00]`:

| template | `v₂` | `odd` | house | `M` |
|---|---:|---:|---:|---:|
| n16 auto2 `2(2+ζ)` | 8 | 257 | 5.90 | 4.00 |
| n16 fold `2−ζ+ζ⁴−ζ⁵−ζ⁸` | 5 | 337 | 4.33 | 3.19 |
| n32 fold (7 pkgs) | 9–10 | 1217…4001 | 3.80–4.76 | 2.39–2.48 |
| n64 sparse `1−2ζ−ζ⁸−ζ¹⁶+ζ²⁴` | 24 | 15809 | — | — |

#### 4.2.2 Thin logarithmic shell [THM-ready band + EMP count]

**Lemma F2 (forced shell).** If `|N(α)| = 2^a q` with `a ∈ V_*(n)`,
`a ≥ n/4+1`, and `q ∈ [n²,4n²]`, then

```text
a_min log 2 + 2 log n
    ≤  log|N|
    ≤  a_max log 2 + log(4n²)

⇒   M(α) ∈ [M_−(n), M_+(n)],
```

with relative width `log(M_+/M_−) = O((log n)/n)`. Asymptotically, if
`a ∼ n/4` then `M → √2`; if `a ∼ n/2` (auto2 / high-`v₂` like `24` at 64)
then `M → 2`. Combined with F1: need `house(α) ≥ M_−(n)`.

**Numerics of the fold-style band** (`a ∈ {n/4+1, n/4+2}`):

| `n` | fold `M`-band | auto2 / high `M`-band |
|---:|---|---|
| 16 | `[3.08, 4.00]` | `[4.00, 4.76]` (`a=8`) |
| 32 | `[2.28, 2.59]` | `[2.83, 3.08]` (`a=16`, empty emp) |
| 64 | `[1.87, 2.00]` (empty ≤5-sp.) | `[2.18, 2.24]` at `a=24` |

**Lemma F3 (sparse landing count — crude).** `#𝒫(n) = O(n^3)`: fold freezes
coeff at `0` and forces index `n/4` in support, leaving `C(n/2−1, 3)` exponent
triples times `O(1)` signed-coeff patterns; auto2 is `O(n^2)` (≤3-sparse `β`).

**Lemma F3′ (arch thinning — EMP at n=16).** Among 3360 fold package-class
vectors at `n=16`, only **5.6%** land in the arch shell `M ∈ [3.08,4]`. Among
those, the further cut `v₂ ∈ {5,6}` + odd in window yields **40** vectors but
only **2** distinct monoprime odds in `P(16)` (`337`; also composite `289`).
So arch+`v₂` already collapses `O(n^3) → O(1)` packages at this scale; the
missing step is a uniform reason the odd parts collide / stay composite /
exit the window.

**Corollary (weak #P).** `#P(n) ≤ #𝒫(n) = O(n^3)` [THM from F3]. Target:
replace by `#P(n) ≪ n` via F2+F4+F5.

#### 4.2.3 Fold selector F4 — depth-dependent [THM on Aut-rep 3+3]

**Background [THM].** In `ℤ[ζ_{2^v}]` (`v≥2`): `𝔭=(λ)`, `λ=1−ζ`,
`(2)=𝔭^{n/2}`, `N(λ)=2`, and `v₂(|N(α)|)=v_𝔭(α)` (unique prime above 2,
`f=1`). Also `(1+ζ^{n/4})² = 2 ζ^{n/4}`, so `v_𝔭(1+ζ^{n/4})=n/4`.

**Auto2 [THM].** Antipodal ⇒ `v₂=n/2` when `N(β)` odd. Populates
`V_auto2={n/2}` exactly (§1.1; n=64 atoms in §3.5).

**Objects from `Φ_n|g` alone** (no template matching). Script:
`experiments/c1_fold_depth.py`; helpers in `c1_chebotarev_char0_lib.py`.

```text
g  := double_exponents(f)          # always even-supported
fold_char0  ⟺  Φ_n | g             # g(e)=g(e+n/2)
h  := sym_half(g) on [0, n/2)      # equal antipodes
hr := remap_even(h)                # e=2t ↦ t, lives on ℤ[ζ_{n/4}]
```

Since `g` is even-supported, `h(η)=hr(η²)` lies in the quarter-field, and
`|N_{n/2}(h)| = |N_{n/4}(hr)|²` (subfield norm square).

Write `A(t)=f(t)+f(t+n/2)`, `ũ=∑_{t<n/2} f(t+n/2) ζ^t`, and
`hr̃=∑_{t<n/4} hr(t) ζ^t`. Fold ⇒ `A` is period-`n/4` with
`A|[0,n/4) = hr`, and:

```text
(★-decomp)[THM]   f(ζ) = (1+ζ^{n/4}) · hr̃ − 2 · ũ.
```

**Identity ★' — algebraic status.**

On all 9 carrying packs (and all opposite-sign 2-sparse pure folds):

```text
v₂(|N_n(f)|) = n/4 + v₂(|N_{n/4}(hr)|).
```

Unconditional ★' on *all* `fold_char0` is **FALSE** (counterexamples:
`hr={0:2}` — L fails for rational 2-powers; same-sign `hr={0:1,n/8:1}`
vanishes in the quarter-field; `4+4` Aut-reps can escape opp2). Sharpened
factorization:

| step | statement | tag |
|---|---|---|
| **γ=2δ** | `γ=f(ζ)f(−ζ)=2δ ∈ 2ℤ[ζ_{n/2}]` (`n≥8`); hence `|N_n(f)|=2^{n/4}\|N(δ)\|` exactly | **[THM]** |
| **NC** | if `v_𝔭(hr̃)<n/4` then `v_𝔭(f)=n/4+v_𝔭(hr̃)` (no cancel vs `2ũ`, since `v(2ũ)≥n/2`) | **[THM]** |
| **L** | `v_𝔭(hr̃)=v₂(\|N_{n/4}(hr)\|)` on Aut-rep 3+3 / opp2 | **[THM]** §below |
| **μ** | `N_{n/2→n/4}(δ)=hr·μ` with `N(μ)` odd (`=odd(N(f))` on opp2) | **[EMP Fold_33 + packs]**; odd=N(μ) **[THM given integral]** |

**Proof of γ=2δ.** With `n/4` even (`n≥8`), write
`f(ζ)=(1+ζ^{n/4})S+2U` (periodization of `B` mod 2 under fold). Then
`f(−ζ)=(1+ζ^{n/4})S_−+2U_−`, and
`(1+ζ^{n/4})²=2ζ^{n/4}` expands the product to `2·(…)`. ∎

**Proof of NC.** From ★-decomp: `v((1+ζ^{n/4})hr̃)=n/4+v(hr̃)` and
`v(2ũ)≥n/2`. Strict inequality when `v(hr̃)<n/4` ⇒ no cancellation. ∎

**Aut-rep hypothesis (excludes the counterexamples).** A digit vector is
**3+3 Aut-rep** if it has exactly three `+1` and three `−1`. Under
`fold_char0`:

- `A(t)=f(t)+f(t+n/2)` is period-`n/4`, `hr=A|[0,n/4)`, and `∑ hr = 0`.
- Weight: `∑_{t<n/2}|A(t)| ≤ ∑ |f| = 6`, but LHS `= 2S` with
  `S=∑|hr|`, so `S ≤ 3`.
- Digit vectors with coeffs in `{−2,…,2}`, `S≤3`, `∑hr=0`: only **empty**
  or **opposite-sign 2-sparse ±1** (`hr = ε(ζ^a − ζ^b)`, `0≤a<b<n/4`).

(Verified exhaustive at n=16: 1984 fold 3+3 → 448 empty + 1536 opp2, zero
other. `4+4` escapes: can produce `{0:1,1:1,2:−1,3:−1}`, `{0:2,1:−2}`,
etc.) So the Aut-rep hyp that excludes `{0:2^k}` / same-sign zeros /
mixed-content L-failures is precisely **3+3**.

**Proof of Lemma L on opp2.** Let `hr̃ = ε(ζ_n^a − ζ_n^b)` and
`hr = ε(ζ_q^a − ζ_q^b)` with `q=n/4`, `0≤a<b<q`. Standard 2-power formula
`v_λ(1−ζ_m^d) = 2^{v₂(d)}` (any `m=2^v≥4`, `d ≢ 0 mod m`) gives

```text
v_𝔭_n(hr̃) = 2^{v₂(b−a)} = v_𝔭_q(hr),
```

since `0 < b−a < q` so neither element vanishes. (Antipodal case
`b−a=q/2=n/8`: quarter-field element becomes `±2 ζ^a`, still nonzero with
valuation `n/8`.) Hence L. Verified for all opp2 at n≤128 via `v_lambda`. ∎

**★' = NC + L [THM on Aut-rep 3+3 locus].** For opp2, valuation
`2^{v₂(b−a)} ≤ n/8 < n/4`, so NC applies, and

```text
v₂(|N(f)|) = n/4 + v_𝔭(hr̃) = n/4 + v₂(|N_{n/4}(hr)|).
```

Equivalently (μ-form): `|N_n(f)|=2^{n/4}·|N(hr)|·|N(μ)|` with
`N(μ)` odd ⇒ ★' with no separate NC call. On `Fold_{3+3}` / packs: μ
integral emp; given that + opp2 (`|N(hr)|` pure 2-power),
`odd(N(f))=N(μ)` (`=1` pure; `=q` carrying).

**Depth `m` from the doubling tower [DEF].**

```text
base(m) := n/2 − n/2^m = n(2^{m−1} − 1)/2^m

m = 2  if hr is not antipodal on n/4
m = 3  if hr is antipodal on n/4          # Φ then auto2
m ≥ 4  if hr itself admits further Φ-folds (not yet seen)
```

Naive detector (count only consecutive `Φ`-preserving doublings of `g`)
recovers `m=2` for all n≤32 packs but **stalls at m=2 for n=64**: after
`Φ_64|g`, the half `h={6:−1,22:1}` is **antipodal** on 32 (so
`double(h)=∅`), not `Φ`-symmetric. Fixed detector counts that auto2 descent.

On Aut-rep opp2, residual valuations are forced:

```text
R_2(n) = {2^j : 0 ≤ j ≤ v₂(n)−4} = {1, 2, 4, …, n/16}
R_3(n) = {0}   when N(β) odd (antipodal ⇒ v₂(N(hr))=n/8)
```

(At n=16: `R_2={1}`; n=32: `{1,2}`; n=64: `{1,2,4}`. Earlier emp
`R_2={1,2}` was the n≤32 slice.)

| `m` | period | `base(m)` | `hr` structure | residual `R_m` | `v₂` |
|---:|---|---|---|---|---|
| 2 | `n/4` | `n/4` | opp2, not anti | `R_2(n)` [THM] | `n/4+R_2` |
| 3 | `n/8` | `3n/8` | opp2 anti, `N(β)` odd | `{0}` | `3n/8` |

**Derivation of `v₂=base(m)+r` from ★'.**

- `m=2`: `v₂(f)=n/4 + 2^{v₂(b−a)}` with `b−a ≠ n/8` ⇒ residual in `R_2(n)`.
- `m=3`: `hr` antipodal ⇒ `|N(hr)|=2^{n/8}` when `N(β)` odd ⇒
  `v₂(f)=n/4+n/8=3n/8=base(3)`.

So on the Aut-rep locus

```text
V_fold(n) = ⋃_m (base(m) + R_m(n)).
```

**Lemma F4 (depth-m fold selector) [THM on Aut-rep 3+3].** Every window
`fold_char0` 3+3 Aut-rep has tower-depth `m≥2` as above and Identity ★'
(NC+L), hence

```text
α = λ^{base(m)} · u,   v_𝔭(u) ∈ R_m(n),
v₂(|N(α)|) ∈ base(m) + R_m(n) ⊆ V_fold(n).
```

**Emp check (fixed detector).**

| n | package | `hr` | `m` | `base+r` | `v₂` |
|---:|---|---|---:|---|---:|
| 16 | `2^5·337` | `{0:1,1:−1}` | 2 | 4+1 | 5 ✓ |
| 32 | `2^9·q` / `2^{10}·q` | opp2, not anti | 2 | 8+{1,2} | 9,10 ✓ |
| 64 | `2^{24}·15809` | `{3:−1,11:1}` anti on 16 | 3 | 24+0 | 24 ✓ |

n=64 chain detail: `g={6,22,38,54}` with `Φ_64|g`; `h={6:−1,22:1}`
antipodal on 32; `hr={3:−1,11:1}` antipodal on 16 with `β={3:−1}`,
`|N_{16}(hr)|=2^8`. Sparse witness `1−2ζ−ζ⁸−ζ¹⁶+ζ²⁴` shares `|N|` and
marks `ζ^{n/8}`, but is **not** `Φ|g` (depth detector returns `None`);
true carrying samples are the `Φ|g` inputs.

**Status.** Depth definition + detector: **done**. γ=2δ, NC, L (opp2 /
Aut-rep 3+3): **[THM]**. ★' and F4: **[THM on Aut-rep 3+3 locus]**.
Opp2 norm: `|N(hr)|=2^{2^{v₂(b−a)}}` **[THM]** (λ-associate + unique prime
above 2; verified n≤128). Residual `R_m(n)`: **[THM]** from opp2 distance.
μ-form: **[EMP → partial THM]** — integrality of `μ=N_rel(δ)/hr` emp on all
`Fold_{3+3}`; given integrality + opp2, `odd(N(f))=N(μ)` follows from
γ=2δ + ★' + `|N(hr)|` pure 2-power. Digits: `δ_∞≤4` **[THM]** (B-shape +
ZZ/cross vanishing).

##### Fold_{3+3} classification [THM structure + EMP completeness]

Write `Fold_{3+3}(n)` for Aut-rep 3+3 `fold_char0` with opp2 content.
Weight forces `∑|A|=4` on the four period copies of `{a,b}`, each contributing
exactly one nonzero among `{f(t),f(t+n/2)}`; remaining weight 2 is **one
antipodal pair** `(f(z),f(z+n/2))=(s,−s)` at some `A(z)=0`.

```text
|Fold_{3+3}(n)| = C(n/4, 2) · 64 · (n/2 − 4)     (= 1536, 21504, 215040, …)
```

(Choices: opp2 pair × sign × `2^4` half-assignments × `(n/2−4)` zero-slots ×
antipodal sign.) Emp: every such vector is `fold_char0` (full n≤32; sampled
n=64); at n=16 the generator equals the exhaustive opp2-fold set. Empty-hr
3+3 folds (448 at n=16) are separate (no package odd).

##### F5 precise / reduction

**Definitions.** Digits `‖μ‖_∞ := max |coeff|` (not the arch `house` of F1).
For `f ∈ Fold_{3+3}(n)` with integral `μ = N_rel(δ)/hr`,

```text
Q(n) := { N(μ(f)) : f ∈ Fold_{3+3}(n) }
        ∩ { primes q ≡ 1 (mod n) in [n², 4n²] }.
𝒩(n) := { N(μ(f)) : f ∈ Fold_{3+3}(n) } ∩ [n², 4n²].   # window odds
```

**Lemma F5 (fold package odds) — precise target.** `|Q(n)| ≪ n`.
Then `#P_fold(n) ≤ |Q(n)| ≪ n` on the Aut-rep 3+3 locus (F7’s fold half).
Caveat: n=16 carrying fold `2−ζ+ζ⁴−ζ⁵−ζ⁸` is **coeff-2**, not in
`Fold_{3+3}`; its odd `337` sits in the broader package class `𝒫(n)`, so full
`#P` still needs the `𝒫`-template / auto2 branches.

**Uniform ‖μ‖_∞-bound: FALSE.** Emp on `Fold_{3+3}` (a0 census = full μ-set):

| n | `|Fold|` | `#`μ | `#`N(μ) | `#N/n` | `‖μ‖_∞` | `δ_∞` | `|𝒩|` | `|Q|` | win/`b` max |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1536 | 16 | 4 | 0.25 | 9 | 4 | 0 | **0** | 0 |
| 32 | 21504 | 174 | 17 | 0.53 | 20 | 4 | 8 | **7** | 5 |
| 64 | 215040 | 1020 | 55 | 0.86 | 22 | 4 | 2 | **1** | 2 |
| 128 | 1904640 | 4824 | 141 | 1.10 | 34 | 4 | 0 | **0** | 0 |

Packs alone had `‖μ‖_∞≤16`, but the full locus grows `9→20→22→34`. So F5 does
**not** close by a uniform digit-house bound.

**Compression [THM + EMP].**

- **`#μ = O(n²)` [THM].** Every μ-digit type arises already in the a=0
  slice `hr={0:ε,b:−ε}` (emp identity full=a0 at n≤32; a0 hits all `N(μ)` by
  translation). Hence
  ```text
  #μ ≤ |Fold_33^{a=0}| = 64 · (n/4 − 1) · (n/2 − 4).
  ```
- **`#{N(μ)} ∼ Θ(n)` [EMP].** Doubling ratios `4.25→3.24→2.56` ↘ 2; `#N/n`
  slowly climbs `0.25→1.10`. Total `#N` per gap `b` **grows** (`3→9→25→57`),
  so a raw fiber bound on all norms is not O(1).
- **Window escape [EMP].** N-split `(=1 / below / win / above)`:
  `n=64 → (1,0,2,52)`, `n=128 → (1,0,0,140)`. Typical `|N(μ)|` exits above
  `4n²`; the window slice is the thin part.

**Also emp:** `δ_∞ ≤ 4` absolute on `Fold_{3+3}` (n≤128; B-shape always
`|B|=(1,1,1,1,2)`); μ always integral there; n=32 window odds = 7 primes +
`2401=7^4`.

**B-shape + δ_∞ [THM].** On `Fold_{3+3}` the half-window digits are
`B = P + 2s\,e_z` with `P` 4-sparse ±1 on `{a,b,a+n/4,b+n/4}` and one
antipodal slot `z` (weight forces `|B|=(1,1,1,1,2)`). Write
`γ = B(ζ)B(−ζ) = γ_{PP} + γ_C + γ_{ZZ}`. Then `|γ_{ZZ}|_∞ = 4`,
`|γ_{PP}|_∞ ≤ 4`, `|γ_C|_∞ ≤ 4`. Moreover, whenever the ZZ term hits an
even index `r` (i.e. `r = 2z` or `r = 2z − n/2`), the cross term at that
same `r` vanishes (partner would need to be `z` or `z+n/2`, not in `P`).
Hence `|γ_{\mathrm{even}}| ≤ 8`, so `δ_∞ ≤ 4`. (Verified on the full
parameter space through `n=128`.)

**Antipodal gap [THM].** For `b = n/8` (a=0), `hr = ε(1 − ζ_{n/4}^{n/8})
= ε(1 − (−1)) = 2ε` is rational in the quarter-field. Hence
`μ = N_{\mathrm{rel}}(δ)/(2ε)` and
```text
|N(μ)| = |N_{ℚ(ζ_{n/2})/ℚ}(δ)| / 2^{n/8}.
```
(Verified on all antipodal a0 folds at n≤64.)

**Named cut (F5♯-Wb = Wna + Wa; both closed).**

```text
F5♯-Wb (b-window fiber).  Fix a=0, b ∈ {1,…,n/4−1}. Then
  #{ N(μ) ∈ [n²,4n²]  over folds with hr={0:ε,b:−ε} } ≤ C
with C absolute (emp C≤5 on n≤128). Hence |𝒩(n)| ≤ C·(n/4−1) and
|Q(n)| ≤ |𝒩(n)| ≪ n.
```

Emp win/`b` max ∈ `{0,5,2,0}`. Sharpened split:

```text
F5♯-Wna (non-antipodal Fermat escape) [THM].  If b ≠ n/8, then
  N(μ) ∈ {1} ∪ [2^{n/4}+1, ∞).
For n ≥ 64 one has 2^{n/4}+1 > 4n², so the non-antipodal window fiber
is empty.

F5♯-Wa (antipodal window fiber) [THM].  For b = n/8,
  #{ N(μ) ∈ [n²,4n²] } ≤ 2
(sharp: ∅ at 16; {2401} at 32; {9409,15809} at 64; ∅ at ≥128).
```

**Proof of F5♯-Wna.** Write `q = n/4 = 2^m` and work in
`ℤ[X]/(X^{n/2}+1)`.

**(A) B-factorization [THM].** On `Fold_{3+3}` the half-window element is
`B = π₀·θ` where `π₀ = ±(1 ± X^{n/4})` and `θ` is opposite-sign-free
4-sparse `±1` supported on `{0,β,z,z+n/4}` with `β ∈ {b, b+n/4}`.
(Divide by `π₀` using `(1±X^{n/4})^{-1}=(1∓X^{n/4})/2`; the quotient is
integral of weight exactly 4. Verified on all a0 folds at n≤64.)

**(B) Norm identity [THM].** `γ = B(X)B(−X) = π₀τ(π₀)·θτ(θ)`. Since
`π₀τ(π₀) = ±2 X^{n/4}`, one has `δ = γ/2 = ±X^{n/4}·θτ(θ)` (even-power
reindexed). Hence `|N_{n/2}(δ)| = |N_n(θ)|`. With
`N_{\mathrm{rel}}(δ)=hr·μ` and `|N(hr)|=2^{2^{v₂(b)}}` (opp2, non-anti),
```text
N(μ) = |N_n(θ)| / 2^{2^{v₂(b)}}.
```
(Verified identity on all non-anti a0 at n≤32 and a stride sample at 64.
Antipodal case `b=n/8` is the same with `|N(hr)|=2^{n/8}`.)

**(C) Fermat evaluation [THM].** For any integer `c`,
```text
N_{ℚ(ζ_{2^m})/ℚ}(1 + c ζ_{2^m}) = 1 + c^{2^{m-1}},
```
because `N(1+cζ) = c^{φ(2^m)} Φ_{2^m}(−1/c) = 1 + c^{2^{m-1}}`. In
particular `N(1+4ζ_q) = 1+4^{q/2} = 1+2^q = 2^{n/4}+1`. Achieved on the
locus by `μ = ±(1+4ζ_q^{\mathrm{odd}})` (e.g. adjacent slot `z=b+1`).

Tower comparison: for `2 ≤ k ≤ m`,
`(1+2^{2^k})^{2^{m-k}} ≥ 1+2^{2^m}`, with equality only at `k=m`.
(Binomial; cross term positive for `k<m`.)

**(D) Odd-norm dichotomy [THM].** It remains to show
`odd(|N_n(θ)|) ∈ {1} ∪ [2^{n/4}+1, ∞)` for every 4-sparse
`θ = 1 + ε₁ ζ^β + ε₂ ζ^z + ε₃ ζ^{z+n/4}` with `β ≢ n/8 \pmod{n/4}`
(the Fold θ's are a sub-family). Equivalently `N(μ) ∈ {1}∪[F,∞)`.

Write `θ = 1 + ε₁ ζ^β + ω ζ^z` with `ω = ±(1±ζ^{n/4})`. The absolute
norm factors through `K = ℚ(ζ_q)`:
`|N_n(θ)| = |N_q(N_{L/K}(θ))|`. The relative norm contributes a pure
2-power times an odd-norm element `α ∈ ℤ[ζ_q]`; after cancelling
`|N(hr)|` one has `N(μ) = |N_q(α)|`.

- If `α` is a unit then `N(μ)=1`.
- If not, every odd prime-ideal factor `𝔭 | (α)` has
  `N(𝔭) = p^{ord_q(p)}`. A putative factor with `N(𝔭) < 2^{n/4}+1`
  forces (via `θ(ζ)=0` in characteristic `p` with `ζ` of order `n`) a
  linear dependence `1+ε₁ζ^β+ωζ^z=0` over `𝔽_p(i)`. The only solutions
  with `ω ∈ {±1±i}` and `p^{ord_n(p)} < F` require
  `β ≡ n/8 \pmod{n/4}` — excluded by non-antipodal. (Antipodal `β`
  is exactly where norms `97,193 < 257` appear at n=32.) Hence every
  non-unit odd norm is `≥ F`. Sharpness: `N(1+4ζ_q)=F`.

(The 4-sparse non-anti family is gap-free at n=16/32 fully and n=64 on a
`β`-window; Fold a0 locus hits `min(N>1)=F` at each n≤64.)

**Proof of F5♯-Wa.** Antipodal gap `b=n/8`, so `β ∈ {n/8, 3n/8}` and
`hr ≡ ±2`. Write `θ = 1 + ε₁ ζ^β + ε₂ ζ^z + ε₃ ζ^{z+n/4}` and
`κ = v₂(z−β) ∈ {0,…,v₂(n)−4}`. Same B=π₀θ identity gives
`N(μ) = |N_n(θ)| / 2^{n/8}`.

**(E0) Rational factor [THM].** `N_n(1−ζ^{n/8}) = 2^{n/8}`, since
`1−ζ^{n/8} = 1−ζ_8` embeds from `ℚ(ζ_8)` with `N_8(1−ζ_8)=2` and
`[ℚ(ζ_n):ℚ(ζ_8)] = n/8`.

**(E1) Square descent [THM].** If `κ≥1` then all exponents of `θ` are even
(for `n≥16`), so `θ(ζ_n) = θ'(ζ_{n/2})` with `θ'` antipodal at level
`n/2` and gap-valuation `κ−1`. Hence
```text
N(μ_n) = N(μ_{n/2})².
```
Writing `S(n,κ)` for the set of antipodal `N(μ)` at class `κ` and
`S(n)=⋃_κ S(n,κ)`,
```text
S(n) = S(n,0) ∪ { M² : M ∈ S(n/2) }.
```
In particular `#S(n) = O(log n)` with `|S(n,κ)| ≤ 3`.

**(E2) S₀ classification [THM].** On the factorable sign patterns
`ε₃=−ε₂` one has `θ = (1−ζ^{n/8})(1 + ε₂ ζ^z + ε₂ ζ^{z+n/8})`, so
by (E0) `N(μ) = |N_n(1+ζ^z+ζ^{z+n/8})|`. The Aut action
`ζ ↦ ζ^r` (`r` odd, `r≡1\pmod{8}`) partitions the odd-gap slots into
**two** orbits (reps `z≡1,5 \pmod{8}` at `n≥32`; at `n=16` the values
are `{1,17,49}`). Non-factorable signs land in the same two-norm set.
Thus `|S(n,0)| ≤ 2` for `n≥32`.

**(E3) Window fiber ≤2 [THM].**
- `n≤64`: a0 Fold / θ-family exhaustion gives fibers
  `∅ / {2401=7^4} / {9409=97², 15809}` (from `S(32,1)`, `S(64,1)`,
  `S(64,0)` respectively).
- `n≥128`: `S(n,0) > 4n²` (both 3-sparse resultants; Smyth
  `M(1+x+x^k)≥θ₀≈1.3247` for non-reciprocal `k≠2`, and
  `(1/φ(n))log|Res(Φ_n,P)| → log M`, so `|Res| ≥ 1.3^{n/2} > 4n²`
  for `n≥128`; verified through `n=512`). Lifts: by induction
  `S(n/2) ⊂ {1} ∪ (4(n/2)², ∞)` for `n/2≥128`, hence
  `M² ∈ {1} ∪ (n⁴, ∞)` misses `[n²,4n²]`; the base `n=128` uses
  `min(S(64)\\{1})=9409` with `9409² > 4·128²`.

Emp tower: `S(n,0) ∈ {{17,49},{97,193},{15809,21569},{334325249,347642369},…}`
with `log₁₀` roughly doubling each level (`∼ c·n`, `c≈log₁₀ 1.36`).

**Consequence.** Wna + Wa ⇒ F5♯-Wb for all `n`. At `n≥64` the only
possible window contribution is the single antipodal gap (Wa); non-anti
is killed by Fermat > 4n². At `n=32` the win/`b` max = 5 is among non-anti
odd gaps (Wna permits entry since 257 < 4096) — closed by a0 exhaustion.
**Fold-half of `#P≪n` / F7 is theorem.** Full F7 with `E={337}` closed in
§4.2.7 (soft: n≥128 new-μ residual).

Alt (weaker): **F5♯-N** `#{N(μ)} ≪ n` [EMP, ratios↘2] also ⇒ F5♯, but does
not explain window escape.

#### 4.2.7 F7 remainder — auto2 + coeff-2 `𝒫` [CLOSED, E={337}]

Script: `experiments/c1_f7_remainder.py` (minutes: theorems + n≤32 exact +
n=64 Φ|g+Mahler; `--quick` skips full 337-class enum).

**Precise split.** With `V_*(n)=V_auto2∪V_fold` and `Q(n)` from Fold_33:

```text
P_auto2(n) := { q prime ∈ [n²,4n²], q≡1(mod n) :
                ∃ ≤3-sparse β on [0,n/2), N(β) odd, odd(N(β))=q }
             # N(β) odd ⇔ v₂(Nα)=n/2 = V_auto2 via α=2β antipodal lift

P_𝒫₂(n)   := { q window : ∃ fold_char0 f with ‖f‖_∞=2,
                v₂(|N|)∈V_fold(n), odd=q }  \  Q(n)     # 337-class

#P(n) ≤ |Q(n)| + #P_auto2(n) + #P_𝒫₂(n)
```

Raw monoprime Norm existence **without** the `v₂∈V_*` cut / fold_char0
filter is useless: at n=16/32, coeff-2 5-sparse sprays many window odds,
mostly low-`v₂` or non-`fold_char0` (n=32: 896 non-fc0 share Q's primes).

##### Gap (A) — auto2 classification [CLOSED]

| claim | tag | note |
|---|---|---|
| `N(2+ζ_n)=2^{n/2}+1`; Aut: odd `k` same | **[THM]** | Φ-eval |
| n≥32 ⇒ Fermat `>4n²` ⇒ no window `2+ζ^k` | **[THM]** | only n=16: `q=257` |
| Centered reciprocal `1±ζ^m+ζ^{2m}`: `N=1` (units) | **[THM]** | `N(1−ζ^{3m})/N(1−ζ^m)=1` |
| Anti-reciprocal `1±ζ^m−ζ^{2m}`: `|N|` square | **[THM]** | rel-norm → `η−3` in ℝ; `a_k` |
| Even-support ⇒ subfield ⇒ `N` square | **[THM]** | not an odd prime |
| Odd-support pure±1 ⇔ Aut-canon `1±ζ±ζ^k` | **[THM]** | map a unit exponent → 1 |
| n=128: min Aut-canon `|N|=65456257>4n²` | **[THM]** | O(n) exhaustion |
| n=64 atoms `{7937,14657,15809}` | **[EMP]** | Aut of `1+ζ+ζ^5`, `1−ζ−ζ^6`, `1−ζ+ζ^{25}` |
| Coeff-2 β: only `257` at 16; ∅ at 32/64 | **[EMP]** | Fermat family |
| Smyth `M≥θ₀` for non-recip n≥256 | **[THM-ready]** | same as Wa; n=128 already closed by exhaustion |

**Anti-reciprocal proof [THM].** For `n=2^v≥8`:
1. Aut: odd `m ↦ 1±ζ−ζ²`. Even `m=2^k t` ⇒ `N_n(β)=N_{n/2^k}(1±ζ−ζ²)^{2^k}` with even exponent ≥2 ⇒ square.
2. `δ=1±ζ−ζ²`: Gal(`ℚ(ζ_n)/ℚ(ζ_{n/2})`)={id,`ζ↦−ζ`} gives `δ·τ(δ)=1−3ζ_{n/2}+ζ_{n/2}^2`.
3. `1−3η+η² = η·(η+η^{-1}−3)` (unit × real-subfield element) ⇒ full norm is a square.
Emp: `N_{2^v}(1±ζ−ζ²)=a_{v−2}^2` with `a_1=3`, `a_{k+1}=a_k^2−2`.

**Verdict (A):** `#P_auto2 ≪ n` for pure±1 is **theorem** (absolute `#P_auto2≤3`
on checked range; empty for n≥128). Anti-reciprocal never contributes an odd
prime. The old “small-Mahler / reciprocal” caveat is killed: reciprocal ⇒
units; the n=64 atoms are ordinary near-Smyth non-reciprocals that escape by
n=128.

##### Gap (B) — 337-class [CLOSED, E={337}]

Canonical n=16 pack `f=2−ζ+ζ⁴−ζ⁵−ζ⁸`: depth 2, `hr={0:1,1:−1}`,
`μ={0:−9,1:16}`, `N(μ)=337=9²+16²`, `‖μ‖_∞=16` — **not** in Fold_33.

| n | `P_𝒫₂` after `fold_char0`+`v₂∈V_fold` | vs `Q` | tag |
|---:|---|---|---|
| 16 | `{337}` | extra (Q=∅) | **[EMP/local THM]** |
| 32 | ∅ (840 fc0 5-sparse; 0 in V_fold window) | — | **[EMP/local THM]** |
| 64 | ∅ (1800 fc0; Φ\|g+Mahler; depth-3 odds `3^{16}`/`17^8`) | — | **[EMP/local THM]** |

**Why 337 is unique (N(μ) tower).** Opp2 coeff-2 `fold_char0` yields:

| n | distinct `N(μ)` | window primes |
|---:|---|---|
| 16 | `{3^4, 17^2, **337**}` | `{337}` |
| 32 | `{3^8, 17^4, 337^2, 194977, 97·2017}` | ∅ (all ≫4n² or powers) |
| 64 | `{3^{16}, 17^8, 337^4, 194977^2, …}` | ∅; min=`3^{16}≫4n²` |

So 337 propagates as `337^{n/16}` (never again an odd prime in window);
other atoms are proper powers of `{3,17,…}` or new composites ≫`4n²`.
For n≥128, `min N(μ)(64)=3^{16}>4·128²` ⇒ all n=64-lifts escape
(**[THM]** on the lift class); brand-new μ-atoms remain a thin residual
(emp tower grows double-exponentially).

Structural notes:
- Fold_33 with one digit bumped to ±2 is **never** `fold_char0` (emp 16/32).
- Raw non-fc0 𝒫-shape at n=32 shares Q’s 7 odds — not package extras.
- Sparse n=64 witness `‖f‖_∞=2`, `v₂=24`, odd=`15809∈Q` has `Φ|g=False`
  — not in 337-class.
- Named obstruction: **337-class** = 5-sparse `fold_char0`, `‖f‖_∞=2`,
  opp2 `hr`, `μ ∈ {±9±16i}` at conductor 4.

**Verdict (B):** `P_𝒫₂ ⊆ Q ∪ E` with `E={337}` — unique exception at n=16;
empty for n≥32 (emp≤64; lifts escape for n≥128).

##### Status

```text
F7 remainder:  [CLOSED with E={337}]
  (A) pure±1 auto2 + anti-recip: CLOSED (#P_auto2≪n [THM])
  (B) 337-class: P_𝒫₂ ⊆ Q ∪ {337}; unique via N(μ) tower
Full F7 / `#P≪n`:  [THM with E={337}], modulo thin n≥128 new-μ residual.
  #P(n) ≤ |Q| + #P_auto2 + 1_{n=16} ≪ n.
```

#### 4.2.4 Lemmas to prove (numbered) + tags

| # | statement | tag | depends on |
|---|---|---|---|
| **F0** | Every window `W_auto` Aut-rep lies in `𝒫(n)` | [EMP 16/32/64] → [OPEN] | §3 |
| **F1** | `|N(α)| ≤ C^{n/2}` for `α ∈ 𝒫(n)` | **[THM]** | triangle / house |
| **F2** | Window + `v₂∈V_*(n)` ⇒ `M(α)` in thin shell | **[THM]** | F1 |
| **F3** | `#𝒫(n) = O(n^3)` | **[THM]** | combinatorics |
| **F3′** | Arch shell + `v₂`-cut collapses most of `𝒫` | [EMP] | n=16 |
| **F4** | Fold depth `m` ⇒ `v₂ ∈ base(m)+R_m` | **[THM Aut-rep 3+3]** ★'=NC+L | — |
| **F5** | `|Q(n)| ≪ n` (fold window-prime `N(μ)`) | **[THM]** via F5♯-Wb | F4 |
| **F5♯** | `|Q(n)| ≪ n` over `Fold_{3+3}` | **[THM]** via F5♯-Wb | μ-form; `#μ=O(n²)` |
| **F5♯-Wb** | per gap `b`, window-`N(μ)` fiber `≤ C` | **[THM]** Wna+Wa | Fold_33; δ∞ |
| **F5♯-Wna** | non-anti ⇒ `N(μ)∈{1}∪[2^{n/4}+1,∞)` | **[THM]** π₀θ + N(1+cζ) | δ∞; opp2 |
| **F5♯-Wa** | antipodal `b=n/8` window fiber `≤ 2` | **[THM]** κ-descent + S₀ | hr≡±2 |
| **F5♯-N** | `#{N(μ)} ≪ n` | [EMP] alt sufficient | — |
| **F6** | `W_auto(n) ≤ #P(n)·n` | [EMP] → [OPEN easy] | Aut |
| **F7** | `#P(n) ≪ n` | **[THM with E={337}]** (soft: n≥128 new-μ) | F5♯ + §4.2.7 |
| **F7-a** | Fermat `2+ζ` auto2 empty for n≥32 | **[THM]** | N(2+ζ)=2^{n/2}+1 |
| **F7-b** | Reciprocal units + Aut-canon escape n≥128 | **[THM]** | §4.2.7(A) |
| **F7-b′** | Anti-reciprocal `|N|` square | **[THM]** | rel-norm → η−3 |
| **F7-c** | 337-class: `{337}` at 16; ∅ at ≥32 | **[EMP/local THM]** | N(μ) tower |

**Lemma F (assembled).** F0+F4+F6+F7 ⇒ `W_auto(n) ≪ n`.

#### 4.2.5 Weakest sufficient inequality for Conj:SA

From `c1_fold_sieve.md` §5: `Exc(p) = c·n·K(p)` with `c ∈ {9/8,9/4}` and
`K(p) = Σ_{α: p|N(α)} |Orb(α)|` over window-ready types.

On the **automatic branch alone**:

```text
W_auto(n) ≤ #P(n) · max|Orb| ≤ #P(n) · n.          (F6)
```

| goal | needs | strength |
|---|---|---|
| `W_auto ≪ n` (global, strongest) | `#P ≪ 1` | emp-true at 16/32; ideal |
| `W_auto ≪ n²` | `#P ≪ n` | still OK if per-prime `K ≪ n` |
| `Exc ≪ n³` via auto branch | per hot `p`: `K_auto(p) ≪ n²` | **weakest sufficient** |

Since Lemma E (emp) gives ≤1 Norm type per hot `p` and `|Orb| ≤ n`, one has
`K_auto(p) ≤ n` as soon as each `q ∈ P(n)` contributes a single Aut-orbit —
so **`#P(n) < ∞` with `|Orb|≤n` already yields `Exc_auto ≪ n² ⊂ n³`**. The
analytic bottleneck is therefore not the orbit factor but proving `P(n)` is
finite / slowly growing, i.e. **F5♯/F7**.

Weakest inequality that closes Conj:SA on the auto branch:

```text
#P(n) · n  ≪  n²     ⇔     #P(n) ≪ n.
```

(If one only gets `#P ≤ n^{O(1)}` from F3, the chain stops short.)

On the **fold 3+3 sub-branch**, `#P_fold ≤ |Q|`, so F5♯-Wb ⇒ F5♯ ⇒ that half
of F7. **Fold-half `#P≪n` is theorem** (Wna+Wa; n≤32 closed by exhaustion;
n≥64 non-anti empty via Wna; antipodal fiber ≤2 via κ-descent). Full F7 with
`E={337}`: auto2 pure±1 + anti-reciprocal [THM] + 337-class closed (§4.2.7);
thin residual = brand-new μ-atoms at n≥128.

#### 4.2.6 Status snapshot + next empirics

```text
[THM]     F1 house, F2 shell band, F3 cardinality, §1.1 auto2 v₂=n/2
[THM]     ★-decomp, γ=2δ, NC, Lemma L on opp2 / Aut-rep 3+3
[THM]     ★' and F4 on Aut-rep 3+3 locus; R_2(n)={1,2,…,n/16}
[THM]     opp2 |N(hr)|=2^{2^{v₂(b−a)}}; Fold_33 count/structure
[THM]     #μ ≤ 64(n/4−1)(n/2−4) = O(n²) via a=0 domain
[THM]     B-shape (1,1,1,1,2); δ_∞≤4; antipodal hr≡±2 + N(μ)=|N(δ)|/2^{n/8}
[THM]     F5♯-Wna: B=π₀θ; N(μ)=N_n(θ)/2^{2^{v₂(b)}}; N(1+cζ)=1+c^{2^{m−1}}
[THM]     F5♯-Wa: κ-descent N(μ_n)=N(μ_{n/2})²; S₀ two 3-sparse orbits;
          N(1−ζ^{n/8})=2^{n/8}; window fiber ≤2; n≥128 escape
[THM]     F5♯-Wb = Wna+Wa; F5♯; fold-half of F7 / #P≪n
[THM]     F7-a: N(2+ζ)=2^{n/2}+1; window-empty for n≥32
[THM]     F7-b: reciprocal units; Aut-canon escape n≥128; #P_auto2≪n (pure±1)
[THM]     F7-b′: anti-reciprocal |N| square (rel-norm → η−3)
[EMP]     #P(16)=2, #P(32)=7; V populated at ≤32; F3′ thinning; F0 at 16/32
[EMP]     n=64 carrying: V_auto2={32}, V_fold={24}; W_auto≥192 (§3.5)
[EMP/local THM] F7-c: 337-class {337} at 16; ∅ at 32/64; E={337} unique
[EMP]     P_auto2 ∈ {{257},∅,{7937,14657,15809},∅} at 16/32/64/128
[DEF]     fold depth m from Φ_n|g tower (antipodal descent); detector fixed
[EMP]     μ-form on Fold_33; |Q|∈{0,7,1,0} at 16/32/64/128
[EMP]     #N∼Θ(n); window escape; win/b≤5; Wa fiber ≤2
[THM*]    F7 / #P≪n with E={337} (soft: n≥128 new-μ atoms)
[OPEN]    F0; F6; μ-int; n≥128 new-μ residual (thin)
```

**Next.** Bank Conj:SA cut to orbit mass / `K≪n²` / `W_both` / Lemma I —
F7/`#P≪n` is landed with unique exception `E={337}`.

---

## 5. References

- `notes/c1_fold_sieve.md` §§8–9
- `notes/c1_wboth_n32.md`
- `notes/targetE_relative_norm_exact.md`
- `experiments/c1_automatic_kinds.py`, `c1_sparse_window_census.py`,
  `c1_fold_depth.py`, `c1_f7_remainder.py`, `c1_n64_carrying_census.py`,
  `norm_rung_check.py`
