#!/usr/bin/env python3
"""
o026us — the Klein-four-group challenge factors over the dihedral orbits (round note §184).

Runtime: about 15 s (n = 16, 32 exhaustive over the Klein-profiled certificates of the o026gb line; n = 64 on 60 random pairs of
certificates in one class; one fixed-dipole subfamily at n = 32).

Object.  The level-2 line of o026gb (line_for(n, n/2), carrier x - 1, u evaluating the polyphase components at y = zeta, w with two-end
syndrome support), margin 3, kappa = -zeta.  Orbits of the dihedral action: {s, c - s, s + h, c - s + h}, h = n/2, c = h + 1; the orbit
through 0 is the hole orbit.  A Klein-profiled error set meets each other orbit in: nothing; a mirror pair {x, kappa/x} (two sheets, x and
-x); an antipodal pair (two choices); or the whole orbit.  Its multiplicity vector n_o in {0, 1, 2} counts the pairs per orbit.

Claims.
(1) [P] Local factors.  With x0^2 = zeta, the chord product over T ⊎ {1} (the carrier adds the point 1) factors over the orbits, and every
    non-empty choice in orbit o contributes (1 - zeta^{a_o})^{n_o} times a root of unity in mu_{2n}, a_o = 2 s_o - 1 (odd): antipodal pair
    {±theta}: x0^2 - theta^2 = zeta(1 - zeta^{2s-1}); mirror pair {x, kappa/x}: -x0 (x - zeta/x) = x0 x^{-1} zeta (1 - zeta^{2s-1}); the
    other sheet and the other antipodal pair differ by roots of unity; the full orbit is the product of its two antipodal pairs.  With the
    challenge formula of round note §177.1, gamma(T) = omega(T) · C(hole type) · prod_o (1 - zeta^{a_o})^{n_o} / Dip(T),
    Dip(T) = 1 + sum_{tau in T} tau^{-1}, omega(T) in mu_{2n}, for every certificate that is not antipodally closed.
(2) [T] Check of (1): (gamma · Dip)^{2n} is constant on every class (hole type, multiplicity vector): all 27 and 8611 non-closed
    Klein certificates at n = 16, 32 (15 and 1224 classes); 60 random same-class pairs at n = 64.
(3) [P] Separation.  The orbits other than the hole orbit correspond bijectively to the classes {±a}, a = 3, 5, ..., n/2 - 1, and the
    cyclotomic units (1 - zeta^a)/(1 - zeta) for these a are multiplicatively independent modulo torsion (Washington, Thm 8.2, rank
    n/4 - 1); so for a fixed hole type, distinct multiplicity vectors give non-associate class constants.  [T]: no (hole type, constant
    modulo mu_{2n}) is reached by two multiplicity vectors at n = 16, 32.
(4) [P] Ceiling.  On any subfamily with one common dipole sum the challenge takes at most 3^{K-1} · 2n values (K = n/4): 2^{108.85} at
    n = 256, below the 2^{128} the (256, 3) attack needs, so the attack needs at least 2^{19.15} dipole sums free of unit relations.
(5) [T] Cross-class coincidences exist: summing distinct challenges class by class over-counts by 8 at n = 16 and by 1384 (22 %) at
    n = 32, so unit relations Dip(T')/Dip(T) = root · prod u_a^{d_a} occur.
(6) [P]+[T] Lower bound from one fixed-dipole subfamily: distinct multiplicity vectors give distinct challenges; at n = 32 the best
    subfamily (hole {16}, one mirror pair) realises 39 vectors and 49 distinct challenges; at n = 256 the number of vectors is
    [Y^61](1 + Y + Y^2)^62 = 2^{94.24} before the class congruence, which keeps a fraction (39/126 at n = 32) [D].

The prize is not proved.
"""
import itertools
import math
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026gb_mixed_stratum as G
import ns1011_squeezed_window as W

q = G.QBIG
inv = lambda x: pow(x, q - 2, q)


def nvec(T, orbs):
    return tuple(0 if not any(x in T for x in O) else 2 if all(x in T for x in O) else 1 for O in orbs[1:])


def exhaustive(n):
    N = n // 2
    g = W.order_n_elt(n, q)
    certs = G.klein_census(n, N, q=q)
    orbs = G.orbits(n)
    classes = defaultdict(set)
    gam_by_class = defaultdict(set)
    allg = set()
    m = 0
    for rec in certs:
        gam, closed, mask = rec[0], rec[1], rec[-1]
        if closed:
            continue
        m += 1
        T = [s for s in range(n) if mask >> s & 1]
        dip = (1 + sum(inv(pow(g, x, q)) for x in T)) % q
        assert dip != 0
        key = (tuple(sorted(x for x in orbs[0] if x in T)), nvec(set(T), orbs))
        classes[key].add(pow(gam * dip % q, 2 * n, q))
        gam_by_class[key].add(gam)
        allg.add(gam)
    assert all(len(v) == 1 for v in classes.values())
    reach = defaultdict(set)
    for (hole, nv), v in classes.items():
        reach[(hole, next(iter(v)))].add(nv)
    assert all(len(s) == 1 for s in reach.values())
    over = sum(len(v) for v in gam_by_class.values()) - len(allg)
    return m, len(classes), over, len(allg)


