# PRIZE ROUND 474 — the width-2 stratum is KILLED by descent-then-Lucas, and the census collapses to a single pencil

**2026-08-24. Proof + exhaustive validation.** R473 reduced the open item to "the cost of one pole"
at symmetry type `t = 2`. Executing that computation closes `t = 2` outright at most pencils, by an
argument three lines long, and the validation reveals a stronger law that reduces the whole census
to **one** pencil.

Experiment: `experiments/prize_round474_t2_kill.c` (exhaustive, exact in `ℤ[ζ_n]`, all odd pencils,
all symmetry types).

---

## 1. Three facts about the half-used part `[P]`

Let `U` be the half-used points, `|U| = 2t`, one per half-used sibling pair — so **no two elements of
`U` are antipodal**. Write `D_U(X) = A(X²) + X·B(X²)`, `ε_i := e_i(U)`.

**(i) `D_U` is self-inversive.** Every `u ∈ ℒ` has `|u| = 1`, and `σ_{−1}` (complex conjugation,
`ζ ↦ ζ^{−1}`) is a field automorphism, so `e_{2t−i}(U) = ε_{2t}·σ_{−1}(ε_i)`. In particular
> `ε_3 = ε_4·σ_{−1}(ε_1)` at `t = 2`, with `ε_4 = u_1u_2u_3u_4` a **unit**.

