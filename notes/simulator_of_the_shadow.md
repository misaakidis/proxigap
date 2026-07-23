# What does a simulator of the shadow do?

*2026-07-23, machine-algebra thread, answering the user's question about the closing
line of physical_crystal_of_the_domain.md ("a simulator of the shadow, never a certifier
of the arithmetic"). Citation pass by a verification agent; tags as usual. Sequel/
Appendix-B grade.*

## 0. One-paragraph answer

A simulator of the shadow lets matter INHABIT the geometry our parent lattice projects
to, and then measures what matter does there. Concretely, on the eightfold platform it
does three things: it DUALIZES the shadow physically (matter-wave diffraction reads the
reciprocal module — a Fourier transform performed by propagation, the corpus's
"diffraction = dualization" done by nature); it MAPS PHASE DIAGRAMS of matter on the
shadow (turning one knob, lattice depth: extended → critical → localized for single
particles; with interactions, superfluid → Bose glass — the 2D Bose glass was observed
in exactly this lattice); and it RUNS DYNAMICS (wave packets on quasiperiodic geometry)
that classical numerics handle poorly at scale. Computationally it is an analog,
special-purpose, uncertified compute-half: it solves Schrödinger problems on the
quasicrystal by BEING the quasicrystal (Feynman's original sense of quantum simulation),
returning measurements with error bars, never proofs. It cannot touch the arithmetic
shadow. And its headline discovery on our geometry lands a memorable ledger contrast:
the GEOMETRIC shadow of our parent lattice glasses (Bose glass); C1 conjectures the
ARITHMETIC shadow does not ("no glass phase"). Two shadows, opposite glass verdicts, no
contradiction — shadow physics does not cross.

## 1. What it does, natively [VERIFIED lit]

1. **Physical dualization (diffraction) — and a walk in the PARENT.** Matter-wave
   diffraction from the eightfold lattice observes the quasicrystal's "self-similarity
   ... in close analogy to the very first discovery of quasicrystals using electron
   diffraction" (Viebahn et al., PRL 122, 110404 (2019), abstract language; "Fourier
   read-out of the reciprocal rank-4 module" is our correct gloss, not their quote). In
   corpus terms (da7f6d0, ed1086a): the simulator performs the DUALIZE operation on the
   geometric shadow by propagation — nature takes the Fourier transform. Better still,
   their own abstract states the short-time diffraction dynamics "constitutes a
   continuous-time quantum walk on a homogeneous FOUR-DIMENSIONAL tight-binding
   lattice": in momentum space the experiment walks in the rank-4 PARENT ℤ⁴ ≅ ℤ[ζ₈]
   itself — the simulator touches the parent lattice, not only its planar shadow.
   (Fence intact: this dualizes the OPTICAL shadow/parent, not μ_n; "can't diffract
   abstract μ_n" stands.)
2. **Phase-diagram mapping.** Single particles: depth-driven extended → critical →
   localized transition at V₀ ≈ 1.78 E_rec (Sbroscia et al., PRL 125, 200604 (2020)).
   With interactions: the two-dimensional BOSE GLASS — the compressible, gapless,
   insulating phase of disordered bosons (Fisher–Weichman–Grinstein–Fisher, PRB 40,
   546 (1989); 1D precursor Giamarchi–Schulz, PRB 37, 325 (1988)) — observed in this
   exact eightfold optical quasicrystal: superfluid-to-Bose-glass transition and phase
   diagram, non-ergodicity probed by coherence (Yu–Bhave–Reeve–Song–Schneider, Nature
   633, 338–343 (2024)). The simulator finds where matter on the shadow superfluidly
   condenses, localizes, or glasses.
3. **Dynamics.** Wave-packet spreading and tight-binding dynamics on quasiperiodic
   geometry — clean, tunable, impurity-free (the platform's stated purpose), in regimes
   where large-scale classical simulation of interacting 2D quasiperiodic systems is
   expensive.

## 2. What that is, computationally [honest]

An ANALOG special-purpose computer whose program is the geometry itself: it solves "what
does quantum matter do on this quasicrystal?" by being the quasicrystal — Feynman's
original quantum-simulation credo (Feynman, IJTP 21, 467 (1982); review: Georgescu–
Ashhab–Nori, RMP 86, 153 (2014)). Its outputs are MEASUREMENTS with error bars — the
compute half with no certify half (analog ≠ exact, canon). If the machine ever wants a
simulator's output to matter, the only honest route is the compute–certify hybrid
(rethink_and_ideas.md #3): quantize the CLAIM about the output and certify the quantized
digital statement in F_p — certification reaches the claim, never the analog process.

## 3. What it does for our program [tagged]

- **Nothing for the arithmetic** [fence, load-bearing]: no measurement on the optical
  shadow evidences a proximity gap, a list bound, or C1.
- **A laboratory exhibit for the sequel** [FRAMING]: Movement III gets a real,
  programmable object whose symmetry is our symmetry — the geometric shadow of ℤ[ζ_8]
  instantiated, dualized by light, and phase-mapped by one knob.
- **The glass contrast** [ANALOGY, ledger-grade — the memorable line]: on the geometric
  shadow, deterministic aperiodicity produces a real glass (Bose glass, Nature 2024);
  on the arithmetic shadow, C1 conjectures the opposite — primes are clean,
  self-averaging disorder with NO glass phase. Two shadows of one lattice, opposite
  glass verdicts. No contradiction (shadow physics does not cross), and no transfer of
  evidence in either direction — but as a ledger sentence it earns its keep: *the
  geometry can glass; the arithmetic, we conjecture, cannot.*

## References introduced by this note (all agent-verified, exact)

Yu–Bhave–Reeve–Song–Schneider, "Observing the two-dimensional Bose glass in an optical
quasicrystal," Nature 633, 338–343 (2024), arXiv:2303.00737 · Fisher–Weichman–
Grinstein–Fisher, PRB 40, 546–570 (1989) [Bose glass]; Giamarchi–Schulz, PRB 37, 325
(1988) [precursor] · Feynman, "Simulating Physics with Computers," IJTP 21, 467–488
(1982) · Georgescu–Ashhab–Nori, "Quantum simulation," RMP 86, 153–185 (2014) · Viebahn–
Sbroscia–Carter–Yu–Schneider, PRL 122, 110404 (2019) [self-similarity via diffraction;
short-time dynamics = quantum walk on the homogeneous 4D tight-binding lattice] ·
Sbroscia et al., PRL 125, 200604 (2020) [depth-driven localization].
