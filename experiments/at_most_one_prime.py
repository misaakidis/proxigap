#!/usr/bin/env python3
"""ITEMS 1, 3, 4 of the double-report follow-up.

  --lemma    (1) the At-Most-One-Prime Lemma's arithmetic (a)-(e), and -- contrary to
                 the note's scope paragraph -- a DIRECT empirical test of the lemma at
                 m = 16, because the threshold is S^{phi/4}, which is 19^4 = 130,321
                 there and the census primes are 15x above it.
  --packing  (3) the asymmetric packing bound on X_max: exact sphere-packing, an attempt
                 to reproduce 2^134.9, and what tightening is available elementarily.
  --closure  (4) measured closure rates against the uniform-ternary model evaluated at
                 the MEASURED density, with same-orbit pairs separated out.

Exact integer arithmetic; floats only for reporting logarithms.
"""

import argparse
import itertools
import os
import sys
from collections import Counter
from math import comb, log, log2

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exceptional_primes_batch import (  # noqa: E402
    f_class, is_prime, order_elem, primes_1_mod, ternary_solutions,
)
from orbit_verdict_checks import norm_exact  # noqa: E402


# ------------------------------------------------------------------ (1) lemma


def lemma():
    print("=" * 78)
    print("(1) THE AT-MOST-ONE-PRIME LEMMA — arithmetic, then a direct test")
    print("=" * 78)
    print("  The derivation, restated so the exponent is visible:")
    print("    |N(sigma_d)| <= S^{phi/2};  two distinct rational primes of the family")
    print("    dividing (sigma_d) give p1*p2 <= S^{phi/2};  so if both exceed S^{phi/4}")
    print("    the product exceeds S^{phi/2}.  THRESHOLD = S^{phi/4}, i.e. S^32 at the")
    print("    prize (phi = 128) -- the note's exponent is right -- but S^4 at m = 16.")
    print()

    phi, logp = 128, 255.5
    print("  (a) HARD MAXIMUM OF S AT THE PRIZE")
    print("      d = c - c0, c ternary of length 128, c0 = e_0: d_0 in {-2,-1,0} so")
    print("      d_0^2 <= 4, and the other 127 coordinates contribute <= 1 each.")
    Smax = 4 + 127
    print(f"      S <= 4 + 127 = {Smax}   -> threshold {Smax}^32 = 2^{32*log2(Smax):.3f}")
    print(f"      against p ~ 2^{logp}: MARGIN {logp - 32*log2(Smax):.2f} bits   "
          f"[note claims 2^225.07 and 30 bits]  -> "
          f"{'CONFIRMED' if abs(32*log2(Smax) - 225.07) < 0.02 else 'MISMATCH'}")
    print("      SHARPENING: S = 131 needs c_0 = -1 AND all 127 other coordinates")
    print("      nonzero, i.e. wt(c) = 128 -- EVEN, so f_c = 0 and it is not an agent.")
    for c0v, lab in ((-1, "c_0 = -1"), (0, "c_0 = 0"), (1, "c_0 = +1")):
        wt = 127
        S = (wt - 1) + 4 if c0v == -1 else (wt + 1 if c0v == 0 else wt - 1)
        print(f"        max over CONTRIBUTING agents, {lab}, wt(c) = 127: S = {S}")
    print(f"      so S <= 130 over agents with f_c > 0 -> threshold "
          f"2^{32*log2(130):.3f}, margin {logp - 32*log2(130):.2f} bits")
    print()

    print("  (b) TYPICAL S")
    eg = 1.7810724179901979
    floor = 2 ** (2 * logp / phi)
    typ = eg * floor
    print(f"      p^(2/phi) = {floor:.4f};  e^gamma * that = {typ:.3f}")
    print(f"      threshold {typ:.2f}^32 = 2^{32*log2(typ):.3f}; margin "
          f"{logp - 32*log2(typ):.2f} bits   [note claims 2^154.3 and 101 bits] -> "
          f"{'CONFIRMED' if abs(32*log2(typ) - 154.3) < 0.15 else 'MISMATCH'}")
    print()

    print("  (c) THE AGENT COUNT")
    print(f"      3^128 = 2^{128*log2(3):.4f}   [note claims 2^202.87] -> "
          f"{'CONFIRMED' if abs(128*log2(3) - 202.87) < 0.01 else 'MISMATCH'}")
    print("      and it is a BIJECTION, not a bound: agents are d = c - c0 for ternary")
    print("      classes c != c0, so there are exactly 3^128 - 1 of them.  5^128 would")
    print("      be the count if agents were free quinary vectors; they are not.")
    print()

    print("  (d) FAMILY SIZE  *** THIS ONE DOES NOT LAND ***")
    pi256 = 256 - log2(256 * log(2))
    print(f"      pi(2^256) ~ 2^256 / ln(2^256) = 2^{pi256:.3f}")
    print(f"      primes = 1 mod 2^20 have density 1/phi(2^20), and phi(2^20) = 2^19,")
    print(f"      NOT 2^20.  The note divides by 2^20.")
    print(f"      family size = 2^{pi256:.3f} / 2^19 = 2^{pi256-19:.3f}   "
          f"[note claims 2^228.5]  -> OFF BY ONE BIT")
    print()

    print("  (e) DENSITY")
    dens = 128 * log2(3) - (pi256 - 19)
    print(f"      2^{128*log2(3):.3f} / 2^{pi256-19:.3f} = 2^{dens:.3f}   "
          f"[note claims 2^-25.63]  -> CORRECTED TO 2^{dens:.2f}")
    print(f"      the corrected density is SMALLER, so the density corollary is one bit")
    print(f"      STRONGER than claimed: at least 1 - 2^{dens:.2f} of admissible fields")
    print(f"      carry no agent.")
    print()
    return dens


