# A tomographer for the Crystalline verifier

**Status: instrumentation.** Companion to `notes/stark_crystallography_heatmap.md`. That
note photographed the FRI layers with full access to the prover's state; this one asks the
measurement-theoretic question: *what can the **verifier** reconstruct about the committed
object from the measurements it legitimately makes?* All claims are descriptive readings of
measured output. Nothing is banked; `corpus/` and `ROUTES.md` are untouched.

Vocabulary is taken from the two committed notes, with the sourced terms used precisely:
`notes/tomography_fold_inverse.md` (the probe is **deliberately incomplete tomography**;
the **fibres** are exactly the states the probe cannot distinguish) and
`notes/tomography_petz_scan.md` (an informationally complete measurement set is a
**quorum**; reconstruction methods are **linear inversion** and **maximum likelihood**;
recovery under a sparsity prior is compressed-sensing tomography).

## What was built

`rust/crystalline/src/tomography.rs` (zero external crates, no `unsafe`):

* **`VerifierView`** — the measurement record, containing exactly what a verifier sees and
  nothing more: the Merkle roots, the per-layer Diamantane syndromes, the Fiat–Shamir
  challenges it re-derives itself, the `2s` opened values per layer with their
  authentication outcomes, and the final layer in the clear. `observe(&proof)` replays the
  verifier's own algorithm; a unit test pins `observe(p).accepted == verify(p)` across five
  proof scenarios, including tampered paths and tampered values.
* **`quorum`** (a) — per layer: opened positions, coverage, the extra linear functionals the
  view holds, and the quorum deficit in bits.
* **`fold_agreement`** / **`pooled_agreement`** (b) — the fold-consistency agreement rate by
  linear inversion (observed relative frequency = the binomial MLE) with **exact
  Clopper–Pearson** intervals, implemented in pure `std` (Lanczos `ln_gamma`, Lentz
  continued fraction for the incomplete beta, bisection inverse) and unit-tested against
  closed forms and textbook values.
* **`spectral_probe`** and **`evidence`** (c) — the crystal-vs-melt likelihood ratio.
* **`incompleteness`** (d) — what the view provably cannot determine.

