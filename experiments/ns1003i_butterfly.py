#!/usr/bin/env python3
"""NS1003 §37 — the butterfly split: the recursion the smooth domain actually provides.

Split T by parity, T = T_e u T_o, and put
        S := T_e / 2,      U := (T_o - 1) / 2,     both subsets of Z/(n/2).
With xi := zeta^2 a primitive (n/2)-th root of unity:

 (a) BUTTERFLY IDENTITY.    E_T(X) = E_S(X) * E_U(zeta X).
     This is the Cooley-Tukey / NTT butterfly of the smooth domain, at the level of record
     polynomials.

 (b) FOLD-INJECTIVITY IS INHERITED, EXACTLY.
        T fold-injective at conductor n   <=>   S and U fold-injective at conductor n/2.
     (Two evens differ by n/2 iff their halves differ by n/4; likewise for two odds; an even
     and an odd differ by an odd number, never n/2.)  The campaign's other descent,
     T -> 2T, does NOT preserve fold-injectivity -- which is exactly why the induction for
     O026 §99 never closed.  This one does.

 (c) TWO EQUATIONS ONE CONDUCTOR DOWN.  Z[zeta_n] = Z[xi] (+) zeta Z[xi], so writing
     e_j(T) = P + zeta Q with P, Q in Z[xi],
        e_j(T) = 0   <=>   P = 0 AND Q = 0,
     and the relative norm is the anisotropic form P^2 - xi Q^2 (xi has no square root in
     Q(xi): its only square roots are +-zeta_n).

 (d) THE ENERGY SPLITS ADDITIVELY.  Every cross term in mean_u |P + zeta Q|^2 carries a
     Ramanujan sum c_n(odd), which vanishes at a 2-power conductor, so
        R_j(T) - R'_j(T) = mean_u |e_j(T)|^2 = M(P) + M(Q),
     M being the Galois mean at conductor n/2.  So O026 §99 -- "R_j > R'_j" -- says exactly
     that P and Q do not both vanish.

 (e) WHAT REMAINS is the butterfly non-cancellation: given S, U fold-injective at n/2 with
     all their records nonzero (the induction hypothesis), show P and Q are not both zero.
     Base cases: m <= 2 is immediate, and S = empty or U = empty reduces verbatim to
     conductor n/2.

Runtime: about 4 minutes.
"""
import random


def ring(n):
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < e:
                            r[k] += ai * bj
                        else:
                            r[k - e] -= ai * bj
        return r

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def zeta(s):
        s %= n
        r = [0] * e
        if s < e:
            r[s] = 1
        else:
            r[s - e] = -1
        return r

    def conj(a):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                j = (-i) % n
                if j < e:
                    r[j] += ai
                else:
                    r[j - e] -= ai
        return r

    one = [0] * e
    one[0] = 1
    return e, mul, add, zeta, conj, one


def esym(T, n, R):
    e, mul, add, zeta, conj, one = R
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E


def embed(x, e_big, n_big):
    out = [0] * e_big
    for i, c in enumerate(x):
        if c:
            j = (2 * i) % n_big
            if j < e_big:
                out[j] += c
            else:
                out[j - e_big] -= c
    return out


def shift(x, sh, es, ns):
    out = [0] * es
    for i, c in enumerate(x):
        if c:
            u = (i + sh) % ns
            if u < es:
                out[u] += c
            else:
                out[u - es] -= c
    return out


def split_PQ(S, U, j, ns, Rs):
    es, muls, adds, zetas, conjs, ones = Rs
    ES, EU = esym(S, ns, Rs), esym(U, ns, Rs)
    P = [0] * es
    Q = [0] * es
    for r in range(len(EU)):
        if not (0 <= j - r < len(ES)):
            continue
        t = muls(ES[j - r], EU[r])
        if r % 2 == 0:
            P = adds(P, shift(t, (r // 2) % ns, es, ns))
        else:
            Q = adds(Q, shift(t, ((r - 1) // 2) % ns, es, ns))
    return P, Q


def run(n, masks):
    ns = n // 2
    Rb, Rs = ring(n), ring(ns)
    eb, mulb, addb, zetab, conjb, oneb = Rb
    es, muls, adds, zetas, conjs, ones = Rs
    bad_id = bad_fi = bad_pq = bad_en = 0
    coeffs = 0
    for mask in masks:
        if not mask:
            continue
        T = [i for i in range(n) if mask >> i & 1]
        k = len(T)
        S = [s // 2 for s in T if s % 2 == 0]
        U = [(s - 1) // 2 for s in T if s % 2 == 1]

        # (a)
        ET = esym(T, n, Rb)
        ES = [embed(c, eb, n) for c in esym(S, ns, Rs)]
        EU = [embed(c, eb, n) for c in esym(U, ns, Rs)]
        EUz = [mulb(EU[r], zetab(r)) for r in range(len(EU))]
        prod = [[0] * eb for _ in range(len(ES) + len(EUz) - 1)]
        for i, p in enumerate(ES):
            for j2, q in enumerate(EUz):
                prod[i + j2] = addb(prod[i + j2], mulb(p, q))
        if prod != ET:
            bad_id += 1

        # (b)
        fT = not any(((s + n // 2) % n) in T for s in T)
        fS = not any(((x + ns // 2) % ns) in S for x in S)
        fU = not any(((x + ns // 2) % ns) in U for x in U)
        if fT != (fS and fU):
            bad_fi += 1

        # (c), (d)
        zero_b = [0] * eb
        zero_s = [0] * es
        for j in range(k + 1):
            P, Q = split_PQ(S, U, j, ns, Rs)
            coeffs += 1
            if (ET[j] == zero_b) != (P == zero_s and Q == zero_s):
                bad_pq += 1
            if mulb(ET[j], conjb(ET[j]))[0] != muls(P, conjs(P))[0] + muls(Q, conjs(Q))[0]:
                bad_en += 1
    return bad_id, bad_fi, bad_pq, bad_en, coeffs


def main():
    for n in (8, 16):
        bi, bf, bp, be, c = run(n, range(1, 1 << n))
        print(f"n={n:2d}  all {(1<<n)-1:5d} subsets, {c} coefficients: "
              f"(a) butterfly failures={bi}; (b) fold-injectivity transfer failures={bf}; "
              f"(c) P=Q=0 failures={bp}; (d) energy-splitting failures={be}")
        assert (bi, bf, bp, be) == (0, 0, 0, 0)

    random.seed(21)
    n = 32
    masks = [random.getrandbits(n) for _ in range(4000)]
    bi, bf, bp, be, c = run(n, masks)
    print(f"n=32  4000 random subsets, {c} coefficients: (a) {bi}; (b) {bf}; (c) {bp}; "
          f"(d) {be}")
    assert (bi, bf, bp, be) == (0, 0, 0, 0)

    # xi is not a square in Q(xi): its square roots are +- zeta_n, of degree 2 over Q(xi)
    print("\n   (the relative norm P^2 - xi Q^2 is anisotropic: the square roots of xi are "
          "+-zeta_n, not in Q(xi))")
    print("\nPASS — NS1003 §37 (a),(b),(c),(d).  (e) is open.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
