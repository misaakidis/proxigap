"""Sampled accident spectrum at conductor 32 (line (x^20,x^18), a = 2, |T| = 14), primes p <= P grouped by order f mod 32 and by
dyadic band, seen vs random model (32/2 = 16 ideals above a split prime, 16/f ideals of norm p^f for order f)."""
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
def order32(p):
    f = 1
    while pow(p, f, 32) != 1: f += 1
    return f
ORD = {p: order32(p) for p in primes}
h = 14; c = 17; A, B = 20 - c, 18 - c
samples = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
seen = {}; n = 0; oddbits = 0.0
while n < samples:
    T = sorted(rng.sample(range(N), h))
    E = esym(T); e = lambda k: E[k] if 0 <= k <= h else [0]*PHI
    m = sub(mul(e(A), e(B+1)), mul(e(A+1), e(B)))
    if not any(m): continue
    nm = abs(norm(m)); n += 1
    odd = nm >> ((nm & -nm).bit_length()-1); oddbits += math.log2(odd) if odd > 1 else 0
    g = math.gcd(odd, primorial)
    for p in primes:
        if g == 1: break
        if g % p == 0:
            seen[p] = seen.get(p, 0) + 1
            while g % p == 0: g //= p
print(f"conductor 32, samples {n}, mean bits of odd part of N(D): {oddbits/n:.1f}")
bands = [(3, 100), (100, 1000), (1000, 10000), (10000, 100000), (100000, P+1)]
print(f"{'order f':>7} {'band':>16} {'#primes':>7} {'seen':>7} {'random':>9} {'ratio':>6}")
for f in (1, 2, 4, 8, 16):
    for lo, hi in bands:
        ps = [p for p in primes if lo <= p < hi and ORD[p] == f]
        if not ps: continue
        s = sum(seen.get(p, 0) for p in ps)
        exp = sum((16//f) * n / p**f for p in ps)
        if exp < 0.02 and s == 0: continue
        print(f"{f:>7} {f'[{lo},{hi})':>16} {len(ps):>7} {s:>7} {exp:>9.2f} {s/exp if exp>0 else float('inf'):>6.2f}")
# the most over-represented individual primes
print("individual primes with seen >= 5 and ratio >= 2:")
for p in primes:
    f = ORD[p]; exp = (16//f) * n / p**f; s = seen.get(p, 0)
    if s >= 5 and s/exp >= 2: print(f"   p={p} f={f} seen={s} random={exp:.1f} ratio={s/exp:.1f}")
