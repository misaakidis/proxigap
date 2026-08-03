# Diamantane & Crystalline — reference implementations

Rust reference code for the two artifacts of
**"Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth
domains."**

* **`diamantane/`** — §9.1, the compressor: a sparse subset `M ⊂ μ_n` of the smooth
  multiplicative domain is mapped to its **syndrome** `E_w(M)` plus a one-byte
  **condensate index**, and recovered by classical syndrome decoding.
* **`crystalline/`** — §9.2, the STARK: a FRI-style low-degree prover/verifier over the
  same domain, depending on `diamantane`.

The canonical relation between them (paper-ready):

> **Crystalline is Diamantane iterated along the canonical renormalization flow, together
> with challenges and commitment.**

The shared guarantee is read twice: **statically it is losslessness** (Diamantane),
**interactively it is soundness** (Crystalline).

Everything is generic over a `Field` trait and runs over two fields:

| field | `p` | bits | two-adicity | note |
|---|---|---|---|---|
| **Goldilocks** | `2^64 − 2^32 + 1` | 64 | 32 | native on 64-bit CPUs |
| **BabyBear** | `2^31 − 2^27 + 1` | 31 | 27 | 31-bit STARK field; good on 32-bit CPUs / 4-lane SIMD |

**Zero external crates.** Field arithmetic, the NTT, SHA-256, Merkle trees, and the
Fiat–Shamir transcript are all pure `std`. No `unsafe`.

```
cargo test --workspace          # 62 unit tests + 2 doctests
cargo clippy --workspace        # clean
cargo run --release -p diamantane  --bin diamantane-demo
cargo run --release -p crystalline --bin crystalline-demo
cargo run --release -p crystalline --bin heatmap   # layer spectra -> ../experiments/stark_heatmap_*.csv
```

The `heatmap` binary is instrumentation only: it replays the prover's decimation tower via
`crystalline::fri::layer_tower` and dumps each layer's NTT spectrum (per frequency and per
`v_2(r)` shell) for an honest, a corrupted, and a condensate-coset codeword; see
`notes/stark_crystallography_heatmap.md` and `experiments/stark_crystallography_heatmap.py`.

```
cargo run --release -p crystalline --bin tomograph  # verifier tomography -> ../experiments/stark_tomograph_*
```

The `tomograph` binary is the measurement-theoretic companion: it builds a
`crystalline::tomography::VerifierView` — exactly what a verifier observes and nothing more —
and reports the quorum deficit per layer, the fold-agreement estimate with exact
Clopper–Pearson intervals, a crystal-vs-melt likelihood ratio, and the view's stated
incompleteness; see `notes/stark_tomographer.md`.

```
cargo run --release -p crystalline --bin cmb        # the observer's sky -> ../experiments/stark_cmb_*
```

The `cmb` binary renders the tower from inside: with time = depth, the layers are radial
shells on the tree, its boundary-at-infinity is the sky, and the Haar decomposition by scale
(`crystalline::haar` — the corpus fold is exactly a Haar scaling step) is the tree's angular
power spectrum, one factor-2 redshift per fold; see `notes/stark_cmb.md`. It also dumps the
**fall**: the same sky at every depth of the tower, whose film and waterfall are rendered by
`experiments/stark_cmb_fall.py` — see `notes/stark_cmb_fall.md`.

---

## Diamantane: the melting curve

Diamantane splits `M` into a **two-fluid** decomposition:

* **condensate** — the completely occupied blocks (full cosets of `μ_{d0}`, `d0 = n/8`).
  By the **systematic-absence lemma** (crystallographic extinction / character
  orthogonality), a full block contributes `0` to every power sum `S_s` with `d0 ∤ s`, so
  for a syndrome window `2w < d0` it is *invisible* to the syndrome. It is recorded
  separately in one byte — a bitmask over the `B = n/d0 = 8` blocks (the phase-edge block
  count of the covered cells, `Λ₀ = C(8,4) = 70`).
* **residual (gas)** — everything else, block-free, syndrome-coded as
  `E_w(M) = (S_1, …, S_{2w})`, `S_s = Σ_{i∈M} (ω^i)^s`.

