"""o026qm -- the direction twist between the Box configuration and the geometric configuration: where the odd-led extra and the
parity of N come from (note KUMMER_TRACE_POINT_FORM_20261011.md, section 27.5g).

Model as in o026qe / o026qi (imported): x = 1 + pi, T = x + 1/x, y(j) = Box_(1+4j), C_m = Box_(2m+1), D_m = x^m + x^-m, E_n = 1 + x^-n.
The Box points y_j and the geometric points x^(2j) have the same chords up to a unit twist.  All orders are T-orders (pi-order / 2).

Claims (each asserted below with counts; seed 5).
  (a) [P] Chord twist: y_a + y_z = (x^(2a) + x^(2z)) rho_(a+z), with rho_n = C_n / x^n = 1 + E_n^2 / pi.
  (b) [P] One move: moving a by delta (l = v2 delta) multiplies the chord twist by 1 + eta, eta = E_delta^2 / (pi x^n C_n), and
      ord eta = 2^l - 1/2: the tangent order minus one half.
  (c) [P] Cherry pairing: for the two points p, p + s of a cherry (v2 s = beta > l), eta + eta' has order 2^l + 2^beta - 1 (the linear terms
      pair off), while eta eta' has order 2^(l+1) - 1, which is odd.
  (d) [P] Direction twist lemma: a direction moving a cherry against r fixed points has rho_box / rho_geo = 1 + r u + higher, with
      ord u = 2^(l+1) - 1.  So the twist is visible at 2^(l+1) - 1 exactly when r is odd.  For sigma_m, r = m - 2, which is congruent to N mod 2.
  (e) [P] Jet midpoint lemma: with one fixed point x at depth l - 1, ord(rho_geo - 1) >= 2^(l+1) (the geometric 2^l digits cancel), and
      ord(rho_box - 1) = 2^(l+1) - 1 exactly.  This is the odd-led extra of Theorem 27.14, obtained directly as the paired twist eta eta'.
  (12) The geometric side is Lucas (note section 27.5g).  Exact claims are computed in F2[x] (polynomials as integers, no precision
      limit); the order at x = 1 of a 0/1 polynomial is the T-order of the corresponding x^(2a) configuration.  Families are those of
      o026ql (one lone point x, every trie of cherries).
  (12a) [P] Lucas formula, every K.  Mod 2 a Vandermonde is a permanent, so sigma_m(x^K) = sum over injections g:[0,m) -> K of
      x^(sum_i i g(i)), and ord_pi Gamma_k(K) = w(E) - e(K), with E the multiset {sum_i i g(i)} mod 2 and w(E) = min{n : #{e in E : n is a
      binary submask of e} odd} (Lucas: binom(e, n) is odd iff n is a submask of e).  For an arithmetic progression K = c + d[0, N) the
      hook-content formula (all staircase hooks are odd) gives ord Gamma_k = 2^v2(d) [sum over cells (i,j) of delta_m of 2^v2(N+j-i) - C(m,2)
      - sum_(0<=a<b<N) 2^v2(b-a)].
  (12b) [X] (Gamma-par) is false: K = {-18,-15,-9,-5,3,5,6,10,13}, k = 1 has ord Gamma_1 = -27 (odd), L = -31, theta = 1/2.  [P] The test
      for parity is Galois: for a in F2((pi)), ord a is even iff sigma(a)/a = 1 mod pi^2 (sigma: x -> 1/x, sigma(pi) = pi/x).
  (12c) [P] Geometric subset sums (F1-geo).  For a class set B (level beta, x-depth m, one step s, positions pos = a - a0, top split t):
        sum_a phi_a = x^(2x + a0) (1 + x^s) [ (1 + Q0) S1 + Q0 (S1 + S3) + R0 (1 + x^s) S2 ],  S_c = sum_a x^(c pos), R0 = x^(a0-x), Q0 = R0^2 x^s.
      With zeta = pi^(2^t) and U(zeta) = sum_a (1 + zeta)^(pos/2^t): S1 = U(zeta), S2 = U(zeta^2), S3 = U(zeta + zeta^2 + zeta^3).  Hence, with
      w = w(pos/2^t): (a) t > m + 1 or (b) t = m + 1 with w even: the geometric order is eps_c + w(B), the Box value (the odd-led direction
      unused); (c) t = m + 1 with w odd (exactly when Box uses the odd-led direction): the zeta^w and zeta^(w+1) terms of S1 + Q0 S3 cancel,
      so the geometric order is >= eps_c + w(B) + 2^t = Box + 1, with equality iff binom(o,2) + (w-1)/2 + c_(w+1) is odd (Q0 = (1 + zeta)^o,
      c_n the Lucas coefficients of U).
  (12d) [T] Geometric families (F2-geo) and split part: a refined family with no odd-led side has geometric order equal to its Box value;
      with an odd-led side it is larger; the geometric split part lies above the Box least value m*.
  (12e) [P] Double odd-led lemma: a refined family F using the odd-led direction on both sides satisfies 2F = cap_far + cap_near + 2^(kappa+3) - 4
      (the caps are the families at the two sides' top splits), so it is never least.  Hence a least family uses at most one odd-led
      direction, and L = ord sigma_5 - e(K) is odd exactly when it uses one.
  (12f) [P] Doubling of the family formula: value(2F) = 2 value(F) + u(F), u(F) = number of odd-led sides (the odd-led digit 2^(m+2) - 1
      doubles to 2^(m+3) - 1), so m*(2K) = 2 m*(K) + u(F*).  With F5 (ord sigma_5 = m* for an odd minimum, at K and 2K) this is the
      dilation law: ord sigma_5(2K) = 2 ord sigma_5(K) + (ord sigma_5(K) mod 2).  Series check.
  (12g) [T] (Gamma) in the one-lone-point model: geometric = Box order iff the least family uses no odd-led direction; else geometric > Box.
Runtime: about 50 seconds.  The prize is not proved.
"""
import os, sys, random, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026qi_dilation_every_odd_n import ser, lmul, linv, ladd, y, C, D
import o026qe_fold_halves as H
from o026qe_fold_halves import v2
COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1
def X(e): return ser(H.xpow(e))
PIi = linv((1, 1))
def E(n): return ser(1 ^ H.xpow(-n))
def o(a): return 10**9 if a is None else a[0] / 2
def same(a, b): d = ladd(a, b); return d is None or d[0] > a[0] + 1500
def V(node, pts):
    acc = (0, 1)
    for a, b in itertools.combinations(pts, 2): acc = lmul(acc, ser(node(a) ^ node(b)))
    return acc
