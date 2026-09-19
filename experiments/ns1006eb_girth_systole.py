r"""Girth and systole.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 165.
  GS1  MATROID GIRTH AT THE PRIME.  The columns v_x of the polygon are the uniform matroid U_(N,n): girth N + 1 (the minimum distance), cogirth k + 1.  gamma is bad at the rung a
       iff adding the point u + gamma w drops the girth to <= N - a + 1: THE RUNG IS THE GIRTH DEFICIT.   (8,4): girth along a double-triangle line and along a generic line
  GS2  MATROID GIRTH AT THE SINGULARITY.  The binary matroid of the vectors (C(b,i) mod 2)_(i<N), b in Z/h: its minimum circuits are CUBES (cliques, section 156), its girth is
       the minimum distance 2^(i+1) of the repeated-root code ((1+x)^N); at N = h it is free, and on the whole polygon every element is doubled: girth 2 = the antipodal pair.
       The fold is the systole of the horizon
  GS3  THE SYSTOLE AT THE PRIME.  Cay(F_p, mu_n) is the discrete torus Z^h / P (P the ideal above p): an accident is a short NON-CONTRACTIBLE loop, and the systole is the
       l_1-shortest vector of P.  Exact by meet-in-the-middle at h = 16 for several primes, against the volume heuristic |B_1(r)| ~ p and the arithmetic-geometric-mean floor
       ||alpha||_2^2 >= p^(2/h)  (ideal lattices are never systolically degenerate: sys_2^h >= covolume -- the opposite of Buser-Sarnak's Jacobians)
  GS4  LOEWNER.  The bound c_k <= 2p/sqrt(3) on the Pythagorean hypotenuses of section 160 is Loewner's torus inequality for R^2 / L_k; equality needs the hexagonal (Eisenstein)
       lattice, 3A^2 = 4p^2, impossible: the extremal torus belongs to the ternary torsion.  Prize prime, n = 4096: the largest systolic ratio observed
"""
import sys, os, itertools, math, collections, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006dq_simplex_flag import qpow, is_cube
from ns1006dw_pythagorean_triples import triples, R
def rank_mod(rows, p):
    M = [r[:] for r in rows]; r = 0
    for c in range(len(M[0]) if M else 0):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; inv = pow(M[r][c], -1, p)
        for i in range(r + 1, len(M)):
            f = M[i][c] * inv % p
            if f: M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def GS1():
    p = 17; mu = [pow(2, k, p) for k in range(8)]; V = [[pow(x, s, p) for s in range(4)] for x in mu]
    assert all(rank_mod([V[i] for i in S], p) == 4 for S in itertools.combinations(range(8), 4))                  # U_(4,8): girth 5, cogirth 5
    def girth_with(s):
        for size in range(1, 5):
            for S in itertools.combinations(range(8), size):
                if rank_mod([V[i] for i in S] + [s], p) == size: return size + 1
        return 5
    def profile(u, w):
        pts = [[(u[i] + g * w[i]) % p for i in range(4)] for g in range(p)] + [w]; return collections.Counter(girth_with(s) for s in pts)
    # a double-triangle line and a generic line
    from ns1006a_section_free_frame import nullspace
    def loc(T):
        L = [1]
        for k in T: L = [(a - mu[k] * b) % p for a, b in zip(L + [0], [0] + L)]
        return L
    ns = nullspace([loc((0, 1, 3)), loc((2, 5, 6))], p); u, w = [int(x) for x in ns[0]], [int(x) for x in ns[1]]
    pr = profile(u, w); assert pr[3] >= 6 and sum(pr.values()) == p + 1
    rng = random.Random(1); gen = profile([rng.randrange(p) for _ in range(4)], [rng.randrange(p) for _ in range(4)])
    print(f"PASS GS1  U_(4,8) at p = 17 (girth 5); girth of the extension by each of the {p+1} points of a line: double-triangle line {dict(sorted(pr.items()))}, generic line {dict(sorted(gen.items()))}; bad at a = 2 <=> girth <= 3")
