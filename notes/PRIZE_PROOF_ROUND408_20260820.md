# THE PRIZE — ROUND 408 (analytic; stepping back — the whole problem in one sentence, and what the smooth domain is for): **the elegant form exists and it is pure linear geometry in the SYNDROME space: a word is `δ`-close to `𝒞` iff its syndrome lies in `V_S` = the syndrome image of the words supported on `S`, a subspace of codimension `a = n - κ - |S|` — so the universal half is the single statement *a line meets few of the `V_S`, unless it lies inside one* — and **"lies inside one" is EXACTLY correlated agreement** (verified `300/300`: both endpoints close on `S^c` `\iff` the whole line is); this reframing explains the answer point in one line — **at radius with `a = 1` every `V_S` is a hyperplane and a line meets every hyperplane, so all `\binom nr` sets fire (that is the attack); at `a = 2` the `V_S` have codimension `2` and a line generically MISSES them: `δ^\ast` is the first radius whose syndrome subspaces a line can avoid** — the incidence condition becomes one equation `\;q(L_S) = 0,\;q(P) = μ_u(P)μ_v(xP) - μ_u(xP)μ_v(P)`, a quadratic form of **rank `≤ 4`** (at general rung, the `\binom a2` Plücker quadrics), and since `L_S = \prod_{s∈S}(x-s)` the assignment `S \mapsto (L_S(x))_{x∈T_0}` is **multiplicative** — so the entire universal half is: *how many squarefree degree-`r` divisors of `x^n-1` lie on a fixed rank-`4` quadric?* — a subset-product question in a torus, with no census, no sporadic category, and the field entering only through the quadric; and the smooth domain is exactly what makes this tractable: the domain is a **group** (the divisors' generators form ONE rotation orbit, so the subset-product is cyclic and the certificate map equivariant), `x^n-1` factors along the **2-adic tower** (the divisor lattice IS the tree, and the norm identity `L_S(x)L_S(-x) = ±L_{S∪-S}(x^2)` makes multiplicativity COMMUTE with the fold — which is why the recursion closes at all), and smoothness ties the rung to the codimension to the quadric's rank** — **(408-A, the syndrome picture, proved + verified)**; **(408-B, why `δ^\ast` is where it is — the third and most fundamental explanation)**; **(408-C, the quadric and its rank)**; **(408-D, multiplicativity: the subset-product form)**; **(408-E, what the smooth domain is for — four answers)**; **(408-F, the goal restated, and the honest verdict)**

**2026-08-20.** Analytic; two identity checks at `n = 12` (`300/300` and `256/300`, the latter's
`44` mismatches being exactly the known degenerate branch — see 408-A). Sources: 396-A (the
window matrix), 390 (dust translation), 402-A (the norm identity), R364 (equivariance),
LANDING C.7 (the attack).

---

## 1. 408-A — the whole problem, in the syndrome space [proved; verified]

Let `\mathrm{syn} : 𝔽^n → 𝔽^{n-κ}` be the syndrome map (`\ker = 𝒞`) and for `S ⊆ μ_n`,
`\;V_S := \mathrm{syn}(𝔽^S)`, of dimension `\min(|S|, n-κ)`. Then for `|S| = r = n - κ - a`:

> `\;w \text{ is } δ\text{-close to } 𝒞 \text{ via } S^c \iff \mathrm{syn}(w) ∈ V_S`, and `\;\mathrm{codim}\,V_S = a.`

So with `L = \{\mathrm{syn}(u) + γ\,\mathrm{syn}(v)\}` the **syndrome line**:

| statement | geometry |
|---|---|
| `γ` is bad via `S` | `L` meets `V_S` |
| the pair is correlated on `S^c` | `L ⊆ V_S` |
| the pigeonhole collapse | a line meets a subspace in `≤ 1` point **unless contained in it** |

*Verified:* "both `u` and `v` close on `S^c` `\iff` every `γ` is close on `S^c`" — **`300/300`**
at `n = 12, κ = 6, a = 2`. **Correlated agreement is containment of a line in a subspace** —
nothing more.

## 2. 408-B — why the answer radius is what it is [proved]

`\mathrm{codim}\,V_S = a = n - κ - r`. Hence, for a line in `𝔽^{n-κ}`:

> ### `a = 1`: every `V_S` is a **hyperplane**, and a line meets every hyperplane (one point, unless parallel). So *all* `\binom nr` sets fire — this is the attack, and it is why the capacity cannot exceed `r/n`.
> ### `a = 2`: the `V_S` have **codimension `2`**, which a line generically misses; meeting is one nontrivial equation. `\;δ^\ast = (n-κ-2)/n\;` is **the first radius whose syndrome subspaces a line can avoid.**

This is the third independent one-line explanation of `δ^\ast`, and the most fundamental: the
tree reading (`≥ 2` free antipodal cells, R405), the spectral reading (gap `≥ 2`, R406-D), and
now the linear-geometry reading (**codimension `≥ 2` is the first a line can miss**) — three
faces of `a ≥ 2`.

## 3. 408-C — the incidence condition is one rank-`4` quadric [proved]

`V_S^⊥` is spanned by `\{x^iL_S\}_{i<a}` with `L_S = \prod_{s∈S}(x-s)`, so with
`μ_h(P) := \sum_{x∈μ_n}P(x)h(x)`, `L` meets `V_S` iff the `a×2` matrix
`[μ_u(x^iL_S)\; μ_v(x^iL_S)]` has rank `≤ 1`, i.e. all its `2×2` minors vanish:

> ### `\;q_{ij}(L_S) := μ_u(x^iL_S)\,μ_v(x^jL_S) - μ_u(x^jL_S)\,μ_v(x^iL_S) = 0,\qquad 0 ≤ i < j < a.`

