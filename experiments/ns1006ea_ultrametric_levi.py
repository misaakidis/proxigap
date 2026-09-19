r"""Trees are ultrametrics, ultrametrics are strong antichains, and Levi graphs.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 164.
  UL1  ULTRAMETRIC = TREE = LAMINAR, AT EVERY PRIME.  For any N and any prime l | N the l-adic size of the chords, v_l N(zeta^a - zeta^b), is an ultrametric valuation on Z/N
       (isosceles), positive exactly when zeta^(a-b) has l-power order: at l the N-gon is a FOREST of N / l^(a_l) l-ary trees of depth a_l; chords of composite order are
       units -- far at every finite place.  N = 2^m: one binary tree at 2, a star at every odd prime.    (N = 12, 16, 24, 27, 36)
  UL2  STRONG ANTICHAINS.  Balls are nested or disjoint, so every antichain of balls is STRONG (pairwise disjoint).  Subsets T of the 2^m-gon <-> sibling-free antichains
       of the tree <-> reduced PREFIX CODES (codeword = the low bits of a maximal ball); the density t/n is the KRAFT SUM; there are 2^(2^m) of them;
       a hole is the UNARY code (one codeword of every length), a pair-free set is a code with all words of full length and no two siblings
  UL3  LEVI GRAPHS.  (a) a family of blocks is laminar iff its Levi graph has no induced path point-block-point-block-point: balls yes, arcs no.
       (b) the Fano plane (w) of the octagon's horizon (section 162) has the HEAWOOD graph as Levi graph (14 vertices, cubic, girth 6); the depth flag is one EDGE of it,
       and the 64 depth-preserving collineations act on it through the stabiliser of that edge, of order 8
  UL4  THE FOUR-SIMPLEX LINE OF SECTION 132 EXPLAINED.  The locators of three of its four simplices are linearly dependent: they share the pair {6, 13} and their residual quartics
       {0,3,10,11}, {1,4,9,14}, {2,7,8,15} are three fibres of ONE PENCIL.  Census of pencils of degree d with three fibres inside the 16-gon: d = 3: 64 (2 affine orbits);
       d = 4: 72 (5 orbits: 2 periodic, 2 folds of Theorem-O triple points of the octagon, 1 sporadic -- the one of the four-simplex line).
       LEAF BALANCE: if A, B, C are fibres of one pencil then sum_{a in A} leaf(x - a) - sum_{b in B} leaf(x - b) is constant for x in C (cyclically) -- necessary by the
       multiplicative independence of the odd chords [P]; at n = 16 it is also SUFFICIENT: exactly 64 and 72 balanced triples, the same sets [measured]
"""
import sys, os, itertools, collections, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006a_section_free_frame import nullspace
from ns1006du_defect_series import cliques
from ns1006dy_incidence_inversive import leaf
def UL1():
    import sympy
    for N in (12, 16, 24, 27, 36):
        phi = sympy.totient
        for l in sympy.primefactors(N):
            def val(a, b):
                k = N // math.gcd((a - b) % N, N); c = int(sympy.cyclotomic_poly(k, 1)); v = 0
                while c % l == 0: c //= l; v += 1
                return sympy.Rational(v * int(phi(N)), int(phi(k)))                     # l-adic valuation of the norm of the chord
            V = {(a, b): val(a, b) for a in range(N) for b in range(N) if a != b}
            for a, b, c in itertools.combinations(range(N), 3):
                s = sorted((V[(a, b)], V[(b, c)], V[(a, c)])); assert s[0] == s[1]      # isosceles: the two smallest valuations agree
            al = 0
            while N % l ** (al + 1) == 0: al += 1
            comp = {a: frozenset(b for b in range(N) if b == a or V[(a, b)] > 0) for a in range(N)}
            assert len(set(comp.values())) == N // l ** al and all(len(c) == l ** al for c in comp.values())
            for a in range(N):
                for b in range(N):
                    if a != b: assert (V[(a, b)] > 0) == (sympy.primefactors(N // math.gcd((a - b) % N, N)) == [l])    # close at l <=> the chord has l-power order
    print("PASS UL1  at every prime l | N the chord valuations are an ultrametric; the N-gon is a forest of N/l^a l-ary trees, chords of composite order are units  (N = 12, 16, 24, 27, 36)")
def UL2():
    m = 4; n = 1 << m; cnt = 0; codes = set()
    for mask in range(1 << n):
        T = [a for a in range(n) if mask >> a & 1]; cl = cliques(T, n)
        words = []
        for a, s in cl:
            L = m - (s.bit_length() - 1); words.append(format(a % (1 << L), f"0{L}b")[::-1] if L else "")          # low bits first
        assert all(not (x != y and y.startswith(x)) for x in words for y in words)                                   # prefix-free = antichain = strong antichain
        assert not any(x[:-1] == y[:-1] and x != y for x in words for y in words if x and y)                         # reduced: no two siblings
        assert sum(2.0 ** -len(wd) for wd in words) == len(T) / n; codes.add(frozenset(words)); cnt += 1
    assert len(codes) == 1 << n
    hole = cliques([a for a in range(0, n, 1) if a != 0], n); assert sorted(s for _, s in hole) == [1, 2, 4, 8]      # the unary code: one word of every length
    # 3-adic: balls of Z/27 are nested or disjoint
    balls = [frozenset(a for a in range(27) if a % 3 ** i == c) for i in range(4) for c in range(3 ** i)]
    assert all(A <= B or B <= A or not (A & B) for A in balls for B in balls)
    print(f"PASS UL2  subsets of the 16-gon <-> reduced prefix codes (all {cnt}, distinct), Kraft sum = density; a hole is the unary code; balls are nested or disjoint (2-adic, 3-adic): antichains are strong")
def UL3():
    def laminar_by_levi(blocks):
        for B, C in itertools.combinations(blocks, 2):
            if (B - C) and (B & C) and (C - B): return False                                                          # induced path x - B - y - C - z
        return True
    n = 16; balls = [frozenset(a for a in range(n) if a % (1 << i) == c) for i in range(5) for c in range(1 << i)]
    arcs = [frozenset((c + j) % n for j in range(L)) for L in (2, 3, 4) for c in range(n)]
    assert laminar_by_levi(balls) and not laminar_by_levi(arcs)
    pts = [x for x in range(1, 16) if x % 2 == 0]; assert len(pts) == 7                                               # the ideal (w): bit 0 (the constant term) is zero
    lines = {frozenset((a, b, a ^ b)) for a, b in itertools.combinations(pts, 2)}; assert len(lines) == 7
    adj = {('p', x): {('l', L) for L in lines if x in L} for x in pts}; adj.update({('l', L): {('p', x) for x in L} for L in lines})
    assert len(adj) == 14 and all(len(v) == 3 for v in adj.values())
    def girth():
        best = 99
        for s in adj:
            dist = {s: 0}; par = {s: None}; q = [s]
            for u in q:
                for v in adj[u]:
                    if v not in dist: dist[v] = dist[u] + 1; par[v] = u; q.append(v)
                    elif par[u] != v: best = min(best, dist[u] + dist[v] + 1)
        return best
    assert girth() == 6
    depth = {x: (x & -x).bit_length() - 1 for x in range(1, 16)}; flag_pt = 8; flag_ln = frozenset(x for x in pts if depth[x] >= 2); assert flag_ln in lines and flag_pt in flag_ln
    def apply(M, x): return sum((bin(M[i] & x).count("1") & 1) << i for i in range(4))
    induced = set()
    for rows in itertools.product(range(16), repeat=4):
        img = {x: apply(rows, x) for x in range(1, 16)}
        if len(set(img.values())) != 15 or 0 in img.values(): continue
        if all(depth[img[x]] == depth[x] for x in img): induced.add(tuple(img[x] for x in pts))
    for perm in induced: assert perm[pts.index(8)] == 8 and frozenset(perm[pts.index(x)] for x in flag_ln) == flag_ln
    assert len(induced) == 8
    print("PASS UL3  laminar <=> no induced point-block-point-block-point path in the Levi graph (balls yes, arcs no); the Fano plane (w) has the Heawood graph (14, cubic, girth 6), the depth flag is one edge, its stabiliser has order 8")
def UL4():
    n = 16; p = 1179649; g = next(x for x in range(2, 50) if pow(x, (p - 1) // 2, p) != 1); z = pow(g, (p - 1) // n, p); X = [pow(z, k, p) for k in range(n)]
    def loc(T):
        L = [1]
        for k in T: L = [(a - X[k] * b) % p for a, b in zip(L + [0], [0] + L)]
        return L
    S = [(0, 1, 8, 10, 12, 15), (0, 3, 6, 10, 11, 13), (1, 4, 6, 9, 13, 14), (2, 6, 7, 8, 13, 15)]
    rel = nullspace([list(c) for c in zip(*[loc(T) for T in S])], p); assert len(rel) == 1 and int(rel[0][0]) == 0 and all(int(x) for x in rel[0][1:])
    Q = [tuple(k for k in T if k not in (6, 13)) for T in S[1:]]; assert len(nullspace([list(c) for c in zip(*[loc(T) for T in Q])], p)) == 1
    def canon(tr):
        return min(tuple(sorted(tuple(sorted((gg * k + c) % n for k in F)) for F in tr)) for gg in range(1, n, 2) for c in range(n))
    def census(d):
        found = set()
        for A in itertools.combinations(range(n), d):
            num = {}
            for k in range(n):
                if k in A: continue
                v = 1
                for a in A: v = v * (X[k] - X[a]) % p
                num[k] = v
            for B in itertools.combinations([k for k in range(A[0] + 1, n) if k not in A], d):
                vals = collections.defaultdict(list)
                for k in range(n):
                    if k in A or k in B: continue
                    den = 1
                    for b in B: den = den * (X[k] - X[b]) % p
                    vals[num[k] * pow(den, -1, p) % p].append(k)
                for ks in vals.values():
                    if len(ks) == d: found.add(frozenset((A, B, tuple(ks))))
        return found
    code = lambda v: sum(c << (8 * i) for i, c in enumerate(v))
    LF = [[code(leaf(x - a, n)) if x != a else None for a in range(n)] for x in range(n)]
    def balanced(d):
        sets = list(itertools.combinations(range(n), d)); D = {A: [sum(LF[x][a] for a in A) if x not in A else None for x in range(n)] for A in sets}; hits = set()
        for A in sets:
            for B in sets:
                if B[0] <= A[0] or set(A) & set(B): continue
                byv = collections.defaultdict(list)
                for x in range(n):
                    if D[A][x] is not None and D[B][x] is not None: byv[D[A][x] - D[B][x]].append(x)
                for xs in byv.values():
                    for C in itertools.combinations(xs, d):
                        if C[0] > B[0] and len({D[B][x] - D[C][x] for x in A}) == 1 and len({D[C][x] - D[A][x] for x in B}) == 1: hits.add(frozenset((A, B, C)))
        return hits
    out = {}
    for d in (3, 4):
        f = census(d); b = balanced(d); orbs = collections.Counter(canon(tuple(tr)) for tr in f); assert f == b; out[d] = (len(f), sorted(orbs.values(), reverse=True))
    assert out == {3: (64, [32, 32]), 4: (72, [32, 16, 16, 4, 4])}
    assert canon(tuple(Q)) == ((0, 1, 2, 9), (3, 11, 12, 14), (4, 6, 7, 15))
    print("PASS UL4  the four-simplex line: three of its simplices share {6,13} and their residual quartics are three fibres of one pencil (one linear relation among the four locators, coefficient 0 on the first)")
    print(f"         three-fibre pencils inside the 16-gon (count, affine orbit sizes): {out}; the leaf-balance criterion finds exactly the same sets")
if __name__ == "__main__":
    UL1(); UL2(); UL3(); UL4()