Decompression is **classical syndrome decoding**: Berlekamp–Massey recovers the
error-locator polynomial from the `2w` syndromes, its roots on `μ_n` are the residual
support, and the condensate blocks are re-added from the index byte. A self-check
recomputes the syndrome from the recovered support.

**The melting-curve condition (implemented).** With `2w` syndromes, Berlekamp–Massey
uniquely recovers up to `w` residual locations. Decompression is therefore unique and
lossless exactly when

```
    residual weight  ≤  w        (the unique-decoding budget)
```

This is the boundary the paper calls the **melting curve**: *above* it the block-free
residual is within budget and decoding is unique; *below* it (a residual denser than the
budget — the frozen/over-occupied regime) `compress` fails cleanly with
`DiamantaneError::AboveMeltingCurve`. The condensate peel additionally requires
`2w < d0 = n/8` so full blocks are syndrome-invisible.

### Head-to-head size (measured)

`cargo run --release -p diamantane --bin diamantane-demo`. Compressed size counts the `2w`
syndrome field elements plus the one condensate byte; `n, w` are shared protocol
parameters and are not counted. Baselines: **(b)** `log₂ C(n,w)` = the position-only
combinatorial optimum (`nH(μ)`); **(c)** `w·(log₂ p + log₂(n/w))` = the sparse-vector
optimum when each site also carries a field value.

**Goldilocks (`p` = 64 bits):**

| log n | w | compressed (bits) | (b) log₂C(n,w) | (c) valued opt | vs (b) | vs (c) |
|---|---|---|---|---|---|---|
| 10 | 8 | 1032 | 64.7 | 568.0 | 15.96× | 1.82× |
| 12 | 16 | 2056 | 147.7 | 1152.0 | 13.92× | 1.78× |
| 14 | 32 | 4104 | 330.3 | 2336.0 | 12.43× | 1.76× |
| 16 | 64 | 8200 | 728.0 | 4736.0 | 11.26× | 1.73× |
| 20 | 64 | 8200 | 984.0 | 4992.0 | 8.33× | 1.64× |
| 20 | 128 | 16392 | 1843.8 | 9856.0 | 8.89× | 1.66× |

**BabyBear (`p` = 31 bits):**

| log n | w | compressed (bits) | (b) log₂C(n,w) | (c) valued opt | vs (b) | vs (c) |
|---|---|---|---|---|---|---|
| 10 | 8 | 504 | 64.7 | 303.3 | 7.79× | 1.66× |
| 16 | 64 | 3976 | 728.0 | 2618.0 | 5.46× | 1.52× |
| 20 | 64 | 3976 | 984.0 | 2874.0 | 4.04× | 1.38× |
| 20 | 128 | 7944 | 1843.8 | 5620.1 | 4.31× | 1.41× |

**Reading.** Against the *valued* source (c) — the fair comparison, since a syndrome
coordinate is a full field element — Diamantane is within **1.4×–1.8×** of optimal, and
the overhead shrinks as the domain grows. The larger ratio against the *position-only*
optimum (b) is exactly the paper's `≈ log n / 2H` overhead: storing `2w` field elements
costs `2w·log₂ p` bits where the position entropy is only `≈ 2w·H`. BabyBear halves the
absolute size because its field element is half as wide.

### Compress/decompress timing (measured, `--release`)

| field | log n | w | compress | decompress |
|---|---|---|---|---|
| Goldilocks | 16 | 64 | 0.74 ms | 27.7 ms |
| Goldilocks | 20 | 64 | 2.1 ms | 431 ms |
| Goldilocks | 20 | 128 | 4.4 ms | 876 ms |
| BabyBear | 16 | 64 | 0.55 ms | 25.5 ms |
| BabyBear | 20 | 64 | 2.0 ms | 398 ms |
| BabyBear | 20 | 128 | 4.0 ms | 831 ms |

Decompression is dominated by the `O(n·w)` root-finding sweep over the whole domain (a
readable reference choice; a production coder would use an NTT-based multipoint
evaluation). 64-bit Goldilocks runs ~5–10% slower than 31-bit BabyBear here.

---

## Crystalline: Diamantane along the renormalization flow

