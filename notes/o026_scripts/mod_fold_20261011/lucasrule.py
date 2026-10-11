import json, itertools, collections, sys
n, N2 = 64, 128
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
def clmul(a, b, top):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> top: a &= (1 << top) - 1
    return r & ((1 << top) - 1)
POW = {}
def onepi(a, top):
    """(1 + pi)^a over F_2 = sum of pi^j over submasks j of a (Lucas), as a bitmask."""
    a %= N2
    key = (a, top)
    if key not in POW:
        r = 1
        for b in range(8):
            if (a >> b) & 1: r = clmul(r, 1 | (1 << (1 << b)), top)
        POW[key] = r
    return POW[key]
def skeleton_lucas(cs, window=64):
    terms, floors = [], []
    for S in itertools.combinations(cs, 5):
        E = sum(2 ** v2((b - a) % N2) for a, b in itertools.combinations(S, 2))
        floors.append(E)
    Emin = min(floors); top = window + 1
    total = 0
    for S, E in zip(itertools.combinations(cs, 5), floors):
        if E - Emin >= window: continue
        u = 1
        for a, b in itertools.combinations(S, 2):
            d, s = (a - b) % N2, (-a - b) % N2
            dif = (onepi(d, 200) ^ 1) >> (2 ** v2(d))          # unit of x^d - 1  (divisibility)
            sm = (onepi(s, 200) ^ 1) >> (2 ** v2(s))           # unit of x^-(a+b) - 1  (angle)
            u = clmul(u, clmul(clmul(onepi(b, top), dif, top), sm, top), top)
        total ^= (u << (E - Emin)) & ((1 << top) - 1)
    return (total & -total).bit_length() - 1 if total else None
if __name__ == '__main__':
    R = [json.loads(l) for l in open('acc64.jsonl')]
    c = collections.Counter()
    for i, r in enumerate(R):
        s = skeleton_lucas(r['cs'])
        c[(s == r['sk'])] += 1
        if s != r['sk'] and c[False] <= 5: print('mismatch', r['cs'], 'lucas', s, 'actual', r['sk'])
    print(dict(c))
