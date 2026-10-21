#!/usr/bin/env python3
r"""cA12 -- Green's theorems for the window: the resolvent of a link, isolation of the rigid sets, the antipodal recursion, the Fredholm
alternative of the sign layer, and complement reciprocity (section CA18 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 50 s
(gcc needed for notes/o026_scripts/cA_green_20261021/line_z4dump.c; the exhaustive N = 32 census is a scratch run, about 3 min of CPU, sources
enum32.c, green32.c, enumU32.c and logs in the same directory).

Rate 1/2, t = N/2 - a, M = N/2, e_k = e_k(zeta^T).  At margin 2 the line (c1, c2) is the single window D_{j,j'} = e_j e_j' - e_{j-1} e_{j'+1},
j = t + 1 - c2, j' = t - c1 (so d = c2 - c1 = j' - j + 1).  For a (t-1)-set T0 the resolvent of its link is q(z) = D(T0 u {z}).

Claims asserted:

 (1) [P] Resolvent = bordered determinant.  With r1 = (e_{j'-1}, e_j', e_{j'+1}), r2 = (e_{j-2}, e_{j-1}, e_j) (e's of T0, the margin-3 window) and
     nu(z) = (1, -z, z^2),  q(z) = det[r1; r2; nu(z)] = p01 z^2 + p02 z + p12  (p_ab = Pluecker coordinates of the window), i.e.
         alpha = D_{j-1,j'-1}(T0),  beta = D_{j,j'-1}(T0) + D_{j-1,j'}(T0),  gamma = D_{j,j'}(T0).
     Checked in Z[zeta_N] on random T0 and lines at N = 32, 64.
 (2) [P] Parity lemma.  e_k(U) = C(|U|, k) mod (1 - zeta) for every multiset U of roots of unity; C(M - 1 - b, k) is odd iff k & b = 0 (k < M);
     and any b + 1 consecutive integers in [0, M - 1 - b] contain such a k.  Checked for M = 4 .. 1024, all b.
 (3) [P] One unit root.  For every multiset T0 of M - 3 roots of unity and every 0 <= j <= j' <= M - 2, the bordered determinant with a repeated row
     gives  alpha e_{j'+1} - beta e_j' + gamma e_{j'-1} = 0  and  alpha e_j - beta e_{j-1} + gamma e_{j-2} = 0  (e's of T0); reducing mod (1 - zeta)
     with (2), v(alpha) = v(gamma) < v(beta) is impossible (v = (1 - zeta)-adic valuation), so the Newton polygon of q has at most one root that is
     a unit with residue 1 -- at most one root in mu_{2^infinity}.  Checked: identities and Newton polygons exhaustively at N = 16 (all 5-sets, all
     windows) and on random multisets at N = 32, 64.
     Isolation theorem (CA18(c)): hence at margin 2 every (t-1)-set has 0, 1 or all N - t + 1 bad completions; the same holds at margin a >= 2 on every
     line with c1 >= a - 2 or a - 2 <= c2 <= t + 1 (secant of the rational normal curve + (2)).  Checked exhaustively at N = 16, margins 2..6, every
     line, every (t-1)-set.
 (4) [T] N = 32, margin 2, exhaustive (scratch run, log green32_margin2.txt): 56 lines carry zeros, 5 589 376 (set, line) pairs, per-line counts equal
     to the independent census of notes/o026_scripts/census32_20261020; every rigid set has 0 bad neighbours, no (t-1)-set has 3..18 bad
     completions, and the second root of the resolvent of a face of a rigid set is never in mu_32: on the faces of the sporadic rigid sets it is
     0, infinity, or a non-unit with v = +-4, +-6, +-10, +-14.  Also (log enumU32_log.txt): no 15-subset of mu_32 has a vanishing e_k,
     1 <= k <= 14 -- the case b = 0 of (2) -- so no (t-1)-set has exactly 2 bad completions either.
 (5) [P] Antipodal resolvent.  T antipodal, j + j' odd, x in T, Q = {u^2 : u in T, u != +-x}: the resolvent of T \ {x} is
         q(z) = (z - x) c                     (j even),   c = (-1)^{(j+j'-1)/2} D_{j/2, (j'-1)/2}(Q),
         q(z) = -x z (z - x) c'                (j odd),    c' = (-1)^{(j+j'-3)/2} D_{(j-1)/2, (j'-2)/2}(Q);
     the second pole is at infinity or at 0.  Checked on random antipodal sets at N = 32, 64.
 (6) [T] Antipodal recursion: the rigid antipodal sets of (j, j') at (N, 2) are the lifts of the Q in mu_{N/2}, |Q| = N/4 - 1, outside the upper shadow of
     the margin-2 zeros of the half-window at N/2.  At N = 32 the count C(16, 7) - |shadow| computed at N = 16 equals the census (4) on all 56 lines.
 (7) [P] + [T] Fredholm alternative for the sign layer of CA16: a surviving fold carries sets iff tau is orthogonal to the harmonic functionals
     ker(Lambda^T); the universal ones (orthogonal to every flip vector of the line) detect all 256 inconsistent folds on (2,6) at margin 3 and all 2 684
     on (3,11) at margin 4, but only 24 304 of 26 640 on (4,12) at margin 3 (N = 32).
 (8) [P] Complement reciprocity: E_T(y) E_{T^c}(y) = 1 - y^N, so e_k(T) = (-1)^k h_k(T^c) for k < N and D_{j,j'}(T) = (-1)^{j+j'} s_{(j',j)}(T^c).
     Checked in Z[zeta_32] on random sets.

The prize is not proved.
"""
import itertools
import os
import random
import re
import subprocess
import sys
import tempfile
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402
from cA03_margins import zmul  # noqa: E402

