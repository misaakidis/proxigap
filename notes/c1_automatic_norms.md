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

**Clean `W_auto` analogue?** Not yet as a multi-package equality like `n=32`.
The high-`v₂` cut collapses to the singleton `{15809}` inside ≤5-sparse.
Proposed `V(64)={17,18,32}` (§4.1) is **empty** on this class — tension with
the `{n/4+1, n/4+2, n/2}` formula. Either (i) fold packages at 64 need
support >5 / larger coeffs, (ii) `V_fold` grows differently (emp top is
`n/2−8=24`, not `n/4+O(1)`), or (iii) `W_auto(64)` is tiny (≤1 package in
sparse class). No Aut-rep `W_auto(64)` ground truth yet.

---

## 4. Lemma F status

**Target.**

```text
W_auto(n) ≤ (# distinct |N| with odd ∈ [n²,4n²]) · max Aut-orbit  ≪ n
```

| component | `n=16` | `n=32` | `n=64` | status |
|---|---|---|---|---|
| `#P(n)` (= `#` window packages) | **2** | **7** | ≥1 sparse (`15809`) | **[THM/EMP]** 16/32; 64 open |
| max Aut-orbit | 16 | 32 | — | **[EMP]** ≤32 |
| `W_auto` | 24 | 224 | — | **[EMP]** exact at ≤32 |
| sparse `v₂`-filter = `W_auto` | **`{5,8}` → `{257,337}`** | **7=7** | **`{24}` → `{15809}`** (no GT) | **[EMP]** §3.3–3.4 |
| proposed `V(n)` | `{5,6,8}` ⊇ emp | `{9,10,16}` ⊇ emp | `{17,18,32}` **empty** ≤5-sp. | **[EMP→conj]** §4.1; 64 tension |
| house / shell band (F1–F2) | — | — | — | **[THM]** §4.2 |
| `#` window primes ≡1 mod n |  — | 23 | **49** | |
| `#` sparse monoprime hits | — | 23/23 | **3/49** | §3.4 |
| General `#P(n) ≪ n` (F5/F7) | — | — | — | **[OPEN]** §4.2 |
| Fold selector F4 (`{+1,+2}`) | — | — | stress at 64 | **[COND/OPEN]** §4.2.3 |

**Net:** Lemma F is **closed at the window** for `n∈{16,32}`: `W_auto` is a
finite list of explicit cyclotomic Norms times orbit size. At `n=32` the list
is recovered by a **sparse + high-`v₂` Norm census** with no reference to
Aut-reps. At `n=64` the same census is thin (3/49 hits) and the lone high
valuation is `v₂=24` at `q=15809`, not the extrapolated `{17,18,32}`. The
general `W_auto(n)≪n` reduces to `#P(n)≪n` via the house/shell sketch (§4.2);
hardest gap is F4+F5 (and correcting `V` if 64 forces it).

### 4.1 `v₂(n)` conjecture — selector `V(n)` [EMP → target THM]

Write `n = 2^v`. Empirically the `W_auto` packages are exactly the sparse
monoprime Norms whose 2-adic valuation lands in a short set `V(n)`:

| `n` | `V(n)` emp | `#packages` | kinds | source |
|---:|---|---:|---|---|
| 16 | `{5, 8}` | 2 | fold `5` + auto2 `8` | §2; targeted check below |
| 32 | `{9, 10}` | 7 | fold only | §3.3 |
| 64 | **`{24}`** (≤5-sparse) | ≥1 | high-`v₂` singleton `15809` | §3.4; proposed `{17,18,32}` empty |

**Proposed formula** (split by kind; **n=64 stress-test**):

```text
V_auto2(n)  = { n/2 }                         # antipodal: |N(α)| = 2^{n/2} |N(β)|, N(β) odd
V_fold(n)   = { n/4 + 1, n/4 + 2 }            # emp window for fold_char0 at 16/32
V(n)        = V_auto2(n) ∪ V_fold(n)
            = { n/4 + 1, n/4 + 2, n/2 }
```

Consistency:

