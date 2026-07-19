"""FALSIFIED: my claim that the open side (A<1) carries no information.

I claimed: at A << 1 the max fiber is a small integer, so "is it poly?" is
trivially yes and the regime is uninformative -- hence the experimental program
on (K) is complete.  That conflated "the MAX is uninformative" with "the REGIME
is uninformative".  It is false.

THE RIGHT STATISTIC IS THE COLLISION COUNT, and it is sharpest exactly where the
max is useless.  Annealedness predicts

    #{z != 0 : X_z >= 2}  ~  C(s,m)^2 / (2 p^w)     (Poisson / birthday)

MEASURED (12 configs, all A < 1): observed/predicted is NOT ~1, and is not noise
-- it is a clean monotone signal, growing as A -> 0, reproducible at every s:

    s=16:  A=.195 -> 1.18 | A=.080 -> 2.07 | A=.039 -> 5.34
    s=20:  A=.783 -> 0.57 | A=.349 -> 0.95 | A=.121 -> 1.72
    s=24:  A=.722 -> 0.56 | A=.510 -> 0.76 | A=.210 -> 1.54

So the open side is richly informative.  Claim FALSIFIED.

DIAGNOSIS -- AND A SECOND ERROR OF MINE.  The excess is condensate-type.  At
(s,p,w,m) = (16,577,2,8), among 1576 colliding pairs with z != 0:

    * 0 violations of collision separation (|M xor M'| > 2w = 4)  -- theorem holds;
    * 97.0% sit at the MINIMAL difference |M xor M'| = 8, rest at 12;
    * only EVEN j = |A| = |B| occurs (j = 4, 6; no j = 3 or 5) -- the
      Sivek/Lam-Leung even-size signature of 2-power vanishing sums.

A collision M = T u A, M' = T u B with E_w(A) = E_w(B) sits at
E_w(T) + E_w(A), which is generally NOT zero.  So condensate coincidences spread
over ALL z through the shared part T, and "exclude z = 0" is not a condensate
removal.  Mine wasn't.  The correct removal is by symmetric-difference structure.

UPSHOT (reverses my previous conclusion).  Enumeration on the open side IS
informative, provided the null is the STRUCTURED one,
    P = sum_j C(s-2j, m-j) * G_j          (gas_pair_lemma.md factorisation)
rather than plain Poisson.  The experimental program on (K) is NOT complete; what
is exhausted is the max-fiber statistic, not the regime.
"""
