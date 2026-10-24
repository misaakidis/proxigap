# Ethereum's STARKs at the proved proximity radius (2026-10-24)

**What changed.** The FRI parameter selection in the repository now has a third proved regime beside unique decoding and Johnson:
`SecurityAssumption::HeightsProved` in `rust/crystalline/src/security.rs` (with `SecurityConfig`, `recommend`, `params`), and an opt-in
`GREEN (heights)` verdict in `linter/stark_lint.py` (`--accept-heights`, `--tube-exponent`), which also prints the FRI query counts and knows the
large Ethereum-relevant fields (`bls12_381_fr`, `bn254_fr`, `stark252`). Harness `experiments/o026xo_ethereum_fields_proved_delta.py` asserts every
number below; the Rust tests assert the same cases. Status tags as in the campaign; the radius is `[P]` in the notes, not Lean-checked.

## 1. The proved radius and when it helps `[P]`

For `RS[F, μ_n, k]` with `μ_n` inside a prime field of `b` bits, rate `ρ`, the line-free count equals its characteristic-zero value at every level of
the domain whenever
```
δ ≤ δ_H = 1 − ρ − log₂(n/2) / (2b)
```
(knife-edge theorem, conditional note §9.2; exact shell recursion, §9.7; safety note §§2–3, §9). Through the tube reduction (corpus
`M.mca_bounded_by_gapped_set_count`: `ε_mca ≤ max_j 𝒩(p; n, j, h)·poly(n)/q_line`, `h = (1 − ρ − δ)n`) the per-round MCA error is at most
`2^{1/g}·n^τ/q_line`, `g = 1 − ρ − δ`, where `2^{1/g}` bounds the fold-closed sets and `n^τ` is the reduction's polynomial factor (not pinned in the
corpus; τ = 2 here). FRI soundness at `δ` is then the commit phase, at most `log₂ n` rounds of that error, plus the query phase `(1 − δ)^t`.

**The field that matters is the one holding the domain.** Challenges from an extension `F_{p^e}` enlarge `q_line = p^e`, but the window conditions
are conditions in `F_p`, so `b = log₂ p` of the base field. Hence δ_H exceeds the Johnson setting used in deployment (Plonky3's `JohnsonBound`,
`δ_J = 1 − √ρ − √ρ/20`) only when
```
b > log₂(n/2) / (2(√ρ − ρ)) :   45.9 bits at n = 2^{20}, 55.5 at n = 2^{24} (ρ = ½); 38.0 / 46.0 at ρ = ¼; 41.6 / 50.3 at ρ = ⅛.
```

## 2. The fields Ethereum's stacks use `[P]` for the radius, `[D]` for the query and budget arithmetic

Queries at 128 bits (no proof of work), `t = ⌈128/−log₂(1 − δ)⌉`; commit phase `e·b − 1/g − 2 log₂ n − log₂ log₂ n` bits.

| field (line field) | role | `n = 2^{20}`, ρ = ½: heights / Johnson queries | `n = 2^{24}`, ρ = ½ | ρ = ¼, `n = 2^{20}` | commit phase |
|---|---|---|---|---|---|
| BabyBear, quintic (`2^{155}`) | the repository's Ethereum spec (`notes/ethereum_crystal_spec.md`) | no gain: δ_H 0.193 < δ_J 0.258 | no gain | no gain | — |
| KoalaBear, EF4 (`2^{124}`) | Plonky3 / leanVM line | no gain: δ_H 0.193 < 0.258 | no gain | no gain | — |
| Goldilocks, cubic (`2^{192}`) | Plonky2/3-family zkVMs | **205 / 298** (31 % fewer) | 230 / 298 (23 %) | 97 / 138 (30 %) | 141 bits (2^{20}), 134 (2^{24}) |
| 61-bit ethSTARK, quadratic (`2^{122}`) | ethSTARK | radius gains (211 / 298) | — | — | line field below 128 bits: unusable |
| BN254 Fr, Stark252, BLS12-381 Fr (base) | precompile field, Starknet, EIP-4844 | **143–144 / 298** (52 %) | 147 / 298 (51 %) | 72 / 138 (48 %) | ≥ 176 bits |

On the 31-bit fields the proved radius beats Johnson only on small domains (`n ≤ 2^{13}` at ρ = ½, `n ≤ 2^{16}` at ρ = ¼), and there the commit
phase falls short of 128 bits with τ = 2 (121 bits for BabyBear quintic, 91 for KoalaBear EF4 at `n = 2^{12}`, ρ = ¼); `SecurityConfig::recommend`
therefore keeps Johnson on every 31-bit configuration tested.

## 3. What this means for the STARK Ethereum is planning

1. **On the planned 31-bit base fields nothing changes.** Setting δ to the heights radius would *lower* δ below the Johnson setting already in use; the
   implementation refuses it. The proved result does not reach production domain sizes on 31-bit fields.
2. **Using the proved radius means a wider base field.** Goldilocks with a cubic extension keeps 128-bit commit-phase security and cuts FRI queries by
   17–31 % at `n = 2^{20} … 2^{24}` (rates ½ to ⅛); a ~254-bit FFT field halves them. The cost is prover arithmetic: 64-bit field operations are roughly
   twice the cost of 31-bit ones (the repository's spec measured 1.85–2.05× for the syndrome outputs), and proof size and verifier time scale with the
   query count. Which side wins is a deployment decision outside this repository.
3. **Against the conjectured settings.** Production configurations that price queries by the ethSTARK capacity conjecture (`log_blowup·num_queries`,
   Plonky3 `conjectured_soundness_bits`) use about 128 queries at ρ = ½. That conjecture is false near capacity (the 2025–26 counterexamples cited in
   `notes/ethereum_fri_pcs.md` §3). The heights radius is the first *proved* setting between Johnson and capacity: 143 queries on a 254-bit field,
   205 on Goldilocks, against 298 at Johnson.

## 4. Conditions and caveats

- The radius is proved in the notes with asserted harnesses; it is not machine-checked in Lean. The linter keeps it behind `--accept-heights` and keeps
  the AMBER exit code otherwise.
- τ, the tube reduction's polynomial factor, is not pinned in the corpus (`PRIZE_SYSTEMATIZATION` N4 treats it as slack). On large fields any τ up to ~6
  is absorbed; on extension-field budgets it decides admissibility and must be fixed before deployment.
- The tube reduction is stated over `F_p`; its use with an extension line field (domain in `F_p`, challenges in `F_{p^e}`, error divided by `p^e`) is
  `[D]`: the window conditions are `F_p`-conditions and the count is unchanged.
- The comparison is with Johnson's query phase only; Johnson's commit-phase term (BCIKS/BCHKS) is computed by the existing tooling and is not
  re-modelled in `security.rs`.

The prize is not proved.
