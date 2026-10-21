#!/usr/bin/env python3
r"""cA19 -- transfers from the literature: Odlyzko's lemma and Polya-Burnside orbit counting dispose of every affinely symmetric bad set,
KKH's Lemma 1 is the basis fact, and the residual object is the asymmetric rigid cores (section CA25 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).
Runtime about 10 s.  The N = 32 census is a scratch run (about 2 min of CPU, source and log in notes/o026_scripts/cA_sym_20261021/, input the
margin-2 hits of enum32 in notes/o026_scripts/cA_green_20261021/).

N = 2^K, M = N/2, Aff = {x -> u x + r on Z/N, u odd} acting on exponents (|Aff| = N^2/2); the flips are sigma : x -> (1+M)x (the generator of
Gal(Q(zeta_N)/Q(zeta_{N/2}))) and sigma' : x -> (1+M)x + M.  Monomial lines, margins, free points and rigid cores as in CA19.

Claims asserted:

 (1) [P] Orbit lemma.  Every affine bijection of Z/2^K other than the identity, sigma and sigma' has at most N/2 + 1 orbits; sigma and sigma' have
     3N/4.  (Proof in CA25(b): involutions by hand, order >= 4 by Burnside.)  Checked by brute force for N = 8, ..., 256.
 (2) [P] Polya count.  The t-subsets fixed by g number [z^t] prod_{orbits O of g} (1 + z^{|O|}), hence at most 2^{N/2+1} for g outside
     {id, sigma, sigma'}, and the subsets of mu_N with a non-flip affine symmetry number at most (N^2/2) 2^{N/2+1}.  Checked at N = 16 for every
     g in Aff and every t (all 2^16 subsets); the union of the non-flip fixed sets has 9 344 of the 65 536 subsets at N = 16 (at most 512 per map).
 (3) [P] Odlyzko for the window e_1: the zero set of e_1 (all sizes) is the Boolean cube intersected with a subspace of dimension M, so it has at most
     2^M members (Odlyzko's lemma); equality, the antipodal sets.  Checked at N = 16.
 (4) [T] N = 16, every monomial line, margins 2, 3, 4: every rigid core has a non-flip affine symmetry (margin 2: 768 rigid, 0 asymmetric); only
     cylinders are asymmetric (512 at margin 2, none at margins 3, 4).
 (5) [T] N = 32, margin 2, all 56 lines with zeros (log): rigid cores 794 368 symmetric, 54 784 flip-only, 121 856 asymmetric; cylinders 208 000,
     551 936 and 3 858 432.  On untruncated lines the asymmetric rigid cores are 2 048 (four free Aff-orbits) on each of six lines (d = 4, 8) and have
     exactly 4 singles; asymmetric rigid cores with 6, 8 or 10 singles occur only on the lines (0,8), (7,15) (the single window e_7), 50 688 each,
     of which 4 608 have an affinely symmetric fold at level 16.  The class counts add up to |Z_2| and to the rigid counts of the CA19 log on every line.
 (6) [P] KKH, Lemma 1, in characteristic 0: the 3^{s/2} signed pair-free subsets of mu_s (s = 16) have pairwise distinct sums -- the basis fact of
     CA2(d), which KKH carry to F_p by the norm bound.

The prize is not proved.
"""
import itertools
import os
import re
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402

SYMLOG = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_sym_20261021", "symcensus32.txt")
CORELOG = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_distance_20261021", "core32_log.txt")


def orbit_count(N, u, r):
    seen = bytearray(N)
    n = 0
    for x in range(N):
        if seen[x]:
            continue
        n += 1
        y = x
        while not seen[y]:
            seen[y] = 1
            y = (u * y + r) % N
    return n


def orbit_sizes(N, u, r):
    seen = bytearray(N)
    out = []
    for x in range(N):
        if seen[x]:
            continue
        k, y = 0, x
        while not seen[y]:
            seen[y] = 1
            y = (u * y + r) % N
            k += 1
        out.append(k)
    return out


