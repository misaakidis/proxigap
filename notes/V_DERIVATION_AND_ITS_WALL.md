# Deriving `(V)` as far as it goes: it is Mellin equidistribution over a thin character subgroup — and the wall is at `n = √p` exactly

*2026-07-27. `properties_of_V.md` already characterises `(V)` (twist interference not one sheaf; the
`√q` wall; the torus selection rule; `p^{5/2}` measured). This note does the derivation forward from
the twist decomposition, names the technology the object actually belongs to, quantifies where the
derivation dies, and gives the physics — which is optical, and which reinterprets a retraction from
the other lane as evidence **for** `(V)` rather than against it.*

---

## 1. The derivation, forward

`ker ρ = μ_n` with `ρ = χ^n` of order `d = (p−1)/n`, so `1_{μ_n} = (1/d)Σ_{j∈Z/d} ρ^j` and

```text
        P(xi)  =  Sum_{x in mu_n} psi(xi_1 x + xi_2 x^2)  =  (1/d) Sum_{j in Z/d} T_j(xi) ,
        T_j(xi) = Sum_{a in F_p^x} rho^j(a) psi(xi_1 a + xi_2 a^2) .
```

**Step 1 — each channel is square-root sized, and that is all Weil gives.** `|T_j(ξ)| ≤ 2√p` for
`j ≠ 0` (mixed character sum, `deg f = 2`, one root; measured tight at `31.902` vs `32.062`,
`p = 257`). Then the triangle inequality gives

```text
        |P|  <=  (1/d) * d * 2 sqrt p  =  2 sqrt p  ~  2n            (since p ~ n^2),
```

which is the **trivial bound**. Weil, applied channel by channel, recovers exactly nothing.

> ### `[THE CONTENT]` All of `(V)` is cancellation in the **twist** variable `j`, not in `a` and not
> in `ξ`. `d` channels of size `√p` averaged: if their phases are independent,
> `|P| ≈ √p/√d = √n` — which is precisely the Gaussian law. `(V)` is the Central Limit Theorem for
> the twist channels.

**Step 2 — the correct square-root benchmark.** The joint correlations
`F(J;K) = p^{−2}Σ_ξ ∏_J T conj(∏_K T)` equal `Σ_{(a,b)∈V} χ_{J,K}` over the matching variety
`V ⊂ (F_p^×)^{2k}`, `dim V = 2k−2`. `V` carries the **free** action `c·(a,b) = (ca,cb)`, which fixes
`χ_{J,K}` exactly on the selection rule `‖J‖ ≡ ‖K‖`. So cancellation can only live on `V/F_p^×`, of
dimension `2k−3`, and the honest square-root target is

```text
        |F|  ~  (p-1) * p^{(2k-3)/2}  =  p^{k-1+1/2} .
```

This upgrades `properties_of_V.md` property 8. Measured `p^{5/2}` at `k=3` is not "one genuine
square root of cancellation" sitting between a naive `p²` and Weil's `p³` — **`p²` was the wrong
benchmark**, and `p^{5/2}` is *full* square-root cancellation, correctly accounted. Verified to
`k = 8` with the constant `Λ₃ = 1.03`.

**Step 3 — what the object is.** `T_j(ξ)` is the **Mellin transform**, at the character `ρ^j`, of
the Artin–Schreier sheaf `L_{ψ(ξ₁X + ξ₂X²)}` on `G_m`:

```text
        T_j(xi)  =  M( L_{psi(xi_1 X + xi_2 X^2)} , rho^j ) .
```

That is exactly the object of **Katz, *Convolution and Equidistribution: Sato–Tate theorems for
finite-field Mellin transforms*** (Ann. Math. Studies 180, 2012), which proves equidistribution of
such transforms **as `χ` runs over all `p−1` characters**.

> ### `[THE REDUCTION]` `(V)` is Katz's Mellin equidistribution **restricted to the subgroup
> `H^⊥ = {χ : χ|_{μ_n} = 1}`**, of order `d` and **index `n ≈ √p`** in the character group.
> Full family: theorem. Our family: a subgroup of density `1/n`. That is the whole gap.

