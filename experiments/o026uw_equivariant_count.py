#!/usr/bin/env python3
"""
o026uw — the equivariant count for reflections and the Klein four-group (round note §188; computation by lane G).

Runtime: about 1 min.  Pure Python, ranks modulo the primes 1179649 and 7340033 (both = 1 mod 64).

Definition.  For a linear space L of error locators (the span of a family of error sets, from a symmetry and possibly a class
congruence), the effective agreement margin is a_eff(L) = dim(R_u(L) + R_w(L)), the dimension of the joint image of the Hankel rows of the
two words.  Every member of the family is bad with a common image direction iff a_eff(L) <= 1 (the common-image alternative of
Flanders-Atkinson; the other alternative is one fixed challenge for the whole family).

Claims.
(1) [P] Reflection pairing.  For locators with lambda_{t-i} = mu kappa^{-i} lambda_i and a syndrome with s_{c-m} = eps beta^m s_m, if
    beta = kappa then R_{c-t-j} = eps kappa^j mu R_j identically, so the image lies in the fixed space of an involution of the a rows:
    dimension ceil(a/2) if the central sign eps kappa^{(c-t)/2} mu is +1, floor(a/2) if it is -1.  When kappa is a square the two
    classes mu = +-kappa^{t/2} flip the central sign: the class is a choice of isotypic component.  Asserted at both primes, n = 16, 32,
    every band length D in {n/2, ..., n/2 + 5}, a = 2..6, kappa = zeta, zeta^2, both signs.
(2) [P] Level-2 line (o026gb, kappa = -zeta, the carrier point 1): u's folded syndrome is geometric on even indices, so
    R(u; lambda) = A(y) l_e + B(y) l_o and a_eff(u) = 1 on the mirror, Klein and even families; w has two-term syndrome support, so its
    rows depend only on the end coefficients, and a class congruence lowers a_eff only when it removes an escaping end direction.
(3) [T] Joint ranks (u, w, joint) on the level-2 line, both primes, n = 16, 32:
    a = 3: mirror family (1, 1, 1); Klein with the congruence prod theta_i^2 = (-kappa)^m (attainable for even m only): joint 1; the even
    family has joint rank 1 for every class (8 of 8 at n = 16, 16 of 16 at n = 32).  a = 5: mirror family joint 2 (not bad); the even
    family has joint rank 1 for exactly one class (1 of 7 at n = 16, 1 of 16 at n = 32).  a = 4: t' odd, no Klein-invariant set.
So "a_eff = rows minus charges" is replaced by a_eff(L) = joint image dimension, with congruences as linear restrictions of L.

The prize is not proved.
"""
import os

import sys, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as W

QS = [1179649, 7340033]

