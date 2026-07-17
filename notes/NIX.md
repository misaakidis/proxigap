# Nix CAS / empirics shell

Reproducible shell for Sage, PARI/GP, and Python probes used in the proximity / STARK-prime notes.

## Enter the shell

From the repo root:

```bash
nix develop
```

Or run a one-shot command without an interactive shell:

```bash
nix develop -c <command>
```

Requires [Nix](https://nixos.org/download/) with flakes enabled (`experimental-features = nix-command flakes`).

## Tools in the shell

| Tool | Binary | Role |
|---|---|---|
| SageMath | `sage` | Algebraic number theory / cyclotomic probes |
| PARI/GP | `gp` | Fast NT scripts (from the `pari` package) |
| Python 3 | `python3` | Existing `notes/verify_*.py` probes |

Version checks:

```bash
nix develop -c gp --version
nix develop -c sage -c 'print(1+1)'
nix develop -c python3 --version
```

## Wrap empiric probes

Python (stdlib; no extra pip deps expected for the current probes):

```bash
nix develop -c python3 notes/verify_pair_vanishing.py
```

Future Sage scripts (Phase 2+; not required for the flake itself):

```bash
nix develop -c sage notes/verify_offdiag_sage.sage
```

Interactive Sage / GP:

```bash
nix develop -c sage
nix develop -c gp
```

## Notes

- First `nix develop` may download a large Sage closure from `cache.nixos.org` (prefer a hit on `nixos-unstable`).
- The flake uses `pkgs.sage.override { requireSageTests = false; }` so Nix does **not** pull in the multi-hour `sage-tests` doctest suite just to enter the shell.
- Lean / Mathlib stays outside this flake: use `elan` / `lake` as documented in the repo README.
- Optional: if you use [direnv](https://direnv.net/), an `.envrc` with `use flake` can auto-enter the shell (not committed unless `direnv` is available on the authoring machine).
