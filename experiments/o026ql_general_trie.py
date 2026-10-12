"""o026ql -- one lone point, every trie: the uniform law at family level (note KUMMER_TRACE_POINT_FORM_20261011.md, 27.5f, Theorem 27.16).

Model and engine as in o026qk (imported; precision P = 3200 bits): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j); all orders are T-orders.
Configuration: J = {x} + k cherries (N = 2k + 1), the cherries' trie arbitrary.  A cherry a = {p_a, p_a + s_a} has level beta_a = v2 s_a and
x-depth m_a = v2(x - p_a); its class is c = (beta, m) and eps_c = 2^beta + 2^(m+1) is the order of phi_a = V(x, p_a, p_a + s_a).  Every closed
committee is x plus two cherries.  The refined family F(N, c0, c1) sums the committees whose two cherries meet at the trie node N (level d),
taking class c0 on N's side 0 and class c1 on side 1; B0, B1 are those cherries' base positions.  Weighted code weight of a class-c set B:
w_c(B) = min{ sum_(b in J) f_b : #{a in B : bits(a - min B) contain J} odd }, f_b = 2^b except f_(m+1) = 2^(m+2) - 1 (the odd-led direction);
with all f_b = 2^b it is the plain code weight w(B) = ord_t sum_a (1+t)^a.  e_C = least committee energy; W_even = the tree recursion
E_v = E_L + E_R + {2^d} + {omega + 2^d : omega in E_L & E_R}.  m* = least refined family value.

Claims (each asserted below with counts).
  (1) [P] F1, subset sums.  For a class-c set B: ord sum_(a in B) phi_a = eps_c + w_c(B).  Proof: write a - min B in binary, so the sum is
      sum_J c_J nu_J over the cube of bits (nu_J the additive Moebius coefficient); ord nu_J = sum_J f_b by DO and CT (Theorem 27.14, G3; M4 for
      affine and virtual directions); distinct J give distinct sums (the odd-led f is the only odd one).  Series, random subsets.
  (2) [P] F2, families.  ord F(N, c0, c1) = eps_c0 + eps_c1 + 2^(d+2) + w_c0(B0) + w_c1(B1): the pole form gives (subset sum) x (subset sum)
      x chord^4; the second-moment corrections sit >= 3*2^(min J) >= 6*2^d higher for every J of odd count, the pair near-square corrections and
      the cross terms higher (CT), and the minimal J pair is unique.  Series, every refined family of random tries.
  (3) [P] F3, digit lemma.  For a class-c set B with top split t: w(B) has its bits in [t, beta), so w(B) < 2^beta, and W_even >= 2^beta + w(B)
      (the points of B form the sumset B + {0, s}).  The odd-led direction enters w_c(B) only if t = m + 1 and the two halves at t have equal
      code weight omega (the cap term omega in E_L & E_R of the recursion); then w(B) = omega + 2^t, w_c(B) = omega + 2^(t+1) - 1 and
      w(B) + 2^t <= 2^beta.  Formula sweep.
  (4) [P] F4, the uniform bound m* - e_C <= W_even - 1.  Let F* be the least-energy refined family, with sides B0, B1 of classes c0, c1.
      (a) F* off x's path: no odd-led direction inside its sides, and value - e_C = w(B0) + w(B1) <= max_i (2^beta_i + w(B_i)) - 1.
      (b) F* on x's path, at most one side odd-led-used: the used side has w_c <= 2^beta - 1; the same bound.
      (c) both used: the far side (x-depth = kappa, top at kappa + 1) and the near side (m = t - 1).  If beta_far <= beta_near the cap (the
          refined family at the far side's top, value 2 eps + 2^(kappa+3) + 2 omega) is <= e_C + 2^beta_far + w_far - 1; otherwise the face is.
      This is Theorem 27.14's case proof with sum D -> w(B) and sum_(l>t) 2^l -> omega.  Formula level, seeded sample.
  (5) [T] F5.  If m* is attained an odd number of times, ord sigma_5 = m* (this uses G2 for general tries, [T] here), and the split part
      sigma_5 - (closed families) lies above m*.  Series.
  (6) [T] / [P] F6.  [T] An even tie at m* is a nested pair (an outer node at level kappa and a node inside one of its sides), x above both, and
      the inner family carries the near side's class (case S): a near-twin.  [P] In case S the far side's cherries have beta >= kappa + 2
      (beta = kappa + 1 makes the far side one cherry and forces bit kappa+1 into w(B_near); then the tie equation fails outright when the
      inner family has one class, and otherwise contradicts the minimality of the face between the far side and the inner family's other
      class), and bit kappa+1 of w(B_far) + w(B_near) is even (the tie mod 2^(kappa+2)).
      So the terms of order 2^(kappa+1) - 1 in theta log(F_out/F_in) are: the moved cherry's own chord, once; no partner term (the cherry steps
      agree mod 2^(kappa+2)); an even number of direction units: ord theta log(F_out/F_in) = 2^(kappa+1) - 1 exactly [P given case S and CT+].
      [P] If F* is the outer family the slack against max(2^beta + w) - 1 is >= 2^(kappa+1) - 1; if it is the inner one, >= 2^(kappa+2) - 1;
      if F* lies outside the pair, (4) gives a family R <= e_C + W_even - 1, which bounds the resolved minimum unless R is a member of the pair
      (a cap; [T] only).
      Series on small ties: certificate 2^(kappa+1) - 1, depth = g_kappa (2^kappa, or 2^(kappa+1) - 1 with x at depth kappa - 1),
      ord sigma_5 = m* + depth when the pair resolves below every other family, and the law; formula level: L + 2^(kappa+1) - 1 - e_C <= W_even - 1.
Named sets (asserted; cherries as (base, partner)):
  NT9 = {1,11,33,38,43,49,51,81,83}, x = 38, cherries (1,33), (11,43), (49,81), (51,83), one class (5, 0): a nested near-twin at nine points
        (the outer node at kappa = 1 and the node at level 3 inside it), x at depth 0 = kappa - 1: m* = 100, ord sigma_5 = 103 = m* + 3,
        e_C = 76, W_even = 48.
  RES13 = {2,3,4,7,8,9,11,14,15,16,26,28,38}, x = 9, cherries (2,26), (3,11), (4,28), (7,15), (8,16), (14,38): F* is the root face, both sides
        odd-led-used, value 40 > e_C + W_even - 1 = 39; the least families (three, at levels 1 and 2) rescue it: e_C = 26, W_even = 14, m* = 36,
        ord sigma_5 = 36.
  LS9 = {0,5,9,10,17,18,29,30,38}, x = 0, cherries (5,29), (9,17), (10,18), (30,38): the least slack (2) of the sweep: e_C = 26, W_even = 13,
        m* = 36, ord sigma_5 = 36.
Counts (seeds 20261012 and 20261013): F1 122 series subset sums (38 using the odd-led direction); F2 80 random tries, 792 refined families by
series (F* odd-led-used on 0/1/2 sides: 44/34/2); F3 4,000 tries (6,824 class sets, 2,318 using the odd-led direction); F4 20,000 tries
(F* off x's path 4,552; on it with <= 1 side used 15,276, one used 3,576; both used 245: cap 196, face 49; F* alone over the bound 10;
least slack 2); F5 80 series; F6 40,000 tries with 38 even ties, all nested 2-way with x above, 10 by series (1 second round); 3 named sets.
Runtime: about 70 seconds.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import o026qk_even_ties as K
from o026qk_even_ties import mul, inv, y, v2, theta, V, tor, ordp, tlog, sigma5, W_even, energy

COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1

# ---------------- code weights ----------------
def wf(B, m=None):
    """weighted code weight (f_(m+1) = 2^(m+2) - 1); m = None gives the plain code weight"""
    c = min(B); P = 0
    for a in B:
        d = a - c; poly = 1; b = 0
        while d:
            if d & 1:
                f = ((1 << (b + 1)) - 1) if (m is not None and b == m + 1) else (1 << b)
                poly ^= poly << f
            d >>= 1; b += 1
        P ^= poly
    return v2(P) if P else None
def cw(B): return wf(B, None)
def top(B): return min(v2(a - b) for a, b in itertools.combinations(B, 2)) if len(B) > 1 else None

# ---------------- tries ----------------
def make(rnd, k, M, xtra=2):
    while True:
        bases = rnd.sample(range(1 << M), k + 1); x = bases.pop(); ch = []
        for a in bases:
            mx = max(v2(a - z) for z in bases + [x] if z != a)
            beta = mx + 1 + rnd.randrange(xtra + 1); ch.append((a, a + (1 << beta) * rnd.choice([1, 1, 3]), beta))
        pts = [p for c in ch for p in c[:2]] + [x]
        if len(set(pts)) < len(pts): continue
        if all(not any(v2(p - a) >= v2(a2 - a) for p in pts if p not in (a, a2)) for a, a2, _ in ch): return ch, x, sorted(pts)

def cherries_of(J, x):
    ch = []
    for p in J:
        if p == x: continue
        q = max((z for z in J if z != p), key=lambda z: v2(z - p))
        if p < q and max(v2(z - q) for z in J if z != q) == v2(p - q) and \
           all(v2(z - p) < v2(q - p) for z in J if z not in (p, q)): ch.append((p, q, v2(q - p)))
    assert 2 * len(ch) + 1 == len(J), "every point but x lies in a cherry"
    return ch

def families(ch, x):
    fam = collections.defaultdict(list); cls = {a: (beta, v2(x - a)) for a, a2, beta in ch}
    for (a, a2, ba), (b, b2, bb) in itertools.combinations(ch, 2):
        d = v2(a - b); pre = a % (1 << d)
        (p0, q0), (p1, q1) = ((a, a2), (b, b2)) if not (a >> d) & 1 else ((b, b2), (a, a2))
        fam[(d, pre, cls[p0], cls[p1])].append((x, p0, q0, p1, q1))
    form = {}; sides = {}
    for key, comms in fam.items():
        d, pre, c0, c1 = key
        B0 = sorted({c[1] for c in comms}); B1 = sorted({c[3] for c in comms}); sides[key] = (B0, B1)
        eps = lambda c: (1 << c[0]) + (1 << (c[1] + 1))
        form[key] = eps(c0) + eps(c1) + (1 << (d + 2)) + wf(B0, c0[1]) + wf(B1, c1[1])
    E = {key: energy(comms[0]) for key, comms in fam.items()}
    for key, comms in fam.items(): assert all(energy(c) == E[key] for c in comms), "one energy per refined family"
    return fam, form, sides, E

def fam_series(fam):
    S = {}
    for key, comms in fam.items():
        s = 0
        for c in comms: s ^= V(c)
        S[key] = s
    return S

def on_xpath(key, x): return (x % (1 << key[0])) == key[1]
def anc(k1, k2):
    (d1, p1), (d2, p2) = k1[:2], k2[:2]
    if d1 == d2: return 'same node' if p1 == p2 else 'disjoint'
    if d1 > d2: (d1, p1), (d2, p2) = (d2, p2), (d1, p1)
    return 'nested' if p2 % (1 << d1) == p1 else 'disjoint'

# ---------------- (1) F1 ----------------
def part_F1(rnd, n):
    done = 0
    while done < n:
        ch, x, J = make(rnd, rnd.randrange(4, 12), rnd.choice([5, 6, 7]), xtra=rnd.choice([0, 1]))
        byc = collections.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, v2(x - a))].append((a, a2))
        for c, L in byc.items():
            if len(L) < 2: continue
            for r_ in range(2, min(len(L), 6) + 1):
                sub = rnd.sample(L, r_); B = sorted(a for a, _ in sub)
                s = 0
                for a, a2 in sub: s ^= V((x, a, a2))
                eps = (1 << c[0]) + (1 << (c[1] + 1)); w_ = wf(B, c[1])
                check("(1) F1: ord sum phi_a = eps_c + w_c(B) (series)", tor(s) == eps + w_, (B, c, tor(s), eps, w_))
                if w_ != cw(B): COUNT["(1) F1: of which the odd-led direction is used"] += 1
                done += 1

# ---------------- (2), (5) F2, F5 series ----------------
def part_F2_F5(rnd, n, bias):
    done = 0
    while done < n:
        ch, x, J = make(rnd, rnd.randrange(3, 10), rnd.choice([4, 5, 6]), xtra=rnd.choice([0, 1]))
        if len(J) > 21: continue
        fam, form, sides, E = families(ch, x)
        if max(form.values()) > 1100: continue
        eC = min(E.values()); Fs = [kk for kk, e in E.items() if e == eC][0]
        used = sum(wf(B, c[1]) != cw(B) for B, c in zip(sides[Fs], Fs[2:]))
        if bias and used == 0 and rnd.random() < 0.7: continue
        done += 1
        S = fam_series(fam); closed = 0
        for key, s in S.items():
            closed ^= s
            check("(2) F2: refined family order = eps_c0 + eps_c1 + 2^(d+2) + w_c0(B0) + w_c1(B1) (series)", tor(s) == form[key], (J, x, key))
        lo = min(form.values()); cnt = sum(1 for v in form.values() if v == lo)
        s5 = sigma5(J); split = s5 ^ closed
        check("(5) [T] F5: the split part lies above m*", split == 0 or tor(split) > lo)
        if cnt % 2: check("(5) [T] F5: ord sigma_5 = m* when the minimum count is odd", tor(s5) == lo)
        check("(4) m* - e_C <= W_even - 1 (series sample)", lo - eC <= W_even(J) - 1)
        COUNT["(2) F2: configurations with F* odd-led-used on %d side(s)" % used] += 1

# ---------------- (3) F3 ----------------
def part_F3(rnd, n):
    for it in range(n):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        byc = collections.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, v2(x - a))].append((a, a2))
        for c, L in byc.items():
            if len(L) < 2: continue
            B = sorted(a for a, _ in L); beta, m = c; t = top(B); w_ = cw(B); wc = wf(B, m)
            check("(3) F3: w(B) has its bits in [t, beta)", w_ >> t << t == w_ and w_ < (1 << beta))
            pts = [p for pr in L for p in pr]
            check("(3) F3: W_even(points of B) >= 2^beta + w(B)", W_even(sorted(pts)) >= (1 << beta) + w_)
            if wc != w_:
                h0 = [a for a in B if not (a >> t) & 1]; h1 = [a for a in B if (a >> t) & 1]
                om = cw(h0)
                check("(3) F3: used => t = m + 1 and the halves have equal weight omega", t == m + 1 and om == cw(h1))
                check("(3) F3: used => w = omega + 2^t, w_c = omega + 2^(t+1) - 1, w + 2^t <= 2^beta",
                      w_ == om + (1 << t) and wc == om + (1 << (t + 1)) - 1 and w_ + (1 << t) <= (1 << beta))

# ---------------- (4) F4 ----------------
def part_F4(rnd, n):
    least = 10 ** 9
    for it in range(n):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        eC = min(E.values()); we = W_even(J); lo = min(form.values())
        check("(4) F4: m* - e_C <= W_even - 1", lo - eC <= we - 1, (J, x)); least = min(least, we - 1 - (lo - eC))
        for key in [kk for kk, e in E.items() if e == eC]:
            d, pre, c0, c1 = key; B0, B1 = sides[key]; val = form[key] - eC
            sd = [dict(B=B, c=c, w=cw(B), used=wf(B, c[1]) != cw(B), cap=(1 << c[0]) + cw(B)) for B, c in ((B0, c0), (B1, c1))]
            mx = max(s_['cap'] for s_ in sd); nu = sum(s_['used'] for s_ in sd)
            if not on_xpath(key, x):
                check("(4) F4(a): F* off x's path has no odd-led side", nu == 0)
                check("(4) F4(a): value - e_C <= max(2^beta + w) - 1", val <= mx - 1)
            elif nu <= 1:
                check("(4) F4(b): F* on x's path, <= 1 side used: value - e_C <= max(2^beta + w) - 1", val <= mx - 1)
                COUNT["(4) F4(b): of which one side used"] += nu
            else:
                far = [s_ for s_ in sd if s_['c'][1] == d][0]; near = [s_ for s_ in sd if s_['c'][1] != d][0]
                tf = top(far['B'])
                check("(4) F4(c): both used => far top = kappa + 1, near m = t - 1", tf == d + 1 and near['c'][1] == top(near['B']) - 1)
                if val > we - 1: COUNT["(4) F4(c): F* alone exceeds e_C + W_even - 1 (rescued)"] += 1
                if far['c'][0] <= near['c'][0]:
                    capk = [kk for kk in fam if kk[0] == tf and kk[2] == far['c'] and kk[3] == far['c'] and far['B'][0] % (1 << tf) == kk[1]]
                    check("(4) F4(c): beta_far <= beta_near: cap - e_C <= 2^beta_far + w_far - 1", len(capk) == 1 and form[capk[0]] - eC <= far['cap'] - 1)
                else:
                    check("(4) F4(c): beta_far > beta_near: face - e_C <= 2^beta_far + w_far - 1", val <= far['cap'] - 1)
    COUNT["(4) F4: least slack of the sweep (value)"] = least

# ---------------- (6) F6 ----------------
def part_F6(rnd, n_formula, n_series):
    series_done = 0
    for it in range(n_formula):
        ch, x, J = make(rnd, rnd.randrange(3, 13), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        fam, form, sides, E = families(ch, x)
        lo = min(form.values()); tied = sorted(kk for kk, v in form.items() if v == lo)
        if len(tied) % 2: continue
        check("(6) [T] F6: an even tie at m* has two members, nested, x above both",
              len(tied) == 2 and anc(*tied) == 'nested' and not any(on_xpath(kk, x) for kk in tied), (J, x, tied))
        kap0 = min(kk[0] for kk in tied); outer = [kk for kk in tied if kk[0] == kap0][0]; m = v2(x - outer[1])
        g = ((1 << (kap0 + 1)) - 1) if m == kap0 - 1 else (1 << kap0)
        eC = min(E.values()); we = W_even(J)
        check("(6) [T] F6: L + 2^(kappa+1) - 1 - e_C <= W_even - 1 (formula level)", lo + (1 << (kap0 + 1)) - 1 - eC <= we - 1)
        inn = [kk for kk in tied if kk != outer][0]; side = (inn[1] >> kap0) & 1
        cfar, cnear = (outer[2], outer[3]) if side == 1 else (outer[3], outer[2])
        Bfar, Bnear = (sides[outer][0], sides[outer][1]) if side == 1 else (sides[outer][1], sides[outer][0])
        check("(6) [T] F6: case S (the inner family carries the near side's class)", cnear in inn[2:])
        check("(6) [P] F6, case S: beta_far >= kappa + 2", cfar[0] >= kap0 + 2)
        check("(6) [P] F6: bit kappa+1 of w(B_far) + w(B_near) is even (the tie equation mod 2^(kappa+2))",
              ((cw(Bfar) >> (kap0 + 1)) + (cw(Bnear) >> (kap0 + 1))) % 2 == 0)
        if outer in [kk for kk, e in E.items() if e == eC]:
            check("(6) [P] F6, F* = outer family: slack >= 2^(kappa+1) - 1 against max(2^beta + w) - 1",
                  lo - eC + (1 << (kap0 + 1)) - 1 <= max((1 << cfar[0]) + cw(Bfar), (1 << cnear[0]) + cw(Bnear)) - 1)
        if series_done < n_series and len(J) <= 23 and lo < 1000:
            series_done += 1
            S = fam_series({kk: fam[kk] for kk in tied}); F1, F2 = S[tied[0]], S[tied[1]]
            dep = tor(F1 ^ F2) - lo
            check("(6) [T] F6: ord theta log(F_out/F_in) = 2^(kappa+1) - 1 (series)", tor(tlog(F1) ^ tlog(F2)) == (1 << (kap0 + 1)) - 1)
            check("(6) [T] F6: depth = g_kappa (series)", dep == g, (J, x, dep, g))
            o5 = tor(sigma5(J)); V2 = min(v for kk, v in form.items() if kk not in tied)
            check("(6) [T] F6: the law ord sigma_5 - e_C <= W_even - 1", o5 - eC <= we - 1)
            if lo + dep < V2: check("(6) [T] F6: ord sigma_5 = m* + depth (pair resolved below every other family)", o5 == lo + dep)
            else: COUNT["(6) [T] F6: second round (the resolved pair meets another family)"] += 1
            COUNT["(6) F6: series ties with x at depth kappa - 1"] += (m == kap0 - 1)

# ---------------- named sets ----------------
NAMED = {
    'NT9': ([1, 11, 33, 38, 43, 49, 51, 81, 83], 38, dict(mstar=100, s5=103, eC=76, We=48)),
    'RES13': ([2, 3, 4, 7, 8, 9, 11, 14, 15, 16, 26, 28, 38], 9, dict(mstar=36, s5=36, eC=26, We=14)),
    'LS9': ([0, 5, 9, 10, 17, 18, 29, 30, 38], 0, dict(mstar=36, s5=36, eC=26, We=13)),
}
def part_named():
    for name, (J, x, want) in NAMED.items():
        ch = cherries_of(J, x); fam, form, sides, E = families(ch, x)
        eC = min(E.values()); lo = min(form.values())
        got = dict(mstar=lo, s5=tor(sigma5(J)), eC=eC, We=W_even(J))
        check("(7) named sets: m*, ord sigma_5, e_C, W_even", got == want, (name, got))
        check("(7) named sets: the law", got['s5'] - got['eC'] <= got['We'] - 1)
        Fs = [kk for kk, e in E.items() if e == eC][0]
        if name == 'RES13':
            check("(7) RES13: F* is a face with both sides used, exceeding e_C + W_even - 1 alone",
                  on_xpath(Fs, x) and all(wf(B, c[1]) != cw(B) for B, c in zip(sides[Fs], Fs[2:])) and form[Fs] - eC > got['We'] - 1)
            check("(7) RES13: value(F*) = 40", form[Fs] == 40)
        if name == 'NT9':
            tied = sorted(kk for kk, v in form.items() if v == lo)
            check("(7) NT9: a nested two-way tie at m*", len(tied) == 2 and anc(*tied) == 'nested')
        if name == 'LS9': check("(7) LS9: slack 2", got['We'] - 1 - (lo - eC) == 2)

if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261012)
    part_F1(rnd, 120)
    part_F2_F5(rnd, 40, bias=False)
    part_F2_F5(rnd, 40, bias=True)
    part_F3(rnd, 4000)
    part_F4(rnd, 20000)
    part_F6(random.Random(20261013), 40000, 10)
    part_named()
    for key in sorted(COUNT): print("%-110s %7d" % (key, COUNT[key]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
