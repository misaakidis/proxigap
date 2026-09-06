# exact check over Q(zeta_16): are J(F\{x}) collinear for F={0,1,2,3,4}?  Also generic 5-set over Q(t): symbolic.
import sympy as sp
z=sp.symbols('z')
Phi=sp.cyclotomic_poly(16,z)
def J(pts):
    e=[sp.Integer(1)]+[sp.Integer(0)]*4
    for x in pts:
        for k in range(4,0,-1): e[k]=sp.expand(e[k]+e[k-1]*x)
    e1,e2,e3,e4=e[1],e[2],e[3],e[4]
    return sp.Matrix([e1,-e3,sp.expand(e2*e3-e1*e4)])
F=[z**a for a in range(5)]
Js=[J([x for x in F if x!=y]) for y in F]
M=sp.Matrix.hstack(*Js)   # 3x5
for cols in [(0,1,2),(0,1,3),(0,2,4),(1,3,4)]:
    d=sp.expand(M[:,list(cols)].det())
    print(cols, "det mod Phi_16:", sp.rem(d,Phi,z))
# generic symbolic 5 points
xs=sp.symbols('x1:6')
Jg=[J([x for x in xs if x!=y]) for y in xs]
Mg=sp.Matrix.hstack(*Jg)
d=sp.factor(Mg[:,[0,1,2]].det())
print("generic 5-set, det of J(F\\x1),J(F\\x2),J(F\\x3):", d)
