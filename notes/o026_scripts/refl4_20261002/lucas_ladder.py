# Lucas-sequence / Pell-vector reading of the level-4 reflection certificate.
# Ring Z[t]/(t^n+1) = Z[zeta_{2n}], exact.  sigma_i = t^{k_i}, k_i = 1 mod 4, y_i = sigma + 1/sigma.
# Tests: (i) a-ladder (a,b) -> (b - eta a, 2a - eta b) equals the Pell vector (a(2), b(2)) of prod(Y - y_i) = Y a(Y^2) + b(Y^2);
#        (ii) Pell norm b^2 - 2a^2 = prod c_i; (iii) step-down 0: antipodal merge G_{n1}(..,y,-y) = -(y^2-2)^2 G_{n1-2};
#        (iv) step-down r: pair (k, k + n/2^(r+1)) [collides after r folds]: is G_{n1-2}(rest) | G_{n1}?  quotient?
import sys, itertools
import numpy as np
from math import comb
n = int(sys.argv[1]) if len(sys.argv) > 1 else 32
SH = np.array([[comb(j, k) if k <= j else 0 for j in range(n)] for k in range(n)], dtype=object)
def val(a):
    d = SH.dot(a); best = None
    for k in range(n):
        if d[k] != 0:
            c = int(d[k]); w = k + n*((c & -c).bit_length()-1)
            if best is None or w < best: best = w
    return best
def T(k):
    k %= 2*n; r = np.zeros(n, dtype=object)
    if k < n: r[k] = 1
    else: r[k-n] = -1
    return r
def mul(a, c):
    r = np.zeros(2*n, dtype=object)
    for i in range(n):
        if a[i] != 0: r[i:i+n] += a[i]*c
    return r[:n] - r[n:]
