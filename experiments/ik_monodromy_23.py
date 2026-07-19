"""Is G_geom(F^{(2,3)}) the full SL_3, or strictly smaller?

F^{(i,k)}_j(t) = sum_{a in F_p^*} rho^j(a) psi(a^i + t a^k),  rank = k (i<k, Katz
Trav. de Laumon Thm 2(3)).  If G_geom = SL_r and Frobenius equidistributes in
SU(r), the normalised trace K = T/sqrt(p) has

    m_{2m} := E|K|^{2m} :   SU(2): 1, 2,  5, 14
                            SU(3): 1, 2,  6, 23
                            SU(>=4):1, 2, 6, 24
                            SO(3): 1, 3, ...   <- ruled out by m4

PRE-REGISTERED (before running):
  H1 (finite-p artifact).  The (2,3) deficits at p~1e3 (m2 .93, m4 1.76, m6 4.98)
     are a UNIFORM rescaling c^{2m}, c = sqrt(m2) ~ .966, from the exact second
     moment  sum_t |T|^2 = p[(p-1) + O(g sqrt p)],  g = gcd(k,p-1),
     i.e. m2 = 1 + O(g/sqrt p)  (9% at p=1009, g=3).
     => PREDICTS: deficits shrink like 1/sqrt(p), and the C-CORRECTED moments
        m_{2m}/c^{2m} sit on SU(3) = (1,2,6,23) at every p.
  H2 (real obstruction).  G_geom strictly smaller; corrected moments converge to
     something that is NOT (1,2,6,23), stably in p.

DISCRIMINATOR: the c-corrected m6.  H1 -> 6.  H2 -> not 6, stable.

CALIBRATION (mandatory, per this session's repeated vacuity failures): every run
includes (1,2) [known SL_2, must give 1,2,5,14] and (1,3) [rank 3].  If the
calibration rows miss their known values the run is INVALID and says so.
"""
import numpy as np

def proot(p):
    def pf(n):
        f=set(); d=2
        while d*d<=n:
            while n%d==0: f.add(d); n//=d
            d+=1
        if n>1: f.add(n)
        return f
    return next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in pf(p-1)))

def moments(p,d,j,i,k):
    g=proot(p)
    log=np.zeros(p,dtype=np.int64); x=1
    for e in range(p-1): log[x]=e; x=x*g%p
    a=np.arange(1,p,dtype=np.int64)
    rho=np.exp(2j*np.pi*((j*log[a])%d)/d)
    ai=pow_arr(a,i,p); ak=pow_arr(a,k,p)
    vec=rho*np.exp(2j*np.pi*ai/p)
    w=np.zeros(p,dtype=complex)
    np.add.at(w,ak,vec)                 # T(t) = sum_m w[m] e_p(t m)
    T=np.fft.fft(w)                     # |T| is all we need
    K=np.abs(T)/np.sqrt(p)
    return [float(np.mean(K**(2*m))) for m in (1,2,3,4)]

def pow_arr(a,e,p):
    r=np.ones_like(a); b=a.copy(); ee=e
    while ee:
        if ee&1: r=(r*b)%p
        b=(b*b)%p; ee>>=1
    return r

SU={2:(1,2,5,14), 3:(1,2,6,23)}
def is_prime(n):
    if n<2: return False
    for q in range(2,int(n**0.5)+1):
        if n%q==0: return False
    return True

PRIMES=[1009,2017,4093,8101,16193,32377,65537]
bad=[q for q in PRIMES if not is_prime(q)]
assert not bad, f"composite in PRIMES: {bad}"   # 64753 = 13*17*293 slipped through once
print(f"{'(i,k)':>7}{'p':>8}{'m2':>8}{'m4':>8}{'m6':>8}{'m8':>9} | "
      f"{'c':>6}{'m4/c^4':>9}{'m6/c^6':>9}{'m8/c^8':>9}")
valid=True
for (i,k) in [(1,2),(1,3),(2,3)]:
    for p in PRIMES:
        d=4
        if (p-1)%d: continue
        m2,m4,m6,m8=moments(p,d,1,i,k)
        c2=m2; c=np.sqrt(c2)
        cm4,cm6,cm8=m4/c2**2, m6/c2**3, m8/c2**4
        tag=""
        if (i,k)==(1,2):
            ok = abs(cm6-5)<0.6 and abs(m4/c2**2-2)<0.4
            tag=" CAL"+("ok" if ok else " *** CALIBRATION FAILED ***")
            if not ok: valid=False
        print(f"{str((i,k)):>7}{p:>8}{m2:>8.4f}{m4:>8.4f}{m6:>8.4f}{m8:>9.4f} | "
              f"{c:>6.4f}{cm4:>9.4f}{cm6:>9.4f}{cm8:>9.4f}{tag}")
    print()
print("SU(2) = (1, 2, 5, 14)   SU(3) = (1, 2, 6, 23)")
print("VALID RUN" if valid else "*** INVALID: calibration row off ***")