| hypothesis | n=16 | n=32 | n=64 ≤5-sparse | verdict |
|---|---|---|---|---|
| `n/2` (auto2, `N(β)` odd) | 8 ✓ | 16 (no window auto2) | 32 ✗ empty | **structural** §1.1 |
| `n/4+1` (fold) | 5 ✓ | 9 ✓ | 17 ✗ empty | **emp ≤32**; fails at 64 sparse |
| `n/4+2` (fold) | 6 (unpopulated) | 10 ✓ | 18 ✗ empty | **emp ≥32**; fails at 64 sparse |
| `n/2−8` | — | — | **24 ✓** (`15809`) | **new emp at 64** |
| `n/2−1` | 7 ✗ | 15 ✗ | 31 ✗ | reject |
| `φ(n)/2 = n/4` | 4 ✗ | 8 ✗ | 16 ✗ | reject as lone selector |

So `V(n) = {n/4+1, n/4+2, n/2}` matches both windows at 16/32, but the
≤5-sparse census at `n=64` finds **no** hits in that set. The only high
valuation is `v₂=24=n/2−8` at `q=15809` (witness `1−2ζ−ζ⁸−ζ¹⁶+ζ²⁴`). Either
the fold window formula needs a 64-correction, or package-class forms at 64
lie outside ≤5-sparse / `±1,±2`.

**n=16 sparse filter check [EMP].** Naive half-field census
(`support ⊂ [0,8)`, `c1_sparse_window_census.py`) sees `257,337` only at
**low** `v₂` (e.g. `v₂∈{0,1,2,3}`) — it evaluates the half-polynomial in
`ℚ(ζ_16)`, not the automatic lift. With the correct package class:

- **auto2:** antipodal lifts of ≤3-sparse `β` on `[0,8)` → window hits include
  `2^8·257` (and `2^9·257`, `2^9·337` non-monoprime-package noise at higher
  `v₂`, not in `V`);
- **fold:** 5-sparse support in `[0,8]` **including** the half index `8`,
  ≤1 coeff of size 2 → window hits include `2^5·337`.

Filter `v₂ ∈ {5,8}` on that class returns **exactly** `{257,337}` (= `W_auto`
package set). No `C(15,4)` sweep needed.

**Structural reading.** Fold templates carry a visible quarter-period:
`ζ^{n/4}` (`ζ^4` at 16; `ζ^8` at 32), shape `1 − 2ζ ± ζ^{n/4} + ⋯`. The
fold valuations sit at `n/4 + O(1)`; auto2 sits exactly at `n/2` by §1.1.
Why the fold window is `{+1,+2}` rather than a singleton: conditional Lemma F4
(§4.2.3) — residual `v_𝔭(α/λ^{n/4}) ∈ {1,2}` after the forced `n/4` block from
`(2)=𝔭^{n/4}`.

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

#### 4.2.3 Why `V_fold = {n/4+1, n/4+2}` — missing algebraic step

**Background [THM].** In `ℤ[ζ_{2^v}]` (`v≥2`) the prime above 2 is
`𝔭 = (λ)`, `λ = 1−ζ`, with `(2) = 𝔭^{n/4}` and `N(λ) = 2`. Hence
`v₂(|N(α)|)` tracks `v_𝔭(α)` for elements that are a `𝔭`-power times a
`𝔭`-unit.

**Auto2 side [THM].** Antipodal ⇒ `|N(α)| = 2^{n/2}|N(β)|`, so
`v₂ = n/2` whenever `N(β)` is odd. This **exactly** populates the singleton
`V_auto2(n) = {n/2}`.

**Fold side [OPEN → conditional].** Fold templates carry the quarter-period
term `ζ^{n/4}`. Standard 2-adic formula: `v_𝔭(1−ζ^{n/4}) = 2`. The fold
condition (`Φ_n | g`) forces a fixed block of `𝔭`-divisibility of size
`≍ n/4`, but not the full antipodal `n/2`.

**Conjectural mechanism (≤32).**

```text
fold_char0  ⇒  v_𝔭(α) = n/4 + r,   r ∈ {1,2},
```

where the residual `r` is the `λ`-adic valuation of the **unit covolume**
`α / λ^{n/4}` in the first ramified layer. A 2-bit of that quotient selects
`r=1` vs `r=2`. Empty slots allowed (emp: `6` vacant at 16; `16` vacant of
window auto2 at 32).

