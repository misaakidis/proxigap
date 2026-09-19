r"""Stability theory, root locus and Wald's maximin.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 115.
E_T(Y) = prod (1 + x_a Y) read as a characteristic polynomial; Hurwitz minors Delta_k = s_{delta_k}(T) (staircase Schur functions, blind to antipodal pairs);
Delta_{n-1} = prod (x_a + x_b) = determinant of the Lyapunov operator X -> DX + XD on skew matrices.  A line u + gamma w is a root locus with gain gamma.
  C1  (RH), the Routh-Hurwitz criterion of the polygon [conjecture, measured]: for pair-free T every Hurwitz minor Delta_k(T), k <= |T|, is non-zero -- Routh's first
      singular case (zero pivot, non-zero row) never occurs.  Exhaustive at n = 16 (6 544 sets); n = 32: all sets through 1 with |T| <= 5 and random sets; n = 64, 128 random.
      (non-vanishing modulo the split prime 998244353 proves non-vanishing in Z[zeta]; a zero would be re-tested modulo 469762049)
  C2  Routh's second singular case is the fold: for ANY T the array has exactly |pair-free part| regular rows, then a zero row, and the auxiliary polynomial is the
      locator of the paired part in Z = Y^2  (random T in Z/16, Z/32, Z/64)
  C3  root locus at (n, k, p) = (16, 8, 97), t = a = 4: number of polygon vertices on the locus at each gain; total visits ~ n for every line, structured lines synchronise them
  C4  Wald's maximin at toy size (n, k) = (8, 4), rung a = 2: ALL lines of P^3(F_p), p = 17, 41, projective count of bad points; symmetry class of the maximisers;
      two-term (edge) lines and the mirror line across 20 primes; at p = 41 the 280 maximisers are exactly the lines W_S cap W_S' (S, S' disjoint triangles)
  C5  the same construction at (16, 8, 97), t = a = 4: W_S cap W_S', |S| = |S'| = 5 disjoint, carries 2(t+1) = 10 bad points (best monomial line: 4)
"""
import sys, itertools, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
P1, P2 = 998244353, 469762049
def root_of_unity(p, n):
    for g in range(2, 200):
        w = pow(g, (p - 1) // n, p)
        if pow(w, n // 2, p) == p - 1: return w
def esym(xs, p):
    e = [1] + [0] * len(xs)
    for x in xs:
        for j in range(len(xs), 0, -1): e[j] = (e[j] + x * e[j - 1]) % p
    return e
def routh_rows(e, p):
    """Routh array over F_p from the e_0 end, stopped at the first row with zero pivot (that row included)"""
    rows = [e[0::2], e[1::2]]; k = 1
    while rows[k] and rows[k][0]:
        A, B = rows[k - 1], rows[k]; c = A[0] * pow(B[0], p - 2, p) % p
        rows.append([(A[j + 1] - c * (B[j + 1] if j + 1 < len(B) else 0)) % p for j in range(len(A) - 1)]); k += 1
    return rows
def C1():
    rng = random.Random(11)
    def lifts(n, kmax):
        h = n // 2
        for k in range(2, kmax + 1):
            for A in itertools.combinations(range(h), k):
                if A[0]: continue
                for eps in itertools.product((0, 1), repeat=k - 1): yield [A[0]] + [a + h * e for a, e in zip(A[1:], eps)]
    def rnd(n, m):
        h = n // 2
        for _ in range(m): yield sorted(a + h * rng.randrange(2) for a in rng.sample(range(h), rng.randrange(2, h + 1)))
    all16 = [[c if s == 1 else c + 8 for c, s in enumerate(ch) if s] for ch in itertools.product((0, 1, 2), repeat=8)]
    for label, n, sets in (("n=16, every pair-free set", 16, [T for T in all16 if len(T) >= 2]), ("n=32, all sets through 1 with |T| <= 5", 32, lifts(32, 5)),
                           ("n=32 random", 32, rnd(32, 8000)), ("n=64 random", 64, rnd(64, 2000)), ("n=128 random", 128, rnd(128, 300))):
        w = root_of_unity(P1, n); cnt = 0
        for T in sets:
            rows = routh_rows(esym([pow(w, t, P1) for t in T], P1), P1); cnt += 1
            assert len(rows) == len(T) + 2 and rows[-1] == [], ("singular Routh case", n, T)            # pivots rho_0..rho_|T| all non-zero
        print(f"PASS C1  (RH) {label}: {cnt} sets, no Hurwitz minor vanishes")
def C2():
    rng = random.Random(2); tot = 0
    for n in (16, 32, 64):
        h = n // 2; w = root_of_unity(P1, n)
        for _ in range(3000):
            T = rng.sample(range(n), rng.randrange(2, n - 1)); S = set(T)
            pairs = [t for t in T if t < h and t + h in S]; pf = [t for t in T if (t + h) % n not in S]
            rows = routh_rows(esym([pow(w, t, P1) for t in T], P1), P1); m = len(rows) - 1
            assert m == len(pf) + 1 and all(x == 0 for x in rows[m]), "zero row"
            aux = rows[m - 1]; sat = esym([(-pow(w, 2 * t, P1)) % P1 for t in pairs], P1); c = aux[0]
            assert len(aux) == len(sat) and all((c * s - x) % P1 == 0 for x, s in zip(aux, sat)), "auxiliary polynomial"; tot += 1
    print(f"PASS C2  Routh's zero row is the fold: {tot} random sets; regular rows = |pair-free part|, auxiliary polynomial = locator of the paired part in Y^2")
def C3():
    from ns1006a_section_free_frame import Dom, nullspace
    n, k, p, a = 16, 8, 97, 4; N = n - k; t = N - a; D = Dom(n, p, k, a); pts = D.pts
    def locus(u, w):
        h = collections.Counter()
        for g in range(p):
            v = [(x + g * y) % p for x, y in zip(u, w)]
            ns = nullspace([[v[i + t - j] for j in range(t + 1)] for i in range(a)], p)
            if len(ns) == 1: h[sum(1 for x in pts if sum(ns[0][j] * pow(x, t - j, p) for j in range(t + 1)) % p == 0)] += 1
        return h
    e = lambda *ix: [1 if i in ix else 0 for i in range(N)]
    h = locus(e(0), e(4)); assert h == {0: 92, 4: 4} and D.cert(e(0), e(4))[0] == 4
    w = e(3); w[4] = p - 1; hm = locus(e(0, 7), w); assert hm == {0: 84, 2: 8, 3: 2, 4: 2}
    rng = random.Random(4); tots = []; worst = 0
    for _ in range(12):
        hr = locus([rng.randrange(p) for _ in range(N)], [rng.randrange(p) for _ in range(N)])
        tots.append(sum(k * v for k, v in hr.items())); worst = max(worst, max(hr))
    assert worst <= 2
    print(f"PASS C3  root locus, t = a = 4: two-term line 16 visits, all at 4 gains; mirror line 30 visits {dict(sorted(hm.items()))}; 12 random lines: mean {sum(tots)/12:.1f} visits, never more than {worst} at one gain")
def wald_setup(n, p, t):
    w = root_of_unity(p, n); pts = [pow(w, i, p) for i in range(n)]
    Ts = list(itertools.combinations(range(n), t)); E = np.zeros((len(Ts), t + 1), dtype=np.int64)
    for r, T in enumerate(Ts):
        e = esym([pts[i] for i in T], p); E[r] = [(-1) ** j * e[j] % p for j in range(t + 1)]
    return pts, E, np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
def bad_points(U, W, E, p, a, t, inv):
    """projective number of bad points on each line span(U[b], W[b])"""
    B = U.shape[0]; M = E.shape[0]
    def L(V):
        out = np.zeros((B, M, a), dtype=np.int64)
        for i in range(a):
            for j in range(t + 1): out[:, :, i] += V[:, None, i + t - j] * E[None, :, j]
        return out % p
    Lu, Lw = L(U), L(W); nz = Lw != 0; has = nz.any(axis=2); piv = nz.argmax(axis=2)[:, :, None]
    gam = (-np.take_along_axis(Lu, piv, 2)[:, :, 0] * inv[np.take_along_axis(Lw, piv, 2)[:, :, 0]]) % p
    ok = has & (((Lu + gam[:, :, None] * Lw) % p) == 0).all(axis=2)
    g = np.where(ok, gam, p + 1); g = np.where((~has) & (Lu != 0).any(axis=2), p, g); g.sort(axis=1)      # p codes gamma = infinity
    return (np.diff(g, axis=1) != 0).sum(axis=1) + 1 - (g[:, -1] == p + 1)
def all_lines(p, N=4):
    for i, j in itertools.combinations(range(N), 2):                                                       # RREF charts of Gr(2, N)
        fu = [c for c in range(i + 1, N) if c != j]; fw = list(range(j + 1, N)); nf = len(fu) + len(fw)
        G = np.array(list(itertools.product(range(p), repeat=nf)), dtype=np.int64).reshape(-1, nf) if nf else np.zeros((1, 0), dtype=np.int64)
        U = np.zeros((len(G), N), dtype=np.int64); W = np.zeros((len(G), N), dtype=np.int64); U[:, i] = 1; W[:, j] = 1
        for c, col in enumerate(fu): U[:, col] = G[:, c]
        for c, col in enumerate(fw): W[:, col] = G[:, len(fu) + c]
        yield U, W
def rank(rows, p):
    M = [list(r) for r in rows]; rk = 0
    for c in range(len(M[0])):
        pr = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[rk], M[pr] = M[pr], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p: f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def C4():
    n, k, a = 8, 4, 2; N = n - k; t = N - a
    expect = {17: (89030, 7, 24, {"mirror": 8, "none": 16}), 41: (2898086, 6, 280, {"mirror": 96, "rotation only": 8, "none": 176})}
    for p in (17, 41):
        pts, E, inv = wald_setup(n, p, t); om = pts[1]; hist = collections.Counter(); vmax = -1; best = []
        for U, W in all_lines(p):
            for s in range(0, len(U), 100000):
                d = bad_points(U[s:s + 100000], W[s:s + 100000], E, p, a, t, inv)
                for v, c in zip(*np.unique(d, return_counts=True)): hist[int(v)] += int(c)
                m = int(d.max())
                if m > vmax: vmax = m; best = []
                if m == vmax: best += [(U[s + i].tolist(), W[s + i].tolist()) for i in np.nonzero(d == m)[0]]
        refl = lambda v, j: [pow(om, j * (N - 1 - i), p) * v[N - 1 - i] % p for i in range(N)]              # x -> om^j / x on tones (up to a scalar)
        rot = lambda v, j: [pow(om, j * i, p) * v[i] % p for i in range(N)]                                # x -> om^j x
        cls = collections.Counter()
        for u, w in best:
            mir = any(rank([u, w, refl(u, j), refl(w, j)], p) == 2 for j in range(n)); ro = any(rank([u, w, rot(u, j), rot(w, j)], p) == 2 for j in range(1, n))
            cls["mirror" if mir else "rotation only" if ro else "none"] += 1
        assert (sum(hist.values()), vmax, len(best), dict(cls)) == expect[p], (p, sum(hist.values()), vmax, len(best), dict(cls))
        if p == 41:                                                                                        # the maximisers are the double triangles
            Ts = list(itertools.combinations(range(n), t)); seen = set()
            for u, w in best:
                Lu, Lw = (np.array([[sum(int(E[r][j]) * v[i + t - j] for j in range(t + 1)) % p for i in range(a)] for r in range(len(Ts))]) for v in (u, w))
                ch = [Ts[r] for r in range(len(Ts)) if (Lu[r].any() or Lw[r].any()) and (Lu[r][0] * Lw[r][1] - Lu[r][1] * Lw[r][0]) % p == 0]
                vs = sorted({x for T in ch for x in T}); assert len(ch) == 6 and len(vs) == 6
                tri = [S for S in itertools.combinations(vs, 3) if all(c in ch for c in itertools.combinations(S, 2))]
                assert len(tri) == 2 and not set(tri[0]) & set(tri[1]); seen.add(frozenset(map(frozenset, tri)))
            assert len(seen) == 280 == 56 * 10 // 2
            print("PASS C4  p=41: the 280 maximisers are exactly the lines W_S cap W_S' for the 280 pairs of disjoint triangles S, S' (six chords = the sides)")
        print(f"PASS C4  p={p}: {sum(hist.values())} lines, histogram {dict(sorted(hist.items()))}; V(2) = {vmax} on {len(best)} lines, symmetry of the maximisers {dict(cls)}")
    primes = [17, 41, 73, 89, 97, 113, 137, 193, 233, 241, 257, 281, 313, 337, 353, 401, 409, 433, 449, 457]
    for name, u, w, val in (("two-term (e0, e2)", [1, 0, 0, 0], [0, 0, 1, 0], 4), ("mirror (e0+e3, e1-e2)", [1, 0, 0, 1], [0, 1, -1, 0], 6)):
        for p in primes:
            pts, E, inv = wald_setup(n, p, t)
            assert int(bad_points(np.array([[x % p for x in u]]), np.array([[x % p for x in w]]), E, p, a, t, inv)[0]) == val
        print(f"PASS C4  {name}: {val} bad points at each of {len(primes)} primes <= 457")
def C5():
    from ns1006a_section_free_frame import Dom, nullspace
    n, k, p, a = 16, 8, 97, 4; N = n - k; D = Dom(n, p, k, a); t = D.t; pts = D.pts; rng = random.Random(7)
    for _ in range(40):
        S = rng.sample(range(n), 2 * (t + 1)); S1, S2 = S[:t + 1], S[t + 1:]
        ns = nullspace([[pow(pts[x], i, p) for x in S1] + [(-pow(pts[y], i, p)) % p for y in S2] for i in range(N)], p); assert len(ns) == 2
        u, w = ([sum(v[j] * pow(pts[x], i, p) for j, x in enumerate(S1)) % p for i in range(N)] for v in ns)
        g, idx, ca = D.cert(u, w, detail=True); Lu, Lw = D.L(u), D.L(w)
        inf = int((((Lw == 0).all(axis=1)) & ((Lu != 0).any(axis=1))).any())
        assert len(set(g.tolist())) + inf == 2 * (t + 1) and ca == 0 and all(set(D.Ts[i]) <= set(S1) or set(D.Ts[i]) <= set(S2) for i in idx)
    print(f"PASS C5  (16,8,97), t = a = 4: 40 random double simplices W_S cap W_S' carry exactly 2(t+1) = 10 bad points, all of them facets of S or S'")
if __name__ == "__main__":
    C1(); C2(); C3(); C4(); C5()
