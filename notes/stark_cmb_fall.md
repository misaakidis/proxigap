# The film of the fall — the crystal's sky on the way to the singularity

**Status: instrumentation.** Fourth in the suite, after the crystallography heatmap
(`notes/stark_crystallography_heatmap.md`), the verifier tomographer
(`notes/stark_tomographer.md`) and the sky at rest (`notes/stark_cmb.md`, commit 2e733cc,
which is the `k = 0` frame of this film). Everything below is a descriptive reading of
measured output. Nothing is banked; `corpus/` and `ROUTES.md` are untouched, and banked
results are cited descriptively only.

## What is being rendered

Time is depth and the fold is the dynamics, so a fall down the tower is a fall forward in
time. ROUTES §R153 re-earned **infall** on a new warrant chain — universal and scheduled,
one layer per time step, hitting time exactly `v`, no spread: every observer falls, and they
all arrive together. This film is that fall, frame by frame.

**Frame `k` is the sky as seen from depth `k`**: the Poincaré disk built from the *remaining*
tower only — layers `k` and below. The boundary circle carries layer `k`'s evaluation
vector, the inner annuli the deeper layers, the centre the terminal value. The disk loses
one annulus per frame. The last frame is the singularity: the tower bottom, which ROUTES
§R138 item 1 records as a number rather than a configuration, and which
`notes/horizon_phenomenon.md` reads as a type degeneration.

Two exact things are checked frame to frame: the **one-scale shift** (B7's
`DFT(fold c)(r) = c_hat(2r)`, so each step halves frequencies and the Haar ladder should
lose exactly its finest rung), and the persistence of the **three dark multipoles**
(`3 = log2(1/rate)`) as the band saturates.

## What was built

* `rust/crystalline/src/bin/cmb.rs` — extended (no new binary, no API change) to walk both
  towers frame by frame and dump, per frame: the per-scale Haar power of the *current* sky
  (`stark_cmb_fall_haar.csv`) and the per-frame metrics (`stark_cmb_fall_metrics.csv`). Two
  towers are measured side by side: `fri` (the prover's own `gamma`-fold tower — the film's
  frames) and `plain` (the corpus fold `c(y) + c(y + m/2)`, along which B7's shift is an
  identity). The films themselves reuse the shell dumps that already existed.
* `rust/crystalline/src/haar.rs` — one new unit test, `the_ladder_shifts_by_one_scale_per_fold`,
  which pins the exactness claims below (bit-level along the plain fold; structure-only along
  the FRI fold).
* `experiments/stark_cmb_fall.py` — pure-stdlib renderer for the filmstrip and the waterfall.

## Reproduce

```bash
cd rust
cargo test --workspace          # 50 crystalline + 12 diamantane unit tests + 2 doctests
cargo clippy --workspace
cargo run --release -p crystalline --bin cmb     # -> experiments/stark_cmb_*.csv incl. stark_cmb_fall_*
cd ../experiments
python3 stark_cmb_sky.py                         # the k = 0 sky (prerequisite for the shells)
python3 stark_cmb_fall.py                        # -> the filmstrip and the waterfall
```

## Images

* `experiments/stark_cmb_fall_babybear_film.png` / `.svg` (and `..._goldilocks_...`) — **the
  filmstrip**: 14 frames left to right, crystal above and melt below, one disk per depth.
* `experiments/stark_cmb_fall_babybear_waterfall.png` / `.svg` — **the waterfall**: `x` =
  Haar scale of the current sky, `y` = frame (falling downward), colour = log power per
  cell; blue = power exactly zero, grey = the scale no longer exists. Crystal and melt side
  by side.

## Measured: the fall of a crystal (BabyBear, `log n = 16`, rate 1/8)

| frame k | m | scales | lit | dark | band edge | dT/T | erased cells | erased bits |
|---|---|---|---|---|---|---|---|---|
| 0 | 65536 | 16 | 13 | 3 | 8192 | 0.895 | 0 | 0 |
| 1 | 32768 | 15 | 12 | 3 | 4096 | 0.894 | 32 768 | 1 012 757 |
| 2 | 16384 | 14 | 11 | 3 | 2048 | 0.897 | 49 152 | 1 519 136 |
| … | … | … | … | 3 | … | ~0.89 | … | … |
| 11 | 32 | 5 | 2 | 3 | 4 | 0.813 | 65 504 | 2 024 525 |
| 12 | 16 | 4 | 1 | 3 | 2 | 0.733 | 65 520 | 2 025 020 |
| 13 | 8 | 3 | **0** | **3** | 1 | **0.000** | 65 528 | 2 025 267 |

