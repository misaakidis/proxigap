r"""Lines carrying a family of certificates  <->  failure of a point set on the grid (gamma-line) x (polygon) to impose independent conditions.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 69.    n = 16, N = 8, a = 2, t = 6, p = 1179649.
A line is a pair of functionals (U, W) on P_{<N} (polynomials of degree < N in Y).  (T, gamma) is a certificate iff U + gamma W kills I_T = {g : deg g < N, g|_T = 0}, i.e. iff it is a
measure on T.   For a family F = {(T_i, gamma_i)}, i < r, distinct gamma_i:   Lines(F) = V_F^perp,  V_F = sum_i {(g, gamma_i g) : g in I_{T_i}}  in F^{2N}.
Syzygies {(g_i) : sum g_i = 0, sum gamma_i g_i = 0} = {P(gamma, Y) : deg_gamma <= r-3, deg_Y <= N-1, P = 0 on Z_F},  Z_F = {(gamma_i, x) : x in T_i}   (P = sum_i g_i prod_{j != i}(gamma - gamma_j)).
  D1  h^1 := |Z_F| - rank(evaluation of bidegree (r-3, N-1) at Z_F)  ==  dim Lines(F)          (two-variable residue theorem; families from the mirror line, and random families)
  D2  the fold: if every T_i = pi^{-1}(S_i) then  dim Lines(F) = 2 dim Lines(F'),  F' = {(S_i, gamma_i)} on the folded circle with (n, N, a) -> (n/2, N/2, a/2): even and odd parts (the parity qubit)."""
import sys, random, itertools
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
p = 1179649
def rank(A):
    A = [list(r) for r in A]; rk = 0; rows = len(A); cols = len(A[0]) if A else 0
    for c in range(cols):
        pr = next((i for i in range(rk, rows) if A[i][c] % p), None)
        if pr is None: continue
        A[rk], A[pr] = A[pr], A[rk]; iv = pow(A[rk][c], -1, p); A[rk] = [x * iv % p for x in A[rk]]
        for i in range(rows):
            if i != rk and A[i][c] % p: f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
        if rk == rows: break
    return rk
def locator(pts):
    L = [1]
    for x in pts: L = [((L[j - 1] if j > 0 else 0) - x * (L[j] if j < len(L) else 0)) % p for j in range(len(L) + 1)]
    return L                                                   # coefficients of prod (Y - x), low degree first
def lines_dim(F, pts, N):
    V = []
    for T, g in F:
        L = locator([pts[x] for x in T]); a = N - len(T)
        for i in range(a):
            c = [0] * i + L + [0] * (N - len(L) - i); V.append(c + [g * x % p for x in c])
    return 2 * N - rank(V)
def h1(F, pts, N):
    r = len(F); rows = [[pow(g, m, p) * pow(pts[x], j, p) % p for m in range(r - 2) for j in range(N)] for T, g in F for x in T]
    return len(rows) - rank(rows)
if __name__ == "__main__":
    n, k, a = 16, 8, 2; N = n - k; D = Dom(n, p, k, a); t = D.t; rng = random.Random(8)
    u = [0] * N; w = [0] * N; u[0] = 1; w[1] = 1; w[N - 1] = 1; g, idx, ca = D.cert(u, w, detail=True)
    seen = {}; [seen.setdefault(int(gm), D.Ts[r]) for gm, r in zip(g, idx)]; pool = [(T, gm) for gm, T in seen.items()]
    for r in (4, 8, 12, 20):
        F = rng.sample(pool, r); G = [(tuple(rng.sample(range(n), t)), rng.randrange(1, p)) for _ in range(r)]
        print(f"D1  r={r:2d}: mirror-line family: h1 = {h1(F, D.pts, N)}, dim Lines = {lines_dim(F, D.pts, N)};   random family: h1 = {h1(G, D.pts, N)}, dim Lines = {lines_dim(G, D.pts, N)}   (generic value max(0, 2N - ra) = {max(0, 2 * N - r * a)})")
    u = [0] * N; w = [0] * N; u[0] = 1; w[2] = 1; g, idx, ca = D.cert(u, w, detail=True)
    seen = {}; [seen.setdefault(int(gm), D.Ts[r]) for gm, r in zip(g, idx)]; pool = [(T, gm) for gm, T in seen.items()]
    pts8 = [pow(D.pts[1], 2 * j, p) for j in range(8)]
    for r in (3, 6, 12, 24, 40):
        F = rng.sample(pool, r); Ff = [(tuple(sorted({x % 8 for x in T})), gm) for T, gm in F]
        print(f"D2  r={r:2d}: pullback family on 1 + gamma Y^2:  dim Lines(F) = {lines_dim(F, D.pts, N)}  =  2 x dim Lines(F') = 2 x {lines_dim(Ff, pts8, N // 2)}   (folded: n=8, N=4, a=1)")
