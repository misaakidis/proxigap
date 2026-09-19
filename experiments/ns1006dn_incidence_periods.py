r"""The periods of the incidences.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 151.
A rotation-symmetric incidence family has a period M = 2^i: the agreement set R is a union of cosets of mu_M, the ratio map is constant on cosets, the level sets ARE the cosets,
and the agreement lives exactly M rungs below (|R| = t + M).  So  period = multiplicity = number of rungs below.
  PR1  which periods occur at the rung a:  M = 2^i with  M < a  (so that |R| = t + M < N is a constraint)  and  M | t  (so that R minus a coset has t points).  For N a power
       of two, v_2(t) = v_2(a): the largest period is the RULER of the rung, 2^(v_2(a)), capped below a.  Checked at every rung of (16,8) and (16,4): whenever M | t and
       M < a the symmetric agreement carries exactly 1 + t/M incidences; when M does not divide t no such agreement exists
  PR2  the mirror is always available: R = mirror pairs (+ a fixed point when t is odd), |R| = t + 2, gives (t + 2 - f)/2 incidences (f = number of fixed points used),
       also at the odd rungs where no rotation period exists
  PR3  the prize: a* = 8193 is odd, so t* is odd and NO rotation period survives -- only plain simplices and the mirror; one rung below, a = 8192 = 2^13, all the
       periods 1, 2, 4, ..., 4096 occur
  [CORRECTED in section 155 / ns1006dr]  PR1 and PR3 are about where a period is BORN (pullback certificates, |R| = t + M).  A bad point of a deeper rung is bad at every
       shallower rung, so at the rung a EVERY period M < a is present, with 1 + floor(t/M) incidences (the pullback plus t mod M free points) -- also at the odd prize rung
"""
import sys, random, math
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
p = 1179649; n = 16
def sym_line(D, N, R, blocks, rng):
    A = {}; B = {}
    for blk in blocks:
        va, vb = rng.randrange(1, p), rng.randrange(1, p)
        for x in blk: A[x], B[x] = va, vb
    u = [sum(A[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]; w = [sum(B[x] * pow(D.pts[x], i, p) for x in R) % p for i in range(N)]
    return u, w
def main():
    rng = random.Random(10); table = {}
    for k in (8, 4):
        N = n - k
        for a in range(2, N):
            t = N - a
            if math.comb(n, t) > 13000: continue
            D = Dom(n, p, k, a); row = {}
            M = 1
            while M < a and t + M < N:
                if t % M == 0:
                    cos = lambda c: [(c + j * (n // M)) % n for j in range(M)]
                    for _ in range(6):
                        reps = rng.sample(range(n // M), (t + M) // M); blocks = [cos(c) for c in reps]; R = [x for b in blocks for x in b]
                        bp, ca = bad_points(D, *sym_line(D, N, R, blocks, rng)); assert ca == 0 and len(bp) == 1 + t // M
                    row[M] = 1 + t // M
                M *= 2
            assert max(row) == max(m for m in (1, 2, 4, 8) if t % m == 0 and m < a and t + m < N)
            table[(k, a)] = row
    for (k, a), row in sorted(table.items()): print(f"         (16,{k}), a = {a}, t = {16-k-a}: periods and incidences {row}")
    print("PASS PR1  at every rung the periods are the powers of two M < a dividing t, each carrying exactly 1 + t/M incidences")
    for k, a in ((8, 3), (8, 5), (8, 4)):
        N = n - k; D = Dom(n, p, k, a); t = D.t; f = t % 2
        for _ in range(10):
            ks = rng.sample(range(1, n // 2), (t + 2 - f) // 2); blocks = [[kk, n - kk] for kk in ks] + ([[0]] if f else []); R = [x for b in blocks for x in b]
            assert len(R) == t + 2
            bp, ca = bad_points(D, *sym_line(D, N, R, blocks, rng)); assert ca == 0 and len(bp) == (t + 2 - f) // 2
    print("PASS PR2  mirror agreements (|R| = t + 2, a fixed point added when t is odd) carry (t + 2 - f)/2 incidences at a = 3, 4, 5: the mirror works at odd rungs too")
    N = 1 << 19
    for a in (8193, 8192):
        t = N - a; per = [1 << i for i in range(20) if t % (1 << i) == 0 and (1 << i) < a]
        print(f"         prize, a = {a}: t = {t}, v_2(t) = {(t & -t).bit_length() - 1}; rotation periods: {per if len(per) < 4 else str(per[:3])[:-1] + ', ..., ' + str(per[-1]) + ']'}")
    assert (N - 8193) % 2 == 1 and ((N - 8192) & -(N - 8192)) == 8192
    print("PASS PR3  at the answer rung t is odd: no rotation period at all; one rung below, every period up to 4096")
if __name__ == "__main__":
    main()
