r"""The toy maximin game at (n, k) = (16, 8): what is solved, what is bracketed.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 132.
N = 8 syndromes, rung a, t = 8 - a errors.  A SIMPLEX is W_S with |S| = t + 1 (codimension a - 1): a line inside it has t + 1 bad points, one per facet S \ {x}
(the basis gamma = -a_x/b_x in which position x is invisible, section 122).  Lines are counted projectively (the point w included), over a large split prime so that
aliases are negligible (p = 1179649), and re-checked at other primes.
  T1  every rung: a random line inside one simplex has exactly t + 1 bad points; the best two-term line has 0, 0, 0, 4, 4, 40 at a = 7, ..., 2
      => V(a) = t + 1 for a >= 5 (point spectrum, section 64: at most t + 1), attained by a simplex
  T2  a = 4: a line in two disjoint simplices has exactly 2(t+1) = 10 bad points (sample here; ALL 630 630 rotation classes of disjoint pairs were run at p = 97 (10 min,
      scratch): 630 590 lines with 10 and 40 with 11, and those 40 are aliases: 10 at p = 193 and 1179649).  Bracket: 10 <= V(4) <= 16 (spectral curve, section 64)
  T3  a = 3: three generic simplices give 18; there is a line lying in FOUR simplices -- 24 bad points, identical at three primes, every certificate a facet, and the
      configuration has no affine symmetry: an exact family beyond every dimension count
  T4  a = 2: the best lines found by local search lie in 26 and in 132 hyperplanes W_S and carry 104 and 206 bad points (two primes each)
"""
import sys, itertools, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom, nullspace
n, k = 16, 8; N = n - k; P = 1179649
def rec_rows(S, pts, p):
    c = [1]
    for i in S:
        x = pts[i]; c = [((c[j - 1] if j > 0 else 0) - x * (c[j] if j < len(c) else 0)) % p for j in range(len(c) + 1)]
    m = len(S); return [[c[j - i] if 0 <= j - i <= m else 0 for j in range(N)] for i in range(N - m)]
def line_of(simp, pts, p):
    rows = []
    for S in simp: rows += rec_rows(S, pts, p)
    return nullspace(rows, p)
def bad_points(D, u, w):
    g, idx, ca = D.cert(u, w, detail=True); out = collections.defaultdict(list)
    for gg, i in zip(g.tolist(), idx.tolist()): out[gg].append(D.Ts[i])
    Lu, Lw = D.L(u), D.L(w)
    for i in np.nonzero((Lw == 0).all(axis=1) & (Lu != 0).any(axis=1))[0]: out['inf'].append(D.Ts[i])
    return out, ca
def main():
    rng = random.Random(3); doms = {}
    for a in (7, 6, 5, 4, 3, 2):
        D = doms[a] = Dom(n, P, k, a); t = D.t; pts = D.pts
        for _ in range(10):
            S = tuple(sorted(rng.sample(range(n), t + 1))); ns = line_of([S], pts, P)
            co = [[rng.randrange(P) for _ in ns] for _ in range(2)]
            u, w = ([sum(c * v[i] for c, v in zip(cc, ns)) % P for i in range(N)] for cc in co)
            bp, ca = bad_points(D, u, w); assert len(bp) == t + 1 and ca == 0
        best = 0
        for i, j in itertools.combinations(range(N), 2):
            u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1; best = max(best, len(bad_points(D, u, w)[0]))
        assert best == {7: 0, 6: 0, 5: 0, 4: 4, 3: 4, 2: 40}[a]
    print("PASS T1  one simplex gives t + 1 bad points at every rung (a = 7..2); best two-term lines: 0, 0, 0, 4, 4, 40.  V(a) = t + 1 for a >= 5")
    D = doms[4]; pts = D.pts
    for _ in range(300):
        S = rng.sample(range(n), 10); ns = line_of([tuple(sorted(S[:5])), tuple(sorted(S[5:]))], pts, P); assert len(ns) == 2
        bp, ca = bad_points(D, ns[0], ns[1]); assert len(bp) == 10 and ca == 0
    ex = ((0, 1, 3, 4, 9), (6, 8, 10, 13, 15)); out = []
    for p in (97, 193):
        Dp = Dom(n, p, k, 4); ns = line_of(list(ex), Dp.pts, p); out.append(len(bad_points(Dp, ns[0], ns[1])[0]))
    assert out == [11, 10]
    print("PASS T2  a = 4: 300 random double simplices carry exactly 10 bad points; the 11-point lines of the exhaustive run at p = 97 are aliases (10 at p = 193)")
    F = [(0, 1, 8, 10, 12, 15), (0, 3, 6, 10, 11, 13), (1, 4, 6, 9, 13, 14), (2, 6, 7, 8, 13, 15)]
    for p in (12289, P):
        Dp = Dom(n, p, k, 3) if p != P else doms[3]; ns = line_of(F[:3], Dp.pts, p); assert len(ns) == 2
        assert all(sum(r[j] * v[j] for j in range(N)) % p == 0 for v in ns for r in rec_rows(F[3], Dp.pts, p))            # the line lies in the fourth simplex too
        bp, ca = bad_points(Dp, ns[0], ns[1]); assert len(bp) == 24 and ca == 0 and all(any(set(T) <= set(S) for S in F) for L in bp.values() for T in L)
    fam = {frozenset(S) for S in F}
    assert [(g, c) for g in range(1, 16, 2) for c in range(16) if {frozenset((g * x + c) % 16 for x in S) for S in F} == fam] == [(1, 0)]
    gen = collections.Counter()
    for _ in range(60):
        simp = [tuple(sorted(rng.sample(range(n), 6))) for _ in range(3)]; ns = line_of(simp, doms[3].pts, P)
        if len(ns) == 2: gen[len(bad_points(doms[3], ns[0], ns[1])[0])] += 1
    assert max(gen) == 18
    print(f"PASS T3  a = 3: a line in four simplices with 24 bad points (two primes, all certificates facets, no affine symmetry); random triples of simplices: at most 18 ({gen[18]} of {sum(gen.values())})")
    for simp, want, nh in (([(0, 1, 6, 7, 10, 11, 15), (0, 1, 3, 4, 6, 7, 13), (1, 2, 3, 4, 7, 9, 15), (0, 2, 4, 5, 10, 14, 15), (0, 2, 4, 9, 10, 11, 14), (0, 3, 4, 7, 8, 13, 15)], 104, 26),
                           ([(0, 4, 7, 9, 12, 13, 14), (0, 3, 4, 6, 7, 9, 14), (0, 2, 5, 6, 7, 11, 12), (3, 9, 10, 11, 13, 14, 15), (0, 2, 4, 6, 7, 10, 14), (0, 3, 7, 10, 11, 13, 15)], 206, 132)):
        for p in (12289, P):
            Dp = Dom(n, p, k, 2) if p != P else doms[2]; ns = line_of(simp, Dp.pts, p); assert len(ns) == 2
            assert len(bad_points(Dp, ns[0], ns[1])[0]) == want
        hyper = sum(1 for S in itertools.combinations(range(n), 7) if all(sum(r * v[j] for j, r in enumerate(rec_rows(S, doms[2].pts, P)[0])) % P == 0 for v in ns))
        assert hyper == nh
    print("PASS T4  a = 2: lines lying in 26 and in 132 hyperplanes W_S carry 104 and 206 bad points (same at two primes); best two-term line: 40")
if __name__ == "__main__":
    main()
