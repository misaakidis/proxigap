# The incidence-geometry sweep — and the decisive find: our object is the **critical Vinogradov system**, whose interval analogue provably **has a logarithm**

*2026-07-26. Executes the `[ACTION]` from `orbits_glossary_and_LP_majorant_attempt.md` §5. The
incidence literature itself gives little (§2), but naming the object correctly located it in a
completely different classical family, and that identification is the most important thing in this
note: **Conj:SA is the multiplicative-subgroup analogue of a statement that is FALSE over the
integers.** §3 records a new exact decomposition, verified to the digit.*

---

## 1. The identification `[DERIV — decisive]`

`R₃ = #{(x₁,x₂,x₃,y₁,y₂,y₃) ∈ μ_n⁶ : Σxᵢ = Σyᵢ , Σxᵢ² = Σyᵢ²}` **is the Vinogradov system of degree
`k = 2` in `s = 3` variables**, with the variables restricted to `μ_n` instead of an interval:

```text
     J_{s,k}(N)  =  #{ x,y ∈ [1,N]^s :  Σ xᵢ^j = Σ yᵢ^j ,  j = 1,…,k } .
```

`s = 3, k = 2` is **exactly the critical case** `s = k(k+1)/2`, where the two terms of the main
conjecture `N^s + N^{2s−k(k+1)/2}` coincide (`N³` and `N³`) — and at the critical case the truth
carries an extra logarithm:

```text
     J_{3,2}(N)  ≍  N³ log N            (classical; asymptotic constant 18/π² by Blomer–Brüdern)
```

The corpus already measured exactly this in its `ℤ`-model: `Exc_ℤ /(N³ log N) → 18/π² = 1.8238`.

> ### `[DERIV — the sharpest statement of the difficulty]`
> **The interval analogue of Conj:SA is FALSE.** Over `[1,N]` the excess is `≍ N³ log N`, not `O(N³)`.
> Conj:SA asserts that `μ_n` behaves **strictly better than an interval of the same size** — that the
> logarithm present over `ℤ` is absent over a multiplicative subgroup.
>
> This is a **fourth constraint** on the missing ingredient, alongside the three in
> `THE_OBJECT_AND_THE_GAP.md` §4: **it must distinguish `μ_n` from an interval.** Any argument that
> would also apply to `[1,N]` cannot work, because over `[1,N]` the conclusion is false.

**And it says where the `ℤ` log comes from, hence what must be absent here.** The `ℤ` logarithm is a
**divisor-function** phenomenon: `Σ_{s,q} r(s,q)²` over an interval is dominated by the second moment
of the number of representations, which is a divisor sum. `μ_n` has no divisor structure — it is
multiplicatively rigid by construction — which is the mechanism the conjecture is implicitly betting
on. **That bet has never been articulated in the corpus, and it is now the cleanest heuristic reason
to believe Conj:SA.**

`[CAUTION — this also sharpens the four-logs warning]` The `ℤ`-model log and the `n³ log n` from the
`ℓ^∞` route (`orbits_glossary_and_LP_majorant_attempt.md` §4, a Gaussian maximum over `p²`
frequencies) are **different objects with different mechanisms**, and they happen to have the same
size. Do not conflate them.

---

## 2. What the incidence literature actually offers `[VERIFIED src]`

| result | statement | verdict here |
|---|---|---|
| **Rudnev**, point–plane incidences in `PG(3,F)` | `I(P,Π) = O(m√n + mk)` for `n` points, `m ⩾ n` planes, `k` = max collinear points, `n < p²` | the workhorse of the field; **not yet set up for our system** — see §4 |
| **de Zeeuw**, short proof (arXiv:1612.02719) | same bound via a direct geometric map to line–line intersections | useful for adapting the hypotheses |
| **point–variety incidences** (arXiv:2408.10977, SIAM JDM 2025) | incidences of points with varieties, via singular values of the incidence matrix | the natural generalisation to try; unread |
| **Rudnev–Shkredov**, additive energy on the **paraboloid** | sharp `L²` restriction in 4D, improved energy of sets on the paraboloid in 3D; best `R_P^*(2 → 32/9)` | **their central object is our free case** — see below |
| Murphy–Petridis–Roche-Newton–Rudnev–Stevens | `E(A) ≲ \|A\|^{49/20}` for small multiplicative doubling, incl. subgroups of order `O(√p)` | second-order energy of a *set*, not third-order energy of a *curve* |

> ### The mismatch, precisely `[DERIV + MEASURED]`
> The paraboloid-energy literature studies the **second-order** energy `#{a+b = c+d}` on a paraboloid.
> For the parabola `Γ = {(t,t²)} ⊂ F_p²` that quantity is **trivially exact**: `a+b = c+d` in `F_p²`
> forces `t₁+t₂ = t₃+t₄` and `t₁²+t₂² = t₃²+t₄²`, hence `{t₁,t₂} = {t₃,t₄}`. Measured:
> ```text
>      max r₂ = 2  exactly ,     E₂(Γ) = 2n² − n  exactly      (n = 16 and 32, verified)
> ```
> **So the literature's hard case is our free case, and our hard case (third order) is not treated
> there.** In two dimensions the parabola's second-order energy has no content; all the content moves
> to `E₃`, which is where nobody is looking.

`[CLEAN UNKNOWN]` No incidence-geometry result bounds the **third-order** additive energy of a
subgroup-restricted conic. Fifth independent sweep, same absence.

---

## 3. A new exact decomposition `[DERIV + MEASURED — verified to the digit]`