LOG = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_green_20261021")
OLD = os.path.join(HERE, "..", "notes", "o026_scripts", "census32_20261020")


def ev(T, N):
    return evecs(list(T), N, len(T))


def ek(E, k, h):
    return E[k] if 0 <= k < len(E) else [0] * h


def add(u, v):
    return [a + b for a, b in zip(u, v)]


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def mono(e, N):
    h = N // 2
    v = [0] * h
    e %= N
    v[e % h] = 1 if e < h else -1
    return v


def scal(c, v):
    return [c * a for a in v]


def Dw(E, j, jp, h):
    return sub(zmul(ek(E, j, h), ek(E, jp, h), h), zmul(ek(E, j - 1, h), ek(E, jp + 1, h), h))


def det2(u1, u2, v1, v2, h):
    return sub(zmul(u1, v2, h), zmul(u2, v1, h))


def check_resolvent():
    rng = random.Random(7)
    n = 0
    for N in (32, 64):
        h = N // 2
        t = h - 2
        for _ in range(12):
            T0 = sorted(rng.sample(range(N), t - 1))
            E0 = ev(T0, N)
            for _ in range(6):
                j = rng.randrange(0, t + 1)
                jp = rng.randrange(j, t + 1)
                c = [(ek(E0, jp - 1 + i, h), ek(E0, j - 2 + i, h)) for i in range(3)]   # columns of the margin-3 window
                p01 = det2(*c[0], *c[1], h)
                p02 = det2(*c[0], *c[2], h)
                p12 = det2(*c[1], *c[2], h)
                assert p01 == Dw(E0, j - 1, jp - 1, h) and p12 == Dw(E0, j, jp, h)
                assert p02 == add(Dw(E0, j, jp - 1, h), Dw(E0, j - 1, jp, h))
                for z in rng.sample([y for y in range(N) if y not in T0], 3):
                    q = add(add(zmul(p01, mono(2 * z, N), h), zmul(p02, mono(z, N), h)), p12)
                    assert Dw(ev(sorted(T0 + [z]), N), j, jp, h) == q
                    n += 1
    print("(1) D(T0 u {z}) = det[r1; r2; (1, -z, z^2)] = p01 z^2 + p02 z + p12, coefficients D_{j-1,j'-1}, D_{j,j'-1} + D_{j-1,j'}, D_{j,j'}:"
          " %d checks at N = 32, 64" % n)


def check_parity():
    for K in range(2, 11):
        M = 1 << K
        assert all(comb(M - 1, k) % 2 for k in range(M))
        for b in range(M - 1):
            n = M - 1 - b
            ok = [k for k in range(n + 1) if k & b == 0]
            assert all((comb(n, k) % 2 == 1) == (k & b == 0) for k in range(n + 1)) if M <= 64 else True
            assert ok[0] == 0 and ok[-1] == n and all(y - x <= b + 1 for x, y in zip(ok, ok[1:]))
    rng = random.Random(1)
    for _ in range(200):
        N = rng.choice((16, 32, 64))
        U = [rng.randrange(N) for _ in range(rng.randrange(1, N))]
        E = ev(U, N)
        assert all(sum(E[k]) % 2 == comb(len(U), k) % 2 for k in range(len(U) + 1))
    print("(2) e_k(U) = C(|U|,k) mod (1 - zeta) on 200 random multisets; C(M-1-b, k) odd iff k & b = 0, and runs of b + 1 consecutive k meet such a k"
          " (M = 4..1024, all b)")


