# The proof chain, parametrized

> **SUPERSEDED (2026-08-20) by `/CHAIN.md`**, the end-to-end chain. Known errors, corrected there:
> **II.2**'s `(−1)^ν` is inconsistent with `φ_c = x^c − 1` — the identity is signless (CHAIN B9);
> **II.6**'s per-configuration `V(T)` symmetry is characteristic-zero only — the field-free part is
> the family bijection `|ℱ_j| = |ℱ_{m−j}|` (CHAIN B8). Do not quote this file forward.

Every item is an equation in the parameters. **No instance appears anywhere in this document** — no
field, no prime, no domain size, no census constant. Instantiation is a separate act.

Supersedes the instance-bearing statements of R426–R430 in form, not in content.

---

## Part 0 — Parameters

```
0.1   n = 2^k                      domain μ_n, smooth (2-power)
0.2   κ = ρn                       code dimension; ρ the rate
0.3   s = κ + a                    agreement threshold; a the RUNG
0.4   m = n − s = (1−ρ)n − a       error-support size
0.5   h = n/2                      number of cells (antipodal pairs)
0.6   δ = m/n = 1 − ρ − a/n        proximity radius
0.7   Q = log₂|𝔽| ,  E = −log₂ ε* ,  A = Q − E        the budget
0.8   ℓ = log₂(m/2 + 1)            layer depth  (integral exactly when a = 2, ρ = ½)
```

Standing hypotheses: `T ⊆ μ_n` with `|T| = m` is the error support; `e_j(T)` its `j`-th elementary
symmetric function; `ℱ_j = { T : e_j(T) = 0 }` the pencil; `𝔮` the prime above 2 in `ℤ[ζ_n]`.

---

## Part I — The domain

```
I.1   n = 2^k   ⟺   2 totally ramified in ℤ[ζ_n]
I.2   e(𝔮|2) = h ,   ℤ[ζ_n]/𝔮 = 𝔽₂ ,   v_𝔮(2) = h
I.3   v_𝔮(1 − ζ_{2^b}) = n/2^b
I.4   v_𝔮(x^c − 1) = 2^{v₂(c)} = c & −c                      [lowbit law]
I.5   fold  π : x ↦ x²  ≡  Frobenius (mod 𝔮)
I.6   on addresses  π : c ↦ 2c   (left shift; merges c and c+h)
```

`I.2` is the whole reason the framing works: modulo `𝔮` the domain is a single point, so every
monomial in domain points is `1`.

---

## Part II — The pencil calculus

```
II.1  E_T(z) = ∏_{c∈T}(1 + x^c z) = (1+z)^m ∏_{c∈T}(1 + θφ_c) ,
        θ = z/(1+z) ,  φ_c = x^c − 1

II.2  e_j(T) = Σ_{ν ≤ j} (−1)^ν C(m−ν, j−ν) · h_ν ,     h_ν = e_ν({φ_c})

II.3  C(m−ν, j−ν) odd  ⟺  bits(j−ν) ∩ bits(m−j) = ∅          [Kummer; mask m−j fixed in ν]
        ⟹ the live index set is a SUBCUBE:  d = j−ν ranges over submasks of ¬(m−j)

II.4  e_j(T) ≡ C(m,j)  (mod 𝔮)      for every T
        ⟹  C(m,j) odd  ⟹  ℱ_j = ∅                            [= Lam–Leung at a prime power]

II.5  ρ = ½, a = 2  ⟹  m = 2^{k−1} − 2 = bits {1,…,k−2}
        ⟹ every even j ≤ m is a submask  ⟹ HALF THE PENCILS ARE EMPTY

II.6  e_{m−j}(T) = e_m(T)·conj(e_j(T))   ⟹  ℱ_j = ℱ_{m−j}
        ⟹ V(T) := {j : e_j(T)=0} is symmetric under j ↦ m−j, contains no even j,
          and preserves j mod 4   (since m ≡ 2 mod 4)

II.7  e_j(T) = 0  ⟺  N_σ(T,j) = N_{σ+h}(T,j) ∀σ  ⟺  Φ_n(x) | Σ_σ N_σ x^σ
        where N_σ = #{ A ⊆ T : |A| = j, Σ_{c∈A} c ≡ σ }
```

