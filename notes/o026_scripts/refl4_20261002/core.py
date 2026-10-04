import sys, math, cmath
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cofac import cofactor, t
import sympy
from sympy import Poly, factor_list, cyclotomic_poly, resultant, factorint, symbols
ks = eval(sys.argv[1]); n = int(sys.argv[2])
e0, es, K = cofactor(ks)
c, facs = factor_list(K.as_expr())
cyc = {Poly(cyclotomic_poly(d, t), t).as_expr(): d for d in range(1, 600)}
cores = [Poly(fa, t) for fa, mu in facs if fa not in cyc]
cycd = sorted(cyc[fa] for fa, mu in facs if fa in cyc for _ in range(mu))
print(f"ks={ks}: cyclotomic d's: {cycd}; cores: {[F.degree() for F in cores]}")
for F in cores:
    co = F.all_coeffs()
    print("  core coefficients (t^deg .. 1):", co)
    # Mahler measure of the core vs of G''
    roots = [complex(r) for r in Poly(F.as_expr(), t).nroots(n=30)]
    mahler = sum(math.log(abs(r)) for r in roots if abs(r) > 1)
    print(f"  Mahler measure of core: {mahler:.6f}   (per degree of G'' it is the whole archimedean mass since cyclotomics contribute 0)")
    # resultant with Phi_{2n} = t^n + 1 : its prime factors are the accident primes of this configuration at this rung
    R = resultant(F.as_expr(), t**n + 1, t)
    print(f"  Res(core, t^{n}+1) = {R}  = {factorint(abs(R))}")
    # root-count statistics mod primes = 1 mod 4 (so that t^4 = r is solvable) up to 3000
    primes = [p for p in sympy.primerange(5, 4000) if p % 4 == 1]
    from collections import Counter
    cnt = Counter(len(Poly(F.as_expr(), t, modulus=p).ground_roots()) for p in primes)
    print(f"  root counts mod p (p = 1 mod 4, {len(primes)} primes): {dict(sorted(cnt.items()))}")
    # is the core a polynomial in t^4?  reciprocal?
    print("  polynomial in t^4:", all(co[i] == 0 for i in range(len(co)) if (len(co) - 1 - i) % 4), " reciprocal:", co == co[::-1])
