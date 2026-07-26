#!/usr/bin/env python3
"""I/N for the self-dual configuration, vectorised -- reaches n = 256.

THE_QUESTION_curve_energy_as_a_self_dual_incidence.md poses

    POINTS  Q_G = {(u+u', uu') : u,u' in G} ,   N = |Q_G| = n(n+1)/2
    LINES   l_{W,pi} : y = (W-1)x + (pi - W^2 + W)   for each (W,pi) in Q_G
    I       = # incidences  =  #{(u2,u3,v1,v2) in G^4 : A + (u2+u3)(W-1) - u2 u3 = 0}
              with W = v1+v2 , A = v1 v2 - W^2 + W .

Completing the square in (u2,u3) collapses this to a HYPERBOLA condition:

    (u2 - c)(u3 - c) = D ,      c = v1 + v2 - 1 ,      D = (v1 - 1)(v2 - 1) ,

since A + c^2 = v1 v2 - W + 1 = (v1-1)(v2-1).  That turns an O(n^4) scan into O(n^3): for each
(v1,v2) and each u2 with u2 != c, u3 is DETERMINED as c + D/(u2-c), and one only tests u3 in G.

The restricted count (adding v3 = u2 + u3 - c in G) must equal R_3 / n exactly.

Usage: python3 experiments/self_dual_incidence_count.py [n ...]
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu, R3


def inv_table(p):
    """multiplicative inverses mod p, via the standard linear recurrence."""
    inv = np.zeros(p, dtype=np.int64)
    inv[1] = 1
    for i in range(2, p):
        inv[i] = (p - (p // i) * inv[p % i] % p) % p
    return inv


def incidences(n, p, chunk=256):
    U = mu(n, p).astype(np.int64)
    inG = np.zeros(p, dtype=bool)
    inG[U] = True
    inv = inv_table(p)

    v1 = np.repeat(U, n)
    v2 = np.tile(U, n)
    c = (v1 + v2 - 1) % p
    D = ((v1 - 1) * (v2 - 1)) % p

    I = 0
    Ires = 0
    for lo in range(0, n * n, chunk):
        cc = c[lo:lo + chunk][:, None]              # (m,1)
        DD = D[lo:lo + chunk][:, None]
        t = (U[None, :] - cc) % p                   # (m,n)  = u2 - c
        nz = t != 0
        u3 = (cc + DD * inv[t]) % p                 # determined partner (t=0 rows masked by nz)
        hit = nz & inG[u3]
        I += int(hit.sum())
        v3 = (np.broadcast_to(U[None, :], t.shape) + u3 - cc) % p
        Ires += int((hit & inG[v3]).sum())

        # D = 0 rows: the condition degenerates to u2 = c or u3 = c
        z = np.flatnonzero(D[lo:lo + chunk] == 0)
        for r in z:
            cr = int(c[lo + r])
            if not inG[cr]:
                continue
            # the main loop already covered  u3 = c, u2 in G\{c}  (it sets u3 = cc when D = 0);
            # what is missing is the branch  u2 = c, u3 arbitrary in G  -- n solutions.
            I += n
            # for those, v3 = u2 + u3 - c = u3 in G always
            Ires += n
    return I, Ires


def main(ns):
    for n in ns:
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        I, Ires = incidences(n, p)
        N = n * (n + 1) // 2
        r3 = R3(n, p)
        D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
        print(f"n={n:4d} p={p:6d}:  N={N:7d}   I={I:10d}   I/N={I/N:6.2f}"
              f"   restricted={Ires:10d}  R_3/n={r3//n:10d}"
              f"  {'MATCH' if Ires == r3 // n else 'MISMATCH'}"
              f"   spurious={I/max(1,Ires):.3f}   Exc={r3-D3}")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [16, 32, 64])