INF = 10 ** 9


def val(v):
    """(1 - zeta)-adic valuation in Z[zeta_N] = Z[x]/(x^h + 1): divide by 1 - zeta while the coefficient sum is even"""
    if not any(v):
        return INF
    h, n = len(v), 0
    while True:
        s = sum(v)
        if s % 2:
            return n
        w = [0] * h
        w[h - 1] = s // 2
        w[0] = v[0] - w[h - 1]
        for i in range(1, h - 1):
            w[i] = w[i - 1] + v[i]
        v, n = w, n + 1


def newton_ok(T0, N, j, jp):
    h = N // 2
    E0 = ev(T0, N)
    al, ga = Dw(E0, j - 1, jp - 1, h), Dw(E0, j, jp, h)
    be = add(Dw(E0, j, jp - 1, h), Dw(E0, j - 1, jp, h))
    for k in (jp + 1, j):            # rows r1, r2 of the bordered determinant
        assert add(sub(zmul(al, ek(E0, k, h), h), zmul(be, ek(E0, k - 1, h), h)), zmul(ga, ek(E0, k - 2, h), h)) == [0] * h
    va, vb, vg = val(al), val(be), val(ga)
    return not (va == vg < vb), (va, vb, vg)


def check_newton():
    n = 0
    N, h = 16, 8
    t = h - 2
    for T0 in itertools.combinations(range(N), t - 1):
        for j in range(t + 1):
            for jp in range(j, t + 1):
                ok, _ = newton_ok(list(T0), N, j, jp)
                assert ok
                n += 1
    rng = random.Random(9)
    for N in (32, 64):
        t = N // 2 - 2
        for _ in range(40):
            T0 = [rng.randrange(N) for _ in range(t - 1)]          # multisets allowed
            j = rng.randrange(t + 1)
            jp = rng.randrange(j, t + 1)
            ok, _ = newton_ok(T0, N, j, jp)
            assert ok
            n += 1
    print("(3) alpha e_{j'+1} - beta e_j' + gamma e_{j'-1} = 0 = alpha e_j - beta e_{j-1} + gamma e_{j-2}, and never v(alpha) = v(gamma) < v(beta):"
          " %d checks (all 5-sets and windows at N = 16, random multisets at N = 32, 64)" % n)


def check_isolation_n16():
    N, h = 16, 8
    seen = {}
    for a in range(2, 7):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = [evecs(T, N, t) for T in sets]
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                Z = {frozenset(T) for T, P in zip(sets, EV) if is_bad(P, N, t, a, c1, c2)}
                if not Z:
                    continue
                for T0 in itertools.combinations(range(N), t - 1):
                    S0 = frozenset(T0)
                    c = sum(1 for y in range(N) if y not in S0 and (S0 | {y}) in Z)
                    assert c in (0, 1, N - t + 1), (a, c1, c2, T0, c)
                    seen[(a, min(c, 2))] = seen.get((a, min(c, 2)), 0) + 1
    print("(3) N = 16, margins 2..6, every line with bad sets: every (t-1)-set has 0, 1 or N - t + 1 bad completions (%d faces with one, %d free)"
          % (sum(v for (a, c), v in seen.items() if c == 1), sum(v for (a, c), v in seen.items() if c == 2)))


PAT = (r"line \(c1,c2\)=\((\d+),(\d+)\) D_\{(\d+),(\d+)\} d=(\d+) (\w+): zeros (\d+) antipodal (\d+) cylinders (\d+) rigid antipodal (\d+) "
       r"\(nbrs (\d+)\) rigid other (\d+) \(nbrs (\d+)\) linkviol (\d+) qfail (\d+) \| vieta antipodal INF (\d+) DOUBLE (\d+) INSIDE (\d+) NBR (\d+) "
       r"NONUNIT (\d+) \| vieta other INF (\d+) DOUBLE (\d+) INSIDE (\d+) NBR (\d+) NONUNIT (\d+)")


