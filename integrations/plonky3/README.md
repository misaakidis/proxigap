# Plonky3 patch: heights regimes for FRI (conditional)

`heights_security.patch` adds one module, `security/src/heights.rs`, to Plonky3's `p3-security` crate and registers it in
`security/src/lib.rs`. It is kept here for review and is **not** submitted upstream.

- **Base commit:** `9734387626cf5a859885de6a6b30dc49532ed96c` (Plonky3 `main`, 2026-10-24). Apply with
  `git apply integrations/plonky3/heights_security.patch` from a Plonky3 checkout at that commit.
- **What it adds:** `HeightsAssumption { Conditional, Protected }` with `delta`, `log_eta`, `per_query_bits`, `num_queries`,
  `commit_phase_bits`, `admissible`, `assumptions`, and `first_protected_level`. It mirrors the style of `SecurityAssumption` and is
  the same arithmetic as `rust/crystalline/src/security.rs` in this repository.
- **Why not new `SecurityAssumption` variants:** STIR and WHIR consume list sizes, and these regimes bound the bad folding
  challenges of a line (mutual correlated agreement), not list sizes. The module is FRI-only and touches no existing code path.
- **Assumptions** (returned by `assumptions()`): `Conditional` rests on (G0′), the general-line count of bad challenges
  `≤ n_i·max_{N ≤ 2/g} C(N, (1−δ)N)` per round (one full factor of the round's domain size, as in the published `⌊δn⌋` lower bound, times the periodic envelope that dominates the known two-term lines), open for general lines; `Protected` adds lattice hardness above the heights levels (2016
  unique-SVP estimate, core-SVP exponent 0.292 classical or 0.265 quantum). What is proved and what is assumed:
  `notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §5–§8.
- **Radii:** `Conditional` `δ = 1 − ρ − log₂(n/2)/(2b)`; `Protected` `δ = 1 − ρ − min(log₂(n/2), L − 1)/(2b)`, `2^L` the first level whose
  lightest planted accident costs `2^λ` (`L = 10` at 128 bits classically, `11` quantum). On 31-bit fields the protected radius is
  `1 − ρ − 4.5/b` (BabyBear quintic, rate ¼: δ = 0.604, 96 queries; commit phase 127.4 bits under (G0′), so one bit of commit-phase
  grinding (`commit_pow_bits`) or a sextic extension (158.3 bits) is needed).
- **Checked:** `git apply --check` at the base commit; `rustfmt --check --edition 2024`; the module's five unit tests compiled and run
  standalone against a std-backed `libm` stand-in (the crate's only numeric dependency). Not run: `cargo check` inside Plonky3, which
  builds its third-party dependencies.
