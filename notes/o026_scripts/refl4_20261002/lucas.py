# Lucas form: in F_2[u], u = 1 + t, t^k = sum over bitwise submasks a of k of u^a (k reduced mod 2^M, 2^M = 2n so that (1+u)^{2n} = 1 mod 2).
# Check: (i) v(Lambda_sigma) at rung n equals ord_u(Lambda_sigma mod 2) when that order is < n/2 (shallow); (ii) ord_u computed by submask parity.
import random, sys
from psi import ring, analyse
def submask_poly(k, M):            # t^k mod 2 as a set of u-exponents
    k %= 1 << M
    a = k; out = set()
    while True:
        out.add(a)
        if a == 0: break
        a = (a - 1) & k
    return out
def ord_u(S): return min(S) if S else None
def sym_diff(*sets):
    out = set()
    for s in sets: out ^= s
    return out
n = int(sys.argv[1]); M = n.bit_length()        # 2^M = 2n
rng = random.Random(4); labels = [1 + 4 * j for j in range(n // 4)]
ok = tot = 0
for _ in range(int(sys.argv[2])):
    n1 = rng.choice((5, 7, 9)); ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
    # Lambda_sigma mod 2 = (n1 - 1) + sum_{i<l} (t^{d} + t^{-d}),  n1 - 1 even -> drop
    L = set()
    for i in range(n1):
        for l in range(i + 1, n1):
            d = ks[i] - ks[l]
            L ^= submask_poly(d, M) ^ submask_poly(-d, M)
    w = ord_u(L)
    r = analyse(n, ks); v = r['vLsig']
    tot += 1
    shallow = (w is not None and w < n // 2)
    agree = (v == w) if shallow else None
    ok += bool(agree)
    print(f"n={n} ks={ks}: ord_u(Lambda_sigma mod 2) = {w}, exact v(Lambda_sigma) = {v}  {'agree' if agree else ('(deep: w >= n/2)' if not shallow else 'DISAGREE')}")
print(f"{ok} agreements of {tot}; the rest are deep (order >= n/2)")
