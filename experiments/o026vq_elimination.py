#!/usr/bin/env python3
"""o026vq_elimination.py -- elimination certificates on the round-note-198 charge coset at margins 5 and 6 (round note section 207;
lane L draft DRAFT_s_elim.md).

OBJECT.  N = 32, coset T(y) = R u {q1 y1 y2 y3, q2/y1, q3/y2, q4/y3}, R = {0,1,2,8,14,16,17,18,20,26}, Q = {6,9,10,11}; d = 3.
E = (e_1, e_2, e_3)(Q(y)), e_4(Q) = c constant; e_m(T) = sum_{i<=4} e_{m-i}(R) E_i is affine in E over Z[zeta_32] (E_0 = 1, E_4 = c).
|T| = 14 at margin a: k = 18 - a, D = 14 + a; coordinate line (c1, c2): rows u_j = e_{14-c1+j}, w_j = e_{14-c2+j}, j < a.

CLAIMS (each an assert):
 E1 [P, exact]  e_7 vanishes identically on the coset (gap e_4 = e_5 = e_6 = 0 in e(R)); the 235 torsion points are the 4-sets Q' of
     mu_32 minus R with sum(Q') = sum(Q).
 E2 [P, exact]  degenerate-row lines (c1, D - 1) at a = 6 (rank <= 1 <=> u_0 = ... = u_4 = 0, minors D_{j,5} = u_j): for c1 = 11, 10, 8 the four
     effective conditions give sum_j C_j D_{j,5} = m with constant cofactors C_j (Cramer; checked coefficientwise) and
     |N(m)| = 1, 2^10, 2^10; for c1 = 9, m = 0 and the system is consistent (rank 3 = rank of the E-part, mod a prime above 2^31 + 33).
 E3 [P, exact]  general lines: the 4x4 minors f_I(lambda, mu) of the incidence matrix M(lambda, mu) are binary quartics, and their
     resultants on the lines (3,4), (3,5), (3,6) at a = 5 have N(Res) = 2^36 17^12, 2^52 47^4, 191^4 9871^4 57601^4; of these primes
     only 57601 is = 1 (mod 32) (191, 9871 have residue degree > 1).
 E4 [T]  Groebner bases of the 2x2 minors over GF(p) at two primes p = 1 (mod 32) above 2^31: unit ideal on 116 of the 153 general lines at
     a = 5 and on 166 of 171 at a = 6; zero-dimensional on the rest (37, 5).  Characteristic-0 torsion zeros on the coset (all 16
     identifications at P = 2^61 - 4351) on 9 of the 37 (16 zeros) and 4 of the 5 (8 zeros).
 E5 [T]  accidents on the coset: none at the primes p = 1 (mod 32) below 2^10 for the six degenerate and representative lines, and none at
     57601 for (3, 6).
Runtime: about 40 s on one core (38 s measured), about 80 MB.  The prize is not proved.
"""
import itertools, time, sys
import sympy as sp

N = 32; n = 16
R = [0, 1, 2, 8, 14, 16, 17, 18, 20, 26]; Q = [6, 9, 10, 11]
ZERO = [0] * n; ONE = [1] + [0] * (n - 1)
add = lambda a, b: [x + y for x, y in zip(a, b)]
sub = lambda a, b: [x - y for x, y in zip(a, b)]
neg = lambda a: [-x for x in a]
iszero = lambda a: not any(a)
def mul(a, b):
    r = [0] * (2 * n)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y: r[i + k] += x * y
    return [r[i] - r[i + n] for i in range(n)]
def zrot(v, s):
    s %= N; sign = 1
    if s >= n: s -= n; sign = -1
    r = [0] * n
    for i, c in enumerate(v):
        if c:
            k = i + s
            if k >= n: r[k - n] -= sign * c
            else: r[k] += sign * c
    return r
def esyms(T, mmax):
    E = [ONE] + [ZERO] * mmax
    for cnt, x in enumerate(T):
        for m in range(min(cnt + 1, mmax), 0, -1): E[m] = add(E[m], zrot(E[m - 1], x))
    return E
