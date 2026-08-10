#!/usr/bin/env python3
"""
TASK 3 -- numerical check of ORCH_the_descent.md sec.1-2 at toy scale.

Scale map:  prize   n=2^20, k=2^19, u=256 labels, h=4096 fibre  ->  RS[mu_256,128], 4096-fold
            toy     n=16,   k=8,    u=4   labels, h=4   fibre   ->  RS[mu_4,2],     4-fold
over F_17 (mu_16 = F_17^*).

(1) DESCENT:  e in C  <=>  for every frequency t < h, v_t := (zeta^{-i t} ehat_i(t))_{i<u}
    lies in C' = RS[mu_u, u/2].
(2) INFORMATION-SET LEMMA: no nonzero codeword vanishes on u/2 full cosets.
(3) CONSTRUCTION MEMBERSHIP: at the staircase radius d = n/2 - n/u, are the low-weight elements of
    the staircase coset exactly the e_J whose extra zeros form one more full coset?
Agent's work.  Not vouched by the orchestrator."""
import sys, itertools
import numpy as np
sys.path.insert(0, "/home/user/proxigap/experiments")
from brute_lambda import gf_tables, mu_n, interp_matrices, coset_wd_batch, run_structured

q = 17
ADD, MUL, NEG, INV, prim = gf_tables(q)


def pw(a, e):
    r = 1
    for _ in range(e):
        r = MUL[r, a]
    return int(r)


def evalpoly(coeffs, x):
    r, p = 0, 1
    for c in coeffs:
        r = ADD[r, MUL[c, p]]
        p = MUL[p, x]
    return int(r)


