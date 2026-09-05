"""O026 §75 -- THE ARCHIMEDEAN CONSTRAINTS: a mean identity, safety at rung 2, a second proof of
§73, and a flatness bound on any exact zero.

All of this is over C: no ring at 2, no prime above 3.  The only role of 3 is that sigma3 is a
Galois automorphism, so its orbit on the embeddings closes.

 (a) MEAN IDENTITY.  For a pair-free T in Z/2h (no two elements h apart), |T| = n, f = e1(T):
     the h Galois embeddings tau of Q(zeta_{2h}) satisfy   (1/h) sum_tau |f_tau|^2 = n.
     [ sum over ALL c in Z/2h of |f(w^c)|^2 = 2h n; the even c give sum_{c'} |f(w^{2c'})|^2 =
       h #{(t,t'): t = t' mod h} = h n by pair-freeness; the odd c ARE the embeddings. ]
 (b) SAFETY AT RUNG 2.  e2(T) != 0 for every pair-free T with |T| >= 2.  [ e2 = 0 makes
     f^2 = p2 = sum zeta^{2t}, a sum of n distinct roots of unity, so |f_tau|^2 <= n for every
     tau; by (a) equality throughout, so |p2|_tau = n, so all zeta^{2t} coincide, so all t
     coincide mod h, so (pair-free) n = 1. ]
 (c) A SECOND PROOF OF §73.  e3(T) = 0 is 2 sigma3(f) = f (3 p2 - f^2).  Full-like means p2 = 0,
     so 2 sigma3(f) = -f^3; at an embedding maximising M = |f|_tau, 2M >= |f|_{tau sigma3} * ... :
     2 |f|_{tau sigma3} = M^3 and |f|_{tau sigma3} <= M, so M^2 <= 2; with (a), n <= M^2 <= 2.
 (d) FLATNESS.  If e3(T) = 0 then |f_tau|^2 <= 3n + 2 for EVERY embedding: at the maximising tau,
     2M >= 2|f|_{tau sigma3} = |f (3p2 - f^2)|_tau >= M (M^2 - 3n) since |p2| <= n.
     With (a) this says an exact zero's e1 is a FLAT +-1 polynomial: ||f||_inf^2 <= 3 ||f||_2^2 + 2.

WHAT THIS HARNESS ASSERTS
 (1) the mean identity (a), exactly, at h = 8..64;
 (2) the Newton form 2 sigma3(e1) = e1 (3 p2 - e1^2) of e3 = 0, exactly over Z, and that the two
     sides differ by 6 e3 in general: 2 sigma3(e1) - e1(3p2 - e1^2) = 6 e3;
 (3) e2 != 0 on random pair-free T with |T| >= 2 (the content of (b));
 (4) how much (d) excludes: the fraction of random pair-free T with max |f_tau|^2 <= 3n+2 falls
     from 77% at h = 16 to 14% at h = 64 -- the bound is a real, and tightening, constraint.
Run: python3 experiments/o026bl_archimedean.py     (~1 minute)
"""
import os, sys, random, cmath
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026az_reverse_direction import negmul, mono, esym
rng = random.Random(75)
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def rand_T(h, d=.5): return [s + h * rng.randrange(2) for s in range(h) if rng.random() < d]

for h in (8, 16, 32, 64):
    w = [cmath.exp(2j * cmath.pi * c / (2 * h)) for c in range(2 * h)]
    n_ok = 0
    for _ in range(40):
        T = rand_T(h)
        if len(T) < 2: continue
        vals = [abs(sum(w[(c * t) % (2 * h)] for t in T)) ** 2 for c in range(1, 2 * h, 2)]
        assert abs(sum(vals) / h - len(T)) < 1e-6                              # (1)
        f = e1(T, h); f3 = negmul(negmul(f, f, h), f, h)
        lhs = 2 * sig3(T, h); rhs = negmul(f, 3 * p2(T, h) - negmul(f, f, h), h)
        assert np.array_equal(lhs - rhs, 6 * esym(T, 3, h))                    # (2)
        assert esym(T, 2, h).any()                                             # (3)
        n_ok += 1
    print("(1)-(3) h = %2d: mean |e1|^2 = |T| over the %d embeddings; 2 sigma3(e1) - e1(3p2 - e1^2) "
          "= 6 e3 exactly; e2 != 0 -- on %d random pair-free T" % (h, h, n_ok))
print("(1)-(3) => (a) the mean identity, (b) SAFETY AT RUNG 2, (c) the archimedean proof of §73  [P]")
for h in (16, 32, 64):
    w = [cmath.exp(2j * cmath.pi * c / (2 * h)) for c in range(2 * h)]
    tot = ok = 0; acc = 0.0
    for _ in range(1500):
        T = rand_T(h)
        n = len(T)
        if n < 3: continue
        M2 = max(abs(sum(w[(c * t) % (2 * h)] for t in T)) ** 2 for c in range(1, 2 * h, 2))
        tot += 1; ok += (M2 <= 3 * n + 2); acc += M2 / n
    print("(4) h = %2d: %5d random pair-free T; %5.1f%% satisfy the flatness bound max|e1|^2 <= 3n+2; "
          "mean max|e1|^2 / n = %.2f" % (h, tot, 100 * ok / tot, acc / tot))
print("(4) => an exact zero must be flat; the constraint tightens with the conductor.")
print("Safety(3) is not proved; the prize is not proved.")
