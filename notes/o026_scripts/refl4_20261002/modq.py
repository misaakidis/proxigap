# Validate the closed form on real zeros with five or more unpaired orbits: over F_193 the enumeration found non-even
# certificates on the 32-gon.  Compare { E : DD(E) = 0 mod 193 } with the hit sets of the exhaustive run (refl, k0 = 9).
import glob, itertools
from collections import Counter
q, g, n, k0 = 193, 185, 32, 9; N = n//2; q4 = n//4
hd = open("../refl/o32_193_9").read().split(); rep = list(map(int, hd[7:]))
hits = set()
for fn in glob.glob("../refl/o32_193_9.*"):
    for ln in open(fn):
        mask = int(ln.split()[0], 16)          # mask = agreement pairs; E = complement
        E = set()
        for i, a in enumerate(rep):
            if not mask >> i & 1: E |= {a, (k0 - a) % n}
        hits.add(frozenset(E))
th = next(v for v in range(2, q) if v*v % q == g)       # t of order 64 with t^2 = g
assert pow(th, n, q) == q-1
T = lambda k: pow(th, k % (2*n), q)
r2 = (T(q4) + T(-q4)) % q; assert r2*r2 % q == 2
pairs = []; seen = set()
for a in range(n):
    if a in seen: continue
    c = (k0-a) % n; seen |= {a, c}; pairs.append((a, c))
zero = set(); stat = Counter()
for S in itertools.combinations(range(N), N//2 - 1):
    E = [p for i in S for p in pairs[i]]; Es = set(E); full = []; half = []
    for a in E:
        m = 2*a - (1 + q4)
        (full if (a + N) % n in Es else half).append(m)
    halfp = sorted({min(m % (2*n), (-m) % (2*n)) for m in half}); n1 = len(halfp)
    fullo = sorted({min((2*m) % (2*n), (-2*m) % (2*n)) for m in full})
    CC = sum(T(k) + T(-k) for k in fullo) % q
    eta = [1]
    for m in halfp:
        y = (T(m) + T(-m)) % q; eta = [eta[0]] + [(eta[k] + eta[k-1]*y) % q for k in range(1, len(eta))] + [eta[-1]*y % q]
    eta += [0]*4
    Se = sum(eta[k]*pow(r2, n1-1-k, q) for k in range(0, n1, 2)) % q; So = sum(eta[k]*pow(r2, n1-k, q) for k in range(1, n1+1, 2)) % q
    DD = ((CC - (n1-1))*(eta[1]*Se - So) - (eta[3]*Se - eta[2]*So)) % q
    if DD == 0: zero.add(frozenset(E))
    stat[(n1, DD == 0, frozenset(E) in hits)] += 1
print("hit sets of the exhaustive run:", len(hits), "; zeros of the closed form:", len(zero), "; equal:", hits == zero)
for k, v in sorted(stat.items()): print("   n1 =", k[0], " closed form zero:", k[1], " certificate:", k[2], " count", v)
