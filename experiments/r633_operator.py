# R633 -- the symbolic collapse of layer 4, verified.
#
#   D_s := column of the point s in the digit-1 system = x^s * e2(S\s)
#   (A) D_s = x^s e2 + x^{2s} f + x^{3s}                        [one line from e2(S\s) = e2 + x^s f + x^{2s}]
#   (B) sum_{s in S} D_s = e3(S)                                [Newton; = 0 on a collision]
#   (C) x^8 = 1 + w^8, so F2[w]/w^8 = F2[Z/8] and D_s mod w^8 depends only on s mod 8
#   (D) M mod w^8 = Phi(Lambda_S),  Phi(P) = sigma_3 P + E P + F P^2  (E = e2, F = f mod w^8),
#       Phi F2-LINEAR (squaring is additive in char 2) -- and Phi IS the node equation's operator
#   (E) Phi(pi_8 f) = 0                                          [= the relation (B), pushed forward]
#   (F) dim im(Phi mod w^6) = 2 always;  dim Phi(Lambda_S) mod w^6 = 1 (a=1) or 2 (a>=2)
#   (G) escape level from the reduced data == escape level from the full h-dimensional system
from itertools import combinations
from collections import Counter

def mul(a, b, h):
    o = [0]*h
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                if v: o[(i+j) % h] ^= 1
    return o
def sig(a, c, h):
    o = [0]*h
    for i, u in enumerate(a):
        if u: o[(c*i) % h] ^= 1
    return o
def wpow(k, h):
    r = [0]*h; r[0] = 1; w = [0]*h; w[0] = 1; w[1 % h] = 1
    for _ in range(k): r = mul(r, w, h)
    return r
def redw(a, h, g):
    """coefficients of a in the w-basis, truncated to g terms."""
    c = a[:]; out = []
    for _ in range(g):
        out.append(sum(c) % 2)
        b = [0]*h
        for i in range(h-2, -1, -1): b[i] = c[i+1] ^ b[i+1]
        c = b
    return out
def tomask(a):
    m = 0
    for i, t in enumerate(a):
        if t: m |= 1 << i
    return m
def rank(vs):
    b = []
    for v in vs:
        for u in b: v = min(v, v ^ u)
        if v: b.append(v); b.sort(reverse=True)
    return len(b)
def in_span(vs, t):
    b = []
    for v in vs:
        for u in b: v = min(v, v ^ u)
        if v: b.append(v); b.sort(reverse=True)
    for u in b: t = min(t, t ^ u)
    return t == 0
def tox(cw):
    """w-coefficient vector -> x-coefficient vector in F2[Z/8]."""
    r = [0]*8
    for k, cc in enumerate(cw):
        if cc:
            wk = wpow(k, 8)
            r = [u ^ v for u, v in zip(r, wk)]
    return r
def habitat(h):
    out = []; k = h.bit_length()-1
    for a in range(1, k):
        size = h >> a
        if size < 4: continue
        for beta in range(1 << a):
            B = [beta + (i << a) for i in range(size)]
            for hb in (0, 1):
                H = [x for x in B if ((x >> a) & 1) == hb]
                for P in combinations(H, 2): out.append((a, beta, hb, tuple(B), P))
    return out

