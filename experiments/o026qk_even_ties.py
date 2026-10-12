"""o026qk -- even ties at the least closed family, beyond the basic model: twin merging, near-twins, the cross-term margin
(note KUMMER_TRACE_POINT_FORM_20261011.md, 27.5f, after Theorem 27.14).

Model as in o026qe (imported; its precision is raised to P = 3200 bits by resetting the engine's module constants): x = 1 + pi,
T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_n = x^n + x^-n; all orders are T-orders, and every series below lies in F_2[[T]].
Clade configuration K: r perfect cherry trees C_v = b_v + {e s_v + sum_(l in D_v) e_l d_(v,l)} (v2 s_v = beta_v, v2 d_(v,l) = l, any odd
multipliers: affine steps) plus one lone point x outside every top ball (m_v = v2(x - b_v) < t_v = min D_v); kappa_vw = v2(b_v - b_w).
g_v(l) = 2^l, except g_v(t_v) = 2^(t_v+1) - 1 at an odd-led top (m_v = t_v - 1).  A_v = 2^beta_v + 2^(m_v+1) + sum_(D_v) g_v(l);
w_v = 2^beta_v + sum D_v (the tree's code weight).  Families (Theorem 27.14 and "many trees" in 27.5f): face(v,w) = A_v + A_w + 2^(kappa+2),
top diagonal diag(v) = 2A_v + h_v (h_v = 2^(t_v+1), or 2 at an odd-led top) = the face of v's two halves; a deeper diagonal at level d has
order e_diag(d) + 2 sum_(l<d) g_l + 2 sum_(l>d) 2^l (D1), above its top diagonal.  Canonical decomposition K^can: merge sibling twins (exact
translates whose meeting node holds nothing else) until none remain.  g_a := 2^a, or 2^(a+1) - 1 when x sits at depth a - 1.

Claims (each asserted below with counts).
  (1) [P] E0.  A_v determines (beta_v, D_v, m_v): a non-odd-led A is even with binary digits {m+1} + D + {beta}; an odd-led A is odd with
      A + 1 = 2^beta + sum_(l>t) 2^l + 3*2^t.  So equal A means twins (same shape, same x-depth), and then m < a = kappa_uw: x is outside the
      merged ball (asserted exhaustively for beta <= 9).
  (2) [P] E1.  Regrouping identity (series, exact): for twins u, w = u + delta (v2 delta = a) and a clade v at the same level kappa from both,
      face(v,u) + face(v,w) = face(v, u+w), face(u,w) = top diag(u+w), diag(u,d) + diag(w,d) = diag(u+w,d); u+w is a perfect affine tree
      with digits D + {a}.
  (3) [P given (8)] E2.  The merged face has order L + g_a (L the tied value), and w(u+w) = w(u) + 2^a = the recursion term omega + 2^a
      (code weights computed from the point sets).  [T] The same holds for twisted twins (same levels, independent steps).
  (4) [P] / [T] E3.  At the least family of K^can a 2-way tie is exactly one of: (T) twin faces face(v,u), face(v,w), kappa_vu = kappa_vw;
      (DF) diag(v), face(v,w) with x above the vw-node (m_v = m_w < kappa), no odd-led top, t_v >= kappa + 2 and
      w_w = w_v + 2^(t_v+1) - 2^(kappa+2); (FF) face(v,u), face(v,w) with kappa < kappa' (= kappa_vw), x above the kappa-node,
      w_u = w_w + 2^(kappa'+2) - 2^(kappa+2).  Proof: the tie equation mod 2^(kappa+2) leaves a stray digit 2^(kappa+1) or an odd/even
      mismatch for every placement of x inside a meeting node; diag-diag forces a three-way tie, disjoint faces force a third tied face, and a
      disjoint diag-face pair with x above every meeting node forces twins.  [T] only: a disjoint diag-face pair with x inside a node.
      Asserted on a seeded formula-level sample (no series) and on constructed near-twins.
  (5) [P given (9)] E4, odd-half certificate.  If ord F1 = ord F2 = L then ord(F1 + F2) <= L + ord theta log(F1/F2) (F1 + F2 = F2(R - 1),
      ord(R - 1) <= ord theta(R - 1) = ord theta log R).  For a near-twin pair theta log(F1/F2) has the unique lowest term of order 2^(kappa+1) - 1:
      the moved cherry's own chord (pair rule, k = v2(2 delta + s~ - s) = kappa + 1); partner chords are parallelograms of order
      >= 2^beta + 2^kappa - 1 (or a pair term >= 2^beta_min - 1); every direction unit contributes 2^l - 1 with l >= kappa + 2 (DO-odd);
      cross terms sit >= 2^(l_max) higher (9).  So 1 <= depth <= 2^(kappa+1) - 1.  [T] depth = g_kappa exactly (the pair cancels like one cube
      direction at level kappa with x as the pole).
  (6) [P] E5.  After one round the least resolved value is <= e_C + W_even - 1: F* (least energy) in the pair: slack >= 2^(t_v) - 1
      > 2^(kappa+1) - 1 (beta_v <= beta_w forced); F* outside with its model-M triple disjoint from the pair: the triple minimum bounds it;
      corner F* = face(z,v) with diag(v) in a DF pair: L - e_C + 2^(kappa+1) < w_w by beta_z > beta_v (energy count) or beta_z <= beta_v
      (L <= face(z,v)).  Hence ord sigma_5 <= e_C + W_even - 1 whenever one round leaves an odd minimum [P modulo G2 beyond model M].
  (7) [T] Second round (the resolved pair meets another family): 1 of the 541 even ties of the seeded sample here, 2 of 2,653 in a larger
      scratch run (seed 7, 300,000 configurations); those two are the named sets R1, R2, and both satisfy the law.
  (8) [P] M4, G3 with affine steps.  With steps d_(v,l) = 2^l * odd and s_v = 2^beta_v * odd the model-M formulas are unchanged (faces, top
      diagonals, D1 for deeper diagonals, ord sigma_5 = least family when it is attained once): every input of G3 is the 2-adic valuation of a
      difference of points or of angle arguments differing by a step, and the angle sums that see more enter only at order >= 2^beta + 2^l - 1.
  (9) [P] CT+.  Cherry pairing in the Moebius algebra: M_T(f_p f_(p+s)) = M_T(f_p)^2 M_(T+s)(f) (the cherry step is one more direction), and
      for two cherries the grid gives M_T(f)^4 M_(T+s_a)^2 M_(T+s_b)^2 M_(T+s_a+s_b).  With the linear-loss lemma (o026qj (4)) this gives,
      for a set T of >= 2 directions with no odd-led top: ord(M_T - 1) - sum_T g >= 2^(l_max(T)).  Exact pairs (asserted): two directions
      of one cherry with the lone point at depth m: ord(M - 1) = 2(2^l_i + 2^l_j - 2^(m+1)); margin 2^l_i + 2^l_j - 2^(m+2), tight
      (= 2^l_max) when the pair contains the top t and m = t - 2.  At an odd-led top t (m = t - 1) the margin is 2^l_j - 2^(t+1) + 1,
      which is 1 for l_j = t + 1: Theorem 27.12's 2^(d_1) margin does not transfer there (CT still holds strictly).
      The 2x2 identities behind the exact pair values (series):  y(a+di+dj) y(a) + y(a+di) y(a+dj) = (D_di D_dj)^2 / T;
      f11 f00 + f10 f01 = (D_di D_dj)^2 / T + y_z Delta^2 y for f(e) = y(a + e.d) + y_z;  = c_i c_j for a chord between two moving points.
Named sets (asserted):
  NT1 = {0,1,2,8,18,32,34,40,50}: trees 0 + {8, 32} and 2 + {16, 32}, x = 1; kappa = 1, a DF near-twin: L = 100, ord sigma_5 = 103 = L + g_1
        (g_1 = 3, x at depth 0), e_C = 76, W_even = 48.
  NT2 = {0,1,4,16,36,64,68,80,100}: trees 0 + {16, 64} and 4 + {32, 64}, x = 1; kappa = 2: L = 196, ord sigma_5 = 200 = L + 4, e_C = 148,
        W_even = 96.  NT3 = NT2 with x = 2 (depth 1 = kappa - 1): L = 200, ord sigma_5 = 207 = L + 7.
  FF1 (N = 21): trees 0 + {32, 64}, 4 + {8, 32, 64}, 2 + {16, 32, 64}, x = 1: face-face near-twin, kappa = 1, kappa' = 2: L = 220,
        ord sigma_5 = 223, e_C = 140, W_even = 112.
  R1 (N = 33): trees (13; 9; [5]), (15; 9; [2,3,5]), (2; 9; [6,7]), (9; 9; [4]) as (base; beta; D), x = 0: a near-twin group at L + 4
        meets a face at L + 4: e_C = 1034, W_even = 704, least 1092, ord sigma_5 = 1099.
  R2 (N = 25): trees (6; 7; [6]), (14; 7; [5]), (2; 7; [3,4,6]), x = 11: e_C = 276, W_even = 216, least 388, ord sigma_5 = 400.
Counts (seed 20261012): E0 exhaustive for beta <= 9 (968 shapes); 16 twin configurations (8 translates, 8 twisted; 13 with x at a - 1);
60,000 formula-level configurations (541 even ties: 524 DF, 17 T; FF is rare and is exercised by construction) and 60,000 constructed
DF placements (7,972 ties, 871 corner cases); 36 series near-twins (24 DF, 12 FF; 26 with x at kappa - 1); 14 affine model-M sets;
16 model-M sets for CT+ (178 face and 134 top-diagonal cross terms, 60 at odd-led tops, 15 tight cases, 5 with margin 1); 30 cases for
each identity; 6 named sets.
Runtime: about 50 seconds.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qe_fold_halves as H


def setP(p):
    """raise the engine's precision: every engine function reads these module globals at call time"""
    H.P = p; H.MASK = (1 << p) - 1; H.GUARD = (1 << (p - 256)) - 1; H._box.clear()
    H.TT = H.D(1); H.TINV = H.inv(H.TT >> 2)


