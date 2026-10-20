#!/usr/bin/env python3
"""cA03 -- odd t and higher margins in the characteristic-2 descent (section CA8 of
notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 1 min (gcc needed for the helper cA03_oddt.c).

Claims asserted:

 (1) [P] Odd t.  For |T| = t odd and any window D_{j,j'} = e_j e_{j'} - e_{j-1}e_{j'+1}, put
     K = C(t,j-1)C(t,j'+1) + C(t,j)C(t,j') and kappa_1 = C(t-1,j-2)C(t-1,j'+1) + C(t-1,j)C(t-1,j'-1) (mod 2).  If
     (K, kappa_1) != (0, 0) then D(T) is odd for every t-subset T of mu_N: modulo w^2 in F_2[Z/(N/2)] the fold value is
     K + m_1 kappa_1 w, m_1 = number of singles with odd exponent class, and multiplying T by zeta swaps the two
     parity classes.  Checked exhaustively over all folds at N = 16 (t = 5, 7) and N = 32 (t = 13, 11).

 (2) [P] Lines at any margin.  A bad set of a monomial line (x^{k+c_1}, x^{k+c_2}) at margin a kills every consecutive
     2 x 2 minor of its window; these are D_{t-c_2+1+s, t-c_1+s}, s = 0, ..., a-2.  So one minor with (K, kappa_1) != (0,0)
     (t odd) or one even minor with K = 1 (t even) leaves no bad set at all, and one odd minor with kappa_1 = kappa_2 = 1
     (t even) leaves only antipodal ones.  Checked against exact bad-set counts (rank of the window over Z[zeta_16],
     correlated agreement included) for all 28 lines at N = 16, margins 3 and 4.

 (3) [T] Extent (pure binomial parity): at N = 256, rate 1/2, the lines decided by (2) are, by margin a = 2..6,
     4096 + 2048, 5120, 3072 + 2560, 5632, 3072 + 1536 of 8128 (no bad set + only antipodal).

The prize is not proved.
"""
import itertools
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
b2 = lambda n, k: 1 if 0 <= k <= n and (k & ~n) == 0 else 0
K = lambda t, j, jp: (b2(t, j - 1) & b2(t, jp + 1)) ^ (b2(t, j) & b2(t, jp))
k1 = lambda t, j, jp: (b2(t - 1, j - 2) & b2(t - 1, jp + 1)) ^ (b2(t - 1, j) & b2(t - 1, jp - 1))
k2 = lambda t, j, jp: ((b2(t - 2, j - 2) & b2(t - 2, jp + 1)) ^ (b2(t - 2, j) & b2(t - 2, jp - 1))
                       ^ (b2(t - 2, j - 3) & b2(t - 2, jp)) ^ (b2(t - 2, j - 1) & b2(t - 2, jp - 2)))


def decided(t, a, c1, c2):
    mins = [(t - c2 + 1 + s, t - c1 + s) for s in range(a - 1)]
    if t % 2:
        return "none" if any((K(t, j, jp), k1(t, j, jp)) != (0, 0) for j, jp in mins) else None
    if any((j + jp) % 2 == 0 and K(t, j, jp) for j, jp in mins):
        return "none"
    if any((j + jp) % 2 == 1 and k1(t, j, jp) and k2(t, j, jp) for j, jp in mins):
        return "antipodal"
    return None


def check_oddt(binary):
    for N, t in ((16, 5), (16, 7), (32, 13), (32, 11)):
        out = subprocess.run([binary, str(N), str(t)], capture_output=True, text=True, check=True).stdout
        assert "violations 0" in out and "VIOLATION" not in out, out
        print("(1) " + out.strip())


def zmul(x, y, h):
    r = [0] * (2 * h)
    for i, xi in enumerate(x):
        if xi:
            for k, yk in enumerate(y):
                if yk:
                    r[i + k] += xi * yk
    return [r[i] - r[i + h] for i in range(h)]


def check_lines_n16():
    N = 16; h = 8
    for a in (3, 4):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        E = []
        for T in sets:
            P = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(t)]
            for n, e in enumerate(T):
                x = [0] * h
                x[e % h] = 1 if e < h else -1
                for k in range(n + 1, 0, -1):
                    P[k] = [u + v for u, v in zip(P[k], zmul(x, P[k - 1], h))]
            E.append(P)
        z = [0] * h
        lam = lambda P, k: [(-1) ** k * c for c in P[k]] if 0 <= k <= t else z
        D = t + a
        ndec = 0
        for c1 in range(D):
            for c2 in range(c1 + 1, D):
                p, dl = t - c1, c2 - c1
                bad = nonanti = 0
                for T, P in zip(sets, E):
                    r1 = [lam(P, i) for i in range(p, p + a)]
                    r2 = [lam(P, i - dl) for i in range(p, p + a)]
                    if all(not any(u - v for u, v in zip(zmul(r1[i], r2[k], h), zmul(r1[k], r2[i], h)))
                           for i in range(a) for k in range(i + 1, a)):
                        bad += 1
                        S = set(T)
                        nonanti += not all(((e + h) % N) in S for e in S)
                dec = decided(t, a, c1, c2)
                if dec == "none":
                    assert bad == 0, (a, c1, c2, bad)
                if dec == "antipodal":
                    assert nonanti == 0, (a, c1, c2, nonanti)
                ndec += dec is not None
        print("(2) N = 16, margin %d: %d of 28 lines decided by the descent; exact bad-set counts agree" % (a, ndec))


def check_extent():
    N = 256; h = 128
    want = {2: (4096, 2048), 3: (5120, 0), 4: (3072, 2560), 5: (5632, 0), 6: (3072, 1536)}
    for a, (wn, wa) in want.items():
        t = h - a
        n = an = 0
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                d = decided(t, a, c1, c2)
                n += d == "none"
                an += d == "antipodal"
        assert (n, an) == (wn, wa), (a, n, an)
    print("(3) N = 256: decided lines by margin 2..6 (none + antipodal of 8128):",
          ", ".join("%d+%d" % want[a] for a in want))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        binary = os.path.join(tmp, "cA03_oddt")
        subprocess.run(["gcc", "-O3", "-o", binary, os.path.join(HERE, "cA03_oddt.c")], check=True)
        check_oddt(binary)
    check_lines_n16()
    check_extent()
    print("cA03: all claims hold.")
