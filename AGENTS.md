# AGENTS.md

Proxigap is a **research + formal-verification** repository (not a deployable service). It
formalizes the Ethereum Foundation "Proximity Prize" open problems in Lean 4 / mathlib,
with a Rust reference implementation, a Python parameter linter, and Python experiment
scripts. There are **no long-running services, servers, or databases** — components are
build / verify / CLI tasks.

## Components

| Component | Path | Role |
|---|---|---|
| Lean formalization (primary product) | `Proxigap/`, `Proxigap.lean` | Machine-checked definitions, grand-challenge statements, and `native_decide` certified attack instances |
| Rust reference impl | `rust/` (`diamantane`, `crystalline`) | Cargo workspace; syndrome compressor + FRI-style STARK prover/verifier. Zero external crates |
| stark-lint | `linter/stark_lint.py` | Stdlib-only CLI parameter linter; verdicts backed by Lean theorems |
| Experiments | `experiments/*.py` | ~541 ad-hoc verification scripts (optional) |

## Cursor Cloud specific instructions

Standard build/run commands live in `README.md` (Lean), `rust/README.md`, and
`linter/README.md`. Notes below are the non-obvious environment caveats.

- **Lean toolchain (`elan`) is on PATH via `~/.elan/env`.** It is sourced from `~/.bashrc`,
  so interactive shells get `lake`/`lean` automatically. In a bare non-interactive shell,
  run `source "$HOME/.elan/env"` first. The toolchain version is pinned by `lean-toolchain`
  (currently `leanprover/lean4:v4.32.0`).
- **Always run `lake exe cache get` before `lake build`.** This fetches ~8600 prebuilt
  mathlib `.olean` files. Without it, `lake build` would compile all of mathlib from source
  (hours). The startup update script already runs `lake exe cache get`; re-run it manually
  if the mathlib `rev` in `lakefile.toml` / `lake-manifest.json` changes.
- **`lake build` builds the whole formalization (~3050 jobs).** With the mathlib cache warm,
  only the `Proxigap.*` modules compile (well under a minute). The build type-checks all
  `native_decide` certificates — a green build *is* the product's correctness proof.
  `defaultTargets = ["Proxigap"]`.
- **Rust: `cargo` is preinstalled system-wide** (`/usr/local/cargo/bin`), independent of the
  Lean setup. `cd rust && cargo test --workspace` runs the unit + doctests; the demos are
  `cargo run --release -p diamantane --bin diamantane-demo` and
  `-p crystalline --bin crystalline-demo`. `cargo clippy` currently emits pre-existing
  `needless_range_loop` warnings (not errors).
- **stark-lint is stdlib-only Python 3**: `python3 linter/stark_lint.py --selftest`. Exit
  codes are meaningful and intentional: `0`=green, `1`=red, `3`=amber, `2`=invalid input, so
  a non-zero exit from a normal `--field ... --delta ...` invocation is a verdict, not a
  failure.
- **Experiment scripts** import `numpy` (preinstalled) and some import `sympy` (NOT
  installed by default). Run `pip install sympy` on demand if a specific experiment needs it;
  it is intentionally not in the startup update script since experiments are optional.
- **The `flake.nix` / `nix develop` CAS shell (Sage, PARI/GP) is optional** and only needed
  for heavy computer-algebra empirics. Nix is not installed by default.
