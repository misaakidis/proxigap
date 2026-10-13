"""o026qi -- the dilation theorem at every odd N: the gain is a carry, the tie set is a full binary tree of odd size, and the tangent
certificate (OC*) holds (note KUMMER_TRACE_POINT_FORM_20261011.md, section 27.5e).

Model as in o026qe (imported): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_m = x^m + x^-m.  All orders are T-orders.
For a set R of N (odd) classes: lambda_j = prod_(k != j) (y_j + y_k)^-1; the node form A = sum_v (C_cR + C_cL) Lambda(R_v),
B = sum_v (D_cR + D_cL) Lambda(R_v) over the internal nodes v of the 2-adic tree (the root node, cR - cL odd, is the pure-sine chord);
mn = min(ord A, ord B); the facet root Delta = A + B/t has ord_t Delta = min(2 ord A, 2 ord B - 1).  A cherry u = {p, z} has jet
a_u = (C_z + C_p) lambda_z and energy eps_u = -ord a_u.  Low set L = nodes with jet below mn.  The low trie splits L by the bits of the
half-sums (z+p)/2; a trie node at bit k with child blocks X0, X1 has options 2^k + ord sigma(X_i), sigma = sum of jets; W0 = min option;
Z = nodes with both options = W0; n_u = nodes with exactly one option = W0.  Balls B^(e)(z) = {x : v2(x - z) >= e}; the carry level of a
node or pair at bit k is e0 = max{e <= k-1 : |B^(e)| even}.

Claims (each asserted below).
  (0) [P] The node form telescopes exactly: A = sum_j lambda_j C_j and B = sum_j lambda_j D_j, with the representative of a subtree taken
      to be that of its bit-0 child, recursively (so rep(v) = rep of the bit-0 child at every node).  The first banked version took the
      minimum of each subtree instead.  That is not a consistent telescoping, though every order asserted below was unaffected.
  (1) [P] Rotation law C_(n+g) = C_n C_g + D_n D_g / T, and ord(C_(2^j o) - 1) = 2^(j-1) (j >= 1, o odd).
  (2) [P] Pair units (Lemma 1).  For low cherries u, v with lca bit k >= 1:
      unit(a_v/a_u) = 1 + c P_k + sum_(e <= k-2, n_e odd) l_e  mod T^(2^k),  P_k = D_(2^(k-1)) C_(2^(k-1)),  c = 1 + |B^(k-1)| mod 2,
      l_e = (y_zu + y_zv)/(y_zv + y_x) (x at level e from zv); hence ord(unit - 1) = 2^k - 2^e0 (>= 2^k if no carry level).
  (3) [P] The gain is a carry (C1).  Every balanced low-trie node with child order m < W0 has gain 2^k - 2^e0 (if m + gain < W0),
      and sigma(X1)/sigma(X0) = unit(a_w1/a_w0) mod T^(2^k) for any cherries w_i in X_i.
  (4) [P] Z-tree theorem.  With n_u = 0: every Z node has an even ball; a Z node's tie is carried through odd balls to the first even
      ball, where its Z-parent sits; the Z nodes form one full binary tree, so |Z| is odd.  [T] |Z| = 7 on the named sets below.
  (5) [P] Domination and edges.  Every non-cherry node v is dominated (a_v >= a_u + 2^(d_u - 1) for a cherry u in its ball) or is a triple
      (a_v = a_u + 2^(d_u-1) - 2^(k-1)); a depth-edge pair (u of depth a+1, u' deeper) has a_u - a_u' >= 2^(d'-1) + (|H'| - 3) 2^a;
      b_root >= 2 - N, and a cherry in a parity class of size c >= 3 has a_u + 2^(d_u - 1) <= 4 - N - c.
  (6) [P] (OC*) at every odd N: W0 >= mn; the low nodes are cherries and the root term exceeds W0.
  (7) [P] sigma_(N-2)(J) = V(J) Delta(J)^2 and e(J) - e_min(J) is even, so the skeleton law and the facet-root law are the same statement.
  (8) [P] Dilation theorem, every odd N:  skeleton(2J) = 2 skeleton(J) + (skeleton(J) mod 2), i.e.
      ord_t Delta(2J) = 2 ord_t Delta(J) + (ord_t Delta(J) mod 2).  Asserted for N = 5..21, including the named sets:
        W_even set {0,2,...,30} + {1} (N = 17):          mn = W0 = -49,  |Z| = 7,  ord_t Delta = -99,  ord_t Delta(2J) = -197;
        4-cube {-7,0,2,...,14,32,...,46} (N = 17):         mn = W0 = -57,  |Z| = 7,  ord_t Delta = -115, ord_t Delta(2J) = -229;
        two 3-cubes (N = 19, listed below):                mn = W0 = -100, |Z| = 7,  ord_t Delta = -201, ord_t Delta(2J) = -401;
        mixed merge, children at bits 3 and 4 (N = 13):    mn = W0 = -59,  |Z| = 3,  ord_t Delta = -119, ord_t Delta(2J) = -237;
        mixed merge, children at bits 4 and 5 (N = 13):    mn = -119, W0 = -117, |Z| = 3, ord_t Delta = -238, ord_t Delta(2J) = -476.
  (9) [P] Exact square law of the fold.  With omega = u + sqrt(u) (omega^2 = u^2 + u): sqrt(y_2j) = (C_j + omega D_j)^2 and
      y_2a + y_2b = (D_(a-b) sqrt(y_(a+b)))^2, so G_k(2J) = Phi_k(J)^2, where G_k = sum_(|S|=k) W_S prod_(j in S)(1 + u tau_j) is the Gram minor
      of the square-root measure (G_1 = Delta, G_2 at N = 9 gives sigma_5 = V G_2^2), W_S = V(S)^2 prod_(j in S) lambda_j C_j, and
        Phi_k(J) = sum_(|S|=k) W_S prod_(j in S)(1 + omega tau_j) prod_(j in S, l not in S)(1 + u tau_(j+l))^-1.
      Only the boundary chords of a committee survive.  One fold turns each boundary chord cosine C_(j+l) into its full root
      sqrt(y_(j+l)), shifts the sine parameter u to u + sqrt(u), and squares.  Hence the dilation law for G_k is equivalent to
      ord_t Phi_k(J) = L + (L mod 2)/2, L = ord_t G_k(J).  Asserted on 8 sets with N = 5, 7, 9 and k = 1, 2; on the same sets [T] the
      dilation law itself holds for G_k (for k = 2 it is open, note section 27.6).
  (10) [P] for k = 1 / [T] for k = 2, 3.  Parity rule R(k): ord_t Phi_k(K) = L + [|K| odd] (L mod 2)/2, L = ord_t G_k(K).  So one fold
       doubles the order and keeps the sine bit for odd K, and loses it for even K.  At k = 1: odd K is Theorem 27.11; even K is the flat
       law, from the twist identity and (OC*) at even N (the bit-0 node is the top of the Z-tree, which has odd size).  Asserted at
       k = 1, 2, 3, for both parities of |K| and of L.
  (10a) [P] Twist identity: B + A_1 = N B + sum_(j<l) (lambda_j D_l + lambda_l D_j)/C_(j+l), with A_1 = sum_j lambda_j C_j sum_(l != j) tau_(j+l)
       (from C_j D_(j+l) = D_l + C_(j+l) D_j and sum lambda = 0).  The factor N is what makes odd sets exact and even sets flat.
  (10b) [P] Newton identity: Delta(J - p) + Delta(J - z) = (y_p + y_z) Delta(J), since Delta is the divided difference of sqrt y.
  (10c) [T] On the k = 2 sets below with |K| >= 8, some pair xy has a strictly leading condensation product that carries R (a clean pair).
       This is existence on these sets only; clean pairs in general, (C-a), are conjectural (note section 27.5e).
  (11) The Artin-Schreier coordinate (note section 27.5g).  Put every configuration on one line z_j(v) = C_j + v D_j (z_j(u) = sqrt y_j,
       z_j(omega) = the folded roots) and measure from a root of v^2 + v = 1/T with eps = v + 1/pi.  Let m = |K| - 2k.
  (11a) [P] Coordinates.  C_j + D_j/pi = x^j (the line meets the geometric configuration at v = 1/pi, and its reflection x^-j at
       v = 1 + 1/pi), u + 1/pi = pi^(-1/2) and omega + 1/pi = pi^(-1/4): each fold takes one more square root of eps, i.e. appends one
       binary digit to its exponent (the m-th fold point is 1/pi + pi^(-2^(-m-1))).
  (11b) [P] One series.  G_k(K) = M_K(pi^(-1/2)) and Phi_k(K) = M_K(pi^(-1/4)), with
         M_K(e) = sum_S prod_(j in S) x^j (1 + e E_2j) / prod_(j in S, l not in S) (x^j + x^l)^2 (1 + e E_(j+l))^2,  E_n = 1 + x^-n;
       and the geometric minor Gamma_k(K) := M_K(0) = s_(delta_m)(x^K) / V(x^K) = sigma_m(x^K) / V(x^K) (Laplace expansion along the k
       columns sqrt(Z) Z^b; delta_m the staircase, delta_5 = (4,3,2,1,0)), which folds by pure Frobenius: Gamma_k(2K) = Gamma_k(K)^2.
       Asserted exactly: G and Phi on the two seven-point named sets, Gamma and its fold on all four.
  (11c) [P] Reductions, asserted as implications on samples.  Write (Gamma) for: ord G_k(K) = ord Gamma_k(K), except for |K| odd with
       L = ord G_k(K) odd, where ord Gamma_k(K) >= L + 1.  (i) (Gamma) at K and 2K, K even, gives L(2K) = ord Gamma(2K) = 2 ord Gamma(K)
       = 2L: R(k) for even sets.  (ii) For K odd, (Gamma) at K and 2K with 0 <= theta <= 1/2 gives R(k): a cosine-led K has a cosine-led 2K,
       and a sine-led K has ord Gamma(2K) >= 2L + 2, so 2K is sine-led and L(2K) = 2L + 1.  (iii) If every zero of the staircase
       polynomial S_K(rho) = s_(delta_m)(x^K + rho x^-K) (degree C(m,2)) has ord(1 + rho) >= 1 except e escaped zeros, then
       theta = e/4 and L = ord Gamma - e/2 + (sum of the escaped ord(1 + rho)).  (iv) If L equals the committee floor (no cancellation),
       then L is even and theta = 0.
  (11d) [T] (Gamma), and (Gamma-par): ord Gamma_k(K) is even for |K| odd.  Asserted with R(k), k <= 4, on the named sets of (8), the
       sets of (10) and random sets.
       [X] (Gamma-par) is false in general: K = {-18,-15,-9,-5,3,5,6,10,13}, k = 1 has ord Gamma_1 = -27 (odd), L = -31, theta = 1/2
       (o026qm claim 12b).  It holds on this claim's samples only, and no reduction uses it.
  (11e) [T] Zero picture (Z).  S_K(rho) = sum_(|B|=m) prod_(a<b in B) (x^a + x^b)(1 + rho x^-(a+b)); each committee's zeros x^(a+b) sit at
       ord(1 + rho) = 2^v2(a+b) >= 1.  The sum keeps every zero at ord(1 + rho) >= 1, except that for an odd sine-led set exactly one
       Galois pair escapes, to rho ~ pi^(+-2^j) with j >= 1; then theta = 1/2 and ord Gamma_k(K) - L = 1 + 2^j.  Asserted on five sets.
       [X] The power-of-2 form is false in general: the escaped order h can be 0, 2, 3, 8, 10 or 14 (19 sets), always with
       ord Gamma_k(K) - L = 1 + h (o026qm claim 12); the five sets here happen to have h = 2^j.
Runtime: about four minutes (claim 11: about 50 s).  The prize is not proved.
"""
import itertools
import random
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qe_fold_halves as H
from o026qe_fold_halves import mul, inv, y, C, D, v2, e_of, P, MASK

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