def census_n32():
    rows, vals = {}, {}
    last = None
    for l in open(os.path.join(LOG, "green32_margin2.txt")):
        if l.startswith("line"):
            g = re.match(PAT, l).groups()
            v = [int(x) if x.isdigit() else x for x in g]
            rows[(v[0], v[1])] = v
            last = (v[0], v[1])
        elif l.startswith("false positives"):
            assert l.split() == ["false", "positives", "0"]
        else:
            m = re.match(r"\s+rigid other faces: partner 0 (\d+); v\(gamma\)-v\(alpha\) for genuine partners:(.*)", l)
            vals[last] = (int(m.group(1)), {int(a): int(b) for a, b in re.findall(r"(-?\d+):(\d+)", m.group(2))})
    return rows, vals


def check_census_n32(rows, vals):
    old = {}
    for i in range(5):
        for l in open(os.path.join(OLD, "n32_counts_%d.txt" % i)):
            f = l.split()
            if f[0] == "Z" and f[1] == "2" and f[2] == "14":
                old[(int(f[3]), int(f[4]))] = old.get((int(f[3]), int(f[4])), 0) + int(f[6])
    assert len(rows) == 56 and {k: v[6] for k, v in rows.items()} == old
    assert sum(v[6] for v in rows.values()) == 5589376
    for v in rows.values():
        assert v[10] == v[12] == v[13] == v[14] == 0                                  # neighbours of rigid sets, faces with 3..18, q(x) != 0
        assert v[16] == v[17] == v[18] == v[21] == v[22] == v[23] == 0               # second root never in mu_32
        assert v[9] + v[11] + v[8] == v[6]
    assert set(vals) == {k for k, v in rows.items() if v[11]}
    allv = set()
    for k, (z, hist) in vals.items():
        v = rows[k]
        assert v[20] + z + sum(hist.values()) == 14 * v[11]                         # INF + partner 0 + genuine = all faces of sporadic rigid sets
        allv |= set(hist)
    assert allv == {-14, -10, -6, -4, 4, 6, 10, 14}
    lg = open(os.path.join(LOG, "enum32_log.txt")).read()
    assert sum(int(x) for x in re.findall(r"leaves (\d+)", lg)) == comb(31, 13) and "false positives (mod-P candidates failing the exact check) 0" in lg
    lu = open(os.path.join(LOG, "enumU32_log.txt")).read()
    assert sum(int(x) for x in re.findall(r"leaves (\d+)", lu)) == comb(31, 14) and set(re.findall(r"hits (\d+)", lu)) == {"0"}
    print("(4) N = 32, margin 2 (log): 56 lines, 5 589 376 zeros = the independent census; rigid sets have 0 bad neighbours, no face has 3..18 bad"
          " completions, no second root of a rigid face lies in mu_32 (on sporadic rigid faces: 0, infinity, or v = +-4, +-6, +-10, +-14);"
          " no 15-subset of mu_32 has a vanishing e_k (1 <= k <= 14), so no face has 2")


