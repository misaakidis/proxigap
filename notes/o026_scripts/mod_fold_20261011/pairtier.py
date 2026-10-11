import sys, json, random, itertools, collections
sys.path.insert(0, '.')
from fp import pell, Cyc
v2 = lambda x: (x & -x).bit_length() - 1
def p1_depth(C, ks):
    n, N = C.n, len(ks)
    r2 = C.add(C.mono(n // 4), C.mono(-n // 4))
    Wp = C.mono(0)
    for k in ks: Wp = C.mul(Wp, C.sub(r2, C.add(C.mono(k), C.mono(-k))))
    q1, _ = pell(C, ks)
    return C.val(q1) - C.val(Wp)
def tier_pred(ks, n):
    cnt = collections.Counter(v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2))
    odd = [v for v in sorted(cnt) if cnt[v] % 2]
    return (2 ** (odd[0] + 1) if odd else None), dict(sorted(cnt.items()))
n = int(sys.argv[1]); C = Cyc(n); rng = random.Random(3)
tab = collections.Counter()
for it in range(int(sys.argv[2])):
    ks = [c + n * rng.randrange(2) for c in rng.sample(range(1, n, 4), 7)]
    a = p1_depth(C, ks); pr, prof = tier_pred(ks, n)
    tab[(a == pr, a - (pr or 0))] += 1
    if a != pr and it < 400: print(ks, 'v(p1)', a, 'tier', pr, prof)
print(tab)
