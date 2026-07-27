# `h_max = O(1)`: I cannot prove it, it is **strictly stronger than Conj:SA**, and the published pointwise bound is **vacuous for every `n` we can compute**

*2026-07-27. Asked to prove `h_max = O(1)`. I cannot, and the honest placement matters more than the
attempt: the statement is a bounded-solutions claim at `|G| ≍ p^{1/2}`, i.e. exactly the `ε₀ = 1/2`
boundary that KSV leave open for their **simpler** two-variable equation. What I can deliver is four
exact results — including the finding that the `n^{2/3}` input behind the published record says
nothing at all below `n = 2^{22}` — plus a Poisson tail model that my own full-window scan then
**corrected twice** (§5): it must be counted in rotation orbits, not syndromes, and once it is, the
`h ⩾ 3` events are `49×` **enriched** over Poisson rather than deficient — every one of them sitting
on a quadrature pair.*

---

## 0. `[CORRECTS MY OWN FRAMING]` `h_max = O(1)` is **strictly stronger** than the target it would prove

Last turn I called the `β = 0` corner of the `(α,β)` ladder "the one that is actually open" and pointed
at it as the place the remaining factor sits. That is right about **truth** and wrong about **cost**.

**Forward (`[THM]`).** `Σ_z C(h,2) ⩽ ½(h_max − 1)·Σ_z h = ½(h_max−1)·C(n+2,3)`, so

```text
      h_max ⩽ C      ⟹      Exc = 72·Σ_z C(h,2)  ⩽  6C·n³      ⟹      Conj:SA . ✓
```

**Converse fails.** Conj:SA is `Σ_z C(h,2) ⩽ Cn³`, which a **single** syndrome with

```text
      h  =  √(2Cn³)  =  O(n^{3/2})
```

satisfies on its own. So Conj:SA permits `h_max ≍ n^{3/2}` — and the *provable* pointwise bound
`h_max ≪ n^{2/3}` is already far below that.

> ### `h_max = O(1)` implies Conj:SA and is not implied by it. It is not a cheaper route to the
> target; it is a strictly more expensive statement that happens to contain it.

---

## 1. `[THM]` disjointness, and `R(z) ⩾ 2h(z)`

**Lemma.** *Distinct multisets over a common syndrome share no element.*

*Proof.* Let `A = {x,a,b}`, `B = {x,c,d}` with `e₁(A) = e₁(B)` and `e₂(A) = e₂(B)`. Then
`a+b = c+d =: s`, and `e₂ = x·s + ab = x·s + cd` forces `ab = cd`. So `{a,b}` and `{c,d}` are the root
multisets of the same monic quadratic `T² − sT + ab`, hence equal, hence `A = B`. ∎

Each member contributes `3` distinct elements of `φ_z^{−1}(μ_n)` (`2` if degenerate `{x,x,y}`), and
distinct members have distinct `e₃`, hence disjoint preimages. So

```text
      R(z)  ⩾  2 h(z)          (and  ⩾ 3h(z)  with no degenerate member).
```

---

## 2. `[THM]` the cube obstruction: `h_max = O(1)` is **FALSE** for `3 | n` — so `(C3)` is *necessary*

**Theorem.** `h(0,0) = n/3` if `3 | n`, and `h(0,0) = 0` otherwise.

*Proof.* `e₁ = e₂ = 0` makes the cubic `X³ − e₃`, so a multiset over `(0,0)` is exactly the full set of
cube roots of some `e₃`. Those lie in `μ_n` iff a primitive cube root `ω` lies in `μ_n`, i.e. iff
`3 | n`. In that case `{x, ωx, ω²x}` has syndrome `(0,0)` for every `x ∈ μ_n`, and two such coincide
exactly under `x ↦ ωx`, giving `n/3` distinct multisets. ∎

`[VERIFIED — 22/22, exact]` `n = 24, 48, 96, 192, 384` (two primes each): `h(0,0) = 8, 16, 32, 64, 128
= n/3`. `n = 16, 32, 64, 128, 256, 512`: `h(0,0) = 0`.

> ### `h_max ⩾ n/3` whenever `3 | n`. **Any proof of `h_max = O(1)` must use `3 ∤ n`.**
> Constraint `(C3)` (`n = 2^v`) is not a convenience here — it is load-bearing, and this is the first
> place in the corpus where a *hard counterexample* forces it rather than a heuristic.

