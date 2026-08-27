import sympy as sp, itertools

# (1) universal identity:  e1^3 - 3 e1 p2 + 2 p3 = 6 e3
for m in range(3,7):
    z=sp.symbols('z0:%d'%m)
    e1=sum(z); e3=sum(sp.prod(c) for c in itertools.combinations(z,3))
    p2=sum(x**2 for x in z); p3=sum(x**3 for x in z)
    print("m=%d :"%m, sp.simplify(sp.expand(e1**3-3*e1*p2+2*p3-6*e3))==0)

# (2) is the antipodal divisor {z_a = -z_b} inside {e_j=0}?  (my first guess)
m=5
z=list(sp.symbols('z0:5')); zz=z[:]; zz[1]=-zz[0]
for j in range(1,6):
    ej=sum(sp.prod(c) for c in itertools.combinations(zz,j))
    print("  m=5 j=%d : e_j vanishes identically on {z1=-z0}? "%j, sp.simplify(sp.expand(ej))==0)

# (3) the CENTRAL-SYMMETRY coset {z_{i+m/2} = -z_i} : all odd e_j vanish?
m=6
z=list(sp.symbols('z0:3')); w=z+[-x for x in z]
for j in range(1,7):
    ej=sum(sp.prod(c) for c in itertools.combinations(w,j))
    print("  m=6 central-symmetric : e_%d = "%j, sp.simplify(sp.expand(ej)))

# (4) the j=1,m=3 coset (1,w,w^2): in {e_1=0}, antipodal pair?
w=sp.Rational(-1,2)+sp.sqrt(3)/2*sp.I
print("\n  (1,w,w^2): e_1 =", sp.simplify(1+w+w**2), "| any ratio = -1 ?", 
      [sp.simplify(a/b)==-1 for a,b in itertools.combinations([1,w,w**2],2)])
