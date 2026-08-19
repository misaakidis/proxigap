"""ROUND 404 follow-up: is odd(N(W)) always a perfect square?  Is W purely imaginary up to
a unit: conj(W) = -y^k W (conj: y -> y^{-1} = -y^{d/2-1} in Z[y]/(y^{d/2}+1))?"""
import itertools, random
from sympy import Poly, resultant, symbols
from math import isqrt
y = symbols('y')
random.seed(7)
def run(n):
    d = n // 2; h = d // 2; m = n // 4; j = n // 8
    def red(c, dd):
        out = [0]*dd
        for i, v in enumerate(c): out[i % dd] += v if (i // dd) % 2 == 0 else -v
        return out
    def mul(a, b, dd):
        c = [0]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            if u:
                for k,v in enumerate(b):
                    if v: c[i+k] += u*v
        return red(c, dd)
    def zeta(a):
        c = [0]*d; s = 1; a %= n
        if a >= d: a -= d; s = -1
        c[a] = s; return c
    def e_sym(T, jj):
        es = [[1]+[0]*(d-1)] + [[0]*d for _ in range(jj)]
        for a in T:
            z = zeta(a)
            for r in range(jj, 0, -1):
                es[r] = [u+v for u,v in zip(es[r], mul(z, es[r-1], d))]
        return es[jj]
    def W_of(T1, T2, T3):
        d12 = [u-v for u,v in zip(e_sym(list(T1), j), e_sym(list(T2), j))]
        d13 = [u-v for u,v in zip(e_sym(list(T1), j), e_sym(list(T3), j))]
        e12, o12 = d12[0::2], d12[1::2]; e13, o13 = d13[0::2], d13[1::2]
        return [u-v for u,v in zip(mul(e12, o13, h), mul(e13, o12, h))]
    def conj(c):  # y -> y^{-1} = -y^{h-1}
        out = [0]*h; out[0] = c[0]
        for i in range(1, h): out[h-i] -= c[i]
        # careful: y^{-i} = (-1)^i y^{h-i} * ... derive: y^h = -1 => y^{-1} = -y^{h-1}
        out = [0]*h; out[0] = c[0]
        for i in range(1, h):
            k, s = (h - i), (-1)**1  # y^{-i} = (-y^{h-1})^i = (-1)^i y^{i(h-1)} -> reduce
            cc = [0]*(i*(h-1)+1); cc[i*(h-1)] = (-1)**i
            cc = red(cc, h)
            for t in range(h): out[t] += c[i]*cc[t]
        return out
    def norm(c):
        if not any(c): return 0
        return abs(int(resultant(Poly(list(reversed(c)), y), Poly([1]+[0]*(h-1)+[1], y))))
    def odd(v):
        while v and v % 2 == 0: v //= 2
        return v
    cells = list(range(d)); cores = []
    for cs in itertools.combinations(cells, m):
        for sg in itertools.product([0,1], repeat=m):
            cores.append(tuple(c + d*s for c, s in zip(cs, sg)))
    Ts = random.sample(cores, min(len(cores), 300))
    sq = imag = tot = 0
    for _ in range(30):
        T1, T2, T3 = random.sample(Ts, 3)
        w = W_of(T1, T2, T3)
        if not any(w): continue
        tot += 1
        o = odd(norm(w))
        if isqrt(o)**2 == o: sq += 1
        wc = conj(w)
        # purely imaginary up to unit: wc == -y^k * w for some k (incl. sign flips)
        found = False
        for k in range(h):
            yk = [0]*h; yk[k] = 1
            t = mul(yk, w, h)
            if wc == [-v for v in t] or wc == t: found = True; break
        if found: imag += 1
    print(f"n={n}: {tot} triples: odd(N(W)) perfect square: {sq}/{tot};  conj(W) = ±y^k W: {imag}/{tot}")
run(16)
run(32)