# ---------------- Laurent series in pi: (v, u) = pi^v * u, u a unit; None = 0.  T-order = v/2. ----------------
def ordp(a):
    a &= MASK
    return (a & -a).bit_length() - 1 if a else None
def ser(f):
    f &= MASK
    if not f: return None
    v = ordp(f); return (v, f >> v)
def lmul(a, b):
    if a is None or b is None: return None
    return (a[0] + b[0], mul(a[1], b[1]))
def linv(a): return (-a[0], inv(a[1]))
def ladd(a, b):
    if a is None: return b
    if b is None: return a
    k = min(a[0], b[0]); s = ((a[1] << (a[0] - k)) ^ (b[1] << (b[0] - k))) & MASK
    if not s: return None
    t = ordp(s); return (k + t, s >> t)
def lsum(xs):
    acc = None
    for x in xs: acc = ladd(acc, x)
    return acc
def tord(a): return 10**9 if a is None else a[0] // 2
def unit(a): return (0, a[1])
def agree(U, V, r):            # units agree mod T^r
    d = ladd(U, V); return d is None or d[0] >= 2 * r
def ordm1(U):
    d = ladd(U, (0, 1)); return 10**9 if d is None else d[0] // 2

# ---------------- node form ----------------
def nodes(R):
    # Telescoping sum_j lambda_j F_j = sum_v (F_rep(B_v) + F_rep(A_v)) Lambda(B_v) (sum lambda = 0): the representative of a subtree is the
    # representative of its bit-0 child, recursively, so that rep(v) = rep(A_v) at every node v (A_v = bit-0 child, B_v = bit-1 child).
    out = []
    def rec(S, k):
        if len(S) == 1: return S[0]
        A = sorted(s for s in S if (s >> k) & 1 == 0); B = sorted(s for s in S if (s >> k) & 1 == 1)
        if not (A and B): return rec(S, k + 1)
        rA = rec(A, k + 1); rB = rec(B, k + 1); out.append((rB, rA, B)); return rA
    rec(sorted(R), 0); return out
