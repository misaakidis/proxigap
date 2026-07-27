# The `(α, β)` ladder: `n^{18/5}` is the **`α = 0` rung at `β = 3/5`**, not a systems statement — and Conj:SA sits **exactly** on the saturation boundary for every `β`

*2026-07-27. I speculated to the other lane that `s^{18/5}` "would read as `α = 6/5`" on the systems
ladder. **Wrong.** Reading `notes/vs_ladder_adaptation.md`: the VSS-ladder result is
`X(z) ⩽ C s^{3/5}` — a **pointwise** bound, `h = 1`, exactly like Corvaja–Zannier. It moves `β`, not
`α`. Recasting it properly makes the ladder two-parameter, and the two-parameter form has an identity
in it that the one-parameter version hid.*

---

## 1. `[CORRECTION]` what the `18/5` argument actually is

From `vs_ladder_adaptation.md` §"The ledger and the target": VSS's Stepanov construction with `k`
locked places gives `(t₀⋯t_k)^{1/(2k+1)}`, i.e. a **per-fibre** exponent

```text
      β_k  =  (k+1)/(2k+1) :        β₁ = 2/3  (Corvaja–Zannier),   β₂ = 3/5,   β₃ = 4/7,  …  →  1/2 .
```

The find is that the discriminant curve `y² = −3b² + 2σb + (σ²−4e₂)` is a **genus-0 conic**, so all
three memberships become degree-2 rational functions of one parameter `u` — giving `k = 2`, hence
`X(z) ⩽ Cs^{3/5}`, hence

```text
      R₃  ⩽  6s³ + C s^{3+3/5}  =  O(s^{18/5}) .
```

> **That is `max_z g(z) ≪ s^{3/5}` fed into `Σ_z C(g,2) ⩽ ½·max g·Σ_z g`, `Σ_z g ≍ s³`.**
> Structurally identical to the `11/3` argument; only the pointwise exponent differs.
> **It is the `h = 1` rung.** My `α = 6/5` guess was wrong.

---

## 2. The two-parameter ladder

Write the hypothetical systems bound with both exponents free:

```text
      (★_{α,β,δ})     Σ_{i=1}^{h} #{(u,v) ∈ G² : P_i(u,v) = 0}  <  C h^δ t^β ,
                      for h ⩽ t^α ARBITRARY G-independent curves P_i .
```

KSV Thm 1.2 is `h^{2/3}t^{2/3} = (ht)^{2/3}`, i.e. `δ = β`: **the pointwise bound with `t → ht`.**
`[I take `δ = β` as the natural shape; the derivation below does not depend on it, and §4 shows the
main conclusion is independent of `δ` entirely.]`

**Derivation.** Let `O(λ) = #{rotation orbits with g(z) ⩾ λ}`; distinct multisets over one syndrome
have distinct `e₃` and hence disjoint preimages, so `R(z) ⩾ 2g(z)`. Applying `(★)` to `H` orbits with
`g ⩾ λ`:

```text
      2λH  ⩽  C H^δ t^β      ⟹      H  ⩽  [ (C/2λ) t^β ]^{1/(1−δ)} .
```

At `H = t^α` this is a contradiction unless `λ ⩽ λ₀ := (C/2)·t^{ β − α(1−δ) }`. Splitting
`K = Σ_z C(g,2) = n·Σ_{λ⩾2}(λ−1)O(λ)` at `λ₀`, against `Σ_{orbits} g = C(n+2,3)/n ≈ n²/6` below and
the displayed bound above, gives `K ≍ λ₀n³`:

```text
      ┌──────────────────────────────────────────────────────────┐
      │   Σ_z C(g,2)   ≪   n^{ E }  ,      E = 3 + β − α(1−δ)    │
      └──────────────────────────────────────────────────────────┘
```

