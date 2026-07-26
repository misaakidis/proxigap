# The homogeneity hypothesis **is** soft — and softening it moves the obstruction onto something worse

*2026-07-26. Companion to `VM_range_constraint_located.md`, which located the range constraint
`h < (1/81)|G|^{4/3}` at the multiplicity floor `D ⩾ 1` and showed a reparameterisation extends it
to `|G|^{8/3}`, leaving `§5.1` — "`P` must be homogeneous … **this hypothesis is untouched and is
now the leading obstruction**" — as the residue. This note tests that residue. Script:
`experiments/homogeneity_softness.py`. **Verdict: homogeneity itself is soft (a weighted-homogeneous
substitute exists and is exact), but what homogeneity *serves* is not, and the binding constraint
moves from the range — which we had just bought — to the *number of cosets*, which is `≈ n` and
cannot be bought.** This is a downgrade of G12.*

---

## 1. What homogeneity is actually used for `[VERIFIED from the proof text]`

In the proof of VM Theorem 3, homogeneity enters in **exactly one place**:

> "`l = γμⁿ` for some `μ ∈ F*_p` and the equation `P(x,y) = l = γμⁿ` is equivalent to the equation
> `P(x/μ, y/μ) = γ`. … Also, note that `μ⁻¹G ∩ G = ∅`."

So homogeneity is not load-bearing as *geometry*. Its sole job is a **change of bookkeeping**: turn
`h` different right-hand sides `l₁,…,l_h` into **one** right-hand side `γ` over `h` **disjoint**
translates `μᵢ⁻¹G`. The averaging in `N_h ⩽ 32h^{3/4}n⁵|G|^{2/3}` is then a single Stepanov count on
a variable set of size `h|G|`, not `h` separate counts.

Two independent requirements are hiding under one word:

| | requirement | what it needs |
|---|---|---|
| **(H1)** | a scaling action relating the members of the family | `P` homogeneous — or *any* graded action |
| **(H2)** | the translates `μᵢ⁻¹G` pairwise **disjoint** | the `μᵢ` in **distinct cosets** of `G` in `F_p^*` |

**(H1) is soft. (H2) is not.** They were tested separately.

---

## 2. (H1) is soft: our family is **weighted**-homogeneous `[DERIV + VERIFIED]`

Eliminating `x₃ = s − x₁ − x₂` from `Σxᵢ = s`, `Σxᵢ² = q`:

```text
x₁² + x₂² + (s−x₁−x₂)² = q
⟺  2x₁² + 2x₁x₂ + 2x₂² − 2s(x₁+x₂) + s² = q
⟺  P_{s,q}(x₁,x₂) := x₁² + x₁x₂ + x₂² − s(x₁+x₂) + (s²−q)/2 = 0 .
```

Again the Eisenstein form `Q(x₁,x₂) = x₁²+x₁x₂+x₂²` (`rotation_coincidence_picture.md`), now as the
degree-2 part of an inhomogeneous conic. `P_{s,q}` is **not** homogeneous — but:

> ### The substitute `[DERIV, exact]`
> ```text
>     P_{s,q}(λx₁, λx₂)  =  λ² · P_{s/λ,  q/λ²}(x₁, x₂)      for all λ ∈ F_p^* .
> ```
> **The family is weighted-homogeneous of degree 2 with weights `(1,2)` on the parameters `(s,q)`.**
> Direct check: `λ²Q(x) − λs(x₁+x₂) + (s²−q)/2` on both sides.

`[MEASURED]` Zero failures on 2000 random `(x₁,x₂,s,q,λ)` at `p = 4289` and `p = 17921`.

The weight vector `(1,2)` **is** the corpus's Formula-1 invariant `t = q/s²`: the invariants of the
weighted action are exactly the functions of `t`. So the substitute is not a new object — it is the
group-theoretic source of an invariant the corpus already uses.

**VM's rescaling step therefore goes through verbatim** with `μⁿ ↦ λ²` and the single parameter `γ`
replaced by the orbit label `t = q/s²`. `[H1 CLOSED — soft]`

### 2b. A byproduct worth banking: an exact `|G|`-fold symmetry of the fibre count

Restricting the action to `λ ∈ G = μ_n` gives `λ⁻¹G = G`, so the variable set is *preserved* and the
substitute becomes an exact symmetry of the count function `R(s,q) = #{x ∈ μ_n³ : e₁ = s, p₂ = q}`:

```text
     R(s, q)  =  R(s/λ, q/λ²)        for every λ ∈ μ_n .          [MEASURED: 0 failures / 400 fibres, n = 64, 128]
```

