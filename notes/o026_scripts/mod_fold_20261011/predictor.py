import json, collections, sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kt_square_waves import W_tree
from o026lk_tree_adder import tree
from o026ln_accident_taxonomy import first_odd
from o026lo_digit_accident_bitmasks import predict as bitmask
n, M = 64, 6
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
def tiles(cs):
    occ = collections.defaultdict(list)
    for c in cs: occ[c % 32].append(c)
    return sorted(t for t, v in occ.items() if len(v) == 2), sorted(t for t, v in occ.items() if len(v) == 1)
def predict_all(cs):
    E, N = tree(cs, 2, M)
    if N[5] % 2: return 0, 'odd root'
    w = W_tree(cs, n)
    full, half = tiles(cs)
    if w == 40 and len(full) == 2 and v2(full[0] ^ full[1]) == 3:
        rel = sorted((v2(h ^ full[0]), v2(h ^ full[1])) for h in half)
        if rel in ([(2, 2)] * 3, [(2, 2), (3, 4), (4, 3)]):
            return bitmask(cs), 'cousin bitmask'
    if w == 48:
        c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
        octo = {(c0 + 16 * j) % n for j in range(4)}
        rest = [k for k in cs if k not in octo]
        shape = tuple(sorted(((k - c0) % n) % 16 for k in rest))
        if len(full) == 2:
            if shape in ((4, 4, 8), (8, 12, 12), (4, 8, 12)): return bitmask(cs), 'octagon bitmask'
            return 32, 'octagon skeleton 32'
        # three pairs
        prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
        tp = [p for p in prs if p[0] not in octo]
        free = [c for c in cs if all(c not in p for p in prs)]
        if tp and free and (free[0] - c0) % 16 == 8 and (tp[0][0] - c0) % 16 in (4, 12):
            rf, r3 = (free[0] - c0) % 32, (tp[0][0] - c0) % 16
            if rf == 8: return 48, 'orbit cascade step 1'
            if r3 == 12: return 56, 'orbit cascade step 2'
            return None, 'orbit cascade tail'
        return 32, 'octagon skeleton 32 (three pairs)'
    return first_odd(cs), 'tree accident'
if __name__ == '__main__':
    R = [json.loads(l) for l in open('acc64.jsonl')]
    tab = collections.Counter()
    for r in R:
        p, how = predict_all(r['cs'])
        tab[(how, 'ok' if p == r['fe'] else ('open' if p is None else 'WRONG'))] += 1
    for k in sorted(tab): print(k, tab[k])
