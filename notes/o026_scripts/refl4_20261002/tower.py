import sys, random, collections
from psi import ring, analyse
n = int(sys.argv[1]); n1 = int(sys.argv[2]); samples = int(sys.argv[3])
R = ring(n); mul, add, mono, scal, tau, val = R
rng = random.Random(3); labels = [1 + 4 * j for j in range(n // 4)]
groups = collections.defaultdict(list)
for _ in range(samples):
    ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    r = analyse(n, ks)
    lam = []
    for j in range(5):
        S = [0]*n; iS = [0]*n
        for k in ks: S = add(S, mono(k << j)); iS = add(iS, mono(-(k << j)))
        L = add(mul(S, iS), [1]+[0]*(n-1), -1); lam.append(val(L))
    key = (str(r['tree']), abs(r['d']), r['vLy'], tuple(lam))
    groups[key].append(r['vPsi'])
bad = {k: collections.Counter(v) for k, v in groups.items() if len(set(v)) > 1}
print(f"n={n} n1={n1}: {len(groups)} keys (tree,|d|,vLy, v(Lambda_{{s^j}}) j<5); non-constant v(Psi): {len(bad)}")
for k, c in list(bad.items())[:8]: print("  |d|=%d vLy=%s lam=%s  vPsi:%s" % (k[1], k[2], k[3], dict(c)))
