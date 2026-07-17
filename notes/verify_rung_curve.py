"""[enumerator instance of the Rung Theorem -- statement+proof in rung_theorem.md]
Curve-census enumerator + descent-computed census (roadmap S2/S3).

The mixed sector at level n equals the norm-form curve census at level
n/2:  q0(y) + x q1(y) = r~(y)  at points y = x^2, x in mu_n.  Since
deg q1 <= 1, a mixed codeword has at most one E-type fiber (q1(y)=0),
so any survivor with >= a agreements has >= a-2 S-type points; for
a >= 7 it is found by solving the 5x5 linear system on some 5 of its
S-points (with sign choices x = +-sqrt(y)).  Enumerating C(n/2,5)*2^5
sign-subsets is exhaustive and feasible where direct C(n,a) is not.

PREDICTIONS (recorded before running):
  P1: enumerator reproduces the known direct mixed counts at (32,5,a=6):
      ~7000/7196/6948 at p=97 and ~3984/4068/4056 at p=193.
  P2: (64->32) rung at a=12 (subcritical, p=193): curve sector empty or
      tiny; even sector = level-32 census at a'=6 (near-critical there).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations, product

import numpy as np
import sympy as sp


def build_domain(p, n):
    g = pow(sp.primitive_root(p), (p - 1) // n, p)
    D = [pow(g, i, p) for i in range(n)]
    assert len(set(D)) == n
    return D


def solve5(rows, rhs, p):
    """Gaussian elimination mod p for a 5x5 system; None if singular."""
    A = [row[:] + [rhs[i]] for i, row in enumerate(rows)]
    nvar = 5
    r = 0
    piv = []
    for c in range(nvar):
        pr = next((i for i in range(r, 5) if A[i][c] % p), None)
        if pr is None:
            return None
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [v * inv % p for v in A[r]]
        for i in range(5):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(nvar + 1)]
        piv.append(c)
        r += 1
    return [A[i][nvar] for i in range(5)]


def curve_census(rt_vals, Dh, sq, p, a_units):
    """Mixed-sector census: distinct (q0,q1), q1 != 0, with
    2*E + S >= a_units, where E,S as in the rung accounting.
    Dh = mu_{n/2} (list), sq[y] = one square root of y in mu_n,
    rt_vals[y] = pushdown word value."""
    found = set()
    h = len(Dh)
    for S5 in combinations(range(h), 5):
        ys = [Dh[i] for i in S5]
        for signs in product((1, -1), repeat=5):
            rows = []
            rhs = []
            for y, s in zip(ys, signs):
                x = sq[y] * s % p
                rows.append([1, y, y * y % p, x, x * y % p])
                rhs.append(rt_vals[y])
            sol = solve5(rows, rhs, p)
            if sol is None:
                continue
            q0 = (sol[0], sol[1], sol[2])
            q1 = (sol[3], sol[4])
            if q1[0] == 0 and q1[1] == 0:
                continue
            key = q0 + q1
            if key in found:
                continue
            twoE = Sc = 0
            for y in Dh:
                q0y = (q0[0] + q0[1] * y + q0[2] * y * y) % p
                q1y = (q1[0] + q1[1] * y) % p
                ry = rt_vals[y]
                if q1y == 0:
                    twoE += 2 * (q0y == ry)
                else:
                    Sc += ((ry - q0y) ** 2 - y * q1y * q1y) % p == 0
            if twoE + Sc >= a_units:
                found.add(key)
    return found


def rs_census(r_vals, D, p, m, a):
    """Direct subset/interpolation census (verify_linkA2 method)."""
    from verify_rung32 import interp_coeffs
    out = set()
    n = len(D)
    for S in combinations(range(n), a):
        xs = [D[i] for i in S[:m]]
        ys = [r_vals[D[i]] for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != r_vals[D[i]]:
                ok = False
                break
        if ok:
            out.add(c)
    return out


def make_fiber_word(D, p, rng):
    f = {}
    vals = {}
    for x in D:
        key = pow(x, 4, p)
        f.setdefault(key, int(rng.integers(0, p)))
        vals[x] = f[key]
    return vals, f


def validate_32(p, nwords=3):
    """P1: curve enumerator vs known direct mixed counts at (32,5,a=6)."""
    t0 = time.time()
    rng = np.random.default_rng(7)
    D32 = build_domain(p, 32)
    D16 = list({x * x % p for x in D32})
    sq = {}
    for x in D32:
        sq.setdefault(x * x % p, x)
    for w in range(nwords):
        r_vals, f = make_fiber_word(D32, p, rng)
        rt_vals = {y: f[pow(y, 2, p)] for y in D16}
        cc = curve_census(rt_vals, D16, sq, p, 6)
        print(f"  p={p} word{w}: curve-census={len(cc)}")
        sys.stdout.flush()
    print(f"  [{time.time()-t0:.0f}s]")


def rung_64_32(p, a=12):
    """P2: descent-computed level-64 census at subcritical a."""
    t0 = time.time()
    rng = np.random.default_rng(7)
    D64 = build_domain(p, 64)
    D32 = list({x * x % p for x in D64})
    sq = {}
    for x in D64:
        sq.setdefault(x * x % p, x)
    r_vals, f = make_fiber_word(D64, p, rng)   # fiber word f(x^4) on mu_64
    rt_vals = {y: f[pow(y, 2, p)] for y in D32}
    even = rs_census(rt_vals, D32, p, 3, a // 2)
    cc = curve_census(rt_vals, D32, sq, p, a)
    print(f"p={p} (64->32, a={a}): even-sector (= level-32 census, a'={a//2}) "
          f"= {len(even)}; curve sector = {len(cc)}; "
          f"DESCENT TOTAL Lambda_64 = {len(even) + len(cc)}  "
          f"[{time.time()-t0:.0f}s]")
    sys.stdout.flush()


if __name__ == "__main__":
    sys.path.insert(0, 'notes')
    mode = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if mode == "validate":
        for p in (97, 193):
            validate_32(p)
    else:
        rung_64_32(193, a=int(sys.argv[2]) if len(sys.argv) > 2 else 12)
