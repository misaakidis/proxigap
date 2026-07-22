# Can the crystal / our algebra do Shor?

*2026-07-22, orchestrator. User: "can the crystal or our algebra do Shor?" Honest,
tagged. Answer: NO — and the reason our NTT IS Shor's own transform yet the machine is
Shor-immune is the illuminating part.*

## 1. Same transform [EXACT]
Shor's engine is the Quantum Fourier Transform = the DFT on Z/2^k. Our NTT is the DFT on
Z/n over F_p. In representation theory they are the SAME object (characters of a cyclic
group); ours is classical+exact over F_p, Shor's is quantum over C. So our algebra
literally contains the classical exact twin of Shor's central subroutine.

## 2. But having the transform is NOT "doing Shor" [the crux]
Shor's speedup is NOT from the Fourier transform — the FFT/NTT is fast classically too; if
Shor were "just Fourier," factoring would be classically easy. The speedup is from the
QUANTUM SUBSTRATE:
- evaluate the periodic function a^x mod N in SUPERPOSITION over exponentially many x at
  once (one quantum oracle call computes a^x for ALL x, entangled), THEN
- the QFT extracts the hidden PERIOD by interference; measurement collapses to it.
The QFT is the READOUT, not the engine; the engine is exponential superposition +
interference. Our machine is CLASSICAL (explicit vectors over F_p on silicon) — no
superposition, so to find a period via NTT it would need to evaluate a^x at exponentially
many points = exponential time. The NTT is fast; feeding it the exponential periodic
signal is not. => the crystal/algebra CANNOT factor in poly time. It cannot do Shor.
(Quantitative: QFT = O(k^2) quantum gates acting on a 2^k-amplitude state; NTT = O(2^k · k)
classical ops on an explicit vector. Same map; the quantum version is exponentially faster
because of the SUBSTRATE, not the transform.)

## 3. And it wouldn't matter: nothing to factor [ties to encryption_and_factorization.md]
Even granting the transform, Shor finds a HIDDEN period / solves the hidden-subgroup
problem. Our machine has NO hidden period: the group order is public, the domain is
displayed, the structure is nothing-up-my-sleeve (opacity principle). Shor needs a secret
periodicity to reveal; ours is printed on the box. Factorization-freedom (the PQ feature)
means there is no secret for Shor's sword to cut.

## The irony (paper-grade one-liner)
The machine is BUILT ON SHOR'S OWN TRANSFORM and is SHOR-IMMUNE — because it wields the
DFT to manipulate PUBLIC objects CLASSICALLY, not to read a quantum-hidden secret. Same
sword; no secret to cut, and no quantum arm to swing it exponentially.

## Quantum caveat [honest]
A real quantum computer CAN run Shor (given an integer to factor) and might use our fields
as its arithmetic — but that is a quantum computer doing Shor, not "our crystal/algebra".
The quantum Diamantane (quantum_diamantane.md) is a coherent COMPRESSOR (an isometry), not
a period-finder; it does not implement modular exponentiation in superposition, so it is
not Shor either. Our objects are the ARITHMETIC Shor's circuits are made of, never the
period-finding that gives Shor its power.
