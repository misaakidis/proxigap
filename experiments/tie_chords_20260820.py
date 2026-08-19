"""ROUND 404 EXPERIMENT: the 136-B property of tie-coordinate chords.
Ring Z[zeta_n], n = 2^k (Phi_n = x^{n/2}+1).  Cores: pair-free subsets T of mu_n, |T| = n/4.
Obstruction D_T = e_j(T), j = n/8 (the middle of the ladder).  Canonical split over the half
ring Z[zeta_{n/2}]: D = D_e + zeta*D_o by coefficient parity.  Chords of pairs, determinant
W = De12*Do13 - De13*Do12 in the half ring.  Questions:
 (a) one-move triples (T2, T3 = one-element moves of T1): is |N(W)| a 2-power?
 (b) generic triples: is it?
 (c) the move identity e_j(T) - e_j(T') = (x^a - x^{a'}) e_{j-1}(T \\ a): exact?
 (d) the flip: same-cell sign flip: Delta = 2 x^a e_{j-1}(rest): v_2(N) large?"""
import itertools, random
from sympy import Poly, resultant, symbols, factorint
x, y = symbols('x y')
random.seed(4)

def run(n):
    d = n // 2                     # degree of Z[zeta_n] over Q... coeff length
    m = n // 4; j = n // 8
    def red(c):                    # reduce coeff list mod x^d + 1
        out = [0]*d
        for i, v in enumerate(c): out[i % d] += v if (i // d) % 2 == 0 else -v
        return out
    def mul(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, u in enumerate(a):
            if u:
                for k, v in enumerate(b):
                    if v: c[i+k] += u*v
        return red(c)
    def add(a,b): return [u+v for u,v in zip(a,b)]
    def sub(a,b): return [u-v for u,v in zip(a,b)]
    def zeta(a):                   # x^a as element
        c = [0]*d; s = 1
        a %= n
        if a >= d: a -= d; s = -1
        c[a] = s; return c
    def e_sym(T, jj):              # e_jj of {x^a : a in T}
        es = [[0]*d for _ in range(jj+1)]; es[0] = [1]+[0]*(d-1)
        for a in T:
            z = zeta(a)
            for r in range(min(jj, 1+T.index(a)), 0, -1):
                es[r] = add(es[r], mul(z, es[r-1]))
        return es[jj]
    def split(c):                  # -> (D_e, D_o) in Z[y]/(y^{d/2}+1)
        return c[0::2], c[1::2]
    def norm_half(c):              # |N| of a half-ring element
        P = Poly(list(reversed(c)), y) if any(c) else None
        if P is None: return 0
        return abs(int(resultant(P, Poly([1]+[0]*(d//2-1)+[1], y))))
    def is2pow(v):
        return v != 0 and (v & (v-1)) == 0
    def two_odd(v):
        if v == 0: return (0, 0)
        k = (v & -v).bit_length() - 1
        return k, v >> k
    cells = list(range(d))
    cores = []
    for cs in itertools.combinations(cells, m):
        for signs in itertools.product([0,1], repeat=m):
            cores.append(tuple(c + d*s for c, s in zip(cs, signs)))
    print(f"n={n}: {len(cores)} pair-free cores, D = e_{j}(T)")
    D = {T: e_sym(list(T), j) for T in random.sample(cores, min(len(cores), 400))}
    Ts = list(D)
    # (c) move identity check
    T1 = Ts[0]; a = T1[0]
    for a2 in range(n):
        if a2 % d not in [t % d for t in T1]:
            T2 = tuple(sorted([a2] + list(T1[1:]))); break
    lhs = sub(e_sym(list(T1), j), e_sym(list(T2), j))
    rhs = mul(sub(zeta(a), zeta(a2)), e_sym([t for t in T1 if t != a], j-1))
    print("  (c) move identity e_j(T)-e_j(T') = (x^a - x^a') e_{j-1}(T\\a):", "EXACT" if lhs == rhs else "FAILS")
    # (d) flip
    Tf = tuple(sorted([T1[0] + d] + list(T1[1:])))
    df = sub(e_sym(list(T1), j), e_sym(list(Tf), j))
    fe, fo = split(df); ne, no = norm_half(fe), norm_half(fo)
    print(f"  (d) flip components 2-adic content: v2(N(fe)), v2(N(fo)) = {two_odd(ne)[0] if ne else 'zero'}, {two_odd(no)[0] if no else 'zero'}")
    def W_of(TA, TB, TC):
        d12 = sub(D.get(TA) or e_sym(list(TA), j), D.get(TB) or e_sym(list(TB), j))
        d13 = sub(D.get(TA) or e_sym(list(TA), j), D.get(TC) or e_sym(list(TC), j))
        e12, o12 = split(d12); e13, o13 = split(d13)
        def mh(a, b):
            c = [0]*(len(a)+len(b)-1)
            for i,u in enumerate(a):
                if u:
                    for k,v in enumerate(b):
                        if v: c[i+k] += u*v
            out = [0]*(d//2)
            for i, v in enumerate(c): out[i % (d//2)] += v if (i // (d//2)) % 2 == 0 else -v
            return out
        return sub(mh(e12, o13), mh(e13, o12))
    def moves(T):
        out = []
        occ = [t % d for t in T]
        for i, t in enumerate(T):
            for a2 in range(n):
                if a2 != t and (a2 % d == t % d or a2 % d not in occ):
                    out.append(tuple(sorted(T[:i] + (a2,) + T[i+1:])))
        return out
    # (a) one-move triples
    res_a = []
    for _ in range(40):
        T1 = random.choice(Ts); mv = moves(T1)
        T2, T3 = random.sample(mv, 2)
        w = W_of(T1, T2, T3); nw = norm_half(w)
        res_a.append(two_odd(nw))
    p2 = sum(1 for k, o in res_a if o in (0,1))
    print(f"  (a) one-move triples: {p2}/40 have |N(W)| a 2-power (or 0); sample (v2, oddpart): {sorted(set(res_a))[:6]}")
    # (b) generic triples
    res_b = []
    for _ in range(40):
        T1, T2, T3 = random.sample(Ts, 3)
        w = W_of(T1, T2, T3); nw = norm_half(w)
        res_b.append(two_odd(nw))
    p2b = sum(1 for k, o in res_b if o in (0,1))
    v2s = sorted(k for k, o in res_b if o)
    print(f"  (b) generic triples: {p2b}/40 are 2-powers; v2 range {v2s[0]}..{v2s[-1]}; odd parts sample: {[o for k,o in res_b[:5]]}")
run(16)
run(32)
