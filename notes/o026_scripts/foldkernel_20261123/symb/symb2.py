"""Symbolic powers of the secant-line arrangement U (e = 2) of nu(x) = (x, ..., x^D), x in L.

dim (I^(m))_d = nullity of the conditions  (d^gamma F)(P) = 0  for all |gamma| = m - 1 and all sample
points P on every secant line (d' + 1 points per line, d' = d - m + 1), i.e. every (m-1)-th derivative of F
vanishes on U  <=>  F vanishes to order m on U (Euler, p > d).
Smooth domain: U is mu_N-stable, so forms split by weight sum_j j*beta_j mod N; nullities are summed.
Exact arithmetic mod p < 2^21 via float64 BLAS in blocks of 1024; rank via a random projection.

usage: python3 symb.py N D kind m d [d ...]      (kind = smooth | randS)
prints one line per (m, d): nullity, plus per-weight nullities for smooth.
"""
import sys, itertools, random, time
import numpy as np

BLK = 1024


def find_prime(N):
    import os
    q = int(os.environ.get('PSTART', (1 << 21) - 1))
    while True:
        if q % N == 1 and all(q % r for r in range(2, int(q ** 0.5) + 1)):
            return q
        q -= 1


def modmat(A, B, p):
    """A @ B mod p, entries in [0, p), exact via float64 blocks."""
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.float64)
    Af = A.astype(np.float64); Bf = B.astype(np.float64)
    for s in range(0, A.shape[1], BLK):
        out += np.fmod(Af[:, s:s + BLK] @ Bf[s:s + BLK], p)
        out = np.fmod(out, p)
    return out.astype(np.int64)


def rank_mod(S, p):
    S = S.copy() % p
    n, m = S.shape
    r = 0
    for c in range(m):
        if r == n:
            break
        nz = np.nonzero(S[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            S[[r, i]] = S[[i, r]]
        inv = pow(int(S[r, c]), p - 2, p)
        S[r, c:] = S[r, c:] * inv % p
        col = S[r + 1:, c].copy()
        nzr = np.nonzero(col)[0]
        if len(nzr):
            rows = r + 1 + nzr
            S[rows, c:] = (S[rows, c:] - (col[nzr, None] * S[r, c:][None, :]) % p) % p
        r += 1
    return r


def monomials(D, d):
    out = []
    def rec(i, left, cur):
        if i == D - 1:
            out.append(cur + [left]); return
        for a in range(left, -1, -1):
            rec(i + 1, left - a, cur + [a])
    rec(0, d, [])
    return np.array(out, dtype=np.int64)


def main():
    N, D = int(sys.argv[1]), int(sys.argv[2]); kind = sys.argv[3]
    m = int(sys.argv[4]); ds = [int(x) for x in sys.argv[5:]]
    p = find_prime(N)
    rng = random.Random(12345)
    nrng = np.random.default_rng(12345)
    if kind == 'smooth':
        # primitive N-th root (N a power of 2): w^(N/2) = -1
        w = None
        for g in range(2, p):
            cand = pow(g, (p - 1) // N, p)
            if pow(cand, N // 2, p) == p - 1:
                w = cand; break
        L = [pow(w, i, p) for i in range(N)]
    else:
        L = random.Random(int(kind[4:]) * 7919 + N).sample(range(2, p), N)
    cols = np.array([[pow(x, j, p) for j in range(1, D + 1)] for x in L], dtype=np.int64)  # N x D
    pairs = list(itertools.combinations(range(N), 2))
    gammas_all = monomials(D, m - 1)
    for d in ds:
        t0 = time.time()
        dp = d - m + 1
        # sample points: d'+1 per line
        pts = []
        for a, b in pairs:
            for t in range(dp):
                pts.append((cols[a] + t * cols[b]) % p)
            pts.append(cols[b])
        pts = np.array(pts, dtype=np.int64)
        # power table pw[v][e] = pts[:, v]^e
        pw = np.ones((D, d + 1, len(pts)), dtype=np.int64)
        for v in range(D):
            for e_ in range(1, d + 1):
                pw[v, e_] = pw[v, e_ - 1] * pts[:, v] % p
        mons = monomials(D, d)
        weights = (mons * np.arange(1, D + 1)).sum(1) % N if kind == 'smooth' else np.zeros(len(mons), int)
        classes = sorted(set(weights.tolist()))
        import os
        if os.environ.get('WEIGHTS'):
            classes = [int(x) for x in os.environ['WEIGHTS'].split(',')]
        total_null = 0; per = []
        for wcls in classes:
            sel = np.nonzero(weights == wcls)[0]
            M = mons[sel]
            ncols = len(sel)
            G_rows = ncols + 24
            S = np.zeros((G_rows, ncols), dtype=np.int64)
            for gm in gammas_all:
                ok = np.all(M >= gm, axis=1)
                if not ok.any():
                    continue
                E = np.where(ok[:, None], M - gm, 0)
                coef = np.ones(ncols, dtype=np.int64)
                for v in range(D):
                    for s_ in range(gm[v]):
                        coef = coef * np.maximum(M[:, v] - s_, 0) % p
                coef = np.where(ok, coef, 0)
                A = np.ones((len(pts), ncols), dtype=np.int64)
                for v in range(D):
                    A = A * pw[v][E[:, v]].T % p
                A = A * coef[None, :] % p
                Gm = nrng.integers(0, p, size=(G_rows, A.shape[0]), dtype=np.int64)
                S = (S + modmat(Gm, A, p)) % p
            r = rank_mod(S, p)
            nul = ncols - r
            if os.environ.get('DUMP') and nul > 0:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../dual')
                from cutout import nullspace_mod as _ns
                Bnull = _ns(S, p)
                np.save(os.environ['DUMP'] + f'_p{p}_d{d}_w{wcls}.npy', Bnull)
                np.save(os.environ['DUMP'] + f'_p{p}_d{d}_w{wcls}_mons.npy', M)
            total_null += nul; per.append(nul)
        extra = f" per_weight={per}" if kind == 'smooth' else ""
        print(f"N={N} D={D} {kind} m={m} d={d} nullity={total_null} p={p} t={time.time()-t0:.1f}s{extra}",
              flush=True)


if __name__ == '__main__':
    main()
