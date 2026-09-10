#!/usr/bin/env python3
"""NS1004 section 8 -- the Frobenius tower at EVERY prime, and the odd-p cancellation bound.

Harness only; nothing is banked to the notes or ledgers pending the go-ahead.

SETTING as in ns1004e: T = S \\ W, S a full section of Z/p^m (one element per coset of the
order-p subgroup), q = p^{m-1}, v(p) = d = phi(p^m) = (p-1)q one LAYER, depth = floor(v/d).
At p = 2 this is the campaign's setting with q = d = h.

(FT-all)  THE FROBENIUS TOWER, ALL PRIMES  [P].

              e_k(T)^p  ==  (-1)^k h_k(W^p)   (mod p),        W^p = {gamma^p : gamma in W}.

     Proof.  ns1004e's (TEL) plus E_T = E_S / prod_{gamma in W}(1 + gamma X) gives
         prod_{i<p} E_T(omega^i X) = (1 - (-1)^n X^n) / prod_{gamma}(1 - (-1)^p gamma^p X^p)
                                   = G(X^p),   G(Y) = (1 - (-1)^n Y^q)/prod_gamma(1-(-1)^p gamma^p Y).
     Extract [X^{pk}].  Cyclic shift of the index tuple (j_0,...,j_{p-1}) multiplies the summand
     by omega^{sum j_i} = omega^{pk} = 1, so the summand is shift-INVARIANT: the fixed points are
     the constant tuples, contributing e_k(T)^p, and every other orbit has size exactly p and
     contributes p times its value.  Hence [X^{pk}] = e_k(T)^p + p*Z with Z an algebraic integer.
     On the other side [X^{pk}]G(X^p) = [Y^k]G, and since deg E_T = q - w < q the Y^{k-q} term is
     absent, leaving (-1)^k h_k(W^p).  QED
     At p = 2 this is NS1003 s54's Frobenius tower; s54 states it only for p = 2.

(FT-h)    THE SAME TOWER FOR THE h's  [P].   h_k(V)^p == +- h_k(V^p)  (mod p), by the identical
     orbit argument applied to prod_{i<p} H_V(omega^i Y), H_V(Y) = prod_{gamma in V}(1+gamma Y)^{-1}.
     So the descent ITERATES: every level reduces to the next one down, to conductor p.

(REC)     THE CONDUCTOR RECURSION  [P, conditional on the hypothesis].  Since W^p lies in
     mu_{p^{m-1}} and the ramification index of Q(zeta_{p^m})/Q(zeta_{p^{m-1}}) is p, we have
     v(h_k(W^p)) = p * v'(h_k(W^p)) with v' the valuation one conductor down.  From (FT-all),
     e_k(T)^p = (-1)^k h_k(W^p) - p Z, and v(pZ) >= d.  So if v'(h_k(W^p)) < d' := d/p the h term
     strictly dominates and

              v(e_k(T)) = v'(h_k(W^p))   <  d'  <  d,      i.e. DEPTH 0.

     Verified below with zero mismatches.  Consequence:

         DEPTH >= 1 AT LEVEL m REQUIRES EITHER h_k(W^p) DEEP AT LEVEL m-1, OR v(Z) >= (p-1)d.

(GAP)     THE ODD-p CANCELLATION BOUND.  Reaching depth 1 needs v(e_k(T)) >= d, i.e.
     p*v(e_k(T)) >= pd.  The h term cannot supply it: v(h_k(W^p)) = p v'(h_k) <= p(q' - 1) = q - p,
     against pd = p(p-1)q.  So the p*Z term must, which needs v(Z) >= (p-1)d:

         p = 2  : v(Z) >= d          -- one layer, and this is attained (depth 1 and 2 occur)
         odd p  : v(Z) >= (p-1)d     -- a factor (p-1) more

     This is the SAME factor (p-1) that ns1004e's ground-state argument produced, reached here by
     a completely different route (the Frobenius tower rather than the ground-state law).  Two
     independent derivations of the same obstruction.  It is a NECESSARY condition, not a proof
     that depth is 0 at odd p; bounding v(Z) is the same kind of statement as (Theta1) at p = 2,
     with a larger gap to bridge.

Runtime: about 6 minutes.  The prize is not proved.
"""

from math import comb
import random


def make(p, m):
    q = p ** (m - 1)
    d = (p - 1) * q
    Phi = [0] * (d + 1)
    for i in range(p):
        Phi[i * q] = 1
    return q, d, Phi


def polymod(a, Phi, d):
    a = a[:]
    for k in range(len(a) - 1, d - 1, -1):
        c = a[k]
        if c:
            a[k] = 0
            for i in range(d + 1):
                if Phi[i]:
                    a[k - d + i] -= c * Phi[i]
    return (a + [0] * d)[:d]


def mul(a, b, Phi, d):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    return polymod(r, Phi, d)


def vp(x, p):
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def val(a, p, d):
    c = [0] * d
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = d * vp(ck, p) + k
            best = t if best is None else min(best, t)
    return best


def zpow(a, p, m, q, d, Phi):
    return polymod([0] * (a % (p ** m)) + [1], Phi, d)


