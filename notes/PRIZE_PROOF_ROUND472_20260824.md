# PRIZE ROUND 472 — the chain in [ABF26] notation, and the two-sidedness IS build/verify

**2026-08-24. Analytical only.** Two things, both requested: (i) drop the private vocabulary and
restate the architecture in the prize paper's own terms plus standard coding/information theory;
(ii) take seriously the proposed framing — *FRI/AIR, Merkle build vs verify, read from the last
layer, self-similarity, rigidity at every layer*. Doing (ii) properly produces a genuine
reorganization of the remaining work, recorded in §5.

---

## 1. The dictionary

| our term | [ABF26] / standard term |
|---|---|
| configuration `T` | the **error support** `T = ℒ ∖ S`, `|T| = δn`; its **error locator** `V_T(X) = ∏_{α∈T}(X − α)` |
| family `ℱ` | the set of candidate agreement sets `S`, `|S| ≥ (1−δ)n`, for which the punctured interpolation is **consistent** (some `γ` has `Δ_S(f₁+γf₂, 𝒞) = 0`) |
| certificate `cert(S)` | the **forced batching coefficient** — the unique `γ` solving that interpolation |
| image / `Bad` | the **bad set** `B ⊆ 𝔽` of Def 4.3; `ε_mca(𝒞,δ) = |B|/|𝔽|` |
| fibre | the **multiplicity** of `γ`: how many consistent `S` force the same `γ` |
| rung `a` | `a = |S| − k = n(1 − ρ − δ)` — the **gap to capacity, in coordinates**; `a − 1` = the number of **excess interpolation constraints** |
| cell | a **fibre of the FRI fold** `x ↦ x²`, i.e. a sibling pair `{x, −x} ⊆ ℒ` |
| full cell / paired part | a sibling pair entirely inside the error support |
| carry word / unpaired part | the **singles**: positions `x ∈ T` with `−x ∉ T` |
| carry grading `t` | (number of singles)/2 — the error support's **symmetry type under negation** |
| crystal / antipodal stratum | the **negation-invariant** error supports, `σT = T`; count `C(n/2, δn/2)` |
| horizon / singularity | the **last FRI layer**, where the domain has collapsed |
| teleport | the exact **self-reduction**: a stratum of the problem on `ℒ` equals the whole problem on `ℒ²` |
| rigidity at a rung | the map (error support) ↦ (forced `γ`) is **injective modulo `Aut(ℒ)`** at that layer |
| width | the **rank of the linear condition** the stratum imposes; equals `t` |

## 2. The reduction, with no private words in it

`𝒞 = RS[𝔽, ℒ, k]`, `ℒ` a coset of `H ≤ 𝔽*` with `|H| = n = 2^ν` (Def 2.12), `ρ = k/n`. Line
`f₁ + γf₂`. By Def 4.3, `γ` is **bad** iff some `S` with `|S| ≥ (1−δ)n` has
`Δ_S(f₁+γf₂, 𝒞) = 0` while `Δ_S((f₁,f₂), 𝒞^{≡2}) > 0`.

Fix such an `S`, `|S| = k + a`. The interpolation on `S` has `k + 1` unknowns — the `k` coefficients
of the codeword, plus `γ` — and `k + a` equations. Hence:

- **`a = 1`: exactly determined, so always solvable.** Every `S` yields a bad `γ`. This is why
  `δ = 1 − ρ − 1/n` is unreachable, and it is a linear-algebra fact, not an estimate.
- **`a ≥ 2`: `a − 1` consistency conditions on `S`, and then `γ` is forced.**

For the extremal monomial pair `f₁ = X^{k+a−1+j}`, `f₂ = X^{k}`, both are explicit in the error
locator's coefficients `e_i(T)` (the elementary symmetric functions of the error support):

> **consistency:** `e_j(T) = e_{j+1}(T) = ⋯ = e_{j+a−2}(T) = 0`  **forced coefficient:** `γ = ±e_{j+a−1}(T)`.

So the whole prize question becomes one sentence of algebra:

> ### How many distinct values can **one coefficient of an error locator** take, over error locators with a prescribed run of `a−1` consecutive **vanishing** coefficients?

`ε_mca = (that count)/|𝔽|`, and `δ* = 1 − ρ − a*/n` for the least `a*` where the count fits `ε*|𝔽|`.

## 3. Where FRI enters — one factorization

`ℒ` smooth means negation `σ : x ↦ −x` acts on `ℒ`, and the FRI fold is the quotient `ℒ → ℒ²`.
Split the error support into sibling pairs and singles. Then the error locator **factorizes**:

> `V_T(X) = W(X²)·∏_{\text{singles}}(X − x)`,  since `(X−x)(X+x) = X² − x²`.

That is the entire mechanism. **The paired part of the error is a polynomial in `X²` — it lives on
the folded domain, and FRI's fold cannot see inside it.** Everything the chain calls "the tower" is
iterating this one line.

Consequences, by symmetry type `t`:

- Coefficients of `W(X²)` sit in even degrees only, so **the consistency conditions in odd degrees
  see only the singles' odd symmetric functions, and the forced `γ` (even degree) sees only their
  even ones.** (Isotypic decomposition for the deck group `⟨σ⟩` of the double cover `ℒ → ℒ²`.)

## 4. What is proved, in these terms

**(a) `t = 0` — negation-invariant error supports.** `V_T(X) = W(X²)` exactly, so *every* odd
coefficient vanishes identically: the consistency condition is free, and `γ` is a coefficient of
`W` — the same problem on the folded domain `ℒ²`, with no condition. Exact, and the count telescopes
down the layers: `4, 20, 2004, 66 581 060`.

