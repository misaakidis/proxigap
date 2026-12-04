"""Round note §380: Lüroth hulls price every family; the energy of Conjecture B is a swap census (about five seconds).

Claims.
 (a) [P]+[T] Lüroth hull.  For a space Φ of locators, F(ratios of Φ) = F(g) (Lüroth) and deg g is the generic fibre
     size: deg g = deg gcd_i (f_i(X) f_1(x0) − f_1(X) f_i(x0)) − deg gcd(f_i).  Detected: orbit class n = 64 → 4 (base
     point = the core), antipodal and reflection classes n = 16 → 2 (X², X + c/X), product class → 1, planted random
     rational folds of degree 2, 3 → 2, 3.
 (b) [P]+[T] Price = rung measured in the hull.  A rich class has codim ≥ ⌊a/deg g⌋ − 1 inside R·F[g] (§378); this is
     tight on every family: orbit M = 4 rung 11 → 1 = 1, orbit M = 2 rung 5 → 1 = 1, antipodal and reflection rung 2
     → 0 = 0 (Nyquist), product class rung 2 → 1 = 1.  A fold does not shrink products (Kneser excess of structured
     and random spaces agree); it splits multiplication into deg g copies with ⌊a/deg g⌋ multipliers each.
 (c) [P] Swap identity.  In a product class, V_U(β) = V_{U'}(β) iff β is a root of (V_A − V_B)/X with A = U ∖ U',
     B = U' ∖ U (degree |A| − 2), so E_β − #U = Σ over swaps through β of their completions.
 (d) [T] Exhaustive over every β ∈ F_p (16 labels, 6-subsets, product class 315, p = 100417 with 2-adicity 6):
     β ∈ μ_32 ∖ μ_16 (reflection fixed points) excess max 156, mean 69; β ∈ μ_64 ∖ μ_32 excess ≤ 2; other β mean
     excess 0.79 (random model 0.98) with characteristic-0 maxima 204; the top poles take ≥ 80 % of their excess from
     3-swaps, β = (e_2A − e_2B)/(e_1A − e_1B).
Open: swap roots piling up at one β mod r (3-swaps: 2^34.8 roots, enumerable; longer swaps: §369), and births.
"""
import itertools, functools, os, random, sys
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026zzzzzy12_kronecker_flat as K


def polyops(p):
    def trim(f):
        f = [x % p for x in f]
        while len(f) > 1 and f[-1] == 0: f = f[:-1]
        return f
    def rem(a, b):
        a, b = trim(a), trim(b); ib = pow(b[-1], p - 2, p)
        while len(a) >= len(b) and a != [0]:
            c = a[-1] * ib % p; d = len(a) - len(b)
            for i, x in enumerate(b): a[i + d] = (a[i + d] - c * x) % p
            a = trim(a)
        return a
    def gcd(a, b):
        a, b = trim(a), trim(b)
        while b != [0]: a, b = b, rem(a, b)
        return a
    def ev(f, x):
        r = 0
        for c in reversed(f): r = (r * x + c) % p
        return r
    return trim, gcd, ev


def luroth(polys, p, rng):
    trim, gcd, ev = polyops(p)
    polys = [trim(f) for f in polys if any(x % p for x in f)]
    base = functools.reduce(gcd, polys); f1 = polys[0]; best = None
    for _ in range(3):
        x0 = rng.randrange(p)
        if ev(f1, x0) == 0 or ev(base, x0) == 0: continue
        G = None
        for fi in polys[1:]:
            a, b = ev(f1, x0), ev(fi, x0)
            h = [(a * (fi[j] if j < len(fi) else 0) - b * (f1[j] if j < len(f1) else 0)) % p for j in range(max(len(fi), len(f1)))]
            if any(h): G = h if G is None else gcd(G, h)
        if G is not None:
            d = len(trim(G)) - len(base)
            best = d if best is None else min(best, d)
    return best, len(base) - 1


def mul(f, g, p):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g): out[i + j] = (out[i + j] + x * y) % p
    return out


span = lambda vs, p, N: K.nullsp(K.nullsp(vs, N, p), N, p)


def hull_codim(Phi, dg, db):
    return (max(len(f) for f in Phi) - 1 - db) // dg + 1 - len(Phi)


