# The `h^{2/3}` systems lever is **not** exploitable — the family is forced onto a single dilation line, and those lines carry **at most one collision**

*2026-07-27. I flagged KSV Thm 1.2's `h^{2/3}` cost for `h` simultaneous equations as "the one
genuinely new lever in the paper for us". Reading eq. (1.10) and the proof kills it, for a reason
that has nothing to do with the `h ⩽ √t` constraint I was worried about. What the exercise does buy
is an exact ladder that places the published `n^{11/3}` and Conj:SA as two rungs of one statement.*

---

## 1. `[THE KILLER — eq. (1.10)]` the `h` polynomials are **dilates of a single `P`**

I had read Theorem 1.2 as bounding a sum over `h` *arbitrary* curves. It does not. Verbatim, KSV fix

```text
      (1.10)      P_k(X,Y) = P(λ_k X, μ_k Y) ∈ 𝒫 ,   k = 1,…,h ,     𝒫 = {P(λX, μY) : λ,μ ∈ F_p^*} ,
```

pairwise `G`-independent (`P_i = γ·P_j(uX,vY)` for no `(u,v) ∈ G²`, `γ ∈ F_p^*`). And the proof uses
exactly that: (2.1) sets `F_i = λ_i^{−1}G × μ_i^{−1}G`, `E = ⋃F_i`, and the displayed bijection

> *"Since the polynomials `P_k` are `G`-independent, the sets `F_k` are disjoint and also there is a
> one-to-one correspondence between the zeros: `P_k(X,Y) = 0, (X,Y) ∈ G²` ⟺ `P(u,v) = 0`,
> `(u,v) = (λ_k^{−1}X, μ_k^{−1}Y) ∈ F_k`."*

> ### Theorem 1.2 is **one curve on `h` translated grids**, not `h` curves on one grid.
> A large-values argument needs the second. The theorem says nothing about it.

**What the family is, for us.** With `P_z(X,Y) = Y − X³ + e₁X² − e₂X`,

```text
      P_z(λX, μY) = 0   ⟺   Y = (λ³/μ)·[ X³ − (e₁/λ)X² + (e₂/λ²)X ] ,
```

so taking `μ = λ³` (any other `μ` just re-targets the count into a coset `≠ μ_n`) the dilate is
`P_{z'}` with

```text
      z' = ( e₁/λ , e₂/λ² )      ⟹      j := e₁²/e₂   is INVARIANT.
```

`G`-independence of `P_{λ_i}`, `P_{λ_j}` holds exactly when `λ_i/λ_j ∉ μ_n`, which is exactly when
`z_i`, `z_j` lie in **different rotation orbits** (`z ↦ (we₁, w²e₂)`, `w = λ_j/λ_i`).

> ### `[THM]` The admissible `h`-family through `z` is precisely:
> **the syndromes on the line `e₁²/e₂ = j`, one per rotation orbit, `h ⩽ √n` of the `(p−1)/n` of them.**
>
> `j` is rotation-invariant (`(we₁)²/(w²e₂) = e₁²/e₂`), so this is well defined on orbits, and each
> `j`-line is a union of exactly `(p−1)/n ≈ n` rotation orbits. There are `p−1 ≈ 2n²–4n²` lines.

---

## 2. `[MEASURED — full windows]` a `j`-line carries **at most one** collision

If the lever is to do anything, collisions must **concentrate** on `j`-lines. They do the opposite.
`experiments/ksv_dilation_line_test.py`, direct census, every prime in the window:

| `n` | primes | collision **orbits** | distinct `j`-lines occupied | **max orbits on one line** | KSV allowance `√n` |
|---|---|---|---|---|---|
| 32 | 23 | 10 | 10 | **1** | 5.7 |
| 64 | 49 | 41 | 40 | **2** | 8.0 |
| 128 | 68 | 68 | 68 | **1** | 11.3 |

`orbits per occupied line = 1.000 / 1.025 / 1.000`.

> ### The admissible family contains **one** collision. Theorem 1.2 therefore collapses to its
> `h = 1` case — which is Corvaja–Zannier, which is the published `n^{11/3}`.

The single `h = 2` instance is at `n = 64`, `p = 7937` — the hot prime, `18` of the window's `41`
collision orbits. Birthday expectation over the whole window is `≈ 0.03`, so one occurrence is a
`≈ 3 %` event: mildly high, a single instance, **no structure claimed**. Even taken at face value
`h = 2` buys `2/2^{2/3} = 1.26`, a constant.

`[AND IT COULD NOT HAVE BEEN OTHERWISE]` The arithmetic forces it. `g` is constant on rotation orbits
(Lemma 6), so

```text
      Σ_{orbits} g  =  (Σ_z g)/n  =  C(n+2,3)/n  ≈  n²/6 ,      spread over  p−1 ≈ 2n²–4n²  lines .
```

> **A typical `j`-line carries `≈ n²/(6(p−1)) ∈ (1/24, 1/6)` of a multiset.** KSV's allowance of `√n`
> orbits per line exceeds the mass that exists on a line by a factor `≈ n^{3/2}`. The constraint
> `h ⩽ √t` is not the binding one — **the family is empty long before it binds.**

---

## 3. `[A SECOND, INDEPENDENT SLACKNESS]` the hypothesis ceiling is exactly where the conclusion goes vacuous

Our curve is a **graph**: `deg_Y P_z = 1`. So for fixed `z`, summing the coset counts
`#{x ∈ μ_n : φ_z(x) ∈ bμ_n}` over **all** `≈ n` cosets `b` gives **exactly `n`** — every `x ∈ μ_n`
lands in one coset. Hence the KSV bound is informative only when