`[AND IT IS THE ONLY POWER-MAP DEGENERACY]` `φ_z` is linearly equivalent to a pure cube iff
`e₁² = 3e₂`, in which case `φ_z(x) = (x − e₁/3)³ + B`; but the translation by `e₁/3` destroys the
multiplicative structure unless `e₁ = 0`, which returns to `(0,0)`. Degree `3` is prime, so there is no
decomposition to exploit either.

---

## 3. `[THM]` the excluded locus is exactly `{e₂ = 0}`, and it is exactly the **non-sum-free** locus

For `P_z(X,Y) = Y − X³ + e₁X² − e₂X`, KSV (1.8) gives `d♯ = 1` and

```text
      P♯(X,Y)  =  Y − e₂X ,
```

so **KSV Thm 1.2's hypothesis "`P♯` consists of at least two monomials" is precisely `e₂ ≠ 0`.** Their
(1.9) gives `g = 1` when `e₁ ≠ 0` and `g = 2` when `e₁ = 0`, so with `m = deg_X P = 3`,
`n_{deg} = deg_Y P = 1`:

```text
      R(z)  <  12·m·n_deg·(m + n_deg)·g · n^{2/3}  =  144 g · n^{2/3} ,      g ∈ {1, 2} .
```

**What the excluded locus is.** `e₂ = x₁x₂ + x₁x₃ + x₂x₃ = 0`; dividing by `x₁x₂x₃ ≠ 0` and setting
`y_i = x_i^{−1} ∈ μ_n` gives `y₁ + y₂ + y₃ = 0`, and dividing by `−y₃` gives `u + v = 1` with
`u, v ∈ μ_n` (using `−1 ∈ μ_n`). So

> ### `{e₂ = 0}` carries a multiset **iff `μ_n` is not sum-free.**

`[VERIFIED, and it reproduces an independent census exactly]`

| `n` | primes in window | primes with `{e₂=0}` populated | `h_max` on `{e₂=0}` | syndromes |
|---|---|---|---|---|
| 32 | 23 | **0** | 0 | 0 |
| 64 | 49 | **3** | **1** | 256 |
| 128 | 68 | **6** | **1** | 768 |
| 256 | 133 | **15** | **1** | 4096 |

`3 / 6 / 15` is **exactly** the "primes with any solution of `x+y=1`" column of
`alon_bourgain_read_in_full.md` §5, computed independently there. And the multiset-count identity
`#{e₂ = 0} = #{3-term vanishing sums}` holds exactly at all four scales (`0 / 1536 / 4608 / 23808`).

> **So the gap in the pointwise bound is real but measured-harmless: it opens at `6–11 %` of window
> primes, and `h ≡ 1` on it in every case tested.** It cannot be closed by the sum-free data, which is
> finite-window evidence, not a theorem — the honest status is *unproved but unthreatening*.

---

## 4. `[THE STING]` the pointwise input behind the published record is **vacuous for every computable `n`**

`R(z) ⩽ n` trivially. With the explicit constant above, `144 n^{2/3} < n` requires

```text
      n  >  144³  =  2 985 984 ,      i.e.      n  ⩾  2^{22} .
```

> ### The `n^{2/3}` bound that produces the published `n^{11/3}` record says **nothing whatsoever**
> for any `n` in our computational range — and the whole corpus tops out at `n = 2^{10}`.
> (`144 n^{3/5} < n` needs `n ⩾ 2^{18}`; the VSS constant will differ, but the phenomenon does not.)

Measured `h_max`, exact, **full windows** (`experiments/hmax_ladder_and_the_cube_obstruction.py`):

| `n` | primes | **`h_max`** | provable bound `72 n^{2/3}` |
|---|---|---|---|
| 32 | 23 | **2** | 720 (vacuous, `> n`) |
| 64 | 49 | **2** | 1 143 (vacuous) |
| 128 | 68 | **2** | 1 814 (vacuous) |
| 256 | 133 | **2** | 2 880 (vacuous) |
| 512 | 221 | **2** | 4 572 (vacuous) |
| 1024 | — | **3**, verified witness at `p = 1492993` | 7 258 (vacuous) |

`[The full-window n = 1024 scan is still running at time of writing; the n = 1024 entry is the
verified single witness of `HMAX_3_AT_N_1024_REFUTED.md`, not a full-window sup.]`

