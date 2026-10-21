#!/usr/bin/env python3
"""Within-set coprimality of the window minors, characteristic 0. For a coordinate line (u, w one-hot at syndrome positions p1 < p2)
at (N, t, a), the window matrix of T has rows (+-e_{t-p+j}(T))_{j<a} in Z[zeta_N]; I(T) is the ideal of its 2x2 minors. For T outside Z_0
(some minor nonzero) we compute G(T) = gcd of the norms of the nonzero minors (exact), and for each prime q = 1 mod N dividing G(T) we test
whether some degree-one prime above q contains all minors (evaluation at the N-th roots of unity mod q). q_max(T) = the largest such q.
Output per configuration: sets, |Z_0|, the tail W(P) = #{T : q_max(T) >= P}, against the heuristic |X| P^{-(a-2)} / ((a-2) ln P)."""
import itertools, math, random, sys, json, time
from sympy import factorint

def mul(a, b, H):
    r = [0] * H
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < H: r[k] += x * y
                    else: r[k - H] -= x * y
    return r
def sub(a, b): return [x - y for x, y in zip(a, b)]
def zeta(e, N):
    H = N // 2; e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def esyms(T, N, mmax):
    H = N // 2; E = [[1] + [0] * (H - 1)] + [[0] * H for _ in range(mmax)]
    for x in T:
        z = zeta(x, N)
        for m in range(mmax, 0, -1):
            E[m] = [p + q for p, q in zip(E[m], mul(z, E[m - 1], H))]
    return E
def norm(a, N):
    H = N // 2
    M = []                                    # multiplication-by-a matrix in the power basis
    col = a[:]
    for i in range(H):
        M.append(col[:]); col = mul(col, zeta(1, N), H)
    # Bareiss determinant
    n = H; A = [row[:] for row in M]; prev = 1; sign = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), None)
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]
def evalmod(a, w, q):
    s = 0; pw = 1
    for c in a:
        s = (s + c * pw) % q; pw = pw * w % q
    return s
def roots_of_unity(N, q):
    g = 2
    while True:
        r = pow(g, (q - 1) // N, q)
        if pow(r, N // 2, q) != 1: break
        g += 1
    return [pow(r, i, q) for i in range(1, N, 2)]       # primitive N-th roots: zeta -> r^odd

def analyse(N, t, a, p1, p2, sets):
    rows = []
    z0 = 0; qmax = []
    for T in sets:
        E = esyms(T, N, t)
        def ent(p, j):
            m = t - p + j
            if 0 <= m <= t:
                v = E[m]; return v if (t - m) % 2 == 0 else [-x for x in v]
            return [0] * (N // 2)
        U = [ent(p1, j) for j in range(a)]; W = [ent(p2, j) for j in range(a)]
        if not any(any(x) for x in W): continue
        minors = []
        for j, k in itertools.combinations(range(a), 2):
            d = sub(mul(U[j], W[k], N // 2), mul(U[k], W[j], N // 2))
            if any(d): minors.append(d)
        if not minors: z0 += 1; continue
        G = 0
        for d in minors:
            G = math.gcd(G, abs(norm(d, N)))
            if G == 1: break
        best = 1
        if G > 1:
            while G % 2 == 0: G //= 2
            if G > 1:
                for q in sorted(factorint(G), reverse=True):
                    if q % N != 1: continue
                    if any(all(evalmod(d, w, q) == 0 for d in minors) for w in roots_of_unity(N, q)):
                        best = q; break
        qmax.append(best)
    return z0, qmax

def run(N, t, a, lines, nsamp, seed):
    rnd = random.Random(seed); out = []
    total = math.comb(N, t)
    for (p1, p2) in lines:
        if nsamp is None: sets = list(itertools.combinations(range(N), t))
        else: sets = [tuple(sorted(rnd.sample(range(N), t))) for _ in range(nsamp)]
        t0 = time.time(); z0, qm = analyse(N, t, a, p1, p2, sets); n = len(qm)
        tail = {}
        for e in (4, 6, 8, 10, 12, 14, 16, 20, 24):
            P = 2 ** e; obs = sum(1 for q in qm if q >= P)
            heur = n * P ** (-(a - 2)) / ((a - 2) * math.log(P)) if a > 2 else None
            tail[e] = (obs, None if heur is None else round(heur, 3))
        rec = dict(N=N, t=t, a=a, line=(p1, p2), sets=len(sets), z0=z0, nonzero=n, qmax_top=sorted(qm)[-3:], tail=tail, secs=round(time.time() - t0))
        print(json.dumps(rec)); sys.stdout.flush(); out.append(rec)
    return out

if __name__ == "__main__":
    # N = 16, rate 1/2 (R = 8): all coordinate lines with both rows meeting [0, t]
    for a in (3, 4):
        t = 8 - a; lines = [(p1, p2) for p1, p2 in itertools.combinations(range(8), 2)]
        run(16, t, a, lines, None, 1)
    # N = 32, rate 1/2 (R = 16): a few middle lines, sampled
    for a in (3, 4, 5):
        t = 16 - a; mid = t // 2
        lines = [(mid, mid + 1), (mid, mid + 2), (mid - 1, mid + 2), (mid, mid + 5)]
        run(32, t, a, lines, 3000, a)