geo = lambda j: H.xpow(2 * j)
rnd = random.Random(5)
for _ in range(200):
    a, z = rnd.sample(range(-40, 40), 2); n = a + z
    rho = lmul(ser(C(n)), linv(X(n)))
    check("(a) y_a + y_z = (x^2a + x^2z) rho_(a+z)", same(ser(y(a) ^ y(z)), lmul(ser(geo(a) ^ geo(z)), rho)))
    check("(a) rho_n = 1 + E_n^2/pi", n == 0 or same(rho, ladd((0, 1), lmul(lmul(E(n), E(n)), PIi))))
    l = rnd.randrange(1, 5); d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1)
    if n == 0 or n + d == 0: continue
    eta = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n), ser(C(n))))))
    r2 = lmul(lmul(ser(C(n + d)), linv(X(n + d))), linv(rho))
    check("(b) rho_(n+delta)/rho_n = 1 + eta", same(r2, ladd((0, 1), eta)))
    check("(b) ord eta = 2^l - 1/2", o(eta) == (1 << l) - 0.5)
for _ in range(300):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); z = p + (1 << rnd.randrange(0, beta)) * (2 * rnd.randrange(-6, 6) + 1)
    n1, n2 = p + z, p + s + z
    if 0 in (n1, n2): continue
    e1 = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n1), ser(C(n1))))))
    e2 = lmul(lmul(E(d), E(d)), linv(lmul((1, 1), lmul(X(n2), ser(C(n2))))))
    check("(c) eta + eta' has order 2^l + 2^beta - 1", o(ladd(e1, e2)) == (1 << l) + (1 << beta) - 1, (p, s, d, z))
    check("(c) eta eta' has order 2^(l+1) - 1", o(lmul(e1, e2)) == (1 << (l + 1)) - 1)