setP(3200)
from o026qe_fold_halves import mul, inv, y, D, v2, theta, w_code

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

GUARD = (1 << (H.P - 400)) - 1
def ordp(a):
    a &= GUARD
    return (a & -a).bit_length() - 1 if a else None
def tor(a):
    o = ordp(a); return None if o is None else o / 2
def ratio(n, d):
    k = ordp(d); return mul(n >> k, inv(d >> k))
def V(pts):
    r = 1
    for a, b in itertools.combinations(pts, 2): r = mul(r, y(a) ^ y(b))
    return r
def tlog(F):
    """theta log F = theta(F) / F (theta F has order >= ord F)"""
    return ratio(theta(F), F)
def energy(B): return sum(1 << v2(a - b) for a, b in itertools.combinations(B, 2))

def sigma5(J):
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

# ---------------- tries, W_even, clades ----------------
def trie(J):
    def rec(S, pos):
        if len(S) == 1: return ('L',)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1: d += 1
        return (d, rec([j for j in S if not (j >> d) & 1], d + 1), rec([j for j in S if (j >> d) & 1], d + 1))
    return rec(sorted(J), 0)

def W_even(J):
    """the tree recursion E_v = E_L + E_R + {2^d} + {omega + 2^d : omega in E_L & E_R} (27.5f [P])"""
    def rec(t):
        if t[0] == 'L': return set()
        EA, EB = rec(t[1]), rec(t[2])
        return EA | EB | {1 << t[0]} | {w + (1 << t[0]) for w in EA & EB}
    return max(rec(trie(J)))

def tree_pts(base, beta, Dl, steps=None):
    pts = [base]
    for l in [beta] + list(Dl):
        s = (steps or {}).get(l, 1 << l); pts = pts + [p + s for p in pts]
    return pts

class Clade:
    def __init__(self, pts):
        self.pts = sorted(pts); t = trie(self.pts); lv = []
        while t[0] != 'L':
            assert t[1] == t[2], "not perfect"
            lv.append(t[0]); t = t[1]
        self.beta = lv[-1]; self.D = lv[:-1]; self.base = self.pts[0]
        self.cher = [(p, q) for p in self.pts for q in self.pts if p < q and v2(q - p) == self.beta]
    def t(self): return self.D[0]

def m_of(c, x): return max(v2(x - p) for p in c.pts)
def g_of(c, x, l):
    t = c.t(); m = m_of(c, x)
    return ((1 << (l + 1)) - 1) if (l == t and m == t - 1) else (1 << l)
