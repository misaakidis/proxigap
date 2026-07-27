# The twist decomposition of `Exc` — three pieces, one of them now bounded unconditionally

*2026-07-27. A mathematician's round on the `(V)` lane. `ker ρ = μ_n` puts the monodromy
lane's `F(J;K)` and the `Conj:SA` lane's `R₃` in the same identity, and the identity splits
`Exc` into three named pieces. One is closed-form and proved `O(n²)`; one is a sum of
**non-negative** terms (a counting problem, no cancellation needed); one needs cancellation.
Scripts: `experiments/sa_twist_decomposition.py`, `sa_twist_diag_closed_form.py`,
`sa_twist_pairing_identity.py`.*

---

## 0. Setup and the one observation that joins the lanes

`n = 2^v`, `p ≡ 1 (mod n)`, `p ∈ (n², 4n²]`, `d := (p−1)/n`, so **`d ≥ n`** (`p > n²` and
`d` integer). Let `χ` generate the character group of `F_p^×` and `ρ := χ^n`, of order `d`.

> `ρ(x) = 1 ⟺ χ(xⁿ) = 1 ⟺ xⁿ = 1`, so **`ker ρ = μ_n`** — the Reed–Solomon domain *is* the
> kernel of the twist character. Hence `(1/d)Σ_{j∈Z/d} ρ^j(x) = 1[x ∈ μ_n]` and

```text
    P(xi) := Sum_{x in mu_n} e_p(xi_1 x + xi_2 x^2)  =  (1/d) Sum_{j in Z/d} T_j(xi).
```

`P` is exactly the other lane's quadratic Weyl sum `S(u,v)`. The two lanes have been
computing the same function.

## 1. `[THM]` The sixth moment in twist coordinates

With `F(J;K)` as in the `(V)` runs and `m(J)` the number of ordered triples with multiset `J`:

```text
    R_3  =  p^-2 Sum_xi |P|^6  =  d^-6 Sum_{J,K} m(J) m(K) F(J;K)                       (1)
```

**Verified to `10^{−16}` relative** at `n = 4, 8, 16` and every admissible `p`, computing
each side independently (`R₃` from the domain `μ_n`, the right side from the twist Gram).

Write `(1)` as `R₃ = diag + off`, `diag` the `J = K` terms, `off` the rest.

### `[REFUTED]` `diag` is **not** `D₃`, so `off` is **not** `Exc`

The natural guess — twist-pairing = the trivial matchings — is false, and the run says so:
at `n = 8, p = 73`, `D₃ = 2528` but `diag = 2986.13`. Twist-pairing and permutation-matching
are different equivalence relations on the same count. **`Exc` is not a single twist sum.**

## 2. `[THM]` The paired mass has a closed form

Summing the *ordered* pairing over `σ ∈ S₃` and collapsing the twist characters
(`Σ_j ρ^j(x) = d·1[x ∈ μ_n]`), the permutation drops out entirely — re-indexing
`b_m = a_{σ(m)} g_m` turns every `σ` into the same conditions — giving, **for every `σ`**,

```text
    Sum_{j in (Z/d)^3} F(j; j o sigma)  =  d^3 * N ,                                      (2)
    N = #{ (a,g) in (F_p^x)^3 x mu_n^3 :  Sum a_i (g_i - 1) = 0 ,
                                          Sum a_i^2 (g_i^2 - 1) = 0 } .
```

Hence `diag* := d^{−6} Σ_J 6 m(J) F(J;J) = 6N/d³`. **Verified to `10^{−15}` at 10 `(n,p)` pairs.**

> ### `[CORRECTION]` `diag* ≠ diag`
> Summing over `σ` counts an ordered pair `(j,l)` once per `σ` with `l = j∘σ` — six times
> per `j` — but the number of ordered pairs sharing a multiset `J` is `m(J)²`, and
> `6m(J) = m(J)²` only when `m(J) = 6`. My first derivation missed this and the two scripts
> disagreed by exactly the predicted amount. For `k = 3`, `m ∈ {1,3,6}`, so
> ```text
>     diag  =  diag*  -  corr ,     corr = d^-6 [ 5 Sum_{m(J)=1} F(J;J) + 9 Sum_{m(J)=3} F(J;J) ]
> ```
> over only `O(d²)` of the `d³` multisets. Verified exactly.

### `[THM]` `N` in closed form

Stratify `N` by `S = {i : g_i = 1}`:

