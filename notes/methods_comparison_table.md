# Methods comparison — properties, size, security bits, performance

*2026-07-23, orchestrator. Consolidates the JUDGED numbers of the two verification waves into
one set of comparison tables. Every cell traces to a corrected, judge-verified note:
`diamantane_prior_art_and_benchmark.md` (+ `bench_compressors_results.json`),
`fri_deployment_benchmark.md` (+ `fri_pricing_table.py`), `ethstark_absolute_bits.md`
(+ `ethstark_calibration.py`), `fri_das_repricing.md` (+ `fri_das_repricing.py`),
`circle_covered_strip_transfer.md`, `descent_e2_dial_attempt.md`, `rust/README.md`.
Tags: every number [MEASURED]/[COMPUTED] by a committed script or [VERIFIED src] unless
marked. Conditionality rail: all "(c) ours" soundness columns are list-size [THM] with the
soundness conversion gated on arithmetic self-averaging (no FRI-native shortcut —
`descent_e2_dial_attempt.md`).*

---

## T1. Properties matrix — sparse-set coders and sketches

| property | **Diamantane** | Golomb–Rice | Elias–Fano | range coder | zlib/xz/brotli (bitmap) | PinSketch / CPISync | IBLT / Graphene |
|---|---|---|---|---|---|---|---|
| guarantee | **deterministic lossless iff residual ≤ w** (clean failure above) | deterministic lossless | deterministic lossless | deterministic lossless | deterministic lossless | deterministic (PinSketch) / det. (CPISync) | probabilistic decode |
| size scales with | `2w·log₂p` — **flat in n** | ≈ entropy `log₂C(n,w)` | ≈ entropy + ε | ≈ entropy + ε | data-dependent | #differences, flat in universe | #differences |
| near-optimal for random sparse | no (4–16× over entropy) | **yes (~1% over)** | yes (~5%) | yes | no (~1.4×) | n/a (recon.) | n/a (recon.) |
| exploits coset structure (condensate) | **yes** (peel; narrowly ours, absent from DORS at source) | no | no | no | yes, better (byte-periodicity) | no | no |
| linear / homomorphic sketch | **yes** (syndrome is 𝔽_p-linear) | no | no | no | no | yes (XOR/syndrome) | yes (XOR) |
| set reconciliation | yes (syndrome of symmetric difference) | no | no | no | no | **yes (native)** | yes |
| identity with a prover primitive | **yes — syndrome = FRI per-layer emission (Crystalline)** | no | no | no | no | no | no |
| worst-case adversarial input | same bound (deterministic) | same | same | same | can inflate | same (PinSketch) | can fail to peel |