def node_data(R):
    R = sorted(R); lam = {}
    for j in R:
        w = 1
        for k in R:
            if k != j: w = mul(w, y(j) ^ y(k))
        lam[j] = linv(ser(w))
    nd = nodes(R)
    Lam = [lsum(lam[j] for j in mem) for (_, _, mem) in nd]
    aV = [lmul(ser(C(a) ^ C(b)), l) for (a, b, _), l in zip(nd, Lam)]
    bV = [lmul(ser(D(a) ^ D(b)), l) for (a, b, _), l in zip(nd, Lam)]
    A = lsum(aV); B = lsum(bV)
    dA = ladd(A, lsum(lmul(lam[j], ser(C(j))) for j in R)); dB = ladd(B, lsum(lmul(lam[j], ser(D(j))) for j in R if D(j) & MASK))
    check("(0) node form: A = sum lambda_j C_j and B = sum lambda_j D_j (to 1000 pi-digits beyond the lambdas)",
          all(d is None or d[0] >= min(l[0] for l in lam.values()) + 1000 for d in (dA, dB)), R)
    root = [i for i, (a, b, _) in enumerate(nd) if (a - b) % 2 == 1]
    return dict(R=R, nd=nd, aV=aV, bV=bV, A=A, B=B, root=root, mn=min(tord(A), tord(B)))
def ballsize(R, z, e): return sum(1 for x in R if x == z or v2(x - z) >= e)
def e0(R, z, k):
    ev = [e for e in range(0, k) if ballsize(R, z, e) % 2 == 0]
    return max(ev) if ev else None
def is_cherry(R, n):
    cR, cL, mem = n; k = v2(cR - cL)
    return len(mem) == 1 and len([i for i in R if (i - cR) % (1 << k) == 0 and i not in mem]) == 1