ONE = T(0); ZERO = np.zeros(n, dtype=object); R2 = T(n//4) + T(-n//4); I = T(n//2)
def conj(a, j):            # t -> t^j
    r = ZERO.copy()
    for i in range(n):
        if a[i] != 0: r = r + a[i]*T(i*j)
    return r
def iszero(a): return all(x == 0 for x in a)
def norm_and_cofactor(g):  # (N(g) as int, prod_{j != 1} sigma_j(g))
    cof = ONE
    for j in range(3, 2*n, 2): cof = mul(cof, conj(g, j))
    N = mul(cof, g)
    assert all(N[i] == 0 for i in range(1, n)), "norm not rational"
    return int(N[0]), cof
def divide(num, den):      # num/den in Z[zeta] if exact, else None
    if iszero(den): return None
    N, cof = norm_and_cofactor(den)
    A = mul(num, cof)
    if any(x % N for x in A): return None
    return np.array([x // N for x in A], dtype=object)
def esym(ys):
    e = [ONE]
    for y in ys: e = [e[0]] + [e[k] + mul(e[k-1], y) for k in range(1, len(e))] + [mul(e[-1], y)]
    return e
def pell_ladder(ys):       # (a, b) by the a-ladder from (0, 1); Y^2 = 2
    a, b = ZERO, ONE
    for eta in ys: a, b = b - mul(eta, a), 2*a - mul(eta, b)
    return a, b
def pell_direct(ys):       # prod(Y - y_i) = Y a(Y^2) + b(Y^2), evaluated at Y^2 = 2 via b +- sqrt2 a = prod(+-sqrt2 - y_i)
    Lp, Lm = ONE, ONE
    for y in ys: Lp, Lm = mul(Lp, R2 - y), mul(Lm, -R2 - y)
    return Lp, Lm   # Lp = b + sqrt2 a, Lm = b - sqrt2 a
def Qs(ys):
    n1 = len(ys); a, b = pell_ladder(ys); e = esym(ys) + [ZERO]*4
    return mul(e[1], a) + b, mul(e[3], a) + mul(e[2], b)
def G(kk):
    n1 = len(kk)
    y = [T(k) + T(-k) for k in kk]; yp = [mul(I, T(k) - T(-k)) for k in kk]
    Q1, Q2 = Qs(y); Q1p, Q2p = Qs(yp)
    return mul(Q2, Q1p) + mul(Q2p, Q1) + 2*(n1-1)*mul(Q1, Q1p)
def Qs_tauN(ys):           # the original tauN.py form, for cross-checking Qs
    n1 = len(ys); e = esym(ys) + [ZERO]*4
    R2P = [ONE]
    for _ in range(n1): R2P.append(mul(R2P[-1], R2))
    Se = sum((mul(e[k], R2P[n1-1-k]) for k in range(0, n1, 2)), ZERO); So = sum((mul(e[k], R2P[n1-k]) for k in range(1, n1+1, 2)), ZERO)
    return mul(e[1], Se) - So, mul(e[3], Se) - mul(e[2], So)
def show(a, lim=8):
    terms = [(i, a[i]) for i in range(n) if a[i] != 0]
    s = " + ".join(f"{c}*t^{i}" for i, c in terms[:lim]); 
    return s + (" + ..." if len(terms) > lim else "") if terms else "0"

if __name__ == "__main__":
    ks = [k for k in range(1, 2*n, 4)]      # k = 1 mod 4 in (0, 2n)
    import random; rng = random.Random(7)
    klein = lambda k: min(k % n, (-k) % n)
    def adm(kk): return len({klein(k) for k in kk}) == len(kk)
    def samp(m):
        while True:
            kk = rng.sample(ks, m)
            if adm(kk): return kk
    # (i),(ii): ladder vs direct, norm
    for trial in range(5):
        kk = rng.sample(ks, 7); ys = [T(k) + T(-k) for k in kk]
        a, b = pell_ladder(ys); Lp, Lm = pell_direct(ys)
        assert iszero(Lp - (b + mul(R2, a))) and iszero(Lm - (b - mul(R2, a)))
        prodc = ONE
        for y in ys: prodc = mul(prodc, mul(y, y) - 2*ONE)
        assert iszero(mul(b, b) - 2*mul(a, a) - prodc)
        Q1, Q2 = Qs(ys); Q1t, Q2t = Qs_tauN(ys)
        s = (-1)**0
        if not (iszero(Q1 - Q1t) and iszero(Q2 - Q2t)):
            # tauN's (Q1,Q2) may differ by a unit factor; report the ratio
            q = divide(Q1t, Q1); q2 = divide(Q2t, Q2)
            print("Qs vs tauN differ; ratios:", show(q) if q is not None else None, "|", show(q2) if q2 is not None else None)
    print("(i) a-ladder = Pell vector, (ii) Pell norm = prod c_i : OK on 5 random 7-configurations")
    # (iii) antipodal merge
    for trial in range(3):
        rest = samp(5); k = rng.choice([x for x in ks if x not in rest and (x + n) % (2*n) not in rest])
        g7 = G(rest + [k, k + n]); g5 = G(rest)
        y = T(k) + T(-k); c = mul(y, y) - 2*ONE
        assert iszero(g7 + mul(mul(c, c), g5)), "antipodal merge rule fails"
    print("(iii) antipodal merge: G_7(rest, y, -y) = -(y^2-2)^2 G_5(rest) : OK")
    # (iv) step-down r: pair (k, k + n/2^r) becomes antipodal after r folds; r = 1 is the tau-pair (sigma, i sigma)
    def samp_with(pair, m):
        while True:
            kk = rng.sample(ks, m)
            if adm(list(pair) + kk): return kk
    for r in range(1, 4):
        d = n >> r
        hits = 0; tot = 0; quots = []
        for trial in range(6):
            k = rng.choice(ks); pair = (k, (k + d) % (2*n))
            if not adm(list(pair)): continue
            rest = samp_with(pair, 5)
            g7 = G(rest + list(pair)); g5 = G(rest)
            tot += 1
            q = divide(g7, g5)
            if q is not None:
                hits += 1; quots.append((tuple(rest), pair, val(q), val(g7), val(g5), show(q, 6)))
            else: quots.append((tuple(rest), pair, None, val(g7), val(g5), "no exact quotient"))
        print(f"(iv) r={r} (pair k, k+{d}): G_5(rest) divides G_7 in {hits}/{tot} cases")
        for v in quots[:3]: print("     rest", v[0], "pair", v[1], "v(q), v(G7), v(G5) =", v[2:5], " q =", v[5])
    # (v) coincident pair (k, k)
    hits = 0
    for trial in range(4):
        k = rng.choice(ks); rest = samp_with((k,), 5)
        g7 = G(rest + [k, k]); g5 = G(rest); q = divide(g7, g5)
        if q is not None: hits += 1; print("   coincident pair: v(q), v(G7), v(G5) =", val(q), val(g7), val(g5), " q =", show(q, 6))
        else: print("   coincident pair: no exact quotient; v(G7), v(G5) =", val(g7), val(g5))
    print(f"(v) coincident pair (k,k): G_5 | G_7 in {hits}/4")
