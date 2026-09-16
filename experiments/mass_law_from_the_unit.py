#!/usr/bin/env python3
"""The mass law's even branch, from one unit condition.

Simplification of SAFETY_2ADIC.md S135's EVEN-BRANCH MASS THEOREM.  The result is
banked [P]; this is a shorter derivation of it, verified here.

Setting (SAFETY.md sec 0).  Conductor 2h, h = 2^kappa.  A pair-free ternary
configuration U in mu_{2h} has support S in Z/h plus a sign word; mod 2 the signs
are invisible, so the object is f = sum_{s in S} x^s in R_h = F_2[x]/(x^h - 1)
     = F_2[w]/(w^h),  w = 1 + x,  a chain ring with w-adic valuation v.

Banked input (SAFETY.md:87, R697-R699).  PHASE, i.e. e_3(U) = 0 in Z[zeta]/2, is
     sigma_3(f) = f * H,     H = e_2 + f^2          (Hilbert 90)
with sigma_3 : x -> x^3.  (Re-derived here from Newton mod 2: 3e_3 = p_3 - e_1 p_2
+ e_2 p_1, with 3 = 1, p_2 = f^2, p_3 = sigma_3(f), so e_3 = sigma_3(f) + f^3 + e_2 f.)

THE ARGUMENT (four lines).
  1. sigma_3(w) = x^3 + 1 = (x+1)(x^2+x+1) = w*(1 + w + w^2), and 1 + w + w^2 has
     constant term 1, hence is a unit.  gcd(3,h) = 1, so sigma_3 is a ring
     automorphism of R_h.  Therefore v(sigma_3(g)) = v(g) for every g.
  2. Apply v to sigma_3(f) = f*H.  If f*H != 0 then v(f) = v(f) + v(H), so
     v(H) = 0.  If f*H = 0 then sigma_3(f) = 0, so f = 0.
  3. v(H) = 0  <=>  H(1) = 1  <=>  e_2(1) + f(1)^2 = 1  <=>  C(m,2) + m = 1 mod 2.
  4. By cases on m mod 4:  m = 0 -> 0+0 = 0 DEAD;  m = 1 -> 0+1 = 1 alive;
     m = 2 -> 1+0 = 1 alive;  m = 3 -> 1+1 = 0 DEAD.

  Hence a phase configuration of mass 0 or 3 mod 4 has f = 0, i.e. every
  multiplicity is even, i.e. it is a DOUBLED MULTISET -- which is S135's statement
  including its multiset clause.

SCOPE.  This does not touch m = 1 mod 4 (the point-defect collision); it recovers
two of the four branches, not the mass theorem.  Nothing downstream changes.

Exits nonzero on any violation.
"""
import itertools, random, sys
from math import comb

random.seed(20260916)

# ---------- Z[zeta_{2h}] = Z[x]/(x^h + 1), integer coefficients ----------

def rmul(a, b, h):
    c = [0] * (2 * h)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    c[i + j] += ai * bj
    for i in range(h, 2 * h):
        c[i - h] -= c[i]
    return c[:h]

def zpow(e, h):
    e %= 2 * h
    v = [0] * h
    if e < h:
        v[e] = 1
    else:
        v[e - h] = -1
    return v

def esyms(points, h):
    """e_0..e_m of {zeta^t : t in points} (points is a list; repeats allowed)."""
    m = len(points)
    e = [[0] * h for _ in range(m + 1)]
    e[0][0] = 1
    for t in points:
        x = zpow(t, h)
        for j in range(m, 0, -1):
            p = rmul(x, e[j - 1], h)
            e[j] = [a + b for a, b in zip(e[j], p)]
    return e

# ---------- R_h = F_2[x]/(x^h - 1) ----------

def f2mul(a, b, h):
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    c[(i + j) % h] ^= 1
    return c

def sigma3(a, h):
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            c[(3 * i) % h] ^= 1
    return c

# ---------- checks ----------

