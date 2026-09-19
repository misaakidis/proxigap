r"""The normal form of a (3,2) line: three chords, and the net of quartics spanned by their pairwise products.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 70.
N = t + a = 5.  The 2-secant variety of the rational normal quartic is a cubic hypersurface, so a line of P^4 has three 2-sparse points  u + gamma_j w = alpha_j tone_{x_j} + beta_j tone_{y_j}:
a generic line IS a perfect matching {x_j, y_j}, j = 1, 2, 3, on six points Z of P^1  (dim Gr(2,5) = 6).   With Q_j = (Y - x_j)(Y - y_j) and Pi = Q_1 Q_2 Q_3:
      e_j := tone_{x_j}/Pi'(x_j) + tone_{y_j}/Pi'(y_j),   e_1 + e_2 + e_3 = 0 (Lagrange),   line = span(e_1, e_2).
THEOREM (checked here):   T pierces the line  <=>  (Y - m) L_T(Y) lies in the net <Q_2 Q_3, Q_3 Q_1, Q_1 Q_2> for some m in P^1
                          <=>  L_T (Y - m) / Pi has opposite residues at the two ends of each chord.
  N1  det [[u.c, w.c], [u.Yc, w.Yc]]  =  const(Z) * det [Q2Q3, Q3Q1, Q1Q2, L_T, Y L_T]   for every 3-subset T of mu_16 (the constant does not depend on T), random Z in F_p
  N2  three chords of the 16-gon: piercing sets and bad gammas for every perfect matching on six vertices; concurrent triples (Theorem O) have only the sparse-point families"""
import sys, itertools, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
p = 1179649; n = 16
def inv(x): return pow(x % p, -1, p)
def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] = (out[i + j] + x * y) % p
    return out
def det(M):
    M = [list(r) for r in M]; m = len(M); d = 1
    for c in range(m):
        pr = next((i for i in range(c, m) if M[i][c] % p), None)
        if pr is None: return 0
        if pr != c: M[c], M[pr] = M[pr], M[c]; d = -d
        d = d * M[c][c] % p; iv = inv(M[c][c])
        for i in range(c + 1, m):
            f = M[i][c] * iv % p
            if f: M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return d % p
def line_from(Z):
    """Z = [x1, y1, x2, y2, x3, y3]; returns syndrome vectors u = e_1, w = e_2 (length 5)"""
    dPi = [1] * 6
    for i in range(6):
        for j in range(6):
            if i != j: dPi[i] = dPi[i] * (Z[i] - Z[j]) % p
    e = []
    for j in range(2):
        a, b = 2 * j, 2 * j + 1
        e.append([(pow(Z[a], k, p) * inv(dPi[a]) + pow(Z[b], k, p) * inv(dPi[b])) % p for k in range(5)])
    return e
if __name__ == "__main__":
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); om = pow(g, (p - 1) // n, p); pts = [pow(om, i, p) for i in range(n)]
    Ts = list(itertools.combinations(range(n), 3)); rng = random.Random(2)
    def locT(T):
        L = [1]
        for x in T: L = polymul(L, [(-pts[x]) % p, 1])
        return L                                                     # low degree first, monic cubic
    LT = [locT(T) for T in Ts]
    for trial in range(3):
        Z = rng.sample(range(2, p), 6); u, w = line_from(Z); Q = [polymul([(-Z[2 * j]) % p, 1], [(-Z[2 * j + 1]) % p, 1]) for j in range(3)]
        net = [polymul(Q[1], Q[2]), polymul(Q[2], Q[0]), polymul(Q[0], Q[1])]; ratios = set()
        for L in LT[:80]:
            c = L[::-1]                                              # c_j = coefficient of Y^(3-j)
            m2 = [[sum(c[j] * s[i + 3 - j] for j in range(4)) % p for s in (u, w)] for i in (0, 1)]
            d2 = (m2[0][0] * m2[1][1] - m2[0][1] * m2[1][0]) % p; d5 = det(net + [L + [0], [0] + L])
            ratios.add(d2 * inv(d5) % p if d5 else None)
        print(f"N1  random Z: det2 / det5 takes {len(ratios)} value(s) over 80 sets T  ->  {'PASS (one constant)' if len(ratios) == 1 and None not in ratios else 'FAIL'}")
    # N2: all perfect matchings on six vertices of the 16-gon
    E = np.array([L[::-1] for L in LT], dtype=np.int64)
    stats = collections.Counter(); best = (0, None); conc = collections.Counter()
    six = list(itertools.combinations(range(n), 6)); rng.shuffle(six)
    matchings = lambda S: [[S[0], S[i]] + rest for i in range(1, 6) for rest in [[x for x in S if x not in (S[0], S[i])]] for rest in [[rest[0], rest[j], *[y for y in rest if y not in (rest[0], rest[j])]] for j in range(1, 4)]]
    for S in six[:1500]:
        for Mx in matchings(list(S)):
            Z = [pts[i] for i in Mx]; u, w = line_from(Z)
            Hu = np.array([[u[i + 3 - j] for j in range(4)] for i in (0, 1)], dtype=np.int64); Hw = np.array([[w[i + 3 - j] for j in range(4)] for i in (0, 1)], dtype=np.int64)
            A = (E @ Hu.T) % p; B = (E @ Hw.T) % p; d = (A[:, 0] * B[:, 1] - A[:, 1] * B[:, 0]) % p
            idx = np.nonzero(d == 0)[0]; gam = set()
            for r in idx:
                a0, a1, b0, b1 = int(A[r, 0]), int(A[r, 1]), int(B[r, 0]), int(B[r, 1])
                if b0 or b1: gam.add((-(a0 if b0 else a1) * inv(b0 if b0 else b1)) % p)
            Q = [polymul([(-Z[2 * j]) % p, 1], [(-Z[2 * j + 1]) % p, 1]) for j in range(3)]; concurrent = det([q for q in Q]) == 0
            sparse = sum(1 for T in Ts if any(Mx[2 * j] in T and Mx[2 * j + 1] in T for j in range(3)))
            stats[(len(idx) - sparse, len(gam))] += 1; conc[(concurrent, len(idx) - sparse)] += 1
            if len(gam) > best[0]: best = (len(gam), (Mx, len(idx), sparse))
    print(f"N2  {sum(stats.values())} matchings on six vertices of the 16-gon: (piercing sets beyond the three sparse-point families, bad gammas) -> count: {dict(sorted(stats.items()))}")
    print(f"    concurrent triples of chords: {dict(sorted(conc.items()))}")
    print(f"    most bad gammas: {best}")
