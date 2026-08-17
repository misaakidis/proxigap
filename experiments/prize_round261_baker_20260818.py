#!/usr/bin/env python3
"""R261: Baker certification search (level 16 model).
Search for NON-TORSION algebraic nodes w0 with 2-tangent degree >= 2:
  |N(w0 - y)| = 2^k (up to sign) for >= 2 torsion points y in +-mu_16.
Two searches:
  A) coefficient box: w0 in Z[zeta_16], coeffs in [-B, B], test all 32 shifts.
  B) S-unit equation box: U = zeta^t * u3^a u5^b u7^c (1-zeta)^m, test 1-U an S2-unit
     (solutions of U + V = 1 in S2-units <-> tangent pairs).
Exact integer arithmetic via 8x8 multiplication-matrix determinants."""
import itertools, time
from fractions import Fraction

N8 = 8  # degree of Q(zeta_16)

def mulmat(a):
    """8x8 integer matrix of multiplication by a(zeta) in Z[zeta], zeta^8 = -1."""
    M = [[0]*N8 for _ in range(N8)]
    for j in range(N8):          # image of zeta^j
        # a * zeta^j: shift with wrap zeta^8 = -1
        for i, c in enumerate(a):
            k = i + j
            s = 1
            while k >= N8: k -= N8; s = -s
            M[k][j] += s*c
    return M

def det_int(M):
    """Integer determinant via fraction-free Gaussian elimination (Bareiss)."""
    A = [row[:] for row in M]; n = len(A); sign = 1; prev = 1
    for k in range(n-1):
        if A[k][k] == 0:
            for i in range(k+1, n):
                if A[i][k]: A[k], A[i] = A[i], A[k]; sign = -sign; break
            else: return 0
        for i in range(k+1, n):
            for j in range(k+1, n):
                A[i][j] = (A[i][j]*A[k][k] - A[i][k]*A[k][j])//prev
            A[i][k] = 0
        prev = A[k][k]
    return sign*A[n-1][n-1]

def norm(a):
    return det_int(mulmat(a))

def is_pm_2power(v):
    v = abs(v)
    return v != 0 and (v & (v-1)) == 0

# torsion: zeta^j, j = 0..15 (zeta^8 = -1: zeta^j for j>=8 = -zeta^(j-8))
def torsion_vec(j):
    a = [0]*N8
    if j < 8: a[j] = 1
    else: a[j-8] = -1
    return a

TORS = [tuple(torsion_vec(j)) for j in range(16)]
TORS_SET = set(TORS)

def sub(a, b): return [x-y for x,y in zip(a,b)]

def search_A(B=1, report_min=2):
    print(f"-- Search A: coefficient box B={B} ({(2*B+1)**N8} elements) --")
    t0 = time.time(); found = []
    for coeffs in itertools.product(range(-B, B+1), repeat=N8):
        if all(c == 0 for c in coeffs): continue
        if coeffs in TORS_SET: continue
        tangency = 0; hits = []
        for j, tv in enumerate(TORS):
            d = sub(coeffs, tv)
            if all(x == 0 for x in d): tangency = -99; break   # torsion itself
            nv = norm(d)
            if is_pm_2power(nv): tangency += 1; hits.append(j)
        if tangency >= report_min:
            found.append((coeffs, tangency, hits))
    print(f"   non-torsion elements with 2-tangency >= {report_min}: {len(found)}  [{time.time()-t0:.0f}s]")
    tally = {}
    for c,t,h in found: tally[t] = tally.get(t,0)+1
    print("   tangency histogram:", dict(sorted(tally.items())))
    best = sorted(found, key=lambda x: -x[1])[:6]
    for c,t,h in best: print("   e.g.", c, "tangency", t, "at shifts", h)
    return found

def poly_mul(a, b):
    r = [0]*N8
    for i, x in enumerate(a):
        if not x: continue
        for j, y in enumerate(b):
            if not y: continue
            k = i+j; s = 1
            while k >= N8: k -= N8; s = -s
            r[k] += s*x*y
    return r

def search_B(E=3, M=6):
    """S-unit box: U = zeta^t * prod u_a^{n_a} * (1-zeta)^m; test V = 1-U S2-unit.
    u_a = (1-zeta^a)/(1-zeta): compute numerators and track (1-zeta)-powers exactly:
    U_num = zeta^t * prod (1-zeta^a)^{n_a>0} * (1-zeta)^{m + sum...}: to stay integral,
    clear denominators: test whether N(1-U) is +-2^k times N(denominator)-consistent:
    equivalently N(numer(1-U)) is a 2-power (denominators are S2 anyway)."""
    print(f"-- Search B: S-unit exponent box |n|<={E}, |m|<={M} --")
    t0 = time.time()
    one = [1]+[0]*7
    zeta = [0,1]+[0]*6
    def onemz(a):  # 1 - zeta^a
        return sub(one, torsion_vec(a % 16))
    gens = [onemz(3), onemz(5), onemz(7)]
    base = onemz(1)
    # represent U = zeta^t * prod gens^{p_i} * base^{q} / (prod gens^{neg} * base^{negq})
    sols = 0; nontriv = []
    rng = range(-E, E+1)
    for t in range(16):
        zt = torsion_vec(t)
        for n1 in rng:
            for n2 in rng:
                for n3 in rng:
                    for m in range(-M, M+1):
                        # numerator and denominator of U
                        num = zt[:]; den = one[:]
                        for g, e in ((gens[0], n1), (gens[1], n2), (gens[2], n3), (base, m - (n1+n2+n3))):
                            if e > 0:
                                for _ in range(e): num = poly_mul(num, g)
                            elif e < 0:
                                for _ in range(-e): den = poly_mul(den, g)
                        # V = 1 - U = (den - num)/den ; U+V=1
                        w = sub(den, num)
                        if all(x == 0 for x in w): continue
                        nw = norm(w)
                        if is_pm_2power(nw):
                            sols += 1
                            # tangent-node reconstruction: w0 = y + delta*U-type; record if
                            # U itself is NOT torsion (nontrivial solution)
                            if tuple(num) not in TORS_SET or tuple(den) != tuple(one):
                                nontriv.append((t, n1, n2, n3, m))
    print(f"   S2-unit-equation solutions U+V=1 found: {sols} ({len(nontriv)} with nontrivial U) [{time.time()-t0:.0f}s]")
    # classify a sample
    for s in nontriv[:8]: print("   sol:", s)
    return sols, nontriv

if __name__ == "__main__":
    fA = search_A(B=1, report_min=2)
    fA2 = search_A(B=2, report_min=3) if True else None
    search_B(E=2, M=4)