def A_of(c, x): return (1 << c.beta) + (1 << (m_of(c, x) + 1)) + sum(g_of(c, x, l) for l in c.D)
def kap(c, d): return v2(c.base - d.base)
def wt(c): return (1 << c.beta) + sum(1 << l for l in c.D)

def formulas(cl, x):
    F = {}
    for i, j in itertools.combinations(range(len(cl)), 2):
        F[('face', i, j)] = A_of(cl[i], x) + A_of(cl[j], x) + (1 << (kap(cl[i], cl[j]) + 2))
    for i, c in enumerate(cl):
        m = m_of(c, x)
        for d in c.D:
            F[('diag', i, d)] = ((1 << (c.beta + 1)) + (1 << (m + 2)) + (1 << (d + 2)) + 2 * sum(g_of(c, x, l) for l in c.D if l < d)
                                 + 2 * sum(1 << l for l in c.D if l > d))
    return F

def fam_series(cl, x):
    out = {}
    for i, j in itertools.combinations(range(len(cl)), 2):
        acc = 0
        for a in cl[i].cher:
            for b in cl[j].cher: acc ^= V((x, *a, *b))
        out[('face', i, j)] = acc
    for i, c in enumerate(cl):
        for a, b in itertools.combinations(c.cher, 2):
            k = ('diag', i, v2(a[0] - b[0])); out[k] = out.get(k, 0) ^ V((x, *a, *b))
    return out

def eC_of(cl, x):
    ch = [a for c in cl for a in c.cher]
    return min(energy((x, *a, *b)) for a, b in itertools.combinations(ch, 2))

def least(F):
    lo = min(F.values()); return lo, sorted(k for k, v in F.items() if v == lo)

def odd(rnd, k=2): return 2 * rnd.randrange(0, 1 << k) + 1
def atree(rnd, base, beta, Dl, affine=True):
    steps = {l: (1 << l) * (odd(rnd) if affine else 1) for l in [beta] + list(Dl)}
    return tree_pts(base, beta, Dl, steps)

# ---------------- (1) E0 ----------------
def part_E0():
    seen = {}
    for beta in range(2, 10):
        for t in range(1, beta):
            rest = list(range(t + 1, beta))
            for k in range(len(rest) + 1):
                for Dr in itertools.combinations(rest, k):
                    Dl = (t,) + Dr
                    for m in range(0, t):
                        g = lambda l: ((1 << (l + 1)) - 1) if (l == t and m == t - 1) else (1 << l)
                        A = (1 << beta) + (1 << (m + 1)) + sum(g(l) for l in Dl)
                        check("(1) E0: A determines (beta, D, m)", A not in seen, (A, seen.get(A), (beta, Dl, m)))
                        seen[A] = (beta, Dl, m)
                        if m == t - 1:
                            check("(1) E0: odd-led A is odd, A + 1 = 2^beta + sum_(l>t) 2^l + 3*2^t",
                                  A % 2 == 1 and A + 1 == (1 << beta) + sum(1 << l for l in Dr) + 3 * (1 << t))
                        else:
                            check("(1) E0: non-odd-led A is even with digits {m+1} + D + {beta}",
                                  A % 2 == 0 and A == sum(1 << l for l in set([m + 1, beta]) | set(Dl)) and m + 1 < t)
    # equal x-depth of twins forces m < a
    for a in range(1, 7):
        for m in range(0, 8):
            for xr in range(1 << (a + 1)):
                bu, bw = 0, 1 << a
                if v2(xr - bu) == m and v2(xr - bw) == m: check("(1) E0: equal x-depth of twins forces m < a", m < a)

# ---------------- (2)-(3) E1, E2 ----------------
def twin_config(rnd, twisted, oddled_x):
    while True:
        kap0 = rnd.randrange(0, 2); a = rnd.randrange(kap0 + 1, kap0 + 3)
        beta = rnd.randrange(a + 3, a + 5); t = rnd.randrange(a + 1, beta - 1)
        Dl = sorted(set([t] + [d for d in range(t + 1, beta) if rnd.random() < 0.4]))
        bu = 1 << kap0; bw = bu + (1 << a) * odd(rnd)
        U = atree(rnd, bu, beta, Dl)
        W = atree(rnd, bw, beta, Dl) if twisted else [p + bw - bu for p in U]
        bv = rnd.randrange(kap0 + 3, kap0 + 6); tv = rnd.randrange(kap0 + 1, bv - 1)
        Dv = sorted(set([tv] + [d for d in range(tv + 1, bv) if rnd.random() < 0.4]))
        Vc = atree(rnd, 0, bv, Dv)
        if len(set(U + W + Vc)) < len(U + W + Vc) or len(U + W + Vc) > 33: continue
        cand = [z for z in range(1 << 7) if z not in U + W + Vc and v2(z - bu) < a and v2(z - bu) == v2(z - bw)
                and max(v2(z - p) for p in Vc) < tv]
        if oddled_x: cand = [z for z in cand if v2(z - bu) == a - 1]
        if not cand: continue
        x = rnd.choice(cand)
        cv, cu, cw = Clade(Vc), Clade(U), Clade(W)
        if kap(cv, cu) != kap(cv, cw): continue
        return cv, cu, cw, Clade(U + W), x, a

