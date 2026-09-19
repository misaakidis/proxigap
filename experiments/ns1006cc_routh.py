r"""Routh's algorithm on the first-digit law (TD_2).   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 114.
Horizon: F_2[[w]], q = 1 + w, x_a = q^{v_a}, E(Y) = prod (1 + x_a Y) = sum e_j Y^j.  (TD_2): sum_{0<j<n} v(e_j) <= v(Delta_{n-1}), Delta_k the Hurwitz minors
(Orlando: Delta_{n-1} = prod_{a<b} (x_a + x_b), in characteristic 2 the Vandermonde).  Routh's first column is rho_k = Delta_k / Delta_{k-1}.
Exact arithmetic: polynomials in w over F_2 as Python ints (carry-less), fraction-free Routh array (every entry is a Hurwitz minor), v = number of trailing zeros.
  H1  over Q, positive x (the real twin): Stieltjes' continuant  e_{2m} = sum_{sparse I in [1,n-1]} beta_I,  e_{2m+1} = e_1 sum_{sparse I in [2,n-1]} beta_I,
      beta_i = rho_{i+1}/rho_{i-1};  rho_k is the left-packed term of e_k, so e_k >= rho_k and  prod (x_a+x_b) = prod rho_k <= prod e_k  (Hadamard for the Hurwitz matrix)
  R1  Delta_k = sum_{|S|=k} q^{sigma(S)} Vand(q^S)                                   (Hall-Littlewood at t = -1, reduced mod 2)
  R2  Routh = weighted deletion:  Delta_k A_k(Y^2) + Delta_{k-1} Y A_{k+1}(Y^2) = sum_{|S|=k} c_S^2 E_{T\S}(Y),  c_S = q^{sigma(S)} Vand(q^S);
      in particular Delta_{k-1} Delta_{k+1} = sum_S c_S^2 e_1(T\S):  rho_{k+1}/rho_k is the c^2-weighted mean centre of gravity of the complements
  R3  n even: v(Delta_{2m}) = v(Delta_{2m-1}) (every second pivot is a unit) and the odd pivots are positive and non-decreasing, 0 < r_1 <= r_3 <= ...
      -- all subsets of [0,16) containing 0, n = 2, 4, 6, 8
  X1  termwise Fischer v(e_k) <= v(rho_k) is FALSE (the 4-arc)
  X2  the law along the Routh orbit, D(F_k) <= Omega(F_k), is FALSE (counts asserted): the remainders leave the class on which the law holds
  X3  the tail law  sum_{j>=k} v(e_j) <= v(Delta_{n-1}/Delta_{k-1})  holds for n <= 7 and FAILS twice at n = 8 (witness asserted: D = Omega = 52, v(e_4) = 28)
(TD_2) itself is re-checked on every set visited (0 violations).
"""
import itertools, random
from fractions import Fraction as Fr
from math import prod
def clmul(a, b):
    if bin(a).count("1") > bin(b).count("1"): a, b = b, a
    r = 0
    while a:
        l = a & -a; r ^= b * l; a ^= l
    return r
def divex(a, b):
    if a == 0: return 0
    db = b.bit_length(); q = 0
    while a.bit_length() >= db:
        s = a.bit_length() - db; q |= 1 << s; a ^= b << s
    assert a == 0, "inexact division"
    return q
def qpow(v):
    x = 1; b = 0
    while v:
        if v & 1: x ^= x << (1 << b)
        v >>= 1; b += 1
    return x
def ordw(x): return (x & -x).bit_length() - 1
def records(V):
    e = [1] + [0] * len(V)
    for v in V:
        x = qpow(v)
        for j in range(len(V), 0, -1): e[j] ^= clmul(x, e[j - 1])
    return e
def omega(V): return sum(((a - b) & -(a - b)) for a, b in itertools.combinations(V, 2))
def vand(S):
    r = 1
    for a, b in itertools.combinations(S, 2): r = clmul(r, qpow(a) ^ qpow(b))
    return r
def routh(e):
    """fraction-free Routh array from the e_0 end: A[k][j] = Hurwitz minor (rows 1..k; columns 1..k-1, k+j), A[k][0] = Delta_k"""
    rows = [e[0::2], e[1::2]]; k = 1
    while True:
        A, B = rows[k - 1], rows[k]
        new = [divex(clmul(B[0], A[j + 1]) ^ clmul(A[0], B[j + 1] if j + 1 < len(B) else 0), rows[k - 2][0] if k >= 2 else 1) for j in range(len(A) - 1)]
        if not new: return rows
        rows.append(new); k += 1
def sparse(lo, hi, m):
    if m == 0: yield (); return
    for i in range(lo, hi + 1):
        for rest in sparse(i + 2, hi, m - 1): yield (i,) + rest
