"""[even-word instance of the Rung Theorem -- statement+proof in rung_theorem.md]
Rung (32->16) exact verification (descent_certificate_roadmap.md S2/S6).

For even words r on mu_32 (fiber words r = f(x^4)), m=5, a=6:
  claim (a): even-sector members  <->  Lambda_3(16, m'=3; r~)   [bijection]
  claim (b): every mixed member's agreement count decomposes as
             2*#{y: q1(y)=0, q0(y)=r~(y)} + #{y: q1!=0, (r~-q0)^2 = y q1^2}
so that  Lambda_6(32,5;r) = Lambda_3(16,3;r~) + Curve_6(16;r~)  exactly.

PREDICTION (recorded before first run): identity exact; Curve sector
larger at v2(p-1)>=6 primes (193: mu_64 exists) than v2(p-1)=5 (97).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations

import numpy as np
import sympy as sp

N = 32
M = 5
A = 6


def build_domain(p, n):
    g = pow(sp.primitive_root(p), (p - 1) // n, p)
    D = [pow(g, i, p) for i in range(n)]
    assert len(set(D)) == n
    return D


def interp_coeffs(xs, ys, p, k):
    dd = list(ys)
    for j in range(1, k):
        for i in range(k - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) * pow(xs[i] - xs[i - j], p - 2, p) % p
    coeffs = [0] * k
    coeffs[0] = dd[k - 1]
    for j in range(k - 2, -1, -1):
        new = [0] * k
        for i in range(k - 1):
            new[i + 1] = (new[i + 1] + coeffs[i]) % p
            new[i] = (new[i] - coeffs[i] * xs[j]) % p
        new[0] = (new[0] + dd[j]) % p
        coeffs = new
    return tuple(coeffs)


def lam_set(r, D, p, m, a):
    out = set()
    n = len(D)
    for S in combinations(range(n), a):
        xs = [D[i] for i in S[:m]]
        ys = [int(r[i]) for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != int(r[i]):
                ok = False
                break
        if ok:
            out.add(c)
    return out


def agree(c, r, D, p):
    cnt = 0
    for i, x in enumerate(D):
        v = 0
        for cf in reversed(c):
            v = (v * x + cf) % p
        cnt += (v == int(r[i]))
    return cnt


def run(p, nwords=3, seed=7):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    D32 = build_domain(p, N)
    D16 = sorted({x * x % p for x in D32}, key=lambda z: D32.index(z) if z in D32 else 0)
    D16 = list({x * x % p for x in D32})
    assert len(D16) == 16
    v2 = ((p - 1) & -(p - 1)).bit_length() - 1
    print(f"p={p} (v2(p-1)={v2}):")
    for w in range(nwords):
        # fiber word r = f(x^4) on mu_32 (even), pushdown r~ = f(y^2) on mu_16
        f = {}
        r32 = np.zeros(N, dtype=np.int64)
        for i, x in enumerate(D32):
            key = pow(x, 4, p)
            f.setdefault(key, int(rng.integers(0, p)))
            r32[i] = f[key]
        rt = np.array([f[pow(y, 2, p)] for y in D16], dtype=np.int64)

        L32 = lam_set(r32, D32, p, M, A)
        even = {c for c in L32 if c[1] == 0 and c[3] == 0}
        mixed = L32 - even
        L16 = lam_set(rt, D16, p, 3, A // 2)
        # claim (a): bijection even <-> L16 via q0 = (c0, c2, c4)
        proj = {(c[0], c[2], c[4]) for c in even}
        ok_a = proj == L16
        # claim (b): per-mixed-member accounting
        ok_b = True
        for c in mixed:
            q0 = (c[0], c[2], c[4])
            q1 = (c[1], c[3])
            twoE = S1 = 0
            for y in D16:
                q0y = (q0[0] + q0[1] * y + q0[2] * y * y) % p
                q1y = (q1[0] + q1[1] * y) % p
                ry = f[pow(y, 2, p)]
                if q1y == 0:
                    twoE += 2 * (q0y == ry)
                else:
                    S1 += ((ry - q0y) ** 2 - y * q1y * q1y) % p == 0
            if twoE + S1 != agree(c, r32, D32, p):
                ok_b = False
                break
        print(f"  word{w}: |L32|={len(L32)} even={len(even)} mixed={len(mixed)} "
              f"|L16|={len(L16)}  claim(a) {'PASS' if ok_a else 'FAIL'}  "
              f"claim(b) {'PASS' if ok_b else 'FAIL'}  "
              f"identity {len(L32)}={len(L16)}+{len(mixed)} "
              f"{'PASS' if len(L32) == len(L16) + len(mixed) and ok_a else 'FAIL'}")
        sys.stdout.flush()
    print(f"  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    for p in [int(x) for x in sys.argv[1:]] or [97, 193]:
        run(p)