def part_E1_E2(rnd):
    for it in range(16):
        twisted = it % 2 == 1; cv, cu, cw, cuw, x, a = twin_config(rnd, twisted, it % 4 >= 2)
        S3 = fam_series([cv, cu, cw], x); S2 = fam_series([cv, cuw], x)
        check("(2) E1: merged clade has digits D + {a}", cuw.D == sorted(cu.D + [a]) and cuw.beta == cu.beta)
        check("(2) E1: face(v,u) + face(v,w) = face(v, u+w) (series)", S3[('face', 0, 1)] ^ S3[('face', 0, 2)] == S2[('face', 0, 1)])
        check("(2) E1: face(u,w) = top diagonal of u+w (series)", S3[('face', 1, 2)] == S2[('diag', 1, a)])
        for d in cu.D:
            check("(2) E1: diag(u,d) + diag(w,d) = diag(u+w,d) (series)", S3[('diag', 1, d)] ^ S3[('diag', 2, d)] == S2[('diag', 1, d)])
        L = A_of(cv, x) + A_of(cu, x) + (1 << (kap(cv, cu) + 2))
        check("(3) twins tie: face(v,u) and face(v,w) both have order L", tor(S3[('face', 0, 1)]) == L and tor(S3[('face', 0, 2)]) == L)
        m = m_of(cu, x); ga = ((1 << (a + 1)) - 1) if m == a - 1 else (1 << a)
        check("(3) E2: the merged face has order L + g_a" + (" [T twisted]" if twisted else ""), tor(S2[('face', 0, 1)]) == L + ga,
              (tor(S2[('face', 0, 1)]), L, ga))
        if m == a - 1: COUNT["(3) E2: of which x at depth a - 1 (g_a = 2^(a+1) - 1)"] += 1
        check("(3) E2: w(u) = 2^beta + sum D (point-set code weight)", w_code(cu.pts) == wt(cu))
        check("(3) E2: w(u+w) = w(u) + 2^a", w_code(cuw.pts) == w_code(cu.pts) + (1 << a))

# ---------------- (4) E3 and (6) E5, formula level ----------------
class Cl:
    def __init__(s, base, beta, Dl): s.base, s.beta, s.D = base, beta, Dl
def Af(c, m):
    t = c.D[0]; g = lambda l: ((1 << (l + 1)) - 1) if (l == t and m == t - 1) else (1 << l)
    return (1 << c.beta) + (1 << (m + 1)) + sum(g(l) for l in c.D)
def wf(c): return (1 << c.beta) + sum(1 << l for l in c.D)
def fams(cl, x):
    F = {}; ms = [v2(x - c.base) for c in cl]
    for i, j in itertools.combinations(range(len(cl)), 2):
        F[('face', i, j)] = Af(cl[i], ms[i]) + Af(cl[j], ms[j]) + (1 << (v2(cl[i].base - cl[j].base) + 2))
    for i, c in enumerate(cl):
        t = c.D[0]; F[('diag', i)] = 2 * Af(c, ms[i]) + ((1 << (t + 1)) if ms[i] != t - 1 else 2)
    return F, ms
def energies(cl, x, ms):
    E = {}
    for i, j in itertools.combinations(range(len(cl)), 2):
        E[('face', i, j)] = (1 << cl[i].beta) + (1 << cl[j].beta) + (1 << (ms[i] + 1)) + (1 << (ms[j] + 1)) + (1 << (v2(cl[i].base - cl[j].base) + 2))
    for i, c in enumerate(cl):
        E[('diag', i)] = (1 << (c.beta + 1)) + (1 << (ms[i] + 2)) + (1 << (c.D[0] + 2))
    return E
def canonical_ok(cl, x, ms):
    for i, j in itertools.combinations(range(len(cl)), 2):
        u, w = cl[i], cl[j]
        if (u.beta, u.D, ms[i]) != (w.beta, w.D, ms[j]): continue
        a = v2(u.base - w.base)
        if all(v2(c.base - u.base) < a for k, c in enumerate(cl) if k not in (i, j)) and v2(x - u.base) < a: return False
    return True
def gen_formula(rnd, r, k0, bmax):
    res = rnd.sample(range(1 << k0), r + 1); x = res[-1]; cl = []
    for v in range(r):
        s = max(v2(res[v] - z) for z in res if z != res[v]) + 1
        beta = rnd.randrange(s + 1, bmax + 1); t = rnd.randrange(s, beta)
        cl.append(Cl(res[v], beta, sorted(set([t] + [d for d in range(t + 1, beta) if rnd.random() < 0.5]))))
    if r > 1 and rnd.random() < 0.5:
        i = rnd.randrange(1, r); s = max(v2(res[i] - z) for z in res if z != res[i]) + 1; b0, D0 = cl[0].beta, cl[0].D
        if rnd.random() < 0.5 and D0[0] >= s: cl[i] = Cl(res[i], b0, D0)
        else:
            nt = D0[0] + rnd.choice([-1, 1])
            if s <= nt < b0 and nt not in D0: cl[i] = Cl(res[i], b0, sorted([nt] + D0[1:]))
    return cl, x
def weven_of(cl, x):
    pts = [p for c in cl for p in tree_pts(c.base, c.beta, c.D)] + [x]
    return None if len(set(pts)) < len(pts) else W_even(pts)
def g_kappa(kap0, m): return ((1 << (kap0 + 1)) - 1) if m == kap0 - 1 else (1 << kap0)

def classify(cl, x, F, ms, tied):
    a, b = tied
    if a[0] == 'diag' and b[0] == 'diag': return ('diag-diag',)
    if 'diag' in (a[0], b[0]):
        dg, fc = (a, b) if a[0] == 'diag' else (b, a)
        if dg[1] not in fc[1:]: return ('diag-face disjoint',)
        v = dg[1]; w = fc[2] if fc[1] == v else fc[1]; k = v2(cl[v].base - cl[w].base)
        ok = (ms[v] == ms[w] < k and ms[v] != cl[v].D[0] - 1 and ms[w] != cl[w].D[0] - 1 and cl[v].D[0] >= k + 2
              and wf(cl[w]) == wf(cl[v]) + (1 << (cl[v].D[0] + 1)) - (1 << (k + 2)))
        return ('DF', ok, v, w, k)
    sh = set(a[1:]) & set(b[1:])
    if not sh: return ('face-face disjoint',)
    v = sh.pop(); u = (set(a[1:]) - {v}).pop(); w = (set(b[1:]) - {v}).pop()
    k1, k2 = v2(cl[v].base - cl[u].base), v2(cl[v].base - cl[w].base)
    if k1 == k2: return ('T', (cl[u].beta, cl[u].D, ms[u]) == (cl[w].beta, cl[w].D, ms[w]), v, u, w, k1)
    if k1 > k2: u, w, k1, k2 = w, u, k2, k1          # u far (kappa = k1), w close (kappa' = k2)
    ok = ms[v] == ms[u] == ms[w] < k1 and wf(cl[u]) == wf(cl[w]) + (1 << (k2 + 2)) - (1 << (k1 + 2))
    return ('FF', ok, v, u, w, k1, k2)

