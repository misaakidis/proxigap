import sys, random, itertools, collections, time, json
sys.path.insert(0, '.')
from fp import foldplane, Cyc
from o026kj_rotation_pencil import energy

def fast_pencil(C, ks):
    """coefficients c_j of P with G(x t) = t^-2N P(t^4), via the DFT over s in mu_{n/2} (t = zeta^m, m < n/2)."""
    n, N = C.n, len(ks); M = n // 2
    vals = []
    for m in range(M):
        g = C.G([(k + m) % (2 * n) for k in ks])
        vals.append(C.mul(C.mono(2 * N * m), g))          # t^{2N} G(x t) = P(t^4)
    cs = []
    for j in range(N + 1):
        s = [0] * n
        for m in range(M):
            s = C.add(s, C.mul(C.mono(-4 * m * j), vals[m]))
        assert all(c % M == 0 for c in s)
        cs.append([c // M for c in s])
    return cs

def split2(C, ks):
    n, N = C.n, len(ks)
    cs = fast_pencil(C, ks)
    vs = [C.val(c) for c in cs]
    mu = min(v for v in vs if v is not None)
    resid = ''.join('1' if v == mu else '0' for v in vs)
    E = min(energy(S, n) for S in itertools.combinations(ks, 5))
    vG = C.val(C.G(ks))
    return vG - (4 * N + n + E), mu - n - E, vG - mu - 4 * N, resid

def qpairs(ks, n):
    cs = [k % n for k in ks]
    return sum(1 for a, b in itertools.combinations(cs, 2) if (a - b) % n == n // 2)

if __name__ == '__main__':
    n, M, seed, minp = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    C = Cyc(n); rng = random.Random(seed)
    classes = list(range(1, n, 4))
    out = open(f'seeds_{n}_{seed}.jsonl', 'w')
    done = 0
    while done < M:
        cs = rng.sample(classes, 7)
        if qpairs(cs, n) < minp: continue
        ks = [c + n * rng.randrange(2) for c in cs]
        t = time.time()
        f = foldplane(C, ks)
        ex, ka, rho, res = split2(C, ks)
        assert ex == f['pell_ex'] + f['excT']
        rec = dict(ks=ks, pairs=qpairs(ks, n), ex=ex, kappa=ka, rho=rho, res=res, pell=f['pell_ex'], excT=f['excT'], split=f['excT'] >= n - 4)
        out.write(json.dumps(rec) + '\n'); out.flush()
        done += 1
        print(done, rec, f'{time.time()-t:.1f}s', flush=True)
