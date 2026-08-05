# figures/ — the code-crystal visualization suite

Rendered from real computed data at small n (n = 16, n = 32; figure 1 uses a
larger modulus cheaply). One script per figure in `src/`, deterministic and
re-runnable (`cd src && python3 figN_*.py`; needs `numpy` + `matplotlib`).
Definitions are mirrored from the experiment scripts named per figure; the
shared machinery (`src/crystal.py`) validates itself against the banked
numbers (asserts) before any figure uses it, and caches the two censuses in
`src/cache/`. Captions below state what each figure literally shows — no
interpretation; names used are the corpus's banked names.

| figure | what it shows (literally) |
|---|---|
| `two_places.png` | One orbit of x ↦ 2x at two places: mod the odd prime 1048589 the orbit of 1, drawn as e^{2πix/N}, fills the circle (48-bin occupancy 65–105 per bin, first 60 steps drawn as chords); mod 2^20 the state's 2-adic absolute value halves every tick until absorption at x = 0. |
| `shell_law.png` | Per sporadic difference, the accidental-zero count computed from char-0 cyclotomic divisibility alone (τ(δ) = {e : Φ_e \| δ̂ over ℤ}; count = Σ_e \|shell(e)∖window\|, r226's shell law). At (16,6,2,97): level sets {0:128, 1:16, 3:64, 4:32, 6:24}, holes at 2 and 5, each bar labelled with its τ types; shell law = direct count, 0/264 mismatches. At (32,8,2,193), support ≤ 12: counts 2 and 5 are populated (81 824 and 3 552 differences); 13 is the one unrealized subset sum below the char-0 ceiling 14. |
| `gauge_orbits.png` | Unit twists i ↦ u·i at n = 16: the \|DFT\|² of one weight-6 configuration is row-permuted (heatmap) but identical as a multiset (8 sorted spectra coincide, spread < 1e-9); the band {r < 4} hit-set of r166 B1's honest codeword (spectral support exactly {0,1,2,3}) moves to u⁻¹·{0,1,2,3} — in-band hit counts 4,2,1,1,2,2,1,1 across the 8 units. The R166c2 pair: energy invariant, band not. |
| `fibre_collapse.png` | Λ_max(w) = largest fibre of the width-w power-sum syndrome map on t-subsets (r148 A1), at (16,6,97) and (16,4,97): 136→5→3→1 and 44→4→4→1; log₂ Λ_max hits 0 at w = 4 for both cells (the collapse level is marked). |
| `ck_flat.png` | C(k) = I(left half ; right half) of the uniform weight-t ensemble after k folds (r231's machinery verbatim, including its asymmetric halving at odd domain size): (8,4), (16,8), (16,6) are constant to 4 decimals at every level; (12,6) is constant for two levels and drops 1.902 → 1.814 at the tower halt (domain 3). |
| `quantization_levels.png` | The direct accidental-zero histograms (zero rows outside {0} ∪ window, counted in F_p): (16,6,2,97) value set {0,1,3,4,6} over 264 differences; (32,8,2,193) support ≤ 12: every value 0..15 realized over 3 036 064 differences, populations labelled; count 15 exceeds the char-0 ceiling 14. |
| `invariance_grid.png` | The 5×4 measured invariance matrix at n = 16 (quantities: energy-spectrum multiset, weight, band indicator, sporadic-pair membership, syndrome level set; actions: fold, unit twist, negation, cyclic rotation), every cell a direct test with its changed/tested count; grades invariant / conditional / changes per the mechanical rule stated on the figure. Machine-readable copy: `invariance_grid.json` (per-cell counts, object ensembles, action definitions, and the verified covariance laws — all 100%: B7 decimation, twist-window covariance, Z ↦ u⁻¹Z). |
| `comb_duality.png` | The four combs 1_{μ_d} at n = 16 (d = 2, 4, 8, 16), position beside \|DFT\|: each spectral support is exactly the dual comb (multiples of d — n/d rows, constant value d there; asserted), so \|supp f\|·\|supp f̂\| = d·(n/d) = 16 = n at every pair — the Donoho–Stark bound with equality. Contrast printed on the figure: all 264 banked sporadic deltas of (16,6,2,97) satisfy the bound strictly, min product 64. |
| `comb_tower.png` | The comb on μ₈ at n = 32 and a generic weight-8 configuration under R159's fold, levels k = 0..4 (domains 32 → 2): at every level the folded comb is a constant multiple of the comb on the surviving subgroup (asserted; the constant is 8/#spikes) with \|supp f\|·\|supp f̂\| equal to the domain size — 32, 16, 8, 4, 2, saturated all the way down — while the generic configuration's spectrum changes shape at each fold and its products are 256, 128, 48, 16, 4, strictly above the domain at every level. |
| `comb_resonance.png` | The measured merger staircase at n = 32 (v = 5): over all 31 offsets j, elementary pairs {0} vs {j} and shifted weight-4 pairs A vs A+j (A = {0,1,3,7}, DFT checked zero-free) both land on death step = v − v₂(j) = ρ(δ) + 1 with 0 mismatches over the 62 pairs — death step measured as the first k with fold^k 1_A = fold^k 1_B, ρ(δ) = max v₂ over supp δ̂ the measured spectral 2-adic depth (top axis; the two depths run in opposite directions). The staircase: v₂(j) = 0,1,2,3,4 → death step 5,4,3,2,1. Limits annotated: offset j = 16 (δ̂ on the odd rows only, ρ = 0) dies at k = 1; the μ₈ comb has fold^k ≠ 0 at every level k = 0..5, descending as a comb. |
| `comb_receiver.png` | All divisors d \| 16: position support (multiples of n/d) and spectral support (multiples of d; asserted) against the band window {r < D}, D = 4 (gauge_orbits' band convention, so the DC row 0 is inside the window). Window intersections: d = 1 → 4/16 rows (3 non-DC), d = 2 → 2/8 rows (1 non-DC), d = 4, 8, 16 → row 0 only (0 non-DC) — inside {r < 4} those three differ only in the row-0 value (their weight d). |

## Variant notes (where a definition needed a choice)

* **two_places** — the mission's literal N = 2^20+1 has ord(2) = 40
  (2^20 ≡ −1 mod N), so its doubling orbit is 40 points and cannot
  equidistribute; the script rejects it and takes the first prime above 2^20
  with 2 a primitive root (1048589), per the "or similar odd modulus"
  latitude. The check is in-script.
* **shell_law / quantization_levels, n = 32** — the (32,8,2,193) cell is the
  builder's half-support slice (difference support ≤ 12, s ≤ 6), re-enumerated
  and asserted equal to the banked distribution (3 036 064 sporadic / 412
  block deltas) before plotting. s = 7,8 are not delivered here either.
* **gauge_orbits / invariance grid band row** — "energy" panels use a 0/1
  configuration's complex \|DFT\|²; the band panels use r166 B1's honest
  codeword (degree-<D coefficients evaluated on μ_n), because a generic
  configuration's spectrum has no zeros, so its band hit-set is trivially
  full and shows nothing. r166's F_p object is transplanted to ℂ; the
  support arithmetic (support ↦ u⁻¹·support) is place-independent.
* **ck_flat, (12,6)** — r231 splits the level-k domain as `cur[:m//2]` /
  `cur[m//2:]`, which at odd m is an asymmetric 1-vs-2 split, and its fold
  at odd m drops the last coordinate; that variant is mirrored verbatim.
* **invariance grid, weight × negation** — graded conditional: on 0/1
  configurations the sum negates (−v leaves configuration space, 8008/8008
  changed); on the sign action's own domain (pair differences, sign = A↔B
  swap, r226 §2b) Σδ = 0 and \|supp δ\| are preserved 264/264.
* **comb suite, spectral supports** — all DFT supports are complex-FFT
  supports with a relative threshold 1e-8 (exact-zero rows of integer
  vectors; the comb rows are additionally asserted against the exact dual
  comb, multiples of d).
* **comb_resonance, the two depth axes** — the bottom axis is the offset
  depth v₂(j) with the banked R239 schedule death step = v − v₂(δ); the
  top axis is the spectral 2-adic depth ρ(δ) = max v₂ over supp δ̂
  (r = 0 counted as depth v) with death step = ρ + 1 (R257's banked tie).
  For these pair families ρ = v − 1 − v₂(j); both readings are measured
  and coincide, 0 mismatches. "Death step" = smallest k ≥ 1 with
  fold^k 1_A = fold^k 1_B (R159's fold verbatim); the fold tower is run
  to domain 1.
* **comb_receiver, window** — the window is gauge_orbits' band {r < D} at
  D = 4, which contains r = 0; since every comb occupies r = 0, visibility
  is split on the figure into the DC row and non-DC rows.

## Validation gates run before any figure (asserts in `src/crystal.py` and the scripts)

* (16,6,2,97): 168 block / 4520 sporadic ordered pairs; 264 distinct sporadic
  deltas; direct distribution = {0:128, 1:16, 3:64, 4:32, 6:24}; shell law =
  direct, 0 mismatches.
* (32,8,2,193) s ≤ 6: 3 036 064 sporadic / 412 block; direct distribution
  equal to the banked builder run entry-for-entry.
* gauge_orbits: sorted-spectrum multiset equality across all twists
  (< 1e-9); untwisted codeword support = {0,1,2,3} exactly.
* invariance grid: all covariance laws verified at 100% (counts in the JSON).
* comb suite: census16 re-asserted against the banked distribution
  (comb_duality); Donoho–Stark equality at every divisor pair and ≥ n on
  all 264 sporadic deltas; folded-comb shape and DS saturation asserted at
  every tower level (comb_tower); death step = v − v₂(j) = ρ(δ) + 1 with
  0 mismatches over all 62 pairs and the comb alive at all 6 levels
  (comb_resonance); dual-comb spectral supports and the honest codeword's
  {0,1,2,3} support re-asserted (comb_receiver).
