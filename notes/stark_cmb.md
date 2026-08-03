# The crystal's sky — a cosmic-background analogue seen from inside

**Status: instrumentation.** Third companion to `notes/stark_crystallography_heatmap.md`
(the layers photographed with full access) and `notes/stark_tomographer.md` (what the
verifier can reconstruct). This one renders the view of an observer **inside** the space:
the fold tower as a radial coordinate on the tree, its boundary-at-infinity as the sky.
All claims are descriptive readings of measured output. Nothing is banked; `corpus/` and
`ROUTES.md` are untouched, and banked results are cited descriptively only.

## The frame being rendered

* **Time is depth.** The fold is the dynamics and the layer index is the time step
  (`notes/fold_is_the_dynamics.md`, consequence 4). The tower is therefore a radial
  coordinate, and a picture with depth as radius is a spacetime picture.
* **The tree and its sky.** Depth `v -> infinity` is the profinite completion, whose
  boundary-at-infinity is a Cantor set drawn on the Poincaré disk's boundary circle; our
  finite `v` is the IR cutoff of that infinite tree (`notes/infinite_tree_limit.md`, the
  R139 framing). The outermost ring is that cutoff sky.
* **Redshift is exact.** `DFT(fold c)(r) = c_hat(2r)` (B7): each fold step scales
  frequencies by 2, so scale `k` carries redshift `2^k`. The per-scale decomposition *is*
  the redshift ladder — no modelling step in between.
