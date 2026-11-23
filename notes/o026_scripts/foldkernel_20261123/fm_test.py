"""Fold-multiplicity test at the horizon: N = 16, k = 12, D = 4, e = 2, p = 97 (smooth domain from lines.c).

For each dumped line (rich: 9-10 bad points; baseline: sampled), count the involutions sigma of D_16 (rotation x -> -x and
the 16 reflections x -> eta/x) whose chord surface S_sigma = union of chords [nu(x), nu(sigma x)] contains the line.
A point P lies on a sigma-chord iff the line (P, sigma P) meets the cubic nu(x) = (1, x, x^2, x^3): all 3x3 minors of
[P; sigma P; nu(x)] share a root in x (gcd test over F_97). A line lies in S_sigma iff 4 of its points do (degree bound).
"""
import re, sys, random, itertools
from collections import Counter

p = 97
L16 = [1, 8, 64, 27, 22, 79, 50, 12, 96, 89, 33, 70, 75, 18, 47, 85]
N, K, D = 16, 12, 4


def inv(a): return pow(a % p, p - 2, p)


def parity_lines():
    G = [[pow(x, i, p) for x in L16] for i in range(K)]
    piv = []; r = 0; isp = [0] * N
    for c in range(N):
        if r == K: break
        s = next((i for i in range(r, K) if G[i][c] % p), None)
        if s is None: continue
        G[r], G[s] = G[s], G[r]
        iv = inv(G[r][c]); G[r] = [v * iv % p for v in G[r]]
        for i in range(K):
            if i != r and G[i][c]:
                f = G[i][c]; G[i] = [(a - f * b) % p for a, b in zip(G[i], G[r])]
        piv.append(c); isp[c] = 1; r += 1
    H = []
    for f in range(N):
        if isp[f]: continue
        row = [0] * N; row[f] = 1
        for i in range(K): row[piv[i]] = (-G[i][f]) % p
        H.append(row)
    return H


def solve(A, B):
    """X with A X = B (A square invertible) mod p."""
    n = len(A); M = [A[i][:] + B[i][:] for i in range(n)]
    for c in range(n):
        s = next(i for i in range(c, n) if M[i][c] % p)
        M[c], M[s] = M[s], M[c]
        iv = inv(M[c][c]); M[c] = [v * iv % p for v in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return [row[n:] for row in M]


Hl = parity_lines()
Hw = [[pow(x, j, p) for x in L16] for j in range(1, D + 1)]
cols = [0, 1, 2, 3]
# Hl[:, cols] = T Hw[:, cols]  =>  T^T = solve(Hw[:,cols]^T, Hl[:,cols]^T)
A = [[Hw[r][c] for r in range(D)] for c in cols]
B = [[Hl[r][c] for r in range(D)] for c in cols]
Tt = solve(A, B)
T = [[Tt[j][i] for j in range(D)] for i in range(D)]
for c in range(N):  # verify Hl = T Hw on all columns
    for i in range(D):
        assert sum(T[i][j] * Hw[j][c] for j in range(D)) % p == Hl[i][c]
Tinv = solve(T, [[1 if i == j else 0 for j in range(D)] for i in range(D)])


def to_window(v):
    return [sum(Tinv[i][j] * v[j] for j in range(D)) % p for i in range(D)]


def pmul(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] = (o[i + j] + x * y) % p
    return o


def pgcd(a, b):
    def trim(f):
        while f and f[-1] % p == 0: f = f[:-1]
        return f
    a, b = trim(a[:]), trim(b[:])
    while b:
        while len(a) >= len(b) and a:
            f = a[-1] * inv(b[-1]) % p; sh = len(a) - len(b)
            a = trim([(a[i] - f * (b[i - sh] if i >= sh else 0)) % p for i in range(len(a))])
        a, b = b, a
    return a


def on_chord(P, sigma):
    Q = sigma(P)
    # minors of [P; Q; (1,x,x^2,x^3)] as polynomials in x: choose 3 columns among 4
    polys = []
    for cs in itertools.combinations(range(4), 3):
        # det [[P_c],[Q_c],[x^c]] = sum over c in cs of cofactor * x^c
        poly = [0] * 4
        for t, c in enumerate(cs):
            o = [cc for cc in cs if cc != c]
            cof = (P[o[0]] * Q[o[1]] - P[o[1]] * Q[o[0]]) % p
            sign = 1 if t % 2 == 0 else -1
            poly[c] = (poly[c] + sign * cof) % p
        polys.append(poly)
    if all(all(v == 0 for v in q) for q in polys):
        return True  # P fixed or degenerate
    g = polys[0]
    for q in polys[1:]:
        g = pgcd(g, q) if any(q) else g
    return len(g) >= 2


def sigma_rot(P):
    return [P[0], (-P[1]) % p, P[2], (-P[3]) % p]


def sigma_ref(eta):
    return lambda P: [pow(eta, i, p) * P[3 - i] % p for i in range(4)]


INVOLUTIONS = [('rot', sigma_rot)] + [(f'ref{e}', sigma_ref(e)) for e in L16]


def line_in_surface(a, b, sigma):
    for t in (0, 1, 2, 5, 11):
        P = [(x + t * y) % p for x, y in zip(a, b)]
        if not on_chord(P, sigma):
            return False
    return True


rows = []
for line in open(sys.argv[1]):
    if not line.startswith('LINE') or 'pts=' not in line or not line.rstrip().endswith(';'):
        continue
    bad = int(re.search(r'bad=(\d+)', line).group(1))
    a = [int(x) for x in re.search(r'a=([\d,]+)', line).group(1).strip(',').split(',')]
    b = [int(x) for x in re.search(r'b=([\d,]+)', line).group(1).strip(',').split(',')]
    aw, bw = to_window(a), to_window(b)
    folds = [name for name, s in INVOLUTIONS if line_in_surface(aw, bw, s)]
    rows.append((bad, folds))
for name, sel in (('rich (>=9)', [r for r in rows if r[0] >= 9]), ('baseline (3..5)', [r for r in rows if r[0] < 9])):
    cnt = Counter(len(f) for _, f in sel)
    kinds = Counter(tuple(sorted('rot' if x == 'rot' else 'ref' for x in f)) for _, f in sel)
    print(f"{name}: lines={len(sel)} #fold-surfaces containing the line: {dict(sorted(cnt.items()))}")
    print(f"   kinds: {dict(kinds)}")
mx = max(len(f) for _, f in rows)
print("max folds carried by any line:", mx, [(b, f) for b, f in rows if len(f) == mx][:3])
