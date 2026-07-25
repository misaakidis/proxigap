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
loose (22 candidates → 4 packages).

---

## 4. Lemma F status

**Target.**

```text
W_auto(n) ≤ (# distinct |N| with odd ∈ [n²,4n²]) · max Aut-orbit  ≪ n
```

| component | `n=16` | `n=32` | status |
|---|---|---|---|
| `#` window Norm packages | **2** | **7** | **[THM/EMP]** closed forms |
| max Aut-orbit | 16 | 32 | **[EMP]** |
| `W_auto` | 24 | 224 | **[EMP]** exact |
| sparse `v₂`-filter = `W_auto` | — | **7=7** | **[EMP]** §3.3 |
| `# distinct \|N\|` (all automatic) | 22 | — | n=16 closed; n=32 full list [OPEN] |
| General `# packages ≪ n` | — | — | **[OPEN]** |

**Net:** Lemma F is **closed at the window** for `n∈{16,32}`: `W_auto` is a
finite list of explicit cyclotomic Norms times orbit size. At `n=32` the list
is recovered by a **sparse + high-`v₂` Norm census** with no reference to
Aut-reps. The general `W_auto(n)≪n` still needs a uniform bound on how many
`q` admit `|N|=2^{n/2−O(1)}·q` for sparse `f`.

**Remaining gaps for `W_auto ≪ n`:**

1. Prove `#` window packages / high-`v₂` sparse Norms grows as `n^{o(1)}`
   (emp: 2 at 16, 7 at 32).
2. Identify the correct `v₂`-window as a function of `n` (emp: `{5,8}` at
   n=16; `{9,10}` at n=32).
3. `W_both` branch: classified at n=16 (0) and n=32 (4) — Ker(Norm) cut
   (`c1_wboth_n32.md`).

---

## 5. References

- `notes/c1_fold_sieve.md` §§8–9
- `notes/c1_wboth_n32.md`
- `notes/targetE_relative_norm_exact.md`
- `experiments/c1_automatic_kinds.py`, `c1_sparse_window_census.py`, `norm_rung_check.py`
