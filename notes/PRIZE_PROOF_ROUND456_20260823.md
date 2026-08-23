# PRIZE ROUND 456 — the Merkle step is rank-maximal: polyphase non-degeneracy, and the last gap is cross-sibling collapse

**2026-08-23. Analytical (+ confirming checks).** Continues R455 in the verification register: a
certificate is verified by walking *down* the tree, each level's carry word acting as the sibling.
This round prices **one step**, exactly.

---

## 1. Polyphase non-degeneracy `[P + M]`

At rung `a`, for a fixed carry word `U`, the `a−1` conditions are linear functionals on the
level-down window `(g_s, …, g_{s−t})` with coefficient vectors the polyphase components of the
carry locator, `E_e = (e_0, e_2, …)` and `E_o = (e_1, e_3, …)`. They degenerate (fewer independent
conditions) exactly when `E_o ∝ E_e`, i.e. when `D_U(z) = (1+λz)·D_e(z²)`. Since
`D_e(z²) = ∏_j(1 − √v_j z)(1 + √v_j z)`:

> ### `E_o ∝ E_e` ⟺ `U` = (antipodal pairs) + (at most one extra point).

**Pair-freeness of the carry word therefore forces non-degeneracy for every `|U| ≥ 2`**, and the
only degenerate case is `|U| ≤ 1` — the minimal stratum. `[M]` verified in the exact ring at
`n = 32`: proportional `0/300` at each pair-free size `|U| = 2,…,6`, and `300/300` at `|U| = 1`;
control with a planted antipodal pair proportional exactly when the leftover is a single point.

**The mechanism, elementary.** At `|U| = 3` the 2×2 determinant is
> `e_1e_2 − e_3 = (u_1+u_2)(u_1+u_3)(u_2+u_3)`  `[P, verified]`

— *a product of pairwise sums.* A pairwise sum vanishes iff two points are antipodal, so
non-degeneracy **is** pair-freeness: the subtraction lemma once more, in its shortest clothing.

## 2. The codimension law `[P]`

> At rung `a`, on every stratum with `|U| ≥ 2`, the `a−1` conditions impose `a−1` **independent**
> linear conditions on the level-down window; on the minimal stratum (`|U| ≤ 1`) they collapse to
> `⌈(a−1)/2⌉`.

So **the minimal stratum is the only place where conditions are lost.** Everywhere else, one step
of verification is *rank-maximal*: the level-down configuration is pushed into a codimension-`(a−1)`
locus — a level-down family of rung `a` or deeper.

## 3. The Merkle reading

Verification walks the tree root-ward-to-leaf: at each level the carry word `U^b` is the **sibling
data**, the level-down window is the **child hash**, and R455's identity `cert = ±e_{(j+a−1)/2}(P̄)`
is the **value passed up**. §1–§2 then say precisely:

> **every Merkle step constrains fully** — the sibling never destroys rank — *except* at
> `|U| ≤ 1`, where the step is exactly one rung shallower. That single exception is the whole
> source of the level-down structure of the census (R455), and hence of the abundance the safety
> half needs (R453).

The tree also explains why the two horns of item 31 are the only ones: at each level a
configuration either has a trivial sibling (`|U| ≤ 1`: pass down, lose a rung) or a nontrivial one
(`|U| ≥ 2`: full rank, gain a codimension). Nothing else can happen.

## 4. The census decomposition, and the last gap `[P + M; one gap]`

Combining: the rung-`a` image at level `N` decomposes as
> `I_a(N) = [\text{minimal stratum}] ⊔ [\text{the rest}]`
> `= I_{a−1}(N/2)` (exactly, R455) `+ #\{\text{new values from } |U| ≥ 2\}`,

and each `U` with `|U| ≥ 2` contributes at most the image of **one** linear functional on a
codim-`(a−1)` level-down locus — i.e. a level-down *deeper-rung* image. Measured at `n = 32`,
rung 3: the minimal stratum supplies `36` of the `100` values, while the `C(16,3)·2³ = 4480`
carry words of size 3 supply only `≈64` more. The trivial product bound would allow
`4480 × 36 = 161{,}280`.

> ### The last quantitative gap, named: **cross-sibling collapse** — distinct carry words at one
> level yield the *same* root value, by a factor of `≈2500` in the measured case. Bounding
> `Σ_{|U|≥2}(\text{new values})` is exactly this, and it is the abundance phenomenon of R453 seen
> one level up: *different siblings, one root.*

Everything else in the safety half is now structural: §1–§2 (rank), R455 (the level-down
certificate and the parity law), item 30 (the width law), item 49 (the strata).

## 5. Owed

(i) **Cross-sibling collapse**, lossily: it suffices to show `Σ_{|U|≥2}` new values is at most a
polynomial factor times `I_{a−1}(N/2)`, which the measured `100 ≈ 2.8 × 36` supports and the
rung-3 head-room (~60 bits at the instance) makes a *lossy* target;
(ii) the parity law `j + a` odd proved from Lucas in general;
(iii) the codimension law's use in the strata *counts* (it bounds `F_t`, R453's named input).

## Fences

§1's characterization is proved (and its `|U|=3` identity verified symbolically); the `0/300`
checks are confirmations, not the proof. §2 follows from §1. §4's decomposition is exact; its
second term is the open quantity. **The prize is not proved** — the safety half now reduces to one
lossy counting statement about siblings sharing a root.
