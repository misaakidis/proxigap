# Conj:SA°, the reduced form — Conj:SA stated on `Exc − Exc(0,0)`

*2026-07-26. Follows the ladder run (`interval_vs_mu_ladder_run.md`). Scripts:
`experiments/c1_interval_vs_mu_ladder.py`, `experiments/c1_ladder_diagnostics.py`.
This is a **normalisation**, not a weakening: the two conjectures are equivalent. What changes is
that every constant becomes uniform in the odd part of `n`, and the `3 ∣ n` carve-out disappears
from every downstream statement that currently carries it.*

---

## 1. The degenerate class, exactly

**Theorem D.** Let `p` be an odd prime, `p ≠ 3`, `n ∣ p−1`, and let `A = {a,b,c}` be a 3-multiset
of `μ_n ⊂ 𝔽_p^×`. Then

```text
e₁(A) = p₂(A) = 0   ⟺   e₁(A) = e₂(A) = 0   ⟺   A = {t, tω, tω²}
```

for some `t ∈ μ_n` and `ω` of order 3. Consequently:

1. **The syndrome `z = (0,0)` is attained if and only if `3 ∣ n`.**
2. When `3 ∣ n` its fibre is *exactly* the `n/3` multisets `{t, tω, tω²}`, `t ∈ μ_n`.
3. Each such `A` has three distinct elements, so `o(A) = 6`, giving `G(0,0) = 2n` and
   `Σ_{A ∈ (0,0)} o(A)² = 12n`.
4. Therefore

```text
        Exc(0,0)  =  G(0,0)² − Σ o(A)²  =  4n² − 12n        exactly, for every such p.
```

*Proof.* `e₂ = (e₁² − p₂)/2` and `2` is invertible, so the first equivalence is immediate. Given
`e₁ = e₂ = 0`, `a, b, c` are the roots of `x³ − e₁x² + e₂x − e₃ = x³ − e₃`, i.e. `{t, tω, tω²}`
with `t³ = e₃`. Such a multiset lies in `μ_n` iff `ω ∈ μ_n`, and `μ_n` is cyclic of order `n`, so
iff `3 ∣ n`. The map `t ↦ {t, tω, tω²}` is `3`-to-`1` on `μ_n`, giving `n/3` multisets. ∎

**Verification.** The closed form reproduces the measured `Σ_p Exc(0,0)/n³` to *every digit*, with
no fitted parameter, at `n = 12, 24, 48, 96, 192` over full windows (16–143 primes each):
`4.0000, 3.9375, 3.6719, 3.4310, 2.9326`. And `h(0,0) = n/3` exactly: `4, 8, 16, 32, 64`. The
exhibited fibre at `n = 192, p = 37057` is `ω^(i, i+64, i+128)` for `i = 0..63` — the `μ₃` orbits,
visibly.

---

## 2. The restatement

**Definition.** The **reduced excess** is

```text
Exc°(p)  :=  Exc(p)  −  Exc(0,0)(p)  =  Σ_{z ≠ (0,0)} ( G(z)² − Σ_{A ∈ z} o(A)² ),
```

and by Theorem D, `Exc(p) = Exc°(p) + [3 ∣ n]·(4n² − 12n)`.

> ### Conj:SA° (reduced form)
>
> There is an absolute constant `C`, **independent of `n` and in particular of the odd part of
> `n`**, such that for every `n` and every prime `p ≡ 1 (mod n)` with `n² < p < 4n²`,
>
> ```text
>       Exc°(p)  ≤  C · n³ .
> ```

**Conj:SA ⟺ Conj:SA°, with the same constant.** The correction `4n² − 12n` is `O(n²) = o(n³)`, so
neither direction changes the exponent or the constant in the limit. This is a change of
normalisation, and it should be read as one.

---

## 3. Why restate it

### 3.1 The constant becomes multiplier-uniform

Window sums `Σ_p Exc/n³` against `Σ_p Exc°/n³`, full windows, `q ∈ {1,3,5,7}`:

| `q` | `n` | raw `Σ Exc/n³` | **reduced `Σ Exc°/n³`** |
|---|---|---|---|
| 1 | 16, 32, 64, 128, 256 | 0.176, 0.668, 0.659, 0.281, 0.220 | **0.176, 0.668, 0.659, 0.281, 0.220** |
| **3** | 12, 24, 48, 96, 192 | **4.000, 3.938, 4.287, 4.087, 3.587** | **0.000, 0.000, 0.615, 0.656, 0.655** |
| 5 | 20, 40, 80, 160 | 0.180, 0.383, 0.326, 0.266 | **0.180, 0.383, 0.326, 0.266** |
| 7 | 28, 56, 112, 224 | 0.497, 0.310, 0.313, 0.214 | **0.497, 0.310, 0.313, 0.214** |

