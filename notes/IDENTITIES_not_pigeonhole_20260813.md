# IDENTITIES, NOT PIGEONHOLE — the kernel is a coefficient, not a collision
**2026-08-13.** Replaces the “pigeonhole threshold” of `UNIFICATION` §3 with equations.
Pigeonhole was the wrong object: it does not force the *zero* fibre, and the annealed term
`C(n,j)/p^h` is already a coefficient in an identity. The fundamental structure is a
monoid map from squarefree configurations into a jet group; every count the prize needs
is a coefficient of the corresponding generating function. Crystal terms of that function
are closed form. Residual terms are the open analysis. No pigeonhole remains.

Status: **[ID]** an identity (proved or elementary); **[EVAL]** a closed-form evaluation of
some of its terms; **[OPEN]** the remaining terms; **[INV]** invented here.

---

## 0. What pigeonhole actually said, and why it is not the kernel

Pigeonhole, applied to `Φ : X → Y` with `|X| = C(n,j)`, `|Y| = p^h`, says

```text
    max_v f(v)  ≥  C(n,j) / p^h.
```

It does **not** say `f(0) ≥ C(n,j)/p^h`. The zero fibre is distinguished: scaling
`A ↦ λA` acts on the target by `(v_k) ↦ (λ^k v_k)` and *fixes the origin*. Other fibres
are mixed by `𝔾_m`; the kernel is not. A collision somewhere in `Y` is not an accidental
at `0`.

The corpus used “pigeonhole-sharp” to mean something stronger: `f(0) = N_cryst + C(n,j)/p^h`
up to `poly(n)`. That is equidistribution of a distinguished fibre, which pigeonhole never
gave. The number `C(n,j)/p^h` is real — it is the **trivial-character coefficient** of
Identity 1 below — and `r_E` is the locus where that coefficient equals 1. Calling it
pigeonhole was pedagogy. The equation was already there.

The product-pin theorem (`ORCH_the_product_pin`) is the model of what a replacement looks
like: one multiplicative equation `∏ B = c` on `μ_n`, and the fibre size is **exactly**
`C(n,b)/n` for every `c ∈ μ_n` (and 0 otherwise), because in the character sum only the
trivial character survives (`b` odd, `n` a 2-power). No expected value, no threshold, no
`p`. That is an identity. This note writes the same kind of identity for `Φ_h`, evaluates
everything that is algebraic, and names the residual coefficient.

---

## 1. The fundamental structure  **[ID]**

Three equivalent presentations of the same map. They are identities, not framings.

### 1.1 Linear: Boolean points of a Vandermonde

Let `H` be the `h × n` Vandermonde matrix on `μ_n = {ω^0, …, ω^{n−1}}`,

```text
    H_{k,i}  =  ω^{i k},     k = 1, …, h.
```

Then `Φ_h(A) = H · 1_A`, and `N(n,j,h)` is the number of weight-`j` vectors of `{0,1}^n`
in `ker H ⊂ 𝔽_p^n`. The ambient kernel `ker H` is the dual of a narrow-sense RS / BCH
code of designed distance `h+1` (an MDS code `𝒟_h` of dimension `n−h`). The MDS *q*-ary
weight enumerator of `𝒟_h` is a closed formula; it counts `𝔽_p`-words, **not** Boolean
words. The prize is the Boolean slice of that enumerator. There is no MDS identity for
the slice. There is a generating function (Identity 1).

### 1.2 Multiplicative: a monoid map into the jet group

Let `J_h(R) := 1 + t R[t]/(t^{h+1})` with multiplication. For `p > h` the truncated
logarithm is a group isomorphism `log : J_h(𝔽_p) ≅ (𝔽_p^h, +)`, ghost components
`p_k / k`. The map

```text
    ψ(A)  :=  ∏_{a∈A} (1 − a t)  ∈  J_h(𝔽_p)
```

is a **monoid homomorphism** `(2^{μ_n}, disjoint union) → J_h`. Newton says
`log ψ(A) = 0  ⇔  Φ_h(A) = 0  ⇔  e_1(A) = ⋯ = e_h(A) = 0`. This is
`UNIFICATION` §1, restated as the structure it is: we are counting squarefree
elements of the free commutative monoid on `μ_n` that land at `1 ∈ J_h`.