## 2. `[THE WALL]` Where the derivation dies, quantitatively

Deligne/Katz equidistribution comes with an error term scaling as `(conductor)/√p`. Here the object
is the direct sum of `d` channels, so the conductor grows like `d`, and

```text
        error / main   ~   d / sqrt p   =   ((p-1)/n) / sqrt p   ~   sqrt p / n .
```

At `n ≈ √p` — **our regime, and only our regime** — this ratio is `≈ 1`. The equidistribution
statement becomes vacuous exactly at the parameters we need, and nowhere else.

> ### `[FINDING]` This is the same wall the other lane found from the opposite side.
> Their entry: *"completion/Weil costs `p^{1/2} = n`, so Weil is exactly trivial"*. Monodromy and
> Weil fail at the identical point, for the identical reason: at `n = √p` the number of channels
> equals the square-root cancellation each channel supplies. **`n = √p` is not a coincidence of our
> parameter choice — it is the unique place where both halves of the standard toolkit expire
> simultaneously.**

And per `NEG.V.TERMWISE`, measuring the channels harder cannot substitute: we now know the *size* of
every joint moment to `k = 8`, and the triangle inequality still fails at every `k`, because the
**count** of components (`d^{2k−1}`) beats the main term (`k!n^k`) until `k ≳ 6n`, while the main
term is only the truth for `k ≲ en`. Size-control of exponentially many correlations does not become
control of their sum; that conversion **is** the equidistribution theorem.

## 3. The physics: `P` is a Fresnel diffraction integral and `(V)` says there is one caustic

The other lane identified `Conj:SA` as **paucity of `3→3` resonances / the `L⁶` Strichartz estimate
on a ring**. That is the *statement*. `(V)` is the *mechanism*, and its physics is optical:

```text
        P(xi_1, xi_2) = Sum_{x in aperture} exp( i (xi_1 x + xi_2 x^2) )
```

is a **discrete Fresnel integral**: an aperture illuminated with tilt `ξ₁` and a **quadratic phase
`ξ₂` — a lens**. This is an identification, not a metaphor: `ξ₂` *is* defocus.

| optics | here |
|---|---|
| aperture / grating | `μ_n` |
| tilt, defocus | `ξ₁`, `ξ₂` |
| independent channel phases → **speckle**, `\|P\| ~ √n` | the Gaussian law = `(V)` |
| locked phases → **caustic**, `\|P\| ~ n` | `\|P(0,0)\| = n` exactly, the trivial focus |
| **Talbot self-imaging** at rational defocus | a *secondary* caustic = an accidental family |

For a **periodic** aperture, secondary refocusing is the **Talbot effect**, and its fractal carpet
is governed by quadratic Gauss sums (Berry–Klein 1996). For the **interval** `{1,…,n}` the quadratic
Weyl sum has exactly these revivals — they are the classical **major arcs**, rational `ξ₂` of small
denominator.

> ### `[THE PHYSICAL CONTENT OF (V)]` **`μ_n` has no major arcs — no Talbot revivals beyond the
> zeroth order.** The interval self-images because it is an arithmetic progression; `μ_n` is
> multiplicatively closed and therefore additively generic, so it does not. `(V)` is the
> sum–product principle stated optically: *the only caustic is the trivial one.*

### `[REINTERPRETATION]` The other lane's retraction is evidence **for** this

They tested a "revival / Gauss-period" prediction and retracted it: **90% of large values lie *off*
the `u = 0` line**. Read through the optical picture that is not a failure of the frame — it is the
frame's own prediction confirmed. Large values that are *not* concentrated on a revival locus are
**speckle tail**, not caustics. Their `|S|`-band measurement says the same thing again: the excess
is mass moved into the `[3,5)√n` large-deviation shoulder, sitting at the Gaussian maximum
`√(2n ln p) ≈ 4.4√n` — that is the Rayleigh tail of a speckle field, not a focus.