Each `q_{ij}` is a **quadratic form of rank `≤ 4`**: it is the pullback of the `2×2` determinant
on `𝔽^4` along the linear map `P \mapsto (μ_u(x^iP), μ_u(x^jP), μ_v(x^iP), μ_v(x^jP))`. At the
prize (`a = 2`) there is exactly **one quadric**. *(Verified `256/300`; the `44` mismatches are
precisely the known degenerate branch `μ_\bullet(x^iL_S) ≡ 0` for `v` — the direction itself
close on `S^c` — which the ledger has always routed to the word rung.)*

> ### **The universal half:** *how many squarefree degree-`r` divisors of `x^n - 1` lie on a fixed rank-`4` quadric?*

No census, no sporadic category: the "sporadics" are simply where the quadric degenerates.

## 4. 408-D — multiplicativity: it is a subset-product [proved]

After the dust translation (390), `μ_u` and `μ_v` are supported on `T_0`, so `q(L_S)` depends
only on the vector of values `(L_S(x))_{x∈T_0}`, and

> `\;L_S = \prod_{s∈S}(x - s)\;\Longrightarrow\; \bigl(L_S(x)\bigr)_{x∈T_0} = \prod_{s∈S}\;\bigl(x-s\bigr)_{x∈T_0}\;` — a **product in the torus `(𝔽^\times)^{T_0}`** over the chosen set.

So the count is a **subset-product** landing on a quadric — the multiplicative twin of the
subset-sum forms already in the paper, and the exact reason the problem has a group-theoretic
face at all.

## 5. 408-E — what the smooth domain is for [the user's question, four answers]

1. **The domain is a group.** `\{(x-s)\}_{s∈μ_n}` is a *single orbit* of the rotation `s \mapsto ζs`
   acting by permuting coordinates; hence the subset-product problem is cyclic, its counting
   function is Fourier-analysable over `ℤ/n`, and the certificate map is equivariant (R364's
   `μ_{n/g}`-coset image).
2. **`x^n-1` factors along the 2-adic tower.** The lattice of divisors *is* the tree; the fold is
   the quotient by an involution (R405-B); and the norm identity `L_S(x)L_S(-x) = ±L_{S∪(-S)}(x^2)`
   says **multiplicativity in `S` commutes with the fold** — this, and not anything numeric, is
   why the descent closes: the object being counted is preserved in form at every level.
3. **The rung is the codimension.** Smoothness makes `n, κ` two-powers, so `a = n-κ-r` is an
   integer parameter of the tree; it is simultaneously the codimension of `V_S`, the length of
   the spectral gap (406-D), the number of free antipodal cells (405), and half the rank of the
   quadric. **One number, four faces.**
4. **The radius bounds the moments' support.** Dust gives `|T_0| ≤ n - κ - a`, which is exactly
   the inequality that killed the support-level cylinders (407-B). The domain's size versus the
   code's dimension *is* the rigidity.

## 6. 408-F — the goal, and the honest verdict

> **Goal.** For every line: either it lies in some `V_S` (correlated) or it meets fewer than
> `ε^\ast|𝔽|` of them. Equivalently: *the syndrome line is either inside one of the
> codimension-`2` subspaces, or nearly disjoint from their union.*

Everything the campaign proved reads cleanly here: the collapse (line ∩ subspace `≤ 1` point),
the vote kill (degenerate branch), the fold (quotient by an involution, multiplicativity
preserved), the dust bound (support of the moments), the rigidity (no cylinders). **What remains
is one incidence statement**: a rank-`4` quadric meets few of the `\binom nr` divisor-points of
the subset-product image, unless the line is degenerate. The equidistribution needed is the same
mathematical content as before — but it is now a *single classical question about one quadric and
one cyclic subset-product*, with no configuration census, no sporadic taxonomy, and no
instantiation.

## 7. Status

```
408-A  PROVED + VERIFIED 300/300: correlated agreement = a line CONTAINED in V_S;
       bad gamma = the line MEETING V_S; collapse = "<= 1 point unless contained".
408-B  PROVED: codim V_S = a.  a = 1 -> every hyperplane is met (the attack);
       a = 2 -> generically missed.  delta* = first radius a line can avoid.
408-C  PROVED (+256/300, mismatches = the known degenerate branch): incidence <=> the
       Pluecker quadrics q_ij(L_S) = 0, each of RANK <= 4; one quadric at the prize.
408-D  PROVED: S -> (L_S(x))_{x in T_0} is multiplicative: a SUBSET-PRODUCT in a torus.
408-E  The smooth domain supplies: a group orbit, a factorisation tower commuting with
       multiplicativity, the rung = codimension = gap = free cells = rank/2, and the
       moment-support bound that gives rigidity.
408-F  REMAINING: one incidence/equidistribution statement.  No census, no sporadics.
```

## Fences

408-A/B/D are proved as displayed. 408-C's equivalence holds off the degenerate branch (`v`
itself close on `S^c`), which is the standing routing to the word rung — the verification's `44`
mismatches are exactly that branch and are not anomalies. The reframing does **not** by itself
bound anything: the incidence count is the same open content as R407-D's, restated in the
geometry where it is natural. R365's ladder is the known lower bound for the count on the
symmetric locus, and is not re-derived here. No experiments run beyond the two identity checks.

**The prize is not proved.** But the question is now one sentence with no bookkeeping in it: *a
line in syndrome space either lies inside one of the codimension-two subspaces cut by the
domain's divisors — which is correlated agreement — or it meets almost none of them.* The smooth
domain is what makes those subspaces a single cyclic orbit, factorised by a tower that commutes
with the product structure; and the answer radius is simply the first codimension at which a
line is free to miss.
