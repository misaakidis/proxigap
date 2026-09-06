"""O026 §112 — the integral/modular dichotomy of lines, and the retraction of §110(b).

At (n,k,a) = (16,8,3): the six census-5 lines found at p = 97 (§110(b)) are MODULAR accidents: over C they pierce no
configuration, and at other primes p = 1 (mod 16) their census is 0..3 like random lines (0 at p = 65537).  The monomial
line's census 4 is INTEGRAL: the same value at every prime (its pierced T are coset unions, records vanishing in Z[zeta]).
So: the census of a line = (integral census, prime-free, structured T) + (modular residue, ~ C(n,t)/p^{a-1} per line).
Asserted: (a) the six lines: 0 pierced T over C; census 0 at p = 65537; (b) the monomial line x^{k+m} vs x^k: census 4 at
every prime tested and over C; (c) random lines: census <= 1 at p >= 1000 (the generic expectation C(n,t)/p^{a-1} < 0.01).
"""
import itertools, random
import numpy as np
random.seed(2)
n = 16; k = 8; a = 3; t = n-k-a; hi = n-k
reps = [((1, 1), (2, 3)), ((1, 1), (-3, 2)), ((-1, 4), (1, 4)), ((-1, 2), (-1, 2)), ((-5, 4), (1, 5)), ((-5, 4), (5, 6))]
isprime = lambda q: q > 1 and all(q % d for d in range(2, int(q**0.5)+1))
def records_mod(T, p):
    E = [1] + [0]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = (E[i] + E[i-1]*x) % p
    return E
def syn(c, E, p):
    tt = len(E)-1
    return [sum(((-1)**i)*E[i]*c[a-1-j+i] for i in range(tt+1) if 0 <= a-1-j+i < len(c)) % p for j in range(a)]
def census_mod(c, p, Es):
    vals = set()
    for T, E in Es:
        s = syn(c, E, p)
        if all(x == 0 for x in s[:a-1]):
            if s[a-1] == 0: return None
            vals.add((-s[a-1]) % p)
    return len(vals)
def census_C(c, Ec):
    vals = []
    for T, E in Ec:
        s = [sum(((-1)**i)*E[i]*c[a-1-j+i] for i in range(t+1) if 0 <= a-1-j+i < hi) for j in range(a)]
        if all(abs(x) < 1e-9 for x in s[:a-1]) and abs(s[a-1]) > 1e-9: vals.append(-s[a-1])
    distinct = []
    for v in vals:
        if all(abs(v-u) > 1e-7 for u in distinct): distinct.append(v)
    return len(vals), len(distinct)
w = np.exp(2j*np.pi/n)
def records_c(T):
    E = [1+0j] + [0j]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = E[i] + E[i-1]*x
    return E
Ec = [(T, records_c([w**i for i in T])) for T in itertools.combinations(range(n), t)]
mono = [0]*hi; mono[4] = 1.0
assert census_C(mono, Ec)[1] == 4
for (r2, s2), (r3, s3) in reps:
    c = [0]*hi; c[1] = 1.0; c[2] = r2/s2; c[7] = r3/s3
    assert census_C(c, Ec) == (0, 0)
print("(a),(b) over C: the six census-5 lines of p = 97 pierce nothing; the monomial line x^{k+4} vs x^k has integral census 4 [checked]")
for p in [q for q in range(1000, 1400) if isprime(q) and q % 16 == 1][:3] + [65537]:
    g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n//2, p) != 1); L = [pow(g, i, p) for i in range(n)]
    Es = [(T, records_mod(list(T), p)) for T in itertools.combinations(L, t)]
    m = [0]*hi; m[4] = 1; assert census_mod(m, p, Es) == 4
    six = []
    for (r2, s2), (r3, s3) in reps:
        c = [0]*hi; c[1] = 1; c[2] = (r2*pow(s2, -1, p)) % p; c[7] = (r3*pow(s3, -1, p)) % p; six.append(census_mod(c, p, Es))
    rnd = max((census_mod([0, 1, random.randrange(1, p), 0, 0, 0, 0, random.randrange(1, p)], p, Es) or 0) for _ in range(40))
    assert max(six) <= 1 and rnd <= 1
    print(f"    p={p}: monomial line 4 (integral); the six lines {six}; random lines max {rnd}; generic expectation {4368/p**2:.4f}")
print("(c) at p >= 1000 the modular residue is <= 1 per line: §110(b)'s census 5 was a p = 97 accident [T]")
print("OK")
