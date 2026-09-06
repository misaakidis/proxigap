"""O026 §110 — why the chain proves (S) only on coordinate lines: the fold maps a line to a conic, and the gap survives the
fold only for monomials.  Plus a wider scan of structured lines.

(a) THE FOLD ON A LINE [P]: with G_gamma = F_1 + gamma F_2 and the fold N(P)(Y) := P(X)P(-X)|_{X^2=Y},
      N(V_T G_gamma) = (-1)^t V_{T^2}(Y) * (G_e(Y)^2 - Y G_o(Y)^2)|_{gamma},   G = G_e(X^2) + X G_o(X^2),
    so the folded line is the CONIC gamma -> G_e^2 - Y G_o^2 (quadratic in gamma), not a line; the descent of THE_PROOF §§5-7
    (which needs a line at every level) applies verbatim iff G(X)G(-X) is a monomial in Y, iff G is a monomial: the coordinate
    lines are exactly the fold-stable lines.  Checked symbolically on random G.
(b) GAP LOSS [P]: if V_T G has an a-gap at [t, t+a-1] then N(V_T G) has an a'-gap only in special cases; for G = X^m the gap
    descends (records of T^2); for two-term G = X^m + lam X^{m'} with m' - m odd, G(X)G(-X) = X^{2m} + (-1)^{m'} lam^2 X^{2m'}
    (two-term again, same spread); with m' - m even a third term appears.  Checked.
(c) SCAN [finite]: at (16,8,3),(16,8,4) over F_97, one-sided lines c2 = x^k with c1 of three terms x^{k+m1}+l2 x^{k+m2}+l3 x^{k+m3}
    (all supports, l2,l3 in a 12-element sample): max census vs the monomial maximum 4.  FINDING: at (16,8,3) a three-term line
    reaches census 5 > 4 — the coordinate line is not extremal at rho = 1/2, n = 16, a = 3 (R527 had counterexamples only at
    other rates); at (16,8,4) the maximum stays 4.
"""
import itertools, random, math
random.seed(9)
p = 97; n = 16; g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n//2, p) != 1); L = [pow(g, i, p) for i in range(n)]
def pmul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] = (c[i+j] + x*y) % p
    return c
def refl(a): return [(x if i % 2 == 0 else (-x) % p) for i, x in enumerate(a)]
def fold_norm(P):        # P(X)P(-X) as a polynomial in Y = X^2
    q = pmul(P, refl(P)); assert all(q[i] == 0 for i in range(1, len(q), 2)); return q[::2]
def evenodd(G): return G[::2], G[1::2]
def V(T):
    c = [1]
    for t in T: c = pmul(c, [(-t) % p, 1])
    return c
# (a)
for _ in range(200):
    d = random.randrange(2, 9); G = [random.randrange(p) for _ in range(d+1)]; T = random.sample(L, random.randrange(1, 6))
    Ge, Go = evenodd(G); lhs = fold_norm(pmul(V(T), G))
    T2 = [(t*t) % p for t in T]; conic = [(x - y) % p for x, y in zip(pmul(Ge, Ge) + [0]*3, [0] + pmul(Go, Go) + [0]*2)]
    rhs = pmul(V(T2), conic); rhs = [(x*(-1)**len(T)) % p for x in rhs]     # V_T(X)V_T(-X) = (-1)^t V_{T^2}(X^2)
    while len(rhs) > len(lhs) and rhs[-1] == 0: rhs.pop()
    while len(lhs) > len(rhs) and lhs[-1] == 0: lhs.pop()
    assert lhs == rhs
    # fold-stability: G(X)G(-X) is a monomial iff G is
    mono = sum(1 for x in G if x) == 1; nm = fold_norm(G); assert (sum(1 for x in nm if x) == 1) == mono
print("(a) N(V_T G) = (−1)^t V_{T^2}(Y)·(G_e² − Y G_o²): the fold sends a line to a conic; fold-stable lines are exactly the monomials [P, checked]")
# (b)
for _ in range(100):
    m, mp = sorted(random.sample(range(0, 10), 2)); lam = random.randrange(1, p); G = [0]*(mp+1); G[m] = 1; G[mp] = lam
    nm = fold_norm(G); terms = [i for i, x in enumerate(nm) if x]
    if (mp - m) % 2: assert terms == [m, mp] and nm[mp] == ((-1)**mp*lam*lam) % p
    else: assert len(terms) == 3
print("(b) two-term lines: odd spread folds to a two-term line of the same spread (λ ↦ ±λ²); even spread gains a third term [P, checked]")
# (c)
def records(T):
    E = [1] + [0]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = (E[i] + E[i-1]*x) % p
    return E
def syn_window(chigh, E, a):
    t = len(E)-1
    return [sum(((-1)**i)*E[i]*chigh[a-1-j+i] for i in range(t+1) if 0 <= a-1-j+i < len(chigh)) % p for j in range(a)]
def census_onesided(c1, k, a, Es):
    vals = set(); hi = n-k
    for T, E in Es:
        s1 = syn_window(c1, E, a)
        if all(x == 0 for x in s1[:a-1]):
            if s1[a-1] == 0: return None
            vals.add((-s1[a-1]) % p)
    return len(vals)
lams = random.sample(range(1, p), 12); found = {}
for k, a in ((8, 3), (8, 4)):
    t = n-k-a; Es = [(T, records(list(T))) for T in itertools.combinations(L, t)]; hi = n-k; best = (0, None)
    for m1, m2, m3 in itertools.combinations(range(1, hi), 3):
        for l2 in lams:
            for l3 in lams:
                c1 = [0]*hi; c1[m1] = 1; c1[m2] = l2; c1[m3] = l3
                v = census_onesided(c1, k, a, Es)
                if v is not None and v > best[0]: best = (v, (m1, m2, m3, l2, l3))
    print(f"(c) (n,k,a)=({n},{k},{a}): three-term one-sided lines, max census {best[0]} at {best[1]} (monomial maximum 4)")
    found[(k, a)] = best[0]
assert found[(8, 3)] >= 5          # the coordinate line is not extremal at (16,8,3)
print("OK")
