# PRIZE ROUND 506 — the two-channel fold lemma: the gap halves into both channels, the pair shares one locator, and the telescope needs only the lowest rung

**2026-08-25. Analytical/symbolic; direction corrected.** No more rung-climbing: the rung-5/6
discriminator runs are **cancelled**. The higher rungs are not separate objects — they are
fold-images of the lowest admissible rung, and the proof's shape is: *prove the base at the lowest
rung; prove what ONE fold does there; telescope.* This round derives the fold's exact equations
from the smooth domain's two properties, and states the one lemma the telescope needs.

---

## 1. The gap-split lemma `[P — parity arithmetic]`

The rung-`a` conditions are `a−1` consecutive vanishing coefficients of `V_T` at positions
`d, d−1, …, d−a+2`. Under the polyphase split `V_T = A_T(X²) + X·B_T(X²)`, even positions are
`A`-coefficients and odd are `B`-coefficients; `a−1` consecutive integers split by parity as
`⌈(a−1)/2⌉ + ⌊(a−1)/2⌋`:

> ### One fold sends the rung-`a` gap to the **pair of gaps** `(⌈\tfrac{a−1}2⌉, ⌊\tfrac{a−1}2⌋)` on the two channels, with the certificate landing at the top of one channel's remainder.

Checks: `a = 2` → `(1, 0)`: one condition on one channel, the other free, certificate on the free
channel — B63/B67's structure ✓. `a = 4` → `(2, 1)`: a rung-3-shaped gap on one channel, a
rung-2-shaped gap on the other, certificate below the latter ✓ (matches the R504 bookkeeping).
*The gap halves into both channels* — the fold's action on conditions, exact.

## 2. The shared-locator factorization `[P — one line]`

From `V_T = V_{π𝒫}(X²)·D_U(X)` and `D_U = A_U(X²) + X·B_U(X²)`:

> ### `(A_T, B_T) = V_{π𝒫}·(A_U, B_U)` — **the two channels share one genuine `μ_N`-locator** (the level-down configuration), times the carry word's small coprime pair, with `A_U² − yB_U² = ±V_{Ū}` — **and the Pell right-hand side is itself an on-domain locator** (squarefree, roots the folded carry cells).

This is where smoothness enters, exactly twice: **(i)** the Pell norm of the carry pair is a
*locator* — at every fold, the coupling constraint stays on-domain; **(ii)** the antichain
separates the channels digit-wise (even/odd depths never collide — the exact-recursion mechanism,
B97), so the two channels' conditions do not interfere.

## 3. The two-channel fold lemma — the one object `[target; proved at `u ≤ 2`]`

Combining §1–§2, one fold of the rung-`a` system is, exactly:

> ### shared level-down locator `V_{π𝒫}`; carry pair `(A_U, B_U)` with locator Pell-norm; gap `⌈\tfrac{a−1}2⌉` on channel `A` — **conditions on the level-down configuration**, twisted by `A_U`; gap `⌊\tfrac{a−1}2⌋` on channel `B`; **certificate = the `B`-channel window** `= (\text{window of } V_{π𝒫}) * B_U`.
>
> ### **Fold lemma (target).** The `B`-channel window's value set over this two-channel system equals the plain rung-`⌈a/2⌉` value set at length `N` — up to units.

- **`u ≤ 2` is proved** (B63/B67: `B_U` is a unit or a constant — the convolution is a unit twist,
  and grain absorbs it). This is the *lowest-rung case of the lemma itself*.
- **`u ≥ 3` is the entire remaining content**: the convolution with a nontrivial `B_U` must create
  no new values, *given* that the `A`-channel's deeper gap constrains the shared `V_{π𝒫}` into
  the deeper level-down family. The coupling is carried entirely by the Pell equation with
  on-domain norm — one lemma, at one fold, about one convolution.

## 4. Why this is the whole proof (the corrected architecture)

- **Base**: the lowest admissible rung (`a = 2`, one condition) at the base length — the bracket
  analysis already built; rung 1 is the attack, free. `[in place]`
- **One fold**: the fold lemma (§3) at the lowest rung — `a = 2 ↦` gaps `(1,0)`: proved; the first
  nontrivial instance is `a ∈ \{3,4\} ↦ (1,1)/(2,1)`, i.e. **the fold applied at the lowest
  admissible rung** — the only place the `u ≥ 3` convolution must ever be analyzed.
- **Telescope**: iterate. Every higher rung is reached by folds of the base; nothing accumulates
  if the lemma is exact; the R504 measurements (rung-3 leak at the deep pencil, rung-4 exactness)
  are the lemma's first iteration seen from above — *consistency data, not separate problems*.
- `δ^* = 1 − ρ − a^*/n` off the ladder whose base is the rung-2 evaluation.

No quantization theorem, no (R)-engine in the critical path (the engine remains the rung-2 base
tool), no per-rung analysis: **one base, one fold lemma, one iteration.**

## 5. Owed

1. **The `u ≥ 3` convolution at one fold of the lowest rung** — the fold lemma's open case: the
   value set of `(\text{window of }V_{π𝒫}) * B_U` over the coupled system, with the `A`-channel
   gap as the constraint and the Pell locator-norm as the coupling. All three ingredients are
   on-domain objects; the statement is a convolution identity, the domain's favorite kind.
2. The rung-3 deep-pencil leak re-derived *from the lemma* (the `(1,1)` split leaves the
   `A`-channel gap too short to constrain — the structural reason, to be written).
3. The base evaluation (rung 2) as already scoped; then the ladder.

## Fences

§§1–2 are proved (parity arithmetic; one line). §3's lemma is proved at `u ≤ 2` and **open at
`u ≥ 3`** — it is the single remaining mathematical object, deliberately placed at one fold of the
lowest rung. §4 is the architecture under that lemma. The rung-5/6 runs are cancelled as
off-axis. **The prize is not proved.**
