r"""The series of ALL the symmetric incidences, derived.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 155.
A line in a box W_R (|R| = r) has a ratio map rho : R -> P^1 (section 149); let lambda = (sizes of its level sets), a partition of r.
  IS1  THE CONJUGATE PARTITION LAW.  At the rung with t = r - j (j rungs below the box) the bad points of the line are the values of rho taken at least j times:
       their number is lambda'_j, the j-th part of the CONJUGATE partition, and sum_j lambda'_j = r (every point of R is spent exactly once along the rungs).
       Designed partitions in (16,4), and the dihedral orbits of <x -> -x, x -> 1/x> (free orbits 4, axis orbits 2)
  IS2  INHERITANCE.  bad at a deeper rung => bad at every shallower rung (W_T0 < W_T).  A period-M family (lambda = M^c) is BORN at the rungs a_0 = 0 mod M with pullback
       certificates (section 151) and is PRESENT at every rung a in (a_0 - M, a_0]: at the rung a every period M = 2^i < a is present, with exactly 1 + floor(t/M) incidences,
       seen from j = M - (t mod M) rungs below, each with binom(n - M floor(t/M), t mod M) certificates: the pullback plus (t mod M) FREE points.
       Every rung of (16,8) and (16,4).   [X] corrects the prize paragraph of section 151 ("no rotation period survives at the odd rung"): none is born there, all are present
  IS3  THE SERIES.  S(a) = sum_{i < L} (1 + floor(t/2^i)),  L = #{i : 2^i < a}:  a superposition of staircases of step 2^i in the rung.  Halving t: an even t halves
       exactly (the 2 cancels), an odd t leaves one free point behind and carries on.  Legendre:  S = L + 2t - s_2(t) - t' + s_2(t'),  t' = floor(t / 2^(L-1)),
       s_2 = binary digit sum; the defect of the geometric series 2t is the number of odd steps.  S(t) - S(t-1) = 1 + min(v_2(t), L-1): the ruler.
       For N = 2^K the free points at level i are the complement of the low bits of a - 1, and s_2(t) = K - s_2(a-1).  Prize numbers.
  IS4  the accidental series has the same even/odd shape: (1+p)/(1+p^a) = Phi_2(p) / prod_{e | o} Phi_{2^(s+1) e}(p), a = 2^s o; for a odd it is 1/(1 - p + p^2 - ... + p^(a-1)),
       for a = 2^s o it is (1+p) / ((1+P)(1 - P + ... + P^(o-1))) with P = p^(2^s): the 2-part of the rung only changes the frequency, the odd part carries the series
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
p = 1179649; n = 16
def sym_line(D, N, blocks, rng):
    """a line in W_R, R = union of the blocks, whose ratio map is constant on each block, with distinct values on distinct blocks"""
    A = {}; B = {}; seen = set()
    for blk in blocks:
        while True:
            va, vb = rng.randrange(1, p), rng.randrange(1, p); r = va * pow(vb, -1, p) % p
            if r not in seen: seen.add(r); break
        for x in blk: A[x], B[x] = va, vb
    R = [x for b in blocks for x in b]
    return ([sum(A[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)], [sum(B[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)],
            {(-A[b[0]] * pow(B[b[0]], -1, p)) % p: len(b) for b in blocks})
doms = {}
def dom(k, a):
    if (k, a) not in doms: doms[(k, a)] = Dom(n, p, k, a)
    return doms[(k, a)]
def IS1():
    rng = random.Random(1); k = 4; N = n - k; cnt = 0
    orb = lambda c: sorted({c % n, (c + 8) % n, (-c) % n, (8 - c) % n})
    cases = [("designed (4,2,2,1)", lambda: split(rng.sample(range(n), 9), (4, 2, 2, 1))), ("designed (3,3,3)", lambda: split(rng.sample(range(n), 9), (3, 3, 3))),
             ("dihedral orbits (4,4,2)", lambda: [orb(1), orb(3), orb(4)]), ("dihedral orbits (4,2,2)", lambda: [orb(3), orb(0), orb(4)])]
    for name, mk in cases:
        blocks = mk(); lam = sorted((len(b) for b in blocks), reverse=True); r = sum(lam); prof = []
        for j in range(1, lam[0] + 2):
            t = r - j; a = N - t
            if a >= N or t < 1: break
            D = dom(k, a); u, w, val = sym_line(D, N, blocks, rng); bp, ca = bad_points(D, u, w)
            want = {g for g, s in val.items() if s >= j}
            assert ca == 0 and set(bp) == want, (name, j, len(bp), len(want)); prof.append(len(bp)); cnt += 1
        conj = [sum(1 for x in lam if x >= j) for j in range(1, lam[0] + 2)]
        assert prof == conj[:len(prof)] and sum(conj) == r
        print(f"         {name}: lambda = {lam}, bad points at j = 1, 2, ... rungs below: {prof}  = lambda' (sum {sum(conj)} = |R|)")
    print(f"PASS IS1  the conjugate partition law: the bad points j rungs below a box are the values of the ratio map taken >= j times ({cnt} rungs, bad gammas matched exactly)")
def split(R, sizes):
    out = []; i = 0
    for s in sizes: out.append(R[i:i + s]); i += s
    return out
def IS2():
    rng = random.Random(2); tot = 0; table = {}
    for k in (8, 4):
        N = n - k
        for a in range(2, N):
            t = N - a; D = dom(k, a); row = {}; M = 1
            while M < a:
                c = t // M + 1; f = t % M; j = M - f
                assert c * M == t + j and 1 <= j < a and c <= n // M and (N % M or j == (a - 1) % M + 1)
                cos = lambda x: [(x + i * (n // M)) % n for i in range(M)]
                for _ in range(3):
                    blocks = [cos(x) for x in rng.sample(range(n // M), c)]
                    u, w, val = sym_line(D, N, blocks, rng); bp, ca = bad_points(D, u, w)
                    assert ca == 0 and set(bp) == set(val), (k, a, M, len(bp), c)
                    assert all(len(Ts) == math.comb(n - M * (c - 1), f) for Ts in bp.values()); tot += 1
                row[M] = (c, j, f); M *= 2
            table[(k, a)] = row
    for (k, a), row in sorted(table.items()):
        if k == 4: print(f"         (16,4), a = {a:2d}, t = {12-a:2d}: " + "  ".join(f"M={M}: {c} incidences from j={j}, {f} free" for M, (c, j, f) in row.items()))
    print(f"PASS IS2  at every rung of (16,8), (16,4) EVERY period M = 2^i < a is present with exactly 1 + floor(t/M) incidences and binom(n - M floor(t/M), t mod M) certificates each ({tot} lines)")
s2 = lambda x: bin(x).count("1")
def S(N, a):
    t = N - a; return sum(1 + (t >> i) for i in range(64) if (1 << i) < a)
def IS3():
    for K in range(3, 12):
        N = 1 << K
        for a in range(2, N):
            t = N - a; L = sum(1 for i in range(64) if (1 << i) < a); tp = t >> (L - 1)
            assert S(N, a) == L + 2 * t - s2(t) - tp + s2(tp)
            assert s2(t) == K - s2(a - 1)
            for i in range(L): assert t % (1 << i) == (~(a - 1)) % (1 << i)                     # free points = complemented low bits of a - 1
            if a + 1 < N and sum(1 for i in range(64) if (1 << i) < a + 1) == L:                  # one rung deeper, same number of periods: the ruler
                v = (t & -t).bit_length() - 1; assert S(N, a) - S(N, a + 1) == 1 + min(v, L - 1)
    N = 1 << 19
    for a in (8192, 8193, 8194):
        t = N - a; L = sum(1 for i in range(64) if (1 << i) < a)
        print(f"         prize, a = {a}: t = {t}, s_2(t) = {s2(t)}, periods present: {L}, S = {S(N, a)} = 2t - {2 * t + L - S(N, a)} + {L};  free points per level: {[t % (1 << i) for i in range(L)][:5]} ...")
    print("PASS IS3  S(a) = sum_{2^i < a} (1 + floor(t/2^i)) = L + 2t - s_2(t) - t' + s_2(t') (Legendre), increments = the ruler, free points = complemented low bits of a - 1  (N = 8 .. 2048, every rung)")
def IS4():
    import sympy
    x = sympy.symbols('x')
    for a in range(1, 41):
        s = (a & -a).bit_length() - 1; o = a >> s
        den = sympy.prod([sympy.cyclotomic_poly((1 << (s + 1)) * e, x) for e in sympy.divisors(o)])
        assert sympy.expand(den - (1 + x ** a)) == 0
        P = x ** (1 << s); assert sympy.expand((1 + P) * sum((-P) ** i for i in range(o)) - (1 + x ** a)) == 0
    assert 8193 == 3 * 2731 and sympy.isprime(2731)
    print("PASS IS4  1 + p^a = prod_{e | o} Phi_{2^(s+1) e}(p) = (1 + P)(1 - P + ... + P^(o-1)), P = p^(2^s)  (a <= 40);  at a* = 8193 = 3 * 2731: 1/P(pierce) = Phi_6 Phi_5462 Phi_16386 (p)")
if __name__ == "__main__":
    IS1(); IS2(); IS3(); IS4()