**With `δ = β` (KSV's shape), `E(α,β) = 3 + β − α(1−β)`:**

| `β` ↓ \ `α` → | **0** (pointwise) | 1/2 | 1 | 3/2 | 2 |
|---|---|---|---|---|---|
| **2/3** (CZ, `k=1`) | **`11/3 ≈ 3.667`** — *the published record* | `7/2 = 3.500` | `10/3 ≈ 3.333` | `19/6 ≈ 3.167` | **`3`** |
| **3/5** (VSS `k=2`) | **`18/5 = 3.600`** — *the parallel lane's result* | `17/5 = 3.400` | `16/5 = 3.200` | **`3`** | ✗ |
| **4/7** (VSS `k=3`) | `25/7 ≈ 3.571` | `47/14 ≈ 3.357` | `22/7 ≈ 3.143` | ✗ | ✗ |
| **1/2** (VSS `k→∞`) | **`7/2 = 3.500`** — *the ladder's own stated limit* | `13/4 = 3.250` | **`3`** | ✗ | ✗ |
| **0** (`h_max = O(1)`) | **`3`** — *Conj:SA* | ✗ | ✗ | ✗ | ✗ |

`✗` = `α` past the ceiling `α_max = β/(1−β)` of §4, where `(★)` is **false** (a random family of orbits
already violates it) — so those cells are not achievable, and **`3` is the smallest exponent the table
ever delivers.** Every published and in-house exponent is a cell here, and the two the corpus records
— `11/3` and `18/5` — are the first two entries of the **`α = 0` column**.

`[A COMPARISON WORTH HAVING]` `E(1/2, 2/3) = 7/2 = 3.5 < 18/5 = 3.6`. **KSV's systems lever at
`α = 1/2`, had (1.10) permitted it, would have been worth slightly more than the entire `k=1 → k=2`
climb of the VSS ladder.** It does not permit it
(`notes/ksv_systems_lever_is_confined_to_one_dilation_line.md`), but it calibrates the two axes
against each other: half a unit of `α` beats one rung of `β`.

---

## 3. `[THE β = 0 CORNER]` `h_max = O(1)` alone gives Conj:SA

`E(0,0) = 3`: if `max_z g(z) ⩽ C` then `Σ_z C(g,2) ⩽ (C/2)Σ_z g ≍ n³` immediately. And the corpus's
own measurement is that `h_max` **is** `O(1)` — `h_max = 3` at `n = 1024` (`p = 1492993`, syndrome
`(1, 170161)`, `HMAX_3_AT_N_1024_REFUTED.md`), against the provable `n^{2/3} ≈ 102`.

> **The whole `α = 0` column is parametrised by a quantity measurement puts at `3`.** The distance
> from `18/5` to `3` is entirely the distance between `h_max = 3` (observed) and `h_max ≪ s^{3/5}`
> (proved). The VSS ladder walks `β` from `2/3` toward `1/2` and **stops there** — it cannot reach
> `β = 0`, so the `α = 0` column converges to `7/2` and no further.

---

## 4. `[THE IDENTITY]` Conj:SA sits exactly on the saturation boundary — for **every** `β` and `δ`

**Requirement.** `E = 3` ⟺ `β − α(1−δ) = 0` ⟺

```text
      α_req  =  β/(1−δ) .
```

**Ceiling.** `R` is constant on rotation orbits, and

```text
      Σ_{orbits} R  =  (Σ_z R)/n  =  n²p/n  =  np ,     #orbits = p²/n ,
      ⟹  mean R per orbit  =  n²/p  ∈  (1/4, 1)  —  order 1 .
```

So a **random** family of `H` orbits has `LHS ≍ H` against `RHS = CH^δ t^β`, and `(★)` can hold only
while `H^{1−δ} ⩽ C't^β`, i.e.

```text
      α_max  =  β/(1−δ) .
```

```text
      ┌────────────────────────────────────────────────────────────────────────┐
      │        α_req  =  α_max  =  β/(1−δ)      for EVERY β and δ .            │
      └────────────────────────────────────────────────────────────────────────┘
```

> ### Improving `β` never buys slack in the systems direction. It moves the requirement and the
> ceiling **by the same amount**.

| `β` | `α_req = α_max` (at `δ = β`) |
|---|---|
| 2/3 | **2** |
| 3/5 | **3/2** |
| 4/7 | **4/3** |
| → 1/2 | **→ 1** |

So the `18/5` result is worth `Δα = 1/2` (requirement `t² → t^{3/2}`), and the **entire** remaining
VSS ladder is worth only `Δα = 1/2` more (`t^{3/2} → t`). **The systems requirement never drops below
`h ⩽ t`.**

`[WHY THE IDENTITY IS FORCED, AND WHY IT IS THE HONEST STATEMENT]` It is not a coincidence and it does
not depend on the shape of `(★)`. Conj:SA asserts `λ₀ = O(1)` — that the collision count is already at
the level a random family produces. **Any bound strong enough to prove it must therefore be tight
against random families.** That is the same content as `THE_LARGE_VALUES_REFORMULATION.md` §2's
"Gaussian at the sixth moment", reached from the Stepanov side instead of the Fourier side, and the
same content as the KSV pigeonhole coincidence `t⁴/p ≍ 3t²` at `|G| ≍ √p`. **Three independent routes,
one verdict: at `n ≍ √p` the target is exactly the random level, so no exponent-improving programme
can reach it — only a constant-factor argument can.**

---

## 5. Status

| item | tag |
|---|---|
| `[CORRECTS MY OWN GUESS]` `s^{18/5}` is **pointwise** (`X(z) ⩽ Cs^{3/5}`) — the `α = 0` rung, not `α = 6/5` | **[CORRECTION]** |
| VSS per-fibre ladder `β_k = (k+1)/(2k+1)`: `2/3, 3/5, 4/7, … → 1/2` | **[LIT — `vs_ladder_adaptation.md`]** |
| **`(★_{α,β,δ})` ⟹ `Σ_z C(g,2) ≪ n^{3 + β − α(1−δ)}`** | **[THM, conditional on `(★)`]** |
| `E(0,2/3) = 11/3` (published), `E(0,3/5) = 18/5` (parallel lane), `E(0,1/2) = 7/2` (ladder limit) | **[DERIV — all three are the `α = 0` column]** |
| `E(1/2,2/3) = 7/2 < 18/5` — **half a unit of `α` beats one rung of `β`** | **[DERIV]** |
| `E(0,0) = 3`: **`h_max = O(1)` ⟹ Conj:SA**, and `h_max` is measured `= 3` at `n = 1024` | **[DERIV + MEASURED]** |
| **`α_req = α_max = β/(1−δ)` identically, for every `β` and `δ`** | **[THM — the point]** |
| ⟹ improving `β` moves requirement and ceiling together; `18/5` buys `Δα = 1/2`, the rest of the ladder `Δα = 1/2` | **[DERIV]** |
| ⟹ the systems requirement **never drops below `h ⩽ t`** | **[DERIV]** |
| ⟹ **Conj:SA is exactly the random level, so it is a constant-factor target, not an exponent target** | **[DERIV — agrees with the Fourier and pigeonhole routes]** |
