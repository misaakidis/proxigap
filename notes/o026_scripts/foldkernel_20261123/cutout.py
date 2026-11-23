"""Cut-out degree of the secant arrangement U_e for RS[F_p, L, k], D = N - k = 4, e = 2.

U = union of the C(N,2) secant lines span(h_x, h_y) in P^3 (h_x = parity-check column).
For each degree d: dim (I_U)_d, dim (I_U^(2))_d (vanish to order 2 along every line),
and (small p) the base locus Bs_d(F_p) of (I_U)_d versus U(F_p).
usage: python3 cutout.py p N k dmax [smooth|randS] [baselocus]
"""
import sys, itertools, random
import numpy as np


def nullspace_mod(A, p):
    """Basis of {x : A x = 0} over F_p. A: (m, n) int64."""
    A = A.copy() % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        if r == m:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        A[[r, i]] = A[[i, r]]
        A[r] = A[r] * pow(int(A[r, c]), p - 2, p) % p
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in set(piv)]
    B = np.zeros((len(free), n), dtype=np.int64)
    for t, f in enumerate(free):
        B[t, f] = 1
        for i, c in enumerate(piv):
            B[t, c] = (-A[i, f]) % p
    return B


def domain(p, N, kind):
    if kind == 'smooth':
        for g in range(2, p):
            if all(pow(g, (p - 1) // q, p) != 1 for q in range(2, p)
                   if (p - 1) % q == 0 and all(q % r for r in range(2, q))):
                w = pow(g, (p - 1) // N, p)
                return [pow(w, i, p) for i in range(N)]
    s = int(kind[4:])
    return random.Random(s * 7919 + p * N).sample(range(1, p), N)


def parity(p, xs, k):
    N = len(xs)
    G = np.array([[pow(x, i, p) for x in xs] for i in range(k)], dtype=np.int64)
    return nullspace_mod(G, p)  # rows = basis of dual code: D x N


def monomials(D, d):
    return [e for e in itertools.product(range(d + 1), repeat=D) if sum(e) == d]


def eval_monos(pts, mons, p):
    """pts (M, D) -> (M, #mons) values mod p."""
    M = pts.shape[0]
    out = np.ones((M, len(mons)), dtype=np.int64)
    pw = [[np.ones(M, dtype=np.int64)] for _ in range(pts.shape[1])]
    dmax = max(sum(m) for m in mons)
    for i in range(pts.shape[1]):
        for _ in range(dmax):
            pw[i].append(pw[i][-1] * pts[:, i] % p)
    for j, m in enumerate(mons):
        v = np.ones(M, dtype=np.int64)
        for i, a in enumerate(m):
            if a:
                v = v * pw[i][a] % p
        out[:, j] = v
    return out


def deriv_rows(pts, mons, p, i):
    """d/dX_i of each monomial evaluated at pts."""
    M = pts.shape[0]
    out = np.zeros((M, len(mons)), dtype=np.int64)
    for j, m in enumerate(mons):
        if m[i] == 0:
            continue
        mm = list(m); mm[i] -= 1
        v = eval_monos(pts, [tuple(mm)], p)[:, 0]
        out[:, j] = v * m[i] % p
    return out


def main():
    p, N, k, dmax = map(int, sys.argv[1:5])
    kind = sys.argv[5] if len(sys.argv) > 5 else 'smooth'
    want_bs = len(sys.argv) > 6
    xs = domain(p, N, kind)
    H = parity(p, xs, k)
    D = H.shape[0]
    assert D == 4
    cols = H.T  # N x D
    pairs = list(itertools.combinations(range(N), 2))
    res = []
    dmin = int(__import__("os").environ.get("DMIN", "1"))
    for d in range(dmin, dmax + 1):
        mons = monomials(D, d)
        ts = list(range(d + 2))
        pts = np.array([(cols[a] + t * cols[b]) % p for a, b in pairs for t in ts]
                       + [cols[b] for a, b in pairs], dtype=np.int64)
        A1 = eval_monos(pts, mons, p)
        B1 = nullspace_mod(A1, p)
        if __import__("os").environ.get("NO2"):
            B2 = []
        else:
            A2 = np.vstack([A1] + [deriv_rows(pts, mons, p, i) for i in range(D)])
            B2 = nullspace_mod(A2, p)
        line = f"p={p} N={N} k={k} {kind} d={d} dimI={len(B1)} dimI2={len(B2)}"
        if want_bs and len(B1):
            # base locus over F_p: enumerate normalized points of P^3(F_p)
            allp = []
            for i in range(D):
                for rest in itertools.product(range(p), repeat=D - 1 - i):
                    v = [0] * i + [1] + list(rest)
                    allp.append(v)
            P3 = np.array(allp, dtype=np.int64)
            vals = eval_monos(P3, mons, p) @ (B1.T % p) % p if False else None
            E = eval_monos(P3, mons, p)
            V = np.zeros(len(P3), dtype=bool)
            V[:] = True
            for b in B1:
                V &= (E @ b % p) == 0
            # points of U(F_p)
            onU = np.zeros(len(P3), dtype=bool)
            idx = {tuple(v): j for j, v in enumerate(allp)}
            for a, b in pairs:
                for lam, mu in [(1, t) for t in range(p)] + [(0, 1)]:
                    v = (lam * cols[a] + mu * cols[b]) % p
                    nz = np.nonzero(v)[0][0]
                    v = v * pow(int(v[nz]), p - 2, p) % p
                    onU[idx[tuple(int(t) for t in v)]] = True
            extra = int((V & ~onU).sum())
            line += f" |U(F_p)|={int(onU.sum())} |Bs_d|={int(V.sum())} extra={extra}"
        print(line, flush=True)


if __name__ == '__main__':
    main()
