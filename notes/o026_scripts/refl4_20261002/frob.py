# Same integer data k, evaluated on the 2n-gon and on the n-gon (the fold): compare v(Psi) in each polygon's units (v(2) = polygon size)
import random, sys
from psi import analyse
rng = random.Random(2)
n = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3])
labels = [1 + 4 * j for j in range(n // 4)]
agree = 0; rows = []
for _ in range(S):
    ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    chain = []
    m = n
    while m >= 8:
        try:
            r = analyse(m, ks); chain.append(r['vPsi'])
        except Exception as e:
            chain.append('x')
        m //= 2
    d = sum(1 if k % 8 == 1 else -1 for k in ks)
    rows.append((chain, d))
    print(f"ks={ks} d={d:+d}  v(Psi) down the tower n={n},{n//2},...: {chain}")
