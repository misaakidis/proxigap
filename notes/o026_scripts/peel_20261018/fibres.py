"""scratch: the 58-base (here m-2) fibre description. Labels mu_L in F_p, pair parts of size m, ambient F[Y]_{<=m+1}.
For a base C of size m-2, V_C = {g in F[Y]_{<=3} : phi_i(L_C g) = 0} (dim 2 without captures); C + {s,s'} is pierced iff s, s'
lie in one fibre of the cubic pencil V_C; full fibres = 3-subsets T of free labels with L_T in V_C."""
import random, itertools, sys
p = (1 << 61) - 1  # 2^61-1 is prime; need p = 1 mod L
def find_prime(L, bits=61, seed=0):
    from sympy import isprime
    q = (1 << bits) // L * L + 1
    while not isprime(q): q += L
    return q
L, m = 32, 14
p = find_prime(4 * L)
g = 2
while True:
    z = pow(g, (p - 1) // (4 * L), p)
    if pow(z, 2 * L, p) != 1: break
    g += 1
zeta4L = z
zeta = pow(z, 4, p)  # primitive L-th root
labels = [pow(zeta, a, p) for a in range(L)]
K = m + 1  # ambient degree bound
def polmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return r
def loc(S):
    r = [1]
    for s in S: r = polmul(r, [(-s) % p, 1])
    return r
def apply(phi, f):  # phi: list of length K+1 (coefficient functional), f poly deg <= K
    return sum(phi[j] * c for j, c in enumerate(f)) % p
def ev(x):
    return [pow(x, j, p) for j in range(K + 1)]
def ev_inf():
    return [0] * K + [1]
def comb(a, b, ca=1, cb=1):
    return [(ca * x + cb * y) % p for x, y in zip(a, b)]
def det2(a, b, c, d): return (a * d - b * c) % p
def pierced(Pi, S):
    LS = loc(S); YLS = [0] + LS
    return det2(apply(Pi[0], LS), apply(Pi[0], YLS), apply(Pi[1], LS), apply(Pi[1], YLS)) == 0
def kernel_2x4(A):
    # A: 2x4 matrix over F_p; return basis of kernel (list of 4-vectors)
    import sympy
    M = sympy.Matrix(A)
    # do Gaussian elimination mod p manually
    rows = [list(r) for r in A]
    piv = []
    r = 0
    for c in range(4):
        pr = next((i for i in range(r, 2) if rows[i][c] % p), None)
        if pr is None: continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(2):
            if i != r and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
        if r == 2: break
    free = [c for c in range(4) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * 4; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-rows[i][fc]) % p
        basis.append(v)
    return basis
def peval(f, x):
    r = 0
    for c in reversed(f): r = (r * x + c) % p
    return r
def check(Pi, name, nbases=60, rng=random.Random(1)):
    agree = tot = 0; fullfib = []
    for _ in range(nbases):
        C = rng.sample(labels, m - 2)
        LC = loc(C)
        A = [[apply(phi, [0] * j + LC) for j in range(4)] for phi in Pi]
        B = kernel_2x4(A)
        free = [x for x in labels if x not in C]
        if len(B) != 2:
            continue
        g1, g2 = B
        for s, t in itertools.combinations(free, 2):
            same = det2(peval(g1, s), peval(g2, s), peval(g1, t), peval(g2, t)) == 0
            pr = pierced(Pi, C + [s, t])
            agree += same == pr; tot += 1
        nf = 0
        for T in itertools.combinations(free, 3):
            LT = loc(T)
            # LT in span(g1, g2)?
            M3 = [g1, g2, LT]
            # rank <= 2: all 3x3 minors of 3x4 vanish
            ok = True
            for cols in itertools.combinations(range(4), 3):
                a = [[M3[i][c] for c in cols] for i in range(3)]
                d = (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])) % p
                if d: ok = False; break
            nf += ok
        fullfib.append(nf)
    print(f"{name}: fibre test agrees on {agree}/{tot}; full fibres per base: max {max(fullfib)}, mean {sum(fullfib)/len(fullfib):.3f}")
rng = random.Random(7)
rand = lambda: [rng.randrange(p) for _ in range(K + 1)]
alpha = pow(zeta4L, 3, p)
y_odd = pow(zeta4L, 2 * 5, p)  # odd element of mu_{2L}, a non-label
check([rand(), rand()], "random pencil")
check([comb(ev(0), ev_inf(), 1, alpha), ev(y_odd)], "single-evaluation pencil (ev_0 + a ev_inf, ev_y), y odd in mu_2L")
y3, y4 = labels[3], labels[11]
check([comb(ev(0), ev_inf(), 1, alpha), comb(ev(y3), ev(y4), 1, 5)], "pi-type pencil (ev_0 + a ev_inf, ev_y3 + 5 ev_y4)")
# a pencil forced to contain three full fibres through one base: pick C0 and T1,T2, build V from L_C0*T1, L_C0*T2 ... (only 2 conditions)
