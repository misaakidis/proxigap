"""NS1003 -- THE REAL FORM: the corner middle layer is a cancellation of positive reals.

Runtime approximately 30 s.  Stdlib only.  Companion to ns1003dg_fold.py and ns1003dh_moments.py.

Write nu_u = e_u(T) conj(e_u(T)) = |e_u(T)|^2.  Three facts, each one line:

  (R1) e_{m-u}(T) = e_m(T) conj(e_u(T)),  because P_T(X) = e_m prod_c (X + conj(s_c)) -- P_T is
       self-reciprocal up to the unit e_m.  Hence nu_u = nu_{m-u}: the sequence is a PALINDROME.

  (R2) nu_u is totally real and totally NON-NEGATIVE, at every archimedean place.

  (R3) the alternating autocorrelation of P_T with its own reflection is SECTION-FREE:
       on |z| = 1,  (1+s_c z)(1 - conj(s_c)/z) = z^{-1} s_c (z^2 - conj(s_c)^2)  and the signs
       square away, so

            P_T(z) conj(P_T(-z))  =  z^{-m} e_m prod_{c in V} (z^2 - zeta_h^{-c}) ,

       whose circle average gives    sum_u (-1)^u nu_u  =  e_m conj(q_{m/2}) ,
       and more generally sum_w (-1)^w e_{w-t} conj(e_w) is e_m times a section-free constant,
       and is zero for every odd shift t.  (e_m = prod_c eps_c zeta^c is a unit, so the whole
       correlation sequence of a section is pinned down up to one global unit -- this is the
       commitment that survives to the next depth.)

THE CONSEQUENCE.  At the middle layer j = m/2 in the corner, q_{m/2} = 0, so the alternating sum
vanishes; with the palindrome that collapses to

            nu_j  =  2 ( nu_0 - nu_1 + nu_2 - ... + nu_{j-1} )          (j odd)

so the partial alternating sum A_{j-1} is automatically >= 0, and

            e_j(T) = 0   <=>   A_{j-1} = 0 .

That is the corner middle layer with no 2-adics at all: a cancellation among SQUARED ABSOLUTE
VALUES.  Every even-index term is strictly positive (Lucas: e_u is a unit for even u), so at least
one odd layer is non-zero -- but that is all averaging gives, which is the honest reason (K1) is not
a soft consequence.

TESTS
  R1  palindrome                        R5  nu_u > 0 for even u
  R2  totally real                      R6  corner middle layer: nu_j = 2 A_{j-1}
  R3  alternating sum section-free      R7  A_{j-1} >= 0 at every embedding (derived)
  R4  shifted correlation section-free, zero for odd shift
"""
import random, sys
from math import comb

random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
    return n

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: out[k - h] -= a * b
            else: out[k] += a * b
    return out

def conj(A, h):
    o = [0] * h; o[0] = A[0]
    for i in range(1, h): o[h - i] = -A[i]
    return o

def ground(V, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        n = len(P); Q = [[0] * h for _ in range(n + 1)]
        for i in range(n):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c, h))]
        P = Q
    return P

def flip(P, s, h):
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = [a - b for a, b in zip(P[i], rotm(prev, s, h))]
        Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        R.append([a - 2 * b for a, b in zip(P[i], rotm(Q[i - 1], s, h))])
    return R

def section(V, F, h):
    P = ground(V, h)
    for s in V:
        if s in F: P = flip(P, s, h)
    return P

def qcoeff(d, n, h):
    q = [0] * h
    for i in range(n + 1):
        e = (2 * d * i) % (2 * h)
        if e >= h: q[e - h] -= 1
        else: q[e] += 1
    return q

def embed(A, h, t):
    """numeric value at zeta -> exp(i pi (2t+1)/h), returned as a complex number."""
    import cmath
    z = cmath.exp(1j * cmath.pi * (2 * t + 1) / h)
    return sum(A[i] * z ** i for i in range(h))

