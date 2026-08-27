from itertools import combinations
from fractions import Fraction

def mul(a, b, h):
    out = [0]*h
    for ii, x in enumerate(a):
        if x:
            for jj, y in enumerate(b):
                if y:
                    p = ii + jj; s = x*y
                    while p >= h: p -= h; s = -s
                    out[p] += s
    return out

def solve_div(den, num, h):
    M = [[Fraction(0)]*h for _ in range(h)]
    for j in range(h):
        col = mul(den, [1 if t == j else 0 for t in range(h)], h)
        for i in range(h): M[i][j] = Fraction(col[i])
    b = [Fraction(x) for x in num]
    for col in range(h):
        p = next(r for r in range(col, h) if M[r][col] != 0)
        M[col], M[p] = M[p], M[col]; b[col], b[p] = b[p], b[col]
        inv = 1/M[col][col]
        M[col] = [x*inv for x in M[col]]; b[col] *= inv
        for r in range(h):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f*y for x, y in zip(M[r], M[col])]
                b[r] -= f*b[col]
    if not all(x.denominator == 1 for x in b): return None
    return [int(x) for x in b]

for h in (8, 16, 32):
    S = [x for x in range(h) if x not in (0, h//2)]
    e3 = [0]*h
    for T in combinations(S, 3):
        s = sum(T); sgn = 1; p = s
        while p >= h: p -= h; sgn = -sgn
        e3[p] += sgn
    def mono(a):
        v = [0]*h; p = a % (2*h); s = 1
        while p >= h: p -= h; s = -s
        v[p] = s; return v
    one = mono(0)
    s1 = [a-b for a,b in zip(one, mono(1))]; s2 = [a-b for a,b in zip(one, mono(2))]; s3 = [a-b for a,b in zip(one, mono(3))]
    i_el = mono(h//2)
    onepz  = [a+b for a,b in zip(one, mono(1))]
    onepz2 = [a+b for a,b in zip(one, mono(2))]
    onepi  = [a+b for a,b in zip(one, i_el)]
    # single fraction: E = [ (1+z)(1+z^2) s1 - (1+i) s2 s3 + i s1 s2 s3 ] / (s1^2 s2 s3)
    s2s3 = mul(s2, s3, h)
    num = [a - b + c for a, b, c in zip(mul(mul(onepz, onepz2, h), s1, h), mul(onepi, s2s3, h), mul(i_el, mul(s1, s2s3, h), h))]
    den = mul(mul(s1, s1, h), s2s3, h)
    E = solve_div(den, num, h)
    ok = E is not None and all(x == 2*y for x, y in zip(e3, E))
    if E:
        V = (E[0] + E[h//2]) % 2
        Valt = (E[h//4] + E[3*h//4]) % 2
        print(f"h={h}: e3(S) = 2E: {ok}; value at class 0 (=3c): {V}; at class h/4: {Valt}")
    # pieces of 8E at the pair {0, h/2} exactly (to guide the symbolic proof)
    L1 = [1]*h
    L2 = [0]*h
    for y in range(h//2): L2[(2*y) % h] += 1  # no wrap: 2y < h
    L3 = [0]*h
    for y in range(h):
        p = (3*y); s = 1
        while p >= h: p -= h; s = -s
        L3[p] += s
    P1 = mul(mul(onepz, onepz2, h), mul(mul(L1, L2, h), L3, h), h)
    P2 = mul([2*x for x in onepi], mul(L1, L1, h), h)
    P3 = mul([4*x for x in i_el], L1, h)
    for name, P in (("(1+z)(1+z^2)L1L2L3", P1), ("2(1+i)L1^2", P2), ("4i L1", P3)):
        print(f"   {name}: pair-coeff at (0, h/2) = ({P[0]}, {P[h//2]}), sum mod 16 = {(P[0]+P[h//2]) % 16}")
