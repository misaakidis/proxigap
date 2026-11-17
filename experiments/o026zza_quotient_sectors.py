"""Quotient theorem for symmetric supports (scroll note, section 27).  Exact; N = 16, k = 8, p = 97, G = {x -> +-x}.

Claims asserted:
  [P] RS[k] on mu_N is the direct sum of its sectors under G = mu_m: x^j RS[k_j](x^m), j < m, each a Reed-Solomon code on
      the quotient domain mu_{N/m}.  For m = 2: u = u_0(x^2) + x u_1(x^2).
  [P] a challenge z is bad for (u, v) with a G-invariant error support pi^{-1}(T') if and only if z is bad for every
      sector pencil (u_j, v_j) on mu_{N/m} with the common support T'.
  [T] checked for 40 pencils (20 with a planted invariant support, 20 uniform), all z in F_97 and all 28 supports T'
      of size 2 on mu_8: the two sides agree in every case; planted challenges are found.
Runtime: about a minute.
"""
import itertools, random
random.seed(8); p, N, k, m = 97, 16, 8, 2
g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
X = [pow(om, i, p) for i in range(N)]; Y = [pow(om, 2 * i, p) for i in range(N // 2)]; inv = lambda a: pow(a % p, -1, p)
def is_cw(D, vals, pts, deg):
    """do the values on the points pts of the domain D come from a polynomial of degree < deg?"""
    base = pts[:deg]
    for q in pts[deg:]:
        s = 0
        for i in base:
            num = den = 1
            for l in base:
                if l != i: num = num * (D[q] - D[l]) % p; den = den * (D[i] - D[l]) % p
            s = (s + vals[i] * num * inv(den)) % p
        if s != vals[q]: return False
    return True
def sectors(u):                                    # u_0(y), u_1(y) on mu_8, y = x^2; point i of mu_8 is +-X[i]
    return ([(u[i] + u[i + 8]) * inv(2) % p for i in range(8)], [(u[i] - u[i + 8]) * inv(2 * X[i]) % p for i in range(8)])
sup = list(itertools.combinations(range(8), 2)); found = 0
for trial in range(40):
    v = [random.randrange(p) for _ in range(N)]
    if trial < 20:                                  # plant: u + z0 v = codeword + error on an invariant support
        z0 = random.randrange(p); co = [random.randrange(p) for _ in range(k)]; T = random.choice(sup)
        w_ = [sum(c * pow(x, e, p) for e, c in enumerate(co)) % p for x in X]
        for i in T:
            w_[i] = (w_[i] + random.randrange(1, p)) % p; w_[i + 8] = (w_[i + 8] + random.randrange(1, p)) % p
        u = [(a - z0 * b) % p for a, b in zip(w_, v)]
    else:
        u = [random.randrange(p) for _ in range(N)]; z0 = None
    (u0, u1), (v0, v1) = sectors(u), sectors(v)
    for z in range(p):
        wz = [(a + z * b) % p for a, b in zip(u, v)]; s0 = [(a + z * b) % p for a, b in zip(u0, v0)]; s1 = [(a + z * b) % p for a, b in zip(u1, v1)]
        for T in sup:
            off = [i for i in range(8) if i not in T]
            lhs = is_cw(X, wz, off + [i + 8 for i in off], k)
            rhs = is_cw(Y, s0, off, k // 2) and is_cw(Y, s1, off, k // 2)
            assert lhs == rhs
            if lhs and z == z0: found += 1
assert found >= 20
print("PASS")
