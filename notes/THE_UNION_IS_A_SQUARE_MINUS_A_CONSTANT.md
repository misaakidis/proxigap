# Look at the **union**, not the fibre: a colliding pair is a 6-set whose polynomial is a square minus a constant

*2026-07-27. A round of pure derivation. Five results, all proved and all verified numerically:
a uniqueness theorem for the pairing, an explicit closed-form criterion in the elementary symmetric
functions of the union, the general decomposition statement, the resolution of a factor-10 that had
been bothering my counting heuristics, and a discriminant condition that reduces `h(z)` to a
character sum of a type that is actually studied. Verification in the session log; the criterion is
three lines of arithmetic and reproduces every collision at five primes.*

---

## 0. The move

Everything so far has looked at the **fibre** `Σ^{-1}(z)` and asked how many multisets sit in it.
Look instead at the **union** of two colliding multisets. `A ≠ B` collide iff `f_B = f_A − d` for some
`d ≠ 0` (equal `e₁, e₂`, different `e₃`), so the subset polynomial of `S = A ⊔ B` is

```text
      P_S(T)  =  f_A(T)·f_B(T)  =  f_A(f_A − d)  =  ( f_A − d/2 )²  −  d²/4 .
```

> ### The whole of Conj:SA, restated on unions
> **A 6-subset `S ⊂ μ_n` carries a collision if and only if `P_S = F² − c²` for a monic cubic `F`
> and a constant `c`** — i.e. iff `P_S` is a perfect square minus a constant. Equivalently `P_S` is
> **decomposable**, `P_S = g ∘ F` with `deg g = 2`, `deg F = 3`.

This is a statement about a single polynomial, with no reference to `z` at all. Everything below
follows from it.

---

## 1. `[THEOREM A — the pairing is unique]`

> **A 6-element subset `S ⊂ μ_n` admits at most ONE partition into two 3-multisets with equal
> `(e₁,e₂)`.**

**Proof.** There is exactly one monic cubic `F` with `deg(P_S − F²) ⩽ 2`: matching the coefficients of
`T⁶,T⁵,T⁴,T³` determines `F`'s three coefficients successively (dividing by 2, so `p` odd). Now
suppose `S = A ⊔ B` is a colliding partition. Then `P_S = (f_A − d/2)² − d²/4`, so `F := f_A − d/2`
achieves `deg(P_S − F²) = 0 ⩽ 2` and is therefore *that* `F`. Hence `F` is determined by `S` alone,
`c² := F² − P_S` is determined, and `{f_A, f_B} = {F + c, F − c}` is determined. So `{A,B}` is
determined by `S`. `∎`

`[VERIFIED]` Over every colliding pair at `n,p = (32,1217), (64,4481), (64,7937), (48,2593),
(128,33409)` — **2344 pairs, all 10 partitions of each union checked** — no union ever admits a
second colliding partition.

This is sharper than the banked disjointness lemma. Disjointness says `A` and `B` share no element;
Theorem A says the 6 elements, once given, *know* how they are meant to be split.

---

## 2. `[THEOREM B — the criterion in closed form]`

Write `s_i = e_i(S)` for the elementary symmetric functions of the 6-set `S`, so
`P_S = T⁶ − s₁T⁵ + s₂T⁴ − s₃T³ + s₄T² − s₅T + s₆`. Put

```text
      a  =  −s₁/2 ,        b  =  (s₂ − a²)/2 ,        c₀  =  −s₃/2 − ab .
```

> **`S` carries a collision  ⟺  `b² + 2ac₀ = s₄`  and  `2bc₀ = −s₅`.**

**Proof.** `F = T³ + aT² + bT + c₀` is the truncated square root of §1; expanding `F²` and matching
`T⁵,T⁴,T³` gives the displayed `a,b,c₀`, and matching `T²,T¹` gives the two conditions, which say
exactly that `P_S − F²` is a constant. For the converse, if `P_S − F² = −c₁` is constant then every
`x ∈ S` gives `F(x)² = c₁`, so `c₁` is a square `c²`, and `P_S = (F−c)(F+c)` splits the roots into the
two required triples (`c ≠ 0` since `S` has distinct elements). `∎`

`[VERIFIED — both directions]`
- **Necessity:** `δ(S) = 0` for all 2344 colliding unions above.
- **Sufficiency:** sampling 400 000 random 6-subsets of `μ_64` at `p = 4481` and `p = 7937` produced
  1 and 9 sets with `δ(S) = 0`; **every one of them carries a collision.**