def bound_E5(cl, x, F, ms, typ, L, kap0, mx):
    """(6): the certificate bound L + 2^(kappa+1) - 1 - e_C <= W_even - 1 and the proof's inequalities"""
    E = energies(cl, x, ms); eC = min(E.values()); Fs = [k for k, e in E.items() if e == eC]
    we = weven_of(cl, x)
    if we is None: return
    check("(6) E5: L + 2^(kappa+1) - 1 - e_C <= W_even - 1", L + (1 << (kap0 + 1)) - 1 - eC <= we - 1)
    check("(6) E5: [T] L + g_kappa - e_C <= W_even - 1", L + g_kappa(kap0, mx) - eC <= we - 1)
    if typ[0] == 'DF':
        _, _, v, w, k = typ; cv, cw = cl[v], cl[w]; pair = {('diag', v), tuple(['face'] + sorted([v, w]))}
        check("(6) E5 DF: beta_v <= beta_w", cv.beta <= cw.beta)
        Sp = sum(1 << l for l in cv.D if l > cv.D[0])
        if E[('diag', v)] == eC: check("(6) E5 DF, F* = diag(v): W_even - 1 - 2 sum' >= 3 2^t_v - 1", we - 1 - 2 * Sp >= 3 * (1 << cv.D[0]) - 1)
        fk = ('face', min(v, w), max(v, w))
        if E[fk] == eC:
            f = sum(1 << l for l in cv.D) + sum(1 << l for l in cw.D)
            check("(6) E5 DF, F* = face(v,w): W_even - 1 - f >= 2^t_v - 1", we - 1 - f >= (1 << cv.D[0]) - 1)
        corner = [kk for kk in Fs if kk[0] == 'face' and v in kk[1:] and w not in kk[1:]]
        for kk in corner:
            z = kk[1] if kk[2] == v else kk[2]; cz = cl[z]
            if cz.beta > cv.beta:
                check("(6) E5 corner, beta_z > beta_v: L - e_C <= 2^(m+1) + 2^(t_v+1) + sum'",
                      L - eC <= (1 << (ms[v] + 1)) + (1 << (cv.D[0] + 1)) + Sp)
            else:
                check("(6) E5 corner, beta_z <= beta_v: L - e_C <= w_v - 1", L - eC <= wf(cv) - 1)
            check("(6) E5 corner: L - e_C + 2^(kappa+1) < w_w <= W_even", L - eC + (1 << (k + 1)) < wf(cw) <= we)
    else:
        _, _, v, u, w, k1, k2 = typ
        for (p, q) in ((v, w), (v, u)):
            fk = ('face', min(p, q), max(p, q))
            if E[fk] == eC:
                f = sum(1 << l for l in cl[p].D) + sum(1 << l for l in cl[q].D)
                check("(6) E5 FF, F* in the pair: W_even - 1 - f >= 2^t_v - 1", we - 1 - f >= (1 << cl[v].D[0]) - 1)

def part_E3_E5(rnd, n):
    second = 0
    for it in range(n):
        k0 = rnd.choice([2, 3, 4]); r = rnd.choice([2, 3, 4]) if k0 > 2 else rnd.choice([2, 3])
        cl, x = gen_formula(rnd, r, k0, k0 + 5)
        F, ms = fams(cl, x)
        if not canonical_ok(cl, x, ms): continue
        L, tied = least(F)
        if len(tied) % 2: COUNT["(4) E3: least family attained an odd number of times"] += 1; continue
        check("(4) E3: an even tie at the least family of K^can has exactly two members", len(tied) == 2, tied)
        typ = classify(cl, x, F, ms, tied)
        check("(4) E3: the pair is T, DF or FF", typ[0] in ('T', 'DF', 'FF'), typ)
        if typ[0] == 'T':
            check("(4) E3 (T): the two partners are twins (equal A)", typ[1]); continue
        check("(4) E3 (%s): conditions of the classification" % typ[0], typ[1], typ)
        mx = ms[typ[2]]
        kap0 = typ[4] if typ[0] == 'DF' else typ[5]
        bound_E5(cl, x, F, ms, typ, L, kap0, mx)
        # one round of resolution at the predicted value: count second rounds
        rest = sorted(v for k, v in F.items() if k not in tied)
        s = L + g_kappa(kap0, mx)
        if rest and (s == rest[0] or (s > rest[0] and len(rest) > 1 and rest[0] == rest[1])): second += 1
    COUNT["(7) [T] second round needed (formula level, predicted group value)"] += second

def part_E5_corner(rnd, n):
    for it in range(n):
        kap0 = rnd.choice([1, 2, 3]); m = rnd.randrange(0, kap0)
        tv = kap0 + rnd.choice([2, 2, 3, 4]); beta = tv + rnd.choice([1, 2, 3])
        Lv = sorted(set([tv, beta] + [l for l in range(tv + 1, beta) if rnd.random() < 0.5]))
        wv = sum(1 << l for l in Lv); ww = wv + (1 << (tv + 1)) - (1 << (kap0 + 2)); Lw = [i for i in range(ww.bit_length()) if ww >> i & 1]
        if len(Lw) < 2 or min(Lw) <= kap0: continue
        kz = rnd.randrange(m + 1, tv) if rnd.random() < 0.3 else rnd.randrange(0, kap0)
        if kz == kap0: continue
        bv, bw, x = 0, 1 << kap0, 1 << m
        bz = (1 << kz) + ((rnd.randrange(2) << (kz + 1)) if kz + 1 < kap0 else 0)
        if bz in (bv, bw, x) or v2(bz - bv) != kz: continue
        tzm = max(v2(bz - b) for b in (bv, bw, x)) + 1
        bzb = rnd.randrange(tzm + 1, beta + 3); tz = rnd.randrange(tzm, bzb)
        Dz = sorted(set([tz] + [l for l in range(tz + 1, bzb) if rnd.random() < 0.5]))
        cl = [Cl(bv, Lv[-1], Lv[:-1]), Cl(bw, Lw[-1], Lw[:-1]), Cl(bz, bzb, Dz)]
        if v2(x - bv) >= tv or v2(x - bw) >= Lw[0] or v2(x - bz) >= tz: continue
        F, ms = fams(cl, x)
        if not canonical_ok(cl, x, ms): continue
        L, tied = least(F)
        if tied != [('diag', 0), ('face', 0, 1)]: continue
        typ = classify(cl, x, F, ms, tied)
        check("(4) E3 (DF), constructed: conditions of the classification", typ[0] == 'DF' and typ[1])
        E = energies(cl, x, ms); eC = min(E.values())
        if E[('face', 0, 2)] == eC and E[('diag', 0)] > eC and E[('face', 0, 1)] > eC: COUNT["(6) E5 corner cases (F* = face(z,v))"] += 1
        bound_E5(cl, x, F, ms, typ, L, typ[4], ms[0])

