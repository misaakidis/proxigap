#!/usr/bin/env python3
r"""cA14 -- the rigidity conjecture fails at N = 64: degenerate and Galois-descended rigid sets, generalized Bloch families, and their sizes
(section CA20 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 30 s (gcc needed for the slice search at N = 32; the N = 64 slice search is a scratch
run, about 7 h of CPU, source rsearch.c and logs in notes/o026_scripts/cA_rigid64_20261021/).

Monomial line (c1, c2), rate 1/2, margin a, |T| = M - a, window rows e_{p+s}, e_{p-d+s} (s < a), p = |T| - c1.  Free, rigid, singles as in CA19.
A bad set is degenerate on a line if a - 1 consecutive columns of its window vanish in both rows.

Claims asserted:

 (1) [X] of the rigidity conjecture CA17(e) and of (R) in CA19(g).  At N = 64 the 29-set
         T = {0,1,2,3,4,5,6,8,9,11,12,16,17,19,25,27,28,33,35,37,41,43,44,48,49,51,57,59,60}
     (exponents of zeta_64) has 5 singles, is bad at margin 3 on the untruncated lines (7,15), (7,23), (8,16), (8,24), (15,23), and has no free
     point on any of them: it is rigid and not antipodal.  Exactly e_6 = e_7 = e_14 = e_15 = e_22 = e_23 = 0, so on each of these lines two
     consecutive window columns vanish in both rows.  Checked exactly in Z[zeta_64].
 (1') [X] A second, non-degenerate counterexample: T2 = {0,2,3,4,5,6,7,8,12,16,18,19,20,21,22,23,24,34,35,37,38,39,44,50,51,52,53,54,55}
     (5 singles) is bad at margin 3 on the untruncated lines (3,27), (4,28), rigid there, and no e_k(T2) vanishes.  It is five mu_4-cosets plus
     9 points of mu_16, hence fixed by sigma_17 : zeta -> zeta^17 (order 4), and E_{T2} has coefficients in Q(zeta_16).
 (2) [P] Generalized Bloch families.  If L | d is a power of 2 and T = U u T'' with U a union of mu_L-cosets and the polyphase components of E_{T''}
     mod L vanishing at a - 1 cyclically consecutive residues, then T is bad at margin a (only one window column survives).  The counterexample is
     U = the mu_8-cosets of residues 1 and 3, and T'' (13 points) with e_6(T'') = e_7(T'') = 0, so E_T = Q(y^8) E_{T''} has zero components at
     residues 6, 7 mod 8.  Checked exactly.
 (3) [P] Free-point formula.  If T is bad with rank-one window, multiplier (lam : mu) and F(y) = (lam + mu y^d) E_T(y), then x in T is free iff
     [y^{p-1}] F(y)/(1 + xy) = sum_{i<p} F_i (-x)^{p-1-i} = 0.  Checked exhaustively at N = 16, margins 2..4 (11 968 (set, point) pairs).
 (4) [T] Slice search (singles all of one exponent parity, which the Galois flip of CA19(f) forces for s = a + 2 = 5; T = S u D, D antipodal):
     at N = 32, margin 3, the rigid sets found are degenerate and lie only on the truncated lines (0,8), (7,15) (as in the census of CA19);
     at N = 64, margin 3, s = 5 (log): 5 076 087 120 sets, 2 164 rigid (set, line) hits; all degenerate except the two hits of T2's orbit.

The prize is not proved.
"""
import itertools
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402
from cA03_margins import zmul  # noqa: E402

LOGDIR = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_rigid64_20261021")
T64 = [0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 16, 17, 19, 25, 27, 28, 33, 35, 37, 41, 43, 44, 48, 49, 51, 57, 59, 60]


def check_counterexample():
    N, h, t, a = 64, 32, 29, 3
    E = evecs(T64, N, t)
    assert [k for k in range(t + 1) if not any(E[k])] == [6, 7, 14, 15, 22, 23]
    S = [x for x in T64 if (x + h) % N not in T64]
    assert S == [0, 2, 4, 6, 8]
    for c1, c2 in ((7, 15), (7, 23), (8, 16), (8, 24), (15, 23)):
        assert c1 >= a - 1 and c2 <= h - a                                  # untruncated
        assert is_bad(E, N, t, a, c1, c2)
        for x in T64:
            T0 = [y for y in T64 if y != x]
            assert not is_bad(evecs(T0, N, t - 1), N, t - 1, a + 1, c1, c2)
        p, d = t - c1, c2 - c1
        zc = [s for s in range(a) if not any(E[p + s]) and not any(E[p - d + s])]
        assert len(zc) == a - 1 and zc[1] == zc[0] + 1
    print("(1) [X] N = 64: a rigid, non-antipodal bad set at margin 3 (5 singles) on the untruncated lines (7,15), (7,23), (8,16), (8,24), (15,23);"
          " e_6 = e_7 = e_14 = e_15 = e_22 = e_23 = 0, two window columns vanish")
    # (2) structure: two mu_8-cosets and a 13-set with e_6 = e_7 = 0
    U = [x for x in T64 if x % 8 in (1, 3)]
    assert sorted(U) == sorted(r + 8 * k for r in (1, 3) for k in range(8))
    T2 = [x for x in T64 if x % 8 not in (1, 3)]
    E2 = evecs(T2, N, len(T2))
    assert len(T2) == 13 and not any(E2[6]) and not any(E2[7])
    # polyphase components of E_T mod 8 at residues 6, 7 vanish identically (deg E_T = 29)
    assert all(not any(E[r + 8 * m]) for r in (6, 7) for m in range(4) if r + 8 * m <= t)
    T2 = [0, 2, 3, 4, 5, 6, 7, 8, 12, 16, 18, 19, 20, 21, 22, 23, 24, 34, 35, 37, 38, 39, 44, 50, 51, 52, 53, 54, 55]
    E2b = evecs(T2, N, t)
    assert not [k for k in range(t + 1) if not any(E2b[k])]
    assert sorted(x for x in T2 if (x + h) % N not in T2) == [0, 4, 8, 16, 24]
    for c1, c2 in ((3, 27), (4, 28)):
        assert c1 >= a - 1 and c2 <= h - a and is_bad(E2b, N, t, a, c1, c2)
        for x in T2:
            assert not is_bad(evecs([y for y in T2 if y != x], N, t - 1), N, t - 1, a + 1, c1, c2)
    cos4 = [r for r in range(16) if all((r + 16 * k) in T2 for k in range(4))]
    assert cos4 == [2, 3, 5, 6, 7] and all(x % 4 == 0 for x in T2 if x % 16 not in cos4)
    assert sorted((17 * x) % N for x in T2) == T2
    print("(1') [X] N = 64: a second rigid set, not degenerate (no e_k vanishes), on the untruncated lines (3,27), (4,28): five mu_4-cosets"
          " + 9 points of mu_16, fixed by sigma_17")
    print("(2) T = (mu_8-cosets of residues 1, 3) u T'', |T''| = 13, e_6(T'') = e_7(T'') = 0: E_T = Q(y^8) E_{T''} has zero components at residues"
          " 6, 7 mod 8, so one window column survives on every line with 8 | d")


