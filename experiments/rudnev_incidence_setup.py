#!/usr/bin/env python3
"""Applying Rudnev to the sumset-difference form: the reduction, and where it loses the factor n.

THE REDUCTION (exact).  A multiset {a,b,c} in mu_n has (e1,e2) = (s,e).  Drop one element, say c;
the remaining pair gives the point

    P{a,b} = ( sigma, pi~ )  with  sigma = a+b ,  pi~ = ab - (a+b)^2  =  -(a^2+ab+b^2)

    -- the EISENSTEIN form again --  and the point set is  Qt = { P{a,b} : a,b in mu_n },
    |Qt| = n(n+1)/2 (the map is injective: sigma and pi~ recover ab).

CLAIM:  P{a,b} lies on the LINE  L(s,e) :  pi~ = -s*sigma + e   <==>  ab + (s-a-b)(a+b) = e,
i.e. <==> the triple {a, b, s-a-b} has e1 = s and e2 = e.  So a multiset of mu_n gives THREE
points of Qt on ONE line (drop each element in turn), and the parabola family in (sigma,pi)
becomes a LINE family after pi -> pi - sigma^2.

So the syndrome fibre count is a point-line incidence count -- EXCEPT for one thing:

    |Qt ∩ L(s,e)|  =  3 h(s,e)  +  SPURIOUS ,

where the spurious points are pairs {a,b} in mu_n whose complement s-a-b does NOT lie in mu_n.
Dropping the membership condition is exactly what an incidence theorem must do.  This script
measures how big that loss is, and checks the Rudnev hypotheses.

Usage: python3 experiments/rudnev_incidence_setup.py [n ...]
"""
import sys, os
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def main(ns):
    for n in ns:
        p = next(q for q in range(n * n + 1, 4 * n * n, n) if isprime(q))
        U = mu(n, p).tolist()
        Uset = set(U)

        # (0) Rudnev hypothesis check: max collinear points on the parabola Gamma = {(t,t^2)}
        #     a line meets a conic in <= 2 points, so k = 2.  Verify.
        pts = [(t, t * t % p) for t in U]
        kmax = 0
        for i in range(min(n, 24)):
            for j in range(i + 1, min(n, 24)):
                (x1, y1), (x2, y2) = pts[i], pts[j]
                cnt = sum(1 for (x, y) in pts
                          if (y - y1) * (x2 - x1) % p == (y2 - y1) * (x - x1) % p)
                kmax = max(kmax, cnt)
        print(f"\n=== n={n}  p={p} ===")
        print(f"  (0) max collinear points on Gamma (sampled lines): k = {kmax}   [Rudnev's k]")

        # (1) the point set Qt
        Qt = {}
        for i in range(n):
            for j in range(i, n):
                a, b = U[i], U[j]
                sig = (a + b) % p
                pit = (a * b - (a + b) ** 2) % p
                Qt[(sig, pit)] = Qt.get((sig, pit), 0) + 1
        print(f"  (1) |Qt| = {len(Qt)}   expected n(n+1)/2 = {n*(n+1)//2}"
              f"   {'OK' if len(Qt)==n*(n+1)//2 else 'COLLISIONS'}")

        # (2) the line correspondence, and the split into structured vs spurious
        #     line L(s,e): pi~ = -s sigma + e.  A point (sig,pit) is on it iff e = pit + s*sig.
        #     structured  <=>  s - sig in mu_n.
        struct = defaultdict(int)     # (s,e) -> # points of Qt on L with complement in mu_n
        spur = defaultdict(int)       # ... with complement NOT in mu_n
        for (sig, pit) in Qt:
            for s in range(p):
                e = (pit + s * sig) % p
                if (s - sig) % p in Uset:
                    struct[(s, e)] += 1
                else:
                    spur[(s, e)] += 1
            if len(Qt) > 600:         # keep the O(|Qt| p) loop affordable
                break
        if len(Qt) <= 600:
            tot_s = sum(struct.values()); tot_p = sum(spur.values())
            print(f"  (2) over all {p} lines through each of {len(Qt)} points:")
            print(f"      structured incidences (complement in mu_n) = {tot_s}"
                  f"   = 3 * #multisets = {3*(n*(n+1)*(n+2)//6)}"
                  f"   {'OK' if tot_s == 3*(n*(n+1)*(n+2)//6) else 'MISMATCH'}")
            print(f"      spurious incidences                        = {tot_p}")
            print(f"      spurious / structured = {tot_p/max(1,tot_s):.1f}"
                  f"   (predicted ~ p/n - 1 = {p/n-1:.1f})")
            # sum over lines of (structured)^2 should reproduce 9 * sum_z h^2
            S2 = sum(v * v for v in struct.values())
            hsum = defaultdict(int)
            for i in range(n):
                for j in range(i, n):
                    for k in range(j, n):
                        a, b, c = U[i], U[j], U[k]
                        hsum[((a+b+c) % p, (a*b+b*c+c*a) % p)] += 1
            H2 = sum(v * v for v in hsum.values())
            print(f"      sum_lines (structured)^2 = {S2}   9 * sum_z h^2 = {9*H2}"
                  f"   {'MATCH' if S2 == 9*H2 else 'MISMATCH'}")
            T2 = sum((struct[k] + spur.get(k, 0)) ** 2 for k in set(struct) | set(spur))
            print(f"      sum_lines |Qt ∩ L|^2 (what an incidence theorem sees) = {T2}")
            print(f"      ratio to the structured quantity 9*sum h^2: {T2/(9*H2):.1f}x"
                  f"   -> THE LOSS")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [8, 16])