def factorize(n):
    """Full factorisation of n <= ~2e10 (trial division then Pollard rho)."""
    fs = []
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        while n % q == 0:
            fs.append(q); n //= q
    d = 53
    while d * d <= n and d < 200000:
        while n % d == 0:
            fs.append(d); n //= d
        d += 2
    if n > 1:
        if is_prime(n):
            fs.append(n)
        else:                                  # Pollard rho
            import random
            def rho(v):
                if v % 2 == 0:
                    return 2
                while True:
                    x = random.randrange(2, v); y = x; c = random.randrange(1, v); g = 1
                    while g == 1:
                        x = (x * x + c) % v
                        y = (y * y + c) % v; y = (y * y + c) % v
                        g = __import__("math").gcd(abs(x - y), v)
                    if g != v:
                        return g
            st = [n]
            while st:
                v = st.pop()
                if v == 1:
                    continue
                if is_prime(v):
                    fs.append(v); continue
                g = rho(v); st.append(g); st.append(v // g)
    return sorted(fs)


def lemma_test(lo=2_000_000, hi=2_600_000, m=16, nfactor=200):
    """The note says the lemma is untestable at toy scale.  It is not: the threshold is
    S^{phi/4} = S^4 at m = 16, at most 19^4 = 130,321, and the census primes are 2e6 --
    fifteen times above it.  Two tests, the second decisive."""
    order = 2 * m
    print("=" * 78)
    print("(1') DIRECT TEST OF THE LEMMA AT m = 16 — the note calls this impossible")
    print("=" * 78)
    Smax = 4 + (m - 1)
    print(f"  at m = {m}: S <= {Smax}, threshold S^(phi/4) = {Smax}^4 = {Smax**4:,};")
    print(f"  census primes are >= {lo:,} = {lo/Smax**4:.1f}x the threshold, so the")
    print(f"  lemma APPLIES here and forbids any agent being claimed twice.")
    print()
    c0 = tuple([1] + [0] * (m - 1))
    primes = [p for p in range(lo + ((1 - lo) % order), hi, order) if is_prime(p)]
    seen, collisions, agents = {}, [], []
    for p in primes:
        x = order_elem(p, order)
        mult = [pow(x, i, p) for i in range(m)]
        for c in ternary_solutions(m, mult, p, mult[0] % p):
            if c == c0:
                continue
            d = tuple(a - b for a, b in zip(c, c0))
            if d in seen:
                collisions.append((d, sum(z * z for z in d), seen[d], p))
            else:
                seen[d] = p
                agents.append((d, p))
    inc = len(seen) + len(collisions)
    space = 3 ** m
    exp_birthday = inc * (inc - 1) / 2 / space
    print(f"  TEST A — collisions.  {len(primes)} primes, {inc:,} agent incidences over "
          f"a space of 3^{m} = {space:,} candidate agents.")
    print(f"    agents claimed by MORE THAN ONE prime: {len(collisions)}")
    print(f"    if agents were assigned to primes independently, the expected number of")
    print(f"    such collisions would be C(inc,2)/3^m = {exp_birthday:.2f}.")
    print(f"    -> the test has {'REAL' if exp_birthday > 3 else 'LITTLE'} power, and the "
          f"lemma {'HOLDS' if not collisions else 'IS VIOLATED'}.")
    print()
    print(f"  TEST B — exact factorisation of the norms of REAL agents (decisive).")
    print(f"    For each agent d found above, factor |N(sigma_d)| completely and count")
    print(f"    its prime factors exceeding the threshold S^4.  The lemma says <= 1.")
    import random as _r
    _r.seed(20260810)
    sample = agents if len(agents) <= nfactor else _r.sample(agents, nfactor)
    worst, bad, dist = 0, 0, Counter()
    for d, p in sample:
        S = sum(z * z for z in d)
        N = abs(norm_exact(list(d)))
        if N == 0:
            continue
        fs = factorize(N)
        big = [q for q in set(fs) if q > S ** 4]
        dist[len(big)] += 1
        worst = max(worst, len(big))
        if len(big) > 1:
            bad += 1
            print(f"      VIOLATION: S={S} thr={S**4:,} |N|={N:,} big primes {big}")
        assert p in fs, f"the claiming prime {p} does not divide N"
    print(f"    {len(sample)} agents factored; every claiming prime verified to divide "
          f"its norm.")
    print(f"    #prime factors above threshold, distribution: {dict(sorted(dist.items()))}")
    print(f"    maximum {worst}; violations {bad}  -> LEMMA "
          f"{'HOLDS' if bad == 0 else 'VIOLATED'}")
    print(f"    (a count of 0 means the claiming prime is itself BELOW S^4 for that")
    print(f"     agent, i.e. S is large enough that the threshold exceeds 2e6.)")


# ---------------------------------------------------------------- (3) packing


def ball_cost(n, w, R):
    """#ternary points at squared-Euclidean distance <= R from a point of weight w.
    A coordinate that is 0 has 2 unit moves (cost 1); a nonzero one has 1 unit move to 0
    (cost 1) and one sign flip (cost 4)."""
    tot = 0
    for a in range(0, min(w, R) + 1):                 # a nonzero coords -> 0
        for b in range(0, min(n - w, R) + 1):         # b zero coords -> +-1
            for fl in range(0, min(w - a, R // 4) + 1):   # fl sign flips
                cost = a + b + 4 * fl
                if cost > R:
                    continue
                tot += comb(w, a) * comb(w - a, fl) * comb(n - w, b) * (2 ** b)
    return tot


def packing():
    n = 128
    print("=" * 78)
    print("(3) THE ASYMMETRIC PACKING BOUND ON X_max")
    print("=" * 78)
    print("  The object, exactly.  A fibre is a set of TERNARY classes with a common")
    print("  syndrome; any two members differ by a nonzero element of L_p, and the")
    print("  Parseval gate forces S = sum (c_i - c'_i)^2 >= p^{2/phi} = 16.  Since")
    print("  S = ||c - c'||^2, the fibre is a code in {-1,0,1}^128 with MINIMUM")
    print("  SQUARED EUCLIDEAN DISTANCE 16, i.e. minimum Euclidean distance 4.")
    print("  Per coordinate the cost is 0, 1 or 4 -- the asymmetry the brief names.")
    print()
    print("  SPHERE PACKING.  ||.|| is a genuine metric, so balls of Euclidean radius")
    print("  < 2 (squared cost <= 3) are pairwise disjoint.  A sign flip costs 4 and is")
    print("  therefore never inside such a ball: the ball is unit moves only.")
    print(f"  {'weight w':>10} {'|ball cost<=3|':>16} {'log2':>8} {'3^128/ball':>12}")
    best = None
    for w in (0, 32, 64, 96, 120, 126, 127, 128):
        v = ball_cost(n, w, 3)
        print(f"  {w:>10} {v:>16,} {log2(v):>8.3f} "
              f"{'2^%.2f' % (128*log2(3) - log2(v)):>12}")
        if best is None or v < best[1]:
            best = (w, v)
    w, v = best
    print(f"  worst case is w = {w} (a NONZERO coordinate has only one unit move, a")
    print(f"  zero coordinate has two), giving the ball {v:,} = 2^{log2(v):.3f} and")
    print()
    print(f"  >>> X_max <= 3^128 / {v:,} = 2^{128*log2(3) - log2(v):.2f}")
    print()
    print(f"  THE NOTE CLAIMS 2^134.9.  I cannot reproduce it; my bound is "
          f"{128*log2(3) - log2(v) - 134.9:.1f} BITS WEAKER.")
    print("  Candidate mis-steps, priced, to locate where 134.9 came from:")
    for lab, val in (
        ("Hamming radius t with ball sum_{j<=t} C(128,j)2^j, t = 7", None),
    ):
        pass
    for t in range(5, 20):
        v2 = sum(comb(n, j) * 2 ** j for j in range(t + 1))
        b2 = 128 * log2(3) - log2(v2)
        flag = "  <-- closest to 134.9" if abs(b2 - 134.9) < 3 else ""
        if 120 < b2 < 175:
            print(f"    if the ball were sum_(j<=t) C(128,j)2^j with t = {t:>2}: "
                  f"X_max <= 2^{b2:.2f}{flag}")
    print()
    print("  ELEMENTARY TIGHTENINGS TRIED:")
    hb = sum(comb(n, j) * 2 ** j for j in range(2))
    print(f"    (i) Hamming-only reading (min Hamming distance 4, since 4 sign flips")
    print(f"        give S = 16 with Hamming distance 4): ball 1 + 128*2 = {hb}, giving")
    print(f"        X_max <= 2^{128*log2(3) - log2(hb):.2f} -- WEAKER than the cost ball,")
    print(f"        as it must be.")
    print(f"    (ii) odd-weight restriction (only odd-weight classes have f > 0): a")
    print(f"        factor <= 2, i.e. 1 bit.  X_max <= 2^"
          f"{128*log2(3) - log2(v) - 1:.2f}.")
    print(f"    (iii) Plotkin: sum over pairs ||c-c'||^2 <= 2 M^2 n gives d^2 <= 2n =")
    print(f"        256 > 16, VACUOUS -- Plotkin needs d^2 > 2n and we are far below.")
    print(f"    (iv) the coset constraint (the fibre lies in one coset of a lattice of")
    print(f"        covolume p = 2^255.5, mean occupancy 3^128/p = 2^-52.6) is not")
    print(f"        usable by counting alone: it bounds the AVERAGE fibre, which is")
    print(f"        what we already know, not the max.")
    print()
    print("  WHAT WOULD BE NEEDED TO GO FURTHER: Delsarte LP over the ternary Hamming")
    print("  scheme H(128,3) with the forbidden set {(n1,n2) : n1 + 4 n2 <= 15}, where")
    print("  n1 counts coordinates differing by 1 and n2 those differing by 2.  That is")
    print("  a bivariate LP in ~8,000 variables -- tractable numerically, and the")
    print("  natural next step.  It is NOT done here.")
    print()
    print(f"  VERDICT (3a): the bound is 2^{128*log2(3) - log2(v):.2f}, not 2^134.9.")
    print(f"  Either way it is far above 2^128, so (3b)'s hope of an unconditional")
    print(f"  result on prize statement (ii) is not reached by the elementary argument:")
    print(f"  sphere packing alone leaves {128*log2(3) - log2(v) - 128:.1f} bits to find.")
    return 128 * log2(3) - log2(v)


# ---------------------------------------------------------------- (4) closure


def closure(cells=((16, 2_000_000, 2_600_000, 60),
                   (16, 860_934, 1_400_000, 60),
                   (16, 21_523_360, 22_500_000, 60))):
    print("=" * 78)
    print("(4) THE CLOSURE DEFECT UNDER CONDITIONING")
    print("=" * 78)
    print("  model: relations uniform ternary at density d ->")
    print("    P[v + w ternary]        = (1 - d^2/2)^m")
    print("    P[v + w AND v - w ternary] = (5/9)^m at d = 2/3, generally")
    print("      per coordinate the admissible (v_i, w_i) are (0,0), (0,+-1), (+-1,0),")
    print("      so 1 - d^2 ... measured against the same d below.")
    print()
    print("  NOTE ON THE BRIEF: m = 20 and m = 24 are not available -- the framework")
    print("  needs 2m a power of two (Phi_{2m} = x^m + 1, phi(2m) = m).  phi(40) = 16")
    print("  and phi(48) = 16, not 20 and 24.  Substituted: three lambda regimes at")
    print("  m = 16, which is what varies the density anyway.")
    print()
    hdr = (f"{'m':>3} {'lambda':>8} {'primes':>7} {'rels':>6} {'meas d':>7} "
           f"{'P[v+w tern]':>12} {'model':>9} {'ratio':>7} {'P[both]':>9} "
           f"{'model':>9} {'ratio':>7} {'xorbit P':>9}")
    print(hdr)
    print("-" * len(hdr))
    for (m, lo, hi, want) in cells:
        order = 2 * m
        allv, orb = [], []
        for p in primes_1_mod(order, lo, hi, want):
            x = order_elem(p, order)
            mult = [pow(x, i, p) for i in range(m)]
            vs = [v for v in ternary_solutions(m, mult, p, 0) if any(v)]
            if not vs:
                continue
            # orbit id: canonical form under the twisted cyclic shift and negation
            oid = {}
            for v in vs:
                cur, best = list(v), None
                for _ in range(2 * m):
                    cur = [-cur[-1]] + cur[:-1]
                    for s in (tuple(cur), tuple(-z for z in cur)):
                        if best is None or s < best:
                            best = s
                oid[v] = best
            allv.append((vs, oid))
        nrel = sum(len(vs) for vs, _ in allv)
        if not nrel:
            print(f"{m:>3} {(3**m-1)/((lo+hi)/2):>8.2f} {0:>7} {0:>6}   (no relations)")
            continue
        dens = sum(sum(1 for z in v if z) for vs, _ in allv for v in vs) / (nrel * m)
        n1 = n2 = tot = xn1 = xtot = 0
        for vs, oid in allv:
            S = set(vs)
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    a, b = vs[i], vs[j]
                    s = tuple(u + t for u, t in zip(a, b))
                    df = tuple(u - t for u, t in zip(a, b))
                    ok1 = all(abs(z) <= 1 for z in s) and any(s)
                    ok2 = ok1 and all(abs(z) <= 1 for z in df) and any(df)
                    tot += 1
                    n1 += ok1
                    n2 += ok2
                    if oid[a] != oid[b]:
                        xtot += 1
                        xn1 += ok1
        mod1 = (1 - dens ** 2 / 2) ** m
        # both-ternary model at density d: per coordinate the admissible patterns are
        # (0,0) w.p. (1-d)^2, (0,+-1) and (+-1,0) w.p. 2d(1-d)
        mod2 = ((1 - dens) ** 2 + 2 * dens * (1 - dens)) ** m
        lam = (3 ** m - 1) / ((lo + hi) / 2)
        print(f"{m:>3} {lam:>8.2f} {len(allv):>7} {nrel:>6} {dens:>7.4f} "
              f"{n1/tot:>12.5f} {mod1:>9.5f} {n1/tot/mod1 if mod1 else 0:>7.2f} "
              f"{n2/tot:>9.5f} {mod2:>9.5f} {n2/tot/mod2 if mod2 else 0:>7.2f} "
              f"{xn1/xtot if xtot else 0:>9.5f}")
        print(f"      pairs {tot:,} (cross-orbit {xtot:,});  FULL PAIR CLOSURE: "
              f"observed {n2}, model expects {tot*mod2:.2f}"
              + (f"  -> P(observe 0 | model) = {2.718281828**(-tot*mod2):.3g}"
                 if n2 == 0 else "")) 
        print(f"      cross-orbit P[v+w ternary] / model = "
              f"{(xn1/xtot)/mod1 if xtot and mod1 else 0:.3f}"
              f"   (all-pairs ratio {n1/tot/mod1 if mod1 else 0:.3f}; the gap is the"
              f" same-orbit pairs, whose supports are rotations of one another)")
    print()
    print("  'xorbit P' is P[v + w ternary] over CROSS-ORBIT pairs only -- pairs inside")
    print("  one 2m-orbit are not independent relations and should not be counted when")
    print("  asking whether independent relations compose.")


def main():
    ap = argparse.ArgumentParser()
    for f in ("lemma", "packing", "closure", "all"):
        ap.add_argument(f"--{f}", action="store_true")
    a = ap.parse_args()
    if a.lemma or a.all:
        lemma()
        lemma_test()
        print()
    if a.packing or a.all:
        packing()
        print()
    if a.closure or a.all:
        closure()
        print()


if __name__ == "__main__":
    main()