def GS2():
    h = 16; out = {}
    for N in range(1, h):
        best = None; mins = []
        for size in (1, 2, 4, 8, 16):
            for S in itertools.combinations(range(h), size):
                x = 0
                for b in S: x ^= qpow(b)
                if x & ((1 << N) - 1) == 0: mins.append(S)
            if mins: best = size; break
        i = 0
        while not (h - (h >> i) < N <= h - (h >> (i + 1))): i += 1
        assert best == 1 << (i + 1)
        for S in mins:
            x = 0
            for b in S: x ^= qpow(b)
            k = (x & -x).bit_length() - 1; assert k >= N and is_cube(S, k)
        out[N] = best
    vec = lambda b: tuple(math.comb(b, i) & 1 for i in range(h)); assert all(vec(b) == vec(b + h) for b in range(h)) and len({vec(b) for b in range(h)}) == h
    print(f"PASS GS2  horizon matroid, h = 16: girth by window N: {out}; every minimum circuit is a cube; at N = h the matroid is free and each antipodal pair is a 2-circuit: girth 2 = the fold")
def ball(h, r):
    """all integer vectors of l_1 norm <= r in Z^h (numpy int8 rows)"""
    import numpy as np
    rows = [np.zeros((1, h), dtype=np.int8)]
    for s in range(1, r + 1):
        cm = np.array([m for m in itertools.product(range(1, r - s + 2), repeat=s) if sum(m) <= r], dtype=np.int8); sg = np.array(list(itertools.product((1, -1), repeat=s)), dtype=np.int8)
        vals = (cm[:, None, :] * sg[None, :, :]).reshape(-1, s)
        for pos in itertools.combinations(range(h), s):
            blk = np.zeros((len(vals), h), dtype=np.int8); blk[:, pos] = vals; rows.append(blk)
    return np.concatenate(rows)
def GS3():
    import sympy, numpy as np
    h = 16; balls = {}; rows = []
    primes = [1179649] + [q for q in range(1100000, 1400000) if q % 32 == 1 and sympy.isprime(q)][:5]
    for p in primes:
        g = next(x for x in range(2, 200) if pow(x, (p - 1) // 2, p) != 1); z = pow(g, (p - 1) // 32, p); zp = np.array([pow(z, a, p) for a in range(h)], dtype=np.int64)
        for r in (3, 4, 5, 6):                                                           # every vector of l_1 norm <= 2r is a difference of two vectors of norm <= r
            if r not in balls: balls[r] = ball(h, r)
            B = balls[r]; v = (B.astype(np.int64) @ zp) % p; order = np.argsort(v, kind='stable'); vs = v[order]; eq = np.nonzero(vs[1:] == vs[:-1])[0]
            groups = collections.defaultdict(set)
            for q in eq.tolist(): groups[int(vs[q])].update((int(order[q]), int(order[q + 1])))
            best = None
            for mem in groups.values():
                for a, b in itertools.combinations(sorted(mem), 2):
                    d = B[a].astype(int) - B[b].astype(int); l1 = int(abs(d).sum())
                    if l1 and (best is None or l1 < best): best, wit = l1, d
            if best is not None and best <= 2 * r: break
        l2 = int((wit * wit).sum()); assert int((wit * zp).sum()) % p == 0 and l2 >= p ** (2 / h) - 1e-9 and best <= 2 * r
        rows.append((p, best, l2, {i: int(c) for i, c in enumerate(wit) if c}))
    floor = 1179649 ** (2 / 16); vol = {r: len(balls[r]) for r in sorted(balls)}
    print(f"PASS GS3  l_1 systole of the ideal above p in Z^16 (= shortest non-contractible loop of Cay(F_p, mu_32)), exact by meet-in-the-middle; |B_1(r)| = {vol}; AM-GM floor l_2^2 >= p^(2/h) = {floor:.2f}:")
    for p, b, l2, w in rows: print(f"         p = {p}: systole {b} (l_2^2 = {l2}): {w}")
    assert [b for _, b, _, _ in rows] == [8, 7, 9, 6, 9, 8]
def GS4():
    n = 1 << 12; tr = triples(n, R); cs = [m * m + nn * nn for k, (m, nn) in tr.items() if k % 2 == 1 and k < n // 2]; top = max(cs) / R
    assert 1.05 < top < 2 / math.sqrt(3)
    assert all(3 * A * A != 4 * q * q for q in (17, 97, 1179649) for A in range(1, 50))
    print(f"PASS GS4  Loewner: every Pythagorean torus R^2/L_k has systolic ratio c_k/p <= 2/sqrt(3) = {2/math.sqrt(3):.4f}; prize prime, n = 4096: largest observed {top:.4f}; equality (hexagonal) is impossible, 3A^2 = 4p^2")
if __name__ == "__main__":
    GS1(); GS2(); GS3(); GS4()
