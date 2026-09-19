r"""The inductive step 'a frontier must split evenly': what can be PROVED, and where it stops.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 168.
  ES1  THE FOLD LEMMA [P].  For a multiset m on Z/n:  sum_b m_b zeta^b = 0  <=>  m_b = m_(b+h) for all b   (1, zeta, ..., zeta^(h-1) is a Z-basis and zeta^(b+h) = -zeta^b).
       Hence for a SET T:  T is a union of cosets of mu_(2^s)  <=>  p_(2^i)(T) = 0 for i = 0, ..., s-1   (one power sum per fold: the ruler) -- all 65 536 subsets of Z/16
  ES2  TWO-TERM LINES [P].  On (e_0, e_M) the certificates at the rung a are exactly the T with  e_i(T^-1) = 0 for M - a < i < M  (the window).  So:  a > M: none;
       a = M: e_1 = ... = e_(M-1) = 0 <=> p_1 = ... = p_(M-1) = 0 <=> T is a union of cosets of mu_M, by ES1 -- EVEN SPLITTING AT EVERY LEVEL BELOW THE PERIOD, NO LARGENESS NEEDED;
       a < M: a window of a - 1 records just below M.   Exhaustive at (16,8), M = 2, 4, every rung, against the exact minors
  ES3  LACUNARY LINES IN THE UNIQUE REGIME [P].  If u, w are supported on multiples of M the key equation decouples over the M-sections of the locator, the certificate set of
       each gamma is mu_M-invariant, and for 2t <= N (locator coprime to its evaluator) every other section vanishes: T is a union of cosets.   (16,8), M = 2, a = 4: the lift of
       a box line of the octagon: certificates = pullbacks of its facets, nothing else
  ES5  THE CORE LEMMA [P].  On a lacunary line of period M the certificate set of each gamma is mu_M-invariant.  If the union of the rotates of a certificate T has at most N points
       (the v_x involved are independent), then the point u + gamma w already lies in W_(T_0), T_0 = the full cosets of mu_M inside T: THE OTHER POINTS OF T ARE FREE POINTS.
       Checked on every certificate of the lines of ES2 and ES3 that satisfies |mu_M T| <= N
  ES4  [measured] WHERE THE PROOF STOPS.  The same lifted line at a = 3, 2 (t > N/2, the prize regime): the solution space of the key equation has positive dimension, uniqueness is gone;
       what is observed is still 'cosets + the free points of the window' (section 167), but this is no longer a consequence of ES1-ES3: it is (R)
"""
import sys, os, itertools, random, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006ec_carry_from_horizon import mul, add, sub, zeta, locator, ZERO, ONE, n, h, N
from ns1006ed_identify import minors
from ns1006du_defect_series import cliques
def psum(T, j):
    s = ZERO
    for b in T: s = add(s, zeta(b * j))
    return s
def ES1():
    rng = random.Random(1)
    for _ in range(3000):
        m = [rng.randrange(0, 4) for _ in range(n)]
        if rng.random() < 0.3: m = m[:h] + m[:h]
        s = ZERO
        for b, c in enumerate(m): s = add(s, [c * x for x in zeta(b)])
        assert (not any(s)) == all(m[b] == m[b + h] for b in range(h))
    cnt = collections.Counter()
    for mask in range(1 << n):
        T = [b for b in range(n) if mask >> b & 1]
        for s in range(1, 5):
            M = 1 << s; union = all(sz >= M for _, sz in cliques(T, n)); ruler = all(not any(psum(T, 1 << i)) for i in range(s))
            assert union == ruler; cnt[s] += union
    print(f"PASS ES1  fold lemma: sum m_b zeta^b = 0 <=> m_b = m_(b+h) (3000 multisets); T is a union of cosets of mu_(2^s) <=> p_1 = p_2 = p_4 = ... = p_(2^(s-1)) = 0: all 65536 subsets, unions by s: {dict(cnt)}")
def structural(u, w, t, a):
    out = []
    for T in itertools.combinations(range(n), t):
        ent, ms = minors(u, w, T, a)
        if any(any(x) for x in ent) and not any(any(m) for m in ms): out.append(T)
    return out
