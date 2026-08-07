# figures/ — the code-crystal visualization suite

Rendered from real computed data at small n (n = 16, n = 32; the
smallest-universe suite runs at n = 64; figure 1 uses a larger modulus
cheaply). One script per figure in `src/`, deterministic and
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
| `universe_genesis.png` | The smallest universe's initial data, both faces: the weight-4 configuration A = {0,1,3,7} on μ₆₄ as lit positions on the ring, and its spectrum \|Â(r)\| over all 64 rows — zero-free (every row nonzero, exact integer criterion; min \|Â\| = 0.344). The universe's initial data is exactly this finite set. |
| `universe_film.png` | One universe, run beginning to end: A's descent under R159's fold, one panel per level k = 0..6 (domains 64 → 1), each panel the folded values plus the band-limited render (R261's convention as fixed in `src/universe.py`, D = 16; Bernstein's budget asserted per level), annotated with the (64,4) tower's remaining budget ACCESSIBLE(k) and ledger bits LEDGER(k): 19.28/0.00 → 15.65/3.63 → 11.92/7.36 → 8.37/10.91 → 5.13/14.15 → 2.32/16.96 → 0.00/19.28. The terminal value is 4 = t (the fold preserves the sum). |
| `atom_groundstate.png` | The crystal's own atom: the comb 1_{μ₈} ⊂ μ₆₄ — its 8 lit positions; its smooth rendered profile \|render\|² (band D = 16) whose 8 largest site values are exactly the comb sites (asserted); its exact spectrum, the dual comb — 8 discrete lines at the multiples of 8, height 8 (integer criterion). Re-asserted at n = 64 before drawing: \|supp f\|·\|supp f̂\| = 8·8 = 64 = n and Q = nB = 0 — both memberships of R119's banked intersection (the configurations playing both Gaussian-ground-state roles). A banked ground state with a smooth rendered cloud and a discrete native spectrum. |
| `atom_excited.png` | Excitation analogues (R50's dictionary supplies the family name; each drawn fact is a banked comb fact): the translated comb 1_{μ₈+1} (a coset — in R119's intersection, DS equality and Q = 0, same dual-comb spectrum) and the modulated combs χ_j·1_{μ₈}, j = 1, 4 (spectrum translated exactly: 8 lines at r ≡ j mod 8), each with rendered \|render\|² and exact spectrum; every DS product 8·8 = 64 = n. The drawn family is discrete and native (index j ∈ Z/8 stepping the spectral comb line by line) — NOT a 1/n² Rydberg ladder; no such claim is made or implied (the crystal's banked energy ladder is linear in B — R263's frame). |
| `fig17_two_spaces_one_matter.{svg,png}` | The same sixteen rendered points of μ₁₆ under two operators, with the numbers quoted from `experiments/ncg_wick_comb_out.txt` (builder 3708b2f, adjudicated R272) and nothing re-certified. Arc face: the Connes distance of D1 = S − I is the n-cycle path metric d₁(x,y) = min(\|x−y\|, n−\|x−y\|) exactly, at all 8 pairs. 2-adic face: the Connes distance of the shell operator D2 (diagonal in frequency, λ(r) = 2^{−v₂(r)} = 1/gcd(r,n)) is a function of v₂(x−y) alone, certified strictly decreasing 33.7221 > 13.4691 > 6.2781 > 2.9136 — an ultrametric, hence exactly a dendrogram, drawn as one with each merge height carrying its certified two-sided interval; 0 ultrametric violations of 3360 triples (interval-only audit 1120 certified satisfied / 0 violated / 2240 undecided, all of them exact ties decided by the proved unit-symmetry). Bridge: the 14 certified arc-order inversions of 28 comparable pairs — arc(0,8) = 8 maximal while d₂(0,8) is minimal, and d₂(0,1) = d₂(0,7) at arcs 1 ≠ 7, so arc-sorting is certifiably refuted. Insets: the exact rational kernel c(u)·256 = 171, −1, −5, −1, −21, −1, −5, −1, −85 with \|c(u)\| = (4^{v₂+1} − 1)/(3n²) off the diagonal, and the \|D1\| / \|D2\| sparsity contrast (two diagonals vs dense circulant — why one sup is an LP and the other is not); footer strip, the A.6 robustness run under λ(0) = 0. **The measured property is FAITHFULNESS, not discovery** — v₂ is an input to D2's spectrum, and the D1 control is part of the result. Rendered-side throughout: ℂ supplies the norm. |
| `fig18_pencil_film.{svg,png}` | γ = 0, the unique forgetful fold **on configurations**, at (16,4) over F₉₇. A filmstrip (as with `universe_film`, "film" here means a strip of frames, not an animation): all 1,820 weight-4 configurations of μ₁₆ in one fixed order, shaded by the size of their fold class under fold_γ = P_e + γ·P_o, at six of the pencil's 97 members — γ = 0 is a riot of colour, every other frame is uniformly singleton. The sweep beneath is exhaustive over all 97 γ and is drawn as **stems with no connecting line**: the collision structure is a point mass, so it has no derivative. Two tallies of the one collapse are drawn separately and never merged — 9,408 unordered colliding pairs (R266's figure) and 1,554 excess configurations, #cfg − #classes (R291's figure) — and the class-size profile that produces both is drawn beside them: sizes exactly 1, 4 and 16, with 28·1 + 168·4 + 70·16 = 1,820 and 168·C(4,2) + 70·C(16,2) = 9,408. The ambient panel is **flat on purpose**: dim ker(fold_γ) = n/2 = 8 at every one of the 97 γ, zero included (R291 D1), with every nonzero kernel basis vector in exactly one kernel (776 vectors, 0 exceptions) — so the uniqueness is a statement about CONFIGURATIONS and is false on words (R295 b). The mechanism panel draws the which-member bit as a support statement (the two branches 1/2 ± γ/(2x) differ by γ/x, zero at γ = 0 and nowhere else), and the orbit panel exhibits *why* zero: R291's equivariance makes the units act by γ ↦ ζ^c γ, so the 96 nonzero γ fall into 6 free orbits of 16 and **zero is the unique fixed point**. The injectivity theorem is machine-checked (`Proxigap/Domain/FoldGammaInjective.lean`). In-model, field-side throughout: no ℂ, no norm, no distance. |
| `universe_ledger.png` | The same (64,4) run's bookkeeping: ACCESSIBLE(k) + LEDGER(k) = log₂ C(64,4) = 19.2773 bits at all seven levels (R157's columns computed from the measured level sizes 635376, 51336, 3876, 330, 35, 5, 1 — exhaustive over the weight-4 ensemble), the constant drawn as the dashed line; per-level erased bits 3.63, 3.73, 3.55, 3.24, 2.81, 2.32 (sum = the whole book); terminal ACCESSIBLE = 0.0000 bits (complete erasure at n = 2⁶). The universe's conservation law, exact at every step. |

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
* **fig17, the drawn interval bands** — the certified two-sided intervals are
  narrower than a pixel (widths 1.72e−04 down to 9.17e−07), so the bands are
  drawn at minimum visible thickness with the true bounds and widths printed
  beside them. The dendrogram's leaf order is the bit-reversal of 0..15, which
  is what makes every 2-adic ball contiguous; the merge heights are the
  measured class distances, never a uniform ladder. The r = 0 convention is
  the transcript's primary one, λ(0) = 1/n (so v₂(0) := v₂(n) = 4 and the
  u = 0 kernel bar is the diagonal, drawn muted and not a distance class);
  the alternative λ(0) = 0 run is the footer strip.
