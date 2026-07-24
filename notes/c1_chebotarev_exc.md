# Chebotarev §1 — Exc as Frobenius / relative-norm vanishing

*2026-07-24. Inspiration menu item 1. Parents: `c1_inspiration_menu.md` §1,
`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`,
`variance_of_excess.md`, Part I Conj:SA. Script: `experiments/c1_chebotarev_probe.py`.*

---

## 0. Verdict

Individual accident classes are **cross-prime sparse** (`max_hits = 1`).
Hot-prime “packages” look like many classes firing together, but in char-0
they are **Aut-orbits of one (rarely two) monoprime Norm type(s)**
`N(α)=2^a·p` (§6) — not independent joint Frobenius of many `α`.
`Var_p[Exc]` is therefore governed by the law of `odd_part(N(α))` and orbit
size, not by pair-correlation of distinct splitting conditions.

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
2. ~~Classify hot primes~~ → done, §6: packages are Aut-orbits of monoprime Norm types.
3. Parallel fork: menu §2 amplifier for `max|P|` (pointwise path A).
4. Still open in §1: distribution of `odd_part(Norm(α))` over the family of
   excess-capable `α` (when is it a Conj-window prime? size of Aut-orbit?).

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

### 6.3 Status

| claim | tag |
|---|---|
| Exc ↔ relative-norm / Frobenius | [THM] banked |
| Aut-labels cross-prime sparse | [EMP] §3 |
| hot package = monoprime Norm Aut-orbit | [EMP] §6 |
| distinct types co-hit in window | [EMP] never (n=16,32) |
| law of `odd_part(N(α))` / Conj:SA bound | [OPEN] |

Status: **mechanism formalized; packages = monoprime Aut-orbits; Var
redirected to Norm odd-part law; bound [OPEN].**
