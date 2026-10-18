"""scratch: collinear triples among E(T) = (e1, e2, e3)(T), T a 3-subset of mu_L in F_p, T's pairwise disjoint.
T1 runs over 3-sets containing index 0 (every rotation orbit of a configuration meets this), T2, T3 over all 3-sets disjoint
from T1 and each other. Two primes: configurations found at both are char-0 candidates."""
import sys, itertools, time
from sympy import isprime
def prime_1modL(L, bits, skip=0):
    q = (1 << bits) // L * L + 1; k = 0
    while True:
        if isprime(q):
            if k == skip: return q
            k += 1
        q += L
def run(L, p):
    g = 2
    while True:
        z = pow(g, (p - 1) // L, p)
        if pow(z, L // 2, p) != 1: break
        g += 1
    X = [pow(z, a, p) for a in range(L)]
    trip = list(itertools.combinations(range(L), 3))
    E = {}
    for T in trip:
        a, b, c = (X[i] for i in T)
        E[T] = ((a + b + c) % p, (a * b + a * c + b * c) % p, a * b * c % p)
    found = set()
    for T1 in trip:
        if T1[0] != 0: continue
        e = E[T1]; s1 = set(T1)
        buckets = {}
        for T2 in trip:
            if s1 & set(T2): continue
            f = E[T2]
            d = [(f[i] - e[i]) % p for i in range(3)]
            k = next(i for i in range(3) if d[i])
            inv = pow(d[k], -1, p)
            key = (k,) + tuple(x * inv % p for x in d)
            buckets.setdefault(key, []).append(T2)
        for key, Ts in buckets.items():
            if len(Ts) < 2: continue
            for T2, T3 in itertools.combinations(Ts, 2):
                if set(T2) & set(T3): continue
                found.add(tuple(sorted((T1, T2, T3))))
    return found
if __name__ == "__main__":
    L = int(sys.argv[1])
    t0 = time.time()
    res = []
    for skip in (0, 1):
        p = prime_1modL(L, 61, skip)
        f = run(L, p)
        res.append(f)
        print(f"L = {L}, p = {p}: {len(f)} collinear disjoint triples (T1 containing 0), {time.time()-t0:.0f} s", flush=True)
    common = res[0] & res[1]
    print(f"common to both primes: {len(common)}; prime-specific: {len(res[0]-common)}, {len(res[1]-common)}")
    for c in sorted(common)[:40]:
        print("  ", c)
