# THE TOWER DIAGONALIZATION AND THE ASYMMETRY MASS GAP
**2026-08-13.** Three theorems and an exact recursion on the bound side, repairing the
convolution loss in the elementary chain (`PROOFCHAIN_elementary` §1–2 passed only `e₁` to the
unpaired part; in power sums, *half the gap* passes — and then a height bound bites on it).
Code `experiments/tower_massgap_20260813.py`, data `notes/data_tower_massgap.txt`:
**zero violations** over every solution of every `(p, h)` cell at `n = 16` (exhaustive, seven
primes) and `n = 32` (meet-in-the-middle, three primes), including full equivalence of the
diagonalization on all 65 535 masks and four sharp forced-symmetry predictions confirmed.

---

## 0. Objects

`A ⊆ μ_n ⊂ 𝔽_p^×`, `n = 2^b`, `n | p−1`, gap condition `p_1(A) = ⋯ = p_h(A) = 0`. Fold tower:

```text
    v_0 = 1_A on μ_n,      v_{ℓ+1}(y) = Σ_{a² = y} v_ℓ(a)   on μ_{n/2^{ℓ+1}},
    d_ℓ(a) = v_ℓ(a) − v_ℓ(−a)        (antisymmetric difference at level ℓ).
```

`d_ℓ(−a) = −d_ℓ(a)`; entries of `v_ℓ` lie in `[0, 2^ℓ]`, of `d_ℓ` in `[−2^ℓ, 2^ℓ]`. All
integer objects; the gap is a congruence mod `p`. Write `m = n/2^ℓ`, `h_ℓ = ⌊h/2^ℓ⌋`.

## 1. Theorem T — the gap diagonalizes along the tower  **[PROVEN, verified exhaustively]**

> `p_k(A) = 0` for `k = 1..h` **⟺** for every level `ℓ ≥ 0` and every **odd** `k` with
> `k·2^ℓ ≤ h`: `Σ_{a ∈ μ_m} d_ℓ(a)·a^k = 0` in `𝔽_p`.

*Proof.* `p_{2k}(v_ℓ) = p_k(v_{ℓ+1})` (push-forward along squaring), and for odd `k` the
symmetric part of `v_ℓ` cancels, leaving the `d_ℓ`-sum. Every `k ≤ h` factors uniquely as
`(odd)·2^ℓ`. □

**The conditions split perfectly by 2-adic valuation of the frequency:** `v₂(k) = ℓ`
conditions constrain `d_ℓ` alone. The tower `(d_0, d_1, …)` plus the terminal symmetric data
reconstructs `A` (`v_ℓ(±a) = (v_{ℓ+1}(a²) ± d_ℓ(a))/2`), with coupling constraints
`|d_ℓ(a)| ≤ v_{ℓ+1}(a²)`, `d_ℓ(a) ≡ v_{ℓ+1}(a²) (mod 2)`. This is the exact-identity form of
the ultrametric/wavelet picture (`AG_KNOTS…` §4); Proposition G is its first level in
polynomial language, and the (U)/(E)/(M) branches are the patterns of `d` at the first two
levels. Verified: equivalence on **all** 65 535 masks (`n=16, h=2, p=17`), and level
conditions on every solution of every cell tested.

**Char-0 rigidity is now one line per level.** Antisymmetry puts the full `d_ℓ` in
`(1 − x^{m/2})·E(x)` with `E ∈ ℤ[x]`, `deg E < m/2 = deg Φ_m` (for `m` a 2-power). Over `ℚ`,
a level condition `E(ζ_m^k) = 0` forces `Φ_m | E`, hence `E = 0`: **every level is
individually rigid in char 0** — all `d_ℓ = 0` down to `ℓ = ⌊log₂ h⌋`, which is precisely
Theorem A (union of `μ_M`-cosets, `M = 2^{⌊log₂ h⌋+1}`), re-proved by degree count alone.

## 2. Proposition U″ — the Newton floor  **[ELEM; sharpens U′]**

