#!/usr/bin/env python3
"""
TASK 2: exact verification of the WINDOW IDENTITY (ORCH_the_square_root_point.md sec 1)

    q^g * N_d(f) = C(n,d) + sum_{j=k+1}^{n-d} C(n-j,d) * S_j(f),      g = n-k-d
    N_d(f) = sum_{e in f+C, wt(e)<=d} C(n-wt(e), d-wt(e))
    S_j(f) = sum_{y in C^perp, wt(y)=j} chi(y.f),   chi(a) = exp(2 pi i Tr(a)/p)

DUAL CODE, explicitly.  C = {(P(x))_{x in mu_n} : deg P < k}.  y in C^perp iff
sum_i y_i x_i^j = 0 for j=0..k-1.  With x_i = h^i and sum_i h^{im} = n*1[n|m], the monomial
y_i = x_i^a works iff n does not divide a+j for any j in [0,k-1], i.e. a in {1,...,n-k}.  So

    C^perp = { (x * R(x))_{x in mu_n} : deg R < n-k }        [dimension n-k, d_min = k+1]

and the codewords of C^perp supported inside a j-set T are exactly
    y_i = x_i * M_T(x_i) * S(x_i),   M_T(X) = prod_{i not in T}(X - x_i),  deg S < j-k.

EXACTNESS: every character sum is carried as an integer vector v over Z[zeta_p]
(v[a] = number of terms with Tr = a).  Two such are equal iff their difference is a
CONSTANT vector (the only Z-relation among 1,zeta,...,zeta^{p-1} is sum = 0).
No floating point enters the verification.

Agent's work.  NOT vouched by the orchestrator.
"""
import sys, itertools, json, argparse
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from symmetry_lib import Ctx, mds_dual_A
from brute_lambda import coset_wd_batch


# ------------------------------------------------------------------ Z[zeta_p] as count vectors
def cvec(p):
    return np.zeros(p, dtype=object)


def is_rational_int(v, m, p):
    """v (length p, integer coeffs of 1,zeta,...,zeta^{p-1}) equals the rational integer m?"""
    w = v.copy()
    w[0] -= m
    return len(set(int(x) for x in w)) == 1


# ------------------------------------------------------------------ dual code machinery
def dual_all(ctx):
    """Enumerate the WHOLE of C^perp (size q^{n-k}); returns (Y, wt) with Y (q^{n-k}, n)."""
    n, k, q = ctx.n, ctx.k, ctx.q
    ADD, MUL = ctx.ADD, ctx.MUL
    r = n - k
    # basis: y^{(a)}_i = x_i^{a+1}, a = 0..r-1
    Bas = np.zeros((r, n), dtype=np.int64)
    for a in range(r):
        for i, x in enumerate(ctx.pts):
            v = 1
            for _ in range(a + 1):
                v = MUL[v, x]
            Bas[a, i] = v
    coef = np.array(list(itertools.product(range(q), repeat=r)), dtype=np.int64)
    Y = np.zeros((len(coef), n), dtype=np.int64)
    for a in range(r):
        Y = ADD[Y, MUL[coef[:, a][:, None], Bas[None, a, :]]]
    return Y, (Y != 0).sum(axis=1)


def dual_shell(ctx, j):
    """Enumerate all y in C^perp of weight EXACTLY j, via shortened MDS codes.  Generator."""
    n, k, q = ctx.n, ctx.k, ctx.q
    ADD, MUL, NEG = ctx.ADD, ctx.MUL, ctx.NEG
    if j < k + 1 or j > n:
        return
    P = ctx.P
    dim = j - k
    for T in itertools.combinations(range(n), j):
        Tc = [i for i in range(n) if i not in T]
        # M_T(x_i) for i in T
        MT = np.ones(len(T), dtype=np.int64)
        for t in Tc:
            MT = MUL[MT, ADD[P[list(T)], NEG[P[t]]]]
        base = MUL[P[list(T)], MT]                      # x * M_T(x) on T
        # S ranges over polys of degree < dim; evaluate on T
        V = np.zeros((len(T), dim), dtype=np.int64)
        for a, i in enumerate(T):
            v = 1
            for b in range(dim):
                V[a, b] = v
                v = MUL[v, P[i]]
        coef = np.array(list(itertools.product(range(q), repeat=dim)), dtype=np.int64)
        S = np.zeros((len(coef), len(T)), dtype=np.int64)
        for b in range(dim):
            S = ADD[S, MUL[coef[:, b][:, None], V[None, :, b]]]
        YT = MUL[base[None, :], S]
        keep = np.all(YT != 0, axis=1)
        Yfull = np.zeros((int(keep.sum()), n), dtype=np.int64)
        Yfull[:, list(T)] = YT[keep]
        yield Yfull