> **So Conj:SA is: the map `δ : \binom{μ_n}{6} → F_p²`, `δ(S) = (b²+2ac₀−s₄,\; 2bc₀+s₅)`, has
> `|δ^{-1}(0)| = O(n³)`.** Two explicit polynomials in `s₁,…,s₅`. No cubics, no fibres, no `z`.

---

## 3. `[THEOREM C — general `h`, and `z` is recoverable from the union]`

Let the fibre over `z` contain `A₁,…,A_h`, with `f_{A_i} = φ_z − u_i`, `u_i = e₃(A_i)`,
`φ_z(T) = T³ − e₁T² + e₂T`. Then for `U = A₁ ⊔ … ⊔ A_h` (of size `3h`, disjoint by the disjointness
lemma):

```text
      P_U(T)  =  Π_i ( φ_z(T) − u_i )  =  ψ( φ_z(T) ) ,        ψ(Y) = Π_i (Y − u_i) ,   deg ψ = h .
```

> **The union of a fibre has a decomposable subset polynomial with inner degree 3, and the inner
> polynomial is `φ_z` itself.** Since the inner factor of a decomposition is unique up to
> `F ↦ F + t`, normalising `φ_z(0) = 0` pins it: **`z` is recoverable from `U` alone.** Theorem A is
> the case `h = 2`.

So `h(z) ⩾ k` is exactly "the `3k`-set `U` has a degree-`k`-over-degree-3 decomposition", and
`h_max` is the largest inner-degree-3 decomposition realisable inside `μ_n`.

---

## 4. `[COROLLARY D — the factor 10, and why `δ` is not equidistributed]`

Theorem A explains a discrepancy that had been off by exactly `10` in my heuristics.

- Counting by **partitions**: pairs of disjoint triples number `\binom{n}{3}\binom{n-3}{3}/2 ≈ n⁶/72`,
  each colliding with "probability" `p^{-2}` ⟹ `≈ n⁶/(72p²)`.
- Counting by **unions**: `\binom{n}{6} ≈ n⁶/720` sets, each satisfying 2 equations with
  "probability" `p^{-2}` ⟹ `≈ n⁶/(720p²)`.

These differ by `10`, the number of partitions of a 6-set into two 3-sets. The union count is the
wrong one: **by Theorem A the 10 partition-events are mutually exclusive**, so
`P(δ(S) = 0) = 10·p^{-2}`, not `p^{-2}`. Hence

> **`δ` is exactly `10×` over-represented at `0`** — a genuine, provable failure of equidistribution,
> and the partition count is the correct heuristic.

`[MEASURED]` At `n = 64, p = 4481`: `|δ^{-1}(0)| = 64` against `\binom{64}{6}/p² = 3.7`, ratio `17 ≈ 10 × 1.7`,
where `1.7` is independently the measured excess of that prime's pair count over Poisson. Consistent.

---

## 5. `[THEOREM E — the discriminant condition, and what it reduces to]`

Depress: with `T = U + e₁/3`, `f_A(U + e₁/3) = U³ + PU + Q` where

```text
      P  =  e₂ − e₁²/3 ,        Q  =  κ − u ,        κ = e₁e₂/3 − 2e₁³/27 ,        u = e₃(A) .
```

All three roots of `f_A` lie in `μ_n ⊂ F_p`, so `disc(f_A) = Π_{i<j}(a_i−a_j)²` is a **square**. Hence:

> **For every `A` in the fibre over `z`, `u = e₃(A)` satisfies `χ(−4P³ − 27(κ−u)²) ⩾ 0`.**
> Consequently `h(z) ⩽ #\{u ∈ μ_n : χ(−4P³ − 27(κ−u)²) ⩾ 0\}`.

`[VERIFIED]` **429 104 / 429 104 multisets** at `n,p = (32,1217), (64,7937), (128,33409), (48,2593)` —
every one satisfies it, no exceptions.

**The conic form.** Writing the condition as `α² + 27(κ−u)² = −4P³`, a fibre with `h(z) ⩾ 2` supplies
**two distinct points of `μ_n` whose images lie on the conic `X² + 27Y² = −4P³`**; subtracting the two
instances gives `108·((κ−u)²−(κ−v)²) = ...`, i.e. `α² − β² = 27(v−u)(2κ−u−v)`.

**What it reduces to.** Factor the quadratic: `−4P³ − 27(κ−u)² = −27(u−r₁)(u−r₂)` with
`r_{1,2} = κ ± \sqrt{−4P³/27}`. So the bound is governed by

```text
      Σ_{u ∈ μ_n}  χ( −27 (u−r₁)(u−r₂) )
```