def families(rng):
    out = []
    p = 7681; n = 64; X = K.make(p, n)
    for M, a, N in ((4, 11, 10), (2, 5, 18)):
        z = [pow(x, M, p) for x in X]; fb = {}
        for i, zz in enumerate(z): fb.setdefault(zz, []).append(i)
        cr = fb[1][1:]; lab = [y for y in sorted(fb) if y != 1]; fam = []; target = None
        for _ in range(200000):
            U = tuple(sorted(rng.sample(lab, N))); pr = functools.reduce(lambda s, y: s * y % p, U, 1)
            target = pr if target is None else target
            if pr == target: fam.append(K.locator([i for i in range(n) if i not in set(cr + [j for y in U for j in fb[y]])], X, p))
            if len(fam) >= 60: break
        out.append((f"orbit M={M}", span(fam, p, len(fam[0])), p, a))
    p2 = 65521; X16 = K.make(p2, 16); T10 = list(itertools.combinations(range(16), 10))
    comp = lambda T: [i for i in range(16) if i not in T]
    out.append(("antipodal", span([K.locator(comp(T), X16, p2) for T in T10 if all((i + 8) % 16 in T for i in T)], p2, 7), p2, 2))
    out.append(("reflection", span([K.locator(comp(T), X16, p2) for T in T10 if all((3 - i) % 16 in T for i in T)], p2, 7), p2, 2))
    pc = {}
    for U in itertools.combinations(range(16), 6): pc.setdefault(functools.reduce(lambda s, i: s * X16[i] % p2, U, 1), []).append(U)
    out.append(("product class", span([K.locator(list(U), X16, p2) for U in max(pc.values(), key=len)], p2, 7), p2, 2))
    return out


def energy_census(p=100417, L=16, N=6):
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in (2, 3, 523, 1569, 32, 6, 4, 16, 64)
                                            if (p - 1) % q == 0))
    while any(pow(g, (p - 1) // q, p) == 1 for q in range(2, 1000) if (p - 1) % q == 0 and all(q % d for d in range(2, q))):
        g += 1
    zz = lambda d: pow(g, (p - 1) // d, p)
    mu = [pow(zz(L), i, p) for i in range(L)]; labels = [y for y in mu if y != 1]
    cls = {}
    for U in itertools.combinations(labels, N): cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    fam = max(cls.values(), key=len); F = len(fam)
    C = np.array([K.locator(list(range(N)), list(U), p) for U in fam], dtype=np.int64)
    E = np.zeros(p, dtype=np.int64); betas = np.arange(p, dtype=np.int64)
    for s in range(0, p, 4096):
        b = betas[s:s + 4096]; vals = np.zeros((F, len(b)), dtype=np.int64); pw = np.ones(len(b), dtype=np.int64)
        for j in range(N + 1):
            vals = (vals + np.outer(C[:, j], pw)) % p; pw = pw * b % p
        vals.sort(axis=0)
        for k in range(len(b)):
            _, cnt = np.unique(vals[:, k], return_counts=True); E[s + k] = int((cnt * cnt).sum())
    ex = E - F
    mu2 = set(pow(zz(2 * L), i, p) for i in range(2 * L)); mu4 = set(pow(zz(4 * L), i, p) for i in range(4 * L))
    rest = [b for b in range(1, p) if b not in mu4]
    r2 = [int(ex[b]) for b in mu2 - set(mu)]; r4 = [int(ex[b]) for b in mu4 - mu2]
    top = sorted(rest, key=lambda b: -ex[b])[:5]; frac3 = []
    for b in top:
        vals = {}
        for U in fam:
            v = 1
            for y in U: v = v * (b - y) % p
            vals.setdefault(v, []).append(U)
        sz = Counter()
        for grp in vals.values():
            for U, W_ in itertools.combinations(grp, 2): sz[len(set(U) - set(W_))] += 2
        frac3.append(sz[3] / max(1, sum(sz.values())))
    return F, (max(r2), sum(r2) / len(r2)), max(r4), float(np.mean(ex[rest])), F * (F - 1) / p, int(ex[top[0]]), min(frac3)


if __name__ == "__main__":
    rng = random.Random(380)
    fams = families(rng); table = {}
    for name, Phi, p, a in fams:
        dg, db = luroth(Phi, p, rng); table[name] = (dg, hull_codim(Phi, dg, db), a // dg - 1)
    print("(a, b) family: (Luroth degree, codim in hull, price floor(a/deg g) - 1):", table)
    assert table == {"orbit M=4": (4, 1, 1), "orbit M=2": (2, 1, 1), "antipodal": (2, 0, 0),
                     "reflection": (2, 0, 0), "product class": (1, 1, 1)}
    p = 7681; planted = []
    for dg_ in (2, 3):
        g_ = [rng.randrange(p) for _ in range(dg_)] + [1]; h_ = [rng.randrange(p) for _ in range(dg_)] + [1]
        pw = lambda q, e: functools.reduce(lambda s, _: mul(s, q, p), range(e), [1])
        f_ = [rng.randrange(p), 1]
        Phi = [mul(f_, mul(pw(g_, i), pw(h_, 4 - i), p), p) for i in range(5)]
        planted.append(luroth(Phi, p, rng)[0])
    print("(a) planted folds of degree 2, 3 detected as", planted); assert planted == [2, 3]
    F, r2, r4, mrest, rand, topex, f3 = energy_census()
    print(f"(d) class {F}: mu_2L excess (max, mean) {r2}, mu_4L max {r4}, other beta mean {mrest:.3f} (random {rand:.3f}),"
          f" top {topex}, min 3-swap share among top poles {f3:.2f}")
    assert F == 315 and r2[0] == 156 and abs(r2[1] - 69) < 1 and r4 <= 2 and mrest < rand and topex == 204 and f3 >= 0.8
    print("ok")
