# PRIZE ROUND 580 — THE TOWER IS A TOWER OF SQUARE ROOTS: `even² − u·odd² = fold`, so the odd half is a square root of the even half and the lost bit is its SIGN; rigidity = the square root never degenerates, once per level. Plus: at the horizon FRI is SILENT, every rung is a polynomial in one trace element, and CIRCULARITY falls out of a norm equation in two lines

**2026-08-27. Horizon route, R573–R579 continued; requested frame: FRI and AIR at every rung,
telescope from the horizon to the root, and state it recursively.** The round does that. Its two
substantive results are (i) the horizon's AIR structure — the folded readout is *identically zero*
there, so the whole tower collapses onto a single trace element, with rungs 1 and 2 becoming one
line each; and (ii) a **two-line re-derivation of circularity** (B168) from a norm equation, by a
road with no ternary-coefficient argument in it. Verification:
`experiments/r580_horizon_air.py`.

---

## 1. The recursion, in one identity `[P; restatement]`

Squaring the points halves the circle and merges opposites; pair-freeness means nothing collides,
so the folded configuration has the same size on the smaller circle. Splitting the configuration's
polynomial into even and odd halves and multiplying by its reflection gives the one identity of the
tower:

> ### **`even² − u·odd² = fold`** — so the even half is determined by the level below, and **the odd half is a SQUARE ROOT of what is left over**, `odd = √(even² − fold)`.

**The lost bit is the sign of that square root.** That is everything FRI discards and everything
AIR has to restore (R579 §5: the even half is invariant under `U ↦ −U`, the odd half changes
sign). Hence the recursion:

> ### `rigid(k)` ⟸ `rigid(k−1)` *(the even half, by folding)* + *the square root does not degenerate* **(the odd half)**. Base case two points, trivial. **The whole theorem is one step, applied once per level.**

And degeneracy has a meaning: if the odd half vanishes the two branches coincide, the fibre has one
point instead of two, the bit does not exist, and decoding fails at that rung. **Rigidity and
unique decoding are the same assertion — that the tower is a genuine two-branch step at every
level.** (B149(iii)'s `μ_2`-torsor, read as a statement rather than a description.)

## 2. FRI and AIR are the two directions `[identification]`

> ### **FRI is the ×2 direction**: it folds down the tree and forgets exactly one bit per rung — the sibling choice, i.e. the sign. **AIR is the ×3 direction**: it twists across the Galois orbit and is the only thing that can carry what the fold cannot. **Rigidity is that the two never align.**

This is B157's ×2/×3 core with names attached, and it predicts the arc's pattern: every even index
fell for free (it *is* the level below), every odd index needed a square root (it is the new
branch).

## 3. At the horizon, FRI is silent `[P; one line each; verified h = 4, 8, 16]`

At the horizon the configuration takes one leaf per sibling pair, so the fold lands on the **whole**
smaller domain. Writing `z_c = ε_c ζ^c` (`ε_c = ±1`, `c < h`) and `x = e_1(U)`:

> ### for even `k` with `n ∤ k`, `p_k = 0` — one line, the geometric sum telescopes because `(ζ^k)^h = (ζ^h)^k = 1`; for odd `k`, `p_k = σ_k(x)` — one line, because `ε^k = ε`.

So the folded readout vanishes identically and **every rung is an explicit polynomial in the single
trace element `x` and its twists.** Verified exhaustively at `h = 4, 8, 16` (65,536 sign words at
`h=16`): zero exceptions, and the derived rung-3 formula matches direct computation everywhere.

**Rung by rung at the horizon:**

- **rung 1**: `e_1 = x ≠ 0`, since a zero trace means pair-closed (R544 §1). One line.
- **rung 2**: `e_2 = x²/2`, so it vanishes only if `x` does. **The same line** — which is why `j = 2`
  cost five lines (B152) and nothing more.
- **rung 3**: `6e_3 = x³ + 2σ_3(x)`, the fold's term having dropped out. So:

> ### **rung-3 rigidity at the horizon: the cube of the trace is never minus twice its twist.**

## 4. And that statement pins itself — circularity in two lines `[P]`

Suppose `x³ = −2σ_3(x)`.

- **Depth.** The twist preserves `v_𝔮` and `v_𝔮(2) = h`, so `3v(x) = h + v(x)`:
  > ### `v_𝔮(x) = h/2` **exactly**.
- **Norm.** `N(x)³ = 2^h·N(x)`, so `|N(x)| = 2^{h/2}` exactly — **the trace has no odd prime
  factor at all.**

Depth `h/2` already forces `2^{h/2}` into the norm, and the norm is exactly that, so the prime at 2
accounts for everything:

> ### **`(x) = 𝔮^{h/2}` — the trace is a unit times a power of the sine.** That is **circularity**, B168's classification of the residue sheets, obtained here from a norm equation in two lines, with no mod-3 collapse and no ternary-coefficient argument.

Two independent roads to the same gate (B165+B168 on one side, the norm equation on the other) is
the round's main piece of cross-validation.

## 5. The program, in one question

> ### Can an element with all coefficients `±1` be a unit times `(1−ζ)^{h/2}`?

One element, coefficients in `{±1}`, one ideal-theoretic condition. No configurations, no subsets,
no digits, no matchings, no archimedean place. `x` is a **Littlewood polynomial evaluated at `ζ`**,
which places the question in a classical subject rather than in campaign vocabulary.

## 6. Fences

§1 is the Pell identity of R573 §1 restated recursively; the recursion is a reformulation, not a
new theorem, and it does **not** by itself prove the step. §2 is an identification. §3's two power-
sum facts are proved in one line each and verified at three scales; the horizon reduction is exact.
§4 is proved, and its conclusion coincides with B168 — but it is derived *under the assumption*
that rung 3 fails, so it constrains a counterexample rather than excluding one. §5 is open.
Nothing here closes a cell.

**The prize is not proved.**

## 7. Next

**(a)** §5 directly — can a `±1`-coefficient element generate `𝔮^{h/2}`? An elementary height or
coefficient argument in the style of B168(iii) is the obvious first attempt; **(b)** the same
depth/norm calculation at interior rungs, where the fold's term does *not* drop out, to see what it
constrains there; **(c)** whether §1's recursion can be closed by induction on the square-root step
alone, which is what the architecture would need.
