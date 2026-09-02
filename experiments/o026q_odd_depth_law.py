"""O026q -- THE ODD-DEPTH THEOREM, the quantitative even-split law, and the radial table v(e1) -> max v(e3).

S subset Z/h, e_k(S) in R_h = F2[y]/(y^h-1) = F2[w]/(w^h), v = w-adic depth.  Halves A = S_even/2, B = (S_odd-1)/2 in Z/n, n = h/2;
a = e1(A), b = e1(B);  e1(S) = F(a+b) + w F(b),  v(e1(S)) = min(2v'(a+b), 2v'(b)+1).
Newton mod 2:  e3(X) = Gamma(e1(X)) + e1(X) e2(X),  Gamma(x) = sigma3(x) + x^3.   For x = w^k u (u a unit, k >= 1):
Gamma(x) = w^k (u3^k sigma3(u) + w^{2k} u^3),  u3 = 1+w+w^2,  so v'(Gamma(x)) = k exactly;  for a unit, Gamma(u) = u gamma(u) in (w^4).
e3(S) = F(E+O) + w F(O)  with  E = Gamma(a) + a E2,  O = y Gamma(b) + b E2,  E2 = e2(A) + y e2(B).

THEOREM (odd depth)  [P].   If v(e1(S)) = 2k+1 with k >= 1, then v(e3(S)) <= 2k+2 = v(e1(S)) + 1.
  Proof.  v(e1(S)) odd  <=>  v'(a) = v'(b) = k and v'(a+b) = k+j, j >= 1.  Write a = w^k u_a, b = w^k u_b, u_a + u_b = w^j c (c a unit).
  Gamma(a) + y Gamma(b) = w^k u3^k [sigma3(u_a) + y sigma3(u_b)] + w^{3k}(u_a^3 + y u_b^3)
                        = w^{k+1} u3^k [sigma3(u_a) + y w^{j-1} u3^j sigma3(c)] + w^{3k}(...),      using  sigma3(u_a)+y sigma3(u_b) = w sigma3(u_a) + y sigma3(u_a+u_b).
  (j >= 2)  digit k+1 of Gamma(a)+yGamma(b) is 1; (a+b)E2 in (w^{k+2}); 3k >= k+2.  So v'(E+O) = k+1 and v(e3(S)) <= 2k+2.
  (j = 1)   Gamma(a)+yGamma(b) in (w^{k+2}); digit k+1 of E+O is the digit 0 of c E2, i.e. eps := E2 mod w.
            eps = 1: v'(E+O) = k+1, v(e3(S)) <= 2k+2.    eps = 0: digit k of O = [y u3^k sigma3(u_b)]_0 + [u_b E2]_0 = 1, v'(O) = k, v(e3(S)) <= 2k+1.  QED
  Corollary: a phase member has v(e1(S)) even or = 1.   The case k = 0 (v(e1) = 1: an odd number of odd elements) is the EVEN-SPLIT LAW,
  where the mechanism is absent because Gamma(unit) is deep;  there the exhaustive bound is at the TOP:
QUANTITATIVE EVEN-SPLIT LAW  [M, exhaustive]:  v(e1(S)) = 1, |S| >= 6  =>  v(e3(S)) <= h-5, attained;  equivalently the odd-odd matching
  depth m(A,B) = min(v(E2+gamma(a)), v(E2+y gamma(b))) is <= n-3 for odd A,B in Z/n (n = 4, 8, 16: max m = 1, 5, 13; attained by 16, 64, 2304 pairs).
  Equivalent forms [P]: the two reflection defects D_a = rho(A) + y e2(B), D_b = e2(A) + y rho(B) are never both 2-periodic (never both in ann(w^2));
  e3(S) is never 4-periodic;  the four harmonic equations of O026 §19 are never all constant (all in ann(w') = {0, 1'}).
  Extremal pairs at n = 16 (m = 13): 2048 with v(e2A) = v(e2B) = 7, v(gamma) = 12, v(gamma(a)+y gamma(b)) = 13,  and 256 ON THE SPINE
  (gamma(a) = gamma(b) = 0, v(e2A) = v(e2B) = 12, E2 of depth 13).
RADIAL TABLE [M, exhaustive h = 16]:  v(e1) -> max v(e3) over mass >= 6:  1->11 (= h-5), 2->14, 3->4, 4->16, 5->6, 6->12, 7->7, 8->16, then v -> v.
Run: python3 experiments/o026q_odd_depth_law.py   (~1 min)"""
import sys, os, random, itertools, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, gamma, superset_zeta, depth
from collections import Counter, defaultdict
random.seed(7)
def vw(f, n): return depth(f, n) if any(f) else n
def e1m(S, h):
    v = [0] * h
    for s in S: v[s % h] ^= 1
    return v
