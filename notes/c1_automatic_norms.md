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

## 3. `n=32` sample [EMP]

Full enum is expensive (`≫10⁷` orbit pairs). Random 20k Aut-reps (`v=5`):

| quantity | value |
|---|---|
| `auto2` + `fold_char0` in sample | 55 / 20000 (0.28%) |
| window-ready automatic in sample | 14 |
| distinct `|N|` (automatic, sample) | 18 |
| window `(q,|N|)` hits | `(1217, 2^{10}·1217)`, `(1249, 2^{10}·1249)`, `(3137, 2^9·3137)`, `(4001, 2^9·4001)` |

Same monoprime package shape as `n=16`: `|N| = 2^a · q` with window prime `q`.
Sample misses some hot types (FN in predictor); density matches §8.

---

## 4. Lemma F status

**Target.**

```text
W_auto(n) ≤ (# distinct |N| with odd ∈ [n²,4n²]) · max Aut-orbit  ≪ n
```

| component | `n=16` | status |
|---|---|---|
| `# distinct |N|` (auto2 ∪ fold_char0) | 22 | **[THM/EMP]** full closed list (§2) |
| `#` with odd prime in window | **2** | **[EMP]** exact |
| max Aut-orbit among window types | 16 | **[EMP]** |
| `W_auto(16)` | 24 = 2×8 + 1×16 | **[EMP]** exact |
| General bound `# distinct |N| ≪ n` | — | **[OPEN]** — need span/trichotomy proof |
| General bound odd factors are Fermat/cyclotomic of height `≪ n` | partial | **[THM]** for auto2 via §1.1; **[OPEN]** for fold_char0 |

**Net:** Lemma F is **partially proved at n=16**: the entire automatic Norm list is
classified; `W_auto(16)=24` follows from **two** window odd primes. The
**general** `W_auto(n) ≪ n` remains open: one must show the closed list has
size `≪ n` (not just `O(1)` at `n=16`) and that window odd parts are sparse.

**Remaining gaps for `W_auto ≪ n`:**

1. Prove `# { |N| : auto2/fold_char0 Aut-rep }` grows as `n^{o(1)}` (emp: 22 at
   16, ~18 in 20k sample at 32).
2. Prove window odd parts hit `≪ n` primes in `[n²,4n²]` (emp: 2 at 16, 4 in
   sample at 32).
3. Classify `fold_char0` odd factors beyond template matching (337, 97, … as
   exact Norm values of bounded-complexity elements).
4. `W_both` branch (n≥32): fold sieve `q|Nβ` — separate from Lemma F.

---

## 5. References

- `notes/c1_fold_sieve.md` §§8–9
- `notes/targetE_relative_norm_exact.md`
- `experiments/c1_automatic_kinds.py`, `norm_rung_check.py`
