"""Round note §383: the fibre recursion, Galois equivariance, saturation of swap multiplicities, and chirality (about a
minute).

Fibres: F = {U : |U| = N, prod U = pi, V_U(beta) = kappa}; two members differ by a swap (A, B) through beta
(V_A(beta) = V_B(beta), prod A = prod B), so F is a code in the Johnson scheme whose distances are swap sizes.
Claims.
 (a) [P] Packing.  If beta carries k swaps of size < 31, an independent set of the close graph is a code of distance 31,
     so max |F| <= (2k + 1) 2^123.7, within the budget 2^126.86 for k <= 4.  Swaps of size <= 30 have about 2^255.3
     = 1.41 r roots in total, so by Markov at most 28% of poles have k >= 5: the bound holds unconditionally for at
     least 72% of poles beta in F_r.
 (b) [P] Fibre recursion and partition.  |F| <= P_N(delta) + sum over swaps (A,B) through beta of size < delta of the
     completion fibre M_{N-|A|}(L - 2|A|).  Partition by W = U meet Z, Z = labels of the 3- and 4-swaps through beta:
     inside a part only swaps of size >= 5 act, and |F| <= sum_W P_{N-|W|}(255-|Z|; delta) / (1 - W_{>=5}).  At the
     heaviest pole (|Z| = 28) this is 2^118.7 at delta = 35 (8.1 bits of room); |Z| = 64 still fits at delta = 39.
 (c) [P]+[T] Galois equivariance.  sigma_u (x -> x^u, u odd) maps the swaps through a root to the swaps through its
     image; multiplicities are constant on Galois orbits.  [X] Strict localization (short swaps through a root of
     conductor d live on mu_d) is false: at n = 32 roots of conductor 16 use outside labels.
 (d) [T] Saturation.  Largest 3-swap multiplicity (61-bit prime, characteristic 0): 15, 34, 50 at n = 16, 32, 64; 50 at
     n = 128 (scratch run) and exactly 50 at n = 256 at r (exhaustive, §382).  A maximal family uses 28 labels.
 (e) [P]+[T] Chirality.  A reflection y -> c/y gives V_{sigma U}(beta) = kappa V_U(c/beta), so reflection collisions at
     one pole need beta^2 in mu_L (achiral poles = half labels).  At r the 3-swap classes pair with their mirrors
     (key beta^-256) with equal multiplicity (9 heavy classes and 20,000 random samples, no mismatch); the achiral key -1
     carries no 3-swaps (reflection moves have even size).  Achiral certificates pay r^2 for an accident.
 (f) [T] Step-5 lattice test (fpylll): at the heaviest pole BKZ-20 on 64 labels finds the 3-swap (norm sqrt 6); at a
     random pole nothing below about 1.2 times the Gaussian heuristic.
Open: proof of saturation (dyadic rigidity: vanishing sums of 2-power roots of unity cancel antipodally), 4-swap
saturation, and sparse medium swaps at chiral poles.
"""
import itertools, math, random, collections
import numpy as np

lc = lambda n, k: (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2) if 0 <= k <= n else -1e9


def lsum(ls):
    m = max(ls); return m + math.log2(sum(2 ** (x - m) for x in ls))


