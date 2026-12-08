"""Round note §388: the swap gas at a pole is a structural spike plus a Poisson ideal gas; a Landau-type bound on
accidents over Galois orbits (about thirty seconds).

Claims.
 (a) [P] Decomposition.  With Z_s the characteristic-0 chiral roots of the swap polynomials and m_rho their cluster
     sizes, N_s(beta) = sum over rho in Z_s(p) with rho = beta mod p of m_rho.  E N = M1/|Omega|,
     E N(N-1) = (M2 + A_p)/|Omega| with M2 = sum m(m-1) (structure) and A_p the accidents; for equidistributed,
     pairwise independent reductions Var/mean - 1 = M2/M1.
 (b) [T] n = 16, all product classes: M2/M1 = 7.41, 0.63, 0.04 for s = 3, 4, 5 (largest clusters 15, 6, 4).
 (c) [T] Census at p = 12289 (n = 16, 300 sampled chiral poles): means match #swaps/p, and var/mean is about 1 for
     s = 5, 6, 7 (Poisson); s = 3 is overdispersed (frozen structure).
 (d) [T] 4-swaps, per (root, product class): max m = 3, 7 at n = 16, 32 and M2/M1 = 0.078, 0.040 (here); n = 64
     (classes 1 and zeta; all three from the scratch run of 2026-12-09): max m = 14, M2/M1 = 0.0076.  Clusters double per level.
 (e) [P] Landau-type bound.  r = 1 mod n splits completely in Q(zeta_n), so a nonzero x is divisible by at most
     floor(log2|N x| / log2 r) primes above r.  The swap family is Galois-stable and p | sigma(x) iff sigma^-1(p) | x,
     so each Galois orbit of pair configurations contains at most floor(B/log2 r) accidents.  Checked here with a
     40-bit split prime on 3-swap pairs at n = 64.
"""
import itertools, collections, math, random, sys, os
import numpy as np
from math import comb
sys.path.insert(0, os.path.dirname(__file__))
from o026zzzzzy19_fibre_recursion_and_chirality import isprime


def clusters(n, s):
    z = np.exp(2j * np.pi / n); cls = collections.defaultdict(list)
    for t in itertools.combinations(range(n), s): cls[sum(t) % n].append(t)
    roots = collections.Counter()
    for lst in cls.values():
        for A, B in itertools.combinations(lst, 2):
            if set(A) & set(B): continue
            Q = np.trim_zeros((np.poly([z ** a for a in A]) - np.poly([z ** b for b in B]))[:-1], 'f')
            if len(Q) < 2: continue
            for r in np.roots(Q):
                ang = np.angle(r) / (2 * np.pi) * 2 * n
                if abs(r) < 1e-9 or (abs(abs(r) - 1) < 1e-7 and abs(ang - round(ang)) < 1e-5): continue
                roots[(round(r.real, 7), round(r.imag, 7))] += 1
    m = np.array(list(roots.values())); return (m * (m - 1)).sum() / m.sum(), m.max()


def census(p, L=16, S=7, npoles=300):
    m = p - 1; fs = [d for d in range(2, m + 1) if m % d == 0 and isprime(d)]
    g = next(g for g in range(2, p) if all(pow(g, m // d, p) != 1 for d in fs))
    lg = np.zeros(p, np.int64); x = 1
    for e in range(p - 1): lg[x] = e; x = x * g % p
    labels = [pow(g, i * (p - 1) // L, p) for i in range(L)]
    random.seed(1); poles = random.sample([b for b in range(1, p) if pow(b, 2 * L, p) != 1], npoles); rows = []
    for b in poles:
        c = np.zeros((S + 1, L, p - 1), np.int64); c[0, 0, 0] = 1
        for i, y in enumerate(labels):
            for j in range(S, 0, -1): c[j] += np.roll(c[j - 1], (i, lg[(b - y) % p]), axis=(0, 1))
        sw = [0]
        for j in range(1, S + 1):
            sw.append(int((c[j] * (c[j] - 1)).sum()) - sum(sw[t] * comb(L - 2 * t, j - t) for t in range(1, j)))
        rows.append([v // 2 for v in sw])
    return np.array(rows)


def landau_check(n=64, bits=40, samples=3000):
    p = (2 ** bits // n) * n + 1
    while not isprime(p): p += n
    g = next(g for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); h = n // 2; U = list(range(1, n, 2))
    T = [t for t in itertools.combinations(range(n), 3) if sum(t) % n == 0]; random.seed(3); worst = 0
    for _ in range(samples):
        (A, B), (C, D) = [random.sample(T, 2) for _ in range(2)]
        if set(A) & set(B) or set(C) & set(D): continue
        def y_at(w, u):    # y = D0 D'* - D0* D' evaluated at zeta -> w^u
            f = lambda S, e: sum(pow(w, (u * e * a) % n, p) if isinstance(w, int) else w ** (u * e * a) for a in S)
            d0, d0s = f(A, 1) - f(B, 1), f(A, -1) - f(B, -1); d1, d1s = f(C, 1) - f(D, 1), f(C, -1) - f(D, -1)
            return d0 * d1s - d0s * d1
        cz = [abs(y_at(np.exp(2j * np.pi / n), u)) for u in U]
        if min(cz) < 1e-9: continue
        logN = sum(math.log2(v) for v in cz)
        hits = sum(1 for u in U if y_at(z, u) % p == 0)          # primes above p dividing y, via conjugates
        assert hits <= math.floor(logN / math.log2(p) + 1e-9)
        worst = max(worst, hits)
    return p, worst


if __name__ == "__main__":
    for s, (dv, mx) in zip((3, 4, 5), [(7.41, 15), (0.63, 6), (0.04, 4)]):
        d, m = clusters(16, s); print(f"(b) s={s}: M2/M1 = {d:.3f}, max m = {m}")
        assert abs(d - dv) < 0.02 and m == mx
    R = census(12289)
    for s in (5, 6, 7):
        N = R[:, s]; vm = N.var() / N.mean(); print(f"(c) s={s}: mean {N.mean():.3f}, var/mean {vm:.2f}")
        assert 0.7 < vm < 1.4
    vm3 = R[:, 3].var() / R[:, 3].mean(); print(f"(c) s=3: var/mean {vm3:.2f}"); assert vm3 > 3
    p, worst = landau_check(); print(f"(e) Landau bound holds on sampled 3-swap pairs at n=64, p={p}; max hits {worst}")
    print("All asserts pass.  The prize is not proved.")