If occupancies were free in `ℕ` (multisets), `ψ` would be linear on generators and
`ker log ψ` would be a lattice. The Boolean condition `occupancy ∈ {0,1}` is the only
nonlinearity. Crystal is the submonoid of Kummer-pullbacks, on which `ψ(A) = 1 − c t^M`
vanishes in `J_h` for `h < M` by the cyclotomic identity
`∏_{z∈μ_M}(1 − a z t) = 1 − a^M t^M`.

### 1.3 Nested: one regular function at a time

Newton–Girard, on the locus `e_1 = ⋯ = e_{h−1} = 0`:

```text
    h · e_h  =  (−1)^{h−1} p_h.
```

So, with `h!` invertible,

```text
    𝒯_h  =  𝒯_{h−1}  ∩  V(e_h)     ⊂  C_{n,j}.
```

The kernel at gap `h` is the zero locus of a *single* regular function `e_h` on the
kernel at gap `h−1`. No simultaneous system, no pigeonhole on `𝔸^h`. A tower of
principal divisors. The integers that record those divisors are Identity 4.

---

## 2. Identity 1 — orthogonality: `N` is a coefficient  **[ID]**

Let `Y = 𝔽_p^h`. In the group ring `ℤ[Y][w]`, write `u^v` for the basis element of
`v ∈ Y`, and set

```text
    Ξ_n(w)  :=  ∏_{a ∈ μ_n}  ( 1 + w · u^{γ(a)} )  ∈  ℤ[Y][w],
```

where `γ(a) = (a, a², …, a^h) ∈ Y`. Then, writing `[u^0 w^j]` for the indicated
coefficient,

> **Identity 1.**
> ```text
>     N(n, j, h)  =  [u^0 w^j]  Ξ_n(w).
> ```
> Equivalently, by orthogonality on `Y`,
> ```text
>     N  =  p^{−h} Σ_{ξ ∈ Y}  S_j(ξ),
>     S_j(ξ)  :=  [w^j] ∏_{a ∈ μ_n} ( 1 + w · e_p(ξ · γ(a)) ).
> ```
> The `ξ = 0` term is `p^{−h} C(n,j)`. That is the annealed term, as a coefficient,
> not as a counting principle.

`r_E` is the locus `S_0 / p^h = 1`, i.e. `C(n,j) = p^h`. It is where the trivial
representation contributes one configuration. Whether `N` equals that contribution
plus crystal is the question of whether the other `S_j(ξ)` sum to `p^h N_cryst`.

---

## 3. Identity 2 — crystal characters, in closed form  **[ID + EVAL]**

A frequency `ξ ∈ Y` is **crystal of level `M = 2^ν`** if `ξ · γ` is constant on
cosets of `μ_M` — equivalently, `ξ_k = 0` whenever `M ∤ k` (the function
`a ↦ a^k` is `μ_M`-invariant iff `M | k`). Write `Y_M ⊂ Y` for this subspace;
`dim Y_M = |{k ≤ h : M | k}| = ⌊h/M⌋`.

On such a `ξ`, `e_p(ξ · γ(a))` depends only on `c = a^M ∈ μ_{n/M}`, and each fibre
has size `M`, so

```text
    ∏_{a ∈ μ_n} (1 + w e(ξ·γ(a)))  =  ∏_{c ∈ μ_{n/M}} (1 + w e(g_ξ(c)))^M,
```

with `g_ξ` the descended phase. Therefore `S_j(ξ) = 0` unless `M | j`, and if
`M | j`

```text
    S_j(ξ)  =  [w^{j/M}]  ∏_{c} (1 + w e(g_ξ(c)))     multiplied by the
               occupancy-generating binomial transform of (1 + z)^M.
```

The occupancy transform is elementary: `(1 + w α)^M = Σ_{k=0}^M C(M,k) (w α)^k`,
and the product over `c` is `Ξ_{n/M}` at the descended frequency, with weight
`j/M` if every fibre is filled 0-or-`M` (pure crystal), or a sum over occupancy
tuples if mixed.

