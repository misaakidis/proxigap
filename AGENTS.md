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
| Experiments | `experiments/*.py` | verification harnesses, one per banked result (`o026*.py` for the current round); optional |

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

## Research workflow (the campaign's conventions)

The mathematics lives in Markdown with harnesses; the conventions below are what every agent that banks a result follows.

- **Where the state is.** `STATE.md` is the handoff (current frontier, next action, do-not-repeat list). `PRIZE_GRAPH.md` is
  the scoreboard (the open items O1–O6 and the answer point). The round note `notes/PRIZE_PROOF_O026_20260902.md` holds the
  numbered results; `THE_BOOLEAN_CHART.md` §16 has one bullet per result; `THE_GENERAL_CHAIN.md` is the ledger of statuses.
- **Status tags** on every claim: `[P]` proved, `[T]` computed exactly (with the harness named), `[M]` measured/sampled,
  `[C]` conjecture, `[D]` derived reading, `[X]` retracted. A retraction is written into the text with `[X]` and its reason;
  nothing is deleted or rewritten. **A later statement wins** when two conflict.
- **Banking a result** (in this order): a numbered section appended before `## AUDIT` in the round note, ending with a status
  line that says whether the prize is proved (it is not); a row inserted at the top of the audit table; a bullet in
  `THE_BOOLEAN_CHART.md` §16 before the most recent one; the scoreboard/ledger rows touched if the status of an open item
  changed; a harness `experiments/o026XX_<name>.py` whose docstring states the claims and whose asserts encode the numbers
  — **commits are gated on the harness passing**; then commit and push with a message that states the result, not the activity.
- **Method.** Work symbolically first and measure only what has no closed form. Run every census from the horizon — the
  smallest conductor where the phenomenon is visible — and state the closed form only after the exact numbers agree with it.
  Fence every result by the place it uses (archimedean / ramified / unramified) so a failure points at one step.
- **Long computations** go in the background with `nohup` and a log in the scratchpad; the harness that gets committed
  should run in minutes (state the runtime in its docstring) and may assert numbers obtained by a longer scratch run,
  naming that run. Kill your own processes with an anchored pattern (`pkill -f "^python3 name.py"`), never a bare word.
- **Never** put a model identifier in a commit, a note, a comment, or a harness.

## Git rules — the remote is shared state

Several agents push to this repository concurrently. Two operations can
destroy another agent's work and neither is ever needed here.

### Forbidden

- **No force pushes.** Not `--force`, not `-f`, not `--force-with-lease`, not a
  `+refspec`. If your push is rejected as non-fast-forward, the remote has
  commits you do not; integrate them (`git fetch origin && git merge origin/<branch>`)
  and push again.
- **No ref deletions.** Do not delete remote branches or tags, and do not
  `git branch -D` a branch another session may be using. A finished branch
  costs nothing to leave in place.
- **No history rewriting on shared branches** — `filter-branch`, `filter-repo`,
  rebasing something already pushed, `reflog expire`, `gc --prune=now`.

`git reset --hard` is local and sometimes legitimate, but it is the usual first
step toward a force push. If you find yourself reaching for it on a branch you
have already pushed, stop and integrate instead.

### Always

- **Pull immediately before you commit and again before you push.** Between
  reading a file and pushing, the remote will often have moved.
- Prefer merge over rebase for anything already pushed.

### Enforcement

Two layers, neither of which is a substitute for the rule above.

1. `.githooks/pre-push` blocks deletions and any non-fast-forward update. It
   tests ancestry rather than scanning the command line, so it catches every
   spelling of "force". Enable it once per clone:

   ```bash
   git config core.hooksPath .githooks
   ```

   A human who genuinely needs to override can set `PROXIGAP_ALLOW_FORCE=1`
   for a single push. **Agents must not set it.**

2. `.claude/settings.json` denies the dangerous commands at the harness level
   for Claude Code sessions. This is prefix matching, so it is *leaky* — 
   `git push origin main --force` does not match a rule keyed on
   `git push --force`. The hook is the layer that actually holds.

### A false alarm to know about: shallow clones

This repository is often cloned shallow. In a shallow clone git cannot connect
histories across the truncated boundary, so it will report things that look
alarming and are not:

- `git fetch` printing `+ abc123...def456 main -> origin/main (forced update)`
  when the update was an ordinary fast-forward;
- `git merge-base` finding no common ancestor between two branches that share
  most of their history;
- "have N and M different commits each" against a graph that is simply missing.

**Do not conclude that history was rewritten until you have run
`git fetch --unshallow origin` and re-checked** with
`git merge-base --is-ancestor <old-tip> origin/main`. This has already produced
one wrong incident report.