Hence the structure of the `(s,q)`-plane:

```text
p² points  →  ≈ p orbits (level sets of t = q/s²) of size ≈ p
each orbit  =  [F_p^* : G] ≈ n  coset classes  ×  |G| = n  copies of EQUAL count.
```

> **`[NEW — bankable]`** Every census over `(s,q)` is `n`-fold redundant, and the redundancy is
> exact, not statistical. One representative per coset class suffices — an immediate factor-`n`
> saving in `M4`, `M5` and any future fibre census.

---

## 3. (H2) is hard, and it is now the binding constraint `[DERIV + MEASURED — the point]`

Disjointness of `μᵢ⁻¹G` forces the `μᵢ` into distinct cosets, so

```text
     h  ⩽  [F_p^* : G]  =  (p−1)/|G| .
```

In our window `p ≍ n²`, `|G| = n`, this is **`h ≲ n`**.

| `n` | `p` | index `(p−1)/n` | nonempty fibres | bundles needed |
|---|---|---|---|---|
| 64 | 4289 | **67 = 1.05 n** | 45 760 (`≈1.05·n³/6`) | 682 `≈ n²/6` |
| 128 | 17921 | **140 = 1.09 n** | 357 376 | 2 552 `≈ n²/6` |
| 256 | 65537 | **256 = 1.00 n** | 2 821 376 | 11 021 `≈ n²/6` |

Set against what we had just bought:

| cap on `h` | value at `n = 128` |
|---|---|
| VM published range `|G|^{4/3}` | 645 |
| **reparameterised range `|G|^{8/3}`** (`VM_range_constraint_located.md` §3) | 416 128 |
| **coset cap `(p−1)/|G|`** | **140** |
| what G12 needs (`h₂ ≈ n²/72` typical, `n³/72` worst) | 227 – 29 128 |

> ### The obstruction moved, and it moved onto worse ground `[DERIV]`
> The range constraint was soft — a floor on a free parameter, bought back by a reparameterisation.
> The coset cap is **the index of `G` in `F_p^*`**, a structural invariant of the configuration. In
> the window `p ≍ n²` it equals `≈ n`, which is **below the published range cap, far below the
> reparameterised one, and below what G12 needs by a factor `n` (typical) to `n²` (worst).**
> **Buying the range back bought nothing: it was never the binding constraint once homogeneity was
> replaced.**

This is a correction to the optimism of `VM_range_constraint_located.md` §4. That table's "typical
gap closes outright" is **withdrawn**: it compared the need against the *range* cap while (H2) was
still parked as "untouched". With (H2) evaluated, the operative cap is `n`.

---

## 4. How much is left after summing over orbits — the decisive number `[DERIV + MEASURED]`

VM still applies *within* one orbit, on its `≈ n` coset classes. Dyadically, with
`m_k(orbit) = #{coset classes in that orbit carrying `R ⩾ 2^k`}`:

```text
2^k · m_k  ⩽  N_{m_k}  ≪  m_k^{3/4}|G|^{2/3}   ⟹   m_k ≪ |G|^{8/3} / 2^{4k} ,
```
which is informative only once it falls below the cap `≈ |G|`:

```text
     |G|^{8/3}/R⁴ < |G|   ⟺   R  >  |G|^{5/12}  =  n^{5/12} .
```
`[MEASURED ✓]` predicted thresholds `5.66 / 7.36 / 10.08` at `n = 64/128/256`; measured
`5.59 / 7.38 / 10.08`.

Now sum over the `≈ p ≈ n²` orbits, each contributing `|G| = n` equal-count copies, and compare
against the **free** bound from the exact identity `Σ_{s,q} R = n³`:

```text
     VM, summed:   h_R  ≲  n² · n · min( n,  n^{8/3}/R⁴ )  =  n³ · min( n, n^{8/3}/R⁴ )
     free:         h_R  ⩽  n³ / R .
```
VM beats the identity iff `n^{8/3}/R⁴ < 1/R`, i.e.

```text
     R  >  |G|^{8/9}  =  n^{8/9} .
```

| `n` | threshold `n^{8/9}` | **observed max `R`** | `h_{R⩾8}` |
|---|---|---|---|
| 64 | 39.4 | **6** | 0 |
| 128 | 79.4 | **12** | 384 |
| 256 | 147.0 | **12** | 7 552 |

> ### `[MEASURED-backed exclusion]`
> **Summed over the orbit foliation, VM's averaged bound is dominated by the free identity
> `ΣR = n³` at every fibre level that actually occurs.** It would need a fibre carrying
> `R > n^{8/9}`; the observed maxima are `6, 12, 12`, an order of magnitude below the thresholds
> `39, 79, 147` — and the **gap widens with `n`**. The averaging is **intra-orbit**, and the `≈ n²`
> orbits are exactly the direction in which it sees nothing.