> **Evaluation (pure crystal part).**  **[EVAL]**
> Summing Identity 1 over `ξ ∈ Y_M` with `M > h` (so `⌊h/M⌋ = 0`, hence
> `Y_M = {0}` only — wait: `M > h` implies no positive `k ≤ h` divisible by `M`,
> so `Y_M = {0}`). Crystal of period `M > h` is **invisible to nontrivial
> frequencies of level `M`**. It is carried by the trivial character *together
> with mixed-occupancy frequencies at smaller levels*.
>
> The geometric crystal (Theorem A) and the Fourier-crystal subspace `⋃_M Y_M`
> are **not the same set**. Geometric crystal is configurations. Fourier crystal
> is frequencies for which `a ↦ ξ·γ(a)` is clopen. Mixed-occupancy configurations
> contribute to Fourier-crystal `S_j(ξ)` and are *not* in `ker Φ` unless the mixed
> part itself satisfies the gap. This distinction is why one cannot read
> `N_cryst` off `Y_M` by a single substitution.

What *can* be closed-formed is the `M = 2` slice, which is the Lean energy cell.

> **Lemma (even frequencies, `M = 2`).**  **[ID]**
> If `ξ_k = 0` for all odd `k`, then
> ```text
>     Ξ_n(w)|_{ξ}  =  ∏_{c ∈ μ_{n/2}}  ( 1 + w α_c + w α_c^{−} + w² α_c α_c^{−} )
> ```
> with `α_c = e(ξ·γ(b))`, `α_c^{−} = e(ξ·γ(−b))`, `b² = c`. Since odd components
> of `ξ` vanish, `α_c = α_c^{−}` and the local factor is `(1 + w α_c)²`. Hence
> ```text
>     Ξ_n(w)|_{ξ even}  =  Ξ_{n/2}(w; ξ^↓)^2     in the appropriate even coordinates,
> ```
> where `ξ^↓_{m} = 2 ξ_{2m}` (because `γ_{2m}(b) + γ_{2m}(−b) = 2 c^m`).

This is the generating-function form of “odd moments live on the unpaired set”
(`AG_MACHINERY` Lemma N). It is an identity, not a bound.

---

## 4. Identity 3 — the fold, as a functional equation  **[INV, ID]**

The even-frequency case is a specialisation. The general fold is an identity in
the group ring, with no restriction on `ξ`.

Group `μ_n` into antipodal pairs `{b, −b}`, `c = b² ∈ μ_{n/2}`. In `ℤ[Y][w]`:

```text
    (1 + w u^{γ(b)}) (1 + w u^{γ(−b)})
        =  1  +  w u^{γ(b)}  +  w u^{γ(−b)}  +  w² u^{γ(b)+γ(−b)}.
```

Split `Y = Y_{\mathrm{odd}} × Y_{\mathrm{even}}`. Then

```text
    γ(b) + γ(−b)  =  (0, 2b², 0, 2b^4, …)  ∈  {0} × Y_even,
    γ(b) − γ(−b)  =  (2b, 0, 2b³, …)        ∈  Y_odd × {0}.
```

Write `u = u_{\mathrm{odd}} · u_{\mathrm{even}}`. The local factor is

```text
    1  +  w² u_even^{2 ι(c)}  +  w u_even^{ι(c)} ( u_odd^{η(b)} + u_odd^{−η(b)} ),
```

where `ι(c) = (c, c², …, c^{⌊h/2⌋})` and `η(b)` is the odd-moment vector of `b`.