def norm(c):
    a = list(c)
    while len(a) > 1:
        am = [(-x if i % 2 else x) for i, x in enumerate(a)]
        r = [0] * (2 * len(a))
        for i, x in enumerate(a):
            if x:
                for k, y in enumerate(am):
                    if y: r[i + k] += x * y
        p = [r[i] - r[i + len(a)] for i in range(len(a))]; a = p[0::2]
    return a[0]
def sigma(c, s):
    r = [0] * n
    for i, ci in enumerate(c):
        if ci:
            e = (i * s) % N
            if e < n: r[e] += ci
            else: r[e - n] -= ci
    return r
def exact_div(a, b):
    bstar = ONE
    for s in range(3, N, 2): bstar = mul(bstar, sigma(b, s))
    nb = norm(b); num = mul(a, bstar)
    assert all(x % nb == 0 for x in num); return [x // nb for x in num]

ER = esyms(R, 10); EQ = esyms(Q, 4); cQ = EQ[4]
gR = lambda m: ER[m] if 0 <= m <= 10 else ZERO
def form(m):
    if m < 0 or m > 14: return [ZERO] * 4
    return [add(gR(m), mul(cQ, gR(m - 4))), gR(m - 1), gR(m - 2), gR(m - 3)]

def det(Mx):
    if len(Mx) == 1: return Mx[0][0]
    tot = ZERO
    for c in range(len(Mx)):
        if iszero(Mx[0][c]): continue
        term = mul(Mx[0][c], det([r[:c] + r[c + 1:] for r in Mx[1:]]))
        tot = add(tot, term) if c % 2 == 0 else sub(tot, term)
    return tot
def bf_add(f, g):
    L = max(len(f), len(g)); f = f + [ZERO] * (L - len(f)); g = g + [ZERO] * (L - len(g)); return [add(x, y) for x, y in zip(f, g)]
def bf_mul(f, g):
    r = [ZERO] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if iszero(x): continue
        for j, y in enumerate(g):
            if iszero(y): continue
            r[i + j] = add(r[i + j], mul(x, y))
    return r
def det_bf(Mx):
    if len(Mx) == 1: return Mx[0][0]
    tot = [ZERO]
    for c in range(len(Mx)):
        if all(iszero(x) for x in Mx[0][c]): continue
        term = bf_mul(Mx[0][c], det_bf([row[:c] + row[c + 1:] for row in Mx[1:]]))
        if c % 2: term = [neg(x) for x in term]
        tot = bf_add(tot, term)
    return tot
def sylvester_res(f, g):
    df, dg = len(f) - 1, len(g) - 1; S = df + dg
    A = [[ZERO] * i + f + [ZERO] * (S - df - 1 - i) for i in range(dg)] + [[ZERO] * i + g + [ZERO] * (S - dg - 1 - i) for i in range(df)]
    prev = ONE; sign = 1
    for kk in range(S - 1):
        if iszero(A[kk][kk]):
            sw = next((r for r in range(kk + 1, S) if not iszero(A[r][kk])), None)
            if sw is None: return ZERO
            A[kk], A[sw] = A[sw], A[kk]; sign = -sign
        for i in range(kk + 1, S):
            for j in range(kk + 1, S):
                A[i][j] = exact_div(sub(mul(A[i][j], A[kk][kk]), mul(A[i][kk], A[kk][j])), prev)
            A[i][kk] = ZERO
        prev = A[kk][kk]
    return A[S - 1][S - 1] if sign == 1 else neg(A[S - 1][S - 1])
def Mlm(c1, c2, a):
    rows = []
    for j in range(a):
        fu = form(14 - c1 + j); fw = form(14 - c2 + j); rows.append([[fu[i], neg(fw[i])] for i in range(4)])
    return rows

def roots(p):
    g = 2
    while True:
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) == p - 1: break
        g += 1
    return [pow(w, k, p) for k in range(1, N, 2)]