```text
      C h^{2/3} t^{2/3} < n = t      ⟺      h  <  t^{1/2}/C^{3/2} ,        C = 12mn(m+n)g = 144g .
```

> **The theorem's own hypothesis `t ⩾ h²` (i.e. `h ⩽ t^{1/2}`) is *exactly* the point at which its
> conclusion becomes vacuous for a graph curve at `t ≍ √p`.** Zero margin — the two constraints
> coincide. This is a second, structurally independent reason the lever cannot bite, and it holds
> even if one waives (1.10).

---

## 4. `[THE VALUABLE PART]` the counterfactual ladder: `11/3` and Conj:SA are two rungs of one statement

Suppose — counterfactually — the same bound held for `h` **arbitrary** `G`-independent curves, under
a hypothesis `h ⩽ t^α`:

```text
      (★_α)     Σ_{i=1}^{h} #{(u,v) ∈ G² : P_i(u,v) = 0}  <  C h^{2/3} t^{2/3} ,     h ⩽ t^α .
```

Let `O(λ) = #{rotation orbits with g(z) ⩾ λ}`. Since distinct multisets over one syndrome have
distinct `e₃` and hence disjoint preimages, `R(z) ⩾ 2g(z)`. Applying `(★_α)` to `H` orbits with
`g ⩾ λ`:

```text
      2λH  ⩽  C H^{2/3} t^{2/3}      ⟹      H  ⩽  (C/2λ)³ t² .
```

Taking `H = t^α` gives a contradiction unless `λ ⩽ λ₀ := (C/2)·t^{(2−α)/3}`. Split the collision count
`K = Σ_z C(g,2) = n·Σ_{λ⩾2}(λ−1)O(λ)` at `λ₀`, using `Σ_{λ⩾2}O(λ) ⩽ Σ_{orbits} g ≈ n²/6` below and
`O(λ) ⩽ (C/2λ)³t²` above:

```text
      K  ≪  n·[ λ₀·n²/6  +  (C/2)³n²/λ₀ ]  ≍  λ₀ n³ ,
```

```text
      ⟹      Σ_z C(g,2)  ≪  n^{ 3 + (2−α)/3 } .
```

| `α` (hypothesis `h ⩽ t^α`) | exponent | what it is |
|---|---|---|
| **0** (pointwise, `h = 1`) | **`11/3`** | **exactly the published Corvaja–Zannier / OSV 2024 record** |
| **1/2** (KSV as proved) | `7/2` | what the lever *would* give — if (1.10) did not confine the family |
| 1 | `10/3` | — |
| **2** | **`3`** | **exactly Conj:SA** |

> ### The published record `n^{11/3}` **is** the `h = 1` rung of this ladder, and Conj:SA **is** the
> `h ⩽ t²` rung. The whole problem is the exponent `α` in KSV's hypothesis.

`[AND α = 2 IS THE SHARP CEILING — no structure needed to see it]` `R` is constant on rotation orbits
and `Σ_{orbits} R = (n²p)/n = n³` over `≈ n³` orbits, so the **average `R` per orbit is `1`**. A
*random* family of `H` orbits therefore has `LHS ≈ H` against `RHS = C H^{2/3}t^{2/3}`, and these are
equal at

```text
      H  =  C³ t²        —  so (★_α) is FALSE for α > 2, for random families, unconditionally.
```

At the extreme `h = t³` (all orbits) it fails outright: `LHS = n³` against `RHS = C n²·n^{2/3} = Cn^{8/3}`.

> **So Conj:SA is equivalent to `(★_α)` at `α = 2`, which is exactly the largest `α` for which
> `(★_α)` is not already false.** That is a reformulation, not a lever — but it is a sharp one, and
> it says the `√p` scale is where this entire circle of ideas terminates, which is the same verdict
> the pigeonhole coincidence (`t⁴/p ≍ 3t²`) and the pointwise ceiling reached independently.

---

## 5. Status

| item | tag |
|---|---|
| `[RETRACTS MY OWN FLAG]` eq. (1.10) forces the `h` polynomials to be **dilates of one `P`** | **[LIT — verbatim]** |
| Thm 1.2 = **one curve on `h` translated grids**, not `h` curves on one grid | **[LIT — from the proof, (2.1)]** |
| for `P_z`, the admissible family = syndromes on one line `j = e₁²/e₂`, one per rotation orbit | **[THM]** |
| `j = e₁²/e₂` is rotation-invariant; each `j`-line = `(p−1)/n` orbits; `p−1` lines | **[THM]** |
| **collision orbits per `j`-line: `1.000 / 1.025 / 1.000` at `n = 32/64/128`, max `2`** | **[MEASURED — full windows]** |
| ⟹ **the family holds one collision; Thm 1.2 collapses to `h = 1` = the published `n^{11/3}`** | **[DERIV — the answer]** |
| a `j`-line carries `≈ 1/24`–`1/6` of a multiset; the `√n` allowance overshoots by `≈ n^{3/2}` | **[DERIV]** |
| `deg_Y P = 1` ⟹ coset total is exactly `n` ⟹ bound informative only for `h < t^{1/2}/C^{3/2}` | **[DERIV — zero margin]** |
| **ladder: `(★_α)` ⟹ `Σ_z C(g,2) ≪ n^{3+(2−α)/3}`** | **[THM, conditional on `(★_α)`]** |
| `α = 0` ⟹ `n^{11/3}` = **the published record is the `h = 1` rung** | **[DERIV]** |
| `α = 2` ⟹ `n³` = **Conj:SA exactly** | **[DERIV]** |
| `(★_α)` is **false for `α > 2`** for random families (`Σ_{orbits}R = n³` over `n³` orbits) | **[DERIV — sharp]** |