Writing `r₂ = 1_Γ * 1_Γ` and `r₃ = r₂ * 1_Γ`, and expanding `E₃ = Σ_v r₃(v)²`:

```text
     E₃(Γ)  =  Σ_{d} r_{Γ−Γ}(d) · C(d) ,        C(d) = Σ_v r₂(v) r₂(v+d) .
```

Two exact structural facts make this useful, both special to the parabola:

```text
     r₂(v) ⩽ 2                    for all v          (E₂ trivial)
     r_{Γ−Γ}(d) = 1               for all d ≠ 0      — because (a,a²) − (b,b²) = (a−b)(1, a+b),
                                                        so a nonzero difference determines the pair
     ⟹ |Γ − Γ| = n² − n + 1       exactly            (measured 241 at n = 16, 993 at n = 32 ✓)
```

Splitting off `d = 0` (`r_{Γ−Γ}(0) = n`, `C(0) = E₂`):

```text
     E₃  =  n·E₂  +  Σ_{d ∈ (Γ−Γ)∖{0}} C(d)  =  n(2n²−n)  +  Σ_{d≠0} C(d) ,
     and         Σ_{d≠0} C(d)  =  4n(n−1)²  +  Exc .
```

`[MEASURED — exact]`

| `n` | `p` | `Σ_d r_{Γ−Γ}C` | `R₃` direct | `n·E₂` | `Σ_{d≠0}C` | `4n(n−1)²` | `Exc` |
|---|---|---|---|---|---|---|---|
| 16 | 257 | 22 480 | 22 480 ✓ | 7 936 | 14 544 | 14 400 | **144 ✓** |
| 32 | 1153 | 187 520 | 187 520 ✓ | 64 512 | 123 008 | 123 008 | **0 ✓** |

> ### Conj:SA as an incidence statement `[DERIV]`
> `C(d) = #{(a,b,a',b') ∈ Γ⁴ : (a+b) − (a'+b') = d}`, so
> ```text
>      Conj:SA   ⟺   #{ (a,b,a',b') ∈ Γ⁴ : (a+b) − (a'+b') ∈ (Γ−Γ)∖{0} }  =  4n³ + O(n³) ,
> ```
> i.e. **the difference set of `Γ+Γ` meets `Γ−Γ` only trivially, up to `O(n³)`.** The trivial `4n³`
> comes from `a = g, a' = g', b = b'` and its reflections. A random model gives
> `|Γ−Γ|·n⁴/p² ≈ n²` for the non-trivial part — the familiar factor-`n` cushion.
>
> **This is the incidence-theoretic form**: a correlation between a sumset and a difference set of the
> same curve, which is exactly the shape Rudnev-type theorems address. `[ACTION — set it up]`

---

## 4. Why Rudnev has not been applied, and the honest prior

Rudnev gives `I = O(m√n + mk)`. Choosing the point set as `Γ` (`n` points) and the planes as the
`≈ n²` conditions indexed by `d ∈ Γ−Γ` would give `I ≲ n²√n + n²k`, which is **below `n³` whenever
`k ≲ n`** — superficially promising. But the incidence structure has not actually been constructed:
the system is 4-variable (`a,b,a',b'`), not 3, so it does not map onto point–plane incidences without
a further reduction, and the `k` (maximum collinearity) term is exactly where subgroup structure
would bite.

`[HONEST PRIOR]` **Low for a constant, moderate for an exponent.** Rudnev-type theorems yield
exponents and typically degrade at `|Γ| ≈ √p` — the same critical scale where Weil dies and where
this problem lives. But this is the first framing in which the object is a *point set in a plane*
rather than a multiplicative subgroup, and the reduction in §3 is a genuine, verified starting point.

---

## 5. Status

| item | tag |
|---|---|
| **`R₃` is the critical Vinogradov system `J_{3,2}` over `μ_n`** | **[DERIV — decisive]** |
| **`J_{3,2}(N) ≍ N³ log N` over an interval ⟹ the interval analogue of Conj:SA is FALSE** | **[VERIFIED src + corpus `ℤ`-model]** |
| ⟹ **fourth constraint: any proof must distinguish `μ_n` from an interval** | **[DERIV]** |
| the `ℤ` log is a divisor-function effect; `μ_n`'s multiplicative rigidity is the implicit bet | **[DERIV — the cleanest heuristic for Conj:SA, previously unarticulated]** |
| `r₂ ⩽ 2` and `E₂(Γ) = 2n²−n` exactly — the parabola's second-order energy is free | **[MEASURED ✓]** |
| ⟹ the Rudnev–Shkredov paraboloid-energy line addresses **our free case** | **[DERIV — mismatch located]** |
| `r_{Γ−Γ}(d) = 1` for `d ≠ 0`; `\|Γ−Γ\| = n²−n+1` exactly | **[DERIV + MEASURED ✓]** |
| `E₃ = n·E₂ + Σ_{d≠0} C(d)` and `Σ_{d≠0}C(d) = 4n(n−1)² + Exc` | **[DERIV + MEASURED — exact at n = 16, 32]** |
| **Conj:SA ⟺ `(Γ+Γ)−(Γ+Γ)` meets `Γ−Γ` only trivially up to `O(n³)`** | **[DERIV — the incidence form]** |
| Rudnev point–plane, de Zeeuw, point–variety (2024) — located, not yet applied | **[ACTION]** |
| no incidence result bounds third-order energy of a subgroup-restricted conic | **[CLEAN UNKNOWN — fifth sweep]** |
