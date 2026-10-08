r"""o026gd -- the two-point reduction of the Core_2 certificate (discussion note, section 37).

Claims (G = Pell-ladder certificate, N odd, R_ab = K_ab/(kappa_a kappa_b), K_ab = (x_a - x_b)/(x_a + x_b),
E2(Y) = P1(Y) P-1(Y) - 1, c = x^2 + x^-2, c4 = x^4 + x^-4, X = x^4, T = 1 + X):

  (1) [P] two-point reduction:  G = 2 i^N sum_{a<b} R_ab E2(X\{a,b}) (c4_a - c4_b) prod_{j != a,b} c_j.
  (2) [P] zero row sums:        sum_{b != a} R_ab = 0 for every a (odd N).
  (3) [P] shadow form:          Pf4 = (1/2) sum_a u_a sigma_a,  u = (1 - X)/(1 + X),  sigma_a = sum_b P_ab,
                                P_ab = 2i R_ab E2(X\{a,b}) (x_a^2/x_b^2 - x_b^2/x_a^2) symmetric, P_mono = sum_{a<b} P_ab;
                                equivalently Pf4 = -(1/4) sum_h h Phi(h) - P_mono with Phi(z) = sum_a sigma_a/(x_a - z).
  (4) [P] rotation form:        the certificate with holes moved to x^4 = -lam is F(lam) = P_mono - sum_a sigma_a X_a/(lam + X_a).
  (5) [T] exactness:            (1) holds exactly in Z[zeta_64] after clearing denominators (two chiral sets at n = 32).
  (6) [T] census slice:         coarsest anomaly shape (siblings A, C, lone x0, root couple B) at n = 64 with k_A = 1 (mod 64) and
                                x0 at offset 8: 512 sets; the 128 with excess v(G) - 4N - v(P_mono) >= 24 all have
                                k_B = 5 k_J (mod 32) for a sibling J (the x5 overlap); excess histogram as recorded below.
                                The full census (16384 sets, all deep ties on the x5 coset) is the scratch run famscan.py (11 min).

Runtime: about 30 seconds.
"""
import itertools, collections
import numpy as np

# ---------- floating checks ----------
def gram(x):
    N = len(x)
    K = np.array([[0 if a == b else (x[a] - x[b]) / (x[a] + x[b]) for b in range(N)] for a in range(N)])
    kap = np.array([np.prod([K[a][c] for c in range(N) if c != a]) for a in range(N)])
    return K / np.outer(kap, kap)

def E2f(x):
    return np.sum(x) * np.sum(1 / x) - 1

def pell_G(xs):
    def esym(ys):
        e = [1]
        for y in ys:
            e = [e[0]] + [e[k] + e[k - 1] * y for k in range(1, len(e))] + [e[-1] * y]
        return e + [0] * 4
    def Qs(ys):
        a, b = 0, 1
        for eta in ys:
            a, b = b - eta * a, 2 * a - eta * b
        e = esym(ys)
        return e[1] * a + b, e[3] * a + e[2] * b
    ys = [x + 1 / x for x in xs]; ws = [1j * (x - 1 / x) for x in xs]
    Q1, Q2 = Qs(ys); Q1w, Q2w = Qs(ws)
    return Q2 * Q1w + Q2w * Q1 + 2 * (len(xs) - 1) * Q1 * Q1w

def pf4(x, lam=1.0):
    R = gram(x); y = x + 1 / x; w = 1j * (x - 1 / x); c = x ** -2 * (x ** 4 + lam)
    return (c @ R @ (1 / c)) * (y @ R @ w) - (c @ R @ y) * ((1 / c) @ R @ w) + (c @ R @ w) * ((1 / c) @ R @ y)