### `[THE CAUTIONARY PRECEDENT]` — and it is a real one

The whole object is **arithmetic quantum chaos**: `R₂ = 2n²−n` is Kurlberg–Rudnick 2001, and the
Gaussian-moments claim is **Berry's random-wave hypothesis** for this system. The precedent is not
uniformly encouraging. For the quantized cat map, Kurlberg and Rudnick showed that matrix elements
do **not** always have the naive random-wave fluctuations — extra arithmetic (Hecke) symmetry
produces non-Gaussian limits. Our blocks / condensate are exactly such an extra symmetry.

> So the honest form of the question is not "is the system chaotic" but **"are `μ_n`'s symmetries
> exhausted by the ones we have already found?"** — which is precisely the milestone lane's
> "the blocks are the only structured family", arrived at from the other end.

## 4. What it would take

**The minimal sufficient input, named.** A **large-sieve / bilinear inequality for Mellin transforms
restricted to a character subgroup of index `≈ √p`**: for coefficients `(a_ξ)`,

```text
        Sum_{j in H^perp}  | Sum_xi a_xi T_j(xi) |^2   <<   ( d + p^{1+eps} ) * Sum_xi |a_xi|^2 .
```

That is the standard shape, it implies the `k`-th moment statements by duality, and it is exactly
what is missing. Equidistribution over the full character group is Katz; over a subgroup of index
`p^{1/2}` nothing is known to me.

**Why no current method reaches it.** Weil/monodromy uses the algebraic structure and costs `√p`;
sum–product uses the additive/multiplicative dichotomy and is trivial at `n = √p`. Each alone
expires at the same point. A proof must use **both at once** — a genuinely bilinear input. That is
the same conclusion the milestone lane reached (`MILE.NO.COUNTING`: counting is `2^{−74n}` clean and
still cannot certify absence of structure).

**Partial targets that would count as real progress, in increasing order of difficulty.**

1. **`(V)` at fixed `d`, `p → ∞`** (i.e. `n = p/d`, very large subgroups). Should follow from Katz
   directly. Not our regime, but it would confirm the framework applies and calibrate the constants.
2. **`(V)` at `k = w+1 = 3` uniformly in `d`.** This is the checkpoint. Now *measured* to `k = 8`
   and `d = 70` with the correct benchmark, still unproved. A proof here is the induction seed —
   `properties_of_V.md` property 1 shows everything below `k = w+1` is elementary.
3. **The subgroup large sieve at index `p^{1/2−ε}` for any `ε > 0`.** Even a small `ε` would be a
   breakthrough and would immediately give `(V)` for `n = p^{1/2+ε'}`.
4. **The index-`√p` case.** This is `(V)` at deployed parameters, and it is the whole problem.

| claim | tag |
|---|---|
| `P = (1/d)Σ_j T_j`, `\|T_j\| ≤ 2√p`, triangle gives exactly the trivial bound | **[THM]** |
| independent channels give `\|P\| ≈ √n`; `(V)` is the CLT for twist channels | **[DERIV]** |
| `p^{k−1/2}` is *full* square-root cancellation on `V/F_p^×`, not a partial result | **[THM]** — corrects `properties_of_V` §8 |
| `T_j(ξ)` is the Mellin transform of `L_{ψ(ξ₁X+ξ₂X²)}` at `ρ^j` | **[THM]** — identification |
| `(V)` = Katz Mellin equidistribution over a character subgroup of index `n ≈ √p` | **[REFORMULATION]** |
| error/main `~ √p/n`, so equidistribution is vacuous exactly at `n = √p` | **[DERIV]** |
| monodromy and Weil expire at the *same* point for the *same* reason | **[FINDING]** |
| `P` is a discrete Fresnel integral; `(V)` = "no Talbot revivals for `μ_n`" | **[IDENTIFICATION]** |
| the other lane's revival retraction is evidence **for** the speckle picture | **[REINTERPRETATION]** |
| Kurlberg–Rudnick cat-map precedent: random-wave **fails** under extra Hecke symmetry | **[CITED]** — cautionary |
| the subgroup large sieve at index `√p` | **[OPEN]** — this is `(V)` |

