# Crystallography heatmap of a Crystalline STARK's layers

**Status: instrumentation.** This note records what was measured and how to reproduce it.
It makes no claim beyond the measurements; nothing here is banked.

## What was run

The in-repo reference STARK `rust/crystalline` (FRI-style prover/verifier on the smooth
domain `mu_n`, zero external crates) at Ethereum-ecosystem STARK parameters:

| | |
|---|---|
| fields | **BabyBear** `p = 2^31 - 2^27 + 1` (RISC Zero / Plonky3 lineage) and **Goldilocks** `p = 2^64 - 2^32 + 1` (Plonky2 / Polygon lineage) |
| domain | `log n = 16`, i.e. `n = 65536` |
| rate | `1/8` (`log_blowup = 3`), honest message degree `< n/8` |
| queries | 32 (the crate default) |
| tower | 14 committed layers, `m = 2^16 -> 2^15 -> ... -> 2^3` (13 decimation steps + the final layer) |

Three codewords are photographed per field:

* **honest** — a random polynomial of degree `< n/8` evaluated on `mu_n`; the verifier **accepts**;
* **corrupt** — the same codeword perturbed at `n/16 = 4096` positions with random field
  values, far beyond the correction radius (the perturbation the crate's own rejection test
  uses); the verifier **rejects**;
* **coset** — the honest codeword plus the indicator of one **full block**, a coset of
  `mu_{n/8}` inside `mu_n` (Diamantane's *condensate*: the object the syndrome cannot see);
  the verifier **rejects**. This variant is the extra panel, included because it puts the
  systematic absences on the picture rather than only in the caption.

Prove times were 156–192 ms per run (release, single core); the whole data dump takes ~2.3 s.

## Reproduce

```bash
cd rust
cargo test --workspace          # 34 crystalline + 12 diamantane unit tests + 2 doctests
cargo clippy --workspace
cargo run --release -p crystalline --bin heatmap        # writes experiments/stark_heatmap_*.csv
cd ../experiments
python3 stark_crystallography_heatmap.py                # writes stark_heatmap_*.png / .svg
```

The driver takes optional positional arguments `[output_dir] [log_n]`, e.g.
`cargo run --release -p crystalline --bin heatmap -- /tmp/out 14`. The renderer takes an
optional list of fields. Both are pure standard library (the PNGs are written by hand with
`zlib`; the SVG wrapper embeds the raster and carries the axis labels), so no plotting
package is required.

### Instrumentation surface (Rust)

* `crystalline::fri::layer_tower(codeword, params) -> Vec<Vec<F>>` — the evaluation vector
  of every committed layer, in fold order. `prove` and `layer_tower` now share one internal
  tower builder, so the layers photographed are exactly the layers proved (same Fiat–Shamir
  challenges, same fold rule); a unit test pins the tower against `prove`'s own output.
  No existing public API changed.
* `crystalline::spectrum` — the measurement module: `spectrum` (inverse NTT, reusing
  `diamantane::ntt`), `intensity`, `shell`/`shell_energies`/`shell_occupancy`, `band_edge`,
  `lit_fraction`, `bin_intensities`.

**Intensity is a choice.** `F_p` has no absolute value, so `|f_hat(r)|^2` is defined here as
the square of the *centered* representative of the coefficient divided by `p` — a value in
`[0, 1/4]`, comparable across the two fields, and zero **exactly** on a zero coefficient.
The magnitudes inside a lit region are therefore speckle from a pseudorandom lift, not a
physical amplitude; the structural signal is the support. (Both are dumped: energies and
nonzero counts.)

## Files

Data (`experiments/`):

| file | contents |
|---|---|
| `stark_heatmap_babybear_{honest,corrupt}_spectrum.csv` | per-frequency `layer,r,v2,intensity` for every layer (the full dump; ~131k rows = `2n - 8` frequencies) |
| `stark_heatmap_<field>_<variant>_binned.csv` | the same axis downsampled to <=512 bins per layer: mean / max intensity, lit fraction |
| `stark_heatmap_<field>_<variant>_tomogram.csv` | the layer tomogram: energy and nonzero count per `v_2(r)` shell, per layer |
| `stark_heatmap_summary.csv` | per layer: band edge, band fraction, lit fraction, total energy |
| `stark_heatmap_runs.csv` | per run: layers, corrupted positions, verifier verdict, prove/verify ms |

Full per-frequency dumps are kept for the BabyBear honest/corrupt pair (the headline run);
Goldilocks and the coset variant ship the binned + tomogram files, which is what the figures
consume and which reproduce identically from the driver.

Images (`experiments/`, PNG raster and labelled SVG of the same figure):

* `stark_heatmap_babybear_main.png` / `.svg`, `stark_heatmap_goldilocks_main.png` / `.svg`
  — **the main heatmap**: `x` = frequency `r/m` (normalized per layer), `y` = FRI layer
  (folding downward), colour = `log10` mean intensity; three panels, honest | corrupted |
  condensate coset.
* `stark_heatmap_babybear_tomogram.png` / `.svg`, `stark_heatmap_goldilocks_tomogram.png` /
  `.svg` — **the layer tomogram**: `x` = shell `j = v_2(r)` (rightmost column = the DC
  coefficient `r = 0`), `y` = layer, colour = `log10` shell energy; grey = the shell does not
  exist at that layer, black = exactly zero.

## What the heatmaps show

Read in the program's vocabulary (folds as layers; the low-degree band as the lit region;
the high-frequency region as dark, by systematic absence):