**(a) Is the one-scale shift exact? Along the plain fold, yes — bit-level, at every depth.**
The driver compares each frame's Haar detail vectors against the leaf frame's with `k`
scales dropped: `shift_exact_vs_leaf` is **true for all 14 frames** of the `plain` tower, in
both fields and all three codewords, and the unit test asserts the vectors are equal
coefficient by coefficient (not merely equal in power). This is B7 run as an identity: the
Haar ladder *is* the fold tower, so falling one step and re-analysing the sky returns exactly
the same ladder minus its finest rung.

**Along the FRI tower the shift is exact in structure but not in amplitude**, and that is
worth stating precisely because it is the one place the two folds part company. Per frame
the FRI tower loses exactly one scale (16 → 3), its band edge halves exactly
(8192 → 4096 → … → 1), and the three coarsest scales are extinct at every depth — but the
surviving coefficients are *not* the plain fold's: `shift_exact_vs_previous` is false for
frames 1–12. The reason is the challenge: the FRI fold is `f_e + gamma * f_o`, which
re-randomizes amplitudes while preserving the layer structure the extinction lives in. (The
flag returns to true at `k = 13`, degenerately: by then both sides are the zero vector.)

**(b) Where does the three-dark-multipole signature degrade? Its *count* never degrades —
what degrades is the lit region.** The crystal has exactly 3 extinct multipoles in every
frame, 0 through 13, in both fields. Because each frame has one scale fewer, the lit
multipoles run `13, 12, 11, …, 2, 1, 0`: one lit scale is lost per time step. The signature
therefore eats the spectrum from below — 3 dark of 5 scales at `k = 11`, 3 of 4 at `k = 12`,
and **3 of 3 at `k = 13`**, where the band edge reaches 1, the layer is constant and the sky
is *entirely* extinct. In the waterfall this is the blue band marching one cell left per row
until it fills the row. The melt does the opposite: **zero dark multipoles at every frame**,
lit right up to the staircase edge, including its last.

**(c) The final frames.** `dT/T` sits at ~0.89 for most of the fall with visible small-sample
scatter once the sky is a handful of cells (1.027 at `m = 64`, 0.733 at `m = 16`) and then
goes to **exactly 0** at `k = 13` for the crystal: the terminal layer is one field element
repeated eight times, so the last frame is a single uniform disk — the number rendered. The
melt's last frame is `dT/T = 0.553` with no extinction and a visibly non-uniform disk
(BabyBear; Goldilocks 0.751). One caveat the data itself flags: `dT/T` is computed from the
squared centered lift and is therefore *sign-blind* — the condensate coset's terminal frame
also reads `dT/T = 0` while having **0** dark multipoles, because its terminal layer has
constant magnitude but is not constant. The Haar extinction count separates them; the
intensity statistic does not.

**The horizon ledger behind the observer** is exact and closed-form: the cells erased into
the traced-out register by depth `k` sum to `n - m_k`, running 0 → 65 528 of 65 536 cells,
i.e. 0 → 2 025 267 bits at `log2 p = 30.9`. By the bottom, all but eight cells of the
original domain are behind the observer.

## Reading, in the program's vocabulary

The fall is universal and scheduled (R153): there is no choice of trajectory and no spread in
arrival — every frame advances one layer, and the film has exactly `v` of them. What the
falling observer sees is a sky that **coarsens by exactly one scale per step**: not a
reddening of a fixed sky but the loss of its finest rung, the redshift ladder consumed from
the bottom. The layer decomposition being the flux decomposition (R155) is what makes the
ledger closed-form: everything peeled is exactly what is behind, `n - m_k` cells, and the
Landauer accounting is a subtraction rather than an estimate.

The crystalline signature is the most persistent feature of the fall — three extinct
multipoles in every single frame — and it is also what finishes the sky off: since the sky
loses a scale per step while the extinction keeps its width, the lit region is squeezed to
nothing exactly at the bottom. The last frame is a uniform disk, which is the picture of a
type degeneration: not a divergence, not a hot dense state, just an object that has stopped
being a configuration. The melt falls the same way on the same schedule and arrives with its
sky still speckled — the fall is universal, but what arrives is not.

**Scope.** Measured for these three codewords at these parameters, on the FRI `gamma`-fold
tower (the frames) and the plain corpus fold (where the shift identity is checked). The
power statistics use the suite's normalized centered lift; the support statements (exactly
zero versus nonzero) and the shift identity do not depend on it. Nothing here is a claim
about physics, about soundness, or about black holes beyond the vocabulary the program has
already banked for its own objects.
