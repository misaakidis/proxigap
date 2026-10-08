r"""o026gf -- twins and seats: the merge law for G and the swap law for tied committees (discussion note, section 39).

Claims (G = Pell-ladder certificate; committee form of section 38: G(X) = i^(N-5) sum_{|S|=5} T_S,
T_S = G(S) prod_{t notin S} c_t prod_{s in S, t notin S} (x_s + x_t)/(x_s - x_t); nu_st = v(x_s - x_t); E(S) = sum nu over pairs of S):

  (1) [P] merge law: G(X + {a, -a}) = -(a^2 + a^-2)^2 G(X) for every N (both sides vanish for N = 1, 3).
  (2) [P]/[T] swap law: if S and S' = S - s + s' are cheapest committees and s' is the twin seat of s
      (nu_ss' > nu_st for every other member t), then
          e := v(T_S' -/+ T_S) - v(T_S) = v(f(x_s') - f(x_s)) - v(f(x_s)),   f(z) = prod_{t in S \ s} (z - x_t),
      proved whenever this is < min(nu_ss', n - nu_max), and checked exactly beyond (scratch: swap/chordlaw.py,
      536/536 non-couple swaps at n = 32, 64 and 142/152 couple swaps at n = 64, the misses predicting >= 48).
  (3) [P] first-order case: if an odd number of members of S \ s sit at the nearest level nu_near(s), then e = nu_ss' - nu_near(s).
  The harness re-checks (2) and (3) exactly in Z[zeta_128] on four sets at n = 64.

Runtime: about 2 seconds.
"""
import itertools
import numpy as np

# ---------- (1) merge law, floating ----------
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

rng = np.random.default_rng(39)
for N in (1, 3, 5, 7, 9):
    for _ in range(3):
        x = list(np.exp(1j * rng.uniform(0, 2 * np.pi, N)) * rng.uniform(0.8, 1.25, N))
        a = np.exp(1j * rng.uniform(0, 2 * np.pi)) * rng.uniform(0.8, 1.25)
        lhs = pell_G(x + [a, -a]); rhs = -(a ** 2 + a ** -2) ** 2 * pell_G(x)
        scale = max(1.0, abs(lhs), abs(rhs))
        assert abs(lhs - rhs) < 1e-9 * scale, (N, lhs, rhs)
        if N <= 3: assert abs(pell_G(x)) < 1e-9
print('(1) merge law G(X + {a,-a}) = -c(a)^2 G(X) holds at N = 1..9 (on and off the circle)')

# ---------- (2), (3) exact arithmetic in Z[zeta_2n] = Z[x]/(x^n + 1) ----------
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

def v2(x): return (x & -x).bit_length() - 1
def nu(a, b, n): return 2 ** v2((a - b) % (2 * n))
def V(r): return val(list(r.v))

def scaled_terms(K, n, Ss):
    """T_S times the common factor prod_{all pairs}(x_a - x_b), up to sign"""
    x = {k: Z.mono(k, n) for k in K}; out = {}
    for S in Ss:
        Sc = [t for t in K if t not in S]
        c = prod((Z.mono(2 * t, n) + Z.mono(-2 * t, n) for t in Sc), n)
        num = prod((x[s] + x[t] for s in S for t in Sc), n)
        vand = prod((x[a] - x[b] for a, b in itertools.combinations(S, 2)), n) * \
               prod((x[a] - x[b] for a, b in itertools.combinations(Sc, 2)), n)
        out[S] = G_exact(list(S), n) * c * num * vand
    return out

def chord_excess(s, s2, rest, n):
    x = {k: Z.mono(k, n) for k in [s, s2] + rest}
    f1 = prod((x[s2] - x[t] for t in rest), n); f0 = prod((x[s] - x[t] for t in rest), n)
    return V(f1 - f0) - V(f0)

n = 64; checked = first = 0
cases = [[5, 25, 33, 73, 77, 117, 125], [1, 13, 21, 29, 97, 117, 125], [9, 13, 21, 45, 93, 105, 121], [45, 57, 73, 85, 89, 113, 117]]
for K in cases:
    E = lambda S: sum(nu(a, b, n) for a, b in itertools.combinations(S, 2))
    Ss = list(itertools.combinations(sorted(K), 5)); Em = min(E(S) for S in Ss); cheap = [S for S in Ss if E(S) == Em]
    numax = max(nu(a, b, n) for a, b in itertools.combinations(K, 2))
    T = scaled_terms(K, n, cheap)
    for S, S2 in itertools.combinations(cheap, 2):
        d = set(S) ^ set(S2)
        if len(d) != 2: continue
        s, s2 = sorted(d, key=lambda k: k in S2)
        rest = [t for t in S if t != s]
        nus = [nu(s, t, n) for t in rest]; near = max(nus)
        if nu(s, s2, n) <= near: continue                       # not a twin seat
        obs = min(V(T[S] - T[S2]), V(T[S] + T[S2])) - V(T[S])
        pred = chord_excess(s, s2, rest, n)
        if pred < 48:
            assert obs == pred, (K, s, s2, obs, pred)
            checked += 1
        if nus.count(near) % 2 == 1:
            assert obs == nu(s, s2, n) - near, (K, s, s2, obs)
            first += 1
assert checked >= 8 and first >= 4, (checked, first)
print('(2) swap law exact on', checked, 'twin swaps; (3) first-order case on', first)
print('all claims pass')
