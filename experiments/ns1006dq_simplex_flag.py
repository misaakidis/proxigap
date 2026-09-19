r"""The simplices in the lattice, seen in the horizon: the face flag and its depth spectrum.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 154.
A pair-free set with positions A (|A| = t) is a simplex, a face of the orthoplex in Z^h; its faces are the subsets S; e_1(S) is the vertex sum.  In the horizon
(mod 2, q = 1 + w) the map S -> e_1(S) = sum_{a in S} q^a is F_2-LINEAR on the face lattice 2^A = F_2^A (symmetric difference -> sum).
  F1  the flag: faces of depth >= k form a subspace; there are exactly t distinct face depths J(A) = {j_0 < ... < j_(t-1)} (the pivots of the Lucas rows of A),
      2^(t-1-i) faces have depth j_i, and the deepest face is UNIQUE
  F2  J(A) = {0, 1, ..., t-1} iff det[C(a, i)]_(i<t) is odd iff sum_{a<b} v_2(a-b) = sum_{i<t} v_2(i!) (A is 2-adically as equidistributed as an arc)
  F3  THEOREM  sum J(A) <= Omega(A) = sum_{a<b} 2^(v_2(a-b)).  Proof: D(w_1..w_t) = det[(1 + w_i)^a] has order exactly sum J(A) at the origin (after an F_2-change of basis
      its lowest form is the alternant det[w_i^(j_m)] != 0); on the curve w_i = q^i - 1 (i = 0..t-1), where every coordinate has order >= 1, it restricts to the
      Vandermonde prod_{a<b} (q^b - q^a), of order Omega(A).   Exhaustive on all 65 519 subsets of Z/16 (equality iff t = 2), random subsets of Z/64 and Z/256
  F4  the proof's first step checked symbolically for t = 3: the lowest-degree form of D over F_2 has degree sum J(A)
  F5  THE FOLD RECURSION (a second proof, and the exact slack).  A = 2A_0 u (2A_1 + 1):  J(A) = 2 (J(A_0) u J(A_1))  u  (2 (J(A_0) n J(A_1)) + 1),  J({a}) = {0}.
      Proof: sum_{S} q^a = f^2 + q g^2 = (f+g)^2 + w g^2 has depth min(2v(f+g), 2v(g)+1), whose half is min(v(f), v(g)); a level k occurs twice iff it occurs in both children.
      Hence J(A) depends only on the 2-adic tree of A (invariant under a -> ua + c, u odd; J(2A) = 2J(A)), and
      Omega(A) - sum J(A) = sum over the nodes of the tree of 2^level (t_0 t_1 - |J_0 n J_1|) >= 0, with equality iff t <= 2
  F6  THE CUBES.  k in J(A)  <=>  A contains a k-cube: 2^wt(k) points a_eps with v_2(a_eps - a_eps') = min{i in supp(k): eps_i != eps'_i}
      (evaluate the tree with AND at the levels where k has a 1 and OR elsewhere); the cube is a face of depth exactly k, and J(k-cube) = {submasks of k}.
      Corollary: the support bound of section 137 for first records (a face of s points has depth <= h(1 - 2^(-floor(log2 s))), regular polygons extremal)
  F7  the depth of the whole simplex is a tree function: d(A) = 2 min(d_0, d_1) + [d_0 = d_1]  (d(point) = 0, d(empty) = infinity)
  F8  THE CARRY.  v(e_j(A)) = d(odd part of the j-fold restricted sumset of A): a record is the first record of a sumset, and the carry enters only through the integer
      addition that forms it.  So the first record is a function of the 2-adic tree (the ultrametric) alone, and the higher records are NOT:
      {0,1,2,5} and {0,2,3,7} have the same tree and v(e_2) = 4, 6  (tree automorphisms that are not affine change 21 796 of 350 512 profiles in Z/16, t <= 8)
  F9  [measured] the total depth D = sum_{0<j<t} v(e_j) on the tree classes of Z/16, t <= 10: 186 classes, D constant on 157 of them; max D = Omega on 14 classes only
      (t = 2: all 4, t = 4: 9 of 14, t = 8: one class, two points in every class mod 4 and J = {0,...,6,8}, where D takes the values 32..52;
      the arc class J = {0..7} has D = 44 < Omega = 48)
"""
import itertools, random, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def qpow(v):
    x = 1; b = 0
    while v:
        if v & 1: x ^= x << (1 << b)
        v >>= 1; b += 1
    return x
