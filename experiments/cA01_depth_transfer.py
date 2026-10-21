#!/usr/bin/env python3
"""cA01 -- coset-depth factorization, the spectator lemma, the singles count, and the exact e_3 reduction.

Harness for section CA1 of notes/CONJECTURE_A_SYMBOLIC_20261021.md (new numbering CA*, independent of the
round-note sections).  Exact arithmetic in Z[zeta_N] = Z[x]/(x^{N/2}+1), N = 2^K.  Runtime about 6 s.

Claims asserted (all [P] in the note; this file checks them exactly):

 (1) Depth factorization.  Every T in mu_N is uniquely T = C_0 + C_1 + ... + C_K, where C_i is a union of
     mu_{2^i}-cosets whose 2^i-th powers form a pair-free set Sigma_i in mu_{N/2^i}, and
         E_T(y) = E_{Sigma_0}(y) * prod_{i>=1} E_{Sigma_i}(-y^{2^i}),   E_X(y) = prod_{x in X}(1 + x y).
     Checked on 40 random sets at each of N = 8, 16, 32.

 (2) Spectator lemma.  e_j(T) depends only on Sigma_0, ..., Sigma_D with 2^D <= j: replacing the components of
     depth i with 2^i > j by any other admissible components leaves e_j unchanged.  Checked on random sets.

 (3) Singles count.  The number of T in mu_N with exactly d singles (classes {x,-x} meeting T once) is
     C(N/2, d) * 2^{N/2}.  Checked exhaustively at N = 8 and N = 16.

 (4) e_3, exactly.  e_3(T) = e_3(Sigma_0) - e_1(Sigma_0) e_1(Sigma_1).  Hence e_3(T) = 0 iff Sigma_0 is empty
     (T antipodal) or Sigma_0 is "admissible": q = e_3(Sigma_0)/e_1(Sigma_0) is an algebraic integer of
     Z[zeta_{N/2}] with ternary coordinates, Sigma_1 is then the unique pair-free set with e_1(Sigma_1) = q, and
     the deeper part is any union of mu_4-cosets on the free classes.  At N = 16 the formula
         Z(e_3) = 2^{N/2} + sum_{admissible Sigma_0} 2^{a(Sigma_0)}
     reproduces the brute-force count 1056 over all 2^16 subsets, and the admissible Sigma_0 have sizes
     {1: 16, 2: 112, 3: 32, 4: 96}.

 (5) Integrality forces Galois invariance.  If e_1(Sigma) divides e_3(Sigma) then the ideal (e_1(Sigma)) is fixed
     by sigma_3 (because 6 e_3 = p^3 - 3 p p_2 + 2 sigma_3(p), p = e_1).  Checked for every admissible Sigma_0
     at N = 16: sigma_3(e_1)/e_1 is an algebraic integer.

 (6) Parity propagation.  For admissible Sigma_0 = A + zeta*B with A, B nonempty (A, B in mu_{N/2}):
     e_1(A) | e_3(A), e_1(B) | e_3(B), and g(A) = zeta^2 g(B) with g(X) = e_2(X) - e_3(X)/e_1(X).
     Checked on every such Sigma_0 at N = 16.

The prize is not proved.
"""
import random
from fractions import Fraction
from math import comb


# ---------- exact arithmetic in Z[zeta_N] ----------
def zmon(N, e, c=1):
    h = N // 2
    v = [0] * h
    e %= N
    if e < h:
        v[e] += c
    else:
        v[e - h] -= c
    return v


def zadd(a, b):
    return [x + y for x, y in zip(a, b)]


def zmul(a, b):
    h = len(a)
    r = [0] * (2 * h)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    return [r[k] - r[k + h] for k in range(h)]


def zembed(a, M, N):
    """element of Z[zeta_M] (length M/2) into Z[zeta_N] (length N/2), zeta_M = zeta_N^{N/M}"""
    out = [0] * (N // 2)
    f = N // M
    for i, ai in enumerate(a):
        if ai:
            out = zadd(out, zmon(N, i * f, ai))
    return out


def esym(N, E, jmax=None):
    """[e_0, ..., e_jmax] of {zeta_N^e : e in E}"""
    h = N // 2
    jmax = len(E) if jmax is None else jmax
    P = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(jmax)]
    for e in E:
        x = zmon(N, e)
        for k in range(jmax, 0, -1):
            P[k] = zadd(P[k], zmul(x, P[k - 1]))
    return P