**(b) `t = 1` — one pair of singles.** The singles contribute the single odd symmetric function
`x₁ + x₂ ≠ 0`, which is **invertible**, so it divides out of the condition:

> consistency ⟺ (the level-down consistency condition on `W`), and then `γ = ` (the level-down
> forced coefficient), with the correction term annihilated.

So this stratum is a **verbatim copy of the whole problem at half the length**: the set of bad `γ`
it produces *equals* the bad set of `RS[𝔽, ℒ², k/2]`, and the `4·C(f,2)` placements of the two
singles are invisible. `[P]`, exact at two lengths.

**(c) `t` maximal — no sibling pair inside the error support.** The first consistency condition
becomes "a subset of `ℒ` with at most one point per sibling pair has vanishing coefficient sum",
i.e. a **vanishing sum of distinct `2^ν`-th roots of unity with no antipodal cancellation** — which
is impossible (classical). Empty. Proved for the first coefficient, and in general whenever the two
absent sibling pairs sit at odd 2-adic distance; measured empty in every case at `n = 16, 32`.

**(d) The open case: `2 ≤ t <` max.** Now the singles contribute `t ≥ 2` odd symmetric functions,
so consistency is **one linear relation among `t` folded coefficients** — it does *not* reduce to a
condition on the folded support alone — and the correction to `γ` survives. This is the whole
residue.

## 5. The reorganization: **build = attack = rigidity; verify = safety = self-reduction**

The prize is two-sided (LANDING §1.1): one must name `δ*` **and** prove `ε_mca(δ) > ε*` for every
`δ > δ*`. In the chain's terms those are the census at two adjacent gaps `a* ` and `a*−1`. The
proposed Merkle framing turns out to match this exactly, and the match is not decorative:

| direction | what it is | what it needs | which mechanism supplies it | where it is proved |
|---|---|---|---|---|
| **build** (leaves → root) | the **attack**: exhibit many distinct forced `γ` | a **lower** bound on `\|B\|`, hence an **upper** bound on multiplicity | **rigidity**: distinct error supports give distinct `γ` | measured exact (multiplicity `= gcd(j+a−1,n)`) at the deep symmetry types — *precisely where self-reduction is unavailable* |
| **verify** (root → leaves) | **safety**: no `γ` escapes | an **upper** bound on `\|B\|` | **self-reduction**: the stratum is the same problem one layer down | proved exactly at `t = 0, 1` — *precisely where rigidity fails* |

> ### The two mechanisms are complementary, and each is already proved at its own end. Rigidity holds where the fold hides nothing; self-reduction holds where the fold hides everything.

**And this splits the residue asymmetrically, which is the useful part.** At the prize band
(`n = 256`, `ρ = ½`, `|𝔽| = 2^{255}`, `ε* = 2^{−128}`, so the allowance is `2^{127}`):

- **Safety, at gap `a*`.** If `a* = 3` the census there is `≈ 2^{60}` — about **67 bits of slack**.
  Any bound within `2^{67}` of the truth suffices: *a lossy upper bound is enough.* The
  self-reduction of §4(a),(b) plus a crude estimate on `2 ≤ t` would do it.
- **Attack, at gap `a*−1 = 2`.** Need `|B| > 2^{127}`. The negation-invariant supports alone give
  `2^{119.98}` — **7 bits short**. So what is required is not a bound but a **construction**:
  exhibit `2^7` times more error supports whose forced `γ` are provably distinct modulo `Aut(ℒ)`.

> ### The tight side is the *attack*, and its missing ingredient is a **constructive injectivity statement** — "the map (error support) ↦ (forced batching coefficient) is injective modulo the rotations of `ℒ` on this explicit family" — needed only to gain **7 bits**.

That is a materially better-shaped problem than "bound the middle symmetry types". Lower bounds are
witnessed by exhibition; and the deep symmetry types, where multiplicity was measured minimal, are
exactly the natural family to exhibit. The same 7 bits that used to be a *budget to respect* are now
a *target to construct*.

## 6. Honest verdict on "we have the proof"

**The architecture is complete and it is the one described.** The recursion is FRI's own fold; the
two directions of the tree are the two sides of the two-sidedness requirement; both ends of the
symmetry-type ladder are proved; and no step anywhere rests on a hardness assumption.

**The proof is not complete.** What is missing, in standard terms:

1. **An injectivity statement** (`(error support) ↦ (forced γ)` injective mod `Aut(ℒ)`) on an
   explicit family large enough to gain 7 bits at `δ = 1 − ρ − 2/n`. → gives the attack, hence
   *exactness*.
2. **A lossy upper bound** on the contribution of symmetry types `2 ≤ t` at `δ = 1 − ρ − 3/n`. →
   gives safety at the answer radius.
3. A finite nonvanishing computation over the named field (a ternary lattice certificate).
4. Scope: the interleaved/list challenge, and rates `ρ < 1/2`.

Items 1 and 2 are the same object seen from the two ends — which is exactly why the build/verify
framing is the right one, and also why neither end alone finishes it.

## Fences

§§1–4 are restatements of proved items in the paper's notation; §4(c)'s general case and the
`n = 256` numerics are `[M]`/extrapolated, not proved. §5's reorganization is new **as a statement
of what remains**, not as mathematics: no new theorem is claimed, and the 7-bit figure inherits the
free-image law's `[M]` status. **The prize is not proved.**
