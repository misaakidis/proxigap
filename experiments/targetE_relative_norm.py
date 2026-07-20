import numpy as np, sympy, itertools, random
random.seed(0)
# s=2^v, prime p with s | p-1. zeta primitive s-th root in F_p, eta=zeta^2 (primitive (s/2)-th root).
# Claim: for a signed sum alpha = sum eps_i zeta^{k_i}, split by parity of k:
#   alpha = alpha_0 + zeta*alpha_1,  alpha_0,alpha_1 in Z[eta] (evaluated in F_p),
#   and N(alpha) := alpha_0^2 - eta*alpha_1^2 = alpha * conj(alpha)  (conj: zeta -> -zeta),
#   a LEVEL-(s/2) signed sum.  alpha = 0  <=>  N(alpha)=0 AND alpha_0 = -zeta alpha_1 branch.
def test(p,s,trials=200000):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p); eta=(zeta*zeta)%p
    bad_norm=0; bad_decomp=0; a0_only_excess=0; norm_zero=0; alpha_zero=0
    for _ in range(trials):
        m=6
        ks=[random.randrange(s) for _ in range(m)]; eps=[random.choice([1,-1]) for _ in range(m)]
        alpha=sum(e*pow(zeta,k,p) for e,k in zip(eps,ks))%p
        a0=sum(e*pow(eta,k//2,p) for e,k in zip(eps,ks) if k%2==0)%p
        a1=sum(e*pow(eta,(k-1)//2,p) for e,k in zip(eps,ks) if k%2==1)%p
        # decomposition check: alpha == a0 + zeta*a1
        if (a0+zeta*a1)%p != alpha: bad_decomp+=1
        N=(a0*a0 - eta*a1*a1)%p
        conj=(a0 - zeta*a1)%p                     # conj(alpha)
        if N != (alpha*conj)%p: bad_norm+=1        # N = alpha*conj identity
        if alpha==0: alpha_zero+=1
        if N==0: norm_zero+=1
        if N==0 and alpha!=0 and conj!=0: a0_only_excess+=1   # should be 0 (N=0 <=> alpha=0 or conj=0)
    return dict(p=p,s=s,bad_decomp=bad_decomp,bad_norm=bad_norm,
                alpha_zero=alpha_zero,norm_zero=norm_zero,leak=a0_only_excess)

for (p,s) in [(257,16),(1153,32),(7681,64)]:
    d=test(p,s)
    print(f"p={d['p']} s={d['s']}: decomp errors={d['bad_decomp']}  N=alpha*conj errors={d['bad_norm']}  "
          f"| #alpha=0:{d['alpha_zero']}  #N=0:{d['norm_zero']}  leak(N=0 but alpha,conj!=0):{d['leak']}")
print("\nIf decomp & norm errors are 0 and leak=0: EXACT identity confirmed --")
print("alpha = a0 + zeta a1;  N(alpha)=a0^2 - eta a1^2 = alpha*conj(alpha);  N=0 <=> alpha=0 or conj=0.")
print("=> the mod-p excess (alpha=0 beyond antipodal) = vanishing of the RELATIVE NORM N(alpha) in Z[eta],")
print("   a LEVEL-(s/2) signed sum. The '2 conditions over C -> 1 mod p' collapse IS N(alpha)(eta-bar)=0.")
