import random, sys
from shadow import build, mod_1pi, horizon, ord_at_1
n = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3])
rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 0); labels = [1 + 4 * j for j in range(n // 4)]
for _ in range(S):
    ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    # reduce representatives to (-n, n] to keep degrees small (same values on every rung >= n)
    ks = [((k + n) % (2 * n)) - n for k in ks]
    Q1, Q2, G = build(ks)
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    w0, ms = horizon(G2)
    w1, ms1 = horizon(Q1)
    print(f"n0={n} ks={ks}: G/2: w0={w0} m*={ms:.0f} | Q1: w0={w1} m*={ms1:.0f} | v(Psi) at all rungs >= max(m*) = {w0 - 2*w1}")