| `\|S\|` | contribution | reason |
|---|---|---|
| `3` | `(p−1)³` | both equations vacuous |
| `2` | `0` | `a_i(g_i−1) = 0` with `g_i ≠ 1` forces `a_i = 0` |
| `1` | `3(n−1)(p−1)²` | eliminating `a_j` forces `g_i g_j = 1`; then two coordinates are free |
| `0` | `(p−1)(p−2) + (p−1)M` | see the lemma below |

The `\|S\| = 3` and `\|S\| = 1` rows are **verified exactly** (not approximately) at all 14
`(n,p)` pairs tested.

> **Lemma (unique degeneracy).** For `g ∈ (μ_n∖{1})³` the quadratic form `Σ a_i²(g_i²−1)`
> vanishes identically on the plane `Σ a_i(g_i−1) = 0` **iff `g = (−1,−1,−1)`.**
>
> *Proof.* Eliminate `a₃ = −(c₁a₁+c₂a₂)/c₃` with `c_i = g_i−1 ≠ 0`. The `a₁a₂` coefficient is
> `2q₃c₁c₂/c₃²`, so `q₃ = g₃²−1 = 0`, i.e. `g₃ = −1`; then the `a₁²` and `a₂²` coefficients
> force `q₁ = q₂ = 0`. ∎
>
> That single `g` contributes `#{a ∈ (F_p^×)³ : Σa_i = 0} = (p−1)(p−2)`; every other `g` gives
> a conic in `P¹`, hence **at most 2** projective points, so `M ≤ 2((n−1)³−1)`.
>
> **Verified directly:** at `n = 4, 8, 16` there is exactly one degenerate `g`, it is
> `(−1,−1,−1)`, its count is exactly `(p−1)(p−2)`, and every other `g` has count `≤ 2(p−1)`
> with the maximum attained.

So `N = (p−1)³ + 3(n−1)(p−1)² + (p−1)(p−2) + (p−1)M`, `0 ≤ M ≤ 2((n−1)³−1)` — and `M` came
out an exact integer, close to its heuristic value `(n−1)³−1`, at every point tested
(`18, 22` vs `26`; `330–462` vs `342`; `3486` vs `3374`).

### `[THM]` Therefore `diag* − D₃ = O(n²)`, unconditionally

Using `p − 1 = nd` **exactly**:

```text
   diag* = 6N/d^3 = 6n^3  +  18 n^2 (n-1)/d  +  6n(nd-1)/d^2  +  6nM/d^2 ,
   D_3   = 6n^3 - 9n^2 + 4n ,
```

and with `d ≥ n` and `M ≤ 2(n−1)³`,

```text
   0  <  diag* - D_3  <=  18n^2 + 6n + 12n^2 + 9n^2  =  39 n^2 + 6n .
```

Measured `diag* − D₃` at `d ≈ n`: `24.6 n²` (`n=4`), `26.4 n²` (`n=8`), `31.1 n²` (`n=16`).
The proved constant `39` is within 25% of the measurement.

## 3. `[THE DECOMPOSITION]`

Putting `R₃ = diag + off` and `diag = diag* − corr` together:

```text
    Exc  =  R_3 - D_3  =  ( diag* - D_3 )  -  corr  +  off
              ^^^^^^^^^^^^^^^^^^^^^^^^^^     ^^^^      ^^^
              PROVED  O(n^2)  (Sec. 2)      >= 0      needs cancellation
```

Verified numerically at every point, e.g. `n = 16, p = 257`:
`7962.875 − 5817.919 + (−2000.956) = 144.000 = Exc`. ✓

### The middle piece needs **no cancellation**

`F(J;J) = p^{−2}Σ_ξ |P_J(ξ)|² ≥ 0`, so `corr` is a sum of non-negative terms — the triangle
inequality is free. Collapsing the twist sums as in `(2)` gives it as a **point count**:

```text
   d^-6 * 5 * Sum_{j} F((j,j,j);(j,j,j))  =  5 d^-5 * #{ (a,b) in V : (a_1a_2a_3)/(b_1b_2b_3) in mu_n }
   d^-6 * 9 * Sum_{j!=l} F((j,j,l);(j,j,l)) = 9 d^-4 * #{ (a,b) in V : a_1a_2/(b_1b_2), a_3/b_3 in mu_n } - (diag)
```

