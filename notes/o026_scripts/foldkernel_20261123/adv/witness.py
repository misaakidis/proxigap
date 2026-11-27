"""Witness families on a line: what hidden derivatives point to, tested directly.

Hidden-derivative interpolation (RSB note §53; Jeronimo 2026) shows: every codeword f_z close to u + z v satisfies one algebraic ODE
Q(z, X, f, f', .., f^(d)) = 0, so all witnesses of a line lie on few algebraic families of dimension <= d, and the bad count is
(families) x (chains R^d).  Core intuition: on mu_N the only families carrying many challenges are the coherent ones; spread/glass
witnesses are isolated (one challenge per family).  Measured per line, on the witness codewords c = (u + lam v) - eps_E:
  affine rank of {c}, the least degree m of a polynomial curve z -> c_z = sum_{i<=m} z^i g_i through all witnesses (degree in the
  challenge), and the largest number of witnesses on one curve of degree <= 2 (greedy: fit through 3 witnesses, count the rest).
Words: u, v are the preimages of s_u, s_v supported on the first D points of mu_N.
usage: python3 witness.py N D a p lines seed kinds     kinds: forced, law, random (glass at small p), nearCA
"""
import sys, collections, itertools
argv = sys.argv[:]
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('witness.py', 'adv.py')).read().split("print(f\"N={N}")[0])
LINES = int(argv[5]); KINDS = argv[7].split(',')
MP = 1
while MP < (a + 1) / 2: MP *= 2


def solve(A, b):
    """solve square A x = b mod p"""
    n = len(A); M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        s = next(i for i in range(c, n) if M[i][c] % p)
        M[c], M[s] = M[s], M[c]; iv = pow(M[c][c], p - 2, p); M[c] = [x * iv % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return [M[i][n] for i in range(n)]


def preimage(s, pts):
    """word supported on pts (|pts| = len(s) or more; use first len(s)) with syndromes s_j = sum w(x) x^j, j = 1..len(s)"""
    m = len(s); P = list(pts)[:m]
    A = [[pow(dom[x], j, p) for x in P] for j in range(1, m + 1)]
    w = [0] * N
    for x, val in zip(P, solve(A, s)): w[x] = val
    return w


def rank_vecs(V):
    M = [r[:] for r in V]; rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        s = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if s is None: continue
        M[rk], M[s] = M[s], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def curve_degree(W):
    """least m such that c_z = sum_{i<=m} z^i g_i fits all finite-challenge witnesses (one codeword per challenge)"""
    zs = [z for z, _ in W]
    for m in range(len(W)):
        # fit through first m+1, check the rest: rank of [Vandermonde | c] equals rank of Vandermonde part
        rows = [[pow(z, i, p) for i in range(m + 1)] + c for z, c in W]
        if rank_vecs(rows) == min(m + 1, len(W)): return m
    return len(W) - 1


def on_low_curve(W, deg=2):
    best = 0
    if len(W) <= deg + 1: return len(W)
    for T in itertools.islice(itertools.combinations(range(len(W)), deg + 1), 60):
        base = [W[i] for i in T]
        cnt = 0
        for z, c in W:
            rows = [[pow(zz, i, p) for i in range(deg + 1)] + cc for zz, cc in base + [(z, c)]]
            if rank_vecs(rows) == deg + 1: cnt += 1
        best = max(best, cnt)
    return best


def law_line():
    rho = e % MP; R = rng.sample(range(N), rho); Rc = locator(R); Ln = D - rho
    uniq = [j for j in range(a) if [x % MP for x in range(a)].count(j % MP) == 1]; j0 = uniq[-1]
    out = []
    for _ in range(2):
        t = [rng.randrange(p) if m % MP == j0 % MP else 0 for m in range(Ln)]
        s = [rng.randrange(p) for _ in range(rho)] + [0] * Ln
        for m in range(Ln):
            s[m + rho] = (t[m] - sum(Rc[l] * s[m + l] for l in range(rho))) % p
        out.append(s)
    return out


def nearca_line():
    S = rng.sample(range(N), D - 1); out = []
    for _ in range(2):
        c = [rng.randrange(1, p) for _ in S]
        out.append([sum(ci * pow(dom[x], j, p) for ci, x in zip(c, S)) % p for j in range(1, D + 1)])
    return out


print(f"N={N} D={D} a={a} e={e} k={N - D} p={p}: witness codewords live in a {N - D}-dim affine space", flush=True)
for kind in KINDS:
    res = []
    for _ in range(LINES):
        if kind == 'law': su, sv = law_line()
        elif kind == 'nearCA': su, sv = nearca_line()
        elif kind == 'random': su, sv = [rng.randrange(p) for _ in range(D)], [rng.randrange(p) for _ in range(D)]
        else:
            tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            f = force(tg, rand_lams(K))
            if f is None: continue
            su, sv = f[0], f[1]
        b = bad(su, sv)
        if not b: continue
        u, v = preimage(su, range(N)), preimage(sv, range(N))
        W = []
        for lam, ks in b.items():
            if lam == 'inf': continue
            E = subs[ks[0]]
            s = [(x + lam * y) % p for x, y in zip(su, sv)]
            eps = [0] * N
            Ev = solve([[pow(dom[x], j, p) for x in E] for j in range(1, e + 1)], s[:e])
            for x, val in zip(E, Ev): eps[x] = val
            c = [(u[i] + lam * v[i] - eps[i]) % p for i in range(N)]
            W.append((lam, c))
        if len(W) < 2: continue
        aff = rank_vecs([[(x - y) % p for x, y in zip(c, W[0][1])] for _, c in W[1:]])
        res.append((len(W), aff, curve_degree(W), on_low_curve(W)))
    res.sort()
    print(f"  {kind:7s}: (challenges, affine rank of witnesses, curve degree in z, max on one degree-2 curve): {res}", flush=True)
