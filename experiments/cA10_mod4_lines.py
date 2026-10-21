#!/usr/bin/env python3
"""cA10 -- the periodic lines modulo 4 (section CA16 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 15 s
(gcc needed for the helper cA10_line_z4.c; the N = 64 search is a scratch run, log in notes/o026_scripts/cA_mod4_20261021/).

Monomial line at margin a (t = N/2 - a); bad mod 4 = every 2x2 minor of the 2 x a window vanishes mod 4.  The mod-4 count is computed
through folds and signs: a fold survives if every minor vanishes mod 2; its sign vectors are the solutions of one affine F_2-system
(one block of N/2 equations per minor, the flip derivative of each minor as in CA9(b)).

Claims asserted:

 (1) [T] N = 16: on every open line (CA13) at margins 2 and 3 the mod-4 count equals the exact count (brute force over all sets).
 (2) [T] N = 32: the fold-and-sign count equals the exact census of CA15 on the untruncated open lines (2,6) and (4,12) at margin 3
     (1 120 and 170 656) and (3,11) at margin 4 (42 536); on the truncated line (0,8) at margin 3 it is 173 600 against the exact 173 088.
 (3) [T] Mechanism on (2,6), margin 3, N = 32: 816 folds survive mod 2.  The 560 family folds (three mu_4-cosets and one single) have
     a sign system of rank 0 (both signs bad); the other 256 (one mu_4-coset, three singles) have rank 2 and an inconsistent system.
 (4) [T] N = 64, structured exhaustive searches (fixed unions of mu_4- or mu_8-cosets, all choices of the remaining points; log):
     every bad set found is antipodal or in a coset family F_L.

The prize is not proved.
"""
import itertools
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs  # noqa: E402
from cA03_margins import zmul  # noqa: E402

LOGDIR = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_mod4_20261021")


def check_n16():
    N, h = 16, 8
    for a in (2, 3):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = [evecs(T, N, t) for T in sets]
        L = 1
        while L <= a:
            L *= 2
        n = 0
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                d = c2 - c1
                if d % L:
                    continue
                p = t - c1
                z = [0] * h
                ex = m4 = 0
                for P in EV:
                    lam = lambda k: P[k] if 0 <= k <= t else z
                    r1 = [lam(i) for i in range(p, p + a)]
                    r2 = [lam(i - d) for i in range(p, p + a)]
                    mins = [[u - v for u, v in zip(zmul(r1[i], r2[k], h), zmul(r1[k], r2[i], h))]
                            for i in range(a) for k in range(i + 1, a)]
                    ex += all(not any(m) for m in mins)
                    m4 += all(all(x % 4 == 0 for x in m) for m in mins)
                assert ex == m4, (a, c1, c2, ex, m4)
                n += 1
        print("(1) N = 16, margin %d: mod-4 count = exact count on all %d open lines" % (a, n))


def run(binary, *args, stderr=False):
    r = subprocess.run([binary] + [str(x) for x in args], capture_output=True, text=True, check=True)
    return (r.stdout, r.stderr) if stderr else r.stdout


def check_n32(binary, dbg):
    for (a, c1, c2), want in (((3, 2, 6), 1120), ((3, 4, 12), 170656), ((4, 3, 11), 42536), ((3, 0, 8), 173600)):
        out = run(binary, 16, a, c1, c2)
        got = int(float(out.split("mod-4 bad sets")[1]))
        assert got == want, (a, c1, c2, got)
    census = open(os.path.join(LOGDIR, "bloch32b_a3.txt")).read()
    assert "a=3 line (0,8) d=8: bad 173088" in census and "a=3 line (4,12) d=8: bad 170656" in census
    assert "a=4 line (3,11) d=8: bad 42536" in open(os.path.join(LOGDIR, "bloch32_a4.txt")).read()
    assert "a=3 line (2,6) d=4: bad 1120" in open(os.path.join(LOGDIR, "bloch32_a3.txt")).read()
    print("(2) N = 32: fold-and-sign mod-4 count = exact census on the untruncated open lines; truncated (0,8): 173 600 > 173 088")
    _, err = run(dbg, 16, 3, 2, 6, stderr=True)
    rows = [l.split() for l in err.splitlines() if l.startswith("S ")]
    kinds = Counter((int(r[1]), int(r[2]), int(r[3][0]), int(r[5]), int(r[7])) for r in rows)
    assert kinds == Counter({(6, 1, 3, 0, 1): 560, (5, 3, 1, 2, 0): 256}), kinds
    print("(3) N = 32, (2,6), margin 3: 816 surviving folds = 560 family folds (sign rank 0) + 256 others (rank 2, inconsistent)")


def check_n64_log():
    txt = open(os.path.join(LOGDIR, "bloch64_search.txt")).read()
    rows = re.findall(r"tested (\d+) bad (\d+) family/antipodal (\d+) OTHER (\d+)", txt)
    assert len(rows) >= 10
    for tested, bad, fam, oth in rows:
        assert int(oth) == 0 and int(bad) == int(fam)
    print("(4) N = 64 structured searches: %d runs, %d sets tested, every bad set antipodal or in a coset family"
          % (len(rows), sum(int(r[0]) for r in rows)))


if __name__ == "__main__":
    check_n16()
    with tempfile.TemporaryDirectory() as tmp:
        b = os.path.join(tmp, "z4")
        dbg = os.path.join(tmp, "z4dbg")
        subprocess.run(["gcc", "-O3", "-o", b, os.path.join(HERE, "cA10_line_z4.c")], check=True)
        subprocess.run(["gcc", "-O3", "-o", dbg, os.path.join(LOGDIR, "line_z4dbg.c")], check=True)
        check_n32(b, dbg)
    check_n64_log()
    print("cA10: all claims hold.")