**Conditional Lemma F4 (fold selector).** *Assume* every window fold package
factors as `α = λ^{n/4} · u` with `u ∈ ℤ[ζ]` and `v_𝔭(u) ∈ {1,2}`. Then
`v₂(|N(α)|) ∈ {n/4+1, n/4+2}`.

**n=64 tension.** Raw ≤5-sparse finds no hits in `{17,18,32}`; high hit is
`v₂=24=n/2−8` at `15809` with witness still of shape
`1−2ζ−ζ^{n/8}−ζ^{n/4}+ζ^{3n/8}` (quarter *and* eighth periods). So either:
(i) F4’s residual `{1,2}` is wrong at 64 and the forced block is larger
(`n/2−O(1)`), (ii) true fold packages need support >5, or (iii) `{15809}`
*is* `W_auto(64)` and `V_*` simply changes. F4 must be stated relative to
the actual package shape, not extrapolated from 16/32 alone.

**Hardest gap.** Prove a uniform formula for `v_𝔭(α)` on fold package-class
`α` (residual confined to a short set), then prove the shell→few-odds
collision (F5). House/shell (F1–F2) are already proof-shaped.

#### 4.2.4 Lemmas to prove (numbered) + tags

| # | statement | tag | depends on |
|---|---|---|---|
| **F0** | Every window `W_auto` Aut-rep lies in `𝒫(n)` (package-class completeness) | [EMP 16/32] → [OPEN] | census; 64 GT open |
| **F1** | `|N(α)| ≤ C^{n/2}` for `α ∈ 𝒫(n)` | **[THM]** | triangle / house |
| **F2** | Window + `v₂∈V_*(n)` ⇒ `M(α)` in `O((log n)/n)`-thin shell | **[THM]** | F1, def of `V_*` |
| **F3** | `#𝒫(n) = O(n^3)` | **[THM]** | combinatorics |
| **F3′** | Arch shell + `v₂`-cut collapses most of `𝒫` (emp 5.6% arch; 2 pkgs) | [EMP] | n=16 check |
| **F4** | Fold ⇒ `v₂` in a short explicit set (`{n/4+1,n/4+2}` at ≤32; TBD at 64) | [COND] / [OPEN] | §4.2.3 |
| **F5** | `#` distinct odd parts of high-`v₂` package Norms in the shell is `≪ n` | [OPEN] | F2+F4 |
| **F6** | `W_auto(n) ≤ #P(n)·n` (orbit size ≤ `n` for package reps) | [EMP] → [OPEN easy] | Aut action |
| **F7** | `#P(n) ≪ 1` or at least `#P(n) ≪ n` | [OPEN] load-bearing | F3′+F5 |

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
finite / slowly growing, i.e. **F5/F7**.

Weakest inequality that closes Conj:SA on the auto branch:

```text
#P(n) · n  ≪  n²     ⇔     #P(n) ≪ n.
```

(If one only gets `#P ≤ n^{O(1)}` from F3, the chain stops short.)

#### 4.2.6 Status snapshot + next empirics

```text
[THM]     F1 house, F2 shell band, F3 cardinality, §1.1 auto2 v₂=n/2
[EMP]     #P(16)=2, #P(32)=7; V populated at ≤32; F3′ thinning; F0 at 16/32
[EMP]     n=64: ≤5-sparse V(64) empty; high v₂=24 at 15809 (§3.4)
[COND]    F4 fold selector (pair at ≤32; formula TBD at 64)
[OPEN]    F5/F7 (#P ≪ n); F0 general; F6 orbit bound; 64 package-class GT
```

**Next empirics** (do not disturb running half-field / sparse jobs): targeted
package-class shapes at 64 (force `ζ^{16}` / antipodal lifts); Aut-rep sample
for `W_auto(64)` ground truth. Light Norm checks only on closed templates
(done above).

---

## 5. References

- `notes/c1_fold_sieve.md` §§8–9
- `notes/c1_wboth_n32.md`
- `notes/targetE_relative_norm_exact.md`
- `experiments/c1_automatic_kinds.py`, `c1_sparse_window_census.py`, `norm_rung_check.py`
