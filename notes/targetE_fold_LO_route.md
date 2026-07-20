# The smooth `2`-power + "2 roots" route: fold `R_3` into (subgroup additive energy) × (Littlewood–Offord)

*2026-07-20. Following the intuition that "the proof comes from the smooth and 2-roots
domain." **It is right, and it is sharper than the generic-conic route: for `s=2^v` the
fold separates `R_3`'s two conditions into a *subgroup additive energy* (of the squares,
one condition) times a *signed-square-root Littlewood–Offord factor* (the `±√`) — both
of which are *studied* objects, unlike the finite-field-subspace-theorem wall the conic
route hits. This is the corpus's "direction (b)", now placed quantitatively:
`E_3^+∼s^{3.5}`, `\mathrm{LO}∼s^{-1/2}`, product `s^3`.** Verified: `fold.py`, `fold2.py`.*

## The fold factorization (exact, verified 3/3)

For `s=2^v`, squaring `r↦r^2` is `2`-to-`1` from `μ_{2^v}` onto `μ_{2^{v-1}}` (kernel
`±1`) — the fold. So the two moment conditions live at **different tower levels**:
`Σa_i²=Σb_i²` is a collision of the **squares** `A_i=a_i²∈μ_{2^{v-1}}` (one additive
condition, level `v−1`), and each `a_i=±\sqrt{A_i}` is one of its **2 roots**, so
`Σa_i=Σb_i` becomes a **signed sum of square roots**:

  `R_3 = \sum_{\substack{A,B∈μ_{2^{v-1}}^3\\ ΣA=ΣB}} \#\{ε,δ∈\{\pm1\}^3 : \sum ε_i\sqrt{A_i}=\sum δ_j\sqrt{B_j}\}.`

Verified `R_3^{\rm fold}=R_3` exactly at `v=4,5,6`. **A prime (or any non-`2`-power)
subgroup has no fold — this factorization is genuinely `2`-power-specific.**

## What the factorization buys (measured)

`R_3 = E_3^+(μ_{2^{v-1}}) × \mathrm{LO}`, where `E_3^+(H)=\#\{A_1+A_2+A_3=B_1+B_2+B_3\}`
is the **cubic additive energy** of the folded subgroup (one condition), and `LO` is the
signed-root matching rate. Prize `s=2^v`, `p≈s^2`:

| `s` | `R_3/s^3` | `E_3^+/m^3` (`m=s/2`) | `R_3/E_3^+` (`=`LO) |
|---|---|---|---|
| 16 | 5.49 | 10.0 | 4.39 |
| 32 | 5.72 | 13.1 | 3.51 |
| 64 | 5.86 | 18.9 | 2.48 |
| 128 | 5.94 | 29.8 | 1.60 |

Fits: `E_3^+ ∼ s^{3.52}`, `\mathrm{LO}=R_3/E_3^+ ∼ s^{-0.52}`, product `R_3∼s^{3}`
(`=D_3`). So Target E `⟺`

> `E_3^+(μ_{2^{v-1}}) ≤ C\,s^{7/2}`  **and**  `\mathrm{LO} ≤ C\,s^{-1/2}`.

## Why this beats the generic-conic route

The two factors are **separately studied objects**, unlike the joint `R_3`:

- **`E_3^+(H)`** — the cubic additive energy of a multiplicative subgroup — is exactly
  the Heath-Brown–Konyagin / Shkredov regime (`E_2^+(H)≤m^{5/2}` is classical; the cubic
  version is in the same literature). A bound `E_3^+(H)≤C m^{7/2}` is a *studied,
  plausibly-provable* statement, **not** the finite-field subspace-theorem wall.
- **`LO`** — the signed sum `\sum ε_i\sqrt{A_i}` hitting a target — is **Littlewood–
  Offord over `𝔽_p`**, with a real theory (Erdős/LO; Vinh, Rudnev, … over finite
  fields). The `±√` is a *clean* LO setup: three `±` signs, rare matching.

So the fold moves the problem from "a fixed non-adapted conic has `O(1)` subgroup points"
(no finite-field method reaches it) to "subgroup cubic additive energy `×` a `3`-term
Littlewood–Offord bound" — **two questions the literature actually studies**. That is
exactly the payoff of using the smooth/`2`-power structure the generic tools discard.

## Honest placement and the crux

- **This is the corpus's "direction (b)"** (`fold_moment_recursion.md`,
  `conditioned_Rk_route.md`), which reached "`R_3 ≤ one one-sided Littlewood–Offord
  bound, measured favourable" — and over-claimed there (≈50% retraction). The new
  content here is the *quantitative placement*: `E_3^+∼s^{7/2}`, `LO∼s^{-1/2}`, so each
  factor's *target exponent* is explicit and matches a studied bound.
- **The crux is the two factors, and neither is closed:** `E_3^+(H)≤Cs^{7/2}` (is the
  cubic subgroup energy bound in the literature at `m≈\sqrt p`?) and `LO≤Cs^{-1/2}` (the
  signed-root matching is rare beyond the diagonal). Both are *measured favourable*
  (table), both are *in studied territory*, but I have **not** proved either, and the
  fold does **not** make them free — it relocates the difficulty to a better-studied place.
- The `±√` genuinely is the "2 roots" of the intuition, and it is the LO source; the
  `2`-power is genuinely what enables the fold. **The intuition correctly redirects the
  attack from the (unstudied) conic wall to the (studied) energy×LO factorization.**

## Next concrete step

Check the literature for a **cubic subgroup additive energy bound `E_3^+(H)≤m^{7/2+o(1)}`
at `|H|≈\sqrt p`** (Shkredov's "new inequalities" / HBK-type). If it exists, the whole
weight shifts onto the `3`-term signed-root LO bound `LO≤s^{-1/2}` — a single, clean,
`2`-power-specific Littlewood–Offord statement, which is the sharpest form the intuition
produces.

## Status

| item | status |
|---|---|
| fold factorization `R_3=Σ_{ΣA=ΣB}\#\{\text{signed roots match}\}` | **[THEOREM]**, verified 3/3 |
| `R_3 = E_3^+(μ_{s/2}) × \mathrm{LO}`, `E_3^+∼s^{7/2}`, `LO∼s^{-1/2}` | **[MEASURED]** |
| Target E `⟺` `E_3^+≤Cs^{7/2}` **and** `LO≤Cs^{-1/2}` | **[DERIV]** |
| both factors are *studied* objects (subgroup energy; LO) | **[OBSERVATION]** — better than the conic wall |
| `E_3^+(H)≤Cs^{7/2}` at `m≈\sqrt p` | **[OPEN / literature-check]** |
| `LO≤Cs^{-1/2}` (`3`-term signed-root, `2`-power) | **[OPEN]** — the sharp `2`-power-specific crux |
