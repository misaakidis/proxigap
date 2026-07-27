# KSV read in full: Conjecture 1.3 is **not** our equation, the `ε₀ ⩽ 1/2` wall does **not** apply to us — but Theorem 1.2 does, and orders 4 and 6 reappear as *the* recognised sources of additive relations

*2026-07-27. Konyagin–Shparlinski–Vyugin, "Polynomial equations in subgroups and applications",
arXiv:2005.05315. Read from the PDF. The sweep billed §6 as proving "a bounded-solution Mann theorem
is provably false above `p^{1/2}`, and our window sits on the wall". That is a mischaracterisation on
two counts. What the paper does give us is a stronger form of the Corvaja–Zannier bound we already
use, and — unexpectedly — independent confirmation that our quadrature generator is a known
mechanism.*

---

## 1. `[CORRECTION]` Conjecture 1.3 is a **Möbius** equation in two variables

Verbatim:

> **Conjecture 1.3.** *There exist constants `ε₀ > 0` and `A` such that for any prime `p`, any subgroup
> `G ⊆ F̄_p` with `#G ⩽ p^{ε₀}`, and any `α₁,₁, α₁,₂, α₂,₁, α₂,₂ ∈ F̄_p` satisfying
> `α₁,₁ ≠ 0`, `α₁,₂ ≠ 0`, `α₁,₁α₂,₂ − α₁,₂α₂,₁ ≠ 0`, the equation*
> ```text
>       (α₁,₁u − α₁,₂) / (α₂,₁u − α₂,₂)  =  v
> ```
> *has at most `A` solutions in `u, v ∈ G`.*

Clearing denominators gives `α₁,₁u + α₂,₂v − α₂,₁(uv) − α₁,₂ = 0` — a **weighted** 4-term relation in
`u, v, uv, 1`, i.e. **two** free variables with the third slaved. Our equation is
`x₁+x₂+x₃+x₄ = 0` with all `x_i ∈ G` independent — **three** free variables, unweighted.

> **These are different equations, and the analogy the sweep drew ("the correct Mann analogue") does
> not hold.** KSV's is the bilinear/2-variable case; ours is the genuine 4-term vanishing sum.

---

## 2. `[CORRECTION]` The `ε₀ ⩽ 1/2` wall does not apply to us

The §6 argument, verbatim in substance: if `t = p^{ε₀+o(1)}` divides `p−1` with `ε₀ > 1/2`, then
(1.12) has `N = p + O(1)` solutions in `(F_p^*)²`; `F_p^* × F_p^*` is a union of `(p−1)²/t²` products of
cosets; pigeonhole gives some `aG × bG` with at least

```text
      N / ((p−1)²/t²)  ⩾  (1+o(1)) t²/p  ⩾  p^{2ε₀−1+o(1)}
```

solutions, which is unbounded. Rescaling gives an equation of the same type with unboundedly many
solutions in `G²`. Hence `ε₀ ⩽ 1/2`.

**Run the identical pigeonhole on *our* equation.** `x₁+x₂+x₃ = x₄` has `≈ p³` solutions in
`(F_p^*)⁴`, and there are `(p−1)⁴/t⁴` coset products, so some product carries `≳ t⁴/p`. At `t ≈ √p`
that is `≈ t²` —

> **and `t²` is exactly what we measure.** Our count is `3t(t−1) + (non-degenerate ≈ t⁴/p)`, i.e. it
> already sits *at* the pigeonhole floor. There is no contradiction to derive and therefore no wall:
> "boundedly many solutions" was never a possible property of our equation at any size, so `ε₀ ⩽ 1/2`
> has no analogue to violate.

`[WHAT SURVIVES OF THE POINT]` The coincidence is still worth naming: at `|G| ≍ √p` the pigeonhole
floor `t⁴/p` and the degenerate count `3t²` are **the same order**. That is the precise sense in which
our regime is a constant-factor problem rather than an asymptotic one — the trivial lower bound and the
structural count meet exactly at `√p`.

---

## 3. `[GENUINELY USEFUL]` Theorem 1.2 — Corvaja–Zannier for *systems*, and it applies at `√p`

> **Theorem 1.2.** *Suppose `P` is irreducible, `deg_X P = m`, `deg_Y P = n`, and `P♯` consists of at
> least two monomials. There exists `c₀(m,n)` such that for any multiplicative subgroup `G ⊆ F_p^*` of
> order `t` satisfying*
> ```text
>       ½ p^{3/4} h^{−1/4}  ⩾  t  ⩾  max{h², c₀(m,n)} ,
> ```
> *and `G`-independent polynomials, one has*
> ```text
>       Σ_{i=1}^{h} #{ (u,v) ∈ G² : P_i(u,v) = 0 }  <  12mn(m+n) g h^{2/3} t^{2/3} .
> ```

**This is the `t^{2/3}` bound we have been using as "Corvaja–Zannier `R(z) ≪ n^{2/3}`", in a stronger
multi-equation form, with explicit constants.** The range `t ⩽ ½p^{3/4}h^{−1/4}` comfortably contains
our `t ≍ √p` (for bounded `h`). So:

- it **confirms** the pointwise input behind `n^{11/3}`, with constants;
- ~~and it offers something we have not used: a bound on the **sum over `h` simultaneous equations**,
  costing only `h^{2/3}` … it is the one genuinely new lever in the paper for us.~~

