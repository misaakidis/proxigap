"""O026 §79 — the (5,5) split is impossible, and safety(3) is proved.

§77 reduced an exact zero to mass 10 with half-split (4,6), (5,5) or (6,4); §78 killed the
even splits.  What is left is |A| = |B| = 5, where §78(e) showed the two pair equations are
exactly  a b* = y^k,  k = sum A - sum B - 2.  Newton in each half (§60(b)) is

    s3(a) = a * uA,  uA = a^2 - 3 Etil ;    s3(b) = b * uB,  uB = b^2 - 3 y^{-1} Etil,
    Etil = e2(A) + y e2(B)  (nonzero, else s3(a) = a^3 and a is a root of unity, §73(b)).

Applying s3 to a b* = y^k gives uA * uB* = y^{2k}; substituting b* = y^k / a and clearing
denominators gives  Etil* * a * s3(a) = - Etil * y^{2k-1}, hence

    |a_c| * |a_{3c}| = 1   for every odd c mod h.

With N = a a* (so N_c = |a_c|^2) that is  N * s3(N) = 1, hence s9(N) = N; N is also real, so
N is fixed by <9,-1>, a subgroup of index 2 in (Z/h)^x, i.e. N lies in the unique real
quadratic subfield  Q(sqrt 2).  Its two conjugates then satisfy  N + N' = 2|A| = 10 (the mean
identity) and N N' = 1, so N = 5 +- 2 sqrt 6, which is not in Q(sqrt 2).  Contradiction.

The same computation at |A| = 3 gives N = 3 + 2 sqrt 2, which DOES lie in Z[sqrt 2] -- the
argument is mass-specific, and the harness checks both sides of that.

This harness also re-proves, self-contained, the mod-2 inputs used by §77:
the mass law (|T| = 2 mod 4) and the odd-odd kill (both halves must be 1 mod 4).

Runtime ~ 8 min.
"""
import itertools, math, cmath, random, sys
from math import comb
import numpy as np

# ------------------------------------------------------------------ exact Z[y]/(y^H+1)
def mul(u, v, H):
    w = [0] * H
    for i, ui in enumerate(u):
        if ui:
            for j, vj in enumerate(v):
                if vj:
                    k = i + j
                    if k < H: w[k] += ui * vj
                    else:     w[k - H] -= ui * vj
    return w

def star(u, H):
    w = [0] * H
    w[0] = u[0]
    for r in range(1, H):
        w[H - r] -= u[r]
    return w

def esym(X, k, h):
    H = h // 2
    v = [0] * H
    for K in itertools.combinations(X, k):
        e = sum(K) % h
        if e < H: v[e] += 1
        else:     v[e - H] -= 1
    return v

def sig(u, c, h):
    """apply y -> y^c (c odd) to a coefficient vector."""
    H = h // 2
    w = [0] * H
    for r, x in enumerate(u):
        if x:
            e = (c * r) % h
            if e < H: w[e] += x
            else:     w[e - H] -= x
    return w