def esym(exps, p, m, q, d, Phi):
    e = [[0] * d for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = zpow(s, p, m, q, d, Phi)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, Phi, d)
            e[j] = [e[j][i] + t[i] for i in range(d)]
    return e


def hsym(exps, mmax, p, m, q, d, Phi):
    H = [[0] * d for _ in range(mmax + 1)]
    H[0][0] = 1
    for s in exps:
        mono = zpow(s, p, m, q, d, Phi)
        new = [r[:] for r in H]
        for t in range(1, mmax + 1):
            u = mul(new[t - 1], mono, Phi, d)
            new[t] = [new[t][i] + u[i] for i in range(d)]
        H = new
    return H


def powp(a, p, Phi, d):
    r = [0] * d
    r[0] = 1
    for _ in range(p):
        r = mul(r, a, Phi, d)
    return r


def main():
    random.seed(11)

    # ---- (FT-all)
    tot = 0
    for (p, m) in [(2, 4), (2, 5), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)]:
        q, d, Phi = make(p, m)
        n = p ** m
        for _ in range(6):
            S = [i + q * random.randrange(p) for i in range(q)]
            for w in (1, 2, 3):
                if w >= q:
                    continue
                idx = sorted(random.sample(range(q), w))
                W = [S[i] for i in idx]
                T = [s for k, s in enumerate(S) if k not in idx]
                E = esym(T, p, m, q, d, Phi)
                HW = hsym([(p * x) % n for x in W], len(T), p, m, q, d, Phi)
                for k in range(len(T) + 1):
                    lhs = powp(E[k], p, Phi, d)
                    sgn = -1 if k % 2 else 1
                    assert not any((lhs[i] - sgn * HW[k][i]) % p for i in range(d)), \
                        ("FT-all", p, m, W, k)
                    tot += 1
    print("(FT-all) e_k(T)^p = (-1)^k h_k(W^p) mod p : %d records, 0 failures, p = 2,3,5,7" % tot)

    # ---- (FT-h)
    tot = 0
    random.seed(17)
    for (p, m) in [(2, 4), (2, 5), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)]:
        q, d, Phi = make(p, m)
        n = p ** m
        for _ in range(8):
            for w in (1, 2, 3, 4):
                V = random.sample(range(n), w)
                KM = 8
                HV = hsym(V, KM, p, m, q, d, Phi)
                HVp = hsym([(p * x) % n for x in V], KM, p, m, q, d, Phi)
                for k in range(KM + 1):
                    lhs = powp(HV[k], p, Phi, d)
                    assert any(
                        not any((lhs[i] - sgn * HVp[k][i]) % p for i in range(d))
                        for sgn in (1, -1)), ("FT-h", p, m, V, k)
                    tot += 1
    print("(FT-h)   h_k(V)^p = +- h_k(V^p) mod p    : %d instances, 0 failures -- the tower iterates"
          % tot)

    # ---- (REC)
    random.seed(13)
    match = 0
    outrange = 0
    for (p, m) in [(2, 4), (2, 5), (3, 3), (3, 4), (5, 3)]:
        q, d, Phi = make(p, m)
        qq, dd, PP = make(p, m - 1)
        nn = p ** (m - 1)
        for _ in range(8):
            S = [i + q * random.randrange(p) for i in range(q)]
            for w in (1, 2, 3):
                if w >= q:
                    continue
                idx = sorted(random.sample(range(q), w))
                W = [S[i] for i in idx]
                T = [s for k, s in enumerate(S) if k not in idx]
                E = esym(T, p, m, q, d, Phi)
                HW = hsym([x % nn for x in W], len(T), p, m - 1, qq, dd, PP)
                for k in range(len(T)):
                    vh = val(HW[k], p, dd)
                    if vh is not None and vh < dd:
                        assert val(E[k], p, d) == vh, ("REC", p, m, W, k, vh)
                        match += 1
                    else:
                        outrange += 1
    print("(REC)    v(e_k(T)) = v'(h_k(W^p)) when v'(h) < d' : %d records, 0 mismatches; "
          "%d out of range" % (match, outrange))

    # ---- (GAP) the arithmetic of the bound
    print("(GAP)    depth >= 1 needs v(Z) >= (p-1)d :")
    for (p, m) in [(2, 4), (2, 5), (3, 3), (3, 4), (5, 3), (7, 2)]:
        q, d, Phi = make(p, m)
        qq = p ** (m - 2) if m >= 2 else 1
        hmax = p * (qq - 1)                      # p * max v'(h) <= p(q'-1) = q - p
        print("    p=%2d m=%d : d=%4d   h term can reach at most %4d, needs pd = %5d -> the p*Z "
              "term must, i.e. v(Z) >= (p-1)d = %5d" % (p, m, d, hmax, p * d, (p - 1) * d))

    print("PASS: the Frobenius tower holds at every prime and iterates; the recursion is exact")
    print("      where the h stays shallow; depth needs v(Z) >= (p-1)d, one layer at p = 2 and a")
    print("      factor (p-1) more at odd p. The prize is not proved.")


if __name__ == "__main__":
    main()