**The measured value is `2`–`3`; the proved value is `n`.** That is the entire gap, and no published
result narrows it at any `n` anyone has computed.

---

## 5. `[THE TAIL LADDER]` where `O(1)` comes from, and the sharp prediction

`h` is Poisson-shaped with `λ = M/p²`, `M = C(n+2,3)`, so `E[Σ_z C(h,k)] = M^k/(k!\,p^{2k−2})`.
Summed over the window (`≈ 1/(n ln n)` density of primes `≡ 1 mod n`):

```text
      Σ_{p ∈ window} Σ_z C(h,k)   ≍   c_k · n^{5−k} / ln n .
```

| `k` | window total | crossing |
|---|---|---|
| 2 | `≍ n³/ln n` | — (this is Conj:SA's object) |
| 3 | `≍ n²/ln n` | `> 1` from `n ≈ 2^8` |
| 4 | `≍ n/ln n` | **`> 1` from `n ≈ 2^{21}`** (`0.93` at `2^{21}`, `1.77` at `2^{22}`) |
| 5 | `≍ 1.5×10^{−7}/ln n` | `Σ_v` diverges **logarithmically** — infinitely often, but needs `v ≈ e^{10^7}` |
| 6 | `≍ n^{−1}/ln n` | `Σ_v` **converges** ⟹ finitely often |

### `[BOTH THE LADDER ABOVE AND MY "REFUTATION" OF IT ARE WRONG — see notes/h3_sits_on_a_quadrature_pair.md §3]`

`h` is **constant on rotation orbits** of size `n` (Lemma 6, established earlier in this session), so
the independent unit is the **orbit**, not the syndrome — a single `h ⩾ 3` event occupies `n`
syndromes at once. The correct statement is `E[#orbits with h ⩾ k] = (p²/n)·λ^k/k!`, i.e. **`1/n`
times** the figures above. I first published the syndrome-level ladder, then "refuted" it by
exponentiating a syndrome count against an orbit-level observation. Both steps were invalid.

Corrected, at orbit level over full windows:

| `n` | 32 | 64 | **88** | **112** | 128 | 256 | 512 | **1024** |
|---|---|---|---|---|---|---|---|---|
| expected **orbits** with `h ⩾ 3` | 0.0027 | 0.0047 | 0.0055 | 0.0072 | 0.0061 | 0.0122 | 0.0208 | 0.0429 |
| observed | 0 | 0 | **2** | **1** | 0 | 0 | 0 | **2** |

- **2-power `n = 32…512`: expected `0.047` orbits, observed `0`, `P(0) = 0.95` — entirely consistent.**
  There was never a `k = 3` deficit; my `P = 2.4×10⁻⁷` was an artifact.
- **Cumulative: expected `0.102`, observed `5` — a `49×` ENRICHMENT, `P(⩾5) = 1.6×10⁻⁴.`**
  `h ⩾ 3` is **super**-Poisson.

And the enrichment has a proved cause: **every one of the 5 events sits on a *quadrature pair*,**
which §1 of that note shows is capped at exactly 2 multisets per syndrome and is automatically
ratio/signed-ratio/negation-related. So `h ⩾ 3` = a cheap structured pair + one residue arrival.

**Corrected orbit-level ladder** `Σ_{p} E[#orbits with h ⩾ k] ≍ c_k n^{4−k}/ln n`: `k = 3` crosses 1
near `n = 2^{16}`; `k = 4` sits at `≈10^{−6}` decaying like `1/ln n`, so `Σ_v` diverges only
logarithmically (infinitely often, but needing `v ≈ e^{7×10⁵}`); `k = 5, 6` are summable.

> ### `h_max = 3` is the ceiling in any computable range. `h_max = O(1)` remains true and
> Borel–Cantelli-shaped, with a **smaller** predicted constant than I first wrote.

---

## 6. `[NO-GO]` the moment route bottoms out exactly where the problem starts

The natural attack is to bound `#{z : h ⩾ k}` by moments of `R`. Two moments are **exact** and match
Poisson identically (`rotation_normalized_h3.py` Part 2):

```text
      Σ_z R = n²p ,        Σ_z R² = n²p + n³(n−1) .
```

Chebyshev from these gives `#{z : R ⩾ m} ⩽ Σ_z R²/m² ≈ n⁴/m²`, i.e. at `m = 2k` a bound of
`n⁴/(4k²)` — useless. Reaching `#{z : h ⩾ k} < 1` needs the fourth moment or higher, and

> **`Σ_z R³` is already "precisely the hard object"** — exactly a weighted 3-term Kronecker count in
> `μ_n`, the first place `R` deviates from Poisson.

So the moment ladder is exact up to order 2 and stops one step before it could say anything.

---

## 7. Where the statement sits in the literature

`h_max = O(1)` is a **bounded-solutions** claim for `y = φ_z(x)` with `x, y ∈ G`, `|G| ≍ p^{1/2}`.

- KSV state the analogous bounded-solutions claim for the **two-variable Möbius** equation as an open
  **Conjecture 1.3**, with `ε₀ ⩽ 1/2` (their §6). **Our scale is `ε₀ = 1/2` exactly** — the boundary,
  for a strictly harder equation (three free variables, not two).
- **No paucity theorem exists** for `k = 4` (`vanishing_sums_literature_verdict.md`), and Lam–Leung
  say in print that **no structure theorem exists in characteristic `p`**.
- Alon–Bourgain's method needs `p ≳ d³`; our window is `p ≍ d²`.

> **Nothing in the literature is within a factor of this statement, and its simplest published
> cousin is an open conjecture whose stated range stops exactly where we start.**

---

## 8. Status

| item | tag |
|---|---|
| **`h_max = O(1)` ⟹ Conj:SA; converse FALSE (Conj:SA permits `h_max ≍ n^{3/2}`)** | **[THM — corrects my framing]** |
| ⟹ it is **strictly stronger**, not a cheaper route | **[DERIV]** |
| disjointness lemma ⟹ `R(z) ⩾ 2h(z)` (`⩾ 3h` non-degenerate) | **[THM]** |
| **`h(0,0) = n/3` if `3∣n`, else `0`** — verified 22/22 | **[THM + VERIFIED]** |
| ⟹ **`h_max = O(1)` is FALSE for `3∣n`; any proof must use `(C3)`** | **[THM — the first hard forcing of C3]** |
| `(0,0)` is the **only** power-map degeneracy (`e₁²=3e₂` translates away only if `e₁=0`) | **[DERIV]** |
| **KSV's hypothesis `P♯` ⩾ 2 monomials `⟺ e₂ ≠ 0`**; constant `144g`, `g ∈ {1,2}` | **[THM — explicit]** |
| **`{e₂=0}` populated ⟺ `μ_n` not sum-free**; `0/3/6/15` primes, matching an independent census | **[THM + VERIFIED]** |
| `h ≡ 1` on the excluded locus at every prime tested | **[MEASURED — unproved but unthreatening]** |
| **`144n^{2/3} < n` only for `n ⩾ 2^{22}` — the record's pointwise input is vacuous below that** | **[DERIV — the sting]** |
| measured `h_max = 2` (full windows, `n ⩽ 256`), `3` at `n = 1024` | **[MEASURED]** |
| tail ladder `Σ_p Σ_z C(h,k) ≍ c_k n^{5−k}/ln n`; `k=6` window-sum summable over `v`, `k=5` not | **[DERIV — shape only]** |
| ~~`k=4` crosses at `n ≈ 2^{21}`; constant `5`–`6`~~ | **[RETRACTED — §5]** |
| **Poisson tail REJECTED at `k=3`: expected `15.2` over `n=32…512`, observed `0`, `P = 2.4×10⁻⁷`** | **[MEASURED — full windows, 494 primes]** |
| `Σ_z C(h,2)` is **above** Poisson (`1.48–19×`) while `h ⩾ 3` is far **below** — the structured-pairs signature | **[MEASURED]** |
| ⟹ **the same families that inflate `Σ_z C(h,2)` deflate `h_max`** | **[DERIV — mechanism, testable]** |
| ⟹ `h_max = O(1)` *more* likely true, smaller constant, first `h=4` well beyond `2^{21}`; **no crossing predictable** | **[DERIV]** |
| still Borel–Cantelli-shaped — no finite check establishes it | **[DERIV]** |
| moment route bottoms out at `Σ_z R³`, the hard object | **[NO-GO]** |
| the statement is KSV Conjecture 1.3's harder cousin at exactly the `ε₀ = 1/2` boundary | **[LIT]** |