red = lambda v, w, p: sum(c * pow(w, i, p) for i, c in enumerate(v)) % p
def esym_mod(xs, p):
    e = [1]
    for x in xs:
        new = e + [0]
        for m in range(len(e), 0, -1): new[m] = (new[m] + x * e[m - 1]) % p
        e = new
    return e
comp = [x for x in range(N) if x not in R]
QS = [q for q in itertools.combinations(comp, 4) if sum(q) % N == sum(Q) % N]
def evec_tables(p):
    tabs = []
    for w in roots(p):
        pts = [pow(w, x, p) for x in range(N)]; eR = esym_mod([pts[x] for x in R], p)
        tabs.append([[sum(eR[m - i] * eQ[i] for i in range(5) if 0 <= m - i <= 10) % p for m in range(15)]
                     for eQ in (esym_mod([pts[x] for x in q], p) for q in QS)])
    return tabs
def rank1(e, ru, rw, p):
    g = lambda m: e[m] if 0 <= m <= 14 else 0
    U = [g(m) for m in ru]; W = [g(m) for m in rw]
    return all((U[i] * W[j] - U[j] * W[i]) % p == 0 for i, j in itertools.combinations(range(len(U)), 2))
def primes_1mod(hi): return [p for p in range(N + 1, hi + 1, N) if sp.isprime(p)]

