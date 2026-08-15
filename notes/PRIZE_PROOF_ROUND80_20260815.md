# THE PRIZE — ROUND 80: the exact syndrome fold recursion, and what the density law throws away
**2026-08-15.** R79 §5 left three guesses. Two are now settled — one negatively and exactly, one with
a pair of identities that give the arc the recursion it has been circling since R65.

> **E10, E11 — THE SYNDROME FOLDS EXACTLY.** Write `fold(S) = {y : both preimages in S}` and
> `S₁ = {y : exactly one preimage in S}`, and for `y ∈ S₁` let `x_y` be that single preimage. Then
>
> > **`p_{2r}(S) = 2·p_r(fold S) + p_r(S₁²)`**  and  **`p_{2r+1}(S) = Σ_{y∈S₁} x_y^{2r+1}`.**
>
> *Verified exactly at 7 cells × 300 trials × 5 rows each.* The even rows **descend** to the half
> domain with a source term; the **odd rows see `S₁` and nothing else** — every "both" fibre cancels,
> because `x^{2r+1} + (−x)^{2r+1} = 0`.
>
> **CONSEQUENCE — the band recursion, in closed form.** Band-vanishing at width `w` on `μ_n` splits
> exactly along parity:
> - **odd `r ≤ w`:** conditions on `S₁` **alone** — `⌈w/2⌉` of them;
> - **even `r = 2r′ ≤ w`:** `p_{r′}(fold S) = −p_{r′}(S₁²)/2` — so **given `S₁`, the even rows pin the
>   syndrome of `fold(S)` exactly.**
>
> So `(w, μ_n) → (⌊w/2⌋, μ_{n/2})` **with a source term `S₁`**. That is the renormalisation step R65
> §2 sketched and the corpus banks only as *vocabulary* — here it is an identity.
>
> **AND `S₁` IS EXACTLY WHAT R79's DENSITY LAW DISCARDS.** E2 (`α′ = c + (α−c)²`) tracks `fold(S)`
> and nothing else. **Every `𝔽_p` fact the density law is blind to lives in `S₁`.** Iterating,
> `S₁ = ∅` through level `j` ⟺ `S` is a union of `μ_{2^j}`-cosets — **so `S₁` is the exact,
> level-by-level measure of a set's deviation from being a crystal.**
>
> **AND GUESS 1 IS ANSWERED NEGATIVELY, EXACTLY.** A full coset has `p_r = 0` for all `r ≤ w`, so
> **adding or removing a whole coset leaves the syndrome fixed** (verified: 1464 whole-coset moves,
> 4 cells, 0 changes). **`c` and `syn` are independent coordinates — there is no equation relating
> them**, and `MILE.SEED.SANDWICH`'s factorisation is a genuine product structure, not a
> correlation.

---

## 1. The identities

With `y = x²` and `m(y) := #{preimages of y in S} ∈ {0,1,2}`:

> `p_{2r}(S) = Σ_{x∈S} (x²)^r = Σ_y m(y)·y^r = 2·Σ_{y ∈ fold S} y^r + Σ_{y ∈ S₁} y^r`,

which is **E10**. And for odd exponents, a "both" fibre contributes `x^{2r+1} + (−x)^{2r+1} = 0`, so
only the singleton fibres survive — **E11**.

| `p` | `n` | trials | **E10 exact** | **E11 exact** |
|---|---|---|---|---|
| 97 | 16 | 300 | 300 | 300 |
| 193 | 16 | 300 | 300 | 300 |
| 257 | 32 | 300 | 300 | 300 |
| 769 | 32 | 300 | 300 | 300 |
| 193 | 64 | 300 | 300 | 300 |
| 257 | 64 | 300 | 300 | 300 |
| 769 | 128 | 300 | 300 | 300 |

## 2. What it says about the band

**The band splits along parity, exactly.**

| rows | what they constrain |
|---|---|
| **odd `r ≤ w`** (`⌈w/2⌉` of them) | `S₁` **alone** |
| **even `r = 2r′ ≤ w`** (`⌊w/2⌋`) | `p_{r′}(fold S) = −p_{r′}(S₁²)/2` — the folded syndrome, **given** `S₁` |

