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
> allows. `Conj:SA` asks for `Exc = O(n³)`; it would follow from `corr = O(n³)` **and**
> `off = O(n³)` **separately**, with no cancellation between the pieces and a whole power of
> `n` of slack in each.

That is the first reduction of `Conj:SA` to sub-problems that do not have to be solved
simultaneously — and one of the three is already done.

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