---

# `(V)` at fixed `d`: it **is** a theorem, and measuring where it stops tells us how far the method reaches

*Follow-up run. Script: `experiments/v_fixed_d_katz.py`.*

## 5. `[THM, modulo the standard Deligne bound]` The fixed-`d` case

Take `μ_n` of **index `d`**, so `n = (p−1)/d`, and let `p → ∞` with `d` fixed. Expanding the
indicator in twists and grouping by the trivial character,

```text
    R_k  =  d^{-2k} Sum_{J,K}  F(J;K)
         =  d^{-2k} |V|                                     [ (J,K) = (0,0) ]
          + d^{-2k} Sum_{(J,K) != (0,0)} F(J;K) .
```

For `(J,K) ≠ (0,0)`, `χ_{J,K}` is a **non-trivial** multiplicative character on `V` (the monomial
`∏a^{J}∏b^{−K}` is non-constant on `V`), so Deligne's generic saving gives
`|F| = O_k(p^{2k−2−1/2})`. With `d^{2k}` terms,

```text
    R_k  =  D_k + n^{2k}/p^2  +  O_k( p^{2k-5/2} ) ,        error / N_k  =  d^{2k} p^{-1/2}  ->  0 .
```

> ### `[FINDING]` At fixed `d`, the **one free square-root saving is already enough**. No large
> monodromy, no joint independence, no equidistribution over a thin family. `(V)` at fixed `d`
> needs nothing that is not already a theorem.

### Verified, `d = 3`, nine primes to `p = 1033`

| `k` | `(D+N)/R` at `p = 1033` | `\|E\|/N_k` decay | guaranteed |
|---|---|---|---|
| 2 | `R₂ = D₂` **exactly at every `p`** | — | — |
| 3 | `1.021` | `p^{−0.995}` | `p^{−1/2}` |
| 4 | `1.0005` | `p^{−1.976}` | `p^{−1/2}` |

Two things to read off. `R₂ = D₂` **exactly**, at every prime: at `k = 2` the matching variety
*is* the permutation locus, so the annealed term never appears — this is Lemma M4 and
Kurlberg–Rudnick's `R₂ = 2n²−n` seen a third time. And at `k ≥ 3` the observed error decays like
`p^{−(k−2)}`, i.e. `p^{k−5/2}` **better** than the Deligne guarantee — the proof has enormous slack
in this regime.

## 6. `[MEASURED]` The regime map — and our parameters are not where I assumed

Sweeping `d` over all divisors of `p−1` at fixed `p` shows three regimes, not two.

`N_k = n^{2k}/p²` and `D_k ≈ k!n^k` cross where `n^{2k}/p² = k!n^k`, i.e.

```text
        n_cross  =  (k! p^2)^{1/k}       ->  for k = 3,  n = (6p^2)^{1/3} = 1.817 p^{2/3} .
```

At `p = 2017` that predicts `n = 290`; the measured crossover is at `n = 288` (`d = 7`,
`N₃/D₃ = 0.98`). ✓

> ### `[CORRECTION to my own framing]` At `n ≈ √p` the **annealed term is negligible**, not
> dominant: `N₃ = n⁶/p² = p` against `D₃ = 6n³ = 6p^{3/2}`. So `(V)` at deployed parameters is not
> "the count equidistributes over cosets" — it is **`R_k = D_k(1+o(1))`, the diagonal being the
> whole truth**. That is exactly `Conj:SA`. The fixed-`d` case and the deployed case are
> qualitatively different statements about the same identity, separated by the crossover at
> `n ≈ p^{2/3}`.

## 7. `[MEASURED]` How far the twist expansion actually reaches

The crude Deligne bound gives convergence only for `d < p^{1/(4k)}` — hopeless. But with the
**measured** per-component law `|F| ≈ p^{k−1/2}` (Section 1, verified to `k = 8`), the expansion
converges when `d^{2k−1}p^{3/2−k} < 1`, i.e.

