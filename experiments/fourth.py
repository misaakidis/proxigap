import math, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=16;m=8; P3=3**m
print("FOURTH MOMENT: lim (1/2T) int |W|^4 = 2 M2^2 - M4 + (additive energy of {L_c})")
print("  trivial solutions L_c1+L_c2 = L_c3+L_c4 are the permutations; nontrivial = multiplicative")
print("  coincidences |sigma_c1 sigma_c2| = |sigma_c3 sigma_c4|.  Gaussian-like iff energy ~ 0.\n")
print(f"{'p':>7} {'|G|':>6} {'|G|/3^m':>8} {'|W(0)|/RMS':>11} {'pred sqrt(|G|/3^m)*':>19} {'m4meas/(2M2^2-M4)':>18}")
for p in [9377,20161,28001,105761,204817]:
    if not isp(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=bytearray(p); S=[]
    for c in range(1,p):
        if seen[c]: continue
        x=c
        for k in range(u):
            seen[x]=1; x=(x*om)%p
        v=1.0
        for j in range(m): v*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        S.append(v)
    nG=len(S); L=[math.log(abs(v)) for v in S]
    M2=sum(v*v for v in S); M4=sum(v**4 for v in S); Tr=sum(S)
    rms=math.sqrt(M2); pred4=2*M2*M2-M4
    # numeric 4th moment (moderate grid)
    T=400.0; K=1200; acc=0.0
    for i in range(K):
        t=-T+2*T*(i+0.5)/K
        W=0j
        for k in range(nG): W+=S[k]*cmath.exp(1j*t*L[k])
        a2=W.real*W.real+W.imag*W.imag; acc+=a2*a2
    m4meas=acc/K
    # exact predicted |W(0)|/RMS assuming N=0:  |p-3^m|/(u*rms)
    predratio=abs(p-P3)/(u*rms)
    print(f"{p:>7} {nG:>6} {nG/P3:>8.3f} {abs(Tr)/rms:>11.3f} {predratio:>19.3f} {m4meas/pred4:>18.3f}")
print("\n* pred = |p-3^m|/(u*RMS), i.e. the value FORCED by N=0 -- not a free parameter")