def P(L, N, d):
    return lc(L, N) - lsum([lc(N, i) + lc(L - N, i) for i in range((d - 1) // 2 + 1)])


def isprime(q):
    if q < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % a == 0: return q == a
    d, s = q - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1): continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1: break
        else: return False
    return True


def saturation(n):
    p = 2 ** 61 + 1
    while not (isprime(p) and ((p - 1) & -(p - 1)) == n): p += 2
    g = next(g for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); mu = [pow(z, i, p) for i in range(n)]
    T = [t for t in itertools.combinations(range(n), 3) if sum(t) % n == 0]
    E1 = [(mu[a] + mu[b] + mu[c]) % p for a, b, c in T]
    E2 = [(mu[a] * mu[b] + mu[a] * mu[c] + mu[b] * mu[c]) % p for a, b, c in T]
    S = [set(t) for t in T]; keys = collections.Counter()
    for i in range(len(T)):
        for k in range(i + 1, len(T)):
            if S[i] & S[k]: continue
            de, nu = (E1[i] - E1[k]) % p, (E2[i] - E2[k]) % p
            if de and nu: keys[pow(nu * pow(de, p - 2, p) % p, n, p)] += 1
    keys.pop(1, None)
    return max(keys.values())


def localization_n32():
    n = 32; p = 10 ** 9 + 7
    while not (isprime(p) and ((p - 1) & -(p - 1)) == n): p += 2
    g = next(g for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); mu = [pow(z, i, p) for i in range(n)]
    inv = lambda a: pow(a, p - 2, p)
    def root(A, B):
        e1 = lambda Q: (mu[Q[0]] + mu[Q[1]] + mu[Q[2]]) % p
        e2 = lambda Q: (mu[Q[0]] * mu[Q[1]] + mu[Q[0]] * mu[Q[2]] + mu[Q[1]] * mu[Q[2]]) % p
        den = (e1(A) - e1(B)) % p
        return None if den == 0 else (e2(A) - e2(B)) * inv(den) % p
    cls = collections.defaultdict(list)
    for t in itertools.combinations(range(n), 3): cls[sum(t) % n].append(t)
    roots = collections.defaultdict(list)
    for lst in cls.values():
        for A, B in itertools.combinations(lst, 2):
            if set(A) & set(B): continue
            b = root(A, B)
            if b and b not in mu: roots[b].append((A, B))
    equiv_ok = outside = 0; checked = 0
    for b, sw in roots.items():
        if len(sw) < 2: continue
        checked += 1
        imgs = {u: {root(tuple(sorted(u * a % n for a in A)), tuple(sorted(u * x % n for x in B))) for A, B in sw} for u in (3, 5, 7, 31)}
        equiv_ok += all(len(v) == 1 for v in imgs.values())
        stab = [u for u in range(1, n, 2) if imgs.get(u, None) == {b} or (u not in imgs and all(
            root(tuple(sorted(u * a % n for a in A)), tuple(sorted(u * x % n for x in B))) == b for A, B in sw))]
        d = next(d for d in (2, 4, 8, 16, 32) if all(u in stab for u in range(1, n, 2) if (u - 1) % d == 0))
        if d < n and not all(x % (n // d) == 0 for A, B in sw for x in A + B): outside += 1
    return checked, equiv_ok, outside


def lattice_test():
    from fpylll import IntegerMatrix, LLL, BKZ
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; m = r - 1
    FAC = {2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1, 906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2}
    g = 7; TAB = {}
    def bsgs(q, h, gq):
        s = math.isqrt(q) + 1
        if q not in TAB:
            t = {}; x = 1
            for j in range(s): t.setdefault(x, j); x = x * gq % r
            TAB[q] = (t, pow(pow(gq, s, r), r - 2, r))
        t, giant = TAB[q]; y = h
        for i in range(s + 1):
            if y in t: return (i * s + t[y]) % q
            y = y * giant % r
    def dlog(h):
        X = 0; M = 1
        for q, e in FAC.items():
            gq = pow(g, m // q, r); x = 0
            for i in range(e):
                hi = pow(h * pow(g, (m - x) % m, r) % r, m // q ** (i + 1), r)
                x += (bsgs(q, hi, gq) if q > 2 else (0 if hi == 1 else 1)) * q ** i
            qe = q ** e; t = ((x - X) * pow(M, -1, qe)) % qe; X += M * t; M *= qe
        return X % m
    z = pow(g, m // 256, r); mu = [pow(z, i, r) for i in range(256)]
    def shortest(beta, S):
        ell = [dlog((beta - mu[i]) % r) for i in S]; d = len(S); Wt = 2 ** 300
        rows = [[int(j == c) for c in range(d)] + [Wt * ell[j], Wt * i, Wt] for j, i in enumerate(S)]
        rows += [[0] * d + [Wt * m, 0, 0], [0] * d + [0, Wt * 256, 0]]
        A = IntegerMatrix.from_matrix(rows); LLL.reduction(A); BKZ.reduction(A, BKZ.Param(block_size=20, max_loops=4))
        best = min(math.sqrt(sum(A[i, j] ** 2 for j in range(d))) for i in range(A.nrows)
                   if not any(A[i, j] for j in range(d, A.ncols)) and any(A[i, j] for j in range(d)))
        gh = math.sqrt((d - 1) / (2 * math.pi * math.e)) * 2 ** ((math.log2(m) + 8 + 0.5 * math.log2(d)) / (d - 1))
        return best, gh
    heavy = 0x352eb4c8ac47b4858dccf08c2b8176898bc2f9bab4d99a888ad89259518c2d6a
    planted = sorted({0, 8, 28, 156, 24, 88, 96, 240, 32, 104, 192})
    rng = random.Random(383)
    S1 = sorted(planted + rng.sample([i for i in range(256) if i not in planted], 64 - len(planted)))
    S2 = sorted(rng.sample(range(256), 64))
    return shortest(heavy, S1), shortest(rng.randrange(2, r), S2)


if __name__ == "__main__":
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; B = math.log2(r) - 128
    assert P(255, 131, 31) < B < P(255, 131, 29)
    roots30 = math.log2(sum(2 ** (2 * lc(256, s) - 9 + math.log2(max(s - 2, 1))) for s in range(3, 31)))
    kmax = int((2 ** (B - P(255, 131, 31)) - 1) // 2); frac = 2 ** (roots30 - math.log2(r)) / (kmax + 1)
    print(f"(a) packing at distance 31: 2^{P(255, 131, 31):.1f}; allowed short swaps per pole {kmax}; total short-swap roots "
          f"{2 ** (roots30 - math.log2(r)):.2f} r; poles possibly exceeding: <= {frac:.2f}")
    assert kmax == 4 and frac < 0.29
    part = lsum([lc(28, j) + P(255 - 28, 131 - j, 35) for j in range(29)])
    part64 = lsum([lc(64, j) + P(255 - 64, 131 - j, 39) for j in range(65)])
    print(f"(b) partitioned packing: |Z|=28, delta=35: 2^{part:.1f}; |Z|=64, delta=39: 2^{part64:.1f}; budget 2^{B:.2f}")
    assert B - part > 8 and B - part64 > 7
    checked, eq, outside = localization_n32()
    print(f"(c) n=32: {checked} roots of multiplicity >= 2; Galois images stay single-rooted for {eq}; outside-label families {outside}")
    assert eq == checked and outside > 0
    sats = [saturation(n) for n in (16, 32, 64)]
    print("(d) largest 3-swap multiplicity at n = 16, 32, 64:", sats); assert sats == [15, 34, 50]
    (hv, gh1), (rv, gh2) = lattice_test()
    print(f"(f) lattice: heavy pole shortest {hv:.2f} (GH {gh1:.1f}); random pole {rv:.2f} (GH {gh2:.1f})")
    assert abs(hv - math.sqrt(6)) < 1e-9 and rv > 0.9 * gh2
    print("ok")