```text
        d  <  p^{(k - 3/2)/(2k - 1)}       ->   p^{0.300} (k=3),  p^{0.357} (k=4),
                                                p^{0.409} (k=6),  p^{0.447} (k=10),  ->  p^{1/2} .
```

Checked: at `p = 2017, k = 3` this predicts the expansion holds to `d ≈ p^{0.3} ≈ 10`, and the
measured "annealed dominates" band runs to `d ≈ 21` — the right order.

> ### `[THE SHARPEST STATEMENT OF THE WALL]` The exponent `(k−3/2)/(2k−1)` increases in `k` and
> tends to `1/2` **from below**. Our regime is `d ≈ p^{1/2}`. So the twist expansion reaches
> `p^{1/2−c/k}` at moment order `k`, approaching our parameters as `k → ∞` and **never arriving at
> any finite `k`**. The deployed case is the limit point of the method, not a point in its range.

| claim | tag |
|---|---|
| `(V)` at fixed `d` follows from Deligne's generic saving alone | **[THM]** modulo the standard bound |
| verified at `d = 3`, `k = 2,3,4`, nine primes; error decays `p^{−(k−2)}` vs guarantee `p^{−1/2}` | **[MEASURED]** |
| `R₂ = D₂` exactly at every `p` — no annealed term at `k = 2` | **[THM]** + verified |
| `N_k`/`D_k` crossover at `n = (k!p²)^{1/k}`; `k=3` gives `1.817p^{2/3}`, measured `288` vs `290` | **[THM]** + verified |
| at `n ≈ √p` the annealed term is **negligible**; `(V)` there is `R_k = D_k(1+o(1))` = `Conj:SA` | **[CORRECTION]** to §1–4 framing |
| the expansion reaches `d < p^{(k−3/2)/(2k−1)} → p^{1/2}` from below, never arriving | **[DERIV]** + order-checked |

---

# 8. `[CORRECTION]` The large sieve I named was the wrong inequality — and the right one is spectral

I proposed as the missing input a large sieve for the Mellin transforms themselves,
`Σ_{j∈H^⊥}|Σ_ξ a_ξ T_j(ξ)|² ≪ Δ Σ|a_ξ|²`. **That inequality is an identity and it is vacuous:**

```text
   Sum_xi T_j conj(T_j')  =  Sum_{a,b} rho^j(a) rho^{-j'}(b) Sum_xi e_p(xi_1(a-b) + xi_2(a^2-b^2))
                          =  p^2 Sum_{a=b} rho^{j-j'}(a)  =  p^2 (p-1) delta_{j,j'} .
```

**The twist channels are exactly orthogonal in `L²(ξ)`.** Verified at `d = 3…12`: diagonal equals
`p²(p−1)` on the nose, maximum off-diagonal `10^{−11}`. There is nothing to prove at this level, so
no theorem about it can be the missing ingredient.

## The right statement, one tensor power up

`P^k = d^{−k}Σ_J m(J)P_J` with `P_J = ∏_i T_{J_i}`, so with `G(J;K) = Σ_ξ P_J \bar P_K = p²F(J;K)`,

```text
   p^2 R_k  =  d^{-2k} * c* G c ,      c_J = m(J) ,
```

and since `Σ_J m(J)² ≈ k! d^k` and the target is `R_k ≈ k! n^k = k!((p−1)/d)^k`, what `(V)` needs is

```text
   lambda_max( G' )   ~   max_{J != 0} G(J;J)   ~   p^{k+2} ,      G' = G with the trivial twist removed.
```

> ### `(V)` **is almost-orthogonality of the `k`-fold twist products**: the Gram's largest eigenvalue
> must be comparable to its own diagonal, once the trivial twist `J = 0` (which carries the annealed
> term, `G(0;0) ≈ p^{2k}`) is split off. That is a concrete spectral bound on an explicit Hermitian
> matrix — not "large monodromy", and not a sieve for the `T_j`.

