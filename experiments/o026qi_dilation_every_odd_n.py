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
Runtime: about two minutes.  The prize is not proved.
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
    out = []
    def rec(S, k):
        if len(S) < 2: return
        A = sorted(s for s in S if (s >> k) & 1 == 0); B = sorted(s for s in S if (s >> k) & 1 == 1)
        if A and B: out.append((min(B), min(A), B)); rec(A, k + 1); rec(B, k + 1)
        else: rec(S, k + 1)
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
    for k in sorted(COUNT): print("%5d  %s" % (COUNT[k], k))
    print("all claims asserted.  The prize is not proved.")
if __name__ == "__main__":
    main()