rng = np.random.default_rng(2026)
for N in (5, 7, 9):
    for offcircle in (False, True):
        x = np.exp(1j * rng.uniform(0, 2 * np.pi, N)) * (rng.uniform(0.8, 1.25, N) if offcircle else 1)
        R = gram(x); c = x ** 2 + x ** -2; c4 = x ** 4 + x ** -4
        S = sum(R[a, b] * E2f(np.delete(x, [a, b])) * (c4[a] - c4[b]) * np.prod(np.delete(c, [a, b]))
                for a, b in itertools.combinations(range(N), 2))
        assert abs(pell_G(list(x)) / (2 * 1j ** N * S) - 1) < 1e-9, ('(1)', N)
        assert np.abs(R.sum(1)).max() < 1e-9 * np.abs(R).max(), ('(2)', N)
        P = np.zeros((N, N), complex)
        for a, b in itertools.permutations(range(N), 2):
            P[a, b] = 2j * R[a, b] * E2f(np.delete(x, [a, b])) * (x[a] ** 2 / x[b] ** 2 - x[b] ** 2 / x[a] ** 2)
        assert np.abs(P - P.T).max() < 1e-9 * np.abs(P).max(), ('P symmetric', N)
        sig = P.sum(1); Pm = np.triu(P).sum(); X = x ** 4; u = (1 - X) / (1 + X)
        Pf = pf4(x)
        assert abs(Pf - 0.5 * (u @ sig)) < 1e-9 * abs(Pf), ('(3) shadow', N)
        H = np.exp(1j * np.pi * (2 * np.arange(4) + 1) / 4)
        Phi = lambda z: np.sum(sig / (x - z))
        assert abs(Pf - (-0.25 * sum(h * Phi(h) for h in H) - Pm)) < 1e-9 * abs(Pf), ('(3) potential', N)
        lam = np.exp(1j * rng.uniform(0, 2 * np.pi)) * 1.3
        F = Pm - np.sum(sig * X / (lam + X))
        assert abs(F - pf4(x, lam)) < 1e-9 * abs(F), ('(4)', N)
print('floating checks (1)-(4) pass at N = 5, 7, 9, on and off the circle')

# ---------- exact arithmetic in Z[zeta_2n] = Z[x]/(x^n + 1) ----------
def red(cf, n):
    out = np.zeros(n, dtype=object)
    for k, v in enumerate(cf):
        if v:
            q, r = divmod(k, n); out[r] += -v if q % 2 else v
    return out

class Z:
    def __init__(s, n, v=None): s.n = n; s.v = np.zeros(n, dtype=object) if v is None else v
    @staticmethod
    def mono(e, n, c=1):
        r = Z(n); e %= 2 * n
        if e < n: r.v[e] += c
        else: r.v[e - n] -= c
        return r
    @staticmethod
    def const(c, n): r = Z(n); r.v[0] = c; return r
    def __add__(s, o): return Z(s.n, s.v + (o.v if isinstance(o, Z) else Z.const(o, s.n).v))
    def __sub__(s, o): return Z(s.n, s.v - (o.v if isinstance(o, Z) else Z.const(o, s.n).v))
    def __mul__(s, o):
        if not isinstance(o, Z): return Z(s.n, s.v * o)
        return Z(s.n, red(np.convolve(s.v, o.v), s.n))
    __rmul__ = __mul__
    def iszero(s): return not any(s.v)

def val(T):
    """valuation at pi = 1 - zeta, in units v(2) = n"""
    T = [int(t) for t in T]
    if not any(T): return None
    k = 0
    while True:
        tot = sum(T)
        if tot % 2: return k
        h = tot // 2; acc = 0; Q = []
        for t in T:
            acc += t; Q.append(acc - h)
        T = Q; k += 1

def prod(it, n):
    p = Z.const(1, n)
    for t in it: p = p * t
    return p

def esymZ(ys, n):
    e = [Z.const(1, n)]
    for y in ys:
        e = [e[0]] + [e[k] + e[k - 1] * y for k in range(1, len(e))] + [e[-1] * y]
    return e