### `[MEASURED]` And it holds, with constant one

`λ_max(G')/max_{J≠0}G(J;J)`, over `d = 3,4,5,6,8,10,12` and primes to `p = 877`:

| `k` | ratio at the largest `p` | scaling in `p` | scaling in `d` |
|---|---|---|---|
| 2 | `1.0000 – 1.0008` | `p^{−0.005}` … `p^{+0.000}` | none |
| 3 | `1.0001 – 1.0233` | `p^{−0.081}` … `p^{−0.005}` | none |

And the third piece — the **trivial-twist cross row** `Σ_{J≠0} m(J)G(0;J)`, which the selection rule
already restricts to `‖J‖ ≡ 0` — contributes **`10^{−3}` to `10^{−6}` of `D_k`**, i.e. between
`10³` and `10⁶` times *better* than its Cauchy–Schwarz bound.

> ### `[FINDING]` All three pieces of the twist expansion are measured to be exactly what `(V)`
> requires, with absolute constants, at every `(d,p)` tested.

### `[THE WALL, in spectral form]` — and why the measurement cannot be extrapolated

Off-diagonal entries of `G'` have size `≈ p^{k+3/2}` against a diagonal `≈ p^{k+2}` — ratio
`p^{−1/2}` — and each row has `≈ M/d` of them, `M = C(d+k−1,k)`. Gershgorin therefore gives
`λ_max ≤ diag·(1 + (M/d)p^{−1/2})`, which is `≈ diag` **only when `M/d ≪ √p`**. At `d = 12, k = 3`
that is `≈ 30 ≪ 29` — borderline, and the measurement sits right there. At the deployed `d ≈ √p`,
`M/d ≈ p/6 ≫ √p`, and **Gershgorin provably fails**.

> So the measured `λ_max ≈ diag` is, at small `d`, explained by *size control alone*. At `d ≈ √p` it
> would require genuine **cancellation among the off-diagonals**, which is a strictly stronger
> statement and is exactly what nothing proves. This is `NEG.V.TERMWISE` in spectral language: we
> have measured the sizes to `k = 8`, and sizes alone are provably insufficient.

| claim | tag |
|---|---|
| the `T_j` are exactly orthogonal; a large sieve for them is an identity | **[THM]** verified `10^{−11}` |
| my Round 7 "minimal sufficient input" named the wrong object | **[CORRECTION]** |
| `(V)` ⟸ `λ_max(G') ≈ max_{J≠0}G(J;J)`, an explicit spectral bound | **[DERIV]** |
| that ratio is `1.00–1.02`, flat in `p` and in `d ≤ 12` | **[MEASURED]** |
| the trivial-twist cross row contributes `10^{−3}`–`10^{−6}` of `D_k` | **[MEASURED]** |
| Gershgorin explains it for `M/d ≪ √p` and **provably fails** at `d ≈ √p` | **[THM]** |
| the ratio stays `O(1)` up to `d ≈ √p` | **[NOT ESTABLISHED]** — needs off-diagonal *cancellation* |

---

# 9. Attempting the off-diagonal cancellation at `d ≈ √p` — three routes, one correction, no proof

## 9.1 The two spectral routes fail, with explicit numbers

`λ_max(G') ≲ diag = p^{k+2}` is what is needed. Off-diagonals are `≈ p^{k+3/2}`, `≈ M/d` per row,
`M = C(d+k−1,k)`.

* **Gershgorin.** `λ_max ≤ diag·(1 + (M/d)p^{−1/2})`. At `d ≈ √p`, `k=3`: `M/d ≈ p/6` against the
  required `√p`. **Short by a factor `√p/6`.**
* **Frobenius.** `λ_max ≤ ‖G'‖_F ≈ (M/√d)p^{k+3/2}`, needing `M/√d ≲ √p`; at `d ≈ √p` that is
  `p^{5/4}/6` against `p^{1/2}`. **Worse than Gershgorin.**