Each is `≈ p⁴/d` and `≈ p⁴/d²` on the heuristic that a subgroup condition of index `d` cuts
by `1/d`, giving `corr ≈ 14 n⁴/d² = O(n²)` for `d ≥ n`. **Measured** `corr/n²` at `d ≈ n`:
`20.2, 19.3, 22.7` for `n = 4, 8, 16`. So bounding `corr` is a *counting* problem on a
subgroup-constrained subvariety of `V`, not a cancellation problem.

### The last piece

`off/n²` measured at `d ≈ n`: `−4.38, −7.16, −7.82` for `n = 4, 8, 16`. Its triangle-inequality
bound is only `3×` to `29×` larger (growing with `d`), so the cancellation actually in play is
about a factor `d^{1.0}`–`d^{1.1}`, not `d^{k/2}`.

> ### `[FINDING]` All three pieces are `Θ(n²)`, a full power of `n` **below** what `Conj:SA`
> allows.

> ### `[SUPERSEDED — see §5]` I wrote here that `Conj:SA` "would follow from `corr = O(n³)`
> **and** `off = O(n³)` **separately**". The `corr` half is now a theorem (§4). The `off` half
> is **circular**: `off = Exc + O(n²)`, so `off = O(n³)` *is* `Conj:SA`. This is not a
> reduction to independent sub-problems. What it is, is a proof that the paired half
> contributes nothing at the `n³` scale.

## Honest limits

| claim | tag |
|---|---|
| identity `(1)`; identity `(2)`; `diag = diag* − corr` | **[THM]** verified `10^{−15}`, independent routes |
| strata of `N`; the unique-degeneracy lemma | **[THM]** proved and verified exactly |
| `0 < diag* − D₃ ≤ 39n² + 6n` for `p ∈ (n², 4n²]` | **[THM]** — unconditional |
| `Exc = (diag*−D₃) − corr + off` | **[THM]** exact, verified |
| `corr = Θ(n²)`, `off = Θ(n²)` | **[MEASURED]** only `n = 4, 8, 16` — three points, one `p` each at `d ≈ n` |
| `corr = O(n³)` proved | **[OPEN]** — the two subgroup-constrained counts on `V` |
| `off = O(n³)` proved | **[OPEN]** — this is where cancellation is still needed |
| that the `Θ(n²)` behaviour persists to large `n` | **[NOT ESTABLISHED]** — `n = 16` is the largest `n` where the twist Gram is affordable (`d = 16`, 816 multisets) |
| any statement about hot primes | **[THIN]** — only `n=16, p=257` (`Exc = 144`) is hot in this range |

---

# Round 2 — `corr` is proved, and an honest accounting of what that does and does not buy

## 4. `[THM]` `corr` in closed form, as two point counts

Collapsing the twist sums exactly as in `(2)` — `Σ_{j∈Z/d} ρ^j(x) = d·1[x∈μ_n]` — the two
multiplicity classes become subgroup-constrained counts on `V`:

```text
   Sum_{m(J)=1} F(J;J) = d * W_1 ,    W_1 = #{ (a,b) in V : (a1a2a3)/(b1b2b3) in mu_n }
   Sum_{m(J)=3} F(J;J) = d^2 W_2 - d W_1 ,
                                      W_2 = #{ (a,b) in V : a1a2/(b1b2) in mu_n, a3/b3 in mu_n }

   ==>   corr  =  9 W_2 / d^4  -  4 W_1 / d^5 .                                       (3)
```

**Verified to `10^{−16}`** at all 11 `(n,p)` pairs. Note `corr ≥ 0` because every
`F(J;J) = p^{−2}Σ_ξ|P_J(ξ)|² ≥ 0` — no cancellation is involved anywhere in `corr`.

### Two lemmas

> **Lemma W (Weil, pointwise).** `|T_j(ξ)| ≤ 2√p` for every `j ≠ 0` and every `ξ`, and
> `|T_0(ξ)| ≤ √p + 1` for every `ξ ≠ (0,0)`; also `T_j(0,0) = 0` for `j ≠ 0` and
> `T_0(0,0) = p−1`.
>
> *Proof.* For `ξ₂ = 0, ξ₁ ≠ 0` it is a Gauss sum of modulus exactly `√p`. For `ξ₂ ≠ 0` it
> is a mixed character sum `Σ_a χ(a)ψ(f(a))` with `deg f = 2` and `χ` non-trivial, and
> Weil's bound gives `(deg f + s − 1)√p = 2√p` with `s = 1` the number of distinct roots of
> `a`. The `j = 0` case is the plain quadratic Gauss sum. ∎
>
> Measured: `max_{j≠0}|T_j| = 31.902` against `2√p = 32.062` at `p = 257` — tight, and it holds
> at every point tested.