def H1():
    random.seed(3); cnt = 0
    for n in range(2, 9):
        for _ in range(40):
            xs = [Fr(random.randint(1, 50), random.randint(1, 7)) for _ in range(n)]
            e = [Fr(1)] + [Fr(0)] * n
            for x in xs:
                for j in range(n, 0, -1): e[j] += x * e[j - 1]
            rows = [e[0::2], e[1::2]]
            while True:
                A, B = rows[-2], rows[-1]
                new = [A[j + 1] - A[0] / B[0] * (B[j + 1] if j + 1 < len(B) else 0) for j in range(len(A) - 1)]
                if not new: break
                rows.append(new)
            rho = [r[0] for r in rows]; beta = {i: rho[i + 1] / rho[i - 1] for i in range(1, n)}
            for k in range(1, n + 1):
                s = sum(prod(beta[i] for i in I) for I in sparse(1 + k % 2, n - 1, k // 2)) * (e[1] if k % 2 else 1)
                assert s == e[k] and e[k] >= rho[k] > 0, "H1"; cnt += 1
            assert prod(a + b for a, b in itertools.combinations(xs, 2)) == prod(rho[1:n]) <= prod(e[1:n]), "H1 Hadamard"
    print(f"PASS H1  over Q, positive x: {cnt} continuant identities, e_k >= rho_k > 0, prod(x_a+x_b) = prod rho_k <= prod e_k")
def R12():
    c1 = c2 = 0
    for n in range(2, 7):
        for V in itertools.combinations(range(8), n):
            if V[0]: continue
            A = routh(records(V))
            for k in range(0, n):
                rhs = [0] * (n - k + 1); dk = 0
                for S in itertools.combinations(V, k):
                    c = clmul(qpow(sum(S)), vand(S)); dk ^= c; c = clmul(c, c)
                    for j, x in enumerate(records([v for v in V if v not in S])): rhs[j] ^= clmul(c, x)
                assert dk == A[k][0], "R1"; c1 += 1
                lhs = [0] * (n - k + 1)
                for j, x in enumerate(A[k]): lhs[2 * j] ^= clmul(A[k][0], x)
                for j, x in enumerate(A[k + 1]): lhs[2 * j + 1] ^= clmul(A[k - 1][0] if k else 1, x)
                assert lhs == rhs, "R2"; c2 += 1
                if k >= 1: assert rhs[1] == clmul(A[k - 1][0], A[k + 1][0]), "R2 centre of gravity"
    print(f"PASS R1  Delta_k = sum_S q^sigma(S) Vand(S): {c1} minors          PASS R2  Routh orbit = c^2-weighted deletion: {c2} stages (subsets of [0,8))")
def sweep():
    orbit_bad = {}; tail_bad = {}; paired = 0; npair = 0; negpiv = None; td = 0; wit = []
    for n in range(2, 9):
        ob = tb = 0
        for V in itertools.combinations(range(16), n):
            if V[0]: continue
            e = records(V); A = routh(e); ve = [ordw(x) for x in e]
            d = [ordw(r[0]) for r in A]                                        # d[k] = v(Delta_k), k = 0..n
            assert d[n - 1] == omega(V), "Orlando = Vandermonde"
            assert sum(ve[1:n]) <= d[n - 1], "(TD_2)"; td += 1
            if n % 2 == 0:
                npair += 1; paired += all(d[k] == d[k - 1] for k in range(2, n + 1, 2))
                ro = [d[k] - d[k - 1] for k in range(1, n, 2)]
                assert ro[0] > 0 and all(a <= b for a, b in zip(ro, ro[1:])), "R3 monotone"
            r = [0] + [d[k] - d[k - 1] for k in range(1, n + 1)]
            if negpiv is None and min(r) < 0: negpiv = (V, r[1:n])
            Rv = [[ordw(x) - (d[k - 1] if k else 0) for x in row] for k, row in enumerate(A)]     # true Routh rows (no entry vanishes in this range)
            for k in range(1, n - 1):
                m = n - k; g = [(Rv[k] if i % 2 == 0 else Rv[k + 1])[i // 2] for i in range(1, m)]
                if sum(g) > sum(r[k + 1:n]): ob += 1; break
            if any(sum(ve[k:n]) > d[n - 1] - d[k - 1] for k in range(1, n)): tb += 1; wit.append((V, ve[1:n], d[n - 1]))
        orbit_bad[n] = ob; tail_bad[n] = tb
    assert paired == npair == 9908, "R3"
    print(f"PASS R3  n even: every second pivot is a unit and 0 < r_1 <= r_3 <= ..., {paired}/{npair} sets;   (TD_2) re-checked on {td} sets, 0 violations")
    e = records([0, 1, 2, 3]); A = routh(e)
    assert ordw(e[2]) == 2 and ordw(A[2][0]) - ordw(A[1][0]) == 0
    print("PASS X1  termwise Fischer is false: 4-arc, v(e_2) = 2 > v(rho_2) = 0;   first negative pivot (n odd):", negpiv)
    assert orbit_bad == {2: 0, 3: 0, 4: 0, 5: 105, 6: 72, 7: 476, 8: 516}, orbit_bad
    print("PASS X2  the law along the Routh orbit is false: violating sets by n:", {k: v for k, v in orbit_bad.items() if v})
    assert tail_bad == {2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 2}, tail_bad
    assert wit[0] == ((0, 1, 4, 6, 9, 10, 11, 15), [4, 4, 4, 28, 4, 4, 4], 52)
    print("PASS X3  the tail law holds for n <= 7 and fails twice at n = 8:", wit)
if __name__ == "__main__":
    H1(); R12(); sweep()