`S := A \ (−A)` satisfies `p_k(S) = 0` for **all odd `k ≤ h`** (odd power sums of the
symmetric part `A ∩ (−A)` vanish identically). Newton–Girard (`char p > |S|`) then kills
`e_1, e_3, …` in turn; if `|S| ≤ h` (`|S|` odd) or `|S| ≤ h+1` (`|S|` even), the locator
`P_S` becomes an even or odd polynomial, contradicting `S ∩ (−S) = ∅`, `0 ∉ S`:

> **`|S| = 0` or `|S| ≥ h+1`, with equality `h+1` only for `h` even.**

Same statement at each *first-asymmetric* level `ℓ` (where `d_ℓ ∈ {0, ±2^ℓ}` is a scaled
±1-set) with `h ↦ h_ℓ`. This supersedes U′'s "0 or ≥ 3" (`= h+1` at `h ≥ 2`), and repairs the
chain's convolution loss: `PROOFCHAIN_elementary` passed only `e₁(P_U) = 0` to the unpaired
part; in power sums the whole odd half of the gap passes. **Measured tight:** at
`(n,p,h) = (16,17,2)` the minimum asymmetric support is exactly `3 = h+1` with `h` even — the
parity edge is realized.

## 3. Theorem S — the asymmetry mass gap  **[PROVEN, verified; the new floor]**

> Fix a level `ℓ` with `h_ℓ ≥ 1`. Then either `d_ℓ = 0` or
> ```text
>     ‖d_ℓ‖₂²  ≥  p^{4⌈h_ℓ/2⌉/m}    ( ≥ p^{2h_ℓ/m} ≈ p^{2h/n}, scale-invariant ).
> ```
> At the first asymmetric level, `‖d_ℓ‖₂² = 2·4^ℓ·|S_ℓ|`… for `ℓ = 0`: `|S| ≥ ½·p^{4⌈h/2⌉/n}`.

*Proof.* Let `E(x) = Σ_{e<m/2} d_e x^e ∈ ℤ[x]` (integer lift, canonical). (i) `E ≠ 0` and
`deg E < m/2 = deg Φ_m`, so `α := E(ζ_m) ≠ 0`. (ii) `p ≡ 1 (mod m)` splits completely in
`ℚ(ζ_m)`; the level condition at odd `k` says `E(w^k) ≡ 0 (mod p)`, i.e. the prime
`(p, ζ_m − w^k)` divides `α`; distinct odd `k ≤ h_ℓ` give distinct primes, so
`p^{⌈h_ℓ/2⌉} | N(α)`. (iii) Parseval over the full DFT:
`Σ_{u mod m} |E(e^{2πiu/m})|² = m·Σ_e d_e² = (m/2)‖d_ℓ‖₂²`; AM–GM over the `m/2` conjugates
(odd `u`): `|N(α)| ≤ (‖d_ℓ‖₂²)^{m/4}`. Combine. □

The mechanism is Theorem B's (integrality + Parseval/AM–GM); **the new content is that
Theorem T licenses applying it to each difference vector separately** — the odd conditions
of a level are exactly a Galois-stable package for `ℚ(ζ_m)`, and the antisymmetric reduction
`(1−x^{m/2})E` makes the degree bound `deg E < deg Φ_m` exact. Where Theorem B constrains
`min(j, n−j)` (vacuous mid-strip, `j = Θ(n)`), Theorem S constrains the **asymmetric mass**:

> **Every non-crystal solution has, at each level where it is asymmetric at all, an
> antisymmetric mass ≥ `p^{2h/n}` — the same floor at every fold depth.**

At the prize (`b = 255`): `|S| ≥ 2^{17.9}` at `δ_B`, `2^{9.4}` mid-strip, decaying to `O(1)`
at `r_E` (data §C). Combined floor: `|S| ≥ max(h_ℓ + 1, ½·p^{4⌈h_ℓ/2⌉/m})`.

**Confirmed forced-symmetry predictions** (the sharp falsifiable cases, all verified):

| cell | threshold | prediction | census |
|---|---|---|---|
| `n=16, h=1, p=65537` | `2\|S\| ≥ p^{1/4} > 16 = n` | **every solution symmetric** | 255/255 symmetric ✓ |
| `n=16, h≤2, p ∈ {257, 12289, 786433}` | `\|S\| ≥ 3/6/15` | (partial forcing) | **0 asymmetric at all** ✓ |
| `n=32, h=3, p=65537` | `\|S\| ≥ 9` of max 16 | narrow window | 0 asymmetric ✓ |
| `n=32, h=3, p=786433` | `\|S\| ≥ 15` of max 16 | near-forced | 0 asymmetric ✓ |