> **Lemma M4 (exact fourth moment).** For **every** `j ∈ Z/d`,
> `Σ_ξ |T_j(ξ)|⁴ = p²(2(p−1)² − (p−1))`.
>
> *Proof.* `p^{−2}Σ_ξ|T_j|⁴` is the character sum over the `k = 2` matching variety
> `{a₁+a₂ = b₁+b₂, a₁²+a₂² = b₁²+b₂²}`. Those two conditions fix `e₁` and `e₂`, hence the
> multiset: `{a₁,a₂} = {b₁,b₂}`. So `a₁a₂ = b₁b₂`, the character is identically `1`, and the
> count is `2(p−1)² − (p−1)`. ∎
>
> Measured identical across all `j` to `10^{−10}` and equal to `2(p−1)²−(p−1)` on the nose.
> **This is the twist-level `R₂ = 2n² − n`** — the other lane's "the fourth moment carries no
> arithmetic" is the same statement one level down, and it is a theorem, not a measurement.

### `[THM]` `corr ≤ 120 n²`, unconditionally

Split `d²W₂ = Σ_{j,l} p^{−2}Σ_ξ |T_j|⁴|T_l|²` into four blocks and apply the lemmas:

| block | bound | reason |
|---|---|---|
| `j = l = 0` | `p⁴ + 1.5p³` | `(p−1)⁶/p²` at `ξ=0`, `(√p+1)⁶` elsewhere |
| `j = 0, l ≠ 0` | `1.3 d p³` | `T_l(0,0) = 0` kills the spike; `Σ_ξ\|T_l\|² = p²(p−1)` |
| `j ≠ 0, l = 0` | `16 d p³` | `T_j(0,0) = 0` kills the spike; Lemma W |
| `j,l ≠ 0` | `8 d² p³` | Lemma M4 for `Σ_ξ\|T_j\|⁴ ≤ 2p⁴`, Lemma W for `\|T_l\|² ≤ 4p` |

So `d²W₂ ≤ p⁴ + 12d²p³` for `d ≥ 6`, hence `W₂ ≤ p⁴/d² + 12p³`, and since `corr ≤ 9W₂/d⁴`,

```text
   corr  <=  9 p^4/d^6  +  108 p^3/d^4  <=  9.1 n^2 + 109 n^2  <  120 n^2 ,
```

using `p − 1 = nd` **exactly** and `d ≥ n` (which holds because `p > n²` and `n | p−1`).
Measured `corr/n² = 19.3` at `n = 8` and `22.7` at `n = 16`; the proved constant is loose by
about a factor 5, driven by the `j,l ≠ 0` block.

> ### `[STATUS]` Two of the three pieces of `Exc` are now proved `O(n²)`:
> `diag* − D₃ ≤ 39n² + 6n` and `corr < 120n²`.

## 5. `[CORRECTION]` The third piece is not an independent condition

I wrote at the end of Round 1 that "`Conj:SA` follows from `corr = O(n³)` **and**
`off = O(n³)` separately". The first half is now a theorem. The second half is **true but
circular**, and I should have seen it immediately:

```text
   off  =  Exc  -  (diag* - D_3)  +  corr  =  Exc  +  O(n^2) .
```

So `off = O(n³)` **is** `Conj:SA`, restated. The decomposition does not split the conjecture
into two independent halves; it isolates and kills the *paired* half, leaving the whole of the
conjecture in the non-paired half.

What is genuinely established, then, is a **negative structural fact**, which is still worth
having:

> ### `[FINDING]` `Exc` is not a pairing phenomenon.
> Everything the twist-pairing structure contributes beyond `D₃` is provably `O(n²)`. Up to a
> proved `O(n²)`, `Exc` **is** the non-paired twist mass. Any mechanism for `Conj:SA` must act
> on the off-diagonal of the twist Gram; nothing in the diagonal can produce or cancel an `n³`.

## 6. Can this reach past Johnson? No — and the reason is already a theorem here

