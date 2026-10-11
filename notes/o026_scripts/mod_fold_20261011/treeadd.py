import json, itertools, collections, sys
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kj_rotation_pencil import energy
n, M = 64, 6
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
INF = 10 ** 9
def tree(points, s, m_max=5):
    """bottom-up on the binary tree of classes mod n: returns (E[m], N[m], log) for committees of size m <= m_max in this subtree.
    children split by digit s; leaves at digit M (a single class)."""
    if len(points) <= 1 or s >= M:
        E = [0] + [0 if len(points) >= 1 else INF] + [INF] * (m_max - 1)
        Nn = [1] + [len(points)] + [0] * (m_max - 1)
        return E, Nn, []
    l = [p for p in points if not (p >> s) & 1]; r = [p for p in points if (p >> s) & 1]
    El, Nl, logl = tree(l, s + 1); Er, Nr, logr = tree(r, s + 1)
    E, Nn = [INF] * (m_max + 1), [0] * (m_max + 1)
    for m in range(m_max + 1):
        for j in range(m + 1):
            if El[j] >= INF or Er[m - j] >= INF: continue
            e = El[j] + Er[m - j] + (2 ** s) * j * (m - j)
            if e < E[m]: E[m], Nn[m] = e, Nl[j] * Nr[m - j]
            elif e == E[m]: Nn[m] += Nl[j] * Nr[m - j]
    log = logl + logr + [(s, len(l), len(r), Nn[5] if len(points) >= 5 else None)]
    return E, Nn, log
R = [json.loads(l) for l in open('census64.jsonl')]
ok = 0; tab = collections.Counter(); tab2 = collections.Counter()
for cs, p, o, off, excT in R:
    E, Nn, log = tree([c % n for c in cs], 2)
    Emin = min(energy(S, n) for S in itertools.combinations(cs, 5))
    cnt = sum(1 for S in itertools.combinations(cs, 5) if energy(S, n) == Emin)
    assert E[5] == Emin and Nn[5] == cnt, (cs, E[5], Emin, Nn[5], cnt)
    ok += 1
    fe = off + excT
    tab[(Nn[5] % 2, fe == 0)] += 1
    tab2[(p, v2(Nn[5]), fe)] += 1
print('recursion reproduces E_min and the number of cheapest committees on', ok, 'sets')
print('(N mod 2, floor excess == 0):', dict(tab))
print('(full tiles, v2(N), floor excess): count')
for k in sorted(tab2): print('  ', k, tab2[k])