def check_sigma3_on_w(h):
    """sigma_3(w) = w*(1+w+w^2), and 1+w+w^2 is a unit."""
    w = [0] * h; w[0] = 1; w[1] = 1                     # w = 1 + x
    lhs = sigma3(w, h)
    u = [0] * h; u[0] = 1                                # 1
    w2 = f2mul(w, w, h)
    for i in range(h):
        u[i] ^= w[i] ^ w2[i]                             # u = 1 + w + w^2
    rhs = f2mul(w, u, h)
    return lhs == rhs, u[0] == 1                         # unit <=> constant term 1

def scan_sets(h, sample=None):
    """Pair-free SETS: phase <=> sigma_3(f) = f*H, and phase => m = 1,2 mod 4."""
    eq_ok = eq_bad = phase = total = viol = 0
    masses = {}
    if sample is None:
        src = itertools.product((0, 1, 2), repeat=h)
    else:
        src = (tuple(random.choice((0, 1, 2)) for _ in range(h)) for _ in range(sample))
    for st in src:
        T = [i for i in range(h) if st[i] == 1] + [i + h for i in range(h) if st[i] == 2]
        m = len(T)
        if m < 3:
            continue
        total += 1
        E = esyms(sorted(T), h)
        is_phase = all(c % 2 == 0 for c in E[3])
        f = [0] * h
        for t in T:
            f[t % h] ^= 1
        e2 = [c % 2 for c in E[2]]
        H = [a ^ b for a, b in zip(e2, f2mul(f, f, h))]
        if (sigma3(f, h) == f2mul(f, H, h)) == is_phase:
            eq_ok += 1
        else:
            eq_bad += 1
        if is_phase:
            phase += 1
            masses[m % 4] = masses.get(m % 4, 0) + 1
            if m % 4 in (0, 3):
                viol += 1
    return total, phase, eq_ok, eq_bad, masses, viol

def scan_multisets(h, maxmass, maxmult):
    """MULTISETS: phase with m = 0 or 3 mod 4 must have every multiplicity even."""
    total = phase = viol = 0
    doubled = {}
    for mult in itertools.product(range(maxmult + 1), repeat=h):
        m = sum(mult)
        if m < 3 or m > maxmass:
            continue
        total += 1
        pts = []
        for s, c in enumerate(mult):
            pts += [s] * c
        E = esyms(pts, h)
        if not all(c % 2 == 0 for c in E[3]):
            continue
        phase += 1
        f_zero = all(c % 2 == 0 for c in mult)
        if m % 4 in (0, 3):
            doubled[m] = doubled.get(m, 0) + 1
            if not f_zero:
                viol += 1
    return total, phase, doubled, viol

def main():
    fail = 0
    print("== step 1: sigma_3(w) = w*(1+w+w^2), with 1+w+w^2 a unit ==")
    for h in (8, 16, 32, 64):
        ident, unit = check_sigma3_on_w(h)
        print(f"   h={h:3d}:  identity {ident},  unit {unit}")
        if not (ident and unit):
            fail = 1

    print("== step 2: phase <=> sigma_3(f) = f*H, and the mass law, on SETS ==")
    for h, sample in ((8, None), (16, 200000)):
        tot, ph, ok, bad, masses, viol = scan_sets(h, sample)
        tag = "exhaustive" if sample is None else f"{sample} sampled"
        print(f"   h={h:2d} ({tag}): {tot} configs, {ph} phase")
        print(f"        phase <=> sigma_3(f)=f*H : agree {ok}, disagree {bad}")
        print(f"        phase masses mod 4: {dict(sorted(masses.items()))} ; "
              f"violations of m in {{1,2}}: {viol}")
        if bad or viol:
            fail = 1

    print("== step 3: the multiset clause -- m = 0,3 mod 4 phase => doubled ==")
    tot, ph, doubled, viol = scan_multisets(8, maxmass=8, maxmult=3)
    print(f"   h=8 (exhaustive, mass 3..8, mult<=3): {tot} multisets, {ph} phase")
    print(f"        phase with m = 0 or 3 mod 4, by mass: {dict(sorted(doubled.items()))}")
    print(f"        of those, NOT doubled (would refute the argument): {viol}")
    if viol:
        fail = 1

    print("PASS" if not fail else "FAIL")
    return fail

if __name__ == "__main__":
    sys.exit(main())
