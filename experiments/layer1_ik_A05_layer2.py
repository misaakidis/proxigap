import numpy as np
from math import gcd
from experiments.layer1_rank_k4_fft import proot, pow_arr

def run(p, d, i, k, j, jp):
    g = proot(p); log = np.zeros(p, dtype=np.int64); x = 1
    for e_ in range(p-1):
        log[x] = e_; x = x*g % p
    a = np.arange(1, p, dtype=np.int64)
    ai, ak = pow_arr(a, i, p), pow_arr(a, k, p)
    def cv(lam):
        v = np.zeros(p, dtype=complex)
        v[a] = np.exp(2j*np.pi*(lam*log[a] % (p-1))/(p-1)); return v
    def gauss(v): return np.sum(v[a]*np.exp(2j*np.pi*a/p))
    dstep = (p-1)//d
    rho = lambda e_: cv(e_*dstep)
    e = gcd(i, p-1); m = (j-jp) % d
    A = rho(j)[a]*np.exp(2j*np.pi*ai/p)
    Bv = np.conj(rho(jp)[a])*np.exp(-2j*np.pi*ai/p)
    diff = (ak[:,None]-ak[None,:]) % p
    outer = A[:,None]*Bv[None,:]
    l2err, jmax = 0.0, 0.0
    for c in range(1, p-1):
        X = cv(c)
        B = np.sum(outer*X[diff])
        lam = (m*dstep + k*c) % (p-1)
        if lam % e: 
            assert abs(B) < 1e-6*p          # selection rule
            continue
        taus = [t for t in range(p-1) if (i*t - lam) % (p-1) == 0]
        rk1 = (pow_arr(a, k, p) - 1) % p
        ri1 = (pow_arr(a, i, p) - 1) % p
        tot = 0
        for t in taus:
            th = cv(t)
            J = np.sum(rho(j)[a]*X[rk1]*np.conj(th[ri1]))
            jmax = max(jmax, abs(J)/np.sqrt(p))
            tot += gauss(th)*J
        # correction from r^i = 1 (where the b-sum is not a Gauss sum)
        Lam = cv(lam)
        if lam % (p-1) == 0:
            sel = a[ri1 == 0]
            tot += (p-1)*np.sum(rho(j)[sel]*X[(pow_arr(sel,k,p)-1) % p])
        l2err = max(l2err, abs(B-tot))
    return l2err, jmax

print(f"{'(i,k)':>7}{'p':>6}{'max|B - sum g*J|':>19}{'max|J|/sqrt(p)':>16}{'Weil i+k':>10}")
for (i,k) in [(1,2),(1,3),(2,3),(1,4),(3,4)]:
    for p in (401, 1009):
        l2, jm = run(p, 4, i, k, 1, 2)
        print(f"({i},{k}){p:>6}{l2:>19.2e}{jm:>16.2f}{i+k:>10}", flush=True)