def check_free_formula():
    N, h = 16, 8
    n = 0
    for a in (2, 3, 4):
        t = h - a
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                d, p = c2 - c1, t - c1
                for T in itertools.combinations(range(N), t):
                    E = evecs(T, N, t)
                    if not is_bad(E, N, t, a, c1, c2):
                        continue
                    z = [0] * h
                    lam_ = lambda k: E[k] if 0 <= k <= t else z
                    nzc = [(lam_(p + s), lam_(p - d + s)) for s in range(a) if any(lam_(p + s)) or any(lam_(p - d + s))]
                    if not nzc:
                        continue
                    v1, v2 = nzc[0]
                    lam, mu = v2, [-x for x in v1]
                    F = [[u + w for u, w in zip(zmul(lam, lam_(i), h), zmul(mu, lam_(i - d), h))] for i in range(p)]
                    for x in T:
                        g = [0] * h
                        for i in range(p):
                            ee = ((p - 1 - i) * (x + h)) % N
                            mono = [0] * h
                            mono[ee % h] = 1 if ee < h else -1
                            g = [u + w for u, w in zip(g, zmul(F[i], mono, h))]
                        T0 = [y for y in T if y != x]
                        assert is_bad(evecs(T0, N, t - 1), N, t - 1, a + 1, c1, c2) == (not any(g))
                        n += 1
    assert n == 11968
    print("(3) free-point formula [y^{p-1}] F/(1+xy) = 0 <=> x free: %d (set, point) pairs at N = 16, margins 2..4" % n)


def check_slices():
    with tempfile.TemporaryDirectory() as tmp:
        b = os.path.join(tmp, "rsearch")
        subprocess.run(["gcc", "-O3", "-o", b, os.path.join(LOGDIR, "rsearch.c")], check=True)
        r = subprocess.run([b, "32", "3", "5", "0", "1"], capture_output=True, text=True, check=True)
    rig = [l.split() for l in r.stdout.splitlines() if l.startswith("RIGID")]
    assert rig and all(x[1] == "DEG" and x[2] == "TRUNC" for x in rig)
    assert {x[4] for x in rig} == {"(0,8)", "(7,15)"}
    assert "nondegenerate 0" in r.stderr
    print("(4) N = 32 slice (margin 3, s = 5): %d rigid hits, all degenerate, only on the truncated lines (0,8), (7,15)" % len(rig))
    errs = "".join(open(os.path.join(LOGDIR, "r64_%d.err" % i)).read() for i in range(4))
    tasks = re.findall(r"task (\d+): leaves (\d+) hits (\d+) rigid (\d+) nondegenerate (\d+) \(on untruncated lines (\d+)\)", errs)
    assert len(tasks) == 4
    assert sum(int(x[4]) for x in tasks) == 2 and sum(int(x[5]) for x in tasks) == 2
    rows = [l.split() for i in range(4) for l in open(os.path.join(LOGDIR, "r64_%d.txt" % i)) if l.startswith("RIGID")]
    assert len(rows) == sum(int(x[3]) for x in tasks) == 2164
    assert sum(int(x[1]) for x in tasks) == 5076087120
    nd = [x for x in rows if x[1] == "NONDEG"]
    assert len(nd) == 2 and {x[4] for x in nd} == {"(3,27)", "(4,28)"} and all(x[2] == "UNTR" for x in nd)
    nu = sum(1 for x in rows if x[2] == "UNTR")
    print("(4) N = 64 slice (margin 3, s = 5, log): %d sets, %d rigid (set, line) hits (%d on untruncated lines); all degenerate except the"
          " two hits of the orbit of T2" % (sum(int(x[1]) for x in tasks), len(rows), nu))


if __name__ == "__main__":
    check_counterexample()
    check_free_formula()
    check_slices()
    print("cA14: all claims hold.")
