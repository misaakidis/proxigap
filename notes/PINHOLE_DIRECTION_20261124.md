# The pinhole direction (2026-11-24)

Working note `notes/FOLD_KERNEL_HORIZON_20261123.md` §96 holds the derivations and tables; round note §265 and harness
`experiments/o026zzzi_forcing_adversary.py` bank the forcing adversary. This note states the direction in one place.
The prize is not proved.

## 1. The picture

- **Ray.** A line `s_u + λ s_v` in syndrome space. Its light at a challenge `λ` is the support `E` with `s(λ) ∈ Π_E`.
- **Mirror.** The fold `x ↦ x²`. Pushforward along squaring splits as `[2]_* O = O ⊕ L_{χ_2}` (even fold = trivial part,
  odd fold = Kummer part). On a singleton fibre (`x ∈ E`, `−x ∉ E`) the odd value is `±√y` times the even value: the signs
  are a `Z/2` gauge field, and the charge of `E` is its number of singletons. Twisted pairs `{x, ζ_{2^{t+1}} x}` become
  antipodal pairs after `t` folds, carrying a `χ_{2^{t+1}}` phase.
- **Pinhole.** The residual `R` left after removing the antipodal pairs (or full cosets) of `E`. Its radius `ρ = |R|`.
  The aperture is `a − 1`, the dyadic-absorption threshold (foldable ⟺ residual uniquely decodable, `n_1 ≤ a − 1`).
- **Image.** The bad set of the line: the configurations visible through the pinhole.

## 2. The pinhole law (measured at `a = 3`) `[T]`

Targets: common residual `R` plus `(e − ρ)/2` antipodal pairs avoiding `R`; the line forced through `⌊(2D − 1)/a⌋` of them
(linear in `(s_u, s_v)` once the challenges are fixed). `N = 16, 32`, `D = 8, 9, 10`, `p = 998 244 353`:

- **Open (`ρ ≤ a − 1`):** every bad support is a pinhole configuration, and a line that captures the family has exactly
  `C(N/2 − ρ, (e − ρ)/2)` bad challenges (21, 15, 56, 105, 91, 560, 35 observed; partial sub-families otherwise).
- **Closed (`ρ ≥ a`):** the line collapses to correlated agreement (15 of 15 lines in every case).

So CA and MCA are one unit of pinhole radius apart: the open pinhole gives the MCA count (the binomial of the cosets visible
through the hole), the closed pinhole gives CA.

Supporting measurements (§96(d)–(j)):
- spread targets are never amplified (`N = 16, 32`); every amplified support is gauge-neutral for an involution of `D_N`;
- Calderón–Zygmund stopping on the fold tree: on lines of radius `≥ e + 2` every amplified support is CZ-close; CZ-far
  extras occur only on lines one point from correlated agreement;
- twisted rays (neutral only after a fold) are either fully reflected (CA) or absorbed (no amplification).

## 3. The conjecture `[C]`

**Pinhole law at every scale.** For a line `ℓ` and a dyadic scale `M`, a support is visible only through a pinhole: `E` =
(union of `μ_M`-cosets) ∪ `R` with `|R|` within the scale-`M` aperture. With the pinhole open, the bad set is the binomial of
the cosets visible through it; one unit beyond the aperture, the line is CA. The census `C(N/M + 1, D/M − 1)` is the pinhole
count maximised over the pinhole position, the `+1` being the hole at the ramified point (§52).

If this holds, the safety half reduces to:
1. the pinhole law at every scale with challenge-aligned lines (for `a ≥ 4` the challenge of a pinhole configuration is fixed
   by a rational map, round note §260(e), Lemma C);
2. nothing passes outside a pinhole (the spread side): every adversary built so far supports it at `N ≤ 32`.

## 4. Next

- Challenge-aligned forcing for `a ≥ 4` (`notes/o026_scripts/foldkernel_20261123/adv/aligned.py`).
- The pinhole law at scale `M = 4` (targets from `μ_4`-cosets plus residual).
- A proof of the open count: the polyphase reduction (§260) turns a pinhole line into a line of the folded code with a fixed
  residual; the count is then the number of `D/M`-dimensional coordinate choices, which should follow from the defect
  filter `K_R`.

The prize is not proved.