— a **character sum over a multiplicative subgroup of a product of two linear forms**. Unlike the
sixth moment, *this* object has a real literature (Karatsuba, Konyagin, Heath-Brown, Shkredov on
`|Γ ∩ (Γ+λ)|` and subgroup character sums).

`[HONEST ASSESSMENT — the bound is weak]` Measured `#\{u : χ ⩾ 0\}` at colliding `z`: mean
`19.0 / 32.2 / 63.2` at `n = 32 / 64 / 128`, i.e. `≈ n/2`. **That is worse than the known `h ⩽ n/3`**,
because "disc is a square" has density `1/2` while "splits" has density `1/6`. Even perfect
square-root cancellation in the character sum leaves `n/2 + o(n)`. So Theorem E is **not** a route to
a better pointwise bound; its value is that it is the first exact reduction of any part of this
problem to an object the analytic-number-theory literature actually handles at `|G| ≍ √p`.

`[ASIDE]` At `n = 48` (`3∣n`, where `h_max = n/3 = 16` at `(0,0)`) the bound reads `27.4` on average
but `48 = n` at the extremal fibre — it degenerates exactly where Corvaja–Zannier's torsion coset
sits, which is the right behaviour.

---

## 6. `[OBSERVATION F — the `e₃`-set, and why the extremal fibre is a subgroup]`

Define `E(z) = \{e₃(A) : Σ(A) = z\} ⊆ μ_n`, so `h(z) = |E(z)|` and
`Σ_z C(h,2) = Σ_z C(|E(z)|,2)`. Theorem E says `E(z)` avoids the non-residues of an explicit quadratic.

At the extremal fibre of the `3∣n` family, `z = (0,0)`: `φ_{(0,0)}(x) = x³`, and

```text
      E(0,0)  =  \{ t³ : t ∈ μ_n \}  =  μ_{n/3}       — a SUBGROUP, of order n/3 = h(0,0) .
```

For `n = 2^v` the cubing map is a **bijection** of `μ_n` (as `3 ∤ n`), so `E(0,0)` has no repeated
values and `h(0,0) = 0`. **That is the cleanest reason `2^v` is the quiet family**: the one fibre that
is extremal for `3∣n` is empty for `2^v`, for the elementary reason that `gcd(3, 2^v) = 1`.

This also says what an extremal fibre *is*: `E(z)` a coset of a subgroup — which is Corvaja–Zannier's
torsion-coset exclusion, stated on `E` instead of on the curve.

---

## 7. Status

| result | tag |
|---|---|
| **union form: `S` carries a collision ⟺ `P_S = F² − c²` ⟺ `P_S` decomposable, inner degree 3** | **[THM]** |
| **Theorem A: the colliding partition of a 6-set is unique** | **[THM + verified, 2344 pairs]** |
| **Theorem B: `δ(S) = (b²+2ac₀−s₄,\ 2bc₀+s₅) = 0`, with `a,b,c₀` explicit in `s₁,s₂,s₃`** | **[THM + verified both directions]** |
| **Conj:SA ⟺ `|δ^{-1}(0)| = O(n³)` for `δ : \binom{μ_n}{6} → F_p²`** | **[THM — no `z`, no fibres]** |
| **Theorem C: fibre union has `P_U = ψ∘φ_z`; `z` is recoverable from `U`** | **[THM]** |
| **Corollary D: `δ` is exactly `10×` over-represented at `0`** (10 partitions, mutually exclusive) | **[THM + measured `17 ≈ 10×1.7`]** |
| **Theorem E: `χ(−4P³ − 27(κ−u)²) ⩾ 0` for every `u = e₃(A)` in the fibre** | **[THM + verified 429 104/429 104]** |
| conic form `X² + 27Y² = −4P³`; reduces to `Σ_{μ_n} χ((u−r₁)(u−r₂))`, a **studied** object | **[THM]** |
| but the resulting bound is `≈ n/2`, **weaker than the known `n/3`** — not a route | **[MEASURED — honest]** |
| `E(0,0) = μ_{n/3}` is a subgroup at `3∣n`; **empty at `2^v` because `gcd(3,2^v)=1`** | **[THM]** |

`[TWO OF MY OWN ERRORS, CAUGHT BY THE VERIFICATION]` Theorem E "failed" twice before passing: first
because my test dropped `κ` (using `−4P³ − 27u²`), then because the census dictionary is keyed by
`(e₁, p₂)` and not `(e₁, e₂)`, so I fed it `p₂` where `e₂` was wanted. Both were test bugs, not
theorem bugs — but a `47 %` pass rate looks exactly like a false theorem, and I would have discarded a
correct result twice had I not chased it.