for _ in range(400):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); r = rnd.randrange(1, 6)
    Z = set()
    while len(Z) < r: Z.add(p + (1 << rnd.randrange(0, beta)) * (2 * rnd.randrange(-6, 6) + 1))
    Z = sorted(Z)
    if any(w in (p, p + s, p + d, p + d + s) for w in Z): continue
    rb = lmul(V(y, [p + d, p + d + s] + Z), linv(V(y, [p, p + s] + Z))); rg = lmul(V(geo, [p + d, p + d + s] + Z), linv(V(geo, [p, p + s] + Z)))
    tw = o(ladd(lmul(rb, linv(rg)), (0, 1))); t = (1 << (l + 1)) - 1
    check("(d) ord(rho_box/rho_geo - 1) = 2^(l+1) - 1 iff r odd", (tw == t) == (r % 2 == 1) and tw >= t, (r, tw, t))
for _ in range(300):
    beta = rnd.randrange(2, 6); l = rnd.randrange(1, beta); s = (1 << beta) * (2 * rnd.randrange(-3, 3) + 1)
    d = (1 << l) * (2 * rnd.randrange(-3, 3) + 1); p = rnd.randrange(-30, 30); x = p + (1 << (l - 1)) * (2 * rnd.randrange(-4, 4) + 1)
    rb = lmul(V(y, [p + d, p + d + s, x]), linv(V(y, [p, p + s, x]))); rg = lmul(V(geo, [p + d, p + d + s, x]), linv(V(geo, [p, p + s, x])))
    check("(e) jet midpoint: ord(rho_geo - 1) >= 2^(l+1)", o(ladd(rg, (0, 1))) >= (1 << (l + 1)))
    check("(e) jet midpoint: ord(rho_box - 1) = 2^(l+1) - 1", o(ladd(rb, (0, 1))) == (1 << (l + 1)) - 1)
# ---------------- (12) the geometric side is Lucas.  Exact F2[x] arithmetic: a Laurent polynomial is (bits, offset). ----------------
import collections as _col
def _v2(n): return (n & -n).bit_length() - 1
def _div1px(P):
    q = P; s_ = 1
    while s_ < P.bit_length():
        q ^= q << s_; s_ <<= 1
    return q & ((1 << (P.bit_length() - 1)) - 1)
def ordx1(P):
    """order of vanishing at x = 1 of a polynomial over F2 given as an integer"""
    n = 0
    while bin(P).count("1") % 2 == 0:
        if P == 0: return None
        P = _div1px(P); n += 1
    return n
def sigma_poly(K, m):
    c = min(K); Ks = [a - c for a in K]; tot = 0
    for B in itertools.combinations(Ks, m):
        P = 1
        for a, b in itertools.combinations(B, 2): P = (P << a) ^ (P << b)
        tot ^= P
    return tot
def eK(K): return sum(1 << _v2(b - a) for a, b in itertools.combinations(K, 2))
def geo_order(K, k):
    o_ = ordx1(sigma_poly(K, len(K) - 2 * k)); return None if o_ is None else o_ - eK(K)
def lucas_w(E):
    cnt = _col.Counter()
    for e in E: cnt[e] ^= 1
    S = [e for e, c in cnt.items() if c]
    if not S: return None
    n = 0
    while True:
        if sum(1 for e in S if (e & n) == n) % 2: return n
        n += 1
def lucas_order(K, k):
    m = len(K) - 2 * k; c = min(K); Ks = [a - c for a in K]
    w_ = lucas_w([sum(i * g[i] for i in range(m)) for g in itertools.permutations(Ks, m)])
    return None if w_ is None else w_ - eK(K)
def ap_order(N, k, d):
    m = N - 2 * k; cells = [(i, j) for i in range(m) for j in range(m) if i + j <= m - 2]
    return (1 << _v2(d)) * (sum(1 << _v2(N + j - i) for i, j in cells) - m * (m - 1) // 2
                            - sum(1 << _v2(b - a) for a, b in itertools.combinations(range(N), 2)))
class LP:
    """Laurent polynomial over F2: bits shifted by off (exponent e <-> bit e + off)"""
    def __init__(self, bits=0, off=0): self.b, self.o = bits, off
    @staticmethod
    def mono(e): return LP(1, -e) if e < 0 else LP(1 << e, 0)
    def __add__(self, r):
        o_ = max(self.o, r.o); return LP((self.b << (o_ - self.o)) ^ (r.b << (o_ - r.o)), o_)
    def __mul__(self, r):
        acc = 0; a, b = (self.b, r.b) if bin(self.b).count("1") <= bin(r.b).count("1") else (r.b, self.b)
        while a:
            lo = a & -a; acc ^= b << (lo.bit_length() - 1); a ^= lo
        return LP(acc, self.o + r.o)
    def ordx1(self): return ordx1(self.b)
    def iszero(self): return self.b == 0