Crystalline commits to a codeword on `μ_n` (default rate **1/8**) with a Merkle tree, then
folds `μ_n → μ_{n/2} → …` by repeated **decimation steps** — one committed **layer** each —
with per-**round** Fiat–Shamir challenges `γ_i` drawn from a SHA-256 transcript that binds
every layer's Merkle root **and a Diamantane syndrome emitted per layer**. A query phase
opens `s` positions with Merkle authentication paths and checks fold consistency
`g(x²) = f_e(x²) + γ f_o(x²)` down the tower; the final layer (degree `< 1`, i.e. constant)
is sent in the clear.

The **fold** is the even/odd map `f(x) = f_e(x²) + x f_o(x²)`; a **decimation step** is one
application `μ_m → μ_{m/2}`; a **layer** is the committed object at each level; a **round**
is one challenge/commit step. (Canon terms, Amendment 6 — "rung" retired.)

### Setup-time defect inspection

Following the security lessons note, `Params`/`prove` run a **field defect inspection**
(`inspect_field` / `SetupError::ExceptionalPrime`): the chosen base prime is checked
against the known **exceptional list** `{1217, 1249, 2113, 2273, 2657}` — primes where the
generic (self-averaging) behavior fails, flagged by the resultant discriminator
`Res(Φ_n, f_D)` (`notes/deployed_field_design_and_ledger.md` §3.4). Deployed FFT primes are
orders of magnitude above these, so the check never fires for Goldilocks/BabyBear; it is
the **cryptographic analogue of quality inspection at setup** — the anti-drift design
principle made a product rule. Only the table lookup is implemented here (the full
resultant screen is deliberately out of scope for a reference implementation).

### Parameters and soundness

| parameter | default | meaning |
|---|---|---|
| `n` | `2^k` | evaluation-domain size `|μ_n|` (`k ≤ two-adicity`) |
| rate | `1/8` (`log_blowup = 3`) | honest message degree `< n/8` |
| queries `s` | 32 | independent query openings |
| final layer | 8 points | terminal constant code, sent in clear |

Target soundness (conservative rate-only bound) `s · log₂(1/rate) = 32 · 3 = **96 bits**`.

| queries `s` | rate 1/8 target bits |
|---|---|
| 20 | 60 |
| 32 | 96 |
| 43 | 129 |

> **Honest caveat.** This rate-only figure is a *reference heuristic*, not the paper's
> soundness theorem. Deployed FRI soundness past Johnson is an **arithmetic** fact about
> `μ_n` (the worst-case list size `Λ_max`), not an information-theoretic fact about
> `(n, k, δ)`; see `notes/it_lens_for_fri_starks.md` and
> `notes/deployed_field_design_and_ledger.md`. Do not price a deployment from the table
> above.

### Prove/verify timing (measured, `--release`)

Rate 1/8, 32 queries, honest codeword.

| field | log n | prove | verify | proof size |
|---|---|---|---|---|
| Goldilocks | 16 | 221 ms | 6.7 ms | 274 KB |
| Goldilocks | 20 | 3.71 s | 10.1 ms | 428 KB |
| BabyBear | 16 | 171 ms | 6.2 ms | 274 KB |
| BabyBear | 20 | 2.78 s | 9.9 ms | 428 KB |

Proving is dominated by SHA-256 Merkle hashing of every layer; verification is
milliseconds. 31-bit BabyBear proves ~25–30% faster than 64-bit Goldilocks. Tests confirm
honest proofs verify, corrupted codewords (perturbed well beyond the correction radius)
are rejected across all trials, and tampered Merkle paths or opened values are rejected.

---

## Honest scope

This is a **reference implementation of the two artifacts from the paper**, written for
clarity to accompany the mathematics — **not production cryptography**. In particular: the
field defect inspection is a documented table lookup, not the full resultant screen; the
Fiat–Shamir transcript and SHA-256 are straightforward and unaudited; the FRI soundness
accounting above is a heuristic (see the caveat); and the root-finding decoder trades speed
for readability. Do not deploy it to secure real value.

## Layout

```
rust/
├── Cargo.toml                     workspace
├── diamantane/
│   └── src/{field,ntt,compress}.rs + lib.rs + bin/demo.rs
└── crystalline/
    └── src/{sha256,merkle,transcript,fri}.rs + lib.rs + bin/demo.rs
```
