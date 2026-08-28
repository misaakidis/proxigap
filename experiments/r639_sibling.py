# R639 -- THE ONE SIBLING SYSTEM: the node-injective ladder and its four faces.
#
#  (1) [P, verified 200/200 signed configs] The commitment split (B183.i) at rung 3, exactly:
#      with U <= mu_n pair-free, children A (even indices) and B (odd, twisted by zeta),
#      zeta' = zeta^2, over the basis {1, zeta}:
#         e3(U) = [e3(A) + zeta' e1(A)e2(B)]  +  zeta [e2(A)e1(B) + zeta' e3(B)].
#      So e3(U) = 0 <=> (E0): e3(A) = -zeta' e1(A)e2(B)  and  (O0): zeta' e3(B) = -e2(A)e1(B)
#      -- EXACTLY B170/B172's terminal system (third derivation; cf. B183.iii, B180.ii).
#      Mod 2 this is R638's cross-carry system: the complete h<=32 census is the terminal
#      system's Boolean face.  Mod 4's second digit is the kill.  Mod 3 is B172's law.
#  (2) [P] Balance laws: multiplying (E0),(O0): e3(A)e3(B) = e1(A)e2(A)e1(B)e2(B);
#      ratios rho(X) = e3/(e1 e2) satisfy rho(A) rho(B) = 1; valuations cross:
#      v(e3(A)) - v(e1(A)) = v(e2(B)) and v(e3(B)) - v(e1(B)) = v(e2(A)).
#  (3) [P, verified] e2 of a subcube x^rho w^k (the monomial-indicator sets) in F2[x]/(x^m+1):
#         e2 = sum_{e in bits(k)} x^{2^e + 2 rho} w^{2(k - 2^e)},
#      and on stratum I of the R638 census (alpha = cube w^13, m = 16) equation (E) pins the
#      SIBLING's pair-digest to a unit:  e2(B) = x^{2 rho - 1} tau^13 (mod w^3), tau = 1+x+x^2,
#      forcing |B| = 2 mod 4.  Verified 64/64.
#
#  Run: python3 r639_sibling.py [census_hits.txt]   (census file optional; from r638_census32)
from itertools import combinations
import random, sys, os

# ---------- char-0 exact ring Z[z]/(z^h+1) ----------
def pmul(a, b, m):
    o = [0]*m
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                if v:
                    k = i + j
                    if k < m: o[k] += u*v
                    else: o[k-m] -= u*v
    return o
def padd(*xs):
    m = len(xs[0]); o = [0]*m
    for x in xs:
        for i in range(m): o[i] += x[i]
    return o
def mono(k, s, m):
    o = [0]*m; k %= 2*m
    if k < m: o[k] += s
    else: o[k-m] -= s
    return o
def ej(points, j, m):
    o = [0]*m
    for T in combinations(range(len(points)), j):
        k = sum(points[t][0] for t in T); s = 1
        for t in T: s *= points[t][1]
        o = padd(o, mono(k, s, m))
    return o

random.seed(7)
h = 16
for trial in range(200):
    S = random.sample(range(h), random.randint(3, 10))
    U = [(s, random.choice([1, -1])) for s in S]
    m2 = h // 2
    A = [(s//2, e) for s, e in U if s % 2 == 0]
    B = [((s-1)//2, e) for s, e in U if s % 2 == 1]
    e3U = ej(U, 3, h)
    C0b, C1b = [e3U[2*i] for i in range(m2)], [e3U[2*i+1] for i in range(m2)]
    zp = mono(1, 1, m2)
    C0 = padd(ej(A,3,m2), pmul(zp, pmul(ej(A,1,m2), ej(B,2,m2), m2), m2))
    C1 = padd(pmul(ej(A,2,m2), ej(B,1,m2), m2), pmul(zp, ej(B,3,m2), m2))
    assert C0 == C0b and C1 == C1b, (U,)
print("(1) rung-3 commitment split exact: 200/200 signed configurations")

# ---------- mod-2 side: F2[x]/(x^m+1) as bitmasks ----------
def rot(a, k, hh):
    k %= hh
    return ((a << k) | (a >> (hh - k))) & ((1 << hh) - 1) if k else a
def mul2(a, b, hh):
    o = 0
    for i in range(hh):
        if (a >> i) & 1: o ^= rot(b, i, hh)
    return o
def e2m(S, hh):
    e = 0
    for a, b in combinations(S, 2): e ^= 1 << ((a + b) % hh)
    return e
def wpow(k, hh):
    o = 1
    for _ in range(k): o = mul2(o, 0b11, hh)
    return o
def digs(g, upto, hh):
    return [sum(1 for s in range(hh) if (g >> s) & 1 and (s & kk) == kk) % 2 for kk in range(upto)]

m = 16
for k in (13, 11, 7, 5, 3):
    for rho in (0, 3):
        cube = sorted(set((rho + s) % m for s in range(m) if (s | k) == k))
        rhs, e_, kk = 0, 0, k
        while kk:
            if kk & 1: rhs ^= rot(wpow(2*(k - (1 << e_)), m), ((1 << e_) + 2*rho) % m, m)
            kk >>= 1; e_ += 1
        assert e2m(cube, m) == rhs, (k, rho)
print("(3a) e2(subcube) closed form: OK")

path = sys.argv[1] if len(sys.argv) > 1 else 'census_hits.txt'
if not os.path.exists(path):
    print(f"[skip stratum-I pin: no census file {path}]"); sys.exit(0)
hits = []
for line in open(path):
    hh, f, e = line.split()
    if int(hh) == 32 and int(e, 16) == 0 and bin(int(f, 16)).count('1') >= 3:
        hits.append(int(f, 16))
tau13 = 1
for _ in range(13): tau13 = mul2(tau13, 0b111, m)
def is_cube(mask):
    n = bin(mask).count('1')
    if n & (n - 1): return None
    for rho in range(m):
        for k in range(m):
            if (1 << bin(k).count('1')) != n: continue
            sup = 0
            for s in range(m):
                if (s | k) == k: sup ^= 1 << ((rho + s) % m)
            if sup == mask: return rho, k
    return None
cnt = okp = 0
for fm in hits:
    am = bm = 0
    for s in range(32):
        if (fm >> s) & 1:
            if s % 2 == 0: am |= 1 << (s // 2)
            else: bm |= 1 << ((s - 1) // 2)
    full = (1 << m) - 1
    if am in (0, full) or bm in (0, full): continue
    mono_ = is_cube(am)
    if mono_ and mono_[1] == 13:
        rho, _ = mono_; cnt += 1
        B = [s for s in range(m) if (bm >> s) & 1]
        pred = rot(tau13, (2*rho - 1) % m, m)
        if digs(e2m(B, m), 3, m) == digs(pred, 3, m) and len(B) % 4 == 2: okp += 1
print(f"(3b) stratum-I sibling pin e2(B) = x^(2rho-1) tau^13 mod w^3, |B| = 2 mod 4: {okp}/{cnt}")
