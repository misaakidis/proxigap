r"""The depth law rethought with regular and Petrie polygons.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 137.
Z[zeta] = Z^h with c = multiplication by zeta = the Coxeter element (one step along the Petrie polygon).  Depth = the largest k with alpha in (1 - c)^k Z^h: how many times
alpha is a finite difference along the Petrie polygon.  Modulo 2 the depth-k vectors are the repeated-root cyclic code C_k = ((1 + x)^k) in F_2[x]/(x^h - 1).
  R1  minimum distance: d(C_k) = 2^(i+1) for h(1 - 2^-i) < k <= h(1 - 2^-(i+1))   (h = 8, 16, brute force).  Hence the SUPPORT BOUND: a vector with s >= 1 odd coordinates
      has depth <= h (1 - 2^(-floor(log2 s)))
  R2  the extremals are the regular polygons: for h = 16 the words of weight 2^i and depth >= h(1 - 2^-i) are exactly the cosets of the subgroup of order 2^i (i = 1, 2, 3, 4)
  R3  records obey it: w(e_j) <= 1 - 2^(-floor(log2 s_j)), s_j = number of odd (unbalanced mod 2) directions, whenever s_j > 0   [random pair-free sets in mu_32, mu_64];
      the centre of gravity of half a regular 2M-gon (any signs) has depth exactly h(1 - 1/M): it equals 2/(1 - zeta_2M) for the Petrie-consecutive half
  R4  folding: c^2 = c' + c' on even and odd sites (depth doubles on each copy); a regular polygon of directions is a pullback of the position circle, its fold is even in
      every coordinate, so the first digit of the folded vector vanishes: the deepest first digits are exactly the ones one fold kills
"""
import sys, itertools, random, math
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
def clmulmod(a, b, h):
    r = 0
    while a:
        l = a & -a; r ^= b * l; a ^= l
    out = 0
    while r: out ^= r & ((1 << h) - 1); r >>= h
    return out
def depth2(f, h):
    """order of f at x = 1 in F_2[x]/(x^h - 1) = F_2[w]/w^h"""
    k = 0
    while k < h and bin(f).count("1") % 2 == 0:
        q = 0; s = 0                                    # divide by (1 + x): q_(k-1) = sum_{i>=k} f_i
        for i in range(h - 1, 0, -1):
            s ^= f >> i & 1; q |= s << (i - 1)
        f = q; k += 1
    return k if f else h
def dmin(k, h):
    i = 0
    while not (h * (1 - 2 ** -i) < k <= h * (1 - 2 ** -(i + 1))): i += 1
    return 2 ** (i + 1)
def R12():
    for h in (8, 16):
        best = {}
        for f in range(1, 1 << h):
            k = depth2(f, h); w = bin(f).count("1")
            best[k] = min(best.get(k, h + 1), w)
        for k in range(1, h):
            m = min(best.get(kk, h + 1) for kk in range(k, h)); assert m == dmin(k, h), (h, k, m)
    h = 16
    for i in (1, 2, 3, 4):
        words = {f for f in range(1, 1 << h) if bin(f).count("1") == 2 ** i and depth2(f, h) >= h - h // 2 ** i}
        cosets = {sum(1 << ((a + j * (h >> i)) % h) for j in range(2 ** i)) for a in range(h)}
        assert words == cosets, i
    print("PASS R1/R2  d(C_k) = 2^(i+1) on h(1-2^-i) < k <= h(1-2^-(i+1)) for h = 8, 16; at h = 16 the extremal words of weight 2, 4, 8, 16 are exactly the regular 2-, 4-, 8-, 16-gons")
def R3():
    rng = random.Random(7); cnt = eq = 0
    for n in (32, 64):
        h = n // 2
        for _ in range(400):
            t = rng.randrange(2, 10); A = rng.sample(range(h), t); T = [a + h * rng.randrange(2) for a in A]
            E = [[0] * h for _ in range(t + 1)]; E[0][0] = 1
            for x in T:
                for j in range(t, 0, -1):
                    for r, c in enumerate(E[j - 1]):
                        if c:
                            k = r + x; s = 1
                            while k >= h: k -= h; s = -s
                            E[j][k] += s * c
            for j in range(1, t):
                s_odd = sum(1 for c in E[j] if c % 2)
                if s_odd:
                    v = val(n, E[j]); bound = h - h // 2 ** int(math.log2(s_odd)); assert v <= bound; cnt += 1; eq += v == bound
        for M in (2, 4, 8):
            for _ in range(20):
                T = [(j * (h // M)) % n + h * rng.randrange(2) for j in range(M)]; v = [0] * h
                for x in T:
                    k = x % n; s = 1
                    if k >= h: k -= h; s = -1
                    v[k] += s
                assert val(n, v) == h - h // M
    print(f"PASS R3  support bound on {cnt} records with a non-vanishing first digit (equality in {eq}); the centre of gravity of half a regular 2M-gon has depth h(1 - 1/M), any signs (M = 2, 4, 8)")
def R4():
    h = 16
    for i in (1, 2, 3):
        for a in range(h):
            A = [(a + j * (h >> i)) % h for j in range(2 ** i)]; folded = [0] * (h // 2)
            for x in A: folded[x % (h // 2)] += 1
            assert all(c % 2 == 0 for c in folded)
    print("PASS R4  every regular polygon of directions folds to a vector with all coordinates even: the extremal first digits are the ones a single fold kills")
if __name__ == "__main__":
    R12(); R3(); R4()