def main():
    t0 = time.time()
    # E1
    assert all(iszero(x) for x in form(7)) and [m for m in range(1, 11) if iszero(ER[m])] == [4, 5, 6]
    assert len(QS) == 235
    print(f"E1 PASS  e_7 = 0 identically on the coset; 235 torsion points  [{time.time()-t0:.0f}s]", flush=True)
    # E2
    Pbig = next(c for c in range(2 ** 31 + 33, 2 ** 31 + 33 + 32 * 5000, 32) if sp.isprime(c)); wb = roots(Pbig)[0]
    def rank_mod(rows, p):
        Mx = [list(r) for r in rows]; rk = 0
        for c in range(len(Mx[0])):
            piv = next((i for i in range(rk, len(Mx)) if Mx[i][c] % p), None)
            if piv is None: continue
            Mx[rk], Mx[piv] = Mx[piv], Mx[rk]; iv = pow(Mx[rk][c], p - 2, p); Mx[rk] = [v * iv % p for v in Mx[rk]]
            for i in range(len(Mx)):
                if i != rk and Mx[i][c] % p:
                    f = Mx[i][c]; Mx[i] = [(v - f * u) % p for v, u in zip(Mx[i], Mx[rk])]
            rk += 1
        return rk
    expect = {11: 1, 10: 2 ** 10, 8: 2 ** 10, 9: 0}
    for c1, nm in expect.items():
        p0 = 14 - c1; conds = [m for m in range(p0, p0 + 5) if m != 7]; A = [form(m) for m in conds]
        mval = det(A)
        if nm == 0:
            assert iszero(mval)
            Am = [[red(x, wb, Pbig) for x in row] for row in A]
            assert rank_mod(Am, Pbig) == 3 and rank_mod([r[1:] for r in Am], Pbig) == 3, "E2: consistency"
            continue
        C = [det([r[1:] for i, r in enumerate(A) if i != j]) for j in range(4)]; C = [c if j % 2 == 0 else neg(c) for j, c in enumerate(C)]
        for col in range(4):
            s = ZERO
            for j in range(4): s = add(s, mul(C[j], A[j][col]))
            assert s == (mval if col == 0 else ZERO), "E2: Cramer identity"
        assert abs(norm(mval)) == nm, (c1, norm(mval))
    print(f"E2 PASS  degenerate a = 6 lines: identities with |N(m)| = 1, 2^10, 2^10 (c1 = 11, 10, 8); c1 = 9: m = 0, consistent  [{time.time()-t0:.0f}s]", flush=True)
    # E3
    target = {(3, 4): {2: 36, 17: 12}, (3, 5): {2: 52, 47: 4}, (3, 6): {191: 4, 9871: 4, 57601: 4}}
    RES = {}
    for (c1, c2), fac in target.items():
        Mx = Mlm(c1, c2, 5)
        fs = [f for f in (det_bf([Mx[i] for i in I]) for I in itertools.combinations(range(5), 4)) if any(not iszero(x) for x in f)]
        res = None
        for f, g in itertools.combinations(fs[:4], 2):
            r = sylvester_res(f, g)
            if not iszero(r): res = r; break
        assert res is not None
        assert sp.factorint(abs(norm(res))) == fac, ((c1, c2), sp.factorint(abs(norm(res))))
        RES[(c1, c2)] = res
    assert [q for q in (2, 17, 47, 191, 9871, 57601) if q % 32 == 1] == [57601]
    print(f"E3 PASS  resultant norms 2^36 17^12, 2^52 47^4, 191^4 9871^4 57601^4 on (3,4), (3,5), (3,6) at a = 5  [{time.time()-t0:.0f}s]", flush=True)
    # E4
    E1s, E2s, E3s = sp.symbols('E1 E2 E3')
    PRS = [Pbig, next(c for c in range(Pbig + 32, Pbig + 32 * 5000, 32) if sp.isprime(c))]
    def minors_mod(c1, c2, a, p, w):
        lin = lambda f: f[0] + f[1] * E1s + f[2] * E2s + f[3] * E3s
        U = [lin([red(x, w, p) for x in form(14 - c1 + j)]) for j in range(a)]; W = [lin([red(x, w, p) for x in form(14 - c2 + j)]) for j in range(a)]
        return [sp.expand(U[i] * W[j] - U[j] * W[i]) for i, j in itertools.combinations(range(a), 2)]
    P61 = 2305843009213689601; tabs61 = evec_tables(P61)
    expect4 = {5: (116, 37, 9, 16), 6: (166, 5, 4, 8)}
    for a in (5, 6):
        D = 14 + a; unit = zd = tl = tz = 0
        for c1, c2 in itertools.combinations(range(D), 2):
            if c2 == D - 1: continue
            v = []
            for p in PRS:
                F = [f for f in minors_mod(c1, c2, a, p, roots(p)[0]) if f != 0]
                G = sp.groebner(F, E1s, E2s, E3s, modulus=p, order='grevlex')
                v.append(list(G.exprs) == [1])
            assert v[0] == v[1]
            if v[0]: unit += 1; continue
            zd += 1
            ru = [14 - c1 + j for j in range(a)]; rw = [14 - c2 + j for j in range(a)]
            cnt = sum(all(rank1(tabs61[wi][qi], ru, rw, P61) for wi in range(16)) for qi in range(len(QS)))
            tl += cnt > 0; tz += cnt
        assert (unit, zd, tl, tz) == expect4[a], (a, unit, zd, tl, tz)
        print(f"E4 PASS  a = {a}: unit ideal on {unit} lines, zero-dimensional on {zd}; {tl} with characteristic-0 torsion zeros ({tz})  [{time.time()-t0:.0f}s]", flush=True)
    # E5
    small = primes_1mod(2 ** 10)
    lines = [((c1, 19), 6) for c1 in (11, 10, 9, 8)] + [((3, 4), 5), ((3, 5), 5), ((3, 6), 5)]
    for p in small + [57601]:
        tabs = evec_tables(p)
        for (c1, c2), a in lines:
            if p == 57601 and (c1, c2) != (3, 6): continue
            ru = [14 - c1 + j for j in range(a)]; rw = [14 - c2 + j for j in range(a)]
            for wi in range(16):
                for qi in range(len(QS)):
                    assert not rank1(tabs[wi][qi], ru, rw, p), ("E5: accident", p, (c1, c2), QS[qi])
    print(f"E5 PASS  no accidents at the {len(small)} primes = 1 mod 32 below 2^10 (7 lines) nor at 57601 for (3,6)  [{time.time()-t0:.0f}s]", flush=True)
    print(f"ALL PASS ({time.time()-t0:.0f}s). The prize is not proved.")

if __name__ == "__main__":
    main()
