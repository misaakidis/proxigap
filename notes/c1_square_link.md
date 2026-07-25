# Square-link identity: `|N(β)| = |N(α)|²` on fold-OK both

*2026-07-25. Parent: `c1_wboth_n32.md`, `c1_fold_sieve.md` §2.1/§9.
Sharpens the `q²|Nβ` pattern to an exact Norm identity.*

---

## 0. Verdict

For `kind=both` with monoprime `odd_part(Nα)=q`, fold OK is essentially
equivalent to the integer identity

```text
|N(β)| = |N(α)|²
```

where `β` is the doubled digit vector (second power-sum form). All four
window-ready `both` types at `n=32` satisfy it exactly; a 5 000-sample among
all monoprime-`both` gives agreement **99.96%** with `q|Nβ` (2 exceptions,
both at `q=97` below the Conj window, with `q|Nβ` but not a pure square).

Consequently the emp pattern `q²|Nβ` is the monoprime special case:
`Nα=2^a q` ⇒ `Nβ=2^{2a} q²`.

---

## 1. Window packages (`n=32`) — exact squares

| `q` | `|Nα|` | `|Nα|²` | `|Nβ|` | equal? |
|---|---|---|---|---|
| 1217 | 4868 = `2²·1217` | 23 697 424 | 23 697 424 | ✓ |
| 1249 | 4996 = `2²·1249` | 24 960 016 | 24 960 016 | ✓ |
| 1409 | 2818 = `2·1409` | 7 941 124 | 7 941 124 | ✓ |
| 2113 | 16904 = `2³·2113` | 285 745 216 | 285 745 216 | ✓ |

Sample digit vectors (one Aut-rep each): all 6-sparse `±1` on two triples;
`g=double(f)` is 5- or 6-sparse. Not equal to the digit vector of `α²` in the
`ζ`-basis — so `β ≠ α²` as cyclotomic integers, but their **absolute Norms**
match `Norm(α)²`.

---

## 2. Near-iff with `q|Nβ` [EMP]

Random Aut-reps at `n=32`, `kind=both`, monoprime odd (`n=5000`):

| event | count |
|---|---|
| `|Nβ|=|Nα|²` | 91 |
| `q\|Nβ` | 93 |
| both | 91 |
| square ¬ div | **0** |
| div ¬ square | **2** (both `q=97`) |
| neither | 4907 |

**Agreement 99.96%.** The two exceptions have `q|Nβ` with extra odd factors
in `Nβ` (not a pure square of `Nα`).

**Lemma G (target [THM]).** For `kind=both` and `odd_part(Nα)=q` prime,

```text
q | N(β)   ⟺   |N(β)| = |N(α)|²
```

except possibly a thin set of small `q` (emp: only `q=97` seen). On the Conj
window `q∈[n²,4n²]` the exception set is empty at `n=32` (384/384 squares).

---

## 3. Heuristic why Norms square

Algebraic numbers: if `β = α · σ(α)` for some `σ ∈ Gal(ℚ(ζ_n)/ℚ)`, then
`Norm(β)=Norm(α)²` identically. Doubling `e ↦ 2e` is **not** a Galois
element of `ℚ(ζ_n)` (`2` not in `(ℤ/n)ˣ`), but is the restriction /
evaluation map `α(ζ) ↦ α(ζ²) ∈ ℚ(ζ_{n/2})`. So the identity is not the
naive `β=α²`, nor a raw Gal-product inside `ℚ(ζ_n)`; it is a special
relation between `Norm_{ℚ(ζ_n)/ℚ}(α)` and `Norm_{ℚ(ζ_n)/ℚ}(α(ζ²))`
on a thin locus of digit vectors.

**Target:** characterize digit vectors with
`Norm(α(ζ²)) = Norm(α)²` — that is exactly the fold-OK both locus.

---

## 4. Consequences for Conj:SA

