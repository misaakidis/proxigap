"""
Bidirectional verification of the locator correspondence (locator_correspondence.md):
   X_z = #{M subset mu_s, |M|=m, E_w(M)=z}  ==  #{R in P_{<k} : agr(R, f_z) >= m},
   f_z = -T_z,  T_z(x) = x^m + sum_j (-1)^j z_j x^{m-j},  k = m - w.
Both sides enumerated exactly (k small so p^k codewords is feasible).
"""
import itertools, math

def primitive_root(p):
    fac={};n=p-1;d=2
    while d*d<=n:
        while n%d==0: fac[d]=1;n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def subgroup(p,s):
    g=primitive_root(p); h=pow(g,(p-1)//s,p)
    return [pow(h,i,p) for i in range(s)]

def esym(M,p):
    """elementary symmetric e_1..e_m of the multiset M, mod p"""
    e=[1]+[0]*len(M)
    for a in M:
        for j in range(len(M),0,-1):
            e[j]=(e[j]+a*e[j-1])%p
    return e[1:]

def check(p,s,m,w,zs):
    k=m-w; G=subgroup(p,s)
    print(f"  p={p} s={s} m={m} w={w} k={k}")
    for z in zs:
        # LHS: fiber count, by enumeration
        fiber=[]
        for M in itertools.combinations(G,m):
            e=esym(M,p)
            if tuple(e[j] % p for j in range(w))==tuple(z):
                fiber.append(M)
        # f_z = -T_z on G ;  T_z(x)=x^m + sum_{j=1..w} (-1)^j z_j x^{m-j}
        def T(a):
            v=pow(a,m,p)
            for j in range(1,w+1):
                v=(v+((-1)**j)*z[j-1]*pow(a,m-j,p))%p
            return v%p
        f={a:(-T(a))%p for a in G}
        # RHS: enumerate all codewords R in P_{<k}, count agr >= m
        lst=0
        for coeffs in itertools.product(range(p),repeat=k):
            agr=0
            for a in G:
                v=0
                for c in reversed(coeffs): v=(v*a+c)%p
                if v==f[a]: agr+=1
            if agr>=m: lst+=1
        # also verify forward map on each fiber member
        fwd_ok=True
        for M in fiber:
            e=esym(M,p)
            # R_M = sigma_M - T_z ; on fiber, R_M(x) = sum_{j>w} (-1)^j e_j x^{m-j}
            def R(a):
                v=0
                for j in range(w+1,m+1):
                    v=(v+((-1)**j)*e[j-1]*pow(a,m-j,p))%p
                return v%p
            if {a for a in G if R(a)==f[a]} != set(M): fwd_ok=False
        print(f"    z={tuple(z)}: X_z={len(fiber):>3}  list={lst:>3}  "
              f"{'MATCH' if len(fiber)==lst else 'MISMATCH!!'}   forward-map exact: {fwd_ok}")

print("Locator correspondence, bidirectional exact check:")
check(41,20,4,2,[(0,0),(1,0),(3,7),(5,2)])
check(31,10,4,2,[(0,0),(2,5)])
check(41,20,5,3,[(0,0,0),(1,2,3)])
