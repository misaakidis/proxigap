# Check the hand-derived closed form of the remaining equation (reflection case, level 4, s = -1, |E| = N-2):
#   DD = (CC - (n1-1)) (eta1 Se - So) - (eta3 Se - eta2 So)
# CC   = sum over the full Klein orbits of (s + 1/s), s = z^2      (the even part of E, folded once)
# eta_k = e_k(y_1..y_n1), y = z + 1/z over the n1 reflection pairs of E with no antipode in E
# Se = sum_{k even} eta_k r2^{n1-1-k},  So = sum_{k odd} eta_k r2^{n1-k},  r2 = sqrt 2.
# Real frame: z = t^m, m = 2a - (1 + n/4) odd, t = exp(i pi/n).
import sys, pickle, itertools
import numpy as np
from collections import Counter, defaultdict
from depth import val, mul, shift, n
N = n//2; q4 = n//4
one = np.zeros(n, dtype=object); one[0] = 1
def T(k):
    return shift(np.eye(1, n, 0, dtype=np.int64)[0], k).astype(object)
def omul(a, c):
    r = np.zeros(2*n, dtype=object)
    for i in range(n):
        if a[i] != 0: r[i:i+n] += a[i]*c
    return r[:n] - r[n:]
r2 = T(q4) + T(-q4)
def epoly(ys):
    e = [one.copy()]
    for y in ys:
        e = [e[0]] + [e[k] + omul(e[k-1], y) for k in range(1, len(e))] + [omul(e[-1], y)]
    return e
def r2pow(k):
    p = one.copy()
    for _ in range(k): p = omul(p, r2)
    return p
nn, pairs, out = pickle.load(open(f"depth{n}.pkl", "rb"))
tab = defaultdict(Counter); bad = 0
for E, v1, v2, vd in out:
    Es = set(E); full = []; half = []
    for a in E:
        m = 2*a - (1 + q4)
        if (a + N) % n in Es:
            full.append(m)
        else: half.append(m)
    # one representative per reflection pair (m, -m) and per Klein orbit
    halfp = sorted({min(m % (2*n), (-m) % (2*n)) for m in half}); n1 = len(halfp)
    fullo = sorted({min((2*m) % (2*n), (-2*m) % (2*n)) for m in full})      # s = z^2 up to conjugation
    CC = sum((T(k) + T(-k) for k in fullo), np.zeros(n, dtype=object))
    eta = epoly([T(m) + T(-m) for m in halfp]) + [np.zeros(n, dtype=object)]*4
    Se = sum((omul(eta[k], r2pow(n1-1-k)) for k in range(0, n1, 2)), np.zeros(n, dtype=object))
    So = sum((omul(eta[k], r2pow(n1-k)) for k in range(1, n1+1, 2)), np.zeros(n, dtype=object))
    Q1 = omul(eta[1], Se) - So; Q2 = omul(eta[3], Se) - omul(eta[2], So)
    Cp = CC - (n1-1)*one
    DD = omul(Cp, Q1) - Q2
    vDD = val(DD)
    if (vDD is None) != (vd is None): bad += 1
    tab[n1][(vd, vDD, val(Cp), val(Q1), val(Q2))] += 1
print("n", n, "sets", len(out), "disagreements on vanishing:", bad)
for n1 in sorted(tab):
    print("n1 =", n1, " (v(D), v(DD), v(CC-(n1-1)), v(Q1), v(Q2)) : count")
    for k, c in sorted(tab[n1].items(), key=lambda kv: str(kv[0])): print("   ", k, ":", c)