# ---------------- (5) E4, series ----------------
def near_twin(rnd, kind):
    while True:
        kap0 = rnd.choice([1, 2, 3]); m = rnd.randrange(0, kap0)
        lv = lambda wt_: [i for i in range(wt_.bit_length()) if wt_ >> i & 1]
        c0 = rnd.randrange(1 << m) if m else 0; x = c0 + (1 << m) * rnd.choice([1, 3, 5])
        if kind == 'DF':
            tv = kap0 + rnd.choice([2, 2, 3]); beta = tv + rnd.choice([1, 2])
            Lv = sorted(set([tv, beta] + [l for l in range(tv + 1, beta) if rnd.random() < 0.4]))
            Lw = lv(sum(1 << l for l in Lv) + (1 << (tv + 1)) - (1 << (kap0 + 2)))
            if len(Lw) < 2 or min(Lw) <= kap0: continue
            cl = [Clade(atree(rnd, c0, Lv[-1], Lv[:-1])), Clade(atree(rnd, c0 + (1 << kap0) * odd(rnd, 1), Lw[-1], Lw[:-1]))]
        else:
            kp = kap0 + rnd.choice([1, 2]); tv = kp + rnd.choice([2, 3]); beta = tv + rnd.choice([1, 2])
            Lv = sorted(set([tv, beta] + [l for l in range(tv + 1, beta) if rnd.random() < 0.4]))
            tw = kp + 1; bw_ = max(beta, tw + 2)
            Lw = sorted(set([tw, bw_] + [l for l in range(tw + 1, bw_) if rnd.random() < 0.5]))
            Lu = lv(sum(1 << l for l in Lw) + (1 << (kp + 2)) - (1 << (kap0 + 2)))
            if len(Lu) < 2 or min(Lu) <= kap0: continue
            bw = c0 + (1 << kp) * odd(rnd, 1); bu = c0 + (1 << kap0) * odd(rnd, 1)
            if v2(bu - bw) != kap0: continue
            cl = [Clade(atree(rnd, c0, Lv[-1], Lv[:-1])), Clade(atree(rnd, bw, Lw[-1], Lw[:-1])), Clade(atree(rnd, bu, Lu[-1], Lu[:-1]))]
        pts = [p for c in cl for p in c.pts] + [x]
        if len(pts) > 30 or len(set(pts)) < len(pts): continue
        if any(m_of(c, x) >= c.t() for c in cl): continue
        F = formulas(cl, x); L, tied = least(F)
        want = [('diag', 0, cl[0].t()), ('face', 0, 1)] if kind == 'DF' else [('face', 0, 1), ('face', 0, 2)]
        if tied != want or L > 1200: continue
        return cl, x, kap0, m, L, tied

def part_E4(rnd, n):
    for it in range(n):
        kind = 'DF' if it % 3 else 'FF'
        cl, x, kap0, m, L, tied = near_twin(rnd, kind)
        clf = [Cl(c.base, c.beta, c.D) for c in cl]; Ff, msf = fams(clf, x); Lf, tf = least(Ff)
        typ = classify(clf, x, Ff, msf, tf)
        check("(4) E3 (%s), constructed with series: conditions of the classification" % kind, typ[0] == kind and typ[1] and Lf == L, typ)
        S = fam_series(cl, x)
        F1, F2 = S[tied[0]], S[tied[1]]
        check("(5) E4: both tied families have order L (series)", tor(F1) == L and tor(F2) == L, (kind, L, tor(F1), tor(F2), [(c.base, c.beta, c.D) for c in cl], x))
        cert = tor(tlog(F1) ^ tlog(F2))
        check("(5) E4 (%s): ord theta log(F1/F2) = 2^(kappa+1) - 1" % kind, cert == (1 << (kap0 + 1)) - 1, (cert, kap0))
        # the base committees: the moved cherry's own chord carries the certificate
        if kind == 'DF':
            v, w = cl
            a = v.cher[0]; bprime = [c for c in v.cher if v2(c[0] - a[0]) == v.t()][0]; b = w.cher[0]
        else:
            v, w, u = cl
            a = v.cher[0]; bprime = u.cher[0]; b = w.cher[0]
        B1, B2 = V((x, *a, *bprime)), V((x, *a, *b))
        check("(5) E4: theta log of the base-committee ratio has order 2^(kappa+1) - 1", tor(tlog(B1) ^ tlog(B2)) == (1 << (kap0 + 1)) - 1)
        dep = tor(F1 ^ F2) - L
        check("(5) E4: 1 <= depth <= 2^(kappa+1) - 1", 1 <= dep <= (1 << (kap0 + 1)) - 1)
        check("(5) E4 [T]: depth = g_kappa (2^kappa, or 2^(kappa+1) - 1 with x at depth kappa - 1)", dep == g_kappa(kap0, m), (dep, kap0, m))
        COUNT["(5) E4 %s cases with x at depth kappa - 1" % kind] += (m == kap0 - 1)

# ---------------- (8) M4: affine model M ----------------
def part_M4(rnd, n):
    it = 0
    while it < n:
        kap0 = rnd.randrange(0, 3)
        shapes = []
        for _ in (0, 1):
            beta = rnd.randrange(kap0 + 3, kap0 + 6); t = rnd.randrange(kap0 + 1, beta - 1)
            shapes.append((beta, sorted(set([t] + [d for d in range(t + 1, beta) if rnd.random() < 0.5]))))
        C1 = Clade(atree(rnd, 0, *shapes[0])); C2 = Clade(atree(rnd, 1 << kap0, *shapes[1]))
        if (C1.beta, C1.D, C2.beta, C2.D) != (shapes[0][0], shapes[0][1], shapes[1][0], shapes[1][1]): continue
        cand = [z for z in range(1 << 8) if z not in C1.pts + C2.pts and m_of(C1, z) < C1.t() and m_of(C2, z) < C2.t()]
        if not cand: continue
        x = rnd.choice(cand); J = sorted(C1.pts + C2.pts + [x])
        if len(J) > 25 or len(set(J)) < len(J): continue
        cl = [C1, C2]; F = formulas(cl, x); S = fam_series(cl, x)
        for k, s in S.items():
            check("(8) M4: affine model M, %s order = formula%s" % (k[0], "" if k[0] == 'face' else (" (top)" if k[2] == cl[k[1]].t() else " (deeper, D1)")),
                  tor(s) == F[k], (k, tor(s), F[k]))
        L, tied = least(F)
        if len(tied) % 2: check("(8) M4: affine model M, ord sigma_5 = least family", tor(sigma5(J)) == L)
        it += 1

