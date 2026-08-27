import sympy as sp
from sympy import symbols, expand, Poly, resultant, binomial, factor, simplify

t,u = symbols('t u')

# ---------- 1. The polynomial dictionary, verified symbolically ----------
def check_dictionary(m, trials=3):
    import itertools, random
    zs = sp.symbols('z0:%d'%m)
    F = sp.prod([1 + t*z for z in zs])
    F = sp.expand(F)
    Fm = sp.expand(F.subs(t,-t))
    G_of_t2 = sp.expand(F*Fm)
    # G(u) = prod(1 - u z^2)  -> the FOLDED configuration
    G = sp.expand(sp.prod([1 - u*z**2 for z in zs]))
    ok1 = sp.simplify(G_of_t2 - G.subs(u, t**2)) == 0

    # even/odd split F(t) = A(t^2) + t B(t^2)
    Fp = sp.Poly(F, t)
    coeffs = [Fp.coeff_monomial(t**k) for k in range(m+1)]
    A = sum(coeffs[2*i]*u**i for i in range(0, m//2+1) if 2*i<=m)
    B = sum(coeffs[2*i+1]*u**i for i in range(0, m//2+1) if 2*i+1<=m)
    A = sp.expand(A); B = sp.expand(B)
    ok2 = sp.simplify(sp.expand(A**2 - u*B**2) - G) == 0

    # Res(A,B) = +- prod_{i<k}(z_i+z_k)
    R = sp.resultant(sp.Poly(A,u), sp.Poly(B,u))
    P = sp.expand(sp.prod([zs[i]+zs[k] for i in range(m) for k in range(i+1,m)]))
    ok3 = sp.simplify(sp.expand(R) - P)==0 or sp.simplify(sp.expand(R) + P)==0
    return ok1, ok2, ok3, sp.simplify(sp.expand(R)/P) if P!=0 else None

for m in [2,3,4,5]:
    print(m, check_dictionary(m))