def spectrum(A):
    piv = {}
    for a in A:
        x = qpow(a)
        while x:
            l = (x & -x).bit_length() - 1
            if l in piv: x ^= piv[l]
            else: piv[l] = x; break
    return sorted(piv)
omega = lambda A: sum(((a - b) & -(a - b)) for a, b in itertools.combinations(A, 2))
def F1():
    rng = random.Random(1)
    for _ in range(200):
        t = rng.randrange(2, 10); A = rng.sample(range(32), t); J = spectrum(A); assert len(J) == t
        depth = {}
        for m in range(1, 1 << t):
            x = 0
            for i in range(t):
                if m >> i & 1: x ^= qpow(A[i])
            depth[m] = (x & -x).bit_length() - 1
        cnt = {}
        for m, d in depth.items(): cnt[d] = cnt.get(d, 0) + 1
        assert sorted(cnt) == J and all(cnt[J[i]] == 1 << (t - 1 - i) for i in range(t))
        for k in J:                                                          # faces of depth >= k: closed under symmetric difference
            F = [m for m, d in depth.items() if d >= k]; Fs = set(F) | {0}
            assert all((x ^ y) in Fs for x in F[:20] for y in F[:20])
    print("PASS F1  200 random simplices in Z/32: exactly t face depths, 2^(t-1-i) faces at the i-th one, a unique deepest face; faces of depth >= k form a subspace")
def F2():
    cnt = 0
    for t in range(2, 6):
        for A in itertools.combinations(range(16), t):
            M = [[math.comb(a, i) % 2 for i in range(t)] for a in A]; det = 1; M2 = [r[:] for r in M]
            for c in range(t):
                pr = next((r for r in range(c, t) if M2[r][c]), None)
                if pr is None: det = 0; break
                M2[c], M2[pr] = M2[pr], M2[c]
                for r in range(c + 1, t):
                    if M2[r][c]: M2[r] = [x ^ y for x, y in zip(M2[r], M2[c])]
            v2 = lambda x: (x & -x).bit_length() - 1
            bhar = sum(v2(b - a) for a, b in itertools.combinations(A, 2)) == sum(v2(math.factorial(i)) for i in range(1, t))
            assert (spectrum(A) == list(range(t))) == bool(det) == bhar; cnt += 1
    print(f"PASS F2  J(A) = {{0..t-1}}  <=>  det[C(a,i)] odd  <=>  sum v_2(a-b) = sum v_2(i!)   ({cnt} subsets of Z/16, t <= 5)")
def F3():
    eq = tot = 0
    for t in range(2, 17):
        for A in itertools.combinations(range(16), t):
            s, Om = sum(spectrum(A)), omega(A); assert s <= Om; tot += 1
            if s == Om: eq += 1; assert t == 2
    rng = random.Random(3); worst = 0.0
    for n in (64, 256):
        for _ in range(3000):
            A = rng.sample(range(n), rng.randrange(2, 24)); s, Om = sum(spectrum(A)), omega(A); assert s <= Om; worst = max(worst, s / Om)
    print(f"PASS F3  sum J(A) <= Omega(A): all {tot} subsets of Z/16 (equality in {eq}, exactly the pairs), 6000 random subsets of Z/64 and Z/256 (largest ratio {worst:.3f})")
