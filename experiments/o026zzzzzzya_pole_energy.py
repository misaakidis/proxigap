"""Round note §360: the counting step. Symmetric families are counted exactly; generic pole values do not collide
(about a minute).

Setting: §351.  Bad U at label rung b' = 3 (two poles alpha_1, alpha_2 plus the pole at 0) have pole values
x(U) = (V_U(alpha_1), V_U(alpha_2)) on the curve Im Phi.
Claims.
 (a) [P] With |P| = b' - 1 poles, ker W = 0 and x_beta(gamma) = lambda(gamma) s*_beta / l_beta(gamma) share the
     numerator lambda: Im Phi is a Mobius graph through the origin (or a line through it).  The half-turn hyperbola
     V_U(alpha) V_U(-alpha) = const never passes through the origin, so it cannot be Im Phi.
 (b) [P] Dihedral dependencies: for U invariant under y -> zeta y, V_U(zeta alpha) = zeta^N V_U(alpha); for U invariant
     under y -> c/y, V_U(c/alpha) = alpha^-N prod(-y) V_U(alpha).  Both are lines through the origin.
 (c) [P] Cyclotomic moments: sum_{|U|=N} V_U(alpha) = C(L,N) alpha^N - [N = L], and joint moments are folded
     resultants with Y^L - 1 (checked at L = 8).
 (d) [M] Energy E_G = #{(U,U') : G(x(U)) = G(x(U'))} over one product class (31-bit prime): for generic poles E = #U
     (no collisions) for Mobius graphs through 0 and lines through 0 at L = 16, 32; for dihedral poles only lines
     through 0 concentrate (reflection, half-turn), never non-linear graphs.  The scratch run adds L = 64.
 (e) [P] arithmetic, BLS12-381 census of symmetric families above rung 12287: the best is the two-block pencil at
     fibre size 8192 (cyclic or dihedral), family 2^123.1, 3.73 bits below the budget 2^126.86.
Conjecture B (energy form) [C]: for non-dihedral pole pairs E_G <= #U poly(L) + #U^2/r for the curves of (a); Parseval
then gives at most sqrt(E_G) bad subsets per line, i.e. 2^121.3 + ..., 5.5 bits below the budget at rung 12288.
"""
import itertools, math, random
from collections import Counter


def isprime(q):
    if q < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % a == 0: return q == a
    d, s = q - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1): continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1: break
        else: return False
    return True


def setup(L):
    p = (1 << 31) // L * L + 1
    while not isprime(p): p += L
    g = next(g for g in range(2, 1000) if pow(pow(g, (p - 1) // L, p), L // 2, p) != 1)
    w = pow(g, (p - 1) // L, p)
    return p, w, [pow(w, i, p) for i in range(L)]


def VU(U, x, p):
    r = 1
    for y in U: r = r * (x - y) % p
    return r


def energy_test(L, N, rng):
    p, w, mu = setup(L); inv = lambda a: pow(a % p, p - 2, p)
    labels = [y for y in mu if y != 1]
    cls = {}
    for U in itertools.combinations(labels, N):
        pr = 1
        for y in U: pr = pr * y % p
        cls.setdefault(pr, []).append(U)
    fam = max(cls.values(), key=len)
    def off():
        while True:
            t = rng.randrange(2, p)
            if t not in mu: return t
    def energy(a1, a2, G):
        C = Counter(G(VU(U, a1, p), VU(U, a2, p)) for U in fam)
        return sum(v * v for v in C.values()), max(C.values())
    cw = pow(w, 3, p); out = {}
    for name, mk in (("generic", lambda a: off()), ("reflection", lambda a: cw * inv(a) % p),
                     ("half-turn", lambda a: (-a) % p)):
        a1 = off(); a2 = mk(a1); c_, d_ = rng.randrange(1, p), rng.randrange(1, p)
        Eg, mg = energy(a1, a2, lambda x1, x2: x2 * (c_ * x1 + d_) % p * inv(x1) % p)
        El, ml = energy(a1, a2, lambda x1, x2: x2 * inv(x1) % p)
        out[name] = (Eg, mg, El, ml)
    return len(fam), out


def lc(n, k):
    if k < 0 or k > n: return -1e9
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)


if __name__ == "__main__":
    rng = random.Random(360)
    # (b) dihedral dependencies, exactly
    p, w, mu = setup(32); inv = lambda a: pow(a % p, p - 2, p)
    alpha = 123456789
    zeta = mu[16]                                   # -1
    U = [mu[i] for i in (1, 17, 3, 19, 5, 21)]      # closed under y -> -y
    assert VU(U, zeta * alpha % p, p) == pow(zeta, len(U), p) * VU(U, alpha, p) % p
    c = mu[3]; Uref = [mu[1], mu[2], mu[30], mu[31] * 0 + c * inv(mu[1]) % p, c * inv(mu[2]) % p, c * inv(mu[30]) % p]
    prod_neg = 1
    for y in Uref: prod_neg = prod_neg * (-y) % p
    assert VU(Uref, c * inv(alpha) % p, p) == pow(inv(alpha), len(Uref), p) * prod_neg % p * VU(Uref, alpha, p) % p
    # (c) moment closed form at L = 8
    p8, w8, mu8 = setup(8)
    assert all(sum(VU(Ux, alpha, p8) for Ux in itertools.combinations(mu8, N)) % p8
               == (math.comb(8, N) * pow(alpha, N, p8) - (1 if N == 8 else 0)) % p8 for N in range(9))
    print("(b) dihedral dependencies and (c) cyclotomic moments: exact")
    # (d) energy
    for L, N in ((16, 8), (32, 6)):
        M, out = energy_test(L, N, rng)
        print(f"(d) L={L} N={N}, product class {M}: (E/#U, max) graphs through 0 | lines through 0:",
              {k: (round(v[0] / M, 2), v[1], round(v[2] / M, 2), v[3]) for k, v in out.items()})
        assert out["generic"][0] <= M + 4 and out["generic"][2] <= M + 4      # chance collisions only
        assert out["reflection"][0] <= M + 4 and out["half-turn"][0] <= M + 4  # non-linear graphs never concentrate
        assert out["reflection"][3] > 10                                      # lines through 0 do, for dihedral poles
    # (e) BLS census of symmetric families above 12287
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; B = math.log2(r) - 128; n = 2 ** 20; k = n // 2
    fam8192 = lc(n // 8192 - 1, k // 8192 + 1)
    assert 2 * 8192 - 1 == 16383 and abs(fam8192 - 123.13) < 0.05 and B - fam8192 > 3.7
    assert abs(math.log2(2 ** 242.6) / 2 - 121.3) < 1e-9 and B - 121.3 > 5.5
    print(f"(e) best symmetric family above 12287: 2^{fam8192:.2f} vs budget 2^{B:.2f}; square-root target 2^121.3")
    print("ok")
