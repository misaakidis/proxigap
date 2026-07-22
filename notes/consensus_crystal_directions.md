# Consensus-protocol directions under the single-crystal frame

*2026-07-22, orchestrator. Companion to the running single-crystal workflow; consensus
layer specifically. Grounding tags per the admissibility rule; the first two directions
are direct transfers of session results.*

1. **RANDAO bias = grinding = our energy barrier [DIRECT TRANSFER].** The last-revealer
   attack on RANDAO is best-of-B search in quenched randomness — the identical structure
   to FS grinding. The energy-barrier PROP (fiat_shamir_quench.md: log2 B bits per budget
   B; measured 0.92 bits/doubling) applies verbatim: bias value in bits = barrier
   accounting; VDFs = raising the barrier to infinity (ideal thermal bath). Next step:
   compute the last-revealer advantage curve for current beacon parameters with the PROP
   formula and compare against the known RANDAO-bias literature.
2. **Slashing design from defect-gas statistics [DIRECT TRANSFER].** Independent validator
   faults = an ideal gas of point defects (Poisson — exactly our capacity-law statistics);
   a correlated attack = defect condensation. Ethereum's anti-correlation penalty is a
   cooperative defect-formation energy. Next step: fit the defect-gas/condensation model
   to the actual slashing curve; derive the penalty exponent that keeps the fault gas
   provably below condensation (quenched=annealed for faults = no conspiratorial
   validator subfamily — C1's shape again).
3. **Fork rate from growth-front stability [COMPUTABLE].** Planar growth front = single
   chain; dendritic instability = forking. Mullins-Sekerka stability analysis with growth
   velocity = block rate and diffusion length = gossip latency yields a quantitative
   block-time-vs-network-diameter criterion; compare with longest-chain security-latency
   bounds. Next step: dimensional match of the MS criterion to measured mainnet fork rate.
4. **2/3 finality as percolation [COMPUTABLE].** Attestation aggregation percolates
   through committees; finality = spanning cluster. Is the 2/3 threshold a percolation
   constant for the committee topology? Next step: compute percolation thresholds for the
   actual attestation-aggregation graph vs the FFG threshold.
5. **Stake pooling as Ostwald ripening [COMPUTABLE].** Large grains grow at small grains'
   expense = pool dominance dynamics (solo stakers absorbed). Coarsening kinetics
   (t^{1/3} laws) fit to historical stake-distribution data; "surfactants" = protocol
   incentives that halt ripening (economic surface tension for solo staking). Next step:
   fit ripening exponents to staking data since the merge.
6. **Single-slot finality as a martensitic transition [FRAME].** Current 2-epoch finality
   = diffusive freezing (per-validator attestation diffusion); SSF = a martensitic snap —
   diffusionless, collective, cooperative. Martensite's enabling condition (cooperative
   shear, no long-range diffusion) maps to signature aggregation trees enabling
   whole-set collective action in one slot.
7. **Proposer selection as nucleation control [FRAME].** RANDAO = homogeneous random
   nucleation; PBS/builders = heterogeneous nucleation at preferred sites; secret leader
   election = suppressing predictable nucleation sites (anti-DoS). Nucleation-rate theory
   as the design language for proposer mechanisms.
8. **Symmetry classification of consensus designs [GROUNDED in G3/selection rule].**
   Classify designs by their symmetry group; admissible MEV-response tensors = those
   invariant under it (Neumann). Single proposer per slot = maximally broken symmetry;
   multiple concurrent proposers = enlarged point group killing odd (ordering) response
   identically. Reorg resistance as time-reversal-breaking cost (stake burned = the
   asymmetry price). Next step: write the reordering/exchange/time-reversal involutions
   and compute which existing designs (single proposer, PBS+inclusion lists, concurrent
   proposers) forbid which MEV forms by symmetry alone.
9. **Inactivity leak as an annealing schedule [FRAME].** The leak removes frozen-in
   disorder to restore finality; compare the current quadratic leak against optimal
   cooling schedules from annealing theory.
10. **Attestation propagation as phonons [PURE-METAPHOR, flagged].** Gossip = lattice
    vibrations; committee sampling = scattering probes. Kept only as dictionary.
