import sympy as sp
m,u,s,t = sp.symbols('m u s t')
# K_j(s;m) = [t^j](1-t)^s(1+t)^(m-s); rewrite in u = m-2s
for j in range(1,7):
    expr = sp.binomial(0,0)
    # build symbolic K_j via the generating function coefficient formula
    K = sum((-1)**i*sp.binomial(s,i)*sp.binomial(m-s,j-i) for i in range(j+1))
    K = sp.simplify(sp.expand(K.rewrite(sp.factorial)))
    Ku = sp.simplify(sp.expand(K.subs(s,(m-u)/2)))
    print("j=%d :  K_j = %s"%(j, sp.factor(sp.simplify(sp.expand(Ku*sp.factorial(j))))), " / %d!"%j)
