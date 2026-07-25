# Equality-locus Norms — both with `|Nα| = M_{n/2}(α)`

*2026-07-25. Parent: `c1_square_link.md` §§6–7. Parallel to
`c1_automatic_norms.md` (Lemma F) for the `W_both` branch.
Script: `experiments/c1_equality_norms.py`.*

---

## 0. Verdict

The Norm-1 / equality locus (`kind=both` and `|Nα|=M_{n/2}(α)`) is
**Norm-rigid**: few distinct absolute Norms, odd parts from a short list of
small cyclotomic / Fermat-type integers. At `n=16` **every** monoprime odd
part lies **strictly below** `n²` → `W_both(16)=0`. At `n=32` the same
mechanism produces only **4** window primes (`1217,1249,1409,2113`), matching
the full `W_both` census.

Rarity of `W_both` is the **odd-part window cut** on a short Norm list — same
shape as Lemma F for automatic kinds.

---

## 1. Full census `n=16`

| quantity | value |
|---|---|
| equality both | 6 805 (16.0% of all both) |
| **#distinct `|Nα|`** | **14** |
| **#distinct odd** | **5** (`1,17,49,81,97`) |
| odd=`1` | 5 113 |
| monoprime | 1 648 |
| **window-ready** | **0** |
| mono `odd/n²` | max `0.379` (`q=97`); **100% `<1`** |

### Complete `|N|` list

| `|Nα|` | factor | `#reps` | odd |
|---|---|---:|---|
| 2 | `2` | 1200 | 1 |
| 4 | `2²` | 1561 | 1 |
| 8 | `2³` | 832 | 1 |
| 16 | `2⁴` | 952 | 1 |
| 32 | `2⁵` | 320 | 1 |
| 64 | `2⁶` | 182 | 1 |
| 256 | `2⁸` | 66 | 1 |
| 34 | `2·17` | 1056 | 17 |
| 68 | `2²·17` | 320 | 17 |
| 136 | `2³·17` | 192 | 17 |
| 272 | `2⁴·17` | 64 | 17 |
| 98 | `2·7²` | 32 | 49 |
| 324 | `2²·3⁴` | 12 | 81 |
| 194 | `2·97` | 16 | 97 |

Odd parts `{1,17,49,81,97}` overlap heavily with the automatic Norm list
(`c1_automatic_norms.md`: 17, 49, 81, 97 appear there too). No Fermat window
prime (`257`) appears on the equality both locus at `n=16`.

---

## 2. Sample `n=32` (~7.6k equality reps)

| quantity | value |
|---|---|
| #distinct `|N|` in sample | 50 |
| #distinct odd | 20 |
| odd=`1` | ~72% |
| window monoprime types hit | **exactly** `{1217,1249,1409,2113}` |

Most mass sits at odd `/n² < 1` (`97,193,257,289,…`). Window hits in-sample
are only the four known `W_both` packages (`2^a·q` with those `q`). Composite
odds in `[n²,4n²]` (`47²,7⁴`) occur but are not monoprime / not carrying-ready.

**Closed forms for the 4 window packages:** see `c1_wboth_n32.md` §1.1
(e.g. `|N(1+ζ+ζ²−ζ³)|=2³·2113`, `|N(1+ζ+ζ²+ζ⁴+ζ⁵)|=1409`).

---

## 3. Lemma I (target)

**Lemma I.** The set

```text
{ |N(α)| : kind=both, |Nα|=M_{n/2}(α) }
```

has size `≪ n` (or `n^{o(1)}`), and every odd part is a product of primes from
a cyclotomic/Fermat list of height `≪ n²` controlled by the half-field. In
particular

```text
W_both(n) ≤ (#equality Norm types with monoprime odd ∈ [n²,4n²]) · (max orb)
```

is `O(1)` or `≪ n` once the list is classified — same proof shape as Lemma F.

**Classification at n=16 (2026-07-25).** All **14** `|N|` matched to closed
templates in §1.1 — **[THM/EMP] complete**. General list-size bound still
`[OPEN]`.

### 1.1 Closed forms [THM/EMP]

Building blocks (Norms in `ℤ[ζ_16]`, same as automatic list plus one):

