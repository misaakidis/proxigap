# The "roots of two" family — analogies of the 2-power / doubling / squaring motif

*2026-07-22, orchestrator. Our object is the 2-power roots of unity mu_{2^k}; it sits at a
confluence of "two"-structures. Catalogued with the session's tagging discipline — the
last doubling analogy (fold=period-doubling) was a PUN (time-crystal audit), so tag hard.*

## EXACT (our object literally IS this)
1. WAVELETS / MULTIRESOLUTION ANALYSIS [EXACT, and under-noted — a gem]. The FRI fold
   tower IS a dyadic multiresolution decomposition: each fold = one level of an orthogonal
   (Haar-type) wavelet transform on the group; the decimation tower = Mallat's pyramid
   algorithm. "Decimation" is literally the wavelet/DSP term. Coefficient/evaluation <->
   approximation/detail. This is a real, citable structural identity we had not logged.
2. 2-ADIC VALUATION v_2(p-1) [EXACT, central]. "FFT-friendly / smooth" = v_2(p-1) >= k;
   mu_{2^k} is the 2-power torsion of F_p^x. The whole domain-design story is a 2-adic
   statement. (This is the TRUE content behind the retracted "forbidden C_{2^k}" pun.)
3. POWER-OF-TWO CYCLOTOMICS Q(zeta_{2^k}) [EXACT, already noted]. Literally the CRYSTALS-
   Kyber rings; our char-0 code lattice. Same object, restated.
4. RADIX-2 / DIVIDE-AND-CONQUER [EXACT]. Cooley-Tukey, binary Merkle trees, log_2 n
   recursion — the fold's combinatorial skeleton. Standard.

## GROUNDED-ANALOGY (a real mechanism, not identity)
5. THE DOUBLING MAP CONJUGACY [GROUNDED, pretty]. On the unit circle z->z^2 is conjugate
   (via exp) to x->2x mod 1 — the doubling map, the ARCHETYPAL ergodic/mixing map of
   dynamics (its symbolic dynamics = the binary shift). Our fold is the FINITE-FIELD shadow
   of the most chaotic map in dynamics. CAVEAT: "chaos/mixing" does NOT transfer — a finite
   set has no sensitive dependence; what transfers is the algebraic map, not the dynamics.
6. SU(2) / SPIN-1/2 / THE DOUBLET [GROUNDED via the fold doublet]. The +/-x fibre, the
   even/odd split, the polarization doublet — all the two-state degree of freedom the fold
   acts on. The double cover SU(2)->SO(3) is the "root of two" of quantum two-level systems.
7. THE SQUARING TRINITY [GROUNDED, from implications note]. x->x^2 as: fold (known smooth
   order, folds space), SHG (theta->2theta on light), VDF (unknown order, meters time).
   One map, three primitives, toggled by order-knowledge.
8. OCTAVE [PEDAGOGICAL-GROUNDED]. Frequency doubling 2:1 = the musical octave = SHG's
   theta->2theta. The ear's "same note higher" is the fold on pitch.

## PUN / NUMEROLOGY (flag and refuse)
9. PERIOD-DOUBLING / FEIGENBAUM [PUN, already caught]. Feigenbaum's 2^k-period cascade
   LOOKS like the tower but: (a) it is symmetry-BREAKING dynamical bifurcation vs our
   symmetry-PRESERVING coarse-graining; (b) the arrow is reversed (fold HALVES the domain;
   period-doubling DOUBLES the response period). Word-coincidence; do not use.