Both fail for the same reason: they are *size* arguments, and the required statement is about
*cancellation*.

## 9.2 `[FINDING]` Any restriction argument fails at the **first** step, not the `k`-th

The natural induction is to restrict the `2k` variables to `μ_n` one at a time. Restricting a
single one:

```text
   #{(a,b) in V : a_1 in mu_n}  =  (1/d)[ |V| + Sum_{j != 0} Sum_V rho^j(a_1) ] ,
```

each inner sum a one-variable multiplicative character sum on `V`, so `O(p^{2k−5/2})` by Weil.
Against the main term `|V|/d = p^{2k−2}/d`, the relative error is

```text
        d / sqrt p        =  1   exactly at  d ~ sqrt p .
```

> ### The `k`-fold structure is **not** the difficulty. Restricting **one** of the `2k` variables to
> `μ_n` is already vacuous at `d ≈ √p`. So no reordering, no induction on the number of restricted
> variables, and no clever choice of which variable to take first can help.

And that first step is a classical object: for the simplest variety it is
`#{x ∈ μ_n : 1 − x ∈ μ_n}`, the other lane's `k₁`, where their Theorem K's Jacobi-sum bound gives
`O(n)` — **exactly the trivial bound**, while the truth is `O(1)` on average (measured `0,2,6,12`).

> ### `[CONSEQUENCE]` The off-diagonal cancellation at `d ≈ √p` is **not a new problem**. It
> degenerates, at the first step of any restriction argument, into the critical-size subgroup
> equation, whose best known treatment is Corvaja–Zannier / Voloch — which is precisely what
> produces the `n^{11/3}` record. Improving one is improving the other.

## 9.3 `[CORRECTION]` The triangle bound is not `n⁴`, and far less cancellation is needed than I said

In Round 1 I wrote that the triangle-inequality bound on the non-paired twist sum is `n⁴`, so
`Conj:SA` needs a saving of a full factor `n`. **That used `max|F| ≈ p^{k−1/2}` for every term.**
Measuring the actual sum of moduli:

| `n` | `p` | `d` | `\|off\|` | **true triangle bound** | `/n³` | max-based estimate `/n³` |
|---|---|---|---|---|---|---|
| 4 | 17 | 4 | 70.1 | 211 | **3.30** | 12.7 |
| 8 | 73 | 9 | 458 | 4343 | **8.48** | 56.2 |
| 16 | 257 | 16 | 2001 | 57724 | **14.09** | 98.7 |

The local exponent of the true triangle bound falls from `4.36` to `3.73` across these three
points, i.e. it is `≈ n^{3.7}` and **decelerating** — not `n⁴`. So:

> ### The cancellation actually required is `≈ n^{0.7}` and shrinking, **not `n`**, against `n^{2.5}`
> available from square-root cancellation over the `≈ d⁵` terms. The slack is `n^{1.8}`, not `n^{1.5}`.

Two things worth noting. The measured triangle exponent `≈ 3.7` brackets the banked record
`n^{18/5} = n^{3.6}` — the twist route reproduces the state of the art and does not obviously beat
it, which is consistent with everything else here. And three points is three points: the exponent is
decelerating but its limit is not determined, and it could be `n³ log n` (the other lane's pointwise
ceiling) or a genuine `n^{3+c}`.

| claim | tag |
|---|---|
| Gershgorin short by `√p/6`; Frobenius worse | **[THM]** |
| restricting **one** variable is already vacuous at `d ≈ √p` (relative error `d/√p`) | **[THM]** |
| so the difficulty is not the `k`-fold structure and no reordering helps | **[DERIV]** |
| the first step **is** the critical-size subgroup equation behind the `n^{11/3}` record | **[DERIV]** |
| triangle bound `≈ n^{3.7}` decelerating, **not `n⁴`** — needed saving `≈ n^{0.7}` not `n` | **[CORRECTION]** to Round 1 |
| the off-diagonal cancellation at `d ≈ √p` | **[OPEN]** — not proved, and not reduced to anything easier |
