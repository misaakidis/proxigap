import sys, itertools, time
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import split, energy, lifted

def tau(C, a):
    n = C.n; r = [0]*n
    for e, c in enumerate(a):
        if c:
            f = (e*(1+n//2)) % (2*n)
            if f < n: r[f] += c
            else: r[f-n] -= c
    return r

def pell(C, ks):
    X = [C.mono(k) for k in ks]; Xi = [C.mono(-k) for k in ks]
    def esym(vs, m):
        e = [C.mono(0)] + [[0]*C.n for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = C.add(e[r], C.mul(v, e[r-1]))
        return e
    vs = [C.add(p, q) for p, q in zip(X, Xi)]
    a, b = [0]*C.n, C.mono(0)
    for eta in vs:
        a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
    e = esym(vs, 3)
    q1 = C.add(C.mul(e[1], a), b); q2 = C.add(C.mul(e[3], a), C.mul(e[2], b))
    return q1, q2

def foldplane(C, ks):
    n, N = C.n, len(ks)
    q1, q2 = pell(C, ks)
    qt2 = C.add(q2, C.scal(N-1, q1))
    A = C.mul(qt2, tau(C, q1))
    G = C.sub(A, tau(C, A))
    assert G == C.G(ks)
    vT = C.val(G) - n
    vD = C.val(C.add(A, tau(C, A))) - n
    w = C.val(q1) + C.val(qt2)
    assert w == min(vT, vD), (w, vT, vD)
    E = min(energy(S, n) for S in itertools.combinations(ks, 5))
    return dict(w=w, excT=vT-w, excD=vD-w, pell_ex=w-4*N-E, vq1=C.val(q1), vqt2=C.val(qt2), E=E)

if __name__ == '__main__':
    C = Cyc(64)
    rows = (([1, 5, 9, 25, 49, 53, 61], 0), ([1, 5, 17, 25, 33, 49, 61], 0), ([1, 5, 9, 17, 33, 37, 49], 98),
            ([1, 5, 9, 25, 33, 49, 57], 0), ([1, 5, 21, 25, 37, 53, 61], 69), ([1, 13, 41, 57, 85, 101, 117], 0))
    for cs, L in rows:
        ks = lifted(cs, L, 64) if L else cs
        t = time.time()
        fp = foldplane(C, ks)
        ex, ka, rho, res = split(C, ks)
        print(cs, L, 'excess', ex, 'kappa', ka, 'rho', rho, res, '| pell_ex', fp['pell_ex'], 'excT', fp['excT'], 'excD', fp['excD'], 'vq1', fp['vq1'], 'vqt2', fp['vqt2'], f'{time.time()-t:.1f}s')
