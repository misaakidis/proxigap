r"""The geometric series of the defect, from the infinity horizon, by cliques.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 158.
[CORRECTED in section 159 / ns1006dv]  the root of the clique tree is the SINGULARITY (all points = 1 at the place 2), not infinity; infinity is at the leaves.
A rotation clique is a coset of mu_(2^i) (positions: a + (n/2^i) Z/n).  Every T in Z/n is uniquely the disjoint union of its MAXIMAL cliques; type w = (w_0..w_m), w_i = number of size 2^i.
  DS1  t = sum w_i 2^i (the density t/n = sum_j w_(m-j) 2^-j is a series over the balls of Z_2, read from the root = the infinity horizon), and the census by type is the product
       #T(w) = prod_i binom(U_(i+1), w_i) 2^(w_i),  U_(i+1) = (n - sum_{l>i} w_l 2^l) / 2^(i+1)  the open cosets one level up        (all 65 536 subsets of Z/16)
  DS2  locator = product over the cliques of lacunary binomials:  E_T(Y) = prod_C (1 - (-x_C Y)^|C|)      (section 59's normal form; random T in mu_32 over F_p)
  DS3  THE HOLE.  A clique of size M = 2^s minus one point x_0 is ONE clique at every lower octave (2^s - 1 = 1 + 2 + ... + 2^(s-1)), and its locator is the geometric series
       1 + z + ... + z^(M-1) = prod_{i<s} (1 + z^(2^i)),  z = -x_0 Y  (Euler's binary product, factor by factor = clique by clique).   M -> infinity: 1/(1 - z) = 1/(1 + x_0 Y):
       from the infinity horizon a hole is the INVERSE of a point.   Mod 2 it is (1 + z)^(M-1): the point with multiplicity M - 1 = -1 (the all-ones row of Sierpinski)
  DS4  periodic + islands - holes:  E_T = E_pullback(Y^M) * prod_holes (sum_{l<M} (-x_h Y)^l) * prod_islands (1 + x Y);  below the period (j < M) the records are exactly
       e_j(T) = [Y^j] E_I(Y) / E_H(Y)  -- islands on the elementary side, holes on the complete-homogeneous side;  one hole: e_(rM+l)(T) = (-x_0)^l e'_r, a staircase of step M
  DS5  the virtual defect of a rung: t = cM + d, |d| <= M/2, N = 2^K:  d = -(a mod M) centred.  a = M: 0;  a = M - 1: one island;  a* = M + 1: ONE HOLE  (prize: M = 2^13)
"""
import sys, os, itertools, random, math
p = 1179649
def cliques(T, n):
    """maximal cosets contained in T: list of (start position, size)"""
    T = set(T); out = []; m = n.bit_length() - 1; used = set()
    for i in range(m, -1, -1):
        step = n >> i
        for a in range(step):
            C = [(a + j * step) % n for j in range(1 << i)]
            if all(x in T for x in C) and not any(x in used for x in C): out.append((a, 1 << i)); used.update(C)
    return out
def polymul(A, B):
    out = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B): out[i + j] = (out[i + j] + x * y) % p
    return out
def locator(xs):
    E = [1]
    for x in xs: E = polymul(E, [1, x])
    return E
