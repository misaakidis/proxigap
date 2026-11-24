"""Torsion points on the incidence hypersurface (a = 2).

RS on mu_N, syndromes s_1..s_D, a = 2, e = D - 2.  For a line (s_u, s_v), support z (an e-subset of mu_N) is bad iff
F(z) = A_0 B_1 - A_1 B_0 = 0 (A_r, B_r Hankel moments against the locator of z); F has degree <= 2 in each variable.
Bad supports = mu_N-torsion points on the hypersurface F = 0 (away from CA).  For each bad support we test 1-dimensional
torsion cosets through it: fold (move a pair {x, -x} to {y, -y}), reflection (move {x, c/x} to {y, c/y}), coordinate
(move one point x to y).  The restriction of F to such a coset has degree <= 4 (fold, reflection) or <= 2 (coordinate) in
the free variable, so more bad torsion points on it than that degree means the coset lies in the hypersurface.
Bad supports sharing e-1 points with another bad support are marked near-CA (the line lies in one (e+1)-plane).
Bad supports on no contained coset and not near-CA are isolated.
Fields: 'C' (complex, tolerance 1e-8 relative) or a prime p = 1 mod N.
Lines: random; forced (K = D - 1 random targets at random challenges, linear); fold (forced through antipodal-pair targets
with a common residual); law (t-law line at M = 2, j0 = 1, residual of size rho = e mod 2).
usage: python3 torsion.py N D field lines seed kinds
"""
import sys, itertools, random
import numpy as np

N, D = int(sys.argv[1]), int(sys.argv[2]); FIELD = sys.argv[3]; LINES = int(sys.argv[4]); SEED = int(sys.argv[5])
KINDS = sys.argv[6].split(',')
a = 2; e = D - a; half = N // 2; K = D - 1
rng = random.Random(SEED)
subs = list(itertools.combinations(range(N), e)); index = {S: i for i, S in enumerate(subs)}
CPLX = FIELD == 'C'
if CPLX:
    dom = np.exp(2j * np.pi * np.arange(N) / N)
else:
    p = int(FIELD); assert (p - 1) % N == 0
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
    w = pow(g, (p - 1) // N, p); dom = [pow(w, i, p) for i in range(N)]


def locator(S):
    if CPLX:
        c = np.array([1.0 + 0j])
        for i in S:
            c = np.convolve(c, [-dom[i], 1.0])
        return c
    c = [1]
    for i in S:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p; nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    return c


L = np.array([locator(S) for S in subs], dtype=complex if CPLX else np.int64)


def moments(s):
    if CPLX:
        return np.stack([L @ np.array(s[r:r + e + 1]) for r in range(a)], 1)
    out = np.zeros((len(subs), a), dtype=np.int64)
    for r in range(a):
        acc = np.zeros(len(subs), dtype=np.int64)
        for i in range(e + 1):
            acc = (acc + L[:, i] * int(s[r + i])) % p
        out[:, r] = acc
    return out


def bad_set(su, sv):
    A, B = moments(su), moments(sv)
    if CPLX:
        sc = np.abs(A).max() * np.abs(B).max() + 1e-300
        Fz = A[:, 0] * B[:, 1] - A[:, 1] * B[:, 0]
        ca = (np.abs(A).max(1) < 1e-9 * np.abs(A).max()) & (np.abs(B).max(1) < 1e-9 * np.abs(B).max())
        if ca.any():
            return None
        return set(np.nonzero(np.abs(Fz) < 1e-8 * sc)[0].tolist())
    ca = np.all(A == 0, axis=1) & np.all(B == 0, axis=1)
    if ca.any():
        return None
    Fz = (A[:, 0] * B[:, 1] - A[:, 1] * B[:, 0]) % p
    return set(np.nonzero(Fz == 0)[0].tolist())


def solve_null(rows, n):
    M = np.array(rows, dtype=complex if CPLX else object)
    if CPLX:
        _, s, Vh = np.linalg.svd(M); v = Vh[-1].conj()
        return v
    Mx = [list(map(int, r)) for r in rows]; piv = []; rk = 0
    for c in range(n):
        s_ = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
        if s_ is None:
            continue
        Mx[rk], Mx[s_] = Mx[s_], Mx[rk]
        iv = pow(Mx[rk][c], p - 2, p); Mx[rk] = [x * iv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][c] % p:
                f = Mx[i][c]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]
    if not free:
        return None
    v = [0] * n
    for fc in free:
        t = rng.randrange(1, p)
        v[fc] = (v[fc] + t) % p
        for i, pc in enumerate(piv):
            v[pc] = (v[pc] - Mx[i][fc] * t) % p
    return v


