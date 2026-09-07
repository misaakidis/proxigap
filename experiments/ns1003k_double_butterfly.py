#!/usr/bin/env python3
"""NS1003 §42 — the double butterfly: a record is a twisted-Hankel system whose symbol is
the record itself.

Setting.  n = 2^m, zeta = zeta_n, d >= 1, D = 2^d, N = n/D, xi = zeta^D.  For T in Z/n put

    V_c = { (t - c)/D mod N : t in T, t = c mod D },    c in Z/D.

Everything below is exact in Z[zeta_n] = Z[z]/(z^{n/2} + 1) (negacyclic convolution).

  (A)  E_T(X) = prod_{c<D} E_{V_c}(zeta^c X),  sum_c |V_c| = |T|      -- §37(b) iterated
  (B)  e_j(T) = sum_{i<D} zeta^i C_i,  C_i in Z[xi]; and e_j(T) = 0 <=> every C_i = 0,
       because 1, zeta, ..., zeta^{D-1} is a Q(xi)-basis of Q(zeta).
  (B') index lemma: the pure term e_j(V_c) sits in C_{jc mod D}; so if D | j every one of
       them sits in C_0, and C_1 ... C_{D-1} carry records of index <= j-1 only.
  (H)  the exponent identity floor(((D-1)c + c')/D) = c - [i+c >= D] for c' = (i+c) mod D,
       which is what makes the coefficient matrix a twisted Hankel matrix.
  (I)  with j = D,  alpha_c = e_1(V_c),  A_m = xi^{-floor(m/D)} alpha_{m mod D}  (so
       A_{m+D} = xi^{-1} A_m),  x_c = xi^c e_{j-1}(V_c),  H = (A_{i+c})_{i,c<D},
       R_i = the part of C_i all of whose parts are <= j-2, and
       Delta = sum_c xi^c [ e_j(V_c) - e_1(V_c) e_{j-1}(V_c) ]:

            C = H x + R + Delta e_0        (exact)

       -- row 0 is the only row carrying an index-j record, and Delta is the discrepancy.
  (J)  for eta^D = xi,  H v^(eta) = S(eta) u^(eta)  with v^(eta) = (eta^c), u^(eta) =
       (eta^-i), S(eta) = sum_c alpha_c eta^c.  So det H = +- prod_eta S(eta).
  (D)  the symbol IS the record:  eta = zeta*theta, theta^D = 1, and
            S(zeta theta) = sum_{t in T} theta^{t mod D} zeta^t,    S(zeta) = e_1(T).
  (E)  every one of the D symbols is nonzero for fold-injective T when n >= D^2, so H is
       invertible: the vanishing is TRANSPORTED, never destroyed.
  (K)  the reduced system (rows 1..D-1) has a one-dimensional kernel, spanned (denominators
       cleared) by  x^ker_c = sum_eta eta^c prod_{eta' != eta} S(eta').
  (F)  d = 2, j = 4, T inside two ADJACENT classes mod 4 (T = 4A u (1+4B)):
            C_0 = e_4(A) + w e_4(B),  C_1 = e_3(A) e_1(B),
            C_2 = e_2(A) e_2(B),      C_3 = e_1(A) e_3(B),        w = xi
       -- three single products, killed by safety(1),(2),(3).  With the opposite-classes
       case (a conductor drop) this gives: a primitive fold-injective exact zero of e_4 of
       mass >= 4 meets at least THREE of the four classes mod 4.
  (G)  no fold-injective T of mass >= 4 with e_4(T) = 0 exists at n = 16 (exhaustive) or in
       3e5 samples at n = 32 -- so (F)'s corollary is vacuously true there; it is evidence
       for safety(4), not a proof of it.

Scratch runs behind the numbers: scratchpad/dbl2.py (A,B,B'), dbl3.py (D,E), dbl4.py (H,F,G),
dbl5.py (I,J), dbl6.py (K).

This harness validates §42.  It does NOT prove safety(4) and it does NOT prove the prize.
"""
import itertools
import random


