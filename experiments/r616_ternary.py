# THE TERNARY COLLISION EQUATION: e3(S) = 0 mod 2  <=>  e1(3S) = e1(S)*(e2(S) + e1(2S))  in F2[Z/h].
# Verify equivalence; the mass sieve m = 1,2 (mod 4); orbit constancy of v(e1(3^i S)) on collisions.
from itertools import combinations
import random

def mul(a, b, h):
    out = [0]*h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: out[(i+j) % h] ^= 1
    return out

def e123(S, h):
    e1 = [0]*h; e2 = [0]*h; e3 = [0]*h
    for s in S: e1[s % h] ^= 1
    for a, b in combinations(S, 2): e2[(a+b) % h] ^= 1
    for T in combinations(S, 3): e3[sum(T) % h] ^= 1
    return e1, e2, e3

def eq_holds(S, h):
    e1, e2, e3 = e123(S, h)
    e1_3 = [0]*h
    for s in S: e1_3[(3*s) % h] ^= 1
    e1_2 = [0]*h
    for s in S: e1_2[(2*s) % h] ^= 1
    rhs = mul(e1, [x ^ y for x, y in zip(e2, e1_2)], h)
    return (e1_3 == rhs), (not any(e3))

# equivalence check
for h in (8, 16):
    mism = 0; masses = set()
    for m in range(3, h+1):
        for S in combinations(range(h), m):
            a, b = eq_holds(S, h)
            if a != b: mism += 1
            if b: masses.add(m % 4)
    print(f"h={h}: equation <=> collision mismatches: {mism}; collision masses mod 4: {sorted(masses)}")
random.seed(1); mism = 0; masses = set()
h = 32
for _ in range(200000):
    m = random.randint(3, h)
    S = random.sample(range(h), m)
    a, b = eq_holds(S, h)
    if a != b: mism += 1
    if b: masses.add(m % 4)
print(f"h=32 (200k random): mismatches: {mism}; collision masses mod 4 found: {sorted(masses)}")

# orbit constancy + unit cofactor on known collisions (family, complement, deep member)
def v_w(a, h):
    # w-adic valuation in F2[x]/(x^h-1) = F2[w]/(w^h): v = min over TieMin-style; use (x-1)-division count
    if not any(a): return None
    v = 0
    a = a[:]
    while True:
        # divide by (x+1) if possible: a divisible by (x+1) <=> sum of coeffs = 0
        if sum(a) % 2: return v
        # divide: b with (x+1)b = a: b_i = a_0+...+a_i partial (cyclic caution) -- use polynomial division by (x+1) after mapping to F2[x]/(x^h-1): since x^h-1=(x+1)^h, do w-division via cumulative sums
        b = [0]*h; acc = 0
        for i in range(h-1):
            acc ^= a[i]; b[i] = acc
        a = b; v += 1
        if v > h: return v

for h, S in ((16, [c for c in range(16) if c % 2 == 0] + [1, 9]),
             (16, [x for x in range(16) if x not in (0, 8)]),
             (32, [x for x in range(32) if x % 4] + [12, 20])):
    e1 = [0]*h
    for s in S: e1[s % h] ^= 1
    vs = []
    Si = S[:]
    for i in range(4):
        e = [0]*h
        for s in Si: e[s % h] ^= 1
        vs.append(v_w(e, h))
        Si = [(3*s) % h for s in Si]
    print(f"h={h} member mass {len(S)}: v(e1(3^i S)) i=0..3: {vs}")
