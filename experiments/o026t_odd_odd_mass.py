"""O026t -- THE ODD-ODD STRATUM BY MASS: the (3,3) kill at digit 1 [P], and the matching-depth table by half sizes [M].

Odd A, B in Z/N, a = e1(A), b = e1(B) units, gamma(a), gamma(b) in (w^4), E2 = e2(A) + y e2(B),
m(A,B) = min(v(E2 + gamma(a)), v(E2 + y gamma(b))).   Phase of S = 2A u (2B+1) <=> m = N.
  digit 0 of E2 = C(|A|,2) + C(|B|,2)          -> m >= 1  <=>  |A| = |B| (mod 4)
  digit 1 of E2 = |A_e||A_o| + |B_e||B_o| + C(|B|,2) = C(|B|,2)   (|A| odd => one of |A_e|,|A_o| even)
                                                -> m >= 2  <=>  |A| = |B| = 1 (mod 4)
THEOREM [P]: an odd-odd pair with |A| = |B| = 3 (mod 4) has m <= 1; an odd-odd phase member needs |A| = |B| = 1 (mod 4).
TABLE [M, exhaustive N = 8, 16]: max m by (|A|,|B|):  N=16, sizes 1,5,9,13:
     (1,1)=16 (mass 2), (1,5)=8, (1,9)=12, (1,13)=8, (5,5)=9, (5,9)=8, (5,13)=9, (9,9)=13, (9,13)=8, (13,13)=9.
  The maximum N-3 is attained only at |A| = |B| = N/2 + 1 (also at N = 8: (5,5) = 5; N = 4: (3,3) = 1), and every extremal
  set is a regular structure plus one point: class counts mod 4 of shape (2,2,2,3) or (0,0,0,1) at N = 16.
Run: python3 experiments/o026t_odd_odd_mass.py   (~30 s)"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, gamma, superset_zeta
from collections import defaultdict, Counter
def b2i(v): return sum(b << i for i, b in enumerate(v))
EXPECT16 = {(1,1):16,(1,5):8,(1,9):12,(1,13):8,(5,5):9,(5,9):8,(5,13):9,(9,9):13,(9,13):8,(13,13):9}
for N in (8, 16):
    mask = (1 << N) - 1
    ctz = np.full(1 << N, N, dtype=np.int8)
    for x in range(1, 1 << N): ctz[x] = (x & -x).bit_length() - 1
    sets = [m for m in range(1 << N) if bin(m).count('1') % 2 == 1]
    E2 = np.zeros(len(sets), dtype=np.int64); G = np.zeros(len(sets), dtype=np.int64); SZ = np.zeros(len(sets), dtype=np.int64)
    for i, m in enumerate(sets):
        A = [j for j in range(N) if m >> j & 1]; SZ[i] = len(A)
        E2[i] = b2i(superset_zeta(ek(A, 2, N), N)); G[i] = b2i(gamma(ek(A, 1, N), N))
    ymul = lambda f: (f ^ (f << 1)) & mask
    YE2, YG = ymul(E2), ymul(G); best = defaultdict(int); shapes = Counter()
    for i in range(len(sets)):
        Da = (E2[i] ^ G[i]) ^ YE2; Db = E2[i] ^ YE2 ^ YG
        m = np.minimum(ctz[Da], ctz[Db])
        ka = int(SZ[i])
        for kb in range(1, N + 1, 2):
            sel = (SZ == kb)
            best[(ka, kb)] = max(best[(ka, kb)], int(m[sel].max()))
        if ka % 4 == 3: assert int(m[SZ % 4 == 3].max()) <= 1                       # the (3,3) kill
        if ka % 4 != 1: assert int(m[SZ % 4 != ka % 4].max()) == 0                  # digit 0
        for j in np.nonzero(m >= N - 3)[0]:
            if ka + int(SZ[j]) >= 6:
                A = [t for t in range(N) if sets[i] >> t & 1]
                shapes[(ka, int(SZ[j]), tuple(sorted(Counter(t % 4 for t in A)[r] % 4 for r in range(4))))] += 1
    ks = [k for k in range(1, N + 1, 2)]
    print(f"N={N}: max m by (|A|,|B|), sizes {ks}:")
    for ka in ks: print(f"   |A|={ka:2d}:", [best[(ka, kb)] for kb in ks])
    print("   extremal (m = N-3, mass >= 6): (|A|,|B|, sorted class counts mod 4 of A) ->", dict(shapes))
    if N == 16:
        assert all(best[k] == v for k, v in EXPECT16.items())
        assert set(k[:2] for k in shapes) == {(9, 9)} and set(k[2] for k in shapes) == {(2, 2, 2, 3), (0, 0, 0, 1)}
    if N == 8: assert set(k[:2] for k in shapes) == {(5, 5)}
print("all assertions passed")
