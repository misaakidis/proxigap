# Does the theory inform cipher and hash design?

*2026-07-22, orchestrator. Dialogue capture; verification agent dispatched on the two
exactness claims (E1, E2). Tags per admissibility rule.*

## The polarity thesis: proofs want crystal, ciphers must make glass

Our proof machinery wants MAXIMAL order: symmetry gives selection rules, soundness by
forbidden channels. A cipher or hash wants the OPPOSITE: any surviving order is a
distinguisher. So the two artifacts of applied algebra are the two phases of one theory:
the prover is a crystallizer; a hash function is a GLASS-MAKER — it must take arbitrarily
crystal-structured input and emit output with no detectable long-range order. Diffusion =
melting; rounds = melting time; security margin = margin past complete amorphization.

## E1 [VERIFIED-WITH-CORRECTIONS — see VERIFICATION §E1]: cryptanalysis IS diffraction

Linear cryptanalysis measures correlations of the cipher with CHARACTERS — the linear
approximation table is the cipher's character/Walsh-Fourier spectrum, i.e. its
DIFFRACTION PATTERN; a linear distinguisher is a Bragg peak. Differential cryptanalysis
works with the difference-distribution table — autocorrelation-flavored, i.e. the
cipher's PATTERSON MAP (crystallography's autocorrelation-from-diffraction). Design
criterion in crystal language: a primitive is secure when its diffraction pattern is flat
— no Bragg peaks above noise. Attackers are crystallographers; designers must build
perfect glass.

## E2 [VERIFIED-WITH-CORRECTIONS — see VERIFICATION §E2; prior art deflates novelty]: round
## constants are symmetry breakers, and G3-style analysis audits them

Arithmetization-oriented primitives (Poseidon/Rescue/Monolith/Anemoi class) are built
from exactly our objects: circulant/MDS linear layers (diagonalized by the crystal's
characters — the NTT basis), pointwise power maps (the evaluation-basis nonlinearity),
over our fields (BabyBear/Goldilocks/M31). Without round constants such a round function
commutes with a large symmetry group (dilations, subfield/invariant structures) —
invariant-subspace attacks live exactly there. The known role of round constants is to
break these symmetries; our G3 machinery (compute the symmetry group exactly, enumerate
its invariant channels via selection rules) is a PRINCIPLED AUDIT: verify the constants
reduce the round-function symmetry group to trivial, enumerating what survives. Neumann
inverted: proofs exploit forbidden channels; ciphers must have NO allowed ones.

## Three further transfers [GROUNDED in corpus]

1. Parameter hygiene transfers verbatim: exceptional-prime discriminator, disguise
   ceiling, nothing-up-my-sleeve provenance — for cipher fields AND constants
   (adversarial_parameter_mining.md applies to malicious constant selection).
2. The free-class cost model (crystal ISA / computability map, in flight) IS the AO
   design space: Poseidon-class designs are crystal-native programs; the map quantifies
   why they prove cheaply and where the boolean band-gap tax starts (S-box choices).
3. FS-quench energy barrier prices the transcript hash's grinding budget
   (fiat_shamir_quench.md) — a hash REQUIREMENT derived from our theory.

## What the theory does NOT give [honest fence]

No new cipher construction and no attack: the frame organizes and audits; security
arguments remain the field's own (wide-trail, algebraic degree, Groebner resistance).
If E1/E2 verify, the contribution is a design DICTIONARY + audit method, sequel-grade.
