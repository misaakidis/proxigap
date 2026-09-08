#!/usr/bin/env python3
"""NS1004 section 9 -- why the rigid family is extremal: its complement squares to {1,-1}.

(MIN) THE MIN-FORMULA  [P, generically] [T].  From section 8's Frobenius tower
      e_k(T)^p = (-1)^k h_k(W^p) - p Z, with v(pZ) = d + v(Z):

          v(e_k(T)) = min( v'(h_k(W^p)), (d + v(Z))/p )   whenever the two orders differ,

      where v' is the valuation one conductor down and Z is the sum over the non-diagonal
      shift-orbits.  Checked at p = 2 on 2466 records, zero disagreements.

(EXT) WHY THE RIGID FAMILY IS EXTREMAL  [P].  For the rigid family W = {0, h/2} the squares are
      W^2 = {zeta^0, zeta^h} = {1, -1}, so

          h_k(W^2) = sum_{a+b=k} 1^a (-1)^b = sum_{b<=k} (-1)^b = [k even],

      i.e. h_k(W^2) = 0 for EVERY ODD k -- and the middle layer k = h/2 - 1 is always odd.
      So on the rigid family the first term of (MIN) vanishes identically at the middle layer,
      the record is carried entirely by Z, and

          e_k(T)^2 = -2Z,   hence   v(e_k(T)) = (h + v(Z))/2.

      Verified exactly: (h, k, v(Z), v(e_k)) = (8,3,8,8), (16,7,32,24), (32,15,96,64),
      (64,31,244,154) -- and 154 = 5h/2 - 6, section 58's maximum.

      This ANSWERS a question sections 58 and 68 settle only empirically ("the antipodal coset is
      the unique pair with the lowest threshold"): the antipodal coset is extremal because -1 is a
      root of unity of ORDER 2, so squaring the pair produces {1,-1} and annihilates the h-term on
      HALF of all layers.  At odd p the ratio of the two removed points has order p^r, and the
      h-term dies only on a 1/p^r fraction of layers.  This is the same p = 2 accident that
      ns1004e (the ground-state law) and ns1004f (the Frobenius tower) each produced, appearing
      here a third time and by a third route.

(EQV) AND WHERE IT STOPS  [M].  With the h-term gone, v(Z) = 2M(h) - h exactly at h = 8,16,32,64,
      where M is section 58's growth law.  So v(Z) is not a new handle: it is section 58's law in
      different coordinates, and that law is tagged [M], measured, not proved.  The intuitive
      direction terminates at the wall rather than through it.

Runtime: under a minute.  The prize is not proved.
"""

from math import comb


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def mul(a, b, h):
    r = [0] * (2 * h - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = r[:h]
    for i in range(h, 2 * h - 1):
        out[i - h] -= r[i]
    return out


def val(a, h):
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = h * v2(ck) + k
            best = t if best is None else min(best, t)
    return best


def _mono(s, h):
    m = [0] * h
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    m[ss] = sgn
    return m


def esym(exps, h):
    e = [[0] * h for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, h)
            e[j] = [e[j][i] + t[i] for i in range(h)]
    return e


def hsym(exps, mmax, h):
    H = [[0] * h for _ in range(mmax + 1)]
    H[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        new = [r[:] for r in H]
        for d in range(1, mmax + 1):
            t = mul(new[d - 1], mono, h)
            new[d] = [new[d][i] + t[i] for i in range(h)]
        H = new
    return H


def main():
    # ---- (EXT) the combinatorial vanishing, stated and checked directly
    for h in (8, 16, 32, 64, 128):
        k = h // 2 - 1
        assert k % 2 == 1, h                      # the middle layer is always odd
        # h_k({1,-1}) = sum_{b<=k} (-1)^b = 0 for k odd
        assert sum((-1) ** b for b in range(k + 1)) == 0, h
    print("(EXT) h_k({1,-1}) = [k even], and the middle layer k = h/2 - 1 is odd for every h:")
    print("      the h-term vanishes identically there, for all h up to 128 checked directly")

    # ---- the exact records on the rigid family, and v(e_k) = (h + v(Z))/2
    EXPECT = {8: (3, 8, 8), 16: (7, 32, 24), 32: (15, 96, 64), 64: (31, 244, 154)}
    for h in (8, 16, 32, 64):
        n = 2 * h
        S = list(range(h))
        W = [0, h // 2]
        T = [s for s in S if s not in W]
        E = esym(T, h)
        HW = hsym([(2 * x) % n for x in W], len(T), h)
        k = h // 2 - 1
        assert val(HW[k], h) is None, ("h-term should vanish", h, k)
        Z = [0] * h
        for a in range(0, k):
            if 2 * k - a <= len(T):
                t = mul(E[a], E[2 * k - a], h)
                sgn = -1 if a % 2 else 1
                Z = [Z[i] + sgn * t[i] for i in range(h)]
        vZ = val(Z, h)
        ve = val(E[k], h)
        assert (h + vZ) == 2 * ve, ("v(e_k) = (h + v(Z))/2", h, vZ, ve)
        assert (k, vZ, ve) == EXPECT[h], (h, k, vZ, ve)
        print("      h=%3d k=%3d : v(Z)=%4d  v(e_k)=%4d = (h+v(Z))/2   depth %d%s"
              % (h, k, vZ, ve, ve // h, "   [= 5h/2 - 6]" if ve == 5 * h // 2 - 6 else ""))

    # ---- (EQV) v(Z) is section 58's growth law in other coordinates
    M = {8: 8, 16: 24, 32: 64, 64: 154}
    for h in (8, 16, 32, 64):
        n = 2 * h
        S = list(range(h))
        W = [0, h // 2]
        T = [s for s in S if s not in W]
        E = esym(T, h)
        k = h // 2 - 1
        Z = [0] * h
        for a in range(0, k):
            if 2 * k - a <= len(T):
                t = mul(E[a], E[2 * k - a], h)
                sgn = -1 if a % 2 else 1
                Z = [Z[i] + sgn * t[i] for i in range(h)]
        assert val(Z, h) == 2 * M[h] - h, (h, val(Z, h), 2 * M[h] - h)
    print("(EQV) [M] v(Z) = 2 M(h) - h at h = 8,16,32,64 -- v(Z) IS section 58's growth law")
    print("      in other coordinates, and that law is measured, not proved.")

    print("PASS: the rigid family is extremal because -1 has order 2, so W^2 = {1,-1} kills the")
    print("      h-term on half of all layers. The prize is not proved.")


if __name__ == "__main__":
    main()
