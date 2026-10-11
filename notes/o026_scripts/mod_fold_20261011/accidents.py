import json, sys, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026lk_tree_adder import birth
from o026kj_rotation_pencil import skeleton
from o026gi_coset_law import Cyc
n, M = 64, 6
C = Cyc(n)
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
def gen(points, s, m_max=5):
    """F[m] = {E: number of m-committees of this subtree with energy E} (the tree's q-generating function)."""
    if len(points) <= 1 or s >= M:
        F = [collections.Counter({0: 1})] + [collections.Counter({0: len(points)}) if points else collections.Counter()] + [collections.Counter() for _ in range(m_max - 1)]
        return F
    l = [p for p in points if not (p >> s) & 1]; r = [p for p in points if (p >> s) & 1]
    Fl, Fr = gen(l, s + 1), gen(r, s + 1)
    F = [collections.Counter() for _ in range(m_max + 1)]
    for m in range(m_max + 1):
        for j in range(m + 1):
            for el, nl in Fl[j].items():
                for er, nr in Fr[m - j].items():
                    F[m][el + er + (2 ** s) * j * (m - j)] += nl * nr
    return F
part, nparts = int(sys.argv[1]), int(sys.argv[2])
out = open(f'acc_{part}.jsonl', 'w')
for idx, l in enumerate(open('census64.jsonl')):
    if idx % nparts != part: continue
    cs, p, o, off, excT = json.loads(l)
    F = gen([c % n for c in cs], 2)[5]
    Emin = min(F)
    odd = [E for E in sorted(F) if F[E] % 2]
    first_odd = odd[0] - Emin if odd else None
    naive = min(E + n * v2(N) for E, N in F.items()) - Emin
    sk = skeleton(C, cs)
    out.write(json.dumps(dict(cs=cs, p=p, o=o, fe=off + excT, off=off, excT=excT, sk=sk, first_odd=first_odd, naive=naive,
                              birth=birth([c % n for c in cs], 2, 5, M), tiers=sorted(F.items())[:4])) + '\n')
out.close()
