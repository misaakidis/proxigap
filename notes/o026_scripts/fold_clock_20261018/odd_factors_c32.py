"""Which odd primes divide the minor ideal of pair-poor T at conductor 32, and at what rate?
Random model for k independent conditions: a prime ideal of norm q divides I_T with probability q^{-k};
split primes p = 1 mod 32 have 16 ideals of norm p, so the expected number of T (out of n) with p | N(I_T)
is about 16 n / p^k (k = number of independent minors = a - 1); non-split primes have norm p^f, f >= 2.
"""
import sys, math, random
sys.argv = [sys.argv[0]]
exec(open("notes/o026_scripts/fold_clock_20261018/ideal_mass_c32.py").read().split('if __name__ == "__main__":')[0])
rng = random.Random(7)
def factor_small(x, bound=1<<16):
    f = {}; p = 2
    while p*p <= x and p < bound:
        while x % p == 0: f[p] = f.get(p,0)+1; x //= p
        p += 1
    if x > 1 and x < bound: f[x] = f.get(x,0)+1; x = 1
    return f, x
def run2(a, alpha, beta, samples):
    h = 16 - a; c = 15 + a; A, B = alpha - c, beta - c
    hits = {}; n = 0; order = {}
    while n < samples:
        T = sorted(rng.sample(range(N), h))
        if sum(1 for t in T if (t+16) % N not in T) < a: continue
        E = esym(T)
        def e(k): return E[k] if 0 <= k <= h else [0]*PHI
        mins = [sub(mul(e(A+j), e(B+jp)), mul(e(A+jp), e(B+j))) for j in range(a) for jp in range(j+1, a)]
        if all(not any(m) for m in mins): continue
        g = 0
        for m in mins:
            if any(m): g = math.gcd(g, abs(norm(m)))
        n += 1
        f, rest = factor_small(g)
        for p, v in f.items():
            if p != 2: hits[p] = hits.get(p, 0) + 1
        if rest > 1: hits[("big", rest.bit_length())] = hits.get(("big", rest.bit_length()), 0) + 1
    return n, hits
for a, al, be in [(3, 20, 18), (3, 21, 17), (4, 20, 18)]:
    n, hits = run2(a, al, be, 600)
    k = a - 1
    rows = []
    for p, cnt in sorted(hits.items(), key=lambda kv: str(kv[0])):
        if isinstance(p, int):
            f = 1
            while pow(p, f, 32) != 1: f += 1
            exp_split = 16*n/p**k if f == 1 else (16//f)*n/p**(f*k)
            rows.append(f"p={p} (order {f} mod 32): seen {cnt}, random-model {exp_split:.2f}")
        else: rows.append(f"{p}: {cnt}")
    print(f"rung a={a} line (x^{al},x^{be}), {n} pair-poor samples, k={k} conditions:")
    for r in rows: print("   ", r)
