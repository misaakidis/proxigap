"""o026qj -- the cap lemma in the basic two-tree model M: committees that split a cherry sit strictly above the closed minimum (G2),
and Theorem 27.12's direction orders and cross terms hold for committee ratios (G3) (note KUMMER_TRACE_POINT_FORM_20261011.md, 27.5f).

Model as in o026qe (imported): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_n = x^n + x^-n; all orders are T-orders.
Every chord, C_m, D_n and y(j) lies in F_2[[T]], so a nonzero leading coefficient is 1 and two terms of equal order cancel.
Model M: K = C_1 + C_2 + {x}.  C_v = base_v + {e 2^beta_v + sum_(l in D_v) e_l 2^l} is a perfect tree (top level t_v = min D_v, cherry level
beta_v > max D_v); base_1 = 0, base_2 = 2^kappa; t_v >= kappa + 1, beta_v >= t_v + 2; the lone point x meets C_v at depth m_v < t_v.
b_v = 2^beta_v, mu_v = 2^m_v, k = 2^kappa.  Closed families: x plus two cherries -- the face (one cherry per tree) and the diagonal of
slot v at level d (two cherries of C_v crossing at d).  e_face = b_1 + b_2 + 4k + 2mu_1 + 2mu_2; g_l = 2^l, except g_t = 2^(t+1) - 1 at an
odd-led top (m_v = t_v - 1); f = sum_v sum_(l in D_v) g_l; Delta_v = b_v - b_w + 4(2^t_v - k) + 2(mu_v - mu_w);
delta_v = Delta_v + 2 sum_(l in D_v, l > t_v) 2^l.  A committee type fixes the points outside its half-open cherries H and sums over the
choices inside them.

Claims (each asserted below with counts).
  (1) [P] Product law y_a y_b = C_(a+b)^2 + D_(a-b)^2 / T; chord law y_a + y_b = D_(a-b) C_(a+b); D_(2^l) = T^(2^l);
      theta D_n = n D_n (the angle factor is flat under theta).
  (2) [P] Half-open row identity.  For rows [1, Y, Y^2, Y^3, Y^4] in any centre, row(p) + row(p') = eps [0, 1, eps, eps^2 + p p', eps^3],
      eps = y_p + y_p'; hence a type sum is prod_h eps_h * det(cherry rows, full-point rows).  [T] The naive leading term
      eps eta (p+q)^2 V(R)^2 gives the order of an H = 2 type only in a minority of types (counted), so the proof bounds all six terms.
  (3) [P] G2.  Odd |H| cancels (Theorem 24.3, re-checked here); even |H| forces x in B, H = 2 (x + full cherry + two halves) or H = 4.
      Every even-H type sum has order > e_face + min(f, delta_1, delta_2).  Proof data asserted: (a) centre x, Laplace along the cherry
      rows: the six digit bounds lb(i,j) are <= the exact term orders, and their minimum exceeds the ceiling
      min(e_face + b_1 + b_2 - 2, 4b_1 + 4mu_1, 4b_2 + 4mu_2) >= e_face + min(f, delta_1, delta_2); (b) H = 4: Leibniz on the cofactor of
      x's row gives ord >= sum E_i + min(E_i + 2mu_j + 3E_l) >= 8 b_min > ceiling; (c) the ceilings f <= b_1 + b_2 - 2 and
      e_face + delta_v <= 4b_v + 4mu_v; (d) the same digit inequalities on a parameter sweep (no series).
  (4) [P] G3.  (DO) For every face and top-diagonal direction at level l and every base committee: rho - 1 = T^(2^l) mod T^(2^l + 1),
      except at an odd-led top, where rho - 1 = T^(2^(l+1) - 1) mod T^(2^(l+1)); ord theta(rho - 1) = 2^(l+1) - 1 always.
      (CT) ord(M_T - 1) > sum_(i in T) g_i for |T| = 2, 3.  Linear-loss lemma: phi(S) = 1 + x^(e + sum_S s_i) has
      ord_pi(M_T(phi) - 1) >= sum_T (ord_pi(1 + x^(s_i)) - ord_pi(1 + x^e)), tight at |T| = 2.  Consequences: the face sum has order
      e_face + f, the top diagonal e_face + delta_v; a deeper diagonal splits into an even number of top diagonals of order E_d exactly,
      so it sits above E_d >= e_face + delta_v.
  (5) [P] In model M, ord sigma_5 = e_face + min(f, delta_1, delta_2) exactly; the families at the minimum are 1 or 3 (odd);
      valuation identity delta_1 + delta_2 - 2f = 2(2^t_1 + 2^t_2 - 4k - E), E the odd-led extras; e_C = e_face + min(0, Delta_1, Delta_2).
  (6) [T] Uniform law ord sigma_5 <= e~ + W_even - 1 on every configuration, with e~ = e_C; configurations with e_C < e_face included.
      [D] Patch for Delta_v < 0: min - Delta_v <= 2 sum_(l > t_v) 2^l < b_v + sum_(D_v) 2^l - 1 <= W_even - 1.
  (7) [P] Pair near-square: for cherries a = {p_a, z_a}, b = {p_b, z_b} with openings d_a = y_pa + y_za, d_b = y_pb + y_zb and D = y_pa + y_pb,
      prod_(p in a, q in b) (y_p + y_q) = Q (Q + d_a d_b), Q = D (D + d_a + d_b); and (y_pa + y_x)(y_za + y_x) = R_a (R_a + d_a), R_a = y_pa + y_x.
Named sets (asserted; given as kappa, beta, (D_1, D_2), x):
  A  1, (4,4), ([2,3],[2,3]), 1 = the W_even set {0,2,...,30} + {1}:  N = 17, e_face = e_C = 44, f = delta_1 = delta_2 = 24 (a three-way tie),
     ord sigma_5 = 68, W_even = 30.
  B  0, (3,4), ([1],[2,3]), 3 (both slots odd-led, Delta_1 = -6):  N = 13, e_face = 34, (f, delta_1, delta_2) = (18, -6, 38),
     e_C = e~ = 28 < e_face, ord sigma_5 = 28, W_even = 28.
  C  1, (4,4), ([2],[2]), 1:  N = 9, J = {0,1,2,4,6,16,18,20,22}, e_face = 44, f = delta_1 = delta_2 = 8, ord sigma_5 = 52, W_even = 22.
  BIG  0, (6,3), ([2,3,4],[1]), 2:  N = 21 (for the three-direction cross terms of a top diagonal).
Counts (seed 20261012, 26 random model-M configurations with N = 9..17, plus A, B, C and BIG): exact type sums 384 (H = 2) + 92 (H = 4)
with the full proof data and 714 more by order; 1872 Laplace terms; digit sweep 227904 + 74160 placements; 182 face and 62 diagonal
directions (24 odd-led); 288 face and 39 diagonal cross terms; 100 linear-loss cases; 30 configurations for (5)-(6), 5 with e_C < e_face.
Runtime: about 90 seconds.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qe_fold_halves as H
from o026qe_fold_halves import mul, inv, y, C, D, v2, P, MASK, same, theta, divT, xpow

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

GUARD = (1 << (P - 400)) - 1
def ordp(a):
    a &= GUARD
    return (a & -a).bit_length() - 1 if a else None
def tor(a):                       # T-order (pi-order / 2); None = beyond the guard
    o = ordp(a); return None if o is None else o / 2
def ratio(n, d):
    k = ordp(d); assert ordp(n) is None or ordp(n) >= k
    return mul(n >> k, inv(d >> k))
def ge(a, n):                     # ord_pi(a) >= n (a = 0 counts)
    o = ordp(a); return o is None or o >= n
def V(pts): return H.V([y(z) for z in pts])
def chord(a, b): return 1 << v2(a - b)
def energy(B): return sum(chord(a, b) for a, b in itertools.combinations(B, 2))
def Tpow(n): return D(n) if n & (n - 1) == 0 else None   # T^(2^l) = D_(2^l)

def perm(M):
    """determinant = permanent in characteristic 2 (column-mask recursion)"""
    nc = len(M[0]); F = [0] * (1 << nc); F[0] = 1
    for row in M:
        G = [0] * (1 << nc)
        for S in range(1 << nc):
            if not F[S]: continue
            for c_ in range(nc):
                if not S >> c_ & 1 and row[c_]: G[S | 1 << c_] ^= mul(F[S], row[c_])
        F = G
    full = sum(1 << c_ for c_ in range(nc)) if len(M) == nc else None
    return F[full]

def sigma5(J):
    """committee recursion: F_S <- F_S + sum_(c in S) F_(S-c) y^c over the points (N*80 products)"""
    F = [0] * 32; F[0] = 1
    for j in J:
        yy = y(j); row = [1, yy]
        for _ in range(3): row.append(mul(row[-1], yy))
        G = F[:]
        for S in range(1, 32):
            acc = 0; Tm = S
            while Tm:
                c_ = (Tm & -Tm).bit_length() - 1; Tm &= Tm - 1
                if F[S & ~(1 << c_)]: acc ^= mul(F[S & ~(1 << c_)], row[c_])
            G[S] ^= acc
        F = G
    return F[31]

# ---------------- model M ----------------
def tree(base, beta, Dl):
    pts = []
    for e in (0, 1):
        for bits in itertools.product((0, 1), repeat=len(Dl)):
            pts.append(base + e * (1 << beta) + sum(b << l for b, l in zip(bits, Dl)))
    return sorted(pts)

def build(kappa, betas, Ds, x):
    base = (0, 1 << kappa)
    Cs = [tree(base[v], betas[v], Ds[v]) for v in (0, 1)]
    t = [min(Ds[v]) for v in (0, 1)]
    for v in (0, 1):
        assert t[v] >= kappa + 1 and betas[v] >= t[v] + 2 and max(Ds[v]) < betas[v]
    m = [max(v2(x - p) for p in Cs[v]) for v in (0, 1)]
    assert x not in Cs[0] + Cs[1] and m[0] < t[0] and m[1] < t[1]
    ch = [[(a, a + (1 << betas[v])) for a in Cs[v] if a + (1 << betas[v]) in Cs[v]] for v in (0, 1)]
    k = 1 << kappa; b = [1 << betas[v] for v in (0, 1)]; mu = [1 << m[v] for v in (0, 1)]
    oddled = [m[v] == t[v] - 1 for v in (0, 1)]
    g = lambda v, l: ((1 << (l + 1)) - 1) if (l == t[v] and oddled[v]) else (1 << l)
    f = sum(g(v, l) for v in (0, 1) for l in Ds[v])
    Dl = [b[v] - b[1 - v] + 4 * ((1 << t[v]) - k) + 2 * (mu[v] - mu[1 - v]) for v in (0, 1)]
    dl = [Dl[v] + 2 * sum(1 << l for l in Ds[v] if l > t[v]) for v in (0, 1)]
    eface = b[0] + b[1] + 4 * k + 2 * mu[0] + 2 * mu[1]
    return dict(J=sorted(Cs[0] + Cs[1] + [x]), C=Cs, ch=ch, x=x, kappa=kappa, k=k, beta=list(betas), b=b, D=[list(d) for d in Ds],
                t=t, m=m, mu=mu, oddled=oddled, g=g, f=f, Delta=Dl, delta=dl, eface=eface, mn=min(f, dl[0], dl[1]))

def random_model(rnd, maxpts=17):
    while True:
        kappa = rnd.randrange(0, 3); be = rnd.randrange(kappa + 3, kappa + 5)
        be2 = be if rnd.random() < 0.6 else rnd.randrange(kappa + 3, kappa + 5)
        t1 = rnd.randrange(kappa + 1, be - 1); t2 = rnd.randrange(kappa + 1, be2 - 1)
        D1 = sorted(set([t1] + [d for d in range(t1 + 1, be) if rnd.random() < 0.5]))
        D2 = sorted(set([t2] + [d for d in range(t2 + 1, be2) if rnd.random() < 0.5]))
        if 2 ** (len(D1) + 1) + 2 ** (len(D2) + 1) + 1 > maxpts: continue
        C1 = tree(0, be, D1); C2 = tree(1 << kappa, be2, D2)
        cand = [z for z in range(0, 1 << (be + 2)) if z not in C1 + C2
                and max(v2(z - p) for p in C1) < t1 and max(v2(z - p) for p in C2) < t2]
        if cand: return build(kappa, (be, be2), (D1, D2), rnd.choice(cand))

def floors(M):
    """e_C (closed floor) and e~ (Theorem 24.2 floor: e(B) + sum over half-open cherries of bo(u) - max chord from the open point)"""
    J = M['J']; own = {}
    for v in (0, 1):
        for (a, a2) in M['ch'][v]:
            own[a] = (a, a2); own[a2] = (a, a2)
    eC = et = None
    for B in itertools.combinations(J, 5):
        Bs = set(B); e = energy(B); gain = 0; split = False
        for z in B:
            if z in own:
                u = own[z]
                if (u[0] in Bs) != (u[1] in Bs):
                    split = True
                    gain += chord(*u) - max(chord(z, w) for w in B if w != z)
        if not split: eC = e if eC is None else min(eC, e)
        et = e + gain if et is None else min(et, e + gain)
    return eC, et

def W_even(J):
    """max over nonempty even subsets A of the code weight w(A) (Gray code over subsets)"""
    L = max(J).bit_length() + 1
    def sm(j):
        r = 0
        for i in range(1 << L):
            if i & j == i: r |= 1 << i
        return r
    Ms = [sm(j) for j in J]; n = len(J); best = 0; cur = 0; size = 0; inc = [False] * n
    for kk in range(1, 1 << (n - 1)):
        bb = (kk & -kk).bit_length(); inc[bb] = not inc[bb]; cur ^= Ms[bb]; size += 1 if inc[bb] else -1
        vv = cur ^ Ms[0] if size % 2 else cur
        if vv: best = max(best, (vv & -vv).bit_length() - 1)
    return best

# ---------------- digit bounds (G2) ----------------
def lb2(b, mu, a, bb, cc, cpq):
    Eu, Ev = b[bb], b[cc]; Em = min(Eu, Ev); muK = mu[a]; eR = b[a] + 2 * muK; mub, muc = mu[bb], mu[cc]
    t = {(1, 2): Em + eR + 4 * muK, (1, 3): min(2 * cpq, mub + Eu, muc + Ev) + 2 * eR, (1, 4): 3 * Em + eR + 2 * muK,
         (2, 3): min(Eu + 2 * muc, Ev + 2 * mub) + eR + 2 * muK, (2, 4): Eu + Ev + 2 * Em + eR + b[a],
         (3, 4): min(2 * mub + 3 * Ev, 2 * muc + 3 * Eu) + eR}
    return {key: Eu + Ev + val for key, val in t.items()}
def lb4(b, mu, trees):
    E = [b[v] for v in trees]; Mm = [mu[v] for v in trees]
    return sum(E) + min(E[i] + 2 * Mm[j] + 3 * E[l] for i, j, l in itertools.permutations(range(4), 3))
def ceiling(M):
    b, mu = M['b'], M['mu']
    return min(M['eface'] + b[0] + b[1] - 2, 4 * b[0] + 4 * mu[0], 4 * b[1] + 4 * mu[1])

# ---------------- parts ----------------
def part1(rnd):
    TT = D(1)
    for _ in range(60):
        a, b = rnd.sample(range(0, 200), 2)
        check("(1) product law y_a y_b = C_(a+b)^2 + D_(a-b)^2 / T", same(mul(y(a), y(b)), mul(C(a + b), C(a + b)) ^ divT(mul(D(a - b), D(a - b)))))
        check("(1) chord law y_a + y_b = D_(a-b) C_(a+b)", same(y(a) ^ y(b), mul(D(a - b), C(a + b))))
        n = rnd.randrange(1, 300)
        check("(1) theta D_n = n D_n", same(theta(D(n)), D(n) if n % 2 else 0))
    for l in range(0, 7):
        Tp = 1
        for _ in range(1 << l): Tp = mul(Tp, TT)
        check("(1) D_(2^l) = T^(2^l)", same(D(1 << l), Tp))

def type_sums(M, H_size):
    """exact type sums for even H containing x: H=2 (x + full cherry + two halves), H=4 (x + four halves)"""
    chs = [(v, u) for v in (0, 1) for u in M['ch'][v]]; x = M['x']; out = []
    if H_size == 2:
        for iK, (vK, K) in enumerate(chs):
            rest = [cu for i, cu in enumerate(chs) if i != iK]
            for (vu, u), (vv, w) in itertools.combinations(rest, 2):
                T = 0
                for p in u:
                    for q in w: T ^= V([x, K[0], K[1], p, q])
                out.append(((vK, K), [(vu, u), (vv, w)], T))
    else:
        for four in itertools.combinations(chs, 4):
            T = 0
            for pick in itertools.product(*[cu[1] for cu in four]): T ^= V([x] + list(pick))
            out.append((None, list(four), T))
    return out

def rows_at(centre, pts_full, halves):
    zz = y(centre); rows = []
    for (a, a2) in halves:
        p, pp = y(a) ^ zz, y(a2) ^ zz; e = p ^ pp
        rows.append([0, 1, e, mul(e, e) ^ mul(p, pp), mul(mul(e, e), e)])
    for z in pts_full:
        r_ = y(z) ^ zz; r2 = mul(r_, r_); rows.append([1, r_, r2, mul(r2, r_), mul(r2, r2)])
    return rows

def part2_3(models, full):
    lead_ok = lead_n = 0
    for M in models:
        if M not in full:
            tgt = M['eface'] + M['mn']
            for (_, _, T) in type_sums(M, 2) + type_sums(M, 4):
                o = tor(T)
                check("(3) G2: ord type sum > e_face + min(f, delta_1, delta_2) (exact type sums, order only)", o is None or o > tgt)
            continue
        x = M['x']; b, mu = M['b'], M['mu']; tgt = M['eface'] + M['mn']; ceil_ = ceiling(M)
        check("(3c) ceiling f <= b_1 + b_2 - 2", M['f'] <= M['b'][0] + M['b'][1] - 2)
        for v in (0, 1): check("(3c) ceiling e_face + delta_v <= 4 b_v + 4 mu_v", M['eface'] + M['delta'][v] <= 4 * b[v] + 4 * mu[v])
        check("(3a) ceiling >= e_face + min(f, delta_1, delta_2)", ceil_ >= tgt)
        # row identity on single cherries, random centres
        for v in (0, 1):
            for (a, a2) in M['ch'][v][:2]:
                for centre in (x, a, M['ch'][1 - v][0][0]):
                    zz = y(centre); p, pp = y(a) ^ zz, y(a2) ^ zz; e = p ^ pp
                    rp = [1, p, mul(p, p), mul(mul(p, p), p), mul(mul(p, p), mul(p, p))]
                    rq = [1, pp, mul(pp, pp), mul(mul(pp, pp), pp), mul(mul(pp, pp), mul(pp, pp))]
                    want = [0, e, mul(e, e), mul(e, mul(e, e) ^ mul(p, pp)), mul(mul(e, e), mul(e, e))]
                    check("(2) row(p) + row(p') = eps [0, 1, eps, eps^2 + pp', eps^3]", all(same(s ^ t2, w) for s, t2, w in zip(rp, rq, want)))
        for (K, halves, T) in type_sums(M, 2):
            vK, Kp = K; hs = [h for _, h in halves]
            rows = rows_at(x, [x, Kp[0], Kp[1]], hs)
            eps = [y(h[0]) ^ y(h[1]) for h in hs]; pe = mul(eps[0], eps[1])
            check("(2) H=2 type sum = eps eta det(rows)", same(T, mul(pe, perm(rows))))
            oT = tor(T)
            check("(3) G2, H=2: ord type sum > e_face + min(f, delta_1, delta_2)", oT is None or oT > tgt, (M['J'], K, halves))
            p, q = y(hs[0][0]), y(hs[1][0]); VR = H.V([y(x), y(Kp[0]), y(Kp[1])])
            T0 = mul(pe, mul(mul(p ^ q, p ^ q), mul(VR, VR))); lead_n += 1; lead_ok += (tor(T0) == oT)
            cpq = chord(hs[0][0], hs[1][0])
            dig = lb2(b, mu, vK, halves[0][0], halves[1][0], cpq)
            R = rows[2:]
            for (i, j), dv in dig.items():
                m2 = mul(rows[0][i], rows[1][j]) ^ mul(rows[0][j], rows[1][i])
                comp = [c_ for c_ in range(5) if c_ not in (i, j)]
                term = mul(pe, mul(m2, perm([[r[c_] for c_ in comp] for r in R])))
                ot = tor(term)
                check("(3a) Laplace term (i,j): digit bound <= exact order", ot is None or ot >= dv, (M['J'], (i, j), dv, ot))
            check("(3a) min of the six digit bounds > ceiling", min(dig.values()) > ceil_, (M['J'], dig, ceil_))
        for (_, four, T) in type_sums(M, 4):
            hs = [h for _, h in four]
            rows = rows_at(x, [x], hs)
            pe = 1
            for h in hs: pe = mul(pe, y(h[0]) ^ y(h[1]))
            cof = perm([r[1:] for r in rows[:4]])
            check("(2) H=4 type sum = prod eps * det = prod eps * cofactor of x's row", same(T, mul(pe, perm(rows))) and same(T, mul(pe, cof)))
            L = lb4(b, mu, [v for v, _ in four]); oT = tor(T)
            check("(3b) H=4: ord type sum >= Leibniz digit bound", oT is None or oT >= L)
            check("(3b) H=4: Leibniz bound >= 8 b_min > ceiling", L >= 8 * min(b[v] for v, _ in four) and L > ceil_)
            check("(3) G2, H=4: ord type sum > e_face + min(f, delta_1, delta_2)", oT is None or oT > tgt)
    COUNT["(2) [T] H=2 types where eps eta (p+q)^2 V(R)^2 gives the order"] += lead_ok
    COUNT["(2) [T] H=2 types examined for the naive leading term"] += lead_n
    check("(2) the naive leading term fails in most H=2 types", 2 * lead_ok < lead_n)

def part3_odd(models):
    for M in models:
        own = {}
        for v in (0, 1):
            for u in M['ch'][v]: own[u[0]] = u; own[u[1]] = u
        odd = 0
        for B in itertools.combinations(M['J'], 5):
            Bs = set(B); h = len({own[z] for z in B if z in own and ((own[z][0] in Bs) != (own[z][1] in Bs))})
            if h % 2: odd ^= V(B)
        check("(3) odd-H committees sum to 0 (Theorem 24.3)", same(odd, 0))

def part3_sweep():
    n2 = n4 = 0
    for kappa in range(0, 3):
        for b0e in range(kappa + 3, kappa + 7):
            for b1e in range(kappa + 3, kappa + 7):
                for t0 in range(kappa + 1, b0e - 1):
                    for t1 in range(kappa + 1, b1e - 1):
                        t = (t0, t1); bexp = (b0e, b1e)
                        Ds = []
                        for v in (0, 1):
                            rest = list(range(t[v] + 1, bexp[v]))
                            Ds.append([sorted([t[v]] + list(S)) for r in range(len(rest) + 1) for S in itertools.combinations(rest, r)])
                        ms = [(mm, mm) for mm in range(kappa)] + [(kappa, mm) for mm in range(kappa + 1, t1)] + [(mm, kappa) for mm in range(kappa + 1, t0)]
                        for D0 in Ds[0]:
                            for D1 in Ds[1]:
                                b = (1 << b0e, 1 << b1e); k = 1 << kappa
                                for m in ms:
                                    mu = (1 << m[0], 1 << m[1]); Dd = (D0, D1)
                                    g = lambda v, l: ((1 << (l + 1)) - 1) if (l == t[v] and m[v] == t[v] - 1) else (1 << l)
                                    f = sum(g(v, l) for v in (0, 1) for l in Dd[v])
                                    dl = [b[v] - b[1 - v] + 4 * ((1 << t[v]) - k) + 2 * (mu[v] - mu[1 - v]) + 2 * sum(1 << l for l in Dd[v] if l > t[v]) for v in (0, 1)]
                                    ef = b[0] + b[1] + 4 * k + 2 * mu[0] + 2 * mu[1]
                                    ceil_ = min(ef + b[0] + b[1] - 2, 4 * b[0] + 4 * mu[0], 4 * b[1] + 4 * mu[1])
                                    assert ceil_ >= ef + min(f, dl[0], dl[1])
                                    nch = [1 << len(D0), 1 << len(D1)]
                                    for a, bb, cc in itertools.product((0, 1), repeat=3):
                                        need = collections.Counter([a, bb, cc])
                                        if any(need[v] > nch[v] for v in (0, 1)): continue
                                        for cpq in ([1 << l for l in Dd[bb]] if bb == cc else [k]):
                                            assert min(lb2(b, mu, a, bb, cc, cpq).values()) > ceil_; n2 += 1
                                    for trees in itertools.combinations_with_replacement((0, 1), 4):
                                        cnt = collections.Counter(trees)
                                        if any(cnt[v] > nch[v] for v in (0, 1)): continue
                                        assert lb4(b, mu, trees) > ceil_; n4 += 1
    COUNT["(3d) digit sweep, H=2 placements: min digit bound > ceiling >= e_face + min"] += n2
    COUNT["(3d) digit sweep, H=4 placements: Leibniz bound > ceiling"] += n4

def face_comm(M, sel):            # sel = (index of cherry in C_1, index in C_2)
    return [M['x']] + list(M['ch'][0][sel[0]]) + list(M['ch'][1][sel[1]])

def cherry_index(M, v, bits):     # bits: dict level -> 0/1  ->  index into ch[v]
    base = (0, M['k'])[v]; a = base + sum(bits[l] << l for l in M['D'][v])
    return [u[0] for u in M['ch'][v]].index(a)

def part4(rnd, models):
    for M in models:
        g = M['g']
        dirs = [(v, l) for v in (0, 1) for l in M['D'][v]]
        for trial in range(2):
            bits = [{l: rnd.randrange(2) for l in M['D'][v]} for v in (0, 1)]
            def face(flip):
                bb = [dict(bits[0]), dict(bits[1])]
                for (v, l) in flip: bb[v][l] ^= 1
                return face_comm(M, (cherry_index(M, 0, bb[0]), cherry_index(M, 1, bb[1])))
            V0 = V(face(())); r = {}
            for S in itertools.chain.from_iterable(itertools.combinations(dirs, kk) for kk in range(0, 4)):
                if len(S) <= 3: r[S] = ratio(V(face(S)), V0)
            for dd in dirs:
                v, l = dd; e1 = r[(dd,)] ^ 1
                check("(4) DO: ord theta(rho - 1) = 2^(l+1) - 1", tor(theta(e1)) == (1 << (l + 1)) - 1)
                if l == M['t'][v] and M['oddled'][v]:
                    check("(4) DO odd-led: rho - 1 = T^(2^(l+1)-1) mod T^(2^(l+1))", ge(e1 ^ divT(D(1 << (l + 1))), 1 << (l + 2)))
                else:
                    check("(4) DO: rho - 1 = T^(2^l) mod T^(2^l + 1)", ge(e1 ^ D(1 << l), (1 << (l + 1)) + 1))
                check("(4) DO: ord(rho - 1) = g_l", tor(e1) == g(v, l))
            for kk in (2, 3):
                for Tset in itertools.combinations(dirs, kk):
                    num = den = 1
                    for s in range(kk + 1):
                        for S in itertools.combinations(Tset, s):
                            if (kk - s) % 2 == 0: num = mul(num, r[S])
                            else: den = mul(den, r[S])
                    mt = mul(num, inv(den)) ^ 1; o = tor(mt)
                    check("(4) CT face: ord(M_T - 1) > sum g, |T| = %d" % kk, o is None or o > sum(g(v, l) for v, l in Tset))
        # top diagonals: K (t-bit 0) and K' (t-bit 1), directions (which, l), l > t
        for v in (0, 1):
            deep = [l for l in M['D'][v] if l > M['t'][v]]
            if not deep: continue
            dirs2 = [(cK, l) for cK in (0, 1) for l in deep]
            bitsK = [{l: rnd.randrange(2) for l in M['D'][v]} for _ in (0, 1)]
            bitsK[0][M['t'][v]] = 0; bitsK[1][M['t'][v]] = 1
            def diag(flip):
                bb = [dict(bitsK[0]), dict(bitsK[1])]
                for (cK, l) in flip: bb[cK][l] ^= 1
                return [M['x']] + list(M['ch'][v][cherry_index(M, v, bb[0])]) + list(M['ch'][v][cherry_index(M, v, bb[1])])
            V0 = V(diag(())); r = {}
            for kk in range(0, 4):
                for S in itertools.combinations(dirs2, kk): r[S] = ratio(V(diag(S)), V0)
            for dd in dirs2:
                l = dd[1]; e1 = r[(dd,)] ^ 1
                check("(4) DO diagonal: rho - 1 = T^(2^l) mod T^(2^l + 1)", ge(e1 ^ D(1 << l), (1 << (l + 1)) + 1))
                check("(4) DO diagonal: ord theta(rho - 1) = 2^(l+1) - 1", tor(theta(e1)) == (1 << (l + 1)) - 1)
            for kk in (2, 3):
                for Tset in itertools.combinations(dirs2, kk):
                    num = den = 1
                    for s in range(kk + 1):
                        for S in itertools.combinations(Tset, s):
                            if (kk - s) % 2 == 0: num = mul(num, r[S])
                            else: den = mul(den, r[S])
                    mt = mul(num, inv(den)) ^ 1; o = tor(mt)
                    check("(4) CT top diagonal: ord(M_T - 1) > sum 2^l, |T| = %d" % kk, o is None or o > sum(1 << l for _, l in Tset))

def families(M):
    """face, top diagonals and deeper diagonals as exact sums"""
    x = M['x']; ch = M['ch']
    face = 0
    for K1 in ch[0]:
        for K2 in ch[1]: face ^= V([x] + list(K1) + list(K2))
    diag = {}
    for v in (0, 1):
        for K, K2 in itertools.combinations(ch[v], 2):
            d = v2(K[0] - K2[0]); low = K[0] & ((1 << d) - 1)
            key = (v, d)
            diag.setdefault(key, {}).setdefault(low, 0)
            diag[key][low] ^= V([x] + list(K) + list(K2))
    return face, diag

def part4_5_6(models):
    nlow = 0
    for M in models:
        J = M['J']; ef = M['eface']; mn = M['mn']; f = M['f']; dl = M['delta']
        face, diag = families(M)
        check("(4) face family: order e_face + f", tor(face) == ef + f)
        closed = face
        for (v, d), subs in diag.items():
            tot = 0
            for s in subs.values(): tot ^= s
            closed ^= tot
            if d == M['t'][v]:
                check("(4) top diagonal: order e_face + delta_v", tor(tot) == ef + dl[v])
            else:
                Ed = 2 * M['b'][v] + 4 * (1 << d) + 4 * M['mu'][v] + 2 * sum(1 << l for l in M['D'][v] if l > d)
                check("(4) deeper diagonal: each part (fixed lower bits) has order E_d exactly", all(tor(s) == Ed for s in subs.values()))
                check("(4) deeper diagonal: the number of parts is even", len(subs) % 2 == 0)
                check("(4) deeper diagonal: order > E_d >= e_face + delta_v", (tor(tot) is None or tor(tot) > Ed) and Ed >= ef + dl[v])
        check("(5) closed part: order e_face + min(f, delta_1, delta_2)", tor(closed) == ef + mn)
        s5 = sigma5(J)
        check("(5) ord sigma_5 = e_face + min(f, delta_1, delta_2)", tor(s5) == ef + mn, (J, tor(s5), ef, mn))
        vals = [f, dl[0], dl[1]]
        check("(5) the families at the minimum are 1 or 3", vals.count(mn) in (1, 3))
        E = sum(((1 << M['t'][v]) - 1) for v in (0, 1) if M['oddled'][v])
        check("(5) valuation identity delta_1 + delta_2 - 2f = 2(2^t1 + 2^t2 - 4k - E)",
              dl[0] + dl[1] - 2 * f == 2 * ((1 << M['t'][0]) + (1 << M['t'][1]) - 4 * M['k'] - E))
        eC, et = floors(M); we = W_even(J)
        check("(5) e_C = e_face + min(0, Delta_1, Delta_2)", eC == ef + min(0, M['Delta'][0], M['Delta'][1]))
        check("(6) [T] e~ = e_C in model M", et == eC)
        check("(6) [T] uniform law ord sigma_5 <= e~ + W_even - 1", ef + mn <= et + we - 1, (J, ef, mn, et, we))
        if eC < ef:
            nlow += 1
            for v in (0, 1):
                if M['Delta'][v] < 0:
                    s_ = sum(1 << l for l in M['D'][v] if l > M['t'][v])
                    check("(6) [D] patch: min - Delta_v <= 2 sum_(l > t_v) 2^l", mn - M['Delta'][v] <= 2 * s_)
                    check("(6) [D] patch: 2 sum_(l > t_v) 2^l < b_v + sum_(D_v) 2^l - 1", 2 * s_ < M['b'][v] + sum(1 << l for l in M['D'][v]) - 1)
                    check("(6) [D] patch: b_v + sum_(D_v) 2^l <= W_even", M['b'][v] + sum(1 << l for l in M['D'][v]) <= we)
        else:
            check("(6) case e_C = e_face: min(f, delta_1, delta_2) <= W_even - 1", mn <= we - 1)
    COUNT["(6) [T] configurations with e_C < e_face"] += nlow
    check("(6) some configurations have e_C < e_face", nlow >= 3)

def part4_linloss(rnd):
    n = 0
    while n < 100:
        e = rnd.randrange(1, 200)
        if rnd.random() < 0.5: e |= 1
        if v2(e) > 3: continue
        p = 1 << v2(e); kk = rnd.randrange(2, 4)
        ds = sorted(rnd.sample(range(v2(e) + 1, v2(e) + 5), kk))
        s = [rnd.choice((1, -1)) * (1 << d) * (2 * rnd.randrange(0, 3) + 1) for d in ds]
        num = den = 1
        for rr in range(kk + 1):
            for S in itertools.combinations(range(kk), rr):
                val = 1 ^ xpow(e + sum(s[i] for i in S))
                if (kk - rr) % 2 == 0: num = mul(num, val)
                else: den = mul(den, val)
        o = ordp(ratio(num, den) ^ 1); bound = sum((1 << v2(si)) - p for si in s)
        check("(4) linear-loss lemma: ord_pi(M_T(phi) - 1) >= sum (ord_pi(1 + x^s_i) - ord_pi(1 + x^e))", o is None or o >= bound)
        if kk == 2: check("(4) linear-loss lemma is tight at |T| = 2", o == bound)
        n += 1

def part7(rnd, models):
    for M in models:
        x = M['x']; chs = M['ch'][0] + M['ch'][1]
        for _ in range(6):
            (pa, za), (pb, zb) = rnd.sample(chs, 2)
            da, db = y(pa) ^ y(za), y(pb) ^ y(zb); Dd = y(pa) ^ y(pb)
            Q = mul(Dd, Dd ^ da ^ db)
            lhs = mul(mul(y(pa) ^ y(pb), y(pa) ^ y(zb)), mul(y(za) ^ y(pb), y(za) ^ y(zb)))
            check("(7) pair near-square prod (y_p + y_q) = Q (Q + d_a d_b)", same(lhs, mul(Q, Q ^ mul(da, db))))
            Ra = y(pa) ^ y(x)
            check("(7) (y_pa + y_x)(y_za + y_x) = R_a (R_a + d_a)", same(mul(Ra, y(za) ^ y(x)), mul(Ra, Ra ^ da)))

NAMED = {'A': (1, (4, 4), ([2, 3], [2, 3]), 1), 'B': (0, (3, 4), ([1], [2, 3]), 3), 'C': (1, (4, 4), ([2], [2]), 1)}
BIG = (0, (6, 3), ([2, 3, 4], [1]), 2)          # N = 21: two deep levels in slot 1, odd-led top; |T| = 3 on the top diagonal
NAMED_VALUES = {'A': (17, 44, (24, 24, 24), 68, 44, 30), 'B': (13, 34, (18, -6, 38), 28, 28, 28), 'C': (9, 44, (8, 8, 8), 52, 44, 22)}

def part_named():
    for name, args in NAMED.items():
        M = build(*args); s5 = tor(sigma5(M['J'])); eC, et = floors(M)
        got = (len(M['J']), M['eface'], (M['f'], M['delta'][0], M['delta'][1]), s5, eC, W_even(M['J']))
        check("(5) named sets: N, e_face, (f, delta_1, delta_2), ord sigma_5, e_C, W_even", got == NAMED_VALUES[name], (name, got))
        check("(6) named sets: e~ = e_C", et == eC)
    check("(5) named set A is the W_even set {0,2,...,30} + {1}", build(*NAMED['A'])['J'] == sorted(list(range(0, 32, 2)) + [1]))

if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261012)
    part1(rnd)
    models = [random_model(rnd) for _ in range(26)]
    named = [build(*a) for a in NAMED.values()]
    small = [M for M in models if len(M['J']) <= 13]
    full = small[:6] + named[1:]
    part2_3(full + small[6:14] + named[:1], full)
    part3_odd(small[:2] + named[2:])
    part3_sweep()
    big = build(*BIG)
    part4(rnd, models + named + [big])
    part4_linloss(rnd)
    part4_5_6(models + named + [big])
    part7(rnd, models[:10])
    part_named()
    for key in sorted(COUNT): print("%-100s %7d" % (key, COUNT[key]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