**The band is sharp, sits at the rate fraction, and survives every fold.** In the honest
panel the lit region is exactly `r < m/8` at *every one of the 14 layers*: measured band
edge `m/8` and lit fraction `0.125000` at layers 0..13, in both fields, with the
high-frequency region **exactly** zero (not small — zero: the coefficients are the zero
field element). Because the axis is normalized per layer, the band is a straight vertical
stripe down the tower: the decimation step halves `m` and halves the degree bound in the
same breath, so the fold peels one frequency layer per step without ever eating into the
band. The final layer (`m = 8`) has band edge 1 — the constant code the verifier checks.

**Corruption is a melt.** Perturbing `n/16` positions lights the whole axis: lit fraction
`1.000000` at every layer, and the shell energies obey equipartition — energy per shell
divided by shell size is `0.0821..0.0851` against the `1/12 = 0.0833` expected for a
uniformly random lift. The honest codeword obeys the *same* equipartition restricted to its
band (`0.079..0.084` per band frequency) and contributes nothing outside it. So the honest
and corrupted panels have the same brightness where both are lit and differ only in
*support*: the contrast in the image is entirely crystal-vs-melt, not amplitude. Total layer
energy differs by the rate: 680.3 (honest) vs 5442.9 (corrupt) at layer 0 in BabyBear, a
factor of 8.0.

**The tomogram makes the extinction rule literal.** For a layer of length `m = 2^k`, honest
energy occupies shells `j = 0..k-4` plus DC, and shells `{k-3, k-2, k-1}` are *exactly
extinct* — three empty shells, and `3 = log2(1/rate)`. This holds at all 14 layers
(`{13,14,15}` at layer 0 sliding to `{0,1,2}` at the final layer): the extinct set is the set
of frequencies `>= m/8`, which is precisely the top three 2-adic shells. In the corrupted
panel no shell is extinct. The staircase of grey (shell absent at that layer) is the tower
shrinking; the black diagonal running beside it is the absence rule.

**The condensate lands exactly in the extinct shells.** The full coset of `mu_{n/8}` has
spectrum supported on the multiples of `n/8` only, so the coset panel shows the honest band
plus 7 thin lines at `r/m = 1/8, 2/8, ..., 7/8` — lit fraction `1/8 + 7/m` — and in the
tomogram those 7 spikes occupy shells `k-3, k-2, k-1` with occupancies `4, 2, 1`, i.e. the
three shells the honest crystal leaves dark. The pattern is unchanged at every layer of the
tower. This is the same syndrome-invisibility that Diamantane's condensate byte exists to
record, seen as a diffraction condition: the block contributes to no low-order power sum,
and correspondingly to no frequency below `m/8`.

**Surprises worth flagging (both descriptive).** (i) The extinct-shell count equals
`log2(1/rate)` exactly, so the tomogram reads the rate off the picture without reference to
the frequency axis — a rate meter that is invariant under the fold. (ii) The two fields are
visually indistinguishable at these parameters: BabyBear and Goldilocks give the same band
fractions, the same extinct shells, and equipartition constants agreeing to two digits, which
is what one wants from a lift-dependent intensity — the structure is arithmetic, not
field-specific.

**Scope.** Everything above is a property of the codewords fed to the prover and of the fold
map, measured directly. Nothing here speaks to soundness, list size, or the behaviour of an
adversarial (rather than random) corruption; a corruption engineered to stay inside the band
would by construction be invisible to this picture.
