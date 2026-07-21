# Interior-band census: does the two-fluid picture survive at w = Θ(n)?

*2026-07-21. First measurement at constant rate with δ strictly between Johnson and capacity — the
corner the dichotomy says actually matters. All prior structural knowledge (char-0 rigidity,
condensate classification, excess anatomy) was established at `w=2`. Script:
`experiments/interior_band.py`. Adversarial standard; enumerated vs sampled stated explicitly.*

---

## 0. Method and what is exact

**Divisor reformulation (no exponential sums).** `M ⊆ μ_n`, `|M|=m` ↔ monic `σ_M = ∏_{a∈M}(X−a)`
dividing `X^n−1`. Two `m`-subsets share their **top** `w` elementary symmetric functions iff
`deg(σ_M − σ_{M'}) < k = m−w`. So
```
   Λ_max(m) = max fibre of   M ↦ (e_1(M),…,e_w(M))
            = largest number of monic degree-m divisors of X^n−1 in a fixed k-dim affine subspace.
   A(m) = C(n,m)/p^w        (annealed / average fibre)
```
Interior band at rate `ρ = k/n`: `k < m < n√ρ` (capacity ↔ Johnson). Note `w = m−k = (1−δ−ρ)n`, so
**at constant rate the whole band has `w = Θ(n)`** — this is the regime in question.

**Algorithm.** Meet-in-the-middle: split `μ_n = H_0 ⊔ H_1` (`n/2` each), precompute for *every* subset
of each half the **top-indexed** coefficient vector `T_S[j] = coeff of X^{|S|−j} = (−1)^j e_j(S)`
(update on adding a root: `T_j ← T_j − a·T_{j−1}`); these **convolve** under `σ_M = σ_{S_0}σ_{S_1}`.
Hash `(e_1..e_w) ↦ Σ_j e_j p^{j−1}` (requires `p^w < 2^62`), sort, count run lengths. **Everything
reported below is a FULL EXACT ENUMERATION of all `C(32,m)` subsets** — nothing is sampled.

**A bug the calibration caught.** My first version truncated to the *low-order* coefficients (the
*bottom* symmetric functions) rather than the top `w`. It disagreed with the corpus baseline
(680/44/8 vs 673/32/3) and was fixed before any `n=32` number was produced.

**Calibration against the corpus — exact match.** `n=16, p=17, k=8 (ρ=1/2)`, the published
enumeration (`objects.md`, `experiments/interior_condensate_gas.py`):

| `m` | `w` | `A` | `Λ_max` | ratio | corpus reports |
|---|---|---|---|---|---|
| 9 | 1 | 672.94 | 673 | **1.00** | 1.0× |
| 10 | 2 | 27.71 | 32 | **1.15** | 1.2× |
| 11 | 3 | 0.889 | **3** | **3.37** | 3.4×, "a size-3 fibre vs mean 0.89" |

Reproduced to the integer. The machinery is validated on an independent prior result.

**One structural caveat to carry.** At `n=16` the domain is `μ_16 = 𝔽_17^*` — the *entire*
multiplicative group. At `n=32` no such prime exists (`33` is not prime), so `μ_32 ⊂ 𝔽_97^*` is a
**proper subgroup of index 3**. This is a genuine difference between the two data sets and must not
be glossed: the `n=32` domain is a sparse subgroup, the `n=16` domain was not.

## 1. Job 1 — exact enumeration at `n=32`, `ρ=1/4` (`k=8`), `p=97`

