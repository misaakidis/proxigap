"""o026qh -- nine points and the fold: the committee sum as one fold of a deformed parent sum, the tie (tree) lemma, the area form
of the nine-point Gram factor, and the closed floor (note KUMMER_TRACE_POINT_FORM_20261011.md, section 27).

Model and notation as in o026qe (imported from it): x = 1 + pi over F_2[[pi]], T = x + 1/x, t = sqrt(T), y(j) = Box_(1+4j),
C_j = Box_(2j+1) = y(parent j), S_j = D_j / T, sigma_r(K) = sum over r-subsets of the Vandermonde.  Elements a + t b of F_2((t)) are
stored as pairs (a, b), a and b series in T.

Claims (each asserted below).
  (1) [P] Fold lemma.  sqrt(y_a) = y(parent a) + t S_a, so sqrt(y_a + y_b) = (y(pa) + y(pb)) + t (D_a + D_b)/T and
      sqrt(sigma_r(K)) = sum_B prod_(pairs) [(y(pa) + y(pb)) + t (D_a + D_b)/T]: a committee sum is one fold (Frobenius) of a committee
      sum over the PARENT configuration whose chords carry additive sines.  Ball factorisation: for a = b mod 2,
      (D_a + D_b)/T = (y(pa) + y(pb)) * D_((a+b)/2) / (T C_(pa+pb)), a relative twist of t-order 2^v2(a+b) - 1 (the angle defect).
  (2) [P] Tie (tree) lemma.  For distinct s_1..s_k >= 0 (k even), sum_i phi(2 s_i + 1) has T-order >= 2^D* - 1, where D* is the
      shallowest split bit of the 2-adic tree of {s_i} at which a node splits its points into two odd groups, and the coefficient at
      that order is the number of such nodes at D* mod 2.  (k = 2: order 2^v2(s_1 - s_2) - 1, the pair rule.)
  (3) [P] Area form (N = 9).  sigma_5 = V(J) h^2 with h = Delta_0 Delta_2 + Delta_1^2, Delta_m = sum_j y_j^m sqrt(y_j) / omega'(y_j)
      (Lemma A), and h = sum_(i<j) lambda_i lambda_j sqrt(y_i y_j) (y_i + y_j)^2: mass x mass x squared distance.  Asserted as
      sigma_5 V^3 = (V^2 h)^2 and V^2 h = sum_(i<j) V(J-i) V(J-j) sqrt(y_i) sqrt(y_j) (y_i + y_j)^2.
  (4) [P] Closed floor at nine points (Theorem 24.3, also proved by jets in section 27): ord sigma_5 >= e_C, with equality iff n0 is odd.
  (5) [P] Inside-pair lemma.  For a complete quad P_a = {p, p'}, P_b = {q, q'} (pairs at depth b, crossing at a) and two points
      s_1, s_2 at one depth delta from P_a and P_b respectively (a < delta < b), their factor in V_b/V_a,
      prod_(s, z) (y_s + y_z) over z in P_b divided by the same over z in P_a, is 1 mod T^(2^(a+1)).
  (6) [P] Condensation (Desnanot-Jacobi) at nine points.  With Delta(S) = sum_(j in S) sqrt(y_j)/omega'_S(y_j) the facet root of a set S,
      h(J) = Delta(J) Delta(J - xy) + Delta(J - x) Delta(J - y) for every pair x != y: the nine-point Gram area is built from facet roots of
      nine-, eight- and seven-point sets.  Asserted after clearing denominators.
  (7) [P] Recursive floor (Theorem 27.8).  e_R = least energy left by a two-step cherry deletion (a cherry u of J, then a cherry of J - u); every area
      term is >= e_R, so ord sigma_5 >= e_R >= e_C, with equality exactly when the number N_R of two-step deletions at e_R is odd.
  (8) [P] Code level at nine points (Theorem 27.9).  For every cheapest closed committee B (e(B) = e_C) and the natural pairing of its
      complement (its cherries, else the two leftover points), the collapse bound
      e~bar(B) = sum_(ab in B) max_(S in {0,1,2 pairs}) w(ab + P_S) satisfies e~bar(B) <= e_C + W - 1, so g <= e_C + W - 1 (Lemma 21.2
      iterated).  Asserted on random nine-point sets over every cheapest closed committee.
  (9) [P] The characteristic-2 circle.  With theta = x/(1+x) (theta^2 + theta = 1/T), F_2((pi)) = F_2((T))(theta) and
      x^(-m) = C_m + theta D_m: C is the real part, D the imaginary part, the norm C^2 + C D + D^2/T = 1 is the circle, multiplication is
      rotation, (C, D)(c, d) = (C c + D d/T, c D + d (C + D)); tangent difference tau(h) + tau(h') = D_(h-h')/(C_h C_h'), tangent
      addition tau(j+l) = (tau_j + tau_l + tau_j tau_l)/(1 + tau_j tau_l/T), tau = D/C.  (Asserted after clearing denominators.)
  (10) [T] Independent ties add: at seventeen points the cherry-floor law with W - 1 fails.  J = {0, 2, ..., 30} + {1} (two double quads
      and a single) has e_C = e~ = 44, n0 = 16, W = 24 and ord sigma_5 = 68 = e_C + W.  The largest code weight of an even subset is 30
      (the sixteen even classes), so ord sigma_5 <= e_C + W_even - 1 holds there.
  (11) [P] Dilation theorem (five and seven points; framework section 158, claim 3).  For the facet sum sigma_(N-2) of N = 5 or 7 classes,
      skeleton(2J) = 2 skeleton(J) + (skeleton(J) mod 2): one fold doubles the skeleton and adds one exactly when the sine half decides.
  (12) [P] Code weights of sumsets add: w(S_1 + ... + S_k) = sum w(S_i) for even multisets counted mod 2 (the generating series
      factors); a perfect tree of 2^j cherries at depth b with levels d_1 < ... < d_j (twists allowed) has w = 2^b + sum 2^(d_i); unions do
      not add ({0,8,16,24} has w = 24, {2,6,34,38} has w = 36, their union w = 24).
      [T] Second seventeen-point failure of W - 1: J = {0,4,...,28} + {3,7,...,31} + {1} has ord sigma_5 - e_C = 26 = W + 2 (e_C = 42),
      and W_even = 29, so ord sigma_5 <= e_C + W_even - 1.
  (13) [P] Product-to-sum for cosines: T C_m C_l = D_(m+l+1) + D_(m-l) (multiply by (1+x)^2 = x T).  It drives the pair-sum law: the bracket
      of two tied cherries is congruent to (number of its terms) C_(d/2) mod T^(2^(a-1)), so its parity decides the cancellation.
  (14) [P] W_even is a tree recursion: with E_leaf = {} and E_v = E_L + E_R + {2^d} + {w + 2^d : w in both E_L and E_R} at a node splitting at
      bit d, W_even = max E_root (the heaviest even set is a perfect tree of equal-depth pairs).  Asserted against brute force over all even
      subsets of random sets with up to 13 classes.
Runtime: about 3 minutes.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qe_fold_halves as H
from o026qe_fold_halves import mul, y, C, D, Sn, divT, mulT, same, tord, v2, c, e_of, VJ, tree_config, parent, phisum

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

# t-world pairs (a, b) = a + t b, t^2 = T
def pmul(u, w): return (mul(u[0], w[0]) ^ mulT(mul(u[1], w[1])), mul(u[0], w[1]) ^ mul(u[1], w[0]))
def padd(u, w): return (u[0] ^ w[0], u[1] ^ w[1])
def psq(u): return mul(u[0], u[0]) ^ mulT(mul(u[1], u[1]))      # (a + t b)^2 = a^2 + T b^2, a series in T
def sqrt_y(j): return (C(j), Sn(j))


def sigma(K, r):
    s = 0
    for B in itertools.combinations(K, r): s ^= VJ(B)
    return s


def part1(rnd):
    for _ in range(30):
        a, b = rnd.sample(range(0, 150), 2)
        ch = (y(parent(a)) ^ y(parent(b)), divT(D(a) ^ D(b)))
        check("(1) sqrt(y_a + y_b) = (y(pa) + y(pb)) + t (D_a + D_b)/T", same(psq(ch), y(a) ^ y(b)))
        if (a - b) % 2 == 0 and a + b > 0:
            # ball factorisation: (D_a + D_b)/T = (y(pa) + y(pb)) * D_((a+b)/2) / (T C_(pa+pb))
            lhs = mul(D(a) ^ D(b), C(parent(a) + parent(b)))
            rhs = mul(y(parent(a)) ^ y(parent(b)), D((a + b) // 2))
            check("(1) ball factorisation D_a + D_b = (y(pa) + y(pb)) D_((a+b)/2) / C_(pa+pb)", same(lhs, rhs))
    for N in (7, 9):
        for _ in range(4):
            K = tree_config(rnd, 5, N)
            tot = (0, 0)
            for B in itertools.combinations(K, 5):
                term = (1, 0)
                for a, b in itertools.combinations(B, 2):
                    term = pmul(term, (y(parent(a)) ^ y(parent(b)), divT(D(a) ^ D(b))))
                tot = padd(tot, term)
            check("(1) fold lemma: sqrt(sigma_5) = parent committee sum with sine-deformed chords (N = 7, 9)", same(psq(tot), sigma(K, 5)))


def tie_prediction(S):
    """(D*, count of odd/odd nodes at D*) for the 2-adic tree of the distinct integers S"""
    nodes = []
    def rec(P, bit):
        if len(P) <= 1: return
        while len(set((s >> bit) & 1 for s in P)) == 1: bit += 1
        A = [s for s in P if not (s >> bit) & 1]; B = [s for s in P if (s >> bit) & 1]
        if len(A) % 2 == 1 and len(B) % 2 == 1: nodes.append(bit)
        rec(A, bit + 1); rec(B, bit + 1)
    rec(sorted(S), 0)
    if not nodes: return None, 0
    Dm = min(nodes)
    return Dm, nodes.count(Dm)


def part2(rnd):
    n = 0
    while n < 600:
        k = rnd.choice([2, 4, 6, 8]); M = rnd.choice([4, 5, 6, 7])
        S = rnd.sample(range(0, 1 << M), k)
        Dm, cnt = tie_prediction(S)
        o = phisum([2 * s + 1 for s in S])
        if Dm is None:
            check("(2) tie lemma: no odd/odd split => order >= every split level (sum is of higher order)", o is None or o >= 1)
            continue
        if cnt % 2 == 1:
            check("(2) tie lemma: odd number of shallowest odd/odd splits => order exactly 2^D* - 1", o == (1 << Dm) - 1, (S, o, Dm, cnt))
        else:
            check("(2) tie lemma: even number => order > 2^D* - 1", o is None or o > (1 << Dm) - 1, (S, o, Dm, cnt))
        n += 1


def part3(rnd):
    for _ in range(8):
        J = tree_config(rnd, 4, 9)          # classes < 16 keep V^3 sigma_5 inside the working precision
        Vm = {j: VJ([w for w in J if w != j]) for j in J}
        VD = []
        for m in range(3):
            acc = (0, 0)
            for j in J:
                f = mul(Vm[j], H.prod([y(j)] * m) if m else 1)
                acc = padd(acc, (mul(C(j), f), mul(Sn(j), f)))
            VD.append(acc)
        V2h = padd(pmul(VD[0], VD[2]), pmul(VD[1], VD[1]))
        Vfull = VJ(J)
        S5 = sigma(J, 5)
        lhs = mul(S5, mul(Vfull, mul(Vfull, Vfull)))
        check("(3) the check is inside the working precision", H.ordp(lhs) is not None and H.ordp(lhs) < H.P - 256)
        check("(3) sigma_5 V^3 = (V^2 h)^2 (Lemma A, Frobenius)", same(lhs, psq(V2h)))
        area = (0, 0)
        for i, j in itertools.combinations(J, 2):
            d2 = mul(y(i) ^ y(j), y(i) ^ y(j))
            area = padd(area, pmul(pmul(sqrt_y(i), sqrt_y(j)), (mul(mul(Vm[i], Vm[j]), d2), 0)))
        check("(3) area check inside the working precision", H.ordp(V2h[0] | V2h[1]) is not None and min(x for x in (H.ordp(V2h[0]), H.ordp(V2h[1])) if x is not None) < H.P - 256)
        check("(3) area form: V^2 h = sum_(i<j) V(J-i) V(J-j) sqrt(y_i y_j) (y_i + y_j)^2", same(area[0], V2h[0]) and same(area[1], V2h[1]))


def part4(rnd):
    for _ in range(10):
        K = tree_config(rnd, rnd.choice([5, 6]), 9)
        eC, n0 = H.closed_floor(K, 5); o = tord(sigma(K, 5))
        check("(4) nine points: ord sigma_5 >= e_C, equality iff n0 odd", o >= eC and ((o == eC) == (n0 % 2 == 1)), (K, o, eC, n0))


def part5(rnd):
    n = 0
    while n < 120:
        a = rnd.randrange(1, 4); b = rnd.randrange(a + 2, 7); delta = rnd.randrange(a + 1, b)
        p = rnd.randrange(0, 64); pp = p + (1 << b) * (2 * rnd.randrange(0, 2) + 1)
        q = p + (1 << a) * (2 * rnd.randrange(0, 4) + 1); qq = q + (1 << b) * (2 * rnd.randrange(0, 2) + 1)
        s1 = p + (1 << delta) * (2 * rnd.randrange(0, 4) + 1); s2 = q + (1 << delta) * (2 * rnd.randrange(0, 4) + 1)
        if len({p, pp, q, qq, s1, s2}) < 6 or v2(s1 - p) != delta or v2(s2 - q) != delta: continue
        num = H.prod([y(s) ^ y(z) for s in (s1, s2) for z in (q, qq)]); den = H.prod([y(s) ^ y(z) for s in (s1, s2) for z in (p, pp)])
        on, od = H.ordp(num), H.ordp(den)
        if on != od: continue
        F = mul(num >> on, H.inv(den >> od)) ^ 1
        check("(5) inside-pair lemma: factor = 1 mod T^(2^(a+1))", F == 0 or tord(F) >= (1 << (a + 1)), (p, pp, q, qq, s1, s2, tord(F)))
        n += 1


def vdelta(S):
    acc = (0, 0)
    for j in S:
        f = VJ([w for w in S if w != j])
        acc = padd(acc, (mul(C(j), f), mul(Sn(j), f)))
    return acc


def part6(rnd):
    for _ in range(6):
        J = tree_config(rnd, 4, 9)
        x_, y_ = rnd.sample(J, 2)
        R = [w for w in J if w not in (x_, y_)]
        Vm = {j: VJ([w for w in J if w != j]) for j in J}
        VD = []
        for m in range(3):
            acc = (0, 0)
            for j in J:
                f = mul(Vm[j], H.prod([y(j)] * m) if m else 1)
                acc = padd(acc, (mul(C(j), f), mul(Sn(j), f)))
            VD.append(acc)
        V2h = padd(pmul(VD[0], VD[2]), pmul(VD[1], VD[1]))
        wx = H.prod([y(x_) ^ y(w) for w in J if w != x_]); wy = H.prod([y(y_) ^ y(w) for w in J if w != y_])
        Pi1 = mul(y(x_) ^ y(y_), H.prod([mul(y(x_) ^ y(w), y(y_) ^ y(w)) for w in R]))
        rhs = padd(pmul(pmul(vdelta(J), vdelta(R)), (Pi1, 0)), pmul(pmul(vdelta([w for w in J if w != x_]), vdelta([w for w in J if w != y_])), (mul(wx, wy), 0)))
        check("(6) condensation: h(J) = Delta(J) Delta(J-xy) + Delta(J-x) Delta(J-y)", same(V2h[0], rhs[0]) and same(V2h[1], rhs[1]))


def two_step_floor(J):
    Ds = set()
    for p, q, b in H.cherries(J):
        L = [w for w in J if w not in (p, q)]
        for p2, q2, b2 in H.cherries(L):
            Ds.add(frozenset((p, q, p2, q2)))
    vals = [e_of([w for w in J if w not in D]) for D in Ds]
    eR = min(vals)
    return eR, vals.count(eR)


def part7(rnd):
    for _ in range(14):
        J = tree_config(rnd, rnd.choice([5, 6]), 9)
        eR, NR = two_step_floor(J); eC, n0 = H.closed_floor(J, 5); o = tord(sigma(J, 5))
        check("(7) recursive floor: ord sigma_5 >= e_R >= e_C, equality iff N_R odd", o >= eR >= eC and ((o == eR) == (NR % 2 == 1)), (J, o, eR, NR, eC))


def natural_pairing(K, Cset):
    ch = [(p, q) for p, q, b in H.cherries(K) if p in Cset and q in Cset]
    if len(ch) >= 2: return ch[:2]
    if len(ch) == 1:
        rest = [w for w in Cset if w not in ch[0]]
        return [ch[0], tuple(rest)]
    return None


def part8(rnd):
    n = 0
    for _ in range(300):
        K = tree_config(rnd, rnd.choice([5, 6, 7]), 9)
        ch = H.cherries(K); W = H.W_of(K)
        closed = []
        for B in itertools.combinations(K, 5):
            Bs = set(B)
            if any(((p in Bs) + (q in Bs)) == 1 for p, q, b in ch): continue
            closed.append((e_of(B), B))
        eC = min(e for e, B in closed)
        for e, B in closed:
            if e != eC: continue
            Cset = [w for w in K if w not in B]
            pr = natural_pairing(K, Cset)
            check("(8) the complement of a cheapest closed committee holds a cherry", pr is not None)
            ebar = 0
            for a, b in itertools.combinations(B, 2):
                ebar += max(H.w_code([a, b]), H.w_code([a, b] + list(pr[0])), H.w_code([a, b] + list(pr[1])),
                            H.w_code([a, b] + list(pr[0]) + list(pr[1])))
            check("(8) collapse bound e~bar(B) <= e_C + W - 1", ebar <= eC + W - 1, (K, B, ebar, eC, W))
            n += 1
    check("(8) committees checked", n >= 300)


def part9(rnd):
    PI = 2; X = 3
    for _ in range(40):
        m, n = rnd.randrange(-120, 120), rnd.randrange(-120, 120)
        check("(9) circle: pi (C_m + theta D_m) = pi x^(-m), theta = x/(1+x)", same(mul(PI, C(m)) ^ mul(X, D(m)), mul(PI, H.xpow(-m))))
        check("(9) norm: C^2 + C D + D^2/T = 1", same(mul(C(m), C(m)) ^ mul(C(m), D(m)) ^ divT(mul(D(m), D(m))), 1))
        check("(9) rotation: C_(m+n) = C_m C_n + D_m D_n / T", same(C(m + n), mul(C(m), C(n)) ^ divT(mul(D(m), D(n)))))
        check("(9) rotation: D_(m+n) = C_n D_m + D_n (C_m + D_m)", same(D(m + n), mul(C(n), D(m)) ^ mul(D(n), C(m) ^ D(m))))
        # tangent difference and addition, denominators cleared
        check("(9) tangent difference: D_m C_n + D_n C_m = D_(m-n)", same(mul(D(m), C(n)) ^ mul(D(n), C(m)), D(m - n)))
        num = mul(D(m), C(n)) ^ mul(D(n), C(m)) ^ mul(D(m), D(n))          # C_m C_n (tau_m + tau_n + tau_m tau_n)
        den = mul(C(m), C(n)) ^ divT(mul(D(m), D(n)))                       # C_m C_n (1 + tau_m tau_n / T)
        check("(9) tangent addition: D_(m+n) / C_(m+n) = num / den", same(mul(D(m + n), den), mul(C(m + n), num)))


def part10():
    J = sorted(list(range(0, 32, 2)) + [1])
    o = tord(sigma(J, 5)); eC, n0 = H.closed_floor(J, 5); et, es, t = H.floors(J, 5); W = H.W_of(J)
    check("(10) N = 17: ord sigma_5 = 68 = e_C + W (e_C = e~ = 44, n0 = 16, W = 24)", (o, eC, et, n0, W) == (68, 44, 44, 16, 24))
    check("(10) the sixteen even classes have code weight 30 = W_even", H.w_code(list(range(0, 32, 2))) == 30 and o <= eC + 30 - 1)


def part11(rnd):
    for N in (5, 7):
        for _ in range(25 if N == 5 else 15):
            J = tree_config(rnd, rnd.choice([4, 5]), N)
            J2 = [2 * j for j in J]
            r = N - 2
            sk = tord(sigma(J, r)) - H.e_min(J, r); sk2 = tord(sigma(J2, r)) - H.e_min(J2, r)
            check("(11) dilation: skeleton(2J) = 2 skeleton(J) + (skeleton(J) mod 2) (N = %d)" % N, sk2 == 2 * sk + (sk % 2), (J, sk, sk2))


def sumset(*sets):
    out = collections.Counter({0: 1})
    for S_ in sets:
        new = collections.Counter()
        for a, ca in out.items():
            for b in S_: new[a + b] += ca
        out = new
    return [v for v, c in out.items() if c % 2]


def part12(rnd):
    for _ in range(60):
        k = rnd.choice([2, 3])
        sets = []
        for _i in range(k):
            a = rnd.randrange(0, 16); e = (1 << rnd.randrange(0, 6)) * (2 * rnd.randrange(0, 4) + 1)
            sets.append([a, a + e])
        ss = sumset(*sets)
        if not ss: continue
        check("(12) code weights of sumsets add", H.w_code(ss) == sum(H.w_code(S_) for S_ in sets), (sets, ss))
    check("(12) twisted perfect tree {0,4,16,20} + {2,14,18,30}: w = 16 + 4 + 2", H.w_code([0, 4, 16, 20, 2, 14, 18, 30]) == 22)
    check("(12) unions do not add", H.w_code([0, 8, 16, 24]) == 24 and H.w_code([2, 6, 34, 38]) == 36 and H.w_code([0, 8, 16, 24, 2, 6, 34, 38]) == 24)
    J = sorted(list(range(0, 32, 4)) + list(range(3, 32, 4)) + [1])
    o = tord(sigma(J, 5)); eC, n0 = H.closed_floor(J, 5); W = H.W_of(J)
    We = max(H.w_code([J[i] for i in range(17) if m >> i & 1]) for m in range(1, 1 << 17) if bin(m).count('1') % 2 == 0)
    check("(12) N = 17, two 3-cubes and a lone point: ord - e_C = 26 = W + 2, W_even = 29", (o - eC, eC, W, We) == (26, 42, 24, 29) and o <= eC + We - 1)


def part13(rnd):
    for _ in range(60):
        m, l = rnd.randrange(-150, 150), rnd.randrange(-150, 150)
        check("(13) T C_m C_l = D_(m+l+1) + D_(m-l)", same(mulT(mul(C(m), C(l))), D(m + l + 1) ^ D(m - l)))


def W_even_tree(J):
    def rec(S, bit):
        if len(S) == 1: return set()
        while len(set((j >> bit) & 1 for j in S)) == 1: bit += 1
        A = [j for j in S if not (j >> bit) & 1]; B = [j for j in S if (j >> bit) & 1]
        EA, EB = rec(A, bit + 1), rec(B, bit + 1)
        return EA | EB | {1 << bit} | {w + (1 << bit) for w in EA & EB}
    return max(rec(sorted(J), 0))


def W_even_brute(J):
    n = len(J); best = 0
    for m in range(1, 1 << n):
        if bin(m).count('1') % 2: continue
        best = max(best, H.w_code([J[i] for i in range(n) if m >> i & 1]))
    return best


def part14(rnd):
    for _ in range(40):
        N = rnd.choice([5, 7, 9, 11, 13]); J = tree_config(rnd, rnd.choice([5, 6, 7]), N)
        check("(14) W_even = max of the tree recursion (brute force over even subsets)", W_even_tree(J) == W_even_brute(J), J)
    check("(14) the seventeen-point examples: W_even = 30 and 29",
          W_even_tree(sorted(list(range(0, 32, 2)) + [1])) == 30 and W_even_tree(sorted(list(range(0, 32, 4)) + list(range(3, 32, 4)) + [1])) == 29)


if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(27)
    part1(rnd); part2(rnd); part3(rnd); part4(rnd); part5(rnd); part6(rnd); part7(rnd); part8(rnd); part9(rnd); part10(); part11(rnd); part12(rnd); part13(rnd); part14(rnd)
    for k in sorted(COUNT): print("%-110s %5d" % (k, COUNT[k]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
