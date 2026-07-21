#!/usr/bin/env python3
"""
Yuan-Zhu local-profile transfer test, v2 (corrected random comparison).

v1 bug: at p=17, n=16 the group mu_16 = F_17^* is the ENTIRE nonzero field, so a
'random n-subset' is forced identical to mu_n -> vacuous. Fix: require p-1 >> n so
random n-subsets are genuine, and record it.

Discriminant under test: the LOW-WEIGHT {0,1} codewords of the constraint kernel
    C_w = { u in F_p^n : sum_i u_i alpha_i^j = 0, j=1..w }.
{0,1} codewords of C_w = SUBSETS S of the evaluation set with p_1(S)=...=p_w(S)=0
(i.e. z=0 fibre members / sub-configurations). These are the 'local profiles' the
LMS25 theorem forbids for random RS w.h.p. mu_n has the explicit mu_{d0}-coset
indicators (weight d0, B of them); a random set should have far fewer.

We also count {-1,0,1} (difference-type) low-weight codewords as a control: MDS
weight-enumerator is eval-set-blind (THE_ROOT 4.1), so these should match -> confirming
the discriminant is the {0,1} (SET/condensate) structure specifically, not the gas.

Full band p==1 mod n, p_min recorded and required p-1 >= 4n for random genuineness.
"""
import itertools, random
import sympy

def band(n, count, min_ratio=4):
    ps=[]; x=n+1
    while len(ps)<count:
        if x%n==1 and (x-1)>=min_ratio*n and sympy.isprime(x): ps.append(x)
        x+=1
    return ps

def mu_n(n,p):
    g=pow(sympy.primitive_root(p),(p-1)//n,p)
    return [pow(g,i,p) for i in range(n)]

def count01(alphas,n,w,p,maxwt):
    """count {0,1} codewords of C_w by weight in [w+1,maxwt]: subsets with all power sums 0."""
    cnt={}
    for wt in range(w+1,maxwt+1):
        c=0
        for supp in itertools.combinations(range(n),wt):
            if all(sum(pow(alphas[i],j,p) for i in supp)%p==0 for j in range(1,w+1)): c+=1
        cnt[wt]=c
    return cnt

def countpm(alphas,n,w,p,maxwt):
    """count {-1,0,1} codewords (support-set with SOME nonzero sign pattern killing all power sums),
       counting distinct supports (not sign multiplicity), weight in [w+1,maxwt], wt<=10."""
    cnt={}
    for wt in range(w+1,min(maxwt,10)+1):
        c=0
        for supp in itertools.combinations(range(n),wt):
            found=False
            for signs in itertools.product((1,-1),repeat=wt):
                if signs[0]==-1: continue
                if all(sum(signs[t]*pow(alphas[supp[t]],j,p) for t in range(wt))%p==0 for j in range(1,w+1)):
                    found=True;break
            if found:c+=1
        cnt[wt]=c
    return cnt

def coset_check(alphas,n,d0,w,p):
    B=n//d0; good=0
    for a in range(B):
        idx=[a+B*t for t in range(d0)]
        if all(sum(pow(alphas[i],j,p) for i in idx)%p==0 for j in range(1,w+1)): good+=1
    return good,B

random.seed(680)
print("="*84)
print("YUAN-ZHU LOCAL-PROFILE v2: {0,1} (SET) vs {-1,0,1} (DIFFERENCE) low-wt codewords of C_w")
print("required p-1 >= 4n so random n-subsets are genuine")
print("="*84)
for (n,w) in [(8,2),(8,3),(16,4),(16,3)]:
    d0=1
    while d0<=w: d0*=2
    if d0>n: continue
    B=n//d0
    b=band(n,5)
    print(f"\n### n={n}, w={w}{'  [w=2 DEGEN]' if w==2 else ''}, d0={d0}, B={B}; band={b}, p_min={b[0]}")
    maxwt=min(2*d0, n)
    for p in b:
        al=mu_n(n,p)
        g,Bc=coset_check(al,n,d0,w,p)
        m01=count01(al,n,w,p,maxwt)
        # random comparison
        NT=40
        r01_tot={wt:0 for wt in m01}; nz=0
        pool=list(range(1,p))
        for _ in range(NT):
            S=random.sample(pool,n)
            r=count01(S,n,w,p,maxwt)
            for wt in r: r01_tot[wt]+=r[wt]
        r01_avg={wt:r01_tot[wt]/NT for wt in r01_tot}
        # controls (pm) only at p_min and small n to keep cheap
        ctrl=""
        if p==b[0] and n<=16 and w<=4:
            mpm=countpm(al,n,w,p,min(maxwt,10))
            rpm_tot=0
            for _ in range(NT):
                S=random.sample(pool,n)
                rp=countpm(S,n,w,p,min(maxwt,10))
                rpm_tot+=sum(rp.values())
            ctrl=f"  | {{-1,0,1}} ctrl: mu_n={sum(mpm.values())}, rand_avg={rpm_tot/NT:.1f}"
        print(f"  p={p}: coset-ind in C_w={g}/{B} | {{0,1}} mu_n sum={sum(m01.values())} {m01} "
              f"vs rand_avg={sum(r01_avg.values()):.2f} {{ {', '.join(f'{k}:{v:.2f}' for k,v in r01_avg.items())} }}{ctrl}")