Hence `A` and `B` are self-inversive too, and **every root of `B` lies on the unit circle at every
archimedean place** — the "flatness" the program hunted is *automatic* for the poles, not a
hypothesis. (R473's poles, located.)

**(ii) `ε_1(U) ≠ 0`, always.** A vanishing sum of distinct elements of `μ_{2^ν}` decomposes into
minimal vanishing sums, and those are exactly antipodal pairs (item 47a — the domain's algebraic
matroid is a partition matroid). `U` contains no antipodal pair, so no vanishing sum. **`B` never
degenerates.**

**(iii) `v_𝔮` is Galois-invariant.** `𝔮` is the *unique* prime over 2 (totally ramified), so every
automorphism fixes it: `v(σ_{−1}x) = v(x)`, and `v(\text{unit}) = 0`.

## 2. The kill `[P]`

Read the condition and the certificate at the **same** index `ρ = (m−j−1)/2` (both are coefficients
of `V_T = W(X²)D_U(X)`, `W` the folded full-pair locator of degree `p`):

> condition `[y^ρ](W·B) = 0`  certificate `[y^ρ](W·A)`.

**At `t = 2`** (`A = y² + ε_2y + ε_4`, `B = −(ε_1y + ε_3)`) the condition is `ε_1W_{ρ−1} + ε_3W_ρ = 0`,
i.e. by (i)
> `ε_1·W_{ρ−1} = −ε_4·σ_{−1}(ε_1)·W_ρ`.

Take `v_𝔮`. By (ii) the `ε_1` terms are finite and by (iii) they **cancel**:

> ### `v(W_{ρ−1}) = v(W_ρ)` — forced, with no arithmetic input at all.

Now the digital theorem: every root of unity is `≡ 1 (mod 𝔮)`, so `e_i(S) ≡ C(p,i) (mod 𝔮)` and
`v(e_i) = 0 ⟺ C(p,i)` is odd. With `W_ρ = ±e_k`, `W_{ρ−1} = ±e_{k+1}` and **`k = (j−3)/2`**:

> ### **Theorem (width-2 kill).** At symmetry type `t = 2` the stratum is **empty** unless `C(p,k) ≡ C(p,k+1) (mod 2)`, where `p = (m−4)/2` and `k = (j−3)/2`.

By Kummer this is a bit-mask condition: `C(p,i)` is odd iff `i` is a submask of `p`. (Out-of-range
indices are covered by the convention `C(p,i) = 0` for `i < 0`.)

**At `t = 1`** the same argument is shorter: `B = −ε_1` is a nonzero *constant*, so the condition is
`W_ρ = 0` outright, and

> ### **Theorem (width-1 kill).** At `t = 1` the stratum is **empty** whenever `C(p′, k′)` is **odd**, `p′ = (m−2)/2`, `k′ = (j−1)/2`.

Both are *descend one level, then apply Lucas* — the same two moves.

## 3. Validation `[M]` — exhaustive and exact, all pencils

`n = 32` (`m = 14`, `p = 5`, `p′ = 6`); `|ℱ_j^{(t)}|`:

| `j` | `t=0` | `t=1` | `t=2` | `t=3` | `t=4` | `t=5` | `t=6` | `t=1` predicted | `t=2` predicted |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 11440 | **0** | **0** | 0 | 0 | 0 | 0 | empty ✓ | empty ✓ |
| 3 | 11440 | 10080 | 6528 | 0 | 0 | 0 | 0 | — ✓ | — ✓ |
| 5 | 11440 | **0** | **0** | 0 | 0 | 0 | 0 | empty ✓ | empty ✓ |
| 7 | 11440 | 70560 | 299648 | 280960 | 41728 | 11776 | 7168 | — ✓ | — ✓ |
| 9 | 11440 | **0** | **0** | 0 | 0 | 0 | 0 | empty ✓ | empty ✓ |
| 11 | 11440 | 10080 | 6528 | 0 | 0 | 0 | 0 | — ✓ | — ✓ |
| 13 | 11440 | **0** | **0** | 0 | 0 | 0 | 0 | empty ✓ | empty ✓ |

**7/7 at both `t = 1` and `t = 2`.** `n = 16` (`m = 6`, `p = 1`, `p′ = 2`): 3/3 likewise
(`t = 2` nonempty only at `j = 3`, measured 96). Ten independent pencil predictions, ten agreements.

## 4. The surprise the data hands over `[M]`

At the killed pencils **every** `t ≥ 1` is empty, not just `t ≤ 2`. And the survivors' depth follows
a clean law. Writing `τ(j)` for the number of **trailing ones** in the binary expansion of `j`:

| `j` | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|
| `τ(j)` | 1 | 2 | 1 | 3 | 1 | 2 | 1 |
| max nonempty `t` | 0 | 2 | 0 | **6** | 0 | 2 | 0 |

> ### `\max\{t : ℱ_j^{(t)} ≠ ∅\} = 2^{τ(j)} − 2`  `[M]`, exact at `n = 16` and `n = 32`.

This is C18's "the index is a program" / R447's family-depth invariant, now **sharp**. §2 proves the
`t ≤ 2` cases of it; the general case is the same two moves iterated (*descend `b` levels, then
apply Lucas at level `b`*) — the cascade of R452.

## 5. What this does to the prize `[structural]`

`ε_mca` is a **maximum over lines** ([ABF26] Def 4.3), not a sum. Among binomial lines the pencils
are the lines, so

> ### `ε_mca = \max_j |B_j|/|𝔽|`, and by §4 only the pencil with the most trailing ones has any depth at all.

At `n = 2^ν` the unique maximal index is `j = 2^{ν−2}−1`-shaped — all ones — i.e. **the equator**.
Every other pencil is either killed above `t = 0` (so its bad set is *exactly* the negation-invariant
stratum's image, which is known in closed form: `4, 20, 2004, …`) or killed above `t = 2`.

> ### The census is a **single-pencil** problem. Everything the chain has called "the equator is the hard case" is now a theorem at `t ≤ 2` and a sharp measured law beyond.

That is a genuine reduction of the open item: not "bound the mixtures at every pencil", but "bound
the mixtures at **one** pencil, the all-ones index".

## 6. Owed

1. **The general depth law** `max t = 2^{τ(j)} − 2`: iterate §2 (descend `b` levels, Lucas at level
   `b`). The machinery is R452's cascade plus §1's three facts, both in hand.
2. **The equator itself** — now the *whole* open item. Its `t = 2` stratum survives (`C(p,k)` and
   `C(p,k+1)` both even), so the kill must be pushed to the **next digit** there: the level-1 digital
   theorem gives nothing, and the cascade's level-2 digit is the next lever.
3. Then the image count on the surviving strata of that one pencil.

## Fences

§1 (i)–(iii) and §2's two theorems are proved, with no arithmetic hypothesis and no genericity;
they are validated exhaustively at ten pencils across two lengths. §4's depth law is `[M]` (two
lengths) with its `t ≤ 2` cases proved. §5's reduction is structural and follows from §4, hence
inherits `[M]` status for the pencils with `τ(j) ≥ 3`. **The prize is not proved.**
