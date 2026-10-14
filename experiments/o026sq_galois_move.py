"""o026sq -- the Galois move on the rigid fold: the two sheets' records E(X), E(-X) are the roots of Z^2 - 2P(X^2) Z + N(X^2) over the
sheet-invariant ring (P = even part, N = norm), the odd part R is the square root of the discriminant, P^2 - N = X^2 R(X^2)^2, so the
content of a dead record is half the content of AM^2 - GM^2; with P = N0 + D_e the middle record satisfies
e_j^2 = [Y^(h/2-1)] (2 Lambda + 2 N0 D_e + D_e^2) - 2 sum_(a<b, a+b=h/2-2) e_(2a+1) e_(2b+1): a quadratic in the even deviations minus one
turn times the pairwise products of the lower odd records (particle-hole partners, so this is the holomorphic twin of the energy identity).  Layer scan of the content-two
sets and the status of content three at conductors 32..256 (mod-8 arithmetic in Z[zeta_2h]).

Claims.
  (1) [P]/[T] the identity e_j^2 = [Y^(h/2-1)](2 Lambda + 2 N0 D_e + D_e^2) - 2 sum_(a<b, a+b=h/2-2) e_(2a+1) e_(2b+1), Lambda = (N0^2 - N)/2,
          exact on random sections at h = 32; dividing by 2: e_j^2/2 = h/4 + sum_m d_2m + sum_(m<m') d_2m d_2m' - sum_(a<b) e_(2a+1) e_(2b+1).
  (2) [T] layers: at h = 16, 32, 64 (every odd layer) and h = 128 (middle), a layer is alive (e_j(V) = 0 mod 2) iff j = 3 mod 4; the
          content-two set {s : XOR_s f_v = digit_1 e_j(V)} is EMPTY at every alive layer except the middle j = h/2 - 1, where for h >= 32
          it is a linear subspace of codimension h/8 + 2 (force ranks 6, 10, 18), dimension 7h/8 - 4 (24, 52, 108); at h = 16 it is empty
          at the middle too (rank 4, content <= 1 everywhere).  So content <= 1 off the middle layer and the whole question is the middle layer.
  (3) [P]/[T] linear certificates: at h = 32 and h = 64 a linear combination of the third-digit coordinates is identically 1 on the kernel
          (exact expansion); at h = 128 (conductor 256) none exists, and none of degree two either: the constant is linearly independent
          of the 56 basis quadrics and their 1540 pairwise products on 3000 kernel samples.  Content three at conductor 256 is OPEN:
          no zero in 3000 samples, no certificate of degree <= 2, and a random model of 56 quadrics on F2^108 would allow 2^52 zeros.
  (4) [T] the quadric space on the kernel has dimension 29 at h = 64 and 56 at h = 128.
Runtime: about 20 s.
"""
import itertools
import random
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def roll_mul(a, e, h):
    e %= 2 * h
    sgn = 1
    if e >= h:
        e -= h
        sgn = -1
    r = np.empty_like(a)
    if e:
        r[e:] = a[:h - e]
        r[:e] = -a[h - e:]
    else:
        r[:] = a
    return (sgn * r) % 8


def records_base(V, h):
    E = [np.zeros(h, dtype=np.int64)]
    E[0][0] = 1
    for v in V:
        new = [row.copy() for row in E] + [np.zeros(h, dtype=np.int64)]
        for q in range(len(E)):
            new[q + 1] = (new[q + 1] + roll_mul(E[q], v, h)) % 8
        E = new
    return E


def solve_affine(M, t):
    hh, n = M.shape
    aug = np.concatenate([M % 2, (t % 2).reshape(-1, 1)], axis=1).astype(np.uint8)
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, hh) if aug[i, c]), None)
        if p is None:
            continue
        aug[[r, p]] = aug[[p, r]]
        for i in range(hh):
            if i != r and aug[i, c]:
                aug[i] ^= aug[r]
        piv.append(c)
        r += 1
    if any(aug[i, n] for i in range(r, hh)):
        return None, None, r
    free = [c for c in range(n) if c not in piv]
    x0 = np.zeros(n, dtype=np.uint8)
    for i, c in enumerate(piv):
        x0[c] = aug[i, n]
    A = np.zeros((n, len(free)), dtype=np.uint8)
    for q, c in enumerate(free):
        A[c, q] = 1
    for i, c in enumerate(piv):
        for q, cc in enumerate(free):
            A[c, q] = aug[i, cc]
    return x0, A, r