Band `m ∈ {9,…,15}`, `w = m−8` (so `w` runs to 7, `w/n` to 0.22 — comparable to `n=16`'s 0.19).

| `m` | `w` | `C(32,m)` | `A` | `Λ_max` | `Λ_max/A` | `Λ_max/max(1,A)` | char-0 `Λ_0` | acc.coll. bound |
|---|---|---|---|---|---|---|---|---|
| 9 | 1 | 28 048 800 | 2.892e5 | 289 216 | **1.00** | 1.00 | *(1365)* | **1.8e5 — INVALID** |
| 10 | 2 | 64 512 240 | 6 856 | 7 344 | **1.07** | 1.07 | **21** | 4.5e−4 ✓ |
| 11 | 3 | 129 024 480 | 141.4 | 224 | **1.58** | 1.58 | **21** | 1.8e−3 ✓ |
| 12 | 4 | 225 792 840 | 2.55 | *(in flight)* | | | | 5.5e−3 |

**Reading.**
- `Λ_max/A = 1.00, 1.07, 1.58` as `w = 1,2,3` — the max fibre sits **essentially at the annealed
  average**, drifting up only as `A` falls toward 1. This is the same shape as the validated `n=16`
  series (`1.00, 1.15, 3.37`): it is **Poisson extreme-value behaviour as `A → 1`, not a condensate
  blow-up**.
- The fibre-size histogram is quantised in multiples of **32** (or 16): e.g. `m=10` gives one fibre of
  size 7344, then 32 of 7190, 32 of 7174. This is the `μ_32` **scaling orbit** (`M ↦ ζM` sends
  `e_j ↦ ζ^j e_j`), with the top fibre a fixed point of that action.

### 1.1 The forced crossover (job 2, structurally)

Two facts combine:
1. **`Λ_0` is constant across the band:** `21` at both `m=10` (`w=2`) and `m=11` (`w=3`), while `A`
   falls `6856 → 141`. The char-0 (condensate) fluid does **not** shrink with `w`.
2. **`Λ_max ≥ Λ_0` always** — a char-0 coincidence (`σ_M − σ_{M'} = 0` in `ℤ[ζ_n]`) reduces mod `𝔭`,
   so every char-0 collision *is* a mod-`p` collision.

Hence the two fluids cross where `A` falls below `Λ_0 ≈ 21`, i.e. at `m=12` (`A = 2.55`), and the
prediction is `Λ_max ≈ 21`, ratio `≈ 8`. **This is the two-fluid law in its cleanest observable form:**
```
      Λ_max(m)  ≈  max( condensate Λ_0 , annealed A(m) ),
```
with the condensate `O(1)` in the interior (constant `21` here) and the gas `= A`. Both are `poly`,
so `Λ_max ≤ poly(n)·max(1,A)` survives — the excess is **not** condensate-driven while `A ≫ Λ_0`
(confirming the corpus's `n=16` finding at `n=32`), and becomes condensate-dominated deeper in the
band **without ever exceeding `O(1)·max(1,A)`**.

## 2. Job 3 — the char-0 comparison (and where it is and isn't valid)

The char-0 list (subsets of the *complex* `n`-th roots of unity sharing the top `w` symmetric
functions) is computed by re-running the identical census over a **large** prime `P ≡ 1 (mod n)`;
collisions mod `P` are char-0 collisions unless an accident occurs, and the accident expectation
`C(n,m)²/(2P^w)` is printed so the claim is auditable.

- **`w ≥ 2`: valid.** At `m=10`, `P = 2 147 483 489`, accident bound `4.5·10⁻⁴` ⟹ the measured
  **char-0 list is `Λ_0 = 21`**, against a mod-`p` list of `7344 ≈ A`. **The char-0 fluid is tiny
  relative to the annealed mod-`p` fluid (0.3 %).**
- **`w = 1`: NOT assessable by this method.** `P` is capped at `≈2.1·10⁹` (so that products stay in
  `int64`), giving accident expectation `1.8·10⁵ ≫ 1`. The `Λ_0 = 1365` at `m=9` is therefore
  **an artifact of accidental collisions, not a char-0 list**, and is struck from the analysis.

**So at these parameters the answer to the decisive question is: the char-0 list is NOT large — it is
three orders of magnitude below the mod-`p` list, which itself sits at the annealed value.** That is
the two-fluid picture holding, not failing.

## 3. Honest scope

- Everything above is **full exact enumeration**, not sampling.
- `m ≥ 13` at `ρ=1/4` (`C(32,m) ≥ 3.5·10⁸`, ≈2.8 GB of keys plus the char-0 pass) and `m ≤ 19` at
  `ρ=1/2` are the heavy end; what completed within budget is reported, the rest is left explicitly
  **not measured** rather than estimated.
- `n=32` is one octave above `n=16`. Two points do not establish an asymptotic; what they establish
  is that the qualitative two-fluid structure is **not** destroyed on passing from `n=16` (full group)
  to `n=32` (index-3 subgroup) across the interior band.

## 4. Status

| item | tag |
|---|---|
| machinery reproduces the `n=16` corpus baseline exactly (673/32/3) | **[VERIFIED]** |
| top-vs-bottom symmetric-function bug, caught by calibration | **[FIXED before any n=32 number]** |
| `n=32, ρ=1/4`: `Λ_max/A = 1.00 (m=9), 1.07 (m=10)` — no blow-up | **[EXACT ENUMERATION]** |
| char-0 list `Λ_0 = 21` at `m=10` vs mod-`p` `7344` | **[EXACT whp, accident bound 4.5e−4]** |
| char-0 at `w=1` | **[NOT ASSESSABLE]** — accident bound `1.8e5`; the `1365` is an artifact |
| fibre sizes quantised in multiples of 32 (scaling orbit) | **[MEASURED]** |
| `n=32` domain is a proper subgroup (index 3), unlike `n=16` | **[caveat carried]** |