> **Identity 3 (fold recurrence).**  **[INV]**
> ```text
>     Ξ_n(w)  =  ∏_{c ∈ μ_{n/2}}  F_c(w),
>     F_c(w)  =  1 + w² u_even^{2ι(c)} + w u_even^{ι(c)} (u_odd^{η(b_c)} + u_odd^{−η(b_c)}).
> ```
> Extracting `[u^0 w^j]`:
> - the `w²` term on a fibre is a *paired* occupancy (crystal `M = 2` at that fibre),
>   contributing even moments only, and recurses to `Ξ_{n/2}`;
> - the two `w` terms are *unpaired* occupancy, sourcing odd moments, and live on
>   the residual jet space `J_{1,s}` of `AG_MACHINERY` §6.
>
> Therefore `N(n,j,h)` satisfies an exact convolution
> ```text
>     N(n, j, h)  =  Σ_{k=0}^{⌊j/2⌋}  N(n/2, k, h') · U_n(j − 2k, h)
>                    +  (cross terms with mixed fibres),
> ```
> where `h' = ⌊h/2⌋` (even moments of the paired part) and `U_n(s, h)` is the
> unpaired generating function — `[u^0 w^s]` of `∏_c (w u_even^{ι(c)}(u_odd^{η}+u_odd^{−η}))`
> over a set of `s` fibres. The cross terms are finite in type (each fibre is one
> of four occupancy states: empty, left, right, both).

This *is* the entropy chain rule of `CHAIN` §8, without entropy: a four-state
product over `n/2` fibres, expanded. Occupancy entropy was the logarithm of
`C(2, k_c)` per fibre; Identity 3 is the polynomial whose logs were being taken.

**What this replaces.** The fold-balance *lemma* was an inequality on typical
occupancy. Identity 3 is the equation of which fold-balance is a coefficient
estimate. One can now state FB* as: in the expansion of `∏ F_c`, the terms that
contribute to `[u^0]` with intermediate Hamming weight of the unpaired pattern
cancel or are divisible by high powers of `p`. That is a statement about a
polynomial, not about entropy.

---

## 5. Identity 4 — the Norm tower  **[INV]**

Newton nesting (§1.3) gives a tower of principal divisors on finite étale
`S`-schemes, `S = Spec ℤ[1/n]`. Define, over `ℤ[ζ_n]`,

```text
    e_h(A)  ∈  ℤ[ζ_n]     (the h-th elementary symmetric function of A ⊂ μ_n),
    𝒩_h(A)  :=  |N_{ℚ(ζ_n)/ℚ}(e_h(A))|  ∈  ℕ.
```

On the locus `e_1 = ⋯ = e_{h−1} = 0` one has `p_h = (−1)^{h−1} h e_h`, so
`p | 𝒩_h(A)` iff `e_h(A) ≡ 0 (mod 𝔭)` iff `A ∈ 𝒯_h` at `p`, for primes
`p ∤ n h`. Crystal `A` with period `M > h` have `e_h(A) = 0` in `ℤ[ζ_n]`
identically, so `𝒩_h(A) = 0`; they are deleted from the product below.

> **Identity 4 (the Norm tower).**  **[INV]**
> Let `𝒯_{h−1}^{res}` be the residual (non-crystal) points of `𝒯_{h−1}` over `ℚ̄`,
> a finite Galois-stable set, empty by Theorem A. That set being empty, the
> *universal* object is the product over all weight-`j` non-crystal `A` of the
> partial norms along the nested loci, or more honestly the PFREE discriminant
> specialised to one step:
> ```text
>     I_h  :=  ∏_{A  :  𝒩_1(A)=⋯=𝒩_{h−1}(A)=0  does not hold in ℤ, wait}
> ```
> Correct construction: work with the incidence scheme `𝒯_{h−1} → S`. The
> generic fibre is pure crystal (Theorem A). The regular function `e_h` vanishes
> on the subscheme `𝒯_h^{cryst}` and is *non-vanishing* on any residual generic
> point (there are none). The norm
> ```text
>     I_h  :=  Nm_{𝒯_{h−1}^{res}/S}(e_h)  ∈  Γ(S, 𝒪)  =  ℤ[1/n]
> ```
> of the residual part is a unit times an integer (the residual generic fibre
> being empty, this norm is 1 — tautologically — unless one takes the closure
> of residual special fibres, which is circular).
>
> The honest integer is the **universal step-discriminant**, already in `PFREE`:
> ```text
>     I_h  :=  ∏_{A ⊂ μ_n, |A|=j, A not crystal for gap h}  𝒩_h(A)  ∈  ℕ,
> ```
> restricted to those `A` that *would* satisfy the first `h−1` gap conditions
> after reduction at some `p`. Equivalently, in one product,
> ```text
>     Δ_{n,j,h}  =  ∏_A ∏_{k≤h} 𝒩_k(A)     (A non-crystal),
> ```
> and `A` is residual in `𝒯_h(𝔽_p)` iff `p | 𝒩_k(A)` for all `k ≤ h`.