So the problem at `(n, w)` reduces to the problem at `(n/2, ⌊w/2⌋)` **plus a source term**, and the
source is the odd part. Three things follow immediately, all previously derived separately:

- **R-P (the pullback lemma)** is the case `S₁ = ∅`: no source, and the folded set inherits a
  half-width band. ✓
- **R-Y (the antisymmetry selection rule)** is E11: the odd rows are a condition on `S₁` only, which
  is why an antisymmetric configuration satisfies exactly the odd rows. ✓
- **The crystal** is `S₁ = ∅` at every level: iterating, `S` is a union of `μ_{2^j}`-cosets. **So `S₁`
  is the level-by-level deviation from crystallinity** — the arc's `c` and `τ` measure the same thing
  from the other side.

## 3. Why this matters for the density law

R79's E2, `α′ = c + (α−c)²`, is a statement about **densities**, and it tracks only `fold(S)`. E10/E11
say precisely what it loses: **`S₁`, and nothing else.** In particular:

- E2 is blind to the odd rows entirely (they live on `S₁`);
- and the mod-`p` sporadics — sets that are band-vanishing without being cosets — must have `S₁ ≠ ∅`
  carrying the whole burden.

> **So the "`𝔽_p` correction to E2" that R79 §5 asked for is not a correction term at all: it is a
> second variable.** The right state is the pair `(fold S, S₁)`, and E10/E11 are its transfer map.

## 4. Guess 1, settled

A coset `c·μ_{d₀}` has `p_r = c^r·d₀·[d₀ | r] = 0` for every `r ≤ w < d₀`. So toggling a **whole**
coset leaves every band row unchanged. Verified over 1464 whole-coset moves at four cells: **not one
syndrome changed.**

> **`c` (crystal content) and `syn` (syndrome) are independent coordinates.** There is no equation
> relating them, and none should be sought. `MILE.SEED.SANDWICH`'s `syn(M) = syn(S)` is exactly this
> statement, and it means the seed/block factorisation is a **product**, not a correlated
> decomposition.

*(Two of my own tests were wrong before this: the first toggled cosets that only partially met `S` —
a symmetric difference, not a whole-coset move — and the second used `n = 64` over `𝔽_97`, where
`64 ∤ 96` so `μ_64` does not exist. Both fixed; the corrected results are above.)*

## 5. What is now the natural next guess

E10/E11 make `(fold S, S₁)` the state. The obvious follow-ups:

1. **Iterate the recursion and count.** Band-vanishing at `(n, w)` unwinds into `log₂w` levels, each
   contributing an `S₁^{(j)}`. **How many choices of the sequence `(S₁^{(0)},…,S₁^{(m)})` satisfy all
   the odd conditions?** That is an exact reformulation of the whole band problem, with no
   probability in it — and unlike a transfer matrix (`NEG.AUTOMATA`) it is a closed-form recursion.
2. **The trivial solution is `S₁ ≡ ∅`**, which gives exactly the crystal. **So the question "are
   there non-coset band-vanishing sets" becomes "is `S₁ ≡ ∅` the only solution of the odd
   conditions?"** — R-C, restated as a recursion, and its mod-`p` residue is where R50/R51 live.
3. **Sizes.** `|S| = 2|fold S| + |S₁|`, so the size recursion is exact too and the arc's `d₀ ≤ 2w`
   should fall out of `⌊w/2⌋`-halving plus the odd conditions.

## 6. Fences

E10 and E11 are proved above in one line each and verified at 7 cells × 300 random sets × 5 rows;
the verification is over random `S`, not over band-vanishing `S` (there are too few of those at these
sizes), so it tests the identities, not their consequences. §2's three "follow immediately" items are
re-derivations of results already proved elsewhere (R-P, R-Y, the crystal characterisation) — the
value is that they now come from one recursion, not that they are new. §3's claim that `S₁` is
*everything* E2 discards follows from E10/E11 given that E2 is a statement about `fold(S)` alone. §4
is exact. **§5 is a list of guesses; none is tested, and item 2 in particular is R-C restated, which
is open mod `p`.** **The prize is not proved.**
