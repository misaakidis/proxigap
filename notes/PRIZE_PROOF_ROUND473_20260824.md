# PRIZE ROUND 473 — R447 executed: one matrix transports the whole problem, and the obstruction is exactly `deg B = t − 1`

**2026-08-24. Analytical/symbolic.** R447's principle — *rigidity is uniform at every rung; what
varies is how many rungs the path engages* — applied to the current blocker ("two weights have a
free ratio, so the recursion stops"). Executing it dissolves the blocker's *framing* and replaces it
with an exact, finite, per-level statement. R447 §4(iii) asked for "the single self-similar transfer
matrix written once". Here it is, acting on the object the census actually needs.

---

## 1. The window-transfer identity `[P — two lines]`

Fix a level. Split the error support `T = P ⊔ U` (full sibling pairs, half-used cells). Then

> `V_T(X) = V_{πP}(X²)·D_U(X)`,  `D_U(X) = A(X²) + X·B(X²)`

(the first factorization because `(X−x)(X+x) = X²−x²`; the second is the polyphase split). Hence
the polyphase halves of the **full** locator are

> ### even half `= V_{πP}·A`,  odd half `= V_{πP}·B`.

So for odd `j`, reading the condition and the certificate one level down:

> ### **condition:** `[y^{(j−1)/2}]\big(V_{πP}(y)·B(y)\big) = 0`  **certificate:** `[y^{(j+1)/2}]\big(V_{πP}(y)·A(y)\big)`

**The condition rides `B`, the certificate rides `A`** — the two polyphase halves of the half-used
part. (This is B62's parity separation with the windows named.)

**Iterating gives one matrix.** Decompose the *window* too, `B = B_e(y²) + yB_o(y²)`, and split
`πP = P' ⊔ U'` at the next level with `D_{U'} = A'(z²) + yB'(z²)`, `z = y²`. Multiplying out:

> even/odd halves of `V_{πP}·B` are `V_{πP'}·(A'B_e + zB'B_o)` and `V_{πP'}·(A'B_o + B'B_e)`, i.e.

> ### `\begin{pmatrix}B_e\\ B_o\end{pmatrix} \longmapsto \begin{pmatrix}A' & zB'\\ B' & A'\end{pmatrix}\begin{pmatrix}B_e\\ B_o\end{pmatrix} = M_{U'}\begin{pmatrix}B_e\\ B_o\end{pmatrix}`

— **exactly B61's polyphase matrix, now transporting the window pair rather than the syndrome.** The
whole tower is one matrix product `∏_b M_{U_b}` applied to the initial window, which is what R447
predicted: *one* self-similar object, not a family.

## 2. The three degrees, and the determinant `[P]`

`|U| = 2t`, so `deg D_U = 2t` and

> ### `deg A = t`,  `deg B = t − 1`,  and `A(y)² − y·B(y)² = V_{\bar U}(y)`

(the last from `D_U(X)·D_U(−X) = A² − X²B²`, with `|U|` even, `\bar U = \{u² : u ∈ U\}` the folded
half-used part). That is the Pell identity of B49/B61/R468, now with both degrees pinned.

## 3. The obstruction, quantified `[P]`

Everything about the blocker follows from `deg B = t − 1`.

**`t = 1`: `B` is a nonzero constant — a unit.** With `D_U = X² − e₁X + e₂`, `A(y) = y + e₂`,
`B(y) = −e₁`. So the condition is `−e₁·[y^{(j−1)/2}]V_{πP} = 0`, i.e. exactly
`[y^{(j−1)/2}]V_{πP} = 0` — a level-down condition — and then

> `cert = [y^{(j−1)/2}]V_{πP} + e₂·[y^{(j+1)/2}]V_{πP} = e₂ · (\text{the level-down certificate})`.

**This is B63/R470 in two lines**, and it explains the measured *set* identity that the earlier
derivation only asserted: the leftover factor is the **unit** `e₂ = u₁u₂`, a domain element, and the
bad set is a union of grain cosets (item 27) — so multiplying by it permutes the level-down bad set
and the image is literally the same set. *That* is why the `4·C(f,2)` placements were invisible.

**`t ≥ 2`: `deg B = t − 1 ≥ 1`, so `B` has roots.** The "free ratio `e₁ : e₃`" that stopped the
recursion is nothing but the **root of `B`**: at `t = 2`, `B(y) = −e₁y − e₃` vanishes at
`y = −e₃/e₁`. So:

> ### Rigidity is uniform *in form* — the transfer is `[[A, yB],[B, A]]` at every level, with `det = V_{\bar U}`. What grows with the symmetry type is only **`deg B = t − 1`, the number of poles the path passes.**

This is precisely R447's principle, now with a number attached: *not a weaker mechanism at `t ≥ 2`,
a longer path.* And the poles have an algebraic characterization — at a root `y₀` of `B`,

> ### `V_{\bar U}(y₀) = A(y₀)²` — **the folded half-used part's locator takes a perfect square value.**

Square values are a rigid condition (and the same quadratic phenomenon as B40's Arf invariant and
the "reality is rigidity" mechanism). So the obstruction is not a diffuse loss of control; it is
`t − 1` explicit points per level, each pinned by a square-value equation.

## 4. Calibration — why nothing coarser than exact accounting will do `[M-anchored]`

Total poles down the tower: `Σ_b (t_b − 1) ≤ m/2 − ν`, i.e. **linear in the number of error
positions** — at the prize band, `≤ 55`. And the census itself is `≈ 2^{124}` with `m = 126`:
about **one bit per error position**.

> ### The pole budget and the census are the *same order of magnitude* — roughly one bit per two error positions. So the poles are not a correction term; they *are* the census, and the constant per pole decides the answer.

This is the structural reason every coarse bound has failed (the five vacuity theorems) and why the
progress has always come from exact identities: an inequality that is off by a constant factor *per
pole* is off by `2^{Θ(m)}` in total.

## 5. What this changes about the plan

- **Do not try to make `t = 2` "divide out".** It cannot: `B` is not a unit. The R447 move is to
  **compose**, not to reduce — the information the single level appears to lose is transported by
  `M_{U'}` to the next level. The census is a coefficient functional on `∏_b M_{U_b}`.
- **The open item becomes finite and local**: account for one pole. A pole is a root of `B` at some
  level, characterized by `V_{\bar U}` taking a square value there. What is owed is the *cost of one
  pole* — how much the readout's image grows when the path passes one.
- **Both sides of two-sidedness read the same product** (R472 §5): the attack needs the product's
  coefficient image to be large (poles *help* the prover), safety needs it small. So the per-pole
  cost is the single number that settles both.

## 6. Owed

1. **The cost of one pole**: at `t = 2`, with `B(y) = −e₁y − e₃`, compute the image of
   `[y^{(j+1)/2}](V_{πP}·A)` over `\{V_{πP} : [y^{(j−1)/2}](V_{πP}·B) = 0\}`. Two coefficients, one
   linear relation — the smallest instance, and now with the pole's square-value characterization
   available as a handle.
2. **The square-value locus**: which `\bar U` admit `V_{\bar U}(y₀) = A(y₀)²` with `y₀` a root of
   `B`? This is a Pell/Arf question on `2t` points, independent of `n`.
3. Then the product over levels — R447 §3's telescoping power of one matrix.

## Fences

§1 and §2 are proofs (two lines and three lines respectively); §3's `t = 1` case re-derives B63 and
*explains* its measured set identity, both `[P]`; §3's `t ≥ 2` statements are exact facts about
degrees and the Pell identity, **not** a solution of the open item. §4 is a calibration using the
`[M]` census figures. §5–§6 are plan. **The prize is not proved.**
