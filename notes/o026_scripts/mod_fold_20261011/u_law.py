import json, sys, itertools, random
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kt_square_waves import W_tree
from o026kj_rotation_pencil import energy
n = 64; N2 = 128; M = 6; bit = lambda x, j: (x >> j) & 1
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
def u_pred(cs, ks):
    """cs: classes (lift 0), ks: lifted exponents in the same order."""
    full = sorted(t for t in set(k % 32 for k in cs) if sum(1 for k in cs if k % 32 == t) == 2)
    if (full[1] - full[0]) % 16 == 8:                                   # cousins
        c = full[0] if (full[1] - full[0]) % 32 == 8 else full[1]
        P3 = 0
        for k in cs: P3 ^= bit((k - c) % n, 3)
        return 12 - 8 * P3
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    octo = {(c0 + 16 * j) % n for j in range(4)}
    d = sorted((k - c0) % n for k in cs if k not in octo)
    shape = tuple(sorted(x % 16 for x in d)); by = {x % 16: x for x in d}
    P4 = sum(bit(x, 4) for x in d) % 2
    if shape == (8, 12, 12): b, hs = 1, 1 - P4
    elif shape == (4, 4, 8): b, hs = 2, 1 - P4
    else: b, hs = 2 + (bit(by[8], 4) ^ bit(by[12], 4) ^ bit(c0, 2)), 1 - bit(by[8], 4)
    lk = dict(zip(cs, ks))
    prs = [(a, b2) for a, b2 in itertools.combinations(cs, 2) if (b2 - a) % n == n // 2]
    h = orient(lk[prs[0][0]], lk[prs[0][1]]) ^ orient(lk[prs[1][0]], lk[prs[1][1]])
    return 4 + 8 * b * (h == hs)
if __name__ == '__main__':
    C = Cyc(n); rng = random.Random(77)
    R = [json.loads(l) for l in open('acc64.jsonl')]
    pool = [r for r in R if (W_tree(r['cs'], n) == 40 and r['sk'] == 36) or (W_tree(r['cs'], n) == 48 and r['p'] == 2 and r['sk'] == 44)]
    ok = bad = 0
    for _ in range(400):
        r = rng.choice(pool); cs = r['cs']
        ks = [c + n * rng.randrange(2) for c in cs]
        E = min(energy(S, n) for S in itertools.combinations(cs, 5))
        u = C.val(C.G(ks)) - (28 + n + E) - r['sk']
        if u_pred(cs, ks) == u: ok += 1
        else: bad += 1; print('bad', cs, ks, u, u_pred(cs, ks))
    print('random class sets and lifts: ok', ok, 'bad', bad)