| element | `|N|` |
|---|---|
| `1+ζ` | 2 |
| `1+ζ²` | 4 |
| `1+ζ⁴` | 16 |
| `2` | 256 |
| `1+ζ+ζ³` | 17 |
| `1+ζ+ζ⁷` | 49 |
| `1+ζ²+ζ⁶` | 81 |
| **`1+ζ+ζ³+ζ⁷`** | **194 = 2·97** |

Equality Norms are `2^a` times these (or the element itself):

| `|Nα|` | closed form | odd | `#reps` |
|---|---|---:|---:|
| 2 | `N(1+ζ)` | 1 | 1200 |
| 4 | `N(1+ζ²)` | 1 | 1561 |
| 8 | `2·N(1+ζ²)` | 1 | 832 |
| 16 | `N(1+ζ⁴)` | 1 | 952 |
| 32 | `2·N(1+ζ⁴)` | 1 | 320 |
| 64 | `2²·N(1+ζ⁴)` | 1 | 182 |
| 256 | `N(2)` | 1 | 66 |
| 34 | `2·N(1+ζ+ζ³)` | 17 | 1056 |
| 68 | `2²·N(1+ζ+ζ³)` | 17 | 320 |
| 136 | `2³·N(1+ζ+ζ³)` | 17 | 192 |
| 272 | `2⁴·N(1+ζ+ζ³)` | 17 | 64 |
| 98 | `2·N(1+ζ+ζ⁷)` | 49 | 32 |
| 324 | `2²·N(1+ζ²+ζ⁶)` | 81 | 12 |
| 194 | `N(1+ζ+ζ³+ζ⁷)` | 97 | 16 |

Max odd part `97 < n²=256` ⇒ no window-ready both. The new template
`1+ζ+ζ³+ζ⁷` is the only equality block absent from the pure automatic list
(`c1_automatic_norms.md`); all others are shared cyclotomic atoms.

Verify: `python3 experiments/c1_equality_norms.py 4 --verify`.

---

## 4. Unified picture for `W(n)`

```text
W = W_auto + W_both
```

| branch | locus | Norm rigidity | window at n=16 | window at n=32 |
|---|---|---|---|---|
| `W_auto` | `auto2`/`fold_char0` | ≤22 Norms | 2 types (`257,337`) | **7 fold_char0** (closed forms) |
| `W_both` | equality / Ker(Norm) | **14 Norms, closed forms** | **0** | 4 types |

Both branches are short-list Norm phenomena built from the same cyclotomic
atoms (`1+ζ^k`, `1+ζ+ζ^j`, …). Conj:SA ← classify those atoms' odd parts vs
`[n²,4n²]`.

---

## 5. Sparse low-`v₂` → equality cut at `n=32` [EMP]

See full writeup: `c1_wboth_n32.md` §6. Script:
`experiments/c1_wboth_equality_filter.py`.

Among sparse monoprime Norms with `v₂∈{1,2,3}` (22 window primes), the
equality / Ker(Norm) condition `|Nα|=M_{n/2}` does **not** hold on the
sparse digit vectors themselves (0/22). It holds on 3+3 Aut-rep lifts of
the four closed-form packages. Emp proxy without Aut sweep: keep only the
exact packages `{(1217,2),(1249,2),(1409,1),(2113,3)}` — cuts **22→4**.

Lore extras `{1153,2017,2657}` sit in the low-`v₂` 22 but have no equality
lift / no `W_both` package.

---

## 6. Status

| claim | tag |
|---|---|
| n=16 equality: 14 Norms, 5 odds, 0 window | [EMP] |
| **n=16 equality closed forms (14/14)** | **[THM/EMP] §1.1** |
| mono odds all `<n²` at n=16 | [EMP] |
| n=32 window types = 4 known packages | [EMP] |
| **sparse low-`v₂` 22→4 via exact packages** | **[EMP]** `c1_wboth_n32.md` §6 |
| sparse `|N|=M` alone | **0 hits** (wrong class) [EMP] |
| Lemma I general (list size `≪n`) | [OPEN] |

See `c1_square_link.md` §7; `c1_wboth_n32.md`; `c1_automatic_norms.md`.