def F4():
    import sympy
    w = sympy.symbols('w1 w2 w3')
    for A in ((0, 1, 2), (0, 2, 4), (1, 3, 7), (0, 4, 5), (2, 6, 10)):
        D = sympy.Matrix([[(1 + wi) ** a for wi in w] for a in A]).det().expand()
        P = sympy.Poly(D, *w, modulus=2); low = min(sum(m) for m in P.monoms()) if not P.is_zero else None
        assert low == sum(spectrum(A)), (A, low, spectrum(A))
    print("PASS F4  t = 3: the lowest-degree form of det[(1 + w_i)^a] over F_2 has degree sum J(A)  (5 simplices)")
def Jrec(A):
    A = sorted(set(A))
    if len(A) <= 1: return set([0] * len(A))
    J0, J1 = Jrec([a >> 1 for a in A if not a & 1]), Jrec([a >> 1 for a in A if a & 1])
    return {2 * k for k in J0 | J1} | {2 * k + 1 for k in J0 & J1}
def slack(A, lev=0):
    A = sorted(set(A))
    if len(A) <= 1: return 0
    A0, A1 = [a >> 1 for a in A if not a & 1], [a >> 1 for a in A if a & 1]
    return (len(A0) * len(A1) - len(Jrec(A0) & Jrec(A1)) << lev) + slack(A0, lev + 1) + slack(A1, lev + 1)
def drec(A):
    if len(A) == 0: return None
    if len(A) == 1: return 0
    d0, d1 = drec([a >> 1 for a in A if not a & 1]), drec([a >> 1 for a in A if a & 1])
    if d0 is None: return 2 * d1
    if d1 is None: return 2 * d0
    return 2 * min(d0, d1) + (d0 == d1)
def F5():
    tot = 0
    for t in range(1, 17):
        for A in itertools.combinations(range(16), t):
            J = spectrum(A); assert set(J) == Jrec(A) and omega(A) - sum(J) == slack(A); tot += 1
            x = 0
            for a in A: x ^= qpow(a)
            assert (x & -x).bit_length() - 1 == drec(A)
    rng = random.Random(5)
    for _ in range(3000):
        n = rng.choice((64, 256, 1024)); A = rng.sample(range(n), rng.randrange(1, 40)); J = spectrum(A)
        assert set(J) == Jrec(A) and omega(A) - sum(J) == slack(A)
        u, c = 2 * rng.randrange(n) + 1, rng.randrange(n)
        assert spectrum([(u * a + c) % n for a in A]) == J and spectrum([2 * a for a in A]) == [2 * j for j in J]
        x = 0
        for a in A: x ^= qpow(a)
        assert (x & -x).bit_length() - 1 == drec(A)
    print(f"PASS F5  fold recursion J(A) = 2(J_0 u J_1) u (2(J_0 n J_1) + 1), exact slack Omega - sum J = sum_nodes 2^lev (t_0 t_1 - |J_0 n J_1|), affine invariance, J(2A) = 2J(A): all {tot} subsets of Z/16, 3000 random in Z/64..Z/1024")
    print("PASS F7  the depth of the whole simplex is the tree function d = 2 min(d_0, d_1) + [d_0 = d_1]  (same sets)")
def is_cube(B, k):
    sup = [i for i in range(k.bit_length()) if k >> i & 1]
    if len(B) != 1 << len(sup): return False
    groups = [list(B)]                                                       # at each level of supp(k) every class must split evenly, elsewhere not at all
    for i in range(k.bit_length()):
        ng = []
        for g in groups:
            g0, g1 = [a for a in g if not a >> i & 1], [a for a in g if a >> i & 1]
            if k >> i & 1:
                if len(g0) != len(g1): return False
                ng += [g0, g1]
            else:
                if g0 and g1: return False
                ng.append(g0 or g1)
        groups = ng
    return all(len(g) == 1 for g in groups)