def Sj_from(ctx, Yblocks, f):
    """count vector of sum chi(y.f) over the given dual codewords."""
    p = ctx.p
    out = cvec(p)
    f = np.asarray(f, dtype=np.int64)
    for Y in Yblocks:
        if len(Y) == 0:
            continue
        acc = np.zeros(len(Y), dtype=np.int64)
        for i in range(ctx.n):
            acc = ctx.ADD[acc, ctx.MUL[Y[:, i], f[i]]]
        tr = ctx.tr[acc]
        bc = np.bincount(tr, minlength=p)
        for a in range(p):
            out[a] += int(bc[a])
    return out


def Nd(ctx, f, d):
    """N_d(f) = sum_{e in coset, wt(e)<=d} C(n-wt(e), d-wt(e)).  Exact via B_w, w<=d<=n-k."""
    B = coset_wd_batch(np.asarray(f, dtype=np.int64)[None, :], ctx.SUBS, ctx.L,
                       ctx.ADD, ctx.MUL, ctx.n, ctx.k)[0]
    return sum(int(B[w]) * comb(ctx.n - w, d - w) for w in range(d + 1)), B


def check(ctx, f, d, shells_cache=None, verbose=True):
    n, k, q, p = ctx.n, ctx.k, ctx.q, ctx.p
    g = n - k - d
    Ndv, B = Nd(ctx, f, d)
    lhs = (q ** g) * Ndv
    rhs = cvec(p)
    rhs[0] += comb(n, d)                                  # j = 0 term
    per_j = {}
    for j in range(k + 1, n - d + 1):
        Sj = shells_cache[j] if shells_cache and j in shells_cache else \
            Sj_from(ctx, dual_shell(ctx, j), f)
        per_j[j] = [int(x) for x in Sj]
        rhs = rhs + comb(n - j, d) * Sj
    ok = is_rational_int(rhs, lhs, p)
    if verbose:
        print(f"   d={d} g={g}: N_d={Ndv}  q^g*N_d={lhs}  shells={list(range(k+1,n-d+1))} "
              f"({n-d-k} = g? {n-d-k==g})  IDENTITY_EXACT={ok}", flush=True)
    return dict(d=d, g=g, N_d=Ndv, lhs=lhs, ok=bool(ok), shells=list(range(k + 1, n - d + 1)),
                n_shells=n - d - k, S_j=per_j,
                j0_term=comb(n, d), j0_over_qg=comb(n, d) / q ** g if g >= 0 else None,
                B=[int(x) for x in B])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", type=str, default="8,4,9")
    ap.add_argument("--ds", type=str, default="")
    ap.add_argument("--nf", type=int, default=8)
    ap.add_argument("--fs", type=str, default="")
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    n, k, q = [int(x) for x in a.cell.split(",")]
    ctx = Ctx(n, k, q)
    ds = [int(x) for x in a.ds.split(",")] if a.ds else list(range(0, n - k + 1))
    # words to test: maximisers (supplied) + zero + random
    words = []
    if a.fs:
        words += [ [int(t) for t in w.split(",")] for w in a.fs.split(";") ]
    words.append([0] * n)
    rng = np.random.default_rng(7)
    while len(words) < a.nf:
        words.append([0] * k + [int(x) for x in rng.integers(0, q, size=n - k)])
    res = []
    for wi, f in enumerate(words):
        print(f"# f[{wi}] = {f}", flush=True)
        cache = {}
        entries = []
        for d in ds:
            if n - k - d < 0:
                continue
            for j in range(k + 1, n - d + 1):
                if j not in cache:
                    cache[j] = Sj_from(ctx, dual_shell(ctx, j), f)
            entries.append(check(ctx, f, d, shells_cache=cache))
        res.append(dict(f=f, entries=entries,
                        A_dual={j: mds_dual_A(n, k, q, j) for j in range(k + 1, n + 1)}))
    allok = all(e["ok"] for r in res for e in r["entries"])
    print(f"ALL WINDOW IDENTITIES EXACT: {allok}   ({sum(len(r['entries']) for r in res)} checks)")
    if a.out:
        json.dump(res, open(a.out, "w"), indent=1)
