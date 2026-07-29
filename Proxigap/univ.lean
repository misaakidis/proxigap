/-
# Proxigap.univ — does the domain host a quantum theory?

Aggregator. Formalizes the parts of `Proxigap/Domain/DEEP.md`'s "quantum
reality" brainstorm that turn out, on inspection, to be precise mathematical
statements rather than vocabulary — and states plainly, in each file's
docstring, exactly where the precision runs out.

```text
    Hamiltonian    the boson-number energy H(M) = Σ_{r≤q} ‖p_r(M)‖² on ℂ;
      │            VanishesUpTo, its field-agnostic shadow
      └── Vacuum   vacuum = crystal: PROVED in char 0 (Hamiltonian.lean's
                   norm bridge + Domain.Crystal's PTE rigidity, minus the
                   unused IsPTE.card_eq field); OPEN at the prize
                   characteristic p, where it is exactly the repository's
                   standing mod-p PTE rigidity question under a new name
    Dynamics       the twist IS the free boson's time evolution — a
                   renaming of the already-proved, already-field-general
                   Proxigap.Domain.Stationary, not a new theorem
```

## What is proved here, and what is only named

| Claim | Status |
|---|---|
| `Hamiltonian q M ≥ 0`, and `= 0` iff the syndrome vanishes | `PROVED`, any `q`, unconditional |
| blocks (and unions of them) have zero energy | `PROVED`, **every field**, prize characteristic included |
| zero energy forces a block union (`Vacuum.exists_biUnion_block_of_vanishesUpTo`) | `PROVED`, **characteristic zero only** |
| the same, at the prize field `𝔽_p` | `OPEN` — this is the repository's central open problem, restated |
| the twist is the boson's time-evolution operator | `PROVED`, every field — a renaming of `Domain.Stationary`, no new proof |
| a genuine boson↔fermion operator isomorphism (vertex operators, the
  Frenkel–Kac lattice construction) reproducing an exact generating-function
  identity | **not attempted here** — see `Proxigap/univ/README.md` §"What
  is not here" |
| gravity / holography / Strominger–Vafa | **not attempted here** — see the
  same section; the one checkable piece of that reading (the S/T
  modular-relations test on fibre-count vectors) is tracked in
  `Proxigap/Domain/` under the census work, not here |

See `Proxigap/univ/README.md` for the full account, including why this
directory is named in lowercase (matching the request that created it)
against the repository's `Domain`-style convention elsewhere, and for the
honest build-verification caveat: this directory was written without a
local Lean toolchain to check it against.

Standard axioms; zero `sorry`; no `native_decide` in `Vacuum.lean` or
`Hamiltonian.lean`. `Dynamics.lean` inherits `Domain.Stationary`'s (also
`native_decide`-free) proof unchanged.
-/
import Proxigap.univ.Hamiltonian
import Proxigap.univ.Vacuum
import Proxigap.univ.Dynamics