def main():
    n, k = 16, 8
    u, h = 4, 4                       # u labels, h fibre size, n = u*h, k = (u/2)*h
    pts = mu_n(q, n, MUL, prim)       # pts[j] = zeta^j
    zeta = pts[1]
    omega = pw(zeta, h)               # primitive h-th root  (h = 4 here, zeta^4 has order 4)
    mu_u_pts = [pw(omega, i) for i in range(u)]   # = mu_4? careful: labels y_i = zeta^{h i}
    ylab = [pw(zeta, h * i) for i in range(u)]
    print(f"pts(mu_16)={pts}\nzeta={zeta} omega=zeta^{h}={omega}  labels y_i={ylab}")
    # cosets C_i = { zeta^{i + u s} : s < h }
    cosets = [[(i + u * s) for s in range(h)] for i in range(u)]
    print("cosets (index into pts):", cosets)

    # C' = RS[mu_u, u/2] on the label points ylab
    Cp = set()
    for m in itertools.product(range(q), repeat=u // 2):
        Cp.add(tuple(evalpoly(m, y) for y in ylab))
    print(f"|C'| = {len(Cp)} (expect q^(u/2) = {q**(u//2)})")

    # inverse DFT of length h over F_q with root omega_h = zeta^{u} (order h)
    wh = pw(zeta, u)
    # e|C_i (s) = sum_t wh^{s t} * a_t   =>  a_t = h^{-1} sum_s wh^{-s t} e_s
    hinv = INV[h % q]
    wnegs = [[pw(INV[wh], (s * t) % h) for t in range(h)] for s in range(h)]

    def _sum(lst):
        r = 0
        for x in lst:
            r = ADD[r, x]
        return int(r)

    def dft_block(vals):
        return [int(MUL[hinv, _sum([MUL[wnegs[s][t], vals[s]] for s in range(h)])])
                for t in range(h)]

    def descent_vecs(e):
        """returns the u-length vectors v_t, t<h."""
        v = [[0] * u for _ in range(h)]
        for i in range(u):
            vals = [e[cosets[i][s]] for s in range(h)]
            a = dft_block(vals)
            for t in range(h):
                v[t][i] = int(MUL[pw(INV[zeta], (i * t) % n), a[t]])
        return [tuple(x) for x in v]

    # ---- (1) descent equivalence
    rng = np.random.default_rng(1)
    Vand = [[pw(x, j) for j in range(k)] for x in pts]
    def codeword(m):
        return [ _sum([MUL[m[j], Vand[i][j]] for j in range(k)]) for i in range(n) ]

    okc = okn = 0
    for _ in range(300):
        m = [int(x) for x in rng.integers(0, q, size=k)]
        c = codeword(m)
        if all(vt in Cp for vt in descent_vecs(c)):
            okc += 1
    for _ in range(300):
        e = [int(x) for x in rng.integers(0, q, size=n)]
        inC = all(vt in Cp for vt in descent_vecs(e))
        okn += (1 if inC == is_codeword(e, pts, k) else 0)
    # near-codewords: perturb one coordinate of a codeword (never in C, min distance n-k+1=9)
    okp = 0
    for _ in range(300):
        m = [int(x) for x in rng.integers(0, q, size=k)]
        c = codeword(m)
        i = int(rng.integers(0, n)); dlt = int(rng.integers(1, q))
        c[i] = int(ADD[c[i], dlt])
        if not all(vt in Cp for vt in descent_vecs(c)):
            okp += 1
    print(f"(1) DESCENT: codewords with all v_t in C': {okc}/300   "
          f"random words where 'all v_t in C'' agrees with 'e in C': {okn}/300   "
          f"distance-1 perturbations correctly REJECTED: {okp}/300")

    # ---- (2) information-set lemma: nonzero codeword vanishing on u/2 full cosets?
    bad = 0
    for J in itertools.combinations(range(u), u // 2):
        Z = [i for j in J for i in cosets[j]]
        # solve for degree<k poly vanishing on Z (|Z| = k)
        M = [[pw(pts[i], j) for j in range(k)] for i in Z]
        if nullity(M) > 0:
            bad += 1
    print(f"(2) INFORMATION-SET LEMMA: {u//2}-subsets of cosets carrying a nonzero codeword "
          f"that vanishes on them: {bad} / {len(list(itertools.combinations(range(u), u//2)))}"
          f"   (lemma predicts 0)")

    # ---- (3) construction membership at u=8 (h=2, d = 6) and u=16 (h=1, d=7)
    for uu in (8, 16):
        hh = n // uu
        st = [s for s in run_structured(n, k, q, verbose=False) if s["u"] == uu]
        if not st:
            continue
        s = st[0]
        f = s["f"]; d = s["d"]
        cos = [[(i + uu * t) for t in range(hh)] for i in range(uu)]
        # enumerate all coset elements of weight <= d by the k-subset method, exactly
        SUBS, L = interp_matrices(pts, k, ADD, MUL, NEG, INV)
        fs = np.array([f], dtype=np.int64)
        FS = fs[:, SUBS]
        acc = np.zeros((1, SUBS.shape[0], n), dtype=np.int64)
        for j in range(k):
            acc = ADD[acc, MUL[FS[:, :, j][:, :, None], L[None, :, j, :]]]
        dist = (acc != fs[:, None, :]).sum(axis=2)[0]
        seen = {}
        for si in range(SUBS.shape[0]):
            if dist[si] <= d:
                e = tuple(int(ADD[f[x], NEG[acc[0, si, x]]]) for x in range(n))
                seen[e] = dist[si]
        fullcoset = 0
        for e in seen:
            zs = set(x for x in range(n) if e[x] == 0)
            if all((set(c) <= zs) or (set(c) & zs == set()) for c in cos):
                fullcoset += 1
        print(f"(3) u={uu} h={hh} d={d}: |{{e in f+C : wt(e) <= d}}| = {len(seen)};  "
              f"of these, zero-set is a union of full mu_{hh}-cosets for {fullcoset};  "
              f"staircase DP count = {s['subset_count']}")


def nullity(M):
    """rank deficiency of an len(M) x k matrix over F_q."""
    A = [row[:] for row in M]
    rows, cols = len(A), len(A[0])
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = INV[A[r][c]]
        A[r] = [int(MUL[iv, x]) for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                fq = A[i][c]
                A[i] = [int(ADD[A[i][j], NEG[MUL[fq, A[r][j]]]]) for j in range(cols)]
        r += 1
    return cols - r


def is_codeword(e, pts, k):
    """e in RS[pts,k] iff the degree<k interpolant through the first k points reproduces e."""
    n = len(pts)
    M = [[pw(pts[i], j) for j in range(k)] + [e[i]] for i in range(k)]
    # gaussian solve for the k coefficients
    A = [row[:] for row in M]
    for c in range(k):
        p = next(i for i in range(c, k) if A[i][c] != 0)
        A[c], A[p] = A[p], A[c]
        iv = INV[A[c][c]]
        A[c] = [int(MUL[iv, x]) for x in A[c]]
        for i in range(k):
            if i != c and A[i][c] != 0:
                fq = A[i][c]
                A[i] = [int(ADD[A[i][j], NEG[MUL[fq, A[c][j]]]]) for j in range(k + 1)]
    coef = [A[i][k] for i in range(k)]
    return all(evalpoly(coef, pts[i]) == e[i] for i in range(n))


if __name__ == "__main__":
    main()