def rank_mod(rows, q):
    rows = [r for r in rows if any(x % q for x in r)]
    if not rows: return 0
    M = [[x % q for x in r] for r in rows]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], q - 2, q); M[rk] = [x * inv % q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(x - f * y) % q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def root(order, q):
    for x in range(2, q):
        g = pow(x, (q - 1) // order, q)
        if pow(g, order // 2, q) == q - 1: return g

def polymul(a, b, q):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % q
    return r

def lam_of(idxs, z, q):
    p = [1]
    for e in idxs: p = polymul(p, [1, (-z(e)) % q], q)
    return p

def V_basis(t, kappa, mu, q):
    """basis of V_{kappa,mu} = {lam_{t-i} = mu kappa^{-i} lam_i} (t even)."""
    B = []
    for i in range(t // 2 + 1):
        v = [0] * (t + 1)
        if i < t // 2:
            v[i] = 1; v[t - i] = mu * pow(kappa, (q - 1 - i) % (q - 1), q) % q
        else:
            if mu * pow(kappa, (q - 1 - i) % (q - 1), q) % q != 1: continue     # middle coefficient forced to 0
            v[i] = 1
        B.append(v)
    return B

# ------------------------------------------------------------------ Part 1
def part1():
    print("== Part 1: reflection, generic band (rows R_j = sum lam_i s_{j+i}, c = D-1)")
    out = []
    for q in QS:
        for n in (16, 32):
            z2 = root(2 * n, q); zeta = z2 * z2 % q; z = lambda e: pow(zeta, e % n, q)
            for D in (n // 2, n // 2 + 1, n // 2 + 2, n // 2 + 3, n // 2 + 5):
                for a in (2, 3, 4, 5, 6):
                    t = D - a
                    if t % 2 or t < 2 * ((a + 1) // 2): continue
                    for kexp in (1, 2):
                        kappa = z(kexp)
                        classes = [kappa ** 0 * pow(kappa, t // 2, q) % q]
                        if kexp % 2 == 0: classes.append((q - pow(kappa, t // 2, q)) % q)
                        for twist in ("kappa", "-kappa", "random"):
                            beta = {"kappa": kappa, "-kappa": (q - kappa) % q, "random": z(3)}[twist]
                            for sgn in (1, -1):
                                # eps^2 beta^{D-1} = 1; beta = zeta^b, eps = sgn * z2^{-b(D-1)}
                                bexp = next(e for e in range(2 * n) if pow(z2, e, q) == beta)
                                assert bexp % 2 == 0; eps = sgn * pow(z2, (-(bexp // 2) * (D - 1)) % (2 * n), q) % q
                                random.seed(7 * n + 11 * D + a + kexp)
                                s = [0] * D
                                for m in range(D):
                                    if m < D - 1 - m: s[m] = random.randrange(1, q)
                                for m in range(D):
                                    if m > D - 1 - m: s[m] = eps * pow(beta, D - 1 - m, q) * s[D - 1 - m] % q
                                if (D - 1) % 2 == 0:
                                    mm = (D - 1) // 2      # self-paired coefficient: s_mm = eps beta^mm s_mm
                                    s[mm] = random.randrange(1, q) if eps * pow(beta, mm, q) % q == 1 else 0
                                assert all(s[D - 1 - m] == eps * pow(beta, m, q) * s[m] % q for m in range(D))
                                rks = []
                                for mu in classes:
                                    B = V_basis(t, kappa, mu, q)
                                    cols = [[sum(v[i] * s[j + i] for i in range(t + 1)) % q for j in range(a)] for v in B]
                                    rk = rank_mod(cols, q)
                                    if twist == "kappa":
                                        js = (a - 1) // 2
                                        msign = eps * pow(kappa, js, q) * mu % q
                                        pred = (a + 1) // 2 if a % 2 == 0 or msign == 1 else a // 2
                                        if a % 2 == 1: assert msign in (1, q - 1)
                                        assert rk == pred, (q, n, D, a, kexp, sgn, mu, rk, pred)
                                    rks.append(rk)
                                # both classes together
                                if len(classes) == 2:
                                    B = V_basis(t, kappa, classes[0], q) + V_basis(t, kappa, classes[1], q)
                                    cols = [[sum(v[i] * s[j + i] for i in range(t + 1)) % q for j in range(a)] for v in B]
                                    rks.append(("both", rank_mod(cols, q)))
                                out.append((q, n, D, a, kexp, twist, sgn, rks))
    # summary at the first prime
    for (q, n, D, a, kexp, twist, sgn, rks) in out:
        if q == QS[0] and (D - a) // 2 + 1 >= a:
            print("  n=%d D=%d a=%d kappa=zeta^%d twist=%-6s eps-sign=%+d: ranks per class %s" % (n, D, a, kexp, twist, sgn, rks))
    print("  Part 1 prediction asserted for twist = kappa at both primes, n = 16, 32, every D in n/2 .. n/2+5")

def part1_monomial():
    print("== Part 1b: reflection-closed binomial syndromes s = e_m + eps kappa^m e_{D-1-m} (lines spanned by monomials)")
    q = QS[0]
    for n in (16, 32):
        z2 = root(2 * n, q); zeta = z2 * z2 % q; z = lambda e: pow(zeta, e % n, q)
        for a in (3, 5):
            D = n // 2 + 1
            t = D - a
            if t % 2: continue
            for kexp in (1, 2):
                kappa = z(kexp); mu = pow(kappa, t // 2, q); res = []
                for sgn in (1, -1):
                    eps = sgn * pow(z2, (-kexp * (D - 1)) % (2 * n), q) % q
                    for m in range(D // 2):
                        s = [0] * D; s[m] = 1; s[D - 1 - m] = (s[D - 1 - m] + eps * pow(kappa, m, q)) % q
                        B = V_basis(t, kappa, mu, q)
                        cols = [[sum(v[i] * s[j + i] for i in range(t + 1)) % q for j in range(a)] for v in B]
                        res.append(rank_mod(cols, q))
                print("  n=%d a=%d kappa=zeta^%d: ranks over m (both signs) = %s  (bound %d/%d)" % (n, a, kexp, res, (a + 1) // 2, a // 2))

# ------------------------------------------------------------------ Part 2
RES = {}

def part2():
    print("== Part 2: level-2 line (o026gb), joint row span over the linear span of a family; kappa = -zeta, hole = point 1")
    for q in QS:
        for n in (16, 32):
            g = W.order_n_elt(n, q); z = lambda e: pow(g, e % n, q)
            Dfull = n // 2; Dp = Dfull // 2; mp = Dp - 1
            stilU = [z(i // 2) if i % 2 == 0 else 0 for i in range(Dfull)]
            stilW = [(1 if i == 0 else (z(mp) if i == 2 * mp else 0)) if i % 2 == 0 else 0 for i in range(Dfull)]
            kidx = n // 2 + 1; kappa = z(kidx)
            for a in (3, 4, 5):
                tp = Dfull - a + 1
                def rows(lam, stil):
                    c = lam[::-1]
                    return [sum(ci * stil[j + i - 1] for i, ci in enumerate(c) if j + i - 1 >= 0) % q for j in range(a)]
                def joint(lams):
                    RU = [rows(l, stilU) for l in lams]; RW = [rows(l, stilW) for l in lams]
                    return rank_mod(RU, q), rank_mod(RW, q), rank_mod(RU + RW, q)
                hole = {0, kidx, n // 2, 1}
                kpairs = [(s, (kidx - s) % n) for s in range(n) if s < (kidx - s) % n and s not in hole]
                apairs = [(s, s + n // 2) for s in range(n // 2) if s not in hole]
                res = {}
                if tp % 2 == 1:
                    print("  q=%d n=%d a=%d: t' = %d odd -> no Klein-invariant T' (every Klein-invariant set avoiding fixed points has even size)" % (q, n, a, tp))
                    continue
                # mirror family m = 0
                fam = [lam_of(sorted(set(sum(S, ())) | {0, kidx}), z, q) for S in itertools.combinations(kpairs, (tp - 2) // 2)]
                res["mirror (m=0)"] = joint(fam)
                # Klein with m antipodal pairs, by charge prod theta^2
                for m in (1, 2):
                    if tp - 2 - 2 * m < 0: continue
                    bych = {}
                    for A in itertools.combinations(apairs, m):
                        Aset = set(sum(A, ())); ch = sum(2 * s for s, _ in A) % n
                        free = [p for p in kpairs if not (set(p) & Aset)]
                        for S in itertools.combinations(free, (tp - 2 - 2 * m) // 2):
                            bych.setdefault(ch, []).append(lam_of(sorted(Aset | set(sum(S, ())) | {0, kidx}), z, q))
                    good = (kidx * m) % n * 0 + next((e for e in range(n) if z(e) == pow((q - kappa) % q, m, q)), None)
                    allf = sum(bych.values(), [])
                    if allf: res["Klein m=%d, all charges" % m] = joint(allf)
                    if good in bych: res["Klein m=%d, charge (-kappa)^m" % m] = joint(bych[good])
                    else: res["Klein m=%d, charge (-kappa)^m" % m] = "no torsion set (charge not a square)"
                    other = [ch for ch in bych if ch != good]
                    if other: res["Klein m=%d, one wrong charge" % m] = joint(bych[other[0]])
                # even family: antipodally closed T' containing {1,-1}
                ev = {}
                for A in itertools.combinations([(s, s + n // 2) for s in range(1, n // 2)], (tp - 2) // 2):
                    idx = sorted(set(sum(A, ())) | {0, n // 2}); lam = lam_of(idx, z, q)
                    ev.setdefault(lam[-1], []).append(lam)
                gj = [(c, joint(L)) for c, L in ev.items()]
                res["even, all charges"] = joint(sum(ev.values(), []))
                ok = [c for c, j in gj if j[2] == 1]
                res["even, best single charge"] = min(j for c, j in gj)
                res["even, #charges with joint rank 1"] = "%d of %d" % (len(ok), len(gj))
                for k, v in res.items():
                    RES[(q, n, a, k)] = v
                    print("  q=%d n=%d a=%d t'=%d  %-34s (u, w, joint) = %s" % (q, n, a, tp, k, v))

def check():
    for q in QS:
        for n in (16, 32):
            assert RES[(q, n, 3, "mirror (m=0)")] == (1, 1, 1)
            assert RES[(q, n, 3, "even, best single charge")] == (1, 1, 1)
            assert RES[(q, n, 5, "mirror (m=0)")][2] == 2
            assert RES[(q, n, 5, "even, best single charge")] == (1, 1, 1)
            v = RES[(q, n, 3, "Klein m=2, charge (-kappa)^m")]
            assert v == (1, 1, 1), v
        assert RES[(q, 16, 3, "even, #charges with joint rank 1")] == "8 of 8"
        assert RES[(q, 32, 3, "even, #charges with joint rank 1")] == "16 of 16"
        assert RES[(q, 16, 5, "even, #charges with joint rank 1")] == "1 of 7"
        assert RES[(q, 32, 5, "even, #charges with joint rank 1")] == "1 of 16"
    print("Part 2 assertions passed at both primes, n = 16, 32")


if __name__ == "__main__":
    part1(); part1_monomial(); part2(); check()
    print("The prize is not proved.")