---

## Part III — The fold ladder, and its ceiling

```
III.1  T de-coheres at j  ⟹  e_j(π^t T) ≡ 0 (mod 2) in ℤ[ζ_{n/2^t}] , ∀t     [level-uniformity]
III.2  e_j^{(b)} ≡ ( e_j^{(b+1)} )²  (mod 2)      ⟹ rung b+1 IMPLIES rung b
         ⟹ the rungs are a CHAIN; total content = the top rung alone, not Σ_b 2^{b−1}
III.3  bit_i( G_b(r) ) ≡ e_{2^i}( 1_T | c ≡ r mod 2^b )   (mod 2)             [carry lookahead]
         layer 0 is linear: δ^{(0),b}(r) = ⊕_{c ≡ r} 1_T(c)   — one LSB-first Walsh butterfly
III.4  v_𝔮(h_ν) ≥ Λ_T(ν) := greedy sum of the ν smallest 2^{v₂(c)},  c ∈ T
III.5  rung b demands v ≥ 2^{b−1} ≤ v_𝔮(2) = h ;  the exact condition demands order ℓ·h
         ⟹ THE RUNGS ARE SHADOWS one fold deep
```

---

## Part IV — The layer structure at the crystal pencil

```
IV.1  crystal pencil  j* = m/2   (the unique fixed point of j ↦ m−j)
        ρ = ½, a = 2  ⟹  m − j* = j* = 2^ℓ − 1 ,   ℓ = k − 2
IV.2  v₂( C(m−ν, j*−ν) ) = ℓ − v₂(j* − ν)
        ⟹ ℓ+1 dyadic LAYERS, with 2^{r−1} terms in layer r ≥ 1
IV.3  layer r's minimal index = 2^{ℓ−r} − 1 = the crystal pencil r FOLDS DOWN
        ⟹ the layer stack IS the fold tower
IV.4  f(r) := r·v_𝔮(2) + Λ_T( 2^{ℓ−r} − 1 )
        f strictly minimised at r*, with layer r*'s leading coefficient a unit  ⟹  e_{j*}(T) ≠ 0
IV.5  leading coefficient of layer r at index ν  ≡  C(M₁, ν) (mod 𝔮) ,  M₁ = #{c ∈ T : c odd}
        odd ⟺ bits(ν) ⊆ bits(M₁)                                        [Lucas]
```

---

## Part V — Stratification of the de-cohering set

```
V.1   T = P ⊎ U       P = fully-paired cells,  U = unpaired points
        |U| = 2t ,  |P| = m/2 − t ,   t ∈ [0, m/2]        (|U| ≡ m ≡ 0 mod 2)

V.2   E_T(z) = G(z²) · D(z) ,
        G(y) = ∏_{c∈P}(1 − x^{2c} y) ,   D(z) = ∏_{u∈U}(1 + x^u z)

V.3   j odd  ⟹  e_j(T) = Σ_{i=0}^{t−1} (−1)^i d_{2i+1}(U) · g_{(j−2i−1)/2}(P)      [t terms]
        — the paired part carries only even z-degrees, so U is the ENTIRE support of the condition

V.4   t = 0  ⟹  e_j(T) = 0 for every odd j          [the trivial stratum]
        Ξ₀ = C(h, m/2)                                [the crystal — EXACTLY realised]

V.5   t = 1  ⟹  e_j(T) = ± g_{(j−1)/2}(P)·(x^{u₁}+x^{u₂}) ,  and x^{u₁}+x^{u₂} ≠ 0
        (vanishing would force u₂ = u₁ + h, i.e. the cell is full — excluded)
        ⟹   e_j(T) = 0  ⟺  e_{(j−1)/2}(P) = 0           [DESCENT]

V.6   the descent map on parameters:
        n ↦ n/2 ,   ρ ↦ ρ ,   j ↦ (j−1)/2 ,   a ↦ a/2 + 1
      ⟹ the rung obeys  a' − 2 = (a − 2)/2 :
        RATE-INDEPENDENT, with UNIQUE FIXED POINT  a = 2 , attracting.

V.7   consequently  δ* = 1 − ρ − 2/n  is the radius at which the problem is SELF-SIMILAR
        under one fold — the answer point is derived, not posited.

V.8   log₂(Ξ₁/Ξ₀)  =  −(n/4)·H(ρ) + 2log₂(ρn) − ½ + o(1)

V.9   t ≥ 2 : the condition is one linear relation on a window of t consecutive G-coefficients,
        with hyperplane normal ( d₁, −d₃, d₅, … ) determined by U.
        ⟹ R408's codimension-a subspace V_S is NAMED: its normal is the odd elementary
          symmetric vector of the unpaired part.
```

