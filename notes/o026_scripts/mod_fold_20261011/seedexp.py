import sys, json, itertools, collections
from math import comb
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026ks_hole_fold_plane import Cyc
n = 64; C = Cyc(n); N2 = 2 * n
def expansion(ks):
    cs = [k % n for k in ks]
    prs = [(i, j) for i, j in itertools.combinations(range(7), 2) if (cs[j] - cs[i]) % n == n // 2]
    (i1, j1), (i2, j2) = prs
    a, b = ks[i1], ks[i2]
    rest = [ks[t] for t in range(7) if t not in (i1, j1, i2, j2)]
    ua = (ks[j1] - a - n) % N2; ub = (ks[j2] - b - n) % N2       # partner = -x * zeta^ua
    step = N2 // 16
    vals = {}
    for p in range(16):
        for q in range(16):
            vals[(p, q)] = C.G([a, (a + n + p * step) % N2, b, (b + n + q * step) % N2] + rest)
    coef = {}
    for e in range(-4, 5):
        for f in range(-4, 5):
            s = [0] * n
            for (p, q), g in vals.items():
                s = C.add(s, C.mul(C.mono((-(e * p + f * q) * step) % N2), g))
            assert all(c % 256 == 0 for c in s)
            coef[(e, f)] = [c // 256 for c in s]
    U = C.sub(C.mono(ua), C.mono(0)); W = C.sub(C.mono(ub), C.mono(0))
    # Hasse expansion around u = w = 1 of u^4 w^4 F(u, w) (u^4 w^4 is ~1 at the seed: it multiplies by zeta^(4ua + 4ub), a unit)
    terms = {}
    for j in range(9):
        for k in range(9):
            h = [0] * n
            for (e, f), c in coef.items():
                m = comb(e + 4, j) * comb(f + 4, k)
                if m: h = C.add(h, C.scal(m, c))
            t = h
            for _ in range(j): t = C.mul(t, U)
            for _ in range(k): t = C.mul(t, W)
            terms[(j, k)] = C.val(t)
    G = C.G(ks)
    full = C.mul(C.mono((4 * ua + 4 * ub) % N2), G)
    return terms, C.val(G)
if __name__ == '__main__':
    R = [json.loads(l) for l in open('seeds_64_7.jsonl')]
    for r in R[:int(sys.argv[1])]:
        if r['pairs'] != 2: continue
        terms, vG = expansion(r['ks'])
        o = lambda d: min((v for (j, k), v in terms.items() if j + k == d and v is not None), default=None)
        firsts = [terms[(1, 0)], terms[(0, 1)]]
        print(r['split'], 'excT', r['excT'], 'vG', vG, 'order0', terms[(0, 0)], 'order1', firsts, 'order2', o(2), 'order3', o(3), flush=True)
