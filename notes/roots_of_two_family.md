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
