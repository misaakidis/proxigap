#!/usr/bin/env python3
"""o026zu -- Jacobi sums as isometries: the reflection of the quarter-window lattice.

Harness for notes/INDEPENDENT_JACOBI_REFLECTION_20261116.md.  Runtime about 5 seconds.
N = 2^n, K = Q(zeta_N), d = N/2, p = 1 mod N, g a primitive root, chi(g^i) = zeta^i,
omega = g^((p-1)/N), P_t = (p, zeta - omega^t) for odd t.  J_1 = J(chi, chi),
J_2 = J(chi^2, chi^2), computed exactly in Z[x]/(x^d + 1).

Claims encoded by the asserts.

1. [T] J_r conj(J_r) = p (so |sigma J_r| = sqrt p at every embedding), and
   J_1 lies in P_t iff the top binary digit of t is 0, J_2 lies in P_t iff the second digit is 0
   (N = 16, 32, 64, seven (N, p) pairs).
2. [T] With rho = conj(J_2)/J_1 (absolute value 1 at every embedding): an element alpha of Z[zeta]
   has alpha(omega^t) = 0 mod p for every odd t < N/4 iff rho*alpha is integral (300 random
   elements and 300 elements of (J_1, J_2) per pair).  Then rho*alpha has the same autocorrelation
   alpha*conj(alpha), in particular the same coefficient norm.
3. [T] All window vectors with coefficients in a box, by coefficient norm, and how many satisfy
   rho*alpha = zeta^c conj(alpha) for some c ("reflection-fixed").  The enumeration is complete
   for norm^2 < (box+1)^2.  Complete levels: N = 16, p = 17: norms 6, 7, 8 (16, 32, 32 vectors);
   p = 97: minimum 15 (16 vectors); p = 113: minimum 14 (16 vectors); every one reflection-fixed.
   [M] N = 32, box 2 (complete only below norm^2 9): the vectors of the smallest norms found are
   all reflection-fixed at p = 97, 193, 257, 353; vectors that are not fixed appear at larger norm.

The prize is not proved.
"""
import random
from collections import defaultdict

import numpy as np

def isprime(p): return all(p % q for q in range(2, int(p**.5) + 1))
def mul(a, b):
    d = len(a); out = [0] * d
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y:
                    t = i + k
                    if t >= d: out[t - d] -= x * y
                    else: out[t] += x * y
    return out
def conj(a):            # zeta -> zeta^-1
    d = len(a); out = [0] * d; out[0] = a[0]
    for i in range(1, d): out[d - i] -= a[i]
    return out
