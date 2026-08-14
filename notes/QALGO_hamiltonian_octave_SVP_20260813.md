# HAMILTONIAN, FREQUENCIES, OCTAVES → QUANTUM SVP?
**2026-08-13.** Follow-up to SVP (`QALGO_from_the_chain` §8.1). Question: can the
corpus Hamiltonian, its frequencies, and the octave/fold tower be *used as* a
quantum cryptanalytic algorithm (SVP / SIS / STARK shell)? Adjudication, not a
playbook.

Short answer: **they already *are* the SVP instance, written spectrally.** Promoting
them to a Schrödinger operator finds the **crystal**, which is the known short
sublattice. Residual / mixed shorts live where the complex Hamiltonian is defined
not to reach. Octaves are the QFT/RG already named; the mirror octave is the
wrong involution for Kuperberg. No new cryptanalytic quantum algorithm.

---

## 0. The three objects, without costume

| name | exact object | SVP reading |
|---|---|---|
| **Hamiltonian** `H(δ)=Σ_{j=1}^{w} |S_j(δ)|²` | circulant quadratic form on `δ∈{−1,0,1}^n`; `H=0` iff windowed power sums vanish (`our_hamiltonian.md`, `univ/Hamiltonian.lean`) | cost of a vector in `Λ^⊥` *over `ℂ`* |
| **frequencies** | (i) characters diagonalising the circulant; (ii) power sums `p_r`; (iii) Dirichlet kernel `J(m)=2Σ_{j=1}^w cos(2πmj/n)` | public Fourier modes of the quadratic form |
| **octaves** | fold `μ_n→μ_{n/2}` = block-spin RG of `H` = Cooley–Tukey; mirror `α↦α^{-1}` costs **one** octave (`ORCH_the_mirror_costs_an_octave`) | dyadic tower of the same lattice, plus a Chebyshev quotient that is not a group |

`Λ_max` is the worst-case **ground-state degeneracy** of `H` under a weight constraint.
That is a name for the list, not an algorithm that finds a short vector.

---

## 1. What a Hamiltonian *gives* a quantum algorithm

Standard consumers of a cost Hamiltonian:

| consumer | what it returns | on *this* `H` |
|---|---|---|
| adiabatic / QAOA / annealing | *one* approximate ground state | a crystal vector (char-0 kernel) |
| phase estimation / QSVT filter | eigenvalues, or a projector onto low energy | spectrum of a `3^n`-dim embedding, or the public Dirichlet eigenvalues of the circulant on `ℂ^n` |
| continuous-time quantum walk | hitting times on the configuration graph | search, Grover-class, no structure used beyond `H` as oracle |
| analog simulation | dynamics `e^{-iHt}` | `H` is a **cost function**, not a derived generator (`machine_has_a_hamiltonian` §3.1) |

Two embeddings must not be mixed.

- **One-body circulant on `ℂ^n`.** Diagonalised by the DFT in `O(n log n)` classically.
  Eigenvalues are the Dirichlet kernel. Public. Not SVP.
- **Many-body Ising on `{−1,0,1}^n`.** Hilbert space `3^n` (or `2^{O(n)}` after a
  qubit encoding). Ground states of the *complex* form are char-0 collisions.
  Finding one is not a cryptanalytic win: those are Theorem A, already constructed
  in linear time.

An analog optimizer / annealer **does not enumerate the degenerate manifold and
does not certify** (`magnetism_and_information` fence: compute ≠ certify). For SVP
one short vector can suffice — but the short vector this landscape returns is the
crystal.

---

## 2. The load-bearing obstruction: `H` is over `ℂ`, shorts that matter are over `𝔽_p`

`hamiltonian_eq_zero_iff` is a **`ℂ`-only** bridge (`ORCH_spec_E_vs_spec_H`).
`VanishesUpTo` is field-agnostic and includes `𝔽_p`.

- Crystal: `H_ℂ = 0` and `Φ_h = 0` over `𝔽_p`. Known shorts.
- Mixed / residual: `Φ_h = 0` over `𝔽_p` with `H_ℂ > 0` (char-0 power sums do not
  vanish; a multiple of `p` in the cyclotomic integers). These are the only
  *new* SVP vectors the chain named.

Any quantum algorithm that minimises `H_ℂ` (adiabatic, QAOA, spectral filter,
quantum walk on the energy landscape) is a **crystal finder**. It is blind to the
mixed stratum by construction — the same `𝔽_p` vs `ℂ` split as QFT bins vs
`p_k` (`QALGO_from_the_chain` §2).

