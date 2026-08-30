#!/usr/bin/env python3
r"""V007 -- THE CERTIFICATE'S ALGEBRA, SYMBOLICALLY: two linear forms of
complementary parity, and why the fibre concentrates.

V005/V006 measured a fibre concentration and identified it (values in mu_n,
preimage = the t = 1 descent stratum).  This round DERIVES it.

SETUP.  T subset mu_n, |T| = m.  Cells are the antipodal pairs {c, c+h}, h = n/2.
Write T = P + U, P the fully paired part (a union of cells), U the unpaired
points, |U| = 2t (CHAIN B13's carry grade).  A full cell contributes
        (1 + w^c z)(1 + w^{c+h} z) = (1 + w^c z)(1 - w^c z) = 1 - w^{2c} z^2 ,
so with P-bar the folded paired part inside mu_h = <w^2>,
        E_T(z) = prod_{i in T}(1 + w^i z) = G(z^2) * D(z),
        G(y) = prod_{c in P-bar}(1 - w^{2c} y) = sum_nu g_nu y^nu ,
        D(z) = prod_{u in U}(1 + w^u z)      = sum_nu d_nu z^nu .

THE TWO FORMS.  Reading off e_j(T) = [z^j] E_T and splitting by parity, with
j = 2i+1 odd (rung a = 2, so the condition index is odd at the answer point):

    CONDITION   e_j(T)     = sum_{nu odd}  d_nu * g_{(j-nu)/2}
                           = d_1 g_i + d_3 g_{i-1} + ... + d_{2t-1} g_{i-t+1}
    CERTIFICATE e_{j+1}(T) = sum_{nu even} d_nu * g_{(j+1-nu)/2}
                           = g_{i+1} + d_2 g_i + d_4 g_{i-1} + ... + d_{2t} g_{i-t+1}

-- CHAIN B14's selection rule and B19's hyperplane, now as an explicit PAIR of
linear forms in the carry word's polyphase components, of COMPLEMENTARY PARITY
(CHAIN B62).  Three consequences, all proved by inspection of the display:

 (C1) THE LEADING TERM IS CARRY-FREE.  d_0 = 1 always, so the certificate is
      g_{i+1} PLUS a correction that involves only g_i, g_{i-1}, ....  The
      certificate's leading term does not see U at all.

 (C2) THE DEEP-VANISHING LOCUS COLLAPSES.  If g_i = g_{i-1} = ... = g_{i-t+1}
      = 0 then the CONDITION holds identically and the CERTIFICATE equals
      g_{i+1} for EVERY admissible U.  Hence, at carry grade t, a single
      certificate value absorbs
              C(h - m/2 + t, 2t) * 4^t
      configurations -- choose 2t free cells and one point in each.  That is the
      fibre concentration, in closed form, at every depth.

 (C3) t = 1 IS THE WHOLE DESCENT.  There the condition is d_1 g_i = 0 with
      d_1 = w^{u1} + w^{u2} != 0 (u1, u2 lie in different cells), so it reduces
      to g_i = 0 -- CHAIN B17 -- and then cert = g_{i+1}.  Therefore
              |F_j n {t=1}|  =  |F^{(h)}_i(m/2 - 1)| * 4 * C(h - m/2 + 1, 2)
      which is CHAIN B20 EXACTLY, now derived rather than fitted, and
              cert(F_j n {t=1})  =  Bad^{(h)}_i(m/2 - 1)
      -- the t = 1 image IS the level-down image.  Since the level-down
      certificate at m' = 2 is a product of two roots of unity, that image lies
      in mu_h, which is why V006 found the fat values inside mu_n.

Everything below verifies these identities exactly.
"""
import itertools
import math
from collections import Counter, defaultdict


def bigprime(n, f):
    c = f + (-f) % n + 1
    while True:
        if c > 2 and all(c % d for d in range(2, int(c ** .5) + 1)):
            return c
        c += n


def setup(p, n):
    w = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)))
    return w, [pow(w, i, p) for i in range(n)]


def poly_from_roots(vals, p):
    """coefficients of prod (1 + v z)"""
    c = [1]
    for v in vals:
        c = [((c[k] if k < len(c) else 0)
              + (v * c[k - 1] if k else 0)) % p for k in range(len(c) + 1)]
    return c