# ---------------- (9) CT+ ----------------
def mobius(r, Tset):
    kk = len(Tset); num = den = 1
    for s in range(kk + 1):
        for S in itertools.combinations(Tset, s):
            if (kk - s) % 2 == 0: num = mul(num, r[S])
            else: den = mul(den, r[S])
    return mul(num, inv(den)) ^ 1

def model_M(rnd, affine, force_oddled=False):
    """two perfect trees with recorded cube steps (affine or pure) and a lone point x; force_oddled puts x at depth t_1 - 1 with t_1 + 1 in D_1"""
    while True:
        kap0 = rnd.randrange(0, 3); trees = []
        for v in (0, 1):
            beta = rnd.randrange(kap0 + 3, kap0 + 6); t = rnd.randrange(kap0 + 1, beta - 1)
            Dl = sorted(set([t] + [d for d in range(t + 1, beta) if rnd.random() < 0.6]))
            if force_oddled and v == 0 and t + 1 < beta and t + 1 not in Dl: Dl = sorted(Dl + [t + 1])   # a level just under the top
            stp = {l: (1 << l) * (odd(rnd) if affine else 1) for l in [beta] + Dl}
            base = (0, 1 << kap0)[v]
            trees.append((base, beta, Dl, stp))
        cl = [Clade(tree_pts(b, be, Dl, stp)) for b, be, Dl, stp in trees]
        if any((c.beta, c.D) != (be, Dl) for c, (b, be, Dl, stp) in zip(cl, trees)): continue
        if len(set(cl[0].pts + cl[1].pts)) < len(cl[0].pts + cl[1].pts) or len(cl[0].pts + cl[1].pts) > 40: continue
        cand = [z for z in range(1 << 8) if z not in cl[0].pts + cl[1].pts and m_of(cl[0], z) < cl[0].t() and m_of(cl[1], z) < cl[1].t()]
        if force_oddled == 'odd-led': cand = [z for z in cand if m_of(cl[0], z) == cl[0].t() - 1]
        if force_oddled == 'tight': cand = [z for z in cand if m_of(cl[0], z) == cl[0].t() - 2]
        if cand: return cl, trees, rnd.choice(cand), kap0

def part_CT(rnd, n):
    for it in range(n):
        affine = it % 2 == 1
        cl, trees, x, kap0 = model_M(rnd, affine, force_oddled={0: 'odd-led', 2: 'tight'}.get(it % 4, False))
        ms = [m_of(c, x) for c in cl]; tt = [c.t() for c in cl]; odl = [ms[v] == tt[v] - 1 for v in (0, 1)]
        g = lambda v, l: ((1 << (l + 1)) - 1) if (l == tt[v] and odl[v]) else (1 << l)
        bits0 = [{l: rnd.randrange(2) for l in cl[v].D} for v in (0, 1)]
        def cherry(v, bits):
            b, be, Dl, stp = trees[v]; p = b + sum(stp[l] for l in Dl if bits[l]); return (p, p + stp[be])
        dirs = [(v, l) for v in (0, 1) for l in cl[v].D]
        def comm(flips):
            bb = [dict(bits0[0]), dict(bits0[1])]
            for (v, l) in flips: bb[v][l] ^= 1
            return (x, *cherry(0, bb[0]), *cherry(1, bb[1]))
        V0 = V(comm(())); r = {}
        for kk in range(4):
            for S in itertools.combinations(dirs, kk): r[S] = ratio(V(comm(S)), V0)
        for kk in (2, 3):
            for Tset in itertools.combinations(dirs, kk):
                o = tor(mobius(r, Tset)); sg = sum(g(v, l) for v, l in Tset); lmax = max(l for _, l in Tset)
                hasodl = any(l == tt[v] and odl[v] for v, l in Tset)
                if not hasodl:
                    check("(9) CT+: face cross terms, margin >= 2^(l_max), |T| = %d, %s steps" % (kk, "affine" if affine else "pure"),
                          o is None or o - sg >= (1 << lmax), (Tset, o, sg))
                else:
                    check("(9) CT at an odd-led top: margin >= 1, |T| = %d" % kk, o is None or o - sg >= 1)
                if kk == 2 and Tset[0][0] == Tset[1][0]:
                    (v1, l1), (_, l2) = Tset; L2 = (1 << l1) + (1 << l2)
                    check("(9) CT+ exact pair on one cherry: ord(M - 1) = 2(2^l_i + 2^l_j - 2^(m+1))", o == 2 * (L2 - (1 << (ms[v1] + 1))), (Tset, o, ms[v1]))
                    lo_, hi_ = sorted((l1, l2))
                    if hasodl:
                        check("(9) odd-led top: margin = 2^l_j - 2^(t+1) + 1", o - sg == (1 << hi_) - (1 << (lo_ + 1)) + 1)
                        if hi_ == lo_ + 1: COUNT["(9) odd-led top with l_j = t + 1: margin exactly 1"] += 1
                    elif lo_ == tt[v1] and ms[v1] == tt[v1] - 2:
                        check("(9) CT+ tight: margin = 2^l_max (top t in the pair, x at depth t - 2)", o - sg == (1 << hi_))
        # top-diagonal directions: two cherries of slot v straddling t_v, directions l > t_v on either cherry
        for v in (0, 1):
            deep = [l for l in cl[v].D if l > tt[v]]
            if not deep: continue
            bK = [{l: rnd.randrange(2) for l in cl[v].D} for _ in (0, 1)]; bK[0][tt[v]] = 0; bK[1][tt[v]] = 1
            dirs2 = [(cK, l) for cK in (0, 1) for l in deep]
            def dcomm(flips):
                bb = [dict(bK[0]), dict(bK[1])]
                for (cK, l) in flips: bb[cK][l] ^= 1
                return (x, *cherry(v, bb[0]), *cherry(v, bb[1]))
            V0 = V(dcomm(())); r = {}
            for kk in range(4):
                for S in itertools.combinations(dirs2, kk): r[S] = ratio(V(dcomm(S)), V0)
            for kk in (2, 3):
                for Tset in itertools.combinations(dirs2, kk):
                    o = tor(mobius(r, Tset)); sg = sum(1 << l for _, l in Tset); lmax = max(l for _, l in Tset)
                    check("(9) CT+: top-diagonal cross terms, margin >= 2^(l_max), |T| = %d" % kk, o is None or o - sg >= (1 << lmax), (Tset, o, sg))