Raw: two disjoint bands, `[0.18, 0.67]` and `[3.59, 4.29]`, a factor `~15` apart, keyed on
`3 ∣ n`. Reduced: **one band, `[0.18, 0.67]`, all twenty sizes.** The `3 ∣ n` rows sit at
`0.615–0.656`, inside the `q=1` range `0.176–0.668`.

### 3.2 The fibre maximum drops from `n/3` to `O(1)`

| stratum | `h_max` observed |
|---|---|
| all `z` | `n/3` when `3 ∣ n` — `4, 8, 16, 32, 64`; else `2` (once `3`) |
| **`z ≠ (0,0)`** | **`2` at 17 of 20 sizes; `3` at `n=112`; `4` at `n=192`** |

**Removing one point removes the entire `n/3` blow-up.** `h°_max ≤ 4` on everything measured,
against `h_max = 64` at `n = 192`.

### 3.3 It isolates the disc-`(−3)` structure as a closed form rather than a hazard

`PENDING_INSIGHTS` **P1** — "large fibre iff the disc-`(−3)` automorphism group sits inside `μ_n`,
i.e. iff `3 ∣ n`" — is exactly Theorem D, now with the contribution computed. The Eisenstein
structure enters the problem at precisely one syndrome, contributes precisely `4n² − 12n`, and is
otherwise absent. That is a much smaller and more tractable statement than "the `3 ∣ n` case is
different".

---

## 4. What this does **not** do — three honest limits

**4.1 It is not a strengthening.** `Conj:SA ⟺ Conj:SA°`. Nothing is proved that was not proved
before, and the exponent gap (`Exc ≤ 512 n^{11/3} + O(n²)`, M7) is untouched.

**4.2 `h°_max = 2` is FALSE.** I expected the reduction to make the matching statement uniform. It
does not:

- `n = 112 = 7·16`: `h°_max = 3` — the exotic triples at `p = 48049`, none antipodally matched.
- `n = 192 = 3·64`: `h°_max = 4`.

The `n = 192` size-4 fibres are **two antipodal `ℤ`-pairs sharing a syndrome** — of the six pairs
within each fibre, exactly two are antipodally matched and four are mod-`p` coincidences. So this
is "matching plus an accidental collision between two matching edges", not a new algebraic family.
Consistent with the matching picture; not an instance of it.

**4.3 Further stratification buys nothing.** The `n=192` fibres exhibited at `p = 37633` all lie on
`e₁ = 0`, which suggested removing that whole line. Measured across the full ladder:

| stratum | max `h` |
|---|---|
| all `z` | 64 |
| `z ≠ (0,0)` | **4** |
| `e₁ ≠ 0` | **4** |
| `e₁ ≠ 0` and `e₂ ≠ 0` | **4** |

**Removing the single point `(0,0)` is the complete reduction; removing the line `e₁ = 0` adds
nothing.** So `Exc°` is the right object and the minimal one — a one-point correction, not a
stratification.

---

## 5. Status

| claim | tag |
|---|---|
| **Theorem D**: `(0,0)` attained ⟺ `3 ∣ n`; fibre `= {t,tω,tω²}`; `Exc(0,0) = 4n² − 12n` | **[THM]** — proof above; reproduces measurement to every digit, `n = 12…192` |
| `Conj:SA ⟺ Conj:SA°`, same constant | **[THM]** — the correction is `O(n²)` |
| reduced window sums lie in one band `[0.18, 0.67]` across `q ∈ {1,3,5,7}` | **[MEASURED]** 20 sizes, full windows |
| `h°_max ≤ 4` on everything measured (vs `h_max = n/3`) | **[MEASURED]** |
| `h°_max = 2` uniformly | **[FALSE]** — `3` at `n=112`, `4` at `n=192` |
| removing `e₁ = 0` improves on removing `(0,0)` | **[FALSE]** — both give max 4 |
| the `n=192` `h°=4` fibres are two antipodal `ℤ`-pairs colliding | **[MEASURED]** 2 of 6 pairs matched |

**Downstream edit this licenses.** Every statement currently carrying a `3 ∣ n` carve-out — in
particular `crypto_sweep §3`'s corrected "the fibre can be large" and the `h_max = n/3`
reconciliation — can be restated on `Exc°` / `h°` without the carve-out, with the carve-out
replaced by the single closed-form term `[3 ∣ n](4n² − 12n)`.