This is not circular: `𝒩_k(A)` is defined for every `A`, as an integer, with no
reference to `p`. The kernel condition at `p` is the simultaneous vanishing
`p | gcd(𝒩_1(A), …, 𝒩_h(A))`.

> **Identity 4′ (indicator).**  **[ID]**
> ```text
>     N_res(p; n,j,h)  =  Σ_{A non-crystal}  1_{p | gcd(𝒩_1(A),…,𝒩_h(A))}.
> ```
> The right-hand side is a sum of divisibility indicators of explicit integers.
> Pigeonhole is gone. The first-moment of this sum is the product formula
> (Theorems B, C): `Σ_p v_p(Δ) log p = log Δ`. The prize is the *splitting*:
> no single `p` of size `≤ 2^b` divides many of the `gcd`s.

On the nested locus, Identity 4′ collapses to one indicator `1_{p | 𝒩_h(A)}` per
`A` already in `𝒯_{h−1}^{res}(𝔽_p)`. That is the step. If one had `𝒯_{h−1}^{res}`
empty, the step is vacuous (induction). The induction starts at `h = 1`:
`𝒩_1(A) = |N(Σ_{a∈A} a)|`, and `p | 𝒩_1(A)` iff `Σ A = 0` in `𝔽_p`. That is
the 3-set / energy cell.

---

## 6. Identity 5 — the product pin, as the exact-fibre prototype  **[ID, proved]**

When the condition is *one multiplicative equation* `∏_{b∈B} b = c` with
`|B|` odd and `n = 2^b`, the character sum for `Ξ` collapses: `S(ξ) = 0` for
all nontrivial `ξ` in the relevant group (`μ_n`, order `n`, not `𝔽_p^h`).
Fibres are exactly `C(n, |B|)/n`. Proved, verified, `p`-independent
(`ORCH_the_product_pin`).

The moral for `Φ_h`: exact fibres occur when the character product
`∏_a (1 + w e(ξ·γ(a)))` has vanishing `[w^j]` for every nontrivial `ξ`. For
the product pin, `γ` is the exponent map to `ℤ/n`, the group is small, and
parity kills every `ξ ≠ 0`. For power sums, `γ` is the moment curve into
`𝔽_p^h`, the group is large, and residual `ξ` do not die of parity. The
prototype says *what a closed evaluation looks like*, not that `Φ_h` has one.

A hybrid that *does* close: if after `ℓ` folds Identity 3 has reduced the
unpaired generating function `U_n(s,h)` to a product pin (one multiplicative
condition on a small group `μ_{n/2^ℓ}`), fibres are exact. The 3-unpaired
curve `u+v+w = 0` is additive, not multiplicative; its multiplicative twin is
`uvw = 1` (already a torus, Laurent). The gap equations mix the two, which is
the whole problem.

---

## 7. Identity 6 — exchange, as the energy form of Identity 1  **[ID]**

Lemma E of `CHAIN` §2 is the coefficient of `Ξ_n(w) Ξ_n(w')` along the
diagonal `u^v (u')^{−v}` summed over `v` — i.e. the energy `R = Σ_v f(v)²` is

```text
    R  =  [w^j (w')^j]  ∏_{a} (1 + w u^{γ(a)}) (1 + w' u^{−γ(a)}) |_{u=1 in the
          pairing that contracts Y with Y^*}.
```

More simply, Parseval on Identity 1:

```text
    R  =  p^{−h} Σ_ξ  |S_j(ξ)|².
```