ONEP = LP(1, 0)
def _phi(xx, a, a2): return (LP.mono(xx) + LP.mono(a)) * (LP.mono(xx) + LP.mono(a2)) * (LP.mono(a) + LP.mono(a2))
def part12(rnd):
    # (12a) Lucas formula and arithmetic progressions
    for _ in range(40):
        N = rnd.choice([3, 4, 5, 6, 7]); K = sorted(rnd.sample(range(-12, 12), N)); k = rnd.randrange(0, N // 2 + 1)
        check("(12a) [P] ord Gamma_k(K) = w(E) - e(K) (Lucas, permanent expansion)", lucas_order(K, k) == geo_order(K, k), (K, k))
    for N in range(3, 12):
        for k in range(0, N // 2 + 1):
            for d in (1, 2, 3, 4, 12):
                c0_ = rnd.randrange(-5, 5); K = [c0_ + d * i for i in range(N)]
                check("(12a) [P] arithmetic progressions: hook-content (Kummer) formula", ap_order(N, k, d) == geo_order(K, k), (N, k, d))
    # (12b) the parity counterexample
    from o026qi_dilation_every_odd_n import G, Phi, ords
    K9 = [-18, -15, -9, -5, 3, 5, 6, 10, 13]
    check("(12b) [X] (Gamma-par): ord Gamma_1 = -27 is odd at |K| = 9", geo_order(K9, 1) == -27)
    check("(12b) [X] (Gamma-par): there L = -31 and theta = 1/2 (sine-led)",
          ords(G(K9, 1)) / 2 == -31 and ords(Phi(K9, 1)) / 2 == -30.5)
    import o026ql_general_trie as QL        # (sets the engine precision to 3200 bits: imported after claims (a)-(e))
    # (12c) geometric subset sums, exactly
    done = 0
    while done < 160:
        ch, xx, J = QL.make(rnd, rnd.randrange(3, 12), rnd.choice([4, 5, 6, 7]), xtra=rnd.choice([0, 1, 2]))
        byc = _col.defaultdict(list)
        for a, a2, beta in ch: byc[(beta, _v2(xx - a))].append((a, a2))
        for (beta, m), Lc in byc.items():
            steps = {a2 - a for a, a2 in Lc}
            if len(Lc) < 2 or len(steps) != 1: continue
            s_ = steps.pop(); B = sorted(a for a, _ in Lc); a0 = B[0]; done += 1
            tot = LP()
            for a, a2 in Lc: tot = tot + _phi(xx, a, a2)
            S = {c_: LP() for c_ in (1, 2, 3)}
            for a in B:
                for c_ in (1, 2, 3): S[c_] = S[c_] + LP.mono(c_ * (a - a0))
            R0 = LP.mono(a0 - xx); v_ = LP.mono(s_); Q0 = R0 * R0 * v_
            br = (ONEP + Q0) * S[1] + Q0 * (S[1] + S[3]) + R0 * (ONEP + v_) * S[2]
            dec = LP.mono(2 * xx + a0) * (ONEP + v_) * br
            check("(12c) [P] exact decomposition of the geometric subset sum", (dec + tot).iszero())
            t_ = QL.top(B); w_ = QL.cw(B); wP = w_ >> t_; eps_ = (1 << beta) + (1 << (m + 1)); box = eps_ + QL.wf(B, m); geo = tot.ordx1()
            used = QL.wf(B, m) != w_
            if t_ > m + 1 or wP % 2 == 0:
                check("(12c) [P] cases (a), (b): odd-led unused, geometric = eps + w(B) = Box", not used and geo == eps_ + w_ and geo == box)
            else:
                check("(12c) [P] case (c): exactly when Box uses the odd-led direction", used and box == eps_ + w_ + (1 << t_) - 1)
                check("(12c) [P] case (c): geometric >= Box + 1", geo >= box + 1)
                o_ = (2 * (a0 - xx) + s_) >> (m + 1); b2 = (o_ >> 1) & 1
                P_ = [(a - a0) >> t_ for a in B]; c_w1 = sum(1 for p_ in P_ if (p_ & (wP + 1)) == wP + 1) % 2
                check("(12c) [P] case (c): geometric = Box + 1 iff binom(o,2) + (w-1)/2 + c_(w+1) is odd",
                      (geo == box + 1) == ((b2 + (wP - 1) // 2 + c_w1) % 2 == 1), (B, xx, s_))
    # (12d), (12e), (12f), (12g) on the families of random tries
    def Vp(c, sh):
        P = 1
        for a, b in itertools.combinations(sorted(c), 2): P = (P << (a - sh)) ^ (P << (b - sh))
        return P
    ser_left = 10; gam_left = {0: 14, 1: 14}
    for it in range(420):
        ch, xx, J = QL.make(rnd, rnd.randrange(3, 9), rnd.choice([4, 5, 6]), xtra=rnd.choice([0, 1, 2]))
        if len(J) > 17: continue
        fam, form, sides, E = QL.families(ch, xx); sh = min(J); closed = 0
        ch2 = [(2 * a, 2 * a2, b + 1) for a, a2, b in ch]; fam2, form2, sides2, E2 = QL.families(ch2, 2 * xx)
        lo = min(form.values()); arg = [kk for kk, v_ in form.items() if v_ == lo]
        for key, comms in fam.items():
            P = 0
            for c in comms: P ^= Vp(c, sh)
            closed ^= P; g_ = ordx1(P)
            d, pre, c0, c1 = key; B0, B1 = sides[key]
            u = sum(QL.wf(B_, c_[1]) != QL.cw(B_) for B_, c_ in ((B0, c0), (B1, c1)))
            if u == 0: check("(12d) [T] geometric family, no odd-led side: geometric = Box value", g_ == form[key])
            else: check("(12d) [T] geometric family, odd-led side: geometric > Box value", g_ is None or g_ > form[key])
            key2 = (d + 1, 2 * pre, (c0[0] + 1, c0[1] + 1), (c1[0] + 1, c1[1] + 1))
            check("(12f) [P] value(2F) = 2 value(F) + u(F)", form2.get(key2) == 2 * form[key] + u)
            if u == 2:
                caps = []
                for B_, c_ in ((B0, c0), (B1, c1)):
                    tt = QL.top(B_); ck = [kk for kk in fam if kk[0] == tt and kk[2] == c_ and kk[3] == c_ and B_[0] % (1 << tt) == kk[1]]
                    caps.append(form[ck[0]])
                check("(12e) [P] double odd-led: 2F = cap_far + cap_near + 2^(kappa+3) - 4, so F is not least",
                      2 * form[key] == caps[0] + caps[1] + (1 << (d + 3)) - 4 and form[key] > lo)
        full = sigma_poly(J, 5); split = full ^ closed
        check("(12d) [T] geometric split part above the Box least value m*", split == 0 or ordx1(split) > lo)
        if len(arg) % 2 == 0: continue
        us = [sum(QL.wf(B_, c_[1]) != QL.cw(B_) for B_, c_ in zip(sides[kk], kk[2:])) for kk in arg]
        check("(12e) [P] a least family uses at most one odd-led direction", max(us) <= 1)
        lo2 = min(form2.values())
        check("(12f) [P] m*(2K) = 2 m*(K) + u(F*)", lo2 == 2 * lo + max(us))
        if gam_left[max(us)] and len(J) <= 15:
            gam_left[max(us)] -= 1; box = QL.tor(QL.sigma5(J)); geo = ordx1(full)
            check("(12g) [T] Box ord sigma_5 = m* (odd minimum)", box == lo)
            if max(us) == 0: check("(12g) [T] (Gamma): least family odd-led-free: geometric = Box, L even", geo == box and int(box) % 2 == 0)
            else: check("(12g) [T] (Gamma): least family odd-led: geometric > Box, L odd", geo > box and int(box) % 2 == 1)
            if ser_left:
                ser_left -= 1; o2 = QL.tor(QL.sigma5([2 * j for j in J]))
                check("(12f) [P] series: ord sigma_5(2K) = 2 ord sigma_5(K) + (ord mod 2)", o2 == 2 * box + int(box) % 2)
part12(random.Random(12))

for k in sorted(COUNT): print("%5d  %s" % (COUNT[k], k))
print("all claims asserted.  The prize is not proved.")
