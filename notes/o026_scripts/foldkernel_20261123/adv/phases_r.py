"""In-fibre phase sums at the BLS12-381 scalar prime r, complete over the Planck scale.

S(x, c) = sum_{t in mu_M} chi(x - c t) for x, c in mu_N equals chi(x) T(u), u = c/x, with
T(u) = sum_{t in mu_M} chi(1 - u t),  u in mu_N / mu_M  (N/M distinct sums).
chi of order m | r - 1: chi(z) = z^{(r-1)/m} in mu_m, logged by Pohlig-Hellman (m = 2^k) or a table (small odd m), mapped to
exp(2 pi i j/m).  Reports, per character, max_u |T(u)|/sqrt(M), mean |T|^2/M, and the trivial coset u in mu_M separately.
Independent phases: mean |T|^2/M ~ 1, max over N/M sums ~ sqrt(2 ln(N/M)).
usage: python3 phases_r.py logN logM orders(comma; e.g. 2^16,2^32,3,11)
"""
import sys, cmath, math, time
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
g = 7
logN, logM = int(sys.argv[1]), int(sys.argv[2]); N, M = 1 << logN, 1 << logM
orders = []
for tok in sys.argv[3].split(','):
    orders.append(2 ** int(tok[2:]) if tok.startswith('2^') else int(tok))
assert all((r - 1) % m == 0 for m in orders), "order must divide r - 1"
wN = pow(g, (r - 1) // N, r); wM = pow(wN, N // M, r)
muM = [1] * M
for i in range(1, M):
    muM[i] = muM[i - 1] * wM % r


def make_log(m):
    gm = pow(g, (r - 1) // m, r)                       # generator of mu_m
    if m & (m - 1) == 0:                               # 2-power: Pohlig-Hellman
        k = m.bit_length() - 1
        ginv = pow(gm, r - 2, r)
        def lg(h):
            j = 0; cur = h
            for i in range(k):
                if pow(cur, 1 << (k - 1 - i), r) != 1:
                    j |= 1 << i
                    cur = cur * pow(ginv, 1 << i, r) % r
            return j
        return lg
    table = {}; x = 1
    for j in range(m):
        table[x] = j; x = x * gm % r
    return lambda h: table[h]


for m in orders:
    t0 = time.time()
    lg = make_log(m); ex = (r - 1) // m
    vals = []
    for cos in range(N // M):                          # u = wN^cos, coset representatives of mu_N / mu_M
        u = pow(wN, cos, r)
        T = 0j
        for t in muM:
            z = (1 - u * t) % r
            if z == 0:
                continue
            T += cmath.exp(2j * math.pi * lg(pow(z, ex, r)) / m)
        vals.append(abs(T) / math.sqrt(M))
    others = vals[1:]
    print(f"order {m}: trivial coset |T|/sqrt M = {vals[0]:.3f}; other {len(others)} cosets: max {max(others):.3f}, "
          f"mean |T|^2/M {sum(v * v for v in others) / len(others):.3f} (independent phases: max ~ "
          f"{math.sqrt(2 * math.log(len(others))):.2f}, mean 1)  [{time.time() - t0:.0f}s]", flush=True)