def trie(Dd, L):
    aV, nd = Dd["aV"], Dd["nd"]; hs = {i: (nd[i][0] + nd[i][1]) // 2 for i in L}; out = []
    def rec(S, k, par):
        if len(set(hs[i] for i in S)) <= 1: return
        while len(set((hs[i] >> k) & 1 for i in S)) == 1: k += 1
        S0 = [i for i in S if not (hs[i] >> k) & 1]; S1 = [i for i in S if (hs[i] >> k) & 1]
        mu0 = tord(lsum(aV[i] for i in S0)); mu1 = tord(lsum(aV[i] for i in S1)); mua = tord(lsum(aV[i] for i in S))
        me = len(out); out.append(dict(k=k, S0=S0, S1=S1, mu=(mu0, mu1), muall=mua, par=par, opts=sorted([(1 << k) + mu0, (1 << k) + mu1])))
        rec(S0, k + 1, (me, 0)); rec(S1, k + 1, (me, 1))
    rec(L, 0, None); return out
def td_of(Dd): return min(2 * tord(Dd["A"]), 2 * tord(Dd["B"]) - 1)

# ---------------- claims ----------------
def part1(rnd):
    for _ in range(200):
        n, g = rnd.randrange(-60, 60), rnd.randrange(-60, 60)
        if n == 0 or g == 0: continue
        lhs = C(n + g) ^ mul(C(n), C(g)); rhs = H.divT(mul(D(n), D(g)))
        check("(1) rotation law C_(n+g) = C_n C_g + D_n D_g / T", H.same(lhs, rhs))
        j = rnd.randrange(1, 5); o = 2 * rnd.randrange(-8, 8) + 1
        check("(1) ord(C_(2^j o) - 1) = 2^(j-1)", tord(ser(C((1 << j) * o) ^ 1)) == (1 << (j - 1)))
def Pk(k): return lmul(ser(D(1 << (k - 1))), ser(C(1 << (k - 1))))
def lemma1(R, zu, zv, k):
    acc = Pk(k) if (1 + ballsize(R, zv, k - 1)) % 2 else None
    num = ser(y(zu) ^ y(zv))
    for e in range(0, k - 1):
        lev = [x for x in R if x != zv and v2(x - zv) == e]
        if len(lev) % 2: acc = ladd(acc, lmul(num, linv(ser(y(zv) ^ y(lev[0])))))
    return acc
def analyse(R, name):
    Dd = node_data(R); nd, aV, root, mn, RR = Dd["nd"], Dd["aV"], Dd["root"], Dd["mn"], Dd["R"]; N = len(RR)
    L = [i for i in range(len(nd)) if i not in root and tord(aV[i]) < mn]
    ch = [i for i in range(len(nd)) if i not in root and is_cherry(RR, nd[i])]
    # (5) domination, depth edge, root
    for i in range(len(nd)):
        if i in root or i in ch: continue
        cR, cL, _ = nd[i]; k = v2(cR - cL); ball = [x for x in RR if x == cR or (x - cR) % (1 << k) == 0]
        ins = [u for u in ch if set(nd[u][:2]) <= set(ball)]
        dom = any(tord(aV[i]) >= tord(aV[u]) + (1 << (v2(nd[u][0] - nd[u][1]) - 1)) for u in ins)
        tri = len(ball) == 3 and len(ins) == 1 and tord(aV[i]) == tord(aV[ins[0]]) + (1 << (v2(nd[ins[0]][0] - nd[ins[0]][1]) - 1)) - (1 << (k - 1))
        check("(5) non-cherry node: dominated or triple", dom or tri, (R, i))
    for i, j in itertools.permutations(ch, 2):
        a = v2(nd[i][0] - nd[j][0]); di = v2(nd[i][0] - nd[i][1]); dj = v2(nd[j][0] - nd[j][1])
        if di == a + 1 and dj > a + 1:
            Hp = ballsize(RR, nd[j][0], a + 1)
            check("(5) depth edge: a_u - a_u' >= 2^(d'-1) + (|H'|-3) 2^a", tord(aV[i]) - tord(aV[j]) >= (1 << (dj - 1)) + (Hp - 3) * (1 << a))
    if root:
        check("(5) b_root >= 2 - N", min(tord(Dd["bV"][r]) for r in root) >= 2 - N)
    out = dict(N=N, mn=mn, td=td_of(Dd))
    if len(L) < 2: return out
    check("(6) low nodes are cherries", all(i in ch for i in L), R)
    T = trie(Dd, L)
    if not T: return out
    # (2) pair units
    for i, j in itertools.permutations(L, 2):
        zu, zv = nd[i][0], nd[j][0]; k = v2(zu - zv)
        if k == 0: continue
        U = unit(lmul(aV[j], linv(aV[i]))); S = lemma1(RR, zu, zv, k)
        check("(2) pair units: explicit series mod T^(2^k)", agree(U, ladd((0, 1), S) if S else (0, 1), 1 << k), (R, zu, zv))
        e = e0(RR, zv, k)
        check("(2) pair units: order 2^k - 2^e0", ordm1(U) == (1 << k) - (1 << e) if e is not None else ordm1(U) >= (1 << k))
    W0 = min(t["opts"][0] for t in T)
    check("(6) (OC*) W0 >= mn", W0 >= mn, (R, W0, mn))
    if root: check("(6) root term > W0", min(tord(Dd["bV"][r]) for r in root) > W0)
    # (3) C1 on balanced nodes with m < W0
    for t in T:
        if t["mu"][0] != t["mu"][1] or t["mu"][0] >= W0: continue
        k, m = t["k"], t["mu"][0]; q = nd[t["S0"][0]][0]; e = e0(RR, q, k); g = t["muall"] - m
        pred = (1 << k) - (1 << e) if e is not None else None
        if pred is not None and m + pred < W0: check("(3) gain = 2^k - 2^e0", g == pred, (R, k, g, e))
        else: check("(3) gain beyond W0 or >= 2^k", m + g >= min(W0, m + (1 << k)))
        s0 = lsum(aV[i] for i in t["S0"]); s1 = lsum(aV[i] for i in t["S1"])
        check("(3) sigma(X1)/sigma(X0) = unit(a_w1/a_w0) mod T^(2^k)",
              agree(unit(lmul(s1, linv(s0))), unit(lmul(aV[t["S1"][0]], linv(aV[t["S0"][0]]))), min(1 << k, W0 - m)))
    # (4) Z tree
    Z = {x for x, t in enumerate(T) if t["opts"] == [W0, W0]}
    nu = sum(1 for t in T if t["opts"][0] == W0 and t["opts"][1] > W0)
    out.update(W0=W0, Z=len(Z), nu=nu)
    if nu == 0:
        def zpar(x):
            p = T[x]["par"]
            while p is not None and p[0] not in Z: p = T[p[0]]["par"]
            return p
        kids = collections.defaultdict(list)
        for x in Z:
            q = nd[T[x]["S0"][0]][0]
            check("(4) Z nodes have even balls", ballsize(RR, q, T[x]["k"]) % 2 == 0)
            p = zpar(x)
            if p is not None:
                kids[p[0]].append(p[1])
                check("(4) the Z-parent sits at the carry level", T[p[0]]["k"] == e0(RR, q, T[x]["k"]))
        tops = [x for x in Z if zpar(x) is None]
        check("(4) one top", len(tops) == 1, R)
        check("(4) full binary tree", all(sorted(kids[x]) in ([], [0, 1]) for x in Z), R)
        check("(4) |Z| odd", len(Z) % 2 == 1)
    return out
def dilation(R):
    td = td_of(node_data(R)); td2 = td_of(node_data([2 * j for j in R]))
    check("(8) dilation ord_t Delta(2J) = 2 ord_t Delta(J) + parity (N = %d)" % len(R), td2 == 2 * td + td % 2, (R, td, td2))
    return td, td2
def part7(rnd):
    for _ in range(12):
        N = rnd.choice([5, 7, 9]); J = sorted(rnd.sample(range(-20, 20), N))
        if len(set(D(j) for j in J)) < N: continue
        Dd = node_data(J); s = 0
        for B in itertools.combinations(J, N - 2): s ^= H.VJ(B)
        check("(7) ord sigma_(N-2) = e(J) + ord_t Delta", ordp(s) // 2 == e_of(J) + td_of(Dd))
        emin = min(e_of(B) for B in itertools.combinations(J, N - 2))
        check("(7) e(J) - e_min(J) even", (e_of(J) - emin) % 2 == 0)
NAMED = {
    "W_even": (list(range(0, 32, 2)) + [1], dict(N=17, mn=-49, W0=-49, Z=7, td=-99, td2=-197)),
    "4-cube": ([-7, 0, 2, 4, 6, 8, 10, 12, 14, 32, 34, 36, 38, 40, 42, 44, 46], dict(N=17, mn=-57, W0=-57, Z=7, td=-115, td2=-229)),
    "two 3-cubes": ([-10, -3, 0, 4, 8, 12, 13, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60], dict(N=19, mn=-100, W0=-100, Z=7, td=-201, td2=-401)),
    "mixed merge (3,4)": ([0, 1, 2, 4, 6, 8, 10, 14, 18, 34, 50, 64, 72], dict(N=13, mn=-59, W0=-59, Z=3, td=-119, td2=-237)),
    "mixed merge (4,5)": ([0, 1, 4, 8, 12, 16, 20, 28, 36, 68, 100, 128, 144], dict(N=13, mn=-119, W0=-117, Z=3, td=-238, td2=-476)),
}
# ---------------- (9) the exact square law of the fold.  Elements of F_2((s)), s = t^(1/2) = T^(1/4), are four Laurent series in pi:
#                  a0 + s a1 + s^2 a2 + s^3 a3. ----------------
TL = ser(H.TT)                                   # T as a Laurent series in pi
TI = linv(TL)
def qadd(x, z): return tuple(ladd(a, b) for a, b in zip(x, z))
def qmul(x, z):
    out = [None] * 4
    for i in range(4):
        if x[i] is None: continue
        for j in range(4):
            if z[j] is None: continue
            p = lmul(x[i], z[j]); e = i + j
            if e >= 4: p = lmul(p, TL); e -= 4
            out[e] = ladd(out[e], p)
    return tuple(out)
def qs(a): return (a, None, None, None)
ONE = qs((0, 1)); U = (None, None, TI, None); SQU = (None, None, None, TI); OMEGA = qadd(U, SQU)
def tau(m): return lmul(ser(D(m)), linv(ser(C(m)))) if D(m) & H.MASK else None
def inv_1_utau(tm):                               # (1 + u tau)^-1 = (1 + s^2 tau / T) / (1 + tau^2 / T)
    ni = linv(ladd((0, 1), lmul(TI, lmul(tm, tm))))
    return (ni, None, lmul(lmul(tm, TI), ni), None)
def vand2(S):
    v = 1
    for a, b in itertools.combinations(S, 2): v = mul(v, y(a) ^ y(b))
    return lmul(ser(v), ser(v))
def lams(J):
    out = {}
    for j in J:
        w = 1
        for k in J:
            if k != j: w = mul(w, y(j) ^ y(k))
        out[j] = linv(ser(w))
    return out
def G(J, k):
    lam = lams(J); out = (None,) * 4
    for S in itertools.combinations(J, k):
        w = vand2(S)
        for j in S: w = lmul(w, lam[j])
        term = qs(w)
        for j in S: term = qmul(term, (ser(C(j)), None, lmul(ser(D(j)), TI) if D(j) & H.MASK else None, None))
        out = qadd(out, term)
    return out
def Phi(J, k):
    lam = lams(J); out = (None,) * 4
    for S in itertools.combinations(J, k):
        w = vand2(S)
        for j in S: w = lmul(w, lmul(lam[j], ser(C(j))))
        term = qs(w)
        for j in S:
            tj = tau(j)
            if tj: term = qmul(term, qadd(ONE, qmul(OMEGA, qs(tj))))
            for l in set(J) - set(S):
                tl = tau(j + l)
                if tl: term = qmul(term, inv_1_utau(tl))
        out = qadd(out, term)
    return out
def qsq(x):
    a0 = ladd(lmul(x[0], x[0]) if x[0] else None, lmul(TL, lmul(x[2], x[2])) if x[2] else None)
    a2 = ladd(lmul(x[1], x[1]) if x[1] else None, lmul(TL, lmul(x[3], x[3])) if x[3] else None)
    return (a0, None, a2, None)
def ords(x): return min([2 * a[0] + i for i, a in enumerate(x) if a is not None], default=10**9)   # s-order: a_i has pi-order 2 ord_T, s^4 = T
def part_square_law(rnd, nsets=8):
    n = 0
    while n < nsets:
        N = rnd.choice([5, 7, 9]); k = {5: 1, 7: rnd.choice([1, 2]), 9: 2}[N]
        J = sorted(rnd.sample(range(-20, 20), N))
        if len(set(D(j) for j in J)) < N: continue
        n += 1
        lhs = G([2 * j for j in J], k); rhs = qsq(Phi(J, k)); d = qadd(lhs, rhs)
        check("(9) [P] square law G_k(2J) = Phi_k(J)^2", d == (None,) * 4 or ords(d) > ords(lhs) + 1000, (J, k))
        L = ords(G(J, k)) / 2; p = ords(Phi(J, k)) / 2     # t-orders: ords is the s-order, s = t^(1/2)
        check("(9) [T] the dilation law, read as ord_t Phi_k = L + (L mod 2)/2", p == L + (L % 2) / 2, (J, k, L, p))
# ---------------- (10) the parity rule R(k), the twist and Newton identities, clean pairs ----------------
def Lt(K, k):
    if k == 0: return 0
    return ords(G(sorted(K), k)) / 2
def rule(K, k):
    L = Lt(K, k); p = ords(Phi(sorted(K), k)) / 2
    check("(10) [P] k = 1 / [T] k >= 2: R(k): theta = [|K| odd] (L mod 2)/2  (k = %d, |K| %s, L %s)" % (k, "odd" if len(K) % 2 else "even", "odd" if L % 2 else "even"),
          p - L == (len(K) % 2) * (L % 2) / 2, (K, k, L, p))
def twist(J):
    lam = lams(J); N = len(J)
    def Dl(m): return ser(D(m)) if D(m) & H.MASK else None
    B = lsum(lmul(lam[j], Dl(j)) for j in J if Dl(j))
    A1 = lsum(lmul(lmul(lam[j], ser(C(j))), lmul(Dl(j + l), linv(ser(C(j + l))))) for j in J for l in J if l != j and Dl(j + l))
    X = lambda j, l: ladd(lmul(lam[j], Dl(l)) if Dl(l) else None, lmul(lam[l], Dl(j)) if Dl(j) else None)
    rhs = lsum(lmul(X(j, l), linv(ser(C(j + l)))) for j, l in itertools.combinations(J, 2) if X(j, l))
    d = ladd(ladd(B, A1), ladd(B if N % 2 else None, rhs))
    check("(10a) [P] twist identity B + A_1 = N B + sum X_jl / C_(j+l)", d is None or d[0] > 2 * tord(B) + 1500, J)
def facet(K):
    lam = lams(K)
    A = lsum(lmul(lam[j], ser(C(j))) for j in K); B = lsum(lmul(lam[j], ser(D(j))) for j in K if D(j) & H.MASK)
    return A, B
def newton(J, p, z):
    A, B = facet(J); Ap, Bp = facet([j for j in J if j != p]); Az, Bz = facet([j for j in J if j != z]); c = ser(y(p) ^ y(z))
    dA = ladd(ladd(Ap, Az), lmul(c, A)); dB = ladd(ladd(Bp, Bz), lmul(c, B))
    check("(10b) [P] Newton identity Delta(J-p) + Delta(J-z) = (y_p + y_z) Delta(J)", (dA is None or dA[0] > 1500) and (dB is None or dB[0] > 1500), (J, p, z))
def theta10(S, n): return (len(S) % 2) * (n % 2) / 2
def clean_exists(K, k):
    N = len(K); L = Lt(K, k); memo = {}
    def LG(S, kk):
        key = (tuple(S), kk)
        if key not in memo: memo[key] = Lt(S, kk)
        return memo[key]
    for x, z in itertools.combinations(K, 2):
        Kxy = [j for j in K if j not in (x, z)]; Kx = [j for j in K if j != x]; Kz = [j for j in K if j != z]
        na, nb, nc, nx, nz = LG(K, k - 1), LG(Kxy, k - 1), LG(Kxy, k - 2), LG(Kx, k - 1), LG(Kz, k - 1)
        P1, P2 = na + nb, nx + nz
        if P1 == P2: continue
        tl, gap = (theta10(K, na) + theta10(Kxy, nb), P2 - P1) if P1 < P2 else (theta10(Kx, nx) + theta10(Kz, nz), P1 - P2)
        if (gap >= 1 if tl < 1 else gap >= 2) and tl - theta10(Kxy, nc) == (N % 2) * (L % 2) / 2: return True
    return False
SETS10 = [([-30, -21, -16, -6, 3, 10, 12, 17, 25], 2), ([-23, -17, -12, -5, -3, 0, 2, 6], 1), ([-9, -7, -5, 3, 8, 15, 16], 1),
        ([-13, -10, -5, -2, 3, 6, 9, 14, 15], 2)]
def part10(rnd):
    sets = list(SETS10)
    while len(sets) < 14:
        N = rnd.choice([6, 7, 8, 9]); k = rnd.choice([kk for kk in (1, 2, 3) if kk <= N - 3])
        K = sorted(rnd.sample(range(-18, 18), N))
        if len(set(D(j) for j in K)) == N: sets.append((K, k))
    for K, k in sets: rule(K, k)
    for K, k in sets[:6]:
        twist(K)
        p, z = K[0], K[1]; newton(K, p, z)
    for K, k in sets:
        if len(K) >= 8 and k == 2: check("(10c) [T] a clean pair exists (k = 2, |K| = %d)" % len(K), clean_exists(K, k), K)

# ---------------- (11) the Artin-Schreier coordinate.  pi^(1/2) = 1 + q (q = sqrt x = pi s^2/T), pi^(1/4) = 1 + sqrt q ----------------
def qinv(a):
    a2 = qmul(a, a); a4 = qmul(a2, a2); return qmul(qmul(a, a2), qs(linv(a4[0])))
PI1 = (1, 1); PIINV = qs(linv(PI1))
SQPI = qadd(ONE, (None, None, lmul(PI1, TI), None))
QTPI = (ONE[0], lmul(PI1, TI), None, TI)
ZERO4 = (None,) * 4
def qsame(a, b, slack=1500):
    lo = min(z[0] for z in a + b if z is not None); return all(z is None or z[0] > lo + slack for z in qadd(a, b))
def lsame(a, b, slack=1500): d = ladd(a, b); return d is None or d[0] > min(a[0], b[0]) + slack
def xq(e): return qs(ser(H.xpow(e)))
def M_at(K, k, e):
    out = ZERO4
    for S in itertools.combinations(K, k):
        num = ONE; den = ONE
        for j in S:
            num = qmul(num, qmul(xq(j), qadd(ONE, qmul(e, qadd(ONE, xq(-2 * j))))))
            for l in K:
                if l not in S:
                    f = qmul(qadd(xq(j), xq(l)), qadd(ONE, qmul(e, qadd(ONE, xq(-(j + l)))))); den = qmul(den, qmul(f, f))
        out = qadd(out, qmul(num, qinv(den)))
    return out
def sigma_over_V(K, m):       # sigma_m(x^K) / V(x^K), sigma_m = sum over m-subsets of the Vandermonde
    num = lsum(_vprod(B) for B in itertools.combinations(K, m)); return lmul(num, linv(_vprod(K)))
def _vprod(B):
    acc = (0, 1)
    for a, b in itertools.combinations(B, 2): acc = lmul(acc, ser(H.xpow(a) ^ H.xpow(b)))
    return acc
# Gram minors by Hankel elimination in F2((t)): pairs a + u b (u^2 = 1/T); all levels from one elimination.
PZ = (None, None)
def padd(p, r): return (ladd(p[0], r[0]), ladd(p[1], r[1]))
def pmul(p, r):
    def m_(a, b): return None if a is None or b is None else lmul(a, b)
    return (ladd(m_(p[0], r[0]), m_(m_(p[1], r[1]), TI)), ladd(m_(p[0], r[1]), m_(p[1], r[0])))
def pinv(p):
    n = ladd(lmul(p[0], p[0]) if p[0] else None, lmul(lmul(p[1], p[1]), TI) if p[1] else None); ni = linv(n)
    return (lmul(p[0], ni) if p[0] else None, lmul(p[1], ni) if p[1] else None)
def pord(p): return min(p[0][0] if p[0] else 10**9, (p[1][0] - 1) if p[1] else 10**9)
def hankel_orders(mm, kmax, add, mult, inv, order, iszero):
    M = [[mm[i + l] for l in range(kmax)] for i in range(kmax)]; out = []; acc = 0
    for c in range(kmax):
        piv = M[c][c]; acc += order(piv); out.append(acc); pi = inv(piv)
        for r in range(c + 1, kmax):
            if iszero(M[r][c]): continue
            f = mult(M[r][c], pi)
            for cc in range(c, kmax): M[r][cc] = add(M[r][cc], mult(f, M[c][cc]))
    return out
def lam_nodes(K, node):
    out = {}
    for j in K:
        w = (0, 1)
        for l in K:
            if l != j: w = lmul(w, ser(node(j) ^ node(l)))
        out[j] = linv(w)
    return out
def gram_orders(K, kmax):     # t-orders of G_1 .. G_kmax: moments m_i = sum_j lambda_j sqrt(y_j) y_j^i
    K = sorted(K); la = lam_nodes(K, y); mm = [PZ] * (2 * kmax)
    for j in K:
        cur = pmul((la[j], None), (ser(C(j)), ser(D(j)) if D(j) & MASK else None)); yj = (ser(y(j)), None)
        for i in range(2 * kmax): mm[i] = padd(mm[i], cur); cur = pmul(cur, yj)
    return hankel_orders(mm, kmax, padd, pmul, pinv, pord, lambda p: p == PZ)
def geo_orders(K, kmax):      # pi-orders of Gamma_1 .. Gamma_kmax: nodes x^(2j), square roots x^j
    K = sorted(K); la = lam_nodes(K, lambda j: H.xpow(2 * j)); mm = [None] * (2 * kmax)
    for j in K:
        cur = lmul(la[j], ser(H.xpow(j))); X = ser(H.xpow(2 * j))
        for i in range(2 * kmax): mm[i] = ladd(mm[i], cur); cur = lmul(cur, X)
    return hankel_orders(mm, kmax, ladd, lambda a, b: None if a is None or b is None else lmul(a, b), linv, lambda a: a[0],
                         lambda a: a is None)
def S_poly(K, m):             # S_K(rho) = sum_B prod_(a<b in B) (x^a + x^b)(1 + rho x^-(a+b)), coefficients in rho
    tot = [None] * (m * (m - 1) // 2 + 1)
    for B in itertools.combinations(K, m):
        Pl = [(0, 1)]
        for a, b in itertools.combinations(B, 2):
            c = ser(H.xpow(a) ^ H.xpow(b)); lin = (c, lmul(c, ser(H.xpow(-(a + b))))); out = [None] * (len(Pl) + 1)
            for i, p in enumerate(Pl):
                out[i] = ladd(out[i], lmul(p, lin[0])); out[i + 1] = ladd(out[i + 1], lmul(p, lin[1]))
            Pl = out
        tot = [ladd(u_, w) for u_, w in zip(tot, Pl)]
    return tot
def shift1(Pl):               # coefficients of S(1 + beta) (Lucas: binom(n, i) odd iff i is a submask of n)
    out = [None] * len(Pl)
    for n, c in enumerate(Pl):
        if c is None: continue
        for i in range(n + 1):
            if (i & n) == i: out[i] = ladd(out[i], c)
    return out
def zero_orders(Pl):          # Newton polygon: the orders of the zeros, with multiplicity
    pts = [(i, c[0]) for i, c in enumerate(Pl) if c is not None]; hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]): hull.pop()
        hull.append(p)
    out = []
    for (i0, v0), (i1, v1) in zip(hull, hull[1:]): out += [-(v1 - v0) / (i1 - i0)] * (i1 - i0)
    return sorted(out + [float("inf")] * pts[0][0])
def floor_order(K, k): return -min(sum(2 << v2(j - l) for j in S for l in K if l not in S) for S in itertools.combinations(K, k))
NAMED11 = {"horizon": ([-13, -10, -5, -2, 3, 6, 9, 14, 15], 2), "sine-led, m = 5": ([-7, -5, 3, 12, 14, 16, 17], 1),
           "sine-led, m = 5, j = 3": ([-17, -12, 2, 6, 10, 11, 14], 1), "even, L odd": ([-16, -10, -4, 5, 7, 12, 14, 15], 2)}
def part11(rnd):
    # (11a)
    check("(11a) [P] pi^(1/2)^2 = pi, pi^(1/4)^2 = pi^(1/2)", qsame(qmul(SQPI, SQPI), qs(PI1)) and qsame(qmul(QTPI, QTPI), SQPI))
    check("(11a) [P] u + 1/pi = pi^(-1/2)", qsame(qadd(U, PIINV), qinv(SQPI)))
    check("(11a) [P] omega + 1/pi = pi^(-1/4)", qsame(qadd(OMEGA, PIINV), qinv(QTPI)))
    for j in range(-12, 13):
        if j: check("(11a) [P] C_j + D_j/pi = x^j", qsame(qadd(qs(ser(C(j))), qmul(qs(ser(D(j))), PIINV)), xq(j)), j)
    # (11b) exact identities on the named sets
    eG, eP = qinv(SQPI), qinv(QTPI)
    for name, (K, k) in NAMED11.items():
        if len(K) <= 7:
            check("(11b) [P] G_k(K) = M_K(pi^(-1/2))", qsame(G(K, k), M_at(K, k, eG)), name)
            check("(11b) [P] Phi_k(K) = M_K(pi^(-1/4))", qsame(Phi(K, k), M_at(K, k, eP)), name)
        m = len(K) - 2 * k; gam = sigma_over_V(K, m)
        check("(11b) [P] Gamma_k(K) = M_K(0) = sigma_m(x^K)/V(x^K)", qsame(M_at(K, k, ZERO4), qs(gam)), name)
        check("(11b) [P] Gamma_k(2K) = Gamma_k(K)^2", lsame(sigma_over_V([2 * j for j in K], m), lmul(gam, gam)), name)
    # (11c), (11d) on samples
    sets = [K for K, _ in NAMED.values()] + [K for K, _ in NAMED11.values()] + [K for K, _ in SETS10]
    sets += [[-19, -6, 2, 7, 8, 11, 13, 16, 17], [-17, -14, -10, -7, 1, 4, 5, 12, 13]]
    while len(sets) < 30:
        N = rnd.choice([6, 7, 8, 9, 10, 11]); K = sorted(rnd.sample(range(-20, 20), N))
        if len(set(D(j) & MASK for j in K)) == N: sets.append(K)
    for K in sets:
        N = len(K); kmax = min(N // 2, 4)
        L = gram_orders(K, kmax); L2 = gram_orders([2 * j for j in K], kmax); Gm = geo_orders(K, kmax); Gm2 = geo_orders([2 * j for j in K], kmax)
        for k in range(1, kmax + 1):
            l, l2, g, g2 = L[k - 1], L2[k - 1], Gm[k - 1], Gm2[k - 1]; th = l2 / 2 - l
            check("(11d) [T] R(k) on the claim-11 samples, k <= 4 (Hankel elimination)", th == (N % 2) * (l % 2) / 2, (K, k))
            check("(11b) [P] ord Gamma_k(2K) = 2 ord Gamma_k(K)", g2 == 2 * g, (K, k))
            if N % 2 and l % 2:
                check("(11d) [T] (Gamma): |K| odd, L odd: ord Gamma >= L + 1", g >= l + 1, (K, k))
                check("(11c) [P] (ii) sine-led: ord Gamma(2K) >= 2L + 2, so 2K is sine-led and L(2K) = 2L + 1", g2 >= 2 * l + 2 and l2 == 2 * l + 1, (K, k))
            else:
                check("(11d) [T] (Gamma): ord Gamma = L", g == l, (K, k))
                if N % 2 == 0: check("(11c) [P] (i) even K: L(2K) = ord Gamma(2K) = 2 ord Gamma(K) = 2L", l2 == g2 == 2 * g == 2 * l, (K, k))
                else: check("(11c) [P] (ii) cosine-led odd K: 2K is cosine-led and L(2K) = 2L", l2 % 2 == 0 and l2 == 2 * l, (K, k))
            if N % 2: check("(11d) [T] (Gamma-par): ord Gamma_k(K) even for |K| odd", g % 2 == 0, (K, k))
            if N <= 11 and l == floor_order(K, k):
                check("(11c) [P] (iv) no cancellation: L even and theta = 0", l % 2 == 0 and th == 0, (K, k))
    # (11e) zero picture, and (11c)(iii)
    for K, k, j in [([-7, -5, 3, 12, 14, 16, 17], 1, 1), ([-17, -12, 2, 6, 10, 11, 14], 1, 3), ([-17, -14, -10, -7, 1, 4, 5, 12, 13], 1, 1),
                    ([4, 6, 12, 14, 20, 22, 28], 1, None), ([-16, -13, -7, -2, 1, 4, 8, 15], 1, None)]:
        N = len(K); m = N - 2 * k; l = gram_orders(K, k)[k - 1]; th = gram_orders([2 * x for x in K], k)[k - 1] / 2 - l
        g = geo_orders(K, k)[k - 1]; Pl = S_poly(K, m); zb = zero_orders(shift1(Pl)); zr = [z for z in zero_orders(Pl) if z != 0]
        esc = [z for z in zb if z <= 0]
        check("(11e) [T] (Z): no zero of S_K(1 + beta) with 0 < ord beta < 1", not any(0 < z < 1 for z in zb), K)
        if j is None: check("(11e) [T] (Z): cosine-led or even set: no escaped zero", esc == [] and th == 0, K)
        else:
            check("(11e) [T] (Z): odd sine-led set: one escaped Galois pair, ord beta = 0, -2^j and ord rho = +-2^j",
                  l % 2 == 1 and sorted(esc) == [-(1 << j), 0] and sorted(zr) == [-(1 << j), 1 << j], (K, zb, zr))
            check("(11e) [T] ord Gamma_k(K) - L = 1 + 2^j", g - l == 1 + (1 << j), K)
        check("(11c) [P] (iii) theta = e/4 and L = ord Gamma - e/2 + sum of escaped ord beta", th == len(esc) / 4 and l == g - len(esc) / 2 + sum(esc), K)

def main():
    rnd = random.Random(20261012)
    part1(rnd); part7(rnd)
    for name, (R, want) in NAMED.items():
        got = analyse(R, name); td, td2 = dilation(R); got["td2"] = td2
        for key, val in want.items(): check("(8) named set numbers", got[key] == val, (name, key, got[key], val))
    def cube_pts(c, ds): return [c + sum(1 << ds[i] for i in range(len(ds)) if (m >> i) & 1) for m in range(1 << len(ds))]
    big = 0
    while big < 24:
        N = rnd.choice([17, 19, 21])
        if big % 2 == 0:
            ds = sorted(rnd.sample(range(1, 5), 4)); c = 2 * rnd.randrange(-6, 6); pts = set(cube_pts(c, ds))
            while len(pts) < N: e = rnd.randrange(0, ds[0] + 1); pts.add(c + (1 << e) * (2 * rnd.randrange(-6, 6) + 1))
        else:
            r = rnd.randrange(1, 3); ds1 = sorted(rnd.sample(range(r + 1, r + 4), 3)); ds2 = sorted(rnd.sample(range(r + 1, r + 4), 3))
            c2 = (1 << r) * (2 * rnd.randrange(0, 2) + 1); pts = set(cube_pts(0, ds1)) | set(cube_pts(c2, ds2))
            while len(pts) < N: e = rnd.randrange(0, r + 2); pts.add(rnd.choice([0, c2]) + (1 << e) * (2 * rnd.randrange(-6, 6) + 1))
        R = sorted(pts)
        if len(R) % 2 == 0 or len(set(D(j) for j in R)) < len(R): continue
        big += 1; got = analyse(R, "cube"); dilation(R)
        if got.get("Z") is not None: COUNT["[T] |Z| = %d on a cube family set" % got["Z"]] += 1
    n = 0
    while n < 150:
        N = rnd.choice([5, 7, 9, 11, 13])
        R = sorted(rnd.sample(range(-40, 40), N)) if rnd.random() < 0.5 else sorted({rnd.randrange(-8, 8) + sum(rnd.choice([0, 1 << d]) for d in rnd.sample(range(1, 6), 4)) for _ in range(N)})
        if len(R) % 2 == 0 or len(set(D(j) for j in R)) < len(R): continue
        n += 1; analyse(R, "random"); dilation(R)
    part_square_law(random.Random(20261013))
    part10(random.Random(20261014))
    part11(random.Random(20261015))
    for k in sorted(COUNT): print("%5d  %s" % (COUNT[k], k))
    print("all claims asserted.  The prize is not proved.")
if __name__ == "__main__":
    main()
