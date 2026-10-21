#!/usr/bin/env python3
"""Are the sporadic phases at l = 17 Jacobi-sum phases? Level 16: Z[zeta_16], primes above 17 <-> primitive 16th roots w mod 17.
For x in Z[zeta_16]: valuations v_w(x) (Hensel lift of w to Z/17^K), anti-real vector A(x)_w = v_w(x) - v_{w^-1}(x).
Bulks: e_2(U), U 5-subsets of mu_16. Jacobi sums J(a, b) = sum_{x != 0,1} chi^a(x) chi^b(1-x), chi(3^k) = zeta_16^k."""
import itertools, json
from collections import Counter, defaultdict
H = 8; K = 8; P = 17; MOD = P ** K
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
    e %= 16; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def add(a, b): return [x + y for x, y in zip(a, b)]
def conj(a):  # zeta -> zeta^-1
    r = [0] * H
    for i, c in enumerate(a):
        if c:
            z = zeta(-i); r = [x + c * y for x, y in zip(r, z)]
    return r
# Hensel lift of w0 (w0^8 = -1 mod 17) to Z/17^K
def lift(w):
    for _ in range(K + 2):
        f = (pow(w, 8, MOD) + 1) % MOD; df = 8 * pow(w, 7, MOD) % MOD
        w = (w - f * pow(df, -1, MOD)) % MOD
    assert (pow(w, 8, MOD) + 1) % MOD == 0
    return w
roots = {}
for j in range(1, 16, 2):
    w0 = pow(3, j, P); roots[j] = lift(w0)
def val(x, j):
    w = roots[j]; s = 0; pw = 1
    for c in x: s = (s + c * pw) % MOD; pw = pw * w % MOD
    if s == 0: return K
    v = 0
    while s % P == 0: s //= P; v += 1
    return v
def avec(x):
    v = {j: val(x, j) for j in roots}
    return tuple(v[j] - v[(16 - j) % 16] for j in sorted(roots))   # conj: w^j -> w^{-j}
ind = {pow(3, k, P): k for k in range(16)}
def jac(a, b):
    s = [0] * H
    for x in range(2, P):
        e = a * ind[x] + b * ind[(1 - x) % P]; s = add(s, zeta(e))
    return s
J = {(a, b): jac(a, b) for a in range(1, 16) for b in range(1, 16) if (a + b) % 16 != 0}
AJ = {k: avec(v) for k, v in J.items()}
jvecs = sorted(set(AJ.values()))
bulks = list(itertools.combinations(range(16), 5)); Au = {}
for U in bulks:
    E = [[1] + [0] * (H - 1), [0] * H, [0] * H]
    for x in U:
        z = zeta(x); E[2] = add(E[2], mul(z, E[1])); E[1] = add(E[1], z)
    if any(E[2]): Au[U] = avec(E[2])
nz = {U: a for U, a in Au.items() if any(a)}
cls = Counter(nz.values())
# single Jacobi sum match (up to sign of the vector, i.e. J or its conjugate) and small powers
jset = set(jvecs); match1 = 0; matchpow = 0; unmatched = Counter()
for a, c in cls.items():
    neg = tuple(-x for x in a)
    if a in jset or neg in jset: match1 += c
    elif any(tuple(m * x for x in jv) in (a, neg) for jv in jvecs for m in (2, 3, 4)): matchpow += c
    else: unmatched[a] += c
print(json.dumps(dict(jacobi_anti_real_vectors=len(jvecs), example_J=list(AJ.items())[:3], bulks_nonzero_at_17=len(nz), classes_at_17=len(cls),
                      bulks_matching_single_jacobi=match1, bulks_matching_jacobi_power=matchpow, unmatched_classes=len(unmatched),
                      unmatched_examples=list(unmatched.items())[:6], class_vectors=list(cls.items())[:12])))
