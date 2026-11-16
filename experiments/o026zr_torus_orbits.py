#!/usr/bin/env python3
"""o026zr -- torus orbits of split locators: bad sets of a pencil, one rotation class at a time.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 5.  Runtime about 1 minute,
standard library only, seeded.  N = 16, p = 97, k = 8, t = 5, c = 3.  For a t-set A of exponents
and y in F_p^*, yA = {y zeta^a : a in A}; its locator is sum_i lambda_i(A) y^(t-i) X^i.

Claims encoded by the asserts ([T]).
1. There are 273 rotation classes of 5-sets.  For 40 random pencils and a random class each, the
   y in F_p^* for which yA is bad are exactly the y at which all 2 x 2 minors of
   [sum_i lambda_i y^(t-i) a_(j+i) | sum_i lambda_i y^(t-i) b_(j+i)]_(j<c) vanish (3840 triples).
2. For every pencil with two unit syndromes (28 pencils) and every class with a bad member, all
   16 rotations of the class are bad: 12 such (pencil, class) pairs, none partial.
3. For 60 random pencils, every class with a bad member has exactly one bad rotation (23 classes).

The prize is not proved.
"""
import itertools, random
p, N, k, t = 97, 16, 8, 5
w = N - k; c = w - t
g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
rnd = random.Random(8)
def locator(pts):
    L = [1]
    for x in pts:
        L = [(-x * L[0]) % p] + [(L[j - 1] - x * L[j]) % p for j in range(1, len(L))] + [L[-1]]
    return L
def bad_z(pts, a, b):
    L = locator(pts)
    la = [sum(L[i] * a[j + i] for i in range(t + 1)) % p for j in range(c)]
    lb = [sum(L[i] * b[j + i] for i in range(t + 1)) % p for j in range(c)]
    if not any(lb): return "vertex" if not any(la) else None
    j0 = next(j for j in range(c) if lb[j]); z = (-la[j0] * pow(lb[j0], -1, p)) % p
    return z if all((la[j] + z * lb[j]) % p == 0 for j in range(c)) else None
necklaces = {}
for A in itertools.combinations(range(N), t):
    key = min(tuple(sorted((x + s) % N for x in A)) for s in range(N))
    necklaces.setdefault(key, A)


def minors_roots(A, a, b):
    lam = locator([pow(om, e, p) for e in A])
    roots = []
    for y in range(1, p):
        la = [sum(lam[i] * pow(y, t - i, p) * a[j + i] for i in range(t + 1)) % p for j in range(c)]
        lb = [sum(lam[i] * pow(y, t - i, p) * b[j + i] for i in range(t + 1)) % p for j in range(c)]
        if all((la[i] * lb[j] - la[j] * lb[i]) % p == 0 for i in range(c) for j in range(i + 1, c)):
            roots.append(y)
    return roots


if __name__ == "__main__":
    assert len(necklaces) == 273
    tests = 0
    for _ in range(40):
        a = [rnd.randrange(p) for _ in range(w)]
        b = [rnd.randrange(p) for _ in range(w)]
        A = rnd.choice(list(necklaces.values()))
        R = minors_roots(A, a, b)
        for y in range(1, p):
            assert (bad_z([y * pow(om, e, p) % p for e in A], a, b) is not None) == (y in R)
            tests += 1
    assert tests == 3840
    print("1  scaled-locator identity: OK on 3840 triples")
    full = part = 0
    for i, j in itertools.combinations(range(w), 2):
        a = [0] * w
        b = [0] * w
        a[i] = 1
        b[j] = 1
        for A in necklaces.values():
            hits = sum(1 for s in range(N) if bad_z([pow(om, (e + s) % N, p) for e in A], a, b) is not None)
            if hits:
                full += hits == N
                part += hits != N
    assert (full, part) == (12, 0), (full, part)
    print("2  unit-syndrome pencils: 12 classes with a bad member, all 16 rotations bad in each")
    from collections import Counter
    hist = Counter()
    for _ in range(60):
        a = [rnd.randrange(p) for _ in range(w)]
        b = [rnd.randrange(p) for _ in range(w)]
        for A in necklaces.values():
            n = sum(1 for s in range(N) if bad_z([pow(om, (e + s) % N, p) for e in A], a, b) is not None)
            if n:
                hist[n] += 1
    assert dict(hist) == {1: 23}, hist
    print("3  random pencils: 23 classes with a bad member, one bad rotation each")
    print("PASS")