Supporting additions to `rust/crystalline/src/fri.rs` (additive only; no existing public API
changed): `fold_pair` is now public (the tomographer needs the prover's exact fold rule),
and `prove_with_layer_hook` is `prove` with a **simulated-adversary hook** that may rewrite
the vector a layer commits while the fold continues from the untouched layer — the degree of
freedom the query phase exists to police. A test pins `prove_with_layer_hook(cw, p, no-op)`
byte-for-byte against `prove(cw, p)`.

Drivers: `rust/crystalline/src/bin/tomograph.rs`, and the renderer
`experiments/stark_tomograph_film.py`.

## Reproduce

```bash
cd rust
cargo test --workspace          # 43 crystalline + 12 diamantane unit tests + 2 doctests
cargo clippy --workspace
cargo run --release -p crystalline --bin tomograph      # -> experiments/stark_tomograph_*
cd ../experiments
python3 stark_crystallography_heatmap.py                # the full film (prerequisite)
python3 stark_tomograph_film.py                         # the sparse film
```

Parameters: BabyBear and Goldilocks, `log n = 16`, rate `1/8`, `s = 32` queries, 95%
intervals, four prover scenarios — `honest`; `corrupt` (a codeword corrupted at `n/16`
positions, still folded faithfully); `splice25` and `splice02` (a faithful prover that
commits, at layer 6 only, a vector differing from the folded one on 25% / 2% of positions).

Outputs: `experiments/stark_tomograph_report.txt` (human-readable), plus
`stark_tomograph_{quorum,distance,spectral,evidence,incompleteness}.csv` and
`stark_tomograph_<field>_<scenario>_opened.csv`. Images:
`experiments/stark_tomograph_babybear_film.png` / `.svg` and
`experiments/stark_tomograph_goldilocks_film.png` / `.svg`.

## (a) The quorum grows down the tower

BabyBear, honest, `log n = 16`, `s = 32` (so `2s = 64` openings per layer):

| layer | m | opened | coverage | determined / m | deficit (bits) | quorum? |
|---|---|---|---|---|---|---|
| 0 | 65536 | 64 | 0.098% | 72/65536 | 2 023 289 | no |
| 3 | 8192 | 64 | 0.78% | 72/8192 | 250 964 | no |
| 6 | 1024 | 62 | 6.06% | 70/1024 | 29 485 | no |
| 9 | 128 | 52 | 40.6% | 60/128 | 2 102 | no |
| 10 | 64 | 46 | 71.9% | 54/64 | 309 | no |
| 11 | 32 | 30 | 93.8% | 32/32 | 0 | **yes** |
| 12 | 16 | 16 | 100% | 16/16 | 0 | **yes** |
| 13 | 8 | 8 | 100% | 8/8 | 0 | **yes (in the clear)** |

Tower total: **4 025 684 of 4 050 781 state bits undetermined — 0.62% determined.**

Two things are worth stating precisely. First, *the count of measurements is constant while
the state shrinks*: every layer is probed `2s` times, so coverage doubles per decimation
step until it saturates, and the view crosses from grossly incomplete to a quorum at
layer 11. Second, the openings are not the only functionals: each layer's **Diamantane
syndrome** is bound into the transcript, so the view holds `8` extra linear functionals of
every layer for free (counted in the table, capped at `m`). The Merkle root is *binding but
not revealing* — at most 256 bits about a layer worth `m log2 p`, and it is not counted.

## (b) The distance estimator, honest about s = 32

Per round the verifier samples the fold relation `s = 32` times. Honest run, every round:
agreement `32/32 = 1.0000`, exact 95% interval **[0.8911, 1.0000]** — i.e. from a perfect
sample of 32 the verifier can certify only `delta <= 0.109` disagreement *per round*.
Pooling all 13 rounds (416 checks) tightens this to **[0.9912, 1.0000]**, `delta <= 0.0088`.
That is the honest content of "32 queries": a rate-only soundness table says 96 bits, but
the *tomographic* statement the view supports on its own is a ~1% bound on per-position fold
disagreement.

The spliced provers show the estimator working as an estimator:

| scenario | round 5 | round 6 | pooled |
|---|---|---|---|
| `splice25` (25% of layer 6) | 26/32, agreement 0.8125, CI [0.6356, 0.9279], `delta_MLE` 0.1875 | 20/32, 0.6250, CI [0.4369, 0.7890], `delta_MLE` 0.3750 | 0.9567, CI [0.9325, 0.9742] |
| `splice02` (2% of layer 6) | 31/32, 0.9688, CI [0.8378, 0.9992] | 31/32, 0.9688, CI [0.8378, 0.9992] | 0.9952, CI [0.9827, 0.9994] |

The two affected rounds are exactly the fold *into* the spliced layer (rate ≈ `delta`) and
the fold *out of* it (rate ≈ `1 - (1 - delta)^2`); the measured MLEs 0.1875 and 0.3750 sit
inside their intervals around the constructed 0.25 and 0.4375. Every other round reads
1.0000. The estimator localizes the defect to a layer as well as measuring it.

## (c) Crystal vs melt, and where the discrimination actually lives

Scoring the view under **H_crystal** (faithful fold tower of a band-limited codeword: every
constraint holds with probability 1) against **H_melt** (committed values uniform in `F_p`:
each holds with probability `1/p`), each satisfied constraint is `log2 p` bits of evidence
and each violated one is decisive. The view contains three channels:

| scenario (BabyBear) | fold channel | terminal channel | spectral channel | total | verdict |
|---|---|---|---|---|---|
| honest | +12 857.3 bits (416/416) | +216.3 | +3 430.7 (111 probes) | **+16 504.3** | CRYSTAL (accept) |
| corrupt | **+12 857.3 bits (416/416)** | −inf | −inf | −inf | MELT (reject) |
| splice25 | −inf (18 failures) | +216.3 | −inf | −inf | MELT (reject) |
| splice02 | −inf (2 failures) | +216.3 | −inf | −inf | MELT (reject) |

Goldilocks is the same picture with `log2 p = 64`: honest total **+34 176.0 bits**.

Three readings, all descriptive:

1. **The fold channel is blind to distance.** A corrupted codeword folded *faithfully*
   passes 416 of 416 fold checks and contributes +12 857 bits *for* the crystal hypothesis.
   Fold consistency measures the prover's honesty in folding, not the committed word's
   distance to the code. What rejects the corrupted proof is the terminal channel (the final
   layer is not constant) and the spectral channel. Conversely the spliced provers commit a
   perfectly good final layer and are caught only by fold consistency (plus the spectral
   probe at the spliced layer). The two failure modes are detected by disjoint channels.
2. **The opened values alone carry no spectral information.** Measured, not asserted: the
   714 opened field elements of the honest run give a chi-square of **18.37** against
   uniform over 16 buckets (95% critical value 24.996 on 15 d.o.f.); the corrupted run gives
   **18.25**. At random positions an evaluation of a low-degree polynomial and an evaluation
   of a corrupted word are equidistributed — only *relations between* opened values
   discriminate. This is itself a tomographic statement: the informative observable is not
   the value but the constraint.
3. **The per-layer syndrome is a genuine spectral readout.** `syndrome[s-1] = sum_i v_i
   omega^{i s} = m * c_{(-s) mod m}`: the bound Diamantane syndrome *is* eight spectral
   coefficients at the top of each layer's frequency axis — exactly the region the heatmap
   note found extinct. A band-limited layer forces those entries to vanish, and they do:
   111 forced-zero probes across the tower, all satisfied for honest towers, broken for
   corrupted and spliced ones. (Layer 13's `s = 8` probe hits the DC coefficient of an
   8-point layer, which is not forced to vanish — hence 111 and not 112.) **Scope:**
   `fri::verify` binds these syndromes into the transcript but does **not** test them for
   vanishing. This is a statement about what the view *contains*, not a proposal about the
   protocol, and no soundness consequence is claimed.

## (d) What the tomographer cannot determine

The report prints its own blind spot per layer. At layer 0 (BabyBear, honest): 65 472 of
65 536 positions are never opened, leaving 65 464 free field coordinates = **2 023 289 bits**
the view does not fix, and **32 736 fold pairs `(x, -x)` with neither element opened**. For
such a pair the committed next layer pins at most one linear combination of the two values,
so a whole `p`-element **fibre** of states is consistent with everything the verifier saw —
the fibres are exactly the states this probe cannot distinguish. Tower totals: **4 025 684
free bits and 65 171 fibre-degenerate pairs**. A tomographer that printed only its estimates
would be misrepresenting a measurement that determines 0.62% of the object.

## Reading, in the program's vocabulary

The verifier is an **incomplete tomographer** whose measurement set is not a **quorum** at
the top of the tower and becomes one at the bottom. Coverage runs 0.098% → 100% as the fold
peels layers: the state halves each decimation step while the measurement budget stays at
`2s`, so tomographic completeness is bought by the *fold*, not by more queries. The bottom of
the tower is the one completely tomographed object — the final layer, sent in the clear and
tested for constancy, which is the terminal RS code's entire content. The program banked the
analogous statement for the plain fold at ROUTES §R138 item 1 — *the tower bottom is the
weight, exactly, and nothing else survives*; the terminal object there is a single conserved
number rather than a configuration. Crystalline's tower is the FRI `gamma`-fold rather than
the plain sum of halves and it stops at `2^log_blowup = 8` points rather than one, so the
correspondence is a structural rhyme and not the same theorem: what survives here is a
constant, i.e. one field element plus the assertion that the other seven agree with it.

The **distance CI** is the verifier's honest state estimate under **linear inversion**: a
point estimate from observed relative frequencies plus an exact interval that does not
pretend `s = 32` is large. The **likelihood ratio** is the same view read as **maximum
likelihood** between two hypotheses, and its decomposition shows that the crystal/melt
contrast the heatmap draws with full access survives into the verifier's restricted view —
but through the terminal and spectral channels, not the fold channel that a naive reading
would nominate.

**Scope.** Everything here is measured from the four scenarios listed, at these parameters,
with a *faithful-or-spliced* prover model. Nothing is claimed about adversaries not in that
model, about soundness, or about list sizes; the `-inf` entries are statements about the
stated two-hypothesis test, not probabilities of cheating.
