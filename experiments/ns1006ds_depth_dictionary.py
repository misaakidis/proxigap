r"""Depth is folds, cliques, dimensions, orbits, octaves -- and a rung.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 156.
Horizon: F_2[[w]], q = 1 + w; positions in Z/h, h = 16.  A k-cube (section 154) has 2^wt(k) points branching exactly at the levels supp(k) of the 2-adic tree.
  DD1  CLIQUES   B is a k-cube  <=>  B is a clique of size 2^wt(k) (the maximum possible) in the graph G_S = {a ~ b : v_2(a-b) in S}, S = supp(k)     (all subsets of Z/16)
  DD2  FOLDS / OCTAVES   sum_{a in B} q^a = unit * prod_{i in S} (1 + q^(2^i)): the depth of a cube is the sum of the octaves 2^i of its folds;
       Omega(A) = sum of the depths of the 1-cubes (edges) of A;  for a k-cube  sum J = 2^(d-1) k  and  Omega = sum_r 2^(i_r) 2^(2d-r-2)
  DD3  EVERY FACE IS A SUM OF CUBES   one cube B_k in A for each k in J(A) is a basis of the face lattice F_2^A; the depth of a face is the SMALLEST cube of its expansion
  DD4  ORBITS   a k-cube is a simply transitive orbit of (Z/2)^wt(k) acting by isometries of the 2-adic tree (one flip per fold); the orbits of the ROTATIONS are
       the cubes on the top octaves, k = h - h/2^j (the regular polygons)
  DD5  DIMENSIONS   {depth >= k} is a subspace of F_2^h of codimension exactly k (the Pascal matrix [C(b,i)]_{i<k} has rank k mod 2): depth = number of independent conditions
  DD6  RUNGS   sigma_i(c) = sum_b c_b [b choose i]_zeta (q-binomial syndromes, in Z[zeta]).  Gauss:  S_s = sum_b c_b zeta^(sb) = sum_{i<=s} [s,i]_zeta zeta^C(i,2) prod_{l<=i}(zeta^l - 1) sigma_i,
       triangular, diagonal = q-factorials = pure powers of pi.  So   rung k at a prime P | p  (S_0..S_(k-1) = 0 mod P)  <=>  sigma_0..sigma_(k-1) = 0 mod P,   and
       depth >= k at 2  <=>  sigma_0..sigma_(k-1) = 0 mod pi   ([b choose i]_zeta = C(b,i) mod pi):  THE SAME k LINEAR FORMS READ AT TWO PLACES.
       The determinant of the change of basis has pi-adic valuation  sum_{l<k} (k-l) 2^(v_2(l)) = Omega(arc of length k): the energy of the window
"""
import sys, os, itertools, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006dq_simplex_flag import qpow, spectrum, omega, is_cube, drec
from ns1006cc_routh import clmul, ordw
h = 16
v2 = lambda x: (x & -x).bit_length() - 1
supp = lambda k: [i for i in range(k.bit_length()) if k >> i & 1]
def fsum(B):
    x = 0
    for a in B: x ^= qpow(a)
    return x
CUBES = {k: [B for B in itertools.combinations(range(h), 1 << len(supp(k))) if is_cube(B, k)] for k in range(h)}
def DD1():
    cnt = 0
    for k in range(1, h):
        S = set(supp(k)); size = 1 << len(S); cl = 0
        for B in itertools.combinations(range(h), size):
            c = all(v2(b - a) in S for a, b in itertools.combinations(B, 2)); cl += c
            assert c == is_cube(B, k); cnt += 1
        if size < h:
            assert not any(all(v2(b - a) in S for a, b in itertools.combinations(B, 2)) for B in itertools.islice(itertools.combinations(range(h), size + 1), 20000))
    print(f"PASS DD1  k-cube <=> clique of size 2^wt(k) in the graph 'v_2(a-b) in supp(k)', and no larger clique ({cnt} subsets of Z/16)")
def DD2():
    cnt = 0
    for k in range(1, h):
        S = supp(k); d = len(S); pr = 1
        for i in S: pr = clmul(pr, 1 ^ qpow(1 << i))
        assert ordw(pr) == k
        for B in CUBES[k][:300]:
            x = fsum(B); assert ordw(x) == k == sum(1 << i for i in S)
            assert sum(spectrum(B)) == (k << d) >> 1 and omega(B) == sum((1 << i) << (2 * d - r - 2) for r, i in enumerate(S)); cnt += 1
    rng = random.Random(2)
    for _ in range(500):
        A = rng.sample(range(64), rng.randrange(2, 20)); assert omega(A) == sum(ordw(fsum(e)) for e in itertools.combinations(A, 2))
    print(f"PASS DD2  depth of a cube = sum of the octaves of its folds = v(prod (1 + q^(2^i))); sum J = 2^(d-1) k, Omega = sum_r 2^(i_r) 2^(2d-r-2) ({cnt} cubes); Omega(A) = sum of the depths of its edges")
def DD3():
    rng = random.Random(3); cnt = 0
    for _ in range(300):
        A = sorted(rng.sample(range(h), rng.randrange(2, 12))); J = spectrum(A); sA = set(A)
        basis = {k: next(B for B in CUBES[k] if set(B) <= sA) for k in J}
        for _ in range(20):
            ks = [k for k in J if rng.random() < 0.5]
            if not ks: continue
            face = set()
            for k in ks: face ^= set(basis[k])
            assert face and ordw(fsum(face)) == min(ks) == drec(sorted(face)); cnt += 1
        # the cubes are a basis: distinct depths => independent, and there are |A| of them
        assert len(basis) == len(A)
    print(f"PASS DD3  one cube per depth is a basis of the face lattice; the depth of a face is the smallest cube in its expansion ({cnt} faces)")