def F6():
    n = 16; cubes = {}
    for k in range(n):
        s = 1 << bin(k).count("1")
        cubes[k] = [B for B in itertools.combinations(range(n), s) if is_cube(B, k)]
        for B in cubes[k][:200]:
            x = 0
            for a in B: x ^= qpow(a)
            assert (x & -x).bit_length() - 1 == k and spectrum(B) == [m for m in range(k + 1) if m & k == m]
    rng = random.Random(6); cnt = 0
    for _ in range(1500):
        A = set(rng.sample(range(n), rng.randrange(1, 13))); J = set(spectrum(sorted(A)))
        for k in range(n): assert (k in J) == any(set(B) <= A for B in cubes[k]); cnt += 1
    # corollary (section 137): a face with s points has depth <= h(1 - 2^-floor(log2 s)) inside Z/h
    h = 16
    for t in range(1, 9):
        for A in itertools.combinations(range(h), t):
            assert drec(list(A)) <= h - (h >> (t.bit_length() - 1))
    print(f"PASS F6  k in J(A) <=> A contains a k-cube (ultrametric copy of the cube with levels supp(k)): {cnt} tests in Z/16; a k-cube has depth exactly k and spectrum = submasks of k; support bound of section 137 re-derived")
def F8():
    from ns1006cc_routh import records, ordw
    rng = random.Random(8); cnt = 0
    for _ in range(400):
        t = rng.randrange(2, 9); A = rng.sample(range(32), t); e = records(A)
        for j in range(1, t + 1):
            mult = {}
            for S in itertools.combinations(A, j): mult[sum(S)] = mult.get(sum(S), 0) ^ 1
            assert ordw(e[j]) == drec([x for x, m in mult.items() if m]); cnt += 1
    P, Q = records([0, 1, 2, 5]), records([0, 2, 3, 7])
    assert Jrec([0, 1, 2, 5]) == Jrec([0, 2, 3, 7]) and (ordw(P[2]), ordw(Q[2])) == (4, 6) and ordw(P[1]) == ordw(Q[1])
    print(f"PASS F8  v(e_j(A)) = d(odd part of the j-fold sumset) ({cnt} records); the first record is a tree function, the second is not: {{0,1,2,5}}, {{0,2,3,7}} (same tree) have v(e_2) = 4, 6")
def F9():
    from ns1006cc_routh import records, ordw
    def canon(A, lev=0):
        if lev == 4 or not A: return len(A)
        return tuple(sorted((canon([a >> 1 for a in A if not a & 1], lev + 1), canon([a >> 1 for a in A if a & 1], lev + 1)), key=repr))
    cls = {}
    for t in range(2, 11):
        for A in itertools.combinations(range(16), t):
            if A[0]: continue                                                # translation is a tree automorphism and preserves D
            cls.setdefault((t, canon(A)), []).append((sum(ordw(x) for x in records(A)[1:-1]), A))
    const = sum(1 for L in cls.values() if len({d for d, _ in L}) == 1)
    tight = {}
    for (t, c), L in cls.items():
        if max(L)[0] == omega(L[0][1]): tight[t] = tight.get(t, 0) + 1
        assert max(L)[0] <= omega(L[0][1])
    assert (len(cls), const, tight) == (186, 157, {2: 4, 4: 9, 8: 1}), (len(cls), const, tight)
    L = next(L for (t, c), L in cls.items() if t == 8 and max(L)[0] == omega(L[0][1]))
    assert spectrum(L[0][1]) == [0, 1, 2, 3, 4, 5, 6, 8] and sorted({d for d, _ in L}) == [32, 36, 40, 42, 44, 48, 52]
    print("PASS F9  tree classes of Z/16, t <= 10: 186, D constant on 157; max D = Omega on 14 (t = 2: 4, t = 4: 9, t = 8: one class, J = {0,...,6,8}, D in {32,...,52})")
if __name__ == "__main__":
    F1(); F2(); F3(); F4(); F5(); F6(); F8(); F9()
