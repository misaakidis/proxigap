# Complement class S = Z/h \ {c, c+h/2}: verify the kernel law rho = 3c (mod h/4),
# read the certificate VALUE for both admissible classes, verify the second-digit formula,
# and check the closed form e3 = 2E at c = 0.
from itertools import combinations
from fractions import Fraction

def build(h, c):
    S = sorted(x for x in range(h) if x not in (c, (c + h//2) % h))
    m = len(S)
    Nr = [0]*h; Kr = [0]*h; deg = [[0]*m for _ in range(h)]; wrapodd = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1; Kr[r] += (cs//h) & 1
        if (cs//h) & 1: wrapodd[r] += 1
        for i in T: deg[r][i] += 1
    return S, m, Nr, Kr, deg, wrapodd

def test_class(h, c, rho):
    S, m, Nr, Kr, deg, wo = build(h, c)
    R = [r for r in range(h) if (r - rho) % (h//2) == 0]
    vec = [0]*m; val = 0; halved = 0
    for r in R:
        vec = [x ^ (d & 1) for x, d in zip(vec, deg[r])]
        val ^= ((Nr[r]//2) + Kr[r]) & 1
        halved += (Nr[r] - 2*wo[r])  # delta_r
    kernel = all(x == 0 for x in vec)
    sd = (halved // 2) % 2  # second-digit formula value
    return kernel, val, sd

for h in (16, 32, 64):
    print(f"== h={h} ==")
    for c in (0, 1, 2, 3):
        rows = []
        for rho in range(h//2):
            k, v, sd = test_class(h, c, rho)
            if k: rows.append((rho, v, sd, (rho - 3*c) % (h//4) == 0))
        print(f"  c={c}: kernel classes (rho, value, second-digit, matches 3c mod h/4): {rows}")

# closed form check at c=0: e3(S) coefficients == 2E with E = (1+z)(1+z^2)/(s1 s2 s3) - (1+i)/s1^2 + i/s1
# compute in Z[zeta_n] as vectors length h (zeta^h = -1) with exact division via Fraction solve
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
    # solve den * v = num exactly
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
    assert all(x.denominator == 1 for x in b)
    return [int(x) for x in b]

for h in (8, 16):
    n = 2*h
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
    one = mono(0); z = mono(1)
    s1 = [a-b for a,b in zip(one, mono(1))]; s2 = [a-b for a,b in zip(one, mono(2))]; s3 = [a-b for a,b in zip(one, mono(3))]
    i_el = mono(h//2)
    num1 = mul([a+b for a,b in zip(one, mono(1))], [a+b for a,b in zip(one, mono(2))], h)
    A = solve_div(mul(mul(s1,s2,h),s3,h), num1, h)
    B = solve_div(mul(s1,s1,h), [a+b for a,b in zip(one, i_el)], h)
    C = solve_div(s1, i_el, h)
    E = [a - b + cc for a,b,cc in zip(A,B,C)]
    ok = all(x == 2*y for x,y in zip(e3, E))
    print(f"h={h}: closed form e3(S) = 2E: {ok}")
