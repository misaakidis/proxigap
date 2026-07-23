# JUDGE — Diamantane prior-art fence + measured benchmark

*2026-07-23. Adversarial judge (independent of the note's author). Target:
`notes/diamantane_prior_art_and_benchmark.md`, `experiments/bench_compressors.py`,
`experiments/bench_compressors_results.json`, `rust/diamantane/src/bin/bench_harness.rs`,
`rust/README.md`, `rust/diamantane/src/compress.rs`. Charge: hunt overclaim AND
overcorrection, ruthless in both directions. Re-computation log at the end.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

The note's spine is correct and now **strengthened**: I verified the prior-art fence *at
source* (the author only had Wikipedia-level), confirmed the systematic-absence lemma by
direct computation, reproduced every headline size/time/crossover number, and re-ran the
full benchmark (0 size diffs, all round-trips pass). The three "ours vs classical"
adjudications (condensate = PARTIAL; melting-curve-as-compressor-boundary = classical, the
past-Johnson `Λ_max` = ours-but-not-exercised; Crystalline-identity = ANALOGY) are each
defensible and are **not** overcorrections — the note lands on PARTIAL where PARTIAL is
right, and does not concede the composition away to "fully classical."

The corrections are concentrated in **§3.2 (structured-workload prose)**, where two
quantitative claims are wrong **in the harsh direction** — an irony for a section whose whole
job is a "no-spin measured benchmark." Plus a scatter of minor internal inconsistencies. None
touch the verdict or any prior-art / ours-vs-classical adjudication.

---

## FINDINGS

### F1 — MAJOR — §3.2 "6–13× worse than even the raw `n`-bit bitmap" is FALSE
The note: the structure-blind sparse coders "blow up to 13k–98k bits — **6–13× worse than
even the raw `n`-bit bitmap**." Checked against the note's own JSON (exact ratios in the log
below): the raw bitmap is `n` bits (65536 or 16384), and the sparse coders land at
**0.81×–1.50× the bitmap** — i.e. *at* the bitmap, not `6–13×` above it. Golomb-Rice and the
range coder are mostly *below* the bitmap (0.81–1.00×); only Elias–Fano at 4full+20gas reaches
1.50×. The "6–13×" overstates by roughly an order of magnitude. (It looks like a garbled copy
of the sparse/**Diamantane** ratio — 6.5–12× for Goldilocks — mislabeled as "vs the bitmap,"
then restated in the next clause as "7–16× worse than Diamantane.")
**Fix:** "the sparse coders fail to compress the structured set at all — landing at
**0.81×–1.50× the raw `n`-bit bitmap** (Golomb/range mostly below it, Elias–Fano up to 1.5×),
i.e. no better than storing the bitmap, and **3.2×–24.7× larger than Diamantane** (Goldilocks
6.5–12×, BabyBear 13–25×)." The point survives intact and is actually cleaner.

### F2 — MINOR — §3.2/§4 "12–24×" (general-purpose beats Diamantane) is wrong on both ends
Per-row `Diamantane ÷ best-general-purpose`: 18.3, 12.2, 11.9 (Goldilocks); 8.9, 5.9, 5.8
(BabyBear). The true range is **5.8×–18.3×**, not "12–24×." The `24×` is not realized by any
single row — it comes from a **cross-row mix** (`8200 ÷ 344 = 23.8×`, but the `344`-bit best-GP
belongs to the `n=2¹⁴` row where Diamantane is `4104`, not `8200`). The low end should be ~6×
(BabyBear rows), not 12×. Same harsh direction as F1.
**Fix:** "beaten **~6×–18×** by general-purpose compressors (Goldilocks 12×–18×, BabyBear
6×–9×)." Also §3.2's "(344–672 bits vs 8200)" mixes the `n=2¹⁴` best-GP (344, vs Diamantane
4104) with the `n=2¹⁶` Diamantane (8200) — quote per-row.

### F3 — MINOR — internal inconsistency in the decode-slowdown range
§0 verdict says the decoder is "**100×–1000× slower**"; §3.3 and §4 say "**100×–1800×**." Pick
one. Measured maximum is `792.5 ms ÷ 0.420 ms = 1887×` (Goldilocks `n=2²⁰`, `w=128`, vs Golomb
decode) — so both "1000×" and "1800×" understate it; the honest figure is **~100×–1900×**
(and "loses on both axes vs the sparse winners" is fair: Diamantane encode is also ~30× slower
than Golomb/EF encode at `n=2²⁰`).

### F4 — MINOR — reproducibility test-count undercounts (contradicts the README it cites)
The note's §Reproducibility and tag #14 say `cargo test --workspace` passes "**12 unit + 2
doctests**." Measured this session: **10 (crystalline) + 12 (diamantane) = 22 unit tests + 2
doctests = 24 total.** "12" is the diamantane-only count; it drops the 10 crystalline tests and
contradicts `rust/README.md`'s own "22 unit tests + 2 doctests." Fix to "22 unit + 2 doctests."

### F5 — MINOR — candidate (i): the "coset-invariance any syndrome sketch has by construction" justification is imprecise (verdict PARTIAL is right — indeed reinforced)
Now that I have DRS *at source* (arXiv cs/0602007): the sketch's genericity is the **code-offset
/ `x mod C`** coset-invariance — `SS(w)=syn(x_w)` reveals only the coset of the input under the
*code* `C`. That is universal to any linear sketch and is what the note means by "by
construction." But the **condensate** peels a *different* object: full **multiplicative-subgroup
cosets** `ω^b·μ_{n/8}`, which are `C`-codewords **only because of the smooth 2-power structure of
`μ_n`** (needs `8 | n` and the window `2w < d0 = n/8`). This is domain-specific and has **no
analogue in standard primitive BCH on `F_{2^m}^×`** — that evaluation group has *odd* order
`2^m − 1`, so it has no index-8 subgroup and no "full-coset invisibility" at all. So the
sentence "coset-invariance any syndrome sketch has by construction" conflates the trivial
code-coset-invariance (in DRS) with the systematic-absence fact (not in DRS, requires `μ_n`).
The *vanishing character sum* itself is classical (orthogonality, 1800s), so "mechanism
classical" holds and **PARTIAL is the correct verdict** — but the composition is a touch more
"ours" than the prose lets on, not less. **This is the opposite of an overcorrection.**
**Fix:** replace "the coset-invariance any syndrome sketch has by construction" with "a
codeword-invisibility that is generic for *linear* sketches, applied here to the *specific*
`C`-codewords that the smooth 2-power domain supplies — the full `μ_{n/8}`-cosets, which vanish
in the `2w<d0` window by character orthogonality (systematic absence). Standard primitive BCH on
`F_{2^m}^×` has no such object; the choice is domain-specific and is the narrowly-ours part."

### F6 — NIT — `Λ₀ = C(8,4) = 70` is decorative, not "accounting"
§2(i) and the artifact docs (`compress.rs:38`, README) attach `Λ₀ = C(8,4) = 70` to the
condensate byte. The byte is a plain 8-bit mask over 8 blocks — **256** states, and `70` (the
count of exactly-4-full-block configurations) is **never computed** anywhere in `compress.rs`.
It is crystallographic vocabulary on a bitmask — which *supports* the note's own thesis. If
anything the note could say so; harmless as is.

---

## WHAT I CONFIRMED (bidirectional — the note is right here)

- **Prior-art fence, now AT SOURCE (upgrade over the note's Wikipedia-level tag #1).** Extracted
  arXiv cs/0602007 (Dodis–Ostrovsky–Reyzin–Smith): *"the syndrome construction says that
  `SS(w) = syn(xw)`. This is an `(n−k)`-bit quantity."* verbatim — Diamantane's exact
  mechanism. The word **"coset" appears exactly once in the entire paper, in a bibliography
  entry** ([CZ04]); DRS contain **no two-fluid decomposition and no full-subgroup-coset
  side-channel.** This *confirms* candidate (i) PARTIAL: the peel is genuinely absent from
  PinSketch. Tag #1 can be promoted from "[VERIFIED: Wikipedia]" to "[VERIFIED source: DORS
  arXiv cs/0602007 §6, `SS(w)=syn(x_w)`]."
- **Systematic-absence lemma — verified by direct computation.** Summed `S_s` over full
  `μ_{n/8}`-cosets for `n∈{64,256,1024}`, `b∈{0,3,7}`, all `s`: **0 mismatches** with the
  prediction `S_s = 0 ⟺ d0 ∤ s`. The note's skeptic derivation is exactly right.
- **Crossover arithmetic.** `2w·log₂p = w·log₂(n/w) ⟹ n/w = p²`: Goldilocks `p≈2⁶⁴ ⟹ 2¹²⁸`,
  BabyBear `p≈2³¹ ⟹ 2⁶²` (log₂p=30.9998 ⟹ 61.9996). Note's "never practical" is correct.
- **Sizes.** Diamantane `2w·log₂p + 8` reproduces every table entry (1032…16392, 504…7944).
  Diam÷entropy and Diam÷Golomb ratios match the §3.1 table to the stated precision.
- **Baseline integrity (not a flattering/buggy baseline).** Golomb–Rice uses the optimal Rice
  parameter (min over `k∈[0,34)`, analytic bits match the real encoder), is round-trip verified,
  and sits within **1–2% of the `log₂C(n,w)` entropy floor** — a legitimately strong baseline,
  so it neither flatters nor unfairly damns Diamantane.
- **Artifact reproducibility.** `cargo test --workspace` → 24 pass; `diamantane-demo`
  reproduces the README grid exactly (1032…8200; decode 404 ms / 806 ms at `n=2²⁰`). Re-ran
  `bench_compressors.py` against the committed harness data: **0 size diffs**, every coder
  round-trips. The committed JSON is faithful.
- **Melting-curve-as-compressor-boundary = classical (candidate ii).** `compress.rs` fails with
  `AboveMeltingCurve` exactly when `residual.len() > w` — the unique-decoding budget from `2w`
  syndromes. No list-decoding, no `Λ_max`, nothing past Johnson is invoked (`Λ₀=70` is a doc
  comment). The artifact operates *at* the unique-decoding radius. The note's adjudication holds.
- **Not a strawman (candidate iii / §2c).** The note judges Diamantane against the corpus's own
  honest scope: HANDOFF §1 ("everything physical is ANALOGY… not the contribution") and
  README's honest-scope + head-to-head (which compares only to analytic optima `log₂C` and the
  valued optimum, never claiming to beat Golomb/brotli). The note explicitly says "present it as
  such — never as a competitive compressor," consistent with `mdl_two_part_reading.md`. The
  "wearing crystallographic vocabulary" barb targets the real mechanism-vs-vocabulary gap
  (`compress.rs` literally names BCH syndrome coding "systematic-absence lemma / condensate /
  melting curve"), which is the PUN GUARD's own concern — not a fabricated overclaim.

---

## RE-COMPUTATION LOG

```
[at source] arXiv cs/0602007 (DORS fuzzy extractors), pypdf text extract:
  "the syndrome construction says that SS(w) = syn(xw). This is an (n−k)-bit quantity."  ✓
  token 'coset': 1 hit (bibliography [CZ04]); 'two-fluid'/'condensate'/full-subgroup: 0 hits ✓
  => PinSketch = Diamantane mechanism CONFIRMED; peel/condensate ABSENT from DORS CONFIRMED.

[compute] systematic absence: sum over full μ_{n/8}-coset of ω^{i·s}, n∈{64,256,1024}, b∈{0,3,7}:
  mismatches vs (S_s==0 ⟺ d0∤s) = 0 / 0 / 0                                              ✓

[compute] crossover n/w = p²:  Goldilocks 2·log2p=128 → 2^128 ; BabyBear 2·30.9998=61.9996 → 2^62 ✓

[compute] size 2w·bits+8: (8,64)→1032 (64,64)→8200 (128,64)→16392 (8,31)→504 (64,31)→3976 (128,31)→7944 ✓
[compute] Diam÷entropy / Diam÷Golomb: 15.96/15.64, 13.92/13.62, 11.26/11.13, 8.33/8.26, 8.89/8.79 (Goldi)
                                       7.79/7.64, 5.46/5.39, 4.04/4.00, 4.31/4.26 (Baby)             ✓

[measure] decode slowdown vs Golomb (n=2^20): w=64 → 395.8/0.228 = 1736× ; w=128 → 792.5/0.420 = 1887×
          => §0 "1000×" and body "1800×" both understate; true ≈ 100×–1900×.        [F3]

[measure, from committed JSON] structured rows, sparse-coder ÷ raw-bitmap and Diam÷best-GP:
  Goldi 2full+10gas n=2^16: gol/ef/rng ÷bmap = 0.88/1.00/0.81 ; Diam÷bestGP = 18.3× (brotli 448)
  Goldi 4full+20gas n=2^16: 1.00/1.50/1.00 ; Diam÷bestGP = 12.2× (zlib 672)
  Goldi 2full+8gas  n=2^14: 0.88/1.00/0.81 ; Diam÷bestGP = 11.9× (zlib 344)
  Baby  2full+10gas        : 0.88/1.00/0.81 ; Diam÷bestGP =  8.9×
  Baby  4full+20gas        : 1.00/1.50/1.00 ; Diam÷bestGP =  5.9×
  Baby  2full+8gas         : 0.88/1.00/0.81 ; Diam÷bestGP =  5.8×
  sparse÷bmap ∈ [0.81, 1.50]  => "6–13× worse than the raw bitmap" FALSE.            [F1]
  Diam÷bestGP ∈ [5.8, 18.3]   => "12–24×" wrong both ends; 24× is a cross-row mix.   [F2]
  sparse÷Diam ∈ [3.2, 24.7] (Goldi 6.5–12×, Baby 13–25×).

[reproduce] cargo test --workspace: 10 (crystalline) + 12 (diamantane) unit + 2 doctests = 24
            => note's "12 unit + 2 doctests" undercounts; README's "22 unit" is right. [F4]
[reproduce] diamantane-demo grid == README grid (1032…8200; dec 404ms/806ms @ n=2^20).          ✓
[reproduce] bench_compressors.py re-run vs committed results JSON: 0 size diffs; all roundtrip.  ✓
```

**Net.** Central claims sound and now source-verified; fix F1/F2 (harsh-direction misreads of
the structured benchmark), reconcile F3, correct F4, sharpen F5's one sentence. Verdict:
**SOUND-WITH-CORRECTIONS.**