Where asymmetric solutions do exist, the floor holds with room: `(32, 786433, h=1)`:
10 496 asymmetric, `min |S| = 8` vs floor 3; `(32, 12289, h=2)`: 128 asymmetric,
`min |S| = 12` vs floor 2; `(16, 17..193, h=1)`: `min |S| = 3, 4, 5` growing with `p`. The
floor is real but not sharp at small parameters — the truth is stronger (GV-type exponents).

## 4. The symmetric recursion  **[PROVEN, verified exactly]**

`A` symmetric (`d_0 = 0`) ⟺ `A = √B` for `B = A² ⊆ μ_{n/2}` with gap `⌊h/2⌋` (odd moments
automatic, even moments are `2·p_k(B)`):

```text
    N(n, j, h)  =  [j even]·N(n/2, j/2, ⌊h/2⌋)  +  N_asym(n, j, h).
```

Verified in every cell (`sym` column `= N(8, ⌊h/2⌋)` exactly, all seven primes). Telescoping:

> **The whole census is a sum of asymmetric-at-top counts across scales.** The prize's bound
> side reduces to bounding `N_asym` at a single generic scale of the fold-invariant family
> `(n, h, p) ↦ (n/2, h/2, p)`. Every member of `N_asym` carries the heavy set `S = A\(−A)`,
> `S ∩ (−S) = ∅`, `|S| ≥ max(h+1, ½p^{2h/n})`, with `p_k(S) = 0` for all odd `k ≤ h`; the
> symmetric part then solves the inhomogeneous even-gap problem sourced by `fold(S)`. This is
> the mixed cell of `PROOFCHAIN_elementary` §6, now with the source quantified heavy.

## 5. What this does and does not do

- **Does:** kills every light-asymmetry configuration pointwise, at every scale, on every
  field — no annealing, no exceptional field set, no archimedean budget beyond the resultant's.
  Refines the strip's structure theory: residuals are "symmetric ⟶ recurse" or "heavily
  asymmetric with half the gap on `S` alone". Gives the mixed cell its second, independent
  floor (`MIXED_odd_moments` had `|C| > h/2` by Newton; the mass gap is `p^{2h/n}`-sized,
  larger than `h/2` on the deep half of the strip, and lives at *every* level, not just the
  first 2-collision).
- **Does not:** close the strip. The exponent `4⌈h_ℓ/2⌉/m ≈ 2h/n` is the same scale-invariant
  bite as Theorem B — the no-go is respected; a level's conditions alone cannot beat the box
  count (the S-B″ lesson stands: the coupling across levels is where the remaining difficulty
  lives). Counting heavy-`S` configurations is exactly S-B″ restricted to the odd-gap problem.
- **Points at:** the level condition in `E`-form is *"an integer polynomial of degree `< m/2`
  and height `≤ 2^ℓ` vanishing mod `p` at the `⌈h_ℓ/2⌉` points `w^k`, `k` odd"* — precisely
  Dobrowolski's mechanism (resultant divisibility vs Mahler measure), one variable, one
  polynomial. A Stepanov/Dobrowolski hybrid on this object — using that the vanishing points
  are `x^m = 1`-constrained — is the sharpest currently-posed form of the third-mechanism
  attempt, strictly cleaner than the `Q_d + f` cell of `SUMMARY_elementary_chain` §8.

**Fences.** Theorems T, U″, S and the recursion are proved above and verified with zero
violations (`n = 16` exhaustive × 7 primes × `h ≤ 4`; `n = 32` MITM × 3 primes × `h ≤ 3`);
U″ needs `char p > |S|` (automatic at the prize) and its `h+1` case only for `h` even. The
mass gap uses only `p ≡ 1 (mod m)` and integrality — no model-case restriction. The prize
remains open: `N_asym` at heavy `|S|` is unbounded by this round; the two candidate finishes
are the coupling (fold-balance) and the Dobrowolski-shaped level attack.