* **The sky's harmonics.** On a binary tree the natural multipole basis is Haar by scale.
  The corpus fold pairs antipodal positions, `c(y) + c(y + m/2)`, which is exactly a Haar
  *scaling* step; the Haar *detail* is the layer peeled at that step (the odd rows —
  R140/B7's surface layer). So per-scale Haar power is the tree's `C_l`.
* **The centre.** ROUTES §R138 item 1 banked that the plain fold's tower bottom is the
  weight: `fold^v(c) = [weight(c)]`, "a number, not a configuration". The horizon note's
  addendum (`notes/horizon_phenomenon.md`) reads that terminal object as the in-model
  singularity — a type degeneration, not a divergence.

## What was built

* `rust/crystalline/src/haar.rs` (new module, zero external crates, no `unsafe`):
  `haar_step` (the corpus fold and its detail), `haar_transform` / `haar_inverse`,
  `scale_power`, `scale_occupancy`, `redshift`, and `tree_arc` — the bit-reversed index,
  which is the correct angular coordinate: the fold pairs positions differing in the *top*
  bit, so bit reversal makes siblings adjacent and every layer's cells are exactly the
  dyadic arcs of the boundary circle, nesting perfectly (unit-tested).
* `rust/crystalline/src/bin/cmb.rs`: dumps the position-space shells (every FRI layer
  wrapped on the boundary), the Haar detail sky by scale, the per-scale power spectrum, and
  per-run sky statistics, for the same three codewords the heatmap photographs (same seeds:
  honest / corrupted at `n/16` sites / condensate coset), BabyBear and Goldilocks,
  `log n = 16`, rate `1/8`.
* `experiments/stark_cmb_sky.py`: pure-stdlib renderer (shares the heatmap script's PNG/SVG
  helpers) for the three figures below.

Six new unit tests: the Haar scaling step is the corpus fold; the transform inverts; the
monopole is `sum_i v_i = m * c_hat(0)`; **scale `k`'s detail vanishes exactly when the
`v_2 = k-1` shell of `spectrum` is extinct** (the tree basis and the frequency basis see the
same layers — this is what ties this instrument to the heatmap); the condensate coset
cancels at every fine scale and survives only in the coarsest three; the tree arcs nest.

## Reproduce

```bash
cd rust
cargo test --workspace          # 49 crystalline + 12 diamantane unit tests + 2 doctests
cargo clippy --workspace
cargo run --release -p crystalline --bin cmb          # -> experiments/stark_cmb_*.csv   (~4 s)
cd ../experiments
python3 stark_cmb_sky.py                              # -> experiments/stark_cmb_*.png/.svg (~35 s)
```

`cargo run --release -p crystalline --bin cmb -- DIR 16 full` additionally writes the
complete leaf fields (65 536 rows each); the committed CSVs are wrapped to at most 256
angular cells per shell, which is the resolution the figures draw at, to keep the repo lean.

## Images

* `experiments/stark_cmb_babybear_sky.png` / `.svg` (and `..._goldilocks_...`) — **the sky
  map**: the Poincaré disk, observer at the centre, one annulus per FRI layer at equal
  hyperbolic thickness (so the shells crowd against the boundary circle, which is at
  infinity), angle = the tree arc. Outermost ring = the leaf field; centre = the terminal
  layer. Honest | corrupted | condensate coset.
* `..._multipole.png` / `.svg` — **the multipole sky**: the same disk in the tree's Haar
  basis, one annulus per scale, fine scales outside and coarse inside.
* `..._power.png` / `.svg` — **the power spectrum**, the `C_l` analogue: per-scale Haar power
  per cell against scale, each scale labelled with its `2^k` redshift. (The SVG carries the
  axis text; the PNG is the same plot with frame and ticks only.)

## The measured phenomenology

**Is the crystal's sky CMB-shaped — near-uniform with small structured anisotropies? No.**
The honest codeword's sky is *maximally* anisotropic at every observable scale. Measured
relative fluctuation of the sky intensity: `dT/T = 0.895` for the crystal and `0.894` for
the melt (BabyBear; Goldilocks 0.894 / 0.893) — order-unity, not the `10^-5` of the physical
CMB. Per-cell Haar power sits at the thermal level `1/12 = 0.0833` at every fine scale
(measured 0.078–0.099 across scales 1–13) for crystal and melt alike. A low-degree
polynomial's evaluations over `F_p` are equidistributed, so at the level of *values* the
crystal's sky is exactly as hot and as featureless as the melt's — the same statement the
tomographer measured on the verifier's opened values (chi-square 18.4 against uniform).

**But the crystal's sky has an exact low-multipole cutoff, and that is the whole signal.**

| scale k | redshift | cells | crystal | melt | condensate coset |
|---|---|---|---|---|---|
| 1–13 | 2 … 8192 | 32768 … 8 | ~1/12 (thermal) | ~1/12 (thermal) | **identical to the crystal, cell for cell** |
| 14 | 16384 | 4 | **exactly 0** | 0.0925 | 4.1e-12, in 1 of 4 cells |
| 15 | 32768 | 2 | **exactly 0** | 0.1312 | 8.3e-12, in 1 of 2 cells |
| 16 | 65536 | 1 | **exactly 0** | 0.2073 | 1.7e-11, in 1 of 1 |

Three exactly dark multipoles, and `3 = log2(1/rate)`. This is the same extinction the
heatmap found in the `v_2` shells, seen here in the tree basis — the correspondence is a
unit test, not an interpretation: scale `k`'s detail vanishes iff shell `k-1` is extinct.
The melt has power at all 16 scales. (Its rise at scales 14–16 is small-sample scatter: those
scales have 4, 2 and 1 cell.)

**The condensate lands exactly in the crystal's dark multipoles, and nowhere else.** The
coset's power spectrum is *bit-identical* to the crystal's at scales 1–13 — a full coset of
`mu_{n/8}` has the same value at `y` and `y + m/2` for every pairing that does not reach its
low three bits, so it cancels identically in every fine detail — and it lights exactly the
three scales the crystal leaves extinct, in exactly the arcs of its own dyadic wedge
(occupancy 1/4, 1/2, 1/1 at scales 14, 15, 16). In the multipole sky this is visible as a
faint wedge inside the crystal's dark core. Its amplitude, `~10^-11`, is a *lift* artefact
worth stating plainly: the coset's coefficients are the small integers `±8192`, whose
centered representatives are tiny compared with a pseudorandom field element, so "faint" here
means "has a small integer representative", not "has small energy" in any invariant sense.
The invariant statement is the support: exactly zero (crystal) versus nonzero (coset).

**The singularity is visible.** In the sky map the honest panel's central disk is a single
uniform colour — the terminal FRI layer is constant, one field element repeated 8 times —
while the corrupted and coset panels have speckled centres. (The colouring is the field
value's canonical representative, which is injective; an intensity colouring would have
merged `c` with `-c` and made the coset's centre *look* constant when it is not.) The
monopole, `sum_i v_i` = the plain fold's terminal object, is recorded per run: crystal
1754256117 and coset 1754264309 for BabyBear, differing by exactly 8192 = the coset's size.

## Reading, in the program's vocabulary

The disk is the observer's-sky rendering of the budget boundary: the outermost ring is the
finite-`v` cutoff of the tree's boundary-at-infinity, and everything past it is what an
outsider cannot know. Inward is the radial direction of the interior observer, one annulus
per fold step — the model's own time coordinate, since the fold is the dynamics — and it
terminates at the centre in the tower bottom, the object ROUTES §R138 item 1 calls a number
rather than a configuration, and which the horizon note reads as the in-model singularity.
The redshift ladder along that radius is exact rather than modelled (B7), and the per-scale
Haar power is the tree's angular power spectrum, whose extinct low multipoles are the
crystal's systematic absences arriving from the deepest lookback.

The honest summary is that the analogy delivers a *shape* that the physical CMB does not
have: the crystal's sky is a maximally hot white sky with a razor-sharp cutoff in its three
largest angular scales, rather than a cold uniform background with faint ripples. Every
position-space observable is thermal; crystallinity survives into the sky only as an
extinction, and the condensate survives only as a faint structured anomaly in exactly the
extinct multipoles.

**Scope.** Measured at these parameters for these three codewords, on the FRI `gamma`-fold
tower (the sky map) and the plain corpus fold (the Haar ladder) — two different folds, noted
where each is used. The Haar power uses the suite's normalized centered lift, which is a
choice; the support statements (exactly zero versus nonzero) do not depend on it. Nothing
here is a claim about physics, about soundness, or about the infinite-tree limit itself.