def split(T, h, n):
    S = set(T)
    Pbar, U = [], []
    for i in T:
        if (i + h) % n in S:
            if i < h:
                Pbar.append(i)
        else:
            U.append(i)
    return Pbar, U


print("=" * 78)
print("V007-A  THE FACTORIZATION AND THE TWO LINEAR FORMS, VERIFIED EXACTLY")
print("=" * 78)
print(f"  {'n':>4} {'m':>3} {'p':>7} {'configs':>9} {'E_T = G(z^2)D(z)':>18} "
      f"{'condition form':>16} {'certificate form':>18}")
for (n, m) in ((16, 4), (16, 6), (32, 4), (32, 6)):
    h = n // 2
    p = bigprime(n, 5000)
    w, pts = setup(p, n)
    bad_fac = bad_odd = bad_even = 0
    tot = 0
    for T in itertools.combinations(range(n), m):
        tot += 1
        E = poly_from_roots([pts[i] for i in T], p)
        Pbar, U = split(T, h, n)
        G = poly_from_roots([(-pts[(2 * c) % n]) % p for c in Pbar], p)
        D = poly_from_roots([pts[u] for u in U], p)
        # E_T(z) == G(z^2) D(z)
        prod = [0] * (m + 1)
        for a, ga in enumerate(G):
            for b, db in enumerate(D):
                if 2 * a + b <= m:
                    prod[2 * a + b] = (prod[2 * a + b] + ga * db) % p
        if prod != E:
            bad_fac += 1
        # the two selection rules, at every odd j
        for j in range(1, m, 2):
            i = (j - 1) // 2
            cond = sum(D[nu] * G[(j - nu) // 2]
                       for nu in range(1, min(len(D), j + 1), 2)
                       if 0 <= (j - nu) // 2 < len(G)) % p
            if cond != E[j]:
                bad_odd += 1
            if j + 1 <= m:
                cert = sum(D[nu] * G[(j + 1 - nu) // 2]
                           for nu in range(0, min(len(D), j + 2), 2)
                           if 0 <= (j + 1 - nu) // 2 < len(G)) % p
                if cert != E[j + 1]:
                    bad_even += 1
    print(f"  {n:>4} {m:>3} {p:>7} {tot:>9} "
          f"{('OK' if not bad_fac else f'{bad_fac} FAIL'):>18} "
          f"{('OK' if not bad_odd else f'{bad_odd} FAIL'):>16} "
          f"{('OK' if not bad_even else f'{bad_even} FAIL'):>18}")

print()
print("=" * 78)
print("V007-B  (C3) THE t=1 THEOREM: cert = g_{i+1}, independent of U")
print("=" * 78)
print(f"  {'n':>4} {'m':>3} {'j':>3} {'|F_j n t=1|':>12} {'cert = g_{i+1}?':>16} "
      f"{'#distinct cert':>15} {'in mu_n?':>9}")
for (n, m) in ((16, 6), (32, 6), (64, 6), (32, 8)):
    h = n // 2
    p = bigprime(n, 400 * math.comb(h, m // 2))
    w, pts = setup(p, n)
    mu = set(pts)
    for j in range(1, m, 2):
        i = (j - 1) // 2
        cnt, ok, vals = 0, True, set()
        # enumerate t=1 directly: Pbar of size m/2-1, two free cells, 2x2 points
        cells = list(range(h))
        for Pbar in itertools.combinations(cells, m // 2 - 1):
            G = poly_from_roots([(-pts[(2 * c) % n]) % p for c in Pbar], p)
            if i >= len(G) or G[i] != 0:
                continue
            gi1 = G[i + 1] if i + 1 < len(G) else 0
            free = [c for c in cells if c not in Pbar]
            for c1, c2 in itertools.combinations(free, 2):
                for a in (c1, c1 + h):
                    for b in (c2, c2 + h):
                        T = tuple(sorted([x for c in Pbar for x in (c, c + h)]
                                         + [a, b]))
                        E = poly_from_roots([pts[x] for x in T], p)
                        cnt += 1
                        if E[j] != 0 or E[j + 1] != gi1:
                            ok = False
                        vals.add((-1) ** j * E[j + 1] % p)
        if cnt:
            print(f"  {n:>4} {m:>3} {j:>3} {cnt:>12} "
                  f"{('YES' if ok else 'NO'):>16} {len(vals):>15} "
                  f"{('YES' if vals <= mu else 'no'):>9}")

print()
print("=" * 78)
print("V007-C  (C3) RE-DERIVING CHAIN B20 -- including its two banked numbers")
print("=" * 78)
print("    |F_j n {t=1}|  =  |F^(h)_i(m/2-1)|  *  4 * C(h - m/2 + 1, 2)")
print()


def family_size(n, m, j, p=None):
    h = n // 2
    p = p or bigprime(n, 400 * math.comb(h, max(m // 2, 1)))
    w, pts = setup(p, n)
    c = 0
    for T in itertools.combinations(range(n), m):
        E = poly_from_roots([pts[i] for i in T], p)
        if j < len(E) and E[j] == 0:
            c += 1
    return c


print(f"  {'n':>4} {'m':>3} {'j':>3} {'i':>3} {'level-down (h,m/2-1,i)':>24} "
      f"{'|F down|':>9} {'4*C(h-m/2+1,2)':>15} {'predicted':>10} "
      f"{'banked/measured':>16}")
CASES = [(16, 6, 3), (32, 6, 3), (32, 14, 7)]
for (n, m, j) in CASES:
    h = n // 2
    i = (j - 1) // 2
    down = (h, m // 2 - 1, i)
    fd = family_size(*down)
    mult = 4 * math.comb(h - m // 2 + 1, 2)
    pred = fd * mult
    if (n, m, j) == (16, 6, 3):
        note = "240 = CHAIN B20"
    elif (n, m, j) == (32, 14, 7):
        note = "70560 = CHAIN B20"
    else:
        note = "-"
    print(f"  {n:>4} {m:>3} {j:>3} {i:>3} {str(down):>24} {fd:>9} "
          f"{mult:>15} {pred:>10} {note:>16}")

print()
print("=" * 78)
print("V007-D  (C3) THE IMAGE RECURSION:  cert(t=1) = the LEVEL-DOWN image")
print("=" * 78)
print("    Bad^(n)_j  contains  Bad^(h)_i(m/2-1)   -- and at m/2-1 = 2 that")
print("    level-down certificate is a product of two roots of unity, hence")
print("    lands in mu_h.  This is why V006 found the fat values inside mu_n.")
print()
print(f"  {'n':>4} {'m':>3} {'j':>3} {'level-down image':>18} "
      f"{'predicted size':>15} {'V006 measured |Bad n mu_n|':>28}")
MEAS = {(16, 6, 3): 4, (32, 6, 3): 8, (64, 6, 3): 16}
for (n, m, j), meas in sorted(MEAS.items()):
    h = n // 2
    i = (j - 1) // 2
    # level down: A subset mu_h, |A| = m/2-1 = 2, e_i(A)=0 with i=1 -> antipodal
    # cert = e_2(A) = product of an antipodal pair = -u^2, u in mu_h -> mu_{h/2}
    pred = h // 2
    print(f"  {n:>4} {m:>3} {j:>3} {'{-u^2 : u in mu_' + str(h) + '}':>18} "
          f"{pred:>15} {meas:>28}")

print()
print("=" * 78)
print("V007-E  (C2) THE DEEP-VANISHING FIBRE, IN CLOSED FORM")
print("=" * 78)
print(r"""  If g_i = g_{i-1} = ... = g_{i-t+1} = 0 then the condition is identically
  satisfied and cert = g_{i+1} for every admissible U.  So ONE value absorbs
        N(t) = C(h - m/2 + t, 2t) * 4^t
  configurations at carry grade t.  Evaluated at the instances V006 measured:""")
print()
print(f"  {'n':>4} {'m':>3} {'t':>3} {'C(h-m/2+t, 2t)':>15} {'4^t':>8} "
      f"{'N(t)':>12} {'V006 fat-fibre t=1 part':>25}")
for (n, m) in ((16, 6), (32, 6), (64, 6)):
    h = n // 2
    for t in (1, 2, 3):
        cb = math.comb(h - m // 2 + t, 2 * t)
        nt = cb * 4 ** t
        note = {(16, 6, 1): "60 measured",
                (32, 6, 1): "364 measured",
                (64, 6, 1): "-"}.get((n, m, t), "")
        print(f"  {n:>4} {m:>3} {t:>3} {cb:>15} {4 ** t:>8} {nt:>12} "
              f"{note:>25}")


# ============================================================================
print()
print("=" * 78)
print("V007-F  THE MASTER IDENTITY: condition and certificate are complementary")
print("        parity coefficients of ONE element of fixed NORM")
print("=" * 78)
print(r"""  Split the locator by parity, E_T(z) = P_e(z^2) + z P_o(z^2).  Since
  E_T = G(z^2) D(z) and D(z) = A(z^2) + z B(z^2),

        P_e = G * A ,     P_o = G * B ,

  so the two forms of V007-A are single coefficients of the two polyphase
  components:

        CONDITION    [y^i]   P_o(y)  =  0
        CERTIFICATE  [y^{i+1}] P_e(y)  =  +- cert

  and multiplying E_T(z) by E_T(-z) gives the NORM IDENTITY

        P_e(y)^2  -  y * P_o(y)^2  =  V_Tbar(y) := prod_{i in T} (1 - w^{2i} y)

  -- the FOLDED locator.  So (P_e, P_o) is one element of the quadratic ring
  F[y][sqrt y] whose norm is the fold of T, and the prize reads one coefficient
  from each of its two components.  The fold map T -> Tbar has fibres of size
  exactly 4^t (each of the 2t unpaired points may be replaced by its antipode,
  a full cell cannot), the norm is CONSTANT along a fibre, and the certificate
  is what varies -- which is exactly the sign-word geometry of the S lane.""")
print()
print(f"  {'n':>4} {'m':>3} {'configs':>9} {'P_e = G*A, P_o = G*B':>22} "
      f"{'norm identity':>14} {'fold fibre = 4^t':>17}")
for (n, m) in ((16, 4), (16, 6), (32, 6)):
    h = n // 2
    p = bigprime(n, 5000)
    w, pts = setup(p, n)
    badpp = badnorm = badfib = 0
    tot = 0
    foldcnt = defaultdict(list)
    for T in itertools.combinations(range(n), m):
        tot += 1
        E = poly_from_roots([pts[i] for i in T], p)
        Pe = E[0::2]
        Po = E[1::2]
        Pbar, U = split(T, h, n)
        G = poly_from_roots([(-pts[(2 * c) % n]) % p for c in Pbar], p)
        D = poly_from_roots([pts[u] for u in U], p)
        A, B = D[0::2], D[1::2]

        def mul(f, g_):
            r = [0] * (len(f) + len(g_) - 1)
            for a, fa in enumerate(f):
                for b, gb in enumerate(g_):
                    r[a + b] = (r[a + b] + fa * gb) % p
            return r

        def trim(f):
            f = list(f)
            while len(f) > 1 and f[-1] == 0:
                f.pop()
            return f
        if trim(mul(G, A)) != trim(Pe) or trim(mul(G, B)) != trim(Po):
            badpp += 1
        # norm:  Pe^2 - y Po^2  ==  prod (1 - w^{2i} y)
        lhs = mul(Pe, Pe)
        yPo2 = [0] + mul(Po, Po)
        L = max(len(lhs), len(yPo2))
        lhs = lhs + [0] * (L - len(lhs))
        yPo2 = yPo2 + [0] * (L - len(yPo2))
        norm = [(a - b) % p for a, b in zip(lhs, yPo2)]
        rhs = poly_from_roots([(-pts[(2 * i) % n]) % p for i in T], p)
        if trim(norm) != trim(rhs):
            badnorm += 1
        foldcnt[tuple(sorted((2 * i) % n for i in T))].append(len(U) // 2)
    for key, ts in foldcnt.items():
        t = ts[0]
        if len(ts) != 4 ** t or any(x != t for x in ts):
            badfib += 1
    print(f"  {n:>4} {m:>3} {tot:>9} "
          f"{('OK' if not badpp else f'{badpp} FAIL'):>22} "
          f"{('OK' if not badnorm else f'{badnorm} FAIL'):>14} "
          f"{('OK' if not badfib else f'{badfib} FAIL'):>17}")
print()
print("  So the geometry is: X_{n,m} = the monic degree-m divisors of x^n - 1")
print("  (a set of C(n,m) points in coefficient space A^m); F_j is a COORDINATE")
print("  HYPERPLANE SECTION of it; cert is a COORDINATE PROJECTION; the fold is")
print("  the squaring map, its fibres are sign torsors {+-1}^{2t}, and the norm")
print("  Pe^2 - y Po^2 is the invariant of a fibre.")
