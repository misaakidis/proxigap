# Factor the cofactor K = G''/(exact cyclotomic part) over Z and test the splitting of each irreducible factor at primes p = 1 mod 2n:
# abelian (cyclotomic-type) factors have root counts 0 or deg at every such p; non-abelian ones show intermediate counts.
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid import integer_G
from resid2 import exact_mult
from carryE import divide, mult_tminus1
import sympy
from sympy import Poly, symbols, factor_list, GF
t = symbols('t')

def cofactor(ks):
    f = integer_G(ks)
    e0, K = mult_tminus1(dict(f))
    es = {}
    for m in (1, 2, 4, 8, 16, 32, 64, 128):
        e = exact_mult(K, m)
        for _ in range(e): K = divide(K, m)
        es[m] = e
    lo = min(K); P = [0] * (max(K) - lo + 1)
    for e, g in K.items(): P[e - lo] = g
    return e0, es, Poly(list(reversed(P)), t)

def root_count_mod(poly, p):
    return len(Poly(poly.as_expr(), t, modulus=p).ground_roots())

if __name__ == "__main__":
    ks = eval(sys.argv[1]); n = int(sys.argv[2])     # harness n: points on the 2n-gon, prize-type primes p = 1 mod 2n
    e0, es, K = cofactor(ks)
    print(f"ks={ks} n={n}: e0={e0} e={es} deg K = {K.degree()}  content/lc: {K.LC()}, K(1) = {K.eval(1)}")
    t0 = time.time()
    c, facs = factor_list(K.as_expr())
    print(f"factored over Z in {time.time()-t0:.1f}s: constant {c}, factors (degree, multiplicity):", [(Poly(fa, t).degree(), mu) for fa, mu in facs])
    primes = [p for p in range(2 * n + 1, 20000, 2 * n) if sympy.isprime(p)][:24]
    print("primes = 1 mod 2n tested:", primes)
    for fa, mu in facs:
        F = Poly(fa, t); d = F.degree()
        counts = [root_count_mod(F, p) for p in primes]
        # roots of order exactly 2n in F_p (the primitive band): count roots r with r^n = -1
        band = []
        for p in primes:
            Fp = Poly(fa, t, modulus=p)
            rs = [int(r) % p for r in Fp.ground_roots().keys()]
            band.append(sum(1 for r in rs if pow(r, n, p) == p - 1))
        print(f"  factor deg {d}: root counts mod p: {counts}  | roots in the primitive 2n-band: {band}")
