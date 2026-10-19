"""Refined random model at conductor 32: a configuration whose minor lies in the subfield K_j = Q(zeta_{2^{5-j}}) sees a prime p of
order f (mod 32) through the primes of K_j above p, of norm p^{f_j} with f_j = ord_p mod 2^{5-j}; predicted hit probability for
'p | N(D(T))' is (2^{4-j}/f_j) p^{-f_j}.  Compare seen vs naive (j = 0 for all) vs refined, in bands, per order f."""
import sys, math, random
sys.argv = [sys.argv[0]]
exec(open("notes/o026_scripts/fold_clock_20261018/ideal_mass_c32.py").read().split('if __name__ == "__main__":')[0])
rng = random.Random(5)
P = 200000
sieve = bytearray([1])*(P+1); sieve[0]=sieve[1]=0
for i in range(2, int(P**0.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [p for p in range(3, P+1) if sieve[p]]
primorial = 1
for p in primes: primorial *= p
def order_mod(p, m):
    f = 1
    while pow(p, f, m) != 1: f += 1
    return f
def depth(D):   # largest j with D in Z[zeta_{2^{5-j}}]: coordinates nonzero only at multiples of 2^j
    for j in range(4, -1, -1):
        if all(D[k] == 0 for k in range(PHI) if k % (1 << j)): return j
    return 0
h = 14; c = 17; A, B = 20 - c, 18 - c
samples = 20000
seen = {}; n = 0; depth_count = {}
jlist = []
while n < samples:
    T = sorted(rng.sample(range(N), h))
    E = esym(T); e = lambda k: E[k] if 0 <= k <= h else [0]*PHI
    m = sub(mul(e(A), e(B+1)), mul(e(A+1), e(B)))
    if not any(m): continue
    j = depth(m); depth_count[j] = depth_count.get(j, 0) + 1; jlist.append(j)
    nm = abs(norm(m)); n += 1
    odd = nm >> ((nm & -nm).bit_length()-1)
    g = math.gcd(odd, primorial)
    for p in primes:
        if g == 1: break
        if g % p == 0:
            seen[p] = seen.get(p, 0) + 1
            while g % p == 0: g //= p
print("subfield depth of the minor (j: D in Q(zeta_{2^{5-j}})):", dict(sorted(depth_count.items())))
bands = [(3, 100), (100, 1000), (1000, 10000), (10000, 100000), (100000, P+1)]
print(f"{'f':>3} {'band':>16} {'seen':>6} {'naive':>9} {'refined':>9} {'seen/refined':>12}")
for f in (1, 2, 4, 8, 16):
    for lo, hi in bands:
        ps = [p for p in primes if lo <= p < hi and order_mod(p, 32) == f]
        if not ps: continue
        s = sum(seen.get(p, 0) for p in ps)
        naive = sum((16//f) * n / p**f for p in ps)
        refined = 0.0
        for p in ps:
            for j, cnt in depth_count.items():
                fj = order_mod(p, 1 << (5 - j)) if (5 - j) >= 1 else 1
                refined += cnt * ((1 << (4 - j)) // fj) / p**fj
        if naive < 0.02 and s == 0: continue
        print(f"{f:>3} {f'[{lo},{hi})':>16} {s:>6} {naive:>9.2f} {refined:>9.2f} {s/refined if refined>0 else float('inf'):>12.2f}")
