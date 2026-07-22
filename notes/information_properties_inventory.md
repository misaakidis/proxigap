# Information properties of the crystal (inventory, by determinant)

*2026-07-22, orchestrator. What information properties the crystal mu_n governs, organized
by WHICH structural feature sets each, honestly tagged. [THM]/[MEASURED]/[CONJECTURE] = the
contribution; [IT-lens] = information-theoretic reading (delimits, does not decide — the "IT
lens" caveat); [ANALOGY] = framing. Extends crystal_groups_and_information.md.*

## A. From the CYCLIC / SMOOTH structure (order n = 2^k, roots of unity)
1. THE TRANSFORM (NTT) [THM/def]: diagonalizes the cyclic group algebra; coefficient<->value.
2. MDS DISTANCE / ERASURE RECOVERY [THM, standard]: RS on mu_n is MDS (distance n-k+1); any
   k evaluations determine the codeword => DELOCALIZATION / the "digital hologram" property
   => the AME/MDS/RS perfect-tensor bridge.
3. COMPRESSION (Diamantane) [THM]: syndrome length 2w*log2 p + O(1) condensate index;
   overhead ratio ~ log n / 2H; lossless above the melting curve.
4. RIGIDITY -> LIST SIZE / GAPS [THM]: the fold/RG tower + norm rigidity => Lambda_max
   (worst-case list size), the MELTING CURVE, and PROXIMITY GAPS past Johnson. (The core.)

## B. From the FROBENIUS / GALOIS action (f = ord_n(p))
5. LIST-DECODING GAIN / the "missing log n" [THM, delineation]: equals f = ord_n(p);
   f=1 <=> n|p-1 <=> complete splitting <=> FFT-friendly (extremal).
6. SPLITTING PATTERN [EXACT]: how X^n-1 factors over F_p => the "incomplete NTT" degree =>
   the cross-field appearances (Kyber f=2, Circle f=2 twist).

## C. From the ANTIPODE -1 in mu_n (centrosymmetry)
7. FORBIDDEN (ODD) CHANNELS [THM, selection rule]: soundness by nonexistence of odd
   cross-response, via character orthogonality.

## D. INFORMATION-THEORETIC readings (IT lens: delimits, does not decide)
8. SOPHISTICATION O(1) / TWO-PART MDL [IT-lens, grounded on mdl note]: the condensate =
   the O(1) model (Kolmogorov minimal sufficient statistic), the gas = irreducible
   randomness; Diamantane = a Rissanen two-part code. Opacity price = the cost of linearity
   (Ancheta).
9. OPACITY [IT-lens]: perfect crystals are informationally opaque; the overhead ratio
   ~ log n / 2H is the opacity price. Shannon-optimal <=> C1.
10. SELF-AVERAGING [CONJECTURE, C1]: quenched = annealed over the prime ensemble up to a
    classified sparse exceptional family = "no glass phase". Whether the code self-averages
    IS an information property (the residue conjecture).
11. CAPACITY [MEASURED]: the gas dies at the annealed boundary (Poisson-exact capacity law)
    = the information capacity of the domain at a given rate.

## E. SECURITY / DEPLOYMENT (information-theoretic security)
12. SOUNDNESS ERROR / SECURITY BITS [THM/def]: per-query error ~ degree/|F|; the melting-
    curve envelope; the base-vs-extension ledger (bits per query).
13. POST-QUANTUM IMMUNITY [GROUNDED]: the arithmetic core is a COUNTING fact (no hidden
    structure to attack); Shor finds nothing (opacity). Information-theoretic, not
    computational.
14. COLLISION ONSET / BIRTHDAY BOUND [ANALOGY-grounded]: the melting curve is the code's
    birthday bound; the proximity GAP says the onset is SHARP (a phase transition).
15. DEFECT UNMINABILITY [MEASURED]: planted-defect fields are effectively impossible
    (disguise ceiling + discriminator + provenance); defender wins.

## The honest split
- THE CONTRIBUTION: 4,5,7 (rigidity/list/gaps, delineation, selection rule) + the artifacts
  (2,3) + C1 (10). These are the paper.
- IT-LENS readings (8,9,11): grounded but "IT delimits, does not decide" — they FRAME the
  results, they are not new theorems.
- SECURITY (12-15): deployment consequences, grounded/measured.
- ANALOGY (14, the birthday rhyme; the holographic reading of 2): connective tissue.
Every information property traces to a structural determinant: the cyclic order (transform,
compression, rigidity), the Frobenius order f (list gain, splitting), or the antipode
(forbidden channels) — plus the prime-ensemble disorder (self-averaging/capacity).

## One line
Beyond transform/list/gaps/forbidden-channels, the crystal governs: MDS distance and the
holographic delocalization, compression and its opacity price, the sophistication/two-part
structure, self-averaging and capacity, and the security properties (soundness bits, PQ
immunity, collision onset, defect unminability) — each traceable to the cyclic order, the
Frobenius order f=ord_n(p), the antipode, or the prime-ensemble disorder.
