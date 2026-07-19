# Fast exact vanishing test: precompute X^k mod Phi_n as integer vectors.
# sum_k c_k zeta^k = 0  <=>  sum_k c_k * red[k] = 0  (vector identity over Z).
import sympy as sp
from itertools import combinations
X = sp.symbols('X')

def reductions(n):
    Phi = sp.Poly(sp.cyclotomic_poly(n, X), X)
    d = Phi.degree()
    red = []
    for k in range(n):
        r = sp.rem(sp.Poly(X**k, X), Phi)
        co = r.all_coeffs()[::-1]
        co = [int(x) for x in co] + [0]*(d - len(co))
        red.append(co)
    return red, d

def run(n, jmax, wmax=2):
    red, d = reductions(n)
    divs = [x for x in range(2, n+1) if n % x == 0]
    def psum_zero(M, i):
        acc = [0]*d
        for a in M:
            for t, val in enumerate(red[(i*a) % n]):
                acc[t] += val
        return not any(acc)
    def inv(M, dd):
        st = n//dd; S = set(M)
        return all(((a+st) % n) in S for a in S)
    print(f"--- n={n} (primes {sorted(sp.primefactors(n))}) ---", flush=True)
    for w in range(1, wmax+1):
        for j in range(1, jmax+1):
            A = [M for M in combinations(range(n), j) if all(psum_zero(M,i) for i in range(1,w+1))]
            if not A: continue
            bad = [M for M in A if not any(inv(M,dd) for dd in divs if dd > w)]
            flag = "  <-- COUNTEREXAMPLE" if bad else ""
            print(f"  w={w} j={j}: vanishing={len(A):6d}  not-invariant={len(bad):5d}{flag}", flush=True)
            for M in bad[:3]: print(f"      {M}", flush=True)

run(30, 10, 2)
run(105, 9, 1)