def DD4():
    cnt = 0
    for k in range(1, h):
        S = supp(k)
        for B in CUBES[k][:100]:
            lab = {a: tuple(a >> i & 1 for i in S) for a in B}; inv = {v: a for a, v in lab.items()}; assert len(inv) == len(B)
            for r in range(len(S)):                                             # the flip of the r-th fold is an isometry of B for the 2-adic metric
                phi = {a: inv[tuple(e ^ (j == r) for j, e in enumerate(lab[a]))] for a in B}
                assert all(v2(phi[a] - phi[b]) == v2(a - b) for a, b in itertools.combinations(B, 2)); cnt += 1
    for j in range(1, 5):
        k = h - (h >> j); cos = {tuple(sorted((c + i * (h >> j)) % h for i in range(1 << j))) for c in range(h >> j)}
        assert set(CUBES[k]) == cos
    print(f"PASS DD4  a k-cube is a simply transitive orbit of (Z/2)^wt(k) acting by isometries of the tree ({cnt} flips); the cubes of depth h - h/2^j are exactly the cosets of the rotation subgroup (regular polygons)")
def DD5():
    for k in range(h + 1):
        rows = [sum((math.comb(b, i) & 1) << b for b in range(h)) for i in range(k)]; piv = {}
        for x in rows:
            while x:
                l = x & -x
                if l in piv: x ^= piv[l]
                else: piv[l] = x; break
        assert len(piv) == k
        if k in (3, 7):
            cntk = sum(1 for m in range(1, 1 << h) if ordw(fsum([b for b in range(h) if m >> b & 1])) >= k)
            assert cntk + 1 == 1 << (h - k)
    print("PASS DD5  {depth >= k} has codimension exactly k in F_2^h for every k <= h (counted exhaustively at k = 3, 7): depth = number of independent linear conditions")
def DD6():
    p = 1179649; n = 32; g = next(x for x in range(2, 50) if pow(x, (p - 1) // 2, p) != 1); z = pow(g, (p - 1) // n, p); assert pow(z, n // 2, p) == p - 1
    def qb(b, i):
        if i > b: return 0
        num = den = 1
        for l in range(i): num = num * (pow(z, b - l, p) - 1) % p; den = den * (pow(z, l + 1, p) - 1) % p
        return num * pow(den, -1, p) % p
    rng = random.Random(6); cnt = 0
    for _ in range(40):
        c = [rng.randrange(-3, 4) for _ in range(n)]
        sig = [sum(cb * qb(b, i) for b, cb in enumerate(c)) % p for i in range(n)]
        for s in range(12):
            S = sum(cb * pow(z, s * b, p) for b, cb in enumerate(c)) % p; rhs = 0; qf = 1
            for i in range(s + 1):
                if i: qf = qf * (pow(z, i, p) - 1) % p
                rhs = (rhs + qb(s, i) * pow(z, i * (i - 1) // 2, p) * qf * sig[i]) % p
            assert S == rhs; cnt += 1
    # rung k at p  <=>  the first k q-binomial syndromes vanish: a kernel vector of the first k power sums, lifted to integers
    from ns1006a_section_free_frame import nullspace
    for k in (3, 5, 8):
        ns = nullspace([[pow(z, s * b, p) for b in range(n)] for s in range(k)], p); assert len(ns) == n - k
        c = [int(x) for x in ns[rng.randrange(len(ns))]]
        sig = [sum(cb * qb(b, i) for b, cb in enumerate(c)) % p for i in range(k + 1)]
        assert all(x == 0 for x in sig[:k])
    # the same forms at the place 2: [b choose i]_q at q = 1 is C(b, i), and depth = min{i : sum_b c_b C(b,i) odd}
    def qbpoly(b, i):                                                          # Gaussian binomial as a polynomial in q (list of coefficients)
        if i < 0 or i > b: return [0]
        if i == 0 or i == b: return [1]
        A, B = qbpoly(b - 1, i - 1), qbpoly(b - 1, i); out = [0] * max(len(A), len(B) + i)
        for j, x in enumerate(A): out[j] += x
        for j, x in enumerate(B): out[j + i] += x
        return out
    for b in range(12):
        for i in range(b + 1): assert sum(qbpoly(b, i)) == math.comb(b, i)
    for _ in range(300):
        c = [rng.randrange(2) for _ in range(h)]
        if not any(c): continue
        dep = ordw(fsum([b for b in range(h) if c[b]])); first = next(i for i in range(h) if sum(c[b] * math.comb(b, i) for b in range(h)) & 1)
        assert dep == first
    for k in range(1, 40): assert sum((k - l) << v2(l) for l in range(1, k)) == omega(range(k))
    print(f"PASS DD6  S_s = sum_(i<=s) [s,i] zeta^C(i,2) (zeta;zeta)_i sigma_i ({cnt} identities in F_p, n = 32); rung k at p <=> sigma_0..sigma_(k-1) = 0 mod p; depth = first odd binomial syndrome; v_pi(det) = Omega(arc_k)")
if __name__ == "__main__":
    DD1(); DD2(); DD3(); DD4(); DD5(); DD6()