def setup(N, p):
    d = N // 2
    g = next(r for r in range(2, p) if all(pow(r, (p - 1) // q, p) != 1 for q in set(f for f in range(2, p) if (p - 1) % f == 0 and isprime(f))))
    ind = {pow(g, i, p): i for i in range(p - 1)}
    w = pow(g, (p - 1) // N, p)
    def jac(a, b):
        v = [0] * d
        for x in range(2, p):
            e = (a * ind[x] + b * ind[(1 - x) % p]) % N
            if e >= d: v[e - d] -= 1
            else: v[e] += 1
        return v
    return d, w, jac
def ev(v, w, t, p): return sum(c * pow(w, t * b, p) for b, c in enumerate(v)) % p

def check(N, p):
    d, w, jac = setup(N, p)
    J1, J2 = jac(1, 1), jac(2, 2)
    one = [0] * d; one[0] = p
    assert mul(J1, conj(J1)) == one and mul(J2, conj(J2)) == one       # |J|^2 = p everywhere
    odd = range(1, N, 2)
    assert all((ev(J1, w, t, p) == 0) == (t < N // 2) for t in odd)                      # (J1) = primes with top bit 0
    assert all((ev(J2, w, t, p) == 0) == (t % (N // 2) < N // 4) for t in odd)           # (J2) = primes with 2nd bit 0
    num = mul(conj(J2), conj(J1))                                       # rho = conj(J2)/J1 = conj(J2) conj(J1) / p
    rnd = random.Random(5)
    # membership in the quarter window  <=>  rho*alpha integral ; test on window elements and random elements
    win = [t for t in odd if t < N // 4]
    for _ in range(300):
        a = [rnd.randrange(-3, 4) for _ in range(d)]
        inw = all(ev(a, w, t, p) == 0 for t in win)
        integral = all(c % p == 0 for c in mul(a, num))
        assert inw == integral
        b = mul(mul(a, J1), [rnd.randrange(-2, 3) for _ in range(d)])   # in (J1) subset quarter window ideal
        b = [x + y for x, y in zip(b, mul(J2, [rnd.randrange(-2, 3) for _ in range(d)]))]
        assert all(ev(b, w, t, p) == 0 for t in win) and all(c % p == 0 for c in mul(b, num))
    return d, w, J1, J2, num, win

def accidents(N, p, B):
    d, w, J1, J2, num, win = check(N, p)
    h = d // 2; digs = np.arange(-B, B + 1)
    grids = np.stack(np.meshgrid(*[digs] * h, indexing="ij"), -1).reshape(-1, h).astype(np.int64)
    keyL = np.zeros(len(grids), dtype=np.int64); keyR = np.zeros(len(grids), dtype=np.int64)
    for i, t in enumerate(win):
        pw = np.array([pow(w, t * b, p) for b in range(d)], dtype=np.int64)
        L = (grids @ pw[:h]) % p; R = (-(grids @ pw[h:])) % p
        keyL = keyL * p + L; keyR = keyR * p + R
    order = np.argsort(keyR); ks = keyR[order]
    lo = np.searchsorted(ks, keyL, "left"); hi = np.searchsorted(ks, keyL, "right")
    out = []
    for i in np.nonzero(hi > lo)[0]:
        for j in order[lo[i]:hi[i]]:
            a = [int(x) for x in grids[i]] + [int(x) for x in grids[j]]
            if any(a): out.append(a)
    return out, num, d, w



def shifts(v):
    out, cur = set(), list(v)
    for _ in range(2 * len(v)):
        out.add(tuple(cur))
        cur = [-cur[-1]] + cur[:-1]
    return out


def table(N, p, B):
    acc, num, d, w = accidents(N, p, B)
    by = defaultdict(lambda: [0, 0])
    for a in acc:
        b = [c // p for c in mul(a, num)]
        assert mul(a, conj(a)) == mul(b, conj(b))
        k = sum(c * c for c in a)
        by[k][0] += 1
        by[k][1] += tuple(b) in shifts(conj(a))
    return len(acc), {k: tuple(v) for k, v in by.items()}


if __name__ == "__main__":
    for N, p in ((16, 17), (16, 97), (16, 113), (32, 97), (32, 193), (64, 193), (64, 257)):
        d, w, J1, J2, num, win = check(N, p)
        assert [c // p for c in mul(num, J1)] == conj(J2)          # rho J_1 = conj(J_2)
    print("1-2  digit ideals and the unimodular ratio: OK at 7 (N, p) pairs")
    n, t = table(16, 17, 2)
    assert n == 1376 and t[6] == (16, 16) and t[7] == (32, 32) and t[8] == (32, 32) and min(t) == 6
    assert t[9] == (80, 48)
    n, t = table(16, 97, 3)
    assert n == 592 and min(t) == 15 and t[15] == (16, 16)
    n, t = table(16, 113, 3)
    assert n == 464 and min(t) == 14 and t[14] == (16, 16)
    print("3    N=16: every minimal window vector is reflection-fixed (p = 17, 97, 113, complete levels)")
    n, t = table(32, 97, 2)
    assert n == 1440 and t[21] == (32, 32) and t[23] == (32, 32) and t[24] == (96, 32)
    n, t = table(32, 193, 2)
    assert n == 96 and t == {21: (32, 32), 26: (32, 32), 32: (32, 32)}
    n, t = table(32, 257, 2)
    assert n == 32 and t == {32: (32, 32)}
    n, t = table(32, 353, 2)
    assert n == 32 and t == {46: (32, 32)}
    print("3    N=32, box 2: smallest vectors found are reflection-fixed at p = 97, 193, 257, 353")
    print("PASS")
