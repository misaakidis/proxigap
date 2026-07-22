# What is a hidden crystal?

*2026-07-22, orchestrator. User: "reciprocal lattice is enough. what is a hidden crystal?"
Yes — finding a hidden crystal needs only spot POSITIONS (the reciprocal lattice), never
the phases (the phase problem is irrelevant to period-finding). Tags per admissibility.*

## Definition [EXACT — it is the geometric form of the Hidden Subgroup Problem]
A HIDDEN CRYSTAL is a periodic structure — a lattice / sublattice H <= G — whose PERIOD
(lattice constant / H itself) is SECRET, and which you can INTERACT with but not DIRECTLY
OBSERVE: you have ORACLE access to a function that is periodic on H (constant on its
cosets), and the task is to FIND H. Contrast an OPEN crystal (explicit, structure
displayed). "Hidden" = presented implicitly, through queries, not shown.
It may be EXPONENTIALLY LARGE (huge domain) => you cannot tabulate it, only DUALIZE it
(diffract to read the reciprocal lattice H^perp, from which H follows). Quantumly, only
superposition can hold it.

## Where secrets live
To HIDE a secret = encode it as a hidden crystal's period. To FIND it = DUALIZE (Shor's
operation: reciprocal-lattice extraction). Cryptographic hardness = "hidden crystals are
hard to dualize classically" (you would need exponentially many samples). So a hidden
crystal is the geometric object in which a secret is stored, and dualization is the act
that cracks it.

## Two kinds of hiding [the important honest distinction]
1. HSP-HIDDEN (implicit period via oracle): the period is hidden by being IMPLICIT. Shor
   DUALIZES it fast (abelian HSP) => factoring, discrete log FALL. This is Shor's prey.
2. NOISE-HIDDEN (LWE): a lattice buried in ERROR — the secret is which lattice point is
   closest, hidden by added noise. This is NOT an abelian HSP; Shor does NOT break it =>
   the basis of POST-QUANTUM crypto (the CRYSTALS-Kyber lattices). (Our C1 / arithmetic
   self-averaging is the mu_n-analogue of this hardness, per pq_crystals_connections.md.)
So "hidden crystal" splits by HOW it is hidden: implicitness (Shor-breakable) vs noise
(Shor-resistant). Same word, two security fates.

## Contrast with OUR crystal [the payoff]
mu_n is an OPEN crystal: period KNOWN (chosen, n | p-1), structure DISPLAYED (nothing-up-
my-sleeve), explicitly held (poly-size). There is NO hidden crystal anywhere in the machine
=> nothing to dualize => Shor has no prey => PQ security by OPACITY. The machine COMPUTES
on open crystals and HIDES nothing; secrets (if any) are concealed by the GLASS (hashing /
ZK), not by a hidden lattice. That is why the arithmetic core is factorization-free and
Shor-immune (can_we_do_shor.md, encryption_and_factorization.md).

## One line
A hidden crystal is a periodic structure whose lattice is secret and reachable only through
oracle queries — the geometric form of the hidden-subgroup problem, the vessel in which
secrets are stored; dualization (diffraction / Fourier) cracks the implicit-period kind
(Shor), noise hides the LWE kind (post-quantum), and OUR machine keeps no hidden crystal at
all, which is exactly why Shor finds nothing to do.
