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
Runtime: about 30 seconds.  The prize is not proved.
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
for k in sorted(COUNT): print("%5d  %s" % (COUNT[k], k))
print("all claims asserted.  The prize is not proved.")