def rnd():
    return complex(rng.gauss(0, 1), rng.gauss(0, 1)) if CPLX else rng.randrange(p)


def force(targets, lams):
    rows = []
    for S, lam in zip(targets, lams):
        c = locator(S)
        for r in range(a):
            row = [0] * (2 * D)
            for i in range(e + 1):
                row[r + i] = c[i]; row[D + r + i] = c[i] * lam if CPLX else c[i] * lam % p
            rows.append(row)
    v = solve_null(rows, 2 * D)
    return None if v is None else (list(v[:D]), list(v[D:]))


def make_line(kind):
    if kind == 'random':
        return [rnd() for _ in range(D)], [rnd() for _ in range(D)]
    if kind == 'forced':
        tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
        return force(tg, [rnd() for _ in range(K)])
    if kind == 'fold':
        rho = e % 2; R = rng.sample(range(N), rho)
        pool = [i for i in range(half) if i % half not in {x % half for x in R}]
        tg = set()
        while len(tg) < K:
            S = set(R)
            for i in rng.sample(pool, (e - rho) // 2):
                S |= {i, i + half}
            tg.add(tuple(sorted(S)))
        return force(list(tg), [rnd() for _ in range(K)])
    if kind == 'law':
        rho = e % 2; R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
        out = []
        for _ in range(2):
            t = [rnd() if m % 2 == 1 else 0 for m in range(Ln)]
            s = [rnd() for _ in range(rho)] + [0] * Ln
            for m in range(Ln):
                acc = sum(Rc[l] * s[m + l] for l in range(rho))
                s[m + rho] = (t[m] - acc) if CPLX else (t[m] - acc) % p
            out.append(s)
        return out[0], out[1]


def classify(badset):
    deg_pair, deg_pt = 4, 2
    on = {'fold': set(), 'reflection': set(), 'coordinate': set()}
    for k in badset:
        S = subs[k]; sS = set(S)
        for x in S:                                   # coordinate cosets
            rest = sS - {x}
            hits = sum(1 for y in range(N) if y not in rest and index[tuple(sorted(rest | {y}))] in badset)
            if hits > deg_pt:
                on['coordinate'].add(k); break
        for x in S:                                   # fold cosets
            if x < half and x + half in sS:
                rest = sS - {x, x + half}
                hits = sum(1 for y in range(half) if y not in rest and y + half not in rest
                           and index[tuple(sorted(rest | {y, y + half}))] in badset)
                if hits > deg_pair:
                    on['fold'].add(k); break
        done = False
        for c in range(N):                            # reflection cosets
            for x in S:
                xr = (c - x) % N
                if xr != x and xr in sS and x < xr:
                    rest = sS - {x, xr}
                    hits = sum(1 for y in range(N) if y < (c - y) % N and y not in rest and (c - y) % N not in rest
                               and index[tuple(sorted(rest | {y, (c - y) % N}))] in badset)
                    if hits > deg_pair:
                        on['reflection'].add(k); done = True; break
            if done:
                break
    on['simplex'] = set()
    bl = [set(subs[k]) for k in badset]
    for k in badset:
        S = set(subs[k])
        if any(len(S & T) == e - 1 for T in bl if T != S):
            on['simplex'].add(k)
    structured = on['fold'] | on['reflection'] | on['coordinate'] | on['simplex']
    return on, badset - structured


print(f"N={N} D={D} a=2 e={e} field={FIELD} C(N,e)={len(subs)}"
      + ("" if CPLX else f" glass per line C(N,e)/p={len(subs) / p:.3g}"), flush=True)
for kind in KINDS:
    for t in range(LINES):
        ln = make_line(kind)
        if ln is None:
            print(f"  {kind} {t}: no line"); continue
        bs = bad_set(*ln)
        if bs is None:
            print(f"  {kind} {t}: CA"); continue
        on, iso = classify(bs)
        print(f"  {kind:7s} {t}: torsion points {len(bs):5d} | on contained cosets: fold {len(on['fold'])}, "
              f"reflection {len(on['reflection'])}, coordinate {len(on['coordinate'])}, near-CA simplex {len(on['simplex'])} | isolated {len(iso)}", flush=True)
