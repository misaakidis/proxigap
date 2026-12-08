"""Round note §389: Northcott-Liouville and the rank/Bezout mechanism; 4-swaps sealed at r for n <= 32 (about ten seconds).

Claims.
 (a) [P] Shadows.  A relation k at beta makes beta a root of P_k = X Q(X), deg Q = s-2, so every bad pole is the
     reduction of an algebraic point rho of degree <= phi(n)(s-2) and small height.  Under the fold rho -> rho^2,
     height doubles and degree halves, so the Liouville budget D*h is invariant.
 (b) [P] Separation for all s.  With W(Q) = sum_j ||c(Delta e_j)||^2 (integer coefficient norm),
     <log2|sigma Res(Q,Q')|> <= dd' + (d'/2) log2 W(Q) + (d/2) log2 W(Q')  (roots, Landau M <= ||.||_2, Jensen,
     Parseval).  The cofactor case (common root in characteristic 0, Q = Gq) obeys the same bound since M is
     multiplicative and prod_sigma M(sigma G) >= 1 (Gauss's lemma; class number 1 for Q(zeta_32)).
 (c) [P]+[T] 4-swaps: exhaustive W_max = 48 at n = 16 (here) and n = 32 (scratch run 2026-12-09), so
     16 (4 + 2 log2 48) = 242.7 < log2 r: at r, 4-swap coincidences equal the characteristic-0 ones for n <= 32.
 (d) [P] Rank/Bezout.  Relations at beta are the swap-shaped vectors of the largest rational subspace V in ker phi_beta;
     V lies in the kernel iff beta is a common root of the basis polynomials, at most s poles per subspace.  A rank-k
     kernel is free in characteristic 0 (structure) and costs k-1 resultant divisibilities otherwise, giving
     ~ s r lambda^k accidental poles: the Poisson extreme values.
 (e) [T] n = 16, p = 12289, swaps of length <= 4: at every heavy pole (21 relations, rank 7) all 210 relation pairs share
     a root over C (0 accidents); accidents are diffuse (scratch run: 3,675 structural and 3,182 accidental pairs on
     1,500 poles, about 35% below the ideal-gas count (E N)^2/2 at this small prime).
"""
import itertools, math, random
import numpy as np

LOG2R = 254.86


def wmax(n):
    h = n // 2; subs = list(itertools.combinations(range(n), 4))
    def ev(t, j):
        c = np.zeros(h, np.int64)
        for cb in itertools.combinations(t, j):
            e = sum(cb) % n; c[e % h] += 1 if e < h else -1
        return c
    E = {j: np.array([ev(t, j) for t in subs]) for j in (1, 2, 3)}
    S = np.array(subs); cls = S.sum(1) % n; mask = (np.left_shift(np.int64(1), S.astype(np.int64))).sum(1); best = 0
    for c in range(n):
        idx = np.nonzero(cls == c)[0]; I, J = np.triu_indices(len(idx), 1); I, J = idx[I], idx[J]
        ok = (mask[I] & mask[J]) == 0; I, J = I[ok], J[ok]
        best = max(best, int(sum(((E[j][I] - E[j][J]) ** 2).sum(1) for j in (1, 2, 3)).max()))
    return best


def kernel_test(p=12289, n=16, S=4, npoles=300):
    m = p - 1; g = next(g for g in range(2, p) if all(pow(g, m // q, p) != 1 for q in (2, 3)))
    lg = {pow(g, e, p): e for e in range(p - 1)}; lab = [pow(g, i * (p - 1) // n, p) for i in range(n)]
    shapes = [(A, B) for s in range(2, S + 1) for A in itertools.combinations(range(n), s)
              for B in itertools.combinations([i for i in range(n) if i not in A], s) if A < B]
    SH = np.zeros((len(shapes), n), np.int64)
    for t, (A, B) in enumerate(shapes): SH[t, list(A)] = 1; SH[t, list(B)] = -1
    grp = (SH * np.arange(n)).sum(1) % n; z = np.exp(2j * np.pi / n); QC = {}
    def Q(t):
        if t not in QC:
            A, B = shapes[t]; q = np.poly(z ** np.array(A)) - np.poly(z ** np.array(B)); QC[t] = np.trim_zeros(q[:-1], 'f')
        return QC[t]
    def share(t, u):
        return any(abs(np.polyval(Q(u), x)) < 1e-8 * max(1, abs(x)) ** len(Q(u)) for x in np.roots(Q(t)))
    random.seed(5); poles = random.sample([b for b in range(2, p) if pow(b, 2 * n, p) != 1], npoles)
    heavy = []; acc = 0
    for b in poles + [12169, 9430]:
        L = np.array([lg[(b - y) % p] for y in lab], np.int64); val = (SH @ L) % (p - 1)
        rel = list(np.nonzero((val == 0) & (grp == 0))[0])
        a = sum(1 for t, u in itertools.combinations(rel, 2) if not share(t, u)); acc += a
        if len(rel) >= 15:
            heavy.append((len(rel), np.linalg.matrix_rank(SH[rel].astype(float)), a))
    return heavy, acc


if __name__ == "__main__":
    w16 = wmax(16); print("(c) W_max(n=16) =", w16); assert w16 == 48
    assert 16 * (4 + 2 * math.log2(48)) < LOG2R and 32 * (4 + 2 * math.log2(48)) > LOG2R
    heavy, acc = kernel_test(); print("(e) heavy poles (relations, rank, accidental pairs):", heavy, " accidental pairs overall:", acc)
    assert heavy and all(c == 21 and k == 7 and a == 0 for c, k, a in heavy) and acc > 0
    print("All asserts pass.  The prize is not proved.")
