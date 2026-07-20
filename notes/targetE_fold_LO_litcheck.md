# Literature check on the fold route: `E_3^+` is annealed, so Target E `⟺` one signed-root Littlewood–Offord bound

*2026-07-20. Running the literature check for `E_3^+(H) ≤ m^{7/2}` promised by
`targetE_fold_LO_route.md`. **Outcome: that bound is NOT in the literature, and it is
false at the critical size — `E_3^+(μ_{s/2}) ~ s^4` (annealed), because `|3Γ| → p`. So
the additive-energy factor of the fold gives nothing; the *entire* cut from `s^4` to
`s^3` is the signed-root Littlewood–Offord factor, `LO ~ s^{-1}`. The fold therefore
reduces Target E to a *single* clean statement — a `3`-term signed-square-root LO bound
— which is `2`-power-specific and equals the open density content in the cleanest form.**
Searches: Shkredov higher-energies, HBK; scratch `e3.py`, `fold2.py`.*

## What the literature has (and doesn't)

- **`E_2^+`(subgroup)**: `≤ m^{5/2}` (Heath-Brown–Konyagin), improved to `≤ m^{49/20}` at
  `|Γ|≈\sqrt p` (Shkredov). Classical.
- **`k`-fold energies `E_3^+`**: a studied object (Schoen–Shkredov, "higher energies",
  arXiv:1110.2986, 1208.2344, 1512.00627) — but the bounds are for *general* sets or via
  the machinery; **a clean subgroup bound `E_3^+(H) ≤ m^{7/2}` at `|H|≈\sqrt p` is not in
  the literature.** The derivable bound `E_3^+ ≤ E_2^+·m^2 ≤ m^{49/20+2}=m^{4.45}` (Young)
  is too weak.

## Why it's not `m^{7/2}` — it's annealed `s^4`

Measured `E_3^+(μ_m)` at `m≈\sqrt p/2` (the folded prize size):

| `m` | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| `E_3^+/m^4` | 1.25 | 0.82 | 0.59 | 0.47 | 0.61 |
| `|3Γ|/p` | 0.37 | 0.54 | 0.75 | 0.90 | 0.94 |

`|3Γ| → p`: at `m≈\sqrt p`, the threefold sumset of the squares **fills the field**. So
by the Cauchy–Schwarz lower bound `E_3^+ ≥ m^6/|3Γ| ~ m^6/p ~ m^4`, and matching above,
`E_3^+(μ_{s/2}) ≍ s^4` — the **annealed / random** count. The small-`m` `m^{3.5}` fit of
`targetE_fold_LO_route.md` was **pre-asymptotic**; the true exponent climbs to `4`.

## Consequence: the fold reduces Target E to ONE Littlewood–Offord bound

`R_3 = E_3^+ × \mathrm{LO}` with `E_3^+ ≍ s^4` (annealed, no help). So

> **Target E `⟺` `\mathrm{LO} ≤ C\,s^{-1}`**, where `\mathrm{LO}` is the rate at which the
> signed square-root sums match: for `(A,B)` with `ΣA=ΣB`, the fraction of sign patterns
> `(ε,δ)∈\{\pm1\}^3` with `\sum ε_i\sqrt{A_i}=\sum δ_j\sqrt{B_j}` **beyond the diagonal**.

The additive-energy factor being trivial (annealed) is *good news for clarity*: it removes
one of the two unknowns. The whole difficulty is now the single **`3`-term signed-root
Littlewood–Offord bound** — exactly the "`2` roots" of the intuition.

## What that LO bound is (and why it's the same open core)

`\sum ε_i\sqrt{A_i}=\sum δ_j\sqrt{B_j}` with `\sqrt{A_i}∈μ_{2^v}` (`2`-power roots of
unity). Over `ℤ[ζ_{2^v}]` a signed sum of `6` such roots vanishes only by pairing
(Lam–Leung at `2`; and `3+3` with the diagonal removed cannot fully pair) — so **over `ℂ`
the LO matches are exactly the diagonal**, matching route1a. The *excess* LO matches are
the **mod-`p`** vanishings `\sum ε_i\sqrt{A_i}−\sum δ_j\sqrt{B_j}≡0 \ (𝔭)` of signed
`2`-power roots — i.e. Target E′ (cyclotomic-norm divisibility) re-expressed in the
signed-root basis. So the LO bound is the *same* open density content, now in its cleanest,
most `2`-power-specific, most LO-shaped form.

## Honest net

- **The fold route does not close via off-the-shelf energy bounds**: `E_3^+` is annealed
  (`s^4`), not the `m^{7/2}` hoped; so the fold buys clarity, not a proof. The
  `targetE_fold_LO_route.md` premise (`E_3^+∼s^{3.5}`) is **corrected** — it was
  pre-asymptotic.
- **But it isolates the crux to one statement**: `LO ≤ Cs^{-1}`, a `3`-term signed-root
  Littlewood–Offord concentration for `2`-power roots of unity. That is the sharpest,
  most tractable-*looking* form of the `w=2` open core the whole session produced — a
  single LO inequality, `2`-power-specific (the intuition's "smooth + 2 roots"), and
  equal to the density content the conic and monodromy faces also reduce to.
- **Literature status of the LO bound itself**: Littlewood–Offord over `𝔽_p` has a real
  theory (Erdős; finite-field LO — Vinh, etc.), but a bound of the specific shape (signed
  sums of `2`-power roots of unity, `≤ s^{-1}` beyond diagonal, uniform at `m≈\sqrt p`) was
  **not found** — it is the same open statement, not a solved one. Worth a dedicated LO/
  vanishing-sums-of-roots-of-unity expert (Conway–Jones, Lam–Leung, Mann circle).

## Status

| item | status |
|---|---|
| `E_3^+(H) ≤ m^{7/2}` at `|H|≈\sqrt p` in the literature | **NOT FOUND**; derivable bound `m^{4.45}` too weak |
| `E_3^+(μ_{s/2}) ≍ s^4` (annealed, `|3Γ|→p`) | **[MEASURED]** — corrects the `m^{3.5}` fit |
| Target E `⟺` `\mathrm{LO} ≤ Cs^{-1}` (signed-root LO) | **[DERIV]** — the fold isolates one bound |
| the LO bound `=` Target E′ in signed-root form | **[DERIV]** — same open density content |
| a matching LO / vanishing-sums bound in the literature | **NOT FOUND** — open; expert: LO / roots-of-unity |
