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


# -------------------------------------------------------- (1f) symmetry dividend


def signed_perm(m, j, u):
    """The action of g = rho^j o sigma_u on the basis e_0..e_{m-1} of Z[zeta_2m]
    (zeta of order 2m): e_i -> +-e_{pi(i)} with e_i -> zeta^{u i + j},
    zeta^e = -zeta^{e-m} for e >= m.  Returns (pi, sign) arrays."""
    tm = 2 * m
    pi = np.empty(m, dtype=np.int64)
    sg = np.empty(m, dtype=np.int64)
    for i in range(m):
        e = (u * i + j) % tm
        pi[i] = e % m
        sg[i] = -1 if e >= m else 1
    return pi, sg


def cycles_of(pi, sg):
    """Cycle decomposition of the signed permutation: list of (length, signprod)."""
    m = len(pi)
    seen = [False] * m
    out = []
    for i0 in range(m):
        if seen[i0]:
            continue
        L, s, i = 0, 1, i0
        while not seen[i]:
            seen[i] = True
            L += 1
            s *= int(sg[i])
            i = int(pi[i])
        out.append((L, s))
    return out


def fix_counts(cyc):
    """(#ternary vectors fixed, #A* vectors fixed) for a signed permutation with
    cycle data cyc.  A vector fixed by g is constant-up-to-sign along each cycle;
    a cycle with sign product -1 forces the value 0.  A +-2 coordinate must have
    its whole cycle equal +-2, so with at most one such coordinate the cycle must
    be a 1-cycle of sign +1."""
    ftern = 1
    ones = 0                       # number of 1-cycles with sign +1
    for L, s in cyc:
        ftern *= 3 if s == 1 else 1
        if L == 1 and s == 1:
            ones += 1
    # A*: ternary-fixed configs, plus configs with exactly one +-2 coordinate
    # sitting on a (+1)-signed 1-cycle, the rest ternary-fixed.
    fA = ftern
    for L, s in cyc:
        if L == 1 and s == 1:
            fA += 2 * (ftern // 3)
    return ftern, fA


def apply_g(v, pi, sg):
    w = [0] * len(v)
    for i, x in enumerate(v):
        w[int(pi[i])] = int(sg[i]) * x
    return tuple(w)


def group_elements(m):
    tm = 2 * m
    units = [u for u in range(1, tm, 2)]
    return [(j, u) for u in units for j in range(tm)]


def symmetry():
    print("=" * 78)
    print("(1f) THE SYMMETRY DIVIDEND — exact orbit counts under rotations and Galois")
    print("=" * 78)
    print("  Group G = <rho> x| Gal, rho = mult by zeta (order 2m = 256), Gal =")
    print("  {sigma_u : u odd mod 2m} (order phi(2m) = 128), |G| = 2m*phi(2m) = 2^15.")
    print("  The incidence set {d in A* \\ 0 : p | N(sigma_d)} is G-stable (N is")
    print("  Galois-invariant and N(zeta d) = +-N(d)); the height gate S <= 131 holds")
    print("  on ALL of A* (127 ternary coords + one 4); so At-Most-One-Prime applies")
    print("  verbatim and  #{family primes carrying an agent} <= #G-orbits on A* \\ 0.")
    print()

    # ---- exact alphabet size at the prize
    m = 128
    Astar = 3 ** m + m * 2 * 3 ** (m - 1)
    assert Astar == 3 ** 127 * 259
    print(f"  |A*| = 3^128 + 128*2*3^127 = 3^127 * 259 = 2^{log(Astar)/log(2):.4f}"
          f"   [note claims 2^209.31] -> "
          f"{'CONFIRMED' if abs(log(Astar)/log(2) - 209.31) < 0.01 else 'MISMATCH'}")

    # ---- rotation-only: free action, orbit exactly 2m
    print()
    print("  (i) ROTATION ORBITS ARE EXACTLY 2m = 256, NO STABILIZERS")
    print("      zeta^j d = d, d != 0  =>  (zeta^j - 1) d = 0 in Z[zeta_256], an")
    print("      integral domain (Phi_256 irreducible), and zeta^j != 1 for j != 0")
    print("      mod 256  =>  d = 0.  Contradiction, so the action is FREE.")
    r = (Astar - 1) % 256
    print(f"      consistency: |A* \\ 0| mod 2m = {r} "
          f"({'2m divides, as freeness requires' if r == 0 else 'FREENESS VIOLATED'})")
    nrot = (Astar - 1) // 256
    print(f"      #rotation-orbits = (3^127*259 - 1)/256 exactly = 2^{log(nrot)/log(2):.4f}")
    print(f"        [note claims 2^201.31] -> "
          f"{'CONFIRMED' if abs(log(nrot)/log(2) - 201.31) < 0.01 else 'MISMATCH'}")

    # ---- full group: exact Burnside count at m = 128
    print()
    print("  (ii) FULL GROUP, EXACT BURNSIDE COUNT AT m = 128 (not an estimate)")
    G = group_elements(m)
    assert len(G) == 2 * m * (m)          # phi(2m) = m for 2m a 2-power
    tot_t, tot_A, fixsum_nt_A, fixsum_gal_A = 0, 0, 0, 0
    for (j, u) in G:
        pi, sg = signed_perm(m, j, u)
        ft, fA = fix_counts(cycles_of(pi, sg))
        tot_t += ft
        tot_A += fA
        if (j, u) != (0, 1):
            fixsum_nt_A += fA
        if u != 1:
            fixsum_gal_A += fA
    assert tot_A % len(G) == 0 and tot_t % len(G) == 0, "Burnside must divide"
    orbA = tot_A // len(G)                # orbits on A* incl. the zero vector
    print(f"      |G| = {len(G)} = 2^15;  #G-orbits on A* \\ 0 = {orbA - 1:.6g}")
    print(f"        = 2^{log(orbA - 1)/log(2):.4f}   [note claims 2^194.31] -> "
          f"{'CONFIRMED' if abs(log(orbA - 1)/log(2) - 194.31) < 0.01 else 'MISMATCH'}")
    naive = Astar / 2 ** 15
    print(f"      naive |A*|/2^15 = 2^{log(naive)/log(2):.4f}; exact excess factor "
          f"{(orbA - 1) / naive:.6f}")
    print()
    print("  (iii) THE SOFT SPOT — symmetric d (nontrivial stabilizer), exactly")
    print(f"      sum over g != e of Fix_A*(g) = 2^{log(fixsum_nt_A)/log(2):.2f}")
    print(f"      sum over g with u != 1 (Galois-nontrivial) = "
          f"2^{log(fixsum_gal_A)/log(2):.2f}")
    print(f"      #{{d : sigma_u(d) = +-zeta^j d, some u != 1}} <= that sum, a fraction")
    print(f"      <= 2^{log(fixsum_gal_A)/log(2) - log(Astar)/log(2):.2f} of A* — "
          f"negligible.  BUT NOTE: the Burnside count above is EXACT,")
    print("      so the bound #primes <= #orbits needs no negligibility assumption;")
    print("      the soft spot is closed by exact counting, not by estimate.")

    # ---- the clean-field fractions, both family sizes
    print()
    print("  (iv) CLEAN-FIELD FRACTIONS")
    pi256 = 256 - log2(256 * log(2))
    for fam, lab in ((228.5, "note's family 2^228.5 (divides by 2^20)"),
                     (pi256 - 19, f"corrected family 2^{pi256-19:.2f} "
                                  "(phi(2^20) = 2^19)")):
        e_rot = fam - log(nrot) / log(2)
        e_gal = fam - log(orbA - 1) / log(2)
        print(f"      {lab}:")
        print(f"        rotation only : 1 - 2^-{e_rot:.2f}"
              f"   [note claims 1 - 2^-27.19]")
        print(f"        with Galois   : 1 - 2^-{e_gal:.2f}"
              f"   [note claims 1 - 2^-34.19]")

    # ---- exhaustive verification at m = 8
    print()
    print("  (v) EXHAUSTIVE CHECK AT m = 8 (2m = 16, |G| = 16*8 = 128)")
    m8 = 8
    G8 = group_elements(m8)
    acts = [signed_perm(m8, j, u) for (j, u) in G8]
    # distinctness of the group elements as maps
    keys = {(tuple(map(int, pi)), tuple(map(int, sg))) for pi, sg in acts}
    print(f"      group elements acting distinctly: {len(keys)}/128 "
          f"({'FAITHFUL' if len(keys) == 128 else 'NOT FAITHFUL'})")
    # enumerate A* at m = 8
    vecs = list(itertools.product((-1, 0, 1), repeat=m8))
    Av = set(vecs)
    for pos in range(m8):
        for val in (-2, 2):
            for rest in itertools.product((-1, 0, 1), repeat=m8 - 1):
                v = rest[:pos] + (val,) + rest[pos:]
                Av.add(v)
    exp8 = 3 ** 7 * (3 + 2 * m8)
    print(f"      |A*| = {len(Av)} (formula 3^7*19 = {exp8}) "
          f"{'OK' if len(Av) == exp8 else 'MISMATCH'}")
    # closure of A* under G, rotation orbit sizes, full orbit census
    rho_pi, rho_sg = signed_perm(m8, 1, 1)
    bad_rot, closed = 0, True
    seen = set()
    orbit_sizes = Counter()
    stab_nontriv = 0
    gal_sym = 0
    for v in Av:
        if v == (0,) * m8:
            continue
        # rotation orbit
        w, size = v, 0
        while True:
            w = apply_g(w, rho_pi, rho_sg)
            size += 1
            if w == v:
                break
        if size != 16:
            bad_rot += 1
        if v in seen:
            continue
        orb = set()
        for pi, sg in acts:
            gv = apply_g(v, pi, sg)
            orb.add(gv)
            if gv not in Av:
                closed = False
        seen |= orb
        orbit_sizes[len(orb)] += 1
        if len(orb) < 128:
            stab_nontriv += len(orb)
        # Galois-symmetric: sigma_u(v) in rotation orbit of v for some u != 1
    # direct Galois-symmetric count (over all of A* \ 0)
    for v in Av:
        if v == (0,) * m8:
            continue
        rot_orb = set()
        w = v
        for _ in range(16):
            rot_orb.add(w)
            w = apply_g(w, rho_pi, rho_sg)
        hit = False
        for (j, u) in G8:
            if u == 1:
                continue
            pi, sg = signed_perm(m8, 0, u)
            if apply_g(v, pi, sg) in rot_orb:
                hit = True
                break
        gal_sym += hit
    tot_A8 = sum(fix_counts(cycles_of(*signed_perm(m8, j, u)))[1]
                 for (j, u) in G8)
    burn8 = tot_A8 // 128 - 1
    print(f"      rotation orbit size 16 for ALL of A* \\ 0: "
          f"{'YES' if bad_rot == 0 else f'NO ({bad_rot} exceptions)'}")
    print(f"      A* closed under G: {'YES' if closed else 'NO'}")
    print(f"      G-orbit sizes: {dict(sorted(orbit_sizes.items()))}")
    print(f"      #G-orbits enumerated = {sum(orbit_sizes.values())}  vs Burnside "
          f"= {burn8}  {'AGREE' if sum(orbit_sizes.values()) == burn8 else 'DISAGREE'}")
    print(f"      elements in orbits smaller than |G| (nontrivial stabilizer): "
          f"{stab_nontriv} / {len(Av) - 1} = {stab_nontriv/(len(Av)-1):.4%}")
    print(f"      Galois-symmetric elements (sigma_u(v) = +-zeta^j v, u != 1): "
          f"{gal_sym} / {len(Av) - 1} = {gal_sym/(len(Av)-1):.4%}")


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
    for f in ("lemma", "packing", "closure", "symmetry", "all"):
        ap.add_argument(f"--{f}", action="store_true")
    a = ap.parse_args()
    if a.lemma or a.all:
        lemma()
        lemma_test()
        print()
    if a.symmetry or a.all:
        symmetry()
        print()
    if a.packing or a.all:
        packing()
        print()
    if a.closure or a.all:
        closure()
        print()


if __name__ == "__main__":
    main()
