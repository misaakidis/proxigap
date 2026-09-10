#!/usr/bin/env python3
"""NS1003 §35 — a gap, count-free: Wronskian, Prony, Hankel, and the two-block squeeze.

Write A(X) := E_T(-X) = prod_{s in T}(1 - zeta^s X), a_0 = 1, a_j = (-1)^j e_j(T).  A gap
e_{g+1} = ... = e_{g+L} = 0 says A agrees with its degree-g truncation B to order g+L:
A = B + X^{g+L+1} C.  Four equivalent readings, none of them a count:

 (W) WRONSKIAN.  A'B - AB' = X^{g+L} [ (g+L+1) C B + X (C'B - CB') ] -- an exact identity.
     deg(A'B - AB') = k+g-1 exactly (leading coefficient (k-g) a_k b_g != 0), so the
     Wronskian has a zero of order EXACTLY g+L at the origin and k-L-1 other roots, and
     Riemann-Hurwitz for phi = B/A closes on the nose:
        (g+L)  +  (k-L-1)  +  (k-g-1 at infinity)  =  2k-2.

 (P) PRONY.   p_r(T) = sum_{i<=g} alpha_i^r for 1 <= r <= g+L, B = prod(1 - alpha_i X):
     the Fourier data of T on a window of length g+L is g-sparse.

 (H) HANKEL.  the Hankel matrix (p_{a+b+1})_{0<=a,b<h} has rank <= g whenever 2h-1 <= g+L.

 (S) TWO-BLOCK SQUEEZE.  E_T is self-inversive (e_{k-j} = e_k conj(e_j)), so the gap comes
     with its mirror [k-g-L, k-g-1].  If the two meet -- 2(g+L)+1 >= k -- then

        supp(E_T) subset [0,g] u [k-g,k],   i.e.   E_T(X) = G(X) + omega X^{k-g} G*(X)

     with G the degree-g truncation, G(0) = 1, |omega| = 1, G* the conjugate-reverse.  Then
     E_T(x) = 0 reads  X^{k-g} G*(X)/G(X) = -1/omega:  T IS ONE FULL FIBRE of the degree-k
     unimodular map rho = X^s G*/G, s = k-g -- verbatim NS1002 §21's object, whose rigidity
     §24 proves by Galois dilation.  THE SAFETY KEYSTONE AND BLOCK RIGIDITY ARE THE SAME
     EQUATION.

 (E) EXTREMAL CASE.  L = k-g-1 with g < k/2 forces, by the mirror, e_j = 0 for every
     0 < j < k, hence p_j = 0 for 0 < j < k, hence (Galois shells, O026 §116(b)) T is a full
     mu_k-coset and k is a power of two.  Two lines, no enumeration.

Runtime: about 4 minutes.
"""
from itertools import permutations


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


def pmul(P, Q, mul, add, e):
    R = [[0] * e for _ in range(len(P) + len(Q) - 1)]
    z = [0] * e
    for i, p in enumerate(P):
        if p == z:
            continue
        for j, q in enumerate(Q):
            if q == z:
                continue
            R[i + j] = add(R[i + j], mul(p, q))
    return R


def psub(P, Q, e):
    m = max(len(P), len(Q))
    z = [0] * e
    return [[x - y for x, y in zip(P[i] if i < len(P) else z, Q[i] if i < len(Q) else z)]
            for i in range(m)]


def pder(P, e):
    return [[i * x for x in P[i]] for i in range(1, len(P))] or [[0] * e]


def trim(P, e):
    z = [0] * e
    while len(P) > 1 and P[-1] == z:
        P = P[:-1]
    return P


def esym(T, n, R):
    e, mul, add, zeta, conj, one = R
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E


def is_coset(T, n):
    k = len(T)
    if k == 0 or (k & (k - 1)):
        return False
    step = n // k
    S = sorted(T)
    return all((S[i] - S[0]) % n == i * step for i in range(k))