def check_orbit_lemma():
    for K in range(3, 9):
        N = 2 ** K
        M = N // 2
        big = []
        for u in range(1, N, 2):
            for r in range(N):
                if (u, r) == (1, 0):
                    continue
                o = orbit_count(N, u, r)
                if o > M + 1:
                    big.append((u, r, o))
        assert sorted(big) == [(1 + M, 0, 3 * N // 4), (1 + M, M, 3 * N // 4)], (N, big)
    print("(1) orbit lemma: for N = 8..256 the only non-identity affine maps with more than N/2 + 1 orbits are x -> (1+M)x and x -> (1+M)x + M (3N/4 each)")


def check_polya():
    N, M = 16, 8
    allT = np.arange(1 << N, dtype=np.int64)
    pop = np.array([bin(i).count("1") for i in range(1 << N)], dtype=np.int64)
    union = np.zeros(1 << N, dtype=bool)
    for u in range(1, N, 2):
        for r in range(N):
            if (u, r) == (1, 0):
                continue
            perm = [(u * x + r) % N for x in range(N)]
            lo = np.array([sum(1 << perm[x] for x in range(8) if b >> x & 1) for b in range(256)], dtype=np.int64)
            hi = np.array([sum(1 << perm[x + 8] for x in range(8) if b >> x & 1) for b in range(256)], dtype=np.int64)
            fixed = (lo[allT & 255] | hi[allT >> 8]) == allT
            poly = [1]
            for k in orbit_sizes(N, u, r):
                nxt = [0] * (len(poly) + k)
                for i, c in enumerate(poly):
                    nxt[i] += c
                    nxt[i + k] += c
                poly = nxt
            cnt = np.bincount(pop[fixed], minlength=N + 1)
            assert list(cnt) == poly + [0] * (N + 1 - len(poly)), (u, r)
            if (u, r) not in ((1 + M, 0), (1 + M, M)):
                assert fixed.sum() <= 2 ** (M + 1)
                union |= fixed
    nsym = int(union.sum())
    assert nsym == 9344 and nsym <= (N * N // 2) * 2 ** (M + 1)
    print("(2) Polya count [z^t] prod (1 + z^|O|) = number of fixed t-sets, every g in Aff(Z/16), every t; %d subsets of mu_16 have a non-flip"
          " affine symmetry (bound (N^2/2) 2^{N/2+1} = %d)" % (nsym, (N * N // 2) * 2 ** (M + 1)))


def check_odlyzko_e1():
    N, M = 16, 8
    # e_1(T) = sum_{i<M} (b_i - b_{i+M}) zeta^i in the power basis; it vanishes iff b_i = b_{i+M} for all i
    n = 0
    for m in range(1 << N):
        if all(((m >> i) & 1) == ((m >> (i + M)) & 1) for i in range(M)):
            n += 1
    assert n == 2 ** M
    # the same through the exact e-vectors on a sample of sizes
    for t in (4, 6):
        z = sum(1 for T in itertools.combinations(range(N), t) if not any(evecs(T, N, t)[1]))
        assert z == len(list(itertools.combinations(range(M), t // 2)))
    print("(3) Odlyzko for e_1 at N = 16: the zero set is cube & (subspace of dimension 8): exactly 2^8 = 256 sets, the antipodal ones")


def check_n16():
    N, M = 16, 8
    AFF = [(u, r) for u in range(1, N, 2) for r in range(N) if (u, r) != (1, 0)]
    FL = {(1 + M, 0), (1 + M, M)}

    def symclass(T):
        flip = False
        for u, r in AFF:
            if frozenset((u * x + r) % N for x in T) == T:
                if (u, r) in FL:
                    flip = True
                else:
                    return 0
        return 1 if flip else 2

    Z = {}
    for a in range(2, 7):
        t = M - a
        sets = [frozenset(T) for T in itertools.combinations(range(N), t)]
        EV = {T: evecs(sorted(T), N, t) for T in sets}
        for c1 in range(t + a - 1):
            for c2 in range(c1 + 1, t + a):
                Z[(a, c1, c2)] = {T for T in sets if is_bad(EV[T], N, t, a, c1, c2)}
    tot = Counter()
    for (a, c1, c2), Za in Z.items():
        if a > 4:
            continue
        up = Z.get((a + 1, c1, c2), set())
        for T in Za:
            fr = any((T - {x}) in up for x in T)
            tot[(a, "cyl" if fr else "rig", symclass(T))] += 1
    assert tot == Counter({(2, "rig", 0): 768, (2, "cyl", 0): 544, (2, "cyl", 2): 512, (3, "cyl", 0): 192, (4, "rig", 0): 16}), tot
    print("(4) N = 16, all lines, margins 2-4: every rigid core has a non-flip affine symmetry (768 at margin 2, 16 at margin 4); asymmetric bad sets are"
          " cylinders only (512 at margin 2)")


def check_n32_log():
    txt = open(SYMLOG).read()
    rows = re.findall(r"line \(\s*(\d+),\s*(\d+)\) d=\s*(\d+) (untr |trunc) \|Z2\|=\s*(\d+) antipodal\s+(\d+) \| rigid: sym\s+(\d+) flip-only\s+(\d+) asym\s+(\d+)"
                      r" \| cylinders: sym\s+(\d+) flip-only\s+(\d+) asym\s+(\d+)(\n   asym rigid s-hist:([ 0-9:]*) fold symmetric at level 16: (\d+))?", txt)
    assert len(rows) == 56
    core = {}
    for b in re.split(r"\n(?=line )", open(CORELOG).read()):
        m = re.match(r"line \((\d+),(\d+)\) d=\d+:", b)
        if m:
            mm = re.search(r"a=2 \|Z\|=(\d+) rigid=(\d+)", b)
            core[(int(m.group(1)), int(m.group(2)))] = (int(mm.group(1)), int(mm.group(2)))
    G = [0] * 6
    big = {}
    for r in rows:
        c1, c2, d, kind, z2, anti = int(r[0]), int(r[1]), int(r[2]), r[3].strip(), int(r[4]), int(r[5])
        cls = [int(x) for x in r[6:12]]
        assert sum(cls) == z2 and (z2, sum(cls[:3])) == core[(c1, c2)], (c1, c2)
        assert anti == 11440 and (kind == "untr") == (c1 >= 1 and c2 <= 14)
        G = [g + c for g, c in zip(G, cls)]
        if cls[2]:
            hist = dict((int(k), int(v)) for k, v in (x.split(":") for x in r[13].split()))
            if kind == "untr":
                assert hist == {4: 2048} and d in (4, 8)
            big[(c1, c2)] = (cls[2], hist, int(r[14]))
    assert G == [794368, 54784, 121856, 208000, 551936, 3858432]
    untr = sorted(k for k, v in big.items() if v[1] == {4: 2048} and 1 <= k[0] and k[1] <= 14)
    assert untr == [(3, 7), (3, 11), (4, 8), (4, 12), (7, 11), (8, 12)]
    many = {k: v for k, v in big.items() if max(v[1]) > 4}
    assert sorted(many) == [(0, 8), (7, 15)]
    assert all(v == (50688, {4: 14848, 6: 21504, 8: 13312, 10: 1024}, 4608) for v in many.values())
    print("(5) N = 32, margin 2 (log): rigid cores 794 368 symmetric, 54 784 flip-only, 121 856 asymmetric; on untruncated lines the asymmetric rigid"
          " cores have 4 singles (2 048 on each of six lines); 6-10 singles only on (0,8), (7,15) (e_7), 50 688 each, 4 608 with a symmetric fold;"
          " class counts match |Z_2| and the rigid counts of the CA19 log on all 56 lines")


def check_kkh_lemma1():
    s = 16
    h = s // 2
    sums = set()
    n = 0
    for choice in itertools.product((0, 1, 2), repeat=h):     # per class i: absent, zeta^i, or zeta^{i+s/2} = -zeta^i
        S = [i + (h if c == 2 else 0) for i, c in enumerate(choice) if c]
        sums.add(tuple(evecs(S, s, len(S))[1]) if S else (0,) * h)
        n += 1
    assert n == 3 ** h and len(sums) == 3 ** h
    print("(6) KKH Lemma 1 in characteristic 0: the 3^8 = 6561 signed pair-free subsets of mu_16 have distinct sums (power basis of Z[zeta_16])")


if __name__ == "__main__":
    check_orbit_lemma()
    check_polya()
    check_odlyzko_e1()
    check_n16()
    check_n32_log()
    check_kkh_lemma1()
    print("cA19: all claims hold.")