The Lean identity `E⁺ = 3n² − 3n + n T_acc` is this formula at `h = 1`,
`j`-free (all weights), with `ξ ∈ 𝔽_p`, `S` the 4-linear form, and the
`ξ = 0` plus antipodal-`ξ` terms evaluating to the floor. Residual `ξ`
produce `T_acc`. **Energy is not a second principle. It is Identity 1,
squared.**

---

## 8. What `r_E` and `δ_B` are, as evaluations of identities

Two real numbers, both coefficients, neither a counting argument.

| locus | identity | evaluation | meaning |
|---|---|---|---|
| **`r_E`** | Identity 1, trivial `ξ` | `p^{−h} C(n,j) = 1` | trivial representation contributes one configuration |
| **`δ_B`** | Identity 4, archimedean | `log Δ < h log p` fails, i.e. `h b ≤ (n/2) log s` | a nonzero integer `𝒩_k(A)` is smaller than `p^h`, so `p` cannot divide it |
| **crystal rungs** | Theorem A / `ψ(A) = 1 − c t^M` | `N_cryst = C(n/M, j/M)` | the monoid map is identically 1 on a Kummer submonoid |

The strip `(δ_B, r_E)` is the region where the trivial coefficient of Identity 1
is `< 1` (so annealed residual is empty in expectation) and the archimedean
size in Identity 4 does not forbid `p | 𝒩(A)` (so height does not kill
residual). It is an interval between two evaluations of two identities, not
between a counting principle and a height bound.

Fourier on the strip fails because residual `|S_j(ξ)|` has an additive floor
(Identity 1’s residual terms are large). Height on the strip fails because
`|𝒩(A)|` is large enough to be divisible by `p` (Identity 4 does not contradict
divisibility). The hybrid is Identity 3: fold until either the unpaired
generating function `U` is a small-group product (Identity 5 style, exact
fibres / Stepanov) or the defect’s `𝒩` is small enough for Identity 4 to bite.

---

## 9. The remaining analysis, with pigeonhole deleted

There is no threshold principle left to prove. There are coefficients to bound.

1. **Evaluate Identity 3’s convolution** at small `(n, h)` against the tabulated
   `N` (`SBpp_minimal_count`). Confirm the paired/unpaired split is exact (it
   must be; a mismatch is an implementation error). This is Lean for Identity 3,
   the generating-function lift of Lemma N.

2. **Compute `S_j(ξ)` for residual `ξ` at `h = 1`, `j = 3`.** Identity 1 becomes
   a character sum over a degree-`n` curve. GV/CZ bound it. The output is an
   identity-plus-bound for `N(n,3,1)`, no pigeonhole, and the base of the
   Newton tower (Identity 4 at `h = 1`).

3. **Write `I_1 = ∏_{|A|=j, A ≠ −A} 𝒩_1(A)`** and factor it at small `n`.
   Identity 4′ at `h = 1` is `N_res = #{A : p | 𝒩_1(A)}`. Compare to annealed
   `C(n,j)/p`. This is PFREE specialised to one step, with the nested structure
   visible.

4. **Do not prove “pigeonhole-sharpness.”** Prove that residual `[u^0 w^j] Ξ`
   equals the trivial coefficient plus a Stepanov/CZ bound on the unpaired
   factors of Identity 3. That sentence is S-B″, with every word an equation.

---

## 10. What was invented

- The observation that pigeonhole never applied to the kernel, and that `r_E`
  is the trivial character of Identity 1.
- Identity 3, the group-ring fold recurrence, which is the equation under the
  entropy chain rule and the fold-balance lemma.
- The distinction between geometric crystal (configurations, Theorem A) and
  Fourier crystal (frequencies, `Y_M`), which had been conflated.
- Identity 4 as a nested Norm, so the Newton tower is a tower of integers, and
  the strip sits between Identity 1’s trivial coefficient and Identity 4’s
  archimedean size.
- Energy as Parseval of Identity 1, so the Lean floor is an evaluation, not a
  second subject.

The fundamental structure is `ψ : (squarefree configurations, ⊔) → J_h`. Every
subsequent identity is a generating function, a character expansion, a fold
factorisation, or a norm of that map. The prize is a coefficient of `Ξ_n`.
