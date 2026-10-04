# Galois structure of the folded cores. Core = Q(t^4), Q reciprocal of degree 2d, Q(u) = u^d S(u + 1/u).
# For n=32, S is a cubic: exact Galois group. For n=64, S has degree 11: cycle-type statistics of Frobenius (Chebotarev).
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from folded_fac import folded, cyc, t
from sympy import Poly, factor_list, symbols, discriminant, factorint, galois_group, primerange
from sympy.polys.numberfields.galoisgroups import galois_group
from collections import Counter
u, v = symbols('u v')
def core_of(ks, n):
    F = folded(ks, n); c, facs = factor_list(F.as_expr())
    cores = [Poly(fa, t) for fa, mu in facs if fa not in cyc and Poly(fa, t).degree() > 1]
    assert len(cores) == 1; return cores[0]
def to_S(core):
    co = core.all_coeffs()[::-1]            # low -> high in t
    Q = Poly([co[4*i] for i in range(len(co)//4 + 1)][::-1], u)   # core = Q(t^4)
    d = Q.degree() // 2
    # Q(u) = u^d S(u+1/u): solve for S by peeling the top coefficient repeatedly
    rem = Q.as_expr(); S = 0
    for k in range(d, -1, -1):
        Pk = Poly((u + 1/u)**k * u**d, u) if k else Poly(u**d, u)
        ck = Poly(rem, u).coeff_monomial(u**(d + k)) if k else Poly(rem, u).coeff_monomial(u**d)
        S += ck * v**k; rem = (rem - ck * Pk.as_expr()).expand()
    assert Poly(rem, u).is_zero, rem
    return Q, Poly(S, v)
for ks, n in [([1,5,9,13,17], 32), ([1,5,9,45,49], 32), ([5,9,13,49,21], 32), ([1,5,9,13,17,21,25], 32),
              ([61,53,13,-39,-31,5,-27], 64), ([45,61,29,9,33,-23,-63], 64), ([33,-19,21,49,57,41,-3], 64), ([21,53,9,-47,-3,13,-31], 64)]:
    core = core_of(ks, n); Q, S = to_S(core)
    D = discriminant(S)
    line = f"ks={ks} n={n}: core deg {core.degree()} = Q(t^4), S(v) deg {S.degree()}: {S.as_expr()}; disc = {factorint(abs(D))}"
    if S.degree() <= 6:
        G, _ = galois_group(S); line += f"; Gal(S) order {G.order()} ({'S3' if G.order()==6 else 'C3' if G.order()==3 else G.order()})"
    else:
        # Frobenius cycle types from factorization degrees mod p (p not dividing disc*lead)
        types = Counter()
        for p in primerange(1000, 20000):
            if D % p == 0 or S.LC() % p == 0: continue
            fl = factor_list(S.as_expr(), modulus=p)[1]
            types[tuple(sorted((Poly(f, v).degree() for f, m in fl for _ in range(m)), reverse=True))] += 1
        tot = sum(types.values())
        top = sorted(types.items(), key=lambda kv: -kv[1])[:6]
        line += f"; Frobenius cycle types over {tot} primes: " + ", ".join(f"{k}:{c/tot:.3f}" for k, c in top)
        line += f"; has 11-cycle: {(11,) in types}, has (2,1^9): {(2,1,1,1,1,1,1,1,1,1) in types}, has (3,...)-types: {any(3 in k for k in types)}"
    print(line, flush=True)
