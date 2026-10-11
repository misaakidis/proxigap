import sys, json, itertools, collections
sys.path.insert(0, '.')
from fp import pell, Cyc, tau
from o026kj_rotation_pencil import energy
def hole_data(C, ks):
    n = C.n; N = len(ks)
    r2 = C.add(C.mono(n // 4), C.mono(-n // 4))
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    e = [C.mono(0), [0]*n, [0]*n, [0]*n]
    for v in eta:
        for r in range(3, 0, -1): e[r] = C.add(e[r], C.mul(v, e[r-1]))
    Wp, Wm = C.mono(0), C.mono(0)
    for v in eta:
        Wp = C.mul(Wp, C.sub(r2, v)); Wm = C.mul(Wm, C.sub(C.scal(-1, r2), v))
    q1, q2 = pell(C, ks); qt2 = C.add(q2, C.scal(N-1, q1))
    b2 = C.add(e[2], C.scal(N-1, C.mono(0)))
    vlam = C.val(C.sub(Wm, Wp)) - C.val(Wp) - (3*n)//2   # v(lambda) = v(W- - W+) - v(W+) - v(2 sqrt2)
    vW = C.val(Wp)
    d1 = C.val(q1) - vW - vlam; d2 = C.val(qt2) - C.val(b2) - vW - vlam
    G = C.G(ks); E = min(energy(S, n) for S in itertools.combinations(ks, 5))
    return dict(vW=vW, vlam=vlam, vb2=C.val(b2), ve1=C.val(e[1]), d1=d1, d2=d2, vG=C.val(G), floor=4*N+n+E)
if __name__ == '__main__':
    C = Cyc(64)
    R = [json.loads(l) for l in open('seeds_64_7.jsonl')]
    cnt = collections.Counter()
    for r in R[:60]:
        h = hole_data(C, r['ks'])
        cnt[(h['vW'], h['vlam'], h['vb2'], h['ve1'])] += 1
        print(r['pairs'], r['split'], r['ex'], 'd1', h['d1'], 'd2', h['d2'], 'excT', r['excT'], 'pell', r['pell'])
    print(cnt)