def main():
    badW = badH = badS = badE = badSI = 0
    nW = nH = nS = nE = 0
    for n in (8, 16):
        R = ring(n)
        e, mul, add, zeta, conj, one = R
        z = [0] * e
        for mask in range(1, 1 << n):
            T = [i for i in range(n) if mask >> i & 1]
            k = len(T)
            E = esym(T, n, R)
            for j in range(k + 1):
                if E[k - j] != mul(E[k], conj(E[j])):
                    badSI += 1
            A = [[((-1) ** j) * x for x in E[j]] for j in range(k + 1)]
            for g in range(0, k):
                if g >= 1 and E[g] == z:
                    continue
                L = 0
                while g + 1 + L <= k and E[g + 1 + L] == z:
                    L += 1
                if L == 0:
                    continue

                # (W)
                B = A[:g + 1]
                W = trim(psub(pmul(pder(A, e), B, mul, add, e),
                              pmul(A, pder(B, e), mul, add, e), e), e)
                nW += 1
                lead = [i for i, c in enumerate(W) if c != z]
                if not lead or lead[0] != g + L:
                    badW += 1
                if len(W) - 1 > k + g - 1:
                    badW += 1
                V = W[g + L:]
                if len(V) - 1 > k - L - 1:
                    badW += 1
                if g + L + 1 <= k and V[0] != [(g + L + 1) * x for x in A[g + L + 1]]:
                    badW += 1

                # (H)
                Rw = g + L
                h = g + 1
                if 2 * h - 1 <= Rw:
                    p = [None]
                    for j in range(1, Rw + 1):
                        acc = [0] * e
                        for i in range(1, min(j - 1, k) + 1):
                            t = mul(E[i], p[j - i])
                            acc = add(acc, [-x for x in t]) if i % 2 == 0 else add(acc, t)
                        if j <= k:
                            t = [j * x for x in E[j]]
                            acc = add(acc, [-x for x in t]) if j % 2 == 0 else add(acc, t)
                        p.append(acc)
                    Mx = [[p[a + b + 1] for b in range(h)] for a in range(h)]
                    tot = [0] * e
                    for perm in permutations(range(h)):
                        sgn = 1
                        pl = list(perm)
                        for i in range(h):
                            for j2 in range(i + 1, h):
                                if pl[i] > pl[j2]:
                                    sgn = -sgn
                        t = one[:]
                        for i in range(h):
                            t = mul(t, Mx[i][perm[i]])
                        tot = add(tot, [sgn * x for x in t])
                    nH += 1
                    if tot != z:
                        badH += 1

                # (S) and (E), taken at the LOWER of the two mirrored gaps
                if 2 * g < k:
                    if 2 * (g + L) + 1 >= k:
                        nS += 1
                        if any(E[j] != z for j in range(g + 1, k - g)):
                            badS += 1
                        for i in range(0, g + 1):
                            if E[k - g + i] != mul(E[k], conj(E[g - i])):
                                badS += 1
                    if L == k - g - 1:
                        nE += 1
                        if not (all(E[j] == z for j in range(1, k)) and is_coset(T, n)):
                            badE += 1
        print(f"n={n:2d}: self-inversivity failures={badSI}; (W) {nW} gaps, failures={badW}; "
              f"(H) {nH} rank tests, failures={badH}")
        print(f"      (S) {nS} gaps in the two-block regime, failures={badS}; "
              f"(E) {nE} extremal gaps, all mu_k-cosets: failures={badE}")
    assert (badSI, badW, badH, badS, badE) == (0, 0, 0, 0, 0)

    # where the prize sits
    n_, k_, a_ = 1 << 20, 1 << 19, 8193
    t_ = n_ - k_ - a_
    L_ = a_ - 1
    g_two = (t_ - 1) // 2 - L_
    g_mirror = (t_ - L_) // 2
    print(f"\nprize rung {a_}: |T| = {t_}, L = {L_}.  The two-block regime 2(g+L)+1 >= |T| "
          f"needs g >= {g_two},")
    print(f"   while the mirror lets one always take g <= {g_mirror}, and §34 forces "
          f"g >= 544.")
    print(f"   So the squeeze applies only in the sliver g in [{g_two}, {g_mirror}] -- the "
          f"'one coset' case;")
    print(f"   outside it the record polynomial keeps a middle block, which is the "
          f"'c >= 2 cosets' case the descent must handle.")
    assert g_two < g_mirror

    print("\nPASS — NS1003 §35 (W),(P),(H),(S),(E).  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
