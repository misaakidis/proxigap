"""
AG-lens probe: is the sqrt(p) wall intrinsic, or an ell-infinity artifact?

Object (w=2, smooth domain mu_s subset F_p, s | p-1):
    X[z] = #{ m-subsets M of mu_s : (sum a, sum a^2) = z mod p }
    Lambda_max = max_z X[z],  A = C(s,m)/p^2 (annealed).
    Shat(xi) = sum_M psi(xi . E_w(M)) = 2D-DFT of X at frequency xi.

Exact identity:  X_0 = A + (1/p^2) sum_{xi != 0} Shat(xi).

Two competing accounts of X_0 - A:
  (WALL, term-by-term / ell-infinity):  |X_0 - A| <= (1/p^2) sum_{xi!=0} |Shat(xi)|
                                          ~  max_xi |Shat(xi)|  ~ sqrt(C)   >> A.
  (SUMMED / AG-equidistribution):        X_0 - A = (1/p^2) sum_{xi!=0} Shat(xi),
     dominated by a few RESONANT xi (= condensate), the GENERIC xi carrying
     square-root cancellation in the xi-sum.

Decisive measurements:
  H       = max_{xi!=0}|Shat(xi)|                (wall height, drives term-by-term)
  sqrtC   = sqrt(C(s,m))                         (random-phase scale of one |Shat|)
  Sgen    = (1/p^2) sum_{generic xi} Shat(xi)    (signed -> tests cancellation)
  no-cxl  = (1/p^2) sum_{generic xi} |Shat(xi)|  (if no cancellation)
  If |Sgen|*p^2 ~ p*sqrtC  (not p^2*sqrtC), the generic xi-sum has sqrt-cancellation
  => in the prize regime A>=1, generic part <= A, and only enumerable resonances stick out.
"""
import itertools, math
import numpy as np

def primitive_root(p):
    fac = {}
    n = p-1; d=2
    while d*d<=n:
        while n%d==0: fac[d]=1; n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
    raise RuntimeError

def subgroup(p, s):
    g = primitive_root(p)
    h = pow(g, (p-1)//s, p)              # order s
    G = [pow(h, i, p) for i in range(s)]
    assert len(set(G))==s and all(pow(a,s,p)==1 for a in G)
    return G

def run(p, s, m_list):
    G = subgroup(p, s)
    a  = np.array(G, dtype=np.int64)
    a2 = (a*a) % p
    print(f"\n=== p={p}, s={s} (sqrt(p)={math.isqrt(p)}, s/sqrt(p)={s/math.sqrt(p):.2f}), w=2 ===")
    print(f"{'m':>2} {'C(s,m)':>9} {'A':>8} {'Lmax':>5} {'X0':>5} "
          f"{'H=max|S|':>9} {'sqrtC':>7} {'#reson':>6} "
          f"{'X0-A':>8} {'Sres':>8} {'Sgen':>8} {'|Sgen|p2':>9} {'p*sqrtC':>9} {'cxl':>6}")
    for m in m_list:
        C = math.comb(s, m)
        X = np.zeros((p, p), dtype=np.float64)
        # enumerate m-subsets by index to build the (sum a, sum a^2) histogram
        idx = range(s)
        for comb in itertools.combinations(idx, m):
            s1 = int(a[list(comb)].sum() % p)
            s2 = int(a2[list(comb)].sum() % p)
            X[s1, s2] += 1.0
        assert abs(X.sum() - C) < 0.5
        A = C / p**2
        Lmax = X.max()
        X0 = X[0, 0]
        Shat = np.fft.fft2(X)                     # Shat[xi1,xi2] = sum_z X e^{2pi i xi.z/p}
        mag = np.abs(Shat)
        mag0 = mag.copy(); mag0[0, 0] = 0.0        # drop DC
        H = mag0.max()
        sqrtC = math.sqrt(C)
        # resonant xi: |Shat| >= 5*sqrtC (well above random-phase scale)
        thr = 5.0 * sqrtC
        reson = (mag0 >= thr)
        nres = int(reson.sum())
        # signed sums (real part; imaginary cancels by symmetry Shat(-xi)=conj)
        total_excess = (Shat.sum().real - C) / p**2          # == X0 - A exactly
        Sres = Shat[reson].sum().real / p**2
        gen_mask = ~reson; gen_mask[0, 0] = False
        Sgen = Shat[gen_mask].sum().real / p**2
        Sgen_abs = mag0[gen_mask].sum() / p**2               # no-cancellation size
        cxl = (abs(Sgen)*p**2) / (p*sqrtC + 1e-9)            # ~O(1) if sqrt-cancellation
        print(f"{m:>2} {C:>9} {A:>8.3f} {int(Lmax):>5} {int(X0):>5} "
              f"{H:>9.1f} {sqrtC:>7.1f} {nres:>6} "
              f"{total_excess:>8.3f} {Sres:>8.3f} {Sgen:>8.3f} "
              f"{abs(Sgen)*p**2:>9.1f} {p*sqrtC:>9.1f} {cxl:>6.2f}")

if __name__ == "__main__":
    # p=163, p-1=162=2*81, s=18 has mu_3 (condensate present), s/sqrt(p)~1.4 (boundary)
    run(163, 18, [3,4,5,6,7,8,9])
