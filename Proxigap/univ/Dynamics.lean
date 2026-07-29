/-
# Proxigap.univ.Dynamics — the twist is the free boson's time evolution

`Proxigap/Domain/DEEP.md`'s "Stationary states, degeneracy, and the Frenkel
line" section reads the twist action `M ↦ ζ·M` as literal Schrödinger
evolution: each frequency mode `r` of the syndrome picks up the phase
`ζ^r = e^{2πir/n}` under one twist step, exactly the stationary-phase law
`ψ ↦ e^{-iE_r t}ψ` with the twist as the time-step operator and `r` as the
energy of the `r`-th mode.

**This file adds no new proof.** The identity is already machine-checked,
by `Proxigap.Domain.Stationary` (`crystal_eq_stationary`,
`psumExp_shift`) — proved for *every* field, not just characteristic zero,
because it only needs Fourier inversion (`(n : F) ≠ 0`), not PTE rigidity.
What is here is the physics-vocabulary restatement, so that the dynamical
reading of `Proxigap.univ.Vacuum`'s vacuum/crystal identification has a name
to point at, and a two-line note on the one place the reading is only
literal over `ℂ`.

## Reading `Stationary.lean` as quantum mechanics

| `Stationary.lean` | physics reading |
|---|---|
| `Smooth.psumExp_shift` (`p_r(g^s·M) = g^{rs}·p_r(M)`) | mode `r` evolves by the phase `g^{rs}` under one twist step of "time" `s` — the finite free boson's dispersion relation, energy `= r` |
| `Smooth.stationary_iff_shift_eq` | a state has a well-defined stationary phase (its full mode spectrum only rotates, never mixes) iff it is a literal fixed point of the evolution |
| `Smooth.crystal_eq_stationary` | **the crystal is exactly the set of stationary states** — re-derives `Proxigap.Domain.Crystal`'s classification *dynamically*, with no PTE rigidity and no characteristic-zero hypothesis |

Over `F = ℂ` this is not just formally phase-like, it *is* a phase: `D.g` is
a genuine complex number of modulus `1` (a root of unity), so "multiply by
`g^{rs}`" is literally unitary multiplication on each mode, not merely an
algebraic analogue of one. `Proxigap.univ.Vacuum`'s vacuum condition
(`Hamiltonian q M = 0`) only ever needs `Smooth ℂ`, so the two files' "the
crystal is special" statements — vacuum (energy-based) and stationary
(dynamics-based) — are both, in the end, statements about the same complex
domain.

Standard axioms; zero `sorry`; no `native_decide` (inherited unchanged from
`Proxigap.Domain.Stationary`).
-/
import Proxigap.Domain.Stationary

namespace Proxigap.univ

open Proxigap.Domain

/-- **The twist is the finite free boson's one-step time evolution.**
A direct renaming of `Smooth.crystal_eq_stationary`: a state's full mode
spectrum is invariant under one twist step by `g^s` exactly when the state
is a union of `⟨g^s⟩`-orbits — i.e. exactly the crystal. Stated here under
a name that matches the physics reading in this file's docstring; the proof
is inherited unchanged. -/
theorem crystal_eq_timeEvolutionInvariant {F : Type*} [Field F] [DecidableEq F]
    (D : Smooth F) {M : Finset ℕ} (hM : M ⊆ Finset.range D.n) (s : ℕ) :
    (∀ r < D.n, D.psumExp (D.shift s M) r = D.psumExp M r)
      ↔ ∀ a ∈ M, ∀ k : ℕ, (a + k * s) % D.n ∈ M :=
  D.crystal_eq_stationary hM s

end Proxigap.univ
