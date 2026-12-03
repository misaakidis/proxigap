import sympy as sp
u1,u2,u3,a1,a2,a3,w,z=sp.symbols('u1 u2 u3 a1 a2 a3 omega zeta')
U=u1*u2*u3
# records k_i = zeta*u_i, zeta^2 = omega; pairs x_k, x_k' with x_k x_k' = -omega u_i u_j
s1=a1-w*u2*u3/a1; s2=a2-w*u1*u3/a2; s3=a3-w*u1*u2/a3
def D(a,b): return sp.Matrix([[1,1,1],a,b]).det()
k=[z*u1,z*u2,z*u3]; s=[s1,s2,s3]; q=[-w*u2*u3,-w*u1*u3,-w*u1*u2]
e1=[s[i]+k[i] for i in range(3)]; e2=[q[i]+k[i]*s[i] for i in range(3)]; e3=[k[i]*q[i] for i in range(3)]
print("products equal:", sp.simplify(e3[0].subs(z**2,w)-e3[1].subs(z**2,w))==0 or sp.simplify((e3[0]-e3[1]).subs(z,sp.sqrt(w)))==0)
full=sp.expand(D(e1,e2)).subs(z**2,w)
full=sp.expand(full)
even=sp.simplify(full.coeff(z,0)); odd=sp.simplify(full.coeff(z,1))
print("even part (should vanish identically):", sp.simplify(even))
B=sp.factor(sp.together(odd))
print("odd part B, factored:"); print(B)
V=(u1-u2)*(u2-u3)*(u3-u1)
hand=s2*s3*(u3-u2)+s3*s1*(u1-u3)+s1*s2*(u2-u1)-w*V
print("odd part == hand form B:", sp.simplify(odd-hand)==0, " or its negative:", sp.simplify(odd+hand)==0)
