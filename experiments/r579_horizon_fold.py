import itertools, cmath
def key(c): return (round(c.real,9)+0.0, round(c.imag,9)+0.0)
for h in [2,4,8]:
    n=2*h; z=[cmath.exp(2j*cmath.pi*c/n) for c in range(h)]
    As=set(); Bs=set(); folds=set()
    for eps in itertools.product([1,-1],repeat=h):
        co=[1.0+0j]+[0j]*h            # coefficients of F(t)=prod(1+t*eps_c z_c)
        for c in range(h):
            v=eps[c]*z[c]
            for k in range(h,0,-1): co[k]+=co[k-1]*v
        A=tuple(key(co[2*i]) for i in range(h//2+1) if 2*i<=h)
        B=tuple(key(co[2*i+1]) for i in range(h//2+1) if 2*i+1<=h)
        As.add(A); Bs.add(B)
        # fold: F(t)F(-t), coefficients
        cm=[co[k]*((-1)**k) for k in range(h+1)]
        prod=[0j]*(2*h+1)
        for i,a in enumerate(co):
            for j2,b in enumerate(cm): prod[i+j2]+=a*b
        folds.add(tuple(key(x) for x in prod))
    print("h=%d : %4d sign words | distinct A (even part): %3d | distinct B (odd part): %4d | distinct FOLDS: %d"
          %(h,2**h,len(As),len(Bs),len(folds)))
    if h<=4:
        f=list(folds)[0]
        print("      common fold coefficients:", [x for x in f])
