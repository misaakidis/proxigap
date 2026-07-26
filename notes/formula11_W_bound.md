# Remaining Formula 11 gate: bound `W⁺`

**Date:** 2026-07-26
**Status:** Theorem P (partner bound) `[THM]`; Conj:SA with `C=24` under restricted `F≤2`.
**Depends on:** `formula11_Surv_affine.md` (S₁₆)
**Script:** `experiments/formula11_Wplus_partners.py`

---

## Decomposition with constants

Each `w ∈ W⁺` produces `K_w ≤ |Surv(w)| ≤ 16` colliding pairs at level `n` (sign lifts), and each
pair contributes `2 o(A)o(B) ≤ 72` to `Exc`.  Branch `(i)` is `O(n²)`.  Hence

```text
Exc ≤ O(n²) + 72 · 16 · |W⁺| = O(n²) + 576 |W⁺|.
```

Measured: `Exc/|W⁺| ∈ {72, 144, 256}` on pure branch-(ii) primes (exactly matching
`2·o·o'·K_w` with `o=6` and `K_w ∈ {1,2}`).

So Conj:SA ⇔ `|W⁺| = O(n³)`.

---

## Theorem P (partner bound) `[THM]`

Write `partners(U) = #{V ≠ U : ΣV=ΣU and im L_U ∩ im L_V ≠ ∅}`.

> **Theorem P.** For every `U ∈ Sym³(μ_m)`,
> ```text
> partners(U)  ≤  4 · (F_U − 1)_+ ,
> ```
> where `F_U = max { N(e₁,e₂) : e₁ ∈ im L_U, e₂ = (e₁² − ΣU)/2 }` and `N` is the number of
> 3-multisets in `μ_n` with the given elementary data.
>
> **Corollary P₄.** If `F_U ≤ 2`, then `partners(U) ≤ 4`.

### Proof

Global flip on roots of `U` sends `t ↦ −t` and preserves `im L_U`.  For each `t ∈ im L_U`,
```text
e₂(t) = (t² − ΣU)/2
```
depends only on `t²`.  Hence the relevant fibres are indexed by at most **four** square-classes
`τ ∈ {t² : t ∈ im L_U}` (since `|im L_U| ≤ 8` and comes in `±` pairs).

Fix a representative `t` with `t² = τ`.  The fibre at `(t, e₂(t))` has size `N ≤ F_U`.  One of its
multisets (if `N ≥ 1`) is a signed lift of `U`; the other `N−1` square to candidate partners `V`.
The fibre at `−t` is `{−A : A in fibre at t}` and contributes the **same** squares.  Distinct
`τ` give distinct `e₂`, hence disjoint partner pools.  Summing over `≤ 4` classes yields
`partners(U) ≤ 4(F_U − 1)`. □

### Measurement

| regime | max `partners(U)` |
|---|---|
| window `n≤64` | **2** (only at `p=7937`; else 1) |
| window `n=128` (sample) | **1** |
| below window `n=32` | **4** |
| far below (`n=16,p=17`) | **6** (requires `F_U ≥ 3`) |

Bound `partners ≤ 4(F_U−1)`: no violations in window spot-checks.  Absolute `partners ≤ 4` fails
off-window when `h ≥ 3` fibres appear — consistent with Theorem P, not with a blanket `≤4`.

---

## Corollary: Conj:SA under restricted fibre bound `[THM conditional]`

Assume `F_U ≤ 2` for every `U ∈ Sym³(μ_m)` (i.e. Theorem H only on the `≤4` L-fibres of each
`U` — the fibres that can meet `W⁺`).  Then `partners ≤ 4`, so

```text
|W⁺|  ≤  (1/2) · 4 · M  =  2 · binom(m+2, 3)  ≤  m³/3  ≤  n³/24
```
with `M = #Sym³(μ_m)`.  Therefore
```text
Exc  ≤  O(n²) + 576 · (n³/24)  =  O(n²) + 24 n³.
```

> **Conj:SA holds with `C = 24`** under the restricted hypothesis `F_U ≤ 2`.

This is weaker than full Theorem H / H_dist (only special fibres), but occupancy still predicts
`F ≥ 3` for large `n` on *some* fibres; whether L-fibres are protected is open.

---

## What is still free / still open

| piece | status |
|---|---|
| S₁₆ (`\|Surv\|≤16`) | **[THM]** |
| Theorem P (`partners ≤ 4(F−1)`) | **[THM]** |
| `F_U ≤ 2` on L-fibres | **OPEN** (measured in window; predicted to fail eventually if L-fibres behave like generic fibres) |
| unconditional `\|W⁺\| = O(n³)` | **OPEN** — needs either restricted H or a different average over `F_U` |
| raw `\|W\|` birthday | insufficient alone (`Θ(m⁴)`) |

### Average route (no pointwise `F≤2`)

```text
|W⁺| ≤ 2 Σ_U (F_U − 1)_+  ≤  2 Σ_{τ-classes} (N_τ − 1)_+.
```
Each colliding fibre of size `N` contributes `N−1` to the sum for each of its `U`-sides' matching
`τ`-class.  Relating this sum to `Σ N(N−1)` (i.e. to `Exc`) without losing the factor that Conj:SA
needs is the remaining analytic step — essentially packaging Formula 11 so the bound is self-closing.

---

## Translation structure `[THM + MEASURED]`

**Lemma (translation).** Index `μ_m = {ω^{2i} : i ∈ ℤ/m}`.  For `t ∈ ℤ/m`,
```text
Σ(U+t) = ω^{2t} Σ U,    im L_{U+t} = ω^t · im L_U.
```
Hence `{U,V} ∈ W⁺` iff `{U+t, V+t} ∈ W⁺`.  Stabilizers are size `∈{1,2}` by the same
3-multiset argument as Theorem O, so every translation-orbit has size `∈ {m, m/2}`.

**Measurement (cyclic indexing — not value-sorted):** `|W⁺|` is a union of full orbits of size
`m = n/2` with `#orbits ∈ {1,2}`:

| n | `|W⁺|` | `#orbits` | orbit size |
|---|---|---|---|
| 16 | 8 | 1 | 8 |
| 32 | 16–32 | 1–2 | 16 |
| 64 | 32–64 | 1–2 | 32 |
| 64 (`p=7937`) | 288 | 9 | 32 |

So typically `|W⁺| ∈ {n/2, n}`; the outlier `288 = 9·32` at `p=7937` still has orbit size 32
with 9 orbits.  **Conjecture W⁺′:** `#orbits = O(1)` (or `O(n^ε)`), giving `|W⁺| = O(n)`.

*(Experiment caveat: indexing `μ_m` by sorted field values breaks the cyclic action; scripts must
use `μ_m[i] = ω^{2i}`.)*