* **comb_receiver, window** — the window is gauge_orbits' band {r < D} at
  D = 4, which contains r = 0; since every comb occupies r = 0, visibility
  is split on the figure into the DC row and non-DC rows.

## The smallest universe (figs 12–16) — scope, conventions, and the four debts

`universe_genesis` / `universe_film` / `atom_groundstate` / `atom_excited` /
`universe_ledger` form one demonstration suite: a single small crystal run
end-to-end, with the crystal's own banked atom as resident.  Shared
machinery and all conventions live in `src/universe.py`
(`cd src && python3 universe.py` re-runs the gates standalone).

**What this is and is not** (R263's banked frame — the caption law —
followed here).  Buildable today, and shown here, is **the crystal's own
atom in the crystal's own space**: banked objects at their banked grades,
nothing more.  **This is NOT a hydrogen simulation**, and no caption claims
otherwise.  The distance from this demo to "hydrogen in space" is exactly
**four named debts**, none of which is paid here — and they are not
independent (debt ii partially waits on debt i):

1. **3D space** — the crystal's geometry has no 3D. The 3D row is
   **neither open nor solved: R267 closed it by criterion (ii), scoped** —
   the in-model question "how many *spatial* dimensions does the substrate
   have" is NOT-POSABLE, because "spatial" presupposes distance and R91
   *proves* the finite place has none; the missing structure is an
   archimedean datum at the substrate (R44/R60.5). Two residues travel with
   every citation: discrete dimension notions **are** posable and banked and
   **none of them is 3**, and the one banked number that *is* 3 is R151's
   **face count** (angular / radial / boundary), whose promotion R41.2
   refuses. Nothing here supplies a 3 — **3 is a STAGE-2 INPUT (R265b),
   never a derivation.**
2. **The interaction layer** — a Coulomb term would live on the interaction
   layer, a named layer debt (R169), under R167's statics fence (a
   potential and a kernel, never a force); and the 1/r² exponent is the
   dimension minus one, so **this debt waits on debt 1** — without the 3
   there is no 2.
