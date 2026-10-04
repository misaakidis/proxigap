import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ONE = [1] + [0] * (n - 1); ZERO = [0] * n
I = mono(32)                                   # i = t^32
def Q(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n)
    a = ZERO; b = ZERO
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    return add(mul(e[1], a), b), add(mul(e[3], a), mul(e[2], b)), e
# (1) e_4(square) = P i (t^-4 - t^4)
ok = True
for bits in itertools.product((0, 1), repeat=4):
    ks = [k + 64 * b for k, b in zip([1, 17, 33, 49], bits)]
    e4 = esym([add(mono(k), mono(-k)) for k in ks], mul, add, n)[4]
    P = (-1) ** sum(bits); pred = scal(mul(I, add(mono(-4), mono(4), -1)), P)
    ok &= (e4 == pred)
print("(1) e_4(square) = P * i * (t^-4 - t^4) for all 16 sign patterns:", ok)
# (2) prod_j (Y^2 - s_j^2) = V_8(Y) - (t^8 + t^-8): compare coefficients of the quartic in Z = Y^2
ys = [add(mono(k), mono(-k)) for k in [1, 17, 33, 49]]; sq = [mul(y, y) for y in ys]; E = esym(sq, mul, add, n)
# V_8(Y) = Y^8 - 8Y^6 + 20Y^4 - 16Y^2 + 2  (v^8 + v^-8 in Y = v + 1/v)
coef = {4: ONE, 3: scal(ONE, -8), 2: scal(ONE, 20), 1: scal(ONE, -16), 0: add(scal(ONE, 2), add(mono(8), mono(-8)), -1)}
ok2 = all(coef[4 - k] == scal(E[k], (-1) ** k) for k in range(5))
print("(2) prod (Y^2 - s_j^2) = V_8(Y) - (t^8 + t^-8):", ok2)
# (3) mod-4 linearisation of the ratio r = Q2/Q1 in the sheet bits, and the parity law as a flip-derivative law
fold = [1, 17, 33, 49, 5, 37, 9]
def lift(bits): return [k + 64 * b for k, b in zip(fold, bits)]
Q1, Q2, _ = Q(lift((0,) * 7)); vQ1 = val(Q1)
def vratio_comb(terms):   # terms: list of (coef, Q1x, Q2x); returns v(sum coef * Q2x/Q1x)
    # common denominator: product of all Q1x
    num = ZERO; den = ONE
    for c, q1, q2 in terms: den = mul(den, q1)
    for c, q1, q2 in terms:
        other = ONE
        for c2, q1b, q2b in terms:
            if q1b is not q1: other = mul(other, q1b)
        num = add(num, scal(mul(q2, other), c))
    return val(num) - val(den) if any(num) else None
singles = {}
for i in range(7):
    bits = [0] * 7; bits[i] = 1; singles[i] = Q(lift(bits))[:2]
# second-order terms r(e_i+e_j) - r(e_i) - r(e_j) + r should vanish to depth ~ 4/Q1  (128 - 54 = 74)
for (i, j) in [(0, 1), (0, 4), (4, 6), (1, 2)]:
    bits = [0] * 7; bits[i] = 1; bits[j] = 1; q1ij, q2ij = Q(lift(bits))[:2]
    v2 = vratio_comb([(1, q1ij, q2ij), (-1, singles[i][0], singles[i][1]), (-1, singles[j][0], singles[j][1]), (1, Q1, Q2)])
    print(f"(3a) second difference of r for flips {fold[i]},{fold[j]}: v = {v2}   (linear to depth 4/Q1 ~ {128 - vQ1})")
# sum rule: sum_i (r(e_i) - r) = 2 * sum_i D_i r ~ 4 r
terms = [(1, singles[i][0], singles[i][1]) for i in range(7)] + [(-7 - 4, Q1, Q2)]
print("(3b) v( sum_i (r(e_i) - r) - 4 r ) =", vratio_comb(terms), "  (expected >= ~74 from Euler: sum_i D_i r = 2r + O(4/Q1))")
# (3c) the K2-component modulo 2 of each flip: v(r(e_i)^+) and v(r(e_i)^+ - r^+)
def plus_num(q1, q2): return add(mul(q2, tau(q1)), mul(tau(q2), q1))     # = 2 Q1 tauQ1 * (Q2/Q1)^+
rp = plus_num(Q1, Q2); vrp = val(rp) - 64 - 2 * vQ1
print("     v(r^+) base =", vrp)
for i in range(7):
    q1, q2 = singles[i]; rpi = plus_num(q1, q2); v_rpi = val(rpi) - 64 - 2 * val(q1)
    # r(e_i)^+ - r^+ : common denominator Q1 tQ1 q1 tq1
    diff = add(mul(rpi, mul(Q1, tau(Q1))), mul(rp, mul(q1, tau(q1))), -1)
    vd = val(diff) - 64 - 2 * val(q1) - 2 * vQ1 if any(diff) else None
    print(f"(3c) flip {fold[i]:3d}: v(r(e_i)^+) = {v_rpi:4d}   v(r(e_i)^+ - r^+) = {vd}")
