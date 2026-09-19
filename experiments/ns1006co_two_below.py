r"""One more dimension below: the second fold.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 126.
occ = occupancy of a subset T of Z/n (n = 2h).  The dyadic power sums p_(2^e)(T) = sum x^(2^e) have coordinates  c_k = sum_j (-1)^j occ(k + j n/2^(e+1)),  k < n/2^(e+1).
  G1  cancellation becomes reinforcement: two points a, a + n/2^(e+1) cancel in p_(2^e) and add in p_(2^(e+1)) -- a quarter-turn pair is invisible in p_2 (coordinate 0,
      like an empty fibre) and reappears as +-2 in p_4: the carry made visible, one dimension further down
  G2  nothing is lost in total: T -> (t, p_1, p_2, ..., p_h) is injective on all 2^16 subsets of Z/16 (the tower of boxes is the Haar transform of the set)
  G3  the lattice two below: Z[zeta] is four orthogonal copies of Z[theta], theta = zeta^4 (positions mod 4), and the norm is nested: N(alpha) = N'(A^2 - eta B^2)
  G4  the law two below: min(w(e_j(T^4)), 1) = 4 min(w(e_j(T)), 1/4), w = v / v(2): two folds quadruple every depth below 1/4                  [random pair-free sets in mu_32]
"""
import sys, itertools, random
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
def coords(occ, n, e):
    m = n >> (e + 1)
    return tuple(sum((-1) ** j * occ[(k + j * m) % n] for j in range(1 << (e + 1))) for k in range(m))
def G12():
    n = 16; seen = set()
    for mask in range(1 << n):
        occ = [mask >> k & 1 for k in range(n)]
        seen.add((sum(occ),) + tuple(coords(occ, n, e) for e in range(4)))
    assert len(seen) == 1 << n
    rng = random.Random(2)
    for _ in range(2000):
        e = rng.randrange(0, 3); m = n >> (e + 1); a = rng.randrange(n); occ = [0] * n; occ[a] = 1; occ[(a + m) % n] = 1
        assert not any(coords(occ, n, e)) and sorted(map(abs, coords(occ, n, e + 1)))[-1] == 2
    q = [0] * n; q[0] = q[4] = 1                                   # a quarter-turn pair {1, i} in mu_16
    assert coords(q, n, 1) == (0, 0, 0, 0) and coords(q, n, 2) == (2, 0)
    print("PASS G1/G2  a pair at distance n/2^(e+1) cancels in p_(2^e) and gives +-2 in p_(2^(e+1)) (2000 cases; {1, i}: p_2 = 0, p_4 = (2, 0)); (t, p_1, ..., p_8) separates all 65536 subsets of Z/16")
def mul(h, a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def G3():
    rng = random.Random(3); h = 16
    for _ in range(100):
        al = [rng.randrange(-4, 5) for _ in range(h)]
        s1 = [c if k % 2 == 0 else -c for k, c in enumerate(al)]; N1 = mul(h, al, s1)             # down to Z[eta]
        assert all(N1[k] == 0 for k in range(h) if k % 2)
        s2 = [c if (k // 2) % 2 == 0 else -c for k, c in enumerate(N1)]; N2 = mul(h, N1, s2)       # eta -> -eta, down to Z[theta]
        assert all(N2[k] == 0 for k in range(h) if k % 4)
        full = al
        for g in (9, 17, 25):                                                                      # the group {g = 1 mod n/4} = {1, 9, 17, 25} fixes theta = zeta^4 (n = 32)
            c = [0] * h
            for k, x in enumerate(al):
                kk = (g * k) % (2 * h); s = 1
                if kk >= h: kk -= h; s = -1
                c[kk] += s * x
            full = mul(h, full, c)
        assert full == N2
    print("PASS G3  the norm down two levels is nested, N(alpha) = N'(A^2 - eta B^2) = product over the four twists g = 1 mod n/4, and lies in Z[theta] (100 random alpha, h = 16)")
def G4():
    rng = random.Random(4); n = 32; h = 16; cnt = 0
    def recs(points):
        t = len(points); E = [[0] * h for _ in range(t + 1)]; E[0][0] = 1
        for x in points:
            for j in range(t, 0, -1):
                for r, c in enumerate(E[j - 1]):
                    if c:
                        k = r + x % n; s = 1
                        while k >= h: k -= h; s = -s
                        E[j][k] += s * c
        return E
    for _ in range(300):
        T = [a + h * rng.randrange(2) for a in rng.sample(range(h), rng.randrange(2, 9))]
        E1 = recs(T); E4 = recs([(4 * x) % n for x in T])
        for j in range(1, len(T)):
            w1 = min(val(n, E1[j]), INF) / h; w4 = val(n, E4[j]) / h if any(E4[j]) else float("inf")
            assert abs(min(w4, 1) - 4 * min(w1, 0.25)) < 1e-12; cnt += 1
    print(f"PASS G4  two folds quadruple every depth below 1/4: min(w(e_j(T^4)), 1) = 4 min(w(e_j(T)), 1/4) on {cnt} records")
if __name__ == "__main__":
    G12(); G3(); G4()
