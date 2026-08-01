# Angular Hilbert space as the seat of physicality

*2026-08-01. Working thesis after the Glauber/Vladimirov energy→evolution fork.
Not a ledger claim until adjudicated. Experiments:
`experiments/angular_hilbert_physicality.py`, plus the Glauber/V+Q pair.*

## Claim

**Physicality and quantum content live on the angular axis:** one Hilbert space
per level \(H_n=\mathbb{C}[\mu_n]\), with unitary translation \(B\), DFT, band
projectors, and metaplectic phases. The radial fold is a classical co-isometry
between levels (phase-free). Glauber with \(Q\) (or \(Q+\gamma H_q\)) is an
**added** classical Markov layer on configuration space — useful as a sampler of
dark states, not as the quantum dynamics of the object.

This is the handoff slogan “all *phase* content is angular” read as a
**physicality** statement, not only a Barandes/indivisibility statement.

## What is forced on \(H_n\)

| Structure | Role | Status |
|---|---|---|
| \(B: f(x)\mapsto f(x-1)\) | unitary time-of-day / crystal momentum flow | THM-adjacent (permutation) |
| \(N\chi_r=r\chi_r\) | generator: \(B=\exp(-2\pi i N/n)\) | exact finite Fourier |
| Band \(P_q\) | observer / measurement | DERIV (measurement = band restriction) |
| Dark combs | \(\ker\) of soft band among periodic indicators | THM (diffraction / frequency comb) |
| Weil \(T\), \(\zeta_8\) | metaplectic / framing anomaly | DERIV/EXH (R55/R58 arc) |
| Fold \(H_n\to H_{n/2}\) | leaves this Hilbert space | THM (co-isometry) |

Energy-generated **unitary** evolution that actually exists here is **angular**:
the momentum operator generates translations. Band energy \(H_q\) does **not**
generate the fold (row-doubling kill). Vladimirov\(+Q\) on \(L^2(\mu_n)\) is a
Schrödinger operator but only sees shells+parity — not crystallinity.

## What Glauber did (and did not)

- \(Q\) alone → σ-vacuum (period \(n/2\)), not code crystals.
- \(Q+\gamma H_q\) → diffraction-dark combs at low \(T\) (measured \(n=16\)).
- That is classical Gibbs sampling of states that are dark **as vectors in** \(H_n\).
- It does not supply amplitudes, interference, or \(\zeta_8\).

## Physical contact (already banked)

Gauss sums on pulse trains, Talbot carpets, optical interleavers — all act on
**angular** Fourier data. The unbuilt tree-of-resonators is the radial/ultrametric
side. So present-day lab contact is overwhelmingly angular — consistent with this
thesis.

## Fence

- Does **not** claim our cosmos is \(H_n\).
- Does **not** make Glauber “quantum.”
- Does **not** resurrect energy-generated fold dynamics.
- Double commutant / Born completion: **closed** — `Proxigap/Domain/DoubleCommutant.lean`
  (`adjoin_eq_top`: Weyl words basis `End`; with Schur + `UniqueTrace`, counting is forced).

## Next (angular track)

1. Treat \(N\) (or a band-limited function of \(N\)) as the physical angular Hamiltonian;
   study wave packets / Talbot revival times vs fold depth (two clocks).
2. Formalize “dark state = crystal” as a statement about \(\mathrm{Ran}(P_q)^\perp\)
   in Lean (Diffraction already close).
3. Keep Glauber as a classical probe of the dark set, not a substitute for (1)–(2).
