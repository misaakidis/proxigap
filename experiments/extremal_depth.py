import numpy as np
from itertools import combinations
def vlam_np(S,u):
    K=u.bit_length()-1
    f=np.zeros(u,dtype=np.uint8); f[list(S)]^=1
    f=f.reshape([2]*K)
    for j in range(K): f[(slice(None),)*j+(0,)] ^= f[(slice(None),)*j+(1,)]
    f=f.reshape(u)
    nz=np.nonzero(f[:u//2])[0]
    return int(nz[0]) if len(nz) else None
print("EXACT max v_lambda(sigma_1) over antipodal-free sets of size m, translation-reduced (0 in S).")
print("  (v_lambda(sigma_1(S+c)) = v_lambda(sigma_1(S)) since sigma_1(S+c) = zeta^c sigma_1(S).)")
print("   u     m    max v_lambda     u/4      3u/8     u/2   argmax")
for K in (4,5,6,7):
    u=1<<K; h=u//2
    for m in (2,4):
        best=-1; arg=None
        others=[x for x in range(1,u) if x!=h]
        for rest in combinations(others,m-1):
            S=(0,)+rest
            if any((x-y)%u==h for x in S for y in S): continue
            v=vlam_np(S,u)
            if v is not None and v>best: best=v; arg=S
        print("  2^%d   %d  %12d %8d %9d %7d   %s"%(K,m,best,u//4,3*u//8,u//2,arg))
print("\n  pattern: defect 2 attains u/4 exactly; defect 4 attains 3u/8 = 1.5 * (u/4).")
print("  archimedean bound (u/4)log2(m):  m=2 -> u/4 (TIGHT), m=4 -> u/2 (attained fraction 3/4).")
