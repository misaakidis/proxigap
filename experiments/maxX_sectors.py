import numpy as np, math, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup, find_crit_prime
def maxima(p,n):
    S=np.array(subgroup(p,n)[0],dtype=np.int64); sq=(S*S)%p
    w=np.exp(2j*np.pi*np.arange(p)/p)
    # u=0 sector: W(t,0)=sum_a e_p(ta) = FFT of indicator of mu_n
    g0=np.zeros(p,dtype=complex); g0[S]=1.0
    X0=(np.abs(np.fft.fft(g0))**2)/n
    pure_lin=float(np.max(X0[1:]))      # u=0, t!=0
    mixed=0.0; pure_quad=0.0
    for u in range(1,p):
        g=np.zeros(p,dtype=complex); g[S]=w[(u*sq)%p]
        X=(np.abs(np.fft.fft(g))**2)/n
        if X[0]>pure_quad: pure_quad=float(X[0])   # t=0, u!=0
        Xm=X.copy(); Xm[0]=-1.0
        m=float(Xm.max())
        if m>mixed: mixed=m
    return mixed, pure_quad, pure_lin
print(f"{'n':>6} {'p':>9} {'rho':>6} | {'max X MIXED':>12} {'max X t=0':>10} {'max X u=0':>10} {'max X all':>10} | {'2 ln p':>8} {'n^0.2':>8}")
for v in [5,6,7]:
    p,n,_=find_crit_prime(v)
    mx,pq,pl=maxima(p,n)
    allm=max(mx,pq,pl)
    print(f"{n:>6} {p:>9} {n/math.sqrt(p):>6.3f} | {mx:>12.3f} {pq:>10.3f} {pl:>10.3f} {allm:>10.3f} | {2*math.log(p):>8.2f} {n**0.2:>8.2f}",flush=True)