That is the same `ℓ^∞`-vs-`ℓ²` failure as G4/G6/G15, one level up: VM is an *averaged* bound, but the
average it takes is over the wrong index — over cosets within an orbit, whereas `R₃ = ΣR²` needs
control across orbits.

`[MEASURED — and it settles the shape]` `max R` goes `6, 12, 12` at `n = 64, 128, 256`: it is **not**
growing like a power of `n`, while the threshold `n^{8/9}` is. **The exclusion in §4 therefore gets
stronger, not weaker, with scale** — VM's per-orbit saving is asymptotically inert on this object.

`[CONSISTENCY ✓]` The excess lives entirely in the `R > 6` fibres (`6` is the generic `S₃`-orbit
size), and `h_{R⩾8}` goes `0, 384, 7552` — at `n = 256` the window prime is `p = 65537`, the corpus's
own hot prime with `Exc = 472 320`. `Σ_{R⩾8}(R²−36) ⩽ 7552·108 = 815 616`, the right order.

---

## 5. Where this leaves G12

| claim | status before | status now |
|---|---|---|
| range `h < |G|^{4/3}` is the obstruction | leading | **false — it is soft** (`VM_range_constraint_located.md`) |
| homogeneity of `P` is the obstruction | leading (§5.1) | **false — weighted homogeneity substitutes exactly** (§2) |
| **coset count `h ⩽ (p−1)/|G| ≈ n`** | not on the board | **the obstruction, and structural** (§3) |
| VM summed over orbits beats `ΣR = n³` | assumed | **false below `R = n^{8/9}`; observed `R ⩽ 12`** (§4) |

> **G12 is downgraded from "the one live lead" to "a lead with a located, structural blocker".** It
> is not dead: what would revive it is a bundling across *orbits* rather than within one — i.e. a
> second group action on the `(s,q)`-plane commuting with the weighted scaling. The only candidate
> in sight is Frobenius `x ↦ x^ℓ`, which permutes orbits; whether it can be made to supply
> disjointness is untested. `[OPEN — the successor question]`

Note the shape of the failure: **every softening succeeded, and the constraint kept relocating.**
Range → homogeneity → coset count. Each move was a real gain in generality and each landed on a
tighter cap. That pattern is itself evidence that `h ≲ index` is not an artifact of VM's proof but a
feature of subgroup-coset counting: **you cannot average over more right-hand sides than there are
cosets, because beyond that the translates overlap and the count double-covers.**

---

## 6. Status

| item | tag |
|---|---|
| homogeneity used in **exactly one place** in VM Thm 3, for disjointness of `μᵢ⁻¹G` | **[VERIFIED source]** |
| the hypothesis splits into (H1) graded action + (H2) distinct cosets | **[DERIV]** |
| `P_{s,q}(λx) = λ²P_{s/λ,q/λ²}(x)` — weighted-homogeneous, weights `(1,2)` | **[DERIV + MEASURED]** 0/2000 failures |
| weights `(1,2)` **are** Formula 1's invariant `t = q/s²` | **[DERIV]** |
| **`R(s,q) = R(s/λ,q/λ²)` for `λ ∈ μ_n` — exact `n`-fold count symmetry** | **[MEASURED]** 0/400 — *new, bankable* |
| `(s,q)`-plane `= ≈p` orbits `×` `≈n` cosets `×` `n` equal copies | **[DERIV + MEASURED]** |
| **coset cap `h ⩽ (p−1)/|G| = 1.05n, 1.09n` measured** | **[MEASURED]** |
| **the cap is below the published range, the reparameterised range, and the need** | **[DERIV — the obstruction relocated]** |
| VM bites per-orbit only for `R > n^{5/12}` | **[DERIV + MEASURED]** 5.59 / 7.38 vs predicted 5.66 / 7.36 |
| **summed over orbits, VM is dominated by `ΣR = n³` unless `R > n^{8/9}`; observed `R ⩽ 12`** | **[MEASURED-backed exclusion]** |
| `max R = 6, 12, 12` at `n = 64, 128, 256` — flat, while `n^{8/9}` grows ⟹ exclusion strengthens | **[MEASURED]** |
| `VM_range_constraint_located.md` §4 "typical gap closes outright" | **[WITHDRAWN]** — compared against the wrong cap |
| successor: a second action bundling *across* orbits (Frobenius?) | **[OPEN]** |