def rank_f2(Mat):
    Mx = Mat.copy() % 2
    rk = 0
    rows, cols = Mx.shape
    for c in range(cols):
        nz = np.nonzero(Mx[rk:, c])[0]
        if len(nz) == 0:
            continue
        p = rk + nz[0]
        Mx[[rk, p]] = Mx[[p, rk]]
        r2 = np.nonzero(Mx[:, c])[0]
        r2 = r2[r2 != rk]
        Mx[r2] ^= Mx[rk]
        rk += 1
        if rk == rows:
            break
    return rk


def layer(h, j, E, V, rng, nsamp):
    ej = E[j]
    if (ej & 1).any():
        return dict(alive=False)
    d1 = ((ej >> 1) & 1).astype(np.uint8)
    d2 = ((ej >> 2) & 1).astype(np.uint8)
    Aser = {}
    for u in V:
        a = [E[0]]
        for m in range(1, j):
            a.append((E[m] - roll_mul(a[-1], u, h)) % 8)
        Aser[u] = a
    F = {v: roll_mul(Aser[v][j - 1], v, h) for v in V}
    f = {v: (F[v] & 1).astype(np.uint8) for v in V}
    g = {v: ((F[v] >> 1) & 1).astype(np.uint8) for v in V}
    M = np.array([f[v] for v in V], dtype=np.uint8).T
    x0, A, rank = solve_affine(M, d1)
    if x0 is None:
        return dict(alive=True, rank=rank, empty=True)
    d = A.shape[1]
    K = {}
    for u, v in itertools.combinations(V, 2):
        c = Aser[u][0]
        for m in range(1, j - 1):
            c = (Aser[u][m] - roll_mul(c, v, h)) % 8
        K[(u, v)] = (roll_mul(c, u + v, h) & 1).astype(np.uint8) ^ (f[u] & f[v])

    def Qvals(y):
        x = (x0 + A @ y) % 2
        fl = [v for i, v in enumerate(V) if x[i]]
        Qs = d2.copy()
        for v in fl:
            Qs ^= g[v]
        for u, v in itertools.combinations(fl, 2):
            Qs ^= K[(u, v)]
        return Qs

    R = np.array([Qvals(np.array([rng.randrange(2) for _ in range(d)], dtype=np.uint8)) for _ in range(nsamp)], dtype=np.uint8)
    zeros = int(sum(1 for row in R if not row.any()))
    basis = []
    for m in range(h):
        if rank_f2(R[:, basis + [m]].T) > len(basis):
            basis.append(m)
    ones = np.ones((nsamp, 1), dtype=np.uint8)
    lin_rank = rank_f2(R[:, basis].T.copy())
    lin_with1 = rank_f2(np.concatenate([R[:, basis], ones], axis=1).T.copy())
    linear_cert = lin_with1 == lin_rank
    out = dict(alive=True, rank=rank, dim=d, qdim=len(basis), zeros=zeros, linear_cert=linear_cert)
    if linear_cert:
        # exact expansion of one certificate functional
        Mx = np.concatenate([R[:, basis], ones], axis=1).astype(np.uint8)
        # solve R_basis c = 1
        Aug = np.concatenate([R[:, basis], ones], axis=1).copy()
        nrows, ncols = Aug.shape
        piv, rr = [], 0
        for c in range(ncols - 1):
            p = next((i for i in range(rr, nrows) if Aug[i, c]), None)
            if p is None:
                continue
            Aug[[rr, p]] = Aug[[p, rr]]
            r2 = np.nonzero(Aug[:, c])[0]
            r2 = r2[r2 != rr]
            Aug[r2] ^= Aug[rr]
            piv.append(c)
            rr += 1
        cvec = np.zeros(len(basis), dtype=np.uint8)
        for i, col in enumerate(piv):
            cvec[col] = Aug[i, ncols - 1]
        S = [basis[i] for i in range(len(basis)) if cvec[i]]
        n = len(V)
        idx = {v: i for i, v in enumerate(V)}
        gS = np.array([int(g[v][S].sum() % 2) for v in V], dtype=np.int64)
        x0i, Ai = x0.astype(np.int64), A.astype(np.int64)
        const = (int(d2[S].sum() % 2) + int((gS * x0i).sum())) % 2
        lin = (Ai.T @ gS) % 2
        Kup = np.zeros((n, n), dtype=np.int64)
        for (u, v), kv in K.items():
            Kup[idx[u], idx[v]] = int(kv[S].sum() % 2)
        const = (const + int(x0i @ Kup @ x0i)) % 2
        lin = (lin + Ai.T @ (((Kup + Kup.T) @ x0i) % 2)) % 2
        bil = (Ai.T @ Kup @ Ai) % 2
        lin = (lin + np.diag(bil)) % 2
        up = (bil + bil.T) % 2
        np.fill_diagonal(up, 0)
        out["exact"] = bool(const == 1 and lin.sum() == 0 and up.sum() == 0)
    else:
        cols = [R[:, m] for m in basis] + [R[:, a] & R[:, b] for a, b in itertools.combinations(basis, 2)]
        Mat = np.array(cols, dtype=np.uint8).T
        r0 = rank_f2(Mat.T.copy())
        r1 = rank_f2(np.concatenate([Mat, ones], axis=1).T.copy())
        out["deg2_cert"] = bool(r1 == r0)
    return out


