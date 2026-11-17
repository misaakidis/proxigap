"""Bilinear count on the challenges of actual adversarial pencils (scroll note, section 16).

N = 16, k = 8, t = 5 (a = 11, c = 3, w = 8); 1500 forced-5 pencils per domain and prime, non-degenerate ones kept.
For a pencil with bad challenges z_i, codewords P_i and agreement sets A_i:
  blocks = maximal classes of >= 3 collinear codewords (P_i = P_0 + z_i V), the rest singletons (sigma of them, r blocks);
  delta(x) = sum over blocks of min(d_B(x), 2) + number of singletons containing x;  cross = sum_x (delta(x) - 2)^+;
  slack = (sigma + 2r - 2) k + M - 4 - cross   (free parameters with the challenge values as unknowns, minus conditions).
Claims asserted:
  [P] for block-free pencils slack <= 2w - 4 - M(c - 1), so slack >= 0 is the Schubert bound M <= 2(w - 2)/(c - 1);
  [T] smooth domain: negative slack in 90 of 811 pencils at p = 97, 15 of 810 at p = 193, 0 of 811 at p = 1009 and at p = 4001;
  [T] 16 random points: 81, 8, 0 and 1 (one pencil with a block, slack -2, at p = 4001): the count is not a theorem;
  [T] at p = 1009 and 4001 on the smooth domain every block-free pencil has M <= 6, and M >= 7 occurs only with a block.
  [P] a block (collinear codewords P_0 + z_i V) is a function z(x) = -(u - P_0)(x)/(v - V)(x): its agreement sets are
      disjoint outside the common set Z, so with s = a - |Z| >= 1 it has at most t/s + 1 members, and
      slack <= 2w - 4 - sigma(c - 1) - sum_B [2(c - 1) + (m_B - 2)(s_B - 1)]    (asserted on every pencil);
  [T] at p = 1009 and 4001 on the smooth domain sigma + 2r <= 2(w - 2)/(c - 1) = 6 on every pencil: a line counts as two points.
Runtime: about 40 seconds.
"""
import importlib.util, itertools, math, os, sys
from collections import Counter
import numpy as np
_s = importlib.util.spec_from_file_location("zp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "o026zp_adversarial_pencils.py"))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
N, k, t, w, c, nullvec, proportional = _m.N, _m.k, _m.t, _m.w, _m.c, _m.nullvec, _m.proportional
def build(X, p, size): return _m.build(X, p, size)
def solve_words(X, a, p):
    """a word supported on the first w points with syndrome a"""
    M = [[pow(X[i], j, p) for i in range(w)] + [int(a[j - 1])] for j in range(1, w + 1)]
    n = w
    for col in range(n):
        pr = next(r for r in range(col, n) if M[r][col] % p); M[col], M[pr] = M[pr], M[col]
        inv = pow(M[col][col], -1, p); M[col] = [x * inv % p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] % p: f = M[r][col]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[col])]
    return [M[i][n] for i in range(w)] + [0] * (N - w)
def interp(X, pts, vals, p):
    """coefficients of the polynomial of degree < k through k points"""
    M = [[pow(X[i], e, p) for e in range(k)] + [vals[j]] for j, i in enumerate(pts)]
    for col in range(k):
        pr = next(r for r in range(col, k) if M[r][col] % p); M[col], M[pr] = M[pr], M[col]
        inv = pow(M[col][col], -1, p); M[col] = [x * inv % p for x in M[col]]
        for r in range(k):
            if r != col and M[r][col] % p: f = M[r][col]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[col])]
    return [M[e][k] for e in range(k)]