There is no canonical Hermitian replacement `H_p`. Energies in `𝔽_p` cannot be
ordered (`ORCH_the_fermi_gas_audit`: no Fermi sea). “Low-lying mod `p`” is not a
spectrum. That is why a Schrödinger algorithm cannot be aimed at residual shorts
without smuggling an archimedean lift, which puts you back on `H_ℂ`.

---

## 3. Frequencies

Three frequency objects, three verdicts.

**(i) Circulant modes.** `J(m)` is explicit. QPE on the one-body form rediscovers
the cosine sum. Classical.

**(ii) Power-sum / window frequencies `{1,…,w}`.** These *are* the coordinates of
the SIS matrix. They are printed. Phase estimation does not hide them.

**(iii) Character sums `P(ξ)=Σ_{a∈μ} ψ(ξ·(a,…,a^w))`.** Gauss-sum estimation is in
BQP. Large `|P|` marks non-cancelling (crystal) modes, already public
(`CRYPTO_QUANTUM` §2.6). The RMT bulk of `P` is the **annealed** law;
`Λ_max` / extra shorts are a large-deviation / algebraic-spike object the bulk
does not see (`quantum_rmt_attack`). Frequency-side quantum estimation is the
bound side, not a witness factory.

Harmonics vs octaves (`transitions_cmb_systematics`): the fold tower is
**octave-spaced** (geometric, radix-2). That is Cooley–Tukey, not a new filter
bank. A “harmonic” analyser (linear overtones) is the wrong ladder for this
group.

---

## 4. Octaves

The octave **is** the fold. Block-spin RG of `H` = FRI descent = QFT butterfly
= Proposition G. Using it as a quantum multigrid (anneal coarse, refine) is a
heuristic for the **even / crystal** branch: `L=R` at every level. Mixed is the
branch RG does not kill — the open cell, not an algorithm.

The **mirror octave** is a different map: `α↦α^{-1}`, Chebyshev, image not a
group, one step and no tower. Construction cost is exactly one octave of list
size; it never binds before the rotation family. Kuperberg’s sieve wants a
*hidden* reflection. Ours is public, and it is the wrong involution (mirror, not
the half-turn already inside `SO(2)`). Regev’s DHSP → unique-SVP needs a unique
shortest vector; the crystal is a whole sublattice. Octave language does not
repair uniqueness.

---

## 5. Cryptanalysis, scoped

| target | does this suite give a quantum algorithm? |
|---|---|
| **this SIS instance** (0-1 in `ker H_h`) | no — annealers find crystal; mixed is `H_ℂ`-invisible; Grover on the mixed stratum is still `2^{Θ(n)}` at prize `n` |
| **unique-SVP / Kyber-style Module-LWE** | no — different lattice; cyclotomic octaves there are already public; our `H` is Vandermonde-circulant, not the Module-LWE embedding |
| **NTRU / cyclotomic units / Stickelberger** | those extra shorts *are* the crystal for us (`INSPIRE` §3); quantum algorithms that find cyclotomic shorts rediscover Theorem A |
| **IOP core (`ε_mca`)** | immune by type — a finder does not change a count (`CRYPTO_QUANTUM` §0) |
| **STARK shell** | Hamiltonian/frequencies/octaves do not hash; Grover on Merkle/FS already priced |

The walls bind **analysis**. An attacker needs a **construction**. Spectral
language reframes the landscape; it does not sample a mixed 0-1 vector at
`n=2^{20}`.

---

## 6. What would have counted, and why it is missing

A cryptanalytically new quantum algorithm from this suite would have to do one of:

1. Prepare a Hermitian whose ground space is the **`𝔽_p`-kernel**, not the
   `ℂ`-kernel — blocked by absence of an order/norm on `𝔽_p`.
2. Turn the octave tower into a hidden-period instance — blocked: periods public,
   mixed is partial invariance, Simon’s promise fails.
3. Turn the mirror into DHSP — blocked: reflection public, not unique-SVP.
4. Use frequency estimation to output a 0-1 support — blocked: large bins are
   crystal; small bins are equidistributed, not a locator.

The honest leftover is the same as `physics_informs_crypto`: annealing meets the
condensation barrier that already kills second-moment proofs. Alignment of
prover-wall with attacker-landscape is a heuristic, not a reduction, and not a
quantum speedup.

---

## 7. Verdict

Hamiltonian = the SVP cost over `ℂ`. Frequencies = its public DFT. Octaves = its
radix-2 RG, plus a Chebyshev dead-end. Quantum algorithms that consume those
objects find the crystal or estimate public modes. Cryptanalysis of extra shorts,
of unique-SVP, and of STARKs, does not move.