def galois_identity(h, rng):
    C = Cyc(h)
    V = [v for v in range(h) if v not in (0, h // 2)]
    j = h // 2 - 1
    for _ in range(8):
        s = [rng.randrange(2) for _ in V]
        E = [C.mono(0)] + [[0] * h for _ in range(len(V))]
        for v, bb in zip(V, s):
            x = C.mono(v + (h if bb else 0))
            for i in range(len(V), 0, -1):
                E[i] = C.add(E[i], C.mul(x, E[i - 1]))
        # P(Y) = sum e_{2m} Y^m ; N0 = sum_{m<h/2} Y^m ; Lambda = (N0^2 - N)/2 with N = sum_{r<h/2} Y^{2r}
        P = [E[2 * m] for m in range(h // 2)]
        De = [C.sub(P[m], C.mono(0)) for m in range(h // 2)]
        n0 = [1] * (h // 2)
        n02 = [sum(1 for a in range(h // 2) for b in range(h // 2) if a + b == q) for q in range(h - 1)]
        Nn = [1 if q % 2 == 0 and q < h else 0 for q in range(h - 1)]
        lam = [(n02[q] - Nn[q]) // 2 for q in range(h - 1)]
        q = h // 2 - 1
        rhs = C.scal(2 * lam[q], C.mono(0))
        for a in range(h // 2):
            b = q - a
            if 0 <= b < h // 2:
                rhs = C.add(rhs, C.scal(2 * n0[a], De[b]))
                rhs = C.add(rhs, C.mul(De[a], De[b]))
        # minus the odd cross terms 2 sum_{a<b, a+b = h/2-2} e_{2a+1} e_{2b+1}
        for a in range(h // 2 - 1):
            b = h // 2 - 2 - a
            if a < b:
                rhs = C.sub(rhs, C.scal(2, C.mul(E[2 * a + 1], E[2 * b + 1])))
        assert rhs == C.mul(E[j], E[j]), (h, s)  # (1)


def run():
    t0 = time.time()
    rng = random.Random(2026)
    galois_identity(32, rng)
    print(f"(1) e_j^2 = [Y^(h/2-1)](2 Lambda + 2 N0 D_e + D_e^2) - 2 sum e_odd e_odd exact on 8 random sections at h = 32 [t {time.time()-t0:.0f}s]")
    summary = {}
    for h, layers, nsamp in ((16, range(1, 14, 2), 200), (32, range(1, 30, 2), 300), (64, range(1, 62, 2), 600), (128, [63], 3000)):
        V = [v for v in range(h) if v not in (0, h // 2)]
        E = records_base(V, h)
        res = {j: layer(h, j, E, V, rng, nsamp) for j in layers}
        alive = [j for j, r in res.items() if r["alive"]]
        assert all((j % 4 == 3) == (j in alive) for j in layers), (h, alive)  # (2)
        nonempty = [j for j in alive if not res[j].get("empty")]
        assert nonempty == ([] if h == 16 else [h // 2 - 1]), (h, nonempty)  # (2)
        mid = res[h // 2 - 1]
        assert mid["rank"] == h // 8 + 2, (h, mid)  # (2)
        if h == 16:
            continue
        assert mid["dim"] == 7 * h // 8 - 4 and mid["zeros"] == 0, (h, mid)  # (2)
        summary[h] = mid
    assert summary[32]["linear_cert"] and summary[32]["exact"] and summary[64]["linear_cert"] and summary[64]["exact"]  # (3)
    assert not summary[128]["linear_cert"] and not summary[128]["deg2_cert"]  # (3)
    assert summary[64]["qdim"] == 29 and summary[128]["qdim"] == 56  # (4)
    print(f"(2) alive layers are j = 3 mod 4; content-two set empty off the middle layer (and at h = 16 everywhere); middle: rank h/8+2, dim 7h/8-4 for h >= 32")
    print(f"(3)/(4) middle layer: " + "; ".join(f"h={h}: rank {r['rank']}, dim {r['dim']}, quadrics {r['qdim']}, linear certificate {r['linear_cert']}"
          + (f" exact {r['exact']}" if r['linear_cert'] else f", degree-2 certificate {r['deg2_cert']}") for h, r in summary.items()))
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
