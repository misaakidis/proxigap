r"""All the trees are one tree.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 141.
  Y1  the tree below: lattices L in Z^2 with Z^2/L cyclic of order 2^k are the 3 * 2^(k-1) points of P^1(Z/2^k) = the sphere of radius k in the trivalent (Bruhat-Tits)
      tree of Q_2; every vertex has one parent and two children (the root has three); the affine points [x : 1] are Z/2^k -- the exponents of the 2^k-gon -- and their
      parent map is x mod 2^(k+1) -> x mod 2^k, the fold; the remaining 2^(k-1) points [1 : 2y] are the branch at the cusp
  Y2  the matrices below: the DFT of Z/2^m is the butterfly recursion [[F, DF], [F, -DF]] on the even/odd split, D = diag(zeta^j) the carries; with every D = 1 the same
      recursion gives the Walsh-Hadamard matrix H^{(x)m}; the column order is bit reversal (the fold reads the bits from the top, the colour split from the bottom)
  Y3  the Lucas / ANF matrix C(v, i) mod 2 is the Kronecker power [[1,0],[1,1]]^{(x)m} on the same tree
  Y4  modulo 2 the seeds live in GL_2(F_2) = S_3 acting on the three branches: the unipotent seeds fix the cusp, the Fibonacci seed cycles the three, the Hadamard seed
      [[1,1],[1,-1]] has determinant -2 and is singular mod 2 -- it is one step along an edge (the fold), and H^2 = 2
  Y5  the tree of primes: for a split p the primes above p in Q(zeta_(2^k)) are the roots of x^(2^(k-1)) + 1, indexed by odd g mod 2^k, and restriction to the subfield is
      g mod 2^(k+1) -> g mod 2^k: the odd half of the same tree
"""
import itertools, cmath, math
import numpy as np
def Y1():
    for k in range(1, 7):
        M = 1 << k
        norm = lambda a, b: min((a * u % M, b * u % M) for u in range(1, M, 2))
        pts = {norm(a, b) for a in range(M) for b in range(M) if a % 2 or b % 2}; assert len(pts) == 3 * M // 2
        aff = {norm(x, 1) for x in range(M)}
        assert len(aff) == M and len(pts - aff) == M // 2
        if k >= 2:
            H = M // 2; par = lambda p: min((p[0] * u % H, p[1] * u % H) for u in range(1, H, 2))
            kids = {}
            for p in pts: kids.setdefault(par(p), []).append(p)
            assert all(len(v) == 2 for v in kids.values()) and len(kids) == 3 * H // 2
            assert all(par(norm(x, 1)) == min((x % H * u % H, u % H) for u in range(1, H, 2)) for x in range(M))
    print("PASS Y1  |P^1(Z/2^k)| = 3 * 2^(k-1) = sphere of radius k in the trivalent tree, one parent and two children each; affine part = Z/2^k with the fold as parent map; cusp branch 2^(k-1)  (k <= 6)")
def butterfly(m, twist):
    if m == 0: return np.array([[1.0 + 0j]])
    F = butterfly(m - 1, twist); h = 1 << (m - 1); n = 2 * h
    D = np.diag([cmath.exp(2j * math.pi * j / n) if twist else 1.0 for j in range(h)])
    return np.block([[F, D @ F], [F, -D @ F]])
def Y23():
    m = 4; n = 1 << m
    rev = [int(format(k, f"0{m}b")[::-1], 2) for k in range(n)]
    dft = np.array([[cmath.exp(2j * math.pi * j * k / n) for k in range(n)] for j in range(n)])
    B = butterfly(m, True); W = butterfly(m, False)
    # rows of the recursion are ordered (j, j + n/2) blockwise = j mod n/2 first: row r corresponds to exponent with bits reversed; columns likewise
    H1 = np.array([[1, 1], [1, -1]], dtype=float); H = np.array([[1.0]])
    for _ in range(m): H = np.kron(H1, H)
    def match(A, target):
        for rp in (list(range(n)), rev):
            for cp in (list(range(n)), rev):
                if np.allclose(A[np.ix_(rp, cp)], target): return True
        return False
    assert match(B, dft) and match(W, H)
    S1 = np.array([[1, 0], [1, 1]]); S = np.array([[1]])
    for _ in range(m): S = np.kron(S1, S)
    assert all(S[v, i] == (1 if i & v == i else 0) for v in range(n) for i in range(n))
    print("PASS Y2/Y3  n = 16: butterflies with the twists diag(zeta^j) give the DFT, without them the Walsh-Hadamard matrix (both up to bit reversal); [[1,0],[1,1]]^(x4) is the Lucas/ANF matrix")
def Y45():
    P1 = [(1, 0), (0, 1), (1, 1)]
    act = lambda Mx, v: ((Mx[0][0] * v[0] + Mx[0][1] * v[1]) % 2, (Mx[1][0] * v[0] + Mx[1][1] * v[1]) % 2)
    U = ((1, 1), (0, 1)); F = ((1, 1), (1, 0)); Hd = ((1, 1), (1, -1))
    assert act(U, (1, 0)) == (1, 0) and {act(U, v) for v in P1} == set(P1)
    orb = [(1, 0)];  [orb.append(act(F, orb[-1])) for _ in range(2)]; assert set(orb) == set(P1)
    assert (Hd[0][0] * Hd[1][1] - Hd[0][1] * Hd[1][0]) == -2 and act(Hd, (1, 0)) == act(Hd, (0, 1)) == (1, 1) and act(Hd, (1, 1)) == (0, 0)   # rank 1 mod 2: kernel and image are the branch (1,1)
    p = 12289
    for k in range(2, 8):
        r1 = {x for x in range(1, p) if pow(x, 1 << (k - 1), p) == p - 1}; r2 = {x for x in range(1, p) if pow(x, 1 << k, p) == p - 1}
        assert len(r1) == 1 << (k - 1) and {x * x % p for x in r2} == r1 and all(sum(1 for y in r2 if y * y % p == x) == 2 for x in r1)
    print("PASS Y4/Y5  mod 2: a unipotent seed fixes a branch, the Fibonacci seed cycles the three, the Hadamard seed (det -2) collapses them; the primes above p = 12289 form the odd half of the same binary tree (k <= 7)")
if __name__ == "__main__":
    Y1(); Y23(); Y45()
