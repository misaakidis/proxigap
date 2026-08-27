import itertools, cmath
# HORIZON: z_c = eps_c * zeta^c, c<h.  Claim: p_k = 0 for even k<n ; p_k = sigma_k(x) for odd k.
def run(h):
    n=2*h; Z=lambda a: cmath.exp(2j*cmath.pi*(a%n)/n)
    bad_even=bad_odd=0; e3zero=0; tot=0
    for eps in itertools.product([1,-1],repeat=h):
        tot+=1
        z=[eps[c]*Z(c) for c in range(h)]
        x=sum(z)
        for k in range(1,min(n,9)):
            pk=sum(v**k for v in z)
            if k%2==0 and k<n:
                if abs(pk)>1e-9: bad_even+=1
            if k%2==1:
                sk=sum(eps[c]*Z(k*c) for c in range(h))       # sigma_k(x)
                if abs(pk-sk)>1e-9: bad_odd+=1
        # e_3 by formula (2 sigma_3(x) + x^3)/6  vs direct
        s3=sum(eps[c]*Z(3*c) for c in range(h))
        form=(2*s3+x**3)/6
        direct=sum(z[a]*z[b]*z[c] for a,b,c in itertools.combinations(range(h),3)) if h>=3 else 0
        if abs(form-direct)>1e-8: print("   e_3 FORMULA MISMATCH", eps)
        if abs(direct)<1e-9: e3zero+=1
    print("h=%d n=%d : %d sign words | even p_k nonzero: %d | odd p_k != sigma_k(x): %d | e_3 = 0 in %d"
          %(h,2*h,tot,bad_even,bad_odd,e3zero))
for h in [4,8,16]: run(h)

# and the two one-liners
print("\n  e_2 = x^2/2  =>  e_2 = 0  <=>  x = 0 ; and x = e_1 != 0 for pair-free  => j=2 rigid at the horizon")
h=8; n=16; Z=lambda a: cmath.exp(2j*cmath.pi*(a%n)/n)
mn=min(abs(sum(eps[c]*Z(c) for c in range(h))) for eps in itertools.product([1,-1],repeat=h))
print("  min |x| over all 2^%d horizon words at n=%d : %.6f  (never 0)"%(h,n,mn))