def zdiv(a, b):
    """a/b in Q(zeta_N) as a coordinate vector of Fractions (solve M_b q = a by Gaussian elimination)"""
    h = len(a)
    cols = []
    for i in range(h):
        e = [0] * h
        e[i] = 1
        cols.append(zmul(b, e))
    A = [[Fraction(cols[j][i]) for j in range(h)] + [Fraction(a[i])] for i in range(h)]
    for c in range(h):
        p = next(r for r in range(c, h) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [v / piv for v in A[c]]
        for r in range(h):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][h] for i in range(h)]


def is_int(v):
    return all(x.denominator == 1 for x in v)


def sigma(a, u, N):
    """Galois automorphism zeta -> zeta^u on Z[zeta_N]"""
    out = [0] * (N // 2)
    for i, ai in enumerate(a):
        if ai:
            out = zadd(out, zmon(N, i * u, ai))
    return out


# ---------- depth decomposition ----------
def depth_decomp(E, N):
    cur = set(e % N for e in E)
    out = []
    M = N
    i = 0
    while True:
        if M == 1:
            out.append((i, sorted(cur)))
            break
        pairs = {e for e in cur if (e + M // 2) % M in cur}
        out.append((i, sorted(cur - pairs)))
        cur = {e % (M // 2) for e in pairs}
        M //= 2
        i += 1
    return out


def polymul(N, A, B):
    C = [[0] * (N // 2) for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            C[i + j] = zadd(C[i + j], zmul(a, b))
    return C


def factorized_E(N, dec):
    rhs = [[1] + [0] * (N // 2 - 1)]
    for (i, Sig) in dec:
        if not Sig:
            continue
        M = N >> i
        eS = [zembed(v, M, N) for v in esym(M, Sig)] if M > 1 else [[1] + [0] * (N // 2 - 1)] * 2
        step = 1 << i
        poly = [[0] * (N // 2) for _ in range((len(eS) - 1) * step + 1)]
        for k, v in enumerate(eS):
            sgn = 1 if i == 0 else (-1) ** k
            poly[k * step] = zadd(poly[k * step], [sgn * c for c in v])
        rhs = polymul(N, rhs, poly)
    return rhs


def check_factorization():
    random.seed(1)
    for N in (8, 16, 32):
        for _ in range(40):
            E = random.sample(range(N), random.randint(1, N))
            lhs = esym(N, E)
            rhs = factorized_E(N, depth_decomp(E, N))
            rhs += [[0] * (N // 2)] * (len(lhs) - len(rhs))
            assert lhs == rhs[:len(lhs)] and all(not any(v) for v in rhs[len(lhs):]), (N, E)
    print("(1) depth factorization exact at N = 8, 16, 32")


def recompose(dec, N):
    """inverse of depth_decomp: T from (i, Sigma_i) with Sigma_i exponents mod N/2^i"""
    T = set()
    for (i, Sig) in dec:
        M = N >> i
        for s in Sig:
            # all x with x^{2^i} = zeta_M^s: exponents e with e = s (mod M)... coset of mu_{2^i}: e = s + M*k
            for k in range(1 << i):
                T.add((s + M * k) % N)
    return sorted(T)


def check_spectator():
    random.seed(2)
    N = 32
    for _ in range(60):
        E = random.sample(range(N), random.randint(4, N - 4))
        dec = depth_decomp(E, N)
        j = random.choice([2, 3, 5, 6, 7])
        D = j.bit_length() - 1          # 2^D <= j < 2^{D+1}
        base = esym(N, E, j)[j]
        # rebuild with all components of depth > D replaced by an arbitrary union of mu_{2^{D+1}}-cosets
        # on the classes not used by depths <= D
        shallow = [(i, S) for (i, S) in dec if i <= D]
        Tsh = set(recompose(shallow, N))
        M = N >> (D + 1)                  # cosets of mu_{2^{D+1}}: residues mod M
        free = [s for s in range(M) if not any(((s + M * k) % N) in Tsh for k in range(1 << (D + 1)))]
        pick = [s for s in free if random.random() < 0.5]
        T2 = sorted(Tsh | set(recompose([(D + 1, pick)], N)))
        assert esym(N, T2, j)[j] == base, (E, j)
    print("(2) spectator lemma: e_j blind to depths i with 2^i > j (60 random checks, N = 32)")


def check_singles_count():
    for N in (8, 16):
        h = N // 2
        cnt = {}
        for mask in range(1 << N):
            d = sum(1 for r in range(h) if ((mask >> r) & 1) != ((mask >> (r + h)) & 1))
            cnt[d] = cnt.get(d, 0) + 1
        for d, c in cnt.items():
            assert c == comb(h, d) * 2 ** h, (N, d, c)
    print("(3) #{T : d singles} = C(N/2, d) 2^{N/2} exhaustively at N = 8, 16")


def check_e3():
    N = 16
    h = N // 2
    # brute force over all subsets, Gray-code update of (e_1, e_2, e_3)
    zeros = 0
    E1 = [0] * h; E2 = [0] * h; E3 = [0] * h
    cur = 0
    zero_v = [0] * h
    if not any(E3):
        zeros += 1  # empty set: e_3 = 0
    for k in range(1, 1 << N):
        bit = (k & -k).bit_length() - 1
        x = zmon(N, bit)
        if (cur >> bit) & 1:   # remove x: inverse of (1 + x y): e_k(T) = e_k(T') + x e_{k-1}(T')
            cur ^= 1 << bit
            n1 = zadd(E1, [-c for c in x])
            n2 = zadd(E2, [-c for c in zmul(x, n1)])
            n3 = zadd(E3, [-c for c in zmul(x, n2)])
        else:
            cur ^= 1 << bit
            n1 = zadd(E1, x)
            n2 = zadd(E2, zmul(x, E1))
            n3 = zadd(E3, zmul(x, E2))
        E1, E2, E3 = n1, n2, n3
        if E3 == zero_v:
            zeros += 1
    assert zeros == 1056, zeros

    # formula over pair-free Sigma_0
    total = 2 ** h
    sizes = {}
    import itertools
    for choice in itertools.product((0, 1, 2), repeat=h):
        S0 = [r if c == 1 else r + h for r, c in enumerate(choice) if c]
        if not S0:
            continue
        e = esym(N, S0, 3)
        q = zdiv(e[3], e[1])
        if not is_int(q):
            continue
        q = [int(v) for v in q]
        if any(q[i] for i in range(1, h, 2)) or any(abs(v) > 1 for v in q):
            continue
        # Sigma_1 in mu_{N/2}: coordinate q[2r] = +-1  <->  element zeta_{N/2}^{r} or zeta_{N/2}^{r+h/2}
        S1 = [(r if q[2 * r] > 0 else r + h // 2) for r in range(h // 2) if q[2 * r]]
        used = {s % h for s in S0}
        pairs = set(S1)                     # class e (mod h) of the antipodal pair whose square is zeta_{N/2}^{e}
        if pairs & used:
            continue
        blocked = used | pairs
        a = sum(1 for s in range(h // 2) if s not in blocked and s + h // 2 not in blocked)
        total += 2 ** a
        sizes[len(S0)] = sizes.get(len(S0), 0) + 1
        # (5) sigma_3-invariance of the ideal (e_1)
        assert is_int(zdiv(sigma(e[1], 3, N), e[1])), S0
        # (6) parity propagation
        A = [s // 2 for s in S0 if s % 2 == 0]
        B = [(s - 1) // 2 for s in S0 if s % 2 == 1]
        if A and B:
            M = N // 2
            eA = esym(M, A, 3); eB = esym(M, B, 3)
            rA = zdiv(eA[3], eA[1]); rB = zdiv(eB[3], eB[1])
            assert is_int(rA) and is_int(rB), S0
            gA = [Fraction(x) - y for x, y in zip(eA[2], rA)]
            gB = [Fraction(x) - y for x, y in zip(eB[2], rB)]
            zgB = zmul([int(v) for v in gB], zmon(M, 1))
            assert [int(v) for v in gA] == zgB, S0
    assert total == 1056, total
    assert sizes == {1: 16, 2: 112, 3: 32, 4: 96}, sizes
    print("(4) N = 16: Z(e_3) = 1056 by brute force and by the depth formula; admissible sizes", sizes)
    print("(5) sigma_3 fixes the ideal (e_1(Sigma_0)) for every admissible Sigma_0")
    print("(6) parity propagation e_1(A)|e_3(A), e_1(B)|e_3(B), g(A) = zeta^2 g(B) on all two-sided admissible Sigma_0")


if __name__ == "__main__":
    check_factorization()
    check_spectator()
    check_singles_count()
    check_e3()
    print("cA01: all claims hold.")