The honest headline (judged): Diamantane's mechanism is PinSketch on μ_n; it is not a
competitive compressor. Its distinctions are the domain-specific condensate peel and the
prover identity. [ledger #1, #5, #13]

## T2. Size — random sparse supports (bits; README grid; [MEASURED])

| field | log n | w | **Diamantane** | entropy `log₂C(n,w)` | Golomb–Rice | Elias–Fano | range | best GP | Diam ÷ entropy |
|---|---|---|---|---|---|---|---|---|---|
| Goldilocks | 10 | 8 | 1032 | 65 | **66** | 70 | 96 | 120 | 15.96× |
| Goldilocks | 16 | 64 | 8200 | 728 | **737** | 767 | 760 | 1000 | 11.26× |
| Goldilocks | 20 | 64 | 8200 | 984 | **993** | 1023 | 1216 | 1248 | 8.33× |
| Goldilocks | 20 | 128 | 16392 | 1844 | **1864** | 1919 | 1984 | 2216 | 8.89× |
| BabyBear | 16 | 64 | 3976 | 728 | **737** | 767 | 760 | 1000 | 5.46× |
| BabyBear | 20 | 128 | 7944 | 1844 | **1864** | 1919 | 1984 | 2216 | 4.31× |

Flat-in-n beats Golomb only at `n/w ≈ 2^62`–`2^128` — never practical. [ledger #9, #12]

## T3. Size — structured (condensate) workloads (bits, Goldilocks; [MEASURED])

| workload | weight | **Diamantane** | Golomb–Rice | range | best general-purpose |
|---|---|---|---|---|---|
| 2 full cosets + 10 gas (n=2¹⁶) | 16394 | **8200** | 57352 | 53216 | **448** (brotli/bitmap) |
| 4 full cosets + 20 gas (n=2¹⁶) | 32788 | **8200** | 65532 | 65568 | **672** (zlib/bitmap) |
| 2 full cosets + 8 gas (n=2¹⁴) | 4104 | **4104** | 14343 | 13336 | **344** (zlib/bitmap) |

Two-sided: the peel beats structure-blind sparse coders 3.2–24.7×; general-purpose
compressors beat Diamantane ~6–18× per row (cosets = byte-periodic bitmaps). [ledger #10]

## T4. Performance — encode/decode, ms ([MEASURED], release)

| log n | w | Diam enc | **Diam dec** | Golomb enc/dec | Elias–Fano enc/dec | brotli enc/dec |
|---|---|---|---|---|---|---|
| 10 | 8 | 0.008 | 0.066 | 0.007 / 0.015 | 0.007 / 0.016 | 0.67 / 0.005 |
| 16 | 64 | 0.834 | 25.6 | 0.058 / 0.157 | 0.062 / 0.167 | 21.1 / 0.011 |
| 20 | 64 | 2.22 | **395.8** | 0.068 / 0.228 | 0.073 / 0.223 | 25.0 / 0.083 |
| 20 | 128 | 5.07 | **792.5** | 0.126 / 0.420 | 0.140 / 0.429 | 45.0 / 0.067 |

Decode is `O(n·w)` root-finding: ~100–1900× slower than Golomb/EF at n=2²⁰ (reference
implementation; NTT multipoint evaluation would cut this). [ledger #11]

## T5. Security bits — FRI query pricing at the three radii ([MEASURED] `fri_pricing_table.py`)

Bits per query at rate ρ (n=2^20): (a) Johnson = proven today; (b) capacity = what deployed
systems assume (conjecture, disproved at boundary); (c) ours = covered strip, **list-size
[THM], soundness gated on self-averaging**.

| ρ | (a) proven b/q | (b) conjectured b/q | (b)/(a) | (c) ours @Goldilocks | (c) @61-bit | recovery of the gap |
|---|---|---|---|---|---|---|
| 1/2 | 0.500 | 1.000 | 2.00 | 0.591 | 0.573 | ~18% |
| 1/4 | 1.000 | 2.000 | 2.00 | 1.272 | 1.244 | ~24–27% |
| 1/8 | 1.500 | 3.000 | 2.00 | 1.791 | 1.751 | ~19% |
| 1/16 | 2.000 | 4.000 | 2.00 | 2.142 | 2.092 | ~5–7% |

Per deployed system (query term, at each system's actual (ρ, s, ζ)):

| system | field (bits) | ρ | s | (a) proven | (b) conj | (c) ours | strip |
|---|---|---|---|---|---|---|---|
| ethSTARK conj | 61 | 1/4 | 41 | 61 | 102 | 71 | (0.172, 0.250) |
| ethSTARK proven | 61 | 1/4 | 104 | 124 | 228 | **149** | (0.172, 0.250) |
| Plonky3-Goldilocks | 64 | 1/2 | 100 | 66 | 116 | 75 | (0.164, 0.207) |
| RISC Zero | 31 | 1/4 | 50 | 50 | 100 | **EMPTY** | γ*=0.34 > γ_J=0.25 |
| SP1 Turbo / Plonky3-BB | 31 | 1/2 | 100 | 66 | 116 | **EMPTY** | γ*≈0.34 > 0.21 |
| Stwo (M31 circle) | 31 (62 twisted) | 1/2 | 96 | 48 | 96 | (0.169, 0.207)† | deployed code, same footing as Goldilocks |

† 62-bit f=2 reading, judge-confirmed. The x-line↔RS transport is now DONE and judge-reviewed
(`xline_rs_transport_audit.md`, `judge_xline_transport.md`): the deployed Stwo two-sided/Chebyshev
code inherits the covered-strip Λ₀ list budget exactly (`z^d` isometry onto literal RS at dim
K=2d+1; twin-coset = union of full μ_{d₀}-cosets, Experiment D verified), so this is a
**Goldilocks-equivalent worst-case list-size budget** on the *deployed* code — conditional only on
the shared self-averaging soundness gate. Residual (`twin_coset_rigidity.md`, judge-reviewed): the
twin-coset Λ₀ *upper bound* is strongly evidenced ([THM] fold-descent + exhaustive in-strip numerics
incl. p=127) but the per-rung base case is OPEN (coupling-elimination route refuted); the Λ₀ *count*
is [THM].

## T6. ethSTARK in its own units ([MEASURED] `ethstark_calibration.py`; gate: eq. 10 reproduces published 79/104/140 to <0.15 bit)

| target λ | published proven s | **s with our δ*** | queries saved | bits at published s |
|---|---|---|---|---|
| 80 | 79 | **57** | −22 (28%) | +26 |
| 100 | 104 | **74** | −30 (29%) | +37 (realizes +21 at e=3 vs their commit ceiling 122) |
| 128 | 140 | **97** | −43 (31%) | +52 |

Per-query 0.778 → 1.189 bits (δ*=0.561 vs δ_J=0.417 at n=2²²). All conditional on
self-averaging — prices what the conjecture would buy; ethSTARK is not called insecure.

## T7. DAS — radii and the short-codeword geometry ([MEASURED] `fri_das_repricing.py`)

| construction | codeword n | 31-bit strip (ρ=1/2) | note |
|---|---|---|---|
| PeerDAS/EIP-7594 (deployed, 1D, KZG) | 2¹³ | **EMPTY** | soundness = KZG binding + erasure; off the FRI axis |
| EIP-4844 blob at ρ=1/4 | 2¹⁴ | thin (width 0.0073) | edge of ceiling n_max=2¹⁴ |
| future 2D-danksharding **column** (k=256) | 2⁹ | **NONEMPTY: δ*=0.338 vs δ_J=0.293 (+15.5%)** | design rule: short codewords buy 31-bit fields a proved strip |
| FRI-DAS (FRIDA line) unique→Johnson | — | — | proven 17–54% fewer samples (2026/1055, at Johnson) |

Ceiling: 31-bit strip nonempty iff `n ≤ 2^⌊2·log₂p·(√ρ−ρ)−1⌋` (peaks at ρ=1/4: n_max=2¹⁴).

## T8. Crystalline reference prover (context only; `rust/README.md`, [MEASURED])

| field | log n | prove | verify | proof size | vs STIR/FRI @128b, deg 2²⁶, ρ=1/4 |
|---|---|---|---|---|---|
| Goldilocks | 16 / 20 | 221 ms / 3.71 s | 6.7 / 10.1 ms | 274 / 428 KB | STIR 114 KiB vs FRI 211 KiB [VERIFIED src 2024/390] |
| BabyBear | 16 / 20 | 171 ms / 2.78 s | 6.2 / 9.9 ms | 274 / 428 KB | (Crystalline is a readable reference, not a competitor) |

---

## Reading the whole table set

1. **As a compressor, Diamantane loses everywhere it should** (T2, T4) and wins only where its
   structure-awareness or linearity is the point (T3 vs sparse coders; T1 properties). Its real
   role is T1's last row: the prover identity.
2. **As soundness mathematics, the covered strip is the only proved radius between Johnson and
   capacity** (T5), worth ~30% of ethSTARK's proven queries in their own formula (T6) — gated
   on self-averaging, with no FRI-native shortcut (descent negative).
3. **The field/geometry pattern is uniform across T5–T7**: the strip exists where
   `log₂(field budget)` is large relative to `log₂ n` — big base fields (Goldilocks/ethSTARK),
   the twisted 62-bit circle budget, or short DAS codewords; it is empty exactly where the
   industry's 31-bit long-domain systems live. One inequality, `γ* < γ_J`, prices every row.