The corpus records `JOHNSON.THREE.CONSTRAINTS` **[THM]**: a method that cracks Johnson must be
(i) arithmetic, not metric; (ii) **not a bounded moment**, by the moment-to-max barrier
`T3.MOMENT.BAR`; (iii) not the Delsarte LP as used. It states in terms that this
"disqualifies the entire `Exc` / `R₃` line twice over". Both disqualifications survive
everything above:

* **Wrong regime.** `Conj:SA` lives at `w = 2`, i.e. `γ = 2/n → 0`. The open window is
  `γ ∈ (0.032, 0.207)`, i.e. `w = Θ(n)`. The degree–capacity dichotomy says these are disjoint.
* **Bounded moment.** `R₃` is the sixth moment, `r = 3`. `T3` shows the moment-to-max step
  loses `q^{(n−a+1)/r}`, exponential for any bounded `r`.

`GAP.SA.TO.C1` is the concrete version: the only route from `Exc` to `Λ_max` is Cauchy–Schwarz,
and it yields `Λ_max(3) ≪ n^{3/2}`, **worse than the free unconditional `Λ_max(3) ≤ ⌊n/3⌋`**.

So: proving `Conj:SA` in full would not produce a past-Johnson bound. Nothing in Rounds 1–2
changes that, and the two theorems above do not move the frontier — they close out the paired
half of a conjecture that is itself on the wrong side of the dichotomy.

## 7. `[MEASURED]` Why the triangle inequality also fails on the `(V)` lane, at every `k`

The lane that *is* in the right regime is `(V)` at `w = Θ(n)`. The natural hope after Round 1
is to deploy the orbit law `|F| ≈ (p−1)p^{(2k−3)/2}` termwise inside
`R_k = d^{−2k}Σ_{J,K}m m F(J;K)`. It does not work, and the measurement says why.

Write `Λ_k := max_{J≠K}|F| / ((p−1)p^{(2k−3)/2})` — the constant in the orbit law, the exponent
being settled. At `d = 3` across `p = 31…1249`:

| `k` | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| median `Λ_k` | **1.03** | 2.12 | 4.59 | 10.85 | 21.36 | 41.45 |
| max `Λ_k` | 3.00 | 9.16 | 30.07 | 809.8 | 2187 | 6351 |

The median at `k = 3` is `1.03` — the orbit law with constant **one**, which is as clean a
confirmation of Section `(V)`'s Lemma as one could ask. But `Λ_k` roughly **doubles per unit
`k`** (Betti-number growth, as expected for a variety cut by two equations in `2k` variables).

That growth is not the obstruction. The obstruction is the count. Termwise,

```text
   |non-paired part of R_k|  <=  d^{-2k} * d^{2k-1} * Lambda_k (p-1) p^{k-3/2}  ~  Lambda_k * n^{2k-2},
   main (paired) term        =   D_k ~ k! n^k ,
```

so the triangle inequality needs `k! > Λ_k n^{k−2}`, i.e. `k ≳ e·Λ^{1/k}·n ≈ 6n`–`8n`. But the
Gaussian main term `k! n^k` is only the truth for `k ≲ e·n` (beyond that `k!n^k` exceeds the
trivial `n^{2k}`). **The two ranges do not overlap: there is no `k` at which absolute values
can be summed.**

> ### `[CONSEQUENCE]` `(V)` cannot be deployed as a bound on its components. It has to be
> deployed as an **equidistribution** statement — big monodromy giving the moments directly —
> which is what `(V)` always claimed and what remains unproved. Measuring the components more
> precisely, at any `k`, cannot substitute for it.

| claim | tag |
|---|---|
| `corr = 9W₂/d⁴ − 4W₁/d⁵` | **[THM]** verified `10^{−16}` |
| Lemma W (`\|T_j\| ≤ 2√p`) and Lemma M4 (exact 4th moment) | **[THM]** verified |
| `corr < 120 n²` unconditionally | **[THM]** |
| `off = Exc + O(n²)`, so `off = O(n³)` is circular | **[CORRECTION]** to Round 1 |
| `Exc` is not a pairing phenomenon | **[FINDING]** |
| completing `Conj:SA` would beat Johnson | **[FALSE]** — disqualified by the dichotomy and by `T3` |
| the orbit-law constant `Λ_k ≈ 2^k` (median), `Λ_3 = 1.03` | **[MEASURED]** `d = 3`, 12 primes |
| termwise deployment of `(V)` at any `k` | **[CLOSED]** — the `k`-ranges do not overlap |