# ---------------------------------------------------------------- Z[zeta_n] = Z[z]/(z^h+1)
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h:
                        r[k] += x * y
                    else:
                        r[k - h] -= x * y
    return r


def mono(e, h, coef=1):
    e %= 2 * h
    s = coef
    if e >= h:
        e -= h
        s = -s
    r = [0] * h
    r[e] = s
    return r


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def iszero(a):
    return all(x == 0 for x in a)


def erec(T, n):
    """e_0 .. e_k of prod_{t in T} (1 + zeta_n^t X), each in Z[zeta_n]."""
    h = n // 2
    P = [[1] + [0] * (h - 1)]
    for t in T:
        z = mono(t, h)
        Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P):
            Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P


def embed(a, hs, hb):
    """Z[zeta_{2hs}] -> Z[zeta_{2hb}] via y = z^{hb/hs}."""
    f = hb // hs
    r = [0] * hb
    for i, c in enumerate(a):
        if c:
            r[i * f] += c
    return r


def compositions(j, D):
    """all (r_0,...,r_{D-1}) >= 0 with sum j -- generated directly, not filtered."""
    if D == 1:
        yield (j,)
        return
    for first in range(j + 1):
        for rest in compositions(j - first, D - 1):
            yield (first,) + rest


def parts(T, n, d):
    D = 1 << d
    N = n // D
    return [sorted(((t - c) // D) % N for t in T if t % D == c) for c in range(D)]


def Cvec(T, n, d, j):
    """the D equations C_i in Z[xi] from the composition formula."""
    D = 1 << d
    N = n // D
    hN = N // 2
    V = parts(T, n, d)
    E = [erec(V[c], N) for c in range(D)]

    def e(c, r):
        return E[c][r] if r < len(E[c]) else [0] * hN

    C = [[0] * hN for _ in range(D)]
    for comp in compositions(j, D):
        u = sum(c * comp[c] for c in range(D))
        term = [1] + [0] * (hN - 1)
        for c in range(D):
            term = mul(term, e(c, comp[c]), hN)
        C[u % D] = add(C[u % D], mul(term, mono(u // D, hN), hN))
    return C


def foldinj_sets(n, minsize=1):
    """every fold-injective subset of Z/n: at most one of each antipodal pair."""
    for eps in itertools.product((None, 0, 1), repeat=n // 2):
        T = [c + (n // 2) * e for c, e in enumerate(eps) if e is not None]
        if len(T) >= minsize:
            yield T


def rnd_foldinj(n, p, rng):
    return [c + (n // 2) * rng.randint(0, 1) for c in range(n // 2) if rng.random() < p]


# ------------------------------------------------------------------------------- the checks
def check_A(rng):
    fails = tests = 0
    for n in (32, 64):
        h = n // 2
        for d in (1, 2, 3):
            D = 1 << d
            N = n // D
            for _ in range(12):
                T = sorted(rng.sample(range(n), rng.randint(1, 8)))
                L = erec(T, n)
                V = parts(T, n, d)
                assert sum(len(v) for v in V) == len(T)
                P = [[1] + [0] * (h - 1)]
                for c in range(D):
                    Lc = [embed(x, N // 2, h) for x in erec(V[c], N)]
                    Q = [[0] * h for _ in range(len(P) + len(Lc) - 1)]
                    for i, ci in enumerate(P):
                        for r, cr in enumerate(Lc):
                            Q[i + r] = add(Q[i + r], mul(ci, mul(cr, mono(c * r, h), h), h))
                    P = Q
                tests += 1
                if any(not iszero(sub(P[i], L[i])) for i in range(len(L))):
                    fails += 1
    print(f"(A) E_T(X) = prod_c E_(V_c)(zeta^c X), mass conserved : {tests} tests, {fails} failures")
    return fails


def check_B(rng):
    fails = tests = 0
    for (n, d, j) in ((32, 2, 4), (64, 2, 4), (64, 3, 8), (64, 1, 4), (64, 2, 5)):
        h = n // 2
        D = 1 << d
        N = n // D
        for _ in range(12):
            T = sorted(rng.sample(range(n), rng.randint(j, 12)))
            L = erec(T, n)
            ej = L[j] if j < len(L) else [0] * h
            C = Cvec(T, n, d, j)
            rec = [0] * h
            for i in range(D):
                rec = add(rec, mul(embed(C[i], N // 2, h), mono(i, h), h))
            tests += 1
            if not iszero(sub(rec, ej)):
                fails += 1
            if iszero(ej) != all(iszero(c) for c in C):
                fails += 1
    print(f"(B) e_j(T) = sum_i zeta^i C_i  and  e_j = 0 <=> all C_i = 0 : {tests} tests, {fails} failures")
    bad = sum(1 for d in (1, 2, 3) for j in (2, 3, 4, 5, 6, 8) for c in range(1 << d)
              if j % (1 << d) == 0 and (j * c) % (1 << d) != 0)
    print(f"(B') index lemma  D | j => every pure e_j(V_c) lands in C_0 : {bad} violations")
    bad2 = sum(1 for d in range(1, 6) for i in range(1 << d) for c in range(1 << d)
               if (((1 << d) - 1) * c + (i + c) % (1 << d)) // (1 << d)
               != c - (1 if i + c >= (1 << d) else 0))
    print(f"(H) twisted-Hankel exponent identity, d = 1..5 : {bad2} violations")
    return fails + bad + bad2


def check_IJ(rng):
    fails = tests = f2 = t2 = 0
    for (n, d) in ((32, 2), (64, 2), (64, 3)):
        D = 1 << d
        j = D
        N = n // D
        hN = N // 2
        h = n // 2
        for _ in range(12):
            T = sorted(rng.sample(range(n), rng.randint(j, 12)))
            V = parts(T, n, d)
            E = [erec(V[c], N) for c in range(D)]

            def e(c, r):
                return E[c][r] if r < len(E[c]) else [0] * hN

            C = [[0] * hN for _ in range(D)]
            R = [[0] * hN for _ in range(D)]
            for comp in compositions(j, D):
                u = sum(c * comp[c] for c in range(D))
                term = [1] + [0] * (hN - 1)
                for c in range(D):
                    term = mul(term, e(c, comp[c]), hN)
                term = mul(term, mono(u // D, hN), hN)
                C[u % D] = add(C[u % D], term)
                if max(comp) <= j - 2:
                    R[u % D] = add(R[u % D], term)
            al = [e(c, 1) for c in range(D)]
            A = [mul(mono(-(m // D), hN), al[m % D], hN) for m in range(2 * D)]
            x = [mul(mono(c, hN), e(c, j - 1), hN) for c in range(D)]
            Hx = [[0] * hN for _ in range(D)]
            for i in range(D):
                for c in range(D):
                    Hx[i] = add(Hx[i], mul(A[i + c], x[c], hN))
            Delta = [0] * hN
            for c in range(D):
                Delta = add(Delta, mul(mono(c, hN), sub(e(c, j), mul(al[c], e(c, j - 1), hN)), hN))
            tests += 1
            for i in range(D):
                rhs = add(Hx[i], R[i])
                if i == 0:
                    rhs = add(rhs, Delta)
                if not iszero(sub(C[i], rhs)):
                    fails += 1
                    break
            for s in range(D):
                eta = 1 + s * (n // D)
                v = [mono(c * eta, h) for c in range(D)]
                S = [0] * h
                for c in range(D):
                    S = add(S, mul(embed(al[c], hN, h), v[c], h))
                ok = True
                for i in range(D):
                    lhs = [0] * h
                    for c in range(D):
                        lhs = add(lhs, mul(embed(A[i + c], hN, h), v[c], h))
                    if not iszero(sub(lhs, mul(S, mono(-i * eta, h), h))):
                        ok = False
                t2 += 1
                if not ok:
                    f2 += 1
    print(f"(I) C = H x + R + Delta e_0, exactly : {tests} tests, {fails} failures")
    print(f"(J) H v^(eta) = S(eta) u^(eta) for eta^D = xi : {t2} tests, {f2} failures")
    return fails + f2


def check_DE(rng):
    fails = tests = 0
    for n in (32, 64):
        h = n // 2
        D = 4
        N = n // D
        hN = N // 2
        for _ in range(60):
            T = sorted(rng.sample(range(n), rng.randint(1, 12)))
            V = parts(T, n, 2)
            a = [erec(V[c], N)[1] if V[c] else [0] * hN for c in range(D)]
            for s in range(D):
                S = [0] * h
                for c in range(D):
                    S = add(S, mul(embed(a[c], hN, h), mono(c * (1 + s * (n // D)), h), h))
                Rt = [0] * h
                for t in T:
                    Rt = add(Rt, mono(t + s * (t % D) * (n // D), h))
                tests += 1
                if not iszero(sub(S, Rt)):
                    fails += 1
            S = [0] * h
            for c in range(D):
                S = add(S, mul(embed(a[c], hN, h), mono(c, h), h))
            tests += 1
            if not iszero(sub(S, erec(T, n)[1])):
                fails += 1
    print(f"(D) S(zeta theta) = sum_t theta^(t mod D) zeta^t   and   S(zeta) = e_1(T) : "
          f"{tests} tests, {fails} failures")

    def twists_nonzero(T, n, D=4):
        h = n // 2
        for s in range(D):
            Rt = [0] * h
            for t in T:
                Rt = add(Rt, mono(t + s * (t % D) * (n // D), h))
            if iszero(Rt):
                return False
        return True

    bad = tot = 0
    for T in foldinj_sets(16):
        tot += 1
        if not twists_nonzero(T, 16):
            bad += 1
    print(f"(E) n = 16, all {tot} fold-injective sets: with a vanishing symbol : {bad}")
    fails += bad
    bad = tot = 0
    for _ in range(3000):
        T = rnd_foldinj(32, 0.6, rng)
        if not T:
            continue
        tot += 1
        if not twists_nonzero(T, 32):
            bad += 1
    print(f"(E) n = 32, {tot} sampled fold-injective sets: with a vanishing symbol : {bad}")
    fails += bad
    ctl = sum(1 for T in ([0, 8], [1, 9], [0, 8, 3], [2, 10, 5, 13]) if not twists_nonzero(T, 16))
    print(f"(E') control -- sets WITH an antipodal pair and a vanishing symbol : {ctl}/4")
    return fails + (0 if ctl >= 3 else 1)


def check_K(rng):
    fails = tests = nz = 0
    for (n, d) in ((32, 2), (64, 2)):
        D = 1 << d
        N = n // D
        hN = N // 2
        h = n // 2
        for _ in range(10):
            T = sorted(rng.sample(range(n), rng.randint(D, 12)))
            V = parts(T, n, d)
            E = [erec(V[c], N) for c in range(D)]
            al = [E[c][1] if len(E[c]) > 1 else [0] * hN for c in range(D)]
            A = [embed(mul(mono(-(m // D), hN), al[m % D], hN), hN, h) for m in range(2 * D)]
            etas = [1 + s * (n // D) for s in range(D)]
            S = []
            for s in range(D):
                v = [0] * h
                for c in range(D):
                    v = add(v, mul(embed(al[c], hN, h), mono(c * etas[s], h), h))
                S.append(v)
            xk = []
            for c in range(D):
                acc = [0] * h
                for s in range(D):
                    p = [1] + [0] * (h - 1)
                    for s2 in range(D):
                        if s2 != s:
                            p = mul(p, S[s2], h)
                    acc = add(acc, mul(p, mono(c * etas[s], h), h))
                xk.append(acc)
            tests += 1
            if not all(iszero(x) for x in xk):
                nz += 1
            for i in range(1, D):
                r = [0] * h
                for c in range(D):
                    r = add(r, mul(A[i + c], xk[c], h))
                if not iszero(r):
                    fails += 1
                    break
    print(f"(K) reduced-system kernel  x^ker_c = sum_eta eta^c prod_(eta'!=eta) S(eta') : "
          f"{tests} tests, {fails} failures, {nz}/{tests} nonzero")
    return fails


def check_FG(rng):
    fails = tests = 0
    for n in (32, 64):
        N = n // 4
        hN = N // 2
        w = mono(1, hN)
        for _ in range(40):
            A = sorted(rng.sample(range(N), rng.randint(0, min(5, N))))
            B = sorted(rng.sample(range(N), rng.randint(0, min(5, N))))
            T = sorted([4 * u for u in A] + [1 + 4 * u for u in B])
            if not T:
                continue
            C = Cvec(T, n, 2, 4)
            EA, EB = erec(A, N), erec(B, N)

            def E(L, r):
                return L[r] if r < len(L) else [0] * hN

            want = [add(E(EA, 4), mul(w, E(EB, 4), hN)),
                    mul(E(EA, 3), E(EB, 1), hN),
                    mul(E(EA, 2), E(EB, 2), hN),
                    mul(E(EA, 1), E(EB, 3), hN)]
            tests += 1
            if any(not iszero(sub(C[i], want[i])) for i in range(4)):
                fails += 1
    print(f"(F) two adjacent classes: (C_0..C_3) = (e4A + w e4B, e3A e1B, e2A e2B, e1A e3B) : "
          f"{tests} tests, {fails} failures")

    def survey(n, sets):
        zer = viol = tot = 0
        for T in sets:
            if len(T) < 4:
                continue
            tot += 1
            e = erec(T, n)
            if len(e) > 4 and iszero(e[4]):
                zer += 1
                primitive = len({t % 2 for t in T}) == 2
                if primitive and len({t % 4 for t in T}) < 3:
                    viol += 1
        return tot, zer, viol

    tot, zer, viol = survey(16, foldinj_sets(16, 4))
    print(f"(G) n = 16 exhaustive, {tot} fold-injective sets of mass >= 4 : "
          f"{zer} with e_4 = 0, {viol} primitive ones inside 2 classes mod 4")
    fails += viol
    tot2, zer2, viol2 = survey(32, (rnd_foldinj(32, 0.55, rng) for _ in range(60000)))
    print(f"(G) n = 32 sampled,   {tot2} fold-injective sets of mass >= 4 : "
          f"{zer2} with e_4 = 0, {viol2} primitive ones inside 2 classes mod 4")
    fails += viol2
    return fails


def main():
    rng = random.Random(20260907)
    bad = 0
    bad += check_A(rng)
    bad += check_B(rng)
    bad += check_IJ(rng)
    bad += check_DE(rng)
    bad += check_K(rng)
    bad += check_FG(rng)
    assert bad == 0, f"{bad} failures"
    print("\nPASS — NS1003 §42.  The depth-d butterfly turns e_j(T) = 0 into D = 2^d equations one\n"
          "d-fold conductor down; when D | j only C_0 carries an index-j record, the other D-1 form\n"
          "a twisted-Hankel system whose symbol is e_1(T) itself, hence INVERTIBLE for fold-injective\n"
          "T.  So the vanishing is transported, not destroyed: safety(j) needs a descent with a\n"
          "monovariant, and the keystone is that some part's mass collapses.  Two classes mod 4 are\n"
          "impossible; three or four are not excluded.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
