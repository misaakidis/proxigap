#!/usr/bin/env python3
"""ROUND 115 -- the relative class number of Q(zeta_{2^k}) from the analytic
formula, checked against the known values, then extended to the prize's field.

   h^-(Q(zeta_m)) = Q * w * prod_{chi odd} ( -B_{1,chi} / 2 ),
   B_{1,chi} = (1/f) sum_{a=1}^{f} chi(a) a     (f = conductor of chi),
   Q = 1 for prime-power m, w = m for even m.

Known: h^- = 1 for m <= 32, 17 for m = 64, 359057 for m = 128.
"""
from mpmath import mp, mpf, mpc, exp, pi, nstr
mp.prec = 400

def units_mod(m):
    return [a for a in range(1, m) if a % 2 == 1]

def char_table(m):
    """all Dirichlet characters mod m=2^k, as dicts a -> value, via (Z/m)* = <-1> x <3>."""
    order3 = 1; t = 3 % m
    while t != 1:
        t = t*3 % m; order3 += 1
    # index every unit as (-1)^e * 3^j
    idx = {}
    for e in (0, 1):
        for j in range(order3):
            a = (pow(-1, e) * pow(3, j, m)) % m
            idx[a] = (e, j)
    chars = []
    for eps in (0, 1):                       # chi(-1) = (-1)^eps
        for jj in range(order3):             # chi(3) = zeta_{order3}^jj
            f = {}
            for a, (e, j) in idx.items():
                f[a] = ((-1)**(e*eps)) * exp(2j*pi*mpf(jj)*j/order3)
            chars.append((eps, jj, f))
    return chars, order3

def conductor_and_primitive(m, f):
    """smallest 2-power modulus on which chi is defined; returns (cond, chi_prim)."""
    d = m
    while d > 1:
        d2 = d//2
        # chi factors through (Z/d2)* iff chi(a)=chi(b) whenever a=b mod d2
        ok = True
        for a in range(1, m, 2):
            b = a % d2
            if b == 0: b = d2  # not a unit; skip
            # find a unit b' = a mod d2
            bb = a % d2
            if bb % 2 == 0: continue
            # compare chi(a) with chi(a') for a' = a + d2 (same class mod d2)
            a2 = (a + d2) % m
            if a2 % 2 == 0: continue
            if abs(f[a] - f[a2]) > mpf(10)**(-40):
                continue
        # simpler: chi has conductor dividing d2 iff chi(1+d2) == 1
        c = (1 + d2) % m
        if c % 2 == 1 and abs(f[c] - 1) < mpf(10)**(-40):
            d = d2
        else:
            break
    return d

def B1(m, f, cond):
    s = mpc(0)
    for a in range(1, cond):
        if a % 2 == 0: continue
        # value of the primitive character at a: lift a to a unit mod m congruent mod cond
        aa = a
        while aa % 2 == 0 or aa >= m:
            aa += cond
        s += f[aa % m] * a
    return s/cond

for k in range(3, 9):
    m = 2**k
    chars, o3 = char_table(m)
    prod = mpc(1)
    nodd = 0
    for eps, jj, f in chars:
        if eps == 0: continue          # even character
        nodd += 1
        cond = conductor_and_primitive(m, f)
        b = B1(m, f, cond)
        prod *= (-b/2)
    hm = m * prod
    print(f"  m = {m:4d}:  {nodd:3d} odd characters,  h^- = {nstr(hm.real, 25)}"
          f"   (imag {nstr(abs(hm.imag),3)})")

# ---------------------------------------------------------------- part 2
print()
print("="*88)
print("PART 2: the full residue kappa_K = prod_{chi != 1} L(1,chi), and the regulator")
print("="*88)
from mpmath import log as mlog, mpmathify
def Lval1(m, f, cond):
    """L(1,chi) = -(1/cond) sum_{a=1}^{cond-1} chi(a) log(1 - zeta_cond^a)."""
    s = mpc(0)
    for a in range(1, cond):
        if a % 2 == 0 and cond > 1: continue
        aa = a
        while aa % 2 == 0 or aa >= m: aa += cond
        z = exp(2j*pi*mpf(a)/cond)
        s += f[aa % m] * mlog(1 - z)
    return -s/cond

for k in (6, 7, 8):
    m = 2**k
    chars, o3 = char_table(m)
    kappa = mpc(1); dK = 1; dKp = 1
    for eps, jj, f in chars:
        cond = conductor_and_primitive(m, f)
        dK *= cond
        if eps == 0: dKp *= cond
        if cond == 1: continue                     # trivial character
        kappa *= Lval1(m, f, cond)
    phi = m//2
    hm = None
    # recompute h^- for this m
    prod = mpc(1)
    for eps, jj, f in chars:
        if eps == 0: continue
        cond = conductor_and_primitive(m, f)
        prod *= (-B1(m, f, cond)/2)
    hm = int(round(float((m*prod).real))) if m < 256 else int(round(mpf((m*prod).real)))
    # class number formula: kappa = (2pi)^{phi/2} h Reg / (w sqrt|d_K|)
    from mpmath import sqrt as msqrt, power
    hplus = 1                                       # Weber, verified for these k
    h = hm*hplus
    Reg = kappa.real * m * msqrt(mpf(dK)) / (power(2*pi, phi//2) * h)
    import math
    print(f"  m={m:4d}: |d_K| = 2^{math.log2(dK):.0f}  (conductor-discriminant),"
          f"  |d_K+| = 2^{math.log2(dKp):.0f}")
    print(f"          h^- = {hm}   kappa_K = {nstr(kappa.real, 12)}"
          f"   log2 Reg_K = {math.log2(float(Reg)):.3f}")