print("== the collapse, on the co-ball habitat ==")
for h in (32, 64):
    n = cA = cB = cC = cD = cE = cG = 0
    dimtab = Counter(); esc = Counter()
    ideals = {g: [tomask(mul(wpow(g, h), [1 if q == k else 0 for q in range(h)], h)) for k in range(h-g)]
              for g in range(1, 9)}
    for a, beta, hb, B, P in habitat(h):
        S = sorted(set(range(h)) - (set(B) - set(P))); m = len(S); n += 1
        p, pp = P; t = ((pp-p) & -(pp-p)).bit_length()-1
        f = [0]*h; e2 = [0]*h; e3 = [0]*h
        for s in S: f[s] ^= 1
        for u, v in combinations(S, 2): e2[(u+v) % h] ^= 1
        for T in combinations(S, 3): e3[sum(T) % h] ^= 1
        N = [0]*h; K = [0]*h; deg = [[0]*m for _ in range(h)]
        for T in combinations(range(m), 3):
            cs = S[T[0]]+S[T[1]]+S[T[2]]; r = cs % h
            N[r] += 1; K[r] ^= (cs//h) & 1
            for i in T: deg[r][i] += 1
        xbar = [((N[r]//2) + K[r]) & 1 for r in range(h)]
        D = [[deg[r][i] & 1 for r in range(h)] for i in range(m)]
        okA = True; tot = [0]*h
        for i, s in enumerate(S):
            xs = [0]*h; xs[s] = 1
            x2 = [0]*h; x2[(2*s) % h] = 1
            x3 = [0]*h; x3[(3*s) % h] = 1
            if [u ^ v ^ z for u, v, z in zip(mul(xs, e2, h), mul(x2, f, h), x3)] != D[i]: okA = False
            tot = [u ^ v for u, v in zip(tot, D[i])]
        cA += okA; cB += (tot == e3)
        byres = {}; okC = True
        for i, s in enumerate(S):
            r8 = redw(D[i], h, 8)
            if s % 8 in byres and byres[s % 8] != r8: okC = False
            byres[s % 8] = r8
        cC += okC
        Ex, Fx = tox(redw(e2, h, 8)), tox(redw(f, h, 8))
        Phi = lambda Q: [u ^ v ^ z for u, v, z in
                         zip(sig(Q, 3, 8), mul(Ex, Q, 8), mul(Fx, mul(Q, Q, 8), 8))]
        res = sorted({s % 8 for s in S})
        PhiS = [redw(Phi([1 if q == c else 0 for q in range(8)]), 8, 8) for c in res]
        Mw = [tomask(redw(d, h, 8)) for d in D]; Pw = [tomask(v) for v in PhiS]
        cD += (rank(Mw) == rank(Pw) and all(in_span(Pw, v) for v in Mw))
        cE += (not any(Phi(Fx)))
        full = [tomask(d) for d in D]; xm = tomask(xbar)
        g_full = next(g for g in range(1, 9) if not in_span(full + ideals[g], xm))
        g_red = next(g for g in range(1, 9)
                     if not in_span([tomask(v[:g]) for v in PhiS], tomask(redw(xbar, h, g))))
        cG += (g_full == g_red); esc[('tight' if t == a+1 else 'loose', g_full)] += 1
        allimg = [tomask(redw(Phi([1 if q == c else 0 for q in range(8)]), 8, 6)) for c in range(8)]
        dimtab[(a, 'tight' if t == a+1 else 'loose',
                rank(allimg), rank([tomask(v[:6]) for v in PhiS]))] += 1
    print(f"  h={h}: n={n}  (A) {cA}/{n}  (B) {cB}/{n}  (C) {cC}/{n}  (D) {cD}/{n}"
          f"  (E) Phi(pi_8 f)=0 {cE}/{n}  (G) escape levels agree {cG}/{n}")
    print(f"     escape level (case, g0): {dict(sorted(esc.items()))}")
    print(f"     (a, case, dim im Phi mod w^6, dim Phi(Lambda_S) mod w^6): {dict(sorted(dimtab.items()))}")

print("== the root case, symbolically:  Phi = 0 mod w  on the habitat ==")
print("   eps(Phi(P)) = eps(P)*(1 + eps(e2) + eps(f)) = eps(P)*(1 + C(m,2) + m);")
for h in (16, 32, 64, 128):
    for a in range(1, h.bit_length()-1):
        if (h >> a) < 4: continue
        m = h - (h >> a) + 2
        from math import comb
        print(f"   h={h:3d} a={a}: m={m:3d} = {m%4} mod 4, C(m,2)={comb(m,2)%2}, m={m%2}"
              f"  ->  1+C(m,2)+m = {(1+comb(m,2)+m)%2}")
        break