`[RETRACTED — see notes/ksv_systems_lever_is_confined_to_one_dilation_line.md]` **The lever is not
exploitable, and the obstruction is not the `t ⩾ h²` constraint I worried about.** Eq. (1.10) forces
the `h` polynomials to be **dilates of a single `P`**: `P_k(X,Y) = P(λ_kX, μ_kY)`. The proof uses
exactly that — (2.1) makes them one curve on `h` disjoint translated grids `λ_k^{−1}G × μ_k^{−1}G`,
not `h` curves on one grid. For `P_z` the admissible family is the set of syndromes on a single line
`e₁²/e₂ = const` (that invariant is rotation-invariant), one per rotation orbit. **Measured over full
windows, such a line carries `1.000 / 1.025 / 1.000` collision orbits at `n = 32/64/128` — at most
one.** So the family degenerates to `h = 1` and Theorem 1.2 collapses to Corvaja–Zannier, i.e. to the
published `n^{11/3}`. Two further slacknesses in the same direction: a `j`-line carries only
`≈ 1/24`–`1/6` of a multiset on average, so the `√n` allowance overshoots the available mass by
`≈ n^{3/2}`; and since `deg_Y P_z = 1` the coset total is exactly `n`, making the bound informative
only for `h < t^{1/2}/C^{3/2}` — the hypothesis ceiling is precisely where the conclusion goes vacuous.

**What the exercise did buy** is an exact ladder. If the same bound held for `h` *arbitrary*
`G`-independent curves under `h ⩽ t^α`, then `Σ_z C(g,2) ≪ n^{3+(2−α)/3}`: `α = 0` gives `n^{11/3}`
(**so the published record is exactly the `h = 1` rung**), `α = 1/2` gives `n^{7/2}`, and `α = 2`
gives `n³` — **Conj:SA exactly**. And `α = 2` is the sharp ceiling: `Σ_{orbits}R = n³` over `≈ n³`
orbits, so a random family of `H` orbits already equalises `LHS ≈ H` against `CH^{2/3}t^{2/3}` at
`H = C³t²`.

---

## 4. `[UNEXPECTED]` Orders 4 and 6 are the recognised sources of additive relations

The §6 heuristic for `A ⩾ 9` builds an explicit `G` containing `ζ₄` (order 4) and `ζ₆` (order 6), and
exhibits **nine** elements `x` with both `x ∈ G` and `x+1 ∈ G`:

```text
      D = { (p−1)/2 , 1 , −2 , ζ₄ , −ζ₄ , ζ₄−1 , −ζ₄−1 , ζ₆−1 , −ζ₆−1 } ,
```

using `((±ζ₄±1)/ξ)⁸ = 1` and `(±ζ₆−1)³ = 1` to force `±ζ₄±1, ±ζ₆−1 ∈ G`.

> **That is our quadrature generator, from the other side.** Our fourth generator is exactly
> "`y/x` of order 4" (`x²+y² = 0`), and Alon–Bourgain's Claim 3.2 — the one obstruction to their whole
> method — is exactly "`z` of order 6 gives `z + z⁵ = 1`". **Orders 4 and 6 are, in two independent
> papers, *the* mechanisms by which a multiplicative subgroup acquires additive relations.**

That is a real, if modest, validation: the generator I found empirically and characterised as
`x²+y² = 0` is the same object these authors reach for when they want to *construct* additive relations
in a subgroup. And it explains the asymmetry we measured — `6 ∤ 2^v`, so the order-6 mechanism is
unavailable to us, while `4 | 2^v`, so the order-4 one is always available. **Our family list is short
for exactly this reason.**

---

## 5. Status

| item | tag |
|---|---|
| **Conj. 1.3 is a Möbius equation in 2 variables — not our 4-term vanishing sum** | **[LIT — corrects the sweep]** |
| the `ε₀ ⩽ 1/2` pigeonhole applied to *our* equation gives `≳ t⁴/p ≈ t²` at `t ≍ √p` | **[DERIV]** |
| ⟹ **we already sit at the pigeonhole floor; there is no wall to violate** | **[DERIV — corrects the sweep]** |
| at `|G| ≍ √p` the pigeonhole floor `t⁴/p` and the degenerate count `3t²` **coincide in order** | **[DERIV — names our regime]** |
| **Thm 1.2 = Corvaja–Zannier `t^{2/3}` for systems, explicit constants, valid at `t ⩽ ½p^{3/4}h^{−1/4}`** | **[LIT — applies to us]** |
| ~~the `h^{2/3}` cost for `h` simultaneous equations (`h ⩽ √t`) is the one unused lever~~ | **[RETRACTED — §3]** |
| eq. (1.10) forces the `h` polynomials to be **dilates of one `P`** ⟹ family = one line `e₁²/e₂` | **[LIT + THM]** |
| **such a line carries `1.000 / 1.025 / 1.000` collision orbits at `n = 32/64/128`** ⟹ `h = 1` | **[MEASURED — the answer]** |
| **ladder: `α = 0 → n^{11/3}` (= the record), `α = 1/2 → n^{7/2}`, `α = 2 → n³` (= Conj:SA)** | **[THM, conditional]** |
| `α = 2` is the sharp ceiling — `(★_α)` is false above it for random families | **[DERIV]** |
| §6's `A ⩾ 9` construction is built from `ζ₄` and `ζ₆` | **[LIT]** |
| ⟹ **orders 4 and 6 are the recognised sources of additive relations in subgroups** | **[DERIV]** |
| our quadrature generator (`y/x` of order 4) is that mechanism; order 6 is unavailable since `6 ∤ 2^v` | **[DERIV — explains our short list]** |
