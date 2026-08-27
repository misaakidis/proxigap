import sympy as sp
from sympy import symbols, binomial, expand, Poly

t = symbols('t')
def K(j,m,s):
    # [t^j] (1-t)^s (1+t)^(m-s)
    return sp.expand((1-t)**s*(1+t)**(m-s)).coeff(t,j) if j>0 else 1

def introots(j,m):
    return [s for s in range(0,m+1) if K(j,m,s)==0]

print("=== integer Krawtchouk roots K_j(s;m)=0, s in [0,m] ===")
for j in [2,3,4,5]:
    print("j=%d"%j)
    for m in range(j, 27):
        r = introots(j,m)
        tag = "  <-- NO ROOT => no Z/2-balanced coloring" if not r else ""
        print("   m=%2d  roots=%s%s"%(m, r, tag))
