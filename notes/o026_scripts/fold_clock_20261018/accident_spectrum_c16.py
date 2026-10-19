"""Accident spectrum of the one-class horizon minor at conductor 16, exactly.

N = 16, k = 8, rung a = 2, holes T with |T| = 6 (all C(16,6) = 8008 sets), line (x^12, x^10), minor D = e_3 e_2 - e_4 e_1 in Z[zeta_16].
For every rational prime p <= P we count #{T : p | N(D(T))} over the non-exact T, and compare with the random model for the
accident series: a prime of order f modulo 16 has 8/f prime ideals of norm p^f above it, each dividing D(T) with probability p^{-f},
so the expected count is (8/f) * |X'| / p^f.  The exact zeros (T = -T, 56 of them) are excluded.  Also the mass identity.
"""
import itertools, math, sys
sys.argv = [sys.argv[0]]
N = 16; PHI = 8
def mul(p, q):
    r = [0]*PHI
    for i, a in enumerate(p):
        if a == 0: continue
        for j, b in enumerate(q):
            if b == 0: continue
            k = i + j
            if k >= PHI: r[k-PHI] -= a*b
            else: r[k] += a*b
    return r
def add(p, q): return [a+b for a, b in zip(p, q)]
def sub(p, q): return [a-b for a, b in zip(p, q)]
def zeta_pow(k):
    k %= N; r = [0]*PHI
    if k < PHI: r[k] = 1
    else: r[k-PHI] = -1
    return r
def esym(T):
    E = [[0]*PHI for _ in range(len(T)+1)]; E[0][0] = 1
    for t in T:
        z = zeta_pow(t)
        for k in range(len(T), 0, -1):
            E[k] = add(E[k], mul(E[k-1], z))
    return E
def bareiss(M):
    n = len(M); M = [row[:] for row in M]; sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            sw = next((i for i in range(k+1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j] = (M[i][j]*M[k][k] - M[i][k]*M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n-1][n-1]
def norm(p):
    cols = []; cur = p[:]
    for i in range(PHI):
        cols.append(cur); cur = mul(cur, zeta_pow(1))
    return bareiss([[cols[j][i] for j in range(PHI)] for i in range(PHI)])
h = 6; a = 2; alpha, beta = 12, 10
A = alpha + 1 - N//2 - a; B = beta + 1 - N//2 - a   # 3, 1
P = 200000
sieve = bytearray([1])*(P+1); sieve[0]=sieve[1]=0
for i in range(2, int(P**0.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [p for p in range(2, P+1) if sieve[p]]
primorial = 1
for p in primes: primorial *= p
norms = []; exact = 0; total_logmass = 0.0
for T in itertools.combinations(range(N), h):
    E = esym(T); e = lambda k: E[k] if 0 <= k <= h else [0]*PHI
    D = sub(mul(e(A), e(B+1)), mul(e(A+1), e(B)))
    if not any(D): exact += 1; continue
    n = abs(norm(D)); norms.append(n); total_logmass += math.log2(n)
X1 = len(norms)
print(f"conductor 16, |T|=6: configurations {exact+X1}, exact zeros {exact}, non-exact {X1}")
print(f"mean log2 N(D) over non-exact: {total_logmass/X1:.2f} bits")
counts = {}; vmass = {}
for n in norms:
    g = math.gcd(n, primorial)
    for p in primes:
        if g % p == 0:
            counts[p] = counts.get(p, 0) + 1
            v = 0; m = n
            while m % p == 0: m //= p; v += 1
            vmass[p] = vmass.get(p, 0) + v
explained = sum(v*math.log2(p) for p, v in vmass.items())
print(f"mass identity: sum_T log2 N = {total_logmass:.1f}; explained by primes <= {P}: {explained:.1f} ({100*explained/total_logmass:.1f}%)")
def order16(p):
    f = 1
    while pow(p, f, 16) != 1: f += 1
    return f
print(f"{'p':>7} {'p mod 16':>8} {'f':>2} {'ideals':>6} | {'seen':>5} {'random':>8} {'ratio':>6} | {'v-mass':>6}")
for p in primes:
    if p == 2:
        print(f"{p:>7} {'ram':>8} {'-':>2} {'1':>6} | {counts.get(p,0):>5} {'-':>8} {'-':>6} | {vmass.get(p,0):>6}  (ramified: total 2-adic valuation)")
        continue
    f = order16(p); ideals = 8//f
    exp = ideals * X1 / p**f
    seen = counts.get(p, 0)
    if seen == 0 and exp < 0.05: continue
    ratio = seen/exp if exp > 0 else float('inf')
    print(f"{p:>7} {p%16:>8} {f:>2} {ideals:>6} | {seen:>5} {exp:>8.2f} {ratio:>6.2f} | {vmass.get(p,0):>6}")