def root(n):
    g = next(x for x in range(2, 50) if pow(x, (p - 1) // 2, p) != 1); return pow(g, (p - 1) // n, p)
def DS1():
    n = 16; m = 4; cen = {}
    for mask in range(1 << n):
        T = [a for a in range(n) if mask >> a & 1]; cl = cliques(T, n); w = [0] * (m + 1)
        for _, s in cl: w[s.bit_length() - 1] += 1
        assert sum(wi << i for i, wi in enumerate(w)) == len(T)
        cen[tuple(w)] = cen.get(tuple(w), 0) + 1
    for w, c in cen.items():
        pred = 1
        if w[m]: assert c == 1 and sum(w) == 1; continue
        for i in range(m - 1, -1, -1):
            U = (n - sum(w[l] << l for l in range(i + 1, m + 1))) >> (i + 1); pred *= math.comb(U, w[i]) << w[i]
        assert pred == c, (w, pred, c)
    assert sum(cen.values()) == 1 << n
    print(f"PASS DS1  unique decomposition into maximal cliques, t = sum w_i 2^i, census by type = prod binom(U_(i+1), w_i) 2^(w_i): all 65536 subsets of Z/16, {len(cen)} types")
def DS2():
    n = 32; z = root(n); rng = random.Random(2); cnt = 0
    for _ in range(200):
        T = rng.sample(range(n), rng.randrange(1, n)); E = locator([pow(z, a, p) for a in T]); F = [1]
        for a, s in cliques(T, n):
            f = [0] * (s + 1); f[0] = 1; f[s] = (-pow(-pow(z, a, p), s, p)) % p; F = polymul(F, f)
        assert E == F; cnt += 1
    print(f"PASS DS2  E_T(Y) = prod over maximal cliques of (1 - (-x_C Y)^|C|)   ({cnt} random sets in mu_32)")
def DS3():
    n = 32; z = root(n); cnt = 0
    for s in range(1, 6):
        M = 1 << s; step = n // M
        for a0 in range(0, n, 5):
            C = [(a0 + j * step) % n for j in range(M)]; T = C[1:]; x0 = pow(z, a0, p); cl = cliques(T, n)
            assert sorted(sz for _, sz in cl) == [1 << i for i in range(s)]                      # one clique per lower octave
            geo = [pow(-x0, l, p) for l in range(M)]; assert locator([pow(z, a, p) for a in T]) == geo
            eul = [1]
            for i in range(s):
                f = [0] * ((1 << i) + 1); f[0] = 1; f[-1] = pow(-x0, 1 << i, p); eul = polymul(eul, f)
            assert eul == geo
            for a, sz in cl:                                                                     # factor by factor: the clique of size 2^i IS Euler's factor 1 + z^(2^i)
                assert (-pow(-pow(z, a, p), sz, p)) % p == pow(-x0, sz, p)
            assert all(math.comb(M - 1, l) & 1 for l in range(M)); cnt += 1
    print(f"PASS DS3  clique minus a point = one clique per octave; locator = 1 + z + ... + z^(M-1) = prod (1 + z^(2^i)), each factor one clique; mod 2 it is (1+z)^(M-1)  ({cnt} holes, M = 2..32)")
def DS4():
    n = 64; z = root(n); rng = random.Random(4); cnt = 0
    for _ in range(150):
        s = rng.choice((2, 3, 4)); M = 1 << s; ncos = n // M; step = ncos
        cos = lambda c: [(c + j * step) % n for j in range(M)]
        ids = rng.sample(range(ncos), rng.randrange(2, ncos)); nh = rng.randrange(1, min(3, len(ids)) + 1); holes_c = ids[:nh]; full = ids[nh:]
        H = [rng.choice(cos(c)) for c in holes_c]
        free = [a for c in range(ncos) if c not in ids for a in cos(c)]; I = rng.sample(free, min(len(free), rng.randrange(0, 4)))
        T = [a for c in full for a in cos(c)] + [a for c, hh in zip(holes_c, H) for a in cos(c) if a != hh] + I
        E = locator([pow(z, a, p) for a in T])
        F = [1]
        for c in full:
            f = [0] * (M + 1); f[0] = 1; f[M] = (-pow(z, c * M, p)) % p; F = polymul(F, f)       # 1 - x^M Y^M (M even)
        for hh in H: F = polymul(F, [pow(-pow(z, hh, p), l, p) for l in range(M)])
        F = polymul(F, locator([pow(z, a, p) for a in I]))
        assert E == F
        # below the period: e_j(T) = [Y^j] E_I(Y) / E_H(Y)
        EH = locator([pow(z, a, p) for a in H]); EI = locator([pow(z, a, p) for a in I]); inv = [1]
        for j in range(1, M): inv.append((-sum(EH[l] * inv[j - l] for l in range(1, min(j, len(EH) - 1) + 1))) % p)
        q = polymul(EI, inv)[:M]
        assert E[:M] == (q + [0] * M)[:len(E[:M])]; cnt += 1
    # one hole: the staircase
    M = 8; step = n // M; R2 = [1, 3, 4]; c0 = 6; x0a = (c0 + 2 * step) % n
    T = [(c + j * step) % n for c in R2 for j in range(M)] + [a for a in [(c0 + j * step) % n for j in range(M)] if a != x0a]
    E = locator([pow(z, a, p) for a in T]); Ep = [1]
    for c in R2: Ep = polymul(Ep, [1, (-pow(z, c * M, p)) % p])
    x0 = pow(z, x0a, p)
    assert all(E[r * M + l] == Ep[r] * pow(-x0, l, p) % p for r in range(len(R2) + 1) for l in range(M))
    print(f"PASS DS4  E_T = E_pullback * prod_holes(geometric series) * E_islands ({cnt} sets in mu_64); below the period e_j(T) = [Y^j] E_I / E_H; one hole: e_(rM+l)(T) = (-x_0)^l e'_r (staircase of step M)")
def DS5():
    K = 19; N = 1 << K; M = 1 << 13
    def vd(a):
        d = (N - a) % M; return d - M if d > M // 2 else d
    assert [vd(a) for a in (8190, 8191, 8192, 8193, 8194, 8195)] == [2, 1, 0, -1, -2, -3]
    assert all(((1 << k) - a) % (1 << s) == (-a) % (1 << s) for k in range(3, 12) for s in range(1, k) for a in range(1, 1 << k))
    t = N - 8193; assert t == 63 * M - 1
    lb = lambda n, k: (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)
    print(f"PASS DS5  virtual defect d = -(a mod M): rungs 8190..8195 -> +2, +1, 0, -1, -2, -3;  t* = 63 * 2^13 - 1: sixty-three cliques and ONE HOLE")
    print(f"         hole-type sets: binom(128,63) * 63 * 2^13 = 2^{lb(128,63) + math.log2(63) + 13:.1f};  the same t as 62 cliques + 8191 islands: 2^{lb(128,62) + lb(66 * M, M - 1):.0f}  (sets, not bad gammas)")
if __name__ == "__main__":
    DS1(); DS2(); DS3(); DS4(); DS5()
