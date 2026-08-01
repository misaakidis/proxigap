#!/usr/bin/env python3
"""What distinguishes the eight N_sp = 1 primes at (n,m) = (32,8)?

BAD  (N_sp = 1): 1153 1217 1249 1409 2113 2689 3457 4001
GOOD (N_sp = 0): 1601 1697 1889 2017 2081 2273 2593 2657 2753 3041 3137 3169 3329 3361 3617

TWO ANGLES.

(A) A CHEAP BATTERY -- congruences, 2-adic data, power-residue conditions, orders.  The
corpus records for its own w = 4 exceptional family that "No congruence discriminator
exists -- the resultant is the sole known one", so a negative here is expected and worth
confirming at w = 2 independently.

(B) THE RESULTANT, which the corpus names as the sole discriminator.  A sporadic solution
S exists mod p exactly when zeta of order 32 is a common root of
        f_S(X) = sum_{j in S} X^j        and        g_S(X) = sum_{j in S} X^{2j mod 32}
so p must divide the norm of the ideal (f_S(zeta), g_S(zeta)) in Z[zeta_32], and in
particular p | gcd(N f_S(zeta), N g_S(zeta)).  Both norms are computed EXACTLY: since
Phi_32(X) = X^16 + 1, reduction is just zeta^{16+r} = -zeta^r, so multiplication by
f_S(zeta) is a 16x16 integer matrix and the norm is its determinant, taken by Bareiss
fraction-free elimination.  The corpus's criterion is "monoprime-saturated window
resultant Res(Phi_n, f_D) = +-2^a p^{ceil(w/2)}", so at w = 2 the prediction is a shape
2^a * p^1 (times factors outside the window).
"""
import itertools, sys
from math import gcd, comb

BAD = [1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001]
GOOD = [1601, 1697, 1889, 2017, 2081, 2273, 2593, 2657, 2753, 3041, 3137, 3169, 3329, 3361, 3617]
n, m = 32, 8

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def v2(x):
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
def mun(nn, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//nn, p)
            xs = [pow(z, j, p) for j in range(nn)]
            if len(set(xs)) == nn: return xs
    raise RuntimeError
def order_mod(a, p):
    o = 1; x = a % p
    while x != 1: x = x*a % p; o += 1
    return o

print("(A) CHEAP BATTERY -- does anything separate BAD from GOOD?")
tests = {
    "p mod 64":      lambda p: p % 64,
    "p mod 128":     lambda p: p % 128,
    "p mod 256":     lambda p: p % 256,
    "v2(p-1)":       lambda p: v2(p-1),
    "(p-1)/2^v2 %8": lambda p: ((p-1) >> v2(p-1)) % 8,
    "p mod 3":       lambda p: p % 3,
    "p mod 5":       lambda p: p % 5,
    "p mod 7":       lambda p: p % 7,
    "2 is QR":       lambda p: pow(2, (p-1)//2, p) == 1,
    "2 is 4th pow":  lambda p: pow(2, (p-1)//4, p) == 1,
    "2 is 8th pow":  lambda p: pow(2, (p-1)//8, p) == 1,
    "ord(2) mod 32": lambda p: order_mod(2, p) % 32,
    "p in [n^2,2n^2]": lambda p: p < 2*n*n,
}
for name, f in tests.items():
    b = sorted({f(p) for p in BAD}); g = sorted({f(p) for p in GOOD})
    sep = set(b).isdisjoint(g)
    print(f"   {name:>17}: BAD {str(b):<28} GOOD {str(g):<32} SEPARATES: {sep}")
print("   => a value separates only if the two sets are disjoint.")

print("\n(B) THE RESULTANT. Exact norms in Z[zeta_32] via 16x16 determinants (Phi_32 = X^16+1).")
def reduce32(j):
    """zeta^j -> (sign, exponent mod 16)."""
    j %= 32
    return (-1, j-16) if j >= 16 else (1, j)

def norm_of(S, double=False):
    """N(sum_{j in S} zeta^{c*j}) with c = 2 if double, exactly, as det of the 16x16 mult matrix."""
    M = [[0]*16 for _ in range(16)]
    for k in range(16):
        for j in S:
            s, e = reduce32((2*j if double else j) + k)
            s2, e2 = reduce32(e) if e >= 0 else (1, e)
            M[e][k] += s
    # Bareiss fraction-free determinant
    A = [row[:] for row in M]; N = 16; prev = 1; sign = 1
    for i in range(N-1):
        if A[i][i] == 0:
            piv = next((r for r in range(i+1, N) if A[r][i] != 0), None)
            if piv is None: return 0
            A[i], A[piv] = A[piv], A[i]; sign = -sign
        for r in range(i+1, N):
            for c in range(i+1, N):
                A[r][c] = (A[r][c]*A[i][i] - A[r][i]*A[i][c])//prev
        prev = A[i][i]
    return sign*A[N-1][N-1]

def zero_fibre_rep(p):
    xs = mun(n, p); x2 = [(v*v) % p for v in xs]
    h = n//2; tab = {}
    for k in range(m+1):
        for S in itertools.combinations(range(h), k):
            tab.setdefault((k, sum(xs[j] for j in S) % p, sum(x2[j] for j in S) % p), []).append(S)
    st = n//4
    cos = [frozenset((a+k*st) % n for k in range(4)) for a in range(st)]
    BU = {tuple(sorted(a | b)) for a, b in itertools.combinations(cos, 2)}
    for k in range(m+1):
        for S in itertools.combinations(range(h, n), k):
            s1 = sum(xs[j] for j in S) % p; s2 = sum(x2[j] for j in S) % p
            for T in tab.get((m-k, (-s1) % p, (-s2) % p), ()):
                U = tuple(sorted(T+S))
                if U not in BU: return U
    return None

print(f"   {'p':>6} {'orbit rep':>30} {'N(f)':>18} {'N(g)':>18} {'gcd':>16} {'p|gcd':>6} {'gcd/2^a':>12}")
for p in BAD:
    S = zero_fibre_rep(p)
    a, b = norm_of(S, False), norm_of(S, True)
    g = gcd(abs(a), abs(b))
    odd = g >> v2(g) if g else 0
    print(f"   {p:>6} {str(S):>30} {a:>18} {b:>18} {g:>16} {str(g % p == 0):>6}"
          f" {odd:>12}")
    sys.stdout.flush()