3. **The spectrum map** — no banked row produces a 1/n² Rydberg ladder,
   and none is claimed; the crystal's banked energy ladder is linear in B,
   and what fig 15 literally draws is the discrete modulation family
   (spectral combs indexed by j ∈ Z/8).
4. **The rendering map** — nothing here carries physical units; the
   rendering map to real-world quantities is missing.

Conventions (chosen deterministically, stated once):

* **the universe** — n = 64, t = 4 (t chosen so the full weight-t ensemble,
  C(64,4) = 635 376 configurations, is exhaustively enumerable for the
  ledger); initial configuration A = {0,1,3,7}, fig10's shifted-pair base
  set transplanted to n = 64, DFT zero-free (asserted).  n = 128 is not
  included: the ensemble tower at C(128,4) is not cheap at this protocol.
* **the fold** — R159 verbatim (`crystal.foldvec`), even domains only;
  the (64,4) tower runs k = 0..6, domains 64 → 1.
* **the render** — R261's continuity convention (band-limited ⟹ smooth):
  the low-band partial Fourier sum over signed frequencies
  S(m) = {s : −m/2 < s ≤ m/2, \|s\| < D}, D = 16 throughout the suite
  (wide enough to contain the atom's first spectral line pair s = ±8;
  for m ≤ 16 the band is the full Nyquist range and the render is the
  trigonometric interpolant; for real data the drawn render is the real
  part — cosine convention on the unpaired Nyquist row).  Every rendered
  profile is checked against Bernstein's budget max step ≤ 2π·s_max/m
  before drawing.
* **the book** — R157's columns as reproduced by R248: ACCESSIBLE(k) =
  log₂(#distinct folded objects of the uniform weight-4 ensemble at level
  k), LEDGER(k) = log₂ C(64,4) − ACCESSIBLE(k); level sizes are measured
  by exhaustive enumeration and cached in `src/cache/universe64.json`.
* **exact spectra** — 0/1 configurations' spectral supports are decided by
  R119's exact integer criterion (negacyclic reduction at 2-power n), no
  floats; modulated combs use the exact translation identity
  (χ_j·f)^ = f̂(·−j), re-checked numerically at 1e-9.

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
* fig17 (`fig17_two_spaces_one_matter.py`, three gates before drawing): the
  exact rational kernel re-derived from λ(r) = 1/gcd(r,n) by integer
  Ramanujan sums in exact `Fraction` arithmetic and matched against the
  transcript at all 9 values, plus the closed form |c(u)| =
  (4^{v₂+1} − 1)/(3n²) asserted off the diagonal; d₁ re-derived as
  min(u, n−u) from the operator identity and matched at all 8 pairs; the
  arc-order inversion count recomputed from the parsed class table (14 = 14
  of 28 comparable pairs) and the three certified strict separations
  re-checked. Everything else on the plate is quoted, not recomputed.
* fig18 (`fig18_pencil_film.py`, **eighteen gates**, all re-derived from the
  definitions in the script — nothing is parsed or hard-coded): 2·fold_0 of an
  indicator has image {0,1,2} (R266 a2); the exhaustive (16,4) sweep over all
  97 γ giving 9,408 pairs / 266 classes / 1,554 excess at zero and 0 pairs
  with 1,820 classes at every nonzero γ (R266 b, R291 D2); (16,6) giving
  92,568 pairs at zero and injectivity at four spot-checked γ; the class-size
  profile {1, 4, 16} reproducing both tallies; dim ker = n/2 at all 97 γ
  (R291 D1); the 776 kernel basis vectors each lying in exactly one kernel
  (R291 D2); the C1 equivariance on 3,200 arbitrary-word triples (R291 b);
  the unit action's unique fixed point and its 6 free orbits of 16; and the
  which-member bit erased at exactly one γ with the branches meeting at
  1/2 = 49 (R266 b3). *The equivariance gate earned its place by failing
  first*: the σ_c rotation is by c, not 2c, because the output index already
  carries the squaring — the gate caught the error before anything was drawn.
* smallest-universe suite (`universe.validate_banked()`, run by every one
  of figs 12–16 before rendering): banked numbers reproduced — R119's comb
  check extended to n = 64 (\|supp f\|·\|supp f̂\| = 8·8 = 64 = n exactly,
  and fig8's d·(16/d) = 16 at every d \| 16, exact integer criterion);
  comb and translated comb both in R119's intersection (DS equality AND
  Q = nB = 0); R170's banked tower totals log₂ C(8,4) = 6.1293 and
  log₂ C(16,8) = 13.6517 with terminal accessible 0 (as quoted and
  reproduced by R248); A's spectrum zero-free.  Per-figure: the (64,4)
  level sizes strictly decrease from C(64,4) to 1; the budget identity
  exact at every level; Bernstein's budget on every rendered profile; the
  atom's 8 largest rendered site values exactly the comb sites; every
  excited object's spectral lines at exactly r ≡ j (mod 8) with height 8
  and DS product 64.