def G_exact(K, n):
    I = Z.mono(n // 2, n)
    def Qs(ys):
        a, b = Z.const(0, n), Z.const(1, n)
        for eta in ys: a, b = b - eta * a, a * 2 - eta * b
        e = esymZ(ys, n) + [Z.const(0, n)] * 4
        return e[1] * a + b, e[3] * a + e[2] * b
    ys = [Z.mono(k, n) + Z.mono(-k, n) for k in K]; ws = [I * (Z.mono(k, n) - Z.mono(-k, n)) for k in K]
    Q1, Q2 = Qs(ys); Q1w, Q2w = Qs(ws)
    return Q2 * Q1w + Q2w * Q1 + Q1 * Q1w * (2 * (len(K) - 1))

def two_point_exact(K, n):
    """returns (G * Lam, 2 i^N sum R_ab Lam E2 (c4_a - c4_b) prod c) with Lam = prod_a D_a prod_{a<b}(x_a + x_b)"""
    N = len(K); x = [Z.mono(k, n) for k in K]; I = Z.mono(n // 2, n)
    D = [prod((x[a] - x[c] for c in range(N) if c != a), n) for a in range(N)]
    S = [prod((x[a] + x[c] for c in range(N) if c != a), n) for a in range(N)]
    PS = {(e, f): x[e] + x[f] for e, f in itertools.combinations(range(N), 2)}
    Lam = prod(D, n) * prod(PS.values(), n)
    cc = [Z.mono(2 * k, n) + Z.mono(-2 * k, n) for k in K]; c4 = [Z.mono(4 * k, n) + Z.mono(-4 * k, n) for k in K]
    tot = Z.const(0, n)
    for a, b in itertools.combinations(range(N), 2):
        RL = (x[a] - x[b]) * S[a] * S[b] * prod((D[c] for c in range(N) if c not in (a, b)), n)
        RL = RL * prod((v for kk, v in PS.items() if kk != (a, b)), n)          # R_ab * Lam
        rest = [c for c in range(N) if c not in (a, b)]
        E2 = sum((x[c] for c in rest), Z.const(0, n)) * sum((Z.mono(-K[c], n) for c in rest), Z.const(0, n)) - 1
        tot = tot + RL * E2 * (c4[a] - c4[b]) * prod((cc[j] for j in rest), n)
    iN = Z.mono((n // 2) * (N % 4), n)
    return G_exact(K, n) * Lam, iN * tot * 2

for K in ([13, 57, 69, 73, 93], [1, 5, 13, 21, 29]):
    lhs, rhs = two_point_exact(K, 32)
    assert (lhs - rhs).iszero(), ('(5) exact', K)
print('(5) two-point reduction exact in Z[zeta_64] on two chiral sets')

# ---------- census slice ----------
def s21(ms, n):
    e = esymZ([Z.mono(m, n) for m in ms], n); return e[1] * e[2] - e[3]

def P_mono_exact(K, n):
    I = Z.mono(n // 2, n)
    P1 = sum((Z.mono(k, n) for k in K), Z.const(0, n)); Pm = sum((Z.mono(-k, n) for k in K), Z.const(0, n))
    E2 = P1 * Pm - 1
    return I * 2 * (s21(K, n) * s21([-k for k in K], n) - E2 * E2)

def v2(x): return (x & -x).bit_length() - 1
d = 5; n = 2 ** (d + 1); N = 7; hist = collections.Counter(); deep_off = 0
a, xo = 1, 1
for bo in range(1, 2 ** (d - 2), 2):
    for flips in itertools.product((0, 1), repeat=7):
        A = [a, a + 2 ** d]; C = [a + 2 ** (d - 1), a + 2 ** (d - 1) + 2 ** d]; x0 = a + 2 ** (d - 2) * xo
        b = a + 4 * bo; B = [b, b + 2 ** d]
        K = [(k + n * f) % (2 * n) for k, f in zip(A + C + B + [x0], flips)]
        if len(set(K)) != 7 or max(v2((p - q) % (2 * n)) for p, q in itertools.combinations(K, 2)) != d:
            continue
        excess = val(list(G_exact(K, n).v)) - 4 * N - val(list(P_mono_exact(K, n).v))
        kA, kC, kB = K[0], K[2], K[4]
        five = (kB - 5 * kA) % (n // 2) == 0 or (kB - 5 * kC) % (n // 2) == 0
        hist[(excess, five)] += 1
        if excess >= 24 and not five: deep_off += 1
expected = {(-16, False): 128, (-16, True): 128, (8, False): 128, (24, True): 64, (32, True): 32,
            (48, True): 16, (56, True): 8, (64, True): 8}
assert dict(hist) == expected, dict(hist)
assert deep_off == 0
print('(6) census slice: 512 sets, 128 deep ties, all on the x5 coset; histogram', sorted(hist.items()))
print('all claims pass')