1. **Fold sieve rephrasing.** On `both` + monoprime,
   `P(fold OK) = P(|Nβ|=|Nα|²)`. Emp ~0.33% at window scale (`n=32`).
2. **Square-link explained.** `q²|Nβ` is forced by the Norm-square identity
   once `Nα=2^a q` — no longer an independent mystery.
3. **Proof path.** Bound the number of Aut-reps with `Norm(α(ζ²))=Norm(α)²`
   and `odd_part(Nα)∈[n²,4n²]`. At `n=32` that set has size **384** from
   **4** Aut-orbits — same rigidity as automatic Norms (few types).
4. **`W(n)≪n` recalibration.** `W(32)/n=19` vs `W(16)/n=1.5`. Per-prime
   orbit mass stays `O(n)` (`≤128` reps at one `q`, orb≤16). Conditional
   Conj:SA should use
   `max_p K(p) ≪ n²` or `max_p (#ready types at p)·|Orb| ≪ n²`,
   not global `W(n)≪n` alone. Emp `Exc(1217)=4608 ≪ n³=32768`.

---

## 5. Status

| claim | tag |
|---|---|
| `|Nβ|=|Nα|²` on all 4 window both types | [EMP] exact |
| near-iff with `q|Nβ` (99.96% sample) | [EMP] |
| **`|Nβ| = M_{n/2}(α)²` always** | **[THM] §6** |
| fold OK ⟺ `|Nα| = M_{n/2}(α)` (window) | [EMP] §6; [OPEN] exceptions |
| Lemma G on Conj window | [OPEN] prove equality locus |
| digit-vector locus of `\|Nα\|=M_half` | [OPEN] |

Script: `experiments/c1_square_link_verify.py`.

---

## 6. Half-field factorization [THM]

Let `η = ζ_n²` (order `n/2`), and write

```text
α = Σ_e f_e ζ_n^e ∈ ℤ[ζ_n],
α_η := Σ_e f_e η^e ∈ ℤ[η] ≅ ℤ[ζ_{n/2}],
M_{n/2}(α) := |Norm_{ℚ(ζ_{n/2})/ℚ}(α_η)|.
```

The doubled digit vector `g` represents the same element as `α_η` inside
`ℚ(ζ_n)`: `Σ g_k ζ_n^k = Σ f_e ζ_n^{2e} = α_η`. Since
`[ℚ(ζ_n):ℚ(ζ_{n/2})]=2` and `α_η ∈ ℚ(ζ_{n/2})`,

```text
|N(β)| := |Norm_{ℚ(ζ_n)/ℚ}(α_η)|
        = |Norm_{ℚ(ζ_{n/2})/ℚ}(α_η)|²
        = M_{n/2}(α)².
```

**Theorem H.** For every digit vector (in particular every `kind=both` Aut-rep),
`|N(β)|` is a perfect square and equals `M_{n/2}(α)²`.

*Verified emp:* 3000/3000 random `both` at `n=32`.

**Corollary.** The Norm-square identity `|N(β)| = |N(α)|²` is equivalent to

```text
M_{n/2}(α) = |N(α)|
```

i.e. the half-field Norm of the restricted element equals the full Norm of `α`.

**Emp on fold-OK:** among monoprime-`both` with `q|Nβ`, `M_half = |Nα|` in
198/200 samples; the 2 failures are the `q=97` exceptions (below window),
where `q|Nβ` but `M_half ≠ |Nα|` (so `|Nβ| ≠ |Nα|²`).

**Lemma G′ (rephrased).** On the Conj window, fold OK for `both` ⟺
`M_{n/2}(α) = |Norm_{ℚ(ζ_n)/ℚ}(α)|`.

This is the precise arithmetic locus: **full Norm equals half-field Norm**.
(Always `|Nβ|=M²`; the rare event is `|Nα|=M`.)

**Why this helps.** Relative-norm tower already compares levels `n` and `n/2`.
Fold OK is the event that descending one rung does not change the absolute
Norm — a rigidity condition on `α`, not an independent divisibility by `q`.