---

## Part VI — Accounting

```
VI.1  X := log₂ Ξ₀ = log₂ C(h, m/2) = (n/2)·H(δ) − ½log₂(π n δ(1−δ)) + o(1)
VI.2  Θ  := Σ_{t ≥ 1} Ξ_t / Ξ₀                          the EXCESS RATIO
VI.3  soundness  ⟺  X + log₂(1 + Θ) ≤ A                the budget, as a RATIO not a difference
VI.4  allowance  1 + Θ ≤ 2^{A − X}
VI.5  per-stratum weight (measured law):  W(2t)/W(0) ≈ 2^{−2t}
VI.6  ternary generating identity:  Σ_{u ∈ {−1,0,1}^h} q^{‖u‖₀} = (1 + 2q)^h
VI.7  syndrome constraint: admissible u lie in 𝔭 ⊂ ℤ^h, of index p
        ⟹  heuristic   Θ ≈ (1 + 2q)^h / p  ≈  2^h / p        at q = ½
VI.8  ⟹  log₂ p  ≳  h − log₂( 2^{A−X} − 1 )
VI.9  rigorous form: Θ ≤ ρ_σ(𝔭 ∖ 0) with q^{‖·‖²} = ρ_σ, by Banaszczyk on cosets
```

---

## Part VII — Status of each item

| items | status |
|---|---|
| I.1–I.6 | classical / proved |
| II.1–II.3 | proved (identity + Kummer) |
| II.4–II.5 | proved (= Lam–Leung at a prime power) |
| II.6–II.7 | proved |
| III.1, III.3, III.4 | proved |
| III.2, III.5 | proved — and they **retire** the rung-counting route |
| IV.1–IV.5 | proved |
| V.1–V.5 | proved |
| V.6–V.7 | proved — `a = 2` derived as the fold's fixed point |
| V.8 | proved (asymptotic, from V.4/V.5 and Stirling) |
| V.9 | proved as stated; the size of the locus is **open** |
| VI.1–VI.4 | definitional / proved |
| VI.5 | **measured**, not proved |
| VI.6–VI.7 | identity + heuristic density |
| VI.8 | follows from VI.7, hence heuristic |
| VI.9 | `[RSD]`-conditional (reverse Minkowski) |

## Part VIII — What the chain leaves open, parametrically

```
K1.  Σ_{t ≥ 2} Ξ_t / Ξ₀   —  the excess beyond the descent stratum.
       V.9 gives its exact form; its measure is not bounded here.
K2.  VI.5 as a theorem rather than a measurement.
K3.  VI.9's [RSD] input, or a direct bound on ρ_σ(𝔭∖0).
```

Everything else in Parts I–V is unconditional and instance-free.

## Part IX — The division of labour, stated once

By the blindness lemma (`𝔮` contains no `p`, and every ε is `≥ 1/|𝔽|`), a `𝔮`-adic argument can
produce the **numerator** of `ε ≤ L/|𝔽|` and never the denominator. Accordingly:

> **Digital names and empties strata (II.4, V.4, V.5); archimedean sums them (VI).**

The chain above is the digital half in full, plus the interface (VI.1–VI.4) at which the archimedean
half attaches.