def sampled_pairs(n, pairs, seed=64):
    N = n // 2
    h, c = n // 2, n // 2 + 1
    L = G.Line(n, N, q=q)
    orbs = G.orbits(n)
    K = len(orbs)
    t = n - N - 3
    rng = random.Random(seed)

    def build(o0, ch):
        T = list(o0)
        for O, x in zip(orbs[1:], ch):
            s, ms, sa, msa = O
            T += {0: [], 1: [s, ms], 2: [sa, msa], 3: [s, sa], 4: [ms, msa], 5: O}[x]
        return T

    def r(T, gam):
        return pow(gam * ((1 + sum(inv(L.pt[x]) for x in T)) % q) % q, 2 * n, q)

    done = 0
    while done < pairs:
        o0 = rng.choice([[c], [h], [c, h, 1], [0, c, h]])
        need = t - len(o0)
        nv = [0] * (K - 1)
        left = need // 2
        idx = list(range(K - 1))
        rng.shuffle(idx)
        for i in idx:
            if left >= 2 and rng.random() < 0.2:
                nv[i] = 2
                left -= 2
            elif left >= 1:
                nv[i] = 1
                left -= 1
        if left:
            continue
        ch = [0 if v == 0 else 5 if v == 2 else rng.choice([1, 2, 3, 4]) for v in nv]
        if not any(x in (1, 2) for x in ch):
            continue
        T = build(o0, ch)
        gam = L.gamma(T)
        if gam is None:
            continue
        for _ in range(40):
            ch2 = [x if x in (0, 5) else rng.choice([1, 2, 3, 4]) for x in ch]
            if ch2 == ch or not any(x in (1, 2) for x in ch2):
                continue
            T2 = build(o0, ch2)
            g2 = L.gamma(T2)
            if g2 is None:
                continue
            assert r(T, gam) == r(T2, g2), (T, T2)
            done += 1
            break
    return done


def fixed_dipole_32():
    n, N = 32, 16
    h, c = 16, 17
    L = G.Line(n, N, q=q)
    orbs = G.orbits(n)
    K = len(orbs)
    t = n - N - 3
    o0, mo, mb = [h], 6, 1
    free = [i for i in range(1, K) if i != mo]
    byn = defaultdict(set)
    for ch in itertools.product(range(4), repeat=len(free)):
        nv = tuple(0 if x == 0 else 2 if x == 3 else 1 for x in ch)
        if len(o0) + 2 + 2 * sum(nv) != t:
            continue
        O = orbs[mo]
        T = list(o0) + ([O[0], O[1]] if mb == 0 else [O[2], O[3]])
        for i, x in zip(free, ch):
            s, ms, sa, msa = orbs[i]
            T += [[], [s, sa], [ms, msa], orbs[i]][x]
        gam = L.gamma(T)
        if gam is not None:
            byn[nv].add(gam)
    allg = set().union(*byn.values())
    assert len({pow(next(iter(v)), 2 * n, q) for v in byn.values()}) == len(byn)
    return len(byn), len(allg)


def coef(K, m):
    return sum(math.comb(K, j) * math.comb(K - j, m - 2 * j) for j in range(0, m // 2 + 1) if m - 2 * j <= K - j)


def main():
    for n, expect in ((16, (27, 15, 8, 16)), (32, (8611, 1224, 1384, 4842))):
        got = exhaustive(n)
        assert got == expect, (n, got)
        print("n=%d: %d non-closed certificates in %d classes, (gamma*Dip)^{2n} constant on every class, no constant shared by two "
              "multiplicity vectors of one hole type; class-by-class over-count %d; distinct challenges %d" % ((n,) + got))
    print("n=64: %d random same-class pairs, all with equal (gamma*Dip)^{2n}" % sampled_pairs(64, 60))
    nv, ng = fixed_dipole_32()
    assert (nv, ng) == (39, 49), (nv, ng)
    assert coef(6, 5) == 126
    print("n=32 fixed-dipole subfamily (hole {16}, one mirror pair): %d multiplicity vectors realised of %d, %d distinct challenges"
          % (nv, coef(6, 5), ng))
    ceil = math.log2(3 ** 63 * 512)
    assert abs(ceil - 108.85) < 0.01
    low = math.log2(coef(62, 61))
    assert abs(low - 94.24) < 0.01
    print("n=256: ceiling for one dipole sum 2^%.2f < 2^128 (needs >= 2^%.2f dipole sums without unit relations); "
          "multiplicity vectors of one fixed-dipole subfamily 2^%.2f before the class congruence" % (ceil, 128 - ceil, low))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
