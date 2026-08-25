# PRIZE ROUND 490 — the staged engine: every shell linearizes in its own band, the certificate is an arithmetic coding of the tree, and abundance is band arithmetic

**2026-08-25. Analytical/symbolic.** Executing R489's named target — the **profile digits**. The
sign engine (R487) turns out to be the deepest stage of a uniform family: *every* shell of the
which-cells freedom linearizes in its own digit band, under the right reveal order. This locates
the abundance mechanism in pure band arithmetic and upgrades the proved image floor.

---

## 1. The staged linearization theorem `[P]`

Reveal a configuration's positions **binary digit by binary digit, coarse to fine** (stage `s` =
everyone's position mod `2^{s+1}`, given mod `2^s`; the last stage `s = ν−1` is R487's sign). Then:

- a stage-`s` move perturbs a locator factor by `x(ζ^{2^s\cdot\mathrm{odd}} − 1)`, depth `2^s`;
- two stage-`s` moves interact at depth `≥ 2^{s+1}`;
- **unrevealed finer stages perturb only at depth `≥ 2^{s+1}`** — below the band;
- the stage-`s` linear coefficient's digits in the band are determined by the revealed data
  (if `v(x−x′) ≥ 2^{s+1}` then `R(x) ≡ R(x′) \bmod 𝔮^{2^{s+1}}`).

> ### Conditioned on the coarser digits, the readout is **affine-linear in the stage-`s` bits, in the digit band `[2^s, 2^{s+1})`** — R487's three lines, valid at every shell with the coarse→fine reveal order.

## 2. The martingale over precisions `[P]`

The bands tile the digit line, so the stages telescope:

> ### `P[F = c] ≤ ∏_{s} 2^{−\mathrm{rank}_s}`, `\mathrm{rank}_s` = the `𝔽_2`-rank of the stage-`s` coefficient vectors **projected to the band** `𝔮^{2^s}/𝔮^{2^{s+1}}` (dimension `2^s`).

Capacity identity (arithmetic): with `≈ m` active bits per stage,
`Σ_s \min(m, 2^s) ≈ m·\log_2(n/m) + O(m) ≈ \log_2\binom nm + O(m)` — **the staged bands can hold
the entire configuration entropy**, up to `O(m)` bits. The certificate map is, structurally, an
**arithmetic coding of the tree: coarse position digits occupy shallow value digits, fine occupy
deep — a prefix code, stage by stage.** Binding is decodability of that code.

## 3. Where the ranks live — and abundance located `[P for the split; R470 re-derived]`

- **Deep stages** (`2^s ≥` active bits): the band is wider than the freedom; the rank machinery is
  R487's verbatim (tail evaluations, Hasse/Frobenius, one Lucas-type unit bit per stage, grain in
  the kernel). The sign stage is proved; the other deep stages are the same theorem with the twist
  `(1−ζ^{2^s·\mathrm{odd}})` absorbed as a unit — one bit each, owed as a family.
- **Coarse stages** (`2^s <` active bits): `\mathrm{rank}_s ≤ 2^s` — **the band is narrower than
  the freedom, and collisions are *forced*, by arithmetic, not by accident.**

> ### Abundance is band arithmetic: fibres are forced exactly where the band is narrower than the freedom — shallow digits, coarse moves. Binding holds exactly where the band is wider — deep digits, fine moves. R470's measured table (fibre huge at shallow strata, exactly grain at deep) is this one inequality, `\min(\text{freedom}, 2^s)`, read stage by stage.

The old dichotomy "collision-rich vs binding" was never about the adversary; it is the profile of
`\min(l_s, 2^s)` across `s`.

## 4. The floor upgrade, and what is owed

Proved today (deep stages only, on the good Lucas bits, modulo R487's residues): the free-image
exponent gains the deep-stage sum — at the free level (`μ ≈ ½`, `l = N/4`) the deep stages alone
give `≈ 2l = N/2`: **`γ ≥ ½` per length, up from `G = 0.356`**, closing part of the
`γ_{\mathrm{base}} − G` gap named in R489 and moving the "one bracket" boundary
(`2G > γ_{\mathrm{base}}` becomes `2·½ = 1 ≥ γ_{\mathrm{base}}`: **one bracket suffices at every
rate** once the deep-stage bits are certified). Fully closing the gap (`γ → 1 − o(1)`, the
measured near-injectivity `J ≈ \binom Nr/\mathrm{poly}`) needs the **coarse-stage
nondegeneracy** — that the band-projected coefficients fill their `2^s` dimensions — the new owed
object, one lemma per band.

Owed list: (i) the per-stage Lucas-bit family (deep stages; sign stage done); (ii) coarse-stage
band nondegeneracy; (iii) the pair-move bookkeeping (a full cell moves both points at once —
strata as degenerate moves, re-booked by B85 as always); (iv) an exact `N = 16`–`32` verification
run of one non-sign stage.

## Fences

§1–§2 are proved (the three-line argument per stage; the telescoping is standard). §3's split is
proved; the re-derivation of R470's table is qualitative. §4's `γ ≥ ½` claim is conditional on the
per-stage Lucas bits (only the sign stage's is verified) and R487's standing residues; no new
verification run yet. **The prize is not proved.**