def e3m(S, h):
    v = [0] * h
    for a, b, c in itertools.combinations(S, 3): v[(a + b + c) % h] ^= 1
    return v

# ---- the odd-depth theorem: exhaustive h = 16 (sets), sampled h = 32 (sets) and multisets at n = 16
h = 16; best = defaultdict(lambda: -1)
for m in range(1 << h):
    S = [i for i in range(h) if m >> i & 1]
    if len(S) < 6: continue
    v1, v3 = vw(e1m(S, h), h), vw(e3m(S, h), h)
    if v1 % 2 == 1 and v1 >= 3: assert v3 <= v1 + 1, (S, v1, v3)
    best[v1] = max(best[v1], v3)
tab = dict(sorted(best.items())); print("radial table h=16 (v(e1) -> max v(e3)):", tab)
assert tab[1] == 11 and tab[3] == 4 and tab[5] == 6 and tab[2] == 14 and tab[4] == 16 and tab[8] == 16
att = Counter()
for _ in range(200000):
    h = 32; S = sorted(random.sample(range(h), random.choice([6, 10, 14, 18, 22, 26])))
    v1, v3 = vw(e1m(S, h), h), vw(e3m(S, h), h)
    if v1 % 2 == 1 and v1 >= 3:
        assert v3 <= v1 + 1, (S, v1, v3); att[(v1, v3 == v1 + 1)] += 1
    S = [random.randrange(16) for _ in range(random.randrange(6, 15))]                       # multisets
    v1, v3 = vw(e1m(S, 16), 16), vw(e3m(S, 16), 16)
    if v1 % 2 == 1 and v1 >= 3: assert v3 <= v1 + 1, (S, v1, v3)
print("odd-depth theorem: h=16 exhaustive, h=32 sampled sets and n=16 multisets; bound attained at h=32 for v(e1) =",
      sorted(v for (v, a) in att if a))

# ---- the quantitative even-split law: exhaustive odd-odd matching depth at n = 4, 8, 16
def b2i(v): return sum(b << i for i, b in enumerate(v))
EXPECT = {4: (1, 16), 8: (5, 64), 16: (13, 2304)}
for N in (4, 8, 16):
    mask = (1 << N) - 1
    ctz = np.full(1 << N, N, dtype=np.int8)
    for x in range(1, 1 << N): ctz[x] = (x & -x).bit_length() - 1
    sets = [m for m in range(1 << N) if bin(m).count('1') % 2 == 1]
    E2 = np.zeros(len(sets), dtype=np.int64); G = np.zeros(len(sets), dtype=np.int64); SZ = np.zeros(len(sets), dtype=np.int64)
    for i, m in enumerate(sets):
        A = [j for j in range(N) if m >> j & 1]; SZ[i] = len(A)
        E2[i] = b2i(superset_zeta(ek(A, 2, N), N)); G[i] = b2i(gamma(ek(A, 1, N), N))
    ymul = lambda f: (f ^ (f << 1)) & mask
    YE2, YG = ymul(E2), ymul(G); mx = -1; cnt = 0; classes = Counter()
    for i in range(len(sets)):
        ok = (SZ + SZ[i]) >= 6
        Da = (E2[i] ^ G[i]) ^ YE2; Db = E2[i] ^ YE2 ^ YG
        m = np.where(ok, np.minimum(ctz[Da], ctz[Db]), -1)
        mm = int(m.max()); mx = max(mx, mm)
        for j in np.nonzero(m >= N - 3)[0]:
            cnt += 1
            if N == 16:
                vE = lambda x: N if x == 0 else (x & -x).bit_length() - 1
                classes[(vE(int(E2[i])), vE(int(G[i])), vE(int(G[i]) ^ int(YG[j])))] += 1
            # the defects: at most one of D_a, D_b is 2-periodic (in (w^{N-2}))
            assert not (ctz[Da[j]] >= N - 2 and ctz[Db[j]] >= N - 2)
    assert (mx, cnt) == EXPECT[N], (N, mx, cnt)
    print(f"n={N}: max odd-odd matching depth = {mx} = n-3 (phase needs {N}); extremal pairs {cnt}", "" if N < 16 else f"; classes (v e2A, v gamma a, v(C)): {dict(classes)}")
assert classes == Counter({(7, 12, 13): 2048, (12, 16, 16): 256})
print("all assertions passed")