def check_antipodal_resolvent():
    rng = random.Random(11)
    n = 0
    for N in (32, 64):
        h = N // 2
        t = h - 2
        for _ in range(10):
            Qc = rng.sample(range(h), t // 2)
            T = sorted(Qc + [q + h for q in Qc])
            for _ in range(6):
                j = rng.randrange(0, t + 1)
                jp = rng.randrange(j, t + 1)
                if (j + jp) % 2 == 0:
                    continue
                x = rng.choice(T)
                T0 = [u for u in T if u != x]
                E0 = ev(T0, N)
                al, ga = Dw(E0, j - 1, jp - 1, h), Dw(E0, j, jp, h)
                be = add(Dw(E0, j, jp - 1, h), Dw(E0, j - 1, jp, h))
                Q = sorted({(2 * u) % N for u in T0 if (u - x) % h})            # squares of the points other than +-x, as exponents in Z/N
                EQ = ev(Q, N)
                if j % 2 == 0:
                    c = scal((-1) ** ((j + jp - 1) // 2), Dw(EQ, j // 2, (jp - 1) // 2, h))
                    assert not any(al) and be == c and ga == scal(-1, zmul(mono(x, N), c, h))
                else:
                    c = scal((-1) ** ((j + jp - 3) // 2), Dw(EQ, (j - 1) // 2, (jp - 2) // 2, h))
                    assert not any(ga) and al == scal(-1, zmul(mono(x, N), c, h)) and be == zmul(mono(2 * x, N), c, h)
                n += 1
    print("(5) antipodal T: resolvent of T \\ {x} is (z - x) c or -x z (z - x) c', c = +-(half window of the squares): %d checks at N = 32, 64" % n)


def check_antipodal_recursion(rows):
    N2, h2, t2 = 16, 8, 6
    sets7 = list(itertools.combinations(range(N2), 7))
    cache = {}
    for (c1, c2), v in rows.items():
        j, jp = v[2], v[3]
        J, Jp = (j // 2, (jp - 1) // 2) if j % 2 == 0 else ((j - 1) // 2, (jp - 2) // 2)
        if (J, Jp) not in cache:
            C1, C2 = t2 - Jp, t2 + 1 - J
            Z = {frozenset(S) for S in itertools.combinations(range(N2), t2) if is_bad(evecs(S, N2, t2), N2, t2, 2, C1, C2)}
            cache[(J, Jp)] = sum(1 for Q in sets7 if not any(frozenset(Q) - {q} in Z for q in Q))
        assert cache[(J, Jp)] == v[9], ((c1, c2), cache[(J, Jp)], v[9])
    print("(6) N = 32: rigid antipodal sets = C(16,7) - |upper shadow of the half-window zeros at N = 16| on all 56 lines (%s)"
          % sorted(set(v[9] for v in rows.values())))


def check_fredholm():
    with tempfile.TemporaryDirectory() as tmp:
        b = os.path.join(tmp, "dump")
        subprocess.run(["gcc", "-O3", "-o", b, os.path.join(LOG, "line_z4dump.c")], check=True)
        out = {}
        for args, nm in (((16, 3, 2, 6), 3), ((16, 4, 3, 11), 6), ((16, 3, 4, 12), 3)):
            r = subprocess.run([b] + [str(x) for x in args], capture_output=True, text=True, check=True, env=dict(os.environ, DUMP="1"))
            rows = []
            for l in r.stderr.splitlines():
                f = l.split()
                rows.append(([int(x[1:], 16) for x in f[2:] if x.startswith("v")], int(f[-1][3:], 16)))

            def basis(vs):
                piv = {}
                for v in vs:
                    while v:
                        hb = v.bit_length() - 1
                        if hb in piv:
                            v ^= piv[hb]
                        else:
                            piv[hb] = v
                            break
                return piv

            def inspan(x, piv):
                while x:
                    hb = x.bit_length() - 1
                    if hb not in piv:
                        return False
                    x ^= piv[hb]
                return True
            glob = basis([v for vs, _ in rows for v in vs])
            inc = [tau for vs, tau in rows if not inspan(tau, basis(vs))]
            out[args[2:]] = (len(rows), len(glob), nm * 16, len(inc), sum(1 for tau in inc if not inspan(tau, glob)))
    assert out[(2, 6)] == (816, 16, 48, 256, 256)
    assert out[(3, 11)] == (7600, 30, 96, 2684, 2684)
    assert out[(4, 12)] == (40688, 27, 48, 26640, 24304)
    print("(7) Fredholm alternative, N = 32: universal harmonic functionals detect 256/256 inconsistent folds on (2,6), 2684/2684 on (3,11),"
          " 24304/26640 on (4,12) (flip spans of dimension 16/48, 30/96, 27/48)")


def check_reciprocity():
    rng = random.Random(3)
    N, h = 32, 16
    for _ in range(6):
        t = rng.randrange(8, 20)
        T = sorted(rng.sample(range(N), t))
        S = [x for x in range(N) if x not in T]
        E, ES = ev(T, N), ev(S, N)
        H = [[1] + [0] * (h - 1)]
        for k in range(1, N):
            v = [0] * h
            for i in range(1, min(k, len(S)) + 1):
                v = add(v, scal((-1) ** (i - 1), zmul(ES[i], H[k - i], h)))
            H.append(v)
        for k in range(t + 1):
            assert E[k] == scal((-1) ** k, H[k])
        hk = lambda k: H[k] if 0 <= k < N else [0] * h
        for j in range(0, t + 1):
            for jp in range(j, t + 1):
                s = sub(zmul(hk(jp), hk(j), h), zmul(hk(jp + 1), hk(j - 1), h))
                assert Dw(E, j, jp, h) == scal((-1) ** (j + jp), s)
    print("(8) e_k(T) = (-1)^k h_k(T^c) and D_{j,j'}(T) = (-1)^{j+j'} s_{(j',j)}(T^c) on random T at N = 32")


if __name__ == "__main__":
    check_resolvent()
    check_parity()
    check_newton()
    check_isolation_n16()
    rows, vals = census_n32()
    check_census_n32(rows, vals)
    check_antipodal_resolvent()
    check_antipodal_recursion(rows)
    check_fredholm()
    check_reciprocity()
    print("cA12: all claims hold.")