10. FERMAT PRIMES 2^{2^k}+1 / constructible polygons [NUMEROLOGY here]. Real 2-power number
    theory (Gauss's 17-gon) but no bridge to our soundness; shares only "2-power".

## THE OTHER "root of two": sqrt(2) / incommensurability [SEPARATE, tag OPEN]
sqrt(2) (irrational, the diagonal) is a DIFFERENT "root of two". Possible faint contact:
the rate/blowup and the Johnson radius involve sqrt's; the "critical scale s=sqrt(p)" in
the retired R3 corner (NAME.md) was a genuine sqrt. Not obviously load-bearing; flag OPEN,
do not force.

## Synthesis
Our object lives where FOUR exact "two"-structures coincide: 2-power roots of unity
(algebra), 2-adic valuation (number theory), dyadic multiresolution/wavelets (analysis/
DSP), radix-2 recursion (computation). The wavelet identity (#1) is the most valuable
un-logged one. The doubling-map conjugacy (#5) is the prettiest honest analogy. Everything
"period-doubling" is a known pun. The paper can state #1-#4 as fact; #5-#8 as tagged
analogy; #9-#10 stay out.

## Round 2 (dialogue): further entries

11. THE x^2 DICHOTOMY: FOLD vs FROBENIUS [EXACT, instructive]. In odd characteristic,
    x->x^2 is 2-to-1 — the fold. In characteristic 2, the SAME formula is the Frobenius
    automorphism — bijective, additive-linear, a SYMMETRY. One map, two worlds: the
    multiplicative/additive (G2) dichotomy read off a single formula. Our branch uses x^2
    as an operation; the binary branch IS x^2 as a symmetry.
12. SQUARES, THE QUADRATIC CHARACTER, RECIPROCITY [EXACT-adjacent]. The fold's image =
    the squares; membership is tested by the order-2 (quadratic) character; quadratic
    reciprocity is the law of that character — number theory's primordial "two". Our
    2-power tower is the 2-part of the cyclotomic edifice that generalizes it. Centrosymmetry
    (+/-1) = the parity/order-2 character = the same two.
13. FERMAT'S TWO SQUARES = SMOOTHNESS AT k=2 [EXACT, lovely]. mu_4 subset F_p iff
    p == 1 mod 4 iff p = a^2 + b^2 (splits in Z[i]). Our admissibility ladder v_2(p-1) >= k
    has Fermat's Christmas theorem as its first nontrivial rung; each further k = splitting
    one level higher in the 2-cyclotomic tower.
14. THE NYQUIST TWO = THE MELTING-CURVE TWO [EXACT; + one OPEN question]. 2w syndromes for
    w unknowns (Prony/Nyquist pairing: each spike needs two measurements). The melting
    curve's factor 2 IS the sampling theorem's 2. OPEN: is the opacity price ~2 (cost of
    linearity, Ancheta) the SAME two — and is the v=1 law's half-threshold (route 2->1)
    precisely "beating Nyquist with structure"? Candidate one-line lemma; verify before use.
15. THE TWO TWO-SYSTEMS AND THE BOOLEAN TAX [structural, sharp]. Multiplicative two:
    mu_{2^k} torsion (our crystal). Additive two: base-2 positional digits (bits). The
    machine's expensive bit-decomposition is TRANSLATION BETWEEN THE TWO GREAT TWO-SYSTEMS
    — same "2", inc

## More (round 2, fast) — tagged
EXACT: binary/base-2 (butterfly network = hypercube {0,1}^k, bit-reversal); tensor powers
(C^2)^{⊗k} = k qubits (mu_{2^k} = k-qubit basis; fold = partial trace); dyadic tree / 2-adic
boundary (Merkle IS this tree); paperfolding/dragon-curve + Thue-Morse (2-automatic; fold a
strip = literal decimation).
GROUNDED: binary search/bisection; AGM (Gauss, pair-and-fold, quadratic conv.); EC point
doubling [2]P (ECFFT); square-and-multiply exponent ladder; dyadic mesh refinement.
SQRT(2) VEIN: Pythagorean incommensurability [weak, open]; A4/ISO-216 paper (sqrt2 = the
fold-invariant rectangle — the one real sqrt2+fold meeting); silver ratio/Pell [numerology].
PUNS OUT: "root" homonym (Merkle root vs root of unity); Cayley-Dickson doubling
(R->C->H->O dims 1,2,4,8 — shares only "dimension doubling").
PICKS for paper: hypercube/bit-reversal identity + tensor-power/k-qubit identity (both
EXACT); paperfolding as epigraph. (Round-1 gem: wavelets/MRA.)

## Round 3-4 (fast) — tagged
R3 EXACT: Hadamard/Walsh transform (2^k ±1 matrix, H_k=H_1⊗H_{k-1}; boolean-sibling of our
NTT over {±1}^k); Kronecker/tensor recursion (A^⊗k; Cooley-Tukey = Kronecker factorization);
Cantor set/dyadic intervals; two's-complement ring Z/2^k.
R3 GROUNDED: binary fission (1->2->4 growth front); half-life/exp decay (anneal schedule);
single-elimination bracket (aggregation tree, log2 n rounds); Galton/Pascal mod 2 (Sierpinski).
R3 SQRT2/music: tritone = sqrt2 (splits octave); equal temperament = 12th root of 2.
R4 EXACT: Gray code (single-bit-change ordering of {0,1}^k — the fold's boundary structure);
Reed-Muller codes RM(r,k) on 2^k points (the boolean-domain cousin of RS — the additive/
Binius branch's home); Hamming/hypercube distance; fast Walsh-Hadamard = the boolean NTT.
R4 GROUNDED: butterfly effect namesake (Lorenz) vs FFT butterfly [PUN-adjacent, flag];
successive approximation ADC (bit-by-bit halving = binary search in hardware); mipmaps
(dyadic image pyramid = wavelet/MRA in graphics, EXACT-ish).
R4 SQRT2: diagonal of the unit square; RMS/root-mean-square (the "2" in L2 norm; the Johnson
radius lives in L2 — faint but real contact); standard deviation.
PUNS OUT (running): Merkle-root homonym; Cayley-Dickson; I Ching 64; binary stars; two cultures.
NET PICKS (all rounds) for paper: [EXACT] wavelets/MRA, hypercube/bit-reversal, k-qubit
tensor power, Hadamard/Walsh (bits-vs-field theme), Reed-Muller (the additive-branch cousin).
Epigraph: paperfolding. The rest = ledger color.

## Cybersecurity "root of two" — the sqrt-of-space / birthday family
THE cryptographic root of two [EXACT]: security often = SQUARE ROOT of the naive space.
2^{n/2} is the recurring wall:
- Birthday bound: collisions appear at ~2^{n/2} (why 256-bit hash = 128-bit collision sec).
- Meet-in-the-middle: split the cipher in half, 2^{n/2} time+memory (double-DES = 2^{57},
  not 2^{112}) — cryptanalysis's own FOLD (halve the exponent by splitting in two).
- Baby-step/giant-step & Pollard rho (discrete log): sqrt(group order) = 2^{n/2}.
- Grover (quantum preimage): 2^{n/2} — the quantum root of two (BHT collision: 2^{n/3}).
All the same phenomenon: the square root of the search space is the real security level.
Ties to our quantum audit (notes/quantum_core_audit.md): the 2λ digest rule IS "double n
to beat the birthday/Grover root-of-two".

## THE RHYME with our theory [GROUNDED-ANALOGY, check-worthy]
The birthday bound is an ONSET-OF-COLLISION threshold; our MELTING CURVE is also an
onset-of-collision threshold (below it: unique decoding, no list; above it: codewords
collide in the ball, Lambda_max > 1 = list ambiguity begins). And our whole theory COUNTS
collisions (Lambda_max = list/collision count; capacity law = Poisson onset of collisions;
exceptional primes = anomalous-collision wavelengths). So cryptography's root-of-two
(collisions at sqrt(N)) and our melting curve (list-ambiguity onset) are both
"birthday problems" — but for DIFFERENT ensembles (random hash outputs vs code geometry on
mu_n). Mechanism differs; the SHAPE (a sharp collision-onset threshold) is shared. Honest
tag: grounded rhyme, not identity. Candidate framing: the melting curve is the code's
birthday bound; the proximity GAP says the onset is SHARP (a phase transition), which is
MORE than a generic birthday bound gives.

## Fresh security connections (not root-of-two)
- DATA-OBLIVIOUS by construction: the machine's control flow is fixed (arithmetic
  circuit, no data-dependent branches) => constant-time, side-channel-resistant by
  construction — a security FEATURE, already noted in crystalic ALU note.
- TRANSPARENCY: no trusted setup, public coins (no secret key anywhere) — supply-chain /
  ceremony risk eliminated; nothing-up-my-sleeve provenance (the mining-defense note).
- The CONCENTRATION principle (crystalware_v2): all cryptographic trust in ONE swappable
  glass component => minimal, auditable attack surface; swap the glass if it falls.