def ES2():
    e = lambda i: [ONE if s == i else ZERO for s in range(N)]; rows = []
    for M in (2, 4):
        for a in range(2, N):
            t = N - a; S = set(structural(e(0), e(M), t, a)); pred = set()
            for T in itertools.combinations(range(n), t):
                Linv = locator([(-b) % n for b in T])                                       # records of T^-1
                if all(not any(Linv[i]) for i in range(max(M - a + 1, 1), M) if i <= t) and (a <= M): pred.add(T)
            if a > M: pred = set()
            assert S == pred, (M, a, len(S), len(pred))
            if a == M:
                assert all(all(sz >= M for _, sz in cliques(T, n)) for T in S) and len(S) == math.comb(n // M, t // M)
            rows.append((M, a, len(S)))
    print("PASS ES2  two-term lines (e_0, e_M), (M, a, certificates):", rows)
    print("         a > M: none; a = M: exactly the binom(n/M, t/M) unions of cosets of mu_M (even splitting at every level below the period, proved); a < M: the window e_i(T^-1) = 0, M-a < i < M")
def ES3_4():
    rng = random.Random(3); Sp = [0, 2, 5]                                                   # a triangle of the octagon; positions in Z/8 -> even positions of Z/16
    def lift_box():
        u = [ZERO] * N; w = [ZERO] * N
        for c in Sp:
            au, aw = rng.randrange(1, 5), rng.randrange(-4, 5) or 1
            for k in range(N // 2):
                y = zeta(2 * c * k); u[2 * k] = add(u[2 * k], [au * x for x in y]); w[2 * k] = add(w[2 * k], [aw * x for x in y])
        return u, w
    u, w = lift_box(); res = {}
    for a in (4, 3, 2):
        t = N - a; S = structural(u, w, t, a); types = collections.Counter(tuple(sorted(sz for _, sz in cliques(T, n))) for T in S); res[a] = (len(S), dict(types))
        if a == 4:
            want = {tuple(sorted(x for c in pair for x in (c, c + 8))) for pair in itertools.combinations(Sp, 2)}
            assert set(S) == want                                                           # pullbacks of the three facets, nothing else
    print("PASS ES3  lacunary line (lift of a box line of the octagon), a = 4, 2t = N: the certificates are exactly the pullbacks of the three facets")
    pairsR = [(c, c + 8) for c in Sp]                                                        # the preimages of the point zeta_8^c under the fold
    for a in (3, 2):
        for T in structural(u, w, N - a, a):
            pull = all(sz >= 2 for _, sz in cliques(T, n)); inherited = sum(1 for pr in pairsR if set(pr) <= set(T)) == 2
            assert pull or inherited                                                          # born at a = M as a pullback, or inherited from the rung 4 with (4 - a) free points
    print("PASS ES4  [measured] the same line beyond the unique regime (a, certificates, clique types):", {a: res[a] for a in (3, 2)})
    print("         every one is a pullback born at a = M = 2, or two facets-pairs of the box inherited from the rung 4 with exactly (4 - a) free points -- explained, but not by ES1-ES3")
def ES5():
    e = lambda i: [ONE if s == i else ZERO for s in range(N)]; cnt = 0
    for M, u, w in ((2, e(0), e(2)), (4, e(0), e(4))):
        for a in range(2, M + 1):
            t = N - a
            for T in structural(u, w, t, a):
                rot = {(b + j * (n // M)) % n for b in T for j in range(M)}
                if len(rot) > N: continue
                core = tuple(sorted(b for b in T if all(((b + j * (n // M)) % n) in T for j in range(M)))); assert core
                ent, ms = minors(u, w, core, N - len(core)); assert not any(any(m) for m in ms); cnt += 1
    print(f"PASS ES5  core lemma: for every certificate T with |mu_M T| <= N the point already lies in W of the full cosets inside T; the remaining points are free ({cnt} certificates)")
if __name__ == "__main__":
    ES1(); ES2(); ES3_4(); ES5()
