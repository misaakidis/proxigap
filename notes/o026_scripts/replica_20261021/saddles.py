#!/usr/bin/env python3
"""Replica test of 'no other saddles' at the horizon. N = 16, t = 6, margin 2, coordinate lines (rows e_{t-p+j}, j < 2).
Characteristic-0 classes: sets with identical window vector in Z[zeta_16]^4 (exact). Modulo a degree-one prime above p, classes can only
merge. Random-merging prediction for the energies E_k = sum over fibres of size^k:
  E_2 = S2 + (X^2 - S2)/P,  E_3 = S3 + 3(S2 X - S3)/P + (X^3 - 3 S2 X + 2 S3)/P^2,  P = p^4, S_k = sum of class sizes^k.
Reports observed against predicted, and the off-class pair excess in standard deviations (Poisson)."""
import itertools, math, json, sys
from collections import Counter

N, t = 16, 6; H = N // 2
def mul(a, b):
    r = [0] * H
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < H: r[k] += x * y
                    else: r[k - H] -= x * y
    return r
def zeta(e):
    e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
sets = list(itertools.combinations(range(N), t)); X = len(sets)
E = []
for T in sets:
    e = [[1] + [0] * (H - 1)] + [[0] * H for _ in range(t)]
    for x in T:
        z = zeta(x)
        for m in range(t, 0, -1): e[m] = [p + q for p, q in zip(e[m], mul(z, e[m - 1]))]
    E.append(e)

def prim_root16(p):
    for g in range(2, p):
        r = pow(g, (p - 1) // N, p)
        if pow(r, N // 2, p) == p - 1: return r
def red(v, w, p):
    s = 0; pw = 1
    for c in v: s = (s + c * pw) % p; pw = pw * w % p
    return s

out = []
for (p1, p2) in [(2, 4), (1, 4), (2, 5), (3, 5), (1, 3)]:
    idx = [t - p1, t - p1 + 1, t - p2, t - p2 + 1]
    keys0 = [tuple(tuple(E[i][m]) for m in idx) for i in range(X)]
    cls = Counter(keys0); sizes = list(cls.values())
    S2 = sum(c * c for c in sizes); S3 = sum(c ** 3 for c in sizes)
    for p in (17, 97, 113, 193):
        w = prim_root16(p); P = p ** 4
        kp = Counter(tuple(red(E[i][m], w, p) for m in idx) for i in range(X))
        E2 = sum(c * c for c in kp.values()); E3 = sum(c ** 3 for c in kp.values())
        E2p = S2 + (X * X - S2) / P
        E3p = S3 + 3 * (S2 * X - S3) / P + (X ** 3 - 3 * S2 * X + 2 * S3) / P ** 2
        off = E2 - S2; offp = (X * X - S2) / P
        z = (off - offp) / math.sqrt(max(offp, 1e-9) * 2)          # ordered pairs: count = 2 x Poisson(offp/2)
        out.append(dict(line=(p1, p2), p=p, classes=len(sizes), max_class=max(sizes), S2=S2, E2=E2, E2_pred=round(E2p, 1),
                        E3=E3, E3_pred=round(E3p, 1), offclass_pairs=off, offclass_pred=round(offp, 1), z=round(z, 2)))
        print(json.dumps(out[-1])); sys.stdout.flush()