def part_identities(rnd, n):
    for _ in range(n):
        a = rnd.randrange(0, 64); li, lj = sorted(rnd.sample(range(1, 6), 2))
        di = (1 << li) * odd(rnd); dj = (1 << lj) * odd(rnd); z = a + (1 << rnd.randrange(0, li)) * (2 * rnd.randrange(30, 60) + 1)   # a pole outside the moving ball
        Di, Dj = D(di), D(dj); DD = mul(Di, Dj); sq = H.divT(mul(DD, DD))
        check("(9) identity: y(a+di+dj) y(a) + y(a+di) y(a+dj) = (D_di D_dj)^2 / T",
              H.same(mul(y(a + di + dj), y(a)) ^ mul(y(a + di), y(a + dj)), sq))
        f = lambda e1, e2: y(a + e1 * di + e2 * dj) ^ y(z)
        d2y = y(a + di + dj) ^ y(a + di) ^ y(a + dj) ^ y(a)
        check("(9) identity: f11 f00 + f10 f01 = (D_di D_dj)^2 / T + y_z Delta^2 y (one moving point, pole z)",
              H.same(mul(f(1, 1), f(0, 0)) ^ mul(f(1, 0), f(0, 1)), sq ^ mul(y(z), d2y)))
        q = a + (1 << rnd.randrange(0, li)) * (2 * rnd.randrange(60, 90) + 1)
        h = lambda e1, e2: y(a + e1 * di) ^ y(q + e2 * dj)
        check("(9) identity: h11 h00 + h10 h01 = c_i c_j (two moving points)",
              H.same(mul(h(1, 1), h(0, 0)) ^ mul(h(1, 0), h(0, 1)), mul(y(a + di) ^ y(a), y(q + dj) ^ y(q))))
        # cherry pairing in the Moebius algebra: M_T(f_p f_(p+s)) = M_T(f_p)^2 M_(T+s)(f)
        s = (1 << rnd.randrange(lj + 1, 8)) * odd(rnd)
        fp = lambda e1, e2, es: y(a + e1 * di + e2 * dj + es * s) ^ y(z)
        def M2(fun, es):
            return ratio(mul(fun(1, 1, es), fun(0, 0, es)), mul(fun(1, 0, es), fun(0, 1, es)))
        prod_ = lambda e1, e2, es: mul(fp(e1, e2, 0), fp(e1, e2, 1))
        lhs = ratio(mul(prod_(1, 1, 0), prod_(0, 0, 0)), mul(prod_(1, 0, 0), prod_(0, 1, 0)))
        Mp = M2(fp, 0); Mps = M2(fp, 1); M3 = ratio(Mps, Mp)
        check("(9) pairing: M_T(f_p f_(p+s)) = M_T(f_p)^2 M_(T+s)(f)", H.same(lhs, mul(mul(Mp, Mp), M3)))

# ---------------- named sets ----------------
NAMED = {
    'NT1': ([(0, 5, [3]), (2, 5, [4])], 1, dict(N=9, L=100, s5=103, eC=76, We=48)),
    'NT2': ([(0, 6, [4]), (4, 6, [5])], 1, dict(N=9, L=196, s5=200, eC=148, We=96)),
    'NT3': ([(0, 6, [4]), (4, 6, [5])], 2, dict(N=9, L=200, s5=207, eC=152, We=96)),
    'FF1': ([(0, 6, [5]), (4, 6, [3, 5]), (2, 6, [4, 5])], 1, dict(N=21, L=220, s5=223, eC=140, We=112)),
    'R1': ([(13, 9, [5]), (15, 9, [2, 3, 5]), (2, 9, [6, 7]), (9, 9, [4])], 0, dict(N=33, L=1092, s5=1099, eC=1034, We=704)),
    'R2': ([(6, 7, [6]), (14, 7, [5]), (2, 7, [3, 4, 6])], 11, dict(N=25, L=388, s5=400, eC=276, We=216)),
}
def part_named():
    for name, (spec, x, want) in NAMED.items():
        cl = [Clade(tree_pts(b, be, Dl)) for b, be, Dl in spec]
        J = sorted([p for c in cl for p in c.pts] + [x])
        F = formulas(cl, x)
        L = min(v for k, v in F.items() if k[0] == 'face' or k[2] == cl[k[1]].t())
        got = dict(N=len(J), L=L, s5=tor(sigma5(J)), eC=eC_of(cl, x), We=W_even(J))
        check("(7) named sets: N, least family, ord sigma_5, e_C, W_even", got == want, (name, got))
        check("(7) named sets: the law ord sigma_5 - e_C <= W_even - 1", got['s5'] - got['eC'] <= got['We'] - 1)
        if name.startswith('NT') or name == 'FF1':
            S = fam_series(cl, x); tied = sorted(k for k, s in S.items() if tor(s) == L)
            check("(5) named near-twins: exactly two families at L", len(tied) == 2)
            grp = S[tied[0]] ^ S[tied[1]]
            check("(5) named near-twins: ord sigma_5 = ord(pair sum) = L + g_kappa", tor(grp) == got['s5'])

if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261012)
    part_E0()
    part_E1_E2(rnd)
    part_E3_E5(rnd, 60000)
    part_E5_corner(rnd, 60000)
    part_E4(rnd, 36)
    part_M4(rnd, 14)
    part_CT(rnd, 16)
    part_identities(rnd, 30)
    part_named()
    for key in sorted(COUNT): print("%-110s %7d" % (key, COUNT[key]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