def analyse(X, At, Ts, a, b, p):
    la = (At @ a) % p; lb = (At @ b) % p
    ok = np.ones(len(la), bool)
    for i in range(c):
        for j in range(i + 1, c): ok &= (la[:, i] * lb[:, j] - la[:, j] * lb[:, i]) % p == 0
    u = solve_words(X, a, p); v = solve_words(X, b, p)
    # kernel of the syndrome map is {v_x P(x)/x}, v_x = 1/prod_{y!=x}(x-y): rescale so codewords are plain polynomials
    m = [X[i] * math.prod((X[i] - X[j]) % p for j in range(N) if j != i) % p for i in range(N)]
    u = [u[i] * m[i] % p for i in range(N)]; v = [v[i] * m[i] % p for i in range(N)]
    chal = {}
    for n in np.nonzero(ok)[0]:
        if not (lb[n] != 0).any(): continue
        j0 = int(np.nonzero(lb[n])[0][0]); z = (-int(la[n, j0]) * pow(int(lb[n, j0]), -1, p)) % p
        S = [i for i in range(N) if i not in Ts[n]]
        wz = [(u[i] + z * v[i]) % p for i in range(N)]
        P = interp(X, S[:k], [wz[i] for i in S[:k]], p)
        A = frozenset(i for i in range(N) if sum(P[e] * pow(X[i], e, p) for e in range(k)) % p == wz[i])
        if z not in chal or len(A) > len(chal[z][1]): chal[z] = (P, A)
    zs = sorted(chal); M = len(zs)
    # collinear classes (greedy, largest first)
    left = set(range(M)); blocks = []
    def line_class(i, j):
        zi, zj = zs[i], zs[j]; inv = pow(zi - zj, -1, p)
        V = [(chal[zi][0][e] - chal[zj][0][e]) * inv % p for e in range(k)]; P0 = [(chal[zi][0][e] - zi * V[e]) % p for e in range(k)]
        return frozenset(l for l in left if all((P0[e] + zs[l] * V[e] - chal[zs[l]][0][e]) % p == 0 for e in range(k)))
    while True:
        best = max((line_class(i, j) for i, j in itertools.combinations(sorted(left), 2)), key=len, default=frozenset())
        if len(best) < 3: break
        blocks.append(best); left -= best
    sigma, r = len(left), len(blocks); cross = 0
    for x in range(N):
        d = sum(1 for l in left if x in chal[zs[l]][1]) + sum(min(2, sum(1 for l in B if x in chal[zs[l]][1])) for B in blocks)
        cross += max(0, d - 2)
    # a block is a function z(x): outside the common set Z the agreement sets of its members are disjoint
    info = []
    for B in blocks:
        sets = [chal[zs[l]][1] for l in B]; Z = frozenset.intersection(*sets)
        assert all(not ((sets[i] & sets[j]) - Z) for i in range(len(sets)) for j in range(i)), "block members overlap outside Z"
        info.append((len(B), (N - t) - len(Z)))
    return M, sigma, r, (sigma + 2 * r - 2) * k + M - 4 - cross, info
if __name__ == "__main__":
    samples = 1500; Ts = list(itertools.combinations(range(N), t)); neg = {}; ok = True
    from collections import defaultdict
    lines = defaultdict(Counter); shapes = defaultdict(Counter)
    for p in (97, 193, 1009, 4001):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
        for name in ("smooth", "random"):
            rr = np.random.default_rng(50 + p)
            X = [pow(om, i, p) for i in range(N)] if name == "smooth" else [int(x) for x in rr.choice(np.arange(1, p), N, replace=False)]
            At = build(X, p, t); rng = np.random.default_rng(3); hist = Counter(); byM = Counter()
            for _ in range(samples):
                idx = rng.choice(len(At), 5, replace=False); zf = rng.choice(p, 5, replace=False)
                Mx = np.concatenate([np.concatenate([At[n], (int(z) * At[n]) % p], axis=1) for n, z in zip(idx, zf)])
                vv, rk = nullvec(Mx, p)
                a = np.array(vv[:w], dtype=np.int64); b = np.array(vv[w:], dtype=np.int64)
                if rk < 15 or not a.any() or not b.any() or proportional(a, b, p): continue
                M, sigma, r, slack, big = analyse(X, At, Ts, a, b, p)
                hist[slack] += 1; byM[(M, r, slack)] += 1
                if r == 0: assert slack <= 2 * w - 4 - M * (c - 1)
                for m, sB in big: assert sB <= 0 or m <= t // sB + 1               # block size at most t/s + 1
                if all(sB >= 1 for _, sB in big):                                  # the line law
                    assert slack <= 2 * w - 4 - sigma * (c - 1) - sum(2 * (c - 1) + (m - 2) * (sB - 1) for m, sB in big)
                    lines[(p, name)][sigma + 2 * r] += 1; shapes[(p, name)][(sigma, tuple(sorted(big)))] += 1
            tot = sum(hist.values()); neg[(p, name)] = (sum(v for s_, v in hist.items() if s_ < 0), tot)
            print(f"p={p:<5} {name:<7}: {tot} pencils; slack histogram {dict(sorted(hist.items()))}; negative in {neg[(p, name)][0]}", flush=True)
            if name == "smooth" and p >= 1009: ok &= all(M <= 6 for (M, r, _) in byM if r == 0)
    assert ok
    for key in ((1009, "smooth"), (4001, "smooth")):
        print(f"p={key[0]} smooth: sigma + 2r histogram {dict(sorted(lines[key].items()))}; largest M shapes "
              f"{sorted(shapes[key], key=lambda q: -(q[0] + sum(m for m, _ in q[1])))[:3]}")
        assert max(lines[key]) <= 2 * (w - 2) // (c - 1)                           # sigma + 2r <= 6
    assert neg == {(97, "smooth"): (90, 811), (97, "random"): (81, 810), (193, "smooth"): (15, 810), (193, "random"): (8, 811),
                   (1009, "smooth"): (0, 811), (1009, "random"): (0, 811), (4001, "smooth"): (0, 811), (4001, "random"): (1, 811)}, neg
    print("PASS")
