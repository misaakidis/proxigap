#!/usr/bin/env python3
"""
Exact brute-force Lambda for RS[mu_n, k] over F_q.

KEY IDENTITY used (exact, no dedup needed):  for a coset f+C and e <= n-k,
    B_e = H[e] / C(n-e, k),
where H[e] = #{ k-subsets S of [n] : d(f, interp_S(f)) = e }.
(Every codeword at distance e from f agrees with f on n-e >= k positions and is produced by
exactly C(n-e,k) of the k-subsets; and every interpolant agrees on its own subset.)
So enumerating the C(n,k) k-subsets gives the coset weight distribution exactly up to weight n-k,
which covers the whole regime delta <= 1 - rho.

Also: exact enumeration of the whole weight distribution (all w) for tiny (n,k,q).
Also: the staircase/coset construction count over F_q by DP:
    max_c #{ S subset of mu_u, |S| = rho*u + 1, sum_{a in S} a = c }.

Agent's work.  Not vouched by the orchestrator.
"""
import sys, json, itertools, argparse
from math import comb
import numpy as np


# ------------------------------------------------------------------ finite field GF(q)

def gf_tables(q):
    """Return (ADD, MUL, INV, elements-as-index 0..q-1 with 0 = zero, and a primitive element g)."""
    # factor q = p^m
    p, m = None, None
    for pp in range(2, q + 1):
        if q % pp == 0:
            e = 0
            t = q
            while t % pp == 0:
                t //= pp
                e += 1
            if t == 1:
                p, m = pp, e
            break
    assert p is not None and p ** m == q, f"{q} not a prime power"
    if m == 1:
        ADD = (np.arange(q)[:, None] + np.arange(q)[None, :]) % q
        MUL = (np.arange(q)[:, None] * np.arange(q)[None, :]) % q
    else:
        # find monic irreducible poly of degree m over F_p
        def polymulmod(a, b, f):
            r = [0] * (len(a) + len(b) - 1)
            for i, x in enumerate(a):
                if x:
                    for j, y in enumerate(b):
                        r[i + j] = (r[i + j] + x * y) % p
            # reduce by f (monic, degree m)
            for i in range(len(r) - 1, m - 1, -1):
                cf = r[i]
                if cf:
                    r[i] = 0
                    for j in range(m):
                        r[i - m + j] = (r[i - m + j] - cf * f[j]) % p
            return (r + [0] * m)[:m]

        def is_irred(f):
            # f monic degree m, coeffs f[0..m-1] (low first), leading 1 implicit
            # brute force: no roots-of / no factor by trial division over all monic polys deg<=m/2
            for dd in range(1, m // 2 + 1):
                for coeffs in itertools.product(range(p), repeat=dd):
                    g = list(coeffs) + [1]
                    # divide f by g
                    r = list(f) + [1]
                    for i in range(len(r) - 1, dd - 1, -1):
                        cf = r[i]
                        if cf:
                            inv = pow(g[dd], p - 2, p)
                            fac = cf * inv % p
                            for j in range(dd + 1):
                                r[i - dd + j] = (r[i - dd + j] - fac * g[j]) % p
                    if all(x == 0 for x in r[:dd]):
                        return False
            return True

        fpoly = None
        for coeffs in itertools.product(range(p), repeat=m):
            f = list(coeffs)
            if is_irred(f):
                fpoly = f
                break
        assert fpoly is not None
        idx = {}
        elems = []
        for t in itertools.product(range(p), repeat=m):
            v = list(t[::-1])  # low-first
            idx[tuple(v)] = len(elems)
            elems.append(v)
        ADD = np.zeros((q, q), dtype=np.int64)
        MUL = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                s = tuple((elems[a][i] + elems[b][i]) % p for i in range(m))
                ADD[a, b] = idx[s]
                pr = polymulmod(elems[a], elems[b], fpoly)
                MUL[a, b] = idx[tuple(pr)]
    # zero element index
    zero = 0 if m == 1 else 0
    # find primitive element
    prim = None
    for g in range(1, q):
        seen, x, o = set(), g, 0
        cur = g
        for e in range(1, q):
            if cur == 1:
                o = e
                break
            cur = MUL[cur, g]
        if o == q - 1:
            prim = g
            break
    assert prim is not None
    NEG = np.zeros(q, dtype=np.int64)
    for a in range(q):
        for b in range(q):
            if ADD[a, b] == 0:
                NEG[a] = b
                break
    INV = np.zeros(q, dtype=np.int64)
    for a in range(1, q):
        for b in range(1, q):
            if MUL[a, b] == 1:
                INV[a] = b
                break
    return ADD, MUL, NEG, INV, prim


def mu_n(q, n, MUL, prim):
    """the n-th roots of unity in F_q (requires n | q-1), as index list."""
    assert (q - 1) % n == 0, f"mu_{n} not in F_{q}"
    g = prim
    # g^((q-1)/n) generates mu_n
    e = (q - 1) // n
    h = 1
    for _ in range(e):
        h = MUL[h, g]
    pts, x = [], 1
    for _ in range(n):
        pts.append(x)
        x = MUL[x, h]
    assert len(set(pts)) == n
    return pts


# ------------------------------------------------------------------ interpolation machinery

def interp_matrices(pts, k, ADD, MUL, NEG, INV):
    """For each k-subset S of positions, the k x n matrix L with interp_S(f) = sum_j f[S_j] L[j,:].
    Vectorised Lagrange over the finite field via the ADD/MUL/NEG/INV tables."""
    n = len(pts)
    SUBS = np.array(list(itertools.combinations(range(n), k)), dtype=np.int64)
    ns = SUBS.shape[0]
    P = np.array(pts, dtype=np.int64)
    D = ADD[P[:, None], NEG[P][None, :]]           # D[x,y] = pts[x] - pts[y]
    L = np.zeros((ns, k, n), dtype=np.int64)
    for j in range(k):
        num = np.ones((ns, n), dtype=np.int64)
        den = np.ones(ns, dtype=np.int64)
        for t in range(k):
            if t == j:
                continue
            num = MUL[num, D[:, SUBS[:, t]].T]
            den = MUL[den, D[SUBS[:, j], SUBS[:, t]]]
        L[:, j, :] = MUL[num, INV[den][:, None]]
    return SUBS, L


def coset_wd_batch(Fb, SUBS, L, ADD, MUL, n, k):
    """Fb: (b, n) received words.  Returns B (b, n-k+1) exact coset weight distribution B_0..B_{n-k}."""
    b = Fb.shape[0]
    ns = SUBS.shape[0]
    FS = Fb[:, SUBS]                       # (b, ns, k)
    acc = np.zeros((b, ns, n), dtype=np.int64)
    for j in range(k):
        term = MUL[FS[:, :, j][:, :, None], L[None, :, j, :]]
        acc = ADD[acc, term]
    dist = (acc != Fb[:, None, :]).sum(axis=2)   # (b, ns)
    B = np.zeros((b, n - k + 1), dtype=np.int64)
    for e in range(n - k + 1):
        H = (dist == e).sum(axis=1)
        assert np.all(H % comb(n - e, k) == 0), f"non-integral B at e={e}"
        B[:, e] = H // comb(n - e, k)
    return B


# ------------------------------------------------------------------ construction count over F_q

def staircase_count(q, u, rho_num, rho_den, MUL, prim, ADD):
    """max_c #{S subset mu_u, |S| = rho*u+1, sum_{a in S} a = c}  -- DP over F_q."""
    if (q - 1) % u != 0:
        return None
    pts = mu_n(q, u, MUL, prim)
    m = rho_num * u // rho_den + 1
    # dp[size][sum] counts
    dp = np.zeros((m + 1, q), dtype=object)
    dp[0][0] = 1
    for a in pts:
        for s in range(min(m, u) - 1, -1, -1):
            row = dp[s]
            nz = [c for c in range(q) if row[c]]
            for c in nz:
                dp[s + 1][ADD[c, a]] += row[c]
    tot = dp[m]
    return int(max(tot)), [int(x) for x in tot]


# ------------------------------------------------------------------ drivers

def run_exhaustive(n, k, q, max_reps=None, seed=0, verbose=True):
    ADD, MUL, NEG, INV, prim = gf_tables(q)
    pts = mu_n(q, n, MUL, prim)
    SUBS, L = interp_matrices(pts, k, ADD, MUL, NEG, INV)
    if verbose:
        print(f"# n={n} k={k} q={q}  |subsets|={len(SUBS)}  pts={pts}", flush=True)
    ncos = q ** (n - k)
    exhaustive = (max_reps is None or ncos <= max_reps)
    best = np.zeros(n - k + 1, dtype=np.int64)
    bestf = [None] * (n - k + 1)
    cnt = 0
    batch = max(1, min(400, 40_000_000 // (len(SUBS) * n)))

    def gen_reps():
        if exhaustive:
            for tup in itertools.product(range(q), repeat=n - k):
                f = [0] * k + list(tup)
                yield f
        else:
            rng = np.random.default_rng(seed)
            for _ in range(max_reps):
                f = [0] * k + list(rng.integers(0, q, size=n - k))
                yield [int(x) for x in f]

    buf = []
    cum = np.zeros(n - k + 1, dtype=np.int64)   # cumulative Lambda_d = sum_{w<=d} B_w
    for f in gen_reps():
        buf.append(f)
        if len(buf) >= batch:
            B = coset_wd_batch(np.array(buf, dtype=np.int64), SUBS, L, ADD, MUL, n, k)
            C = np.cumsum(B, axis=1)
            mx = C.max(axis=0)
            am = C.argmax(axis=0)
            for d in range(n - k + 1):
                if mx[d] > best[d]:
                    best[d] = mx[d]
                    bestf[d] = buf[am[d]]
            cnt += len(buf)
            buf = []
            if verbose and cnt % 20000 < batch:
                print(f"  ... {cnt}/{ncos if exhaustive else max_reps} reps, best={list(best)}", flush=True)
    if buf:
        B = coset_wd_batch(np.array(buf, dtype=np.int64), SUBS, L, ADD, MUL, n, k)
        C = np.cumsum(B, axis=1)
        mx = C.max(axis=0)
        am = C.argmax(axis=0)
        for d in range(n - k + 1):
            if mx[d] > best[d]:
                best[d] = mx[d]
                bestf[d] = buf[am[d]]
        cnt += len(buf)
    return dict(n=n, k=k, q=q, exhaustive=bool(exhaustive), n_reps=cnt,
                lambda_max=[int(x) for x in best], argmax_f=bestf, pts=pts)


def run_structured(n, k, q, verbose=True):
    """Evaluate the staircase construction words f = W(X^{n/u}) exactly, for every dyadic u | n."""
    ADD, MUL, NEG, INV, prim = gf_tables(q)
    pts = mu_n(q, n, MUL, prim)
    SUBS, L = interp_matrices(pts, k, ADD, MUL, NEG, INV)
    res = []
    u = 2
    while u <= n:
        if n % u == 0 and (q - 1) % u == 0 and (k * u) % n == 0:
            mm = k * u // n + 1                 # |S| = rho*u + 1
            if mm <= u:
                mus = mu_n(q, u, MUL, prim)
                # W(Y) = Y^mm  + 0*Y^{mm-1} + ...  ->  choose c = 0 target sum; also scan all c
                cnt, tot = staircase_count(q, u, k, n, MUL, prim, ADD)
                # build f = W(X^{n/u}) with W(Y)=Y^mm - c0*Y^{mm-1}, c0 chosen = argmax
                c0 = int(np.argmax(np.array(tot)))
                h = n // u
                f = []
                for x in pts:
                    Y = 1
                    for _ in range(h):
                        Y = MUL[Y, x]
                    Ym = 1
                    for _ in range(mm):
                        Ym = MUL[Ym, Y]
                    Ym1 = 1
                    for _ in range(mm - 1):
                        Ym1 = MUL[Ym1, Y]
                    # W = Y^mm + w_{mm-1} Y^{mm-1}, need sum_{a in S} a = -w_{mm-1}  =>  w = -c0
                    f.append(int(ADD[Ym, MUL[NEG[c0], Ym1]]))
                B = coset_wd_batch(np.array([f], dtype=np.int64), SUBS, L, ADD, MUL, n, k)[0]
                Cc = np.cumsum(B)
                d = n - k - n // u
                res.append(dict(u=u, target_c=c0, subset_count=cnt, subset_counts_by_c=tot,
                                d=d, B=[int(x) for x in B], cum=[int(x) for x in Cc],
                                f=f, Lambda_at_d=int(Cc[d]) if 0 <= d < len(Cc) else None))
                if verbose:
                    print(f"  u={u}: d={d} subsetDPcount={cnt} Lambda_at_d={res[-1]['Lambda_at_d']} "
                          f"B={list(B)}", flush=True)
        u *= 2
    return res


def run_full_wd(n, k, q, verbose=True):
    """Tiny cells only: enumerate ALL q^k codewords and ALL q^{n-k} cosets, full weight
    distribution for every w = 0..n (so d > n-k is covered too)."""
    ADD, MUL, NEG, INV, prim = gf_tables(q)
    pts = mu_n(q, n, MUL, prim)
    N = q ** k
    # Vandermonde: V[i][j] = pts[i]^j
    V = np.zeros((n, k), dtype=np.int64)
    for i, x in enumerate(pts):
        v = 1
        for j in range(k):
            V[i, j] = v
            v = MUL[v, x]
    msgs = np.array(list(itertools.product(range(q), repeat=k)), dtype=np.int64)  # (N,k)
    C = np.zeros((N, n), dtype=np.int64)
    for j in range(k):
        C = ADD[C, MUL[msgs[:, j][:, None], V[None, :, j]]]
    best = np.zeros(n + 1, dtype=np.int64)
    bestf = [None] * (n + 1)
    ncos = q ** (n - k)
    for ci, tup in enumerate(itertools.product(range(q), repeat=n - k)):
        f = np.array([0] * k + list(tup), dtype=np.int64)
        E = ADD[C, f[None, :]]
        wt = (E != 0).sum(axis=1)
        B = np.bincount(wt, minlength=n + 1)
        cum = np.cumsum(B)
        for d in range(n + 1):
            if cum[d] > best[d]:
                best[d] = cum[d]
                bestf[d] = [int(x) for x in f]
        if verbose and ci % 2000 == 0:
            print(f"   full-wd {ci}/{ncos}", flush=True)
    return dict(lambda_max_full=[int(x) for x in best],
                argmax_f_full=[list(map(int, x)) if x else None for x in bestf])


def _js(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.ndarray,)):
        return [_js(x) for x in o.tolist()]
    if isinstance(o, list):
        return [_js(x) for x in o]
    if isinstance(o, dict):
        return {k: _js(v) for k, v in o.items()}
    return o


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--maxreps", type=int, default=None)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", type=str, default="")
    ap.add_argument("--structonly", action="store_true")
    ap.add_argument("--fullwd", action="store_true")
    args = ap.parse_args()
    print("### structured (staircase) words")
    st = run_structured(args.n, args.k, args.q)
    out = dict(structured=st)
    if not args.structonly:
        print("### search over cosets")
        r = run_exhaustive(args.n, args.k, args.q, args.maxreps, args.seed)
        out.update(r)
        print("Lambda_max (d=0..n-k):", r["lambda_max"], "exhaustive:", r["exhaustive"],
              "reps:", r["n_reps"])
    if args.fullwd:
        print("### full weight distribution (all w)")
        out.update(run_full_wd(args.n, args.k, args.q))
        print("Lambda_max_full (d=0..n):", out["lambda_max_full"])
    if args.out:
        json.dump(_js(out), open(args.out, "w"), indent=1)
        print("wrote", args.out)
