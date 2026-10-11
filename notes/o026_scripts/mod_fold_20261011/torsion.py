import sys, json, collections
sys.path.insert(0, '.')
from fp import pell, Cyc
def halves(C, Q):
    a1 = [c if e % 4 == 1 else 0 for e, c in enumerate(Q)]
    a3 = [c if e % 4 == 3 else 0 for e, c in enumerate(Q)]
    return a1, a3
def best_root(C, a1, a3):
    """max over b = 2 mod 4 of v(a3 - zeta^b a1) - v(a1), and the argmax b."""
    v1 = C.val(a1); best = (-1, None)
    for b in range(2, 2 * C.n, 4):
        d = C.val(C.sub(a3, C.mul(C.mono(b), a1)))
        d = 10**9 if d is None else d - v1
        if d > best[0]: best = (d, b)
    return best
def analyse(C, ks):
    n, N = C.n, len(ks)
    q1, q2 = pell(C, ks); qt2 = C.add(q2, C.scal(N - 1, q1))
    A1, A3 = halves(C, q1); B1, B3 = halves(C, qt2)
    eps = C.val(C.sub(C.mul(A1, B1), C.mul(A3, B3))) - C.val(C.mul(A1, B1))
    d1, b1 = best_root(C, A1, A3); d2, b2 = best_root(C, B1, B3)
    return eps - 4, d1, b1, d2, b2, (b1 + b2) % (2 * n)
if __name__ == '__main__':
    n = int(sys.argv[1]); C = Cyc(n)
    for f in sys.argv[2:]:
        R = [json.loads(l) for l in open(f)]
        tab = collections.Counter()
        for r in R[:int(1e9)]:
            excT, d1, b1, d2, b2, bs = analyse(C, r['ks'])
            assert excT == r['excT'] or r['excT'] == 0, (r, excT)
            tab[(r['square'], min(d1, d2) >= n - 4, (bs - (2*n - n//4)) % (2*n) == 0)] += 1
            if r['square']: print(f, r['ks'], 'excT', r['excT'], 'delta', d1, d2, 'b', b1, b2, 'sum', bs)
        print(f, dict(tab))