fails = []
CORR = {}
n1 = n2 = n3 = n4 = n5 = n6 = n7 = 0

for k in (3, 4, 5):
    h = 1 << k
    for d in (range(1, h) if k < 5 else (4, 8, 12, 16, 24)):
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for trial in range(3 if k == 3 else 2):
            F = set(c for c in V if random.randint(0, 1))
            E = section(V, F, h); em = E[m]
            nu = [mul(E[u], conj(E[u], h), h) for u in range(m + 1)]
            for u in range(m + 1):
                n1 += 1
                if mul(em, conj(E[u], h), h) != E[m - u]: fails.append("R1 %d %d %d" % (k, d, u))
                n2 += 1
                if conj(nu[u], h) != nu[u] or nu[u] != nu[m - u]: fails.append("R2 %d %d %d" % (k, d, u))
            S = [0] * h
            for u in range(m + 1):
                S = [x - y for x, y in zip(S, nu[u])] if u % 2 else [x + y for x, y in zip(S, nu[u])]
            n3 += 1
            if S != mul(em, conj(qcoeff(d, m // 2, h), h), h): fails.append("R3 %d %d" % (k, d))
            # R4 shifted alternating correlation: section-FREE, and zero for odd shift
            for t in range(0, min(m, 6)):
                A = [0] * h
                for w in range(t, m + 1):
                    p = mul(E[w - t], conj(E[w], h), h)
                    A = [x - y for x, y in zip(A, p)] if w % 2 else [x + y for x, y in zip(A, p)]
                n4 += 1
                if t % 2 and any(A): fails.append("R4odd %d %d %d" % (k, d, t))
                A = mul(conj(em, h), A, h)      # strip the unit e_m
                key = (k, d, t)
                if key in CORR:
                    if CORR[key] != A: fails.append("R4 %d %d %d" % (k, d, t))
                else:
                    CORR[key] = A
            for u in range(0, m + 1, 2):
                n5 += 1
                if not any(nu[u]): fails.append("R5 %d %d %d" % (k, d, u))
            j = m // 2; b = v2(j + 1)
            if a + b >= k:
                Aj = [0] * h
                for u in range(j):
                    Aj = [x - y for x, y in zip(Aj, nu[u])] if u % 2 else [x + y for x, y in zip(Aj, nu[u])]
                n6 += 1
                if nu[j] != [2 * x for x in Aj]: fails.append("R6 %d %d" % (k, d))
                for t in range(h):
                    n7 += 1
                    if embed(Aj, h, t).real < -1e-6: fails.append("R7 %d %d %d" % (k, d, t))

print("R1  e_{m-u} = e_m conj(e_u)  (self-reciprocal)          : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("R1") for f in fails) else "FAIL"))
print("R2  nu_u totally real and palindromic                   : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("R2") for f in fails) else "FAIL"))
print("R3  sum_u (-1)^u nu_u = e_m conj(q_{m/2}), section-free : %d cells : %s"
      % (n3, "PASS" if not any(f.startswith("R3") for f in fails) else "FAIL"))
print("R4  shifted alternating correlation is e_m times a section-free constant : %d cells : %s"
      % (n4, "PASS" if not any(f.startswith("R4") for f in fails) else "FAIL"))
print("R5  nu_u > 0 for every even u                           : %d cells : %s"
      % (n5, "PASS" if not any(f.startswith("R5") for f in fails) else "FAIL"))
print("R6  corner middle layer: nu_j = 2 A_{j-1}               : %d cells : %s"
      % (n6, "PASS" if not any(f.startswith("R6") for f in fails) else "FAIL"))
print("R7  hence A_{j-1} >= 0 at every embedding               : %d cells : %s"
      % (n7, "PASS" if not any(f.startswith("R7") for f in fails) else "FAIL"))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the corner middle layer is exactly  A_{j-1} = sum_{u<j} (-1)^u |e_u|^2  vanishing,")
print("          a cancellation among squared absolute values, with A_{j-1} >= 0 automatic")