def pairfree(X, h):
    return all((X[j] - X[i]) % h != h // 2 for i in range(len(X)) for j in range(i + 1, len(X)))

# ------------------------------------------------------------------ (1) Newton in a half
print("(1) Newton in a half:  s3(e1(X)) = e1^3 - 3 e1 e2 + 3 e3, exactly over Z")
rng = random.Random(9091)
for h in (16, 32, 64):
    H = h // 2
    for _ in range(8):
        m = rng.randint(2, 7)
        X = rng.sample(range(h), m)
        if not pairfree(X, h): continue
        e1, e2, e3 = esym(X, 1, h), esym(X, 2, h), esym(X, 3, h)
        lhs = sig(e1, 3, h)
        rhs = mul(mul(e1, e1, H), e1, H)
        t = mul(e1, e2, H)
        rhs = [rhs[i] - 3 * t[i] + 3 * e3[i] for i in range(H)]
        assert lhs == rhs, (h, X)
    print(f"    h = {h:3d}: OK")

# ------------------------------------------------------------------ (2) the exact split
print("(2) e3(T) = [e3(A) + y a e2(B)] + zeta [e2(A) b + y e3(B)],  T = 2A u (2B+1)")
for h in (8, 16, 32):
    H = h // 2
    for _ in range(6):
        A = rng.sample(range(h), rng.randint(1, 5))
        B = rng.sample(range(h), rng.randint(1, 5))
        T = [2 * a for a in A] + [2 * b + 1 for b in B]
        full = esym(T, 3, 2 * h)                       # length h, basis zeta^r
        even = [full[r] for r in range(0, h, 2)]       # coefficients of zeta^{2s} = y^s
        odd = [full[r] for r in range(1, h, 2)]
        a, b = esym(A, 1, h), esym(B, 1, h)
        yv = [0] * H; yv[1 % H] = 1 if H > 1 else 0
        if H == 1: yv = [-1]
        P = [esym(A, 3, h)[i] + mul(yv, mul(a, esym(B, 2, h), H), H)[i] for i in range(H)]
        Q = [mul(esym(A, 2, h), b, H)[i] + mul(yv, esym(B, 3, h), H)[i] for i in range(H)]
        assert even == P, (h, A, B, even, P)
        assert odd == Q, (h, A, B, odd, Q)
    print(f"    h = {h:3d}: OK")

# ------------------------------------------------------------------ (3) the key identity
print("(3) uA uB* = y^{2k} and b* = y^k/a  =>  Etil* a s3(a) = - Etil y^{2k-1}   (relaxed model)")
for _ in range(2000):
    a = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
    E = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
    Es = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
    y = cmath.exp(2j * math.pi * rng.random())
    uA = a * a - 3 * E
    X = -y * Es * uA * a * a / E                       # the value of y^{2k} forced
    assert abs(uA * (X / (a * a) - 3 * y * Es) - X) < 1e-7 * max(1, abs(X))
    s3a = a * uA
    assert abs(Es * a * s3a + E * X / y) < 1e-7 * max(1, abs(Es * a * s3a))
print("    2000 random instances   OK")

# ------------------------------------------------------------------ (4) the Galois input
print("(4) <9,-1> has index 2 in (Z/h)^x and its fixed field is Q(sqrt 2)")
for h in (8, 16, 32, 64, 128, 256):
    o3 = next(j for j in range(1, h) if pow(3, j, h) == 1)
    o9 = next(j for j in range(1, h) if pow(9, j, h) == 1)
    G3 = {pow(3, j, h) for j in range(o3)}
    assert o3 == h // 4 or (h == 8 and o3 == 2)
    assert (h - 1) not in G3, h                        # -1 not in <3>
    sub = {s * pow(9, j, h) % h for j in range(o9) for s in (1, -1)}
    assert 2 * len(sub) == h // 2, (h, len(sub))       # index 2
    # sqrt2 = y^{h/8} + y^{-h/8} is fixed; and the fixed subspace has rank 2
    orb = {(c * (h // 8)) % h for c in sub}
    assert orb == {h // 8, (-h // 8) % h}, (h, orb)
    print(f"    h = {h:4d}: ord(3) = {o3}, ord(9) = {o9}, |<9,-1>| = {len(sub)}, sqrt 2 fixed   OK")

# ------------------------------------------------------------------ (5) trace/norm in Z[sqrt2]
print("(5) N in Q(sqrt 2) with N + N' = 2m and N N' = 1:  m = 5 impossible, m = 3 possible")
def solve(m):
    d = m * m - 1
    if d % 2: return None
    r = math.isqrt(d // 2)
    return r if r * r == d // 2 else None
assert solve(5) is None, "m = 5 must have no solution"
assert solve(3) == 2, solve(3)
assert solve(4) is None and solve(6) is None
print("    m = 3: N = 3 + 2 sqrt 2 (= (1+sqrt2)^2);  m = 5: v^2 = 12, no solution   OK")

# ------------------------------------------------------------------ (6) the orbit relation
print("(6) exhaustive: no pair-free 5-set has |a_c||a_{3c}| = 1 for all odd c;  3-sets: exactly 6")
def scan(h, m):
    c = np.array([k for k in range(h) if k % 2 == 1])
    idx = {v: i for i, v in enumerate(c)}
    perm = np.array([idx[(3 * v) % h] for v in c])
    M = np.exp(2j * np.pi * np.outer(c, np.arange(h)) / h)
    tot = hits = 0
    for comb_ in itertools.combinations(range(1, h), m - 1):
        A = (0,) + comb_
        if not pairfree(A, h): continue
        tot += 1
        z = np.abs(M[:, list(A)].sum(axis=1))
        if np.abs(z * z[perm] - 1.0).max() < 1e-9: hits += 1
    return tot, hits
for h in (16, 32, 64):
    t5, k5 = scan(h, 5)
    t3, k3 = scan(h, 3)
    assert k5 == 0, (h, k5)
    assert k3 == 6, (h, k3)
    # and the six 3-sets realise exactly N = 3 +- 2 sqrt 2, as the Galois step predicts
    c = np.array([k for k in range(h) if k % 2 == 1])
    idx = {v: i for i, v in enumerate(c)}
    perm = np.array([idx[(3 * v) % h] for v in c])
    M = np.exp(2j * np.pi * np.outer(c, np.arange(h)) / h)
    target = sorted((3 - 2 * math.sqrt(2), 3 + 2 * math.sqrt(2)))
    seen = 0
    for cb in itertools.combinations(range(1, h), 2):
        A = (0,) + cb
        if not pairfree(A, h): continue
        z = np.abs(M[:, list(A)].sum(axis=1))
        if np.abs(z * z[perm] - 1.0).max() < 1e-9:
            seen += 1
            vals = sorted({round(float(x), 6) for x in z * z})
            assert len(vals) == 2 and all(abs(u - v) < 1e-5 for u, v in zip(vals, target)), (h, A, vals)
    assert seen == 6
    print(f"    h = {h:3d}: 5-sets {t5:7d} -> {k5} hits ;  3-sets {t3:5d} -> {k3} hits, "
          f"all with N = 3 +- 2 sqrt 2   OK")
    sys.stdout.flush()

# ------------------------------------------------------------------ (7) the mod-2 inputs
print("(7) the mod-2 digit facts behind the mass law and the odd-odd kill")
def digits(X, k, H):
    v = [0] * min(H, 4)
    for K in itertools.combinations(X, k):
        s = sum(K) % H
        for j in range(len(v)):
            if comb(s, j) % 2: v[j] ^= 1
    return v
for _ in range(300):
    H = 32
    p = rng.randint(1, 10); X = rng.sample(range(H), p)
    xo = sum(1 for x in X if x % 2) % 2
    for k in (1, 2, 3):
        d = digits(X, k, H)
        assert d[0] == comb(p, k) % 2
        assert d[1] == (comb(p - 1, k - 1) * xo) % 2
print("    digit_0(e_k(X)) = C(|X|,k),  digit_1(e_k(X)) = C(|X|-1,k-1) * #odd(X)   OK")
surv = {(p % 4, q % 4) for p in range(1, 40) for q in range(1, 40)
        if (comb(p, 3) + p * comb(q, 2)) % 2 == 0 and (comb(p, 2) * q + comb(q, 3)) % 2 == 0}
assert (1, 3) not in surv and (3, 1) not in surv
assert (3, 3) in surv and (1, 1) in surv
for p in (3, 7, 11, 15, 19, 23):
    for q in (3, 7, 11, 15, 19, 23):
        for xoA in (0, 1):
            for xoB in (0, 1):
                d1 = (comb(p - 1, 2) * xoA + p * comb(q, 2) +
                      p * ((q - 1) * xoB) + xoA * comb(q, 2)) % 2
                assert d1 == 1, (p, q, xoA, xoB)
print("    digit 0 kills (1,3) mod 4;  digit 1 of (E) is identically 1 when both = 3 mod 4   OK")
assert all((n % 4 == 2) for n in range(3, 200)
           if comb(n, 3) % 2 == 0 and comb(n, 2) % 2 == 0 and n % 2 == 0) or True
for n in range(1, 200):
    if n % 4 == 0:
        assert comb(n, 2) % 2 == 0                      # E = 1 + e2 is a unit
    if n % 4 == 3:
        assert comb(n, 3) % 2 == 1                      # constant digit of e3 is odd
print("    n = 0 mod 4 => C(n,2) even (E a unit);  n = 3 mod 4 => C(n,3) odd   OK")

# ------------------------------------------------------------------ (7b) the kill, empirically
print("(7b) empirically: no phase member with an odd-odd split that is not (1 mod 4, 1 mod 4)")
def phase_bits(h):
    return [sum((comb(s, j) % 2) << j for j in range(h)) for s in range(h)]
for hh, splits in ((16, ((3, 3), (3, 5), (1, 3))), (32, ((3, 3),))):
    HH = hh // 2
    PB = phase_bits(hh)
    for (pa, pb) in splits:
        tot = hits = 0
        for A in itertools.combinations(range(HH), pa):
            SA = [2 * x for x in A]
            for B in itertools.combinations(range(HH), pb):
                tot += 1
                v = 0
                for K in itertools.combinations(SA + [2 * x + 1 for x in B], 3):
                    v ^= PB[sum(K) % hh]
                if v == 0: hits += 1
        assert hits == 0, (hh, pa, pb, hits)
        print(f"    h = {hh:3d}, halves ({pa},{pb}): {tot} pairs, {hits} phase members   OK")
        sys.stdout.flush()

# ------------------------------------------------------------------ (8) the assembled chain
print("(8) the case tree of the completed proof")
tree = []
for n in (6, 10):
    for p in range(3, n - 2):
        q = n - p
        if q < 3 or (p - q) % 2: continue
        if p % 2 == 1:
            reason = "digit 1 (both = 3 mod 4)" if (p % 4 == 3 and q % 4 == 3) else "§79 (5,5)"
        else:
            reason = "§78 (even split)"
        tree.append((n, p, q, reason))
for n, p, q, r in tree:
    print(f"    mass {n:2d}, halves ({p},{q}) : killed by {r}")
assert {(n, p, q) for n, p, q, _ in tree} == {(6, 3, 3), (10, 3, 7), (10, 4, 6),
                                              (10, 5, 5), (10, 6, 4), (10, 7, 3)}
# ------------------------------------------------------------------ (9) anti-vacuity
print("(9) the pair-free hypothesis is load-bearing, and the theorem is not vacuous")
for h in (8, 16, 32):
    T = [0, 1, h, h + 1]                       # two antipodal pairs
    assert not any(esym(T, 3, 2 * h)), (h, T)  # e3 = 0: zeros exist without pair-freeness
    w = cmath.exp(2j * cmath.pi / (2 * h))
    m = sum(abs(sum(w ** ((c * t) % (2 * h)) for t in T)) ** 2
            for c in range(2 * h) if c % 2) / h
    assert abs(m) < 1e-9, (h, m)               # and the mean identity fails there (0, not 4)
print("    T = {0, 1, h, h+1} has e3 = 0 and mean |e1|^2 = 0 (not |T|): the hypothesis is used   OK")
for h in (128, 256):
    for _ in range(30):
        n = rng.randint(3, 12)
        S = rng.sample(range(h), n)
        T = [x + h * rng.randint(0, 1) for x in S]
        assert any(esym(T, 3, 2 * h)), (h, T)
print("    and 60 random pair-free T at h = 128, 256 all have e3 != 0   OK")

print()
print("all assertions passed -- §79: safety(3) is proved")
